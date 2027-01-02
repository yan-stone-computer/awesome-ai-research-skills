![Awesome AI Research Skills · 从实验记录到论文结论](assets/cover.svg)

# Awesome AI Research Skills

**一项实验的平均延迟下降了，能否写成“所有设备都更快”？**

这套 Codex 插件和独立 Skill 把论文中的一句话追溯到原始记录、分析代码和图表。它可以从一个研究问题开始，也可以只检查一张图、一段论文或一次实验。下文用 5 台设备的模拟记录，展示如何发现均值掩盖的反例，以及怎样在润色时保留这个限制。

[安装](#安装) · [研究流程](#研究流程) · [示例结果](#示例结果) · [本地复验](#本地复验) · [项目索引](catalog/README.md) · [技能入口](SKILL.md)

## 安装

**Codex 插件**包含 16 个阶段技能和一个本地 MCP 服务。运行以下命令，然后重新打开会话。MCP 需要可从 PATH 启动的 Python 3.10 或更新版本。

```bash
codex plugin marketplace add yan-stone-computer/awesome-ai-research-skills
codex plugin add awesome-ai-research-skills@awesome-ai-research-skills
```

已有本仓库的用户可先执行 `codex plugin marketplace upgrade awesome-ai-research-skills`，再执行上面的第二条命令。旧版名为 Aletheia Research，避免同时启用新旧插件。

**独立 Skill** 适合希望从单一入口调用的用户。以下命令按系统任选一条，与插件任选一种安装方式。

```powershell
git clone https://github.com/yan-stone-computer/awesome-ai-research-skills.git "$env:USERPROFILE\.codex\skills\awesome-ai-research-skills"
```

```bash
git clone https://github.com/yan-stone-computer/awesome-ai-research-skills.git "$HOME/.codex/skills/awesome-ai-research-skills"
```

插件用 `$research-command`，独立安装用 `$awesome-ai-research-skills`。在仓库根目录可以直接试下面的任务。

> 用 $research-command 检查 examples/paired.csv。先按设备配对，复算平均延迟，再找出变慢的设备。以 15 ms 为目标，画出每台设备的变化。最后写两句话说明结果和限制。

## 研究流程

![四阶段工作流及各阶段需要保存的证据](assets/workflow.svg)

**图 1　研究流程与证据账本。** 实线表示研究推进方向，虚线连接各阶段需要复核的记录。若评审发现某个设备的 ID 重复，可以沿记录找回受影响的统计量、图表和正文。[FigureSpec 源文件](examples/workflow.json) · [ARIS 渲染器](sources/figure-spec/figure_renderer.py)

1. **提出问题。** [总控](skills/research-command/SKILL.md)从现有材料出发。[选题](skills/research-scoping/SKILL.md)给出可证伪假设，[文献地图](skills/literature-map/SKILL.md)和[精读](skills/paper-deep-read/SKILL.md)找出最接近的研究与反例。
2. **建立证据。** [实验设计](skills/experiment-protocol/SKILL.md)确定基线、配对单位和停止条件。[实验执行](skills/experiment-operations/SKILL.md)保留原始记录，[代码审查](skills/research-code-review/SKILL.md)与[统计复核](skills/results-statistics/SKILL.md)检查泄漏、分母和计算路径。
3. **写成论文。** [绘图](skills/academic-figures/SKILL.md)和[写作](skills/manuscript-craft/SKILL.md)共享同一份结果。[引文核验](skills/citation-integrity/SKILL.md)检查原文支持范围，[保义润色](skills/academic-humanizer/SKILL.md)核对改写前后的对象、数字和语气。
4. **评审与交付。** [交叉评审](skills/adversarial-review/SKILL.md)寻找足以推翻结论的证据。[返修](skills/revision-response/SKILL.md)逐项复验，[交付](skills/research-dissemination/SKILL.md)检查最终文件，[研究记录](skills/research-ops/SKILL.md)保存版本与未解决的问题。

## 示例结果

### 平均延迟降低，设备 C 却变慢了

[模拟数据](examples/paired.csv)中，每行对应同一台设备上基线模型与候选模型的延迟，单位为毫秒。每台设备等权。先在设备内计算候选值减去基线值，再对 5 个差值取平均。

![左图展示每台设备的基线和候选延迟，右图展示四个负差值和一个正差值](assets/results.svg)

**图 2　配对延迟及设备间差异。** 设备 A 至 E 的差值依次为 −2、−3、+1、−2、−3 ms，平均为 −1.8 ms。设备 C 从 17 ms 增至 18 ms。因此，“平均延迟降低”有数据支持，“每台设备都更快”没有。

![三线表示例，基线均值 20.2 ms，候选均值 18.4 ms](assets/table.svg)

**表 1　相同数据下的目标达成情况。** 候选模型仍比预设的 15 ms 目标高 3.4 ms。这组模拟数据只用于说明核验过程。生成文档默认采用[三线表](references/document-tables.md)，用户指定其他格式或模板时按其要求处理。

### 润色如何保留结论的边界

![修改前后保留了设备数、延迟、目标和未达标的结论](assets/editing.svg)

**图 3　同一段结果的改写。** 对照[原稿](examples/before.txt)和[修改稿](examples/after.txt)，可以看到开场套话被删去，“未达到”仍在。数字检查通过后还要检查语义。例如把设备 C 和 D 的名称对调，即便数字顺序完全相同，结论也会出错。

写作方法综合 Humanizer、Humanizer-zh、academic-humanizer 与 AIGCkiller 的局部编辑做法。[方法来源与版本](references/studio.md)列出了采用范围。润色不得改数据，也不承诺检测分数。只有评审先指出具体问题，且原始证据支持更正，才可保留原件、另存更正版并复查所有相关结果。

## 绘图与本地工具

- 有 Python 或 R 绘图工程时优先沿用。Nature 和 academic-plotting 负责定量图，PaperSpine 与 Supervisor 辅助选择最能回答问题的图型。
- AgentFigureGallery 提供 284 条参考图索引。Vision 读取参考图、指导示意草图并检查导出结果。图例数据始终取自本研究。
- 架构图可用 ARIS FigureSpec 导出 SVG，已有文件按需走 Draw.io 或 Visio。原生 VSDX 需要可用的 Visio 环境。缺少视觉工具时，交付记录会注明尚未完成的检查。
- [本地 MCP](references/studio.md) 提供 `find_projects`、`figure_skill`、`figure_references` 和 `check_revision`。服务只读，搜索索引与比对文字均无需 API 密钥。访问上游预览图需要联网。

## 实证研究与课程论文

**固定两席，阈值却触发三次，应该汇报哪个结果？** [模拟记录](examples/review-budget.csv)第一天有两个样本在第二名并列。按预定 ID 顺序取两席命中一个。若同分顺序改变，可能命中两个。阈值 0.8 命中两个，代价是超额一次。固定名额时按周期报告排名结果，逐笔报警时另报真实工作量。

- [实证设计与复核](references/empirical.md)区分固定配置和等预算调参，检查集内重复、跨集重合、标签延迟和时间外推。复核关键指标时分别说明测试构成、训练随机性和时间变化。
- [论文交付](references/paper-delivery.md)覆盖模板继承、原生目录、分节页码、行内与编号公式、中英文摘要及全图核对。修复一处后，检查同类对象和已确认项。
- [三个本地命令](references/verification.md#split)分别核对划分、复核预算和 DOCX 结构。结构检查后仍需打开最终文件核对分页、图注及公式。

```bash
python scripts/split_audit.py examples/time-split.csv
python scripts/budget_audit.py examples/review-budget.csv --k 2 --threshold 0.8
```

## 本地复验

在仓库根目录、可信的独立 Python 环境中执行。每次使用新的报告文件名。分享报告前检查其中的路径和日志。

```bash
python -m pip install -r requirements-check.txt
python scripts/paired.py examples/paired.csv
python scripts/edit_guard.py examples/before.txt examples/after.txt
python scripts/review.py scripts --tests tests --output ../checks-001.json
```

预期得到 5 对记录、平均差值 −1.8 ms，润色检查状态为 `semantic_review_required`。重复的设备 ID 会使配对计算停止。若在修改稿中删掉“未”，检查应返回 `hold`。

科研代码须经过三项核对。默认由当前助手按 [Open Code Review Delegate](https://github.com/alibaba/open-code-review) 规则读实际差异，Ruff、mypy、pytest 分别检查静态问题、类型与行为，再从原始输入独立复算。`review.py` 仅执行中间的自动检查。缺失的审查要保留为待核验。[本地核验方法](references/verification.md) · [多语言工具选择](references/project-routes.md)

## 收录范围与许可

2027 年 1 月 1 日的[项目快照](catalog/README.md)包含 5,047 个检索时超过 500 星的公开 GitHub 候选项目。[12 个工具的实测记录](catalog/tested.json)与[原有 9 个项目的方法核对](references/method-updates.md)分开维护。关键词和公开合集会有遗漏，收录不代表通过代码审核。用 `python scripts/find.py --tested` 查询实测工具。

项目采用混合许可，部分上游材料含非商业使用限制。再分发前请核对[第三方声明](THIRD_PARTY_NOTICES.md)及[各项许可](sources/licenses/)。
