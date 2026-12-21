---
name: photo-zine-flipbook
license: MIT
description: >-
  Make editorial photobooks (zine/photobook) from local real photographs and
  deliver a flip-through 3D web book; also for pixel-level cover replica of an
  old edition, fixing white borders left by cropping, turning a page into a
  full-bleed image, editing page copy and re-rendering page by page. Trigger
  scenarios: selecting and laying out pages from a local photo library,
  rendering spread masters, splitting pages and assembling a WebGL flipbook,
  porting an old cover "exactly" while changing only the title/place name, user
  says "还是有一圈白边" "这页太突兀" "把第 X 到 Y 页的字改成…".
compatibility: >-
  Python 3.10+ with Pillow and numpy (opencv-python optional for
  retouch_paper.py); PowerShell 7+ on Windows for serve_book.ps1; preview
  requires a local HTTP server (file:// fails CORS).
---

# Photo Zine / Flipbook

Turn a pile of local photographs into a flippable 3D web book, and make sure every page can be precisely re-rendered after the user names it for edits.

## 0. Iron rules

- **Use AI images sparingly** (unless the user explicitly asks). By default no less than 80% of the book is real original photographs.
- **Master 1880×1254, split pages 940×1254** (spread center line 940). All layouts are composed on this canvas.
- **Change the filename whenever any image changes** (`x.jpg` → `x-29.jpg`), then bump `book-data.js?v=` in `index.html`. `Cache-Control: no-store` does not get around the browser's memory cache.
- **Never overwrite historical versions**: save new versions as `book_vN`, create a new `serve_vN.ps1` on a new port.
- Re-render only the page that changed — never re-run the whole book to change one sentence.

## 1. Workflow

### 1.1 Build the material pool
1. Scan directories to generate `pool_<name>.csv`: `key,path,exif_datetime,w,h`. Key is `prefix_filename` (`A_IMG_3947`, `S05_IMG_1234`, `P_IMG_4090`); prefixes distinguish source directories, phone attachments get their own prefix.
2. Build a thumbnail cache and contact sheets (one 6-column sheet per 40 images), eyeball each, and write into a "content map": time, place, picture, usable emotional notes.
3. Phone attachment EXIF dates are often fake — mark them separately, don't sort by them.

### 1.2 Set direction, lay out pages
- First write one theme sentence (e.g. the daytime fog hides the city, the night lights give it back), then divide into movements, then lay out pages.
- `sequence-plan-<ver>.md`: one line per spread, `sid / time / movement / image keys / layout / copy`.
- `plan_<ver>.py`: the same table machine-readable, two candidates `opts.a` / `opts.b` per spread, fields `sid,date,chapter,text,opts{layout,imgs,dark,bw,stamp,bg}`.
- When the user wants "options for each page", render both candidates to `opts/s01_a.jpg … s32_b.jpg`, deliver a 5-sheet overview, and also give a recommended combination `choices.json`.

### 1.3 Render spreads
`scripts/render_spreads.py` is the rendering skeleton: `Book(item, idx)` + `lay_*()`, `idx` decides the page number. Layout list, font sizes and colors are in `references/layout-and-type.md`.

- `lay_title`: left page vertical title + epigraph, right page full-bleed photo, caption over image without a backing block
- `lay_cinema`: photo 0–1104 + bottom 150 strip (body 28pt)
- `lay_duo_dark` / `lay_duo_text`: diptych, a 1px divider in the middle
- `lay_photo_memory`: left original photo / right "your lens" counterpoint
- `lay_full_bleed_text`: single image fills 1880×1254, bottom gradient darkens, body text over the dark lower-right
- `lay_last`: afterword, text left, image right

Page numbers `2*k+1 / 2*k+2`; `PAGE_SHIFT` controls the global offset after inserted pages.

### 1.4 Split pages and assemble
1. `--final` renders all masters per `choices.json` to `assets_<ver>/spreads/` (1880×1254), and splits left/right pages to `book_<ver>/assets/pages/`.
2. Fixed book directory structure: `index.html` + `book.css` + `book.js` + `book-data.js` + `assets/pages/` + `assets/fonts/` + `vendor/` (three.js and fonts localized — never use a CDN).
3. `book-data.js`: `pageWidth/pageHeight`, `frontCover`, `backCover`, `spreads[{id,left{file,alt},right{file,alt}}]`. For an inserted page add one spread and recompute page numbers for the whole book.

### 1.5 Serve and verify
`scripts/serve_book.ps1 -Root book_<ver> -Port 41xx`. Opening via `file://` goes black due to CORS — must go over http.

WebGL verification routine in `references/webgl-book.md`: wait for `#loader.done`, after switching tabs you must click to give the page focus, use `bu.click_xy`, zoom screenshots to check edges.

### 1.6 Package and deliver
- Reading-edition zip: book directory + `serve.ps1` + `打开*.cmd` + README (unzip and double-click to view).
- Project-pack zip: `plan_*.py`, renderer, `choices.json`, `pool_*.csv`, masters, cover history, documents.
- Candidates zip: all `opts/*.jpg` + overview sheets.
- Keep the three packs separate — don't cram into one 200 MB monster; include a "how to re-edit" md.

## 2. User rework-request cheat sheet

| User says | What is really needed |
|---|---|
| "封面要和旧版完全一样" | Find **the page asset the old web book actually uses** (`book_old/assets/pages/cover-right.png`), not the book-shell top-down photo. See `references/replica-cover.md` |
| "还是有一圈白边" | First distinguish: white background baked into the image / page-edge crop residue / board-edge highlight. The first two can be fixed; the third is 3D book structure — tune `EDGE_TINTS` warmer and darker |
| "这块底纹框太突兀" | Remove the beige caption backing block on the photo; caption becomes light text directly over the image, page number switches to light too |
| "只保留左边这张，铺满整页" | Use `lay_full_bleed_text`: single image cover-cropped to fill, bottom gradient darkens, body text lower-right |
| "把第 X 到 Y 页的字改成…" | Convert page numbers to sid: `sid = (start page-1)/2 - PAGE_SHIFT` (0-based), edit `text` in `plan_*.py`, re-render only those pages |
| "加在第二页后面" | Insert a spread in `book-data.js` + `PAGE_SHIFT+1` + re-render all pages (page numbers are painted into pixels) |

## 3. Pre-delivery self-check

Run `scripts/verify_book.py book_<ver> [--page 940x1254] [--expect-spreads N]`:
- every `file` exists and is 940×1254;
- spread count = half the expected page count;
- no duplicate `id`.

The bundled `book-data.js` is a JavaScript object literal (unquoted keys, comments and trailing commas are allowed); `verify_book.py` parses it directly, validates that page paths stay inside `assets/pages/`, and reports malformed/missing files with a clear error instead of a traceback.

## References
- `references/layout-and-type.md` — layouts, font sizes, colors, fonts, typography rules
- `references/replica-cover.md` — pixel-level replica of an old cover + white-border handling
- `references/webgl-book.md` — 3D book structure, cache pitfalls, screenshot verification
- `scripts/render_spreads.py` — spread rendering skeleton (Book + lay_*)
- `scripts/retouch_paper.py` — paper-texture text erasing/filling (erase old glyphs, restore paper fiber)
- `scripts/verify_book.py` — book directory consistency check
- `scripts/serve_book.ps1` — local HttpListener server