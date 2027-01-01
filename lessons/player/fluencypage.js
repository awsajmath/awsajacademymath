/* The fluency page (Tim, 4-5 Dec; the back of the independent practice paper): the grade's fluency ladder at the
   lesson's level, 40 facts with joined digit boxes, and its answer card. One A4 page each. PK4 and Kindergarten: 12
   facts, large (Tim, 23 Dec: 40 facts printed at about half size there).
   Shared by the Stations page (home/stations.js, "Fluency (back)") and the Short lesson's print (lessons/player/
   shortprint.js: the practice sheet's back and the adult set's answer card). Data: lessons/papers/fluency/<grade>.json
   ({levels: [{level, items}], lessons: {slug: level}}).
   A fact with an answer line ("Fill in the box." + "168 ___ 115") shows both.
   API: window.AwsajFluencyPage = { BOX, COUNT(gid), ladder(gid, root), build(F, gid, slug, title), doc(F, gid, slug, title), open(gid, slug, title, root) }
     build -> { css, page, key, level } : css is scoped to .flu (the page and the card are <div class="flu pg">) */
(function () {
  'use strict';
  if (window.AwsajFluencyPage) return;
  var BOX = { PK: 20, K: 20, G1: 15, G2: 15, G3: 12, G4: 12, G5: 12 };
  var BIG = { PK: 1, K: 1 }, COUNT = function (gid) { return BIG[gid] ? 12 : 40; };
  // the page's facts: the first ones of the level; on a page of 12 the same fact is not asked two times
  function pick(L, gid) {
    var all = L.items || [], n = COUNT(gid); if (!BIG[gid]) return all.slice(0, n);
    var seen = {}, out = all.filter(function (it) { var k = [it.prompt, it.answer_line, it.svg].join('|'); if (seen[k]) return false; seen[k] = 1; return true; }).slice(0, n);
    all.forEach(function (it) { if (out.length < n && out.indexOf(it) < 0) out.push(it); });      // a level with fewer than 12 different facts
    return out.map(function (it, i) { return Object.assign({}, it, { n: i + 1 }); });
  }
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
    var items = pick(L, gid), mm = BOX[gid] || 12, big = !!BIG[gid];
    // one digit a box: a comma has no box of its own and a decimal point sits with the digit before it (else the last digits were cut)
    var box = function (n, a) { var s = '', t = a ? String(a).match(/\d\.?|[^\d,]/g) || [] : []; while (a && t.length < n) t.unshift(''); for (var i = 0; i < n; i++) s += '<span class="d"' + (i ? ' style="border-left:2px dashed #888"' : '') + '>' + (a ? esc(t[i]) : '') + '</span>'; return '<span class="bx">' + s + '</span>'; };
    var grid = function (key) { return items.map(function (it) { return '<div class="it' + (big ? kind(it) : '') + '"><b>' + it.n + '</b><span class="p">' + (it.answer_line && it.answer_line.indexOf(it.prompt) === 0 ? '' : words(it.prompt)) + (it.svg ? '<span class="pc">' + it.svg + '</span>' : '') + (it.answer_line ? ' <span class="al">' + esc(it.answer_line) + '</span>' : '') + '</span>' + box(it.boxes || String(it.answer || '').length || 2, key ? it.paper_answer || it.answer : '') + '</div>'; }).join(''); };
    // a large fact: two = a box of 2 or 3 digits, wide = a wide picture (two ten frames), so the picture gets a row of its own,
    // long = a long number sentence (15 = 10 + ___), a little smaller so it stays clear of its box
    var kind = function (it) { var v = /viewBox="([^"]+)"/.exec(it.svg || ''), q = v ? v[1].trim().split(/[\s,]+/) : [];
      return ((it.boxes || String(it.answer || '').length) > 1 ? ' two' : '') + (q[2] / q[3] > 3 ? ' wide' : '') + (String(it.answer_line || '').length > 12 ? ' long' : ''); };
    // "Which is greater: 4 or 9?" in two lines on a large fact, the numbers together
    var words = function (t) { var m = big && /^(Which is [^:]+:) (.+)$/.exec(t); return m ? '<span class="qw">' + esc(m[1]) + '</span><span class="al">' + esc(m[2]) + '</span>' : esc(t); };
    var head = function (k) { return '<div class="hd"><span>Name: ____________________</span><b>Fluency' + (k ? ': answer card' : '') + '</b><span>' + esc(title) + ' · Level ' + lv + '</span></div>'; };
    var css = '.flu.pg{box-sizing:border-box;font-family:Lexend,Andika,system-ui,sans-serif;color:#111}' +
      '.flu .hd{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid #111;padding-bottom:2mm;margin-bottom:3mm;font-size:12pt}.flu .hd b{font-size:15pt}' +
      '.flu .g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:2.2mm 8mm}.flu .it{display:flex;align-items:center;gap:3mm;font-size:15pt;min-height:' + (mm + 0.5) + 'mm}.flu .it b{font-size:10pt;color:#555;width:7mm}.flu .p{flex:1;min-width:0}.flu .p{display:flex;flex-wrap:wrap;align-items:center;column-gap:2mm}.flu .pc svg{display:block;width:auto;height:auto;max-width:44mm;max-height:' + mm * .9 + 'mm}' +
      '.flu .bx{display:inline-flex;border:2.5px solid #111;border-radius:3px}.flu .d{width:' + mm + 'mm;height:' + mm + 'mm;display:inline-grid;place-items:center;font-size:14pt;font-weight:700}' +
      '.flu .al{font-weight:700}.flu.key .d{color:#c00}.flu .ft{margin-top:3mm;font-size:10pt;color:#444}.flu.pg::after{content:"\u00a9 2027 Cultivating the Digital";display:block;margin-top:2mm;text-align:center;font:6pt Arial,"Liberation Sans",sans-serif;color:#666}' +
      // 12 large facts: the picture under its words; beside a box of 2 digits, or when it is wide, on a row of its own.
      // A number sentence is never broken: its box goes under it when there is no room beside it
      (big ? '.flu.big .g{gap:0 8mm}.flu.big .hd{gap:4mm}.flu.big .hd>:not(:last-child){white-space:nowrap}.flu.big .hd>:last-child{text-align:right}.flu.big .it{gap:2mm;font-size:22pt;height:40mm;min-height:0;border-bottom:1.5px solid #ccc}.flu.big .it b{font-size:15pt;width:9mm;flex:none}.flu.big .bx{flex:none;margin-left:auto}.flu.big .d{font-size:28pt}.flu.big .two .d{width:17mm}' +
        '.flu.big .al{font-size:23pt;white-space:nowrap}.flu.big .long:not(.two) .al{font-size:20pt}.flu.big .qw{flex:0 0 100%;font-size:18pt;white-space:nowrap}.flu.big .pc{flex:0 0 100%;margin-top:1mm}.flu.big .pc svg{width:52mm;height:auto;max-width:100%;max-height:25mm}' +
        '.flu.big .it.two,.flu.big .it.wide{flex-wrap:wrap;align-content:center;gap:1mm 2mm}.flu.big .it.two .p{flex:1 0 auto;white-space:nowrap}' +
        '.flu.big .it:is(.two,.wide):has(.pc) .p,.flu.big .it.two:has(.qw) .p{display:contents}.flu.big .it:is(.two,.wide) .bx{order:2}.flu.big .it:is(.two,.wide) .pc{order:3;margin:0}.flu.big .it:is(.two,.wide) .pc svg{width:auto;height:17mm;max-width:88mm;max-height:17mm;margin:0 auto}' +
        '.flu.big .it.two:has(.pc){font-size:18pt}.flu.big .it.two .qw{flex:0 0 74mm}.flu.big .it.two:has(.qw) .al{margin-left:12mm}' : '');
    return { css: css, level: lv, count: items.length,
      page: '<div class="flu pg' + (big ? ' big' : '') + '">' + head(false) + '<div class="g">' + grid(false) + '</div><div class="ft">Get it. Answer. Check with the answer card.</div></div>',
      key: '<div class="flu pg key' + (big ? ' big' : '') + '">' + head(true) + '<div class="g">' + grid(true) + '</div></div>' };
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
      w.document.write(h); w.document.close(); window.AwsajDocFb && window.AwsajDocFb(w);
    });
  }
  window.AwsajFluencyPage = { BOX: BOX, COUNT: COUNT, ladder: ladder, build: build, doc: doc, open: open };
})();
