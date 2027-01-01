import json
from pathlib import Path

import pytest

from scripts import discover, find, linked

ROOT = Path(__file__).resolve().parents[1]


def test_recommendations_and_stage_search():
    rows = json.loads((ROOT / "catalog/github.json").read_text(encoding="utf8"))[
        "projects"
    ]
    tested = json.loads((ROOT / "catalog/tested.json").read_text(encoding="utf8"))
    assert {p["repo"] for p in find.select(rows, tested, only_tested=True)} == set(
        tested
    )
    assert (
        find.select(rows, tested, "跨集合", stage="experiments")[0]["repo"]
        == "duckdb/duckdb"
    )
    assert all(
        p["repo"] in tested
        for p in find.select(rows, tested, stage="literature", only_tested=True)
    )
    assert len({p["repo"].lower() for p in rows}) == len(rows)


def test_upstreams():
    metadata = json.loads((ROOT / "catalog/upstreams.json").read_text(encoding="utf8"))
    notices = (ROOT / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf8")
    revisions = (ROOT / "references/method-updates.md").read_text(encoding="utf8")
    assert len(metadata) == 9
    for source in metadata:
        assert source["original_pin"] in notices
        assert source["head"] in revisions
        assert source["stars"] > 500


def test_batch_input_and_recovery(tmp_path, monkeypatch):
    with pytest.raises(ValueError):
        linked.fetch(["not a valid repository"])
    path = tmp_path / "links.json"
    path.write_text(json.dumps({"repositories": ["a/one", "b/two", "c/three"]}))
    monkeypatch.setattr(linked, "INDEX", path)
    item = {
        "databaseId": 1,
        "nameWithOwner": "a/one",
        "stargazerCount": 501,
        "isPrivate": False,
        "isArchived": False,
        "isFork": False,
        "isDisabled": False,
        "pushedAt": "2026",
        "licenseInfo": None,
    }
    monkeypatch.setattr(
        linked, "fetch", lambda names: [item, None, {"isPrivate": True}]
    )
    initial = list(linked.resolve(tmp_path))
    assert len(initial) == 1
    monkeypatch.setattr(
        linked, "fetch", lambda names: pytest.fail("unexpected network query")
    )
    assert list(linked.resolve(tmp_path)) == initial
    entries = {}
    discover.collect(entries, initial[0], "linked")
    discover.collect(entries, {**initial[0], "topics": ["statistics"]}, "analysis")
    assert entries[1]["topics"] == ["statistics"] and entries[1]["stages"] == [
        "analysis",
        "linked",
    ]
