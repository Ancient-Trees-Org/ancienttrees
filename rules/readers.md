# Rules: readers

What holds today. The judge's own steps: BRIEF_READER_JUDGE.md. Holding or publishing a reader's tree: rules/research.md "Verify". Mail: rules/mail.md. The text this replaces, with Hidde's words and dates: archive/rules-before-2026-12-28/evening/.

## What comes in

- Submissions sit in the Supabase table `submissions` (needs SUPABASE_SERVICE_KEY), processed ids in data/submissions-processed.json. App photographs come through `scripts/sightings_inbox.py` (queue in data/sighting-queue.json, files in out/sightings/).
- **Every submission gets a verdict**: an `outcome` (`changed|holds|open_question`) and, when answerable, a `reply_text`, sent by `scripts/contributor_reply.py` after mailcheck. The exchange goes in `verify_notes`. qa `check_every_submission_got_a_verdict()`.
- **Never judged blind.** Open the photograph and read the words before any verdict; a run that cannot view it leaves the verdict open. Then look for the trunk in the city's own tree inventory. A note with a story is the start of the page, not a reason to wait. qa `check_a_reader_verdict_looked_at_the_photograph()`.
- **Never put a sender's name on the site**, except a public profile's own name under that person's photograph or note, linked to the profile.
- A photograph or sighting that matches no tree of ours is a lead in data/leads/_sightings.json. Our own photos queue as `mine`: never auto-published, never credited.
- `report detail:` rows belong to the chip row before them; `vote undone` rows are bookkeeping.

## Live first, then checked

- **Public the moment they are sent**: a note on a tree, a photograph in the strip of a tree that already has a lead (`sightings_publish.py --live-first`, undone with `--unstrip <sighting_id>`), and a shared sighting in the Feed (`feed()` in supabase/feed-live.sql, "just shared", the point rounded to about a kilometre). The reader judge looks after, and its verdict confirms them or takes them down.
- Only becoming the lead photograph waits for a look, within hours. On a page without a photograph the first picture is the lead, so that one waits too.
- **Embrace what readers send.** A photo that roughly shows this tree goes in the strip; being weaker than the lead is no reason to hold it. Check `species_match` and `description_match` yourself; a real doubt is a `hold`. `approve` when the tree has no lead, `add` when it has one (theirs then leads and ours moves to the strip, within rules/photos.md "Which photograph leads"), `reject` only for a wrong tree, a wrong subject or a bad frame (rules/photos.md "Good enough" names what stays off the page).
- Apply verdicts with `python3 scripts/sightings_publish.py verdicts.json --send`, never by hand.
- The Feed's clocks run in Supabase (supabase/judge-clock.sql, knock-clock.sql), not on GitHub. `scripts/feed_publish.py` turns a judged sighting into the checked post with its exact pin.

## Their words

- **What a visitor wrote is their note, never quoted or retold in our story.** A fact in it may go in our story as a fact.
- One note per person per tree, dated, no replies between readers, the name only when the profile is public, else "A visitor". A note takes a heart (`photo_likes` id `note-<id>`).
- **What somebody types with a tree they add becomes their note on it** (`scripts/reader_text_notes.py --write`), never over a note they wrote, and only when the field had told them it is public (`WEB_SINCE`; iPhone 1.0.5, Android versionCode 2). Text copied from a website, or that says nothing, goes under `left` in data/reader-text-notes.json. qa `check_a_readers_words_go_public_only_after_the_field_said_so()`.
- **Mail is the one exception**, because it has no note to become: the sender's own sentences may be quoted on the page, once they agree. Copy them into data/outreach-words.json (private; a passage from a book is named, not copied), ask "May we put this on the tree's page, without your name?", and record the yes in `quote_ok`. Their yes is enough: quote it the same run, without Hidde's OK. `reader_words.py` lists only rows with `quote_ok`.
- **A sign at the tree is taken as true.** Read every plaque or board in a photograph, in any language, copy its text into `verify_notes`, name who put it up in `verified_sources`, and use its age, girth, height and history as plain fact, without "by the plaque". The same when a reader only tells us what it says. A source that differs is a line in `verify_notes`, never a reason to leave it out.
- **Notes are read for work** (`scripts/note_checks.py --scan`, closed with `--close`; late after 24 hours). A fact in a note (measurement, planting year, tag, champion title) goes in the fields and the story as theirs. A doubt (wrong trunk, place or species, dead, a wrong fact) starts an investigation, like a report. "Not special" alone never removes a tree: that takes two signals, or one plus a photo of a small tree, and then it is scored again.
- We answer a note only when it showed something on the page was wrong and we corrected it: one answer, shown as Ancient Trees (`note_checks.py --close ... --answer`). No mail goes with a heart or an answer.
- Reading and hiding notes: `scripts/tree_notes.py --new|--seen|--hide <code> <tree_id> "why"`.

