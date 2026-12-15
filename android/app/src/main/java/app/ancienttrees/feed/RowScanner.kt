// Reads a feed one row at a time, so a 15 MB catalogue never becomes one tree of
// JSON objects in memory (org.json over the whole file took seconds and about
// 100 MB on the emulator where the iPhone opens at once). The text is walked once,
// a small buffer at a time, and each row handed on as its own string, which
// org.json then reads; rows are independent, so they can be read on every core.
//
// NEVER THE WHOLE TEXT (2026-12-15): until build 15 this read the file into one
// string and one array first, about 60 MB beside the catalogue already on screen,
// and a phone that gives an app 192 MB stood still collecting garbage (feedback
// 2557, "appears to freeze regularly").
// A scanner of our own rather than android.util.JsonReader, which measured
// slower (10 s only to skim the file on the emulator) and does not exist in the
// unit tests on the build machine.

package app.ancienttrees.feed

import java.io.Reader

object RowScanner {

    class Result(val version: String?, val rows: List<String>)

    /** Every row at once, for small feeds and the tests. */
    fun scan(reader: Reader, key: String): Result {
        val rows = ArrayList<String>()
        val version = scan(reader, key) { rows.add(it) }
        return Result(version, rows)
    }

    /**
     * The top-level "version" string, and [onRow] for the text of every object in
     * the top-level array named [key], in order. Anything else is skipped.
     */
    fun scan(reader: Reader, key: String, onRow: (String) -> Unit): String? {
        var version: String? = null
        var depth = 0
        // The last string closed at depth 1: a key or a value.
        var last: String? = null
        var expectVersion = false
        var inArray = false
        var inString = false
        var escaped = false
        // The row being read, or the top-level string being read.
        val text = StringBuilder(4096)
        var inRow = false
        val buf = CharArray(1 shl 14)
        while (true) {
            val n = reader.read(buf)
            if (n < 0) break
            // What of this buffer belongs to the row or string that is open.
            var from = 0
            for (i in 0 until n) {
                val ch = buf[i]
                if (inString) {
                    if (escaped) {
                        escaped = false
                    } else if (ch == '\\') {
                        escaped = true
                    } else if (ch == '"') {
                        inString = false
                        if (!inRow && depth == 1) {
                            text.append(buf, from, i - from)
                            last = text.toString()
                            text.setLength(0)
                            if (expectVersion) {
                                version = last
                                expectVersion = false
                            }
                        }
                    }
                    continue
                }
                when (ch) {
                    '"' -> {
                        inString = true
                        if (!inRow && depth == 1) from = i + 1
                    }
                    ':' -> if (!inRow && depth == 1) {
                        expectVersion = last == "version"
                        inArray = last == key
                    }
                    '{' -> {
                        if (!inRow && inArray && depth == 2) {
                            inRow = true
                            from = i
                        }
                        depth++
                    }
                    '[' -> depth++
                    '}' -> {
                        depth--
                        if (inRow && depth == 2) {
                            text.append(buf, from, i - from + 1)
                            onRow(text.toString())
                            text.setLength(0)
                            inRow = false
                        }
                    }
                    ']' -> {
                        depth--
                        if (depth == 1) inArray = false
                    }
                    ',' -> if (depth == 1) {
                        expectVersion = false
                        inArray = false
                    }
                }
            }
            if (inRow || (inString && depth == 1)) text.append(buf, from, n - from)
        }
        return version
    }
}
