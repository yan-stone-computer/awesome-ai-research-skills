"""Audit a single train/validation/test partition using independent group checks."""

import argparse
import csv
import hashlib
import json
from io import StringIO
from pathlib import Path


def audit(path):
    import duckdb
    import pandas as pd

    raw = path.read_bytes()
    stream = csv.reader(StringIO(raw.decode("utf-8-sig"), newline=""), strict=True)
    columns = ["sample_id", "group_id", "split"]
    if next(stream, None) != columns:
        raise ValueError("Expected sample_id,group_id,split")

    def records():
        for row in stream:
            if len(row) != 3 or not all(field.strip() for field in row):
                raise ValueError(f"Malformed row at line {stream.line_num}")
            yield [field.strip() for field in row]

    frame = pd.DataFrame.from_records(records(), columns=columns)
    parts = set(frame.split)
    if not {"train", "test"} <= parts <= {"train", "validation", "test"}:
        raise ValueError("Use train, optional validation, and test")
    duplicate = set(frame.loc[frame.sample_id.duplicated(), "sample_id"])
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
                "SELECT group_id FROM partition_data GROUP BY group_id HAVING count(DISTINCT split)>1"
            ).fetchall()
        }
    if (duplicate, leakage) != (sql_duplicates, sql_leaks):
        raise ValueError("Group checks disagree")
    return {
        "sha256": hashlib.sha256(raw).hexdigest(),
        "rows": len(frame),
        "split_sizes": frame.split.value_counts().to_dict(),
        "duplicate_samples": len(duplicate),
        "overlapping_groups": len(leakage),
        "status": "blocked" if duplicate or leakage else "no_id_overlap",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    report = audit(parser.parse_args().csv)
    print(json.dumps(report, indent=2))
    raise SystemExit(int(report["status"] == "blocked"))
