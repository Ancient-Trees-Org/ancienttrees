#!/usr/bin/env python3
"""The weekly tree mail: the week's new trees, to whoever asked for it.

Hidde, 2026-12-17, on the design in drafts/design-2026-12-17-mail-push-share/
weekmail3/ (DECISIONS.md that day; conventions in CONVENTIONS.md "A weekly mail
with places in it"). Fully automatic, nobody writes anything per week
(2026-12-03). Fridays from 17:00 in Amsterdam.

    weekly_mail.py --due              exit 0 when this Friday's mail still has to go
    weekly_mail.py --gather           the week's trees and contact sheets in out/weekly/
    weekly_mail.py --check-pick       is out/weekly/pick.json usable
    weekly_mail.py --render [--lang nl] [--country NL] [--plus]   a page in out/weekly/, sends nothing
    weekly_mail.py --who              counts per language and section, sends nothing
    weekly_mail.py --test-to <addr>   one real mail to one of OUR addresses
    weekly_mail.py --report [--day 2026-12-18]   what an issue did: hearts, saves, taps, leavers
    weekly_mail.py --send             the issue; refuses before START

What is in it:
- the number of trees strangers added in seven days, and the six nicest, chosen
  by Claude from the contact sheets (BRIEF_WEEKLY_MAIL.md); without a usable
  pick the most hearted and saved ones, so a failed agent never stops the mail;
- two near them: within NEAR_KM of a tree they saved, visited or photographed,
  else in the country on their profile, else that block is left out; never one
  they added, saved or visited themselves (2026-12-28);
- how to add a tree, every week (Hidde, 2026-12-22);
- the Plus question, every week (Hidde, 2026-12-17: "gewoon elke keer"), to
  everybody who gets the mail, product updates on or not (Hidde, 2026-12-18);
- under MIN_TREES good trees no mail that week.

Language: the words somebody ticked are kept as proof of their yes
(mail_consent_log.words), in the language their app or browser spoke. Nothing
new is stored for it.

Outside the one-week rest in both directions (Hidde, 2026-12-17: "Ja,
erbuiten"): sent with recent_ok and logged in its own private file
(data/outreach-weekly-mail.json, synced by private_store.py), never in
data/outreach-sent.json, so it blocks no other mail. Names come only from
public profiles. Addresses are never printed.
"""
import argparse
import base64
import datetime
import html
import io
import json
import math
import os
import secrets
import sys
import urllib.parse
import urllib.request
from email.message import EmailMessage
from email.utils import formataddr
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "out", "weekly")
ISSUES = os.path.join(ROOT, "data", "weekly-mail")
SENT = os.path.join(ROOT, "data", "outreach-weekly-mail.json")
SITE = "https://ancienttrees.app"
AMS = ZoneInfo("Europe/Amsterdam")
# Phosphor's heart-bold as a PNG (Gmail shows no SVG), beside the pictures in
# the feed bucket, so a mail never waits for a deploy of the site.
HEART = "https://caimvxiyrtifilimlkqw.supabase.co/storage/v1/object/public/feed/mail/heart.png"

# Where an open is counted: the apps' own PostHog project (Kit/Measure.swift).
PH_KEY = "phc_nSwWiqWesJZmLMypTZDaeR3MDpcpBwcMpWRy7eUSUpTm"
PH_SEEN = "https://eu.i.posthog.com/e/"
SEEN_BY = "weekly-mail"      # everybody's; daily_digest._ph_ours() keeps it out of the phones
SEEN_SINCE = "2027-01-01"    # the first issue that carries it

# HIDDE'S SWITCH: the first Friday that gets the mail, "YYYY-MM-DD" ("Ja, vanaf
# morgen", 2026-12-17, with the line in DECISIONS.md). None stops it.
START = "2026-12-18"

HOUR = 17
LAST_HOUR = 22          # a Friday evening later than this waits for next week
BEST = 6
MIN_TREES = 6
NEAR_KM = 50
NEAR_N = 2
W, H = 600, 750

LANGS = ("en", "de", "nl", "fr", "es", "it", "pt", "ja", "ko")
NO_PAGES = ("en", "ko")  # Korean is a language of the apps only (Hidde, 2026-12-24): its links go to the English site
# A piece of the consent sentence that only that language has; the web, the
# iPhone and Android differ a little in Spanish and Portuguese.
LANG_MARKS = (("de", "baum-mail"), ("nl", "boommail"), ("fr", "hebdomadaire"),
              ("it", "settimanale"), ("es", "correo semanal"), ("pt", "mail semanal"), ("ja", "毎週"), ("ko", "주간 나무"))

