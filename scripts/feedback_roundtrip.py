#!/usr/bin/env python3
"""Does the app's Send feedback button reach us? (Hidde, 2026-12-08: "Dus
lezen we dat überhaupt als mensen daar iets invullen?")

Runs SignedInRoundTrip.testFeedbackFromTheProfileReachesTheServer on a
simulator as the test account (scripts/test_session.py), with a one-off mark
in the words; then finds the row in submissions by that mark, prints it and
deletes it, so nothing is left behind. The test skips without the mark, so CI
never files a message. First run 2026-12-08: passed, row 2300 (kind feedback,
page app-profile), deleted.

    python3 scripts/feedback_roundtrip.py <worktree> <derived-data-dir> <simulator udid>
"""
import json
import os
import subprocess
import sys
import time
import urllib.request
import uuid

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import inbox  # noqa: E402


def main():
    key = inbox.load_key()
    if not key or len(sys.argv) != 4:
        sys.exit(__doc__)
    wt, dd, udid = sys.argv[1:4]
    env = dict(os.environ, SUPABASE_SERVICE_KEY=key)
    session = subprocess.run([sys.executable, os.path.join(HERE, "test_session.py")],
                             capture_output=True, text=True, env=env, check=True).stdout.strip().splitlines()[-1]
    if session.count("|") != 3:
        sys.exit("test_session.py gave no session line")
    mark = "fb-" + uuid.uuid4().hex[:8]
    env["TEST_RUNNER_AT_SESSION"] = session
    env["TEST_RUNNER_AT_FEEDBACK_MARK"] = mark
    started = time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(time.time() - 60))
    os.makedirs(dd, exist_ok=True)
    log = os.path.join(dd, "feedback-test.log")
    with open(log, "w") as f:
        r = subprocess.run(["xcodebuild", "test", "-project",
                            os.path.join(wt, "ios/AncientTrees/AncientTrees.xcodeproj"),
                            "-scheme", "AncientTrees", "-destination", "id=" + udid, "-derivedDataPath", dd,
                            "-only-testing:AncientTreesUITests/SignedInRoundTrip/"
                            "testFeedbackFromTheProfileReachesTheServer"],
                           stdout=f, stderr=subprocess.STDOUT, env=env, timeout=1500)
    print("xcodebuild exit", r.returncode, "log", log)
    import supa_page
    rows = supa_page.read_all(lambda p: inbox.get(p, key),
                              "/rest/v1/submissions?select=id,created_at,kind,page,why&created_at=gte.%s"
                              "&why=like.*%s*" % (started, mark)) or []
    print("rows with the mark:", json.dumps(rows, indent=1))
    for row in rows:
        req = urllib.request.Request(inbox.SUPA + "/rest/v1/submissions?id=eq.%s" % row["id"], method="DELETE")
        req.add_header("apikey", key)
        req.add_header("Authorization", "Bearer " + key)
        with urllib.request.urlopen(req, timeout=20) as resp:
            print("deleted", row["id"], resp.status)
    ok = r.returncode == 0 and any(x.get("page") == "app-profile" for x in rows)
    print("FEEDBACK BUTTON:", "reaches us" if ok else "BROKEN")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
