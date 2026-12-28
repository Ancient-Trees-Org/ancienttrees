// Turning a phone's photograph into something we can send, once.
//
// Extracted from account/settings.astro on 2026-09-23, when a second place
// needed it: a reader adding a photograph of a tree. A second copy of this
// would have drifted inside a fortnight, and the corpus has the scar to prove
// it (a Wikimedia bucket table hand-ported into Swift, asking for a width the
// server does not serve).
//
// UPRIGHT, asked for rather than hoped for. A phone writes the orientation in
// an EXIF tag and leaves the pixels sideways, which is the same trap
// sightings_publish.py rotates out of reader photographs on the other end.
// createImageBitmap is told to apply it; the <img> fallback exists only for a
// browser with no createImageBitmap at all.
//
// The re-encode drops every other EXIF tag with it, including where the
// photograph was taken. That is a real loss and it is the right trade here:
// stripping a stranger's location out of a file they hand us is what a site
// should do by default, and the one place a geotag would have been useful,
// deciding which of two trunks a picture shows, is answered by which page the
// person was standing on when they pressed the button.
import { switchOn } from "./switches";

export const DOWNSIZE_JS = `
<script>
// A SCREENSHOT OF A PHOTOGRAPH (Hidde, 2026-12-20). Two opposite edges carry plain
// bands of one colour; the photograph is the longest stretch between them, so an
// album's buttons and thumbnails go with the bands. Read on a 100 by 200 copy.
// [x, y, w, h] of the photograph, or null. Written four times because a picture is
// looked at before it leaves the device: scripts/photo_checks.py photo_between_bands()
// is the reference, with ScreenshotBars.swift and ScreenshotBars.kt.
window.atPhotoBetweenBands = function(c) {
  function look(turned) {
    var W = 100, H = 200, s = document.createElement("canvas");
    s.width = W; s.height = H;
    var g = s.getContext("2d", { willReadFrequently: true });
    if (turned) { g.setTransform(0, 1, 1, 0, 0, 0); g.drawImage(c, 0, 0, H, W); }
    else g.drawImage(c, 0, 0, W, H);
    var px = g.getImageData(0, 0, W, H).data, flat = [], mean = [], y, i, k;
    for (y = 0; y < H; y++) {
      var m = [], worst = 0;
      for (k = 0; k < 3; k++) {
        var sum = 0, sq = 0, n = W - 4;
        for (i = 2; i < W - 2; i++) { var v = px[(y * W + i) * 4 + k]; sum += v; sq += v * v; }
        m.push(sum / n); worst = Math.max(worst, sq / n - (sum / n) * (sum / n));
      }
      mean.push(m); flat.push(worst < 1.5);
    }
    function apart(a, b) { return Math.max(Math.abs(a[0] - b[0]), Math.abs(a[1] - b[1]), Math.abs(a[2] - b[2])); }
    var top = null, bottom = null;
    for (i = 0; i < 12; i++) {
      if (!top && flat[i]) top = mean[i];
      if (!bottom && flat[H - 1 - i]) bottom = mean[H - 1 - i];
    }
    if (!top || !bottom || apart(top, bottom) >= 10) return null;
    var from = 0, to = 0, start = 0, run = 0, bands = 0;
    for (y = 0; y <= H; y++) {
      var band = y < H && flat[y] && apart(mean[y], top) < 10;
      if (band) bands++;
      if (band || y === H) {
        run++;
        if (run === 3 || y === H) { var end = y - run + 1; if (end - start > to - from) { from = start; to = end; } }
      } else { if (run >= 3) start = y; run = 0; }
    }
    if (from < 5 || H - to < 5 || to - from < 40 || bands < 10) return null;
    return [(from + 1) / H, (to - 1) / H];
  }
  try {
    var r = look(false);
    if (r) return [0, Math.round(r[0] * c.height), c.width, Math.round((r[1] - r[0]) * c.height)];
    r = look(true);
    return r && [Math.round(r[0] * c.width), 0, Math.round((r[1] - r[0]) * c.width), c.height];
  } catch (e) { return null; }
};
// The one question for everything chosen together: pictures that arrive while the
// sheet is open share its answer. Closing it any other way than Yes is a no.
(function() {
  var waiting = [];
  window.atAskOwnPhoto = function(done) {
    var d = document.getElementById("own-photo");
    if (!d || !d.showModal) { done(true); return; }
    waiting.push(done);
    if (d.open) return;
    var yes = false;
    d.querySelector("[data-own-yes]").onclick = function() { yes = true; d.close(); };
    d.querySelector("[data-own-no]").onclick = function() { d.close(); };
    d.addEventListener("close", function() {
      var w = waiting; waiting = [];
      w.forEach(function(f) { f(yes); });
    }, { once: true });
    d.showModal();
  };
})();
// done(blob or null, why). With tree set, a screenshot is asked about first:
// "not-theirs" is their no, and it is no error.
window.atDownsize = function(file, maxEdge, done, tree) {
  function draw(src, w, h, release) {
    var side = Math.max(w, h), scale = side > maxEdge ? maxEdge / side : 1;
    var c = document.createElement("canvas");
    c.width = Math.round(w * scale);
    c.height = Math.round(h * scale);
    c.getContext("2d").drawImage(src, 0, 0, c.width, c.height);
    if (release) release();
    function send(x) {
      x.toBlob(function(b) {
        // Only the whole photograph has a large twin: one cut out of a screenshot is all there is.
        if (b && x === c && maxEdge < 3000 && side >= 2000) b.atLarge = file;
        done(b);
      }, "image/jpeg", 0.8);
    }
    var r = tree && window.atPhotoBetweenBands(c);
    if (!r) { send(c); return; }
    window.atAskOwnPhoto(function(yes) {
      if (!yes) { done(null, "not-theirs"); return; }
      var t = document.createElement("canvas");
      t.width = r[2]; t.height = r[3];
      t.getContext("2d").drawImage(c, r[0], r[1], r[2], r[3], 0, 0, r[2], r[3]);
      send(t);
    });
  }
  if (window.createImageBitmap) {
    createImageBitmap(file, { imageOrientation: "from-image" })
      .then(function(bm) { draw(bm, bm.width, bm.height, function() { bm.close(); }); })
      .catch(function() { done(null); });
    return;
  }
  var img = new Image(), url = URL.createObjectURL(file);
  img.onload = function() {
    draw(img, img.naturalWidth, img.naturalHeight, function() { URL.revokeObjectURL(url); });
  };
  img.onerror = function() { URL.revokeObjectURL(url); done(null); };
  img.src = url;
};
// A LARGE COPY BESIDE IT, as the apps keep one (Hidde, 2026-12-28: "Waarom zetten
// we het niet gewoon aan voor al onze accounts overal?"; Kit/LargePhotos.swift).
// Called once the small file has landed, at the same path in the private bucket
// sightings-large (supabase/large-photos.sql). Nobody waits for it and a failure
// says nothing. Not over mobile data, where the browser tells us so.
window.atSendLarge = function(blob, path, base, key, token) {
  var file = blob && blob.atLarge, net = navigator.connection || {};
  if (!file || !${switchOn("large_photos")} || net.saveData || net.type === "cellular") return;
  blob.atLarge = null;
  window.atDownsize(file, 3000, function(big) {
    if (big) fetch(base + "/storage/v1/object/sightings-large/" + path, {
      method: "POST", body: big,
      headers: { "apikey": key, "Authorization": "Bearer " + token, "Content-Type": "image/jpeg", "x-upsert": "true" }
    }).catch(function() {});
  });
};
// THE DAY IT WAS TAKEN, read before the re-encode above throws the EXIF away
// (Hidde, 2026-11-19: "het gat dat de tijd niet wordt opgeslagen van input").
// The apps send the photograph's own date; the website sent none, so a summer
// picture uploaded in November was filed under autumn on the tree page. Only
// DateTimeOriginal (or the camera's DateTime) is read, never the GPS block,
// and a file without one gives null: the server then keeps the upload moment
// and the row's note says so. done(iso or null), never throws.
window.atPhotoDate = function(file, done) {
  function fin(v) { try { done(v); } catch (e) {} }
  if (!file || !file.slice || !window.DataView) return fin(null);
  var reader = new FileReader();
  reader.onerror = function() { fin(null); };
  reader.onload = function() {
    try {
      var v = new DataView(reader.result), n = v.byteLength, o = 2;
      if (n < 4 || v.getUint16(0) !== 0xFFD8) return fin(null);
      while (o + 4 < n) {
        var mark = v.getUint16(o), size = v.getUint16(o + 2);
        if (mark === 0xFFE1 && v.getUint32(o + 4) === 0x45786966) {
          var t = o + 10, le = v.getUint16(t) === 0x4949;
          var u16 = function(p) { return v.getUint16(p, le); };
          var u32 = function(p) { return v.getUint32(p, le); };
          var text = function(p) { var s = ''; for (var k = 0; k < 19 && p + k < n; k++) s += String.fromCharCode(v.getUint8(p + k)); return s; };
          var scan = function(ifd, want) {
            var found = {}, c = u16(ifd);
            for (var i = 0; i < c; i++) {
              var e = ifd + 2 + i * 12, tag = u16(e);
              if (want.indexOf(tag) >= 0) found[tag] = u32(e + 8);
            }
            return found;
          };
          var top = scan(t + u32(t + 4), [0x8769, 0x0132]);
          var raw = null;
          if (top[0x8769]) { var ex = scan(t + top[0x8769], [0x9003]); if (ex[0x9003]) raw = text(t + ex[0x9003]); }
          if (!raw && top[0x0132]) raw = text(t + top[0x0132]);
          var m = raw && raw.match(/^(\\d{4}):(\\d{2}):(\\d{2}) (\\d{2}):(\\d{2}):(\\d{2})/);
          if (!m) return fin(null);
          var y = +m[1], mo = +m[2];
          if (y < 1990 || mo < 1 || mo > 12) return fin(null);
          var iso = m[1] + '-' + m[2] + '-' + m[3] + 'T' + m[4] + ':' + m[5] + ':' + m[6];
          if (Date.parse(iso) > Date.now() + 86400000) return fin(null);
          return fin(iso);
        }
        if ((mark & 0xFF00) !== 0xFF00 || mark === 0xFFDA) break;
        o += 2 + size;
      }
      fin(null);
    } catch (e) { fin(null); }
  };
  reader.readAsArrayBuffer(file.slice(0, 262144));
};
</script>
`;
