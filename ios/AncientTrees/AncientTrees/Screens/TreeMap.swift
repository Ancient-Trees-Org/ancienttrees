// The map, on MapLibre since 2026-08-23, and the reason is offline rather than
// looks. Offline maps were the plan, and MapKit has no API for them: Apple's
// tiles cannot be pre-downloaded and
// their terms do not permit caching them. MapLibre can, and it renders the same
// style file the website does, from the same OpenFreeMap tiles.
//
// Hidde approved the dependency knowing it is the app's first (2026-08-23). It
// costs nothing: BSD-2-Clause, a binary xcframework, no key and no account.
//
// The public interface of TreeMap is deliberately UNCHANGED from the MapKit
// version, MKCoordinateRegion included. That struct is just a centre and a span,
// it ships with iOS, and keeping it meant MapTab and TreeDetail did
// not have to be touched at all. Only the rendering moved.
//
// WHICH PINS SHOW is the thing to check first on any change here: since
// 2026-10-24 every map, web and app, draws a tree as a full pin where it fits
// and a dot where it does not, and never a counted bubble (MapLayers, the
// note on pinDistance). The website's lib/map.ts carries the same rule and
// the same number, which is one behaviour for both surfaces instead of two.

import SwiftUI
import MapKit      // MKCoordinateRegion only, as the coordinate-exchange type
import MapLibre

struct TreeMap: UIViewRepresentable {
    let trees: [Tree]
    /// Trees only THIS person has: photographed by them, ours or not. Drawn as
    /// their own pins so the two layers are legible as two layers, which is
    /// Hidde's own distinction (2026-08-21).
    var mine: [(id: UUID, lat: Double, lng: Double, name: String, photo: UIImage?)] = []
    /// Ours that you have already stood in front of. Only changes the pin.
    var collected: Set<String> = []
    /// The trees you have hearted, so a favourite is visible on the map itself
    /// rather than only in a list (Hidde, 2026-08-27: "kun je de bomen die je
    /// gefavoriet hebt een hartje icoon geven zoals de ticket op de map").
    var favourites: Set<String> = []
    /// Somebody pressed the recentre button and we are not allowed to know
    /// where they are. It used to `return` here, so the button was there, it was
    /// tappable, and it did nothing at all: the same shape as the dead check-in
    /// button that once shipped on 345 tree pages. Apple Maps raises its
    /// recovery sheet from this exact control, verified 2026-08-30.
    var onLocationRefused: (() -> Void)? = nil

    /// Tapping a tree of your own opens its page, the same as one of ours.
    /// A callback because this view knows nothing about navigation.
    var onSelectMine: ((UUID) -> Void)? = nil
    /// Tapping one of OURS, when the caller wants the page rather than a
    /// selection (Hidde, 2026-08-25: "im not able to click on a tree on the map,
    /// it should open the deeper tree page"). A pin tap used to select the tree,
    /// which raised the sheet and put its card at the top of the list, so
    /// reaching the page took a second tap on a card that had just moved. His
    /// own trees already opened straight away, so the two kinds of pin behaved
    /// differently for no reason a reader could see.
    ///
    /// It stays a callback rather than becoming the default because SELECTION is
    /// still what the search result and the debug argument want: those move the
    /// camera and leave you on the map, which is his 2026-08-24 ruling.
    var onSelectTree: ((String) -> Void)? = nil
    /// Fires once the renderer has actually drawn what the style asked for:
    /// all requested tiles in, no camera move in flight. This exists so a UI
    /// test can wait for pins to be tappable instead of sleeping and hoping,
    /// which is what testTappingAPinOpensItsTree did through five straight
    /// failures (2026-09-06/07) before anyone checked whether MapLibre
    /// publishes an idle signal at all. It does:
    /// MLNMapViewDelegate.mapViewDidBecomeIdle(_:), documented as firing when
    /// no camera transition is in progress and all currently requested tiles
    /// have loaded. That is the exact race the old comments here described
    /// as unobservable.
    var onMapIdle: (() -> Void)? = nil
    /// A finger moved the map (pan, pinch, rotate, tilt), never one of our own
    /// camera moves. The Map tab ends a search on it, Airbnb's rule (Hidde,
    /// 2026-11-06).
    var onUserMove: (() -> Void)? = nil
    /// TOUCH AND HOLD DROPS A PIN (Hidde, 2026-11-22: "build it exactly as
    /// them"; CONVENTIONS.md "A dropped pin"). Apple Maps: "Touch and hold the
    /// map until a pin marker appears", one pin at a time; Google Maps: "touch
    /// and hold an area of the map that isn't labeled". So a hold on a tree
    /// does nothing here, a hold on open map calls this. nil: no dropping.
    var onLongPress: ((CLLocationCoordinate2D) -> Void)? = nil
    /// A tap that met no tree: the dropped pin goes away, as in both apps.
    var onTapEmpty: (() -> Void)? = nil
    /// The one dropped pin, drawn with the map's own marker, or nil.
    var dropped: CLLocationCoordinate2D? = nil
    /// THE PLACE'S NAME ON THE MAP (Hidde, 2026-12-17, "Ja, bouw het", after
    /// tapping Ede on Android build 16: "nergens op de kaart staat Ede"): the
    /// city or country you searched, written above the pins, as Airbnb, Apple
    /// Maps and Google Maps name a searched place on the map itself
    /// (drafts/design-2026-12-17-place-name). The style's own label sits under
    /// our pins and gives way to them. nil draws nothing; MapTab passes it
    /// while the search holds, so your own move takes it away. The website's
    /// atPlaceLabel and Android's placeLabel draw the same.
    /// `own` are the style's layers that would write the same name a second
    /// time (MapLayers.cityNames and its neighbours).
    /// `overOneTree`: the place holds one tree, so its middle is that tree and
    /// the name stands above the pin, not across it (world-js.ts atPlaceLabel).
    var placeLabel: (name: String, shown: String, at: CLLocationCoordinate2D, own: [String], overOneTree: Bool)? = nil
    /// A new token presses the map's own locate button: tapping the Map tab
    /// while on it (Hidde, 2026-11-22, "3 makes sense").
    var recentreToken: UUID? = nil
    var focus: CLLocationCoordinate2D?
    /// Whether what this map is aimed at came from the phone or from a guess.
    ///
    /// `origin` always has a value: a live fix, then the last one this phone
    /// had, then Dam square. So a cold first launch aims at Amsterdam and the
    /// real answer arrives a second or two later, by which time settle() has
    /// already taken its single shot (Hidde, 2026-09-03: "op de eerste open
    /// toen ik mn locatie had gedeeld bleef ik op Amsterdam staan"). This flips
    /// false to true exactly once per launch, and that flip buys one more shot.
    ///
    /// Left false on every map aimed at something that is not you: a tree, a
    /// city, a walk, your own collection. Those have their answer from the
    /// start and must never be re-aimed.
    var focusIsFix = false
    /// The guess became a better guess: the clock's country instead of Dam
    /// square (Kit/FirstTree.swift home). One more shot, as for a fix.
    var focusIsHome = false
    /// The control that puts the map back: you in the middle, north at the top.
    ///
    /// ON BY DEFAULT since 2026-08-29, and that is the whole rule (Hidde: "die
    /// moet overal waar je de kaart gebruikt aanwezig zijn"). It used to be off
    /// by default and switched on by hand, so it existed on the map tab and the
    /// walk and on none of the other eight maps in this app: the tree's own map,
    /// a city's, a country's, My trees, the collection map and the pin picker
    /// all shipped with no way back to yourself once you had panned away. That
    /// is the second time this control has gone missing (the first was
    /// 2026-08-24, "de knop mist waar je naar je locatie gaat"), which is why
    /// the default is the one that is right nearly everywhere and the exception
    /// has to be typed out.
    ///
    /// Pass false only where the map is a PICTURE rather than a map: the city
    /// and country page previews take no taps at all and open the real map when
    /// you tap them, so a control on top of one would be a button inside a
    /// button. The map tab passed false at full sheet height once, for the same
    /// kind of reason, and that is what made the control vanish on release
    /// (2026-09-04): a stop only changes when a drag ENDS. It passes true
    /// always now, and recentrePlacement() below decides what the control does
    /// as the sheet covers it.
    var showsRecentre = true
    /// How tall the sheet in front of this map is, so the recentre control can
    /// sit ABOVE it. It was pinned 120 points off the bottom, which was clear
    /// of the sheet's peek and behind every other stop it has: the button has
    /// been invisible since the sheet grew (Hidde, 2026-08-24: "de knop mist
    /// waar je naar je locatie gaat").
    /// nil on every map with no sheet in front of it, which is all of them but
    /// the map tab. It used to default to `.peek`, so a full-screen map applied
    /// a 168 point bottom inset for a sheet that was not there and centred its
    /// subject well above the middle of the screen: the pin-moving screen drew
    /// its crosshair at the view's centre and the map put the tree 118 points
    /// above it, which on that screen is not a cosmetic fault but a wrong
    /// coordinate (2026-08-25).
    /// Set by hand on a map that is not inside a MapWithSheet. Everything that
    /// IS inside one inherits it from the sheet itself, which is the whole
    /// point: see SheetLiftKey in BottomSheet.swift.
    var sheetLift: SheetHeight? = nil
    @Environment(\.sheetLift) private var inheritedLift
    /// The sheet's height THIS FRAME, drag included, which only the recentre
    /// control uses. The camera keeps to the stop above: re-aiming a map under
    /// a moving thumb is worse than a map that opened slightly wrong, and that
    /// is already written down in settle().
    @Environment(\.sheetPoints) private var livePoints
    @Environment(\.snackOverMap) private var snackOver
    /// How far the controls floating over the top of this map reach down
    /// (the map tab's search field and chips), so a place is framed in what
    /// is left to see. Zero where nothing floats over the map.
    @Environment(\.mapTopCover) var topCover

    /// How much of this map the sheet in front of it is covering.
    private var sheetCoverage: SheetHeight? { sheetLift ?? inheritedLift }
    /// How wide the first look is. Four kilometres suits "what is near me"; a
    /// tree's own page wants the street it stands in, and at four kilometres the
    /// tree itself was a dot among dots.
    var spanMeters: CLLocationDistance = 4000
    /// Whether a pin that would collide with another is drawn as a dot. Right
    /// when the question is "what is around here" and wrong when the answer is
    /// already known: off on a tree's own page, on a walk (its stops must stay
    /// countable) and in the pin picker.
    var declutter = true

    /// FIT THESE TREES rather than aim at a point, for a map whose whole job is
    /// showing a set: a city, a country, a walk, your own collection.
    ///
    /// `focus` and `spanMeters` cannot do it and Aarhus is the arithmetic.
    /// Focus is the MEAN of the trees, which four trees at Moesgard drag south
    /// of the two in the north, and the span is the widest extent fitted to the
    /// map's WIDTH, which says nothing about a viewport whose usable height is
    /// now a 360 point strip above a sheet. Seven trees, four on screen.
    ///
    /// A bounding box with padding answers both at once, on both axes, and it
    /// is the primitive every map has for exactly this question. Off by
    /// default: the Map tab opens on YOU and a tree's own page opens on the
    /// tree, and neither wants to be reframed around whatever else is nearby.
    var fitsTrees = false
    /// The box to fit in place of the trees' own, when the website names one:
    /// a country with trees overseas opens on its mainland (browse.json
    /// `focus`, 2026-09-26). The overseas trees stay on the map.
    var fitBox: (sw: CLLocationCoordinate2D, ne: CLLocationCoordinate2D)? = nil
    /// What the map is currently looking at, reported back so the list under it
    /// can be a list of what you are looking at.
    var region: Binding<MKCoordinateRegion?>? = nil
    /// Somewhere to GO, as opposed to `region`, which is where the map has
    /// been. Carries its own token so the same request cannot be applied twice
    /// and a finger can pan away from it afterwards.
    var moveTo: (token: UUID, region: MKCoordinateRegion)? = nil
    /// YOU AND ONE TREE IN ONE LOOK (Kit/FirstTree.swift): out as far as it
    /// takes, with room for the card that rises after it, and `landed` once it
    /// is there. The choosing that follows leaves the camera alone.
    struct Together {
        let token: UUID
        let treeId: String
        /// Nil when we do not know where you are: the tree alone.
        let you: CLLocationCoordinate2D?
        let tree: CLLocationCoordinate2D
        /// How much of the map's foot the card will cover.
        let card: CGFloat
        let landed: () -> Void
    }
    var together: Together? = nil
    @Binding var selected: Tree?

    func makeCoordinator() -> Coordinator { Coordinator(self) }

