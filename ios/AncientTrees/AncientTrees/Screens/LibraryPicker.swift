// Choosing a photograph you already have, and finding out where it was taken.
//
// Hidde, 2026-08-28: "wat als ik een mooie foto op mn fotorol heb staan en die
// boom wil ik toevoegen en ik weet waar die staat." He could not. The collect
// flow took the position from CoreLocation at the moment of the shutter, which
// is right for a tree you are standing in front of and useless for one you
// photographed last spring.
//
// Convention: iNaturalist. The camera roll is the ordinary route there, not an
// exception, and the date, time and location are read from the photograph
// itself; anything missing or misread is corrected by the person afterwards. A
// photograph with no location is never refused, it is simply incomplete.
// CONVENTIONS.md carries the entry and its sources.
//
// Convention: Apple. PHPickerViewController is the picker, and to learn where a
// photograph was taken it has to be built with PHPickerConfiguration(photoLibrary:)
// so the result carries an assetIdentifier. The location then comes off the
// PHAsset. UIImagePickerController, which the camera path still uses and should,
// hands back a bare UIImage with every scrap of metadata gone.
//
// NO PERMISSION IS ASKED, since 2026-10-12. It used to ask for read access to
// the whole library to read the coordinate off the PHAsset, and somebody who
// answered "Limited" was asked to select more photos again every time a new
// one was taken (Hidde: "why can't I just give full access to photos I have to
// allow everytime for the new photos"). The picker runs outside the app and
// needs no permission, and it hands over the file with its own location and
// date unless the person switches location off in the picker's Options. That
// is the iNaturalist and Google Maps behaviour: choose, and nothing is asked.
// A library that WAS authorised before still gets the asset read, which is
// right even for a file whose GPS block was stripped.
//
// SEVERAL AT ONCE (Hidde, 2026-10-12: "I'm not able to add multiple photos at
// once"). The first one chosen is the tree's picture and the rest are its
// further photographs, the same split the tree page's "More photographs" row
// uses. Each is decoded straight to a downsampled image, never at full size,
// because four 48 megapixel photographs held as full bitmaps is how a picker
// runs a phone out of memory.

import CoreLocation
import ImageIO
import Photos
import PhotosUI
import SwiftUI
import UniformTypeIdentifiers

// A SCREENSHOT IS ASKED ABOUT (Hidde, 2026-12-20). When a chosen picture carries
// the bands a phone draws around a photograph in its album, the picker stays and
// the sheet asks whether they took it. Yes: the bands come off and it goes on as
// any other. No: that picture is left out, and with nothing left the picker is
// still there to choose another.
struct LibraryPicker: View {
    /// How many may be chosen at once. One for the sign, several for a tree.
    var limit: Int = 1
    var onPicked: (LibrarySheet.Picked?) -> Void
    @Environment(\.dismiss) private var dismiss
    @State private var asking: LibrarySheet.Picked?
    @State private var showing = false
    @State private var yes = false
    @State private var round = 0

    typealias Picked = LibrarySheet.Picked

    var body: some View {
        LibrarySheet(limit: limit) { p in
            if let p, p.hasScreenshot {
                asking = p
                yes = false
                showing = true
            } else { finish(p) }
        }
        .id(round)
        .ignoresSafeArea()
        .sheet(isPresented: $showing, onDismiss: answered) {
            BrandSheet(title: String(localized: "Did you take this photo yourself?"),
                       message: String(localized: "It looks like a screenshot. We can only use photos you took yourself."),
                       buttons: [
                        .primary(String(localized: "Yes, I took it"), id: "own-photo-yes") { yes = true; showing = false },
                        .secondary(String(localized: "No", comment: "answer to: did you take this photo yourself"), id: "own-photo-no") { showing = false },
                       ])
        }
    }

    private func answered() {
        guard let p = asking else { return }
        asking = nil
        if let left = yes ? p.trimmed() : p.withoutScreenshots() { finish(left) } else { round += 1 }
    }

    private func finish(_ p: Picked?) {
        onPicked(p)
        dismiss()
    }
}

/// Apple's picker itself.
struct LibrarySheet: UIViewControllerRepresentable {

