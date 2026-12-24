"""press_map.py: the title match, the interest score and the tree goal. No network, no private files."""
import os
import sys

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
    # The score: more people came is more, and a round of three days ago proves nothing yet.
    assert sum(x.bet("GB", 69, 53000, 3400, 1, 1, 5, "sterk")) > sum(x.bet("GB", 69, 53000, 300, 1, 1, 5, "sterk"))
    assert x.bet("JP", 124, 33800, 39, 0, 1, 3, "zwak")[1] > x.bet("JP", 124, 33800, 39, 1, 1, 3, "zwak")[1]
    assert x.bet("KR", 52, 36000, 7, 0, 0, .2, "zwak")[1] < x.bet("JP", 124, 33800, 39, 0, 1, 3, "zwak")[1]
    assert max(x.bet("US", 335, 86000, 99999, 9, 0, 9, "sterk")) == 40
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
    print("press map: ok")


if __name__ == "__main__":
    main()
