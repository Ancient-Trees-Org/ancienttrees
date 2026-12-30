// EDIT TREE: everything about a tree you added, on one screen.
//
// Hidde, 2026-11-30: "Moeten we het niet drastisch versimpelen ... edit tree,
// en dat je dan alles kan aanpassen, in plaats van dat je alle opties onder die
// drie puntjes doet?", then "Ja, bouw het" on the design in
// drafts/design-2026-11-30-edit-tree/ (contract: SPEC.md there).
//
// The convention (CONVENTIONS.md "Editing what you contributed after you sent
// it"): iNaturalist's pencil opens one Edit Observation screen (photos, place
// and date, the identification, notes, delete at the foot); Polarsteps' Edit
// step, AllTrails' Edit activity and Strava's edit screen are the same shape.
// Apple's own edit sheets (Contacts) put Cancel left and a bold Save right.
//
// The text fields and the pin are kept here until Save and written in one
// Sightings.update; a photograph added, deleted or given another month is
// written at once, with its own confirmation, as Polarsteps does with photos.
// Nothing is kept on the phone beyond the account's own copy (hard rule 11).

import SwiftUI
import MapKit
import CoreLocation

struct EditTree: View {
    let sighting: Sightings.Sighting
    let catalogue: Catalogue
    /// Species growing near the tree, to open the chooser on (TreeDetail's).
    let nearbySpecies: [String]
    /// Remove this tree, confirmed here; the page removes it and closes.
    let onRemove: () -> Void
    /// The tree as it stands on the map, when it does: its page's own text can
    /// be edited too (Hidde, 2026-12-15). That text is ours, not a field of
    /// your row, so a change to it goes as a suggested edit.
    var published: Tree? = nil
    /// The text went: the page shows its Pending card and the snackbar.
    var onSuggested: () -> Void = {}
    /// MERGE WITH ONE OF OURS, above Remove (Hidde, 2026-12-30: in the page's menu it took
    /// "te veel aandacht"; one merge on record in two months). Nil where it cannot.
    var onMerge: ((Tree) -> Void)? = nil
    /// Opened from one line on your own page: the cursor stands in that field.
    var startAt: Field? = nil
    /// A TREE STILL BEING ADDED, on this same screen (Hidde, 2026-12-30: "cant we
    /// just use that one twice so we keep it consistent"), as Contacts uses one
    /// screen for a new contact and for changing one. Called when it was saved,
    /// with the line under its name on the share card; `isUnsure` when they could
    /// not say which of ours it is.
    var onAdded: ((Sightings.Sighting, _ place: String?) -> Void)? = nil

    enum Field: Hashable { case name, age, girth, note }
    @FocusState private var focus: Field?

    @Environment(Sightings.self) private var sightings
    @Environment(Account.self) private var account
    @Environment(\.dismiss) private var dismiss

    @State private var story = ""
    @State private var sending = false
    @State private var failed = false

    @State private var name = ""
    @State private var species = ""
    @State private var age = ""
    @State private var girth = ""
    @State private var note = ""
    @State private var lat = 0.0
    @State private var lng = 0.0
    @State private var loaded = false

    @State private var choosingSpecies = false
    @State private var placing = false
    @State private var camera = false
    @State private var library = false
    @State private var refused: Permission?
    @State private var viewing: PhotoRef?
    @State private var confirmingDiscard = false
    @State private var confirmingRemove = false
    @State private var merging = false
    @State private var mergeInto: Tree?
    @State private var sentUnsure = false
    /// The town the phone names, where no place of ours is near.
    @State private var town: (name: String, country: String?)?

    private var adding: Bool { onAdded != nil }
    private var unsure: Bool { adding && live.isUnsure }

    /// One of the tree's photographs: the lead (`extra` nil) or a further one.
    struct PhotoRef: Identifiable {
        let extra: Int?
        var id: Int { extra ?? -1 }
    }

    private var live: Sightings.Sighting {
        sightings.all.first { $0.id == sighting.id } ?? sighting
    }

    private var girthText: String { sighting.girthCm.map(Sightings.metres) ?? "" }

    private var dirty: Bool {
        name != sighting.name || species != (sighting.species ?? "") || age != (sighting.age ?? "")
            || girth != girthText || note != sighting.note || newStory != nil
            || abs(lat - sighting.lat) > 0.000001 || abs(lng - sighting.lng) > 0.000001
    }

