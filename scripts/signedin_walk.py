#!/usr/bin/env python3
"""The website, used signed in for real, once a day (layer 2 of the web's QA).

Hidde, 2026-12-08: "Controleer deze test ook of ... je kunt inloggen,
uitloggen, etc.", then "Eerst beide lagen". Layer 1 lives in pagecheck.py
and runs before every deploy and every hour on the live site, signed out and
writing nothing: every button answers, the maps zoom and drag, the fields
keep what is typed. This is layer 2: the test account (scripts/test_session.py,
ours, left out of every count) walks what a person with an account does, on
https://ancienttrees.app, and every step is read back from the server:

  1. sign-in form   signed out, a save asks you to sign in; the sheet's
                    "More options" leads to the address field, and sending it
                    says "check your inbox" (the request to Supabase is
                    answered here, so no mail goes out; the link in the mail
                    itself no machine can follow);
  2. signed in      a real session paints the page signed in;
  3. save           the heart lights, survives a reload, comes off again and
                    stays off after a reload;
  4. collect        the collect sheet opens the photo picker (collecting
                    takes a photograph, and one sent would be public); a
                    collected tree shows it, and undoing it sticks;
  5. sign out       Settings, Sign out, yes: the session leaves the browser,
                    the bar says signed out, and a reload stays signed out.
                    The logout request is answered here and must say
                    scope=local: without it Supabase ends every session of
                    the account, on every device (Hidde, 2026-12-20).

Anything the walk saved or collected is deleted again whatever happens.

    python3 scripts/signedin_walk.py           needs SUPABASE_SERVICE_KEY
    python3 scripts/signedin_walk.py --base URL

signedin-walk.yml runs it daily; quality.py's Web "Signed in" light reads the
runs and health.py rings on red. The routes it covers are in
data/qa-routes.json beside the app's and Android's.

Exit 0 when every step held, 1 when one did not, 2 when it could not start.
"""
import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pagecheck import _rest  # noqa: E402

LIVE = "https://ancienttrees.app"
# A tree with a heart and the collect seal, which the test account neither
# saves nor collects anywhere else (pagecheck's mine walk uses ams_004 and
# lon_053). If it is ever retired, pick another live tree with both.
TREE = ("lon_001", "/london/totteridge-yew")
LOAD_MS = 30000
# Set by run() for the steps that put a row in place through the server.
KEY, ACCESS = [None], [None]


