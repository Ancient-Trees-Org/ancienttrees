// A tapped pin's tree page, grown out of its card on the map itself.
//
// THE ONE-SHEET REBUILD (Hidde, 2026-12-09: "its still rather clunky tbh",
// then "Ja, start verbouwing"). Google Maps and Apple Maps: the place card is
// the foot of one surface that follows the finger up and becomes the place's
// page; pulled down, it goes back into the card. Three earlier versions
// pushed a second screen and dressed the push up as a rise (a zoom
// transition, then a snapshot of the map with the pushed page sliding over
// it). Two screens always showed a seam: the push built the page only on
// release, so the finger let go and nothing moved for a moment, and the map
// under the page was a photograph of itself.
//
// So there is no push any more from a pin's card. The page is BUILT UNDER THE
// CARD the moment a pin is chosen, hidden, so it is ready before the finger
// moves; a swipe up on the card moves the page with the finger from the
// card's top; letting go springs it to the top or back down. The live map
// stays under it the whole time. Every way back (a pull from the top of the
// page, its back arrow) takes it down into the card again.
//
// Pages opened anywhere else (a list, Discover, a link) are still pushed:
// there is no card for them to grow out of.

import SwiftUI

/// Where the rising page stands. Shared by the sheet (which moves it with the
/// finger during a swipe up on the card) and the map tab (which draws it).
@Observable final class TreeRise {
    nonisolated deinit {}  // no MainActor hop on the way out: SheetDragClock in BottomSheet.swift says why
    /// The chosen tree, whose page waits built and hidden under its card.
    var tree: Tree?
    /// The page's top from the top of the screen; nil while it waits hidden.
    var top: CGFloat?
    /// The card's top as it stands, where every way down ends.
    var cardTop: CGFloat = 0
    /// True once the page has reached the top: from then it takes touches.
    var standing = false
    /// The risen page's own top row, handed up by the page (TreeDetail).
    var bar: AnyView?
    /// The chosen pin's sighting when the tree is one you added: its page is
    /// your own page (edit, merge), not ours.
    var mine: Sightings.Sighting?
    /// On its way down to the card. The tab bar comes back as the fall
    /// starts, not after the page has been hidden (Hidde, 2026-12-09: "duurt
    /// het vervolgens net te lang voor het menu er is").
    var falling = false
    /// The page covers the map: the tab bar stays away while it does.
    var covers: Bool { top != nil && !falling }
    /// Bumped by every rise and fall, so a fall that finishes after a new
    /// rise began does not hide the page under the finger.
    private var turn = 0

    /// The finger is moving the page (a swipe up on the card) and it is not
    /// yet open.
    var following: Bool { top != nil && !standing }

    /// From a swipe up on the card: the page's top under the finger.
    func follow(_ dy: CGFloat) {
        // The finger takes over from a rise or fall still moving: without a new
        // turn that move's end marked the page as standing, or hid it, half way
        // under the finger (2026-12-15).
        turn += 1
        if falling { falling = false }
        var t = Transaction(); t.disablesAnimations = true
        withTransaction(t) { top = max(0, cardTop + min(0, dy)) }
    }

    /// Up to the top, from wherever it stands (the card, or under the finger).
    func rise() {
        turn += 1
        falling = false
        let mine = turn
        if top == nil {
            // One frame at the card first, so the whole rise is seen.
            var t = Transaction(); t.disablesAnimations = true
            withTransaction(t) { top = cardTop }
        }
        DispatchQueue.main.async {
            guard mine == self.turn else { return }
            withAnimation(.spring(duration: 0.34, bounce: 0)) { self.top = 0 } completion: {
                if mine == self.turn { self.standing = true }
            }
        }
    }

    /// Down into the card, then hidden again (still built, for the next rise).
    func fall(duration: Double = 0.3) {
        turn += 1
        let mine = turn
        standing = false
        falling = true
        // EASED OUT TO A STOP, not a spring: a spring's tail creeps the last
        // few points for longer than the whole move before it, which is the
        // "last stretch feels clunky" (Hidde, 2026-12-09). Material's
        // emphasized decelerate, the curve a sheet uses to come to rest.
        withAnimation(.timingCurve(0.05, 0.7, 0.1, 1, duration: duration)) { top = cardTop } completion: {
            if mine == self.turn { self.top = nil; self.falling = false }
        }
    }

    /// At once, with no movement: the tree went (another pin, a closed card).
    func reset() {
        turn += 1
        standing = false
        falling = false
        top = nil
    }
}

/// The page itself, over the map, the sheet and the chrome floating on it.
struct TreeRiseLayer: View {
    @Bindable var rise: TreeRise
    let catalogue: Catalogue
    let origin: (lat: Double, lng: Double)?
    @State private var pull = PinPull()

    /// What a pull from the page's top does (ScrollPullHook).
    private func wire() {
        let rise = rise
        pull.onPull = { y in
            var tr = Transaction(); tr.disablesAnimations = true
            withTransaction(tr) { rise.top = y }
        }
        pull.onRelease = { y, v in
            if CardSwipe.closes(drag: y, velocity: v) {
                rise.fall(duration: 0.28)
            } else {
                withAnimation(.spring(duration: 0.26)) { rise.top = 0 }
            }
        }
    }

