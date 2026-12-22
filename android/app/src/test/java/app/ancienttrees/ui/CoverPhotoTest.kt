package app.ancienttrees.ui

import org.junit.Assert.assertEquals
import org.junit.Test

/** The cover's photograph is read no larger than needed and never smaller than the screen. */
class CoverPhotoTest {
    @Test fun aLargePhoneReadsItWhole() = assertEquals(1, CoverPhoto.sample(1320, 2868, 1080, 2400))

    @Test fun halvedOnlyWhenBothSidesStillCover() {
        assertEquals(2, CoverPhoto.sample(1320, 2868, 480, 800))
        // 660 wide would leave a 720 screen short, though the height would do.
        assertEquals(1, CoverPhoto.sample(1320, 2868, 720, 1280))
        assertEquals(1, CoverPhoto.sample(1200, 1500, 600, 1280))
    }

    @Test fun aScreenWithoutASizeStillEnds() = assertEquals(1024, CoverPhoto.sample(1320, 2868, 0, 0))
}
