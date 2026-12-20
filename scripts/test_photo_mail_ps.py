"""The ambassador P.S. under the photo-live mail (Hidde, 2026-12-01: "Yes,
build it"): the mail that takes a reader to two photographed trees in one place
asks them, so the separate invitation no longer waits behind the week's rest.
No network, no files written. python3 scripts/test_photo_mail_ps.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sightings_publish as sp

fails = []


def expect(name, ok):
    print(("ok   " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)


REF = "p_c35c044ba2fb9ea5470abeae"   # a code; people.uid() may not resolve it here
UID = sp.people.uid(REF) or REF
PENDING = [{"sighting_id": "s1", "tree_id": "bil_002", "tree_name": "The Bald Cypress of Deusto",
            "city": "Bilbao", "city_slug": "bilbao"}]
TWO = {(UID, "bilbao"): [("The Bald Cypress of Deusto", "bil_002"),
                         ("The Centenary Horse Chestnut", "bil_004")]}
ONE = {(UID, "bilbao"): [("The Bald Cypress of Deusto", "bil_002")]}
OPEN = lambda ref, slug: True    # noqa: E731
TAKEN = lambda ref, slug: False  # noqa: E731

seat = sp.ambassador_seat(REF, PENDING, contributions=TWO, seat_open=OPEN)
expect("two trees in a place with an open seat asks", seat == ("bilbao", "Bilbao", "The Bald Cypress of Deusto"))
expect("one tree is a visit, no ask", sp.ambassador_seat(REF, PENDING, contributions=ONE, seat_open=OPEN) is None)
expect("a taken seat (ambassador there, asked before, never-mail) does not ask",
       sp.ambassador_seat(REF, PENDING, contributions=TWO, seat_open=TAKEN) is None)
other = [dict(PENDING[0], city_slug="madrid", city="Madrid")]
expect("two trees elsewhere do not ask for this mail's place",
       sp.ambassador_seat(REF, other, contributions=TWO, seat_open=OPEN) is None)

subject, body = sp.mail_for(PENDING, first=False, seat_place="Bilbao")
expect("the P.S. stands under the signature",
       body.index("Ancient Trees\n") < body.index("P.S. Bilbao is still looking for an ambassador"))
expect("the P.S. uses the congratulation's words",
       "somebody who adds photos and keeps an eye on the list. Let us know if you're interested." in body)
expect("the mail above the P.S. is unchanged",
       body.split("\nP.S.")[0] == sp.mail_for(PENDING, first=False)[1])
expect("no seat, no P.S.", "P.S." not in sp.mail_for(PENDING, first=False)[1])

# Who is asked and how (Hidde, 2026-12-18): several ambassadors to a place, and
# the full question for somebody with three trees, P.S. before or not.
import datetime  # noqa: E402
import tree_approved as ta  # noqa: E402
import ambassador as amb  # noqa: E402
DAY = datetime.date(2026, 12, 18)
DOC = {"ambassadors": [{"place_slug": "copenhagen", "user_id": "somebody-else"}], "invited": []}
ta.load = lambda path, default: DOC
ta.people.ref = lambda u: u
ta.people.uid = lambda u: u
ta._CONTRIBUTIONS = {("r3", "copenhagen"): [1, 2, 3], ("r2", "copenhagen"): [1, 2],
                     ("r3", "florianopolis"): [1, 2, 3, 4], ("r2", "florianopolis"): [1]}


def kind(u, s, *invited):
    DOC["invited"] = [dict({"user_id": u, "date": "2026-11-22"}, **i) for i in invited]
    return ta.seat_kind(u, s, today=DAY)


PS = {"place_slug": "florianopolis", "note": "asked in a P.S. under the congratulation mail (tree_approved.py)"}
FULL = {"place_slug": "florianopolis", "note": amb.INVITE_ASKED_NOTE}
expect("three trees in a held place: the full question", kind("r3", "copenhagen") == "ask")
expect("two trees in a held place: nothing", kind("r2", "copenhagen") is None)
expect("first trees in an open place: the P.S.", kind("r2", "bilbao") == "ps")
expect("Florianopolis: a P.S. does not close the full question", kind("r3", "florianopolis", PS) == "ask")
expect("a P.S. is not repeated", kind("r2", "florianopolis", PS) is None)
expect("the full question goes once", kind("r3", "florianopolis", PS, FULL) is None)
expect("an older invitation counts as the full question",
       kind("r3", "florianopolis", {"place_slug": "florianopolis"}) is None)
expect("a no stays a no", kind("r3", "florianopolis", dict(PS, closed={"why": "no"})) is None)
expect("a no to the role stays a no", kind("r3", "florianopolis", {"place_slug": "*"}) is None)
expect("one full question at a time",
       kind("r3", "copenhagen", dict(FULL, date="2026-12-17")) is None)
DOC["ambassadors"].append({"place_slug": "paris", "user_id": "r3"})
expect("an ambassador elsewhere is not asked", kind("r3", "florianopolis") is None)
DOC["ambassadors"].pop()
did, question = ta.ambassador_ask("r3", "florianopolis", "Florianópolis")
expect("it says what they did", did == "Your photos are on the pages of four trees in Florianópolis now, more than anybody else's")
expect("open place: our ambassador", "be our ambassador for Florianópolis" in question)
ta._CONTRIBUTIONS[("r9", "copenhagen")] = [1, 2, 3]
did2, question2 = ta.ambassador_ask("r3", "copenhagen", "Copenhagen")
expect("a tie never claims the most", "anybody" not in did2)
expect("held place: an ambassador", "be an ambassador for Copenhagen" in question2)
_, full_body = sp.mail_for(PENDING, first=True, seat_place="Bilbao", full_ask=(did, question))
expect("one ask in the mail: no P.S., no tree ask", "P.S." not in full_body and "another old tree" not in full_body)
full_ok, full_why = sp.mailcheck_ok(full_body)
expect("mailcheck passes the mail with the full question" + ("" if full_ok else f": {full_why}"), full_ok)

was = sp.AMBASSADOR_PS
sp.AMBASSADOR_PS = False
expect("the switch off leaves the ask to --invite-scan",
       sp.ambassador_seat(REF, PENDING, contributions=TWO, seat_open=OPEN) is None)
sp.AMBASSADOR_PS = was

ok, why = sp.mailcheck_ok(body)
expect("mailcheck passes the mail with its P.S." + ("" if ok else f": {why}"), ok)

print(f"{len(fails)} failed" if fails else "all passed")
sys.exit(1 if fails else 0)
