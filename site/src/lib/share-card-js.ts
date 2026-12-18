// THE SHARE CARD ON THE WEBSITE: your photograph of a tree with its name, its
// place and our mark on it, the picture "Share your photo" sends beside the
// link (Hidde, 2026-12-18). The twin of ios Kit/ShareCard.swift and android
// ui/ShareCard.kt; the numbers of all three live in data/share-card.json.
//
// CONVENTION: Strava's share card, the words on the picture and the mark once
// at the foot (CONVENTIONS.md "Sharing something you made that has no page").
import fs from "node:fs";
import path from "node:path";

const { _note, ...SPEC } = JSON.parse(fs.readFileSync(path.join(process.cwd(), "../data/share-card.json"), "utf8"));

/** window.atShareCard(photoBlob, name, place) -> Promise of a JPEG Blob. */
export const SHARE_CARD_JS = `
<script>
(function() {
  var S = ${JSON.stringify(SPEC)};
  function load(src) {
    return new Promise(function(ok, no) {
      var i = new Image();
      i.onload = function() { ok(i); };
      i.onerror = no;
      i.src = src;
    });
  }
  // The fewest lines that fit, then as even as those lines can be, so a name
  // never leaves one word alone on its last line.
  function breakLines(c, words, width) {
    var lines = [], line = '';
    words.forEach(function(w) {
      var next = line ? line + ' ' + w : w;
      if (line && c.measureText(next).width > width) { lines.push(line); line = w; } else line = next;
    });
    if (line) lines.push(line);
    return lines;
  }
  function balanced(c, text, width) {
    // Japanese has no spaces to break on: any letter will do.
    var words = text.trim().split(/\\s+/);
    if (words.length === 1 && c.measureText(text).width > width) {
      var out = [], run = '';
      text.split('').forEach(function(ch) {
        if (run && c.measureText(run + ch).width > width) { out.push(run); run = ch; } else run += ch;
      });
      out.push(run);
      return out;
    }
    var best = breakLines(c, words, width), n = best.length;
    for (var w = width - 20; w > width / 3; w -= 20) {
      var t = breakLines(c, words, w);
      if (t.length > n || t.some(function(l) { return c.measureText(l).width > w; })) break;
      best = t;
    }
    return best;
  }
  window.atShareCard = function(blob, name, place) {
    var src = URL.createObjectURL(blob);
    var fonts = document.fonts
      ? Promise.all([document.fonts.load('700 86px Gabarito', name), document.fonts.load('400 50px Gabarito', place + ' ancienttrees.app')]).catch(function() {})
      : Promise.resolve();
    return Promise.all([load(src), load('/icon-512.png'), fonts]).then(function(got) {
      var photo = got[0], icon = got[1];
      var pw = photo.naturalWidth, ph = photo.naturalHeight;
      var ratio = Math.min(S.max_ratio, Math.max(S.min_ratio, pw / ph));
      var W = Math.round(ratio >= 1 ? S.short * ratio : S.short);
      var H = Math.round(ratio >= 1 ? S.short : S.short / ratio);
      var el = document.createElement('canvas');
      el.width = W; el.height = H;
      var c = el.getContext('2d');
      c.imageSmoothingQuality = 'high';
      var k = Math.max(W / pw, H / ph);
      c.drawImage(photo, (W - pw * k) / 2, (H - ph * k) / 2, pw * k, ph * k);

      var face = 'Gabarito, system-ui, sans-serif', inner = W - 2 * S.pad, scale = 1, lines;
      while (true) {
        c.font = '700 ' + S.name_size * scale + 'px ' + face;
        lines = balanced(c, name, inner);
        if (lines.length <= S.name_lines && lines.every(function(l) { return c.measureText(l).width <= inner; })) break;
        if (scale <= S.name_min_scale) { lines = lines.slice(0, S.name_lines); break; }
        scale -= 0.05;
      }
      var nameLine = S.name_line * scale;
      var markTop = H - S.pad - S.icon;
      var placeTop = markTop - S.mark_gap - (place ? S.place_line : 0);
      var nameTop = placeTop - (place ? S.place_gap : 0) - lines.length * nameLine;

      // Darker from above the name down: the words need a ground on a white
      // sky as much as on a dark hedge, and the rest stays the photograph.
      var top = Math.max(0, nameTop - S.shade_above);
      var g = c.createLinearGradient(0, top, 0, H);
      g.addColorStop(0, 'rgba(0,0,0,0)');
      // A soft start: a straight line from nothing shows as an edge in a white sky.
      g.addColorStop((nameTop - top) / (H - top) / 2, 'rgba(0,0,0,' + S.shade_halfway + ')');
      g.addColorStop((nameTop - top) / (H - top), 'rgba(0,0,0,' + S.shade_at_name + ')');
      g.addColorStop(1, 'rgba(0,0,0,' + S.shade_at_foot + ')');
      c.fillStyle = g;
      c.fillRect(0, top, W, H - top);

      c.fillStyle = '#fff';
      c.textBaseline = 'middle';
      lines.forEach(function(l, i) { c.fillText(l, S.pad, nameTop + (i + 0.5) * nameLine); });
      if (place) {
        c.font = '400 ' + S.place_size + 'px ' + face;
        c.fillText(place, S.pad, placeTop + S.place_line / 2, inner);
      }
      c.font = '400 ' + S.address_size + 'px ' + face;
      c.fillText('ancienttrees.app', S.pad + S.icon + S.icon_gap, markTop + S.icon / 2);
      c.save();
      c.beginPath();
      var x = S.pad, y = markTop, s = S.icon, r = S.icon_radius;
      c.moveTo(x + r, y);
      c.arcTo(x + s, y, x + s, y + s, r); c.arcTo(x + s, y + s, x, y + s, r);
      c.arcTo(x, y + s, x, y, r); c.arcTo(x, y, x + s, y, r);
      c.closePath(); c.clip();
      c.drawImage(icon, x, y, s, s);
      c.restore();
      URL.revokeObjectURL(src);
      return new Promise(function(ok, no) {
        el.toBlob(function(b) { if (b) ok(b); else no(new Error('card')); }, 'image/jpeg', 0.9);
      });
    });
  };
})();
</script>`;
