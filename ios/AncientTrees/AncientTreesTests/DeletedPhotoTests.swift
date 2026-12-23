// A photograph its owner deletes leaves the public bucket too. Found
// 2026-12-23: the row and the private files went, and the copy anybody with
// the address can open stayed behind.
import Testing
import Foundation
@testable import AncientTrees

extension WithTheNetworkTakenAway {
    @MainActor
    struct WhenAPhotographIsDeleted {
        private let user = "00000000-0000-0000-0000-0000000000ab"

        private func signedIn() -> Account {
            Account(restoring: Session(accessToken: "access", refreshToken: "refresh",
                                       expiresAt: Date().addingTimeInterval(3600),
                                       userId: user, email: "walker@ancienttrees.app"))
        }

        @Test func thePublicCopyGoesWithIt() async throws {
            Faults.reset(); defer { Faults.reset() }
            Faults.stub("/storage/v1/object/", json: [:])
            Faults.stub("/rest/v1/sightings", json: [])
            let dir = FileManager.default.temporaryDirectory.appendingPathComponent("deleted-" + UUID().uuidString)
            defer { try? FileManager.default.removeItem(at: dir) }
            let id = UUID()
            await SightingSync.remove(account: signedIn(), sightings: Sightings(folder: dir), id: id)

            let gone = Faults.seen.filter { $0.method == "DELETE" }.map(\.url)
            // A phone writes the id in capitals, the website in lowercase.
            for name in [id.uuidString, id.uuidString.lowercased()] {
                #expect(gone.contains { $0.hasSuffix("/object/shared-sightings/\(user)/\(name).jpg") },
                        "the public copy stayed: \(name)")
                #expect(gone.contains { $0.hasSuffix("/object/sightings/\(user)/\(name).jpg") },
                        "the private photograph stayed: \(name)")
            }
            // The files before the row, or a failure leaves a file nothing names.
            let last = try #require(gone.last)
            #expect(last.contains("/rest/v1/sightings?id=eq."))
            #expect(!gone.contains { $0.contains("/object/photos/") }, "a published photograph is not theirs to delete")
        }
    }
}
