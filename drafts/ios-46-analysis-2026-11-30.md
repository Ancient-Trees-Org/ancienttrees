# Twee vragen over de nieuwe iPhone-versie: wat lost hij op, en is het crashmeten goed genoeg?

30 november 2026. Build 46 is gearchiveerd van 4e5af118e; sindsdien is er op main niets aan de iPhone-app veranderd (alleen de release-commit 057275590). De App Store heeft nu 1.0.4 build 41. Alles wat hieronder "in 46" heet, bereikt winkelgebruikers dus voor het eerst met 46.

Gelezen: quality.py, health.py, data/code-audit.json, escaped.py --report, crashes.py, app_crashes.py (ook --all), data/crash-fixes.json, data/feedback-ledger.json, data/compliance.json, LOG.md 29 en 30 november, en de code zelf voor de restpunten.

## 1. Lossen we alles op?

### Crashes en hangs uit de winkel (build 41)

| Probleem | Bron | In 46? | Blokkeert release? |
|---|---|---|---|
| Crash bij schuiven van de kaart (laagnaam dubbel, TreeMap.swift:1749) | MetricKit 20-11 | Opgelost sinds build 42, zit in 46, met test | Nee |
| Crash bij afbreken van de kaart (SIGSEGV, MapTab-closure) | MetricKit 16-11 | Open: één melding, geen oorzaak gevonden, beantwoord 24-11 | Nee |
| Crash zonder enige regel van ons (SIGTRAP) | MetricKit 15-11 | Open: niets te lezen, beantwoord 24-11 | Nee |
| Hang van 2 s bij de eerste kaarttekening (Metal shader-compiler) | MetricKit 21-11 | Niet van ons, beantwoord 26-11 | Nee |

Elke handtekening van builds 41 tot en met 45 heeft een antwoord in data/crash-fixes.json. Op TestFlight-builds 42 tot en met 46 kwam geen enkele crash binnen, via geen enkele route.

### Open bugs (code-audit en "gevonden door mensen")

| Probleem | In 46? | Blokkeert? |
|---|---|---|
| Twee open APP BUG-rijen (health rood) | Allebei Android (concept-boom in geheugen; tekst onder de tabbalk). Niet iOS | Nee |
| 57 bugs door mensen gevonden in 30 dagen | Alle 57 hebben een test of reden; de iPhone-fixes stonden vóór 30-11 op main, dus in 46 | Nee |
| Lezersfeedback als bug gesloten (5 rijen: land bleef niet staan, boom onder verre plaats, "kan geen bomen toevoegen", Ripon-naam, Android-pin) | Allemaal opgelost; de iPhone-delen zitten in 46 | Nee |
| Leeftijd "about 1" i.p.v. 1,000 (melding 1000138), kaartje veegt niet weg, eigen boom niet te bewerken (1488) | Opgelost, in 46 | Nee |
| Compliance (oranje "Next version" bij iOS) | Twee zinnen op de privacypagina van de website. Geen app-code | Nee |

### Restpunten uit de testrondes van 45 en 46

| Punt | Wat de code zegt | Status | Blokkeert? |
|---|---|---|---|
| Undo staat 4 s in beeld | SaveHeart.swift: vast 4 s. Material noemt 4 tot 10 s; met een knop erin liever 10 s | Open | Nee |
| Lichte flits bij koude start | Automatisch launch screen; niet nagemeten op een toestel | Open, niet gecontroleerd | Nee |
| Notitie wissen zonder Undo | TreeDetail.swift deleteNote(): wist meteen, geen vraag, geen Undo. Onze eigen regel (wissen wat terug kan = Undo) wordt hier niet gevolgd | Open | Nee (je verliest alleen je eigen tekst) |
| Titel op het boomkaartje van de kaart en kop van My trees bij heel grote tekst | Niet opnieuw bekeken na 45 | Open, cosmetisch | Nee |
| Minikaart in Edit tree is Apple's paarse donkere kaart | EditTree.swift gebruikt MapKit, niet onze kaartstijl | Open, jouw visuele keuze | Nee |
| Hoekkaartje op de boompagina blijft licht in donkere modus | MapInset.swift leest UITraitCollection.current in een achtergrondtaak, waarschijnlijk niet de echte stand van het scherm (vermoeden, niet bewezen) | Open | Nee |

