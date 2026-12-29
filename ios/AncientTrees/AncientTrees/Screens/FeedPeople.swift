// PEOPLE YOU MAY KNOW, in the Feed (Hidde, 2026-11-26: the feed is there to
// get people following each other, "het hartjes geven, het volgen van
// mensen"; his Polarsteps screenshots, Activity's "Mensen die je misschien
// kent").
//
// Convention: Polarsteps' Activity row, as on his screenshot, which is also
// Instagram's "Suggested for you" in the feed: a row of cards that scrolls
// sideways, each a big round face, the name, one line why, a filled Follow
// button and an X top right that takes the card away; "See all" goes to the
// full list (our Find people). Signed in only: names and the follow graph are
// (CLAUDE.md, Privacy and accounts). Who comes from what Find people already
// suggests (Kit/SuggestedPeople.swift); a card taken away is gone for this
// opening only, nothing kept on the device (hard rule 11).
import SwiftUI

struct FeedPeopleRow: View {
    @Environment(Account.self) private var account
    @Environment(Profiles.self) private var profiles
    @Environment(Navigator.self) private var navigator
    @Environment(Moderation.self) private var moderation

    /// Whom you follow already, so nobody you follow is suggested.
    let following: Set<String>

    @State private var people: [SuggestedPerson] = []
    @State private var gone: Set<String> = []
    @State private var followed: Set<String> = []
    @State private var loadedFor: String?
    /// The fetch has answered, with people or without.
    @State private var settled = false

    private static let cardWidth: CGFloat = 132

    var body: some View {
        // What was fetched ahead, from the first frame, so nothing pops in.
        let have = people.isEmpty
            ? (account.session.map { (Self.ahead[$0.userId] ?? []).filter { !moderation.hides($0.profile.user_id) } } ?? [])
            : people
        let shown = have.filter { !gone.contains($0.profile.user_id) }
        // A stack that is always there, so its task runs before it has
        // anybody to show (an empty Group never appears, and never loads).
        VStack(spacing: 0) {
            if !shown.isEmpty {
                // The Feed insets its rows by 16; this block runs edge to edge
                // as a whole, so the header's own 16 and the cards' 16 line
                // up with the rows above and below, and the cards scroll to
                // the screen's edge (Discover's shelves do the same).
                VStack(alignment: .leading, spacing: 12) {
                    ShelfHeader(title: String(localized: "People you may know"), seeAll: { navigator.push = .findPeople })
                    ScrollView(.horizontal, showsIndicators: false) {
                        HStack(spacing: 12) {
                            ForEach(shown, id: \.profile.user_id) { card($0) }
                        }
                        .padding(.horizontal, 16)
                    }
                }
                .padding(.horizontal, -16)
                .accessibilityElement(children: .contain)
                .accessibilityIdentifier("feed-people")
            } else if waiting {
                // ITS PLACE KEPT WHILE IT LOADS (Hidde, 2026-11-29: "sometimes my
                // position on the page suddenly changes ... the friend suggestion
                // component loading"). The row fetched when it scrolled into view
                // and grew from nothing to its full height, pushing the Feed
                // under the finger. Now it stands at its final size from the first
                // frame, its cards as pulsing blocks (LoadingBlock, Airbnb's way;
                // CONVENTIONS.md "A row that loads from the server").
                VStack(alignment: .leading, spacing: 12) {
                    ShelfHeader(title: String(localized: "People you may know"))
                    HStack(spacing: 12) {
                        ForEach(0..<3, id: \.self) { i in
                            card(DemoPeople.suggestions[0]).hidden()
                                .overlay { LoadingBlock(height: nil, corner: 20, index: i) }
                        }
                    }
                    .padding(.horizontal, 16)
                    .frame(maxWidth: .infinity, alignment: .leading)
                    .clipped()
                }
                .padding(.horizontal, -16)
                .accessibilityHidden(true)
                .accessibilityIdentifier("feed-people-loading")
            }
        }
        .task(id: account.session?.userId) { await load() }
    }

    /// Signed in, nothing to show yet and nothing fetched: keep the row's place.
    private var waiting: Bool {
        guard let me = account.session?.userId else { return false }
        return !settled && Self.ahead[me] == nil
    }

