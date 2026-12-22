// Settings > Notifications: what we may send you, on the phone and by mail, on
// one page (Hidde, 2026-12-17). Four switches at most, one card, no explanations
// (Hidde, 2026-12-22: a switch per kind, as every app we read has it, is "heel rommelig";
// CONVENTIONS.md "How many switches, and what goes together").
//
// Reference: komoot (Settings > Notifications holds its mails too), Strava and
// Airbnb (push and email under one Notifications) (CONVENTIONS.md "Asking for notifications, and which ones to send").
// Built like PrivacySettings.swift, its neighbour in Settings. Hidde,
// 2026-12-04, on the names: "first find is niet duidelijk voor mensen".
//
// Notifications off on the phone: one card on top with the way on, and the
// switches dimmed (CONVENTIONS.md "A permission somebody refused"). Never asked
// before: the same button raises Apple's question; after a no, how to turn them on in
// Settings (PermissionRecovery; Signal and Pocket Casts explain it too). The mail goes on either way, so
// its group is never dimmed. Everything lives on the account (Kit/Push.swift,
// Kit/MailConsent.swift), so a second phone follows.
import SwiftUI
import UIKit

struct NotificationSettingsView: View {
    @Environment(Account.self) private var account
    private var push: Push { Push.shared }
    private var mail: MailConsent { MailConsent.shared }
    @State private var refused: Permission?

    var body: some View {
        ScrollView {
            VStack(alignment: .leading, spacing: 18) {
                if Push.shared.open {
                    if !push.allowed { offCard }
                    phoneCard
                }
                emailCard
                Color.clear.frame(height: 24)
            }
            .padding(.horizontal, 16).padding(.top, 6)
        }
        .brandGround()
        .navigationTitle("Notifications")
        .navigationBarTitleDisplayMode(.inline)
        .sheet(item: $refused) { PermissionRecovery(permission: $0) }
        .task { await push.refresh(account); await mail.load(account) }
    }

    private var offCard: some View {
        VStack(alignment: .leading, spacing: 12) {
            Text("Notifications are off")
                .font(.brand(19, .bold, relativeTo: .headline)).foregroundStyle(Brand.ink)
            Text(push.promise)
                .font(.callout).foregroundStyle(Brand.inkSoft)
                .fixedSize(horizontal: false, vertical: true)
            Button(String(localized: "Turn on notifications")) {
                if push.status == .denied { refused = .notifications } else { Task { await push.allow() } }
            }
            .buttonStyle(SheetButtonStyle(kind: .primary))
            .accessibilityIdentifier("push-turn-on")
        }
        .padding(16)
        .frame(maxWidth: .infinity, alignment: .leading)
        .brandCard()
    }

    private var phoneCard: some View {
        VStack(spacing: 0) {
            ForEach(push.topics) { topic in
                if topic != push.topics.first { Divider().padding(.leading, 48) }
                row(topic.title, topic.symbol, on: push.isOn(topic), id: "push-\(topic.rawValue)") { v in
                    Task { await push.set(topic, v) }
                }
            }
        }
        .brandCard()
        .disabled(!push.allowed || push.on == nil)
        .opacity(push.allowed ? 1 : 0.5)
    }

    /// EMAIL, two switches (Hidde, 2026-12-08, "Ja, bouw het"). Both start off; the
    /// box at sign-up turns both on (MailConsent.swift). Only once the server
    /// answered, so a database without the table costs the group and nothing else.
    @ViewBuilder private var emailCard: some View {
        if let weekly = mail.weekly, let product = mail.product {
            VStack(alignment: .leading, spacing: 8) {
                Text("Email").font(.eyebrow).textCase(.uppercase)
                    .foregroundStyle(Brand.inkSoft).tracking(0.8)
                VStack(spacing: 0) {
                    row(String(localized: "Weekly tree mail"), "envelope", on: weekly, id: "profile-mail-weekly") { on in
                        Task { await mail.set(weekly: on, where: "ios-settings", words: String(localized: "Weekly tree mail"), account: account) }
                    }
                    Divider().padding(.leading, 48)
                    row(String(localized: "Product updates"), "megaphone", on: product, id: "profile-mail-product") { on in
                        Task { await mail.set(product: on, where: "ios-settings", words: String(localized: "Product updates"), account: account) }
                    }
                }
                .brandCard()
            }
        }
    }

    private func row(_ title: String, _ symbol: String, on: Bool, id: String,
                     change: @escaping (Bool) -> Void) -> some View {
        Toggle(isOn: Binding(get: { on }, set: change)) {
            HStack(spacing: 12) {
                Image(systemName: symbol).frame(width: 20).foregroundStyle(Brand.moss)
                Text(title).font(.callout).foregroundStyle(Brand.ink)
            }
        }
        .tint(Brand.moss)
        .padding(.horizontal, 16).frame(minHeight: 48)
        .accessibilityIdentifier(id)
    }
}
