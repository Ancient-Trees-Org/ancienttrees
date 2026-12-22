"""opt_out.py: a reply asking to be taken off joins do_not_contact; a tree
question or our own quoted footer never does. Clare's reply of 2026-12-13.

Run: python3 scripts/test_opt_out.py"""
import json
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import opt_out as oo

CLARE = """Hi
Please could you take me off your mailing list.
Thanks, Clare

On Sun, 13 Dec 2026 at 10:02, Ancient Trees <info@example.org> wrote:
> Ancient Trees is out on Android.
> Not for you? Reply and we will not write again.
"""


def files():
    d = pathlib.Path(tempfile.mkdtemp())
    sent, led = d / "sent.json", d / "led.json"
    sent.write_text(json.dumps({"do_not_contact": ["old@example.org"], "sent": []}))
    return sent, led


def dnc(sent):
    return json.loads(sent.read_text())["do_not_contact"]


def test_clare_goes_on_the_list_once():
    sent, led = files()
    got = oo.check("Reader@Example.org", "Re: Ancient Trees is out on Android", CLARE,
                   "<m1>", "Sun, 13 Dec 2026 23:36", sent, led)
    assert got and "take me off" in got.lower(), got
    assert dnc(sent) == ["old@example.org", "reader@example.org"]
    assert oo.check("reader@example.org", "", CLARE, "<m1>", "", sent, led) is None
    assert dnc(sent).count("reader@example.org") == 1


def test_our_quoted_footer_is_not_their_word():
    body = "Lovely, I will visit the oak in spring!\n\nOn Sun, 13 Dec 2026, Ancient Trees wrote:\n> Reply unsubscribe and we stop."
    assert oo.asks_off("Re: Ancient Trees", body) is None
    assert oo.asks_off("Re: x", "Great!\n> unsubscribe") is None


def test_tree_words_are_not_a_no():
    for body in ("Please remove the wrong pin, the tree stands 20 m north.",
                 "Stop by the chestnut when you are in Bath.",
                 "The tree was taken off the register in 2019."):
        assert oo.asks_off("Re: Ancient Trees", body) is None, body


def test_other_languages():
    for body in ("Graag afmelden voor deze mails.", "Bitte keine E-Mails mehr.",
                 "Merci de me désabonner.", "Por favor, darme de baja.",
                 "Vorrei disiscrivermi.", "Não quero mais receber estes emails.", "配信停止をお願いします"):
        assert oo.asks_off("Re: Ancient Trees", body), body
    assert oo.asks_off("Unsubscribe", "")


def test_undo_sticks():
    sent, led = files()
    oo.check("second@example.org", "", "Take me off please", "<m2>", "", sent, led)
    assert oo.undo("second@example.org", sent, led) == 1
    assert "second@example.org" not in dnc(sent)
    assert oo.check("second@example.org", "", "Take me off please", "<m2>", "", sent, led) is None
    assert "second@example.org" not in dnc(sent)


def test_undo_survives_the_store():
    """push() unions lists, so a removal has to go up with replace()."""
    import private_store as ps
    d = pathlib.Path(tempfile.mkdtemp())
    (d / "data").mkdir()
    p, up = "data/outreach-sent.json", []
    (d / p).write_text('{"do_not_contact": []}')
    old = '{"do_not_contact": ["a@example.org"]}'
    assert "a@example.org" in ps.merged(p, (d / p).read_text(), old)
    keep = ps.ROOT, ps.SNAPSHOT, ps.req
    try:
        ps.ROOT, ps.SNAPSHOT = str(d), str(d / "snap.json")
        ps.req = lambda path, method="GET", body=None, prefer=None: up.extend(body)
        ps.replace([p])
    finally:
        ps.ROOT, ps.SNAPSHOT, ps.req = keep
    assert up == [{"path": p, "content": '{"do_not_contact": []}'}], up


def test_no_send_log_refuses():
    d = pathlib.Path(tempfile.mkdtemp())
    try:
        oo.check("second@example.org", "", "unsubscribe", "<m3>", "", d / "none.json", d / "led.json")
    except SystemExit:
        return
    raise AssertionError("wrote without a pulled send log")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
