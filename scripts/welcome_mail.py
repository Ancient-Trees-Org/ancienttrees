#!/usr/bin/env python3
"""The welcome mail: once, to everybody who signed in for the first time.

Hidde, 2026-12-22: "dat je eerst inlogt en vervolgens als iemand succesvol is,
dat je zegt welkom bij Ancient Trees. Dit is de bedoeling. Zo kun je het
invoeren." The confirmation mail (supabase/functions/send-email) reaches only
email sign-ups, about four in ten; Google and Apple heard nothing. Design:
drafts/design-2026-12-22-add-a-tree/ronde-4.html.

    welcome_mail.py --render [--lang nl]   a page in out/welcome/, sends nothing
    welcome_mail.py --on                   exit 0 once it is switched on
    welcome_mail.py --who                  how many would get it now, sends nothing
    welcome_mail.py --test-to <addr>       one real mail to one of OUR addresses
    welcome_mail.py --send                 refuses while START is None

Who: an account made on or after START that has signed in, once in its life.
Never an account from before START, never one of ours, never an address on the
do-not-contact list. Nothing older than MAX_AGE, so a stalled queue does not
greet somebody a week late.

Outside the week's rest in both directions, as the weekly mail is: it answers
their own sign-up, and it must not hold back "your tree is live" the day after.
Logged by account id in its own private file (data/outreach-welcome-mail.json,
private_store.py), never in data/outreach-sent.json. Addresses are never printed.

Language: the words beside the mail switch when they turned it on, else the one
language of the country on their profile, else English. Nothing is stored for it.
"""
import argparse
import datetime
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import weekly_mail as w  # noqa: E402  the shared look, languages and message

SENT = os.path.join(w.ROOT, "data", "outreach-welcome-mail.json")
OUT = os.path.join(w.ROOT, "out", "welcome")

# HIDDE'S SWITCH: the moment from which new accounts get it, ISO with a zone
# ("2026-12-23T12:00:00+00:00"). None: nothing goes. His yes on a test mail sets it.
# On since then ("Zet hem aan", 2026-12-22).
START = "2026-12-22T15:04:03+00:00"

MAX_AGE = datetime.timedelta(days=2)
ART = w.SITE + "/mail/"
COUNTRY_LANG = {"DE": "de", "AT": "de", "NL": "nl", "FR": "fr", "IT": "it", "PT": "pt", "BR": "pt", "JP": "ja", "KR": "ko",
                "ES": "es", "MX": "es", "AR": "es", "CO": "es", "CL": "es", "PE": "es", "UY": "es"}

