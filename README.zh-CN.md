# create-photo-flipbook-ui

[English](README.md) | 简体中文

[![CI](https://github.com/zhoumengyang17/create-photo-flipbook-ui/actions/workflows/ci.yml/badge.svg)](https://github.com/zhoumengyang17/create-photo-flipbook-ui/actions/workflows/ci.yml)
[![Version](https://img.shields.io/badge/version-1.0.0.2-blue.svg)](CHANGELOG.md)
[![Release](https://img.shields.io/github/v/release/zhoumengyang17/create-photo-flipbook-ui?label=release)](https://github.com/zhoumengyang17/create-photo-flipbook-ui/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

编辑型摄影书（photo zine / photobook）创作技能包，以及一个用它做出来的真实项目——《雾都 · 重庆》项目记录。

**在线试读（GitHub Pages）**：<https://zhoumengyang17.github.io/create-photo-flipbook-ui/>

[![《雾都 · 重庆》76 页总览](project-records/05_预览图/总览_76页.jpg)](project-records/05_预览图/总览_76页.jpg)

> 上图为全书 76 个单页的缩略总览；点击可查看大图。另有 [3D 纸片效果总览](project-records/05_预览图/总览_39张3D.jpg)。

| 目录 | 内容 |
| --- | --- |
| [`create-photo-flipbook-ui/`](create-photo-flipbook-ui/SKILL.md) | 主技能：探索创意方向 → 规划整书节奏 → 用 ImageGen 逐跨页生成 → 装配成本地 3D 硬壳翻页书 |
| [`photo-zine-flipbook/`](photo-zine-flipbook/SKILL.md) | 姊妹技能：母版 / 切页命名、改页升版、五端同步、起服务验收等摄影书工程规程 |
| [`project-records/`](project-records/README.md) | 《雾都 · 重庆》项目记录（v1 → v7 → v82 → v218/v219 → v227 无风险版 → 逐页 / 3D 纸片）：创作方向、编排计划、版本说明、审查与整改、清单索引、总览图 |
| [`docs/index.html`](docs/index.html) | 成品：《雾都 · 重庆》无风险版 2× 超清单文件 3D 翻页书（37 跨页 / 74 页，约 54 MB，单文件离线可开；也用作 GitHub Pages 在线试读页） |
| [`tests/`](tests/test_repo.py) | 合成数据的跨平台测试套件（脚本行为、错误路径、锁竞争、仓库卫生、JavaScript / PowerShell 检查） |
| [`examples/`](examples/README.md) | 可直接复制的用法示例与示例 `book-data.js`，不含项目照片 |
| [`.github/`](.github/workflows/ci.yml) | CI 工作流、Issue 表单与 Pull Request 模板 |

## 技能：create-photo-flipbook-ui

把一组照片做成一本书：先读照片、找创意方向，再把整书当成一件作品去排——封面、扉页、呼吸页、中段、后记——每个跨页都作为完整版面生成，最后装进 `assets/3d-book` 3D 硬壳运行时。

```
create-photo-flipbook-ui/
├── SKILL.md                 技能入口
├── LOCAL-ENV.md             运行环境说明（通用 Python 配置、本地 HTTP 预览、无头截图自检）
├── agents/openai.yaml
├── references/              创作方向、默认风格、整书节奏、跨页生成、书稿编辑、图片库
├── scripts/                 make_contact_sheet.py / photo_library.py
└── assets/3d-book/          3D 硬壳翻页书运行时（three.js + 纸张纹理 + 字体 + book-data.js）
```

## 技能：photo-zine-flipbook

与主技能配套的工程规程技能，同样从《雾都 · 重庆》的实操中固化而来：母版 1880×1254 / 切页 940×1254、改页换名升版（`book-data.js?v=`）、历史版本不覆盖、本地 HTTP 起服务与 WebGL 截图验收、三包交付。重庆那本是两个技能一起用的——`create-photo-flipbook-ui` 负责创意方向、跨页生成与 3D 运行时，`photo-zine-flipbook` 负责日常生产规程。

```
photo-zine-flipbook/
├── SKILL.md                 技能入口
├── references/              layout-and-type、replica-cover、webgl-book
└── scripts/                 render_spreads.py、retouch_paper.py、verify_book.py、serve_book.ps1
```

### 从 Releases 下载技能包（无需 git）

打开 [Releases 页面](https://github.com/zhoumengyang17/create-photo-flipbook-ui/releases/latest) 下载即用压缩包：

- `create-photo-flipbook-ui-skills-all.zip` — 两个技能合集（压缩包顶层直接是两个技能文件夹，解压到 skills 目录即可）
- `create-photo-flipbook-ui.zip` — 主技能：创意方向、跨页生成与 3D 运行时
- `photo-zine-flipbook.zip` — 配套工程规程技能
- 说明文档：`README.zh-CN.md`、`README.md`、`LICENSE`、`NOTICE.md`、`requirements.txt`
- `SHA256SUMS-skills.txt` — 压缩包 SHA-256 校验值

```bash
unzip create-photo-flipbook-ui-skills-all.zip -d ~/.claude/skills/
# 或 ~/.agents/skills/
```

Windows PowerShell：

```powershell
Expand-Archive .\create-photo-flipbook-ui-skills-all.zip -DestinationPath "$env:USERPROFILE\.claude\skills"
```

安装：把 `create-photo-flipbook-ui/` 与 `photo-zine-flipbook/` 两个目录一起放进任意支持 Skill 的 AI 客户端技能目录，如 `~/.agents/skills/`、`~/.claude/skills/` 或豆包的用户技能目录。入口文件是各自目录下的 `SKILL.md`；两个技能在重庆那本书里是配套使用的，建议一起安装。

依赖：Python 3.10+、Pillow 与 numpy（`python -m pip install -r requirements.txt`；opencv-python 可选）。预览请走本地 HTTP 服务（`python -m http.server --bind 127.0.0.1`），不要用 `file://` 直接打开 `assets/3d-book/index.html`（Three.js 纹理会被 CORS 拦截）；Windows 下也可用 `photo-zine-flipbook/scripts/serve_book.ps1 -Root <书目录> -Port 4185`。`photo_library.py` 的语义检索需要外部 photo-search 引擎，未安装时可退回「浏览文件夹 + make_contact_sheet.py 出联络表」。

脚本均跨平台：`photo_library.py` 在 POSIX 用 `fcntl`、Windows 用 `msvcrt` 文件锁（符号链接不可用时自动退回复制）；`render_spreads.py` 支持 `PHOTOBOOK_FONT_DIR` 与各字体的 `PHOTOBOOK_FONT_*` 覆盖，字体缺失时回退到 Pillow 默认字体；`verify_book.py` 直接解析 `book-data.js` 的 JavaScript 对象字面量，无需 Node.js。仓库不包含个人路径或本机专用解释器位置，详见 [`LOCAL-ENV.md`](create-photo-flipbook-ui/LOCAL-ENV.md)。

### 测试

```bash
python -m unittest discover -s tests -v
```

测试套件通过 [GitHub Actions](.github/workflows/ci.yml) 在 Ubuntu / Windows 的 Python 3.10 与 3.12 上运行。各脚本的独立命令示例见 [`examples/README.md`](examples/README.md)。

> 来源说明：本技能上游为 <https://github.com/HaichaoLihc/create-photo-flipbook-ui>（`skills/create-photo-flipbook-ui`），本仓库为本地安装版并附 `LOCAL-ENV.md` 补充说明。

## 项目：《雾都 · 重庆》

2026 年 3 月，只有重庆的摄影书。37 个跨页 / 74 页（＋封面、封底），主色是「雾白纸 ↔ 墨黑纸」，命题是**白天的雾把城市藏起来，夜里的灯把它交还**。全书 0 张 AI 生成图，人物肖像页做了换脸合成处理（p8、p14、p21、p22，页名 m292–m295）。

### 时间线

| 日期 | 里程碑 |
| --- | --- |
| 2026-11-20 | v1 试排（9 跨页）→ v2（32 跨页，奶油纸＋舷窗封面）→ v3（48 跨页）→ v4（56 跨页，书法字＋长文）→ v5（56 跨页，真实照片版）→ v6（56 跨页，封面二版）→ **v7**（33 跨页 / 66 页，只在重庆，0 张 AI） |
| 2026-11-22 | v7 统一版：全本统一奶油纸、统一照片长边与边距、正文统一思源宋体 27pt |
| 2026-11-26 | 全书审查（16 项客观问题 + 7 项编排取舍）→ 整改（A6/B5/C5 全部落地，v180）→ 换脸升版 v218 / v219（37 跨页 / 74 页，五端同步）→ 全量归档 |
| 2026-11-27 | v219 交接；v225–v227 超清 2× 单文件翻页版 |
| 2026-11-29 | 「无风险版」（与 v227 同一文件，SHA-256 一致）逐页导出：76 单页 PNG、37 跨页 JPG、39 张透明底纸片；3D 纸片 39 张透明 PNG |

### 项目记录导览

![《雾都 · 重庆》3D 纸片效果总览](project-records/05_预览图/总览_39张3D.jpg)

`project-records/` 按「设计 → 版本 → 审查 → 清单 → 预览」编排，详见 [`project-records/README.md`](project-records/README.md)：

- `01_创作与编排/` — 各版本创作方向（creative-direction）、编排计划（sequence-plan）、节奏复盘（rhythm-review）、素材与文案来源表、v6 美术方向与修复说明
- `02_版本说明/` — v1–v7 版本 README、导出与再编辑说明、v7 统一版说明、v219 交接说明、全量归档说明、页码对照表、v7 全过程流水（235 KB）
- `03_审查与整改/` — 全书审查报告、整改记录、随包技能说明
- `04_清单与索引/` — v3 / v4 生成清单（generation-manifest）、无风险版逐页索引（CSV，含每页 alt 文字）、3D 纸片说明
- `05_预览图/` — 总览_76页.jpg、总览_39张3D.jpg

### 大文件

逐页与 3D 纸片的全分辨率文件、各版本工程包体量较大，不放进 Git；其中**逐页高清包与 3D 纸片包已打包发布在 [GitHub Release](https://github.com/zhoumengyang17/create-photo-flipbook-ui/releases/latest)**，其余工程包仅保留本机目录与索引：

| 本地目录 | 内容 |
| --- | --- |
| `雾都重庆_无风险版_逐页_20261129/` | 01_单页_PNG（76 张）／02_跨页_JPG（37 张）／03_透明底_纸片（39 张 + 2 张预览）／索引.csv／总览_76页.jpg，约 705 MB（Release 提供整包 zip） |
| `雾都重庆_3D纸片_20261129/` | 00_原始截图_品红底（78 件，约 1.1 GB，仅本机）／01_透明纸片_3D（39 张）／说明.txt／总览_39张3D.jpg；透明纸片部分以同名 zip（约 377 MB）发布于 Release |

## 分享与下载

- **在线翻页**：<https://zhoumengyang17.github.io/create-photo-flipbook-ui/>（GitHub Pages，首次加载约 54 MB，建议 Wi-Fi 下打开）
- **Release 打包下载**（[v2026-11-29.2 发布页](https://github.com/zhoumengyang17/create-photo-flipbook-ui/releases/tag/v2026-11-29.2)，附 SHA-256 校验）。为兼容命令行与各系统解压，附件为 ASCII 文件名，中文原名见 Release 资产标签：
  - [`wudu-chongqing-photobook-2x-20261129.html`](https://github.com/zhoumengyang17/create-photo-flipbook-ui/releases/latest/download/wudu-chongqing-photobook-2x-20261129.html) — 成品翻页书单文件（约 54 MiB，超清 2×，无外部依赖）
  - [`wudu-chongqing-3d-paper-pages-20261129.zip`](https://github.com/zhoumengyang17/create-photo-flipbook-ui/releases/latest/download/wudu-chongqing-3d-paper-pages-20261129.zip) — 3D 透明纸片包（约 377 MiB，39 张 PNG + 封面封底）
  - [`wudu-chongqing-pages-hd-20261129.zip`](https://github.com/zhoumengyang17/create-photo-flipbook-ui/releases/latest/download/wudu-chongqing-pages-hd-20261129.zip) — 逐页高清包（约 707 MiB，单页/跨页/纸片/索引）
- **离线单文件**：[`docs/index.html`](docs/index.html)（约 54 MB，无外部依赖；在 GitHub 文件页右上角点 **Download raw file** 下载，双击即可在浏览器阅读）
- **预览长图**：[76 页总览](project-records/05_预览图/总览_76页.jpg) ・ [3D 纸片总览](project-records/05_预览图/总览_39张3D.jpg)

## 贡献与社区

欢迎提交 Issue 与 Pull Request。参与前请阅读 [`CONTRIBUTING.md`](CONTRIBUTING.md)、[`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) 与 [`SECURITY.md`](SECURITY.md)，并使用 [`.github/ISSUE_TEMPLATE`](.github/ISSUE_TEMPLATE) 中的表单。`project-records/` 为历史归档、`docs/index.html` 为成品，请勿覆盖；版本变更见 [`CHANGELOG.md`](CHANGELOG.md)。

## 版权与边界

- **代码**：根目录 [`LICENSE`](LICENSE)（MIT）适用于 `photo-zine-flipbook/` 等原创代码与配置；`create-photo-flipbook-ui/` 上游为 <https://github.com/HaichaoLihc/create-photo-flipbook-ui>（MIT License，© 2026 Haichao Li，见其目录内 LICENSE），并附本机补充说明 `LOCAL-ENV.md`；three.js、Oswald 字体等第三方组件沿用各自许可。
- **摄影作品、成品 HTML 与 `project-records/` 全部记录**：不适用 MIT，保留所有权利，仅作个人作品展示，未经授权请勿转载、商用或二次发布；详见 [`NOTICE.md`](NOTICE.md)。原素材（含人物肖像）版权归拍摄者所有，人物页含换脸合成处理；如涉权益问题可通过 Issues 联系移除。
- 成品 HTML 可直接双击在浏览器打开（单文件、无外部依赖）；若浏览器拦截本地脚本，可 `python -m http.server` 后访问。