// The trees as read, kept as a compact binary file so the next launch does not
// read 11.5 MB of JSON again (seconds on a slow phone, where the iPhone opens at
// once). Our own catalogue only, nobody's data ("device" in
// data/cross-device.json), keyed on the file it was read from: a new download or
// a new app build makes a new key and the snapshot is simply written again.
// Anything unexpected while reading it means "no snapshot", never an error.

package app.ancienttrees.feed

import java.io.BufferedInputStream
import java.io.BufferedOutputStream
import java.io.DataInputStream
import java.io.DataOutputStream
import java.io.File

object Snapshot {
    // "ATS3"; bump when Tree changes shape. ATS3 (2026-11-16): Photo.sighting, which
    // ATS2 dropped, so after a restart New from visitors lost the visitor's photo.
    // ATS4 (2026-11-18): Photo.width and height, the shape of a tile on New from
    // visitors' See all. ATS5 (2026-11-26): Photo.by, the reader's photograph by the
    // server's name for it, which ATS4 dropped, so after a restart a tree page could
    // not ask whose a visitor's photograph was (the round trip test had been red
    // since 11-25).
    // ATS6 (2026-11-30): sid and seen on a tree a reader added (Edit tree's Pending).
    // ATS7 (2026-12-16): titles, the tree's name per language, which ATS6 dropped, so after
    // the first start a Dutch phone read every title in English again.
    // ATS8 (2026-12-16): height, the age as the page writes it, and the address.
    // ATS9 (2026-12-18): Photo.like, the heart of one picture.
    // ATSA (2026-12-18): ageMissing, the Add spot's age.
    private const val MAGIC = 0x41545341

    fun write(file: File, key: String, version: String, trees: List<Tree>) {
        val tmp = File(file.path + ".tmp")
        runCatching {
            file.parentFile?.mkdirs()
            DataOutputStream(BufferedOutputStream(tmp.outputStream(), 1 shl 16)).use { o ->
                o.writeInt(MAGIC)
                o.str(key)
                o.str(version)
                o.writeInt(trees.size)
                for (t in trees) o.tree(t)
            }
            tmp.renameTo(file)
        }.onFailure { tmp.delete() }
    }

    /** The trees, or null when there is no snapshot for [key]. */
    fun read(file: File, key: String): Pair<String, List<Tree>>? = runCatching {
        if (!file.exists()) return null
        DataInputStream(BufferedInputStream(file.inputStream(), 1 shl 16)).use { i ->
            if (i.readInt() != MAGIC) return null
            if (i.str() != key) return null
            val version = i.str()
            val n = i.readInt()
            val out = ArrayList<Tree>(n)
            repeat(n) { out.add(i.tree()) }
            version to out
        }
    }.getOrNull()

    private fun DataOutputStream.str(s: String) {
        val b = s.toByteArray(Charsets.UTF_8)
        writeInt(b.size)
        write(b)
    }

    private fun DataInputStream.str(): String {
        val b = ByteArray(readInt())
        readFully(b)
        return String(b, Charsets.UTF_8)
    }

    private fun DataOutputStream.opt(s: String?) {
        writeBoolean(s != null)
        if (s != null) str(s)
    }

    private fun DataInputStream.opt(): String? = if (readBoolean()) str() else null

    private fun DataOutputStream.optInt(v: Int?) {
        writeBoolean(v != null)
        if (v != null) writeInt(v)
    }

    private fun DataInputStream.optInt(): Int? = if (readBoolean()) readInt() else null

    private fun DataOutputStream.photo(p: Photo) {
        str(p.url); opt(p.license); opt(p.attribution); opt(p.attributionShort); opt(p.thumb); opt(p.hero)
        writeByte(when (p.creditRequired) { null -> 0; false -> 1; true -> 2 })
        opt(p.creditLine); opt(p.creditUrl)
        writeBoolean(p.frame != null)
        p.frame?.let { writeDouble(it) }
        opt(p.season)
        optInt(p.takenMonth)
        opt(p.sighting)
        optInt(p.width); optInt(p.height)
        opt(p.by)
        opt(p.like)
    }