T = {
    "en": dict(h="Hello, tree lover!", s="Welcome to Ancient Trees", sub="Welcome to Ancient Trees.<br>Here is how it works.",
               find="Find", findp="You can find old trees near you on the map, or search for a city you want to visit.",
               collect="Collect", collectp="When you visit a tree on the map, you can add your photo to keep it in your collection.",
               add="Add", addp="Is a tree not on the map yet? Tell us the tree's story by taking a photo or uploading a photo from your gallery.",
               map="Open the map", bye="Enjoy the walk!", alt="An old olive tree", why="You get this once, because you made an account."),
    "de": dict(h="Hallo, Baumfreund!", s="Willkommen bei Ancient Trees", sub="Willkommen bei Ancient Trees.<br>So funktioniert es.",
               find="Finden", findp="Auf der Karte findest du alte Bäume in deiner Nähe, oder du suchst eine Stadt, die du besuchen möchtest.",
               collect="Sammeln", collectp="Wenn du einen Baum von der Karte besuchst, kannst du dein Foto hinzufügen und ihn so in deiner Sammlung behalten.",
               add="Hinzufügen", addp="Ist ein Baum noch nicht auf der Karte? Erzähl uns seine Geschichte, indem du ein Foto machst oder ein Foto aus deiner Galerie hochlädst.",
               map="Karte öffnen", bye="Viel Freude beim Spazieren!", alt="Ein alter Olivenbaum", why="Du bekommst diese Mail einmal, weil du ein Konto erstellt hast."),
    "nl": dict(h="Hallo, bomenliefhebber!", s="Welkom bij Ancient Trees", sub="Welkom bij Ancient Trees.<br>Zo werkt het.",
               find="Vind", findp="Je vindt op de kaart oude bomen bij jou in de buurt, of je zoekt een stad die je wilt bezoeken.",
               collect="Verzamel", collectp="Als je een boom van de kaart bezoekt, kun je je foto toevoegen om hem in je verzameling te bewaren.",
               add="Voeg toe", addp="Staat een boom nog niet op de kaart? Vertel ons het verhaal van de boom door een foto te maken of een foto uit je galerij te uploaden.",
               map="Open de kaart", bye="Veel wandelplezier!", alt="Een oude olijfboom", why="Je krijgt deze mail één keer, omdat je een account hebt gemaakt."),
    "fr": dict(h="Bonjour, ami des arbres !", s="Bienvenue sur Ancient Trees", sub="Bienvenue sur Ancient Trees.<br>Voici comment ça marche.",
               find="Trouver", findp="Sur la carte, vous pouvez trouver de vieux arbres près de vous ou chercher une ville que vous voulez visiter.",
               collect="Collectionner", collectp="Quand vous visitez un arbre de la carte, vous pouvez ajouter votre photo pour le garder dans votre collection.",
               add="Ajouter", addp="Un arbre n'est pas encore sur la carte ? Racontez-nous son histoire en prenant une photo ou en envoyant une photo de votre galerie.",
               map="Ouvrir la carte", bye="Bonne balade !", alt="Un vieil olivier", why="Vous recevez cet e-mail une seule fois, car vous avez créé un compte."),
    "es": dict(h="¡Hola, amante de los árboles!", s="Te damos la bienvenida a Ancient Trees", sub="Te damos la bienvenida a Ancient Trees.<br>Así funciona.",
               find="Encuentra", findp="En el mapa puedes encontrar árboles viejos cerca de ti o buscar una ciudad que quieras visitar.",
               collect="Colecciona", collectp="Cuando visites un árbol del mapa, puedes añadir tu foto para guardarlo en tu colección.",
               add="Añade", addp="¿Un árbol todavía no está en el mapa? Cuéntanos su historia haciendo una foto o subiendo una foto de tu galería.",
               map="Abrir el mapa", bye="¡Disfruta del paseo!", alt="Un viejo olivo", why="Recibes este correo una sola vez porque creaste una cuenta."),
    "it": dict(h="Ciao, amante degli alberi!", s="Ti diamo il benvenuto su Ancient Trees", sub="Ti diamo il benvenuto su Ancient Trees.<br>Ecco come funziona.",
               find="Trova", findp="Sulla mappa puoi trovare vecchi alberi vicino a te o cercare una città che vuoi visitare.",
               collect="Colleziona", collectp="Quando visiti un albero della mappa, puoi aggiungere la tua foto per tenerlo nella tua collezione.",
               add="Aggiungi", addp="Un albero non è ancora sulla mappa? Raccontaci la sua storia scattando una foto o caricando una foto dalla tua galleria.",
               map="Apri la mappa", bye="Buona passeggiata!", alt="Un vecchio olivo", why="Ricevi questa mail una sola volta perché hai creato un account."),
    "pt": dict(h="Olá, amante de árvores!", s="Damos-te as boas-vindas ao Ancient Trees", sub="Damos-te as boas-vindas ao Ancient Trees.<br>É assim que funciona.",
               find="Encontra", findp="No mapa podes encontrar árvores antigas perto de ti ou procurar uma cidade que queiras visitar.",
               collect="Coleciona", collectp="Quando visitas uma árvore do mapa, podes adicionar a tua fotografia para a guardares na tua coleção.",
               add="Adiciona", addp="Uma árvore ainda não está no mapa? Conta-nos a história dela tirando uma fotografia ou carregando uma fotografia da tua galeria.",
               map="Abrir o mapa", bye="Bom passeio!", alt="Uma velha oliveira", why="Recebes este email uma única vez, porque criaste uma conta."),
    "ja": dict(h="木が好きなあなたへ", s="Ancient Treesへようこそ", sub="Ancient Treesへようこそ。<br>使い方をご紹介します。",
               find="見つける", findp="地図で近くの古い木を見つけたり、訪れたい街を検索したりできます。",
               collect="集める", collectp="地図にある木を訪れたら、写真を追加してコレクションに残せます。",
               add="追加する", addp="まだ地図にない木がありますか？写真を撮るか、ギャラリーの写真をアップロードして、その木の物語を教えてください。",
               map="地図を開く", bye="よい散歩を！", alt="古いオリーブの木", why="このメールは、アカウントを作成した方に一度だけお送りしています。"),
    "ko": dict(h="나무를 좋아하는 분께", s="Ancient Trees에 오신 것을 환영해요", sub="Ancient Trees에 오신 것을 환영해요.<br>이렇게 사용하면 돼요.",
               find="찾기", findp="지도에서 가까운 고목을 찾거나, 가 보고 싶은 도시를 검색할 수 있어요.",
               collect="수집", collectp="지도에 있는 나무를 찾아가면 사진을 추가해 내 컬렉션에 남길 수 있어요.",
               add="추가", addp="아직 지도에 없는 나무가 있나요? 사진을 찍거나 갤러리의 사진을 올려 그 나무의 이야기를 들려주세요.",
               map="지도 열기", bye="즐거운 산책 되세요!", alt="오래된 올리브나무", why="계정을 만드신 분께 한 번만 보내 드리는 메일이에요."),
}


