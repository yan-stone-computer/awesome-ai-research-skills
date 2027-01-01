# 2027-01-01 上游方法核对

对照[原始快照](../THIRD_PARTY_NOTICES.md)与[核查记录](../catalog/upstreams.json)。本次将核对后的方法写进阶段指引和[验证流程](verification.md)，保留原有源码快照和许可。提交数只表示版本差距。未逐条审计上游的所有代码改动。

## academic-research-skills-codex

[比原快照多 13 次提交](https://github.com/Imbad0202/academic-research-skills-codex/compare/82725acb393c4410ac6f47634a7f51b40a162fa4...d6cf0d8b29a7de56dad4bee84e75cfdff0028f3a)，核对版本 [d6cf0d8b2](https://github.com/Imbad0202/academic-research-skills-codex/tree/d6cf0d8b29a7de56dad4bee84e75cfdff0028f3a)。[WORKFLOW.md](https://github.com/Imbad0202/academic-research-skills-codex/blob/d6cf0d8b29a7de56dad4bee84e75cfdff0028f3a/plugins/ars-codex/skills/academic-research-suite/ars/academic-paper-reviewer/WORKFLOW.md) · [review_panel_provenance_protocol.md](https://github.com/Imbad0202/academic-research-skills-codex/blob/d6cf0d8b29a7de56dad4bee84e75cfdff0028f3a/plugins/ars-codex/skills/academic-research-suite/ars/academic-paper-reviewer/references/review_panel_provenance_protocol.md)

ARS 的评审交接要区分计划与实际执行。记录审稿者实际看到的版本、上下文是否隔离、共用的证据、未知信息和仍有分歧的数字。复审只验证原问题与修复引入的回归。

## Auto-claude-code-research-in-sleep

[比原快照多 271 次提交](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/compare/8f493923f28c3f991dcca1287db97aa780d0969b...a8fa389fc7a5b92c9c65cb59401f3baa89ee60a0)，核对版本 [a8fa389fc](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/tree/a8fa389fc7a5b92c9c65cb59401f3baa89ee60a0)。[experiment-audit](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/a8fa389fc7a5b92c9c65cb59401f3baa89ee60a0/skills/experiment-audit/SKILL.md) · [experiment-bridge](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/a8fa389fc7a5b92c9c65cb59401f3baa89ee60a0/skills/experiment-bridge/SKILL.md) · [citation-audit](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/a8fa389fc7a5b92c9c65cb59401f3baa89ee60a0/skills/citation-audit/SKILL.md)

ARIS 的实现和结果审计分两遍。先将协议中的预测写成断言，再从最终数值反查真实入口、原始标签和分母。模型自身输出不能充当独立真值。试点只支持试点范围内的主张。

## Supervisor-Skills

[比原快照多 25 次提交](https://github.com/HKUSTDial/Supervisor-Skills/compare/4bd3fef393e5ffc891c74309a5ef6c5ad3ad12c8...30759eb2fb907f7263cbae40e2d9720f5294a526)，核对版本 [30759eb2f](https://github.com/HKUSTDial/Supervisor-Skills/tree/30759eb2fb907f7263cbae40e2d9720f5294a526)。[rebuttal-guidance](https://github.com/HKUSTDial/Supervisor-Skills/blob/30759eb2fb907f7263cbae40e2d9720f5294a526/others/rebuttal-guidance/SKILL.md) · [drawio-reconstruction](https://github.com/HKUSTDial/Supervisor-Skills/blob/30759eb2fb907f7263cbae40e2d9720f5294a526/others/drawio-reconstruction/SKILL.md)

先把审稿意见拆成可回答的单一问题，按证据不足、基线公平、贡献范围或表达不清分别安排补实验、缩小主张或重写。只依据原评语，不推断评审人的心理或录用概率。

## nature-skills

[比原快照多 89 次提交](https://github.com/Yuan1z0825/nature-skills/compare/a1a8220366e82ecd8584ea3d7f46cb3969f4b018...912dda8ff4c4fed4f1518a52504cb903bd3c83eb)，核对版本 [912dda8ff](https://github.com/Yuan1z0825/nature-skills/tree/912dda8ff4c4fed4f1518a52504cb903bd3c83eb)。[nature-paper-card](https://github.com/Yuan1z0825/nature-skills/blob/912dda8ff4c4fed4f1518a52504cb903bd3c83eb/skills/nature-paper-card/SKILL.md) · [principles.md](https://github.com/Yuan1z0825/nature-skills/blob/912dda8ff4c4fed4f1518a52504cb903bd3c83eb/skills/nature-citation/static/core/principles.md) · [nature-figure](https://github.com/Yuan1z0825/nature-skills/blob/912dda8ff4c4fed4f1518a52504cb903bd3c83eb/skills/nature-figure/SKILL.md)

论文卡标出实读范围，拆开论文身份、原文位置与主张支持。引用跨版本时核对增删。图形导出后另查文字遮挡、对齐、可读性和图注单位。

## PaperSpine

[比原快照多 43 次提交](https://github.com/WUBING2023/PaperSpine/compare/42312b8d9c76ab25990cddfd76e3622276854118...fc38fab29c0f744c601fa41a07bd665c8ca8b4be)，核对版本 [fc38fab29](https://github.com/WUBING2023/PaperSpine/tree/fc38fab29c0f744c601fa41a07bd665c8ca8b4be)。[figure-reference-mapping.md](https://github.com/WUBING2023/PaperSpine/blob/fc38fab29c0f744c601fa41a07bd665c8ca8b4be/dist/codex/skills/paper-spine/references/figure-reference-mapping.md)

分开记录写作范例和事实证据。为每个图面板保留原始数据、变换、图中编码与所支持的句子。修图或替换数据后，回查图注、正文、摘要和返修信。

## academic-figure-generator

版本未变，核对版本 [0a2bec6bb](https://github.com/LigphiDonk/academic-figure-generator/tree/0a2bec6bb56d6b47143a81909f8d818716bdcbab)。[README.md](https://github.com/LigphiDonk/academic-figure-generator/blob/0a2bec6bb56d6b47143a81909f8d818716bdcbab/README.md)

继续用于机制图构思。标记生成图来源，实证图必须由真实数据和可复现脚本生成。与 PaperSpine 的面板核对配合。

## Research-Paper-Writing-Skills

版本未变，核对版本 [77e7c2c1b](https://github.com/Master-cai/Research-Paper-Writing-Skills/tree/77e7c2c1ba06f7d71844873147665437a03aac1b)。[README.md](https://github.com/Master-cai/Research-Paper-Writing-Skills/blob/77e7c2c1ba06f7d71844873147665437a03aac1b/README.md)

继续做逐段逆提纲。每段提取主张、证据和限制，无法指向本研究证据的范文措辞不得带入结论。

## AI-Research-SKILLs

版本未变，核对版本 [773a52944](https://github.com/Orchestra-Research/AI-Research-SKILLs/tree/773a52944ba4747a18bd4ae9ade53fff041adcbc)。[README.md](https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/773a52944ba4747a18bd4ae9ade53fff041adcbc/README.md)

继续按领域选择实现方法。内层记录每次试验，外层比较替代解释。对调参用过的验证结果保留探索性标记。

## Deep-Research-skills

版本未变，核对版本 [6ce38f60e](https://github.com/Weizhena/Deep-Research-skills/tree/6ce38f60e3f8b22502c29873f96503a4e0c5addb)。[README.md](https://github.com/Weizhena/Deep-Research-skills/blob/6ce38f60e3f8b22502c29873f96503a4e0c5addb/README.md)

继续使用问题树组织检索。为每个分支保留支持和反对证据，注明检索边界、尚未获取的全文及停止理由。

## 新增的方法参考

下列项目本次核对了上游说明，仅采用其中适用的工作方法。未启动它们的完整自动化系统或外部模型。

- [autoresearch 的实验约定](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/program.md)用于约束比较条件。固定评估入口与资源预算，登记基线、每轮改动、指标、失败和回退原因。只在可比较的条件内排名。
- [AI Scientist v2](https://github.com/SakanaAI/AI-Scientist-v2/blob/e248f3b4cc49bf583d675087da232282754b1bdc/README.md)用于有多个探索方向的实验。为分支保留父实验、分支假设、停止理由和累计预算。入选分支再用未参与选择的数据验证。
- [PaperJury](https://github.com/Spark-To-Paper-Skills/paperjury/blob/53c75e86285dc5b38e8d60c6eb0b0adaf4838250/README.md)用于返修。先核对意见是否成立，再区分可直接修复和需要作者决策的内容。已驳回的意见也留下证据和理由，修改后核查相关段落和图表。
- [ARS](https://github.com/Imbad0202/academic-research-skills/blob/2cc9e41402fa895a5fd3e9ce6288fe21951ef24a/README.md)用于有完整稿件的两次核查。送审前查证据，返修后查变更影响。与 ARS-Codex 的共用方法只计一个来源。
- [PR-Agent](https://github.com/The-PR-Agent/pr-agent/blob/dc8d4aedd95886ac6a03e567144f8dd20b6a8934/README.md)可补充现有 OCR 评审。先核对发送范围、配置和授权，只用结果中能在同一提交验证的意见。未获授权时保持本地审查。
