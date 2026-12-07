"""A release-check stage that runs out of time takes its children with it, and keeps
what it printed before the limit (2026-12-07: the Android button walk ran three hours,
its adb instrument outlived it, and the log held no word of the screens it had walked).

python3 scripts/test_release_check_timeout.py
"""
import pathlib
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import release_check  # noqa: E402

MARK = "release-check-timeout-child-7731"


def main():
    folder = pathlib.Path(tempfile.mkdtemp())
    child = f"import time; print('walked one', flush=True); time.sleep(300)  # {MARK}"
    parent = (f"import subprocess, sys, time; print('screen a: ok'); "
              f"subprocess.Popen([sys.executable, '-c', {child!r}]); time.sleep(300)")
    s = {"name": "t", "what": "t", "required": True, "catches": [], "limit": 3,
         "run": {"cmd": [sys.executable, "-c", parent]}}
    r = release_check.run_stage(s, folder)
    time.sleep(1)
    left = subprocess.run(["pgrep", "-f", MARK], capture_output=True, text=True).stdout.strip()
    bad = []
    if r["status"] != "timeout":
        bad.append(f"status {r['status']}, wanted timeout")
    if left:
        bad.append(f"child still running: {left}")
    if "screen a: ok" not in r["tail"]:
        bad.append("the line printed before the limit is not in the log")
    if bad:
        sys.exit("FAIL: " + "; ".join(bad))
    print("ok: a timed-out stage leaves no children and keeps its output")


if __name__ == "__main__":
    main()
