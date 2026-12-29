#!/usr/bin/env python3
"""What reaches the server feed (scripts/feed_publish.py, 2026-11-26): only
what the judge looked at, never our own accounts, a reader's tree once."""
import os
import sys

os.environ.setdefault("SUPABASE_SERVICE_KEY", "test-service-key")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import feed_publish as fp  # noqa: E402


def photo(sid, who="p_reader", **kw):
    return dict(url=f"https://ancienttrees.app/photos/{sid}.jpg", source="contributor",
                sighting_id=sid, contributor_user_id=who, **kw)


def city(*trees):
    return [("somewhere", {"city": "Somewhere", "trees": list(trees)})]


def tree(tid, **kw):
    t = {"id": tid, "name": f"The Oak {tid}", "location": {"latitude": 1.0, "longitude": 2.0}}
    t.update(kw)
    return t


def test_a_readers_tree_is_one_tree_row():
    rows = fp.collect(city(tree("a_001", found_by_reader={"sighting_id": "s1", "date": "2026-11-25"},
                                photo=photo("s1"))), mine=set(), ok={})
    assert list(rows) == ["s1"] and rows["s1"]["kind"] == "tree"
    assert rows["s1"]["place"] == "Somewhere" and rows["s1"]["tree_name"] == "The Oak a_001"


def test_a_photo_on_our_tree_is_a_photo_row():
    rows = fp.collect(city(tree("a_002", photos=[photo("s2")])), mine=set(), ok={})
    assert rows["s2"]["kind"] == "photo"


def test_an_unjudged_strip_photo_waits_for_the_judge():
    t = tree("a_003", photos=[photo("s3", live_first_on="2026-11-26")])
    assert fp.collect(city(t), mine=set(), ok={}) == {}
    assert "s3" in fp.collect(city(t), mine=set(), ok={"s3": "2026-11-26"})


def test_never_our_own_accounts():
    t = tree("a_004", photos=[photo("s4", who="p_ours")])
    assert fp.collect(city(t), mine={"p_ours"}, ok={}) == {}


def test_a_second_frame_is_not_a_post_of_its_own():
    t = tree("a_006", photos=[photo("s6"), photo("s6-extra-1")])
    assert list(fp.collect(city(t), mine=set(), ok={})) == ["s6"]


def test_a_row_without_a_day_takes_its_notes_latest_date():
    t = tree("a_007", found_by_reader={"tip": "mail"},
             photo=photo("t7", note="sent 2026-11-15, looked at 2026-11-17"))
    assert fp.collect(city(t), mine=set(), ok={})["t7"]["_day"] == "2026-11-17"


def test_a_commons_photo_is_not_a_readers():
    t = tree("a_005", photo={"url": "https://x/y.jpg", "source": "commons"})
    assert fp.collect(city(t), mine=set(), ok={}) == {}


def test_a_sign_is_never_a_post():
    # Hidde, 2026-12-18: the Auteuil terebinth's board stood in the Feed as a
    # card of its own, beside the same reader's photograph of the tree.
    t = tree("a_008", found_by_reader={"sighting_id": "s8"}, photo=photo("s8"),
             photos=[photo("s9", sign_subject=True)])
    off = {}
    rows = fp.collect(city(t), mine=set(), ok={}, off=off)
    assert list(rows) == ["s8"] and list(off) == ["s9"]


def test_a_sign_sent_with_the_tree_shows_the_tree():
    t = tree("a_009", photo=photo("z1", who="p_other"),
             photos=[photo("s10", sign_subject=True), photo("s10-extra-1", sign_subject=True),
                     photo("s10-extra-2")])
    rows = fp.collect(city(t), mine=set(), ok={})
    assert rows["s10"]["_photo"]["sighting_id"] == "s10-extra-2"
    assert fp.picture_name("s10", rows["s10"]["_photo"]) == "s10-x2.jpg"


def test_the_post_shows_the_pages_lead_when_it_was_sent_along():
    t = tree("a_010", found_by_reader={"sighting_id": "s11"}, photo=photo("s11-extra-1"),
             photos=[photo("s11")])
    rows = fp.collect(city(t), mine=set(), ok={})
    assert list(rows) == ["s11"] and rows["s11"]["_photo"]["sighting_id"] == "s11-extra-1"


def test_never_another_persons_photograph_under_this_name():
    t = tree("a_011", photo=photo("s12", who="p_a"), photos=[photo("s13", who="p_b", sign_subject=True)])
    rows = fp.collect(city(t), mine=set(), ok={})
    assert list(rows) == ["s12"]


def test_a_row_waits_until_its_page_opens():
    # 2026-11-29: tiles in New from visitors led to a 404 for the twenty
    # minutes between the judge's commit and the deploy.
    fp._LIVE.clear()
    asked = []

    def site(path):
        asked.append(path)
        return {"/boston/willow-pond-dawn-redwood": 404, "/boston": 200}.get(path)
    assert not fp.page_is_live("/boston/willow-pond-dawn-redwood", site)
    assert fp.page_is_live("/boston#tree=bos_017", site)
    # An unreachable site never holds the feed back.
    assert fp.page_is_live("/somewhere/else", site)
    assert asked == ["/boston/willow-pond-dawn-redwood", "/boston", "/somewhere/else"]
    fp._LIVE.clear()


