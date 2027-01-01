"""Conservative comparison of plain-text drafts. Never rewrites the input."""

import argparse
import hashlib
import json
import re
from pathlib import Path

# Keep exact spelling, precision, order and multiplicity. The semantic pass is separate.
NUMBER = re.compile(
    r"(?:(?:<=|>=|[<>≤≥≈=±+\-−])\s*)?(?:\d+(?:,\d{3})*(?:\.\d+)?|\.\d+)"
    r"(?:[eE][+\-−]?\d+)?(?:[ \t]*(?:%|％|‰|°[CF]|百分点|万|亿|倍|例|人|组|个|"
    r"mg|kg|μg|µg|g|km|cm|mm|μm|nm|ms|ns|min|mL|ml|m|s|h|dB|Hz|kHz|MHz|GB|MB|fps|px|K|L|℃)(?![A-Za-z])"
    r"|[ \t]*(?:%|％|‰|°[CF]|百分点|万|亿|倍|例|人|组|个))?"
)
CITES = re.compile(
    r"\\(?:cite\w*|ref|eqref|label)\*?(?:\[[^\]]*\])*\{[^}]*\}"
    r"|\[[^\]\n]*\d[^\]\n]*\]|\[@[^\]]+\]|\([^()\n]*\b(?:19|20)\d{2}[a-z]?\)"
    r"|https?://[^\s，。；]+|10\.\d{4,9}/[^\s，。；]+"
)
FIXED = re.compile(
    r"(?ms)^[ \t]*```.*?```|^[ \t]*\|[^\n]*\|[ \t]*$|"
    r"\$\$.*?\$\$|\$[^$\n]+\$|\\\[.*?\\\]|\\\(.*?\\\)|"
    r"\\begin\{(tabular\*?|equation\*?|align\*?|table\*?)\}.*?\\end\{\1\}|"
    r"`[^`\n]+`|“[^”]+”|「[^」]+」|\"[^\"\n]+\""
)
QUALIFIERS = re.compile(
    r"尚未|并未|未能|没有|不显著|无显著|未|不|无|仅|可能|或许|提示|相关|因果|导致|证明|"
    r"显著|增加|减少|上升|下降|提高|降低|超过|低于|至少|至多|大约|约|"
    r"\b(?:not|no|never|only|may|might|could|approximately|at least|at most|"
    r"significant\w*|associat\w*|caus\w*|increase\w*|decrease\w*)\b",
    re.I,
)


def tokens(pattern, text):
    return [match.group() for match in pattern.finditer(text)]


def compare(before, after, locked=()):
    if (
        not isinstance(before, str)
        or not isinstance(after, str)
        or not before.strip()
        or not after.strip()
    ):
        raise ValueError("Both drafts are required")
    if (
        not isinstance(locked, (list, tuple))
        or len(locked) > 100
        or any(not isinstance(v, str) or not v or v not in before for v in locked)
    ):
        raise ValueError("Provide up to 100 nonempty verbatim spans from the source")
    findings = []
    for label, pattern in (
        ("numbers_units", NUMBER),
        ("citations", CITES),
        ("equations_tables_quotes", FIXED),
        ("qualifiers", QUALIFIERS),
    ):
        left, right = tokens(pattern, before), tokens(pattern, after)
        if left != right:
            first = next(
                (
                    i
                    for i, (a, b) in enumerate(zip(left, right, strict=False))
                    if a != b
                ),
                min(len(left), len(right)),
            )
            findings.append(
                {
                    "category": label,
                    "index": first + 1,
                    "before_count": len(left),
                    "after_count": len(right),
                }
            )
    if any(before.count(span) != after.count(span) for span in locked):
        findings.append({"category": "protected_span"})
    return {
        "status": "hold" if findings else "semantic_review_required",
        "findings": findings,
        "semantic_equivalence": "unverified",
        "source_sha256": hashlib.sha256(before.encode()).hexdigest(),
        "candidate_sha256": hashlib.sha256(after.encode()).hexdigest(),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("draft", type=Path)
    parser.add_argument("--lock", action="append", default=[])
    args = parser.parse_args()
    report = compare(
        args.original.read_text(encoding="utf-8-sig"),
        args.draft.read_text(encoding="utf-8-sig"),
        args.lock,
    )
    print(json.dumps(report, indent=2))
    raise SystemExit(int(bool(report["findings"])))
