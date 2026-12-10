#!/usr/bin/env python3
"""A reader's note that doubts one of our trees starts an investigation.

Hidde, 2026-11-29, after a Barcelona reader's notes said two Ciutadella trees
might be the wrong trunk and several were "nothing to write home about":
"lijkt me wel een mooie trigger om automatisch onderzoek te starten". Until
then a note was read only for the closed hide list (tree_notes.py), so a note
saying "wrong place" got fixed when a run happened to notice it and a note
asking "Peruvian or Brazilian pepper?" sat for thirteen days.

So every visible note from a stranger is read here for doubt, and a doubting
note becomes an open check, handled like a report on the tree
(BRIEF_READER_JUDGE.md "Notes that doubt a tree"):

  wrong_tree   "not sure I found the right tree", a lookalike nearby
  wrong_place  "it isn't where the map shows", a grid reference elsewhere
  dead         "sadly no more", felled, fallen
  species      "is it a Peruvian or a Brazilian pepper?", a note naming a
               genus that is not the tree's ("this is a cedar" on an oak)
  fact         a girth, age or claim they say is wrong
  not_special  "nothing to write home about": a signal, never a removal on
               its own (two such signals, or one and a photo of a small tree,
               and the tree is scored again with species_size.py)
  given        not a doubt: a measurement, a planting year, what a tag or
               sign says, a champion title (2026-12-08). It goes in the
               fields and story as theirs, like a sign in a photograph.

    python3 scripts/note_checks.py --scan        add open checks for new doubting notes
    python3 scripts/note_checks.py --open        print every open check with the note
    python3 scripts/note_checks.py --count       number of open checks
    python3 scripts/note_checks.py --close <code|tree_id> fixed|holds|retired|asked "what we did"
                                         [--answer "<our words under the note>"]

The ledger, data/note-checks.json, holds codes, tree ids, kinds and our own
summary, never the reader's words (they stay in Supabase). A check open over
24 hours is late in scripts/reader_backlog.py, so health.py rings.
"""
import datetime
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
LEDGER = os.path.join(ROOT, "data", "note-checks.json")
OUTCOMES = ("fixed", "holds", "retired", "asked")

