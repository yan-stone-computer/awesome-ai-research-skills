![Awesome AI Research Skills · 从实验记录到论文结论](assets/cover.svg)

<p align="center">
  <strong>Codex 科研助手 · 查文献、审代码、写论文</strong>
</p>

<p align="center">
  <a href="#快速开始">安装</a> · <a href="#科研图例">图例</a> · <a href="#论文示例">论文</a> · <a href="#科研工作流">工作流</a> · <a href="#工具与图库">工具</a> · <a href="#本地复验">复验</a>
</p>

## 平均快了 1.8 ms，谁反而慢了？

把 [5 行模拟数据](examples/paired.csv) 交给 `$research-command`，让它按设备配对、复算差值，再找一个能推翻结论的反例。

![图 1　五台设备中四台变快，设备 C 从 17 ms 增至 18 ms。空心圆为基线，方块为候选。](assets/results.svg)

**设备 C 慢了 1 ms。** 五台设备的平均延迟从 20.2 ms 降至 18.4 ms。若只写「全部设备提速」，这个反例就消失了。[看看这段结果怎么写进论文。](#论文示例)

这套工具把文献、实验、代码和写作串在一起。你可以用 **16 个阶段技能**做完整研究，也可以只让它检查一处数据划分、一张图，或摘要里的一句话。

## 快速开始

### 安装 Codex 插件

```bash
codex plugin marketplace add yan-stone-computer/awesome-ai-research-skills
codex plugin add awesome-ai-research-skills@awesome-ai-research-skills
```

重新打开会话，上传一份结果表，或在本仓库根目录试用上面的例子。

```text
用 $research-command 分析 examples/paired.csv。每台设备等权，目标是 15 ms。
给我一张配对图、一张三线表和两句可以写进论文的结果。
标出哪台设备与平均趋势相反，并说明数据还不能支持什么结论。
```

<details>
<summary><strong>升级已有插件，或单独安装 Skill</strong></summary>

已添加市场的用户运行以下命令。旧版名为 Aletheia Research，避免同时启用新旧插件。

```bash
codex plugin marketplace upgrade awesome-ai-research-skills
codex plugin add awesome-ai-research-skills@awesome-ai-research-skills
```

只想用一个入口时，可以单独安装 [Skill](SKILL.md)。按操作系统选择一条命令，重新打开会话后使用 `$awesome-ai-research-skills`。

**Windows · PowerShell 7**

```powershell
git clone https://github.com/yan-stone-computer/awesome-ai-research-skills.git "$env:USERPROFILE\.codex\skills\awesome-ai-research-skills"
```

**macOS / Linux**

```bash
git clone https://github.com/yan-stone-computer/awesome-ai-research-skills.git "$HOME/.codex/skills/awesome-ai-research-skills"
```

插件自带本地 MCP 服务，需要 PATH 中的 Python 3.10 或更高版本。独立安装可直接用命令行，也可按[配置说明](references/studio.md#mcp)接入服务。

</details>

## 科研图例

从项目索引里找规律，给实验画一张数据流图，或把多组曲线排成一张可对读的图。下面的例子附有数据、可编辑图源或上游绘图脚本。

### 项目分布　｜　条形图、热力图与分位数图

![六类科研阶段的项目数与交集热力图。分析类有 1,447 个，研究与文献共享 113 个。](assets/corpus.svg)

**多少项目同时涉及文献与写作？** 左图按用途计数，右图按仓库 ID 求交集。422 个文献类项目中，有 80 个也被标记为写作工具。这里选取六个科研阶段，省略了仅表示检索来源的标签。

![六类项目的星数分布，横轴使用对数刻度。审查类的第 90 百分位约为 9,429 星。](assets/interval.svg)

**只看中位数会漏掉什么？** 六组中位数都在 1,182 到 1,354 星之间。审查类的第 90 百分位约为 9,429 星，写作类约为 6,362 星。区间描述快照里各组的分布，星数不能说明工具是否适合当前实验。

[原始快照](catalog/github.json) · [六组统计量与交集 CSV](examples/catalog-profile.csv) · [检索口径](catalog/README.md)

组内星数从小到大排列，以零为起点，用位置 `(n − 1) × p` 线性插值。CSV 最后六列是交集计数，对角线保留各组总数。

### 实验设计　｜　滚动验证与数据流架构

![滚动验证举例。三折分别测试 T6、T8、T10。每一折都为验证与测试留出一个时间段的间隔。](assets/rolling.svg)

**先标出模型在什么时候能看到哪些数据。** 这里用十个等长时段演示扩展训练窗。每折在验证后留出一段间隔，实际长度要根据特征窗口和标签确认时间确定。

![实验架构示意。训练集用于拟合，验证集用于选择参数与阈值，测试集只用于评价冻结方案。](assets/protocol.svg)

**再画出每份数据的用途。** 顺着虚线看，候选模型进入验证环节，最终配置冻结后才进入测试。复查一张实验图时，可以先找有没有从测试结果返回模型选择的路径。

[可编辑架构图 JSON](examples/protocol.json) · [矢量图 SVG](assets/protocol.svg) · [实验协议](skills/experiment-protocol/SKILL.md)

### 系统论文　｜　客户端与服务端架构

![Andes 系统架构示意，客户端与服务端分层，标出请求调度、执行、缓冲与交付路径。](sources/ai-research/AI-Research-SKILLs/demos/scientific-plotting-demo/figures/fig_andes_architecture.png)

这张图沿请求路径组织组件。读者可以从左上角的用户出发，沿箭头找到服务端调度器，再回到客户端的缓冲和交付环节。

本节的系统图和曲线来自仓库收录的 [Orchestra Research 绘图演示](sources/ai-research/AI-Research-SKILLs/demos/scientific-plotting-demo/README.md)。架构图为生成式示意图，曲线使用合成数据，仅用于展示画法。

![四种流式响应场景，共享时间和输出量两个坐标，分别示意顺畅输出、首字延迟、速率不足和中途停顿。](sources/ai-research/AI-Research-SKILLs/demos/scientific-plotting-demo/figures/fig_qoe_definition.png)

**多面板对照。** 用同一条理想曲线作参照，首字延迟、持续偏慢和中途停顿就有了不同的形状。

[架构图生成示例](sources/ai-research/AI-Research-SKILLs/demos/scientific-plotting-demo/figures/gen_fig_andes_architecture_gemini.py) · [曲线矢量版](sources/ai-research/AI-Research-SKILLs/demos/scientific-plotting-demo/figures/fig_qoe_definition.pdf)

<details>
<summary><strong>再看一张 4 × 3 多面板实验图，比较四种模型和三种数据集</strong></summary>

![十二个面板共用图例。按行对照模型，按列对照数据集，通过线型和标记区分四种方法。](sources/ai-research/AI-Research-SKILLs/demos/scientific-plotting-demo/figures/fig_burst_intensity.png)

从上到下换模型，从左到右换数据集。各面板共用图例和纵轴范围，可横向比较曲线变化。图中为上游演示的合成数据。

[Matplotlib 脚本](sources/ai-research/AI-Research-SKILLs/demos/scientific-plotting-demo/figures/gen_fig_experiment_results.py) · [矢量 PDF](sources/ai-research/AI-Research-SKILLs/demos/scientific-plotting-demo/figures/fig_burst_intensity.pdf)

</details>

## 论文示例

### 01　提速了，达标了吗？

![表 1　黑白三线表。基线和候选的平均延迟分别为 20.2 和 18.4 ms，分别超出目标 5.2 和 3.4 ms。](assets/table.svg)

> 在 5 台设备上，候选模型的平均延迟比基线低 1.8 ms，仍高于目标 3.4 ms。设备 C 的延迟由 17 ms 增至 18 ms。

表中每个值都能从[原始记录](examples/paired.csv)复算。生成文档默认使用[三线表](references/document-tables.md)，有学校或期刊模板时按模板处理。

### 02　润色后，「未达到」还在吗？

![图 2　删去“值得注意的是”，保留 5 台设备、18.4 ms、15 ms 和未达标的结论。](assets/editing.svg)

[原稿](examples/before.txt)和[修改稿](examples/after.txt)可以直接比对。试着在修改稿副本里删掉一个「未」字，检查结果就会变成 `hold`。数字全部相同，也要核对比较对象、因果关系和结论强度。

`$academic-humanizer` 综合 [Humanizer 等项目的编辑方法](references/studio.md)，保留作者原意和数据。只有评审指出具体错误、原始证据支持更正时，才另存更正版并复核相关图表。工具不承诺检测分数。

### 03　每天只能复核两件，阈值却选出三件

![图 3　第一天 a、b、c、d 的分数分别为 0.9、0.8、0.8、0。前两名命中一件，阈值策略命中两件但超额一件。](assets/budget.svg)

在[另一组模拟记录](examples/review-budget.csv)中，b 和 c 并列第二。按预定的 ID 顺序，前两名选中 a 和 b，命中 **1 件**。按分数 ≥ 0.8 筛选，则会多选中 c，命中 **2 件**，也多占用 **1 个名额**。

决定用哪个结果之前，先问清楚任务能否等到全天数据到齐。批量排序可以限制名额，实时报警还需要核对到达次序和配额耗尽后的处理。[查看决策规则与统计方法](references/empirical.md#decision)

## 科研工作流

![研究工作流。提出问题、实验复现、撰写论文、交叉评审，分别留下假设、代码与日志、主张与证据、返修记录。](assets/workflow.svg)

[编辑架构图源文件](examples/workflow.json) · [ARIS FigureSpec 渲染器](sources/figure-spec/figure_renderer.py) · [完整工作流](references/workflow.md)

用 [`$research-command`](skills/research-command/SKILL.md) 从当前材料开始。下面的请求也可以直接复制到 Codex。

### 有一个想法，还没决定做不做

> 找到最接近的三项工作，给出原文出处。它们已经解决了什么？剩下的差异能用哪个最小实验验证？

[选题](skills/research-scoping/SKILL.md) · [文献地图](skills/literature-map/SKILL.md) · [论文精读](skills/paper-deep-read/SKILL.md)

### 模型跑完了，担心分数虚高

> 查训练集、验证集和测试集有没有共享样本或实体，检查预处理在哪一段拟合。挑一个关键指标，从原始预测独立复算。

[实验设计](skills/experiment-protocol/SKILL.md) · [运行与复现](skills/experiment-operations/SKILL.md) · [代码交叉审查](skills/research-code-review/SKILL.md) · [统计复核](skills/results-statistics/SKILL.md)

### 论文写完了，准备交给导师

> 对照中英文摘要、图表和结果文件。找出被省略的限制、图例与图注不一致的地方，以及引用无法支持的句子。

[科研绘图](skills/academic-figures/SKILL.md) · [论文写作](skills/manuscript-craft/SKILL.md) · [保义润色](skills/academic-humanizer/SKILL.md) · [引文核验](skills/citation-integrity/SKILL.md)

### 收到审稿意见，要决定先改哪一处

> 把意见分成已证实、待核查和可选改进。先处理会改变主结论的问题，再检查所有同类图表，给出复验记录和逐条回复。

[交叉评审](skills/adversarial-review/SKILL.md) · [返修回复](skills/revision-response/SKILL.md) · [排版交付](skills/research-dissemination/SKILL.md) · [研究记录](skills/research-ops/SKILL.md)

## 工具与图库

**5,047 个候选项目** 来自 2027 年 1 月 1 日的 [GitHub 检索快照](catalog/README.md)，收录时均超过 500 星。想直接找用过的工具，可查看 [12 个项目的实测记录](catalog/tested.json)。[9 个上游项目的方法对照](references/method-updates.md)另行维护。检索可能有遗漏，收录不代表已审核源码。

**284 条参考图索引** 来自 AgentFigureGallery。数据图优先沿用现有 Python 或 R 工程。架构图支持 FigureSpec、Draw.io 和 Visio 路线。Vision 可辅助读图和检查导出结果，原生 VSDX 需有可用的 Visio 环境。[绘图指南](skills/academic-figures/SKILL.md)

<details>
<summary><strong>展开查看 4 个本地 MCP 工具</strong></summary>

- `find_projects`　离线搜索候选项目，区分实测工具与检索线索。
- `figure_skill`　根据任务查找已有绘图技能和本地指引。
- `figure_references`　按图型查找参考图，返回可核对的预览链接。
- `check_revision`　检查数字、常见单位、引文和限定语的变化。

[本地服务](references/studio.md#mcp)只读，检索和比对无需 API 密钥。查看远端预览图需要联网。

</details>

## 本地复验

在仓库根目录使用独立的 Python 环境运行。以下命令依次检查配对结果、文字改动和复核名额。

```bash
python -m pip install -r requirements-check.txt
python scripts/paired.py examples/paired.csv
python scripts/edit_guard.py examples/before.txt examples/after.txt
python scripts/budget_audit.py examples/review-budget.csv --k 2 --threshold 0.8
```

预期依次看到 **5 对记录、平均差值 −1.8 ms**，润色状态 `semantic_review_required`，以及第一天阈值策略 `over_budget = 1`。

<details>
<summary><strong>检查数据划分、DOCX 结构和科研代码</strong></summary>

```bash
python scripts/split_audit.py examples/time-split.csv
python scripts/docx_check.py draft.docx --require-toc
python scripts/review.py scripts --tests tests --output ../checks-001.json
```

- [划分示例](examples/time-split.csv)在训练集内多出一行，跨集共享记录键为零。缺少实体标识，仍无法排除同一实体跨集。
- 将 `draft.docx` 换成可信的文档副本。目录域、书签和页码引用检查后，仍需在目标软件中[核对最终分页、公式和图注](references/paper-delivery.md)。
- 只在可信项目运行测试，每次使用新报告路径，分享前检查日志。`review.py` 调用 Ruff、mypy 和 pytest。当前助手另按 [Open Code Review Delegate](https://github.com/alibaba/open-code-review) 规则读取差异，再从原始输入独立复算。未完成的审查会标为待核验。

[核验手册](references/verification.md) · [多语言工具选择](references/project-routes.md) · [持续集成记录](https://github.com/yan-stone-computer/awesome-ai-research-skills/actions/workflows/check.yml)

</details>

---

本项目采用混合许可，部分上游材料含非商业使用限制。再分发前请核对[第三方声明](THIRD_PARTY_NOTICES.md)及[各项许可](sources/licenses/)。
