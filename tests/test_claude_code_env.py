"""Every Claude Code setup the plugin gives sets the lines that keep Claude Code from stopping.

Claude Code does not know `nodecode-cyber-v1`: without
`CLAUDE_CODE_MAX_CONTEXT_TOKENS=1048576` it opens with "Model isn't recognized".
Auto mode's server-side checks run only on Anthropic's own API: without
`CLAUDE_CODE_AUTO_MODE_SERVER=0` its first tool call waits on a classifier
billing notice until Enter is pressed. The docs (nodecode.ai/docs/cyber-claude-code)
set both, so any text here that points Claude Code at Cyber v1 sets both too.
"""

import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEEP_GOING = ("CLAUDE_CODE_MAX_CONTEXT_TOKENS=1048576", "CLAUDE_CODE_AUTO_MODE_SERVER=0")
SETUP = ROOT / "plugins/nodecode/commands/setup-cyber.md"


def shipped_files():
    names = subprocess.run(
        ["git", "ls-files"], cwd=ROOT, check=True, capture_output=True, text=True
    ).stdout.split()
    return [n for n in names if not n.startswith("tests/") and n.endswith((".md", ".json"))]


class ClaudeCodeEnvTest(unittest.TestCase):
    def test_every_claude_code_setup_sets_both_lines(self):
        missing = {}
        for name in shipped_files():
            text = (ROOT / name).read_text(encoding="utf-8")
            if "ANTHROPIC_BASE_URL" in text:
                lacks = [line for line in KEEP_GOING if line not in text]
                if lacks:
                    missing[name] = lacks
        self.assertEqual(missing, {})

    def test_setup_command_lists_all_five_claude_code_lines(self):
        section = SETUP.read_text(encoding="utf-8")
        section = section.split("Anthropic Messages (Claude Code)", 1)[1]
        section = section.split("OpenAI Chat Completions", 1)[0]
        names = re.findall(r"`([A-Z][A-Z0-9_]*)=", section)
        self.assertEqual(
            names,
            [
                "ANTHROPIC_BASE_URL",
                "ANTHROPIC_AUTH_TOKEN",
                "ANTHROPIC_MODEL",
                "CLAUDE_CODE_MAX_CONTEXT_TOKENS",
                "CLAUDE_CODE_AUTO_MODE_SERVER",
            ],
        )
        for line in KEEP_GOING:
            self.assertIn(f"`{line}`", section)


if __name__ == "__main__":
    unittest.main()