# Each kind: patterns in the languages readers write in (en, nl, de, fr, es,
# it, pt). Lowercased text; kept loose on purpose, a false flag costs one look.
PATTERNS = {
    "wrong_tree": [
        r"not sure (if |whether |that )?(i |we )?(even )?(found|have|got|saw)?\s*(the )?(right|correct) tree",
        r"\bno?t? sure (if |whether )?(this|it) is the (right |correct )?tree",
        r"\bis (this|it) the (right|correct) tree",
        r"\b(wrong|different) tree\b", r"\bnot the (right|correct|same) tree",
        r"\blook-?alike\b", r"\b(almost |nearly )?identical tree",
        r"verkeerde boom", r"niet de (goede|juiste) boom",
        r"falsche[rn]? baum", r"nicht der richtige baum",
        r"pas le bon arbre", r"mauvais arbre",
        r"[áa]rbol equivocado", r"no es (el|este) [áa]rbol",
        r"albero sbagliato", r"non [èe] (l'|questo )albero",
        r"[áa]rvore errada", r"n[ãa]o [ée] (a|esta) [áa]rvore",
    ],
    "wrong_place": [
        r"\bwrong (place|location|spot|position)\b", r"\bin the wrong\b",
        r"\b(is ?n[o']t|is not) where\b", r"\bnot where (it'?s|it is) (shown|marked|pinned)",
        r"\b(pin|map|marker) is (off|wrong|not right)", r"\bactually (located|stands|is) (in|at|on|by)\b",
        r"\bos (ref|reference|grid)\b", r"\bnearly a mile away\b", r"\bnot near (your|the) pin\b",
        r"verkeerde (plek|locatie|plaats)", r"staat (helemaal )?niet (op|bij|waar)",
        r"falsche[rn]? (stelle|ort|standort)", r"steht nicht (da|dort|hier)",
        r"mauvais endroit", r"n'est pas (l[àa]|[àa] cet endroit)",
        r"ubicaci[óo]n (es )?(incorrecta|err[óo]nea)", r"no est[áa] (ah[íi]|all[íi]|aqu[íi])",
        r"posizione (sbagliata|errata)", r"non si trova (l[ìi]|qui)",
        r"localiza[çc][ãa]o (errada|incorreta)", r"n[ãa]o est[áa] (a[íi]|ali|aqui)",
    ],
    "dead": [
        r"\b(sadly |now )?no (more\b(?! than)|longer (standing|there|alive))",r"\b(is|has) (gone|fallen|died)\b",
        r"\b(was |been |got )?(cut down|felled|chopped down|blown down|uprooted|removed)\b",
        r"\b(it|she|he|tree) (fell|died|collapsed)\b", r"\bis dead\b", r"\bonly (a|the) stump\b",
        r"\b(is |was )?(gekapt|omgewaaid|omgezaagd|dood)\b", r"\b(is )?weggehaald\b",
        r"\b(gefällt|umgestürzt|abgestorben|ist tot)\b",
        r"\b(abattu|mort|tomb[ée])\b", r"\b(talado|muerto|ca[íi]do|ya no est[áa])\b",
        r"\b(abbattut[oa]|mort[oa]|cadut[oa]|non c'[èe] pi[ùu])\b", r"\b(cortad[oa]|mort[oa]|ca[íi]d[oa])\b",
    ],
    "species": [
        r"\bis (it|this) (a|an) [^?.!]{2,60}\bor\b", r"\bwrong species\b",
        r"\bnot (a|an) [a-z\- ]{3,30}(,| but| it'?s)", r"\bmisidentif",
        r"verkeerde soort", r"falsche art", r"mauvaise esp[èe]ce", r"especie (equivocada|incorrecta)",
        r"specie (sbagliata|errata)", r"esp[ée]cie (errada|incorreta)",
    ],
    "fact": [
        r"\bover-?estimat", r"\bexaggerat", r"\b(not|isn'?t|is not) (correct|right|true|accurate)\b",
        r"\bincorrect\b", r"\bmistake\b", r"\bno more than\b", r"\bopinions (differ|are divided)",
        r"\b(seems|looks|appears) (too|an?) (big|large|small|old|young|over)",
        r"klopt niet", r"\bfout\b", r"meningen (zijn )?verdeeld",
        r"stimmt nicht", r"\bfalsch\b", r"\bfaux\b", r"inexact", r"no es (correcto|cierto)",
        r"\berrat[oa]\b", r"non [èe] (corrett|ver)", r"\berrad[oa]\b", r"n[ãa]o [ée] (correct|verdad)",
    ],
    "not_special": [
        r"nothing to write home", r"\bnot (that |so |very |too |particularly |really )?(special|impressive|remarkable|amazing|exciting)\b",
        r"\bnothing (too |very |particularly |really )?(special|impressive|remarkable)\b",
        r"\b(is|are)n'?t (that |so |very |too )?(amazing|special|impressive|remarkable)\b",
        r"\b(did ?n[o']t|does ?n[o']t) (seem )?worth\b", r"\bnot worth\b", r"\b(disappoint|underwhelm)",
        r"\bnot in itself (a )?remarkable\b",
        r"niet (zo |erg |echt )?bijzonder", r"niks bijzonders", r"valt (een beetje )?tegen",
        r"nicht (so |sehr |besonders )?besonders", r"entt[äa]usch",
        r"rien de (sp[ée]cial|particulier)", r"d[ée]cevant", r"nada (de )?especial", r"no vale la pena",
        r"niente di speciale", r"delud", r"nada de especial", r"n[ãa]o vale a pena",
    ],
    # Not a doubt: a fact the reader gives (Hidde, 2026-12-08, "dicht het gat",
    # after a 4.2 m girth, a "planted 1939" tag and three stem girths sat in
    # notes while the fields stayed empty). Read like a sign in a photograph:
    # what it says goes in the fields and story as theirs.
    "given": [
        r"\b\d+([.,]\d+)? ?(m|cm|mm|ft|feet|foot|metres?|meters?|metri|metros|mètres|meter)\b",
        r"\b(girth|circumference|diameter|dbh|spread|height)\b", r"\b\d+ ?(years?|yrs?) old\b",
        r"\bplanted (in |around |about |c\.? ?)?1\d{3}\b", r"\b(tag|sign|plaque|label|board)\b[^.]{0,40}\b(says|reads|states|gives)\b",
        r"\bstate champion\b", r"\b(oldest|tallest|biggest|largest) [a-z ]{0,30}\bin (the |its )?[a-z]",
        r"\bomtrek\b", r"\bgeplant (in |rond )?1\d{3}\b", r"\b\d+ jaar oud\b",
        r"\b(stammumfang|umfang)\b", r"\bgepflanzt\b", r"\bcirconf[ée]rence\b", r"\bplant[ée] en 1\d{3}\b",
        r"\bcircunferencia\b", r"\bplantado en 1\d{3}\b", r"\bcirconferenza\b", r"\bpiantat[oa] nel 1\d{3}\b",
        r"\bcircunfer[êe]ncia\b", r"\bplantad[oa] em 1\d{3}\b", r"\bet[àa] stimata\b", r"\b\d+ anni\b",
    ],
}

