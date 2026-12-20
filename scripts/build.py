#!/usr/bin/env python3
"""Check each released plugin and build its upload files in dist/.

For a plugin <name>:
  <name>-claude.plugin  Claude (upload for testing; the directory reads the GitHub repo)
  <name>-chatgpt.zip    ChatGPT (upload in the OpenAI Plugins dashboard)

Both carry the same skills, from plugins/<name>/skills. The MCP server is keyed <name>
in plugins/<name>/.mcp.json and chatgpt/<name>/mcp.json.
"""
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
# Plugins to check and build. The guest plugin, plugins/omee, is a draft and is not built yet.
RELEASED = ["omee-host"]


def check_plugin(name):
    """Return the errors for one plugin, and its ChatGPT review block."""
    plugin, chatgpt = ROOT / "plugins" / name, ROOT / "chatgpt" / name
    claude = json.loads((plugin / ".claude-plugin/plugin.json").read_text())
    openai = json.loads((chatgpt / "plugin.json").read_text())
    ext = openai["extensions"]["com.openai"]
    ui, review = ext["interface"], ext["review"]
    servers = [json.loads(p.read_text())["mcpServers"] for p in (plugin / ".mcp.json", chatgpt / "mcp.json")]

    errors = []

    def check(ok, message):
        if not ok:
            errors.append(f"{name}: {message}")

    check(claude["name"] == name and openai["name"] == name, "both plugin.json names must match the folder name")
    check(claude["version"] == openai["version"], "the two plugin.json versions differ")
    check("icon" in claude and (plugin / claude["icon"]).is_file(), "the Claude plugin.json needs an icon that exists, e.g. ./assets/logo.png")
    check(all(list(s) == [name] for s in servers), f"each MCP config must have one server, keyed {name}")
    # ChatGPT signs in from tool calls, so its package uses the server's ChatGPT endpoint: <claude url>/openai
    claude_url, chatgpt_url = (s.get(name, {}).get("url") for s in servers)
    check(chatgpt_url == f"{claude_url}/openai", "chatgpt/<name>/mcp.json must use the Claude server URL + /openai")
    for field, limit in (("displayName", 30), ("shortDescription", 30), ("longDescription", 4000)):
        check(0 < len(ui[field]) <= limit, f"{field} must be 1-{limit} characters")
    check(len(ui["defaultPrompt"]) <= 3 and all(len(p) <= 128 for p in ui["defaultPrompt"]), "defaultPrompt: max 3, 128 characters each")
    check(len(review["test_cases"]["positive"]) == 5, "OpenAI wants exactly 5 positive test cases")
    check(len(review["test_cases"]["negative"]) == 3, "OpenAI wants exactly 3 negative test cases")
    for icon in ("composerIcon", "logo"):
        check((plugin / ui[icon]).is_file(), f"{icon} is missing: {ui[icon]}")
    for skill in sorted((plugin / "skills").glob("*/SKILL.md")):
        text = skill.read_text()
        check(f"\nname: {skill.parent.name}\n" in text, f"{skill.parent.name}: name must match its folder")
        check(not re.search(r"claude|chatgpt|grok", text, re.I), f"{skill.parent.name}: names an assistant; the skills are shared")
    return errors, review


def build_plugin(name):
    plugin, chatgpt = ROOT / "plugins" / name, ROOT / "chatgpt" / name
    shared = [p for d in ("skills", "assets") for p in sorted((plugin / d).rglob("*"))
              if p.is_file() and not p.name.startswith(".")]

    def build(filename, own):
        with zipfile.ZipFile(DIST / filename, "w", zipfile.ZIP_DEFLATED) as z:
            for path, arcname in own + [(p, p.relative_to(plugin)) for p in shared]:
                z.write(path, arcname)
        print("built", (DIST / filename).relative_to(ROOT))

    build(f"{name}-claude.plugin", [(plugin / f, f) for f in (".claude-plugin/plugin.json", ".mcp.json", "README.md", "LICENSE")])
    build(f"{name}-chatgpt.zip", [(chatgpt / "plugin.json", "plugin.json"), (chatgpt / "mcp.json", "mcp.json"), (plugin / "LICENSE", "LICENSE")])


results = {name: check_plugin(name) for name in RELEASED}
errors = [e for errs, _ in results.values() for e in errs]
if errors:
    sys.exit("\n".join("ERROR " + e for e in errors))

DIST.mkdir(exist_ok=True)
for name, (_, review) in results.items():
    build_plugin(name)
    if not review.get("demo_recording_url"):
        print(f"NOTE  {name}: review.demo_recording_url is not set: OpenAI needs it before you can submit")
