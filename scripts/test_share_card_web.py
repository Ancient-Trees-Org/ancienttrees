#!/usr/bin/env python3
"""What "Share your photo" sends from the website (Hidde, 2026-12-18).

The button shows only to somebody signed in whose photograph is on the page, so
no check of the built site ever taps it. This runs the two scripts as shipped
(site/src/lib/add-photo-js.ts and share-card-js.ts) in Chrome on a small page,
with a stand-in account, photograph and share sheet, and reads what is handed on.

  python3 scripts/test_share_card_web.py [--out <dir>]   (needs playwright)
"""
import argparse
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIB = ROOT / "site/src/lib"
ORIGIN = "http://localhost:9"
SB = "https://sb.test"
SID = "11111111-1111-4111-8111-111111111111"


def shipped(name, const, values):
    """The script as the page gets it: the template literal with its holes filled."""
    body = (LIB / name).read_text().split("export const %s = `" % const)[1].rsplit("`;", 1)[0]
    for hole, value in values.items():
        body = body.replace("${%s}" % hole, value)
    left = re.findall(r"\$\{[^}]*\}", body)
    assert not left, "%s: holes this test does not fill: %s" % (name, left)
    return re.sub(r"\\(.)", r"\1", body)


def page_html(sid):
    spec = {k: v for k, v in json.loads((ROOT / "data/share-card.json").read_text()).items() if k != "_note"}
    css = re.search(r"@font-face.*?\n}\n@font-face.*?\n}", (ROOT / "site/public/assets/style.css").read_text(), re.S).group(0)
    return ("<!doctype html><meta charset=utf-8><style>%s</style>"
            "<div id=addphoto data-tree-id=hms_001 data-tree-name='The Poplar of Borneostraat' data-lat=1 data-lng=1"
            " data-msg-onpage='Your photo is on this page' data-msg-share='Share your photo'"
            " data-share-text='PHOTO LINE' data-share-added='ADDED LINE'"
            " data-share-place='Heemstede, Netherlands' data-sid='%s'>"
            "<button id=addphoto-btn><span class=addphoto-l>Add</span></button><input id=addphoto-file type=file>"
            "<input id=addphoto-camera type=file><p id=addphoto-note hidden></p></div>"
            "<script>window.sent=[];"
            "Object.defineProperty(navigator,'share',{configurable:true,value:d=>{sent.push(d);return Promise.resolve()}});"
            "Object.defineProperty(navigator,'canShare',{configurable:true,value:()=>window.CAN!==false});"
            "window.at={shareUrl:(u,w)=>u+'?c='+w,track(){}};"
            "</script>%s%s") % (
        css, sid,
        shipped("share-card-js.ts", "SHARE_CARD_JS", {"JSON.stringify(SPEC)": json.dumps(spec)}),
        shipped("add-photo-js.ts", "ADD_PHOTO_JS", {"SUPABASE_URL": SB, "SUPABASE_KEY": "key"}))


def main():
    from PIL import Image
    from playwright.sync_api import sync_playwright
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    args = ap.parse_args()
    raw = io.BytesIO()
    Image.new("RGB", (1600, 1200), (120, 150, 180)).save(raw, "JPEG")
    failed = []

    def ok(what, good):
        print(("ok    " if good else "FAIL  ") + what)
        if not good:
            failed.append(what)

    with sync_playwright() as p:
        try:
            browser = p.chromium.launch(channel="chrome")
        except Exception:
            browser = p.chromium.launch()
        for label, sid, rowid, photo_ok, phone in (
                ("a photograph of our tree", "", SID, True, True),
                ("a tree they added", SID.upper(), SID, True, True),
                ("the photograph does not load", "", SID, False, True),
                ("a computer", "", SID, True, False)):
            ctx = browser.new_context(viewport={"width": 390, "height": 800}, has_touch=phone, is_mobile=phone)
            page = ctx.new_page()

            # Closed over, not default arguments: playwright fills a second one with the request.
            def answer(route):
                url = route.request.url
                cors = {"access-control-allow-origin": "*", "access-control-allow-headers": "*"}
                if route.request.method == "OPTIONS":
                    return route.fulfill(status=200, headers=cors)
                if url.startswith(SB):
                    if "/rest/v1/sightings" in url:
                        return route.fulfill(json=[{"id": rowid, "status": "published", "photo": "u/p.jpg",
                                                    "taken_at": "2026-12-01T00:00:00Z"}], headers=cors)
                    if "/object/sign/" in url and route.request.method == "POST":
                        return route.fulfill(json={"signedURL": "/object/signed/p.jpg"}, headers=cors)
                    return route.fulfill(status=200 if photo_ok else 404, body=raw.getvalue(),
                                         content_type="image/jpeg", headers=cors)
                path = url[len(ORIGIN):].split("?")[0]
                if path == "/tree":
                    return route.fulfill(body=page_html(sid), content_type="text/html")
                f = ROOT / "site/public" / path.lstrip("/")
                return route.fulfill(path=str(f)) if f.is_file() else route.fulfill(status=404)
            page.route("**/*", answer)
            page.add_init_script(SESSION)
            page.goto(ORIGIN + "/tree")
            page.wait_for_selector(".addphoto-share", timeout=8000)
            page.wait_for_timeout(2500)
            page.click(".addphoto-share")
            sent = page.evaluate("""async () => { const d = sent[0]; if (!d) return null;
                const f = d.files && d.files[0]; let w = 0, h = 0, data = '';
                if (f) { const b = await createImageBitmap(f); w = b.width; h = b.height;
                    data = await new Promise(ok => { const r = new FileReader(); r.onload = () => ok(r.result); r.readAsDataURL(f); }); }
                return { text: d.text, url: d.url, type: f && f.type, w, h, data }; }""")
            if not phone:
                ok(label + ": no share sheet, the link is copied as before", sent is None)
            else:
                ok(label + ": the share sheet opens with the tagged link", bool(sent) and sent["url"].endswith("/tree?c=your_photo"))
                ok(label + ": its own line", bool(sent) and sent["text"] == ("ADDED LINE" if sid else "PHOTO LINE"))
                if photo_ok:
                    ok(label + ": the card goes along, lying like the photograph",
                       bool(sent) and (sent["type"], sent["w"], sent["h"]) == ("image/jpeg", 1440, 1080))
                    if args.out and sent["data"]:
                        import base64
                        Path(args.out, "web-card.jpg").write_bytes(base64.b64decode(sent["data"].split(",")[1]))
                else:
                    ok(label + ": the link still goes alone", bool(sent) and not sent["type"])
            ctx.close()
        browser.close()
    print("%d failed" % len(failed))
    return 1 if failed else 0


# A stand-in session, only inside this test's own throwaway browser.
SESSION = ("localStorage.setItem('ancienttrees_session', JSON.stringify("
           "{access_token: 'a.b.c', expires_at: Date.now() / 1000 + 3600}))")

if __name__ == "__main__":
    sys.exit(main())
