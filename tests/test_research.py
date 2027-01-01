import csv
import hashlib
import json

import pytest
from reportlab.pdfgen.canvas import Canvas

from scripts import literature, split_audit, trace


def test_citations(tmp_path):
    path = tmp_path / "refs.csv"
    path.write_text(
        "id,title,doi\nA,Graph models,https://doi.org/10.1234/ABC\n"
        "B,Other title,doi:10.1234/abc\nC,Graph Models,10.9999/def\n"
        "D,Graph models,\nE,中文标题,broken\n",
        encoding="utf8",
    )
    original = path.read_bytes()
    report = literature.triage(path)
    assert report["identity"] == "unverified"
    assert report["doi_groups"] == [
        {"doi": "10.1234/abc", "ids": ["A", "B"], "title_conflict": True}
    ]
    assert {v["reason"] for v in report["similar_titles"]} == {
        "different_dois",
        "check_versions",
    }
    assert {v["reason"] for v in report["issues"]} == {"check_doi", "missing_doi"}
    assert path.read_bytes() == original


def test_page_locators(tmp_path):
    path = tmp_path / "source.pdf"
    pdf = Canvas(str(path))
    pdf.drawString(50, 500, "Trial A had 19 runs")
    pdf.showPage()
    pdf.drawString(50, 500, "Trial A had 91 runs")
    pdf.save()
    match = literature.locate(path, 1, "Trial A had  19 runs")
    assert match["status"] == "located"
    assert match["claim_support"] == "unverified"
    assert literature.locate(path, 1, "9 runs")["status"] == "inspect_page"
    assert literature.locate(path, 2, "19 runs")["status"] == "inspect_page"
    with pytest.raises(ValueError):
        literature.locate(path, 0, "19 runs")


@pytest.mark.parametrize(
    ("rows", "dupes", "overlap"),
    [
        ("01,010,train\n02,10,test", 0, 0),
        ("A,x,train\nB,y,test\nC,x,validation", 0, 1),
        ("A,x,train\nA,y,test", 1, 0),
        ("A,x,train\nA,x,test", 1, 1),
    ],
)
def test_splits(tmp_path, rows, dupes, overlap):
    path = tmp_path / "split.csv"
    path.write_text("sample_id,group_id,split\n" + rows)
    report = split_audit.audit(path)
    assert (report["duplicate_samples"], report["overlapping_groups"]) == (
        dupes,
        overlap,
    )
    assert (report["status"] == "blocked") == bool(dupes or overlap)


@pytest.mark.parametrize(
    "rows",
    [
        "A,x,train",
        "a,b,c,d\na,b,test",
        "a,b,train\nb, ,test",
        "a,b,train\nb,c,test\nc,d,eval",
    ],
)
def test_bad_splits(tmp_path, rows):
    path = tmp_path / "split.csv"
    path.write_text("sample_id,group_id,split\n" + rows)
    with pytest.raises((ValueError, csv.Error)):
        split_audit.audit(path)


def test_propagation(tmp_path):
    file = tmp_path / "data.txt"
    file.write_bytes(b"raw")
    ledger = tmp_path / "anchors.jsonl"
    base = {
        "artifact": "data.txt",
        "locator": "row 1",
        "sha256": hashlib.sha256(b"raw").hexdigest(),
        "status": "VERIFIED",
        "kind": "computed",
    }

    def save():
        ledger.write_text(
            "\n".join(json.dumps({**base, "claim_id": i}) for i in ("C1", "C2"))
        )

    save()
    assert trace.audit(ledger)["issues"][0]["flags"] == ["code_review_pending"]
    base["code_review"] = "PASS"
    save()
    assert not trace.audit(ledger)["issues"]
    file.write_bytes(b"changed")
    assert trace.audit(ledger)["recheck"] == ["C1", "C2"]
    base["artifact"] = "missing"
    base["status"] = "CONTRADICTED"
    save()
    assert trace.audit(ledger)["issues"][0]["flags"] == ["CONTRADICTED", "missing"]
    base["artifact"] = "../outside"
    save()
    with pytest.raises(ValueError):
        trace.audit(ledger)
