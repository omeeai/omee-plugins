# omee plugins

Two plugins, packaged for Claude, ChatGPT and Grok:

| Plugin | For | Status |
|---|---|---|
| `omee-host` (omee for hosts) | Hosts who manage their omee properties and websites. MCP server `https://apiv1.omee.ai/mcp` | Released |
| `omee` | Travellers looking for a place to stay | Draft, not released |

Each plugin `<name>` has the same layout:

| Path | What |
|---|---|
| `plugins/<name>/` | The plugin for Claude and Grok Build, and the skills every package shares |
| `chatgpt/<name>/` | OpenAI's manifest, with the listing texts and review test cases |

| Path | What |
|---|---|
| `.claude-plugin/marketplace.json` | Lets Claude Code and Grok Build install from this repo. Lists only released plugins |
| `scripts/build.py` | Checks every released plugin and writes its upload files to `dist/` |

The host server's code is in `journey-plot-backend`, `modules/ai-assistant/impl/.../mcp`.

## Renamed: `omee` is now `omee-host`

Up to version 0.2.1 the host plugin was called `omee`. From 0.3.0 it is `omee-host`, and `omee` is
the name of the guest plugin. If you installed `omee`, remove it and install `omee-host`.

## Release

1. Change the skills in `plugins/omee-host/skills`. Keep them neutral: no assistant names.
2. Set the same `version` in `plugins/omee-host/.claude-plugin/plugin.json` and `chatgpt/omee-host/plugin.json`.
3. `claude plugin validate plugins/omee-host && python3 scripts/build.py`

This writes `dist/omee-host-claude.plugin` and `dist/omee-host-chatgpt.zip`.

## Before the first submission

Server:
- [ ] Deploy the backend with the updated tool annotations and account link
- [ ] Run the sign-in client setup script in the infrastructure repo before pushing a plugin that names its
      client: it adds the `omee-claude-plugin` sign-in client used by `plugins/omee-host/.mcp.json`, and lets
      grok.com register
- [ ] Test sign-in and a preview in Claude, ChatGPT (developer mode) and grok.com

Demo account, for both reviews:
- [ ] A host account with no MFA, spare credits and a property named "Demo Villa Olive" with a draft website
- [ ] Run the eight test cases in `chatgpt/omee-host/plugin.json` with it

Claude (https://claude.ai/directory/manage):
- [ ] Push this repo to GitHub; it must be public before the plugin is published
- [ ] Submit the MCP server as a connector, and `plugins/omee-host` as a plugin bundle

ChatGPT (OpenAI Plugins dashboard):
- [ ] Verify the business identity
- [ ] Ask OpenAI whether using credits from an existing account is fine under guideline 5.1
- [ ] Record the demo video and set `review.demo_recording_url`
- [ ] Upload `dist/omee-host-chatgpt.zip`; enter the demo login in the dashboard, never in this repo
- [ ] Serve the domain token at `/.well-known/openai-apps-challenge` on omee.ai (omee-landing) or the API host

Grok:
- grok.com chat: hosts add the server URL as a custom connector; there is nothing to submit
- [ ] Optional, Grok Build: pull request to https://github.com/xai-org/plugin-marketplace
