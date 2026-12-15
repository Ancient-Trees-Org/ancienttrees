// A visitor's note, and "Translate" under it when it is in another language.
//
// THE CONVENTION (Hidde, 2026-12-15, on an Italian note: "bieden we een optie
// om te vertalen voor de gebruiker", "bouw in apps"): Google Maps and Airbnb
// put a translate link under a review in another language, and "Show original"
// once it is translated (CONVENTIONS.md "A Translate link on content"). The
// note stays as written until somebody asks, because it is a person's own
// words; our story above it arrives translated by itself.
//
// Both languages are found on the phone and Apple's model translates on the
// phone (ContentTranslation.swift): nothing about the reader is sent, nothing
// is kept. An English app translates too, since a note can be in any language.

import NaturalLanguage
import SwiftUI
import Translation

struct NoteWords: View {
    let text: String
    let mine: Bool

    private enum Step { case off, offer, working, done }
    @State private var step: Step = .off
    @State private var translated = ""
    @State private var original = false
    @State private var config: TranslationSession.Configuration?

    var body: some View {
        VStack(alignment: .leading, spacing: 6) {
            Text(step == .done && !original ? translated : text)
                .font(.system(size: 16))
                .lineSpacing(3)
                .foregroundStyle(Brand.ink)
                .fixedSize(horizontal: false, vertical: true)
            line
        }
        .task(id: text) { await look() }
        .translationTask(config) { session in
            do {
                translated = try await session.translate(text).targetText
                original = false
                step = .done
            } catch {
                // A declined download or no network: as written, and the link back.
                step = .offer
            }
        }
    }

    @ViewBuilder private var line: some View {
        switch step {
        case .off:
            EmptyView()
        case .offer:
            Button(action: ask) {
                Label("Translate", systemImage: "translate")
                    .font(.footnote.weight(.semibold))
                    .foregroundStyle(Brand.moss)
                    .frame(minHeight: 44)
                    .contentShape(Rectangle())
            }
            .buttonStyle(.plain)
            .padding(.vertical, -10)
            .accessibilityIdentifier("note-translate")
        case .working:
            Label("Translating", systemImage: "translate")
                .font(.footnote)
                .foregroundStyle(Brand.inkSoft)
                .frame(minHeight: 44)
                .padding(.vertical, -10)
        case .done:
            HStack(spacing: 6) {
                Image(systemName: "translate")
                Text("Translated by your phone")
                Text(verbatim: "·")
                Button { original.toggle() } label: {
                    Text(original ? "Show translation" : "Show original")
                        .fontWeight(.semibold)
                        .foregroundStyle(Brand.moss)
                        .frame(minHeight: 44)
                        .contentShape(Rectangle())
                }
                .buttonStyle(.plain)
                .accessibilityIdentifier("note-translate-toggle")
            }
            .font(.footnote)
            .foregroundStyle(Brand.inkSoft)
            .padding(.vertical, -10)
        }
    }

    /// The app's own language, English included.
    static var target: Locale.Language {
        Locale.Language(identifier: Bundle.main.preferredLocalizations.first ?? "en")
    }

    /// The language a note is written in, or nil when the phone is not sure:
    /// three words can be anything, and a wrong link is worse than none.
    nonisolated static func language(of text: String) -> NLLanguage? {
        guard text.count >= 12 else { return nil }
        let r = NLLanguageRecognizer()
        r.processString(text)
        guard let best = r.languageHypotheses(withMaximum: 1).first, best.value >= 0.8 else { return nil }
        return best.key
    }

    private func look() async {
        step = .off
        translated = ""
        original = false
        guard !mine, let from = Self.language(of: text) else { return }
        let source = Locale.Language(identifier: from.rawValue)
        guard source.languageCode != Self.target.languageCode else { return }
        if ContentTranslation.fake { step = .offer; return }
        if await LanguageAvailability().status(from: source, to: Self.target) != .unsupported { step = .offer }
    }

    private func ask() {
        if ContentTranslation.fake { translated = text; step = .done; return }
        guard let from = Self.language(of: text) else { return }
        step = .working
        if config == nil {
            config = .init(source: Locale.Language(identifier: from.rawValue), target: Self.target)
        } else {
            config?.invalidate()
        }
    }
}
