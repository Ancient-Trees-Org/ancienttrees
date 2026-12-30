# How to write the sentences a reader sees

Written 2026-08-24, after Hidde read "Walk to it and photograph it. That is how
a tree gets added." and asked the question that matters more than the fix: "kun
je zorgen dat je een andere manier van schrijven gebruikt voor tekst voor in het
product, kun je jezelf daar een laag overheen gooien?"

This file is that layer. It is short on purpose, and it is about UI strings
only: buttons, cards, empty states, sheets, settings rows. TONE_OF_VOICE.md
governs stories and page copy and is his to change; this governs the twenty
words a person reads while holding the thing.

## Why my default is wrong here

This codebase is written in short, declarative, aphoristic sentences, because
that is the right register for recording a decision. "A pin that admits it is
vague is a finished first version." Good sentence. Wrong genre.

A comment states a CONCLUSION. A string in the app tells a person what they CAN
DO. When the first register leaks into the second you get orders and morals
where somebody wanted help, which is exactly what happened:

> bad **Walk to it and photograph it. That is how a tree gets added.**
> good **You can add a tree by taking a photograph of it and filling in what you know.**

Three faults in eleven words: two bare imperatives, a passive summary in which
nobody does anything, and an aphorism pretending to be instruction.

## The five rules

1. **The reader is the subject.** "You can ..." rather than "Walk to it".
2. **One sentence, joined with "by".** The method belongs inside the offer, not
   in a second sentence after it.
3. **No summary line.** If the sentence worked it needs no moral. "That is how",
   "This is what", "That is the point": all cut.
4. **Name who acts.** We delete, we keep, we look at every one. Never "is
   removed", "gets added", "are kept".
5. **Never name our machinery.** Not the feed, the catalogue, the register, the
   database. Say what they get.

6. **Do not explain our side of the deal.** Not at the moment somebody is
   deciding to act. "You can add any tree by photographing it, whether we map it
   or not" spends its last six words on our catalogue, which is our problem and
   not the reader's reason to lift a phone. Hidde: "mijn god waarom zou je dat
   laatste zeggen... begin niet over het mappen, dat is voor later." Say what
   they get: **Every tree you photograph joins your collection.**

Buttons are the exception and stay imperative: **Add a tree**, **Take a photo**,
**Show the way**. Two or three words, a verb first, no sentence.

## Never write a number where nothing can update it

Hidde, 2026-08-26, on a sponsor bio I wrote with "1,841 trees in 171 cities"
in it: "dont use the number it will get outdated quickly and remember not to
use it at static places."

The website may quote a count because it regenerates one on every build and
`check_tree_count_claims()` in qa.py refuses one that overstates. Nothing else
we write regenerates. A string inside a shipped app binary is fixed until the
next release. An App Store description, a Ko-fi bio, a social profile or a
store screenshot is fixed until somebody remembers to log in and edit it,
which is to say fixed forever.

So: **counts live only where a build puts them.** Everywhere else, write what
the thing IS. "I map the most remarkable old trees of the world's cities"
never goes stale; "1,841 trees" is wrong within the week. An outreach mail is
the one exception, and only because it is a moment in time rather than a
standing page: `outreach_compose.py` fills its counts from the data at the
moment of sending.

`copycheck.py` refuses a literal count in an app string. Nothing can grep an
external profile, which is why this is written here.

## A live count is a number, not a sentence

Hidde, 2026-08-27, on "1 person keeps this tree" under a tree's name: "een hele
rare zin, zet gewoon bij thumb hoeveel mensen thumb up of down hebben gedaan
verder niet."

The sentence reads oddly for a reason worth naming, because the instinct that
wrote it will write it again. A count wants to be prose here: singular and
plural need different words, "1 person" and "2 people", and once you are
choosing between two wordings you have written a sentence about a number
instead of showing the number. And a sentence claims more than a figure does.
"1 person keeps this tree" says something about the tree; "1" beside a heart
says how many, which is all we know.

So: **a live count belongs ON the control it is about, as a figure.** Beside the
thumb, beside the heart, on the tab. Never a line of prose somewhere else on the
page saying the same thing in words. That is also the convention everywhere a
count is shown at all, from YouTube to Google Maps to a review page.

Two things this does not touch. Static counts are the section above and stay
banned outright. And a figure of ZERO is not shown: a lone 0 under a tree we
chose to publish reads as a verdict when it is only an empty table (his own
rule for the save count, 2026-08-26, "pas van 1 tellen").

## Nothing on a screen that does not have to be there

Hidde, 2026-09-26, on the settings footer that read "3,375 trees, updated whenever you open the app. Version 1.0.1 (10) · built 8 Sep 23:05": "liever niks niet dingen neerzetten als het niet strict nodig is, legally ofzo." A line earns its place by being needed, by a person, a licence or the law, and never because it is true or because we could. The footer is now only "Version 1.0.2 (15)", last on the screen. Before adding a line of status, a count or a date, ask who needs it; if the answer is us, it goes in a log, not on the screen.

**No line that explains what the screen already shows** (Hidde, 2026-11-03, on "Its flag shows after your name." under the country picker: "less is more ... stop putting random sentences when unnecessary"). A footnote that says what a control does, where its result appears, or who sees it, when the person will see that for themselves, is noise. Removed that day from Edit profile on app and web, with the picture's "People who follow you see it beside your name." and the name's "Any name you like. It does not have to be your real one." (Hidde: "unnecessary" too). The default is no footnote at all.

