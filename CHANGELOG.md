# Changelog

All notable changes to this repository are documented here. Versions follow the repository's small-version scheme (`1.0.0` → `1.0.0.1` → …); date-based release tags keep only the newest small revision of the same date series.

## [1.0.0.2] - 2026-12-21

### Fixed

- **`create-photo-flipbook-ui/scripts/photo_library.py`**: `scan()` now resolves the requested source folder before calling `Path.is_relative_to()`, so relative paths and Windows short temp paths (for example `RUNNER~1` in GitHub Actions) no longer silently return an empty photo collection. A missing folder now raises a clear `ValueError` instead of returning `{}`.
- Added a regression test that scans through a relative path and verifies missing-folder handling.
- CI now passes on both Ubuntu and Windows (Python 3.10 and 3.12); version bumped to `1.0.0.2`, release tag updated to `v2026-11-29.2` (the previous `v2026-11-29.1` tag is removed; the three existing large assets are unchanged).

## [1.0.0.1] - 2026-12-21

### Fixed

- **`photo-zine-flipbook/scripts/verify_book.py`**: replaced the JSON/`json5`-unfriendly regex path with a dependency-free JavaScript object-literal parser. `book-data.js` with unquoted keys, comments, trailing commas, single/double quotes and URLs containing `//` now parses correctly; missing/malformed files, missing `spreads`, duplicate ids, path traversal, wrong dimensions and unreadable images produce clear errors without tracebacks.
- **`photo-zine-flipbook/scripts/render_spreads.py`**: fonts are now configurable via `PHOTOBOOK_FONT_DIR` and per-font `PHOTOBOOK_FONT_*` overrides, with Pillow default-font fallback for missing fonts; replaced removed/deprecated `Image.LANCZOS` usage with `Image.Resampling.LANCZOS`; added Pillow 10.0 compatibility for default fonts; file handles are closed properly; `--demo` creates its output directory and works with non-JPEG extensions.
- **`photo-zine-flipbook/scripts/retouch_paper.py`**: validates `box` and `paper` arguments with friendly argparse errors (exit code 2), checks box bounds against the image, creates output parent directories, and only applies JPEG quality options to JPEG output.
- **`photo-zine-flipbook/scripts/serve_book.ps1`**: path traversal check now compares against the root directory prefix (`C:\book\`) instead of a bare string prefix, so sibling paths such as `C:\book2\` cannot pass. `-Root` is mandatory and the default project-specific directory name was removed.
- **`create-photo-flipbook-ui/scripts/make_contact_sheet.py`**: Pillow 10.0 fallback for `ImageFont.load_default`, cleaner CLI errors, and a new `--columns` option.
- **`create-photo-flipbook-ui/scripts/photo_library.py`**: `index_lock` now works on Windows (`msvcrt`) as well as POSIX (`fcntl`); `SiglipBackend.encode` falls back to copying when symlinks cannot be created; `doctor` checks both Windows and POSIX virtualenv interpreter paths; `collection_sheet` reports a clear error when search is requested without an engine backend.

### Added

- GitHub Actions CI for Ubuntu and Windows across Python 3.10 and 3.12, including JavaScript syntax checks and PowerShell parser validation.
- Root `tests/test_repo.py` using synthetic images and temporary directories: script behaviour, error paths, cross-process index lock, repository layout, path-leak scan and JS syntax checks.
- `examples/README.md` and `examples/sample_book_data.js` with portable usage commands.
- `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `CHANGELOG.md`, issue forms and pull request template.
- README badges, testing instructions, cross-platform notes and updated release links (English and Simplified Chinese).

### Changed

- `create-photo-flipbook-ui/LOCAL-ENV.md` no longer contains user-specific paths or machine-specific interpreter locations; it now documents generic Python/PATH usage, optional ffmpeg and cross-platform notes.
- Marketplace version bumped to `1.0.0.1`.
- Release tag for the existing *Mist City · Chongqing* assets moved from `v2026-11-29` to `v2026-11-29.1`; the three large binary assets are unchanged.

## [1.0.0] - 2026-11-29

### Added

- Initial public release: `create-photo-flipbook-ui` and `photo-zine-flipbook` skills, the 3D hardcover flipbook runtime, *Mist City · Chongqing* project records, and the finished single-file 2× flipbook (`docs/index.html`, served via GitHub Pages).
- Release assets: single-file flipbook HTML, HD per-page export pack and 3D transparent paper-cutout pack.