    /// The page's text as you changed it; nil when it was left alone.
    private var newStory: String? {
        published.flatMap { SuggestEdit.changedStory(from: $0.story, to: story) }
    }

    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(alignment: .leading, spacing: 26) {
                    if unsure {
                        UnsureCard(among: (live.unsureOf ?? []).compactMap { catalogue.tree($0) })
                    } else if adding {
                        // The fields are not homework (Hidde, 2026-12-29, after a reader asked
                        // why they fill in what we look up anyway).
                        Text("Fill in what you know. We'll look into the rest after you save.")
                            .font(.subheadline).foregroundStyle(Brand.ink)
                            .fixedSize(horizontal: false, vertical: true)
                            .accessibilityIdentifier("draft-we-look")
                    }
                    photos
                    place
                    about
                    if onMerge != nil {
                        Button { merging = true } label: {
                            Text("Merge with another tree")
                                .font(.body).foregroundStyle(Brand.ink)
                                .frame(maxWidth: .infinity, minHeight: 50)
                                .overlay(RoundedRectangle(cornerRadius: 16).stroke(Brand.hairline))
                                .contentShape(.rect)
                        }
                        .buttonStyle(.plain)
                        .accessibilityIdentifier("edit-tree-merge")
                        .padding(.bottom, -14)
                    }
                    if !adding { Button(role: .destructive) { confirmingRemove = true } label: {
                        Text("Remove this tree")
                            .font(.body)
                            .foregroundStyle(Brand.dangerText)
                            .frame(maxWidth: .infinity, minHeight: 50)
                            .overlay(RoundedRectangle(cornerRadius: 16).stroke(Brand.hairline))
                            .contentShape(.rect)
                    }
                    .buttonStyle(.plain)
                    .accessibilityIdentifier("edit-tree-remove") }
                }
                .padding(.horizontal, 20)
                .padding(.top, 20)
                .padding(.bottom, 40)
            }
            .scrollDismissesKeyboard(.interactively)
            .background(Brand.ground)
            .navigationTitle(unsure ? "Not sure which" : adding ? "Add new tree" : "Edit tree")
            .navigationBarTitleDisplayMode(.inline)
            // Solid: words sliding under a see-through bar read as a smear (2026-12-30).
            .toolbarBackground(Brand.ground, for: .navigationBar)
            .toolbarBackgroundVisibility(.visible, for: .navigationBar)
            .toolbar {
                // Shrinks before it is cut: "Neuen Baum hinzufügen" on the small iPhone.
                ToolbarItem(placement: .principal) {
                    Text(unsure ? "Not sure which" : adding ? "Add new tree" : "Edit tree")
                        .font(.headline).foregroundStyle(Brand.ink)
                        .lineLimit(1).minimumScaleFactor(0.7)
                        .accessibilityAddTraits(.isHeader)
                }
                ToolbarItem(placement: .topBarLeading) {
                    Button("Cancel") { if adding || dirty { confirmingDiscard = true } else { dismiss() } }
                        .accessibilityIdentifier(adding ? "draft-back" : "edit-tree-cancel")
                }
                ToolbarItem(placement: .topBarTrailing) {
                    Button { if unsure { sendUnsure() } else if adding { add() } else { send() } } label: { Text(unsure ? "Send" : "Save").bold() }
                        .disabled(sending)
                        .accessibilityIdentifier(adding ? "draft-save" : "edit-tree-save")
                }
            }
        }
        .tint(Brand.moss)
        .interactiveDismissDisabled(dirty)
        .onAppear {
            guard !loaded else { return }
            loaded = true
            // A name we made up is the prompt of an empty field, so typing replaces it.
            name = adding && !sighting.hasOwnName ? "" : sighting.name
            species = sighting.species ?? ""
            age = sighting.age ?? ""
            girth = girthText
            note = sighting.note
            story = published?.story ?? ""
            lat = sighting.lat
            lng = sighting.lng
        }
        .task {
            // After the cover has risen; a focus set during it is dropped.
            guard let startAt else { return }
            try? await Task.sleep(for: .milliseconds(450))
            focus = startAt
        }
        .task(id: adding ? [lat, lng] : []) { await nameTheTown() }
        .sheet(isPresented: $choosingSpecies) {
            SpeciesChooser(catalogue: catalogue, nearby: nearbySpecies,
                           current: Tree.commonName(of: species)) { picked in
                species = picked
                // The made-up name follows it: "Oak in Nara".
                if adding { sightings.update(sighting.id, species: picked) }
            }
        }
        .fullScreenCover(isPresented: $placing) {
            PlacePin(tree: pinTree, catalogue: catalogue,
                     onPlaced: { c in
                         lat = c.latitude; lng = c.longitude
                         if adding {
                             let n = catalogue.nearest(to: lat, lng, limit: 1, withinKm: 30).first
                             sightings.moveDraft(sighting.id, to: (lat, lng), place: Sightings.placePhrase(nearestCity: n?.tree.city, km: n?.km))
                         }
                     })
                .environment(account)
        }
        .sheet(isPresented: $sentUnsure, onDismiss: { dismiss() }) {
            BrandSheet(
                icon: "paperplane.fill",
                title: String(localized: "Thank you, that helps"),
                message: String(localized: "We will work out which tree it is from your photograph, and your log will show it once we know."),
                buttons: [.primary(String(localized: "Done"), id: "collect-unsure-done") { sentUnsure = false }])
        }
        .fullScreenCover(isPresented: $camera) {
            CameraPicker { image in
                if let image { sightings.addExtra(sighting.id, image: image, month: Sightings.month(of: Date())) }
            }.ignoresSafeArea()
        }
        .fullScreenCover(isPresented: $library) {
            LibraryPicker(limit: max(1, Sightings.maxExtras - (live.extraPhotos?.count ?? 0))) { p in
                guard let p else { return }
                let months = [Sightings.month(of: p.taken)] + p.extraMonths
                for (n, img) in ([p.image] + p.extras).enumerated() {
                    sightings.addExtra(sighting.id, image: img, month: n < months.count ? months[n] : nil)
                }
            }.ignoresSafeArea()
        }
        .sheet(item: $refused) { which in PermissionRecovery(permission: which, onDecline: nil) }
        .sheet(item: $viewing) { ref in photoSheet(ref) }
        .sheet(isPresented: $confirmingDiscard) {
            BrandSheet(title: adding ? String(localized: "Discard this tree?") : String(localized: "Discard your changes?"),
                       message: adding ? String(localized: "You will lose the photograph and what you have filled in.") : nil,
                       buttons: [
                        .destructive(String(localized: "Discard", comment: "button: throw away edits"), id: adding ? "discard-confirm" : "edit-tree-discard") {
                            confirmingDiscard = false
                            dismiss()
                            if adding { sightings.remove(sighting.id) }
                        },
                        .secondary(String(localized: "Keep editing"), id: "draft-keep-editing") { confirmingDiscard = false },
                       ])
        }
        .sheet(isPresented: $merging, onDismiss: {
            // Once the chooser is down: this screen closes and the page merges.
            if let t = mergeInto { mergeInto = nil; dismiss(); onMerge?(t) }
        }) {
            MergeChooser(catalogue: catalogue, origin: (sighting.lat, sighting.lng)) { t in mergeInto = t }
        }
        .sheet(isPresented: $confirmingRemove) {
            BrandSheet(
                title: String(localized: "Remove \(Sightings.oneLine(sighting.name)) from your trees?"),
                message: String(localized: "Your photograph goes with it. Anything you already sent us stays with us."),
                buttons: [
                    .destructive(String(localized: "Remove", comment: "button: remove the tree from your trees"), id: "edit-tree-remove-confirm") {
                        confirmingRemove = false
                        dismiss()
                        onRemove()
                    },
                    .secondary(String(localized: "Keep it")) { confirmingRemove = false },
                ])
        }
    }

    // MARK: - sections

    private func heading(_ text: LocalizedStringKey) -> some View {
        Text(text).font(.brand(20, .bold)).foregroundStyle(Brand.ink)
    }

    private var photos: some View {
        let s = live
        let extras = sightings.extraImagesWithMonths(s)
        return VStack(alignment: .leading, spacing: 10) {
            heading("Photos")
            ScrollView(.horizontal, showsIndicators: false) {
                HStack(alignment: .top, spacing: 10) {
                    if let lead = sightings.image(s) {
                        Button { viewing = PhotoRef(extra: nil) } label: {
                            tile(caption: Self.monthYear(s.date)) { picture(lead) }
                        }
                        .buttonStyle(.plain)
                        .accessibilityIdentifier("edit-tree-photo-0")
                    }
                    ForEach(Array(extras.enumerated()), id: \.offset) { n, x in
                        Button { viewing = PhotoRef(extra: n) } label: {
                            tile(caption: x.month.map(Self.monthName) ?? " ") { picture(x.image) }
                        }
                        .buttonStyle(.plain)
                        .accessibilityIdentifier("edit-tree-photo-\(n + 1)")
                    }
                    if (s.extraPhotos?.count ?? 0) < Sightings.maxExtras {
                        Menu {
                            Button {
                                if CameraPicker.isRefused { refused = .camera } else { camera = true }
                            } label: { Label("Take a photograph", systemImage: "camera") }
                            Button { library = true } label: {
                                Label("Choose from your photos", systemImage: "photo.on.rectangle")
                            }
                        } label: {
                            tile(caption: String(localized: "Add", comment: "label under the add-photo tile")) {
                                Image(systemName: "plus")
                                    .font(.system(size: 26, weight: .regular))
                                    .foregroundStyle(Brand.moss)
                                    .frame(maxWidth: .infinity, maxHeight: .infinity)
                                    .overlay(RoundedRectangle(cornerRadius: 14).stroke(Brand.hairline, lineWidth: 1.5))
                            }
                        }
                        .buttonStyle(.plain)
                        .accessibilityIdentifier("edit-tree-add-photo")
                    }
                }
            }
        }
    }

    private func tile<V: View>(caption: String, @ViewBuilder _ content: () -> V) -> some View {
        VStack(spacing: 4) {
            content()
                .frame(width: 92, height: 92)
                .clipShape(.rect(cornerRadius: 14))
            Text(caption).font(.caption).foregroundStyle(Brand.inkSoft)
        }
        .contentShape(.rect)
    }

    private func picture(_ img: UIImage) -> some View {
        Color.clear.overlay { Image(uiImage: img).resizable().aspectRatio(contentMode: .fill) }
    }

    /// The tree as the pin map wants it: where the pin stands now, unsaved.
    private var pinTree: Tree {
        var s = live
        s.lat = lat
        s.lng = lng
        return sightings.asTree(s)
    }

    private var place: some View {
        VStack(alignment: .leading, spacing: 10) {
            heading("Where it stands")
            editMap(lat: lat, lng: lng)
            HStack {
                Text(live.placeName ?? String(localized: "Your pin"))
                    .font(.subheadline)
                    .foregroundStyle(Brand.ink)
                Spacer()
                Button { placing = true } label: {
                    Label("Move the pin", systemImage: "mappin.and.ellipse")
                        .font(.subheadline.weight(.semibold))
                        .foregroundStyle(Brand.moss)
                        .frame(minHeight: 44)
                }
                .buttonStyle(.plain)
                .accessibilityIdentifier("edit-tree-move-pin")
            }
        }
    }

    private var about: some View {
        VStack(alignment: .leading, spacing: 10) {
            heading("About the tree")
            VStack(spacing: 0) {
                if !unsure {
                    field("Name") {
                        TextField("", text: $name, prompt: adding ? Text(live.name) : Text("What do you call it?"))
                            .focused($focus, equals: .name)
                            .accessibilityLabel("Name")
                            .accessibilityIdentifier("edit-tree-name")
                    }
                    Divider().overlay(Brand.hairline)
                }
                Button { choosingSpecies = true } label: {
                    field("Species") {
                        HStack {
                            Text(species.isEmpty ? String(localized: "Not sure yet") : SpeciesShown.name(Tree.commonName(of: species)))
                                .foregroundStyle(species.isEmpty ? Brand.inkSoft : Brand.ink)
                            Spacer()
                            Image(systemName: "chevron.right").font(.footnote.weight(.semibold))
                                .foregroundStyle(Brand.inkSoft)
                        }
                    }
                }
                .buttonStyle(.plain)
                .accessibilityIdentifier("edit-tree-species")
                Divider().overlay(Brand.hairline)
                field("Age, roughly") {
                    TextField("How old is it?", text: $age)
                        .focused($focus, equals: .age)
                        .accessibilityIdentifier("edit-tree-age")
                }
                Divider().overlay(Brand.hairline)
                field("Girth at chest height") {
                    TextField("In metres. One hug is about 1.5 m.", text: $girth)
                        .keyboardType(.decimalPad)
                        .focused($focus, equals: .girth)
                        .accessibilityIdentifier("edit-tree-girth")
                }
                Divider().overlay(Brand.hairline)
                if let published, !published.story.isEmpty {
                    editDescription($story, id: "edit-tree-description")
                    Divider().overlay(Brand.hairline)
                }
                field(unsure ? "Anything that tells it apart?" : "What makes it special") {
                    TextField("A story, what you saw, why it is worth the walk", text: $note, axis: .vertical)
                        .lineLimit(4...10)
                        .focused($focus, equals: .note)
                        .accessibilityIdentifier("edit-tree-note")
                }
            }
            .overlay(RoundedRectangle(cornerRadius: 16).stroke(Brand.hairline))
            // Said where it is typed (Hidde, 2026-11-15: "zeg dus ook dat het
            // openbaar wordt"), the same line as the field it replaces.
            // Not when unsure, whose words only reach us.
            if !unsure {
                Text("Your words show on the tree's page with your profile name.")
                    .font(.footnote)
                    .foregroundStyle(Brand.inkSoft)
                    .padding(.horizontal, 2)
            }
            if failed {
                Text("That did not go through. Try again in a moment.")
                    .font(.footnote).foregroundStyle(Brand.dangerText)
            }
        }
    }

    private func field<V: View>(_ label: LocalizedStringKey, @ViewBuilder _ content: () -> V) -> some View {
        VStack(alignment: .leading, spacing: 2) {
            Text(label).font(.footnote).foregroundStyle(Brand.inkSoft)
            content().font(.body).foregroundStyle(Brand.ink)
        }
        .frame(maxWidth: .infinity, alignment: .leading)
        .padding(.horizontal, 15)
        .padding(.vertical, 11)
        .contentShape(.rect)
    }

    // MARK: - one photograph

    private func photoSheet(_ ref: PhotoRef) -> some View {
        EditPhotoSheet(sighting: live, ref: ref, onClose: { viewing = nil })
    }

    // MARK: - save

    /// The page's text first, because it needs the network: when it does not
    /// go through, the screen stays open with everything you typed.
    private func send() {
        guard let published, let text = newStory else { save(); return }
        sending = true
        failed = false
        Task {
            let ok = await SuggestEdit.post(tree: published, lines: [SuggestEdit.storyLine(text)], at: nil, account: account)
            sending = false
            guard ok else { failed = true; return }
            save()
            onSuggested()
        }
    }

    // MARK: - a tree still being added

    private func nameTheTown() async {
        guard adding, lat != 0 || lng != 0, Sightings.ownPlace(lat, lng, in: catalogue) == nil else { town = nil; return }
        let mark = try? await CLGeocoder().reverseGeocodeLocation(CLLocation(latitude: lat, longitude: lng)).first
        guard !Task.isCancelled, let mark else { return }
        town = (mark.locality ?? mark.administrativeArea).map { ($0, mark.country) }
        // "A tree in Knaresborough", never "near Ripon" (Plus answer, 2026-11-22).
        if let t = mark.locality { sightings.namePlace(sighting.id, town: t) }
    }

    /// "Nara, Japan" on the share card, or the species where nobody can name the place.
    private var placeLine: String? {
        if let p = Sightings.ownPlace(lat, lng, in: catalogue) { return ShareCard.place(p.name, p.country) }
        if let town { return ShareCard.place(town.name, town.country) }
        return species.isEmpty ? nil : SpeciesShown.name(Tree.commonName(of: species))
    }

    private func add() {
        write()
        guard let s = sightings.commit(sighting.id) else { return }
        let city = catalogue.nearest(to: s.lat, s.lng, limit: 1, withinKm: 30).first?.tree.city
        Task { await Submission.offer(s, city: city, account: account, sightings: sightings) }
        onAdded?(s, placeLine)
        dismiss()
    }

    /// Send when they could not say which: the photograph and what was added go to
    /// your log (no tree named, nothing ticked), and the "could not tell which tree"
    /// report carries the shortlist and their line beside it, from
    /// "app:collect-unsure" as it always came (Android's Collector.saveUnsure).
    private func sendUnsure() {
        let among = (live.unsureOf ?? []).compactMap { catalogue.tree($0) }
        write()
        guard let s = sightings.commit(sighting.id) else { return }
        let city = catalogue.nearest(to: s.lat, s.lng, limit: 1, withinKm: 30).first?.tree.city ?? ""
        sentUnsure = true
        Task {
            var d = Submission.Draft()
            d.kind = .correction
            d.tree = s.id.uuidString
            d.city = city
            d.locationHint = String(format: "%.5f, %.5f (%@)", s.lat, s.lng, s.fixNote ?? "")
            let apart = s.note.trimmingCharacters(in: .whitespacesAndNewlines)
            d.why = "could not tell which tree: "
                + among.map { "\($0.name) (\($0.id))" }.joined(separator: "; ")
                + (apart.isEmpty ? "" : "\nTells it apart: \(apart)")
            _ = await Submission.send(d, from: "app:collect-unsure", token: await account.freshToken())
        }
    }

    private func save() { write(); dismiss() }

    private func write() {
        let s = live
        let girthCm: Int? = {
            guard girth != girthText else { return nil }
            if girth.trimmingCharacters(in: .whitespaces).isEmpty { return 0 }
            // Something unreadable keeps what was there rather than wiping a
            // real measurement (the field editor's rule).
            return Sightings.girthCm(parsing: girth)
        }()
        let moved = abs(lat - s.lat) > 0.000001 || abs(lng - s.lng) > 0.000001
        sightings.update(s.id,
                         name: name != s.name ? Sightings.oneLine(name) : nil,
                         species: species != (s.species ?? "") ? species : nil,
                         age: age != (s.age ?? "") ? age : nil,
                         girthCm: girthCm,
                         note: note != s.note ? note : nil,
                         at: moved ? (lat, lng) : nil)
    }

    // MARK: - months

    nonisolated static func monthName(_ m: Int) -> String {
        let f = DateFormatter()
        f.locale = Locale(identifier: "en_GB")
        return (1...12).contains(m) ? f.shortMonthSymbols[m - 1] : ""
    }

    nonisolated static func monthYear(_ d: Date) -> String {
        let c = Calendar.current.dateComponents([.year, .month], from: d)
        return "\(monthName(c.month ?? 1)) \(c.year ?? 0)"
    }
}

