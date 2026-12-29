// WHAT YOU CAN SAY ABOUT A TREE YOU ARE ADDING, each in its own shape.
//
// Hidde, 2026-12-23, on six equal lines with "+ Add": "wel een heel
// oninspirerend lijstje ... het zijn allemaal andere waarden wat je invoert".
// So a choice is a row with an arrow, a short fact a small field, the story a
// box with room in it, and a photograph a square with a plus, as the seasons on
// a tree's page. You type on the page itself; only the species list, the pin map
// and the camera open something. What is typed is written to the draft when the
// field is left and again on Save (`commit`).
//
// Copied from iNaturalist's observation screen, which IS the thing you add: photographs
// on top, species a row that opens a list, notes a box, Save at the foot
// (CONVENTIONS.md, "Adding a tree: straight to its page").

import SwiftUI

/// What is being typed, held by the page so that Save can take the words of a
/// field somebody is still in.
@Observable final class DraftEntry {
    nonisolated deinit {}  // no MainActor hop on the way out: SheetDragClock in BottomSheet.swift says why
    var name = ""
    var age = ""
    var girth = ""
    var note = ""
    private var id: UUID?

    func load(_ s: Sightings.Sighting) {
        guard id != s.id else { return }
        id = s.id
        name = s.hasOwnName ? s.name : ""
        age = s.age ?? ""
        girth = s.girthCm.map(Sightings.metres) ?? ""
        note = s.note
    }

    func commit(to sightings: Sightings) {
        guard let id, let s = sightings.all.first(where: { $0.id == id }), s.draft == true else { return }
        let typed = Sightings.oneLine(name).trimmingCharacters(in: .whitespaces)
        sightings.update(s.id,
                         name: !typed.isEmpty && typed != s.name ? typed : nil,
                         age: age != (s.age ?? "") ? age : nil,
                         // Something unreadable keeps what was there (EditTree.save).
                         girthCm: girth == (s.girthCm.map(Sightings.metres) ?? "") ? nil
                             : girth.trimmingCharacters(in: .whitespaces).isEmpty ? 0 : Sightings.girthCm(parsing: girth),
                         note: note != s.note ? note : nil)
    }
}

struct DraftFields: View {
    @Bindable var entry: DraftEntry
    let sighting: Sightings.Sighting
    let unsure: Bool
    /// The photograph it began with, then the further ones.
    let photos: [UIImage]
    let room: Bool
    let onSpecies: () -> Void
    let onPin: () -> Void
    let onCamera: () -> Void
    let onLibrary: () -> Void

    @Environment(Sightings.self) private var sightings
    @FocusState private var focus: Field?
    enum Field: Hashable { case name, age, girth, note }

    var body: some View {
        VStack(alignment: .leading, spacing: 14) {
            if !unsure {
                title
                // The fields are not homework (Hidde, 2026-12-29, after a reader asked why
                // they fill in what we look up anyway).
                Text("Fill in what you know. We'll look into the rest after you save.")
                    .font(.subheadline).foregroundStyle(Brand.ink)
                    .fixedSize(horizontal: false, vertical: true)
                    .accessibilityIdentifier("draft-we-look")
            }
            choice
            HStack(alignment: .top, spacing: 12) {
                box(String(localized: "Age", comment: "facts column heading: the tree's age"), .age) {
                    TextField("How old is it?", text: $entry.age).accessibilityIdentifier("draft-age")
                }
                box(String(localized: "Girth", comment: "facts column heading: trunk circumference"), .girth) {
                    HStack(spacing: 4) {
                        TextField("In metres", text: $entry.girth).keyboardType(.decimalPad).accessibilityIdentifier("draft-girth")
                        if !entry.girth.isEmpty { Text(verbatim: "m").foregroundStyle(Brand.inkSoft) }
                    }
                }
            }
            box(unsure ? String(localized: "Anything that tells it apart?") : String(localized: "What makes it special"), .note) {
                TextField("A story, what you saw, why it is worth the walk", text: $entry.note, axis: .vertical)
                    .lineLimit(3...10)
                    .frame(maxHeight: .infinity, alignment: .top)
                    .accessibilityIdentifier("draft-note")
            }
            .frame(minHeight: 116)
            // Said where it is typed: the words go public with the name (Hidde,
            // 2026-11-15, "zeg dus ook dat het openbaar wordt"). Not on the unsure
            // page, whose words only reach us.
            if !unsure {
                Text("Shows on the tree's page with your profile name.")
                    .font(.footnote).foregroundStyle(Brand.inkSoft)
                    .padding(.horizontal, 2).padding(.top, -6)
                    .fixedSize(horizontal: false, vertical: true)
            }
            tiles
        }
        .onAppear { entry.load(sighting) }
        .onChange(of: focus) { old, _ in if old != nil { entry.commit(to: sightings) } }
        .onDisappear { entry.commit(to: sightings) }
    }