T = {
    "en": dict(h="{n} new trees this week", sub="Added by people around the world. Here are our six favourites.",
               all="See all new trees", named="New {c}", country="New in your country", near="New near you",
               wrong="Not your country? <a>Change it</a>", nearsub="Close to trees you saved, visited or added",
               add="Is a tree missing?", addp="You can add a tree by taking a photo or uploading one you already have.", addb="Add a tree",
               plus="Help us decide what to build next", plusp="We're working on Ancient Trees Plus. What would you like it to do that it doesn't do yet?",
               tell="Tell us", why="You signed up for our weekly tree mail.", allc="All trees {c}", map="See the map", off="Unsubscribe",
               settings="Email settings", privacy="Privacy", nl="the Netherlands", visitor="A visitor", like="Like this photo",
               pre="{a}, {b} and more"),
    "de": dict(h="{n} neue Bäume diese Woche", sub="Hinzugefügt von Menschen aus aller Welt. Das sind unsere sechs Favoriten.",
               all="Alle neuen Bäume ansehen", named="Neu {c}", country="Neu in deinem Land", near="Neu in deiner Nähe",
               wrong="Nicht dein Land? <a>Ändern</a>", nearsub="Nah an Bäumen, die du gespeichert, besucht oder hinzugefügt hast",
               add="Fehlt ein Baum?", addp="Du kannst einen Baum hinzufügen, indem du ein Foto machst oder eines hochlädst, das du schon hast.", addb="Baum hinzufügen",
               plus="Hilf uns zu entscheiden, was wir als Nächstes bauen", plusp="Wir arbeiten an Ancient Trees Plus. Was soll es können, was es noch nicht kann?",
               tell="Sag es uns", why="Du hast dich für unsere wöchentliche Baum-Mail angemeldet.", allc="Alle Bäume {c}", map="Zur Karte", off="Abmelden",
               settings="E-Mail-Einstellungen", privacy="Datenschutz", nl="Niederlande", visitor="Ein Besucher", like="Dieses Foto liken",
               pre="{a}, {b} und mehr"),
    "nl": dict(h="{n} nieuwe bomen deze week", sub="Toegevoegd door mensen over de hele wereld. Dit zijn onze zes favorieten.",
               all="Bekijk alle nieuwe bomen", named="Nieuw {c}", country="Nieuw in jouw land", near="Nieuw bij jou in de buurt",
               wrong="Niet jouw land? <a>Wijzig het</a>", nearsub="Dicht bij bomen die je hebt bewaard, bezocht of toegevoegd",
               add="Mist er een boom?", addp="Je kunt een boom toevoegen door een foto te maken of er een te uploaden die je al hebt.", addb="Boom toevoegen",
               plus="Help ons kiezen wat we hierna bouwen", plusp="We werken aan Ancient Trees Plus. Wat zou je willen dat het kan, wat het nu nog niet kan?",
               tell="Vertel het ons", why="Je hebt je aangemeld voor onze wekelijkse boommail.", allc="Alle bomen {c}", map="Bekijk de kaart", off="Afmelden",
               settings="E-mailinstellingen", privacy="Privacy", nl="Nederland", visitor="Een bezoeker", like="Vind deze foto leuk",
               pre="{a}, {b} en meer"),
    "fr": dict(h="{n} nouveaux arbres cette semaine", sub="Ajoutés par des gens du monde entier. Voici nos six préférés.",
               all="Voir tous les nouveaux arbres", named="Nouveau {c}", country="Nouveau dans votre pays", near="Nouveau près de chez vous",
               wrong="Ce n'est pas votre pays ? <a>Le changer</a>", nearsub="Près d'arbres que vous avez enregistrés, visités ou ajoutés",
               add="Il manque un arbre ?", addp="Vous pouvez ajouter un arbre en prenant une photo ou en envoyant une que vous avez déjà.", addb="Ajouter un arbre",
               plus="Aidez-nous à choisir la suite", plusp="Nous préparons Ancient Trees Plus. Que voudriez-vous qu'il fasse et qu'il ne fait pas encore ?",
               tell="Dites-nous", why="Vous êtes inscrit à notre e-mail hebdomadaire sur les arbres.", allc="Tous les arbres {c}", map="Voir la carte", off="Se désabonner",
               settings="Réglages des e-mails", privacy="Confidentialité", nl="Pays-Bas", visitor="Un visiteur", like="Aimer cette photo",
               pre="{a}, {b} et d'autres"),
    "es": dict(h="{n} árboles nuevos esta semana", sub="Añadidos por gente de todo el mundo. Estos son nuestros seis favoritos.",
               all="Ver todos los árboles nuevos", named="Nuevo {c}", country="Nuevo en tu país", near="Nuevo cerca de ti",
               wrong="¿No es tu país? <a>Cámbialo</a>", nearsub="Cerca de árboles que guardaste, visitaste o añadiste",
               add="¿Falta un árbol?", addp="Puedes añadir un árbol haciendo una foto o subiendo una que ya tengas.", addb="Añadir un árbol",
               plus="Ayúdanos a decidir qué hacer ahora", plusp="Estamos preparando Ancient Trees Plus. ¿Qué te gustaría que hiciera que todavía no hace?",
               tell="Cuéntanos", why="Te apuntaste a nuestro correo semanal de árboles.", allc="Todos los árboles {c}", map="Ver el mapa", off="Darse de baja",
               settings="Ajustes de correo", privacy="Privacidad", nl="Países Bajos", visitor="Un visitante", like="Me gusta esta foto",
               pre="{a}, {b} y más"),
    "it": dict(h="{n} nuovi alberi questa settimana", sub="Aggiunti da persone di tutto il mondo. Ecco i nostri sei preferiti.",
               all="Vedi tutti i nuovi alberi", named="Novità {c}", country="Novità nel tuo paese", near="Novità vicino a te",
               wrong="Non è il tuo paese? <a>Cambialo</a>", nearsub="Vicino ad alberi che hai salvato, visitato o aggiunto",
               add="Manca un albero?", addp="Puoi aggiungere un albero scattando una foto o caricandone una che hai già.", addb="Aggiungi un albero",
               plus="Aiutaci a decidere cosa fare dopo", plusp="Stiamo preparando Ancient Trees Plus. Cosa vorresti che facesse che ancora non fa?",
               tell="Diccelo", why="Ti sei iscritto alla nostra mail settimanale sugli alberi.", allc="Tutti gli alberi {c}", map="Vedi la mappa", off="Annulla l'iscrizione",
               settings="Impostazioni email", privacy="Privacy", nl="Paesi Bassi", visitor="Un visitatore", like="Metti mi piace a questa foto",
               pre="{a}, {b} e altri"),
    "pt": dict(h="{n} árvores novas esta semana", sub="Adicionadas por pessoas de todo o mundo. Estas são as nossas seis favoritas.",
               all="Ver todas as árvores novas", named="Novidades {c}", country="Novidades no teu país", near="Novidades perto de ti",
               wrong="Não é o teu país? <a>Altera-o</a>", nearsub="Perto de árvores que guardaste, visitaste ou adicionaste",
               add="Falta uma árvore?", addp="Podes adicionar uma árvore tirando uma fotografia ou carregando uma que já tenhas.", addb="Adicionar uma árvore",
               plus="Ajuda-nos a decidir o que fazer a seguir", plusp="Estamos a preparar o Ancient Trees Plus. O que gostavas que fizesse e ainda não faz?",
               tell="Diz-nos", why="Subscreveste o nosso email semanal de árvores.", allc="Todas as árvores {c}", map="Ver o mapa", off="Cancelar a subscrição",
               settings="Definições de email", privacy="Privacidade", nl="Países Baixos", visitor="Um visitante", like="Gostar desta foto",
               pre="{a}, {b} e mais"),
    "ja": dict(h="今週の新しい木：{n}本", sub="世界中の人が追加しました。私たちのお気に入りの6本です。",
               all="新しい木をすべて見る", named="{c}新しい木", country="あなたの国の新しい木", near="お近くの新しい木",
               wrong="国が違いますか？<a>変更する</a>", nearsub="保存、訪問、追加した木の近く",
               add="載っていない木はありますか？", addp="写真を撮るか、すでにある写真をアップロードして木を追加できます。", addb="木を追加",
               plus="次に何を作るか、ご意見をください", plusp="Ancient Trees Plusを準備中です。今はまだできないことで、できるようになってほしいことは何ですか？",
               tell="意見を送る", why="毎週の木のメールにご登録いただいています。", allc="{c}木をすべて見る", map="地図を見る", off="配信停止",
               settings="メール設定", privacy="プライバシー", nl="オランダ", visitor="訪問者", like="この写真にいいねする",
               pre="{a}、{b}ほか"),
    "ko": dict(h="이번 주 새로운 나무 {n}그루", sub="전 세계 사람들이 추가했어요. 저희가 고른 여섯 그루를 소개해요.",
               all="새로운 나무 모두 보기", named="{c} 새로운 나무", country="우리나라의 새로운 나무", near="내 주변의 새로운 나무",
               wrong="다른 나라에 계신가요? <a>변경하기</a>", nearsub="저장하거나 방문하거나 추가한 나무 근처예요",
               add="빠진 나무가 있나요?", addp="사진을 찍거나 가지고 있는 사진을 올려 나무를 추가할 수 있어요.", addb="나무 추가",
               plus="다음에 무엇을 만들지 함께 정해 주세요", plusp="Ancient Trees Plus를 준비하고 있어요. 아직 없는 기능 중 어떤 것이 있으면 좋을까요?",
               tell="의견 보내기", why="주간 나무 메일을 신청하셔서 보내 드려요.", allc="{c} 나무 모두 보기", map="지도 보기", off="수신 거부",
               settings="이메일 설정", privacy="개인정보 처리방침", nl="네덜란드", visitor="방문자", like="이 사진 좋아요",
               pre="{a}, {b} 외"),
}


