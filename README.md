# omee plugins

One set of skills and one MCP server (`https://apiv1.omee.ai/mcp`), packaged for Claude, ChatGPT and Grok.

| Path | What |
|---|---|
| `plugins/omee/` | The plugin for Claude and Grok Build, and the skills every package shares |
| `chatgpt/` | OpenAI's manifest, with the listing texts and review test cases |
| `.claude-plugin/marketplace.json` | Lets Claude Code and Grok Build install from this repo |
| `scripts/build.py` | Checks everything and writes the upload files to `dist/` |

The server's code is in `journey-plot-backend`, `modules/ai-assistant/impl/.../mcp`.

## Release

1. Change the skills in `plugins/omee/skills`. Keep them neutral: no assistant names.
2. Set the same `version` in `plugins/omee/.claude-plugin/plugin.json` and `chatgpt/plugin.json`.
3. `claude plugin validate plugins/omee && python3 scripts/build.py`

## Before the first submission

Server:
- [ ] Deploy the backend with the updated tool annotations and account link
- [ ] Run `keycloak-mcp.sh --apply` (infrastructure repo) before pushing a plugin that names its client: it adds the
      `omee-claude-plugin` sign-in client used by `plugins/omee/.mcp.json`, and lets grok.com register
- [ ] Test sign-in and a preview in Claude, ChatGPT (developer mode) and grok.com

Demo account, for both reviews:
- [ ] A host account with no MFA, spare credits and a property named "Demo Villa Olive" with a draft website
- [ ] Run the eight test cases in `chatgpt/plugin.json` with it

Claude (https://claude.ai/directory/manage):
- [ ] Push this repo to GitHub; it must be public before the plugin is published
- [ ] Submit the MCP server as a connector, and `plugins/omee` as a plugin bundle

ChatGPT (OpenAI Plugins dashboard):
- [ ] Verify the business identity
- [ ] Ask OpenAI whether using credits from an existing account is fine under guideline 5.1
- [ ] Record the demo video and set `review.demo_recording_url`
- [ ] Upload `dist/omee-chatgpt.zip`; enter the demo login in the dashboard, never in this repo
- [ ] Serve the domain token at `/.well-known/openai-apps-challenge` on omee.ai (omee-landing) or the API host

Grok:
- grok.com chat: hosts add the server URL as a custom connector; there is nothing to submit
- [ ] Optional, Grok Build: pull request to https://github.com/xai-org/plugin-marketplace
# omee-plugins
# omee-plugins
# omee-plugins
