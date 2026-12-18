"""Paires de paysages dans la grille d'ordre : associer deux photos (glisser-déposer, bouton ou menu), dissocier,
inverser. Ne dessine rien : modifie l'ordre et les paires, puis demande à la grille de se refaire."""
from typing import TYPE_CHECKING, Dict, List, Optional, Tuple

from rkarrousel.i18n import t
from rkarrousel.outputs import item_key
from rkarrousel.pairs import PAIR_KIND, REPLACED_KIND, order_with_pair, order_without_pair
from rkarrousel.pipeline import planned_items

if TYPE_CHECKING:  # pragma: no cover
    from rkarrousel.gui.order.view import OrderView


class PairController:
    def __init__(self, view: "OrderView"):
        self.view = view

    @property
    def enabled(self) -> bool:
        return self.view.on_pairs is not None

    def can_pair(self, source: int, target: int) -> bool:
        view = self.view
        return self.enabled and view.model.can_pair(source, target, view.config_snapshot)

    def _target(self) -> Optional[int]:
        model = self.view.model
        return None if model.selected is None else model.next_pair_target(model.selected, self.view.config_snapshot)

    def controls(self, tile) -> Tuple[str, bool, bool]:
        """(texte du bouton, bouton utilisable, « Inverser » utilisable) pour la vignette sélectionnée."""
        is_pair = bool(tile and tile.kind == PAIR_KIND)
        label = t("order_unpair") if is_pair else t("order_pair_next")
        usable = self.enabled and bool(tile) and (is_pair or self._target() is not None)
        return label, usable, self.enabled and is_pair

    def _pairs(self) -> Dict[str, str]:
        return dict(self.view.config_snapshot.get("pairs") or {})

    def _apply(self, pairs: Dict[str, str], order: List[str]) -> None:
        """Enregistre les paires, recalcule les réglages (qui les contiennent) puis refait la grille dans `order`."""
        view = self.view
        view.on_pairs(pairs)
        view.config_snapshot = dict(view.get_config())
        view.start(order)

    def pair_tiles(self, source: int, target: int) -> None:
        """Empile deux photos paysage sur un slide (celle qui vient avant en haut) ; il prend la place de la première."""
        if not self.can_pair(source, target):
            return
        view = self.view
        first, second = (view.model.tiles[i].source for i in sorted((source, target)))
        pairs = self._pairs()
        pairs[str(first)] = str(second)
        key = item_key(first, PAIR_KIND)
        self._apply(pairs, order_with_pair(view.model.keys(), str(first), str(second), key))
        self._select(key)

    def pair_selected(self) -> None:
        """Bouton / menu : une paire se dissocie ; une photo paysage s'associe à la suivante qui peut l'être."""
        model = self.view.model
        tile = model.selected_tile()
        if tile is None or not self.enabled:
            return
        if tile.kind == PAIR_KIND:
            self.unpair(tile)
        elif self._target() is not None:
            self.pair_tiles(model.selected, self._target())

    def unpair(self, tile) -> None:
        view = self.view
        pairs = self._pairs()
        pairs.pop(str(tile.source), None)
        natural = planned_items(view.files, {**view.config_snapshot, "pairs": pairs})
        mine = [item_key(path, kind) for path, kind in natural
                if path in (tile.source, tile.partner) and kind == REPLACED_KIND]
        self._apply(pairs, order_without_pair(view.model.keys(), tile.key, mine))
        if mine:
            self._select(mine[0])

    def swap_pair(self) -> None:
        """Inverse les deux photos d'une paire (celle du haut passe en bas)."""
        view = self.view
        tile = view.model.selected_tile()
        if tile is None or tile.kind != PAIR_KIND or not self.enabled:
            return
        pairs = self._pairs()
        pairs.pop(str(tile.source), None)
        pairs[str(tile.partner)] = str(tile.source)
        key = item_key(tile.partner, PAIR_KIND)
        self._apply(pairs, order_without_pair(view.model.keys(), tile.key, [key]))
        self._select(key)

    def _select(self, key: str) -> None:
        index = self.view.model.index_of(key)
        if index is not None:
            self.view.select(index)
