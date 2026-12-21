---
description: Configure Claude Code or an app to call Nodecode Cyber v1 (OpenAI/Anthropic compatible, memory-only ZDR)
---

Configure this workspace to call **Nodecode Cyber v1** (`nodecode-cyber-v1`) using only verified endpoints from https://nodecode.ai/docs/cyber and https://nodecode.ai/llms.txt:

1. Check whether the project uses the **Anthropic Messages API** (e.g. Claude Code) or the **OpenAI Chat Completions / Responses API**.
   - **Anthropic Messages (Claude Code):**
     - `ANTHROPIC_BASE_URL=https://api.nodecode.ai` (no `/v1` suffix)
     - `ANTHROPIC_AUTH_TOKEN=$NODECODE_API_KEY` (key prefix `sk-nc-...`)
     - `ANTHROPIC_MODEL=nodecode-cyber-v1`
     - `CLAUDE_CODE_MAX_CONTEXT_TOKENS=1048576` (Claude Code does not know the model; without this it opens with "Model isn't recognized")
     - `CLAUDE_CODE_AUTO_MODE_SERVER=0` (auto mode's server-side checks run only on Anthropic's API; without this the first tool call waits on a classifier billing notice until Enter)
   - **OpenAI Chat Completions / Responses:**
     - Base URL: `https://api.nodecode.ai/v1`
     - Model: `nodecode-cyber-v1`
     - Header: `Authorization: Bearer $NODECODE_API_KEY`
2. Never hardcode API keys in source files; keep `sk-nc-...` in environment variables only.
3. If the user does not have a key yet, direct them to https://nodecode.ai/account/keys or use the `nodecode` MCP tools (`get_pow_challenge`, `create_crypto_order`, `create_stripe_order`) for zero-browser onboarding.
4. Verify connectivity against `GET https://api.nodecode.ai/v1/models` (public, no key required).
