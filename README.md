<p align="center">
  <img src="assets/aletheia-mark.svg" width="120" alt="Awesome AI Research Skills">
</p>

<h1 align="center">Awesome AI Research Skills</h1>

<p align="center">
  <strong>从选题到论文，让每个计算结果都经得起代码审查和独立复算。</strong>
</p>

<p align="center">
  <a href="#安装"><img src="https://img.shields.io/badge/Codex-Skill-17324D" alt="Codex Skill"></a>
  <a href="SKILL.md"><img src="https://img.shields.io/badge/Capabilities-15-B84A3A" alt="15 capabilities"></a>
  <a href="THIRD_PARTY_NOTICES.md"><img src="https://img.shields.io/badge/License-Mixed-C58A2B" alt="Mixed license"></a>
  <a href="https://github.com/yan-stone-computer/awesome-ai-research-skills"><img src="https://img.shields.io/badge/GitHub-Repository-24292F" alt="GitHub"></a>
</p>

<p align="center">
  面向 STEM 论文与实验的完整科研工作流：<br>
  <code>FRAME → BUILD → COMMUNICATE → CHALLENGE</code>
</p>

---

## 3.1 版科研核验

- [本地核验指南](references/verification.md)提供四项检查。题录冲突留待裁决，双解析器核对 PDF 原句，pandas 和 DuckDB 检查跨组泄漏，文件变更后按主张定位复核范围。
- [上游方法对照](references/method-updates.md)记录 9 个原始项目的版本与适用方法。5 个有更新，4 个版本未变。另加入固定预算实验、分支筛选和逐条裁定返修意见的做法。
- 运行 `python scripts/find.py --tested` 查看实测工具。用 `python scripts/find.py --stage literature` 查看文献方向的候选。

- 生成文档默认使用[三线表](references/document-tables.md)。用户指定其他样式或模板时，以用户要求为准。
- [科研项目索引](catalog/README.md)收录 5,047 个超过 500 星的 GitHub 候选。支持离线筛选、按阶段选择和增量恢复检索。
- [科研代码交叉审查](skills/research-code-review/SKILL.md)贯穿实验、分析、绘图和论文核对。AI 检查实现，独立工具执行静态检查和行为测试，再从原始输入复算关键数字。
- [工具选择指南](references/project-routes.md)涵盖 Python、R、JS/TS、Shell 和 C++。缺少测试、运行失败、数据泄漏或重复样本都要明确记录。
- 旧项目名为 Aletheia Research。升级后使用新的插件名和主技能名，原有阶段命令保持有效。请避免同时启用新旧两套插件。

## 安装

### Codex 插件

```bash
codex plugin marketplace add yan-stone-computer/awesome-ai-research-skills
codex plugin add awesome-ai-research-skills@awesome-ai-research-skills
```

新会话中用 `$research-command` 启动研究，或直接调用 `$research-code-review`。插件与以下独立 Skill 任选一种安装。

### 独立 Skill

#### Windows

```powershell
git clone https://github.com/yan-stone-computer/awesome-ai-research-skills.git "$env:USERPROFILE\.codex\skills\awesome-ai-research-skills"
```

#### macOS / Linux

```bash
git clone https://github.com/yan-stone-computer/awesome-ai-research-skills.git "$HOME/.codex/skills/awesome-ai-research-skills"
```

然后在新开的 Codex 对话中直接说：

```text
Use $awesome-ai-research-skills to turn my research question into a falsifiable study plan.
```

[查看 3.1 验收记录](reviews/round-06-integration.md)

## 在本地复验

使用独立的 Python 3.10+ 环境。以下命令在本仓库根目录执行，每次复验使用新报告路径。仅在可信项目中运行测试。报告会记录命令、文件哈希及工具输出，分享前先检查敏感信息。

```bash
python -m pip install -r requirements-check.txt
python scripts/review.py scripts --tests tests --output ../checks-001.json
```

