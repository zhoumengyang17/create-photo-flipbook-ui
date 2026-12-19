# 本机运行环境说明（本地补充，非上游内容）

安装日期：2026-11-20　来源：https://github.com/HaichaoLihc/create-photo-flipbook-ui （main 分支 skills/create-photo-flipbook-ui）

## Python

系统 PATH 中没有 `python3`、`python`、`git`。可用解释器为沙箱自带的 Python 3.13.18（含 Pillow 13.0.0）：

```
C:\Users\zmy\AppData\Local\Doubao\User Data\sandbox_runtime\bases\fa694f517e5995233c80a9a8db5212c2\python\python.exe
```

PowerShell 调用时解释器和脚本都写字面路径，并加 `-X utf8`：

```powershell
& "C:\Users\zmy\AppData\Local\Doubao\User Data\sandbox_runtime\bases\fa694f517e5995233c80a9a8db5212c2\python\python.exe" -X utf8 "<SKILL_DIR>\scripts\make_contact_sheet.py" --output sheet.jpg img1.jpg img2.jpg
```

沙箱 bases 目录名可能随升级变化；若路径失效，用 `Get-ChildItem "C:\Users\zmy\AppData\Local\Doubao\User Data\sandbox_runtime\bases" -Directory` 重新定位 `python\python.exe`。

## 预览必须走本地 HTTP 服务

直接在 file:// 打开 `assets/3d-book/index.html` 时，Three.js 纹理被 CORS 拦截，页面报「N page images could not load」（实测 11/11 全失败）。技能 `references/book-editing.md` 给的方式是对的：

```powershell
& "<上面的 python.exe>" -m http.server 4173 --bind 127.0.0.1 --directory "<书稿输出目录>"
```

然后浏览器访问 http://127.0.0.1:4173/ 。

## 无头截图自检

系统无 Chrome，有 Edge：

```
C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe
```

```powershell
& "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --headless=new --use-angle=swiftshader --enable-unsafe-swiftshader --window-size=1440,900 --virtual-time-budget=12000 --user-data-dir="$env:TEMP\edge-flipbook" --screenshot="$env:TEMP\shot.png" "http://127.0.0.1:4173/index.html"
```

已在 2026-11-20 用 2 个对开＋占位封面实测：3D 硬壳书正常渲染，加载计数 11/11（6 个可见页面 + 5 张纸张纹理）。

## 依赖缺口

- `scripts/make_contact_sheet.py`：已实测可用（3 张测试图输出 768×672 contact sheet）。
- `scripts/photo_library.py`：需要外部 `photo-search` 引擎（`PHOTO_SEARCH_ENGINE_DIR` + 该引擎的 Python 解释器），本机未安装，语义检索/索引功能暂不可用；替代方案是直接浏览文件夹 + 用 make_contact_sheet.py 出联络表。
- 图像处理：Pillow 可用；ffmpeg 9.0.2 已在 PATH（`C:\Users\zmy\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_...\bin\ffmpeg.exe`），可用于对开页无损切分等操作。
