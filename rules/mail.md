# Rules: mail

What holds today, for every mail we send or read. Which mail to write and to whom: OUTREACH_STRATEGY.md, BRIEF_PRESS.md, rules/runs.md rung 4. How it reads: the reply-mail skill and drafts/HIS_VOICE.md. The text this replaces: archive/rules-before-2026-12-28/.

## Who says yes

- **No mail goes out as Hidde without his yes to that text.** Drafts only. Automated mails are signed Ancient Trees; the three ambassador mails end "Hidde / Ancient Trees".
- General feedback is Hidde's to read: a run never answers it, and a reply goes only from a session on his yes (rules/readers.md).
- A batch waiting for his word carries `"status": "on_hold"` in its file, never only in words, because a run sends whatever says `approved_by_hidde`.
- **Never call a draft waiting, or ask whether it went, without `python3 scripts/sent_drafts.py`.** It reads the send log and his Sent folder.

## Before any mail

- **One week's rest per address, across every route.** Check data/outreach-sent.json first. scripts/mailer.py refuses an address mailed in the last 7 days unless it is a reply in their thread or carries a `recent_ok` reason; every sending script logs there, through scripts/send_log.py only.
- **Never tell somebody what they already know** (rules/building.md).
- **Every link of ours opens, or the mail does not go.** Take a tree's address from `scripts/press_links.py --link <tree id>`; `--waiting` checks the waiting lists. qa `check_a_mail_link_opens()`.
- No App Store link in any mail to a reader (mailcheck `check_app_link()`).
- A first mail carries a way to say no (mailcheck `opt_out_in_first_mail_hits()`).
- People's addresses never enter the repository: `python3 scripts/private_store.py pull|push`. A run that cannot pull sends nothing.

## How it goes out

- **Every script sends through Resend, never through a Google mailbox**, sign-in mail, replies and batches alike (`GOOGLE_ROUTE = False` in mailer.py; qa `check_no_script_mails_through_google()`). Google sees only what Hidde types himself. One backup remains: the sign-in hook (supabase/functions/send-email) falls back to Gmail when Resend fails.
- Resend Pro: 50,000 a month, no daily cap. First mails to strangers stop at `RESEND_FOR_STRANGERS` a day so sign-in mail always has room.
- **The outreach cap counts outreach only.** Replies, congratulations and ambassador answers have none (qa `check_no_daily_cap_on_reader_mail()`).
- **The brake** (scripts/mail_brake.py): first mails go in steps of 25, and the rest is held on 3 bounces or any spam complaint in the run, or 3% bounces or 0.1% complaints over the week. It reads with `RESEND_READ_KEY`; without that key a run sends at most 25.
- An approved batch goes between 08:00 and 17:00 in its own `tz` (Amsterdam when unset), weekends included. Never tell Hidde when a list goes out before `outreach_continue.py --at <moment with zone>` says GOES.
- A reply carries a Bcc to `info+verstuurd@ancienttrees.app`, so it lands under the mail it answers (`THREAD_COPY`). No copy goes in Sent (`KEEP_COPY = False`); what scripts sent is in the send log.
- Never tighten DMARC past `p=none` while Hidde sends as info@ from Google.

## Reading the mailbox

- **Every login goes through scripts/google_gate.py**: one connection a run, at most two logins, never a retry after a refusal. Every script that touches Google has a row in data/google-touch.json, and all mailbox logins together stay within 40 a day; raising it is his. qa `check_google_is_touched_through_one_door()`. The reader judge reads once per three hours.
- No bulk action in any Google account (Play, Workspace, Cloud, Search Console), by script or by looping clicks, sessions included.
- **Every inbox read includes Spam.** A person's mail found there is named to Hidde on top, handled or not, so he marks it Not spam.
- **A mail that asks us to stop is handled by itself**: scripts/opt_out.py puts the address on `do_not_contact`, no reply goes, and the digest shows it for a week with its undo (`--undo <address>`). A one-click List-Unsubscribe header waits for his yes.
- Every mailed photograph and photo link gets its own outcome (rules/photos.md).

## Mails that send themselves

- **"On the site now"**: only for an added tree or place. A correction waits for a written reply. Write `reply_text` before or with `outcome` `changed`, because `changed` alone sends the template.
- **A bug a reader reported** (scripts/bug_fixed_mail.py), in this order: an app fix is mailed the day it is on main ("fixed, comes with the next app update"), then again when it reaches them (the App Store build, or an Android build in data/android-releases.json, which the session that uploads to Play fills). A website fix gets one mail once it is live. Needs `escaped.py --reader-line <id> "..."` (`--reader-line-nl` for a Dutch reader); `escaped.py --fixed` refuses a reader's bug without one. Never quote their words.
- A report without words of their own gets the standard thank-you: `tree_reports.py --thank pin|dead`.
- A reader's photograph or tree going live, and the ambassador mails: rules/readers.md.
