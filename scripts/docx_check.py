"""Inspect DOCX structure locally. Pagination and rendered appearance remain unverified."""

import argparse
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
M = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"


def instructions(root):
    # Complex field instructions can span runs and contain other fields.
    fields = [f.get(W + "instr", "") for f in root.iter(W + "fldSimple")]
    stack: list[list[str]] = []
    errors = 0
    for element in root.iter():
        if element.tag == W + "instrText" and stack:
            stack[-1].append(element.text or "")
        if element.tag != W + "fldChar":
            continue
        event = element.get(W + "fldCharType")
        if event == "begin":
            stack.append([])
        elif event == "end":
            if stack:
                fields.append("".join(stack.pop()))
            else:
                errors += 1
    return fields, errors + len(stack)


def inspect(path, require_toc=False, forbidden=()):
    if any(not term.strip() for term in forbidden):
        raise ValueError("Empty search term")
    raw = path.read_bytes()
    with ZipFile(BytesIO(raw)) as archive:
        parts = [
            n
            for n in archive.namelist()
            if re.fullmatch(
                r"word/(document|header\d*|footer\d*|footnotes|endnotes|comments)\.xml",
                n,
            )
        ]
        if "word/document.xml" not in parts or len(set(parts)) != len(parts):
            raise ValueError("Missing or ambiguous document parts")
        if sum(archive.getinfo(n).file_size for n in parts) > 64 * 1024 * 1024:
            raise ValueError("Document XML too large for this check")
        trees = {n: ET.fromstring(archive.read(n)) for n in parts}
    main = trees["word/document.xml"]
    if main.tag != W + "document" or main.find(W + "body") is None:
        raise ValueError("Unsupported WordprocessingML document")
    fields, errors = instructions(main)
    toc = sum(bool(re.match(r"^\s*TOC\b", s, re.I)) for s in fields)
    targets = []
    for code in fields:
        if re.match(r"^\s*PAGEREF\b", code, re.I):
            match = re.match(r'^\s*PAGEREF\s+(?:"([^"]+)"|([^\s\\]+))', code, re.I)
            if match:
                targets.append(match.group(1) or match.group(2))
            else:
                errors += 1
    starts = list(main.iter(W + "bookmarkStart"))
    open_ids = set()
    reversed_pair = False
    for node in main.iter():
        if node.tag == W + "bookmarkStart":
            open_ids.add(node.get(W + "id"))
        elif node.tag == W + "bookmarkEnd":
            key = node.get(W + "id")
            if key not in open_ids:
                reversed_pair = True
            open_ids.discard(key)
    names = Counter(b.get(W + "name") for b in starts)
    start_ids = Counter(b.get(W + "id") for b in starts)
    ends = Counter(b.get(W + "id") for b in main.iter(W + "bookmarkEnd"))
    broken = sum(names[t] != 1 for t in targets)
    issues = []
    if require_toc and not toc:
        issues.append("toc_field_missing")
    if broken:
        issues.append("pageref_target_missing_or_ambiguous")
    if (
        reversed_pair
        or start_ids != ends
        or None in start_ids
        or None in names
        or "" in names
        or "" in start_ids
        or any(n > 1 for n in start_ids.values())
    ):
        issues.append("bookmark_pairing")
    if errors:
        issues.append("invalid_fields")
    hits = []
    for part, root in trees.items():
        for i, p in enumerate(root.iter(W + "p"), 1):
            value = "".join(t.text or "" for t in p.iter(W + "t"))
            for j, term in enumerate(forbidden, 1):
                if term in value:
                    hits.append({"part": part, "paragraph": i, "term_index": j})
    if hits:
        issues.append("stale_text")
    pages = []
    for section in main.iter(W + "sectPr"):
        item = section.find(W + "pgNumType")
        pages.append(
            {
                key: item.get(W + key) if item is not None else None
                for key in ("fmt", "start")
            }
        )
    return {
        "sha256": hashlib.sha256(raw).hexdigest(),
        "toc_fields": toc,
        "pageref_fields": len(targets),
        "bad_targets": broken,
        "section_numbering": pages,
        "drawing_objects": sum(1 for _ in main.iter(W + "drawing")),
        "tables": sum(1 for _ in main.iter(W + "tbl")),
        "math_objects": sum(1 for _ in main.iter(M + "oMath")),
        "issues": issues,
        "stale_locations": hits,
        "render_review": "required",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("docx", type=Path)
    parser.add_argument("--require-toc", action="store_true")
    parser.add_argument("--forbid", action="append", default=[])
    args = parser.parse_args()
    report = inspect(args.docx, args.require_toc, args.forbid)
    print(json.dumps(report, indent=2))
    raise SystemExit(int(bool(report["issues"])))
