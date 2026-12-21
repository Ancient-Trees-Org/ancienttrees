# Copyright claims: the playbook

Hidde, 2026-12-06, after a warning from a former story-platform founder: agencies (Permission Machine / Visual Rights Group, Copytrack, PicRights, Pixsy) scan the web for photographs, wait instead of asking for removal, and send a bill. "Je verschuilen achter UGC werkt niet." Research and the benchmark: data/research/photo-rights-benchmark-2026-12-06.md. Not legal advice; for a real court case, a lawyer.

## How a notice reaches us

- The footer of every page links "Copyright" to /contribute?kind=copyright: no account, the fields of DSA art. 16 (which photograph, why it is theirs, name, email, a good-faith statement). It arrives as a privacy-kind submission whose text starts "Copyright notice"; reader_poll.py wakes the reader judge for it.
- A notice by mail (info@) counts the same. The session that reads it runs the same steps, with `mail` as the submission id.
- A letter from an agency is a notice too: take the photograph down first (below), then answer the letter (further below).

## Within a day: the photograph comes off

`python3 scripts/copyright_claims.py --open`, then `--take-down <submission id> <photo url>` for every photograph the notice can mean. It takes it off every tree, deletes our copies, and for a reader's photograph its public shared copy and Feed post. Commit, push, dispatch a deploy. Never argue first: a host that removes on notice keeps its protection; one that debates while the photograph stays up loses it. If we posted it on Instagram, Hidde deletes that post. `reader_backlog.py` makes a notice red after 24 hours.

## The mail to the sender

Standard, from info@, in drafts/copyright-<claim id>.md for Hidde to send:

> Thank you for telling us. We took the photograph off ancienttrees.app today: [page link]. We are now looking at where it came from. If it was sent to us by a visitor, we will ask them about it, and we write to you again once we have decided, within two weeks. If it turns out to be yours, it stays off, and the person who sent it can no longer add photographs if it happens again.
>
> Ancient Trees

## Deciding (a session, with Hidde)

- **A reader's photograph**: ask the reader (one friendly mail: "someone says this photo is theirs; did you take it?"). An original file with its own camera data, or a convincing answer, against the claimant's proof (the original, a link where they published it earlier). Then `--decide <claim id> upheld|rejected "why"`. Upheld twice on one account and its photographs no longer go on the site (data/photos-withheld.json, by itself).
- **A Commons, Flickr or iNaturalist photograph**: check that our credit matches the licence exactly (name, licence with its version, link to the source and the deed on the website). If the claimant is the photographer and our credit was complete, the licence covered us: `rejected`, restore with `--restore`, and say so. If the uploader was not the photographer (licence laundering), `upheld` and it stays off.
- **A gift (mail, a society, a park)**: the `permission` record shows who said yes. If the giver was not the maker, `upheld`, and tell the giver.
- Tell the sender what was decided, and on what (DSA art. 16: a reasoned decision).

## A letter that asks for money

1. Never ignore it, never pay it as sent (Dutch courts awarded ignoring costs to the claimant in ECLI:NL:RBAMS:2020:1721).
2. Take the photograph down the same day (above).
3. Ask, in writing, for: proof that the claimant made the photograph or holds the rights to it, and proof of the agency's mandate. ANP lost a run of cases in 2025 and 2026 on exactly this (ECLI:NL:RBGEL:2026:1937, RBOBR:2025:8151, RBMNE:2021:6042), and left its agency in April 2026.
4. If the proof holds and the photograph was ours to answer for: offer the photographer's normal licence fee for the time it was up, with the missing-credit surcharge only if the credit was missing. A Dutch kantonrechter awarded €180 of €372 for one photo on a small site (RBAMS:2020:1721); price lists out of proportion are set aside. Waiting a long time without asking for removal has been called an abuse of rights (Ghent, 2021, against Permission Machine).
5. If it was a reader's upload: the terms make the sender answer for the claim. Say so to the agency, and that we removed it at once on knowing.
6. Log it in data/copyright-claims.json (`--decide`) and LOG.md, never the claimant's name.

## What keeps the risk small before anything arrives

- A reader's photograph that may not be theirs (a watermark, text or a name over it, another app or site round it, stock polish, found online) is asked about, never published on a guess; a screenshot of the reader's own album is cut to the photograph and goes up (Hidde, 2026-12-21) (BRIEF_READER_JUDGE.md "A photograph that may not be theirs").
- Instagram takes only a reader's photograph with a GPS fix from the phone or the photo: our own post is outside any hosting protection.
- A given photograph records the yes, and since 2026-12-07 who took it (`permission.maker`; qa `check_a_given_photo_records_the_yes()`). A society gives only what its photographer let it give.
- CC BY 2.0 and 3.0 photographs (about 450) have no 30-day cure period: their credit must stay complete. The website links name, source and licence deed (since 2026-11-10).