    /// The name is typed where it stands: the made-up one is its placeholder.
    private var title: some View {
        VStack(alignment: .leading, spacing: 2) {
            HStack(spacing: 10) {
                TextField("", text: $entry.name, prompt: Text(sighting.name).foregroundStyle(Brand.ink), axis: .vertical)
                    .font(.brand(30, .bold, relativeTo: .largeTitle))
                    .foregroundStyle(Brand.ink)
                    .focused($focus, equals: .name)
                    .accessibilityLabel("Name")
                    .accessibilityIdentifier("draft-name")
                Button { focus = .name } label: {
                    Image(systemName: "pencil").font(.system(size: 18, weight: .semibold)).foregroundStyle(Brand.moss)
                        .frame(width: 44, height: 44).contentShape(.rect)
                }
                .buttonStyle(.plain)
                .accessibilityHidden(true)
            }
            Button(action: onPin) {
                Label("Move the pin", systemImage: "mappin.and.ellipse")
                    .font(.subheadline.weight(.semibold)).foregroundStyle(Brand.moss)
                    .frame(minHeight: 44).contentShape(.rect)
            }
            .buttonStyle(.plain)
            .accessibilityIdentifier("draft-pin")
        }
    }

    /// A choice from a list, so an arrow.
    private var choice: some View {
        let picked = sighting.species.map { Tree.commonName(of: $0) } ?? ""
        return Button(action: onSpecies) {
            HStack(spacing: 12) {
                VStack(alignment: .leading, spacing: 3) {
                    Text("Species").font(.footnote).foregroundStyle(Brand.inkSoft)
                    Text(picked.isEmpty ? String(localized: "Not sure yet") : SpeciesShown.name(picked))
                        .font(.body).foregroundStyle(picked.isEmpty ? Brand.inkSoft : Brand.ink)
                }
                Spacer(minLength: 0)
                Image(systemName: "chevron.right").font(.system(size: 14, weight: .semibold)).foregroundStyle(Brand.moss)
            }
            .framed(false)
        }
        .buttonStyle(.plain)
        .accessibilityIdentifier("draft-species")
    }

    private func box<V: View>(_ label: String, _ field: Field, @ViewBuilder _ content: () -> V) -> some View {
        VStack(alignment: .leading, spacing: 3) {
            Text(label).font(.footnote).foregroundStyle(Brand.inkSoft)
            content().font(.body).foregroundStyle(Brand.ink).focused($focus, equals: field)
        }
        .framed(focus == field)
        .onTapGesture { focus = field }
    }

    private var tiles: some View {
        VStack(alignment: .leading, spacing: 10) {
            Text("Photos").font(.brand(17, .bold)).foregroundStyle(Brand.ink)
            HStack(spacing: 12) {
                ForEach(0..<max(1 + Sightings.maxExtras, photos.count), id: \.self) { i in
                    if i < photos.count {
                        square.overlay { Image(uiImage: photos[i]).resizable().aspectRatio(contentMode: .fill) }
                            .clipShape(.rect(cornerRadius: 14))
                            .accessibilityLabel("Photograph")
                    } else if room {
                        Menu {
                            Button(action: onCamera) { Label("Take a photograph", systemImage: "camera") }
                            Button(action: onLibrary) { Label("Choose from your photos", systemImage: "photo.on.rectangle") }
                        } label: {
                            square.overlay { Image(systemName: "plus").font(.system(size: 22, weight: .semibold)).foregroundStyle(Brand.moss) }
                        }
                        .buttonStyle(.plain)
                        .accessibilityLabel("Add photo")
                        .accessibilityIdentifier(i == photos.count ? "add-extra-photo" : "add-extra-photo-\(i)")
                    } else {
                        Color.clear.aspectRatio(1, contentMode: .fit)
                    }
                }
            }
        }
        .padding(.top, 6)
    }

    private var square: some View {
        RoundedRectangle(cornerRadius: 14).fill(Brand.surfaceMuted).aspectRatio(1, contentMode: .fit).contentShape(.rect)
    }
}

private extension View {
    /// The app's bordered field (Edit tree's), moss while you type in it.
    func framed(_ active: Bool) -> some View {
        frame(maxWidth: .infinity, alignment: .leading)
            .padding(.horizontal, 15).padding(.vertical, 11)
            .overlay(RoundedRectangle(cornerRadius: 16).stroke(active ? Brand.moss : Brand.hairline, lineWidth: active ? 1.5 : 1))
            .contentShape(.rect)
    }
}
