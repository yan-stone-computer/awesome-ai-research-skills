<p align="center">
  <img src="assets/aletheia-mark-preview.png" width="76" alt="">
</p>

<h1 align="center">Awesome AI Research Skills</h1>

<p align="center"><strong>让论文里的每个数字，都能追溯到原始记录。</strong></p>

<p align="center">
  用 Codex 查文献、审代码、画图、写论文。<br>
  给它一份结果表，复算指标、找反例、写结论。
</p>

<p align="center">
  <a href="#科研工作流"><img src="assets/readme/skills.svg" alt="16 skills"></a>
  <a href="#工具与复验"><img src="assets/readme/mcp.svg" alt="4 MCP tools"></a>
  <a href="LICENSE"><img src="assets/readme/license.svg" alt="MITNC-1.0"></a>
</p>

<p align="center"><strong>简体中文</strong>　·　<a href="README.en.md">English</a></p>

<p align="center">
  <a href="#快速开始"><img src="assets/readme/start.svg" alt="快速开始"></a>
  <a href="#论文选图"><img src="assets/readme/papers.svg" alt="论文选图"></a>
  <a href="GALLERY.md"><img src="assets/readme/gallery.svg" alt="精选图集"></a>
</p>

## 论文选图

### 只查 100 笔，谁能发现更多欺诈？

![左图比较精确率和召回率，右图显示按风险排序后的累计命中数。](assets/papers/fraud-01.png)

在这次 12 小时测试中，按风险从高到低取前 100 笔，随机森林命中 **79 笔**，逻辑回归命中 **67 笔**。这 12 笔的差距回答了批量复核的问题。若要逐笔实时报警，还得看阈值会触发多少次复核。

<sub>信用卡欺诈检测　·　第 10 页，图 1　·　<a href="assets/papers/fraud-01.png">查看原图</a></sub>

### 森林覆盖类型和海拔有什么关系？

![七种森林覆盖类型的样本量与海拔箱线图逐行对齐。](assets/papers/forest-05.png)

**581,012 条记录**中，Lodgepole 占 48.76%，Cottonwood 只占 0.47%。沿同一行看右图，两类样本的海拔中位数也相差很大。评估模型时，值得单独看一眼少数类的召回率。

<sub>森林覆盖类型分类　·　第 10 页，图 5　·　<a href="assets/papers/forest-05.png">查看原图</a></sub>

两张图均截自课程设计原稿。[继续看分块重抽样、GPU 加速与系统架构 →](GALLERY.md)

## 快速开始

```bash
codex plugin marketplace add yan-stone-computer/awesome-ai-research-skills
codex plugin add awesome-ai-research-skills@awesome-ai-research-skills
```

重新打开 Codex 会话，上传自己的 CSV，或在仓库根目录试用[五行模拟数据](examples/paired.csv)。

```text
用 $research-command 分析 examples/paired.csv。每台设备等权，目标为 15 ms。
画出配对差值，做一张黑白三线表，再用两句话写结果。
哪台设备与平均趋势相反？数据能否支持“所有设备都提速”？
```

**核对答案**　平均延迟从 20.2 ms 降到 18.4 ms，设备 C 却从 17 ms 升到 18 ms。平均值仍比目标高 3.4 ms。[查看配对图](assets/results.svg) · [查看三线表](assets/table.svg)

<details>
<summary><strong>升级插件，或单独安装 Skill</strong></summary>

曾用名为 Aletheia Research。已有市场时运行以下命令，避免新旧插件同时启用。

```bash
codex plugin marketplace upgrade awesome-ai-research-skills
codex plugin add awesome-ai-research-skills@awesome-ai-research-skills
```

单独安装 [Skill](SKILL.md) 时按系统选择一条命令，新会话中使用 `$awesome-ai-research-skills`。

**Windows · PowerShell 7**

```powershell
git clone https://github.com/yan-stone-computer/awesome-ai-research-skills.git "$env:USERPROFILE\.codex\skills\awesome-ai-research-skills"
```

**macOS / Linux**

```bash
git clone https://github.com/yan-stone-computer/awesome-ai-research-skills.git "$HOME/.codex/skills/awesome-ai-research-skills"
```

</details>

## 科研工作流

