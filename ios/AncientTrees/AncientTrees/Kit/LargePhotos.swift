// A LARGE COPY OF A PHOTOGRAPH, beside the one the app has always sent
// (Hidde, 2026-12-23: "gewoon voor de toekomst van het product ... het is toch
// wel zonde als ze worden verkleind", and "Ja, in stappen").
//
// Everything else keeps using the 1600 pixel photograph: the row, the page, the
// feed, our runners. This is a second file of 3000 pixels, sent afterwards and
// only over wifi, into a bucket of its own (supabase/large-photos.sql) that the
// backup and the repository never see. It is never a reason for a tree to wait:
// the small photograph goes first, and a large one that fails says nothing and
// is tried again when the app is next opened.
//
// OFF until the feed says `"large_photos": true`, and then for the accounts
// under `large_photos_share`: 0 is our own alone, as push_share does it.
//
// THE FOLDER IS THE QUEUE: a file is there until the account has it.
import Foundation
import UIKit

@MainActor
final class LargePhotos {
    static let shared = LargePhotos()

    nonisolated static let maxPixel: CGFloat = 3000
    /// Not worth a second file when it is hardly larger than the first.
    nonisolated static let worthIt: CGFloat = 2000
    /// Room for about a hundred. Past it no new ones are kept until some have gone.
    nonisolated static let maxQueue = 300_000_000

    private let folder: URL
    /// Injected by the tests; the app asks the switches and the account's number.
    private let allowed: (() -> Bool)?
    private weak var account: Account?
    private weak var sightings: Sightings?
    /// This account's number, 0 to 99, -1 for our own, 100 while unknown.
    private var bucket = 100
    private var number: (user: String, value: Int)?
    private var sending = false
    private var again = false

    init(folder: URL? = nil, allowed: (() -> Bool)? = nil) {
        self.folder = folder ?? FileManager.default
            .urls(for: .applicationSupportDirectory, in: .userDomainMask)[0]
            .appendingPathComponent("large-photos")
        self.allowed = allowed
    }

    var on: Bool {
        if let allowed { return allowed() }
        return AppSwitches.shared.largePhotos && bucket < AppSwitches.shared.largePhotosShare
    }

    /// At launch and on every return: may this account, and what is still waiting.
    func refresh(_ account: Account, _ sightings: Sightings) async {
        attach(account, sightings)
        guard AppSwitches.shared.largePhotos, let s = await account.freshSession() else { bucket = 100; return }
        if number?.user != s.userId {
            bucket = 100
            guard let (data, resp) = try? await Net.data(for: Supa.request(
                    "/rest/v1/rpc/large_photo_bucket", token: s.accessToken, body: [:] as [String: Any])),
                  (resp as? HTTPURLResponse)?.statusCode == 200,
                  let n = Self.number(data) else { return }
            number = (s.userId, n)
        }
        bucket = number?.value ?? 100
        send()
    }
    func attach(_ account: Account, _ sightings: Sightings) {
        self.account = account
        self.sightings = sightings
    }
    nonisolated static func number(_ data: Data) -> Int? {
        String(data: data, encoding: .utf8).flatMap { Int($0.trimmingCharacters(in: .whitespacesAndNewlines)) }
    }

    // MARK: - keeping

    /// Keep `image` large under the file name its small copy has. Shrinking and
    /// writing happen beside the main thread, after the sheet has moved on.
    @discardableResult
    func keep(_ image: UIImage, as file: String) -> Task<Void, Never>? {
        guard on, Self.worthKeeping(image), size() < Self.maxQueue else { return nil }
        let at = folder.appendingPathComponent(file)
        makeFolder()
        return Task {
            await Task.detached(priority: .utility) {
                if let data = Sightings.downsized(image, max: Self.maxPixel) {
                    try? data.write(to: at, options: .atomic)
                }
            }.value
            send()
        }
    }
    nonisolated static func worthKeeping(_ image: UIImage) -> Bool {
        max(image.size.width, image.size.height) * image.scale >= worthIt
    }

    /// Out of the phone's own backup: it is on its way to the account.
    private func makeFolder() {
        try? FileManager.default.createDirectory(at: folder, withIntermediateDirectories: true)
        var v = URLResourceValues(); v.isExcludedFromBackup = true
        var f = folder; try? f.setResourceValues(v)
    }