# ---- when ---------------------------------------------------------------------
def issue_day(now=None):
    """This week's Friday in Amsterdam, as YYYY-MM-DD (the last one passed or today)."""
    now = (now or datetime.datetime.now(AMS)).astimezone(AMS)
    return (now.date() - datetime.timedelta(days=(now.weekday() - 4) % 7)).isoformat()


def issue_file(day):
    return os.path.join(ISSUES, day + ".json")


def due(now=None, exists=os.path.exists):
    now = (now or datetime.datetime.now(AMS)).astimezone(AMS)
    if not START or now.date().isoformat() < START:
        return False
    return now.weekday() == 4 and HOUR <= now.hour < LAST_HOUR and not exists(issue_file(now.date().isoformat()))


def missed(now=None, exists=os.path.exists):
    """The Friday whose mail never went, for health.py; None when all is well."""
    now = (now or datetime.datetime.now(AMS)).astimezone(AMS)
    day = issue_day(now)
    if not START or day < START:
        return None
    if now.date().isoformat() == day and now.hour < LAST_HOUR:
        return None
    return None if exists(issue_file(day)) else day


# ---- reading --------------------------------------------------------------------
def api(path, key, method="GET", body=None):
    import feed_publish
    return feed_publish._req(path, key, method, body)


def load(path, default):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return default


def all_trees():
    """{tree id: {name, city, country, lat, lng, approved}} of what is published."""
    import glob
    out = {}
    for path in glob.glob(os.path.join(ROOT, "data", "cities", "*.json")):
        c = load(path, {})
        for t in c.get("trees") or []:
            loc = t.get("location") or {}
            out[t["id"]] = dict(name=t.get("name") or "", city=c.get("city") or "", country=c.get("country") or "",
                                lat=loc.get("latitude"), lng=loc.get("longitude"),
                                approved=(t.get("photo") or {}).get("status") == "approved")
    return out


