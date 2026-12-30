// The 3000 pixel copy beside the small photograph (Kit/LargePhotos.swift):
// nothing while the switch is off, the right size when on, only what the
// account already holds, and never over mobile data.
import Testing
import Foundation
import UIKit
@testable import AncientTrees

@MainActor
@Suite(.serialized)
struct LargePhotosTests {
    private func folder() -> URL {
        FileManager.default.temporaryDirectory.appendingPathComponent("large-" + UUID().uuidString)
    }
    private func picture(_ w: CGFloat, _ h: CGFloat) -> UIImage {
        let f = UIGraphicsImageRendererFormat.default(); f.scale = 1
        return UIGraphicsImageRenderer(size: CGSize(width: w, height: h), format: f).image { c in
            UIColor.brown.setFill(); c.fill(CGRect(x: 0, y: 0, width: w, height: h))
        }
    }

    @Test func offKeepsNothing() async {
        let l = LargePhotos(folder: folder(), allowed: { false })
        await l.keep(picture(4032, 3024), as: "a.jpg")?.value
        #expect(l.waiting.isEmpty)
        #expect(LargePhotos.shared.on == false, "on before the feed said so")
    }

    @Test func aCameraPhotoIsKeptAt3000() async throws {
        let dir = folder(); defer { try? FileManager.default.removeItem(at: dir) }
        let l = LargePhotos(folder: dir, allowed: { true })
        await l.keep(picture(3024, 4032), as: "a.jpg")?.value
        let got = try #require(UIImage(contentsOfFile: dir.appendingPathComponent("a.jpg").path))
        #expect(max(got.size.width, got.size.height) * got.scale == 3000)
        #expect(l.keep(picture(1600, 1200), as: "b.jpg") == nil, "no second file for a small photograph")
        #expect(l.waiting == ["a.jpg"])
    }

    @Test func onlyWhatTheAccountHasTheSmallCopyOf() {
        let a = UUID(), b = UUID()
        let files = [a.uuidString + ".jpg", Sightings.extraFile(a, 1), b.uuidString + ".jpg"]
        #expect(LargePhotos.ready(files, landed: [a.uuidString]) == Array(files.prefix(2)))
    }

    @Test func aRemovedTreeTakesItsLargeCopiesAndNobodyElses() async {
        let dir = folder(); defer { try? FileManager.default.removeItem(at: dir) }
        let l = LargePhotos(folder: dir, allowed: { true })
        let a = UUID(), b = UUID()
        for f in [a.uuidString + ".jpg", Sightings.extraFile(a, 1), b.uuidString + ".jpg"] {
            await l.keep(picture(2400, 1800), as: f)?.value
        }
        l.forgetExtras(a)
        #expect(Set(l.waiting) == [a.uuidString + ".jpg", b.uuidString + ".jpg"])
        l.forget(a)
        #expect(l.waiting == [b.uuidString + ".jpg"])
    }

    @Test func theNumberFromTheServer() {
        #expect(LargePhotos.number(Data("-1".utf8)) == -1)
        #expect(LargePhotos.number(Data("null".utf8)) == nil)
    }
}

// In the suite that owns the faults, so no other test runs beside them.
extension WithTheNetworkTakenAway {
    @MainActor
    struct SendingALargePhoto {
        private func setUp() async -> (LargePhotos, Sightings, Account, URL, Sightings.Sighting) {
            let dir = FileManager.default.temporaryDirectory.appendingPathComponent("large-net-" + UUID().uuidString)
            let hook = Sightings.syncOne
            Sightings.syncOne = nil
            let mine = Sightings(folder: dir.appendingPathComponent("trees"))
            let s = mine.record(treeId: nil, name: "Oak", lat: 52, lng: 5, image: nil)
            Sightings.syncOne = hook
            let account = Account(restoring: Session(accessToken: "access", refreshToken: "refresh",
                expiresAt: Date().addingTimeInterval(3600),
                userId: "00000000-0000-0000-0000-0000000000ab", email: "walker@ancienttrees.app"))
            let l = LargePhotos(folder: dir.appendingPathComponent("large"), allowed: { true })
            let f = UIGraphicsImageRendererFormat.default(); f.scale = 1
            let img = UIGraphicsImageRenderer(size: CGSize(width: 3200, height: 2400), format: f).image { c in
                UIColor.green.setFill(); c.fill(CGRect(x: 0, y: 0, width: 3200, height: 2400))
            }
            await l.keep(img, as: s.id.uuidString + ".jpg")?.value
            l.attach(account, mine)
            return (l, mine, account, dir, s)
        }

        @Test func itWaitsForTheSmallOneThenGoesOnce() async throws {
            Faults.reset(); defer { Faults.reset() }
            let (l, mine, account, dir, s) = await setUp()
            defer { try? FileManager.default.removeItem(at: dir) }
            Faults.stub("/storage/v1/object/sightings-large/", json: [:])
            await l.send()?.value
            #expect(Faults.sent(to: "sightings-large").isEmpty, "sent before the small photograph had landed")
            #expect(l.waiting.count == 1)

            mine.markSynced(s.id)
            await l.send()?.value
            let sent = Faults.sent(to: "sightings-large/\(account.session!.userId)/\(s.id.uuidString).jpg")
            #expect(sent.count == 1)
            #expect((sent.first?.body?.count ?? 0) > 1000, "an empty file went up")
            #expect(l.waiting.isEmpty, "sent and still on the phone")
        }

        @Test func noSignalAndABrokenServerKeepIt() async {
            Faults.reset(); defer { Faults.reset() }
            let (l, mine, account, dir, s) = await setUp()
            defer { try? FileManager.default.removeItem(at: dir) }
            mine.markSynced(s.id)
            for mode in [Faults.Mode.offline, .server] {
                Faults.mode = mode
                await l.send()?.value
                #expect(l.waiting.count == 1, "lost with \(mode)")
                #expect(account.isSignedIn)
            }
        }

        /// Signed out at launch, then in: the first photograph of a new account
        /// was never kept large until the app had been away and back (2026-12-30).
        @Test func openAsSoonAsSomebodySignsIn() async {
            Faults.reset(); defer { Faults.reset() }
            Faults.stub("version.json", json: ["switches": ["large_photos": true, "large_photos_share": 100]])
            await AppSwitches.shared.refresh()
            #expect(AppSwitches.shared.largePhotos)
            let (_, mine, account, dir, _) = await setUp()
            defer { try? FileManager.default.removeItem(at: dir) }
            Faults.stub("/rest/v1/rpc/large_photo_bucket", body: Data("42".utf8))
            let l = LargePhotos(folder: dir.appendingPathComponent("new"))
            await l.refresh(Account(restoring: nil), mine)
            #expect(!l.on, "on with nobody signed in")
            await l.refresh(account, mine)
            #expect(l.on, "still closed after signing in")
            Faults.reset()
            Faults.stub("version.json", json: ["switches": ["large_photos": false]])
            await AppSwitches.shared.refresh()
        }

        @Test func neverOverMobileData() {
            let r = LargePhotos.request("a.jpg", Session(accessToken: "a", refreshToken: "r",
                expiresAt: Date(), userId: "u", email: nil))
            #expect(!r.allowsExpensiveNetworkAccess && !r.allowsConstrainedNetworkAccess)
            #expect(r.httpMethod == "POST")
        }
    }
}
