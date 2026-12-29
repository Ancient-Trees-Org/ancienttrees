// Setting the name and the face people see.
//
// The name is the only required field and it is the only one that has to be
// anything: no real name is asked for, no location, no age. That restraint is
// the point rather than a gap. Hidde opened this on 2026-08-26 ("extra
// persoonsgegevens moet gewoon"), and the way to keep an opened door narrow is
// to ask for the least that makes the feature work.
//
// One door opened wider on 2026-10-16: a COUNTRY, for the flag after your name
// (Hidde: "Yes to storing a country per account", after Polarsteps' profile).
// Optional, picked by the person, never guessed from where the phone is.
//
// The photograph is optional and stays optional. It goes to the `avatars`
// bucket under the person's own id, so one person owns one folder and deleting
// the account leaves nothing behind pointing at it.

import SwiftUI
import PhotosUI

struct ProfileEditor: View {
    @Environment(\.dismiss) private var dismiss
    @Environment(Account.self) private var account
    @Environment(Profiles.self) private var profiles

    @State private var name = ""
    @State private var country: String?
    @State private var picked: PhotosPickerItem?
    @State private var preview: UIImage?
    /// A picked photo waiting in Move and Scale (AvatarCropper).
    @State private var cropping: UIImage?
    @State private var saving = false
    @State private var failed = false
    @State private var reason: String?
    @State private var filled = false

    var body: some View {
        NavigationStack {
            Form {
                // THE PHOTO LEADS, LARGE AND CENTRED, with Change photo under
                // it, and no headings (Hidde, 2026-11-04: "de alignment van de
                // titel your picture your name en your country lijkt raar").
                // Instagram, AllTrails, Strava and Apple's contact card all
                // draw it this way; three headings over three single rows is
                // what looked odd.
                Section {
                    VStack(spacing: 8) {
                        ZStack {
                            Circle().fill(Brand.moss.opacity(0.12))
                            if let preview {
                                Image(uiImage: preview).resizable()
                                    .aspectRatio(contentMode: .fill).clipShape(.circle)
                            } else if let url = profiles.me?.avatar_url, let u = URL(string: url) {
                                TreePhoto(url: u) { Color.clear }
                                    .clipShape(.circle)
                            } else {
                                Image(systemName: "person.fill")
                                    .font(.system(size: 36))
                                    .foregroundStyle(Brand.moss.opacity(0.6))
                            }
                        }
                        .frame(width: 96, height: 96)

                        PhotosPicker(selection: $picked, matching: .images) {
                            Text(preview == nil && profiles.me?.avatar_url == nil
                                 ? String(localized: "Choose a photo") : String(localized: "Change photo"))
                                .frame(minHeight: 44)
                                .contentShape(.rect)
                        }
                    }
                    .frame(maxWidth: .infinity)
                    .listRowBackground(Color.clear)
                }

                // One card, each row naming itself, the value on the right,
                // as Apple's contact card. The flag after your name is iOS
                // Settings' shape for a long choice: a row that opens a list.
                Section {
                    LabeledContent("Name") {
                        TextField("The name people see", text: $name)
                            .textInputAutocapitalization(.words)
                            .multilineTextAlignment(.trailing)
                    }
                    // A row that opens a SEARCHABLE list, scrolled to your
                    // country, as iOS Settings > Language & Region does (release
                    // walk 2026-11-25: 250 rows from the top, no search, and two
                    // taps landed on a neighbour while the list still glided).
                    NavigationLink {
                        CountryList(country: $country)
                    } label: {
                        LabeledContent("Country") { Text(countryShown) }
                    }
                    // Said as one control, "Country, Netherlands", as the
                    // Picker it replaced was (CountryStaysWalk reads it).
                    .accessibilityElement(children: .ignore)
                    .accessibilityLabel("Country")
                    .accessibilityValue(countryShown)
                    .accessibilityAddTraits(.isButton)
                    .accessibilityIdentifier("profile-country")
                }
                if failed {
                    VStack(alignment: .leading, spacing: 4) {
                        Text("That did not save. Try again in a moment.")
                        if let reason {
                            Text("What went wrong: \(reason).")
                                .font(.caption)
                        }
                    }
                    .font(.footnote).foregroundStyle(.red)
                }
            }
            .navigationTitle("Your profile")
            .navigationBarTitleDisplayMode(.inline)
            // The sweep's root (SweepFrames "profile-edit"): a container, so the
            // editor's rows are measured under it (android_spacing.py, 2026-11-11).
            .accessibilityElement(children: .contain)
            .accessibilityIdentifier("profile-editor")
            .toolbar {
                ToolbarItem(placement: .cancellationAction) {
                    Button("Cancel") { dismiss() }
                        .accessibilityIdentifier("profile-editor-cancel")
                }
                ToolbarItem(placement: .confirmationAction) {
                    Button(saving ? "Saving" : "Save") { save() }
                        .disabled(saving || name.trimmingCharacters(in: .whitespaces).isEmpty)
                }
            }
            .task {
                // ONCE PER OPENING (2026-11-22, a reader: "helaas wil het land
                // bij mij nog niet blijven staan"). The Country list is pushed
                // over this Form, so coming back from it runs this task again;
                // without the guard it put the saved country back over the one
                // just picked, and a typed name with it. CountryStaysWalk.
                guard !filled else { return }
                filled = true
                name = profiles.me?.display_name ?? ""
                // Unchosen and no row yet: the phone's region, stored with
                // the first Save. "Don't show" stays as chosen.
                country = profiles.myCountry
                    ?? (profiles.myFlagHidden ? nil : Profiles.countryGuess())
                // -avatar-crop: Move and Scale on one of our own photographs, since a
                // test cannot pick one from the phone's library (AvatarCropWalk).
                if ProcessInfo.processInfo.arguments.contains("-avatar-crop"),
                   let url = Bundle.main.url(forResource: "hero-1", withExtension: "jpg") {
                    cropping = UIImage(contentsOfFile: url.path)
                }
            }
            .onChange(of: picked) { _, item in
                guard let item else { return }
                Task {
                    if let data = try? await item.loadTransferable(type: Data.self),
                       let img = UIImage(data: data) {
                        // Move and Scale first (AvatarCropper; 2026-12-14).
                        cropping = img
                    }
                    picked = nil
                }
            }
            .fullScreenCover(isPresented: Binding(get: { cropping != nil },
                                                  set: { if !$0 { cropping = nil } })) {
                if let img = cropping {
                    AvatarCropper(image: img,
                                  onCancel: { cropping = nil },
                                  onChoose: { preview = $0; cropping = nil })
                }
            }
        }
    }

