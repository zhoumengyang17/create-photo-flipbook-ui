# Contributing

Thanks for your interest in improving the photobook skills! Issues and pull requests are welcome.

## Ground rules

- **`project-records/` is a historical archive.** Do not edit, rename or delete its files (including historical paths and version notes). Fixes belong in the skills, scripts, templates or new documentation.
- **`docs/index.html` is a 56 MB finished artwork**, not a landing page. Do not regenerate or replace it in normal code PRs. Changes to the flipbook reader belong in `create-photo-flipbook-ui/assets/3d-book/`.
- Keep the bundled upstream licenses and **`NOTICE.md`** boundaries intact: code is MIT; photographs, the finished flipbook HTML, `project-records/` and release media are all rights reserved.
- Never commit personal filesystem paths, credentials, tokens or machine-specific interpreter locations. Use environment variables and generic instructions instead.
- Scripts must stay portable across Windows, macOS and Linux and require only `requirements.txt` (Pillow, numpy; opencv-python optional).

## Development setup

```bash
git clone https://github.com/zhoumengyang17/create-photo-flipbook-ui.git
cd create-photo-flipbook-ui
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

Optional syntax checks when Node.js and PowerShell are available:

```bash
node --check create-photo-flipbook-ui/assets/3d-book/book.js
node --check create-photo-flipbook-ui/assets/3d-book/book-data.js
```

## Making a change

1. Open an issue or describe the problem in your pull request.
2. Keep changes focused; update docs and `CHANGELOG.md` when behaviour or user-facing workflows change.
3. Add or update a synthetic test in `tests/` for every bug fix. Do not use copyrighted project photographs in tests.
4. Run the full test suite on at least Python 3.10+ and mention the OS and Python version used.
5. For UI/reader changes, include a screenshot or a short description of the preview verification over local HTTP (not `file://`).

## Versioning and releases

- Small-version series: bump `metadata.version` in `.claude-plugin/marketplace.json` (`1.0.0` → `1.0.0.1` → `1.0.0.2`, …) and record the change in `CHANGELOG.md`.
- Keep only the latest small revision in a release series: after publishing the new tag, remove the superseded tag so there is no ambiguous older download.
- Never overwrite historical audit reports or archive snapshots; write new dated reports instead.

## Reporting bugs / security issues

Use the issue forms for reproducible bugs and feature requests. Report vulnerabilities privately as described in [`SECURITY.md`](SECURITY.md). For copyright or portrait concerns about the *Mist City · Chongqing* project material, open an issue as described in [`NOTICE.md`](NOTICE.md).