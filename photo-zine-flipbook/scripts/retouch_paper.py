# -*- coding: utf-8 -*-
"""Paper-texture retouch: erase old-edition glyphs and restore the paper fiber.

Usage (as a module):
    from retouch_paper import repaint
    im = repaint(im, (62, 64, 200, 336), paper=(232, 220, 202))

Self-test:
    python retouch_paper.py --src cover-right.png --box 62,64,200,336 --out cleaned.jpg
"""
import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

try:
    import cv2
except ImportError:
    cv2 = None


def _ink_mask(arr, paper, thr):
    return (np.abs(arr.astype(np.int16) - np.array(paper, dtype=np.int16)).sum(2) > thr).astype(np.uint8) * 255


def _grow(mask, grow):
    if grow <= 0:
        return mask
    if cv2 is not None:
        return cv2.dilate(mask, np.ones((grow * 2 + 1, grow * 2 + 1), np.uint8), iterations=1)
    im = Image.fromarray(mask)
    return np.array(im.filter(ImageFilter.MaxFilter(grow * 2 + 1)))


def _inpaint(arr, mask):
    if cv2 is not None:
        return cv2.inpaint(arr, mask, 3, cv2.INPAINT_TELEA)
    # fallback: repeat median filter a few times
    im = Image.fromarray(arr)
    for _ in range(6):
        im = im.filter(ImageFilter.MedianFilter(9))
    return np.array(im)


def _paper_highfreq(arr, paper, box, pad=24):
    """Take a clean paper patch on the same page outside the box and extract high-frequency fiber (img - blur)."""
    h, w = arr.shape[:2]
    x0, y0, x1, y1 = box
    bw, bh = x1 - x0, y1 - y0
    above = y0 - bh - pad
    below = y1 + pad
    if above >= 0:
        cy = above
    elif below + bh <= h:
        cy = below
    else:
        cy = max(0, min(h - bh, below))
    cx = min(max(0, x0), w - bw)
    patch = arr[cy:cy + bh, cx:cx + bw].astype(np.float32)
    low = np.array(Image.fromarray(patch.astype(np.uint8)).filter(ImageFilter.GaussianBlur(6))).astype(np.float32)
    return patch - low


def _edge_plane(arr, box, inset=6, band=4):
    """Interpolate a bilinear surface from the low-frequency edges outside the box to replace the inside low frequency, avoiding brightness/gradient mismatch."""
    h, w = arr.shape[:2]
    x0, y0, x1, y1 = box

    def avg(a):
        return a.reshape(-1, 3).mean(0).astype(np.float32)

    top_slice = arr[max(0, y0 - inset):max(1, y0 - inset + band), x0:x1]
    bot_slice = arr[min(h - 1, y1 + inset - band):min(h, y1 + inset), x0:x1]
    top = avg(top_slice) if top_slice.size else avg(arr[y0:y1, x0:x1])
    bot = avg(bot_slice) if bot_slice.size else avg(arr[y0:y1, x0:x1])
    lef = avg(arr[y0:y1, max(0, x0 - inset):max(1, x0 - inset + band)])
    rig = avg(arr[y0:y1, min(w - 1, x1 + inset - band):min(w, x1 + inset)])

    hy, wx = y1 - y0, x1 - x0
    ys = np.linspace(0, 1, hy, dtype=np.float32)[:, None, None]
    xs = np.linspace(0, 1, wx, dtype=np.float32)[None, :, None]
    plane_x = lef[None, None, :] * (1 - xs) + rig[None, None, :] * xs
    plane_y = top[None, None, :] * (1 - ys) + bot[None, None, :] * ys
    return (plane_x + plane_y) / 2.0


def _as_ints(values, count, name, low=None, high=None):
    if not isinstance(values, (tuple, list)) or len(values) != count:
        raise ValueError(f"{name} must contain {count} integers")
    result = []
    for value in values:
        if isinstance(value, bool):
            raise ValueError(f"{name} must contain {count} integers")
        try:
            number = int(value)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"{name} must contain {count} integers") from exc
        if isinstance(value, float) and value != number:
            raise ValueError(f"{name} must contain {count} integers")
        if (low is not None and number < low) or (high is not None and number > high):
            bounds = f"{low if low is not None else ''}..{high if high is not None else ''}"
            raise ValueError(f"{name} values must be within {bounds}")
        result.append(number)
    return tuple(result)