    private func save() {
        guard let s = account.session else { return }
        saving = true
        Task {
            // A TOKEN THAT IS STILL GOOD. This read session.accessToken
            // directly, and those expire after an hour, so saving failed for
            // anybody signed in longer than that: both calls came back 401 and
            // the screen said "that did not save" without knowing why.
            Avatars.lastFailure = nil
            guard let token = await account.freshToken() else {
                // The commonest cause by far, and the one that was silent: a
                // token that has expired and could not be renewed.
                reason = String(localized: "your sign-in has expired")
                saving = false; failed = true; return
            }
            var url = profiles.me?.avatar_url
            // 512 points is plenty for a face in a 62 point circle, and it
            // turns an eight megapixel camera file into about forty kilobytes.
            if let preview, let jpeg = Sightings.downsized(preview, max: 512) {
                url = await Avatars.upload(jpeg, userId: s.userId, token: token) ?? url
            }
            var ok = await profiles.save(name: name.trimmingCharacters(in: .whitespaces),
                                         avatarURL: url, userId: s.userId, token: token)
            var countryFailed = false
            if ok, country != profiles.myCountry || (country == nil && !profiles.myFlagHidden) {
                ok = await profiles.saveCountry(country, userId: s.userId, token: token)
                countryFailed = !ok
            }
            saving = false
            if ok { dismiss() } else {
                reason = countryFailed ? String(localized: "your country would not save")
                    : Avatars.lastFailure.map { String(localized: "\($0) would not upload") } ?? String(localized: "the server refused it")
                failed = true
            }
        }
    }

