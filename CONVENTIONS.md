# Conventions we have looked up

Every entry here is one interaction, the product we copied it from, what that
product actually does, and where that was read. It exists for two reasons.

The first is speed. CLAUDE.md has said since 2026-08-01 that a new interaction
gets a convention check before it gets designed, and since 2026-08-20 in the
sharper form Hidde gave it: "altijd conventies volgen geen eigen ideeen." A
lookup you have to repeat is a lookup that gets skipped on a short window, so
the answer gets written down once and read after that. This is DECISIONS.md's
rule applied to interactions: never re-litigate, and now never re-research.

The second is that it makes the rule checkable. A design proposal either cites
an entry here or adds one, and `scripts/conventioncheck.py` refuses a new
screen or component whose header names no reference at all.

What belongs here: an interaction a person performs. What does not: styling,
copy, layout, or anything with pixels in it, which is per surface and is judged
by eyes rather than by precedent.

Format per entry: the interaction, the reference, what it does, the source, the
date it was read. An entry with no source URL is one recorded from our own
corpus, where the reference was named at the time but the lookup was not
written down; treat those as weaker and re-check before leaning on them.

**Never from memory** (Hidde, 2026-10-18: "please dont do this from memory show me a interaction of another platform how they do it better"). Before a design goes to him, record the reference doing it: Apple Maps and the other system apps run in the iOS simulator, so tap through them there (the simulator control tool taps) and show the screenshots; otherwise real footage or screens from a source he can open. An entry marked "from memory" is a lead to check, never a reference to build on.

**Do not read this file whole** (200 KB, about 50k tokens): `grep -n '^## ' CONVENTIONS.md` lists every entry with its line number; read only the one you need. New entries go at the top, under this line.

---

## After the sign-in mail: the magic link leads, the code is the spare (2026-12-30, from memory)

Hidde, on his iPhone: the mail leads with the magic link and the code is the backup, "zo moet dat scherm er ook uitzien". Slack, Notion and Medium put the way to the mail app first and the code under it (from memory, not read today).

- **The words.** "Tap the magic link in the email we sent to ...", and "Email me a magic link" on the send button: the mail says magic link too (Hidde: "dont call it the button - but magic link", "people understand that").
- **One way in at a time** (the same day, a mockup he chose: with the empty field beside the button "lijkt het als je snel kijkt alsof je dat moet"). "Check your email" carries only Open Gmail or Open Mail, chosen by the address; the green words "Use the code instead" open "Type the code", with the field, the number pad and "Use the magic link instead". The spam line, Send another email and Use a different address stand small at the foot. The website has no mail app to open: the words, and the field behind the same line.
- **The code stays.** Since 23 December 227 of 318 phones that asked for a mail typed the code and 27 came back through the link.
- **After signing out** behind the wall every page closes and the next account starts on the map.

Tests: SignInWallWalk and SignInFormWalk on both platforms.

## The first tree opens by itself (2026-12-21, looked up; small card 2026-12-28)

After the phone's location question the map goes out to you and the best tree near you, and that tree's card opens by itself, once. iPhone and Android; the website not yet.

- **What others do.** We found no app that opens a pin on its map by itself. The nearest are Geocaching (2017, one recommended first cache for a newcomer) and komoot (a highlighted route under the map). AllTrails and Google Maps open on the map with a list. So this is a choice of Hidde's ("B: uitzoomen, en de mooiste boom gaat vanzelf open lijkt me goed", 2026-12-21; on the small card, 2026-12-28: "ja voer dit door bij android en ios"), built from parts we have: the tapped pin's own card, the locate button's zoom.
- **When.** On the answer to the phone's own location question, never later. Nothing about it is stored anywhere (hard rule 11).
- **Which tree.** The lowest (km + 3) / quality, the number sent in `/api/first-tree/<lang>.json` (site/src/lib/first-tree-rule.ts). The phones only divide, and data/first-tree-cases.json holds them to the same answers. A refusal gets the nicest tree of the country the clock stands in, with the place instead of the distance.
- **What the card adds.** The distance in the line under the name, and one sentence why this tree is special. Beyond 30 km a row under a thin line, "Know a special tree closer by?", with Add a tree in green words: a side step, not a full button.
- **Letting go.** Down, the cross or a finger on the map: the ordinary map, and it does not come back.
- **Counting.** Its own event (`first_tree`), never counted as an opened tree; its page opens as `map/first`. Baseline, 28 December 2026: 66% of signed-in iPhones on 1.0.9 opened a tree, 72% with a tree within 15 km, about 55% further away.
- **Off switch.** `"on": false` in data/first-tree.json: no feed, and the phones do nothing.

## A filter behind an icon, and one badge on a profile (2026-12-23, looked up)

- **The list opens in its own layer**, a sheet from the bottom on a phone, not a row that is always open: Baymard's tests of filters on phones (https://baymard.com/learn/ecommerce-filter-ui). The icon stands at the end of the row it works on.
- **On has to show**: Apple Mail's filter button changes when it is on and says what it filters by (https://support.apple.com/en-za/guide/mail/filter-emails-mlhl1f6cf15a/16.0/mac/26). Ours fills and shows the country, in ink: green is for acts here (Hidde).
- **One country, no icon.** Changing tab lets the filter go.
- **One badge, the one that says most** (Hidde: "ruimte voor 1 badge de belangrijkte"): the place somebody looks after; early adopter only for who looks after none. The whole label, because the city is the news.

## What somebody added, as counts on a profile (2026-12-22, looked up 12-21)

**What they do.** Google Maps' Local Guides profile shows contributions as plain counts under the name (reviews, photos, places added), and a tap opens them. Reddit prints karma as one quiet number under a name. iNaturalist puts observations, species and identifications in one row on a profile. Polarsteps shows countries and trips and no ranking at all. None of them interrupts anybody with it.

**What we do.** One row of three counts under the name, collected, first finds and photos (collected first: the one number everybody has), on every profile, yours and somebody else's; the whole row opens one page. The row is set as Polarsteps sets countries, followers and following (measured on his own profile, 2026-12-22): 17 over 13, 8 in from the picture, three equal columns with a hairline between them, and a quiet chevron after them (Hidde, the same evening: it says the row opens). No points, no level. A profile with nothing added shows no row, never a row of zeros. The counts are what is live on the map, counted by the server (`profile_stats()`); a photograph we did not put up does not count.

The page follows Polarsteps' Travel stats, which shows what you collected as collections and never as a table. Hidde's order (2026-12-22): the counts; Leaderboards, in its own green box, worldwide above your country, tagged "Coming soon in Plus" in a light tag, with a blurred place that is no number and "Keep me posted" as the light button, white in the green box (full green was "te heftig" on 12-22, words alone "een onduidelijke knop" on 12-30; the words are his, "Hou me op de hoogte"); Most popular contribution (their photograph with the most hearts from other people, no explanation; a row with a 64 thumbnail since 2026-12-23, the wide picture was "groot en lomp"); Countries visited as round flags, only where they have been, never what is missing, and smaller as there are more (52, 44 from five, 36 from eleven); the three oldest trees; species as round photographs (no count since 2026-12-23: "of je er nou 9 of 1 hebt", collected is in colour; the species' own picture from the server, the same everywhere), followed in grey by the ones still to collect (Hidde, the same evening: "maak degene die niet zijn verzameld grijs"; only species with ten trees or more on the map, never a genus alone); and, for an ambassador, the place and since when. A part with nothing in it is not drawn. Tried and dropped the same evening: a count of hearts ("vrij lame"), and all the trees' years together as growing rings (left out for calm).

**A grey species leads to a tree (Hidde, 2026-12-23).** eBird's Targets lists the birds you have not seen beside where to find them (ebird.org/news/daymonthtargets), so what is missing is the next step and not a gap. One you have opens its page; one without a photograph anywhere comes last. A tap on a grey one opens the one sheet: the species' picture and name (together a button to its page), "Not collected yet. This one is nearest to you.", that tree with its distance, and Show on the map, the light button (a full green one was "agressief": green is for the one thing a screen is for). Without a location nothing is called near; on somebody else's page the sentence is left out, because it is about them. The website does not know where you are, so there a grey one is a link to the species' page. Read the same day and kept for later: a count per year (eBird), how few people collected a tree, and Strava's year in cards you can share, which only paying members get. Under "Species collected" stands what part of all species on the map that is, in whole percent and never 0 with one found; over all of them, his choice.

The oldest list ends the same way (Hidde, 2026-12-23, of two sketches the green row): "Oldest tree near you", within 25 km, not collected, its photograph grey instead of words that say so. Own page and a known location only.

Badges are kept for later (Hidde, 2026-12-22: "zullen we anders badges voor later bewaren maar al wel de stats live gaan zetten").

On a computer (from 900px) the website's sheet is a 760 card instead of 384, everything a size up, the two leaderboards side by side and six pictures in a row (Hidde, 2026-12-31: the small card was fine on a phone, not there). It is a page of content, not a question; questions keep 384.

Built: Screens/ProfileStatsPage.swift, ui/ProfileStatsPage.kt, components/ProfileStats.astro.

## The tree page: facts first, three buttons with words (2026-12-16, benchmarked 12-14 to 12-16)

AllTrails' trail page (iOS from Hidde's own screenshots, and its desktop page): the photograph, the name, then the numbers as value over label, the text, and a bar at the foot with words on its buttons. Google Maps and komoot put the same three verbs (save, directions, a visit) in words. Airbnb puts share and save beside the name on a desktop. His decisions on the way:

- **Order, the same everywhere**: picture, name with city and country, thumb, facts (age, girth, height; one we do not know gets no box; since 2026-12-17 on the website, and in both apps since 2026-12-18, one light "+ Add" spot at the end of the row names what is missing, never "unknown", and opens all three fields with ours filled in, so a reader can also correct them; Google Maps' Suggest an edit works the same way and it is sent the same way), species, story, notes, Getting there (Something's wrong is its last row), nearby trees, "Trees in <city>" and "Trees in <country>", sources (web only).
- **The bar**: apps Save (green), Take me there, Collect. Web on a phone Open in the app (green), Save, Collect, and Take me there stands at Getting there. Web on a desktop the apps' three, floating, staying while the page scrolls. The bookmark is at the top and in the bar on purpose.
- **States**: saved and collected are light green with a filled glyph; once collected, Save is not the green button any more; at the tree itself (apps) Collect comes first and green.
- **Desktop**: a wide photograph runs across the page; a photograph taller than 5:4 stands whole at the left; without one the map runs across. A map beside the photograph was tried and refused ("niet nice"). Since 2026-12-17 one pair of columns runs down the whole page (Hidde, on the first version: "op groot scherm werkt het nog niet helemaal"): beside a tall photograph only the facts, species, story and seasons; then the tree's year at the left and Getting there at the right, and Sources with its list. The notes, or the ask for one, stand above Getting there, as on a phone (Hidde, the same day: "moet die note niet veel hoger en belangrijker"); a tree without a year has its whole column beside the photograph. The map is the small one in the photograph's corner at every width ("de kaart kan ook altijd op deze plek blijven"): 1.5 km across, this tree an ordinary pin with its drawing and its neighbours dots, and a press swaps it with the photograph. The year's chart fills its card because the card is one column wide. The city's and country's lists stand under the nearby trees, from the left; four neighbours without a photograph are small tiles beside their names. A wide photograph still runs across, with the same pairs under it. A phone keeps its order.
- **Glass** on the buttons is the iPhone's only, from iOS 26 (Apple's own material); Android and older iPhones have white buttons.

## Telling somebody a tree near them is at its best: a dated push, opt-in per place (2026-10-23, looked up)

Hidde, 2026-10-22, on Season Radar as the retention hook and the paid feature
in one: "mag je me overtuigen waarom dat de oplossing is volgens jou want ik
snap t nog niet". Looked up before any design, for docs/season-radar-case.md.

**Weathernews 紅葉Ch. (Japan), the closest thing to Season Radar that ships.**
Since 2015 the Weathernews app lets a person register up to five foliage spots
out of 750 and sends a push the day a spot reaches peak colour (見頃):
"事前に登録した名所が"見頃"になったらスマホにPUSH通知でお知らせするサービスです" (a
service that push-notifies your phone when a spot you registered beforehand
reaches its peak). Since 2018 it also pushes when colouring starts (色づき開始).
The notification in their own screenshot, sent at 19:00: "嵐山の紅葉が11月21日に
見頃になりました。紅葉狩り計画はお早めに!" (The leaves at Arashiyama reached their
peak on 21 November. Plan your leaf-viewing trip early!). Per spot the page
shows the current stage on a five-step scale (まだ not yet, 色づき colouring,
見頃 peak, 落葉はじめ starting to fall, 落葉 fallen) and a forecast peak date;
the search screen offers "見頃日で" (by peak date) and "ここの見頃" (peak here, by
location). Their own pitch is planning: the colours last weeks, so the push is
when to go, never go now. The same company's cherry blossom channel does the
same for 700 spots, and lets a person register the one tree on their daily
route as "My Sakura". Sources: jp.weathernews.com/news/3858/ (2015-09-17),
jp.weathernews.com/news/24805 (2018-09-21), weathernews.jp/koyo/ (read
2026-10-23: 1,200 spots with a forecast peak date),
global.weathernews.com/blog/article-2026022701/. Not checked: whether the push
is still free today (a 2021 mention lists a mail version under paid members).

**eBird Alerts (Cornell).** Subscribe by region (county to country) to a Rare
Bird Alert or a Needs Alert (species you have not recorded there); an email
daily or hourly, "only sent out when NEW reports of rare or target species are
submitted". Email, never push; signed in only. Source: support.ebird.org,
article 48000960317. **Audubon Bird Guide** adds the push: a custom species
list under My Audubon, a bell with "Seen in The Last 24 Hours" when eBird holds
a sighting; the app asks the device's notification permission first. Source:
apphelp.audubon.org, article 8416224. **Merlin Bird ID** sends no nearby-bird
push at all; its nearby list is a filter by location and date (Explore Birds).
Source: support.ebird.org, Merlin FAQ 48000961587.

**AllTrails.** No dated or seasonal push. Trail Conditions (Plus and Peak
only) is a Conditions Card on the trail page: today's weather, precipitation,
snow depth, air quality, sun and moon, "dynamic and varies based on the day,
time, or location on the trail". Base members get the 7-day forecast. Best
season is not a field; the community's trip reports carry it. Source:
support.alltrails.com article 36933535617300, read in the browser 2026-10-23.
**Strava**: per-type push toggles under You > Settings > Push Notifications
(kudos, comments, club posts); nothing time- or place-based. Source:
support.strava.com article 15402139. **komoot**: nothing found on notification
types beyond navigation voice and Send to phone; not a reference here.
**PictureThis**: care reminders per plant (water, fertilise, mist, repot), each
with its own schedule and notification, set from the plant's own page. Source:
App Store listing 1252497129.

**Apple (developer.apple.com, "Asking permission to use notifications", read
2026-10-23).** "Make the request in a context that helps people understand why
your app needs authorization", the example being after a person schedules a
first task; asking on first launch is worse. Provisional authorization: the app
sends quietly without a prompt, the notification lands in Notification Center
only, with Keep and Turn Off buttons, and "the person is only asked to keep or
turn off notifications when they actually receive the notification".

**What we take from it, if Season Radar is built:** (1) The push is dated and
named: one tree, its moment, the date, as Weathernews writes it. (2) Opt-in per
thing the person chose, never a blanket "notify me": Weathernews per spot,
PictureThis per plant, Audubon per list; for us a saved tree, or the city they
gave as home. (3) Ask for permission at the first save ("tell me when this one
is at its best"), never at launch; or send the first one provisionally. (4) The
message sells planning ("plan early"), because people scout from far away
(Hidde, 2026-10-19). (5) A settings row per notification type, like Strava, so
turning one off never turns all off. (6) What no reference does: a push for a
place the person never chose. "Near you" therefore means the home city they
gave us or a saved tree, never the phone's background location (the near-a-tree
banner stays foreground only, NearbyBanner.swift, 2026-10-10).

## Hearing that something you saved has news (2026-11-20, looked up)

Hidde, 2026-11-20, on making the platform sticky ("we hebben ook al bookmark ... kijk ook vooral naar alltrails en komoot"); asked for a benchmark of turning a Want to go save into a reason to come back. Help centres read that day; AllTrails', komoot's and Polarsteps' pages refuse plain fetches, so AllTrails and komoot were read through their Zendesk JSON, Polarsteps only through search summaries.

**A saved thing that changes: almost nobody tells you.** **AllTrails**: a list is to "keep track of trails and user content that you might want to explore" (support.alltrails.com 360018931172); no help page names a notice for a saved trail (new review, photo, closure). Conditions and land-manager alerts are cards on the page (36933535617300, 30315531476628), push is "product tips, special offers, and updates about your AllTrails Community", per category in the app (37215941812116). **komoot**: no notice for a bookmarked Highlight or Collection; the one Highlight mail is a weekly recommendation "from your most recent location and your Favorite Sports", not your saves (support.komoot.com 10360427102362). **Airbnb**: the wishlist help says a saved place "may have been booked" and you "filter your wishlist to check" (airbnb.com/help/article/137): you look, it does not tell you. **Google Maps**: a followed place's updates show in the app (Saved, Following; the "For you" tab in the 2018 launch post), and the notification settings name no saved-list type (support.google.com/maps 6149565). **Zillow** is the one that mails: a saved home's price cut, status change or open house (its learn pages, seen as search snippets only, 403 to a fetch).

**A thing you explicitly subscribed to: a digest.** **iNaturalist**: subscribe to a place or a taxon and new observations "show up in your dashboard on the website and in your daily update email" (help.inaturalist.org 151000175262); one daily email, not one per event, managed on the website.

**Feedback to the person who contributed: everybody.** iNaturalist notifies "every time another user adds an identification to one of your observations" (151000198927). Strava: a bell that cannot be turned off, push per type, an email per notification (support.strava.com 15402139). komoot: per type, phone or email icons, examples "new tour from someone you follow, invitation, comment" (10360427102362). Polarsteps (search summaries, unverified): likes and comments on your steps, a new step from someone you follow about an hour after it is posted, per type in Settings.

**What follows for us.** (1) The convention-backed loop is feedback to the photographer, which we already start with the "it is on the page" mail. (2) A save that reports back has two shapes with a reference: in the app where you look (Google Maps' Following, Airbnb's wishlist), costing no permission; or a digest for something the person chose to hear about (iNaturalist daily, Zillow per saved home), opt-in and per type, turned off without turning off everything (Strava, komoot). (3) No reference pushes for a plain bookmark; a Want to go save is not consent to mail, so a digest needs its own switch. Sizing that day: 525 saves on 435 trees; in the 30 days before, 87 saved trees gained a reader photograph (125 person-tree pairs, some savers being the photographer). Neither app has push code yet.

## A heart for a visitor's photograph, beside save and Worth the visit; who and when on it (2026-11-20, looked up)

Hidde, 2026-11-20: "er zijn nu veel mensen die fotos uploaden ... duidelijker wie het heeft geupload wanneer en dat gebruikers de fotos kunnen hartje geven om elkaar aan te moedigen voor de foto zelf", asking to research how that relates to Worth the visit and save and stays clear. Ours that day: a bookmark on every tree card and photo (Save, Want to go), a thumb with a count beside the city name (Worth the visit, the tree), the photographer as a small grey "Photo: <name>" under the lead photograph, no date; notes carry name and date. 459 reader photographs in the 30 days before, from 220 people, 128 of whom sent one.

**Three signals, kept apart by icon and by place.** **Pinterest**: "Reacting to a Pin shares your thoughts about it, but does not save the Pin"; reactions "give feedback to the person who created that Pin", and tapping the count shows who reacted (help.pinterest.com/en/article/reactions). Third-party (Digital Trends): Pinterest dropped its heart "like" in 2017 because people could not tell it from Save. **Google Maps**: stars rate the place, "Helpful" thanks a review's writer: "The author is notified but your name and info aren't shown", "The total number of helpful votes is shown", tap again to take it back (support.google.com/maps/answer/6230175); reactions on photos exist per third-party articles only. **Airbnb**: the heart is the save (help 1236), so a heart that means "like" must never sit where a save sits. **iNaturalist** (forum, not official): the fave star is used both as a like and as a bookmark, and members asked to split it (forum threads 1896, 418). AllTrails and komoot: no official evidence of a like on a photo; komoot's Highlight recommendation is a thumb (forum report). Instagram (memory): heart likes, bookmark saves, different corners.

**Who and when.** Thin official evidence. Google Maps names the contributor with a link to their profile (answer 2622947); its API holds both a posted date and a capture date. Tripadvisor keeps "date of visit" (month) apart from the written date (third-party); iNaturalist shows Observed and Submitted (memory). Memory, not verified: a bare grid tile carries no name or time at Google Maps and AllTrails; the opened photo does; Instagram writes "2h", "3d", "3w", then a date.

**What follows for us.** Bookmark stays the save (the tree, corner of the photo); the thumb stays Worth the visit (the tree, the summary line); a heart would thank the photographer and sits on the person's line with their name and time, never in the photo's corner. The photographer is told, the count is public, who gave it is not shown (Google's Helpful). Two dates are different facts: the season it was taken (the Seasons strip already files it) and when it was posted (what makes the page feel current). Open: whether notes get the same heart (2026-10-24 said no likes on notes); a likes table is new personal data (hard list 1) and needs the privacy page.

**Where it goes, chosen (Hidde, 2026-11-20: "A, met boomnaam", after asking for every surface: "hoe ziet het er op home uit ... als je de foto groter maakt ... op de detail pagina ... op de app ... de naam van de stad op de kaart ook dat moet consistent worden").** Mockup drafts/design-2026-11-20-photo-heart/overal.html, beside Google Maps' photo viewer (seen that day: place, the contributor's face and name, "Photo · Sep 2019" top left; the grid's tiles carry no name). One visitor tile on web, iPhone and Android: the city as a tag on the photograph (the app's TagPill), the bookmark top right, the tree's name under it (the web's), then the byline: face, name, when (short on a tile, "2h"; written out under the hero and in the opened photo, "2 hours ago"; month and year after four weeks, Google's way), and the heart at the line's end once it exists. The byline shows where the photograph is the subject (home and Discover row, /visitors, under the hero, the opened photo) and never where the tree is (map card, strip thumbnails, lists, a profile's grid). A Commons or own photograph keeps only its licence credit. When is when it was sent (the feed's published_at), never when it was taken.

**Who gave it, and does the photographer hear (2026-11-22, looked up; Hidde: "kun je ook zien als je een hartje krijgt wie je dat heeft gegeven?").** Strava: "click on the number next to the kudos icon" opens the list of athletes; notifications per type in settings (support.strava.com 216918397, via search summary). Instagram (third-party guides only): tapping the "Liked by … and others" line opens the list, each with Follow; the owner hears it in Activity, bundled ("X and 12 others liked your photo"). komoot: public tours show "4 people liked this tour" with names; likes reach the maker per type, phone or email (help 10360427102362). Pinterest: tapping the count shows who reacted (above). AllTrails: no official word found. Google Maps' Helpful stays the one anonymous case, and it is a vote on a review's worth, not encouragement. So the social convention is: the count opens who gave it, the maker is told in one activity place, bundled per item. Mockup drafts/design-2026-11-22-heart-who/index.html; not built until Hidde chooses. **Thumb beside heart** (Hidde, same day: "to not have confusion about the thumbs and heart ... should we write out worth the visit maybe?"): Google Maps writes the word "Helpful" beside its thumb (6230175 above); komoot's Highlight writes "Recommended by" with the count (forum reports, not official); the heart carries no word anywhere (Instagram). Proposal in drafts/design-2026-11-22-heart-who/product.html: the thumb gets the words "Worth the visit · 2" beside it on the tree's line, no background (Hidde turned down the green pill the same day: "niet echt de moeite"). **Where the bell sits** (Hidde: "hoe doet polarsteps dit - het voelt als een gekke plek", of a bell floating over My trees' map): Polarsteps' help centre names likes and comments on your steps as notifications and puts their switches in Settings, Notifications (support.polarsteps.com 24267829911058), but says nothing of where the list sits; AllTrails' help names no in-app list either. From memory, unverified: Strava's bell and Instagram's heart sit top right of the first feed screen. So the proposal moved to the top right of Discover, beside its title, where New from visitors lives., the heart stays bare with its count on the photographer's line.

**A new follower in the same list (2026-11-24, looked up; Hidde: "als ik iemand follow krijgt die persoon dan een notificatie net als bij likes?", then "Ja, bouw het").** Instagram (third-party only: Business Insider 2017 on "Follow Back", a blog on per-follower activity notifications): one "X started following you." row per follower in Activity, beside the likes, with Follow back or Following at the row's end. Strava: "Notify me when someone follows me" under Settings, Push Notifications, Friends (community post). Neither tells you of an unfollow. Ours: the same row in Activity on web, iPhone and Android, never bundled (so every row has its own Follow back), the face and name open the profile, the pill is Find people's; the bell's dot lights for it; no push, no mail; an unfollow just removes the row. Server: my_activity() in supabase/follow-activity.sql. Design drafts/design-2026-11-24-follow-activity/index.html.

**The word is "like", and a tree gets its row (2026-12-29, Hidde: "zullen we het werkwoord liken gaan gebruiken in het hele platform zoals conventie is", "is een stuk korter").** Everywhere: "Sanne liked your photo of X", "2 likes", "See who liked it"; the heart stays the icon, never the word. Per language what the notifications already said (nl "vindt je foto leuk" and "likes", de "mag", es "le gusta", ja いいね, ko 좋아요). Activity also shows "Your tree X is on the map", one row per tree, because a notification about two new trees opened a list without them (a reader, same day); a tap on such a notification lands on that list, one new tree opens itself. Activity refreshes when the app comes back with it open. Server: my_activity_all() in supabase/activity-trees.sql.

**One heart per photograph, not per sending (2026-12-18; Hidde: "volgens mij moet je gewoon een like kunnen geven op een unieke foto").** Our heart hung on the sending, so a tap on one picture filled it on every picture sent with it (285 trees, 842 photographs). Looked up: **Instagram** counts one like for a whole carousel post, "on the entire post, rather than on the individual photos" (help.instagram.com 269314186824048, via search summary), and has tested a count per frame since July 2025 (socialmediatoday.com 753516). **Facebook**: its Graph API has likes on a single photo (developers.facebook.com graph-api/reference/photo/likes). **Strava**: kudos go to the activity, not its photos (support.strava.com 216918397). Google Maps and AllTrails: nothing official found on a like per photo. So a post with several pictures takes one like, and a picture that opens by itself takes its own. Ours is a gallery on the tree's page where each picture opens by itself with its own byline, so each picture has its own heart and count, on web, iPhone and Android; the feed carries the id (`like`, photoLikeIds in images.ts). The Feed still shows one post per sending, and its heart is the first picture's. Hearts given before that day stay on the first picture.

**Under the photograph on the tree page too, the heart beside the name (2026-12-18; Hidde: "ik zou alleen het hartje niet rechts uitlijnen, maar naast de naam zetten").** From 2026-12-16 to that day the line stood only in the opened photograph, where hardly anybody looked. Now one line between the photograph and the tree's name on web, iPhone and Android: face 24, name, when (short), then the heart right beside them, never at the far end. It changes with the photograph showing; beside a visitor's photograph a licensed one carries its credit in the same line, and a tree without a visitor's photograph has no line. Never on the photograph: the bookmark stands there, and a heart beside it reads as a save (Airbnb, Pinterest above).

## Your face in the bar, and a flag nobody had to pick (2026-10-20, from memory)

**The bar.** AllTrails, komoot, Airbnb, Google and Polarsteps all show your round profile picture where the account sits once you are signed in, and your initial when there is no picture; signed out they say Log in in words. From memory: their signed-in bars were not opened this session (no account of ours there). **Ours (Hidde approved the mockup, "ja bouw alles"):** the desktop bar's Account word is now your 32-point face with the caret, the initial drawn as .profile-avatar draws it, signed out still "Sign in" in words so the two never look alike (the 2026-10-06 lesson). This reverses 2026-10-10's "none [icons] in the menu bar": that was a line-art person, this is your own photo. The phone keeps its full menu. Base.astro `atPaintFace`.

**The flag.** Polarsteps showed Hidde's Dutch flag without him ever choosing a country; it most likely reads the phone's region (not checked). **Ours:** unchosen, the app takes the phone's region and the website the computer's time zone (a browser's language is often en-US for Dutch people), written once to a profile that exists; "Don't show" sits on top of the picker and is remembered in profiles.flag_hidden so the default never returns. countries.ts `COUNTRY_JS`, Profiles.swift `countryGuess`.

---

## "Open in app" from the website (2026-10-19, recorded)

**Reference: AllTrails, read from the association files iOS itself downloads** (Apple's CDN, `https://app-site-association.cdn-apple.com/a/v1/www.alltrails.com`, and each link domain's `/.well-known/apple-app-site-association`, fetched 2026-10-19). The page itself sits behind a bot check, so the button's own href was not seen. Three domains open their app: **www.alltrails.com** (content paths: `/trail/*`, `/parks/*`, `/lists/*`, `/members/*`, every country page), the same arrangement as ours; **alltrails.onelink.me** (AppsFlyer's OneLink, a few short path prefixes, plus App Clips); and **alltrails.page.link** (Firebase Dynamic Links, `/*`). The two extra domains exist for one reason, and it is Apple's rule: a universal link opens the app only when it is tapped on a DIFFERENT domain. A link to alltrails.com tapped on alltrails.com stays in Safari, so the "open the app" button has to point at another domain, which hands the tap to the app when it is installed and to the App Store when it is not. Nothing on the web page ever learns whether the app is there; iOS decides at the tap.

Ours today: TreeDetail's button points at ancienttrees.app/open, the same domain, so on an iPhone with the app it always ends in the App Store (Hidde, 2026-10-18: "Open in app op website moet die niet herkennen of de app er al is?"). The AllTrails pattern without a third-party service (hard list 5): a subdomain of our own (for example open.ancienttrees.app) serving the same AASA and the /open fallback page, `applinks:` for it in the app's entitlements (a new build), the button pointed there. Not built: needs the subdomain set up on Cloudflare and Hidde's yes.

---

## A public profile, and the private switch (2026-10-19)

**Reference: Polarsteps** (support.polarsteps.com/hc/articles/24267891448850, "Who can see my Polarsteps account and trips", and Polarsteps' statement of 2026-09-04 at polarsteps.com/comment-follow-the-money, both read 2026-10-19). Every account starts private; the person switches to "Everyone", which opens the profile to anybody, with or without an account. The setting lives in Settings under the account type, a switch. Polarsteps' statement after a journalist investigation: profiles are "private/followers only" by default, never public, and live location on a public trip is visible to anyone. Instagram's "Private account" switch is the same shape (from memory, a lead to check).

**AllTrails, read 2026-10-19** (support.alltrails.com/hc/en-us/articles/4410205748244, "Your account privacy options", and /4409891661588, "Which parts of my profile can other people see"): every new account starts Public; profile photo, name, location and high-level stats are always visible; each content type (completed trails, activities, maps, lists) is Public, Followers only or Only me; follower approval is a separate switch. Motherboard (vice.com) found the public default came with no warning at sign-up. **Hidde chose AllTrails' default for new accounts (2026-10-19)**; accounts opened before it stay private.

**Renamed "Public profile", ON is public** (Hidde, 2026-10-19: "Private profile is heel negatief"), AllTrails' Public-first wording.

**What we copied first** (superseded the same day on the default and the name): a "Private profile" switch in Settings, ON for everyone; turning it off opens the one sheet listing what becomes visible, and only "Make public" writes. Turning it back on is one tap. A public profile is /account as a visitor sees it (same header, Follow where the gear sits, same tabs, same grid, same map), at /profile?u=<id>, noindexed. An ambassador's name on a city page links there only while the profile is public.

**Where we differ**: Polarsteps has a third state (followers only) and per-trip settings. We have one switch and no per-tree setting, and the server never returns the day a tree was ticked, which is the part of a travel log that says where somebody is now.


## When a profile is made, and the name it starts with (2026-10-28, searched)

Hidde, 2026-10-28, on finding 16 of 17 new accounts without a profile (ours makes one only when somebody sets a name): "public profiles should be created when account is created", then "this is just one solution start benchmarking before building plz".

**Every reference has a profile from the moment the account exists.** They differ only in where the first name comes from:
- **Asked in sign-up**: Strava (an onboarding screen for first and last name, "public by default"; support.strava.com 15401763: profile visibility defaults to Everyone, name always visible), AllTrails (first and last name in sign-up per a 2023 guide; help centre: new profile Public, name visible to everyone; Google, Apple, Facebook or email), Polarsteps (support 29049619141266: after Google, Apple or email, "enter your name and other details"), komoot (basic profile setup, a name, per a third-party review), iNaturalist (email, username, password; the username is what public content is credited to).
- **Generated, changed later**: Reddit (Google or Apple sign-ups get an auto-generated username, changeable once or within 30 days, per third-party guides), TikTok ("user" plus digits as the starting name, per guides).

Sources for the second group are third-party how-tos, not the companies' own help pages. Nobody we found leaves an account without a profile.

**Ours today**: no row until a name is set; the app fills it from the Apple or Google name (Profiles.ensureName) and otherwise opens the editor. Draft for the generated route: supabase/profile-at-signup.sql, ON HOLD until Hidde picks.

**Picked 2026-10-28** (Hidde: "oke ja laten we die route doen", after asking what "the provider's name" meant): the provider's name, shortened, else a generated tree name; no extra sign-up screen. Edit profile changes either. Apple gives the name to the app only, on the first sign-in, so the app replaces a generated name with it then (Profiles.swift `isGeneratedName`, NameTests).


**Reference: Material Design 3, snackbar guidelines, Placement** (m3.material.io/components/snackbar/guidelines, read 2026-10-20): "Snackbars should be placed at the bottom of a UI, in front of the main content", nudged up for FABs or docked toolbars, never in front of navigation. On our split map pages on a computer the main content is the map, so the confirmation is centred on the map, 24 from its foot, not on the window, where it straddled the list's edge (Hidde: "message op de juiste plek ziet er raar uit"). Phones keep it centred over everything above the tab bar. style.css, `.at-snack`.

**On every other page on a computer, bottom-left** (2026-11-20, Hidde on New from visitors: the placement "is een beetje raar"; it floated 96 up over the grid, room for a tab bar a computer does not have): 24 from the left and bottom edges, as wide as its words (320 to 480). Gmail ("Conversation archived", Undo), Airbnb ("Saved to wishlist") and Material's snackbar on large screens all use that corner; Material allows left-aligned snackbars on wide layouts.

---

## Tapping a pin on a map that has a list in a sheet (2026-10-18, recorded)

**Reference: Apple Maps, tapped by hand in the iOS 26 simulator** (search "park" in London: pins on the map, results in the sheet, the same arrangement as our map tab). Tap a pin: the pin grows in place and the SAME sheet turns into that place (name, kind, share, a cross, Directions, photos); no card floats over the list and no page is pushed. The cross puts the results list back as it was and the pin shrinks. Screenshots were shown to Hidde in the preview, not committed (they carry third-party photographs).

Ours (MapTab.swift `onSelectTree`) pushed the full tree page on a pin tap, which came in on 2026-08-25 when a tap did nothing at all.

**What Hidde chose (2026-10-19), after seeing three rounds rendered:** the tree's own list card rises in the sheet ("using the card in the list and make it come up makes sense"); a separate title row, photo and story did "not look good". **No cross ON the app card** ("the cross seems unconventional", then "or make the X more visible?"): the cross sits in the sheet's top right as in the Apple Maps recording, and the list also comes back when the sheet is swiped down or the empty map is tapped. **Built 2026-10-20 after "the design is really sloppy ... benchmark conventions and alignment":** Apple Maps' measured row (38 point circles, share left, name and species/age centred, cross right) on the same 16 point edge as the card's photograph under it; the name is not repeated on the card (TreeCard showText: false; PlaceRow.astro on the web). On the website at desktop width the card floats on the map beside the pin with save and a cross, like Airbnb's map card (his screenshot, 2026-10-19; about 327 by 358 points there, ours about 300 by 290). On a phone the website does what the app does. **Changed 2026-10-24 for the phone website** (Hidde: "de nieuwe preview pinnen a la airbnb zijn er niet op mobile web"): Airbnb's mobile site, not Apple Maps. A tapped pin grows, the sheet drops to its peek, and the same card rises over the bottom of the map, the map's width less 16 a side, photograph cropped to 170; the card opens the tree page, a tap on the map lets it go, the map's own buttons lift above the card, and the map only moves when the pin would sit behind the card. Full pins lie over the dots (a dot on a pin's middle read as an empty ring). The app keeps the sheet.

**Every website map, one card (Hidde, 2026-10-24):** the Airbnb card went onto the city map only, and /explore still jumped straight to the tree page ("kun je altijd de city maps en de explore map gelijk houden ... kan dat gewoon een en hetzelfde ding worden?"). The tap now lives once, in site/src/lib/map-card-js.ts: the city map, /explore, the country and state maps and the profile map all open the same card the same way (Airbnb: the pin grows, a card with the photograph, the card opens the tree, its heart saves, a tap on the map lets it go). qa.py `check_one_tree_card_on_every_map()` refuses a map that builds its own.

**Changed 2026-10-25, the phone website** (Hidde, on his iPhone screenshot: "de vertical alignment hier voelt niet goed ... niet echt duidelijk dat je de lijst naar boven kan scrollen", approved on a mockup beside Airbnb's mobile map, measured at 375 that day). Airbnb: tap a pin and the list sheet leaves the screen, the card stands alone 16 above the bottom; pulled down, the sheet is a handle and a count; it opens with the first result cut off by the screen edge, which is what says "pull me". Ours now: the sheet steps away while a card is up (`atSheetAway` in sheet-js.ts, `.panel.is-away`) and returns at its peek when the card closes; the card is 16 on all four sides (a later `:not(:has(...))` rule had put 14 back on top, 30 above the buttons against 16 under the text); /explore's peek reaches 36 into its first city (`data-peek-row`), cut by the edge. The app keeps its sheet (its tapped tree rises IN the sheet, above), so none of this applies there.

**Changed 2026-12-23, both apps: AllTrails' card** (Hidde chose it from three designs beside screenshots of AllTrails and Google Maps he sent: "Zoals AllTrails"). A small card floats over the map with the photograph as a square at the left, the name and "species · age" beside it, the cross over the bookmark at the right without circles, no handle, no ground behind it. Measured on his AllTrails screenshot, 402 wide: 16 from the edges, corners 22, photograph 8 in with corners 14. Theirs is 80 high, ours 96, because the photograph is the tree. Words start at the TOP, as in AllTrails and Google Maps: centred, the title jumped with every tree's number of lines. Cross and bookmark each answer in 56 by 56. A tap opens the page, a swipe up too, a short swipe down lets go. A tree of your own opens the same card with your photograph, without a bookmark. A tap between two pins opens the nearest. It replaces Apple Maps' row of 2026-10-20 and a day of photographs across the sheet's width ("ziet er niet uit"). The website keeps Airbnb's card. TreePlaceSheet.swift, MapTab.kt TreePlaceHeader.

**A tapped pin never zooms the map (Hidde, 2026-12-24, over the UK: "dan wil je eigenlijk niet dat hij inzoomt").** The pin grows, the card comes up, and the map slides only when the pin would stand out of sight. Apple Maps grows the pin in place (our recording above, in a city, not at country width); Google's Android marker centres without a zoom by default (GoogleMap.OnMarkerClickListener). Since 2026-10-20 a map further out than about 20 km was brought in; that stays only for a tree chosen another way (search). The map also slid under a pin in plain sight: both apps counted the card as 400 points high where it is about 200 (cardCover). TreeMap.zoomForChosen, PinTap.zoomForChosen.

**The list comes up from the foot when the card is let go (Hidde, 2026-12-24: "dan schiet die lijst erin en gaat hij naar beneden, terwijl het natuurlijk netter zou zijn als hij gewoon iets omhoog komt").** Recorded frame by frame that day: the card stop without a tree is 400 points, so the list stood halfway up for a moment and fell to its place in 0.4 s. Now it starts at 90 points and rises to the height it had, the location arrow with it (ListRisesWalk). BottomSheet cardLeaving, MapSheet.kt cardLeaving.

**The snackbar stands above the card (Hidde, 2026-12-24, on his screenshot: it lay over the card and the bookmark just tapped).** Material 3's rule, a snackbar never covers what it is about: 16 above a tapped pin's card (the margin at its sides), both apps, the map and the profile's map. The first version stood a point above it, two white blocks against each other (Hidde the same day: "het voelt nog steeds net raar"); he chose this over the top of the screen, beside each other. The location button steps aside for its four seconds. On the page grown out of the card it stands above that page's action bar.

**The chosen pin stays large and moss (Hidde, 2026-12-17: "dan vind ik toch je huidige optie het best").** Beside it he saw a white disc with a moss tree, and Airbnb's near-black at 42 px. Its size is always even (52): at 51 it stood on half a pixel and blurred on an ordinary screen.

**Every website map, one pin (Hidde, 2026-11-20: "we zijn nu de hele tijd verschillende versies aan het onderhouden ik wil gewoon 1 goede").** The card was one, the pins were two: the city map drew its own trees as DOM pins with the species on them (cream disc, moss ring, the three corners, grows moss when chosen) and every other map, the city map's neighbours and the tree page's small map included, drew moss circles in a symbol layer with no hover. **Looked up on Airbnb's map, Kyoto, desktop, the same day:** pointing at a listing in the list turns its pin to the chosen look (dark, on top); a tap on a pin turns it to the chosen look and opens the card over the map; the list itself is not marked and does not scroll. So now: every map draws the city pin through site/src/lib/tree-pins-js.ts (`atTreePins`: dots in a GL layer, full pins as DOM only for what is in view, PIN_DISTANCE and the zoomed-out split as before, same-spot stacks fan full pins), the tapped tree's card through `atTreePinCard` (a page's own card for the tree when it has one, so the profile's card carries your photograph), and pointing at a tree in any list lights its pin with the chosen look (`atPinsFollowList`, any element with `data-tree-id`). Three list designs that marked the grid tile (a ring, the other tiles faded, both) were drawn first and dropped: no reference does it. qa `check_every_map_shows_pins_the_same_way()` refuses a map that draws a pin of its own. **The look is the app's** (Hidde, the same day, after A and B side by side: "B, de app-pin"): a moss disc (#335933) 34 across in a 3 white ring, the species in white at 20, 1.5 times the size when chosen, a dot a moss disc of radius 4 in a 1.5 white ring. It reads on the pale base map where the cream web pin sank into it, and the apps already drew it. Web and app cannot share code, so they share `PIN_SPEC` (lib/map.ts), which tree-pins-js.ts writes its CSS from and qa compares with TreeMap.swift. **A dot never sits under a pin** (Hidde, the same day, on Baarn: "je sommige pins niet ziet omdat andere eroverheen gaat"): as Airbnb draws its mini-pins only where they stand free and "the rest are simply not drawn", a tree whose pin did not fit is a dot only where the dot clears every full pin (half a pin plus the dot plus 3) and every other dot; otherwise it waits for a zoom.

---

## An early-adopter badge on your own profile (2026-10-16)

**The interaction:** every account opened before a cutoff wears a badge on its own profile, explained once by a sheet. **Reference:** Polarsteps, read from Hidde's own profile screenshot (2026-10-16; nothing public describes it, a web search the same day found only company news). **What it does:** a small rounded hexagon in the brand's accent colour, white rim, "EARLY" large over "ADOPTER" small in white capitals, pinned to the top-right corner of the round profile photo and overlapping its edge. Not a pill beside the name, not a button. Polarsteps also puts a **round flag after the name** (the country you picked). **Ours, after five mockups (Hidde chose option 1, "honestly i liked the tag better" than the seal):** a gold tag, the ambassador pill's shape, on a row of its own under the header with the ambassador tag first; the round flag after the name, from a country picked in Edit profile (iOS Settings' list row in the app, a native select on the web). The explainer is the one-sheet rule's sheet, shown once per account. Tried and dropped the same day: a tag above the name ("the alignment is pretty bad") and the Polarsteps seal on the photo's corner.

## Making and sharing your own list of places (2026-10-03)

**The interaction: a person collects trees into a list of their own, including
trees we did not publish, and shares it.** Raised by Hidde while the Plus line
was being weighed ("maybe they just want to be able to make and share their own
list"). Looked up to settle one question: is the list a free verb or a paid one.

**In every reference the list is free, and sharing it is free, because a shared
list is how the product travels.**

- AllTrails: custom lists and collaborative lists on the free Base plan, shared
  with members and non-members alike by link.
  https://www.alltrails.com/press/alltrails-introduces-collaborative-lists and
  https://support.alltrails.com/hc/en-us/articles/37202982202900-AllTrails-Base-membership
- Google Maps: saved lists, private or shared by link, with collaborators who
  may edit; free. https://support.google.com/maps/answer/7280933
- Letterboxd: lists free and public by default; Pro sells stats, the ad-free
  view and cloning a list, never the list.
  https://letterboxd.com/about/pro/
- Komoot Collections, Pinterest boards, Goodreads shelves: free, shared by
  link. Recorded from our own corpus.

**Two findings that matter more than the layouts.** First, the list is a
distribution mechanism before it is a feature: a shared list is a link one
person sends another, which is the acquisition this project lacks. Second, the
paid layer, where one exists, sits ON the list (Letterboxd's stats, a printed
version) and never gates making or sharing it.

**What we take from it.** Lists are free on both surfaces and may hold both
published trees and a person's own sightings, so "we did not accept your tree"
never means "you cannot keep it". A list page is noindex, like the own-tree
pages of 2026-09-02, so user lists cannot recreate the scaled-content shape.
The ambassador's list of their city is the same object. Plus, if anything,
sells the keepsake made from a list (album, map, recap, print), per the
2026-09 ruling that ticking is free and the proof is sold.

---

## Where the paywall sits in a product that lives on contributions (2026-10-03)

**The interaction: a person who is not paying wants to add a tree, a photograph
or a correction.** Looked up because Hidde, weighing a whole-app paywall (seven
free days, then pay) against a feature tier, asked whether the paywall would
turn the platform into a ghost town. The references split cleanly on one line.

**Every product that depends on what people send in keeps the sending free, on
every surface, forever in practice.**

- AllTrails: the free Base tier records activities, writes reviews, uploads
  photographs, saves and navigates routes. Plus sells offline maps, wrong-turn
  alerts, 3D previews and live sharing at USD 35.99 a year; Peak sells AI
  routes, conditions and plant ID at USD 80. Nothing a contributor does is paid.
  https://techcrunch.com/2025/05/12/alltrails-debuts-a-80-year-membership-that-includes-ai-powered-smart-routes
  and https://www.peakdistrict.org/alltrails-review/
- iNaturalist and Seek: no paywall of any kind, a nonprofit funded by grants
  and donations. https://help.inaturalist.org/en/support/solutions/articles/151000189329
- Komoot: recording and uploading tours is free, the first region is free
  forever, Premium sells further regions and planning extras. Pioneers (the
  contributor programme) are rewarded, never charged.
  https://www.advnture.com/features/introducing-komoot
- Strava and Google Maps (Local Guides): uploading and contributing free,
  analysis paid or nothing paid. Recorded from our own corpus.

**The one hard-paywall reference is a TOOL with no community.** PictureThis
runs a 7-day trial that converts to a USD 20 to 40 annual subscription, with a
near-unskippable onboarding paywall that deceptive.design lists as a dark
pattern. It has no contributors to lose; its data comes from its own model.
https://adapty.io/blog/paywall-newsletter-26/ and
https://www.deceptive.design/brands/picture-this

**What we take from it.** The paid line is in-the-field convenience (walks,
offline, the season as a tool, alerts), never the acts that feed the database
(find, tick, photograph, add, correct). A whole-app paywall is the PictureThis
shape and fits a product that is a tool; this one is a community, and the
arithmetic Hidde feared is real: contributions come from active users, and a
hard paywall keeps only the paying ones active after week one. This is law 3
in PRODUCT_IA.md and the 2026-08-26 ruling, now with the references written
down beside them.

**Addendum 2026-11-04: what log apps sell.** Hidde asked for something better
than walks, offline and season (season push stays free for everyone, as the
reason to come back). The closest references are apps where people log things
they experienced, and they sell depth on your own log, never the logging:
- Letterboxd (films): Pro about USD 19 a year, yearly and all-time stats pages
  and a Year in Review; Patron about USD 49 adds profile customisation, more
  stats, a listing in the Patrons directory, early access.
  https://apps.apple.com/gb/app/id1054271011
- Untappd Insiders (beer check-ins): USD 54.99 a year, statistics by month,
  year and all time, exclusive badges, export of your history.
  https://help.untappd.com/hc/en-us/articles/4409476745492 and
  https://help.untappd.com/hc/en-us/articles/4410037497748
- Geocaching Premium (find a physical thing, log it): USD 29.99 a year, all
  caches including Premium Member Only ones, filters, lists, milestones. The one
  reference that walls content, and its finders keep logging.
  https://apps.apple.com/ca/app/geocaching/id329541503

---

## A photograph of the sign beside a tree (2026-09-24)

Hidde: "vaak staat er een bordje bij een oude boom dus is het best handig om
naar een extra foto te vragen als [iemand een boom] toevoegt". A sign names the
species, often the age and the tree itself, which settles which trunk this is.

**iNaturalist.** One observation takes several photographs, added as more
evidence beside the first, and none beyond the first is ever asked for. The
extra pictures are there to help whoever identifies it, not to decorate it.

**Google Maps.** "Add a missing place" takes an optional photo and asks for
nothing else to justify the place (see "Asking somebody why a place is worth
visiting").

**What we do.** One quiet, optional control on the add-a-tree form, under the
trunk question, never a step of its own: "Is there a sign by the tree?", a
line saying what a sign usually tells, and "Photograph the sign" (app) or "Add
a photo of the sign" (web). Once taken it shows as a small thumbnail with
Remove. It is EVIDENCE, not the tree's picture: stored as
`<id>-sign.jpg` beside the photograph in the private bucket, never copied to
the shared bucket, never published, and read by the viewing pass from
out/sightings/. Web: the file hangs off the submission as `sign_photo`.

Offered on ADDING a tree only, on both surfaces. A tree we already map has a
known species and pin, so a sign is worth less there and would add a control to
the tick-off moment, which is the one screen that must stay one tap.

---

## Contributing when you are not signed in (2026-09-24)

Hidde: "het gaat er vooral om dat in de front end van de website in de flow je
naar het inloggen wordt gestuurd en dat dat wordt uitgelegd dat dat moet." Our
own earlier entry on this, below, says the options are visible to everyone and
acting needs sign-in, and it was recorded from this corpus rather than looked
up, so it never said WHEN the person is told.

**Google Maps.** The gate is at the entrance: a signed-out person is not shown
the Contribute tab at all, and adding a missing place asks for the Google
account before the form. Read 2026-09-24.

**iNaturalist.** An account is needed to post any observation, and the help
puts signing up as step one, before the observation form. Read 2026-09-24.

**So both put the account BEFORE the typing, and neither makes somebody fill a
form and discover the requirement at submit.** Ours did exactly that: the
sentence explaining it sat under the send button on the website and in a
Section footer under the button in the app, which is where it is read
afterwards, if at all.

**What we do, after one round of doing it by halves.** The first attempt moved
the SENTENCE to the top of the form, and Hidde's answer was the useful one:
"that one sentence noone will read." He is right, and it is the whole reason
the references open a door rather than print a line. So the sign-in overlay
now opens BY ITSELF for anybody arriving at the contribute flow without an
account, on both surfaces, under a heading that says what they came to do:
"You need an account to add a tree."

This supersedes the softer half of our 2026-08-21 ruling, which was that the
form is fillable by anybody and only sending needs the account.

**And then the form went behind it too**, on his "loop alle ingangen naar het
formulier langs en zet dicht". Every entrance was already gated and the overlay
opened on all of them, measured one by one: the bare menu link, kind=tree with
and without a city, city, correction from a tree page, press, and a nonsense
kind that falls back to tree. What stayed open was that dismissing the overlay
left a form anybody could fill and send, which was my own softer reading rather
than anything the references do. A signed-out person now gets the page saying
what it is for and one button, which is the Google Maps shape exactly.

One deliberate difference remains: a privacy request never triggers the overlay
and its form stays open to anybody, because asking for your own data back can
never require making an account first.

What is still unsolved, honestly: after signing in you press Send once more,
because every route into a session leaves the page and comes back. Both
references have the same shape, since there you sign in first and act once.

Read 2026-09-24:
- https://support.google.com/maps/answer/6320846
- https://support.google.com/maps/answer/9678350
- https://help.inaturalist.org/en/support/solutions/articles/151000195690-how-to-sign-up-for-an-inaturalist-account

---

## Taking a photograph of a place ON THE WEB (2026-09-23)

The app half is above, under "Adding a photograph of a place, and saying you
were there". This is the website, which had no way to accept a photograph of a
tree at all while its own tree pages said "Send us yours and it goes on this
page" and linked to a form with no file field. It could set a profile picture
and nothing else.

**Google Maps.** Add a photo is a contribution on the PLACE: it sits on the
place's own page beside the other contribution controls, separately from
checking in, and the two are counted separately. A photo of a place you cannot
find on the map is added through the "add a missing place" flow instead, with
the picture attached to that submission.

**iNaturalist.** The web uploader takes the file first and the identification
second; a photograph with no location is still a valid observation, and the
site asks rather than inventing a coordinate.

**What they agree on, and it decided our shape.** WHERE the photograph goes
depends on whether the place is already on the map, and nothing invents a
position. So we have two paths and they are not the same path:

- On a tree we map, the control is on the tree's page and writes the sighting
  the app writes, carrying that tree's id and its published coordinate. It does
  NOT tick the tree off: the person may be at a laptop, and the app's own rule
  already refuses to read "they stood there" out of "they have a picture".
- On a tree we do not map, the control is a field on the contribute form and
  the file hangs off the SUBMISSION, because there is no coordinate and a
  browser cannot supply one.

**The part worth writing down rather than rediscovering.** A browser has no
GPS worth trusting for this, so the row on a tree page carries OUR pin, and
that is a trap: CLAUDE.md lets a reader's fix upgrade a pin we have marked
approximate, and a pin confirmed from a copy of itself is exactly the circular
evidence the bridge-claim rule exists to stop. The row says in words where its
coordinate came from.

And the file input is a button with the input hidden behind it, the same shape
as the profile picture, because a bare file input is ugly on every platform and
it is what both references draw.

Read 2026-09-23:
- https://support.google.com/maps/answer/2622947
- https://support.google.com/maps/answer/6320846
- https://help.inaturalist.org/en/support/solutions/articles/151000192921-how-to-make-an-observation

---

## Cropping a profile picture (2026-12-14)

An Android tester wrote "ik wil mijn profielfoto kunnen inzoomen of uitsnijden"; Hidde: "bouw dit na". **WhatsApp** (Settings, profile photo, choose): the photo full screen under a circle, the rest dimmed, "Move and Scale", pinch and drag, Cancel and Choose. **Instagram**: the same circle over the picked photo before it is set. **Apple's own** picker with editing on (UIImagePickerController allowsEditing, as Contacts uses) titles the step "Move and Scale" with Cancel and Choose at the foot. From memory of these apps, not re-opened that day. Android has no system cropper. **Ours, iOS, Android and web**: after picking, a black full-screen step titled "Move and Scale", the circle the width less 16 a side, the outside dimmed 55%, a thin white rim; pinch (or the wheel on a computer) zooms 1 to 4 times, a drag moves, and the photo never leaves a gap inside the circle; Cancel keeps nothing, Choose keeps the square behind the circle at 512 pixels, which the editor's Save then uploads as before. One arithmetic three times with the same tests: Kit/AvatarCrop.swift, AvatarCrop in ui/AvatarCropper.kt, site/src/lib/avatar-crop-js.ts.

## Setting a profile picture on the WEB (2026-09-19)

The app has had this since the profile editor shipped: a PhotosPicker, a
64 point circle, and one Save in the toolbar that sends the picture and the
name together (Screens/ProfileEditor.swift). The website could read an avatar
and never set one, so anybody who had not installed the app had no way to
have a face at all. PhotosPicker has no web equivalent, so the question is
what a website does instead.

**iNaturalist.** The profile icon is a field on the Account Settings page,
beside the name and the about text, and ONE "Save Settings" button at the top
right saves the picture along with everything else on the page.
Read 2026-09-19, iNaturalist "Tech Tip Tuesday: Editing Profiles" and the
account-settings redesign thread on their forum.

**AllTrails.** The route is the profile image in the top right, then Settings
from the menu, then the picture in profile settings. Same shape: it lives in
settings rather than on the profile itself.
Read 2026-09-19 via AllTrails Help, "How to change your profile picture" (the
help page itself is blocked from this network; the steps are its own summary).

**What they agree on, and it is the part worth copying.** The picture is a
FIELD ON A SETTINGS PAGE, never a control on the public profile. Picking a
file only stages it; a Save writes it, with the name, in one act. And the
control is a file input behind a button, because that is the only picker a
browser has.

**What we built from it.** A "Your picture" row at the top of the Account card
on /account/settings, the app's own circle beside a "Choose a photo" button
that becomes "Change photo", and the page's existing Save doing both fields.
Underneath, nothing is re-decided: 512px on the long edge, JPEG at quality
0.8, POSTed to avatars/<user-id>/avatar.jpg with x-upsert, then the same
profiles upsert the app makes. EXIF orientation is applied rather than
assumed, because a phone leaves the pixels sideways and writes the rotation
in a tag.
## The navigation menu on a phone (2026-09-18, measured)

**Reference: AllTrails' own mobile web menu**, from the screenshot Hidde sent on
2026-09-18 ("dit is het mobile app menu van alltrails en vind ik veel beter"),
read alongside the phone-header table in "Sending a mobile visitor to the app"
below, which was gathered from komoot, AllTrails, Airbnb and Booking on
2026-09-03.

**What AllTrails does**, measured off that screenshot rather than remembered
(it is 919px wide for a 375pt screen, so every figure below is the pixel
divided by 2.45):

| Part | What it is |
|---|---|
| The panel | a full-screen white sheet, not a dropdown. It covers the page and scrolls. |
| Top row | their wordmark on the left, a 35pt circled X on the right |
| First control | one full-width dark pill about 47 tall, "Ga verder in de app", with a phone glyph |
| Sections | three, each a ~23pt bold heading with a chevron on the far right; Verkennen open, Opgeslagen and Winkel folded |
| Rows | about 45 tall: a 32pt light grey circle holding a stroke icon, then a ~17pt label |
| Dividers | one hairline between sections, nothing between rows |
| The account | at the very bottom, as full-width grey pills (Aanmelden, and a second one below it) |

**Three things in that which are the convention rather than their taste**, and
which Airbnb and Booking do the same way: the menu is a full sheet with an
explicit close, the account sits at the BOTTOM and browsing at the top, and
every row carries an icon in a tile so the list is scanned rather than read.
What is theirs alone is the folding: they have roughly twenty-five
destinations, so sections that fold are the only way that list fits. Ours has
ten.

**The one trap in this entry, because a later reader will hit it.** The
2026-09-03 entry below says we refuse "the full-screen sheet from the same
screenshot", and that is about a DIFFERENT sheet: the app-download interstitial
AllTrails throws over the page on arrival from search, which Google names as an
intrusive interstitial and penalises. A menu the reader opened by tapping the
menu button is not an interstitial in that sense and never was. Nothing about
copying their menu reopens that decision.

**What we do not copy: their row order.** Their Explore section opens on
"Routes in de omgeving", which is nearby routes, because that is what somebody
holding a phone outdoors wants first. Ours opens on Map for the same reason,
and `/explore#near` already exists and already triggers the locate control
(site/src/lib/map.ts), so a "Trees near me" row is a real destination rather
than a thing to build.

**What shipped, 2026-09-19.** Three drafts went to him in
drafts/menu-options.html and he picked the flat one ("let's do 2"): their
sheet, their rows, their tiles, their loud control at the top and their
account at the bottom, with every section open. Below 800px `.nav-drop-menu`
is now that sheet; above it the dropdown is untouched.

Two details worth keeping, because both cost time to find. The bar sets
`backdrop-filter`, and a filtered ancestor is the containing block for its
fixed children, so `inset: 0` on the sheet resolves against the 56px BAR and
not the viewport; explicit top/left plus width and height is what survives
either way. And the language row that the drafts put at the foot was dropped:
the picker is a row of autonyms and it already lives in the footer, which is
where AllTrails and komoot put theirs (LanguagePicker.astro, 2026-08-22).

Source: Hidde's screenshot of alltrails.com in Safari, 2026-09-18, kept with
the proposal in drafts/menu-options.html.

---

## Settings in the phone menu (2026-12-03, from memory)

Hidde: on mobile web nothing said Settings was behind My trees (the gear on the profile). Sites whose phone menu is a sheet list Settings as a row in the account group: AllTrails, Strava, komoot, and Airbnb's Profile list (Account settings near the top). Instagram and Polarsteps keep only the gear on the profile, but they have tabs, no menu sheet. Nobody puts a loose gear button inside a menu sheet. Signed-in menus could not be reopened, so this is from memory.

What we do: a third row in the phone sheet's Yours group, after Activity: Phosphor gear-six in the same tile, the existing "Settings" string (`yourAccount`), to /account/settings. Phone only; desktop keeps the face to the profile and its gear, and the profile gear stays on both. Base.astro.

---

## A my-location control over a bottom sheet (2026-09-13)

Written because this one control has been reported four times and fixed three
times without anybody looking up what it is copied from. The entry it needed
did not exist, so each fix argued from the previous fix.

**Google Maps.** The my-location control floats just above the bottom sheet and
rides with it while the sheet is at its collapsed and middle stops. When the
sheet expands, the control does NOT keep climbing: the sheet slides over it and
it is simply covered, and it comes back as the sheet comes down.

**Apple Maps.** The opposite answer to the same problem. Its map controls sit in
the top right and are pinned there; they do not move with the sheet at all.

**What both have in common, which is the part that matters here:** the control
stays in ONE region of the screen. Neither of them has a control that travels
the height of the display as a sheet is dragged.

**What we had.** Ours rode the sheet the whole way and faded out over the top
half of the screen, so dragging the list up carried it across the map and over
the search field and the filter chips (Hidde, 2026-09-13: "het lukt me nog
steeds het centre knopje weg te slepen bij map als ik de lijst naar beneden en
boven sleep"). That was not either reference. It came from a fix on 2026-09-04
that bundled two changes, removing a clamp and removing the control from the
view hierarchy at the full stop; only the second was the bug.

**What we do.** Google's, because it keeps the control near the thumb: it rides
to the tallest stop below full and then stops, and the sheet covers it. The
arithmetic is `TreeMap.recentrePlacement`, and it is tested rather than
eyeballed.

**Source: none captured.** Both references are named in our own corpus for this
exact control (TreeMap.swift, 2026-08-29 and 2026-09-04) and Apple's own maps
HIG page would not render to text from this sandbox. Treat this entry as the
weaker kind the top of this file describes, and re-check it on a phone before
leaning on it again.

---

## Kilometres or miles (2026-09-12)

Hidde, after the cross-platform sweep found the app reading the phone's locale
while the website spoke kilometres to everybody: "die mijl km optie doe gewoon
de benchmark na en bouw."

**Google Maps.** Decides automatically from your region by default, detected
from the device's location, SIM or account region, and keeps the override in
Settings on mobile. On desktop there is no toggle in the map at all: it follows
the Google account's region.
Read 2026-09-12, support and how-to pages for Google Maps distance units.

**AllTrails.** One Units switch (Imperial / Metric) under account Settings on
the website, and under Settings on the phone. It is the same account, so the
choice follows you between the two.
Read 2026-09-12, support.alltrails.com "How to switch between imperial and
metric".

**komoot.** Account Settings, "Language and Units", distance and elevation
together, applied on web and app alike.
Read 2026-09-12, support.komoot.com "Manage account preferences".

**What all three agree on, including what none of them does.** The default is
automatic from the reader's own region, never a question asked on arrival. The
override is one switch, in settings, per ACCOUNT rather than per browser, so it
crosses devices. And nobody puts a unit toggle next to a distance on the page,
which was the shape I would have reached for first.

**What we built from it.** units-js.ts converts from the reader's region with
nothing stored; the switch writes profiles.units, the same column the app
already writes. It stood on /account until 2026-09-18, which is the profile
rather than the settings; it is a row on /account/settings now, beside the
app's own Distances row and where all three references keep theirs.

---

## Filters over a map (2026-09-12)

**Google Maps.** A single horizontally scrolling row of capsule chips over the
top of the map, and nothing else. No sheet, no Apply button: a chip takes
effect the moment it is pressed.

**AllTrails and Airbnb.** A Filters BUTTON that opens a sheet with many
controls and an Apply. That is the right shape for eight or twenty filters and
the wrong one for four, because a sheet costs two taps to change one thing.

**Our own app** draws the chip row, which is why the website now draws the same
one: same capsules, same words, same order.

**The count of chips is the decision, not the shape.** MapFilters.swift defines
five and the app's row shipped four for a while; today it carries the walk
chip, Favourites, My trees and Species, because Hidde cut the others and the
reasons are recorded in MapTab.swift: at-their-best is a pulse on the pins
rather than a filter, with-a-photo was doing the editorial order's job, and
within-2-km was doing the distance-ordered list's job.

**And a chip has an ANATOMY, not just a shape (2026-09-17).** The row above was
right about the pattern and wrong in every detail for five days, which Hidde
named: "de filters zien er totaal slecht uit neem de app als voorbeeld." What
FilterChip.swift actually draws, and what the website now copies: an icon at
the head of the label, a 13pt MEDIUM weight (not bold), a 34-tall capsule,
white on a hairline border with a soft shadow, moss when it is on, and all of
that inside a 44-tall tap target. The website had 44-tall slabs with no icon, a
600-weight label, and a native select that Safari's 16px floor blew up larger
than the three buttons beside it. Two heights are the whole trick and the web
needs a pill INSIDE the button to get them, including under a <select>, which
becomes the chip's invisible tap layer rather than the chip itself.

Read from the products and from our own app, 2026-09-12; the anatomy from
FilterChip.swift, 2026-09-17.

**The chips add up (2026-11-04, Hidde: "build this").** In the app, Want to
visit and Collected cleared every other chip; the website's never did. Now each
chip changes only itself on both surfaces, as Google Maps' and Airbnb's do. The
species chip still turns off when tapped while on (2026-08-25 ruling, both
surfaces); reopening its list instead was proposed and dropped.
## Porting a control to another language (2026-09-12)

Not a new interaction, so no reference lookup was owed: the worth-it control's
own shape is already recorded here and in its header (Google Maps keeps its
rating and "Suggest an edit" apart, AllTrails separates the star rating from
reporting conditions, YouTube and Reddit separate the vote from Report; opinion
and error report are siblings, never nested). Nothing about that changed when
it reached the other seven languages.

What IS worth writing down, because it is where a port goes wrong: **decide per
string whether it is read or whether it is DATA.** The chips' `data-reason`
stays English in all eight languages, because it is the value written to the
submissions table and Step 0b groups reports by it; translating it would split
one report kind into seven and the split would be invisible. Only what a person
reads is looked up. The same test that CLAUDE.md's both-surfaces rule applies
between app and web (is this an ANSWER or a RULE) applies between languages.

And a string that lives inside a SCRIPT is a string in one language. Three had
to move onto the element before this port was honest: two in worthit-js.ts and
one in share-js.ts, each of which would have printed English over the
translation the moment somebody used the control.

Recorded from this session's own work, 2026-09-12.

---

## Tapping into a field on a phone (2026-09-12)

**Reference: Safari on iOS itself, which is the constraint rather than a
choice.** A field whose text computes under 16px makes Safari zoom the whole
page in on focus, and it does not zoom back out when the field is blurred. So
15px is not slightly small: it is a page that jumps when somebody taps it and
stays jumped. There are exactly two ways out and only one of them is allowed
here: meet 16, or pin the viewport with `maximum-scale=1`, which stops the zoom
by taking pinch-zoom away from everybody including the people who need it. So
16 is a floor rather than a preference.

Ours: `.at-search input` was already written at 16px on purpose. The homepage
search still zoomed, because a rule three hundred lines further down the
stylesheet matched it with equal specificity and won on order. That is the part
worth remembering: the number being right where you wrote it does not mean it is
right where it lands, so this is measured as computed style at 375px in
scripts/smoke_test.py rather than read out of the CSS.

No reference-product lookup captured, and it is owed: this container's egress
proxy blocks alltrails.com and developer.mozilla.org alike, so nothing could be
probed from here. What this entry rests on is the platform behaviour and Hidde's
own phone ("als je op mobile web op zoek klikt zoomt ie raar in", 2026-09-12),
confirmed by measuring our own pages. Somebody on an unblocked machine should
measure what the reference apps actually ship and add the numbers.
## Several photographs of one tree (2026-09-12, benchmarked)

Hidde, sending a close-up of the Munakata camphor beside the wide shot already
on the page: "Moeten we het niet ook mogelijk maken om meerdere afbeeldingen
per boom te hebben ik vind het zonde dat deze niet zichtbaar is", then: "Please
convention benchmark the ui of having multiple pictures."

Two separate interactions, benchmarked separately because they answer different
questions: how a reader LEARNS there is more than one, and how they move
between them once a picture is open.

### What the references actually do

| Product | How you learn there is more | How you move between them | Where it was read |
|---|---|---|---|
| iNaturalist observation | A row of small thumbnails under the lead image; all photos, active one marked | Click a thumbnail, or a "mini carousel" inside the enlargement, with drag-to-reorder for the owner | [forum.inaturalist.org](https://forum.inaturalist.org/t/what-is-proper-way-to-present-an-observation-with-multiple-images/42663), [iNaturalist blog](https://www.inaturalist.org/posts/34152-multiple-photos-per-observation) |
| Airbnb listing | Five images in a grid; a "show all photos" button | Lightbox over the page | [tearthemdown.substack.com](https://tearthemdown.substack.com/p/airbnb-product-teardown), [wp-modula.com](https://wp-modula.com/airbnb-inspired-image-gallery/) |
| Wikipedia Media Viewer | The article's images are already in the page | Chevrons left and right, a counter, credit along the bottom, arrow keys; the original one step further in | recorded here 2026-09-03 |
| Apple Photos / iOS viewers | Nothing on the photo itself | Horizontal swipe. Apple's page control is "a row of indicator images, each of which represents a page in a flat list" and is the dots pattern, used for flat lists rather than for a photo viewer | [developer.apple.com, Page controls](https://developer.apple.com/design/human-interface-guidelines/components/presentation/page-controls/) |

### Two findings worth more than the layouts

**Airbnb's own teardown says 100 percent of guests who complete a booking
opened the listing's photos, and names "vertical photos displayed at half the
size of horizontal photos" as a real fault they fixed.** Our close-up is
vertical and our hero is a 300 point landscape crop, so this is our problem
too, not a listing-site problem. Checked: in the lightbox the portrait renders
359 by 479 inside a 375 by 748 frame under `object-fit: contain`, which is
correct. It would NOT be correct as a lead, where the hero's `cover` crop would
show a narrow slice of it. Worth remembering when choosing which picture leads.

**iNaturalist's documented failure is the one to copy avoiding**: "If an
observation has more photos than fit in the thumbnail row, the Identify
interface doesn't show them all and there is no indication that there are more
photos." A thumbnail row that silently truncates is worse than no row. Ours
scrolls horizontally rather than truncating, and the viewer carries an explicit
"Photograph 2 of 3", so the count is never inferred from how many thumbnails
happen to fit.

### What we do, and the two deliberate deviations

Web: hero, a scrolling thumbnail strip under it, and a lightbox that pages with
chevrons, a counter, arrow keys and a horizontal swipe. App: the same hero and
strip, paging by swipe with a counter and no chevrons, because Apple Photos has
none and a chevron on a phone is a web habit. This is the both-surfaces rule
working as written: the DESIGN differs, the behaviour does not.

**Deviation one: the strip holds the EXTRAS, not the whole set.** iNaturalist
and Google Maps put every photo in the row and mark the active one. With two
pictures that draws the hero twice, once big and once small, which reads as a
bug rather than as a gallery. Their rows are the entry point INSTEAD of a big
lead; ours sits under one. Revisit if a tree ever carries six.

**Deviation two: no "show all photos" button and no grid.** Airbnb's grid and
Material's carousel layouts are built for twenty pictures. A tree has two or
three, and scarcity is the rule here, so the row IS the whole set.

---

## Helping somebody be SURE which one they found (2026-09-07)

Hidde, testing in Nara: "deze hele flow zou je moeten benchmarken... als de
gebruiker overtuigd is is het prima maar anders moeten we helpen sturen."

**Reference: Merlin Bird ID (Cornell Lab).** Photo ID offers a SHORT LIST of
possible matches and the confirmation is an explicit tap, "This is my bird!",
which is what puts it on your life list. The instruction Cornell gives with it
is the part worth copying: Merlin's suggestion is the BEGINNING, and you decide
by comparing the bird against Merlin's example photographs, sounds and species
details. The app's job is to hand you the material to compare with; the call is
yours.

Read across: our equivalent of "example details" is `how_to_recognise` and the
tree's own photograph. That is why the line reaching the phone matters more
than any wording on the sheet. Nara had none on any of its fourteen trees, so
there was nothing to compare against and the question was unanswerable.

**Reference: geocaching.** Three log types, and the second one is the point:
Found it, **Didn't find it (DNF)**, Write note. DNF is first-class and actively
encouraged, and Groundspeak's own blog says why: a DNF tells other players the
cache is harder than advertised, tells the owner to check their coordinates,
and **a SERIES of them means the thing is missing or in the wrong place.**

Read across, and this is the argument for the button existing at all: "I am not
sure which" is a DNF. It is not a lost contribution, it is the only signal we
have that a pin is wrong or a description is missing. Two of them on one tree
should put that tree in front of us, exactly as a run of DNFs does for a cache
owner.

**What does NOT transfer: photographing a leaf to confirm.** It is the obvious
idea and it answers the wrong question. A leaf settles the SPECIES, and the
case that defeats people is three Japanese cedars 150 metres apart, where the
species is identical and the individual is not. What settles an individual is
the surroundings in the frame (the hall behind it, the path it stands on), a
geotag, or a tape round the trunk. So when we ask for a second photograph, ask
for a step BACK, not a step closer.

Read 2026-09-07:
- https://support.ebird.org/en/support/solutions/articles/48001271537-merlin-photo-id-in-manage-media
- https://www.geocaching.com/blog/2013/02/why-to-log-a-dnf/
- https://www.geocaching.com/blog/2014/03/dnf-for-the-good-of-all-humanity/

---

## Marking a first (2026-09-07)

Hidde: "je wilt mensen die als eerste een foto toevoegen soort van echt
felicitatie geven. Ook als ze niet de eerste zijn maar als eerste toevoegden
aan hun bomen. Je hebt m gevonden!"

Two different things, and the references disagree about the second on purpose.

**Reference: geocaching's FTF.** First To Find is the most popular unofficial
statistic in the hobby, people travel to claim one, and owners leave a gift for
whoever signs the log first. It is not an official feature at all; the community
built it, which is the strongest evidence there is that being first matters to
the kind of person who does this.

Ours is exact and rarer than theirs: **the first photograph of a tree.** Around
two thousand of ours have never been photographed by anybody, so the chance is
real, and unlike a geocache FTF it leaves something behind for every visitor
afterwards.

**Reference: Strava.** No personal record on the FIRST time you ride a segment.
Achievements start on the second, because a first has nothing to compare
against and marking it would make the mark meaningless.

**Reference: Merlin's life list.** A species you have never recorded IS marked,
every time. The difference from Strava is scarcity: you cannot see your first
kingfisher twice.

Read across, and it decides the case Hidde raised. "First in your own trees" is
Strava's case, not Merlin's: every tree you tick is one you have never ticked,
so celebrating it celebrates nothing. What is Merlin-shaped and worth marking is
the first of a KIND: your first tree at all, your first in this city, your first
of this species. Those are lifers. The tick itself stays quietly satisfying.

Read 2026-09-07:
- https://www.geocaching.com/blog/2014/11/how-to-claim-a-geocaching-ftf-first-to-find/
- https://support.strava.com/en-us/articles/15402021-your-activity-s-top-results

---

## Saying "I do not know" when the app asks you to choose (2026-09-07)

**Reference: iNaturalist.** An observation may carry no identification at all.
That state has a name of its own ("Unknown"), it is not an error, and other
people resolve it afterwards. So not knowing is a first-class answer, never a
dead end and never a reason to lose what somebody sent.

**And the sharper half, which is iNaturalist's own guidance rather than its
UI:** a blank is the WORSE answer, because it drops out of every queue somebody
is working through. They tell you to pick the broadest thing you are sure of,
"plants" or "insects", so the observation reaches the person who can finish it.

Read across to us: "I am not sure which" must carry the SHORTLIST we showed,
not a blank. "It is one of these three, here is the photograph" is a brief;
"unknown" is a coordinate and a shrug.

What this replaced, and why it was not a small thing. The picker offered two
ways out, pick one or "None of these", and an unsure person had to lie either
way: picking is a guess that puts a photograph on the wrong trunk, and "None of
these" files a tree we already map as a new one. The third answer is the only
honest one and it is also the most useful, because being told two trees cannot
be told apart is a fact about the pages, not a failure by the person.

Read 2026-09-07, after Hidde stood in Nara and could not tell which tree the
list meant:
- https://help.inaturalist.org/en/support/solutions/articles/151000192921-how-to-make-an-observation
- https://forum.inaturalist.org/t/if-not-sure-is-it-better-to-try-and-be-specific-with-i-d-or-leave-it-vague/35791

---

## A compass direction beside a distance (2026-09-07)

**Reference: AllTrails, Google Maps, Komoot.** All three print a compass WORD
and never a bearing in degrees, and eight points rather than sixteen. "40 m
north-east" is something somebody standing between two trees can act on; "37
degrees" and "north-north-east" are not.

Ours sits in the candidate list of the collect sheet, where a bare "40 m" told
a reader nothing they did not already know.

---

## Naming the species of a tree somebody added

**Reference: iNaturalist's identify screen.** A searchable list of taxa, with
computer vision suggestions above it, and the tick is always the person's to
give. Nothing is assigned on their behalf.

**How location is used there, which is the part worth copying exactly.** The
suggestions come from the PHOTOGRAPH. Location is a second model on top of it
(their Geomodel) that FILTERS and labels the visually similar candidates as
"Expected Nearby". So the picture identifies and the place narrows; the place
never identifies on its own.

We measured what happens if it does, on 2026-08-29, because it is the free
version and the temptation is obvious. Over 1,945 published trees, the
commonest species within 500 metres is the right answer 9 percent of the time.
Tighter is worse, because a curated set avoids repeating a species in one park.
So our list is ORDERED by what grows nearby and claims nothing, until there is
a model reading the photograph. See DECISIONS.md 2026-08-29.

**A name not on the list is still typeable**, the ordinary tag-field behaviour,
and offered only when nothing matches what was typed. Offering it beside a
matching row invites a second spelling of a name we already have.

Read 2026-08-29:
- https://help.inaturalist.org/en/support/solutions/articles/151000170368-which-taxa-are-included-in-the-computer-vision-suggestions-
- https://www.inaturalist.org/blog/84677-introducing-the-inaturalist-geomodel

---

## Picking a photo from the camera roll, and where it was taken

**Reference: iNaturalist.** The camera roll is the ordinary route, not the
exception: press and hold the camera button, or tap the plus and choose the
gallery. Date, time and location are read from the photo's own metadata, and
anything missing or misread is filled in or corrected by the person afterwards.

**A photo without a location is never refused.** The observation is created and
kept, and is graded Casual rather than blocked. Only rising to the verified
tier needs photo, date and location all three. The grading is on COMPLETENESS
and not on trust: a pin the person dragged into place counts exactly as much as
one read out of the EXIF.

**Reference: Apple.** The conventional picker is `PHPickerViewController`, not
the older `UIImagePickerController`. To get the photo's location it must be
built with `PHPickerConfiguration(photoLibrary:)`, which returns an
`assetIdentifier`; the location and the creation date then come off the
`PHAsset`. That path needs photo library authorisation.

**The picker's own Location switch is remembered** (measured 2026-12-27, iOS
18.6 and 26.5): Options, Location, is on by default and the picker says
"Location Is Included". Switched off once it stays off for that app, and the
file then carries its date and no place. The app can neither read nor set it.

Read 2026-08-28:
- https://help.inaturalist.org/en/support/solutions/articles/151000197160-how-to-make-an-observation-with-the-inaturalist-iphone-app
- https://www.inaturalist.org/posts/89210-getting-to-research-grade-or-casual-status
- https://www.inaturalist.org/posts/6020-getting-started-make-observations-from-photos
- https://developer.apple.com/forums/thread/660696
- https://help.inaturalist.org/en/support/solutions/articles/151000197162-inaturalist-next-app-permissions

**The map you place it on, when the photo does not say (2026-12-17).** Somebody
adding an older photo is rarely standing at that tree: a reader in Kent got her
own street and her tree stood 50 km off. The map opens on the region (100 km
across). **Reference: OpenStreetMap's iD editor**, which shows "Zoom in to edit"
and takes no point until the map is close enough. So past 3 km across our button
reads "Zoom in to the tree" and zooms to the spot under the pin; then it reads
"The tree is here". iD's prompt and its minimum zoom are confirmed in
https://lists.openstreetmap.org/pipermail/rails-dev/2024-March/030390.html ; that
its prompt is itself the zoom button is from memory.

**And it waits until the map was moved (2026-12-27).** A photo without a
location opens the map near the phone, and one press confirmed that spot as the tree's. Until a finger, an address, the
locate arrow or a dropped pin has said where, the button is quiet and reads "Move
the map to the tree". Reference: our own Move the pin (PlacePin), which has only
let you send after 5 m since it was built. `PinStart.mayPlace`, both phones.

---

## Recording what you found, when the database may or may not know it

**Reference: Seek (iNaturalist).** You point the camera and it tells you what
you found. It does not ask first whether you think the thing is in its
database. So there is one button and one camera, and the outcome is resolved
afterwards from where the shutter fell. "Add" and "collect" survive as outcomes
we report, never as a choice on the way in.

Recorded from our own corpus, 2026-08-23 (Hidde: "add en collect zijn wel
moeilijk uit te leggen"). No source URL captured at the time.

---

## The camera itself

**Reference: the system camera.** `UIImagePickerController` wraps the control
every phone owner already knows. A hand-built AVCapture viewfinder is exactly
the kind of invention the rule forbids.

Recorded from our own corpus. No source URL captured at the time. Note that the
entry above supersedes this one for the LIBRARY half: the system camera stays
right for taking a photograph now, and PHPicker is the convention for choosing
an existing one.

**ON ANDROID, INSIDE THE APP (2026-12-02, Hidde: "Ja, bouw het").** Android
has no system camera that runs inside an app: its equivalent of
UIImagePickerController is an intent to the phone's camera app, which sends
ours behind it, and behind is where Android ends an app when memory runs short
(106 background memory kills in 30 days, none on screen; a tree being added
lives in memory only, hard rule 11, so it was lost). So Android draws the
camera itself with Google's own library, CameraX, and copies the system
camera's shape as the iPhone shows it rather than inventing one: the
viewfinder on black, a white ring-and-disc shutter centred in the bottom bar,
the front/back switch to its right, close at the top left (Android's ✕), and
after the shot the photograph with Retake left and Use photo right, the
iPhone's own words. In-app cameras on Android (WhatsApp, Instagram, Google
Lens) share that layout. No zoom or flash control on screen: the iPhone's
system camera has them, ours leaves flash on Auto as the iPhone's starts.
Recorded from our own corpus and memory of those apps; no source URL
captured. ui/InAppCamera.kt, data/android-parity.json "The camera".

---

## A sign-in button

**Reference: the provider's own published asset.** Apple and Google both
publish the button, its mark and its wording. Use the asset. Where no official
asset exists, copy the reference product rather than designing one.

Recorded from our own corpus, 2026-08-20, after a "Continue with Google" button
shipped as a plain bordered pill with no mark on it. Caution and invention are
not the same thing, and a sign-in button is the most convention-bound control
that exists.

---

## The shape of a sign-in sheet

**Reference: AllTrails' own web sheet, 2026-09-17.** Hidde photographed it on
his phone and told me to rebuild ours on it, after calling our version "weer
bijzonder lelijk". The screenshot is the source: alltrails.com refuses
ClaudeBot and Mobbin, Banani and PageFlows are all unreachable from here, so
nothing about their screen is described from memory.

**MEASURED OFF THE SCREENSHOT RATHER THAN EYEBALLED**, after a first pass that
matched the shape and got four numbers wrong by being creative with them
(Hidde: "doe je best het echt zo dicht mogelijk hier op de laten lijken niet
zelf creatief worden"). The capture is 1206px wide for a 402pt phone, so
everything divides by three:

| | reference | ours now |
|---|---|---|
| side inset | 24pt | 24 |
| button height | 48pt | 48 |
| button width | 353.7pt | 354 |
| gap between buttons | 16pt | 16 |
| icon tile | 56pt square | 56 |
| headline | cap 19.7pt, 33pt line pitch, so ~28px at 1.2 | 28px / 1.2 |
| sheet | off the bottom, top corners only | same under 600px |

The first pass had the icon at 104px (nearly double), buttons at 56, gaps at
10, and a centred card instead of a sheet. Every one of those was a guess
dressed as a decision, and the fix was arithmetic rather than taste.

**The app's sheet and the blank band at its foot (2026-10-09, after Hidde
had called the vertical alignment off three times).** A SwiftUI `.height`
detent is the height ABOVE the bottom safe area; the system adds the home
indicator's 34pt to the sheet and lays it out empty under the content, so
30pt sat above the icon and 46 under the fine print whatever the padding
said. Apple's own short sheets (the share sheet, action sheets) size to
their content on the floating card of iOS 26 and keep the indicator's room
on the edge-to-edge sheet of iOS 18. Ours does the same now: on iOS 26 the
detent is the content minus that inset and the content fills the card, on
iOS 18 nothing is subtracted. `Screens/SignIn.swift`, measured on both.

**AND THE SHEET'S ACTUAL SUBJECT IS THE APP, which the first two passes
missed.** Their headline is "AllTrails werkt beter in de app" and their loud
button is "Ga verder in de app"; the Google button and "Meer opties" are what
sits BELOW the rule. Twice this was rebuilt as a sign-in sheet wearing their
layout, with our own Apple button in the loud slot, until Hidde said it plainly:
"ik wil dat je daadwerkelijk de open in app functie erin bouwt". The rule
separates continuing from signing in, not one provider from another.

**IT IS TWO SCREENS, and the second one is a LIST OF ROUTES rather than a
form.** Hidde's second photograph, 2026-09-17: "More options" replaces itself
with every remaining provider, each a filled grey pill with the provider's mark
at the leading edge, and the typed route is a BUTTON reading "Verdergaan met
e-mail". The address is asked for only after that, on a step of its own. Our
first attempt dropped a text input straight into the sheet, which makes the
second screen a form with buttons stacked above it.

Their expanded order is Google, Facebook, Apple, email, and ours is the same
list with Facebook taken out (Hidde's instruction, and we have no such
provider): Google on the front screen, Apple and email revealed by More options.

**That took two goes, and the wrong one is worth recording because it was
reasoned rather than guessed.** The first build put Apple in the front slot,
arguing in the code and in this file that Apple's guidelines require their
button to be no less prominent than any other. Hidde, 2026-09-17: "Google hoort
daar Apple is de optie die vertoond wordt als je more options klikt net als bij
alltrails." He is right, on both halves. Apple's prominence rule is an App Store
review requirement about an APP that offers a third-party sign-in; a website is
not reviewed by Apple and the rule does not reach it. And the reference settles
it anyway, because AllTrails ships Sign in with Apple and still puts Google in
front of it. A guideline quoted out of its scope is exactly the "eigen idee"
this whole section exists to stop.

**THE VERTICAL RHYTHM, which is the part that reads as quality and the part
nobody can name.** Hidde, after a rebuild whose elements were all correct:
"verticale spacing ziet er beter uit bij alltrails let op dat soort dingen
onthou dit". Measured off both screenshots:

| | reference |
|---|---|
| pill height, loud and quiet alike | 48pt |
| between two adjacent pills | 16pt |
| across the rule, loud pill to next | 51pt |
| headline to the loud pill, no subtitle | 32pt |
| icon to headline | ~25pt |
| sheet top to icon | 60pt |

These live in `scripts/layout_rules.py` and `scripts/smoke_test.py` measures the
rendered sheet against them on every push, in both shapes, because spacing is
the one fault that survives a screenshot. Three had already got through in an
afternoon: an `<a>` computing a 50pt pill among 48s, a rule block at 61, and a
headline left 8pt above a button because hiding the subtitle took its margin
with it. Every one was invisible to the eye and obvious in a number.

**What they actually do, top to bottom.** A close cross in a grey circle, top
right. The app icon as a large rounded tile, roughly 104px, centred. A big bold
headline over two balanced lines. ONE dark filled pill at full width, tall. A
hairline rule with the word "of" sitting inside it. Then two FILLED GREY pills:
the provider, and "Meer opties" holding everything else. No small print at all.

**The one rule worth carrying away: two weights, never three.** One loud
button answers the question and everything else is the same quiet grey. Ours
had a black Apple and a green send of equal weight, so the eye had no landing
place, plus an outlined Google as a third weight. Filled grey is what lets a
secondary sit there without competing, and it is why an outline is the wrong
tool for it.

**Three things ours does differently, each on purpose.**

The small print STAYS. Their sheet carries none; our sentence about what
personal data we hold is fixed by CLAUDE.md and may not be softened or
shortened. It got quieter, not smaller in meaning.

"More options" is back, and it is NOT the control removed on 2026-08-20. That
one was a link to /account carrying the same single email form, a fork in a
road somebody was already walking down. This one discloses in place and reveals
something the sheet does not already show.

**And it is CENTRED, which contradicts what the app chose two weeks earlier.**
The entry below records Apple's WWDC25 move to leading alignment and Hidde
picking it for the app sheet on 2026-09-01. This reference centres, and he
picked the reference. The two surfaces now disagree because somebody decided,
rather than because one of them was forgotten, and that is the only version of
this disagreement worth having.

The dark slot holds the strongest tap route available, which on a phone is
"Continue in the app" and everywhere else is Google. Apple sits on the second
screen as a grey pill, the same weight every other route there carries.

---

## Sign in with Apple ON THE WEB, and why it is not the app's flow

**Looked up 2026-09-12**, when Hidde asked why Apple login was missing on
mobile web. Apple's own HIG and button pages are JS-rendered and did not yield
their numbers to a fetch, so what is recorded here is what was verified from
Supabase's own Apple guide and from our own two code paths, and the parts that
could not be read are named as such rather than guessed.

**The two flows are not the same flow, which is the whole answer.** The APP
holds a native Apple credential and posts it: `/auth/v1/token?grant_type=id_token`
with the id token and the nonce. Apple accepts the BUNDLE ID as the audience
there, so that route needs no web registration at all. A BROWSER has no such
credential, so the web takes the ordinary OAuth redirect,
`/auth/v1/authorize?provider=apple`, byte for byte what our Google button
already does. That flow authenticates US to Apple, and Apple will not take a
bundle id for it: it wants a **Services ID** (a second identifier for the web
half) plus a **.p8 signing key**. Both are created in the Apple Developer
account and cannot be made from a build.

Supabase's guide adds one ordering detail worth keeping, because it is the fix
for an error that reads like something else entirely: in the provider's client
ids list the **Services ID goes before the bundle id**, and that is what avoids
"Unacceptable audience in id_token". The callback to register on the Services
ID is `https://<project>.supabase.co/auth/v1/callback`.

**The button, and why ours is drawn rather than Apple's own.** In the app,
`SignInWithAppleButton` IS Apple's control and nothing about it is adjustable,
which is what the entry below is about. On the web Apple ships that control
only through Sign in with Apple JS, a third-party script in the product and
therefore hard rule 5, and we do not need it, because Supabase performs the
OAuth. So on the web NEITHER provider hands us a control: both buttons are ours
to draw, and the honest resolution is the opposite of the app's. There the two
cannot agree and the entry below explains the gap; here they can, so Apple's
button inherits the Google button's geometry whole, same height, radius, type
size and mark column. Measured at 375px: both 276 by 44, same left and right
edge.

Apple's appearances are black, white and white-with-outline. On the second
screen every route is a grey pill of equal weight, so Apple wears the dark mark
on our cream ground rather than a black fill, which is the white appearance and
one Apple publishes.

**Their prominence rule does not apply here, corrected 2026-09-17.** It asks
that the Sign in with Apple button be no less prominent than the other options,
and the first build of this sheet read that as a licence to put Apple in the
front slot with Google behind a disclosure. The rule binds an APP offering a
third-party sign-in, which Apple reviews; a website is not reviewed and the
guideline does not reach it. AllTrails, which ships Sign in with Apple, puts
Google in front of it. Hidde ruled the same way. The full record is in the
sign-in sheet entry above.

- https://supabase.com/docs/guides/auth/social-login/auth-apple
- https://developer.apple.com/sign-in-with-apple/usage-guidelines-for-websites-and-other-platforms/
- https://developer.apple.com/design/human-interface-guidelines/sign-in-with-apple

**The name, looked up 2026-11-02** (Hidde, after a Paris ambassador showed as
"Tall Ginkgo 6205": "ik wil dat je het gat dicht op app en web"). Apple puts no
name in the id token, and hands it over once, on the first authorisation. Supabase's
Apple guide says so for the redirect above in so many words: with the OAuth flow
the user's full name is not accessible from Apple's response; it comes only through
the native SDKs or **Sign in with Apple JS**, and the guide's own advice is to take
it from there and store it with `updateUser` or in a profiles table. So the
redirect route can never give us a name, whatever we change on our side. The way
that does is the one this entry set aside on 2026-09-12: Apple's JS script on our
page, the name read from its response, the id token posted to
`/auth/v1/token?grant_type=id_token` as the app does. That needs our own domain
and return URL on the Services ID in Hidde's Apple account, and the script is a
third party in the product (hard list 5), so it waits for his yes. The app's half
was a timing bug, fixed the same day: the name was saved only at a cold launch.

---

## Two sign-in buttons stacked, and why they cannot fully agree

**Looked up 2026-09-01:** Apple's Human Interface Guidelines and
https://developers.google.com/identity/branding-guidelines, read rather than
remembered.

**What each provider specifies, and they differ.** Apple's
`SignInWithAppleButton` is Apple's own control: it centres its mark and its
words together as one group and derives its type size from the button's height.
Nothing about that is adjustable. Google's spec puts their mark at the LEADING
edge with 16 points of padding on iOS, at 14 point text, with the mark larger
than the type.

Follow both literally on one sheet and you get what Hidde saw twice: one mark
at the left edge and one near the middle, one large label and one small.

**What Google actually forbids** is altering the mark itself: "You can't change
the size or color of the Google 'G' logo. It must be the standard color
version." They permit a custom button outright, while recommending their SDK.
Apple effectively does not, so ours is the only one of the two that can move.

**So: ours matches theirs.** Mark and label centred as one group, label at the
same size Apple draws, mark sized against Apple's rather than by Google's own
ratio. `Screens/GoogleButton.swift` carries the numbers and the measurements
behind them.

**The residue, so nobody chases it again:** the two marks still sit about 7
points apart, because "Google" is a wider word than "Apple" and both groups are
centred. Both are perfectly symmetrical about the screen's centre; the gap is
arithmetic, not a mistake. Closing it entirely means replacing Apple's own
button with a hand-drawn one, which is the thing the entry above was written
against.

---

## Alignment on a sheet, centred or leading

**Reference: Apple, WWDC25 "Get to know the new design system".** Typography is
"now bolder and left-aligned to improve readability in key moments like alerts
and onboarding". Apple has moved its own onboarding sheets off centre.

Ours followed on 2026-09-01, sign-in sheet first, chosen by Hidde from
photographs of both ("rechts ziet er beter uit"). The rule that came with it
matters more than the alignment: it is a WHOLE-SHEET decision. Mark, headline,
subtitle, small print and links move together or not at all. A single element
switched to make a layout check go quiet is how that sheet ended up with one
flush-left paragraph above its centred twin earlier the same day.

---

## Feedback and reporting, and who may send it

**Reference: Google Maps.** The options are visible to everyone; acting on one
needs sign-in, and the account is the reply channel.

Recorded from our own corpus, 2026-08-21.

After a report the entry point stays where it was: Google Maps keeps "Suggest
an edit" on the place after you send one, and the thanks is only the
confirmation. A reader can report a second thing on the same tree, and that
report gets its own follow-up question. Added 2026-10-21, after a reader found
the report line gone once they had used it.

---

## Search

**Reference: standard consumer search.** Live suggestions under the field, and
a tap goes straight there. Not a type-and-submit form, and never a native
`datalist`, which iOS renders as a broken QuickType strip.

Recorded from our own corpus, 2026-08-01, the day the rule itself was set.

---

## A place picked in the search lands on the map

**Reference: Airbnb.** Searching a place from the home page or from the map
always lands on the map with that place framed and the list beside it showing
what is there; it never opens a page about the place. Our app already did this
(MapTab.swift, case .country frames the country's whole spread).

On the web since 2026-11-01 (Hidde: on /explore, searching Greece sent you to
the Greece page): on /explore a country or city row moves the map
(`window.atMapPlace`, map.ts); from any other search field a country opens
`/explore#country=<name>`. A city still opens its page, which is itself a map
with the walk and the page Google sends people to.

**Since 2026-11-22 a city opens its page from /explore too** (Hidde, after
searching Zurich on /explore and getting a second, worse Zurich: "ik wil dat
alles 1 en hetzelfde ... the design of the city map is good the explore map is
not"). One city, one page; only a country frames /explore.

**A place with one tree opens the map too** (Hidde, 2026-12-20, searching
Etoy opened the tree's page: "een beetje raar"). It has no page of its own and
its address redirects to the tree, so its search row opens /explore on the
place with that tree on it, as the apps do (`cityHref()` in search-form.ts,
`o` in search-index.json).

**How the app's map opens on a picked place (Hidde, 2026-11-04, "Yes, build
it", after a before-and-after of the United States, Japan and Cadiz):** Apple
Maps and Google Maps lift their sheet to a middle stop for a picked place, with
its name, count and share at the top, and frame the place in the part of the
map you can see. So: the sheet rises one stop (peek to card), never lowers; the
place is framed between the floating search field and chips and the sheet (the
map's content inset, `mapTopCover`); a country uses the website's mainland box
(`map_focus`), else the middle 96 percent of its trees; under a place's header
the list holds that place's trees only; a country with its own web page
(`page` in browse.json, the [country].astro rule) has the city's share circle.
A deliberate move owns the camera like a finger, and an inset change within
four seconds of one flies it again (MapLibre drops a flight on an inset change).

**Superseded the same evening (Hidde: France counted 2,311 trees and drew
Belgium's pins, "ik zou dan alleen degene in frankrijk tellen tot kruisje of
scrollen"), now Airbnb's map exactly:** a search shows that place only (its
pins, its count, its trees in the list) until you move the map yourself or tap
the cross; then the field empties and the map area is everything again
(MapTab onUserMove from MapLibre's gesture reasons; map.ts _endSearch on
dragstart and a user zoomstart). The cross leaves the camera where it is.

**Airbnb's rule, app and web (Hidde, 2026-11-06, after a day of a place name
that changed or stuck while the map moved: "zullen de airbnb interactie maar
gewoon als standaard aan houden ... zowel voor app als web"; he chose "blijft
tot x" after asking what the convention is).** The search field keeps what you
searched until its cross or a new search (Airbnb's search bar; Google Maps and
Apple Maps keep a searched place's card the same way), wherever you drag. The
list is always every tree in view, headed by the bare count ("22 trees",
small and centred under the grip, Airbnb's "Over 1,000 homes"), the
searched place's own trees first while the search holds. A searched city adds
its ambassador box below the Highlights (Plus under the trees) while its trees are in view.
Your trees are a Collected shelf under the Highlights, the same tiles: the
trees you added and ours you collected, in view (in the searched place while a
search holds), never big cards on top (Hidde, 2026-11-06: "a section like
highlights ... but then collected"; AllTrails keeps your own a row apart)
(Hidde, the same evening: alone over an empty map it "staat nu zielig in zn
eentje"). Nothing
names a place from what happens to be in view: direction B's guessed heading
and its 80 percent share are gone, and so is the place header with its share
circle (MapTab.swift viewHeader, map.ts renderPanel).

---

## A sheet that asks for one thing

**Reference: Airbnb.** The one action fills the sheet, so it sits where a thumb
already is. Everything after it is a list or a form, so those scroll.

Recorded from our own corpus. No source URL captured at the time.

---

## Directions, when the phone has more than one maps app

**Reference: WhatsApp.** Tapping an address asks which maps app to open, and
the answer is remembered; a settings row changes it afterwards. iOS cannot
answer this for an app: the default-navigation-app setting added in iOS 18.4 is
EU-only and governs Siri and Apple's own address taps, so a `maps.apple.com`
link opens Apple Maps whatever the person has chosen system-wide.

Open both destinations as https universal links, never a custom scheme. Google
documents that `https://www.google.com/maps/dir/?api=1&...` launches the Google
Maps app when it is installed and a browser when it is not
(developers.google.com/maps/documentation/urls/get-started), and `maps.apple.com`
does the same for Apple Maps. A custom scheme raises the system's own "no app
installed" alert on a phone that lacks it, which this project shipped four times.

Waze publishes no https link, only `waze://`, so it is not offered.

Recorded 2026-08-28, the day Take me there turned out to open Apple Maps on
every phone because the Google branch under it was unreachable.

---

## What signing out takes with it

**Reference: Strava, AllTrails, Google Maps.** Signing out of an account app
leaves the device showing the signed-out app: the saved lists, the ticks, the
name and the avatar all go, and they come back on the next sign-in because they
live in the account rather than on the phone. Nothing any of them do treats a
sign-out as a request to delete anything from the account.

The one thing that is NOT cleared anywhere is media the person created on that
device and may not have uploaded yet. Photographs are the case where "it is
safely in the account" can be false, and losing one is not recoverable by
signing back in.

Recorded from our own corpus, 2026-08-29 (Hidde: "de favourites en seen moet
ook leeg wanneer niet ingelogd... profielfoto moet weg als je uitlogt net als
alle hartjes op de thumbnails"). No source URL captured; the behaviour is
described from use rather than from documentation, so re-check before leaning
on it for anything larger.

---

## A default-app setting, and whether it offers to ask again

**Reference: WhatsApp, and iOS's own Default Apps screen.** An app that opens
directions and cannot read the system default asks the person once and remembers,
with a settings row to change it afterwards. The row lists THE APPS. iOS's own
Default Apps screen does the same: it names the apps and has no "ask me each
time" entry.

So the settings row here lists Apple Maps and Google Maps and nothing else
(Hidde, 2026-08-29: "directions ask again optie is niet nodig"). It still SHOWS
"Ask each time" while nobody has answered, because that is what is true then.

Extends the entry above on which maps app to open, recorded 2026-08-28.

---

## Loading a photograph over the network, reliably

**Reference: SDWebImage and Kingfisher**, the two libraries almost every iOS app
uses for this, and what they do rather than what they are. Four properties, and
SwiftUI's own `AsyncImage` has none of them: retry on a failed or rate-limited
request, a memory cache of DECODED images so a scroll back costs nothing, a cap
on how many requests run at once, and one request per url however many views ask
for it at the same moment.

Neither library is used here, because a dependency inside the product needs
Hidde's yes (hard rule 5). The four properties are the convention; the eighty
lines in `ios/AncientTrees/AncientTrees/Kit/TreePhoto.swift` are ours.

Recorded 2026-08-29 from what these libraries are known to do, after Hidde
reported "plaatjes laden weer niet" for the second time in three days. No source
URL captured at the time.

---

## How big a cluster bubble is: one size, the number says how many (2026-10-04)

Hidde, on the new Italy map: "doen andere apps dit ook zo doordat de ballen
groter worden zie je bijna geen kaart meer benchmark dit eens."

**Apple MapKit** draws a cluster as one `MKMarkerAnnotationView` balloon of the
same size with the count in it. **Google's markerclusterer** (the current
@googlemaps/markerclusterer DefaultRenderer) draws one fixed SVG bubble and
varies only colour and the figure; the older library's growing m1 to m5 images
are the thing it replaced. **Mapping guidance** (vp0.com on cluster UI, the
PeerJ preprint "Rethinking the usage and experience of clustering markers in
web mapping", via search 2026-10-04) says why: a size that varies is read as a
quantity, which is a bubble chart's job, not a pin's; the number already says
it. Mapbox's own cluster example does grow its circles (20, 30, 40), and that
example is where ours came from.

**What we do:** one size everywhere. Web clusters are 26 pixels plus the ring
(`CLUSTER_RADIUS` in lib/map.ts, on /explore, the country and state maps and
the account map); the app's `clusterPin` is 32 points whatever the count. They
were 28 to 48 pixels on the web and 34 to 46 points in the app.

## How close two pins have to be before they become one

**Reference: MapLibre and Mapbox GL.** Both cluster on a radius given in
PIXELS, and both default to 50. The `supercluster` library underneath them
defaults to 40 at a 512 tile size.

**Reference: MapKit.** It takes no number at all. `MKMarkerAnnotationView`
clusters when two annotation views would OVERLAP, which is the same question
asked in the honest form: not "are these trees near each other" but "would
these pins collide on screen".

So the number belongs to the PIN, not to the ground. Ours are 38 points across,
so the cell is 44: two pins that would touch become one bubble, two that would
not stay two.

**And the honest half of the answer, which no number fixes.** The case that
prompted this was Baarn, where a bubble marked 2 covers two trees standing 34
metres apart. At the zoom he was looking at, 34 metres is about ten points: the
two pins are on top of each other whatever we do, and the bubble is telling the
truth. What a smaller cell buys is the cases where the pins were merely near,
not overlapping.

**A radius, not a grid (2026-10-20).** The app used a fixed 44 point grid, which
only asks whether two trees share a cell. Trees either side of a line became two
piles a few points apart, and the map filled with bubbles stacked on bubbles
(Hidde's screenshot of Soest and Leusden). supercluster and MapKit both measure
the DISTANCE between pins; the app now does the same and repeats until no two
piles are closer than 40 points.

**Benchmark, from the sources themselves (2026-10-20, Hidde: "benchmark dit
eens, deze interactie hoeven we niet zelf uit te vinden").**

| | supercluster (MapLibre, Mapbox) | Google markerclusterer | Apple MapKit | Our app |
|---|---|---|---|---|
| What piles | distance, radius 40 at a 512 tile (MapLibre source default 50) | supercluster, radius 60 | annotation views that collide on screen | distance, 40 points (pins are 38) |
| Where the bubble sits | count-weighted centre | same | average of the members | count-weighted centre |
| When it regroups | per WHOLE zoom level (`Math.floor(zoom)`) | on map idle, at `Math.round(zoom)` | at the view you are looking at | every time the camera settles at a new zoom |
| Tap on a bubble | ease to `getClusterExpansionZoom`, the zoom where it parts | `fitBounds` to the cluster | apps call `showAnnotations` on the members | zoom to where the members part; one spot spreads |
| Stops piling | `clusterMaxZoom` 14 in MapLibre's example | `maxZoom` | never | zoom 15 |

The two web libraries regroup only per whole zoom level, so inside a level a
pile stays a pile while its pins drift apart; MapKit has no levels and parts a
pile as soon as its pins would clear. An iPhone app answers to MapKit, so the
app regroups on every settled zoom (Hidde saw the whole-level version as "een 2
blijft een 2"). The website pins with MapLibre's own clustering and the SAME two
numbers (radius 40, piles to zoom 14, `CLUSTER_DISTANCE` and `CLUSTER_MAX_ZOOM`
in site/src/lib/map.ts); it regroups per whole level, which is the web
convention (MapLibre and Google alike). Its 11 left pins overlapping between
zoom 12 and 15 where the app drew a bubble. Read 2026-10-20:
- https://github.com/mapbox/supercluster/blob/main/index.js (`_limitZoom`, `getClusterExpansionZoom`)
- https://maplibre.org/maplibre-gl-js/docs/examples/create-and-style-clusters/
- https://github.com/googlemaps/js-markerclusterer/blob/main/src/markerclusterer.ts (`defaultOnClusterClickHandler`, `idle`)
- https://github.com/googlemaps/js-markerclusterer/blob/main/src/algorithms/supercluster.ts
- https://developer.apple.com/documentation/mapkit/mkclusterannotation
- https://developer.apple.com/documentation/mapkitjs/clustering-annotations

**The city map too (2026-10-24, morning; superseded the same day by "What we
do" above).** Hidde, on /lisbon's 36 species pins drawn
over each other at the opening zoom while /explore, the country maps, My
trees and the app showed counted bubbles: "kunnen we die interacties gelijk
houden?" The city map's pins are DOM markers, which MapLibre cannot pile, so
it now carries a clustered source of its own trees (`citytrees` in
city-map-script.ts) with the SAME three numbers from lib/map.ts; the source
decides which pins show and draws the bubble for the rest, a tap zooms to
where the bubble parts, and past zoom 14 the pins and the same-spot stacks
are back. qa's `check_every_web_map_piles_with_the_same_numbers()` refuses a
map file that writes those numbers as literals.

**Benchmark: do the references pile at all? (2026-10-24, Hidde: "je wil ook
niet nodeloos bubbels openklikken en je wil trouwens ook niet dat je altijd
inzoomt bij bubbels klikken.")** Looked at in the browser the same day.
**Airbnb** (airbnb.com/s/Lisbon, zoom 12.8 down to 9.8, "over 1,000 homes"):
never a counted bubble at any zoom. It draws a ranked handful of full price
pins (about ten to fifteen in view) plus small white unlabelled ovals,
Airbnb's "mini-pins", for lower-ranked listings; the rest are simply not
drawn, and zooming in draws more (Airbnb's help: "You can zoom in or move
around the map to find additional listings that don't appear at first"). A
tap or hover on any pin opens that listing's card; nothing ever zooms for
you. Airbnb's engineering write-up says the full pins go to the listings most
likely to be booked and mini-pins draw about eight times fewer clicks
(airbnb.tech, "Improving search ranking for maps"). **Google Maps** web
("parks in Lisbon", zoom 10.5 to 11): every result pin drawn, overlapping
where they collide, labels dropped where there is no room; no counts, a tap
opens the place. **Apple Maps** search results: the same, thinned by zoom.
**AllTrails** sat behind its device check again. So a RESULTS map (Airbnb,
Google Maps, Apple Maps) never piles into bubbles; a tap always reaches a
thing. Counted bubbles with a tap that zooms are MapKit's default for a
library of annotations and the web clustering libraries' default (the
2026-10-20 table above), used by komoot's highlights and iNaturalist's
observations. Both are conventions; they answer different questions
("which should I look at" versus "how many are here"). Hidde, the same
day, shown Lisbon both ways: "Doe de Airbnb-manier overal: volledige pins
voor wat past, kleine stippen voor de rest, nooit bubbels, een tik opent
altijd de boom. Web en app."

**What we do, everywhere, since 2026-10-24:** every tree is drawn. A tree
gets its full pin when no full pin already stands within 40 points of it
(`PIN_DISTANCE` in lib/map.ts, `pinDistance` in TreeMap.swift; qa holds the
two equal), placed in order: a tree with a photograph first, then the tree
more readers saved to Want to go (Hidde, the same day: "i think photo and
likes are the best way"; counts in data/tree-saves.json, nightly from
scripts/tree_saves.py), then our own order (`pr` on every feature,
`pinPriority()` in lib/map.ts and TreeMap.swift). A tree whose pin did not fit is a small dot
(14px cream with a moss ring on the city map's species pins; a 4px moss dot
on the circle-pin maps and in the app) that still opens or selects its
tree. Nothing ever zooms for you. The circle-pin maps and the app hand the
placing to MapLibre's own symbol collision (a symbol layer that forbids
overlap, sorted by `pr`, over a dot layer that cannot collide); the city
map's DOM pins do the same pass by hand on every move. Counted bubbles are
gone from every surface, with one exception: trees on exactly one spot
(the entry below) keep their bubble, and only from zoom 14 (`STACK_ZOOM`,
`stackZoom`); below that the spot is one ordinary pin. The 2026-10-20 table
above now records what we chose NOT to copy.

Read 2026-08-29, after Hidde saw two trees a couple of streets apart in Baarn
drawn as a bubble marked 2:
- https://maplibre.org/maplibre-style-spec/sources/
- https://docs.mapbox.com/style-spec/reference/sources/
- https://github.com/mapbox/supercluster
- https://developer.apple.com/documentation/mapkit/mkannotationview/clusteringidentifier

## Two trees on exactly the same spot (2026-10-15)

Hidde, on the Lisbon map: the Ajuda dragon tree had no pin, because the
First Jacarandas sit on the same coordinate and one marker drew over the
other. Counted that day: 43 coordinates shared by 108 published trees (Hawaii
6 on one point; Pisa, Oahu, Higashi-Hiroshima, Reno-Valdieu 4 each), so 65
trees are unreachable on their city map; 45 more pairs stand under 15 m apart.
Our city map draws one DOM marker per tree with no clustering, so nothing
tells you a second tree is underneath.

**Zooming never separates them**, and every library says so. Google's
MarkerClusterer and MapLibre's clusters keep identical points in one bubble at
every zoom; the fixes live beside the clusterer, not in it.

**Two answers, used everywhere:**
- **Fan out on tap ("spiderfy").** Leaflet.markercluster does it by default at
  the deepest zoom (`spiderfyOnMaxZoom`), and since 1.4.0 at ANY zoom when every
  marker shares one coordinate. Google's ecosystem uses OverlappingMarkerSpiderfier.
  Desktop-era, built for a mouse; the fanned pins sit at invented positions
  while open.
- **One marker with a count; tap opens a list.** MapKit hands the cluster's
  `memberAnnotations` to the app, which shows them as a list. Real-estate maps
  do this for a building with several units (one marker, a panel of cards).
- **What not to copy: Airbnb.** Hosts report several listings at one address
  show as ONE bubble and the rest are only reachable from the list. That is our
  current bug.

**What we do: zoom in, then spread** (Hidde chose it over the list on
2026-10-15, after a mockup of both: "I would expect when clicking the 2 bubble
it would separate"). Our largest pile is 6 trees and most are 2, which is the
size spiderfy is good at; the list is for piles of twenty. One bubble with the
count (the cluster bubble each surface already has); one tap flies to zoom 17
on the spot and the pins spring apart, 36 points out for two side by side, 44
on a circle for three and more, each on a thin moss leg to a dot on the real
spot. A spread pin opens its tree like any pin. A tap on the map or a zoom of
your own folds them back. Never spread for good: two pins drawn apart would
claim a precision the data does not have. Web: spreadStack() in
lib/city-map-script.ts (the city map), PILES_JS in lib/map.ts (explore,
country, My trees). App: MapLayers.stackSpots() and spread() in TreeMap.swift,
which every app map uses. Find a pile from the DATA, never from features read
back from the map: tile coordinates are rounded and miss the spot.

Read 2026-10-15:
- https://github.com/Leaflet/Leaflet.markercluster (README, CHANGELOG 1.4.0)
- https://github.com/jawj/OverlappingMarkerSpiderfier
- https://developer.apple.com/documentation/mapkit/mkclusterannotation
- https://help.repliers.com/en/article/handling-overlapping-map-pins-for-units-sharing-the-same-address-92ous3/
- https://community.withairbnb.com/t5/Ask-about-your-listing/Map-view-showing-smaller-bubbles-without-prices/m-p/1872869

**Airbnb looked at by hand, 2026-10-29** (Hidde: "volgens mij doen die dit
helemaal anders", after a tap beside a spread stack folded all its pins away).
airbnb.com/s/Lisbon/homes, desktop: a price pin or a small dot opens the
listing's card floating over the map at once, with heart and cross; nothing
zooms and nothing spreads. A tap on empty map closes only the card; every pin
stays where it was, the visited one turns grey. Airbnb has no same-spot piles
to solve, because a listing's map spot is approximate until booking, so
listings never share one coordinate. Our fold on a tap beside the pins is the
step that differs from it.

**What we do since 2026-10-30** (Hidde: "kunnen we ze dan niet net zo goed
random n beetje verspreiden", and "relatief dicht bij elkaar houden"): 99 of
the 104 piled trees had an approximate pin, so we do what Airbnb does with an
approximate spot. Each approximate tree in a pile stands on a small fixed ring,
10 m from the shared point (12 m for three or more), by id order; a confirmed
pin keeps the centre. Done once where the data loads (site/src/lib/map-spread.ts
via content.config.ts), so every web map and the app feed get the same spots.
The bubble and spread above remain only for confirmed pins on one point (one
pile that day, Genoa gnv_009 and gnv_010).

---

## What a sign-in sheet says

**Reference: Google Maps, AllTrails, Airbnb, Apple.** One short line about what
an account is FOR, and then the buttons. None of them counts what you have, and
none of them describes the syncing.

Both halves matter and we had got both wrong: "Sign in to keep your 7 trees"
prints a fact about this moment into a sentence, and "Sign in and they follow
you to the website and to any phone" is a promise about a mechanism that has to
stay true through every change to it. Hidde, 2026-08-29: "hou het maar wat
oppervlakkiger zodat we niet elke keer als we iets wijzigen die tekst niet meer
klopt."

So the copy says what somebody GETS and never how, and never how much.

Recorded from our own corpus, 2026-08-29. No source URL captured; the wording
of each app is described from use.

## One account, two surfaces, different sign-in buttons (2026-09-11)

The situation: the website offers Google and a magic link; the app offers Apple
and Google, with its typed-email route hidden behind `Launch.emailSignIn` since
2026-08-30. Hidde asked the right question of that gap: "als je hier met e-mail
kan inloggen maar niet in de app hoe gaat dat."

**What Supabase does, looked up 2026-09-11** (docs at
supabase.com/docs/guides/auth/auth-identity-linking, read through search because
this session cannot reach the domain): identities are **linked automatically
when the email address is the same and verified**. "When a new user signs in
with OAuth, Supabase Auth will attempt to look for an existing user that uses
the same email address. If a match is found, the new identity is linked to the
user." So a magic link to [address removed] on the website and Continue with
Google on the same address in the app are ONE account, and nothing has to be
built for that.

**Two cases it does not cover**, and both are silent:

1. **Apple's Hide My Email** hands over a relay address, which is a different
   email, so it makes a SECOND account with an empty collection. Nothing in the
   app says so; the only clue is the address on the account screen.
2. **A website account on an address that is neither your Apple nor your Google
   one.** There is no way into it from the app at all while the typed route is
   hidden.

**What the references do about it: they do not have the problem.** AllTrails,
Strava, Airbnb and Google Maps offer the SAME identity buttons on every surface,
and where a collision still happens they say which method you used at the moment
you try ("an account already exists with that email"). We cannot draw that
error, because the app has no field to type an address into.

**So the fix is parity of the buttons, not a sentence explaining the gap.** A
sign-in sheet says what you get and never how it works (the entry above,
2026-08-29), so an explanatory line about which button to pick would break that
rule and still leave the trap in place.

## App Store screenshots (2026-08-29)

**Looked up:** AllTrails (id405075943), komoot (id447374873), PictureThis
(id1252497129), read off their own App Store pages rather than remembered.

**What all three do, without exception:** a solid brand-coloured ground rather
than the white of the screenshot; a caption at the TOP, one or two lines, four
to six words, benefit first; and the screen inset below it, cropped at the
bottom rather than shrunk to fit, so it reads as a phone in use.

**Where they differ:** AllTrails draws a black device bezel; komoot and
PictureThis let the screen bleed to the panel's sides. We follow AllTrails,
because our screens are pale and map-heavy and without a bezel the panel and
the screenshot melt into each other.

**The pattern worth more than the styling:** the first panel carries a promise
rather than a screen. AllTrails opens on black with "Discover 500,000+ trails",
komoot with "Explore 7M+ routes". A gallery gets scrolled; the first frame is
the only one everybody sees.

Ours: `scripts/appstore_frames.py`, run after `appstore_shots.py`.

## The splash screen, and how long it stays (2026-08-30)

**Looked up:** Apple's Human Interface Guidelines, "Launching", and Android's
"Splash screens" developer guide, both read on the day.

**Apple allows this, and names it.** "If you need a splash screen, consider
displaying it at the beginning of your onboarding flow... If you don't provide
an onboarding experience, you might display your splash screen as soon as
launching completes." What it refuses is a dressed-up LAUNCH SCREEN, which
"isn't part of an onboarding experience or a splash screen, and it isn't an
opportunity for artistic expression". Those are two different objects and
conflating them is what made me tell Hidde four times that his idea was not
possible.

**Neither platform publishes a duration for a branded cover.** Android's
"we recommend not exceeding 1,000 milliseconds" is the cap on its system
splash's ICON ANIMATION, and its own advice for a slower start is a looping
animation rather than a longer wait.

**So the number comes from the sentence on it.** Seven words is roughly 1.7
seconds of reading at an ordinary pace, and that clock starts only once the eye
has found them. Ours ran 1.4 seconds and was gone before it could be read. It
is 2.4 now, with a tap taking it away sooner and no appearance at all when the
app comes back from the background.

---

## Asking for notifications, and which ones to send (2026-12-03, looked up)

Asked to think through push as a return channel after the Guardian cohorts (uploaders back 28% in days 10 to 16, openers 10%).

**When they ask.** Apple: "Make the request in a context that helps people understand why your app needs authorization", after the person did something the notification is about, not at first launch. Provisional authorization lets the app send quietly first, with the question only on the first notification (developer.apple.com, "Asking permission to use notifications", already recorded 2026-10-23). Android 13+: notifications are off on a fresh install until the app asks for POST_NOTIFICATIONS. Google recommends asking "in context", from a button tap. A swiped-away dialog changes nothing, a refusal sticks (developer.android.com/develop/ui/views/notifications/notification-permission). Batch measured Android opt-in falling from 85% to 67% in a year after Android 13 made apps ask like iPhone apps do (batch.com, 2025 push benchmark). Vendor figures, so a direction rather than a number.

**What they send, and the settings.** **Strava**: push per type under You > Settings > Push Notifications, email under its own switch, per club for club posts (support.strava.com 15402139). **Polarsteps**: likes and comments on your steps, a new step from someone you follow, each its own switch under Settings > Notifications. Push only, no email (support.polarsteps.com 24267829911058, article 143). **komoot**: new followers, mentions and tags in comments or tours, the weekly Highlight and Tour recommendation, each switchable (support.komoot.com nl 360023078831). **AllTrails**: optional push is "product tips, special offers, and updates about your AllTrails Community", per category under Profile > Settings > Push notifications, app only. Safety alerts (wrong turn, Live Share) cannot be turned off (support.alltrails.com 37215941812116).

**Not found.** None of the four documents when they show the system prompt. Their help centres only describe the switches. Reading their first launch on a real phone would settle it.

**What we take.** (1) Ask right after the first photo or tree a person sends, in our own sheet first (BrandSheet), naming what they get ("Hear when your photo is on the tree's page"), then the system dialog. Never at launch. (2) A switch per type in Settings, as all four do, so turning one off never turns all off. (3) Feedback on what you gave comes first. Every reference sends it. (4) Nothing promotional.

**When and how they really ask (2026-12-17, second look, 13 apps; Hidde: "niks zelf verzinnen").** This corrects "What we take" (1) above: asking after the first photo was ours, not theirs.
- *Moment: the first session, 10 of 13.* AllTrails, Strava, komoot, Airbnb, Vivino, PictureThis (recorded sign-ups, screensdesign.com and lazyweb.com; AllTrails, komoot and PictureThis from the gallery's description only). From their public source code: Bluesky at login and again on Home (`useRequestNotificationsPermission`), Mastodon Android when the signed-in app opens (`MainActivity`), Wikipedia Android once signed in and past onboarding (`NotificationPresenter.maybeRequestPermission`), Pocket Casts on its first podcasts screen (`EnableNotificationsPromptFragment`, once). Later: Polarsteps with a trip, Wikiloc at a trail, WordPress in its notifications tab.
- *Ours since 2026-12-23: after the first tree page somebody closes, else at their second opening* (Hidde: "is dit slim ... veel vragen"). Apple's advice (ask when the reason is clear) over the majority's first minute, because sign-in, location and two notification screens came in a row before a tree was seen. Measured on 840 new installs that signed in 12-08 to 12-16: 77% open a tree in the first hour, 7% save, collect or add one, 34% come back after an hour. An account from before the update is asked at its next opening.
- *Two more moments since 2026-12-28: right after a tree is saved, and right after one is added* (Hidde: "ja en eventueel een derde kans", "na het uploaden van een boom"). Each once per account, naming what comes next about that tree; the first question stays. Apple's own advice again, and Polarsteps (with a trip) and Wikiloc (at a trail) ask at such a moment. Measured 25 to 27 December on the one question, strangers on iPhone 1.0.9: 264 saw it, 195 closed ours, 30 said no to Apple, 39 yes; of new people who had saved, added or ticked a tree before it 5 of 16 said yes, of the rest 25 of 239 (few people, and the keen ones save). Closing ours never spends Apple's question, so asking again is possible.
- *One question for everything, switches per kind in settings.* Strava, September 2026, seen: "Track your progress in real time" / "Allow notifications so you can see when your activities and stats are ready for review." / "Choose permissions". Airbnb, May 2026, seen: "Turn on notifications" / "Don't miss important messages about your reservations and account." / "Yes, notify me", marketing as its own switch. Pocket Casts: "Stay up to date!" / "Allow Notifications". Wikipedia: "Enable" / "Not now".
- *The phone's own question is fixed* (iPhone and Android): no words of ours fit in it, and a second request after a no shows nothing on iPhone. A screen of their own before it: Airbnb, Strava, komoot, Polarsteps, Wikiloc, Pocket Casts; straight to the phone's question: AllTrails, Vivino, PictureThis, Bluesky, Mastodon. Apple on such a screen (HIG Privacy, written for camera, location, contacts and the like, notifications not named): one button, "Continue" or "Next", never "Allow", no way to close. Strava has one button; Airbnb has a cross.
- *Something new in an area you saved* (corrects an earlier line here that said it only goes by mail). Funda: save a search area "en ... krijg je bericht zodra er nieuw aanbod is", mail or push per search (funda.nl, Zoeken als een pro, read 2026-12-17; push from a search snippet). Songkick: "notify you as soon as they announce tour dates nearby" (its App Store page). By mail: Wikiloc weekly (a 2019 review), Geocaching (2014), eBird.
- *News about something you saved.* Funda: save a home "en ontvang updates bij veranderingen in prijs of beschikbaarheid". Vinted: a favourited item's price drops or it is sold, beside "members you follow list new items" and "the item you've listed has been favorited" (vinted.com/help/433).
- *A daily maximum.* Vinted lets a person "set a daily limit on the number of non-high priority notifications". Quiet hours: not found.
- *After silence:* Pocket Casts after 7 days ("We miss you!"), Wikipedia 3 and 7 days after an edit. No outdoor or travel app found.
- *Several people:* Bluesky "{name} and # others followed you".
- *Not found:* default switches, and the like, comment and follower pushes of Strava, AllTrails, komoot, Polarsteps and Instagram.

**The words (2026-12-17, looked up; Hidde: "wat werkt").** What happened is the title, the tree the line under it (Hidde: "deze zou ik al andersom doen"); his 4 December order, tree first, is gone.
- *Name first, short verb.* Mastodon: "{name} favorited your post", "{name} and # others followed you", "{name} just posted" (its locales/en.json, read raw). Bluesky the same in its app list. The push texts of Strava, Instagram, Polarsteps and AllTrails are not published: not found.
- *A written text shows its first words.* Mastodon's push: title "{name} mentioned you", under it the first 140 characters of the post (app/serializers/web/notification_serializer.rb, read 2026-12-17). Ours does the same with a note. The app's name is never the title (Hidde: "warom ancient trees als hoofdboodschap"); a new follower is a title alone.
- *Short, news up front, nothing twice, no app name.* Google: title at most 30 characters, text at most 40, "avoids repeating what's in the content title", a title is cut to one line (developer.android.com, home screen notifications guide). Apple: brief title without a full stop, no app name; without a title the system shows the app's name (HIG, Notifications).
- *Duolingo, some 200 million daily reminders (Yancey and Settles, KDD 2020).* Choosing the best text beat a random one by about 2%, but from a pool already tuned by years of tests, so that is the last bit, not proof that words do not matter; the paper does not compare words with occasion. The same text every time cost 0.5% and new texts do well at first because they are new. One template scored -0.7% in Spanish and +0.1% in English, so a translation is its own text. New people gained most (2% more came back, against 0.5% more daily users). Each text goes only to whom it is true for ("109 day Spanish streak" needs a streak). Theirs is a daily reminder, ours is news about a person's own tree: variation matters there, not here, until we send something that repeats.
- *Say why they get it.* LinkedIn adds the reason to network posts (eugeneyan.com/writing/push). Feedback on what somebody made raised contributions in a randomized test at a recipe app (Huang et al., Management Science 2019, abstract only).
- *Ideas this gave, not built:* "3 people visited your tree" and "Sanne photographed your tree" (Google Maps tells contributors how often their photographs were seen; Wikipedia thanks at the 1st, 10th and 100th edit).

**Push and mail on one Notifications page (2026-12-17, Hidde: "een notificatie knop ... waar zowel al deze instellingen als de mail in staat").** komoot: Settings > Notifications holds its mails, one switch per mail. Airbnb: one Notifications page in two groups. Strava: both kinds of switches under Settings, push and email as neighbours. Sources in "Asking for mail at sign-up" and "Asking whether we may mail somebody about trees". Ours: one row "Notifications" in Settings without On or Off (one can be off while the other is on); groups Trees, People, Email. The website has no push, so its two mail switches stay directly on the Settings page.

**How many switches, and what goes together (2026-12-22, looked up; Hidde: "is het normaal om zoveel opties te bieden?", "zoek aub conventie op hoe dit samen te voegen").** They split, and group the switches under headings; they do not fold them into a few.
- *Read raw from public source code.* Bluesky (screens/Settings/NotificationSettings): twelve rows, among them Likes, New followers, Replies, Activity from others, Everything else. Mastodon Android (SettingsNotificationsFragment): seven, New followers, Favorites, Boosts, Mentions and replies, Polls, New posts, Quotes. Pocket Casts Android (strings.xml): New Episodes, Daily Reminders, Trending & Recommendations, New Features & Tips, Offers. iNaturalist's app has a section MY CONTENT on its notifications page.
- *Seen on Hidde's phone, 2026-12-22 (two screenshots, the top of the page not in them).* Polarsteps: at least nine switches, each with a line of explanation under it: Nieuwe reacties, Nieuwe likes voor reacties, Travel Together, Geïmporteerde e-mails; Mijn Travel Books: status, aanbiedingen; Vrienden: Nieuwe steps, Nieuwe volgers, Geaccepteerde volgverzoeken. Hidde: "ook heel rommelig".
- *From search summaries of help pages.* Instagram (2020 and 2021 guides): headings "Posts, Stories and Comments" and "Following and Followers", switches under each. AllTrails: product tips, offers, community, a checkbox each. Strava: "toggle individual notifications", the list is not published.
- *What goes together:* nothing found; Polarsteps keeps comments and likes on comments apart too. *What stays apart:* new followers and posts by people you follow (Bluesky, Mastodon). Recommendations are their own switch (Pocket Casts).
- *Not found:* anyone who folds followers and followed people into one switch; the exact lists of Strava, komoot and Google Maps.
- *Ours, a departure Hidde chose (2026-12-22, "Ja, bouw het", on the two screens side by side):* four switches in one card, no headings, no explanations: Your trees and photos (your tree is on the map, likes, notes), Saved trees, Following (new followers, and posts by people you follow; "1 woord prima"), Tree suggestions. The last shows only for who gets them (`Push.trees`). "Alerts near a tree" (Plus) joins the card when it exists. The account keeps the six kinds apart, so a switch can be split later.

**How often, and for somebody who does nothing (2026-12-18, looked up).** No source gives one right number.
- Localytics, survey of 1,000 US smartphone users, 2017 (marketingprofs.com, charts 2018/33486, from a search summary): one a week, 10% say they would turn them off; two to five a week, 37%. Stated intention, not behaviour.
- Airship, 63 million new app users, 2017 (airship.com newsroom, 20 March 2017; from a search summary): of people who said yes and got nothing in 90 days, 95% stopped; weekly goes with 2x (iPhone) and 6x (Android) the 90-day return of nothing. A seller's numbers and correlation only.
- Facebook (Analytics at Meta, 2022; read through a blog that quotes it): far fewer, only the most relevant: less use at first, more after a year.
- Pinterest (engineering blog, 2020; from a search summary): a weekly budget per person, lower for people who do little, at no cost to opens.
- AllTrails (help article 37215941812116): "occasionally", product tips, offers and community. Not found: a trail or tree near you sent to a quiet new member by AllTrails, komoot, Strava or Polarsteps.

- Pocket Casts, read in its public code (pocket-casts-android NotificationSchedulerImpl.kt): "Trending this week", "New recommendations for you" and "We miss you!" each repeat every 7 days; seven onboarding tips, a day apart on iPhone. Hidde, 2026-12-18: seven days in a row is too much.
- Looked up by an agent that did not know our plan, asked for evidence against too: no trial found of weekly push to quiet new people of a place app. Drink Less (randomised, mhealth.jmir.org/2023/1/e38342, abstract from a search summary): push made opening within the hour 3.5 times likelier, how long people kept using it did not differ from none. Zooniverse (randomised, 2014, www2015 companion p331): one mail a week after the last visit, 9.7% back against 6.7%. So: keep a group that gets nothing, and judge on return, not opens.

**After a no: explain the way back (2026-12-18, looked up; Hidde: "volgens mij is het conventie dat je dan uitlegt hoe het te doen").** He is right, read raw from published source. Signal iPhone: a card "Turn on Notifications?" / "Never miss a message from your contacts and groups." / Turn On, Not Now, snoozed days at a time; Turn On opens a sheet: "To receive notifications for new messages:" "Tap “Go to Settings” below" "Tap Notifications" "Turn on “Allow Notifications”". Signal Android the same in two steps. Pocket Casts: "To get notifications from Pocket Casts, you’ll need to turn them on in your device settings." Mastodon Android: "Turn on notifications from your device settings to see updates from anywhere." / "Go to notification settings". Bluesky: one row "Enable push notifications" on its notification settings that asks, or opens the phone's settings, without an explanation. Not found: what Strava, komoot, AllTrails and Airbnb show. Our own form for this exists: PermissionRecovery, entry "A permission somebody refused".

**The second version, built the same evening** (Hidde: "Ja, bouw dit"). Asked once per account when somebody is signed in and nothing else is up, after the location question. Own screen first: the gain as title, one sentence, a sample notification (Strava), "Continue" (komoot, Apple), a cross (Airbnb); no "Not now". One yes turns all six kinds on. New: a photograph of a saved tree; new trees within 25 km of a saved tree, at most weekly, the place in the title and the photographer under it ("de meest verleidelijke preview", Hidde); after 30 days of silence at most monthly, twice, and only with news. Ours and no convention: 25 km, 30 days, stopping after two, the fixed two a day and the quiet night.

**Built 2026-12-17** (Hidde: "Ja, via Google", "Ja, bewaar die"). Read that day on Exodus Privacy: AllTrails, Strava, komoot and Polarsteps all hold Google's `c2dm.permission.RECEIVE` on Android, so Firebase is the ordinary road there; ours carries only its messaging library, no Analytics. Four kinds, one switch each, in two groups: Trees (Your tree on the map) and People (Likes and notes, New followers, From people you follow). Our question comes once per account, after a first tree is saved ("Hear when your tree is on the map?") or a photograph is added ("Hear when someone likes your photo?"); "Not now" never spends the system's own question. Two a day at most, nothing between 21:00 and 9:00 on the phone's clock, bundled per kind. Before Android 13 there is no system question, so notifications are on there until somebody turns them off, as Android itself does it. "Alerts near a tree" is Plus and not built.

**Read on 2026-12-20, on what gets opened.** Service NSW (their own page, read whole): "New year. New vouchers." 4%, "Vouchers for school kids." 8%, no sample sizes given. Shulman, Markowitz and Rogers, Science Advances 2024 (Washington Post and Upworthy tests, from its press release): common words and shorter headlines get more clicks. Scientific Reports 2025 (10.1038/s41598-024-81575-9, abstract): a vague headline gains from being more concrete, an already concrete one loses. Vendor figures, direction only, different definitions: Airship 2025 median direct open 2.7% iPhone and 3.2% Android; Batch 2025 14.4% for messages about the person's own situation, 4.2% for generic ones. Not found: what a photograph adds.


## A permission somebody refused (2026-08-30)

**Reference: Apple Maps, driven directly rather than read about.** Location was
revoked for com.apple.Maps on a simulator and the app was walked with "Don't
Allow" tapped, which is the only way to be sure what it does. Screenshots in
docs/conventions/. Apple's own map app is the strongest reference we have for
this, because it is the same product shape as ours and it is written by the
people who wrote the permission system.

**What it does, in the order you meet it:**

1. **The map works completely.** Every control, search, the sheet, all of it.
   Nothing is blocked and nothing is greyed out.
2. **It does NOT pretend to know where you are.** It zooms out to a regional
   view instead of centring on a guess. There is no fake blue dot and no
   distance to anything.
3. **A pill sits at the top of the map, permanently: "Location Services is Off
   >".** In the app's accent colour, with a chevron, always visible while the
   state lasts. Not a banner that dismisses, not a toast, not a modal on
   launch. It is a piece of the map's furniture for as long as the state is
   true.
4. **Tapping it does NOT jump to Settings.** It opens a sheet first:

   > **Maps works best with Location Services turned on.**
   > You'll get turn-by-turn directions, estimated travel times and improved
   > search results when you turn on Location Services for Maps.
   > [ Turn On in Settings ]  [ Keep Location Services Off ]

   Three things in that sheet are worth copying exactly. The title says what
   the app CANNOT DO WELL, not that you refused something. The body lists
   named features rather than naming the permission. And the second button is
   "Keep Location Services Off" rather than "Cancel", so declining a second
   time is a decision somebody makes rather than a dialog they escape.
5. **Every control that needs location leads to the same sheet.** The recentre
   arrow raises it too, verified separately. Not one of them is a dead button
   that silently does nothing, which is the failure this rule mostly exists to
   prevent.

**Apple's written rule agrees and adds the constraint.** Rather than reporting
an error when somebody reaches a feature whose permission is denied, explain
why it cannot be used and provide a link to where they can toggle it on. The
system dialog fires once per permission ever, so after a refusal there is no
second prompt at any price: `UIApplication.openSettingsURLString` opens our own
page in Settings and is the only route back. There is no supported way to
deep-link a single toggle, which is why handing somebody the page beats writing
out a tap-by-tap path.

**Reference: AllTrails, from Hidde's own phone (2026-08-30).** A plain system
alert, not a designed screen: "AllTrails heeft toegang nodig tot je exacte
locatie tijdens het navigeren", one sentence of body saying the same thing, and
[Oke] / [Annuleren]. Two things it confirms and one it gets wrong. It confirms
that a plain alert is enough, no illustration and no custom sheet, and that the
title should name THE FEATURE ("tijdens het navigeren") rather than the
permission. What it does not do is say where the setting is, which is the half
Hidde asked for and the half our own measurement says is necessary.

**MEASURED, and it changes the recommendation: `openSettingsURLString` did NOT
land on our app's page.** Tested 2026-08-30 on iOS 26.5 with the real path,
somebody tapping "Don't Allow" on the system dialog and then our chip. It
opened the ROOT of Settings. The AncientTrees pane exists and is reachable, but
it lives at Settings > Apps > AncientTrees > Location, which is four steps from
where the button drops you, and iOS 26 moved apps under an "Apps" row that is
most of a screen down from the top. Nothing on screen says any of that.

Caveat kept honestly: this was a Debug build on a simulator, and a real App
Store install may land on the pane. But the conclusion is the same either way,
because we cannot tell which one a given phone will do, and the cost of naming
the path when the button happened to work is one line of small type.

**So the sheet names the path.** One line, in the app's own words, under the
buttons: Settings > Apps > Ancient Trees > Location. Not a numbered tutorial
and not an illustration, which is the overbuilt version of this and ages badly
every time Apple moves a screen. One line, so somebody who lands at the top of
Settings knows what they are looking for.

**Degrade before you explain.** Where the task can still be finished another
way, do it that way and say why it changed. A refused camera opens the library;
a refused photo library still shows the picker and asks where the tree stands.
Explaining a dead end is worth less than not having one.

**And a permission REFUSED is not a fact MISSING.** They must never share a
sentence. "Your photograph does not say where it was taken" is true of a
screenshot and false of somebody who refused the library, and the second person
cannot act on the first sentence.

**While adding a tree, the same sheet comes before the camera (Hidde, 2026-12-28:** "een mandatory step ... van allow locations, dat we weten waar de boom staat"**).** Location off and a photo of a new tree is taken: "Put the tree in the right place", with "Turn on location" and "Place it on the map myself". It comes every time, and it is not a wall: App Store guideline 5.1.1(iv) forbids forcing consent and names this case ("if a user declines to share Location, offer the ability to manually enter an address"). Back from Settings with location on, the camera opens by itself. Not after a no given a second ago, not on a tree whose place is known, and never for a library photo: that phone may be at home by now (the Heemstede tree). Android asks with its own question while it still may, and has the same sheet for the phone's own location switch. `Permission.treePlaceStep` (iOS), `rememberLocationStep` (Android).

Read and driven 2026-08-30:
- Apple Maps on iOS 26.5, location revoked via `simctl privacy revoke`
- https://developers.apple.com/design/human-interface-guidelines/patterns/accessing-private-data/
- https://useyourloaf.com/blog/open-settings-url/

---

## Measuring what people do in the app (2026-08-30)

**Reference: every benchmark app measures, and all of them do it in two or
three separate layers.** Read off the Exodus Privacy teardowns of the shipping
Android builds, which list the SDKs actually compiled into the binary rather
than what a privacy policy claims. AllTrails was version 26.8.30, current on
the day this was read.

| App | Crash | Product analytics | Ad attribution |
|---|---|---|---|
| AllTrails | Crashlytics | Amplitude, Firebase Analytics | AppsFlyer, Branch, Facebook, AdMob |
| Strava | Sentry | Firebase Analytics | Branch, Facebook |
| Polarsteps | Crashlytics | Mixpanel, Firebase Analytics | AppsFlyer |
| Komoot | Crashlytics | Firebase Analytics | Facebook |
| PictureThis | Crashlytics | Firebase Analytics | Adjust |
| iNaturalist | Crashlytics | none | none |

**The three layers are separate decisions and get taken separately.** Crash is
"did it break", and we have it already without a third party (MetricKit,
Kit/Diagnostics.swift). Product analytics is "what did they do", which nobody
here has. Attribution is "which advert sold this subscription", which is
marketing-spend infrastructure and is the layer that drags in the ATT prompt
and the consent question; it is worth nothing to a product that buys no ads.

**iNaturalist is the proof that the middle layer is a choice rather than a
requirement**, and it is the closest thing to us in posture: a naturalist app,
a nonprofit, no advertising, crash reporting only. What it does not have is a
paywall, and a trial that has to convert is precisely the question Amplitude
exists to answer for AllTrails.

**The convention is first-party events, not the SDK.** Amplitude and Mixpanel
are hosted event tables with a dashboard on top; what they receive is a stream
of named events with properties. Our website already sends exactly that shape
to our own `events` table (`track()` in site/src/layouts/Base.astro), so the
app copying that pattern IS the convention, minus a vendor. It also keeps hard
rule 5 shut, needs no ATT prompt (first-party, no advertising identifier, not
shared across companies) and adds nothing to the privacy label that would be
linked to a person.

Read 2026-08-30:
- https://reports.exodus-privacy.eu.org/en/reports/com.alltrails.alltrails/latest/
- https://reports.exodus-privacy.eu.org/en/reports/com.polarsteps/latest/
- https://reports.exodus-privacy.eu.org/en/reports/de.komoot.android/latest/
- https://reports.exodus-privacy.eu.org/en/reports/org.inaturalist.android/latest/
- https://reports.exodus-privacy.eu.org/en/reports/cn.danatech.xingseus/latest/
- https://reports.exodus-privacy.eu.org/en/reports/com.strava/latest/

---

## How a settings page is built, and where deleting an account sits (2026-08-31)

**Looked up because Hidde asked twice on one afternoon**: first whether Delete
account could sit under Sign out on the main list, then how a settings page is
built at all. Described from use rather than from documentation, like the
sign-out entry above, so re-check before leaning on it for anything larger.

**Reference, on a phone: Strava, AllTrails, Komoot, and Apple's own Settings.**
All four are built the same way, top to bottom:

1. An identity card first: picture, name, and a chevron into the account.
2. Grouped sections under small uppercase headers, never one long list.
3. Rows of one shape: leading icon, label, then either a value or a chevron.
4. **Sign out at the BOTTOM of the main list**, on its own, away from everything.
5. The version number last.

**Where deletion sits, and it is unanimous:** inside the Account screen, one
layer in. Strava is Settings, My Account, Delete Account. AllTrails is Settings,
Account, Delete account. Google, reached from Maps, buries it four layers down
under Data and privacy. Instagram puts it under Accounts Centre, Personal
details, Account ownership and control.

Not one of them puts it on the main settings list beside Sign out. What they all
DO is ask more than once: Strava confirms and then mails you, Google makes you
sign in again.

**So the two halves of the same instinct point in opposite directions.** Making
it harder to trigger is exactly right and is what everybody does. Moving it up
next to Sign out would make it easier to trigger, and nobody does that. The
answer that satisfies both is the one already in the app: keep the Account row,
keep deletion inside it, and add the second confirmation.

**Reference, on the web: GitHub, Airbnb, Strava, Google.** Different shape,
same logic. Settings is its own page, sections are cards or a side navigation,
and Account is a section that opens its own page. Destructive actions sit in a
marked area at the bottom of that page; GitHub calls it the Danger Zone in so
many words. **Sign out is not on the settings page at all on the web**: it is in
the user menu at the top right, which is where somebody looks for it.

**What that means for us.** The app already follows this and needs no change
beyond the second confirmation. The website does not: /account is one flat card
with sign out and delete side by side on it, where a mis-click is one pixel
away from the other.

---

## When the location question is asked (2026-08-31)

**Superseded 2026-10-14: the app now asks on the first open.** A reader wrote "Location not working on iOS, permissions for it not available in the options": an app that has never asked has no Location row in iPhone Settings, and people look there first, not at our chip. Hidde chose the Google Maps / AllTrails / komoot shape: the map opens, then iOS's own question, still with no screen of ours in front of it. The chip stays on the map while location is off, and Profile > Preferences > Location says On or Off and asks, or opens the recovery sheet or Settings. LocationAskWalk.swift guards it. The reasoning below is kept as history.

**Settled where it started, after going round the houses in one afternoon.** The
entry of 2026-08-30 has Apple Maps raising its location sheet only from a control
that NEEDS location, with a permanent "Location Services is Off" pill as map
furniture in the meantime. That is what we do.

The detour is worth recording, because the argument against it was good and it
still lost. Told the convention, Hidde first overruled it: "dit gebeurd te weinig
dus ik zou map interactie doen ... gewoon scrollen ofzo." The reasoning is sound
on its face. Apple Maps can afford to wait for that button because it is already
the map you opened on purpose; ours is a discovery app whose promise is the trees
around you, and somebody who never taps the arrow never gets asked.

So it was built: the map first, and a card over the blurred map on the first pan
or pinch. Then he walked it and dropped it: "ik vind eigenlijk dat je het heel
goed hebt opgelost met een no location [chip] op de map en dat je die kan
inklikken, wat mij betreft vergeten we het hele overlay scherm."

**What the detour actually proved, and it is the useful part.** The worry behind
"dit gebeurd te weinig" was that nobody would ever be asked. That worry was
unfounded here, and only checking the code showed it: our chip is not the Apple
one. It appears whenever we have no location AT ALL, including a fresh install
where nothing has ever been asked, and tapping it goes straight to the system
prompt. Apple's appears only after a refusal. So the ask is already in front of
everybody, permanently, on the main map, and an interstitial would have been a
second ask in front of a first one.

**The rule, then:** no screen in front of the system prompt. The map opens, it
says plainly that location is off, and the person taps it when they want it. One
line in TreeMap carries the weight of this: `showsUserLocation` stays false until
somebody has already said yes, because MapLibre asks the system the moment it is
set, and without that guard iOS would get in first, on launch, with no reason
given.

---

## Landing after you have added something (2026-09-01)

**Looked up because Hidde walked the add-a-tree flow and found two things at
once: the loudest button on the page you land on is about going somewhere, and
nothing anywhere says the tree was saved.**

**Reference: iNaturalist.** Sharing an observation puts you on your own Me
page, where the observation you just made is the top row and carries its own
upload state. You are never left wondering whether it took.

**Reference: Google Maps.** Adding a missing place shows a short thank-you at
the moment you submit, the place appears under Your contributions, and the
verdict arrives later by mail. The acknowledgement and the STATUS are two
different things: one is a second long, the other stays true until the review
is over.

**Reference: Apple's HIG, "Feedback".** Status feedback belongs near the item
it describes, so somebody gets it without leaving what they are doing, and an
alert is never used merely to inform: "People don't appreciate an interruption
from an alert that's informative, but not actionable."

**Reference: Material, acknowledgement.** A submitted form is acknowledged by
one line at the bottom of the screen, briefly, with at most one action on it
(Undo). Not a dialog, not a screen.

**So the pattern, in three beats.** (1) You land on the THING you made, or on
the list holding it. (2) It is acknowledged in one line at the moment it
happens, non-modal. (3) Its state is written ON it and stays there while it is
true, because a toast leaves no trace and somebody coming back an hour later
has no way to ask.

**And the fourth, which is where ours went wrong:** the loudest control on that
page belongs to the thing you just made, which means finishing it or leaving.
Directions to a tree you are standing under, and "Add a tree" on the tree you
have this second added, both read as though the save did not take.

Read 2026-09-01:
- https://help.inaturalist.org/en/support/solutions/articles/151000192921-how-to-make-an-observation
- https://support.google.com/maps/answer/6320846
- https://support.google.com/maps/answer/9678350
- https://developer.apple.com/design/human-interface-guidelines/patterns/feedback/
- https://m2.material.io/design/communication/confirmation-acknowledgement.html

---

## Sharing something you made that has no page (2026-09-02)

**Reference: Strava.** Tapping share on your own activity draws a CARD rather
than sending a link: your photograph or your map, the facts on top of it, their
own mark in the corner, handed to the system sheet. Where the activity carries
photographs it asks which to use; where it carries none it uses the map.

**Reference: iNaturalist, which does the opposite and shows why.** Its share is
a LINK, because every observation has a public page. Ask which of the two you
are before copying either: a link is better when there is something to link to,
and an invention when there is not.

**Ours has no page.** A tree only you have holds no address on the web, so the
picture is the only honest thing to send. It carries the name, the date, the
species where you have named one, and the wordmark, which is the whole reason
to draw a card rather than to send the bare photograph.

**The shape is the photograph's own, 3:4 to 4:3** (Hidde, 2026-12-18: "het ligt
ook erg aan of de foto landscape of portrait is"; it was 4:5 always). The words
lie on the photograph (his choice, variant A, Strava's way, over Spotify's band
under it): the name bold, the place regular, our icon and address once at the
foot. Numbers: data/share-card.json, qa check_the_share_card_is_one_look().

**Also for a photograph on one of our trees, beside the link** (2026-12-18):
"Share your photo" hands on the card, one line of words and the tree's page.

**Who shared it, and when, looked up 2026-12-18 in real pictures.** Strava's
photo card and its sticker: the figures and the mark, no name, no face, no date.
Spotify's song card: title, artist, mark, nothing of the sharer. A Threads post
in an Instagram story: the writer's picture and name on top, no date, because
the words are the person's. A fan-made iNaturalist card: species, place, date
and time seen, no person. Instagram itself puts the sharer's face and the time
above every story. Not found: Letterboxd, AllTrails, komoot, Polarsteps.
So ours carries neither (Hidde, the same day: "Nee, zonder"): the tree is the
thing, and the app it is sent in already says who and when.
- https://www.bikeradar.com/news/now-you-can-create-custom-strava-cards-for-social-media
- https://www.tomsguide.com/wellness/fitness/stop-screenshotting-your-runs-this-hidden-strava-feature-looks-much-cleaner-on-instagram
- https://artists.spotify.com/blog/all-the-ways-to-share-your-songs-on-socials-from-spotify
- https://www.socialmediatoday.com/news/threads-now-offers-simplified-sharing-to-instagram/812790/
- https://forum.inaturalist.org/t/tool-for-sharing-inaturalist-observations/54480

Read 2026-09-02:
- https://support.strava.com/hc/en-us/articles/221089587-Sharing-Your-Strava-Activities
- https://forum.inaturalist.org/t/getting-creating-a-link-to-your-observations-so-they-can-be-shared-etc/49896

---

## A page for something a person added, and who may see it (2026-09-02)

**Looked up when Hidde asked the obvious next question about the share card:
"kunnen we niet een pagina maken van de boom die wel deelbaar is?"**

**Reference: Strava.** Every activity has a URL, and every activity carries a
visibility of its own: Everyone, Followers, or Only You, settable per activity
and as a default. Map visibility is a SEPARATE control on top of that, so
somebody can share the ride and hide where it started.

**Reference: iNaturalist.** Every observation has a public page and the default
is open, because the whole product is sharing. What is not open by default is
the LOCATION: observations of at-risk taxa are obscured automatically to a
0.2 degree cell, and only the observer and people they trust see the real
coordinates. The precision of the location is treated as a separate question
from whether the record is public.

**Reference: Google Maps.** A place somebody adds gets its page only after
review. Until then it lives in Your contributions, visible to them alone.

**So the convention is three decisions, not one:** does the record have a page,
who may open it, and how precise is the position on it. Every reference answers
them separately, and the two that publish user records both hold something back
about WHERE.

**What that means here, where the whole product is a map of exact trunks.**
Hard rule 10 already says we never undo a location a source withheld and never
send strangers to somebody's home, and a tree a person photographed may be
either. So a page for one of these carries the same three answers, and the
location one is not a detail: a garden tree is the case, not the exception.

Read 2026-09-02:
- https://support.strava.com/en-us/articles/15401987-Activity-Privacy-Controls
- https://www.inaturalist.org/pages/geoprivacy
- https://support.google.com/maps/answer/6320846

---

## Switching the language of a page

**References: komoot and AllTrails, both read directly on 2026-09-02.** Both are
the standing outdoor references, both are SEO-driven, and both translate real
content rather than only their interface, which makes them the closest thing to
our problem that exists.

**Where the control lives: the FOOTER, last item, in both.** Neither puts it in
the header, and neither uses a flag. komoot's is a plain line reading `English`
at the very bottom, after the legal links. AllTrails' is a native `<select>`
with `aria-label="Select a language"` in the footer's own `languageSelect`
block.

**How the options read: endonyms, the language named in itself.** komoot shows
`English`. AllTrails goes further and adds the country in the same language,
`English (US)`, `English (UK)`, `Dansk (Danmark)`, because it distinguishes
locales rather than languages. Not flags: a flag is a country and several of
these languages have no single country.

**URL shape: locale subdirectory, English on the bare path.** komoot uses
`/de-de/discover`, `/ja-jp/discover`, with `/discover` itself being English.
AllTrails uses `/de/parks/...`, `/es/parques/...`, English again on the bare
path.

**What we no longer copy, and why (2026-10-09).** komoot and AllTrails serve
every page under every locale, with the frame translated and the content in
whatever language it was written. We did the same from 2026-09-17 to 2026-10-09
(the fallback pages) and took it out on Hidde's "do this": under the September
2026 scaled-content demotion those pages were 8,025 of the 11,526 URLs we were
asking Google to ignore, seven crawled copies of every English page. The
reference sites can afford it because their locale pages carry real
translations and real user content; ours carried English text and a canonical.
So a translated page exists only where a real overlay exists, an untranslated
city is linked at its English URL from the translated chrome (`cityHref()` in
site/src/lib/i18n.ts), and the old URLs redirect. DECISIONS.md 2026-10-09.

**And AllTrails translates the PATH SEGMENT, not just the content:**
`/parks/us/california/yosemite-national-park` becomes `/parken/...` in Dutch,
`/parcs/...` in French, `/parchi/...` in Italian, `/parques/...` in Spanish and
Portuguese. This is worth recording because it is exactly what Contract J
already does with our question pages, `/seville/oldest-tree` against
`/es/seville/arbol-mas-antiguo`. Our URL design matches the reference without
having been checked against it, which is luck rather than judgement, and it is
now checked.

**Both emit `hreflang` for every locale of the page**, including
`x-default`, which we also already do.

**What we did that they do not, and it was NOT defensible. Corrected
2026-09-19.** This paragraph used to argue for an inline language link on the
page itself, on the ground that a reader who landed on the English page from
Google would prefer their own. The reasoning was fine and the PLACEMENT was
not: on a city page it sat directly under the intro, above the first tree, so
seven language names in six alphabets took the line between the lede and the
first photograph. Hidde, seeing it on /rome: "I don't think it makes sense to
give the translations this prime spot, that's not conventional."

He is right, and this entry had already said so two paragraphs up: neither
reference puts it above the content, in the header, or anywhere but last. The
inline argument survives only in the sense that the control must EXIST on the
page, which `hreflang` alone does not give a human.

**So: last item in the footer everywhere, and on a page with no footer, last
item in the sheet.** Three page types set `footer={false}` because the split
map layout has no room for one (`/[city]`, the translated city page, and
`/explore`), and on those the bottom of the sheet IS the footer. That is the
`.panel-lang` block. The old exception ("the map has no footer, so it sits
inline here, the same exception the city pages already make") is deleted rather
than narrowed: an exception that reproduced itself across three page types was
a default wearing an exception's clothes.

**The gap this lookup was done for.** A translated page of ours sits inside an
English frame: on `/es/seville` the navigation still reads Map, Cities,
Countries, Species, Parks, Collections, and the buttons still say "Suggest a
tree", "Sponsor this project" and "Get the app". Both references translate
their chrome into every locale they serve. Ours is roughly twenty strings.

Sources, read 2026-09-02: `komoot.com/discover` (footer, and its 14 `hreflang`
alternates) and `alltrails.com/parks/us/california/yosemite-national-park`
(footer `Footer_languageSelect`, and its 12 `hreflang` alternates). Airbnb was
not usable as a reference here: its page is behind a consent wall and its globe
control covers language, currency and region together, which is a different
problem from ours.

---

## Pinching a photograph on its page (2026-12-20, looked up)

A reader asked for "zoomable" tree photographs while the full-screen viewer had pinch and double tap all along, behind a tap: they pinched the page and nothing happened.

- **Instagram**: pinch on a photo where it stands, in the feed, on profiles and on Explore; "Pinch to zoom" since 31 August 2016 ([announcement](https://about.instagram.com/blog/announcements/introducing-zoom-on-instagram), [TechCrunch](https://techcrunch.com/2016/08/31/instagram-now-lets-you-zoom-in-on-photos-on-ios)).
- **AllTrails**: swipe the photos in the trail page's carousel, tap one to see it full size ([help](https://support.alltrails.com/hc/en-gb/articles/26225644800020-Photo-galleries)). No zoom sign on the photo.
- **Airbnb and Google Maps**: not found in writing what a pinch on the page's own photo does; not claimed here.

**Ours, both phones**: a tap opens the viewer, as before; spreading two fingers on the tree page's photograph opens the same viewer already magnified, as far as a double tap goes (`HeroPinch`, PhotoViewer.swift and PhotoViewer.kt). Ours does not snap back on release as Instagram's does: the viewer is the place to pan around a trunk. No icon on the photograph; its foot already carries Add a photo, the dots and the little map.

## Opening a photograph at full size (2026-09-03)

**Reference: Wikipedia's Media Viewer**, and it is the closest reference we have
because it has our exact content problem: photographs under a licence that
obliges a credit. Clicking a thumbnail opens a LIGHT BOX over the page, not a new
page. The image is shown at a screen-sized version, with the caption, the author,
the source and the licence along the bottom. Clicking the image INSIDE the viewer
is what goes to the original at full resolution. Escape closes it, an X sits top
right, arrow keys move between the images of a page.

That is the two-step Hidde described before either of us had looked it up: a
standard size on the page, the whole photograph one click further. It is worth
naming because the tempting shortcut is to link the thumbnail straight at the
original file, and that hands somebody a 6 MB image with no credit attached to it.

**Reference: Apple Photos, and every iOS viewer copying it.** The gestures are
not ours to invent and people arrive already trained: pinch to zoom and pan,
double tap to zoom in and out at once, drag DOWN to dismiss, single tap to hide
the chrome and leave only the picture. A viewer missing swipe-down is the one
people complain about, because it is the gesture the hand reaches for first.

**The size half, which is the part that actually bit us.** The convention is one
picture at several widths and the surface picking, `srcset` on the web and the
right url per view in the app. What it means in practice is that there has to be
something BETWEEN the card size and the raw original. We had 500px and then a
3008px, 6.6 MB file and nothing in between, so every card was a 500px image
stretched over a 1170px phone screen, and every hero was either capped or
enormous.

**Wikimedia's live thumbnail widths, re-probed 2026-09-03 on two different files:
250, 330, 500, 960, 1280, 1920.** 320, 400, 640, 800, 1000, 1024, 1600, 2000 and
2560 all return 400. The list written down here on 2026-07-31 stopped at 960 and
was incomplete, which had capped every Wikimedia hero in the app and on the web
at 960px since. This is the third time a probed verdict about Wikimedia has
outlived the fact; re-probe before trusting one.

Read 2026-09-03:
- https://www.mediawiki.org/wiki/Help:Extension:Media_Viewer
- https://en.wikipedia.org/wiki/Wikipedia:Media_Viewer
- https://www.lightgalleryjs.com/ (escape to close, arrows to move: the same two on every web lightbox library)

---

## A profile page, and where settings sit (2026-09-02)

**Reference: Polarsteps' own profile, and our app's My trees screen.** Hidde
put the two side by side and asked for the same shape on the web. What both do,
in this order: the avatar and name, a small follow line, a row of counts, one
primary action, then the person's lists as tabs. Settings are NOT on the page.
They sit behind a gear in the top corner and open a screen of their own.

Polarsteps: avatar, name, `51 Landen / 21 Volgers / 24 Volgend`, a red "Voeg een
reis toe" button, then Reizen / Statistieken as tabs. Read from
polarsteps.com/HiddeBurgmans, 2026-09-02.

Strava, AllTrails and Airbnb are the same shape, and it is the shape our own
`Collect.swift` already had. What the website had instead was a sign-in card
first, then account admin, a name editor and a delete panel stacked around the
trees, which is the fault Hidde found in the app on 2026-08-21 ("my first button
I see is to sign out or delete accounts") surviving a fortnight longer here.

**The lists are TABS, underlined, from the page's left edge (2026-10-10, Hidde: "the head section of the my trees page is really rommelig aligned").** Polarsteps' Reizen / Statistieken, Instagram's grid tabs and Strava's profile tabs are plain words with a line under the one that is on, never a grey segmented box. No number on the tab: the total is on the All chip under it ("skip the counts", same day). App: Collect.swift `lanePicker`; web: `.lane-picker` in style.css.

**The counts are the app's counts, not new ones**: trees you have stood in
front of plus the ones you added, the species among them, the countries. Taken
from Collect.swift so two surfaces cannot answer the same question differently.

**What differs per surface, and only this**: adding a tree is a camera sheet on
the phone and the contribute form on the web, because a laptop has no camera in
a park. The behaviour matches, the design does not have to (CLAUDE.md's
both-surfaces rule).

---

## A feature that lives in the app only (2026-09-02)

**Reference: our own AppModal, which already followed AllTrails.** When the
website carries a control for something only the app does, the control opens
the one app overlay. It does not navigate to a teaser page, and it does not
sometimes do one and sometimes the other: a control that behaves two ways is
two controls.

This settled the walks. They are the Plus product, so a web page showing the
route undercuts what is sold and a web page teasing it half-delivers. Hidde:
"stuur ze maar gewoon naar de app. Dan kunnen we zien hoe vaak het wordt geklikt
en gaan we dan maar snel die walks in de app maken." The tap count is the point:
it is what times the work in the app.

**The honesty half, which is ours rather than borrowed**: a page may only
mention the feature where it genuinely exists. `hasWalksPage()` gates whether
the word "walk" appears at all, so we never advertise a route the app does not
have. Enforced by `check_walks_go_to_the_app()` in scripts/qa.py.

---

## Dark mode, and what a map app darkens (2026-09-03)

Looked up the day the app shipped, because two of the first people to open it
were in dark mode and it was not nice. Half the app's surface had never been
photographed once: a simulator boots light and nothing had ever told it
otherwise, so every screenshot the sweep had taken in two weeks was daylight.

**Reference: Google Maps, Apple Maps, and OpenFreeMap's own dark style.** All
three darken the MAP, not only the chrome around it. Google publish their night
style array as a worked example, and two of its rules are structural rather than
decorative:

- **Water is DARKER than the land**, so it recedes at night: their land is
  `#242f3e` and their water `#17263c`. Ours had never been asked the question,
  because in daylight water is lighter than land and the instinct is to keep
  that relation.
- **Every label's halo is the background colour**, so a place name reads as a
  gap cut around the letters rather than as an outline drawn on top of the map.

OpenFreeMap serve a dark style over the same OpenMapTiles source and on the same
layer ids we use, which is what makes ours a colour mapping rather than a rebuild.

**Reference: Material's dark theme, for what a filled control does.** A dark
theme takes its accent from the LIGHT end of the ramp, tone 200 rather than the
daylight 500, and the label on it is DARK. Google's own dark products press in
`#8AB4F8` with near-black text, not in their daylight blue with white. This is
the rule we had half of: our moss did lighten in the dark and the label stayed
white, which measured 2.85:1 and looked like a highlighter.

**Reference: Apple's HIG, for depth.** In the dark the system uses two sets of
backgrounds, base and elevated, and a thing in front is LIGHTER than the thing
behind it. Nothing is separated by a shadow, because a shadow is invisible on a
dark ground. So the order in this app is map, then screen, then card, then sheet,
each a step up.

**What we got wrong and would get wrong again: a translucent material samples
what is behind it.** The bottom sheet, the floating "Map" pill and the round
buttons on the tree page are all `.regularMaterial`. On a cream map they render
light grey and white, which reads as a foreign panel dropped on a dark app. None
of those three was a bug in the chrome. Fixing the map fixed all of them, and
the general form is worth keeping: on a screen where something floats over
content, judge the floating thing against the content it will actually sample.

**What does NOT change in the dark: photographs.** Apple treat a photograph as
content and leave it alone, and AllTrails, Airbnb and Google all run full-bleed
pictures at full strength on a dark ground. Material's advice to cut luminance
applies to decorative imagery, which for us is the green tile a tree with no
photograph wears; that one is dimmed, the photographs are not.

Read 2026-09-03:
- https://developers.google.com/maps/documentation/javascript/examples/style-array
- https://tiles.openfreemap.org/styles/dark
- https://developer.apple.com/design/human-interface-guidelines/dark-mode

**2026-11-30: the night map was too dark, and green in the wrong place.** A
tester (Hidde's brother) on 2026-11-26: "really ugly, everything very dark".
The map was the cause: land `#0D0F0C`, near black with our green in it, and
roads and canals a darker olive on top, so streets, water and the dark-green
pins sank into one muddy field. Measured against apps that draw their own map
in the dark (2026-11-29/30):

| App | Night land | What else |
|---|---|---|
| Google Maps | `#242F3E` blue-grey | roads `#38414E` lighter, water `#17263C` darker |
| Strava (dark mode since 2024) | `#2A323D` blue-grey | green areas `#2B4045`, roads `#3D4353`; orange is the only loud colour |
| Gaia GPS (Dark Mode Maps) | `#3C413D` mid grey | light labels and lines |
| Apple Maps | neutral grey | thicker, lighter roads in dark (iOS 15); HIG: low contrast lets controls vanish into the map |
| AllTrails | none seen | website stays light with the phone on dark; app not seen |
| Polarsteps | satellite | the same imagery by day and night, photo pins in a white ring |

Nobody draws near-black with a colour cast. What changed, Hidde's yes 2026-11-30
("Voorstel live zetten"): land `#222528` neutral slate, roads `#3B4046`, water
`#121E2B`/`#182A3B` (blue, darker than land), parks `#1F3022`/`#233727` (the only
green), buildings `#2C3034`; scripts/map_style_dark.py holds every value. And the
back-to-me button wore `systemBackground`, pure black at night, a hole in the
map: it now wears `Brand.raised` (`#2C2C2E` at night, Apple's raised grey, the
grey of Apple Maps' own buttons), on iPhone and Android alike. Screens before and
after: drafts/design-2026-11-26-dark-v2/.

Read 2026-11-29/30:
- https://9to5google.com/2024/06/26/strava-dark-mode-android-ios/
- https://blog.gaiagps.com/navigate-with-dark-mode/
- https://justinobeirne.com/ios-15-beta3-cartography-changes
- https://apps.apple.com/us/app/polarsteps/id947925763
- https://www.alltrails.com/explore (with prefers-color-scheme dark)

## Light, dark or the phone's setting (2026-11-26)

A tester: "The night (dark) mode is very dark, and there's no way to turn it off." The apps only followed the phone. **Android's own dark-theme guidance** (developer.android.com, Dark theme) asks every app for an in-app choice of exactly three: Light, Dark, System default, with System as the default. **Google Maps** keeps the same three in its settings (Dark mode: on, off, same as device). Apple's Display & Brightness offers Light, Dark and Automatic for the whole phone and leaves the per-app row to the app.

**Ours, iPhone and Android:** an Appearance row under Preferences in Settings, beside Distances and in the same row shape (a menu with a tick), System, Light, Dark, System by default. It follows the account like Distances (profiles.appearance, supabase/profile-appearance.sql), and changes every window at once (iPhone: the windows' overrideUserInterfaceStyle, so an open sheet and the map turn too; Android: the theme reads it, and the bar icons follow). Files: Kit/Appearance.swift, Screens/Profile.swift, ui/Settings.kt, ui/Theme.kt. The dark ground went one step lighter the same day (#121410 to #1A1D18, the Android theme's background already), every text pair measured by scripts/darkcheck.py.

## Sending a mobile visitor to the app (2026-09-03)

Hidde, on the AllTrails sheet that had just interrupted him on his own phone:
"zijn we al zover dat we net als bij alltrails een overlay willen doen op de
mobiele website om mensen naar de app te sturen", and then the question that
decided it: "of gaan we daar seo mee killen?"

**Measured rather than remembered.** Each site below was fetched on 2026-09-03
with an iPhone Safari user agent and read for what it actually ships.

| Site | Apple's `apple-itunes-app` meta | Its own banner |
|---|---|---|
| komoot | yes, with `app-argument` | yes, an `AppBanner` component |
| iNaturalist | yes on the homepage, **none on a deep taxon page** | yes |
| Strava | no | yes, its own `SmartBanner` |
| Marktplaats | no | yes, its own `SmartBanner` |
| AllTrails | no | yes, the full-screen sheet |
| Reddit, Pinterest | no | yes, their own overlays |
| TripAdvisor | `app-id=-1`, which is the tag deliberately switched off | |
| Wikipedia | no | nothing at all |

**Four things that table says.**

1. **There are two schools and almost nobody abstains.** Apple's native meta
   tag, or a banner of their own. Only Wikipedia ships neither, and Wikipedia
   depends on search more completely than anybody else on the list.
2. **The nearest neighbour does both.** komoot is our shape exactly: outdoors,
   routes, a large SEO surface, European. It ships Apple's tag AND a component
   of its own, which is the answer to "which one" being "both, in that order".
3. **`app-argument` is the piece worth copying.** komoot hands the app the URL
   the person is standing on, so opening the app lands on that route. Without
   it the app opens on its own home screen and the reader has to find their way
   back to what they were reading.
4. **iNaturalist puts the banner on the homepage and not on the content page.**
   That is the cautious reading of the same worry Hidde had, and it is worth
   knowing somebody made that call deliberately.

**What we do, and why it is not the sheet from his screenshot.** Google names
an interstitial that covers the content on arrival from search as an intrusive
interstitial, and names a banner using a reasonable amount of screen space as
the exception, with Apple's smart app banner as its own example. AllTrails can
carry the cost because a large share of their traffic types "alltrails" into
the box. Ours is long-tail search with no referring domain a human made, so the
one channel we have is the one the sheet puts at risk. We take Apple's banner.

**What Apple's banner cannot do, which is the whole of the remaining gap.**
Safari draws it; Chrome on iOS and every in-app browser (Instagram, the Google
app) do not, and the screenshot Hidde sent was one of those. So a banner of our
own still has a job, and its shape is settled by the same reasoning: a bar at
the top of the page that pushes the content down rather than covering it, one
dismissal that sticks, iOS only, and never a dimmed backdrop.

**The badge is Apple's own artwork**, localised per language from Apple's badge
service, one file per language in `site/public/assets/appstore/`. A store
button is the most convention-bound control there is and drawing our own pill
with the words typed into it is the exact failure of 2026-08-20.

**Where the ASK sits, added 2026-09-04 from the same two screenshots.** Hidde:
"zullen we iig de download app knop uit het menu halen en altijd zichtbaar en
inderdaad op de homepage ook meer naar voren laten komen", then "volgens mij
doet alltrails het vooral naar voren komen op mobiel niet op desktop".

| | komoot's phone homepage | AllTrails' phone homepage |
|---|---|---|
| Header | mark, a filled pill, a hamburger | the full-screen sheet covers it |
| Over the photograph | headline, then one filled "Download de App" | search field, then two underlined links |

Two things both of them do, and we now do: **the primary CTA is visible in the
phone header rather than inside the menu**, and **the hero carries at most one
filled control besides the search**. What we still refuse is the sheet, for the
reason above.

**Which SIDE, because the first build got it backwards (Hidde, same day: "ik
zou zweren dat al je conventies je gaan vertellen dat die andersom moeten").**
The table above already says it, left to right: mark, pill, hamburger. The
menu button owns the outer corner and the CTA sits inboard of it, and komoot,
AllTrails, Airbnb and Booking all do that. It is a convention rather than a
taste because the menu is the one control present on every page, so it must
never move, while the CTA comes and goes; putting the menu inboard makes the
fixed thing shift position whenever the movable thing turns up. We shipped the
mirror image for a few hours because the code comment paraphrased this table
wrongly and the CSS followed the comment.

Two numbers that fall out of it, measured rather than guessed: the pill is 44
tall, which is Apple's minimum and what `scripts/layout_rules.py` measures, and
the wordmark beside the mark drops under 360px, because the bar wants about
346px in the longest of the eight languages.

**And what that hero button LOOKS like, from Polarsteps (2026-09-04).** Hidde
sent their phone homepage and said "kun je precies het ontwerp van deze knop
overnemen maar dan met ons app logo". Measured off the screenshot rather than
remembered: a white pill about 46 tall, the app icon 28 square close to the
left edge, a small gap, the label in 17px bold near-black, a soft shadow. The
padding is asymmetric on purpose, the icon nearly inset in the pill, which is
what makes it read as an app rather than as a link.

**The picture is the app's OWN icon, the file the store and the home screen
show**, not a site logo that resembles it, because the button's whole trick is
promising the thing the reader will find on their phone afterwards. Ours is
cream where theirs is a strong red, so it carries a 10% hairline; without it
the tile's edge vanishes into the white pill and the tree looks like it is
floating.

None of this is the App Store badge and it must never imitate one. Apple's
badge is Apple's artwork, is never redrawn, and belongs on /app and in the
download dialog. A brand's own pill carrying its own icon is a different
control, and Polarsteps, komoot and AllTrails all put one in their hero.

---

## Asking for an App Store review

**Reference: Apple's own SKStoreReviewController guidance**, not a specific
third-party app. Use the native `.requestReview` SwiftUI environment action,
never a homemade rating screen in its place (that is what Guideline 5.6.1
actually disallows: "custom review prompts"). Never wire it to a "Rate us"
button.

**No question of our own first, since 2026-12-24** (Hidde: "Haal hem weg").
From 2026-10-06 "Are you enjoying Ancient Trees?" came before the dialog and
only a Yes reached it. Google's in-app review guide says an app shouldn't ask
any question before the card, "Do you like the app?" by name. Apple's section 3
counts "filtered" feedback among the ways to be expelled from the Developer
Program; it does not name this question. It also brought next to nothing: of
16 messages from the feedback form, at most one looked like it came from "Not
really". Feedback has its own row in Settings. Ask at the end of a sequence the
person has just completed successfully, never on launch and never mid-task.

**What counts, corrected by Hidde on 2026-09-04: trees LOOKED AT, not
trees ticked off** ("afgevinkte bomen is wel te lang - ik denk naar 3
bomen bekeken in de app"). The first version counted ticks, which is the
strongest engagement signal the app has and also the rarest: a tick means
somebody stood in front of a trunk with a camera, so three of them is
weeks of walking and the ask would have reached almost nobody. Three tree
pages opened is a bar an interested person clears in one sitting, and it
is still engagement rather than a launch counter. Different trees, not
three visits to one.

**Where we ask: two moments, whichever comes first.** Closing a tree page
is the PAUSE Apple describes, the reader having finished something and
landed back on a list. Ticking a tree off is the payoff, described in
`CollectSheet.claim`'s own comment as "the app's job at that exact
second", and it counts toward the same three. Neither screen presents the
dialog itself: they raise a flag and `ContentView` makes the ask, because
the screen that notices a milestone is usually the one going away. See
`Kit/ReviewPrompt.swift` and DECISIONS.md-shaped reasoning in
`docs/superpowers/specs/2026-09-03-review-prompt-design.md`.

**Milestones, our own choice (Apple sets no specific numbers):** the 3rd,
10th and 25th different tree seen, each asked once, at least 7 days
apart, 3 asks in the phone's lifetime. The 3 echoes `Nudge.swift`'s own
"third save... starts to look like a collection" reasoning, reused here
as the same restraint pattern applied to a different ask.

**In TestFlight the dialog never appears at all**, whatever we call.
Apple disables it for TestFlight builds. A development build from a Mac
shows it every time with no throttle, and the App Store throttles it to
3 a year on top of our own cap. So "I saw nothing in TestFlight" is the
expected behaviour and never evidence of a bug here.

**How to SEE our own ask again once a phone has already asked (Hidde,
2026-10-09: "I haven't been able to see the new review flow because I
already reviewed the app").** The fired set lives in UserDefaults per
install, so an installed phone that has asked never asks again by tapping.
On a device: delete the app, reinstall, open three DIFFERENT tree pages and
close the third. Apple's dialog follows the
rules above (development build always, TestFlight never, App Store when
Apple decides; Apple's page says nothing about a person who has already
rated, read 2026-10-09). On a simulator: `-review-ask` raises Apple's
dialog a beat after launch.

Read 2026-09-03:
- https://developer.apple.com/documentation/storekit/requesting-app-store-reviews
- https://www.avanderlee.com/swift/skstorereviewcontroller-app-ratings/
- https://criticalmoments.io/blog/skstorereviewcontroller_guide_with_examples

---

## A detail page's facts, and a count you can tap (2026-09-04)

**Reference: AllTrails' trail page**, from Hidde's own screenshot of the
Klompenpad Netelenburchpad, plus Google Maps, Apple Maps, Airbnb, Strava and
the App Store's info strip.

AllTrails builds a trail page as: the name; one small underlined summary line
(rating, difficulty, place, every item a link); then a stat row where the
VALUE sits on top and the label under it, thin dividers, columns sized to
their content; then the description. Reviews come after the description.

Note the correction, because a draft here had it backwards: AllTrails puts the
value on top, not the label. That works for them because every value in the
row is short and numeric. The App Store's info strip does the opposite, label
on top, which is what you need the moment a value is a WORD that can wrap. So
the rule is not which one is right, it is: **value on top only when no value
in the row can wrap. Any value that is a word belongs on the summary line, not
in the row.**

Google Maps and Apple Maps agree on the other half: the count of what people
thought goes in the summary line under the name, and the control that lets you
add your own opinion sits lower, after the description.

**A count is the button.** Strava's kudos, Instagram's like, Reddit's upvote
and YouTube's like all put the number ON the control: one tap casts, the glyph
fills, a second tap takes it back. Nobody anywhere draws a number that is only
a number beside a separate button that casts. So the count in the summary line
and the control after the story are the same control drawn twice, and either
one takes the vote.

**One direction, not two.** Hidde, 2026-09-04: "i agree that we dont need a
thumb down." Every reference above offers a single positive act; the negative
lives in "Report a problem", which this page already has in its toolbar menu
and in the chips under the vote.

Read 2026-09-04:
- Hidde's screenshot of the AllTrails app, Klompenpad Netelenburchpad
- https://support.google.com/maps/answer/6230175 (Rate & Review, five stars, in the Reviews section)
- https://support.strava.com/hc/en-us/articles/216919067 (kudos)

---

## Saying how precise a location is (2026-09-04)

**Reference: Airbnb, iNaturalist, Google Maps, AllTrails.**

Nobody labels a pin. Airbnb's own words are "General location" against
"Precise location", and the work is done by the MAP: a shaded circle for the
general one, a plain pin for the precise one. iNaturalist obscures a location
by drawing a different marker shape, and calls the state "obscured" only in
its settings, never on the observation. Google Maps has no such label at all,
and AllTrails states no precision on a trail.

Two things follow, and Hidde made both points on the same day ("is dat
uberhaupt duidelijk? snappen mensen dat?"):

**"Pin" is our database field, not a word a reader uses.** The label is
"Location". What the reader wants to know is where they will end up, not what
kind of coordinate we hold.

**The values have to be a real opposite pair.** "Exact" against "Approximate"
is one; "Confirmed" against "Approximate" is not, because the opposite of
confirmed is unconfirmed, which says something about our records rather than
about their walk.

What does NOT change is the honesty rule this whole project runs on: an
approximate location says so, in the block and in the line that asks the
reader to place it. Airbnb shows it, we say it, and either is honest; what
neither does is dress an approximate position up as an exact one.

Read 2026-09-04:
- https://www.airbnb.co.uk/resources/hosting-homes/a/setting-expectations-with-an-accurate-location-491
- https://www.inaturalist.org/pages/geoprivacy

---

## Setting a species name in a small space (2026-09-04)

**Reference: Seek by iNaturalist, iNaturalist, PictureThis.** The common name
is the heading and the scientific name sits under it, smaller and italic. Seek
lets a person choose which of the two leads, which is the tell: they are one
fact in two registers, never two separate facts to be laid out apart.

The measurement that matters more than the reference, taken 2026-09-04 at
393 pt: a three-column fact row cannot hold a species name. "Years old
550-830" and "Location Approximate" leave roughly 46 points for the third
column, and no species name fits in 46 points. So the choice is not a matter
of taste, it is arithmetic: **at most two columns, or the species goes on its
own line.**

Read 2026-09-04:
- https://forum.inaturalist.org/t/display-both-scientific-and-common-names-in-seek/32834

---

## Naming an empty field somebody can fill (2026-09-04)

**Reference: Apple's Human Interface Guidelines, and Apple's own apps.** The
rule for a button is a verb or verb phrase that says what it does, with
unnecessary words and articles left out. Contacts writes "add phone" and "add
email", Reminders "Add Note", Photos "Add a Caption". None of them uses a
pronoun.

So an empty field's control is **"Add"**, never "Add it". Hidde asked which it
should be on 2026-09-04, and "it" fails twice over: it is the kind of word
Apple tells you to drop, and it points at the wrong noun, since the thing being
added is the species and "it" reads as the tree.

Bare "Add" rather than "Add species" only because the label sits directly
above the control in the same cell, and repeating the field name two
centimetres below itself is noise. Where no label stands beside it, name the
field, as Contacts does. Either way the accessibility label carries the field
("Add the species"), because a control has to make sense read aloud on its own.

Read 2026-09-04:
- https://developers.apple.com/design/human-interface-guidelines/foundations/writing

## Inviting somebody to the app

Looked up 2026-09-04, when Hidde asked for the invite link and said "conventie".

**Reference: Strava, AllTrails and Instagram, which all do the same thing.** An
"Invite friends" row in the profile or find-people area, opening the SYSTEM
share sheet with one short line and a link. None of them builds a screen for
it, and none asks for an email address to send it to: the share sheet already
holds every way this person contacts anybody, and it is the control they have
used a thousand times.

**What the link points at is the decision, not the row.** Two shapes exist.
Instagram and Strava send a link to YOUR PROFILE, so the recipient lands on you
and the follow is one tap. A plain App Store link brings somebody to the app
and leaves them to find you.

We send the App Store link, and it is a limit rather than a first version: a
profile link means a public web page carrying somebody's display name, and this
site does not publish a person's name (2026-08-11). Changing that is Hidde's
call, and it is what a follow-on-arrival invitation would cost.

**And email search is NOT the convention**, which is the question that led here.
It lets anybody test whether an address has an account, and Instagram, Strava
and Polarsteps have all moved away from it. Search by the name somebody chose,
plus an invitation, is what the field looks like now.

---

## Asking somebody why a place is worth visiting (2026-09-08)

Looked up when Hidde asked whether we should add a rule: "why remarkable? why
worth the walk? tell others why they should go and visit the tree", after four
trees went live in Nara from his own photographs with no reason attached to any
of them.

**Reference: Google Maps, "Add a missing place".** Three fields are required and
they are all FACTS: name, category, address. Phone, website and opening hours
are optional. There is no field anywhere in that flow asking why the place is
good. The opinion is a REVIEW, which is a separate act, performed later, usually
by somebody who was not the one who added it.

**Reference: iNaturalist.** Its notes field is for context a photograph cannot
carry, and its own guide gives examples of exactly that shape ("this fungus was
growing on a live spruce tree at the top of a hill"). Habitat and circumstance,
not advocacy.

**So the convention is a split, and it corrects what this project had.** What
the thing IS is asked at submission. Why it is WORTH SOMETHING is either the
publisher's editorial line or a reader's review, and neither is a gate on
adding. A required justification before somebody may contribute appears in none
of the references, and would turn a thirty-second act into homework.

**What we had was the opposite of the split: one field doing both jobs, and the
note silently becoming the title.** `CollectSheet.swift` asked "What makes it
special? A name, a species, a story…" and then used that same text, cut at 60
characters, as the tree's name. Writing a real sentence turned your sentence
into the title; writing nothing produced a tidy-looking "A tree I found". The
first eight photographs ever sent came in with the default name, seven of them
with a completely empty note. The single field was the invention, not the pair.

Now: "What is it called, or what kind of tree?" and "Why is it worth the walk?",
both optional, the name feeding the name and the note feeding the note.

**And the editorial half is ours, on the tree.** `why_go` in the schema is one
sentence saying why somebody should walk to this trunk, rendered on the page and
used as the meta description's lead where there is no age and no measurement to
lead on. That is the place-page description Google Maps carries, not a question
we put to the person holding the phone.

Read 2026-09-08:
- https://support.google.com/maps/answer/6320846
- https://www.inaturalist.org/posts/34222-inaturalist-how-to-observations-guide

---

## Asking whether a place was worth going to (2026-09-08)

Looked up when Hidde asked to end the photograph flow with "was it worth the
trip", thumbs up and down, "zodat we langzaam leren of bomen echt de moeite
zijn".

**Reference: AllTrails.** The prompt to rate comes after a COMPLETED recorded
activity, and only under two conditions: the activity attaches to a verified
trail, and you have not already reviewed that trail in the last twelve months.
Both halves matter here. It is asked about a thing the database already knows,
and it is asked once.

**Reference: Google Maps.** After you have been somewhere it asks "How was
[place]? Help others know what to expect." After the visit, never during, and
framed as helping the next person rather than as rating us. Its own support
forum is full of people asking how to turn the prompts OFF, which is the
warning that comes with the pattern: the ask is fine, the repetition is not.

**Reference: Apple's HIG.** Ask for feedback at a natural pause, never during a
time-sensitive or important task, and leave real time between asks because
"repeated rating requests can be irritating, and may even negatively influence
people's opinion of your app."

**So: on the payoff screen, inline rather than modal, once per tree, and not
answering IS the dismissal.** No skip button, because a skip button makes
declining an act. It sits ABOVE the Done button, since a control below the
control that ends a screen is a control nobody sees.

**Where we differ from all three, deliberately: thumbs rather than stars, and
the two thumbs mean different things to different audiences.** Hidde,
2026-09-08: "ik wilde duim naar beneden weg op de boom pagina maar in deze flow
is die bruikbaar - het is info voor ons niet voor de gebruiker. Thumbs up tonen
we wel." So the down thumb is a private signal and the up thumb is public. That
is a real distinction the references do not draw, and it resolves what looked
like a contradiction with his own ruling of 2026-09-04 removing the down thumb
from the tree page: on a PAGE, somebody has not been, so a thumbs-down blurs
into "something is wrong" and that page routes the negative to a report
instead. Here they have just stood in front of it, so the answer is
unambiguous, and this is the only state in the product where the question can
be asked honestly at all.

Same Supabase rows as everywhere else, kind `feedback`, why `worth it` or `not
worth it`, so the pipeline cannot tell the surfaces apart.

Read 2026-09-08:
- https://support.alltrails.com/hc/en-us/articles/360018930652-How-to-write-a-review-for-a-trail
- https://support.google.com/maps/answer/6230175
- https://developer.apple.com/design/human-interface-guidelines/ratings-and-reviews

## Saving a photograph taken in the app to the camera roll (2026-09-11)

**Reference: iNaturalist.** Its camera saves every photograph it takes to the
phone's Photos by default. The requests on its forum run the other way: a
switch to turn it OFF for people short on space, and the location travelling
with the copy. Nobody asks for a way in, because people expect a photograph
they took to be in their photographs.

**So: the camera path saves a copy, with the date and where it was taken, and
a photograph picked from the library is not copied again.** Add-only
permission, the smallest iOS offers: the app can put a picture in and never
read one back. Refused is silent, and the photograph is still recorded in the
app. Hidde, 2026-09-11: "doe dit maar dit willen mensen". No switch yet; the
day somebody asks for one, iNaturalist's forum says that is the switch to add.

Read 2026-09-11:
- https://forum.inaturalist.org/t/add-toggle-for-not-saving-photos-automatically-to-camera-roll/80231
- https://forum.inaturalist.org/t/photo-metadata-not-saved-in-ios-camera-roll/30582

## People who can be recognised in a photograph somebody sent (2026-09-11)

**Reference: Google Maps, Wikimedia Commons, iNaturalist, AllTrails,
Tripadvisor.** All five put it on the UPLOADER: whoever sends the photograph
confirms that anybody recognisable in it is fine with it. None of them blurs
faces in contributed photographs (Google's blurring is Street View only), and
all of them remove on request. Commons is the one that draws the useful line:
a bystander or background figure is judged very differently from a photograph
whose subject is a person.

**So, in /terms: a photograph should be of the tree, people in it are fine,
the sender makes sure a recognisable person is happy to be there, and anybody
recognisable can ask for it to come off.** Hidde, 2026-09-11, on his
girlfriend standing under the Sudajii of Omiya Gate: "als er mensen op staan,
tja dat is niet aan ons ... zet dat iig in de voorwaarden op die manier." A
viewing pass still prefers, on the Cadiz standard, the photograph where the
tree is the subject; a person in frame is never on its own a reason to refuse.

Read 2026-09-11:
- https://support.google.com/contributionpolicy/answer/7401426
- https://commons.wikimedia.org/wiki/Commons:Photographs_of_identifiable_people
- https://www.inaturalist.org/pages/terms
- https://support.alltrails.com/hc/en-us/articles/4412179068692-AllTrails-UGC-license-agreement
- https://www.tripadvisorsupport.com/hc/en-us/articles/200615067-Photo-Guidelines

## Asking somebody to measure a trunk (2026-09-11)

Looked up when Hidde asked to add girth as a data point ("we zouden girth
toevoegen als data punt").

**Reference: the Woodland Trust's Ancient Tree Inventory**, the largest
volunteer tree-recording scheme there is and the one whose volunteers do
exactly this. Measure at 1.5 m above the ground, record it in metres, keep the
tape flat and level; on a slope measure from the upper side, on a leaning tree
from underneath. And for somebody without a tape: **one hug is about 1.5 m.**

**So: one optional field, in metres, with the method in one line under it.**
"In metres, at chest height. One hug is about 1.5 m." Chest height rather than
"1.5 m" because nobody standing at a trunk knows where 1.5 m is and everybody
knows where their chest is. Optional everywhere, because the references never
make a measurement the price of adding a tree. The slope and leaning-tree
cases stay out of the app: they are right, they are the recorder's manual, and
a field hint is not a manual.

Stored as whole centimetres (`girth_cm`, the same field our city files and the
registers use), and read generously: "4.2", "4,2", "4.2 m" and "420 cm" are one
trunk, and a bare number under 30 is metres. One rule in two places,
`Sightings.girthCm(parsing:)` and `girthCm()` in contribute.astro, each with the
same twelve cases.

Read 2026-09-11:
- https://ati.woodlandtrust.org.uk/how-to-record/recording-guide/how-to-record-the-girth-of-a-tree/

## Adding a photograph of a place, and saying you were there (2026-09-12)

Looked up when Hidde photographed a tree at the Omiya gate in Kyoto, picked the
Sudajii out of the candidate list, and said afterwards: "dit was niet afvinken
maar een nieuwe boom." Our `claim()` does both in one tap: it attaches the
photograph to that tree AND ticks it off his collection.

**Google Maps keeps them apart.** Adding a photograph to a place is a
contribution, offered beside "Check in here" rather than as the same control,
and the two are counted separately (photographs earn Local Guide points; visited
places are their own list).

**iNaturalist keeps the identification separate from the record.** A photograph
becomes an observation, the app SUGGESTS a species, and a person confirms or
refines it; the suggestion is never asserted on the observer's behalf. Our own
`mayClaimWithoutAsking` already follows the same logic for the camera roll, and
`confident()` refuses to claim silently against an approximate pin.

**Where we genuinely differ**, and it is why this is not a straight copy: on
Google Maps a check-in is social, while here ticking a tree off IS the product
(collect is one of the four verbs), and somebody who photographs a tree while
standing under it has done the thing. So the two acts coincide far more often
for us than for either reference.

What the references say about the failing case is still unambiguous. When the
person is CHOOSING which tree this is out of a list, the app is being told about
a photograph, not being told the person stood at that trunk, and it should not
decide the second from the first. Undecided by Hidde as of this date.

Read 2026-09-12:
- https://support.google.com/maps/answer/2622947?hl=en&co=GENIE.Platform%3DAndroid
- https://help.inaturalist.org/en/support/solutions/articles/151000194901-how-do-identifications-work-

---

## Translating an APP, as opposed to a website (2026-09-17)

Hidde: "how to do it in app - can't you just use translation settings", then
"benchmark how competitors treat app translations". The website half is already
above under "Switching the language of a page"; this is the app half, and the
two are not the same problem, because a website serves a URL per language and
an app serves one binary to a phone that has already picked a language.

**Nobody ships an in-app language picker on iOS. Unanimous, and it is the
clearest answer in this file.**

- **AllTrails.** 14 languages. "The AllTrails app uses the language on your
  phone to detect which language the app will display in. If you wish to change
  the language of your app you will have to change the language on your
  device." The website keeps its footer dropdown; the app has nothing.
- **komoot.** 11 languages. Follows the device's system language on both
  platforms and cannot be overridden inside the app on iOS at all. Android
  alone allows a per-app override, which is an Android platform feature rather
  than a komoot design decision.

So: a String Catalog, the phone decides, no control anywhere in the app. The
control we would have reached for is the thing neither reference has.

**Content is a separate layer from the interface, and it localises later,
narrower, and by a different mechanism.** This is the part worth having looked
up, because "translate the app" sounds like one job and is three.

- **AllTrails** translates the interface into 14 languages and does NOT
  translate trail descriptions.
- **komoot** translates the interface into 11 and leaves community highlights
  and tour descriptions in whatever language their author wrote them.
- **Merlin (Cornell Lab)** has bird DESCRIPTIONS in 16 languages while its
  interface ships in fewer, so the two counts are independent in both
  directions.
- **iNaturalist** has 57 interface languages and takes species descriptions
  from the Wikipedia of that language rather than translating its own.

**And the species NAME is its own layer in both nature apps, with its own
setting.** iNaturalist puts common names under Content & Display as a lexicon
plus a place, separate from the interface language, and can show two lexicons
at once. Merlin localises common names through namesets shared across eBird,
Merlin and the Macaulay Library, so the name travels between products while
each product's prose does not.

That maps straight onto our data and is the cheap thing this lookup found:
our `species` field is 589 unique strings covering all 3,164 trees, against
3,164 stories that repeat never. Both nature apps localise exactly that layer
first and independently, so a translated species name can ship to every tree
in a language long before that language has any stories.

**Machine translation, where it is used, is labelled and the original stays
reachable.** Google Maps auto-translates reviews into the device's language and
shows the original underneath. Nobody silently replaces text with a machine
translation, which is the shape to copy if we ever use Apple's on-device
Translation framework for the long tail: a "See translation" affordance, not a
substitution.

**What this settles for us.** Three layers, not one job: interface (119 strings
already written in 7 languages on the web, waiting on a String Catalog and the
phone's own setting); species names (589 strings, shippable to every tree
independently of stories); and stories (per language where an overlay exists,
English otherwise). It also settles that the app needs no language control at
all, and that `/api/trees.json` carrying a `lang` is the mechanism, since the
app must not re-decide anything the server already knows.

**Somebody who prefers English on a Dutch phone (Hidde, 2026-12-04: "ik vind
bv vaak engels lekkerder dan NLs") is served by the system, not by us.** iOS
adds a Language row to Settings › <app> for every app that ships more than one
localisation, and Android 13+ has App languages per app once the app declares
its locales (`generateLocaleConfig`). That is the setting AllTrails points to
on Android and the reason neither reference builds its own picker. Built that
way on both phones 2026-12-04.

**A Translate link on content (looked up 2026-12-04, for the stories).** Google
Maps translates reviews by itself and marks them "(Translated by Google)" with
the original reachable; Airbnb translates listings and reviews by default and
puts "show original" behind its globe; neither AllTrails nor komoot was found
translating trail text or highlight tips at all. Mocked for Hidde as a link
under the story, "Vertaal naar Nederlands", turning into "Vertaald op je
telefoon · Toon origineel" (drafts/design-2026-12-04-translate/). His answer,
the same day: "ik denk dat we beter conventies kunnen volgen", so the story
and the access line arrive translated by themselves, Google Maps' and Airbnb's
way, with "Vertaald door je telefoon · Toon origineel" under them. Somebody who
wants the English sets the app to English in the system and sees no
translation at all. Built on both phones the same day: Apple's Translation
framework on iPhone (Kit/ContentTranslation.swift), Google's ML Kit on Android
(ui/ContentTranslation.kt), both on the device. Where the language is not on
the phone yet the page offers "Translate" rather than a download question on
opening a tree; Android fetches its model by itself on Wi-Fi, because ML Kit
asks nothing (data/android-parity.json, tree).

**The same link under a visitor's note (Hidde, 2026-12-15, on an Italian note:
"gewoon de ingebouwde vertaal tool van google", then "en bouw in apps").** A
note is a person's own words, so it stays as written until somebody taps
"Translate" under it, and "Show original" takes it back. Only when the note is
in another language than the page or app, and only when the phone or the page
is sure which one; an English app translates too. Apps: on the phone
(Kit/NoteWords.swift, ui/NoteWords.kt). Website: a link that opens Google
Translate with the note filled in (lib/tree-notes-js.ts).

Read 2026-09-17:
- https://support.alltrails.com/hc/en-us/articles/360028396712-How-to-change-your-AllTrails-language-settings
- https://support.komoot.com/hc/en-us/articles/10272835126426-Changing-Language-Settings-on-the-komoot-App (via search summary; the domain is blocked by this sandbox's egress proxy)
- https://newsroom.komoot.com/216676-komoot-adds-japanese-korean-polish-brazilian-portuguese-and-european-portuguese-to-its-growing-language-offerings
- https://www.inaturalist.org/blog/88740-using-inaturalist-to-learn-names-in-other-languages
- https://birdsoftheworld.org/bow/content/language-settings
- https://techcrunch.com/2017/04/24/google-makes-its-local-reviews-easier-to-use-when-traveling-with-automated-translation/
---

## Telling somebody what species they are looking at (2026-09-11)

**Two conventions, not one, and which one applies is decided by whether
identification IS the product or is a feature beside it.**

**Live in the viewfinder means the model is on the phone.** Seek by iNaturalist
puts the name on screen while you move the camera, and Merlin does the same for
birds; both run a model on the device and both work with no signal. Merlin is
the one that shows the price: it only fits because you download a Bird Pack for
one region first, so the model never has to hold the world. Neither is a
camera screen with a clever feature on it; identification is the whole app.

**Everything that has identification as a FEATURE takes a photograph first and
answers from a server.** AllTrails shipped exactly this as Outdoor Lens: you
point their in-app camera at a tree, snap, and land on a results page. So does
PictureThis, and so does iNaturalist's own main app, which keeps a small
on-device model only as the offline fallback. AllTrails is the closest shape to
ours, an outdoors product that added identification, and it is the one that
went to the server.

**Three details of the AllTrails result screen worth copying, all three of them
about honesty rather than accuracy.** It shows a probability rather than a
verdict. It lists up to five alternatives underneath, so the screen admits it is
ranking rather than knowing. And offline it does not fail: the scan is saved to
the logbook and identified when the signal comes back, which is the same thing
PictureThis does with the photographs you take in a garden with no reception.

Ours is the second shape. `SpeciesChooser` already keeps room above its list for
a suggestion, which is where a ranked answer lands, and `SightingSync` already
queues a photograph that could not be sent, which is the offline half. What we
do not have and they do is the model.

**One thing they do that we now do too: AllTrails put Outdoor Lens behind Peak,
their paid tier.** Hidde ruled the same way for ours the day this entry was
written, so recognition is Plus and waits on his time (DECISIONS.md
2026-09-11). What stays his alone under hard rule 2 is the price and whether it
sits inside Plus or beside it.

Read 2026-09-11:
- https://support.alltrails.com/hc/en-us/articles/40312229299348-Introducing-Outdoor-Lens
- https://www.picturethisai.com/faq
- https://apps.apple.com/us/app/seek-by-inaturalist/id1353224144
- https://support.ebird.org/en/support/solutions/articles/48000961587-merlin-bird-id-faqs
- https://www.inaturalist.org/blog/108940-new-inaturalist-app-for-iphone
## A directory of places, when most places hold one thing (2026-09-11)

The question: /cities listed all 582 place files as equal cards, so Cooper
Creek with one tree sat between Brisbane with twenty and Hobart with eleven.
Hidde: "Ik zou in de city lijst wel echt cities alleen tonen en niet bomen die
random in een park staan."

**Reference: AllTrails, from the check already recorded in SEO_GEO_BLUEPRINT.md
v1.14 (2026-08-24) rather than a new fetch, because their robots.txt disallows
ClaudeBot and that check was made by hand at Hidde's request.** Their place URL
(`/netherlands/north-holland/amsterdam`) holds a computed list of trails, and a
single named trail lives at its own permanent `/trail/...`. A trail is never
promoted into the place directory because it happens to be famous: the two are
different kinds of object with different URLs, and the directory lists places.

**Reference: Google Maps.** A landmark is a place with a pin and a page, and it
never appears in "cities" browse. Administrative browse lists administrative
things.

Read across to us: a single famous tree that was given a place of its own under
the floor exception (CLAUDE.md, 2026-08-31) is our `/trail/...`, not our
`/amsterdam`. It keeps its page, its pin and its country-page row, and the city
directory lists cities. Where we differ from both references, and it is forced
by our own data model: our famous tree IS a place file, so the split cannot be
a URL shape and has to be a listing rule (site/src/lib/city-index.ts).
---

## Asking a contributor how thick a tree is (2026-09-11)

The lookup, recorded before any design, because Hidde asked whether we could
get a trunk size out of a contributor and turn it plus a species into an
approximate age. Built the same day, as the trunk row in the app's add-a-tree
sheet; what it became is at the bottom of this entry.

**Reference: the Ancient Tree Inventory (Woodland Trust).** The largest
citizen-science tree recording project there is, 15 years of it, and the only
one of our references whose contributors are asked for a measurement at all.
Two things it does. Girth is recorded at 1.5 m above the ground, tape level and
flat against the trunk, with published variants for a leaning trunk and for
multiple stems. And for anybody without a tape it publishes the HUG: one adult
hug is 1.5 m fingertip to fingertip, and it prints a threshold table in hugs
per species (oak 3 hugs, beech 2, sweet chestnut 4, Scots pine 1, hawthorn an
elbow hug). So the convention for an amateur is not a number in centimetres, it
is a body.

Note for a later run: this is their published METHOD, not their data. The
London gate in CLAUDE.md (no Woodland Trust tree records without written
permission) is untouched by using a measuring convention they publish for
everyone.

**Reference: ForestScanner and Arboreal Forest.** Both measure diameter at
breast height from the iPhone's LiDAR, in augmented reality, one shot. The
peer-reviewed accuracy against calipers is better than a citizen needs: RMSE
2.3 to 3.1 cm, with a slight underestimating bias of about 1 cm. LiDAR is
iPhone Pro and Pro Max from the 12 onward, so roughly a third of phones.

**What the two lookups say together, and it is the decision-shaped fact.** The
error in a DERIVED AGE is dominated by the growth rate assumed for the species,
not by the measurement. An open-grown trunk puts on roughly 2.5 cm of girth a
year and a crowded one roughly 1.25, so the honest output is a band a factor of
two wide whatever the tape says. A hug measured to plus or minus 25 cm and a
LiDAR scan measured to plus or minus 3 cm produce very nearly the same band.
The expensive instrument buys precision the answer cannot use.

Read 2026-09-11:
- https://ati.woodlandtrust.org.uk/how-to-record/recording-guide/how-to-record-the-girth-of-a-tree/
- https://www.ancienttreeforum.org.uk/wp-content/uploads/2015/03/ATHmeasureleaflet1.pdf
- https://link.springer.com/article/10.1007/s10531-020-02033-2
- https://academic.oup.com/forestscience/article/70/4/304/7664433
- https://www.sciencedirect.com/science/article/pii/S157495412400092X
- https://en.wikipedia.org/wiki/Tree_girth_measurement

**What we built, the same day.** A row in the add-a-tree sheet asking "How
thick is the trunk?", answered in hugs on five capsules: less than 1, 1, 2, 3,
4 or more. Optional, like both fields above it.

**Hugs rather than a number**, since somebody in a park has no tape and a
number would also force a metric or imperial question that a body sidesteps.
The phone stores the answer as given ("<1", "1", "2", "3", "4+") and the
conversion to metres lives in scripts/sightings_inbox.py, so it can be
corrected without an App Store release.

**The explanation sits above the control**, not under it as a footnote, because
it defines the unit somebody is about to count in rather than helping after the
fact. A chip saying "2 hugs" means nothing until you have read what a hug is.
Our own web contribute form already does this, hint between the label and the
field.

---

## Picking one value out of a few, inside a form (2026-09-11)

Looked up because the trunk row above needed a control and the first version
picked the wrong one.

**Reference: Apple's Human Interface Guidelines, segmented controls.** A
segmented control is for "closely related choices that affect an object, state,
or view, such as helping people switch between views in a toolbar", it holds
five or fewer segments on iPhone, and its segments are EQUAL WIDTH. Its labels
have to be short and of roughly equal length, because a segmented control
cannot wrap or resize text without looking broken.

**Reference: the choice chip, as every consumer design system uses it.** A chip
is for selecting an INPUT out of roughly three to six options, the way a radio
button does. It sizes to its own text, the row wraps, and it is toggleable, so
tapping the chosen one takes the answer back.

**So the test is what the control DOES, not how many options it has.** Switching
what is on screen is a segmented control. Answering a question is a chip row.
Ours answers a question, and "4+ hugs" beside "Less than 1" is exactly the
unequal pair a segmented control handles badly.

**Where we got it wrong first, which is the part worth keeping.** The first
version used a `LazyVGrid` with adaptive columns. It wrapped correctly and it
forced every chip to one width, which is a segmented control wearing capsules:
it had the chip's shape and the segmented control's behaviour, and it came from
reaching for the container SwiftUI ships rather than the one the convention
asks for. SwiftUI has no flow container, so a chip row is the `Layout` protocol
(`FlowRow` in CollectSheet.swift).

Read 2026-09-11:
- https://developer.apple.com/design/human-interface-guidelines/segmented-controls
- https://developer.apple.com/documentation/swiftui/pickerstyle/segmented
- https://medium.com/tap-to-dismiss/select-to-proceed-996d19c8a7a4
- https://www.createwithswift.com/mastering-forms-in-swiftui-selecting-information/
## Your own photograph of a place somebody else maps (2026-09-11)

The situation: you tick off one of our trees and photograph it. The tree has a
page of ours, with our own picture or, for two thousand of them, none at all.
Whose picture does the page show?

What the references do, read 2026-09-11:

- **Google Maps.** A place keeps its own cover photo, chosen by Google. Yours
  lands in the place's photo set and in "Your contributions", labelled as
  yours, and it can become the cover only through their ranking, never by
  arriving. https://support.google.com/maps/answer/7013631
- **iNaturalist.** Your photograph belongs to your OBSERVATION, which is your
  record of standing there. The taxon page keeps its own curated images and
  only promotes a photograph through a separate community step.
  https://www.inaturalist.org/pages/help
- **AllTrails and Strava.** The photograph belongs to your activity or review
  and shows there; the trail keeps its own hero.

The shared rule: **the place keeps its own picture, and yours is yours,
labelled.** Nobody's snapshot silently replaces the curated image, and nobody's
snapshot is thrown away either.

Ours, and where it differs: most of our trees have NO picture, which is not a
state Google Maps is ever in. An empty slot is not a curated choice, so yours
fills it, with the label "Your photograph" so the two are never confused. Where
we publish one, ours stays and yours stays yours. Same rule on both surfaces:
`TreeDetail.myShot` in the app, `my-trees-js.ts` on the website.

What this is NOT: publishing. A photograph on the page for everybody is a
separate decision made by a viewing pass (CLAUDE.md, Step 0b), and it needs
somebody to look at the pixels first.

---

## Where you land after signing in and after signing out (2026-09-18)

**Looked up because Hidde asked whether the sign in / sign out flow had ever
been benchmarked and said it feels clunky about which pages he ends up on. It
had not.** This file already carries five entries on the sign-in SHEET: its
shape, its button order, Google in front and Apple behind More options, what it
says, and why the web and the app draw different buttons. Every one of them is
about the moment of asking. Nothing anywhere covered the moment after, which is
where the flow was actually broken.

**Reference: the pattern already in this file, "Landing after you have added
something" (2026-09-01).** It was written about adding a tree and it transfers
whole, because signing in is the same shape of act: you land on the THING, it
is acknowledged at the moment it happens without a modal, and its state is
written ON it and stays there while it is true. A toast is not the
acknowledgement; the state is.

**Reference: our own app, which had it right.** `SignInSheet` is a sheet over
whatever screen you were on. Signing in shows a spinner and dismisses back onto
that screen. You never go anywhere. Signing out from Settings leaves you on
Settings with the identity row swapped to "Sign in" and your collection safely
in the account. The website did neither.

**Reference: Material 3, snackbar and acknowledgement.** An acknowledgement is
one line, non-interruptive, and never a screen. Which is the argument for NOT
building a toast here: our house answer is the same one WorthIt.swift and
`TreeDetail.mineStatus` already give, that a toast leaves no trace for somebody
coming back an hour later, so the lasting state does the job instead.
https://m3.material.io/components/snackbar/guidelines
https://m2.material.io/design/communication/confirmation-acknowledgement.html

**Reference: OAuth's own return leg.** The provider hands the person back to a
redirect URI, and sending them on from there to where they started is the
CLIENT's job, not the provider's. Ours passes the current path as `redirect_to`
and so returns to the right URL; what it did not do is make the page work when
it arrived.
https://auth0.com/docs/authenticate/login/redirect-users-after-login

**So the rule, in three parts.**

1. **Signing in never moves you.** You come back to the page you were on, and
   that page shows you signed in on its FIRST paint, not after a reload.
2. **The act that asked for the sign-in is finished.** A gate turns one press
   into a sign-in; pressing it a second time afterwards is the person doing our
   bookkeeping. This binds a GATE (a save, a tick: one press, the account was
   the only thing in the way) and never an opinion. A vote or a report is not
   posted on somebody's behalf because they signed in afterwards.
3. **Signing out leaves you where you are**, with the state around you swapped,
   and never on a sign-in form. Landing somebody on a sign-in form is the last
   thing signing out should do.

**What ours was doing, all three wrong, and why nothing caught it.** The token
coming back in the URL fragment was parsed at the FOOT of the body, and every
script that asks who you are runs earlier: the hearts, the ticks, the vote,
/account/settings. All of them asked before the answer existed and painted the
page signed out, so you returned from Google onto your tree with your own saves
invisible. It was masked by the only two surfaces that happened to be fine:
/account parses the fragment itself, and the nav's "Account" swap is a
`type="module"` script, which the browser defers until last. The save you
pressed was dropped entirely, on the website and in the app alike. And signing
out sent you to /account, which for somebody who has just signed out is the
sign-in form.

The fix is structural rather than per page: `SIGNIN_CATCH_JS` in the head, so
whatever a page asks it gets the right answer on the first ask; a pending act
carried across the round trip and replayed once the account's lists have
landed; `Nudge.finish` doing the same job in the app; and sign-out swapping the
page in place.

## The site footer

Read 2026-09-23, after Hidde, on a screenshot: "de footer is qua alignment en
design heel raar opgebouwd." Measured rather than remembered, all three at a
1440 viewport on the day.

| | column grid | language control |
|---|---|---|
| AllTrails | four equal columns, 310px each, x=100/410/720/1030 | bottom bar, hard right, x=1148 |
| komoot | four equal columns, x=120/427/734/1041, a 307px rhythm | bottom bar, hard right, x=1056 |
| iNaturalist | ragged, content-width: x=150/287/443/579, right half empty | none |

Two things both references agree on, and they are the two ours got wrong.

**Columns get one width and fill the band.** Neither lets a column shrink to
its longest word. Ours was `display:flex` with no widths, so the three columns
came out 320, 64 and 114 wide, nothing lined up with the browse block directly
above it (four columns of 231 at x=210/473/736/999), and the last link stopped
at 42 percent of the band with 426px of empty page to its right. iNaturalist
does exactly this and is the one of the three that reads as old.

**The language control is not a column.** Both park it in the bottom bar,
right, opposite the copyright. Ours was declared as the fourth column and is
489px wide, so it never fitted: it flex-wrapped onto a row of its own between
the columns and the copyright, and the four-column layout the markup describes
was never once drawn on a screen.

The fix is `repeat(auto-fit, minmax(200px, 1fr))`, which is the same track
minimum `.dir-cols` uses, so the footer and the browse block break at the same
widths instead of only agreeing on a wide screen. Verified at 1440, 1100, 860
and 375: at every one of them the footer's column edges are the browse block's
column edges, and at 860 both drop to three columns together.

A fifth heading came out of it: the middle column was headed "Ancient Trees",
hard-coded and untranslated, which printed the brand name twice in one footer
beside the wordmark. It is two columns now, "The project" and "The data", both
in all eight languages.

## The top of a detail page on mobile web (2026-09-24)

**Reference: AllTrails' trail page on mobile web** (alltrails.com/trail/us/california/mist-trail, read at 390px on 2026-09-24).
Breadcrumbs sit in one thin line under the site header, visible on a phone. Then the photograph, full width, carrying its controls as round buttons ON it: a back arrow top-left, the actions (download, invite, completed, save) top-right, the map inset bottom-right. There is no separate bar between header and photograph. Share lives in the pinned bottom bar.

**What we took:** the same. Our app's tree page puts share and report in a toolbar row above the photo because iOS has a navigation bar with a back button there; on the web that row was a white strip holding two icons (Hidde: "logisch op app want terug knop maar niet logisch op web"). So on the web: breadcrumbs line, then the photograph with back (top-left), share and report (top-right) and the map inset (bottom-right). Back returns to the previous page when it was one of ours and to the city page otherwise.

## The globe on a profile (2026-09-25, withdrawn 2026-09-26)

**Reference: Polarsteps' profile globe**: the whole sphere on black space above the profile sheet, spun by a finger and pinched to zoom. We built it with MapKit's satellite flyover and took it out the next day on Hidde's word: "haal de hele 3d map er maar uit, die moet uitvoerig getest worden, val maar terug op de platte kaart die we overal gebruiken." A second map engine on one screen is a second thing to test on every phone and OS, for a view only collections spanning two countries ever reached. My trees draws the same flat map as every other screen; it already frames trees in several countries. Reopening the globe is his call, and starts from this entry rather than from zero.

---

## Adding a tree: straight to its page (2026-09-26)

**Reference: iNaturalist.** Photo, then the "what is it" suggestions, then one screen that IS the observation (photo on top, species, place, notes) with Save/Upload at the foot; after it you are on the observation. **Strava** ends a recorded walk the same way: the activity, with Save below it, then the activity page.

**What we took.** Hidde found our form before the tree page asked what the page asks again ("this page asks the same info"). So a tree we do not map goes from the photograph straight to its own tree page as a DRAFT: same layout as the saved page, the Age, Girth and Species "+ Add" fields, the story, the sign photograph, and **Save tree** where Share will be. No "Added to your trees" note until it is saved; after Save the page stays, the note appears and the button becomes Share (the three beats of "Landing after you have added something"). Back on a draft asks "Discard this tree?", Keep editing or Discard. A draft lives on the phone only: never synced, never counted, dropped at the next launch if the app closed on it. "Which one is it" still comes first whenever mapped trees stand nearby, because it is what stops duplicates.

**Changed 2026-10-14 (Hidde: "you then come on almost exactly the same page which should have some confirmation in between").** The note after Save was a 1.5 second HUD over a page that barely changes, and he never saw it. Save now opens a sheet, "Added to your trees", the tree's name, Done, the same moment collecting one of ours gets ("You found …", CollectSheet). Done leaves you on the saved page with Share. His call over Material's one-line acknowledgement above.

**Changed 2026-12-23, both apps (Hidde: "je zou het veel verder open willen zodat je ziet wat je kan toevoegen", and on six equal "+ Add" lines "wel een heel oninspirerend lijstje ... het zijn allemaal andere waarden").** Every field stands on the page in its own shape and you type where it stands: the name with a pencil (the made-up one is its placeholder), Move the pin, Species as a choice with an arrow, Age and Girth as two small fields, "What makes it special" as a box with room and under it that it shows on the page with your name, photographs as four squares. What is still being typed counts on Save. No menu on a draft. Save lands on a sheet with the picture to share, "Share your tree" and Done, and says what happens next; the saved page shows what is missing as one line each with "+ Add", opening that one thing, and one grey line that we are taking a look. DraftFields.swift, DraftFields.kt.

**Changed 2026-12-29, both apps (a reader through Hidde: why fill it in when you look it up anyway; "het is hem ook niet duidelijk of die nou opgeslagen is of niet, die deel knop lijkt er teveel op").** Under the name a draft says "Fill in what you know. We'll look into the rest after you save." The sheet after Save is titled "Your tree is saved", with Done in green and "Share your tree" grey under it, the order the payoff of collecting has. On the saved page the state is a moss tick, "Saved in your trees", and Share is grey: a green pill where Save tree had just stood read as a save still to do.

**Changed 2026-12-30, both apps: adding and editing are one screen** (Hidde: "cant we just use that one twice so we keep it consistent"), as Contacts uses one for New contact and Edit contact. "Add new tree" on the list opens Edit tree's form with Cancel, "Add new tree" and Save: photographs, where it stands, about the tree. The draft page of 23 December is gone. EditTree.swift; TreeForm in EditTree.kt.

**And Save lands on your own trees** (Hidde: "it would make more sense that your profile is at the background of that overlay"): the form closes, Profile opens on Collected with the new tree first, and "Your tree is saved" stands over it, small enough that the tree shows above it. iNaturalist's Me page, above. SavedTreeSheet.swift, SavedTree.kt.

**The search has a way back** (Hidde: "im not able to go back to adding a new tree"): an arrow where the magnifying glass was, as in the map's own bar. A row is one button with a chevron, and a tree of your own at the spot leads the question, also when one of ours stands further on.

---

## More than one photograph when adding a tree (2026-09-26)

Hidde: "should the option to add more than one photo also be added to all tree add pages please benchmark."

**Reference: iNaturalist.** One observation holds several photographs of the same organism from the same encounter, up to twenty; the "+" beside the photos adds another, and the first is the lead ([help.inaturalist.org](https://help.inaturalist.org/en/support/solutions/articles/151000197160-how-to-make-an-observation-with-the-inaturalist-iphone-app), [iNaturalist blog](https://www.inaturalist.org/posts/34152-multiple-photos-per-observation)).

**Reference: Google Maps.** Adding a missing place and adding photos to a place are both contributions, and a place takes several photographs ([support.google.com, add a missing place](https://support.google.com/maps/answer/6320846), [add photos](https://support.google.com/maps/answer/2622947)).

**What we took.** Up to four on both surfaces: the first is the tree's picture and the only one that can ever be published; up to three more are evidence, stored privately (`extra_photos`). The separate "Photograph the sign" button went, because a sign is just one of those photographs, and the hint says so: "A photo of the sign helps". App: a "More photographs" row on the tree's own page with a "+ Add photo" tile, on the draft and after. Web: /contribute's photo field takes several files, and a second press adds to them. Four rather than iNaturalist's twenty, for the scarcity reason recorded under "Several photographs of one tree".

---

## Long text on a tree page: Read more (2026-09-27)

**Reference: AllTrails' trail description and the App Store's app description**: a few lines, then "more", expanded in place with no sheet. Airbnb opens a sheet, which suits a listing with headings and is heavier than a paragraph needs. Hidde: "dit is nogal veel tekst ... afkappen en read more logischer, ook op web."

**What we took:** each access and transport line stops at two lines with "Read more"; the STORY always shows in full (Hidde, same evening: "not sure the main story deserves a read more"; it is capped at 250 words and it is the product), that opens it where it stands; the button appears only when something is actually cut. App: ExpandableText. Web: .td-clamp in TreeDetail.astro, labelled from UIStrings.readMore in every language, the full text still in the page for search. The Discover more chips wrap onto new rows on both surfaces, as the website already did.

**Changed 2026-10-30, the App Store's exact shape, app** (Hidde: the "Read more" button was "een beetje raar" with "een raar effect als je erop klikt"). The App Store puts "more" at the end of the last visible line over a short fade; a tap on the text opens the rest at once, and there is no "less". Ours (ExpandableText.swift, story and access lines alike): the same, with no animation (the animated line limit cross-faded the paragraph while the page slid), cut by measured height rather than a character count. The website's .td-clamp still has its button under the text.

**Changed 2026-12-21, the story folds only past 150 words, website** (Hidde, on the Olive of Mouchão: the Read more "doesn't make a whole lot of sense anymore" now the stories are short). Measured in his Chrome: AllTrails' trail description and the App Store's description both clamp at 5 lines, Tripadvisor's reviews at 4, but their texts run 300 to 600 words, so "more" hides most of it. Ours run 75 to 250 (median 95), and the old six-line cut showed a 115-word story's first six lines and faded out the last four. Guidance (snook.ca, Baymard) is the same: never a Read more that reveals a few lines. So: 150 words or fewer always whole, about four in five trees; past 150, five lines and Read more, which then hides at least two thirds. Counted with Intl.Segmenter, so Japanese counts like the spaced languages. TreeDetail.astro STORY_FOLD_WORDS. The apps followed on 2026-12-22.

**Changed 2026-12-22, both apps** (Hidde: "do it both for android and ios if it is conventional"). The convention is the fold itself: a few lines, "more" on the last one, opened in place. The reference apps fold on lines alone, whatever the length; standing whole up to 150 words is our own choice, because our stories are short. The apps' gesture and look are unchanged. One rule on all three surfaces: data/story-fold.json, held by qa check_the_story_folds_alike(). iOS and Android: StoryFold in ExpandableText. A reader's own tree follows the same rule. The access lines keep their two lines.

**Changed 2026-12-31, the ticket too** (Hidde: the text with the tickets is "soms echt mega lang"). It is the same access text in the blue band, up to 714 characters, and it was the one place that never folded. Two lines and Read more, on the website and both apps.

---

## A line of explanation on the "add" sheet? (2026-09-27)

Hidde asked whether an action like "Add a tree" should carry at least one line of copy explaining it. From the references as recalled that evening (not re-read): iNaturalist's + opens a menu of labelled options (AI camera, camera, photo library, sound) with no sentence; Google Maps' Contribute offers Add place, Add photo, Write a review as bare labels; Instagram's + is Post, Story, Reel; AllTrails goes straight to the picker; PictureThis and Seek go straight into the camera and put their one hint IN the viewfinder. Apple's HIG on action sheets: provide a message only when necessary.

**So no line on the sheet.** The button pressed already said what happens, and the camera and the library speak for themselves. Explanation belongs in two other places: an empty state or onboarding card, where somebody does not yet know the feature exists (Discover's "The map is still growing" card), and inside the camera as a hint while photographing, if one is ever needed.

---

## Four small ones from the 2026-10-01 walk

**No make-button on your own profile when the tab bar has one.** Instagram and Strava put their create button in the tab bar and leave it off the profile; Polarsteps' red button sits on a profile whose tab bar has none. Ours has the camera in the tab bar, so the big "Add a tree" left My trees. Find people moved beside the name as a 44pt icon, the way Instagram's discover-people icon sits in its profile header and Strava's in the corner of You. **Partly changed 2026-12-17, see "Adding to your own collection from the collection itself".**

**A sign-in sheet is title, three equal buttons, one line of terms.** AllTrails and Airbnb: Apple, Google, then "Continue with email" as a third button of the same size that opens its own field, and one sentence under them linking Terms and Privacy. No paragraph about storage on the sheet; the privacy notice says it. Solid sheet, never glass, because the page behind bled through the buttons.

**Camera or library: two equal choices with icons.** iNaturalist's + and Apple's own add-photo menu give the camera and the library the same weight. A filled button over a text link read as one action and a footnote.

**One word for pending.** Google Maps shows one "Pending" for an edit, a photo or a new place, then "Published". Ours is "Sent to us" for a tree you added and for a photo of one of ours alike, then "On the map" or "on the tree's page".

**A confirmation that needs no answer is Apple's grey HUD.** Music's "Added to Library" and Photos' "Saved": a rounded material square in the middle, a checkmark over one or two words, gone in about a second and a half, nothing to tap. Used for "Tree saved" (Kit/DoneHUD.swift). Anything offering Undo is a Google Maps snackbar at the bottom instead.

## A shelf's way to the full list: "See all >" on the heading line (2026-10-04)

Hidde, comparing the app's Discover with the website's home: "let's make this
see all button consistent for these rows. I think app does it better."

**The app** (Discover), **the App Store** (Today and app shelves) and
**Airbnb** (category rows) put a short "See all" with a chevron at the right
end of the shelf heading, the same two words on every row, and never wrap it
under the heading on a phone. The website had a different underlined label
per row ("All 186 species", "All parks", "All cities") that dropped onto its
own line under 800px.

**What we do:** one `seeAll` string in eight languages and a chevron, on the
heading's line at every width, with the row's own label kept as the link's
aria-label.

## A tree in a list: the whole card is the link, the heart sits on the photo (2026-10-04)

**One look on every surface (2026-11-30).** Hidde, on the app's dark see-through disc that vanished on dark photographs: "the bookmark icons on the thumbs seem to not be placed the right way in the top corner", then, after a no-circle mockup modelled on Airbnb's heart, "the round circle behind it is a good idea we just need to make it consistent". The website's white circle became the one look: a white 32 disc with a soft shadow, a 16 ink bookmark, moss and filled once saved, 8 from the photograph's top and right, a 44 tap target on the phones. The numbers are in data/save-on-photo.json and qa `check_the_save_on_a_photo_is_one_look()` reads iOS, Android and the website against them. Airbnb itself draws its heart without a circle (measured on airbnb.com at 375 wide: a 24 glyph 16 from the corner); we keep the circle because our tiles include photo-less grey ones and pale skies, where a bare white glyph disappears.

**Where the heart goes (Hidde, 2026-11-20: "is het normaal om die bookmark
door het hele platform te zetten ... hoe doet airbnb het", then "ja trek die
ook gelijk, web en app").** Airbnb puts the heart on every card that is a
listing, wherever it appears (search results, the home page's rows, the map
card, "more places nearby", the listing page), and never on a destination,
category, host or review. Ours: every card that is a tree carries the card
save, on web and app, including the small shelf tiles (home and Discover
rows, New from visitors); a city, country, species, park, list, island or
person never does.

Hidde, on a Barcelona card on his phone: "the save and I've seen this one
clutter this page I think there should only be a button towards the tree
detail page - but honestly the app just makes the whole tile clickable. Which
makes more sense."

**Airbnb** (search results), **AllTrails** (trail lists, app and web) and
**our own app** (TreeCard.swift, SaveHeart look .onPhoto) do the same thing:
the whole card opens the item, the only other control is a heart or bookmark
icon in the photograph's top right corner, and a "visited/completed" state is
a badge, never a button in the list. On AllTrails' web list, pointing at a card
lights its pin on the map beside it; clicking opens the trail. Card-design
guidance agrees (uxplanet, uxcel, DTA via search 2026-10-04): one primary
target per card, the whole card clickable, auxiliary actions such as save
kept to a quiet icon.

**And the card itself, chosen from three mockups (Hidde, same day: "versie 3
ziet er goed uit ... verwerk gelijk consistent over alle lijsten").**
AllTrails' "best trails in" lists render each trail as one card: a photo, the
name, one stats line and a short description snippet (browse.sh's AllTrails
skill and Apify's scraper docs, via search 2026-10-04). Ours copies it with one
difference: a tree without a photograph gets no empty frame (variant 2 tried
it and three of Barcelona's first four cards were blank boxes), so the number
becomes a round badge before the name and the heart closes that row. Two lines
of story on screen, the whole story in the HTML for Contract C.

**And a pin opens its tree (Hidde, same day: "trek je gelijk de functie van op
kaart klikken en het boom kaart element consistent ... in de app aardig
gedaan").** The app's TreeMap passes every pin tap to `onSelectTree`, which
pushes the tree page, on the Map tab, a city, a collection and My trees alike.
The website had three other answers: the city page flew the map and slid a copy
of the card into the sheet, /explore opened a popup with two links and a Save
pill, and the account map a popup with one link. All three now open the tree
page, reading the card's own link on the city page so pin and card cannot
disagree. Kept: the register dots' popup (they have no page) and the city dots
on country maps (they open the city). So the web has two tree shapes, as the
app does: the list card (TreeCard) and the small shelf card (home shelves,
"Trees nearby").

**What we do:** TreeCard.astro and /saved's card are one stretched link each,
the heart is a 36px white circle on the photo (44px to hit; at the end of the
name row when there is no photo), and the tick moved off the card: the card
shows a Seen badge once you have ticked the tree on its own page. The "Read
more and get directions" line went, because the whole card now says it. On
the city page a card no longer selects its pin on tap; the pin still does,
and on a desktop hovering a card lights its pin.

## A tree that is at its best now: a soft chip naming the moment (2026-10-04)

Hidde: "ik vind ook de hele at it's best now titel niet nice en de tag lelijk
... is autumn colours or bloom niet veel nicer met licht oranje kleur of licht
roze kleur."

**Airbnb** puts "Guest favourite" as a small white pill, sentence case, on the
photograph's top left. **AllTrails** marks a list photo the same way, and its
difficulty words are coloured text rather than filled blocks. Neither shouts
in capitals on a saturated fill. Material's "assist chip" and Apple's capsule
labels both use a light tint with darker text of the same hue.

**What we do:** the chip names the moment ("In bloom", "Autumn colour", "In
fruit", "Fresh leaves", "Catkins", "Winter shape", "In season" when the kind
is unknown) on a tint of its own colour: pink, orange, amber, green, straw,
grey, each with its text at the dark end of the hue for contrast. On the
photograph's top left when there is one, closing the meta line when there is
not, and in the tree page's season block instead of "AT ITS BEST NOW". The key
is decided on the server and travels as `season_key`; the app draws the same
chip on its card photograph.

## The key under a season graph is a legend (2026-10-09)

Hidde, on the tree page's year graph wearing "In fruit" in its header, a
fruit badge on the peak, and "Flowers" and "Autumn colour" in a plain third
style underneath: "can you please make the tags consistent under the graphs
as well, and only put them there if they are part of the graph."

**What a legend is, everywhere:** the swatches match the marks' own colour and
style so a reader can pair them (Quanthub, "Designing charts: chart legends"),
the entries follow the chart's order, every visual element on the plot is
explained and nothing that is not on it (Emarsys design system, legend
guidelines; PatternFly, charts/legends). Apple's charting guidance adds that a
mark and its label keep one colour across every chart that shows the data.
Apple Weather and Health label marks directly and print no legend entry for a
series that is not drawn.

**What we do:** under the year graph, one chip per badge actually drawn on the
curve (the best-time peak and the striking moments), in the graph's own
left-to-right order, never a kind twice. The chip is the same tinted pill the
header and the cards wear (`seasonChipHtml`), so "In fruit" reads the same in
the header, in the legend and on a card. A moment the species records but the
curve does not mark (a flowering nobody notices) gets no chip. The sentence
under the legend still says what the peak is; the chip names the icon. The
app draws no year graph, so this is web only (its chip is the same one).

## More than one label on a card: one tag row (2026-10-04)

Hidde, on a card wearing a season chip, a heavy "Ticked off" bar and a heart:
"the ticked off is way to heavy ... I don't like the autumn colours tag and
where it's placed when no foto, can you benchmark multiple tags."

**Airbnb** shows ONE small badge top left on a listing photo and the heart top
right, nothing else on the picture. **Adobe Spectrum** (spectrum.adobe.com/page/badge)
gives a card one place for badges, always with a text label, and decides
which wins when several apply. **Our app** already said "Seen".

**What we do:** one tag row, at most two pills of one size and style: the
season chip first, then "Seen" (a light pill with a green tick). On the
photograph's top left, clear of the heart; on the line under the title when
there is no photograph (Google Maps puts "Open now" under a place's name;
Hidde, same day: "don't most competitors put the label behind the title"),
never inside the grey meta line. "Seen" replaces "Ticked off"
everywhere, the tree page's button included, on web and app.

## Asking for somebody to look after a place: the open seat (2026-10-04)

Hidde: "Is het een idee om de ambassadeur regel die we toegevoegd hebben bij
Florence bij elke stad toe te voegen met de vraag Tokio is looking for an
ambassador met een knop."

**Google Maps / Local Guides** (support.google.com/local-guides and Google's
own blog, via search 2026-10-04): the Contribute tab carries "Join Local
Guides" as a single tap; contributing is what earns the level and the badge.
**Reddit** (r/ModSupport's Mod Recruiter, r/NeedAMod, via search 2026-10-04):
a community that wants moderators says so where its members already read, and
takes the application as a PREFILLED message or a short form, then a human
decides. **komoot Pioneers** (komoot.com/pioneers, via search; the site
blocks our fetcher): the status is earned per region by contributing, there is
no application at all. Not fetched this time: whether a komoot region page
shows an empty Pioneer slot; nothing seen says it does.

**What we do:** the byline row with an empty dashed avatar, "Tokyo is looking
for an ambassador", one grey line ("Help us improve this list.")
and one button, "Become the ambassador". One tap like Google's Join, a human
decision after it like Reddit's: the tap writes a request, the editor mail
asks the questions, the badge follows the answer. Same row on the app's city
page. Where we differ from komoot: at our volume nobody earns a region by
upvotes, so the seat has to be offered rather than waited for.

**A second ambassador (2026-10-27).** Hidde: "moeten we het mogelijk maken
dat ook al er een ambassadeur is er alsnog een tweede kan aanmelden". Google's
"Join Local Guides" is offered however many guides a place has, and a Reddit
community recruits more moderators beside the ones it has; only komoot keeps
one Pioneer per region. So the open row stays under a named ambassador, the
same dashed seal and chevron, reading "Become an ambassador" (Hidde chose
the mockup and dropped "too"), and the sheet says "an" for "the". The
automatic invitation (--invite-scan) went only to places nobody holds until
2026-12-18 (Hidde: "cities can have multiple ambassadors so fix that ruling");
since then a reader with three live trees in any place gets the full question.

**Smaller than the person (same day).** Hidde: "the second button should be
smaller than the first one - also to give respect to the current ambassador",
and then "niet groen". Looked at 2026-10-27: **Atlas Obscura** (Major Oak
page) lists contributors with avatars, then a thin rule, then "EDIT THIS
LISTING" with "Make an Edit" and "Add Photos" as plain black 16px text beside
a thin brown line icon, no button. **GitHub** (a repo sidebar) shows
"Contributing" as a grey row with a line icon among the other sidebar rows,
and "+ 669 contributors" as a 12px link under the avatars. Not reachable from
the browser pane that day: Reddit (blocked), iNaturalist (bot check), Airbnb
co-hosts (listing gone). Google Maps' "Suggest an edit" pill is from memory.
Three mockups went to Hidde built on these: an action line under a rule, one
grey line under the name, a small outlined pill.
**What we do:** Atlas Obscura's shape, chosen by Hidde, then shrunk on his
word ("de tekst lijkt nog steeds groter dan de ambassadeur zelf"): a thin rule
under the person, then a 14px grey seal centred under the avatar and
"Become an ambassador" in the 12px grey of the role line, lined up with the
name. No avatar circle, no second line, no chevron, no green. The tap area
stays 44 high. A place with no ambassador keeps the full open-seat row.
Then (same day) Hidde on the live page: the vertical spacing is off and the
icon is not nice, "mss gewoon geen icoon", look for a better example. Looked
at 2026-10-27: **Google Maps** (a place panel, Orto Botanico Florence) puts
"Suggest an edit" under the facts and "Add photos & videos" under the photos,
each a borderless tonal pill, centred, about 32 high, 14px medium text with a
small icon. **Tripadvisor** (a hotel page) asks "Is this your business?" in a
full block with a 20px bold title: too loud for this. **AllTrails** did not
load in the browser pane. Two mockups went to Hidde, neither with an icon:
Google's pill in ink on light grey, and text only with even space either side
of the rule.
**Chosen: text only.** Hidde: the pill "makes it more important than Giulia
herself". So a thin rule, then "Become an ambassador" in the 12px grey of the
role line, under the name column, even space either side of the rule, no icon.
**Changed 2026-10-31: the empty seat.** Hidde asked for the plus sign he
remembered; three mockups (a plus before the text as Google Maps' "+ Add
photos", an empty dashed seat, a plus beside her avatar as GitHub's stack) and
he chose the seat. Slack and Google Docs draw "add someone" as a dashed circle
with a plus. Ours: under the person, a 22px dashed circle with a plus in the
32px avatar column, so the seat stays smaller than the person, then "Become an
ambassador" in the 12px grey of the role line under the name. No rule: the
empty circle says it is the next seat. Web and app.

**Changed 2026-11-03: the seat alone, on the person's row.** Hidde: "become one
is weird text does it even need text?", and the block took too much room above
the trees. Google Docs ends its row of avatars with a dashed "add people"
circle and no words. Ours: a 28px dashed circle with a plus at the end of the
named person's row, 44px to hit, the words only for screen readers and as the
tooltip; once asked the plus turns into a tick. A place with nobody named keeps
its words. Web and app.

## Crediting the person behind a list: a byline, never a sentence (2026-10-03)

**The interaction: a public page names the person who looks after it.** Looked
up because the first ambassador line read "Giulia Torta is the ambassador for
Florence and helps keep this list right" in a moss pill, and Hidde asked: "is
this really how others do it - feels a bit unprofessional or something?"

**Atlas Obscura** (atlasobscura.com/places/major-oak, read in the browser
2026-10-03): under the title, a small-caps label and a name, "ADDED BY Eric
Grundhauser"; at the foot, a "Community Contributors" block with avatars,
"ADDED BY" and "EDITED BY Martin, differentscheme". No sentence anywhere says
what those people do.

**komoot** (a Collection page, fetched 2026-10-03): "Road Cycling Collection by
komoot". A by-line beside the title.

**What we do:** a seal, a small-caps label and the name, under the city intro:
"AMBASSADOR Giulia Torta". The label is `ambassadorLabel` in UIStrings, and it
is a by-construction ("Lista curata da", "Betreut von", "Liste suivie par")
in the languages where the noun would be gendered, so one string serves any
name. A sentence explaining the role is our process told to the reader, which
no reference does. The app already follows this shape (seal and place beside
the name in People and on My trees), so this change is the website's alone.

---

## Recognising a contributor: ambassador, Pioneer, Local Guide (2026-10-02)

Hidde, the day a stranger put nine photographs on two Paris pages within
minutes of installing the app: "email each person that adds trees to become
the cities ambassador - ask them thanks and what do they think of the list can
they add more - maybe we can even give them special tag if they want - share
some responsibility and amplify them."

**komoot Pioneers** (komoot.com/pioneers, fetched 2026-10-02): status is PER
REGION and EARNED: record, upload photos, create Highlights, and "get the most
upvotes in your region, you'll become the Pioneer." Recognition is "the golden
badge" on the profile and on every recommendation they make, plus membership of
"the komoot Pioneers Club" with "invite-only events and insider giveaways." What
they are asked for is exactly what they already do: Highlights with "a good,
descriptive name," "detailed, insightful tips," "beautiful, inspiring photos."

**Google Local Guides** (support.google.com/local-guides/answer/6225851, fetched
2026-10-02): points per contribution (photo 5, review 10, adding a place 15),
ten levels, and "the Local Guides badge shown on a user's contributions
indicates they made enough contributions to reach Level 4." Nobody is written
to; members "review the email preferences on your Local Guides settings page."
Higher levels unlock "early access to Google features and invites to special
events."

**Yelp Elite and TripAdvisor Destination Experts** (from memory, not fetched):
both are per city or per destination forum, both carry a visible tag beside the
name, and both are reached by nomination or invitation after sustained
contributing, which is the closest model to a personal mail.

**What the convention says, in three lines.** The status is tied to a PLACE,
never global. It is a BADGE beside the person's name on their own
contributions, nothing more elaborate. And it is EARNED by the same acts we
already count (trees sent, photographs published), so the rule for who gets it
is arithmetic rather than a favour: komoot's "most upvotes in your region" is,
for us, "most trees or photographs live in this place," and at our volume the
Paris reader already is that person for Paris.

**Where we genuinely differ.** (1) The mail: none of the references write to a
contributor to offer a role; Yelp and TripAdvisor come closest. Ours is a
personal note from Hidde, under hard rule 4 (he sends, a session drafts), and
it is NOT the automatic "your photo is live" mail he switched off the same
hour; the difference is a person writing once versus a system writing every
time. (2) The name: every reference prints the badge beside a public profile,
and this site publishes no person's name (2026-08-11). So the tag can show
INSIDE the app on their own trees and account today, and appears on the public
site only if the person asks for it, which is the question the mail ends with.
(3) The tag is a column on an account, which is personal data under the
accounts rule (2026-08-14) and needs Hidde's explicit yes before it is built.

## A link to one of our pages opens the app when it is installed (2026-10-02)

Hidde: "I have the app but whenever clicking it opens the website but it should
prefer app open if there."

**AllTrails, Google Maps, komoot, Strava** all do the same thing with their
links: a trail, place, route or activity URL shared from anywhere opens the
app when it is installed and the web page when it is not, and the URL is the
same in both cases. This is Apple's Universal Links: the site serves
`/.well-known/apple-app-site-association` naming the app and the paths, the
app carries the `applinks:` associated-domains entitlement, and `onOpenURL`
turns the path into a screen. iOS fetches the file from Apple's CDN when the
app is installed or updated, so a change to the file reaches phones within a
day and immediately on a fresh install.

**What we had**: the file claimed only `/t` (a shared sighting), `/auth` (the
sign-in landing) and `/open` (the "continue in the app" button). Every tree and
city link went to Safari by design. **What we do now**: a catch-all for content
pages under a list of exclusions (indexes, account, legal, feeds, assets), and
`Kit/WebLink.swift` resolves `/<city>`, `/<city>/<tree>`, the question pages,
`/<country>`, `/species/<slug>`, `/collections/<slug>`, `/explore` and the same
under the seven language prefixes. A path the app cannot place opens the app
and goes nowhere; `check_every_site_route_is_claimed_or_excluded()` in qa.py
keeps that rare by refusing a route that is in neither list.

## A sheet over a map that becomes the page at the top (2026-10-02, from Hidde's recording of Polarsteps)

Hidde: "elke keer als een lijst en kaart samenwerken dan kan je hem helemaal
naar boven scrollen en veranderen de iconen van kleur - maak dit alleen na als
je het exact zo na kan maken." He recorded Polarsteps' profile sheet over its
globe; the recording was cut into frames and measured.

**What Polarsteps does, frame by frame.** At the half stop the sheet has
rounded corners and a grab handle and the chrome over the globe is light on
dark (logo, gear). Dragging past half, the sheet rises to the very top of the
screen, status bar included, in about 0.2 s with a small overshoot; the corners
square off and the handle disappears; the logo over the globe is replaced by a
chevron-down in a light grey circle and the gear gets the same circle, so the
top controls flip from light-on-dark to dark-on-light; the status bar flips to
dark text. The way back (a drag down past the top, or the chevron) reverses
all of it in about 0.15 s. **Apple Maps** does the same shape with its search
sheet: at the top it is a page with a square top edge and the map is gone.

**What we do, in BottomSheet.swift and MapWithSheet.swift.** `full` IS the
page: the sheet reaches the top of the screen and paints under the status bar.
A `progress` value, 0 at half and 1 at the page, is computed from the live
height mid-drag and drives everything at once: corner radius 16 to 0, the
handle fading out and a chevron-down in a moss-tinted circle fading in, the
shadow going, the glass background turning solid, and the chrome floating over
the map (search field, chips, gear) fading out and refusing taps past
half-way. The spring stays our 0.28 s. **Where we differ:** our map chrome
does not recolour, it leaves, because at the page there is no map under it to
control; Polarsteps keeps its gear because its gear is for the profile. A
screen that wants a control to survive the page puts it in the sheet's own
header, not in `floating`.

## Finding and following people (2026-10-02, benchmarked after a bug report)

Hidde: "M'n vriendin zegt dat de hele add friends gedeelte vol met bugs zit."
Read before fixing, so the fix lands on the convention rather than on a guess.

**Strava** (support.strava.com, "Following Athletes on Strava", fetched
2026-10-02): the followers and following lists open from the counts on your own
profile ("tap on your following count on the Strava mobile app"); the button on
a person reads Follow and, once followed, "Following", which toggles back;
tapping a name opens that person's profile, and unfollowing happens either from
the profile or from your own following list. **Polarsteps** (polarsteps.com
profile, read 2026-09-02): the same shape, "Volgers / Volgend" counts on the
profile open the lists, "Volg" becomes "Volgend", a row opens the person.
**Instagram** adds "Follow back" on a follower you do not follow yet.

**What ours did wrong, found by reading People.swift:** the set of people you
follow was never loaded, so every row said "Follow" on every open, in search,
in Followers and in your own Following list, and a tap there UNFOLLOWED the
person while the button turned to "Following". Signed out, Follow did nothing
and search said "Nobody by that name yet". You could follow yourself. A refused
write left the button in the wrong state.

**The control itself is a pill in all three references:** filled in the brand
colour while it says Follow (Strava orange, Polarsteps red, Instagram blue),
outlined with the word Following once you do, so the state reads down a list
without reading the word. Ours was a bare word in moss, which read as a label;
it is the pill now, 34 points tall inside the 44-point tap target.

**What ours does now:** the following set loads when the sheet opens and after
every change; Follow, Following and (in the Followers list) Follow back are the
three states; you are not in your own search results; signed out, Follow and
search open the sign-in sheet; a write the account refuses puts the button
back. **Where we still differ, and it is a gap rather than a choice:** a row
does not open the person's profile, because another person's trees are their
own and not public here, so there is nothing to show behind the name yet.

**Finding somebody on the web, and sharing your own profile (2026-10-28, looked
up after Hidde asked "een profiel van iemand vinden op web? of vrienden
toevoegen").** Every reference has the same two doors: search by name, and share
your own profile link; the link lands on the profile and Follow does the rest,
with no friend-request system beside it. Strava (support.strava.com 216928797):
a share icon on your own profile gives "Share my QR code" or "Copy" a link; on
the web it sits top right beside Search and Settings. AllTrails
(support.alltrails.com 360018930812): on desktop "Members" in the menu under
your name searches people; in the app, profile picture, Following, search bar.
Polarsteps (support.polarsteps.com 24268053797010): search by name in the
search tab, the share button beside Follow. komoot (komoot.com/help/privacy):
findable by name by default, with an opt-out; link and QR exist for tours, not
profiles. **What ours lacks** (2026-10-28): the web has no search and no share,
its follower counts do not open lists, the app's "Invite a friend" shares the
App Store link so the friend still has to search a name, and /profile is
excluded in apple-app-site-association so a profile link never opens the app.
Proposal shown to Hidde as a page; not built until his yes.

**The empty Find people screen (2026-11-03, benchmarked after Hidde: "een mega groot leeg wit vlak over het hele scherm voelt onlogisch").** Ours opens a full-height sheet with Done, the "Share your profile" row, white to the foot, and the search field at the bottom. No reference leaves that state blank. Strava (support.strava.com 216917377): You, then the magnifying glass, opens a page where you "search by name and browse through suggested connections and friends from your phone's contacts". AllTrails (support.alltrails.com 360018930812): Profile, then Following, then a search bar on that page; a third-party guide describes a suggested-people card, not confirmed in AllTrails' own help. komoot (komoot.com/help/privacy): a friends search people can opt out of, plus Facebook to see who is already there. Instagram's search, from memory and not re-read: recent searches and suggestions under the field. **The shared shape:** a pushed page with the field at the top, never a blank sheet, and the space under an empty field filled with suggested people. Contacts and Facebook are new personal data (hard list 1), so they are not ours to copy. Proposal: a pushed page reached from My trees, the field on top, the share row, then "Suggested": ambassadors and public profiles who photographed trees in the places you saved or collected. Built 2026-11-04 on his yes ("i like all your proposals please build"): Route.findPeople and Kit/SuggestedPeople.swift in the app, the same Suggested list in the web sheet (lib/people-js.ts), photographers through supabase/suggested-people.sql. **The two counts followed the same day** (Hidde, 2026-11-04: "build this"): Followers and Following are pushed pages with Back in the app (Route.followList), as Strava and Polarsteps open them from the counts; the web keeps all three in its one sheet, which is already one shape. **Refreshing Suggested** (Hidde, 2026-11-04: "dat doen ze toch ook bij insta?"): Instagram's suggestions drop a person once you follow them so the next one moves up, and iOS lists reload with pull to refresh (Apple HIG, "Refresh content controls"). Ours do both: a followed person leaves Suggested on its next load (the row keeps "Following" until then), Find people in the app pulls to refresh, the web sheet reloads every time it opens. No shuffle: the list is a ranking, and with this few public photographers a new order would show nobody new. Contact matching stays out (hard list 1, and with few accounts it would find almost nobody). **Suggested keeps going** (Hidde, 2026-11-25: "dat doorloopt en nieuwe mensen laadt als je naar beneden gaat", then "Ja, bouw het"; Instagram's suggested people load more as you scroll, from memory, not re-read): under the first rows, the public profiles who photographed the most trees anywhere follow, 20 at a time while the foot of the list is in view, "Photographed 12 trees" under the name, never somebody shown, followed or blocked; the list stops after the last one (297 public photographers that day). supabase/suggested-more.sql, People.swift and People.kt `loadMore`, people-js.ts.

---

## Searching a species by its scientific name (2026-10-03, a reader's request)

A feature request: "also service Latin names". Hidde: "which makes a lot of
sense". Our search answered to common names only, so somebody who knows a tree
as Quercus robur found nothing, and the species page never printed the name.

**iNaturalist** (taxon pages and the v1 `taxa/autocomplete` endpoint, read
through search summaries and the forum because the domain is blocked by this
sandbox's egress proxy; forum.inaturalist.org "Common Name and Scientific
Name", pyinaturalist's documentation of `matched_term`): the autocomplete
matches a taxon on its scientific name AND its common names, and the response
carries `matched_term`, the name that actually matched, so a row can show why
it answered. The taxon page puts the common name on top and the scientific
name in italics beneath it; a setting can swap the order, and the default is
common first. Common names of plants are lower case there; ours are title
case by hard rule 9 and that is a style, not an interaction.

**Pl@ntNet** (App Store listing, 3.23 release notes): the species search is
by scientific or common name with fuzzy matching, and a result shows both.
**PictureThis** gives the botanical name beside the common name on every
result; whether its text search takes the Latin could not be confirmed from
outside, so it is not leaned on.

**What ours does now, on both surfaces in the same change:** a species row in
search answers to the start of the common name or the start of any word in
the scientific name ("quercus" and "robur" both find Pedunculate Oak); the row
prints the Latin in italics under the common name, which is the matched-term
idea without a field for it; the species page prints the Latin in italics
under the H1 and names it in the first sentence; the species index card, the
app's species filter and the chooser for naming your own tree all take the
Latin too. The name travels as data (`l` on the search index row,
`scientific` on the browse.json facet, which had been sent since 2026-08-19
and never decoded); `check_species_answer_to_their_latin_name()` in
scripts/qa.py guards it.

---

## Searching a species by any of its names (2026-10-31)

Hidde: "when adding a tree I often dont know the english name - some people
might even prefer latin names can we make the specie database smarter and
easier to search through on every occasion in the app possible".

**Reference: iNaturalist's taxon autocomplete** (the entry above): it answers
to the scientific name and to every common name it holds in every language,
and returns `matched_term` so a row can say which name matched. **Pl@ntNet**
matches scientific or common names fuzzily. So three things, all theirs:
every name answers, a near miss still finds, and the row shows the name that
matched when it is not the one on top ("Zomereik · Quercus robur" under
Pedunculate Oak).

**What ours does, both surfaces:** data/species-names.json (scripts/
species_names.py: our own translations first, then Wikidata's labels and
taxon common names, CC0) holds every name per species in our seven languages
plus English synonyms. The app reads it as `names` on /api/species.json and
matches in one place, Kit/SpeciesSearch.swift: start of any word, accents
off, one letter off from five letters up; the map's species filter, the
chooser for naming your own tree, map search and the species index all use
it. The website reads `a` on the search index's species rows (search-form.ts),
start of any word. The name we PRINT is still ours (hard rule 9); the others
only answer.

**The chooser also offers what we do not map:** species met in our leads and
genera, under "Not on the map yet", so "haagbeuk" offers European Hornbeam
(Carpinus betulus) and "eik" offers Oak (Quercus sp.), the publish-and-ask
answer, instead of a name typed by hand. "Use what I typed" stays, at the
foot, while no row carries exactly that name.

Not done: showing names in the reader's own language (the app has no
localisation yet) and iNaturalist's "scientific name first" setting (the
Latin is under every row instead). `check_species_answer_to_every_name()`.

---

## A feed of visitors' photographs: whole photographs, masonry, endless (2026-11-18, looked up)

Hidde: "a see all button from new from visitors that leads to a page that has infinite scroll on it would be nice please benchmark web design first". **Unsplash** (unsplash.com/t/nature, opened in the browser that day): a masonry of whole photographs, each at its own shape, columns of equal width, more loading as you scroll, the photographer on the tile. **Pinterest** (from memory): the same masonry, pins placed left to right into the shortest column, a title and the creator under each. iNaturalist's observation grid answered with a bot check and was not read.

**What we do:** /visitors, reached by "See all >" on the home row's heading (the 2026-10-04 entry below). The row's own card (photo, tree, city, the visitor's name) in a masonry of 5 to 2 columns by width, each photograph whole rather than the row's 4:3 crop, newest first, 24 more as the end comes near, and one line when there is nothing more. Endless because the items are endless and similar (the 2026-10-10 amendment below).

**In the apps (2026-11-18, Hidde: "bouw in nieuw gesprek beide"):** the same page behind "See all >" on Discover's row, iOS Screens/VisitorPhotos.swift and its Android twin ui/VisitorPhotos.kt. Two columns, each tile the app row's own card (the photograph whole, with the city tag on it, and the visitor's line under it), so the tree's name stays on the tree page as it does in the row.

## Discover: infinite scroll or more shelves? (2026-10-04)

Hidde asked whether Discover should become an infinite scroll, with rows like tree islands, tallest trees and the best of the US. These are the references as remembered that day, not re-read. **True infinite scroll is used only for feeds of endless, similar items:** Instagram Explore, Pinterest, TikTok, Airbnb's results grid. **Catalogue browse screens are long but they END:** AllTrails Explore (near you, popular, lists, by activity, about ten shelves), komoot Discover (highlights and collections near you), the App Store's Apps tab (about twenty shelves), Netflix (forty-odd rows, each one a deliberate pick, personalised by row order rather than by endless loading), Spotify Home (shelves, near-personal ones first).

**What we take:** more shelves, not infinite scroll. Personal shelves first (near you, your country), then editorial ones (collections, which the feed already sends as `collections`), then the indexes (countries, species), and the "map is still growing" card stays as the deliberate end. Every shelf follows the existing face rule: no shelf without photographs.

**Amended 2026-10-10 (Hidde: "more trees near you at the end is perfect").** The curated shelves still end, and the stream after them is exactly the case this entry allowed: endless SIMILAR items, every photographed tree nearest first, the Instagram and Pinterest pattern. The growing card now sits just above that stream rather than closing the page.

## A list card on a phone (2026-10-04)

Reference: AllTrails' and Airbnb's phone result lists, and the ordered-list convention for numbered rows. On a touch screen a card has no hover fill and no underlined title (iOS keeps :hover on the last thing touched, which is what painted Barcelona's first card cream). Every line of text hangs from one left edge, so with a number badge the meta, story and credit indent to the title, not to the badge. The photo credit closes the card instead of sitting between the photograph and its name.

## The account filters on the map, signed out (2026-10-07)

Hidde: "in the map if I press favourites or mytrees as a filter it should force people to login. Can you check whether there are more paths where users should be nudged to login to use these account functionalities but the app doesn't. We are losing opportunities here."

**Reference: Google Maps** (CONVENTIONS.md 2026-09-24, above): the gate is at the entrance, and acting on an account feature signed out opens the Google account sheet, after which the act goes through. **AllTrails** (from memory): tapping Favorites or a saved-list filter signed out opens sign-up, and the list you asked for is there after it. Both: the gate is decided by the account, never by a stale token on the device, and the act you came for finishes after the sign-in.

What ours does now: both chips already asked for sign-in since 2026-08-29 on both surfaces; what they lacked was the two halves above. They now decide with the server (`atCollection.gate` on the web; the app's `isSignedIn` is refreshed against the server on every launch) and the chip you pressed switches on after the sign-in (the nudge's continuation in the app, the `filter` intent on the web). The same door now carries the vote, the report, the pin report and the photo button on the web, which had each kept their own; `check_every_gate_asks_the_server()` in qa.py refuses a script that opens sign-in without going through it.

## Signing in on the way to a request, then finishing it, with the address shown (2026-10-07)

Hidde, the fourth time: "When I am logged out I apply for ambassador - it should fire a login screen and after that confirm ambassadorship so that we know the email address of that person and we can contact them."

**Reference: Google Maps "Join Local Guides"** (CONVENTIONS.md 2026-10-04, above): the join sheet shows the Google account it will join with, and a signed-out tap goes through sign-in and lands back on the sheet. **Apple's purchase sheet** (from memory): confirms with the Apple ID shown, after Face ID, never before. **Stripe Checkout** (from memory): the email you pay with sits at the top of the confirm step. The pattern is one thing: at the moment somebody commits, the screen names the account that is committing, and a sign-in on the way there returns to that step rather than to the page.

What ours does now, both surfaces: a signed-out tap opens sign-in with the intent kept (web: `ancienttrees_pending` of kind `ambassador` with the city; app: the sheet's dismissal), and signing in reopens the confirm step. The confirm step and the receipt print "We'll write to <address>", the address being the server's answer to who the session is (`atCollection.who()` on the web, `account.email` in the app). Nothing is written until Send request. The smoke test refuses a signed-out ambassador tap that keeps no intent.

## Telling an ambassador their list changed (2026-10-06)

Hidde: "once an ambassador is defined and that city has a new tree approved an automated message goes to that ambassador just for heads up."

**Reference: GitHub code owners** (from memory; docs.github.com is blocked from the sandbox, re-fetch when a session can): when a pull request changes files somebody is listed as owning, that person is automatically requested for review and notified, once per pull request, never once per line. Ownership of a part means being told when that part changes, and the unit of the notice is the change, not the item. **Google Local Guides** (fetched 2026-10-02, above) writes to nobody about changes at places they contributed to; members set email preferences themselves. **Wikipedia watchlists** (from memory) mail once per page per visit, not once per edit, which is the same batching.

What ours does: `scripts/ambassador.py --heads-up --send` on every knock sends one mail per ambassador listing every tree that went live on their place since the last mail, only trees whose page is already in the feed, nothing for the trees that were there when they said yes (a baseline is seeded, mailed to nobody). Reply is the way to answer and the way to stop; the mail says so in one line. Signed Ancient Trees, never Hidde (hard rule 4).

## Asking to become an ambassador: confirm, then a receipt (2026-10-05)

Reference: Google Maps "Join Local Guides" opens a sheet that says what the role is and asks for a yes, then shows that you are in; iOS apps confirm a request with a standard alert and answer it with a second one. Nobody swaps a grey line in place, which is what ours did ("Thanks, we'll be in touch." under an underlined title, Hidde 2026-10-05: "ik zou eerder een pop up verwachten"). Web: tapping the open seat opens a dialog (what the role is, Send request / Not now), and the same dialog turns into "Request sent". App: the same two steps as two alerts. Nothing is written until Send request.

## No numbers on the tree list (2026-10-05)

Hidde: "zijn die nummers echt nodig? mss subtieler?" AllTrails, Google Maps and Airbnb number no result list, the pins on our map carry no numbers, and the app's card never had one, so the number pointed at nothing and took the title's width. Removed; the hanging indent of the same morning goes with it, because there is no marker left to hang from. The selected card on the desktop split wears a moss border rather than a bar inside its rounded corner.

## The desktop bar when signed out: "Log in" in words (2026-10-06, looked up)

**Asked because** Hidde found no "log in" anywhere on the desktop site, and applied to be an ambassador three times while signed in without knowing it: the bar showed the same avatar either way, and its menu read Saved trees and Your account in both states.

**What they do, seen in the browser the same day, signed out:**

| Product | Desktop bar, signed out | Signed in |
|---|---|---|
| AllTrails | text link "Log in" at the far right, beside "Get the app" | avatar with menu |
| komoot | a filled button "Login or Signup" beside "App" | avatar with menu |
| Airbnb | avatar plus menu icon; the menu opens on "Log in / Sign up" | the same icon, the menu shows your things |

**What we do:** the AllTrails and komoot shape. Signed out the bar shows a "Sign in" pill (ui-strings `signIn`, in every language) that opens the sign-in sheet in place; signed in it shows the avatar menu as before. One CSS swap on html[data-signed-in], set by the inline painter before first paint. The phone sheet already had its own "Sign in" pill at the foot and is unchanged.

## The browse / Discover screen, benchmarked (2026-10-06)

**Looked up:** the current App Store screenshots (versions 2026-09-14 to 10-05) of AllTrails, komoot, Polarsteps, Airbnb, Apple Maps, Atlas Obscura, Netflix, Spotify, Pinterest, Strava, Merlin, Seek, PictureThis, Google Maps, GetYourGuide, Headout and the App Store Today tab, plus komoot's newsroom (Discover feed, 2025 redesign), Polarsteps' Explore help page, Google's Maps Explore post, and the SIGIR 2026 carousel eye-tracking study (Kang, de Rijke, Oosterhuis; via uxtigers.com, 2026-07-24). Prompted by Hidde: "im not so happy with the browse page how it turned out - it needs to be inspiring".

**What the three closest apps do above the fold:** none of them uses shelves. AllTrails Explore is a search pill, three THEME chips ("Nearby", "Wildflowers", "Among the trees"), then ONE full-width 4:3 photo card with a stats line (`4.6 · Hard · 2.6 mi · Est. 52m`), vertical list only. Merlin Explore puts here-and-now in the headline ("215 likely today near Lansing, NY") and a 12-month likelihood strip on every row. Atlas Obscura is a map with one card carrying one hook sentence and counts ("165 Been Here · 3677 Want to Go"). Apple Maps Local Lists is one tall editorial card: kicker, title, "20 Places · Updated 1 hour ago", a paragraph saying what the list measures. App Store Today: one tall story card per beat, kicker plus title, the next card peeking, scroll through DAYS. Headout and GetYourGuide number their rankings ("1 2 3" over the photo). Netflix, Spotify and Airbnb anchor on a chip row and run shelves under it; Pinterest is a headingless two-column masonry.

**Why uniform shelves read as a database (the study):** readers scan carousels in an L, judge each row by its FIRST thumbnail, read the heading first in 2 to 15 percent of cases, swipe almost only in the row that wins, and see the first off-screen item a third of the time. A page of same-size shelves under generic headings is, to the eye, one repeated thumbnail with words nobody reads. That is exactly what Discover was on this date: ten sections of one shape.

**What we take:** (1) here-and-now in the headline, place and date and a count, Merlin's move, because our season data is the thing nobody else has; (2) one full-width photographed item per beat with a kicker, a title and one hook sentence, vertical only, kinds alternating (a tree, a walk, a day trip, a numbered collection, a city), AllTrails' card and the App Store's rhythm; (3) a month strip on a tree card where it has a best_time; (4) honest counts on the card ("10 trees · 6 countries · you have stood at 2"), never invented social proof; (5) three to five THEME chips at the top ("Near me", "In colour now", "Walks", "Day trips"), never data types ("Species", "Countries"). The three directions drawn for Hidde live at https://claude.ai/artifact/313WKZqbMxFFqHZw8HqVm2 (A here-and-now, B one story per beat, C pictures first); the direction chosen is recorded in DECISIONS.md when he chooses.

## Hidde's app walk of 2026-10-08, the conventions behind each change

- **A place line under a name is a breadcrumb, broad to narrow** (AllTrails' trail page: "Netherlands > Utrecht > ..."; Tripadvisor; Wikipedia's location line). Country · City · District on the tree page, web and app. Only what opens a page is underlined; the district has no page and is plain grey text.
- **Your own contribution is simply yours until it is upgraded, and only the upgrade is announced** (iNaturalist: an observation carries no pending banner, and Research Grade is the one status it tells you about). "Being checked", "Sent to us" and "Not this time" are gone from both surfaces; "Your tree" until it makes the map, then "Official" (Hidde, 2026-10-09: "on the map" was wrong, your own trees are on the map too). **Half reversed 2026-12-14**: the wait is shown as "Pending" (see "The word for your own tree once we accept it").
- **A role you can apply for is explained in a sheet before the yes** (Google Maps' Local Guides join sheet: what you will do, one line each, one button). The ambassador seat opens that sheet in the app and the same three lines in the website's dialog.
- **A browse screen opens on what is near you** (AllTrails Explore: "Trails near you" first; Google Maps' Explore: what is around the map's centre), with your saved things as a row near the top (Netflix "My List", Spotify "Your library"); empty, the row explains the heart, the way Airbnb's wishlist does.
- **A destructive action is red** (Apple HIG, Buttons: "destructive" role; iOS Settings, Strava and AllTrails all draw Delete account in red). Kept as it is.
- **An info row under a place: brand-coloured glyph in a fixed column, text at reading size** (Google Maps and Apple Maps place pages). The access and transport lines on the app's tree page were grey footnote text.
- **A location button that has never been allowed asks** (Apple Maps' own button raises the system dialog on the first tap); only a refused permission sends you to Settings.

## The word for your own tree once we accept it (2026-10-09, looked up)

Asked because "On the map" (your own trees are on the map too) and "Official" both read wrong to Hidde. What the references show the contributor:

| Product | While it waits | Once accepted |
|---|---|---|
| Google Maps (your Edits and added places) | Pending | **Approved** (older builds: Accepted); else Not applied |
| iNaturalist (an observation) | Needs ID | **Research Grade**, a domain term for "the community confirmed it" |
| AllTrails (a suggested trail) | moderation, no label | no label: it simply becomes searchable for everyone |
| Atlas Obscura (a submitted place) | pending | published after editorial review |

We take Google Maps' word, **Approved**, and keep the 2026-10-08 ruling that nothing is shown while it waits (the iNaturalist half). **Replaced 2026-12-14** (Hidde: "blijkbaar moeten we mensen wel vertellen dat de boom beoordeeld wordt", after the Perth ambassador wrote that the tree she added "seems to have disappeared"): the wait is shown too, Google Maps' **Pending**, to the owner only, on the tile in their grid (top-left, where First find will stand), on their own tree's page as the yellow pending card, and in one line on the sheet after Save: "If it's worth a detour, we'll put it on the map for everyone. It stays in your trees either way." (his pick of three). A no is still never said: once the reader judge has looked (held or declined) the tile loses its label, and the tree's own page says where it is in grey, "Only in your trees", with "It stays here for you. If others add it too, it can still go on the map." (Hidde, same evening, "Ja, bouw het"; Google Maps closes with "Not approved", we name the place instead of the verdict). `awaitsLook` in Sightings.swift and MyTrees.kt; web my-trees-js.ts and /t. Sources: support.google.com/maps/answer/7055486, help.inaturalist.org/support/solutions/articles/151000169936, support.alltrails.com/hc/en-us/articles/360053460631.

## Your collection as a grid (2026-10-09)

Hidde: "the cards are not like instagram - like 9 trees in rows of 3 i think that would be better please benchmark".

**Instagram:** the profile is three columns of tiles a hairline apart, and since January 2025 the tiles are 3:4 portrait rather than square; the feed keeps each post's own ratio, only the grid crops. No text on a tile. (kapwing.com/resources/instagrams-new-grid-layout-size-and-dimensions-2025, planoly.com/blog/guide-to-instagrams-new-vertical-grid)
**iNaturalist:** the Me screen offers Grid, List and Map; Grid is the photo-first view of your own observations, List the information-first one. (help.inaturalist.org, "iNaturalist iPhone App - The Me Screen")
**AllTrails and Airbnb:** saved lists, the things you have NOT done yet, stay as cards with a name and the facts, because you are choosing between them.

**What we do:** Collected is a 3-column grid of 3:4 tiles, edge to edge, no names (the name is on the tree's page); a tree you added carries its one label ("Your tree", "Approved"), because that is what the photograph cannot say. Want to visit was to keep its cards, because it is a plan; Hidde chose the same grid for it the same day ("maak van want to visit maar hetzelfde raster"), so both lanes are one shape. Read 2026-10-09.

**Text on a tile: none (Hidde, 2026-10-09: "doe maar de insta versie").** Tried the same day behind a flag: the city in small white type on a dark fade, Polarsteps' trip covers. He chose Instagram's bare grid; the place is on the tree's page.

**And then a city on every tile, as a small white pill (Hidde, 2026-10-09: "de your tree tags slaan eigenlijk nergens meer op gebruik die tags toch maar om aan te geven welke stad").** The pill that said "Your tree" now says where the tree stands; the country chips above lost their icons on the app to match the web, where they never had any.


## Corners: square in an edge-to-edge grid, rounded on a floating card (2026-10-10)

**Looked up:** Apple Photos (iOS 18) and Instagram's profile, from memory on the day, not re-read; Hidde asked whether square tiles beside rounded cards on one page is benchmarked. Photos puts both on one scroll: the library grid at the top is square and touches the screen edges, the collections below are rounded cards inside a margin. Instagram's profile does the same: square grid, rounded everything floating above it. The App Store and Airbnb only float cards, so everything there is rounded.

**What we take:** a grid that runs edge to edge, tiles a hairline apart, has square corners (rounding at 2 points apart leaves notches at every join); anything inside the page margins is rounded. On Discover: tree, island, record, list and stream tiles square and edge to edge; the season hero, place cards, walk cards, the growing card, species pills and tags rounded. A tile grid drawn WITH a margin and square corners breaks the rule, which is what the D3 mockup did and the app corrected.

**Corrected the same evening (Hidde, 2026-10-10: "het maakt sense dat de vierkante thumbs op mytrees naar de zijkant gaan maar het klopt weer niet op de discover pagina").** The rule above was taken from memory and it missed what decides it: WHICH KIND OF PAGE. Edge to edge with square tiles belongs to a page that IS a grid, your own collection: Instagram's profile and Explore, the library in Apple Photos, our My trees. A page made of SHELVES keeps one left edge and rounds everything that floats in it: the App Store, Airbnb, AllTrails' Explore, and the collections Photos puts under its grid. Apple Photos mixes the two only as one grid at the top and cards below, never alternating. Discover alternated, so its left edge jumped in and out down the page. Discover's grids now sit inside the 16 point margin, 8 apart, corners 12; My trees keeps its edge-to-edge square grid. `EDGE` in scripts/appfit.py refuses a photograph against the screen edge on a page of shelves (`SHELF_PAGES`), the app's version of the website's BAND check (one left edge per page).

## Every row on Discover slides (2026-10-10)

Hidde, after the grids moved inside the margin: "i expect to be able to slide all section in the discover tab - its weird that some do and other not". **Looked up, from memory of the products, not re-read:** the App Store's Apps and Games tabs, Google Play, Spotify Home, Netflix and AllTrails' Explore make every row of a discovery page a horizontal shelf. Each starts at the page margin, lets the next card peek in at the right edge (the peek is how a reader knows the row moves), snaps a card to the margin when it settles, and puts the rest behind See all. Mixing shelves that slide with grids that do not is what read as broken.

**What we take:** on Discover every section is one shelf (`shelf()` in Screens/Home.swift): tiles 120 points wide in a 3:4 frame with 12 between them, so three tiles and the edge of a fourth show on every phone from the SE up; cities, countries and walks on the same shelf and snap; species pills in one sliding row; the last row, More trees near you, is a shelf of twenty with See all opening the map. A row with only three things (the three records) fits without moving, as an App Store shelf with three apps does. Grids stay on My trees, the page that IS a collection.

## One sheet for every overlay (2026-10-10)

Hidde: "get your act together in designing al these overlays - please take a look at all of them and start making a consistent design ... make it a component or something", after the ambassador overlay. The audit that day counted 27 small overlays in the app and 13 on the website, built from four green buttons, three reds, three backdrops, five top paddings, fixed heights that cut buttons off on a small phone, and system alerts that read as a different app.

**Reference: our own sign-in sheet**, the one overlay measured against AllTrails' (the entry above, "The shape of a sign-in sheet"): a sheet off the bottom with top corners only, the handle 12 down, a small grey circle with a cross in the corner, centred, 24 at the sides, a 56 tile, a headline near 26 to 28, buttons 48 tall with round ends. **Apple's sheets** (share sheet, action sheets) size to their content, which is why no sheet here has a fixed height. **iNaturalist's Observe** offers the camera, the photo library and a record with no media side by side, which is the collect sheet's three buttons (camera, your photos, without a photograph).

**What we do:** one component per surface, Kit/BrandSheet.swift and components/Sheet.astro, the same order (tile, title, one or two sentences, optional check-mark rows, buttons, fine print) and four kinds of button: green for the one thing we hope you do (at most one), grey for the other choices, red for removing something, quiet text for the polite way out. A question is the sheet; news (saved, sent, failed) is the snackbar; full screens (camera, photo viewer, map pin, forms) stay full screens. The provider sign-in buttons keep the providers' colours. Above 600px the website's sheet is a centred card of 384px, which is what AllTrails' desktop dialogs are. `scripts/sheetcheck.py` (pre-push) refuses an alert, a pop-up menu, or a sheet or dialog that is neither the component nor on data/sheet-allow.json with its reason. The board Hidde approved is "One sheet for every overlay" on the design canvas.

**Widened 2026-10-12 (Hidde: "yes"):** one button shape in the app, the sheet's pill. `BrandButtonStyle` draws through `SheetButtonStyle`, so a page's main button (Take me there, Collect this tree, Save tree) and a sheet's buttons cannot drift apart again; it was a 54 point rounded rectangle beside 48 point capsules. The add-a-tree steps that answer or ask one thing (you found it, thank you, is this the one) use the sheet's layout: tile, centred title, pills, height fitted to the content. The list of candidates and the map pin stay full height, because a list and a map are full screens.

## Settings, the same screen on the app and the website (2026-10-10)

Hidde: "make that settings things more consistent with the app thing", then "some ux things have different conventions for web app use those".

**Reference: iOS Settings itself.** Your Apple Account card at the top opens your name and picture; then grouped rows, each an icon, a label and a value or an arrow; destructive actions last. Every iPhone owner reads it without thinking, and Strava and AllTrails settle on the same order. **Ours, on both surfaces:** your card (name, email address, ambassador badge) opening name and picture; Preferences (Distances, Directions); Help (Send feedback, then Rate the app in the app, Support on the website); About (Privacy, Terms, Sources); Sign out; Delete account; the version under it in the app. "Know a tree we are missing?" left Settings: adding a tree is the camera in the tab bar and "Suggest a tree" in the website's menu.

**Where the web's own convention wins:** a choice is a native select drawn as the row's value (Google's and Airbnb's account settings), not an iOS menu; editing your name and picture is a sheet over the page (X's and Instagram's web Edit profile), not inline fields; Directions shows only on an iPhone, the one place the site hands a route to an app; no Rate the app. Sign out and Delete account ask in the one sheet on both.


---

## Where the search field lives

**Reference: Baymard's ecommerce benchmark, the gov.scot design system, AllTrails and Google Maps.** Search is reachable from EVERY page, never only the homepage: on a desktop as a visible field in the header, on a phone as an icon in the header (or inside the menu) that opens the field. A visitor turns to search after browsing fails, and by then they are not on the homepage. Section-scoped search ("search species") is for large sites with distinct sections and is not us; one search over cities, species and trees is the convention.

Ours, as of 2026-10-12: the field exists on the homepage and /explore only (search-form.ts). Asked by Hidde the same day ("volgens mij heeft AllTrails hem in het menu en is hij er altijd").

**One field per page, looked at 2026-11-22** (Hidde: "is het niet raar dat we die zoekfunctie weghalen uit de menubar"), desktop, in a browser: **AllTrails** home has no field in the header, only the big hero field ("Search by city, park, or trail name"), and none appears in the header after scrolling; a country page (/netherlands) and the map (/explore) carry the field in the header, and the map's left panel ("Explore trails") has NO field of its own: the header field is the map's search. **Booking.com** home: the hero search only, the header has none. **komoot** /discover: the field in the page ("Where?"), none in the header. Nobody shows two search fields on one page. Ours (style.css, `body:has(form.hero-search) .bar-find`): the header field hides on a page with its own; home matches AllTrails, /explore does not (our field sits in the panel, AllTrails keeps it in the header).

## People in the one search field (2026-11-30, from memory, not re-read)

Hidde: "is het ook conventioneel om het opzoeken van andere profielen onderdeel te maken van de totale zoekbalk", then "kun je niet uit je geheugen werken". **Social apps search everything in one field**: Instagram and TikTok type once and split the answer into tabs (Top, Accounts, Places, Tags); Spotify and the App Store give one list in sections, a top hit first and a row of artists or people under it. **Map and outdoor apps keep people apart**: AllTrails' big field finds trails and places, people sit under Following or "Members" (support.alltrails.com 360018930812, read 2026-10-28); Strava's people search hangs off your own profile; Google Maps and komoot search places only. Polarsteps' search tab finds people, because following trips is its core. **Ours, built on his yes ("Ja, bouw het")**: Spotify's sections, kept as quiet as the trees: people only from three letters (he asked "waarom niet na 3", for Ana and Tom; trees keep four because their names are full of "the", "old" and "oak"), only where a word of the name begins, at most two, under everything of ours with the head People, and only for a signed-in reader (names are signed-in only). The app's lanes gain People, the Instagram tab, signed in only. A person is never a recent search. Find people keeps the full list. Web site/src/lib/search-form.ts, iOS Screens/MapSearch.swift, Android ui/MapSearch.kt, all through search_public_people (supabase/search-public-people.sql), public profiles only.

Sources, read 2026-10-12 (AllTrails' own pages refuse an automated browser):
- https://baymard.com/mcommerce-usability/benchmark/mobile-page-types/search-field/1522-gap
- https://designsystem.gov.scot/patterns/site-header
- https://www.searchenginejournal.com/on-site-search-best-practices/454465/

## Asking for analytics cookies (2026-10-12)

- **Reference:** AllTrails and komoot to European visitors; the EDPB cookie-banner taskforce report (2023) and the Dutch AP's guidance.
- **What they do:** a bar at the foot of the page, not a wall; Accept and Decline side by side with the same size and weight; nothing loads before Accept; a "Cookies" link in the footer reopens the choice at any time.
- **Ours:** components/ConsentBar.astro. A bar rather than Sheet.astro because a consent question may not block the page it asks about. Google's basic consent mode: gtag.js is not fetched until Accept. Ignoring the bar counts as no. The answer lives in `at_consent`, a device store (data/cross-device.json), because consent is per browser.

---

- **The WORDING, fetched from the live sites on 2026-10-12** after Hidde called the first version horrible ("how did you make that up can you just benchmark what other platforms say"). Nobody asks a question and nobody names Google: a plain title, one statement, a policy link, two buttons.
  - Airbnb: "Help us improve your experience" / "We use cookies and other technologies to personalize content, measure ads... You can update your preferences any time." Buttons: Accept all, Only necessary, Manage preferences.
  - Strava: "This website uses cookies" / "We use essential cookies to make our website work. We also set additional cookies... for analytics... These additional cookies will be set only if you click 'Accept All'." Buttons: Reject Non-Essential, Customize, Accept All.
  - komoot: "We value your privacy" / "We use cookies that are essential... With your consent, we... will also use tracking technologies..." Buttons: Accept all cookies, Customize preferences, Refuse.
  - AllTrails: no bar on first load from NL; "Manage Cookies" in the footer legal strip.
  - Ours, on Hidde's "please just keep it short as this": only "This website uses cookies" and the Privacy link. Buttons: Accept all, Only necessary. Translations use each language's standard banner wording (Alles accepteren / Alleen noodzakelijke, Alle akzeptieren / Nur notwendige, Tout accepter / Tout refuser).
- **The SHAPE, 2026-10-13**, after Hidde said the full-width cream bar with two grey pills "looks like nothing i see on other website": the Cookiebot / OneTrust / Google look. Desktop: a white card about 360 px wide in the bottom-left corner, the line above, the two buttons below at the same size, Accept all filled in the brand green, Only necessary outlined. Phone: the same card across the foot with rounded top corners.

## Deleting your own photograph (2026-10-12, looked up)

**Reference: Google Maps.** Your contributions, Photos, the photo's More button, "Delete this photo"; deleting removes it from Maps and Search, never from the phone's own gallery. https://support.google.com/maps/answer/2622947 **Apple Photos** puts a bin in the full-screen viewer and confirms once with a destructive sheet.

Ours: on the website each of your photographs in the "Your photograph" row carries a round More button (Phosphor dots-three) that opens the one sheet: "Delete this photo?", a red "Delete photo", Cancel. In the app the full-screen viewer of your own photograph carries a bin in its top bar and the same sheet (PhotoViewer `onDelete`). File first, row second, as SightingSync.remove. The tick stays: a deleted photo is not an undone visit, as on Google Maps. Where we differ: a photograph already published on the tree's page stays there (terms, 2026-10-04), and the sheet says so in one line. A tree only you have keeps "Remove this tree", because its photograph is the tree.

## A portrait photograph as the lead on a wide screen (2026-10-13, benchmarked)

Hidde, on the Munch-eika's desktop page: "portrait trees really come out bad on desktop". Looked at at 1440 px on 2026-10-13. **Unsplash** shows a portrait photo whole, capped at the window's height, centred. **Wikipedia** puts the picture beside the text at its own shape. **Atlas Obscura** lays every photo at one height (400 px, `object-fit: contain`, measured) in a row, which works because a place has eight or more. **Airbnb** crops everything into a fixed grid, and its own teardown names half-size vertical photos as a fault. AllTrails was behind a device check.

Ours (option A of three mockups, his pick): on a desktop a lead photo narrower than 5:4 stands on the left at its own shape, sticky, its column width computed from the stored size (`--td-ar`) so the credit line cannot widen it; the name, facts, buttons and map sit to its right, then the page in its usual order. Landscape keeps the 16:7 strip. Rejected: the equal-height row (a tree has one to three photos, so the row stands half empty) and a blurred fill (the tree ends up 300 px wide). Phones unchanged, matching the app's hero.

**Follow-up the same day** (Hidde, on the Sa Tuppa cork oak: "species age girth can use up one line the same as the multiple buttons it all feels a bit too big"): beside a tall photo the facts card is one row of three (age, girth, species) and Take me there, Save and Mark as collected share one row under Open in the app, as Google Maps puts Directions, Save, Nearby, Send to phone and Share in one row under a place name (looked at 2026-10-13) and Airbnb puts its facts on one line. A label too long for a third (French) wraps the row rather than clipping. Landscape and phone unchanged.


## A portrait photograph as the lead on a phone (2026-10-13, benchmarked, A2 picked and built)

Hidde, after the desktop change: what happens on mobile? Today the web hero is 3:2 (375 x 250) and the app hero a 300 point box, so a 2:3 portrait like the Munch-eika shows 44% of its height on the web and 53% in the app; the two surfaces already differ by 50. Of 984 approved lead photos with a stored size, 441 are landscape, 62 near square, 403 between 4:5 and 2:3, 78 taller than 2:3. Looked at on a 375 x 812 phone on 2026-10-13: **Instagram** feed lets the shape follow the photo between 1.91:1 and 4:5 and crops anything taller to 4:5 (third-party size guides). **Airbnb** listing: one fixed 375 x 356 frame, cover, every photo cropped into it (measured). **Google Maps** place: name, rating and buttons first, then a sideways row with a lead tile about 373 x 248, cropped (measured). iNaturalist sat on a bot check; AllTrails behind its device check.

Mocked up (claude.ai/artifact/1evdXHW8Vdq63wUkRVD444): A, shape follows the photo up to 4:5 (Instagram; landscape unchanged, portrait 375 x 469, name still above the fold, 83% of the Munch-eika); B, one 5:4 frame for every photo (Airbnb; web takes the app's 300). Recommended A. Whichever he picks ships on web and app together; both can read the stored width and height.

Follow-up, same day (Hidde: maybe not the other photos directly below it?): on a phone nobody we could check puts a thumbnail strip between the lead and the name. Airbnb pages the lead itself by swipe with a "1 / 20" count in the corner (measured: four 375 x 356 photos side by side in one row); Google Maps puts the name first and the photo row after it; only iNaturalist has a row under the photo. Added A2 to the mockup: A, with the extras swiped inside the lead and a 1 / 2 count, no strip, no page dots (Apple keeps dots for flat lists, see "Several photographs of one tree"). Facts move up 82 px. Recommended A2.

**Hidde picked A2 (2026-10-13), built on both surfaces.** The frame shape is one function, `heroFrame()` in site/src/lib/images.ts (3:2 when the lead is wider than 5:4, else its own shape down to 4:5); the website reads it as `--hero-ar`, the app reads the same answer from the feed (`photo.frame`). Both stop the frame at 60 percent of the screen so on an SE the name clears the bottom bar. Below 900 px the extras are scroll-snap slides inside the lead with the count bottom-left and the credit line following the photograph shown; a desktop keeps the strip. App: a paged TabView without dots, the same count, the credit at the foot following the swipe.

**Then dots, not a count (Hidde, same evening):** "i like the alltrails design better which shows dots for the amount of photos you can scroll through". This overrides the line in "Several photographs of one tree" that keeps Apple's page dots for flat lists; his call, said out loud. Web: one 7 px dot per photograph centred at the foot of the picture, the one showing filled. App: the system page control on the paged TabView, no background. Not checked against AllTrails' own page, which sat behind its device check.

**A photo of another shape than the frame is cropped, sharp (Hidde, 2026-12-09, "ik vind optie 2 mooier").** The Cmurek linden: a 16:9 summer photo swiped inside the 4:5 frame of a portrait lead showed about 45 percent of its width and looked soft, because it was loaded at screen width. Mocked up both ways (drafts/design-2026-12-09-photo-ratio/): 1, the whole photo on a plain band, as Instagram's full view; 2, keep Airbnb's crop into the one frame. He picked 2. The frame stays the lead's; a wider photo fills it by height and loads the file that crop needs: `coverSizes()` in images.ts on the web, a 1920 `hero` in the feed for the phones (app-feed.ts `WIDER_THAN_FRAME`). The whole photo is one tap away in the viewer.

---

## Add a photo on a place that already has one (2026-10-13, looked up)

Hidde: "the add photo button feels a bit big and takes up prime space is this how benchmarks do it". It was a pill laid over the top-left of the lead photograph (app) and an outlined button between the place line and the facts (web).

**None of the three references puts it on the header image:**

| Product | Where "add a photo" lives | Source |
|---|---|---|
| Google Maps (iPhone) | Tap the place, then **Photos**, then **Add a photo**: inside the Photos section, below the description | [support.google.com/maps/answer/10028567](https://support.google.com/maps/answer/10028567?hl=en) |
| Apple Maps (iPhone) | **Add Your Photos** in the place card's Ratings & Photos part, reached by scrolling or via Rate | [support.apple.com, Rate places and add photos](https://support.apple.com/en-mt/guide/iphone/iphc3e29e15d/ios) |
| AllTrails | Open the trail's photos (tap the main photo), add from inside the gallery | [support.alltrails.com, add photos to a trail](https://support.alltrails.com/hc/en-us/articles/360019244491-How-do-I-add-photos-to-a-trail) |

**What we do:** on a tree with a photograph, a quiet outlined "Add a photo" button directly under the story, same place on web (`.td-addphoto-quiet` in TreeDetail.astro) and app (`addPhotoRow` in TreeDetail.swift). On a tree with NO photograph the button stays in the empty photo frame: the empty frame is the request, and the whole frame opens the camera.

**Superseded 2026-10-25, read again and built on Hidde's yes.** Hidde: "it should be somewhere where the photo already is for it to make sense ... you need to see that multiple photos are possible", then, on a quiet link, "is erg subtiel ... het is de belangrijkste actie ongeveer", then "integrate the button better", then "the grey swipe card was fine". **Google Maps, read 2026-10-25 in a browser** (Centro de Estudos Judiciários, Lisbon): under "Photos" two tiles (the second "69 Photos") and directly under them a tonal pill "+ Add photos & videos"; "Write a review" sits with the reviews, never beside Add photos. AllTrails' support page: a "# photos" button on the main photo opens the gallery where you add. Ours, web and app the same: a tonal pill "Add a photo" with a camera (moss-light, moss, 36 high) on the photograph's own footer line, opposite the credit, so it adds no row; on a phone the last swipe page is a grey card ("Your photo here", "Seen this tree? Show the next visitor how it looks.", Add a photo), the dots count it, and the footer pill steps aside in place while it shows. Desktop: the pill only (a grey tile in the strip was tried and dropped: two controls for one action). PhotoFigure.astro `addSlide` with slots `add-slide` and `caption-end`; TreeDetail.swift `addPhotoRow`, `addPhotoPage`, `pageDots`.

---

## Collecting needs a photograph (2026-10-14, Hidde's call)

On 2026-10-10 collecting was three ways, after iNaturalist's Observe: camera, your photos, or a record with no media. Hidde reversed the third on 2026-10-14 after testing: "delete the option to collect trees without photos for now, it makes it more special to collect them and forces people to participate and make photos". A strategy call, not a convention: a collection that costs a photograph means more, and every collection gives the map a picture.

What it is now, app and web alike: the collect sheet offers Take a photograph and Choose from your photos; the map's "you are standing in front of" card opens the camera for that tree. Trees collected without a photograph before this day stay collected. "for now": revisit if collecting stalls.


## The desktop header's dropdown marker, and the account menu (2026-10-15, looked up)

Hidde asked whether the filled triangle behind Explore and Account is what others use. Looked at on the live sites, 1280 wide: **AllTrails** puts a small thin stroked chevron-down after each dropdown word (Explore, Saved, Shop); **komoot** has no dropdowns in its header at all (Routes, Planner, Features, Updates are plain links, then App and Login or Signup pills). Nobody uses a filled triangle.

What we do: the AllTrails chevron, Phosphor caret-down bold, small and thin, on Explore. Since the account became your round photo (2026-10-20), it stands alone with no chevron, like Google and AllTrails (Hidde: "go for the cleaner version"). The account button is the plain word, no leaf, like its neighbours. Its menu is two rows of one shape (icon, label): My trees, Settings. No group heading (the button already says whose menu it is) and no sign out row (Hidde: sign out lives on Settings).

**Since 2026-10-28 there is no menu** (Hidde: "moeten we het icoon niet gewoon direct naar je profiel brengen ipv dat er een menu open klapt - setting kun je daar vervolgens vinden"). The face is a link to /account, the way Instagram's and Polarsteps' web profile picture opens the profile, and our own app's tab does; Settings is the gear on the profile (see "A profile page, and where settings sit"). AllTrails and Strava keep a dropdown, but theirs holds five rows or more; ours had become two rows to one page and its gear. The phone sheet's Yours group keeps one row, My trees. Instagram and Polarsteps from memory, not re-opened that day.

---

## A photograph whose place we have pinned wrong (2026-10-15)

Peter, a reader in Seville, photographed the Ombú of La Cartuja standing at it. Our pin was 1.7 km off, so nothing of ours was inside the 400 m the collect flow looks in, and the app offered only "new tree": no way to say "it is one of yours".

**Google Maps** (Contribute, Add photos): the app suggests places near where the photo was taken, and when none is right you search for the place by name and attach the photo there. The suggestion list is a start, never the only door. https://support.google.com/maps/answer/6230175

**iNaturalist**: the location on an observation is the observer's, and an observation can be attached to any taxon by search when the suggestions miss; a wrong suggestion never blocks the record.

What we do: when nothing of ours is within 400 m, "Which one is it?" still shows the closest three on our map within 3 km, with a search by name under the blurb (live results, see "Search"). Picking a tree further than 400 m opens the compare screen once, which says how far our pin is from the photo; "This is the one" collects it AND sends a pin correction (kind `correction`, the photo's coordinate), and the last screen says we will check it and move our pin. With nothing within 3 km the photo still goes straight to a new tree. CollectSheet.swift, `closest`, `search`, `reportPin`.

---

## Which one is it: the distance decides what leads (2026-12-01)

Hidde: "I am not sure which" ended the flow ("we gaan het voor je uitzoeken, maar misschien heeft die persoon wel informatie"), and "als alle bomen 500 m wegstaan, moet de meest duidelijke knop Add a new tree zijn"; the close button "niet helemaal lekker in die overlay"; search "moet altijd er zijn".

**iNaturalist**: an observation can be saved with no identification ("Unknown"); notes, place and more photos are still added and others identify it ([app guide](https://tpwd.texas.gov/huntwild/wild/wildlife_diversity/texas_nature_trackers/naturechallenge/docs/iNat-App-User-Guide.pdf)). It and PictureThis show your own photo above the suggestions (from memory). **Google Maps** (add a photo): suggests places near where it was taken and lets you search; a photo cannot go on a bare coordinate ([help](https://support.google.com/maps/answer/2622947)). **Apple and Google Maps sheets**: the title and the round close button on one line (from memory; Apple HIG sheets asks for a clear close).

**What we do** (design drafts/design-2026-12-01-which-tree, his copy word for word): the title and the close button on one line; your photo as a wide strip labelled "Your photo", never a tile like the trees (it matters most for a library photo days later); the search always. Within 80 m of one of ours (`CollectRules.LIST_LEADS_METRES`, the distance a tree is ticked off at without asking) "Which one is it?", "N of our trees stand within D of it. Is it one of the trees below? Or is it a new tree?", the list, then at the foot a green "Add new tree" (his call: green in both states) and the quiet "I'm not sure which". Further: "A new tree?", "The nearest tree in our database is D from it, so this is probably a new tree.", "Or is it one of ours?" over the nearest three, and the green button alone. "I'm not sure which" goes on to the new-tree page in a not-sure mode: "Not sure which", a card "You weren't sure which of these it is / We'll work it out from your photo." with the shortlist, the facts, "Anything that tells it apart?", Send, then the old thank-you; no tick and no new tree (`Collector.saveUnsure`). Android first (build 10); the iPhone took the same for build 49 (2026-12-06: CollectSheet.swift identifyTitle/identifyState/identifyFoot, TreeDetail.swift `isUnsure`, `sendUnsure`; WhichOneTests).

**Changed 2026-12-23, both apps:** the title asks what you can answer: "Is it this one?" with one of ours near, "Is it one of these?" with more, "A new tree?" with none. The button answers it: "No, it's a new tree", "None of these, it's a new tree", "Add new tree" (12-30, was "Yes, add this tree": "vaag"). An open search has Back where its magnifying glass was, as on the map: it clears the search and folds ours away again (12-30: "im not able to go back to adding a new tree"). With none near, your own photograph is large and ours wait behind one grey line, "Or is it one of ours?": three of ours under it drew the tap. A tap on a tree of ours always compares first and never picks.

## Adding a tree that is already on the map (2026-10-18, from memory)

Hidde, in Baarn: the app held a second Town Hall Plane among his own trees, a few metres from ours, made by "Add a new tree" in the collect list. "dat moet niet kunnen dan krijg je allemaal rommelige duplicaten", and "dat je alsnog achteraf bomen kan mergen right?"

**Google Maps** (Add a missing place): when the new place sits where Maps already has one, it shows the existing place and asks whether that is the one before it takes a new one; afterwards a duplicate is fixed with Suggest an edit, "Place is a duplicate", which merges it into the place already there. From memory; not re-checked in this session.

**OpenStreetMap (iD editor)**: a new point on top of an existing feature with the same tags is flagged as a likely duplicate before saving, never refused outright.

What we do (Hidde, 2026-10-18 and 19). On the way in: nothing extra. The collect list already names our trees above "Add a new tree", and a second "Is it <name>?" screen was removed the day it shipped ("deze stap is onnodig"). Afterwards, two cases, split by whose data it is ("let them do it" for their own, "we review" for ours):
- **A tree of yours into one of ours, instant, app only.** The ⋯ menu on your tree has "Merge with another tree", above Remove. It opens a list shaped like the species one (nearest 20 of ours, search by name), then a BrandSheet "Merge into <name>?" with "Merge trees" and Cancel. The row gains the tree id (Sightings.fold), nothing is deleted, the page becomes our tree's, the snackbar says "Trees merged". A pick further than 400 m also sends a pin correction. A day-old green box on the page that asked "Is this <name>?" was removed as "hell intrusive flow for how rare it is" (2026-10-19): Google Maps keeps duplicates in its report menu, never in a banner. MergeChooser.swift; TreeDetail.swift `merge`.
- **Two of our trees that are one, reported, app and web.** "Something's wrong" has "It's on the map twice", with the optional "Which other tree is it?" like the other chips. It arrives as `report: on the map twice`; a run checks it is one trunk and retires the weaker entry with scripts/retire.py (the slug keeps resolving). WorthIt.swift, WorthIt.astro, i18n `worthTwice`.

## Vertical rhythm of a profile header above its list (2026-10-20, measured)

Hidde, on My trees at the half stop: "the vertical alignment seems too big here or the space is not used efficiently". **Polarsteps** (polarsteps.com/HiddeBurgmans at 375 wide, DOM measured 2026-10-20): avatar 72, then 12 to the name, 24 to the counts row, 16 to the Follow button, 12 to the Trips / Statistics tabs (48 tall). No gap between blocks above 24. Its App Store sheet over the map puts the first row directly under the grabber. **Ours, measured from his phone screenshot**: grabber to photo 21, profile row to tags 20, tags to tab text 41, tab line to chips 13, chips to grid 21; 258 points of header before the first photo. Proposal shown to him (scratchpad page, not built): 12 / 10 / 24 / 10 / 12, every element and tap target unchanged, the 44-point touch frames overhanging rather than adding air (as the follower counts already do). Strava and AllTrails publish no profile screen in their App Store sets or help centres; not used.

**The peeking list sheet, same pass (2026-10-20, measured from App Store screens).** Google Maps (list sheet, "Save places and share lists"): grabber 12 below the sheet edge, title 15 below the grabber, the "16 places" row with its sort pill, photos 15 below the pill. Apple Maps (Nearby Transit): grabber 4 below the edge, centred title 18 below it beside a 44 close circle. Ours on his phone at peek: edge to grip 19, grip to "7 trees" 35, count to first card 24, so 29 points of card above the tab bar. The cause on every sheet is BottomSheet's grip row: a 5-point capsule centred in a 44-point strip. Proposal shown (not built): grip 8 below the edge with the 44 touch frame overhanging, 16 to the count, 12 to the card.

**Settled with Hidde the same evening:** the tight version felt "opgepropt"; the middle one is the direction, and the grip stays exactly where it is on every sheet ("die moet consistent zijn ... heeft die niet gewoon lucht nodig"). So BottomSheet's 44 grip row is not touched; only what sits under it moves: 28 between blocks, 12 to 16 inside a group.

**Built 2026-10-21 (his "ja, bouw het midden zo, greepje ongemoeid"), measured in the simulator on iPhone 17 Pro.** My trees: photo to tags 13, tags to tab words 27, tab line to chips 14, chips to photos 17 (Collect.swift: tags 44 tall with a 9.5 overhang, lanePicker top 4 gone, chips bottom -3). Map at peek: grip to count 25, count to first card 16, 46 of the card above the tab bar (MapTab.swift countStrip: no top padding, 11 below). BottomSheet untouched.

## Notes from visitors on a tree page, and the empty photo as an ask (2026-10-24, looked up)

Hidde, after the cold-start research: "meer ugc toelaten en meer naar vorm 2", "tekst is ook heel waardevol dus toch commenting ofzo", then "negeer mijn regel tegen comments", and "benchmark dit alles". His 2026-08-14 ruling (no comments or reviews, moderation and personal data through the back door) is lifted by him on 2026-10-24; what replaces it is below.

### What the references do

| Product | Text from visitors | Shape | Ask wording | Empty photo state | Read |
|---|---|---|---|---|---|
| komoot highlight | "Tips": one per person, name, date, sport, translated flag | flat list, no replies, no rating on the tip | "In the know? Log-in to add a tip for other adventurers!" under the tips | photo count on the hero (24) | komoot.com/highlight/4521996, 2026-10-24, phone width |
| Atlas Obscura place | none on the page any more (comments retired); "Added by", "Edited by", "Published" credits instead | wiki edits by volunteers, staff review | "Been Here?", "Want to Visit?", "Add to List" under the hero; "Edit this listing: Make an Edit, Add Photos" at the foot | always a hero (Commons photo with credit) | atlasobscura.com/places/the-sobreiro-monumental-monumental-cork-oak, 2026-10-24 |
| AllTrails trail | reviews: name, date, stars, text, activity, optional photos | flat, newest first, one per person per visit | "Write review" button; "Add photos" in the photo grid | "No photos yet", first-to-add prompt (from memory; the site blocks a phone-width fetch) | memory, 2026-10-24 |
| Google Maps place | reviews: name, date, stars, text | flat, sortable; photos separate | "Add a photo" on the grey placeholder where the photo would be; "Write a review" | a grey placeholder carrying the one "Add a photo" control (from memory) | memory, 2026-10-24 |
| iNaturalist observation | comments and identifications: name, date, text | flat thread; your own observation shows a quality label (Needs ID, Research Grade), no pending banner | "Add a comment", "Suggest an identification" | n/a | CONVENTIONS.md 2026-10-09 entry; the site sits behind a Cloudflare bot check today, not bypassed |

### What ours does, decided 2026-10-24

- **Notes, not comments.** One note per person per tree, dated, bound to a visit; no replies, no likes, no stars (the thumbs exist). The komoot/AllTrails shape, Atlas Obscura having retired open comments is the warning.
- **Section "From people who stood here"** after the story, before the season chart: cards on --surface, name in 13px/600, date in 12px ink-light, text 16px/1.5. The name is the display name only when that profile is public (2026-10-19 default for new accounts), otherwise "A visitor". Never a sender name from mail or a form (2026-08-11 rule unchanged).
- **A note goes live for everyone at once** (Hidde, 2026-10-24, overriding his own pending wish of the same hour: "hoezo moet een note pending zijn - zet gewoon live en we kunnen altijd wegmodereren later"). Post-moderation, the komoot, AllTrails and Google Maps shape: the night run reads every new note, each note carries the existing report control, and a bad one is taken down. Your own note is marked "Your note" on --moss-light; no status word, no mail. Photographs keep their check (licence, wrong trunk) and their "it is on the page" mail.
- **The ask under the notes**: "Been here? Leave a note", the quiet addphoto button (1px cream-dark border, moss text, 44px), because the hero already carries the loud one.
- **Empty notes since 2026-10-25** (Hidde: "you kind of want a grey card like the cards are in app when you have not bookmarked a tree yet ... try again and split these two. the button should be where the eventual photo or note ends up"): one grey card (#F2F2F2, the app's surfaceMuted, as in the empty Want to visit row), a faint chat icon, "No notes yet", his words "Did you visit the tree? Leave a note for the next visitor.", and "Write a note" inside the card; the made-up example note is gone. Airbnb, read 2026-10-25 on a new Lisbon listing: "New · 1 review" and one plain grey line, "Average rating will appear after 3 reviews", no example. Reddit and AllTrails could not be opened that day (Reddit blocked by the browser, AllTrails by its bot wall). With notes, "Write a note" (or "Edit your note") sits under them; a neighbour's borrowed note sits inside the grey card. The photo button left this section.
- **The empty hero asks**: under "No photograph yet" (14px ink-light) one sentence in 14px ink-mid, "Been here? Yours would be the first on this page.", above the existing "Add a photo" button. One control, not several; Google Maps and AllTrails put the one ask where the photo would be.
- **At collect time in the app**: one optional text field under the photo, "What did you see?", the same note. Not benchmarked here; Strava and Polarsteps ask for a title or a note at save, which is the reference for the next build.
- Mockup: scratchpad tree-mock (build.py over the live page of lis_008), launch.json "tree-mock", looked at 375 and desktop.
- **A photograph goes live for everyone at once too** (Hidde, 2026-10-24, "laten we dan de conventie aanhouden", after the read above: AllTrails, komoot, iNaturalist, Polarsteps and Untappd publish first and moderate after; Google Maps runs an automatic check in minutes; Atlas Obscura alone edits first). Ours: the photograph appears in the tree's photo strip for everyone the moment it is sent; the one step that stays behind a look is the promotion to LEAD photograph (this trunk, daylight), done by the night run within hours, with the "it is on the page" mail. A wrong trunk at the top of a page is the fault that costs trust; a wrong frame in a strip is a report away.
- A "3 notes" link in the place row beside the title was tried and dropped (Hidde, 2026-10-24: "ik kan me niet voorstellen dat een ander dit zo doet"). The references hang a count on a RATING under the title (Google Maps "4.6 (1,234)", AllTrails "4.7 (3,210)") and that is the tap to the reviews; we show no ratings and no counts, so there is nothing to hang it on. The section is reached by scrolling, as on Atlas Obscura; AllTrails' "Reviews (3,210)" heading count is noise at three and left out.

## Under the title: the last step, not the path again (2026-10-24, read)

Hidde, on the tree page mockup: "is de home portugal lisbon crumble wel nodig als portugal en lisbon ook onder de titel staan?" and "niet uit geheugen".

**AllTrails, read 2026-10-24** on the Wayback copy of alltrails.com/trail/us/california/muir-woods-trail (snapshot 2026-03-09; the live site blanks our browser) and on Hidde's screenshot of alltrails.com/nl (Wandelroute Hoogtepunten Kaapse Bossen): a breadcrumb at the top with every step a link (Nederland / Utrecht / Nationaal Park Utrechtse Heuvelrug / the route; United States / California / Muir Woods National Monument / the trail). Under the title NOT the country and region again, but one line: the rating with the review count as the link to the reviews ("4,4 (744 recensies)"), the difficulty, and the direct holder as one link (the park). Then tabs (Overzicht, Omstandigheden, Recensies), then the photographs. Google Maps has no crumb and no place links under the name; Atlas Obscura prints the country as a label above the title, not a link.

**Since 2026-12-20 the tree page has no breadcrumb** (Hidde: "is die breadcrumb boven nog wel nodig?", then "ja haal het kruimelpad weg op de boompagina"). City and country came back under the name on 12-16, so both stood there twice. Read that day on desktop: Tripadvisor and komoot have a breadcrumb and do not repeat the place beside the name; Atlas Obscura has both, the second not a link; Airbnb has no breadcrumb and names the place once, under the photographs. City and country pages keep theirs. Since 2026-12-21 both names are always links: to the page, or to the map there when the place or country has none (Hidde, on Bouillante: "waarom niet gewoon klikbaar maken en openen op de kaart"), as in both apps. The paragraph below is how it stood before.

**Ours:** the crumb stays (SEO_GEO_BLUEPRINT.md line 36 asks for it visible and as schema). The row under the title drops "Portugal · Lisbon" and keeps the district, plus the park as a link where a park page exists, and the thumb. No count: AllTrails hangs it on a rating we do not show.
- **Thumb, not stars, and the note hangs on the thumb** (Hidde, 2026-10-24: "een review van een boom tja het is niet echt te beoordelen meer dan was het het waard om te gaan"). AllTrails, Google Maps and Untappd take five stars plus text in one screen; komoot asks "Would you recommend this?" (thumb up or down) and then "Add a tip", and shows the share that recommends as the number. Ours is komoot's: the thumb above the story stays the one judgement (2026-08-14, 2026-09-04), a thumb may OFFER the note field afterwards ("One line for the next visitor?") but never requires it, and the quiet "Been here? Leave a note" under the notes works without any thumb (Hidde, same evening: "we forceren mensen niet te beoordelen"). No percentage and no count is shown, now or later ("we geven het helemaal geen percentage"); the votes are kept for the ranking only, as decided 2026-08-14.

## A tree page without a photograph: the map is the picture (2026-10-24, read)

Hidde: "i really dont like the add a photo default background when we have no picture, can you benchmark that one as well and improve". Ours was a grey stage with a leaf icon, "No photograph yet" and the Add a photo button.

**Google Maps, read 2026-10-24** (google.com/maps, Praça Paiva Couceiro, phone width): the map is ALWAYS the top of a place, pin in the middle; the place card sits under it with the name, "No reviews", the action row (Directions, Start, Save) and only then the photographs. Nothing is ever a grey placeholder. **AllTrails** (Wayback copy of the Muir Woods page, 2026-03-09): a "Preview" map of the route sits in the overview beside the photographs and stands alone when a trail has none. **komoot** (highlights 4521996 and 395724, read today): the map sits directly under the description on every highlight, photographs or not. None of the three draws an empty picture frame.

**Ours:** where a tree has no photograph, the hero IS the map: the site's own style at zoom 16 with the moss pin dot, non-interactive, and at its foot one card on white: "No photograph yet" in 14px, "Been here? Yours would be the first on this page." in 13px ink-mid, and the existing Add a photo button at the right. The small map inset that used to sit in the corner is not needed on these pages (the hero is it). Back, share and flag stay where they are. Mockup: scratchpad tree-mock/map.html, looked at 375px.

- **"Getting there" is one block with a heading on web and app alike** (Hidde, 2026-10-24: "the app section of getting there looks better, should we get that one in web as well?"): the heading, then four rows at 15px with the icon left, address, how to recognise it (its own row, not a sub-line of the address), access, transport. The app had the block; the web had the rows without the heading and the recognise line folded under the address. Same block both surfaces (CLAUDE.md, both surfaces by default).

- **One button, the guidance inside the sheet** (Hidde, 2026-10-24: "the text and button dont really work together this way"). AllTrails: a lone "Write review" button; Google Maps: a lone "Write a review", and the guidance is the box's placeholder ("Share details of your own experience at this place"); komoot: one line that is itself the link ("In the know? Log-in to add a tip for other adventurers!"). Nobody prints a sentence and a button that repeat each other. Ours: the quiet button reads "Leave a note for the next visitor", alone, with and without notes; the sheet (Sheet.astro / BrandSheet, "a sheet that asks for one thing") carries the prompt as the field's placeholder ("What should they know? Where to stand, when to come, what you noticed.") and two examples under it ("Best seen from the north side around four" / "There was a church on this square until 1755"), the name and date it will show, and "Add note". Mockup: tree-mock/note-sheet.html.
- **The empty notes block shows one example note** (Hidde, 2026-10-24: "in de lege variant een dummy notitie of een voorbeeld, dat nodigt meer uit"). Apple's HIG on empty states: give guidance and, where it helps, show what content will look like; a lone button under a heading over nothing is a gap. Ours: the heading, then one ghost card (dashed cream-dark border, no fill, italic ink-light text) labelled "Nobody yet. A note looks like this:" with the example "Best seen from the north side around four, when the sun comes through the leaves.", then the button. Marked aria-hidden and never styled like a real note, so nobody reads it as one.
- **Notes above Getting there, the photo ask leads** (Hidde, 2026-10-24 16:09, on the live page: "onder getting there te veel niet interessante info om zo hoog te staan, dus omwisselen"; "de add photo moet meer aandacht krijgen"; "de season chart als die er niet is gewoon leeg laten, niks zeggen"). Order after the title group: story, From people who stood here (the filled Add a photo pill first, the quiet note pill beside it, both 44), Getting there, the season chart only where there is one (no "nothing to chart" line), sources. Web and app alike.
- **Access is printed only when there is something to meet** (Hidde, 2026-10-24: "free public space we can leave that out, lets only say something when its paid"). AllTrails prints "Fee required" as a tag on a trail that charges and nothing on one that does not (Muir Woods page, Wayback 2026-03-09); Google Maps shows hours and an admission line only where they exist. Ours: the Getting there block drops the access row when the tree is free and open; a ticket, opening hours, a gate, a view-only spot or a reception desk keep the row, and a ticket stays high in the facts (2026-08-26 ruling unchanged).
- **Revised the same hour** (Hidde: "there can be a more inspiring way of a default note, look at airbnb"): Airbnb's signed-out empty states could not be opened (wishlists ask to log in, read 2026-10-24); from memory its empty states are a warm forward line plus the action ("As you search, tap the heart to save"), and a listing without reviews borrows a real signal ("this host has N reviews"). Ours borrows the same way: the heading, one line "Nobody has written about this tree yet. Two streets away, at <the nearest tree with a note>, a visitor left this:", that REAL note in a slightly faded card linking to its tree, then the button. Nothing invented: the borrowed note is an existing reader note from the nearest tree in the same place; where the place has none, the plain ghost example from the previous line stands in.

## A note under the thumb on the payoff (2026-10-25, looked up)

Hidde, 2026-10-25, on a pill that opened a second sheet: "i think it would look more natural if there is an open space you tick and type in - please benchmark this interaction instead of thinking it for yourself".
- **Google Play in-app review card** (developer.android.com/guide/playcore/in-app-review, the flow image iar-flow.jpg, read 2026-10-25): five empty stars, "Not now" and a disabled Submit. Tapping a star moves the stars to the top of the same card, the chosen ones filled, and opens a field under them, "(Optional) Tell others what you think", labelled "Public review"; Cancel and Submit under it, and Submit sends rating and text together. Then "Thanks for submitting a review!".
- **Google Maps on iPhone** (support.google.com/maps/answer/6230175, iOS, the review screenshot, read 2026-10-25): the name with "Posting publicly", the stars filled across the top, then directly under them an open box with the placeholder "Share details of your own experience at this place", then Add photos.
- Both keep the rating on screen with the chosen value filled (that is the acknowledgement), the field is optional and its guidance is the placeholder, a line says it is public, and the one primary button sends it. Uber, AllTrails and komoot could not be seen as screens that day (help pages describe, no images).
- **Ours**: the payoff keeps "Was it worth the trip?" with both thumbs, the chosen one filled moss on the moss tint; after a thumb an open field appears under it with his placeholder "Leave a note: share something you'd like the next visitors to read about this tree" and nothing else (Hidde the same day: "please delete that copy", less is more); Done reads "Add note" once something is typed and sends it. Empty field plus Done ends the screen, as before. No second sheet and no pill.

## A place we have nothing for: findable, the ask on the map, never a page (2026-10-25, looked up)

Hidde: "moeten we niet alle logische plaatsen en provincies vindbaar maken ... dat je dit soort leegtes juist als CTA-kansen benut", and "kun je dit benchmarken".

- **Google Maps**: any place is findable and the map flies there whether or not anything is listed; under the search results sits "Add a missing place" (support.google.com/maps/answer/6320846, read 2026-10-25).
- **Untappd**: a search that finds nothing ends in "Can't Find", which opens adding it (help.untappd.com/hc/en-us/articles/360034392751, read 2026-10-25).
- **AllTrails**: searches by city, state and country and lists trails in that area; place pages exist only where trails do (support.alltrails.com/hc/en-us/articles/360035317691). No empty-place ask found.
- **Airbnb** (from memory): an empty map view says no exact matches and offers to zoom out to the nearest.
- **Google Search**: empty category pages should 404 or carry noindex, even when the emptiness is temporary (Google Office Hours via lumar.io/office-hours/thin-content). No reference makes a page for something it does not hold.
- **Ours, proposed** (mockup scratchpad empty-place, launch.json "empty-place-mock", waiting for his yes): every town over 15,000 people findable in search (GeoNames cities15000 on the web, Apple's place search in the app), sub-line "no trees mapped yet"; a tap flies the explore map there, no new URL; in the sheet the grey empty card of the notes section, "No trees mapped in Bern yet", "Know an old tree here? Add the first one.", "Add a tree", then the nearest tree; the same grey card at the top of the search dropdown when what was typed is a real place where we hold no tree (Bern); a typo that matches no place at all gets one plain line, "Nothing matches ... Check the spelling, or try a town nearby.", and no card (Hidde, 2026-10-25: "bij een typfout de kaart aanbieden lijkt me niet handig"), above the place rows and the nearest tree (Hidde, 2026-10-25: the bare footer row "niet echt uitnodigend", the card "wel heel goed"). A list that does match keeps its rows and gets no card. Empty-state guidance (PatternFly, basis) puts the next step inside the no-results state; no reference was found putting such a card in a dropdown, so this is ours. Empty searches get logged, which they never were.

**Since 2026-12-29 the card on the map stands only where there is plainly nothing** (Hidde: "mss moet die hele kaart maar weg... of alleen als het obviciously niks heeft"): no tree of ours in view and none within 5 km, the search's own line. Closer by, only the nearest tree is shown. On the phones never while the map is still on its way.

**Since 2026-12-17 every place, from our own list** (Hidde: "kunnen we een zoek optie maken dat we gewoon alles zoekbaar maken postcodes en provincies", "niet veel zin in de volgende dienst", then "Ja, bouw het"). AllTrails rents Algolia, komoot built Photon on OpenStreetMap, iNaturalist asks Google. Ours is GeoNames in our own database (supabase/search-places.sql, filled by scripts/places_load.py): places from 500 people, states, provinces, counties, known islands, national parks and regions (Skye, Yosemite, the Cotswolds), countries, all also by their names in other languages (Sicilia, Duitsland; the row itself says the English name, as our pages do), postcodes (the area, not the street), a town with its state or country behind it, and typing errors. Our own places, trees and species always come first. A county or postcode gets a row and no grey card; a guess at a typing error gets rows and no card. The iPhone and Android apps ask the same list with the same rules (EmptyPlace.swift, EmptyPlace.kt; Hidde, the same day: "Build it into the iPhone and Android apps too"); only the pin picker's street addresses still come from Apple and the phone. An area opens on the map as wide as it is.

## What the tab with your own things is called, in every language (2026-12-09)

Hidde, testing the app: the tab bar in all eight languages, then "dit gaat natuurlijk niet werken ... this is way too long". Screenshots on the iPhone SE (out/tmp/tabshots-se): "Minhas árvores" is shrunk to fit and "Meine Bäume" touches the bar's edge; Android's "As minhas árvores" is longer still. A two- or three-word possessive does not fit five tabs in every language.

- **Polarsteps** (Hidde, from his own phone, Dutch): **Ik · Activiteit · Verkennen · Meldingen**. Your own trips live under "Ik".
- **Google Maps** (support.google.com/maps/answer/144349 per language): Explore · **You** · Contribute; NL Jij, DE Für dich, IT Tu, PT Você. The ES, FR and JA help still says Saved (Guardados, Enregistrés, 保存済み).
- **Strava** (support.strava.com, article 15401628 per language): Home · Maps · Record · Groups · **You**; PT-PT Eu, IT Tu, ES Tú, FR Vous, NL Jij, DE Du.
- **komoot** (2025 German guide): Entdecken · Planen · Aufzeichnen · **Profil**; saved tours sit inside Profile.
- **AllTrails**: **Saved** (English help; other languages not found, their help refuses our fetch).
- **Airbnb** (Hidde, from his own phone, Dutch): **Ontdekken · Favorieten · Reizen · Berichten · Profiel**, saved places and the profile as two tabs. Wishlists in English, one short word per language where it can: Favorieten, Preferiti, Favoris, Favoritos (help article 1236 per country site); PT and DE longer.

The pattern: one short word for the tab that holds your own things, named after you (Ik, You, Profile) rather than after what is in it, and per language the shortest word that says it, never a literal translation.

**Ours (Hidde, same day: "doe je totale voorstel")**: the tab is **Profile**: Profiel, Profil, Perfil, Profilo, プロフィール. A noun, so no language has to pick between a familiar and a polite "you", and it names what sits at the top of the tab (your name and picture) with your trees under it, as komoot does. Both phones; the website keeps its own "My trees" page name.

**The Feed tab (same day).** Its Spanish, Italian, Portuguese and French names (Novedades, Novità, Novidades, Fil) read as "news from us", where the tab holds other people's trees and photographs; Polarsteps' Dutch tab is "Activiteit". Hidde: "ik vind feed beter", then "wat is conventie in een taal, die kan verschillen". Looked up in the help centres (support.strava.com/<lang>/articles/15402105; facebook.com/help/1155510281178725 per locale; linkedin.com/help answer a1339724 per lang): Spanish, Italian, Portuguese, German and Japanese say feed (feed de actividades, feed, Feed, フィード); Dutch in compounds (activiteitenfeed, activiteitsfeed; Facebook "overzicht"); French never: fil, fil d'actualité, flux. Ours: **Feed** in every language, フィード in Japanese, and **Fil** in French.

**The other tabs, per language (same day).** Hidde: "check out conventions for al 5 words over the languages". Map stays singular (Strava's plural Kaarten, Karten, Cartes, Mapas, Mappe names several map types; we have one). Discover: Google Maps says Verkennen, Erkunden, Découvrir, Explorar, Esplora (support.google.com/maps/answer/144349 per hl), Airbnb NL Ontdekken, komoot DE Entdecken; Dutch tabs take the infinitive, so ours went from Ontdek to **Ontdekken** (Hidde: "Yes, Ontdekken", "voer consistent door"; the website's "Ontdek meer" became "Meer ontdekken" as in the app). Japanese: no word dominates. Apple Music's Browse tab was 見つける (iOS 10, dev.classmethod.jp/articles/ios-10-apple-music-design/), Instagram says 発見 (about.instagram.com/ja-jp/features/search-and-explore), Pinterest アイデアを探す, Google Maps スポット; ours stays 見つける, which has Apple's precedent, until a Japanese reader tells us otherwise. The camera carries no word.

**Choosing the app's language (same day).** Hidde: "ikzelf switch nog wel eens tussen engels en nederlands". Apple keeps an app's language in the system (Settings > Apps > the app > Language, per-app language since iOS 13) and sends people there rather than to a picker of the app's own; Android 13+ has the same page, which our app already feeds (generateLocaleConfig). Ours: a **Language** row under Preferences on both phones, saying the language the app runs in named in itself ("Nederlands"), opening that system page. No picker of our own.

## One search bar, opening where it stands (2026-12-09)

Hidde: "als je op de kaarten bent en je doet hem zoeken, dan komt er een hele zoekbalk omhoog. Maar ja, de zoekbalk staat er al"; "ik wil gewoon dat de zoekbalk die inklikt blijft staan en wordt gebruikt, maar dat er een witte achtergrond achter komt"; and of Map and Discover: "ik zou deze hetzelfde opbouwen zowel qua component als transitie ... mn voorkeur gaat uit naar de opmaak van de map zoekbalk". **Google Maps and Apple Maps**: the bar you tap is the bar you type in; the screen behind it turns white and suggestions come in under it, with Back where the magnifying glass was. **Ours** (SearchBar in MapSearch.swift, both phones' iPhone side first): the map's bar is the one look (50 high, 16 medium text, 17 semibold glass, 0.10 shadow) on Map, Discover and while typing; the search opens without a slide, the field lands on the tapped bar (on Discover it rises from the bar to the top), the white fades in behind; Back reverses it. The open field used to be 54 high in 17 point text with a 44 point Back, which is why the French sentence was cut there first.

## Swiping a tapped pin's card up (2026-12-04)

Hidde watched somebody tap a pin on the map and swipe the card up: nothing happened, because the fitted card had been locked since 2026-11-06 ("als ik een pin aan klik met 1 boom dan moet de lijst niet verder omhoog scrolbaar zijn"). **Google Maps** opens a place's full page when its bottom card is swiped up; **Apple Maps** raises the place sheet into its details the same way; **Airbnb's mobile site** opens its floating card only on a tap. **Ours now, both phones** (Hidde: "Ja, bouw het"): the card still never rises into empty sheet, but it gives a third of a swipe up (at most 40) so the finger feels it, and past 56 of drag or a 125 a second flick (Material 3's numbers, the close rule mirrored: CardSwipe.opens) it opens the tree's page, as the tap does. BottomSheet.swift `sheetCardOpen` through PinSelection's `open`; MapSheet.kt `cardOpen`. The phone website keeps Airbnb's tap (data/map-parity.json).

**The card grows into the page (2026-12-09).** Hidde, on build 49's swipe: "De overgang als je de pin omhoog swiped is vreselijk, beter als je de boompagina als een soort van lijst naar boven trekt", and "die moet wss ook bij ios verbeterd". The third-of-a-swipe nudge followed by a sideways push read as two unrelated movements. **Google Maps** (iOS and Android): the place card is the top of a sheet; it follows the finger up and becomes the place's page, and a pull down takes the page back into the card. **Apple Maps**: the place sheet rises the same way into its details. **Apple's own zoom transition** (iOS 18, `navigationTransition(.zoom)`, WWDC24 "Enhance your UI animations and transitions") is the system's way for a page to grow out of the thing it was opened from and to be pulled back into it. **Ours on iPhone** (PinRise in BottomSheet.swift): the card follows the finger 1:1 (no longer a third, at most 40); past the same 56 or 125 a second the page itself rises from where the sheet's top stands, straight up (no empty sheet first, no fade); every way back goes down: a pull from the page's top and the back arrow alike slide it straight down to where the card stood, and there it is the card again, the tree still chosen (Hidde, same evening: the arrow slid the page off sideways, "please check the whole transition and make it conventional"; Google Maps' place sheet goes back down to its card). The bar's buttons wait until the page stands at the top, because they live in the navigation bar, which does not move with the page. Up and down only. The card's photograph is 3:2 (Hidde: "de verhouding van de foto hier voelt ook raar"; the fixed 190 strip was about 2:1; Google Maps' place photo is about 3:2, AllTrails' card 4:3). **Not iOS's zoom transition**, which the first version used: its pull back follows the finger in two directions and shrinks the page, a photograph being put away (Hidde on his phone, same day: "hij sleept, hij maakt het geheel kleiner ... naar links of naar rechts ... heel buggy"). Still a pushed page, so deep links and tree_opened are as before; the edge swipe back is not, since the page goes down rather than sideways. Android follows in its next build (data/map-parity.json).

**One sheet, no push (2026-12-09).** Hidde, on the build above: "its still rather clunky tbh", then "Ja, start verbouwing". The pushed page could only fake Google Maps' sheet: the navigation bar's buttons waited until it stood, and the system back swipe did not fit a page that came up. **Ours on iPhone now** (TreeRise.swift): on the map tab the tapped tree's page is laid out hidden under the card and is the same surface as it: the card's swipe up moves the page with the finger over the live map (rounded top while it rides, square at the top, the tab bar steps away), past 56 or 125 a second it settles at the top, below that it falls back into the card. Its own back, share and report sit on the page (back left, share and report in one capsule right, as iOS 26 draws a bar), ride with it, and take it back down into the card; so does a pull down from the page's top, which listens to the page's own scroll. A page that waits hidden does not count as opened (tree_opened, the review prompt). Every other way to a tree (lists, Discover, links, My trees) still pushes. Android owes the same (data/map-parity.json).

## Swiping a tapped pin's card away, and sharing from the full-size photo (2026-11-24)

Hidde, watching people on iPhone and Android ("zowel ios als android overal"): they swipe the card of a tapped pin down to close it and it springs back. The let-go was built (PinSelection, MapTab.kt) but used the nearest-stop rule below, so it needed a drag past half the card's height; a slow 60 point drag came back. **Material 3's sheet** (Compose BottomSheetDefaults: positionalThreshold 56 dp, velocityThreshold 125 dp/s) lets go after 56 of drag or a light flick; Google Maps collapses a place's sheet on a swipe down (Kotlin Slack thread on the Maps sheet; ProAndroidDev's Maps-style sheet). **Ours now, both phones**: from the card stop, 56 down or 125 a second lets the tree go (BottomSheet.swift onEnded, MapSheet.kt settle); other stops keep the projection rule.

**Share on the full-size photo** (Hidde: "is het logisch om ook een deelknop te hebben op een uitvergrote foto", then "bouw"): Google Maps' photo viewer has share top right, Airbnb's photo tour share and save at the top, Apple Photos share in its bar (from use). Ours: a round share button beside the X in the viewer on a tree's photographs (not your own photo, not a profile picture), sharing the tree's PAGE, never the file, so the licence's credit travels with it and the person who opens it lands on the tree; campaign `photo`. Android draws its own share glyph (Airbnb's line). The website's lightbox the same day (Hidde: "Ja, ook web"): the same round button left of the cross in PhotoFigure.astro, through share-js.ts (system sheet on a phone, the link copied on a computer).

## Where a dragged sheet lands when you let go (2026-10-30, benchmarked after a report)

Hidde, on his phone: from the half stop on the Map tab and My trees, swiping the list up "gaat het net te lastig waardoor die altijd terugvalt".

- **Apple** (WWDC18 "Designing Fluid Interfaces"; UISheetPresentationController detents; Apple Maps' search sheet): on release, project where the flick would carry the sheet from its velocity (the scroll-view deceleration rate), then snap to the stop nearest that projected point. A short quick flick goes up; a slow drag that stops short goes back.
- **Google** (Material BottomSheetBehavior, used by Google Maps on Android): a release faster than its significant-velocity threshold moves to the next state in that direction; a slower one settles to the nearest state by position.
- **Ours until today** (BottomSheet.swift onEnded): the nearest stop to where the finger let go, velocity ignored, so half to the page needed about 230 points of drag on a 17. The tree card stop (400) also stood 16 points under half when no tree was chosen, catching small drags down.
- **Ours now**: `predictedEndTranslation` (SwiftUI's own projection, the Apple rule), then the nearest stop; the card stop only while a tree is chosen.

## A long name in a profile header (2026-10-30)

Hidde: "Migu...rtugal" on a public profile "is heel raar". Middle truncation is for strings whose two ends both matter (file names with a version at the end; SwiftUI TruncationMode.middle, and the Macintosh guidelines Peter Hilton cites at hilton.org.uk/blog/truncate-content-in-context). A person's name is read from its start, so tail is the rule, and profile headers (Instagram, Strava, AllTrails, from memory) let a name run to a second line before cutting. Ours now: two lines, then a tail ellipsis, on a person's profile and on My trees.

## A detail page whose text slides over its photograph (2026-10-30)

Hidde: when scrolling a tree page up, the white page should go over the photograph rather than both moving together. The parallax header: the picture moves at a fraction of the scroll while the content slides over it (Apple Music's artist pages; a common travel-app detail header; vp0.com/blogs/parallax-scroll-header-ui-mobile). Ours (TreeDetail.swift): the hero keeps half the scroll through `visualEffect` (an offset only, no layout per frame), the content is the page's white with 16 point rounded top corners drawn above it. No stretch on pull-down. The map and My trees keep their sheet with stops (Apple Maps); only the look is shared.

## Sharing a tree from a saved list (2026-10-30)

Hidde, on the design page (drafts/invite-and-share-design.html): "voorstel b lijkt me een goeie". A tree on Want to visit is a walk you might take with somebody. AllTrails shares a saved route with its share arrow (support.alltrails.com 360029314591); Airbnb puts one round control in a card's top corner. Ours: on every Want to visit card a white disc with the share arrow (app: top right of the tile; web: beside the save on the photograph, after it in the name row without one), opening the system share sheet with "Shall we go and see this one? <name>, <city>." and the tree's page; on a computer the link is copied. The payoff (A1/A2) and Invite a friend wait for his choice.

**The payoff, built 2026-10-30** (Hidde: "de grote knop met share this tree wel ok", the A1 label "Send it to who was with you" was "gek"): a grey "Share this tree" button (first between the note field and Done; moved under Done the same day, see below), opening the system share sheet with the tree's page. App only: the website has no collect payoff.

**Where the payoff share sits, looked up 2026-10-30** (Hidde: "is dit een verwarrende interactie", "leg er even naast"). Typing a note turns Done into Add note, which left Share between the field and the button that sends it.
- **AllTrails** (support.alltrails.com 40157308718100, as summarised in search; the page refuses fetches): the review flow is finished first, then a separate prompt to tag a friend who was with you, which opens a share flow. Sharing comes after saving, as its own step.
- **Strava** (support.strava.com 221089587; Quick Edit, bikebiz.com 2024): after upload, a Quick Edit screen for audience and notes; sharing is the share icon on the activity, never a button inside the edit form.
- **Untappd** (help.untappd.com 360034123252; AppleVis review): share toggles sit on the check-in screen beside the comment, and the review records people switching them off by accident while writing the comment. The cautionary case.
- **Apple HIG Buttons**: one or two prominent buttons per view, style not size marks the preferred one, and buttons stand close to the view they act on.
- **Conclusion**: no reference puts a share control between a text field and its submit button. The field and its button stay together, and sharing comes after.
- **Ours now** (Hidde: "Ja, verplaats hem"): the note field, then Done or Add note, then the grey Share this tree 12 points under it.

## Taking a tree off Want to visit from the list itself (2026-11-15, looked up, not built)

A reader collected Tāne Mahuta and could not find how to take it off Want to visit (submission 756). The way exists, the filled bookmark on the tree's page (SaveHeart.swift, at once with undo), but the Want to visit tiles carry the share disc where every other list card carries the bookmark (see "A tree in a list" above, and "Sharing a tree from a saved list"), so the list itself offers no remove.
- **Google Maps**: the place's Saved button opens the lists with checkmarks, untick Want to go; in the list, the place's overflow menu has Remove; on desktop, Edit list, then Remove beside each place (support.google.com/maps/answer/3184808, support.google.com/maps/answer/7280933).
- **AllTrails**: the filled save icon on the trail toggles it off (support.alltrails.com 360018931172); no swipe-to-remove found.
- **Airbnb** wishlists: the filled heart on each card in the wishlist removes it (recalled, not re-checked).
- Not found anywhere: a visited or completed item leaving the want list by itself (Google Maps keeps them separate).
- Open question for Hidde: the filled bookmark back on the Want to visit tile (top right, as on every card) with share moved beside it, or an overflow menu with Remove and Share.

## Measuring shares, and the share when a contribution goes live (2026-10-30)

Hidde: "wat kunnen wij doen dat onze gebruikers meer gaan zorgen dat andere deze app ook gaan gebruiken", then "ja" to measuring first plus the pride moment.
- **Tagging**: utm_source, utm_medium and utm_campaign are what Google Analytics reads as a visit's source without setup (support.google.com/analytics, campaign URLs). Ours: every share control, app and web, sends `utm_source=share`, `utm_medium=app|web`, `utm_campaign=<where>` (tree, city, walks, map_card, want_to_visit, collect, profile, your_photo), counts the tap as `share_tapped` (PostHog in the app, the events table and GA on the web), and a visit arriving on such a link is `share_arrived` in the events table, which sees visitors GA's cookie bar hides. App: `Shared` in Kit/ShareTo.swift; web: `at.shareUrl` in Base.astro.
- **Share your photo**: Google Local Guides puts a share on a contribution once it is published. Ours: under "Your photo is on this page" on the tree page, a grey "Share your photo" (app) and a "Share your photo" link beside "See it in My trees" (web), sharing the tree's page. Only once the photo is published; nothing while it waits.

## A tree's photographs by season, and the empty season as an ask (2026-10-31, recorded)

Hidde: under the photographs a choice between the four seasons, spring first, opening on the one there is, so that people set themselves the goal of photographing a tree in all four. Recorded in the browser and the simulator before any design (out/tmp/seasons/):
- **Airbnb, Photo tour** (listing 1061649090427826771, desktop, measured): one row of labelled cover tiles, one per room, the label under the tile in 14/400 ink, tiles 176 x 116 and 16 apart; a tap jumps to that room's photographs. Rooms with nothing are left out; hosts are told to photograph every room. The grouping is the photo tour; the listing's own photo order is unchanged.
- **Google Maps, place photos** (Principe Real Garden and its cedar, Lisbon, signed out): every photograph carries its month ("Photo · Oct 2024"); "+ Add photos & videos" is one tonal pill above the photographs. Category chips (Latest, Menu, Vibe, By owner) appear only for places with many photos and only for categories that have some.
- **Pokémon GO, Deerling's season forms** (Bulbapedia's GO infobox): one large form and the other three small in a row under it, labelled, Spring first; the form follows the season of your hemisphere, so completing the four takes a year or a trip south. The one shipped "collect all four seasons" mechanic.
- Nobody we found draws empty categories as tabs. An empty slot shown as the ask is Google Maps' empty photo tile and our own grey "Your photo here" card (2026-10-25).

What we take: a row of four labelled tiles in Airbnb's shape, Spring Summer Autumn Winter (Deerling's order, Hidde's), the season worked out from the month a photograph was taken (Google's date per photo) and the tree's hemisphere, a filled tile showing that season's first photograph and a tap showing it in the lead, an empty tile as the add control. Designs in the artifact of 2026-10-31 (claude.ai/artifact/RWGBdmjsTgihSvJ1k9NT7W); nothing built until Hidde picks.

**Hidde, same day:** "dit is natuurlijk alleen relevant voor bomen die seizoenen doormaken", so the row is for deciduous trees only (the species' `habit` in data/phenology/, else the genus; about 2,420 trees outside the tropics, 830 with a photograph); evergreen, unknown and tropical trees keep today's page. He then asked whether the Add a photo pill could go into the row, and after seeing it reversed that the same day: "i honestly prefered add a photo where it was placed before - it makes sense that you see that first and only then the option for seasons also". So the pill stays on the photo's footer line where the 2026-10-25 entry put it, the season row sits under it, and an empty tile also opens the same Add a photo flow as the pill. That knowingly sets aside the 2026-10-25 "never two controls for one action" for this row; his call. Non-seasonal trees keep only the pill, as today. Then he asked whether the row belongs above the title or under Years old and Girth: decided under the facts on phone and app (Hidde: "op mobile web zit het wel in weg ... en ook bij een landscape foto"), as its own block "Seasons" with a "2 of 4" count, the same heading and count on desktop (there in the right column between the map and the story: the photo column is sticky at 76 and, with a portrait lead, 838 tall, so a row under the photo never comes into view on an 860-high laptop; measured in the live page 2026-10-31). The goal is shared, never personal (Hidde: "het idee is dat alle bomen te zien zijn voor iedereen in alle seizoenen niet dat je het alleen persoonlijk verzamelt"): the tiles show every visitor's photographs and the count is the tree's, with no personal season collection in My trees, keeping his 2026-10-13 A2 (nothing between photo and name) and following Google Maps (name and details first, then a Photos block); a tap there opens the photo in the viewer instead of jumping up. Built the same day (site/src/lib/seasons.ts, TreeDetail.astro, TreeDetail.swift seasonsRow): with a landscape lead the desktop row sits in the left column under the facts, as on the phone; with a portrait lead in the right column between the map and the story. The empty tile of the season it is now carries a camera and "Now" on moss; the season comes from the photograph's month (taken_month, readers' from taken_at), meteorological and flipped south of the equator.

**2026-12-22, one order on every surface: seasons, your photographs, story** (Hidde, shown the iPhone both ways: "doe de seizoenen boven bij beide en hou gelijk"). The iPhone already stood this way; Android and the website had the story first. Held by qa check_the_seasons_stand_above_the_story().

## Recent searches under the empty search field (2026-11-04)

Google Maps, Instagram and Apple Maps all list recent picks under an empty field, newest first, a cross per row and a way to clear them all, tied to the account (from memory, drafts/design-2026-11-04 section 2; Hidde approved it: "i like all your proposals please build"). Ours: a Recent head with Clear all at its right end, at most five rows, a clock in front (SF Symbol clock.arrow.circlepath, Phosphor clock-counter-clockwise), the name and the grey sub line the result rows draw, an x behind; under it the empty screen as before. Only what was picked is recorded (city, country, species, tree, real town), never typed text; signed in only, kept in table recent_searches and nowhere on the device (hard rule 11), so signed out the screen is unchanged; older than 90 days is never shown. Same table and keys on both surfaces: Kit/RecentSearches.swift with Screens/MapSearch.swift, and site/src/lib/search-form.ts for every search field on the website.

## A results list over a map, Airbnb's way: the Map pill and the count bar (2026-11-10, build 42)

**Reference: Airbnb's app**, from Hidde's own screenshots of 2026-11-08 ("er zit veel loze ruimte boven in de lijst als je hem naar boven scrollt - zullen we Airbnb nadoen"; LOG.md that day), with the floating Map toggle over a detented list confirmed in public teardowns (goodui.org's Airbnb listing test; airdev's floating map search page). Airbnb's list at full height is the page: it starts right under the search bar, with no grip and no count above it, and a floating dark "Map" pill at the foot brings the map back. Collapsed, the list is one bar ("Over 1,000 homes") at the bottom of the screen and the tab bar is gone, so the map has the whole screen; a tap or a swipe on the bar brings the list and the tab bar back.

**Ours, app** (BottomSheet `sheetResults`, MapTab, Navigator.mapTakesScreen): the map tab, and so every city and country map, since they are the map tab. At full the grip and the count strip fold away with the sheet, frame by frame, and the sheet covers the map behind the field too; the list begins under the field. The Map pill (`back-to-map`) drops the list to a new lowest stop, `.bar`, the grip and the count only, sized from the header; the tab bar hides there. A tap on the bar (`sheet-show-list`, "Show the list" to VoiceOver) raises it to half and the tab bar returns. The opening peek, count plus the top of the first photograph (Hidde, 2026-08-22), stays; the bar sits under it. My trees keeps its stops. This reverses Hidde's 2026-10-10 and 10-13 rulings that kept the empty strip at full as the grip back down: the pill is that handle now. **Web** (/explore, `.panel[data-results]`, style.css; sheet-js.ts `sheet-map-pill`): at full the sheet reaches the bar, its corners square, grip and count go, the first heading 37 under the field; the floating Map pill (UIStrings.mapPill, every language) returns it to the peek. The web has no tab bar, so no count-bar stop.

## One app on iPhone and Android: what is the same, what follows the phone (2026-11-10)

Hidde: "waarom zijn alle lettertypes en iconen anders maak het zo veel hetzelfde", then "hoe gaan concurrenten hier mee om". Looked up:
- **Airbnb's Design Language System** (airbnb.design/building-a-visual-language; design.google/library/airbnb-invites-you-in): one set of phone components for iOS and Android, so one visual language, including replacing Android's left navigation drawer with the bottom tab bar both platforms now share. Explicitly kept per platform: "conventions on important elements like navigation, system iconography, contextual actions, and interactions". Their map button has a shadow on Android and is flat on iOS (UXPin's comparison).
- **Instagram, YouTube**: a brand's own glyph (Instagram's paper plane for share) is the same on both; a standard system sign (share, overflow ⋮, back) takes the platform's form (medium.com/@berryverylucky, the share icon by platform).
- **AllTrails**: no reliable side-by-side found.

What we take, pending Hidde's word on the system signs: brand, type, colour, layout, cards, sheets, tab bar and all motion as the iPhone's; back, share and the overflow menu, and the system's own reflexes (Android's overscroll stretch, a clipped ripple), in Android's form.

Lesson for the parity file: a difference listed as forced by Android needs a source. Two were not forced: Sign in with Apple (the website already signs in with Apple over a plain OAuth redirect) and glass behind bars (Android 12+ blurs).

The launch (2026-11-11, Hidde: "heeft android een ander splashscreen?"): Android 12 and later always draw a system splash with the app's icon on a plain ground, held until the first frame (developer.android.com/develop/ui/views/launch/splash-screen); Airbnb and Instagram show their icon there. So the splash is Android's and everything around it the iPhone's: the ground of its generated launch screen (white, black in dark), our own icon, the same ground behind the first frame so there is no flash, then the cover with its 2.4 s and 0.4 s fade, and the location question only after it (themes.xml Theme.AncientTrees.Starting, androidx core-splashscreen).

## Your own trees on a public profile, and "Approved" on the ones we took in (2026-11-12)

Hidde, 2026-11-12: two collections, ours and each person's own; their own trees always online on their profile, only odd photographs moderated; the design with "Approved" approved the same day (preview/inspect/approved-mock.html, measured on the live profile).

- **iNaturalist** (inaturalist.org/pages/geoprivacy, read 2026-09-02; this entry 2026-11-12 from that reading, the site sat behind a Cloudflare check on the day): every observation is public with its location by default; the observer may set it Obscured or Private, and only threatened taxa are obscured automatically. Research Grade marks the confirmed ones.
- **Strava** (support.strava.com, Activity Privacy Controls): an activity is public with its map; map visibility is a separate per-activity choice.
- **Google Maps**: "Approved" on a contribution it accepted, our word since 2026-10-09.

**What we do:** a public profile shows the person's own trees beside the trees they collected, with their pin. **No per-tree hide switch** (designed the same day, preview/inspect/hide-spot-mock.html, and dropped by Hidde: "het hele idee is dat mensen bomen gaan bezoeken ... een probleem dat er niet is, en het gaat ons informatie kosten die we nodig hebben"); the Public profile switch is the way out, as it was. Where iNaturalist and Strava offer it, they serve records of where a person was; ours are trees for others to walk to. A tree they added that we took into the map carries "Approved" top-left on its tile: the app's MineCard capsule (moss fill, white seal-check), at the size and inset of the city pill (600 10px/16px, padding 3px 7px, 6px in). Their own-only trees carry no label. **The label sits on the approved tree, never on the one we did not take in** (Hidde, 2026-11-12, "Ja, Approved houden", after weighing the other way round): a mark on the not-approved tree would be a public "turned down" on somebody's profile, against the 2026-10-08 rule of saying nothing about a wait or a no, while Approved is the reward that counts toward the north star (Local Guides, iNaturalist's Research Grade). "Your tree" stays on your own view only. Our catalogue trees they visited look as before. The 2026-09-02 entry's reading that a person's own position never travels was ours, not his, and is replaced by this one. supabase/approved-on-profiles.sql. **The word and the seal changed on 2026-11-30: see "First find" below.**

## First find: the mark on a tree a reader found and we put on the map (2026-11-30)

Hidde, 2026-11-30: a tree a reader found that did not exist on the map yet is "het hoogst haalbare"; it gets a gold mark with a glow and a light animation, replacing "Approved". After three designs (drafts/design-2026-11-29-first-finder/), five gold variants and four green-with-gold ones, he chose G2b ("Ja, bouw het"): the moss capsule as before, white letters, the seal gold (Brand.gold, #D9A13F) with a white tick, glinting now and then.

- **Geocaching** (geocaching.com/blog/2014/11/how-to-claim-a-geocaching-ftf-first-to-find, project-gc.com/w/FTF): "FTF", First to Find, the best known word for exactly this; a community game, no official mark.
- **Strava** (support.strava.com, Local Legends; dcrainmaker.com 2020-06): gold means the top (the KOM crown, the Local Legend laurel), small, beside a name, a different mark for each kind of honour.
- **Google Maps Local Guides** (support.google.com/maps/answer/6225851): extra points for being first to add a place; the Trailblazer badges.
- **iNaturalist** (forum.inaturalist.org "Label observation as an iNat First"): "1st observer" as a small label, per area.
- **Small gold marks are flat** (X's gold check, Apple's small award glyphs, from our own knowledge): the smaller the mark, the less gradient; the shine comes from motion. A four-band gradient read as grain at 10 pt.

**What we do:** "First find" (not "First finder": the tag sits on the tree, so it names the tree; not "Discovered": the neighbours knew the tree) on the tile in a person's collection and on their public profile, beside the name on their own tree's card, and as the heading of the note on the tree's page ("You put this tree on the map, so everybody can find it.", which replaced a sentence about our check). The one tag on a tile: a photograph a person added to one of our trees, a visit and a tree only they have carry none, because a tag works only when it is scarce (Strava crowns only the best time) and their own photograph on the tile already says they were there. A future points ladder (find and add, a new season, the first photo, another photo, a correction, a visit) belongs on the profile as counts; only its top rung is on a tile. The glint: every 3.6 s the seal grows to 1.2, turns 12 degrees and glows for a second; still under Reduce Motion (iOS), Remove animations (Android) and prefers-reduced-motion (web). In the Feed it stands top left in both looks, one by one and the grid (Hidde, 2026-12-27: the website's grid had it, the phones' grid, which the Feed opens on, did not); on a grid tile at the collection tile's size, clear of the save. FirstFindPill and FirstFindSeal in CollectedTile.swift, ui/FirstFind.kt, `.ff-seal` in style.css.

## A tree you saved, on every map (2026-11-12)

Hidde, 2026-11-12: "als ik bomen bookmark dan krijgen de pins geen icoon op de kaart", and "ik sla bv nu 4 bomen op in frankfurt en zou op de stadspagina wel in een oogopslag willen zien welke 4". Looked up:
- **AllTrails** (support.alltrails.com, "Updated Explore Pins", read 2026-11-12): saved trails and completed trails show directly on the Explore map; a trail saved to any list wears a heart icon, a completed one a checkmark. Saving stays on the card (the heart, formerly a bookmark).
- **Google Maps** (blog.google, "Keep track of your favorite places", 2017; support.google.com/maps/answer/7280933): icons for places saved to lists appear on the map itself, each list its own icon (Favourites a heart, Want to go a flag, Starred a star), and they show even where other places are left off; each list can be hidden from the map.
- **Airbnb**: no published description of how a wishlisted listing looks on the map; not used.

**What we have:** the app marks a saved tree with a small white disc and a red bookmark top right on its pin (TreeMap.swift `pin(favourite:)`, Hidde 2026-08-27), the collected tick bottom right, the ticket bottom left. The website's city map has the same corner since 2026-10-15 (city-map-script.ts `.pin-fav`, lit by `atPaintPinFaves()`), but only on a full pin: a tree that does not fit within PIN_DISTANCE becomes a dot without corners, and on Frankfurt at a phone's opening zoom 17 of 28 trees are dots, so two of four saved trees showed nothing (checked live 2026-11-12). The explore and country maps (map.ts PINS_JS) carry no mark at all; there the saved state reaches only the card and the Saved filter (map-filters-js.ts). My trees draws saved trees hollow. A first reading of this entry said the web had no mark; that was wrong.

**What the references say to do, pending Hidde's yes on the mock (preview/inspect/saved-pins-mock.js, pasted into the live Frankfurt page):** a saved tree always takes a full pin first and stands on top, never a dot under a neighbour (Google shows saved places where it leaves others off), so four of four saved trees show at a glance; two saved trees on almost one spot overlap until zoomed in, as on Google Maps.

**Why the corner is red, and three redesigns (2026-11-12).** Hidde: "waarom is dit icon rood". The corner was a heart on 2026-08-27 ("a heart is red in every app"); it became a bookmark on 2026-10-15 and kept the red, while the saved bookmark on the cards is moss (rgb 74,107,42, read live). Looked up for the shape: Google Maps changes the saved place's whole marker to its list's icon and colour (support.google.com/maps/answer/7280933, blog.google 2017; colours per list from a third-party page only); AllTrails puts a heart on the pin (support.alltrails.com, Updated Explore Pins); Apple Maps marks guide places on their icon (anecdotal, r/applemaps); Airbnb publishes nothing on it. Shown to him as A (same corner, moss), B (the whole pin solid moss, a saved dot filled), C (a bigger moss disc with a cream bookmark, also on the dot); his choice pending.

**Solid moss means selected (2026-11-12).** A tapped city pin already turns solid moss, grows to 50 px and casts a shadow (read live: `.pin-tree.active`), as Airbnb inverts the chosen pin; so a saved state can never be a solid pin, or saved and selected read the same. Hidde found every badge option "rommelig" with the ticket beside them; the second set shown: 1 one moss corner for your state (collected wins over saved, the ticket moves to the card), 2 the same plus the ticket corner, 3 a pale-filled, thicker-ringed pin for saved with the tick as the only corner. Moving the ticket off the pin would reverse his 2026-08-24 ruling; his choice pending.

**Looked at, not read (2026-11-12, Hidde: "heb je google maps of airbnb gecheckt").** Google Maps web, Frankfurt Grüneburgpark, signed out: every place is a coloured disc with a FILLED white symbol inside and nothing in its corners; a chosen place becomes one big red teardrop. Saved places take their list's icon as that symbol (help pages above), so Google swaps the symbol rather than adding a badge. Airbnb web, Frankfurt, signed out: price pills, the chosen pill inverts, the heart lives on the card, not on the pill; a saved pill could not be seen without an account. Lesson: a 15 px corner makes any line icon look thin next to a filled one (Hidde: "het vinkje is heel dun vs bookmark"); inside the pin at 18 px the bold check matches the species line. Third set shown: 1 the symbol swaps (bookmark or tick instead of the tree, done wins, ticket to the card), 2 the same on a pale pin, 3 one big corner.

**Built (2026-11-12, Hidde: "Ja, bouw het"):** all three corners a white disc with a shadow and a filled icon (moss bookmark, moss check-circle, blue ticket), on the web city map and the iPhone pin; a saved tree takes its full pin first and is never a dot (city-map-script.ts updatePins; TreeMap.swift priority -200000, never `mini`). Android follows before its first release.

## The words somebody types with a photograph (2026-11-15, looked up)

Hidde, after finding that the text readers send with a photo shows nowhere as a note: "wat doen concurrenten wat is beter". Our app has two fields: the text with a photo (sightings.note, read by us, quoted into stories) and the note field on the payoff after collecting (tree_notes, public under "From people who stood here"). The 2026-10-24 entry above meant them to be one ("At collect time ... 'What did you see?', the same note"); built, they are two.

| Product | Text typed with a photo | Where it shows | Read |
|---|---|---|---|
| Google Maps | a caption on the photo (since April 2026 Gemini drafts one, a custom caption stays possible), or the photo inside a written review | public, with the photo or as the review, under the name | techcrunch.com/2026/04/07/google-maps-can-now-write-captions-for-your-photos-using-ai; support.google.com/maps/answer/9678350 |
| komoot | after an activity it asks per Highlight for a rating and, optionally, "a tip or photo" in one step | the tip public on the Highlight with the name, the photo public on the map | support.komoot.com/hc/articles/10364710659994; komoot.com/help/highlights |
| AllTrails | photos to the gallery carry no caption; text goes in a review, which may carry photos | the review public on the trail | support.alltrails.com articles 360019244491 and 360018930652 |
| iNaturalist | the observation's description ("notes") | public on the observation beside the photos | inaturalist.org/terminology/description |

What they share: words typed with a photo are never private; they appear as the person's public text on the place. None keeps a second, hidden field.

Undecided by Hidde as of this date. The nearest fit for ours (one note per person per tree, the komoot tip shape): the text with a photo of a tree we already map becomes that person's note on it unless they already have one; on a new tree the words stay the quote in the story, so the page does not say them twice; and the field says plainly that what is typed shows on the page.

## Saying a photo will be public before somebody adds it (2026-11-22, from memory, not re-read)

A reader added four holiday photos through "Add a tree", whose line said only "add it to your collection", and asked for all of them to come down. Google Maps says it in one short line where you post ("Posting publicly"), and Instagram's verb is "Share"; neither explains in a footnote. Ours: the + sheet opens before every upload on both phones, so its one sentence carries it with "share" (Hidde chose the words): "Photograph a tree to add it to your collection and share it on the map." and, on a tree's page, "Share your photo on this tree's page." The website's photo field says "They're shared on the tree's page."

## A mistyped email address (2026-11-16, looked up)

Hidde, after the Guardian weekend's sign-up mails bounced on mistyped addresses: "can we give a warning before sending", then "check conventions how to tackle this more thoroughly".

**References.** mailcheck.js and its forks (mootools.net/forge/p/mailcheck; Mailcheck++ README on cdn.jsdelivr.net/gh/gartenkralle/mailcheck-plus-plus), used on sign-up forms for a decade: when the part after the @ is a letter or two off a known provider, a line under the field says "Did you mean ...?" and a tap puts the address in; it never refuses an address. A Drupal module page cites a vendor reporting about half fewer bounced confirmation mails (the vendor's own claim). Sign-in by link (Slack's help, slack.com/help/articles/212681477; Medium and Notion from use): the check-your-inbox step names the address the link went to, and the way back is to enter the address again.

**What ours does, two layers, web and both apps.** (1) Under the field, "Did you mean <address>?" with the address as the tap target, for a domain one or two edits off one in data/email-domains.json (one edit for six letters or fewer, never on a tie, never for a listed domain: mail.com and me.com are real). The first Send with a suggestion showing holds once so it is seen, because on a phone the tap on Send is the blur; the second Send goes out as typed. (2) The check-your-inbox step shows the whole address (/account used to mask it, which hid the typo) and "Use a different address" goes back to the field with it filled in. A typo before the @ only the person can see, which is why (2) exists. Not done, Hidde's call: tidying bounces out of his inbox.

**Layer 3, a hard stop (2026-11-18, looked up).** Hidde, after a welcome mail to "hoymail.com" (signed up 07:45 on 11-16, before layer 1 existed) sat retrying for a day: "it doesnt stop people from making the mistake". The convention for a hard stop is a mail-server lookup at sign-up: a domain that can receive no mail is refused with a clear message (sign-up validation guides, e.g. emaillistvalidation.com "Email capture form best practices", suped.com; WorkOS "why regex isn't email validation" warns that no MX alone is not proof, since mail falls back to the A record under RFC 5321). No service was found that mails a guessed address after a bounce; the after-the-fact pattern is a banner for a signed-in person (Kajabi, Recollective, Groups.io, X), which a person who never got the link never sees. hoymail.com has no MX but does have an A record, so the plain lookup lets it through. Ours, in the Send Email hook (supabase/functions/send-email): refused when the domain has no mail server AND is a typo of a listed provider by layer 1's rule, or resolves to nothing at all; a lookup that errs or takes over 2.5 seconds lets it through. Every surface sends through the hook, so old app builds are held too. The web says "That address can't receive mail." with the "Did you mean" line under it; the apps show their could-not-send line beside the suggestion until a build carries the same sentence. A refused sign-up leaves no account (Supabase rolls it back). Not caught: a typo domain that does have a mail server (some are held by squatters and take the mail).


## Tapping somebody's profile picture to see it bigger (2026-11-16, looked up)

Hidde: "it would be nice to click on a profile picture of a public profile to make it bigger - please benchmark this flow".

**References.** WhatsApp (a contact's photo in Contact info opens full screen on black, the whole photograph, name in the top bar, back to close; 9to5google.com/2024/03/13/whatsapp-block-screenshot-profile-pictures confirms the full-screen view). LinkedIn (a tap on a member's photo opens it enlarged; unofficial how-tos only, e.g. techcult.com/how-to-download-linkedin-profile-picture). X and Facebook from use, not read: X grows the circle to screen width on black, Facebook opens its normal photo viewer with the whole picture. Instagram: a tap on somebody else's picture opens their story or does nothing; sources disagree on long-press, none of them Instagram's own (view-ig-story.com, techwiser.com). Strava: nothing found on enlarging (support.strava.com "Viewing Activities": the picture is a link to the profile). AllTrails and komoot: not found, no source. Shared by all that open it: full screen on black, a close control top right, drag down to close, pinch to zoom. With no photograph, only a letter, nothing opens anywhere.

**What we copy**: the WhatsApp and Facebook form, through the photo viewer the three surfaces already have for tree photographs ("Opening a photograph at full size", 2026-09-03): the whole picture uncropped, X and drag down to close, Escape on the web, pinch on the phones, no credit line (it is the person's own picture). The circle form would be a second viewer for faces alone. A letter avatar is not a button. Your own picture on My trees stays as it is.

## A tab bar on Android (2026-11-17, measured on a real phone)

Hidde, on his Galaxy S21 Ultra with the first Android build: our floating capsule "voelt als iOS specifiek"; after the side-by-side: "volg maar gewoon polarsteps en alltrails". The iPhone's capsule is Apple's iOS 26 tab bar, a system control, so by Airbnb's line ("One app on iPhone and Android") Android takes Android's.

- **AllTrails** (Android, screenshot on his phone, Explore): docked to the bottom edge, full width, white, 56 dp above the system bar; five items, each an outline icon over a word (Explore, Saved, Navigate, Activity, For you); the chosen one a filled, darker icon, no pill.
- **Polarsteps** (Android, same phone, Me): the same bar, 56 dp, white, five labelled items (Me, Guides, Activity, Notifications, Explore); the chosen one in the brand red with a filled icon, no pill; a red badge for unread.
- **Material 3** (m3.material.io navigation bar; 9to5Google 2025-05-14 on Expressive): docked, 80 dp baseline or 64 dp "flexible", a pill indicator behind the chosen icon. The two apps people use beside ours keep the older 56 and no pill, so we copy them, not the spec.

**Ours on Android (ui/TabBar.kt):** docked, full width, the ground colour, 56 dp above the system bar and the ground running on behind the system's buttons; Map, Discover, My trees and the camera as a fourth item with "Collect" under it (every item on a docked Android bar has a word); the chosen place in moss with a filled glyph and a semibold word. The iPhone keeps its capsule.

## A bottom sheet on Android (2026-11-17)

Hidde, on his Galaxy S21 Ultra (Android 14, three-button navigation), after the tab bar: platform controls take Android's own form, as AllTrails and Polarsteps do on Android. Our short sheets (sign in, Add a tree, the rating question, the location question, early adopter and every BrandSheet) floated as iOS 26's card: 8 in from each side, every corner round, an X top right. That card is Apple's system sheet, so by Airbnb's line ("One app on iPhone and Android") Android takes Android's.

- **Material 3** (m3.material.io/components/bottom-sheets): a modal bottom sheet is attached to the bottom edge at the full width (up to 640 dp), only its top corners round (extra large, 28 dp), a drag handle at the top, a scrim behind; it closes by a swipe down, the system back or a tap on the scrim. The guidelines show no close button on a sheet with a handle; Compose's ModalBottomSheet (material3 1.4) draws it this way and runs its ground behind the navigation bar, padding only the content.
- **Google Maps** (Android, from use): the share sheet and a place's sheet are docked, handle on top, no X on the share sheet; back closes them.
- **AllTrails and Polarsteps** (Android): their sheets stand on the bottom edge, as the tab bar does (entry above).

**Ours on Android (ui/Sheet.kt AppSheet):** every fitted sheet docked, full width, top corners 28, our own cream handle (BrandSheetHandle) and our light scrim, the ground under the system's buttons or gesture bar and the content above them (Material's own insets). No X on BrandSheet, the sign-in sheet or the collect intro: swipe, back and the scrim close them. The collect steps that hold a photograph keep their X, because that is the one control that asks before throwing work away (2026-08-29), and full-height sheets keep their own rows. Colours, type, copy and the spacing inside each sheet are the iPhone's, as before. The iPhone keeps its card and its X.

## Forms, page titles and lists on Android (2026-11-17)

Hidde, on his Galaxy S21 Ultra after the tab bar: the rest of the iPhone's system controls take Android's form too, as AllTrails and Polarsteps do on Android (Airbnb's line, "One app on iPhone and Android"). Four of them, each a system control on the iPhone, so each phone takes its own.

- **A form's header.** Material 3's full-screen dialog (m3.material.io/components/dialogs, "Full-screen dialogs"): a close X at the leading edge, the title left-aligned beside it, the confirming action as a text button at the trailing end ("Save"). Google Calendar's new event and Contacts' new contact are drawn so. The iPhone's is Apple's modal navigation bar: Cancel and Save in capsules round a centred title.
- **A pushed page's title.** Material 3's small top app bar (m3.material.io/components/top-app-bar): the back arrow plain in a 48 touch target, the title left-aligned right after it, 64 tall. Google's Settings, Contacts and Play Store draw it so. The iPhone's is iOS 26's inline navigation bar: a round glass back button and the title centred.
- **List rows and section headers.** Material 3 lists (m3.material.io/components/lists) and Google's own Settings: a row that opens something carries no chevron, its ripple says it is a button; a section header is the same words in sentence case, small, in the brand colour. The iPhone's is the inset-grouped list: a chevron at the end of every row that opens something and small grey UPPERCASE headers. What keeps a glyph on Android too: a row that opens a menu (up and down), a row that leaves the app (the arrow up and to the right), and a link inside running text ("See all", the species line on a tree page), as Google's Play Store keeps its arrow on "See more".
- **Text fields.** Material 3's outlined text field (m3.material.io/components/text-fields): the label inside the outline, floating up into it on focus or once there is text, the value left-aligned; a choice from a list is a read-only field with a down arrow (the exposed dropdown, m3.material.io/components/menus). The iPhone's is Apple's contact-card row: the label left, the value or a grey prompt right-aligned in the same row.

**Ours on Android now:** every form and every sheet with a title row goes through one bar, SheetNavBar (ui/Settings.kt): X, title left, the action as a moss text button; the X keeps the word it replaces (Cancel, Close, Done) for a screen reader and the walks. Edit profile, Feedback and Tell us (Send moved from the foot of the form into the bar), the own tree's field editor, Sources, Delete account and the country, species and merge choosers. Every pushed page goes through PushedBar (same file): species, a collection, Settings, Privacy settings, Find people, a person, a tree's map, a shared tree. Settings, Discover's index rows and a place's ambassador and Plus rows lost their chevrons; section headers (Eyebrow in ui/TreeRows.kt, the choosers' headers, Feedback's) are sentence case in moss. Edit profile's Name and Country and the Feedback and Tell us fields are outlined fields (FormField, ui/Settings.kt), moss when focused, at our 12 corner. Brand, type, colour and copy stay ours; the iPhone keeps all four of its own. data/android-parity.json `_android_forced` lists each.

## Blocking or reporting somebody, from their own profile (2026-11-22, looked up)

**AllTrails** (support.alltrails.com 360019244871, read through its help-centre JSON): in the app, open the person's profile and tap the "..." overflow menu, then "Remove follower" or "Block user"; on the website, "Block" under their profile image. Your blocked list is managed in Privacy settings. The same article: on your own profile "Click the number next to 'Followers'" to open the list, so the counts are buttons. **Instagram** (help.instagram.com 426700567389543, "Blocking people"; the path, the ... on the profile with Block and Report, from memory, the article text would not load). **Apple App Review Guidelines 1.2** (read 2026-11-22): an app with user-generated content needs a way to filter objectionable material, a way to report it with timely responses, "the ability to block abusive users", and published contact details.

Ours: Report and Block sit only behind the ... on a row in Find people (People.swift); a person's profile (PersonProfile.swift, web /profile?u=) has no menu, and another person's follower counts are plain text. Gap list: drafts/convention-gaps-2026-11-22.md rows 3 and 4. **Counts built 2026-11-22** (Hidde: "4 ja"): another person's numbers open their Followers or Following list on all three surfaces (Route.followListOf with PeopleView `owner`; Android Page.People `owner`; the web profile's `.pp-count` buttons into a Sheet); you are a row on their list, without Follow; signed out, it asks you to sign in. **Block and report on the profile built 2026-11-22** (Hidde: "Ja, bouw het"): the ellipsis top right of a person's profile opens the same menu Find people's rows open, one version per surface (iOS `PersonActions` in People.swift, Android `PersonActions` in ui/People.kt), and the website's profile got it too (it had no report or block at all): the same three sheets, the same English reasons into `reports`, `blocks` with the trigger that ends following both ways. Not on your own profile; signed out, it asks you to sign in.

## Back on a phone closes what is open first, on the web too (2026-11-22, tested ours, references from memory)

Android's system Back and the browser's Back dismiss the topmost thing before they leave a page: Instagram's web opens a post over the feed under its own address so Back closes it, Google Maps' mobile web and Airbnb's mobile web close the open panel or photo tour (from memory). Ours, tested live on /london/totteridge-yew at 375 px: with the photograph open, Back left the site page altogether; no sheet or viewer writes a history entry. Gap list row 1. **Built 2026-11-22** (Hidde: "1 ja"): lib/overlay-sheet-js.ts gives every modal `<dialog>` its own history entry when it opens, Back closes the top one, and a dialog closed any other way hands its entry back, so the next Back still leaves the page. Tested on the live tree page by injecting the script.

## Everyday reflexes on a phone: pull to refresh, a long press on the map, double tap on a feed photo (2026-11-22, mostly from memory)

- **Pull to refresh** on every feed and profile (Instagram, Strava, AllTrails; from memory, Apple's "Refresh content controls" page no longer loads). Ours: Discover and Find people; **since 2026-11-22 also a person's profile and Activity** (Hidde: "5 ja"), iOS `.refreshable` and Android `PullRefresh` (ui/Activity.kt). Not on My trees: it is a sheet over a map, where pulling down lowers the sheet, as in Google Maps and AllTrails, so the two gestures would fight.
- **A long press on the map drops a pin**: built 2026-11-22, see "A dropped pin" below.
- **Double tap on a photo in a feed gives it a heart** (Instagram, from memory). In a full-screen viewer double tap zooms (Apple Photos), which ours does and keeps. **Built 2026-11-22** (Hidde: "2 sounds good"): on the visitor feed, iPhone (`doubleTapHeart`, Kit/PhotoLikes.swift), Android (`Modifier.doubleTapHeart`, ui/PhotoLikes.kt) and the website's visitor tiles (`data-dbl-heart`, photo-likes-js.ts). Gives only, never takes back; a white heart pops over the photo; signed out it asks; the single tap still opens the tree a moment later, Instagram's trade.
- **Tapping the tab you are on again** (Instagram, Strava; from memory): **built 2026-11-22** (Hidde: "3 makes sense"): Map lets a chosen tree or pin go and comes back to where you are, as its locate arrow does; My trees scrolls its list up (`sheetScrollTop` in BottomSheet.swift, `scrollTop` in MapSheet.kt). The website has no tab bar.
- **Long-press menus**: Apple HIG Context menus (read 2026-11-22): the most likely commands only, "Support context menus consistently throughout your app", and every item also reachable in the main interface. Ours has none anywhere, which is consistent rather than wrong.

Ranked with the rest in drafts/convention-gaps-2026-11-22.md. None built.

## Editing your own profile from your photo, name and flag (2026-11-22, looked up and from memory)

Hidde, finding the web harder than the app: "Waarom niet gewoon zoals in de app: dat je op je profielfoto of naam kan klikken, of de vlag, en dat dat edit-scherm naar boven komt", turning down a full-width Edit profile button as "een hele grote knop in prime space", and then the camera badge on the photo ("is dat cameratje nodig?").

**References.** AllTrails: "Tap your profile image at top right", then Edit profile (support.alltrails.com 4409900896148, looked up 2026-11-22 by the convention-gaps session). Instagram and Polarsteps: a tap on your own picture changes it, with no badge on it (from memory; help pages would not load). Everyone sends your own name, tapped anywhere, to your own editable profile rather than the view a stranger gets (from memory). Our own app since 2026-09-27: Collect.swift opens ProfileEditor from the photo and the name.

**Ours, web and both apps.** On your own profile your photo, your name and your flag open Edit profile, the one sheet (components/ProfileEditor.astro on the web, also opened from Settings' card; ProfileEditor.swift in the app). No button, no camera badge; on the web a hand and a slightly darker photo or an underlined name on hover. Your own name anywhere else (a tree page's note or photo, Activity, a follower list) opens your own profile: /profile?u=<you> sends you to /account, and the app switches to My trees. Settings' "See your public profile" still shows the stranger's view (view=public on the web).

## A dropped pin (2026-11-22, looked up and built)

Hidde: "1 sounds cool but the interaction is quite specific and delicate, can you build it exactly as them?"

**Apple Maps** (support.apple.com/guide/iphone/iphfa7286b57, read that day): "Touch and hold the map until a pin marker appears"; "Only one pin appears at a time"; the card carries Share "at the top of the card", directions, Move (drag the map to refine) and Pin (save). **Google Maps** (support.google.com/maps/answer/18539, iPhone, Android and computer pages): on a phone "touch and hold an area of the map that isn't labeled" drops a red pin and its card shows the coordinates; on a computer "right-click the place or area. A pop-up window appears", the coordinates at its top. Adding a missing place is documented through Contribute, not the pin (answer/10010575).

**Ours, on all three:** touch and hold open map (right-click on a computer); a hold on a tree does nothing, as Google's "isn't labeled". One red pin, standing above our tree pins (iPhone: an annotation view drawn with SF Symbols' mappin.circle.fill on a point, Apple's look; Android and web: MapLibre's own marker in red). A firm tap of the phone as it lands. The card in the same slot and header as a tree's (Apple Maps' place row: Share left, "Dropped pin" with the coordinates under it, five decimals and selectable, a cross right), then **Add a tree here** (our missing place) and **Directions**. On the website the card is Google's pop-up at the pin. A tap on open map, the cross, Escape, Android's back or lowering the sheet takes the pin away; choosing a tree does too. Share sends our own map at the spot (/explore#map=17/lat/lng). Add a tree here opens the add flow; on the phones its place map opens at the pin when the photo has no location of its own (a GPS fix still wins), on the website the coordinates fill the form's Where. Not copied: Apple's Move and Pin (saving a spot), because a spot is not a tree; the add flow's place map is where a spot is refined. Files: Screens/DroppedPin.swift, TreeMap.swift `onLongPress`, ui/MapTab.kt `DroppedPinHeader`, map/TreeMapView.kt, site/src/lib/tree-map-js.ts. data/map-parity.json.


## A feed tab (2026-11-26, references from the approved design)

Hidde asked for the visitors feed as a tab of its own, then approved the design (drafts/design-2026-11-26-feed/feed.png, "niet slecht"). The references, as screenshotted beside it: **AllTrails** makes Community its own tab in the bottom bar (Explore, Community, Navigate, Saved, Profile). **Strava**'s Home is a feed: one post per activity, avatar, name and time on top, the content under it, kudos and comments in a row below. **iNaturalist**: an observation is the person and the date above a whole photograph, the species under it. **Polarsteps**: a step is the photograph with place and date on it, the words under it.

**What we do:** a Feed tab third in the bar (Map, Discover, Feed, My trees; the camera stays on its own disc). One post per thing a reader put live, newest first: face, the public profile's name (else "A visitor"; a tap opens the profile, signed out it asks for a sign-in), "added a new tree" or "photographed a tree" and how long ago; the whole photograph at 4:5 with the place pill bottom left and First find top left on a tree somebody added (the tag the same tree wears in a collection and on a profile, at the place pill's size; Hidde, 2026-11-30, was "New on the map"); the tree's name and its story's first sentence (two lines, only when the phone's catalogue knows the tree); then heart (only a visitor's photograph on one of ours, the existing photo like), save and share, Instagram's and Strava's row under the picture. Chips Everyone, Following, Near you (100 km) under the title, AllTrails' filter chips. In the list, 20, a hairline over the full width (Brand.hairline), 20 between posts (Hidde, 2026-11-30, "Yes, build B", design drafts/design-2026-11-30-feed-separation/: with the save on the photo a post ends on its story and the next name read as the last post's; Threads, X and Strava dark draw the line, Strava light, Facebook and LinkedIn a grey band, which was too heavy beside photos with rounded corners); the grid keeps its 28. Endless by the server's keyset paging, pull to refresh, tapping the tab on the tab scrolls to the top. Every post from public.feed() (supabase/feed.sql), never the catalogue, so a tree the judge put live a minute ago is there and opens from the post itself. Files: iOS Screens/Feed.swift and Kit/FeedPosts.swift, Android ui/Feed.kt and account/FeedPosts.kt; Discover's "New from visitors" stays and its See all opens the tab. The website's home row and /visitors read the same feed().

## Typing an address on a drag-the-map pin screen (2026-11-26, looked up and built)

Asked by a tester adding a library photograph with no location: he knew the address and could only drag. **Airbnb's** location step opens with "Enter your address" over the map, suggestions as you type, then "Is the pin in the right spot?" with the map to drag. **Google Maps'** Add a missing place has an address field above a map with a fixed pin. Both: the words only fly the map there, the pin under the crosshair is what is saved.

**Ours, iPhone and Android:** a search field floating at the top of PinPicker (both the add flow's "Where does it stand?" and Where is it really?), suggestions in the same card while typing (iPhone: Apple's MKLocalSearchCompleter, addresses and places, biased to the visible map; Android: the platform Geocoder), a pick flies the map to it at the picker's street span and the person drags the last metres. Field: the collect search field's numbers (44 tall, radius 14, 12 inside) on surfaceMuted with a hairline edge, because in the dark the field and the map are one tone apart. Rows: EmptyPlaceRow's 56. Files: Screens/PinPicker.swift, ui/PinPicker.kt.

## Satellite view while placing a pin (2026-12-29, looked up, not built)

Asked by a reader (feedback 3249): aerial photography to put the pin on the right crown. **Google Maps** (support.google.com/maps/answer/3092439): a Layers button on the map, then Satellite. **iNaturalist** (help.inaturalist.org, "Where do iNaturalist maps come from"): a layers icon on the map; on the iPhone the map where you set an observation's place offers standard, satellite and hybrid (a user's answer on its forum, not its help page). AllTrails' help names Satellite among its map types; the page refused us, so whether it is free is not known. The form is a layers button on the map, never a satellite map by default.

**What it takes for us.** All three surfaces draw OpenFreeMap with MapLibre, which has no imagery of its own. Apple's own map has it at no charge, on the iPhone only, and it would be a second map engine on one screen (the globe, withdrawn 2026-09-26). Google's Android map is free to show but needs a billing account, may not stand beside another map and forbids making content from its imagery (Maps Platform Terms 3.2.3 c and e). Esri's World Imagery fits MapLibre on all three: 2 million tiles a month free, then $0.15 per 1,000, and it stops instead of billing while pay-as-you-go is off; apps that earn money are allowed (ArcGIS Location Platform Agreement 3.1 c 1), with their credit shown. Not settled: the same agreement says the imagery is for "visualization purposes" (3.1 d 3), while Esri's terms as OpenStreetMap quotes them allow tracing. Ask Esri in writing whether a reader's pin may be kept before building. MapTiler's free plan is for non-commercial use ($30 a month above it); Mapbox gives 750,000 tiles free, its terms on MapLibre not settled.

## One map or two: a place's page and the map you zoom out of (2026-11-26, looked at)

Hidde, after /explore got the city page's head: "Ancient Trees Worldwide, Map, or Explore is just the most zoomed-out version of Tree Maps. I think it should be the same thing", and a feed tile that lands on one map or the other.

**Airbnb** (in a browser, 2026-11-26): one map, `/s/Tokyo--Japan/homes`, headed "Over 1,000 homes in Tokyo", the search field "Homes in Tokyo". The first move of the map by hand turns both into "within map area" / "Homes in map area"; the path keeps Tokyo, the view goes into the query (ne_lat, sw_lng, zoom, `search_type=user_map_move`) without a page load, and the document title keeps Tokyo. Google's page is a different URL, `/tokyo-japan/stays`: no map at all, a search box, stats, top-rated homes, host tips, sections by kind; its search leads into the one map.

**AllTrails** (same day): `/japan/tokyo` is a content page ("Best trails in Tokyo", rating, photos, top trails, reviews, FAQ) whose first crumb is "Back to Explore"; the map is only `/explore`.

**Google Maps** (from use, not re-read): one map, a place is `/maps/place/<name>/@lat,lng,zoom` and its panel; zooming out keeps the place's panel until you close it.

What they share: one map, whose address follows the view without a reload, and which never names a place it was not asked for. Airbnb and AllTrails keep a separate page for Google without a big map; Google Maps puts the place on the map itself. Ours is Google Maps' shape: the city page is both Google's page and the map, the form Hidde called good ("the design of the city map is good", 2026-11-22). Proposal in the session of 2026-11-26.

**Amended 2026-11-27** (Hidde, finding Google Maps' cross on Tokyo odd and zooming out doing nothing: "ja maak gewoon airbnb na"): Airbnb's rule, not Google Maps' panel. The first drag or zoom by hand on a city page turns its panel into the trees in view and the address into /explore#map=...; no cross. Back brings the city's panel back.

**Amended 2026-11-29** (Hidde: "dit is de hele reden dat ik naar 1 kaartscript wil", "zelfs voor de kleine kaart op de detail pagina en de kaart op je profiel het zijn andere views op hetzelfde script"): one map, views as data. Every map is made by atTreeMap (tree-map-js.ts). City, country, state and /explore run one page script (map-page-script.ts: place and world views), the profile map is its mine view, and the tree page's small map is the same map embedded. The head is one function (place-head.ts), so the map's own head is a place head: "The ancient tree **map**", the world's tree count above it. Back after a drag flies the map home. qa check_one_map_script() and check_one_place_head() hold it.

## Trending this month (2026-11-26, from Hidde's Polarsteps screenshot; built on iOS and Android)

**Polarsteps' Verkennen tab** (Hidde's screenshot, 2026-11-26): "Trending deze maand" right after the first shelf, a numbered list three rows deep that pages sideways a column at a time, the next column peeking in at the right edge. A row is a rounded square photograph (about 60 points), a big rank number, the place in bold with its country under it in grey, and an ellipsis menu at the right.

**What we take:** the same shelf after "At their best now", built from our parts (ShelfHeader, Brand colours, TreePhoto, Discover's 16 point margin, the shelf's view-aligned snap). A row is a TREE and opens its page (Hidde, on a first design of places: "is het niet veel logischer om bomen trending te maken: bomen die veel worden gefotografeerd, geliked, worth a visit"); under the name only its place. The rank is set in the name's own face and size, not Polarsteps' big numeral ("de getallen zijn belachelijk groot"). The menu holds Want to visit and Share. What trends: the trees the most DIFFERENT people did something with in the last 30 days, each person once per tree: shared a photograph, gave one a heart, voted Worth the visit, saved it (supabase/trending-trees.sql, `trending_trees`, ids and counts only). Photographs alone are flat (most trees one a month); saves carry most of the weight. Kit/Trending.swift; nine trees, three columns.
## A feed tab, amended (2026-11-26, the same evening)

The tab opens ZOOMED OUT, as the website's /visitors masonry ("standaard juist op de uitgezoomde versie", "zoals bij de feed op web"): two columns of whole photographs at their own shape, each with the place on it, the save on its top right and the name, who and the heart under it, the website's tile. One post big is the second half of a full-width tab row under the chips, Instagram's profile tabs (grid glyph and two stacked cards, a line under the chosen half), looked at on Instagram's own profile page that day. **People you may know**, Polarsteps' Activity row and Instagram's "Suggested for you": small cards (a 60 point face, name, one line why, Follow, an X) between the photographs after the first six, never opening the page ("niet de pagina mee openen ... ergens tussendoor"), signed in only, See all is Find people; Polarsteps' person with a plus sits top right of the title for Find people. **Heart and bookmark** both stay, as on the website (the save is the tree's, the heart the person's photograph); Instagram puts both in one row under a post, which our big view does. **The tab bar** took Polarsteps' balance on the iPhone (option 3 of five, drafts/design-2026-11-26-feed/tabbar-options.png): a 22 point glyph 2 above a 10 point semibold word, the items not chosen nearly as dark as the chosen one, a grey pill. Android keeps its own docked bar (CONVENTIONS.md "A tab bar on Android").

## One card in two sizes, one header disc, Back keeps the place (2026-11-26, Hidde on his phone)

**A card:** the save (bookmark) top right on the photograph, always, as on every tree card and Airbnb's listing cards; the heart (a like on a person's photograph) at the end of that person's line, under the photo on a tile and above it on a big post; share only on the tree's own page, top right, as everywhere (Airbnb: save on the card, share on the page). Instagram puts heart and bookmark in one row under a post; Pinterest saves on the card and reacts with a heart on the pin. **The header:** every tab's round buttons are one disc (44, white, hairline, soft shadow, 18 glyph; HeaderDisc / ui/Activity.kt HeaderDisc); the Activity bell sits on the Feed beside Find people, Instagram's and Strava's place for notifications on the social home; My trees keeps Find people and the gear. Signed out, Find people asks for a sign-in first. Activity's headings are plain 17 semibold, Instagram's. **Back** lands where you were: a tab or list never reloads because it came back into view (BackKeepsPlaceWalk). **The photo viewer** slides sideways with the finger, the neighbour coming in beside it, Apple Photos. **The light and dark setting** is "Appearance" on the iPhone (Apple's own Settings word) and "Theme" on Android (Google's "Dark theme", and "Theme" in Gmail, YouTube and Maps). Both from memory, not re-read that day.

## The second walk of the Feed: refresh, header buttons per tab, sliding title, profile order (2026-11-26, Hidde on his phone)

- **Pull to refresh keeps the posts on screen until the new ones are in** (Instagram, from memory), and a refresh that fails keeps them. Ours emptied the list first, SwiftUI ended the refresh's own task, and the cut-off request read as "The feed did not load" (FeedRefreshWalk, reproduced before the fix).
- **Each tab carries only its own top-right buttons** (Instagram: Home has the heart, Search nothing, Profile its menu; Strava: Home the bell, Maps nothing, You the gear; from memory). Discover stays empty there. Hidde, the same day: the bell goes **beside the gear on My trees**, the Feed keeps Find people. Every disc is HeaderDisc's: 44, hairline, shadow, centred 50 points down (the gear sat 8 higher, measured).
- **The Feed's title slides like Discover's**: away while reading down, back on any scroll up, always shown near the top (Home.swift's quick return, copied; Android Discover.kt's).
- **A shelf's title stands the same distance from its photographs with or without See all**: the link keeps a 44 tap area that takes no room (iOS padding and negative padding; Android: Compose widens a small clickable's touch area to 48 by itself).
- **Double tap gives a heart and never takes it back** (Instagram), as recorded on 2026-11-22: the heart itself takes it back.
- **"Dark mode", not "Appearance"** (Hidde: "ja, noem het dark mode"; Instagram and X say Dark mode, from memory), both phones, every language.
- **A public profile runs newest upload first, back in time** (Hidde: "je laatstgenomen foto als eerste"), our trees and their own trees in one order: `recent` in supabase/profile-newest-first.sql, keys only, no dates. This ends the 2026-10-19 "no time order" on a public profile.
- **A tree card dragged down on the map closes back to the list, and the tab bar stays** (Hidde: "ja, bouw dat"). Airbnb hides the tab bar only when the *results list* is pulled down to its bar stop; Google Maps and Airbnb close a selected place when it is dragged down. Built: PinSelection (TreePlaceSheet.swift) and MapTab.kt, TreeCardDragWalk.

## Find people from your own profile: the field on your Followers and Following (2026-11-30, looked up, decided and built)

Hidde, on his phone: the Find people disc and the gear "zitten te dicht tegen aan". The disc sat in the name row on the sheet, so once the sheet was the page it stood a few points under the gear's floating disc. A row of three discs (Find people, bell, gear) was mocked and turned down as heavy ("it seems a lot 3 buttons"). Looked up that day: AllTrails puts member search under Profile, Following, a field that searches every member (support.alltrails.com 360018930812); Strava puts the gear top right of the You tab and find friends behind a magnifying glass on the profile (support.strava.com 15401934); Instagram shows a small add-person icon beside Edit profile and Share profile, only while you follow few people (third-party guides); Polarsteps finds people in its search tab with suggestions. Nobody stacks a find-people disc in the top corner.

Decided (Hidde: "Yes, build it"): the disc leaves My trees; Find people stays on the Feed; your OWN Followers and Following lists carry the "Search people" field on top, searching everybody (the AllTrails way, not Instagram's filter-within-the-list), the list back when the field is emptied. Somebody else's lists have no field. iOS People.swift `searchable`, Android People.kt; mockups in drafts/design-2026-11-30-profile-discs/. **The website keeps its Find people button** beside the gear on /account: there the two stand side by side, not stacked, and the web has no Feed, so it is the only way to Find people and Suggested; its two lists get the field all the same (site/src/lib/people-js.ts).

## Discover after the Feed tab: order (2026-11-27, benchmarked, decided and built)

Hidde: "met alle veranderingen twijfel ik over de opzet van discover en de volgorde". Looked up that day: AllTrails (since the summer 2025 redesign the social feed lives in its own Activity tab; Explore stays trails near you), komoot (the Discover feed recommends Tours, Highlights and Collections from activity around your current location; Collections filter Feb 2026), Polarsteps (summer 2026 Explore: trending with real travelers, places friends loved, tailored trips; "Trending this month" is one category). Earlier entries still hold: "The browse / Discover screen, benchmarked" (2026-10-06, the carousel eye-tracking study: same-shape shelves read as one thumbnail) and the 2026-10-08 walk ("a browse screen opens on what is near you").

PostHog, 30 days to 2026-11-27, by the tab open at the moment: tree opens Map (start tab) 15,833 / Discover 3,192 (758 people of 1,726 who opened Discover) / My trees 1,193; saves per open Discover 7.6 percent against 3.1 on the start map, so Discover is where people scout and save for later. tree_opened carries no shelf, so no shelf can be ranked yet.

Decided after his look at the mockup (drafts/design-2026-11-27-discover/): the season photo goes (Hidde: "its too complicated i think we should just get rid of it"; it only worked September to November in the north, never in the south, and drew trees from hundreds of kilometres in winter), no separate Near you (the endless tail is that), and New from visitors high but not first ("dont open with new from visitors because its too much like the feed"). Order: At their best now (nearest first, absent under three), Trending this month, New from visitors (See all is the Feed), cities with the ambassador row, Lists with an opinion (Records and Tree islands fold in), Want to visit full or empty (Hidde: "laat er lekker in crossreference is prima toch?", Netflix's My List), Tree countries, By species, More trees near you. Built the same day on iOS and Android (Hidde: "Ja, bouw het"): Home.swift `shelves`, Discover.kt `discoverContent`; the islands open a Tree islands list page (Route.Index.islands, IndexKind.ISLANDS).

---

## A row that loads from the server: a placeholder of its final shape, pulsing (2026-11-29, benchmarked on Airbnb, decided and built)

Hidde, on build 9 of the Android app: "the way the discover loads its different
rows looks clunky because they all pop in at different times", then "yes build
placeholder but benchmark how". Discover's "Trending this month" and "New from
visitors" each come from the server on their own and each pushed the page down
when it arrived.

**Reference: Airbnb's home on a phone** (airbnb.com at 375 px, read from its own
stylesheet on 2026-11-29, their design system's `dls-shimmer`). While a row loads,
its final layout already stands: the header as a bar, the tiles at their final size
and corners, two text lines under each. Then the content takes their place and
nothing moves.
- Colour: flat `#EBEBEB` on white (`--palette-bg-loading`); over a photo 8% black,
  on dark the text colour at 12%.
- Motion: a pulse of the block's own colour, not a sweep. Full at 0%, 40% at 25%,
  full again by 80% and held to 100%; 1.3 s a cycle, repeating.
- A wave: each next block starts 100 ms later (`--dls-shimmer_delay`).
- Reduce Motion: no pulse (Apple's own `.redacted(reason: .placeholder)` is static).

Background reading agrees on the rest (NN/g "Skeleton screens"; uxdesign.cc "What
you should know about skeleton screens"): a skeleton only helps when it matches what
loads, and slow, low-contrast motion beats fast.

**Ours**: Discover reserves Trending and New from visitors from the first frame with
placeholders of their exact final shape (Trending: header bar, three rows of photo,
number, two lines; Visitors: header bar, tiles at the tile size, title and person
lines), in Airbnb's pulse and wave, our ground's equivalent of `#EBEBEB` and the 12%
on dark. The content fades in (0.2 s) where the placeholder stood. A row whose answer
comes back short of its minimum folds away; a row that has already loaded once in a
session never shows the placeholder again. Both phones in the same change.

**Web, 2026-12-02** (Hidde: "hij springt erin"): the homepage's New from visitors row
stands from the build as five placeholder tiles of the same pulse and size (.skel in
style.css, HomePage.astro), measured to the pixel against the real tile, and the
tiles fade in over them. Short of four it folds away.


## Editing what you contributed after you sent it (2026-11-25 and 11-30, looked up)

Hidde, after feedback 1488 (the Tortworth chestnut listed under Westonbirt, "no way to edit it"), then on 11-30: one "Edit tree" instead of a line per field under the dots.

| Product | Where it opens | The screen | Live at once or reviewed |
|---|---|---|---|
| iNaturalist | a pencil top right on your own observation | one Edit Observation screen: Evidence (photos with a + tile, location, date), Identification, Other data with notes; delete at the foot | at once (help.inaturalist.org 151000197239, screenshots read 11-30) |
| Polarsteps | "Edit step" at the foot of a step, or the dots top right | one screen: location (pencil on the map), date, photos (drag to order), text; "Delete step" at the foot | at once (support.polarsteps.com, Create your trip) |
| AllTrails | the dots beside the title, "Edit activity" (iOS) or "Edit" (Android) | one screen of fields | at once for your own activity; trail facts only through "Suggest edit", reviewed (support.alltrails.com 360049045311, 360018930672) |
| Strava | a Quick Edit sheet after upload, "Advanced Edit" for the full screen | title, description, tags, photos, privacy; "Done" saves | at once (support.strava.com 30536414943757) |
| komoot | the creator edits a Highlight's name and details "at any time" and deletes their own photos; the location cannot be edited, only "Suggest an edit" | | the creator's at once, a suggestion reviewed (support.komoot.com 10364710659994) |
| Google Maps | "Suggest an edit", one form with every field of a place | | Pending, Accepted, Not accepted; no recall (support.google.com/maps 7055486) |

What they share: one entry ("Edit ..."), one screen with every field, Save or Done to close it, delete at the foot of that screen. What is only yours is live at once; facts other people rely on go through a review. Proposal of 11-30: drafts/design-2026-11-30-edit-tree/ (claude.ai/artifact/BaF7zJN57mHrmxySewDmBg); undecided by Hidde as of this date.

**Changed 2026-12-30, both apps** (Hidde, on Merge under Edit tree in the menu: "te veel aandacht"): on a tree of your own a pencil top right opens Edit tree at once, iNaturalist's way, and "Merge with another tree" stands above Remove at the foot of that screen.

## How long the bar at the bottom stays, and Undo after deleting a note (2026-11-30, from memory, not re-read)

**Material (snackbars, and Compose's own SnackbarDuration):** short is 4 seconds, long 10, and one that carries an action should stay long enough to reach it; under a screen reader an action stays until it is answered (Compose: Indefinite when TalkBack is on, Android's AccessibilityManager stretches the time for a person who asked for more). **Gmail** keeps "Undo" after a delete for about 5 to 10 seconds. Apple has no snackbar; its guidance prefers acting at once with a way back over an alert first.

**Changed 2026-12-23** (Hidde: the saved line "blijft te lang staan"): 4 seconds for everything, View and the bookmark's Undo included, as the website's save always did; 10 only when Undo is the only way back (a deleted note, a collected tree). **Before that, iPhone and Android:** news goes after 4 seconds; a bar with Undo or View stays 10; with VoiceOver on (iPhone) an action stays until answered, on Android the accessibility manager decides (Navigator.Snack.seconds, SnackBar.kt snackMillis; SnackTimingTests, SnackTimingTest). Deleting your own note was the one removal with no way back: it now goes at once with "Note deleted" and Undo, which writes the same words back (TreeDetail.deleteNote on both phones). Found in the build 46 round, where 4 seconds was too short to reach Undo.


## Teaching a feature people miss: name both ways in where people start, never intro screens or a tooltip (2026-12-03, looked up)

Hidde, on readers asking how to add a tree and not knowing it can come from the camera roll, and on onboarding: "Ik vind onboarding flows altijd een beetje irritant". First proposal was an Apple TipKit / Material rich-tooltip tip on the add button; he asked "is dit nou echt wat concurenten doen?" and they do not. **Google Maps**: a labelled Contribute tab, and Add photo opens the photos you already have. **AllTrails**: Add photos on a trail opens the library, afterwards rather than on the spot. **iNaturalist**: the camera and "upload from photos" side by side as equal ways in. **komoot**: asks for photos after a tour. None shows a tooltip or intro screens. **Ours, built 2026-12-03 on his yes ("Ja, bouw het"), iOS and Android**: the sign-in sheet reached from the add button says "Sign in to add a tree" / "You can use your camera or your photos." (SignInReason.addTree); My trees names the photos in every empty state, and "No trees yet" carries the add sheet's own pair, Take a photograph and Choose from your photos, each opening its picker straight away. Read the effect from signin_shown/signin_done (from add_tree) and sighting_recorded photo camera|library.

## The Feed on the website (2026-12-03, Hidde: "it looks great build it")

**Looked up:** Instagram's and Pinterest's signed-out web feeds (screenshots in drafts/design-2026-11-30-web-feed/ref/): public to read, chips under the title, a sign-in asked only at the moment of following or saving. Instagram's web home puts "Suggested for you" in a right column beside a single-column feed; Pinterest and YouTube put their view switch at the end of the filter row. YouTube and Pinterest keep a soft fill behind the header item of the page you are on.

**What we do:** /feed (and /<lang>/feed) is the app's Feed tab ("A feed shown big or as a grid", "First find"), built from the site's own parts, and /visitors redirects to it. The map's chips Everyone / Following / Near you (100 km). The app's two glyphs, Material GridView and ViewAgenda (site/src/icons/material/, the paths Android draws), as a full-width row on a phone and at the end of the chip row on a computer, the chosen one in ink with a 1.5 line under it. The grid is the /visitors masonry tile; one by one is the app's post (face, name, "added a new tree" or "photographed a tree" and when, the photograph at 4:5 with the place tag, save on the photograph, heart at the end of the name line, the tree's name under it). First find is the profile's chip and seal. Signed in, People you may know (rpc suggested_more) sits after the first two rows of the grid or the third post, and beside the one-by-one list from 1100 wide; its See all opens Find people (/account#people). Signed out, Following opens the general sign-in sheet, as the app's chip does, and is on after it; the right column then holds one title and a Sign in button, nothing more (Hidde, same day, on a line that explained what Following would show: "this is weird text"). Feed sits beside Map in the header and under Map in the phone menu (Phosphor users-three, the app's Feed tab icon), and the page you are on keeps its pill's hover fill (Hidde: "i like the circle behind the menu item you are at"). Not indexed while Google recovery mode holds. Files: components/FeedPage.astro, lib/feed-page-js.ts, the THE FEED block in style.css.

**People you may know, redone the same evening** (Hidde, 2026-12-03, on the strip: "erg lelijk", and "See all" is wrong because it opens a search): the strip is the app's FeedPeople row exactly, no box around it, cards on the muted surface with 20 corners and no shadow, Follow in ink sized to its word; the link beside the head is "Find people" with the magnifier (the app's page is called Find people; a link says where it goes). In the grid it leads the list, because masonry columns never end level and a row across them left a lone tile above it; one by one it stays after the third post, as in the app.


## The Plus page: how other subscription pages are built (2026-12-04, looked up for the Plus page mockup)

Big outdoor apps sell with no letter: AllTrails+ is a soft paywall with a Basic vs Plus comparison table, a 7-day trial timeline and one button, and locked features open their own small sheet (some with "Try it once") (screensdesign.com/explore/apps/alltrails/paywall, adapty.io mobile paywall library). komoot Premium is a hero plus a list of features with pictures (weather on route, sport maps, multi-day planning, collections, offline) (komoot.com/premium). Supporter models with a maker voice: Overcast (2015) put "Support Overcast" in Settings as patronage that openly gave nothing extra (macstories.net Overcast 2.0 review); Obsidian Catalyst sells early access, a badge and a members channel, no extra features, in three tiers (obsidian.md/help/catalyst). Blinkist made the "honest paywall" (trial timeline) known (revenuecat.com/blog). For us: the value list sits next to the button (the convention), the maker letter is our own edge, and early access plus a badge is a real "available today" (Obsidian).

**Where it stands, settled 2026-12-04** (Hidde, after a tile among the photos ("echt insane lelijk") and the app's row between them: "THIS VERSION WAS THE BEST OPTION", on the rail beside the grid): from 1100 wide People you may know is the rail beside the list in both views, as Instagram's desktop feed; signed out the rail asks to sign in. Narrower there is no room for a rail, so the row goes where the app puts it: one by one after the eighth post, in the grid after five to eight rows where the columns end level (FeedPosts.evenCut, measured on the columns). Never opening the page.

**Redone 2026-12-08: no rail, 1300 wide, three columns** (Hidde, on the live page at laptop width: "zonde dat die friend component zoveel space inneemt"; then "Ja, 1300 zonder kolom"). Measured on a 2560 screen: AllTrails' homepage keeps its content to 1240 in the middle, Unsplash's grid to 1296 with four photographs of 416, Dribbble fills the screen with photographs of 433 (measured at 1920). The rail had taken 356 of a 1100 page, leaving photographs of 211. Now the Feed is at most 1300 wide, three columns (two on a phone), photographs of about 390, and People you may know is the row between them on every width. Its place in the grid: where the columns end closest between row three and six, then the last two photographs of each column are cut by at most a fifth so the columns end on one line above the row (Hidde: a row under uneven columns "heel onnatuurlijk"; the old rule called 48 pixels level and forced the row in at row eight). Mockup and measurements: drafts/design-2026-12-07-feed-wide/.

**Same day, second round: four columns, the rail back beside one by one** (Hidde, on his laptop: the rail "had moeten blijven" in the one-by-one view, and three columns were "te groot, je ziet net niet lekker dat er meer achter elkaar volgt"). Our photographs are mostly upright phone shots, so three of about 400 made one row taller than a laptop screen. Then the screen's height decides (Hidde: "je moet het wel kunnen zien dat er een nieuwe rij begint. Dus of dat 3 of 4 breed is, geen idee"): from a list of 1000 wide, three columns when the first row of upright photographs and 120 pixels of the next fit on the screen the page opens on, else four (about 290 each); three from 560, two on a phone. Measured: 1470 by 800 and 1920 by 900 get four, 1920 by 1080 and 2560 by 1300 three. One by one keeps Instagram's right column from 1100 wide (people you may know signed in, the join card signed out) and the row after the eighth post narrower. The grid keeps the row between the photographs and no right column.

## The screen after buying Plus (2026-12-06, looked up for the Plus page mockup)

Hidde, on the old thank-you screen with "Join the early test": "een hele rare pagina", members are in the app at once, so there is nothing to join. Looked up: RevenueCat's post-purchase guidance (revenuecat.com/blog/growth/post-purchase-screen) ranks dropping people straight back into the app as the weakest option and advises a confirmation that celebrates the choice without fuss, reminds them what they now have, and gives one concrete first step, because early cancellations cluster in the first 24 to 48 hours. Strava and Duolingo show a short welcome when the subscriber lands back in the app (uxdesign.cc, "Strava's bumpy road to monetisation"). AllTrails' own post-purchase screen is not documented anywhere public; not guessed. **Ours (mockup only, drafts/design-2026-12-03-plus/ screen 2):** the app's BrandSheet over the Plus page: the sparkles tile, "Welcome to Plus", "Thank you for supporting Ancient Trees. This is yours now.", then what is unlocked as rows, each with its first step (Alerts near a tree with a "Turn on" pill, which is the moment to ask for location permission with a reason; Leaderboards; Plus roadmap), and Done. The Plus roadmap screen shows only what is coming, no "already in Plus" block (Hidde, same day).


## A photograph somebody says is theirs: the copyright notice route (2026-12-06, looked up)

AllTrails, komoot, Polarsteps, Google Maps, Tripadvisor and iNaturalist all put the own-photo promise in the terms (a warranty plus a licence that survives), none on the upload screen, and none checks originality at upload (Google screens behaviour with machine learning). Every one has a place to report a breach: a DMCA mail or form (AllTrails, Tripadvisor, Google, iNaturalist), a general report with strikes (komoot), a web form (Polarsteps). Repeat infringers lose the account (iNaturalist: warn, 3 days, indefinite). For us: a no-account notice form with the DSA art. 16 fields, the photo off within a day, a decision mailed back. Full table and Dutch claim practice: data/research/photo-rights-benchmark-2026-12-06.md.

Where a photographer finds it (2026-12-06, "bouw 1-3"): besides the footer, Google Maps puts the legal report on the photo's own report menu, so ours carries "A photo here is mine" as the last option of "Something's wrong" on web, iPhone and Android. It opens the same notice form with the tree's page filled in (`?kind=copyright&where=<page>`), never a report row, since a notice needs a name, an email and a good-faith line and no account.


## When Android ends the app in the background for memory (2026-12-08, read; the 12-07 version was from memory and wrong)

Read 2026-12-08 (Hidde: "niet uit je geheugen doe onderzoek"):
- developer.android.com/topic/libraries/architecture/saving-states: the system "may destroy the application process while the user is away"; the app saves and restores UI state itself (rememberSaveable, SavedStateHandle), small data only.
- developer.android.com/guide/components/activities/process-lifecycle: the system "regularly kills the cached apps as needed"; the order among cached apps is "an implementation detail".
- developer.android.com/reference/android/content/ComponentCallbacks2: at TRIM_MEMORY_UI_HIDDEN (20) "Large allocations with the UI should be released"; at TRIM_MEMORY_BACKGROUND (40) "Releasing more memory will prolong the time that your process can remain cached". onLowMemory and the RUNNING_* levels are never delivered since API 34; UI_HIDDEN and BACKGROUND still are.
- Map SDKs (Google Maps MapView, MapLibre's getting-started, Mapbox): they only say to forward the lifecycle calls and onLowMemory; none says to keep or to destroy a map in the background. MapLibre 13.7.1's MapView.onLowMemory calls the native map's onLowMemory, which gave back ~5 MB on our emulator.
- What Google Maps, AllTrails or komoot do themselves is not documented anywhere we read. The earlier line saying they keep their map was a guess and is withdrawn.

What map apps do, read in their source on 2026-12-08 (closed apps such as AllTrails, komoot and Google Maps publish nothing on it):
- StreetComplete (MapLibre): keeps the map; onTrimMemory at BACKGROUND trims its own data caches, at COMPLETE clears them; saves the camera to preferences on every ON_STOP and starts from it after a kill.
- Organic Maps: keeps the map; the renderer gives up its GL surface when the system destroys it; caches cleared on a memory warning.
- OsmAnd: keeps the map; clears tile and renderer caches on onLowMemory; saves the last map location to settings on stop.
- Google's Maps SDK "Memory management best practices": forward every lifecycle call, onTrimMemory included, to the MapView.
None tears its map down in the background. The common way: keep the map, release caches under memory pressure, put the camera back after a kill.

So Android's own advice is to restore after a kill and release what can be rebuilt; the map apps read do that and keep the map itself. For us: restore (rememberSaveable, 2026-12-07), the hidden second map let go (2026-12-07), caches cleared on a trim; the main map stays, as in every map app read.

## Signing in at the first start of the app (2026-12-08, looked up)

Hidde asked whether AllTrails is smarter with a sign-in screen, after PostHog showed about 1 in 10 iPhone installs ever signing in (8 to 11% each week since 2026-11-15). Looked up from screensdesign.com walkthrough videos, with each upload date read from the page's own VideoObject data, plus Hidde's own phone:
- **komoot** (video Aug 2026): a privacy consent screen, then "Where every route becomes a story" with Google, Apple, Facebook and email. No skip: Hidde, on his own phone the same day, "komoot ook niet". Of the five, only AllTrails lets you use one tab (Explore) signed out.
- **Polarsteps** (Sep 2026): privacy consent, then a full map with "Create a new account" and "Log in". No skip: Hidde, on his own phone the same day, "polarsteps kom je niet in zonder inlog".
- **Wikiloc** (Jul 2026): a short quiz and a location warm-up, then "Your recommended trails are waiting for you" over blurred trail cards, with Apple, Google and email. No skip seen.
- **Outdooractive** (Nov 2026): sign-up over a full-screen forest photograph, with **"Cancel"** top right.
- **AllTrails** (Apr 2025 video): "Sign up or log in to start exploring", no skip. On Hidde's phone, 2026-12-08, signed out: Explore is open, and every other tab shows a full sign-in wall with an X, a contextual title ("Meld je aan of log in om je favoriete routes op te slaan"), Apple, Google, Facebook and email, and an unticked "Krijg nuttige producttips en speciale aanbiedingen". Screenshot: drafts/design-2026-12-08-first-launch/ref-alltrails-wall-2026-12-08.png. A fresh install today was not seen.
- **PictureThis**: no account at the start; a trial paywall instead.
- **The web is softer everywhere**: komoot tour pages read without an account, only route detail and the GPX sit behind sign-up; AllTrails' web uses a dismissable sheet (see "The shape of a sign-in sheet").
- **Apple 5.1.1(v)**: "If your app doesn't include significant account-based features, let people use it without a login" (read through a summary of developer.apple.com/app-store/review/guidelines/, not verbatim).

So the convention in our corner is a sign-in screen before anything, in the app only. Design: drafts/design-2026-12-08-first-launch/index.html.

**Built 2026-12-08, iOS and Android** (Hidde chose option B of the design page: "optie B rustig voor nu"): komoot's and AllTrails' quiet screen, the app icon and "Trees worth the walk, wherever you are." in the middle, the sign-in buttons and terms at the foot, after the 2.4 s cover. Screens/SignInWall.swift, ui/SignInWall.kt; off without a release with `"signin_wall": false` in data/app-switches.json.

## Signing in with email, a step of its own (2026-12-09)

Hidde, on his Samsung with build 13: after "Continue with email" Google stayed on the Android wall and Apple went, so there was no way back to Apple. His ruling the same day: "net als bij alltrails bij de inlogwall (ios en android) als je op een optie klikt alleen die optie te belichten maar een vorige knop toe te voegen mochten mensen zich bedenken". AllTrails' email route is its own step with a back control, from his own use of their app; Airbnb and komoot open email the same way (a screen of its own with a back arrow), seen in the walkthroughs of "Signing in at the first start of the app" above. Not looked up again today.

Built on both phones (commit dfedbcdf0): once email is chosen only the field, the send button and the terms show; a back arrow brings Apple and Google again (the iPhone's sheet: opposite the cross; the wall and Android: at the head of the group, 44 to hit); Android's system back does the same. Tests: SignInWallWalk on both platforms (iOS testSignedOutMeetsOnlyTheWall, Android theEmailStepStandsAloneAndGoesBack).

## A weekly mail with places in it (2026-12-17, looked up for the weekly tree mail)

Asked by Hidde ("heb je onderzoek gedaan naar vergelijkbare goede weekmails"). Two real issues looked at rendered, the rest read.

- **Geocaching**, the closest to ours: its weekly newsletter listed "the newest geocaches around your location" plus nearby events, from the Home Coordinates a person set on their profile (geocaching.com/blog/2014/04/help-this-blog-post-help-you-geocache/). In 2018 free members went to monthly, because over 60% of those who answered a survey wanted it less often; premium members stayed weekly, and those in Germany and France got it in their language (geocaching.com/blog/2018/05/changes-to-the-geocaching-hq-newsletter/). Dated pages: what they send today was not found, nor a picture of it.
- **Atlas Obscura, "The Week in Wonder"** (issue of late November 2026, seen whole; drafts/design-2026-12-17-weekmail/ref-atlas-obscura-week-in-wonder.jpg): drawn from the week's reader data, with the same slots each week: most read, place of the day, top "Want to go", top "Been there". Four items, each a photograph, a title, one short sentence and its own button. The same subject line every week. Sent Sunday by one archive (emaillove.com), Monday by another (emaildesign.inboxarmy.com). Same mail for everybody as far as can be seen.
- **Tripadvisor, "The Ticket"** (June 2026, seen whole; ref-tripadvisor-the-ticket.jpg): four items, large photograph, title, one sentence of three to nine words, a "Read more" button under each.
- **AllTrails**, "Avoid Cyber Monday on these trails" (6 December 2026, seen whole; ref-alltrails-avoid-cyber-monday.jpg): an offer on top, then four trails in two columns, each with a photograph, name, park, one line of facts (rating, level, length, time) and its own "View trail" button; no story sentence. All four are around San Francisco, so probably picked by place, though the mail does not say so. Most of their other subject lines are offers.
- **komoot**: a weekly mail with Highlights for your region exists (entry below); what it looks like was not found.
- **Day**: no agreement. MailerLite's study of 2.1 million campaigns puts Friday first for opens and clicks; Omnisend's puts Tuesday first. The differences are small.

What the two seen mails share: few items, one short sentence, and every item opens its own page.

**How such a mail is laid out** (same day, Hidde: "please look at other mailings and how they do it it feels unconvetinal"; fifteen issues looked at as pictures, from reallygoodemails.com, saved in drafts/design-2026-12-17-mail-push-share/weekmail3/refs/):
- **Straight rows of equal photographs**, two columns: OpenTable (six), Houzz (four), Creme (eight), Unsplash (six), "Today's Top Photos". Only Pinterest uses uneven columns. One column of large photographs: Behance, Burst, Visual Electric.
- **Order**: logo alone on top, a title, usually one line under it, the photographs, one button to see all, a second block or a band, then a small grey footer with unsubscribe, privacy and an address. The logo stands in the middle at Houzz, Airbnb, Creme and Pinterest's trending mail, left at OpenTable, Etsy and Unsplash.
- **Under a photograph**: the name in bold and one or two short grey lines, no story.
- **Near you**: Houzz puts "Not the right location? Update info" right under the title.

## Asking for mail at sign-up, and turning it off later (2026-12-08, looked up for the mail consent)

- **At sign-up, one unticked box** under the email step, above the terms (AllTrails' sign-up form: an unticked "send me news and offers" box under the address). Under GDPR art. 7 and the Dutch Telecommunicatiewet 11.7 a ticked box is no consent, so it starts empty and saying no costs nothing: the account is made either way.
- **Under every way in since 2026-12-17** (Hidde, "bouw het vakje"): the same unticked box stands on the first screen, under Google, Apple and email alike, on web, iPhone and Android. AllTrails shows it on the email form only, and that cost us most of the answers: 530 of 928 new accounts since 12-12 came through Google or Apple and never saw it, while 64 of 398 email accounts ticked it. Ours departs from the reference here, on his word. Watch the share getting through the sign-in wall (Android 87% that week); if it falls, the box goes back to the email step.
- **AllTrails' own row since 2026-12-23, both apps** (Hidde: the switch was too loud, "doe precies deze na", then "maak alleen de regel ongeveer even lang"): an unticked square of 22 and one line of small text beside it, "Get our weekly tree mail and product updates", no frame and no switch. The whole row answers. The website had the row already.
- **Later, one switch per kind of mail** in Settings (komoot's Settings > Notifications > Email: one switch per mail, no sublines). Ours: "Weekly tree mail" and "Product updates" under an "Email" group between Preferences and Help.
- Proof of the yes: date, where (`ios-signup`, `web-settings`, ...) and the exact words shown, on the account (supabase/mail-consent.sql), never on the device. The box only counts once the address is confirmed, so somebody typing another person's address gives no yes.

## Asking whether we may mail somebody about trees (2026-12-08, looked up)

Asked by Hidde ("benchmark waar je dit uitvraagt en hoe, niet uit geheugen"), to ask for the yes now, before a mail about trees exists. What was read, not remembered:

- **komoot**, privacy policy, "Commercial communications" (komoot.com/privacy): the monthly newsletter has a checkbox at registration and can be switched off there or through the link in every mail. Mail from partners needs a separate consent. The newsletter's legal basis is legitimate interest under German law (§ 7(3) UWG), which the Dutch rule below does not give us. The sign-in page itself (komoot.com/signin, looked at 375 px) shows no checkbox: email, then Google, Apple, Facebook. So the checkbox sits on a later step that we could not see without making an account.
- **Strava**, help "How do I manage my Strava notifications?" (support.strava.com/hc/en-us/articles/216918367): Settings > Email Notifications. The newsletter is its own switch ("Email Newsletter"), apart from the mails about your activity. The sign-up page (strava.com/register/free) has no checkbox, only "By continuing, you are agreeing to our Terms of Service and Privacy Policy".
- **Airbnb**, help article 14 (airbnb.com/help/article/14): Account settings > Notifications, in two groups. "Account" (cannot be switched off) and "Offers and updates" (travel tips and offers, Airbnb updates), each with its own switch.
- **AllTrails** (support article 360019244611, read through search; their pages refuse our fetch): Settings > Email preferences, "Unsubscribe from all". Mails about your account keep coming.
- **Polarsteps**: notifications are push only, in Settings > Notifications. There is no newsletter setting that we found.
- **ACM**, "Spam voorkomen in uw reclame" (acm.nl): consent must be chosen on purpose, never a box ticked in advance, never under pressure, never through the terms. The choice must clearly be about promotional mail. You must be able to prove it up to 5 years after sending. The existing-customer exception is tied to "eerdere aankopen" (earlier purchases), and a free account is not named.

What they share: mail about your own activity and your account is one thing, mail about the product is another, and the second always has its own switch in Settings. The yes is asked at registration (komoot), never on the first sign-in screen. Nobody in this set ticks it for you.

For us: a switch of its own in Settings ("Email", beside the notifications), off until somebody turns it on. Plus one unticked line at the moment the account is made. Our account is made with one tap on Apple or Google, with no form after it, so that moment is the sign-in sheet itself. That placement is ours: komoot's step is a form we could not see. We store the date and the exact words they said yes to (ACM: proof for five years). Mail about their own photographs, trees and bugs stays as it is, outside this switch.

The words, copied rather than written (Hidde, same day, on a first draft "Email me trees worth the walk, at most once a week": "heb deze zin nog nooit in deze vorm bij een concurent gezien"): komoot's setting is "Receive emails from komoot" (their help centre "Manage notifications and emails", read through a search result because the page refuses our fetch). Strava's is "Email Newsletter", described in their help as email updates about new features. Airbnb's are "Travel tips and offers" and "Airbnb updates", each with one line under it. None names how often. So ours: the box says "Receive emails from Ancient Trees", the Settings row says "Email newsletter" with one line under it, "New trees and new features".

Seen in Hidde's Chrome the same evening, which replaces the guesses above (Hidde: "je lijkt alles maar n beetje te gokken ipv ergens op te baseren"):
- **AllTrails**, alltrails.com/signup, seen from the Netherlands: the first screen has Google, Facebook, Apple and email, with no box. "Continue with email" opens first name, last name, email, password and a Sign up button. Under that button, centred, is an unticked box: "Get helpful product tips and special offers". So the box sits only on their email form, not on the one-tap sign-ins. Screenshot: drafts/design-2026-12-08-mail-consent/ref-alltrails-email-signup.jpg. Their help (support article 360019244611): "AllTrails will occasionally send promotional offers and product updates", and you turn it off with "Unsubscribe from all" under Settings > Email preferences.
- **komoot**, help "Manage notifications and emails" (support.komoot.com 10360427102362, read in Chrome): Profile > Settings > Notifications. There are two separate email settings there. One is **weekly Highlight recommendations**, "emails with Highlight tips for your region", built from where you last opened komoot and your favourite sports; it is turned off with "Highlight recommendations in your region". The other is marketing emails and product updates, the checkbox "Receive emails from komoot". Whether either is on by default is not on the page. komoot.com itself would not open in Chrome (the tab kept changing domain), so their sign-up step stays unseen.
- Not found anywhere: an app that asks for this yes with a separate button or a screen of its own.

## A heart and our answer on a visitor's note (2026-12-08, looked up)

Hidde, 2026-12-08, after Setúbal's two notes on one pepper tree ("if you see this it would be nice for others to respond"): "de vraag is of replies een goed idee is of can of worms volgens mij doen concurenten het ook niet", then "wel likes!", then "Ja, bouw het" on the mockup (drafts/design-2026-12-08-note-answer/).
- **Google Maps**: a review has a Like (thumb, with a count) and, under it, one "Response from the owner", indented, with the owner's name and when. Visitors cannot reply to each other. Screenshot: drafts/design-2026-12-08-note-answer/reference-google-maps.jpg.
- **So, ours**: no replies between readers. A note takes the photo heart (the same button, count and likers sheet, `photo_likes` with id `note-<note id>`), at the end of the person's line beside the date. Our own answer, at most one per note, stands under it: indented 14 with a 2 px cream-dark line, our tree logo in the same 28 circle on moss 12% as a reader's face, "Ancient Trees" in the name's weight, the date, the words at the note's size. Written with `scripts/tree_notes.py --answer` or `note_checks.py --close ... --answer`; read through `tree_notes_for` (supabase/note-hearts-answers.sql). No mail to the writer for a heart or an answer.

## Which crawlers robots.txt lets in (2026-12-09, looked up)

Hidde, 2026-12-09: "oke zoek naar conventies en kom met een advies", then "Ja, doorvoeren".
- **Checked 20 robots.txt files that day**: Tripadvisor and Airbnb refuse the training crawlers and name OAI-SearchBot, ChatGPT-User and PerplexityBot as allowed; iNaturalist, Kew, monumentaltrees.com and Outdooractive refuse training and leave search open; NYT, Yelp, the Guardian and AllTrails refuse AI search too (licensing); Wikipedia, National Trust, RHS and Time Out refuse nothing.
- **The vendors split the names themselves**: OpenAI GPTBot (training) against OAI-SearchBot and ChatGPT-User; Anthropic ClaudeBot against Claude-SearchBot and Claude-User; Google-Extended against Googlebot (Google: no effect on Search, AI Overviews or AI Mode); Applebot-Extended against Applebot. The IETF AIPREF token `__usage_ai-training` is read by Google from early 2027.
- **So, ours**: the Tripadvisor line. Training refused by name, every search crawler and the rest welcome, disallows written before `Allow: /` so first-match parsers read it as Google does. site/public/robots.txt; DECISIONS.md 2026-12-09.
- **2026-12-10, AllTrails' line instead**: AI search refused too (4 of 1,068 sessions came from ChatGPT since 11-24), the search engines (Googlebot, Bingbot, Applebot, DuckDuckBot) welcome; the terms copy AllTrails' 2025-12-17 restrictions (2.1, 4.1 vii, 5.1). DECISIONS.md 2026-12-10.

## The store a visitor is sent to, iPhone or Android (2026-12-10, looked at)

Hidde: "dat iedereen die met een Android binnenkomt ook de App Store link naar Google Play krijgt ... moeten we ook op sommige punten 2 knoppen gaan laten zien?" **AllTrails, read 2026-12-10 in a browser with an Android phone's user agent**: its "Download the app" buttons carry no store link in the page, a script picks the store by phone; an Android phone gets a sheet of its own ("Continue in app" / "Continue in Chrome", Chrome's icon) where an iPhone gets the iOS one; the footer shows BOTH badges, Apple's and Google's own artwork, on every device, each linking through its own short link (alltrails.io) that routes by phone; a laptop gets the QR dialog (entry 2026-09-03 above).

- **A phone sees one store**: we always know iPhone or Android from the user agent on a phone, so every "Get the app" tap goes straight to that phone's store, no sheet in between (AppDownloadModal).
- **No store badges at all, the QR is smart**: a laptop sees only the QR, which encodes /get and sends each phone to its own store, as AllTrails' dialog (Hidde, 2026-12-10: "dan hoef je natuurlijk nergens die playbutton te zetten"). The badge in AllTrails' footer we do not copy.
- **We do not copy the Android "Continue in Chrome" sheet**: it is the full-screen interstitial refused in "Sending a mobile visitor to the app" (search is our channel).
- Built behind `PLAY_LIVE` in site-config.ts (false until the app is public on Play).

## Signing in with Google on Android: the phone's own account sheet (2026-12-13)

PostHog, 12 and 13 December: of new Android phones that tapped "Continue with Google", about 1 in 4 never came back from the Custom Tab (17 of the 59 who did not get past the wall). That page asks for an address and a password unless Chrome is already signed in. AllTrails and Airbnb on Android show Android's own sheet instead, the Google accounts already on the phone, one tap; Google's guidance is the same (developer.android.com/identity/sign-in/credential-manager-siwg, Credential Manager's Sign in with Google). Hidde, the same day: "ok wtf lets do it their way then".

Built for Android (account/GoogleOneTap.kt): the sheet first, Supabase's id_token grant with the web client Supabase's Google provider already holds, and the Custom Tab whenever the phone cannot show the sheet. The iPhone keeps ASWebAuthenticationSession, where Safari's own Google session usually makes it one tap already.

## Google's account sheet before the button, on Android (2026-12-13, read)

Google's implementation guide (developer.android.com/identity/sign-in/credential-manager-siwg-implementation, read 2026-12-13) has two requests: first "attempt a Google sign-in request" with `GetGoogleIdOption`, the bottom sheet of the phone's accounts (authorized accounts with auto-select first, then all accounts), and the "Sign in with Google" button (`GetSignInWithGoogleOption`) when the person dismissed that sheet or has no account on the phone. Ours asks only after the button is tapped (GoogleOneTap.kt). PostHog, 14 days: 66 of 487 new Android phones saw the wall and tapped nothing. Not built; drafts/convention-gaps-2026-12-13.md #1.

## Apple's sheet with the wall, on the iPhone (2026-12-14, read)

PostHog, build 51 against Android: 34 of 44 iPhones that met the wall got through (77%); Android build 15, with Google's sheet rising over the wall by itself, 91%, builds 13 and 14 without it 81 and 84%. Google has no account sheet of its own on the iPhone: its sign-in is a web page behind a system "wants to use ... to sign in" alert, which Google's own iOS SDK shares, so the one-tap equivalent there is Apple's sheet.

Read on Apple's pages that day (their data files, the pages render with script): the HIG's "Sign in with Apple" says delay sign-in, but if you require an account, explain why first; Apple's sample ("Implementing User Authentication with Sign in with Apple") raises the sheet by itself on appear only through `performExistingAccountSetupFlows`, for people who already have an account with the app. Nothing found for or against raising it for new people. So it is our step past the sample, behind a switch.

Built on the iPhone (Hidde, 2026-12-14, "Yes, build it"): the wall raises Apple's sheet once per start of the app, 0.5 s after it fades in, the same request as the button (a returning person sees Apple's continue, a new one Apple's sign-up). Closed, the wall is there as before; Apple failing on its own says nothing (nobody tapped), Apple failing after a tap says "Apple sign-in did not work on this phone. Use Google or your email instead." Off without a release with `"apple_sheet": false` in data/app-switches.json. Same day, the iPhone sends Android's `signin_step` events (email_chosen, email_back, mail_sent, mail_again, code_tried, different_address, provider_opened, came_back, problem with its kind, closed). Tests: SignInRuleTests, SignInWallWalk.

**Off again the next day, before any store build carried it (Hidde, 2026-12-15: "moeten we niet gewoon de conventie aanhouden", Apple's sheet only for who chooses it).** The comparison it rested on does not carry it: build 15 brought Google's sheet AND the field for the code in the mail at the same time, and over ten days builds 14 and 15 stand at 86% and 91% (271 of 316, 279 of 305). On a phone with no Apple Account the first thing on screen was Apple's own alert. The code stays behind `"apple_sheet"`, off in the feed and in the app.

## The link in a sign-in mail points at our own address (2026-12-13, Supabase read, references from memory)

Slack, Notion and Medium mail a link to their own domain, which the phone opens straight in the app because it is the tapped link itself (Universal Links and App Links are not honoured at the end of a redirect: Account.swift's 2026-10-14 note). Supabase documents the template: `{{ .SiteURL }}/auth/confirm?token_hash={{ .TokenHash }}&type=email`, spent with `verifyOtp({ token_hash, type })` (supabase.com/docs/guides/auth/auth-email-passwordless). Ours links to supabase.co's verify, which redirects to `ancienttrees://auth-callback` (send-email/index.ts), so a computer cannot open it. Not built; drafts/convention-gaps-2026-12-13.md #2.

**The page behind the link hands it back to the app** (2026-12-27). Built 2026-12-13, but a mail app that opens links in its own browser never offers them to the phone, and our page then spent the link and signed the person in on the website while the app stayed at its sign-in screen: three of the six iPhones that asked for a code and never got in had a good sign-in on our server. As Slack's page does (from memory): a button that opens the app, the website only for who chooses it, nothing spent before a tap so the code in the mail keeps working. site/src/pages/auth.astro, `walk_app_mail_link()` in pagecheck.py.

**Google on the iPhone starts at our own address** (2026-12-27). iOS names the host the page starts at: "Ancient Trees" Wants to Use "ancienttrees.app" to Sign In, instead of Supabase's long host name (both looked at on iOS 26.5). site/src/pages/auth/google.astro, free; Supabase's custom domain costs money and is not needed for this.

## The code from the mail works on the website too (2026-12-13, from memory)

Slack, Notion and Airbnb's websites show a code field after sending a sign-in mail, so the code works on whichever device reads the mail. The field carries `autocomplete="one-time-code"` and `inputmode="numeric"`. Built 2026-12-15 (Hidde: "en doe ook gelijk web"): SignInCode.astro, in the dialog and on /account; the last digit sends, a wrong code keeps the step.

**Six digits is the convention** (Apple, Google and Slack, from memory; Supabase's own default), ours are eight. Hidde, 2026-12-15: "6 getallen lijkt me ook prima". Both apps and the website take six to eight from iPhone 1.0.8 and Android build 17 on; Android build 15 and 16 refuse fewer than eight. So the length changes once those are out of use: Supabase (Authentication, Email, Email OTP length) and `code_length` in data/app-switches.json in the same hour. On 2026-12-28 build 16 was still on 395 phones in four days and build 17 not in Google Play: too early.

## Autofill hints on an email field (2026-12-13, read)

An email field names itself to the phone's autofill: `.textContentType(.emailAddress)` on the iPhone (ours has it), `Modifier.semantics { contentType = ContentType.EmailAddress }` in Compose (developer.android.com/develop/ui/compose/text/autofill; ours does not), `autocomplete="email"` on the `<input>` itself on the web (ours sits on the `<form>`, where only on and off count). Not built; drafts/convention-gaps-2026-12-13.md #4.

## A place's name in the reader's language (2026-12-28, looked at)

Hidde, walking through the Dutch Android app: the map said Kopenhagen, the photograph on it Copenhagen. "Ja, bouwen".

- **Airbnb** prints Kopenhagen on airbnb.nl and Florenz on airbnb.de. **AllTrails** prints Kopenhagen on its Dutch pages. Both keep the ordinary name where the language has none of its own.
- Built on both phones: the names per language are Wikidata's (CC0), of the place's own Wikipedia article, in data/place-names.json (`scripts/place_names.py`), sent on the city facets of browse.json as `names`, printed through `PlaceShown` (`shownCity`, `shownCountry`). The country beside a city follows the phone's own list, so never "Kopenhagen, Denmark".
- The English name stays the key: grouped by, stored and sent. Search finds both. No name in the language prints the English one, never an invented one.
- A scholar's spelling is no name (Kyōto, Hội An), nor a region or an addition (Frankfurt am Main). `HAND` in the script holds what we decided ourselves.

## The same word for the same action in every language (2026-12-14)

Hidde, after a Dutch Play review ("De vertalingen kunnen beter"): "basseer gewoon op hoe andere apps vertalen". Every string on iOS, Android and the web was read per language against the words Google Maps, Airbnb, AllTrails, komoot and the phone's own system use in that language. One form per action, the same on all three surfaces. Place names: see "A place's name in the reader's language" (2026-12-28), which replaced "never translated". Register: Dutch je, German du, Spanish tu (Spain), Italian tu, Portuguese tu (Portugal), French vous, Japanese です/ます with short button forms. A new string uses these words.

- **Dutch**: Save (button): Opslaan; Saved: Opgeslagen; Keep (in a discard dialog): Behouden; Cancel: Annuleren; Close / Dismiss: Sluiten; Done: Klaar; Share: Delen; Report a problem: Een probleem melden; Delete / Remove: Verwijderen; Edit: Bewerken; Discard: Weggooien; Undo: Ongedaan maken; View: Bekijken; Show on the map: Op de kaart tonen; See all: Toon alles; Sign in / Sign out: Inloggen / Uitloggen; Continue with ...: Doorgaan met ...; Account: Account; Pin (map): pin (never speld); Dropped pin: Gemarkeerde plek; Photo / Photograph: Foto; Note(s): Notitie(s); Add note: Notitie plaatsen; Collection: Collectie (never verzameling); Collect / Collected: Verzamelen / Verzameld; Want to visit: Wil ik bezoeken; Worth the visit: De moeite waard; Following (count, chip): Volgend (as Instagram NL); Follow / Follow back: Volgen / Terugvolgen; Directions: Route; Filter by: Filteren op; Nearby / Near you: In de buurt; Highlights: Hoogtepunten; Trending: Populair; Help (settings row): Help; Thanks: Bedankt; No thanks: Nee, bedankt; Request sent (ambassador): Aanvraag verstuurd; Taken in: Gemaakt in; Nothing matches: Niets gevonden voor; Sending: Bezig met versturen; Buttons: infinitive, verb last (Foto toevoegen, Deze boom delen); Apple's own imperatives stay (Kies een foto, Open Instellingen)
- **German**: Save: Speichern; Saved: Gespeichert; Want to go / Want to visit (list): Möchte ich hin; Cancel: Abbrechen; Close: Schließen; Share: Teilen; Report: Melden; Delete: Löschen; Edit: Bearbeiten; Done: Fertig; Undo: Rückgängig; Sign in: Anmelden; Sign out: Abmelden; Account: Konto; Pin: Markierung (Dropped pin: Markierter Ort); Photo: Foto; Notes: Notizen; Filters: Filter; Nearby / Near you: In der Nähe; Directions / Take me there: Route / Route planen; Show (on the map, as a grid): anzeigen; See all: Alle ansehen; Collect: Sammeln; Following (tab, count): Gefolgt; Like (heart): ein Herz geben; Block / Unblock: Blockieren / Blockierung aufheben; Free to visit: Freier Eintritt; Terms: Nutzungsbedingungen; Phone: Handy; Tap to X (accessibility): Zum X tippen; Register: du (informal) everywhere, web included
- **French**: Save: Enregistrer; Saved: Enregistré; Want to visit / Want to go: À visiter; Cancel: Annuler; Close: Fermer; Share: Partager; Report: Signaler; Delete: Supprimer; Edit: Modifier; Done: OK; Sign in: Se connecter; Sign out: Se déconnecter; Account: Compte; Pin: Repère; Photo: Photo; Notes: Notes; Filters: Filtres; Nearby: Près de vous / À proximité; Search: Rechercher; Collect: Collectionner; Follow: Suivre; Followers: Abonnés; Following (count/tab): Abonnements; Following (button state): Abonné; Like / heart: Aimer, « a aimé votre photo »; Tap: Touchez; Directions: Itinéraire; Undo: Annuler; Email: e-mail; Walk (a route): balade; Worth the trip: vaut le détour; Early adopter: Pionnier; Register: vous (vouvoiement) everywhere
- **Spanish**: Save: Guardar; Saved: Guardado; Want to visit (saved list): Quiero visitar; Cancel: Cancelar; Close: Cerrar; Share: Compartir; Report (a tree): Informar de un problema; Report (a person): Denunciar; Delete: Eliminar; Edit: Editar; Done: Listo; Sign in: Iniciar sesión; Sign out: Cerrar sesión; Account: Cuenta; Email: Correo (field label: Correo electrónico); Sign-in link / code: enlace / código de acceso; Pin: marcador (dropped pin: Ubicación marcada); Photo: foto; Notes: Notas; Filters: Filtros; Nearby: Cerca de ti; Directions / Take me there: Cómo llegar; Collect: Coleccionar; Like (heart): Me gusta / corazón; Terms: Condiciones; Oldest: más antiguo (never 'viejo'); App: app
- **Italian**: Save: Salva; Saved: Salvato / Salvati; Want to go / Want to visit: Da visitare; Collect: Colleziona; Collected: Collezionati; Remove: Rimuovi / Rimosso; Cancel: Annulla; Undo: Annulla; Close: Chiudi; Share: Condividi; Report: Segnala; Report (noun): Segnalazione; Tip: Suggerimento; Delete: Elimina; Edit: Modifica; Done: Fatto; Sign in: Accedi; Sign out: Esci; Account: Account; Pin: Segnaposto; Photo: Foto; Note: Nota; Notes: Note; Filters: Filtri; Nearby / Near you: Vicino a te; Directions: Indicazioni; See all: Vedi tutti; Feedback: Feedback; Feed: Feed; Like (heart): Metti un cuore; Follow / Following: Segui / Segui già (button), Seguiti (list); Free to visit: Ingresso libero; Oldest: Il più antico; Worth the walk: Vale la passeggiata
- **Portuguese**: Save: Guardar; Saved: Guardado; Want to visit (saved list): Quero visitar; Cancel: Cancelar; Close: Fechar; Share: Partilhar; Report (a problem): Comunicar um problema; Report (a person): Denunciar; Delete: Eliminar; Edit: Editar; Done: Concluído; Sign in: Iniciar sessão; Sign out: Terminar sessão; Account: Conta; Pin: pin; Photo: foto (fotografia in longer sentences); Note: nota; Filters: Filtros; Nearby / Near you: Perto de ti; Search: Pesquisar; Directions: Direções; Take me there: Como chegar; Undo: Desfazer; Follow back: Seguir também; Like (heart): Dar um coração; App: app (a app); Email: email; Settings: Definições; Profile: Perfil; Feed: Feed; Form of address: tu throughout (teu/tua, imperative Diz-nos, Toca, Inicia sessão); Brand gender: a Ancient Trees (o Ancient Trees Plus for the plan)
- **Japanese**: Save: 保存; Saved: 保存済み; Want to go / Want to visit: 行きたい木; Collect: 集める; Collected: 集めた木; Cancel: キャンセル; Close: 閉じる; Share: 共有; Report: 報告; Report a problem: 問題を報告; Delete: 削除; Remove (from a list): 外す; Edit: 編集; Suggest an edit: 修正を提案; Done: 完了; Sign in: ログイン; Sign out: ログアウト; Sign in with Apple: Appleでサインイン (Apple's own wording); Account: アカウント; Pin: ピン; Dropped pin: ドロップされたピン; Photo / photograph: 写真; Note: メモ; Filters / filter: 絞り込み / 絞り込む; Nearby / Near you: この近く; Directions: 経路; See all: すべて見る; Not now: 今はしない; No thanks: 結構です; Undo: 元に戻す; Heart (like): ハートを付ける; Species: 樹種; Girth: 幹回り; A visitor: 訪問者; People (search): ユーザー; Worth the visit: 訪れる価値あり; Free to visit: 入場無料; Ancient tree: 古木; more (expand text): さらに表示
- **Korean** (apps only, 2026-12-24; 해요 form, buttons as short nouns; written by Claude, not yet read by a native speaker): Save: 저장; Saved: 저장됨; Want to go / Want to visit: 가고 싶은 나무; Collect: 수집; Collected: 수집한 나무; Cancel: 취소; Close: 닫기; Share: 공유; Report a problem: 문제 신고; Delete / Remove: 삭제; Edit: 수정; Suggest an edit: 수정 제안; Done: 완료; Sign in / Sign out: 로그인 / 로그아웃; Continue with ...: ...로 계속하기; Account: 계정; Pin: 핀; Dropped pin: 지정한 위치; Photo: 사진; Note: 메모; Near you: 내 주변; Directions / Take me there: 길찾기; See all: 모두 보기; Not now: 나중에; Undo: 실행 취소; Heart: 하트; Species: 수종; Girth: 둘레; One hug: 한 아름; A visitor: 방문자; Worth the visit: 찾아갈 만해요; Ambassador: 앰배서더; Following / Followers: 팔로잉 / 팔로워; trees are counted in 그루.

## Showing that a filled-in field can be edited (2026-12-17, looked up)

Hidde, on the website's Suggest an edit: "is it really clear you can edit it? should there be a pen next to it".

- **Google Maps, Suggest an edit** (screenshot, seroundtable.com 37210, April 2024): a list of the current values, each row with a chevron; a tap opens a separate screen for that one value. The pencil stands once, on the "Suggest an edit" entry.
- **iNaturalist, Edit Observation** (help.inaturalist.org 151000197239): one pencil opens the edit screen; on it most rows are tapped to change, and only the identification carries its own pencil, beside an X to remove it.
- **PatternFly, inline edit**: a pencil switches read-only text into an input; on a full-page edit the fields "should function like any form".
- **Cloudscape, inline edit**: always show visibly that a value is editable; a pencil in table cells.
- **Material 1 (legacy)**: a text field shows a line or a filled box at rest, stronger on hover, 2dp in the main colour on focus.
- Not readable that day: AllTrails, Material 3, Apple's text field page, NN/g.

The pattern: a pencil turns reading into editing, a chevron opens another screen, and a field you type in directly looks like a box. Ours is typed in directly, so a box per field, no pencil. Hidde: "Yes, build both" (2026-12-17); website first. Edit profile's box (.set-edit), border `--field-line`, green on focus, the description as tall as its text.

**The way to that form (2026-12-17, looked up after Hidde: "the screen to click on edit is a bit weird").** Google Maps: "Suggest an edit", with a pencil, is the last row under a place's facts (same screenshot). AllTrails, web: a "Suggest edit" link just below "Review trail" in the reviews (support.alltrails.com 360018930672, through search, the page itself refuses). Our iPhone: a plain system menu of icon rows behind the three dots. Our website drew Suggest an edit and seven report reasons as eight pills in one dropdown. Built on the website ("Yes, build both"): two menu rows (.et-menu), the reasons in Sheet.astro, and Suggest an edit above Something's wrong under Getting there. Both apps have the row since 2026-12-18, and Edit tree in its place on a tree you added. Since 2026-12-28 both apps' three dots hold the same two rows (Hidde: "die onderverdeling is wel lekker rustig"); the four separate faults left the menu.

## Adding to your own collection from the collection itself (2026-12-17, looked up)

Hidde, with a screenshot of a My trees page holding one tree: "Waarom kan ik onder my trees niet gewoon een boom toevoegen?" **Strava** (its help page, read): on iPhone a plus in the upper left of Home and of You, the person's own page; on Android bottom right of the Home feed only. So the 2026-10-01 line that Strava keeps it off the profile is wrong for the iPhone. **Polarsteps** and **Instagram** (search results only, the pages could not be read): a plus top right, at Instagram on the profile too. **iNaturalist's** Me screen: not described. None puts a big button there. Ours, numbers: where the source is known (14 days), 37 phones took the photograph from their photos and 11 used the camera, and a camera glyph does not name that way; 71% of the phones that recorded a tree in 60 days recorded one or two.

**Ours, iPhone and Android, on his yes ("Ja, bouw het") to a mockup:** a Collected row of one or two trees ends in an empty tile with a plus and "Add a tree", the shape and wash of Want to visit's ghost tiles (Hidde, 2026-10-12). It opens the sheet the camera disc opens. None shows the page's two buttons; from three the row is full and the tile goes; with a country chosen it is not drawn. The big button stays off (2026-10-01), the camera disc stays, and the website's page keeps no add control (Hidde, 2026-10-10). Files: addTile in Collect.swift, AddTile in MyTrees.kt; AddTileWalk on both. Read the effect from sighting_recorded by phones with one or two trees.

## Asking whether somebody took the photograph (2026-12-20, looked up)

Hidde, on two screenshots whose makers had to be mailed: "is dat de enige manier we kunnen het niet verder automatiseren?", then "Ja, doe het". One search found no product that asks this at the moment of choosing: iNaturalist's forum ("What is the policy for photos of photos?") shows screens and photographs of screens are sent often and innocently, and says nothing of a question. So nothing was copied here; the parts are ours: the one sheet, a primary and a secondary button, words as short as the question.

What it answers: about ten screenshots in five weeks, each a mail and days of waiting, and one that turned out to be the BBC's. Smallest form: only a picture with plain bands of one colour on two opposite edges is asked about (813 readers' photographs: every known screenshot, no other), yes trims the bands and sends it, no leaves it out. Nothing is stored and no outside service sees a photograph. A yes is no proof; the mail stays for what still looks doubtful. Files: OwnPhotoSheet.astro and image-downsize-js.ts, LibraryPicker.swift and Kit/ScreenshotBars.swift, GalleryPick.kt and ScreenshotBars.kt, photo_checks.py `photo_between_bands()`.

## How long somebody stays signed in, and what signing out ends (2026-12-20, looked up)

Hidde: "hoe snel loggen we mensen eigenlijk uit en wat is conventie". **Google** (its help pages, through search): you stay signed in until you choose sign out, and other devices are signed out one by one from a list of your devices. **Supabase** (docs, read): a session lasts indefinitely by default, and a sign-out without a scope ends every session of the account. Airbnb shows a device history; what its sign-out ends was not found.

**Ours:** signed in until you sign out, on this device only (`scope=local`), on all three surfaces. No list of devices: nobody asked for one.

## A place you pick opens the list halfway (2026-12-23)

Apple Maps and Google Maps bring their sheet to a middle stop for a picked place, from memory; the map moving is what says you went somewhere. Ours raised a low list and left a high one (2026-11-04), so from a full list the jump could not be seen. Hidde, 2026-12-23: always halfway.
