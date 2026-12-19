# 版式与排印

## 画布与常量

```python
W, H = 1880, 1254      # 跨页母版
MID = 940              # 书脊中线；切页 940×1254
PAGE_SHIFT = 0         # 插页后页码整体偏移（跨页数）

PAPER   = (242,236,224)   # 雾白纸
CHAR    = (17,17,16)      # 墨黑页底
INK     = (28,26,23)
INK_SOFT= (82,74,64)
AMBER   = (198,124,61)    # 唯一强调色
WHITE   = (244,239,229)
MUTED   = (150,140,124)   # 小字/日期
```

## 字体

| 用途 | 文件 |
|---|---|
| 手写书名、手写句 | `C:\Windows\Fonts\hanyihuangkexingshufan.ttf` |
| 正文、引文 | `NotoSerifSC-VF.ttf` |
| 粗黑大标题 | `sanjiheisongtijicu.ttf` |
| 小字、图注、日期 | `NotoSansSC-VF.ttf` |
| 数字、时间码 | `consola.ttf` / `consolab.ttf` |

**坑**：字体路径是字符串，取字号必须 `F(FONT_HAND, 54)`；写成 `FONT_HAND(54)` 会 TypeError。

## 字号（1880×1254 画布上）

| 元素 | 字号 | 颜色 |
|---|---|---|
| 竖排书名 | 184 | INK |
| 章节大标题 | 40 | INK |
| 底部字条正文 | 26–28 | 深底用 WHITE，浅底用 INK |
| 满幅图上的正文 | 26 | (243,236,223) + 1px 描边 |
| 手写句 | 54 | AMBER |
| 图注 stamp | 10 | 压暗部用浅色，压纸面用 INK_SOFT |
| 页码 | 10（mono） | 浅底 (118,106,90)，暗底 (206,196,180) |
| 日期 | 9（mono） | MUTED |

## 版式要点

- **文字永远不要放在照片上再叠一个色块**。要么留出纸面，要么把字压进画面暗部（可加 1px 深色描边）。米色小底块在照片上会像贴纸，用户会要求去掉。
- **满幅页**：图 cover 裁切铺满，用 `numpy` 做底部渐变压暗（`alpha = clip((y-y0)*k, 0, max)`），正文压右下角暗部，右对齐到 `x=1822`。
- **双联页**：两图各 940 宽，中间 1px `(158,143,120)` 线；底部 134px 纸/墨色字条。
- **竖排文字**：逐字 `d.text` 下移，字距用 `gap` 参数（书名 gap 188，手写 gap 140）。
- **页码**：`2*k+1`（左）、`2*k+2`（右）；k = 跨页索引 + PAGE_SHIFT。

## 切页

```python
spread.crop((0,0,940,1254)).save(f"{sid}-left.jpg", quality=92, optimize=True)
spread.crop((940,0,1880,1254)).save(f"{sid}-right.jpg", quality=92, optimize=True)
```

页码是画进像素的，插页后必须全书重渲。
