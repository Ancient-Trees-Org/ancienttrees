// A USED SIGN-IN LINK SIGNS NOBODY OUT (2026-12-16, PostHog, build 15: two phones
// signed in, met the old mail's link again, and the sign-in wall stood over an
// account that was still good). The account, with the server's answers stood in.

package app.ancienttrees

import android.net.Uri
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import app.ancienttrees.account.Account
import app.ancienttrees.account.Problem
import app.ancienttrees.account.SignIn
import app.ancienttrees.account.Supa
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.runBlocking
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Before
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class UsedLinkWalk {
    private val links = listOf(
        // The mail's own link, Supabase's own link with tokens, and its refusal of a used one.
        "https://ancienttrees.app/auth?token_hash=used&type=email",
        "ancienttrees://auth-callback#access_token=a&refresh_token=used&type=magiclink",
        "ancienttrees://auth-callback#error=access_denied&error_code=otp_expired&error_description=Email+link+is+invalid",
        "https://ancienttrees.app/auth?app=android#error=access_denied&error_code=otp_expired",
    )

    @Before fun refuse() { Supa.testAnswer = { if (it.startsWith("/auth/v1/")) Supa.Reply(403, "{}") else null } }
    @After fun close() { Supa.testAnswer = null }

    private fun account() = Account(ApplicationProvider.getApplicationContext())

    private fun tap(a: Account, link: String) = runBlocking(Dispatchers.Main) { a.handleCallback(Uri.parse(link)) }

    @Test fun a_used_link_leaves_a_signed_in_person_signed_in() {
        for (link in links) {
            val a = account()
            a.useTestSession("access|refresh|user-1|walk@example.org")
            tap(a, link)
            assertEquals(link, SignIn.SignedIn("walk@example.org"), a.state)
            assertNull(link, a.problem)
        }
    }

    /** Opened by the old link while the stored token is still being checked: that check decides. */
    @Test fun a_used_link_waits_for_the_stored_session() {
        for (link in links) {
            val a = account()
            tap(a, link)
            assertEquals(link, SignIn.Checking, a.state)
            assertNull(link, a.problem)
        }
    }

    @Test fun signed_out_a_used_link_still_says_so() {
        for (link in links) {
            val a = account()
            runBlocking(Dispatchers.Main) { a.signOut() }
            tap(a, link)
            assertEquals(link, SignIn.SignedOut, a.state)
            assertEquals(link, Problem.LINK_USED, a.problem)
        }
    }
}
