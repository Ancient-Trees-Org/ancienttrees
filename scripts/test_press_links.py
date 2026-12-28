"""A dead link to our own site never leaves in a mail (scripts/press_links.py).

2026-12-28: 715 press mails waiting for January linked to pages the Google cut
had removed on 24 December. No network here: the site is a small dict.
"""
import contextlib
import io
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outreach_send  # noqa: E402
import press_links as L  # noqa: E402

S = "https://ancienttrees.app"
TREES = {"trees": [
    {"id": "bri_001", "url": "/bristol/kept-oak", "city_slug": "bristol"},
    {"id": "bri_002", "url": "/bristol#tree=bri_002", "city_slug": "bristol"},
    {"id": "bed_001", "url": "/explore#tree=bed_001", "city_slug": "bedomin"}]}
GONE = {"t": {"bristol/cut-oak": "bri_002", "bedomin/wybicki-oak": "bed_001"},
        "p": {"bedomin": ["Bedomin", 54.1, 18.1]}, "k": {}, "a": {"bristol/older-name": "bristol/cut-oak"}}
LIVE = {S: "", S + "/": "", S + "/bristol": "", S + "/explore": "", S + "/bristol/kept-oak": "",
        S + "/api/trees.json": json.dumps(TREES), S + "/api/gone.json": json.dumps(GONE)}
MOVED = {S + "/moved": "/bristol/kept-oak", S + "/ottawa": "/ottawa/"}


def site(url):
    if url in MOVED:
        return 301, MOVED[url], ""
    return (200, "", LIVE[url]) if url in LIVE else (404, "", "")


def fresh(get=site):
    L._pages.clear()
    L._site.clear()
    L._get = get


def test_links_are_read_as_written():
    text = 'at ancienttrees.app/bristol, or\\nhttps://ancienttrees.app/explore#tree=bri_002\\n info@ancienttrees.app | https://www.ancienttrees.app.'
    assert L.links(text) == ["ancienttrees.app/bristol", S + "/explore#tree=bri_002", "https://www.ancienttrees.app"]
    assert L.full("ancienttrees.app/bristol") == S + "/bristol"


def test_what_is_dead():
    fresh()
    good = [S, S + "/bristol/kept-oak", S + "/explore#tree=bri_002", S + "/bristol#tree=bri_002", S + "/explore#tree=bed_001", S + "/moved"]
    bad = [S + "/bristol/cut-oak", S + "/ottawa", S + "/explore#tree=xxx_009", S + "/bristol#tree=bed_001"]
    assert sorted(L.dead("\n".join(good + bad))) == sorted(bad)


def test_a_site_that_does_not_answer_counts_as_dead():
    fresh(lambda url: (0, "", ""))
    assert L.dead(S + "/bristol/kept-oak") == {S + "/bristol/kept-oak": "no answer, could not be checked"}


def test_the_address_to_use():
    fresh()
    assert L.link_for("bri_001") == S + "/bristol/kept-oak"
    assert L.link_for("bristol/cut-oak") == S + "/explore#tree=bri_002"
    assert L.link_for(S + "/bristol/older-name") == S + "/explore#tree=bri_002"
    assert L.link_for(S + "/bristol#tree=bri_002") == S + "/explore#tree=bri_002"
    assert L.link_for("bedomin/the-wybicki-oak") == S + "/explore#tree=bed_001"
    assert L.link_for("bedomin") == S + "/explore#@54.1,18.1,13z,Bedomin"
    assert L.link_for("bristol/never-was") is None


def test_a_repair_changes_the_link_and_no_word():
    fresh()
    text = "P.S. The Cut Oak, which leans:\n%s/bristol/cut-oak\nand %s/bristol/kept-oak.\n%s/never-was" % (S, S, S)
    now, _new, left = L.repaired(text)
    assert now == text.replace("/bristol/cut-oak", "/explore#tree=bri_002")
    assert left == {S + "/never-was": "answers 404"}


