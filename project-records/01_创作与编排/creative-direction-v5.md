# 《雾灯》v5 创作方向：真实照片版

## 核心决定

v4.56 的问题是“每个跨页都被 AI 重画一遍”，读者看到的是 56 张生成图，而不是 2026 年 3 月的那趟旅行。v5 把方向反过来：**真实原片是主角，设计只做编排**。


## 三条硬规则

1. **内页 0 张 AI 图**。56 个跨页的每一张主图都来自 `D:\zmy\Desktop\0607\202603_a` 的原始文件；HEIC / JPG / DNG 都按原片读取。
2. **每个跨页至少一张真实照片**。可以是一张整幅、两张双联、一张主图 + 一张小图；不允许纯 AI 插画占跨页。
3. **AI 只在“允许的艺术位置”**。这一版实际用量是 0；封面/封底也使用真实舷窗与奶油纸。若以后要加 sd5.0pro，只做 1–2 张过渡页/纹理页，不碰纪实照片。

## 视觉语言

- **奶油纸**：`#EEE6D6`，细纤维、极轻暖光，不做厚重纹理贴图。
- **窄边**：照片外边距约 56px（940 宽页），保留 v2 的“整幅照片 + 窄奶油边”气质。
- **整幅**：只给峰值页；照片从外缘到书脊，四边都到边（full bleed），不做半吊子。
- **双联**：两页各自一张，照片之间不贴在一起；用同一色温、同一曝光。
- **小图**：像贴在纸上的银盐小样，10px 白边 + 轻投影，给“人”的尺度。
- **字**：标题/页名用 Noto Serif SC（正文 350、标题 650），手写注记用三极楚瑶行楷，诗/展示标题用阿嫲云行书。
- **诗**：竖排，两行，不加标点；让页面的空气进来。

## 网络 / GitHub 参考

这些不是“感觉参考”，是具体被采用的规则：

- [Milk Books · Italy Photo Book](https://www.milkbooks.com/blog/inspiration/recreating-the-viral-italy-photo-book/)：象牙布面、低对比 tonal title、full-bleed hero、少量留白页、章节分隔。→ 封面用真实舷窗 + 竖排低对比标题；内页保留留白页。
- [Glassette · photobook like a magazine](https://www.glassette.com/discover/the-edited-space/creative-ways-for-making-a-photobook-that-looks-like-a-magazine)：全书只设一次边距；full-bleed 四边都到边；不断改变尺度；允许空白页；忙图配静图；颜色在同一世界。→ 56px 边距、16 个整幅、26 个短句页、暖灰/奶油统一色温。
- [Mixtiles · photo book layouts](https://www.mixtiles.com/blog/photo-books/best-photo-book-layouts)：1–2 张最静、3–4 张成场景、5–9 张更热闹；full-bleed 少用；先定故事弧再排图。→ 全书 16 个整幅，不滥用；先排重庆—西江—贵阳的弧，再排页面。
- [GitHub · GraphicMeat/PhotoBooks PR #2](http://www.shturl.cc/a3c1809c0e374f9ab30e3be8f8470282)：`hero-full`（1 图整幅）、`split-two-thirds`（2:1 大图 + 叠小图）、`center-columns`、`panorama-band`；并明确处理了跨书脊的 `slice()`。→ v5 用 full / left / right / diptych 四种骨架，跨页图在切页时按书脊中线精确切。
- [GitHub · ImmichPhotoBook Wiki](http://www.shturl.cc/83750f9f7891eda90f9f287b8c82c8e4)：spread 视图、gutter 检查、缩略图滚动；提醒“跨书脊槽位在部分工具里不支持”。→ v5 的 112 页在切页后逐页检查书脊；不用半吊子跨页。
- [LaTeX photobook](http://svn.allbsd.org/texlive/tags/texlive-2023.0/Master/texmf-dist/doc/latex/photobook/photobook.pdf)：full bleed / partial bleed / spread 模板。→ 确认“整幅要真的到边”，不是只把图放大。

## 和 v2 的关系

- v2 的封面：真实舷窗 + 奶油布面 + 竖排“雾灯”。v5 保留这个骨架，但把照片换成同一趟航班的 `IMG_3841`，标题加重到 650。
- v2 的第 3–4 页：真实机翼 + 云海整幅。v5 用 `IMG_3844`，不 AI 扩图，保留窗框和云的层次。
- v2 的第 31–32 页：悬挂灯串整幅。v5 把这组灯串放回 **第 31–32 页（S16，`IMG_4206`）**，和 v2 同页；红桥夜景移到 **第 61–62 页（S31，`IMG_3968`）**，作为另一个峰值。

## 这一版不做什么

- 不把照片做成插画；不补不存在的云、不换天、不修掉窗框划痕。
- 不用 AI 生成“假城市”“假灯笼”“假人脸”。
- 不为了满版而裁掉人物的头；宁可留奶油边。
