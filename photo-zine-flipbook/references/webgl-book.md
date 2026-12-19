# 3D 翻页书：结构与坑

## book.js 关键结构

```js
W/H          // 按 pageWidth/pageHeight 保持比例
OH  = 0.03   // 封面板 overhang
JNT = 0.014  // 书脊关节
BT  = 0.02   // 灰板厚 2mm
BEV = 0.0045 // 板边圆角（会形成一圈高光）
GROOVE = 0.062  // 书脊凹槽
TURNIN = 0.024  // 包边

EDGE_TINTS = ["#e9e0cf","#dfd5c3","#ece3d4","#dad0be",
              "#e6dccc","#d8cdba","#eae1d1","#ded3c1"]   // 书口切边色

ribbonGeometry()  // 生成 head/tail/fore-edge 三条切边
boardGeometry()   // 封面图投影 wrap 到板边，wrapBlur 柔化包边

LoadingManager onProgress → "Loading pages n/total"
manager.onLoad + fontsDone → 加 #loader.done
```

`.loader.done{opacity:0}` 在 `book.css` 里，加载遮罩消失才算加载完。

## 缓存与端口

- 端口按版本：4180=v2、4181=v3、4182=v4、4183=v5、4184=v6、4185=v7。`serve_vN.ps1` 只服务 `book_vN`。
- **改任何 js/图都要换名或加 `?v=`**：
  - `book-data.js?v=`
  - `book.js?v=`
  - `index.html` 自身用 `?v=`（页面级）
- `Cache-Control: no-store` 不够，浏览器内存缓存仍会命中。
- 想永久规避：页图换文件名（`s14-right.jpg` → `s14-right-30.jpg`），`book-data.js` 指向新名。

## browser-use 验收

```python
import aha_browser_use as bu
bu.list_tabs() / bu.switch_tab(targetId)
bu.click_xy(x, y)          # 0–1000 页面坐标；click 不接受 x/y 关键字
bu.js("document.title")    # bu.title 不存在
bu.screenshot() / bu.console_messages()
```

三条硬规则：
1. **切 tab 后必须 `click_xy` 让页面获得焦点**（`document.hasFocus()==true`），否则 WebGL canvas 全黑，`readPixels` 也是 0,0,0。
2. 书加载 3–8 秒；等 `#loader` 有 `done` class 再截图。
3. 同 URL 参数不同会产生多个 tab，标题可能是缓存旧值，用 `?v=` 开新页面最稳。

## 截图验收清单

- 闭合封面：上沿、左沿、书口切边
- 打开跨页：书脊两侧是否有异常亮/暗带
- 满幅页：图片是否真的到边（不要留 1px 纸色）
- 页码：首末页抽查，插页后全书页码是否整体偏移

## Windows 环境注意

- PowerShell 不支持 heredoc（`python - <<EOF` 报 Missing file specification）。
- 内联 python 里 f-string 带双引号容易被 PowerShell 解析失败——写成 `.py` 文件再跑。
- `file://` 打开书会因 CORS 失败，一律 http。
