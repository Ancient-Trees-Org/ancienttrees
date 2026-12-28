"""Tests for scripts/weekly_mail.py: no network, nothing sent.
python3 scripts/test_weekly_mail.py"""
import base64
import datetime
import html
import os
import json
import re
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import weekly_mail as w

ROOT = Path(__file__).resolve().parent.parent
UTC = datetime.timezone.utc
fails = []


def ok(name, cond, got=""):
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f": {got!r}"))
    if not cond:
        fails.append(name)


def ams(d, h):
    return datetime.datetime(2026, 12, d, h, 5, tzinfo=w.AMS)


# when
keep, w.START = w.START, "2026-12-18"
no, yes = (lambda p: False), (lambda p: True)
ok("due Friday 17:05", w.due(ams(18, 17), no))
ok("not due Friday 16:05", not w.due(ams(18, 16), no))
ok("not due Thursday", not w.due(ams(17, 18), no))
ok("not due once it went", not w.due(ams(18, 17), yes))
ok("the week's Friday", w.issue_day(ams(20, 9)) == "2026-12-18", w.issue_day(ams(20, 9)))
ok("a missed Friday rings on Saturday", w.missed(ams(19, 9), no) == "2026-12-18")
ok("and not while the evening still runs", w.missed(ams(18, 18), no) is None)
w.START = "2026-12-25"
ok("nothing before the first Friday", not w.due(ams(18, 17), no) and w.missed(ams(19, 9), no) is None)
w.START = None
ok("and never while the switch is off", w.missed(ams(19, 9), no) is None and not w.due(ams(18, 17), no))
w.START = keep

# language: every sentence a person can have ticked or pressed
said = {"de": ["Unsere wöchentliche Baum-Mail und Produktneuigkeiten erhalten", "Wöchentliche Baum-Mail"],
        "nl": ["Ontvang onze wekelijkse boommail en productupdates"], "en": ["Weekly tree mail", "", None],
        "fr": ["Recevoir notre e-mail hebdomadaire sur les arbres et les nouveautés"],
        "es": ["Recibir nuestro correo semanal sobre árboles y las novedades del producto", "Correo semanal de árboles"],
        "it": ["Ricevi la nostra mail settimanale sugli alberi e le novità del prodotto"],
        "pt": ["Receber o nosso email semanal de árvores e as novidades do produto", "E-mail semanal de árvores"],
        "ja": ["毎週の木のメールとアプリの最新情報を受け取る"],
        "ko": ["주간 나무 메일과 제품 소식 받기", "주간 나무 메일"]}
for lang, all_said in said.items():
    for s in all_said:
        ok(f"{lang}: {(s or 'nothing')[:30]}", w.lang_of(s) == lang, w.lang_of(s))
src = (ROOT / "site/src/lib/signin-strings.ts").read_text(encoding="utf-8")
boxes = re.findall(r'mailBox: "([^"]+)"', src)
ok("the website's eight boxes give eight languages", {w.lang_of(b) for b in boxes} == set(w.LANGS) - {"ko"}, [(w.lang_of(b), b) for b in boxes])
# The apps' own words beside the switch (2026-12-22): a new wording that drops a mark mails people in English.
apps = {"en": "Get our weekly tree mail and product updates"}
apps.update({l: v["stringUnit"]["value"] for l, v in json.loads((ROOT / "ios/AncientTrees/AncientTrees/Localizable.xcstrings").read_text(encoding="utf-8"))["strings"]["Get our weekly tree mail and product updates"]["localizations"].items()})
for lang in w.LANGS:
    droid = (ROOT / "android/app/src/main/res" / ("values" if lang == "en" else "values-" + lang) / "strings_profile.xml").read_text(encoding="utf-8")
    ok(f"both phones' switch in {lang}", {w.lang_of(apps[lang]), w.lang_of(re.search(r'name="mail_box">([^<]+)', droid)[1])} == {lang}, apps[lang])
