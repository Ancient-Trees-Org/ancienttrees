// The app frozen while somebody looks at it: how long, and where.
//
// WHY (Hidde, 2026-12-15: "kunnen we nog meer doen om achter de vastlopers te
// komen"). The Feed could lay itself out for ever on iOS 26, and not one number
// said so: MetricKit reported three hangs in thirty days, only from phones that
// share analytics, and ExitWatch counts a frozen app somebody swiped away as any
// other bad exit, with no word on what it was.
//
// THE CONVENTION, Sentry's and Bugsnag's app hangs and Android's own HangWatch.kt:
// while the app is on screen a second thread asks the main one for a sign of life,
// and no answer for two seconds is a hang. The main thread's stack is read at that
// moment. The event is the Android one, `app_hang`:
//   how=passed  it came back; sent then, at most five per run
//   how=ended   it never did (swiped away, or ended by iOS); sent at the next launch
// `trace` is the short version, `stack` every frame as image+offset, and `uuid` and
// `os_build` say which symbols read them (scripts/app_crashes.py --hangs).
//
// Nothing about the person. And NO STORE OF ITS OWN (hard rule 11): the hang is
// written into ExitWatch's value, which already says the app is on screen.
//
// Nonisolated throughout: it has to run exactly when the main actor cannot.

import Foundation
import Darwin
import MachO