    /// What the Country row shows: the flag and name, or "Don't show".
    private var countryShown: String {
        country.flatMap { code in Self.countries.first { $0.code == code } }.map(Self.row) ?? String(localized: "Don't show", comment: "country row: show no country")
    }

    /// A picker row: the flag, then the country's name.
    static func row(_ c: (code: String, name: String)) -> String {
        [CountryFlag.emoji(c.code), c.name].compactMap { $0 }.joined(separator: "  ")
    }

    /// Every ISO country by its English name, for the picker.
    static let countries: [(code: String, name: String)] = {
        let en = Locale(identifier: "en")
        return Locale.Region.isoRegions
            .map(\.identifier)
            .filter { $0.count == 2 && $0.allSatisfy(\.isLetter) }
            .compactMap { code in en.localizedString(forRegionCode: code).map { (code, $0) } }
            .sorted { $0.1.localizedCaseInsensitiveCompare($1.1) == .orderedAscending }
    }()
}

/// The country list behind Edit profile's Country row: a search field, the
/// chosen one ticked and in view on opening, a tap that picks and goes back.
struct CountryList: View {
    @Binding var country: String?
    @Environment(\.dismiss) private var dismiss
    @State private var query = ""

    /// The countries whose English name, or code, starts what was typed, or
    /// any word in the name. Pure, for the test.
    static func matching(_ query: String) -> [(code: String, name: String)] {
        let q = SpeciesSearch.fold(query)
        guard !q.isEmpty else { return ProfileEditor.countries }
        return ProfileEditor.countries.filter {
            SpeciesSearch.startsAWord($0.name, q) || $0.code.lowercased() == q
        }
    }

    var body: some View {
        ScrollViewReader { reader in
            List {
                if query.isEmpty { pickRow(nil, String(localized: "Don't show", comment: "country row: show no country")) }
                ForEach(Self.matching(query), id: \.code) { c in
                    pickRow(c.code, ProfileEditor.row(c))
                }
            }
            .searchable(text: $query, placement: .navigationBarDrawer(displayMode: .always),
                        prompt: String(localized: "Search countries"))
            .navigationTitle("Country")
            .navigationBarTitleDisplayMode(.inline)
            .onAppear { if let country { reader.scrollTo(country, anchor: .center) } }
        }
    }

    private func pickRow(_ code: String?, _ label: String) -> some View {
        Button {
            country = code
            dismiss()
        } label: {
            HStack {
                Text(label).foregroundStyle(Brand.ink)
                Spacer()
                if country == code {
                    Image(systemName: "checkmark").foregroundStyle(Brand.moss)
                }
            }
            .contentShape(.rect)
        }
        .id(code ?? "none")
    }
}

/// The bucket half. One file per person, at a path only they may write, which
/// is what the storage policies in supabase/profiles.sql enforce.
enum Avatars {
    /// What went wrong on the last attempt, shown on the editor rather than
    /// swallowed. Cleared when a save starts.
    static var lastFailure: String?

    static func upload(_ jpeg: Data, userId: String, token: String) async -> String? {
        // Three deletingLastPathComponent calls used to walk this back up from
        // the submissions table to the project root, with the count of them
        // load-bearing and commented. Supa knows where the project is.
        var r = Supa.request("/storage/v1/object/avatars/\(userId)/avatar.jpg",
                             token: token, body: jpeg)
        r.setValue("image/jpeg", forHTTPHeaderField: "Content-Type")
        r.setValue("true", forHTTPHeaderField: "x-upsert")
        guard let (body, response) = try? await Net.upload(for: r, from: jpeg),
              (200..<300).contains((response as? HTTPURLResponse)?.statusCode ?? 0) else {
            // WHY, not just no. A failure that says nothing is a failure nobody
            // can fix, and this one cost an afternoon of guessing between an
            // expired token, a bucket policy and a size limit (2026-08-27).
            lastFailure = String(localized: "the picture")
            return nil
        }
        _ = body
        return Supa.url + "/storage/v1/object/public/avatars/\(userId)/avatar.jpg"
    }
}
