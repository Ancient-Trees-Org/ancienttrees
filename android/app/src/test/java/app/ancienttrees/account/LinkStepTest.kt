package app.ancienttrees.account

import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Test

/**
 * Hidde's Samsung, 2026-12-08 (build 12, the sign-in wall): "Send another link"
 * took its own screen away, the screen's scope was cancelled mid-request, and
 * the button spun for good. The step must finish even when its caller is gone.
 */
class LinkStepTest {

    @Test fun aScreenThatGoesAwayDoesNotLeaveTheLinkHanging() = runBlocking {
        var state: SignIn = SignIn.Working
        val job = launch {
            Account.linkStep("a@b.nl", null, send = { delay(200); null }) { s, _ -> state = s }
        }
        delay(50)
        job.cancel()
        job.join()
        assertEquals(SignIn.LinkSent("a@b.nl"), state)
    }

    @Test fun aRefusalSaysSoAndFreesTheButton() = runBlocking {
        var state: SignIn = SignIn.Working
        var problem: Problem? = null
        Account.linkStep("a@b.nl", null, send = { Problem.COULD_NOT_SEND }) { s, p -> state = s; problem = p }
        assertEquals(SignIn.SignedOut, state)
        assertEquals(Problem.COULD_NOT_SEND, problem)
    }

    /** A second mail that fails keeps Check your email up: the first mail's code still works. */
    @Test fun aFailedSecondMailKeepsTheCodeStep() = runBlocking {
        var state: SignIn = SignIn.Working
        var problem: Problem? = null
        val sent = SignIn.LinkSent("a@b.nl")
        Account.linkStep("a@b.nl", sent, send = { Problem.TOO_SOON }) { s, p -> state = s; problem = p }
        assertEquals(sent, state)
        assertEquals(Problem.TOO_SOON, problem)
    }

    /** An address that takes no mail is told so, not "try again in a minute". */
    @Test fun whyNoMailLeft() {
        assertEquals(null, Account.sendProblem(Supa.Reply(200, "{}")))
        assertEquals(Problem.NO_MAIL, Account.sendProblem(Supa.Reply(422, """{"code":422,"error_code":"unknown","msg":"undeliverable:"}""")))
        assertEquals(Problem.TOO_SOON, Account.sendProblem(Supa.Reply(429, """{"error_code":"over_email_send_rate_limit"}""")))
        assertEquals(Problem.NO_SIGNAL, Account.sendProblem(Supa.Reply(0, "")))
        assertEquals(Problem.COULD_NOT_SEND, Account.sendProblem(Supa.Reply(500, "")))
    }
}
