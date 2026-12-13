// The sign-in mail's own link (2026-12-13, drafts/convention-gaps-2026-12-13.md
// #2): only our own /auth with a token hash is spent; the old fragment links and
// every look-alike are left to the routes that were there before.
import XCTest
@testable import AncientTrees

final class OwnLinkTests: XCTestCase {
    private func hash(_ s: String) -> [String]? {
        Account.ownLinkHash(URL(string: s)!).map { [$0.0, $0.1] }
    }

    func testReadsTheHashAndType() {
        XCTAssertEqual(hash("https://ancienttrees.app/auth?token_hash=abc123&type=magiclink"), ["abc123", "magiclink"])
    }

    func testAMissingTypeIsEmail() {
        XCTAssertEqual(hash("https://ancienttrees.app/auth?token_hash=abc"), ["abc", "email"])
    }

    func testAnythingElseIsNotOurs() {
        XCTAssertNil(hash("https://ancienttrees.app/auth"))
        XCTAssertNil(hash("https://ancienttrees.app/auth#access_token=x&refresh_token=y"))
        XCTAssertNil(hash("https://evil.example/auth?token_hash=abc&type=email"))
        XCTAssertNil(hash("http://ancienttrees.app/auth?token_hash=abc"))
        XCTAssertNil(hash("https://ancienttrees.app/lisbon?token_hash=abc"))
        XCTAssertNil(hash("ancienttrees://auth-callback#refresh_token=y"))
    }

    func testTheMailReturnCarriesTheMarkerTheHookReads() {
        XCTAssertTrue(Account.mailReturn.hasPrefix("https://ancienttrees.app/auth?app="))
    }
}
