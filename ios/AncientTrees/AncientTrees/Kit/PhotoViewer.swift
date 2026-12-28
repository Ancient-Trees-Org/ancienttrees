// The photograph, full screen, and the one place it is opened.
//
// Convention: Apple Photos and every iOS viewer that copies it, recorded in
// CONVENTIONS.md 2026-09-03. People arrive already trained, so none of this is
// ours to invent: pinch to zoom and pan, double tap to zoom in and out at once,
// drag DOWN to dismiss, single tap to hide the chrome and leave only the
// picture. The one people complain about when it is missing is the drag, which
// is the gesture a thumb reaches for first.
//
// The other half is Wikipedia's Media Viewer, for the same reason the website's
// lightbox follows it: our photographs carry licences that oblige a credit, and
// the credit belongs UNDER the picture in the viewer rather than painted over
// the trunk on a card (Hidde, 2026-08-20).
//
// "Open it fully" means the original file, and that is loaded on ZOOM rather
// than on open. The hero is 1280 and arrives instantly from the cache the card
// already filled; an original can be eight thousand pixels across and several
// megabytes, which is a fine thing to fetch for somebody who has just pinched
// into the bark and a rude thing to fetch for somebody who tapped by accident.
// Both go through TreePhoto, so the retry, the gate and the decoded cache are
// the ones the rest of the app already uses.

import SwiftUI

/// How far a magnified photograph may be moved (Hidde, 2026-12-14: "dan kan die
/// alle kanten opschuiven tot je m kwijt bent en een zwart scherm heb").
///
/// Apple Photos' way, and UIScrollView's, which every iOS viewer inherits: a
/// zoomed picture pans only until its own edge meets the screen's edge, so
/// there is always picture under the whole screen (or the picture is centred on
/// an axis where it is smaller than the screen). Past the edge the finger meets
/// rubber: the picture follows ever more slowly, never more than one screen
/// away, and springs back to the edge on release. Pure, so a test holds it;
/// Android's PhotoViewer.kt `PanBounds` is the same arithmetic.
enum PanBounds {
    /// The picture's size once fitted into the box, as `.fit` draws it. An
    /// unknown picture is taken to fill the box, which still bounds the pan.
    static func fitted(_ image: CGSize?, in box: CGSize) -> CGSize {
        guard let image, image.width > 0, image.height > 0, box.width > 0, box.height > 0 else { return box }
        let s = min(box.width / image.width, box.height / image.height)
        return CGSize(width: image.width * s, height: image.height * s)
    }

    /// The furthest the centre may move on each axis at this scale.
    static func limit(image: CGSize?, box: CGSize, scale: CGFloat) -> CGSize {
        let f = fitted(image, in: box)
        return CGSize(width: max(0, (f.width * scale - box.width) / 2),
                      height: max(0, (f.height * scale - box.height) / 2))
    }

    static func clamp(_ o: CGSize, to l: CGSize) -> CGSize {
        CGSize(width: min(max(o.width, -l.width), l.width),
               height: min(max(o.height, -l.height), l.height))
    }

    /// UIScrollView's rubber band, (1 - 1 / (x * 0.55 / d + 1)) * d: the
    /// overshoot grows ever slower and stays under one box `d`.
    static func rubber(_ o: CGSize, to l: CGSize, box: CGSize) -> CGSize {
        func band(_ v: CGFloat, _ lim: CGFloat, _ d: CGFloat) -> CGFloat {
            let over = abs(v) - lim
            guard over > 0, d > 0 else { return v }
            let eased = (1 - 1 / (over * 0.55 / d + 1)) * d
            return (v < 0 ? -1 : 1) * (lim + eased)
        }
        return CGSize(width: band(o.width, l.width, box.width),
                      height: band(o.height, l.height, box.height))
    }
}

/// PINCH THE PHOTOGRAPH WHERE IT STANDS (a reader, 2026-12-18, asked for
/// photographs you can zoom, while the full-screen viewer had it all along:
/// they pinched the page and nothing happened). Instagram's pinch on a photo in
/// the feed; CONVENTIONS.md "Pinching a photograph on its page". Spreading two
/// fingers opens the viewer, already magnified; a tap still opens it whole.
/// Android's PhotoViewer.kt `HeroPinch` is the same number.
enum HeroPinch {
    /// Spread this far before it counts, so two resting fingers open nothing.
    static let opensAt: CGFloat = 1.1
    static func opens(_ magnification: CGFloat) -> Bool { magnification >= opensAt }
}