    struct Picked {
        var image: UIImage
        /// Nil when the photograph does not say, which is ordinary: a
        /// screenshot, a download, anything forwarded through a messenger, or
        /// a phone with location off for the camera.
        var coordinate: CLLocationCoordinate2D?
        var taken: Date?
        /// Further photographs chosen with this one, in the order chosen.
        var extras: [UIImage] = []
        /// When each of them was taken, in the same order, nil where its file
        /// does not say (2026-11-20: an extra carried no date of its own).
        var extraDates: [Date?] = []
        /// Where each of them was taken, in the same order, nil where its file
        /// does not say.
        var extraPlaces: [CLLocationCoordinate2D?] = []
        /// WHERE THE TREE STANDS. Photographs chosen together are of one tree,
        /// so the first of them that says where it was taken answers for all.
        /// Until 2026-12-27 only the lead's place was read, and a lead without
        /// one asked "Where does it stand?" while the next photograph knew.
        var place: CLLocationCoordinate2D? { coordinate ?? extraPlaces.lazy.compactMap { $0 }.first }
        /// The month each extra was taken, for `Sightings.record`.
        var extraMonths: [Int?] { extraDates.map(Sightings.month(of:)) }

        var hasScreenshot: Bool { ([image] + extras).contains { ScreenshotBars.trimmed($0) != nil } }

        /// After their yes: only the photograph of each.
        func trimmed() -> Picked {
            var p = self
            p.image = ScreenshotBars.trimmed(image) ?? image
            p.extras = extras.map { ScreenshotBars.trimmed($0) ?? $0 }
            return p
        }

        /// After their no: the others, the first of them leading, or nil.
        func withoutScreenshots() -> Picked? {
            let dates = [taken] + extraDates
            let places = [coordinate] + extraPlaces
            let kept = ([image] + extras).enumerated().filter { ScreenshotBars.trimmed($0.element) == nil }
            guard let first = kept.first else { return nil }
            var p = self
            p.image = first.element
            // Each keeps its own place: the one left out takes its place with it.
            p.coordinate = first.offset < places.count ? places[first.offset] : nil
            p.taken = first.offset < dates.count ? dates[first.offset] : nil
            p.extras = kept.dropFirst().map(\.element)
            p.extraDates = kept.dropFirst().map { $0.offset < dates.count ? dates[$0.offset] : nil }
            p.extraPlaces = kept.dropFirst().map { $0.offset < places.count ? places[$0.offset] : nil }
            return p
        }
    }

    let limit: Int
    var onPicked: (Picked?) -> Void

    func makeUIViewController(context: Context) -> PHPickerViewController {
        var config = PHPickerConfiguration(photoLibrary: .shared())
        config.filter = .images
        config.selectionLimit = limit
        config.selection = .ordered
        // The original file rather than a transcoded copy, so what EXIF there
        // is survives the trip when we have to fall back to reading it.
        config.preferredAssetRepresentationMode = .current
        let p = PHPickerViewController(configuration: config)
        p.delegate = context.coordinator
        return p
    }

    func updateUIViewController(_ c: PHPickerViewController, context: Context) {}

    func makeCoordinator() -> Coordinator { Coordinator(self) }

    /// WHERE THE COORDINATE COMES FROM, as a decision rather than a line buried
    /// in the delegate, because there are three answers and only one of them
    /// can be produced on a machine with no photo library.
    ///
    /// The asset wins: it is the library's own record and it is right even for
    /// a photograph whose file has been stripped. EXIF is the fallback for the
    /// case where the asset cannot be read, which is a refused library. Neither
    /// is an error when it comes back empty. An asset placed at 0,0 is a
    /// photograph imported with a cleared GPS block (sighting 3b94cd2e,
    /// 2026-12-13, landed in the Atlantic): no place, like the EXIF case.
    static func coordinate(assetLocation: CLLocation?,
                           exif: CLLocationCoordinate2D?) -> CLLocationCoordinate2D? {
        if let l = assetLocation,
           !(l.coordinate.latitude == 0 && l.coordinate.longitude == 0) {
            return l.coordinate
        }
        if let e = exif, e.latitude == 0 && e.longitude == 0 { return nil }
        return exif
    }

    /// A coordinate out of an image file's own GPS block. Nil for the many
    /// photographs that carry none, and nil for a malformed one.
    static func exifCoordinate(in properties: [CFString: Any]) -> CLLocationCoordinate2D? {
        guard let gps = properties[kCGImagePropertyGPSDictionary] as? [CFString: Any],
              let lat = gps[kCGImagePropertyGPSLatitude] as? Double,
              let lng = gps[kCGImagePropertyGPSLongitude] as? Double
        else { return nil }
        let north = (gps[kCGImagePropertyGPSLatitudeRef] as? String ?? "N") == "N"
        let east = (gps[kCGImagePropertyGPSLongitudeRef] as? String ?? "E") == "E"
        // 0,0 is in the Atlantic and is what a cleared GPS block looks like.
        if lat == 0 && lng == 0 { return nil }
        return CLLocationCoordinate2D(latitude: north ? lat : -lat,
                                      longitude: east ? lng : -lng)
    }

