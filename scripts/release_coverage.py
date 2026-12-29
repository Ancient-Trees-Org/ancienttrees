#!/usr/bin/env python3
"""release_coverage.py - the release check grows with the app.

Hidde, 2026-12-29: "op een manier dat als de app zich uitbreidt, dat de tests vanzelf
meegaan". The release check named its walks one by one and nothing said when one was
forgotten: FirstTreeWalk and ListRisesWalk were missing on 2026-12-28, and a day later
ActivityWalk, the weekly mail's two walks and the whole of AncientTreesUITests.swift.

Three things hold on every push, for the iPhone and for Android (qa.py
check_the_release_check_grows_with_the_app()):

1. WALKS. release_check.py asks this file which test classes exist, so a new one is in
   the check by itself. One that must stay out is in data/release-coverage.json
   `walks_left_out` with its reason.
2. SCREENS. Every page the app can push (Route on the iPhone, Page on Android) names the
   ButtonWalk screen that taps its buttons, or why none does (`screens`).
3. CONTROLS. Every control with a name is named by a test, or stands in `elsewhere` with
   the reason, or in `open`: what was untested when this began. `open` only gets shorter.
   A control WITHOUT a name cannot be found by a test, so their number (`unnamed`) only
   goes down too.

What it cannot see: a control that keeps its name and starts doing something else. The
night reads that itself, from --changed.

    python3 scripts/release_coverage.py                    # exit 1 and what is missing
    python3 scripts/release_coverage.py --tidy             # drop from `open` what is tested or gone
    python3 scripts/release_coverage.py --changed ios      # app commits since the last check that said yes
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LEDGER = ROOT / "data" / "release-coverage.json"
IOS = ROOT / "ios" / "AncientTrees"
DROID = ROOT / "android" / "app" / "src"
PLACES = {
    "ios": {"app": IOS / "AncientTrees", "walks": IOS / "AncientTreesUITests",
            "units": IOS / "AncientTreesTests", "ext": "*.swift"},
    "android": {"app": DROID / "main" / "java", "walks": DROID / "androidTest",
                "units": DROID / "test", "ext": "*.kt"},
}
# A name made for a test: words with dashes. "age" or "4+" are ids of something else.
NAME = re.compile(r"^[a-z][a-z0-9]*(-[a-z0-9]+)*-?$")
CALL = {"ios": re.compile(r"accessibilityIdentifier\((.*)"), "android": re.compile(r"testTag\((.*)")}
ARG = {"ios": re.compile(r'\b(?:id|identifier): *"([^"]+)"'), "android": re.compile(r'\b(?:tag|testTag) *= *"([^"]+)"')}
TAPS = {"ios": re.compile(r"\bButton *[({]|\.onTapGesture\b|\bToggle *\(|\bMenu *\{|\bNavigationLink *[({]|\bPhotosPicker *\(|\bLink *\("),
        "android": re.compile(r"\.clickable\b|\.toggleable\b|\bButton *\(|\b(?:Text|Icon)Button *\(")}
NAMED = {"ios": re.compile(r'accessibilityIdentifier\(|\bid: *"'), "android": re.compile(r"testTag\(|\btag *= *")}
# SweepFrames only measures: a name in it means photographed, never tapped.
MEASURES = {"SweepFrames.swift"}


def uncomment(text):
    return re.sub(r"(?m)^\s*(//|\*|/\*).*$", "", text)


def files(folder, ext):
    return sorted(p for p in folder.rglob(ext)) if folder.exists() else []


def walks(platform):
    """Every test class that runs in the app itself: {class: file name}."""
    out = {}
    for f in files(PLACES[platform]["walks"], PLACES[platform]["ext"]):
        text = f.read_text(encoding="utf-8")
        if platform == "ios":
            for c in re.findall(r"\bclass (\w+)\s*:\s*XCTestCase\b", text):
                out[c] = f.name
        elif "@Test" in text:
            # The class that holds the tests, not the helpers beside it.
            for m in re.finditer(r"(?m)^(?:internal |open )?class (\w+)", text):
                rest = text[m.end():]
                nxt = re.search(r"(?m)^(?:internal |open |private |data )?(?:class|object) ", rest)
                if "@Test" in (rest[:nxt.start()] if nxt else rest):
                    out[m.group(1)] = f.name
    return out


def ledger():
    return json.loads(LEDGER.read_text(encoding="utf-8"))


def other_walks(platform, named):
    """The classes no stage of its own runs and nobody left out: ios-other-walks and its twin."""
    out = ledger()[platform]["walks_left_out"]
    return [w for w in sorted(walks(platform)) if w not in named and w not in out]


def names_in(text, platform):
    """The control names a source file gives out; one built at run time ends where the building starts."""
    got = set()
    for line in uncomment(text).splitlines():
        found = list(ARG[platform].findall(line))
        m = CALL[platform].search(line)
        if m:
            # Up to the call's own closing bracket.
            depth, end = 1, len(m.group(1))
            for i, ch in enumerate(m.group(1)):
                depth += (ch == "(") - (ch == ")")
                if depth == 0:
                    end = i
                    break
            found += re.findall(r'"([^"]*)"', m.group(1)[:end])
        for n in found:
            n = re.split(r"\\\(|\$", n)[0]
            if "-" in n and NAME.match(n):
                got.add(n)
    return got


def controls(platform):
    """{name: file} for every named control of the app."""
    out = {}
    for f in files(PLACES[platform]["app"], PLACES[platform]["ext"]):
        for n in names_in(f.read_text(encoding="utf-8"), platform):
            out.setdefault(n, f.name)
    return out


def tests_text(platform):
    p = PLACES[platform]
    return "\n".join(uncomment(f.read_text(encoding="utf-8")) for d in ("walks", "units")
                     for f in files(p[d], p["ext"]) if f.name not in MEASURES)


def untested(platform):
    text = tests_text(platform)
    quoted = set(re.findall(r"[\"']([a-z][a-z0-9-]*)", text))
    out = {}
    for n, f in controls(platform).items():
        if n in quoted or (n.endswith("-") and any(q.startswith(n) for q in quoted)):
            continue
        out[n] = f
    return out


def unnamed(platform):
    """{file: how many tappable things carry no name}. Named means a name before the next tappable thing."""
    out = {}
    for f in files(PLACES[platform]["app"], PLACES[platform]["ext"]):
        text = uncomment(f.read_text(encoding="utf-8"))
        at = [m.start() for m in TAPS[platform].finditer(text)] + [len(text)]
        n = 0
        for a, b in zip(at, at[1:]):
            # On Android the name may stand just before the tap in the same chain.
            start = max(0, a - 160) if platform == "android" else a
            if not NAMED[platform].search(text[start:b]):
                n += 1
        if n:
            out[f.name] = n
    return out


def screens(platform):
    """Every page the app can push."""
    if platform == "ios":
        text = uncomment((PLACES["ios"]["app"] / "Kit" / "Route.swift").read_text(encoding="utf-8"))
        body = text.split("enum Route", 1)[1]
        body = body[:re.search(r"(?m)^}", body).start()]
        # Only the enum's own cases, never those of an enum or switch inside it.
        return re.findall(r"(?m)^    case (\w+)", body)
    text = (PLACES["android"]["app"] / "app" / "ancienttrees" / "ui" / "Pages.kt").read_text(encoding="utf-8")
    return re.findall(r"data (?:class|object) (\w+)(?:\([^\n]*\))? : Page\(\)", text)


def button_screens(platform):
    f = PLACES[platform]["walks"]
    if platform == "ios":
        text = (f / "ButtonWalk.swift").read_text(encoding="utf-8")
        body = text.split("let screens", 1)[1].split("\n    ]", 1)[0]
        return set(re.findall(r'(?m)^\s*\("([a-z-]+)",', body))
    text = next(f.rglob("ButtonWalk.kt")).read_text(encoding="utf-8")
    body = text.split("val screens = listOf(", 1)[1].split("\n        )", 1)[0]
    return set(re.findall(r'(?m)^\s*"([a-z-]+)" to listOf', body))


def on_main():
    """The ledger as main has it, or None (a shallow checkout, or before it existed)."""
    r = subprocess.run(["git", "show", "origin/main:data/release-coverage.json"], cwd=ROOT,
                       capture_output=True, text=True)
    try:
        return json.loads(r.stdout) if r.returncode == 0 else None
    except ValueError:
        return None


def problems(platform, book, before):
    out = []
    mine = book[platform]
    exist = walks(platform)
    for w, why in mine["walks_left_out"].items():
        if w not in exist:
            out.append(f"{platform}: walks_left_out names {w}, which does not exist (--tidy)")
        if len(why) < 12:
            out.append(f"{platform}: walks_left_out {w} says no reason")
    taps = button_screens(platform)
    for s in screens(platform):
        v = mine["screens"].get(s, "")
        if not v:
            out.append(f"{platform}: page {s} is in no button test. Add it to `screens` in ButtonWalk "
                       f"and name it in data/release-coverage.json, or say there why not")
        elif v.startswith("ButtonWalk:"):
            for one in v[len("ButtonWalk:"):].split(","):
                if one.strip() not in taps:
                    out.append(f"{platform}: page {s} names ButtonWalk screen '{one.strip()}', which is not in it")
        elif len(v) < 12:
            out.append(f"{platform}: page {s} says neither a ButtonWalk screen nor a reason")
    bare = untested(platform)
    for n, f in sorted(bare.items()):
        if n not in mine["open"] and n not in mine["elsewhere"]:
            out.append(f"{platform}: no test touches '{n}' ({f}). Give it a walk, or a reason under "
                       f"`elsewhere` in data/release-coverage.json")
    for n, why in mine["elsewhere"].items():
        if len(why) < 12:
            out.append(f"{platform}: elsewhere '{n}' says no reason")
    now = unnamed(platform)
    if sum(now.values()) > mine["unnamed"]["total"]:
        was = mine["unnamed"]["files"]
        more = [f"{f} ({was.get(f, 0)} to {n})" for f, n in sorted(now.items()) if n > was.get(f, 0)]
        out.append(f"{platform}: {sum(now.values())} tappable things have no name, {mine['unnamed']['total']} are "
                   f"allowed. A test cannot find one without: {', '.join(more)}")
    if before and platform in before:
        old = before[platform]
        extra = sorted(set(mine["open"]) - set(old["open"]))
        if extra:
            out.append(f"{platform}: `open` only gets shorter; new in it: {', '.join(extra)}")
        gaps = [s for s, v in mine["screens"].items()
                if v.startswith("open:") and not old["screens"].get(s, "").startswith("open:")]
        if gaps:
            out.append(f"{platform}: a new page starts with a test, not as open: {', '.join(gaps)}")
        if mine["unnamed"]["total"] > old["unnamed"]["total"]:
            out.append(f"{platform}: `unnamed` only goes down ({old['unnamed']['total']} to {mine['unnamed']['total']})")
    return out


def check():
    book = ledger()
    before = on_main()
    return [p for platform in PLACES for p in problems(platform, book, before)]


def tidy():
    book = ledger()
    for platform in PLACES:
        mine = book[platform]
        bare = untested(platform)
        for k in [k for k in mine["open"] if k not in bare or k in mine["elsewhere"]]:
            mine["open"].remove(k)
        there = controls(platform)
        for k in [k for k in mine["elsewhere"] if k not in there]:
            del mine["elsewhere"][k]
        exist = walks(platform)
        for k in [k for k in mine["walks_left_out"] if k not in exist]:
            del mine["walks_left_out"][k]
        now = unnamed(platform)
        if sum(now.values()) <= mine["unnamed"]["total"]:
            mine["unnamed"] = {"total": sum(now.values()), "files": dict(sorted(now.items()))}
    LEDGER.write_text(json.dumps(book, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def changed(platform):
    """What changed in the app since the last check that said yes: the night reads each one and
    asks whether a test checks the NEW behaviour. A commit without a test comes first."""
    runs = json.loads((ROOT / "data" / "release-checks.json").read_text(encoding="utf-8"))["runs"]
    last = next((r for r in runs if r["ready"] and r["platform"] in (platform, "both")), None)
    if not last:
        print(f"no check of {platform} ever said yes")
        return
    app = str(PLACES[platform]["app"].relative_to(ROOT)) + "/"
    tests = [str(PLACES[platform][k].relative_to(ROOT)) + "/" for k in ("walks", "units")]
    log = subprocess.run(["git", "log", "--no-merges", "--format=%x00%h %s", "--name-only",
                          f"{last['commit']}..HEAD", "--", platform], cwd=ROOT, capture_output=True, text=True)
    if log.returncode != 0:
        print(f"commit {last['commit']} of {last['run']} is not in this checkout; git fetch first")
        return
    rows = []
    for block in log.stdout.split("\0")[1:]:
        title, *names = [l for l in block.splitlines() if l.strip()]
        code = [n for n in names if n.startswith(app) and n.endswith((".swift", ".kt"))]
        if code:
            rows.append((any(n.startswith(t) for n in names for t in tests), title, code))
    print(f"{platform}: {len(rows)} app commit(s) since {last['run']} ({last['commit']}) said yes")
    for tested, title, code in sorted(rows, key=lambda r: r[0]):
        print(f"{'test in it' if tested else 'NO TEST   '}  {title}")
        print("            " + ", ".join(pathlib.Path(c).name for c in code[:6]) + (" ..." if len(code) > 6 else ""))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tidy", action="store_true")
    ap.add_argument("--changed", choices=list(PLACES))
    a = ap.parse_args()
    if a.changed:
        changed(a.changed)
        return 0
    if a.tidy:
        tidy()
    bad = check()
    for b in bad:
        print(b)
    if not bad:
        book = ledger()
        print("release coverage ok: " + "; ".join(
            f"{p} {len(walks(p))} walks, {len(screens(p))} pages, {len(controls(p))} named controls, "
            f"{len(book[p]['open'])} still open" for p in PLACES))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
