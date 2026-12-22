"""Smart center-weighted batch aspect-ratio converter for creators."""
from typing import Tuple


def compute_crop_box(src_w: int, src_h: int, target_w: int, target_h: int) -> Tuple[int, int, int, int]:
    src_ratio = src_w / max(src_h, 1)
    tgt_ratio = target_w / max(target_h, 1)
    if src_ratio > tgt_ratio:
        new_w = int(round(src_h * tgt_ratio))
        x0 = (src_w - new_w) // 2
        return (x0, 0, x0 + new_w, src_h)
    new_h = int(round(src_w / tgt_ratio))
    y0 = (src_h - new_h) // 2
    return (0, y0, src_w, y0 + new_h)
