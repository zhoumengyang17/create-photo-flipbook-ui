# 《雾灯》v5 · 真实照片版

**2026.03 重庆—西江—贵阳 / 56 个跨页 / 112 页 / 内页 0 张 AI 图**


## 怎么打开

1. 双击 `打开摄影书_v5.cmd`（Windows，自带 HttpListener，不依赖 Python/Node）。
2. 或运行：`powershell -ExecutionPolicy Bypass -File serve_v5.ps1 -Port 4183`
3. 浏览器打开：`http://127.0.0.1:4183/index.html`
4. 现在已在跑：`http://127.0.0.1:4183/index.html`（端口 4183；v2=4180 / v3=4181 / v4=4182 都还在）。

> 不能直接双击 `index.html`：`file://` 会因 CORS 读不到 `book-data.js` 与页面图；必须走 HTTP。


## 这一版的核心

- 56 个跨页的主图全部来自 `D:\zmy\Desktop\0607\202603_a` 的真实原片；没有 ImageGen 重绘，也没有把照片改成插画。
- 封面：真实舷窗 `IMG_3841` + 竖排“雾灯”。
- 第 3–4 页：`IMG_3844` 机翼云海整幅；不是 AI 扩图。
- 第 31–32 页：`IMG_4206` 悬挂灯串整幅，和你喜欢的 v2 第 31–32 页同页；红桥夜景移到 **第 61–62 页（S31，`IMG_3968`）**。
- 第 111–112 页：后记 + `IMG_5434` 贵阳上空夜航。

## 设计参考

- Milk Books（象牙布面 / tonal title / full-bleed hero / 留白页）
- Glassette（统一边距 / 四边到边 / 尺度变化 / 忙静配对 / 同色温）
- Mixtiles（1–2 张最静 / full-bleed 少用 / 先故事弧再排图）
- GitHub `GraphicMeat/PhotoBooks`（hero-full / split-two-thirds / center-columns / panorama-band；跨书脊 slice）
- GitHub `ImmichPhotoBook`（spread 视图与 gutter 检查）
- LaTeX `photobook`（full bleed / partial bleed / spread 模板）

## 文件

- `book_v5/`：可直接跑的三维硬壳书阅读器（112 页 + 封面/封底）。
- `assets_v5/spreads/`：56 张 1880×1254 真实照片跨页母版。
- `assets_v5/cover/`：封面/封底 940×1254 与展开图。
- `work_v5/generation-manifest-v5.json`：逐页来源、时间、版式、文字。
- `work_v5/contact_v5.jpg`：56 页联络表。
- `work_v5/build_pages.py`：版式/纸纹/封面生成脚本。
- `sequence-plan-56-v5.md` / `rhythm-review-v5.md` / `creative-direction-v5.md` / `bugfix-56-v5.md` / `text-sources-v5.md`。

## 模型使用

- 这一版 **没有调用 V4.1 FLASH，也没有调用 sd5.0pro**。
- 不是“不会用”，而是把 AI 从正文里拿掉：用户要的是真照片，不是 56 张假跨页。
- 如果下一版要加 sd5.0pro，只用 1–2 张“雾/纸/光”的抽象过渡页，绝不替换纪实照片；用量会单独记账。

## 已验证

- 56 个跨页 / 112 页全部 940×1254；封面左右各 940×1254。
- `?p=1/2/3/4/16/31/46/56/57` 逐页截图，左页不再被前板内衬穿透。
- 连点 `next` 4 次只前进一步；动画中 `next/prev/goTo` 被锁。
- 深链 `?p=` 不再提前隐藏 loader；纹理失败时 loader 不再卡死。
- 旧 v2 / v3 / v4.56 运行时、旧文档、旧 zip 全部保留，没有覆盖。
