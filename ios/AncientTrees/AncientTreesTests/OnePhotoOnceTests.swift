// One tap saves one photograph, and the payoff says when it has gone.
//
// 2026-12-03, a reader in Scarborough (bug ESC-2026-12-03-adding-photos-to-a-
// tree-we-map-on-iphone): one Save stored the same photograph as two trees
// 0.12 s apart, his second try 46 s later made a third, and his second
// photograph never left the phone, because nothing on the screen said whether
// the first had. These tests pin the two halves of the fix: the same picture of
// the same tree is written once, and the send state a photograph shows.

import Testing
import Foundation
import UIKit
@testable import AncientTrees

@MainActor
@Suite(.serialized)
struct OnePhotoOnceTests {

    private func folder() -> URL {
        let url = FileManager.default.temporaryDirectory
            .appendingPathComponent("one-photo-" + UUID().uuidString)
        try? FileManager.default.createDirectory(at: url, withIntermediateDirectories: true)
        return url
    }

    private func picture(_ colour: UIColor) -> UIImage {
        UIGraphicsImageRenderer(size: CGSize(width: 40, height: 40)).image { ctx in
            colour.setFill(); ctx.fill(CGRect(x: 0, y: 0, width: 40, height: 40))
        }
    }

    @Test func theSamePhotoOfTheSameTreeIsSavedOnce() {
        let dir = folder(); defer { try? FileManager.default.removeItem(at: dir) }
        var sent = 0
        let hook = Sightings.syncOne
        Sightings.syncOne = { _ in sent += 1 }
        defer { Sightings.syncOne = hook }
        let s = Sightings(folder: dir)
        let beech = picture(.brown)
        let first = s.record(treeId: "sca_001", name: "Beech", lat: 54.27, lng: -0.47, image: beech)
        let again = s.record(treeId: "sca_001", name: "Beech", lat: 54.27, lng: -0.47, image: beech)
        #expect(s.all.count == 1, "one Save of one photograph made two trees")
        #expect(again.id == first.id)
        #expect(sent == 1, "the copy was sent to the account as well")
    }

    @Test func aDifferentPhotoOfTheSameTreeIsKept() {
        let dir = folder(); defer { try? FileManager.default.removeItem(at: dir) }
        let hook = Sightings.syncOne
        Sightings.syncOne = nil
        defer { Sightings.syncOne = hook }
        let s = Sightings(folder: dir)
        s.record(treeId: "sca_001", name: "Beech", lat: 54.27, lng: -0.47, image: picture(.brown))
        s.record(treeId: "sca_001", name: "Beech", lat: 54.27, lng: -0.47, image: picture(.green))
        #expect(s.all.count == 2, "a second, different photograph was thrown away")
    }

    @Test func aPhotoShowsSendingThenSent() {
        let dir = folder(); defer { try? FileManager.default.removeItem(at: dir) }
        let hook = Sightings.syncOne
        Sightings.syncOne = nil
        defer { Sightings.syncOne = hook }
        let s = Sightings(folder: dir)
        let rec = s.record(treeId: "sca_001", name: "Beech", lat: 54.27, lng: -0.47, image: picture(.brown))
        #expect(s.sendState(rec.id) == .sending, "a fresh photograph did not say it was going")
        s.sendStarted(rec.id)
        #expect(s.sendState(rec.id) == .sending)
        s.markSynced(rec.id, sent: s.all[0])
        s.sendEnded(rec.id, landed: true)
        #expect(s.sendState(rec.id) == .sent, "a photograph the account has did not say Sent")
    }

    @Test func aFailedSendWaitsForAConnection() {
        let dir = folder(); defer { try? FileManager.default.removeItem(at: dir) }
        let hook = Sightings.syncOne
        Sightings.syncOne = nil
        defer { Sightings.syncOne = hook }
        let s = Sightings(folder: dir)
        let rec = s.record(treeId: "sca_001", name: "Beech", lat: 54.27, lng: -0.47, image: picture(.brown))
        s.sendStarted(rec.id)
        s.sendEnded(rec.id, landed: false)
        #expect(s.sendState(rec.id) == .waiting, "a send that failed still said Sending")
        s.sendStarted(rec.id)
        #expect(s.sendState(rec.id) == .sending, "a retry did not show it was going again")
    }

    @Test func theLineSaysNothingMoreIsNeeded() {
        #expect(CollectSheet.sendLine(.waiting, count: 2) == "Waiting for a connection. We'll send them automatically.")
        #expect(CollectSheet.sendLine(.waiting, count: 1) == "Waiting for a connection. We'll send it automatically.")
        #expect(CollectSheet.addedTitle(count: 3, name: "The Beech") == "3 photos added to the Beech")
    }
}
