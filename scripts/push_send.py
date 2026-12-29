#!/usr/bin/env python3
"""Send the notifications people asked for, to iPhone (Apple) and Android (Firebase).

Hidde, 2026-12-17: "Ja, via Google", "Ja, bewaar die". The design and every
ruling: drafts/push-notifications-proposal-2026-12.md. Tables and functions:
supabase/push.sql. Started every fifteen minutes by Supabase's clock
(push-send.yml), only when a phone is registered.

WHAT IS SENT, each with its own switch in Settings:
  tree       a tree the person added is on the map (at once)
  reactions  hearts on their photographs, notes on trees they added
  followers  somebody started following them
  following  somebody they follow shared a tree or photograph
  saved      a new photograph of a tree they saved, by somebody else
  nearby     one tree worth hearing about, weekly, then every two weeks, then
             monthly. Which, when and the words: push_trees.py. One rough place
             per account, ten kilometres, the last one only; without one a tree
             they saved or added stands in, else the country of the phone's clock
The first five are bundled: at most one of each kind a day. The sources behind
each kind: CONVENTIONS.md "Asking for notifications".

THE CAPS: two a day in total, nothing between 21:00 and 9:00 on the phone's
clock. What does not go now waits and is bundled with what comes after. A heart
or a follower somebody already saw in Activity while it waited is not sent.

Never: marketing, a name whose profile is private, anybody who is blocked.

The claim is written BEFORE the send: a run that dies halfway loses one
notification, it never sends one twice. Prints counts only, never a name, an
account or a token (the log of a public repository is public).

    python3 scripts/push_send.py          dry run: how many would go
    python3 scripts/push_send.py --send
    python3 scripts/push_send.py --test p_<code>   four made-up ones, to one of OUR accounts only
How it does (opened per kind, language and tree; who came back): push_report.py
Needs SUPABASE_SERVICE_KEY; APNS_KEY, APNS_KEY_ID for iPhone;
FCM_ACCESS_TOKEN (Google's own sign-in step in push-send.yml) for Android. A missing one skips that platform.
Tests: scripts/test_push_send.py, scripts/test_push_trees.py
"""
import base64
import datetime
import json
import math
import hashlib
import os
import random
import subprocess
import sys
import tempfile
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import zoneinfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import push_trees  # noqa: E402
import push_learn  # noqa: E402

SUPA = "https://caimvxiyrtifilimlkqw.supabase.co"
APNS_TOPIC = "app.ancienttrees.AncientTrees"
FCM_PROJECT = "ancient-trees-515618"
APNS_TEAM = "5EWWC3M8L2"
APNS_HOSTS = ("api.push.apple.com", "api.sandbox.push.apple.com")  # a debug build's token lives on the second

DAY_CAP = 2
QUIET_FROM, QUIET_TO = 21, 9
# One in ten accounts hears nothing about trees nearby, so we can see whether it
# brings anybody back (no trial of this exists, CONVENTIONS.md "How often"). The
# messages about their own trees and people come as ever. push_report.py compares.
HOLDOUT = 10
MILES = ("Europe/London", "America/New_York", "America/Detroit", "America/Chicago", "America/Denver", "America/Boise",
         "America/Phoenix", "America/Los_Angeles", "America/Anchorage", "America/Indiana", "America/Kentucky", "Pacific/Honolulu")
EXTRA = ("link", "list", "kind", "image", "what", "tree", "lang", "form")  # what travels beside the words
BODY_MAX = 140  # of a note, as Mastodon sends it
UTC = datetime.timezone.utc

