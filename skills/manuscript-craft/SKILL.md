---
name: manuscript-craft
description: 论文架构与写作。用于从证据搭叙事、拟大纲、写 Abstract/Introduction/Related Work/Method/Experiments/Conclusion、压缩重写和做段落级清晰度检查；引用核验和独立审稿使用其他技能。
---

# 论文架构与写作

实证稿先界定贡献类型，按[复验记录](../../references/empirical.md#review)说明最近工作、强对照与未覆盖情形。中英文摘要共同保留配置、时间范围、跨种子反转及主要限制。阈值表注交代显示精度和计算原值。每个结果数字回到冻结产物。

润色与去 AI 味遵守[保义润色](../academic-humanizer/SKILL.md)，保留原意、数据和结论强度。只有评审先指出问题且原始证据核实后，才可按[更正流程](../../references/studio.md#correction)另存新版本。图表走[现有绘图技能与视觉复核](../academic-figures/SKILL.md)。

生成文档时，表格默认使用[三线表](../../references/document-tables.md)，只保留顶线、表头下横线和底线。用户指定其他格式或模板时按其要求执行。

按段列出主张、证据和适用范围。范文只指导组织方式。提交前用[证据检查](../../references/verification.md#trace)找出已失效的数据引用，再回到图、表、摘要逐一复验。

涉及科研代码、Notebook、实验配置或据此得出的数字时，先执行[科研代码交叉审查](../research-code-review/SKILL.md)，按[项目用途](../../references/project-routes.md)选工具。未通过前，受影响的结论保留为待核查。

先决定“这篇论文要让读者记住哪一个可证明的转变”，再决定章节和句子。

## 选择主来源

1. `build_from_materials` 或完整图文论文：PaperSpine `sources/paperspine/paper-spine/SKILL.md`。
2. ML/CV/NLP 段落结构和审稿人阅读路径：Research Paper Writing。
3. 顶会 ML / Systems 投稿结构：AI Research `ml-paper-writing` 或 `systems-paper-writing`。
4. 证据不足、需要重建论证：Nature `nature-writing`。
5. 已有草稿先走 `academic-humanizer`，再按需要参考 Nature `nature-polishing` 或 Supervisor `paper-polish`。
6. ARS 的结构化论文模式与阶段流程：`ars/academic-paper/WORKFLOW.md`。
7. 引用键与参考文献库：Zotero connector；先查本地库，再核验关键条目。
8. LaTeX 编译：先运行 `latex-doctor`，再运行 `latex-compile`；详见
   [stem-tooling.md](../../references/stem-tooling.md)。

只加载当前章节需要的指南，不一次加载所有章节参考。

## 写作流程

1. 写一句话贡献和三条可验证证据。
2. 建立逆提纲：段落主题、承担作用、证据来源和过渡关系。
3. 先写图表故事，再写正文对应的观察、解释和边界。
4. 每段只承担一个信息角色；术语首次定义，后续保持一致。
5. 每个强主张链接到结果或来源；证据不足则弱化或删除。
6. 最后做反向检查：摘要、引言、结果、图表、结论是否讲同一个故事。

## 交叉评审

至少让 PaperSpine 的证据完整性、Research Paper Writing 的段落逻辑、Nature/领域写作的
读者预期三个视角之一检查初稿；对 ML 论文再加入 AI Research 的 reviewer-facing 检查。

## 输出

交付真实可编辑源文件，并附 `claim_evidence.csv`。不要用模板腔、AI 腔或泛化背景段填充证据空洞；
不要把“代码成功运行”写成“机制已被证明”。