## Feedback and reports

- **General feedback is Hidde's to read**: anything a reader wrote in their own words, on a report too. A run never writes `reply_text` on it; a reply goes only from a session on his yes.
- **The judge still handles it** and records it: `scripts/feedback.py --close <id> handled|needs_hidde|doubt "what"` (our summary only). Easy cases are simply solved; only `needs_hidde`, `doubt` and reports left open reach his "Open for you". One-tap votes need nothing.
- A report without words of their own gets the standard thank-you: `tree_reports.py --thank pin|dead`.
- "Could not tell which tree": fix it with a recognition line or a trunk photo.
- **"On the map twice"**: check it is the same trunk (pins, photos, sources), never on their word alone. Keep the richer entry, move across what it lacks, retire the other with `retire.py --reason "duplicate of <id>"`.
- **Pins**: a reader's GPS fix within 300 m replaces an approximate pin by itself (`move_pin()`, records `pin_source`), never a confirmed one. A photograph's GPS beats a pin moved by hand, unless the photo plainly was taken from far off. Decided by the run, never brought to Hidde.

## Mail to a reader

- An added tree going live earns one congratulation mail (`python3 scripts/tree_approved.py --send`).
- A photograph going live mails them: the first at once, later ones bundled, at most one mail a week (`flush_mail()`, data/photo-live-mailed.json, text in drafts/photo-live-mail.md).

## Ambassadors

- **An ambassador's word is followed.** What they send through Suggest an edit for a tree in their place goes on the page as written, every field, unless clearly wrong; never held for doubt or a missing source. When they went to a tree there and say it is gone or should go, it is retired the same day, whatever our sources say.
- A badge is per place, and a place can have several ambassadors. It comes with a yes, never unasked: a request through the button is that yes and is answered with the badge, without Hidde's approval (`ambassador.py --requests --send`); an invitation waits for their reply (`--grant --send`). `--revoke` stays by hand.
- **Who is asked, once per person and place**, in the mail that already goes to them, never a second mail beside it:
  - a tree of theirs goes live: a P.S. under the congratulation;
  - two trees photographed in one place: a P.S. under the photo mail;
  - **three live trees in one place: a real question, not a P.S.**, what they did and then the question, also when a P.S. went before; one such question per person in 60 days (`seat_kind()` in tree_approved.py);
  - `--invite-scan --send` asks whoever no such mail reached.
- A no is recorded (`--declined <account> <place|*> "why"`) and never asked again.
- A public profile is the consent to be named on the city page. `--public` names one whose profile is private and `--grant-named` one without an account, both only on their yes; an organisation beside a name needs its own explicit yes.
- **A quiet ambassador** (`scripts/ambassador_quiet.py`): after 3 months without a sign a check-in, after 9 the question whether they want to stay, after 12 a goodbye and the badge comes off. Any sign starts the count again.
- A quiet ambassador gets no other automatic reminders. Never a request for links or a badge on their site.
- Invitation, request and heads-up mails (`--heads-up --send`) end "Hidde / Ancient Trees". Visitors are asked for their hometown. When a mail to an Apple relay address bounces, check the Sign in with Apple email registration first. Other commands: `--list`, `--sync`, `--link-address`, `--asked`.
