// One tree in the Collected grid: a photograph in a 3:4 tile, nothing else.
//
// Convention: Instagram's profile grid, three columns of 3:4 portrait tiles a
// hairline apart (since January 2025), and iNaturalist's Me screen, whose Grid
// view is the photo-first way to look at your own observations (CONVENTIONS.md
// 2026-10-09, "Your collection as a grid"). Hidde, 2026-10-09: "the cards are
// not like instagram - like 9 trees in rows of 3 i think that would be better".
//
// The name lives on the tree's page, as it does on Instagram; the only words
// on a tile are its city, because that is the one fact the photograph cannot
// say.
import SwiftUI

struct CollectedTile: View {
    enum Kind {
        case ours(Tree), mine(Sightings.Sighting), sent(Submission.Sent)
        /// Somebody's own tree on their public profile, from its shared copy.
        case shared(Profiles.OwnTree)
    }
    let kind: Kind
    /// Where the tree stands, worked out by the screen (a tree you added is
    /// placed by the nearest tree we map).
    var city: String? = nil
    /// Your newest photograph of this tree of ours, looked up once for the
    /// whole grid by the screen (Sightings.newestShotByTree).
    var ownShot: Sightings.Sighting? = nil
    /// A tree this person added that we took into the map: "First find"
    /// top-left (Hidde, 2026-11-12, worded 2026-11-30; CONVENTIONS.md "Your
    /// own trees on a public profile" and "First find").
    var approved: Bool = false
    /// A tree you added that we have not looked at yet: "Pending" top-left,
    /// where First find will stand (Hidde, 2026-12-14). Your own grid only,
    /// never a public profile.
    var pending: Bool = false
    /// Which of the tree's photographs to show instead of its lead: New from
    /// visitors passes the one that visitor sent (Hidde, 2026-11-15).
    var shot: Photo? = nil
    @Environment(Sightings.self) private var sightings

    var body: some View {
        Color.clear
            .aspectRatio(3.0 / 4.0, contentMode: .fit)
            // The photograph is decoration to VoiceOver (the tag names the
            // place), and a landscape frame filling a 3:4 tile is wider than
            // the tile before the clip, which read as off-screen (appfit).
            .overlay { picture.accessibilityHidden(true) }
            // The tags are chrome on a tile a third of the screen wide: at the
            // largest text size the city's three lines met the top-left pill
            // by 18 pt (appfit, 2026-12-16, collection-tab-full). They stop
            // growing at xxxLarge; the tile's own label still reads in full.
            .overlay(alignment: .bottomLeading) { tag.padding(6).dynamicTypeSize(...DynamicTypeSize.xxxLarge) }
            .overlay(alignment: .topLeading) {
                Group {
                    if approved { FirstFindPill().padding(6) } else if pending { PendingPill().padding(6) }
                }
                .dynamicTypeSize(...DynamicTypeSize.xxxLarge)
            }
            .clipped()
            .contentShape(.rect)
            // ONE element the size of the tile, read as its tag. A landscape
            // photograph filling a 3:4 tile is wider than the tile before the
            // clip, and its own frame read as running off the screen (appfit,
            // 2026-10-10, the third column of Discover's grid).
            .accessibilityElement(children: .ignore)
            .accessibilityLabel([city, approved ? "First find" : pending ? String(localized: "Pending") : nil]
                .compactMap { $0 }.joined(separator: ", "))
    }

    @ViewBuilder private var picture: some View {
        switch kind {
        case .ours(let t):
            if let ownShot {
                OwnThumb(sighting: ownShot, maxPixel: 500)
            } else if let url = (shot ?? t.photo)?.card {
                TreePhoto(url: url) { Brand.surfaceMuted }
            } else {
                named(t.shownName)
            }
        case .mine(let s):
            if s.photo != nil {
                OwnThumb(sighting: s, maxPixel: 500)
            } else {
                named(s.name)
            }
        case .sent(let t):
            named(t.title)
        case .shared(let o):
            if let url = o.photoURL {
                TreePhoto(url: o.thumbURL ?? url, fallback: url) { named(o.title) }
            } else {
                named(o.title)
            }
        }
    }

    /// A tree with no photograph still gets its square: its name on the
    /// muted ground, so the grid has no holes.
    private func named(_ name: String) -> some View {
        ZStack {
            Brand.surfaceMuted
            Text(name)
                .font(.brand(12, .bold, relativeTo: .caption))
                .foregroundStyle(Brand.inkSoft)
                .multilineTextAlignment(.center)
                .lineLimit(4)
                .minimumScaleFactor(0.8)
                // Clear of the bookmark top right and the city tag below
                // (walk 2, build 45: the bookmark sat on the name's first word).
                .padding(.horizontal, 8)
                .padding(.top, 44)
                .padding(.bottom, 34)
        }
    }

    /// THE CITY, on every tile (Hidde, 2026-10-09: "de your tree tags slaan
    /// eigenlijk nergens meer op gebruik die tags toch maar om aan te geven
    /// welke stad"). In a grid of trunks the photograph does not say where it
    /// is, and that is the question a collection of trees across countries
    /// raises first.
    @ViewBuilder private var tag: some View {
        if let city, !city.isEmpty { TagPill(text: city) }
    }
}

