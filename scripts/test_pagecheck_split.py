#!/usr/bin/env python3
"""Sharing the browser check between Chromes drops no check and doubles none,
and a small copy of a photograph never outlives the photograph.

    python3 scripts/test_pagecheck_split.py
"""
import contextlib
import io
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pagecheck as pc  # noqa: E402
import vendor_photos as vp  # noqa: E402

CALLS = []


def stand_in(name):
    def fake(browser, base, *args):
        CALLS.append((name,) + tuple(repr(a) for a in args))
        return ([], 1) if name == "walk_buttons" else []
    return fake


WALKS = [n for n in dir(pc) if n == "check" or n == "walk" or n.startswith("walk_")]
for n in WALKS:
    setattr(pc, n, stand_in(n))


def everything():
    del CALLS[:]
    with contextlib.redirect_stdout(io.StringIO()):
        pc.run_pages(None, None, "", [])
        pc.run_walk(None, None, "", [])
    return list(CALLS)


alone = everything()
assert {c[0] for c in alone} == set(WALKS), "never run: %s" % (set(WALKS) - {c[0] for c in alone})
with tempfile.TemporaryDirectory() as d:
    pc.CLAIMS = d
    first = everything()
    assert sorted(first) == sorted(alone), "sharing drops a check"
    assert len(os.listdir(d)) == len(alone), "two checks share one claim"
    assert everything() == [], "a check is done by two Chromes"
    # one taken elsewhere is the only one the rest leaves
    os.remove(os.path.join(d, sorted(os.listdir(d))[0]))
    assert len(everything()) == 1
pc.CLAIMS = None

# The store of small copies: same photograph, same copy; another one, its own.
made = []
vp.fit = lambda blob, width, quality=82: made.append(blob) or b"small " + blob
with tempfile.TemporaryDirectory() as d:
    k = vp.Kept(d)
    assert k.fit(b"oak", 250) == k.fit(b"oak", 250) == b"small oak" and made == [b"oak"]
    assert k.fit(b"elm", 250) == b"small elm", "a replaced photograph kept its old copy"
    k.fit(b"oak", 800)
    assert len(made) == 3
    k = vp.Kept(d)
    k.fit(b"elm", 250)
    with contextlib.redirect_stdout(io.StringIO()):
        k.close()
    assert len(made) == 3 and len(os.listdir(d)) == 1, "the store keeps what nothing uses"
print("ok: %d checks, each once, and the small copies follow their photograph" % len(alone))
