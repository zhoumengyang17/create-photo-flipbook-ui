# Pixel-Level Replica of an Old Cover

When the user says "the cover must be exactly the same as some edition, only change the title", this is the only correct way.

## 1. Find the right base image (the most critical step)

One edition usually has two sets of "covers":

| Asset | What it is | Usable? |
|---|---|---|
| `assets_vN/spreads/cover_vN.jpg` | top-down composite of the book shell, with 20–30px desk white on all sides | **No**. Stuck on the 3D cover board it becomes a ring of white edge |
| `book_vN/assets/pages/cover-right.png` | the cover page the web book actually uses, paper fills to the edge | **Use this** |
| `book_vN/assets/pages/cover-left.png` | the back cover page the web book actually uses | Use for the back cover |

How to tell: `probe` the mean of the four edges. `row y=0` at 241,241,241 neutral gray-white = background; `y=40` at 235,224,208 warm paper = page.

## 2. Measure the target text box

```python
# find text bbox: difference from paper color > threshold, take row/col range
paper = (232,220,202)
mask = (|img-paper|.sum(2) > 30)
bbox = (cols.min(), rows.min(), cols.max(), rows.max())
```

Record: title bbox, date string bbox (split digit segment and Chinese segment — different widths), paper color, ink color (sample the deepest glyph pixel, usually `(66,58,47)`, not pure black).

## 3. Erase text and restore paper (`scripts/retouch_paper.py`)

Flow:
1. `inpaint` the glyphs inside the target box (`cv2.inpaint` TELEA, `thr≈20`, `grow≈5`).
2. Low frequency: `GaussianBlur(sigma≈9)` on the inpaint result. **Do not use the inpaint pixels directly** — TELEA skews bright and leaves white blotches.
3. High frequency: take `img - blur(img)` from an empty paper patch on the same page, overlay that fiber layer back onto the low frequency.
4. Replace the whole box (not only glyph pixels), feather the box edge 5px, finally align brightness (box mean matches surrounding paper).

Replacing only glyph pixels leaves a pale gray ghost outline of the old glyphs, obvious when zoomed. Whole-box replacement + feathering is clean.

## 4. Write the text

- Handwritten font: `F(FONT_HAND, 112)`, per-character vertical, `gap=140`, start point inset 18px from the target bbox top-left.
- Printed font: use `draw_fitted` — derive the font size backwards from the target ink box, render to a temp image, measure bbox, then scale and paste back. That way glyph width/height match the old edition (e.g. digits 61×21, Chinese 67×26).
- Ink color not pure black — use the sampled `(66,58,47)`; keep a little paper texture in the glyph core (overlay the paper fiber image on the text at `opacity≈0.35`).

## 5. Sealing white edges (crop residue at page top/left)

Old pages often have 2–9px neutral white (`243,243,243`) at the top and 0–9px at the left. On the 3D board `wrapBlur` stretches it into a bright edge.

Method: mirror-seal the paper — flip the paper band at `y=8..16` onto `y=0..8`, same on the left; then blur horizontally 3px to hide the seam. After sealing, all four edges should measure as paper color, not 250 white.

## 6. What the remaining "white" in 3D is

- **Page-edge cut**: `ribbonGeometry()` in `book.js` colors with `EDGE_TINTS`, default cool and bright (`#f6efe2`). Change to one notch warmer and darker (`#e9e0cf … #ded3c1`) — less glaring, but don't push to gray or it looks like dirty paper.
- **Board-edge highlight**: the rounded-corner reflection of `BEV=0.0045` is part of physical book structure — no fix, don't try to solve it in image editing.
- When the user says "still a ring of white edge", first `probe` separately: image edge, cut-edge strip, desk — then decide which layer to change.

## 7. Self-check after the replica

- Flat: difference between new and old versions (`ImageChops.difference`) should be only in the title/date area.
- 3D: screenshot zoomed 4× at the top and left cover edges — no non-paper strip wider than 1px.