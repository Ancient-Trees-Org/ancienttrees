// One tree, and the two actions that matter under it.
//
// The action bar is pinned to the bottom and does not scroll away, which is the
// sharpest thing the AllTrails teardown found: their `Begin` is not merely under
// the elevation chart, it is fixed to the bottom of the phone everywhere the
// route exists. `directions` fired zero times on our website, where the button
// lives at the end of a story somebody has to scroll through.

import SwiftUI
import MapKit
import CoreLocation
import Translation

struct TreeDetail: View {
    let tree: Tree
    /// Set when this page is showing a tree only YOU have. The same page, with
    /// the fields you have not filled in yet open for you to fill (Hidde,
    /// 2026-08-24: "het is dezelfde boom pagina als onze bomen alleen dan dat
    /// de eindgebruiker de velden kan invullen"). A second screen for your own
    /// trees would drift from this one inside a week.
    var mine: Sightings.Sighting? = nil
    let catalogue: Catalogue
    /// Where the phone thinks it is, for the walking view. Defaults to the
    /// tree itself, which is honest when nobody has given us a location: the
    /// line is then zero long rather than wrong.
    var origin: (lat: Double, lng: Double)? = nil
    @Environment(Saved.self) private var saved
    @Environment(Sightings.self) private var sightings
    @Environment(\.dismiss) private var dismiss
    /// Set when the page rose out of a pin's card (TreeRise): its pull down.
    @Environment(PinPull.self) private var pinPull: PinPull?
    /// Set when this page grew out of a pin's card on the map (TreeRise): its
    /// own back arrow and buttons, since it has no navigation bar there.
    @Environment(\.treeSheetClose) private var sheetClose
    @Environment(\.sheetCardRise) private var cardRise
    /// False while the page waits built and hidden under its card (TreeRise).
    @Environment(\.treePageShown) private var pageShown
    /// The page this tree was opened on, for tree_opened (Kit/TreeSource.swift).
    @Environment(\.treeFrom) private var treeFrom
    @State private var editing: EditableField?
    /// Naming the species is a picker rather than a text field, since
    /// 2026-08-29. A typed string cannot group (hard rule 9).
    @State private var choosingSpecies = false
    /// Who sent each reader's photograph here, by Photo.by (PhotoAuthors).
    @State private var photoAuthors: [String: PhotoAuthors.Row] = [:]
    /// True once the server answered, so a line nobody is named on goes away.
    @State private var authorsAsked = false
    @Environment(Account.self) private var account
    @Environment(Nudge.self) private var nudge
    @Environment(ReviewPrompt.self) private var reviewPrompt
    @State private var reporting = false
    /// Suggest an edit (Screens/EditTree.swift SuggestEdit), and whether this
    /// reader has a suggestion on this tree the judge has not closed yet.
    @State private var suggesting = false
    /// The facts row's Add sheet (AddFacts), and which of the two a sign-in
    /// was for.
    @State private var addingFacts = false
    private enum Suggestion: String, Identifiable { case edit, facts; var id: String { rawValue } }
    @State private var suggestSignIn: Suggestion?
    @State private var signedInFor: Suggestion?
    @State private var suggestionPending = false
    /// What the menu item they chose says, seeded into the report.
    @State private var reportOpening: String?
    @State private var placing = false
    /// Edit tree, the one screen for everything on a tree you added.
    @State private var editingTree = false
    /// The field Edit tree opens in, from a line on your own page.
    @State private var editAt: EditTree.Field?

    private func stopSharing() {
        guard let m = mine else { return }
        Task { await SightingSync.unpublish(m, account: account, sightings: sightings) }
    }

    private func report(_ opening: String) {
        reportOpening = opening
        reporting = true
    }
    @State private var removing = false
    @Environment(Navigator.self) private var navigator
    @Environment(\.locationState) private var location
    /// The Collect choice: a photograph, or the tick without one.
    @State private var choosingCollect = false
    /// The collect sheet's second step: removing asks first, as the bookmark
    /// does (Hidde, 2026-10-10, board "Collected, and the way back").
    /// What the choice asked for, run once its sheet has gone, because the
    /// camera is presented by the root and two sheets cannot swap in one frame.
    @State private var afterChoice: (() -> Void)?
    /// For the count in the summary line, which is the vote button drawn small.
    @Environment(VoteCounts.self) private var counts
    /// The hero shows the map instead of the photograph. A swap rather than a
    /// jump to the Map tab, so the reader keeps their place.
    @State private var showingMap = false
    /// The photograph, full screen (Hidde, 2026-09-03: the picture should open
    /// at its original size, on web and in the app). Kit/PhotoViewer.swift.
    @State private var showingPhoto = false
    /// Which of the tree's photographs the viewer opens on. The hero is 0; a
    /// thumbnail sets its own index, because opening every thumbnail on the
    /// first picture is what makes a strip feel broken.
    @State private var photoAt = 0
    /// The viewer was opened by a pinch on the hero, so it opens magnified.
    @State private var photoZoomed = false
    /// Which photograph the hero is showing, swiped (Hidde, 2026-10-13, A2:
    /// the other photographs live inside the lead, Airbnb's corner count,
    /// instead of a strip between the picture and the name).
    @State private var shotAt = 0
    /// The visible page, measured, so the hero can take the lead's shape and
    /// still stop at 60 percent of the screen, as the website does (60svh).
    @State private var pageSize: CGSize = .zero
    @State private var barHeight: CGFloat?
    /// One of YOUR photographs of this tree, full screen.
    @State private var viewingOwn: Sightings.Sighting?
    /// Set while the page is being made, so the button says something is
    /// happening rather than looking dead on a slow connection.
    @State private var preparing = false
    /// What the sheet hands on, and whether it is up.
    /// What goes to the share sheet, and the sheet opens because of it: with a
    /// separate "open" switch it came up empty and stayed so (2026-12-18).
    @State private var sharing: ShareSheet.Parcel?
    @State private var shareFailed = false
    /// The place name for a tree of your own that stands too far from any city
    /// we publish for a link to lead anywhere. Asked once, of Apple's own
    /// geocoder, and never stored: there is no page to open, so this is a
    /// caption rather than a fact about the tree.
    @State private var geocodedPlace: String?
    /// Its country, for the share card's place line only.
    @State private var geocodedCountry: String?
    @State private var confirmingDiscard = false
    /// The name of the tree just saved, while its confirmation sheet shows.
    /// It was a "Tree saved" HUD for a second and a half (DoneHUD.swift), over
    /// a page that barely changes, and Hidde did not see a confirmation at all
    /// (2026-10-14: "you then come on almost exactly the same page which should
    /// have some confirmation in between"). Now the same moment collecting one
    /// of ours gets: CollectSheet's "You found" sheet, icon, title, one line,
    /// Done, and you are on your tree.
    @State private var savedName: String?
    @State private var shareAfterSave = false
    @State private var extraCamera = false
    @State private var extraLibrary = false
    @State private var photoCamera = false
    @State private var photoLibrary = false
    @State private var photoRefused: Permission?
    @State private var pendingShot: UIImage?
    @State private var pendingPicked: LibraryPicker.Picked?
    /// "Merge with another tree" from the ⋯ menu (MergeChooser).
    @State private var merging = false
    // NOTES FROM VISITORS (2026-10-24, Kit/TreeNotes.swift): the list, the
    // sheet that writes one, and the sign-in it asks for first.
    @State private var notes = TreeNotes()
    /// More than three notes: the rest behind "All 6 notes" (2026-12-16).
    @State private var allNotes = false
    /// The four nearest trees of this place, worked out once when the page is
    /// up, never in the body (5,500 distances a frame is a stutter).
    @State private var near: [(tree: Tree, km: Double)] = []
    @Environment(Units.self) private var units: Units?
    @State private var writingNote = false
    @State private var noteText = ""
    @State private var noteSaving = false
    @State private var noteFailed = false
    @State private var noteSignIn = false
    /// The story and access lines in the app's language, on the phone
    /// (Kit/ContentTranslation.swift; Hidde, 2026-12-04).
    @State private var translation = ContentTranslation()
    @Environment(Profiles.self) private var profiles

    /// The live record, so a draft that is saved on this page turns into a
    /// saved tree on this page without being opened again.
    private var live: Sightings.Sighting? {
        mine.flatMap { m in sightings.all.first { $0.id == m.id } ?? m }
    }
    /// YOUR TREE, ON OUR PAGE (Hidde, 2026-12-14, "punt 3 doe het", after an
    /// Android tester found no way to edit the tree she had added once it was
    /// live): the public page of a tree that came from your own sighting keeps
    /// Edit tree in its menu, where everybody else sees Suggest an edit. The
    /// website's rule (edit-tree-js.ts `pending`, `.et-owner`), Google Maps'
    /// Edit on your own contribution. Found by the sighting id the feed carries.
    private var ownRow: Sightings.Sighting? {
        guard mine == nil, account.isSignedIn else { return nil }
        return Sightings.own(sid: tree.sid, in: sightings.all)
    }
    /// The row Edit tree opens: your own page's, or your tree on ours.
    private var editable: Sightings.Sighting? { live ?? ownRow }
    /// A tree still being added (Sightings.Sighting.draft): Save at the foot,
    /// no "added" status yet, and leaving asks first.
    private var isDraft: Bool { live?.draft == true }
    /// "I'm not sure which" (Hidde, 2026-12-01: "dan moet je gewoon doorgaan met
    /// de flow"): the draft page with the shortlist on top and Send at the foot.
    private var isUnsure: Bool { isDraft && live?.isUnsure == true }
    private var unsureAmong: [Tree] { (live?.unsureOf ?? []).compactMap { catalogue.tree($0) } }
    @State private var sentUnsure = false
    /// What is being typed on a tree still being added (DraftFields).
    @State private var entry = DraftEntry()

    /// Send on the unsure page: the photograph and what was added go to your
    /// log as before (no tree named, nothing ticked), and the "could not tell
    /// which tree" report carries the shortlist and their line beside it, from
    /// "app:collect-unsure" as it always came (Android's Collector.saveUnsure).
    private func sendUnsure() {
        entry.commit(to: sightings)
        guard let m = live, let s = sightings.commit(m.id) else { return }
        let among = unsureAmong
        let city = catalogue.nearest(to: s.lat, s.lng, limit: 1, withinKm: 30).first?.tree.city ?? ""
        sentUnsure = true
        Task {
            var d = Submission.Draft()
            d.kind = .correction
            d.tree = s.id.uuidString
            d.city = city
            d.locationHint = String(format: "%.5f, %.5f (%@)", s.lat, s.lng, s.fixNote ?? "")
            let apart = s.note.trimmingCharacters(in: .whitespacesAndNewlines)
            d.why = "could not tell which tree: "
                + among.map { "\($0.name) (\($0.id))" }.joined(separator: "; ")
                + (apart.isEmpty ? "" : "\nTells it apart: \(apart)")
            _ = await Submission.send(d, from: "app:collect-unsure",
                                      token: await account.freshToken())
        }
    }

    /// The link and the card, for the button at the foot and the sheet after Save.
    private func shareMine() {
        guard let m = live ?? mine, !preparing else { return }
        preparing = true
        Task {
            let url = await SightingSync.publish(m, account: account, sightings: sightings)
            preparing = false
            guard let url else { shareFailed = true; return }
            sharing = .init(items: [url, ShareCard.render(
                photo: sightings.thumbnail(m, maxPixel: 1600), name: tree.name,
                place: minePlaceLine, species: tree.species)])
        }
    }

    private func saveDraft() {
        entry.commit(to: sightings)
        guard let m = live, let s = sightings.commit(m.id) else { return }
        savedName = s.name
        let city = catalogue.nearest(to: s.lat, s.lng, limit: 1, withinKm: 30).first?.tree.city
        Task { await Submission.offer(s, city: city, account: account, sightings: sightings) }
    }

    /// How far the white page lies over the picture's foot.
    private static let lip: CGFloat = 20

