# 《雾都 · 重庆》 Project Records

A compilation of documents and engineering records from a photobook made 2026-11-20 ~ 11-29 with `create-photo-flipbook-ui` + `photo-zine-flipbook`.

- **Book**: a photobook of Chongqing only, set in March 2026; 37 spreads / 74 pages (+ front and back covers), single page 940×1254, spread master 1880×1254
- **Theme**: the daytime fog hides the city; the night lights give it back
- **Version chain**: v1–v6 (early 《雾灯》 forms, 9 → 56 spreads) → **v7** (33 spreads / 66 pages, Chongqing only, 0 AI-generated images) → **v7 unified edition** → **v82 / v180 / v195 / v218 / v219** (full-book review, remediation, face swaps, 37 spreads / 74 pages) → **v225–v227 ultra-HD 2×** → **risk-free edition** (= v227, exported 2026-11-29 as per-page and 3D paper cutouts)

## Timeline

| Date | Event |
| --- | --- |
| 2026-11-20 | v1 trial layout (9 spreads / 18 faces) → v2 32 spreads (cream paper + porthole cover) → v3 48 spreads → v4 56 spreads (calligraphy + long text) → v5 56-spread real-photo edition → v6 56-spread cover second edition → **v7** 33 spreads / 66 pages (《雾都 · 重庆》) |
| 2026-11-22 | **v7 unified edition**: cream paper throughout, unified photo long edge and margins, body text unified in Source Han Serif 27pt; original v7 not overwritten |
| 2026-11-26 | **Full-book review** (16 objective issues + 7 editorial trade-offs) → **remediation** (A-class 6 / B-class 5 / C-class 5 implemented, v180) → character-page face swaps (p8 / p14 / p21 / p22, page names m292–m295) → **v218 / v219** (37 spreads / 74 pages, synchronized on five ends) → **full archive** |
| 2026-11-27 | v219 handover; v225–v227 ultra-HD 2× single-file flipbook edition (v227 = 56,180,982 bytes) |
| 2026-11-29 | **Risk-free edition** (same file as v227, identical SHA-256) exported: 76 single-page PNGs / 37 spread JPGs / 39 transparent-background paper cutouts; 3D paper cutouts 39 transparent PNGs |

## Directory

### 01_创作与编排

| File | Content |
| --- | --- |
| `creative-direction.md` | v1 creative direction (9-spread trial) |
| `creative-direction-v2.md` ~ `-v5.md`, `-56-v4.md` | 《雾灯》 v2 → v5 creative direction per edition (theme, layout, text line) |
| `creative-direction-v7.md` | v7 art direction: 《雾都 · 重庆》, five movements and structural palindrome (gray Raffles City ↔ red sails) |
| `sequence-plan.md`, `-32.md`, `-48.md`, `-48-v4.md`, `-56-v4.md`, `-56-v5.md`, `-56-v6.md`, `-v7.md` | Spread sequence plans and page-by-page tables per edition (`-v7` is the 11-23 update) |
| `rhythm-review.md`, `-v2.md` ~ `-v5.md` | Rhythm reviews: self-check of the whole-book page-turn curve |
| `spread-sources-v2.md`, `spread-sources-v3.md` | Source photographs and captions per spread |
| `text-sources-v4.md`, `text-sources-v5.md`, `text-sources-v6.md` | Text source tables per edition |
| `art-direction-v6.md` | v6 art direction |
| `bugfix-56-v5.md`, `bugfix-56-v6.md` | v5 / v6 runtime bug fix records |

### 02_版本说明

| File | Content |
| --- | --- |
| `README.md`, `README-v2.md` ~ `README-v7.md` | v1–v7 edition notes: theme, how to open, file structure and history |
| `本次导出与如何再编辑.md` | v1–v7 master version table, the three v7 packs, page-editing and re-editing steps |
| `统一版说明_2026-11-22.md` | v7 unified edition: paper / photo / text unification and layout changes |
| `交接说明_v219.md` | v219 handover: face-swap placements, finished-product list, commands to re-export, scope reminders |
| `全量归档说明.md` | 2026-11-26 full archive notes (7751 files / about 3.12 GB) |
| `页码对照表_20261126_v195_74页.md` | Page number ↔ spread id mapping (74-page edition) |
| `过程流水_README-v7_全文.md` | v7 full process log (about 235 KB, 1600+ lines, every change from v7 to v219) |

### 03_审查与整改

| File | Content |
| --- | --- |
| `全书审查_20261126.md` | 72-page page-by-page review: 16 objective issues (A/B/C) + 7 editorial trade-offs (D) + 8 ruled-out doubt categories |
| `整改记录_20261126.md` | Corresponding remediation record: A6 / B5 / C5 implemented item by item, incl. calibration parameters and pipeline corrections (1× direct render) |
| `技能说明.md` | Purpose and installation notes for the two bundled skills (`photo-zine-flipbook` + `create-photo-flipbook-ui`) |

### 04_清单与索引

| File | Content |
| --- | --- |
| `generation-manifest-v3.json` | v3 spread generation manifest |
| `generation-manifest-v4.json` | v4 (v4.56, 56 spreads / 112 pages) generation manifest |
| `逐页索引_20261129.csv` | Risk-free edition per-page index: page, source file, width/height, KB, alt text (76 rows) |
| `3D纸片说明_20261129.txt` | 3D paper cutout spec and production method (WebGL hook, magenta subtraction, 39 sheets / about 375 MB) |

### 05_预览图

| File | Content |
| --- | --- |
| `总览_76页.jpg` | 76-page single-page overview |
| `总览_39张3D.jpg` | 39-sheet 3D overview |

[![76-page single-page overview](05_预览图/总览_76页.jpg)](05_预览图/总览_76页.jpg)

[![39-sheet 3D overview](05_预览图/总览_39张3D.jpg)](05_预览图/总览_39张3D.jpg)

## Large files not in the repository

Full-resolution assets and per-version engineering packs are GB-scale and stay on the local machine; only indexes and overview images are included:

| Local directory | Content | Size |
| --- | --- | --- |
| `雾都重庆_无风险版_逐页_20261129/` | 01_单页_PNG (76) / 02_跨页_JPG (37) / 03_透明底_纸片 (39 + 2 previews) / 索引.csv / 总览_76页.jpg | about 707 MB |
| `雾都重庆_3D纸片_20261129/` | 00_原始截图_品红底 (78) / 01_透明纸片_3D (39) / 说明.txt / 总览_39张3D.jpg / same-name zip (395 MB) | about 1.5 GB (excluding zip) |
| `摄影书_202603/` (chat project directory) | 工程_v7, v7_可阅读版, history editions, full volumes etc. | about 10 GB |

## Notes

- Paths like `D:\zmy\Desktop\...`, `C:\Users\zmy\Doubao\chats\...` in the documents are local paths at production time, kept as-is for the record.
- Version discipline: old versions are never deleted or overwritten; every change renames and bumps the version (master `-m{number}.jpg`, page same-name suffix).