    private func card(_ s: SuggestedPerson) -> some View {
        let p = s.profile
        let on = followed.contains(p.user_id)
        return VStack(spacing: 6) {
            Button { navigator.push = .person(p.user_id) } label: {
                VStack(spacing: 8) {
                    face(p).frame(width: 60, height: 60)
                    VStack(spacing: 3) {
                        Text(p.display_name)
                            .font(.system(size: 14, weight: .semibold))
                            .foregroundStyle(Brand.ink)
                            .lineLimit(1)
                        Text(s.reason)
                            .font(.system(size: 12))
                            .foregroundStyle(Brand.inkSoft)
                            .multilineTextAlignment(.center)
                            .lineLimit(2, reservesSpace: true)
                    }
                }
                .contentShape(.rect)
            }
            .buttonStyle(.plain)
            .accessibilityIdentifier("feed-person")
            Button { Task { await toggle(p.user_id) } } label: {
                Text(on ? "Following" : "Follow")
                    .font(.system(size: 14, weight: .semibold))
                    .foregroundStyle(on ? Brand.ink : .white)
                    .padding(.horizontal, 18).frame(height: 32)
                    .background(on ? Color.clear : Brand.ink, in: .capsule)
                    .overlay { if on { Capsule().strokeBorder(Brand.hairline, lineWidth: 1) } }
                    .frame(minHeight: 44)
                    .contentShape(.rect)
            }
            .buttonStyle(.plain)
            .accessibilityIdentifier("feed-person-follow")
        }
        .padding(.horizontal, 10).padding(.top, 14).padding(.bottom, 6)
        .frame(width: Self.cardWidth)
        .background(Brand.surfaceMuted, in: .rect(cornerRadius: 20, style: .continuous))
        .overlay(alignment: .topTrailing) {
            Button {
                withAnimation(.snappy(duration: 0.2)) { _ = gone.insert(p.user_id) }
            } label: {
                Image(systemName: "xmark")
                    .font(.system(size: 10, weight: .bold))
                    .foregroundStyle(.white)
                    .frame(width: 20, height: 20)
                    .background(Brand.ink, in: .circle)
                    .frame(width: 44, height: 44)
                    .contentShape(.rect)
            }
            .buttonStyle(.plain)
            .accessibilityLabel("Not now, \(p.display_name)")
            .accessibilityIdentifier("feed-person-dismiss")
        }
    }

    private func face(_ p: Profiles.Profile) -> some View {
        ZStack {
            Circle().fill(Brand.moss.opacity(0.12))
            if let url = p.avatar_url, let u = URL(string: url) {
                TreePhoto(url: u) { Color.clear }.clipShape(.circle)
            } else if let first = p.display_name.first {
                Text(String(first).uppercased())
                    .font(.brand(24, .black, relativeTo: .title))
                    .foregroundStyle(Brand.moss)
            }
        }
    }

    /// Suggestions fetched ahead, by account, so the row is complete the
    /// moment it scrolls into view instead of popping in after it arrives
    /// (Hidde, 2026-11-27: "hij laadt wat later en komt later in"). The Feed
    /// fills it as it loads its first page (`warm`).
    @MainActor static var ahead: [String: [SuggestedPerson]] = [:]

    @MainActor
    static func warm(me: String, following: Set<String>, profiles: Profiles, token: String?) async {
        if ahead[me] != nil { return }
        if DemoPeople.on { ahead[me] = DemoPeople.suggestions; return }
        // SKIP STAYS EMPTY (2026-12-14, "doet het heel vaak niet"): the server
        // leaves out whom you follow itself, and since 2026-12-08 it answers
        // nothing once `skip` holds 30 (the anti-scrape cap for Find people's
        // pages), so sending the follow list emptied the row for anybody who
        // follows 30 people. `skip` is only for rows already on screen.
        guard let rows = await profiles.morePhotographers(skip: [], n: 12, token: token) else { return }
        let fresh = SuggestedPeople.more(rows, after: [], me: me, blocked: { _ in false })
            .filter { !following.contains($0.profile.user_id.lowercased()) }
        // An empty answer is not kept, so the next opening asks again.
        if !fresh.isEmpty { ahead[me] = fresh }
    }

    private func load() async {
        guard let me = account.session?.userId else { people = []; return }
        // Not again on Back: the row would change under the reader.
        if loadedFor == me, !people.isEmpty { settled = true; return }
        loadedFor = me
        await Self.warm(me: me, following: following, profiles: profiles, token: await account.freshToken())
        people = (Self.ahead[me] ?? []).filter { !moderation.hides($0.profile.user_id) }
        settled = true
    }

    private func toggle(_ id: String) async {
        // The demo people exist on no server, and the stand-in session has no token.
        if DemoPeople.on {
            if followed.contains(id) { followed.remove(id) } else { followed.insert(id) }
            return
        }
        guard let me = account.session?.userId, let t = await account.freshToken() else { return }
        if followed.contains(id) {
            if await profiles.unfollow(id, me: me, token: t) { followed.remove(id) }
        } else {
            let ok = await profiles.follow(id, me: me, token: t)
            if ok { followed.insert(id) }
        }
    }
}