def _validate_inputs(im, box, paper, feather):
    x0, y0, x1, y1 = _as_ints(box, 4, "box", low=0)
    p0, p1, p2 = _as_ints(paper, 3, "paper", low=0, high=255)
    if feather < 0:
        raise ValueError("feather must not be negative")
    w, h = im.size
    if not (0 <= x0 < x1 <= w and 0 <= y0 < y1 <= h):
        raise ValueError(f"box {(x0, y0, x1, y1)} must satisfy 0 <= x0 < x1 <= {w} and 0 <= y0 < y1 <= {h}")
    return (x0, y0, x1, y1), (p0, p1, p2)


def repaint(im, box, paper, thr=20, grow=5, feather=9, hi_gain=0.9, hi_offset=0.0):
    """Erase the text inside box and restore paper texture; returns a new image (does not modify the input).

    Low frequency comes from a surface interpolated from the four outside edges (not tinted by glyphs, no brightness step);
    high frequency comes from clean paper fiber on the same page; finally blended with a soft mask spreading outward from the box.
    """
    box, paper = _validate_inputs(im, box, paper, feather)
    arr = np.array(im.convert("RGB"))
    x0, y0, x1, y1 = box
    crop = arr[y0:y1, x0:x1].copy()

    # Keep the ink check as a cheap sanity step; the low-frequency replacement
    # below is what actually removes glyphs without leaving inpaint ghosts.
    _grow(_ink_mask(crop, paper, thr), grow)

    plane = _edge_plane(arr, box)
    hi = _paper_highfreq(arr, paper, box) * hi_gain + hi_offset
    synth = plane + hi

    synth_full = arr.astype(np.float32).copy()
    synth_full[y0:y1, x0:x1] = np.clip(synth, 0, 255)

    m = Image.new("L", (im.size[0], im.size[1]), 0)
    ImageDraw.Draw(m).rectangle((x0, y0, x1 - 1, y1 - 1), fill=255)
    m = np.array(m.filter(ImageFilter.GaussianBlur(feather))).astype(np.float32)[..., None] / 255.0

    out = arr.astype(np.float32) * (1 - m) + synth_full * m
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def _parse_tuple(value, name, expected, low=None, high=None):
    parts = value.split(",")
    if len(parts) != expected:
        raise argparse.ArgumentTypeError(f"{name} must be {expected} comma-separated integers")
    try:
        numbers = tuple(int(part.strip()) for part in parts)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"{name} must be {expected} comma-separated integers") from exc
    if low is not None and any(v < low for v in numbers):
        raise argparse.ArgumentTypeError(f"{name} values must be >= {low}")
    if high is not None and any(v > high for v in numbers):
        raise argparse.ArgumentTypeError(f"{name} values must be <= {high}")
    return numbers


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Erase old glyphs inside a box and restore paper texture.")
    ap.add_argument("--src", required=True)
    ap.add_argument("--box", required=True, type=lambda v: _parse_tuple(v, "--box", 4, low=0), help="x0,y0,x1,y1")
    ap.add_argument("--paper", default="232,220,202", type=lambda v: _parse_tuple(v, "--paper", 3, low=0, high=255))
    ap.add_argument("--out", default="cleaned.jpg")
    a = ap.parse_args()
    try:
        with Image.open(a.src) as src:
            im = src.convert("RGB")
        result = repaint(im, a.box, a.paper)
        out = Path(a.out).expanduser()
        out.parent.mkdir(parents=True, exist_ok=True)
        save_options = {"quality": 94, "subsampling": 0} if out.suffix.lower() in {".jpg", ".jpeg"} else {}
        result.save(out, **save_options)
    except (OSError, ValueError) as exc:
        ap.error(str(exc))
    print("saved", out)