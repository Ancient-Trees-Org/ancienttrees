"""A mail that went stays in the send log, whoever else writes beside it.

2027-01-02, 12:09: two sessions each ran outreach_send.py in the main folder.
The mails left half a second apart, and each run wrote the whole log back from
the copy it had read at its start, so the second took the first one's row out.
The same could happen to a row written while private_store.py was talking to
Supabase. No network, no mail, temporary files only.

    python3 scripts/test_send_log.py
"""
import contextlib
import io
import json
import multiprocessing
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import private_store as ps  # noqa: E402

LOG = "data/outreach-sent.json"


def row(to):
    return {"to": to, "date": "2027-01-02"}


def doc(*names):
    return json.dumps({"sent": [row(n) for n in names]}, indent=1) + "\n"


def names(text):
    return [r["to"] for r in json.loads(text)["sent"]]


def other_run_logs(path, name):
    """Another process that reads, appends and writes the log in one go."""
    with open(path) as fh:
        d = json.load(fh)
    d["sent"].append(row(name))
    with open(path, "w") as fh:
        json.dump(d, fh)


def test_a_second_send_beside_it_keeps_both_rows():
    """The real outreach_send.py; the other run logs while this mail leaves."""
    import outreach_send
    import press_links
    seen = {}

    class Server:
        def send_message(self, msg, recent_ok=None):
            other_run_logs(outreach_send.SENT_PATH, "other@example.org")
            seen["path"] = outreach_send.SENT_PATH
            return "resend"

        def quit(self):
            with open(seen["path"]) as fh:
                seen["log"] = fh.read()

    class Brake:
        key = "x"

        def __init__(self, **kw):
            pass

        def check(self):
            return None

        def sent(self, to):
            pass

        def last_look(self):
            return None

    m = outreach_send.mailer
    keep = (outreach_send.SENT_PATH, outreach_send.mail_brake.Brake, m.connect, m.last_sent,
            press_links.dead, sys.argv, dict(os.environ))
    with tempfile.TemporaryDirectory() as d:
        batch = os.path.join(d, "b.json")
        with open(batch, "w") as fh:
            json.dump({"batch": "t", "status": "approved_by_hidde", "mails": [
                {"to": "mine@example.org", "outlet": "x", "subject": "s", "body": "b"}]}, fh)
        try:
            outreach_send.SENT_PATH = os.path.join(d, "sent.json")
            with open(outreach_send.SENT_PATH, "w") as fh:
                fh.write(doc("old@example.org"))
            outreach_send.mail_brake.Brake = Brake
            m.connect, m.last_sent = (lambda *a, **k: Server()), (lambda *a, **k: None)
            press_links.dead = lambda texts: {}
            os.environ.update({"CI": "1", "OUTREACH_SMTP_HOST": "h", "OUTREACH_SMTP_PORT": "1",
                               "OUTREACH_SMTP_USER": "u", "OUTREACH_SMTP_PASS": "p",
                               "OUTREACH_FROM": "Ancient Trees <info@ancienttrees.app>"})
            sys.argv = ["outreach_send.py", batch, "--send"]
            with contextlib.redirect_stdout(io.StringIO()):
                outreach_send.main()
        finally:
            (outreach_send.SENT_PATH, outreach_send.mail_brake.Brake, m.connect, m.last_sent,
             press_links.dead, sys.argv, env) = keep
            os.environ.clear()
            os.environ.update(env)
    assert names(seen["log"]) == ["old@example.org", "other@example.org", "mine@example.org"], names(seen["log"])


def store(table, during):
    """private_store in a temp folder; during(path) runs inside the first read."""
    d = tempfile.mkdtemp()
    os.makedirs(os.path.join(d, "data"))
    os.makedirs(os.path.join(d, "out"))
    path, todo = os.path.join(d, LOG), [during]

    def req(p, method="GET", body=None, prefer=None):
        if method == "POST":
            table.update({r["path"]: r["content"] for r in body})
            return None
        got = [{"path": k, "content": v} for k, v in table.items()]
        if todo:
            todo.pop()(path)
        return got

    ps.ROOT, ps.SNAPSHOT, ps.req = d, ps.snapshot_path(d), req
    return path


def with_store(fn):
    keep = ps.ROOT, ps.SNAPSHOT, ps.req
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            fn()
    finally:
        ps.ROOT, ps.SNAPSHOT, ps.req = keep


def test_a_row_written_during_a_push_stays_and_goes_up_next():
    def steps():
        table = {LOG: doc("a", "far")}
        path = store(table, lambda p: other_run_logs(p, "late"))
        with open(path, "w") as fh:
            fh.write(doc("a", "mine"))
        ps._save_snapshot({LOG: ps._hash(doc("a"))})
        ps.push()
        assert sorted(names(open(path).read())) == ["a", "far", "late", "mine"], names(open(path).read())
        ps.push()
        assert sorted(names(table[LOG])) == ["a", "far", "late", "mine"], names(table[LOG])
    with_store(steps)


