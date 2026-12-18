"""Paires de paysages : deux photos empilées sur un slide."""
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from rkarrousel import outputs, pairs, pipeline
from rkarrousel.gui.order.model import OrderModel, cache_key
from rkarrousel.imaging.pairs import pair_layout, render_pair
from tests.helpers import make_image


class PairRulesTests(unittest.TestCase):
    def test_only_landscapes_are_pairable(self):
        self.assertTrue(pairs.is_pairable(1500, 1000, {}))
        self.assertTrue(pairs.is_pairable(3000, 1000, {}))
        self.assertFalse(pairs.is_pairable(900, 1200, {}))
        self.assertFalse(pairs.is_pairable(1000, 1000, {}))

    def test_active_pairs_drop_missing_unpairable_and_overlapping(self):
        sizes = {"a": (1500, 1000), "b": (1500, 1000), "c": (900, 1200), "d": (1500, 1000)}
        files = [Path(n) for n in sizes]
        config = {"pairs": {"a": "b", "d": "c", "b": "d", "x": "a"}}
        self.assertEqual(pairs.active_pairs(files, config, lambda p: sizes[str(p)]), {"a": "b"})

    def test_order_with_pair_replaces_the_upright_whole_photos_only(self):
        order = ["a|part1_with_sig", "a|part1", "c|framed", "b|part1_with_sig", "b|part2", "d|framed"]
        self.assertEqual(
            pairs.order_with_pair(order, "a", "b", "a|pair"),
            ["a|pair", "a|part1", "c|framed", "b|part2", "d|framed"],
        )
        self.assertEqual(pairs.order_with_pair(["c|framed"], "a", "b", "a|pair"), ["c|framed", "a|pair"])

    def test_order_without_pair_restores_both_photos_in_place(self):
        self.assertEqual(
            pairs.order_without_pair(["c|x", "a|pair", "d|x"], "a|pair", ["a|part1", "b|part1"]),
            ["c|x", "a|part1", "b|part1", "d|x"],
        )


