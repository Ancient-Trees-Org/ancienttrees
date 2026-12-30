// Getting from one tab to another, which nothing could do until now.
//
// Hidde, 2026-08-20, on the map card that had just been put on the tree page:
// "het slaat natuurlijk nergens op om die kaart klein op de boom te zetten als
// de kaart ook boven te vinden is op de map tab - dat moet je doen op paginas
// waar de kaart niet is zodat je erheen navigeert."
//
// He is right, and the second half of that sentence is the sharper part. A small
// map on a page is not a second map, it is a WAY TO THE MAP. What was built was
// a 220 point interactive map you cannot really pan, sitting three inches from a
// tab that opens the real one, which is duplication rather than navigation.
//
// So the tree page keeps a picture of where the tree is, and the whole picture
// is a button that opens the Map tab with that tree already selected. That needs
// one tab to be able to talk to another, which this is: a single request, set by
// whoever wants to go somewhere and cleared by whoever answers it.

import Foundation
import UIKit
import Observation

/// Main-actor isolated, like every store the root holds. See Account.swift for
/// why: SwiftUI already reads these from the main actor, so the annotation
/// costs nothing at runtime and makes a background write a compiler error
/// instead of a data race nobody can reproduce.
@MainActor
@Observable
public final class Navigator {
    nonisolated deinit {}  // no MainActor hop on the way out: SheetDragClock in BottomSheet.swift says why
    /// A tab somebody wants to be on. Set by whoever offers the shortcut,
    /// cleared by the root.
    public var selectTab: Int?

    /// Somewhere to PUSH on whichever tab is showing. Set by anything that
    /// finds a destination (search, a shortcut), cleared by the root.
    public var push: Route?

    /// Discover's "See all" on Want to visit: open My trees on that lane.
    /// Set together with selectTab = 2, cleared by Collect when it switches.
    public var openWantToVisit = false

    /// A tree of your own was just saved: the root closes its page and goes to
    /// your trees, where SavedTreeSheet shows the card to share. `place` is the
    /// card's line under the name, which the page had already looked up.
    struct SavedTree: Equatable { let id: UUID; let place: String? }
    var savedTree: SavedTree?
    /// A tree just photographed, to fill in and save on Edit tree's own screen:
    /// the root opens it once the add sheet is down (AddTreeCover).
    var adding: UUID?
    /// That screen is up: the card to share waits for it to go.
    var addScreenUp = false

    /// THE MAP TAKES THE SCREEN (Hidde, 2026-11-08, Airbnb, build 42): the map
    /// tab's list is down to its count bar, so the root hides the tab bar
    /// until a tap or a swipe brings the list back. Set by MapTab only.
    public var mapTakesScreen = false
    /// A search is open over Map or Discover: the tab bar steps away, as it
    /// does under Google Maps' search (MapSearch.onClose).
    public var searchOpen = false
    /// A tree's page grown out of a pin's card stands over the map tab
    /// (TreeRise): the tab bar steps away, as on a pushed page.
    public var treePageOpen = false
    /// The same page, also while another page stands on top of it: only its going
    /// down ends it (Push.leftATree).
    public var treeRisen = false