# Genus words a note may name; a note that says "this is a <word>" where the
# tree's species holds none of that word's forms is a species doubt.
GENERA = {
    "oak": ("oak", "quercus"), "cedar": ("cedar", "cedrus"), "plane": ("plane", "platanus"),
    "beech": ("beech", "fagus", "nothofagus"), "lime": ("lime", "linden", "tilia"),
    "linden": ("lime", "linden", "tilia"), "yew": ("yew", "taxus"), "chestnut": ("chestnut", "castanea", "aesculus"),
    "pine": ("pine", "pinus"), "fig": ("fig", "ficus"), "ficus": ("fig", "ficus"), "elm": ("elm", "ulmus"),
    "ash": ("ash", "fraxinus"), "maple": ("maple", "acer"), "poplar": ("poplar", "populus"),
    "willow": ("willow", "salix"), "cypress": ("cypress", "cupressus", "taxodium"), "spruce": ("spruce", "picea"),
    "fir": ("fir", "abies"), "olive": ("olive", "olea"), "baobab": ("baobab", "adansonia"),
    "sequoia": ("sequoia", "redwood", "sequoiadendron"), "redwood": ("sequoia", "redwood", "sequoiadendron"),
    "eucalyptus": ("eucalyptus", "gum"), "gum": ("eucalyptus", "gum", "liquidambar"),
    "magnolia": ("magnolia",), "ginkgo": ("ginkgo",), "walnut": ("walnut", "juglans"),
    "birch": ("birch", "betula"), "hornbeam": ("hornbeam", "carpinus"), "mulberry": ("mulberry", "morus"),
}


def kinds(body, species=""):
    """The kinds of doubt a note carries, in PATTERNS order; [] for none."""
    t = " " + (body or "").lower().replace("’", "'") + " "
    out = [k for k, pats in PATTERNS.items() if any(re.search(p, t) for p in pats)]
    sp = (species or "").lower()
    if sp and "species" not in out:
        for m in re.finditer(r"\b(?:this|it) is (?:actually |really |not )?(?:a|an) ([a-z ]{0,30}?)\b(" +
                             "|".join(GENERA) + r")\b", t):
            if not any(w in sp for w in GENERA[m.group(2)]):
                out.append("species")
                break
    return out


def load():
    try:
        return json.load(open(LEDGER, encoding="utf-8"))
    except (OSError, ValueError):
        return {"_note": "Readers' notes that doubt one of our trees, each an investigation "
                         "(scripts/note_checks.py, Hidde 2026-11-29). Codes and our own summary, "
                         "never the reader's words.", "checks": {}}


def save(doc):
    with open(LEDGER, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1, sort_keys=False)
        fh.write("\n")


