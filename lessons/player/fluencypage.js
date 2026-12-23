/* The fluency page (Tim, 4-5 Dec; the back of the independent practice paper): the grade's fluency ladder at the
   lesson's level, 40 facts with joined digit boxes, and its answer card. One A4 page each.
   Shared by the Stations page (home/stations.js, "Fluency (back)") and the Short lesson's print (lessons/player/
   shortprint.js: the practice sheet's back and the adult set's answer card). Data: lessons/papers/fluency/<grade>.json
   ({levels: [{level, items}], lessons: {slug: level}}).
   A fact with an answer line ("Fill in the box." + "168 ___ 115") shows both.
   API: window.AwsajFluencyPage = { BOX, ladder(gid, root), build(F, gid, slug, title), doc(F, gid, slug, title), open(gid, slug, title, root) }
     build -> { css, page, key, level } : css is scoped to .flu (the page and the card are <div class="flu pg">) */
(function () {
  'use strict';
  if (window.AwsajFluencyPage) return;
  var BOX = { PK: 20, K: 20, G1: 15, G2: 15, G3: 12, G4: 12, G5: 12 };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var cache = {};
  // root: the site root ('' on the home page, '../../' from a lesson); the ladder file of a grade (G2, K, PK...)
  function ladder(gid, root) {
    var u = (root || '') + 'lessons/papers/fluency/' + gid + '.json';
    if (!(u in cache)) cache[u] = fetch(u).then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; });
    return cache[u];
  }
  function build(F, gid, slug, title) {
    if (!F) return null;
    var lv = (F.lessons || {})[slug] || 1, L = (F.levels || []).find(function (x) { return x.level === lv; }) || (F.levels || [])[0];
    if (!L) return null;
    var items = (L.items || []).slice(0, 40), mm = BOX[gid] || 12;
    // one digit a box: a comma has no box of its own and a decimal point sits with the digit before it (else the last digits were cut)
    var box = function (n, a) { var s = '', t = a ? String(a).match(/\d\.?|[^\d,]/g) || [] : []; while (a && t.length < n) t.unshift(''); for (var i = 0; i < n; i++) s += '<span class="d"' + (i ? ' style="border-left:2px dashed #888"' : '') + '>' + (a ? esc(t[i]) : '') + '</span>'; return '<span class="bx">' + s + '</span>'; };
    var grid = function (key) { return items.map(function (it) { return '<div class="it"><b>' + it.n + '</b><span class="p">' + (it.answer_line && it.answer_line.indexOf(it.prompt) === 0 ? '' : esc(it.prompt)) + (it.svg ? '<span class="pc">' + it.svg + '</span>' : '') + (it.answer_line ? ' <span class="al">' + esc(it.answer_line) + '</span>' : '') + '</span>' + box(it.boxes || String(it.answer || '').length || 2, key ? it.paper_answer || it.answer : '') + '</div>'; }).join(''); };
    var head = function (k) { return '<div class="hd"><span>Name: ____________________</span><b>Fluency' + (k ? ': answer card' : '') + '</b><span>' + esc(title) + ' · Level ' + lv + '</span></div>'; };
    var css = '.flu.pg{box-sizing:border-box;font-family:Lexend,Andika,system-ui,sans-serif;color:#111}' +
      '.flu .hd{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid #111;padding-bottom:2mm;margin-bottom:3mm;font-size:12pt}.flu .hd b{font-size:15pt}' +
      '.flu .g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:2.2mm 8mm}.flu .it{display:flex;align-items:center;gap:3mm;font-size:15pt;min-height:' + (mm + 0.5) + 'mm}.flu .it b{font-size:10pt;color:#555;width:7mm}.flu .p{flex:1;min-width:0}.flu .p{display:flex;flex-wrap:wrap;align-items:center;column-gap:2mm}.flu .pc svg{display:block;width:auto;height:auto;max-width:44mm;max-height:' + mm * .9 + 'mm}' +
      '.flu .bx{display:inline-flex;border:2.5px solid #111;border-radius:3px}.flu .d{width:' + mm + 'mm;height:' + mm + 'mm;display:inline-grid;place-items:center;font-size:14pt;font-weight:700}' +
      '.flu .al{font-weight:700}.flu.key .d{color:#c00}.flu .ft{margin-top:3mm;font-size:10pt;color:#444}';
    return { css: css, level: lv, count: items.length,
      page: '<div class="flu pg">' + head(false) + '<div class="g">' + grid(false) + '</div><div class="ft">Get it. Answer. Check with the answer card.</div></div>',
      key: '<div class="flu pg key">' + head(true) + '<div class="g">' + grid(true) + '</div></div>' };
  }
  // the page and its answer card as one printable document (the Stations page's "Fluency (back)")
  function doc(F, gid, slug, title) {
    var B = build(F, gid, slug, title); if (!B) return '';
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Fluency · ' + esc(title) + '</title><style>' +
      '@page{size:A4;margin:10mm}body{margin:0}.pg{page-break-after:always;padding:4mm}.pg:last-child{page-break-after:auto}' + B.css +
      '.tools{padding:8px;font:14px system-ui}@media print{.tools{display:none}}</style></head><body>' +
      '<div class="tools"><button onclick="print()">Print or save as PDF</button> Print double-sided: the warm-up on the front, this page on the back. The answer card is page 2.</div>' +
      B.page + B.key +
      // one A4 page each: a page with big boxes is made smaller to fit (as in shortprint.js)
      '<script>document.querySelectorAll(".flu.pg").forEach(function(f){f.style.width="190mm";var H=274*96/25.4,z=1;while(z>.5&&f.getBoundingClientRect().height>H){z-=.02;f.style.zoom=z;f.style.width=190/z+"mm"}})<\/script></body></html>';
  }
  function open(gid, slug, title, root) {
    var w = window.open('', '_blank');
    return ladder(gid, root).then(function (F) {
      var h = doc(F, gid, slug, title);
      if (!h || !w) { if (w) w.close(); return; }
      w.document.write(h); w.document.close();
    });
  }
  window.AwsajFluencyPage = { BOX: BOX, ladder: ladder, build: build, doc: doc, open: open };
})();