def when(text):
    """The server's UTC time to the second; its fractions vary in length, which
    the Mac's older Python cannot read."""
    return datetime.datetime.strptime(text[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=datetime.timezone.utc)


def week(rows, trees, until, ours=lambda uid: False, days=7):
    """The week's new trees from the feed's rows, newest first: added by a
    stranger, on the map, with their photograph. One row per tree."""
    since = until - datetime.timedelta(days=days)
    out, seen = [], set()
    for r in sorted(rows, key=lambda r: r["published_at"], reverse=True):
        at = when(r["published_at"])
        t = trees.get(r["tree_id"])
        if (r["kind"] != "tree" or r.get("hidden") or not r.get("photo_url") or not t or not t["approved"]
                or r["tree_id"] in seen or not since < at <= until or (r.get("user_id") and ours(r["user_id"]))):
            continue
        seen.add(r["tree_id"])
        out.append(dict(t, key=r["key"], id=r["tree_id"], url=r.get("url") or "", photo=r["photo_url"],
                        at=r["published_at"], user=r.get("user_id")))
    return out


def read_week(key, until=None, days=7):
    import ours
    until = until or datetime.datetime.now(datetime.timezone.utc)
    since = (until - datetime.timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")
    rows = api("/rest/v1/feed?select=*&kind=eq.tree&hidden=is.false&published_at=gte." + since, key) or []
    trees = week(rows, all_trees(), until, ours.is_ours, days)
    ids = ",".join({t["user"] for t in trees if t["user"]})
    prof = {p["user_id"]: p for p in (api("/rest/v1/profiles?select=user_id,display_name,avatar_url,public&user_id=in.(%s)" % ids, key) if ids else []) or []}
    hearts = {}
    for p in api("/rest/v1/rpc/photo_like_counts", key, "POST", {"ids": [t["key"] for t in trees]}) or []:
        hearts[p["photo_id"]] = p["likes"]
    for t in trees:
        p = prof.get(t["user"]) or {}
        # A name only from a public profile, as feed() gives it.
        t["who"] = p.get("display_name") if p.get("public") else None
        t["face"] = p.get("avatar_url") if t["who"] else None
        t["hearts"] = hearts.get(t["key"], 0)
    return trees


# ---- choosing -------------------------------------------------------------------
def choose(trees, pick):
    """(the six, every tree fit to show, the crop per key). A pick that names
    strangers or too few is completed with the most hearted, one per place."""
    by = {t["key"]: t for t in trees}
    pick = pick if isinstance(pick, dict) else {}
    best = [by[k] for k in pick.get("best") or [] if k in by][:BEST]
    skip = {k for k in pick.get("skip") or [] if k in by}
    rest = sorted((t for t in trees if t not in best and t["key"] not in skip), key=lambda t: -t["hearts"])
    for places in (True, False):
        for t in rest:
            if len(best) < BEST and t not in best and not (places and t["city"] in {b["city"] for b in best}):
                best.append(t)
    order = [by[k] for k in pick.get("good") or [] if k in by and k not in skip]
    fit = order + [t for t in rest if t not in order]
    focus = {k: v for k, v in (pick.get("focus") or {}).items()
             if k in by and isinstance(v, list) and len(v) == 2 and all(isinstance(x, (int, float)) and 0 <= x <= 1 for x in v)}
    return best, [t for t in fit if t not in best], focus


def km(a, b):
    r = math.radians
    h = (math.sin(r(b[0] - a[0]) / 2) ** 2
         + math.cos(r(a[0])) * math.cos(r(b[0])) * math.sin(r(b[1] - a[1]) / 2) ** 2)
    return 12742 * math.asin(math.sqrt(h))


def second_block(fit, spots, iso, names, known=()):
    """("near"|"country", two trees) for one person, or None. `known`: the trees
    they added, saved or visited. Their own new tree stands at no distance from
    itself, so it came first as "near you" (9 of 162 blocks in the first two issues)."""
    fit = [t for t in fit if t["id"] not in known]
    if spots:
        near = []
        for t in fit:
            if t["lat"] is not None and t["lng"] is not None:
                d = min(km(s, (t["lat"], t["lng"])) for s in spots)
                if d <= NEAR_KM:
                    near.append((d, t))
        near.sort(key=lambda x: x[0])
        if len(near) >= NEAR_N:
            return "near", [t for _, t in near[:NEAR_N]]
    en = (names.get(iso or "") or {}).get("en")
    home = [t for t in fit if en and t["country"] == en][:NEAR_N]
    return ("country", home) if len(home) == NEAR_N else None


def lang_of(words):
    w = (words or "").lower()
    return next((l for l, mark in LANG_MARKS if mark in w), "en")


# ---- the mail ---------------------------------------------------------------------
INK, SOFT, MOSS, LINE, PAGE = "#26301E", "#5C6350", "#4A6B2A", "#E3E0D6", "#F2F1EB"
KEEP = ";word-break:keep-all"  # Korean breaks a line at a space, never inside a word
HEAD = "font-family:Gabarito,'Helvetica Neue',Helvetica,Arial,sans-serif;font-weight:700;"
BODY = "font-family:Inter,'Helvetica Neue',Helvetica,Arial,sans-serif;"
e = html.escape


def link(path, spot, **q):
    """`spot` says which part of the mail was tapped (utm_content, read by
    --report); render() adds the issue's day as utm_campaign. Neither says who."""
    path, _, frag = path.partition("#")
    q.update(utm_source="weekly", utm_medium="email", utm_content=spot)
    return SITE + path + ("&" if "?" in path else "?") + urllib.parse.urlencode(q) + ("#" + frag if frag else "")


def page(path, lang):
    return path if lang in NO_PAGES else "/" + lang + path


def country_page(names, iso):
    """/netherlands and its like; only a country with a file in data/countries
    has one (it exists in English alone)."""
    slug = ((names.get(iso or "") or {}).get("en") or "").lower().replace(" ", "-")
    return "/" + slug if slug and os.path.exists(os.path.join(ROOT, "data", "countries", slug + ".json")) else None


def title(t, lang, titles):
    return (titles.get(t["id"]) or {}).get(lang) or t["name"]


def place(t, lang, names, city_only=False):
    if city_only:
        return t["city"]
    c = next((v.get(lang) for v in names.values() if v.get("en") == t["country"]), None) or t["country"]
    return t["city"] if t["city"] == c else t["city"] + ("、" if lang == "ja" else ", ") + c


def grid(ts, lang, D, spot, city_only=False):
    """Two a row, the profile in a row of its own so the hearts stand level."""
    L, rows = T[lang], []

    def card(t):
        n = title(t, lang, D["titles"])
        return (f'<td class="c" width="50%" valign="top" style="padding:0"><a href="{e(link(t["url"], spot))}" style="color:{INK};text-decoration:none">'
                f'<img src="{e(D["images"].get(t["key"], t["photo"]))}" width="252" alt="{e(n)}" style="display:block;width:100%;height:auto;border:0;border-radius:12px">'
                f'<span class="n" style="display:block;{HEAD}font-size:16px;line-height:20px;padding-top:10px;color:{INK}">{e(n)}</span>'
                f'<span style="display:block;{BODY}font-size:14px;line-height:20px;padding-top:2px;color:{SOFT}">{e(place(t, lang, D["names"], city_only))}</span></a></td>')

    def who(t):
        name = t.get("who") or L["visitor"]
        face = (f'<img src="{e(t["face"])}" width="24" height="24" alt="" style="display:block;width:24px;height:24px;border-radius:50%">'
                if (t.get("face") or "").startswith("https://") else
                f'<span style="display:block;width:24px;height:24px;border-radius:50%;background:#E6EDDC;color:{MOSS};text-align:center;{HEAD}font-size:12px;line-height:24px">{e(name[:1].upper())}</span>')
        a = f'<a href="{e(link("/profile", "profile", u=t["user"]))}" style="color:{INK};text-decoration:none">' if t.get("who") and t.get("user") else "<span>"
        z = "</a>" if a.startswith("<a") else "</span>"
        heart = link(t["url"], "heart", like=t["key"])
        return (f'<td valign="top" style="padding:0 0 16px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="table-layout:fixed"><tr>'
                f'<td width="30" style="padding:10px 0">{a}{face}{z}</td>'
                f'<td style="{BODY}font-size:13px;line-height:24px;padding:10px 0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{a}{e(name)}{z}</td>'
                f'<td width="24" align="right" style="padding:0"><a href="{e(heart)}" style="display:block;padding:12px 0"><img src="{HEART}" width="20" height="20" alt="{e(L["like"])}" style="display:block;border:0;margin-left:auto"></a></td></tr></table></td>')

    gap = '<td width="16" style="width:16px;font-size:0">&nbsp;</td>'
    for i in range(0, len(ts) - 1, 2):
        a, b = ts[i], ts[i + 1]
        rows.append(f"<tr>{card(a)}{gap}{card(b)}</tr><tr>{who(a)}{gap}{who(b)}</tr>")
    return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="table-layout:fixed">' + "".join(rows) + "</table>"


def button(text, href, quiet=False):
    look = f"background:#FFFFFF;color:{INK};border:1px solid #BDBBAF" if quiet else f"background:{MOSS};color:#FFFFFF;border:1px solid {MOSS}"
    return (f'<p style="margin:0;text-align:center"><a href="{e(href)}" style="display:inline-block;{look};border-radius:99px;'
            f'padding:12px 32px;{HEAD}font-size:16px;line-height:22px;text-decoration:none">{e(text)}</a></p>')


def seen_pixel(issue):
    """One open of one issue, as a total (Hidde, 2026-12-27: "Ja, bouw het
    totaal in"). Every mail tells PostHog the same thing, the issue's day: no
    person, no account, no address. `r` is made up on the spot and kept
    nowhere; it stands outside what PostHog records and only stops Gmail from
    answering everybody out of one stored picture. PostHog answers with text,
    not a picture, so the empty alt keeps a mail program from drawing a hole."""
    event = {"api_key": PH_KEY, "event": "mail_seen", "distinct_id": SEEN_BY,
             "properties": {"issue": issue, "$process_person_profile": False, "$geoip_disable": True, "$ip": None}}
    data = base64.b64encode(json.dumps(event, separators=(",", ":")).encode()).decode()
    url = PH_SEEN + "?" + urllib.parse.urlencode({"data": data, "ip": 0, "r": secrets.token_hex(6)})
    return f'<img src="{e(url)}" width="1" height="1" alt="" style="display:block;width:1px;height:1px;border:0">'


def render(D, person):
    """(subject, html, text). D is the issue; person {lang, block, iso, plus, off}."""
    lang = person["lang"]
    L, names = T[lang], D["names"]
    settings = link("/account/settings", "settings")
    h1 = L["h"].format(n=D["count"])
    two = [title(t, lang, D["titles"]) for t in D["best"][:2]]
    pre = L["pre"].format(a=two[0], b=two[1])
    h2 = f'class="h2" style="margin:0;text-wrap:balance;{HEAD}font-size:22px;line-height:27px;text-align:center;color:{INK}"'
    sub = f"{BODY}font-size:%dpx;line-height:%dpx;text-align:center;color:{SOFT}"
    rule = f'<div style="border-top:1px solid {LINE};font-size:0;line-height:0;height:0;margin:%dpx 0 40px">&nbsp;</div>'
    out = [f'<p style="margin:0 0 20px"><a href="{e(link("/", "logo"))}"><img src="{SITE}/apple-touch-icon.png" width="48" height="48" alt="Ancient Trees" style="display:block;margin:0 auto;border:0;border-radius:12px"></a></p>',
           f'<h1 style="margin:0;text-wrap:balance;{HEAD}font-size:30px;line-height:35px;text-align:center;color:{INK}">{e(h1)}</h1>',
           f'<p style="margin:8px 0 28px;text-wrap:balance;{sub % (16, 24)}">{L["sub"]}</p>', grid(D["best"], lang, D, "best"),
           button(L["all"], link(page("/feed", lang), "all"))]
    text = [h1, L["sub"], ""]
    plain = lambda ts: [f"{title(t, lang, D['titles'])}, {place(t, lang, names)}\n{SITE}{t['url']}" for t in ts]
    text += plain(D["best"]) + ["", f"{L['all']}: {SITE}{page('/feed', lang)}"]
    if person.get("block"):
        kind, ts = person["block"]
        c = (D["in"].get(person.get("iso") or "") or {}).get(lang)
        head = L["near"] if kind == "near" else L["named"].format(c=c) if c else L["country"]
        line = L["nearsub"] if kind == "near" else L["wrong"].replace("<a>", f'<a href="{e(settings)}" style="color:{MOSS}">')
        out += [rule % 40, f"<h2 {h2}>{e(head)}</h2>", f'<p style="margin:6px 0 24px;{sub % (14, 20)}">{line}</p>',
                grid(ts, lang, D, kind, city_only=kind == "country")]
        text += ["", head] + plain(ts)
        more = country_page(names, person.get("iso")) if kind == "country" and c else None
        label, path = (L["map"], page("/explore", lang)) if kind == "near" else (L["allc"].format(c=c), more)
        if path:
            out.append(button(label, link(path, kind + "-all"), quiet=True))
            text += ["", f"{label}: {SITE}{path}"]
    # ADDING ONE, every week (Hidde, 2026-12-22, his words): readers asked for a
    # way to add a tree that was already there.
    add = link("/contribute", "add")
    out += [rule % 40, f"<h2 {h2}>{e(L['add'])}</h2>",
            f'<p style="margin:8px 0 20px;{sub % (16, 24)}">{e(L["addp"])}</p>', button(L["addb"], add, quiet=True)]
    text += ["", L["add"], L["addp"], f"{L['addb']}: {add}"]
    if person.get("plus"):
        ask = link(page("/feed", lang), "plus", plus="mail")
        out += [rule % 40, f"<h2 {h2}>{e(L['plus'])}</h2>",
                f'<p style="margin:8px 0 20px;{sub % (16, 24)}">{e(L["plusp"])}</p>', button(L["tell"], ask, quiet=True)]
        text += ["", L["plus"], L["plusp"], f"{L['tell']}: {ask}"]
    a = f'style="color:{SOFT};text-decoration:underline"'
    foot = (f'{e(L["why"])}<br><a href="{e(person["off"])}" {a}>{e(L["off"])}</a> &nbsp;·&nbsp; <a href="{e(settings)}" {a}>{e(L["settings"])}</a>'
            f' &nbsp;·&nbsp; <a href="{SITE}/privacy" {a}>{e(L["privacy"])}</a><br>Ancient Trees, {e(L["nl"])}')
    text += ["", L["why"], f"{L['off']}: {person['off']}", f"Ancient Trees, {L['nl']}"]
    doc = (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
           f'<meta name="color-scheme" content="light"><meta name="supported-color-schemes" content="light"><title>{e(h1)}</title><style>'
           f"@font-face{{font-family:Gabarito;font-weight:400 900;src:url({SITE}/assets/gabarito-latin.woff2) format('woff2')}}"
           "@media(min-width:560px){.page{padding:24px 0!important}.card{padding:40px 40px 48px!important;border-radius:16px!important}.n{font-size:18px!important;line-height:23px!important}}"
           f'</style></head><body style="margin:0;padding:0;background:{PAGE}{KEEP if lang == "ko" else ""}">'
           f'<div style="display:none;max-height:0;overflow:hidden">{e(pre)}{"&#847;&zwnj;&nbsp;" * 60}</div>'
           f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="{PAGE}"><tr><td class="page" align="center" style="padding:0">'
           f'<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="width:100%;max-width:600px"><tr><td class="card" bgcolor="#FFFFFF" style="background:#FFFFFF;padding:32px 20px 40px">'
           + "".join(out) + f'</td></tr><tr><td style="padding:28px 20px 48px;{BODY}font-size:13px;line-height:21px;text-align:center;color:{SOFT}">{foot}</td></tr></table></td></tr></table>'
           + (seen_pixel(D["seen"]) if D.get("seen") else "") + "</body></html>")
    day = "&utm_campaign=" + D["day"]
    return h1, doc.replace("&amp;utm_content=", e(day) + "&amp;utm_content="), "\n".join(text).replace("&utm_content=", day + "&utm_content=")


# ---- people -------------------------------------------------------------------------
def off_link(token, lang):
    return SITE + "/account/unsubscribe?" + urllib.parse.urlencode({"t": token, "l": lang})


def read_people(key, trees):
    """Everybody with the weekly mail on: {id: {lang, iso, spots, known, product}}."""
    yes = {r["user_id"]: r for r in api("/rest/v1/mail_consent?select=user_id,product&weekly=is.true", key) or []}
    words = {}
    for r in api("/rest/v1/mail_consent_log?select=user_id,words,at&topic=eq.weekly&turned_on=is.true&order=at.asc", key) or []:
        words[r["user_id"]] = r["words"] or words.get(r["user_id"])
    prof = {p["user_id"]: p.get("country") for p in api("/rest/v1/profiles?select=user_id,country", key) or []}
    spots, known = {}, {}
    for table in ("saves", "visited"):
        for r in api(f"/rest/v1/{table}?select=user_id,tree_id", key) or []:
            t = trees.get(r["tree_id"])
            known.setdefault(r["user_id"], set()).add(r["tree_id"])
            if r["user_id"] in yes and t and t["lat"] is not None:
                spots.setdefault(r["user_id"], []).append((t["lat"], t["lng"]))
    for r in api("/rest/v1/sightings?select=user_id,tree_id&tree_id=not.is.null", key) or []:
        known.setdefault(r["user_id"], set()).add(r["tree_id"])
    for r in api("/rest/v1/sightings?select=user_id,lat,lng&lat=not.is.null", key) or []:
        if r["user_id"] in yes and r.get("lng") is not None:
            spots.setdefault(r["user_id"], []).append((float(r["lat"]), float(r["lng"])))
    return {u: dict(lang=lang_of(words.get(u)), iso=prof.get(u), spots=spots.get(u) or [], known=known.get(u) or set(), product=bool(r["product"]))
            for u, r in yes.items()}


def read_tokens(key):
    """{account: unsubscribe code}; a thousand a page, Supabase's cap."""
    out, n = {}, 0
    while True:
        rows = api(f"/rest/v1/rpc/weekly_mail_tokens?order=user_id&offset={n}&limit=1000", key, "POST", {}) or []
        out.update({r["user_id"]: r["token"] for r in rows})
        if len(rows) < 1000:
            return out
        n += 1000


def addresses(key):
    import urllib.request as u
    import people
    out, n = {}, 1
    while True:
        req = u.Request(f"{people.BASE}/auth/v1/admin/users?page={n}&per_page=1000",
                        headers={"apikey": key, "Authorization": "Bearer " + key})
        with u.urlopen(req, timeout=30) as r:
            rows = json.load(r).get("users") or []
        out.update({x["id"]: x["email"] for x in rows if x.get("email")})
        if len(rows) < 1000:
            return out
        n += 1


# ---- pictures --------------------------------------------------------------------------
def fetch(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "ancienttrees-mail"}), timeout=30) as r:
        return r.read()


