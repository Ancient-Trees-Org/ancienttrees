// A tapped pin: a small card floating over the map, ALLTRAILS' OWN.
//
// Hidde chose it from three on 2026-12-23 ("Zoals AllTrails"), after a day of
// photographs across the sheet's whole width: "ziet er niet uit, speciaal niet
// hoe het boven afrondt de foto", and "of er zo genoeg ruimte over blijft om in
// de kaart te scrollen". Measured on his screenshot of AllTrails, 402 wide: 16
// from the edges, corners of 22, the photograph 8 in with its own corners of 14,
// the cross above the save at the right without circles, no handle. Theirs is 80
// high; ours 96, because the photograph is the tree. No share here: it stands on
// the page, one tap further.
//
// It still lives in the map's sheet, which draws no ground while a tree is
// chosen (BottomSheet, sheetCardFits), so a swipe up, a swipe down and a tap
// answer as they did.
//
// Before this: a photograph across the sheet (2026-12-23), and Apple Maps' place
// row (2026-10-19 to 12-23).
//
// The whole card opens the tree page, as every card does.

import SwiftUI

struct TreePlaceHeader: View {
    let tree: Tree
    /// A tree you added yourself wears your photograph, as its card does in
    /// My trees (Hidde, 2026-10-20: the pin step "ook voor mijn eigen bomen").
    var ownPhoto: UIImage? = nil
    var isOwn = false
    /// The card that opened by itself (Kit/FirstTree.swift): how far away, one
    /// sentence why, and, when it is far, the ask for a tree closer by.
    var near: String? = nil
    var why: String? = nil
    var onAddCloser: (() -> Void)? = nil
    let onOpen: () -> Void
    let onClose: () -> Void
    @Environment(Saved.self) private var saved
    @Environment(\.dynamicTypeSize) private var typeSize

    private static let photo: CGFloat = 96

    /// What the card and the tab bar under it cover of the map, with a name of
    /// three lines, for the pin that must stay in sight (TreeMap.cardCover).
    nonisolated static let cover: CGFloat = 240

    private var age: String? {
        if let short = tree.shownAgeShort, !short.isEmpty { return short }
        guard let lo = tree.ageMin, lo > 0 else { return nil }
        return tree.ageMax.map { $0 > lo ? String(localized: "\(lo)-\($0) years") : String(localized: "\(lo) years") } ?? String(localized: "\(lo) years")
    }

    var body: some View {
        VStack(alignment: .leading, spacing: 0) {
            ZStack(alignment: .trailing) {
                card
                buttons
            }
            .fixedSize(horizontal: false, vertical: true)
            if let why {
                Text(why)
                    .font(.subheadline).foregroundStyle(Brand.ink)
                    .lineLimit(4).fixedSize(horizontal: false, vertical: true)
                    .frame(maxWidth: .infinity, alignment: .leading)
                    .padding(.horizontal, 14).padding(.top, 2).padding(.bottom, 14)
                    .contentShape(.rect)
                    .tapUnlessDragged(onOpen)
                    .accessibilityIdentifier("place-why")
            }
            // The largest letters on a small phone leave no room for it above the tab bar.
            if let onAddCloser, !(typeSize.isAccessibilitySize && UIScreen.main.bounds.height < 700) { closer(onAddCloser) }
        }
        .dynamicTypeSize(...DynamicTypeSize.accessibility1)
        .fixedSize(horizontal: false, vertical: true)
        .background {
            RoundedRectangle(cornerRadius: 22, style: .continuous).fill(Brand.surface)
                .shadow(color: .black.opacity(0.18), radius: 12, y: 3)
        }
        // Room above for the shadow, which the sheet would cut.
        .padding(.horizontal, 16).padding(.top, 14)
        .accessibilityElement(children: .contain)
        .accessibilityIdentifier("place-header")
    }

