"""Copyright notices (Hidde, 2026-12-06): a take-down removes the photograph
from every tree that shows it, lead or strip, a rejected claim puts it back,
and a second upheld claim on one account withholds its photographs.
No network; files only in a temporary folder. python3 scripts/test_copyright_claims.py"""
import datetime
import json
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import copyright_claims as cc
import sightings_publish

fails = []


def expect(name, ok):
    print(("ok   " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)


tmp = tempfile.mkdtemp()
cities = os.path.join(tmp, "cities")
os.makedirs(cities)
cc.CITIES = cities
cc.LEDGER = os.path.join(tmp, "claims.json")
cc.WITHHELD = os.path.join(tmp, "withheld.json")
json.dump({"people": {}}, open(cc.WITHHELD, "w"))
dropped = []
sightings_publish.drop_vendored = lambda u: dropped.append(u) or 0
cc.original = lambda u, manifest=None: u
real_drop_own_files, real_mark_reader_leads = cc.drop_own_files, cc.mark_reader_leads
cc.drop_own_files = lambda u, photos_dir=None: []
cc.mark_reader_leads = lambda s, leads_path=None: 0

# The two file helpers, on their own temporary folders.
pd = os.path.join(tmp, "photos")
os.makedirs(pd)
for f in ("t_001-a.jpg", "t_001-a-250.jpg", "t_002-b.jpg"):
    open(os.path.join(pd, f), "w").write("x")
gone = real_drop_own_files("https://ancienttrees.app/photos/t_001-a.jpg", pd)
expect("our file and its card copy go", sorted(gone) == ["t_001-a-250.jpg", "t_001-a.jpg"])
expect("another file stays", os.path.exists(os.path.join(pd, "t_002-b.jpg")))
lp = os.path.join(tmp, "leads.json")
json.dump({"leads": [{"sighting_id": "abcdefab-0000-0000-0000-000000000001"}, {"sighting_id": "other"}]}, open(lp, "w"))
n = real_mark_reader_leads(["abcdefab-0000-0000-0000-000000000001-extra-1"], lp)
marked = json.load(open(lp))["leads"]
expect("the reader's lead says why its photo is off", n == 1 and marked[0]["photo_unused"] == "waits_for_their_yes"
       and "photo_unused" not in marked[1])

A = "https://ancienttrees.app/photos/x_001-reader.jpg"
B = "https://upload.wikimedia.org/commons/a.jpg"
C = "https://ancienttrees.app/photos/x_002-reader.jpg"
city = {"trees": [
    {"id": "x_001", "photo": {"url": B, "license": "CC BY 3.0", "attribution": "Someone", "status": "approved"},
     "photos": [{"url": A, "sighting_id": "s-1", "contributor_user_id": "p_abc", "source": "contributor"}]},
    {"id": "x_002", "photo": {"url": A, "license": "Provided", "attribution": "A visitor", "status": "approved",
                              "sighting_id": "s-1", "contributor_user_id": "p_abc", "source": "contributor"}},
    {"id": "x_003", "photo": {"url": C, "license": "Provided", "attribution": "A visitor", "status": "approved",
                              "sighting_id": "s-2", "contributor_user_id": "p_abc", "source": "contributor"}},
]}
json.dump(city, open(os.path.join(cities, "x.json"), "w"))

c1 = cc.take_down("41", A, today="2026-12-06", k=None)
after = json.load(open(os.path.join(cities, "x.json")))["trees"]
expect("the strip copy goes", "photos" not in after[0])
expect("the lead elsewhere becomes missing", after[1]["photo"]["status"] == "missing" and not after[1]["photo"]["url"])
expect("another photograph stays", after[0]["photo"]["url"] == B and after[2]["photo"]["url"] == C)
expect("both trees are named", c1["trees"] == ["x/x_001", "x/x_002"])
expect("the account is its code", c1["accounts"] == ["p_abc"])
expect("our copy is deleted", dropped == [A])

try:
    cc.take_down("42", "https://example.com/nothing.jpg", k=None)
    expect("an unknown url refuses", False)
except SystemExit:
    expect("an unknown url refuses", True)

cc.decide(c1["id"], "rejected", "the sender showed the original file")
cc.restore(c1["id"])
back = json.load(open(os.path.join(cities, "x.json")))["trees"]
expect("a rejected claim restores the strip", (back[0].get("photos") or [{}])[0].get("url") == A)
expect("a rejected claim restores the lead", back[1]["photo"]["url"] == A)

c2 = cc.take_down("43", A, today="2026-12-06", k=None)
expect("one upheld claim withholds nothing", cc.decide(c2["id"], "upheld", "theirs") == [])
c3 = cc.take_down("44", C, today="2026-12-07", k=None)
expect("a second upheld claim withholds the account", cc.decide(c3["id"], "upheld", "theirs") == ["p_abc"])
expect("withheld file names the code", "p_abc" in json.load(open(cc.WITHHELD))["people"])

now = datetime.datetime(2026, 12, 8, 12, tzinfo=datetime.timezone.utc)
rows = [{"id": 50, "created_at": "2026-12-07T09:00:00Z"}, {"id": 51, "created_at": "2026-12-08T09:00:00Z"},
        {"id": 43, "created_at": "2026-12-01T09:00:00Z"}]
lines = cc.late(rows, cc.ledger(), now=now)
expect("a notice over 24 h without a take-down is late", any("notice 50" in l for l in lines))
expect("a fresh notice is not late", not any("notice 51" in l for l in lines))
expect("a notice with a claim is not late", not any("notice 43" in l for l in lines))
expect("the notice mark is read", cc.is_notice_text("Copyright notice\nName: x") and not cc.is_notice_text("Delete me"))

print("%d failed" % len(fails) if fails else "all passed")
sys.exit(1 if fails else 0)
