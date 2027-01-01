import json
from pathlib import Path

import pytest
from hypothesis import given
from hypothesis import strategies as st

from scripts import discover, review
from scripts.paired import paired


@given(
    st.integers(min_value=0, max_value=10000),
    st.booleans(),
    st.booleans(),
    st.booleans(),
)
def test_threshold_and_public_filter(stars, archived, private, fork):
    item = {
        "id": 7,
        "full_name": "owner/tool",
        "stargazers_count": stars,
        "archived": archived,
        "fork": fork,
        "private": private,
        "pushed_at": "2026-01-01",
    }
    entries = {}
    for stage in ("review", "analysis", "review"):
        discover.collect(entries, item, stage)
    assert bool(entries) == (stars > 500 and not (archived or private or fork))
    if entries:
        assert entries[7]["stages"] == ["analysis", "review"]


def test_partition_and_pagination(monkeypatch):
    def fake(path, *params):
        query, page = params[1], params[5].removeprefix("page=")
        total = (
            1001 if "stars:>=501 " in query else (101 if "501..1002" in query else 1)
        )
        return {
            "total_count": total,
            "incomplete_results": False,
            "items": [(total, page)],
        }

    monkeypatch.setattr(discover, "api", fake)
    assert list(discover.search("term")) == [(101, "1"), (101, "2"), (1, "1")]
    monkeypatch.setattr(
        discover, "api", lambda *args: {"total_count": 1, "incomplete_results": True}
    )
    with pytest.raises(RuntimeError):
        list(discover.search("term"))


def test_catalog():
    data = json.loads((discover.CATALOG / "github.json").read_text(encoding="utf-8"))
    projects = data["projects"]
    assert len(projects) == len({p["id"] for p in projects})
    assert all(p["stars"] > 500 for p in projects)
    assert set(review.PROJECTS.values()) | {"alibaba/open-code-review"} <= {
        p["repo"] for p in projects
    }
    assert all(
        q in data["queries"]
        for terms in discover.QUERIES.values()
        for q in terms.split("|")
    )


@pytest.mark.parametrize(
    "rows",
    [
        "a,1,2\na,2,3",
        "a,1,2\nb,,4",
        "a,0,inf\nb,1,1",
        "a,0,1",
        " ,2,1\nb,3,4",
        "a,0,1,2\nb,1,1",
    ],
)
def test_bad_pairs(tmp_path, rows):
    path = tmp_path / "input.csv"
    path.write_text("run_id,baseline,candidate\n" + rows)
    with pytest.raises(ValueError):
        paired(path)


def test_known_pairs(tmp_path):
    path = tmp_path / "runs.csv"
    path.write_text("run_id,baseline,candidate\nx,3,4\ny,4,7\n")
    assert paired(path) == {
        "pairs": 2,
        "mean_candidate_minus_baseline": 2,
        "sample_sem": 1,
    }


@pytest.mark.parametrize(
    "failure", ["unavailable", "timeout", "failed", "skipped", "changed", "empty", None]
)
def test_gate(tmp_path, monkeypatch, failure):
    monkeypatch.chdir(tmp_path)
    code = tmp_path / "model.py"
    code.write_text("x = 1")
    tests = tmp_path / "tests.py"
    tests.write_text("def test_one(): assert True")

    def fake(tool, args, timeout):
        if tool == "pytest":
            xml = Path(args[2].split("=", 1)[1])
            body = "<skipped/>" if failure == "skipped" else ""
            xml.write_text(
                "<testsuite/>"
                if failure == "empty"
                else f"<testsuite><testcase>{body}</testcase></testsuite>"
            )
            if failure == "changed":
                code.write_text("x = 2")
        if tool == "ruff" and failure in {"unavailable", "timeout", "failed"}:
            return {"status": failure}
        return {"status": "ok"}

    monkeypatch.setattr(review, "check", fake)
    report = review.audit([code], tests, 30)
    assert report["local_checks_ok"] is (failure is None)
    assert report["ai_review"] == report["scientific_review"] == "pending"


def test_actual_process_failure():
    assert (
        review.check("ruff", ["check", "--invalid-option-for-test"], 30)["status"]
        == "failed"
    )
