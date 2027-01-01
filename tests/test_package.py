import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_installation_metadata():
    plugin = json.loads(
        (ROOT / ".codex-plugin/plugin.json").read_text(encoding="utf-8")
    )
    market = json.loads(
        (ROOT / ".agents/plugins/marketplace.json").read_text(encoding="utf-8")
    )
    entry = market["plugins"][0]
    assert (ROOT / entry["source"]["path"]).resolve() == ROOT
    assert plugin["name"] == entry["name"] == market["name"]
    assert (ROOT / plugin["interface"]["logo"]).is_file()
    paths = sorted((ROOT / plugin["skills"]).glob("*/SKILL.md"))
    assert len(paths) == 15
    for path in [ROOT / "SKILL.md", *paths]:
        name = path.parent.name if path.parent != ROOT else plugin["name"]
        text = path.read_text(encoding="utf-8")
        assert yaml.safe_load(text.split("---", 2)[1])["name"] == name
        ui = yaml.safe_load(
            (path.parent / "agents/openai.yaml").read_text(encoding="utf-8")
        )
        assert "$" + name in ui["interface"]["default_prompt"]
        if name != "research-code-review":
            assert "research-code-review/SKILL.md" in text


def test_internal_links():
    for path in [
        ROOT / "README.md",
        ROOT / "SKILL.md",
        *ROOT.glob("skills/*/SKILL.md"),
        *ROOT.glob("references/*.md"),
    ]:
        for target in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            if "://" not in target and not target.startswith("#"):
                assert (path.parent / target.split("#")[0]).exists(), (path, target)