    var waiting: [String] {
        ((try? FileManager.default.contentsOfDirectory(atPath: folder.path)) ?? [])
            .filter { $0.hasSuffix(".jpg") }.sorted()
    }
    private func size() -> Int {
        waiting.reduce(0) { n, f in
            let a = try? FileManager.default.attributesOfItem(atPath: folder.appendingPathComponent(f).path)
            return n + ((a?[.size] as? Int) ?? 0)
        }
    }

    // MARK: - letting go

    /// The tree is gone, or this phone was signed out of the account that has it.
    func forget(_ id: UUID) {
        for f in waiting where f.hasPrefix(id.uuidString) { drop(f) }
    }
    /// A further photograph was removed, so the numbers of the ones after it move
    /// up by one in the account. A large copy under an old number would be the
    /// wrong picture: every large extra of this tree goes, here and there.
    func forgetExtras(_ id: UUID) {
        for f in waiting where f.hasPrefix(id.uuidString + "-") { drop(f) }
        guard on, let account else { return }
        Task {
            guard let s = await account.freshSession() else { return }
            for n in 1...Sightings.maxExtras { await Self.delete(Sightings.extraFile(id, n), s) }
        }
    }
    private func drop(_ file: String) {
        try? FileManager.default.removeItem(at: folder.appendingPathComponent(file))
    }

    /// Everything this tree has in the account's large bucket.
    static func deleteAll(_ id: UUID, session s: Session) async {
        await delete(id.uuidString + ".jpg", s)
        for n in 1...Sightings.maxExtras { await delete(Sightings.extraFile(id, n), s) }
    }
    private static func delete(_ file: String, _ s: Session) async {
        _ = try? await Net.data(for: Supa.request("/storage/v1/object/sightings-large/\(s.userId)/\(file)",
                                                  method: "DELETE", token: s.accessToken))
    }

    // MARK: - sending

    /// Only what the account already holds the small copy of. `landed` is every
    /// sighting that has fully arrived.
    nonisolated static func ready(_ files: [String], landed: Set<String>) -> [String] {
        files.filter { landed.contains(String($0.prefix(36))) }
    }

    @discardableResult
    func send() -> Task<Void, Never>? {
        guard on, let account, let sightings, !waiting.isEmpty else { return nil }
        if sending { again = true; return nil }
        sending = true
        return Task {
            // A minute or so to finish when the app is put away.
            let app = UIApplication.shared
            var hold = UIBackgroundTaskIdentifier.invalid
            hold = app.beginBackgroundTask { app.endBackgroundTask(hold); hold = .invalid }
            repeat {
                again = false
                let landed = Set(sightings.all.filter { $0.syncedAt != nil && $0.draft != true }.map(\.id.uuidString))
                for file in Self.ready(waiting, landed: landed) {
                    guard on, let s = await account.freshSession(),
                          sightings.all.contains(where: { file.hasPrefix($0.id.uuidString) }),
                          await upload(file, s) else { again = false; break }
                    drop(file)
                }
            } while again
            sending = false
            if hold != .invalid { app.endBackgroundTask(hold) }
        }
    }

    private func upload(_ file: String, _ s: Session) async -> Bool {
        let at = folder.appendingPathComponent(file)
        guard let body = try? Data(contentsOf: at) else { return false }
        guard let (_, resp) = try? await Net.upload(for: Self.request(file, s), from: body) else { return false }
        let ok = (200..<300).contains((resp as? HTTPURLResponse)?.statusCode ?? 0)
        Measure.event("large_photo", ["sent": ok ? "yes" : "no", "kb": String(body.count / 1000)])
        return ok
    }
    /// Wifi only: iOS itself refuses these over mobile data, a hotspot or Low Data Mode.
    static func request(_ file: String, _ s: Session) -> URLRequest {
        var r = Supa.request("/storage/v1/object/sightings-large/\(s.userId)/\(file)", token: s.accessToken)
        r.setValue("image/jpeg", forHTTPHeaderField: "Content-Type")
        r.setValue("true", forHTTPHeaderField: "x-upsert")
        r.allowsExpensiveNetworkAccess = false
        r.allowsConstrainedNetworkAccess = false
        r.timeoutInterval = 60
        return r
    }
}
