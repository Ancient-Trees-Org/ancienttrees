// Your photograph of a tree as a picture to send: the tree you added that has
// no page yet (mine-share), and since 2026-12-18 also your photograph on the
// page of one of ours (tree-your-photo-share), beside the link.
//
// CONVENTION: Strava, and for the tree with no page it has our exact problem.
// A tree only you have holds no address on the web (TreeDetail says so where
// it withholds the toolbar's share button), so there is nothing to send
// anybody and a link would be an invention. Strava answers this by sharing an
// IMAGE rather than a URL: tap share on an activity and it draws a card from
// your own photograph or your map, puts the facts and its own mark on it, and
// hands that to the system sheet. If the activity carries photographs it asks
// which one; ours always has one, so it never asks.
//
// Read 2026-09-02:
// - https://support.strava.com/hc/en-us/articles/221089587-Sharing-Your-Strava-Activities
// See CONVENTIONS.md, "Sharing something you made that has no page".
//
// THE LOOK (Hidde, 2026-12-18): the words on the photograph, only the name
// bold, the place regular under it, our icon beside the address once at the
// foot. And THE CARD TAKES THE PHOTOGRAPH'S SHAPE ("het ligt ook erg aan of de
// foto landscape of portrait is"): 3:4 for a standing phone photograph, 4:3
// for a lying one, anything between as it is, so the tree is not cut off.
// The numbers live once in data/share-card.json, for this, Android's
// ShareCard.kt and the website's share-card-js.ts; qa
// check_the_share_card_is_one_look() refuses a push where one differs.

import SwiftUI
import UIKit

enum ShareCard {

    // data/share-card.json, in pixels.
    static let short: CGFloat = 1080
    static let minRatio: CGFloat = 0.75
    static let maxRatio: CGFloat = 1.3333
    static let pad: CGFloat = 64
    static let nameSize: CGFloat = 86
    static let nameLine: CGFloat = 95
    static let nameLines = 3
    static let nameMinScale: CGFloat = 0.6
    static let placeSize: CGFloat = 50
    static let placeLine: CGFloat = 64
    static let placeGap: CGFloat = 14
    static let markGap: CGFloat = 46
    static let icon: CGFloat = 64
    static let iconRadius: CGFloat = 15
    static let iconGap: CGFloat = 18
    static let addressSize: CGFloat = 42
    static let shadeAbove: CGFloat = 240
    static let shadeHalfway: CGFloat = 0.1
    static let shadeAtName: CGFloat = 0.36
    static let shadeAtFoot: CGFloat = 0.74

    /// The photograph's own shape, held between 3:4 and 4:3, the short side
    /// always 1080. No photograph: the standing card.
    static func size(for photo: CGSize?) -> CGSize {
        guard let p = photo, p.width > 0, p.height > 0 else {
            return CGSize(width: short, height: (short / minRatio).rounded())
        }
        let ratio = min(maxRatio, max(minRatio, p.width / p.height))
        return ratio >= 1 ? CGSize(width: (short * ratio).rounded(), height: short)
                          : CGSize(width: short, height: (short / ratio).rounded())
    }