    func makeUIView(context: Context) -> MapWithControls {
        let container = MapWithControls()
        let map = container.map
        // AIM WHEN THE VIEW HAS A SIZE, not when SwiftUI feels like updating.
        //
        // This is the whole of the "map is not centred" bug, and it is general
        // rather than per screen (Hidde, 2026-08-29, on Krakow: "deze view is
        // ook niet mooi gecentraliseerd kunnen we die kennis overal toepassen
        // waar een kaart toont?").
        //
        // updateUIView held the code that applies the sheet's content inset and
        // then aims the camera into the strip a person can actually see. On
        // this screen it ran three times, every one of them with
        // `map.bounds.height == 0`, so neither ever happened: SwiftUI updates a
        // representable when its inputs change, and layout comes afterwards.
        // The Map tab escapes it by accident, because its `region` binding
        // fires on every camera move and drags a later update along behind it.
        // Nothing else in the app has one, so every other map has been showing
        // makeUIView's naive first paint: the trees centred in the whole view,
        // half of which is behind the sheet.
        //
        // A view knows when it has been laid out. Asking it is one override and
        // it fixes every map at once.
        map.onLayout = { [weak map] in
            guard let map else { return }
            context.coordinator.settle(map)
        }
        map.delegate = context.coordinator
        map.autoresizingMask = [.flexibleWidth, .flexibleHeight]
        // Only once somebody has ALREADY said yes, and this line matters more
        // since 2026-08-31 rather than less. MapLibre asks the system for
        // authorisation the moment this is set, which put the location dialog
        // over the map on first launch; MapKit happened not to, so the port
        // introduced it rather than inherited it (found in a screenshot,
        // 2026-08-23). The screen that used to explain why beforehand is gone,
        // and the ask now belongs to the "Location off" chip on the map, which
        // somebody taps on purpose. Without this guard the system would get in
        // first, on launch, with no reason given, which is the one outcome
        // both designs were built to avoid.
        //
        // READ FROM THE CALLBACK, NEVER ASKED FOR HERE (2026-10-19). This was
        // `CLLocationManager().authorizationStatus`, a synchronous trip to
        // locationd on the main thread while the map was being built, which
        // Apple documents as able to freeze the UI. On the CI runner, right
        // after a location reset, it froze: the cover never left and the
        // first-open question never came (LocationAskWalk, run 39214058571,
        // 30 seconds of the opening photograph twice). The delegate hands
        // over the status on its own, just after the manager is made, and
        // again whenever the answer changes, so a yes given to the first-open
        // question now puts the dot on this map too.
        map.showsUserLocation = false
        map.minimumZoomLevel = MapLayers.worldMinZoom
        context.coordinator.watchPermission(for: map)
        map.logoView.isHidden = true          // our own attribution sits in the sheet
        // Hidden AND out of the accessibility tree. isHidden alone left both
        // controls in the tree, so the layout gate kept reporting a 40 by 40
        // compass and a 26 by 26 info button against Apple's 44, on every
        // screen that carries a map.
        // NO ROTATION. Hidde, 2026-08-25: "ik heb het idee dat de map te snel
        // draait als ik uit probeer te zoomen, wat is convention in this
        // interaction?" The convention is split: Google and Apple Maps both
        // allow a two-finger twist, and both put a compass on screen the moment
        // the map is off north so you can put it back. We hid the compass on
        // purpose (our recentre control resets north), which leaves the worst of
        // both: a map that rotates by accident during a pinch and no way to see
        // or undo it. Rotation buys nothing here either, because every label on
        // it is a place name meant to be read.
        map.allowsRotating = false
        // OUR INSET, NOT UIKIT'S. MapLibre offers to keep contentInset in step
        // with whatever bars sit over it, and this map is under a sheet rather
        // than a bar, so its idea of the covered area is wrong and it overwrites
        // ours on a layout pass. MapLibre prints a warning about the deprecated
        // form of this on every launch; turning it off is what the warning asks
        // for and what settle() needs to be the only writer.
        map.automaticallyAdjustsContentInset = false
        map.compassView.isHidden = true
        map.compassView.isAccessibilityElement = false
        map.attributionButton.isHidden = true
        map.attributionButton.isAccessibilityElement = false
        // No floating credit control on the map. Mine sat at the map's bottom
        // edge, which is behind the sheet on every screen that has one, so it
        // was invisible, and MapLibre's own is 26 by 26 against Apple's 44.
        // The credit is not optional: OpenFreeMap serve these tiles from
        // OpenStreetMap data and ask to be named. It is named once, in About on
        // the Profile tab, where there is room to read it and where iOS apps
        // conventionally keep this.
        // BESIDE THE MAP, NOT INSIDE IT, and that is an accessibility fix
        // rather than a tidy-up (2026-08-29). As a subview of the map view this
        // button drew perfectly and could not be reached by VoiceOver or by any
        // UI test: MLNMapView is an accessibility CONTAINER that publishes its
        // own list of elements (itself, the visible annotations, its compass and
        // its attribution button), and a view we add is not on that list. So the
        // one control that puts the map back was invisible to everybody using
        // the app without looking at it, and untestable besides, which is how it
        // went missing on eight screens without a single gate noticing.
        if showsRecentre {
            // GOING BACK TO YOURSELF ENDS A SEARCH TOO, as a finger does (Hidde, 2026-12-23:
            // Baarn on the map, "Santa María del Tule" in the field, "No trees mapped here yet").
            let recentre = RecentreButton(map: map, onRefused: onLocationRefused,
                                          onCentre: { [weak c = context.coordinator] in c?.parent.onUserMove?() })
            recentre.translatesAutoresizingMaskIntoConstraints = false
            container.addSubview(recentre)
            let lift = recentre.bottomAnchor.constraint(equalTo: container.bottomAnchor, constant: -120)
            context.coordinator.recentreLift = lift
            context.coordinator.recentreView = recentre
            NSLayoutConstraint.activate([
                recentre.trailingAnchor.constraint(equalTo: container.safeAreaLayoutGuide.trailingAnchor, constant: -12),
                lift,
                recentre.widthAnchor.constraint(equalToConstant: 44),
                recentre.heightAnchor.constraint(equalToConstant: 44),
            ])
        }

        // THE TAP RECOGNISER, WHICH WAS NEVER INSTALLED.
        //
        // handleTap() has been written, commented and maintained since the
        // MapLibre port and nothing ever called it: no UITapGestureRecognizer
        // was created anywhere in this file. So tapping a pin has done nothing
        // at all, and neither has tapping a cluster, for as long as the port has
        // existed. Hidde reported it three times in one evening and I "fixed" it
        // once by wiring a callback into a function nobody calls (2026-08-25:
        // "ik heb de laatste build en kan nog steeds niet op een boom klikken of
        // een getal dat ie ze dan opent").
        //
        // MapLibre installs its own single tap recogniser, which deselects
        // annotations. Ours gets first refusal: if the tap lands on one of our
        // features we handle it, and if it does not, theirs proceeds. That is
        // the recipe Mapbox and MapLibre both document, and doing it the other
        // way round delays every tap by the other recogniser's timeout.
        let tap = UITapGestureRecognizer(target: context.coordinator,
                                         action: #selector(Coordinator.handleTap(_:)))
        for existing in map.gestureRecognizers ?? [] where existing is UITapGestureRecognizer {
            existing.require(toFail: tap)
        }
        map.addGestureRecognizer(tap)
        // Half a second, UIKit's default and the hold both apps ask for.
        let hold = UILongPressGestureRecognizer(target: context.coordinator,
                                                action: #selector(Coordinator.handleLongPress(_:)))
        map.addGestureRecognizer(hold)

        // A first paint so the map never shows the Atlantic while it lays out.
        // It is deliberately NOT the final word: at this moment the view has no
        // height, so there is no content inset yet and this centres the
        // collection in the whole map, half of which is about to be covered by
        // the sheet. updateUIView sets it again the moment the inset is real.
        if let focus {
            map.setCenter(focus, zoomLevel: Self.zoom(forMeters: spanMeters), animated: false)
        }
        return container
    }

    func updateUIView(_ container: MapWithControls, context: Context) {
        let map = container.map
        context.coordinator.parent = self
        context.coordinator.syncDropped(on: map)
        context.coordinator.syncPlaceLabel(on: map)
        if recentreToken != context.coordinator.recentreToken {
            let first = context.coordinator.recentreToken == nil && recentreToken == nil
            context.coordinator.recentreToken = recentreToken
            if !first, recentreToken != nil { (context.coordinator.recentreView as? UIControl)?.sendActions(for: .touchUpInside) }
        }
        // Asserted on every update, not once at creation: MapLibre brings its
        // own compass and info button back after a style or a layout pass, so
        // setting them in makeUIView held for a moment and the layout gate kept
        // reporting a 40 by 40 compass and a 26 by 26 button on every map
        // screen. Ours is beside them at 44.
        map.compassView.isHidden = true
        map.compassView.isAccessibilityElement = false
        map.compassView.accessibilityElementsHidden = true
        map.attributionButton.isHidden = true
        map.attributionButton.isAccessibilityElement = false
        map.attributionButton.accessibilityElementsHidden = true
        // A NEW MOVE QUIETS THE REPORTS BEFORE ANYTHING ELSE RUNS: settle()
        // below can report where the camera still stands (Amsterdam) one turn
        // later, which overwrote the place just asked for, and the list said
        // "No trees in view" over Bologna until the flight landed.
        if let move = moveTo, context.coordinator.moved != move.token { context.coordinator.flying = true }
        context.coordinator.settle(map)

        if let move = moveTo, context.coordinator.moved != move.token {
            context.coordinator.moved = move.token
            // A DELIBERATE MOVE OWNS THE CAMERA, as a finger does (2026-11-04,
            // on the SE: Cadiz picked a moment after launch, then the GPS fix
            // arrived and the opening shot pulled the map back to Amsterdam).
            context.coordinator.userMoved = true
            context.coordinator.lastMove = (move.region, Date())
            context.coordinator.travel(map, to: move.region)
        }

        if let both = together, context.coordinator.shownTogether != both.token {
            let coordinator = context.coordinator
            coordinator.shownTogether = both.token
            coordinator.userMoved = true
            coordinator.lastMove = nil
            coordinator.flying = true
            Self.show(both, on: map) {
                coordinator.flying = false
                // Chosen by us at this very view, so nothing moves the map again.
                coordinator.centred = both.treeId
                both.landed()
                // Somebody was quicker: the tree never opened, the list goes on.
                DispatchQueue.main.async {
                    if coordinator.parent.selected == nil { coordinator.centred = nil }
                    coordinator.mapView(map, regionDidChangeAnimated: true)
                }
            }
        }

        // Paging through the sheet moves the map with you, which is the whole
        // point of staying on the map rather than opening a page.
        if let sel = selected, context.coordinator.centred != sel.id {
            context.coordinator.centred = sel.id
            // A chosen tree holds the map too: no fix may slide it away (see go).
            map.setUserTrackingMode(.none, animated: false, completionHandler: nil)
            // A TAP ON A PIN ENDS AN EARLIER FLIGHT (build 45 walk 1: the first
            // tap after launch still slid the map). The opening move or a search
            // was still "deliberate" for four seconds, so the card's inset re-flew
            // it instead of holding the map still.
            context.coordinator.lastMove = nil
            // Centred at the zoom it already had, never zoomed in: Apple Maps
            // leaves the neighbours on screen so the next pin is one tap away
            // (recorded 2026-10-18). A TAPPED PIN NEVER ZOOMS, however far out
            // (Hidde, 2026-12-24, over the UK: "dan wil je eigenlijk niet dat hij
            // inzoomt"); until then a map past the city was brought in. A tree
            // chosen another way (search) still is.
            // ONLY WHEN THE PIN WOULD BE HIDDEN (Hidde, 2026-11-27: "dan
            // verspringt de hele kaart. Dat is niet echt een fijne interactie";
            // CONVENTIONS.md "Tapping a pin on a map that has a list in a
            // sheet": Apple Maps grows the pin in place, and Airbnb's map
            // "only moves when the pin would sit behind the card"). A pin you
            // tapped is where your finger is, so the map stays; a tree paged
            // to in the sheet, off screen or under the card, is brought in.
            let tapped = context.coordinator.tappedID.map { sel.id.lowercased().hasSuffix($0.lowercased()) } ?? false
            context.coordinator.tappedID = nil
            let zoom = Self.zoomForChosen(tapped: tapped, now: map.zoomLevel)
            let coord = CLLocationCoordinate2D(latitude: sel.lat, longitude: sel.lng)
            let at = map.convert(coord, toPointTo: map)
            if zoom > map.zoomLevel + 0.01 || !map.bounds.contains(at) {
                map.setCenter(coord, zoomLevel: zoom, animated: true)
            } else if Self.pinNeedsMove(at, in: map.bounds.size, topCover: map.contentInset.top) {
                // ON SCREEN BUT WHERE THE CARD WILL RISE OR UNDER THE FIELD:
                // moved just far enough to stand clear, not to the middle
                // (build 45 pass 3: a pin 1 point inside the card's strip
                // swung the whole map; Apple Maps nudges it).
                Self.nudge(map, pin: at, into: Self.openRect(map.bounds.size, top: map.contentInset.top,
                                                             bottom: Self.cardCover(map.bounds.height)))
            }
        } else if selected == nil, context.coordinator.centred != nil {
            // A tree was just let go: say once what is in view now, which
            // regionDidChange skipped while it was selected. Its own write is
            // deferred to the next tick, so this is safe inside an update.
            context.coordinator.centred = nil
            context.coordinator.releasedAt = Date()
            context.coordinator.mapView(map, regionDidChangeAnimated: false)
        }

        context.coordinator.sync(trees: trees, mine: mine, declutter: declutter, on: map)
        if let style = map.style { MapLayers.select(selected?.id, on: style) }
    }

    // MARK: camera arithmetic

    /// The zoom a chosen tree is shown at: the one it had for a tapped pin, no
    /// wider than about a city for one chosen another way. Pure, for the test.
    nonisolated static func zoomForChosen(tapped: Bool, now: Double) -> Double {
        tapped ? now : max(now, zoom(forMeters: 20_000))
    }

    /// What a tapped tree's card and the tab bar cover from below.
    nonisolated static func cardCover(_ height: CGFloat) -> CGFloat { min(TreePlaceHeader.cover, height * 0.5) }

    /// Whether a chosen tree's pin, at `point` on a map of `size`, is out of
    /// sight: above the controls at the top, past an edge, or in the lower
    /// half the tree's card rises over. 40 points of air on every side. Pure,
    /// for the test (TreeMapPinTapTests).
    nonisolated static func pinNeedsMove(_ point: CGPoint, in size: CGSize, topCover: CGFloat) -> Bool {
        let air: CGFloat = 40
        let visible = CGRect(x: air, y: topCover + air,
                             width: max(0, size.width - 2 * air),
                             height: max(0, size.height - cardCover(size.height) - topCover - air))
        return !visible.contains(point)
    }

    /// The strip a pin must stand in to be seen: clear of the controls on top,
    /// of the card below, 40 points of air.
    /// A searched place, reached THE WAY GOOGLE MAPS AND APPLE MAPS DO IT
    /// (Hidde, 2026-12-09: "als je verschillende steden zoekt op de map gaat de
    /// overgang van stad naar stad niet heel soepel"). A slide at the zoom it
    /// has crossed a continent at street level, drawing every tile between
    /// Amsterdam and Rome on the way. Far off, the camera rises, crosses and
    /// comes down (MapLibre's own flight, van Wijk and Nuij's curve); nearby,
    /// where the new place is on screen or close to it, it still slides.
    /// `flying` is told when a flight starts, `landed` when it ends: the list
    /// under the map stays on the place asked for and does not describe every
    /// country the camera crosses on the way ("No trees in view" over Germany
    /// on the way from Amsterdam to Rome).
    @MainActor static func go(_ map: MLNMapView, to b: MLNCoordinateBounds,
                              flying: (Bool) -> Void = { _ in }, landed: @escaping () -> Void = {}) {
        // GOING SOMEWHERE ENDS THE FOLLOWING (Hidde, 2026-12-23: "Clicking on
        // trees in Nashville it went there on the map but went back to my
        // current location"). The locate arrow, and a tap on Map, leave the map
        // following you, and the next fix pulled it home from the flight.
        map.setUserTrackingMode(.none, animated: false, completionHandler: nil)
        // BY ARITHMETIC, in the strip between the controls and the sheet
        // (2026-12-23: Nashville opened between its trees, "No trees in view").
        // MapLibre counts a content inset twice when it fits a box, and with
        // the sheet over half the map nothing was left to fit into, so it kept
        // whatever zoom the flight happened to be at.
        let (centre, zoom) = fit(sw: b.sw, ne: b.ne, in: CGSize(
            width: map.bounds.width,
            height: map.bounds.height - map.contentInset.top - map.contentInset.bottom))
        let target = MLNMapCamera(lookingAtCenter: centre,
                                  altitude: MLNAltitudeForZoomLevel(zoom, 0, centre.latitude, map.bounds.size),
                                  pitch: 0, heading: map.direction)
        let here = map.camera.centerCoordinate
        let there = target.centerCoordinate
        let metres = CLLocation(latitude: here.latitude, longitude: here.longitude)
            .distance(from: CLLocation(latitude: there.latitude, longitude: there.longitude))
        let seen = map.visibleCoordinateBounds
        let seenWide = CLLocation(latitude: seen.sw.latitude, longitude: seen.sw.longitude)
            .distance(from: CLLocation(latitude: seen.ne.latitude, longitude: seen.ne.longitude))
        if metres < max(seenWide, 1) * 1.5 {
            // A slide is a flight too: the rising sheet cuts it short and starts
            // it again, and the stop in between was reported as where the map
            // stood, "No trees mapped here yet" on the way (Hidde, 2026-12-29).
            flying(true)
            map.setCenter(centre, zoomLevel: zoom, direction: map.direction, animated: true) {
                MainActor.assumeIsolated { landed() }
            }
            return
        }
        // Long enough to read the move, never a wait: 1.1 s next door, up to
        // 2 s across a continent.
        let duration = min(2.0, max(1.1, 0.8 + log10(metres / 1000) * 0.4))
        flying(true)
        map.fly(to: target, withDuration: duration) { MainActor.assumeIsolated { landed() } }
    }

    /// The camera that holds the box in `rect`, a strip of the map, while the
    /// map's own middle is `middle` points down. Pure, for the test.
    static func fit(sw: CLLocationCoordinate2D, ne: CLLocationCoordinate2D, in rect: CGRect,
                    middle: CGFloat, widest: Double = 1, closest: Double) -> (centre: CLLocationCoordinate2D, zoom: Double) {
        let (centre, free) = fit(sw: sw, ne: ne, in: rect.size)
        let zoom = min(max(free, widest), closest)
        // The box's middle goes to the strip's middle: the camera looks lower
        // down the map by the points between the two.
        let world = 512 * pow(2, zoom)
        let y = log(tan(.pi / 4 + centre.latitude * .pi / 360)) - Double(middle - rect.midY) * 2 * .pi / world
        let lat = (2 * atan(exp(y)) - .pi / 2) * 180 / .pi
        return (.init(latitude: lat, longitude: centre.longitude), zoom)
    }

    @MainActor static func show(_ both: Together, on map: MLNMapView, landed: @escaping () -> Void) {
        let size = map.bounds.size, inset = map.contentInset
        // The strip can be as low as 120, so room for the marks themselves and
        // no more: the dot of you is 24 across, the chosen pin 51.
        let north = both.you.map { both.tree.latitude > $0.latitude } ?? true
        let above: CGFloat = north ? 36 : 20, below: CGFloat = north && both.you != nil ? 20 : 36
        let strip = CGRect(x: 48, y: inset.top + above, width: max(80, size.width - 96),
                           // A pin alone goes to the middle of whatever is free.
                           height: max(both.you == nil ? 0 : 40, size.height - inset.top - both.card - above - below))
        let you = both.you ?? both.tree
        let (centre, zoom) = fit(
            sw: .init(latitude: min(you.latitude, both.tree.latitude), longitude: min(you.longitude, both.tree.longitude)),
            ne: .init(latitude: max(you.latitude, both.tree.latitude), longitude: max(you.longitude, both.tree.longitude)),
            in: strip, middle: inset.top + (size.height - inset.top - inset.bottom) / 2,
            widest: map.minimumZoomLevel, closest: both.you == nil ? 11 : 13.2)
        let camera = MLNMapCamera(lookingAtCenter: centre,
                                  altitude: MLNAltitudeForZoomLevel(zoom, 0, centre.latitude, size),
                                  pitch: 0, heading: 0)
        // Half a second for a tree round the corner, a second and a half for one
        // in another country.
        let km = CLLocation(latitude: you.latitude, longitude: you.longitude)
            .distance(from: CLLocation(latitude: both.tree.latitude, longitude: both.tree.longitude)) / 1000
        map.fly(to: camera, withDuration: min(1.6, 0.6 + log10(max(1, km)) * 0.35)) {
            MainActor.assumeIsolated { landed() }
        }
    }

    nonisolated static func openRect(_ size: CGSize, top: CGFloat, bottom: CGFloat) -> CGRect {
        let air: CGFloat = 40
        return CGRect(x: air, y: top + air, width: max(0, size.width - 2 * air),
                      height: max(0, size.height - top - bottom - 2 * air))
    }

    /// How far the map must slide to bring `point` just inside `rect`: zero
    /// when it is already there. Pure, for the test.
    nonisolated static func shift(_ point: CGPoint, into rect: CGRect) -> CGVector {
        let x = min(max(point.x, rect.minX), rect.maxX)
        let y = min(max(point.y, rect.minY), rect.maxY)
        return CGVector(dx: point.x - x, dy: point.y - y)
    }

    /// Slide the map by `shift`, animated, keeping its zoom.
    @MainActor static func nudge(_ map: MLNMapView, pin: CGPoint, into rect: CGRect) {
        let d = shift(pin, into: rect)
        guard d.dx != 0 || d.dy != 0 else { return }
        let middle = map.convert(map.centerCoordinate, toPointTo: map)
        let target = map.convert(CGPoint(x: middle.x + d.dx, y: middle.y + d.dy), toCoordinateFrom: map)
        map.setCenter(target, zoomLevel: map.zoomLevel, animated: true)
    }

    /// The same question once the card is up and its height is known: is the
    /// pin outside the strip between the controls on top and the sheet below,
    /// with 40 points of air?
    nonisolated static func pinHidden(_ point: CGPoint, in size: CGSize, top: CGFloat, bottom: CGFloat) -> Bool {
        let air: CGFloat = 40
        let visible = CGRect(x: air, y: top + air, width: max(0, size.width - 2 * air),
                             height: max(0, size.height - top - bottom - 2 * air))
        return !visible.contains(point)
    }

    /// MapKit thinks in metres across, MapLibre in zoom levels. One conversion,
    /// in one place, so every caller keeps speaking metres.
    /// `width` is how wide the thing showing the map is, in points. It defaults
    /// to the narrow phone because that is what a full-screen map is; a 72 point
    /// thumbnail that borrows the 375 figure opens five times too close, which
    /// turns an inset meant to show a SETTING into a picture of tarmac.
    /// The centre and zoom that fit a box into `size` points, Web Mercator
    /// on 512-point tiles (see zoom(forMeters:) for why 512).
    static func fit(sw: CLLocationCoordinate2D, ne: CLLocationCoordinate2D,
                    in size: CGSize) -> (CLLocationCoordinate2D, Double) {
        func y(_ lat: Double) -> Double { log(tan(.pi / 4 + lat * .pi / 360)) }
        let dLng = max(ne.longitude - sw.longitude, 0.0001)
        let dY = max(y(ne.latitude) - y(sw.latitude), 0.0001)
        let w = max(Double(size.width), 50), h = max(Double(size.height), 50)
        let zoom = min(log2(w * 360 / (512 * dLng)), log2(h * 2 * .pi / (512 * dY)))
        let midY = (y(ne.latitude) + y(sw.latitude)) / 2
        let lat = (2 * atan(exp(midY)) - .pi / 2) * 180 / .pi
        return (CLLocationCoordinate2D(latitude: lat, longitude: (sw.longitude + ne.longitude) / 2),
                max(1, min(20, zoom)))
    }

    static func zoom(forMeters m: CLLocationDistance, latitude: Double = 52,
                     width: Double = 375) -> Double {
        // 512, not 256. MapLibre's zoom is defined against 512-point tiles, and
        // using the 256 figure from the web slippy-map convention put every
        // camera one whole level too close: asking for four kilometres gave
        // about two, so the map opened on a single tree where the old MapKit
        // version showed the city and its clusters. It looked like clustering
        // was broken and it was arithmetic.
        let metresPerPointAtZoomZero = (40_075_017.0 / 512.0) * cos(latitude * .pi / 180)
        return max(1, min(20, log2(metresPerPointAtZoomZero * width / max(m, 1))))
    }

    /// WHERE THE RECENTRE CONTROL SITS, given how much of the map the sheet is
    /// covering this frame. Its lift off the bottom, and how visible it is.
    ///
    /// Pure and tested (MapAimTests), because this one control has now been
    /// reported four times and every fix so far was judged by eye: missing
    /// altogether (2026-08-24), the gap to the sheet wobbling under a drag
    /// (2026-08-29), disappearing and jumping on release (2026-09-04), and now
    /// carried off up the screen (Hidde, 2026-09-13: "het lukt me nog steeds
    /// het centre knopje weg te slepen bij map als ik de lijst naar beneden en
    /// boven sleep").
    ///
    /// IT RIDES, THEN IT STOPS AND IS COVERED. That last report is the 09-04
    /// fix overshooting: removing the clamp was bundled with removing the
    /// control from the hierarchy, and only the second was the bug. With no
    /// clamp the button follows the sheet the whole way, so dragging the list
    /// up walks it across the map and over the search field and the filter
    /// chips before it fades. Nothing it is copied from does that. Google Maps
    /// floats its my-location control just above the sheet and lets the sheet
    /// slide over it when it expands; Apple Maps pins its map controls to the
    /// top right and never moves them at all. Both keep the control in one
    /// region of the screen, which is the property that was lost.
    ///
    /// So it stops at the tallest stop below full and the sheet swallows it.
    /// COMPUTED rather than a percentage of the screen: `card` is a fixed 400
    /// points and `half` is a fraction, so which of the two is taller depends
    /// on the phone. On an iPhone SE the card stop is the taller one, and the
    /// old 55 percent clamp sat below it, which parked the button underneath a
    /// sheet that had not finished rising.
    ///
    /// The fade is short and exists for one reason: the sheet is a translucent
    /// material, so a button left underneath shows through as a smudge. Sixty
    /// points is the sheet closing over it, not a screen-long dissolve.
    /// WHERE MOST OF THE TREES ARE, when they cannot all be in one view (Hidde,
    /// 2026-11-17: a collection from Spain to Japan opened on empty Central Asia;
    /// the world's floor zoom shows about 100 degrees across). All of them when
    /// they fit 40 by 60 degrees, else the 40 by 60 window holding the most.
    /// Android's MapFrame.densest is the same rule.
    static func densest(_ points: [CLLocationCoordinate2D]) -> [CLLocationCoordinate2D] {
        guard points.count > 1,
              let loLat = points.map(\.latitude).min(), let hiLat = points.map(\.latitude).max(),
              let loLng = points.map(\.longitude).min(), let hiLng = points.map(\.longitude).max()
        else { return points }
        if hiLat - loLat <= 40, hiLng - loLng <= 60 { return points }
        var best = points, bestCount = 0
        for a in points {
            let window = points.filter { abs($0.latitude - a.latitude) <= 20 && abs($0.longitude - a.longitude) <= 30 }
            if window.count > bestCount { bestCount = window.count; best = window }
        }
        return best
    }

    static func recentrePlacement(coverage: CGFloat,
                                  mapHeight: CGFloat) -> (lift: CGFloat, alpha: CGFloat) {
        let ceiling = max(SheetHeight.card.points(in: mapHeight),
                          SheetHeight.half.points(in: mapHeight))
        let ride = min(coverage, ceiling)
        return (min(-(ride + 12), -120),
                max(0, min(1, 1 - (coverage - ceiling) / 60)))
    }

    /// Whether the opening shot should be taken, or taken again.
    ///
    /// A pure answer rather than a condition buried in settle(), because the
    /// case it exists for cannot be staged on a simulator: a map cannot be
    /// handed a late location fix by a test, and it does not need to be, since
    /// what goes wrong is a boolean. Same shape as the camera-permission fix.
    ///
    /// Three shots at most, in this order, and never after a finger has moved
    /// the camera: the first one, a retake once the sheet has finally said how
    /// much of the map it covers, and one when a guessed position turns into a
    /// real one. See MapAimTests.
    static func shouldAim(userMoved: Bool, aimed: Bool, selecting: Bool,
                          coverage: CGFloat, aimedCoverage: CGFloat,
                          hasFix: Bool, aimedWithFix: Bool,
                          hasTrees: Bool = false, aimedWithTrees: Bool = false) -> Bool {
        if userMoved { return false }
        if !aimed { return true }
        // The camera belongs to the pager while a tree is open, and yanking it
        // away from the pin somebody just tapped is worse than opening wrong.
        if selecting { return false }
        if hasFix && !aimedWithFix { return true }
        // YOUR TREES CAME IN AFTER THE FIRST SHOT (Hidde's screenshot,
        // 2026-12-17: one collected tree in the list, and a map of the streets
        // 1.5 km away without its pin). My trees aims at where you are while
        // the account is still loading; once, when the trees land, it aims at
        // them, as Android's frame does (MyTrees.kt).
        if hasTrees && !aimedWithTrees { return true }
        return abs(coverage - aimedCoverage) > 1 && aimedCoverage <= 0
    }

    /// Everything about one tree that its drawn pin reads (MapLayers.setTrees),
    /// so a refresh that moved a pin, gave a tree its first photograph (photo
    /// pins win a collision) or fixed a name redraws, while one that changed
    /// nothing a pin shows does not. The ids alone missed all three until the
    /// app was restarted (audit, 2026-11-04).
    struct TreeDrawKey: Hashable, Sendable {
        let id: String
        let lat: Double
        let lng: Double
        let name: String
        let species: String
        let paid: Bool
        let photo: Bool
        let saves: Int
        let mini: Bool
        let collected: Bool
        let favourite: Bool
    }

    static func drawKeys(_ trees: [Tree], collected: Set<String>,
                         favourites: Set<String>) -> Set<TreeDrawKey> {
        Set(trees.map { t in
            TreeDrawKey(id: t.id, lat: t.lat, lng: t.lng, name: t.name,
                        species: t.species, paid: t.paidEntry,
                        photo: t.photo != nil, saves: t.saves ?? 0,
                        mini: t.mini == true,
                        collected: collected.contains(t.id),
                        favourite: favourites.contains(t.id))
        })
    }

    /// What the tree layers show now, so an update that changed nothing costs
    /// nothing. The very array, saved and collected sets last drawn (same
    /// storage is the fast path: the rising sheet updates the view about 80
    /// times a pin tap, 2026-11-03), and what the pins draw (drawKeys), so a
    /// new but identical array does not redraw.
    ///
    /// forget() clears ALL of it. A style reload (light to dark under a live
    /// map) drops our layers; the reload branch used to clear only the keys,
    /// so the same array still looked drawn, the keys were never rebuilt and
    /// the map stayed empty until a pan (walk before build 42, 2026-11-25).
    struct DrawnTrees {
        private var trees: [Tree] = []
        private var collected: Set<String> = []
        private var favourites: Set<String> = []
        private var keys: Set<TreeDrawKey> = []
        private var drewOnce = false

        /// True when the tree layers must be set again for these.
        mutating func update(_ trees: [Tree], collected: Set<String>,
                             favourites: Set<String>) -> Bool {
            let same = drewOnce && trees.count == self.trees.count
                && trees.withUnsafeBufferPointer { a in
                    self.trees.withUnsafeBufferPointer { b in a.baseAddress == b.baseAddress }
                }
                && collected == self.collected && favourites == self.favourites
            if same { return false }
            let want = TreeMap.drawKeys(trees, collected: collected, favourites: favourites)
            self.trees = trees
            self.collected = collected
            self.favourites = favourites
            if drewOnce && want == keys { return false }
            keys = want
            drewOnce = true
            return true
        }

        mutating func forget() { self = DrawnTrees() }
    }

    /// The same for your own pins: where it stands, what it is called and
    /// whether it has a photograph, which is what setMine draws.
    struct MineDrawKey: Hashable, Sendable {
        let id: UUID
        let lat: Double
        let lng: Double
        let name: String
        let photo: Bool
    }

    static func drawKeys(
        _ mine: [(id: UUID, lat: Double, lng: Double, name: String, photo: UIImage?)]
    ) -> Set<MineDrawKey> {
        Set(mine.map { MineDrawKey(id: $0.id, lat: $0.lat, lng: $0.lng,
                                   name: $0.name, photo: $0.photo != nil) })
    }

    /// The smallest box holding every one of these, or nil when there are none.
    static func box(of points: [CLLocationCoordinate2D]) -> MLNCoordinateBounds? {
        guard !points.isEmpty else { return nil }
        let lats = points.map(\.latitude), lngs = points.map(\.longitude)
        return MLNCoordinateBounds(
            sw: .init(latitude: lats.min()!, longitude: lngs.min()!),
            ne: .init(latitude: lats.max()!, longitude: lngs.max()!))
    }

    static func bounds(_ r: MKCoordinateRegion) -> MLNCoordinateBounds {
        MLNCoordinateBounds(
            sw: .init(latitude: r.center.latitude - r.span.latitudeDelta / 2,
                      longitude: r.center.longitude - r.span.longitudeDelta / 2),
            ne: .init(latitude: r.center.latitude + r.span.latitudeDelta / 2,
                      longitude: r.center.longitude + r.span.longitudeDelta / 2))
    }

    static func region(_ b: MLNCoordinateBounds) -> MKCoordinateRegion {
        MKCoordinateRegion(
            center: .init(latitude: (b.sw.latitude + b.ne.latitude) / 2,
                          longitude: (b.sw.longitude + b.ne.longitude) / 2),
            span: .init(latitudeDelta: abs(b.ne.latitude - b.sw.latitude),
                        longitudeDelta: abs(b.ne.longitude - b.sw.longitude)))
    }

    // MARK: coordinator

    final class Coordinator: NSObject, MLNMapViewDelegate {
        nonisolated deinit {}  // no MainActor hop on the way out: SheetDragClock in BottomSheet.swift says why
        /// var, not let, and reassigned on every updateUIView. A coordinator is
        /// made once and keeps whatever struct it was born with, so a delegate
        /// method reading `parent.selected` was reading the value from launch
        /// forever. That is why the map did not follow the pager and why the
        /// region kept reporting itself while a tree was selected.
        var parent: TreeMap
        var centred: String?
        /// When a chosen tree was let go: its card falls over the next moments,
        /// and the map holds still while it does (see settle).
        var releasedAt: Date?
        var moved: UUID?
        /// The last deliberate move and when it was asked for. MapLibre drops a
        /// camera animation the moment the content inset changes, and a place
        /// picked in the search raises the sheet in the same breath, so a move
        /// cut short by an inset change within a few seconds is flown again
        /// (2026-11-04, Lisbon picked on the SE and the map staying home).
        var lastMove: (region: MKCoordinateRegion, at: Date)?

        private var styleReady = false
        private var pending: (trees: [Tree],
                              mine: [(id: UUID, lat: Double, lng: Double, name: String, photo: UIImage?)],
                              declutter: Bool)?
        /// What the tree layers show now (TreeMap.DrawnTrees).
        private var drawn = TreeMap.DrawnTrees()
        private var drawnMineIDs: Set<TreeMap.MineDrawKey> = []
        /// The constraint that keeps the recentre control above the sheet.
        var recentreLift: NSLayoutConstraint?
        /// And the control itself, so it can fade rather than be destroyed.
        weak var recentreView: UIView?
        /// The tree a finger chose on this map, until the camera has answered it.
        var tappedID: String?
        var recentreToken: UUID?

        init(_ p: TreeMap) { parent = p }

        // MARK: permission

        /// Only for the delegate's status callbacks; this manager never asks.
        private let permission = CLLocationManager()
        private weak var permissionMap: MLNMapView?

        /// Shows the dot once location is allowed, without a blocking read.
        func watchPermission(for map: MLNMapView) {
            permissionMap = map
            permission.delegate = self
        }

        func permissionMapShowsDot(_ on: Bool) {
            if permissionMap?.showsUserLocation != on { permissionMap?.showsUserLocation = on }
        }

        // MARK: style

        func mapView(_ map: MLNMapView, didFinishLoading style: MLNStyle) {
            // MapLibre calls its delegate on the main thread, but the protocol
            // is an Objective-C one and therefore nonisolated, so the compiler
            // cannot know that. assumeIsolated states it once rather than
            // hopping through a Task, which would let a frame render before the
            // layers exist. Strict concurrency only fails in the CI job; the
            // local Debug build waves this through, which is the whole reason
            // that job exists.
            MainActor.assumeIsolated {
            // A RELOAD rather than the first load, which happens when the
            // appearance changes under a live map. The new style carries none
            // of our sources, and the bookkeeping below remembers what it drew
            // on the OLD one, so without this the map comes back with a dark
            // basemap and no trees on it at all.
            if styleReady {
                drawn.forget()
                drawnMineIDs = []
                pending = (trees: parent.trees, mine: parent.mine,
                           declutter: parent.declutter)
            }
            MapLayers.install(on: style, declutter: parent.declutter)
            nameFilters = [:]
            MapLayers.hideOwnName(parent.placeLabel?.name, in: parent.placeLabel?.own ?? [], on: style, base: &nameFilters)
            styleReady = true
            if let p = pending {
                pending = nil
                sync(trees: p.trees, mine: p.mine, declutter: p.declutter, on: map)
            }
            // A tree chosen before the style existed (the tree page's own map
            // opens with it selected) was aimed at no layer; aim it now.
            MapLayers.select(parent.selected?.id, on: style)
            }
        }

        /// The signal `onMapIdle` forwards. MapLibre calls this on the main
        /// thread same as the delegate method above, and the same
        /// nonisolated-protocol reasoning applies.
        func mapViewDidBecomeIdle(_ mapView: MLNMapView) {
            MainActor.assumeIsolated {
                parent.onMapIdle?()
            }
        }

        // MARK: data

        func sync(trees: [Tree],
                  mine: [(id: UUID, lat: Double, lng: Double, name: String, photo: UIImage?)],
                  declutter: Bool,
                  on map: MLNMapView) {
            guard styleReady, let style = map.style else {
                pending = (trees, mine, declutter)
                return
            }
            // The collected set joins the identity of what is drawn: without
            // it, ticking a tree off changes no id and the pins never redraw.
            // NOTHING TO DO WHEN NOTHING CHANGED. The sheet rising after a pin
            // tap updates this view on every animation frame, about 80 times,
            // and each pass built a set of all 4,000 ids only to find it equal
            // to the last one. Free on the Mac; on Hidde's phone it held the
            // main thread long enough that the card's buttons took no taps and
            // the watchdog killed the app (2026-11-03, TreeMap.swift:629). The
            // same array is the same storage, so comparing where it lives is
            // exact and costs nothing; any filter or new feed is a new array.
            let redrawTrees = drawn.update(trees, collected: parent.collected,
                                           favourites: parent.favourites)
            let wantMine = TreeMap.drawKeys(mine)
            MainActor.assumeIsolated {
            if redrawTrees {
                MapLayers.setTrees(trees, on: style, declutter: declutter,
                                   zoom: map.zoomLevel,
                                   collected: parent.collected,
                                   favourites: parent.favourites)
            }
            if wantMine != drawnMineIDs {
                drawnMineIDs = wantMine
                MapLayers.setMine(mine, on: style, declutter: declutter, zoom: map.zoomLevel)
            }
            }
        }

        // MARK: interaction

        /// @MainActor because MapLayers is, and this now calls into it for the
        /// cluster's members. Exactly the trap SpeciesGlyph records further down
        /// this file: the local Debug build waved the nonisolated version
        /// through and the iOS CI job did not. A gesture recogniser only ever
        /// fires on the main thread, so this states what was already true.
        @MainActor
        @objc func handleTap(_ g: UITapGestureRecognizer) {
            guard let map = g.view as? MLNMapView, let style = map.style else { return }
            let point = g.location(in: map)
            // A finger is wider than a pixel. Ask over a small square so a tap
            // near a pin counts as a tap on it, which is what every map does.
            let box = CGRect(x: point.x - 22, y: point.y - 22, width: 44, height: 44)

            // TREES ON ONE SPOT never come apart by zooming, so their bubble
            // zooms onto the spot and then spreads them (Hidde, 2026-10-15;
            // MapLayers.stackSpots). The spread happens once the camera lands,
            // in regionDidChangeAnimated. The one bubble left on this map.
            let stackHits = map.visibleFeatures(in: box,
                                                styleLayerIdentifiers: [MapLayers.live(MapLayers.stackLayer, on: style)])
            if let stack = stackHits.first {
                let spot = MapLayers.spotMembers(at: stack.coordinate, on: style)
                if spot.count > 1, let here = spot.first {
                    let key = MapLayers.spotKey(here)
                    if map.zoomLevel >= 16.5 {
                        MapLayers.spread(key, in: map, on: style, declutter: parent.declutter)
                    } else {
                        pendingSpread = key
                        map.setCenter(here, zoomLevel: 17, animated: true)
                    }
                    return
                }
            }
            // Yours first: they are drawn on top, so a tap that lands on one
            // meant that one. They were not in this list at all, which is why
            // they could not be opened.
            // THE NEAREST ONE under the finger, not the first the map names:
            // with two pins close together a tap on one opened its neighbour
            // (2026-12-23, seen on two of your own trees 50 points apart).
            func nearest(_ hits: [any MLNFeature]) -> [any MLNFeature] {
                let far = hits.map { h -> (any MLNFeature, CGFloat) in
                    let p = map.convert(h.coordinate, toPointTo: map)
                    return (h, hypot(p.x - point.x, p.y - point.y))
                }
                return far.sorted { $0.1 < $1.1 }.map(\.0)
            }
            let mineHits = nearest(map.visibleFeatures(in: box,
                                                       styleLayerIdentifiers: [MapLayers.live(MapLayers.mineLayer, on: style)]))
            if let hit = mineHits.first,
               let raw = hit.attribute(forKey: MapLayers.idKey) as? String,
               let id = UUID(uuidString: raw) {
                tappedID = raw
                parent.onSelectMine?(id)
                return
            }

            // A pin, or the dot a pin became where it did not fit: a tap always
            // opens the tree (Hidde, 2026-10-24, the Airbnb way). A symbol
            // MapLibre did not place is not among the visible features, so a
            // tap on its dot reaches the dot layer underneath.
            let treeHits = nearest(map.visibleFeatures(in: box,
                                               styleLayerIdentifiers: [MapLayers.live(MapLayers.treeLayer, on: style),
                                                                       MapLayers.live(MapLayers.spreadLayer, on: style),
                                                                       MapLayers.live(MapLayers.dotLayer, on: style),
                                                                       MapLayers.live(MapLayers.farLayer, on: style),
                                                                       MapLayers.live(MapLayers.miniLayer, on: style)]))
            // One of yours, whether at rest or spread out of a pile.
            if let hit = treeHits.first(where: {
                   let kind = $0.attribute(forKey: MapLayers.kindKey) as? String
                   return kind == "mine" || (kind == "spread"
                       && UUID(uuidString: ($0.attribute(forKey: MapLayers.idKey) as? String) ?? "") != nil)
               }),
               let raw = hit.attribute(forKey: MapLayers.idKey) as? String,
               let id = UUID(uuidString: raw) {
                Measure.event("pin_tapped", ["tree": "own"])
                tappedID = raw
                parent.onSelectMine?(id)
                return
            }
            if let hit = treeHits.first,
               let id = hit.attribute(forKey: MapLayers.idKey) as? String,
               let tree = parent.trees.first(where: { $0.id == id }) {
                // A PIN TAP IS A TREE SEEN (2026-11-15, the Guardian day: 41%
                // of new phones never reached tree_opened, which only fires on
                // the full page, while a pin already shows the tree's card).
                Measure.event("pin_tapped", ["tree": tree.id])
                tappedID = tree.id
                if let open = parent.onSelectTree {
                    open(tree.id)
                } else {
                    parent.selected = tree
                }
                return
            }
            // A tap on the map itself folds a spread pile back, and where a
            // pin selects rather than opens, lets the selected tree go: Apple
            // Maps puts its list back on a tap on empty map.
            MapLayers.fold(on: style, zoom: map.zoomLevel, declutter: parent.declutter)
            if parent.onSelectTree == nil, parent.selected != nil { parent.selected = nil }
            parent.onTapEmpty?()
        }

        /// The dropped pin on the map: one annotation, moved or removed when
        /// `dropped` changes. No image of our own: MapLibre's standard marker,
        /// the plain pin both reference apps draw for a spot with no name.
        var droppedPin: MLNPointAnnotation?
        @MainActor
        func syncDropped(on map: MLNMapView) {
            let want = parent.dropped
            if let pin = droppedPin, let w = want,
               pin.coordinate.latitude == w.latitude, pin.coordinate.longitude == w.longitude { return }
            if want == nil, droppedPin == nil { return }
            if let pin = droppedPin { map.removeAnnotation(pin); droppedPin = nil }
            if let w = want {
                let pin = MLNPointAnnotation()
                pin.coordinate = w
                // Known before it is added: the map asks for its view during the add.
                droppedPin = pin
                map.addAnnotation(pin)
            }
        }

        /// The place's name (`placeLabel`): one annotation, like the dropped
        /// pin, so it stands above every tree pin.
        var placePin: MLNPointAnnotation?
        /// The style's own place-name filters as it came, per layer.
        var nameFilters: [String: NSPredicate] = [:]
        @MainActor
        func syncPlaceLabel(on map: MLNMapView) {
            let want = parent.placeLabel
            if let pin = placePin, let w = want, pin.title == w.shown,
               pin.coordinate.latitude == w.at.latitude, pin.coordinate.longitude == w.at.longitude { return }
            if want == nil, placePin == nil { return }
            if let style = map.style { MapLayers.hideOwnName(want?.name, in: want?.own ?? [], on: style, base: &nameFilters) }
            if let pin = placePin { map.removeAnnotation(pin); placePin = nil }
            if let w = want {
                let pin = MLNPointAnnotation()
                // Before it is added: the map leaves it off the VoiceOver list.
                (map as? LaidOutMapView)?.placeName = pin
                pin.coordinate = w.at
                pin.title = w.shown
                placePin = pin
                map.addAnnotation(pin)
            }
        }

        /// The name in the map style's own city label colours (label_city in
        /// map-style.json and map-style-dark.json), a halo of the map's ground
        /// round it, never in the way of a tap on a pin under it.
        static func placeLabelView(_ name: String) -> MLNAnnotationView {
            let v = MLNAnnotationView(reuseIdentifier: "place-label")
            let ink = UIColor { $0.userInterfaceStyle == .dark
                ? UIColor(red: 0xE6 / 255, green: 0xEA / 255, blue: 0xDD / 255, alpha: 1)
                : UIColor(red: 0x26 / 255, green: 0x30 / 255, blue: 0x1E / 255, alpha: 1) }
            let halo = UIColor { $0.userInterfaceStyle == .dark
                ? UIColor(red: 0x22 / 255, green: 0x25 / 255, blue: 0x28 / 255, alpha: 1)
                : UIColor(red: 0xF7 / 255, green: 0xF6 / 255, blue: 0xF1 / 255, alpha: 1) }
            let font = UIFont(name: "Gabarito-Bold", size: 16) ?? .systemFont(ofSize: 16, weight: .semibold)
            // The halo is the same word drawn 3 points wide underneath (a stroke
            // is a percentage of the size, 19 of 16): a soft shadow left the
            // letters dark on a dark pin. Android draws it the same way
            // (TreeMapView.kt placeNameBitmap).
            let under = UILabel(), label = UILabel()
            under.attributedText = NSAttributedString(string: name, attributes: [
                .font: font, .foregroundColor: halo, .strokeColor: halo, .strokeWidth: -19])
            label.attributedText = NSAttributedString(string: name, attributes: [
                .font: font, .foregroundColor: ink])
            label.sizeToFit()
            // Room for the halo, so its edge is not cut off.
            v.frame = label.bounds.insetBy(dx: -4, dy: -4)
            for l in [under, label] {
                l.textAlignment = .center
                l.frame = v.bounds
                v.addSubview(l)
            }
            v.isUserInteractionEnabled = false
            // Off the VoiceOver list through LaidOutMapView: MapLibre's view
            // ignores isAccessibilityElement = false.
            return v
        }

        /// The pin as a VIEW, so it stands above every tree pin the map
        /// draws (a drawn annotation sat under them). Apple Maps' dropped pin:
        /// a red disc with the pin glyph on a short point, from SF Symbols.
        func mapView(_ mapView: MLNMapView, viewFor annotation: MLNAnnotation) -> MLNAnnotationView? {
            if let place = placePin, annotation === place {
                let v = Self.placeLabelView(place.title ?? "")
                // The website's and Android's 32.
                if parent.placeLabel?.overOneTree == true { v.centerOffset = CGVector(dx: 0, dy: -32) }
                return v
            }
            guard let pin = droppedPin, annotation === pin else { return nil }
            let v = MLNAnnotationView(reuseIdentifier: "dropped")
            let size: CGFloat = 40
            v.frame = CGRect(x: 0, y: 0, width: size, height: size + 10)
            let point = UIImageView(image: UIImage(systemName: "arrowtriangle.down.fill"))
            point.tintColor = .systemRed
            point.frame = CGRect(x: size / 2 - 6, y: size - 4, width: 12, height: 12)
            let disc = UIImageView(image: UIImage(systemName: "mappin.circle.fill",
                withConfiguration: UIImage.SymbolConfiguration(paletteColors: [.white, .systemRed])))
            disc.frame = CGRect(x: 0, y: 0, width: size, height: size)
            v.addSubview(point)
            v.addSubview(disc)
            v.layer.shadowColor = UIColor.black.cgColor
            v.layer.shadowOpacity = 0.25
            v.layer.shadowRadius = 3
            v.layer.shadowOffset = CGSize(width: 0, height: 1)
            // The point's tip on the spot.
            v.centerOffset = CGVector(dx: 0, dy: -(size + 8) / 2)
            v.accessibilityLabel = "Dropped pin"
            return v
        }

        /// Touch and hold: on a tree, nothing (Google: "an area of the map
        /// that isn't labeled"); on open map, a pin and a firm tap of the
        /// phone the moment it lands.
        @MainActor
        @objc func handleLongPress(_ g: UILongPressGestureRecognizer) {
            guard g.state == .began, let drop = parent.onLongPress,
                  let map = g.view as? MLNMapView, let style = map.style else { return }
            let point = g.location(in: map)
            let box = CGRect(x: point.x - 22, y: point.y - 22, width: 44, height: 44)
            let ours = [MapLayers.treeLayer, MapLayers.spreadLayer, MapLayers.dotLayer, MapLayers.farLayer,
                        MapLayers.miniLayer, MapLayers.mineLayer, MapLayers.stackLayer]
                .map { MapLayers.live($0, on: style) }
            if !map.visibleFeatures(in: box, styleLayerIdentifiers: Set(ours)).isEmpty { return }
            UIImpactFeedbackGenerator(style: .medium).impactOccurred()
            drop(map.convert(point, toCoordinateFrom: map))
        }

        /// Pan the map and the list follows. Google Maps, Apple Maps and Airbnb
        /// all do a version of this, because a list that keeps describing where
        /// you were standing while you look at Paris is answering a question
        /// nobody is asking any more.
        ///
        /// Throttled by distance rather than by time: a pan fires this a lot,
        /// and re-sorting fifteen hundred trees for every three metres would be
        /// work nobody can see. Three hundred metres is under one screen at
        /// street zoom, so the list still feels live.
        /// Whether the opening shot has been taken with a real content inset.
        var aimed = false
        /// The sheet coverage the opening shot was taken with, so a shot taken
        /// before the sheet had reported its height can be retaken once and
        /// only once. See settle().
        var aimedCoverage: CGFloat = -1
        /// Whether the shot on screen was taken at a real fix or at a fallback.
        /// See TreeMap.focusIsFix and shouldAim().
        var aimedWithFix = false
        var aimedAtHome = false
        /// Whether a map that frames its trees had any when it last aimed.
        var aimedWithTrees = false
        /// The fitBox the camera last aimed at. The feed that carries it can
        /// land after a page opens, so a box that ARRIVES re-aims once.
        var aimedFitBox: [Double]? = nil
        /// And the size of the map when it did. A map fitted to a box while
        /// it is still being laid out at no size fits with the padding alone
        /// and opens on a continent (the France preview, 2026-09-26).
        var aimedSize: CGSize = .zero
        /// Set the moment a finger moves the camera. After that the map belongs
        /// to whoever is holding the phone and nothing here aims it again.
        var userMoved = false
        /// A pile on one spot whose bubble was tapped, waiting for the camera
        /// to land on it before it spreads. See handleTap.
        var pendingSpread: String? = nil
        /// The last look at you and one tree (TreeMap.together).
        var shownTogether: UUID?
        /// A searched place is being flown to: in-between camera positions are not reported (TreeMap.go).
        var flying = false

        /// The flight under way. One cut short by the rising sheet still says it
        /// landed, and only the last one may (2026-12-23).
        private var flight = 0

        @MainActor func travel(_ map: MLNMapView, to region: MKCoordinateRegion) {
            flight += 1
            let mine = flight
            TreeMap.go(map, to: TreeMap.bounds(region), flying: { self.flying = $0 }) { [weak self, weak map] in
                guard let self, let map, self.flight == mine else { return }
                // Landed: one report of where it stands now.
                self.flying = false
                self.mapView(map, regionDidChangeAnimated: true)
            }
        }

        /// EVERYTHING THAT NEEDS THE VIEW TO HAVE A SIZE, in one place, called
        /// from layoutSubviews as well as from updateUIView.
        ///
        /// It used to live in updateUIView alone, guarded on a non-zero height,
        /// and on every screen but the Map tab that guard was never once true.
        /// See the note in makeUIView.
        @MainActor
        func settle(_ map: MLNMapView) {
            guard map.bounds.height > 0 else { return }
            // The map runs under the home bar where a sheet lies over it
            // (MapWithSheet); the sheet counts its own height from above that.
            let foot = parent.sheetCoverage == nil ? 0 : (map.window?.safeAreaInsets.bottom ?? 0)
            let mapHeight = map.bounds.height - foot
            let coverage = parent.sheetCoverage?.points(in: mapHeight) ?? 0

            // Keep the recentre control just above the sheet, whatever stop the
            // sheet is at. 12 points of air, and never lower than the old 120 so
            // a map with no sheet in front of it looks the same as before.
            if let lift = recentreLift {
                // THE LIVE HEIGHT, not the stop (Hidde, 2026-08-29: "de spacing
                // tussen de lijst en het icoontje wisselt af en toe als je
                // sleept"). The stop only changes when a drag ENDS, so the gap
                // between the sheet's top edge and this button grew and shrank
                // under the finger and then jumped on release. Apple Maps and
                // Google Maps both have this control ride the sheet frame by
                // frame. The content inset below deliberately stays on the stop.
                let coverage = parent.livePoints ?? coverage
                let place = TreeMap.recentrePlacement(coverage: coverage,
                                                      mapHeight: mapHeight)
                if abs(lift.constant - place.lift + foot) > 1 { lift.constant = place.lift - foot }
                let alpha = parent.snackOver ? 0 : place.alpha
                if let view = recentreView, abs(view.alpha - alpha) > 0.01 {
                    view.alpha = alpha
                    view.isUserInteractionEnabled = alpha > 0.05
                }
            }

            // AND THE CAMERA HAS TO KNOW ABOUT THE SHEET TOO, which until
            // 2026-08-25 only the recentre button did. Tapping a tree centred it
            // in the map VIEW, and the bottom half of that view is behind the
            // sheet, so the pin you just tapped settled at the sheet's top edge
            // or under it (Hidde: "als ik op Muntje klik, pakt hij niet goed het
            // midden van Muntje van de kaart"). A content inset is what this is
            // for: MapLibre then treats the uncovered strip as the map, so every
            // camera move, the selection, the recentre and a search result all
            // land in the middle of what a person can actually see.
            //
            // Clamped at 55 percent, because at full height the sheet leaves a
            // sliver and an inset that large gives the camera almost no viewport
            // to aim into.
            // Capped at the HALF stop since 2026-10-10: above it the map is
            // moved as a layer (MapWithSheet.parallax), and an inset that also
            // grew would re-aim the camera on release, which is the jump that
            // made the drag feel clunky.
            let sheet = min(coverage, SheetHeight.half.points(in: mapHeight)) + foot
            // A TREE'S CARD COVERS WHAT IT COVERS (2026-12-24): its stop says 400
            // points and the card is about 200, so a pin in the middle of the
            // screen counted as covered and the map slid up under the finger.
            let bottom = parent.selected != nil && parent.sheetCoverage == .card
                ? min(sheet, TreeMap.cardCover(map.bounds.height)) : sheet
            // AND THE TOP (Hidde, 2026-11-04: the United States opened with
            // its north under the search field and chips). The same content
            // inset, measured from the controls floating over the map, so a
            // place is framed between them and the sheet. Capped at a third of
            // the map so a tall chip row cannot squeeze the viewport shut.
            let topCover = min(parent.topCover, map.bounds.height / 3)
            if abs(map.contentInset.bottom - bottom) > 1 || abs(map.contentInset.top - topCover) > 1 {
                // A TREE'S CARD RISING OR FALLING LEAVES THE MAP WHERE IT IS
                // (Hidde, 2026-11-27: "dan verspringt de hele kaart"). MapLibre
                // keeps its centre in the middle of the inset, so a new inset
                // slid every pin up by half the card's height. Here the
                // coordinate under the new middle is read first and kept there,
                // so nothing on screen moves; only a chosen pin the card now
                // covers is brought up into view.
                let holdStill = aimed && (parent.selected != nil || centred != nil
                    || (releasedAt.map { Date().timeIntervalSince($0) < 2 } ?? false))
                    && !(lastMove.map { Date().timeIntervalSince($0.at) < 4 } ?? false)
                let h = map.bounds.height
                let middle = CGPoint(x: map.bounds.midX, y: topCover + (h - topCover - bottom) / 2)
                let keep = map.convert(middle, toCoordinateFrom: map)
                map.contentInset = UIEdgeInsets(top: topCover, left: 0, bottom: bottom, right: 0)
                if holdStill {
                    map.setCenter(keep, zoomLevel: map.zoomLevel, animated: false)
                    if let sel = parent.selected {
                        let c = CLLocationCoordinate2D(latitude: sel.lat, longitude: sel.lng)
                        let at = map.convert(c, toPointTo: map)
                        if !map.bounds.contains(at) {
                            map.setCenter(c, zoomLevel: map.zoomLevel, animated: true)
                        } else if TreeMap.pinHidden(at, in: map.bounds.size, top: topCover, bottom: max(bottom, TreeMap.cardCover(h))) {
                            TreeMap.nudge(map, pin: at, into: TreeMap.openRect(map.bounds.size, top: topCover, bottom: max(bottom, TreeMap.cardCover(h))))
                        }
                    }
                }
                // The inset change just cancelled any camera flight; finish a
                // deliberate one into the new viewport (see lastMove).
                if let m = lastMove, Date().timeIntervalSince(m.at) < 4 {
                    travel(map, to: m.region)
                }
            }

            // AND NOW AIM, with an inset that is finally real.
            //
            // ONCE, and once more only if the first shot was taken before the
            // sheet had said anything. The sheet reports its height through the
            // environment while it is still settling, so the first layout pass
            // can arrive with no coverage at all and the real answer land a
            // frame later; aiming strictly once would take whichever came
            // first.
            //
            // It is NOT "aim until a finger moves the map", which is what this
            // said for an hour. Dragging the SHEET is not moving the map, so
            // every drag re-framed the camera under somebody's thumb, and a map
            // that jumps while you are reading the list under it is worse than
            // a map that opened slightly wrong.
            let box = parent.fitBox.map { [$0.sw.latitude, $0.sw.longitude, $0.ne.latitude, $0.ne.longitude] }
            let boxArrived = !userMoved && parent.fitsTrees
                && (box != aimedFitBox || map.bounds.size != aimedSize)
                && map.bounds.width > 1 && map.bounds.height > 1
            let hasTrees = parent.fitsTrees && !(parent.trees.isEmpty && parent.mine.isEmpty)
            let homeArrived = parent.focusIsHome && !aimedAtHome && !userMoved && parent.selected == nil
            guard boxArrived || homeArrived || TreeMap.shouldAim(userMoved: userMoved, aimed: aimed,
                                    selecting: parent.selected != nil,
                                    coverage: coverage, aimedCoverage: aimedCoverage,
                                    hasFix: parent.focusIsFix, aimedWithFix: aimedWithFix,
                                    hasTrees: hasTrees, aimedWithTrees: aimedWithTrees)
            else { return }
            aimedFitBox = box
            aimedSize = map.bounds.size
            aimedCoverage = coverage
            aimedWithFix = parent.focusIsFix
            aimedAtHome = parent.focusIsHome
            aimedWithTrees = hasTrees

            // The set, when the caller asked for the set. Padding on three
            // sides for air, and the sheet's own coverage under it so nothing
            // is fitted into the part nobody can see.
            // A NAMED box (a country's mainland) is aimed by arithmetic rather
            // than setVisibleCoordinateBounds, which on a map that has not
            // drawn yet answered France's 13 degrees with zoom 1.6, a view of
            // half the northern hemisphere (measured 2026-09-26).
            if parent.fitsTrees, let named = parent.fitBox {
                aimed = true
                let (centre, zoom) = TreeMap.fit(sw: named.sw, ne: named.ne,
                    in: CGSize(width: map.bounds.width - 88,
                               height: map.bounds.height - map.contentInset.bottom - 120))
                map.setCenter(centre, zoomLevel: zoom, animated: false)
                return
            }
            if parent.fitsTrees,
               let box = TreeMap.box(of: TreeMap.densest(parent.trees.map { CLLocationCoordinate2D(latitude: $0.lat, longitude: $0.lng) }
                                     + parent.mine.map { CLLocationCoordinate2D(latitude: $0.lat, longitude: $0.lng) })) {
                aimed = true
                // AIR ONLY. MapLibre's own header: "Camera edge insets are
                // formed as accumulation of map view's content insets and the
                // edge padding passed to the method." The sheet is already in
                // contentInset above, so adding it here again asked for 734
                // points of padding on a 667 point phone and pushed every pin
                // into a corner. This is the margin round the box and nothing
                // else; the top is deeper because the back button and the
                // title sit there.
                map.setVisibleCoordinateBounds(
                    box,
                    edgePadding: UIEdgeInsets(top: 76, left: 44, bottom: 44, right: 44),
                    animated: false)
                // A single tree fits to a box with no size, which MapLibre
                // answers with the deepest zoom it has: a doorstep. Back off to
                // the same opening shot every other one-tree map takes.
                if map.zoomLevel > 16.5 {
                    map.setCenter(map.centerCoordinate, zoomLevel: 15.5, animated: false)
                }
                return
            }

            guard let focus = parent.focus else { return }
            aimed = true
            map.setCenter(focus,
                          zoomLevel: TreeMap.zoom(forMeters: parent.spanMeters),
                          animated: false)
        }

        /// A finger on the map ends the aiming. `reason` tells us it was a
        /// person rather than one of our own setCenter calls, which is the
        /// whole distinction: without it the map would stop aiming the instant
        /// it aimed itself.
        func mapView(_ map: MLNMapView, regionWillChangeWith reason: MLNCameraChangeReason,
                     animated: Bool) {
            let byHand: MLNCameraChangeReason = [
                .gesturePan, .gesturePinch, .gestureRotate, .gestureZoomIn,
                .gestureZoomOut, .gestureOneFingerZoom, .gestureTilt,
            ]
            if !reason.intersection(byHand).isEmpty {
                userMoved = true
                // A finger ends any flight of ours still waiting to be redone: an
                // inset change in the next four seconds must not fly the map back
                // to where it opened (Réno-Valdieu reader, 2026-12-11).
                lastMove = nil
                // And the flight itself: from here the list follows the finger.
                flying = false
                // Next tick: this can arrive inside a camera update.
                if let f = parent.onUserMove { DispatchQueue.main.async { f() } }
            }
        }

        func mapView(_ map: MLNMapView, regionDidChangeAnimated animated: Bool) {
            // MapLibre places the pins itself at every zoom; this only folds a
            // spread pile whose zoom changed under it.
            if let style = map.style {
                MainActor.assumeIsolated {
                    MapLayers.redraw(on: style, zoom: map.zoomLevel, declutter: parent.declutter)
                    // The camera has landed on a pile somebody tapped: spread it.
                    if let key = pendingSpread {
                        pendingSpread = nil
                        MapLayers.spread(key, in: map, on: style, declutter: parent.declutter)
                    }
                }
            }
            // NOT while a tree is selected. Reporting then (tried 2026-10-20)
            // froze Hidde's phone on a pin tap: the sheet rising moves the
            // map's inset every frame, every move reported a region, and every
            // report rebuilt the list of trees in view under a card that does
            // not even show it. The Mac's simulator never felt it. The count
            // that read "No trees in view" after letting go is fixed by one
            // report at the moment of letting go instead (updateUIView).
            guard parent.selected == nil, !flying, let binding = parent.region else { return }
            let now = TreeMap.region(map.visibleCoordinateBounds)
            if let last = binding.wrappedValue {
                let a = CLLocation(latitude: last.center.latitude, longitude: last.center.longitude)
                let b = CLLocation(latitude: now.center.latitude, longitude: now.center.longitude)
                // Proportional to what you can SEE, not a flat 300 metres.
                // At street zoom 300 metres is most of the screen, so a pan
                // that visibly changed everything reported nothing and the list
                // stood still (Hidde, 2026-08-24).
                let visible = now.span.latitudeDelta * 111_000
                guard a.distance(from: b) > max(60, visible * 0.15)
                        || abs(last.span.latitudeDelta - now.span.latitudeDelta)
                            > now.span.latitudeDelta * 0.2
                else { return }
            }
            // NEXT TICK, NEVER THIS ONE.
            //
            // MapLibre calls this delegate synchronously from setCenter, and
            // settle() calls setCenter from updateUIView, so a direct write
            // here is a write to SwiftUI state in the middle of a SwiftUI
            // update: "Modifying state during view update, this will cause
            // undefined behavior", and the value is lost. Every camera move a
            // FINGER makes lands outside an update and was fine, which is why
            // this never showed until the map started re-aiming itself
            // (2026-09-03): the map flew from Amsterdam to Leuven and the list
            // under it went on describing Amsterdam, twenty-four trees and all.
            //
            // The hop costs one runloop turn, which nobody can see, and it is
            // the documented way out: let the update finish, then change the
            // state that starts the next one.
            DispatchQueue.main.async { binding.wrappedValue = now }
        }
    }
}

extension TreeMap.Coordinator: CLLocationManagerDelegate {
    /// Delivered on the main thread, where the manager was made, once at the
    /// start and again on every change of answer.
    nonisolated func locationManagerDidChangeAuthorization(_ m: CLLocationManager) {
        let status = m.authorizationStatus
        MainActor.assumeIsolated {
            permissionMapShowsDot(status == .authorizedWhenInUse || status == .authorizedAlways)
        }
    }
}

/// A map view that says when it has been laid out.
///
/// One override, and it is the difference between a camera that aims at the
/// trees and one that aims at the middle of a view half covered by a sheet. See
/// the note in makeUIView: a SwiftUI representable is updated when its inputs
/// change, and on most of these screens nothing changes after the first pass,
/// so `updateUIView` only ever sees a view with no size yet.
/// The map and the controls that sit over it, as siblings.
///
/// It exists for one reason: a subview of an MLNMapView is invisible to
/// VoiceOver and to XCUITest, because the map view publishes its own list of
/// accessibility elements and anything we add is not on it. See makeUIView.
final class MapWithControls: UIView {
    nonisolated deinit {}  // no MainActor hop on the way out: SheetDragClock in BottomSheet.swift says why
    let map = LaidOutMapView(frame: .zero, styleURL: MapStyle.url)

    init() {
        super.init(frame: .zero)
        map.frame = bounds
        map.autoresizingMask = [.flexibleWidth, .flexibleHeight]
        map.backgroundColor = MapStyle.ground(for: MapStyle.startStyle)
        addSubview(map)
        // Follow the phone into dark mode while the map is on screen, which is
        // what happens at sunset with Appearance set to Automatic. Setting
        // styleURL makes MapLibre reload, which fires didFinishLoading again,
        // which is where our own layers and their data go back on: see the
        // reload branch there, without which the trees would come back as an
        // empty map.
        registerForTraitChanges([UITraitUserInterfaceStyle.self]) { (view: MapWithControls, _) in
            view.followTheWindow()
        }
    }

    /// Once on screen the window's own look decides, in case the start guess
    /// was wrong (a phone that changed while the app was closed).
    override func didMoveToWindow() {
        super.didMoveToWindow()
        if window != nil { followTheWindow() }
    }

    private func followTheWindow() {
        let style = traitCollection.userInterfaceStyle
        guard style != .unspecified else { return }
        map.backgroundColor = MapStyle.ground(for: style)
        let wanted = MapStyle.url(for: style)
        if map.styleURL != wanted { map.styleURL = wanted }
    }

    required init?(coder: NSCoder) { fatalError("init(coder:) has not been implemented") }
}

final class LaidOutMapView: MLNMapView {
    nonisolated deinit {}  // no MainActor hop on the way out: SheetDragClock in BottomSheet.swift says why
    var onLayout: (() -> Void)?

    override func layoutSubviews() {
        super.layoutSubviews()
        onLayout?()
    }

    // NOT ON THE ACCESSIBILITY LIST: the compass and the credit button we hide.
    // MLNMapView is an accessibility container and hands both out from
    // accessibilityElement(at:) whatever their isHidden or isAccessibilityElement
    // says, so VoiceOver and every UI test met "Compass" and "About this map" on
    // each map screen as buttons that did nothing (ButtonWalk, CI from 2026-12-04,
    // release check 2026-12-08). The rest of MapLibre's list stays in its order.
    // MapHiddenControlsTests.
    //
    // AND THE SEARCHED PLACE'S NAME (2026-12-18): words on the map, nothing to
    // tap, yet MapLibre calls every annotation a button. VoiceOver read
    // "Aarhus, button" and appfit failed it as a control under 44 points. The
    // search bar and "11 trees in Aarhus" already say it.

    /// The annotation that writes the searched place's name (syncPlaceLabel).
    weak var placeName: MLNPointAnnotation?

    /// MapLibre's index of that name. Its annotations come right after the
    /// compass and the location dot, and until the name's view is drawn it
    /// lists a stand-in that only the title tells apart.
    private func placeNameIndex() -> Int? {
        guard let pin = placeName else { return nil }
        let last = min(super.accessibilityElementCount(), 2 + (annotations?.count ?? 0))
        guard last > 1 else { return nil }
        return (1..<last).first { i in
            let el = super.accessibilityElement(at: i)
            if let v = el as? MLNAnnotationView { return v.annotation === pin }
            return (el as? UIAccessibilityElement)?.accessibilityLabel == pin.title
        }
    }

    /// MapLibre's own indexes of what we leave out, ascending.
    private func hiddenIndexes() -> [Int] {
        var out: [Int] = []
        for control in [compassView as UIView, attributionButton as UIView] {
            let i = super.index(ofAccessibilityElement: control)
            if i != NSNotFound, i >= 0 { out.append(i) }
        }
        if let i = placeNameIndex() { out.append(i) }
        return out.sorted()
    }

    override func accessibilityElementCount() -> Int {
        max(0, super.accessibilityElementCount() - hiddenIndexes().count)
    }

    override func accessibilityElement(at index: Int) -> Any? {
        guard index >= 0, index < accessibilityElementCount() else { return nil }
        var i = index
        for skipped in hiddenIndexes() where skipped <= i { i += 1 }
        return super.accessibilityElement(at: i)
    }

    override func index(ofAccessibilityElement element: Any) -> Int {
        let obj = element as AnyObject
        if obj === compassView || obj === attributionButton { return NSNotFound }
        let i = super.index(ofAccessibilityElement: element)
        guard i != NSNotFound, i != placeNameIndex() else { return NSNotFound }
        return i - hiddenIndexes().filter { $0 < i }.count
    }
}

/// Where the style comes from. The same file the website renders, so a change to
/// the palette lands on both surfaces at once, which is the whole reason the map
/// moved off MapKit's closed basemap.
///
/// TWO FILES SINCE 2026-09-03, one per appearance. The app shipped with one, and
/// the first thing anybody in dark mode met was a cream-white map filling the
/// screen. It is also why the sheet over it was grey, the "Map" pill white and
/// the tree page's inset a lit stamp on a black page: every one of those is a
/// translucent material, and a material samples what is behind it, so a bright
/// map made four things bright. One cause, four symptoms.
///
/// Every map app that has a dark mode darkens the MAP: Google publish a night
/// style array, Apple Maps switches its own, and OpenFreeMap serve a dark style
/// over the same tiles we use. The dark file is generated from the light one by
/// scripts/map_style_dark.py rather than kept by hand, because two styles
/// maintained separately drift and nobody opens the dark one in daylight.
enum MapStyle {
    static let light = URL(string: "https://ancienttrees.app/assets/map-style.json")!
    static let dark = URL(string: "https://ancienttrees.app/assets/map-style-dark.json")!

    static func url(for style: UIUserInterfaceStyle) -> URL {
        style == .dark ? dark : light
    }

    /// The one the first frame should wear. NOT UITraitCollection.current:
    /// at a cold start the map is made before the window carries the app's
    /// Appearance (Appearance.apply runs in a task), so that read said light,
    /// the light map loaded, and a moment later the dark one replaced it: the
    /// light flash at launch in the build 46 round (2026-11-30). The app's own
    /// choice first, else the phone's.
    @MainActor static var startStyle: UIUserInterfaceStyle {
        switch Appearance.stored {
        case .dark: return .dark
        case .light: return .light
        case .system: return UIScreen.main.traitCollection.userInterfaceStyle
        }
    }
    @MainActor static var url: URL { url(for: startStyle) }

    /// The map's own ground (the style's background layer), shown while the
    /// style loads so an empty map is never white on a dark screen.
    static func ground(for style: UIUserInterfaceStyle) -> UIColor {
        style == .dark ? UIColor(hex: 0x222528) : UIColor(hex: 0xF7F6F1)
    }
}

/// Everything the map draws, in one place: the sources, the layers and the
/// images. Kept out of the SwiftUI wrapper because it is style plumbing rather
/// than view logic, and because the offline work will need to call it too.
@MainActor
enum MapLayers {
    static let treeSource = "at-trees"
    static let treeLayer = "at-trees-pin"
    /// The tapped tree, drawn again on top and bigger: Apple Maps grows the
    /// pin it is showing in the sheet (recorded 2026-10-18).
    static let selectedLayer = "at-trees-selected"
    /// The same-spot stack's bubble, the one bubble left on this map.
    static let stackLayer = "at-cluster"
    /// Every tree as a dot, under the pins: what shows where a pin did not fit.
    static let dotLayer = "at-trees-dot"
    /// The dot: a moss disc of radius 4 in a 1.5 white ring, the website's
    /// PIN_SPEC dotRadius and dotRing (qa holds the two equal).
    static let dotRadius: CGFloat = 4
    static let dotRing: CGFloat = 1.5
    static let dotImageName = "at-dot"
    static let miniImageName = "at-dot-mini"
    /// Room around a dot, in points, before it counts as touching a pin or
    /// another dot: 3, the website's CLEAR margin (tree-pins-js.ts).
    static let dotClearance: CGFloat = 3
    /// Far out (below farZoom): the wider-spaced pins and the mini pins.
    static let farLayer = "at-trees-far"
    static let miniLayer = "at-trees-mini"
    /// A spread stack's pins, 36 points apart by design, so drawn on a layer
    /// that allows overlap: the dot rule would otherwise drop one of them.
    static let spreadLayer = "at-trees-spread"
    static let mineLayer = "at-mine-pin"
    /// The legs of a spread pile: thin lines from the real spot to each pin.
    static let legsSource = "at-stack-legs"
    static let legsLayer = "at-stack-legs-line"
    static let legsDot = "at-stack-legs-dot"
    static let idKey = "at_id"
    /// How many trees a stack's bubble stands for. NOT "point_count", which is
    /// MapLibre's own reserved cluster property: a feature carrying it makes
    /// the WHOLE source load as empty, silently, valid GeoJSON and all. That
    /// single word cost most of 2026-08-24. Proof: the same 974 features with
    /// the bubbles emitted as ordinary points render; with `point_count` on
    /// 284 of them, the source reports zero features and no error anywhere.
    static let countKey = "at_count"
    /// Tree or cluster, as a STRING. Every layer selects on this rather than on
    /// a number: with `at_count > 1` the bubbles never painted, and the same
    /// features with the same keys painted the moment the count was 1, which
    /// puts the fault in the numeric comparison rather than in the data.
    static let kindKey = "at_kind"
    // Every feature carries it, 1 for a single tree and n for a bubble, so no
    // layer ever has to ask whether a property is absent. `at_count == nil`
    // draws nothing at all: MapLibre gives its own `point_count` special
    // treatment in that comparison and an ordinary key none.

    private static let moss = UIColor(red: 0.20, green: 0.35, blue: 0.20, alpha: 1)
    /// Brand.ink, for the ring around a tree you added yourself. Every other
    /// colour on this map is spoken for: moss is ours, white is the ring every
    /// pin wears, blue is a ticket and gold is Plus. See photoPin.
    private static let ink = UIColor(red: 0.15, green: 0.19, blue: 0.12, alpha: 1)
    /// EVERYTHING THIS FILE REMEMBERS IS PER STYLE, and that is a correctness
    /// fix rather than tidiness. This app has several map views alive at once:
    /// the Map tab, My trees, a tree page's map, the pin picker.
    ///
    /// The image register learned this on 2026-08-28 and the rest of the state
    /// did not, so the same class of bug stayed live in five other statics
    /// until 2026-08-29 (Hidde, both days: "de kaart verliest nog steeds z'n
    /// pin als ik uitzoom"). Two ways it went wrong, both silent.
    ///
    /// `leaves` held "the trees", so opening a tree page, whose map draws one
    /// tree, replaced it for every map in the app. Going back and zooming out
    /// re-declutter the Map tab from that single tree, and the map emptied.
    /// Nothing redraws it, because the coordinator thinks it has already drawn
    /// what it was asked for.
    ///
    /// `writeCount` numbered the GeoJSON files, and each write deletes the one
    /// before it. Two maps sharing the counter therefore delete each other's
    /// file while the other's source is still reading it.
    ///
    /// A weak-keyed table rather than a dictionary of ObjectIdentifier: a
    /// dealloced style's key can be reused by a new object, and inheriting a
    /// dead map's cluster state is the same bug pointing the other way.
    final class StyleState {
        nonisolated deinit {}  // no MainActor hop on the way out: SheetDragClock in BottomSheet.swift says why
        var registered: Set<String> = []
        /// Every tree of OURS as a point feature, kept so a same-spot pile can
        /// be spread and folded without rebuilding any of this.
        var leaves: [MLNPointFeature] = []
        /// And every tree the person added themselves. Kept apart only so a
        /// change to one does not mean rebuilding the other; they are drawn
        /// in one source, so they collide with each other like any two pins.
        var mine: [MLNPointFeature] = []
        /// Whether the pins were last built with the dot rule on, and whether
        /// at or past stackZoom. See redraw().
        var lastDeclutter: Bool? = nil
        var lastNear: Bool? = nil
        /// The pile that is spread out right now, if any: its spot, where each
        /// of its trees is drawn while spread, and the zoom it was spread at.
        /// See stackSpots().
        var spreadKey: String? = nil
        var spreadCoords: [CLLocationCoordinate2D] = []
        var spreadZoom: Double = 0
        /// The identifier the live tree source currently carries. See apply().
        var liveSourceID = treeSource
        /// Which set of pin layers is on screen. See apply(): a redraw puts a
        /// new set on top and takes the old set away only once the new one
        /// has its points, so the pins never blink out in between.
        var gen = 0
        var retired: [(layers: [String], source: String)] = []
        var writeCount = 0
        /// The tree the sheet is showing, so a redraw keeps its pin big.
        var selectedID: String? = nil
        /// This style's own slot in the temporary directory.
        let seq: Int
        init(seq: Int) { self.seq = seq }
    }

    private static let states = NSMapTable<MLNStyle, StyleState>.weakToStrongObjects()
    private static var seq = 0

    /// The identifier a pin layer has on screen right now. The base names
    /// above stay the vocabulary; every redraw appends its generation.
    static func live(_ base: String, on style: MLNStyle) -> String {
        let st = state(for: style)
        return layerID(base, seq: st.seq, gen: st.gen)
    }

    /// THE STATE'S OWN NUMBER IN EVERY NAME (crash on build 41, 2026-11-20,
    /// iOS 27.2.1, data/crash-fixes.json): MapLibre threw from addLayer
    /// inside addTreeLayers during a pan. Its only throw there is a layer
    /// name the style already holds. The generation alone restarts at 0
    /// whenever this style's StyleState is made again (`states` holds the
    /// style weakly), while the last set of layers is still on the map, so a
    /// later redraw could reach a name already drawn. `seq` is new for every
    /// state, so a state made again never names a layer the old one made.
    nonisolated static func layerID(_ base: String, seq: Int, gen: Int) -> String {
        "\(base)#\(seq).\(gen)"
    }

    /// Adds a pin layer, taking away first any layer of that name the style
    /// still holds, so a name drawn twice redraws instead of ending the app
    /// with MapLibre's redundant-identifier exception (same crash as above).
    private static func addFresh(_ layer: MLNStyleLayer, on style: MLNStyle) {
        if let old = style.layer(withIdentifier: layer.identifier) {
            style.removeLayer(old)
        }
        style.addLayer(layer)
    }

    /// PLACE NAMES WIN OVER THE SMALL DOTS (Hidde, 2026-12-17, "Ja, bouw het",
    /// on Baarn and Munich with no town name on the map). MapLibre places the
    /// symbols of the top layer first, so dots drawn above the style's place
    /// labels took their room and the town's name went. Under the labels, a
    /// dot gives way to a town's name instead; the full pins stay above and
    /// still win. Where the dot rule is off every dot stays, so nothing moves.
    /// Android (TreeMapView.kt) and the website (circle dots never collide)
    /// keep the same order.
    static let placeNameLayers = ["label_other", "label_village", "label_town", "label_state",
                                  "label_city", "label_city_capital"]

    static let countryNames = ["label_country_1", "label_country_2", "label_country_3"]
    static let stateNames = ["label_state"]
    // A city-state's name is its country's too (Singapore).
    static let cityNames = ["label_other", "label_village", "label_town", "label_city",
                            "label_city_capital"] + countryNames

    /// THE NAME STANDS ONCE (2026-12-18: Germany read "Germany" twice, the
    /// style's own label under ours): while ours shows, the style leaves that
    /// one name out, and gets it back when ours goes. Android hideOwnName and
    /// the website's atPlaceLabel do the same.
    static func hideOwnName(_ name: String?, in own: [String], on style: MLNStyle, base: inout [String: NSPredicate]) {
        for id in cityNames + stateNames {
            guard let layer = style.layer(withIdentifier: id) as? MLNSymbolStyleLayer else { continue }
            let was = base[id] ?? layer.predicate ?? NSPredicate(value: true)
            base[id] = was
            if let name, own.contains(id) {
                layer.predicate = NSCompoundPredicate(andPredicateWithSubpredicates: [
                    was, NSPredicate(format: "name_en != %@ AND name != %@", name, name)])
            } else {
                layer.predicate = was
            }
        }
    }

    private static func addFreshUnderPlaceNames(_ layer: MLNStyleLayer, on style: MLNStyle, declutter: Bool) {
        guard declutter,
              let lowest = placeNameLayers.lazy.compactMap({ style.layer(withIdentifier: $0) }).first else {
            addFresh(layer, on: style)
            return
        }
        if let old = style.layer(withIdentifier: layer.identifier) {
            style.removeLayer(old)
        }
        style.insertLayer(layer, below: lowest)
    }

    /// Points the big pin at one tree, or at none.
    static func select(_ id: String?, on style: MLNStyle) {
        let st = state(for: style)
        guard st.selectedID != id else { return }
        st.selectedID = id
        if let layer = style.layer(withIdentifier: live(selectedLayer, on: style)) as? MLNSymbolStyleLayer {
            layer.predicate = NSPredicate(format: "%K == %@", idKey, id ?? "")
        }
        // The small pin steps aside while its big one is drawn, or the two
        // read as a target (seen in the simulator, 2026-10-19).
        if let pins = style.layer(withIdentifier: live(treeLayer, on: style)) as? MLNSymbolStyleLayer {
            pins.predicate = pinPredicate(without: id)
        }
        if let far = style.layer(withIdentifier: live(farLayer, on: style)) as? MLNSymbolStyleLayer {
            far.predicate = pinPredicate(without: id)
        }
    }

    static func pinPredicate(without id: String?) -> NSPredicate {
        NSPredicate(format: "at_kind == 'tree' AND %K != %@", idKey, id ?? "")
    }

    private static func state(for style: MLNStyle) -> StyleState {
        if let s = states.object(forKey: style) { return s }
        seq += 1
        let s = StyleState(seq: seq)
        states.setObject(s, forKey: style)
        return s
    }

    private static func hasImage(_ name: String, on style: MLNStyle) -> Bool {
        state(for: style).registered.contains(name)
    }

    private static func noteImage(_ name: String, on style: MLNStyle) {
        state(for: style).registered.insert(name)
    }
    // There was a `mapRef` here, one shared weak pointer to "the map", and it
    // was removed on 2026-08-28 with the last thing that read it. A single
    // static naming one of four live map views is a bug waiting to be written
    // again: whoever loaded last won, and everything done through it was done
    // to the wrong map. Everything that needs a style is handed the style it
    // is drawing.

    static func install(on style: MLNStyle, declutter: Bool) {
        // A FRESH state for this style. A style loads once per map view, so
        // this is where a map starts remembering, and starting clean is what
        // keeps one map from inheriting another's.
        seq += 1
        states.setObject(StyleState(seq: seq), forKey: style)
        style.setImage(pin(colour: moss, glyph: nil), forName: "at-pin-default")
        style.setImage(minePin(), forName: "at-pin-mine")
        style.setImage(dotImage(radius: dotRadius, ring: dotRing), forName: dotImageName)
        style.setImage(dotImage(radius: CGFloat(miniRadius), ring: 1), forName: miniImageName)

        // The source is NEVER given MapLibre's own clustering options. They do
        // not work: see the note on cluster() below. We cluster ourselves and
        // hand this source the result, so from its point of view it is a plain
        // collection of points.
        //
        // No tree source here, and since 2026-08-29 no separate source for the
        // trees somebody added themselves either. They are features in the same
        // source now, so they land in the same grid and join the same counts
        // (Hidde: "zelfgemaakte bomen moeten gewoon mee clusteren met de
        // getallen als je uitzoomt"). A second source could never do that: a
        // clusterer only ever sees the points it was handed.
        //
        // apply() is the only place a source is ever made, because a source
        // that has already existed under this identifier does not load: see the
        // note there.
        // The legs of a spread pile, also UNDER the pins: each line ends inside
        // the pin it leads to, so the pin itself is where it stops. A source of
        // its own, so spreading never touches the tree source's keys.
        let legs = MLNShapeSource(identifier: legsSource, shape: nil, options: nil)
        style.addSource(legs)
        let legLine = MLNLineStyleLayer(identifier: legsLayer, source: legs)
        legLine.lineColor = NSExpression(forConstantValue: moss)
        legLine.lineWidth = NSExpression(forConstantValue: 1.5)
        legLine.predicate = NSPredicate(format: "leg == YES")
        style.addLayer(legLine)
        let legDot = MLNCircleStyleLayer(identifier: legsDot, source: legs)
        legDot.circleColor = NSExpression(forConstantValue: moss)
        legDot.circleRadius = NSExpression(forConstantValue: 3.5)
        legDot.predicate = NSPredicate(format: "leg == NO")
        style.addLayer(legDot)
    }

    /// `zoom` is the zoom the map is ACTUALLY at, handed in by the caller,
    /// which always has the map in scope.
    ///
    /// It used to ask a stored reference and fall back to 12 when that was not
    /// set yet, which is street level. So when the catalogue arrived before the
    /// map had finished attaching, every tree in the world was grouped into
    /// cells sized for a street while somebody was looking at a continent, and
    /// almost every pin fell on top of another and vanished. Hidde saw three
    /// clusters over Europe above a sheet reading "1,356 trees you can see"
    /// (2026-08-28), and it healed the moment he dragged the map, because a
    /// region change recomputes at the real zoom. That is exactly the shape of
    /// a wrong guess that corrects itself, which is the kind nobody can report
    /// and everybody sees.
    static func setTrees(_ trees: [Tree], on style: MLNStyle, declutter: Bool,
                         zoom: Double,
                         collected: Set<String> = [], favourites: Set<String> = []) {
        var features: [MLNPointFeature] = []
        for t in trees {
            let f = MLNPointFeature()
            f.coordinate = .init(latitude: t.lat, longitude: t.lng)
            f.title = t.shownName
            // The glyph is the SPECIES, always, not a generic tree icon: a
            // ginkgo pin looks like a ginkgo before you tap it. It works for
            // every tree, because every tree carries a species while only a
            // quarter carry a photograph.
            let colour = moss
            let seen = collected.contains(t.id)
            let ticket = t.paidEntry
            let loved = favourites.contains(t.id)
            let name = imageName(species: t.commonName, colour: colour)
                + (seen ? "-c" : "") + (ticket ? "-t" : "") + (loved ? "-f" : "")
            // Our own register of what has been added, rather than asking the
            // style whether it already has the image. That check drew exactly
            // ONE pin for eleven trees: whatever style.image(forName:) returns
            // for a name it has never seen, it is not reliably nil, so after the
            // first species every later icon name pointed at nothing and
            // MapLibre silently drew nothing. Found in a screenshot, not in a log.
            if !hasImage(name, on: style) {
                noteImage(name, on: style)
                style.setImage(pin(colour: colour,
                                   glyph: SpeciesGlyph.image(for: t.commonName),
                                   collected: seen, ticket: ticket, favourite: loved),
                               forName: name)
            }
            // Attributes must be values GeoJSON can hold: strings, numbers,
            // booleans. A UIColor in here made every feature invalid and the
            // map drew ONE pin for fourteen hundred trees, silently.
            f.attributes = [idKey: t.id, "icon": name,
                            countKey: 1, kindKey: "tree", "at_label": "",
                            // A tree you saved takes its full pin before any
                            // other and is never thinned out far away, so it is
                            // never the dot under a neighbour (Hidde, 2026-11-12;
                            // the website's city map does the same).
                            "pr": loved ? -200_000 : pinPriority(hasPhoto: t.photo != nil, saves: t.saves ?? 0),
                            "mini": t.mini == true && !loved]
            features.append(f)
        }
        state(for: style).leaves = features
        redraw(on: style, zoom: zoom, declutter: declutter, force: true)
    }

    /// Hand the style a fresh source built from these points.
    ///
    /// Two things here are not the obvious call, and both were measured on
    /// 2026-08-24 rather than reasoned about.
    ///
    /// First, the points go in as real GeoJSON, not as an
    /// MLNShapeCollectionFeature. Second, and this is the one that cost the
    /// afternoon, the source is CREATED from a file URL rather than having its
    /// `shape` assigned. Assigning `shape` draws nothing at all on this build:
    /// 974 features went in, all eight layers were present in the style, and
    /// `visibleFeatures` returned zero. The same 974 features handed to
    /// `MLNShapeSource(identifier:url:options:)` draw. No error is logged in
    /// either case.
    ///
    /// The file name is new every time because MapLibre caches a source's URL:
    /// rewriting the same path leaves the previous contents in place.
    private static func apply(_ features: [MLNPointFeature], on style: MLNStyle, declutter: Bool) {
        let st = state(for: style)
        var out: [[String: Any]] = []
        out.reserveCapacity(features.count)
        for f in features {
            let geom: [String: Any] = ["type": "Point",
                                       "coordinates": [f.coordinate.longitude, f.coordinate.latitude]]
            let props: [String: Any] = f.attributes
            out.append(["type": "Feature", "geometry": geom, "properties": props])
        }
        let doc: [String: Any] = ["type": "FeatureCollection", "features": out]
        guard let data = try? JSONSerialization.data(withJSONObject: doc) else { return }
        st.writeCount += 1
        // NAMED AFTER THIS STYLE. The counter used to be shared, so two live
        // maps numbered their files from one sequence and each deleted the
        // other's the moment it wrote its own, while the other's source was
        // still reading it.
        let file = FileManager.default.temporaryDirectory
            .appendingPathComponent("at-trees-\(st.seq)-\(st.writeCount).geojson")
        guard (try? data.write(to: file)) != nil else { return }

        // THE OLD PINS STAY UNTIL THE NEW ONES ARE DRAWN (Hidde, 2026-10-18:
        // "knipperende pins bij openen app voor het eerst"). This removed every
        // layer and the source, then added the new source, which MapLibre reads
        // from its file asynchronously: for a third of a second the map held
        // no pins at all. On first open that happens when the fresh feed
        // replaces the bundled trees, filmed frame by frame in the simulator.
        // Now the new set goes on top under the next generation's
        // identifiers, and the old set is retired once the new source reports
        // its points (or after a second, for an empty map). The double buffer
        // every map SDK's own docs give for swapping a GeoJSON source.
        let old = (layers: [stackLayer, dotLayer, miniLayer, treeLayer, farLayer, spreadLayer, selectedLayer, mineLayer]
                    .map { live($0, on: style) },
                   source: st.liveSourceID)
        st.retired.append(old)
        st.gen += 1
        // A NEW identifier as well as a new file. Re-adding a source under an
        // identifier the style has just seen leaves it holding nothing: the
        // file is read, no error is raised, and `features(matching:)` returns
        // zero. Measured, 2026-08-24.
        st.liveSourceID = "\(treeSource)-\(st.seq)-\(st.writeCount)"
        // NO FADE DURING THE SWAP (Hidde, 2026-11-08: "knipperende pins op map
        // app de eerste 10 seconde na download dan houdt t op"). The double
        // buffer above keeps the old pins until the new ones are drawn, but
        // MapLibre cross-fades symbols over 0.3 s: the new pins, identical and
        // on the same spots, fade in while the old ones they collide with fade
        // out, and the map dips once per swap. A fresh install swaps several
        // times in its first seconds (bundled catalogue, fresh feed, saves),
        // hence a few blinks and then calm. With placement transitions off the
        // new set takes the old set's places in one frame; they come back on
        // once the old set is gone (retireWhenDrawn), so a pan or a zoom still
        // fades pins in and out as before.
        style.performsPlacementTransitions = false
        let source = MLNShapeSource(identifier: st.liveSourceID, url: file, options: [:])
        style.addSource(source)
        addTreeLayers(on: style, source: source, declutter: declutter)
        retireWhenDrawn(st.liveSourceID, gen: st.gen, on: style, expecting: !features.isEmpty, tries: 0)
    }

    /// Takes the previous pin layers away once `source` holds its points.
    /// Only the newest redraw's check acts; an older one stops when a newer
    /// generation exists, because that one's check will clear everything.
    ///
    /// BY NAME, asked of the style each time, never a weak capture of the
    /// source object (Hidde, 2026-10-20, bubbles stacked on bubbles at
    /// Leusden). The style keeps the source but not the Swift object made for
    /// it, so the weak reference was already nil on the first check, the
    /// closure returned, and no old set of pins was ever taken away: every
    /// zoom level left its bubbles on the map under the next one's.
    private static func retireWhenDrawn(_ sourceID: String, gen: Int, on style: MLNStyle,
                                        expecting: Bool, tries: Int, settled: Bool = false) {
        DispatchQueue.main.asyncAfter(deadline: .now() + (settled ? 0.3 : 0.05)) { [weak style] in
            MainActor.assumeIsolated {
                guard let style else { return }
                let st = state(for: style)
                guard st.gen == gen else { return }
                if !settled {
                    let source = style.source(withIdentifier: sourceID) as? MLNShapeSource
                    let drawn = !expecting || !(source?.features(matching: nil).isEmpty ?? true)
                    // Loaded is not yet painted: MapLibre fades new symbols in
                    // over 0.3 s, so the old set waits that long, or the map
                    // shows only half-faded pins in between (seen in the
                    // simulator, 2026-10-20).
                    retireWhenDrawn(sourceID, gen: gen, on: style, expecting: expecting,
                                    tries: tries + 1, settled: drawn || tries >= 20)
                    return
                }
                for r in st.retired {
                    for id in r.layers {
                        if let layer = style.layer(withIdentifier: id) { style.removeLayer(layer) }
                    }
                    if let s = style.source(withIdentifier: r.source) { style.removeSource(s) }
                }
                st.retired = []
                // The swap is done: pans and zooms fade pins again (see apply).
                style.performsPlacementTransitions = true
                // The files no live source reads any more.
                let tmp = FileManager.default.temporaryDirectory
                for n in max(1, st.writeCount - 30)..<st.writeCount {
                    try? FileManager.default.removeItem(
                        at: tmp.appendingPathComponent("at-trees-\(st.seq)-\(n).geojson"))
                }
            }
        }
    }

    /// WHICH PINS SHOW: THE AIRBNB WAY (Hidde, 2026-10-24: "doe de Airbnb-manier
    /// overal: volledige pins voor wat past, kleine stippen voor de rest, nooit
    /// bubbels, een tik opent altijd de boom. Web en app.").
    ///
    /// Looked at that day (CONVENTIONS.md, "How close two pins have to be"):
    /// Airbnb never piles listings into a counted bubble at any zoom. It draws
    /// a ranked handful of full pins, small unlabelled dots for the rest, and
    /// zooming in draws more; a tap always opens a listing and nothing zooms
    /// for you. Google Maps draws every result pin, overlapping where it must.
    /// The counted bubbles this replaced (our own grid, 2026-08-24 to 10-24)
    /// were MapKit's default, and Hidde's verdict on them: "je wil ook niet
    /// nodeloos bubbels openklikken en je wil trouwens ook niet dat je altijd
    /// inzoomt bij bubbels klikken."
    ///
    /// So the source is a plain collection of every tree and MapLibre places
    /// the pins: a symbol layer that does not allow overlap drops a pin whose
    /// collision box meets one already placed, lowest `pr` first, and the dot
    /// layer underneath shows where it stood. A pin is 38 points across and
    /// this is the distance two centres must keep, so the padding round the
    /// icon is (pinDistance - 38) / 2. The website uses the same number
    /// (lib/map.ts PIN_DISTANCE; qa holds the two equal) and supercluster's
    /// own default is 40.
    static let pinDistance = 40.0
    /// From this zoom a same-spot stack is its bubble (stackSpots); below it
    /// the stack is one ordinary pin, because below it two pins a street
    /// apart would overlap anyway and the bubble would read as the
    /// clustering this map no longer does. The website's STACK_ZOOM.
    static let stackZoom = 14.0
    /// One world only, the website's WORLD_MIN_ZOOM (lib/map.ts): MapLibre
    /// Native always draws world copies, so the floor is what keeps a second
    /// world off the screen when somebody zooms all the way out. qa holds the
    /// two numbers equal (check_every_map_shows_one_world()).
    static let worldMinZoom = 1.5
    /// ZOOMED OUT, THE AIRBNB SPLIT (Hidde, 2026-11-03, design B): below this
    /// zoom, full pins at least farPinDistance apart and a mini pin for the
    /// trees the feed marks `mini`, the rest left out; from it in, every tree.
    /// The website's FAR_ZOOM, FAR_PIN_DISTANCE and MINI_RADIUS (lib/map.ts,
    /// which also decides which trees are mini); qa holds them equal.
    static let farZoom = 6.5
    static let farPinDistance = 90.0
    static let miniRadius = 3.0

    /// Which tree gets the full pin where two collide, lower first: one with
    /// a photograph before one without, and among equals the tree more
    /// readers saved to Want to go (Hidde, 2026-10-24: "i think photo and
    /// likes are the best way"; `saves` in the feed). Airbnb ranks by what
    /// you are likely to book; we rank by what is worth the walk. The same
    /// arithmetic as lib/map.ts pinPriority(); qa holds the two equal.
    nonisolated static func pinPriority(hasPhoto: Bool, saves: Int) -> Int {
        (hasPhoto ? 0 : 100_000) - min(max(0, saves), 99_999)
    }

    /// Hand the style every tree. Nothing here groups anything: MapLibre
    /// decides pin or dot at every zoom by itself (addTreeLayers), so a zoom
    /// costs no pass over the trees and a pan nothing at all. What this still
    /// does is fold a spread pile whose zoom changed under it (its pins stand
    /// a fixed number of points from the spot at the zoom they were spread
    /// at) and rebuild when the dot rule is switched.
    static func redraw(on style: MLNStyle, zoom: Double, declutter: Bool, force: Bool = false) {
        let st = state(for: style)
        let all = st.leaves + st.mine
        var force = force
        if st.spreadKey != nil && abs(zoom - st.spreadZoom) > 0.05 {
            clearSpread(on: style)
            force = true
        }
        let near = zoom >= stackZoom
        if !force && st.lastDeclutter == declutter && st.lastNear == near { return }
        st.lastDeclutter = declutter
        st.lastNear = near
        apply(stackSpots(all, on: style, declutter: declutter && near), on: style, declutter: declutter)
    }

    /// The key of a spot, to about a metre: what "the same place" means here.
    nonisolated static func spotKey(_ c: CLLocationCoordinate2D) -> String {
        String(format: "%.5f,%.5f", c.latitude, c.longitude)
    }

    /// TREES ON ONE SPOT (Hidde, 2026-10-15, the Ajuda dragon tree hidden
    /// under the jacarandas' pin): zoom in, then spread, Leaflet's spiderfy,
    /// as on the website's city map. CONVENTIONS.md, "Two trees on exactly the
    /// same spot".
    ///
    /// Two trees on one coordinate drew one pin on top of the other and the
    /// lower one could not be reached at all, and no zoom parts them. This
    /// pass runs over every tree: trees sharing a spot become one bubble with
    /// the count, the one bubble left on this map, or, when that pile is the
    /// one spread out, its trees at their spread positions.
    /// The legs back to the spot live in their own source (spread()).
    private static func stackSpots(_ features: [MLNPointFeature], on style: MLNStyle,
                                   declutter: Bool) -> [MLNPointFeature] {
        // Below stackZoom (or with the dot rule off) the first tree on a spot
        // stands for it: no bubble, and no second pin drawn over the first.
        guard declutter else { return spotHeads(features) }
        let st = state(for: style)
        var spots: [String: [Int]] = [:]
        var order: [String] = []
        for (i, f) in features.enumerated() where (f.attributes[kindKey] as? String) != "cluster" {
            let k = spotKey(f.coordinate)
            if spots[k] == nil { order.append(k) }
            spots[k, default: []].append(i)
        }
        var piled = Set<Int>()
        var extra: [MLNPointFeature] = []
        for k in order {
            guard let ix = spots[k], ix.count > 1 else { continue }
            piled.formUnion(ix)
            if st.spreadKey == k && st.spreadCoords.count == ix.count {
                for (n, i) in ix.enumerated() {
                    let f = features[i], moved = MLNPointFeature()
                    moved.coordinate = st.spreadCoords[n]
                    moved.title = f.title
                    moved.attributes = f.attributes
                    moved.attributes[kindKey] = "spread"
                    extra.append(moved)
                }
                continue
            }
            let shown = min(ix.count, 99)
            let icon = "at-cluster-\(shown)"
            if !hasImage(icon, on: style) {
                noteImage(icon, on: style)
                style.setImage(stackPin(count: shown), forName: icon)
            }
            let bubble = MLNPointFeature()
            bubble.coordinate = features[ix[0]].coordinate
            // THE SAME KEYS AS A LEAF, every one of them. A feature carrying a
            // subset of the others' properties made the whole source load as
            // empty: 974 features in, zero out, no error. Measured 2026-08-24.
            bubble.attributes = [countKey: ix.count, idKey: "",
                                 kindKey: "cluster", "at_label": String(ix.count),
                                 "icon": icon, "pr": 0]
            extra.append(bubble)
        }
        guard !piled.isEmpty else { return features }
        return features.enumerated().filter { !piled.contains($0.offset) }.map(\.element) + extra
    }

    /// Every feature, minus the trees under the first one on their spot.
    private static func spotHeads(_ features: [MLNPointFeature]) -> [MLNPointFeature] {
        var seen = Set<String>()
        return features.filter { f in
            guard (f.attributes[kindKey] as? String) != "cluster" else { return true }
            return seen.insert(spotKey(f.coordinate)).inserted
        }
    }

    /// The trees standing on the spot of a bubble.
    ///
    /// Never by comparing the tapped coordinate with a spot exactly: a feature
    /// read back from the map comes from its tiles, rounded to the tile grid,
    /// so at city zoom it misses the spot by more than a metre (measured
    /// 2026-10-15: the first tap only zoomed). So the nearest shared spot
    /// within fifty metres.
    static func spotMembers(at coordinate: CLLocationCoordinate2D,
                            on style: MLNStyle) -> [CLLocationCoordinate2D] {
        let st = state(for: style)
        var spots: [String: [CLLocationCoordinate2D]] = [:]
        for c in (st.leaves + st.mine).map(\.coordinate) { spots[spotKey(c), default: []].append(c) }
        var best: [CLLocationCoordinate2D] = []
        var bestDistance = 0.0005 * 0.0005
        for group in spots.values where group.count > 1 {
            let dLat = group[0].latitude - coordinate.latitude
            let dLon = (group[0].longitude - coordinate.longitude) * cos(coordinate.latitude * .pi / 180)
            let d = dLat * dLat + dLon * dLon
            if d < bestDistance { bestDistance = d; best = group }
        }
        return best
    }

    /// Spread the pile on `key` round its spot: two side by side, more on a
    /// circle from the top, a fixed number of points out at the zoom it is
    /// spread at (36, or 44 for three and more: a pin is 38 across).
    static func spread(_ key: String, in map: MLNMapView, on style: MLNStyle, declutter: Bool) {
        let st = state(for: style)
        let members = (st.leaves + st.mine).map(\.coordinate).filter { spotKey($0) == key }
        guard members.count > 1, let spot = members.first else { return }
        let n = members.count
        let r: CGFloat = n <= 2 ? 36 : 44
        let centre = map.convert(spot, toPointTo: map)
        var coords: [CLLocationCoordinate2D] = []
        var shapes: [MLNShape] = []
        for k in 0..<n {
            let a = n == 2 ? Double.pi * Double(k) : -Double.pi / 2 + Double(k) * 2 * Double.pi / Double(n)
            let p = CGPoint(x: centre.x + r * CGFloat(cos(a)), y: centre.y + r * CGFloat(sin(a)))
            let c = map.convert(p, toCoordinateFrom: map)
            coords.append(c)
            var line = [spot, c]
            let leg = MLNPolylineFeature(coordinates: &line, count: 2)
            leg.attributes = ["leg": true]
            shapes.append(leg)
        }
        let dot = MLNPointFeature()
        dot.coordinate = spot
        dot.attributes = ["leg": false]
        shapes.append(dot)
        st.spreadKey = key
        st.spreadCoords = coords
        st.spreadZoom = map.zoomLevel
        (style.source(withIdentifier: legsSource) as? MLNShapeSource)?.shape =
            MLNShapeCollectionFeature(shapes: shapes)
        redraw(on: style, zoom: map.zoomLevel, declutter: declutter, force: true)
    }

    /// Fold a spread pile back into its bubble. A tap on the map does this.
    static func fold(on style: MLNStyle, zoom: Double, declutter: Bool) {
        guard state(for: style).spreadKey != nil else { return }
        clearSpread(on: style)
        redraw(on: style, zoom: zoom, declutter: declutter, force: true)
    }

    private static func clearSpread(on style: MLNStyle) {
        let st = state(for: style)
        st.spreadKey = nil
        st.spreadCoords = []
        (style.source(withIdentifier: legsSource) as? MLNShapeSource)?.shape =
            MLNShapeCollectionFeature(shapes: [])
    }

    /// Everything drawn from the tree source. Separate from install() because
    /// the source itself is now born in setTrees, and these have to be rebuilt
    /// with it.
    private static func addTreeLayers(on style: MLNStyle, source trees: MLNShapeSource,
                                      declutter: Bool) {
        // EVERY TREE THAT FITS AS A DOT, under the pins: Airbnb's mini-pins.
        // A SYMBOL layer that may not overlap, under the pin layers, so
        // MapLibre places the pins first and then drops every dot that would
        // touch a pin or another dot (dotClearance apart); a tree whose dot
        // did not fit is drawn once a zoom makes room. Until 2026-11-20 this
        // was a circle layer, which never collides, and a dot could sit half
        // under a neighbour's pin (Hidde, on Baarn: "je sommige pins niet ziet
        // omdat andere eroverheen gaat"). The website does the same
        // (tree-pins-js.ts); data/map-parity.json. Where the dot rule is off
        // (a tree's page, a walk, the picker) every dot stays.
        func dotLayerFor(_ id: String, image: String) -> MLNSymbolStyleLayer {
            let l = MLNSymbolStyleLayer(identifier: live(id, on: style), source: trees)
            l.iconImageName = NSExpression(forConstantValue: image)
            l.iconAllowsOverlap = NSExpression(forConstantValue: !declutter)
            l.iconIgnoresPlacement = NSExpression(forConstantValue: false)
            l.iconPadding = NSExpression(forConstantValue: dotClearance)
            l.symbolSortKey = NSExpression(forKeyPath: "pr")
            l.iconAnchor = NSExpression(forConstantValue: "center")
            return l
        }
        let dots = dotLayerFor(dotLayer, image: dotImageName)
        dots.predicate = NSPredicate(format: "at_kind == 'tree' OR at_kind == 'mine'")
        // Far out, a mini pin for the trees the feed marks and nothing for the
        // rest (farZoom). Your own trees are never thinned: they stay dots.
        if declutter {
            dots.minimumZoomLevel = Float(farZoom)
            let mini = dotLayerFor(miniLayer, image: miniImageName)
            mini.predicate = NSPredicate(format: "(at_kind == 'tree' AND mini == YES) OR at_kind == 'mine'")
            mini.maximumZoomLevel = Float(farZoom)
            addFreshUnderPlaceNames(mini, on: style, declutter: declutter)
        }
        addFreshUnderPlaceNames(dots, on: style, declutter: declutter)

        // THE PIN, placed by MapLibre: see pinDistance. Overlap is allowed
        // only where the dot rule is off (a tree's page, a walk, the picker).
        func place(_ layer: MLNSymbolStyleLayer) {
            layer.iconImageName = NSExpression(forKeyPath: "icon")
            layer.iconAllowsOverlap = NSExpression(forConstantValue: !declutter)
            layer.iconIgnoresPlacement = NSExpression(forConstantValue: false)
            layer.iconPadding = NSExpression(forConstantValue: (pinDistance - 38) / 2)
            layer.symbolSortKey = NSExpression(forKeyPath: "pr")
            layer.iconAnchor = NSExpression(forConstantValue: "center")
        }
        let pins = MLNSymbolStyleLayer(identifier: live(treeLayer, on: style), source: trees)
        place(pins)
        pins.predicate = pinPredicate(without: state(for: style).selectedID)
        if declutter {
            // The same pins, spaced wider, below farZoom.
            pins.minimumZoomLevel = Float(farZoom)
            let farPins = MLNSymbolStyleLayer(identifier: live(farLayer, on: style), source: trees)
            place(farPins)
            farPins.iconPadding = NSExpression(forConstantValue: (farPinDistance - 38) / 2)
            farPins.predicate = pins.predicate
            farPins.maximumZoomLevel = Float(farZoom)
            addFresh(pins, on: style)
            addFresh(farPins, on: style)
        } else {
            addFresh(pins, on: style)
        }

        let spread = MLNSymbolStyleLayer(identifier: live(spreadLayer, on: style), source: trees)
        spread.iconImageName = NSExpression(forKeyPath: "icon")
        spread.iconAllowsOverlap = NSExpression(forConstantValue: true)
        spread.iconAnchor = NSExpression(forConstantValue: "center")
        spread.predicate = NSPredicate(format: "at_kind == 'spread'")
        addFresh(spread, on: style)

        // Matches nothing until a tree is selected; select(_:on:) aims it.
        let chosen = MLNSymbolStyleLayer(identifier: live(selectedLayer, on: style), source: trees)
        chosen.iconImageName = NSExpression(forKeyPath: "icon")
        chosen.iconAllowsOverlap = NSExpression(forConstantValue: true)
        chosen.iconAnchor = NSExpression(forConstantValue: "center")
        chosen.iconScale = NSExpression(forConstantValue: 1.5)
        chosen.predicate = NSPredicate(format: "%K == %@", idKey, state(for: style).selectedID ?? "")
        addFresh(chosen, on: style)
        if declutter {
            // THE SAME-SPOT STACK'S BUBBLE. A SYMBOL layer with a rendered
            // image, not a circle layer plus a text layer. Two days went into
            // the circle-and-text pair and it never painted a single bubble;
            // worse, once any feature matched it, the whole source stopped
            // rendering, leaves included, with no error anywhere. Symbol
            // layers reading `icon` are the one thing on this map that has
            // always worked, so the count is drawn into the image.
            let bubble = MLNSymbolStyleLayer(identifier: live(stackLayer, on: style), source: trees)
            bubble.predicate = NSPredicate(format: "at_kind == 'cluster'")
            bubble.iconImageName = NSExpression(forKeyPath: "icon")
            bubble.iconAllowsOverlap = NSExpression(forConstantValue: true)
            bubble.iconAnchor = NSExpression(forConstantValue: "center")
            addFresh(bubble, on: style)
        }

        // YOURS, LAST, so a tree you added sits on top of ours where they
        // overlap. It reads the same `icon` key as everything else on this
        // source: PER FEATURE, not one image for all of them, because a tree
        // you added wears YOUR photograph (Hidde, 2026-08-27: "kunnen we my
        // trees de foto in het icoontje geven aangezien je m alleen kan
        // toevoegen door een foto"). It is the only pin on this map that can
        // be a picture of the actual tree rather than a drawing of its species.
        //
        // Placed like every other pin, and first: your own photograph is the
        // one pin on this map that is a picture of the actual tree.
        let minePins = MLNSymbolStyleLayer(identifier: live(mineLayer, on: style), source: trees)
        place(minePins)
        minePins.predicate = NSPredicate(format: "at_kind == 'mine'")
        addFresh(minePins, on: style)
    }

    static func setMine(_ mine: [(id: UUID, lat: Double, lng: Double, name: String, photo: UIImage?)],
                        on style: MLNStyle, declutter: Bool, zoom: Double) {
        let features = mine.map { m -> MLNPointFeature in
            let f = MLNPointFeature()
            f.coordinate = .init(latitude: m.lat, longitude: m.lng)
            f.title = m.name
            // One image per sighting when it has a photograph, and the shared
            // drawn pin when it does not. Registered under the sighting's own
            // id, so replacing a photograph replaces the pin.
            var icon = "at-pin-mine"
            if let photo = m.photo {
                icon = "at-pin-mine-" + m.id.uuidString
                if !hasImage(icon, on: style) {
                    noteImage(icon, on: style)
                    style.setImage(photoPin(photo), forName: icon)
                }
            }
            // EXACTLY THE SAME KEYS AS EVERY OTHER FEATURE ON THIS SOURCE.
            // Not a style rule: a feature carrying a subset of the others'
            // properties makes the whole source load as empty, 974 features in
            // and zero out with no error anywhere (see cluster()). That is why
            // a tree of yours carries `at_count` it has no use
            // for, and it is why moving these into the shared source was a
            // one-line change away from emptying the entire map.
            f.attributes = [idKey: m.id.uuidString, "icon": icon,
                            countKey: 1,
                            kindKey: "mine", "at_label": "", "pr": -1]
            return f
        }
        state(for: style).mine = features
        redraw(on: style, zoom: zoom, declutter: declutter, force: true)
    }

    /// The shape per species name, worked out once (4,000 trees, a few
    /// hundred names, about fifteen shapes).
    private static var shapeOf: [String: String] = [:]

    private static func imageName(species: String, colour: UIColor) -> String {
        var r: CGFloat = 0, g: CGFloat = 0, b: CGFloat = 0, a: CGFloat = 0
        colour.getRed(&r, green: &g, blue: &b, alpha: &a)
        let hex = String(format: "%02X%02X%02X", Int(r * 255), Int(g * 255), Int(b * 255))
        // By the species' SHAPE (SpeciesIcons.archetype): the pin is the
        // shape in a circle, so every oak shares one image. It was one image
        // per species name, a few hundred drawn on the main thread whenever a
        // new feed brought new names, which is the hold Hidde felt coming
        // back to the app (2026-11-05: "dan heeft de app even nodig").
        let shape = shapeOf[species] ?? {
            let k = SpeciesIcons.archetype(for: species)
            shapeOf[species] = k
            return k
        }()
        return "at-pin-\(hex)-\(shape)"
    }

    /// One pin, drawn once per species-and-colour and then cached by the style.
    /// A filled circle with a white ring and the species silhouette knocked out
    /// of it in white, which is the website's pin translated into a bitmap.
    /// A pin, and whether you have already stood in front of that tree.
    ///
    /// Three states existed on this map and only two of them looked different:
    /// a tree you added yourself has always had its own pin, and one of OURS
    /// that you had collected was drawn exactly like one you had never seen
    /// (Hidde, 2026-08-24: "mss met een ander pin vertoning voor collected en
    /// toegevoegd"). The mark is a small white disc with a check, bottom right,
    /// which is where Google Maps hangs its saved-place flag and what the
    /// Collected control in this app already uses as its symbol.
    /// One corner's white disc, with the website's small shadow (.pin-fav,
    /// .pin-got, .pin-ticket: 0 1px 3px at 30%), so a corner reads as its own
    /// mark on the solid pin rather than a bite out of it (2026-11-12).
    private static func cornerDisc(_ r: CGRect) {
        let ctx = UIGraphicsGetCurrentContext()
        ctx?.saveGState()
        ctx?.setShadow(offset: CGSize(width: 0, height: 0.75), blur: 2,
                       color: UIColor(red: 0.1, green: 0.1, blue: 0.08, alpha: 0.35).cgColor)
        UIColor.white.setFill()
        UIBezierPath(ovalIn: r).fill()
        ctx?.restoreGState()
    }

    /// A dot as an image, for the dot layers: a moss disc in a white ring.
    static func dotImage(radius: CGFloat, ring: CGFloat) -> UIImage {
        let d = (radius + ring) * 2
        return UIGraphicsImageRenderer(size: .init(width: d, height: d)).image { _ in
            UIColor.white.setFill()
            UIBezierPath(ovalIn: .init(x: 0, y: 0, width: d, height: d)).fill()
            moss.setFill()
            UIBezierPath(ovalIn: .init(x: ring, y: ring, width: radius * 2, height: radius * 2)).fill()
        }
    }

    private static func pin(colour: UIColor, glyph: UIImage?, collected: Bool = false,
                            ticket: Bool = false, favourite: Bool = false) -> UIImage {
        let d: CGFloat = 38
        return UIGraphicsImageRenderer(size: .init(width: d, height: d)).image { _ in
            colour.setFill()
            UIBezierPath(ovalIn: .init(x: 2, y: 2, width: d - 4, height: d - 4)).fill()
            UIColor.white.setStroke()
            let ring = UIBezierPath(ovalIn: .init(x: 2.5, y: 2.5, width: d - 5, height: d - 5))
            ring.lineWidth = 3
            ring.stroke()
            if let glyph {
                let s: CGFloat = 20
                glyph.withTintColor(.white, renderingMode: .alwaysOriginal)
                    .draw(in: .init(x: (d - s) / 2, y: (d - s) / 2, width: s, height: s))
            }
            if ticket {
                // A TICKET, bottom left, a little bigger than the collected
                // tick (Hidde, 2026-08-24: "een ticket icoon op de boom zoals
                // de vink als je m hebt gezien maar iets groter"). Blue, not
                // gold: gold is the Plus colour everywhere else in this app,
                // and sharing it made a ticket read as one of our paid
                // features (Hidde, 2026-08-25: "omdat je die ticket nu
                // dezelfde kleur hebt gegeven als plus, lijkt het alsof dat
                // samenhoort... ik wil die tickets licht donkerblauw of zo").
                // What the 08-24 note above was right about stands: it is a
                // condition on the visit rather than a thing you have done,
                // so it is not moss either. Left, so a tree can wear both.
                //
                // APPLE'S OWN GLYPH, not one of ours. The first version was a
                // hand-drawn stub with a notch out of each side, and Hidde's
                // verdict was the right one: "het ticket icoon silhouet zelf
                // is niet goed, kies een andere meer standaard benchmark
                // convention, nobody understands this" (2026-08-25). A symbol
                // invented for a 17 point circle is a symbol nobody has been
                // trained on, and this project's own rule is to take the
                // published asset wherever one exists. `ticket.fill` is what
                // Wallet and every Apple surface use for exactly this, so it
                // arrives already learned.
                // 15 like the other two corners since 2026-11-12 (it was 17,
                // "a little bigger than the tick"; Hidde asked for all three
                // corners in one style).
                let b: CGFloat = 15
                let r = CGRect(x: 1, y: d - b - 1, width: b, height: b)
                cornerDisc(r)
                let blue = UIColor(red: 0.18, green: 0.42, blue: 0.66, alpha: 1)
                if let glyph = UIImage(systemName: "ticket.fill")?
                    .withConfiguration(UIImage.SymbolConfiguration(pointSize: 7,
                                                                   weight: .bold))
                    .withTintColor(blue, renderingMode: .alwaysOriginal) {
                    let s = glyph.size
                    glyph.draw(in: CGRect(x: r.midX - s.width / 2,
                                          y: r.midY - s.height / 2,
                                          width: s.width, height: s.height))
                } else {
                    blue.setFill()
                    UIBezierPath(ovalIn: r.insetBy(dx: 4, dy: 4)).fill()
                }
            }
            if favourite {
                // TOP RIGHT, because the other two corners are taken: the
                // ticket sits bottom left and the collected tick bottom right,
                // and a tree can wear all three at once. MOSS since 2026-11-12
                // (Hidde: "trek ze allemaal eens naar de ticket stijl"): every
                // corner is a white disc with a filled icon in colour, moss for
                // what you did, blue for the place. It was red from the heart
                // it used to be; the saved bookmark on the cards is moss.
                let b: CGFloat = 15
                let r = CGRect(x: d - b - 1, y: 1, width: b, height: b)
                cornerDisc(r)
                if let mark = UIImage(systemName: "bookmark.fill")?
                    .withConfiguration(UIImage.SymbolConfiguration(pointSize: 7,
                                                                   weight: .bold))
                    .withTintColor(moss, renderingMode: .alwaysOriginal) {
                    let sz = mark.size
                    mark.draw(in: CGRect(x: r.midX - sz.width / 2,
                                         y: r.midY - sz.height / 2,
                                         width: sz.width, height: sz.height))
                } else {
                    moss.setFill()
                    UIBezierPath(ovalIn: r.insetBy(dx: 4, dy: 4)).fill()
                }
            }
            if collected {
                // A FILLED tick, Apple's checkmark.circle.fill, so it weighs
                // what the bookmark and the ticket weigh (2026-11-12; a drawn
                // line tick read thin beside them). Same white disc.
                let b: CGFloat = 15
                let r = CGRect(x: d - b - 1, y: d - b - 1, width: b, height: b)
                cornerDisc(r)
                if let tick = UIImage(systemName: "checkmark.circle.fill")?
                    .withConfiguration(UIImage.SymbolConfiguration(pointSize: 10,
                                                                   weight: .bold))
                    .withTintColor(moss, renderingMode: .alwaysOriginal) {
                    let sz = tick.size
                    tick.draw(in: CGRect(x: r.midX - sz.width / 2,
                                         y: r.midY - sz.height / 2,
                                         width: sz.width, height: sz.height))
                } else {
                    moss.setFill()
                    UIBezierPath(ovalIn: r.insetBy(dx: 3, dy: 3)).fill()
                }
            }
        }
    }

    /// A same-spot stack's bubble with its number already drawn in. Moss,
    /// white ring, white figure, and ONE SIZE whatever the count (Hidde,
    /// 2026-10-04: "doordat de ballen groter worden zie je bijna geen kaart
    /// meer"); the website draws the same 30 (lib/map.ts STACK_RADIUS).
    private static func stackPin(count: Int) -> UIImage {
        let d: CGFloat = 32
        let size = CGSize(width: d, height: d)
        return UIGraphicsImageRenderer(size: size).image { ctx in
            let rect = CGRect(origin: .zero, size: size).insetBy(dx: 2, dy: 2)
            moss.setFill()
            UIColor.white.setStroke()
            let path = UIBezierPath(ovalIn: rect)
            path.lineWidth = 3
            path.fill()
            path.stroke()
            let text = "\(count)"
            let font = UIFont.systemFont(ofSize: d * 0.42, weight: .bold)
            let attrs: [NSAttributedString.Key: Any] = [
                .font: font, .foregroundColor: UIColor.white,
            ]
            let bounds = (text as NSString).size(withAttributes: attrs)
            (text as NSString).draw(
                at: CGPoint(x: (size.width - bounds.width) / 2,
                            y: (size.height - bounds.height) / 2),
                withAttributes: attrs)
            _ = ctx
        }
    }

    /// A tree of your own: the same pin as ours, INVERTED.
    ///
    /// It used to be a white disc with a moss dot in it, which is the shape
    /// every map uses for "a point" and says nothing about trees (Hidde,
    /// 2026-08-24: "het icoontje van een zelf toegevoegde boom is ook gek").
    /// Same size, same ring, same silhouette as ours; white where ours is moss
    /// and moss where ours is white. One family, and you can see at a glance
    /// which ones are yours without a badge explaining it.
    /// YOUR photograph, in the pin, behind a dark ring.
    ///
    /// NOT GOLD, and that was a real mistake rather than a preference. Gold
    /// means paid-by-us everywhere in this app (DECISIONS.md, 2026-08-25, which
    /// is also why the ticket mark left gold for blue), so a gold ring around
    /// somebody's own free contribution says the opposite of what it means. The
    /// fresh-eyes reviewer caught it the same day it shipped; Hidde's answer
    /// was "doe maar een andere kleur, als het maar herkenbaar is".
    ///
    /// Ink, because every other colour on this map is spoken for: moss is ours,
    /// white is the ring every pin wears, blue is a ticket, gold is Plus, red is
    /// the heart. A dark ring also reads as a frame around a photograph, which
    /// is what this is.
    ///
    /// The picture is drawn as a circle rather than a square, so it reads as a
    /// pin at a glance rather than as a photograph pasted on the map, which is
    /// what Google Maps does with a contributed image and Strava with a segment
    /// photograph.
    private static func photoPin(_ image: UIImage) -> UIImage {
        // THE SAME GEOMETRY AS pin(), rectangle for rectangle, and that is
        // the third time this has been asked for (Hidde, 2026-08-28: "het icoon
        // van mijn boom met de foto is groter dan de rest", and again on
        // 08-29). The first answer only matched the CANVAS: both images are
        // 38 points, and inside them ours drew a 34 point disc while this one
        // filled the whole 38, so on screen a tree of yours still stood a
        // couple of points wider than every tree beside it. A canvas nobody can
        // see is not the size anybody was talking about.
        //
        // So the numbers below are pin()'s numbers and nothing else: the same
        // (2, 2, 34, 34) body, the same ring stroked at (2.5, 2.5, 33, 33) with
        // the same width, which puts the outer edge of both at exactly the same
        // radius. Change one and change the other.
        let d: CGFloat = 38
        let body = CGRect(x: 2, y: 2, width: d - 4, height: d - 4)
        return UIGraphicsImageRenderer(size: .init(width: d, height: d)).image { ctx in
            // A white disc under the photograph, so one with a pale edge still
            // has a rim against a pale map.
            UIColor.white.setFill()
            UIBezierPath(ovalIn: body).fill()

            ctx.cgContext.saveGState()
            UIBezierPath(ovalIn: body).addClip()
            // ASPECT FILL, so a portrait photograph is not squeezed into a
            // circle: scale by the SHORT side and centre what is left over.
            let scale = max(body.width / image.size.width, body.height / image.size.height)
            let w = image.size.width * scale, h = image.size.height * scale
            image.draw(in: CGRect(x: body.midX - w / 2, y: body.midY - h / 2, width: w, height: h))
            ctx.cgContext.restoreGState()

            // Ink where ours is white, which is the whole of how you tell them
            // apart now that they are the same size.
            ink.setStroke()
            let ring = UIBezierPath(ovalIn: .init(x: 2.5, y: 2.5, width: d - 5, height: d - 5))
            ring.lineWidth = 3
            ring.stroke()
        }
    }

    private static func minePin() -> UIImage {
        let d: CGFloat = 38
        return UIGraphicsImageRenderer(size: .init(width: d, height: d)).image { _ in
            UIColor.white.setFill()
            UIBezierPath(ovalIn: .init(x: 2, y: 2, width: d - 4, height: d - 4)).fill()
            moss.setStroke()
            let ring = UIBezierPath(ovalIn: .init(x: 2.5, y: 2.5, width: d - 5, height: d - 5))
            ring.lineWidth = 3
            ring.stroke()
            if let glyph = SpeciesGlyph.image(for: "") {
                let sz: CGFloat = 20
                glyph.withTintColor(moss, renderingMode: .alwaysOriginal)
                    .draw(in: .init(x: (d - sz) / 2, y: (d - sz) / 2, width: sz, height: sz))
            }
        }
    }
}

/// Back to yourself. MKUserTrackingButton was Apple's control and every iOS user
/// had used it in Maps; MapLibre has no equivalent, so this is the same idea in
/// the same place, drawn to match. Without it there is no way back to yourself
/// once you have panned away, which on a map whose whole premise is "near you"
/// is the one control you cannot leave out.
final class RecentreButton: UIButton {
    nonisolated deinit {}  // no MainActor hop on the way out: SheetDragClock in BottomSheet.swift says why
    private weak var map: MLNMapView?
    private let onRefused: (() -> Void)?
    private let onCentre: (() -> Void)?
    /// Kept alive, because a CLLocationManager released mid-request takes its
    /// question with it and the system never shows the dialog.
    private let asker = CLLocationManager()

    init(map: MLNMapView, onRefused: (() -> Void)? = nil, onCentre: (() -> Void)? = nil) {
        self.map = map
        self.onRefused = onRefused
        self.onCentre = onCentre
        super.init(frame: .zero)
        // Brand.raised, not systemBackground (2026-11-26): at night that is
        // pure black, a black hole on the map. See Brand.raised.
        backgroundColor = UIColor(Brand.raised).withAlphaComponent(0.92)
        layer.cornerRadius = 10
        layer.shadowColor = UIColor.black.cgColor
        layer.shadowOpacity = 0.15
        layer.shadowRadius = 5
        layer.shadowOffset = CGSize(width: 0, height: 2)
        // UIColor(Brand.moss), not a second copy of the hex. A dynamic Color
        // survives that conversion, so this arrow follows the appearance the
        // way everything drawn in SwiftUI does; as a fixed mid green it was
        // 2.5:1 on the near-black button this control wears in the dark.
        tintColor = UIColor(Brand.moss)
        setImage(UIImage(systemName: "location.fill"), for: .normal)
        accessibilityLabel = String(localized: "Back to my location")
        accessibilityIdentifier = "map-recentre"
        addTarget(self, action: #selector(recentre), for: .touchUpInside)
    }

    required init?(coder: NSCoder) { fatalError("init(coder:) has not been implemented") }

    /// Back to you, AND north back to the top.
    ///
    /// Both, on one button, because that is what Hidde asked for and because
    /// they are the same wish: a map you have wandered and turned, put back the
    /// way it started. It used to TOGGLE tracking, so a second press left you
    /// wherever you had scrolled to and a turned map stayed turned.
    @objc private func recentre() {
        guard let map else { return }
        let status = CLLocationManager().authorizationStatus
        // NEVER ASKED IS NOT REFUSED (2026-10-08, after Hidde pressed this and
        // nothing happened). It went to the refused branch, whose sheet says
        // to open Settings, where an app that never asked has no Location row
        // to switch on. A first tap is the moment to ask, the way Apple Maps'
        // own location button does; the answer arrives at every manager,
        // LocationProvider's included, and the next tap centres.
        if status == .notDetermined {
            asker.requestWhenInUseAuthorization()
            return
        }
        guard status == .authorizedWhenInUse || status == .authorizedAlways else {
            // Never silence. A control that answers a tap with nothing is worse
            // than one that is not there, because the person tries it twice and
            // concludes the app is broken. Next tick, as below: pressed from the
            // Map tab this runs inside a view update, where SwiftUI drops the
            // change, so a second tap on Map answered nothing (2027-01-01).
            DispatchQueue.main.async { [onRefused] in onRefused?() }
            return
        }
        map.showsUserLocation = true
        map.setUserTrackingMode(.follow, animated: true)
        // Next tick: the Map tab presses this from inside a view update.
        DispatchQueue.main.async { [onCentre] in onCentre?() }
        if map.direction != 0 { map.setDirection(0, animated: true) }
    }
}

/// The species silhouettes as pin glyphs. SwiftUI draws them, ImageRenderer
/// turns them into a UIImage, and the result is cached because there are only
/// fifteen shapes and a map asks for them constantly.
/// @MainActor because ImageRenderer is. The local Debug build accepted the
/// nonisolated version and the iOS CI job did not: strict concurrency catches
/// what a permissive local build waves through, which is the whole reason that
/// job exists.
@MainActor
enum SpeciesGlyph {
    private static var cache: [String: UIImage] = [:]

    static func image(for commonName: String) -> UIImage? {
        // Keyed by SHAPE, not by name: a few hundred species share about
        // fifteen shapes, and each name drew its own copy (2026-11-05).
        let key = SpeciesIcons.archetype(for: commonName)
        if let hit = cache[key] { return hit }
        let renderer = ImageRenderer(content:
            SpeciesMark(species: commonName, color: .white)
                .frame(width: 22, height: 22))
        renderer.scale = UIScreen.main.scale
        guard let img = renderer.uiImage?.withRenderingMode(.alwaysTemplate) else { return nil }
        cache[key] = img
        return img
    }
}

extension UIColor {
    /// #RRGGBB from the feed. Returns nil rather than black on anything it does
    /// not understand, so a bad colour falls back to the default rather than
    /// painting a pin the colour of a hole in the map.
    convenience init?(hex: String?) {
        guard var h = hex?.trimmingCharacters(in: .whitespaces) else { return nil }
        if h.hasPrefix("#") { h.removeFirst() }
        guard h.count == 6, let v = UInt32(h, radix: 16) else { return nil }
        self.init(red: CGFloat((v >> 16) & 0xFF) / 255,
                  green: CGFloat((v >> 8) & 0xFF) / 255,
                  blue: CGFloat(v & 0xFF) / 255, alpha: 1)
    }
}
