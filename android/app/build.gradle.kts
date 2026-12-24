import java.util.Properties

plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
    id("org.jetbrains.kotlin.plugin.compose")
}

// THE UPLOAD KEY for Google Play (scripts/android_release.py). Read from the
// environment, else from ~/.ancienttrees-android.env, else local.properties;
// the keystore itself lives at ~/.ancienttrees-android-upload.jks and never in
// the repository (it is public). Without them the release build comes out
// unsigned, which is what CI builds to prove the release still compiles.
// Play App Signing re-signs what reaches a phone; this key only proves the
// upload is ours, and Google can reset it if it is ever lost.
val uploadKey: Map<String, String> = run {
    val keys = listOf(
        "ANCIENTTREES_UPLOAD_STORE_FILE",
        "ANCIENTTREES_UPLOAD_STORE_PASSWORD",
        "ANCIENTTREES_UPLOAD_KEY_ALIAS",
        "ANCIENTTREES_UPLOAD_KEY_PASSWORD",
    )
    val found = HashMap<String, String>()
    val home = File(System.getProperty("user.home"), ".ancienttrees-android.env")
    if (home.exists()) {
        home.readLines().forEach { line ->
            val k = line.substringBefore("=").trim().removePrefix("export ").trim()
            val v = line.substringAfter("=", "").trim().trim('"', '\'')
            if (k in keys && v.isNotEmpty()) found[k] = v
        }
    }
    val local = rootProject.file("local.properties")
    if (local.exists()) {
        val props = Properties().apply { local.inputStream().use { load(it) } }
        keys.forEach { k -> props.getProperty(k)?.takeIf { it.isNotEmpty() }?.let { found[k] = it } }
    }
    keys.forEach { k -> System.getenv(k)?.takeIf { it.isNotEmpty() }?.let { found[k] = it } }
    if (keys.all { it in found } && File(found.getValue(keys[0])).exists()) found else emptyMap()
}

android {
    namespace = "app.ancienttrees"
    compileSdk = 36

    defaultConfig {
        testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"
        applicationId = "app.ancienttrees.map"
        minSdk = 26
        targetSdk = 36
        versionCode = 16
        versionName = "0.1.1"
    }

    // EIGHT LANGUAGES, the phone's own, as the iPhone app (Hidde, 2026-12-04: "doe").
    // Was English only from 2026-11-17 while a Dutch phone got a Dutch menu over English
    // screens; every string is now a resource in all eight. generateLocaleConfig lists
    // them for Android 13+'s per-app language setting (CONVENTIONS.md, "Translating an
    // APP"), so somebody who prefers English keeps English on a Dutch phone.
    androidResources {
        localeFilters += listOf("en", "nl", "de", "fr", "es", "it", "pt", "ja", "ko")
        generateLocaleConfig = true
    }

    // EVERY LANGUAGE ON EVERY PHONE (Hidde, build 13, 2026-12-09: "ik heb de android app
    // op spaans gezet maar er gebeurt werkelijk niks"). A bundle splits languages and a
    // phone gets only its system languages, so Spanish chosen for the app alone had no
    // strings to show. Android's per-app language guide: keep the languages in the base
    // (about 80 KB a language) or fetch them on demand; the base is the boring one.
    bundle {
        language { enableSplit = false }
    }

    buildFeatures { compose = true }

    signingConfigs {
        if (uploadKey.isNotEmpty()) {
            create("upload") {
                storeFile = File(uploadKey.getValue("ANCIENTTREES_UPLOAD_STORE_FILE"))
                storePassword = uploadKey.getValue("ANCIENTTREES_UPLOAD_STORE_PASSWORD")
                keyAlias = uploadKey.getValue("ANCIENTTREES_UPLOAD_KEY_ALIAS")
                keyPassword = uploadKey.getValue("ANCIENTTREES_UPLOAD_KEY_PASSWORD")
            }
        }
    }

    buildTypes {
        getByName("release") {
            // R8 shrinks and renames; proguard-rules.pro keeps what is found by name.
            // -PstartProfile: names as written, so scripts/android_start_profile.py can record
            // which code a start runs (src/main/baseline-prof.txt). Never what goes to Play.
            isMinifyEnabled = !project.hasProperty("startProfile")
            isShrinkResources = !project.hasProperty("startProfile")
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
            if (uploadKey.isNotEmpty()) signingConfig = signingConfigs.getByName("upload")
            // NO NATIVE SYMBOLS TO SHIP (2026-11-20): Play warns they are missing, but
            // MapLibre's Maven .so files come already stripped, so ndk.debugSymbolLevel
            // put nothing in the bundle (tried on build 4). A crash inside the map's C++
            // shows in Play vitals as addresses; our own code's crashes carry their line
            // through ExitWatch's crash note and the proguard.map in every bundle.
        }
        // THE PLAY BUILD'S R8, WITH THE TEST DOOR OPEN: shrunk and renamed with the
        // same rules as release, but debuggable, so LaunchArgs reads the walk's
        // arguments and FlowWalk runs against what R8 leaves (Hidde, 2026-11-18:
        // "laat die door alle tests lopen, niet alleen de testversie").
        //   ./gradlew connectedAndroidTest -PtestMinified
        create("minified") {
            initWith(getByName("release"))
            isDebuggable = true
            signingConfig = signingConfigs.getByName("debug")
            matchingFallbacks += listOf("release")
            testProguardFiles("proguard-test-rules.pro")
            proguardFile("proguard-minified-keep.pro")
        }
    }
    if (project.hasProperty("testMinified")) testBuildType = "minified"

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }

    // THE SAME BUNDLED CATALOGUE AS THE IPHONE, read from where release.py
    // refreshes it, so there is no second 13 MB copy in the repository to go
    // stale.
    sourceSets {
        getByName("main") {
            assets.srcDir("../../ios/AncientTrees/AncientTrees/Data")
            // THE MAP'S STYLE AS THE SITE SERVES IT, so a first launch draws pins
            // without waiting on the network for it (map/TreeMapView.kt styleFromDisk).
            assets.srcDir(layout.buildDirectory.dir("generated/mapstyle"))
        }
    }
}

