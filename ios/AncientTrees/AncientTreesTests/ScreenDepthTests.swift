// A SCREEN TOO DEEP FOR A SMALL PHONE (build 47, 2026-12-01).
//
// Opening a tree crashed build 47 on an iPhone SE with iOS 18 and on a few
// iOS 26 phones: TreeDetail's body had grown into one huge nested view type, and
// Swift ran out of main-thread stack while it built that type's description
// (SIGBUS in __swift_instantiateConcreteTypeFromMangledNameV2). The simulator
// never showed it: a simulated iPhone runs on the Mac's much larger stack, so
// every walk, sweep and stress test passed while real phones fell over.
//
// So this test does on purpose what the phone did by accident. It asks Swift for
// the body type of every view in the app on a thread whose stack is SMALLER than
// what an iPhone leaves free at that moment. A body type too deep for that stack
// takes the test process down here, on the Mac, before a build exists. The proof
// that it measures the right thing: run against b52273926^ (build 47's tree page)
// it crashes on TreeDetail; on main it passes (scripts/release_check.py records
// the calibration in data/crash-replays.json).
//
// A type is built once per process, so this class runs on its own
// (release_check.py passes -only-testing:AncientTreesTests/ScreenDepthTests) and
// before anything opens these screens. scripts/screen_depth_list.py fails when a
// view of the app is missing from the list below.

import SwiftUI
import XCTest
@testable import AncientTrees

final class ScreenDepthTests: XCTestCase {

    /// The stack the check allows, in bytes. Calibrated 2026-12-06 on the iPhone SE
    /// iOS 18.6 simulator: build 47's TreeDetail (a 54,563-character type) needs
    /// between 96 and 128 KB and crashes at 96; main's deepest screen, TreeDetail
    /// at 23,462, needs between 80 and 96 KB and passes at 96. So 96 KB: the old
    /// page dies, every screen on main builds, and a screen that grows back
    /// towards build 47's depth turns this red before a phone does.
    /// TEST_RUNNER_SCREEN_DEPTH_STACK=<bytes> on the xcodebuild line overrides it
    /// for a calibration run.
    static let stack = Int(ProcessInfo.processInfo.environment["SCREEN_DEPTH_STACK"] ?? "") ?? 96 * 1024

    /// The root view's allowance. ContentView is built once, at launch, when the
    /// main thread's stack is nearly all free; the stack that ran out under build
    /// 47's TreeDetail was what was left deep inside a navigation push. On iOS 26.5
    /// (2026-12-06, iPhone SE simulator) ContentView needs between 112 and 128 KB
    /// while build 47's TreeDetail needs between 96 and 112, so one limit for both
    /// either misses the old crash or fails today's app. The root gets 256 KB.
    static let rootStack = 256 * 1024

    private var names: [String] = []

    private func check<V: View>(_ type: V.Type, stack: Int = ScreenDepthTests.stack) {
        let label = String(describing: type)
        // Said before the attempt: when the process dies, the log's last line
        // names the view that was too deep.
        print("screen-depth: building \(label)")
        let done = DispatchSemaphore(value: 0)
        var described = ""
        let thread = Thread {
            described = String(reflecting: V.Body.self)
            done.signal()
        }
        thread.stackSize = stack
        thread.start()
        XCTAssertEqual(done.wait(timeout: .now() + 30), .success, "\(label): building its body type did not finish")
        names.append("\(label) \(described.count)")
    }

