package app.ancienttrees.feed

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

/** The iPhone's CollectSheetTests, the same questions asked of the Android port. */
class CollectRulesTest {

    private fun tree(id: String, lat: Double, lng: Double, name: String = id) = Tree(
        id = id, name = name, species = "Oak (Quercus sp.)", age = null, ageShort = null,
        lat = lat, lng = lng, city = "C", citySlug = "c", country = "N",
        neighbourhood = "", access = "", paidEntry = false, transport = "", story = "s",
        storyLatin = emptyList(), howToRecognise = "", url = "/c/$id", precision = Precision.APPROXIMATE,
        photo = null, saves = 0, mini = false,
    )

    // Dam square, and trees at known distances north of it (0.001 deg lat = 111 m).
    private val lat = 52.3731
    private val lng = 4.8922
    private val m100 = tree("m100", lat + 0.0009, lng)
    private val m300 = tree("m300", lat + 0.0027, lng)
    private val km1 = tree("km1", lat + 0.009, lng)
    private val km5 = tree("km5", lat + 0.045, lng)

    @Test fun theCameraIsNeverADeviceFixOnAFallback() {
        assertEquals(CollectRules.Route.Settle(CollectRules.Fix.DEVICE), CollectRules.route(true, true, false))
        assertEquals(CollectRules.Route.AskForThePin, CollectRules.route(true, false, false))
        assertEquals(CollectRules.Route.Settle(CollectRules.Fix.PHOTO), CollectRules.route(false, false, true))
        assertEquals(CollectRules.Route.AskForThePin, CollectRules.route(false, true, false))
    }

    // The Brockwell Oak, filed 2 km from its tree (2026-12-22): neither Android's
    // "approximate" location nor an old last-known one is standing at the tree.
    @Test fun onlyAPreciseFixOfThisMomentIsStandingThere() {
        assertTrue(CollectRules.exact(12f, 1_000))
        assertFalse(CollectRules.exact(2_000f, 1_000))
        assertFalse(CollectRules.exact(12f, 60 * 60_000L))
        assertFalse(CollectRules.exact(null, 1_000))
    }

    @Test fun theRowSaysWhereItsCoordinateCameFrom() {
        assertEquals("device", CollectRules.basis(CollectRules.Fix.DEVICE.note))
        assertEquals("photo", CollectRules.basis(CollectRules.Fix.PHOTO.note))
        assertEquals("placed", CollectRules.basis(CollectRules.Fix.PLACED.note))
        assertEquals("placed", CollectRules.basis("placed on the map by the reader"))
        assertNull(CollectRules.basis(""))
    }

    @Test fun nearbyIsFourHundredMetresNearestFirst() {
        assertEquals(listOf("m100", "m300"), CollectRules.nearby(lat, lng, listOf(km1, m300, m100)).map { it.id })
    }

    // Which one is it?, 2026-12-01: the list leads within 80 m, else "A new tree?" with
    // Add new tree; Hidde's case, the only tree 325 m off, is a new tree.
    @Test fun theListLeadsOnlyWithinEightyMetres() {
        val m50 = tree("m50", lat + 0.00045, lng)
        assertTrue(CollectRules.listLeads(lat, lng, listOf(m50, m300)))
        assertFalse(CollectRules.listLeads(lat, lng, listOf(m100, m300)))
        assertFalse(CollectRules.listLeads(lat, lng, listOf(km1)))
        assertFalse(CollectRules.listLeads(lat, lng, emptyList()))
    }

    @Test fun withinIsTheFarthestListedUpToTenMetres() {
        val m50 = tree("m50", lat + 0.00045, lng)
        val m54 = tree("m54", lat + 0.00049, lng)
        assertEquals(50, CollectRules.withinMetres(lat, lng, listOf(m50)))
        assertEquals(60, CollectRules.withinMetres(lat, lng, listOf(m50, m54)))
        assertEquals(300, CollectRules.withinMetres(lat, lng, listOf(m50, m300)))
    }

    @Test fun closestIsBeyondNearbyAndWithinThreeKilometres() {
        assertEquals(listOf("km1"), CollectRules.closest(lat, lng, listOf(m100, km1, km5)).map { it.id })
    }

