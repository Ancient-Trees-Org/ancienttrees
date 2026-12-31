package app.ancienttrees.account

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import java.util.Date

/** Android's events in the iPhone's shape (Kit/Measure.swift), so one query counts both phones. */
class MeasureTest {

    private fun body(signedIn: Boolean, account: String?) = Measure.body(
        "tree_opened", mapOf("tree" to "lis_001", "near" to "unknown"), "ABC", "0.1.0", "7", "15", "es", "play",
        signedIn, account, Date(0),
    )

    @Test fun theIphonesKeysAndNoMore() {
        val b = body(signedIn = true, account = "u1")
        assertEquals("tree_opened", b.getString("event"))
        assertEquals("ABC", b.getString("distinct_id"))
        assertEquals("1970-01-01T00:00:00Z", b.getString("timestamp"))
        assertTrue(b.getString("api_key").startsWith("phc_"))
        val p = b.getJSONObject("properties")
        assertEquals(
            setOf("tree", "near", "\$process_person_profile", "app_version", "build_number", "os", "app_lang", "build", "signed_in", "account"),
            p.keys().asSequence().toSet(),
        )
        assertEquals("7", p.getString("build_number"))
        assertEquals(false, p.getBoolean("\$process_person_profile"))
        assertEquals("Android 15", p.getString("os"))
        assertEquals("es", p.getString("app_lang"))
        assertEquals("yes", p.getString("signed_in"))
        assertEquals("u1", p.getString("account"))
    }

    /** A sign-in step carries the ask and the step, never an address or a code (2026-12-13). */
    @Test fun aSignInStepCarriesTheAskAndNothingPersonal() {
        val ask = mapOf("reason" to "general", "from" to "wall", "method" to "email", "email" to "x@y.z")
        val p = Measure.signInStepProps("problem", ask, mapOf("problem" to "code_wrong", "code" to "12345678"))
        assertEquals(
            mapOf("reason" to "general", "from" to "wall", "method" to "email", "problem" to "code_wrong", "step" to "problem"),
            p,
        )
        assertEquals(mapOf("step" to "came_back"), Measure.signInStepProps("came_back", null, emptyMap()))
        assertEquals("google", Measure.signInStepProps("provider_opened", null, mapOf("method" to "google"))["method"])
    }

    /** A sign-in that lands in a restarted app is still counted (2026-12-13, 16 of 75 "stuck" were in). */
    @Test fun aSignInAfterARestartIsCounted() {
        assertEquals(mapOf("from" to "restart", "method" to "provider"), Measure.restartDone(null, null))
        assertEquals(mapOf("from" to "restart", "method" to "email"), Measure.restartDone(null, "magiclink"))
        assertEquals(null, Measure.restartDone(mapOf("from" to "wall"), null))
    }

    @Test fun signedOutSendsNothingAccountShaped() {
        val p = body(signedIn = false, account = "u1").getJSONObject("properties")
        assertEquals("no", p.getString("signed_in"))
        assertFalse(p.has("account"))
    }
}