    var body: some View {
        GeometryReader { geo in
            if let t = rise.tree {
                let top = rise.top
                // 0 at the card, 1 a little way up: the page comes in over the
                // card in the first 60 points, so the card's name row and the
                // page's photograph never both show at full strength.
                let shown = top.map { max(0, min(1, (rise.cardTop - $0) / 60)) } ?? 0
                // Rounded while it rides over the map, square at the top.
                let corner = 16 * min(1, (top ?? geo.size.height) / 40)
                TreeDetail(tree: t, mine: rise.mine, catalogue: catalogue, origin: origin)
                    // THE HOME INDICATOR'S ROOM, GIVEN BACK (Hidde, 2026-12-28, seen
                    // on other people's iPhones: the three buttons drop too low
                    // and stay there). This layer ignores the safe area, so the
                    // page's bar stood 6 above the screen's edge, over the
                    // indicator, where the same page from a list has it at 40.
                    .safeAreaPadding(.bottom, UIApplication.shared.connectedScenes
                        .compactMap { ($0 as? UIWindowScene)?.keyWindow?.safeAreaInsets.bottom }.first ?? 0)
                    .environment(pull)
                    .onAppear { wire() }
                    // The page's own toolbar would bring the map's navigation
                    // bar back, an empty strip that handed every tap at the
                    // top to the photograph under it (2026-12-09).
                    .toolbar(.hidden, for: .navigationBar)
                    .environment(\.treePageShown, rise.standing || rise.following)
                    .environment(\.treeSheetClose, { rise.fall() })
                    .frame(width: geo.size.width, height: geo.size.height)
                    .clipShape(.rect(topLeadingRadius: corner, topTrailingRadius: corner))
                    .shadow(color: .black.opacity(0.12 * shown), radius: 10, y: -3)
                    // Hidden well below the screen while it waits, still laid
                    // out, so its photograph and maps are ready when it rises.
                    .offset(y: top ?? geo.size.height + 40)
                    .opacity(top == nil ? 0 : shown)
                    .allowsHitTesting(rise.standing)
                    .onChange(of: rise.standing, initial: true) { _, up in pull.canPull = up }
                    .accessibilityHidden(!rise.standing)
                    // A pull from the page's top takes it back down, as the
                    // card's own swipe down lets the tree go (CardSwipe).
                    .id(t.id)
                // ITS OWN BUTTONS ON THE MAP: back, share and report ride
                // the page, where Google Maps keeps a place's. Drawn here on
                // the layer, above the page: inside the page an overlay lost
                // every tap to the photograph under it (2026-12-09).
                if let bar = rise.bar, top != nil {
                    bar
                        .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .top)
                        .padding(.top, 4 + (UIApplication.shared.connectedScenes
                            .compactMap { ($0 as? UIWindowScene)?.keyWindow?.safeAreaInsets.top }.first ?? 0))
                        .offset(y: top ?? geo.size.height + 40)
                        .opacity(top == nil ? 0 : shown)
                        .allowsHitTesting(rise.standing)
                        .accessibilityHidden(!rise.standing)
                }
            }
        }
        .ignoresSafeArea()
    }
}

/// THE PULL DOWN RIDES THE PAGE'S OWN SCROLL GESTURE, as a map sheet's list
/// hands a pull at its top to the sheet (Apple Maps, Google Maps). A drag
/// gesture of our own beside the scroll view never heard the finger, and a
/// recogniser of our own took the taps from the page's buttons (2026-12-09,
/// both seen frame by frame). So: a marker inside the scroll content finds its
/// UIScrollView and listens to that view's own pan. At the top, pulled down,
/// the content is held still and the page follows the finger instead.
struct ScrollPullHook: UIViewRepresentable {
    let pull: PinPull

    func makeUIView(context: Context) -> Hook {
        let v = Hook()
        v.pull = pull
        v.isUserInteractionEnabled = false
        return v
    }

    func updateUIView(_ v: Hook, context: Context) { v.pull = pull }

    final class Hook: UIView {
        nonisolated deinit {}  // no MainActor hop on the way out: SheetDragClock in BottomSheet.swift says why
        weak var pull: PinPull?
        private weak var scroll: UIScrollView?
        private var pulling = false

        override func didMoveToWindow() {
            super.didMoveToWindow()
            guard scroll == nil, window != nil else { return }
            var v = superview
            while let s = v, !(s is UIScrollView) { v = s.superview }
            guard let s = v as? UIScrollView else { return }
            scroll = s
            s.panGestureRecognizer.addTarget(self, action: #selector(pan(_:)))
        }

        @objc private func pan(_ g: UIPanGestureRecognizer) {
            guard let s = scroll, let pull, pull.canPull else { return }
            let t = g.translation(in: nil), velocity = g.velocity(in: nil)
            let top = -s.adjustedContentInset.top
            switch g.state {
            case .began:
                pulling = false
            case .changed:
                if !pulling, s.contentOffset.y <= top + 1, t.y > 0, t.y > abs(t.x) {
                    pulling = true
                    pull.pulling = true
                }
                if pulling {
                    s.contentOffset.y = top
                    pull.onPull?(max(0, t.y))
                }
            case .ended, .cancelled, .failed:
                if pulling {
                    pulling = false
                    pull.pulling = false
                    pull.onRelease?(t.y, velocity.y)
                }
            default:
                break
            }
        }
    }
}

extension EnvironmentValues {
    /// Set on a tree page that grew out of a pin's card: what its own back
    /// arrow does (the page has no navigation bar of its own there).
    @Entry var treeSheetClose: (() -> Void)? = nil
    /// False while a page waits built and hidden under its card: it counts no
    /// open (tree_opened) and asks for no review until it is seen.
    @Entry var treePageShown: Bool = true
    /// The rising page a pin's card swipes up (TreeRise), on the map tab.
    @Entry var sheetCardRise: TreeRise? = nil
}
