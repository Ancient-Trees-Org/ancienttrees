// MAIL CONSENT, on the account (Hidde, 2026-12-08, "Ja, bouw het").
//
// Two choices: the weekly tree mail (his newsletter for later) and product
// updates. Both start off. The unticked box on the email sign-up step turns both
// on; the Email group in Settings turns each on or off (komoot's two switches).
// Design with a source for every part: drafts/design-2026-12-08-mail-consent/.
//
// Kept on the server only (hard rule 11), table mail_consent and its log in
// supabase/mail-consent.sql, with the moment, the place and the exact words.
//
// THE TICK IS MADE BEFORE THERE IS AN ACCOUNT. Two routes, as on the website:
// the sign-in request carries it as data, which a NEW account keeps and the
// database records at creation; and this object holds it in memory (`pending`)
// until Account stores a session, which covers an EXISTING account. Nothing is
// written to the device.
import Foundation
import Observation

@MainActor @Observable
public final class MailConsent {
    public static let shared = MailConsent()

    /// Nil until the server answered: the Settings group shows only then, so a
    /// database without the table costs the group and nothing else.
    public private(set) var weekly: Bool?
    public private(set) var product: Bool?

    /// A tick on the sign-up step, waiting for the session (memory only).
    public var pending: (where: String, words: String)?

    /// The words beside the switch, stored with the yes.
    /// weekly_mail.py reads the person's language from them (LANG_MARKS), so a
    /// new wording keeps each language's mark.
    public static var boxWords: String { String(localized: "Get our weekly tree mail and product updates") }

    /// What the sign-in request carries when the box is ticked.
    public static func signupData(words: String) -> [String: String] {
        ["mail_yes": "ios-signup", "mail_words": words]
    }

    public func forget() { weekly = nil; product = nil }

    public func load(_ account: Account) async {
        // -signed-in -mailbox draws the group as a database with the table
        // would, for the sweep's look, without a real account.
        let args = ProcessInfo.processInfo.arguments
        if args.contains("-mailbox"), args.contains("-signed-in") {
            if weekly == nil { weekly = false; product = false }
            return
        }
        guard let token = await account.freshToken(), let uid = account.session?.userId else { forget(); return }
        let path = "/rest/v1/mail_consent?select=weekly,product&user_id=eq.\(uid)"
        let r = Supa.request(path, method: "GET", token: token)
        guard let (data, resp) = try? await Net.data(for: r),
              let http = resp as? HTTPURLResponse, (200..<300).contains(http.statusCode),
              let rows = try? JSONSerialization.jsonObject(with: data) as? [[String: Any]] else { return }
        weekly = (rows.first?["weekly"] as? Bool) ?? false
        product = (rows.first?["product"] as? Bool) ?? false
    }

    /// One switch in Settings, or both from the sign-up box. Shown at once,
    /// put back if the server refuses.
    public func set(weekly w: Bool? = nil, product p: Bool? = nil,
                    where place: String, words: String, account: Account) async {
        let before = (weekly, product)
        if let w { weekly = w }
        if let p { product = p }
        guard let token = await account.freshToken() else { (weekly, product) = before; return }
        var body: [String: Any] = ["p_where": place, "p_words": words]
        if let w { body["p_weekly"] = w }
        if let p { body["p_product"] = p }
        let r = Supa.request("/rest/v1/rpc/set_mail_consent", token: token, body: body)
        guard let (_, resp) = try? await Net.data(for: r),
              let http = resp as? HTTPURLResponse, (200..<300).contains(http.statusCode) else {
            (weekly, product) = before
            return
        }
    }

    /// Called once a session is stored: the tick an existing account made.
    public func recordPending(_ account: Account) async {
        guard let p = pending else { return }
        pending = nil
        await set(weekly: true, product: true, where: p.where, words: p.words, account: account)
    }
}
