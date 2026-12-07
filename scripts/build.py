#!/usr/bin/env python3
"""Check the plugin and build the upload files in dist/.

  omee-claude.plugin  Claude (upload for testing; the directory reads the GitHub repo)
  omee-chatgpt.zip    ChatGPT (upload in the OpenAI Plugins dashboard)

Both carry the same skills, from plugins/omee/skills.
"""
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN, CHATGPT, DIST = ROOT / "plugins/omee", ROOT / "chatgpt", ROOT / "dist"
SHARED = [p for d in ("skills", "assets") for p in sorted((PLUGIN / d).rglob("*"))
          if p.is_file() and not p.name.startswith(".")]

claude = json.loads((PLUGIN / ".claude-plugin/plugin.json").read_text())
openai = json.loads((CHATGPT / "plugin.json").read_text())
ext = openai["extensions"]["com.openai"]
ui, review = ext["interface"], ext["review"]
urls = {json.loads(p.read_text())["mcpServers"]["omee"]["url"] for p in (PLUGIN / ".mcp.json", CHATGPT / "mcp.json")}

errors = []


def check(ok, message):
    if not ok:
        errors.append(message)


check(claude["version"] == openai["version"], "the two plugin.json versions differ")
check(len(urls) == 1, "the two MCP configs point at different servers")
for field, limit in (("displayName", 30), ("shortDescription", 30), ("longDescription", 4000)):
    check(0 < len(ui[field]) <= limit, f"{field} must be 1-{limit} characters")
check(len(ui["defaultPrompt"]) <= 3 and all(len(p) <= 128 for p in ui["defaultPrompt"]), "defaultPrompt: max 3, 128 characters each")
check(len(review["test_cases"]["positive"]) == 5, "OpenAI wants exactly 5 positive test cases")
check(len(review["test_cases"]["negative"]) == 3, "OpenAI wants exactly 3 negative test cases")
for icon in ("composerIcon", "logo"):
    check((PLUGIN / ui[icon]).is_file(), f"{icon} is missing: {ui[icon]}")
for skill in sorted((PLUGIN / "skills").glob("*/SKILL.md")):
    text = skill.read_text()
    check(f"\nname: {skill.parent.name}\n" in text, f"{skill.parent.name}: name must match its folder")
    check(not re.search(r"claude|chatgpt|grok", text, re.I), f"{skill.parent.name}: names an assistant; the skills are shared")
if errors:
    sys.exit("\n".join("ERROR " + e for e in errors))


def build(name, own):
    with zipfile.ZipFile(DIST / name, "w", zipfile.ZIP_DEFLATED) as z:
        for path, arcname in own + [(p, p.relative_to(PLUGIN)) for p in SHARED]:
            z.write(path, arcname)
    print("built", (DIST / name).relative_to(ROOT))


DIST.mkdir(exist_ok=True)
build("omee-claude.plugin", [(PLUGIN / f, f) for f in (".claude-plugin/plugin.json", ".mcp.json", "README.md", "LICENSE")])
build("omee-chatgpt.zip", [(CHATGPT / "plugin.json", "plugin.json"), (CHATGPT / "mcp.json", "mcp.json"), (PLUGIN / "LICENSE", "LICENSE")])
if not review.get("demo_recording_url"):
    print("NOTE  review.demo_recording_url is not set: OpenAI needs it before you can submit")