# The words, in the app's eight languages. WHAT HAPPENED IS THE TITLE, the tree
# the line under it (Hidde, 2026-12-17: "deze zou ik al andersom doen"): the
# person first, as Mastodon and Bluesky write it, and short, because Android cuts
# a title to one line. CONVENTIONS.md "Asking for notifications".
# {who} is a public name or "visitor". A saved tree's title has no person in it: with one,
# an iPhone cut "photographed a tree you saved" before "saved", and a tree in Dublin read as
# one near Baarn (Hidde, 2026-12-27).
TEXT = {
    "en": {"visitor": "A visitor",
           "tree": "Your tree is on the map.", "trees": "{n} trees you added are on the map.",
           "like": "{who} liked your photo.", "likes": "{n} people liked your photos.",
           "note": "{who} left a note on your tree.", "notes": "{n} new notes on your trees.",
           "mixed": "New likes and notes for you.",
           "follower": "{who} started following you.", "followers": "{n} people started following you.",
           "post": "{who} shared a new photo.", "posts": "{n} new photos from people you follow.",
           "posts_one": "{who} shared {n} new photos.",
           "like_many": "{who} liked {n} of your photos.",
           "like_two": "{who} and {who2} liked your photos.",
           "note_many": "{who} left you {n} notes.",
           "follower_two": "{who} and {who2} now follow you.",
           "like_more": "{who} and {n} others liked your photos.",
           "follower_more": "{who} and {n} others started following you.",
           "saw": "New photo of a tree you saved.", "saws": "{n} new photos of trees you saved."},
    "nl": {"visitor": "Een bezoeker",
           "tree": "Je boom staat op de kaart.", "trees": "{n} bomen van jou staan op de kaart.",
           "like": "{who} vindt je foto leuk.", "likes": "{n} mensen vinden je foto's leuk.",
           "note": "{who} schreef bij je boom.", "notes": "{n} nieuwe notities bij je bomen.",
           "mixed": "Nieuwe likes en notities.",
           "follower": "{who} volgt je nu.", "followers": "{n} mensen volgen je nu.",
           "post": "{who} deelde een nieuwe foto.", "posts": "{n} nieuwe foto's van wie je volgt.",
           "posts_one": "{who} deelde {n} nieuwe foto's.",
           "like_many": "{who} vindt {n} foto's leuk.",
           "like_two": "Likes van {who} en {who2}.",
           "note_many": "{who} schreef {n} notities.",
           "follower_two": "{who} en {who2} volgen je nu.",
           "like_more": "Likes van {who} en {n} anderen.",
           "follower_more": "{who} en {n} anderen volgen je nu.",
           "saw": "Nieuwe foto van je bewaarde boom.", "saws": "{n} nieuwe foto's van bewaarde bomen."},
    "de": {"visitor": "Ein Besucher",
           "tree": "Dein Baum ist auf der Karte.", "trees": "{n} Bäume von dir sind auf der Karte.",
           "like": "{who} mag dein Foto.", "likes": "{n} Personen gefallen deine Fotos.",
           "note": "{who} schrieb eine Notiz.", "notes": "{n} neue Notizen zu deinen Bäumen.",
           "mixed": "Neue Likes und Notizen.",
           "follower": "{who} folgt dir jetzt.", "followers": "{n} Personen folgen dir jetzt.",
           "post": "{who} teilt ein neues Foto.", "posts": "{n} Fotos von Leuten, denen du folgst.",
           "posts_one": "{who} teilt {n} neue Fotos.",
           "like_many": "{who} mag {n} deiner Fotos.",
           "like_two": "Likes von {who} und {who2}.",
           "note_many": "{who} schrieb {n} Notizen.",
           "follower_two": "{who} und {who2} folgen dir.",
           "like_more": "Likes von {who} und {n} anderen.",
           "follower_more": "{who} und {n} andere folgen dir.",
           "saw": "Neues Foto eines gespeicherten Baums.", "saws": "{n} neue Fotos von gespeicherten Bäumen."},
    "fr": {"visitor": "Un visiteur",
           "tree": "Votre arbre est sur la carte.", "trees": "{n} de vos arbres sont sur la carte.",
           "like": "{who} aime votre photo.", "likes": "{n} personnes aiment vos photos.",
           "note": "{who} a laissé une note.", "notes": "{n} nouvelles notes sur vos arbres.",
           "mixed": "Nouveaux j'aime et nouvelles notes.",
           "follower": "{who} vous suit désormais.", "followers": "{n} personnes vous suivent désormais.",
           "post": "{who} a partagé une photo.", "posts": "{n} photos de vos abonnements.",
           "posts_one": "{who} a partagé {n} photos.",
           "like_many": "{who} aime {n} de vos photos.",
           "like_two": "{who} et {who2} aiment vos photos.",
           "note_many": "{who} a laissé {n} notes.",
           "follower_two": "{who} et {who2} vous suivent.",
           "like_more": "{who} et {n} autres aiment vos photos.",
           "follower_more": "{who} et {n} autres vous suivent.",
           "saw": "Nouvelle photo d'un arbre enregistré.", "saws": "{n} photos de vos arbres enregistrés."},
    "es": {"visitor": "Un visitante",
           "tree": "Tu árbol está en el mapa.", "trees": "{n} árboles tuyos están en el mapa.",
           "like": "A {who} le gusta tu foto.", "likes": "A {n} personas les gustan tus fotos.",
           "note": "{who} dejó una nota.", "notes": "{n} notas nuevas en tus árboles.",
           "mixed": "Nuevos me gusta y notas.",
           "follower": "{who} ahora te sigue.", "followers": "{n} personas ahora te siguen.",
           "post": "{who} compartió una foto.", "posts": "{n} fotos nuevas de quienes sigues.",
           "posts_one": "{who} compartió {n} fotos.",
           "like_many": "A {who} le gustan {n} fotos.",
           "like_two": "Me gusta de {who} y {who2}.",
           "note_many": "{who} dejó {n} notas.",
           "follower_two": "{who} y {who2} ahora te siguen.",
           "like_more": "Me gusta de {who} y {n} más.",
           "follower_more": "{who} y {n} más ahora te siguen.",
           "saw": "Nueva foto de un árbol que guardaste.", "saws": "{n} fotos nuevas de árboles guardados."},
    "it": {"visitor": "Un visitatore",
           "tree": "Il tuo albero è sulla mappa.", "trees": "{n} dei tuoi alberi sono sulla mappa.",
           "like": "A {who} piace la tua foto.", "likes": "A {n} persone piacciono le tue foto.",
           "note": "{who} ha lasciato una nota.", "notes": "{n} nuove note sui tuoi alberi.",
           "mixed": "Nuovi mi piace e nuove note.",
           "follower": "{who} ora ti segue.", "followers": "{n} persone ora ti seguono.",
           "post": "Nuova foto di {who}.", "posts": "{n} nuove foto dalle persone che segui.",
           "posts_one": "{n} nuove foto di {who}.",
           "like_many": "A {who} piacciono {n} tue foto.",
           "like_two": "Mi piace di {who} e {who2}.",
           "note_many": "{who} ha lasciato {n} note.",
           "follower_two": "{who} e {who2} ora ti seguono.",
           "like_more": "Mi piace di {who} e altri {n}.",
           "follower_more": "{who} e altri {n} ora ti seguono.",
           "saw": "Nuova foto di un tuo albero salvato.", "saws": "{n} nuove foto di alberi salvati."},
    "pt": {"visitor": "Um visitante",
           "tree": "A tua árvore está no mapa.", "trees": "{n} árvores tuas estão no mapa.",
           "like": "{who} gostou da tua foto.", "likes": "{n} pessoas gostaram das tuas fotos.",
           "note": "{who} deixou uma nota.", "notes": "{n} notas novas nas tuas árvores.",
           "mixed": "Novos gostos e notas.",
           "follower": "{who} começou a seguir-te.", "followers": "{n} pessoas começaram a seguir-te.",
           "post": "{who} partilhou uma foto.", "posts": "{n} fotos novas de pessoas que segues.",
           "posts_one": "{who} partilhou {n} fotos novas.",
           "like_many": "{who} gostou de {n} fotos tuas.",
           "like_two": "Gostos de {who} e {who2}.",
           "note_many": "{who} deixou {n} notas.",
           "follower_two": "{who} e {who2} começaram a seguir-te.",
           "like_more": "Gostos de {who} e mais {n}.",
           "follower_more": "{who} e mais {n} começaram a seguir-te.",
           "saw": "Nova foto de uma árvore que guardaste.", "saws": "{n} fotos novas de árvores guardadas."},
    "ja": {"visitor": "訪問者",
           "tree": "あなたの木が地図に載りました。", "trees": "追加した木{n}本が地図に載りました。",
           "like": "{who}さんがいいねしました。", "likes": "{n}人があなたの写真にいいねしました。",
           "note": "{who}さんがメモを残しました。", "notes": "あなたの木に新しいメモが{n}件あります。",
           "mixed": "新しいいいねとメモがあります。",
           "follower": "{who}さんがフォローしました。", "followers": "{n}人があなたをフォローしました。",
           "post": "{who}さんが写真をシェアしました。", "posts": "フォロー中の人の新しい写真{n}枚。",
           "posts_one": "{who}さんの新しい写真{n}枚。",
           "like_many": "{who}さんが写真{n}枚にいいねしました。",
           "like_two": "{who}さんと{who2}さんがいいねしました。",
           "note_many": "{who}さんがメモを{n}件残しました。",
           "follower_two": "{who}さんと{who2}さんがフォローしました。",
           "like_more": "{who}さんと他{n}人がいいねしました。",
           "follower_more": "{who}さんと他{n}人がフォローしました。",
           "saw": "保存した木の新しい写真があります。", "saws": "保存した木の新しい写真が{n}枚あります。"},
    "ko": {"visitor": "방문자",
           "tree": "추가한 나무가 지도에 올라갔어요.", "trees": "추가한 나무 {n}그루가 지도에 올라갔어요.",
           "like": "{who}님이 사진에 하트를 눌렀어요.", "likes": "{n}명이 사진에 하트를 눌렀어요.",
           "note": "{who}님이 메모를 남겼어요.", "notes": "추가한 나무에 새 메모가 {n}개 있어요.",
           "mixed": "사진과 나무에 새 하트와 메모가 있어요.",
           "follower": "{who}님이 팔로우하기 시작했어요.", "followers": "{n}명이 회원님을 팔로우하기 시작했어요.",
           "post": "{who}님이 새 사진을 공유했어요.", "posts": "팔로우하는 사람들의 새 사진 {n}장.",
           "posts_one": "{who}님이 새 사진 {n}장을 공유했어요.",
           "like_many": "{who}님이 사진 {n}장에 하트를 눌렀어요.",
           "like_two": "{who}님과 {who2}님이 하트를 눌렀어요.",
           "note_many": "{who}님이 메모 {n}개를 남겼어요.",
           "follower_two": "{who}님과 {who2}님이 팔로우해요.",
           "like_more": "{who}님 외 {n}명이 하트를 눌렀어요.",
           "follower_more": "{who}님 외 {n}명이 팔로우해요.",
           "saw": "저장한 나무의 새 사진이 있어요.", "saws": "저장한 나무의 새 사진이 {n}장 있어요."},
}


