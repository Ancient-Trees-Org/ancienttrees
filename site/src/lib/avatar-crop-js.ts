// "Move and Scale" for a profile picture on the website, after it is picked
// (ios Screens/AvatarCropper.swift, android ui/AvatarCropper.kt).
//
// THE CONVENTION (Hidde, 2026-12-14, "bouw dit na", after an Android tester wrote
// "ik wil mijn profielfoto kunnen inzoomen of uitsnijden"; CONVENTIONS.md
// "Cropping a profile picture"): WhatsApp, Instagram and Apple's photo picker with
// editing on show the picked photo under a circle, the rest dimmed; drag to move,
// pinch (or the wheel on a computer) to zoom, never a gap inside the circle.
// Cancel keeps nothing, Choose keeps the square behind the circle, 512 pixels.
//
// window.atAvatarCrop(blob, done): done(jpegBlob) on Choose, done(null) on Cancel.
// The arithmetic is the apps' (Kit/AvatarCrop.swift, AvatarCrop in AvatarCropper.kt),
// same numbers, same names.
export const AVATAR_CROP_JS = `
<script>
(function() {
  var MAX_ZOOM = 4;
  function scale(w, h, d, zoom) { return d / Math.max(1, Math.min(w, h)) * Math.min(Math.max(zoom, 1), MAX_ZOOM); }
  function clamp(ox, oy, w, h, d, zoom) {
    var k = scale(w, h, d, zoom);
    var mx = Math.max(0, (w * k - d) / 2), my = Math.max(0, (h * k - d) / 2);
    return [Math.min(Math.max(ox, -mx), mx), Math.min(Math.max(oy, -my), my)];
  }
  function rect(w, h, d, zoom, ox, oy) {
    var k = scale(w, h, d, zoom), o = clamp(ox, oy, w, h, d, zoom), side = d / k;
    return { left: w / 2 - o[0] / k - side / 2, top: h / 2 - o[1] / k - side / 2, side: side };
  }
  window.atAvatarCropMath = { scale: scale, clamp: clamp, rect: rect };

  window.atAvatarCrop = function(blob, done) {
    var url = URL.createObjectURL(blob);
    var img = new Image();
    img.onerror = function() { URL.revokeObjectURL(url); done(null); };
    img.onload = function() {
      var w = img.naturalWidth, h = img.naturalHeight;
      var dlg = document.createElement('dialog');
      dlg.className = 'avatar-crop';
      dlg.setAttribute('aria-label', 'Move and Scale');
      dlg.style.cssText = 'position:fixed;inset:0;width:100vw;height:100dvh;max-width:none;max-height:none;margin:0;padding:0;border:0;background:#000;overflow:hidden;touch-action:none;user-select:none';
      var css = '.avatar-crop img{position:absolute;left:50%;top:50%;max-width:none;pointer-events:none}' +
        '.avatar-crop-ring{position:absolute;left:50%;top:50%;border-radius:50%;border:1px solid rgba(255,255,255,.9);box-shadow:0 0 0 200vmax rgba(0,0,0,.55);pointer-events:none}' +
        '.avatar-crop-h{position:absolute;top:16px;left:0;right:0;margin:0;text-align:center;color:#fff;font:600 17px/1.3 system-ui,sans-serif}' +
        '.avatar-crop-foot{position:absolute;left:0;right:0;bottom:12px;display:flex;justify-content:space-between;padding:0 12px}' +
        '.avatar-crop-foot button{min-height:44px;padding:0 12px;background:none;border:0;color:#fff;font:17px system-ui,sans-serif;cursor:pointer}' +
        '.avatar-crop-foot .avatar-crop-choose{font-weight:600}';
      dlg.innerHTML = '<style>' + css + '</style>' +
        '<img alt="" draggable="false">' +
        '<div class="avatar-crop-ring"></div>' +
        '<p class="avatar-crop-h">Move and Scale</p>' +
        '<div class="avatar-crop-foot">' +
          '<button type="button" class="avatar-crop-cancel">Cancel</button>' +
          '<button type="button" class="avatar-crop-choose">Choose</button>' +
        '</div>';
      document.body.appendChild(dlg);
      var pic = dlg.querySelector('img'), ring = dlg.querySelector('.avatar-crop-ring');
      pic.src = url;
      var zoom = 1, ox = 0, oy = 0, d = 300;
      function paint() {
        d = Math.max(120, Math.min(window.innerWidth - 32, window.innerHeight - 220));
        var c = clamp(ox, oy, w, h, d, zoom); ox = c[0]; oy = c[1];
        var k = scale(w, h, d, zoom);
        pic.style.width = (w * k) + 'px';
        pic.style.height = (h * k) + 'px';
        pic.style.transform = 'translate(calc(-50% + ' + ox + 'px), calc(-50% + ' + oy + 'px))';
        ring.style.width = ring.style.height = d + 'px';
        ring.style.transform = 'translate(-50%, -50%)';
      }
      // Drag with one pointer, pinch with two, the wheel on a computer.
      var pts = {}, lastDist = 0, lastX = 0, lastY = 0;
      function count() { return Object.keys(pts).length; }
      function mid() { var a = Object.values(pts); return a.length ? { x: a.reduce(function(s, p) { return s + p.x; }, 0) / a.length, y: a.reduce(function(s, p) { return s + p.y; }, 0) / a.length } : { x: 0, y: 0 }; }
      function dist() { var a = Object.values(pts); return a.length < 2 ? 0 : Math.hypot(a[0].x - a[1].x, a[0].y - a[1].y); }
      dlg.addEventListener('pointerdown', function(e) {
        if (e.target.closest('button')) return;
        dlg.setPointerCapture(e.pointerId);
        pts[e.pointerId] = { x: e.clientX, y: e.clientY };
        var m = mid(); lastX = m.x; lastY = m.y; lastDist = dist();
      });
      dlg.addEventListener('pointermove', function(e) {
        if (!pts[e.pointerId]) return;
        pts[e.pointerId] = { x: e.clientX, y: e.clientY };
        var m = mid();
        ox += m.x - lastX; oy += m.y - lastY; lastX = m.x; lastY = m.y;
        if (count() > 1) { var nd = dist(); if (lastDist > 0) zoom = Math.min(Math.max(zoom * nd / lastDist, 1), MAX_ZOOM); lastDist = nd; }
        paint();
      });
      function up(e) { delete pts[e.pointerId]; var m = mid(); lastX = m.x; lastY = m.y; lastDist = dist(); }
      dlg.addEventListener('pointerup', up);
      dlg.addEventListener('pointercancel', up);
      dlg.addEventListener('wheel', function(e) {
        e.preventDefault();
        zoom = Math.min(Math.max(zoom * Math.exp(-e.deltaY / 400), 1), MAX_ZOOM);
        paint();
      }, { passive: false });
      window.addEventListener('resize', paint);
      function close(result) {
        window.removeEventListener('resize', paint);
        dlg.close(); dlg.remove(); URL.revokeObjectURL(url);
        done(result);
      }
      dlg.addEventListener('cancel', function(e) { e.preventDefault(); close(null); });
      dlg.querySelector('.avatar-crop-cancel').addEventListener('click', function() { close(null); });
      dlg.querySelector('.avatar-crop-choose').addEventListener('click', function() {
        var r = rect(w, h, d, zoom, ox, oy), side = Math.min(512, Math.max(1, Math.round(r.side)));
        var c = document.createElement('canvas');
        c.width = c.height = side;
        c.getContext('2d').drawImage(img, r.left, r.top, r.side, r.side, 0, 0, side, side);
        c.toBlob(function(b) { close(b); }, 'image/jpeg', 0.8);
      });
      if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', '');
      paint();
    };
    img.src = url;
  };
})();
</script>
`;