extension View {
    /// Runs once per pinch, the moment it counts as one.
    func opensOnPinch(_ open: @escaping () -> Void) -> some View { modifier(PinchToOpen(open: open)) }
}

private struct PinchToOpen: ViewModifier {
    let open: () -> Void
    @GestureState private var fired = false

    func body(content: Content) -> some View {
        content
            .simultaneousGesture(MagnifyGesture(minimumScaleDelta: 0.02)
                .updating($fired) { v, fired, _ in if HeroPinch.opens(v.magnification) { fired = true } })
            .onChange(of: fired) { _, now in if now { open() } }
    }
}

struct PhotoViewer: View {
    var photo: Photo? = nil
    /// The whole set, when the tree has more than one (2026-09-12). Empty means
    /// `photo` alone, so every existing call site is unchanged.
    var photos: [Photo] = []
    /// Which one to open on. A thumbnail must open AT ITS OWN PICTURE; opening
    /// every thumbnail on the first is the fault that makes a strip feel broken.
    /// A BINDING, for the reason `startZoomed` is one below: as a plain Int the
    /// number arrived from before the tap, so the first opening on a page showed
    /// the first photograph (Hidde, 2026-12-28; PhotoOpensItselfWalk).
    var startAt: Binding<Int> = .constant(0)
    let title: String
    @Binding var isPresented: Bool
    /// A photograph on this phone rather than one of ours: your own, of a tree
    /// you stood in front of. Same viewer and same gestures; no credit, since
    /// nobody but you is being shown it.
    var local: UIImage? = nil
    /// A picture by address alone, with no licence to credit: somebody's
    /// profile picture, tapped on their profile (Hidde, 2026-11-16;
    /// CONVENTIONS.md "Tapping somebody's profile picture to see it bigger",
    /// WhatsApp's and Facebook's way). Same viewer, same gestures, no credit.
    var remote: URL? = nil
    /// Set only for YOUR photograph of one of our trees (2026-10-12): a bin in
    /// the top bar, then one confirming sheet, the way Apple Photos and Google
    /// Maps ("More, Delete this photo") delete a picture of your own. Nil for
    /// ours and for a tree only you have, whose photograph IS the tree.
    var onDelete: (() -> Void)? = nil
    /// Who sent each visitor's photograph, by Photo.by, as the tree page
    /// already asked the server (PhotoAuthors); empty elsewhere.
    var authors: [String: PhotoAuthors.Row] = [:]
    /// The tree's page, shared from beside the cross (Hidde, 2026-11-24: "is
    /// het logisch om ook een deelknop te hebben op een uitvergrote foto",
    /// then "bouw"). Google Maps' and Airbnb's viewers carry one at the top.
    /// The link, never the file: the page keeps the credit the licence asks
    /// for and brings the person who opens it to the tree. Nil: no button.
    var shareURL: URL? = nil
    var shareMessage: String = ""
    /// Told which picture is on screen as you page, so the page behind can
    /// show the same one when the viewer closes (release walk 2026-11-25:
    /// closed on 2 of 4, the tree page was back on 1). Apple Photos and
    /// Airbnb's gallery come back to where you were.
    var onPage: ((Int) -> Void)? = nil
    /// Opened by a pinch on the page's own photograph: already magnified, as
    /// far as a double tap goes (HeroPinch below).
    /// A binding, not a value: a cover's content is built before the state set in
    /// the same breath has landed, and a plain Bool arrived as the old one
    /// (PinchPhotoWalk, 2026-12-20).
    var startZoomed: Binding<Bool> = .constant(false)
    @State private var confirmingDelete = false

    @State private var scale: CGFloat = 1
    @State private var steady: CGFloat = 1
    @State private var offset: CGSize = .zero
    @State private var settled: CGSize = .zero
    @State private var dragDown: CGFloat = 0
    @State private var chrome = true
    /// Set the first time somebody zooms in, and never unset: once the original
    /// has been asked for there is nothing to gain by dropping it again.
    @State private var wantsOriginal = false
    /// Where in the set we are. Set from `startAt` on appear rather than in an
    /// initialiser, so the memberwise one keeps working at every call site.
    @State private var at = 0
    /// How far the row of pictures follows the finger sideways.
    @State private var swipe: CGFloat = 0
    @State private var width: CGFloat = 390
    /// The screen the picture is fitted into, for PanBounds.
    @State private var box = CGSize(width: 390, height: 844)

