# create-photo-flipbook-ui

**English** | [简体中文](README.zh-CN.md)

[![CI](https://github.com/zhoumengyang17/create-photo-flipbook-ui/actions/workflows/ci.yml/badge.svg)](https://github.com/zhoumengyang17/create-photo-flipbook-ui/actions/workflows/ci.yml)
[![Version](https://img.shields.io/badge/version-1.0.0.2-blue.svg)](CHANGELOG.md)
[![Release](https://img.shields.io/github/v/release/zhoumengyang17/create-photo-flipbook-ui?label=release)](https://github.com/zhoumengyang17/create-photo-flipbook-ui/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An editorial photobook (photo zine / photobook) creation skill, plus a real project built with it — the project records of *Mist City · Chongqing* (《雾都 · 重庆》).

**Read online (GitHub Pages)**: <https://zhoumengyang17.github.io/create-photo-flipbook-ui/>

[![Mist City · Chongqing — overview of 76 pages](project-records/05_预览图/总览_76页.jpg)](project-records/05_预览图/总览_76页.jpg)

> The image above is a thumbnail overview of all 76 single pages; click to view the full resolution. There is also a [3D paper-pages overview](project-records/05_预览图/总览_39张3D.jpg).

| Directory | Contents |
| --- | --- |
| [`create-photo-flipbook-ui/`](create-photo-flipbook-ui/SKILL.md) | Main skill: explore creative directions → plan the book's rhythm → generate every spread with ImageGen → assemble a local 3D hardcover flipbook |
| [`photo-zine-flipbook/`](photo-zine-flipbook/SKILL.md) | Sibling skill: master / page export naming, page-level revisions and versioning, five-client sync, local-serve acceptance checks and other photobook production conventions |
| [`project-records/`](project-records/README.md) | *Mist City · Chongqing* project records (v1 → v7 → v82 → v218/v219 → v227 risk-free edition → page exports / 3D paper pages): creative direction, sequence plans, release notes, reviews and remediation, manifests and indexes, overview images |
| [`docs/index.html`](docs/index.html) | Final artifact: the risk-free 2× ultra-HD single-file 3D flipbook (37 spreads / 74 pages, ~54 MB, opens offline; also serves as the GitHub Pages online preview) |
| [`tests/`](tests/test_repo.py) | Synthetic, cross-platform test suite (scripts, error paths, lock contention, repository hygiene, JavaScript/PowerShell checks) |
| [`examples/`](examples/README.md) | Portable usage commands and a sample `book-data.js`; no project photographs |
| [`.github/`](.github/workflows/ci.yml) | CI workflow, issue forms and pull request template |

## Skill: create-photo-flipbook-ui

Turn a set of photographs into a book: first read the photos and find a creative direction, then compose the whole book as one artwork — cover, title pages, breathing pages, middle passages, afterword — generating every spread as a complete page layout, and finally load it into the `assets/3d-book` 3D hardcover runtime.

```
create-photo-flipbook-ui/
├── SKILL.md                 skill entry point
├── LOCAL-ENV.md             runtime notes (portable Python setup, local HTTP preview, headless screenshot self-check)
├── agents/openai.yaml
├── references/              creative direction, default style, book rhythm, spread generation, book editing, photo library
├── scripts/                 make_contact_sheet.py / photo_library.py
└── assets/3d-book/          3D hardcover flipbook runtime (three.js + paper textures + fonts + book-data.js)
```

## Skill: photo-zine-flipbook

The production companion skill, distilled from the same Chongqing book: master 1880×1254 / single page 940×1254, page-level revisions by rename-and-bump (`book-data.js?v=`), old versions never overwritten, local HTTP serve and WebGL screenshot acceptance, and the three-pack delivery layout. The Chongqing book was made with both skills together — `create-photo-flipbook-ui` for art direction, spread generation and the 3D runtime, `photo-zine-flipbook` for the day-to-day production rules.

```
photo-zine-flipbook/
├── SKILL.md                 skill entry point
├── references/              layout-and-type, replica-cover, webgl-book
└── scripts/                 render_spreads.py, retouch_paper.py, verify_book.py, serve_book.ps1
```

## Install

### Claude Code (plugin marketplace, recommended)

```text
/plugin marketplace add zhoumengyang17/create-photo-flipbook-ui
/plugin install create-photo-flipbook-ui@create-photo-flipbook-ui
```

### Download packaged skills (no git required)

Open the [Releases page](https://github.com/zhoumengyang17/create-photo-flipbook-ui/releases/latest) and download the ready-to-use packages:

- `create-photo-flipbook-ui-skills-all.zip` — both skills (the archive top level holds the two skill folders directly; unzip into your skills directory)
- `create-photo-flipbook-ui.zip` — main skill: creative direction, spread generation and 3D runtime
- `photo-zine-flipbook.zip` — companion production workflow skill
- Documentation: `README.zh-CN.md`, `README.md`, `LICENSE`, `NOTICE.md`, `requirements.txt`
- `SHA256SUMS-skills.txt` — SHA-256 checksums for the skill zip packages

```bash
unzip create-photo-flipbook-ui-skills-all.zip -d ~/.claude/skills/
# or ~/.agents/skills/
```

Windows PowerShell:

```powershell
Expand-Archive .\create-photo-flipbook-ui-skills-all.zip -DestinationPath "$env:USERPROFILE\.claude\skills"
```

### Manual install (any Agent Skills–compatible client)

Copy both `create-photo-flipbook-ui/` and `photo-zine-flipbook/` into the skills directory of any AI client that supports Skills, e.g. `~/.agents/skills/`, `~/.claude/skills/` or Doubao's user skill directory. The entry point is each directory's `SKILL.md`. Keep the folder name identical to the `name` field in `SKILL.md`. The two skills were used together on the Chongqing book (see below) — install both.

### Requirements

Python 3.10+ with Pillow and numpy (`python -m pip install -r requirements.txt`; opencv-python optional). For preview, serve over local HTTP (`python -m http.server --bind 127.0.0.1`) rather than opening `assets/3d-book/index.html` via `file://` (Three.js textures are blocked by CORS); on Windows, `photo-zine-flipbook/scripts/serve_book.ps1 -Root <book dir> -Port 4185` also works. The semantic search in `photo_library.py` needs an external photo-search engine; without it, fall back to "browse folders + generate contact sheets with `make_contact_sheet.py`".

All scripts are cross-platform: `photo_library.py` uses `fcntl` on POSIX and `msvcrt` on Windows (falling back from symlinks to copies when needed), `render_spreads.py` accepts `PHOTOBOOK_FONT_DIR` and per-font `PHOTOBOOK_FONT_*` overrides and falls back to Pillow's default font when a font file is missing, and `verify_book.py` parses the JavaScript object literal in `book-data.js` without requiring Node.js. No personal paths or machine-specific interpreter locations are baked into the repository. See [`LOCAL-ENV.md`](create-photo-flipbook-ui/LOCAL-ENV.md) for details.

### Testing

```bash
python -m unittest discover -s tests -v
```

The suite runs on Ubuntu and Windows with Python 3.10 and 3.12 via [GitHub Actions](.github/workflows/ci.yml). See [`examples/README.md`](examples/README.md) for standalone commands for each script.

> Provenance: this skill comes from upstream <https://github.com/HaichaoLihc/create-photo-flipbook-ui> (`skills/create-photo-flipbook-ui`). This repository is the locally installed edition with additional notes in `LOCAL-ENV.md`.

## Project: Mist City · Chongqing (《雾都 · 重庆》)

March 2026 — a photobook about Chongqing and nothing else. 37 spreads / 74 pages (+ front and back cover). The palette is "mist-white paper ↔ ink-black paper"; the theme is **the daytime fog hides the city, the night lights give it back**. The book contains 0 AI-generated images; portrait pages have face-swap compositing applied (p8, p14, p21, p22; page names m292–m295).

### Timeline

| Date | Milestone |
| --- | --- |
| 2026-11-20 | v1 test layout (9 spreads) → v2 (32 spreads, cream paper + porthole cover) → v3 (48 spreads) → v4 (56 spreads, calligraphy + long text) → v5 (56 spreads, real-photo edition) → v6 (56 spreads, second cover) → **v7** (33 spreads / 66 pages, Chongqing only, 0 AI images) |
| 2026-11-22 | v7 unified edition: cream paper throughout, unified photo long-edge and margins, body text in Source Han Serif 27pt |
| 2026-11-26 | Full-book review (16 objective issues + 7 sequencing trade-offs) → remediation (A6/B5/C5 all applied, v180) → face-swap version bump v218 / v219 (37 spreads / 74 pages, synced across five clients) → full archive |
| 2026-11-27 | v219 handover; v225–v227 ultra-HD 2× single-file flipbook editions |
| 2026-11-29 | "Risk-free edition" (same file as v227, identical SHA-256) page exports: 76 single-page PNG, 37 spread JPG, 39 transparent paper pages; 3D paper pages: 39 transparent PNG |

### Project records guide

![Mist City · Chongqing — 3D paper-pages overview](project-records/05_预览图/总览_39张3D.jpg)

`project-records/` is organized as "design → versions → review → manifests → previews"; see [`project-records/README.md`](project-records/README.md) for details:

- `01_创作与编排/` — creative direction, sequence plan, rhythm review, material & copy sources, v6 art direction and fix notes for each version
- `02_版本说明/` — v1–v7 release READMEs, export & re-edit notes, v7 unified edition notes, v219 handover notes, full-archive notes, page mapping table, full v7 changelog (235 KB)
- `03_审查与整改/` — full-book review report, remediation log, bundled skill notes
- `04_清单与索引/` — v3 / v4 generation manifests, risk-free page-export index (CSV with alt text per page), 3D paper-page notes
- `05_预览图/` — 总览_76页.jpg, 总览_39张3D.jpg

### Large files

Full-resolution page exports, 3D paper pages and per-version project archives are too large for Git; the **page-export pack and 3D paper-pages pack are published as [GitHub Release](https://github.com/zhoumengyang17/create-photo-flipbook-ui/releases/latest) assets**, while other project archives stay on the local disk with indexes only:

| Local directory | Contents |
| --- | --- |
| `雾都重庆_无风险版_逐页_20261129/` | 01_单页_PNG (76) / 02_跨页_JPG (37) / 03_透明底_纸片 (39 + 2 previews) / 索引.csv / 总览_76页.jpg, ~705 MB (full zip in Release) |
| `雾都重庆_3D纸片_20261129/` | 00_原始截图_品红底 (78 files, ~1.1 GB, local only) / 01_透明纸片_3D (39) / 说明.txt / 总览_39张3D.jpg; the transparent paper pages are published as a zip (~377 MB) in Release |

## Download & share

- **Online flipbook**: <https://zhoumengyang17.github.io/create-photo-flipbook-ui/> (GitHub Pages; ~54 MB on first load, Wi-Fi recommended)
- **Release downloads** ([v2026-11-29.2 release page](https://github.com/zhoumengyang17/create-photo-flipbook-ui/releases/tag/v2026-11-29.2), with SHA-256 checksums). Asset filenames are ASCII for command-line and cross-platform compatibility; the original Chinese names are kept in the asset labels:
  - [`wudu-chongqing-photobook-2x-20261129.html`](https://github.com/zhoumengyang17/create-photo-flipbook-ui/releases/latest/download/wudu-chongqing-photobook-2x-20261129.html) — single-file flipbook (~54 MiB, 2× ultra-HD, no external dependencies)
  - [`wudu-chongqing-3d-paper-pages-20261129.zip`](https://github.com/zhoumengyang17/create-photo-flipbook-ui/releases/latest/download/wudu-chongqing-3d-paper-pages-20261129.zip) — 3D transparent paper-pages pack (~377 MiB, 39 PNG + cover/back cover)
  - [`wudu-chongqing-pages-hd-20261129.zip`](https://github.com/zhoumengyang17/create-photo-flipbook-ui/releases/latest/download/wudu-chongqing-pages-hd-20261129.zip) — high-resolution page-export pack (~707 MiB, single pages / spreads / paper pages / index)
- **Offline single file**: [`docs/index.html`](docs/index.html) (~54 MB, no external dependencies; click **Download raw file** at the top right of the GitHub file page, then double-click to read in any browser)
- **Preview images**: [76-page overview](project-records/05_预览图/总览_76页.jpg) · [3D paper-pages overview](project-records/05_预览图/总览_39张3D.jpg)

## Contributing & community

Issues and pull requests are welcome. Please read [`CONTRIBUTING.md`](CONTRIBUTING.md), [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) and [`SECURITY.md`](SECURITY.md), and use the issue forms in [`.github/ISSUE_TEMPLATE`](.github/ISSUE_TEMPLATE). `project-records/` is kept as a historical archive and `docs/index.html` is the finished artwork — do not overwrite either. Changes since the first release are listed in [`CHANGELOG.md`](CHANGELOG.md).

## Copyright & boundaries

- **Code**: the root [`LICENSE`](LICENSE) (MIT) covers original code and configuration such as `photo-zine-flipbook/`. `create-photo-flipbook-ui/` comes from upstream <https://github.com/HaichaoLihc/create-photo-flipbook-ui> (MIT License, © 2026 Haichao Li; see its bundled LICENSE) with local notes in `LOCAL-ENV.md`. Third-party components such as three.js and the Oswald font keep their respective licenses.
- **Photographs, the final HTML and all of `project-records/`**: not covered by MIT — all rights reserved, shown for personal portfolio purposes only. Do not repost, use commercially or redistribute without permission; see [`NOTICE.md`](NOTICE.md). Source materials (including portraits) remain the copyright of their respective photographers; portrait pages contain face-swap compositing. For rights concerns, please open an Issue and the content will be removed.
- The final HTML opens directly in a browser (single file, no external dependencies); if the browser blocks local scripts, run `python -m http.server` and open it over HTTP.