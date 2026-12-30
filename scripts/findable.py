"""Can somebody standing there find this tree? One answer, read by every check.

Hidde, 2026-10-01: "zo min mogelijk bomen met geen foto en geen exacte pin",
the Google-recovery rule that keeps a tree with neither out of the index and
refuses a new one. Widened by him on 2026-10-04 ("voer dat door"), sitewide,
after being shown that the question underneath it is findability, not
precision: a pin on a SMALL NAMED SITE plus a line saying which tree it is
finds the trunk as surely as a surveyed coordinate. The Three Sisters at the
gate of Magnolia Cemetery are the worked case: two oaks at one entrance,
unmissable once you are standing there, refused by the old rule because the
pin was not "confirmed".

So a tree is findable when it has ANY of:
  1. a usable photograph (not held),
  2. location_precision "confirmed",
  3. location_site {"name": ..., "radius_m": <= SITE_MAX_M} AND a
     how_to_recognise line.
A site is a place you take in at one glance: a churchyard, a cemetery gate, a
square, a cloister, a courtyard, a library lawn. A park, a wood, a campus or a
garden you walk through is not, whatever radius somebody writes down; that is
the verify pass's judgement and BRIEF_RESEARCH.md says so.

preflight.py (refusing a new tree) and thin_pages.py (noindex) both import
this, so the two cannot drift apart the way two copies of one rule always have
here. Removing or loosening it needs Hidde.
"""

SITE_MAX_M = 50

# ADDING is not INDEXING (Hidde, 2026-10-05: "the night runs should keep on
# adding trees", "we just should be considerate about what to add to google",
# "the google situation is grim anyway right - why not make the product
# better?"). Since 2026-10-01 a tree that is not findable was refused outright,
# and with the shelf dry that left the night runs nothing to add: 20 of 41 runs
# from 09-30 to 10-05 shipped no tree with 110 of 120 minutes unspent. A tree on
# the map serves the product whether or not Google sees its page, and
# thin_pages.py already keeps every tree that is not findable out of the index,
# recomputed every deploy, so it enters Google the day it gains a photo or a
# pin. So preflight no longer refuses it. True brings the refusal back.
ADD_NEEDS_FINDABLE = False


def has_photo(tree):
    ph = tree.get("photo") or {}
    return bool(ph.get("url")) and ph.get("status") != "held"


def on_a_small_site(tree):
    site = tree.get("location_site") or {}
    if not isinstance(site, dict):  # a bare name has no radius (2026-11-19 deploy)
        return False
    try:
        r = float(site.get("radius_m"))
    except (TypeError, ValueError):
        return False
    return bool((site.get("name") or "").strip()) and 0 < r <= SITE_MAX_M \
        and bool((tree.get("how_to_recognise") or "").strip())


def findable(tree):
    return has_photo(tree) or tree.get("location_precision") == "confirmed" \
        or on_a_small_site(tree)


# INDEXED again by being FINISHED, on top of a photograph (2026-10-09, Hidde:
# "do this", on being shown that INDEX_NEEDS_PHOTO had taken 2,311 of the 2,822
# tree pages in the proven cities out of Google, pages Google had already been
# showing). A tree page in a proven city (data/depth-roster-frozen.json) returns
# to the index when the enrichment pass has finished it: the tree is findable
# on the ground AND the page carries a measurement, the official register or
# authority record, and concrete visiting facts. That is Google's own
# description of a page worth indexing ("a substantial, complete description",
# "beyond the obvious") and it is what distinguishes the page from the
# AI-drafted-story-alone shape that was demoted. scripts/enrich.py says which
# of the three a tree still lacks (its gaps()); thin_pages.py reads this.
# Outside the proven cities a photograph is still the only way in.
ENRICHED_NEEDS = ("register", "measurement", "access")


def enriched(tree, gaps):
    """gaps: the tree's open gaps from scripts/enrich.py gaps()."""
    return findable(tree) and not (set(ENRICHED_NEEDS) & set(gaps))


# NO NEW TREE UNLESS ITS PAGE IS RICH OR A READER ADDED IT (Hidde, 2026-10-09:
# "Let's not add any more trees unless rich page and or added by user right?").
# Rich is enriched() above, the same rule that returns a page to the index, so
# a tree that may ship is by construction a tree Google may see. A reader's
# tree is the exception because a person who stood there is the validation
# this whole project is walking toward (CLAUDE.md, "What validates a tree");
# it still meets the ordinary bar, and thin_pages.py decides its indexing.
# Trees live that day are in data/rich-baseline.json and stay (hard rule 3).
# preflight's check_a_new_tree_is_rich_or_a_readers() reads this; False
# switches it off and needs Hidde.
# OFF since 2026-10-18 (Hidde: "let new trees without a photo go live again
# (readers and Bing only)"). Google now sees only tree pages with a photograph
# (thin_pages.py RETURN_ENRICHED = False), so a thin new tree reaches readers
# and Bing and never Google's view of the site; holding it bought nothing and
# left 60 READY leads and 28 written trees idle for 38 night attempts. Every
# other gate still holds: photo-or-pin, told-apart, a source, the reason floor.
ADD_NEEDS_RICH = False


