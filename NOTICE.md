# 版权与许可说明（NOTICE）

本仓库是「技能代码 + 个人摄影书项目记录」的混合仓库，不同部分适用不同条款。

## 1. 代码：MIT

以下**源代码与配置文件**适用根目录 [`LICENSE`](LICENSE) 的 MIT 许可，Copyright (c) 2026 zhoumengyang17：

- `photo-zine-flipbook/`（本地摄影书工程技能）；
- 仓库根的整理脚本、配置与文档排版结构（不含下条所列媒体与项目记录）。

## 2. 上游技能：MIT（第三方）

`create-photo-flipbook-ui/` 来自上游项目
<https://github.com/HaichaoLihc/create-photo-flipbook-ui>，
MIT License，Copyright (c) 2026 Haichao Li；其许可证全文保留在
[`create-photo-flipbook-ui/LICENSE`](create-photo-flipbook-ui/LICENSE)。
该目录内随附的第三方运行时（three.js、Oswald 字体等）沿用其各自许可：

- `assets/vendor/three-r128.min.js`：MIT，见 `THREE-LICENSE.txt`；
- `assets/fonts/`（Oswald）：SIL Open Font License 1.1，见 `OFL.txt`。

## 3. 摄影作品、成品与项目记录：保留所有权利（不适用 MIT）

以下内容**不属于 MIT 许可范围**，未经授权不得转载、商用、二次发布或用于训练数据集：

- `docs/index.html`（《雾都 · 重庆》成品翻页书，含全部页面图像与排版）；
- `project-records/` 下的全部文档、表格、CSV、预览图（含 `05_预览图/` 两张总览）；
- README 中引用的书页截图与摄影素材；
- GitHub Release 中附带的成品 HTML、逐页导出图、透明纸片包等二进制资产。

其中照片（含人物肖像）著作权归原拍摄者所有；部分人物页（p8、p14、p21、p22，页名 m292–m295）经过换脸合成处理，仅作个人作品展示。如权利人认为公开内容涉及肖像、著作权或其他权益问题，请通过 GitHub Issues 联系，将及时移除相关内容。

## 4. 大文件说明

逐页高清包与 3D 纸片包体积较大，不纳入 Git 仓库，仅通过 GitHub Release 附件分发；文件内容与 `project-records/` 中的索引、说明一致，版权状态同第 3 条。