/// SUGGEST AN EDIT, on one of our trees (Hidde, 2026-11-30: "bij een boom die niet
/// is toegevoegd, is het 'suggest an edit', en bij de andere is het 'edit tree'.
/// Alleen, bij beide staat 'pending'"). Google Maps', komoot's and AllTrails' word
/// and shape: the same screen as Edit tree with Send, the place and the facts
/// only, filled with what the tree has now. Send is one `tree_reports` row with
/// reason "suggested edit" and a line per changed field (SPEC.md); the reader
/// judge decides, and until then the tree's page says the suggestion is pending.
struct SuggestEdit: View {
    let tree: Tree
    let catalogue: Catalogue
    let nearbySpecies: [String]
    /// Sent: the page shows its Pending card and the snackbar.
    let onSent: () -> Void

    @Environment(Account.self) private var account
    @Environment(\.dismiss) private var dismiss

    @State private var name = ""
    @State private var species = ""
    @State private var age = ""
    @State private var girth = ""
    @State private var height = ""
    @State private var story = ""
    @State private var lat = 0.0
    @State private var lng = 0.0
    @State private var loaded = false
    @State private var choosingSpecies = false
    @State private var placing = false
    @State private var confirmingDiscard = false
    @State private var sending = false
    @State private var failed = false