COUNTED = {"like_more": "likes", "like_two": "likes", "follower_more": "followers", "follower_two": "followers"}  # the same news without a name


def width(text, lang):
    """How long a title is on the phone, in the units of TITLE_MAX: in Japanese and
    Korean a Latin letter or a space takes half the room of a sign of their own."""
    if push_trees.short(lang) not in ("ja", "ko"):
        return len(text)
    return sum(1 if unicodedata.east_asian_width(c) in "WF" else 0.5 for c in text)


def words(lang, key, **kw):
    table = TEXT.get((lang or "en").replace("_", "-").split("-")[0].lower(), TEXT["en"])
    if kw.get("who", "") is None:
        kw["who"] = table["visitor"]
        if not table[key].startswith("{who}"):  # "A un visitante", in the middle of the line
            kw["who"] = kw["who"][:1].lower() + kw["who"][1:]
        if table is TEXT["ja"]:  # no "san" behind "a visitor"
            return table[key].replace("{who}さん", table["visitor"]).format(**kw)
        if table is TEXT["ko"]:  # nor "nim", and the particle after it follows the last sound
            return table[key].replace("{who}님이", "방문자가").replace("{who}님", "방문자").format(**kw)
    return table[key].format(**kw)


def when(text):
    """A timestamp from the database, whatever its number of decimals."""
    text = str(text).replace("Z", "+00:00").replace(" ", "T")
    head, dot, rest = text.partition(".")
    if dot:
        cut = next((i for i, c in enumerate(rest) if not c.isdigit()), len(rest))
        text = head + "." + rest[:cut][:6].ljust(6, "0") + (rest[cut:] or "+00:00")
    at = datetime.datetime.fromisoformat(text)
    return at if at.tzinfo else at.replace(tzinfo=UTC)


def local(now, tz):
    try:
        return now.astimezone(zoneinfo.ZoneInfo(tz or "UTC"))
    except (zoneinfo.ZoneInfoNotFoundError, ValueError, OSError):
        return now


def miles_here(tz):
    """Who never chose: miles in Britain and the United States, the app's own rule."""
    return (tz or "").startswith(MILES)


def quiet(now, tz):
    h = local(now, tz).hour
    return h >= QUIET_FROM or h < QUIET_TO


def left_today(sent_at, now, tz):
    today = local(now, tz).date()
    return DAY_CAP - sum(1 for s in sent_at or [] if local(when(s), tz).date() == today)


def since(rows, at, now, tz, field="created_at"):
    """The rows after `at`, or none when this kind already went today: `at` is
    the last time this kind was told, or when the phone was registered."""
    return [r for r in rows if when(r[field]) > when(at)]


# NOTHING THEY KNOW ALREADY. Three times in two days a message told somebody what they knew (a photo from
# before they saved the tree, a post from before they followed, a follower seen in Activity). So every kind
# says here how they could know already and what stops it; a new kind without a line fails the tests.
KNOWN_ALREADY = {
    "tree": "told once per tree (told_trees); live before the phone was registered is not news",
    "reactions": "hearts seen in Activity (unseen); notes are not in Activity, so not known to be seen",
    "followers": "seen in Activity (unseen)",
    "following": "shared before they followed (gather); seen in the Feed is NOT known, we keep no moment for it",
    "saved": "older than the save (gather); seen on the tree's page is NOT known",
    "nearby": "saved, added, visited or told before (push_trees.pick, skip)",
}


def pair(rows):
    """The two people behind the rows, by name, when both are public and there are no others."""
    who = {r.get("who_id"): r["who"] for r in rows}
    names_ = list(who.values())
    return {"who": names_[0], "who2": names_[1], "n": 1} if len(who) == 2 and all(names_) else None


def unseen(rows, s):
    """Without what stood in Activity when they last opened it: hearts and
    followers, the two that list shows (supabase/follow-activity.sql). Hidde,
    2026-12-28: a follower he had seen in the app the evening before."""
    at = s.get("activity_seen_at")
    return [r for r in rows if not at or when(r["created_at"]) > when(at)]