def crop(data, at=None):
    """The photograph at 4:5, the size of its box doubled for a sharp phone."""
    from PIL import Image, ImageOps
    im = ImageOps.exif_transpose(Image.open(io.BytesIO(data))).convert("RGB")
    buf = io.BytesIO()
    ImageOps.fit(im, (W, H), Image.LANCZOS, centering=tuple(at or (0.5, 0.5))).save(buf, "JPEG", quality=80, optimize=True)
    return buf.getvalue()


def pictures(ts, focus, key, upload):
    """{key: address}. Beside the feed's own copy as mail/<its name>, which
    copyright_claims.drop_public_copies() deletes with it."""
    import feed_publish
    out = {}
    for t in ts:
        data = crop(fetch(t["photo"]), focus.get(t["key"]))
        if upload:
            out[t["key"]] = feed_publish.upload(key, "mail/" + urllib.parse.unquote(t["photo"].rsplit("/", 1)[1]), data)
        else:
            name = t["id"] + ".jpg"
            with open(os.path.join(OUT, name), "wb") as fh:
                fh.write(data)
            out[t["key"]] = name
    return out


def sheets(trees):
    """Contact sheets of twelve, numbered, for the eye that picks."""
    from PIL import Image, ImageDraw, ImageOps
    for old in os.listdir(OUT):
        if old.startswith("sheet-"):
            os.remove(os.path.join(OUT, old))
    for s in range(0, len(trees), 12):
        im = Image.new("RGB", (4 * 400, 3 * 530), "white")
        d = ImageDraw.Draw(im)
        for i, t in enumerate(trees[s:s + 12]):
            x, y = i % 4 * 400, i // 4 * 530
            p = ImageOps.contain(ImageOps.exif_transpose(Image.open(io.BytesIO(fetch(t["photo"])))).convert("RGB"), (390, 490))
            im.paste(p, (x, y + 30))
            d.text((x + 4, y + 4), f"{s + i + 1}", fill="black", font_size=22)
        im.save(os.path.join(OUT, f"sheet-{s // 12 + 1}.jpg"), quality=85)