    private var girthText: String { tree.girthCm.map(Sightings.metres) ?? "" }
    private var heightText: String { tree.heightCm.map(Sightings.metres) ?? "" }
    private var moved: Bool { abs(lat - tree.lat) > 0.000001 || abs(lng - tree.lng) > 0.000001 }

    /// The page's text as it was changed, or nil when it was left alone or
    /// emptied (a page is never asked to go without its text).
    nonisolated static func changedStory(from old: String, to new: String) -> String? {
        let t = new.trimmingCharacters(in: .whitespacesAndNewlines)
        return t.isEmpty || t == old.trimmingCharacters(in: .whitespacesAndNewlines) ? nil : String(t.prefix(3000))
    }

    /// The whole new text, last and under its own line (SPEC.md).
    nonisolated static func storyLine(_ text: String) -> String { "description:\n\(text)" }

    nonisolated private static func show(_ s: String?) -> String {
        let t = s?.trimmingCharacters(in: .whitespacesAndNewlines) ?? ""
        return t.isEmpty ? "(none)" : t
    }

    /// "25", "25,5" and "25 m" are one tree; nil for anything else, which is
    /// then sent as written (the website's heightM, edit-tree-js.ts).
    nonisolated static func heightM(_ text: String) -> Double? {
        let t = text.lowercased().replacingOccurrences(of: ",", with: ".")
            .trimmingCharacters(in: .whitespacesAndNewlines)
        guard t.range(of: "^[0-9]+([.][0-9]+)? *m?$", options: .regularExpression) != nil,
              let raw = Double(t.filter { "0123456789.".contains($0) }) else { return nil }
        let n = (raw * 10).rounded() / 10
        return (0.5...130).contains(n) ? n : nil
    }

