# 3D Flipbook: Structure and Pitfalls

## book.js key structure

```js
W/H          // keeps aspect ratio from pageWidth/pageHeight
OH  = 0.03   // cover board overhang
JNT = 0.014  // spine joint
BT  = 0.02   // gray board thickness 2mm
BEV = 0.0045 // board-edge bevel (forms a ring of highlight)
GROOVE = 0.062  // spine groove
TURNIN = 0.024  // turn-in

EDGE_TINTS = ["#e9e0cf","#dfd5c3","#ece3d4","#dad0be",
              "#e6dccc","#d8cdba","#eae1d1","#ded3c1"]   // page-edge cut colors

ribbonGeometry()  // builds the three cut edges head/tail/fore-edge
boardGeometry()   // projects the cover image wrap onto board edges, wrapBlur softens turn-ins

LoadingManager onProgress → "Loading pages n/total"
manager.onLoad + fontsDone → adds #loader.done
```

`.loader.done{opacity:0}` lives in `book.css`; loading is complete only when the overlay disappears.

## Cache and ports

- Ports by version: 4180=v2, 4181=v3, 4182=v4, 4183=v5, 4184=v6, 4185=v7. `serve_vN.ps1` serves only `book_vN`.
- **Any js/image change needs a new name or a `?v=` bump**:
  - `book-data.js?v=`
  - `book.js?v=`
  - `index.html` itself uses `?v=` (page level)
- `Cache-Control: no-store` is not enough — the browser memory cache still hits.
- To avoid this permanently: rename page images (`s14-right.jpg` → `s14-right-30.jpg`), point `book-data.js` at the new name.

## browser-use verification

```python
import aha_browser_use as bu
bu.list_tabs() / bu.switch_tab(targetId)
bu.click_xy(x, y)          # 0–1000 page coordinates; click does not accept x/y keywords
bu.js("document.title")    # bu.title does not exist
bu.screenshot() / bu.console_messages()
```

Three hard rules:
1. **After switching tabs you must `click_xy` to give the page focus** (`document.hasFocus()==true`), otherwise the WebGL canvas is all black and `readPixels` returns 0,0,0.
2. The book loads in 3–8 seconds; wait until `#loader` has class `done` before screenshotting.
3. Different URL params create multiple tabs; titles may be stale cache — opening a new page with `?v=` is the most reliable.

## Screenshot verification checklist

- Closed cover: top edge, left edge, page-edge cut
- Open spread: any abnormal bright/dark bands beside the spine
- Full-bleed page: does the image really reach the edge (no 1px paper color left)
- Page numbers: spot-check first and last pages; after inserting pages has the whole book's numbering shifted

## Windows environment notes

- PowerShell has no heredoc (`python - <<EOF` reports Missing file specification).
- Inline python with f-strings containing double quotes easily fails PowerShell parsing — write a `.py` file and run it.
- Opening the book via `file://` fails CORS — always http.