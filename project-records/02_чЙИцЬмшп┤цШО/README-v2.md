# 《雾灯》32 跨页摄影书

2026.03 重庆—黔东南西江千户苗寨—贵阳  
32 个内跨页 / 64 页 + 封面封底

## 打开

双击 `打开摄影书_v2.cmd`，会在本机 `4180` 端口启动预览并打开浏览器。  
当前已启动的地址：<http://127.0.0.1:4180/index.html>

如果端口被占用：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\serve_v2.ps1 -Port 4181
```

也可以直接打开 `book_v2/index.html`，但必须用 HTTP，不能 `file://`（Three.js 纹理会被 CORS 拦住）。

## 操作

- 点击书页左右两侧 / 拖动页角翻页
- 方向键左右翻页
- 底部圆点直接跳页；`?p=N` 可深链到第 N 个跨页（`p=1` 为 S01，`p=32` 为 S32，`p=33` 为封底）
- 右上角“纸张”可在无涂布、哑光铜版、光面照片、新闻纸、冷压棉纸、帘纹纸之间切换；本书默认“无涂布”
- 右上角喇叭开关翻页音效

## 文件结构

```
202603_a_photobook/
├─ book_v2/                     # 新版 32 跨页运行时
│  ├─ index.html
│  ├─ book.css                  # 暖灰展台、浅色 UI
│  ├─ book.js                   # 3D 硬壳翻页、纸张、音效
│  ├─ book-data.js              # 32 spreads / 66 faces
│  ├─ generation-manifest.json  # 母版→书页映射
│  └─ assets/pages/             # 66 张 940×1254 PNG
├─ assets_v2/spreads/           # 32 张 1880×1254 生成母版 + 封面
├─ work_v2/                     # 选片预览、联络表、构建脚本、截图
├─ creative-direction-v2.md
├─ sequence-plan-32.md
├─ rhythm-review-v2.md
├─ spread-sources-v2.md
├─ serve_v2.ps1
└─ 打开摄影书_v2.cmd
```

## 版本说明

- 旧版 9 跨页《雾灯》完整保留在 `book/`、`assets/spreads/`、旧文档与 `雾灯_202603_摄影书.zip` 中，未删除、未覆盖。
- 新版使用 `book_v2/`、`assets_v2/`、`*-v2.md` 另存。
- 新版母版统一 1880×1254；切页前去掉四周 30 px 拍摄边缘，再按正中切成 940×1254。映射见 `book_v2/generation-manifest.json`。

## 规格

- 封面：奶油纸板硬壳（哑光），竖排“雾灯”，舷窗照片，`2026.03 重庆—贵阳`
- 内页：奶油未涂布纸，大画幅照片 + 手撕小照 + 极细宋体
- 文字：27 句短句，页脚/纸带，字号约页高 2%
- 体积：`book_v2` 约 104 MB，其中 66 张书页约 97 MB
- 依赖：Three.js 已随运行时打包，无需安装；仅需本地 HTTP 服务
