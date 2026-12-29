#!/usr/bin/env python3
"""No address in a public log: the mask, and the two doors that put it there.
No network, no mail. python3 scripts/test_log_safe.py"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import log_safe  # noqa: E402

WHO = "some.reader+trees@mail.example.net"


def run(src, cwd=ROOT, path="scripts/ci:../scripts/ci", actions="true", key="k"):
    env = {k: v for k, v in os.environ.items()
           if k not in ("PYTHONPATH", "GITHUB_ACTIONS", "SUPABASE_SERVICE_KEY")}
    env.update({k: v for k, v in (("PYTHONPATH", path), ("GITHUB_ACTIONS", actions),
                                  ("SUPABASE_SERVICE_KEY", key)) if v})
    r = subprocess.run([sys.executable, "-c", src], cwd=cwd, env=env, capture_output=True, text=True, timeout=60)
    return r.stdout + r.stderr


def main():
    c = log_safe.code(WHO, "k")
    assert c.startswith("a_") and c == log_safe.code(WHO.upper(), "k") != log_safe.code(WHO, "other")
    say = "print('  SENT %s: Your trees')" % WHO
    out = run(say)
    assert out == "  SENT %s: Your trees\n" % c, out
    assert WHO not in run(say, cwd=os.path.join(ROOT, "site")), "a step in a subfolder is not masked"
    assert run(say, key=None) == "  SENT [address]: Your trees\n"
    # An error nobody caught, and a script started by a script elsewhere.
    out = run("raise SystemError({'%s': (550, b'no such user <%s>')})" % (WHO, WHO))
    assert "SystemError" in out and WHO not in out, out
    out = run("import subprocess,sys;print(subprocess.run([sys.executable,'-c',\"print('%s')\"],"
              "cwd='/',capture_output=True,text=True).stdout)" % WHO)
    assert c in out and WHO not in out, out
    # The second door: every mail script imports mailer, whatever the workflow says.
    out = run("import sys;sys.path.insert(0,'scripts');import mailer;" + say, path=None)
    assert c in out and WHO not in out, out
    # On the Mac nothing changes, and what is no person's address stays.
    assert WHO in run(say, actions=None)
    for keep in ("info@ancienttrees.app", "icon@2x.png", "actions/checkout@v4", "git@github.com:a/b.git",
                 "react@18.2.0", "41898282+claude[bot]@users.noreply.github.com"):
        assert log_safe.mask(keep) == keep, keep
    for hide in ("<o'neil@a.co.uk>,", "{'x-y_z@sub.dom.org': (550,", "to=a@b.nl"):
        assert "@" not in log_safe.mask(hide), hide
    print("test_log_safe: ok")


if __name__ == "__main__":
    main()
