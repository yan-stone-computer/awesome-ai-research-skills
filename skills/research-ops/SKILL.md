---
name: research-ops
description: 科研进程与资产治理。用于长期项目状态、实验日志、证据账本、里程碑、交接、恢复、文件哈希和产物清单；单纯分析结果或写作使用对应阶段技能。
---

# 科研进程与资产治理

按[反馈记录](../../references/paper-delivery.md#regression)保存本项目的已确认要求、覆盖数和剩余疑点。归档冻结数据版本、命令、阈值、图表到结果的映射、最终清单和运行状态。跨项目仅迁移方法。

润色与去 AI 味遵守[保义润色](../academic-humanizer/SKILL.md)，保留原意、数据和结论强度。只有评审先指出问题且原始证据核实后，才可按[更正流程](../../references/studio.md#correction)另存新版本。图表走[现有绘图技能与视觉复核](../academic-figures/SKILL.md)。

生成文档时，表格默认使用[三线表](../../references/document-tables.md)，只保留顶线、表头下横线和底线。用户指定其他格式或模板时按其要求执行。

续跑时先用[证据检查](../../references/verification.md#trace)检查现有锚点。只重开受影响的主张和关联图表，记录为什么需要更新。不要直接用新哈希覆盖旧版本。

涉及科研代码、Notebook、实验配置或据此得出的数字时，先执行[科研代码交叉审查](../research-code-review/SKILL.md)，按[项目用途](../../references/project-routes.md)选工具。未通过前，受影响的结论保留为待核查。

让下一个会话能从真实状态继续，而不是从聊天记忆猜。

## 默认资产

```text
research_brief.md
research_state.yaml
research_log.md
evidence_ledger.jsonl
claim_matrix.md
literature/
experiments/<hypothesis>/
runs/
results_manifest.json
artifact_manifest.json
manuscript/
review_panel.md
```

## 工作流

1. 每个阶段记录输入、决策、命令、产物路径、哈希和未解决风险。
2. 恢复时先读状态文件，再核对磁盘产物和哈希；状态文件不能替代真实结果。
3. 里程碑只记录实际完成的工作和下游使用，不用状态字段制造进度。
4. 失败实验、阴性结果、变更理由和作者决定必须保留。
5. 交接时给“当前结论、已证伪项、下一步、阻塞项、禁止重复的工作”。
6. 清理缓存和临时文件前确认不属于原始证据；不得破坏不可恢复数据。
7. 论文声称实验可复现时，必须通过复现门禁 R1，而不是只检查本机曾成功运行。

## 来源路由

- ARIS `sources/aris/skills-codex/research-wiki`、`system-profile`、安装清单。
- ARS run ledger 与 academic-pipeline 状态跟踪。
- AI Research `research-manager`、`ara-compiler`、`rigor-reviewer`。
- PaperSpine 的同任务状态、材料根和修订历史。
- GitHub connector：实验代码、Issue、PR、CI 和版本化产物。
- [reproducibility-stack.md](../../references/reproducibility-stack.md)：环境锁、数据/模型版本、
  实验追踪和产物重建。

## 交接模板

```text
目标：
当前阶段：
已验证事实：
未验证/争议：
关键产物及哈希：
最后成功命令：
失败与教训：
下一步最小行动：
需要用户决定或授权的项：
```

不把内部运行日志、路由说明或工具状态写进论文正文；只把必要的可复现信息留在项目资产中。