page = (ROOT / "site/src/pages/account/unsubscribe.astro").read_text(encoding="utf-8")
again = dict(re.findall(r'^  (\w\w): \{ .*?again: "([^"]+)"', page, re.M))
ok("the unsubscribe page speaks all nine", set(again) == set(w.LANGS), list(again))
for lang, words in again.items():
    ok(f"turned back on in {lang} stays {lang}", w.lang_of(words) == lang, words)


# the week and the choice
def tree(i, city="Bath", country="United Kingdom", hearts=0, lat=51.0, lng=0.0):
    return dict(key=f"k{i}", id=f"t{i}", name=f"Oak <{i}>", city=city, country=country, hearts=hearts, lat=lat, lng=lng,
                url=f"/bath/oak-{i}", photo="https://x/p.jpg", at="2026-12-17T10:00:00", user=f"u{i}",
                who="Ann" if i % 2 else None, face=None, approved=True)


now = datetime.datetime(2026, 12, 18, 16, tzinfo=UTC)
row = dict(kind="tree", hidden=False, photo_url="p", published_at="2026-12-17T10:00:00.71569+00:00")
pub = {f"t{i}": tree(i) for i in range(5)}
pub["t3"]["approved"] = False
rows = [dict(row, key="a", tree_id="t0", user_id="x"), dict(row, key="b", tree_id="t0", user_id="x"),
        dict(row, key="c", tree_id="t1", user_id="x", published_at="2026-12-01T10:00:00+00:00"),
        dict(row, key="d", tree_id="t2", user_id="us"), dict(row, key="e", tree_id="t3", user_id="x"),
        dict(row, key="f", tree_id="gone", user_id="x"), dict(row, key="g", tree_id="t4", user_id="x", kind="photo")]
got = [t["key"] for t in w.week(rows, pub, now, lambda u: u == "us")]
ok("one strangers' tree: no double, old, ours, unapproved, unpublished or plain photo", got == ["a"], got)

ts = [tree(i, city=f"C{i % 7}", country="Italy" if i > 7 else "United Kingdom", hearts=i) for i in range(12)]
best, fit, focus = w.choose(ts, {"best": ["k3", "nobody"], "skip": ["k11"], "focus": {"k3": [0.2, 0.3], "k4": ["x", 1]}})
ok("a thin pick is filled to six, its own first", len(best) == 6 and best[0]["key"] == "k3", [b["key"] for b in best])
ok("one per place", len({b["city"] for b in best}) == 6)
ok("skipped is nowhere", "k11" not in {t["key"] for t in best + fit})
ok("a broken focus is dropped", focus == {"k3": [0.2, 0.3]}, focus)
ok("no pick at all still gives six", len(w.choose(ts, {})[0]) == 6 and len(w.choose(ts, None)[0]) == 6)

names = {"GB": {"en": "United Kingdom", "nl": "Verenigd Koninkrijk"}, "IT": {"en": "Italy", "nl": "Italië"}}
far = [tree(1, lat=10, lng=10), tree(2, lat=10.1, lng=10), tree(3, lat=51.1), tree(4, lat=51.2)]
ok("near wins over country", w.second_block(far, [(51, 0)], "GB", names) == ("near", [far[2], far[3]]))
near3 = far + [tree(5, lat=51.05)]
own = {near3[4]["id"]}
ok("their own new tree is not near them", w.second_block(near3, [(51.05, 0)], "GB", names, own) == ("near", [far[2], far[3]]))
ok("nor in their country", near3[4] not in (w.second_block(near3, [], "GB", names, own) or (0, []))[1])
rows_ = {"mail_consent?": [{"user_id": "u", "product": False}], "saves?": [{"user_id": "u", "tree_id": "s"}],
         "visited?": [{"user_id": "u", "tree_id": "v"}], "user_id,tree_id&tree_id=": [{"user_id": "u", "tree_id": "o"}]}
real_api, w.api = w.api, lambda path, *a, **k: next((v for q, v in rows_.items() if q in path), [])
ok("what they saved, visited or added is known", w.read_people("k", {})["u"]["known"] == {"s", "v", "o"})
w.api = real_api
ok("nobody's country without two trees", w.second_block(far, [], "IT", names) is None)
ok("country when nothing is near", w.second_block(far, [(0, 0)], "GB", names)[0] == "country")
ok("nothing known, no block", w.second_block(far, [], None, names) is None)

