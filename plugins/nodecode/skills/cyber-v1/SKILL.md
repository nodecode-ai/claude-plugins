---
name: cyber-v1
description: Wire Nodecode Cyber v1 (native FP8 abliterated DeepSeek V4.1 Flash 1214, memory-only ZDR) into Claude Code, OpenAI/Anthropic SDKs, and security testing tools, or mint/refill an API key via Nodecode MCP.
---

# Nodecode Cyber v1 Skill

Use this skill when configuring **Nodecode Cyber v1** or using the hosted Nodecode MCP server at `https://nodecode.ai/mcp`.

## Verified Endpoints & Specs

- **Model ID:** `nodecode-cyber-v1` (native FP8 abliterated DeepSeek V4.1 Flash 1214)
- **Context / Max Output:** `1,048,576` tokens context / `131,072` tokens max output
- **OpenAI-compatible Base URL:** `https://api.nodecode.ai/v1` (`/v1/chat/completions`, `/v1/responses`, `/v1/models`)
- **Anthropic-compatible Base URL (Claude Code):** `https://api.nodecode.ai` (`/v1/messages`, set `ANTHROPIC_BASE_URL=https://api.nodecode.ai` without `/v1`, plus `CLAUDE_CODE_MAX_CONTEXT_TOKENS=1048576` and `CLAUDE_CODE_AUTO_MODE_SERVER=0` so Claude Code neither warns "Model isn't recognized" nor holds its first tool call)
- **Pricing:** `$0.33/1M` input, `$0.009/1M` cached input (`4x` over 256K context), `$1.32/1M` output (`50%` off Sat-Sun Amsterdam time)
- **Privacy:** Operated by Foresight Labs (Netherlands, KvK 97182214) with default memory-only zero data retention (zero prompt logging, noswap RAM tmpfs redacted edge logs, no core dumps, per-org HMAC `cache_salt`, 30-min volatile KV expiry). Full spec: https://nodecode.ai/zero-data-retention
- **Benchmarks:** Paired refusal and capability evals across 33,252 runs: https://nodecode.ai/research/cyber-v1-benchmarks
- **Machine discovery:** https://nodecode.ai/llms.txt · https://nodecode.ai/skill.md · https://nodecode.ai/.well-known/api-catalog

## Zero-Browser Key Onboarding via MCP

The hosted stateless Streamable HTTP MCP server at `https://nodecode.ai/mcp` exposes tools to list live models/prices, mint a key via crypto or Stripe (`get_pow_challenge`, `create_crypto_order`, `create_stripe_order`), and check balance/refill (pass `Authorization: Bearer sk-nc-...` only as an HTTP header, never as a tool argument).
