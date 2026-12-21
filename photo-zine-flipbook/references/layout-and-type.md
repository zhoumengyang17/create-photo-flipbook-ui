# Layout and Typography

## Canvas and constants

```python
W, H = 1880, 1254      # spread master
MID = 940              # spine center line; split pages 940×1254
PAGE_SHIFT = 0         # global page-number offset after inserted pages (spreads)

PAPER   = (242,236,224)   # mist-white paper
CHAR    = (17,17,16)      # ink-black page background
INK     = (28,26,23)
INK_SOFT= (82,74,64)
AMBER   = (198,124,61)    # the only accent color
WHITE   = (244,239,229)
MUTED   = (150,140,124)   # small text/dates
```

## Fonts

| Purpose | Default file |
|---|---|
| Handwritten title, handwritten lines | `hanyihuangkexingshufan.ttf` (`PHOTOBOOK_FONT_HAND`) |
| Body text, epigraphs | `NotoSerifSC-VF.ttf` (`PHOTOBOOK_FONT_SERIF`) |
| Bold black display titles | `sanjiheisongtijicu.ttf` (`PHOTOBOOK_FONT_DISPLAY`) |
| Small text, captions, dates | `NotoSansSC-VF.ttf` (`PHOTOBOOK_FONT_SANS`) |
| Numbers, timecodes | `consola.ttf` / `consolab.ttf` (`PHOTOBOOK_FONT_MONO`) |

On Windows the default directory is `C:\Windows\Fonts`; set `PHOTOBOOK_FONT_DIR` to another directory on macOS/Linux (or to bundle fonts with a project), or override individual fonts with the `PHOTOBOOK_FONT_*` variables above. Missing fonts fall back to Pillow's default font so the renderer still runs on a clean machine.

**Pitfall**: font paths are strings; to get a sized font you must call `F(FONT_HAND, 54)`; writing `FONT_HAND(54)` raises TypeError.

## Font sizes (on the 1880×1254 canvas)

| Element | Size | Color |
|---|---|---|
| Vertical title | 184 | INK |
| Chapter heading | 40 | INK |
| Bottom strip body | 26–28 | WHITE on dark, INK on light |
| Body over full-bleed image | 26 | (243,236,223) + 1px stroke |
| Handwritten line | 54 | AMBER |
| Caption stamp | 10 | light over dark areas, INK_SOFT over paper |
| Page number | 10 (mono) | (118,106,90) on light, (206,196,180) on dark |
| Date | 9 (mono) | MUTED |

## Layout key points

- **Never put text on a photo with a color block behind it**. Either leave paper space, or press the text into the image's dark area (may add a 1px dark stroke). A beige patch over a photo looks like a sticker; the user will ask to remove it.
- **Full-bleed page**: image cover-cropped to fill, `numpy` bottom gradient darkening (`alpha = clip((y-y0)*k, 0, max)`), body text over the dark lower-right, right-aligned to `x=1822`.
- **Diptych page**: two images 940 wide each, 1px `(158,143,120)` line in the middle; bottom 134px paper/ink text strip.
- **Vertical text**: per-character `d.text` stepping down, letter spacing via `gap` parameter (title gap 188, handwritten gap 140).
- **Page numbers**: `2*k+1` (left), `2*k+2` (right); k = spread index + PAGE_SHIFT.

## Splitting pages

```python
spread.crop((0,0,940,1254)).save(f"{sid}-left.jpg", quality=92, optimize=True)
spread.crop((940,0,1880,1254)).save(f"{sid}-right.jpg", quality=92, optimize=True)
```

Page numbers are painted into pixels — after inserting pages the whole book must be re-rendered.