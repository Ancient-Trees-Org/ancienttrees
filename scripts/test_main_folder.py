#!/usr/bin/env python3
"""main_folder.py on small repositories of its own: python3 scripts/test_main_folder.py"""
import os
import subprocess
import sys
import tempfile
import unittest

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "main_folder.py")
CLEAN = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}


class MainFolder(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.hub, self.mac, self.other = (os.path.join(self.tmp.name, n) for n in ("hub", "mac", "other"))
        self.sh(self.tmp.name, "init", "-q", "--bare", "-b", "main", self.hub)
        self.clone(self.mac)
        self.commit(self.mac, "start", LOG="one\n", state="0\n")
        self.sh(self.mac, "push", "-q", "origin", "HEAD:main")
        self.clone(self.other)

    def sh(self, where, *args, date=None):
        env = dict(CLEAN, **({"GIT_AUTHOR_DATE": date} if date else {}))
        r = subprocess.run(["git", "-C", where] + list(args), capture_output=True, text=True, env=env)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r.stdout.strip()

    def clone(self, where):
        self.sh(self.tmp.name, "clone", "-q", self.hub, where)
        for k, v in (("user.name", "t"), ("user.email", "t@example.org"), ("commit.gpgsign", "false")):
            self.sh(where, "config", k, v)
        self.sh(where, "checkout", "-q", "-B", "main")

    def write(self, where, **files):
        for name, text in files.items():
            with open(os.path.join(where, name), "w") as fh:
                fh.write(text)

    def read(self, name):
        with open(os.path.join(self.mac, name)) as fh:
            return fh.read()

    def commit(self, where, subject, date=None, **files):
        self.write(where, **files)
        self.sh(where, "add", *files)
        self.sh(where, "commit", "-q", "-m", subject, date=date)

    def from_other(self, subject, date=None, **files):
        self.commit(self.other, subject, date=date, **files)
        self.sh(self.other, "push", "-q", "origin", "main")

    def run_it(self, *args):
        r = subprocess.run([sys.executable, SCRIPT] + list(args), capture_output=True, text=True,
                           env=dict(CLEAN, MAIN_FOLDER_ROOT=self.mac))
        return r.returncode, r.stdout

    def behind(self):
        return int(self.sh(self.mac, "rev-list", "--count", "HEAD..origin/main"))

    def test_the_28_december_case(self):
        """The same commit on main with a line changed: the pull stopped, this does not."""
        when = "2026-12-24T11:34:51+0100"
        self.commit(self.mac, "press map", date=when, LOG="mine\none\n")
        self.commit(self.mac, "only here", extra="x\n")
        self.write(self.mac, state="seen\n")
        self.from_other("press map", date=when, LOG="reworded\none\n")
        code, said = self.run_it()
        self.assertEqual(code, 0, said)
        self.assertEqual(self.behind(), 0)
        self.assertEqual(self.read("LOG"), "reworded\none\n")
        self.assertEqual(self.read("extra"), "x\n")
        self.assertEqual(self.read("state"), "seen\n")
        self.assertEqual(self.sh(self.mac, "log", "--format=%s", "origin/main..HEAD"), "only here")
        self.assertTrue(self.sh(self.mac, "for-each-ref", "refs/kept"))

    def test_a_real_clash_changes_nothing_and_is_named(self):
        self.commit(self.mac, "my own line", LOG="mine\n")
        self.write(self.mac, state="seen\n", same="s\n")
        self.from_other("another line", LOG="theirs\n", same="s\n")
        head = self.sh(self.mac, "rev-parse", "HEAD")
        code, said = self.run_it()
        self.assertEqual(code, 1)
        self.assertIn("my own line", said)
        self.assertEqual(self.sh(self.mac, "rev-parse", "HEAD"), head)
        self.assertEqual((self.read("LOG"), self.read("state"), self.read("same")), ("mine\n", "seen\n", "s\n"))

    def test_an_untracked_file_main_has_too(self):
        self.write(self.mac, tool="same\n")
        self.from_other("tool", tool="same\n")
        self.assertEqual(self.run_it()[0], 0)
        self.write(self.mac, second="mine\n")
        self.from_other("second", second="theirs\n")
        code, said = self.run_it()
        self.assertEqual(code, 1)
        self.assertIn("second", said)
        self.assertEqual(self.read("second"), "mine\n")

    def test_unsaved_changes_that_clash_leave_no_marks(self):
        self.write(self.mac, state="mine\n", LOG="one\nkept\n")
        self.from_other("state", state="theirs\n")
        code, said = self.run_it()
        self.assertEqual(code, 0, said)
        self.assertEqual((self.read("state"), self.read("LOG")), ("theirs\n", "one\nkept\n"))
        self.assertIn("stash", said)
        self.assertEqual(self.sh(self.mac, "show", "stash@{0}:state"), "mine")

    def test_level_and_check(self):
        self.assertEqual(self.run_it()[0], 0)
        self.from_other("more", more="1\n")
        self.assertEqual(self.run_it("--check")[0], 1)
        self.assertEqual(self.run_it()[0], 0)
        self.assertEqual(self.run_it("--check")[0], 0)


if __name__ == "__main__":
    unittest.main()
