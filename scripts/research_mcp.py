"""Read-only MCP stdio adapter for the installed research skill, Python 3.10+."""

import json
import sys
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from . import edit_guard, find
else:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import edit_guard
    import find

ROOT = Path(__file__).resolve().parents[1]
GALLERY = json.loads((ROOT / "assets/gallery/index.json").read_text(encoding="utf-8"))
REV = "53fbfa2c566bcf577fc7944184709a0f8b798e71"
KINDS = sorted({r[1] for r in GALLERY})
VERSIONS = ("2024-11-05", "2025-03-26", "2025-06-18", "2025-11-25")
LIMIT = {"type": "integer", "minimum": 1, "maximum": 20, "default": 5}
DRAFT = {"type": "string", "minLength": 1, "maxLength": 24000}
ROUTES = {
    "data": "sources/nature/skills/nature-figure/SKILL.md",
    "ml": "sources/ai-research/AI-Research-SKILLs/20-ml-paper-writing/academic-plotting/SKILL.md",
    "layout": "sources/supervisor/skills/figure-designer/SKILL.md",
    "drawio": "sources/supervisor/skills/drawio-reconstruction/SKILL.md",
    "visio": "sources/visio/rebuild-guidelines.md",
    "svg": "sources/aris/skills-codex/figure-spec/SKILL.md",
    "story": "sources/paperspine/paper-figure/SKILL.md",
    "vision": "sources/academic-figure-generator/repo/academic-figure-prompt/SKILL.md",
    "vision_pastel": "sources/academic-figure-generator/repo/academic-figure-prompt-pastel/SKILL.md",
}


def tool(name, description, properties, *required):
    return {
        "name": name,
        "description": description,
        "inputSchema": {
            "type": "object",
            "properties": properties,
            "additionalProperties": False,
            "required": list(required),
        },
        "annotations": {"readOnlyHint": True, "openWorldHint": False},
    }


TOOLS = [
    tool(
        "check_revision",
        "Compare drafts locally. Always verify meaning separately.",
        {
            "before": DRAFT,
            "after": DRAFT,
            "locked": {"type": "array", "maxItems": 100, "items": DRAFT},
        },
        "before",
        "after",
    ),
    tool(
        "figure_references",
        "Find pinned AgentFigureGallery previews. Verify chart type visually.",
        {"kind": {"type": "string", "enum": KINDS}, "limit": LIMIT},
        "kind",
    ),
    tool(
        "figure_skill",
        "Locate an existing drawing skill relative to the plugin root.",
        {"task": {"type": "string", "enum": sorted(ROUTES)}},
        "task",
    ),
    tool(
        "find_projects",
        "Search offline research projects and separate tested tools from leads.",
        {
            "term": {"type": "string", "maxLength": 100},
            "tested": {"type": "boolean"},
            "limit": LIMIT,
        },
    ),
]


def references(kind, limit=5):
    rows = sorted(
        (r for r in GALLERY if r[1] == kind),
        key=lambda r: -(r[3] if r[3] is not None else -1),
    )
    result = []
    for uid, tag, repo, score in rows[:limit]:
        ext = "jpg" if uid == "LINE-91B324FC68" else "png"
        result.append(
            {
                "id": uid,
                "source": repo,
                "gallery_score": score,
                "preview": f"https://github.com/Dsadd4/AgentFigureGallery/blob/{REV}/assets/packs/minimal/previews/{tag}/{uid}.{ext}",
            }
        )
    return result


def call(name, args):
    schema = next((t["inputSchema"] for t in TOOLS if t["name"] == name), None)
    if (
        not schema
        or not isinstance(args, dict)
        or args.keys() - schema["properties"].keys()
        or not set(schema["required"]) <= args.keys()
    ):
        raise ValueError
    for key, value in args.items():
        rule = schema["properties"][key]
        if (
            type(value)
            is not {"integer": int, "string": str, "boolean": bool, "array": list}[
                rule["type"]
            ]
        ):
            raise ValueError
        if isinstance(value, str) and not rule.get("minLength", 0) <= len(
            value
        ) <= rule.get("maxLength", 24000):
            raise ValueError
        if "enum" in rule and value not in rule["enum"]:
            raise ValueError
    limit = args.get("limit", 5)
    if not 1 <= limit <= 20:
        raise ValueError
    if name == "check_revision":
        return edit_guard.compare(**args)
    if name == "figure_references":
        return references(**args)
    if name == "figure_skill":
        path = ROUTES[args["task"]]
        result = {
            "guide": path,
            "available": (ROOT / path).is_file(),
            "review": "skills/academic-figures/SKILL.md",
        }
        if args["task"] == "svg":
            result["renderer"] = "sources/figure-spec/figure_renderer.py"
        return result
    data = json.loads((ROOT / "catalog/github.json").read_text(encoding="utf-8"))
    tested = json.loads((ROOT / "catalog/tested.json").read_text(encoding="utf-8"))
    hits = find.select(
        data["projects"],
        tested,
        args.get("term", ""),
        only_tested=args.get("tested", False),
    )
    return [
        {"repo": p["repo"], "stars": p["stars"], "proof": tested.get(p["repo"])}
        for p in hits[:limit]
    ]


def dispatch(req):
    reply = {"jsonrpc": "2.0", "id": None}
    if (
        not isinstance(req, dict)
        or req.get("jsonrpc") != "2.0"
        or not isinstance(req.get("method"), str)
    ):
        return {**reply, "error": {"code": -32600, "message": "Invalid request"}}
    if "id" not in req:
        return None
    reply["id"] = req["id"]
    method = req["method"]
    params = req.get("params", {})
    if not isinstance(params, dict):
        return {**reply, "error": {"code": -32602, "message": "Invalid params"}}
    if method == "initialize":
        version = params.get("protocolVersion")
        result = {
            "protocolVersion": version if version in VERSIONS else VERSIONS[-1],
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": {"name": "research-studio", "version": "3.2.0"},
        }
    elif method == "ping":
        result = {}
    elif method == "tools/list":
        result = {"tools": TOOLS}
    elif method == "tools/call":
        try:
            data = call(params.get("name"), params.get("arguments", {}))
            result = {
                "content": [
                    {"type": "text", "text": json.dumps(data, ensure_ascii=False)}
                ]
            }
        except (ValueError, TypeError, OSError):
            result = {
                "isError": True,
                "content": [
                    {
                        "type": "text",
                        "text": "Check tool name, input schema, locked spans and installed assets.",
                    }
                ],
            }
    else:
        return {**reply, "error": {"code": -32601, "message": "Method not found"}}
    return {**reply, "result": result}


def serve():
    stream = sys.stdin.buffer
    while line := stream.readline(512001):
        try:
            if len(line) > 512000:
                while line and not line.endswith(b"\n"):
                    line = stream.readline(512001)
                raise ValueError
            reply = dispatch(json.loads(line.decode("utf-8")))
        except (ValueError, RecursionError):
            reply = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32700, "message": "Parse error"},
            }
        if reply is not None:
            print(json.dumps(reply), flush=True)


if __name__ == "__main__":
    serve()
