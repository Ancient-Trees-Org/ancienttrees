#!/usr/bin/env python3
"""Which tree, when, and the words. python3 scripts/test_push_trees.py"""
import datetime
import os
import re
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import push_trees as T  # noqa: E402
from push_send import when  # noqa: E402

UTC = datetime.timezone.utc
NOON = datetime.datetime(2026, 12, 18, 12, 0, tzinfo=UTC)
HOME = (52.1, 5.1)


def tree(i, north=0.0, **kw):
    """north: kilometres from home."""
    return {"id": i, "name": "The Oak of " + i, "at": (HOME[0] + north / 111.2, HOME[1]), "place": "Utrecht", "link": "/utrecht#tree=" + i,
            "age": 0, "best": {}, "species": "Pedunculate Oak (Quercus robur)", "genus": "Quercus", "photo": True, "visitor": False,
            "image": None, "line": True, "top": False, "dull": False, "leaf": False, "open": True,
            "titled": True, "country": "Netherlands"} | kw


def world(*trees, new=(), opens=None):
    return {"trees": {t["id"]: t for t in trees}, "new": {i: NOON - datetime.timedelta(days=3) for i in new}, "opens": opens or {}}


def pick(w, told=(), now=NOON, place=HOME, saved=(), own=(), been=()):
    got = T.pick({"place": place, "saved": list(saved), "own": list(own), "been": list(been)}, [list(x) for x in told], now, w)
    return got and (got["kind"], got["id"])


def day(n, now=NOON):
    return (now - datetime.timedelta(days=n)).isoformat()


GIFT = ("gift", "g", day(60)[:10])


def without_titles(test):
    """The words for a tree whose story holds no title: these must stay right too."""
    rows = {i: {k: {f: x for f, x in v.items() if f not in ("hook", "more")} if isinstance(v, dict) else v
                for k, v in row.items()} for i, row in T.lines().items()}
    return mock.patch.object(T, "lines", lambda: rows)(test)


class When(unittest.TestCase):
    W = world(*[tree("t%d" % i, 3 * i) for i in range(1, 16)])

    def turn(self, s, now=NOON, seen=None):
        return T.turn({"nearby": True, "nearby_at": day(4), "sent_at": []} | s, now, seen or day(4, now),
                      {"place": HOME, "saved": [], "own": []}, self.W, when)

    def test_the_rhythm(self):
        s, now, at = {"nearby_at": NOON.isoformat()}, NOON, []
        for _ in range(130):
            now += datetime.timedelta(days=1)
            got, note = self.turn(s, now, seen=day(3, now))
            if note:
                s.update(note)
            if got:
                at.append((now - NOON).days)
        self.assertEqual(at[:8], [3, 10, 17, 24, 38, 52, 82, 112])

    def test_a_personal_message_moves_the_rest_a_week(self):
        got, note = self.turn({"nearby_at": day(7), "nearby_n": 1, "nearby_told": [["gift", "t1", day(7)[:10]]], "sent_at": [day(7), day(2)]})
        self.assertIsNone(got)
        self.assertEqual(when(note["nearby_next"]), NOON + T.WEEK)
        self.assertNotIn("nearby_n", note)  # not skipped: the same tree, the same step
        # Its own last send is not a personal one.
        self.assertTrue(self.turn({"nearby_at": day(7), "nearby_n": 1, "sent_at": [day(7)]})[0])

    def test_somebody_who_was_just_here_waits(self):
        got, note = self.turn({}, seen=day(1))
        self.assertEqual((got, when(note["nearby_next"]) > NOON), (None, True))

    def test_two_monthly_ones_unanswered_is_enough(self):
        s = {"nearby_n": 8, "nearby_at": day(31), "nearby_next": day(1),
             "nearby_told": [["story", "a", day(61)[:10]], ["story", "b", day(31)[:10]]]}
        self.assertEqual(self.turn(s, seen=day(70)), (None, None))
        self.assertTrue(self.turn(s, seen=day(40))[0])

    def test_off_is_off(self):
        self.assertEqual(self.turn({"nearby": False}), (None, None))


