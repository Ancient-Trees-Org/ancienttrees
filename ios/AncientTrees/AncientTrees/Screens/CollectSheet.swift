// Collecting a tree: one action, and we work out which kind it was.
//
// Hidde, 2026-08-23, on the two verbs that would not explain themselves:
// "add en collect zijn wel moeilijk uit te leggen". They were, and the reason
// is worth keeping written down, because it is a design lesson rather than a
// naming one. ADD and COLLECT are the SAME PHYSICAL ACT: you stand in front
// of a tree and photograph it. What separates them is not something the
// person does, it is something only our database knows. Two buttons asked
// them to answer a question they cannot answer, and no wording fixes that.
//
// So there is one button and one camera, and the app resolves the outcome
// from where the shutter fell:
//
//   one confident match   -> "This is the Totteridge Yew", ticked off
//   several candidates    -> "Which one is it?", a short list
//   nothing of ours near  -> a tree we do not have; keep it, or offer it
//
// The words "add" and "collect" survive as OUTCOMES WE REPORT, never as a
// choice on the way in. Seek works exactly this way: you point the camera and
// it tells you what you found, it does not ask first whether you think the
// species is in its database.
//
// WHY A PHOTOGRAPH IS COMPULSORY HERE. Hidde: "er is een psychologie dat
// mensen een actie laten doen het meer waard maakt". True, and there is a
// harder reason under it: the photograph is PROOF OF PRESENCE. A tick with no
// photograph is a button you can press from the sofa, and a collection you
// can fake is worth nothing to the person holding it. Geocaching makes you
// sign a physical logbook for the same reason. The web keeps a no-photo path
// at /contribute, which is the honest escape hatch; inside the app there is
// none.
//
// WHERE THE LOCATION COMES FROM, rewritten 2026-08-28. It used to be
// CoreLocation and nothing else, on the reasoning that a photo taken through
// UIImagePickerController arrives as a bare UIImage with every scrap of
// metadata gone. That is still true of the camera path and is why it still
// uses the live device fix. It stopped being the whole answer when Hidde asked
// the obvious question: "wat als ik een mooie foto op mn fotorol heb staan en
// die boom wil ik toevoegen." A photograph taken last spring must not be filed
// where you are standing now.
//
// So there are three sources and the record says which one it was:
//
//   .device   the phone, at the shutter. The camera path, unchanged.
//   .photo    the photograph's own coordinate, off the PHAsset (LibraryPicker).
//   .placed   put there by hand, on the map, because the photograph did not say.
//
// A photograph with no location is never refused, which is iNaturalist's rule
// and ours: it is incomplete rather than untrustworthy, and a pin somebody
// dragged into place counts exactly as much as one read out of a file.
//
// The submission reuses the website's own channel (Submission.send, kind
// .tree): no new fields, no name asked, verification happens before anything
// goes live, exactly as Step 0b runs it for the site.

import CoreLocation
import Photos
import SwiftUI

struct CollectSheet: View {
    let catalogue: Catalogue
    let origin: (lat: Double, lng: Double)
    /// The tree somebody tapped the camera on, when there is one. Only the
    /// intro screen reads it: see CollectIntro.
    var about: String? = nil
    var addsPhoto = false
    /// The tree whose own page this started from. Then the person has already
    /// said which tree it is, and the photograph goes on that tree without
    /// the "which one is it" list (Hidde, 2026-10-12: "only go through the is
    /// this the tree flow if you're unsure yourself ... dont force me through
    /// it"). Google Maps' "Add photo" on a place works the same way: the
    /// place is known, so nothing asks which place it was.
    var knownTree: String? = nil
    /// A photograph that arrives already taken or chosen, from the tree page's
    /// sheet: the flow starts at the photograph instead of at its own "take or
    /// choose" screen. nil for both shows the intro.
    var shotIn: UIImage? = nil
    var pickedIn: LibraryPicker.Picked? = nil
    /// A dropped pin's spot ("Add a tree here", 2026-11-22): the place map
    /// opens there when the photograph does not say where it was taken. The
    /// photograph's own GPS, or the phone's at the shutter, still wins.
    var droppedAt: (lat: Double, lng: Double)? = nil
    @State private var started = false

    @Environment(Saved.self) private var saved
    @Environment(Sightings.self) private var sightings
    @Environment(Account.self) private var account
    @Environment(Nudge.self) private var nudge
    @Environment(ReviewPrompt.self) private var reviewPrompt
    @Environment(Navigator.self) private var navigator
    @Environment(MyVotes.self) private var votes
    @Environment(Profiles.self) private var profiles
    @Environment(\.dismiss) private var dismiss
    /// The note offered under the thumb on the payoff (2026-10-25).
    @State private var notes = TreeNotes()
    @State private var noteText = ""
    @State private var noteSending = false
    @State private var noteFailed = false
    @FocusState private var noteFocused: Bool

    /// Where the flow is. One enum rather than five booleans, because the old
    /// sheet grew nine of them and two combinations were unreachable.
    private enum Stage: Equatable {
        case intro
        case place             // the photograph does not say where it was taken
        case identify          // photograph taken, more than one candidate
        case ticked(String)    // tree id, matched and claimed
        case unsure            // one of ours, and they could not say which
        case compare(String)   // looking at one candidate before committing
    }

    /// Where the coordinate on this record came from. Kept because it changes
    /// what the record is worth: a run reading the submission needs to know
    /// whether it is a device fix, a file's own GPS, or somebody's finger.
    enum Fix: String {
        case device, photo, placed

        var note: String {
            switch self {
            case .device: "GPS, standing at the tree"
            case .photo: "from the photograph's own location"
            case .placed: "placed on the map by hand"
            }
        }
    }

    @State private var stage: Stage = .intro
    /// Whether `origin` is a fix or a fallback. See LocationOff.swift.
    @Environment(\.locationState) private var location
    @State private var camera = false
    @State private var library = false
    /// Which permission the recovery sheet is explaining, nil when it is shut.
    @State private var refused: Permission?
    /// They left for Settings from the location step: back with it on, the camera opens.
    @State private var awaitingLocation = false
    @State private var fix: Fix = .device
    /// When the photograph was taken, when the photograph says. Nil for the
    /// camera path, where it is now by definition.
    @State private var taken: Date?
    /// The crosshair while the .place stage is up.
    @State private var placing: CLLocationCoordinate2D?
    /// The place step's map is too wide to point at one tree, so its button
    /// zooms in first (OpenStreetMap's editor, "Zoom in to edit"; CONVENTIONS.md).
    @State private var placeWide = false
    @State private var placeZoomIn = 0
    @State private var placeTyping = false
    /// The person has put the pin somewhere (PinStart.mayPlace).
    @State private var placeMoved = false
    /// How tall the sheet stands, which is a property of the STEP rather than
    /// of the flow. See presentationDetents below.
    @State private var detent: PresentationDetent = .height(210)
    /// The intro's measured height, so the sheet fits it exactly.
    @State private var introHeight: CGFloat = 210
    /// The measured height of a step laid out as the one sheet (ticked,
    /// unsure, compare), so it fits the way BrandSheet does.
    @State private var fitHeight: CGFloat = 420
    @State private var shot: UIImage?
    /// Further photographs chosen together with the first one, at most
    /// `Sightings.maxExtras`. The first stays the tree's picture.
    @State private var extras: [UIImage] = []
    /// The month each of `extras` was taken, same order, nil where unknown.
    @State private var extraMonths: [Int?] = []
    /// Whether the photograph came off the library rather than the camera:
    /// a library photo whose file has no date gets the moment it was picked,
    /// and the row says so (`Sightings.dated`, 2026-11-20).
    @State private var fromLibrary = false
    /// The same fact as one word for the "sighting_recorded" event
    /// (2026-12-03): did people find the camera roll, or only the camera.
    private var photoFrom: String { fromLibrary ? "library" : "camera" }
    /// The date to file the photograph under and what it rests on.
    private var dated: (date: Date, basis: String) {
        Sightings.dated(taken: taken, fromCamera: !fromLibrary)
    }
    /// Whether the tick that led to the last screen was a NEW one (2026-10-12,
    /// Hidde: adding more photos to a tree already collected "shouldnt say you
    /// found"). True by default so every other way into .ticked is unchanged.
    @State private var newFind = true
    /// Where the shutter actually fell. Held separately from `origin` because
    /// the view can be re-evaluated with a newer fix while the outcome screen
    /// is up, and the record must not quietly move.
    @State private var at: (lat: Double, lng: Double)?
    @State private var why = ""
    /// What the tree is called, or what kind it is. Its OWN field since
    /// 2026-09-08; see the two-field note over the form below.
    @State private var callsIt = ""
    /// How many adult hugs around the trunk is, when they answered. See the
    /// note over HugRow at the bottom of this file.
    @State private var hugs: String?
    /// A photograph of the sign beside the tree, when there is one and they
    /// took it. Optional, and never the tree's picture. See the note over
    /// the sign row in the form below.
    @State private var signShot: UIImage?
    /// Which photograph the camera or library is open for: the tree's own
    /// (false) or the sign's (true). One flag rather than a second pair of
    /// covers, so the permission recovery and the pickers stay one path.
    @State private var forSign = false
    @State private var sending = false
    @State private var signingIn = false
    /// Leaving with a photograph in hand asks first. See closeRow.
    @State private var confirmingDiscard = false
    /// The search on the far list. See `closest`.
    @State private var query = ""
    /// Whether this collect also sent a pin correction, so the last screen
    /// can say what happens with it.
    @State private var pinReported = false
    /// The sighting this Save wrote and the photographs in it, so the payoff
    /// can show each one going out (Hidde, 2026-12-03, "Yes, build it").
    @State private var claimedId: UUID?
    @State private var sentPhotos: [UIImage] = []

    /// Everything close enough to be the tree in front of the lens. 400 metres
    /// is deliberately wide: GPS under a canopy is poor and a short list beats
    /// a wrong no.
    static func nearby(origin: (lat: Double, lng: Double), trees: [Tree]) -> [Tree] {
        trees
            .map { ($0, Geo.km(origin, ($0.lat, $0.lng))) }
            .filter { $0.1 <= 0.4 }
            .sorted { $0.1 < $1.1 }
            .prefix(5)
            .map(\.0)
    }

    /// A match we are willing to make WITHOUT asking: the nearest tree is
    /// inside 80 metres and the runner-up is at least twice as far. Both
    /// halves matter. The first is roughly the worst honest GPS error in a
    /// city; the second is what stops us picking one of two trees standing
    /// side by side in a park, which is the single most common report readers
    /// send us ("I could not tell which tree").
    static func confident(origin: (lat: Double, lng: Double), trees: [Tree]) -> Tree? {
        let d = trees
            .map { ($0, Geo.km(origin, ($0.lat, $0.lng))) }
            .sorted { $0.1 < $1.1 }
        guard let first = d.first, first.1 <= 0.08 else { return nil }
        if d.count > 1, d[1].1 < first.1 * 2 { return nil }
        // AND OUR OWN PIN HAS TO BE WORTH MEASURING AGAINST (2026-09-07).
        // Both tests above measure a distance to a coordinate, and an
        // approximate coordinate means we know the park and not the trunk, so
        // the arithmetic is being done against a number that was never a
        // claim about where the tree stands. Hidde, testing in Nara: "the pin
        // was approximate, did I find it?" He photographed a cedar at
        // Nigatsu-do, where three Japanese cedars sit within 200 metres and
        // all three pins are approximate; nothing in this function could have
        // told him, and it would happily have ticked one off for him.
        //
        // So an approximate pin never claims a tree silently. It asks, which
        // is the honest thing and also the useful one: the answer is worth
        // more to us than the tick is to anybody.
        guard first.0.precision == .confirmed else { return nil }
        return first.0
    }

