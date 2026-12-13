package app.ancienttrees.account

import org.json.JSONObject
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Test

/** The sign-in mail's own link (2026-12-13): only our /auth with a hash is spent. */
class OwnLinkTest {
    @Test fun readsTheHashAndType() {
        assertEquals("abc123" to "magiclink",
            Account.ownLinkHash("https://ancienttrees.app/auth?token_hash=abc123&type=magiclink"))
    }

    @Test fun aMissingTypeIsEmail() {
        assertEquals("abc" to "email", Account.ownLinkHash("https://ancienttrees.app/auth?token_hash=abc"))
    }

    @Test fun anythingElseIsNotOurs() {
        assertNull(Account.ownLinkHash("https://ancienttrees.app/auth"))
        assertNull(Account.ownLinkHash("https://ancienttrees.app/auth#access_token=x&refresh_token=y"))
        assertNull(Account.ownLinkHash("https://evil.example/auth?token_hash=abc&type=email"))
        assertNull(Account.ownLinkHash("http://ancienttrees.app/auth?token_hash=abc"))
        assertNull(Account.ownLinkHash("https://ancienttrees.app/lisbon?token_hash=abc"))
        assertNull(Account.ownLinkHash("ancienttrees://auth-callback#refresh_token=y"))
    }

    @Test fun theBodyIsWhatVerifyTakes() {
        val j = JSONObject(Account.hashBody("h", "signup"))
        assertEquals("h", j.getString("token_hash"))
        assertEquals("signup", j.getString("type"))
    }

    @Test fun theMailReturnCarriesTheMarkerTheHookReads() {
        assert(Supa.MAIL_RETURN.startsWith("https://ancienttrees.app/auth?app="))
    }
}
