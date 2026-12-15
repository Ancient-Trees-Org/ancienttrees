// The freeze meter (Kit/HangWatch.swift). What only a real freeze proves, the
// event itself, is `-freeze-now` in RELEASE_CHECKLIST.md "Every build".

import Testing
import Foundation
import Darwin
@testable import AncientTrees

@MainActor
struct HangWatchTests {
    @Test func theStackOfAHeldMainThreadNamesWhoHoldsIt() {
        let main = pthread_mach_thread_np(pthread_self())
        nonisolated(unsafe) var got: (stack: String, uuid: String) = ("", "")
        let done = DispatchSemaphore(value: 0)
        Thread.detachNewThread {
            Thread.sleep(forTimeInterval: 0.3)
            got = HangWatch.describe(HangWatch.sample(main))
            done.signal()
        }
        FreezeProbe.hold(0.8)
        #expect(done.wait(timeout: .now() + 5) == .success)
        let frames = got.stack.split(separator: ";")
        #expect(frames.count > 5)
        #expect(frames.contains { HangWatch.ours($0.split(separator: "+")[0]) })
        #expect(UUID(uuidString: got.uuid) != nil)
    }

    /// The main thread is stopped for each look. If the look itself waited on
    /// anything that thread holds (memory, a lock), the meter would freeze the
    /// app it watches: so five hundred looks at one that allocates without end.
    @Test func lookingNeverStopsABusyMainThread() {
        let main = pthread_mach_thread_np(pthread_self())
        nonisolated(unsafe) var looks = 0
        nonisolated(unsafe) var finished = false
        Thread.detachNewThread {
            for _ in 0..<500 { if !HangWatch.sample(main).isEmpty { looks += 1 } }
            finished = true
        }
        let until = Date().addingTimeInterval(20)
        var kept: [String] = []
        while !finished, Date() < until { kept = (0..<200).map { "tree \($0)" + kept.count.description } }
        #expect(finished)
        #expect(looks == 500)
    }

    @Test func theShortTraceIsTheTopTwoAndOurs() {
        let stack = "libsystem_kernel.dylib+0x1;SwiftUICore+0x2;SwiftUI+0x3;AncientTrees+0x4;UIKitCore+0x5;AncientTrees+0x6"
        #expect(HangWatch.trace(stack) == "hang @ libsystem_kernel.dylib+0x1 | SwiftUICore+0x2 | AncientTrees+0x4 | AncientTrees+0x6")
    }
}
