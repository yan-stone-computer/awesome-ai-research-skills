import json
from decimal import Decimal
from itertools import combinations, product
from pathlib import Path
from zipfile import ZipFile

import pytest

from scripts import budget_audit as budget
from scripts import docx_check, split_audit

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


def test_budget():
    audit = budget.audit(EXAMPLES / "review-budget.csv", 2, "0.8")
    first, second = audit["windows"].values()
    assert first["top_k"]["hits"] == 1
    assert first["threshold"]["over_budget"] == 1
    assert first["threshold"]["hits"] == 2
    assert first["zero_score_positives"] == 1
    assert (first["boundary"]["min_hits"], first["boundary"]["max_hits"]) == (1, 2)
    assert second["threshold"]["precision"] is None
    assert second["top_k"]["reviews"] == 2


def test_tie_bounds_by_enumeration():
    for labels in product([0, 1], repeat=5):
        rows = [(str(i), Decimal(1 if i == 0 else 0), y) for i, y in enumerate(labels)]
        for k in range(1, 7):
            result = budget.policies(rows, k, Decimal("0"))
            possible = [
                labels[0] + sum(group)
                for group in combinations(labels[1:], min(k - 1, 4))
            ]
            bounds = result["boundary"]
            assert (bounds["min_hits"], bounds["max_hits"]) == (
                min(possible),
                max(possible),
            )
            assert (result["top_k"]["recall"] is None) == (sum(labels) == 0)
            assert budget.policies(rows[::-1], k, Decimal("0")) == result


@pytest.mark.parametrize(
    "rows", ["", "a,x,NaN,1", "a,x,1,2", "a,x,1,0\nb,x,0,0", "a, ,1,1", "a,x,0"]
)
def test_bad_budget(tmp_path, rows):
    p = tmp_path / "raw.csv"
    p.write_text("window,sample_id,score,label\n" + rows)
    with pytest.raises(ValueError):
        budget.audit(p, 1, "0.1")


def test_high_precision(tmp_path):
    p = tmp_path / "raw.csv"
    p.write_text(
        "window,sample_id,score,label\na,x,0.8,0\na,y,0.800000000000000000000000000001,1"
    )
    assert budget.audit(p, 1, "0.8")["windows"]["a"]["top_k"]["hits"] == 1
    with pytest.raises(ValueError):
        budget.audit(p, 0, "0")
    with pytest.raises(ValueError):
        budget.audit(p, 1, "Infinity")


def test_timeline(tmp_path):
    report = split_audit.audit(EXAMPLES / "time-split.csv")
    assert report["extra_rows_within_split"]["train"] == 1
    assert not any(report["common_distinct_keys"].values())
    assert report["status"] == "entity_unverified"
    assert report["overlapping_groups"] is None
    p = tmp_path / "split.csv"
    p.write_text(
        "sample_id,group_id,split,row_key,event_time\n1,g1,train,x,1\n2,g2,validation,y,2\n3,g3,test,x,2"
    )
    result = split_audit.audit(p)
    assert result["common_distinct_keys"]["train__test"] == 1
    assert result["review_flags"] == ["shared_row_keys", "time_order_or_tie"]
    assert result["status"] == "review_required"


def doc(path, content):
    w = docx_check.W[1:-1]
    with ZipFile(path, "w") as z:
        z.writestr(
            "word/document.xml",
            f'<w:document xmlns:w="{w}"><w:body>{content}<w:sectPr><w:pgNumType w:fmt="upperRoman" w:start="1"/></w:sectPr></w:body></w:document>',
        )
        z.writestr(
            "word/header1.xml",
            f'<w:hdr xmlns:w="{w}"><w:p><w:r><w:t>Old</w:t></w:r><w:r><w:t>Name</w:t></w:r></w:p></w:hdr>',
        )


def test_toc(tmp_path):
    p = tmp_path / "sample.docx"
    doc(
        p,
        '<w:p><w:r><w:fldChar w:fldCharType="begin"/><w:instrText> TO</w:instrText><w:instrText>C </w:instrText><w:fldChar w:fldCharType="separate"/></w:r>'
        '<w:fldSimple w:instr=" PAGEREF chapter "/><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>'
        '<w:bookmarkStart w:id="1" w:name="chapter"/><w:bookmarkEnd w:id="1"/>',
    )
    raw = p.read_bytes()
    result = docx_check.inspect(p, True)
    assert result["issues"] == []
    assert result["toc_fields"] == result["pageref_fields"] == 1
    assert result["section_numbering"] == [{"fmt": "upperRoman", "start": "1"}]
    assert result["render_review"] == "required"
    assert p.read_bytes() == raw


def test_broken_toc(tmp_path):
    p = tmp_path / "sample.docx"
    doc(
        p,
        '<w:p><w:r><w:t>TOC</w:t></w:r></w:p><w:fldSimple w:instr="PAGEREF absent"/><w:bookmarkStart w:id="1" w:name="here"/>',
    )
    result = docx_check.inspect(p, True, ["OldName"])
    assert set(result["issues"]) == {
        "stale_text",
        "pageref_target_missing_or_ambiguous",
        "toc_field_missing",
        "bookmark_pairing",
    }
    assert "OldName" not in json.dumps(result)
    assert result["stale_locations"][0]["part"] == "word/header1.xml"


def test_reversed_bookmark(tmp_path):
    p = tmp_path / "draft.docx"
    doc(p, '<w:bookmarkEnd w:id="1"/><w:bookmarkStart w:id="1" w:name="target"/>')
    assert "bookmark_pairing" in docx_check.inspect(p)["issues"]


def test_separate_periods_and_classes(tmp_path):
    p = tmp_path / "scores.csv"
    p.write_text(
        "window,sample_id,score,label\nW1,f,0.131,1\nW1,e,0.82,1\nW1,d,0.7,0\nW2,c,0.7,0\nW2,b,0.9,0\nW2,a,0.7,0\nW1,g,0.7,1"
    )
    result = budget.audit(p, 2, "0.7")["windows"]
    assert result["W1"]["top_k"]["recall"] == 1 / 3
    assert result["W1"]["threshold"]["recall"] == 2 / 3
    assert result["W2"]["threshold"]["over_budget"] == 1
    assert result["W2"]["threshold"]["recall"] is None
    assert result["W2"]["top_k"]["recall"] is None
