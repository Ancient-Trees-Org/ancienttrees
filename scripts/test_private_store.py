"""One folder's old copy never replaces a newer file in the private store.

2026-12-28: 98 repaired press lists were put back to their old text within
minutes, by a folder that shared another folder's record of its last pull.
No network: the table is a dict.
"""
import json
import os
import sys
import tempfile
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import private_store as ps  # noqa: E402

P = "drafts/batches/press-x.json"
OLD, NEW, EDIT = (json.dumps({"mails": [t]}) for t in ("old", "new", "edited"))


def run(steps):
    """steps(store, folder): folder(name, linked) enters a folder on disk."""
    store = {P: OLD}

    def req(path, method="GET", body=None, prefer=None):
        if method == "POST":
            store.update({r["path"]: r["content"] for r in body})
            return None
        q = urllib.parse.unquote(path)
        return [{"path": p, "content": c} for p, c in store.items() if "path=in." not in q or p in q]

    keep = ps.ROOT, ps.SNAPSHOT, ps.req
    with tempfile.TemporaryDirectory() as d:
        def folder(name, linked=None):
            root = os.path.join(d, name)
            if not os.path.isdir(root):
                os.makedirs(root)
                if linked:
                    os.symlink(os.path.join(d, linked, "out"), os.path.join(root, "out"))
                else:
                    os.makedirs(os.path.join(root, "out"))
            ps.ROOT, ps.SNAPSHOT = root, ps.snapshot_path(root)
            return os.path.join(root, P)
        ps.req = req
        try:
            steps(store, folder)
        finally:
            ps.ROOT, ps.SNAPSHOT, ps.req = keep


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as fh:
        fh.write(text)


def test_a_linked_folder_does_not_make_the_main_one_push_its_old_copy():
    def steps(store, folder):
        main = folder("main")
        ps.pull()
        store[P] = NEW                      # repaired from elsewhere
        folder("morning", linked="main")
        ps.pull()
        folder("main")
        ps.push()
        assert store[P] == NEW
        ps.pull()
        assert open(main).read() == NEW
    run(steps)


def test_a_folder_that_never_pulled_replaces_nothing():
    def steps(store, folder):
        write(folder("stale"), OLD)
        store[P] = NEW
        ps.sync()
        assert store[P] == NEW and open(folder("stale")).read() == NEW
    run(steps)


def test_an_edit_after_a_pull_still_goes_up():
    def steps(store, folder):
        here = folder("main")
        ps.pull()
        write(here, EDIT)
        ps.push()
        assert json.loads(store[P]) == json.loads(EDIT)
    run(steps)


def test_a_send_logged_before_any_pull_still_goes_up():
    log = "data/outreach-sent.json"

    def steps(store, folder):
        store[log] = json.dumps({"sent": [{"to": "a"}]})
        write(os.path.join(os.path.dirname(folder("ci")), "..", "..", log), json.dumps({"sent": [{"to": "b"}]}))
        ps.push()
        assert sorted(x["to"] for x in json.loads(store[log])["sent"]) == ["a", "b"]
    run(steps)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