    /// WHEN OUR PIN IS THE THING THAT IS WRONG (Peter, Seville, 2026-10-15).
    /// He stood at the Ombú of La Cartuja and photographed it, and the app
    /// offered only "new tree": our pin was 1.7 km off, so nothing of ours sat
    /// inside `nearby`'s 400 metres. A wrong pin is exactly when somebody's
    /// photograph is worth most to us, and it was the one case with no way to
    /// say "it is yours". So when nothing is near, the list still shows the
    /// closest trees on our map, up to three within three kilometres, and a
    /// search by name. Google Maps does the same when you add a photo: it
    /// suggests places near where it was taken and lets you search for the one
    /// it really is (CONVENTIONS.md, "A photograph whose place we have pinned
    /// wrong"). With nothing of ours within three kilometres the photograph
    /// goes straight to a new tree, as before: out there it almost always is one.
    static func closest(origin: (lat: Double, lng: Double), trees: [Tree]) -> [Tree] {
        let measured: [(tree: Tree, km: Double)] = trees.map { ($0, Geo.km(origin, ($0.lat, $0.lng))) }
        let inReach = measured.filter { $0.km > 0.4 && $0.km <= 3 }
        return inReach.sorted { $0.km < $1.km }.prefix(3).map { $0.tree }
    }

    /// Within 30 metres two photographs are nearly always of the same trunk,
    /// the distance the server matches a sighting at
    /// (scripts/sightings_inbox.py, MATCH_M). Merging a tree of yours into
    /// one of ours is in the ⋯ menu of its page (MergeChooser), never asked
    /// on the way in: "Add a new tree" sits under a list that already names
    /// our trees, and a second screen asking again was removed the day it
    /// shipped (Hidde, 2026-10-18: "deze stap is onnodig"; CONVENTIONS.md,
    /// "Adding a tree that is already on the map").
    static let sameTreeMetres = 30.0

    /// YOUR OWN TREE, PHOTOGRAPHED AGAIN (Hidde, 2026-10-18: "twee losse
    /// pins voor twee foto's van 1 boom"). A second photograph of a tree you
    /// added yourself went through "Add a new tree" and became a second tree
    /// with its own pin, because the list only ever offered OUR trees. Now a
    /// tree of yours within `sameTreeMetres` is offered first; picking it adds
    /// the photograph to that tree (Sightings.addExtra), as Google Maps adds a
    /// photo to a place you already put on the map instead of a new place.
    static func yoursNear(origin: (lat: Double, lng: Double),
                          yours: [Sightings.Sighting]) -> [Sightings.Sighting] {
        let measured = yours.map { ($0, Geo.km(origin, ($0.lat, $0.lng)) * 1000) }
        return measured.filter { $0.1 <= sameTreeMetres }
            .sorted { $0.1 < $1.1 }.prefix(2).map(\.0)
    }

    private var ownNear: [Sightings.Sighting] {
        Self.yoursNear(origin: at ?? origin, yours: sightings.yoursOnly)
    }

    /// Our trees by name, nearest first. Accents and case do not count, so
    /// "ombu" finds the Ombú.
    static func search(_ query: String, origin: (lat: Double, lng: Double), trees: [Tree]) -> [Tree] {
        let q = query.trimmingCharacters(in: .whitespaces)
            .folding(options: [.caseInsensitive, .diacriticInsensitive], locale: nil)
        guard q.count >= 2 else { return [] }
        let named: [Tree] = trees.filter {
            $0.name.folding(options: [.caseInsensitive, .diacriticInsensitive], locale: nil).contains(q)
        }
        let measured: [(tree: Tree, km: Double)] = named.map { ($0, Geo.km(origin, ($0.lat, $0.lng))) }
        return measured.sorted { $0.km < $1.km }.prefix(8).map { $0.tree }
    }

    private var known: Tree? { knownTree.flatMap { catalogue.tree($0) } }

    /// Nothing of ours within 400 m of the photograph: the far list.
    private var nothingNear: Bool {
        Self.nearby(origin: at ?? origin, trees: catalogue.trees).isEmpty
    }

    /// THE SEARCH IS ALWAYS THERE (Hidde, 2026-12-01: search "moet altijd er
    /// zijn"): a name typed wins over the list, near or far.
    private var candidates: [Tree] {
        let here = at ?? origin
        if !query.trimmingCharacters(in: .whitespaces).isEmpty {
            return Self.search(query, origin: here, trees: catalogue.trees)
        }
        return shortlist
    }

    /// The trees near you whatever is typed: what the screen's line talks about
    /// and what "I'm not sure which" sends (Android's CollectSheet `shortlist`).
    private var shortlist: [Tree] {
        let here = at ?? origin
        return nothingNear ? Self.closest(origin: here, trees: catalogue.trees)
                           : Self.nearby(origin: here, trees: catalogue.trees)
    }

    /// THE DISTANCE DECIDES WHAT LEADS (Hidde, 2026-12-01: "als alle bomen 500
    /// m wegstaan, moet de meest duidelijke knop Add a new tree zijn"). Within
    /// this many metres of one of ours the list leads ("Which one is it?");
    /// further, "A new tree?". The distance a tree is ticked off at without
    /// asking (Android CollectRules.LIST_LEADS_METRES).
    static let listLeadsMetres = 80.0

    static func listLeads(origin: (lat: Double, lng: Double),
                          near: [(lat: Double, lng: Double)]) -> Bool {
        near.contains { Geo.km(origin, $0) * 1000 <= listLeadsMetres }
    }

    /// The radius the line names: the furthest tree of the list, up to the
    /// next 10 m ("Three of our trees stand within 40 m of it"), as Android's
    /// CollectRules.withinMetres.
    static func withinMetres(origin: (lat: Double, lng: Double),
                             near: [(lat: Double, lng: Double)]) -> Int {
        let far = near.map { Geo.km(origin, $0) * 1000 }.max() ?? 0
        return max(10, (Int(far) + 9) / 10 * 10)
    }

    /// Further than `nearby` reaches, so picking it says our pin is wrong.
    private func isFar(_ t: Tree) -> Bool {
        Geo.km(at ?? origin, (t.lat, t.lng)) > 0.4
    }