**Antwoord 1:** alles wat ernstig is (crashes, bugs van lezers, bugs uit de code-review) is opgelost of beantwoord en zit in 46. Open blijven alleen zes kleine iPhone-punten, alle cosmetisch, plus twee crashes van één keer die we niet kunnen naspelen. Niets daarvan hoeft de release tegen te houden.

## 2. Meten we crashes en hangs goed genoeg?

### Hoe we nu meten

| Route | Wat het ziet | Hoe snel | Status voor 46 |
|---|---|---|---|
| MetricKit (Diagnostics.swift naar Supabase, crashes.py) | Crashes en hangs met stack, alleen van telefoons die analyse delen | Apple levert max. 1x per dag, bij de volgende start: 1 tot 2 dagen | Werkt. Telt alleen winkelbuilds; data-digest zet build 46 in data/store-builds.json zodra hij "Ready for Sale" is (ook tijdens gefaseerde release). Oudere meldingen tellen dan alsnog mee |
| Symboolkaart (crash_symbols.py) | Maakt van een adres een bestand en regel, ook op GitHub | Direct | **Ontbrak voor 46** (en 42 tot 45). Vandaag gemaakt en meegecommit |
| PostHog crash-handler (CrashReporter.swift, `$exception`) | Elke crash, elke telefoon | Bij de volgende start, minuten | **Nooit bewezen op de iPhone**: nul `$exception` van welke iOS-build ook. De releaseregel "No report, no release" is voor Android gedaan, niet voor de iPhone. Ook las app_crashes.py het buildnummer niet uit deze route; vandaag gerepareerd (met test) |
| ExitWatch (`app_exit_abnormal`) | App eindigde terwijl hij open stond: crash, geheugen, watchdog of lege accu | Bij de volgende start | **Nieuw voor winkelgebruikers**: zit niet in 41, wel in 46. Rinkelt bij 2 telefoons of 2x op één telefoon |
| Apple's exit-tellingen (`app_exit_counts`) | Waarom de app eindigde: geheugen, watchdog, bad access | 1x per dag | Komt binnen (builds 44, 45), maar **geen script leest het** |
| App Store Connect / Xcode Organizer | Crashes per versie, alleen analyse-delers | 1 tot 2 dagen | Alleen met de hand |
| Drempels | crashes.py: elke melding rinkelt tot hij beantwoord is (30 dagen); hang bij 2x of 5 s. app_crashes.py: 14 dagen | health.py elke knock (2 uur) | Goed |

### Bereikt een crash op 46 binnen een dag de digest en health?

- Via PostHog en ExitWatch: ja, binnen uren na de volgende start (mits de PostHog-route echt werkt, zie boven).
- Via MetricKit: meestal 1 tot 2 dagen, door Apple's levering. Niet sneller te krijgen.

### Kunnen we tijdens de gefaseerde release per build een crashpercentage lezen?

Nee, niet kant-en-klaar. Er is geen "crash-free sessions" per build. De bouwstenen liggen er wel: PostHog heeft per build `app_open` (telefoons) en `app_exit_abnormal` (telefoons die uitvielen op scherm). Build 41 heeft geen ExitWatch, dus er is geen vergelijking met de vorige versie; 46 wordt de eerste nulmeting.

### Wat ontbreekt, en drie verbeteringen (goedkoopste eerst)

