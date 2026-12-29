"""release_coverage.py refuses what it was built for (Hidde, 2026-12-29): a new test, page or
button of the app that the release check would not have known about."""
import copy
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import release_check  # noqa: E402
import release_coverage as c  # noqa: E402


def said(book=None, before=None, platform="ios", **swap):
    """What it says with these parts of the app made up."""
    kept = {k: getattr(c, k) for k in swap}
    try:
        for k, v in swap.items():
            setattr(c, k, v)
        return "\n".join(c.problems(platform, book or c.ledger(), before))
    finally:
        for k, v in kept.items():
            setattr(c, k, v)


def test_today_is_clean():
    assert c.check() == []


def test_every_walk_is_in_a_stage():
    for platform, stages in (("ios", release_check.ios_stages()), ("android", release_check.android_stages())):
        words = " ".join(w for s in stages for w in s["run"]["cmd"])
        for w in c.walks(platform):
            assert w in words or w in c.ledger()[platform]["walks_left_out"], w
    # The five a list by hand had missed on the day this was built.
    cmd = " ".join(next(s for s in release_check.ios_stages() if s["name"] == "ios-other-walks")["run"]["cmd"])
    for w in ("ActivityWalk", "MailHeartWalk", "MailButtonsWalk", "WayBackLook"):
        assert w in cmd, w


def test_a_new_walk_joins_by_itself():
    real = c.walks
    try:
        c.walks = lambda p: dict(real(p), BrandNewWalk="BrandNewWalk.swift")
        assert "BrandNewWalk" in " ".join(w for s in release_check.ios_stages() for w in s["run"]["cmd"])
    finally:
        c.walks = real


def test_a_new_page_is_refused():
    for p in c.PLACES:
        pages = c.screens(p)
        assert "page Shop is in no button test" in said(platform=p, screens=lambda _: pages + ["Shop"])


def test_a_new_button_is_refused():
    for p in c.PLACES:
        bare = c.untested(p)
        assert "no test touches 'buy-now'" in said(platform=p, untested=lambda _: dict(bare, **{"buy-now": "Shop"}))


def test_a_button_without_a_name_is_refused():
    now = c.unnamed("ios")
    assert "Shop.swift (0 to 1)" in said(unnamed=lambda _: dict(now, **{"Shop.swift": 1}))


def test_the_open_list_cannot_grow():
    book = c.ledger()
    more = copy.deepcopy(book)
    more["ios"]["open"].append("buy-now")
    more["ios"]["screens"]["tree"] = "open: nobody walks it"
    more["ios"]["unnamed"]["total"] += 1
    out = said(book=more, before=book)
    assert "only gets shorter; new in it: buy-now" in out
    assert "not as open: tree" in out
    assert "only goes down" in out


def test_names_are_read_as_the_apps_write_them():
    ios = c.names_in('x.accessibilityIdentifier(compact ? "a-one" : "a-two")\n.primary("Go", id: "b-go")\n'
                     '.accessibilityIdentifier("tile-\\(id)")\n// accessibilityIdentifier("old-one")', "ios")
    assert ios == {"a-one", "a-two", "b-go", "tile-"}
    droid = c.names_in('Modifier.testTag("c-one"), Text("not-this")\ntag = "c-two"\ntestTag("tile-$id")', "android")
    assert droid == {"c-one", "c-two", "tile-"}


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
