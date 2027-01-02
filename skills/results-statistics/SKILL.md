---
name: results-statistics
description: 统计分析与结果归因。用于分析原始结果、检查统计报告、误差与消融、把结果映射到主张并排查替代解释；需要先设计新实验时使用实验设计技能。
---

# 统计分析与结果归因

对排序与复核预算按[决策规则](../../references/empirical.md#decision)复算，区分逐笔报警与分批排名。按[不确定性检查](../../references/empirical.md#uncertainty)覆盖主业务指标、抽样失败、块长、重训与跨期变异。解释反向指标时查并列、零分和逐例分歧。事后解释单列。

润色与去 AI 味遵守[保义润色](../academic-humanizer/SKILL.md)，保留原意、数据和结论强度。只有评审先指出问题且原始证据核实后，才可按[更正流程](../../references/studio.md#correction)另存新版本。图表走[现有绘图技能与视觉复核](../academic-figures/SKILL.md)。

生成文档时，表格默认使用[三线表](../../references/document-tables.md)，只保留顶线、表头下横线和底线。用户指定其他格式或模板时按其要求执行。

先从单个样本还原分子、分母和预处理路径，再核对完整汇总。对等权配对运行使用[独立重算](../../references/project-routes.md)。将结论和相关原始文件加入[证据检查](../../references/verification.md#trace)。

涉及科研代码、Notebook、实验配置或据此得出的数字时，先执行[科研代码交叉审查](../research-code-review/SKILL.md)，按[项目用途](../../references/project-routes.md)选工具。未通过前，受影响的结论保留为待核查。

从原始结果出发，不从想要的结论出发。

## 工作流

1. 核对数据版本、单位、样本数、缺失值、排除规则和随机种子。
2. 复算摘要数字，确认正文、表格、图与结果清单一致。
3. 报告效应量、不确定性、重复次数和实际变异，不只报告单个最优值。
4. 检查基线是否同等调参、测试集是否参与选择、比较是否匹配。
5. 做错误分析、鲁棒性、消融和失败案例；“平均提升”不能掩盖局部退化。
6. 对每个结论写主张阶梯：观察到什么、能推断到哪里、不能推断什么。
7. 分离探索性结果与协议内确认性结果，避免事后挑选指标。

## 来源路由

- Nature `nature-statistics`：实验单位、重复、检验和图注统计。
- Nature `nature-paper-xray`：误差条、坐标轴、交叉曲线和证据边界。
- ARIS `analyze-results`、`result-to-claim`、`experiment-audit`。
- AI Research `11-evaluation/`、`13-mlops/`、`17-observability/`。
- CSV/XLSX 与结果表优先使用 `spreadsheets@openai-primary-runtime`，保留原始数据与派生表分离。

## 输出

- `analysis.md`
- `claim_matrix.md`
- `results_manifest.json`
- 必要的复现脚本和图表源数据

每个主张使用 `VERIFIED/PARTIAL/UNVERIFIED/CONTRADICTED`，并给出最强替代解释。
