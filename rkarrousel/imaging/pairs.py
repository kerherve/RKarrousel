"""Rendu d'une paire de paysages : deux photos empilées dans un cadre, séparées par une ligne de l'épaisseur du cadre.
Pas de signature ni de fond flou : les photos remplissent tout le slide."""
from typing import Tuple

from PIL import Image

from rkarrousel.config import border_color_of, frame_ratio_of
from rkarrousel.formats import border_px_for, output_format_of
from rkarrousel.imaging.colors import resolve_photo_colors


def pair_layout(width: int, config: dict) -> Tuple[int, int, int, int, int]:
    """(hauteur du slide, cadre, largeur utile, hauteur de la photo du haut, hauteur de celle du bas) pour un slide de
    `width` pixels : le slide a exactement le format de sortie, le cadre suit la règle des autres images (fraction de la
    largeur du contenu) et le séparateur a la même épaisseur."""
    tw, th = output_format_of(config)
    height = int(round(width * th / tw))
    ratio = frame_ratio_of(config)
    border = border_px_for(width / (1 + 2 * ratio), ratio) if ratio > 0 else 0
    inner = width - 2 * border
    free = height - 3 * border
    top = free // 2
    return height, border, inner, top, free - top


def _cover(img: Image.Image, width: int, height: int) -> Image.Image:
    """La photo remplit exactement width × height : réduite puis rognée au centre."""
    if img.mode != "RGB":
        img = img.convert("RGB")
    scale = max(width / img.width, height / img.height)
    size = (max(width, int(round(img.width * scale))), max(height, int(round(img.height * scale))))
    resized = img.resize(size, Image.Resampling.LANCZOS)
    left, top = (size[0] - width) // 2, (size[1] - height) // 2
    return resized.crop((left, top, left + width, top + height))


def render_pair(first: Image.Image, second: Image.Image, config: dict) -> Image.Image:
    """Slide de deux paysages, `first` en haut. La couleur du cadre se règle comme pour les autres images ; si elle
    est tirée de la photo, elle l'est des deux photos ensemble."""
    width = min(first.width, second.width)
    height, border, inner, top_h, bottom_h = pair_layout(width, config)
    top, bottom = _cover(first, inner, top_h), _cover(second, inner, bottom_h)
    stack = Image.new("RGB", (inner, top_h + bottom_h))
    stack.paste(top, (0, 0))
    stack.paste(bottom, (0, top_h))
    color = border_color_of(resolve_photo_colors(stack, config))
    canvas = Image.new("RGB", (width, height), color)
    canvas.paste(top, (border, border))
    canvas.paste(bottom, (border, 2 * border + top_h))
    return canvas