    /// Age, girth and height that changed: girth in centimetres and height in
    /// metres, as the website writes them. Shared with the Add sheet.
    nonisolated static func measureLines(tree: Tree, age: String, girth: String, height: String) -> [String] {
        func trim(_ s: String) -> String { s.trimmingCharacters(in: .whitespacesAndNewlines) }
        var out: [String] = []
        if trim(age) != trim(tree.age ?? "") { out.append("age: \(show(tree.age)) -> \(show(age))") }
        if trim(girth) != (tree.girthCm.map(Sightings.metres) ?? "") {
            let cm = Sightings.girthCm(parsing: girth)
            out.append("girth_cm: \(tree.girthCm.map(String.init) ?? "(none)") -> \(cm.map(String.init) ?? show(girth))")
        }
        let was = tree.heightCm.map(Sightings.metres)
        if trim(height) != (was ?? "") {
            let m = heightM(height).map { Sightings.metres(Int(($0 * 100).rounded())) }
            out.append("height_m: \(was ?? "(none)") -> \(m ?? show(height))")
        }
        return out
    }

    /// One line per field that changed, old and new: what the judge reads.
    nonisolated static func lines(tree: Tree, name: String, species: String, age: String,
                                  girth: String, height: String, lat: Double, lng: Double,
                                  story: String? = nil) -> [String] {
        var out: [String] = []
        let n = Sightings.oneLine(name)
        if n != tree.name, !n.isEmpty { out.append("name: \(tree.name) -> \(n)") }
        if species.trimmingCharacters(in: .whitespaces) != tree.species.trimmingCharacters(in: .whitespaces) {
            out.append("species: \(show(tree.species)) -> \(show(species))")
        }
        out += measureLines(tree: tree, age: age, girth: girth, height: height)
        if abs(lat - tree.lat) > 0.000001 || abs(lng - tree.lng) > 0.000001 {
            out.append(String(format: "pin: %.5f,%.5f -> %.5f,%.5f", tree.lat, tree.lng, lat, lng))
        }
        if let story, let text = changedStory(from: tree.story, to: story) { out.append(storyLine(text)) }
        return out
    }