def test_a_pull_in_a_new_folder_keeps_a_row_written_meanwhile():
    def steps():
        path = store({LOG: doc("a", "far")}, lambda p: other_run_logs(p, "late"))
        with open(path, "w") as fh:
            fh.write(doc("a"))
        ps.pull()
        assert sorted(names(open(path).read())) == ["a", "far", "late"], names(open(path).read())
    with_store(steps)


def _push_slowly(root, far, asked, go):
    """Another process pushing its row: reads the store, then waits."""
    ps.ROOT, ps.SNAPSHOT = root, ps.snapshot_path(root)

    def req(p, method="GET", body=None, prefer=None):
        if method == "POST":
            with open(far, "w") as fh:
                fh.write(body[0]["content"])
            return None
        with open(far) as fh:
            got = [{"path": LOG, "content": fh.read()}]
        asked.set()
        go.wait(1.5)
        return got
    ps.req = req
    with contextlib.redirect_stdout(io.StringIO()):
        ps.pull()


def test_a_slow_pull_never_puts_back_the_log_from_before_a_push():
    """A pull reads the store; a send is logged and pushed; the pull writes."""
    with tempfile.TemporaryDirectory() as d:
        os.makedirs(os.path.join(d, "data"))
        os.makedirs(os.path.join(d, "out"))
        path, far = os.path.join(d, LOG), os.path.join(d, "far.json")
        for p in (path, far):
            with open(p, "w") as fh:
                fh.write(doc("a"))
        keep = ps.ROOT, ps.SNAPSHOT, ps.req
        ctx = multiprocessing.get_context("spawn")
        asked, go = ctx.Event(), ctx.Event()
        ps.ROOT, ps.SNAPSHOT = d, ps.snapshot_path(d)
        ps._save_snapshot({LOG: ps._hash(doc("a"))})

        def req(p, method="GET", body=None, prefer=None):
            if method == "POST":
                with open(far, "w") as fh:
                    fh.write(body[0]["content"])
                return None
            with open(far) as fh:
                return [{"path": LOG, "content": fh.read()}]
        ps.req = req
        try:
            slow = ctx.Process(target=_push_slowly, args=(d, far, asked, go))
            slow.start()
            assert asked.wait(20)
            other_run_logs(path, "sent")
            with contextlib.redirect_stdout(io.StringIO()):
                ps.push()
            go.set()
            slow.join(20)
        finally:
            ps.ROOT, ps.SNAPSHOT, ps.req = keep
        with open(path) as fh:
            assert names(fh.read()) == ["a", "sent"]
        with open(far) as fh:
            assert names(fh.read()) == ["a", "sent"]


def _add_many(path, who):
    import send_log
    for n in range(25):
        send_log.add(row("%s%d" % (who, n)), path)


def test_four_runs_at_once_lose_nothing():
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "sent.json")
        with open(path, "w") as fh:
            fh.write(doc())
        ctx = multiprocessing.get_context("spawn")
        runs = [ctx.Process(target=_add_many, args=(path, w)) for w in "abcd"]
        for r in runs:
            r.start()
        for r in runs:
            r.join(60)
        with open(path) as fh:
            assert len(set(names(fh.read()))) == 100
        assert os.listdir(d) == ["sent.json"], os.listdir(d)


def test_a_broken_log_is_never_replaced_by_one_row():
    import send_log
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "sent.json")
        with open(path, "w") as fh:
            fh.write('{"sent": [')
        try:
            send_log.add(row("a"), path)
        except ValueError:
            with open(path) as fh:
                assert fh.read() == '{"sent": ['
            return
    raise AssertionError("a log that cannot be read was overwritten")


def test_every_writer_goes_through_send_log():
    """No script writes the log by itself: a dump to a name for this file."""
    import re
    here = os.path.dirname(os.path.abspath(__file__))
    bad = []
    for f in sorted(os.listdir(here)):
        if not f.endswith(".py") or f.startswith("test_") or f == "send_log.py":
            continue
        with open(os.path.join(here, f), encoding="utf-8") as fh:
            text = fh.read()
        vars_ = set(re.findall(r"^\s*(\w+)\s*=\s*[^\n]*(?:\n\s+)?[^\n]*outreach-sent\.json\"\)?", text, re.M))
        vars_ |= {"SENT_LOG", "SENT_PATH", "sent_log_path"} if "outreach-sent.json" in text or "SENT_LOG" in text else set()
        for v in vars_:
            if re.search(r"(open\((?:mailer\.)?%s,\s*[\"']w|(?<![\w.])%s\.write_text|_save\(%s\b)" % (v, v, v), text):
                bad.append("%s writes %s itself" % (f, v))
    assert not bad, bad


if __name__ == "__main__":
    failed = 0
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print("ok", name)
            except (AssertionError, ImportError) as e:
                failed += 1
                print("FAIL", name, type(e).__name__, str(e)[:300])
    sys.exit(1 if failed else 0)
