/* Answer key view of a lesson's student sheet or Extra Practice page (Tim, 17 Dec: answer keys and printouts for every
   student sheet; card: key page, print from the browser). lessons/_kit/add_keys.py puts the answers in each sheet.html and
   extra.html (<script id="aw-key">). Without ?key in the address this file does nothing, so the student page is unchanged.
   With ?key: the header says TEACHER ANSWER KEY (no Name/Date lines), each problem gets its answer in red at the
   bottom of its box (a warm-up calculation box: under its question), and a bar (not printed) gives Print or save as PDF
   and the lesson's other keys: Student sheet, Extra Practice, Homework (the paper player's key view). */
/* AwsajKeyMark(box, value): what a finished page has in one drawn answer box (Ana, 29 Dec: "a key looks like a finished student
   page"), as svg to put right after the box's <rect> or <circle>. The assessment keys use it too (_kit/key_fill).
   value: "24", "1 3/4" (written as a fraction), "tally:8", "ring" (the box is circled). */
window.AwsajKeyMark = function (e, v) {
  var n = function (a) { return parseFloat(e.getAttribute(a)) || 0; }, C = e.tagName === 'circle', r = n('r'), F = '#C62828', d = function (x) { return +x.toFixed(2); };
  var w = C ? 2 * r : n('width'), h = C ? 2 * r : n('height'), x = C ? n('cx') : n('x') + w / 2, y = C ? n('cy') : n('y') + h / 2;
  var T = e.getAttribute('transform'), G = function (s) { return '<g class="kf"' + (T ? ' transform="' + T + '"' : '') + '>' + s + '</g>'; };
  var line = function (a, b, c, f, t) { return '<line x1="' + d(a) + '" y1="' + d(b) + '" x2="' + d(c) + '" y2="' + d(f) + '" stroke="' + F + '" stroke-width="' + d(t) + '" stroke-linecap="round"/>'; };
  var text = function (t, a, b, s) { return '<text x="' + d(a) + '" y="' + d(b + s * .36) + '" font-size="' + d(s) + '" font-family="Andika, sans-serif" font-weight="700" fill="' + F + '" text-anchor="middle">' + t.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;') + '</text>'; };
  var wide = function (t) { return t.replace(/[^,.: ]/g, '').length * .32 + t.replace(/[,.: ]/g, '').length * .6; };
  if (C) { w *= .88; }
  if (v === 'ring') { var g = Math.min(w, h) * .06; return G(C ? '<circle cx="' + x + '" cy="' + y + '" r="' + d(r + g) + '" fill="none" stroke="' + F + '" stroke-width="' + d(g * 1.2) + '"/>'
    : '<rect x="' + d(x - w / 2 - g) + '" y="' + d(y - h / 2 - g) + '" width="' + d(w + 2 * g) + '" height="' + d(h + 2 * g) + '" rx="' + d(Math.min(w, h) * .3) + '" fill="none" stroke="' + F + '" stroke-width="' + d(g * 1.2) + '"/>'); }
  var m = /^tally:(\d+)$/.exec(v), s = '', i;
  if (m) { var k = +m[1], u = Math.min(w * .84 / (k + Math.floor((k - 1) / 5) * .8), h * .3), H = h * .62, at = x - u * (k - 1 + Math.floor((k - 1) / 5) * .8) / 2, X0 = 0;
    for (i = 0; i < k; i++) { if (i % 5 === 0) X0 = at; if (i % 5 === 4) s += line(X0 - u * .5, y + H * .34, X0 + u * 3.5, y - H * .34, u * .22); else s += line(at, y - H / 2, at, y + H / 2, u * .22); at += u * (i % 5 === 4 ? .8 : 1); }
    return G(s); }
  m = /^(?:(\d+) )?(\d+)\/(\d+)$/.exec(v);
  if (m) { var L = Math.max(m[2].length, m[3].length) * .6, z = Math.min(h * .4, w * .86 / (L + .2 + (m[1] ? m[1].length * .84 + .1 : 0))), fw = z * (L + .2), W = m[1] ? wide(m[1]) * z * 1.4 : 0, fx = x + W / 2;
    return G((m[1] ? text(m[1], x - fw / 2, y, z * 1.4) : '') + text(m[2], fx, y - z * .56, z) + line(fx - fw / 2, y, fx + fw / 2, y, z * .08) + text(m[3], fx, y + z * .56, z)); }
  return G(text(v, x, y, Math.min(h * .62, w * .9 / Math.max(.6, wide(v)))));
};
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
    '.kd,.kan{color:#C62828;font-weight:700;-webkit-print-color-adjust:exact;print-color-adjust:exact}.box .kd{display:block;text-align:center;font-size:calc(var(--dsq,12mm)*.68);line-height:calc(var(--dsq,12mm) - 5px)}' +
    '.box.kbx>.kan{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);white-space:nowrap;line-height:1}.kfr{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;font-style:normal;margin:0 .1em}.kfr i{font-style:normal;padding:0 .12em}.kfr i:first-child{border-bottom:.07em solid}' +
    '.kring{outline:.9mm solid #C62828!important;outline-offset:.5mm;border-radius:2mm;color:#C62828!important;-webkit-print-color-adjust:exact;print-color-adjust:exact}' +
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
    document.querySelectorAll('.awk').forEach(function (a) { free(a.closest('[data-q]')); });
  }
  // the red line takes room, and the picture must not reach over the words, boxes or choices beside it: then it is drawn smaller
  function touch(c) {
    var P = [].map.call(c.querySelectorAll('.vis svg text,.vis svg rect,.vis svg circle,.vis svg path,.vis svg line,.vis svg polygon,.vis img'), function (e) { return e.getBoundingClientRect(); });
    if (!P.length) return 0;
    var T = [], w = document.createTreeWalker(c, NodeFilter.SHOW_TEXT), n, g = document.createRange(), m = 0;
    while ((n = w.nextNode())) { if (!n.textContent.trim() || n.parentElement.closest('.vis,.awk,.gapfill,style,script')) continue; g.selectNodeContents(n); [].forEach.call(g.getClientRects(), function (r) { T.push([r, r.height * .2]); }); }
    c.querySelectorAll('.box,.ch,.pick').forEach(function (e) { if (!e.closest('.vis') && e.offsetWidth) T.push([e.getBoundingClientRect(), 0]); });
    T.forEach(function (t) { P.forEach(function (p) { m = Math.max(m, Math.min(Math.min(t[0].bottom, p.bottom) - Math.max(t[0].top, p.top) - t[1], Math.min(t[0].right, p.right) - Math.max(t[0].left, p.left))); }); });
    return m;
  }
  function free(c) {
    var was = touch(c), z, V; if (was <= 1) return;
    V = [].filter.call(c.querySelectorAll('.vis svg, .vis img'), function (e) { return !e.parentNode.closest('svg'); });
    for (z = .96; z > .5; z -= .04) { V.forEach(function (e) { e.style.zoom = z; }); if (touch(c) <= 0) return; }
    if (touch(c) >= was - 1) V.forEach(function (e) { e.style.zoom = ''; });     // smaller does not help: as it was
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
  // the answers written in the boxes, so the page looks finished (Ana, 29 Dec 2026). f, from _kit/key_fills.json: b, c boxes and drawn
  // boxes [place, value], r choices, o drawn boxes to circle, x and w words of the picture to take out or add to, d clock hands, points and shapes to draw, u some box stays empty.
  // Returns true when the finished page says all of the answer: then it needs no red answer line.
  var CH = '.choices .ch, .pick, .lch .lc, .frame span[style*="border:1px solid #8a939d"], .frame span[style*="border:1px solid #7a8794"]';
  function words(t) { return (t.toLowerCase().replace(/[−–]/g, '-').replace(/’/g, "'").match(/\d[\d,]*\d(?:\.\d+)?|\d(?:\.\d+)?|[a-z]+|[<>=+×÷-]/g) || []).filter(function (w) { return !/^(and|the|is|or|a|an|so|answer|by|in|of|to)$/.test(w); }); }
  function put(b, v) {
    var dc = b.querySelectorAll('.dc'), ds = v.replace(/\D/g, ''), i;
    if (dc.length && (dc.length === ds.length || (dc.length > ds.length && /^\d+\.\d+$/.test(v))) && /^[\d.,:]+$/.test(v)) {      // 0.8 in the strip of 0.82: the last box stays empty
      for (i = 0; i < ds.length; i++) dc[i].innerHTML = '<span class="kd">' + ds[i] + '</span>';
      var p = b.querySelectorAll('.dpt'), k = v.split('.')[0].replace(/\D/g, '').length; if (v.indexOf('.') > 0 && p[k - 1]) p[k - 1].classList.add('on');
    } else { var s = document.createElement('span'), m = /^(\d+ )?(\d+)\/(\d+)$/.exec(v), H = b.clientHeight, w = b.clientWidth; s.className = 'kan';
      if (m) s.innerHTML = (m[1] ? m[1].trim() : '') + '<i class="kfr"><i>' + m[2] + '</i><i>' + m[3] + '</i></i>'; else s.textContent = v;
      b.classList.add('kbx'); if (getComputedStyle(b).position === 'static') b.style.position = 'relative'; b.appendChild(s);
      var z = Math.min(m ? H * .42 : H * .66, 40); s.style.fontSize = z + 'px';
      var k = Math.min(1, w * .92 / Math.max(1, s.offsetWidth), H * .98 / Math.max(1, s.offsetHeight)); if (k < 1) s.style.fontSize = (z * k).toFixed(1) + 'px';
      if (z * k < 8.5) { s.remove(); b.classList.remove('kbx'); return false; } }      // too long for the box: the red answer line says it
    return true;
  }
  // the page prints the unit itself, beside the box or in the sentence; a unit that only stands in the given numbers ("3 m, 2 cm, 98 cm") is part of the answer
  function unit(c, v, b, bare) {
    var m = /^([\d.,\/ ]*\d) ([a-z][a-z ]+)$/i.exec(v), t = c.textContent, r; if (!m || t.indexOf(m[2]) < 0) return v;
    if (bare || /, /.test(v)) return m[1];     // the other boxes hold numbers only
    r = document.createRange(); r.setStartAfter(b); r.setEndAfter(c);
    return r.toString().trim().indexOf(m[2]) === 0 || t.split(m[2]).slice(0, -1).some(function (x) { return !/\d\s*$/.test(x); }) ? m[1] : v;
  }
  function fill(c, f, a) {
    var bx = [].filter.call(c.querySelectorAll('.box'), function (b) { return !b.parentNode.closest('.box'); }), sh = c.querySelectorAll('svg rect, svg circle'), ch = c.querySelectorAll(CH), tx = [].slice.call(c.querySelectorAll('svg text'));
    var n = [bx.length, sh.length, ch.length, tx.length], said = [], any = 0, left = !!f.u, V = {};
    if (f.n && f.n.join() !== n.join()) { f = {}; left = true; }      // the page changed since: only its own boxes
    (f.b || []).forEach(function (x) { V[x[0]] = x[1]; });
    var S = [].slice.call(sh);
    bx.forEach(function (b, i) { if (b.textContent.replace(/[,.:\s]/g, '')) return; var v = V[i] || b.getAttribute('data-an'); if (!v) { left = true; return; } v = unit(c, String(v), b, Object.keys(V).some(function (k) { return /^[\d.,]+$/.test(V[k]); })); if (!put(b, v)) { left = true; return; } said.push(v); any = 1; });
    // boxes of the picture that hold their own answer (the area model with "Add the parts", _kit/area_add.py)
    S.forEach(function (e) { if (e.getAttribute('data-cell') !== '1' || !e.hasAttribute('data-an')) return; var v = e.getAttribute('data-an'); e.insertAdjacentHTML('afterend', window.AwsajKeyMark(e, v)); said.push(v); any = 1; });
    (f.c || []).forEach(function (x) { S[x[0]].insertAdjacentHTML('afterend', window.AwsajKeyMark(S[x[0]], x[1])); said.push(x[1]); any = 1; });
    (f.o || []).forEach(function (i) { S[i].insertAdjacentHTML('afterend', window.AwsajKeyMark(S[i], 'ring')); });
    var vs = [].filter.call(c.querySelectorAll('svg'), function (s) { return !s.parentNode.closest('svg'); });
    (f.d || []).forEach(function (x) { if (x[0] < 0) vs[-1 - x[0]].insertAdjacentHTML('beforeend', x[1]); else tx[x[0]].insertAdjacentHTML('beforebegin', x[1]); });
    (f.x || []).forEach(function (i) { tx[i].remove(); });
    (f.w || []).forEach(function (x) { var t = tx[x[0]]; if (x[2]) t.textContent = ''; else said.push(t.textContent); t.insertAdjacentHTML('beforeend', '<tspan fill="#C62828" font-weight="700"></tspan>'); t.lastChild.textContent = (x[2] ? '' : ' ') + x[1]; said.push(x[1]); });
    (f.r || []).forEach(function (i) { ch[i].classList.add('kring'); said.push(ch[i].textContent + ' ' + [].map.call(ch[i].querySelectorAll('.sfrac'), function (s) { return s.textContent; }).join(' ')); any = 1; });
    if (!any || left) return false;
    var W = {}; words(said.join(' ')).forEach(function (w) { W[w] = 1; });
    var miss = words(a).filter(function (w) { return !W[w]; }); if (!miss.length) return true;
    // "8 eyes" where the page prints "There are [8] eyes": the words are already there
    var k = c.cloneNode(true); [].forEach.call(k.querySelectorAll('svg,style,.awk,.kan,.kd,' + CH), function (e) { e.remove(); });
    var t = k.textContent, P = {}; if ((ch.length && !(f.r || []).length) || /\b(draw|color|shade|explain|why|who|right|mistake|wrong)\b/i.test(t)) return false;
    words(t).forEach(function (w) { P[w] = 1; });
    return miss.every(function (w) { return /^[a-z]+$/.test(w) && P[w]; });
  }
  function go() {
    document.body.classList.add('awkey');
    document.querySelectorAll('.phead .hdr').forEach(function (h) {
      var pn = h.querySelector('.pn'); h.innerHTML = '<div class="awk-h">TEACHER ANSWER KEY</div>'; if (pn) h.appendChild(pn); });
    Object.keys(D.q || {}).forEach(function (q) {
      var a = D.q[q]; document.querySelectorAll('[data-q="' + q + '"]').forEach(function (c) {
        var done = fill(c, (D.f || {})[q] || {}, a); if (done) return;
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