    private var changes: [String] {
        Self.lines(tree: tree, name: name, species: species, age: age, girth: girth, height: height, lat: lat, lng: lng, story: story)
    }

    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(alignment: .leading, spacing: 26) {
                    VStack(alignment: .leading, spacing: 10) {
                        editHeading("Where it stands")
                        editMap(lat: lat, lng: lng)
                        HStack {
                            Text(tree.shownCity).font(.subheadline).foregroundStyle(Brand.ink)
                            Spacer()
                            Button { placing = true } label: {
                                Label("Move the pin", systemImage: "mappin.and.ellipse")
                                    .font(.subheadline.weight(.semibold))
                                    .foregroundStyle(Brand.moss)
                                    .frame(minHeight: 44)
                            }
                            .buttonStyle(.plain)
                            .accessibilityIdentifier("suggest-move-pin")
                        }
                    }
                    VStack(alignment: .leading, spacing: 10) {
                        editHeading("About the tree")
                        VStack(spacing: 0) {
                            editField("Name") {
                                TextField("What is it called?", text: $name)
                                    .accessibilityIdentifier("suggest-name")
                            }
                            Divider().overlay(Brand.hairline)
                            Button { choosingSpecies = true } label: {
                                editField("Species") {
                                    HStack {
                                        Text(species.isEmpty ? String(localized: "Not sure yet") : SpeciesShown.name(Tree.commonName(of: species)))
                                            .foregroundStyle(species.isEmpty ? Brand.inkSoft : Brand.ink)
                                        Spacer()
                                        Image(systemName: "chevron.right").font(.footnote.weight(.semibold))
                                            .foregroundStyle(Brand.inkSoft)
                                    }
                                }
                            }
                            .buttonStyle(.plain)
                            .accessibilityIdentifier("suggest-species")
                            Divider().overlay(Brand.hairline)
                            editField("Age, roughly") {
                                TextField("How old is it?", text: $age)
                                    .accessibilityIdentifier("suggest-age")
                            }
                            Divider().overlay(Brand.hairline)
                            editField("Girth at chest height") {
                                TextField("In metres. One hug is about 1.5 m.", text: $girth)
                                    .keyboardType(.decimalPad)
                                    .accessibilityIdentifier("suggest-girth")
                            }
                            Divider().overlay(Brand.hairline)
                            editField("Height") {
                                TextField("In metres, roughly", text: $height)
                                    .keyboardType(.decimalPad)
                                    .accessibilityIdentifier("suggest-height")
                            }
                            if !tree.story.isEmpty {
                                Divider().overlay(Brand.hairline)
                                editDescription($story, id: "suggest-description")
                            }
                        }
                        .overlay(RoundedRectangle(cornerRadius: 16).stroke(Brand.hairline))
                        if failed {
                            Text("That did not go through. Try again in a moment.")
                                .font(.footnote).foregroundStyle(Brand.dangerText)
                        }
                    }
                }
                .padding(.horizontal, 20)
                .padding(.top, 20)
                .padding(.bottom, 40)
            }
            .scrollDismissesKeyboard(.interactively)
            .background(Brand.ground)
            .navigationTitle("Suggest an edit")
            .navigationBarTitleDisplayMode(.inline)
            // Solid: words sliding under a see-through bar read as a smear (2026-12-30).
            .toolbarBackground(Brand.ground, for: .navigationBar)
            .toolbarBackgroundVisibility(.visible, for: .navigationBar)
            .toolbar {
                ToolbarItem(placement: .topBarLeading) {
                    Button("Cancel") { if changes.isEmpty { dismiss() } else { confirmingDiscard = true } }
                        .accessibilityIdentifier("suggest-cancel")
                }
                ToolbarItem(placement: .topBarTrailing) {
                    Button { send() } label: { Text("Send").bold() }
                        .disabled(sending)
                        .accessibilityIdentifier("suggest-send")
                }
            }
        }
        .tint(Brand.moss)
        .interactiveDismissDisabled(!changes.isEmpty)
        .onAppear {
            guard !loaded else { return }
            loaded = true
            name = tree.name
            species = tree.species
            age = tree.age ?? ""
            girth = girthText
            height = heightText
            story = tree.story
            lat = tree.lat
            lng = tree.lng
        }
        .sheet(isPresented: $choosingSpecies) {
            SpeciesChooser(catalogue: catalogue, nearby: nearbySpecies,
                           current: Tree.commonName(of: species)) { picked in species = picked }
        }
        .fullScreenCover(isPresented: $placing) {
            PlacePin(tree: tree, catalogue: catalogue,
                     onPlaced: { c in lat = c.latitude; lng = c.longitude })
                .environment(account)
        }
        .sheet(isPresented: $confirmingDiscard) {
            BrandSheet(title: String(localized: "Discard your changes?"),
                       buttons: [
                        .destructive(String(localized: "Discard", comment: "button: throw away edits"), id: "suggest-discard") {
                            confirmingDiscard = false
                            dismiss()
                        },
                        .secondary(String(localized: "Keep editing")) { confirmingDiscard = false },
                       ])
        }
    }

    private func send() {
        let lines = changes
        guard !lines.isEmpty else { dismiss(); return }
        sending = true
        failed = false
        Task {
            let ok = await Self.post(tree: tree, lines: lines, at: moved ? (lat, lng) : nil, account: account)
            sending = false
            if ok {
                dismiss()
                onSent()
            } else {
                failed = true
            }
        }
    }

    /// One suggested edit in your reports (tree_reports, RLS: your own row).
    static func post(tree: Tree, lines: [String], at pin: (Double, Double)?, account: Account) async -> Bool {
        guard let token = await account.freshToken() else { return false }
        var row: [String: Any] = [
            "tree_id": tree.id,
            "tree": "\(tree.id) (\(tree.name))",
            "reason": "suggested edit",
            "detail": lines.joined(separator: "\n"),
            "city": tree.city,
            "page": "app:suggest-edit",
        ]
        if let pin { row["lat"] = pin.0; row["lng"] = pin.1 }
        let r = Supa.request("/rest/v1/tree_reports", token: token, body: row, prefer: "return=minimal")
        let status = (try? await Net.data(for: r)).flatMap { ($0.1 as? HTTPURLResponse)?.statusCode }
        return status.map { (200..<300).contains($0) } ?? false
    }
}