nonisolated enum HangWatch {
    static let hangSeconds = 2
    /// A phone that keeps freezing has said so; the rest is the same news.
    private static let most = 5

    /// One freeze, as it is sent and as it waits in ExitWatch's value.
    struct Hang: Equatable {
        var secs: Int
        var tab: String
        var stack: String
        var uuid: String

        var fields: [String: String] {
            ["secs": String(secs), "tab": tab, "stack": stack, "uuid": uuid,
             "trace": HangWatch.trace(stack), "os_build": HangWatch.osBuild]
        }
    }

    private static let lock = NSLock()
    nonisolated(unsafe) private static var onScreen = false
    nonisolated(unsafe) private static var started = false
    nonisolated(unsafe) private static var sent = 0
    nonisolated(unsafe) private static var tab = "Map"

    private static func locked<T>(_ body: () -> T) -> T {
        lock.lock(); defer { lock.unlock() }
        return body()
    }

    /// From the main thread, when the app comes to the front.
    @MainActor static func resume() {
        let main = pthread_mach_thread_np(pthread_self())
        let first = locked { () -> Bool in
            onScreen = true
            defer { started = true }
            return !started
        }
        guard first else { return }
        let t = Thread { watch(main) }
        t.name = "hang-watch"
        t.qualityOfService = .utility
        t.start()
    }

    /// When it leaves the screen. Off screen nothing is asked of the main thread.
    static func pause() { locked { onScreen = false } }

    private static func watch(_ main: thread_t) {
        while true {
            Thread.sleep(forTimeInterval: 1)
            guard locked({ onScreen }) else { continue }
            let answered = DispatchSemaphore(value: 0)
            DispatchQueue.main.async {
                let now = Measure.tab
                locked { tab = now }
                answered.signal()
            }
            if answered.wait(timeout: .now() + .seconds(hangSeconds)) == .success { continue }
            // Left the screen meanwhile: nobody was looking.
            guard locked({ onScreen }) else { answered.wait(); continue }
            let (stack, uuid) = describe(sample(main))
            var hang = Hang(secs: hangSeconds, tab: locked { tab }, stack: stack, uuid: uuid)
            ExitWatch.hanging(hang.fields)
            // Counted in turns of one second, never by the clock: a process iOS
            // suspended half way would come back with an hour of "hang".
            while answered.wait(timeout: .now() + .seconds(1)) == .timedOut {
                hang.secs += 1
                ExitWatch.hanging(hang.fields)
            }
            ExitWatch.hanging(nil)
            let passed = hang.fields.merging(["how": "passed"]) { a, _ in a }
            let tell = locked { () -> Bool in sent += 1; return sent <= most }
            if tell { DispatchQueue.main.async { Measure.event("app_hang", passed) } }
        }
    }

    // MARK: - the main thread's stack

    private static let depth = 128

    /// The main thread's return addresses, nearest first. The thread is held
    /// still for the few microseconds this takes, and NOTHING in between may
    /// allocate or take a lock: the held thread could be the one holding it.
    static func sample(_ thread: thread_t) -> [UInt] {
        #if arch(arm64)
        let out = UnsafeMutablePointer<UInt>.allocate(capacity: depth)
        let state = UnsafeMutablePointer<UInt64>.allocate(capacity: 40)
        let pair = UnsafeMutablePointer<UInt>.allocate(capacity: 2)
        state.initialize(repeating: 0, count: 40)
        pair.initialize(repeating: 0, count: 2)
        defer { out.deallocate(); state.deallocate(); pair.deallocate() }
        let words = UnsafeMutableRawPointer(state).assumingMemoryBound(to: natural_t.self)
        let target = vm_address_t(UInt(bitPattern: pair))
        let task = mach_task_self_
        var count = mach_msg_type_number_t(68)      // ARM_THREAD_STATE64_COUNT
        var read = vm_size_t(0)
        var n = 0
        guard thread_suspend(thread) == KERN_SUCCESS else { return [] }
        if thread_get_state(thread, thread_state_flavor_t(6), words, &count) == KERN_SUCCESS {   // ARM_THREAD_STATE64
            out[0] = UInt(state[32]); out[1] = UInt(state[30]); n = 2     // pc, lr
            var fp = UInt(state[29]) & 0x0FFF_FFFF_FFFF_FFFF
            while n < depth, fp != 0, fp & 7 == 0,
                  vm_read_overwrite(task, vm_address_t(fp), 16, target, &read) == KERN_SUCCESS {
                if pair[1] == 0 { break }
                out[n] = pair[1]; n += 1
                let up = pair[0] & 0x0FFF_FFFF_FFFF_FFFF   // Swift marks an async frame in bit 60
                if up <= fp { break }                      // the stack only goes up
                fp = up
            }
        }
        thread_resume(thread)
        // A signed return address carries its signature in the top bits.
        #if targetEnvironment(simulator)
        let mask: UInt = 0x7FFF_FFFF_FFFF
        #else
        let mask: UInt = 0x7F_FFFF_FFFF
        #endif
        var frames = (0..<n).map { out[$0] & mask }
        // The link register repeats the first frame unless the top one is a leaf.
        if frames.count > 2, frames[1] == frames[2] { frames.remove(at: 1) }
        return frames
        #else
        return []
        #endif
    }

    /// "image+0x12ab;image+0x34cd" and the uuid of our own code among them.
    static func describe(_ frames: [UInt]) -> (stack: String, uuid: String) {
        var uuid = ""
        let parts = frames.compactMap { a -> String? in
            var info = Dl_info()
            guard let p = UnsafeRawPointer(bitPattern: a), dladdr(p, &info) != 0,
                  let base = info.dli_fbase, let path = info.dli_fname else { return nil }
            let image = String(cString: path).split(separator: "/").last.map(String.init) ?? "?"
            if uuid.isEmpty, ours(image) { uuid = imageUUID(base) ?? "" }
            return image + "+0x" + String(a - UInt(bitPattern: base), radix: 16)
        }
        return (parts.joined(separator: ";"), uuid)
    }

    /// The release binary, or the dylib Xcode splits a debug build into.
    static func ours(_ image: some StringProtocol) -> Bool {
        image == "AncientTrees" || image == "AncientTrees.debug.dylib"
    }

    /// The top two frames and the five of ours nearest to them, HangWatch.kt's
    /// shape, so the same freeze on two phones reads the same.
    static func trace(_ stack: String) -> String {
        let all = stack.split(separator: ";")
        var picked: [Substring] = []
        for f in all.prefix(2) + all.filter({ ours($0.split(separator: "+").first ?? "") }).prefix(5)
        where !picked.contains(f) { picked.append(f) }
        return "hang @ " + picked.joined(separator: " | ")
    }

    private static func imageUUID(_ base: UnsafeMutableRawPointer) -> String? {
        let header = base.assumingMemoryBound(to: mach_header_64.self).pointee
        guard header.magic == MH_MAGIC_64 else { return nil }
        var at = UnsafeRawPointer(base) + MemoryLayout<mach_header_64>.size
        for _ in 0..<header.ncmds {
            let c = at.loadUnaligned(as: load_command.self)
            if c.cmd == UInt32(LC_UUID) {
                return UUID(uuid: at.loadUnaligned(as: uuid_command.self).uuid).uuidString
            }
            at += Int(c.cmdsize)
        }
        return nil
    }

    /// "24B156": which symbols the system's own frames are read with.
    private static let osBuild: String = {
        var n = 0
        sysctlbyname("kern.osversion", nil, &n, nil, 0)
        guard n > 1 else { return "?" }
        var b = [CChar](repeating: 0, count: n)
        sysctlbyname("kern.osversion", &b, &n, nil, 0)
        return String(cString: b)
    }()
}

#if DEBUG
/// THE PROOF FREEZE, CrashProbe's twin (RELEASE_CHECKLIST.md "Every build"):
/// `-freeze-now=6` holds the main thread for six seconds, three seconds after
/// launch. Debug builds only, never in a store build.
enum FreezeProbe {
    static func fireIfAsked() {
        guard let a = ProcessInfo.processInfo.arguments.first(where: { $0.hasPrefix("-freeze-now=") }),
              let secs = Double(a.dropFirst(12)) else { return }
        DispatchQueue.main.asyncAfter(deadline: .now() + 3) { hold(secs) }
    }

    @inline(never) static func hold(_ secs: Double) {
        let until = Date().addingTimeInterval(secs)
        while Date() < until { usleep(1000) }
    }
}
#endif