    var body: some View {
        VStack(alignment: .leading, spacing: 0) {
            if stage == .intro {
                // The intro FILLS the sheet so its one action sits where a
                // thumb already is, which is what Airbnb does with any sheet
                // that asks for something. Everything after it is a list or a
                // form, so those scroll.
                CollectIntro(about: about, addsPhoto: addsPhoto,
                             onStart: { openCamera() },
                             onLibrary: { openLibrary() },
                             close: AnyView(closeButton.padding(.trailing, -7)))
                    .padding(.horizontal, 20)
                    // Clear of the drag indicator, then the content decides
                    // the sheet's height: measured, not guessed.
                    .padding(.top, 24)
                    .padding(.bottom, 8)
                    .fixedSize(horizontal: false, vertical: true)
                    .onGeometryChange(for: CGFloat.self) { $0.size.height } action: { h in
                        introHeight = h
                        if stage == .intro { detent = .height(h) }
                    }
                Spacer(minLength: 0)
            } else if stage == .place {
                // A map needs the whole sheet, so this one does not scroll
                // either. Same reason as the intro.
                placeState
            } else if fits {
                // THE ONE SHEET'S LAYOUT for the steps that answer or ask one
                // thing (Hidde, 2026-10-12, "yes"): the tile, the centred
                // title, the pills, and a height that fits what is on it. They
                // were left-aligned in a full-height sheet with half a screen
                // of white under the buttons.
                ScrollView {
                    VStack(spacing: 0) {
                        switch stage {
                        case .ticked(let id): if let t = catalogue.tree(id) { tickedState(t) }
                        case .unsure: unsureState
                        case .compare(let id):
                            if let t = catalogue.tree(id) { compareState(t) }
                        default: EmptyView()
                        }
                    }
                    .frame(maxWidth: .infinity)
                    .padding(.horizontal, 24)
                    .padding(.top, 36)
                    .padding(.bottom, BrandSheetFit.floating ? 28 : 16)
                    .onGeometryChange(for: CGFloat.self) { $0.size.height } action: { h in
                        fitHeight = max(200, h)
                        if fits { detent = fittedDetent }
                    }
                }
                .scrollBounceBehavior(.basedOnSize)
                .modifier(BrandSheetFit())
                .overlay(alignment: .topTrailing) { SheetCloseButton { closeTapped() } }
            } else {
                identifyTitle
                ScrollView {
                    VStack(alignment: .leading, spacing: 14) {
                        identifyState
                    }
                    .padding(.horizontal, 20).padding(.top, 12).padding(.bottom, 16)
                    .frame(maxWidth: .infinity, alignment: .leading)
                }
                .scrollDismissesKeyboard(.interactively)
                identifyFoot
            }
        }
        .brandGround()
        .accessibilityElement(children: .contain)
        .accessibilityIdentifier("spot-sheet")
        // THE SHEET FITS THE STEP, from 2026-08-28. Hidde, looking at an intro
        // that had shrunk to four lines inside a full-height sheet: "lucht gaan
        // vullen met nodeloze zinnen lijkt me iig geen goed idee, maken ze dan
        // de overlay kleiner idk?" They do, and Apple's guidance is the same:
        // a sheet rests at detents and should fit its content rather than the
        // content being written to fill it.
        //
        // The intro offers both heights rather than only medium, which is
        // HIG's own progressive disclosure: it opens at the smaller one, and
        // somebody running large Dynamic Type can still drag it up rather than
        // meeting clipped text. Every later step is a map, a list or a form,
        // and those want the whole sheet.
        // FITTED, not medium. `.medium` is half the phone whatever is on it,
        // and this step holds a title, a line and two buttons: on a large phone
        // that left a hand's width of empty white between the sentence and the
        // buttons, which reads as something that failed to load rather than as
        // air. Apple's own short action sheets are sized to their content.
        //
        // `.large` stays in the set for the same reason it always did: somebody
        // running large Dynamic Type can drag it up rather than meeting clipped
        // text. Every later step is a map, a list or a form, and those want the
        // whole sheet.
        .presentationDetents(stage == .intro ? [.height(introHeight), .large]
                                : fits ? [fittedDetent, .large] : [.large],
                             selection: $detent)
        .onChange(of: stage) { _, now in
            detent = now == .intro ? .height(introHeight) : fits ? fittedDetent : .large
        }
        .brandSheetHandle()
        .presentationBackground(Color(.systemBackground))
        // AND A SWIPE CANNOT THROW IT AWAY EITHER (Hidde, 2026-08-29: "als ik
        // een boom aan het toevoegen ben met een foto moet ik niet zomaar op
        // vorige knop kunnen klikken en dat je dan alles weg gooit, dan moet
        // daar in ieder geval een waarschuwing komen").
        //
        // Guarding the button alone would leave the bigger hole: this is a
        // sheet, and a sheet goes away when you drag it down, which is easier
        // to do by accident than pressing a cross. Disabling the interactive
        // dismiss while there is a photograph is what iOS gives you for exactly
        // this, and it routes every exit through the one control that asks.
        .interactiveDismissDisabled(hasWork)
        // THE ONE SHEET (Kit/BrandSheet.swift, 2026-10-10), which also
        // settles what the old comment here was about: iOS 26 draws an
        // anchored confirmationDialog as a popover and drops its cancel
        // button. Named plainly: since 2026-09-11 the camera path keeps a copy
        // in Photos (Kit/CameraRoll.swift), but only where add permission was
        // given, so for some people the photograph exists nowhere else.
        .sheet(isPresented: $confirmingDiscard) {
            BrandSheet(
                title: String(localized: "Discard this tree?"),
                message: String(localized: "You will lose the photograph and what you have filled in."),
                buttons: [
                    .destructive(String(localized: "Discard", comment: "button: throw away the tree being added"), id: "discard-confirm") {
                        confirmingDiscard = false
                        dismiss()
                    },
                    .secondary(String(localized: "Keep editing")) { confirmingDiscard = false },
                ])
        }
        // A photograph the tree page already has: straight to what it shows.
        .task {
            guard !started else { return }
            started = true
            if let shotIn { resolve(shotIn) } else if let pickedIn { picked(pickedIn) }
        }
        .fullScreenCover(isPresented: $camera) {
            CameraPicker { image in
                if forSign { if let image { signShot = image } } else { resolve(image) }
            }.ignoresSafeArea()
        }
        .sheet(item: $refused) { which in
            // The camera's second button is the route on rather than a refusal,
            // so declining here opens the library and the task still finishes.
            PermissionRecovery(permission: which,
                               onDecline: which == .camera ? { openLibrary(forSign: forSign) }
                                   : which == .treePlace ? { openCamera(placeMyself: true) } : nil,
                               onSettings: which == .treePlace ? { awaitingLocation = true } : nil)
        }
        .onChange(of: location.denied) { _, denied in
            if !denied, awaitingLocation { openCamera() }
        }
        .fullScreenCover(isPresented: $library) {
            LibraryPicker(limit: forSign ? 1 : 1 + Sightings.maxExtras) { p in
                if forSign { if let p { signShot = p.image } } else { picked(p) }
            }.ignoresSafeArea()
        }
        .sheet(isPresented: $signingIn) {
            SignInSheet(reason: .feedback)
        }
        .task {
            // Falls back to the far list's first tree, so -at= somewhere with
            // nothing of ours within 400 m shows the far version of the screen.
            if Launch.collectCompare, let t = Self.nearby(origin: origin, trees: catalogue.trees).first
                ?? Self.closest(origin: origin, trees: catalogue.trees).first {
                at = origin
                shot = UIGraphicsImageRenderer(size: .init(width: 1, height: 1))
                    .image { _ in }
                stage = .compare(t.id)
                return
            }
            if Launch.collectTicked, let t = Self.nearby(origin: origin, trees: catalogue.trees).first
                ?? Self.closest(origin: origin, trees: catalogue.trees).first {
                at = origin
                pinReported = isFar(t)
                shot = UIGraphicsImageRenderer(size: .init(width: 1, height: 1))
                    .image { _ in }
                // -collect-send=sending|sent|waiting shows the photographs
                // going out, for the sweep and the release walk (2026-12-03).
                if Launch.collectSend != nil {
                    newFind = false
                    claimedId = UUID()
                    sentPhotos = ["hero-1", "hero-2"].compactMap { Bundle.main.url(forResource: $0, withExtension: "jpg").flatMap { UIImage(contentsOfFile: $0.path) } }
                }
                stage = .ticked(t.id)
                return
            }
            if Launch.collectDescribe {
                at = origin
                // -describe-photo=hero-1 puts a real picture on the draft, for
                // the App Store panel of adding a tree (2026-10-14).
                if let name = ProcessInfo.processInfo.arguments
                    .first(where: { $0.hasPrefix("-describe-photo=") })?.dropFirst(16),
                   let img = UIImage(contentsOfFile: name.hasPrefix("/") ? String(name) : Bundle.main.url(forResource: String(name), withExtension: "jpg")?.path ?? "") {
                    shot = img
                } else {
                    shot = UIGraphicsImageRenderer(size: .init(width: 1, height: 1))
                        .image { _ in }
                }
                startDraft()
                // -describe-filled: the same page filled in, to look at.
                if ProcessInfo.processInfo.arguments.contains("-describe-filled"), let d = sightings.all.first(where: { $0.draft == true }) {
                    sightings.update(d.id, name: "The Beech behind the Station", species: "European Beech (Fagus sylvatica)", age: "150 years", girthCm: 420,
                                     note: "My grandfather carved his initials here in 1951. You can still find them on the north side.")
                    if let img = UIImage(contentsOfFile: ProcessInfo.processInfo.arguments.first { $0.hasPrefix("-describe-extra=") }.map { String($0.dropFirst(16)) } ?? "") {
                        sightings.addExtra(d.id, image: img, month: 11)
                    }
                }
                return
            }
            if Launch.collectIdentify {
                // A one-pixel stand-in for the photograph, because every
                // action on this screen needs one and a simulator has no
                // camera. Nothing draws it: the screen shows the candidates.
                at = origin
                shot = ProcessInfo.processInfo.arguments.first(where: { $0.hasPrefix("-describe-photo=") })
                    .flatMap { UIImage(contentsOfFile: String($0.dropFirst(16))) }
                    ?? UIGraphicsImageRenderer(size: .init(width: 1, height: 1)).image { _ in }
                stage = .identify
                return
            }
            guard Launch.collectPlace else { return }
            // This step is where a library photo without a place leads.
            fromLibrary = true
            placing = .init(latitude: origin.lat, longitude: origin.lng)
            stage = .place
        }
    }

    /// Whether there is anything here that closing would throw away.
    ///
    /// The photograph is the whole of it. Everything else on these screens is a
    /// choice that can be made again in seconds; a photograph was taken while
    /// somebody stood under a tree, and on the camera path it may exist nowhere
    /// else: the copy in Photos is only made where add permission was given.
    private var hasWork: Bool {
        if case .intro = stage { return false }
        if case .ticked = stage { return false }
        if case .unsure = stage { return false }
        return shot != nil
    }

    /// The steps drawn as the one sheet: one answer or one question each.
    private var fits: Bool {
        switch stage {
        case .ticked, .unsure, .compare: true
        default: false
        }
    }

    private var fittedDetent: PresentationDetent {
        .height(fitHeight - (BrandSheetFit.floating ? BrandSheetFit.bottomInset : 0))
    }

    private func closeTapped() {
        if hasWork { confirmingDiscard = true } else { dismiss() }
    }

    /// The circle stays 30 points; the finger gets 44.
    private var closeButton: some View {
            Button { closeTapped() } label: {
                Image(systemName: "xmark")
                    .font(.system(size: 13, weight: .semibold))
                    .foregroundStyle(Brand.inkSoft)
                    .frame(width: 30, height: 30)
                    .background(Brand.surfaceMuted, in: .circle)
                    // The circle stays 30 points; the finger gets 44.
                    .frame(width: 44, height: 44)
                    .contentShape(.rect)
            }
            .accessibilityLabel("Close")
            .accessibilityIdentifier("spot-close")
    }

    // MARK: - The one decision

    /// What a fresh photograph earns: a coordinate we may stand behind, or the
    /// pin-dragging stage.
    enum Route: Equatable {
        case settle(Fix)
        /// We cannot honestly say where this was taken, so we ask.
        case askForThePin
    }

    /// WHERE A PHOTOGRAPH GOES, as a decision rather than as a branch buried in
    /// a SwiftUI view.
    ///
    /// It is pulled out here for the reason CLAUDE.md records about the camera:
    /// when a check cannot run on the machine that tests it, make the DECISION
    /// testable instead of the situation. A simulator cannot deny a real GPS
    /// fix in the middle of a camera flow, which is why the bug below reached a
    /// phone; this function can be asked all four questions anywhere.
    ///
    /// The bug it exists to keep out (found on-device by Hidde, 2026-09-03,
    /// fixed in c4598e78): with location off or refused, `origin` quietly falls
    /// back to the last fix this phone ever had, or to Dam square
    /// (LocationOff.swift), and the camera path recorded that as `.device`,
    /// "GPS, standing at the tree". A confident lie is worse than the honest
    /// gap the library path already has for the same case, and CLAUDE.md calls
    /// a fabricated location the one error a reader cannot forgive, because
    /// they are already standing in the wrong place before any correction
    /// reaches them.
    static func route(cameraShot: Bool,
                      locationKnown: Bool,
                      photoHasCoordinate: Bool) -> Route {
        if cameraShot {
            // Standing there IS the fix, but only when the phone actually has
            // one. Never .device on a fallback.
            return locationKnown ? .settle(.device) : .askForThePin
        }
        // The camera roll. The file's own coordinate beats ours, because it
        // records where the picture was taken rather than where the phone is
        // now; without one we ask, whatever location says.
        return photoHasCoordinate ? .settle(.photo) : .askForThePin
    }

    /// THE CAMERA PATH. You are standing there, so the device fix is the
    /// answer and there is nothing to ask, unless the phone cannot tell us
    /// where that is. See `route(cameraShot:locationKnown:photoHasCoordinate:)`.
    private func resolve(_ image: UIImage?) {
        guard let image else { return }
        taken = nil
        fromLibrary = false
        switch Self.route(cameraShot: true,
                          locationKnown: location.exact,
                          photoHasCoordinate: false) {
        case .settle(let fix):
            settle(image, at: origin, fix: fix)
        case .askForThePin:
            if let t = known {
                settle(image, at: (t.lat, t.lng), fix: .placed)
                return
            }
            shot = image
            placing = .init(latitude: (droppedAt ?? origin).lat, longitude: (droppedAt ?? origin).lng)
            placeMoved = false
            withAnimation(.snappy) { stage = .place }
        }
    }

    /// THE CAMERA ROLL PATH. The photograph usually knows where it was taken;
    /// when it does not we ask, and asking is a map rather than a text box.
    private func picked(_ p: LibraryPicker.Picked?) {
        guard let p else { return }
        shot = p.image
        extras = p.extras
        extraMonths = p.extraMonths
        taken = p.taken
        fromLibrary = true
        // From the tree's own page a missing coordinate is no reason to ask
        // where it stands: the person told us which tree it is.
        if p.place == nil, let t = known {
            settle(p.image, at: (t.lat, t.lng), fix: .placed)
            return
        }
        let route = Self.route(cameraShot: false,
                               locationKnown: location.known,
                               photoHasCoordinate: p.place != nil)
        // The binding rather than a force unwrap: `route` only says settle when
        // there IS a coordinate, and a crash is a poor way to find out that
        // stopped being true.
        if case .settle(let fix) = route, let c = p.place {
            settle(p.image, at: (c.latitude, c.longitude), fix: fix)
        } else {
            placing = .init(latitude: (droppedAt ?? origin).lat, longitude: (droppedAt ?? origin).lng)
            placeMoved = false
            withAnimation(.snappy) { stage = .place }
        }
    }

