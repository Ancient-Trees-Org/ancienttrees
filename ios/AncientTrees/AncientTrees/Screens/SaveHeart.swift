// The heart, once.
//
// It was written twice, on the card and in the tree page's action bar, and the
// two drifted the moment the rules behind it changed: signing out left both of
// them saving happily into a collection nobody was signed in to keep (Hidde,
// 2026-08-25). Two looks, one decision, which is the pattern CLAUDE.md already
// asks for after the same lesson on hearts, the sign-in dialog and the vote
// control.
//
// Two rules live here now.
//
// SIGNED OUT MEANS NO SAVING. His reversal of the soft wall, same day: "all
// these functionalities of saving stuff should only be available when you sign
// in, and when you try to do it, you should get a message saying you need to
// sign in to be able to do this." The tap opens the sign-in sheet instead of
// filling a collection that would evaporate.
//
// REMOVING ASKS FIRST. "I think you should say, are you sure you want to delete
// this tree from your collection, because this goes too quickly. You could
// accidentally hit that heart button pretty easily." He is right and the card
// is where it is worst: the heart sits on the photograph, a thumb away from the
// tap that opens the tree.
import SwiftUI

struct SaveHeart: View {
    /// Where it is drawn. The two looks are unchanged from the code they
    /// replaced, down to the tap target and the colours.
    enum Look {
        case onPhoto     // over a card's picture, white on a dark scrim
        case inToolbar   // the tree page's top, the bare glyph on the bar's own glass
        case pill(loud: Bool)   // the tree page's bar, with the word
        case bare(CGFloat)   // the toolbar's glyph with a square of its own to hit
        case plain       // at the end of a list row, the bare glyph (direction C)
    }

    let tree: Tree
    var look: Look = .onPhoto

    @Environment(Saved.self) private var saved
    @Environment(Account.self) private var account
    @Environment(Nudge.self) private var nudge
    @Environment(Navigator.self) private var navigator

    private var isSaved: Bool { saved.isSaved(tree.id) }

    var body: some View {
        Button(action: tap) { glyph }
            .buttonStyle(.plain)
            .accessibilityIdentifier("save-heart")
            .accessibilityLabel(isSaved ? String(localized: "Saved \(tree.shownName). Tap to remove")
                                        : String(localized: "Save \(tree.shownName)", comment: "VoiceOver label: save this tree to Want to visit"))
            .sensoryFeedback(.selection, trigger: isSaved)
    }

    private func tap() {
        guard account.isSignedIn else {
            // Replayed only if it is not already there. Signing in merges what
            // the account holds, which can include this very tree kept on
            // another device, and a blind toggle would then UN-save it.
            nudge.require(.keepTree(tree.name)) {
                if !saved.isSaved(tree.id) { saved.toggleSaved(tree.id); confirmAdded() }
            }
            return
        }
        if isSaved {
            // AT ONCE, WITH UNDO (Hidde, 2026-10-10: "your suggestion sounds
            // ok"): a save you can put back is not a question.
            saved.toggleSaved(tree.id)
            Push.shared.undid(.saved)
            navigator.snack = .init(text: String(localized: "Removed from Want to visit"), undo: .resave(tree.id))
        } else {
            saved.toggleSaved(tree.id)
            confirmAdded()
            Push.shared.did(.saved, tree.shownName, tree.city)
        }
    }

    private func confirmAdded() {
        withAnimation(.easeOut(duration: 0.2)) {
            navigator.snack = .init(text: String(localized: "Added to Want to visit"), viewWantToVisit: true)
        }
    }

    /// The disc itself, also drawn on the picture that explains it (Collect.swift mission).
    static func disc(saved: Bool) -> some View {
        Image(systemName: saved ? "bookmark.fill" : "bookmark")
            .font(.system(size: 15, weight: .semibold))
            // Ink empty, moss filled once saved, as the website's
            // .heart-card[aria-pressed="true"] (data/save-on-photo.json).
            .foregroundStyle(saved
                             ? Color(red: 0x4A / 255, green: 0x6B / 255, blue: 0x2A / 255)
                             : Color(red: 0x26 / 255, green: 0x30 / 255, blue: 0x1E / 255))
            .frame(width: 32, height: 32)
            .background(.white, in: .circle)
            .shadow(color: .black.opacity(0.18), radius: 2, y: 1)
            // In the TOP RIGHT of Apple's 44-point tap target
            // (scripts/appfit.py), 2 in, so with the callers' 6 the disc
            // stands 8 from the corner, as on the website.
            .padding([.top, .trailing], 2)
            .frame(width: 44, height: 44, alignment: .topTrailing)
            .contentShape(.rect)
    }