    /// The set to page through, and the one photograph on screen. `shown` is
    /// the only thing the picture and the credit read, so they cannot disagree.
    ///
    /// NOT named `set`, which is what this was and which does not compile:
    /// `set` opens a property setter, so the parser reads `private var set: [Photo] {`
    /// as a malformed accessor and says "expected '{' to start setter
    /// definition" 30 lines from anything that looks wrong. Caught by ios.yml
    /// rather than here, this sandbox having no Xcode.
    private var gallery: [Photo] { photos.isEmpty ? (photo.map { [$0] } ?? []) : photos }
    private var shown: Photo? { gallery.indices.contains(at) ? gallery[at] : photo }
    private var original: URL? { shown.flatMap { URL(string: $0.url) } }

    /// Wrap, the way every photo viewer does: paging past the end of three
    /// pictures returns to the first rather than dead-ending. Zoom resets with
    /// the page, because arriving at the next photograph already magnified and
    /// panned to a corner of the last one is disorienting.
    private func page(_ by: Int) {
        guard gallery.count > 1 else { return }
        reset()
        wantsOriginal = false
        withAnimation(.easeInOut(duration: 0.18)) {
            at = ((at + by) % gallery.count + gallery.count) % gallery.count
        }
    }

    var body: some View {
        ZStack {
            Color.black.ignoresSafeArea()
                .opacity(1 - min(dragDown / 400, 0.6))

            // SIDEWAYS LIKE PHOTOS (Hidde, 2026-11-26: "een soort van gekke,
            // heel onlogische overgang. Je verwacht dat het gewoon opzij
            // swipet"): the picture follows the finger and its neighbour slides
            // in beside it, Apple's Photos and every gallery; it used to fade.
            GeometryReader { geo in
                HStack(spacing: 0) {
                    ForEach(gallery.count > 1 ? [-1, 0, 1] : [0], id: \.self) { k in
                        Group {
                            if k == 0 {
                                picture
                                    .scaleEffect(scale)
                                    .offset(x: offset.width, y: offset.height)
                            } else {
                                neighbour(k)
                            }
                        }
                        .frame(width: geo.size.width, height: geo.size.height)
                        .clipped()
                    }
                }
                .offset(x: (gallery.count > 1 ? -geo.size.width : 0) + swipe, y: dragDown)
                .onAppear { width = geo.size.width; box = geo.size }
                .onChange(of: geo.size) { _, s in width = s.width; box = s }
            }
            .ignoresSafeArea()
                .gesture(magnify)
                .simultaneousGesture(pan)
                .onTapGesture(count: 2) { doubleTap() }
                .onTapGesture { withAnimation(.easeInOut(duration: 0.15)) { chrome.toggle() } }

            if chrome {
                VStack {
                    HStack {
                        if onDelete != nil {
                            Button { confirmingDelete = true } label: {
                                Image(systemName: "trash")
                                    .font(.system(size: 15, weight: .semibold))
                                    .foregroundStyle(.white)
                                    .frame(width: 44, height: 44)
                                    .background(.black.opacity(0.45), in: Circle())
                            }
                            .accessibilityLabel("Delete photo")
                            .accessibilityIdentifier("photo-delete")
                        }
                        Spacer()
                        if let shareURL {
                            ShareLink(item: Shared.tag(shareURL, from: "photo"),
                                      subject: Text(title), message: Text(shareMessage)) {
                                Image(systemName: "square.and.arrow.up")
                                    .font(.system(size: 15, weight: .semibold))
                                    .foregroundStyle(.white)
                                    .frame(width: 44, height: 44)
                                    .background(.black.opacity(0.45), in: Circle())
                            }
                            .countsShare("photo")
                            .accessibilityLabel("Share this tree")
                            .accessibilityIdentifier("photo-share")
                        }
                        Button { isPresented = false } label: {
                            Image(systemName: "xmark")
                                .font(.system(size: 15, weight: .semibold))
                                .foregroundStyle(.white)
                                // 44, which is the floor every phone platform
                                // asks of a control and the number appfit reads.
                                .frame(width: 44, height: 44)
                                .background(.black.opacity(0.45), in: Circle())
                        }
                        .accessibilityLabel("Close")
                        .accessibilityIdentifier("photo-close")
                    }
                    .padding(.horizontal, 8)
                    Spacer()
                    VStack(spacing: 6) {
                        // The counter is the affordance, which is how Google
                        // Maps' photo viewer says there is more: no chevrons,
                        // because Apple Photos has none and a swipe is what an
                        // iOS reader already reaches for. It is also the only
                        // thing on screen saying a second picture exists.
                        if gallery.count > 1 {
                            Text("\(at + 1) of \(gallery.count)")
                                .font(.caption2.weight(.semibold))
                                .foregroundStyle(.white.opacity(0.9))
                                .accessibilityIdentifier("photo-count")
                        }
                        // The byline first: a visitor's photograph also carries
                        // a licence line ("Provided by a reader ..."), which
                        // used to win and hid the name, time and heart
                        // (found 2026-11-22 on the Copenhagen mulberry).
                        if let by = shown?.by, let a = authors[by], let name = a.author_name {
                            // A visitor's photograph: who and when, the tree
                            // page's byline (Hidde, 2026-11-20; Google Maps
                            // names the maker and the date in its viewer).
                            HStack(spacing: 5) {
                                // Readable at arm's length (Hidde, 2026-11-26:
                                // "best klein. Is het niet te klein om goed te
                                // gebruiken?"): 15 point, a 22 point face and an
                                // 18 point heart, Instagram's byline size.
                                VisitorFace(name: name, avatar: a.author_avatar, size: 22)
                                Text(name).font(.subheadline.weight(.semibold))
                                if let when = SentAgo.long(a.published_at) {
                                    Text("· \(when)").font(.subheadline).opacity(0.75)
                                }
                                PhotoHeart(photoId: shown?.heartId ?? by.lowercased(), onDark: true, size: 18)
                            }
                            .foregroundStyle(.white.opacity(0.9))
                            .lineLimit(1)
                            .padding(.horizontal, 20)
                        } else if let photo = shown, let credit = Photos.credit(photo) {
                            Text(credit)
                                .font(.caption2)
                                .foregroundStyle(.white.opacity(0.85))
                                .multilineTextAlignment(.center)
                                .padding(.horizontal, 20)
                        }
                    }
                    .padding(.bottom, 16)
                }
                .transition(.opacity)
            }
        }
        .statusBarHidden()
        // A container with the id, so SweepFrames can root the viewer on it and
        // measure its own controls rather than the tree page under it.
        .accessibilityElement(children: .contain)
        .accessibilityIdentifier("photo-viewer")
        .onAppear {
            at = gallery.indices.contains(startAt.wrappedValue) ? startAt.wrappedValue : 0
            if startZoomed.wrappedValue { scale = Self.doubleTapZoom; steady = scale; wantsOriginal = true }
        }
        .onChange(of: at) { _, now in onPage?(now) }
        // The same words as the website's sheet (UIStrings photoDelete*).
        .sheet(isPresented: $confirmingDelete) {
            BrandSheet(
                title: String(localized: "Delete this photo?"),
                message: String(localized: "It leaves your trees. If it is already on the tree's page, it stays there."),
                buttons: [
                    .destructive(String(localized: "Delete photo"), id: "photo-delete-confirm") {
                        confirmingDelete = false
                        onDelete?()
                        isPresented = false
                    },
                    .secondary(String(localized: "Cancel", comment: "button: dismiss the sheet")) { confirmingDelete = false },
                ])
        }
    }

