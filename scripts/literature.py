"""Offline citation triage and page location. Results never assert claim support."""

import argparse
import csv
import hashlib
import json
import re
import unicodedata
from collections import defaultdict
from io import BytesIO
from pathlib import Path


def normalize_doi(raw):
    return re.sub(
        r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", raw.strip(), flags=re.I
    ).lower()


def title_key(text):
    return " ".join(unicodedata.normalize("NFKC", text).casefold().split())


def triage(path):
    from rapidfuzz import fuzz, process

    groups: dict[str, list[str]] = defaultdict(list)
    records: dict[str, tuple[str, str]] = {}
    issues = []
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream, strict=True)
        if next(rows, None) != ["id", "title", "doi"]:
            raise ValueError("Expected id,title,doi")
        for row_id, original, raw in rows:
            key = row_id.strip()
            title = title_key(original)
            if not key or key in records or not title:
                raise ValueError("Missing title or missing/duplicate record ID")
            doi = normalize_doi(raw)
            if not re.fullmatch(r"10\.[0-9]{4,9}/\S+", doi):
                issues.append(
                    {"id": key, "reason": "check_doi" if raw.strip() else "missing_doi"}
                )
                doi = ""
            if doi:
                groups[doi].append(key)
            records[key] = (title, doi)
    if not records:
        raise ValueError("No bibliography rows")
    previous: dict[str, str] = {}
    pairs = []
    for key, (title, doi) in records.items():
        for _, score, other in process.extract(
            title, previous, scorer=fuzz.ratio, score_cutoff=90, limit=5
        ):
            prior = records[other][1]
            if not doi or doi != prior:
                pairs.append(
                    {
                        "ids": [other, key],
                        "similarity": round(score, 2),
                        "reason": "different_dois"
                        if doi and prior
                        else "check_versions",
                    }
                )
        previous[key] = title
    collisions = [
        {
            "doi": doi,
            "ids": ids,
            "title_conflict": len({records[i][0] for i in ids}) > 1,
        }
        for doi, ids in groups.items()
        if len(ids) > 1
    ]
    return {
        "records": len(records),
        "doi_groups": collisions,
        "similar_titles": pairs,
        "issues": issues,
        "action": "review" if issues or collisions or pairs else "no_flags",
        "identity": "unverified",
    }


def locate(path, page, quote):
    import pymupdf
    from pypdf import PdfReader

    def normalized(value):
        return " ".join(unicodedata.normalize("NFC", value).split())

    query = normalized(quote)
    if not query or page < 1:
        raise ValueError("Supply a nonempty quote and a one-based PDF page")
    raw = path.read_bytes()
    reader = PdfReader(BytesIO(raw))
    with pymupdf.open(stream=raw, filetype="pdf") as pdf:
        if len(reader.pages) != len(pdf) or page > len(pdf):
            raise ValueError("Invalid page or inconsistent page counts")
        texts = {
            "pymupdf": pdf[page - 1].get_text(),
            "pypdf": reader.pages[page - 1].extract_text(),
        }
    # A snippet starting with "9 runs" must not match "19 runs".
    left = r"(?<![\d.,+−-])" if query[0].isdigit() else ""
    right = r"(?!\d|[.,]\d)" if query[-1].isdigit() else ""
    pattern = re.compile(left + re.escape(query) + right)
    hits = {
        engine: len(pattern.findall(normalized(text))) for engine, text in texts.items()
    }
    status = "located" if all(n == 1 for n in hits.values()) else "inspect_page"
    return {
        "pdf_sha256": hashlib.sha256(raw).hexdigest(),
        "pdf_page": page,
        "hits": hits,
        "quote": query,
        "status": status,
        "claim_support": "unverified",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("triage").add_argument("csv", type=Path)
    page = commands.add_parser("locate")
    page.add_argument("pdf", type=Path)
    page.add_argument("--page", required=True, type=int)
    page.add_argument("--quote", required=True)
    args = parser.parse_args()
    report = (
        triage(args.csv)
        if args.command == "triage"
        else locate(args.pdf, args.page, args.quote)
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return int(
        report.get("action") == "review" or report.get("status") == "inspect_page"
    )


if __name__ == "__main__":
    raise SystemExit(main())
