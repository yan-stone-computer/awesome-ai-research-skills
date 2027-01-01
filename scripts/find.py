"""Query the offline discovery snapshot without loading it into the model."""

import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("term", nargs="?", default="")
    parser.add_argument(
        "--stage",
        choices=[
            "literature",
            "experiments",
            "analysis",
            "writing",
            "review",
            "research",
            "seed",
        ],
    )
    parser.add_argument("--limit", type=int, default=12)
    args = parser.parse_args()
    data = json.loads(
        (Path(__file__).resolve().parents[1] / "catalog/github.json").read_text(
            encoding="utf-8"
        )
    )
    matches = [
        p
        for p in data["projects"]
        if args.term.casefold() in p["repo"].casefold()
        and (not args.stage or args.stage in p["stages"])
    ]
    print(
        data["completed"], len(matches), "candidates. Check fit and license before use."
    )
    for p in matches[: max(0, args.limit)]:
        print(p["stars"], p["license"] or "UNKNOWN", "https://github.com/" + p["repo"])


if __name__ == "__main__":
    main()
