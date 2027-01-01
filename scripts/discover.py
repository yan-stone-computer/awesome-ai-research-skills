"""Refresh the GitHub discovery snapshot. Requires gh auth and Python 3.10+."""

import argparse
import json
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

CATALOG = Path(__file__).resolve().parents[1] / "catalog"
QUERIES = {
    "research": "topic:research|topic:science|topic:ai-for-science|topic:research-tools|topic:academic|topic:research-assistant|ai scientist|自动科研|学术研究|topic:research-skills|academic research|research agent|scientific research|科研|topic:ai-scientist|topic:deep-research|research workflow|research skills|topic:open-science|topic:scientific-computing",
    "literature": "topic:paper-management|topic:literature|topic:scientific-papers|topic:citation-management|topic:openalex|topic:semantic-scholar|文献|literature review|topic:arxiv|topic:zotero|topic:bibtex|topic:literature-review|topic:citation|research papers|topic:academic-search|systematic review|paper reading|topic:reference-manager|scholarly|topic:pdf-extraction",
    "experiments": "topic:experiments|topic:experiment|topic:benchmark|topic:machine-learning-operations|topic:distributed-training|topic:scientific-machine-learning|topic:reproducibility|topic:experiment-tracking|topic:mlops|topic:data-versioning|topic:experiment-management|topic:workflow-engine topic:science|topic:benchmarking topic:machine-learning|topic:hyperparameter-optimization|topic:jupyter|topic:reproducible-research|topic:machine-learning-framework|topic:scientific-workflows|topic:dataset-management",
    "analysis": "topic:physics|topic:astronomy|topic:mathematics|topic:geospatial|topic:optimization|topic:linear-algebra|topic:statistics|topic:statistical-analysis|topic:time-series-analysis|topic:causal-inference|topic:bayesian-inference|topic:data-analysis|topic:numerical-methods|topic:simulation topic:physics|topic:data-validation|topic:scientific-visualization|topic:plotting|topic:matplotlib",
    "writing": "topic:academic-publishing|topic:scientific-writing|topic:writing-tools|topic:academic-writing|topic:latex|topic:typst|topic:peer-review|topic:pandoc|topic:quarto|academic paper|scientific writing|topic:research-paper|论文写作",
    "review": "topic:ai-code-review|topic:code-review-tool|topic:static-code-analysis|topic:code-review|topic:static-analysis|topic:type-checking|topic:property-based-testing|topic:testing-framework|ai code review|topic:linting|topic:code-quality|topic:unit-testing",
}
DIRECT = {
    "review": [
        "alibaba/open-code-review",
        "astral-sh/ruff",
        "python/mypy",
        "pytest-dev/pytest",
        "HypothesisWorks/hypothesis",
        "microsoft/pyright",
        "pylint-dev/pylint",
        "google/googletest",
        "eslint/eslint",
        "vitest-dev/vitest",
        "koalaman/shellcheck",
        "bats-core/bats-core",
        "r-lib/lintr",
        "r-lib/testthat",
        "reviewdog/reviewdog",
        "The-PR-Agent/pr-agent",
    ],
    "literature": [
        "zotero/zotero",
        "JabRef/jabref",
        "kermitt2/grobid",
        "docling-project/docling",
    ],
    "experiments": [
        "mlflow/mlflow",
        "iterative/dvc",
        "optuna/optuna",
        "jupyter/nbconvert",
        "jupyter/nbclient",
        "scikit-learn/scikit-learn",
        "pytorch/pytorch",
        "huggingface/datasets",
        "astral-sh/uv",
        "snakemake/snakemake",
    ],
    "analysis": [
        "scipy/scipy",
        "numpy/numpy",
        "pandas-dev/pandas",
        "statsmodels/statsmodels",
        "matplotlib/matplotlib",
        "mwaskom/seaborn",
    ],
    "writing": ["jgm/pandoc", "quarto-dev/quarto-cli", "typst/typst"],
    "research": [
        "Imbad0202/academic-research-skills-codex",
        "wanshuiyin/Auto-claude-code-research-in-sleep",
        "HKUSTDial/Supervisor-Skills",
        "WUBING2023/PaperSpine",
        "LigphiDonk/academic-figure-generator",
        "Yuan1z0825/nature-skills",
        "Master-cai/Research-Paper-Writing-Skills",
        "Orchestra-Research/AI-Research-SKILLs",
        "Weizhena/Deep-Research-skills",
    ],
}
SEEDS = [name for group in DIRECT.values() for name in group]


