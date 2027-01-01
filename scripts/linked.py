"""Resolve project links from curated reading lists in bounded GitHub API batches."""

import json
import re
import subprocess
import time
from pathlib import Path

INDEX = Path(__file__).resolve().parents[1] / "catalog" / "linked.json"


def fetch(names):
    fields = []
    for index, repo in enumerate(names):
        if not re.fullmatch(r"[a-zA-Z0-9-]+/[a-zA-Z0-9_.-]+", repo):
            raise ValueError(f"Invalid owner/repo: {repo}")
        owner, name = repo.split("/")
        fields.append(
            f'r{index}:repository(owner:"{owner}",name:"{name}")'
            + "{ databaseId nameWithOwner stargazerCount isArchived isDisabled "
            "isFork isPrivate pushedAt licenseInfo { spdxId } }"
        )
    body = json.dumps({"query": "query {" + "\n".join(fields) + "}"})
    for attempt in range(4):
        proc = subprocess.run(
            ["gh", "api", "graphql", "--input", "-"],
            input=body,
            check=False,
            capture_output=True,
            encoding="utf-8",
            timeout=90,
        )
        if proc.stdout.startswith("{"):
            data = json.loads(proc.stdout)
            if data.get("data") and all(
                e.get("type") == "NOT_FOUND" for e in data.get("errors", [])
            ):
                return [data["data"][f"r{i}"] for i in range(len(names))]
        if attempt == 3:
            raise RuntimeError(proc.stderr[:250] or "Incomplete repository metadata")
        time.sleep(3 * (attempt + 1))
    raise RuntimeError("No response")


def resolve(cache=None):
    names = json.loads(INDEX.read_text(encoding="utf-8"))["repositories"]
    for offset in range(0, len(names), 30):
        batch = names[offset : offset + 30]
        file = cache and cache / f"linked-{offset}.json"
        cached = (
            json.loads(file.read_text(encoding="utf-8"))
            if file and file.exists()
            else {}
        )
        if list(cached) == batch:
            values = list(cached.values())
        else:
            values = fetch(batch)
            if file:
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text(
                    json.dumps(dict(zip(batch, values, strict=True))), encoding="utf-8"
                )
        for item in values:
            if not item or item["isPrivate"] or not item["databaseId"]:
                continue
            yield {
                "id": item["databaseId"],
                "full_name": item["nameWithOwner"],
                "stargazers_count": item["stargazerCount"],
                "private": item["isPrivate"],
                "archived": item["isArchived"],
                "fork": item["isFork"],
                "disabled": item["isDisabled"],
                "license": {"spdx_id": (item["licenseInfo"] or {}).get("spdxId")},
                "pushed_at": item["pushedAt"],
            }
