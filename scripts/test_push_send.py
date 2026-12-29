#!/usr/bin/env python3
"""Who is told what, and when not. python3 scripts/test_push_send.py"""
import datetime
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import push_send as P  # noqa: E402

NOON = datetime.datetime(2026, 12, 18, 12, 0, tzinfo=P.UTC)
BEFORE, AFTER = "2026-12-17T10:00:00+00:00", "2026-12-18T10:00:00.12345+00:00"
TREE = {"sighting_id": "AA-1", "tree_id": "x_001", "tree_name": "The Weeping Cedar", "url": "/x/the-weeping-cedar"}


def settings(**kw):
    return {"tree_live": True, "reactions": True, "followers": True, "following": True,
            "saved_photo": True, "nearby": True, "saved_at": BEFORE, "nearby_at": BEFORE, "told_trees": [],
            "reactions_at": BEFORE, "followers_at": BEFORE, "following_at": BEFORE, "sent_at": []} | kw


def ev(who="Ann B.", at=AFTER, who_id="u1"):
    return {"who": who, "who_id": who_id, "tree_id": "x_001", "tree_name": "The Weeping Cedar",
            "url": "/x/the-weeping-cedar", "created_at": at}


def plan(s, now=NOON, tz="UTC", trees=(), likes=(), notes=(), followers=(), posts=(), saved=()):
    return P.plan(s, tz, now, list(trees), list(likes), list(notes), list(followers), list(posts),
                  P.told_kinds(s, now, tz), list(saved))


def mock_langs(langs):
    from unittest import mock
    return mock.patch.object(P, "tree_langs", lambda: langs)