# ---- commands ---------------------------------------------------------------------------
def issue(key, upload, day, until=None):
    trees = read_week(key, until)
    best, fit, focus = choose(trees, load(os.path.join(OUT, "pick.json"), {}))
    countries = load(os.path.join(ROOT, "data", "mail-countries.json"), {})
    return dict(day=day, count=len(trees), best=best, fit=fit, focus=focus, images={},
                names=countries.get("names") or {}, **{"in": countries.get("in") or {}},
                titles=load(os.path.join(ROOT, "data", "tree-titles.json"), {}), upload=upload, key=key)


def draw_for(D, ts):
    D["images"].update(pictures([t for t in ts if t["key"] not in D["images"]], D["focus"], D["key"], D["upload"]))


def message(to, subject, doc, text, off=None):
    """`off`: the unsubscribe address, for a mail that comes back every week."""
    m = EmailMessage()
    m["From"] = formataddr(("Ancient Trees", "info@ancienttrees.app"))
    m["To"] = to
    m["Subject"] = subject
    if off:
        m["List-Unsubscribe"] = f"<{off}>"
    m.set_content(text)
    m.add_alternative(doc, subtype="html")
    return m


def creds():
    return {k: os.environ.get("OUTREACH_SMTP_" + k.upper()) for k in ("host", "port", "user", "pass")}


def send(D, key, day):
    import mail_brake
    import mailer
    log = load(SENT, {"sent": []})
    done = {r["user"] for r in log["sent"] if r["issue"] == day}
    dnc = {a.lower().strip() for a in load(mailer.SENT_LOG, {}).get("do_not_contact", [])}
    if not os.path.exists(mailer.SENT_LOG):
        print("weekly mail: the send log is not here (private_store.py pull first); nothing sent")
        return 1
    try:  # nobody gets a mail whose unsubscribe page does not open
        fetch(SITE + "/account/unsubscribe")
    except OSError as x:
        print(f"weekly mail: the unsubscribe page does not open ({x}); nothing sent, the next knock tries again")
        return 1
    D["seen"] = day
    tokens = read_tokens(key)
    folk, mail = read_people(key, all_trees()), addresses(key)
    brake, n, failed = mail_brake.Brake(), 0, 0
    why = None
    with mailer.connect(creds(), timeout=60, kind=mailer.EXPECTED) as server:
        for uid, p in sorted(folk.items()):
            to = mail.get(uid)
            if uid in done or not to or not tokens.get(uid) or to.lower() in dnc or "@" + to.lower().split("@")[1] in dnc:
                continue
            why = brake.check()
            if why:
                break
            p["block"] = second_block(D["fit"], p["spots"], p["iso"], D["names"], p["known"])
            p["plus"], p["off"] = True, off_link(tokens[uid], p["lang"])
            draw_for(D, D["best"] + (p["block"][1] if p["block"] else []))
            subject, doc, text = render(D, p)
            try:
                server.send_message(message(to, subject, doc, text, p["off"]), recent_ok="the weekly mail they asked for (Hidde, 2026-12-17)")
            except Exception as x:  # noqa: BLE001  one bad address never stops the issue
                print(f"weekly mail: one not sent ({type(x).__name__})")
                failed += 1
                if failed >= 5:
                    why = "five mails failed"
                    break
                continue
            brake.sent(to)
            n += 1
            log["sent"].append({"issue": day, "user": uid, "trees": [t["id"] for t in (p["block"] or (0, []))[1]], "at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")})
            with open(SENT, "w", encoding="utf-8") as fh:
                json.dump(log, fh, indent=1)
            if n % mail_brake.STEP == 0:
                os.system(f"{sys.executable} {os.path.join(ROOT, 'scripts', 'private_store.py')} push")
    print(f"weekly mail {day}: {n} sent, {failed} failed" + (f", stopped: {why}" if why else ""))
    if not why:
        os.makedirs(ISSUES, exist_ok=True)
        with open(issue_file(day), "w", encoding="utf-8") as fh:
            json.dump({"new": D["count"], "best": [t["id"] for t in D["best"]], "keys": [t["key"] for t in D["best"]], "sent": len(done) + n}, fh, indent=1)
    return 1 if why else 0