    /// Photograph first, ask afterwards, and only ask when we genuinely cannot
    /// tell. What counts as "cannot tell" depends on where the coordinate came
    /// from, which is the correction of 2026-08-28.
    private func settle(_ image: UIImage, at here: (lat: Double, lng: Double), fix source: Fix) {
        shot = image
        at = here
        fix = source
        // ALWAYS ASK WHICH ONE when any of ours stands near (Hidde,
        // 2026-10-14: "more often than not when in a park multiple trees are
        // 80m distance, so is it safer to just show the other screen first
        // where people can pick?"). confident() used to tick the nearest off
        // in silence. The list costs one tap, puts the nearest first, and
        // keeps "None of these" in reach, so an unmapped tree photographed
        // beside one of ours becomes a new tree instead of a wrong tick.
        // iNaturalist suggests and you confirm; Google Maps asks which place.
        // Only a tree you came from (`known`, the tree page) is claimed directly.
        pinReported = false
        query = ""
        if let t = known {
            claim(t, image: image, at: here)
        } else if Self.nearby(origin: here, trees: catalogue.trees).isEmpty
                    && Self.closest(origin: here, trees: catalogue.trees).isEmpty
                    && Self.yoursNear(origin: here, yours: sightings.yoursOnly).isEmpty {
            startDraft()
        } else {
            withAnimation(.snappy) { stage = .identify }
        }
    }

    /// WHY A PHOTOGRAPH FROM THE CAMERA ROLL IS NEVER CLAIMED WITHOUT ASKING.
    ///
    /// Hidde, within an hour of the camera roll shipping: "ik uploade een foto
    /// die niet die boom was maar wel daar in de buurt stond, hoe werkt dat dan
    /// want dit klopt niet." The app had told him he found the American Oak of
    /// the Pekingtuin, and he had photographed something else standing near it.
    ///
    /// The confident() rule is sound and it is about STANDING THERE: an 80
    /// metre nearest match with the runner-up twice as far is a safe guess when
    /// somebody has just pointed a camera at the thing in front of them. Every
    /// word of that reasoning fails for a picture off the roll. The coordinate
    /// says where the PHOTOGRAPHER stood, which can be a street away from the
    /// subject, and nothing at all says the subject is a tree, let alone one of
    /// ours. It could be a dog in that park.
    ///
    /// Convention, and both references agree: iNaturalist SUGGESTS an
    /// identification on an uploaded photograph and has you confirm it, and
    /// Google Maps asks which place a photograph belongs to. Neither asserts on
    /// your behalf. So the list is shown, "None of these" is always on it, and
    /// the tick is yours to give.
    ///
    /// It also protects the thing the photograph was for. A collection you can
    /// fake is worth nothing, and it is no better when the app fakes it for
    /// you.
    static func mayClaimWithoutAsking(_ source: Fix) -> Bool { source == .device }

    /// The camera button, which no longer decides in silence.
    ///
    /// Refused raises the explanation; anything else presents the picker, and
    /// notDetermined is deliberately in that second group because presenting is
    /// what triggers the system prompt, and that prompt is the right place to
    /// ask somebody who has just tapped photograph a tree.
    /// A candidate in the "which of these is it" list. Pure, because the state
    /// that matters (no photo coordinate AND no fix) cannot be produced on a
    /// simulator, which always has one or the other.
    static func candidateLabel(species: String, metres: Int?, direction: String = "") -> String {
        guard let metres else { return species }
        // The direction is what turns a distance into an instruction. "40 m"
        // between two limes tells you nothing you did not already know; "40 m
        // north-east" tells you which one to walk to.
        let d = direction.isEmpty ? "" : " \(direction)"
        return "\(species) · \(distance(metres))\(d)"
    }

    /// Metres up to a kilometre, then kilometres with one decimal: "1672 m"
    /// is a number to read, "1.7 km" is a distance. The far list below is the
    /// first place a candidate can be more than 400 m away.
    static func distance(_ metres: Int) -> String {
        metres < 1000 ? String(localized: "\(metres) m") : String(localized: "\((Double(metres) / 1000).formatted(.number.precision(.fractionLength(1)))) km")
    }

    /// Eight compass points, in words.
    ///
    /// Convention: AllTrails, Google Maps and Komoot all print a compass WORD
    /// rather than a bearing in degrees, and eight points rather than sixteen.
    /// Somebody standing between two trees can act on "north-east" and cannot
    /// act on "north-north-east" or on 37 degrees.
    ///
    /// Empty when the two points are the same, which is what a hand-placed pin
    /// dropped exactly on a tree gives.
    static func compass(from a: (lat: Double, lng: Double),
                        to b: (lat: Double, lng: Double)) -> String {
        let dLat = b.lat - a.lat
        let dLng = (b.lng - a.lng) * cos((a.lat + b.lat) / 2 * .pi / 180)
        if abs(dLat) < 1e-7 && abs(dLng) < 1e-7 { return "" }
        let deg = (atan2(dLng, dLat) * 180 / .pi + 360)
            .truncatingRemainder(dividingBy: 360)
        let points = [String(localized: "north", comment: "compass direction"), String(localized: "north-east", comment: "compass direction"),
                      String(localized: "east", comment: "compass direction"), String(localized: "south-east", comment: "compass direction"),
                      String(localized: "south", comment: "compass direction"), String(localized: "south-west", comment: "compass direction"),
                      String(localized: "west", comment: "compass direction"), String(localized: "north-west", comment: "compass direction")]
        return points[Int((deg + 22.5) / 45) % 8]
    }

    /// Why we are asking where the tree stands. Pure, so both branches are
    /// testable on a machine with no photo library to refuse.
    static func placeReason(libraryRefused: Bool) -> String {
        libraryRefused
            ? String(localized: "We cannot read where your photograph was taken, so search for a place or address, then drag the map until the pin sits on the tree. If you allow access to your photos, we can place it for you.")
            : String(localized: "Your photograph does not say where it was taken, so search for a place or address, then drag the map until the pin sits on the tree.")
    }

    private func openCamera(forSign: Bool = false, placeMyself: Bool = false) {
        // Sign in before the camera, never after the photograph (Hidde,
        // 2026-10-12). ContentView already asks before this sheet opens; this
        // catches a session that ended while it was up.
        guard account.isSignedIn else { signingIn = true; return }
        self.forSign = forSign
        // Adding a tree is the moment the app needs to know where you stand,
        // so this is where it asks (iNaturalist and Seek ask at the first
        // observation, not at launch). The fix arrives while the camera is
        // open; if it does not, `route` asks for the pin instead of guessing.
        if !location.known && !location.denied { location.ask() }
        awaitingLocation = false
        if CameraPicker.isRefused {
            refused = .camera
        } else if !placeMyself, Permission.treePlaceStep(denied: location.denied,
                                                         placeKnown: forSign || known != nil || droppedAt != nil) {
            refused = .treePlace
        } else {
            camera = true
        }
    }

    private func openLibrary(forSign: Bool = false) {
        guard account.isSignedIn else { signingIn = true; return }
        self.forSign = forSign
        // No permission is asked: the picker needs none (LibraryPicker.swift).
        library = true
    }

    private func claim(_ t: Tree, image: UIImage, at here: (lat: Double, lng: Double)) {
        let isNewTick = !saved.isVisited(t.id)
        if isNewTick { saved.toggleVisited(t.id) }
        newFind = isNewTick
        // WHERE THE PHONE STOOD, NOT WHERE WE THINK THE TREE IS (2026-09-12).
        // This used to store t.lat/t.lng, so every sighting of one of our
        // trees came back reading zero metres from our own pin: an echo of a
        // number we already had, dressed as a measurement. Hidde: "sla op waar
        // mensen stonden."
        //
        // It costs nothing and it answers two questions nothing else can. A
        // photograph that turns out to be the wrong trunk can be placed at
        // all, which is exactly what happened at the Omiya gate in Kyoto,
        // where the picture was of a muku beside the Sudajii and no fix
        // existed to say where it was taken. And a coordinate from somebody
        // standing at the tree may correct a pin of ours that already admits
        // it is approximate (CLAUDE.md, 2026-09-08), which our pin can never
        // do for itself.
        //
        // The tree is not lost by this: treeId carries the link. Nothing plots
        // these on a map either, since only sightings WITHOUT a tree id are
        // drawn (Collect.swift, `yoursOnly`).
        let rec = sightings.record(treeId: t.id, name: t.name, lat: here.lat, lng: here.lng,
                                   image: image, date: dated.date, extras: extras,
                                   extraMonths: extraMonths, dateBasis: dated.basis,
                                   photoFrom: photoFrom, fixNote: fix.note)
        claimedId = rec.id
        sentPhotos = [image] + extras
        extras = []
        extraMonths = []
        withAnimation(.snappy) { stage = .ticked(t.id) }
        // "You found \(t.name)" below is the payoff moment; see
        // ReviewPrompt.swift and CONVENTIONS.md for why the native ask may
        // fall here. A tree ticked off is a tree seen, and the strongest
        // kind, so it counts toward the same three. The delay lets the
        // payoff card actually land before the system prompt can cover it:
        // asking AT the moment of success, rather than simultaneously with
        // the animation that reveals it, per Apple's own guidance.
        if isNewTick {
            reviewPrompt.saw(t.id)
            Task {
                try? await Task.sleep(for: .seconds(2))
                reviewPrompt.consider()
            }
        }
    }

    /// A far pick is a pin correction as well as a find, sent through the same
    /// channel PlacePin uses (kind `correction`, the coordinate in
    /// `location_hint`), so a run moves the pin at rung 1 or writes down why
    /// not. The sighting alone would not do it: `move_pin()` only moves a pin
    /// by up to 300 m on its own. Fire and forget: the find does not wait on it.
    private func reportPin(_ t: Tree, at here: (lat: Double, lng: Double)) {
        pinReported = true
        let metres = Int(Geo.km(here, (t.lat, t.lng)) * 1000)
        var d = Submission.Draft()
        d.kind = .correction
        d.city = t.city
        d.tree = t.name
        d.locationHint = String(format: "%.6f, %.6f (%@)", here.lat, here.lng, fix.note)
        d.why = "Collected with a photograph \(metres) m from the published position, "
              + "picked from the closest trees because none of ours was pinned within 400 m. "
              + "Our pin was \(t.precision == .confirmed ? "marked confirmed" : "marked approximate")."
        let page = t.url
        Task { _ = await Submission.send(d, from: page, token: await account.freshToken()) }
    }

