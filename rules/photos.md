# Rules: photos

What holds today. The judge's steps: BRIEF_READER_JUDGE.md. The text this replaces, with Hidde's words and dates: archive/rules-before-2026-12-28/evening/.

## What may be used

- **CC0, CC BY 4.0, CC BY-SA 4.0, Unsplash, KOGL Type 1** (Korean government, code A only) **or Licence Ouverte** (French government, the photograph inside the licensed dataset, credit with its update date), attribution recorded, or given with a recorded yes. **Another free licence is added here without asking Hidde**, once read at the source: commercial use allowed, and it covers the photograph, not only the list that links to it. Never CC 1.0 to 3.0: a missing credit there is an invoice (`licence_ok()` in photo_hunt.py, qa `check_no_old_cc_photo()`). Never monumentaltrees.com, Google Maps, or AI imagery presented as a photo. A visible credit only where the licence asks for it.
- **A mailed photograph goes up at once when the mail says we may use it**, or when it answers our own ask for photos. The licence reads "Provided by <name>", and the yes goes in `permission` {words, date} (for our own ask: our ask and their reply), kept in the data, never on a page. Without such words the reply asks, and it goes up the day they agree. qa `check_a_given_photo_records_the_yes()`.
- **Every mailed file and photo link gets its own outcome**, per file, not per thread: `outreach_inbox.py --read` saves them, `python3 scripts/mail_photos.py --open` lists them, `--set <file|url> live <city>/<id> | declined "why" | waiting "what we asked"` closes them. Late after 24 hours, and a `waiting` nobody chased after 14 days.
- **Whose photograph it is** is asked only when something shows it is somebody else's: a watermark, a name over it, another app or site round it, found online. Size or missing camera data is no reason. A screenshot of their own album is cut to the photograph and goes up unasked.
- Instagram takes only a reader's photograph with a phone or photo GPS fix.
- Never ask Hidde to photograph or visit anything.

## A copyright notice

The photograph comes down within a day, then we decide. The "Copyright" link in every footer opens /contribute?kind=copyright. The reader judge runs `scripts/copyright_claims.py --open` and `--take-down` first; a session decides with Hidde (`--decide`); a second upheld claim withholds an account's photographs. Playbook, mails and the answer to an agency: COPYRIGHT_CLAIMS.md. qa `check_the_copyright_route_holds()`.

## Good enough

- **Look at the pixels before approving.** A filename decides what to look at, never what ships.
- **The Cadiz standard**: the tree fills the frame, not distant and not a bark close-up, daylight and colour, in leaf beats bare (tiebreaker only), and it survives the card's centre crop. For stock: better nothing than a random tree, and POOR in `python3 scripts/photo_light.py` ends a candidate. **A photograph a person sent ships when it is this tree, in daylight and colour**, whatever that score says.
- **Off the page, lead and gallery**: a blurred one (the tree goes live without it and the reader is asked for a sharp one), one under 300 pixels on the long edge, one with text laid over it, one with plain bands until a judge has looked (`--allow bars ... --crop`). `scripts/photo_checks.py` finds these, except text, which the judge has to see.
- **A new photo rule is run once over everything live**, and its row in data/photo-checks.json carries that day in `swept` (preflight `check_live_photographs_pass_the_photo_checks()`).

## The same tree

- Every route compares: a new, further or swapped photograph must show the tree on the page. A "yes" names an `anchor` on the tree itself, not the setting, and needs the blind `trunk-blind` agent's yes too, except a swap within one reader's send (`close_up`) (qa `check_a_new_photo_is_the_same_trunk()`).
- When neither look can match it and nothing real speaks against it, it goes up. A "no" from a look, or GPS that contradicts it, holds it (`against()` in sightings_publish.py). photo_checks.py also refuses one picture on two trees and a photograph taken over 1 km from our pin.
- What neither judge can settle goes to Hidde in the digest with its pictures (`scripts/ask_hidde.py --add|--answer`).
- **Two different trunks are two trees.** Ours comes off only when a source, not the reader's word alone, says it was the wrong one (`ours_was_wrong`, qa `check_a_replaced_lead_is_the_same_tree()`). Possibly the wrong trunk: `held`.

## Which photograph leads

- **The best one by the Cadiz standard**, never simply the first or the newest. A reader's leads over a stock one and is never swapped back for it (`python3 scripts/lead_photo.py --list|--swap`).
- Close-ups of bark, a plaque or leaves go in the gallery. When one reader sent both, their whole view leads without asking Hidde (`--swap ... close_up`).
- `people_shown` (somebody you notice in it) never leads over one without people. `sign_subject` (a photo of a sign) never leads over the tree. `tree_small` (something else fills the frame) never leads beside a better one and is the Feed's last choice.
- The Feed shows the best photo of a visit, never the newest (`best_of_visit`), and no card when there is only a sign (`best_frame`).

## Seasons

- The judge records `season_seen` (`snow|bare|blossom|fresh_leaf|green|turning`) from the pixels, and leaves it out when the photo shows no season. The month chooses only among the seasons the look allows (`python3 scripts/season_seen.py --set|--check|--todo`; a `--check` hit is a wrong date or another tree). It is no control for readers: they use the report button. qa `check_a_photo_is_filed_by_what_it_shows()`.
- Without a date, a photograph goes into the season it plainly shows: snow or frost is winter, `taken_month` 1 (7 in the south) plus `taken_month_basis`.

## Size and loading

- **A photograph loads at the size it is shown, never the original**, on web, iPhone and Android. Every `<img>` goes through `imgSrcset()` (`img_srcset()` in Python) with `sizes` that match its box; a copied card gets its new box's `sizes`. Only the website's hero may take the original.
- We host -250, -500, -800 and -1200 copies (`vendor_photos.py --small`; Wikimedia's come through photos.yml `--phone`). A request names a width we host, or it falls through to the original.
- **Measured on both surfaces**: `photocheck.py` daily on the live site (a photo that does not load is red, a soft or heavy one goes on the weekly list) and qa `check_the_app_never_loads_our_original()` for the phones. A new place a photograph appears joins photocheck. Never write that the other surface is fine without measuring it.

## Finding stock photographs

`photo_hunt.py` (into data/photo-queue.json), `photo_fetch.py --zero --out <dir> --per-tree 3`, `photo_verdicts.py`, `photo_last_resort.py`. `famous_trees.py` is a research list only. Wikimedia allows about one fetch per three seconds, sizes 250, 330, 500 and 960. A geotag settles which trunk.