def ga_taps(day):
    """{spot: sessions} from Google Analytics: only people who accepted the
    cookie bar, and no tap that opened the app; a comparison, never a count."""
    import ga_report
    c = ga_report.creds()
    if not c:
        return None
    rows = ga_report._report(ga_report._token(c), {
        "dateRanges": [{"startDate": day, "endDate": "today"}],
        "dimensions": [{"name": "sessionManualAdContent"}], "metrics": [{"name": "sessions"}],
        "dimensionFilter": {"filter": {"fieldName": "sessionCampaignName", "stringFilter": {"value": day}}}})
    return {r[0]: int(float(r[1])) for r in rows or []}


def spots_line(rows):
    """["2026-12-25/best", ...] -> "3 (best 2, all 1)"."""
    n = {}
    for r in rows:
        spot = r.split("/")[-1]
        n[spot] = n.get(spot, 0) + 1
    return str(len(rows)) + (" (" + ", ".join(f"{k} {v}" for k, v in sorted(n.items(), key=lambda x: -x[1])) + ")" if n else "")


THEN = {"tree_opened": "trees opened", "tree_saved": "trees saved", "directions": "asked for directions"}
THEN_MINUTES = 30


def app_lines(opens, acts):
    """`opens` = [(install, spot, at)] of mail_open, `acts` = [(install, event,
    at)]: what those phones did in the half hour after. Counts of phones and
    taps, no names; only app versions from after 2026-12-20 send mail_open."""
    out = ["opened in the app       " + spots_line([s for _, s, _ in opens]) + f" on {len({i for i, _, _ in opens})} phones"]
    span = datetime.timedelta(minutes=THEN_MINUTES)
    hit = [e for i, e, at in acts if any(i == j and when(t) <= when(at) <= when(t) + span for j, _, t in opens)]
    return out + ["  in the half hour after " + ", ".join(f"{hit.count(k)} {v}" for k, v in THEN.items())] if opens else out


def app_taps(day):
    """mail_open and what followed, from PostHog (Kit/Measure.swift, Measure.kt)."""
    import daily_digest as dd
    import posthog
    key = posthog.read_key()
    project = dd._ph_project(key)[0] if key else None
    if not project:
        return None
    ours = dd._ph_ours()[0]
    window = (f"timestamp >= toDateTime('{day} 00:00:00') AND timestamp < toDateTime('{day} 00:00:00') + INTERVAL 8 DAY"
              + (f" AND {ours}" if ours else ""))
    mail = f"event = 'mail_open' AND properties.issue = '{day}'"
    opens = dd._posthog(f"SELECT distinct_id, properties.spot, toString(timestamp) FROM events WHERE {mail} AND {window} LIMIT 10000", key, project)
    names = ", ".join(f"'{k}'" for k in THEN)
    acts = dd._posthog(f"SELECT distinct_id, event, toString(timestamp) FROM events WHERE event IN ({names}) AND {window} "
                       f"AND distinct_id IN (SELECT distinct_id FROM events WHERE {mail}) LIMIT 50000", key, project) if opens else []
    return opens, acts


def times_seen(day):
    """How often the issue was opened in its seven days; None: not readable here."""
    import daily_digest as dd
    import posthog
    key = posthog.read_key()
    project = dd._ph_project(key)[0] if key else None
    if not project:
        return None
    return int(dd._posthog(f"SELECT count() FROM events WHERE event = 'mail_seen' AND properties.issue = '{day}' "
                           f"AND timestamp >= toDateTime('{day} 00:00:00') AND timestamp < toDateTime('{day} 00:00:00') + INTERVAL 8 DAY", key, project)[0][0])


def seen_line(day, n):
    if day < SEEN_SINCE:
        return f"opened                 not counted before {SEEN_SINCE}"
    if n is None:
        return "opened                 not readable here"
    return (f"opened                 about {n} times (a total: twice by one person is two, ours included; "
            "Apple Mail also counts unread mails, blocked pictures count none)")


def strangers(sent, ours=None):
    """Our own accounts get the mail too, and their hearts are not a result."""
    if ours is None:
        from ours import is_ours as ours
    return [r for r in sent if not ours(r["user"])]


def tally(sent, first, best, seen, off, plus, taps, week_end):
    """The lines of --report, from plain rows, so the sum can be tested.
    `seen` = {"hearts"|"saves"|"visits": [(user, tree, at)]}; only what a
    receiver did with a tree in their own mail after it was sent counts."""
    got = {r["user"]: (when(r["at"]), set(best) | set(r.get("trees") or [])) for r in sent}
    lines, did, n = [], set(), max(len(got), 1)
    for what, rows in seen.items():
        hit = [(u, t) for u, t, at in rows if u in got and t in got[u][1] and got[u][0] <= when(at) <= week_end]
        did |= {u for u, _ in hit}
        in_best = sum(t in best for _, t in hit)
        lines.append(f"{what:22s} {len(hit)} by {len({u for u, _ in hit})} people ({in_best} on the six, {len(hit) - in_best} on their own two)")
    left = {u for u, at in off if u in got and got[u][0] <= when(at) <= week_end}
    top = [f"mailed                 {len(got)}" + (" (the first issue)" if first else ""),
           f"did something          {len(did)} ({len(did) / n:.0%})"]
    out = top + lines + [f"unsubscribed           {len(left)} ({len(left) / n:.1%})", f"Plus answers           {plus}"]
    if taps is None:
        return out + ["taps on the website    not readable here"]
    return out + ["taps on the website    " + (", ".join(f"{k} {v}" for k, v in sorted(taps.items(), key=lambda x: -x[1])) or "none seen")
                  + " (cookie bar accepted only; a tap that opens the app is not in it)"]