    /// Where the place step's map opens (PinStart): the street where you are,
    /// or with no fix your country, worked out once per catalogue and country.
    private static var openingCache: (key: String, value: (lat: Double, lng: Double, metres: Double))?
    static func opening(origin: (lat: Double, lng: Double), catalogue: Catalogue, codes: [String?],
                        elsewhere: Bool = false)
        -> (lat: Double, lng: Double, metres: Double) {
        guard PinStart.isGuess(origin.lat, origin.lng) else { 
            return (origin.lat, origin.lng, elsewhere ? PinStart.regionMetres : PinStart.streetMetres)
        }
        let key = "\(catalogue.version)|\(codes.map { $0 ?? "-" }.joined(separator: ","))"
        if let c = openingCache, c.key == key { return c.value }
        let value = PinStart.opening(lat: origin.lat, lng: origin.lng, known: false, codes: codes,
                                     trees: catalogue.trees.map { ($0.lat, $0.lng, $0.country) })
        openingCache = (key, value)
        return value
    }

    // MARK: - The photograph does not say where it was taken

    /// Not a failure and not an error state. Most photographs that reach a
    /// phone through a messenger have had their location stripped on the way,
    /// and a screenshot never had one. iNaturalist keeps such an observation
    /// and simply asks; the only thing that changes is that we had to ask.
    ///
    /// A map rather than a text box, for the reason PlacePin is a map: a
    /// position described in words is a coordinate laundered through two
    /// translations, ours and theirs.
    private var placeState: some View {
        VStack(alignment: .leading, spacing: 0) {
            stepTitle(String(localized: "Where does it stand?"))
            VStack(alignment: .leading, spacing: 6) {
                // TWO DIFFERENT REASONS, and they must not share a sentence.
                // A screenshot genuinely carries no location; a refused library
                // means we were not allowed to read the one it has. The second
                // person can act on that and the first cannot, so telling them
                // both the same thing wastes the only fixable case.
                Text(Self.placeReason(libraryRefused:
                        PHPhotoLibrary.authorizationStatus(for: .readWrite) == .denied
                        || PHPhotoLibrary.authorizationStatus(for: .readWrite) == .restricted))
                    .font(.subheadline).foregroundStyle(Brand.inkSoft)
                    .fixedSize(horizontal: false, vertical: true)
            }
            .padding(.horizontal, 20)
            .padding(.bottom, 12)

            ZStack(alignment: .bottom) {
                // The start as it stands (the Dam-square guess when the phone had
                // no fix): a guess opens on the country, anything else on its street.
                let open = Self.opening(origin: (placing?.latitude ?? origin.lat, placing?.longitude ?? origin.lng),
                                        catalogue: catalogue,
                                        codes: [profiles.myCountry, Locale.current.region?.identifier],
                                        elsewhere: fromLibrary && droppedAt == nil)
                PinPicker(start: .init(latitude: open.lat, longitude: open.lng),
                          trees: Self.nearby(origin: (placing?.latitude ?? origin.lat,
                                                      placing?.longitude ?? origin.lng),
                                             trees: catalogue.trees),
                          spanMeters: open.metres,
                          coordinate: Binding(get: { placing ?? .init(latitude: open.lat,
                                                                     longitude: open.lng) },
                                              set: { placing = $0 }),
                          wide: $placeWide, zoomIn: placeZoomIn, isTyping: $placeTyping,
                          onPersonMoved: { placeMoved = true })

                let ready = placeWide || PinStart.mayPlace(dropped: droppedAt != nil, moved: placeMoved)
                if !placeTyping { Button {
                    if placeWide { placeZoomIn += 1; return }
                    guard let c = placing, let image = shot else { return }
                    settle(image, at: (c.latitude, c.longitude), fix: .placed)
                } label: {
                    Text(placeWide ? "Zoom in to the tree" : ready ? "The tree is here" : "Move the map to the tree")
                        .font(.brand(16, .bold))
                        .frame(maxWidth: .infinity).frame(height: 48)
                        .background(ready ? Brand.moss : Brand.surfaceMuted, in: .capsule)
                        .foregroundStyle(ready ? Brand.onMoss : Brand.inkSoft)
                }
                .buttonStyle(FullInk())
                .disabled(!ready)
                .padding(.horizontal, 20)
                .padding(.bottom, 20)
                .accessibilityIdentifier("collect-place-confirm") }
            }
        }
        // A container, so the button and the cross keep their own names.
        .accessibilityElement(children: .contain)
        .accessibilityIdentifier("collect-place")
    }

    // MARK: - Which one is it

    /// Not an error state and not a fallback. Two trees ten metres apart is
    /// the ordinary case in a park, and being asked which one you are looking
    /// at is also the moment we learn something we could not know.
    /// What the screen asks, by distance (CONVENTIONS.md "Which one is it: the
    /// distance decides what leads", 2026-12-01): within 80 m of one of ours
    /// the list leads, further it is probably a new tree.
    private var leads: Bool {
        let near = nothingNear ? [] : shortlist
        return Self.listLeads(origin: at ?? origin, near: near.map { ($0.lat, $0.lng) })
    }

    /// The line under the photo, in his words (drafts/design-2026-12-01-which-tree).
    private var identifyIntro: String? {
        let here = at ?? origin
        if yoursLead {
            return String(localized: "You added a tree right here before. If this is the same one, your photo goes with it.")
        }
        let near = nothingNear ? [] : shortlist
        let d = Self.distance(Self.withinMetres(origin: here, near: near.map { ($0.lat, $0.lng) }))
        if leads && near.count == 1 {
            return String(localized: "One of our trees stands within \(d).")
        }
        if leads {
            let words = [String(localized: "Two"), String(localized: "Three"),
                         String(localized: "Four"), String(localized: "Five")]
            let n = words[min(max(near.count - 2, 0), 3)]
            return String(localized: "\(n) of our trees stand within \(d).")
        }
        let nearest = catalogue.trees
            .map { Geo.km(here, ($0.lat, $0.lng)) }
            .filter { $0 <= 3 }
            .min()
        return nearest.map {
            String(localized: "We don't have a tree here yet. Our nearest one is \(Self.distance(Int($0 * 1000))) away.")
        }
    }

    /// THE CLOSE BUTTON ON THE TITLE'S LINE (Hidde, 2026-12-01: the close
    /// "niet helemaal lekker in die overlay"), as Apple's and Google's map
    /// sheets carry it.
    /// OUR TREES FURTHER THAN 80 M WAIT BEHIND ONE GREY LINE (Hidde, 2026-12-23:
    /// three of ours under a photograph drew the tap, and one tap picked one).
    @State private var showOurs = ProcessInfo.processInfo.arguments.contains("-show-ours")
    @FocusState private var searchFocused: Bool
    /// The search is open: Back stands where the magnifying glass was, as in the
    /// map's own bar, and leads to where you came from (Hidde, 2026-12-30: "im
    /// not able to go back to adding a new tree").
    private var searching: Bool {
        searchFocused || !query.isEmpty || (!leads && showOurs)
    }
    private func leaveSearch() {
        searchFocused = false
        withAnimation(.snappy) { query = ""; showOurs = false }
    }
    /// A tree of yours right here is the question, also when one of ours stands further
    /// on: "We don't have a tree here yet" stood above it (2026-12-30).
    private var yoursLead: Bool { !leads && !ownNear.isEmpty }
    private var nearCount: Int { (leads ? shortlist.count : 0) + ownNear.count }
    /// The green button answers the title: it is a new one, not one of ours.
    /// "Add new tree" (Hidde, 2026-12-30: "Yes, add this tree" was "vaag", and
    /// while searching it read as the tree you had just looked up).
    private var footLabel: String {
        guard leads || yoursLead else { return String(localized: "Add new tree") }
        return nearCount == 1 ? String(localized: "No, it's a new tree") : String(localized: "None of these, it's a new tree")
    }
    private var identifyTitle: some View {
        stepTitle(leads || yoursLead
                  ? (nearCount == 1 ? String(localized: "Is it this one?") : String(localized: "Is it one of these?"))
                  : String(localized: "A new tree?"))
    }

    /// The title and the cross on one line, the same on every full-height step.
    private func stepTitle(_ text: String) -> some View {
        HStack(alignment: .center) {
            Text(text)
                .font(.brand(26, .heavy)).foregroundStyle(Brand.ink)
                .fixedSize(horizontal: false, vertical: true)
                .accessibilityAddTraits(.isHeader)
            Spacer(minLength: 8)
            closeButton
        }
        .padding(.leading, 20).padding(.trailing, 10).padding(.top, 18)
    }

    /// WHICH ONE IS IT, REDESIGNED (Hidde, 2026-12-01; Android build 10 first,
    /// CollectSheet.kt IdentifyStep). Your own photograph as a wide strip with
    /// its own label, never a tile like the trees, so it is something to compare
    /// with and not a fourth choice (it matters most for a photo from your
    /// library, taken days before); the line by distance; the search always; and
    /// under it the trees. Two trees ten metres apart is the ordinary case in a
    /// park, and being asked which one is the moment we learn something.
    private var identifyState: some View {
        Group {
            // Not the test hook's one-pixel stand-in (Android: size > 1).
            if let shot, shot.size.width > 1 {
                Color.clear
                    .frame(height: leads || searching ? 128 : 300)
                    .frame(maxWidth: .infinity)
                    .overlay { Image(uiImage: shot).resizable().aspectRatio(contentMode: .fill) }
                    .clipShape(.rect(cornerRadius: 16))
                    .overlay(alignment: .bottomLeading) {
                        HStack(spacing: 4) {
                            Image(systemName: "camera.fill").font(.system(size: 12))
                            Text("Your photo").font(.system(size: 12, weight: .semibold))
                        }
                        .foregroundStyle(Brand.moss)
                        .padding(.horizontal, 9).padding(.vertical, 5)
                        .background(Brand.surface, in: .capsule)
                        .padding(10)
                    }
                    .accessibilityElement(children: .combine)
                    .accessibilityIdentifier("collect-your-photo")
            }
            if let identifyIntro {
                Text(identifyIntro)
                    .font(.system(size: 15)).foregroundStyle(Brand.inkSoft)
                    .fixedSize(horizontal: false, vertical: true)
            }
            ForEach(Array(ownNear.enumerated()), id: \.element.id) { i, s in
                Button { addToYours(s) } label: { ownRow(s) }
                    .buttonStyle(.plain)
                    .accessibilityIdentifier("collect-yours-\(i)")
            }
            if !leads, !showOurs {
                Button { withAnimation(.snappy) { showOurs = true } } label: {
                    HStack(spacing: 12) {
                        Text("Or is it one of ours?")
                            .font(.system(size: 16)).foregroundStyle(Brand.inkSoft)
                        Spacer(minLength: 0)
                        Image(systemName: "chevron.down")
                            .font(.system(size: 13, weight: .semibold))
                            .foregroundStyle(Brand.inkSoft.opacity(0.7))
                    }
                    .frame(minHeight: 52)
                    .overlay(alignment: .top) { Brand.hairline.frame(height: 1) }
                    .overlay(alignment: .bottom) { Brand.hairline.frame(height: 1) }
                    .contentShape(.rect)
                }
                .buttonStyle(.plain)
                .accessibilityIdentifier("collect-one-of-ours")
            } else {
            searchField
            if !leads && !candidates.isEmpty && query.trimmingCharacters(in: .whitespaces).isEmpty {
                Text("Or is it one of ours?")
                    .font(.system(size: 13, weight: .semibold)).foregroundStyle(Brand.inkSoft)
                    .padding(.top, 4)
            }
            ForEach(Array(candidates.enumerated()), id: \.element.id) { i, t in
                // ONE ROW, ONE BUTTON: a tap compares, it never picks (Hidde,
                // 2026-12-23). The info disc beside it did the same thing and is a
                // chevron now (2026-12-30, "erg slordig").
                Button { withAnimation(.snappy) { stage = .compare(t.id) } } label: { row(t) }
                    .buttonStyle(.plain)
                    .accessibilityIdentifier("collect-candidate-\(i)")
            }
            }
        }
    }