| # | Verbetering | Kost | Wat het oplevert |
|---|---|---|---|
| 1 | **Eén proefcrash op de iPhone** vóór je 46 indient: een debug-build op je telefoon via Xcode, één opzettelijke crash, app opnieuw openen, dan `python3 scripts/app_crashes.py --all --days 1`. Dit is de stap uit RELEASE_CHECKLIST.md die voor de iPhone nooit gedaan is | ~10 minuten, een sessie met jouw telefoon aan de Mac | Zekerheid dat de enige route die élke iPhone-crash ziet ook echt aankomt. Zonder dit weten we het pas bij de eerste echte crash |
| 2 | **iPhone-crashes uit PostHog tot een regel herleiden** met de symboolkaart (app_crashes.py leest nu alleen Android-regels), en crash_symbols.py ook de nieuwste build laten kaarten, niet alleen winkelbuilds | ~1 uur sessiewerk, alleen scripts, geen app-build | Een PostHog-crash op 46 noemt bestand en regel in plaats van een adres, zonder jouw PostHog-sleutel voor dSYM-upload |
| 3 | **Eén regel per build tijdens de uitrol**: van de telefoons die 46 openden, hoeveel vielen uit op scherm, en waarom (Apple's tellingen). In health.py rood boven een drempel, bv. 2% van de telefoons | ~1 tot 2 uur. Een nieuwe regel in de digest vraagt jouw ja; in health.py niet | Een echt crashpercentage per build, dag voor dag, zodat je de gefaseerde release op tijd kunt pauzeren |

**Antwoord 2:** bijna. De vangnetten zijn er (MetricKit, ExitWatch, PostHog) en ze rinkelen tot iemand antwoordt. Twee gaten waren er echt: de symboolkaart van 46 ontbrak (nu gemaakt) en de PostHog-route las het buildnummer van een iPhone-crash niet (nu gerepareerd). Wat ontbreekt: een bewezen proefcrash op de iPhone en een crashpercentage per build.

## Opgepakt op 30 november (na dit rapport)

Alles hieronder zit in de volgende build, niet in 46.

| Punt | Nu |
|---|---|
| Undo 4 s | 10 s met Undo of View; met VoiceOver blijft hij staan tot je antwoordt (iPhone en Android, met tests) |
| Notitie wissen zonder Undo | "Note deleted" met Undo, zet dezelfde woorden terug (beide telefoons) |
| Hoekkaartje licht in donkere modus | Volgt nu licht/donker; bekeken in de simulator |
| Minikaart Edit tree paars | Onze eigen kaart, zoals Android al had |
| Lichte flits bij koude start | Kaart en laadscherm starten in de stand van de app; alleen het opstartscherm van iOS zelf volgt nog de telefoon (kan geen app veranderen) |
| Kaartje en filterknoppen bij heel grote tekst | Naam en soort lopen terug in plaats van afgekapt; filterknoppen groeien tot een grens. Kop van My trees leest al heel |

| Crashmeten | Nu |
|---|---|
| iPhone-crash via PostHog | Leest buildnummer en coderegel (via onze eigen symboolkaart) |
| Crashpercentage per build | `app_crashes.py --rate`; health.py rood bij 2% met 50+ telefoons |
| Symboolkaart | Ook voor de nieuwste build, automatisch na archiveren |
| Proefcrash iPhone | `-crash-now` in debug-builds; stappen in RELEASE_CHECKLIST.md |

**Proefcrash gedraaid (simulator):** de melding "app viel uit terwijl open" komt aan en het script leest hem, met buildnummer. De echte crashmelding van PostHog komt niet: in PostHog staat "Exception autocapture" uit, dus de app zet zijn crashvanger nooit aan. Dat geldt voor elke build tot nu. Aanzetten in PostHog (project 261516, Settings, Error tracking) lost het op zonder nieuwe build.

**Na de ja van 30 november:** exception autocapture staat aan (gratis, kan niets kosten; de website gebruikt geen PostHog). De proefcrash is geslaagd: binnen een minuut in PostHog, en het script wees hem aan als CrashReporter.swift regel 65. Onze eigen proefcrashes tellen niet mee in health.
