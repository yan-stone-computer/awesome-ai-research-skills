"""Check local evidence anchors and list claims affected by stale or missing files."""

import argparse
import hashlib
import json
import re
from pathlib import Path


def digest(path):
    hasher = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            hasher.update(block)
    return hasher.hexdigest()


def audit(ledger):
    root = ledger.resolve().parent
    issues = []
    hashes: dict[Path, str] = {}
    seen = set()
    claims = set()
    for number, line in enumerate(
        ledger.read_text(encoding="utf-8-sig").splitlines(), 1
    ):
        if not line.strip():
            continue
        row = json.loads(line)
        fields = ("claim_id", "artifact", "sha256", "locator", "status", "kind")
        if not isinstance(row, dict) or any(
            not isinstance(row.get(k), str) or not row[k].strip() for k in fields
        ):
            raise ValueError(f"Row {number}: required strings {fields}")
        claim = row["claim_id"].strip()
        claims.add(claim)
        rel = Path(row["artifact"])
        if rel.is_absolute() or rel.drive or ".." in rel.parts:
            raise ValueError(f"Row {number}: local project files only")
        path = (root / rel).resolve()
        if not path.is_relative_to(root):
            raise ValueError(f"Row {number}: outside ledger directory")
        key = (claim, path, row["locator"].strip())
        if key in seen:
            raise ValueError(f"Row {number}: duplicate anchor")
        seen.add(key)
        flags = []
        if not re.fullmatch("[a-fA-F0-9]{64}", row["sha256"]):
            raise ValueError(f"Row {number}: invalid sha256")
        if row["kind"] not in {"source", "computed"}:
            raise ValueError(f"Row {number}: invalid kind")
        if row["status"] not in {
            "VERIFIED",
            "PARTIAL",
            "UNVERIFIED",
            "CONTRADICTED",
            "USER_ASSERTED",
        }:
            raise ValueError(f"Row {number}: unknown evidence status")
        if row["status"] != "VERIFIED":
            flags.append(row["status"])
        if row["kind"] == "computed" and row.get("code_review") != "PASS":
            flags.append("code_review_pending")
        if not path.is_file():
            flags.append("missing")
        else:
            if path not in hashes:
                hashes[path] = digest(path)
            if hashes[path] != row["sha256"].lower():
                flags.append("changed")
        if flags:
            issues.append({"line": number, "claim_id": claim, "flags": flags})
    if not claims:
        raise ValueError("No evidence anchors")
    return {
        "claims": len(claims),
        "anchors": len(seen),
        "issues": issues,
        "recheck": sorted({issue["claim_id"] for issue in issues}),
        "semantic_review": "not_performed",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path)
    report = audit(parser.parse_args().ledger)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    raise SystemExit(int(bool(report["issues"])))
