---
name: research-dissemination
description: 学术展示与成果交付。用于论文 LaTeX/PDF/DOCX 排版、组会/会议 PPT、海报、讲解稿和 HTML 报告；投稿、上传或公开发布仍需单独授权。
---

# 学术展示与成果转化

DOCX、WPS 与课程报告先读[模板、公式和分页核查](../../references/paper-delivery.md)，调用[只读结构检查](../../references/verification.md#docx)。刷新目录并逐条核验最终印刷页码，单独说明实际使用的渲染器。随实证稿给出复现包和答辩要点。

润色与去 AI 味遵守[保义润色](../academic-humanizer/SKILL.md)，保留原意、数据和结论强度。只有评审先指出问题且原始证据核实后，才可按[更正流程](../../references/studio.md#correction)另存新版本。图表走[现有绘图技能与视觉复核](../academic-figures/SKILL.md)。

生成文档时，表格默认使用[三线表](../../references/document-tables.md)，只保留顶线、表头下横线和底线。用户指定其他格式或模板时按其要求执行。

构建最终文档前对已登记的主张做[证据检查](../../references/verification.md#trace)。逐项确认版本一致后再导出。导出后检查表格、图注和正文中的数字能否回到同一份输入。

涉及科研代码、Notebook、实验配置或据此得出的数字时，先执行[科研代码交叉审查](../research-code-review/SKILL.md)，按[项目用途](../../references/project-routes.md)选工具。未通过前，受影响的结论保留为待核查。

同一科学内容可按读者重新组织，但不能改变事实和证据边界。

## 路由

- LaTeX/PDF：`latex@openai-bundled` 的 `latex-doctor` 与 `latex-compile`。
- 论文 Word：Nature `nature-paper2word`。
- DOCX 编辑与渲染检查：`documents@openai-primary-runtime`。
- 可编辑 PPTX：`presentations@openai-primary-runtime`。
- 论文 PPT / 组会汇报：Nature `nature-paper2ppt` 或 ARIS `paper-slides`。
- 海报：ARIS `paper-poster` / `paper-poster-html`。
- 会议演讲：AI Research `presenting-conference-talks` 或 ARIS `paper-talk`。
- 图片型 PPT 重建：Nature `nature-image2ppt`。
- HTML 报告 / 可视化：ARIS `render-html`、`research-wiki`。

## 制作流程

1. 锁定受众、时长/页数、场所模板和必须传达的三个结论。
2. 从论文证据契约生成故事板，而不是逐段复制正文。
3. 使用真实图表或可编辑源文件；生成式图片只用于概念草图。
4. 实际渲染并检查字体、裁剪、公式、图表分辨率、引用和演讲备注。
5. 对外提交、上传、公开、付款和联系第三方保持独立授权。

工具选择、PDF 与排版检查见 [stem-tooling.md](../../references/stem-tooling.md)。

## 交叉评审

叙事评审检查“是否只有一个清晰主线”；科学评审检查“每页声称是否有证据”；视觉评审检查
“远距离可读、色盲友好、图表没有被裁切”。最终保留源文件和可复现构建命令。