    @ViewBuilder private var glyph: some View {
        switch look {
        case .onPhoto:
            // AIRBNB'S CARD HEART, measured on airbnb.com at 375 wide
            // (2026-11-30, Hidde: "the bookmark icons on the thumbs seem to
            // not be placed the right way in the top corner"): a 24 pt glyph,
            // no circle, a dark see-through fill under a white outline, in
            // the corner on the same line as the card's label. Ours was a
            // 15 pt glyph in a 38% black circle that vanished on dark and
            // green photographs, so the glyph seemed to float 20 pt in.
            // ONE SHAPE, ONE SHADOW: a shadow on a ZStack falls per layer, so
            // the outline threw a grey shadow inside the white fill (Hidde,
            // on the first mockup: "wtf is happening with the internal
            // shadow"). Saved is the filled glyph alone; unsaved is the dark
            // fill under the outline, flattened before the shadow.
            // THE WEBSITE'S CIRCLE, ONE LOOK ON EVERY SURFACE (Hidde, after
            // the no-circle mockup: "the round circle behind it is a good idea
            // we just need to make it consistent"): measured on the live
            // .heart-card, a white 32-point disc with a soft shadow, a 16-point
            // ink bookmark, 8 from the photograph's top and right. White in
            // dark mode too, because it sits on a photograph, not the page.
            Self.disc(saved: isSaved)
        case .plain:
            Image(systemName: isSaved ? "bookmark.fill" : "bookmark")
                .font(.system(size: 17, weight: .medium))
                .foregroundStyle(isSaved ? Brand.moss : Brand.inkSoft)
                .frame(width: 44, height: 44)
                .contentShape(.rect)
        case .inToolbar:
            // One line thickness for share, bookmark and the dots (Hidde,
            // 2026-12-23); Android's three are semibold too.
            Image(systemName: isSaved ? "bookmark.fill" : "bookmark")
                .font(.system(size: 17, weight: .semibold))
                .foregroundStyle(Brand.moss)
                .contentShape(.rect)
        case .bare(let side):
            // The room to hit is INSIDE the button: a frame around it leaves
            // only the glyph answering, and a near miss opened the tree (Hidde,
            // 2026-12-23: "moeilijk aan te klikken").
            Image(systemName: isSaved ? "bookmark.fill" : "bookmark")
                .font(.system(size: 17, weight: .semibold))
                .foregroundStyle(Brand.moss)
                .frame(width: side, height: side)
                .contentShape(.rect)
        case .pill(let loud):
            BarPill(symbol: isSaved ? "bookmark.fill" : "bookmark",
                    words: isSaved ? String(localized: "Saved", comment: "button: this tree is in Want to visit")
                                   : String(localized: "Save"),
                    tone: isSaved ? .done : loud ? .loud : .plain)
        }
    }
}

/// How tall a pushed page's docked bar stands above the bottom safe area,
/// so the snackbar sits just on top of it. A page without one says nothing.
struct SnackLift: PreferenceKey {
    static let defaultValue: CGFloat? = nil
    static func reduce(value: inout CGFloat?, nextValue: () -> CGFloat?) {
        if let n = nextValue() { value = max(value ?? 0, n) }
    }
}

/// How high a tab's ROOT wants the snackbar, when something floats where it
/// would land: the map tab's "Map" pill at the full list (Hidde, 2026-11-05:
/// "added to want to visit is awkwardly placed here", then "should
/// temporarily replace the map button"): the pill steps aside while the
/// snackbar shows, and the snackbar takes its spot. And a tapped pin's card,
/// which the line covered with the bookmark that was just tapped (Hidde,
/// 2026-12-24): it stands 8 above the card. Per tab, because every tab stays
/// built and a pin left open on the map says nothing about My trees. No entry
/// means the usual place above the tab bar.
struct RootSnackLift: PreferenceKey {
    static let defaultValue: [Int: CGFloat] = [:]
    static func reduce(value: inout [Int: CGFloat], nextValue: () -> [Int: CGFloat]) {
        value.merge(nextValue()) { max($0, $1) }
    }
    /// The usual place: 8 above the tab bar.
    static let aboveTabBar: CGFloat = 53
    /// 16 above a pin's card, the margin at its sides (Hidde, 2026-12-24, on two
    /// white blocks a point apart: "het voelt nog steeds net raar"). `card`
    /// includes the 14 its shadow has on top (TreePlaceHeader); under it
    /// lie TreePlaceBody's point, the `barDepth` + 8 a fitted sheet keeps clear
    /// (BottomSheet), and `under`: what a screen's header draws below the card
    /// (the map tab's idle marker, 7 as drawn). SnackOnCardWalk holds the 16 on
    /// both maps.
    static func above(card: CGFloat, barDepth: CGFloat, under: CGFloat = 0) -> CGFloat {
        card - 14 + under + 1 + barDepth + 8 + 16
    }
}

private struct SnackOverMapKey: EnvironmentKey { static let defaultValue = false }

