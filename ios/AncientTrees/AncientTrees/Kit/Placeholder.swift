import SwiftUI

/// A block that stands where server content will land, in its final shape.
///
/// CONVENTIONS.md "A row that loads from the server" (Hidde, 2026-11-29: "the
/// way the discover loads its different rows looks clunky ... yes build
/// placeholder but benchmark how"). Airbnb's `dls-shimmer`, read from its own
/// stylesheet: a pulse of the block's own colour, full at 0%, 40% at 25%, full
/// again by 80% and held; 1.3 s a cycle; each next block 100 ms later, so a
/// calm wave runs along a row. Static under Reduce Motion, as Apple's own
/// `.redacted(reason: .placeholder)` is. The colour is the one a photograph
/// shows while it loads (Brand.surfaceMuted), so the placeholder and a
/// loading photo are one grey. Android: ui/Placeholder.kt.
struct LoadingBlock: View {
    var width: CGFloat? = nil
    /// nil: the height it is given, for a block laid over a measured shape.
    var height: CGFloat?
    var corner: CGFloat = 6
    /// Its place in the wave: block n starts n x 100 ms later.
    var index: Int = 0
    var circle: Bool = false

    @Environment(\.accessibilityReduceMotion) private var still

    var body: some View {
        TimelineView(.animation(paused: still)) { tl in
            shape
                .fill(Brand.surfaceMuted)
                .opacity(still ? 1 : LoadingBlock.pulse(tl.date.timeIntervalSinceReferenceDate - Double(index) * LoadingBlock.delay))
        }
        .frame(width: width, height: height)
        .accessibilityHidden(true)
    }

    private var shape: AnyShape {
        circle ? AnyShape(Circle()) : AnyShape(RoundedRectangle(cornerRadius: corner, style: .continuous))
    }

    static let cycle: Double = 1.3
    static let delay: Double = 0.1

    /// Airbnb's keyframes: 1 at 0, 0.4 at 0.25, 1 at 0.8, held to 1.
    static func pulse(_ t: Double) -> Double {
        let p = (t.truncatingRemainder(dividingBy: cycle) + cycle).truncatingRemainder(dividingBy: cycle) / cycle
        if p < 0.25 { return 1 - 0.6 * (p / 0.25) }
        if p < 0.8 { return 0.4 + 0.6 * ((p - 0.25) / 0.55) }
        return 1
    }
}
