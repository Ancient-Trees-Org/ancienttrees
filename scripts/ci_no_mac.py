#!/usr/bin/env python3
"""ci_no_mac.py - a job GitHub never found a Mac for is asked for again.

On 2026-12-25 whole iOS runs were red without one test having run: "The job was not
acquired by Runner of type hosted even after multiple attempts", fifteen minutes after
the start, and release.py refuses to archive while the newest run is red. ios-again.yml
calls this when an iOS run ends. It runs again ONLY when every job that is not green
never got a machine; a test that failed, a timeout or a run a newer push replaced
stays as it is. At most two more tries.

    python3 scripts/ci_no_mac.py <run id>            # says what it would do
    python3 scripts/ci_no_mac.py <run id> --rerun
"""
import json
import subprocess
import sys

NO_MACHINE = "was not acquired by Runner"
TRIES = 3


def api(path):
    r = subprocess.run(["gh", "api", "repos/{owner}/{repo}/" + path], capture_output=True, text=True, timeout=60)
    if r.returncode:
        sys.exit(f"GitHub did not answer {path}: {r.stderr[:300]}")
    return json.loads(r.stdout)


def verdict(jobs, notes, attempt):
    """(run again?, why). [notes] is each job id's annotation messages."""
    bad = [j for j in jobs if j["conclusion"] not in ("success", "skipped", "neutral")]
    if not bad:
        return False, "nothing red"
    real = [j["name"] for j in bad if not any(NO_MACHINE in m for m in notes.get(j["id"], []))]
    if real:
        return False, "red for a reason of its own: " + ", ".join(real)
    names = ", ".join(j["name"] for j in bad)
    if attempt >= TRIES:
        return False, f"GitHub had no machine {attempt} times for: {names}"
    return True, f"GitHub never had a machine for: {names}"


def newer(this, runs):
    """The number of a later run in this run's concurrency group (ios.yml), or None.
    Asking for the older one again would cancel it, and the newest commit then goes
    untested (2026-12-27, run 1505, ended by the first rerun this script made)."""
    def group(r):
        return r["head_branch"], r["event"] == "schedule"
    later = [r["run_number"] for r in runs if r["run_number"] > this["run_number"] and group(r) == group(this)]
    return max(later) if later else None


def main():
    run = sys.argv[1]
    this = api(f"actions/runs/{run}")
    attempt = this["run_attempt"]
    jobs = api(f"actions/runs/{run}/jobs?per_page=100")["jobs"]
    notes = {j["id"]: [a["message"] or "" for a in api(f"check-runs/{j['id']}/annotations")]
             for j in jobs if j["conclusion"] not in ("success", "skipped", "neutral")}
    again, why = verdict(jobs, notes, attempt)
    if again:
        runs = api(f"actions/workflows/{this['workflow_id']}/runs?per_page=50&branch={this['head_branch']}")["workflow_runs"]
        later = newer(this, runs)
        if later:
            again, why = False, f"a newer run ({later}) tests this work too"
    print(("again: " if again else "left alone: ") + why)
    if again and "--rerun" in sys.argv:
        subprocess.run(["gh", "run", "rerun", run, "--failed"], check=True, timeout=60)


if __name__ == "__main__":
    main()