    // A TAP, NOT A BUTTON (Hidde, 2026-11-04: "zodra ik hierover scroll, loopt
    // hij vast"). A Button fires when the finger lifts inside it, so a swipe
    // over this card opened the tree while the sheet was still moving under the
    // finger; on iOS 26 that push froze the app in a layout loop between the
    // sheet and the map. tapUnlessDragged fires only when the finger stayed
    // still. One element with the button trait, for VoiceOver and the UI tests.
    private var card: some View {
        // FROM THE TOP, as AllTrails and Google Maps: centred, the title jumped
        // with every tree's number of lines (Hidde, 2026-12-23).
        HStack(alignment: .top, spacing: 12) {
            picture
                .frame(width: Self.photo, height: Self.photo)
                .clipShape(.rect(cornerRadius: 14, style: .continuous))
                .overlay(alignment: .bottomLeading) {
                    // The tick of the "Collected" tag, whose word has no room here.
                    if saved.isVisited(tree.id) {
                        Image(systemName: "checkmark.circle.fill")
                            .font(.system(size: 20)).symbolRenderingMode(.palette)
                            .foregroundStyle(.white, Brand.canopy)
                            .background(.white, in: .circle.inset(by: -1.5))
                            .padding(7)
                            .accessibilityLabel("Collected")
                            .accessibilityIdentifier("tree-card-seen")
                    }
                }
            VStack(alignment: .leading, spacing: 3) {
                Text(tree.shownName)
                    .font(.brand(18, .bold, relativeTo: .title3)).foregroundStyle(Brand.ink)
                    .lineLimit(typeSize.isAccessibilitySize ? 5 : 3).fixedSize(horizontal: false, vertical: true)
                // One line where it fits, else the age under the species, never
                // a line that ends in the dot. A tree you added may have neither.
                ViewThatFits(in: .horizontal) {
                    Text([tree.shownCommonName, age ?? "", near ?? ""].filter { !$0.isEmpty }.joined(separator: " · ")).lineLimit(1)
                    VStack(alignment: .leading, spacing: 1) {
                        if !tree.shownCommonName.isEmpty { Text(tree.shownCommonName).lineLimit(1) }
                        let under = [age ?? "", near ?? ""].filter { !$0.isEmpty }
                        if !under.isEmpty { Text(under.joined(separator: " · ")).lineLimit(typeSize.isAccessibilitySize ? 2 : 1) }
                    }
                }
                .font(.subheadline).foregroundStyle(Brand.inkSoft)
            }
            .multilineTextAlignment(.leading)
            .frame(maxWidth: .infinity, alignment: .leading)
            .padding(.top, 3)
            // Stops growing here, as Apple's compact headers do; the page it
            // opens scales all the way.
            .dynamicTypeSize(...DynamicTypeSize.accessibility1)
        }
        .padding(8).padding(.trailing, 42)
        .contentShape(.rect)
        .tapUnlessDragged(onOpen)
        .accessibilityElement(children: .combine)
        .accessibilityAddTraits(.isButton)
        .accessibilityAction(.default, onOpen)
        .accessibilityIdentifier("place-card")
    }

    /// A side step, so words in green rather than a full button.
    private func closer(_ add: @escaping () -> Void) -> some View {
        VStack(spacing: 0) {
            Divider().padding(.horizontal, 14)
            HStack(spacing: 12) {
                Text("Know a special tree closer by?")
                    .foregroundStyle(Brand.inkSoft)
                    .frame(maxWidth: .infinity, alignment: .leading)
                Text("Add a tree")
                    .fontWeight(.semibold).foregroundStyle(Brand.moss)
                    .fixedSize()
                    .frame(minHeight: 44).contentShape(.rect)
                    .sheetTap(add)
                    .accessibilityIdentifier("first-tree-add")
            }
            .font(.subheadline)
            .padding(.horizontal, 14).padding(.vertical, 8)
        }
    }

    /// The photograph, or the species drawn: the card's own empty tile has words
    /// that do not fit in 96 points, and they stand beside it here.
    @ViewBuilder private var picture: some View {
        if ownPhoto == nil, tree.photo == nil {
            leafTile.overlay { SpeciesMark(species: tree.species, color: .white.opacity(0.9)).frame(width: 52, height: 52) }
        } else {
            TreeCard(tree: tree, showHeart: false, ownPhoto: ownPhoto, showText: false, bareHeight: Self.photo)
        }
    }

    /// The cross over the save, each 56 square: together the card's whole
    /// height, so no miss between them opens the tree. A tree you added is in your collection already,
    /// so it has no save.
    private var buttons: some View {
        VStack(spacing: 0) {
            Button(action: onClose) {
                Image(systemName: "xmark").font(.system(size: 17, weight: .medium))
                    .frame(width: 56, height: 56).contentShape(.rect)
            }
            .buttonStyle(.plain)
            .accessibilityLabel("Close")
            .accessibilityIdentifier("place-close")
            Spacer(minLength: 0)
            if !isOwn, ownPhoto == nil {
                SaveHeart(tree: tree, look: .bare(56))
            }
        }
        .foregroundStyle(Brand.ink)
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
    @State private var before: SheetHeight?
    @Environment(\.colorScheme) private var scheme
    @Environment(Navigator.self) private var navigator

    func body(content: Content) -> some View {
        content
            .environment(\.snackOverMap, selected != nil && navigator.snack != nil)
            // The card stop takes the tree's own height while one is chosen.
            .environment(\.sheetCardFits, selected != nil)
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
                      open: ((Tree) -> Void)? = nil) -> some View {
        modifier(PinSelection(selected: selected, height: height, open: open))
    }
}

/// Nothing under the card, which is the sheet's header. A point high, because a fitted card stop waits for a
/// measured content (BottomSheet, sheetCardFits).
struct TreePlaceBody: View {
    var body: some View { Color.clear.frame(height: 1) }
}
