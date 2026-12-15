package app.ancienttrees.account

import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Test

/**
 * Two readers on launch day (2026-12-12): the mail said "Type it in the app" and
 * Android had nowhere to type it. The eight digits from the mail sign in; a short
 * or wrong code keeps Check your email up with a line that says what to do.
 */
class CodeStepTest {

    private val session = Session("a", "r", Long.MAX_VALUE, "u", "a@b.nl")

    @Test fun theEightDigitsFromTheMailSignIn() = runBlocking {
        var sent: String? = null
        var state: SignIn = SignIn.LinkSent("a@b.nl")
        var stored: Session? = null
        Account.codeStep("a@b.nl", "1234 5678", send = { sent = it; session }) { s, _, f -> state = s; stored = f }
        assertEquals("12345678", sent)
        assertEquals(SignIn.SignedIn("a@b.nl"), state)
        assertEquals(session, stored)
    }

    @Test fun aShortCodeSendsNothingAndSaysSo() = runBlocking {
        var sent = false
        var state: SignIn = SignIn.LinkSent("a@b.nl")
        var problem: Problem? = null
        Account.codeStep("a@b.nl", "12345", send = { sent = true; session }) { s, p, _ -> state = s; problem = p }
        assertEquals(false, sent)
        assertEquals(SignIn.LinkSent("a@b.nl"), state)
        assertEquals(Problem.CODE_SHORT, problem)
    }

    /** Six, the day Supabase mails six: Sign in takes them already (2026-12-15). */
    @Test fun sixDigitsAreSentToo() = runBlocking {
        var sent: String? = null
        Account.codeStep("a@b.nl", "123456", send = { sent = it; session }) { _, _, _ -> }
        assertEquals("123456", sent)
        assertEquals(6, app.ancienttrees.ui.AppSwitches.codeLength(6))
        assertEquals(8, app.ancienttrees.ui.AppSwitches.codeLength(40))
    }

    @Test fun aWrongCodeStaysOnTheStepWithTheAddress() = runBlocking {
        var state: SignIn = SignIn.LinkSent("a@b.nl")
        var problem: Problem? = null
        var stored: Session? = session
        Account.codeStep("a@b.nl", "87654321", send = { null }) { s, p, f -> state = s; problem = p; stored = f }
        assertEquals(SignIn.LinkSent("a@b.nl"), state)
        assertEquals(Problem.CODE_WRONG, problem)
        assertNull(stored)
    }

    @Test fun aScreenThatGoesAwayDoesNotLoseTheSignIn() = runBlocking {
        var state: SignIn = SignIn.LinkSent("a@b.nl")
        val job = launch {
            Account.codeStep("a@b.nl", "12345678", send = { delay(200); session }) { s, _, _ -> state = s }
        }
        delay(50)
        job.cancel()
        job.join()
        assertEquals(SignIn.SignedIn("a@b.nl"), state)
    }
}
