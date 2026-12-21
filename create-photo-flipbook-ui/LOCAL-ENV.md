# Local Runtime Environment Notes (portable supplement, not upstream content)

Installed: 2026-11-20　Source: https://github.com/HaichaoLihc/create-photo-flipbook-ui (main branch `skills/create-photo-flipbook-ui`)

This supplement describes how to run the bundled scripts with a normal local Python environment. No user-specific paths or machine-specific interpreter locations are required.

## Python

Use any Python 3.10+ interpreter with the packages from the repository root `requirements.txt` installed (`Pillow`, `numpy`; `opencv-python` is optional):

```bash
python -m pip install -r requirements.txt
```

If `python` is not on `PATH`, substitute the full path to your interpreter (`py -3` on Windows, `python3` on macOS/Linux, or a virtual environment such as `.venv/Scripts/python.exe` on Windows / `.venv/bin/python` on macOS/Linux). When paths contain non-ASCII characters, pass `-X utf8` and quote both the interpreter and script paths in PowerShell:

```powershell
python -X utf8 "<SKILL_DIR>\scripts\make_contact_sheet.py" --output sheet.jpg img1.jpg img2.jpg

# If python is not on PATH:
& "<PATH_TO_PYTHON>" -X utf8 "<SKILL_DIR>\scripts\make_contact_sheet.py" --output sheet.jpg img1.jpg img2.jpg
```

## Preview must go through a local HTTP server

Opening `assets/3d-book/index.html` directly via `file://` makes Three.js textures blocked by CORS and the page reports "N page images could not load" (measured 11/11 all failed). The skill's `references/book-editing.md` method is correct:

```powershell
python -m http.server 4173 --bind 127.0.0.1 --directory "<book output directory>"
```

Then open <http://127.0.0.1:4173/> in a browser. On systems without Python on PATH, use the full interpreter path or run `photo-zine-flipbook/scripts/serve_book.ps1 -Root <book directory> -Port 4185` (Windows PowerShell built-in `HttpListener`).

## Headless screenshot self-check

If a Chromium-based browser is installed (for example Microsoft Edge at `%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe` or `%ProgramFiles%\Microsoft\Edge\Application\msedge.exe`, or Google Chrome at `%ProgramFiles%\Google\Chrome\Application\chrome.exe`), a headless screenshot can validate the WebGL book:

```powershell
$edge = "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe"
if (-not (Test-Path -LiteralPath $edge)) { $edge = "$env:ProgramFiles\Microsoft\Edge\Application\msedge.exe" }
& $edge --headless=new --use-angle=swiftshader --enable-unsafe-swiftshader --window-size=1440,900 --virtual-time-budget=12000 --user-data-dir="$env:TEMP\edge-flipbook" --screenshot="$env:TEMP\shot.png" "http://127.0.0.1:4173/index.html"
```

Historical note: this was originally verified 2026-11-20 with 2 spreads + a placeholder cover — the 3D hardcover rendered normally, load count 11/11 (6 visible pages + 5 paper textures). On a machine without Edge, use Chrome or any Chromium browser with the same flags, or inspect manually over HTTP.

## Dependency gaps

- `scripts/make_contact_sheet.py`: Pillow only; verified working (3 test images → 768×672 contact sheet with the original 3-image grid).
- `scripts/photo_library.py`: `overview`/`select` work with Pillow + numpy; `index`/`search` need the external `photo-search` engine (`PHOTO_SEARCH_ENGINE_DIR` or `--engine-dir`). Without it, semantic search/index features are unavailable; browse folders directly + make contact sheets with `make_contact_sheet.py`.
- Image processing: Pillow + numpy from `requirements.txt`; ffmpeg is optional and, when needed for lossless spread splitting or video/GIF extraction, can be installed separately and used from `PATH` (or an explicit full path).

## Cross-platform notes

- `photo_library.py index` uses an OS-appropriate file lock (`fcntl` on POSIX, `msvcrt` on Windows) and falls back from symlinks to file copies when symlink creation is not permitted on Windows.
- `render_spreads.py` honors `PHOTOBOOK_FONT_DIR` for custom font locations and falls back to Pillow's default font when a configured font file is missing, so the demo and layouts run on Linux, macOS and Windows.
- `verify_book.py` parses the JavaScript object literal in `book-data.js` directly (unquoted keys, comments and trailing commas are supported), so it does not require Node.js.