def link(path, spot):
    return w.link(path, spot).replace("utm_source=weekly", "utm_source=welcome")


def render(lang, art=ART):
    L, e = T[lang], w.e
    sub = f"{w.BODY}font-size:16px;line-height:24px;color:{w.SOFT}"

    def row(icon, h, p):
        return (f'<tr><td width="64" valign="top" style="padding:0 16px 24px 0"><img src="{art}{icon}.png" width="48" height="48" alt="" style="display:block;border:0"></td>'
                f'<td valign="top" style="padding:0 0 24px;{sub}"><span style="display:block;{w.HEAD}font-size:18px;line-height:24px;color:{w.INK}">{e(h)}</span>{e(p)}</td></tr>')

    to_map = link(w.page("/explore", lang), "map")
    card = (f'<img src="{art}logo.png" width="48" height="48" alt="" style="display:block;margin:0 auto 20px;border:0;border-radius:12px">'
            f'<h1 style="margin:0;{w.HEAD}font-size:32px;line-height:37px;text-align:center;color:{w.INK}">{e(L["h"])}</h1>'
            f'<p style="margin:8px 0 24px;text-align:center;{sub}">{L["sub"]}</p>'
            f'<img src="{art}welcome.jpg" width="520" alt="{e(L["alt"])}" style="display:block;width:100%;height:auto;border:0;border-radius:16px">'
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-top:32px">'
            + row("find", L["find"], L["findp"]) + row("collect", L["collect"], L["collectp"]) + row("add", L["add"], L["addp"]) + "</table>"
            f'<div style="padding-top:12px">{w.button(L["map"], to_map)}</div>'
            f'<p style="margin:32px 0 0;text-align:center;{sub}">{e(L["bye"])}<br>Hidde</p>')
    foot = f'{e(L["why"])}<br><a href="{w.SITE}/privacy" style="color:{w.SOFT};text-decoration:underline">{e(w.T[lang]["privacy"])}</a><br>Ancient Trees, {e(w.T[lang]["nl"])}'
    doc = (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
           f'<meta name="color-scheme" content="light"><meta name="supported-color-schemes" content="light"><title>{e(L["s"])}</title><style>'
           f"@font-face{{font-family:Gabarito;font-weight:400 900;src:url({w.SITE}/assets/gabarito-latin.woff2) format('woff2')}}"
           "@media(min-width:560px){.page{padding:24px 0!important}.card{padding:40px 40px 48px!important;border-radius:16px!important}}"
           f'</style></head><body style="margin:0;padding:0;background:{w.PAGE}{w.KEEP if lang == "ko" else ""}">'
           f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="{w.PAGE}"><tr><td class="page" align="center" style="padding:0">'
           f'<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="width:100%;max-width:600px"><tr><td class="card" bgcolor="#FFFFFF" style="background:#FFFFFF;padding:32px 24px 40px">'
           f'{card}</td></tr><tr><td style="padding:28px 20px 48px;{w.BODY}font-size:13px;line-height:21px;text-align:center;color:{w.SOFT}">{foot}</td></tr></table></td></tr></table></body></html>')
    text = "\n".join([L["h"], L["sub"].replace("<br>", " "), ""] + [f"{L[k]}: {L[k + 'p']}" for k in ("find", "collect", "add")]
                     + ["", f"{L['map']}: {to_map}", "", L["bye"], "Hidde", "", L["why"]])
    return L["s"], doc, text


def lang_for(words, iso):
    return w.lang_of(words) if words else COUNTRY_LANG.get((iso or "").upper(), "en")


def due(users, done, now, start, ours):
    """The accounts to greet: made since `start`, signed in, not greeted, not ours."""
    out = []
    for u in users:
        made, seen = u.get("created_at") and w.when(u["created_at"]), u.get("last_sign_in_at")
        if made and seen and u.get("email") and u["id"] not in done and made >= start and w.when(seen) >= now - MAX_AGE and made >= now - MAX_AGE and not ours(u["id"]):
            out.append(u)
    return out