    /// THE FOOT, always in reach: one green "Add new tree" (his call: green in
    /// both states), and the quiet "I'm not sure which" while one of ours stands
    /// close enough to be unsure between.
    private var identifyFoot: some View {
        VStack(spacing: 4) {
            Divider()
            Button { startDraft() } label: {
                Text(footLabel)
            }
            .buttonStyle(SheetButtonStyle(kind: .primary))
            .accessibilityIdentifier("collect-none-of-these")
            .padding(.horizontal, 20).padding(.top, 10)
            if leads {
                Button("I'm not sure which") { notSure() }
                    .buttonStyle(SheetButtonStyle(kind: .quiet))
                    .accessibilityIdentifier("collect-not-sure")
                    .padding(.horizontal, 20)
            }
        }
        .padding(.bottom, 8)
        .background(Brand.ground)
    }

    /// The far list's search: live results under the field, a tap goes to the
    /// tree (CONVENTIONS.md, "Search"). Same surface as the rows.
    @ViewBuilder private var searchField: some View {
        HStack(spacing: 8) {
            if searching {
                Button { leaveSearch() } label: {
                    Image(systemName: "arrow.left")
                        .font(.system(size: 17, weight: .semibold)).foregroundStyle(Brand.ink)
                        .frame(width: 22, height: 44)
                        .contentShape(Rectangle().inset(by: -12))
                }
                .buttonStyle(.plain)
                .accessibilityLabel("Back")
                .accessibilityIdentifier("collect-search-back")
            } else {
                Image(systemName: "magnifyingglass").foregroundStyle(Brand.inkSoft).frame(width: 22)
            }
            TextField("Search our trees by name", text: $query)
                .focused($searchFocused)
                .font(.system(size: 16))
                .foregroundStyle(Brand.ink)
                .autocorrectionDisabled()
                .submitLabel(.search)
                .accessibilityIdentifier("collect-search")
        }
        .padding(.horizontal, 12)
        .frame(minHeight: 44)
        // Muted, like the map's own search pill: on white, Brand.surface
        // leaves a field that does not look like one (seen in the sweep).
        .background(Brand.surfaceMuted, in: .rect(cornerRadius: 14))
        if candidates.isEmpty && query.trimmingCharacters(in: .whitespaces).count >= 2 {
            Text("None of our trees is called that.")
                .font(.footnote).foregroundStyle(Brand.inkSoft)
        }
    }

    /// The third answer, and the one the sheet was missing (Hidde, 2026-09-07,
    /// testing in Nara: "its hard to see which tree is what, we need a im not
    /// sure button when chosing").
    ///
    /// Without it the two ways out are both wrong. Picking one is a guess that
    /// puts somebody's photograph on the wrong trunk, which is the error this
    /// project treats as unforgivable everywhere else. "None of these" is
    /// worse: it files a tree we already map as a new one, so a duplicate
    /// enters the database on the strength of somebody being unsure.
    ///
    /// So this claims no tree and ticks nothing off. It keeps the photograph,
    /// sends it with the shortlist we showed, and says who is going to do the
    /// work. Being unsure is a normal state here, not a failure: two limes ten
    /// metres apart is the ordinary case, and the person standing in front of
    /// them is telling us something true.
    private func notSure() {
        guard account.isSignedIn else {
            nudge.require(.general)
            return
        }
        // GOES ON (Hidde, 2026-12-01: "dan moet je gewoon doorgaan met de flow,
        // net zoals bij de rest"): to the page a new tree opens on, the
        // shortlist on top and Send (EditTree's unsure stand,
        // `sendUnsure`, which files the "could not tell which tree" report the
        // web's worth-it chip also files). Still no tick and no new tree; the
        // shortlist is the trees near you, whatever was typed into the search.
        let here = at ?? origin
        let picks = shortlist
        let s = sightings.record(treeId: nil,
                                 name: picks.first?.name ?? String(localized: "A tree I could not place"),
                                 lat: here.lat, lng: here.lng, image: shot,
                                 date: dated.date,
                                 unsureOf: picks.map(\.id),
                                 draft: true, extras: extras,
                                 extraMonths: extraMonths, dateBasis: dated.basis,
                                 photoFrom: photoFrom, fixNote: fix.note)
        extras = []
        extraMonths = []
        shot = nil
        dismiss()
        navigator.adding = s.id
    }

    /// Same shape as the other two payoffs, and deliberately not a checkmark:
    /// nothing has been ticked off, because nobody has said which tree it was.
    private var unsureState: some View {
        VStack(spacing: 0) {
            SheetIconTile(symbol: "paperplane.fill").padding(.bottom, 16)
            sheetTitle(String(localized: "Thank you, that helps"))
            sheetMessage(String(localized: "We will work out which tree it is from your photograph, and your log will show it once we know."))
            Button("Done") { dismiss() }
                .buttonStyle(SheetButtonStyle(kind: .primary))
                .accessibilityIdentifier("collect-unsure-done")
                .padding(.top, 22)
            sheetFootnote(String(localized: "Trees standing close together catch us out too, so just say if you are not sure."))
        }
    }

    /// The one sheet's title, message and footnote, for the steps drawn like
    /// it. The same sizes as Kit/BrandSheet.swift.
    private func sheetTitle(_ text: String) -> some View {
        Text(text)
            .font(.brand(26, .bold, relativeTo: .title2))
            .foregroundStyle(Brand.ink)
            .multilineTextAlignment(.center)
            .fixedSize(horizontal: false, vertical: true)
            .padding(.horizontal, 18)
            .accessibilityAddTraits(.isHeader)
    }

    private func sheetMessage(_ text: String) -> some View {
        Text(text)
            .font(.system(size: 15))
            .foregroundStyle(Brand.inkSoft)
            .multilineTextAlignment(.center)
            .fixedSize(horizontal: false, vertical: true)
            .padding(.top, 8)
    }

    private func sheetFootnote(_ text: String) -> some View {
        Text(text)
            .font(.footnote)
            .foregroundStyle(Brand.inkSoft)
            .multilineTextAlignment(.center)
            .fixedSize(horizontal: false, vertical: true)
            .padding(.top, 14)
    }

    // MARK: - Is this the one

    /// Everything we hold that could settle it, on one screen, and an honest
    /// line when we hold nothing.
    ///
    /// The three things that can answer "which of these is it" are a
    /// photograph of the tree, a sentence saying what tells it from its
    /// neighbours, and a pin exact enough to walk to. 551 of our trees carry
    /// none of the three, and this screen is where that costs somebody
    /// something, so it says so in plain words rather than showing an empty
    /// space. Hidde's rule, same day: without one of the three it should not
    /// be offered as a thing you can confirm.
    private func compareState(_ t: Tree) -> some View {
        VStack(spacing: 0) {
            sheetTitle(t.shownName)
            sheetMessage(Self.candidateLabel(species: t.shownCommonName,
                                             metres: (at != nil || location.known)
                                                 ? Int(Geo.km(at ?? origin, (t.lat, t.lng)) * 1000)
                                                 : nil,
                                             direction: (at != nil || location.known)
                                                 ? Self.compass(from: at ?? origin, to: (t.lat, t.lng))
                                                 : ""))

            // A photograph of OUR tree, as large as the sheet allows, because
            // comparing two pictures is the one check anybody can do standing
            // up. Merlin shows its example photographs at exactly this moment.
            if let p = t.photo, let url = p.full ?? p.card {
                TreePhoto(url: url) { Brand.surfaceMuted }
                    .frame(maxWidth: .infinity)
                    .frame(height: 220)
                    .clipShape(.rect(cornerRadius: 14))
                    .padding(.top, 18)
            }

            if !t.howToRecognise.isEmpty {
                VStack(alignment: .leading, spacing: 4) {
                    Text("How do I find it?")
                        .font(.brand(13, .bold)).foregroundStyle(Brand.inkSoft)
                    Text(t.howToRecognise)
                        .font(.system(size: 15)).foregroundStyle(Brand.ink)
                        .fixedSize(horizontal: false, vertical: true)
                }
                .frame(maxWidth: .infinity, alignment: .leading)
                .padding(.top, 18)
            }

            if isFar(t) {
                // The second look the far list promised: it costs one tap and
                // stops a photograph landing on a tree two kilometres away
                // because the name was close.
                sheetFootnote(String(localized: "Our pin is \(Self.distance(Int(Geo.km(at ?? origin, (t.lat, t.lng)) * 1000))) from where you took this photo. If it is this tree, your photo shows us where it really stands."))
            }

            Button("This is the one") {
                guard let shot, let at else { return }
                if isFar(t) { reportPin(t, at: at) }
                claim(t, image: shot, at: at)
            }
            .buttonStyle(SheetButtonStyle(kind: .primary))
            .accessibilityIdentifier("collect-this-is-the-one")
            .padding(.top, 22)

            Button("Back to the list") {
                withAnimation(.snappy) { stage = .identify }
            }
            .buttonStyle(SheetButtonStyle(kind: .quiet))
            .accessibilityIdentifier("collect-back-to-list")
            .padding(.top, 12)

            if t.precision == .approximate {
                // The honest empty state, and the reason the 551 matter.
                sheetFootnote(t.photo == nil && t.howToRecognise.isEmpty
                    ? String(localized: "We have no photograph or description of this one and only a rough pin, so we cannot help you be sure.")
                    : String(localized: "Our pin for this one is rough: it marks the place, not the trunk."))
            }
        }
    }

    /// A tree you added, in the same card as ours: your photograph, its name,
    /// and how far it is.
    private func ownRow(_ s: Sightings.Sighting) -> some View {
        HStack(alignment: .top, spacing: 12) {
            Group {
                if let img = sightings.thumbnail(s, maxPixel: 168) {
                    Image(uiImage: img).resizable().scaledToFill()
                } else {
                    Brand.surfaceMuted
                }
            }
            .frame(width: 56, height: 56)
            .clipShape(.rect(cornerRadius: 11))
            VStack(alignment: .leading, spacing: 3) {
                Text(s.name)
                    .font(.brand(16, .bold))
                    .foregroundStyle(Brand.ink)
                    .multilineTextAlignment(.leading)
                Text(String(localized: "Your tree · \(Self.distance(Int(Geo.km(at ?? origin, (s.lat, s.lng)) * 1000)))"))
                    .font(.footnote)
                    .foregroundStyle(Brand.inkSoft)
            }
            Spacer(minLength: 0)
            Image(systemName: "chevron.right")
                .font(.system(size: 14, weight: .semibold)).foregroundStyle(Brand.moss)
                .frame(height: 56)
        }
        .contentShape(.rect)
    }

