"""Cross-check mean candidate minus baseline for paired, equally weighted runs."""

import argparse
import csv
import json
import math
import statistics
from pathlib import Path


def paired(path):
    import numpy as np
    import pandas as pd
    from scipy import stats

    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        if next(reader, None) != ["run_id", "baseline", "candidate"]:
            raise ValueError("Expected run_id,baseline,candidate")
        ids = set()
        diffs = []
        for raw_id, baseline, candidate in reader:
            key = raw_id.strip()
            if not key or key in ids:
                raise ValueError(f"Missing or duplicate run_id: {key}")
            ids.add(key)
            delta = float(candidate) - float(baseline)
            if not math.isfinite(delta):
                raise ValueError("Non-finite observation or delta")
            diffs.append(delta)
    if len(ids) < 2:
        raise ValueError("At least two pairs required")
    frame = pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    delta_arr = frame.candidate.to_numpy(dtype=float) - frame.baseline.to_numpy(
        dtype=float
    )
    if not np.array_equal(delta_arr, diffs):
        raise ValueError("Readers disagree on paired differences")
    mean = statistics.mean(diffs)
    sem = statistics.stdev(diffs) / math.sqrt(len(ids))
    for reference, estimate in [
        (mean, np.mean(delta_arr)),
        (sem, stats.sem(delta_arr)),
    ]:
        if not math.isclose(reference, float(estimate), rel_tol=1e-10, abs_tol=1e-12):
            raise ValueError("Independent summaries disagree")
    return {"pairs": len(ids), "mean_candidate_minus_baseline": mean, "sample_sem": sem}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    args = parser.parse_args()
    print(json.dumps(paired(args.csv), allow_nan=False))
