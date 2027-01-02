---
name: academic-figures
description: 科研绘图、论文配图与视觉复核。按任务复用 Nature、ARIS、Supervisor、PaperSpine、AgentFigureGallery、Vision、Visio、Draw.io 和现有 Python 或 R 代码。用于数据图、架构图、图形摘要、多面板与投稿前检查。
---

# 科研绘图与视觉复核

架构图和图例按[最终尺寸验收](../../references/paper-delivery.md#figures)。一幅图出现遮挡或标记错误时检查同源全部图，逐一比对图例、纹理、图注和正文。记录实际检查数，不能只凭 SVG 生成成功判定。

先找已有绘图脚本、可编辑源、期刊要求和原始数据。修图只改指定部分，保留原版。每张图写清读者要判断的问题、支持它的证据和不能据此推出的结论。文档遵循[三线表](../../references/document-tables.md)默认样式，用户另有要求时从其规定。

## 选择一个主方法

有现成工程就沿用其语言和工具。可用 [MCP](../../references/studio.md) 的 `figure_skill` 定位下面的指引，只读当前需要的一份。遵守本项目的数据、评审、权限与隐私要求，不自动执行上游安装或外发指令。

- 确定图在文章中的作用时用 [PaperSpine](../../sources/paperspine/paper-figure/SKILL.md)。区分问题动机、系统概览与实验结果时用 [Supervisor](../../sources/supervisor/skills/figure-designer/SKILL.md)。
- 有数值坐标的图用 [Nature](../../sources/nature/skills/nature-figure/SKILL.md) 的 Python 或 R 工作流。ML 实验用 [academic-plotting](../../sources/ai-research/AI-Research-SKILLs/20-ml-paper-writing/academic-plotting/SKILL.md) 的数据分支。配对数据保留个体连线，分布图保留样本信息，多面板对齐量纲和共享尺度。缺数据只交设计和缺口。
- 新建可编辑架构图优先用 [ARIS FigureSpec](../../sources/aris/skills-codex/figure-spec/SKILL.md) 和[配套渲染器](../../sources/figure-spec/figure_renderer.py)。以这里的路径为准，执行 [validate 和 render](../../references/studio.md)。已有源文件则复用 [Draw.io](../../sources/supervisor/skills/drawio-reconstruction/SKILL.md) 或 [Visio](../../sources/visio/rebuild-guidelines.md)。要求 VSDX 时先核实 Visio 环境，用原生形状、文本和连接器，检验拖动和重开。
- 机制图或图形摘要用 [Academic Figure Prompt](../../sources/academic-figure-generator/repo/academic-figure-prompt/SKILL.md) 或其[浅色风格](../../sources/academic-figure-generator/repo/academic-figure-prompt-pastel/SKILL.md)。用 Vision 解读参考图并指导现有图像工具生成示意草图，核实机制后用矢量工具补文字和箭头。区分观察、已证实机制与假设。禁止生成实验图像、数据点、误差线或虚构标识。

## 参考与复核

1. 有构图需求时查 [AgentFigureGallery](../../references/studio.md)，优先复用已安装的图库与偏好，否则用 `figure_references` 查离线索引。用 Vision 打开候选，核实实际图型，写明采用的布局和舍弃的元素。只借构图。不得抄图或从参考图搬运数值。
2. 每面板记录主张、原始行、变换、样本量、单位、误差定义和图注。科研代码与计算必须先过[交叉审查](../research-code-review/SKILL.md)。发现数字有误时仅登记疑点，遵守[更正规则](../../references/studio.md#correction)。
3. 把导出物按投稿尺寸栅格化再打开。逐面板核对方向、图例、轴、文字、遮挡、灰度可辨性和图注。定量数据从源文件独立核对。看不清或无法读图就列未验证项。交付可编辑源、预览、数据定位和复核结论。
