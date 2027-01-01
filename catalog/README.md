# 科研项目索引

[完整快照](github.json) · [检索条件与刷新脚本](../scripts/discover.py) · [各阶段的使用和复核方法](../references/project-routes.md)

2027-01-01 这一版检索了 228 组关键词和主题，另外定向查询 48 个仓库，其中 47 个符合条件。另从 13 个公开合集与补充链接整理 2,199 个地址，2,169 条返回可用公共元数据。全部按 GitHub 仓库 ID 合并，得到 **5,047 个候选仓库**，比前版多 1,564 个。只收录查询时超过 500 星、公开、非派生、未归档且未标记停用的项目。星数和许可标识来自 GitHub API。主题会有误匹配，未标主题或缺少检索词的项目可能遗漏。

[搜索输入](queries.json)和[链接池](linked.json)只用于发现候选，包含未达门槛或已失效的线索。完整快照中有 1,214 个项目缺少明确的许可证标识。引入代码之前需查看上游许可。通过 [实测记录](tested.json) 可以区分调用过的工具与尚待验证的候选。

## 已实测的 12 个工具项目

| 目的 | 上游 | 本次检查 |
|---|---|---|
| AI 审查范围与规则 | [Open Code Review](https://github.com/alibaba/open-code-review) | Delegate 模式，宿主读取差异并审查 |
| Python 静态和类型检查 | [Ruff](https://github.com/astral-sh/ruff) · [mypy](https://github.com/python/mypy) | 检查实际脚本，复验修订 |
| 行为和边界 | [pytest](https://github.com/pytest-dev/pytest) · [Hypothesis](https://github.com/HypothesisWorks/hypothesis) | 星数边界、分页、异常输入、缺失与跳过、打包链接 |
| 题录冲突 | [RapidFuzz](https://github.com/rapidfuzz/RapidFuzz) | 近似题名和 DOI 分歧，保留原行 |
| 原文定位 | [pypdf](https://github.com/py-pdf/pypdf) · [PyMuPDF](https://github.com/pymupdf/PyMuPDF) | 同页交叉核对与错页反例 |
| 样本划分 | [DuckDB](https://github.com/duckdb/duckdb) 与 pandas | 重复 ID、跨集合实体、前导零 |
| 数值核算 | [pandas](https://github.com/pandas-dev/pandas) · [NumPy](https://github.com/numpy/numpy) · [SciPy](https://github.com/scipy/scipy) | 检查已知差值与标准误，交叉比对标准库结果，拒绝重复配对 |

## 按任务查找

下列路径用于选择工具。本次没有逐一执行这些项目。历史上已引入的九个技能来源及其版本见[原始许可与归属](../THIRD_PARTY_NOTICES.md)。

| 用途 | 上游 |
|---|---|
| 研究规划与质疑 | [Supervisor](https://github.com/HKUSTDial/Supervisor-Skills) · [ARS](https://github.com/Imbad0202/academic-research-skills-codex) · [ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) |
| 证据整理 | [Zotero](https://github.com/zotero/zotero) · [JabRef](https://github.com/JabRef/jabref) · [GROBID](https://github.com/grobidOrg/grobid) · [Docling](https://github.com/docling-project/docling) |
| 实验和复现 | [uv](https://github.com/astral-sh/uv) · [DVC](https://github.com/treeverse/dvc) · [MLflow](https://github.com/mlflow/mlflow) · [Snakemake](https://github.com/snakemake/snakemake) · [Optuna](https://github.com/optuna/optuna) |
| 基线、训练与数据 | [scikit-learn](https://github.com/scikit-learn/scikit-learn) · [PyTorch](https://github.com/pytorch/pytorch) · [Datasets](https://github.com/huggingface/datasets) |
| 统计与作图 | [statsmodels](https://github.com/statsmodels/statsmodels) · [Matplotlib](https://github.com/matplotlib/matplotlib) · [seaborn](https://github.com/mwaskom/seaborn) |
| 构建与排版 | [nbconvert](https://github.com/jupyter/nbconvert) · [Quarto](https://github.com/quarto-dev/quarto-cli) · [Pandoc](https://github.com/jgm/pandoc) · [Typst](https://github.com/typst/typst) |
| Python 补查 | [Pyright](https://github.com/microsoft/pyright) · [Pylint](https://github.com/pylint-dev/pylint) |
| R / JS / Shell / C++ | [lintr](https://github.com/r-lib/lintr) · [testthat](https://github.com/r-lib/testthat) · [ESLint](https://github.com/eslint/eslint) · [Vitest](https://github.com/vitest-dev/vitest) · [ShellCheck](https://github.com/koalaman/shellcheck) · [Bats](https://github.com/bats-core/bats-core) · [GoogleTest](https://github.com/google/googletest) |
| 补充 PR 评审 | [reviewdog](https://github.com/reviewdog/reviewdog) 归并诊断，不重复计数。[PR-Agent](https://github.com/The-PR-Agent/pr-agent) 仅在模型、代码传输及费用获授权后使用。发布评论另需授权 |

在仓库根目录执行以下离线查询。也可选 literature、experiments、analysis、writing、research 或 seed。缺失许可和 NOASSERTION 需回上游核查。

```bash
python scripts/find.py --tested
python scripts/find.py --stage review --limit 20
python scripts/find.py zotero
```