def plan(s, tz, now, trees, likes, notes, followers, posts, told_today=(), saved=()):
    """What this account is told now: [(kind, key, args, title, link, claim)],
    most important first, inside the caps. Pure, so it is tested without a server.

    trees: [{sighting_id, tree_id, tree_name, url}] live trees they added.
    likes/notes/posts: [{who, tree_id, tree_name, url, created_at}], who None
    for a private profile. followers: [{who, created_at}].
    told_today: the bundled kinds that went out already today.
    saved: new photographs of saved trees, as likes, "followed" when by somebody
    they follow (that switch already tells them). Trees nearby are turn() in push_trees.py."""
    if quiet(now, tz):
        return []
    room = left_today(s.get("sent_at"), now, tz)
    if room <= 0:
        return []
    stamp = now.isoformat()
    out = []

    told = {str(x).lower() for x in s.get("told_trees") or []}
    fresh = [t for t in trees if str(t["sighting_id"]).lower() not in told]
    if s.get("tree_live", True) and fresh:
        claim = {"told_trees": sorted(told | {str(t["sighting_id"]).lower() for t in fresh})}
        if len(fresh) == 1:
            out.append(("tree", "tree", {}, fresh[0], fresh[0]["url"], claim))
        else:
            out.append(("tree", "trees", {"n": len(fresh)}, fresh[:3], fresh[0]["url"], claim))

    if s.get("reactions", True) and "reactions" not in told_today:
        l, n = unseen(since(likes, s["reactions_at"], now, tz), s), since(notes, s["reactions_at"], now, tz)
        people = len({r.get("who_id") for r in l})
        claim = {"reactions_at": stamp}
        # One person's news carries the name, as with shared photos (Hidde, 2026-12-29). Notes say
        # more than hearts: the same person's hearts stand in Activity.
        writers = {r.get("who_id") for r in n}
        if len(writers) == 1 and writers >= {r.get("who_id") for r in l}:
            key, args = ("note", {}) if len(n) == 1 else ("note_many", {"n": len(n)})
            out.append(("reactions", key, {"who": n[0]["who"]} | args, n[0], n[0]["url"], claim))
        elif l and n:
            out.append(("reactions", "mixed", {}, None, "/activity", claim))
        elif n:
            out.append(("reactions", "notes", {"n": len(n)}, None, n[0]["url"], claim))
        elif people == 1:
            same = len({r["tree_id"] for r in l}) == 1
            key, args = ("like", {}) if len(l) == 1 else ("like_many", {"n": len(l)})
            out.append(("reactions", key, {"who": l[0]["who"]} | args, l[0] if same else None, "/activity", claim))
        elif pair(l):
            out.append(("reactions", "like_two", pair(l), None, "/activity", claim))
        elif l:
            known = next((r["who"] for r in reversed(l) if r["who"]), None) if people > 2 else None
            out.append(("reactions", "like_more", {"who": known, "n": people - 1}, None, "/activity", claim) if known else
                       ("reactions", "likes", {"n": people}, None, "/activity", claim))

    if s.get("followers", True) and "followers" not in told_today:
        f = unseen(since(followers, s["followers_at"], now, tz), s)
        claim = {"followers_at": stamp}
        if len(f) == 1:
            out.append(("followers", "follower", {"who": f[0]["who"]}, None, "/activity", claim))
        elif pair(f):
            out.append(("followers", "follower_two", pair(f), None, "/activity", claim))
        elif f:
            known = next((r["who"] for r in reversed(f) if r["who"]), None) if len(f) > 2 else None
            out.append(("followers", "follower_more", {"who": known, "n": len(f) - 1}, None, "/activity", claim) if known else
                       ("followers", "followers", {"n": len(f)}, None, "/activity", claim))

    if s.get("following", True) and "following" not in told_today:
        p = since(posts, s["following_at"], now, tz)
        claim = {"following_at": stamp}
        if len(p) == 1:
            out.append(("following", "post", {"who": p[0]["who"]}, p[0], p[0]["url"], claim))
        elif p:
            # All by one person: say who (Hidde, 2026-12-29, on "2 new photos from people you follow" for one).
            one, trees_ = len({r.get("who_id") for r in p}) == 1, {r["tree_id"] for r in p}
            link = p[-1]["url"] if len(trees_) == 1 else "/visitors"
            out.append(("following", "posts_one", {"who": p[-1]["who"], "n": len(p)}, p[-3:], link, claim) if one else
                       ("following", "posts", {"n": len(p)}, p[-3:], link, claim))

    if s.get("saved_photo", True) and "saved" not in told_today:
        p = [r for r in since(saved, s["saved_at"], now, tz)
             if not (r.get("followed") and s.get("following", True))]
        claim = {"saved_at": stamp}
        ids = {r["tree_id"] for r in p}
        if p and len(ids) == 1 and len({r.get("who_id") for r in p}) == 1:
            out.append(("saved", "saw", {"who": p[0]["who"]}, p[0], p[0]["url"], claim))
        elif p:
            out.append(("saved", "saws", {"n": len(p)}, p[-3:], p[0]["url"] if len(ids) == 1 else "/visitors", claim))

    return out[:room]


def told_kinds(s, now, tz):
    """The bundled kinds told today. reactions_at and its sisters move when
    that kind is sent AND when a phone is registered, so a stamp counts as a
    send only when sent_at holds the same moment."""
    today = local(now, tz).date()
    sends = {when(x) for x in s.get("sent_at") or []}
    return {k for k in ("reactions", "followers", "following", "saved")
            if when(s[k + "_at"]) in sends and local(when(s[k + "_at"]), tz).date() == today}


def titles():
    """{tree_id: {lang: name}} where we have a translated title."""
    try:
        with open(os.path.join(ROOT, "data", "tree-titles.json"), encoding="utf-8") as fh:
            doc = json.load(fh)
    except (OSError, ValueError):
        return {}
    return doc.get("titles", doc) if isinstance(doc, dict) else {}


