"""press_map.py: the title match, the interest score and the tree goal. No network, no private files."""
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import press_map as x  # noqa: E402


def row(outlet, to="a@example.com"):
    return {"outlet": outlet, "to": to}


def main():
    ind = ["irish independent", "independent.ie"]
    assert x.is_title(row("Irish Independent (somebody)"), ind)
    assert x.is_title(row("News", "a@news.independent.ie"), ind)
    assert not x.is_title(row("Offaly Independent", "a@offalyindependent.ie"), ind)
    assert not x.is_title(row("freelance (Der Spiegel)"), ["der spiegel"])
    assert not x.is_title(row("Der Tagesspiegel", "a@tagesspiegel.de"), ["spiegel.de"])
    assert x.interest("US", 335, 300) > x.interest("FR", 68, 70) > x.interest("LU", 0.67, 3)
    assert x.interest("IN", 1450, 40) < x.interest("XX", 1450, 40)
    # The score is potential only: people, income and culture, never what we did there.
    assert x.potential(335, 86000, 5) == [40, 35, 25]
    assert sum(x.potential(124, 33800, 5)) > sum(x.potential(52, 36000, 4)) > sum(x.potential(24, 14000, 4))
    with open(os.path.join(x.ROOT, "data", "press-dry.json"), encoding="utf-8") as f:
        dry = json.load(f)["dry"]
    assert dry and all(d["date"] and d["note"] for d in dry.values())
    assert x.tree_goal(0.6) == 20 and x.tree_goal(335) == 100
    assert x.mail_goal(0.6) == 10 and x.mail_goal(124) == 55 and x.mail_goal(1450) == 60
    # LinkedIn: mail first, then a week, then him; each person once.
    x.pm.linkedin_log = lambda: {"people": {"Done": {"sent": "2026-12-08", "market": "NL"}}}
    x.pm.linkedin_people = lambda: [{"country": "GB", "name": "No Mail", "linkedin_url": "https://l/in/a"},
                                    {"country": "CA", "name": "Said No"}]
    x.pm.linkedin_gone = lambda: set()
    x.pm.today = lambda: "2026-12-24"
    x.refused = lambda: {"no@paper.com"}
    r = {"to": "", "answer": "", "url": None, "note": None, "outlet": "Paper"}
    got = x.linkedin({"GB": [dict(r, name="Old", state="gemaild", date="2026-12-10"),
                             dict(r, name="Fresh", state="gemaild", date="2026-12-21"),
                             dict(r, name="Held", state="klaar", date=""),
                             dict(r, name=None, to="no@paper.com", outlet="Paper, Said No", state="gemaild",
                                  date="2026-12-03"),
                             dict(r, name="No Mail", state="klaar", date="")]})
    when = {p["name"]: p["when"] for people in got.values() for p in people}
    assert when == {"Old": "nu", "Fresh": "mail", "Held": "mail", "No Mail": "mail", "Done": "gedaan"}, when
    # Quality counts big titles and their writers only; radio never reaches his list.
    here, gone = {"state": "klaar"}, {"state": "ontbreekt"}
    assert x.quality([here] * 7 + [gone] * 3, 8, 8) == "sterk"
    assert x.quality([here] * 5 + [gone] * 5, 4, 8) == "redelijk"
    assert x.quality([here] * 9 + [gone], 0, 8) == "zwak" and x.quality([], 9, 8) == "zwak"
    for name in ("Radio Kraków", "KUOW", "CBC Radio, Ideas", "NPR Short Wave"):
        assert x.pm.is_radio(name), name
    for name in ("Radio-Canada Québec", "Desert Companion (Nevada Public Radio magazine)", "Le Monde", "WELT"):
        assert not x.pm.is_radio(name), name
    # Makers: best fit first, then reach; what we sent comes from the log; a no stays a no.
    with tempfile.TemporaryDirectory() as tmp:
        os.makedirs(os.path.join(tmp, "data"))
        people = [{"name": "Big", "country": "US/Canada", "fit": 2, "reach": "909K+ readers (2026)", "example": "Old oak (2026-12-01), https://b.com/oak", "contact": "reply to the newsletter", "already_mailed": "2026-10-16"},
                  {"name": "Trees", "country": "US", "fit": 1, "reach_n": 20000, "contact": "me@trees.com"},
                  {"name": "Held", "country": "UK", "fit": 1, "reach_n": 90000, "contact": "held@b.com", "already_mailed": False},
                  {"name": "No", "country": "GB", "fit": 1, "contact": "no@paper.com"},
                  {"name": "Wrote", "country": "NL", "fit": 3, "published": "2026-12-25", "contact": "no@paper.com"},
                  {"name": "Gone", "country": "GB", "fit": 1, "status": "dropped"}]
        for name, doc in (("outreach-creators", {"people": people}),
                          ("outreach-sent", {"sent": [{"to": "Me@trees.com", "date": "2026-12-01"}]})):
            with open(os.path.join(tmp, "data", name + ".json"), "w", encoding="utf-8") as f:
                json.dump(doc, f)
        x.pm.ready_batches = lambda: [("p", {"mails": [{"to": "held@b.com"}]})]
        x.ROOT = tmp
        made = x.creators()
    assert [c["name"] for c in made] == ["Held", "Trees", "Big", "Wrote"], made
    assert made[0]["country"] == "GB" and made[2]["country"] == "US" and made[2]["reach"] == 909000
    assert made[2]["example"] == {"title": "Old oak (2026-12-01)", "url": "https://b.com/oak"}
    assert x.reach_number("79,000+ readers") == 79000 and x.reach_number("3.35M") == 3350000 and not x.reach_number(None)
    assert made[1]["mailed"] == "2026-12-01" and made[0]["ready"] and not made[0]["mailed"]
    assert made[2]["mailed"] == "2026-10-16"       # sent to another address of theirs
    import private_store
    mine, theirs = {"people": [{"name": "A", "fit": 1}]}, {"people": [{"name": "A"}, {"name": "B"}]}
    both = json.loads(private_store.merged("data/outreach-creators.json", json.dumps(mine), json.dumps(theirs)))
    assert both["people"] == [{"name": "A", "fit": 1}, {"name": "B"}], both
    print("press map: ok")


if __name__ == "__main__":
    main()
