// THE CARD TO SHARE, OVER YOUR OWN TREES (Hidde, 2026-12-30: "it would make more
// sense that your profile is at the background of that overlay showing it as part
// of your collection, not the editing screen of the tree"). iNaturalist lands you
// on your own page with the new observation on top; CONVENTIONS.md, "Landing after
// you have added something". It stood over the tree's page until build 56.
import SwiftUI

struct SavedTreeSheet: ViewModifier {
    let catalogue: Catalogue
    @Environment(Navigator.self) private var navigator
    @Environment(Sightings.self) private var sightings
    @Environment(Account.self) private var account
    @State private var saved: Navigator.SavedTree?
    /// Kept past the sheet, for what follows it.
    @State private var last: Navigator.SavedTree?
    @State private var shareAfter = false
    @State private var sharing: ShareSheet.Parcel?

    func body(content: Content) -> some View {
        content
            .onAppear { take() }
            .onChange(of: navigator.savedTree) { _, _ in take() }
            .onChange(of: navigator.addScreenUp) { _, _ in take() }
            .sheet(isPresented: Binding(get: { saved != nil }, set: { if !$0 { saved = nil } }), onDismiss: {
                // The system share sheet, once this one is gone; without it, the question
                // about hearing when this tree is on the map (Kit/Push.swift Why).
                if shareAfter { shareAfter = false; share() }
                else if let m = tree(last) { Push.shared.did(.added, sightings.asTree(m).shownName) }
            }) {
                BrandSheet(
                    // "Saved", the word on the button just pressed, and Done in green:
                    // with Share there a reader thought sharing was the saving (Hidde, 2026-12-29).
                    title: String(localized: "Your tree is saved"),
                    buttons: [.primary(String(localized: "Done"), id: "saved-done") { saved = nil },
                              .secondary(String(localized: "Share your tree"), "square.and.arrow.up", id: "saved-share") { shareAfter = true; saved = nil }],
                    // WHAT HAPPENS NEXT (Hidde, 2026-12-14, his words chosen from
                    // three: the Perth ambassador thought her tree had gone). Ink,
                    // not the name's grey, so it reads as the sentence it is.
                    extra: {
                        if let m = tree(last) {
                            Image(uiImage: card(m))
                                .resizable().scaledToFit()
                                // Small enough that the new tree shows on your page above it.
                                .frame(height: 220)
                                .clipShape(.rect(cornerRadius: 18))
                                .shadow(color: .black.opacity(0.18), radius: 14, y: 6)
                                .padding(.top, 18)
                        }
                        Text(String(localized: "We'll look into its species, age and story. If it's worth a detour, we'll put it on the map for everyone. It stays in your trees either way."))
                            .font(.system(size: 15))
                            .foregroundStyle(Brand.ink)
                            .multilineTextAlignment(.center)
                            .fixedSize(horizontal: false, vertical: true)
                            .padding(.top, 14)
                            .accessibilityIdentifier("saved-next")
                    })
            }
            .background { Color.clear.sheet(item: $sharing) { ShareSheet(items: $0.items) } }
    }

    private func take() {
        guard let new = navigator.savedTree, !navigator.addScreenUp else { return }
        navigator.savedTree = nil
        last = new
        saved = new
    }

    private func tree(_ s: Navigator.SavedTree?) -> Sightings.Sighting? {
        s.flatMap { s in sightings.all.first { $0.id == s.id } }
    }

    private func card(_ m: Sightings.Sighting) -> UIImage {
        let t = sightings.asTree(m)
        return ShareCard.render(photo: sightings.thumbnail(m, maxPixel: 1600), name: t.name,
                                place: last?.place, species: t.species)
    }

    private func share() {
        guard let m = tree(last) else { return }
        Task {
            guard let url = await SightingSync.publish(m, account: account, sightings: sightings) else {
                navigator.snack = .init(text: String(localized: "That did not send. Try the link again when you have signal."),
                                        symbol: "wifi.slash")
                return
            }
            sharing = .init(items: [url, card(m)])
        }
    }
}
