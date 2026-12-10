import Foundation

/// THE WALKS IN EVERY LANGUAGE (Hidde, 2026-12-10: "Zetten we hem dan ook gelijk in
/// alle talen? Want daar zaten de meeste crashes"; build 50 crashed in the Feed in
/// French and Japanese). The release check runs a walk once per language with
/// TEST_RUNNER_AT_LANG=<code>, which reaches the test as AT_LANG; the app then starts
/// in that language as the phone's own setting would start it. No AT_LANG: the
/// simulator's language, as before.
enum WalkLanguage {
    static var args: [String] {
        guard let code = ProcessInfo.processInfo.environment["AT_LANG"], !code.isEmpty else { return [] }
        return ["-AppleLanguages", "(\(code))", "-AppleLocale", code]
    }
}
