// A SCREENSHOT OF A PHOTOGRAPH, found before it is sent (Hidde, 2026-12-20:
// "kunnen we het niet verder automatiseren?", "Ja, doe het"). Two opposite
// edges carry plain bands of one colour, what a phone draws around a picture in
// its album. The photograph is the longest stretch between them, so the album's
// buttons and thumbnails go with the bands. LibraryPicker asks "Did you take this
// photo yourself?"; a yes keeps only the photograph, and nothing is stored.
//
// The rule is scripts/photo_checks.py photo_between_bands(), the reference:
// 813 readers' photographs, every known screenshot found and no other. The
// website's is lib/image-downsize-js.ts, Android's ui/ScreenshotBars.kt.
// Convention: CONVENTIONS.md, "Asking whether somebody took the photograph".

import UIKit

enum ScreenshotBars {

    /// The photograph inside, in the image's own pixels, or nil when the
    /// picture carries no bands.
    static func photograph(in image: CGImage) -> CGRect? {
        let w = CGFloat(image.width), h = CGFloat(image.height)
        if let r = look(image, turned: false) {
            return CGRect(x: 0, y: r.lowerBound * h, width: w, height: (r.upperBound - r.lowerBound) * h).integral
        }
        if let r = look(image, turned: true) {
            return CGRect(x: r.lowerBound * w, y: 0, width: (r.upperBound - r.lowerBound) * w, height: h).integral
        }
        return nil
    }

    /// The same picture without its bands, or nil when it has none.
    static func trimmed(_ image: UIImage) -> UIImage? {
        guard let cg = image.cgImage, image.imageOrientation == .up,
              let r = photograph(in: cg), let cut = cg.cropping(to: r) else { return nil }
        return UIImage(cgImage: cut)
    }

    private static func look(_ image: CGImage, turned: Bool) -> ClosedRange<CGFloat>? {
        // Lines run across the bands: 200 of them, 100 samples each.
        let lines = 200, across = 100
        let w = turned ? lines : across, h = turned ? across : lines
        var px = [UInt8](repeating: 0, count: w * h * 4)
        let drawn = px.withUnsafeMutableBytes { raw -> Bool in
            guard let c = CGContext(data: raw.baseAddress, width: w, height: h, bitsPerComponent: 8,
                                    bytesPerRow: w * 4, space: CGColorSpaceCreateDeviceRGB(),
                                    bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue) else { return false }
            c.interpolationQuality = .medium
            c.draw(image, in: CGRect(x: 0, y: 0, width: w, height: h))
            return true
        }
        guard drawn else { return nil }
        return between(lines: lines, across: across) { line, i, k in
            Double(px[((turned ? i : line) * w + (turned ? line : i)) * 4 + k])
        }
    }

    /// First and last part of the photograph, as shares of the side.
    static func between(lines H: Int, across W: Int,
                        value: (_ line: Int, _ i: Int, _ channel: Int) -> Double) -> ClosedRange<CGFloat>? {
        var flat: [Bool] = [], mean: [[Double]] = []
        for y in 0..<H {
            var m: [Double] = [], worst = 0.0
            for k in 0..<3 {
                var sum = 0.0, sq = 0.0
                for i in 2..<(W - 2) { let v = value(y, i, k); sum += v; sq += v * v }
                let n = Double(W - 4), a = sum / n
                m.append(a); worst = max(worst, sq / n - a * a)
            }
            mean.append(m); flat.append(worst < 1.5)
        }
        func apart(_ a: [Double], _ b: [Double]) -> Double { zip(a, b).map { abs($0 - $1) }.max() ?? 255 }
        guard let t = (0..<12).first(where: { flat[$0] }),
              let b = (0..<12).first(where: { flat[H - 1 - $0] }),
              apart(mean[t], mean[H - 1 - b]) < 10 else { return nil }
        let colour = mean[t]
        var from = 0, to = 0, start = 0, run = 0, bands = 0
        for y in 0...H {
            let band = y < H && flat[y] && apart(mean[y], colour) < 10
            if band { bands += 1 }
            if band || y == H {
                run += 1
                if run == 3 || y == H {
                    let end = y - run + 1
                    if end - start > to - from { from = start; to = end }
                }
            } else {
                if run >= 3 { start = y }
                run = 0
            }
        }
        guard from >= 5, H - to >= 5, to - from >= 40, bands >= 10 else { return nil }
        return CGFloat(from + 1) / CGFloat(H)...CGFloat(to - 1) / CGFloat(H)
    }
}
