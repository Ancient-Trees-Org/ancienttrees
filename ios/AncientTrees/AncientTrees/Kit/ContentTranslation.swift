// A tree's own words in the reader's language, translated on the phone.
//
// THE CONVENTION (Hidde, 2026-12-04: "ik denk dat we beter conventies kunnen
// volgen toch?", then "Ja, bouw het"; CONVENTIONS.md "Translating an APP"):
// Google Maps and Airbnb show a review or listing already translated into
// the app's language, with a line saying so and "Show original" beside it.
// The stories are written in English; a reader whose app runs in Dutch,
// German or Japanese gets them in that language without asking.
//
// ON THE PHONE, NOTHING SENT ANYWHERE: Apple's Translation framework runs the
// model on the device. Nothing about the reader leaves it and nothing is kept:
// the translation lives in memory for as long as the page is open (hard
// rule 11).
//
// ONLY WHEN THE LANGUAGE IS ALREADY ON THE PHONE does it happen by itself.
// When it is not, Apple asks to download it, and a sheet on opening a tree is
// a surprise nobody asked for; so the page offers "Translate" instead and the
// download question comes from that tap. An English app, or a language the
// phone cannot translate, shows the story as written and no line at all.
//
// -fake-translate stands in for the model in the Simulator, which has none:
// the text stays as written and the line shows, so the sweep can see it.

import Foundation
import NaturalLanguage
import Observation
import Translation

@MainActor @Observable
final class ContentTranslation {
    nonisolated deinit {}  // no MainActor hop on the way out: SheetDragClock in BottomSheet.swift says why
    enum State: Equatable {
        /// English app, unsupported language, or nothing to translate.
        case off
        /// The language can be translated but is not on the phone yet.
        case offer
        case working
        case done
        case failed
    }

    private(set) var state: State = .off
    /// Handed to .translationTask; setting it starts a session.
    var config: TranslationSession.Configuration?
    var showOriginal = false
    private var translated: [String: String] = [:]

    static let fake = ProcessInfo.processInfo.arguments.contains("-fake-translate")

    /// The app's own language, when it is not the stories' English.
    static var target: Locale.Language? {
        guard let code = Bundle.main.preferredLocalizations.first,
              !code.hasPrefix("en") else { return nil }
        return Locale.Language(identifier: code)
    }

    static let source = Locale.Language(identifier: "en")

    /// Whether a line on the page is drawn translated right now.
    var showing: Bool { state == .done && !showOriginal }

    /// The text to draw: its translation when there is one and the reader has
    /// not asked for the original.
    func shown(_ text: String) -> String {
        guard showing, let t = translated[text] else { return text }
        return t
    }

    /// Words already in the reader's language are left as written. The
    /// translator is told every text is English, and a Dutch reader's own tree
    /// ("De Poortwachters", a note in Dutch) came out of an English-to-Dutch
    /// pass mangled (2026-12-14, a Dutch Play review: "De vertalingen kunnen
    /// beter"). Apple's own recogniser, on the phone, nothing sent.
    static func alreadyIn(_ target: Locale.Language, _ text: String) -> Bool {
        guard let code = target.languageCode?.identifier else { return false }
        let r = NLLanguageRecognizer()
        r.processString(text)
        let p = r.languageHypotheses(withMaximum: 3)
        return (p[NLLanguage(rawValue: code)] ?? 0) >= 0.5
    }

    static func wanted(_ texts: [String]) -> [String] {
        let target = Self.target
        return texts.filter { text in
            guard !text.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty else { return false }
            guard let target else { return true }
            return !alreadyIn(target, text)
        }
    }

    func prepare(_ texts: [String]) async {
        let wanted = Self.wanted(texts)
        guard state == .off, !wanted.isEmpty, let target = Self.target else { return }
        if Self.fake {
            for t in wanted { translated[t] = t }
            state = .done
            return
        }
        switch await LanguageAvailability().status(from: Self.source, to: target) {
        case .installed: start(target)
        case .supported: state = .offer
        default: state = .off
        }
    }

    /// The reader's tap on "Translate": Apple asks to download the language.
    func requestDownload() {
        guard let target = Self.target else { return }
        start(target)
    }

    private func start(_ target: Locale.Language) {
        state = .working
        if config == nil {
            config = .init(source: Self.source, target: target)
        } else {
            config?.invalidate()
        }
    }

    func run(_ session: TranslationSession, _ texts: [String]) async {
        let wanted = Array(Set(Self.wanted(texts)))
        guard !wanted.isEmpty else { state = .off; return }
        let requests = wanted.enumerated().map {
            TranslationSession.Request(sourceText: $0.element, clientIdentifier: String($0.offset))
        }
        do {
            for r in try await session.translations(from: requests) {
                if let i = r.clientIdentifier.flatMap(Int.init), i < wanted.count {
                    translated[wanted[i]] = r.targetText
                }
            }
            state = translated.isEmpty ? .failed : .done
        } catch {
            // Declined download, no network for it, or the model refused: the
            // story stays as written, and the offer comes back for a retry.
            state = .offer
        }
    }
}
