"""Audit a single train/validation/test partition using independent group checks."""

import argparse
import csv
import hashlib
import json
from io import StringIO
from itertools import combinations
from pathlib import Path


def audit(path):
    import duckdb
    import pandas as pd

    raw = path.read_bytes()
    stream = csv.reader(StringIO(raw.decode("utf-8-sig"), newline=""), strict=True)
    original = ["sample_id", "group_id", "split"]
    columns = next(stream, [])
    if columns not in (
        original,
        original + ["row_key", "event_time"],
        ["sample_id", "split", "row_key", "event_time"],
    ):
        raise ValueError(
            "Expected sample_id,group_id,split or sample_id,[group_id,]split,row_key,event_time"
        )

    def records():
        for row in stream:
            if len(row) != len(columns) or not all(field.strip() for field in row):
                raise ValueError(f"Malformed row at line {stream.line_num}")
            yield [field.strip() for field in row]

    frame = pd.DataFrame.from_records(records(), columns=columns)
    parts = set(frame.split)
    if not {"train", "test"} <= parts <= {"train", "validation", "test"}:
        raise ValueError("Use train, optional validation, and test")
    duplicate = set(frame.loc[frame.sample_id.duplicated(), "sample_id"])
    has_groups = "group_id" in columns
    if not has_groups:
        # No entity data. Avoid assigning synthetic entities or claiming clearance.
        frame["group_id"] = None
    count = frame.groupby("group_id").split.nunique()
    leakage = set(count[count > 1].index)
    with duckdb.connect(":memory:", config={"enable_external_access": "false"}) as db:
        db.register("partition_data", frame)
        sql_duplicates = {
            r[0]
            for r in db.execute(
                "SELECT sample_id FROM partition_data GROUP BY sample_id HAVING count(*)>1"
            ).fetchall()
        }
        sql_leaks = {
            r[0]
            for r in db.execute(
                "SELECT group_id FROM partition_data WHERE group_id IS NOT NULL GROUP BY group_id HAVING count(DISTINCT split)>1"
            ).fetchall()
        }
    if (duplicate, leakage) != (sql_duplicates, sql_leaks):
        raise ValueError("Group checks disagree")
    detail: dict[str, object] = {}
    flags = []
    if "row_key" in columns:
        names = [p for p in ("train", "validation", "test") if p in parts]
        groups = {p: frame[frame.split == p] for p in names}
        keys = {p: set(g.row_key) for p, g in groups.items()}
        spans = {}
        for name, group in groups.items():
            times = [int(x) for x in group.event_time]
            spans[name] = (min(times), max(times))
        overlap = {
            f"{a}__{b}": len(keys[a] & keys[b]) for a, b in combinations(names, 2)
        }
        if any(overlap.values()):
            flags.append("shared_row_keys")
        if any(spans[a][1] >= spans[b][0] for a, b in combinations(names, 2)):
            flags.append("time_order_or_tie")
        detail = {
            "extra_rows_within_split": {
                p: len(groups[p]) - len(keys[p]) for p in names
            },
            "common_distinct_keys": overlap,
            "time_ranges": spans,
            "review_flags": flags,
        }
    status = "no_id_overlap" if has_groups else "entity_unverified"
    if flags:
        status = "review_required"
    return {
        **detail,
        "sha256": hashlib.sha256(raw).hexdigest(),
        "rows": len(frame),
        "split_sizes": frame.split.value_counts().to_dict(),
        "duplicate_samples": len(duplicate),
        "overlapping_groups": len(leakage) if has_groups else None,
        "status": "blocked" if duplicate or leakage else status,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    report = audit(parser.parse_args().csv)
    print(json.dumps(report, indent=2))
    raise SystemExit(int(report["status"] in {"blocked", "review_required"}))