    /// The card. Never nil: a sighting whose photograph has gone missing still
    /// gets one with the species mark on it, the same fallback the page itself
    /// shows, because a share button that disappears in one case is a control
    /// nobody learns. `species` is only for that mark.
    @MainActor
    static func render(photo: UIImage?, name: String, place: String?, species: String? = nil) -> UIImage {
        let size = size(for: photo?.size)
        // 1, because the numbers are already pixels. Leaving it at the screen's
        // scale would draw a 3240 point card on a modern phone.
        let format = UIGraphicsImageRendererFormat()
        format.scale = 1
        format.opaque = true
        return UIGraphicsImageRenderer(size: size, format: format).image { ctx in
            if let photo {
                let k = max(size.width / photo.size.width, size.height / photo.size.height)
                let w = photo.size.width * k, h = photo.size.height * k
                photo.draw(in: CGRect(x: (size.width - w) / 2, y: (size.height - h) / 2, width: w, height: h))
            } else {
                // A DESIGNED CARD, not the page's grey placeholder blown up:
                // alone in somebody's story that reads as a picture that failed
                // to load. The brand's dark green, and the mark large on it.
                UIColor(Brand.canopy).setFill()
                ctx.fill(CGRect(origin: .zero, size: size))
                let mark = ImageRenderer(content: SpeciesMark(species: species ?? "", color: .white.opacity(0.22))
                    .frame(width: 560, height: 560))
                mark.scale = 1
                mark.uiImage?.draw(at: CGPoint(x: (size.width - 560) / 2, y: (size.height - 560) / 2 - 80))
            }

            let inner = size.width - 2 * pad
            var scale: CGFloat = 1
            var nameFont = face("Gabarito-Bold", nameSize)
            var lines = balanced(name, font: nameFont, width: inner)
            while (lines.count > nameLines || lines.contains { width($0, nameFont) > inner }), scale > nameMinScale {
                scale -= 0.05
                nameFont = face("Gabarito-Bold", nameSize * scale)
                lines = balanced(name, font: nameFont, width: inner)
            }
            lines = Array(lines.prefix(nameLines))
            let shownPlace = place?.trimmingCharacters(in: .whitespaces) ?? ""
            let markTop = size.height - pad - icon
            let placeTop = markTop - markGap - (shownPlace.isEmpty ? 0 : placeLine)
            let nameTop = placeTop - (shownPlace.isEmpty ? 0 : placeGap) - CGFloat(lines.count) * nameLine * scale

            // Darker from above the name down: the words need a ground on a
            // white sky as much as on a dark hedge, and the rest stays the
            // photograph. A soft start, or a white sky shows an edge.
            let top = max(0, nameTop - shadeAbove)
            let at = (nameTop - top) / (size.height - top)
            let stops = [0, shadeHalfway, shadeAtName, shadeAtFoot].map { UIColor(white: 0, alpha: $0).cgColor }
            if let g = CGGradient(colorsSpace: CGColorSpaceCreateDeviceRGB(), colors: stops as CFArray,
                                  locations: [0, at / 2, at, 1]) {
                ctx.cgContext.drawLinearGradient(g, start: CGPoint(x: 0, y: top),
                                                 end: CGPoint(x: 0, y: size.height), options: [])
            }

            for (i, line) in lines.enumerated() {
                draw(line, nameFont, middle: nameTop + (CGFloat(i) + 0.5) * nameLine * scale, x: pad, width: inner)
            }
            if !shownPlace.isEmpty {
                draw(shownPlace, face("Gabarito-Regular", placeSize), middle: placeTop + placeLine / 2, x: pad, width: inner)
            }
            draw("ancienttrees.app", face("Gabarito-Regular", addressSize), middle: markTop + icon / 2,
                 x: pad + icon + iconGap, width: inner)
            let box = CGRect(x: pad, y: markTop, width: icon, height: icon)
            UIBezierPath(roundedRect: box, cornerRadius: iconRadius).addClip()
            UIImage(named: "ShareIcon")?.draw(in: box)
        }
    }

    /// "Heemstede, Netherlands", and only "Singapore" where city and country
    /// are one.
    static func place(_ city: String, _ country: String?) -> String {
        let shown = PlaceShown.name(city)
        guard let country, !country.isEmpty, country != city else { return shown }
        return shown + ", " + PlaceShown.country(country)
    }

    private static func face(_ name: String, _ size: CGFloat) -> UIFont {
        UIFont(name: name, size: size) ?? .systemFont(ofSize: size, weight: name.hasSuffix("Bold") ? .bold : .regular)
    }

    private static func width(_ s: String, _ font: UIFont) -> CGFloat {
        (s as NSString).size(withAttributes: [.font: font]).width
    }

    private static func draw(_ s: String, _ font: UIFont, middle: CGFloat, x: CGFloat, width: CGFloat) {
        let cut = NSMutableParagraphStyle()
        cut.lineBreakMode = .byTruncatingTail
        let h = (s as NSString).size(withAttributes: [.font: font]).height
        (s as NSString).draw(in: CGRect(x: x, y: middle - h / 2, width: width, height: h),
                             withAttributes: [.font: font, .foregroundColor: UIColor.white, .paragraphStyle: cut])
    }

    /// The fewest lines that fit, then as even as those lines can be, so a
    /// name never leaves one word alone on its last line.
    static func balanced(_ text: String, font: UIFont, width limit: CGFloat) -> [String] {
        let words = text.split(whereSeparator: \.isWhitespace).map(String.init)
        // Japanese has no spaces to break on: any letter will do.
        if words.count == 1, width(text, font) > limit { return broken(words[0].map(String.init), "", font, limit) }
        var best = broken(words, " ", font, limit)
        let fewest = best.count
        var w = limit - 20
        while w > limit / 3 {
            let t = broken(words, " ", font, w)
            if t.count > fewest || t.contains(where: { width($0, font) > w }) { break }
            best = t
            w -= 20
        }
        return best
    }

    private static func broken(_ words: [String], _ glue: String, _ font: UIFont, _ limit: CGFloat) -> [String] {
        var lines: [String] = [], line = ""
        for w in words {
            let next = line.isEmpty ? w : line + glue + w
            if !line.isEmpty, width(next, font) > limit { lines.append(line); line = w } else { line = next }
        }
        if !line.isEmpty { lines.append(line) }
        return lines
    }
}