    var body: some View {
        ZStack(alignment: .bottom) {
            // THE PAGE AND ITS BAR ERASED AS WHOLES (2026-12-11, build 51's
            // release.py: ScreenDepthTests crashed building TreeDetail on iOS 26).
            AnyView(ScrollView {
                // A RHYTHM, not one gap repeated (Hidde, 2026-08-26: "de
                // spacing op een detailpagina is helemaal vreselijk, kijk daar
                // eens naar conventies hoe je zo'n pagina opbouwt").
                //
                // It was a single VStack at 16 points, so the space between a
                // name and its species was the same as the space between two
                // unrelated sections, and a page where everything is equally
                // far apart has no hierarchy at all: the eye cannot tell what
                // belongs to what.
                //
                // Every reference builds one the same way. Airbnb's listing,
                // AllTrails' trail and Apple Maps' place all run the hero edge
                // to edge with no margin, group what belongs together tightly,
                // and put real air between sections. So: 28 between sections,
                // 10 inside a group, and the picture full bleed.
                VStack(alignment: .leading, spacing: 0) {
                    // THE PAGE SLIDES OVER THE PHOTOGRAPH (Hidde, 2026-10-30:
                    // "dat het witte een effect heeft waarbij het over die
                    // foto gaat"): the parallax header of Apple Music's artist
                    // pages and most travel apps. The hero keeps half the
                    // scroll, so the white page below overtakes it. Only an
                    // offset, worked out by the renderer each frame, never a
                    // layout pass: the freeze on Hidde's phone is the reason
                    // to keep per-frame work this small.
                    hero
                        .overlay(alignment: .top) { barScrim }
                        .visualEffect { content, proxy in
                            content.offset(y: -min(0, proxy.frame(in: .scrollView).minY) * 0.5)
                        }
                        .zIndex(0)
                    VStack(alignment: .leading, spacing: 28) {
                    // ONE GROUP: what this tree IS. The name, where it stands
                    // and the facts are not three sections, and giving them the
                    // 28 point section gap put 53 points of air between the
                    // place and the first label (Hidde, 2026-09-04: "de spacing
                    // verticaal tussen titel ondertitel en dan years old is te
                    // groot, kijk ff hoe dat hoort").
                    //
                    // Measured on the SE before changing anything: the title
                    // ends at 502, the place TEXT sits at 523 to 541 inside a
                    // 44 point tap target that runs to 554, and "Years old" is
                    // at 594. So three things stacked: 13 points of tap area
                    // below the text, then the 28, then the card's own 12 point
                    // inset. The rhythm this file already follows (28 between
                    // sections, 10 inside a group, from Airbnb, AllTrails and
                    // Apple Maps) was being applied to the wrong boundary.
                    //
                    // Grouped at 8, so the visible gap becomes about 21 to the
                    // card's edge and the card's own inset carries the rest.
                    // The 28 still separates this whole group from the story.
                    VStack(alignment: .leading, spacing: 8) {
                    // ONE LINE BETWEEN THE PICTURE AND THE NAME: who took it, with
                    // the heart (photographerLine). Add a photo stands on the
                    // photograph (2026-12-16).
                    // TYPE-ERASED SECTIONS (2026-12-01, build 47 crashed twice on a stranger's
                    // phone opening a tree: SIGBUS on the stack in TreeDetail.body, Swift
                    // instantiating the page's one huge nested view type). AnyView around
                    // each section keeps that type shallow. TreeDetailDepthTests.
                    AnyView(photographerLine)
                    if !isDraft || isUnsure { AnyView(header) }
                    // THE CONFIRMATION, WHERE YOU LAND (Hidde, 2026-09-01: "ook
                    // krijg je geen bevestiging dat iets is opgeslagen"). It
                    // sat under the story, which is below the fold on every
                    // phone, so the one moment it was written for was the one
                    // moment nobody saw it.
                    //
                    // The convention it follows is in CONVENTIONS.md, "Landing
                    // after you have added something": Google Maps thanks you
                    // as you submit and then keeps the state on the item until
                    // the review is over, and Apple's HIG puts status feedback
                    // beside the thing it describes rather than in an alert.
                    // A toast alone would not do: it leaves no trace, and
                    // somebody opening this page an hour later has no way to
                    // ask what happened to their tree.
                    if mine != nil && !isDraft { AnyView(mineStatus) }
                    if mine == nil && suggestionPending { AnyView(suggestionCard) }
                    // ONE BLOCK, because it answers one question: what a
                    // person needs to know before setting off (2026-09-04,
                    // after Hidde walked eight drawings of it). Two columns
                    // for the facts that are short, then the lines that need
                    // words, in the order they matter: where it is, and
                    // whether they can get in.
                    //
                    // A TICKET IS THE FIRST THING TO KNOW (Hidde, 2026-08-26:
                    // "dat betaald is dermate belangrijk dat die informatie
                    // met datzelfde ticketje bovenaan moet staan, boven been
                    // here worth to visit"). It stays high, and it keeps its
                    // own blue rather than gold: gold means paid-by-us
                    // everywhere in this app, and sharing it made a garden's
                    // entrance fee read as one of our own tiers (2026-08-25).
                    if mine == nil { AnyView(facts) } else if isDraft { AnyView(draftFields) } else { AnyView(ownFacts) }
                    }
                    .task(id: tree.id + (account.session?.userId ?? "") + (pageShown ? "+" : "")) {
                        guard pageShown else { return }
                        if near.isEmpty, mine == nil { near = nearest() }
                        await loadPhotoAuthors()
                    }
                    // THE SEASONS ROW under the facts (Hidde, 2026-10-31: "op
                    // mobile ... zit het wel in weg" directly under the photo).
                    // Above the story on every surface (Hidde, 2026-12-22).
                    if mine == nil { AnyView(seasonsRow) }
                    // YOUR PHOTOGRAPHS OF THIS TREE, high, because they are
                    // the reason somebody who has been here opens the page
                    // again. See Sightings.ofTree for how they went missing.
                    AnyView(yourPhotos)
                    // THE WHOLE VOTE SITS HERE, above the story (Hidde,
                    // 2026-09-04: "de hele interactie moet daarboven zitten en
                    // niet meer onderaan qua thumbs").
                    //
                    // It spent this morning below the story on the reference
                    // argument that Google Maps and AllTrails put rating under
                    // description, with a COUNT high in the summary line
                    // standing in for it. The flaw is in that stand-in: the
                    // count renders only where a count exists, which is almost
                    // nowhere yet, so on nearly every tree the top of the page
                    // offered nothing at all and the only way to answer the
                    // question was to scroll past the story. A control that is
                    // invisible until somebody else has used it cannot collect
                    // the first vote.
                    //
                    // Not on your own tree: a vote on whether YOUR tree is
                    // worth the visit is a question to nobody, and the access
                    // and transport lines are ours to research, not blanks for
                    // you to fill about a tree you already stood at.
                    if mine == nil || (!isDraft && !tree.story.isEmpty) { AnyView(story) }
                    if mine != nil, !isDraft { AnyView(morePhotosRow) }
                    // THE ORDER OF THE REFERENCES (2026-10-24, AllTrails,
                    // Google Maps, komoot): the practical rows before the
                    // contributions, the contributions before the sources.
                    // Add a photo sits with the notes now, not under the story.
                    // Notes above Getting there (Hidde, 2026-10-24 16:09: "onder
                    // getting there te veel niet interessante info om zo hoog
                    // te staan, dus omwisselen"). Same on the website.
                    if mine == nil { AnyView(notesSection) }
                    if mine == nil { AnyView(gettingThere) }
                    // The "Nobody has photographed this one" card is gone
                    // (Hidde, 2026-08-26: "die mag helemaal weg"). It was a
                    // paragraph explaining a control that now exists: the
                    // camera in the photograph's corner says the same thing by
                    // being a camera, on every tree, whether or not there is
                    // already a picture.
                    // "Report a problem" used to sit here and open the generic
                    // contribute form, which greeted somebody who wanted to
                    // report a wrong pin with a picker whose first row reads "A
                    // tree we are missing" and three empty fields asking which
                    // place and which tree (Hidde, 2026-08-25: "die flow loopt
                    // totaal niet"). It was also the second report control on
                    // one page: WorthItView above already carries "Something's
                    // wrong" and the five chips that name what is actually
                    // wrong, which is the flow the website runs and the one a
                    // run can act on. One page, one way to say it.
                    // Last line on the page, and only where the licence asks
                    // for it. CC BY and BY-SA oblige a credit; CC0 and public
                    // domain do not and get none. Moving it here is allowed
                    // ("in any reasonable manner"), removing it is not.
                    // WHERE TO GO NEXT, as the same facets Explore already
                    // browses by (Hidde, 2026-08-26: "onderaam de boom detail
                    // pagina discover more in city, park or country,
                    // verschillende knoppen, kijk naar deze conventie,
                    // categorien die je ook op explore hebt staan").
                    //
                    // The convention is a row of chips rather than a list of
                    // links: AllTrails closes a trail page with "Nearby trails"
                    // and its own facet pills, Google Maps closes a place with
                    // "More places nearby". A reading page that simply stops is
                    // a dead end, and this page had one.
                    if mine == nil { AnyView(whereNext) }
                    if !hasPhotographer, let p = shownPhoto, let c = Photos.credit(p) {
                        creditText(p, c)
                    }
                    Color.clear.frame(height: 90)   // room for the pinned bar
                        // The pull down to the card listens here (TreeRise).
                        .background { if let p = pinPull { ScrollPullHook(pull: p) } }
                    }
                    .padding(.horizontal, 20)
                    .padding(.top, 20)
                    .frame(maxWidth: .infinity, alignment: .leading)
                    // The page's own white, rounded where it meets the picture
                    // it slides over, drawn above the hero.
                    .background(Color(.systemBackground),
                                in: UnevenRoundedRectangle(topLeadingRadius: Self.lip, topTrailingRadius: Self.lip))
                    // Over the picture's foot from the start, so the round
                    // corners show the photograph (2026-12-16).
                    .padding(.top, -Self.lip)
                    .zIndex(1)
                }
            }
            .onGeometryChange(for: CGSize.self) { $0.size } action: { pageSize = $0 }
            // THE PHOTOGRAPH RUNS UP UNDER THE BAR (Hidde, 2026-10-14: "can
            // the photo not sit behind the buttons so you win some space").
            // Airbnb's listing, AllTrails' trail page and komoot's tour all
            // start the picture at the top of the screen with the round
            // buttons floating on it; the white band above our photo was the
            // navigation bar's own area doing nothing.
            .ignoresSafeArea(edges: .top)
            // A field you typed in lets go as you scroll on (DraftFields; the
            // number pad has no Return).
            .scrollDismissesKeyboard(.interactively)
            .modifier(HeroBarBackground()))
            AnyView(actionBar
                // The snackbar ("Added to Want to visit") stands on this bar.
                .onGeometryChange(for: CGFloat.self) { $0.size.height } action: { barHeight = $0 }
                .preference(key: SnackLift.self, value: barHeight)
                // On the bar and not on the page: the page already carries the
                // Remove dialog, and SwiftUI shows only one dialog per view, so
                // a second one there never appeared (2026-09-26). An alert,
                // because iOS 26 draws a dialog as a popover from its anchor
                // and drops the cancel button with it.
                .sheet(isPresented: $confirmingDiscard) {
                    BrandSheet(
                        title: String(localized: "Discard this tree?"),
                        message: String(localized: "You will lose the photograph and what you have filled in."),
                        buttons: [
                            .destructive(String(localized: "Discard"), id: "discard-confirm") {
                                confirmingDiscard = false
                                if let m = live { sightings.remove(m.id) }
                                leave()
                            },
                            .secondary(String(localized: "Keep editing"), id: "draft-keep-editing") { confirmingDiscard = false },
                        ])
                })
        }
        .brandGround()
        // ITS OWN BUTTONS ON THE MAP (TreeRise): back, share and report ride
        // the page up out of the card, drawn by the layer above the page.
        .onAppear {
            if let close = sheetClose, !isDraft { cardRise?.bar = AnyView(riseBar(close)) }
        }
        // The name renders once, in the body's own heading; a second copy in
        // the bar was the "title twice" mess from the findings list.
        .navigationTitle("")
        .navigationBarTitleDisplayMode(.inline)
        // A draft asks before it is thrown away, so the system back (and its
        // swipe) gives way to one that asks.
        .navigationBarBackButtonHidden(isDraft)
        .toolbar {
            if isDraft {
                ToolbarItem(placement: .topBarLeading) {
                    Button { confirmingDiscard = true } label: {
                        Image(systemName: "chevron.left")
                    }
                    .accessibilityLabel("Back")
                    .accessibilityIdentifier("draft-back")

                }
            }
        }
        .fullScreenCover(isPresented: $photoCamera, onDismiss: openFlowWithPhoto) {
            CameraPicker { image in pendingShot = image }.ignoresSafeArea()
        }
        .fullScreenCover(isPresented: $photoLibrary, onDismiss: openFlowWithPhoto) {
            LibraryPicker(limit: 1 + Sightings.maxExtras) { p in pendingPicked = p }.ignoresSafeArea()
        }
        .sheet(item: $photoRefused) { which in
            PermissionRecovery(permission: which,
                               onDecline: which == .camera ? {
                                   photoLibrary = true
                               } : nil)
        }
        .fullScreenCover(isPresented: $extraCamera) {
            CameraPicker { image in
                if let image, let m = live {
                    sightings.addExtra(m.id, image: image, month: Sightings.month(of: Date()))
                }
            }.ignoresSafeArea()
        }
        .fullScreenCover(isPresented: $extraLibrary) {
            LibraryPicker(limit: max(1, Sightings.maxExtras - (live.map { sightings.extraImages($0).count } ?? 0))) { p in
                guard let p, let m = live else { return }
                // Each with the month its file says, nil when it does not.
                let months = [Sightings.month(of: p.taken)] + p.extraMonths
                for (n, img) in ([p.image] + p.extras).enumerated() {
                    sightings.addExtra(m.id, image: img, month: n < months.count ? months[n] : nil)
                }
            }.ignoresSafeArea()
        }
        .toolbar {
            // Only ours can be shared: a tree only you have has no address on
            // the web to send anybody to, and inventing one would send them to
            // a 404. It gets a share button the day these get a page.
            if mine == nil {
                    ShareTo(url: URL(string: "https://ancienttrees.app" + tree.url)!,
                        subject: tree.shownName,
                        message: "\(tree.shownName), \(tree.shownCity).",
                        label: String(localized: "Share this tree"), from: "tree")
                // THE SAME ELLIPSIS ON OUR TREES (Hidde, 2026-08-26: "we hadden
                // daar rechtsboven drie puntjes bedacht waar je eigenlijk alle
                // feedback kon geven... goed om die ook te herhalen op de
                // algehele boompagina's die wij maken").
                //
                // The menu existed only on a tree you added yourself, so the
                // 1,840 trees where our own facts might be wrong had no way to
                // say so beyond a thumbs down. That is backwards: readers are
                // the correction layer on this whole project, and the pages
                // that most need correcting are ours.
                //
                // Same glyph, same place, different verbs. Nothing here edits
                // anything, because these are not the reader's trees to edit:
                // every item opens the report we already have, prefilled with
                // this tree, which is the channel Step 0b already processes.
                // A GAP THAT SPLITS THE GLASS. iOS 26 gathers trailing toolbar
                // items into one capsule, so share and report shared a pill
                // while the back button and the camera on the photograph each
                // wore their own circle. Three controls on one screen drawn
                // two different ways is the inconsistency he saw. A
                // ToolbarSpacer is the platform's own way to break the group,
                // and it lands on the convention every reference uses over a
                // hero image: one round button per control, evenly spaced.
                // Guarded, because this app runs from iOS 18 and the spacer
                // arrived in 26. On 18 there is nothing to split: that older
                // toolbar draws no glass around a group, so the two controls
                // already read as two.
                // TWO GUARDS, not one, and the second is the one that was
                // missing. `#available` decides whether a device may RUN this;
                // the symbol still has to EXIST when it compiles, and the SDK
                // that has it ships with Xcode 26. This desk has that and the
                // CI runner has Xcode 16.4, so the gate could not build what
                // was written here (2026-08-26).
                // NO SPACER SINCE 2026-10-14 (Hidde: "feels a lot of button
                // space over the picture"): share and report share one glass
                // capsule, iOS 26's own grouping, as Apple Maps and Photos
                // draw their trailing pair. Airbnb and AllTrails keep two or
                // three small controls over a hero; three separate circles was
                // the heaviest of all of them.
                // The bookmark at the top too, beside Save in the bar (Hidde,
                // 2026-12-16, AllTrails' own pair).
                ToolbarItem(placement: .topBarTrailing) { SaveHeart(tree: tree, look: .inToolbar) }
                ToolbarItem(placement: .topBarTrailing) {
                    Menu {
                        oursMenuItems
                    } label: {
                        // A REPORT ICON, not three dots (Hidde, 2026-08-26:
                        // "de drie puntjes moeten een report icoon worden").
                        // He is right that the glyph was lying about the menu:
                        // an ellipsis promises "more of the usual" and every
                        // item under this one is a way of telling us something
                        // is wrong. Apple's own Report a Concern uses this
                        // symbol, so it is the convention rather than a pick.
                        // The menu on a tree somebody added themselves keeps
                        // its ellipsis, because that one really is edit and
                        // remove.
                        // Sized by the toolbar, not by us: see ShareTo.swift
                        // for why a hand-rolled 44 point box inside a toolbar
                        // item is what pushed these two apart.
                        Image(systemName: "ellipsis")
                            .font(.system(size: 17, weight: .semibold))
                    }
                    .accessibilityIdentifier("ours-menu")
                    .accessibilityLabel("Report a problem")
                }
            } else {
                // AN ELLIPSIS, TOP RIGHT, which he asked me to check rather
                // than assume (Hidde, 2026-08-25: "is het niet meer conventie om
                // 3 puntjes rechtsboven te doen en dan allerlei aanpas en
                // verwijder opties te geven? not sure check it please").
                //
                // It is. Photos, Notes, Files and Apple Maps all keep "what else
                // can I do to this thing" behind `ellipsis.circle` in the
                // navigation bar, and all of them put the destructive item last
                // and marked, behind a confirmation. So this is that menu and
                // nothing invented: the three fields you can fill, then Remove.
                //
                // Removing was not possible at all before this. A tree you added
                // could be edited and never taken back, which for a photograph
                // of your own garden is the wrong way round.
                if !isDraft {
                ToolbarItem(placement: .topBarTrailing) {
                    Menu {
                        mineMenuItems
                    } label: {
                        Image(systemName: "ellipsis.circle")
                            .font(.system(size: 17, weight: .semibold))
                    }
                    .accessibilityIdentifier("mine-menu")
                    .accessibilityLabel("More")
                }
                }
            }
        }
        .sheet(isPresented: Binding(get: { savedName != nil }, set: { if !$0 { savedName = nil } }), onDismiss: {
            // The system share sheet, once this one is gone; without it, the question
            // about hearing when this tree is on the map (Kit/Push.swift Why).
            if shareAfterSave { shareAfterSave = false; shareMine() }
            else { Push.shared.did(.added, tree.shownName) }
        }) {
            BrandSheet(
                // The name under the title, not in it: a tree not yet named
                // is "A tree in Amsterdam", and "You added A tree in
                // Amsterdam" reads wrong. No "with your photograph": a tree
                // can be saved without one.
                // "Saved", the word on the button just pressed, and Done in green:
                // with Share there a reader thought sharing was the saving (Hidde, 2026-12-29).
                title: String(localized: "Your tree is saved"),
                buttons: [.primary(String(localized: "Done"), id: "saved-done") { savedName = nil },
                          .secondary(String(localized: "Share your tree"), "square.and.arrow.up", id: "saved-share") { shareAfterSave = true; savedName = nil }],
                // WHAT HAPPENS NEXT (Hidde, 2026-12-14, his words chosen from
                // three: the Perth ambassador thought her tree had gone). Ink,
                // not the name's grey, so it reads as the sentence it is.
                extra: {
                    if let m = mine {
                        Image(uiImage: ShareCard.render(photo: sightings.thumbnail(m, maxPixel: 1600), name: tree.name,
                                                        place: minePlaceLine, species: tree.species))
                            .resizable().scaledToFit()
                            // Smaller on a short screen, so Done stays in sight.
                            .frame(height: pageSize.height < 700 ? 220 : 330)
                            .clipShape(.rect(cornerRadius: 18))
                            .shadow(color: .black.opacity(0.18), radius: 14, y: 6)
                            .padding(.top, 18)
                    }
                    Text(String(localized: "We'll look into its species, age and story. If it's worth a detour, we'll put it on the map for everyone. It stays in your trees either way."))
                        .font(.system(size: 15))
                        .foregroundStyle(Brand.ink)
                        .multilineTextAlignment(.center)
                        .fixedSize(horizontal: false, vertical: true)
                        .padding(.top, 14)
                        .accessibilityIdentifier("saved-next")
                })
        }
        // AFTER SEND on the unsure page: the thank-you it always had, and Done
        // closes the page (nothing was added to your trees as a tree of yours).
        .sheet(isPresented: $sentUnsure, onDismiss: { leave() }) {
            BrandSheet(
                icon: "paperplane.fill",
                title: String(localized: "Thank you, that helps"),
                message: String(localized: "We will work out which tree it is from your photograph, and your log will show it once we know."),
                buttons: [.primary(String(localized: "Done"), id: "collect-unsure-done") { sentUnsure = false }])
        }
        .fullScreenCover(isPresented: $showingPhoto) {
            if let p = tree.photo {
                PhotoViewer(photo: p, photos: tree.shots, startAt: $photoAt,
                            title: tree.shownName, isPresented: $showingPhoto, authors: photoAuthors,
                            // Only where the tree has a page (the toolbar's rule).
                            shareURL: mine == nil ? URL(string: "https://ancienttrees.app" + tree.url) : nil,
                            shareMessage: "\(tree.shownName), \(tree.shownCity).",
                            // Back on the page at the picture you closed on.
                            onPage: { i in if tree.shots.indices.contains(i) { shotAt = i } },
                            startZoomed: $photoZoomed)
            }
        }
        .fullScreenCover(item: $viewingOwn) { s in
            PhotoViewer(title: tree.shownName,
                        isPresented: Binding(get: { viewingOwn != nil },
                                             set: { if !$0 { viewingOwn = nil } }),
                        local: sightings.image(s),
                        // Your photo of one of OUR trees can go on its own; a
                        // tree only you have keeps "Remove this tree", since
                        // its photograph is the tree. The tick stays either way.
                        onDelete: s.id == mine?.id ? nil : {
                            sightings.remove(s.id)
                            navigator.snack = .init(text: String(localized: "Photo deleted"), symbol: "trash")
                        },
                        startZoomed: $photoZoomed)
        }
        .sheet(item: $sharing) { ShareSheet(items: $0.items) }
        .sheet(isPresented: $choosingCollect, onDismiss: {
            let run = afterChoice
            afterChoice = nil
            run?()
        }) { collectChoice }
        // NEWS IS THE SNACKBAR, never a box you have to close (the one-sheet
        // rule, 2026-10-10): a failed share says so at the foot and leaves.
        .onChange(of: shareFailed) { _, failed in
            guard failed else { return }
            shareFailed = false
            navigator.snack = .init(text: String(localized: "That did not send. Try the link again when you have signal."),
                                    symbol: "wifi.exclamationmark")
        }
        .sheet(isPresented: $removing) {
            BrandSheet(
                title: String(localized: "Remove \(tree.shownName) from your trees?"),
                message: String(localized: "Your photograph goes with it. Anything you already sent us stays with us."),
                buttons: [
                    .destructive(String(localized: "Remove"), id: "remove-mine-confirm") {
                        removing = false
                        if let m = mine {
                            sightings.remove(m.id)
                            leave()
                        }
                    },
                    .secondary(String(localized: "Keep it")) { removing = false },
                ])
        }
        // Suggest an edit's screen, sign-in and Pending check, hung on a background
        // view so the page's own modifier chain stays short enough to type-check.
        .background { suggestHost }
        // Captured by name, so the page draws again when it changes: read only inside
        // the closure, the first sheet on a page was built with the empty value from
        // before the tap and the report opened blank (TreeMenuWalk, 2026-12-28).
        .sheet(isPresented: $reporting) { [reportOpening] in
            ContributeView(about: tree, opening: reportOpening)
        }
        .fullScreenCover(isPresented: $placing) {
            // Full screen, because the job is to find one trunk on a map and a
            // sheet would give it half a phone to do it in.
            PlacePin(tree: tree, catalogue: catalogue,
                     onPlaced: live.map { m in { c in sightings.update(m.id, at: (c.latitude, c.longitude)) } })
                .environment(account)
        }
        .fullScreenCover(isPresented: $editingTree, onDismiss: { editAt = nil }) { [editAt] in // as the report's
            if let m = editable {
                EditTree(sighting: m, catalogue: catalogue, nearbySpecies: nearbySpecies, onRemove: {
                    sightings.remove(m.id)
                    leave()
                }, published: mine == nil ? tree : nil, onSuggested: suggested, startAt: editAt)
                .environment(sightings)
                .environment(account)
            }
        }
        .sheet(isPresented: $merging) {
            if let m = live {
                MergeChooser(catalogue: catalogue, origin: (m.lat, m.lng)) { t in
                    merge(m, into: t)
                }
            }
        }
        .sheet(isPresented: $choosingSpecies) {
            SpeciesChooser(catalogue: catalogue,
                           nearby: nearbySpecies,
                           current: tree.commonName) { picked in
                guard let m = mine else { return }
                sightings.update(m.id, species: picked)
            }
        }
        .onDisappear {
            // The PAUSE, which is where Apple says the ask belongs: the
            // reader finished a tree and is back on a list. Nothing is
            // presented from here, because a view that is leaving the
            // hierarchy is a bad place to present from; this only raises
            // the flag the root watches. See Kit/ReviewPrompt.swift.
            if pageShown { reviewPrompt.consider() }
        }
        // A page that went back down into its card (TreeRise) stays built,
        // so going down is its pause.
        .onChange(of: pageShown) { was, now in
            if was && !now { reviewPrompt.consider() }
        }
        // Again each time it is seen: a page waiting under its card is not
        // an open (TreeRise).
        .task(id: pageShown) {
            guard pageShown else { return }
            // `near`: within 25 km of the last fix this phone had, yes, no or
            // unknown, and never the fix itself (2026-10-10). It tells a first
            // visit that found a tree to walk to from one browsing Lisbon from
            // a sofa in Ohio, which is the difference between the product
            // happening and a catalogue being read.
            let near = LocationProvider.remembered.map {
                Geo.km($0, (lat: tree.lat, lng: tree.lng)) <= 25 ? "yes" : "no"
            } ?? "unknown"
            // `from`: the page or shelf it was opened from (Hidde, 2026-11-27).
            Measure.event("tree_opened", ["tree": mine == nil ? tree.id : "own", "near": near,
                                          "from": TreeSource.take(page: treeFrom)])
            if let m = mine, minePlace == nil || Sightings.wantsTown(m.place), geocodedPlace == nil {
                let marks = try? await CLGeocoder()
                    .reverseGeocodeLocation(CLLocation(latitude: m.lat, longitude: m.lng))
                geocodedPlace = marks?.first?.locality ?? marks?.first?.administrativeArea
                geocodedCountry = marks?.first?.country
                // Kept with the tree: "A tree in Knaresborough", not "near
                // Ripon" (Plus answer, 2026-11-22).
                if let town = marks?.first?.locality { sightings.namePlace(m.id, town: town) }
            }
            // Three trees LOOKED AT is the review ask's threshold (Hidde,
            // 2026-09-04). Counted here beside the measurement because this
            // is the same event; only our own catalogue counts, since a
            // tree somebody added themselves is one they already knew.
            if mine == nil { reviewPrompt.saw(tree.id) }
            // Debug scaffolding, same family as -tab, -select and -collected:
            // simctl cannot tap, and a screen that only exists after a tap is a
            // screen that ships unlooked at.
            // A screen no argument can open is a screen that ships unseen
            // (CLAUDE.md), so the pin picker gets its argument in the same
            // commit as the picker.
            if ProcessInfo.processInfo.arguments.contains("-placepin") { placing = true }
            if ProcessInfo.processInfo.arguments.contains("-speciespick") { choosingSpecies = true }
            if ProcessInfo.processInfo.arguments.contains("-edittree"), mine != nil { editingTree = true }
            if ProcessInfo.processInfo.arguments.contains("-suggestedit"), mine == nil { suggesting = true }
            if ProcessInfo.processInfo.arguments.contains("-addfacts"), mine == nil { addingFacts = true }
            // A screen no argument can open is a screen that ships unseen, and
            // the viewer is a screen (appsweep.py says so in its own comment).
            if ProcessInfo.processInfo.arguments.contains("-photo") { showingPhoto = true }
            // The collect sheet (2026-10-10), so it can be looked at without a
            // tap: -collectsheet opens it in whichever state the tree is in.
            if ProcessInfo.processInfo.arguments.contains("-collectsheet") { choosingCollect = true }
        }
        .onChange(of: kmAway, initial: true) { _, d in
            nearTree = Self.staysNear(was: nearTree, km: d)
        }
    }

