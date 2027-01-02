"""Compare batch top-K with an already frozen threshold, per review window."""

import argparse
import csv
import hashlib
import json
from decimal import Decimal, InvalidOperation
from io import StringIO
from pathlib import Path


def number(value):
    try:
        score = Decimal(value)
    except InvalidOperation as exc:
        raise ValueError("Expected a decimal score") from exc
    if not score.is_finite():
        raise ValueError("Non-finite score")
    return score


def policies(rows, k, threshold):
    # Stable two-pass ordering avoids rounding high precision scores by negation.
    ranked = sorted(sorted(rows, key=lambda x: x[0]), key=lambda x: x[1], reverse=True)
    positives = sum(r[2] for r in ranked)

    def counts(selected):
        n = len(selected)
        tp = sum(r[2] for r in selected)
        return {
            "reviews": n,
            "hits": tp,
            "false_positives": n - tp,
            "missed": positives - tp,
            "precision": tp / n if n else None,
            "recall": tp / positives if positives else None,
            "over_budget": max(n - k, 0),
        }

    top = ranked[:k]
    cutoff = top[-1][1]
    above = [r for r in top if r[1] > cutoff]
    tied = [r for r in ranked if r[1] == cutoff]
    slots = len(top) - len(above)
    fixed = sum(r[2] for r in above)
    possible = sum(r[2] for r in tied)
    zero = [r for r in ranked if r[1] == 0]
    return {
        "rows": len(rows),
        "positives": positives,
        "zero_scores": len(zero),
        "zero_score_positives": sum(r[2] for r in zero),
        "top_k": counts(top),
        "boundary": {
            "tie_size": len(tied),
            "slots": slots,
            "split_tie": slots < len(tied),
            "min_hits": fixed + max(0, slots - (len(tied) - possible)),
            "max_hits": fixed + min(slots, possible),
        },
        "threshold": counts([r for r in ranked if r[1] >= threshold]),
    }


def audit(path, k, threshold):
    if type(k) is not int or k <= 0:
        raise ValueError("Expected a positive integer budget")
    level = number(threshold)
    raw = path.read_bytes()
    stream = csv.reader(StringIO(raw.decode("utf-8-sig"), newline=""), strict=True)
    if next(stream, None) != ["window", "sample_id", "score", "label"]:
        raise ValueError("Expected window,sample_id,score,label")
    seen = set()
    windows: dict[str, list[tuple[str, Decimal, int]]] = {}
    for row in stream:
        if len(row) != 4 or not all(field.strip() for field in row):
            raise ValueError(f"Malformed row at line {stream.line_num}")
        window, key, score, label = (field.strip() for field in row)
        if key in seen or label not in {"0", "1"}:
            raise ValueError(
                f"Repeated ID or nonbinary label at line {stream.line_num}"
            )
        seen.add(key)
        windows.setdefault(window, []).append((key, number(score), int(label)))
    if not windows:
        raise ValueError("No observations")
    return {
        "sha256": hashlib.sha256(raw).hexdigest(),
        "k_per_window": k,
        "frozen_threshold_gte": str(level),
        "threshold_provenance": "unverified",
        "order": "score descending, sample_id lexical ascending",
        "windows": {key: policies(rows, k, level) for key, rows in windows.items()},
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--k", required=True, type=int)
    parser.add_argument("--threshold", required=True)
    args = parser.parse_args()
    print(
        json.dumps(audit(args.csv, args.k, args.threshold), indent=2, allow_nan=False)
    )
