// The catalogue is downloaded when it changed, and only then.
//
// Found 2026-12-28: iOS calls a launch "active" too, so the check that runs on
// coming back to the app ran before the saved copy had been read. The store had
// no version to compare yet, called that out of date, and fetched all sixteen
// megabytes at every cold launch.

import Testing
import Foundation
@testable import AncientTrees

@MainActor
@Suite
struct TheCatalogueIsFetchedOnlyWhenItChanged {

    /// A server on one version, which remembers what it was asked for. Handed to
    /// the store rather than armed in Faults: the app hosting these tests
    /// refreshes its own catalogue at launch and would answer in its place.
    @MainActor
    private final class Server {
        nonisolated deinit {}
        let version: String
        var asked: [String] = []
        init(version: String) { self.version = version }

        func answer(_ url: URL) throws -> Data {
            asked.append(url.lastPathComponent)
            switch url {
            case Feed.version:
                return Data(#"{"version":"\#(version)","trees":0,"cities":0}"#.utf8)
            case Feed.trees: return TheCatalogueIsFetchedOnlyWhenItChanged.trees(version)
            case Feed.walks: return TheCatalogueIsFetchedOnlyWhenItChanged.walks(version)
            default: throw URLError(.fileDoesNotExist)
            }
        }
    }

    nonisolated private static func trees(_ v: String) -> Data { Data(#"{"version":"\#(v)","count":0,"trees":[]}"#.utf8) }
    nonisolated private static func walks(_ v: String) -> Data { Data(#"{"version":"\#(v)","count":0,"walks":[]}"#.utf8) }

    /// A phone that already downloaded `version`.
    private func phone(holding version: String) throws -> URL {
        let dir = FileManager.default.temporaryDirectory.appendingPathComponent("refresh-" + UUID().uuidString)
        try FileManager.default.createDirectory(at: dir, withIntermediateDirectories: true)
        try Self.trees(version).write(to: dir.appending(path: "trees.json"))
        try Self.walks(version).write(to: dir.appending(path: "walks.json"))
        return dir
    }

    /// The launch as it happened: the refresh is asked before anything was read.
    @Test func aRefreshBeforeTheSavedCopyIsReadDownloadsNothing() async throws {
        let dir = try phone(holding: "one"); defer { try? FileManager.default.removeItem(at: dir) }
        let server = Server(version: "one")
        let store = CatalogueStore(downloads: dir, fetch: { try await server.answer($0) })

        await store.refresh()
        await store.loadBundled()

        #expect(store.catalogue?.version == "one")
        #expect(server.asked == ["version.json"], "the version had not changed and it fetched \(server.asked)")
    }

    /// Both at once, which is what a launch does.
    @Test func aLaunchAsksOnceAndDownloadsNothing() async throws {
        let dir = try phone(holding: "one"); defer { try? FileManager.default.removeItem(at: dir) }
        let server = Server(version: "one")
        let store = CatalogueStore(downloads: dir, fetch: { try await server.answer($0) })

        async let back: Void = store.refresh()
        async let load: Void = store.loadBundled()
        _ = await (back, load)

        #expect(store.catalogue?.version == "one")
        #expect(server.asked == ["version.json"], "the version had not changed and it fetched \(server.asked)")
    }

    /// And a new version still arrives, on screen and on disk, and is not put
    /// back to the old one by a read that finishes later.
    @Test func aNewVersionIsStillFetchedAndKept() async throws {
        let dir = try phone(holding: "one"); defer { try? FileManager.default.removeItem(at: dir) }
        let server = Server(version: "two")
        let store = CatalogueStore(downloads: dir, fetch: { try await server.answer($0) })

        async let back: Void = store.refresh()
        async let load: Void = store.loadBundled()
        _ = await (back, load)

        #expect(store.catalogue?.version == "two")
        #expect(server.asked.contains("trees.json"))
        let kept = try Data(contentsOf: dir.appending(path: "trees.json"))
        #expect(kept == Self.trees("two"), "the new catalogue was not kept for the next launch")

        // The next launch has it already.
        let next = Server(version: "two")
        let again = CatalogueStore(downloads: dir, fetch: { try await next.answer($0) })
        await again.refresh()
        #expect(next.asked == ["version.json"])
    }
}