从 [`$research-command`](skills/research-command/SKILL.md) 进入[完整流程](references/workflow.md)，也可以只选下面的一步。

**选题与查文献**　找出最接近的三项工作，用原文说明还有哪个问题值得做。

[选题](skills/research-scoping/SKILL.md) · [文献地图](skills/literature-map/SKILL.md) · [论文精读](skills/paper-deep-read/SKILL.md)

**设计实验与审代码**　检查跨集重复、预处理和阈值选择。用原始预测独立复算主指标。

[实验设计](skills/experiment-protocol/SKILL.md) · [运行与复现](skills/experiment-operations/SKILL.md) · [代码交叉审查](skills/research-code-review/SKILL.md) · [统计复核](skills/results-statistics/SKILL.md)

**绘图与写作**　核对中英文摘要、图注与结果文件，标出润色时丢失的限定条件。

[科研绘图](skills/academic-figures/SKILL.md) · [论文写作](skills/manuscript-craft/SKILL.md) · [保义润色](skills/academic-humanizer/SKILL.md) · [引文核验](skills/citation-integrity/SKILL.md)

**评审与交付**　先验证会改变主结论的意见，再给出逐条回复和复验记录。

[交叉评审](skills/adversarial-review/SKILL.md) · [返修回复](skills/revision-response/SKILL.md) · [排版交付](skills/research-dissemination/SKILL.md) · [研究记录](skills/research-ops/SKILL.md)

> 文档默认使用[黑白三线表](references/document-tables.md)，有指定模板时按模板排版。润色保留原意、数字和结论边界。只有评审发现具体错误且原始证据支持更正时，才另存修订版，复查受影响的图表。

## 工具与复验

**项目索引**　[5,047 个候选项目](catalog/README.md)来自 2027 年 1 月 1 日的 GitHub 快照，收录时均超过 500 星。覆盖范围有限，[其中 12 个有实测记录](catalog/tested.json)。[上游方法对照](references/method-updates.md)

**科研绘图**　从 AgentFigureGallery 的 284 条索引找参考。优先沿用已有 Python 或 R 绘图工程，架构图可选 FigureSpec、Draw.io 或 Visio。Vision 辅助读图和检查导出效果。原生 VSDX 需要 Visio 环境。[绘图与润色指南](references/studio.md)

<details>
<summary><strong>4 个本地 MCP 工具</strong></summary>

插件自带[只读服务](references/studio.md#mcp)，需要 PATH 中的 Python 3.10+。本地检索与比对无需 API 密钥，远端预览需要联网。

- `find_projects`　查找候选项目和实测记录。
- `figure_skill`　匹配已有绘图技能。
- `figure_references`　按图型检索参考图。
- `check_revision`　核对数字、单位、引文和限定语。

</details>

<details>
<summary><strong>复跑示例与代码审查</strong></summary>

在可信仓库根目录用独立 Python 环境运行，每次更换报告文件名。

```bash
python -m pip install -r requirements-check.txt
python scripts/paired.py examples/paired.csv
python scripts/edit_guard.py examples/before.txt examples/after.txt
python scripts/budget_audit.py examples/review-budget.csv --k 2 --threshold 0.8
python scripts/split_audit.py examples/time-split.csv
python scripts/review.py scripts --tests tests --output ../checks-001.json
```

示例应得到 5 对记录、平均差值 −1.8 ms，润色状态 `semantic_review_required`，第一天阈值策略 `over_budget = 1`。划分示例中跨集共享记录键为零，缺少实体标识，仍需检查实体重叠。

`review.py` 调用 Ruff、mypy 和 pytest。助手另按 [Open Code Review Delegate](https://github.com/alibaba/open-code-review) 审查差异，并独立复算关键结果。未完成的检查保留待核验状态。

[核验手册](references/verification.md) · [工具选择](references/project-routes.md) · [交付检查](references/paper-delivery.md) · [CI](https://github.com/yan-stone-computer/awesome-ai-research-skills/actions/workflows/check.yml)

</details>

## 许可

本项目有权许可的原创部分采用 [MIT + NO CLAUDE 1.0](LICENSE)（MITNC）。[第三方材料](THIRD_PARTY_NOTICES.md)保留各自许可，部分含非商业限制。论文截图仅用于展示，权利归原权利人。
