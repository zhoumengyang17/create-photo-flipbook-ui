# Local Runtime Environment Notes (local supplement, not upstream content)

Installed: 2026-11-20　Source: https://github.com/HaichaoLihc/create-photo-flipbook-ui (main branch skills/create-photo-flipbook-ui)

## Python

There is no `python3`, `python` or `git` on the system PATH. The usable interpreter is the sandbox's bundled Python 3.13.18 (with Pillow 13.0.0):

```
C:\Users\zmy\AppData\Local\Doubao\User Data\sandbox_runtime\bases\fa694f517e5995233c80a9a8db5212c2\python\python.exe
```

When calling from PowerShell, write literal paths for both interpreter and script, and add `-X utf8`:

```powershell
& "C:\Users\zmy\AppData\Local\Doubao\User Data\sandbox_runtime\bases\fa694f517e5995233c80a9a8db5212c2\python\python.exe" -X utf8 "<SKILL_DIR>\scripts\make_contact_sheet.py" --output sheet.jpg img1.jpg img2.jpg
```

The sandbox bases directory name may change with upgrades; if the path stops working, relocate `python\python.exe` with `Get-ChildItem "C:\Users\zmy\AppData\Local\Doubao\User Data\sandbox_runtime\bases" -Directory`.

## Preview must go through a local HTTP server

Opening `assets/3d-book/index.html` directly via file:// makes Three.js textures blocked by CORS and the page reports "N page images could not load" (measured 11/11 all failed). The skill's `references/book-editing.md` method is correct:

```powershell
& "<the python.exe above>" -m http.server 4173 --bind 127.0.0.1 --directory "<book output directory>"
```

Then open http://127.0.0.1:4173/ in a browser.

## Headless screenshot self-check

No Chrome on the system, but Edge is present:

```
C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe
```

```powershell
& "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --headless=new --use-angle=swiftshader --enable-unsafe-swiftshader --window-size=1440,900 --virtual-time-budget=12000 --user-data-dir="$env:TEMP\edge-flipbook" --screenshot="$env:TEMP\shot.png" "http://127.0.0.1:4173/index.html"
```

Verified 2026-11-20 with 2 spreads + a placeholder cover: the 3D hardcover renders normally, load count 11/11 (6 visible pages + 5 paper textures).

## Dependency gaps

- `scripts/make_contact_sheet.py`: verified working (3 test images → 768×672 contact sheet).
- `scripts/photo_library.py`: needs the external `photo-search` engine (`PHOTO_SEARCH_ENGINE_DIR` + that engine's Python interpreter), not installed locally; semantic search/index features are unavailable for now. Workaround: browse folders directly + make contact sheets with make_contact_sheet.py.
- Image processing: Pillow available; ffmpeg 9.0.2 already on PATH (`C:\Users\zmy\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_...\bin\ffmpeg.exe`), usable for lossless spread splitting etc.