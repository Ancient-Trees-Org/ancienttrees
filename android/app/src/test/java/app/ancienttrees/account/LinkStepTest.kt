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
            Account.linkStep("a@b.nl", send = { delay(200); true }) { s, _ -> state = s }
        }
        delay(50)
        job.cancel()
        job.join()
        assertEquals(SignIn.LinkSent("a@b.nl"), state)
    }

    @Test fun aRefusalSaysSoAndFreesTheButton() = runBlocking {
        var state: SignIn = SignIn.Working
        var problem: Problem? = null
        Account.linkStep("a@b.nl", send = { false }) { s, p -> state = s; problem = p }
        assertEquals(SignIn.SignedOut, state)
        assertEquals(Problem.COULD_NOT_SEND, problem)
    }
}