def _env_key():
    key = os.environ.get("SUPABASE_SERVICE_KEY")
    if key:
        return key
    path = os.path.expanduser("~/.ancienttrees-supabase.env")
    if os.path.exists(path):
        for line in open(path):
            if line.strip().startswith("SUPABASE_SERVICE_KEY="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    return None


def _pressed(page, sel):
    return page.evaluate("(s) => { const b = Array.from(document.querySelectorAll(s)).find((e) => e.offsetParent); return b ? b.getAttribute('aria-pressed') : null; }", sel)


def _cookies(page):
    """Answer the cookie bar as a careful visitor does, so it covers nothing."""
    try:
        b = page.get_by_role("button", name="Only necessary")
        if b.count() and b.first.is_visible():
            b.first.click()
            page.wait_for_timeout(400)
    except Exception:
        pass


def _reload(page):
    page.reload(wait_until="domcontentloaded", timeout=LOAD_MS)
    page.wait_for_timeout(4500)


def step_signin_form(browser, base):
    """Signed out: the save asks, the sheet leads to the address, sending it
    says check your inbox."""
    ctx = browser.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    sent = []

    def otp(route):
        sent.append(route.request.url)
        route.fulfill(status=200, content_type="application/json", body="{}")
    ctx.route("**/auth/v1/otp*", otp)
    page = ctx.new_page()
    try:
        page.goto(base + TREE[1], wait_until="domcontentloaded", timeout=LOAD_MS)
        page.wait_for_timeout(3500)
        _cookies(page)
        page.locator(".save-btn:visible").first.click(timeout=5000)
        page.wait_for_timeout(800)
        if not page.evaluate("() => { const d = document.getElementById('signin-dialog'); return !!(d && d.open); }"):
            return ["signed out, the save did not open the sign-in sheet"]
        page.click("#signin-more", timeout=5000)
        page.wait_for_timeout(500)
        if page.locator("#signin-emailbtn").is_visible():
            page.click("#signin-emailbtn")
            page.wait_for_timeout(500)
        if not page.locator("#signin-email").is_visible():
            return ["the sign-in sheet never showed the address field after More options"]
        page.fill("#signin-email", "apptest@ancienttrees.app")
        page.press("#signin-email", "Enter")
        page.wait_for_timeout(2500)
        bad = []
        if not sent:
            bad.append("sending the address asked Supabase for nothing")
        if not page.locator("#signin-sent").is_visible():
            bad.append("after sending, the sheet did not say to check your inbox")
        elif not page.locator("#signin-code-open").is_visible():
            bad.append("after sending, there is no way to the code in the mail")
        else:
            # The link leads, the code opens with a tap (Hidde, 2026-12-30).
            page.click("#signin-code-open", timeout=5000)
            page.wait_for_timeout(300)
            if not page.locator("#signin-code").is_visible():
                bad.append("after the tap, there is no field for the code in the mail")
        return bad
    except Exception as e:
        return ["the sign-in form step stopped: %s" % str(e).splitlines()[0][:160]]
    finally:
        ctx.close()


def signed_in_context(browser, access, refresh, expires):
    ctx = browser.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    stored = json.dumps({"access_token": access, "refresh_token": refresh,
                         "expires_at": int(time.time()) + expires})
    # Only the first load plants the session; sign out must be able to take
    # it away for good.
    ctx.add_init_script("""try { if (!sessionStorage.getItem('pw-planted')) {
        localStorage.setItem('ancienttrees_session', %s); sessionStorage.setItem('pw-planted', '1'); } } catch (e) {}"""
                        % json.dumps(stored))
    return ctx


def step_save_and_collect(page, base):
    bad = []
    page.goto(base + TREE[1], wait_until="domcontentloaded", timeout=LOAD_MS)
    page.wait_for_timeout(4500)
    if page.evaluate("() => document.documentElement.dataset.signedIn") != "1":
        return ["a real session did not paint the page signed in"]
    # Save.
    _cookies(page)
    heart = ".save-btn"
    if _pressed(page, heart) == "true":
        page.locator(heart + ':visible').first.click()
        page.wait_for_timeout(2500)
        _reload(page)
    page.locator(heart + ':visible').first.click()
    page.wait_for_timeout(2500)
    if page.evaluate("() => { const d = document.getElementById('signin-dialog'); return !!(d && d.open); }"):
        bad.append("save: a signed-in account was asked to sign in")
    if _pressed(page, heart) != "true":
        bad.append("save: the heart did not light on tap")
    _reload(page)
    if _pressed(page, heart) != "true":
        bad.append("save: gone after a reload, so the server did not keep it")
    page.locator(heart + ':visible').first.click()
    page.wait_for_timeout(2500)
    _reload(page)
    if _pressed(page, heart) != "false":
        bad.append("save: taking it off did not stick after a reload")
    # Collect. Since 2026-10-14 collecting takes a photograph (TreeDetail's
    # collect sheet), and a photograph sent would be a reader's photo in
    # public, so the walk checks that the sheet opens the photo picker, and
    # walks the rest from a collected row it puts there itself: the seal
    # shows it, the sheet offers the way back, and undoing sticks.
    seal = ".seen-btn"
    if not page.locator(seal + ":visible").count():
        return bad + ["collect: no collect button on the tree page"]
    if _pressed(page, seal) != "true":
        page.locator(seal + ':visible').first.click()
        page.wait_for_timeout(800)
        pick = page.locator('.collect-dlg [data-act="photo"]:visible, .collect-dlg [data-act="camera"]:visible')
        if not pick.count():
            return bad + ["collect: the collect sheet offered no photograph"]
        try:
            with page.expect_file_chooser(timeout=4000):
                pick.first.click()
        except Exception:
            bad.append("collect: choosing a photograph opened no file picker")
        _settle_sheets(page)
        _rest("POST", "/rest/v1/visited?on_conflict=user_id,tree_id", KEY[0], ACCESS[0], [{"tree_id": TREE[0]}])
        _reload(page)
    if _pressed(page, seal) != "true":
        return bad + ["collect: a tree the account collected does not show collected"]
    page.locator(seal + ':visible').first.click()
    page.wait_for_timeout(800)
    undo = page.locator('.collect-dlg [data-act="uncollect"]')
    if not undo.is_visible():
        return bad + ["collect: a collected tree's sheet offered no way back"]
    undo.click()
    page.wait_for_timeout(2500)
    _reload(page)
    if _pressed(page, seal) != "false":
        bad.append("collect: undoing did not stick after a reload")
    return bad


def _settle_sheets(page):
    page.keyboard.press("Escape")
    page.evaluate("() => document.querySelectorAll('dialog[open]').forEach((d) => { try { d.close(); } catch (e) {} })")
    page.wait_for_timeout(300)


def step_sign_out(ctx, page, base):
    out = []
    page.route("**/auth/v1/logout*", lambda r: (out.append(r.request.url),
                                                 r.fulfill(status=204, body="")))
    page.goto(base + "/account/settings", wait_until="domcontentloaded", timeout=LOAD_MS)
    page.wait_for_timeout(4000)
    _cookies(page)
    bad = []
    if page.evaluate("() => document.documentElement.dataset.signedIn") != "1":
        return ["Settings did not show the account signed in"]
    page.click("#signout", timeout=5000)
    page.wait_for_timeout(600)
    page.click("#out-yes", timeout=5000)
    page.wait_for_timeout(1500)
    if not out:
        bad.append("sign out: the server was never told")
    elif not all("scope=local" in u for u in out):
        bad.append("sign out: ends the session on every device, not only here")
    if page.evaluate("() => localStorage.getItem('ancienttrees_session')"):
        bad.append("sign out: the session stayed in the browser")
    if page.evaluate("() => document.documentElement.dataset.signedIn") == "1":
        bad.append("sign out: the bar still says signed in")
    page.goto(base + TREE[1], wait_until="domcontentloaded", timeout=LOAD_MS)
    page.wait_for_timeout(3500)
    if page.evaluate("() => document.documentElement.dataset.signedIn") == "1":
        bad.append("sign out: the next page came back signed in")
    return bad


def run(base, key):
    from playwright.sync_api import sync_playwright
    import pagecheck
    import test_session
    from pagecheck import _rest
    try:
        access, refresh, _uid, expires = test_session.sign_in(key)
    except SystemExit as e:
        print("signedin_walk: the test account could not sign in (%s)" % e)
        return 2
    KEY[0], ACCESS[0] = key, access
    failures = []
    with sync_playwright() as pw:
        try:
            browser = pagecheck.launch(pw)
        except Exception as e:
            print("signedin_walk: no browser could start (%s)" % str(e).splitlines()[0][:160])
            return 2
        try:
            for name, what in (("sign-in form", lambda: step_signin_form(browser, base)),):
                bad = what()
                failures += [(name, b) for b in bad]
                print("  %s  %s%s" % ("FAIL" if bad else "ok  ", name, (": " + "; ".join(bad)) if bad else ""))
            ctx = signed_in_context(browser, access, refresh, expires)
            page = ctx.new_page()
            try:
                bad = step_save_and_collect(page, base)
                failures += [("save and collect", b) for b in bad]
                print("  %s  save and collect%s" % ("FAIL" if bad else "ok  ", (": " + "; ".join(bad)) if bad else ""))
                bad = step_sign_out(ctx, page, base)
                failures += [("sign out", b) for b in bad]
                print("  %s  sign out%s" % ("FAIL" if bad else "ok  ", (": " + "; ".join(bad)) if bad else ""))
            except Exception as e:
                failures.append(("walk", str(e).splitlines()[0][:160]))
                print("  FAIL  the walk stopped: %s" % str(e).splitlines()[0][:160])
            finally:
                ctx.close()
        finally:
            browser.close()
            for table in ("saves", "visited"):
                try:
                    _rest("DELETE", "/rest/v1/%s?tree_id=eq.%s" % (table, TREE[0]), key, access)
                except Exception:
                    pass
    if failures:
        print("\nsignedin_walk: %d step(s) failed on %s" % (len(failures), base))
        return 1
    print("\nsignedin_walk: sign-in form, save, collect and sign out all held on %s" % base)
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--base", default=LIVE)
    a = ap.parse_args()
    key = _env_key()
    if not key:
        print("signedin_walk: no SUPABASE_SERVICE_KEY")
        return 2
    return run(a.base.rstrip("/"), key)


if __name__ == "__main__":
    sys.exit(main())