# NO NEW TREE OF OUR OWN WITHOUT A PHOTOGRAPH (Hidde, 2026-10-22, after the
# first batch of famous US trees went live from their Commons photographs: "we
# should only focus on trees with photos"). Reverses the 2026-10-18 call that
# let photo-less trees ship for readers and Bing. A new tree needs a lead photo
# with status `approved`; a reader's tree (reader_added) is exempt, because the
# person who stood there is the source. Trees live that day are in
# data/photo-baseline.json and stay (hard rule 3). preflight's
# check_a_new_tree_has_a_photograph() reads this; False needs Hidde.
# OFF since 2026-10-29 (Hidde: "with people coming to the app anyway even trees
# without photos are welcome because it invites people to go visit them"), the
# same morning it was lifted for Portugal alone. Google sends almost nobody; the
# app and the press do, and a tree without a photo is somewhere to go and
# something for a reader to add. Every tree without reader content carries the
# googlebot noindex, and check_publishing_pace()'s 25 a day is the guard
# against the many-pages-at-once shape. True brings the rule back.
ADD_NEEDS_PHOTO = False
# When the rule is on, the countries it skips.
PHOTO_EXEMPT_COUNTRIES = {"Portugal"}


# OWN SUPPLY PAUSED WHILE GOOGLE RECOVERS (Hidde, 2026-10-22, "moeten we de
# nachtruns nog aanpassen dan?", after the night run had made 84 trees in a
# day and held 12 past the pace cap). The 09-28 demotion fell inside the
# September 2026 spam update, and what that policy punishes is many pages made
# at once, whether or not each one carries a noindex: Google still crawls them.
# So until Search Console moves, no new tree of our own goes live at all. A
# reader's tree (reader_added) still ships: the person who stood there is the
# source and it is the opposite of scaled content. Trees live on 2026-10-22 are
# in data/photo-baseline.json and stay. Research continues into data/leads/ and
# data/research/; the pages wait. preflight's check_own_supply_is_paused()
# reads this.
# LIFTED 2026-10-25 by Hidde ("het is toch prima dat we bomen blijven
# toevoegen als er fotos bij komen, ik sta achter die strategie"): own trees
# ship again, only with an approved photograph (ADD_NEEDS_PHOTO), no cap of
# our own beyond check_publishing_pace()'s 60. Since the 10-24 reader cut a
# new tree without reader content carries the googlebot noindex, so Google's
# index does not grow with them. True again pauses everything.
# PAUSED AGAIN 2026-11-05 to 2026-12-03 (Hidde: "ok voer dit door", on the
# four-week plan). Google showed the site again from 11-01 and took it back on
# 11-04, open and tagged pages alike, so the judgement is site-level and our
# clean-up has not reached it: Search Console's crawl stats read ~145
# requests a day, 38% of them discovery of pages we had just made, and pages
# like /lisbon last read 10-08. Every new URL of ours is one the clean-up
# waits behind. So: no new tree of our own, no new place, for four weeks;
# research and writing go on into data/research/ (the shelf), a reader's tree
# still ships. Baseline: data/web-freeze-baseline.json (trees live 11-05).
# Lifting it is Hidde's, on 2026-12-03 or when Google turns earlier.
# SUPERSEDED the same afternoon by APP FIRST (below, Hidde: "dit is mss wel
# de moeite omdat we dan hopelijk via de app meer bomen gefotografeerd
# worden"): a new tree of ours ships to the app at the usual pace and gets no
# web page until a reader adds to it, so the website freezes by structure and
# this switch goes back off. The baseline file stays, read by app_only().
SUPPLY_PAUSED = False