def api(path, *params):
    for attempt in range(5):
        result = subprocess.run(
            ["gh", "api", "--method", "GET", path, *params],
            capture_output=True,
            check=False,
            encoding="utf-8",
            timeout=100,
        )
        if not result.returncode:
            return json.loads(result.stdout)
        if attempt == 4 or "404" in result.stderr:
            raise RuntimeError(f"{path}: {result.stderr}")
        time.sleep(65 if "rate limit" in result.stderr.lower() else 3 * (attempt + 1))


def search(term, low=501, high=None):
    stars = f"{low}..{high}" if high else f">={low}"
    query = f"{term} stars:{stars} archived:false is:public fork:false"
    page = 1
    while True:
        data = api(
            "search/repositories",
            "-f",
            f"q={query}",
            "-f",
            "per_page=100",
            "-f",
            f"page={page}",
            "-f",
            "sort=stars",
            "-f",
            "order=desc",
        )
        total = data["total_count"]
        if data["incomplete_results"]:
            raise RuntimeError(f"Incomplete GitHub response: {query}")
        if total > 1000:
            if low == high:
                raise RuntimeError(f"Partition still too large: {query}")
            mid = (low + high) // 2 if high else low * 2
            yield from search(term, low, mid)
            yield from search(term, mid + 1, high)
            return
        yield from data["items"]
        if page * 100 >= total:
            return
        page += 1


def collect(entries, item, stage):
    if (
        item["stargazers_count"] <= 500
        or item["archived"]
        or item["fork"]
        or item["private"]
        or item.get("disabled")
    ):
        return
    key = item["id"]
    stages = entries.get(key, {}).get("stages", [])
    entries[key] = {
        "id": key,
        "repo": item["full_name"],
        "stars": item["stargazers_count"],
        "license": (item.get("license") or {}).get("spdx_id"),
        "pushed": item["pushed_at"],
        "stages": sorted(set(stages + [stage])),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=CATALOG / "github.json")
    parser.add_argument(
        "--cache", type=Path, help="Fresh directory per scan. Reuse only to resume."
    )
    args = parser.parse_args()
    entries: dict[int, dict] = {}
    counts = {}
    jobs = [
        (stage, term) for stage, terms in QUERIES.items() for term in terms.split("|")
    ]
    for stage, term in [("seed", name) for name in SEEDS] + jobs:
        cache = args.cache and args.cache / (
            term.replace("/", "_").replace(":", "-") + ".json"
        )
        if cache and cache.is_file():
            rows = json.loads(cache.read_text(encoding="utf-8"))
        else:
            rows = [api(f"repos/{term}")] if stage == "seed" else list(search(term))
            if cache:
                cache.parent.mkdir(parents=True, exist_ok=True)
                cache.write_text(json.dumps(rows), encoding="utf-8")
        for item in rows:
            collect(entries, item, stage)
            if stage == "seed":
                for group, names in DIRECT.items():
                    if term in names:
                        collect(entries, item, group)
        counts[term] = len(rows)
        print(term, len(rows), len(entries), flush=True)
    snapshot = {
        "completed": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "queries": counts,
        "projects": sorted(entries.values(), key=lambda x: -x["stars"]),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    tmp = args.output.with_suffix(".tmp")
    tmp.write_text(
        json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    tmp.replace(args.output)


if __name__ == "__main__":
    main()