class Which(unittest.TestCase):
    def test_the_first_is_a_gift_old_and_close(self):
        self.assertEqual(pick(world(tree("young", 2), tree("old", 8, age=400), tree("far", 60, age=900))), ("gift", "old"))
        self.assertEqual(pick(world(tree("far", 90))), ("gift", "far"))

    def test_a_tree_they_visited_is_never_a_suggestion(self):
        w = world(tree("been", 2, age=600), tree("next", 9, age=400))
        self.assertEqual(pick(w), ("gift", "been"))
        self.assertEqual(pick(w, been=["been"]), ("gift", "next"))
        both = pick(w, been=["been", "next"])
        self.assertNotIn(both and both[1], ("been", "next"))

    def test_the_order_and_never_the_same_kind_twice(self):
        trees = [tree("new", 20), tree("pop", 12), tree("old", 5, age=500), tree("tale", 3)]
        w = world(*trees, new=["new"], opens={"pop": 40})
        self.assertEqual(pick(w, [GIFT]), ("new", "new"))
        self.assertEqual(pick(w, [GIFT, ("new", "x", day(7)[:10])]), ("popular", "pop"))
        self.assertEqual(pick(world(tree("old", 5, age=500)), [GIFT, ("old", "x", day(7)[:10])])[0], "story")

    def test_only_a_tree_somebody_can_walk_to(self):
        for bad in ({"open": False},):
            self.assertIsNone(pick(world(tree("a", 3, **bad)), [GIFT, ("ask", None, day(30)[:10]), ("no_photo", "q", day(7)[:10])]), bad)
        # Without a title written for it a tree is never told as a story (its name alone says nothing), but the
        # templates say it of any tree: "New on the map near Utrecht" (Hidde, 2026-12-21: no 5,000 texts).
        for bad in ({"line": False, "titled": False}, {"titled": False}):  # no line means no title (trees())
            self.assertEqual(pick(world(tree("a", 3, **bad), tree("top", 900, top=True)), [GIFT]), ("close", "a"))
            self.assertEqual(pick(world(tree("a", 3, **bad), new=["a"]), [GIFT]), ("new", "a"))

    def test_never_twice_never_next_door_never_their_own(self):
        w = world(tree("g"), tree("beside", 0.5), tree("kept", 4), tree("mine", 6), tree("fresh", 9))
        self.assertEqual(pick(w, [GIFT], saved=["kept"], own=["mine"]), ("story", "fresh"))

    def test_without_a_photograph_once_a_month(self):
        w = world(tree("bare", 4, photo=False), tree("tale", 3))
        # Off since 2026-12-21: one tree that needs a photo, pointed at a person, is pushy.
        self.assertEqual(pick(w, [GIFT]), ("story", "tale"))
        self.assertEqual(pick(w, [GIFT, ("no_photo", "z", day(20)[:10]), ("trip", "y", day(7)[:10])]), ("story", "tale"))

    def test_where_there_is_little(self):
        """Hidde, 2026-12-18: "wat als mensen meer in de leegte wonen"."""
        w = world(tree("good", 400, top=True), tree("better", 900, top=True), tree("plain", 300))
        # The question, the closest tree ("plain" at 300, not the famous "good"), then no more (2026-12-22).
        self.assertEqual(pick(w), ("first", None))
        told = [("first", None, day(40)[:10])]
        self.assertEqual(pick(w, told), ("far", "plain"))
        self.assertIsNone(pick(w, told + [("far", "plain", day(33)[:10])]))
        # With something within a day's drive: one far tree a month, the closest first.
        w = world(tree("drive", 100), tree("good", 400), tree("better", 900, top=True))
        self.assertEqual(pick(w, [("trip", "drive", day(30)[:10]), ("first", None, day(14)[:10])]), ("far", "good"))
        self.assertIsNone(pick(w, [("trip", "drive", day(21)[:10]), ("first", None, day(14)[:10])]))
        # Only from their own country: a tree abroad is no news (2026-12-21), silence is better.
        # With nothing close it is the one question first (Hidde, 2026-12-22), never the tree abroad.
        self.assertEqual(pick(world(tree("plain", 300), tree("abroad", 400, top=True, country="Germany"))), ("first", None))
        self.assertEqual(pick(world(tree("bare", 10, photo=False, open=False), tree("good", 400, top=True)), [("far", "good", day(7)[:10])]), ("ask", None))

    def test_nothing_close_is_one_question_one_tree_and_silence(self):
        # Hidde, 2026-12-22, about Kuala Lumpur: "1 message with another tree in the country is ok".
        w, told = world(tree("bao", 300, photo=False, titled=False)), []
        for kind, i in (("first", None), ("country", "bao")):
            self.assertEqual(pick(w, told), (kind, i))
            told.append((kind, i, day(60 - 10 * len(told))[:10]))
        self.assertIsNone(pick(w, told))
        self.assertIn("could be the first", T.english({"kind": "first", "id": None, "bare": True}, {}, {})[1])
        # and a tree that comes on the map near them is still told
        self.assertEqual(pick(world(tree("bao", 300, photo=False, titled=False), tree("kl", 3), new=["kl"]), told), ("new", "kl"))

    def test_the_closest_tree_a_drive_away_goes_before_a_famous_one_far_off(self):
        # Hidde, 2026-12-22, a town in Tennessee: Savannah at 381 miles, not the tree at 37.
        w = world(tree("birthing", 60, titled=False), tree("candler", 600, top=True))
        self.assertEqual(pick(w), ("country", "birthing"))

    def test_far_from_everything_is_the_closest_tree_and_their_town(self):
        # Hidde, 2026-12-22, Jackson in Tennessee: "i still pick the closest tree", "add the first tree of city".
        w = world(tree("franklin", 180), tree("savannah", 700, top=True))
        self.assertEqual(pick(w), ("first", None))
        told = [("first", None, day(40)[:10])]
        self.assertEqual(pick(w, told), ("far", "franklin"))
        self.assertIsNone(pick(w, told + [("far", "franklin", day(33)[:10])]))
        say = lambda kind, town: T.english({"kind": kind, "id": None, "bare": True, "town": town}, {}, {})[0]
        self.assertEqual(say("first", "Jackson"), "Add the first tree in Jackson")
        self.assertEqual(say("first", "Llanfairpwllgwyngyll"), "Know a special tree near home?")

    def test_trees_close_by_without_a_photograph_are_not_silence(self):
        # Lecce, 2026-12-22: two trees near, neither with a photograph, and somebody there heard nothing at all.
        w = world(tree("ombu", 6, photo=False, titled=False, place="Lecce"), tree("rome", 500, titled=False))
        self.assertEqual(pick(w), ("close", "ombu"))
        # Livorno: two with a photograph in town, no title written, and Perugia came first.
        w = world(tree("cedar", 4, titled=False), tree("bare", 2, photo=False, titled=False), tree("perugia", 175, top=True))
        self.assertEqual(pick(w), ("close", "cedar"))

    def test_the_first_is_not_far_while_one_stands_in_town(self):
        # Raritan, 2026-12-22: Valley Forge at 91 km before the Devil's Tree at 4.
        far = tree("forge", 91, top=True, age=300)
        self.assertEqual(pick(world(far)), ("gift", "forge"))
        self.assertEqual(pick(world(far, tree("devil", 4, photo=False, titled=False))), ("close", "devil"))

    def test_no_kind_of_message_gets_past_a_closer_tree(self):
        # Hidde, 2026-12-22, about Livorno: "why does this keep on happening". Every message of a year, not the first.
        close = [tree("c%d" % i, 3 + 2 * i, photo=i % 2 == 0, titled=False) for i in range(6)] + [tree("next", 3.3, photo=False, titled=False)]
        far = [tree("old", 40, age=900), tree("tale", 35), tree("new", 30), tree("pop", 45), tree("trip", 90, top=True),
               tree("plain", 60, titled=False), tree("story", 500, top=True)]
        w, told = world(*close, *far, new=["new"], opens={"pop": 90}), []
        for n in range(len(close)):
            got = pick(w, told)
            self.assertIn(got[1], {t["id"] for t in close}, (n, got))
            told.append((got[0], got[1], day(300 - 40 * n)[:10]))
        self.assertIn(pick(w, told)[1], {t["id"] for t in far})

    def test_no_tree_is_dropped_for_its_length(self):
        # Hidde, 2026-12-22: dots in the name, a short country, "een beetje zonde hem niet te gebruiken".
        n = "The Extraordinarily Old and Very Wide Weeping Beech of the Molenstraat Cemetery"
        cut = T.dots(n + ", in Helmond.", n)
        self.assertLessEqual(len(cut), T.EN_BODY)
        self.assertRegex(cut, r"^The Extraordinarily Old .*\w\u2026, in Helmond\.$")
        cat = T.trees()
        for t in cat.values():
            if t["open"] and not T.TACT.search(t["name"]):
                got = {"kind": "close", "id": t["id"], "km": 5, "n": 0, "area": T.region(t) or t["country"]}
                self.assertIsNotNone(T.english(got, {}, cat), t["id"])

    def test_the_titles_take_turns(self):
        # Hidde, 2026-12-22: "kunnen we nog voor meer afwisseling zorgen". The tree is the title every other time.
        cat = T.trees()
        say = lambda i, n, kind="close": T.english({"kind": kind, "id": i, "km": 5, "n": n, "area": "the Netherlands"}, {}, cat)
        i = next(t["id"] for t in cat.values() if t["name"] == "The Feather Elm of Vosseparkje" or t["name"].startswith("The Feather Elm of Vosseparkje"))
        self.assertEqual(say(i, 1)[0], "The Feather Elm of Vosseparkje")
        for t in list(cat.values())[::40]:
            if t["open"] and not T.TACT.search(t["name"]):
                titles = [say(t["id"], n)[0] for n in range(6)]
                for a, b in zip(titles, titles[1:]):
                    self.assertTrue(a != b or "Thought" in a or " in the Netherlands" in a, (t["id"], titles))

    def test_what_the_fourth_judge_found(self):
        cat = T.trees()
        self.assertFalse(cat["prf_001"]["open"])      # a health-care estate, no opening hours found
        self.assertEqual(cat["nra_004"]["age"], 0)    # "not recorded" is no age
        self.assertTrue(T.outside(cat["lax_031"]))    # South Pasadena is near Los Angeles
        week = T.english({"kind": "week", "id": "wrl_001", "km": None, "n": 0, "count": 60, "home": 7, "area": "the UK"}, {}, cat)
        self.assertEqual(week[0], "7 new trees in the UK")
        self.assertRegex(week[1], r"^Among them the ")
        self.assertIn("Big Lonely Doug", T.english({"kind": "far", "id": "prv_001", "km": 3000, "n": 0, "told": 1}, {}, cat)[1])
        # One within a day's drive before one across the country, also the third of the same city.
        near = [tree("o%d" % i, 100 + 5 * i, titled=False, place="Ottawa") for i in range(3)]
        told = [("country", "o0", day(90)[:10]), ("first", None, day(80)[:10]), ("country", "o1", day(40)[:10])]
        self.assertEqual(pick(world(*near, tree("doug", 3000, top=True)), told), ("country", "o2"))

    def test_no_grim_name_as_a_suggestion(self):
        # New Orleans, 2026-12-22: "A remarkable tree in New Orleans: The Suicide Oak".
        cat = T.trees()
        say = lambda i: T.english({"kind": "country", "id": i, "km": 200, "n": 0, "area": "Louisiana"}, {}, cat)
        for grim in ("nol_005", "mtv_001", "dre_030"):
            self.assertIsNone(say(grim), grim)
        self.assertIsNotNone(say("nol_001"))

    def test_what_the_judge_found_in_forty_towns(self):
        cat = T.trees()
        for dead in ("edw_001", "jae_002", "mex_011", "rog_001"):
            self.assertFalse(cat[dead]["open"], dead)
        self.assertEqual(T.where(cat["gda_005"]), "Near Gdansk")  # it stands in Gdynia
        self.assertFalse(T.outside(next(t for t in cat.values() if t["place"] == "Cyprus")))
        self.assertTrue(T.says("The Yew of Rye", "Rye"))
        self.assertFalse(T.says("Helena the Poplar", "Hel"))
        # Kurashiki: a photographed tree at 46 km before a written story at 552.
        w = world(tree("kotohira", 46, titled=False), tree("tokyo", 552, top=True))
        self.assertEqual(pick(w), ("country", "kotohira"))

    def test_what_the_second_judge_found(self):
        cat = T.trees()
        for shut in ("mau_001", "bcn_004", "bcn_006", "ist_001", "ehp_004", "coo_001", "wdc_043"):
            self.assertFalse(cat[shut]["open"], shut)
        self.assertTrue(cat["lon_047"]["open"])  # fenced for its roots, and seen from the fence
        self.assertEqual([T.where(cat[i]) for i in ("mob_003", "bre_011", "chi_031")], ["Near Mobile", "Near Breda", "Near Chicago"])
        say = lambda kind, i, area: " / ".join(T.english({"kind": kind, "id": i, "km": 200, "n": 0, "area": area}, {}, cat))
        self.assertIn("in New York City", say("country", "nyc_005", "New York"))
        self.assertIn("Goll Woods, in Ohio", say("old", "gol_004", ""))
        self.assertIn("Georgia", say("country", "atg_001", "Georgia"))

    def test_a_tree_without_words_is_passed_over_not_a_lost_turn(self):
        # 55 of 250 random towns lost a message to a name that could not be said (2026-12-22).
        w = world(tree("mute", 3, titled=False), tree("fine", 6, titled=False))
        s = {"nearby": True, "nearby_at": day(60), "sent_at": []}
        got, _ = T.turn(s, NOON, day(5), {"place": HOME, "saved": [], "own": [], "tz": None}, w, when,
                        say=lambda g: g["id"] != "mute")
        self.assertEqual(got["id"], "fine")

    def test_the_country_is_the_phones_not_the_nearest_trees(self):
        # Medicine Hat, 2026-12-22: Canada, with Idaho closest.
        w = world(tree("idaho", 500, country="United States"), tree("squamish", 900, country="Canada"))
        got = T.pick({"place": HOME, "saved": [], "own": [], "tz": "America/Edmonton"}, [["first", None, day(40)[:10]]], NOON, w)
        self.assertEqual(got["id"], "squamish")

    def test_one_faraway_tree_a_month_whatever_it_is_called(self):
        # Hidde, 2026-12-22: "Set the limit". Somebody near few trees heard of Liverpool, Nottingham and Brighton.
        w = world(tree("one", 90, age=900), tree("two", 120, age=900), tree("three", 40))
        told = [("around", "three", day(60)[:10]), ("first", None, day(20)[:10]), ("trip", "one", day(14)[:10])]
        self.assertIsNone(pick(w, told))
        told[2] = ("trip", "one", day(30)[:10])
        self.assertEqual(pick(w, told), ("trip", "two"))

    def test_no_place_is_the_saved_tree_and_else_the_best_one(self):
        w = world(tree("kept"), tree("near", 5, age=300), tree("good", 400, top=True), tree("loved", 900, top=True), opens={"loved": 50})
        self.assertEqual(pick(w, place=None, saved=["kept"]), ("gift", "near"))
        self.assertIsNone(pick(w, place=None))  # no place, no clock: we do not know their country, so nothing

    def test_no_location_is_their_country_and_never_near_you(self):
        """Hidde, 2026-12-21: "wat doen we als mensen geen locatie hebben gegeven?" Until then everybody
        on earth got the same oak in Sydney."""
        nl = {"country": "Netherlands", "hook": True}
        w = world(tree("dutch", 60, **nl), tree("second", 90, **nl), tree("german", 5, country="Germany", hook=True, top=True),
                  tree("fresh", 20, line=False, titled=False, **nl), tree("q1", 70, photo=False, titled=False, **nl),
                  tree("q2", 80, photo=False, titled=False, **nl), new=["fresh"], opens={"dutch": 30, "german": 90})
        go = lambda told=(), tz="Europe/Amsterdam", saved=(): T.pick({"place": None, "saved": list(saved), "own": [], "tz": tz}, [list(x) for x in told], NOON, w)
        # First how many there are in their country (2026-12-21), then its stories.
        self.assertEqual((go()["kind"], go()["count"], go()["area"]), ("around", 5, "the Netherlands"))
        self.assertEqual((go([("around", "x", day(7)[:10])])["kind"], go([("around", "x", day(7)[:10])])["id"]), ("land", "dutch"))
        told = [("around", "x", day(14)[:10]), ("land", "dutch", day(7)[:10])]
        self.assertEqual(go(told)["id"], "second")
        self.assertEqual(go(told + [("land", "second", day(1)[:10])])["kind"], "ask")  # then the question, then further away
        self.assertIsNone(go(tz="Africa/Lagos"))  # none of our trees in their country: silence, not Germany
        self.assertIsNone(go(tz="Nowhere/At_All"))
        # Around a saved tree it says so, and gives no distance to a person we cannot place.
        got = go(saved=["second"])
        self.assertEqual((got["km"], got["near"]), (None, "second"))
        self.assertEqual({v[0] for v in T.zones().values()} >= {"Netherlands", "United Kingdom", "United States", "Czech Republic"}, True)

    def test_at_its_best_only_in_its_weeks(self):
        ginkgo = tree("a", best={"months": [11], "kind": "autumn colour", "label": "Late November, gold"})
        self.assertFalse(T.at_its_best(ginkgo, NOON.replace(month=11, day=5)))
        self.assertTrue(T.at_its_best(ginkgo, NOON.replace(month=11, day=24)))
        self.assertFalse(T.at_its_best(ginkgo, NOON))