def report(key, day):
    """What one issue did in the seven days after it. Opens are one total per
    issue (seen_pixel); nobody is followed, the rest is what people did with
    the trees."""
    it, log = load(issue_file(day), None), load(SENT, {"sent": []})["sent"]
    sent = strangers([r for r in log if r["issue"] == day])
    if not it or not sent:
        return f"weekly mail: nothing sent for {day} on this machine (private_store.py pull first)"
    start = min(when(r["at"]) for r in sent)
    since = start.strftime("%Y-%m-%dT%H:%M:%SZ")
    trees = {t["key"]: t["id"] for t in read_week(key, start + datetime.timedelta(hours=6), 8)}
    rows = lambda path: api(path, key) or []
    seen = {"hearts": [(r["user_id"], trees.get(r["photo_id"]), r["created_at"]) for r in rows("/rest/v1/photo_likes?select=user_id,photo_id,created_at&created_at=gte." + since)]}
    for what, table in (("saves", "saves"), ("visits", "visited")):
        seen[what] = [(r["user_id"], r["tree_id"], r["created_at"]) for r in rows(f"/rest/v1/{table}?select=user_id,tree_id,created_at&created_at=gte." + since)]
    off = [(r["user_id"], r["at"]) for r in rows("/rest/v1/mail_consent_log?select=user_id,at&topic=eq.weekly&turned_on=is.false&at=gte." + since)]
    end = start + datetime.timedelta(days=7)
    plus = len([r for r in rows("/rest/v1/plus_answers?select=created_at&opened_from=eq.mail&created_at=gte." + since) if when(r["created_at"]) <= end])
    try:
        taps = ga_taps(day)
    except Exception as x:  # noqa: BLE001  the rest of the report stands without it
        print(f"weekly mail: Google Analytics did not answer ({type(x).__name__})")
        taps = None
    first = not any(r["issue"] < day for r in log)
    web = [r["detail"] for r in rows("/rest/v1/events?select=detail,created_at&name=eq.mail_arrived&detail=like." + day + "/*") if when(r["created_at"]) <= end]
    try:
        app = app_taps(day)
        app = app_lines(*app) if app else ["opened in the app       not readable here"]
    except Exception as x:  # noqa: BLE001
        app = [f"opened in the app       PostHog did not answer ({type(x).__name__})"]
    try:
        seen_n = times_seen(day) if day >= SEEN_SINCE else None
        opened = seen_line(day, seen_n)
    except Exception as x:  # noqa: BLE001
        opened = f"opened                 PostHog did not answer ({type(x).__name__})"
    return "\n".join([f"Weekly tree mail of {day}, seven days", opened] + tally(sent, first, it["best"], seen, off, plus, taps, end)
                     + ["arrived on the website  " + spots_line(web) + " (everybody, counted since 2026-12-21)"] + app)


def main(argv=None):
    ap = argparse.ArgumentParser()
    for f in ("due", "gather", "check-pick", "render", "report", "who", "send", "plus"):
        ap.add_argument("--" + f, action="store_true")
    ap.add_argument("--lang", default="en", choices=LANGS)
    ap.add_argument("--country", default="GB")
    ap.add_argument("--test-to")
    ap.add_argument("--day", help="for --report: the issue, else the last one")
    a = ap.parse_args(argv)
    if a.due:
        return 0 if due() else 1
    os.makedirs(OUT, exist_ok=True)
    if a.check_pick:
        ids = {t["key"] for t in load(os.path.join(OUT, "week.json"), [])}
        best = load(os.path.join(OUT, "pick.json"), {}).get("best") or []
        ok = len(set(best)) == BEST and set(best) <= ids
        print("pick: " + ("fine" if ok else f"not usable ({len(set(best) & ids)} of {BEST} known)"))
        return 0 if ok else 1
    import people
    key = people.service_key()
    if not key:
        print("weekly mail: no SUPABASE_SERVICE_KEY here")
        return 1
    day = issue_day()
    if a.report:
        print(report(key, a.day or day))
        return 0
    if a.gather:
        trees = read_week(key)
        sheets(trees)
        with open(os.path.join(OUT, "week.json"), "w", encoding="utf-8") as fh:
            json.dump([{"n": i + 1, "key": t["key"], "name": t["name"], "place": t["city"], "country": t["country"], "hearts": t["hearts"]}
                       for i, t in enumerate(trees)], fh, ensure_ascii=False, indent=1)
        print(f"weekly mail: {len(trees)} new trees, sheets in out/weekly/")
        return 0
    if a.send and (not START or day < START):
        print("weekly mail: not started; Hidde's word sets START")
        return 1
    # --due has the evening's hours; a run that started in time may finish late.
    if a.send and (datetime.datetime.now(AMS).weekday() != 4 or os.path.exists(issue_file(day))):
        print("weekly mail: not due, or this week's went already")
        return 0
    # Seven days up to Friday 17:00 whenever the run really starts, so a late
    # knock neither skips a tree nor repeats one next week.
    until = datetime.datetime.combine(datetime.date.fromisoformat(day), datetime.time(HOUR), AMS) if a.send else None
    D = issue(key, bool(a.send or a.test_to), day, until)
    if D["count"] < MIN_TREES:
        print(f"weekly mail: {D['count']} new trees, under {MIN_TREES}; none this week")
        if a.send:
            os.makedirs(ISSUES, exist_ok=True)
            with open(issue_file(day), "w", encoding="utf-8") as fh:
                json.dump({"new": D["count"], "skipped": "too few trees"}, fh)
        return 0
    if a.who:
        import collections
        folk = read_people(key, all_trees())
        print(len(folk), "people", dict(collections.Counter(p["lang"] for p in folk.values())))
        kinds = collections.Counter((second_block(D["fit"], p["spots"], p["iso"], D["names"], p["known"]) or ("none",))[0] for p in folk.values())
        print("second block", dict(kinds))
        return 0
    if a.send:
        return send(D, key, day)
    p = dict(lang=a.lang, iso=a.country, block=second_block(D["fit"], [], a.country, D["names"]), plus=a.plus, off=off_link("preview", a.lang))
    draw_for(D, D["best"] + (p["block"][1] if p["block"] else []))
    if a.test_to:
        D["seen"] = "test-" + day   # counted apart, so a test never adds to an issue
    subject, doc, text = render(D, p)
    if a.test_to:
        import mailer
        if not a.test_to.lower().endswith("@ancienttrees.app"):
            print("a test goes to one of our own addresses")
            return 1
        with mailer.connect(creds(), timeout=60, kind=mailer.EXPECTED) as server:
            server.send_message(message(a.test_to, subject, doc, text, p["off"]), recent_ok="a test to ourselves")
        print("test sent")
        return 0
    with open(os.path.join(OUT, f"mail-{a.lang}.html"), "w", encoding="utf-8") as fh:
        fh.write(doc)
    with open(os.path.join(OUT, f"mail-{a.lang}.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"{subject} -> out/weekly/mail-{a.lang}.html ({len(doc) // 1024} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