    /// The picture beside this one, drawn while the finger pulls it in.
    @ViewBuilder private func neighbour(_ k: Int) -> some View {
        let n = max(gallery.count, 1)
        let i = ((at + k) % n + n) % n
        if gallery.indices.contains(i) {
            TreePhoto(url: gallery[i].full, contentMode: .fit) { ProgressView().tint(.white) }
        }
    }

    @ViewBuilder private var picture: some View {
        ZStack {
            if let local {
                Image(uiImage: local).resizable().aspectRatio(contentMode: .fit)
            } else if let remote {
                TreePhoto(url: remote, contentMode: .fit) {
                    ProgressView().tint(.white)
                }
            } else if let photo = shown {
                TreePhoto(url: photo.full, contentMode: .fit) {
                    ProgressView().tint(.white)
                }
                // Laid OVER the hero rather than replacing it, so the picture
                // never blinks back to a spinner while the big file is on its
                // way.
                if wantsOriginal, let original {
                    TreePhoto(url: original, contentMode: .fit) { Color.clear }
                }
            }
        }
    }

    /// The size of the picture on screen, from the cache TreePhoto drew it
    /// from; nil until it has arrived (PanBounds then bounds by the screen).
    private var imageSize: CGSize? {
        if let local { return local.size }
        if let remote { return ImageStore.shared.cached(remote)?.size }
        guard let photo = shown else { return nil }
        let big = wantsOriginal ? original.flatMap { ImageStore.shared.cached($0) } : nil
        return (big ?? photo.full.flatMap { ImageStore.shared.cached($0) })?.size
    }

