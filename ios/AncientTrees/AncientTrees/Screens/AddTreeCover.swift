// THE TREE YOU ARE ADDING, on Edit tree's own screen (Hidde, 2026-12-30: "cant we
// just use that one twice so we keep it consistent"). Contacts does the same: New
// contact and Edit contact are one screen, over what you came from (CONVENTIONS.md,
// "Adding a tree: straight to its page"). It rises once
// the add sheet is all the way down, because iOS drops a second one asked for
// while the first still moves.
import SwiftUI

struct AddTreeCover: ViewModifier {
    let catalogue: Catalogue
    let objects: (AnyView) -> AnyView
    /// Goes up each time the root's sheet is down.
    let sheetDown: Int
    /// Handed over, not read from the environment: the root hangs above it.
    let navigator: Navigator
    let sightings: Sightings
    @State private var open: Sightings.Sighting?

    func body(content: Content) -> some View {
        content
            .onChange(of: sheetDown) { _, _ in rise() }
            .background {
                Color.clear.fullScreenCover(item: $open, onDismiss: { navigator.addScreenUp = false }) { s in
                    addScreen(s)
                }
            }
    }

    private func addScreen(_ s: Sightings.Sighting) -> AnyView {
        objects(AnyView(EditTree(
            sighting: s, catalogue: catalogue,
            nearbySpecies: catalogue.trees
                .filter { $0.distanceKm(from: s.lat, s.lng) < 3 && !$0.commonName.isEmpty }
                .map(\.commonName),
            onRemove: {},
            onAdded: { saved, place in navigator.savedTree = .init(id: saved.id, place: place) })))
    }

    private func rise() {
        guard let id = navigator.adding else { return }
        navigator.adding = nil
        guard let s = sightings.all.first(where: { $0.id == id }) else { return }
        navigator.addScreenUp = true
        open = s
    }
}