/// ADD WHAT THE FACTS ROW MISSES (2026-12-18, the website's sheet of 12-17):
/// age, girth and height, always all three with ours filled in, so whoever
/// knows better can correct one too. The small door to Suggest an edit, sent as
/// the same row. Google Maps' "Suggest an edit" (CONVENTIONS.md, "The tree
/// page: facts first").
struct AddFacts: View {
    let tree: Tree
    let onSent: () -> Void

    @Environment(Account.self) private var account
    @Environment(\.dismiss) private var dismiss
    @State private var age: String
    @State private var girth: String
    @State private var height: String
    @State private var sending = false
    @State private var failed = false

    init(tree: Tree, onSent: @escaping () -> Void) {
        self.tree = tree
        self.onSent = onSent
        _age = State(initialValue: tree.age ?? "")
        _girth = State(initialValue: tree.girthCm.map(Sightings.metres) ?? "")
        _height = State(initialValue: tree.heightCm.map(Sightings.metres) ?? "")
    }

    /// Age, girth and height in the order of the row.
    nonisolated static func labels(age: Bool, girth: Bool, height: Bool) -> [String] {
        [age ? String(localized: "Age", comment: "facts column heading: the tree's age") : nil,
         girth ? String(localized: "Girth", comment: "facts column heading: trunk circumference") : nil,
         height ? String(localized: "Height", comment: "facts column heading: how high the tree stands") : nil].compactMap { $0 }
    }

    /// What the Add spot names, or nil when we have all three. The age is the
    /// feed's answer (Tree.ageMissing), never worked out here.
    nonisolated static func missing(_ tree: Tree) -> String? {
        let out = labels(age: tree.ageMissing == true, girth: tree.girthCm == nil, height: tree.heightCm == nil)
        return out.isEmpty ? nil : list(out, language: Bundle.main.preferredLocalizations.first ?? "en")
    }

    /// "Age, girth and height": only the first with a capital, except in
    /// German; British English for no comma before "and" (tree-facts.ts factList).
    nonisolated static func list(_ labels: [String], language: String) -> String {
        let f = ListFormatter()
        f.locale = Locale(identifier: language.hasPrefix("en") ? "en_GB" : language)
        let words = labels.enumerated().map { i, l in
            i > 0 && !language.hasPrefix("de") ? l.lowercased(with: f.locale) : l
        }
        return f.string(from: words) ?? words.joined(separator: ", ")
    }

    var body: some View {
        BrandSheet(
            title: Self.list(Self.labels(age: true, girth: true, height: true),
                             language: Bundle.main.preferredLocalizations.first ?? "en"),
            message: String(localized: "Fill in or correct what you know. We check it before it goes on the page."),
            buttons: [.primary(String(localized: "Send"), id: "facts-send") { send() }],
            extra: { fields })
    }

    private var fields: some View {
        VStack(alignment: .leading, spacing: 10) {
            VStack(spacing: 0) {
                editField("Age, roughly") {
                    TextField("How old is it?", text: $age).accessibilityIdentifier("facts-age")
                }
                Divider().overlay(Brand.hairline)
                editField("Girth at chest height") {
                    TextField("In metres. One hug is about 1.5 m.", text: $girth)
                        .keyboardType(.decimalPad).accessibilityIdentifier("facts-girth")
                }
                Divider().overlay(Brand.hairline)
                editField("Height") {
                    TextField("In metres, roughly", text: $height)
                        .keyboardType(.decimalPad).accessibilityIdentifier("facts-height")
                }
            }
            .overlay(RoundedRectangle(cornerRadius: 16).stroke(Brand.hairline))
            if failed {
                Text("That did not go through. Try again in a moment.")
                    .font(.footnote).foregroundStyle(Brand.dangerText)
            }
        }
        .padding(.top, 18)
    }

    private func send() {
        guard !sending else { return }
        let lines = SuggestEdit.measureLines(tree: tree, age: age, girth: girth, height: height)
        guard !lines.isEmpty else { dismiss(); return }
        sending = true
        failed = false
        Task {
            let ok = await SuggestEdit.post(tree: tree, lines: lines, at: nil, account: account)
            sending = false
            if ok { dismiss(); onSent() } else { failed = true }
        }
    }
}