# OWN RESEARCH PAUSED 2026-11-24 (Hidde: "mss beter om de nachtruns niet langer
# nieuwe bomen te laten zoeken nu we zoveel input krijgen", then "Ja, stop het").
# The night runs of 11-21 to 11-24 ended mostly on walls ("nothing publishable",
# Fort Worth, Braga, Miami, Sheffield, Birmingham dry) while readers sent dozens
# of trees in the same days, US and UK included. So no verify pass and no
# register scouting for trees of our own: passcheck.py --claim refuses a verify
# claim unless it finishes a reader's or ambassador's tip (--tip "<whose tip>"),
# and prepare.py --status prints no refill or scout directive. Writing trees
# already verified on the shelf, reader work, outreach and depth go on.
# False lifts it.
OWN_RESEARCH_PAUSED = True
# Opened per country, only for a press appointment there (Hidde, 2026-12-28: "er
# hoeven wat mij betreft geen nieuwe bomen bij tenzij we weer een pers afspraak
# hebben", "ik wil vooral meer lezerfotos en het natuurlijk laten vullen"). It
# held Switzerland, Norway, Sweden, Luxembourg, Australia, Canada and New
# Zealand from 2026-12-10 to 2026-12-28. Add the country, e.g. {"Canada"}, and a
# session runs the pass; take it out after the piece. App first as usual.
# Finland: open and closed again on 2026-12-29, 20 trees (Hidde: "doe finland").
# Iceland: open and closed again on 2026-12-29, 13 trees.
# 2026-12-29, Hidde: Taiwan, Israel and Iceland, and Poland (its press mails go
# 1 to 5 February): "look for trees in these countries".
# Taiwan closed again the same day: 9 to 28 trees.
# Mexico was open on 2026-12-29 for one run ("do a mexico run"): 18 to 42 trees.
# South Korea, Taiwan and Mexico open again on 2026-12-29 for their big cities
# only (Hidde: "je wil mss een boom per grote stad", "start ze allemaal apart").
# Taiwan closed again the same day: 28 to 53 trees, five cities.
# Mexico's big cities done and closed the same day: 42 to 57 trees.
# Israel's big cities done and closed the same day: 16 to 29 trees.
# South Korea closed again the same day: 23 trees in five cities.
# New Zealand closed again on 2026-12-29: Auckland 7 to 14 trees, Wellington 1 to 8.
# Slovenia, and the big cities of the other six, opened on 2026-12-29 (Hidde: "ik
# zou slovenie doen en dan de lege steden die je net noemt"). Close when run.
# South Africa the same day (Hidde: "en doe ook maar zuid afrika joh"),
# done and closed the same day: 3 to 27 trees.
# Norway's big cities done and closed the same day: 17 trees in three cities.
# Sweden's four cities done and closed the same day: 14 trees.
# The four British cities done and closed the same day: 13 trees.
# Switzerland (Bern, Lucerne, Lugano) closed again the same day: 15 trees.
# Slovenia done and closed the same day: 23 trees, 5 to 28.
# Sweden once more the same day, from the county registers (Hidde: "Zet ze live"): 33 trees.
# Norway and South Korea open once more on 2026-12-29, to pick the best trees out
# of their national registers (Hidde: "ja start noorwegen en zuid-korea").
# Japan from its giant-tree survey, done and closed the same day: 37 trees.
# Norway done and closed the same day: 25 trees from the national register.
# Piedmont and Geneva from their registers, 2026-12-29 (Hidde, after seeing the
# list: "Zet ze live"), done and closed the same day: 22 trees.
# The registers the world search of 2026-12-29 found, one session each (Hidde the
# same day: "ik denk dat we wel een hoop kunnen gaan toevoegen"): sixteen runs in
# thirteen countries, done and closed the same day. LOG.md has the count of each.
# Albania from its state list, 2026-12-30 (Hidde: "Ja, begin met Albanië"), done and
# closed the same day: 29 trees.
# North Macedonia, from the same plan, 2026-12-30, done and closed the same day: 18 trees.
# Moldova, from the same plan, 2026-12-30, done and closed the same day: 14 trees.
# One to three famous single trees each in nine empty countries, 2026-12-30 (Hidde: "Ja,
# zoek ze uit"), done and closed the same day: Namibia, Uganda, Uruguay, Kosovo, Ghana,
# Madagascar, Kazakhstan, Azerbaijan and Guinea, 17 trees.
RESEARCH_OPEN_COUNTRIES = {"Poland"}
SUPPLY_PAUSE_BASELINE = "data/web-freeze-baseline.json"
SUPPLY_PAUSE_UNTIL = "2026-12-03"


def has_approved_photo(tree):
    p = tree.get("photo") or {}
    return bool(p.get("url")) and p.get("status") == "approved"


def reader_added(tree):
    """A tree that came through a reader: a sighting id on it or on its
    photograph, or a contributor's photograph (source + contributor_user_id,
    the pair sightings_publish.py writes), or a stranger's public tip
    (`found_by_reader.tip`, the thread or mail it came from, never a name).
    Hidde, 2026-10-23, on the r/sicily thread: a tree a reader named in
    public is theirs, and the thread gets "it's on the map now"."""
    import json as _json
    blob = _json.dumps(tree)
    if (tree.get("found_by_reader") or {}).get("tip"):
        return True
    # A photograph we took ourselves is unique to us, as a reader's is (Hidde,
    # 2026-12-17: "dit is een boom met ucg dus mag open").
    if any((p or {}).get("source") == "mine" for p in [tree.get("photo")] + (tree.get("photos") or [])):
        return True
    return '"sighting_id"' in blob or '"contributor_user_id"' in blob


