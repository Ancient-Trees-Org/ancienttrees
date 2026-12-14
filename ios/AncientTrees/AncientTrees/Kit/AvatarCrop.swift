// The arithmetic of "Move and Scale" for a profile picture (Screens/AvatarCropper.swift).
//
// The photo is drawn under a circle of diameter `d`. At zoom 1 its short side
// exactly fills the circle; the person may zoom to `maxZoom` and drag, but never
// so far that an edge of the photo shows inside the circle. What is kept is the
// square behind the circle, in the photo's own pixels.
//
// Written three times on purpose, one per platform, with the same numbers:
// android/.../ui/AvatarCrop.kt and site/src/lib/avatar-crop-js.ts. The tests
// on each side hold the same cases (AvatarCropTests, AvatarCropTest).

import CoreGraphics

enum AvatarCrop {
    static let maxZoom: CGFloat = 4

    /// Display scale: photo pixels to screen points.
    static func scale(image: CGSize, d: CGFloat, zoom: CGFloat) -> CGFloat {
        let short = max(1, min(image.width, image.height))
        return d / short * min(max(zoom, 1), maxZoom)
    }

    /// The offset of the photo's centre from the circle's centre, kept so the
    /// circle never shows past an edge of the photo.
    static func clamp(offset: CGSize, image: CGSize, d: CGFloat, zoom: CGFloat) -> CGSize {
        let k = scale(image: image, d: d, zoom: zoom)
        let mx = max(0, (image.width * k - d) / 2)
        let my = max(0, (image.height * k - d) / 2)
        return CGSize(width: min(max(offset.width, -mx), mx),
                      height: min(max(offset.height, -my), my))
    }

    /// The square of the photo, in its pixels, that sits behind the circle.
    static func rect(image: CGSize, d: CGFloat, zoom: CGFloat, offset: CGSize) -> CGRect {
        let k = scale(image: image, d: d, zoom: zoom)
        let o = clamp(offset: offset, image: image, d: d, zoom: zoom)
        let side = d / k
        let cx = image.width / 2 - o.width / k
        let cy = image.height / 2 - o.height / k
        return CGRect(x: cx - side / 2, y: cy - side / 2, width: side, height: side)
    }
}