/// "You weren't sure which of these it is": the trees from the list you came
/// from, each with its photo or its species mark. Nothing in it is a button:
/// which trunk it is, we work out (drafts/design-2026-12-01-which-tree, C).
private struct UnsureCard: View {
    let among: [Tree]
    var body: some View {
        VStack(alignment: .leading, spacing: 0) {
            Text("You weren't sure which of these it is")
                .font(.brand(16, .bold)).foregroundStyle(Brand.ink)
            Text("We'll work it out from your photo.")
                .font(.system(size: 14)).foregroundStyle(Brand.inkSoft)
                .padding(.top, 2).padding(.bottom, 6)
            ForEach(Array(among.enumerated()), id: \.element.id) { i, t in
                if i > 0 { Divider() }
                HStack(spacing: 10) {
                    Group {
                        if let p = t.photo, let url = p.card {
                            TreePhoto(url: url) { Brand.surfaceMuted }
                        } else {
                            SpeciesMark(species: t.commonName, color: Brand.moss)
                        }
                    }
                    .frame(width: 36, height: 36)
                    .background(Brand.surfaceMuted)
                    .clipShape(.rect(cornerRadius: 8))
                    Text(t.shownName)
                        .font(.brand(15, .bold)).foregroundStyle(Brand.ink)
                        .lineLimit(2)
                }
                .frame(minHeight: 48)
            }
        }
        .padding(.horizontal, 16).padding(.vertical, 12)
        .frame(maxWidth: .infinity, alignment: .leading)
        .overlay(RoundedRectangle(cornerRadius: 16).stroke(Brand.hairline, lineWidth: 1))
        .accessibilityElement(children: .combine)
        .accessibilityIdentifier("unsure-card")
    }
}

// The shared parts of Edit tree and Suggest an edit, so the two screens cannot
// drift apart.
func editHeading(_ text: LocalizedStringKey) -> some View {
    Text(text).font(.brand(20, .bold)).foregroundStyle(Brand.ink)
}

func editField<V: View>(_ label: LocalizedStringKey, @ViewBuilder _ content: () -> V) -> some View {
    VStack(alignment: .leading, spacing: 2) {
        Text(label).font(.footnote).foregroundStyle(Brand.inkSoft)
        content().font(.body).foregroundStyle(Brand.ink)
    }
    .frame(maxWidth: .infinity, alignment: .leading)
    .padding(.horizontal, 15)
    .padding(.vertical, 11)
    .contentShape(.rect)
}

/// The text on the tree's page, on both screens.
func editDescription(_ text: Binding<String>, id: String) -> some View {
    editField("Description") {
        TextField("Description", text: text, axis: .vertical)
            .lineLimit(4...14)
            .accessibilityIdentifier(id)
    }
}

/// Our own map, as the tree page's strip draws it (MapInset), so Edit tree and
/// Suggest an edit wear the same day and night map as every other screen
/// (2026-11-30, build 46 round: Apple's own map turned purple at night).
func editMap(lat: Double, lng: Double) -> some View {
    MapInset(lat: lat, lng: lng, side: nil, height: 150, stripCorner: 16)
        .allowsHitTesting(false)
}

/// One photograph of a tree you added, from Edit tree: large, the month it was
/// taken (which files it under a season on the tree's page), and Delete for a
/// further photograph. The lead photograph is the tree, so it has no Delete.
struct EditPhotoSheet: View {
    let sighting: Sightings.Sighting
    let ref: EditTree.PhotoRef
    let onClose: () -> Void
    @Environment(Sightings.self) private var sightings
    @State private var month = 1
    @State private var confirmingDelete = false

    private var image: UIImage? {
        if let n = ref.extra {
            let all = sightings.extraImagesWithMonths(sighting)
            return all.indices.contains(n) ? all[n].image : nil
        }
        return sightings.image(sighting)
    }

    private var current: Int? {
        if let n = ref.extra {
            let m = sighting.extraMonths ?? []
            return m.indices.contains(n) ? m[n] : nil
        }
        return Sightings.month(of: sighting.date)
    }

    var body: some View {
        VStack(alignment: .leading, spacing: 12) {
            if let image {
                Color.clear
                    .frame(height: 300)
                    .overlay { Image(uiImage: image).resizable().aspectRatio(contentMode: .fill) }
                    .clipShape(.rect(cornerRadius: 16))
            }
            HStack {
                Text("Taken in").foregroundStyle(Brand.ink)
                Spacer()
                Picker("Taken in", selection: $month) {
                    ForEach(1...12, id: \.self) { m in
                        Text(Calendar.current.monthSymbols[m - 1]).tag(m)
                    }
                }
                .pickerStyle(.menu)
                .accessibilityIdentifier("edit-photo-month")
            }
            .frame(minHeight: 44)
            Divider().overlay(Brand.hairline)
            if ref.extra != nil {
                Button(role: .destructive) { confirmingDelete = true } label: {
                    Text("Delete photo").foregroundStyle(Brand.dangerText)
                        .frame(maxWidth: .infinity, minHeight: 44, alignment: .leading)
                        .contentShape(.rect)
                }
                .buttonStyle(.plain)
                .accessibilityIdentifier("edit-photo-delete")
            }
        }
        .padding(20)
        .presentationDetents([.medium, .large])
        .brandSheetHandle()
        .onAppear { month = current ?? Calendar.current.component(.month, from: Date()) }
        .onChange(of: month) { _, m in
            if m != current { sightings.setMonth(sighting.id, extra: ref.extra, month: m) }
        }
        .sheet(isPresented: $confirmingDelete) {
            // The same words as the photo viewer's own sheet.
            BrandSheet(
                title: String(localized: "Delete this photo?"),
                message: String(localized: "It leaves your trees. If it is already on the tree's page, it stays there."),
                buttons: [
                    .destructive(String(localized: "Delete photo"), id: "edit-photo-delete-confirm") {
                        confirmingDelete = false
                        if let n = ref.extra { sightings.removeExtra(sighting.id, at: n) }
                        onClose()
                    },
                    .secondary(String(localized: "Cancel")) { confirmingDelete = false },
                ])
        }
    }
}
