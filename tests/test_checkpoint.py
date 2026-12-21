"""The plugin names the DeepSeek checkpoint Cyber v1 serves today.

Cyber v1 (`nodecode-cyber-v1`) serves DeepSeek V4.1 Flash 1214, the base model
its card at https://nodecode.ai/cyber names. Every shipped text that names a
Flash checkpoint must name that one, so a checkpoint change has to move all of
them at once. When Cyber v1 moves to another checkpoint, change SERVED here
and the labels together.
"""

import json
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SERVED = "1214"
CHECKPOINT = re.compile(r"Flash[ -](\d{4})\b")


def shipped_files():
    names = subprocess.run(
        ["git", "ls-files"], cwd=ROOT, check=True, capture_output=True, text=True
    ).stdout.split()
    return [n for n in names if not n.startswith("tests/") and n.endswith((".md", ".json"))]


class CheckpointTest(unittest.TestCase):
    def test_every_named_checkpoint_is_the_one_served(self):
        stale = {}
        for name in shipped_files():
            for found in CHECKPOINT.findall((ROOT / name).read_text(encoding="utf-8")):
                if found != SERVED:
                    stale.setdefault(found, []).append(name)
        self.assertEqual(stale, {}, f"Cyber v1 serves Flash {SERVED}")

    def test_listing_descriptions_name_the_served_checkpoint(self):
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        plugin = json.loads((ROOT / "plugins/nodecode/.claude-plugin/plugin.json").read_text())
        for where, text in [
            ("marketplace.json", market["plugins"][0]["description"]),
            ("plugin.json", plugin["description"]),
        ]:
            self.assertIn(f"Flash {SERVED}", text, where)

    def test_plugin_version_matches_its_marketplace_entry(self):
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        plugin = json.loads((ROOT / "plugins/nodecode/.claude-plugin/plugin.json").read_text())
        self.assertEqual(market["plugins"][0]["version"], plugin["version"])


if __name__ == "__main__":
    unittest.main()