def _trees():
    import glob
    out = {}
    for fp in glob.glob(os.path.join(ROOT, "data", "cities", "*.json")):
        try:
            c = json.load(open(fp, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        for t in c.get("trees", []):
            out[t.get("id")] = (t.get("name"), c.get("slug") or os.path.basename(fp)[:-5], t.get("species") or "")
    return out


def _notes():
    import people
    import tree_notes
    if not tree_notes.KEY:
        tree_notes.KEY = people.service_key()
    import ours
    out = []
    for r in tree_notes.rows():
        if r.get("hidden") or ours.is_ours(r.get("user_id")):
            continue
        out.append((f"{people.ref(r['user_id'])}|{r['tree_id']}", r))
    return out


def scan(rows=None, trees=None, doc=None, today=None):
    """Add an open check for every doubting note not checked at its current
    version. Returns the keys added."""
    rows = _notes() if rows is None else rows
    trees = _trees() if trees is None else trees
    doc = load() if doc is None else doc
    today = today or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")
    checks = doc.setdefault("checks", {})
    added = []
    for k, r in rows:
        prev = checks.get(k)
        if prev and prev.get("updated_at") == r["updated_at"]:
            continue
        tid = r["tree_id"]
        found = kinds(r.get("body"), (trees.get(tid) or ("", "", ""))[2])
        if not found:
            continue
        checks[k] = {"tree_id": tid, "city": (trees.get(tid) or ("", "?", ""))[1],
                     "kinds": found, "updated_at": r["updated_at"], "flagged": today, "status": "open"}
        added.append(k)
    return added


def open_checks(doc=None):
    doc = load() if doc is None else doc
    return [(k, v) for k, v in doc.get("checks", {}).items() if v.get("status") == "open"]


def late(hours=24, doc=None, now=None):
    now = now or datetime.datetime.now(datetime.timezone.utc)
    cut = (now - datetime.timedelta(hours=hours)).strftime("%Y-%m-%dT%H:%M:%S")
    return [(k, v) for k, v in open_checks(doc) if (v.get("flagged") or "9999") < cut]


def close(ref, outcome, what, doc=None):
    if outcome not in OUTCOMES:
        raise SystemExit("note_checks: outcome must be one of " + ", ".join(OUTCOMES))
    doc = load() if doc is None else doc
    hits = [k for k, v in open_checks(doc) if k == ref or v["tree_id"] == ref or k.split("|")[0] == ref]
    if len(hits) != 1:
        raise SystemExit("note_checks: %d open checks match %s; give the full code|tree_id" % (len(hits), ref))
    v = doc["checks"][hits[0]]
    v.update(status="closed", outcome=outcome, what=what,
             closed=datetime.date.today().isoformat())
    return hits[0]


def main():
    a = sys.argv[1:]
    if "--scan" in a:
        doc = load()
        added = scan(doc=doc)
        save(doc)
        try:  # answers written before the SQL was pasted land on a later scan
            import tree_notes
            tree_notes.push_answers()
        except Exception:  # noqa: BLE001
            pass
        print("note checks: %d new note(s) to read (a doubt or a fact given), %d open" % (len(added), len(open_checks(doc))))
        return 0
    if "--count" in a:
        print(len(open_checks()))
        return 0
    if "--open" in a:
        rows = dict(_notes())
        trees = _trees()
        op = open_checks()
        if not op:
            print("note checks: nothing open")
            return 0
        print("note checks: %d open. Investigate each like a report (BRIEF_READER_JUDGE.md "
              "\"Notes that doubt a tree\"), then --close." % len(op))
        for k, v in op:
            name = (trees.get(v["tree_id"]) or (v["tree_id"],))[0]
            body = (rows.get(k) or {}).get("body") or "(note changed or gone)"
            print("\n  %s  %s (%s)  %s  flagged %s" % (k, name, v["city"], ",".join(v["kinds"]), v["flagged"][:10]))
            print("    " + body.replace("\n", "\n    "))
        return 0
    if "--close" in a:
        i = a.index("--close")
        # An answer only when something on the page was wrong and is now
        # right (Hidde, 2026-12-10, on "Thank you. The page now says it stands
        # in front of the bridge": "alleen als er echt iets verbeterd moet
        # worden"). A detail added, a doubt that holds, a question: no answer.
        if "--answer" in a and a[i + 2] not in ("fixed", "retired"):
            print("note checks: --answer only with fixed or retired (a real correction); "
                  "close without --answer")
            return 1
        doc = load()
        k = close(a[i + 1], a[i + 2], a[i + 3], doc)
        save(doc)
        print("note checks: closed", k)
        # Our answer under the note, for the reader and everyone after them
        # (Hidde, 2026-12-08): --answer "<our words>", shown as Ancient Trees.
        if "--answer" in a:
            import tree_notes
            if not tree_notes.KEY:
                import people
                tree_notes.KEY = people.service_key()
            code, tree_id = k.split("|", 1)
            return tree_notes.answer(code, tree_id, a[a.index("--answer") + 1])
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main())
