// "Move and Scale" for a profile picture, after it is picked.
//
// THE CONVENTION (Hidde, 2026-12-14, "bouw dit na", after an Android tester
// wrote "ik wil mijn profielfoto kunnen inzoomen of uitsnijden"; CONVENTIONS.md
// "Cropping a profile picture"): WhatsApp, Instagram and Apple's own photo
// picker with editing on (Contacts) show the picked photo full screen under a
// circle, the rest dimmed; you pinch to zoom and drag to move, and the photo
// never leaves a gap inside the circle. Cancel keeps nothing, Choose keeps the
// square behind the circle. The title is Apple's own words for it.
//
// The arithmetic is Kit/AvatarCrop.swift, the same numbers as Android and web.

import SwiftUI

struct AvatarCropper: View {
    let image: UIImage
    let onCancel: () -> Void
    let onChoose: (UIImage) -> Void

    @State private var zoom: CGFloat = 1
    @State private var zoomAtStart: CGFloat = 1
    @State private var offset: CGSize = .zero
    @State private var offsetAtStart: CGSize = .zero

    var body: some View {
        GeometryReader { geo in
            let d = max(120, min(geo.size.width - 32, geo.size.height - 220))
            let k = AvatarCrop.scale(image: image.size, d: d, zoom: zoom)
            ZStack {
                Color.black.ignoresSafeArea()
                Image(uiImage: image)
                    .resizable()
                    .frame(width: image.size.width * k, height: image.size.height * k)
                    .offset(offset)
                    .position(x: geo.size.width / 2, y: geo.size.height / 2)
                // The dimmed world outside the circle, and its rim.
                Rectangle()
                    .fill(Color.black.opacity(0.55))
                    .mask {
                        Rectangle()
                            .overlay(Circle().frame(width: d, height: d).blendMode(.destinationOut))
                            .compositingGroup()
                    }
                    .allowsHitTesting(false)
                Circle()
                    .stroke(Color.white.opacity(0.9), lineWidth: 1)
                    .frame(width: d, height: d)
                    .allowsHitTesting(false)
            }
            .contentShape(.rect)
            .gesture(
                SimultaneousGesture(
                    MagnifyGesture()
                        .onChanged { v in
                            zoom = min(max(zoomAtStart * v.magnification, 1), AvatarCrop.maxZoom)
                            offset = AvatarCrop.clamp(offset: offset, image: image.size, d: d, zoom: zoom)
                        }
                        .onEnded { _ in zoomAtStart = zoom; offsetAtStart = offset },
                    DragGesture()
                        .onChanged { v in
                            let raw = CGSize(width: offsetAtStart.width + v.translation.width,
                                             height: offsetAtStart.height + v.translation.height)
                            offset = AvatarCrop.clamp(offset: raw, image: image.size, d: d, zoom: zoom)
                        }
                        .onEnded { _ in offsetAtStart = offset }
                )
            )
            .overlay(alignment: .top) {
                Text("Move and Scale")
                    .font(.headline)
                    .foregroundStyle(.white)
                    .padding(.top, 16)
            }
            .overlay(alignment: .bottom) {
                HStack {
                    Button("Cancel") { onCancel() }
                        .accessibilityIdentifier("avatar-crop-cancel")
                    Spacer()
                    Button("Choose") { onChoose(cropped(d: d)) }
                        .fontWeight(.semibold)
                        .accessibilityIdentifier("avatar-crop-choose")
                }
                .font(.body)
                .foregroundStyle(.white)
                .frame(minHeight: 44)
                .padding(.horizontal, 20)
                .padding(.bottom, 12)
            }
        }
        .accessibilityElement(children: .contain)
        .accessibilityIdentifier("avatar-cropper")
        .statusBarHidden()
    }

    /// The square behind the circle, at 512 pixels (what ProfileEditor uploads).
    private func cropped(d: CGFloat) -> UIImage {
        let r = AvatarCrop.rect(image: image.size, d: d, zoom: zoom, offset: offset)
        let side: CGFloat = min(512, max(1, r.width))
        let s = side / r.width
        let format = UIGraphicsImageRendererFormat.default()
        format.scale = 1
        return UIGraphicsImageRenderer(size: CGSize(width: side, height: side), format: format).image { _ in
            image.draw(in: CGRect(x: -r.minX * s, y: -r.minY * s,
                                  width: image.size.width * s, height: image.size.height * s))
        }
    }
}
