#!/usr/bin/env python3
"""Rounds of made-up people for the trees-nearby notifications (drafts/push-keuring.md).

python3 scripts/push_rounds.py --seed 1 [--people 100]   -> out/push/rounds/1.json, 1-judge.json, 1.html
python3 scripts/push_rounds.py --phone 1 --udid <udid> [--n 6]   the longest ones on a simulator's lock screen

Nobody here is real: a person is a spot near or far from our trees and a rhythm.
English only, until Hidde says otherwise (2026-12-21). A seed is used once: a
new round is a new seed. 1.html is every message at a phone's width; 1-judge.json
is what a judge may see, without the kind or the rule that made it.
"""
import argparse, collections, datetime, html, json, math, os, random, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import push_send as P
import push_trees as T

OUT = "out/push/rounds"
APP = "app.ancienttrees.AncientTrees"
UTC = datetime.timezone.utc
ZONE = {"United States": "America/New_York", "United Kingdom": "Europe/London", "Ireland": "Europe/Dublin",
        "Australia": "Australia/Sydney", "Canada": "America/Toronto", "New Zealand": "Pacific/Auckland"}
ABROAD = {"Netherlands": "Europe/Amsterdam", "Germany": "Europe/Berlin", "Portugal": "Europe/Lisbon",
          "Italy": "Europe/Rome", "Spain": "Europe/Madrid", "France": "Europe/Paris", "Sweden": "Europe/Stockholm"}


def spots(cat, r, n):
    """City, town and countryside in equal parts, one in five without a location."""
    home = [t for t in cat.values() if t["country"] in ZONE]
    away = [t for t in cat.values() if t["country"] in ABROAD]
    for i in range(n):
        t = r.choice(away if i % 5 == 4 else home)
        sort, far = [("city", 5), ("town", 25), ("country", 80), ("country", 150)][i % 4]
        a, d = r.random() * 2 * math.pi, far * (.3 + .7 * r.random())
        lat = t["at"][0] + d * math.cos(a) / 111
        lon = t["at"][1] + d * math.sin(a) / (111 * math.cos(math.radians(t["at"][0])))
        yield {"n": i, "sort": "no location" if i % 5 == 2 else sort, "country": t["country"],
               "place": None if i % 5 == 2 else (round(lat, 1), round(lon, 1)),
               "tz": (ZONE | ABROAD)[t["country"]],
               "opens": i % 3, "saved": [r.choice([x["id"] for x in cat.values()])] if i % 7 == 0 else []}