def cut(text):
    """A note's first words on one line, ended at a word."""
    text = " ".join(str(text).split())
    if len(text) <= BODY_MAX:
        return text
    head = text[:BODY_MAX]
    return (head.rsplit(" ", 1)[0] if " " in head[BODY_MAX // 2:] else head).rstrip(" ,.;:") + "…"


def message(item, lang, names, miles=False, form=""):
    """{title, body, link, kind, image, what, tree, lang} for one phone, in its
    language. The last three come back with a tap, so push_report.py can say
    which message was opened."""
    kind, key, args, tree, link, _ = item
    short = (lang or "en").replace("_", "-").split("-")[0].lower()
    tag = {"what": key, "tree": args.get("id") if kind == "nearby" else None, "lang": short if short in TEXT else "en",
           "form": form if kind == "nearby" and short == "en" else ""}
    if kind == "nearby":
        words_ = push_trees.title_and_body(args, lang, names, miles=miles, form=form or "ask")
        if not words_:
            return None
        title, body = words_
        t = push_trees.trees().get(args["id"])
        # A count opens the map of the place, not one tree's card ("37 remarkable trees around Bristol").
        many = args.get("kind") in ("around", "week") or args.get("kind") == "peak" and (args.get("count") or 0) > 1
        return {"title": title, "body": body, "kind": kind, "link": (t["link"].split("#")[0] if many else t["link"]) if t else "/add",
                "image": t["image"] if t else None} | tag
    # What happened is always the title, never our app's name (Hidde, 2026-12-17).
    # Under it: the note's own first words, else the tree or trees it is about.
    trees = tree if isinstance(tree, list) else [tree] if tree else []
    said = trees[0].get("said") if trees else None
    known_as = [((names.get(t.get("tree_id")) or {}).get(short)) or t.get("tree_name") for t in trees]
    body = cut(said) if said else ", ".join(dict.fromkeys(n for n in known_as if n))
    if key in ("saw", "post") and body:  # it may stand anywhere in the world: say where
        place = (push_trees.trees().get(trees[0].get("tree_id")) or {}).get("place", "").split(",")[0]
        if place and not push_trees.says(body, place):
            body += ", " + place
    if key == "posts_one":  # one tree: its name and place; several in one place: the place, not two long names
        at = {(push_trees.trees().get(t.get("tree_id")) or {}).get("place", "").split(",")[0] for t in trees}
        place = at.pop() if len(at) == 1 else ""
        if place and len({t.get("tree_id") for t in trees}) > 1:
            body = place
        elif place and not push_trees.says(body, place):
            body += ", " + place
    title = words(lang, key, **args).rstrip(".。")
    # A long name pushes "liked" off the line: then the count alone. Only "your photos" may fall off.
    if key in COUNTED and width(title, tag["lang"]) > push_trees.TITLE_MAX.get(tag["lang"], 38) + (0 if tag["lang"] in ("ja", "ko") else 12):
        title = words(lang, COUNTED[key], n=args["n"] + 1).rstrip(".。")
    return {"title": title, "body": body,
            # Several new trees: Activity lists them, in an app that knows "list" (2026-12-29).
            # Older ones read "link" and open the first; their Activity has no trees.
            "link": link or "/activity", "list": "/activity" if key == "trees" else None, "kind": kind, "image": None} | tag


# --- the database -----------------------------------------------------------

def _req(path, method="GET", body=None, prefer=None):
    import supa_page
    if supa_page.wants_paging(path, method):
        return supa_page.read_all(lambda p: _req(p, method, body, prefer), path)
    key = os.environ["SUPABASE_SERVICE_KEY"]
    headers = {"apikey": key, "Authorization": "Bearer " + key, "Content-Type": "application/json"}
    if prefer:
        headers["Prefer"] = prefer
    req = urllib.request.Request(SUPA + path, method=method, headers=headers,
                                 data=json.dumps(body).encode() if body is not None else None)
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
    return json.loads(raw) if raw else None


def _in(path, column, ids, step=80):
    """path filtered on column in ids, a batch of ids at a time."""
    ids, out = sorted({str(i) for i in ids if i}), []
    for i in range(0, len(ids), step):
        part = ",".join('"%s"' % x for x in ids[i:i + step])
        out += _req("%s&%s=in.(%s)" % (path, column, urllib.parse.quote(part, safe=','))) or []
    return out


def gather(users, oldest):
    """Everything plan() and turn() need, per account. oldest: the earliest stamp,
    so the reads stay small."""
    at = urllib.parse.quote(oldest)
    mine = _in("/rest/v1/sightings?select=id,user_id,tree_id,added&status=eq.published&order=id", "user_id", users)
    by_sighting = {str(r["id"]).lower(): r for r in mine}
    live = {str(r["sighting_id"]).lower(): r for r in
            _in("/rest/v1/feed?select=sighting_id,tree_id,tree_name,url&hidden=is.false&order=key",
                "sighting_id", by_sighting)}
    # One account per tree they added: a note there is theirs to hear about.
    added = {}
    for r in mine:
        if r.get("added") and r.get("tree_id"):
            added.setdefault(r["tree_id"], set()).add(r["user_id"])
    shown = {r["tree_id"]: r for r in _in("/rest/v1/feed_trees?select=tree_id,tree_name,url&order=tree_id",
                                          "tree_id", {r["tree_id"] for r in mine if r.get("tree_id")})}
    likes = _in(f"/rest/v1/photo_likes?select=photo_id,user_id,created_at&created_at=gt.{at}&order=created_at",
                "photo_id", by_sighting)
    notes = _in(f"/rest/v1/tree_notes?select=tree_id,user_id,body,created_at&hidden=is.false&created_at=gt.{at}&order=created_at",
                "tree_id", added)
    follows_me = _in(f"/rest/v1/follows?select=follower,followee,created_at&created_at=gt.{at}&order=created_at",
                     "followee", users)
    i_follow = _in("/rest/v1/follows?select=follower,followee,created_at&order=follower,followee", "follower", users)
    posts = _in(f"/rest/v1/feed?select=tree_id,tree_name,url,user_id,added_at&hidden=is.false&added_at=gt.{at}&order=added_at",
                "user_id", {r["followee"] for r in i_follow})
    # Their saved trees: a new photograph of one.
    saves = _in("/rest/v1/saves?select=user_id,tree_id,created_at&order=user_id,tree_id", "user_id", users)
    shots = _in(f"/rest/v1/feed?select=tree_id,tree_name,url,user_id,added_at&kind=eq.photo&hidden=is.false&added_at=gt.{at}&order=added_at",
                "tree_id", {r["tree_id"] for r in saves})
    blocks = {(r["blocker"], r["blocked"]) for r in
              _in("/rest/v1/blocks?select=blocker,blocked&order=blocker,blocked", "blocker", users)}
    people = {r["user_id"]: r["display_name"] for r in _in(
        "/rest/v1/profiles?select=user_id,display_name&public=is.true&order=user_id", "user_id",
        {r["user_id"] for r in likes + notes + posts + shots} | {r["follower"] for r in follows_me})}

    got = {u: {"trees": [], "likes": [], "notes": [], "followers": [], "posts": [],
               "saved": [], "kept": [], "own": [], "been": []} for u in users}

    def heard(u, other):
        return u != other and (u, other) not in blocks

    for sid, r in by_sighting.items():
        if r.get("added") and sid in live:
            got[r["user_id"]]["trees"].append(live[sid] | {"sighting_id": sid})
    for r in likes:
        own = by_sighting.get(str(r["photo_id"]).lower())
        if own and heard(own["user_id"], r["user_id"]):
            t = shown.get(own.get("tree_id")) or {"tree_id": own.get("tree_id"), "tree_name": "", "url": "/activity"}
            got[own["user_id"]]["likes"].append(t | {"who": people.get(r["user_id"]), "who_id": r["user_id"],
                                                     "created_at": r["created_at"]})
    for r in notes:
        for u in added.get(r["tree_id"], ()):
            t = shown.get(r["tree_id"])
            if t and heard(u, r["user_id"]):
                got[u]["notes"].append(t | {"who": people.get(r["user_id"]), "who_id": r["user_id"], "said": r["body"], "created_at": r["created_at"]})
    for r in follows_me:
        if heard(r["followee"], r["follower"]):
            got[r["followee"]]["followers"].append({"who": people.get(r["follower"]), "who_id": r["follower"], "created_at": r["created_at"]})
    following = {}
    for r in i_follow:
        following.setdefault(r["followee"], []).append((r["follower"], r["created_at"]))
    for r in posts:
        # A private profile's photographs are not announced to anybody.
        if r["user_id"] not in people:
            continue
        for u, from_ in following.get(r["user_id"], ()):
            # Shared before they followed: no news to them, as with a saved tree.
            if heard(u, r["user_id"]) and when(r["added_at"]) > when(from_):
                got[u]["posts"].append({"tree_id": r["tree_id"], "tree_name": r["tree_name"], "url": r["url"],
                                        "who": people[r["user_id"]], "who_id": r["user_id"], "created_at": r["added_at"]})
    mine_to_follow = {(r["follower"], r["followee"]) for r in i_follow}
    keepers = {}
    for r in saves:
        keepers.setdefault(r["tree_id"], []).append((r["user_id"], r["created_at"]))
        got[r["user_id"]]["kept"].append(r["tree_id"])
    for r in shots:
        for u, kept_at in keepers.get(r["tree_id"], ()):
            # What was on the page when they saved it is no news to them (2026-12-27).
            if heard(u, r["user_id"]) and when(r["added_at"]) > when(kept_at):
                got[u]["saved"].append({"tree_id": r["tree_id"], "tree_name": r["tree_name"], "url": r["url"],
                                        "who": people.get(r["user_id"]), "who_id": r["user_id"],
                                        "followed": r["user_id"] in people and (u, r["user_id"]) in mine_to_follow,
                                        "created_at": r["added_at"]})
    for r in mine:
        if r.get("tree_id"):
            got[r["user_id"]]["own"].append(r["tree_id"])
    # A tree they ticked off is no suggestion (2026-12-28: 17 such trees at 4 of 43 accounts, none sent yet).
    for r in _in("/rest/v1/visited?select=user_id,tree_id&order=user_id,tree_id", "user_id", users):
        got[r["user_id"]]["been"].append(r["tree_id"])
    return got


def just_added(now):
    """{tree_id: when} for what joined the map lately."""
    at = urllib.parse.quote((now - push_trees.NEW_FOR).isoformat())
    return {r["tree_id"]: when(r["added_at"]) for r in
            _req(f"/rest/v1/feed_trees?select=tree_id,added_at&added_at=gt.{at}&order=tree_id") or []}


def town(at, within=15):
    """The town somebody around a rough place would name, or None: "Add the first tree in Jackson" (Hidde, 2026-12-22).
    From the search's own list (GeoNames, supabase/search-places.sql). The place is rounded to ten kilometres,
    so size counts against distance: Kurashiki and not the larger Okayama 15 km on, Jackson and not the
    village beside it (120 towns on the live list, 2026-12-22). Kept nowhere."""
    if not at:
        return None
    lat, lng = float(at[0]), float(at[1])
    wide = within / 111.2 / max(0.2, math.cos(math.radians(lat)))
    try:
        rows = _req("/rest/v1/places?select=name,lat,lng,pop,code&kind=eq.t&lat=gte.%.3f&lat=lte.%.3f&lng=gte.%.3f&lng=lte.%.3f&pop=gte.1000&order=pop.desc&limit=40"
                    % (lat - within / 111.2, lat + within / 111.2, lng - wide, lng + wide))
    except (urllib.error.URLError, OSError):  # no name, then: the question stands without it
        return None
    pull = lambda r: r["pop"] / (1 + (push_trees.km((lat, lng), (r["lat"], r["lng"])) / 4) ** 3)
    if not rows:
        return None
    best = max(rows, key=pull)
    if best.get("code") == "NZ":  # there a macron is how it is written
        return best["name"]
    # The list's transliteration marks nobody writes: "P\u016bval\u016br" is Puvalur (judge, 2026-12-22).
    return unicodedata.normalize("NFC", "".join(c for c in unicodedata.normalize("NFD", best["name"]) if c not in "\u0304\u0323\u0331"))


def held_out(user):
    """The same one in ten, every run; push_state (supabase/push.sql) tells the app the same."""
    return int(hashlib.md5(("trees nearby " + user).encode()).hexdigest()[:7], 16) % HOLDOUT == 0


# --- Apple and Firebase -----------------------------------------------------

def _b64(raw):
    return base64.urlsafe_b64encode(raw if isinstance(raw, bytes) else json.dumps(raw).encode()).rstrip(b"=").decode()


def apns_jwt(pem, key_id, now=None):
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import ec, utils
    head = _b64({"alg": "ES256", "kid": key_id}) + "." + _b64({"iss": APNS_TEAM, "iat": int(now or time.time())})
    key = serialization.load_pem_private_key(pem.encode(), None)
    r, s = utils.decode_dss_signature(key.sign(head.encode(), ec.ECDSA(hashes.SHA256())))
    return head + "." + _b64(r.to_bytes(32, "big") + s.to_bytes(32, "big"))


def apns_body(m):
    alert = {"title": m["title"]}
    if m["body"]:
        alert["body"] = m["body"]
    aps = {"alert": alert, "sound": "default", "thread-id": m["kind"]}
    if m.get("image"):  # wakes our extension (ios/.../PushPhoto), which fetches it
        aps["mutable-content"] = 1
    return {"aps": aps} | {k: m[k] for k in EXTRA if m.get(k)}


def apns_send(token, m, jwt, run=subprocess.run):
    """"ok", "gone" (this phone no longer takes our notifications) or "error".
    curl, because Apple speaks HTTP/2 only and Python's own library does not.
    The token and the key go in through a config on stdin, never as arguments."""
    for host in APNS_HOSTS:
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
            json.dump(apns_body(m), fh)
        try:
            config = "\n".join([
                f'url = "https://{host}/3/device/{token}"', f'header = "authorization: bearer {jwt}"',
                f'header = "apns-topic: {APNS_TOPIC}"', 'header = "apns-push-type: alert"',
                'header = "apns-priority: 10"', f'header = "apns-expiration: {int(time.time()) + 6 * 3600}"',
                f'data-binary = "@{fh.name}"'])
            r = run(["curl", "-sS", "--http2", "-m", "20", "-w", "\n%{http_code}", "-K", "-"],
                    input=config, capture_output=True, text=True)
        finally:
            os.unlink(fh.name)
        answer, _, code = r.stdout.rpartition("\n")
        if code == "200":
            return "ok"
        if code == "410" or "Unregistered" in answer:
            return "gone"
        if "BadDeviceToken" not in answer:
            return "error"
    return "gone"


def fcm_body(token, m):
    """DATA ONLY: the app draws it itself (PushService.kt), so it lands in the
    right channel with our icon whether the app is open or closed."""
    return {"message": {"token": token, "data": {k: m[k] for k in ("title", "body") + EXTRA if m.get(k)},
                        "android": {"priority": "HIGH", "ttl": "21600s"}}}


def fcm_send(token, m, access, project):
    req = urllib.request.Request(
        f"https://fcm.googleapis.com/v1/projects/{project}/messages:send", method="POST",
        data=json.dumps(fcm_body(token, m)).encode(),
        headers={"Authorization": "Bearer " + access, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=20):
            return "ok"
    except urllib.error.HTTPError as e:
        return "gone" if e.code == 404 or "UNREGISTERED" in e.read().decode("utf-8", "replace") else "error"
    except OSError:
        return "error"


def senders():
    out = {}
    if os.environ.get("APNS_KEY") and os.environ.get("APNS_KEY_ID"):
        jwt = apns_jwt(os.environ["APNS_KEY"], os.environ["APNS_KEY_ID"])
        out["ios"] = lambda t, m: apns_send(t, m, jwt)
    # An hour's pass from Google, asked by push-send.yml without a key file: our
    # organisation forbids those (2026-12-22).
    if os.environ.get("FCM_ACCESS_TOKEN"):
        access = os.environ["FCM_ACCESS_TOKEN"]
        out["android"] = lambda t, m: fcm_send(t, m, access, FCM_PROJECT)
    return out


def switched_on():
    """The one switch stops the question in the apps AND every send, within a quarter of an hour."""
    with open(os.path.join(ROOT, "data", "app-switches.json"), encoding="utf-8") as fh:
        return json.load(fh).get("push") is True


def tree_langs():
    """Phone languages that hear about trees (Hidde, 2026-12-21: "in eerste instantie alleen engels ...
    dan pas vertalen"). Another language hears nothing about trees, not an English message. A switch,
    "push_trees_langs" in data/app-switches.json, so a language joins without a new version of the code."""
    with open(os.path.join(ROOT, "data", "app-switches.json"), encoding="utf-8") as fh:
        return set(json.load(fh).get("push_trees_langs") or ["en"])


def people_lang(lang):
    """The language of a message about people: the phone's own if it is in "push_langs"
    (data/app-switches.json), else English (Hidde, 2026-12-23: "engels dan"). The words are
    ready in all eight; a language joins by adding it to the switch."""
    with open(os.path.join(ROOT, "data", "app-switches.json"), encoding="utf-8") as fh:
        langs = json.load(fh).get("push_langs") or ["en"]
    return lang if push_trees.short(lang) in langs else "en"


def trees_share():
    """How many accounts in a hundred hear about trees, apart from the messages about people (Hidde, 2026-12-22:
    "de standaard social berichten voor iedereen live zetten maar mss deze boom dingen eerst testen")."""
    with open(os.path.join(ROOT, "data", "app-switches.json"), encoding="utf-8") as fh:
        return json.load(fh).get("push_trees_share") or 0


def is_ours(user):
    with open(os.path.join(ROOT, "data", "our-accounts.json"), encoding="utf-8") as fh:
        return hashlib.sha1(user.encode()).hexdigest() in {a["sha1"] for a in json.load(fh)["accounts"]}


def hears_trees(user, share):
    """The same number an account has in push_state (supabase/push.sql): ours always, and raising it only adds."""
    if share >= 100:
        return True
    if is_ours(user):
        return True
    return int(hashlib.md5(("push share " + user).encode()).hexdigest()[:7], 16) % 100 < share


def test(ref, count=4, gap=15):
    """Hidde, 2026-12-23: "wil je nog wat random push messages naar me sturen". Real
    delivery, made-up news (push_phone.py), to one account of data/our-accounts.json.
    Nothing is claimed or counted, so the real rhythm does not move."""
    import ours
    import people
    import push_phone
    if ref not in ours.refs():
        print("push_send: a test goes to our own accounts only")
        return 1
    rows = _req("/rest/v1/push_tokens?select=token,user_id,platform&order=updated_at.desc") or []
    by = senders()
    to = [r for r in rows if people.ref(r["user_id"]) == ref and r["platform"] in by]
    near = push_phone.series((52.2, 5.3), datetime.datetime.now(UTC), 4)
    news = random.sample(push_phone.personal(), 2) + random.sample(near, min(2, len(near)))
    random.shuffle(news)
    said = []
    for i, m in enumerate(news[:count] if to else []):
        if i:
            time.sleep(gap)
        said += [by[r["platform"]](r["token"], m) for r in to]
    print("push_send: test, %d phone(s), answers: %s" % (len(to), ", ".join(said) or "none"))
    return 0 if said and all(a == "ok" for a in said) else 1


def main(argv):
    if "--test" in argv:
        return test(argv[argv.index("--test") + 1])
    really = "--send" in argv
    if really and not switched_on():
        print('push_send: "push" is off in data/app-switches.json, nothing sent')
        return 0
    if not os.environ.get("SUPABASE_SERVICE_KEY"):
        print("push_send: no SUPABASE_SERVICE_KEY, nothing read")
        return 0
    try:
        tokens = _req("/rest/v1/push_tokens?select=token,user_id,platform,lang,tz,updated_at&order=updated_at.desc") or []
    except urllib.error.HTTPError as e:
        if e.code == 404:
            print("push_send: the table is not there yet (supabase/push.sql)")
            return 0
        raise
    by = senders() if really else {}
    phones = {}
    for t in tokens:
        if not really or t["platform"] in by:
            phones.setdefault(t["user_id"], []).append(t)
    if not phones:
        print("push_send: no phone to tell")
        return 0
    settings = {s["user_id"]: s for s in _in("/rest/v1/push_settings?select=*&order=user_id", "user_id", phones)}
    now = datetime.datetime.now(UTC)
    # The newest phone's clock is the person's clock.
    awake = [u for u in phones if u in settings and not quiet(now, phones[u][0]["tz"])
             and left_today(settings[u].get("sent_at"), now, phones[u][0]["tz"]) > 0]
    if not awake:
        print(f"push_send: {len(phones)} account(s), all asleep or at today's cap")
        return 0
    oldest = min(settings[u][k] for u in awake for k in ("reactions_at", "followers_at", "following_at", "saved_at"))
    # A phone hands over its code every time the app opens: the last visit, with nothing extra kept.
    seen = {u: max((p["updated_at"] for p in phones[u]), key=when) for u in awake}
    got, names = gather(awake, oldest), titles()
    world = {"trees": push_trees.trees(), "new": just_added(now), "opens": push_trees.popular()}
    for r in _in("/rest/v1/profiles?select=user_id,activity_seen_at&activity_seen_at=not.is.null&order=user_id", "user_id", awake):
        settings[r["user_id"]]["activity_seen_at"] = r["activity_seen_at"]
    miles = {r["user_id"]: r["units"] == "mi" for r in _in(
        "/rest/v1/profiles?select=user_id,units&units=not.is.null&order=user_id", "user_id", awake)}
    count, gone, failed, went = {}, 0, 0, {}
    langs, share = tree_langs(), trees_share()
    learned = push_learn.flags()  # the brake and the share of each form (push_learn.py)
    braked, ask = bool(learned.get("brake")), push_learn.form_share(learned)
    if braked:
        print("push_send: tree messages are braked (push_learn.py), only Hidde lifts it")
    broken = 0

    def one(u):
        nonlocal gone, failed
        s, tz, g = settings[u], phones[u][0]["tz"], got[u]
        items = plan(s, tz, now, g["trees"], g["likes"], g["notes"], g["followers"], g["posts"],
                     told_kinds(s, now, tz), g["saved"])
        # Their own news first: a tree waits a week for it (push_trees.turn).
        hears = [p for p in phones[u] if push_trees.short(p["lang"]) in langs]  # phones told about trees
        if not items and not held_out(u) and hears and not braked and hears_trees(u, share):
            place = (s["place_lat"], s["place_lng"]) if s.get("place_lat") is not None else None
            tree, note = push_trees.turn(s, now, seen[u], {"place": place, "saved": g["kept"], "own": g["own"], "been": g["been"], "tz": tz}, world, when,
                                          say=lambda got: message(("nearby", got["kind"], got, None, None, None), hears[0]["lang"], names))
            if tree:
                if tree["kind"] in ("ask", "first") and tree.get("bare"):
                    tree["town"] = town(place)
                items = [("nearby", tree["kind"], tree, None, None, note)]
            elif note and really:
                _req(f"/rest/v1/push_settings?user_id=eq.{u}", "PATCH", note, "return=minimal")
        if not items:
            return
        if really:
            # sent_at carries the claims' own stamp, which is how told_kinds()
            # tells a send from a registration.
            claim = {"sent_at": (list(s.get("sent_at") or []) + [now.isoformat()] * len(items))[-DAY_CAP * 2:]}
            for it in items:
                claim.update(it[5])
            _req(f"/rest/v1/push_settings?user_id=eq.{u}", "PATCH", claim, "return=minimal")
        own = is_ours(u)  # push_report.py leaves our own taps out, so our own sends too
        for it in items:
            count[it[0]] = count.get(it[0], 0) + 1
            # Drawn by chance per message, never per tree or kind, or the tree is measured and not the form.
            form = ("ask" if random.random() < ask else "plain") if it[0] == "nearby" else ""
            for p in (hears if it[0] == "nearby" else phones[u]) if really else ():
                m = message(it, p["lang"] if it[0] == "nearby" else people_lang(p["lang"]), names, miles.get(u, miles_here(p["tz"])), form)
                if not m:  # a tree without words in this language
                    continue
                answer = by[p["platform"]](p["token"], m)
                if answer == "ok" and not own:
                    row = (m["kind"], m["what"], m["lang"], p["platform"], m["tree"], m["form"])
                    went[row] = went.get(row, 0) + 1
                elif answer == "gone":
                    gone += 1
                    _req("/rest/v1/push_tokens?token=eq." + urllib.parse.quote(p["token"], safe=""), "DELETE")
                elif answer == "error":
                    failed += 1

    for u in awake:
        try:  # one account that trips never keeps the others waiting
            one(u)
        except Exception as e:  # the kind of fault only: this log is public
            broken += 1
            print("push_send: one account skipped, %s" % type(e).__name__)
    if went:  # how many of each, never to whom
        _req("/rest/v1/push_sent", "POST", [dict(zip(("kind", "what", "lang", "platform", "tree_id", "form", "n"), k + (n,)))
                                            for k, n in went.items()], "return=minimal")
    print("push_send: %s %s; %d phone(s) gone, %d failed" % (
        "sent" if really else "would send",
        ", ".join(f"{n} {k}" for k, n in sorted(count.items())) or "nothing", gone, failed))
    # Every send refused is a broken key, and a red run is how anybody learns.
    return 1 if broken or failed and failed >= sum(count.values()) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
