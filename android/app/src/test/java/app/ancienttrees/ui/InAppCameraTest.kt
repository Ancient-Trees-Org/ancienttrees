package app.ancienttrees.ui

import org.junit.Assert.assertEquals
import org.junit.Test

// Where a tap on the camera goes (InAppCamera.kt cameraRoute), every case, as
// CameraPickerTests holds the iPhone's CameraPicker.source. The case that matters
// most: a camera refused for good never opens a black viewfinder or does nothing;
// it shows the sheet with Open Settings and "Choose a photo instead".
class InAppCameraTest {
    // A phone held sideways saves an upright tree though the app is locked to portrait
    // (the Brockwell Oak, 2026-12-22). Surface.ROTATION_0..270 are 0..3.
    @Test fun thePhotographFollowsHowThePhoneIsHeld() {
        assertEquals(listOf(0, 0, 0), listOf(0, 20, 350).map { heldRotation(it) })
        assertEquals(3, heldRotation(90))
        assertEquals(2, heldRotation(180))
        assertEquals(1, heldRotation(270))
    }

    @Test fun lyingFlatKeepsTheLastAnswer() = assertEquals(null, heldRotation(-1))

    @Test fun allowedOpensTheCamera() =
        assertEquals(CameraRoute.OPEN, cameraRoute(hasCamera = true, granted = true, askedBefore = false, systemWillAsk = false))

    @Test fun neverAskedAsks() =
        assertEquals(CameraRoute.ASK, cameraRoute(hasCamera = true, granted = false, askedBefore = false, systemWillAsk = false))

    @Test fun aFirstNoAsksAgain() =
        assertEquals(CameraRoute.ASK, cameraRoute(hasCamera = true, granted = false, askedBefore = true, systemWillAsk = true))

    @Test fun aNoAndroidWillNotAskAgainShowsTheSheet() =
        assertEquals(CameraRoute.REFUSED, cameraRoute(hasCamera = true, granted = false, askedBefore = true, systemWillAsk = false))

    @Test fun noCameraGoesToThePhotos() =
        assertEquals(CameraRoute.NO_CAMERA, cameraRoute(hasCamera = false, granted = true, askedBefore = false, systemWillAsk = false))
}
