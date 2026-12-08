# Nodecode Plugins for Claude Code & AI Assistants

Connect Claude Code, Claude.ai, Claude Desktop, Codex, or Cursor to [Nodecode](https://nodecode.ai) via our hosted MCP server (`https://nodecode.ai/mcp`) and configure **Cyber v1** (`nodecode-cyber-v1`, native FP8 abliterated DeepSeek V4.1 Flash 1017 with memory-only zero data retention).

- **Documentation:** [nodecode.ai/docs/cyber](https://nodecode.ai/docs/cyber)
- **Product & Pricing:** [nodecode.ai/cyber](https://nodecode.ai/cyber) · [nodecode.ai/pricing](https://nodecode.ai/pricing)
- **Zero Data Retention Spec:** [nodecode.ai/zero-data-retention](https://nodecode.ai/zero-data-retention)
- **Paired Benchmarks:** [nodecode.ai/research/cyber-v1-benchmarks](https://nodecode.ai/research/cyber-v1-benchmarks)
- **Agent Cost Calculator:** [nodecode.ai/tools/agent-cost-calculator](https://nodecode.ai/tools/agent-cost-calculator)

## Claude Code

```text
/plugin marketplace add nodecode-ai/claude-plugins
/plugin install nodecode@nodecode
```

Then run `/nodecode:setup-cyber` inside any project to configure Cyber v1 for Anthropic Messages or OpenAI Chat Completions, or use the `nodecode` MCP tools for zero-browser onboarding.

## Claude.ai & Claude Desktop

Open **Settings -> Connectors -> Add custom connector** and enter:

```text
https://nodecode.ai/mcp
```

## Codex CLI

```sh
codex mcp add nodecode --url https://nodecode.ai/mcp
```

## Machine Discovery

- `https://nodecode.ai/.well-known/api-catalog` (RFC 9727)
- `https://nodecode.ai/.well-known/agent-skills/index.json` (Agent Skills v0.2.0)
- `https://nodecode.ai/skill.md` and `https://nodecode.ai/llms.txt`

## License

MIT - Foresight Labs (Netherlands, KvK 97182214).