// Bytecode for Java 17, built by whichever JDK runs Gradle (Android Studio's
// own 21 or 25, or CI's 17). No toolchain demand: a demand for an exact JDK the
// Mac does not have is what stopped the first sync (2026-11-10).
kotlin { compilerOptions { jvmTarget.set(org.jetbrains.kotlin.gradle.dsl.JvmTarget.JVM_17) } }

dependencies {
    val composeBom = platform("androidx.compose:compose-bom:2025.12.00")
    implementation(composeBom)
    implementation("androidx.compose.ui:ui")
    implementation("androidx.compose.foundation:foundation")
    implementation("androidx.compose.material3:material3")
    implementation("androidx.activity:activity-compose:1.10.1")
    implementation("androidx.core:core-ktx:1.16.0")
    // The system splash on every Android version, on the iPhone launch screen's ground (themes.xml).
    implementation("androidx.core:core-splashscreen:1.0.1")
    implementation("androidx.lifecycle:lifecycle-runtime-compose:2.9.4")
    implementation("androidx.exifinterface:exifinterface:1.3.7")
    // Custom Tabs: Android's in-app browser for Apple and Google sign-in (Account.kt).
    implementation("androidx.browser:browser:1.8.0")
    // MapLibre's attribution dialog is an AppCompat dialog.
    implementation("androidx.appcompat:appcompat:1.7.0")

    // The one map engine, the same one the iPhone app and the website draw with.
    implementation("org.maplibre.gl:android-sdk:13.7.1")
    // Google Play's in-app review card (ui/ReviewAsk.kt; Hidde, 2026-11-10: "prima doe dat").
    implementation("com.google.android.play:review:2.0.2")
    // Play's own "update now" screen, only below the build app-version.json names (UpdateGate.kt, 2026-12-08).
    implementation("com.google.android.play:app-update:2.1.0")
    // Tree stories in the app's language, translated on the phone (ui/ContentTranslation.kt;
    // Hidde, 2026-12-04: "Ja, bouw het"). Google's own on-device translator, the platform's standard.
    implementation("com.google.mlkit:translate:17.0.3")
    // Which language a text is already in, so a Dutch reader's own Dutch words are not run through an
    // English-to-Dutch pass (2026-12-14, a Dutch Play review). Google's own, on the phone, about 1 MB;
    // the iPhone has Apple's NLLanguageRecognizer built in.
    implementation("com.google.mlkit:language-id:17.0.6")
    // GOOGLE SIGN-IN WITH THE PHONE'S OWN ACCOUNT CHOOSER (account/GoogleOneTap.kt;
    // Hidde, 2026-12-13, "lets do it their way then"): Android's Credential
    // Manager, the platform's standard, as AllTrails and Airbnb sign in. The web
    // page in a Custom Tab lost 1 in 4 who tapped Google.
    implementation("androidx.credentials:credentials:1.5.0")
    implementation("androidx.credentials:credentials-play-services-auth:1.5.0")
    implementation("com.google.android.libraries.identity.googleid:googleid:1.1.1")
    // Crash reports into the PostHog project the app already measures into
    // (account/CrashReporter.kt; Hidde, 2026-11-16: "laten we dat pad volgen
    // zet het in de volgende build en ook android"). Only its crash handler is on.
    implementation("com.posthog:posthog-android:3.77.1")
    // The iPhone's frosted glass behind the tab bar and the photo buttons: a
    // backdrop blur on Android 12+ (ui/Glass.kt). 1.7.2 is the release built
    // against this app's Compose 1.10 and Kotlin 2.2.21 (hard list 5).
    implementation("dev.chrisbanes.haze:haze:1.7.2")
    // THE CAMERA INSIDE THE APP (ui/InAppCamera.kt; Hidde, 2026-12-02, "Ja, bouw
    // het"): Google's own camera library, so taking a photograph never sends the
    // app behind another app, where Android ends it when memory runs short and a
    // tree being added was lost (106 background memory kills in 30 days, none on
    // screen). The iPhone's camera already runs inside the app (CameraPicker.swift).
    // 1.5.2 at least (2026-12-23): older ones cannot start the camera on Android 17
    // phones that list a newer HDR profile (8192), Google's own release note.
    val camerax = "1.5.3"
    implementation("androidx.camera:camera-core:$camerax")
    implementation("androidx.camera:camera-camera2:$camerax")
    implementation("androidx.camera:camera-lifecycle:$camerax")
    implementation("androidx.camera:camera-view:$camerax")

    // NOTIFICATIONS (account/Push.kt; Hidde, 2026-12-17, "Ja, via Google"): Android has
    // no other way to wake a closed app. Only the messaging library: no Analytics, no
    // google-services plugin, and it stays asleep until res/values/firebase.xml is filled.
    implementation("com.google.firebase:firebase-messaging:25.0.1")

    testImplementation("junit:junit:4.13.2")
    // The flow walk on the emulator (FlowWalk.kt), the iPhone's FlowWalk.swift.
    androidTestImplementation(composeBom)
    androidTestImplementation("androidx.compose.ui:ui-test-junit4")
    // 3.7 and 1.7 or later: older Espresso calls InputManager.getInstance, gone on Android 37.
    androidTestImplementation("androidx.test.ext:junit:1.3.0")
    androidTestImplementation("androidx.test:runner:1.7.0")
    androidTestImplementation("androidx.test:core:1.7.0")
    androidTestImplementation("androidx.test.espresso:espresso-core:3.7.0")
    debugImplementation("androidx.compose.ui:ui-test-manifest")
    // Android has org.json built in; a test on the build machine needs a copy.
    testImplementation("org.json:json:20250107")
}

// The two map styles from the website's own assets, copied into the app's assets.
val copyMapStyle by tasks.registering(Sync::class) {
    from("../../site/public/assets") { include("map-style.json", "map-style-dark.json") }
    into(layout.buildDirectory.dir("generated/mapstyle/map-style"))
}
tasks.matching { it.name.startsWith("merge") && it.name.endsWith("Assets") }.configureEach { dependsOn(copyMapStyle) }
tasks.matching { it.name.contains("lint", ignoreCase = true) }.configureEach { mustRunAfter(copyMapStyle) }
