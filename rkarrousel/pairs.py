"""Paires de paysages : deux photos paysage empilées sur un seul slide. Règles sans graphisme : quelles photos
peuvent être jumelées, quelles paires sont valides pour un lot, clé et ordre des images."""
from pathlib import Path
from typing import Callable, Dict, Iterable, List, Sequence, Tuple

from rkarrousel.formats import detect_ratio_type, output_format_of

PAIR_KIND = "pair"  # type d'image d'une paire ; elle est rangée sous la première photo
REPLACED_KIND = "part1_with_sig"  # la photo entière « droite » : la paire en tient lieu ; tranches et photo pivotée restent
LANDSCAPE_TYPES = ("landscape_2_3", "landscape_other")


def is_pairable(width: int, height: int, config: dict) -> bool:
    """Seules les photos paysage (3:2 ou plus larges) s'empilent : deux paysages 3:2 font un slide 3:4 exact."""
    return detect_ratio_type(width, height, output_format_of(config)) in LANDSCAPE_TYPES


def raw_pairs(config: dict) -> Dict[str, str]:
    """Paires demandées (`pairs` : première photo → seconde), sans les valider."""
    value = config.get("pairs")
    if not isinstance(value, dict):
        return {}
    return {str(a): str(b) for a, b in value.items() if a and b and str(a) != str(b)}


def active_pairs(
    files: Iterable[Path], config: dict, size_of: Callable[[Path], Tuple[int, int]]
) -> Dict[str, str]:
    """Paires applicables à ce lot : les deux photos y figurent, sont paysage et n'appartiennent à aucune autre paire."""
    present = {str(path): path for path in files}
    used: set = set()
    result: Dict[str, str] = {}
    for first, second in raw_pairs(config).items():
        if first not in present or second not in present or first in used or second in used:
            continue
        try:
            if not all(is_pairable(*size_of(present[p]), config) for p in (first, second)):
                continue
        except Exception:
            continue
        result[first] = second
        used.update((first, second))
    return result


def partner_of(config: dict, path) -> str:
    """Seconde photo de la paire dont `path` est la première, sinon ''."""
    return raw_pairs(config).get(str(path), "")


def source_of_key(key: str) -> str:
    """Chemin de la photo d'une clé d'image (`chemin|type`)."""
    return key.rpartition("|")[0]


def order_with_pair(order: Sequence[str], first: str, second: str, new_key: str) -> List[str]:
    """Ordre après avoir jumelé : la paire se place à l'endroit de la première image de la première photo, et prend la
    place de la photo entière « droite » des deux photos ; leurs autres images ne bougent pas."""
    replaced = {f"{first}|{REPLACED_KIND}", f"{second}|{REPLACED_KIND}"}
    result: List[str] = []
    placed = False
    for key in order:
        if not placed and source_of_key(key) == first:
            result.append(new_key)
            placed = True
        if key not in replaced:
            result.append(key)
    return result if placed else result + [new_key]


def order_without_pair(order: Sequence[str], old_key: str, new_keys: Sequence[str]) -> List[str]:
    """Ordre après avoir dissocié : les images qui reviennent (photos entières « droites ») prennent la place de la paire."""
    result: List[str] = []
    for key in order:
        result.extend(new_keys if key == old_key else [key])
    return result