/// THE tag (Hidde, 2026-10-10: "i really prefer the tags of white background
/// and green letters keep those"). One look for every tag on a photograph:
/// the collected grid, Discover's tiles and its season hero.
struct TagPill: View {
    let text: String
    var body: some View {
        Text(text)
            .font(.system(size: 10, weight: .semibold))
            .foregroundStyle(Brand.moss)
            // Three lines, so a long place keeps its distance whole: at two,
            // "Santiago de / Compostela · 1…" read as one km (2026-12-14).
            .lineLimit(3)
            .padding(.horizontal, 6).padding(.vertical, 3)
            .background(Brand.surface, in: .rect(cornerRadius: 8))
    }
}

/// "Pending" on a tree you added that we have not looked at yet (Hidde,
/// 2026-12-14; Google Maps' word for a contribution under review). The
/// city tag's size and white ground, in the quiet ink, so moss stays the
/// reward's colour.
struct PendingPill: View {
    var body: some View {
        Text(String(localized: "Pending", comment: "a tree you added that we have not looked at yet"))
            .font(.system(size: 10, weight: .semibold))
            .foregroundStyle(Brand.inkSoft)
            .padding(.horizontal, 7).padding(.vertical, 3)
            .background(Brand.surface, in: .capsule)
            .accessibilityHidden(true)
            .accessibilityIdentifier("tile-pending")  // appfit's ON_A_PHOTO
    }
}

/// "First find" on a tree a person added that we put on the map: the one
/// tag that marks the highest thing a reader can do (Hidde, 2026-11-30,
/// "Ja, bouw het", design G2b; was "Approved", which talked about our check
/// rather than their find). The moss capsule stays, at the city pill's size
/// (10 pt semibold, 3 by 7 padding, 6 pt in); only the seal turns gold with
/// a white tick and glints now and then. CONVENTIONS.md "First find".
/// `large` is MineCard's size beside a tree's name; `feed` is the Feed's,
/// FeedPill's 12 semibold and 9 by 5, so it matches the place pill below it.
struct FirstFindPill: View {
    var large = false
    var feed = false
    var body: some View {
        HStack(spacing: feed || large ? 4 : 3) {
            FirstFindSeal(size: feed ? 14 : large ? 13 : 11)
            Text("First find")
                .font(feed ? .system(size: 12, weight: .semibold)
                      : large ? .caption2.weight(.semibold) : .system(size: 10, weight: .semibold))
        }
        .foregroundStyle(Brand.onMoss)
        .padding(.leading, feed ? 7 : large ? 6 : 5).padding(.trailing, feed ? 9 : large ? 8 : 7)
        .padding(.vertical, feed ? 5 : large ? 4 : 3)
        .background(Brand.moss, in: .capsule)
        .accessibilityElement(children: .ignore)
        .accessibilityLabel("First find")
    }
}

/// The gold seal with a white tick: a white disc behind SF Symbols' seal, so
/// the tick it cuts out shows white whatever the ground. Every 3.6 s it grows
/// a little, turns 12 degrees and glows, the way a gold badge catches the
/// light in Apple Fitness and Duolingo; still for Reduce Motion.
struct FirstFindSeal: View {
    var size: CGFloat = 11
    @Environment(\.accessibilityReduceMotion) private var still

    var body: some View {
        ZStack {
            Circle().fill(.white).frame(width: size * 0.56, height: size * 0.56)
            Image(systemName: "checkmark.seal.fill")
                .font(.system(size: size))
                .foregroundStyle(Brand.gold)
        }
        .keyframeAnimator(initialValue: Glint(), repeating: !still) { seal, g in
            seal.scaleEffect(g.scale)
                .rotationEffect(.degrees(g.turn))
                .shadow(color: Color(red: 1, green: 0.86, blue: 0.5).opacity(g.glow), radius: size * 0.3)
        } keyframes: { _ in
            KeyframeTrack(\.scale) {
                LinearKeyframe(1, duration: 2.0)
                CubicKeyframe(1.2, duration: 0.5)
                CubicKeyframe(1, duration: 0.5)
                LinearKeyframe(1, duration: 0.6)
            }
            KeyframeTrack(\.turn) {
                LinearKeyframe(0, duration: 2.0)
                CubicKeyframe(12, duration: 0.5)
                CubicKeyframe(0, duration: 0.5)
                LinearKeyframe(0, duration: 0.6)
            }
            KeyframeTrack(\.glow) {
                LinearKeyframe(0, duration: 2.0)
                CubicKeyframe(0.95, duration: 0.5)
                CubicKeyframe(0, duration: 0.5)
                LinearKeyframe(0, duration: 0.6)
            }
        }
        .accessibilityHidden(true)
    }

    private struct Glint {
        var scale: CGFloat = 1
        var turn: Double = 0
        var glow: Double = 0
    }
}

/// One of your own photographs, decoded off the main thread. The tile is drawn
/// at once on the muted ground and the picture arrives a moment later, the
/// way Photos and Instagram fill a grid, instead of the scroll waiting for it.
struct OwnThumb: View {
    let sighting: Sightings.Sighting
    let maxPixel: CGFloat
    @Environment(Sightings.self) private var sightings
    @State private var img: UIImage?

    var body: some View {
        ZStack {
            Brand.surfaceMuted
            if let img { Image(uiImage: img).resizable().scaledToFill() }
        }
        .task(id: sighting.id) {
            if let hit = sightings.cachedThumbnail(sighting, maxPixel: maxPixel) { img = hit; return }
            guard let url = sightings.photoURL(sighting) else { return }
            let px = maxPixel
            let made = await Task.detached(priority: .userInitiated) {
                Sightings.decodeThumbnail(url, maxPixel: px)
            }.value
            if let made {
                sightings.keepThumbnail(made, for: sighting, maxPixel: maxPixel)
                img = made
            }
        }
    }
}
