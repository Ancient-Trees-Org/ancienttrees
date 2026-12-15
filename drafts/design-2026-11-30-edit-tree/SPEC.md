# A reader changes a tree they added, on iPhone, Android and the website

Approved on 2026-11-30 ("Ja, bouw het"): the design in this folder
(index.html, claude.ai/artifact/BaF7zJN57mHrmxySewDmBg). Conventions: CONVENTIONS.md
"Editing what you contributed after you sent it". This file is what every surface
builds to; the iPhone is the reference for interaction and copy, Android copies it
(Airbnb's line), the website draws the same form in Sheet.astro.

## Who sees it

Only the signed-in owner of a tree they added (a sighting with no `tree_id`, any
status). Signed out, or somebody else's tree: no ⋯, no Edit. The control joins
`signed_out_controls_ask()` (qa) and the cross-device list stays as it is: every edit
writes the `sightings` row on the account at once (hard rule 11), nothing is kept on
the device.

## The ⋯ menu

Two items, in this order:
1. **Edit tree** (pencil): opens the edit screen.
2. **Merge with another tree**: only while the tree is not approved and not merged
   (today's rule, unchanged).

"Change the name", "Change the species", "Change the age", "Change the girth" and
"Move the pin" leave the menu. "Remove this tree" moves to the foot of the edit
screen. The page's green "Add" blanks stay; each opens the edit screen.

## The edit screen

A full-screen sheet. iPhone: Cancel (left), "Edit tree" (title), **Save** (right,
bold). Android: close X (left), "Edit tree", Save (right). Web: Sheet.astro, centred
600 wide on a computer, full screen on a phone, Cancel and Save in its head.

Sections, top to bottom:

1. **Photos**: an Add tile (camera or library, the add-a-photo flow that exists), then
   the lead photo and the further photos (at most `maxExtras`), each with its month
   under it ("Oct 2025"; nothing when unknown). Tapping a photo opens a sheet: the
   photo large, **Taken in** with the month (a month picker; the year stays), and
   **Delete photo** (further photos only; the lead photo is the tree, so it goes with
   Remove this tree). Photo add and delete happen at once, with their own confirm;
   Cancel does not undo them.
2. **Where it stands**: a small map with the pin, the place line (the sighting's own
   `place`, never the nearest tree we map) with "From your photo's GPS" when the pin
   came from the photo, and **Move the pin** (PlacePin as today).
3. **About the tree**: Name, Species (the species chooser), Age, roughly, Girth at
   chest height (metres, the existing parser), What makes it special (multi-line) with
   the hint "Your words show on the tree's page with your profile name."
4. **Remove this tree** (red, the existing confirm sheet).

Save writes name, species, age, girth, note and the pin in one `update`, then closes.
Cancel with changes asks "Discard your changes?" (Discard, Keep editing). Copy is
English in the apps and every UIStrings language on the web.

## A tree already on the map: Pending

The feed carries, for every tree a reader found, `sid` (the sighting id) and
`seen` = the reader's own values we last took in:
`{name, species, age, girth_cm, lat, lng}` exactly as the sighting row held them
(scripts/reader_edits.py writes data/reader-edits-seen.json; app-feed.ts reads it).

On the owner's page, when the sighting's current values differ from `seen` (strings
equal after trimming, girth equal, pin within 0.00005 degrees), the status card under
"Approved" reads:

```
Your changes are pending
They show on the tree's page once approved.
```

No `seen` for this tree (not yet live, or feed older than the change): no card.

## Somebody else's tree: Suggest an edit

Approved 2026-11-30 ("Oké, bouw dit"): on any tree of ours, the report menu (the
speech-bubble icon) gets **Suggest an edit** as its first line, the Google Maps,
komoot and AllTrails word. It opens the same screen, titled "Suggest an edit", with
the button **Send** instead of Save, and only these sections: Where it stands (map,
Move the pin) and About the tree (Name, Species, Age, roughly, Girth at chest height),
filled with what the tree has now. No photos, no Remove. Since 2026-12-15 it also has
**Description** (below). Signed out, the line asks to sign in first (`signed_out_controls_ask()`).

Send inserts one row into `tree_reports` with the reader's own token (RLS allows it):
`reason` "suggested edit", `tree_id`, `tree` "<id> (<name>)", `city`, `page`, `lat`/`lng`
only when the pin moved, and `detail` one line per changed field, old and new:

```
name: The oak -> The Tortworth Chestnut
age: (none) -> about 600
pin: 51.63850,-2.45210 -> 51.63912,-2.45188
```

Nothing changed: Send does nothing and the screen closes. After Send the screen closes
with the snackbar "Thanks, we will take a look."

**Pending on somebody else's tree**: the app reads the reader's own `tree_reports`
rows (it already does, WorthIt.standingReports); an open row (`outcome` null) with
reason "suggested edit" on this tree shows the same yellow card on the tree page:

```
Your suggestion is pending
It shows on the tree's page once approved.
```

The reader judge closes it (`tree_reports.py --close`), and the card goes.

## Description, the page's own text (2026-12-15)

Hidde: "Ja, bouw het zo", after Google Maps and komoot: everybody suggests, nobody gets
a right of their own to publish. One multi-line field, **Description**, filled with the
text on the tree's page, under Girth. On Suggest an edit for everybody; on Edit tree only
when the tree is on the map (on the website: on that tree's own page), above What makes it
special. Left alone or emptied, nothing is sent. Changed, it goes as a `tree_reports` row
with reason "suggested edit", from Edit tree too, because that text is ours and not a
field of the reader's row. It is the last thing in `detail`, whole and under its own line:

```
description:
The whole new text, with its own paragraphs.
```

On a translated page of the website: `description (nl):`. The page then shows "Your
suggestion is pending". On Edit tree the text is sent first; when it does not go through,
the screen stays open. The reader judge takes over the text of the place's ambassador word
for word and reads anybody else's as a correction (BRIEF_READER_JUDGE.md).

## The server side

`scripts/reader_edits.py`:
- `--scan`: reads every approved sighting with a published tree, records a first
  snapshot without acting, and lists every sighting whose values differ from its
  snapshot as an edit for the reader judge (old -> new per field).
- `--count`: the number waiting (reader_poll.py wakes the judge on it; reader_backlog.py
  calls one over 24 hours late).
- `--done <sid>`: takes the sighting's current values in as the new snapshot.

The reader judge applies an edit to the tree in data/cities/ under the closed list
(BRIEF_READER_JUDGE.md "Edits to a reader's own tree"): name, species, age (as "by a
reader's estimate"), girth and a pin within 300 m go straight in; a pin further off,
or a fact that is plainly wrong, is a `doubt_*` hold with a reply. Then `--done`.

Description edits update the reader's own note on the tree (their words).
