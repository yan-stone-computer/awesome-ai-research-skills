import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from scripts import edit_guard
from scripts import research_mcp as studio

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize(
    ("before", "after"),
    [
        ("差值为 −0.2 kg时", "差值为 −0.2 mg时"),
        ("p <= 0.05", "p < 0.05"),
        ("下降 1.0%", "下降 1%"),
        ("15℃", "15°C"),
        ("图[3]中的 A", "图[4]中的 A"),
        (r"\cite{one}", r"\cite{other}"),
        ("并未观察到相关", "观察到因果"),
        ("may increase", "increase"),
        ("| Control | A |", "| Control | B |"),
        ("“保留”", "“改写”"),
        ("$x+y$", "$x-y$"),
        ("1.2e-3", "1.2e3"),
        ("0.2 ± 0.1", "0.2 + 0.1"),
    ],
)
def test_drift(before, after):
    assert edit_guard.compare(before, after)["status"] == "hold"


def test_semantic_review():
    a, b = "甲 4，乙 5", "乙 4，甲 5"
    assert edit_guard.compare(a, b)["semantic_equivalence"] == "unverified"
    assert edit_guard.compare(a, b, ["甲 4"])["status"] == "hold"
    with pytest.raises(ValueError):
        edit_guard.compare(a, b, ["丙"])
    drafts = [
        (ROOT / "examples" / p).read_text(encoding="utf8")
        for p in ("before.txt", "after.txt")
    ]
    assert edit_guard.compare(*drafts)["status"] == "semantic_review_required"


def test_existing_skills_and_gallery():
    for task in studio.ROUTES:
        assert studio.call("figure_skill", {"task": task})["available"]
    assert len({r[0] for r in studio.GALLERY}) == len(studio.GALLERY) == 284
    for kind in studio.KINDS:
        assert studio.call("figure_references", {"kind": kind})[0][
            "preview"
        ].startswith("https://github.com/Dsadd4/")
    assert studio.call("find_projects", {"tested": True, "limit": 1})[0]["proof"]
    for args in (
        {"kind": "line_chart", "limit": True},
        {"kind": "../"},
        {"kind": "line_chart", "url": "file:///"},
    ):
        with pytest.raises(ValueError):
            studio.call("figure_references", args)


def test_manifest_stdio():
    plugin = json.loads((ROOT / ".codex-plugin/plugin.json").read_text(encoding="utf8"))
    server = json.loads((ROOT / plugin["mcpServers"]).read_text(encoding="utf8"))[
        "mcpServers"
    ]["research-studio"]
    assert server["command"] == "python"

    def request(i, method, **params):
        return json.dumps(
            {"jsonrpc": "2.0", "id": i, "method": method, "params": params}
        )

    lines = [
        request(1, "initialize", protocolVersion="2025-06-18"),
        '{"jsonrpc":"2.0","method":"notifications/initialized"}',
        request(2, "tools/list"),
        request(
            3,
            "tools/call",
            name="check_revision",
            arguments={"before": "1人", "after": "2人"},
        ),
        request(4, "tools/call", name="figure_skill", arguments={"task": "visio"}),
        request(
            5, "tools/call", name="figure_references", arguments={"kind": "line_chart"}
        ),
        request(
            6,
            "tools/call",
            name="find_projects",
            arguments={"term": "ruff", "tested": True},
        ),
        request(7, "tools/call", name="check_revision", arguments={"before": []}),
        "bad json",
        request(8, "ping"),
    ]
    out = subprocess.run(
        [sys.executable, *server["args"]],
        cwd=ROOT / server["cwd"],
        input="\n".join(lines) + "\n",
        capture_output=True,
        text=True,
        encoding="utf8",
        check=True,
        timeout=30,
    )
    replies = [json.loads(line) for line in out.stdout.splitlines()]
    assert [r["id"] for r in replies] == [1, 2, 3, 4, 5, 6, 7, None, 8]
    assert replies[0]["result"]["serverInfo"]["version"] == plugin["version"]
    assert len(replies[1]["result"]["tools"]) == 4
    results = [json.loads(r["result"]["content"][0]["text"]) for r in replies[2:6]]
    assert results[0]["status"] == "hold" and results[1]["available"]
    assert results[2][0]["preview"] and results[3][0]["proof"]
    assert replies[6]["result"]["isError"] and replies[7]["error"]["code"] == -32700


def test_aris_workflow(tmp_path):
    output = tmp_path / "workflow.svg"
    renderer = studio.call("figure_skill", {"task": "svg"})["renderer"]
    cmd = [
        sys.executable,
        "-X",
        "utf8",
        "-I",
        "-B",
        "-S",
        renderer,
        "render",
        "examples/workflow.json",
        "--output",
        str(output),
    ]
    subprocess.run(cmd, cwd=ROOT, check=True, timeout=20)
    svg = ET.parse(output).getroot()
    assert "实验复现" in "".join(svg.itertext())
    assert output.read_text(encoding="utf8") == (
        ROOT / "assets/workflow.svg"
    ).read_text(encoding="utf8")
    assert subprocess.run(cmd, cwd=ROOT, check=False, timeout=20).returncode != 0


def test_ellipse_endpoint():
    import runpy

    aris = runpy.run_path(str(ROOT / "sources/figure-spec/figure_renderer.py"))
    x, y = aris["clip_to_shape"](0, 0, 100, 100, 80, 40, "ellipse")
    assert x == pytest.approx(y)
    assert (x / 40) ** 2 + (y / 20) ** 2 == pytest.approx(1)


def test_paper_example():
    import csv
    from statistics import mean

    with (ROOT / "examples/paired.csv").open(encoding="utf8") as stream:
        records = list(csv.DictReader(stream))
    assert [r["run_id"] for r in records] == list("ABCDE")
    base = [int(r["baseline"]) for r in records]
    trial = [int(r["candidate"]) for r in records]
    assert [v - b for v, b in zip(trial, base, strict=True)] == [-2, -3, 1, -2, -3]
    assert mean(base) == 20.2 and mean(trial) == 18.4
    for name in ["cover", "results", "editing", "table", "workflow"]:
        ET.parse(ROOT / "assets" / f"{name}.svg")
    editing = (ROOT / "assets/editing.svg").read_text(encoding="utf8")
    for name in ("before", "after"):
        draft = (ROOT / "examples" / f"{name}.txt").read_text(encoding="utf8").strip()
        assert draft in editing
        assert edit_guard.compare(draft, draft.replace("未", ""))["status"] == "hold"
