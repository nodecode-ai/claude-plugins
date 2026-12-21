"""Running the tests leaves the tree as it was.

Python writes a bytecode cache (`__pycache__/*.pyc`) beside every test module it
imports. A cache committed to git shows as modified after the next local run,
and a new one shows as untracked, so `git add -A` after a test run commits
another. Caches stay out of git: none is tracked, and `.gitignore` ignores them.
"""

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)


class RepoHygieneTest(unittest.TestCase):
    def test_no_bytecode_cache_is_tracked(self):
        names = git("ls-files").stdout.split()
        caches = [n for n in names if "__pycache__/" in n or n.endswith((".pyc", ".pyo"))]
        self.assertEqual(caches, [])

    def test_bytecode_caches_are_ignored(self):
        for path in ("tests/__pycache__/test_any.cpython-312.pyc", "__pycache__/any.cpython-314.pyc"):
            with self.subTest(path=path):
                self.assertEqual(git("check-ignore", "-q", "--no-index", path).returncode, 0)


if __name__ == "__main__":
    unittest.main()
