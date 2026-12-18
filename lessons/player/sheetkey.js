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
    'body.awkey .cell > .vis, body.awkey .cell > .ans{zoom:.86}body.awkey .wcell > .vis{zoom:.8}' +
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
  function go() {
    document.body.classList.add('awkey');
    document.querySelectorAll('.phead .hdr').forEach(function (h) {
      var pn = h.querySelector('.pn'); h.innerHTML = '<div class="awk-h">TEACHER ANSWER KEY</div>'; if (pn) h.appendChild(pn); });
    Object.keys(D.q || {}).forEach(function (q) {
      var a = D.q[q]; document.querySelectorAll('[data-q="' + q + '"]').forEach(function (c) {
        var d = document.createElement('div'); d.className = 'awk' + (a.length > 90 ? ' l' : a.length > 40 ? ' m' : '');
        d.textContent = a; (c.querySelector('.cband + .cgrid') || c.querySelector(':scope > .mleft') || c).appendChild(d); }); });
    // no room under the problem (the box or the page would spill): lay the answer over the bottom of its box instead
    var fit = function (a) { var c = a.closest('[data-q]'), r = a.getBoundingClientRect(), b = c.getBoundingClientRect();
      if (r.bottom > b.bottom + 1 || c.scrollHeight > c.clientHeight + 2) a.classList.add('ov'); };
    document.querySelectorAll('.awk').forEach(fit);
    document.querySelectorAll('.pbody').forEach(function (pb) { if (pb.scrollHeight > pb.clientHeight + 2) pb.querySelectorAll('.awk:not(.ov)').forEach(function (a) { a.classList.add('ov'); }); });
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
