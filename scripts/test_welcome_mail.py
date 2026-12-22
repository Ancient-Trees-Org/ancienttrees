"""welcome_mail.py: who gets it, once, and what is in it. No network."""
import datetime
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import weekly_mail as w  # noqa: E402
import welcome_mail as m  # noqa: E402

bad = 0


def ok(what, good, got=""):
    global bad
    bad += not good
    print(("ok   " if good else "FAIL ") + what + ("" if good else f": {got}"))


NOW = datetime.datetime(2026, 12, 24, 12, tzinfo=datetime.timezone.utc)
START = NOW - datetime.timedelta(hours=20)


def user(i, made, seen="2026-12-24T11:00:00Z", email="a@b.c"):
    return dict(id=i, created_at=made, last_sign_in_at=seen, email=email)


folk = [user("new", "2026-12-24T10:00:00.12345Z"), user("before", "2026-12-23T10:00:00Z"),
        user("never-in", "2026-12-24T10:00:00Z", seen=None), user("had-it", "2026-12-24T10:00:00Z"),
        user("us", "2026-12-24T10:00:00Z"), user("no-mail", "2026-12-24T10:00:00Z", email="")]
got = [u["id"] for u in m.due(folk, {"had-it"}, NOW, START, lambda u: u == "us")]
ok("only a new account that got in, once, never ours", got == ["new"], got)
late = [u["id"] for u in m.due([user("late", "2026-12-20T10:00:00Z", "2026-12-20T10:00:00Z")], set(), NOW, NOW - datetime.timedelta(days=9), lambda u: False)]
ok("nobody is welcomed days late", not late, late)
ok("their own words give the language", m.lang_for("Wekelijkse boommail en updates", "DE") == "nl")
ok("else their country, else English", (m.lang_for(None, "FR"), m.lang_for(None, "BE"), m.lang_for(None, None)) == ("fr", "en", "en"))
for lang in w.LANGS:
    subject, doc, text = m.render(lang)
    ok(f"{lang}: whole", set(m.T[lang]) == set(m.T["en"]) and "Ancient Trees" in subject and "None" not in doc and "\u2014" not in doc + text)
    ok(f"{lang}: no App Store link", "apps.apple" not in doc and "play.google" not in doc)
ok("no unsubscribe button on a mail that goes once", m.message("a@b.c", "en")["List-Unsubscribe"] is None)
print("all fine" if not bad else f"{bad} wrong")
sys.exit(1 if bad else 0)