    /// The photograph joins the tree you already added, and its page opens.
    private func addToYours(_ s: Sightings.Sighting) {
        // Each with its month: the shot's own when the date is the photo's,
        // then the extras' (2026-11-20).
        let shotMonth = dated.basis == Sightings.photoDate ? Sightings.month(of: dated.date) : nil
        let added: [(UIImage, Int?)] = (shot.map { [($0, shotMonth)] } ?? [])
            + extras.enumerated().map { n, img in (img, n < extraMonths.count ? extraMonths[n] : nil) }
        for (img, month) in added { sightings.addExtra(s.id, image: img, month: month) }
        extras = []
        extraMonths = []
        shot = nil
        dismiss()
        navigator.push = .mine(s.id)
    }

    private func row(_ t: Tree) -> some View {
        // Top-aligned, because a recognition line can run to four lines and a
        // centred thumbnail then floats halfway down beside it.
        HStack(alignment: .top, spacing: 12) {
            thumb(t)
            VStack(alignment: .leading, spacing: 3) {
                Text(t.shownName)
                    .font(.brand(16, .bold))
                    .foregroundStyle(Brand.ink)
                    .multilineTextAlignment(.leading)
                // The metres are real when `at` is real: a photograph's own
                // coordinate survives a refused location perfectly well, and
                // the shutter's fix does too. They are invented only when both
                // are missing and `origin` has fallen back to Dam square, and
                // then the species alone is the honest label.
                Text(Self.candidateLabel(species: t.shownCommonName,
                                         metres: (at != nil || location.known)
                                             ? Int(Geo.km(at ?? origin, (t.lat, t.lng)) * 1000)
                                             : nil,
                                         direction: (at != nil || location.known)
                                             ? Self.compass(from: at ?? origin, to: (t.lat, t.lng))
                                             : ""))
                    .font(.footnote)
                    .foregroundStyle(Brand.inkSoft)
                // The line written for exactly this moment. The website has
                // printed it on the tree page under the same heading this
                // sheet uses, "Which one is it?", and until 2026-09-07 it did
                // not travel to the phone, which is the only place anybody is
                // actually standing between two trees. About a fifth of trees
                // carry one, so this is conditional and stays quiet otherwise.
                // What tells it apart is on the compare screen, a tap away.
                if t.precision == .approximate {
                    // The metres above are measured from a pin that only ever
                    // claimed the park, and without this line they read as a
                    // precision we do not have. Same rule as the warning
                    // beside the directions button, at the moment it decides
                    // something.
                    Text("Our pin for this one is rough")
                        .font(.footnote)
                        .foregroundStyle(Brand.inkSoft)
                }
            }
            Spacer(minLength: 8)
            Image(systemName: "chevron.right")
                .font(.system(size: 14, weight: .semibold)).foregroundStyle(Brand.moss)
                .frame(height: 56)
        }
        .contentShape(.rect)
    }

    @ViewBuilder private func thumb(_ t: Tree) -> some View {
        if let p = t.photo, let url = p.card {
            TreePhoto(url: url) { Brand.surfaceMuted }
            .frame(width: 56, height: 56)
            .clipShape(.rect(cornerRadius: 11))
        } else {
            SpeciesMark(species: t.commonName, color: Brand.moss)
                .frame(width: 56, height: 56)
                .background(Brand.surfaceMuted, in: .rect(cornerRadius: 11))
        }
    }

    // MARK: - You found one of ours

    /// The payoff, and the reason this beat exists at all: without it,
    /// collecting is filing paperwork. Somebody stood in front of something
    /// and the app's job at that exact second is to tell them what it is.
    /// A tree's name inside a sentence: "The Wilhelminalinde" becomes "the
    /// Wilhelminalinde", as English writes it after "You found" (release walk
    /// 2026-11-26, pass 3). Other names are left as they are. Pure.
    nonisolated static func midSentence(_ name: String) -> String {
        name.hasPrefix("The ") ? "the " + name.dropFirst(4) : name
    }

    private func tickedState(_ t: Tree) -> some View {
        VStack(spacing: 0) {
            SheetIconTile(symbol: newFind ? "checkmark.seal.fill" : "photo.fill").padding(.bottom, 16)
            // A tree already in your trees is not found again: the photo is
            // the news, so the title says that and nothing celebrates.
            sheetTitle(newFind ? String(localized: "You found \(Self.midSentence(t.shownName))")
                       : Self.addedTitle(count: sentPhotos.count, name: t.shownName))
            sheetMessage(subtitle(t))
            if let claimedId, !sentPhotos.isEmpty {
                sendRow(claimedId)
            }
            if pinReported {
                sheetFootnote(String(localized: "Thank you for the location. We will check it and move our pin."))
            }
            // No milestone line ("first tree in your collection", "first
            // photo"): Hidde, 2026-10-25, "leave such a line out. less is more".
            // THE ONE MOMENT THIS QUESTION CAN BE ASKED HONESTLY. Somebody is
            // standing in front of a tree we already map, having just found
            // it, which is the only state in the whole product where "was it
            // worth the trip" has a real answer. It sits above Done rather
            // than below it, because a control under the button that ends the
            // screen is a control nobody sees.
            WorthTheTripAsk(tree: t, centred: true)
                .padding(.top, 20)
            // THE NOTE, AN OPEN FIELD UNDER THE THUMB (Hidde, 2026-10-25: "an
            // open space you tick and type in"; CONVENTIONS.md "A note under
            // the thumb on the payoff"). Google Play's in-app review card opens
            // "(Optional) Tell others what you think" under the stars the
            // moment one is tapped, in the same card, and its Submit sends it;
            // Google Maps puts "Share details of your own experience" straight
            // under the stars. So: after a thumb, the field appears here with
            // the tree page's own placeholder, and Done becomes Add note once
            // there is text. Optional: an empty field and Done end the screen.
            if !(Launch.collectVoted ? "up" : votes.vote(t.id)).isEmpty, notes.mine == nil || noteSending {
                noteField
                    .padding(.top, 16)
                    .transition(.opacity)
            }
            Color.clear.frame(height: 0)
                // Your own note on this tree, so a second visit does not offer
                // a blank field that would overwrite it.
                .task(id: t.id) { await notes.load(tree: t.id, near: [], token: await account.freshToken()) }
            // No "I am not sure it was this one" (Hidde, 2026-10-14): it was
            // the escape from a silent match (Nara), and since the same day you
            // always pick the tree yourself a tap before this sheet.
            payoffButton(t)
            .padding(.top, 22)
            // SHARE THIS TREE, the grey button under Done (Hidde, 2026-10-30,
            // on the design page: "de grote knop met share this tree wel ok").
            // Under it, not between the note field and Add note, which read as
            // sharing the note (CONVENTIONS.md "Where the payoff share sits":
            // AllTrails and Strava share after saving, never inside the form).
            if let url = Shared.page(t.url, from: "collect") {
                ShareLink(item: url, subject: Text(t.shownName), message: Text("\(t.shownName), \(t.shownCity).")) {
                    Label("Share this tree", systemImage: "square.and.arrow.up")
                }
                .buttonStyle(SheetButtonStyle(kind: .secondary))
                .countsShare("collect")
                .accessibilityIdentifier("collect-share")
                .padding(.top, 12)
            }
            // No footnote (Hidde, 2026-10-14: "it is in your trees now with
            // photograph clutters, less is more"): the title already says it.
            // What we may do with a photograph lives in the terms (2026-10-12).
        }
    }

    nonisolated static func addedTitle(count: Int, name: String) -> String {
        count > 1 ? String(localized: "\(count) photos added to \(midSentence(name))")
                  : String(localized: "Photo added to \(midSentence(name))")
    }

    /// EACH PHOTOGRAPH, AND WHETHER IT HAS GONE (Hidde, 2026-12-03, after a
    /// reader in Scarborough tapped Save again because nothing said his
    /// photograph had left the phone). Google Photos and WhatsApp show the
    /// state on the item itself: a spinner while it goes, a tick once it is
    /// there, a clock while it waits for a connection. Only the sending is
    /// shown, never a review (Hidde, 2026-10-08: no pending message). The line
    /// under it says nothing more needs doing ("maar het is wel goed om te
    /// laten weten dat er verder geen actie hoeft").
    private func sendRow(_ id: UUID) -> some View {
        let state = Launch.collectSend ?? sightings.sendState(id)
        return VStack(spacing: 10) {
            HStack(spacing: 8) {
                ForEach(Array(sentPhotos.prefix(4).enumerated()), id: \.offset) { _, img in
                    Image(uiImage: img)
                        .resizable().scaledToFill()
                        .frame(width: 64, height: 64)
                        .clipShape(.rect(cornerRadius: 12))
                        .overlay(alignment: .bottomTrailing) { sendBadge(state).padding(4) }
                }
            }
            Text(Self.sendLine(state, count: sentPhotos.count))
                .font(.footnote)
                .foregroundStyle(Brand.inkSoft)
                .multilineTextAlignment(.center)
                .fixedSize(horizontal: false, vertical: true)
                .accessibilityIdentifier("collect-send-state")
        }
        .padding(.top, 16)
        .animation(.snappy, value: state)
    }

    @ViewBuilder private func sendBadge(_ state: Sightings.SendState) -> some View {
        ZStack {
            Circle().fill(state == .sent ? Brand.moss : .white).frame(width: 22, height: 22)
            switch state {
            // Fixed colours, not Brand.ink: the disc is white in both modes and
            // ink turns light in dark mode (seen on the first render, 2026-12-03).
            case .sending: ProgressView().controlSize(.mini).tint(Color(white: 0.15))
            case .sent: Image(systemName: "checkmark").font(.system(size: 11, weight: .bold)).foregroundStyle(.white)
            case .waiting: Image(systemName: "clock").font(.system(size: 12, weight: .semibold)).foregroundStyle(Color(white: 0.15))
            }
        }
        .shadow(color: .black.opacity(0.15), radius: 2, y: 1)
    }

    nonisolated static func sendLine(_ state: Sightings.SendState, count: Int) -> String {
        switch state {
        case .sending: return String(localized: "Sending…")
        case .sent: return String(localized: "Sent", comment: "status of a photograph that has been uploaded")
        case .waiting: return count > 1
            ? String(localized: "Waiting for a connection. We'll send them automatically.")
            : String(localized: "Waiting for a connection. We'll send it automatically.")
        }
    }

    private func subtitle(_ t: Tree) -> String {
        return [t.shownCommonName, Self.agePhrase(t.age)].compactMap { $0 }
            .joined(separator: ", ")
    }

    /// " old" belongs after "roughly 400 years" and nowhere else.
    ///
    /// It was appended to every age string, and 697 of our 2,342 are not bare
    /// quantities: they already say "old", or they are whole sentences with a
    /// comma in them. Hidde's own screenshot from Nara reads "current tree
    /// roughly 60 years old, replanted after 1961 old", which is the payoff
    /// line of the app's best moment ending in nonsense.
    static func agePhrase(_ age: String?) -> String? {
        guard let a = age?.trimmingCharacters(in: .whitespaces), !a.isEmpty else { return nil }
        let lower = a.lowercased()
        if lower.contains("old") || a.contains(",") { return a }
        return String(localized: "\(a) old")
    }

