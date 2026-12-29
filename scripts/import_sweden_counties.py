"""Filter five Swedish county tree inventories plus the national natural-monument list into data/registers/.

    python3 scripts/import_sweden_counties.py <pool2.json> <nm folder>

The pool comes from sweden_register_pool.py: every row of girth >= 200 cm, read from the counties' own GeoPackages (OPEN_DATA_SURVEY.md,
"Sweden, second route"). Kept: alive, 500 to 1200 cm round, or among the thickest 1% of its species.
Free-text comments are never copied: they can name a landowner.
"""
import glob, json, struct, sys
SRC = {
    "E": ("ostergotland", "Lansstyrelsen Ostergotland, LstE Tradinventering 1997-2008 punkt", "Lste.Tradinv_punkt_97_08", "f3d5ad74-6368-4ff0-8ddb-d5e98d5aecd4", "CC BY 4.0", "Creative commons Erkannande 4.0 Internationell"),
    "F": ("jonkoping", "Lansstyrelsen Jonkoping, LstF Inventerade skyddsvarda trad", "Lstf.miljoovervakning_skyddstrad_flan_alla", "251f9f84-e8b4-4e76-af39-1ccb19445a8f", "CC0 1.0", "Creative commons CC0 1.0 Universiell"),
    "G": ("kronoberg", "Lansstyrelsen Kronoberg, LstG Skyddsvarda trad (Jattetrad)", "Lstg.LSTG_Skyddsvardatrad_Jattetrad", "e7b410db-ab55-442c-8b4f-fc3c5281b412", "CC0 1.0", "Creative commons CC0 1.0 Universiell"),
    "M": ("skane", "Lansstyrelsen Skane, LstM (GI) Trad totalt adellovstrad", "Lstm.LstM_GI_ADELLOV_TOT", "33a8add0-5db3-4a97-be7d-9aee9e1c9934", "No conditions apply (INSPIRE noConditionsApply)", "inga tillampliga villkor"),
    "X": ("gavleborg", "Lansstyrelsen Gavleborg, LstX (GI) Alla inventerade trad", "Lstx.LstX_GI_Alla_inv_trad", "1c681c91-a12f-4c84-a9fa-84d2fd39f85b", "CC0 1.0", "Creative commons CC0 1.0 Universiell"),
}
LATIN = {"ek": "Oak (Quercus sp.)", "ask": "Common Ash (Fraxinus excelsior)", "lonn": "Norway Maple (Acer platanoides)", "bok": "Common Beech (Fagus sylvatica)", "lind": "Lime (Tilia sp.)", "alm": "Elm (Ulmus sp.)", "asp": "Aspen (Populus tremula)", "tall": "Scots Pine (Pinus sylvestris)", "bjork": "Birch (Betula sp.)", "gran": "Norway Spruce (Picea abies)", "al": "Alder (Alnus sp.)", "hastk": "Horse Chestnut (Aesculus hippocastanum)", "oxel": "Swedish Whitebeam (Sorbus intermedia)", "salg": "Goat Willow (Salix caprea)", "fagelbar": "Wild Cherry (Prunus avium)", "pil": "Willow (Salix sp.)", "poppel": "Poplar (Populus sp.)", "avenbok": "Hornbeam (Carpinus betulus)"}


def dump(name, doc):
    json.dump(doc, open("data/registers/%s.json" % name, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(name, len(doc["entries"]))


pool = json.load(open(sys.argv[1], encoding="utf-8"))
for c, (slug, source, layer, rec, lic, proof) in SRC.items():
    rows = [r for r in pool if r["c"] == c]
    out = []
    for r in rows:
        alive = not any(w in r["vit"].lower() for w in ("dött", "döende", "stubbe", "saknas"))
        if not alive or not (500 <= r["g"] <= 1200 or (r["q"] >= 1 and r["g"] <= 1200)):
            continue
        e = {"register_id": "Lst%s.%s" % (c, r["id"] or "%.0f-%.0f" % (r["E"], r["N"])), "species_sv": r["sp"], "species": LATIN.get(r["s"]), "girth_cm": r["g"],
             "vitality": r["vit"] or None, "inventoried": r.get("date"), "municipality": r.get("kom"), "nature_reserve": r.get("res"),
             "latitude": r["lat"], "longitude": r["lon"], "location_precision": "approximate"}
        out.append({k: v for k, v in e.items() if v})
    dump("sweden-%s-skyddsvarda-trad" % slug, {
        "source": source, "endpoint": "https://ext-dokument.lansstyrelsen.se/gemensamt/geodata/ShapeExport/%s.zip" % layer,
        "licence": lic, "licence_proof": "Lansstyrelsernas geodatakatalog, record %s, otherConstraints: '%s' (read 2026-12-29)" % (rec, proof),
        "designation": "Skyddsvart trad, county inventory", "attribution": source.split(",")[0], "country": "Sweden", "fetched": "2026-12-29", "publish_dots": False,
        "scope": "Alive rows, 500 to 1200 cm round, or in the thickest 1% of the species over seven counties. Rows over 1200 cm are typing errors or several stems and are left out.",
        "caveat": "An inventory, not a designation. The girth is as old as the visit, some are measured over several stems, and a row does not say the tree still stands. No access field.",
        "stats": {"rows_from_200_cm": len(rows), "kept": len(out)}, "entries": out})
f = glob.glob(sys.argv[2] + "/*.dbf")[0]
d = open(f, "rb").read()
nr, hl, rl = struct.unpack("<IHH", d[4:12])
fs, o, q = [], 32, 1
while d[o] != 13:
    fs.append((d[o:o + 11].split(b"\0")[0].decode(), q, d[o + 16])); q += d[o + 16]; o += 32
b, o, out = open(f[:-3] + "shp", "rb").read(), 100, []
from sweden_register_pool import ll  # SWEREF 99 TM to WGS84
for i in range(nr):
    ln = struct.unpack(">i", b[o + 4:o + 8])[0] * 2
    x1, y1, x2, y2 = struct.unpack("<4d", b[o + 12:o + 44]); o += 8 + ln
    r = d[hl + i * rl:hl + (i + 1) * rl]
    a = {k: r[s:s + n].decode("utf8", "replace").strip() for k, s, n in fs}
    la, lo = ll((x1 + x2) / 2, (y1 + y2) / 2)
    out.append({"register_id": a["NVRID"], "name": a["NAMN"], "status": a["BESLSTATUS"], "protected_since": a["URSBESLDAT"], "county": a["LAN"], "latitude": la, "longitude": lo, "location_precision": "approximate"})
dump("sweden-naturminnen", {
    "source": "Naturvardsverket, Skyddade omraden: naturminnen", "endpoint": "https://geodata.naturvardsverket.se/nedladdning/naturvardsregistret/NM.zip",
    "licence": "CC0 1.0", "licence_proof": "Naturvardsverket's catalogue, record c6b02e88-8084-4b3f-8a7d-33e5d45349c4: 'Creative commons CC0 1.0 Universiell' (read 2026-12-29)",
    "designation": "Naturminne (natural monument)", "attribution": "Naturvardsverket", "country": "Sweden", "fetched": "2026-12-29", "publish_dots": False,
    "scope": "All natural monuments, trees and rocks alike; the point is the middle of the protected area.",
    "caveat": "No species, no girth, nothing about whether the tree still stands. Joined to the county inventories within 45 m, 253 carry a measured tree.", "entries": out})
