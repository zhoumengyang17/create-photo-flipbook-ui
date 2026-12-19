# Copyright and License Notice (NOTICE)

This repository is a mixed repository of "skill code + personal photobook project records"; different parts are governed by different terms.

## 1. Code: MIT

The following **source code and configuration files** are under the MIT License in the root [`LICENSE`](LICENSE), Copyright (c) 2026 zhoumengyang17:

- `photo-zine-flipbook/` (the local photobook engineering skill);
- the repo-root housekeeping scripts, configuration and document layout structure (excluding the media and project records listed below).

## 2. Upstream skill: MIT (third party)

`create-photo-flipbook-ui/` comes from the upstream project
<https://github.com/HaichaoLihc/create-photo-flipbook-ui>,
MIT License, Copyright (c) 2026 Haichao Li; the full license text is kept in
[`create-photo-flipbook-ui/LICENSE`](create-photo-flipbook-ui/LICENSE).
The third-party runtime bundled in that directory (three.js, Oswald fonts etc.) keeps its own licenses:

- `assets/vendor/three-r128.min.js`: MIT, see `THREE-LICENSE.txt`;
- `assets/fonts/` (Oswald): SIL Open Font License 1.1, see `OFL.txt`.

## 3. Photographs, finished work and project records: all rights reserved (not covered by MIT)

The following content is **not covered by the MIT license** and may not be reproduced, used commercially, redistributed or used in training datasets without authorization:

- `docs/index.html` (the finished 《雾都 · 重庆》 flipbook, including all page images and layout);
- all documents, tables, CSV and preview images under `project-records/` (including the two overviews in `05_预览图/`);
- book-page screenshots and photographic material referenced in the README;
- binary assets attached to GitHub Releases: the finished HTML, per-page export images, transparent paper-cutout packs etc.

Photographs (including portraits) remain the copyright of their original photographers; some character pages (p8, p14, p21, p22; page names m292–m295) were face-swapped/composited, for personal showcase only. If a rights holder believes public content involves portrait, copyright or other rights issues, please contact via GitHub Issues and the content will be removed promptly.

## 4. Large files

The per-page HD pack and the 3D paper-cutout pack are large and not committed to Git; they are distributed only as GitHub Release attachments. Their contents match the index and notes in `project-records/`; their copyright status is the same as section 3.