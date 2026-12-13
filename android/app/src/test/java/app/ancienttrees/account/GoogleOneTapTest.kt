package app.ancienttrees.account

import org.json.JSONObject
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotEquals
import org.junit.Assert.assertTrue
import org.junit.Test

/** Google's own account sheet on Android (2026-12-13): the token goes to Supabase the way it expects. */
class GoogleOneTapTest {

    @Test fun supabaseGetsTheRawNonceAndGoogleTheHash() {
        val raw = GoogleOneTap.rawNonce()
        assertEquals(48, raw.length)
        assertNotEquals(raw, GoogleOneTap.rawNonce())
        val b = JSONObject(GoogleOneTap.tokenBody("tok", raw))
        assertEquals("google", b.getString("provider"))
        assertEquals("tok", b.getString("id_token"))
        assertEquals(raw, b.getString("nonce"))
        // The well-known SHA-256 of "abc", so the hash Google gets is the standard one.
        assertEquals("ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad", GoogleOneTap.sha256("abc"))
    }

    @Test fun theSheetAsksForSupabasesOwnGoogleClient() {
        assertTrue(GoogleOneTap.WEB_CLIENT_ID.endsWith(".apps.googleusercontent.com"))
    }
}
