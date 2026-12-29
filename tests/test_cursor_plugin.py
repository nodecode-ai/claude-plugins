import json, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "nodecode"


class CursorPluginTest(unittest.TestCase):
    """Cursor reads .cursor-plugin; its paths must exist and its facts must match the Claude Code manifest."""

    def setUp(self):
        self.manifest = json.loads((PLUGIN / ".cursor-plugin" / "plugin.json").read_text())
        self.claude = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text())

    def test_paths_exist(self):
        for key in ("logo", "skills", "mcpServers"):
            path = self.manifest[key]
            self.assertFalse(path.startswith("/") or ".." in path, key)
            self.assertTrue((PLUGIN / path).exists(), key)

    def test_same_plugin_as_claude_code(self):
        for key in ("name", "version", "repository", "license", "keywords"):
            self.assertEqual(self.manifest[key], self.claude[key], key)

    def test_marketplace_points_at_the_plugin(self):
        market = json.loads((ROOT / ".cursor-plugin" / "marketplace.json").read_text())
        self.assertEqual([p["name"] for p in market["plugins"]], [self.manifest["name"]])
        self.assertEqual((ROOT / market["plugins"][0]["source"]).resolve(), PLUGIN)


if __name__ == "__main__":
    unittest.main()
