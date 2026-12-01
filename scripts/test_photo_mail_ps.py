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

was = sp.AMBASSADOR_PS
sp.AMBASSADOR_PS = False
expect("the switch off leaves the ask to --invite-scan",
       sp.ambassador_seat(REF, PENDING, contributions=TWO, seat_open=OPEN) is None)
sp.AMBASSADOR_PS = was

ok, why = sp.mailcheck_ok(body)
expect("mailcheck passes the mail with its P.S." + ("" if ok else f": {why}"), ok)

print(f"{len(fails)} failed" if fails else "all passed")
sys.exit(1 if fails else 0)