    final class Coordinator: NSObject, PHPickerViewControllerDelegate {
        nonisolated deinit {}  // no MainActor hop on the way out: SheetDragClock in BottomSheet.swift says why
        let parent: LibrarySheet
        init(_ p: LibrarySheet) { parent = p }

        func picker(_ picker: PHPickerViewController, didFinishPicking results: [PHPickerResult]) {
            guard let result = results.first else {
                parent.onPicked(nil)
                return
            }
            let rest = Array(results.dropFirst())
            // 2400 is what Sightings keeps (1600) with room to spare; an account
            // that keeps a large copy too needs the pixels for it.
            let side = LargePhotos.shared.on ? Int(LargePhotos.maxPixel) : 2400
            Task {
                var picked = await Self.read(result, side: side)
                // One at a time rather than in parallel: each is a decode of
                // a large file, and running four at once is the memory spike
                // this file exists to avoid.
                var more: [UIImage] = []
                var dates: [Date?] = []
                var places: [CLLocationCoordinate2D?] = []
                for r in rest {
                    if let p = await Self.read(r, side: side) {
                        more.append(p.image)
                        dates.append(p.taken)
                        places.append(p.coordinate)
                    }
                }
                picked?.extras = more
                picked?.extraDates = dates
                picked?.extraPlaces = places
                await MainActor.run {
                    parent.onPicked(picked)
                }
            }
        }

        static func read(_ result: PHPickerResult, side: Int) async -> Picked? {
            let file = await fileContents(result.itemProvider, side: side)
            var image = file.image
            if image == nil { image = await loadImage(result.itemProvider) }
            guard let image else { return nil }
            var assetLocation: CLLocation?
            var taken: Date?
            // Only a library already authorised in full: touching PHAsset
            // otherwise raises the very prompt this picker no longer needs.
            if PHPhotoLibrary.authorizationStatus(for: .readWrite) == .authorized,
               let id = result.assetIdentifier {
                let assets = PHAsset.fetchAssets(withLocalIdentifiers: [id], options: nil)
                if let asset = assets.firstObject {
                    assetLocation = asset.location.flatMap {
                        $0.coordinate.latitude == 0 && $0.coordinate.longitude == 0 ? nil : $0
                    }
                    taken = asset.creationDate
                }
            }
            var exif: CLLocationCoordinate2D?
            if assetLocation == nil || taken == nil {
                exif = exifCoordinate(in: file.properties)
                if taken == nil { taken = exifDate(in: file.properties) }
            }
            return Picked(image: image,
                          coordinate: coordinate(assetLocation: assetLocation, exif: exif),
                          taken: taken)
        }

        private static func loadImage(_ provider: NSItemProvider) async -> UIImage? {
            guard provider.canLoadObject(ofClass: UIImage.self) else { return nil }
            return await withCheckedContinuation { cont in
                provider.loadObject(ofClass: UIImage.self) { object, _ in
                    cont.resume(returning: object as? UIImage)
                }
            }
        }

        /// The file's own metadata block AND the picture, downsampled while
        /// it is decoded, from one read of the file. Done inside the closure
        /// because loadFileRepresentation deletes its file the moment the
        /// closure returns. Decoding straight to `side` pixels
        /// never holds the full bitmap in memory.
        private static func fileContents(_ provider: NSItemProvider, side: Int) async
            -> (image: UIImage?, properties: [CFString: Any]) {
            await withCheckedContinuation { cont in
                _ = provider.loadFileRepresentation(forTypeIdentifier: UTType.image.identifier) { url, _ in
                    guard let url,
                          let src = CGImageSourceCreateWithURL(url as CFURL, nil)
                    else { cont.resume(returning: (nil, [:])); return }
                    let props = CGImageSourceCopyPropertiesAtIndex(src, 0, nil)
                        as? [CFString: Any] ?? [:]
                    let opts: [CFString: Any] = [
                        kCGImageSourceCreateThumbnailFromImageAlways: true,
                        kCGImageSourceCreateThumbnailWithTransform: true,
                        kCGImageSourceShouldCacheImmediately: true,
                        kCGImageSourceThumbnailMaxPixelSize: side,
                    ]
                    let cg = CGImageSourceCreateThumbnailAtIndex(src, 0, opts as CFDictionary)
                    cont.resume(returning: (cg.map { UIImage(cgImage: $0) }, props))
                }
            }
        }

        private static func exifDate(in properties: [CFString: Any]) -> Date? {
            guard let exif = properties[kCGImagePropertyExifDictionary] as? [CFString: Any],
                  let text = exif[kCGImagePropertyExifDateTimeOriginal] as? String
            else { return nil }
            let f = DateFormatter()
            f.dateFormat = "yyyy:MM:dd HH:mm:ss"
            return f.date(from: text)
        }
    }
}
