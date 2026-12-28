package app.ancienttrees.account

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

class AccountTest {

    @Test fun aTokenReplyBecomesASession() {
        val s = Account.parse(
            """{"access_token":"a","refresh_token":"r","expires_in":3600,"user":{"id":"u1","email":"x@y.z"}}""",
            now = 1_000,
        )!!
        assertEquals("a", s.accessToken)
        assertEquals("r", s.refreshToken)
        assertEquals("u1", s.userId)
        assertEquals("x@y.z", s.email)
        assertEquals(3_601_000, s.expiresAt)
    }

    @Test fun aReplyWithoutTokensSignsNobodyIn() {
        assertNull(Account.parse("""{"error":"invalid_grant"}"""))
        assertNull(Account.parse("not json"))
    }

    /** Only the server's own no signs somebody out (Hidde, 2026-12-20: "ik moet vaak inloggen"). */
    @Test fun onlyTheServersOwnNoEndsASession() {
        val no = """{"code":400,"error_code":"refresh_token_not_found","msg":"Invalid Refresh Token"}"""
        assertTrue(Account.refused(Supa.Reply(400, no)))
        assertTrue(Account.refused(Supa.Reply(401, no)))
        // A busy server, a hotel's proxy, its login page, a server that is down, no signal.
        for (code in listOf(0, 200, 403, 407, 408, 429, 500, 503))
            assertTrue("$code", !Account.refused(Supa.Reply(code, no)))
        assertTrue(!Account.refused(Supa.Reply(400, "<html>Log in to the wifi</html>")))
    }

    /** A reader was told "Nothing was deleted" over an account that was gone (2026-12-28). */
    @Test fun nothingWasDeletedOnlyWhenTheServerStillHasTheAccount() {
        assertEquals(Deletion.KEPT, Account.stillThere(Supa.Reply(200, """{"id":"u1"}""")))
        assertEquals(Deletion.GONE, Account.stillThere(Supa.Reply(403, """{"code":403,"error_code":"user_not_found"}""")))
        // No signal, a server that is down, a spent token, a hotel's login page.
        for (r in listOf(Supa.Reply(0, ""), Supa.Reply(500, "{}"), Supa.Reply(403, """{"error_code":"bad_jwt"}"""),
            Supa.Reply(200, "<html>"), Supa.Reply(200, "{}")))
            assertEquals("$r", Deletion.UNCLEAR, Account.stillThere(r))
    }

    @Test fun theCallbackFragmentIsRead() {
        val f = Account.fragment("access_token=a%2Bb&refresh_token=r1&expires_in=3600&type=magiclink")
        assertEquals("a+b", f["access_token"])
        assertEquals("r1", f["refresh_token"])
        assertTrue(Account.fragment("").isEmpty())
    }

    @Test fun aSessionGoesStaleAMinuteEarly() {
        val now = System.currentTimeMillis()
        assertTrue(Session("a", "r", now + 120_000, "u", null).isFresh)
        assertTrue(!Session("a", "r", now + 30_000, "u", null).isFresh)
    }

    /** Apple the website's way: Supabase's authorize redirect, back on the iPhone's own callback. */
    @Test fun appleGoesThroughSupabasesRedirectToTheAppsCallback() {
        val u = Account.authorizeUrl("apple")
        assertTrue(u.startsWith(Supa.URL_BASE + "/auth/v1/authorize?provider=apple&"))
        assertTrue(u.endsWith("redirect_to=ancienttrees%3A%2F%2Fauth-callback"))
        assertTrue(!u.contains("prompt="))
    }

    /** Google always shows its account chooser (Hidde's Samsung, 2026-11-24: it took the
     *  browser's account, one he did not know, with no way to switch). */
    @Test fun googleAlwaysAsksWhichAccount() {
        val u = Account.authorizeUrl("google")
        assertTrue(u.contains("provider=google&prompt=select_account&"))
        assertTrue(u.endsWith("redirect_to=ancienttrees%3A%2F%2Fauth-callback"))
    }

    /** A used mail link is the link's fault, never "Google is not switched on" (2026-12-16). */
    @Test fun aUsedMailLinkIsNotBlamedOnGoogle() {
        val used = Account.fragment("error=access_denied&error_code=otp_expired&error_description=Email+link+is+invalid+or+has+expired")
        assertEquals(Problem.LINK_USED, Account.refusal(used, "google"))
        assertEquals(Problem.GOOGLE_OFF, Account.refusal(mapOf("error" to "access_denied"), "google"))
        assertEquals(Problem.APPLE_OFF, Account.refusal(mapOf("error" to "access_denied"), "apple"))
    }
}