    /// The photograph, or the species drawn, edge to edge. AllTrails leads every
    /// route with a picture and it is most of why their pages feel like an
    /// invitation rather than a database record.
    ///
    /// The credit sits UNDER it rather than painted across it.
    ///
    /// This is the only place the attribution appears now, which is deliberate:
    /// cards stopped carrying it on 2026-08-20 because a dark chip over the
    /// trunk is the one thing on a card that is not the tree. A CC BY or BY-SA
    /// licence obliges a credit and this is it, in the ordinary place a caption
    /// goes, which is also what every image search and Wikipedia's own apps do.
    /// THE BAR'S BUTTONS STAY READABLE ON iOS 18 (2026-11-04, a customer walk
    /// on an iOS 18.6 phone: the green "< Back" and the share and report
    /// icons sat bare on the photograph and vanished into dark leaves). iOS 26
    /// draws each bar button in its own round glass circle, so this is only
    /// for the older system: a soft fade from the page's own background at
    /// the top of the photograph to clear, the way Photos and Maps keep their
    /// bar legible over a picture. The system Back and its swipe stay as
    /// they are.
    @ViewBuilder private var barScrim: some View {
        if #available(iOS 26, *) {
            EmptyView()
        } else {
            // Near-solid down to just below the buttons (they sit about 80
            // points down), then gone, so the photograph keeps its top third.
            LinearGradient(stops: [
                .init(color: Color(.systemBackground).opacity(0.92), location: 0),
                .init(color: Color(.systemBackground).opacity(0.8), location: 0.6),
                .init(color: Color(.systemBackground).opacity(0), location: 1),
            ], startPoint: .top, endPoint: .bottom)
                .frame(height: 150)
                .allowsHitTesting(false)
                .accessibilityHidden(true)
        }
    }

    /// The photograph the hero is showing, full screen; the add page opens nothing.
    private func openHero(zoomed: Bool) {
        guard shotAt < tree.shots.count else { return }
        photoAt = shotAt
        photoZoomed = zoomed
        showingPhoto = true
    }

    private var ownInHero: Sightings.Sighting? { mine ?? (tree.photo == nil ? yourShots.first : nil) }

    @ViewBuilder private var hero: some View {
        if showingMap {
            // The swap's other face: the same box, the same corners, the map
            // where the photograph was, and the photograph's own thumbnail in
            // the corner to swap back. One control, two directions.
            Color.clear
                .frame(height: heroHeight)
                .overlay {
                    // The photograph's own height, so the swap fills the same
                    // box (Hidde, 2026-10-14: it was a fixed 240 and left a band).
                    MapInset(lat: tree.lat, lng: tree.lng, side: nil, height: heroHeight, waits: false)
                }
                .clipped()
                // THE WHOLE PICTURE IS THE WAY TO THE REAL MAP (Hidde,
                // 2026-08-29: "als je op een detailpagina bent van een boom en
                // je klikt op het kaartje kan daarna de hele afbeelding wel als
                // knop functioneren om de map groter te openen").
                //
                // Same move he asked for on the city page, for the same reason:
                // once the hero IS a map, a 44 point icon in the corner is a
                // small target for a large obvious thing. The icon stays as the
                // sign that it expands, which is what the city preview does with
                // its Expand map label; it is no longer the only way in.
                //
                // A tap gesture rather than a Button around the box. A Button's
                // reported frame is the union of everything inside it, and this
                // one holds a UIKit map view whose layer sits on a half point,
                // so it measured 403.3 on a 402 point screen and kept the layout
                // gate red. The overlays below sit on top and keep their own
                // taps.
                .contentShape(.rect)
                .onTapGesture { navigator.push = .treeMap(tree.id) }
                .accessibilityElement(children: .contain)
                .overlay(alignment: .bottomTrailing) {
                    // THE SAME CONTROL, POINTING THE OTHER WAY (Hidde,
                    // 2026-08-26: "dan wil je die actie om terug te gaan naar
                    // de foto precies dezelfde UI geven als hoe de map wordt
                    // getoond op de foto, en dan met een preview van de foto
                    // als je die hebt"). A rounded thumbnail in the corner
                    // going one way and a round icon coming back is two
                    // controls for one swap; the same shape both ways says
                    // "these two trade places", which is the whole idea.
                    Button { withAnimation(.easeInOut(duration: 0.22)) { showingMap = false } } label: {
                        photoInset.padding(10).padding(.trailing, 10).padding(.bottom, 2 + Self.lip)
                    }
                    .buttonStyle(.plain)
                    .accessibilityIdentifier("tree-photo-swap")
                    .accessibilityLabel("Show the photograph again")
                }
                .overlay(alignment: .bottomLeading) {
                    // The way to the FULL map is still here, because seeing it
                    // in the corner of a page and standing on it are different
                    // needs. Bottom left since 2026-10-14: the box runs up under
                    // the status bar and the top corner is the bar's buttons.
                    Button { navigator.push = .treeMap(tree.id) } label: {
                        Image(systemName: "arrow.up.left.and.arrow.down.right")
                            .font(.system(size: 14, weight: .semibold))
                            .foregroundStyle(Brand.ink)
                            .frame(width: 44, height: 44)
                            .background(.regularMaterial, in: .circle)
                            .padding(10)
                            .padding(.bottom, Self.lip)
                    }
                    .buttonStyle(.plain)
                    .accessibilityLabel("Open the full map")
                }
        } else if let shot = heroOwnShot {
            // Your own photograph, from Documents rather than the network. The
            // same empty box with the picture laid over it as below, for the
            // same reason: an unbounded image drags the whole page sideways.
            Color.clear
                .frame(height: heroHeight)
                .overlay {
                    Image(uiImage: shot).resizable().aspectRatio(contentMode: .fill)
                }
                .clipped()
                // OPENS LIKE OURS DO (Hidde, 2026-10-01: "at the detail pages
                // of a tree I found I cannot open the full image").
                .contentShape(.rect)
                .onTapGesture { photoZoomed = false; viewingOwn = ownInHero }
                .opensOnPinch { photoZoomed = true; viewingOwn = ownInHero }
                .accessibilityAddTraits(.isButton)
                .accessibilityIdentifier("tree-photo-open")
                .accessibilityLabel("Open the photograph")
        } else if let p = tree.photo, let url = p.full {
            VStack(alignment: .leading, spacing: 6) {
                // AN EMPTY BOX WITH THE PHOTOGRAPH LAID OVER IT, not a
                // photograph with a height. A .fill image asks for the width
                // its own picture wants (a landscape shot 240 points tall asks
                // for about 410) and everything around it grows to match: on a
                // 375 point phone the whole tree page sat 19.5 points to the
                // left, the photograph against the left edge and the heart
                // button hanging off the right. One unbounded image moved every
                // element on the screen, and adding maxWidth did not fix it,
                // because a frame's maximum still yields to the image's ideal.
                // An overlay never takes part in layout at all, which is the
                // only version that cannot do this again.
                Color.clear
                    .frame(height: heroHeight)
                    .overlay {
                      TabView(selection: $shotAt) {
                        ForEach(tree.shots.indices, id: \.self) { i in
                          Color.clear
                            .overlay {
                              if i == 0 {
                        // THE CARD'S PICTURE FIRST, the sharp one when it
                        // lands. The card that was tapped to get here already
                        // holds the 500 pixel version, so showing it at once
                        // and swapping in the 960 is what Photos and Google
                        // Maps do; the page used to show the drawing until the
                        // larger file arrived (Hidde, 2026-10-12).
                        TreePhoto(url: url, urgent: true) {
                            if let c = p.card, let have = ImageStore.shared.cached(c) {
                                Image(uiImage: have).resizable().aspectRatio(contentMode: .fill)
                            } else {
                                // A photograph that has not arrived (offline,
                                // still loading) is not a tree without one:
                                // the mark alone, never "No photograph yet"
                                // (release walk 2026-11-26, pass 2).
                                heroFallback(saysNone: false)
                            }
                        }
                              } else {
                                // The others, swiped to, with their card-size
                                // copy as the stand-in until the sharp one lands.
                                let o = tree.shots[i]
                                TreePhoto(url: o.full) {
                                    if let c = o.card, let have = ImageStore.shared.cached(c) {
                                        Image(uiImage: have).resizable().aspectRatio(contentMode: .fill)
                                    } else {
                                        Brand.surfaceMuted
                                    }
                                }
                              }
                            }
                            .clipped()
                            .tag(i)
                        }
                        // THE LAST PAGE ASKS (Hidde, 2026-10-25: "the grey swipe
                        // card was fine ... a good interaction that didnt break
                        // the page"). A grey photograph-sized card, the app's
                        // surfaceMuted tile, the same as the website's.
                        addPhotoPage.tag(tree.shots.count)
                      }
                      // Dots, one per photograph, the way AllTrails shows a
                      // trail's photos (Hidde, 2026-10-13: "i like the
                      // alltrails design better which shows dots"). The system
                      // page control, so VoiceOver gets it for free; none for
                      // a single photograph.
                      // Our own dots since 2026-10-25, the website's: white on
                      // a photograph, ink on the grey add page, where the
                      // system's white dots vanished.
                      .tabViewStyle(.page(indexDisplayMode: .never))
                    }
                    .clipped()
                    // Tapping the photograph opens it, which is what every
                    // photograph in every app does and what this one did not.
                    // .contentShape first, because an overlay draws outside the
                    // frame's own hit area and a bare gesture here would take
                    // taps meant for the story below it, which is the fault
                    // TreeCard records at the top of this file's sibling.
                    .contentShape(.rect)
                    .onTapGesture { openHero(zoomed: false) }
                    .opensOnPinch { openHero(zoomed: true) }
                    .accessibilityAddTraits(.isButton)
                    .accessibilityIdentifier("tree-photo-open")
                    .accessibilityLabel("Open the photograph")
                    // The way to the map, in the corner a card already trained
                    // people to look at. It replaces the 150 point map card
                    // that used to sit between the facts and the story and
                    // pushed the whole story below the fold.
                    .overlay(alignment: .bottomTrailing) {
                        // THE TWO SWAP PLACES (Hidde, 2026-08-26: "als je de
                        // kleine map icoon aantikt dan wordt de grote foto de
                        // map, en dan kan je dit heen en weer klikken"). It
                        // used to leave the page for the Map tab, which threw
                        // away where you were reading; a swap keeps you on the
                        // tree and answers the same question. Airbnb does this
                        // exact thing with its photo and its map.
                        Button { withAnimation(.easeInOut(duration: 0.22)) { showingMap.toggle() } } label: {
                            MapInset(lat: tree.lat, lng: tree.lng, side: 56, waits: false).padding(10).padding(.trailing, 10).padding(.bottom, 2 + Self.lip)
                        }
                        .buttonStyle(.plain)
                        .accessibilityIdentifier("tree-map-swap")
                        .accessibilityLabel("Show this tree on the map")
                    }
                    // ADD A PHOTO ON THE PHOTOGRAPH (Hidde, 2026-12-16). It
                    // stood here until 2026-10-31, when the page sliding over
                    // the picture cut it off; now the page covers the whole
                    // foot of the picture, button and all.
                    .overlay(alignment: .bottomLeading) {
                        // The dots take the room between the button and the
                        // little map: centred on the picture they lay under
                        // "Ajouter une photo" on a small phone.
                        HStack(alignment: .bottom, spacing: 0) {
                            addPhotoRow
                                .opacity(shotAt >= tree.shots.count ? 0 : 1)
                                .allowsHitTesting(shotAt < tree.shots.count)
                            pageDots.frame(maxWidth: .infinity)
                            Color.clear.frame(width: 60, height: 1).allowsHitTesting(false)
                        }
                        .padding(.horizontal, 20).padding(.bottom, 12 + Self.lip)
                    }
                    // No camera over a photograph that is already there
                    // (Hidde, 2026-10-13: "feels a bit big and takes up prime
                    // space"). It is addPhotoRow, on the footer line below.

            }
        } else if mine == nil {
            // NO PHOTOGRAPH: THE MAP IS THE PICTURE (Hidde, 2026-10-24: "i
            // really dont like the add a photo default background";
            // CONVENTIONS.md "A tree page without a photograph: the map is the
            // picture"). Google Maps always opens a place on the map; AllTrails'
            // preview map stands alone when a trail has no photos; none of them
            // draws an empty frame. The map fills the box, the whole box opens
            // the full map, and at its foot one card carries the ask and the
            // Add a photo control. No inset and no swap: the hero is the map.
            Color.clear
                .frame(height: 300)
                .overlay { MapInset(lat: tree.lat, lng: tree.lng, side: nil, height: 300, waits: false) }
                .clipped()
                .contentShape(.rect)
                .onTapGesture { navigator.push = .treeMap(tree.id) }
                .accessibilityElement(children: .contain)
                .accessibilityIdentifier("tree-empty-photo")
                .overlay(alignment: .bottom) {
                    HStack(alignment: .center, spacing: 12) {
                        VStack(alignment: .leading, spacing: 2) {
                            Text("No photograph yet")
                                .font(.system(size: 14, weight: .semibold))
                                .foregroundStyle(Brand.ink)
                            Text("Been here? Yours would be the first on this page.")
                                .font(.system(size: 13))
                                .foregroundStyle(Brand.inkSoft)
                                .fixedSize(horizontal: false, vertical: true)
                        }
                        Spacer(minLength: 0)
                        addPhotoButton
                    }
                    .padding(.horizontal, 14).padding(.vertical, 12)
                    .background(Brand.surface.opacity(0.94), in: .rect(cornerRadius: 14))
                    .shadow(color: .black.opacity(0.12), radius: 8, y: 4)
                    // On the page's own 20 point edges (appfit DRIFT).
                    .padding(.horizontal, 20).padding(.bottom, 14 + Self.lip)
                }
        } else {
            // Your own tree without a picture: the species mark on the muted
            // surface, as before.
            Color.clear
                .frame(height: 300)
                .overlay { heroFallback(saysNone: true) }
                .clipped()
                .accessibilityElement(children: .combine)
                .accessibilityIdentifier("tree-empty-photo")
                .accessibilityLabel("No photograph")
            .overlay(alignment: .bottomTrailing) {
                Button { withAnimation(.easeInOut(duration: 0.22)) { showingMap.toggle() } } label: {
                    MapInset(lat: tree.lat, lng: tree.lng, side: 56, waits: false).padding(10).padding(.trailing, 10).padding(.bottom, 2 + Self.lip)
                }
                .buttonStyle(.plain)
                .accessibilityIdentifier("tree-map-swap")
                .accessibilityLabel("Show this tree on the map")
            }
        }
    }

    // WHERE TO GO NEXT (2026-12-16): the four nearest trees of this place as
    // cards, then its two lists as rows. The Discover more chips became these.
    @ViewBuilder private var whereNext: some View {
        let cityHasMore = catalogue.trees.contains { $0.citySlug == tree.citySlug && $0.id != tree.id }
        let countryHasMore = !tree.country.isEmpty && tree.country != tree.city
            && catalogue.trees.contains { $0.country == tree.country && $0.id != tree.id }
        if cityHasMore || countryHasMore {
            VStack(alignment: .leading, spacing: 14) {
                if !near.isEmpty {
                    Text("Nearby trees")
                        .font(.brand(18, .bold, relativeTo: .headline))
                        .foregroundStyle(Brand.ink)
                    ScrollView(.horizontal, showsIndicators: false) {
                        HStack(alignment: .top, spacing: 12) {
                            ForEach(near, id: \.tree.id) { n in nearCard(n.tree, n.km) }
                        }
                        .padding(.horizontal, 20)
                    }
                    .padding(.horizontal, -20)
                }
                VStack(spacing: 0) {
                    if cityHasMore {
                        nextRow(String(localized: "Trees in \(tree.shownCity)", comment: "row that opens a city's list of trees"), id: "tree-next-city") {
                            next("city"); navigator.push = .city(tree.citySlug)
                        }
                    }
                    if countryHasMore {
                        nextRow(String(localized: "Trees in \(tree.shownCountry)", comment: "row that opens a country's list of trees"), id: "tree-next-country") {
                            next("country"); navigator.push = .country(tree.country)
                        }
                    }
                }
                .overlay(alignment: .top) { hairline }
            }
            .accessibilityIdentifier("tree-where-next")
        }
    }

    private func nextRow(_ title: String, id: String, _ go: @escaping () -> Void) -> some View {
        Button(action: go) {
            HStack(spacing: 12) {
                Text(title).font(.subheadline.weight(.semibold)).foregroundStyle(Brand.ink)
                    .multilineTextAlignment(.leading)
                Spacer(minLength: 0)
                rowChevron
            }
            .frame(minHeight: 50)
            .contentShape(.rect)
        }
        .buttonStyle(.plain)
        .overlay(alignment: .bottom) { hairline }
        .accessibilityIdentifier(id)
    }

    private func nearCard(_ t: Tree, _ km: Double) -> some View {
        Button { next("nearby"); navigator.push = .tree(t.id) } label: {
            VStack(alignment: .leading, spacing: 3) {
                Color.clear
                    .frame(height: 112)
                    .overlay {
                        if let url = t.photo?.card {
                            TreePhoto(url: url) { Brand.surfaceMuted }
                        } else {
                            ZStack {
                                Brand.surfaceMuted
                                SpeciesMark(species: t.species, color: Brand.inkSoft.opacity(0.35)).frame(width: 40, height: 40)
                            }
                        }
                    }
                    .clipShape(.rect(cornerRadius: 12))
                    .padding(.bottom, 4)
                Text(t.shownName)
                    .font(.brand(15, .bold, relativeTo: .subheadline))
                    .foregroundStyle(Brand.ink)
                    .lineLimit(2)
                    .fixedSize(horizontal: false, vertical: true)
                Text([t.shownCommonName, units?.short(km: km) ?? ""].filter { !$0.isEmpty }.joined(separator: " · "))
                    .font(.footnote)
                    .foregroundStyle(Brand.inkSoft)
                    .lineLimit(2)
            }
            .multilineTextAlignment(.leading)
            .frame(width: 156, alignment: .leading)
            .contentShape(.rect)
        }
        .buttonStyle(.plain)
        .accessibilityIdentifier("tree-nearby-card")
    }

    private func nearest() -> [(tree: Tree, km: Double)] {
        catalogue.trees
            .filter { $0.citySlug == tree.citySlug && $0.id != tree.id }
            .map { (tree: $0, km: $0.distanceKm(from: tree.lat, tree.lng)) }
            .sorted { $0.km < $1.km }
            .prefix(4).map { $0 }
    }

    private var heroHeight: CGFloat {
        // Shorter while you add, so every line below it is in view.
        if isDraft { return min(220, max(170, pageSize.height * 0.26)) }
        guard pageSize.width > 0, let r = heroFrame, r > 0 else { return 300 }
        return min(pageSize.width / CGFloat(r), pageSize.height * 0.6).rounded()
    }

    /// Width over height for the hero. Ours comes from the feed; your own
    /// photograph has no feed entry, so its shape is read from the picture
    /// itself by the same rule (heroFrame in images.ts: 3:2 from 1.4 up, its
    /// own shape below, never narrower than 4:5). Without this a portrait
    /// photograph of your own tree stood 300 points tall where ours stand at
    /// 4:5 (Hidde, 2026-11-03: "die pagina's moeten gewoon hetzelfde zijn").
    private var heroFrame: Double? {
        if let shot = heroOwnShot, shot.size.height > 0 {
            let r = Double(shot.size.width / shot.size.height)
            return r >= 1.4 ? 1.5 : max(r, 0.8)
        }
        return tree.photo?.frame
    }

    /// The photograph the hero is showing, for the credit line.
    private var shownPhoto: Photo? {
        tree.shots.indices.contains(shotAt) ? tree.shots[shotAt] : tree.photo
    }

    private func heroFallback(saysNone: Bool) -> some View {
        ZStack {
            Brand.surfaceMuted
            VStack(spacing: 10) {
                SpeciesMark(species: tree.species, color: Brand.inkSoft.opacity(0.35))
                    .frame(width: 64, height: 64)
                // TAPPABLE, because the empty frame is the most obvious place
                // to offer one (Hidde, 2026-08-26: "als er geen foto is kan je
                // uberhaupt de hele foto aanklikken in de detail pagina en
                // vanuit daar het veranderen"). The words say so rather than
                // leaving it to be discovered.
                // Two short lines rather than one long one, and kept clear of
                // the map inset that sits in the bottom right corner: at 375
                // points the single sentence ran straight under it and read as
                // "Tap to add you" (seen on the sweep, 2026-08-26).
                if saysNone {
                    Text("No photograph yet")
                        .font(.caption).foregroundStyle(Brand.inkSoft)
                }
            }
        }
    }

    /// Your photographs of this tree, when it is one of ours.
    private var yourShots: [Sightings.Sighting] {
        mine == nil ? sightings.ofTree(tree.id) : []
    }

    /// What the hero wears when it is yours: a tree only you have, or one of
    /// ours that nobody else has photographed. Where we do have a photograph
    /// it stays the hero, since it is the picture everybody else sees, and
    /// yours sits in its own row under the facts.
    private var heroOwnShot: UIImage? {
        if let m = mine { return sightings.thumbnail(m, maxPixel: 1600) }
        guard tree.photo == nil, let first = yourShots.first else { return nil }
        return sightings.thumbnail(first, maxPixel: 1600)
    }

    /// Your photographs, as a row of thumbnails with the day you took each.
    /// Convention: Google Maps puts "your photos" on the place's own page, and
    /// iNaturalist lists your observations of a species on the species. Tap
    /// opens the same full-screen viewer as our photographs.
    @ViewBuilder private var yourPhotos: some View {
        let shots = yourShots
        if !shots.isEmpty {
            VStack(alignment: .leading, spacing: 10) {
                Text(shots.count == 1 ? String(localized: "Your photograph") : String(localized: "Your photographs"))
                    .font(.shelfTitle).foregroundStyle(Brand.ink)
                if let state = shots.first?.photoState(onItsPage: true) {
                    Text(state)
                        .font(.footnote).foregroundStyle(Brand.inkSoft)
                        .accessibilityIdentifier("tree-your-photo-state")
                }
                ScrollView(.horizontal, showsIndicators: false) {
                    HStack(spacing: 10) {
                        ForEach(shots) { s in
                            if let img = sightings.thumbnail(s, maxPixel: 420) {
                                Button { viewingOwn = s } label: {
                                    // No date under it (Hidde, 2026-11-03:
                                    // it fought the seasons row's label).
                                    Color.clear
                                        .frame(width: 140, height: 140)
                                        .overlay {
                                            Image(uiImage: img).resizable()
                                                .aspectRatio(contentMode: .fill)
                                        }
                                        .clipShape(.rect(cornerRadius: 12))
                                }
                                .buttonStyle(.plain)
                                .accessibilityLabel("Your photograph")
                            }
                        }
                    }
                }
                // SHARE YOUR PHOTO, once it is on the page (Hidde, 2026-10-30,
                // asking how users bring others: "ja" to the pride moment).
                // Google Local Guides puts a share on a contribution the day it
                // is published, and a photograph of yours on the page of a
                // 400-year-old oak is the one thing here people send unasked.
                // The link is the tree's page, which now carries their picture,
                // and since 2026-12-18 the card goes beside it (Kit/ShareCard),
                // drawn on the tap. Who added the tree says so; who only
                // photographed it says that.
                if let shot = shots.first, shot.status == .published,
                   let url = Shared.page(tree.url, from: "your_photo") {
                    Button {
                        Measure.event("share_tapped", ["where": "your_photo"])
                        let words = ownRow != nil
                            ? String(localized: "I put this tree on the map.")
                            : String(localized: "My photo of \(tree.shownName) in \(tree.shownCity) is on Ancient Trees.")
                        var items: [Any] = [words, url]
                        if let photo = sightings.thumbnail(shot, maxPixel: 1600) {
                            items.append(ShareCard.render(photo: photo, name: tree.shownName,
                                                          place: ShareCard.place(tree.city, tree.country)))
                        }
                        sharing = .init(items: items)
                    } label: {
                        Label("Share your photo", systemImage: "square.and.arrow.up")
                    }
                    .buttonStyle(SheetButtonStyle(kind: .secondary))
                    .accessibilityIdentifier("tree-your-photo-share")
                    .padding(.top, 2)
                }
            }
            // Contained, or the block's name lands on every button inside it.
            .accessibilityElement(children: .contain)
            .accessibilityIdentifier("tree-your-photos")
        }
    }

    private var header: some View {
        VStack(alignment: .leading, spacing: 8) {
            // "I'M NOT SURE WHICH" (Hidde, 2026-12-01; Android's DraftTree): no
            // name to give, so the title says what this is and the shortlist
            // stands where the place line would.
            Text(isUnsure ? String(localized: "Not sure which") : (tree.titles?[SpeciesShown.language] != nil ? tree.shownName : translation.shown(tree.name)))
                .font(.brand(30, .bold, relativeTo: .largeTitle))
                .foregroundStyle(Brand.ink)
            if isUnsure { unsureCard } else if !isDraft { summaryLine }
        }
    }

    /// "You weren't sure which of these it is": the trees from the list you came
    /// from, each with its photo or its species mark. Nothing in it is a button:
    /// which trunk it is, we work out (drafts/design-2026-12-01-which-tree, C).
    private var unsureCard: some View {
        VStack(alignment: .leading, spacing: 0) {
            Text("You weren't sure which of these it is")
                .font(.brand(16, .bold)).foregroundStyle(Brand.ink)
            Text("We'll work it out from your photo.")
                .font(.system(size: 14)).foregroundStyle(Brand.inkSoft)
                .padding(.top, 2).padding(.bottom, 6)
            ForEach(Array(unsureAmong.enumerated()), id: \.element.id) { i, t in
                if i > 0 { Divider() }
                HStack(spacing: 10) {
                    Group {
                        if let p = t.photo, let url = p.card {
                            TreePhoto(url: url) { Brand.surfaceMuted }
                        } else {
                            SpeciesMark(species: t.commonName, color: Brand.moss)
                        }
                    }
                    .frame(width: 36, height: 36)
                    .background(Brand.surfaceMuted)
                    .clipShape(.rect(cornerRadius: 8))
                    Text(t.shownName)
                        .font(.brand(15, .bold)).foregroundStyle(Brand.ink)
                        .lineLimit(2)
                }
                .frame(minHeight: 48)
            }
        }
        .padding(.horizontal, 16).padding(.vertical, 12)
        .frame(maxWidth: .infinity, alignment: .leading)
        .overlay(RoundedRectangle(cornerRadius: 16).stroke(Brand.hairline, lineWidth: 1))
        .accessibilityElement(children: .combine)
        .accessibilityIdentifier("unsure-card")
    }

    /// ONE SMALL LINE OF LINKS under the name, which is how AllTrails opens a
    /// trail page (rating, difficulty, place, every item underlined and
    /// tappable) and how Google Maps and Apple Maps open a place. Hidde's own
    /// screenshot of the Klompenpad set this, 2026-09-04, and his point about
    /// it is the one that made it work: "they have very small clickable stuff
    /// so apparently it can work."
    ///
    /// The species is NOT here. It is in the block below, and a fact belongs
    /// in one place per page: saying it twice is the fault he caught three
    /// times in one afternoon (the name plus the caption plus the card, the
    /// ask in the line plus the ask in the cell, the common name plus the
    /// Latin name in one cell).
    private var summaryLine: some View {
        // THE THUMB SITS HERE, beside the place, and it is a button (Hidde,
        // 2026-09-04: "zet die thumb omhoog gewoon naast de stadsnaam zoals
        // ontworpen en dat je hem kan aanklikken om er een toe te voegen").
        //
        // Always, not only where a count exists. It stood behind that guard
        // this morning, and a count exists on almost no tree yet, so the
        // control was invisible exactly where the first vote would have come
        // from.
        // On one line when it fits; at large text the verdict goes under the
        // place, never both cut to "Amst...Amsterdam · Worth the..." (release
        // walk 2026-11-26, pass 2, the SE at XXL).
        ViewThatFits(in: .horizontal) {
            HStack(spacing: 8) {
                placeLink
                if mine == nil {
                    dot
                    WorthItButton(tree: tree, compact: true)
                }
            }
            VStack(alignment: .leading, spacing: 0) {
                placeLink
                if mine == nil { WorthItButton(tree: tree, compact: true) }
            }
        }
        .font(.subheadline)
    }

    private var dot: some View {
        Text("·").foregroundStyle(Brand.inkSoft)
    }

    /// The city, tappable, on OUR trees and on a tree somebody added
    /// themselves alike (Hidde, 2026-09-04: "waarom staat hier where you
    /// photographed it en niet gewoon de stad met link gelijk erin zoals de
    /// rest?").
    ///
    /// This line used to read "Where you photographed it" on a tree of your
    /// own, on the reasoning that nobody had told us a city and inventing one
    /// is the thing a location field may never do. That reasoning does not
    /// hold: we hold the coordinate the photograph was taken at, so naming
    /// the place is READING it rather than inventing it, and every reference
    /// does exactly that (Apple Photos, Google Photos, Strava, iNaturalist all
    /// label a coordinate with a place name).
    @ViewBuilder private var placeLink: some View {
        if mine == nil {
            // THE LAST STEP ONLY (Hidde, 2026-10-24: "is de home portugal
            // lisbon crumble wel nodig als portugal en lisbon ook onder de
            // titel staan?"; CONVENTIONS.md "Under the title: the last step,
            // not the path again"). AllTrails, read on the Wayback copy of the
            // Muir Woods page: under the title the direct holder as one link,
            // not the country and region again. The 2026-10-08 country, city,
            // district line is superseded. The district, plain grey because it
            // has no page; without one the city stands in, so the line never
            // shows a lone thumb. The website's tree page draws the same.
            //
            // THE CITY TOO (Hidde, 2026-11-05, on the Groenesteeg Beech: "waarom
            // staat Leiden nergens, alleen onderaan? lijkt me logisch om bovenaan
            // ook te hebben voor Groenoord, en op alle detailpagina's"): the app
            // has no breadcrumb above the title, as the website does, so the
            // district alone left the city unsaid. "Groenoord, Leiden", the way
            // Google Maps writes a place, the city the link.
            // CITY AND COUNTRY, both links (Hidde, 2026-12-16: the country "best
            // interessant, denk ik beter dan wijk"). The district stands at
            // the address, under Getting there.
            HStack(spacing: 0) {
                placeButton(tree.shownCity) { navigator.push = .city(tree.citySlug) }
                    .layoutPriority(1)
                if !tree.country.isEmpty, tree.country != tree.city {
                    Text(verbatim: ", ").foregroundStyle(Brand.ink)
                    placeButton(tree.shownCountry) { navigator.push = .country(tree.country) }
                }
            }
        } else if let found = minePlace {
            // Near a city we publish, so there is a page to open.
            Button { navigator.push = .city(found.slug) } label: {
                Text(PlaceShown.name(found.name))
                    .underline()
                    .lineLimit(1)
                    .frame(minHeight: 44)
                    .contentShape(.rect)
            }
            .buttonStyle(.plain)
            .foregroundStyle(Brand.ink)
            .accessibilityLabel("See every tree in \(PlaceShown.name(found.name))")
        } else if let named = geocodedPlace {
            // Too far from anything we map for a link to lead anywhere, so the
            // name stands on its own rather than promising a page.
            Text(named).foregroundStyle(Brand.inkSoft).lineLimit(1)
        }
    }

    /// The nearest city we publish, when the tree of your own stands IN it:
    /// within `Sightings.ourPlaceKm`, the same 5 km that names it "in Nara".
    /// Further out the town the phone names stands instead, grey and not a
    /// link (was 30 km, which told a reader in Knaresborough their tree was
    /// in Ripon; Plus answer, 2026-11-22).
    private func placeButton(_ name: String, _ go: @escaping () -> Void) -> some View {
        Button(action: go) {
            Text(name)
                .underline()
                .lineLimit(1)
                .frame(minHeight: 44)
                .contentShape(.rect)
        }
        .buttonStyle(.plain)
        .foregroundStyle(Brand.ink)
        .accessibilityLabel("See every tree in \(name)")
    }

    /// "Nara, Japan" under the name on the share card of a tree of your own,
    /// or the species where nobody could name the place.
    private var minePlaceLine: String? {
        if let p = minePlace {
            return ShareCard.place(p.name, catalogue.trees.first { $0.citySlug == p.slug }?.country)
        }
        if let named = geocodedPlace { return ShareCard.place(named, geocodedCountry) }
        return tree.species.isEmpty ? nil : tree.shownCommonName
    }

    private var minePlace: (name: String, slug: String)? {
        guard let m = mine else { return nil }
        var best: (tree: Tree, km: Double)?
        for t in catalogue.trees {
            let km = t.distanceKm(from: m.lat, m.lng)
            if best == nil || km < best!.km { best = (t, km) }
        }
        guard let b = best, b.km <= Sightings.ourPlaceKm else { return nil }
        return (b.tree.city, b.tree.citySlug)
    }

    /// What grows around this tree, so the picker opens on the names somebody
    /// standing here might actually need. Ordering only, never a claim: a
    /// species is not guessable from a coordinate, and measuring said so
    /// outright (2026-08-29, the true species is the commonest neighbour
    /// within 500 metres 9 percent of the time).
    private var nearbySpecies: [String] {
        catalogue.trees
            .filter { $0.distanceKm(from: tree.lat, tree.lng) < 3 && !$0.commonName.isEmpty }
            .map(\.commonName)
    }

    /// The district for the breadcrumb, or nil. The cleaning is the old
    /// one-line rule (Hidde, 2026-09-04, on Old Tjikko): `neighbourhood` holds a
    /// district on most trees and a sentence on hundreds of them, so a bracketed
    /// note goes and anything too long to BE a district name is dropped rather
    /// than truncated. A district that is just the city adds nothing. Mirrors
    /// placeDistrict in the website's lib/place-line.ts.
    static func placeDistrict(neighbourhood: String, city: String) -> String? {
        var n = neighbourhood.trimmingCharacters(in: .whitespaces)
        if let bracket = n.firstIndex(of: "(") {
            n = String(n[..<bracket]).trimmingCharacters(in: .whitespaces)
        }
        if n.isEmpty || n.count > 28 { return nil }
        if n.caseInsensitiveCompare(city) == .orderedSame { return nil }
        return n
    }

    private var crumbDot: some View {
        Text("·").foregroundStyle(Brand.inkSoft)
            .padding(.horizontal, 5)
            .accessibilityHidden(true)
    }

    /// Four facts with their units labelled, the way AllTrails does it and the
    /// way our own website already does on a tree page.
    /// The number, where the feed has one, so the row holds a figure rather
    /// than a hedged sentence. The full wording is in the story.
    /// The bare number, for the column whose label already says "Years old".
    /// A value that repeats its own label ("Years old / 145-155 years") is the
    /// same fault as a species named twice, one line lower.
    private var ageNumber: String? {
        guard let lo = tree.ageMin, lo > 0 else { return nil }
        if let hi = tree.ageMax, hi > lo { return "\(lo)-\(hi)" }
        return "\(lo)"
    }

    /// The text age, capped. An `age_estimate` is prose and can run to a
    /// sentence ("roughly 135 years, planted around 1889-1890"), which wrapped
    /// over five lines and pushed its own label down (Hidde, 2026-09-04: "can
    /// you please give a max to the age part, this is way too long and fucks
    /// up the design"). The first clause is the age; everything after the
    /// comma is provenance, and provenance belongs in the story, which has
    /// room for a sentence.
    private var shortAge: String {
        guard let raw = tree.age else { return mine != nil ? String(localized: "Add", comment: "button: add the missing value") : String(localized: "not recorded", comment: "age field when nothing is known") }
        let first = Tree.firstAgeClause(of: raw)
        return first.isEmpty ? translation.shown(raw)
            : (first.count > 24 ? String(localized: "see the story") : translation.shown(first))
    }

    /// One sheet for every blank, because four sheets that differ by a
    /// placeholder is four places for them to drift apart.
    private func editor(_ field: EditableField) -> some View {
        FieldEditor(field: field,
                    initial: current(field),
                    onSave: { text in
                        guard let m = mine else { return }
                        switch field {
                        case .name: sightings.update(m.id, name: text)
                        case .age: sightings.update(m.id, age: text)
                        case .girth:
                            // Empty clears it; something unreadable keeps what
                            // was there rather than wiping a real measurement.
                            if text.isEmpty {
                                sightings.update(m.id, girthCm: 0)
                            } else if let cm = Sightings.girthCm(parsing: text) {
                                sightings.update(m.id, girthCm: cm)
                            }
                        case .story: sightings.update(m.id, note: text)
                        }
                        editing = nil
                    },
                    onCancel: { editing = nil })
    }

    private func current(_ field: EditableField) -> String {
        switch field {
        case .name: tree.name
        case .age: tree.age ?? ""
        case .girth: tree.girthCm.map(Sightings.metres) ?? ""
        case .story: tree.story
        }
    }

    /// A field on your own tree that nobody has filled in yet.
    enum EditableField: String, Identifiable {
        case name, age, girth, story
        var id: String { rawValue }

        var prompt: String {
            switch self {
            case .name: String(localized: "What do you call it?")
            case .age: String(localized: "How old is it, roughly?")
            case .girth: String(localized: "How far round is the trunk?")
            case .story: String(localized: "What makes this tree special?")
            }
        }

        /// How to measure, under the field. The Ancient Tree Inventory's own
        /// method: metres, at 1.5 m up, and a hug is about 1.5 m for somebody
        /// standing there without a tape (CONVENTIONS.md, 2026-09-11).
        var hint: String? {
            switch self {
            case .girth: String(localized: "In metres, at chest height. One hug is about 1.5 m.")
            // Said where it is typed (Hidde, 2026-11-15: "zeg dus ook dat het
            // openbaar wordt"): once the tree is live these words become your
            // note on its page (scripts/reader_text_notes.py; CONVENTIONS.md,
            // "The words somebody types with a photograph").
            case .story: String(localized: "Shows on the tree's page with your profile name.")
            default: nil
            }
        }

        /// Long answers get room; a species or an age is one line.
        var long: Bool { self == .story }
    }

    /// An empty field, offered rather than hidden. The green says it is
    /// yours to fill; a grey dash would read as missing data on our side.
    private func blank(_ label: String, _ field: EditableField) -> some View {
        Button { editingTree = true } label: {
            HStack(spacing: 5) {
                Image(systemName: "plus.circle")
                Text(label)
            }
            .font(.subheadline)
            .foregroundStyle(Brand.moss)
            .frame(minHeight: 44)
            .contentShape(.rect)
        }
        .buttonStyle(.plain)
    }

    /// EVERYTHING A PERSON NEEDS BEFORE SETTING OFF, in one bordered block:
    /// two columns for the facts that are short, then a line for the location
    /// and a band for the ticket, both of which need words.
    ///
    /// The rule this follows, and it decided every question in the redesign
    /// (2026-09-04): a column states a short value, a line carries words, a
    /// panel is for something that decides whether you set off at all, and a
    /// fact appears exactly once per page.
    ///
    /// Reference: AllTrails' trail page, from Hidde's own screenshot of the
    /// Klompenpad Netelenburchpad, with his amendment that the labels sit on
    /// top of their values ("ik ben voor labels on top"). AllTrails puts the
    /// value on top, which works for them because every value in their row is
    /// a number; the moment one is a word that can wrap, the label has to lead
    /// or the row loses its baseline. CONVENTIONS.md carries both halves.
    // THE FACTS WITHOUT A BOX (2026-12-16, AllTrails' trail page; CONVENTIONS.md
    // "The tree page: facts first, three buttons with words"): value over
    // label, a hairline between, and no place at all for what we do not know.
    // The website draws the same row (site/src/lib/tree-facts.ts).
    private struct Fact: Identifiable { let id: String; let value: String; let label: String }

    private var factRow: [Fact] {
        var out: [Fact] = []
        if let n = ageNumber ?? tree.ageFact {
            out.append(.init(id: "tree-age-fact", value: n, label: String(localized: "Years old", comment: "facts column heading above a number of years")))
        } else if let w = tree.ageWords {
            out.append(.init(id: "tree-age-fact", value: translation.shown(w), label: String(localized: "Age", comment: "facts column heading: the tree's age")))
        }
        if let cm = tree.girthCm {
            out.append(.init(id: "tree-girth-fact", value: "\(Sightings.metres(cm)) m", label: String(localized: "Girth", comment: "facts column heading: trunk circumference")))
        }
        if let cm = tree.heightCm {
            out.append(.init(id: "tree-height-fact", value: "\(Sightings.metres(cm)) m", label: String(localized: "Height", comment: "facts column heading: how high the tree stands")))
        }
        return out
    }

    private func factCell(_ f: Fact) -> some View {
        VStack(alignment: .leading, spacing: 1) {
            Text(f.value)
                .font(.brand(21, .bold, relativeTo: .title3))
                .foregroundStyle(Brand.ink)
                .lineLimit(1)
            Text(f.label)
                .font(.footnote)
                .foregroundStyle(Brand.inkSoft)
                .lineLimit(1)
        }
        .accessibilityElement(children: .combine)
        .accessibilityIdentifier(f.id)
    }

    /// WHAT IS MISSING IS AN OFFER, NOT A GAP (Hidde, 2026-12-17; on the
    /// website first): one spot in the row's own shape, "+ Add" over what we do
    /// not have. The button reaches past its words to a finger's 44.
    private func addCell(_ missing: String) -> some View {
        Button { suggest(.facts) } label: {
            VStack(alignment: .leading, spacing: 1) {
                HStack(spacing: 5) {
                    Image(systemName: "plus").font(.system(size: 13, weight: .bold))
                    Text("Add").font(.system(size: 16, weight: .semibold))
                }
                .foregroundStyle(Brand.moss)
                .frame(height: 25)
                Text(missing)
                    .font(.footnote)
                    .foregroundStyle(Brand.inkSoft)
                    .lineLimit(1)
            }
            .frame(minHeight: 44)
            .contentShape(.rect)
        }
        .buttonStyle(.plain)
        .accessibilityLabel(Text(verbatim: String(localized: "Add") + ": " + missing))
        .accessibilityIdentifier("tree-add-facts")
    }

    private var facts: some View {
        VStack(alignment: .leading, spacing: 0) {
            let row = factRow
            let missing = AddFacts.missing(tree)
            if !row.isEmpty || missing != nil {
                ViewThatFits(in: .horizontal) {
                    HStack(spacing: 20) {
                        ForEach(Array(row.enumerated()), id: \.element.id) { i, f in
                            if i > 0 { Rectangle().fill(Brand.hairline).frame(width: 1, height: 40) }
                            factCell(f)
                        }
                        if let missing {
                            if !row.isEmpty { Rectangle().fill(Brand.hairline).frame(width: 1, height: 40) }
                            addCell(missing)
                        }
                    }
                    VStack(alignment: .leading, spacing: 12) {
                        ForEach(row) { factCell($0) }
                        if let missing { addCell(missing) }
                    }
                }
                .padding(.top, 4)
                .padding(.bottom, 16)
            }
            Button { next("species"); navigator.push = .species(tree.commonName) } label: {
                HStack(spacing: 12) {
                    VStack(alignment: .leading, spacing: 1) {
                        Text(tree.shownCommonName)
                            .font(.brand(18, .bold, relativeTo: .headline))
                            .foregroundStyle(Brand.ink)
                        if let latin = tree.scientificName, !latin.isEmpty {
                            Text(latin).font(.subheadline.italic()).foregroundStyle(Brand.inkSoft)
                        }
                    }
                    .multilineTextAlignment(.leading)
                    Spacer(minLength: 0)
                    rowChevron
                }
                .padding(.vertical, 12)
                .frame(minHeight: 44)
                .contentShape(.rect)
            }
            .buttonStyle(.plain)
            .overlay(alignment: .top) { hairline }
            .overlay(alignment: .bottom) { hairline }
            .accessibilityIdentifier("tree-species-fact")
            .accessibilityLabel(String(localized: "\(tree.shownCommonName), see every one of them"))
            if tree.paidEntry { ticketBand.clipShape(.rect(cornerRadius: 12)).padding(.top, 12) }
        }
    }

    private var rowChevron: some View {
        Image(systemName: "chevron.right")
            .font(.system(size: 13, weight: .semibold))
            .foregroundStyle(Brand.inkSoft.opacity(0.7))
            .accessibilityHidden(true)
    }

    /// Where people go from a tree page, counted per way (2026-12-16).
    private func next(_ to: String) { Measure.event("tree_next", ["to": to]) }

    /// EVERYTHING YOU CAN ADD, ONE LINE EACH (Hidde, 2026-12-23: "je zou het veel
    /// verder open willen zodat je ziet wat je kan toevoegen"), in the detail
    /// page's own hairlines instead of the bordered box. A tap opens that one
    /// thing: the species list, the camera, or Edit tree standing in the field.
    private var ownFacts: some View {
        VStack(spacing: 0) {
            ownLine(String(localized: "Species"), tree.commonName.isEmpty ? nil : tree.shownCommonName, id: "species") { choosingSpecies = true }
            ownLine(String(localized: "Age", comment: "facts column heading: the tree's age"), tree.age, id: "age") { edit(.age) }
            ownLine(String(localized: "Girth", comment: "facts column heading: trunk circumference"), live?.girthCm.map { "\(Sightings.metres($0)) m" }, id: "girth") { edit(.girth) }
            if tree.story.isEmpty {
                ownLine(String(localized: "What makes it special"), nil, id: "note") { edit(.note) }
            }
        }
        .overlay(alignment: .bottom) { hairline }
        .padding(.top, 8)
    }

    private func edit(_ field: EditTree.Field) { editAt = field; editingTree = true }

    private func ownLine(_ label: String, _ value: String?, id: String, action: @escaping () -> Void) -> some View {
        Button(action: action) { ownLineLabel(label, value) }
            .buttonStyle(.plain)
            .overlay(alignment: .top) { hairline }
            .accessibilityIdentifier("own-\(id)")
    }

    private func ownLineLabel(_ label: String, _ value: String?) -> some View {
        HStack(spacing: 12) {
            Text(label).font(.system(size: 16)).foregroundStyle(Brand.ink)
                .multilineTextAlignment(.leading)
            Spacer(minLength: 0)
            if let value {
                Text(value).font(.brand(16, .bold)).foregroundStyle(Brand.ink).lineLimit(1)
                rowChevron
            } else {
                HStack(spacing: 5) {
                    Image(systemName: "plus").font(.system(size: 13, weight: .bold))
                    Text("Add").font(.system(size: 16, weight: .semibold))
                }
                .foregroundStyle(Brand.moss)
                .fixedSize()
            }
        }
        .frame(minHeight: 54)
        .contentShape(.rect)
    }

    @ViewBuilder private var draftFields: some View {
        if let m = live {
            let extras = sightings.extraImages(m)
            DraftFields(entry: entry, sighting: m, unsure: isUnsure,
                        photos: [sightings.thumbnail(m, maxPixel: 600), sightings.signImage(m)].compactMap { $0 } + extras,
                        room: extras.count < Sightings.maxExtras,
                        onSpecies: { choosingSpecies = true }, onPin: { placing = true },
                        onCamera: { if CameraPicker.isRefused { photoRefused = .camera } else { extraCamera = true } },
                        onLibrary: { extraLibrary = true })
        }
    }

    private var factsBlock: some View {
        VStack(alignment: .leading, spacing: 0) {
            columns
            locationLine
            if mine == nil, tree.paidEntry { ticketBand }
        }
        .brandCard(14)
    }

    /// TWO EQUAL HALVES, and the divider in the middle of them.
    ///
    /// It used to hug: the age column was `fixedSize`, so on a tree of yours
    /// with nothing filled in yet the whole block sat squeezed into the left
    /// quarter with the divider a centimetre from "Add", and the right half of
    /// the card was empty (Hidde, 2026-09-04, from his own phone: "alignment
    /// helemaal kut bij age en species"). Worse than ugly, it MOVED: the
    /// divider landed wherever that tree's age string happened to end, so no
    /// two tree pages lined up with each other. Measured after: every tree
    /// puts its labels at x=36 and x=203.8, whatever its age says.
    ///
    /// THE ARGUMENT FOR HUGGING, kept because it is a real cost and not a
    /// mistake: it gave the species the whole remainder, which let a long name
    /// like "Pedunculate Oak" sit on one line where equal halves wrap it. What
    /// makes the wrap affordable is the labels-on-top decision he made the same
    /// day ("ik ben voor labels on top"): a value that wraps grows downward and
    /// the labels stay level, so the row keeps its baseline. A moving divider
    /// had no such consolation.
    ///
    /// WITH GIRTH: THE TWO NUMBERS SIDE BY SIDE, THE SPECIES UNDER THEM AT
    /// FULL WIDTH (Hidde, 2026-09-11, choosing between screenshots: "rechts is
    /// idd better"). Three columns were tried first, on his "kan girth niet
    /// gewoon als derde optie op dezelfde rij", and at this type size they do
    /// not fit: "Pedunculate Oak" broke mid-word ("Peduncul / ate Oak") in a
    /// third of the row, and still did with age and girth narrowed to fixed
    /// widths. Age and girth are short numbers; the species is the only value
    /// made of words, so it is the one that gets the width. Without a girth
    /// the row is the two halves it always was.
    private var columns: some View {
        VStack(alignment: .leading, spacing: 0) {
            HStack(alignment: .top, spacing: 0) {
                ageColumn
                    .frame(maxWidth: .infinity, alignment: .leading)
                    .padding(.trailing, 16)
                Divider().frame(height: 44)
                Group {
                    if showsGirth { girthColumn } else { speciesColumn }
                }
                .frame(maxWidth: .infinity, alignment: .leading)
                .padding(.leading, 16)
            }
            if showsGirth {
                speciesColumn
                    .frame(maxWidth: .infinity, alignment: .leading)
                    .padding(.top, 10)
                    .overlay(alignment: .top) { hairline }
            }
        }
        .padding(.top, 12)
        .padding(.bottom, 4)
        .padding(.horizontal, 16)
    }

    @ViewBuilder private var ageColumn: some View {
        if mine != nil, tree.age == nil {
            column(String(localized: "Age", comment: "facts column heading: the tree's age")) {
                Button { editingTree = true } label: { addValue }
                    .buttonStyle(.plain)
                    .frame(minHeight: 44, alignment: .topLeading)
                    .contentShape(.rect)
                    .accessibilityLabel("Add the age")
            }
        } else {
            column(ageNumber != nil ? String(localized: "Years old", comment: "facts column heading above a number of years") : String(localized: "Age", comment: "facts column heading: the tree's age")) {
                Text(ageNumber ?? shortAge)
                    .font(.brand(19, .bold, relativeTo: .headline))
                    .foregroundStyle(Brand.ink)
                    .lineLimit(1)
                    .minimumScaleFactor(0.7)
            }
        }
    }

    /// The whole field is the button, label and name together (2026-09-27,
    /// Hidde: the species "seems off compared to the rest"). The name was set
    /// in 16 against the 19 its neighbours use, and only the name was the
    /// tap target, padded to 44 points, which left a band of empty card under
    /// it. Label plus name is already about 44, so the target needs no padding.
    private var speciesName: Text {
        let common = Text(tree.shownCommonName)
            .font(.brand(19, .bold, relativeTo: .headline))
            .foregroundColor(Brand.moss)
        guard let latin = tree.scientificName, !latin.isEmpty else { return common }
        return common + Text("  " + latin)
            // The system face, as the story's Latin names: Gabarito has no
            // italic, and a slanted name is the botanical convention.
            .font(.subheadline.italic())
            .foregroundColor(Brand.inkSoft)
    }

    @ViewBuilder private var speciesColumn: some View {
        Button {
            // ON YOUR OWN TREE THIS NAMES THE SPECIES, it does not browse
            // to one (Hidde, 2026-08-29): the read-only species page about
            // a species nobody has named yet is a page about nothing.
            if mine != nil {
                editingTree = true
            } else {
                navigator.push = .species(tree.commonName)
            }
        } label: {
            column(String(localized: "Species", comment: "facts column heading")) {
                if mine != nil, tree.species.isEmpty {
                    addValue
                } else {
                    // The common name, then the Latin name small and italic
                    // on the same baseline (Hidde, 2026-11-20: "Yes, build
                    // it", after a Gdansk dendrologist missed it; the website
                    // shows the same in its facts card). One Text, so a long
                    // pair wraps as a sentence and the baselines never part.
                    HStack(alignment: .firstTextBaseline, spacing: 4) {
                        speciesName
                            .lineLimit(3)
                            .multilineTextAlignment(.leading)
                        Image(systemName: "chevron.right")
                            .font(.system(size: 11, weight: .semibold))
                    }
                    .foregroundStyle(Brand.moss)
                }
            }
            .frame(maxWidth: .infinity, minHeight: 44, alignment: .topLeading)
            .contentShape(.rect)
        }
        .buttonStyle(.plain)
        .accessibilityIdentifier("tree-species-fact")
        .accessibilityLabel(mine != nil && tree.species.isEmpty
                            ? String(localized: "Add the species")
                            : String(localized: "\(tree.shownCommonName), see every one of them"))
    }

    /// "Add", never "Add it": Apple's writing guidance drops unnecessary words
    /// from a button, its own apps write "add phone" and "Add Note" with no
    /// pronoun, and "it" points at the wrong noun here anyway, since what is
    /// being added is the species rather than the tree (2026-09-04). The label
    /// directly above says which field, so the verb stands alone; the
    /// accessibility label names the field.
    private var addValue: some View {
        HStack(spacing: 4) {
            Image(systemName: "plus.circle")
                .font(.system(size: 14, weight: .semibold))
            Text("Add").font(.brand(16, .bold, relativeTo: .subheadline))
        }
        .foregroundStyle(Brand.moss)
    }

    private func column<C: View>(_ label: String,
                                 @ViewBuilder _ value: () -> C) -> some View {
        VStack(alignment: .leading, spacing: 2) {
            Text(label)
                .font(.footnote)
                .foregroundStyle(Brand.inkSoft)
            value()
        }
    }

    /// THE ONE WARNING THIS PRODUCT MUST NEVER SOFTEN, and now in words a
    /// reader uses. It said "Pin: Approximate", and pin is our database field
    /// (Hidde, 2026-09-04: "is dat uberhaupt duidelijk? snappen mensen dat?").
    ///
    /// Reference: Airbnb, which says "General location" against "Precise
    /// location" and lets the map carry it; iNaturalist, which draws a
    /// different marker; Google Maps and AllTrails, which say nothing at all.
    /// Nobody labels a pin. What a reader wants to know is where they will end
    /// up, so the word is Location, and the values are a real opposite pair.
    ///
    /// An approximate location that says so sends somebody to the right park
    /// knowing they will have to look; one that pretends to be exact sends
    /// them to a spot where the tree is not.
    @ViewBuilder private var locationLine: some View {
        if tree.precision.needsWarning {
            Button { placing = true } label: {
                // NO ICON (Hidde, 2026-09-04: "soms zie je een target icoon of
                // locatie icoon op een boom kaart, ik weet niet precies wat dat
                // is maar haal maar helemaal weg, voegt niks toe"). He is the
                // second reader not to know what a crosshair meant here, the
                // first being the reason "Pin: Approximate" became a sentence
                // earlier today. The words already say it, and a glyph that has
                // to be decoded is worse than no glyph.
                HStack(alignment: .firstTextBaseline, spacing: 10) {
                    Group {
                        Text("Approximate location. ").fontWeight(.semibold)
                        // The ask belongs here rather than three screens away:
                        // the person reading this line is the one person who
                        // can answer it. THE MAP, not a form (Hidde,
                        // 2026-08-25).
                        + Text("Show us where it is").underline()
                            .foregroundColor(Brand.moss)
                    }
                    .font(.footnote)
                    .foregroundStyle(Brand.ink)
                    .multilineTextAlignment(.leading)
                    Spacer(minLength: 0)
                }
                .padding(.horizontal, 16)
                .frame(minHeight: 44)
                .contentShape(.rect)
            }
            .buttonStyle(.plain)
            .padding(.bottom, 4)
            .overlay(alignment: .top) { hairline }
            .accessibilityIdentifier("tree-location-line")
            .accessibilityLabel("The location is approximate. Show us where it is")
        }
        // NOTHING AT ALL WHEN THE PIN IS EXACT (Hidde, 2026-09-04: "die hele
        // tekst mag weg, mensen moeten er vanuit gaan dat het sowieso helemaal
        // goed is en alleen als we niet zeker zijn staat er een waarschuwing").
        //
        // "Exact location. The pin marks the trunk." spent a row on every tree
        // to say that nothing was wrong, which is the state a reader already
        // assumes. It also cost the warning its force: a line that appears
        // whatever the answer is stops being read. Somebody who finds the pin
        // wrong anyway still has the report button in the top right, which is
        // on every one of these pages.
    }

    /// Shown when there is a figure, and on your own tree as a blank to fill;
    /// a tree of ours with no figure keeps its two columns.
    private var showsGirth: Bool { tree.girthCm != nil || mine != nil }

    /// "Girth", beside "Age" and "Species" and matching "Change the girth" in
    /// the menu. "Around the trunk" read as a sentence pretending to be a label
    /// (Hidde, 2026-09-11: "around the trunk als title wtf").
    private var girthColumn: some View {
        column(String(localized: "Girth", comment: "facts column heading: trunk circumference")) {
            if let cm = tree.girthCm {
                Text("\(Sightings.metres(cm)) m")
                    .font(.brand(19, .bold, relativeTo: .headline))
                    .foregroundStyle(Brand.ink)
                    .lineLimit(1)
                    .minimumScaleFactor(0.7)
            } else {
                Button { editingTree = true } label: { addValue }
                    .buttonStyle(.plain)
                    .frame(minHeight: 44, alignment: .topLeading)
                    .contentShape(.rect)
                    .accessibilityLabel("Add the girth")
            }
        }
        .accessibilityIdentifier("tree-girth-fact")
    }

    private var hairline: some View {
        Rectangle().fill(Brand.hairline).frame(height: 1)
    }

    /// The blue kept, standing on its own inside the block (Hidde, 2026-09-04:
    /// "die ticket onder is op zich wel mooi... het verdient een alleen
    /// staande waarschuwing zoals hij nu is").
    private var ticketBand: some View {
        Label {
            VStack(alignment: .leading, spacing: 3) {
                Text("You need a ticket to see this tree")
                    .font(.footnote.weight(.semibold))
                if !tree.access.isEmpty {
                    Text(translation.shown(tree.access)).font(.footnote)
                }
            }
        } icon: {
            Image(systemName: "ticket.fill")
                .foregroundStyle(Self.ticketBlue)
        }
        .foregroundStyle(Brand.ink)
        .frame(maxWidth: .infinity, alignment: .leading)
        .padding(.horizontal, 16)
        .padding(.vertical, 12)
        .background(Self.ticketBlue.opacity(0.10))
        .overlay(alignment: .top) { hairline }
        .accessibilityIdentifier("tree-ticket-note")
    }

    /// The blue the pin's own ticket mark wears.
    private static let ticketBlue = Color(red: 0.18, green: 0.42, blue: 0.66)

    /// Whole, always. It used to stop at six lines behind a "read the whole
    /// story" button, which is a paywall made of nothing: the story IS the
    /// page, and with the map card gone there is room for it (Hidde,
    /// 2026-08-21: "your text can go up, so you can put the whole story there
    /// instead of putting that behind the button").
    /// FURTHER PHOTOGRAPHS, up to three after the first (Hidde, 2026-09-26:
    /// "should the option to add more than one photo also be added to all
    /// tree add pages"). Convention: iNaturalist groups up to twenty photos
    /// into one observation and Google Maps takes several with a new place;
    /// both keep the first as the lead. So the first photograph stays the
    /// tree's picture and these are evidence for whoever checks it, the sign
    /// among them: the separate "Photograph the sign" button this replaces is
    /// now a hint. CONVENTIONS.md, "More than one photograph when adding a tree".
    /// THE TREE IN ALL FOUR SEASONS (Hidde, 2026-10-31; CONVENTIONS.md "A
    /// tree's photographs by season, and the empty season as an ask"). Every
    /// visitor's photographs, filed by the season the feed gave each one; a
    /// filled tile opens the viewer at that photograph, as a tile in Google
    /// Maps' Photos block does, and an empty one asks with the same flow as
    /// the Add a photo pill. The tile is morePhotosRow's Add photo tile:
    /// radius 12, 10 apart, the muted surface. Only where the feed says the
    /// tree has seasons; the website draws the same row from the same fields.
    @ViewBuilder private var seasonsRow: some View {
        if tree.seasonal == true, !tree.shots.isEmpty {
            let shots = tree.shots
            let keys = ["spring", "summer", "autumn", "winter"]
            let firsts = keys.map { k in shots.firstIndex { $0.season == k } }
            let filled = firsts.compactMap { $0 }.count
            VStack(alignment: .leading, spacing: 10) {
                HStack(alignment: .firstTextBaseline) {
                    Text("Seasons")
                        .font(.brand(18, .bold, relativeTo: .headline))
                        .foregroundStyle(Brand.ink)
                    Spacer(minLength: 8)
                    Text("\(filled) of 4")
                        .font(.system(size: 14, weight: .medium))
                        .foregroundStyle(Brand.inkSoft)
                }
                HStack(alignment: .top, spacing: 10) {
                    ForEach(0..<4, id: \.self) { i in
                        seasonTile(key: keys[i], at: firsts[i],
                                   count: shots.filter { $0.season == keys[i] }.count,
                                   lead: shots.first?.season == keys[i])
                    }
                }
                if filled == 4 {
                    Label("Photographed in all four seasons", systemImage: "checkmark")
                        .font(.system(size: 14, weight: .semibold))
                        .foregroundStyle(Brand.moss)
                        .padding(.top, 2)
                }
            }
            .accessibilityIdentifier("tree-seasons")
        }
    }

    /// The season it is now where the tree stands: meteorological, flipped
    /// south of the equator, as the website's tree page decides it.
    private var seasonNow: String {
        let m = Calendar.current.component(.month, from: Date())
        var k = (3...5).contains(m) ? 0 : (6...8).contains(m) ? 1 : (9...11).contains(m) ? 2 : 3
        if tree.lat < 0 { k = (k + 2) % 4 }
        return ["spring", "summer", "autumn", "winter"][k]
    }

    @ViewBuilder private func seasonTile(key: String, at: Int?, count: Int, lead: Bool) -> some View {
        let name: String = switch key {
        case "spring": String(localized: "Spring")
        case "summer": String(localized: "Summer")
        case "autumn": String(localized: "Autumn")
        default: String(localized: "Winter")
        }
        if let at {
            Button { photoAt = at; photoZoomed = false; showingPhoto = true } label: {
                VStack(spacing: 6) {
                    Color.clear
                        .aspectRatio(1, contentMode: .fit)
                        .overlay { TreePhoto(url: tree.shots[at].card) { Brand.surfaceMuted } }
                        .clipShape(.rect(cornerRadius: 12))
                        .overlay(alignment: .topTrailing) {
                            if count > 1 {
                                Text("\(count)")
                                    .font(.system(size: 12, weight: .bold))
                                    .foregroundStyle(.white)
                                    .padding(.horizontal, 6)
                                    .frame(minWidth: 22, minHeight: 22)
                                    .background(.black.opacity(0.55), in: .capsule)
                                    .padding(6)
                            }
                        }
                        .overlay {
                            if lead {
                                RoundedRectangle(cornerRadius: 12).inset(by: -3)
                                    .stroke(Brand.moss, lineWidth: 2)
                            }
                        }
                    Text(name)
                        .font(.system(size: 13, weight: .semibold))
                        .foregroundStyle(Brand.ink)
                }
                .frame(maxWidth: .infinity)
                .contentShape(.rect)
            }
            .buttonStyle(.plain)
            .accessibilityLabel("\(name), photograph \(at + 1) of \(tree.shots.count)")
            .accessibilityIdentifier("season-\(key)")
        } else {
            let now = key == seasonNow
            Button { startAddPhoto() } label: {
                VStack(spacing: 6) {
                    (now ? Brand.mossTint : Brand.surfaceMuted)
                        .aspectRatio(1, contentMode: .fit)
                        .overlay {
                            if now {
                                VStack(spacing: 3) {
                                    Image(systemName: "camera").font(.system(size: 20, weight: .semibold))
                                    Text("Now").font(.system(size: 12, weight: .bold))
                                }
                                .foregroundStyle(Brand.moss)
                            } else {
                                Image(systemName: "plus")
                                    .font(.system(size: 20, weight: .semibold))
                                    .foregroundStyle(Brand.inkSoft.opacity(0.7))
                            }
                        }
                        .clipShape(.rect(cornerRadius: 12))
                    Text(name)
                        .font(.system(size: 13, weight: now ? .bold : .medium))
                        .foregroundStyle(now ? Brand.moss : Brand.inkSoft)
                }
                .frame(maxWidth: .infinity)
                .contentShape(.rect)
            }
            .buttonStyle(.plain)
            // German capitalises its nouns (Herbst), so the season keeps its capital there.
            .accessibilityLabel("Add a photo taken in \(Locale.current.language.languageCode == .german ? name : name.lowercased())")
            .accessibilityIdentifier("season-\(key)-add")
        }
    }

    @ViewBuilder private var morePhotosRow: some View {
        if let m = live {
            let extras = sightings.extraImages(m)
            let sign = sightings.signImage(m)
            let shown = (sign.map { [$0] } ?? []) + extras
            VStack(alignment: .leading, spacing: 8) {
                Text("More photographs")
                    .font(.brand(15, .bold))
                    .foregroundStyle(Brand.ink)
                Text("Optional. A photo of the sign helps: it often names the tree, the species and its age.")
                    .font(.footnote)
                    .foregroundStyle(Brand.inkSoft)
                    .fixedSize(horizontal: false, vertical: true)
                ScrollView(.horizontal, showsIndicators: false) {
                    HStack(spacing: 10) {
                        ForEach(Array(shown.enumerated()), id: \.offset) { _, img in
                            Color.clear
                                .frame(width: 88, height: 88)
                                .overlay { Image(uiImage: img).resizable().aspectRatio(contentMode: .fill) }
                                .clipShape(.rect(cornerRadius: 12))
                                .accessibilityLabel("Photograph")
                        }
                        if extras.count < Sightings.maxExtras {
                            // CAMERA OR YOUR PHOTOS, the same two ways as the
                            // first photograph (Hidde, 2026-10-30: "Nu kan je
                            // alleen direct een foto maken"). Google Maps' Add
                            // photo and iOS's own photo fields offer take and
                            // choose from one control; a menu on the tile, as
                            // the ⋯ menu on this page already is.
                            Menu {
                                Button {
                                    if CameraPicker.isRefused { photoRefused = .camera } else { extraCamera = true }
                                } label: {
                                    Label("Take a photograph", systemImage: "camera")
                                }
                                Button { extraLibrary = true } label: {
                                    Label("Choose from your photos", systemImage: "photo.on.rectangle")
                                }
                            } label: {
                                VStack(spacing: 6) {
                                    Image(systemName: "plus")
                                        .font(.system(size: 20, weight: .semibold))
                                    Text("Add photo").font(.caption.weight(.semibold))
                                }
                                .foregroundStyle(Brand.moss)
                                .frame(width: 88, height: 88)
                                .background(Brand.surfaceMuted, in: .rect(cornerRadius: 12))
                                .contentShape(.rect)
                            }
                            .buttonStyle(.plain)
                            .accessibilityIdentifier("add-extra-photo")
                        }
                    }
                }
            }
            .accessibilityIdentifier("more-photos")
        }
    }

    private var story: some View {
        Group {
            // WHY GO is gone from both surfaces (2026-09-12). It printed a
            // compression of the story's own opening directly above the story.
            if tree.story.isEmpty, mine != nil {
                blank(isUnsure ? String(localized: "Anything that tells it apart?")
                               : String(localized: "What makes this tree special?"), .story)
            } else {
                // WHOLE UP TO 150 WORDS, past that five lines (StoryFold;
                // Hidde, 2026-12-22, as on the website). A short story never
                // gets the button: the cut is by length, not by the view.
                // The App Store's "more" (ExpandableText, 2026-10-30).
                VStack(alignment: .leading, spacing: 10) {
                    let words = translation.showing
                        ? AttributedString(translation.shown(tree.story)) : tree.storyText
                    ExpandableText(text: words, lines: StoryFold.limit(for: String(words.characters)))
                    translationLine
                }
            }
        }
        // Here rather than on the page's body, which is at the compiler's limit.
        .task(id: tree.id + (pageShown ? "+" : "")) {
            guard pageShown else { return }
            await translation.prepare(translatedTexts)
        }
        .translationTask(translation.config) { session in
            await translation.run(session, translatedTexts)
        }
    }

    /// What a page translates: the title, the age as the page shows it, the
    /// story and the lines under Getting there (Hidde, 2026-12-14: "bv de
    /// titels vertalen niet"; Airbnb translates a listing's title with its
    /// description). The species is not machine-translated: it prints our own
    /// name for it in the app's language (SpeciesShown).
    private var translatedTexts: [String] {
        let age = tree.age.map { raw in
            let first = Tree.firstAgeClause(of: raw)
            return first.isEmpty ? raw : first
        } ?? ""
        return [tree.titles?[SpeciesShown.language] != nil ? "" : tree.name, age, tree.story, tree.howToRecognise, tree.access, tree.transport]
    }

    /// The line Google Maps draws under a translated review: who translated
    /// it, and the way back to the words as written.
    @ViewBuilder private var translationLine: some View {
        switch translation.state {
        case .done:
            HStack(spacing: 6) {
                Image(systemName: "translate")
                Text("Translated by your phone")
                Text(verbatim: "·")
                Button {
                    translation.showOriginal.toggle()
                } label: {
                    Text(translation.showOriginal ? "Show translation" : "Show original")
                        .fontWeight(.semibold)
                        .foregroundStyle(Brand.moss)
                }
                .buttonStyle(.plain)
                .accessibilityIdentifier("translate-toggle")
            }
            .font(.footnote)
            .foregroundStyle(Brand.inkSoft)
            .accessibilityIdentifier("tree-translated")
        case .offer:
            Button {
                translation.requestDownload()
            } label: {
                Label("Translate", systemImage: "translate")
                    .font(.footnote.weight(.semibold))
                    .foregroundStyle(Brand.moss)
            }
            .buttonStyle(.plain)
            .accessibilityIdentifier("translate-offer")
        case .working:
            Label("Translating", systemImage: "translate")
                .font(.footnote)
                .foregroundStyle(Brand.inkSoft)
        case .off, .failed:
            EmptyView()
        }
    }

    /// That the tree was saved, and what happens to it next, at the top of the
    /// page somebody lands on the moment they add one.
    ///
    /// There is no CHOICE about the second half any more (Hidde, 2026-08-24:
    /// "hij komt uberhaupt automatisch bij ons terecht of ze het willen of
    /// niet en dan kiezen wij of die het waard is"), so the honest thing is to
    /// say so here rather than to ask twice.
    ///
    /// It is drawn as the page's other notes are drawn, a tinted card with an
    /// icon, because it is the same kind of thing: a fact about this tree that
    /// stays true until it stops being true. The alternative considered and
    /// rejected was a toast at the moment of saving, which every benchmark
    /// pairs with a lasting state rather than using instead of one.
    ///
    /// PENDING WHILE IT WAITS (Hidde, 2026-12-14, replacing his 2026-10-08
    /// "no pending message" after the Perth ambassador thought the tree she
    /// added had disappeared): Google Maps keeps "Pending" on a contribution
    /// until the review is over. Only the wait is said: once the reader judge
    /// has looked, a tree we did not take is simply yours (`awaitsLook`), so
    /// "not this time" is still never said. A tree that made the map says so
    /// here.
    @ViewBuilder private var mineStatus: some View {
        if let m = mine, m.awaitsLook {
            HStack(alignment: .firstTextBaseline, spacing: 7) {
                Image(systemName: "checkmark.circle.fill").foregroundStyle(Brand.moss).accessibilityHidden(true)
                Text("Saved in your trees. We're looking into it for the map.").foregroundStyle(Brand.ink)
                    .fixedSize(horizontal: false, vertical: true)
                    .frame(maxWidth: .infinity, alignment: .leading)
            }
                .font(.subheadline)
                // One element as wide as the page: .combine left the words' own box in the
                // tree, and that ends where the line breaks (appfit TRAIL, 2026-12-29).
                .accessibilityElement(children: .ignore)
                .accessibilityLabel(Text("Saved in your trees. We're looking into it for the map."))
                .accessibilityAddTraits(.isStaticText)
                .accessibilityIdentifier("mine-awaits")
        }
        // After our look, when it did not go on the map: where it is and that
        // it still can, grey, never a no (Hidde, 2026-12-14, "Ja, bouw het").
        if let m = mine, m.onlyYours {
            HStack(alignment: .top, spacing: 8) {
                Image(systemName: "tree").foregroundStyle(Brand.inkSoft)
                VStack(alignment: .leading, spacing: 3) {
                    Text(String(localized: "Only in your trees", comment: "a tree you added that we looked at and did not put on the map"))
                        .font(.subheadline.weight(.semibold))
                        .foregroundStyle(Brand.ink)
                    Text(String(localized: "It stays here for you. If others add it too, it can still go on the map."))
                        .font(.footnote).foregroundStyle(Brand.inkSoft)
                        .fixedSize(horizontal: false, vertical: true)
                }
                Spacer(minLength: 0)
            }
            .padding(12)
            .frame(maxWidth: .infinity, alignment: .leading)
            .background(Brand.ink.opacity(0.05), in: .rect(cornerRadius: 10))
            .accessibilityIdentifier("mine-only")
            .accessibilityElement(children: .combine)
        }
        if let m = mine, m.status == .published {
            HStack(alignment: .top, spacing: 8) {
                // The First find seal, gold with a white tick (2026-11-30).
                FirstFindSeal(size: 17)
                VStack(alignment: .leading, spacing: 3) {
                    Text(headline(for: m.status))
                        .font(.subheadline.weight(.semibold))
                        .foregroundStyle(Brand.ink)
                    Text(sentence(for: m.status))
                        .font(.footnote).foregroundStyle(Brand.inkSoft)
                        .fixedSize(horizontal: false, vertical: true)
                }
                Spacer(minLength: 0)
            }
            .padding(12)
            .frame(maxWidth: .infinity, alignment: .leading)
            .background(Brand.moss.opacity(0.12), in: .rect(cornerRadius: 10))
            .accessibilityIdentifier("mine-status")
            .accessibilityElement(children: .combine)
            // PENDING, Google Maps' word for an edit not yet taken in
            // (CONVENTIONS.md "Editing what you contributed"): you changed a
            // tree that is already on the map, and the reader judge has not
            // put it on the tree's page yet (scripts/reader_edits.py).
            if pendingEdit {
                HStack(alignment: .top, spacing: 8) {
                    Image(systemName: "clock").foregroundStyle(Brand.goldInk)
                    VStack(alignment: .leading, spacing: 3) {
                        Text("Your changes are pending")
                            .font(.subheadline.weight(.semibold))
                            .foregroundStyle(Brand.ink)
                        Text("They show on the tree's page once approved.")
                            .font(.footnote).foregroundStyle(Brand.inkSoft)
                            .fixedSize(horizontal: false, vertical: true)
                    }
                    Spacer(minLength: 0)
                }
                .padding(12)
                .frame(maxWidth: .infinity, alignment: .leading)
                .background(Brand.gold.opacity(0.14), in: .rect(cornerRadius: 10))
                .accessibilityIdentifier("mine-pending")
                .accessibilityElement(children: .combine)
            }
        }
    }

    /// Suggest an edit (Screens/EditTree.swift SuggestEdit), its sign-in, and
    /// your own open suggestion on this tree read from your reports
    /// (tree_reports, RLS: only yours). Signed out there is none to show.
    private var suggestHost: some View {
        Color.clear
            .fullScreenCover(isPresented: $suggesting) {
                SuggestEdit(tree: tree, catalogue: catalogue, nearbySpecies: nearbySpecies, onSent: suggested)
                .environment(account)
            }
            .sheet(isPresented: $addingFacts) {
                AddFacts(tree: tree, onSent: suggested).environment(account)
            }
            .sheet(item: $suggestSignIn, onDismiss: {
                if account.isSignedIn, let s = signedInFor { suggest(s) }
                signedInFor = nil
            }) { _ in
                SignInSheet(reason: .feedback)
            }
            .task(id: account.isSignedIn) {
                guard mine == nil, account.isSignedIn, let token = await account.freshToken() else {
                    suggestionPending = false
                    return
                }
                suggestionPending = await MyVotes.openSuggestion(tree: tree.id, token: token) ?? suggestionPending
            }
    }

    /// Every way into a suggestion asks for the account first, then opens what
    /// was pressed.
    private func suggest(_ what: Suggestion) {
        guard account.isSignedIn else { signedInFor = what; suggestSignIn = what; return }
        switch what {
        case .edit: suggesting = true
        case .facts: addingFacts = true
        }
    }

    private func suggested() {
        suggestionPending = true
        navigator.snack = .init(text: String(localized: "Thanks, we will take a look."), symbol: "checkmark.circle")
    }

    /// You suggested an edit to this tree and the reader judge has not closed
    /// it: the same yellow card as a pending change on a tree of your own.
    private var suggestionCard: some View {
        HStack(alignment: .top, spacing: 8) {
            Image(systemName: "clock").foregroundStyle(Brand.goldInk)
            VStack(alignment: .leading, spacing: 3) {
                Text("Your suggestion is pending")
                    .font(.subheadline.weight(.semibold))
                    .foregroundStyle(Brand.ink)
                Text("It shows on the tree's page once approved.")
                    .font(.footnote).foregroundStyle(Brand.inkSoft)
                    .fixedSize(horizontal: false, vertical: true)
            }
            Spacer(minLength: 0)
        }
        .padding(12)
        .frame(maxWidth: .infinity, alignment: .leading)
        .background(Brand.gold.opacity(0.14), in: .rect(cornerRadius: 10))
        .accessibilityIdentifier("suggestion-pending")
        .accessibilityElement(children: .combine)
    }

    /// The tree your sighting became, found by the sighting id the feed
    /// carries, and whether your row differs from what we last took in.
    private var pendingEdit: Bool {
        guard let m = live, m.status == .published else { return false }
        let sid = m.id.uuidString.lowercased()
        let ours = catalogue.trees.first { $0.sid == sid }
        return Sightings.pending(m, seen: ours?.seen)
    }

    /// MERGING A TREE OF YOURS INTO ONE OF OURS, from the ⋯ menu
    /// (MergeChooser). It was a box on the page itself for a day (2026-10-18)
    /// and Hidde called it "hell intrusive flow for how rare it is"
    /// (2026-10-19); the menu is Google Maps' place for a duplicate. Instant,
    /// because it only changes the person's own tree (Sightings.fold); the
    /// photo review still decides whether their photograph shows on our page.
    private func merge(_ m: Sightings.Sighting, into t: Tree) {
        // FURTHER THAN THE COLLECT SHEET'S 400 M, the pick also says our pin
        // is wrong, and is sent as the same correction CollectSheet.reportPin
        // sends, so a run moves the pin or writes down why not.
        let metres = Int(Geo.km((m.lat, m.lng), (t.lat, t.lng)) * 1000)
        if metres > 400 {
            var d = Submission.Draft()
            d.kind = .correction
            d.city = t.city
            d.tree = t.name
            d.locationHint = String(format: "%.6f, %.6f (%@)", m.lat, m.lng,
                                    m.fixNote ?? "where the person's own tree stands")
            d.why = "A tree the person added, merged into this one \(metres) m from the published position. "
                  + "Our pin was \(t.precision == .confirmed ? "marked confirmed" : "marked approximate")."
            let page = t.url
            Task { _ = await Submission.send(d, from: page, token: await account.freshToken()) }
        }
        if !saved.isVisited(t.id) { saved.toggleVisited(t.id) }
        sightings.fold(m.id, into: t)
        navigator.snack = .init(text: String(localized: "Trees merged"), symbol: "checkmark.seal")
    }

    private func headline(for status: Sightings.Status) -> String {
        switch status {
        case .published: String(localized: "First find")
        case .declined: String(localized: "Yours only")
        default: String(localized: "Added to your trees")
        }
    }

    private func sentence(for status: Sightings.Status) -> String {
        switch status {
        case .published:
            String(localized: "You put this tree on the map, so everybody can find it.")
        case .declined:
            // Honest, and it never was before: a declined tree carried the
            // sentence about us still looking at it, which is a promise we had
            // already broken by the time it was drawn.
            String(localized: "We could not add this one to our own map. It stays here, in your trees.")
        default:
            // His own sentence, verbatim (2026-08-25). What it replaced said
            // "This tree is yours. We have it too", which reads as a boast
            // about our own database at the moment somebody has just given us
            // something, and it never said what happens next. The reader is the
            // subject here and the next step is named.
            String(localized: "You've added this tree. We'll check it and then add it to our map.")
        }
    }

    /// NOTHING TO SAY MEANS NOTHING ON THE PAGE (Hidde, 2026-08-29: "als er
    /// geen ov info beschikbaar is dan ook geen icon tonen").
    ///
    /// The feed leaves `transport` null on 93 trees and `access` on 11, and
    /// both lines drew anyway: a tram, a fixed 18 point column, and then an
    /// empty string. An icon with no sentence beside it is not a smaller
    /// version of the information, it is a promise of information that is not
    /// there, and it reads as something that failed to load rather than
    /// something nobody has researched.
    ///
    /// It is the same rule the rest of this app already runs on: a tree with no
    /// photograph shows no photograph, a species with no calendar shows no
    /// calendar. An honest gap is silent.
    @ViewBuilder private func accessLine(_ text: String, _ symbol: String, lines: Int = 2) -> some View {
        if !text.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty {
            // The info row Google Maps and Apple Maps draw under a place: the
            // glyph in the brand colour in a fixed column, the text at reading
            // size in ink (Hidde, 2026-10-08: "fontsize and spacing of free
            // entry information and public transport is off"). It was grey
            // footnote text, two sizes below the story it follows, so it read
            // as small print rather than as the answer to "can I get in, and
            // how do I get there".
            HStack(alignment: .firstTextBaseline, spacing: 12) {
                Image(systemName: symbol)
                    .font(.system(size: 15, weight: .semibold))
                    .foregroundStyle(Brand.moss)
                    .frame(width: 22, alignment: .center)
                ExpandableText(text: text, lines: lines)
                    .foregroundStyle(Brand.ink)
            }
        }
    }

    private var editRow: WorthItView.EditRow {
        ownRow != nil
            ? .init(label: "Edit tree", id: "there-edit-own") { editingTree = true }
            : .init(label: "Suggest an edit", id: "there-suggest") { suggest(.edit) }
    }

    /// GETTING THERE: ONE BLOCK WITH A HEADING, on both surfaces (Hidde,
    /// 2026-10-24: "the app section of getting there looks better, should we
    /// get that one in web as well?"; CONVENTIONS.md). The rows, icon left in
    /// a fixed column: how to recognise it, access only when there is
    /// something to meet, transport. A ticket stays high in the facts card.
    private var gettingThere: some View {
        VStack(alignment: .leading, spacing: 16) {
            Text("Getting there")
                .font(.brand(18, .bold, relativeTo: .headline))
                .foregroundStyle(Brand.ink)
            addressLine
            if tree.precision.needsWarning { pinLine }
            accessLine(translation.shown(tree.howToRecognise), "eye", lines: 6)
            if showsAccess { accessLine(translation.shown(tree.access), "figure.walk") }
            accessLine(translation.shown(tree.transport), "tram.fill")
            // Suggest an edit, then Something's wrong, are the last rows here
            // (Hidde, 2026-12-16 and 2026-12-17).
            AnyView(WorthItView(tree: tree, edit: editRow))
        }
        .font(.subheadline)
        // A name on a plain stack is handed to everything in it, so its rows
        // lost their own (2026-12-18, found by SignedOutWalk).
        .accessibilityElement(children: .contain)
        .accessibilityIdentifier("tree-getting-there")
    }

    /// The address, then the district and how far it is. The distance left the
    /// route button (Hidde, 2026-12-16) and says nothing past a day's travel.
    @ViewBuilder private var addressLine: some View {
        let street = (tree.address ?? "").trimmingCharacters(in: .whitespacesAndNewlines)
        let district = Self.placeDistrict(neighbourhood: tree.neighbourhood, city: tree.city) ?? ""
        let away = kmAway.flatMap { $0 <= 100 ? units?.away(km: $0) : nil } ?? ""
        let first = street.isEmpty ? (district.isEmpty ? tree.shownCity : district) : street
        let second = [street.isEmpty || street.contains(district) ? "" : district, away]
            .filter { !$0.isEmpty }.joined(separator: " · ")
        HStack(alignment: .firstTextBaseline, spacing: 12) {
            rowIcon("mappin.and.ellipse")
            VStack(alignment: .leading, spacing: 1) {
                Text(first).foregroundStyle(Brand.ink)
                if !second.isEmpty { Text(second).font(.footnote).foregroundStyle(Brand.inkSoft) }
            }
            .fixedSize(horizontal: false, vertical: true)
            .accessibilityElement(children: .combine)
            .accessibilityIdentifier("tree-address")
        }
    }

    private func rowIcon(_ symbol: String) -> some View {
        Image(systemName: symbol)
            .font(.system(size: 15, weight: .semibold))
            .foregroundStyle(Brand.moss)
            .frame(width: 22, alignment: .center)
            .accessibilityHidden(true)
    }

    private var pinLine: some View {
        Button { placing = true } label: {
            HStack(alignment: .firstTextBaseline, spacing: 12) {
                rowIcon("mappin.slash")
                (Text("Approximate location. ") + Text("Show us where it is").underline().foregroundColor(Brand.moss))
                    .foregroundStyle(Brand.ink)
                    .multilineTextAlignment(.leading)
                Spacer(minLength: 0)
            }
            .frame(minHeight: 44)
            .contentShape(.rect)
        }
        .buttonStyle(.plain)
        .padding(.vertical, -11)
        .accessibilityIdentifier("tree-location-line")
        .accessibilityLabel("The location is approximate. Show us where it is")
    }

    private var showsAccess: Bool {
        let a = tree.access.trimmingCharacters(in: .whitespacesAndNewlines)
        guard !a.isEmpty, !tree.paidEntry else { return false }
        return !Self.accessPlainFree(a)
    }

    static func accessPlainFree(_ a: String) -> Bool {
        guard a.range(of: "^free\\b", options: [.regularExpression, .caseInsensitive]) != nil else { return false }
        let meets = "\\d|gate|book|reception|ticket|closed|fenc|private|view|hour|open(ing)? (from|at)|permission|ask|entrance|locked|behind|except|but|however|not "
        return a.range(of: meets, options: [.regularExpression, .caseInsensitive]) == nil
    }

    // MARK: - From people who stood here (2026-10-24)

    /// komoot's Tips and AllTrails' reviews in shape (CONVENTIONS.md, "Notes
    /// from visitors on a tree page"): one note per person per tree, dated,
    /// live at once, no replies or likes. Empty: one grey card, his words and
    /// the button inside it, holding the nearest tree's real note when there
    /// is one (Airbnb). Once there are notes the button sits under them. The
    /// guidance is inside the sheet.
    @ViewBuilder private var notesSection: some View {
        if !notes.gone {
            VStack(alignment: .leading, spacing: 10) {
                Text("From people who stood here")
                    .font(.brand(18, .bold, relativeTo: .headline))
                    .foregroundStyle(Brand.ink)
                let here = notes.here(tree.id)
                if let m = notes.mine {
                    let pub = notes.minePublic(tree.id)
                    noteCard(body: m.body, date: m.date, name: String(localized: "Your note", comment: "label on the person's own note"),
                             avatar: profiles.me?.avatar_url, initial: profiles.me?.display_name.first,
                             mine: true, noteId: pub?.note_id, answer: pub?.answer, answerDate: pub?.answerDate)
                }
                let first = 3 - (notes.mine == nil ? 0 : 1)
                ForEach(allNotes ? here : Array(here.prefix(first))) { n in
                    noteCard(body: n.body, date: n.date, name: n.author_name ?? String(localized: "A visitor", comment: "name for a person whose profile is private"),
                             avatar: n.author_avatar, initial: n.author_name?.first, mine: false,
                             onName: n.author_name == nil ? nil : { openNoteAuthor(n) },
                             noteId: n.note_id, answer: n.answer, answerDate: n.answerDate)
                }
                // EMPTY: ONE GREY CARD WITH THE ASK INSIDE (Hidde, 2026-10-25:
                // "a grey card like the cards are in app when you have not
                // bookmarked a tree yet"; "the button should be where the
                // eventual photo or note ends up"). His words for the ask.
                // OFFLINE SAYS SO, as the Feed does ("The feed did not load"),
                // instead of claiming there are none (release walk 2026-11-26).
                if !allNotes, here.count > first {
                    Button { allNotes = true } label: {
                        HStack(spacing: 5) {
                            Text("All \(here.count + (notes.mine == nil ? 0 : 1)) notes", comment: "opens the rest of the visitors' notes; always more than three")
                                .font(.subheadline.weight(.semibold)).foregroundStyle(Brand.ink)
                            rowChevron
                        }
                        .frame(minHeight: 44)
                        .contentShape(.rect)
                    }
                    .buttonStyle(.plain)
                    .accessibilityIdentifier("tree-notes-all")
                }
                if notes.failed, here.isEmpty, notes.mine == nil {
                    Text("The notes did not load. Check your connection and come back.")
                        .font(.system(size: 14))
                        .foregroundStyle(Brand.inkSoft)
                        .fixedSize(horizontal: false, vertical: true)
                        .accessibilityIdentifier("notes-failed")
                } else if here.isEmpty, notes.mine == nil {
                    // One row, the words and the button (2026-12-16); the two
                    // stand under each other where the letters are large.
                    ViewThatFits(in: .horizontal) {
                        HStack(spacing: 12) {
                            noteAsk.frame(minWidth: 120, idealWidth: 120, maxWidth: .infinity, alignment: .leading)
                            noteButton(onGrey: true).fixedSize()
                        }
                        VStack(alignment: .leading, spacing: 12) {
                            noteAsk
                            noteButton(onGrey: true)
                        }
                    }
                    .padding(.horizontal, 16).padding(.vertical, 14)
                    .frame(maxWidth: .infinity, alignment: .leading)
                    .background(Brand.surfaceMuted, in: .rect(cornerRadius: 14))
                } else {
                    noteButton(onGrey: false)
                        .padding(.top, 2)
                }
            }
            .task(id: tree.id + (account.session?.userId ?? "") + (pageShown ? "+" : "")) {
                guard pageShown else { return }
                await notes.load(tree: tree.id, near: [], token: await account.freshToken())
            }
            .sheet(isPresented: $writingNote) {
                BrandSheet(title: String(localized: "A note for the next visitor"), message: tree.shownName,
                           buttons: noteSheetButtons,
                           footnote: noteFailed ? String(localized: "That did not go through. Try again in a moment.") : nil,
                           extra: { noteFields })
            }
            .sheet(isPresented: $noteSignIn, onDismiss: { if account.isSignedIn { openNote() } }) {
                SignInSheet(reason: .feedback)
            }
            // No identifier on the stack: one there is inherited by every
            // child and hides the button's own (seen in SignedOutWalk).
        }
    }

    /// A note as a card: the face (the picture, else the initial, else the
    /// leaf for "A visitor"), the name at 13 semibold, the date in caption
    /// grey, the words at 16. Yours on the moss tint.
    private var noteAsk: some View {
        Text("Did you visit the tree? Leave a note for the next visitor.")
            .font(.system(size: 15))
            .foregroundStyle(Brand.ink)
            .fixedSize(horizontal: false, vertical: true)
    }

    private func noteCard(body: String, date: Date, name: String, avatar: String?,
                          initial: Character?, mine: Bool, onGrey: Bool = false,
                          onName: (() -> Void)? = nil, noteId: String? = nil,
                          answer: String? = nil, answerDate: Date? = nil) -> some View {
        VStack(alignment: .leading, spacing: 6) {
            HStack(spacing: 8) {
                let who = HStack(spacing: 8) {
                ZStack {
                    // One light face everywhere (Hidde 2026-12-08): moss at 12% with a
                    // moss letter, as PersonProfile, People and FeedPeople draw it.
                    Circle().fill(mine || initial != nil ? Brand.moss.opacity(0.12) : Brand.creamDark)
                    if let avatar, let u = URL(string: avatar) {
                        TreePhoto(url: u) { Color.clear }.clipShape(.circle)
                    } else if let initial {
                        Text(String(initial).uppercased())
                            .font(.brand(12, .black, relativeTo: .caption))
                            .foregroundStyle(Brand.moss)
                    } else {
                        Image(systemName: "leaf.fill")
                            .font(.system(size: 12, weight: .semibold))
                            .foregroundStyle(Brand.moss)
                    }
                }
                .frame(width: 28, height: 28)
                .accessibilityHidden(true)
                Text(name)
                    .font(.system(size: 13, weight: .semibold))
                    .foregroundStyle(Brand.ink)
                    .lineLimit(1)
                }
                // A public profile's name opens that profile (Hidde,
                // 2026-11-17); "A visitor" and your own note stay plain.
                if let onName {
                    Button(action: onName) { who.frame(minHeight: 44).contentShape(Rectangle()) }
                        .buttonStyle(.plain)
                        .padding(.vertical, -8)
                        .accessibilityIdentifier("note-author")
                } else {
                    who
                }
                Spacer(minLength: 8)
                Text(date.formatted(date: .abbreviated, time: .omitted))
                    .font(.caption).foregroundStyle(Brand.inkSoft)
                // THE HEART ON A NOTE (Hidde, 2026-12-08, "wel likes!"): the
                // photo heart at the end of the person's line, id "note-<id>".
                if let noteId {
                    PhotoHeart(photoId: "note-" + noteId, forNote: true)
                        .padding(.vertical, -10)
                }
            }
            NoteWords(text: body, mine: mine)
            // OUR ANSWER UNDER THE NOTE (Hidde, 2026-12-08; Google Maps'
            // "Response from the owner"): indented with a thin line, our
            // logo in the same 28 circle, the words at the note's size.
            // No replies between readers.
            if let answer {
                VStack(alignment: .leading, spacing: 4) {
                    HStack(spacing: 8) {
                        ZStack {
                            Circle().fill(Brand.moss.opacity(0.12))
                            Image("TreeMark").resizable().scaledToFit().frame(width: 18, height: 18)
                        }
                        .frame(width: 28, height: 28)
                        .accessibilityHidden(true)
                        Text(verbatim: "Ancient Trees")
                            .font(.system(size: 13, weight: .semibold))
                            .foregroundStyle(Brand.ink)
                        if let answerDate {
                            Text(answerDate.formatted(date: .abbreviated, time: .omitted))
                                .font(.caption).foregroundStyle(Brand.inkSoft)
                        }
                    }
                    Text(answer)
                        .font(.system(size: 16))
                        .lineSpacing(3)
                        .foregroundStyle(Brand.ink)
                        .fixedSize(horizontal: false, vertical: true)
                }
                .padding(.leading, 14)
                .overlay(alignment: .leading) { Rectangle().fill(Brand.creamDark).frame(width: 2) }
                .padding(.top, 8)
                .accessibilityElement(children: .combine)
                .accessibilityIdentifier("note-answer")
            }
        }
        .padding(.horizontal, 14).padding(.vertical, 12)
        .frame(maxWidth: .infinity, alignment: .leading)
        .background(mine ? Brand.mossTint : Brand.surface, in: .rect(cornerRadius: 14))
        .overlay { if !mine { RoundedRectangle(cornerRadius: 14).strokeBorder(Brand.hairline, lineWidth: 1) } }
    }

    /// A note's writer, tapped: their profile, asked again with the session
    /// when the page loaded before it (signed out: sign in first).
    private func openNoteAuthor(_ n: TreeNotes.Note) {
        let tree = tree.id, at = n.created_at
        openPerson(n.author_id) {
            await TreeNotes.authorId(tree: tree, createdAt: at, token: await account.freshToken())
        }
    }

    /// The one ask, a quiet pill like addPhotoRow (Hidde, 2026-10-24: "the
    /// text and button dont really work together this way"): the guidance is
    /// inside the sheet.
    private func noteButton(onGrey: Bool) -> some View {
        Button { openNote() } label: {
            Label(notes.mine == nil ? String(localized: "Write a note") : String(localized: "Edit your note"),
                  systemImage: "square.and.pencil")
                .font(.subheadline.weight(.semibold))
                .foregroundStyle(Brand.ink)
                .padding(.horizontal, 18)
                .frame(minHeight: 44)
                .background(onGrey ? Brand.surface : Color.clear, in: .capsule)
                .overlay { Capsule().strokeBorder(Brand.hairline, lineWidth: 1) }
                .contentShape(.capsule)
        }
        .buttonStyle(.plain)
        .accessibilityIdentifier("tree-note-ask")
    }

    /// Signed out, the sign-in sheet and nothing else (hard rule 11: the
    /// server decides who is signed in). The gate is SignedOutWalk's
    /// testNoteAsks.
    private func openNote() {
        guard account.isSignedIn else { noteSignIn = true; return }
        noteText = notes.mine?.body ?? ""
        noteFailed = false
        writingNote = true
    }

    /// THE NOTE SHEET (CONVENTIONS.md "One button, the guidance inside the
    /// sheet"; the web's note-dlg): a BrandSheet, presented inline above so
    /// sheetcheck sees it. The prompt as the field's placeholder, two examples
    /// under it, the name and date it will show, Add note. Editing your own
    /// note reopens it prefilled with Save and Delete.
    private var noteSheetButtons: [SheetButton] {
        var b: [SheetButton] = [
            .primary(notes.mine == nil ? String(localized: "Add note") : String(localized: "Save note"), id: "tree-note-send") { submitNote() },
        ]
        if notes.mine != nil {
            b.append(.destructiveQuiet(String(localized: "Delete note"), id: "tree-note-delete") { deleteNote() })
        }
        b.append(.quiet(String(localized: "Cancel")) { writingNote = false })
        return b
    }

    private var noteFields: some View {
        let named = (profiles.myPublic ?? false) ? profiles.me?.display_name : nil
        return VStack(alignment: .leading, spacing: 10) {
            ZStack(alignment: .topLeading) {
                TextEditor(text: $noteText)
                    .font(.system(size: 16))
                    .scrollContentBackground(.hidden)
                    .frame(minHeight: 120)
                    .padding(.horizontal, 10).padding(.vertical, 8)
                    .background(Brand.surfaceMuted, in: .rect(cornerRadius: 14))
                    .accessibilityIdentifier("tree-note-field")
                if noteText.isEmpty {
                    Text("What should they know? Where to stand, when to come, what you noticed.")
                        .font(.system(size: 16))
                        .foregroundStyle(Brand.inkSoft.opacity(0.7))
                        .padding(.horizontal, 15).padding(.vertical, 16)
                        .allowsHitTesting(false)
                }
            }
            Text("For example: \u{201C}Best seen from the north side around four, when the sun comes through.\u{201D} Or: \u{201C}There was a church on this square until 1755.\u{201D}")
                .font(.footnote).foregroundStyle(Brand.inkSoft)
                .fixedSize(horizontal: false, vertical: true)
            Text(named.map { String(localized: "Shown as \($0).") }
                 ?? String(localized: "Shown as \u{201C}A visitor\u{201D}."))
                .font(.footnote).foregroundStyle(Brand.inkSoft)
                .fixedSize(horizontal: false, vertical: true)
        }
        .frame(maxWidth: .infinity, alignment: .leading)
        .padding(.top, 16)
        .disabled(noteSaving)
    }

    private func submitNote() {
        let text = noteText.trimmingCharacters(in: .whitespacesAndNewlines)
        guard !text.isEmpty, !noteSaving else { return }
        noteSaving = true
        Task {
            guard let token = await account.freshToken() else {
                // No signal is not a sign-out (Account.apply): signed in, it failed; only a real sign-out asks (2026-11-17).
                noteSaving = false
                if account.isSignedIn { noteFailed = true } else { noteSignIn = true }
                return
            }
            let ok = await notes.save(tree: tree.id, body: text, token: token)
            noteSaving = false
            if ok { writingNote = false } else { noteFailed = true }
        }
    }

    /// Deleted at once, with Undo in the bar (2026-11-30, build 46 round):
    /// the app's rule for removing what can be put back (Navigator.Snack.Undo;
    /// Apple's alert guidance, Material's confirmation guidance). Undo writes
    /// the same words back.
    private func deleteNote() {
        guard !noteSaving else { return }
        let body = notes.mine?.body ?? ""
        let treeId = tree.id
        noteSaving = true
        Task {
            guard let token = await account.freshToken() else { noteSaving = false; return }
            let ok = await notes.delete(tree: treeId, token: token)
            noteSaving = false
            if ok {
                writingNote = false
                guard !body.isEmpty else { return }
                navigator.snack = .init(text: String(localized: "Note deleted"), symbol: "trash", undoAction: { [notes, account] in
                    Task {
                        guard let t = await account.freshToken() else { return }
                        _ = await notes.save(tree: treeId, body: body, token: t)
                    }
                })
            } else { noteFailed = true }
        }
    }

    /// The highest-intent moment there is for this feature: you are on a tree
    /// with no photograph, and 1077 of our 1435 trees are in that state. Asking
    /// here beats a row in settings, and it measures demand for the feature
    /// exactly where somebody would use it.
    /// The photograph as a thumbnail, drawn exactly as MapInset draws the map:
    /// 72 points, a 10 point radius, a white edge and a soft shadow. When
    /// there is no photograph it shows the species mark on the muted surface,
    /// which is what the page shows full size in that case.
    @ViewBuilder private var photoInset: some View {
        Group {
            if let shot = heroOwnShot {
                Image(uiImage: shot).resizable().aspectRatio(contentMode: .fill)
            } else if let p = tree.photo, let url = p.card {
                TreePhoto(url: url) { Brand.surfaceMuted }
            } else {
                ZStack {
                    Brand.surfaceMuted
                    SpeciesMark(species: tree.species, color: Brand.inkSoft.opacity(0.5))
                        .frame(width: 30, height: 30)
                }
            }
        }
        .frame(width: 72, height: 72)
        .clipShape(.rect(cornerRadius: 10))
        .overlay { RoundedRectangle(cornerRadius: 10).strokeBorder(.white.opacity(0.9), lineWidth: 2) }
        .shadow(color: .black.opacity(0.18), radius: 4, y: 2)
    }

    /// The camera, in the corner of the photograph, on every tree of ours and
    /// in the same place whether or not there is a picture already (Hidde,
    /// 2026-08-26: "die knop moet overal gelijk zijn"). Google Maps and Apple
    /// Maps both hang it on a place's image header exactly like this; a
    /// control that moves or disappears is one nobody learns to look for.
    @ViewBuilder private var addPhotoButton: some View {
        // ONLY WHERE THERE IS NO PHOTOGRAPH (Hidde, 2026-08-26: "de camera-
        // actie links bovenin die foto moet alleen staan als er nog geen foto
        // is"). On a tree that already has one it was a second camera two
        // centimetres from the one in the bar, and the bar is where he wants
        // the act promoted.
        //
        // ON EVERY TREE NOW, AND SAYING WHAT IT DOES (Hidde, 2026-10-12: "i
        // still dont see an add photograph button on the tree detailpage").
        // This reverses the 2026-08-26 ruling above: Google Maps keeps an
        // "Add photos" control on a place's photographs whether it has any
        // or not (CONVENTIONS.md, "Adding a photograph of a place"), and a
        // bare camera icon on only some trees was a control nobody found.
        if mine == nil {
            Button { navigator.collectAbout = tree.name; navigator.collectTree = tree.id; navigator.collectAddsPhoto = true; navigator.collectNearby = true } label: {
                Label("Add a photo", systemImage: "camera.fill")
                    .font(.subheadline.weight(.semibold))
                    .lineLimit(1)
                    .fixedSize()
                    .foregroundStyle(Brand.moss)
                    .padding(.horizontal, 14)
                    .frame(minHeight: 44)
                    .background(Brand.mossTint, in: .capsule)
            }
            .buttonStyle(.plain)
            .accessibilityIdentifier("tree-add-photo")
            .accessibilityLabel("Add a photograph of this tree")
        }
    }

    /// ADD A PHOTO on a tree that already has one: a quiet button under the
    /// story, not a pill over the photograph (Hidde, 2026-10-13: "takes up
    /// prime space"). Google Maps keeps "Add a photo" in a place's Photos
    /// section and Apple Maps "Add Your Photos" in Ratings & Photos, both
    /// below the description; neither lays it over the header image
    /// (CONVENTIONS.md, "Add a photo on a place that has one"). A tree with no
    /// photograph keeps addPhotoButton in its empty frame. Same as the website.
    private func startAddPhoto() {
        navigator.collectAbout = tree.name; navigator.collectTree = tree.id
        navigator.collectAddsPhoto = true; navigator.collectNearby = true
    }

    /// Since 2026-10-25 Google Maps' tonal pill ("+ Add photos & videos",
    /// read that day) on the photograph's footer line, 36 points like the
    /// website's; the 44 point touch target comes from the content shape.
    /// The footer pill shows under a photograph in the hero, not over the map
    /// or a photo of your own (the hero's own branches decide which).
    /// WHO TOOK THE PHOTOGRAPH, one line between it and the tree's name: face,
    /// name, when, and the heart right beside them (Hidde, 2026-12-18: "ik zou
    /// alleen het hartje niet rechts uitlijnen, maar naast de naam zetten").
    /// The line changes with the photograph showing. Beside a visitor's
    /// photograph a licensed one carries its credit here, so a swipe never
    /// moves the page; a tree with no visitor's photograph has no line.
    private var hasPhotographer: Bool {
        guard mine == nil, heroOwnShot == nil else { return false }
        let ids = tree.shots.compactMap(\.by)
        return authorsAsked ? ids.contains { photoAuthors[$0]?.author_name != nil } : !ids.isEmpty
    }

    private var photographerHidden: Bool { showingMap || shotAt >= max(1, tree.shots.count) }

    @ViewBuilder private var photographerLine: some View {
        if hasPhotographer {
            HStack(spacing: 6) {
                if let p = shownPhoto, let by = p.by, let a = photoAuthors[by], let name = a.author_name {
                    Button { openPerson(a.author_id) { await self.photoAuthorId(by) } } label: {
                        HStack(spacing: 8) {
                            VisitorFace(name: name, avatar: a.author_avatar, size: 24)
                            Text(name).font(.system(size: 14, weight: .semibold))
                                .foregroundStyle(Brand.ink).lineLimit(1)
                        }
                        .frame(minHeight: 44)
                        .contentShape(Rectangle())
                    }
                    .buttonStyle(.plain)
                    .accessibilityIdentifier("photo-by")
                    if let when = SentAgo.short(a.published_at) {
                        Text("· \(when)").font(.system(size: 13))
                            .foregroundStyle(Brand.inkSoft).lineLimit(1).fixedSize()
                    }
                    PhotoHeart(photoId: p.heartId ?? by.lowercased(), size: 18)
                } else if let p = shownPhoto, let c = Photos.credit(p) {
                    creditText(p, c)
                }
                Spacer(minLength: 16)
            }
            .frame(height: 24)
            // Nobody's name under the map, or under the "Your photo here" card.
            .opacity(photographerHidden ? 0 : 1)
            .allowsHitTesting(!photographerHidden)
            .accessibilityHidden(photographerHidden)
        }
    }

    @ViewBuilder private func creditText(_ p: Photo, _ c: String) -> some View {
        // "Photo:" in front, as the website writes it: a bare
        // name at the foot of a page reads as a signature, not
        // a credit (Nadia, 2026-09-26: "shouldn't it say photo by").
        if let raw = p.creditURL, let u = URL(string: raw) {
            // The name links to the photographer's site when
            // the feed says so (credit_url), as the website does.
            Link("Photo: \(c)", destination: u)
                .font(.system(size: 10))
                .foregroundStyle(Brand.inkSoft.opacity(0.45))
                .lineLimit(1)
        } else {
            Text("Photo: \(c)")
                .font(.system(size: 10))
                .foregroundStyle(Brand.inkSoft.opacity(0.45))
                .lineLimit(1)
        }
    }

    /// Who sent each reader's photograph on this tree, asked once per page
    /// (PhotoAuthors: a public profile only).
    private func loadPhotoAuthors() async {
        let ids = tree.shots.compactMap(\.by)
        guard !ids.isEmpty else { return }
        photoAuthors = await PhotoAuthors.load(ids: ids, token: await account.freshToken())
        authorsAsked = true
    }

    private func photoAuthorId(_ by: String) async -> String? {
        await PhotoAuthors.load(ids: [by], token: await account.freshToken())[by]?.author_id
    }

    /// A reader's name, tapped: their profile. Signed out the server hands no
    /// account id, so the sign-in comes first and the tap finishes on the
    /// profile it was for, asked again with the new session (the New from
    /// visitors way, Home.openVisitor).
    private func openPerson(_ id: String?, resolve: @escaping @MainActor () async -> String?) {
        if let id, account.isSignedIn { navigator.push = .person(id); return }
        // Signed in without an id (the page loaded before the session did):
        // ask the server again, never the sign-in sheet (Hidde, 2026-11-17:
        // a signed-in tap on a name looped into sign-in).
        if account.isSignedIn {
            Task { @MainActor in
                if let id = await resolve() { navigator.push = .person(id) }
            }
            return
        }
        nudge.require(.general) {
            Task { @MainActor in
                if let id = await resolve() { navigator.push = .person(id) }
            }
        }
    }

    @ViewBuilder private var mineMenuItems: some View {
                    // ONE EDIT TREE (Hidde, 2026-11-30: "edit tree, en dat
                    // je dan alles kan aanpassen, in plaats van dat je alle
                    // opties onder die drie puntjes doet"): iNaturalist's
                    // Edit Observation, Polarsteps' Edit step, AllTrails'
                    // Edit activity. The five field lines and Remove moved
                    // into it (Screens/EditTree.swift).
                    Button { editingTree = true } label: {
                        Label("Edit tree", systemImage: "pencil")
                    }
                    .accessibilityIdentifier("mine-menu-edit")
                    // "Stop sharing the link" left this menu on 2026-10-30
                    // (Hidde: "Deze functie begrijp ik niet; die zou ik
                    // liever niet hebben"). Removing the tree still takes
                    // its link down.
                    // Not on an approved tree, which is ours by then,
                    // nor on one already folded into ours.
                    if let m = live, m.treeId == nil, m.status != .published, !isUnsure {
                        Button { merging = true } label: {
                            Label("Merge with another tree", systemImage: "arrow.triangle.merge")
                        }
                    }
    }

    @ViewBuilder private var oursMenuItems: some View {
        // SUGGEST AN EDIT, first (Hidde, 2026-11-30): Google Maps',
        // komoot's and AllTrails' word for changing a place
        // somebody else made, checked before it shows. On a tree you
        // added yourself: Edit tree instead (`ownRow`).
        if ownRow != nil {
            Button { editingTree = true } label: {
                Label("Edit tree", systemImage: "pencil")
            }
            .accessibilityIdentifier("ours-menu-edit-own")
        } else {
            Button {
                suggest(.edit)
            } label: {
                Label("Suggest an edit", systemImage: "pencil")
            }
            .accessibilityIdentifier("ours-menu-suggest")
        }
        // TWO CHOICES, never a list of faults (Hidde, 2026-12-28: "suggest an edit",
        // "somethings wrong", "die onderverdeling is wel lekker rustig"). Which fault it
        // is, is asked under Getting there, or told in their own words here.
        Button { report("Something here is wrong:") } label: {
            Label("Something's wrong", systemImage: "flag")
        }
        .accessibilityIdentifier("ours-menu-wrong")
    }

    /// Off this page: down into its card on the map (TreeRise), else the
    /// navigation's own back.
    private func leave() {
        if let sheetClose { sheetClose() } else { dismiss() }
    }

    /// The risen page's own top row (TreeRise): back on the left, share and
    /// report in one capsule on the right, as iOS 26 draws the bar's own.
    private func riseBar(_ close: @escaping () -> Void) -> some View {
        HStack {
            Button(action: close) {
                Image(systemName: "chevron.left")
                    .font(.system(size: 17, weight: .semibold))
                    .frame(width: 44, height: 44)
                    .riseGlass(.circle)
                    // A plain button only takes taps on what it draws, and a
                    // thin chevron draws almost nothing.
                    .contentShape(.circle)
            }
            .buttonStyle(.plain)
            .accessibilityLabel("Back")
            .accessibilityIdentifier("pin-page-back")
            Spacer()
            if mine != nil {
                // Yours: the ellipsis with Edit tree, as the pushed page has.
                Menu { mineMenuItems } label: {
                    Image(systemName: "ellipsis")
                        .font(.system(size: 17, weight: .semibold))
                        .frame(width: 44, height: 44)
                        .riseGlass(.circle)
                        .contentShape(.circle)
                }
                .accessibilityIdentifier("mine-menu")
                .accessibilityLabel("More")
            } else {
            HStack(spacing: 0) {
                ShareLink(item: Shared.tag(URL(string: "https://ancienttrees.app" + tree.url)!, from: "tree"),
                          subject: Text(tree.shownName), message: Text("\(tree.shownName), \(tree.shownCity).")) {
                    Image(systemName: "square.and.arrow.up")
                        .font(.system(size: 17, weight: .semibold))
                        .frame(width: 44, height: 44)
                        .contentShape(.rect)
                }
                .buttonStyle(.plain)
                .countsShare("tree")
                .accessibilityLabel("Share this tree")
                SaveHeart(tree: tree, look: .bare(44))
                Menu { oursMenuItems } label: {
                    Image(systemName: "ellipsis")
                        .font(.system(size: 17, weight: .semibold))
                        .frame(width: 44, height: 44)
                        .contentShape(.rect)
                }
                .accessibilityIdentifier("ours-menu")
                .accessibilityLabel("Report a problem")
            }
            .padding(.horizontal, 4)
            .riseGlass(.capsule)
            }
        }
        .foregroundStyle(Brand.moss)
        .padding(.horizontal, 16)
    }

    private var addPhotoRow: some View {
        Button { startAddPhoto() } label: {
            Label("Add a photo", systemImage: "camera")
                .font(.system(size: 14, weight: .semibold))
                // ONE LINE IN EVERY LANGUAGE (Hidde, 2026-12-09: "de ajouter
                // un photo ziet er ook dramatisch uit"; Portuguese broke in
                // two on an SE, French at a larger text size). The pill keeps
                // its words; the name beside it gives way and truncates.
                .lineLimit(1)
                .fixedSize()
                .foregroundStyle(Brand.ink)
                .padding(.horizontal, 14)
                .frame(height: 36)
                .background(Brand.surface.opacity(0.92), in: .capsule)
                .shadow(color: .black.opacity(0.18), radius: 3, y: 1)
                .padding(.vertical, 4)
                .contentShape(.rect)
                .padding(.vertical, -4)
        }
        .buttonStyle(.plain)
        .accessibilityIdentifier("tree-add-photo")
        .accessibilityLabel("Add a photograph of this tree")
    }

    /// One dot per page, the add page included (AllTrails' dots, Hidde
    /// 2026-10-13), drawn like the website's .photo-dots.
    private var pageDots: some View {
        let onAdd = shotAt >= tree.shots.count
        return HStack(spacing: 6) {
            ForEach(0...tree.shots.count, id: \.self) { i in
                Circle()
                    .fill(onAdd ? (i == shotAt ? Brand.inkSoft : Brand.ink.opacity(0.25))
                                : Color.white.opacity(i == shotAt ? 1 : 0.55))
                    .frame(width: 7, height: 7)
                    .shadow(color: .black.opacity(onAdd ? 0 : 0.35), radius: 1)
            }
        }
        .allowsHitTesting(false)
        .accessibilityHidden(true)
    }

    /// The hero's last page: the ask where the photographs are.
    private var addPhotoPage: some View {
        VStack(spacing: 6) {
            Image(systemName: "camera")
                .font(.system(size: 30, weight: .regular))
                .foregroundStyle(Brand.inkSoft.opacity(0.45))
                .padding(.bottom, 4)
            Text("Your photo here")
                .font(.system(size: 17, weight: .semibold))
                .foregroundStyle(Brand.ink)
            Text("Seen this tree? Show the next visitor how it looks.")
                .font(.system(size: 14))
                .foregroundStyle(Brand.inkSoft)
                .multilineTextAlignment(.center)
                .frame(maxWidth: 250)
            Button { startAddPhoto() } label: {
                Text("Add a photo")
                    .font(.subheadline.weight(.semibold))
                    .foregroundStyle(Brand.moss)
                    .padding(.horizontal, 18)
                    .frame(minHeight: 44)
                    .background(Brand.surface, in: .capsule)
                    .overlay { Capsule().strokeBorder(Brand.hairline, lineWidth: 1) }
                    .contentShape(.capsule)
            }
            .buttonStyle(.plain)
            .padding(.top, 10)
            .accessibilityIdentifier("tree-add-photo-page")
        }
        .padding(24)
        .frame(maxWidth: .infinity, maxHeight: .infinity)
        .background(Brand.surfaceMuted)
    }

    /// One action in the bar, drawn as a circle. Same 52 points, same border
    /// and same surface as the heart beside it, so a row of them reads as one
    /// control repeated rather than as three unrelated buttons.
    private func barCircle(_ symbol: String, _ label: String, id: String,
                           action: @escaping () -> Void) -> some View {
        Button(action: action) {
            Image(systemName: symbol)
                .font(.title3)
                .foregroundStyle(Brand.moss)
                .frame(width: 52, height: 52)
                .background(Brand.surface, in: .circle)
                .overlay { Circle().strokeBorder(Brand.hairline, lineWidth: 1) }
        }
        .buttonStyle(.plain)
        .accessibilityIdentifier(id)
        .accessibilityLabel(label)
    }

    // THE BUTTON FOLLOWS THE DISTANCE (Hidde, 2026-10-10: "should it get
    // directions again as main cta?", then "ok makes sense"). Further than
    // 200 m, or when we do not know where you are, the way there leads, the
    // Google and Apple Maps place page; within 200 m Collect leads, which is
    // his 2026-10-09 ruling for the moment it was made for. Board "Tree page"
    // on the Discover canvas.

    /// How far you are from this tree, only from a real fix: the fallback
    /// location is nobody's position and must not put a distance in a button.
    private var kmAway: Double? {
        guard location.known, let o = origin else { return nil }
        return tree.distanceKm(from: o.lat, o.lng)
    }

    /// A BAND, NOT A LINE (Hidde, 2026-11-04: "Yes, build it"): Collect
    /// takes over within 200 m as before and gives way again only past 250 m,
    /// so a fix wandering 20 to 50 m near the line cannot swap the big button
    /// under somebody's thumb. Apple's region checks keep the same margin.
    @State private var nearTree = false
    private var standingHere: Bool { nearTree }

    static func staysNear(was: Bool, km: Double?) -> Bool {
        guard let d = km else { return false }
        return d <= 0.2 || (was && d <= 0.25)
    }

    private var collected: Bool { saved.isVisited(tree.id) }

    private var collectedOn: String? {
        guard let d = saved.collected.first(where: { $0.treeId == tree.id })?.visitedAt else { return nil }
        return String(localized: "On \(d.formatted(.dateTime.day().month(.wide).year())).", comment: "collected on a date, e.g. On 3 December 2026.")
    }

    /// SIGN IN FIRST, THEN THE OVERLAY (Hidde, 2026-10-12: "make sure you do
    /// the login screen before taking a photo to collect. First login than
    /// overlay"). Every way to collect needs the account, so asking here
    /// covers the camera, the library and the no-photograph tick at once, and
    /// the overlay opens after the sign-in rather than being forgotten by it.
    /// The photograph used to be taken first and the sign-in asked after,
    /// which threw the photograph away.
    private func openCollectChoice() {
        guard account.isSignedIn else {
            nudge.require(.keepTree(tree.name)) { choosingCollect = true }
            return
        }
        choosingCollect = true
    }

    /// THE CAMERA OR THE LIBRARY, opened from here, straight after the collect
    /// sheet closes (Hidde, 2026-10-10: "when i click either camera or photo
    /// option it opens another overlay before starting the camera"). The flow
    /// opens afterwards with the photograph in hand (navigator.collectShot /
    /// collectPicked), at its next step rather than at its own first screen.
    private enum PhotoWay { case camera, library }
    private func startPhoto(_ way: PhotoWay) {
        afterChoice = {
            switch way {
            case .camera:
                // The fix arrives while the camera is open, as in the flow.
                if !location.known && !location.denied { location.ask() }
                if CameraPicker.isRefused { photoRefused = .camera } else { photoCamera = true }
            case .library:
                photoLibrary = true
            }
        }
        choosingCollect = false
    }

    /// Hands the photograph to the collect flow, once the picker has gone.
    private func openFlowWithPhoto() {
        guard pendingShot != nil || pendingPicked != nil else { return }
        navigator.collectAbout = tree.name
        navigator.collectTree = mine == nil ? tree.id : nil
        navigator.collectShot = pendingShot
        navigator.collectPicked = pendingPicked
        pendingShot = nil
        pendingPicked = nil
        navigator.collectNearby = true
    }

    /// THE COLLECT SHEET, three states in the one sheet (Kit/BrandSheet.swift).
    /// Three ways to collect (Hidde, 2026-10-10: "3 opties voor collecting -
    /// make photo, from library and last collect without photograph"):
    /// iNaturalist's Observe offers the camera, the photo library and a record
    /// with no media side by side, and every app's photo choice is "take" over
    /// "choose" (CONVENTIONS.md, "Collecting: the camera, your photos, or
    /// without").
    @ViewBuilder private var collectChoice: some View {
        BrandSheet(
                icon: collected ? "checkmark.seal" : "camera",
                title: collected ? String(localized: "You collected \(tree.shownName)") : String(localized: "Collect \(tree.shownName)"),
                message: collected ? collectedOn : String(localized: "Take a photograph to add it to your trees."),
                buttons: [
                    .primary(String(localized: "Take a photograph"), "camera", id: "collect-with-photo") { startPhoto(.camera) },
                    .secondary(String(localized: "Choose from your photos"), "photo.on.rectangle", id: "collect-from-library") { startPhoto(.library) },
                ] + (collected
                    ? [.destructiveQuiet(String(localized: "Remove from collected"), id: "uncollect") { uncollectWithUndo() }]
                    // NO "Collect without a photograph" since 2026-10-14 (Hidde:
                    // "it makes it more special to collect them and forces
                    // people to participate and make photos"). Trees collected
                    // without one before then stay collected.
                    : []))
    }

    /// REMOVED AT ONCE, WITH UNDO (Hidde, 2026-10-10: "it feels weird when
    /// clicking remove from collected that so much changes in the design of
    /// the overlay", then "your suggestion sounds ok"). Apple's alert guidance
    /// and Material's confirmation guidance both say a reversible removal is
    /// done at once and offers Undo rather than asking; the photographs stay,
    /// and Undo puts the tick back on the day it was first made.
    private func uncollectWithUndo() {
        let when = saved.collected.first(where: { $0.treeId == tree.id })?.visitedAt ?? Date()
        afterChoice = {
            if saved.isVisited(tree.id) { saved.toggleVisited(tree.id) }
            navigator.snack = .init(text: String(localized: "Removed from collected"), symbol: "checkmark.seal",
                                    undo: .recollect(tree.id, when))
        }
        choosingCollect = false
    }

    /// A 52 point circle in the bar, the same as the bookmark beside it.
    private func barCircle(_ symbol: String, on: Bool = false) -> some View {
        Image(systemName: symbol)
            .font(.title3)
            .foregroundStyle(Brand.moss)
            .frame(width: 52, height: 52)
            .background(on ? Brand.moss.opacity(0.12) : Brand.surface, in: .circle)
            .overlay { Circle().strokeBorder(on ? Brand.moss : Brand.hairline, lineWidth: 1) }
    }

    // THE THREE BUTTONS WITH WORDS (Hidde, 2026-12-16; AllTrails' bar, "heel
    // nice dat glass based design"): Save first and green, Take me there,
    // Collect. At the tree itself Collect comes first and green, as on 10-09.
    // Saved and collected are light green, and once collected nothing here is
    // loud any more. Apple's glass from iOS 26; white buttons before it, as on
    // Android. They slide where the words do not fit.
    private func buttons(tight: Bool) -> some View {
        let collectFirst = standingHere && !collected
        return HStack(spacing: tight ? 6 : 8) {
            if collectFirst { collectPill(loud: true) }
            SaveHeart(tree: tree, look: .pill(loud: !collectFirst && !collected))
            Button { Directions.walk(lat: tree.lat, lng: tree.lng) } label: {
                BarPill(symbol: "arrow.turn.up.right",
                        words: String(localized: "bar-directions", defaultValue: "Take me there", comment: "button in the tree page's bar: opens the route; the shortest natural word"))
            }
            .buttonStyle(.plain)
            .accessibilityIdentifier("tree-take-me-there")
            .accessibilityLabel("Take me there")
            if !collectFirst { collectPill(loud: false) }
        }
        .environment(\.tightBar, tight)
    }

    private func collectPill(loud: Bool) -> some View {
        Button { openCollectChoice() } label: {
            BarPill(symbol: collected ? "checkmark.seal.fill" : "camera",
                    words: collected ? String(localized: "bar-collected", defaultValue: "Collected", comment: "button in the tree page's bar: this one tree is collected")
                                     : String(localized: "bar-collect", defaultValue: "Collect", comment: "button in the tree page's bar: collect this tree"),
                    tone: loud ? .loud : collected ? .done : .plain)
        }
        .buttonStyle(.plain)
        .accessibilityIdentifier("tree-add-photo-bar")
        .accessibilityLabel(collected ? String(localized: "bar-collected", defaultValue: "Collected", comment: "button in the tree page's bar: this one tree is collected") : String(localized: "Collect this tree"))
    }

    @ViewBuilder private var actionBar: some View {
        if mine == nil, !isDraft { floatingBar } else { ownBar }
    }

    private var floatingBar: some View {
        ViewThatFits(in: .horizontal) {
            buttons(tight: false).padding(.horizontal, 20)
            buttons(tight: true).padding(.horizontal, 20)
            ScrollView(.horizontal, showsIndicators: false) { buttons(tight: false).padding(.horizontal, 20).padding(.vertical, 8) }
                .scrollClipDisabled()
                .padding(.vertical, -8)
        }
        .padding(.top, 14)
        .padding(.bottom, 6)
        .frame(maxWidth: .infinity)
        // The page fades out behind the buttons, so no half line of text
        // stands between them.
        .background {
            LinearGradient(stops: [
                .init(color: Color(.systemBackground).opacity(0), location: 0),
                .init(color: Color(.systemBackground).opacity(0.86), location: 0.45),
                .init(color: Color(.systemBackground), location: 1),
            ], startPoint: .top, endPoint: .bottom)
                .ignoresSafeArea(edges: .bottom)
                .allowsHitTesting(false)
        }
    }

    private var ownBar: some View {
        HStack(spacing: 10) {
            // The hand-off, and it is a REVERSAL of 2026-08-24, when this
            // button was pointed at our own walk screen because "waarom stuurt
            // ie je dan naar een andere app als je in de app kan navigeren".
            // Both readings are his and the second one is about the case rather
            // than the principle: a walk of nine stops is ours to run, a single
            // tree is a destination and maps apps do destinations.
            // STRAIGHT TO MAPS for a single tree (Hidde, 2026-08-25: "just let
            // people open google maps directly for now, as mvp its fine until we
            // build the whole location for ourselves"). It opened our own walk
            // screen, which is right for a walk of nine stops in a city and
            // absurd for one tree seventeen kilometres away: a route with one
            // destination and nothing to string together is what every maps app
            // already does better than we will for a long time.
            //
            // Our walk screen keeps the multi-stop case, which is where the live
            // routing built earlier today belongs anyway.
            // "Take me there" while it is alone, "Take me" once the photo
            // button stands beside it: three controls at 375 points wrapped
            // the label onto two lines, which reads as a layout fault rather
            // than as a short word (seen on the sweep, 2026-08-26).
            // ON YOUR OWN TREE THERE IS NO BIG BUTTON AT ALL (Hidde,
            // 2026-09-01, having walked the flow: "je komt op de boom
            // detailpagina met een grote knop take me there eronder, dat is
            // niet perse de knop die je daar wilt hebben").
            //
            // This is the second correction of the same fault. On 2026-08-29
            // directions and the camera traded places, which fixed the absurd
            // half (a route to a tree you are standing under) and left the
            // other one: "Add a tree", loudest control on the page, on the
            // tree you added a second ago. Both read as though the save did
            // not take, which is exactly what he reported.
            //
            // The convention says the loudest control belongs to the thing you
            // just made, and here there is nothing left to shout: the tree is
            // saved, its state says so at the top of the page, and what is
            // still missing is offered inline where it belongs, on the species,
            // the age and the story. So the bar becomes a row of equal circles,
            // which is what Apple Maps does on a place with several actions and
            // no single primary one. See CONVENTIONS.md, "Landing after you
            // have added something".
            if isUnsure {
                // SEND, when you were not sure which of ours it is: nothing is
                // added to your trees, so the act is sending it to us.
                Button { sendUnsure() } label: {
                    Label("Send", systemImage: "paperplane.fill")
                        .lineLimit(1)
                }
                .buttonStyle(BrandButtonStyle())
                .accessibilityIdentifier("draft-save")
            } else if isDraft {
                // SAVE, on a tree still being added (Hidde, 2026-09-26: the
                // form before this page asked the same things, so the page is
                // the form). After it the page stays and this becomes Share.
                Button { saveDraft() } label: {
                    Label("Save tree", systemImage: "checkmark")
                        .lineLimit(1)
                }
                .buttonStyle(BrandButtonStyle())
                .accessibilityIdentifier("draft-save")
            } else if mine != nil {
                // ONE ACTION, AND IT IS SHARE (Hidde, 2026-09-01: "all cta's
                // below dont make sense, i think the only thing that makes
                // sense below is a share button for people to share their tree
                // on social media").
                //
                // This is the third pass at this bar and the first one that
                // asks what somebody actually wants at this moment. Directions
                // to a tree you are standing under, a camera on the tree you
                // just photographed, a heart on a tree that is already yours:
                // three controls, none of them a thing anybody would do next.
                //
                // Sharing has no such problem. What Strava does with an
                // activity is what this needs, for the same reason: there is no
                // page to link to, so the thing shared is a picture with the
                // facts and our mark on it. See Kit/ShareCard.swift.
                //
                // The button appears when the card has been drawn, a few
                // milliseconds after the page does. A button that is there but
                // does nothing until then would be worse.
                // IT SHARES A LINK NOW, not only a picture (Hidde,
                // 2026-09-02: "kunnen we niet een pagina maken van de boom die
                // wel deelbaar is?"). The page is unlisted and it does not
                // exist until this button is tapped, which is why this is a
                // button and a sheet rather than a ShareLink: a ShareLink needs
                // its item before anybody has asked for one, and nothing of
                // somebody's should be published by opening a page.
                //
                // The picture goes in beside the link, so Instagram takes the
                // card and Messages takes both. See Kit/ShareSheet.swift.
                Button { shareMine()
                } label: {
                    HStack(spacing: 8) {
                        if preparing { ProgressView().tint(Brand.ink) }
                        Label("Share this tree", systemImage: "square.and.arrow.up")
                            .lineLimit(1)
                    }
                }
                // Grey: green stood where Save tree had just been and read as
                // a save still to do (Hidde, 2026-12-29).
                .buttonStyle(BrandButtonStyle(prominent: false))
                .accessibilityIdentifier("mine-share")
            }
        }
        // The same 20 as the page's content above it; at 16 the bar began
        // four points left of every paragraph, which is the drift the layout
        // gate exists to catch.
        .padding(.horizontal, 20)
        .padding(.bottom, 8)
        .padding(.top, 10)
        // OPAQUE, WITH A HAIRLINE, and no fade at all.
        //
        // The fade was the second attempt at this and it had the same fault as
        // the first, smaller. At 96 percent opacity the story showed through
        // the whole bar as ghost text; with an 18 point gradient above it, the
        // one line of story that happens to sit in that band is drawn at half
        // strength THROUGH the top of the green button, which reads as a
        // rendering fault rather than as depth. The flow walk photographed it
        // on the first tree it opened (2026-08-27).
        //
        // A solid bar with a hairline over it is what Apple Maps, Google Maps
        // and AllTrails all do with a bottom action bar, and it cannot produce
        // half a letter anywhere.
        .background(alignment: .top) {
            VStack(spacing: 0) {
                Brand.hairline.frame(height: 0.5)
                Brand.ground
            }
            .ignoresSafeArea(edges: .bottom)
        }
    }
}

