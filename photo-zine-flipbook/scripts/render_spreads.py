# -*- coding: utf-8 -*-
"""Spread rendering skeleton (1880×1254 / center line 940 / split pages 940×1254).

Real-project usage: copy this file to work_<ver>/cqbuild.py, read PLAN from plan_<ver>.py,
pick a/b per spread per choices.json, call getattr(book, LAYOUTS[layout])().

Self-test: python render_spreads.py --demo demo.jpg
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, MID = 1880, 1254, 940
PAGE_SHIFT = 0

PAPER = (242, 236, 224)
CHAR = (17, 17, 16)
INK = (28, 26, 23)
INK_SOFT = (82, 74, 64)
AMBER = (198, 124, 61)
WHITE = (244, 239, 229)
MUTED = (150, 140, 124)

FONT_DIR = os.environ.get("PHOTOBOOK_FONT_DIR", r"C:\Windows\Fonts" if os.name == "nt" else "")
FONT_SERIF = os.environ.get("PHOTOBOOK_FONT_SERIF", os.path.join(FONT_DIR, "NotoSerifSC-VF.ttf"))
FONT_SANS = os.environ.get("PHOTOBOOK_FONT_SANS", os.path.join(FONT_DIR, "NotoSansSC-VF.ttf"))
FONT_DISPLAY = os.environ.get("PHOTOBOOK_FONT_DISPLAY", os.path.join(FONT_DIR, "sanjiheisongtijicu.ttf"))
FONT_HAND = os.environ.get("PHOTOBOOK_FONT_HAND", os.path.join(FONT_DIR, "hanyihuangkexingshufan.ttf"))
FONT_MONO = os.environ.get("PHOTOBOOK_FONT_MONO", os.path.join(FONT_DIR, "consola.ttf"))

_cache = {}


def F(path, size):
    """Font paths are strings; to get a sized font you must call F(FONT_X, size), never FONT_X(size).

    Missing fonts fall back to Pillow's default font so the renderer stays portable
    across Windows, macOS and Linux, and overrides are available through PHOTOBOOK_FONT_*.
    """
    key = (path, size)
    if key not in _cache:
        try:
            _cache[key] = ImageFont.truetype(path, size)
        except OSError:
            try:
                _cache[key] = ImageFont.load_default(size=size)
            except TypeError:  # Pillow 10.0
                _cache[key] = ImageFont.load_default()
    return _cache[key]


def fit(im, box, center=(0.5, 0.5), zoom=1.0):
    """Cover crop: keep aspect ratio and fill the box."""
    w, h = box[2] - box[0], box[3] - box[1]
    sw, sh = im.size
    s = max(w / sw, h / sh) * zoom
    nw, nh = max(1, int(sw * s + 0.5)), max(1, int(sh * s + 0.5))
    im = im.resize((nw, nh), Image.Resampling.LANCZOS)
    x0 = int((nw - w) * center[0])
    y0 = int((nh - h) * center[1])
    return im.crop((x0, y0, x0 + w, y0 + h))


def text_block(d, xy, text, font_path, size, fill, maxw, maxh, lh, gap=0):
    """Wrap lines by character width."""
    f = F(font_path, size)
    lines, cur = [], ""
    for ch in text.replace("\\n", "\n"):
        if ch == "\n":
            lines.append(cur)
            cur = ""
            continue
        if d.textlength(cur + ch, font=f) > maxw:
            lines.append(cur)
            cur = ch
        else:
            cur += ch
    lines.append(cur)
    y = xy[1]
    for ln in lines:
        if y + lh > xy[1] + maxh:
            break
        d.text((xy[0], y), ln, font=f, fill=fill)
        y += lh + gap


class Book:
    def __init__(self, item, idx, page_shift=None):
        self.it = item
        self.k = idx + (PAGE_SHIFT if page_shift is None else page_shift)
        self.dark = bool(item.get("dark"))
        self.bw = bool(item.get("bw"))
        self.imgs = item.get("imgs", [])
        self.cv = Image.new("RGB", (W, H), CHAR if self.dark else PAPER)
        self.d = ImageDraw.Draw(self.cv)

    # ---- basics ----
    def photo(self, im, box, center=(0.5, 0.45), keyline=False):
        if im is None:
            return
        self.cv.paste(fit(im, box, center), (box[0], box[1]))
        if keyline:
            self.d.rectangle(box, outline=(50, 44, 36), width=1)

    def img_at(self, i, box, center=(0.5, 0.45), keyline=False):
        if i < len(self.imgs):
            im = self.imgs[i]
            if isinstance(im, (str, os.PathLike)):
                with Image.open(im) as source:
                    im = source.convert("RGB")
            self.photo(im, box, center, keyline)

    def pnum(self, light=False):
        c = (206, 196, 180) if light else ((198, 124, 61) if self.dark else (118, 106, 90))
        self.d.text((50, 1207), f"{2 * self.k + 1:02d}", font=F(FONT_MONO, 10), fill=c)
        self.d.text((1830, 1207), f"{2 * self.k + 2:02d}", font=F(FONT_MONO, 10), fill=c, anchor="ra")

    def date(self, color=None, y=1207):
        self.d.text((MID, y), self.it.get("date", ""), font=F(FONT_MONO, 9),
                    fill=color or MUTED, anchor="ma")

    # ---- layouts ----
    def lay_title(self):
        d = self.d
        d.text((68, 62), "PHOTOBOOK / 2026.03", font=F(FONT_MONO, 10), fill=MUTED)
        d.text((92, 160), self.it.get("text", "").split("\n")[0], font=F(FONT_DISPLAY, 96), fill=INK)
        d.line((94, 704, 356, 704), fill=AMBER, width=2)
        self.img_at(0, (MID, 0, W, H), center=(0.5, 0.42))
        d.line((939, 0, 939, H), fill=(35, 32, 28), width=2)
        # caption sits in the photo's dark area — no backing block
        d.text((1864, 1181), self.it.get("stamp", ""), font=F(FONT_SANS, 10),
               fill=(236, 229, 215), anchor="ra")
        self.pnum(light=True)

    def lay_cinema(self):
        img_h = 1104
        self.img_at(0, (0, 0, W, img_h), center=(0.5, 0.40), keyline=False)
        self.d.line((0, img_h, W, img_h), fill=(30, 28, 24), width=2)
        self.band(img_h, CHAR if self.dark else PAPER, WHITE if self.dark else INK, 28, 1500)

    def band(self, y0, bg, fg, size, maxw):
        self.d.rectangle((0, y0, W, H), fill=bg)
        text_block(self.d, (64, y0 + 22), self.it.get("text", ""), FONT_SERIF, size, fg,
                   maxw, H - y0 - 52, int(size * 1.42), 8)
        c = (206, 196, 180) if self.dark else (118, 106, 90)
        self.d.text((50, 1228), f"{2 * self.k + 1:02d}", font=F(FONT_MONO, 10), fill=c)
        self.d.text((1830, 1228), f"{2 * self.k + 2:02d}", font=F(FONT_MONO, 10), fill=c, anchor="ra")
        self.date(color=fg, y=1228)

    def lay_duo_dark(self):
        self.dark = True
        self.cv.paste(Image.new("RGB", (W, 1104), CHAR), (0, 0))
        self.img_at(0, (0, 0, MID, 1104), center=(0.5, 0.42))
        self.img_at(1, (MID, 0, W, 1104), center=(0.5, 0.42))
        self.d.line((939, 0, 939, 1104), fill=(158, 143, 120), width=1)
        self.band(1104, CHAR, WHITE, 28, 1500)

    def lay_full_bleed_text(self):
        import numpy as np
        self.img_at(0, (0, 0, W, H), center=(0.5, 0.46))
        arr = np.asarray(self.cv).astype(np.float32)
        ys = np.arange(H, dtype=np.float32)
        alpha = np.clip((ys - 880.0) * 0.00078, 0.0, 0.74)[:, None, None]
        arr = arr * (1 - alpha) + np.array([11, 10, 8], dtype=np.float32) * alpha
        self.cv = Image.fromarray(np.clip(arr, 0, 255).astype("uint8"))
        d = self.d = ImageDraw.Draw(self.cv)
        y = 1104
        for ln in self.it.get("text", "").split("\n"):
            d.text((1822, y), ln, font=F(FONT_SERIF, 26), fill=(243, 236, 223),
                   anchor="ra", stroke_width=1, stroke_fill=(14, 13, 11))
            y += 42
        self.pnum(light=True)
        self.date(color=(176, 166, 150))

    def lay_last(self):
        d = self.d
        d.text((60, 82), self.it.get("text", ""), font=F(FONT_DISPLAY, 40), fill=INK)
        d.line((60, 144, 500, 144), fill=AMBER, width=2)
        text_block(d, (60, 190), self.it.get("long", ""), FONT_SERIF, 16, INK, 760, 700, 27, 12)
        d.text((60, 940), self.it.get("hand", ""), font=F(FONT_HAND, 54), fill=AMBER)
        bg = self.it.get("bg")
        if bg:
            with Image.open(bg) as source:
                bg_image = source.convert("RGB")
            self.cv.paste(fit(bg_image, (MID, 0, W, H), (0.5, 0.5)), (MID, 0))
        else:
            self.img_at(0, (MID, 0, W, H), center=(0.5, 0.44))
        d.line((939, 0, 939, H), fill=(35, 32, 28), width=2)
        d.text((1864, 1181), self.it.get("stamp", ""), font=F(FONT_SANS, 10),
               fill=(236, 229, 215), anchor="ra")
        self.pnum(light=True)


LAYOUTS = {
    "title": "lay_title", "cinema": "lay_cinema", "duo_dark": "lay_duo_dark",
    "full_bleed_text": "lay_full_bleed_text", "last": "lay_last",
}


def split_pages(spread, out_dir, sid):
    os.makedirs(out_dir, exist_ok=True)
    spread.crop((0, 0, MID, H)).save(os.path.join(out_dir, f"{sid}-left.jpg"), quality=92, optimize=True)
    spread.crop((MID, 0, W, H)).save(os.path.join(out_dir, f"{sid}-right.jpg"), quality=92, optimize=True)


def _demo(out):
    import numpy as np
    rng = np.random.default_rng(7)
    imgs = []
    for i in range(2):
        a = np.zeros((900, 1200, 3), dtype=np.uint8)
        a[:, :, 0] = np.linspace(20, 90, 1200)[None, :]
        a[:, :, 1] = np.linspace(30, 60, 900)[:, None]
        a[:, :, 2] = 70 + rng.integers(0, 25, (900, 1200))
        imgs.append(Image.fromarray(a))
    item = dict(text="This is the bottom strip: one line of caption.\nSecond line.", date="03.05 · 20:13",
                opts=dict(), layout="cinema", imgs=imgs)
    b = Book(item, 0)
    b.lay_cinema()
    out_dir = os.path.dirname(os.path.abspath(out))
    os.makedirs(out_dir, exist_ok=True)
    save_kwargs = {"quality": 93} if os.path.splitext(out)[1].lower() in {".jpg", ".jpeg"} else {}
    b.cv.save(out, **save_kwargs)
    print("demo saved", out, b.cv.size)


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "--demo":
        _demo(sys.argv[2] if len(sys.argv) > 2 else "demo.jpg")
    else:
        print(__doc__)
