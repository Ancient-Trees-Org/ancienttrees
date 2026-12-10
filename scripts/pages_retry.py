#!/usr/bin/env python3
"""Deploy this run's Pages artifact again, under a fresh build version.

WHY (2026-12-10). GitHub's Pages sync stalls now and then: on 2026-12-09
seven of 24 deploys hung in "syncing_files" until the ten-minute limit, while
the rest went live in one to four minutes with artifacts of the same size. The
second attempt in deploy.yml ran actions/deploy-pages again, which names the
deployment after the commit (pages_build_version = GITHUB_SHA); the first
attempt had just cancelled a deployment of that name, and the second got an
empty status until it timed out too, seven times out of seven. The action has
no input for the version, so this script makes the same API calls itself
under another name. GitHub only takes an existing commit as the name (a made-up
"<sha>-retry1" or a random hash gets 404, found in the first real stall on
2026-12-10), so the retries are named after the commits just before this one.
The content is this run's artifact all the same; only the label in the
environment's history points one commit back. rollback.yml shows that a name
which went live before is taken again.

Runs only inside the deploy job (needs id-token: write and pages: write):

    python3 scripts/pages_retry.py [--tries 2] [--timeout 540]
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request

API = os.environ.get("GITHUB_API_URL", "https://api.github.com")
REPO = os.environ.get("GITHUB_REPOSITORY", "")
TOKEN = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN", "")
DONE = {"succeed"}
DEAD = {"deployment_failed", "deployment_cancelled", "deployment_content_failed",
        "deployment_lost", "deployment_attempt_error"}


def api(path, body=None, method=None):
    req = urllib.request.Request(API + path, data=json.dumps(body).encode() if body is not None else None,
                                 method=method or ("POST" if body is not None else "GET"),
                                 headers={"Authorization": "Bearer " + TOKEN,
                                          "Accept": "application/vnd.github+json",
                                          "X-GitHub-Api-Version": "2022-11-28",
                                          "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
    return json.loads(raw) if raw else {}


def oidc_token():
    url, bearer = os.environ.get("ACTIONS_ID_TOKEN_REQUEST_URL"), os.environ.get("ACTIONS_ID_TOKEN_REQUEST_TOKEN")
    if not url or not bearer:
        sys.exit("pages_retry: no OIDC token (the job needs permissions id-token: write)")
    req = urllib.request.Request(url, headers={"Authorization": "bearer " + bearer})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())["value"]


def artifact_id():
    run = os.environ["GITHUB_RUN_ID"]
    found = api(f"/repos/{REPO}/actions/runs/{run}/artifacts?name=github-pages")
    arts = found.get("artifacts") or []
    if not arts:
        sys.exit("pages_retry: this run has no github-pages artifact")
    return arts[0]["id"]


def earlier_commits(sha, n):
    rows = api(f"/repos/{REPO}/commits?sha={sha}&per_page={n + 1}")
    return [r["sha"] for r in rows if r.get("sha") != sha][:n]


def attempt(art, version, timeout):
    try:
        made = api(f"/repos/{REPO}/pages/deployments",
               {"artifact_id": art, "pages_build_version": version, "oidc_token": oidc_token()})
    except urllib.error.HTTPError as e:
        print(f"pages_retry: creating {version} refused: {e.code} {e.read()[:300]!r}", flush=True)
        return "", False
    dep = made.get("id") or version
    print(f"pages_retry: deployment {dep} for artifact {art}", flush=True)
    start, status = time.time(), ""
    while time.time() - start < timeout:
        time.sleep(15)
        try:
            status = api(f"/repos/{REPO}/pages/deployments/{dep}").get("status", "")
        except urllib.error.HTTPError as e:
            print(f"  status read failed: {e.code}", flush=True)
            continue
        print(f"  {int(time.time() - start)} s: {status}", flush=True)
        if status in DONE:
            return made.get("page_url") or "", True
        if status in DEAD:
            return "", False
    try:
        api(f"/repos/{REPO}/pages/deployments/{dep}/cancel", {}, "POST")
    except urllib.error.HTTPError:
        pass
    print(f"pages_retry: {dep} still '{status}' after {timeout} s, cancelled", flush=True)
    return "", False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tries", type=int, default=2)
    ap.add_argument("--timeout", type=int, default=540)
    args = ap.parse_args()
    art = artifact_id()
    sha = os.environ.get("GITHUB_SHA", "build")
    for version in earlier_commits(sha, args.tries):
        url, ok = attempt(art, version, args.timeout)
        if ok:
            out = os.environ.get("GITHUB_OUTPUT")
            if out:
                with open(out, "a") as fh:
                    fh.write(f"page_url={url}\n")
            print(f"pages_retry: live (named {version[:9]}, content of {sha[:9]})")
            return 0
    print("::error::pages_retry: GitHub Pages did not take the site in %d fresh attempts; "
          "the live site stays on the previous build until the next deploy" % args.tries)
    return 1


if __name__ == "__main__":
    sys.exit(main())