# APP FIRST (Hidde, 2026-11-05: "dit is mss wel de moeite omdat we dan
# hopelijk via de app meer bomen gefotografeerd worden"). A new tree of our
# own is in every app feed from the day it is written and gets no web page,
# pin, card, sitemap or search-index line until a reader adds to it; then
# the page appears, indexable under the reader cut from its first day. Google
# took the site back on 11-04 open and tagged pages alike (site-level), and
# 38% of its ~145 daily requests went to pages we had just made: a page that
# does not exist costs Google nothing to read. The website's copy of this
# rule is site/src/lib/app-first.ts (treeIsAppOnly), the same three tests;
# thin_pages.renderable() and qa's check_an_app_only_tree_stays_off_the_web()
# read this one. False puts every tree on the web again; Hidde's switch.
APP_FIRST = True
# THE GOOGLE CUT (Hidde, 2026-12-24: "dus doe alles"): the baseline and the
# released list no longer earn a page. Only reader material (reader_page) or
# data/web-pages-kept.json does. Twin of WEB_CUT in site/src/lib/app-first.ts.
WEB_CUT = True
APP_FIRST_BASELINE = "data/web-freeze-baseline.json"
_APP_FIRST = {}


def reader_page(tree):
    """Something on the page only a reader, a photographer who gave us the
    picture, or we ourselves could give (thin_pages.reader_content plus
    reader_added). readerPage() in site/src/lib/app-first.ts is the same."""
    from thin_pages import reader_content
    # A reader's pin alone puts nothing of theirs on the page.
    tree = {k: v for k, v in tree.items() if k != "pin_source"}
    return bool(reader_added(tree) or reader_content(tree))


def visitor_photo(tree):
    """A photograph on this tree that somebody gave to us: a reader's through
    the app, one mailed to us, or our own. This opens a page to Google (Hidde,
    2026-12-24: "Is dat genoeg voor Google?" on a page resting on one note).
    A tip, a note, or a picture used with permission from somebody's own
    website keeps the page live but not in Google: the picture is on that site
    too. Twin of ownShot() in site/src/lib/visitor-card.ts."""
    return any((p or {}).get("url") and p.get("source") in ("contributor", "mine", "mail")
               and (p.get("status") or "approved") == "approved"
               for p in [tree.get("photo")] + (tree.get("photos") or []))


_KEPT = {}


def web_page_kept(tree):
    if "ids" not in _KEPT:
        import json as _json
        import os as _os
        root = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
        try:
            with open(_os.path.join(root, "data", "web-pages-kept.json"), encoding="utf-8") as fh:
                _KEPT["ids"] = set(_json.load(fh).get("trees") or {})
        except (OSError, ValueError):
            _KEPT["ids"] = set()
    return tree.get("id") in _KEPT["ids"]


def app_only_before_cut(tree):
    """The 2026-11-05 rule, for one thing only: which trees a place's written
    words (intro, FAQ) count. They were written against the pages of then and
    the app shows them; the city page no longer does."""
    return _app_only_0(tree)


def app_only(tree):
    if WEB_CUT:
        return not reader_page(tree) and not web_page_kept(tree)
    return _app_only_0(tree)


def _app_only_0(tree):
    """In the app, not yet on the website: not in the baseline (trees live
    2026-11-05, which keep their pages), no reader signal (reader_added), no
    visible reader's note (data/tree-notes-live.json)."""
    if not APP_FIRST:
        return False
    if not _APP_FIRST:
        import json as _json
        import os as _os
        root = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
        try:
            with open(_os.path.join(root, APP_FIRST_BASELINE), encoding="utf-8") as fh:
                _APP_FIRST["base"] = set(_json.load(fh).get("ids") or [])
        except (OSError, ValueError):
            _APP_FIRST["base"] = None
        try:
            with open(_os.path.join(root, "data", "tree-notes-live.json"), encoding="utf-8") as fh:
                _APP_FIRST["noted"] = set(_json.load(fh).get("trees") or [])
        except (OSError, ValueError):
            _APP_FIRST["noted"] = set()
        # Released by Hidde (data/app-first-released.json; 2026-11-06, every
        # app-only UK tree before the Guardian piece). Same file as
        # site/src/lib/app-first.ts reads.
        try:
            with open(_os.path.join(root, "data", "app-first-released.json"), encoding="utf-8") as fh:
                _APP_FIRST["released"] = set(_json.load(fh).get("ids") or [])
        except (OSError, ValueError):
            _APP_FIRST["released"] = set()
    base = _APP_FIRST["base"]
    if base is None or tree.get("id") in base or tree.get("id") in _APP_FIRST["released"]:
        return False
    if reader_added(tree) or tree.get("id") in _APP_FIRST["noted"]:
        return False
    return True