    private func limit(_ s: CGFloat) -> CGSize {
        PanBounds.limit(image: imageSize, box: box, scale: s)
    }

    private var magnify: some Gesture {
        MagnifyGesture()
            .onChanged { v in
                scale = max(1, min(steady * v.magnification, 6))
                // Zooming out pulls the picture back in with it, so it never
                // shrinks off to one side of a black screen.
                offset = PanBounds.clamp(offset, to: limit(scale))
                settled = offset
            }
            .onEnded { _ in
                steady = scale
                if scale > 1.2 { wantsOriginal = true }
                if scale <= 1 { reset() }
            }
    }

    private var pan: some Gesture {
        DragGesture()
            .onChanged { v in
                // At rest the drag is the dismissal; zoomed in it is panning,
                // because somebody moving around a trunk must not be thrown out
                // of the viewer for dragging downward.
                if scale > 1 {
                    let want = CGSize(width: settled.width + v.translation.width,
                                      height: settled.height + v.translation.height)
                    offset = PanBounds.rubber(want, to: limit(scale), box: box)
                } else {
                    // Both directions follow the finger now: down to close,
                    // sideways to page, the row sliding with it (2026-11-26).
                    let d = v.translation
                    if abs(d.width) > abs(d.height) {
                        dragDown = 0
                        if gallery.count > 1 { swipe = d.width }
                    } else {
                        swipe = 0
                        dragDown = max(0, d.height)
                    }
                }
            }
            .onEnded { v in
                if scale > 1 {
                    // Back to the edge, the way a scroll view springs.
                    let edge = PanBounds.clamp(offset, to: limit(scale))
                    withAnimation(.spring(duration: 0.3)) { offset = edge }
                    settled = edge
                    return
                }
                let d = v.translation
                // Which gesture it WAS is decided at the end by the axis that
                // moved further, so a slightly crooked swipe still does what
                // the thumb meant. Same rule as the website's lightbox.
                let flick = v.predictedEndTranslation.width
                if abs(d.width) > abs(d.height), gallery.count > 1,
                   abs(d.width) > width * 0.25 || abs(flick) > width * 0.5 {
                    let by = d.width < 0 ? 1 : -1
                    withAnimation(.easeOut(duration: 0.22)) {
                        swipe = by == 1 ? -width : width
                        dragDown = 0
                    } completion: {
                        // The neighbour is now in the middle: it becomes the
                        // picture and the row stands still again, unanimated.
                        var t = Transaction(); t.disablesAnimations = true
                        withTransaction(t) {
                            reset()
                            wantsOriginal = false
                            at = ((at + by) % gallery.count + gallery.count) % gallery.count
                            swipe = 0
                        }
                    }
                } else if abs(d.width) > abs(d.height) {
                    withAnimation(.spring(duration: 0.25)) { swipe = 0 }
                } else if d.height > 90 {
                    isPresented = false
                } else {
                    withAnimation(.easeOut(duration: 0.2)) { dragDown = 0 }
                }
            }
    }

    static let doubleTapZoom: CGFloat = 2.5

    private func doubleTap() {
        withAnimation(.easeInOut(duration: 0.2)) {
            if scale > 1 { reset() } else { scale = Self.doubleTapZoom; steady = scale; wantsOriginal = true }
        }
    }

    private func reset() {
        scale = 1; steady = 1; offset = .zero; settled = .zero
    }
}