    @Test fun searchIgnoresAccentsAndCase() {
        val ombu = tree("ombu", lat, lng, name = "Ombú of La Cartuja")
        assertEquals(listOf("ombu"), CollectRules.search("OMBU", lat, lng, listOf(ombu, m100)).map { it.id })
        assertTrue(CollectRules.search("o", lat, lng, listOf(ombu)).isEmpty())
    }

    @Test fun distanceTurnsIntoKilometres() {
        assertEquals("40\u00A0m", CollectRules.distance(40))
        assertEquals("1.7\u00A0km", CollectRules.distance(1672))
    }

    @Test fun compassInEightPoints() {
        assertEquals(0, CollectRules.compass(lat, lng, lat + 0.01, lng))
        assertEquals(2, CollectRules.compass(lat, lng, lat, lng + 0.01))
        assertEquals(1, CollectRules.compass(lat, lng, lat + 0.01, lng + 0.016))
        assertEquals(-1, CollectRules.compass(lat, lng, lat, lng))
    }

    @Test fun oldOnlyAfterABareQuantity() {
        assertEquals(true, CollectRules.ageNeedsOld("roughly 400 years"))
        assertEquals(false, CollectRules.ageNeedsOld("current tree roughly 60 years old, replanted after 1961"))
        assertNull(CollectRules.ageNeedsOld(" "))
    }

    // Plus answer, 2026-11-22: Knaresborough was "near Ripon", two bus rides away.
    @Test fun theTownThePhoneNamesReplacesANameWeMade() {
        val madeUp = setOf("A tree I found", "A tree near Ripon")
        assertEquals("A tree in Knaresborough",
            CollectRules.renameForTown("A tree near Ripon", madeUp, "A tree in Knaresborough"))
        assertNull(CollectRules.renameForTown("The Dropping Well yew", madeUp, "A tree in Knaresborough"))
        assertNull(CollectRules.renameForTown("A tree in Knaresborough", madeUp + "A tree in Knaresborough",
            "A tree in Knaresborough"))
    }

    @Test fun placePhraseIsOursOnlyWithinFiveKilometres() {
        assertEquals(CollectRules.Near.IN, CollectRules.placeKind("Nara", 2.0))
        assertNull(CollectRules.placeKind("Nara", 20.0))
        assertNull(CollectRules.placeKind("Nara", 40.0))
        assertFalse(CollectRules.isFar(lat, lng, m300))
        assertTrue(CollectRules.isFar(lat, lng, km1))
    }

    // Hidde, 2026-12-28: location off is told before the camera, never as a wall.
    @org.junit.Test fun locationOffIsToldBeforeTheCameraButNotRightAfterANo() {
        val camera = CollectRules.LocationStep.CAMERA
        val sheet = CollectRules.LocationStep.SHEET
        org.junit.Assert.assertEquals(camera, CollectRules.locationStep(allowed = true, switchedOn = true, justAnswered = true))
        org.junit.Assert.assertEquals(camera, CollectRules.locationStep(allowed = false, switchedOn = true, justAnswered = true))
        org.junit.Assert.assertEquals(sheet, CollectRules.locationStep(allowed = false, switchedOn = true, justAnswered = false))
        org.junit.Assert.assertEquals(sheet, CollectRules.locationStep(allowed = true, switchedOn = false, justAnswered = true))
    }

    // Report 2026-11-28: location on, the place step opened on Amsterdam.
    @org.junit.Test fun aPlaceStepOpenedBeforeTheFixMovesToThePersonWhenItArrives() {
        org.junit.Assert.assertTrue(CollectRules.followFix(onPlaceStep = true, openedBlind = true, located = true, movedByHand = false))
        org.junit.Assert.assertFalse(CollectRules.followFix(onPlaceStep = true, openedBlind = true, located = false, movedByHand = false))
        org.junit.Assert.assertFalse(CollectRules.followFix(onPlaceStep = true, openedBlind = false, located = true, movedByHand = false))
        org.junit.Assert.assertFalse(CollectRules.followFix(onPlaceStep = false, openedBlind = true, located = true, movedByHand = false))
    }

    // A reader in Réno-Valdieu, 2026-12-11: she panned to a tree she was not
    // standing at, the fix arrived, and the map flew back to her.
    @org.junit.Test fun aFixThatArrivesAfterTheMapWasMovedLeavesTheMapAlone() {
        org.junit.Assert.assertFalse(CollectRules.followFix(onPlaceStep = true, openedBlind = true, located = true, movedByHand = true))
    }
}
