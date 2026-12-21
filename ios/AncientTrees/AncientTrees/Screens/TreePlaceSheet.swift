// A tapped pin, in the map's own sheet.
//
// Reference: Apple Maps, recorded by hand in the iOS 26 simulator on
// 2026-10-18 (CONVENTIONS.md, "Tapping a pin on a map that has a list in a
// sheet"). A tap grows the pin and the SAME sheet becomes that place. Its top
// is one row: a share circle on the left, the name and its kind centred, a
// cross circle on the right, both circles centred on the two lines of text.
// Everything under it starts on the same edge as the circles.
//
// Measured off that recording and copied here: circles about 38 points,
// glyphs dark on a pale fill; about 11 points from the grip to the row; one
// 16 point edge for the circles and for the photograph under them.
//
// Hidde, 2026-10-19 and 10-20, over four rendered rounds: the list card
// rising "makes sense"; a cross on the photograph "seems unconventional"; a
// lone cross over the card was "really sloppy ... benchmark conventions and
// alignment". So the name moves up into Apple's row and the card below keeps
// its photograph, heart and tags (TreeCard showText: false), so nothing is
// said twice and every edge lines up.
//
// The whole photograph opens the tree page, as every card does.

import SwiftUI

struct TreePlaceHeader: View {
    let tree: Tree
    let onClose: () -> Void
    /// How far away, on the card that opened by itself (Kit/FirstTree.swift).
    var near: String? = nil

    /// Species and age, the card's own line.
    private var meta: String { Self.meta(tree, near: near) }
    static func meta(_ tree: Tree, near: String?) -> String {
        var parts = [tree.shownCommonName]
        if let short = tree.shownAgeShort, !short.isEmpty {
            parts.append(short)
        } else if let lo = tree.ageMin, lo > 0 {
            parts.append(tree.ageMax.map { $0 > lo ? String(localized: "\(lo)-\($0) years") : String(localized: "\(lo) years") } ?? String(localized: "\(lo) years"))
        }
        // Too long for one line it breaks after a dot, never before one.
        if let near { parts.append(near.replacingOccurrences(of: " ", with: "\u{00a0}")) }
        return parts.filter { !$0.isEmpty }.joined(separator: "\u{00a0}· ")
    }

    var body: some View {
        HStack(alignment: .center, spacing: 12) {
            // A tree you added has no public page yet, so nothing to share:
            // the same space stays empty and the name stays centred.
            if tree.url.isEmpty {
                Color.clear.frame(width: 38, height: 38)
            } else {
                ShareLink(item: Shared.page(tree.url, from: "map_card")!,
                          subject: Text(tree.shownName)) {
                    PlaceCircle(symbol: "square.and.arrow.up")
                }
                .buttonStyle(.plain)
                .countsShare("map_card")
                .accessibilityLabel("Share \(tree.shownName)")
                .accessibilityIdentifier("place-share")
            }

            VStack(spacing: 2) {
                Text(tree.shownName)
                    .font(.brand(20, .bold, relativeTo: .title3))
                    .foregroundStyle(Brand.ink)
                    .lineLimit(3)
                // A tree you added may have no species or age yet.
                if !meta.isEmpty {
                    Text(meta)
                        .font(.subheadline)
                        .foregroundStyle(.secondary)
                        .lineLimit(2)
                }
            }
            .multilineTextAlignment(.center)
            .frame(maxWidth: .infinity)
            // AT THE LARGEST TEXT the name was cut to "The Leidsebo..." and the
            // species to "London Pla..." between the two circles (build 46
            // round, 2026-11-30). It wraps now, and stops growing at
            // accessibility2, as Apple's compact headers do and as My trees'
            // stat row already does (Collect.swift); the tree page below
            // scales all the way, which is where reading happens.
            .dynamicTypeSize(...DynamicTypeSize.accessibility2)

            Button(action: onClose) { PlaceCircle(symbol: "xmark") }
                .buttonStyle(.plain)
                .accessibilityLabel("Close")
                .accessibilityIdentifier("place-close")
        }
        .padding(.horizontal, 16)
        // The sheet's header slot already sits 16 below the grip; Apple Maps'
        // row starts about 11 under it (measured 2026-10-20), so pull it up.
        .padding(.top, -14)
        .padding(.bottom, 16)
        .accessibilityIdentifier("place-header")
    }
}

/// Apple Maps' header circle: 38 drawn, a dark glyph on a pale fill, 44 to
/// hit. Pale ink rather than surfaceMuted, which is the sheet's own ground and
/// made the circle vanish (2026-10-19).
struct PlaceCircle: View {
    let symbol: String
    var body: some View {
        Image(systemName: symbol)
            .font(.system(size: 15, weight: .semibold))
            .foregroundStyle(Brand.ink)
            .frame(width: 38, height: 38)
            .background(Brand.ink.opacity(0.08), in: .circle)
            .frame(width: 44, height: 44)
            .contentShape(.rect)
            // The 44 hit box sits 3 points wider each side than the circle;
            // pulling it back puts the drawn circle on the 16 point edge.
            .padding(.horizontal, -3)
    }
}

/// How a map screen's sheet answers a tapped pin, written once for the Map
/// tab, a city's map and My trees: a tap opens the sheet to its card stop,
/// sized to one tree rather than half the screen; letting go (the cross, a tap on empty map)
/// puts the list back at the height it had; swiping the sheet down to its lip
/// lets the tree go.
struct PinSelection: ViewModifier {
    @Binding var selected: Tree?
    @Binding var height: SheetHeight
    /// The card's own open, which a swipe up on the card also does.
    var open: ((Tree) -> Void)? = nil
    /// See sheetCardRoom.
    var room: CGFloat = 0
    @State private var before: SheetHeight?
    @Environment(\.colorScheme) private var scheme

