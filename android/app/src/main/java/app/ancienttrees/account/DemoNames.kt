package app.ancienttrees.account

/**
 * THE STORE SCREENSHOTS' NAMES (-demo-names; FeedPosts.page, NewFromVisitors and
 * PhotoAuthors in ios, 2026-11-30): the real posts and photographs with made-up names
 * and no faces, because a real person's name has no place in an advert (Hidde,
 * 2026-10-14: "dont show a real name"), the same rule as -as=Alex. Set from the launch
 * arguments, which a release build never reads (LaunchArgs.from), so this is debug only.
 */
object DemoNames {
    @Volatile var on = false

    val feed = listOf("Sam K.", "Lena V.", "Marco R.", "Aiko T.", "Jonas B.", "Clara M.",
        "Tom H.", "Inês F.", "Noah D.", "Eva L.", "Luca P.", "Mia S.")
    val visitors = listOf("Lena V.", "Sam K.", "Aiko T.", "Marco R.", "Clara M.", "Jonas B.",
        "Eva L.", "Tom H.", "Inês F.", "Noah D.", "Mia S.", "Luca P.")
    const val author = "Sam K."
}