脚本只运行 Ruff、mypy 和 pytest。AI 评审另需 [OCR CLI](https://github.com/alibaba/open-code-review) 和宿主助手。默认采用 Delegate。自动检查全部通过后，AI 和科学复核状态仍为 pending。GitHub Actions 同步运行本地检查。

例如两个种子的结果表中，第二个种子有两条记录。直接按行求均值会让它获得双倍权重。`python scripts/paired.py results.csv` 会拒绝重复 ID，提示研究者先核实配对单位和缺失运行。

## 科研工作流

| 阶段 | 通过条件 |
|---|---|
| FRAME · 定义问题 | 形成可证伪问题，找出最近邻工作和最强反例 |
| BUILD · 建立证据 | 基线公平，保留原始结果，代码经过审查，关键指标能独立复算 |
| COMMUNICATE · 撰写 | 每个核心主张能回到数据、图表或原文 |
| CHALLENGE · 交叉评审 | 分开审查贡献与方法，复验修复并说明残余风险 |

## 🧪 可以直接这样用

<table>
<tr>
<td width="50%">

**选题与文献**

```text
用 $awesome-ai-research-skills 判断这个方向值不值得做，
列出最近邻工作、最强反例和最小可行实验。
```

**实验复现**

```text
用 $awesome-ai-research-skills 设计对照实验，
先给失败标准和日志清单，再写代码。
```

</td>
<td width="50%">

**论文与图表**

```text
用 $awesome-ai-research-skills 把我的结果整理成论文叙事，
每个 Claim 绑定证据、图表和引用。
```

**模拟审稿**

```text
用 $awesome-ai-research-skills 从审稿人视角攻击我的方法、
基线、统计和结论，按拒稿风险排序。
```

</td>
</tr>
</table>

## 🧰 15 个内置能力

| 阶段 | 能力 | 解决什么 |
|---|---|---|
| 总控 | `research-command` | 跨阶段路由与证据门禁 |
| 选题 | `research-scoping` | 创新性、可行性、反例与停止条件 |
| 文献 | `literature-map` | 多来源检索、去重、证据地图 |
| 精读 | `paper-deep-read` | 公式、方法、实验结果与边界 |
| 设计 | `experiment-protocol` | 假设转可证伪实验 |
| 执行 | `experiment-operations` | GPU、训练、评估、复现与监控 |
| 代码 | [research-code-review](skills/research-code-review/SKILL.md) | AI 审查、多工具检查、独立重算和复验 |
| 分析 | `results-statistics` | 误差、消融、替代解释与统计报告 |
| 图表 | `academic-figures` | 数据图、机制图、多面板与视觉审计 |
| 写作 | `manuscript-craft` | 叙事、章节、压缩与改写 |
| 引用 | `citation-integrity` | DOI、元数据、claim-to-source |
| 评审 | `adversarial-review` | 红队、交叉审稿、拒稿风险排序 |
| 返修 | `revision-response` | 拆解意见、补实验、逐点回复 |
| 交付 | `research-dissemination` | LaTeX、PDF、DOCX、PPT、海报 |
| 治理 | `research-ops` | 状态、日志、证据账本、交接与恢复 |

主入口见 [SKILL.md](SKILL.md)。各阶段方法保存在 [skills/](skills/)，
工具与工作流细节保存在 [references/](references/)。

## 🔍 它特别坚持什么

- **Claim → Evidence → Artifact**：不能落到数据、图表、代码或引文的主张，不算完成。
- **执行状态诚实**：没运行就是没运行，没配置就是降级，不编造结果。
- **独立视角**：相似技能不是简单去重，而是保留用于交叉挑战的不同方法论。
- **最小下一步**：两轮修改没有实质改善时停止堆内容，报告剩余风险。
- **可恢复项目**：长期任务维护 brief、state、log、evidence ledger 和 claim matrix。

## 🔌 已融合的科研工具

`LaTeX` · `PDF` · `DOCX` · `XLSX` · `PPTX` · `Zotero` · `Consensus` · `Exa` · `GitHub` · `NVIDIA` · `Python` · `uv` · `MLflow` · `DVC` · `Snakemake`

外部服务或 GPU 不可用时，Skill 必须明确报告降级，不得虚构外部验证。

## 📦 项目结构

```text
awesome-ai-research-skills/
├── catalog/               # 可查询的 GitHub 项目快照
├── scripts/               # 查询、刷新、审核和配对重算
├── SKILL.md               # 唯一入口与渐进式路由
├── agents/openai.yaml     # Codex UI 元数据
├── skills/                # 15 个阶段能力
├── references/            # 工作流、证据契约、工具和来源目录
├── sources/licenses/      # 第三方许可证原文
├── sources/               # 上游方法快照，便于审计
├── assets/                # 图标与编排图
└── THIRD_PARTY_NOTICES.md # 来源、commit 与许可说明
```

## ⚖️ 许可证边界

这是一个**混合许可证**项目，包含 MIT、Apache-2.0、CC BY-NC 4.0 和 CC BY-NC-SA 4.0 内容。

发布、二次分发或商业使用前，请阅读：

- [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)
- [sources/licenses/](sources/licenses/)

尤其注意：**包含 CC BY-NC 内容的版本不得用于商业再分发。**

## 🌱 适合谁

- 正在做论文、实验或复现的研究生与研究者；
- 需要把文献、代码、结果和写作连成证据链的实验室；
- 想让 Agent 参与科研，但拒绝“看起来很努力”的幻觉输出的人；
- 需要把科研工作流沉淀成可审计、可维护资产的工程团队。

---

<p align="center">
  <strong>把科研从“生成文本”变成“积累可验证证据”。</strong><br>
  <code>$awesome-ai-research-skills</code>
</p>