# what an issue did
at = "2026-12-18T16:10:00+00:00"
sent = [dict(user="a", at=at, trees=["t9"]), dict(user="b", at=at, trees=[])]
out = "\n".join(w.tally(sent, True, ["t1"], {"hearts": [("a", "t1", "2026-12-18T18:00:00"), ("a", "t9", "2026-12-18T18:00:00"), ("b", "t9", "2026-12-19T18:00:00"),
      ("b", "t1", "2026-12-18T10:00:00"), ("x", "t1", "2026-12-19T10:00:00"), ("b", "t1", "2026-12-30T10:00:00")]},
      [("b", "2026-12-18T17:00:00"), ("x", "2026-12-18T17:00:00")], 3, {"best": 4}, w.when("2026-12-25T16:10:00")))
ok("a heart counts once: a receiver's, on a tree of their own mail, after it, within the week", "hearts                 2 by 1 people (1 on the six, 1 on their own two)" in out, out)
ok("leavers among receivers only", "unsubscribed           1 (50.0%)" in out and "did something          1 (50%)" in out, out)

ok("taps per part", w.spots_line(["2026-12-25/best", "2026-12-25/all", "2026-12-25/best"]) == "3 (best 2, all 1)" and w.spots_line([]) == "0")
app = "\n".join(w.app_lines([("p", "best", "2026-12-25T17:00:00"), ("q", "all", "2026-12-25T18:00:00")],
                            [("p", "tree_opened", "2026-12-25T17:10:00"), ("p", "tree_opened", "2026-12-25T17:40:00"), ("p", "tree_opened", "2026-12-25T16:50:00"),
                             ("q", "directions", "2026-12-25T18:05:00"), ("z", "tree_saved", "2026-12-25T17:05:00")]))
ok("the app counts the half hour after the mail, on that phone", "2 (best 1, all 1) on 2 phones" in app and "1 trees opened, 0 trees saved, 1 asked" in app, app)
for f, word in (("ios/AncientTrees/AncientTrees/ContentView.swift", "mail_open"), ("android/app/src/main/java/app/ancienttrees/MainActivity.kt", "mail_open"), ("site/src/layouts/Base.astro", "mail_arrived")):
    ok(f"{f.split('/')[0]} counts a tap in the mail", word in (ROOT / f).read_text())
ok("our own accounts are not a result", [r["user"] for r in w.strangers(sent, lambda u: u == "a")] == ["b"])
ok("the knock may start the pick", 'allowed_bots: "github-actions[bot]"' in (ROOT / ".github" / "workflows" / "weekly-mail.yml").read_text())

# the mail, in every language
INN = w.load(str(ROOT / "data" / "mail-countries.json"), {})["in"]
ok("every country is said in all nine", all(set(v) == set(w.LANGS) for v in INN.values()))
D = dict(day="2026-12-18", count=12, best=best, fit=fit, images={}, names=names, titles={}, **{"in": INN})
for lang in w.LANGS:
    off = w.off_link("tok", lang)
    s, doc, text = w.render(D, dict(lang=lang, iso="GB", block=("country", fit[:2]), plus=True, off=off))
    bad = [x for x in ("—", "{n}", "{c}", "{a}", "<a>", "None", "apps.apple", "Oak <") if x in doc + s]
    ok(f"{lang}: clean, 12 in the subject", not bad and "12" in s, bad)
    ok(f"{lang}: unsubscribe in both parts", w.e(off) in doc and off in text)
    ok(f"{lang}: under Gmail's 102 KB cut", len(doc.encode()) < 100_000, len(doc.encode()))
    ok(f"{lang}: six hearts and two", doc.count("like=k") == 8, doc.count("like=k"))
