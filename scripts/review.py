"""Run local Python checks on trusted research code. Never calls a model."""

import argparse
import hashlib
import importlib.metadata
import json
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

PROJECTS = {
    "ruff": "astral-sh/ruff",
    "mypy": "python/mypy",
    "pytest": "pytest-dev/pytest",
}


def snapshot(paths):
    files = set()
    for path in paths:
        if not path.exists():
            raise ValueError(f"Missing target: {path}")
        if path.is_dir():
            files.update(path.rglob("*.py"))
            files.update(path.rglob("*.pyi"))
        elif path.suffix in {".py", ".pyi"}:
            files.add(path)
        else:
            raise ValueError(f"Expected Python code: {path}")
    if not files:
        raise ValueError("No Python sources")
    if any(not p.resolve().is_relative_to(Path.cwd()) for p in files):
        raise ValueError("Source link points outside project")
    return {
        p.as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(files)
    }


def check(tool, args, timeout):
    command = [sys.executable, "-I", "-m", tool, *args]
    record: dict[str, object] = {
        "project": PROJECTS[tool],
        "command": command,
        "status": "error",
    }
    try:
        record["version"] = importlib.metadata.version(tool)
        run = subprocess.run(
            command,
            capture_output=True,
            check=False,
            timeout=timeout,
            encoding="utf-8",
            errors="replace",
        )
        record.update(
            exit_code=run.returncode,
            stdout=run.stdout,
            stderr=run.stderr,
            status="ok" if run.returncode == 0 else "failed",
        )
    except importlib.metadata.PackageNotFoundError:
        record.update(status="unavailable")
    except subprocess.TimeoutExpired:
        record.update(status="timeout")
    except OSError as exc:
        record.update(error=str(exc))
    return record


def audit(code, tests, timeout):
    targets = [*code, tests]
    before = snapshot(targets)
    checks = [
        check("ruff", ["check", "--no-fix", "--no-cache", *map(str, targets)], timeout),
        check("mypy", ["--check-untyped-defs", *map(str, code)], timeout),
    ]
    with tempfile.TemporaryDirectory() as tmp:
        xml = Path(tmp) / "results.xml"
        test = check("pytest", ["-q", "-ra", f"--junitxml={xml}", str(tests)], timeout)
        checks.append(test)
        if test["status"] == "ok":
            try:
                cases = list(ET.parse(xml).iter("testcase"))
                test["executed"] = sum(
                    len(case) == 0
                    or all(
                        c.tag in {"properties", "system-out", "system-err"}
                        for c in case
                    )
                    for case in cases
                )
                if not test["executed"] or test["executed"] != len(cases):
                    test["status"] = "incomplete"
            except (OSError, ET.ParseError):
                test["status"] = "incomplete"
    try:
        unchanged = before == snapshot(targets)
    except (ValueError, OSError):
        unchanged = False
    ok = unchanged and all(item["status"] == "ok" for item in checks)
    return {
        "completed": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "files": before,
        "unchanged": unchanged,
        "checks": checks,
        "local_checks_ok": ok,
        "scientific_review": "pending",
        "ai_review": "pending",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("code", nargs="+", type=Path)
    parser.add_argument("--tests", required=True, type=Path)
    parser.add_argument("--timeout", default=300, type=int)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    if args.timeout < 1:
        parser.error("timeout must be positive")
    for p in [*args.code, args.tests]:
        if not p.resolve().is_relative_to(Path.cwd()) or str(p).startswith(("-", "@")):
            parser.error("Use project-local paths without an option prefix")
    if args.output.exists():
        parser.error("Choose a new report path for this run")
    try:
        report = audit(args.code, args.tests, args.timeout)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8") as stream:
        json.dump(report, stream, indent=2, ensure_ascii=False)
    for result in report["checks"]:
        print(result["project"], result["status"])
    print("AI and scientific reviews pending.", args.output)
    return 0 if report["local_checks_ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
