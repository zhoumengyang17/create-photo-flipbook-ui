# 《雾都 · 重庆》v7 · 32 跨页 / 64 页（＋ v2 云海跨页，共 33 跨页 / 66 页）

只有重庆的单行本。素材：`D:\zmy\Desktop\10260305`（索尼 03.05）、`D:\zmy\Desktop\10360306`（索尼 03.06）、`D:\zmy\Desktop\0607\202603_a` 中 2026-03-07 之前的照片，以及 6 张手机摄影附件（IMG_4212 / 3909 / 3936 / 4082 / 4101 / 4204，全部入书）。共 630 帧入池，0 张 AI 生成图。

## 命题
白天的雾把城市藏起来，夜里的灯把它交还。五个乐章：夜航落地 → 白日雾市 → 霓虹初上 → 江畔白日 → 蓝调时刻 → 后记。结构性回环：来福士白天灰色巨构（S07/S25）↔ 傍晚烧成红帆（S26 时间四联 → S27 峰值）。

## 打开
- 预览：`http://127.0.0.1:4185/index.html`（`serve_v7.ps1`，双击 `打开摄影书_v7.cmd`）
- `?p=1` 第一跨页；`?p=53` 蓝调峰值；`?p=63` 后记；无参数为闭合封面。
- 不要直接双击 index.html（file:// 会被 CORS 拦截）。

## 封面
以 v2 网页里**实际在用的封面页** `book_v2/assets/pages/cover-right.png`（940×1254）为底，封底直接用 `cover-left.png`；这两张图顶部/左侧各有 7–9px 背景白（原裁切残留），生成时用镜像纸纹封到边（见 `cover_seal.py`），所以书壳四周没有白色描边。只处理两处文字：
1. 「雾灯」抹掉——不是贴一块色，而是用同页真纸纤维补回去（低频取自原纸面、高频取自同页空纸，框边羽化），纸纹连续、放大看不出补丁；
2. 写上手写体「雾都」（v4 同款汉仪黄科行书），墨压在纸纹上，字芯保留纸纤维；
3. 底部「—贵阳」去掉，只留「2026.03 重庆」，字号按 v2 原墨迹框反推拟合（数字 61×21、中文 67×26，位置同 v2 的 77/1172）。

- 双页母版 `assets_v7/cover/wudu_page_master.jpg`（1880×1254，左 cover-left + 右新版）
- 生成器 `work_v7/cover_exact_page.py`（`build(save=True)` 可复现）
- 正式页 `book_v7/assets/pages/cover-front.jpg` / `cover-back.jpg`；书里实际引用 `cover-front-wd4.jpg` / `cover-back-wd4.jpg`（换文件名绕浏览器缓存）
- 历史：`wudu_exact_master.jpg`（用书壳俯拍图 cover_v2.jpg 为底的上一版，四周带背景白边）、`varA_*`、`varB_*`、`prev_wudeng_varA_*`

## 第 3–4 页：v2 云海跨页（原样插入）
- 取自 v2 书第 3–4 页：`book_v2/assets/pages/s02-left.png` / `s02-right.png`，原样复制为 `book_v7/assets/pages/v2s02-left.png` / `v2s02-right.png`，未重绘、未加字。
- `book-data.js` 里作为独立跨页 `v2s02` 插在 s01 之后，页码由 `cqbuild.py` 的 `PAGE_SHIFT=1` 顺延两页（从此 s02 起是 5/6，全本 66 页）。
- 这一跨页在 v2 里本就没有页码，插入后同样不显示页码。

## 逐页选择
每跨页两个候选，见 `work_v7/opts/s01_a.jpg … s32_b.jpg` 与五张总览表 `batch1_review / batch_r2 … r5`。
当前预览用的是推荐组合（`work_v7/choices.json`）。回复每页选择（如「S01A S02B …」或「按推荐」）后：
1. 更新 choices.json
2. `python work_v7\cqbuild.py --final`
3. `python work_v7\assemble_v7.py`
4. 重新打包（不覆盖历史版本）

## 文件
- 母版 `assets_v7/spreads/s01–s32.jpg`（1880×1254）；封面 `assets_v7/cover/`
- 切页 `book_v7/assets/pages/`（64 页 + 2 封面，940×1254）
- 排页表 `work_v7/plan_v7.py`；生成器 `work_v7/cqbuild.py`；素材读取 `work_v7/cqlib.py`
- 素材池 `work_v7/pool_cq.csv`（630 帧）；联络表 `work_v7/cq_*.jpg`
- 美术方向 `creative-direction-v7.md`

## 历史版本
v2–v6 全部保留：4180 / 4181 / 4182 / 4183 / 4184；本书 4185。旧 zip 均未覆盖。