class Push(unittest.TestCase):
    def test_a_tree_goes_once_and_opens_itself(self):
        got = plan(settings(), trees=[TREE])
        m = P.message(got[0], "en", {})
        self.assertEqual((m["title"], m["body"], m["link"]),
                         ("Your tree is on the map", "The Weeping Cedar", "/x/the-weeping-cedar"))
        self.assertEqual(plan(settings(told_trees=got[0][5]["told_trees"]), trees=[TREE]), [])

    def test_two_trees_open_the_list_of_them(self):
        two = [TREE, TREE | {"sighting_id": "b", "tree_id": "x_002", "url": "/x/second"}]
        m = P.message(plan(settings(), trees=two)[0], "en", {})
        self.assertEqual((m["link"], m["list"]), (TREE["url"], "/activity"))
        self.assertEqual((P.apns_body(m)["list"], P.fcm_body("t", m)["message"]["data"]["list"]), ("/activity", "/activity"))
        one = P.message(plan(settings(), trees=[TREE])[0], "en", {})
        self.assertNotIn("list", P.apns_body(one))

    def test_nothing_at_night_on_the_phones_clock(self):
        for hour, tz, quiet in ((20, "UTC", False), (21, "UTC", True), (8, "UTC", True), (9, "UTC", False),
                                (12, "America/Los_Angeles", True), (12, "Nowhere/Wrong", False)):
            self.assertEqual(not plan(settings(), NOON.replace(hour=hour), tz, trees=[TREE]), quiet, (hour, tz))

    def test_two_a_day_tree_first(self):
        got = plan(settings(), trees=[TREE], likes=[ev()], followers=[ev()], posts=[ev()])
        self.assertEqual([g[0] for g in got], ["tree", "reactions"])
        full = settings(sent_at=["2026-12-18T09:10:00+00:00", "2026-12-18T09:40:00+00:00"])
        self.assertEqual(plan(full, trees=[TREE]), [])
        # What waited goes the next day.
        self.assertEqual(len(plan(full, NOON + datetime.timedelta(days=1), trees=[TREE])), 1)

    def test_a_bundled_kind_goes_once_a_day(self):
        sent = "2026-12-18T10:30:00+00:00"
        later = ev(at="2026-12-18T11:00:00+00:00")
        s = settings(reactions_at=sent, sent_at=[sent])
        self.assertEqual(plan(s, likes=[later]), [])
        self.assertEqual(len(plan(s, NOON + datetime.timedelta(days=1), likes=[later])), 1)
        # Registering a phone moves the stamp too, and is not a send.
        self.assertEqual(len(plan(settings(reactions_at=sent), likes=[later])), 1)

    def test_old_news_is_not_news(self):
        old = ev(at="2026-12-16T10:00:00+00:00")
        self.assertEqual(plan(settings(), likes=[old], notes=[old], followers=[old], posts=[old]), [])

    def test_what_they_saw_in_activity_is_not_told_again(self):
        # Hidde, 2026-12-28: Jill followed him at 18:07, the day's two were gone, he saw it
        # in Activity at 21:49 and the notification still came at 9:01 the next morning.
        s = settings(activity_seen_at="2026-12-18T11:00:00.5+00:00")
        late = ev(who="Bo", at="2026-12-18T11:30:00+00:00", who_id="u2")
        self.assertEqual(plan(s, likes=[ev()], followers=[ev()]), [])
        got = plan(s, likes=[ev(), late], followers=[ev(), late])
        self.assertEqual([(g[1], g[2]["who"]) for g in got], [("like", "Bo"), ("follower", "Bo")])
        # Activity does not list notes or shared trees: those still go.
        self.assertEqual([g[1] for g in plan(s, likes=[ev()], notes=[ev()], posts=[ev()])], ["note", "post"])

    def test_the_run_reads_when_activity_was_opened(self):
        from unittest import mock
        now = datetime.datetime.now(P.UTC)
        ago = lambda h: (now - datetime.timedelta(hours=h)).isoformat()
        tz = next(z for z in ("UTC", "Asia/Tokyo", "America/New_York", "Pacific/Auckland") if not P.quiet(now, z))
        for opened, told in ((ago(1), 0), (ago(3), 1), (None, 1)):
            sent = []

            def req(path, method="GET", body=None, prefer=None):
                if method != "GET":
                    return None
                if "push_tokens" in path:
                    return [{"token": "t", "user_id": "me", "platform": "ios", "lang": "en", "tz": tz, "updated_at": ago(1)}]
                if "push_settings" in path:
                    return [settings(user_id="me", **{k: ago(9) for k in ("saved_at", "nearby_at", "reactions_at", "followers_at", "following_at")})]
                if "activity_seen_at" in path:
                    return [{"user_id": "me", "activity_seen_at": opened}] if opened else []
                if "follows?" in path and "followee=in" in path:
                    return [{"follower": "jill", "followee": "me", "created_at": ago(2)}]
                return []
            with mock.patch.object(P, "_req", req), mock.patch.object(P, "switched_on", lambda: True), \
                    mock.patch.object(P, "trees_share", lambda: 0), mock.patch.object(P, "is_ours", lambda u: False), \
                    mock.patch.dict(os.environ, {"SUPABASE_SERVICE_KEY": "x"}), mock.patch("builtins.print"), \
                    mock.patch.object(P, "senders", lambda: {"ios": lambda t, m: sent.append(m) or "ok"}):
                self.assertEqual(P.main(["--send"]), 0)
            self.assertEqual(len(sent), told, opened)

    def test_every_kind_says_how_they_could_know_already(self):
        kinds = {g[0] for g in plan(settings(), trees=[TREE], likes=[ev()])} | {"nearby"}
        for one in ({"followers": [ev()]}, {"posts": [ev()]}, {"saved": [ev()]}):
            kinds |= {g[0] for g in plan(settings(), **one)}
        self.assertEqual(kinds, set(P.KNOWN_ALREADY))

    def test_each_switch_stops_only_its_own(self):
        kinds = dict(tree_live="tree", reactions="reactions", followers="followers", following="following",
                     saved_photo="saved")
        for off, kind in kinds.items():
            for other, k in kinds.items():
                s = settings(**{x: x == other for x in kinds})
                got = plan(s, trees=[TREE], likes=[ev()], followers=[ev()], posts=[ev()], saved=[ev()])
                self.assertEqual([g[0] for g in got], [k])

    def test_one_person_liking_three_photos_is_one_person(self):
        got = plan(settings(), likes=[ev(), ev(), ev()])
        self.assertEqual(P.message(got[0], "en", {})["title"], "Ann B. liked 3 of your photos")
        self.assertEqual(plan(settings(), likes=[ev(), ev(who=None, who_id="u2")])[0][2], {"n": 2})
        many = plan(settings(), likes=[ev(), ev(who_id="u2"), ev(who_id="u3")])[0]
        self.assertEqual(P.message(many, "nl", {})["title"], "Likes van Ann B. en 2 anderen")

    def test_a_note_shows_what_was_written(self):
        note = ev() | {"said": "We zaten hier  als\nkind " + "onder de takken " * 20}
        m = P.message(plan(settings(), notes=[note])[0], "nl", {})
        self.assertEqual(m["title"], "Ann B. schreef bij je boom")
        self.assertTrue(m["body"].startswith("We zaten hier als kind onder") and m["body"].endswith("…"))
        self.assertLessEqual(len(m["body"]), P.BODY_MAX + 1)

    def test_the_news_is_always_the_title(self):
        many = [ev(who_id=str(i)) for i in range(3)]
        for kind in ("trees", "likes", "notes", "followers", "posts"):
            for rows in ([ev()], many):
                rows = [TREE | {"sighting_id": str(i)} for i, _ in enumerate(rows)] if kind == "trees" else rows
                m = P.message(plan(settings(), **{kind: rows})[0], "en", {})
                self.assertTrue(m["title"], kind)
                self.assertNotIn("Ancient Trees", m["title"])

    def test_a_title_stays_short(self):
        """Android cuts a title to one line; Google asks for 30 characters. Ours
        start with the news, so a little over is let through, never a sentence more."""
        for lang, table in P.TEXT.items():
            for key in ("tree", "like", "note", "follower", "post", "saw"):
                self.assertLessEqual(len(table[key].format(who="Sanne", n=3, place="Utrecht")), 46, (lang, key))

    def test_a_private_profile_is_a_visitor(self):
        got = plan(settings(), notes=[ev(who=None)])
        for lang in P.TEXT:
            self.assertIn(P.TEXT[lang]["visitor"], P.message(got[0], lang, {})["title"])
            self.assertNotIn("None", P.message(got[0], lang, {})["title"])

    def test_every_language_has_the_same_words(self):
        fields = lambda t: {k: set(re.findall(r"\{(\w+)\}", v)) for k, v in t.items()}
        for lang, t in P.TEXT.items():
            self.assertEqual(fields(t), fields(P.TEXT["en"]), lang)
            self.assertNotIn("—", "".join(t.values()))
        self.assertEqual(set(P.TEXT), {"en", "es", "it", "nl", "de", "pt", "fr", "ja", "ko"})
        self.assertEqual(P.words("pt-BR", "tree"), P.TEXT["pt"]["tree"])
        self.assertEqual(P.words("sv", "tree"), P.TEXT["en"]["tree"])

    def test_the_title_is_in_the_phones_language(self):
        got = plan(settings(), trees=[TREE])
        self.assertEqual(P.message(got[0], "nl-NL", {"x_001": {"nl": "De treurceder"}})["body"], "De treurceder")

    def test_a_saved_tree_photographed(self):
        m = P.message(plan(settings(), saved=[ev("Sanne")])[0], "nl", {"x_001": {"nl": "De treurceder"}})
        self.assertEqual((m["title"], m["body"]), ("Nieuwe foto van je bewaarde boom", "De treurceder"))
        self.assertEqual(plan(settings(), saved=[ev(), ev(who_id="u2")])[0][1], "saws")
        # Somebody they follow: told once, under that switch.
        pal = ev() | {"followed": True}
        self.assertEqual([g[0] for g in plan(settings(), posts=[ev()], saved=[pal])], ["following"])
        self.assertEqual([g[0] for g in plan(settings(following=False), posts=[ev()], saved=[pal])], ["saved"])

    def test_several_photos_by_one_person_carry_the_name(self):
        """Hidde, 2026-12-29: "2 new photos from people you follow" was one person with two trees in
        one wood. "waarom niet username shared 2 new photos"."""
        a = ev("Shady Sequoia 7424") | {"tree_id": "sle_001", "tree_name": "The Beech of 1860", "url": "/stelle/a"}
        b = a | {"tree_id": "sle_002", "tree_name": "The Western Red Cedar", "url": "/stelle/b"}
        m = P.message(plan(settings(), posts=[a, b])[0], "en", {})
        self.assertEqual((m["title"], m["body"], m["link"]),
                         ("Shady Sequoia 7424 shared 2 new photos", "Stelle", "/visitors"))
        m = P.message(plan(settings(), posts=[a, a])[0], "en", {})  # one tree twice opens that tree
        self.assertEqual((m["body"], m["link"]), ("The Beech of 1860, Stelle", "/stelle/a"))
        far = b | {"tree_id": "dub_005", "tree_name": "The Provost's Plane"}
        self.assertEqual(P.message(plan(settings(), posts=[a, far])[0], "en", {})["body"],
                         "The Beech of 1860, The Provost's Plane")
        two = plan(settings(), posts=[a, b | {"who": "Ann B.", "who_id": "u2"}])[0]
        self.assertEqual(P.message(two, "en", {})["title"], "2 new photos from people you follow")

    def test_the_rest_carries_the_name_too(self):
        """The same lesson for hearts, notes and followers (Hidde, 2026-12-29: "heb je de les naar
        vergelijkbare berichten en andere talen doorgepakt")."""
        ben = ev("Ben", who_id="u2")
        note = ev() | {"said": "Lovely"}
        for rows, title, body in (
                ({"likes": [ev(), ben]}, "Ann B. and Ben liked your photos", ""),
                ({"followers": [ev(), ben]}, "Ann B. and Ben now follow you", ""),
                ({"notes": [note, note]}, "Ann B. left you 2 notes", "Lovely"),
                ({"notes": [note], "likes": [ev()]}, "Ann B. left a note on your tree", "Lovely"),
                ({"notes": [note], "likes": [ben]}, "New likes and notes for you", ""),
                ({"notes": [note, ben | {"said": "Big"}]}, "2 new notes on your trees", ""),
                ({"posts": [ev()]}, "Ann B. shared a new photo", "The Weeping Cedar")):
            m = P.message(plan(settings(), **rows)[0], "en", {})
            self.assertEqual((m["title"], m["body"]), (title, body))
        for lang in P.TEXT:  # a private profile is a visitor, never "None" and no bare field
            for rows in ({"likes": [ev(None)] * 2}, {"notes": [ev(None)] * 2}, {"posts": [ev(None)]}):
                t = P.message(plan(settings(), **rows)[0], lang, {})["title"]
                self.assertIn(P.TEXT[lang]["visitor"].lower(), t.lower())

    def test_a_saved_tree_far_away_never_reads_as_near_by(self):
        """Hidde, 2026-12-27, in Baarn: "Tall Fig 9178 photographed a tree you saved" was cut before
        "saved" on his iPhone, and nothing said Dublin."""
        dublin = ev("Tall Fig 9178") | {"tree_id": "dub_005", "tree_name": "The Provost's Plane"}
        m = P.message(plan(settings(), saved=[dublin])[0], "en", {})
        self.assertEqual((m["title"], m["body"]), ("New photo of a tree you saved", "The Provost's Plane, Dublin"))
        for lang in P.TEXT:  # whole on one line of an iPhone, whoever took it
            title = P.message(plan(settings(), saved=[dublin])[0], lang, {})["title"]
            self.assertLessEqual(len(title), P.push_trees.TITLE_MAX.get(lang, 38), (lang, title))

    def test_the_news_survives_the_cut(self):
        """The same lesson for the rest (2026-12-27). One reader in ten has a name of 18 characters or
        more, the longest 29. Every language, also those not in "push_langs" yet."""
        shared = ev("AJ") | {"tree_id": "dub_005", "tree_name": "The Provost's Plane"}
        self.assertEqual(P.message(plan(settings(), posts=[shared])[0], "en", {})["body"], "The Provost's Plane, Dublin")
        for lang in P.TEXT:
            top = P.push_trees.TITLE_MAX.get(lang, 38)
            for key, text in P.TEXT[lang].items():
                # Without a name it fits whole; with a long one at most its last letters go. The
                # two with "and 3 others" fall back to the count, below.
                said = P.words(lang, key, who="N" * 18, who2="M" * 18, n=12).rstrip(".。")
                if key not in P.COUNTED:
                    self.assertLessEqual(P.width(said, lang), top + 5 * ("{who}" in text), (lang, key, said))
        self.assertEqual(P.words("es", "like", who=None), "A un visitante le gusta tu foto.")
        for key, short in P.COUNTED.items():
            n, other = (1, "Ben") if key.endswith("_two") else (3, "3 others")
            said = lambda who: P.message(("reactions", key, {"who": who, "who2": "Ben", "n": n}, None, None, {}), "en", {})["title"]
            self.assertTrue(said("Anna").startswith("Anna and " + other))
            self.assertEqual(said("N" * 40), P.TEXT["en"][short].format(n=n + 1).rstrip("."))

    def test_a_photo_from_before_the_save_is_no_news(self):
        def fake(path, column, ids, step=80):
            table = path.split("/rest/v1/")[1].split("?")[0]
            if table == "saves":
                return [{"user_id": "me", "tree_id": "old", "created_at": "2026-12-27T15:35:17.86+00:00"},
                        {"user_id": "me", "tree_id": "new", "created_at": "2026-12-27T14:00:00+00:00"}]
            if table == "feed" and "kind=eq.photo" in path:
                return [{"tree_id": t, "tree_name": t, "url": "/", "user_id": "pal", "added_at": "2026-12-27T14:26:46+00:00"} for t in ("old", "new")]
            return []
        real, P._in = P._in, fake
        try:
            got = P.gather(["me"], BEFORE)["me"]
        finally:
            P._in = real
        self.assertEqual([x["tree_id"] for x in got["saved"]], ["new"])
        self.assertEqual(got["kept"], ["old", "new"])  # both still count as saved

    def test_gather_finds_what_they_saved_and_added(self):
        def fake(path, column, ids, step=80):
            table = path.split("/rest/v1/")[1].split("?")[0]
            if table == "saves":
                return [{"user_id": "me", "tree_id": "u1", "created_at": BEFORE}]
            if table == "sightings":
                return [{"id": "s1", "user_id": "me", "tree_id": "own", "added": True}]
            if table == "profiles":
                return [{"user_id": "pal", "display_name": "Pal"}]
            if table == "feed" and "kind=eq.photo" in path:
                return [{"tree_id": "u1", "tree_name": "Oak", "url": "/utrecht/oak", "user_id": u, "added_at": AFTER} for u in ("pal", "me")]
            return []
        real, P._in = P._in, fake
        try:
            got = P.gather(["me"], BEFORE)["me"]
        finally:
            P._in = real
        self.assertEqual([x["who"] for x in got["saved"]], ["Pal"])
        self.assertEqual((got["kept"], got["own"]), (["u1"], ["own"]))

    def test_a_photograph_goes_along(self):
        m = {"title": "a", "body": "b", "link": "/x#tree=x", "kind": "nearby", "image": "https://x/y.jpg"}
        self.assertEqual((P.apns_body(m)["image"], P.apns_body(m)["aps"]["mutable-content"]), ("https://x/y.jpg", 1))
        self.assertEqual(P.fcm_body("T", m)["message"]["data"]["image"], "https://x/y.jpg")
        plain = P.message(plan(settings(), trees=[TREE])[0], "en", {})
        self.assertNotIn("mutable-content", P.apns_body(plain)["aps"])
        self.assertNotIn("image", P.fcm_body("T", plain)["message"]["data"])  # Firebase takes words only

    def test_a_tap_says_which_message_it_was(self):
        item = ("nearby", "gift", {"kind": "gift", "id": "lon_003", "km": 3}, None, None, {})
        m = P.message(item, "nl-NL", P.titles())
        for got in (P.apns_body(m), P.fcm_body("T", m)["message"]["data"]):
            self.assertEqual((got["what"], got["tree"], got["lang"]), ("gift", "lon_003", "nl"))
        like = P.apns_body(P.message(plan(settings(), trees=[TREE])[0], "xx", {}))
        self.assertEqual((like["what"], like["lang"], "tree" in like), ("tree", "en", False))

    def test_the_report(self):
        import push_report as R
        sent = [{"kind": "nearby", "lang": "nl", "n": 200}, {"kind": "nearby", "lang": "en", "n": 20}]
        tapped = [{"kind": "nearby", "lang": "nl", "n": 12}]
        self.assertEqual(R.table(sent, tapped, "lang"), [("nl", 200, 12, "6%"), ("en", 20, 0, "te weinig")])
        old, fresh = (NOON - datetime.timedelta(days=40)).isoformat(), NOON.isoformat()
        phones = [{"user_id": "u%d" % i, "created_at": old, "updated_at": fresh if i % 2 else old} for i in range(200)]
        a, b = R.back(phones, NOON, False), R.back(phones, NOON, True)
        self.assertEqual((a[0] + b[0], a[1] + b[1]), (200, 100))

    def test_one_in_ten_hears_nothing_about_trees_nearby(self):
        out = [P.held_out("user-%d" % i) for i in range(5000)]
        self.assertTrue(0.08 < sum(out) / 5000 < 0.12)
        self.assertEqual(out, [P.held_out("user-%d" % i) for i in range(5000)])
        # The app hides the switch for them by the same sum, written in SQL.
        with open(os.path.join(P.ROOT, "supabase", "push.sql"), encoding="utf-8") as fh:
            self.assertIn("'held', ('x' || substr(md5('trees nearby ' || me.id::text), 1, 7))::bit(28)::int % 10 = 0", fh.read())
        self.assertEqual(P.HOLDOUT, 10)

    def test_apple_answers(self):
        class R:
            def __init__(self, out): self.stdout = out
        m = {"title": "b", "body": "", "link": "/activity", "kind": "followers"}

        def run(*answers):
            left = list(answers)
            seen = []
            def go(cmd, input, **kw):
                self.assertNotIn("TOKEN", " ".join(cmd))  # visible in the process list
                seen.append(input)
                return R(left.pop(0))
            return P.apns_send("TOKEN", m, "JWT", go), seen
        self.assertEqual(run("\n200")[0], "ok")
        self.assertEqual(run('{"reason":"Unregistered"}\n410')[0], "gone")
        self.assertEqual(run('{"reason":"InvalidProviderToken"}\n403')[0], "error")
        answer, seen = run('{"reason":"BadDeviceToken"}\n400', "\n200")  # a debug build
        self.assertEqual(answer, "ok")
        self.assertIn("sandbox", seen[1])
        self.assertNotIn("body", P.apns_body(m)["aps"]["alert"])

    def test_the_apple_pass_is_signed_the_way_apple_reads_it(self):
        from cryptography.hazmat.primitives import hashes, serialization
        from cryptography.hazmat.primitives.asymmetric import ec, utils
        import base64
        key = ec.generate_private_key(ec.SECP256R1())
        pem = key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8,
                                serialization.NoEncryption()).decode()
        head, sig = P.apns_jwt(pem, "KEYID").rsplit(".", 1)
        raw = base64.urlsafe_b64decode(sig + "==")
        self.assertEqual(len(raw), 64)
        der = utils.encode_dss_signature(int.from_bytes(raw[:32], "big"), int.from_bytes(raw[32:], "big"))
        key.public_key().verify(der, head.encode(), ec.ECDSA(hashes.SHA256()))

    def run_main(self, on, sent, wrote, trip=None, lang="en", share=100):
        """main() whole, with a made-up database and phones that only remember."""
        from unittest import mock
        now = datetime.datetime.now(P.UTC)
        old = (now - datetime.timedelta(days=10)).isoformat()
        users = [u for u in ("u%d" % i for i in range(40)) if not P.held_out(u)][:3]
        tz = next(z for z in ("UTC", "Asia/Tokyo", "America/New_York", "Pacific/Auckland") if not P.quiet(now, z))
        phones = [{"token": "t" + u, "user_id": u, "platform": "ios", "lang": lang, "tz": tz, "updated_at": old} for u in users]
        rows = [settings(user_id=u, place_lat=52.4, place_lng=4.9, nearby_at=old, saved_at=old, reactions_at=old,
                         followers_at=old, following_at=old, nearby_n=0) for u in users]

        def req(path, method="GET", body=None, prefer=None):
            if method != "GET":
                wrote.append((method, path, body))
                return None
            return phones if "push_tokens" in path else [r for r in rows if r["user_id"] in path] if "push_settings" in path else []

        real, tripped = P.message, []

        def message(it, *a, **k):
            if trip and len(wrote) == 1 and not tripped:  # one account, once
                tripped.append(1)
                raise KeyError(trip)
            return real(it, *a, **k)
        with mock.patch.object(P, "_req", req), mock.patch.object(P, "switched_on", lambda: on), \
                mock.patch.object(P, "trees_share", lambda: share), \
                mock.patch.object(P, "message", message), mock.patch.dict(os.environ, {"SUPABASE_SERVICE_KEY": "x"}), \
                mock.patch.object(P, "senders", lambda: {"ios": lambda t, m: sent.append((t, m)) or "ok"}), mock.patch("builtins.print"):
            return P.main(["--send"])

    def test_the_whole_run(self):
        sent, wrote = [], []
        self.assertEqual(self.run_main(True, sent, wrote), 0)
        self.assertEqual(len({t for t, _ in sent}), 3)
        self.assertTrue(all(m["title"] and m["body"] and m["link"] for _, m in sent))

    def test_our_own_phones_are_not_counted(self):
        real, P.is_ours = P.is_ours, lambda u: True
        try:
            sent, wrote = [], []
            self.run_main(True, sent, wrote)
        finally:
            P.is_ours = real
        self.assertTrue(sent)
        self.assertFalse([w for w in wrote if "push_sent" in str(w)])

    def test_trees_have_a_switch_of_their_own(self):
        # Hidde, 2026-12-22: the messages about people for everybody, trees for a few first.
        sent, wrote = [], []
        self.assertEqual(self.run_main(True, sent, wrote, share=0), 0)
        self.assertEqual(sent, [])  # nothing about people waited in this made-up run
        users = ["user-%d" % i for i in range(3000)]
        few, more = ({u for u in users if P.hears_trees(u, n)} for n in (10, 25))
        self.assertTrue(few < more and 0.08 < len(few) / 3000 < 0.12)
        self.assertFalse(any(P.hears_trees(u, 0) for u in users))

    def test_the_town_is_the_one_they_would_name_and_never_stops_a_message(self):
        from unittest import mock
        asked = []
        with mock.patch.object(P, "_req", lambda path, *a: asked.append(path) or [
                {"name": "Okayama", "lat": 34.66, "lng": 133.92, "pop": 700000},
                {"name": "Kurashiki", "lat": 34.59, "lng": 133.77, "pop": 480000},
                {"name": "Hamlet", "lat": 34.60, "lng": 133.80, "pop": 1200}]):
            self.assertEqual(P.town((34.6, 133.8)), "Kurashiki")  # not the largest, not the closest
        self.assertIn("order=pop.desc", asked[0])
        with mock.patch.object(P, "_req", side_effect=OSError("down")):
            self.assertIsNone(P.town((35.6, -88.8)))
        self.assertIsNone(P.town(None))

    def test_another_language_hears_no_tree_yet(self):
        sent, wrote = [], []
        self.assertEqual(self.run_main(True, sent, wrote, lang="nl"), 0)
        self.assertEqual(sent, [])  # nothing, not an English message
        self.assertFalse(any("nearby_told" in str(b) for _, _, b in wrote))  # and no tree spent on them
        with mock_langs({"en", "nl"}):
            sent = []
            self.assertEqual(self.run_main(True, sent, [], lang="nl"), 0)
            # The switch lets a language join, but the five templates of 2026-12-21 are English only:
            # until they are translated a Dutch phone gets no first message rather than an English one.
            self.assertTrue(all(m["lang"] == "nl" for _, m in sent))

    def test_the_switch_stops_every_send(self):
        sent, wrote = [], []
        self.assertEqual(self.run_main(False, sent, wrote), 0)
        self.assertEqual((sent, wrote), ([], []))

    def test_one_account_that_trips_does_not_stop_the_rest(self):
        sent, wrote = [], []
        self.assertEqual(self.run_main(True, sent, wrote, trip="x"), 1)  # red, so somebody learns
        self.assertEqual(len(sent), 2)

    def test_gather_respects_blocks_and_private_profiles(self):
        rows = {
            "sightings": [{"id": "s1", "user_id": "me", "tree_id": "x_001", "added": True}],
            "feed_trees": [{"tree_id": "x_001", "tree_name": "Cedar", "url": "/x/cedar"}],
            "photo_likes": [{"photo_id": "s1", "user_id": u, "created_at": AFTER} for u in ("pal", "foe", "me")],
            "tree_notes": [{"tree_id": "x_001", "user_id": u, "body": "Wat een boom", "created_at": AFTER} for u in ("shy", "me")],
            "visited": [{"user_id": "me", "tree_id": "x_009"}],
            "blocks": [{"blocker": "me", "blocked": "foe"}],
            "profiles": [{"user_id": "pal", "display_name": "Pal"}, {"user_id": "foe", "display_name": "Foe"},
                         {"user_id": "late", "display_name": "Late"}],  # followed after they shared: no news
        }

        def fake(path, column, ids, step=80):
            table = path.split("/rest/v1/")[1].split("?")[0]
            if table == "follows":
                return ([{"follower": "foe", "followee": "me", "created_at": AFTER}] if column == "followee" else
                        [{"follower": "me", "followee": u, "created_at": at} for u, at in
                         (("pal", BEFORE), ("shy", BEFORE), ("late", "2099-01-01T00:00:00+00:00"))])
            if table == "feed":
                if column == "sighting_id":
                    return [{"sighting_id": "s1", "tree_id": "x_001", "tree_name": "Cedar", "url": "/x/cedar"}]
                return [{"user_id": u, "tree_id": "x_001", "tree_name": "Cedar", "url": "/x/cedar", "added_at": AFTER}
                        for u in ("pal", "shy", "late")]
            return [r for r in rows.get(table, [])]
        real, P._in = P._in, fake
        try:
            got = P.gather(["me"], BEFORE)["me"]
        finally:
            P._in = real
        self.assertEqual(got["been"], ["x_009"])
        self.assertEqual([x["who"] for x in got["likes"]], ["Pal"])
        self.assertEqual([x["who"] for x in got["notes"]], [None])
        self.assertEqual(got["followers"], [])
        self.assertEqual([x["who"] for x in got["posts"]], ["Pal"])
        self.assertEqual(len(got["trees"]), 1)


if __name__ == "__main__":
    unittest.main()
