"""Find research tools offline. Show tested integrations before unreviewed leads."""

import argparse
import json
from pathlib import Path

CATALOG = Path(__file__).resolve().parents[1] / "catalog"


def select(projects, tested, term="", stage=None, only_tested=False):
    key = term.casefold()
    results = []
    for item in projects:
        name = item["repo"]
        proof = tested.get(name)
        if only_tested and not proof:
            continue
        if stage and stage not in item["stages"] and not (proof and proof[0] == stage):
            continue
        words = [name, *item["stages"], *item.get("topics", []), *(proof or [])]
        if not any(key in word.casefold() for word in words):
            continue
        results.append(item)
    return sorted(
        results,
        key=lambda p: (p["repo"] not in tested, "seed" not in p["stages"], -p["stars"]),
    )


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
            "linked",
        ],
    )
    parser.add_argument("--tested", action="store_true")
    parser.add_argument("--limit", type=int, default=12)
    args = parser.parse_args()
    data = json.loads((CATALOG / "github.json").read_text(encoding="utf-8"))
    tested = json.loads((CATALOG / "tested.json").read_text(encoding="utf-8"))
    matches = select(data["projects"], tested, args.term, args.stage, args.tested)
    print(
        data["completed"], len(matches), "matches. Verify fit and licenses before use."
    )
    for p in matches[: max(0, args.limit)]:
        name = p["repo"]
        license_label = (
            p["license"]
            if p["license"] not in {None, "NOASSERTION"}
            else "CHECK_LICENSE"
        )
        print(p["stars"], license_label, "https://github.com/" + name)
        if name in tested:
            print("  tested:", *tested[name][1:])
        else:
            print("  candidate:", ", ".join(p["stages"]))


if __name__ == "__main__":
    main()