    /// THE ONE-LINE CONFIRMATION at the bottom of the screen (Hidde,
    /// 2026-10-10: "when pressing the bookmark sign a confirmation ... this
    /// tree was added to want to visit list would be nice"). Airbnb's "Saved
    /// to ..." and Pinterest's, Material's acknowledgement: one line, non-modal,
    /// gone by itself, at most one action. The filled bookmark keeps the state.
    public struct Snack: Equatable {
        public let id = UUID()
        public let text: String
        /// Offer "View", which opens My trees on Want to visit.
        public let viewWantToVisit: Bool
        /// The glyph at its leading edge. News of every kind travels here
        /// rather than in an alert (the one-sheet rule, 2026-10-10).
        public let symbol: String
        /// What Undo puts back (2026-10-10): removing something you can get
        /// back is done at once and offers Undo, rather than asking first
        /// (Apple's alert guidance; Material's confirmation guidance).
        public enum Undo: Equatable { case recollect(String, Date), resave(String) }
        public let undo: Undo?
        /// Undo for something only the screen that removed it can put back
        /// (a deleted note: the note store lives on the tree page). Shown as
        /// the same Undo button (2026-11-30, build 46 round: deleting a note
        /// was the one removal with no way back).
        public let undoAction: (@MainActor () -> Void)?
        public init(text: String, viewWantToVisit: Bool = false, symbol: String = "bookmark.fill",
                    undo: Undo? = nil, undoAction: (@MainActor () -> Void)? = nil) {
            self.text = text; self.viewWantToVisit = viewWantToVisit; self.symbol = symbol
            self.undo = undo; self.undoAction = undoAction
        }
        public var offersUndo: Bool { undo != nil || undoAction != nil }
        /// How long it stays: four seconds, Material's short one and what the
        /// website's save always had (Hidde, 2026-12-23: the saved line "blijft
        /// te lang staan"; it stayed ten, for its View button). The filled
        /// bookmark stays, and a second tap on it is the way back. TEN only
        /// when Undo is the only way back: a deleted note, a collected tree's
        /// first day. With VoiceOver on, one with a button stays until it is
        /// answered or replaced, as Material asks under a screen reader.
        public func seconds(voiceOver: Bool) -> Double? {
            if voiceOver && (offersUndo || viewWantToVisit) { return nil }
            if undoAction != nil { return 10 }
            if case .recollect = undo { return 10 }
            return 4
        }
        public static func == (a: Snack, b: Snack) -> Bool { a.id == b.id }
    }
    public var snack: Snack?

    /// A real town with none of our trees, chosen in Discover's search: the
    /// map looks at it and its sheet asks for the first tree (2026-10-25).
    var showPlaceOnMap: PlaceOnMap?
    /// A city or country picked in Discover's search: the map takes it
    /// exactly as its own search does (MapTab.take), so the same search lands
    /// on the same screen from either tab (Hidde, 2026-11-03: "moet dat niet
    /// één en dezelfde pagina zijn?"; Airbnb, CONVENTIONS.md "A place picked
    /// in the search lands on the map").
    var searchOnMap: SearchOnMap?

    /// Collect's own button asking for the nearby-trees sheet. The root owns
    /// every sheet, so the request travels rather than the presentation.
    public var collectNearby = false
    /// "Add a tree here" on a dropped pin (2026-11-22): where the add flow's
    /// "Where does it stand?" map opens when the photograph has no location of
    /// its own. A GPS fix still wins. Cleared with collectAbout.
    public var collectAt: [Double]? = nil
    /// WHICH TREE the camera was opened from, when it was opened from one
    /// (Hidde, 2026-09-04: "als je vanuit een boom op de camera knop klikt is
    /// de boodschap iets anders dan wil je iets zeggen als voeg deze boom toe
    /// aan je collectie door er een foto van te maken").
    ///
    /// The sheet is the same sheet and the flow is the same flow; only the
    /// first screen's words change, because somebody who tapped the camera on
    /// Old Tjikko is not browsing, they are standing in front of a named tree.
    /// nil everywhere else, where the generic line is the honest one.
    public var collectAbout: String? = nil
    /// A photograph the tree page already took or chose (2026-10-10, Hidde:
    /// "when i click either camera or photo option it opens another overlay
    /// before starting the camera"). The camera and the library open straight
    /// from the tree page's sheet; the flow opens AFTER, with the picture in
    /// hand. Cleared with collectAbout.
    var collectShot: UIImage? = nil
    var collectPicked: LibraryPicker.Picked? = nil
    /// True when the way in was the tree's own missing PHOTOGRAPH (the grey
    /// "No photograph yet" area or the camera on it): somebody who tapped
    /// there wants to add a photo, not to hear about a collection (Hidde,
    /// 2026-09-27). Cleared with collectAbout.
    public var collectAddsPhoto = false
    /// The tree's ID when the way in was that tree's own page. Somebody who
    /// opened a tree and photographed it has already said which tree it is,
    /// so the flow ticks that one off instead of asking "which one is it"
    /// (Hidde, 2026-10-12: "only go through the is this the tree flow if
    /// you're unsure yourself"). Cleared with collectAbout.
    public var collectTree: String? = nil
    /// Bumped when the tab already showing is tapped again at its root, so
    /// that screen scrolls back to the top: the App Store's, Instagram's and
    /// X's tab bars all do this, and Apple's guidance describes it (Hidde,
    /// 2026-10-12: "is it convention once you tap twice on a menu item it
    /// scrolls back up?").
    public var scrollToTop: (tab: Int, token: UUID)? = nil


    public init() {}
}