    func testEveryScreenBuildsOnASmallStack() {
        check(TreeDetail.self)          // the one that crashed, first
        check(BarPill.self)
        check(ActivityBell.self)
        check(AddFacts.self)
        check(ActivityView.self)
        check(AmbassadorApplySheet.self)
        check(AmbassadorBadge.self)
        check(AmbassadorRow.self)
        check(AmbassadorWantedRow.self)
        check(AppIconTile.self)
        check(AvatarCropper.self)
        check(Chip.self)
        check(CollectIntro.self)
        check(CollectSheet.self)
        check(CollectView.self)
        check(CollectedTile.self)
        check(CollectionView.self)
        check(ContentView.self, stack: Self.rootStack)   // the root, built at launch
        check(ContributeView.self)
        check(CountryFilter.self)
        check(CountryFlag.self)
        check(CountryList.self)
        check(DoneHUD.self)
        check(DraftFields.self)
        check(DroppedPinBody.self)
        check(DroppedPinHeader.self)
        check(EarlyAdopterBadge.self)
        check(EarlyAdopterSheet.self)
        check(EditPhotoSheet.self)
        check(EditTree.self)
        check(EmptyPlaceCard.self)
        check(EmptyPlaceRow.self)
        check(ExpandableText.self)
        check(FeedFace.self)
        check(FeedPeopleRow.self)
        check(FeedPill.self)
        check(FeedView.self)
        check(FieldEditor.self)
        check(FilterChip.self)
        check(FilterChipLabel.self)
        check(FirstFindPill.self)
        check(FirstFindSeal.self)
        check(GoogleMark.self)
        check(GoogleSignInButton.self)
        check(HeaderDisc.self)
        check(HeroCover.self)
        check(HighlightCard.self)
        check(HomeView.self)
        check(IndexView.self)
        check(LeaderboardSoon.self)
        check(LibraryPicker.self)
        check(LoadingBlock.self)
        check(LocationOffChip.self)
        check(MapInset.self)
        check(MapSearch.self)
        check(MapTab.self)
        check(NoteWords.self)
        check(MergeChooser.self)
        check(MineCard.self)
        check(MineTile.self)
        check(NearbyBanner.self)
        check(NewCount.self)
        check(OwnThumb.self)
        check(PendingPill.self)
        check(PeopleView.self)
        check(PermissionRecovery.self)
        check(PersonProfileView.self)
        check(PhotoHeart.self)
        check(PhotoLikersList.self)
        check(PhotoViewer.self)
        check(PinPicker.self)
        check(PlaceAmbassadors.self)
        check(PlaceAsksBox.self)
        check(PlaceCircle.self)
        check(PlacePin.self)
        check(PlusQuestionSheet.self)
        check(NotificationSettingsView.self)
        check(PlusRow.self)
        check(PlusUnderBox.self)
        check(PrivacySettingsView.self)
        check(ProfileEditor.self)
        check(ProfileStatsPage.self)
        check(StatsRow.self)
        check(ProfileView.self)
        check(SaveHeart.self)
        check(SeenTag.self)
        check(SharedTreeView.self)
        check(SheetCloseButton.self)
        check(SheetIconTile.self)
        check(SheetSectionHead.self)
        check(ShelfHeader.self)
        check(SignInSheet.self)
        check(SignInWall.self)
        check(SnackBar.self)
        check(SpeciesChooser.self)
        check(SpeciesMark.self)
        check(SpeciesPicker.self)
        check(SpeciesRowName.self)
        check(SpeciesView.self)
        check(SuggestEdit.self)
        check(TabBar.self)
        check(TagPill.self)
        check(TreeCard.self)
        check(TreeMapPage.self)
        check(TreeMetaLine.self)
        check(TreePlaceBody.self)
        check(TreePlaceHeader.self)
        check(TreePlus.self)
        check(TreeRiseLayer.self)       // the tree page on the map tab, hosting TreeDetail
        check(TreeRow.self)
        check(VisitorFace.self)
        check(VisitorLine.self)
        check(VisitorPhotosView.self)
        check(VisitorTitle.self)
        check(WorthItButton.self)
        check(WorthItCount.self)
        check(WorthItView.self)
        check(WorthTheTripAsk.self)
        // The longest type names, for the report: a name that keeps growing is a
        // screen growing toward the limit.
        print("screen-depth: " + names.sorted { a, b in
            (Int(a.split(separator: " ").last ?? "0") ?? 0) > (Int(b.split(separator: " ").last ?? "0") ?? 0)
        }.prefix(5).joined(separator: ", "))
    }
}