def test_a_repair_of_a_batch_file_reads_as_the_same_mail():
    # In the raw file "\\n" stands right before the link; the first version read
    # no https there and wrote it twice.
    fresh()
    body = "Hi,\n\nP.S. The Cut Oak:\n%s/bristol/cut-oak\n"
    now, _new, left = L.repaired(json.dumps({"mails": [{"body": body % S}]}))
    assert json.loads(now)["mails"][0]["body"] == "Hi,\n\nP.S. The Cut Oak:\n%s/explore#tree=bri_002\n" % S
    assert not left


def send(mails):
    """outreach_send.main() for real, with a mail server that only remembers."""
    went = []

    class Server:
        def send_message(self, msg, recent_ok=None):
            went.append(msg["To"])
            return "test"

        def quit(self):
            pass

    class Brake:
        key = "x"

        def __init__(self, **k):
            pass

        def check(self):
            return None

        def sent(self, to):
            pass

        def last_look(self):
            return None

    keep = (outreach_send.mailer, outreach_send.mail_brake.Brake, outreach_send.SENT_PATH, sys.argv, dict(os.environ))
    connect, last = outreach_send.mailer.connect, outreach_send.mailer.last_sent
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "b.json")
        with open(path, "w") as fh:
            json.dump({"batch": "t", "status": "approved_by_hidde", "mails": mails}, fh)
        with open(os.path.join(d, "sent.json"), "w") as fh:
            json.dump({"sent": []}, fh)
        os.environ.update({"CI": "1", "OUTREACH_SMTP_HOST": "h", "OUTREACH_SMTP_PORT": "1", "OUTREACH_SMTP_USER": "u",
                           "OUTREACH_SMTP_PASS": "p", "OUTREACH_FROM": "Ancient Trees <info@ancienttrees.app>"})
        outreach_send.SENT_PATH = os.path.join(d, "sent.json")
        outreach_send.mail_brake.Brake = Brake
        outreach_send.mailer.connect = lambda *a, **k: Server()
        outreach_send.mailer.last_sent = lambda *a, **k: None
        sys.argv = ["outreach_send.py", path, "--send"]
        out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out):
                outreach_send.main()
        finally:
            _, outreach_send.mail_brake.Brake, outreach_send.SENT_PATH, sys.argv, env = keep
            outreach_send.mailer.connect, outreach_send.mailer.last_sent = connect, last
            os.environ.clear()
            os.environ.update(env)
    return went, out.getvalue()


def test_the_send_holds_a_mail_with_a_dead_link():
    import outreach_continue
    fresh()
    mail = lambda to, link: {"to": to, "outlet": to, "subject": "s", "body": "P.S. An oak:\n%s\n" % link}
    went, out = send([mail("a@x.org", S + "/bristol/kept-oak"), mail("b@x.org", S + "/bristol/cut-oak"),
                      mail("c@x.org", S + "/explore#tree=bri_002")])
    assert went == ["a@x.org", "c@x.org"], out
    assert "HOLD  b@x.org: dead link, %s/bristol/cut-oak answers 404" % S in out
    assert outreach_continue.tally(out) == (2, 1)  # held, so the batch stays open


def test_a_list_with_a_dead_link_is_not_recorded():
    import press_markets
    fresh()
    keep = press_markets.BATCHES
    with tempfile.TemporaryDirectory() as d:
        press_markets.BATCHES = d
        try:
            for name, link, ok in (("good", "/bristol/kept-oak", True), ("bad", "/bristol/cut-oak", False)):
                with open(os.path.join(d, name + ".json"), "w") as fh:
                    json.dump({"mails": [{"body": "An oak:\n" + S + link + "\n"}]}, fh)
                try:
                    press_markets.refuse_dead_links(name)
                    assert ok, name
                except SystemExit as e:
                    assert not ok and "cut-oak" in str(e)
            press_markets.refuse_dead_links("a-dry-round-without-a-file")
        finally:
            press_markets.BATCHES = keep


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
