#!/usr/bin/env python3
"""Keep Hidde's local pages reachable at fixed links, always.

The digest, the readers to inspect, the reader photographs and the morning
page used to be served by a server a session started (preview_start), from a
copy in /private/tmp. Both go away: the server dies with the session, and
macOS clears /private/tmp. So the links stopped working after a while (Hidde,
2026-12-13: "waarom werken de links altijd na n tijdje niet meer").

Now two macOS LaunchAgents serve folders inside the repo (out/ is gitignored),
started at login and restarted when they stop, bound to 127.0.0.1 only:

  http://127.0.0.1:8766/            out/preview  (digest.html, index.html, photos.html)
  http://127.0.0.1:8827/            out/          (night/<date>/morning.html)

  python3 scripts/preview_servers.py --install    write and load both agents
  python3 scripts/preview_servers.py --status     is each port answering
  python3 scripts/preview_servers.py --remove     unload and delete both
"""
import os
import plistlib
import subprocess
import sys
import urllib.request

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AGENTS = os.path.expanduser("~/Library/LaunchAgents")
LOGS = os.path.join(REPO, "out", "preview-logs")
PYTHON = "/usr/bin/python3"

SERVERS = [
    ("app.ancienttrees.preview", 8766, os.path.join(REPO, "out", "preview")),
    ("app.ancienttrees.morning", 8827, os.path.join(REPO, "out")),
]


def plist_path(label):
    return os.path.join(AGENTS, label + ".plist")


def install():
    os.makedirs(AGENTS, exist_ok=True)
    os.makedirs(LOGS, exist_ok=True)
    uid = str(os.getuid())
    for label, port, folder in SERVERS:
        os.makedirs(folder, exist_ok=True)
        spec = {
            "Label": label,
            "ProgramArguments": [PYTHON, "-m", "http.server", str(port),
                                 "--bind", "127.0.0.1", "--directory", folder],
            "RunAtLoad": True,
            "KeepAlive": True,
            "ThrottleInterval": 30,
            "StandardOutPath": os.path.join(LOGS, label + ".log"),
            "StandardErrorPath": os.path.join(LOGS, label + ".log"),
        }
        path = plist_path(label)
        subprocess.run(["launchctl", "bootout", "gui/" + uid, path],
                       capture_output=True)
        with open(path, "wb") as f:
            plistlib.dump(spec, f)
        r = subprocess.run(["launchctl", "bootstrap", "gui/" + uid, path],
                           capture_output=True, text=True)
        print("%s: port %d serves %s %s" % (
            label, port, os.path.relpath(folder, REPO),
            "ok" if r.returncode == 0 else "FAILED " + r.stderr.strip()))
    return 0


def remove():
    uid = str(os.getuid())
    for label, _port, _folder in SERVERS:
        path = plist_path(label)
        subprocess.run(["launchctl", "bootout", "gui/" + uid, path],
                       capture_output=True)
        if os.path.exists(path):
            os.remove(path)
        print("%s removed" % label)
    return 0


def status():
    bad = 0
    for label, port, _folder in SERVERS:
        url = "http://127.0.0.1:%d/" % port
        try:
            urllib.request.urlopen(url, timeout=3)
            print("%s  %s  ok" % (label, url))
        except Exception as e:  # noqa: BLE001
            bad += 1
            print("%s  %s  DOWN (%s); run --install" % (label, url, e))
    return 1 if bad else 0


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "--status"
    if arg == "--install":
        return install()
    if arg == "--remove":
        return remove()
    if arg == "--status":
        return status()
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