def test_a_file_too_small_for_a_tile_gives_way_to_a_sharp_frame_of_the_same_send():
    # dtr_001, 2026-12-20: a 194 px lead stood blurred in the Feed while the
    # same reader's 1200 px photograph of the tree was on the page.
    tiny, big = photo("s12-extra-1", width=194), photo("s12", width=1200)
    t = tree("a_012", found_by_reader={"sighting_id": "s12"}, photo=tiny, photos=[big])
    assert fp.collect(city(t), mine=set(), ok={})["s12"]["_photo"] is big
    # A sign is no way out, and a small photograph alone keeps its card.
    t = tree("a_013", found_by_reader={"sighting_id": "s12"}, photo=tiny, photos=[dict(big, sign_subject=True)])
    assert fp.collect(city(t), mine=set(), ok={})["s12"]["_photo"] is tiny


def test_the_best_photograph_stands_for_a_visit_not_the_newest():
    # per_005, 2026-12-28: the car park view, sent last, was the card in New
    # from visitors while the same reader's whole trunk led the tree's page.
    t = tree("a_014", photo=photo("lead"), photos=[photo("sign", sign_subject=True), photo("carpark")])
    ok, off = {k: "2026-12-28" for k in ("lead", "sign", "carpark")}, {}
    rows = fp.collect(city(t), mine=set(), ok=ok, off=off)
    assert list(rows) == ["lead"] and set(off) == {"sign", "carpark"}
    # A post from before the rule keeps its place, and its hearts.
    old = {k: "2026-12-01" for k in ok}
    assert set(fp.collect(city(t), mine=set(), ok=old)) == {"lead", "carpark"}
    # Sent within 24 hours counts, whatever day the judge looked.
    sent = {"lead": "2026-12-27T23:30:00+00:00", "carpark": "2026-12-28T01:00:00+00:00"}
    assert list(fp.collect(city(t), mine=set(), ok={"lead": "2026-12-27", "carpark": "2026-12-28"}, sent=sent)) == ["lead"]


def test_a_photo_with_the_tree_far_off_is_the_visits_last_choice():
    # The lead is somebody else's, so page order alone would pick the car park.
    t = tree("a_017", photo=photo("theirs", who="p_b"),
             photos=[photo("carpark", tree_small=True), photo("trunk", people_shown=True)])
    ok = {k: "2026-12-28" for k in ("theirs", "carpark", "trunk")}
    assert set(fp.collect(city(t), mine=set(), ok=ok)) == {"theirs", "trunk"}
    # Alone it keeps its card, and within one send the closer frame is shown.
    t = tree("a_018", photos=[photo("s18", tree_small=True)])
    assert "s18" in fp.collect(city(t), mine=set(), ok={"s18": "2026-12-28"})
    t = tree("a_019", photos=[photo("s19", tree_small=True), photo("s19-extra-1")])
    assert fp.collect(city(t), mine=set(), ok={})["s19"]["_photo"]["sighting_id"] == "s19-extra-1"


def test_the_judge_is_asked_when_the_words_say_far_off():
    import sightings_publish as sp
    assert sp.SMALL_WORD.search("A wide view across the car park to the fenced Old Jarrah")
    assert not sp.SMALL_WORD.search("The whole Old Jarrah from the carpark side in daylight")
    entry = {"tree_id": "x", "tree_name": "X", "user_id": "u", "sighting_id": "s"}
    assert sp.photo_block(entry, 1, 1, "", "2026-12-28", tree_small=True)["tree_small"] is True
    assert "tree_small" not in sp.photo_block(entry, 1, 1, "", "2026-12-28")


def test_a_later_visit_and_another_person_keep_their_post():
    t = tree("a_015", photo=photo("lead"), photos=[photo("later"), photo("other", who="p_b")])
    ok = {k: "2026-12-28" for k in ("lead", "later", "other")}
    sent = {"lead": "2026-12-20T10:00:00+00:00", "later": "2026-12-28T10:00:00+00:00",
            "other": "2026-12-20T10:00:00+00:00"}
    assert set(fp.collect(city(t), mine=set(), ok=ok, sent=sent)) == {"lead", "later", "other"}


def test_the_visit_that_added_a_tree_still_says_so():
    t = tree("a_016", found_by_reader={"sighting_id": "first", "date": "2026-12-28"},
             photo=photo("better"), photos=[photo("first")])
    rows = fp.collect(city(t), mine=set(), ok={"better": "2026-12-28", "first": "2026-12-28"})
    assert list(rows) == ["better"] and rows["better"]["kind"] == "tree"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
