# Examples

Small, synthetic examples for checking that the bundled tools run on your machine. They do not use any of the *Mist City · Chongqing* photographs or project records.

## Requirements

```bash
python -m pip install -r requirements.txt
```

Python 3.10+ is required. All examples work on Windows, macOS and Linux.

## 1. Contact sheet

```bash
python create-photo-flipbook-ui/scripts/make_contact_sheet.py \
  photo1.jpg photo2.jpg photo3.jpg --output out/contact-sheet.jpg
```

`--columns 2` fixes the grid width; otherwise a near-4:3 grid is chosen automatically.

## 2. Render a demo spread

```bash
python photo-zine-flipbook/scripts/render_spreads.py --demo out/demo.jpg
```

Output is a 1880×1254 synthetic spread. Fonts use `PHOTOBOOK_FONT_DIR` (and the per-font `PHOTOBOOK_FONT_SERIF`, `_SANS`, `_DISPLAY`, `_HAND`, `_MONO` variables) when present, and fall back to Pillow's default font when a font file is missing, so this command works on a clean machine.

## 3. Verify a book directory

Create a temporary book folder containing `book-data.js` and its page images under `assets/pages/`, then run:

```bash
python photo-zine-flipbook/scripts/verify_book.py path/to/book --page 940x1254
```

`verify_book.py` parses the JavaScript object literal in `book-data.js` directly (unquoted keys, comments, trailing commas and single/double quotes are supported), checks every referenced page exists inside `assets/pages/`, matches the expected dimensions, and reports duplicate spread ids. See [`sample_book_data.js`](sample_book_data.js) for a minimal valid structure.

## 4. Retouch an old page box

```bash
python photo-zine-flipbook/scripts/retouch_paper.py \
  --src cover-right.png --box 62,64,200,336 --paper 232,220,202 --out out/cleaned.jpg
```

`--box x0,y0,x1,y1` must be inside the source image; invalid arguments exit with a clear usage error.

## 5. Local preview

```bash
python -m http.server 4173 --bind 127.0.0.1 --directory path/to/book
```

Or on Windows: `powershell -File photo-zine-flipbook/scripts/serve_book.ps1 -Root path\to\book -Port 4185`.
Always preview over HTTP, never by opening `index.html` via `file://` (Three.js textures are blocked by CORS).

## 6. Run the test suite

```bash
python -m unittest discover -s tests -v
```

The suite creates synthetic images in temporary directories, exercises each script (including error paths), and checks the repository layout and portability rules.