class PairRenderTests(unittest.TestCase):
    def test_two_3_2_landscapes_make_an_exact_3_4_slide(self):
        first = Image.new("RGB", (1620, 1080), (200, 0, 0))
        second = Image.new("RGB", (1620, 1080), (0, 0, 200))
        out = render_pair(first, second, {"frame_enabled": False})
        self.assertEqual(out.size, (1620, 2160))
        self.assertEqual(out.getpixel((10, 10)), (200, 0, 0))
        self.assertEqual(out.getpixel((10, 2150)), (0, 0, 200))

    def test_frame_and_separator_have_the_same_thickness(self):
        config = {"frame_ratio": 0.04, "border_color": "#00FF00"}
        out = render_pair(Image.new("RGB", (1500, 1000), (200, 0, 0)), Image.new("RGB", (1500, 1000), (0, 0, 200)), config)
        height, border, inner, top, bottom = pair_layout(1500, config)
        self.assertEqual(out.size, (1500, height))
        self.assertEqual(height, 2000)
        self.assertEqual(inner, 1500 - 2 * border)
        self.assertEqual(border + top + border + bottom + border, height)
        x = out.width // 2
        for y in (0, border - 1, border + top, border + top + border - 1, height - 1):
            self.assertEqual(out.getpixel((x, y)), (0, 255, 0), y)
        self.assertEqual(out.getpixel((x, border)), (200, 0, 0))
        self.assertEqual(out.getpixel((x, border + top + border)), (0, 0, 200))
        self.assertEqual(out.getpixel((border - 1, height // 2)), (0, 255, 0))

    def test_frame_color_from_the_photos_uses_both(self):
        config = {"frame_ratio": 0.04, "border_color_mode": "dominant"}
        out = render_pair(Image.new("RGB", (900, 600), (250, 0, 0)), Image.new("RGB", (900, 600), (250, 0, 0)), config)
        self.assertEqual(out.getpixel((0, 0)), (250, 0, 0))

    def test_no_signature_and_no_blur_background(self):
        sig = Path(tempfile.mkdtemp()) / "sig.png"
        Image.new("RGBA", (200, 100), (255, 255, 255, 255)).save(sig)
        plain = render_pair(Image.new("RGB", (900, 600)), Image.new("RGB", (900, 600)), {})
        fancy = render_pair(Image.new("RGB", (900, 600)), Image.new("RGB", (900, 600)),
                            {"signature_path": str(sig), "landscape_fill_mode": "blur"})
        self.assertEqual(list(plain.getdata()), list(fancy.getdata()))


class PairPipelineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.a = make_image(self.dir, "a.jpg", (1500, 1000), (200, 0, 0))
        self.b = make_image(self.dir, "b.jpg", (1500, 1000), (0, 0, 200))
        self.c = make_image(self.dir, "c.jpg", (900, 1200))
        self.config = {"pairs": {str(self.a): str(self.b)}}

    def tearDown(self):
        self.tmp.cleanup()

    def test_planned_items_keep_slices_and_rotated_photo_but_not_the_upright_one(self):
        items = pipeline.planned_items([self.a, self.b, self.c], self.config)
        kinds = {kind for _, kind in items if _ == self.a}
        self.assertEqual(items[0], (self.a, "pair"))
        self.assertEqual(kinds, {"pair", "part1", "part2", "part2_with_sig"})
        self.assertEqual({kind for path, kind in items if path == self.b}, {"part1", "part2", "part2_with_sig"})
        self.assertEqual(items[-1], (self.c, "framed"))

    def test_without_pairs_nothing_changes(self):
        items = pipeline.planned_items([self.a, self.b], {})
        self.assertNotIn("pair", [kind for _, kind in items])

    def test_batch_writes_the_pair_and_the_other_images_of_both_photos(self):
        out = self.dir / "out"
        results = pipeline.process_batch([self.a, self.b, self.c], out, self.config, number_files=True)
        names = sorted(p.name for p in out.iterdir())
        self.assertEqual(len(names), 8)
        self.assertIn("01_a_pair.jpg", names)
        self.assertEqual([n for n in names if "part1_with_sig" in n], [])
        self.assertTrue(any(n.endswith("a_part2_with_sig.jpg") for n in names))
        self.assertTrue(any(n.endswith("b_part1.jpg") for n in names))
        self.assertTrue(any(n.endswith("c_framed.jpg") for n in names))
        self.assertEqual([r.status for r in results], ["ok", "ok", "ok"])
        with Image.open(out / "01_a_pair.jpg") as img:
            self.assertEqual(img.size[1] * 3, img.size[0] * 4)

    def test_excluded_pair_is_not_written(self):
        out = self.dir / "out"
        pipeline.process_batch([self.a, self.b], out, self.config, excluded={outputs.item_key(self.a, "pair")})
        names = [p.name for p in out.iterdir()]
        self.assertFalse(any("pair" in n for n in names))
        self.assertEqual(len(names), 6)

    def test_render_output_and_thumbnails_know_the_pair(self):
        self.assertEqual(outputs.render_outputs(self.a, self.config, 400)[0][0], "pair")
        self.assertIsNotNone(outputs.render_output(self.a, self.config, "pair", 400))
        self.assertIsNone(outputs.render_output(self.a, {}, "pair", 400))


class PairModelTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.a = make_image(self.dir, "a.jpg", (1500, 1000))
        self.b = make_image(self.dir, "b.jpg", (1500, 1000))
        self.c = make_image(self.dir, "c.jpg", (900, 1200))
        self.model = OrderModel([self.a, self.b, self.c])
        self.model.rebuild({}, [], lambda key, path: None)

    def tearDown(self):
        self.tmp.cleanup()

    def index(self, path, kind):
        return self.model.index_of(outputs.item_key(path, kind))

    def test_can_pair_two_different_landscapes_only(self):
        a1, a2, b1, c = self.index(self.a, "part1"), self.index(self.a, "part2"), self.index(self.b, "part1"), self.index(self.c, "framed")
        self.assertTrue(self.model.can_pair(a1, b1, {}))
        self.assertFalse(self.model.can_pair(a1, a2, {}))
        self.assertFalse(self.model.can_pair(a1, c, {}))

    def test_next_pair_target_skips_the_same_photo_and_portraits(self):
        a1 = self.index(self.a, "part1")
        first_of_b = next(i for i, tile in enumerate(self.model.tiles) if tile.source == self.b)
        self.assertEqual(self.model.next_pair_target(a1, {}), first_of_b)
        self.assertIsNone(self.model.next_pair_target(len(self.model.tiles) - 1, {}))

    def test_rebuild_with_a_pair_has_one_tile_with_its_partner(self):
        self.model.rebuild({"pairs": {str(self.a): str(self.b)}}, [], lambda key, path: None)
        tile = self.model.tiles[0]
        self.assertEqual((tile.kind, tile.partner), ("pair", self.b))
        self.assertEqual(len(self.model.tiles), 1 + 3 + 3 + 1)
        self.assertFalse(any(t.kind == "part1_with_sig" for t in self.model.tiles))
        self.assertFalse(self.model.pairable(0, {}))

    def test_cache_key_of_a_pair_depends_on_the_partner(self):
        key = outputs.item_key(self.a, "pair")
        one = cache_key(key, self.a, {"pairs": {str(self.a): str(self.b)}})
        two = cache_key(key, self.a, {"pairs": {str(self.a): str(self.c)}})
        self.assertNotEqual(one, two)


if __name__ == "__main__":
    unittest.main()
