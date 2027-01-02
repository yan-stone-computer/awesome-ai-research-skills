---
name: adversarial-review
description: 交叉审稿与第一性原理反驳。用于投稿前评审、红队检查、交叉方法评审和拒稿风险排序；需要改写论文或回复审稿人时使用写作或返修技能。
---

# 交叉审稿与第一性原理反驳

按[意见核对](../../references/empirical.md#review)区分课程完成度与投稿贡献。分开登记转述、原页目检、文内复算及原始数据重跑。不同评价中的图数、泄漏疑点和区间含义先找证据，无法判定就列最小验证。不得平均分数代替论证。

润色与去 AI 味遵守[保义润色](../academic-humanizer/SKILL.md)，保留原意、数据和结论强度。只有评审先指出问题且原始证据核实后，才可按[更正流程](../../references/studio.md#correction)另存新版本。图表走[现有绘图技能与视觉复核](../academic-figures/SKILL.md)。

生成文档时，表格默认使用[三线表](../../references/document-tables.md)，只保留顶线、表头下横线和底线。用户指定其他格式或模板时按其要求执行。

区分计划评审和实际评审。逐席记录实际材料版本、是否看过其他意见、哪些来源共用。缺信息标 unknown。两种工具复算一致也不能替代独立审稿。

涉及科研代码、Notebook、实验配置或据此得出的数字时，先执行[科研代码交叉审查](../research-code-review/SKILL.md)，按[项目用途](../../references/project-routes.md)选工具。未通过前，受影响的结论保留为待核查。

目标不是给分，而是找出会改变录用、可信度或可复现性的具体问题。

## 评审席位

按证据选择三席，至少包含一个“问题/贡献”视角和一个“方法/统计”视角：

1. ARS `academic-paper-reviewer`：结构化同行评审和编辑决策。
2. Nature `nature-reviewer`：意义、有效性和主要/次要问题。
3. Supervisor `pre-submission-reviewer`：顶会视角和写作清单。
4. PaperSpine review policy：实际稿件、图表和渲染产物的独立评审。
5. AI Research `rigor-reviewer`：证据相关性、可证伪性、范围校准和论证完整性。
6. Research Paper Writing `paper-review`：贡献、清晰度、实验强度、评价完整性和方法设计。

## 独立执行

- 给各席位相同原始材料，不给其他席位结论。
- 无法隔离上下文时明确 `same-context-cross-check`。
- 同模型族的另一次运行标记 `same-family` / `provisional`，不能写成独立验证。
- 不伪造审稿人、评分、接受概率或 PASS。
- 评审包保持 `NOT_CALIBRATED`，除非有真实校准证据。

## 第一性原理攻击

逐个核心主张检查：隐藏假设、因果替代解释、最简单强基线、反例、数据泄漏、范围外推、
指标游戏和失败样本。任何 CRITICAL 问题优先于语言润色。

## 输出

```text
决策风险摘要
CRITICAL / MAJOR / MINOR 问题
证据位置与缺失证据
共识
保留分歧
最小修复实验
修改优先级（非形式评分）
```

若多数方法一致但一个好评审提出可验证反例，保留反例并把实验放在摘要之前。

完整稿件送审前核对一次原始证据，返修后复核受影响的主张、图表和引文。对照[方法来源](../../references/method-updates.md)，避免把同源评审包装成独立意见。