    private fun DataInputStream.photo(): Photo {
        val url = str()
        val license = opt()
        val attribution = opt()
        val short = opt()
        val thumb = opt()
        val hero = opt()
        val credit = when (readByte().toInt()) { 1 -> false; 2 -> true; else -> null }
        val line = opt()
        val curl = opt()
        val frame = if (readBoolean()) readDouble() else null
        val season = opt()
        val taken = optInt()
        val sighting = opt()
        val width = optInt()
        val height = optInt()
        return Photo(url, license, attribution, short, thumb, hero, credit, line, curl, frame, season, taken,
            sighting = sighting, by = opt(), like = opt(), width = width, height = height)
    }

    private fun DataOutputStream.tree(t: Tree) {
        str(t.id); str(t.name)
        writeInt(t.titles.size)
        for ((lang, title) in t.titles) { str(lang); str(title) }
        str(t.species); opt(t.age); opt(t.ageShort)
        optInt(t.ageMin); optInt(t.ageMax)
        writeByte(when (t.highlight) { null -> 0; false -> 1; true -> 2 })
        optInt(t.highlightRank)
        writeDouble(t.lat); writeDouble(t.lng)
        str(t.city); str(t.citySlug); str(t.country); str(t.neighbourhood); str(t.access)
        writeBoolean(t.paidEntry)
        str(t.transport); str(t.story)
        writeInt(t.storyLatin.size)
        for (r in t.storyLatin) { writeInt(r.first); writeInt(r.last) }
        str(t.howToRecognise); str(t.url)
        writeBoolean(t.precision == Precision.CONFIRMED)
        writeBoolean(t.photo != null)
        t.photo?.let { photo(it) }
        writeInt(t.saves)
        writeBoolean(t.mini)
        writeInt(t.photos.size)
        for (p in t.photos) photo(p)
        writeBoolean(t.seasonal)
        writeInt(t.bestMonths.size)
        for (m in t.bestMonths) writeInt(m)
        opt(t.seasonKey)
        optInt(t.girthCm)
        optInt(t.heightCm); opt(t.ageFact); opt(t.ageWords); opt(t.address); writeBoolean(t.ageMissing)
        opt(t.sid)
        writeBoolean(t.seen != null)
        t.seen?.let { s ->
            opt(s.name); opt(s.species); opt(s.age); optInt(s.girthCm)
            writeBoolean(s.lat != null); writeDouble(s.lat ?: 0.0)
            writeBoolean(s.lng != null); writeDouble(s.lng ?: 0.0)
        }
    }

    private fun DataInputStream.tree(): Tree {
        val id = str()
        val name = str()
        val titles = List(readInt()) { str() to str() }.toMap()
        val species = str()
        val age = opt()
        val ageShort = opt()
        val ageMin = optInt()
        val ageMax = optInt()
        val highlight = when (readByte().toInt()) { 1 -> false; 2 -> true; else -> null }
        val rank = optInt()
        val lat = readDouble()
        val lng = readDouble()
        val city = str()
        val citySlug = str()
        val country = str()
        val neighbourhood = str()
        val access = str()
        val paid = readBoolean()
        val transport = str()
        val story = str()
        val latin = List(readInt()) { readInt()..readInt() }
        val recognise = str()
        val url = str()
        val precision = if (readBoolean()) Precision.CONFIRMED else Precision.APPROXIMATE
        val photo = if (readBoolean()) photo() else null
        val saves = readInt()
        val mini = readBoolean()
        val photos = List(readInt()) { photo() }
        val seasonal = readBoolean()
        val months = List(readInt()) { readInt() }
        return Tree(
            id = id, name = name, titles = titles, species = species, age = age, ageShort = ageShort,
            ageMin = ageMin, ageMax = ageMax, highlight = highlight, highlightRank = rank,
            lat = lat, lng = lng, city = city, citySlug = citySlug, country = country,
            neighbourhood = neighbourhood, access = access, paidEntry = paid, transport = transport,
            story = story, storyLatin = latin, howToRecognise = recognise, url = url,
            precision = precision, photo = photo, saves = saves, mini = mini, photos = photos,
            seasonal = seasonal, bestMonths = months, seasonKey = opt(), girthCm = optInt(),
            heightCm = optInt(), ageFact = opt(), ageWords = opt(), address = opt(), ageMissing = readBoolean(),
            sid = opt(),
            seen = if (readBoolean()) {
                val n = opt(); val sp = opt(); val a = opt(); val g = optInt()
                val la = readBoolean().let { has -> readDouble().takeIf { has } }
                val ln = readBoolean().let { has -> readDouble().takeIf { has } }
                Tree.Seen(n, sp, a, g, la, ln)
            } else null,
        )
    }
}