## Saying something goes public: "share", not a warning

Hidde, 2026-11-22, on "Photograph a tree and add it to your collection. Everyone can see your photo on its page.": "doesnt feel like the smoothest copy". A second sentence that announces who can see it reads as a warning bolted onto an invitation.

> bad **Photograph a tree and add it to your collection. Everyone can see your photo on its page.**
> good **Photograph a tree to add it to your collection and share it on the map.**

The verb "share" says it is public inside the one sentence, the way Google Maps and Instagram do.

## A condition says what is possible, not what is forbidden

Feedback Hidde passed on, 2026-12-06 ("echt goed dat iemand dat inziet"): the texts that set conditions on use read negative, while the same condition can usually be said positively. "You need an account to...", "Do not...", "they have to be your own", "we cannot promise" all lead with the wall.

> bad **You need an account to send a tree, so you can see what happened to each one you sent.**
> good **With an account you can send a tree and follow what happens to it.**

> bad **Send only what is yours to send. A photograph you took yourself is fine; one you found somewhere is not.**
> good **Send the photographs you took yourself: those are yours to share.**

Lead with what the reader can do, and let the limit follow from it. Keep a plain "never" where it is a promise that protects them (we never publish your email address) and where a store or the law asks for the hard wording (zero tolerance for abuse).

## An option in a choice is a label, not a pitch

Hidde, 2026-11-04, on the Plus question where each option carried a sentence ("City guides: only a weekend in a city? The three walks that take you past its best trees."): "je omschrijving is echt veel te fucking lang ... gaat hij dit allemaal lezen?"

> bad **Remote trees: the way to trees far off the beaten track, on an island or up a mountain, even without signal.**
> good **Offline directions to remote trees**

Options a person picks from are short noun phrases of about the same length and shape, one idea each. A longer or more vivid option wins for being longer, which also spoils the answer as a measurement.

## A control's name is not the subject of a sentence

Hidde, 2026-12-03, on the web Feed's sign-in sheet: "do a copy check this is weird text".

> bad **Sign in and Following shows the trees they put on the map.**
> good (no line: the app's Following chip opens the general sign-in sheet, and the web does the same)

Making a chip or tab ("Following", "Favourites") the thing that acts reads like a manual, and "they" points at people the sentence never named. When a control needs a sign-in, use the sheet the app already uses for it before writing a new line. If a line is still needed, the reader is the subject and it names what they get.

## A line under a title does not repeat the title

Hidde, 2026-12-14, on the line under "Added to your trees" in the mock-up for a tree that waits for our look: "deze tekst kan beter".

> bad **It's on your profile now. We'll have a look, then put it on the map for everyone.**
> good **If it's worth a detour, we'll put it on the map for everyone. It stays in your trees either way.** (his pick, 2026-12-14)

The first sentence said the title again in other words, and "we'll have a look" is our process told as a chore. Say what changes for the reader and on what condition, then what stays theirs.

## A line under a heading does not explain the heading

Hidde, 2026-12-16, on the line under Sources on the tree page: "the sentence under sources is really weird".

> bad **Where the facts on this page come from. The story was written with AI from these sources, and readers who know the tree correct it.**
> good **Our stories are written with AI, based on the sources below and input from our visitors.** (his wording, 2026-12-16)

The first sentence was a fragment that said "Sources" again. One plain sentence: how it was made and from what, visitors included.

## The sign-in mail holds a magic link

> bad **Tap the button in the email we sent to you.**
> good **Tap the magic link in the email we sent to you.** (Hidde, 2026-12-30: "dont call it the button - but magic link", "people understand that")

The mail says "magic link" too; one name for one thing, in every language, on the send button as well.

## What's new tells somebody who already has the app

Hidde, 2026-12-29, on the text for iPhone 1.1.1: "rare text zeg".

> bad **The best old tree near you opens by itself, with how far it is. Tap a photo and that same photo opens large.**
> bad **There are two new trees on the opening screen: an old yew in England and a great plane tree in Berlin.** (2026-12-30: not worth a sentence)
> bad **Plaatsen en bomen staan nu vaker in je eigen taal.** (2026-12-30: strangely written)
> bad **Je ziet nu Londen en Wenen in plaats van London en Vienna.** (2026-12-30)
> good **Vertaalde plaatsnamen.** (his words, 2026-12-30)

The first tells how the software behaves, a repaired fault as if it were news, and a feature only new people see. Name what an existing user will notice, as you would tell a friend, in two or three sentences. Two true lines beat five. A new picture is not news; name the change in two or three words where they say it.

> bad **Tell me when it's here** (the button under Leaderboards, 2026-12-30: "ik vind de tekst van de knop ook niet heel goed")
> bad **I'm interested** (my second try, the same day)
> good **Keep me posted**, in Dutch **Hou me op de hoogte** (his words)

> bad **Yes, add this tree** (the green button when none of ours stands near, 2026-12-30: "vaag")
> good **Add new tree** (his words): the button names what happens, not an answer to a question above it.

## Before it ships

`python3 scripts/copycheck.py` greps every user-facing string for these tics.
It cannot judge a sentence and it catches the five habits above, which is worth
more than nothing and much less than reading the line out loud. When he corrects
the same thing twice, add it to the list there rather than to memory.