def play(p, cat, new, opens, names, start, days=200):
    s, seen, out = {"nearby": True, "nearby_at": start.isoformat(), "sent_at": []}, start, []
    for d in range(1, days):
        now = start + datetime.timedelta(days=d)
        if p["opens"] and d % (40 if p["opens"] == 1 else 11) == 0:
            seen = now - datetime.timedelta(hours=3)
        got, note = T.turn(s, now, seen.isoformat(), {"place": p["place"], "saved": p["saved"], "own": [], "tz": p["tz"]},
                           {"trees": cat, "new": {i: now - datetime.timedelta(days=2) for i, at in new.items() if at == d // 14}, "opens": opens}, P.when)
        if note:
            s.update(note)
        if got:
            said = T.title_and_body(got, "en", names, miles=p["country"] in ("United States", "United Kingdom"))
            if not said:  # nothing that can be said in the short form: nothing goes out
                continue
            title, body = said
            t = cat.get(got["id"]) or {}
            out.append({"person": p["n"], "sort": p["sort"], "lives_near": p["place"], "country": p["country"], "day": d,
                        "kind": got["kind"], "km": got["km"] and round(got["km"]), "tree": got["id"], "tree_name": t.get("name"),
                        "tree_place": t.get("place"), "photo": t.get("image"), "title": title, "body": body})
    return out


def faults(m):
    out = []
    if len(m["title"]) > (T.EN_BARE if m["kind"] == "no_photo" else T.EN_TITLE):
        out.append("title over 34 characters")
    if len(m["body"]) > 80:
        out.append("body over 80 characters")
    if "near you" in (m["title"] + m["body"]).lower():
        out.append("says near you")
    return out


def run(seed, people):
    r = random.Random(seed)
    cat, names, opens = T.trees(), P.titles(), T.popular()
    pictured = sorted(i for i, t in cat.items() if t["photo"] and t["open"])
    new = {i: r.randint(0, 14) for i in r.sample(pictured, len(pictured) // 8)}
    start = datetime.datetime(2026, 12, 21, 12, tzinfo=UTC) + datetime.timedelta(days=r.randint(0, 364))
    all_, none = [], 0
    for p in spots(cat, r, people):
        got = play(p, cat, new, opens, names, start)
        none += not got
        all_ += got
    os.makedirs(OUT, exist_ok=True)
    for i, m in enumerate(all_):
        m["id"], m["faults"] = f"{seed}-{i}", faults(m)
    json.dump(all_, open(f"{OUT}/{seed}.json", "w"), indent=1, ensure_ascii=False)
    once = list({(m["title"], m["body"]): m for m in all_}.values())  # the same words for two people: judged once
    longest = sorted(once, key=lambda m: -len(m["title"]) - len(m["body"]))[:20]
    rest = [m for m in once if m not in longest]
    shuffled = r.sample(r.sample(rest, min(100, len(rest))) + longest, min(100, len(rest)) + len(longest))
    see = ("id", "title", "body")  # what is on the phone, nothing more (drafts/push-keuring-judge.md)
    json.dump([{k: m[k] for k in see} for m in shuffled], open(f"{OUT}/{seed}-judge.json", "w"), indent=1, ensure_ascii=False)
    e = lambda x: html.escape(str(x or ""))
    cards = "".join(f'<p>{e(m["id"])} · {e(m["sort"])} · {e(m["country"])} · day {m["day"]}</p><div><b>{e(m["title"])}</b><span>{e(m["body"])}</span></div>' for m in all_)
    open(f"{OUT}/{seed}.html", "w").write("<!doctype html><meta charset=utf-8><style>body{background:#dcd9cd;font:16px/1.25 -apple-system;margin:20px}"
        "p{font-size:12px;margin:14px 0 4px}div{width:363px;background:#fff;border-radius:22px;padding:12px 60px 12px 62px;box-sizing:border-box}"
        "b,span{display:block}b{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}span{display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden}</style>" + cards)
    bad = collections.Counter(f for m in all_ for f in m["faults"])
    print(f"seed {seed}: {people} people, {len(all_)} messages, {none} people got none")
    print("kinds", dict(collections.Counter(m["kind"] for m in all_)))
    print("faults a machine sees", dict(bad))


def phone(seed, udid, n):
    """Longest first: what survives these survives the rest. No photo: simctl never starts the photo extension."""
    ms = sorted(json.load(open(f"{OUT}/{seed}.json")), key=lambda m: -len(m["title"]) - len(m["body"]))[:n]
    for i, m in enumerate(ms):
        json.dump({"aps": {"alert": {"title": m["title"], "body": m["body"]}}}, open(f"{OUT}/n.apns", "w"))
        subprocess.run(["xcrun", "simctl", "push", udid, APP, f"{OUT}/n.apns"], check=True, capture_output=True)
        time.sleep(2)
        shot = f"{OUT}/{seed}-phone-{i}.png"
        subprocess.run(["xcrun", "simctl", "io", udid, "screenshot", shot], check=True, capture_output=True)
        print(shot, m["id"], "|", m["title"], "|", m["body"])


def page(seed, weakest, out="out/push/keuring.html"):
    """Hidde's one page: 20 messages drawn by chance from a judged seed and the weakest five,
    as an iPhone lock screen shows them, with the judge's word under the weak ones."""
    import base64
    ms = list({(m["title"], m["body"]): m for m in json.load(open(f"{OUT}/{seed}.json"))}.values())
    why = {}
    for line in open(f"{OUT}/{seed}-verdicts.jsonl"):
        if line.strip():
            v = json.loads(line)
            why[v["id"]] = v
    weak = [m for m in ms if m["id"] in weakest]
    one = list({m["tree"]: m for m in ms if m["id"] not in weakest}.values())  # each tree once
    drawn = random.Random(seed * 7).sample(one, 20)
    icon = base64.b64encode(open("ios/AncientTrees/AncientTrees/Assets.xcassets/AppIcon.appiconset/AppIcon.png", "rb").read()).decode()
    e = html.escape

    def card(m, note=""):
        return (f'<div class=n><em></em><div><p><b>{e(m["title"])}</b><i>now</i></p>'
                f'<span>{e(m["body"])}</span></div></div>' + (f'<small>{e(note)}</small>' if note else ""))
    return open(out, "w").write((
        "<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width'><title>Boommeldingen, Engels</title><style>"
        "body{margin:0;background:#e8e4d8;font:15px/1.35 -apple-system,system-ui;color:#22301c}main{max-width:900px;margin:auto;padding:24px}"
        "h1{font-size:22px;margin:0 0 4px}h2{font-size:16px;margin:28px 0 10px}.lead{margin:0 0 16px;color:#556}"
        ".phone{background:linear-gradient(160deg,#2f6f73,#0c2a4a 55%,#0a1b2c);border-radius:36px;padding:18px 14px;display:flex;flex-direction:column;gap:9px}"
        ".grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(380px,1fr));gap:18px}"
        ".n{display:flex;gap:11px;background:rgba(40,60,60,.55);backdrop-filter:blur(10px);border:1px solid rgba(255,255,255,.12);border-radius:22px;padding:11px 14px;color:#f2f4f2;width:363px;box-sizing:border-box}"
        ".n em{width:38px;height:38px;border-radius:9px;flex:none;margin-top:2px;background:url(data:image/png;base64,ICON) center/cover}.n div{min-width:0;flex:1}.n p{margin:0;display:flex;gap:8px}"
        ".n b{font-size:14.6px;letter-spacing:-.15px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;flex:1}.n i{font-style:normal;color:#b9c4c4;font-size:13px}"
        ".n span{display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden}"
        "small{color:#f3d9b0;font-size:12.5px;margin:-4px 6px 6px}ul{padding-left:20px}li{margin:4px 0}</style><main>"
        "<h1>Boommeldingen in het Engels, na vijf keuringsrondes</h1>"
        "<p class=lead>Zo staan ze op het vergrendelscherm van een iPhone 17 Pro. Titel: wat er bijzonder is. Eronder: waar de boom staat en één vraag.</p>"
        "<h2>Twintig, door het script willekeurig gekozen uit de laatste ronde</h2><div class='phone grid'>"
        + "".join(card(m) for m in drawn) +
        "</div><h2>De vijf zwakste, met wat de keurder zei</h2><div class=phone>"
        + "".join(card(m, why.get(m["id"], {}).get("why", "")) for m in weak) +
        "</div><h2>Kort</h2><ul>"
        "<li>Vijf rondes van 100 nieuwe mensen elk, steeds een nieuwe keurder: 87, 90, 88, 85 en 98 van de 120 goedgekeurd. Nooit twee rondes foutloos, dus gestopt zoals afgesproken.</li>"
        "<li>Afgekeurd en opgelost: \u2018Know a tree worth a visit?\u2019 (gaat over de app), alleen een grote stad zonder boomnaam, \u2018An oak needs a photo\u2019 zonder naam, raadseltitels, verkeerde plekken.</li>"
        "<li>Nog zwak: de keurders spreken elkaar tegen over \u201825 miles from Nottingham\u2019 (de ene vindt het nodig, de laatste creepy), en vragende titels als \u2018De Soto met Native Americans here?\u2019.</li>"
        "<li>Jouw eigen \u2018In Assen. Will you stop by one day?\u2019 werd 14 van de 14 keer afgekeurd als klusje; \u2018Could yours be its first photo?\u2019 kwam overal door. Valkenstijn (36 tekens) past niet op de regel naast \u2018now\u2019.</li>"
        "<li>Bomen uit een ander land gaan niet meer, uit het eigen land hooguit eens per maand (was twee weken). %d bomen zonder goede korte titel krijgen geen bericht. Hoe vaak is jouw beslissing.</li>"
        "</ul></main>").replace("ICON", icon).replace("%d bomen", "%d bomen" % sum(1 for i in T.lines() if not T.trees()[i]["titled"])))


def people_page(seed, out="out/push/keuring.html", n=6):
    """Hidde's page for the templates (2026-12-21): whole series per person, so repetition shows."""
    import base64
    import collections
    ms = json.load(open(f"{OUT}/{seed}.json"))
    by = collections.defaultdict(list)
    for m in ms:
        by[m["person"]].append(m)
    rng = random.Random(seed)
    english = [p for p in sorted(by) if by[p][0]["country"] in ("United Kingdom", "United States", "Ireland", "Australia", "Canada", "New Zealand")]
    picked = rng.sample(english, min(n, len(english)))
    icon = base64.b64encode(open("ios/AncientTrees/AncientTrees/Assets.xcassets/AppIcon.appiconset/AppIcon.png", "rb").read()).decode()
    e = html.escape
    near = lambda m: (m["lives_near"] and T.nearest_known(tuple(m["lives_near"]), 60)) or "een onbekende plek, alleen het land"

    def card(m):
        return (f'<div class=n><em></em><div><p><b>{e(m["title"])}</b><i>dag {m["day"]}</i></p>'
                f'<span>{e(m["body"])}</span></div></div>')
    blocks = "".join(f'<h2>Iemand bij {e(near(by[p][0]))} ({e(by[p][0]["country"])})</h2><div class=phone>'
                     + "".join(card(m) for m in by[p][:8]) + "</div>" for p in picked)
    return open(out, "w").write((
        "<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width'><title>Boommeldingen, Engels</title><style>"
        "body{margin:0;background:#e8e4d8;font:15px/1.35 -apple-system,system-ui;color:#22301c}main{max-width:900px;margin:auto;padding:24px}"
        "h1{font-size:22px;margin:0 0 4px}h2{font-size:16px;margin:28px 0 10px}.lead{margin:0 0 16px;color:#556}"
        ".phone{background:linear-gradient(160deg,#2f6f73,#0c2a4a 55%,#0a1b2c);border-radius:36px;padding:18px 14px;display:flex;flex-direction:column;gap:9px;max-width:400px}"
        ".n{display:flex;gap:11px;background:rgba(40,60,60,.55);border:1px solid rgba(255,255,255,.12);border-radius:22px;padding:11px 14px;color:#f2f4f2;width:363px;box-sizing:border-box}"
        ".n em{width:38px;height:38px;border-radius:9px;flex:none;margin-top:2px;background:url(data:image/png;base64,ICON) center/cover}"
        ".n div{min-width:0;flex:1}.n p{margin:0;display:flex;gap:8px}"
        ".n b{font-size:14.6px;letter-spacing:-.15px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;flex:1}.n i{font-style:normal;color:#b9c4c4;font-size:13px}"
        ".grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(400px,1fr));gap:18px}ul{padding-left:20px}li{margin:4px 0}</style><main>"
        "<h1>Boommeldingen in het Engels: wat één persoon krijgt</h1>"
        "<p class=lead>Zes willekeurige mensen in Engelstalige landen, hun eerste meldingen op volgorde (dag na installeren). Geen persoonlijke meldingen erbij: die gaan voor en schuiven deze een week op.</p>"
        "<div class=grid>" + blocks + "</div><h2>Kort</h2><ul>"
        "<li>Vijf vaste sjablonen (hoeveel bomen om je heen, nieuw op de kaart, weeknieuws, op hun mooist, oud) plus een verhaal waar een titel bestaat. Niets per boom te schrijven.</li>"
        "<li>Vier keuringsrondes: 92, 99, 102, 105 van 120 goed. Een vraag komt hooguit eens per vier meldingen, nooit twee keer dezelfde.</li>"
        "<li>Nog zwak: wie ver van onze bomen woont, krijgt vooral bomen van ver uit het eigen land.</li>"
        "</ul></main>").replace("ICON", icon))


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--seed", type=int)
    a.add_argument("--people", type=int, default=100)
    a.add_argument("--phone", type=int)
    a.add_argument("--udid")
    a.add_argument("--n", type=int, default=6)
    a.add_argument("--page", type=int, help="the page for Hidde from this judged seed")
    a.add_argument("--weakest", nargs="*", default=[])
    a.add_argument("--series", type=int, help="Hidde's page: whole series per person from this seed")
    a = a.parse_args()
    if a.series is not None:
        people_page(a.series)
    elif a.page is not None:
        page(a.page, a.weakest)
    elif a.phone is not None:
        phone(a.phone, a.udid, a.n)
    else:
        run(a.seed, a.people)
