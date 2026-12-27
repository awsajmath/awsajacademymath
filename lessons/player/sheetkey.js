/* Answer key view of a lesson's student sheet or Extra Practice page (Tim, 17 Dec: answer keys and printouts for every
   student sheet; card: key page, print from the browser). lessons/_kit/add_keys.py puts the answers in each sheet.html and
   extra.html (<script id="aw-key">). Without ?key in the address this file does nothing, so the student page is unchanged.
   With ?key: the header says TEACHER ANSWER KEY (no Name/Date lines), each problem gets its answer in red at the
   bottom of its box (a warm-up calculation box: under its question), and a bar (not printed) gives Print or save as PDF
   and the lesson's other keys: Student sheet, Extra Practice, Homework (the paper player's key view). */
(function () {
  if (!/[?&]key\b/.test(location.search)) return;
  var el = document.getElementById('aw-key'); if (!el) return;
  var D; try { D = JSON.parse(el.textContent); } catch (e) { return; }
  var RED = '#B3261E', here = /extra\.html$/i.test(location.pathname) ? 'extra' : 'sheet';
  var css = document.createElement('style');
  css.textContent =
    '.cell{position:relative}' +
    '.awk{position:relative;margin:1mm 1.4mm 1.2mm;z-index:3;color:' + RED + ';background:#FDECEA;border:.5mm solid ' + RED + ';' +
    'border-radius:2mm;padding:.7mm 2mm;font:800 4.4mm/1.2 Lexend,Andika,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}' +
    '.awk.m{font-size:3.7mm}.awk.l{font-size:3.1mm}' +
    '.cband + .cgrid > .awk{margin:1.2mm 1.4mm 0}' +
    '.awk.ov{position:absolute;left:1.6mm;right:1.6mm;bottom:1.4mm;margin:0;box-shadow:0 0 0 1mm rgba(255,255,255,.85)}' +
    '.awkey .cell > .vis, .awkey .cell > .ans{zoom:.86}.awkey .wcell > .vis{zoom:.8}' +
    '.awkey .page{contain:size}' +   // printed as one whole piece, so the boxes print the way they were fitted on the screen (an answer lay over the next problem)
    '.awk-h{color:' + RED + ';font:800 4.2mm Lexend,Andika,sans-serif;letter-spacing:.04em}' +
    '#awk-bar{position:sticky;top:0;z-index:50;display:flex;flex-wrap:wrap;gap:8px;align-items:center;padding:8px 12px;background:#FBF7EF;' +
    'border-bottom:1px solid #D6CDBD;font:15px Archivo,Lexend,sans-serif;color:#1A1614}' +
    '#awk-bar a,#awk-bar button{display:inline-flex;align-items:center;min-height:40px;padding:0 14px;border-radius:10px;border:1px solid #D6CDBD;' +
    'background:#fff;color:#1A1614;font:600 15px Archivo,Lexend,sans-serif;text-decoration:none;cursor:pointer}' +
    '#awk-bar .p{background:#1A1614;color:#FBF7EF;border-color:#1A1614}' +
    '#awk-bar .on{border:2px solid ' + RED + ';color:' + RED + ';font-weight:800}' +
    '#awk-bar b{color:' + RED + ';margin-right:4px}' +
    '@media print{#awk-bar{display:none!important}}';
  document.head.appendChild(css);
  // the page is taller than its paper, or a box is taller than its row
  function over(pb) {
    return pb.scrollHeight > pb.clientHeight + 2 || [].some.call(pb.querySelectorAll('.row'), function (r) { var b = r.getBoundingClientRect().bottom + 3;
      return [].some.call(r.children, function (c) { return c.getBoundingClientRect().bottom > b; }); });
  }
  // no room under the problem (the box or the page would spill): lay the answer over the bottom of its box instead, and
  // make the problem smaller until the answer covers none of it. A page taller than its paper in the browser is made to fit.
  function fitAll() {
    document.querySelectorAll('.pbody').forEach(function (pb) {
      var as = pb.querySelectorAll('.awk'), bl = pb.querySelectorAll('.blk'), z;
      as.forEach(function (a) { a.style.display = 'none'; });
      var hs = [].map.call(bl, function (b) { return Math.min(parseFloat(b.style.height) || 0, pb.clientHeight); });
      var zoom = function (v) { bl.forEach(function (b, i) { b.style.zoom = v; if (hs[i]) b.style.height = hs[i] / v + 'px'; }); };
      var tall = pb.scrollHeight > pb.clientHeight + 2;
      for (z = .97; z > .6 && over(pb); z -= .03) zoom(z);
      if (!tall && z < .97 && over(pb)) zoom(1);      // smaller does not help here: leave it as it was
      as.forEach(function (a) { a.style.display = ''; });
    });
    document.querySelectorAll('.awk').forEach(function (a) { var c = a.closest('[data-q]'), r = a.getBoundingClientRect(), b = c.getBoundingClientRect();
      if (r.bottom > b.bottom + 1 || c.scrollHeight > c.clientHeight + 2 || low(a.parentElement, a) > r.top + 4) a.classList.add('ov'); });
    document.querySelectorAll('.pbody').forEach(function (pb) {
      for (var i = 0; i < 2; i++) { if (over(pb)) pb.querySelectorAll('.awk:not(.ov)').forEach(function (a) { a.classList.add('ov'); }); pb.querySelectorAll('.awk.ov').forEach(clear); } });
  }
  // the lowest word, picture or answer box beside this answer
  function low(box, a) {
    var y = 0, w = document.createTreeWalker(box, NodeFilter.SHOW_TEXT), n, r = document.createRange();
    while ((n = w.nextNode())) { if (!n.textContent.trim() || a.contains(n) || n.parentElement.closest('svg,style')) continue;
      r.selectNodeContents(n); var t = r.getBoundingClientRect(); if (t.height) y = Math.max(y, t.bottom - t.height * .15); }
    box.querySelectorAll('.vis svg, .vis img, .box, .lc .L').forEach(function (e) { var t = e.getBoundingClientRect(); if (t.height) y = Math.max(y, t.bottom); });
    return y;
  }
  function clear(a) {
    var box = a.parentElement, z, k, h; if (low(box, a) <= a.getBoundingClientRect().top - 4) return;
    k = [].filter.call(box.children, function (e) { return e !== a && !e.matches('.num,.dtag,.qtxt'); });
    if (!box.dataset.awk) { h = box.offsetHeight + 'px'; box.dataset.awk = 1; box.style.boxSizing = 'border-box'; box.style.alignSelf = 'flex-start';
      box.style.height = box.style.minHeight = box.style.maxHeight = h; box.style.paddingBottom = a.offsetHeight + 10 + 'px'; }
    k.forEach(function (e) { if (e.matches('.vis')) { e.style.setProperty('min-height', '0', 'important'); e.style.setProperty('height', 'auto', 'important'); } });
    for (z = .86; z > .44; z -= .06) { k.forEach(function (e) { e.style.zoom = z; }); if (low(box, a) <= a.getBoundingClientRect().top - 4) break; }
    if (z <= .44) box.querySelectorAll('.qtxt,.qh').forEach(function (e) { e.style.zoom = .8; });
  }
  function go() {
    document.body.classList.add('awkey');
    document.querySelectorAll('.phead .hdr').forEach(function (h) {
      var pn = h.querySelector('.pn'); h.innerHTML = '<div class="awk-h">TEACHER ANSWER KEY</div>'; if (pn) h.appendChild(pn); });
    Object.keys(D.q || {}).forEach(function (q) {
      var a = D.q[q]; document.querySelectorAll('[data-q="' + q + '"]').forEach(function (c) {
        var d = document.createElement('div'); d.className = 'awk' + (a.length > 90 ? ' l' : a.length > 40 ? ' m' : '');
        d.textContent = a; (c.querySelector('.cband + .cgrid') || c.querySelector(':scope > .mleft') || c).appendChild(d); }); });
    // measure only when the sheet's shared style and its fonts are in
    var ready = function () { (document.fonts && document.fonts.ready || Promise.resolve()).then(fitAll).then(function () { window.AwsajKeyReady = 1; }); };
    if (document.readyState === 'complete') ready(); else window.addEventListener('load', ready);
    var bar = document.createElement('div'); bar.id = 'awk-bar';
    var lk = function (k, label, href) { return '<a href="' + href + '"' + (k === here ? ' class="on"' : '') + '>' + label + '</a>'; };
    bar.innerHTML = '<b>Answer key</b>' +
      '<button type="button" class="p" onclick="window.print()">Print or save as PDF</button>' +
      lk('sheet', 'Student sheet key', 'sheet.html?key') +
      (D.x ? lk('extra', 'Extra Practice key', 'extra.html?key') : '') +
      (D.hw ? '<a href="../paper/?src=' + encodeURIComponent(D.hw) + '&print=sheet.html&view=key" title="Homework key: answers in red">Homework key</a>' : '');
    document.body.insertBefore(bar, document.body.firstChild);
    document.title = 'Answer key · ' + document.title;
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
  // the key page is a teacher page: it gets the site Feedback pill (Tim 18 Dec); hidden when printed
  var me = document.currentScript && document.currentScript.src;
  if (me && !window.AwsajSiteFb) { var f = document.createElement('script'); f.src = new URL('sitefb.js', me).href; f.defer = true; document.head.appendChild(f); }
})();