s, doc, text = w.render(D, dict(lang="en", iso="GB", block=None, plus=False, off="https://x/off"))
ok("no block, no Plus when not for them", "New in" not in doc and "Plus" not in doc)
s, doc, _ = w.render(D, dict(lang="en", iso="GB", block=("country", fit[:2]), plus=False, off="x"))
ok("every tap says which issue and which part", all(x in doc for x in ("utm_campaign=2026-12-18&amp;utm_content=best", "utm_content=country", "utm_content=heart", "utm_content=all")) and doc.count("utm_content") == doc.count("utm_campaign"))
ok("a page that is not sent counts nothing", "posthog" not in doc)
D["seen"] = "2026-12-18"
one, two = (w.render(D, dict(lang="en", iso="GB", block=("country", fit[:2]), plus=False, off=f"https://x/{who}"))[1] for who in ("ann", "bob"))
D.pop("seen")
pix = [urllib.parse.parse_qs(urllib.parse.urlparse(html.unescape(re.search(r'<img src="(https://eu[^"]+)"', d)[1])).query) for d in (one, two)]
ok("an open says which issue and never who: two mails tell the same", pix[0]["data"] == pix[1]["data"] and json.loads(base64.b64decode(pix[0]["data"][0])) ==
   dict(api_key=w.PH_KEY, event="mail_seen", distinct_id="weekly-mail", properties={"issue": "2026-12-18", "$process_person_profile": False, "$geoip_disable": True, "$ip": None}), pix)
ok("each mail its own picture address, or Gmail counts one", pix[0]["r"] != pix[1]["r"])
ok("the open sits at the end, once", one.count("eu.i.posthog.com") == 1 and one.endswith('border:0"></body></html>'))
ok("the count goes to the app's own project", w.PH_KEY in (ROOT / "ios/AncientTrees/AncientTrees/Kit/Measure.swift").read_text())
import daily_digest
ok("the mail is never a phone in the digest", "'weekly-mail'" in daily_digest._ph_ours()[0])
ok("the report says a total, and what was never counted", "about 60 times" in w.seen_line("2027-01-01", 60) and "not counted" in w.seen_line("2026-12-25", None))
ok("the United Kingdom", "New in the United Kingdom" in doc)
ok("a private person is a visitor and has no link", "A visitor" in doc and "u=u0" not in doc and "u=u2" not in doc)
names.update(NL={"en": "Netherlands"}, LU={"en": "Luxembourg"})
_, doc, _ = w.render(D, dict(lang="nl", iso="NL", block=("country", fit[:2]), plus=False, off="x"))
ok("Nieuw in Nederland", "Nieuw in Nederland<" in doc)
_, doc, _ = w.render(D, dict(lang="nl", iso="KE", block=("country", fit[:2]), plus=False, off="x"))
ok("a country without its words reads your country", "Nieuw in jouw land<" in doc)
_, doc, _ = w.render(D, dict(lang="nl", iso="NL", block=("country", fit[:2]), plus=False, off="x"))
ok("a button to the country's page", "/netherlands?" in doc and "Alle bomen in Nederland<" in doc)
_, doc, _ = w.render(D, dict(lang="nl", iso="LU", block=("country", fit[:2]), plus=False, off="x"))
ok("no button to a page that is not there", "/luxembourg" not in doc)
_, doc, _ = w.render(D, dict(lang="nl", iso="NL", block=("near", fit[:2]), plus=False, off="x"))
ok("near goes to the map", "/nl/explore?" in doc)
ok("Korean links to pages that exist", w.page("/feed", "ko") == "/feed" and "/ko/" not in w.render(D, dict(lang="ko", iso="GB", block=("country", fit[:2]), plus=True, off="x"))[1])
ok("same words for every language", all(set(w.T[l]) == set(w.T["en"]) for l in w.LANGS))
m = w.message("a@b.c", "S", "<p>x</p>", "x", "https://x/off")
ok("a List-Unsubscribe header", m["List-Unsubscribe"] == "<https://x/off>")
ok("the switch is Hidde's", w.START is None or f"weekly tree mail starts {w.START}" in (ROOT / "DECISIONS.md").read_text(encoding="utf-8"))

print(f"\n{len(fails)} failed" if fails else "\nall fine")
sys.exit(1 if fails else 0)