/// The bar over the tree page's photograph. On iOS 26 the buttons are glass
/// discs that float on the picture and on the text alike, so the bar has no
/// background at all. Before 26 they are plain "Back" and two glyphs: hidden
/// there, the clock and "Back" sat on top of the facts once the page scrolled
/// (walk before build 42, 2026-11-25, iOS 18.6). There the bar keeps the
/// system's own behaviour, clear at the top edge over the photograph and the
/// system material once text scrolls under it (AncientTreesApp's appearance).
struct HeroBarBackground: ViewModifier {
    func body(content: Content) -> some View {
        if #available(iOS 26, *) {
            content.toolbarBackground(.hidden, for: .navigationBar)
        } else {
            content
        }
    }
}

/// The one editor behind every blank on a tree of your own.
///
/// Deliberately dull: a title, a field, Cancel and Save. Nothing here is a new
/// interaction, because filling in a text field is the most settled thing in
/// software and inventing a version of it would be the third time in one day.
struct FieldEditor: View {
    let field: TreeDetail.EditableField
    let initial: String
    let onSave: (String) -> Void
    let onCancel: () -> Void

    @State private var text: String = ""
    @FocusState private var focused: Bool

    var body: some View {
        NavigationStack {
            VStack(alignment: .leading, spacing: 12) {
                if field.long {
                    TextField(field.prompt, text: $text, axis: .vertical)
                        .lineLimit(4...10)
                        .focused($focused)
                } else {
                    TextField(field.prompt, text: $text)
                        .keyboardType(field == .girth ? .decimalPad : .default)
                        .focused($focused)
                }
                if let hint = field.hint {
                    Text(hint)
                        .font(.footnote)
                        .foregroundStyle(Brand.inkSoft)
                        .fixedSize(horizontal: false, vertical: true)
                }
                Spacer()
            }
            .padding(16)
            .navigationTitle(field.prompt)
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .cancellationAction) {
                    Button("Cancel") { onCancel() }
                }
                ToolbarItem(placement: .confirmationAction) {
                    Button("Save") {
                        onSave(text.trimmingCharacters(in: .whitespacesAndNewlines))
                    }
                }
            }
        }
        .presentationDetents(field.long ? [.medium, .large]
                             : [.height(field.hint == nil ? 220 : 260)])
        .onAppear { text = initial; focused = true }
    }
}


extension View {
    /// The bar's round glass on iOS 26, a material on older systems.
    @ViewBuilder func riseGlass<S: Shape>(_ shape: S) -> some View {
        if #available(iOS 26, *) {
            self.glassEffect(.regular, in: shape)
        } else {
            self.background(.regularMaterial, in: shape)
        }
    }
}
