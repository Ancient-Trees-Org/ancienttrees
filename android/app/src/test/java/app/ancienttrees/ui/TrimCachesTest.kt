package app.ancienttrees.ui

import org.junit.Assert.assertEquals
import org.junit.Test

/** Every picture cache follows keepAfterTrim when Android asks for memory back (2026-12-08). */
class TrimCachesTest {
    @Test fun outOfSightKeepsNothing() {
        assertEquals(0, keepAfterTrim(android.content.ComponentCallbacks2.TRIM_MEMORY_UI_HIDDEN, 1000))
        assertEquals(0, keepAfterTrim(android.content.ComponentCallbacks2.TRIM_MEMORY_BACKGROUND, 1000))
    }

    @Test fun everyCacheIsTrimmedFromOnTrimMemory() {
        val f = listOf("src/main/java/app/ancienttrees/MainActivity.kt", "app/src/main/java/app/ancienttrees/MainActivity.kt")
            .map { java.io.File(it) }.first { it.exists() }
        val body = f.readText().substringAfter("override fun onTrimMemory").substringBefore("override fun onCreate")
        for (cache in listOf("ImageStore.trim", "OwnPhotoMemory.trim", "MapInsetMemory.trim")) {
            assert(cache in body) { "$cache is not called from onTrimMemory" }
        }
    }
}