extension EnvironmentValues {
    /// The snackbar stands on a pin's card, where the location button rests: the
    /// button steps aside while it shows, one thing at a time as with the Map
    /// pill (Hidde, 2026-12-24: it peeked out behind the line).
    var snackOverMap: Bool {
        get { self[SnackOverMapKey.self] }
        set { self[SnackOverMapKey.self] = newValue }
    }
}

/// The confirmation line itself, drawn once by the root over every screen.
/// `lift` is the distance from the bottom safe area: above the floating tab
/// bar, above a page's docked bar, or just off the foot.
struct SnackBar: View {
    var lift: CGFloat = 92
    @Environment(Navigator.self) private var navigator
    @Environment(Saved.self) private var saved

    var body: some View {
        if let s = navigator.snack {
            HStack(spacing: 12) {
                Image(systemName: s.symbol).foregroundStyle(Brand.moss)
                Text(s.text)
                    .font(.subheadline.weight(.semibold))
                    .foregroundStyle(Brand.ink)
                    .lineLimit(2)
                Spacer(minLength: 8)
                if s.offersUndo {
                    Button("Undo") {
                        navigator.snack = nil
                        if let act = s.undoAction { act(); return }
                        switch s.undo {
                        case .recollect(let id, let date): saved.restoreVisited(id, at: date)
                        case .resave(let id): if !saved.isSaved(id) { saved.toggleSaved(id) }
                        case nil: break
                        }
                    }
                    .font(.subheadline.weight(.semibold))
                    .foregroundStyle(Brand.moss)
                    .frame(minWidth: 44, minHeight: 44)
                    .accessibilityIdentifier("snack-undo")
                }
                if s.viewWantToVisit {
                    Button("View") {
                        navigator.snack = nil
                        navigator.openWantToVisit = true
                        navigator.selectTab = 2
                    }
                    .font(.subheadline.weight(.semibold))
                    .foregroundStyle(Brand.moss)
                    .frame(minWidth: 44, minHeight: 44)
                    .accessibilityIdentifier("snack-view")
                }
            }
            .padding(.leading, 16).padding(.trailing, 8)
            // Two lines (German, large text) keep their air.
            .padding(.vertical, 6)
            .frame(minHeight: 52)
            .background(Brand.surface, in: .rect(cornerRadius: 14))
            .overlay { RoundedRectangle(cornerRadius: 14).strokeBorder(Brand.hairline, lineWidth: 1) }
            .shadow(color: .black.opacity(0.16), radius: 14, y: 4)
            .padding(.horizontal, 16)
            .padding(.bottom, lift)
            .transition(.move(edge: .bottom).combined(with: .opacity))
            .accessibilityElement(children: .contain)
            .accessibilityIdentifier("snack")
            .task(id: s.id) {
                guard let secs = s.seconds(voiceOver: UIAccessibility.isVoiceOverRunning) else { return }
                try? await Task.sleep(for: .seconds(secs))
                if navigator.snack?.id == s.id {
                    withAnimation(.easeIn(duration: 0.2)) { navigator.snack = nil }
                }
            }
        }
    }
}

/// One button of the tree page's bar: a glyph and its word in a capsule.
/// Apple's glass from iOS 26, tinted green for the loud one; a white capsule
/// before that (Hidde, 2026-12-16; Android has the white one too).
struct BarPill: View {
    enum Tone { case plain, loud, done }
    let symbol: String
    let words: String
    var tone: Tone = .plain
    @Environment(\.tightBar) private var tight

    var body: some View {
        HStack(spacing: 6) {
            Image(systemName: symbol)
                .font(.system(size: 16, weight: .semibold))
                .foregroundStyle(tone == .loud ? Brand.onMoss : Brand.moss)
            Text(words)
                .font(.subheadline.weight(.semibold))
                .foregroundStyle(tone == .loud ? Brand.onMoss : tone == .done ? Brand.moss : Brand.ink)
                .lineLimit(1)
        }
        .fixedSize()
        .padding(.horizontal, tight ? 9 : 14)
        .frame(maxWidth: .infinity, minHeight: 50)
        .modifier(PillGround(tone: tone))
        .contentShape(.capsule)
    }

    private struct PillGround: ViewModifier {
        let tone: Tone
        func body(content: Content) -> some View {
            if #available(iOS 26, *) {
                switch tone {
                case .plain: content.glassEffect(.regular.interactive(), in: .capsule)
                case .loud: content.glassEffect(.regular.tint(Brand.moss).interactive(), in: .capsule)
                case .done: content.glassEffect(.regular.tint(Brand.moss.opacity(0.22)).interactive(), in: .capsule)
                }
            } else {
                content
                    .background(tone == .loud ? Brand.moss : tone == .done ? Brand.mossTint : Brand.surface, in: .capsule)
                    .shadow(color: .black.opacity(0.14), radius: 5, y: 2)
            }
        }
    }
}

/// The bar on a narrow phone: the same words, closer together.
extension EnvironmentValues {
    @Entry var tightBar = false
}
