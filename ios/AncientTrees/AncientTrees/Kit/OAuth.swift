// Signing in with Google, without Google's SDK.
//
// Hidde said to build it on 2026-08-20, which is the yes hard rule 5 needs: an
// identity provider is a third party in the product. What that rule is actually
// protecting against is a dependency that can break the app while nobody is
// looking, and this deliberately avoids one. There is no GoogleSignIn package
// here. ASWebAuthenticationSession ships with iOS, opens Google's own page in a
// system sheet the app cannot read, and hands back the callback URL. If Google
// changed everything tomorrow, the worst case is a button that says it did not
// work.
//
// It also means the app never sees a password and never sees a Google session,
// which is the whole point of doing it this way rather than in a WebView.
//
// The callback scheme does NOT need registering in Info.plist, which is the
// usual reason people reach for the SDK. ASWebAuthenticationSession intercepts
// its own callbackURLScheme in process. What it DOES need is Supabase's redirect
// allow-list to contain ancienttrees://auth-callback, which is Hidde's, and
// until it is there Supabase quietly redirects to the website instead. So a
// missing token is reported as "did not work" rather than as a mystery.

import Foundation
import AuthenticationServices

@MainActor
public enum OAuth {
    public static let callbackScheme = "ancienttrees"
    /// How the sheet ended. A cancel and a failure looked the same until
    /// 2026-12-27, so nobody could say why 39 of 85 people in a week did not
    /// come back from Google, and a failure said nothing to them either.
    enum Outcome: Equatable {
        case back([String: String])
        case closed
        case failed
    }

    /// STARTS ON OUR OWN SITE (2026-12-27). iOS asks first and names the host
    /// the page starts at: from Supabase's address it asked to sign in with
    /// "caimvxiyrtifilimlkqw.supabase.co", from ours with "ancienttrees.app".
    /// The page (site/src/pages/auth/google.astro) goes straight on to
    /// Supabase's authorize with Google's account chooser (Hidde, 2026-11-24:
    /// "i cant switch account and i dont know the account it suggests") and
    /// the callback above.
    nonisolated static let googleStart = URL(string: "https://ancienttrees.app/auth/google")!

    /// Runs the sheet; `back` carries the fragment Supabase puts on the callback.
    static func google() async -> Outcome {
        let anchor = PresentationAnchor()
        return await withCheckedContinuation { (c: CheckedContinuation<Outcome, Never>) in
            let session = ASWebAuthenticationSession(url: googleStart,
                                                     callbackURLScheme: callbackScheme) { callbackURL, error in
                c.resume(returning: outcome(callbackURL, error))
            }
            session.presentationContextProvider = anchor
            // The person may already be signed into Google in Safari, and using
            // that is the entire speed advantage over typing an address.
            session.prefersEphemeralWebBrowserSession = false
            // Asked before start(), not after: the handler may also be called
            // when start() refuses, and an answer is given once.
            guard session.canStart else { c.resume(returning: .failed); return }
            session.start()
        }
    }

    /// The rule on its own, for SignInRuleTests.
    nonisolated static func outcome(_ url: URL?, _ error: Error?) -> Outcome {
        if let url { return .back(fragment(of: url)) }
        return (error as? ASWebAuthenticationSessionError)?.code == .canceledLogin ? .closed : .failed
    }

    /// Supabase returns its tokens in the URL fragment, the same shape the
    /// website's magic link uses.
    nonisolated static func fragment(of url: URL) -> [String: String] {
        var out: [String: String] = [:]
        let raw = (url.fragment ?? "").isEmpty ? (url.query ?? "") : (url.fragment ?? "")
        for pair in raw.split(separator: "&") {
            let kv = pair.split(separator: "=", maxSplits: 1)
            guard kv.count == 2 else { continue }
            out[String(kv[0])] = String(kv[1]).removingPercentEncoding ?? String(kv[1])
        }
        return out
    }

    /// ASWebAuthenticationSession needs a window to hang the sheet on.
    final class PresentationAnchor: NSObject, ASWebAuthenticationPresentationContextProviding {
        nonisolated deinit {}  // no MainActor hop on the way out: SheetDragClock in BottomSheet.swift says why
        func presentationAnchor(for session: ASWebAuthenticationSession) -> ASPresentationAnchor {
            let scene = UIApplication.shared.connectedScenes
                .compactMap { $0 as? UIWindowScene }
                .first { $0.activationState == .foregroundActive }
            return scene?.keyWindow ?? ASPresentationAnchor()
        }
    }
}