class Words(unittest.TestCase):
    def words(self, kind, lang="nl", km=3, i="lon_003", **kw):
        return T.title_and_body({"kind": kind, "id": i, "km": km} | kw, lang, {"lon_003": {"nl": "De Royal Oak", "en": "The Royal Oak"}},
                                T.trees() | {"lon_003": T.trees()["lon_003"] | {"age": 700}})

    @without_titles
    def test_the_tree_is_the_title(self):
        self.assertEqual(self.words("gift")[0], "Bij jou in de buurt: de Royal Oak")
        self.assertNotIn("buurt", self.words("gift")[1])
        title, body = self.words("gift", km=23)
        self.assertEqual(title, "Bij jou in de buurt: de Royal Oak")
        self.assertTrue(body.endswith("Zo'n 20 km bij je vandaan."))
        self.assertEqual(self.words("old")[0], "De Royal Oak is zo'n 700 jaar oud")
        self.assertEqual(self.words("no_photo"), ("De Royal Oak mist een foto", "Bij jou in de buurt. Kom je er eens langs?"))
        self.assertTrue(T.several("The Oaks of Ris Church") and T.several("The Ferris Plaza Live Oaks"))
        for one in ("King Regnans", "The Elm of Two Trees", "The Copse of Trees", "The Last Cypress", "Ficus del Passeig"):
            self.assertFalse(T.several(one), one)
        self.assertEqual(self.words("far", km=None)[0], "Het verhaal van de Royal Oak")
        self.assertEqual(T.distance(37, True), "25 miles")

    @without_titles
    def test_what_the_blind_readers_chose(self):
        """2026-12-20: a story or a striking kind goes in the title, an ordinary kind does not; far off is never "near"."""
        import push_send
        names, cat = push_send.titles(), T.trees()
        say = lambda kind, i, km: T.title_and_body({"kind": kind, "id": i, "km": km}, "en", names)
        say = lambda kind, i, km: T.title_and_body({"kind": kind, "id": i, "km": km}, "nl", names)  # English has its short form
        for kind in ("new", "popular"):
            for i in list(T.lines())[:120]:
                for km in (3, 40):
                    title, body = say(kind, i, km)
                    self.assertFalse(cat[i]["species"].split("(")[-1].startswith(("Quercus", "Ulmus")) and re.search(r": een (eik|iep)$", title), title)
                    self.assertLessEqual(len(title), 38)
                    self.assertTrue(body)
        for i in T.lines():
            self.assertNotIn("bij jou in de buurt", " ".join(say("gift", i, 45)).lower())

    def test_a_question_is_rare_and_never_the_same_twice(self):
        # Hidde, 2026-12-21: the same push to go, six times over, is annoying.
        import push_send
        cat, names = T.trees(), push_send.titles()
        ids = [i for i, t in cat.items() if t["titled"] and T.headline(i)][:40]
        for kind in ("gift", "far"):
            bodies = [T.english({"kind": kind, "id": i, "km": 20, "n": k, "told": k}, names, cat, form="ask")
                      for k, i in enumerate(ids)]
            asks = [b[1].rsplit(". ", 1)[-1] if b and b[1].endswith("?") else "" for b in bodies]
            for k, q in enumerate(asks):
                if q:
                    self.assertEqual(k % T.ASK_EVERY, 0, (k, q))
            said = [q for q in asks if q]
            self.assertLessEqual(len(said), -(-len(ids) // T.ASK_EVERY))
            self.assertTrue(all(a != b for a, b in zip(said, said[1:])) or len(set(T.ASK[{"gift": "near"}.get(kind, kind)])) == 1)
        self.assertNotIn("Would you go and see it?", sum(T.ASK.values(), []))

    def test_english_is_short_and_says_where(self):
        """2026-12-21 (Hidde: "heel veel is te lang", "Bij jou in de buurt klinkt ook creepy", "De eik van
        Valkenstijn mist een foto / In Assen. Kom je er eens langs? Deze is wel ok"). drafts/push-keuring.md."""
        import push_send
        names, cat = push_send.titles(), T.trees()
        told = silent = 0
        for i in T.lines():
            for kind in ("gift", "new", "peak", "popular", "old", "story", "trip", "far", "land", "near_saved"):
                for form in ("ask", "plain"):
                    got = {"kind": kind, "id": i, "km": None if kind in ("far", "land") else 30, "n": 1}
                    said = T.title_and_body(got | ({"near": "lon_003"} if kind == "near_saved" else {}), "en", names, form=form)
                    if not said:  # no short title (on purpose), or a name too long to say with the place and a question
                        silent += cat[i]["titled"]
                        continue
                    told += 1
                    title, body = said
                    self.assertLessEqual(len(title), T.EN_TITLE, title)
                    self.assertLessEqual(len(body), T.EN_BODY, body)
                    self.assertNotRegex((title + " " + body).lower(), r"near you|just added|  |\.\.|none|[{}—–!]")
                    if form == "plain":  # "ask" may still go without, when the question does not fit
                        self.assertFalse(body.endswith("?"), body)
        self.assertGreater(told, 230 * 10 * 2)  # seed 23: a nameless tree in a big city says nothing
        self.assertLess(silent / (told + silent), .1, silent)
        self.assertIsNone(T.title_and_body({"kind": "ask", "id": None, "km": None}, "en", names))  # about the app: nothing
        oak = next(i for i, t in cat.items() if re.match(r"The Oak of \w+$", t["name"]) and len(t["name"]) <= 20 and not t["photo"]
                   and t["place"] not in t["name"])
        title, body = T.title_and_body({"kind": "no_photo", "id": oak, "km": 5, "n": 0}, "en", {})
        self.assertEqual(title, cat[oak]["name"] + " needs a photo")
        self.assertTrue(body.endswith("Could yours be its first photo?") and cat[oak]["place"] in body, body)  # seed 12
        self.assertLessEqual(len(title), T.EN_TITLE)  # "now" sits beside it: 38 was cut on the phone

    def test_every_language_names_the_same_years(self):
        self.assertEqual(T._years("den Winter 1777/78"), T._years("the winter of 1777 to 1778"))
        self.assertEqual(T._years("In de jaren 1820, 1.600 jaar"), set())
        row = next(r for r in T.lines().values() if T._years(r["en"].get("hook") or ""))
        was = row["nl"]["hook"], row["nl"]["more"]
        row["nl"]["hook"] = row["nl"]["more"] = "Geplant voor een koning"
        try:
            self.assertTrue([f for f in T.faults() if "the year" in f])
        finally:
            row["nl"]["hook"], row["nl"]["more"] = was

    def test_a_changed_story_silences_its_line(self):
        from unittest import mock
        real = T._json("data", "push-trees.json")
        i = next(k for k, v in real["trees"].items() if v["en"].get("hook"))
        real["trees"][i]["story"] = "00000000"
        whole = T._json
        for f in (T.lines, T.trees):
            f.cache_clear()
        try:
            with mock.patch.object(T, "_json", lambda *p: real if p[-1] == "push-trees.json" else whole(*p)):
                t = T.trees()[i]
                self.assertIn(i, T.stale)
                self.assertFalse(t["line"] or t["hook"])
                title, body = T.title_and_body({"kind": "story", "id": i, "km": 3}, "nl", __import__("push_send").titles())
                self.assertTrue(title and body)
        finally:
            T.stale.clear()
            for f in (T.lines, T.trees):
                f.cache_clear()

    def test_what_happened_is_the_title(self):
        """2026-12-21 (Hidde: "Ja, schrijf ze"; chosen 26 of 28 times by blind readers)."""
        import push_send
        names, cat = push_send.titles(), T.trees()
        near = [T.TEXT[x]["here"].rstrip(".。").lower() for x in T.LANGS]
        self.assertGreater(sum(bool(r["en"].get("hook")) for r in T.lines().values()), 230)
        for i, row in T.lines().items():
            for lang in T.LANGS[1:]:  # English: test_english_is_short_and_says_where
                hook = row[lang].get("hook")
                for got in ({"kind": "gift", "km": 3}, {"kind": "trip", "km": 80}, {"kind": "land", "km": None}, {"kind": "story", "km": None, "near": "lon_003"},
                            {"kind": "popular", "km": None}, {"kind": "new", "km": None}, {"kind": "new", "km": 45}, {"kind": "peak", "km": None}):
                    title, body = T.title_and_body(got | {"id": i}, lang, names)
                    if hook and got["kind"] not in ("new", "peak"):
                        self.assertEqual(title, hook)
                    if got["km"] is None or got["km"] > T.CLOSE:
                        self.assertFalse([w for w in near if w in (title + " " + body).lower()], (i, lang, title, body))
                    self.assertNotRegex(title + body, r"[{}]|None|\.\.|  |。。", (i, lang))
                    self.assertLessEqual(len(body), 215, (i, lang, body))

    @without_titles
    def test_a_long_name_leaves_the_title_to_the_news(self):
        """Hidde, 2026-12-18, on a title that was only "De tamme kastanje van Lytham"."""
        import push_send
        names = push_send.titles()
        said = lambda kind, i, away: T.title_and_body({"kind": kind, "id": i, "km": away}, "nl", names)
        self.assertEqual(said("gift", "lyt_001", 30)[0], "Zo'n 300 jaar oud, bij jou in de buurt")
        self.assertTrue(said("gift", "lyt_001", 30)[1].startswith("De tamme kastanje van Lytham. Het hart is dood"))
        self.assertEqual(T.news("gift", T.trees()["lvp_001"], True), "legend")
        self.assertEqual(said("gift", "hkg_002", 3)[0], "Bijzondere bomen bij jou in de buurt")
        # A species we hold no word for stays out, never English in another language.
        for i, t in T.trees().items():
            if t["photo"] and not t["line"]:
                for lang in ("nl", "ja"):
                    _, body = T.title_and_body({"kind": "story", "id": i, "km": 3}, lang, names)
                    self.assertTrue(body.strip(), i)
        self.assertEqual(set(map(frozenset, T.NEWS.values())), {frozenset(T.NEWS["en"])})

    def test_every_language_has_the_same_words(self):
        fields = lambda v: set(re.findall(r"\{(\w+)\}", "".join(v) if isinstance(v, tuple) else v)) - {"m", "n"}
        self.assertEqual(set(T.TEXT), set(T.LANGS))
        for lang, table in T.TEXT.items():
            self.assertEqual({k: fields(v) for k, v in table.items()}, {k: fields(v) for k, v in T.TEXT["en"].items()}, lang)
            self.assertNotRegex(str(table), "[—–!！]")

    def test_every_line_every_kind_fits(self):
        """Every tree, as every kind, in every language: one-line title, whole text."""
        import push_send
        names = push_send.titles()
        self.assertEqual(T.faults(), [])
        for i in T.lines():
            for lang in T.LANGS[1:]:  # English: test_english_is_short_and_says_where
                for kind in ("gift", "new", "peak", "popular", "old", "story", "trip", "far"):
                    for away in (3, 40):
                        title, body = T.title_and_body({"kind": kind, "id": i, "km": None if kind == "far" else away}, lang, names)
                        self.assertNotRegex(title + body, r"[{}]|None", (i, lang))
                        # The name alone may run a little over, never a sentence around it.
                        self.assertLessEqual(len(title), 24 if lang == "ja" else 42, (i, lang, title))
                        self.assertLessEqual(len(body), 190, (i, lang, body))


if __name__ == "__main__":
    unittest.main()