    // MARK: - A tree we do not have

    /// ADDING A TREE NEEDS AN ACCOUNT (Hidde, 2026-08-29, asked directly:
    /// "nee, inloggen verplicht"). It is the rule he set for the thumbs on
    /// 2026-08-21 and for the heart and this camera on 2026-08-25, now true of
    /// the write as well as of the two buttons in front of it.
    ///
    /// This used to read "Yours and nobody else's: no network, no account, no
    /// waiting", and a tree written that way belonged to nobody: no server had
    /// it, so signing out could not take it off the phone without destroying
    /// the only copy in the world, and anybody holding the phone could delete
    /// it. That is the hole he found. See Sightings.forgetLocally().
    ///
    /// The guard is here and not only on the buttons because a third way into
    /// this sheet is one afternoon away, and a rule enforced at two call sites
    /// is a rule that leaks at the third. Both current callers check first, so
    /// in practice this never fires.
    private func startDraft() {
        guard account.isSignedIn else {
            nudge.require(.general)
            return
        }
        let here = at ?? origin
        // Named from what we DO know, "A tree in Nara", which becomes "Oak in
        // Nara" the moment a species is filled in (Sightings.fallbackName).
        // The name, the story, the girth and the sign are all asked on the
        // page itself now.
        let nearest = catalogue.nearest(to: here.lat, here.lng, limit: 1, withinKm: 30).first
        let place = Sightings.placePhrase(nearestCity: nearest?.tree.city, km: nearest?.km)
        let s = sightings.record(treeId: nil,
                                 name: Sightings.fallbackName(species: nil, place: place),
                                 lat: here.lat, lng: here.lng, image: shot,
                                 date: dated.date, place: place,
                                 draft: true, extras: extras,
                                 extraMonths: extraMonths, dateBasis: dated.basis,
                                 photoFrom: photoFrom, fixNote: fix.note)
        extras = []
        extraMonths = []
        shot = nil
        // STRAIGHT TO THE TREE'S OWN PAGE, as a draft with Save at the foot
        // (Hidde, 2026-09-26: the form in front of it "asks the same info").
        // iNaturalist and Strava both end the capture on the thing itself with
        // Save below it; CONVENTIONS.md, "Adding a tree: straight to its page".
        dismiss()
        navigator.adding = s.id
    }

    /// Best guess at which of our cities the person is in, for the triage
    /// queue only; empty when nowhere near one.
    private var nearbyCityName: String? {
        catalogue.trees
            .map { ($0, $0.distanceKm(from: (at ?? origin).lat, (at ?? origin).lng)) }
            .min { $0.1 < $1.1 }
            .flatMap { $0.1 <= 30 ? $0.0.city : nil }
    }

    /// No timescale, and no word that sets up a rejection. Most offered trees
    /// will not clear the research bar, and the one thing that makes that
    /// survivable is the sentence in the middle: it stays in YOUR trees
    /// whatever we decide about ours.

    private var doneButton: some View {
        Button("Done") { dismiss() }
            .buttonStyle(SheetButtonStyle(kind: .primary))
            .accessibilityIdentifier("collect-done")
    }

    private var noteTyped: String { noteText.trimmingCharacters(in: .whitespacesAndNewlines) }

    /// The tree page's note field (TreeDetail.noteFields) at the payoff's
    /// width: the same placeholder, the same "Shown as" line.
    private var noteField: some View {
        VStack(alignment: .leading, spacing: 8) {
            ZStack(alignment: .topLeading) {
                TextEditor(text: $noteText)
                    .font(.system(size: 16))
                    .scrollContentBackground(.hidden)
                    .focused($noteFocused)
                    .frame(minHeight: 96)
                    .padding(.horizontal, 10).padding(.vertical, 8)
                    .background(Brand.surfaceMuted, in: .rect(cornerRadius: 14))
                    .accessibilityIdentifier("collect-note-field")
                if noteText.isEmpty {
                    Text("Leave a note: share something you'd like the next visitors to read about this tree")
                        .font(.system(size: 16))
                        .foregroundStyle(Brand.inkSoft.opacity(0.7))
                        .padding(.horizontal, 15).padding(.vertical, 16)
                        .allowsHitTesting(false)
                }
            }
            if noteFailed {
                Text("That did not go through. Try again in a moment.")
                    .font(.footnote).foregroundStyle(Brand.inkSoft)
                    .fixedSize(horizontal: false, vertical: true)
            }
        }
        .frame(maxWidth: .infinity, alignment: .leading)
    }

    /// Done, or Add note once something is typed (Google Play's Submit).
    private func payoffButton(_ t: Tree) -> some View {
        Group {
            if noteTyped.isEmpty {
                doneButton
            } else {
                Button(noteSending ? "Adding…" : "Add note") { sendNote(t) }
                    .buttonStyle(SheetButtonStyle(kind: .primary))
                    .disabled(noteSending)
                    .accessibilityIdentifier("collect-note-send")
            }
        }
    }

    private func sendNote(_ t: Tree) {
        noteSending = true; noteFailed = false
        Task {
            guard let token = await account.freshToken() else { noteSending = false; noteFailed = true; return }
            let ok = await notes.save(tree: t.id, body: String(noteTyped.prefix(1000)), token: token)
            noteSending = false
            if ok { dismiss() } else { noteFailed = true }
        }
    }
}

/// Picking how many adult hugs go round a trunk.
///
/// Convention: the Ancient Tree Inventory's hug, the tape-free unit fifteen
/// years of citizen tree recording are built on, one adult hug being 1.5 m
/// fingertip to fingertip. CONVENTIONS.md, "Asking a contributor how thick a
/// tree is", holds the lookup and the sources.
///
/// A WRAPPING ROW OF CHIPS rather than a segmented control, and the difference
/// between the two is the reason rather than the look. A segmented control is
/// for switching between views or modes, its segments are equal width, and
/// Apple asks for five or fewer with short labels; a choice chip is for picking
/// a VALUE out of roughly three to six options, it sizes to its own text, and
/// the row wraps. This is a value, "4+ hugs" and "Less than 1" are not equal
/// width, and five capsules do not fit one line at 375 points.
///
/// The first version used a LazyVGrid with adaptive columns. It wrapped, and it
/// forced every chip to one width, which is a segmented control wearing
/// capsules. FlowRow below is the Layout protocol doing the one thing it is
/// for, since SwiftUI ships no flow container.
///
/// The stored value is terse ("<1", "2", "4+") because it travels to a script
/// rather than to a reader; the label is what the person sees.
private struct HugRow: View {
    @Binding var picked: String?

    /// A struct rather than a labelled tuple because Swift has no key path
    /// into a tuple, so ForEach cannot identify one.
    struct Option: Identifiable {
        /// What gets stored and sent. Terse on purpose: it travels to a script.
        let id: String
        let label: String
    }

    static let options = [
        Option(id: "<1", label: String(localized: "Less than 1", comment: "number of hugs around the trunk")),
        Option(id: "1", label: String(localized: "1 hug")),
        Option(id: "2", label: String(localized: "2 hugs")),
        Option(id: "3", label: String(localized: "3 hugs")),
        Option(id: "4+", label: String(localized: "4+ hugs")),
    ]

    var body: some View {
        FlowRow(spacing: 8) {
            ForEach(Self.options) { option in
                let on = picked == option.id
                Button {
                    // Tapping the chosen one clears it, so an answer given by
                    // accident can be taken back. There is no other way out of
                    // a single-choice row, and the field is optional.
                    picked = on ? nil : option.id
                } label: {
                    Text(option.label)
                        .font(.brand(13, .medium, relativeTo: .caption))
                        .foregroundStyle(on ? .white : Brand.ink)
                        .padding(.horizontal, 14)
                        .frame(height: 44)
                        .background(on ? Brand.moss : Brand.surface, in: .capsule)
                        .overlay {
                            if !on { Capsule().strokeBorder(Brand.hairline, lineWidth: 1) }
                        }
                        .contentShape(.rect)
                }
                .buttonStyle(.plain)
                .accessibilityLabel(option.label)
                .accessibilityAddTraits(on ? [.isSelected] : [])
            }
        }
        .accessibilityIdentifier("hug-row")
    }
}

/// Views laid left to right, wrapping onto a new line when the row runs out.
///
/// SwiftUI ships no flow container, and this is the one thing the Layout
/// protocol exists for. Kept here beside its only caller rather than promoted
/// to Kit: one use is not a component, and moving it the day there is a second
/// one costs nothing.
///
/// Each subview is measured unconstrained and placed at the size it asks for,
/// which is what makes a chip hug its own text instead of being stretched to a
/// column's width. A subview wider than the whole row gets its own line and
/// overflows it, which cannot happen here (five short labels) and is the
/// honest behaviour if it ever does: nothing is silently clipped.
struct FlowRow: Layout {
    var spacing: CGFloat = 8

    /// Its own size, unless that is wider than the row: then the row's width,
    /// so a long label wraps inside its chip instead of running off the
    /// screen (the tree page's Discover more chips, 2026-09-27).
    static func measure(_ view: LayoutSubview, _ limit: CGFloat) -> CGSize {
        let own = view.sizeThatFits(.unspecified)
        guard limit.isFinite, own.width > limit else { return own }
        return view.sizeThatFits(ProposedViewSize(width: limit, height: nil))
    }

    func sizeThatFits(proposal: ProposedViewSize, subviews: Subviews,
                      cache: inout ()) -> CGSize {
        let limit = proposal.width ?? .infinity
        var x: CGFloat = 0, height: CGFloat = 0, lineHeight: CGFloat = 0
        for view in subviews {
            let size = Self.measure(view, limit)
            if x > 0, x + size.width > limit {
                x = 0
                height += lineHeight + spacing
                lineHeight = 0
            }
            x += size.width + spacing
            lineHeight = max(lineHeight, size.height)
        }
        return CGSize(width: proposal.width ?? max(0, x - spacing),
                      height: height + lineHeight)
    }

    func placeSubviews(in bounds: CGRect, proposal: ProposedViewSize,
                       subviews: Subviews, cache: inout ()) {
        var x = bounds.minX, y = bounds.minY, lineHeight: CGFloat = 0
        for view in subviews {
            let size = Self.measure(view, bounds.width)
            if x > bounds.minX, x + size.width > bounds.maxX {
                x = bounds.minX
                y += lineHeight + spacing
                lineHeight = 0
            }
            view.place(at: CGPoint(x: x, y: y), proposal: ProposedViewSize(size))
            x += size.width + spacing
            lineHeight = max(lineHeight, size.height)
        }
    }
}

/// `.plain` fades a disabled button a second time, and over a map the words
/// "Move the map to the tree" could not be read (2026-12-27).
private struct FullInk: ButtonStyle {
    func makeBody(configuration: Configuration) -> some View {
        configuration.label.opacity(configuration.isPressed ? 0.7 : 1)
    }
}