    func body(content: Content) -> some View {
        content
            // The card stop takes the tree's own height while one is chosen.
            .environment(\.sheetCardFits, selected != nil)
            .environment(\.sheetCardRoom, room)
            .environment(\.sheetCardOpen, selected.flatMap { t in open.map { o in { o(t) } } })
            .environment(\.sheetCardID, open == nil ? nil : selected?.id)
            .onChange(of: selected) { old, new in
                // The page this card opens, its maps drawn ahead (MapThumb.warm).
                if let t = new, open != nil { MapThumb.warm(lat: t.lat, lng: t.lng, dark: scheme == .dark) }
                if new != nil {
                    if old == nil { before = height }
                    // THE CARD STOP, not half (Hidde, 2026-10-20: "er is veel
                    // leegte tussen menu en de boom kaart"). Half held one
                    // photograph and a band of empty sheet under it, which he
                    // ruled out on 2026-08-24 and is why .card exists.
                    withAnimation(.spring(duration: 0.3)) { height = .card }
                } else if let b = before {
                    withAnimation(.spring(duration: 0.3)) { height = b }
                    before = nil
                }
            }
            .onChange(of: height) { _, new in
                if new == .peek || new == .bar, selected != nil {
                    before = nil
                    selected = nil
                    // A CARD DRAGGED DOWN CLOSES, the list comes back with the
                    // tab bar (Hidde, 2026-11-26: "als ik op een boom klik en die
                    // wegscroll naar beneden, dan gaat het hele menu weg"; "ja,
                    // bouw dat"). The bar stop, where the tab bar steps away, is
                    // the results list's own (Airbnb); Google Maps and Airbnb
                    // close a dragged-down place back to the list.
                    if new == .bar { height = .peek }
                }
            }
    }
}

extension View {
    func pinSelection(_ selected: Binding<Tree?>, height: Binding<SheetHeight>,
                      open: ((Tree) -> Void)? = nil, room: CGFloat = 0) -> some View {
        modifier(PinSelection(selected: selected, height: height, open: open, room: room))
    }
}

struct TreePlaceBody: View {
    let tree: Tree
    /// A tree you added yourself wears your photograph, as its card does in
    /// My trees (Hidde, 2026-10-20: the pin step "ook voor mijn eigen bomen").
    var ownPhoto: UIImage? = nil
    var isOwn = false
    /// The one sentence on the card that opened by itself (Kit/FirstTree.swift).
    var why: String? = nil
    /// That tree is far: the ask for one closer by, and the add flow behind it.
    var onAddCloser: (() -> Void)? = nil
    let onOpen: () -> Void

    var body: some View {
        VStack(spacing: 0) {
            if let why {
                Text(why)
                    .font(.callout)
                    .foregroundStyle(Brand.ink)
                    .multilineTextAlignment(.center)
                    .lineLimit(4)
                    .fixedSize(horizontal: false, vertical: true)
                    .dynamicTypeSize(...DynamicTypeSize.accessibility2)
                    .frame(maxWidth: .infinity)
                    .padding(.horizontal, 24)
                    .padding(.top, -4)
                    .padding(.bottom, 14)
                    .accessibilityIdentifier("place-why")
            }
            card
            if let onAddCloser { closer(onAddCloser) }
        }
    }

    /// Google Maps' "Add a missing place" row, in the empty card's own clothes
    /// (EmptyPlaceCard): surfaceMuted, radius 14, the same button words.
    private func closer(_ add: @escaping () -> Void) -> some View {
        HStack(spacing: 12) {
            Text("Know a special tree closer by?")
                .font(.system(size: 15, weight: .medium))
                .foregroundStyle(Brand.ink)
                .fixedSize(horizontal: false, vertical: true)
                .frame(maxWidth: .infinity, alignment: .leading)
            Text("Add a tree")
                .font(.system(size: 15, weight: .semibold))
                .foregroundStyle(Brand.ground)
                .padding(.horizontal, 16).frame(minHeight: 44)
                .background(Brand.moss, in: .capsule)
                .fixedSize()
                .sheetTap(add)
                .accessibilityIdentifier("first-tree-add")
        }
        .dynamicTypeSize(...DynamicTypeSize.accessibility2)
        .padding(.leading, 16).padding(.trailing, 12).padding(.vertical, 12)
        .background(Brand.surfaceMuted, in: .rect(cornerRadius: 14))
        .padding(.horizontal, 16)
        .padding(.top, 12)
    }

    private var card: some View {
        // No heart on your own tree: it is in your collection already, the
        // rule the tree page keeps too.
        // A TAP, NOT A BUTTON (Hidde, 2026-11-04: "zodra ik hierover scroll,
        // loopt hij vast"). A Button fires when the finger lifts inside it, so
        // a swipe over this card opened the tree while the sheet was still
        // moving under the finger; on iOS 26 that push froze the app in a
        // layout loop between the sheet and the map. tapUnlessDragged fires
        // only when the finger stayed still, as SheetLink does for the list.
        TreeCard(tree: tree, showHeart: ownPhoto == nil && !isOwn, ownPhoto: ownPhoto, showText: false, photoRatio: onAddCloser == nil ? 3.0 / 2.0 : 370.0 / 206.0)
            .tapUnlessDragged(onOpen)
            // One element with the button trait, as SheetLink makes of a list
            // card, so VoiceOver and the UI tests still find one "place-card"
            // button.
            .accessibilityElement(children: .combine)
            .accessibilityAddTraits(.isButton)
            .accessibilityAction(.default, onOpen)
            .accessibilityIdentifier("place-card")
            .padding(.horizontal, 16)
    }
}
