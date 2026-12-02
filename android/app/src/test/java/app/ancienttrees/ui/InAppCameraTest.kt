package app.ancienttrees.ui

import org.junit.Assert.assertEquals
import org.junit.Test

// Where a tap on the camera goes (InAppCamera.kt cameraRoute), every case, as
// CameraPickerTests holds the iPhone's CameraPicker.source. The case that matters
// most: a camera refused for good never opens a black viewfinder or does nothing;
// it shows the sheet with Open Settings and "Choose a photo instead".
class InAppCameraTest {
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