def people_now(key, start):
    import ours
    import signin_watch
    now = datetime.datetime.now(datetime.timezone.utc)
    done = {r["user"] for r in w.load(SENT, {"sent": []})["sent"]}
    todo = due(signin_watch.users(key), done, now, start, ours.is_ours)
    if not todo:
        return []
    ids = "(" + ",".join(u["id"] for u in todo) + ")"
    words = {r["user_id"]: r["words"] for r in w.api("/rest/v1/mail_consent_log?select=user_id,words&turned_on=is.true&user_id=in." + ids, key) or []}
    iso = {p["user_id"]: p.get("country") for p in w.api("/rest/v1/profiles?select=user_id,country&user_id=in." + ids, key) or []}
    return [(u["id"], u["email"], lang_for(words.get(u["id"]), iso.get(u["id"]))) for u in todo]


def message(to, lang, art=ART):
    subject, doc, text = render(lang, art)
    # No unsubscribe header (Hidde, 2026-12-22): it goes once, and one tap on
    # Apple Mail's button put a new reader on do_not_contact, which also stops
    # "your tree is live". A written no still counts (scripts/opt_out.py).
    return w.message(to, subject, doc, text)


def send(key):
    import mail_brake
    import mailer
    if not os.path.exists(mailer.SENT_LOG):
        print("welcome mail: the send log is not here (private_store.py pull first); nothing sent")
        return 1
    try:  # no mail with holes in it
        w.fetch(ART + "welcome.jpg")
    except OSError as x:
        print(f"welcome mail: its pictures do not open ({x}); nothing sent, the next run tries again")
        return 1
    dnc = {a.lower().strip() for a in w.load(mailer.SENT_LOG, {}).get("do_not_contact", [])}
    todo = [p for p in people_now(key, datetime.datetime.fromisoformat(START))
            if p[1].lower() not in dnc and "@" + p[1].lower().split("@")[1] not in dnc]
    if not todo:
        print("welcome mail: nobody new")
        return 0
    log, brake, n, why = w.load(SENT, {"sent": []}), mail_brake.Brake(), 0, None
    with mailer.connect(w.creds(), timeout=60, kind=mailer.EXPECTED) as server:
        for uid, to, lang in todo:
            why = brake.check()
            if why:
                break
            try:
                server.send_message(message(to, lang), recent_ok="the welcome mail after a first sign-in (Hidde, 2026-12-22)")
            except Exception as x:  # noqa: BLE001  one bad address never stops the rest
                print(f"welcome mail: one not sent ({type(x).__name__})")
                continue
            brake.sent(to)
            n += 1
            log["sent"].append({"user": uid, "lang": lang, "at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")})
            with open(SENT, "w", encoding="utf-8") as fh:
                json.dump(log, fh, indent=1)
    print(f"welcome mail: {n} sent" + (f", stopped: {why}" if why else ""))
    return 1 if why else 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    for f in ("on", "render", "who", "send"):
        ap.add_argument("--" + f, action="store_true")
    ap.add_argument("--lang", default="en", choices=w.LANGS)
    ap.add_argument("--art", default=ART, help="for --render: another folder with the pictures")
    ap.add_argument("--test-to")
    a = ap.parse_args(argv)
    if a.on:
        return 0 if START else 1
    if a.render:
        os.makedirs(OUT, exist_ok=True)
        subject, doc, _ = render(a.lang, a.art)
        with open(os.path.join(OUT, f"mail-{a.lang}.html"), "w", encoding="utf-8") as fh:
            fh.write(doc)
        print(f"{subject} -> out/welcome/mail-{a.lang}.html")
        return 0
    if a.test_to:
        import mailer
        if not a.test_to.lower().endswith("@ancienttrees.app"):
            print("a test goes to one of our own addresses")
            return 1
        with mailer.connect(w.creds(), timeout=60, kind=mailer.EXPECTED) as server:
            server.send_message(message(a.test_to, a.lang), recent_ok="a test to ourselves")
        print("test sent")
        return 0
    if a.send and not START:
        print("welcome mail: not started; Hidde's word sets START")
        return 0
    import people
    key = people.service_key()
    if not key:
        print("welcome mail: no SUPABASE_SERVICE_KEY here")
        return 1
    if a.who:
        start = datetime.datetime.fromisoformat(START) if START else datetime.datetime.now(datetime.timezone.utc) - MAX_AGE
        import collections
        todo = people_now(key, start)
        print(f"{len(todo)} new accounts" + ("" if START else " in the last two days (it is off)"), dict(collections.Counter(p[2] for p in todo)))
        return 0
    return send(key) if a.send else ap.print_help() or 0


if __name__ == "__main__":
    sys.exit(main())
