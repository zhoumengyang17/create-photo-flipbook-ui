---
name: photo-zine-flipbook
description: 用本地真实照片做编辑型摄影书（zine/photobook），并交付可翻页的 3D 网页书；也用于按旧版页面做像素级封面复刻、修掉裁切残留的白边、把某页改成满幅大图、逐页改文案并重渲。触发场景：本地照片库选片排页、跨页母版渲染、切页组装 WebGL 翻页书、把旧版封面「一模一样」地搬过来只改书名/地名、用户说「还是有一圈白边」「这页太突兀」「把第 X 到 Y 页的字改成…」。
---

# Photo Zine / Flipbook

把一堆本地照片变成一本能翻的 3D 网页书，并保证每一页都能被用户点名修改后精确重渲。

## 0. 铁律

- **克制使用AI 图**（除非用户明确要求）。默认全书不少于80%为真实原片。
- **母版 1880×1254，切页 940×1254**（跨页中线 940）。所有版式都在这套画布上排。
- **改任何一张图都换文件名**（`x.jpg` → `x-29.jpg`），再去 `index.html` 把 `book-data.js?v=` 加一。`Cache-Control: no-store` 绕不过浏览器内存缓存。
- **历史版本不覆盖**：新版本按 `book_vN` 另存，新建 `serve_vN.ps1` 用新端口。
- 一次只重渲改动的那一页，不要为改一句话重跑全书。

## 1. 流程

### 1.1 建素材池
1. 扫目录生成 `pool_<name>.csv`：`key,path,exif_datetime,w,h`。key 用 `前缀_文件名`（`A_IMG_3947`、`S05_IMG_1234`、`P_IMG_4090`），前缀区分来源目录，手机附件单独前缀。
2. 建缩略图缓存与联络表（每 40 张一张 6 列拼图），逐张目检，把内容写进"内容地图"：时间、地点、画面、可用的情绪点。
3. 手机附件 EXIF 常是假日期，单独标注，不用它排序。

### 1.2 定方向、排页
- 先写一句命题（例：白天的雾把城市藏起来，夜里的灯把它交还），再分乐章，再排页。
- `sequence-plan-<ver>.md`：一行一跨页，写 `sid / 时间 / 乐章 / 配图 key / 版式 / 文案`。
- `plan_<ver>.py`：机器可读的同一张表，每跨页给 `opts.a` / `opts.b` 两候选，字段 `sid,date,chapter,text,opts{layout,imgs,dark,bw,stamp,bg}`。
- 用户要"每页给选项"时，两候选渲成 `opts/s01_a.jpg … s32_b.jpg`，拼 5 张总览表交付，同时给推荐组合 `choices.json`。

### 1.3 渲染跨页
`scripts/render_spreads.py` 是渲染骨架：`Book(item, idx)` + `lay_*()`，`idx` 决定页码。版式清单、字号、颜色见 `references/layout-and-type.md`。

- `lay_title`：左页竖排书名 + 引文，右页满幅照片，图注压图不加底块
- `lay_cinema`：照片 0–1104 + 底部 150 字条（正文 28pt）
- `lay_duo_dark` / `lay_duo_text`：双联，中间一道 1px 分隔线
- `lay_photo_memory`：左原片 / 右"你的镜头"对置
- `lay_full_bleed_text`：单图铺满 1880×1254，底部渐变压暗，正文压右下暗部
- `lay_last`：后记，左文右图

页码 `2*k+1 / 2*k+2`；`PAGE_SHIFT` 控制插页后的整体偏移。

### 1.4 切页与组装
1. `--final` 按 `choices.json` 渲全部母版到 `assets_<ver>/spreads/`（1880×1254），同时切左右页到 `book_<ver>/assets/pages/`。
2. 书目录固定结构：`index.html` + `book.css` + `book.js` + `book-data.js` + `assets/pages/` + `assets/fonts/` + `vendor/`（three.js 与字体本地化，不许走 CDN）。
3. `book-data.js`：`pageWidth/pageHeight`、`frontCover`、`backCover`、`spreads[{id,left{file,alt},right{file,alt}}]`。插页就插一条 spread，并重算全书页码。

### 1.5 起服务与验收
`scripts/serve_book.ps1 -Root book_<ver> -Port 41xx`。`file://` 打开会因 CORS 全黑，必须走 http。

WebGL 验收套路见 `references/webgl-book.md`：等 `#loader.done`、切 tab 后必须点击让页面获得焦点、用 `bu.click_xy`、截图放大看边缘。

### 1.6 打包交付
- 阅读版 zip：书目录 + `serve.ps1` + `打开*.cmd` + README（解压双击即可看）。
- 工程包 zip：`plan_*.py`、渲染器、`choices.json`、`pool_*.csv`、母版、封面历史、文档。
- 候选包 zip：全部 `opts/*.jpg` + 总览表。
- 三包分开，别塞成一个 200 MB 的怪物；附一份「怎么再编辑」的 md。

## 2. 用户返工指令对照表

| 用户说 | 真正要做的 |
|---|---|
| "封面要和旧版完全一样" | 找**旧版网页实际在用的那一页资产**（`book_old/assets/pages/cover-right.png`），不是书壳俯拍图。见 `references/replica-cover.md` |
| "还是有一圈白边" | 先分辨：图自带背景白 / 书口切边 / 板边高光。前两者可修，第三个是 3D 书结构，调 `EDGE_TINTS` 让它变暖变暗 |
| "这块底纹框太突兀" | 去掉照片上的米色图注底块，图注改浅色字直接压图，页码同步改浅色 |
| "只保留左边这张，铺满整页" | 用 `lay_full_bleed_text`，单图 cover 裁切铺满，底部渐变压暗，正文压右下 |
| "把第 X 到 Y 页的字改成…" | 页码换算成 sid：`sid = (起页码-1)/2 - PAGE_SHIFT`（0 基），改 `plan_*.py` 的 `text`，只重渲这一页 |
| "加在第二页后面" | `book-data.js` 插 spread + `PAGE_SHIFT+1` + 重渲全部页（页码是画在像素里的） |

## 3. 交付前自检

跑 `scripts/verify_book.py book_<ver>`：
- 每个 `file` 都存在且是 940×1254；
- spread 数量 = 期望页数的一半；
- 没有重复 `id`。

## References
- `references/layout-and-type.md` — 版式、字号、颜色、字体、排印规则
- `references/replica-cover.md` — 旧版封面像素级复刻 + 白边处理
- `references/webgl-book.md` — 3D 书结构、缓存坑、截图验收
- `scripts/render_spreads.py` — 跨页渲染骨架（Book + lay_*）
- `scripts/retouch_paper.py` — 纸纹补字（抹掉旧字、补回纸纤维）
- `scripts/verify_book.py` — 书目录一致性校验
- `scripts/serve_book.ps1` — 本地 HttpListener 服务器
