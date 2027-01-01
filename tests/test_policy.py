import io
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from scripts.check_pr_policy import policy


class PolicyTests(unittest.TestCase):
    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True)

    def commit(self):
        self.git("add", ".")
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                 "commit", "-qm", "fixture")

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.git("init", "-q")
        self.csv = self.root / "findings/code/demo/data.csv"
        self.csv.parent.mkdir(parents=True)
        self.csv.write_text("x,y\n1,2\n")
        self.page = self.root / "findings/demo.md"
        self.page.write_text("---\nid: demo\ndiscoverer: '@sample'\n"
                             "reproduce:\n  files: [findings/code/demo/data.csv]\n---\n")
        self.commit()

    def check(self):
        self.commit()
        args = ["policy", "--cwd", str(self.root), "--base-ref", "HEAD~1",
                "--pr-author", "sample", "--max-open-prs", "0"]
        with patch.object(sys, "argv", args), redirect_stderr(io.StringIO()), redirect_stdout(io.StringIO()):
            return policy.main()

    def test_rename_is_a_removal(self):
        self.page.rename(self.page.with_name("changed.md"))
        self.assertEqual(self.check(), 1)

    def test_deleted_attachment_still_referenced(self):
        self.csv.unlink()
        self.assertEqual(self.check(), 1)

    def test_moved_attachment_with_updated_reference(self):
        self.csv.rename(self.csv.with_name("new.csv"))
        self.page.write_text(self.page.read_text().replace("data.csv", "new.csv"))
        self.assertEqual(self.check(), 0)
