/* The search box in the top bar (Tim, 25 Dec: "Yes, on every page").
   A teacher types a word and opens the slides or the print menu from the list. It finds lessons (name, standard, key words in
   English and Arabic, unit), standards, key words, the lesson tools and the Number Fluency skills. Everyday words work too
   ("take away" finds subtraction): lessons/_kit/search_words.json and the word bank. "grade 3 fractions" keeps to Grade 3.
   The list is home/search_index.json (lessons/_kit/build_search.py), loaded the first time the box is used.
   AwsajSearch.mount(el): puts the box in el, a place in a top bar (index.html MaTopBar, lessons/intervention/strandbar.js,
   number-fluency.html, guides.html). It fills the free room of the bar and grows over it while in use.
   AwsajSearch.find(index, text, {grade}): the search alone (Node test: search_test.js).
   Keys: / goes to the box, the arrows move through the list, Enter opens, Escape closes. */
(function () {
  'use strict';
  var GO = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'];
  var COL = { PK: '#F2C8A0', K: '#F6C96A', G1: '#E86A5C', G2: '#9AB88B', G3: '#7A9AC2', G4: '#C291B8', G5: '#8B7FC0' };
  var short = function (g) { return g === 'PK' ? 'PK4' : g.replace('G', ''); }, gname = function (g) { return g === 'PK' ? 'PK4' : g === 'K' ? 'Kindergarten' : 'Grade ' + g.slice(1); };

  /* ---------------------------------------------------------------- words */
  // one spelling for a word in the list and in the box: small letters, US spelling, no plural or -ing ending
  var ODD = { vertices: 'vertex', halves: 'half', axes: 'axis', feet: 'foot', times: 'times', less: 'less', subtraction: 'subtract', subtracting: 'subtract', addition: 'add', adding: 'add', additions: 'add', multiplication: 'multiply', multiplying: 'multiply',
    division: 'divide', dividing: 'divide', measurement: 'measure', measuring: 'measure', estimation: 'estimate', estimating: 'estimate', rounding: 'round', counting: 'count', comparing: 'compare', ordering: 'order', ordinal: 'ordinal', symmetrical: 'symmetry', symmetric: 'symmetry',
    maths: 'math', percentages: 'percent', percentage: 'percent', ones: 'ones', tens: 'tens', bus: 'bus', chance: 'chance', series: 'series', fluently: 'fluency' };
  var FIX = [[/metre(s?)$/, 'meter$1'], [/litre(s?)$/, 'liter$1'], [/^(.{3,})is(e|es|ed|ing|ation)$/, '$1iz$2'], [/^colour/, 'color'], [/^centre/, 'center'], [/^grey$/, 'gray']], KEEPS = /^(exercis|precis|otherwis|clockwis|counterclockwis|rais|nois|surpris|pris|ris|wis)/;
  function stem(w) {
    if (Object.prototype.hasOwnProperty.call(ODD, w)) return ODD[w];
    if (/^[\d.,\/]+$/.test(w)) return w.replace(/,(?=\d{3})/g, '');
    if (!KEEPS.test(w)) FIX.forEach(function (f) { w = w.replace(f[0], f[1]); });
    if (w.length > 4 && /ies$/.test(w)) w = w.slice(0, -3) + 'y';
    else if (w.length > 4 && /(x|ch|sh|ss)es$/.test(w)) w = w.slice(0, -2);
    else if (w.length > 3 && /[^su]s$/.test(w)) w = w.slice(0, -1);
    if (ODD[w]) return ODD[w];
    if (w.length > 6 && /ing$/.test(w)) w = w.slice(0, -3);
    if (w.length > 4 && /e$/.test(w)) w = w.slice(0, -1);
    return w;
  }
  var AR = /[\u0600-\u06FF]/;
  function arNorm(s) { return s.replace(/[\u064B-\u0652\u0640]/g, '').replace(/[أإآ]/g, 'ا').replace(/ة/g, 'ه').replace(/ى/g, 'ي').replace(/(^|\s)ال(?=\S{2})/g, '$1').trim(); }
  function words(s) {
    s = String(s || '').toLowerCase().replace(/[\u2018\u2019']/g, '').replace(/\b([23])\s*-?\s*d\b/g, '$1d ').replace(/(\d),(?=\d{3})/g, '$1').replace(/(\d+)s\b/g, '$1')
      .replace(/\u00bd/g, ' 1/2 ').replace(/\u00bc/g, ' 1/4 ').replace(/\u00d7/g, ' times ').replace(/\u00f7/g, ' divide ').replace(/\s[-\u2212]\s|^[-\u2212]$/g, ' subtract ').replace(/\s\+\s|^\+$/g, ' add ').replace(/%/g, ' percent ');
    return (s.match(/\d+\/\d+|\d+\.\d+|\d+d\b|\d+|[a-z\u00c0-\u024f]+|[\u0600-\u06FF]+/g) || []);
  }
  var toks = function (s) { return words(s).map(stem); };
  var STOP = {}; 'a an the of to and with in on for from by is are do does how what i my we you lesson math about teach teaching using use show me find'.split(' ').forEach(function (w) { STOP[w] = 1; });
  var codeKey = function (c) { return c.toUpperCase().replace(/^M\.EE\./, 'EE').replace(/[^A-Z0-9]/g, ''); };
  var noCluster = function (c) { return c.replace(/^((?:M\.EE\.)?[^.]+\.[A-Z]+)\.[A-Z]\./, '$1.'); };

  /* ---------------------------------------------------------------- the list, made ready once */
  function ready(D) {
    if (D._r) return D._r;
    var K = D.K.map(function (k) { return { w: k[0], t: toks(k[0]), ar: arNorm(k[2]), tr: k[3].toLowerCase().replace(/(^|\s)al-/g, '$1').replace(/[^a-z ]/g, '') }; });
    var L = D.L.map(function (l) {
      return { l: l, t: toks(l[1]), k: l[7].map(function (i) { return K[i].t; }), u: toks((D.U[l[5]] || '') + ' ' + (D.S[l[6]] || '')), g: l[3].length ? l[3].map(function (x) { return x[0]; }) : [l[2]] };
    });
    var voc = {}, W = {}, longest = 1;
    var see = function (a) { a.forEach(function (w) { if (w.length > 3 && !/\d/.test(w)) voc[w] = 1; }); };
    L.forEach(function (x) { see(x.t); x.k.forEach(see); see(x.u); });
    var T = D.T.map(function (t) { var a = { t: t, n: toks(t[1]), o: toks(t[2]) }; see(a.n); see(a.o); return a; });
    var F = D.F.map(function (f) { return { f: f, t: toks(f[1]) }; });
    Object.keys(D.W).forEach(function (w) { var a = toks(w), key = a.join(' '); see(a); if (!a.length) return; longest = Math.max(longest, a.length); W[key] = (W[key] || []).concat(D.W[w].map(toks)); });
    var C = D.C.map(function (c) { return { c: c, k: codeKey(c[0]), k2: codeKey(noCluster(c[0])) }; });
    return (D._r = { K: K, L: L, T: T, F: F, C: C, W: W, longest: longest, voc: voc });
  }
  // how far two words are apart (a slip of the keys), up to 2
  function apart(a, b) {
    if (Math.abs(a.length - b.length) > 2) return 9;
    var p2, p = [], i, j; for (j = 0; j <= b.length; j++) p[j] = j;
    for (i = 1; i <= a.length; i++) { var c = [i]; for (j = 1; j <= b.length; j++) { c[j] = Math.min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); if (p2 && i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) c[j] = Math.min(c[j], p2[j - 2] + 1); } p2 = p; p = c; }
    return p[b.length];
  }
  var stem2 = function (v) { return v.replace(/(s|ing|e)$/, ''); };   // an odd word as stem() would shorten a misspelled one
  function spell(R, w) {
    if (w.length < 5 || /\d/.test(w) || AR.test(w) || R.voc[w]) return null;
    var best = null, bd = w.length < 7 ? 2 : 3, v;
    for (v in ODD) if (v.length > 6 && v[0] === w[0] && apart(w, stem2(v)) < bd) { bd = apart(w, stem2(v)); best = ODD[v]; }
    for (v in R.voc) { if (v.slice(0, w.length) === w) return null; if (v[0] !== w[0]) continue; var d = apart(w, v); if (d < bd) { bd = d; best = v; } }
    return best;
  }
  // a group of words in a list of words: 0 none, 1 all there, in order and together = 1.3; the word being typed may be unfinished
  function has(list, want, open) {
    var s = 1, at = [];
    for (var i = 0; i < want.length; i++) {
      var w = want[i], j = list.indexOf(w), last = open && i === want.length - 1;
      if (j < 0 && last && w !== 'time' && (w.length > 1 || /[a-z]/.test(w)) && !/^\d/.test(w)) { for (var k = 0; k < list.length; k++) if (list[k].slice(0, w.length) === w) { j = k; s *= 0.8; break; } }
      if (j < 0) return 0; at.push(j);
    }
    return want.length > 1 && at.every(function (x, n) { return !n || x === at[n - 1] + 1; }) ? s * 1.3 : s;
  }

  /* ---------------------------------------------------------------- the search */
  // text -> {grade, week, code, parts: [{own, alts, open}]}: a part is a word, or an everyday phrase and our words for it
  function read(R, text) {
    var q = { grade: '', week: 0, code: '', parts: [], fixed: [] }, s = ' ' + text.toLowerCase() + ' ';
    var cm = /\b(?:(?:m\.?)?ee[.\s]*)?(?:[k1-7]\.?)(?:cc|oa|nbt|nf|md|ee|ns|rp|g)(?:\.?[a-g])?(?:\.?\d+)?(?:\.?[a-d])?\b/i.exec(text) || /^\s*(?:cc|oa|nbt|nf|md)(?:\.[a-g])?(?:\.\d+)?\s*$/i.exec(text);
    if (cm && (/\./.test(cm[0]) || /[a-z]{2}|\dg\d/i.test(cm[0])) && !/^\s*[k1-5]\s*g\s*$/i.test(cm[0])) { q.code = codeKey(cm[0].replace(/^(?:m\.?)?ee[.\s]*/i, 'M.EE.')); s = s.replace(cm[0].toLowerCase().trim(), ' '); }
    var g = function (re, f) { s = s.replace(re, function () { q.grade = f(arguments); return ' '; }); };
    g(/\s(?:grade|gr|g)\.?\s?([1-5])(?=\s)/, function (m) { return 'G' + m[1]; }); g(/\s([1-5])(?:st|nd|rd|th) grade(?=\s)/, function (m) { return 'G' + m[1]; });
    g(/^\s+k\s(?=\s*[a-z]{2})/, function () { return 'K'; }); g(/\s(?:kindergarten|kinder|kg|grade k)(?=\s)/, function () { return 'K'; }); g(/\s(?:pk4|pk|pre-?\s?k4?|prek)(?=\s)/, function () { return 'PK'; });
    s = s.replace(/\s(?:week|wk)\s?(\d{1,2})(?=\s)/, function (m, n) { q.week = +n; return ' '; });
    if (AR.test(s)) { q.ar = arNorm(s.replace(/[^\u0600-\u06FF\s]/g, ' ').replace(/\s+/g, ' ')); s = s.replace(/[\u0600-\u06FF]+/g, ' '); }
    var raw = toks(s); q.said = raw.join(' '); var open = !/\s$/.test(text), all = raw;
    var i = 0;
    while (i < all.length) {
      var n, hit = null;
      for (n = Math.min(R.longest, all.length - i); n > 0; n--) { var key = all.slice(i, i + n).join(' '); if (R.W[key]) { hit = key; break; } }
      if (hit) { q.parts.push({ own: all.slice(i, i + n), alts: R.W[hit], open: open && i + n === all.length }); i += n; continue; }
      if (!STOP[all[i]]) q.parts.push({ own: [all[i]], alts: [], open: open && i === all.length - 1 });
      i++;
    }
    if (!q.parts.length && !q.code && !q.grade && !q.week && !q.ar) q.parts = raw.map(function (w, j) { return { own: [w], alts: [], open: j === raw.length - 1 }; });
    return q;
  }
  function part(list, p, top) { var a = has(list, p.own, p.open) * top; p.alts.forEach(function (x) { a = Math.max(a, Math.min(has(list, x, false) * 0.75, 0.9) * top); }); return a; }
  function run(D, R, q, o) {
    var g = q.grade, P = q.parts, res = { lessons: [], words: [], tools: [], fluency: [], standards: [] };
    var codes = {}, arK = {};
    if (q.code) R.C.forEach(function (c, i) { if (c.k.indexOf(q.code) === 0 || c.k2.indexOf(q.code) === 0 || (/^[A-Z]{2}/.test(q.code) && !/^EE/.test(q.code) && (c.k.slice(1).indexOf(q.code) === 0 || c.k2.slice(1).indexOf(q.code) === 0) && !/^EE/.test(c.k))) codes[i] = c.k === q.code || c.k2 === q.code ? 2 : 1; });
    if (q.code) { var ex = Object.keys(codes).filter(function (i) { return codes[i] === 2; }); if (ex.length) { codes = {}; ex.forEach(function (i) { codes[i] = 2; }); } }   // 3.MD.D.8 itself, not 3.MD.D.8 and all that start like it
    if (q.ar) R.K.forEach(function (k, i) { if (k.ar && (k.ar === q.ar || k.ar.indexOf(q.ar) === 0 || (' ' + k.ar).indexOf(' ' + q.ar) >= 0)) arK[i] = k.ar === q.ar ? 2 : 1; });
    var arE = {}; if (q.ar) Object.keys(arK).forEach(function (i) { if (arK[i] === 2) arE[i] = 1; });
    var some = P.length || q.code || q.ar || q.week || q.grade; if (!some) return res;
    R.L.forEach(function (x, n) {
      if (g && x.g.indexOf(g) < 0 && !(x.l[3].length === 0 && x.l[2] === g)) return;
      if (q.week && !x.l[3].some(function (w) { return w[1] === q.week && (!g || w[0] === g); })) return;
      var s = 0, i;
      if (q.code) { var c = 0; x.l[4].forEach(function (k) { if (codes[k]) c = Math.max(c, codes[k]); }); if (!c) return; s += c * 5; }
      if (q.ar) { var a = 0; Object.keys(arK).forEach(function (k) { var t = R.K[k].t; if (x.l[7].indexOf(+k) >= 0) a = Math.max(a, arK[k] * 3); if ((!Object.keys(arE).length || arE[k]) && has(x.t, t)) a = Math.max(a, arK[k] * 5); }); if (!a) return; s += a; }
      for (i = 0; i < P.length; i++) {
        var p = P[i], v = part(x.t, p, 10), kv = 0; x.k.forEach(function (k) { kv = Math.max(kv, part(k, p, k.length === p.own.length ? 6 : 4.5)); });
        v = Math.max(v, kv, part(x.u, p, 2)) + (v && kv ? 1 : 0); if (!v) return; s += v;
      }
      if (P.length) s = s / P.length + 2 * Math.min(1, P.length / Math.max(1, x.t.filter(function (w) { return !STOP[w]; }).length));   // a short title that says just this comes first
      if (P.length && x.t.join(' ') === q.said) s += 6;                      // the name itself
      if (!x.l[3].length) s -= 2;                                            // not on a grade's calendar
      if (o && o.grade && x.g.indexOf(o.grade) >= 0) s += 1.5;              // the grade page the teacher is on
      var w0 = x.l[3].filter(function (w) { return !g || w[0] === g; })[0] || x.l[3][0];
      res.lessons.push({ s: s, i: n, g: w0 ? w0[0] : x.l[2], wk: w0 ? w0[1] : 99 });
    });
    res.lessons.sort(function (a, b) { return Math.round(b.s) - Math.round(a.s) || GO.indexOf(a.g) - GO.indexOf(b.g) || a.wk - b.wk || a.i - b.i; });
    if (q.code) Object.keys(codes).forEach(function (i) { if (D.C[i][2] && (!g || D.C[i][2] === g)) res.standards.push({ s: codes[i] * 5, i: +i }); });
    if (q.code) return res;
    var every = function (list, top) { var s = 0; for (var i = 0; i < P.length; i++) { var v = part(list, P[i], top); if (!v) return 0; s += v; } return P.length ? s / P.length : 0; };
    R.K.forEach(function (k, i) {
      var s = q.ar ? (arK[i] || 0) * 5 : 0; if (!q.ar && P.length) { s = every(k.t, 10); if (s) s += 2 * P.length / k.t.length - (k.t.length > 3 ? 2 : 0); }
      if (!s && !q.ar && P.length === 1 && P[0].own.length === 1 && P[0].own[0].length > 3 && k.tr && k.tr.split(' ').some(function (t) { return t === P[0].own[0]; })) s = 6;   // the Arabic word in English letters
      if (s && D.K[i][1]) res.words.push({ s: s, i: i });
    });
    if (P.length && !q.week) {
      R.T.forEach(function (t, i) { var s = Math.max(every(t.n, 10), every(t.o, 7)); if (s && (!g || t.t[3][g])) res.tools.push({ s: s + 2 * P.length / t.n.length, i: i }); });
      R.F.forEach(function (f, i) { if (g && f.f[2] !== g) return; var s = every(f.t, 8); if (s) res.fluency.push({ s: s + (o && o.grade === f.f[2] ? 1.5 : 0), i: i }); });
    }
    ['words', 'tools', 'fluency', 'standards'].forEach(function (k) { res[k].sort(function (a, b) { return b.s - a.s || a.i - b.i; }); });
    return res;
  }
  var count = function (r) { return r.lessons.length + r.words.length + r.tools.length + r.fluency.length + r.standards.length; };
  function find(D, text, o) {
    var R = ready(D), q = read(R, text), r = run(D, R, q, o);
    if (!count(r) || (!r.lessons.length && !r.tools.length && !r.fluency.length && q.parts.length)) {
      // a slip of the keys: the nearest word we know
      var fix = false, p2 = q.parts.map(function (p) { if (p.own.length > 1) return p; var v = spell(R, p.own[0]); if (!v) return p; fix = true; return { own: [v], alts: R.W[v] || [], open: false, was: p.own[0] }; });
      if (fix) { var q2 = Object.assign({}, q, { parts: p2 }), r2 = run(D, R, q2, o); if (count(r2)) { q = q2; r = r2; r.note = 'close'; } }
    }
    if (!r.lessons.length && !q.ar && q.parts.length === 1 && r.words.length && !r.tools.length && !r.fluency.length) {   // an Arabic word in English letters ("tarh"): the lessons of that key word
      var kw = R.K[r.words[0].i].t, r3 = run(D, R, Object.assign({}, q, { parts: [{ own: kw, alts: R.W[kw.join(' ')] || [] }] }), o); if (r3.lessons.length) { r3.words = r.words; r = r3; }
    }
    if (!count(r) && q.parts.length > 1) {
      // no one thing has every word: leave out one word at a time, the most useful list wins
      var best = null; q.parts.forEach(function (p, i) { var x = run(D, R, Object.assign({}, q, { parts: q.parts.filter(function (_, j) { return j !== i; }) }), o); if (count(x) && (!best || (x.lessons[0] || { s: 0 }).s > (best.lessons[0] || { s: 0 }).s)) best = x; });
      if (best) { r = best; r.note = 'some'; }
    }
    if (!count(r) && (q.grade || q.week) && q.parts.length) { var any = run(D, R, Object.assign({}, q, { grade: '', week: 0 }), o); if (count(any)) { r = any; r.note = 'grade'; } }
    r.q = q; return r;
  }

  var api = { find: find };
  if (typeof module !== 'undefined' && module.exports) { module.exports = api; return; }
  if (window.AwsajSearch) return;
  window.AwsajSearch = api;

  /* ---------------------------------------------------------------- the box */
  var ME = document.currentScript && document.currentScript.src || '', ROOT = ME.replace(/home\/search\.js.*$/, '') || new URL('./', location.href).href;
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var css = '.ss{flex:1 1 50px;min-width:50px;height:50px;position:relative}.ss *{box-sizing:border-box}' +
    '.ss-b{position:absolute;right:0;top:0;width:100%;max-width:360px;height:50px;display:flex;align-items:center;background:#fff;border:1px solid #D6CDBD;border-radius:12px;color:#1A1614;overflow:hidden}' +
    '.ss.open .ss-b{border:2px solid #1A1614;max-width:none;z-index:2}.ss-b:focus-within{outline:3px solid #1F4E8C;outline-offset:2px}' +
    '.ss-b svg{flex:none;margin-left:13px;pointer-events:none}.ss-b input{flex:1;min-width:0;width:100%;height:100%;border:0;outline:0;background:none;padding:0 6px 0 8px;margin:0;font:600 16px/1.2 Archivo,"Helvetica Neue",Arial,sans-serif;color:#1A1614}' +
    '.ss-b input::placeholder{color:#5D544C;opacity:1}.ss-b input::-webkit-search-cancel-button{display:none}.ss.sm:not(.open) .ss-b input{position:absolute;inset:0;padding:0;color:transparent;cursor:pointer}.ss.sm:not(.open) .ss-b input::placeholder{color:transparent}' +
    '.ss-x{flex:none;width:44px;height:100%;border:0;background:none;font:700 18px Archivo,Arial,sans-serif;color:#1A1614;cursor:pointer}.ss-x[hidden]{display:none}' +
    '.ss-p{position:absolute;top:58px;right:0;z-index:1;background:#fff;color:#1A1614;border:2px solid #1A1614;border-radius:14px;box-shadow:6px 6px 0 #1A1614;overflow:auto;overscroll-behavior:contain;font:400 16px/1.3 Archivo,"Helvetica Neue",Arial,sans-serif;white-space:normal;text-align:left}.ss-p[hidden]{display:none}' +
    '.ss-p h3{margin:0;padding:10px 16px 6px;font:800 15px/1.2 Archivo,Arial,sans-serif;color:#1A1614;background:#FBF7EF;border-top:1px solid #E5DED1}.ss-p>:first-child h3{border-top:0}.ss-p h3 small{font-weight:500;font-size:14px;color:#5D544C;margin-left:6px}' +
    '.ss-p ul{margin:0;padding:0;list-style:none}.ss-r{display:flex;align-items:center;gap:12px;padding:8px 12px 8px 14px;border-top:1px solid #E5DED1}.ss-r:hover,.ss-r:focus-within{background:#FFF8E6}' +
    '.ss-g{flex:none;min-width:42px;height:42px;border-radius:9px;display:grid;place-items:center;padding:0 6px;font-weight:800;font-size:17px;color:#1A1614}' +
    '.ss-t{flex:1;min-width:0}.ss-t a,.ss-t b{display:block;font-size:18px;font-weight:700;line-height:1.2;color:#1A1614;text-decoration:none}.ss-t a:hover{text-decoration:underline}.ss-t small{display:block;font-size:14.5px;color:#4A423B;margin-top:3px}.ss-t [lang=ar]{font-size:20px;font-weight:700;margin:0 4px}' +
    '.ss-a{flex:none;display:flex;gap:6px;flex-wrap:wrap;align-items:center;justify-content:flex-end}.ss-a a,.ss-more{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:0 14px;border-radius:10px;border:1px solid #1A1614;background:#fff;color:#1A1614;font:700 16px Archivo,Arial,sans-serif;text-decoration:none;cursor:pointer}' +
    '.ss-a a.k{background:#1A1614;color:#FBF7EF}.ss-a a.g{min-width:44px;padding:0 8px;border-color:rgba(26,22,20,.35)}.ss-a small{font-size:14px;color:#4A423B}' +
    '.ss-p a:focus-visible,.ss-p button:focus-visible{outline:3px solid #1F4E8C;outline-offset:2px}.ss-more{margin:8px 14px 10px}.ss-n{margin:0;padding:12px 16px;font-size:16px}.ss-n button{border:1px solid #D6CDBD;border-radius:999px;background:#fff;min-height:44px;padding:0 14px;margin:6px 6px 0 0;font:600 16px Archivo,Arial,sans-serif;color:#1A1614;cursor:pointer}' +
    '.ss-live{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}@media(max-width:560px){.ss-r{flex-wrap:wrap}.ss-a{width:100%;justify-content:flex-start;padding-left:54px}}@media print{.ss{display:none}}';
  var DATA = null;
  function load() { return DATA || (DATA = fetch(ROOT + 'home/search_index.json').then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).catch(function (e) { DATA = null; throw e; })); }
  // the grade page that is open (index.html keeps it in awsaj_route): its lessons come first
  function pageGrade() { try { var r = document.querySelector('#maTop:not([data-strand-bar])') && JSON.parse(localStorage.getItem('awsaj_route') || 'null'); return (r && r.g) || ''; } catch (e) { return ''; } }
  var tile = function (g) { return '<span class="ss-g" style="background:' + COL[g] + '">' + short(g) + '</span>'; };

  function draw(D, r, all) {
    var h = [], q = r.q, sec = [];
    var add = function (list, top, html) { if (list.length) sec.push([list[0].s + top, html]); };
    var n = all ? r.lessons.length : Math.min(5, r.lessons.length);
    add(r.lessons, 0.5, '<section><h3>Lessons<small>' + r.lessons.length + '</small></h3><ul>' + r.lessons.slice(0, Math.min(n, 60)).map(function (x) {
      var l = D.L[x.i], u = ROOT + 'lessons/' + l[0] + '/', at = l[3].filter(function (w) { return !q.grade || r.note === 'grade' || w[0] === q.grade; });
      var std = l[4].map(function (i) { return D.C[i][0]; }).filter(function (c) { return !/^M\.EE/.test(c); }).slice(0, 2).join(', ');
      var when = at.length ? at.map(function (w) { return gname(w[0]) + ' · Week ' + w[1]; }).slice(0, 2).join(', ') : l[6] >= 0 ? 'Intervention · ' + D.S[l[6]] : gname(l[2]) + ' · extra lesson, not on the calendar';
      return '<li class="ss-r">' + tile(x.g) + '<div class="ss-t"><a href="' + u + '#slides" data-ss>' + esc(l[1]) + '</a><small>' + esc((std ? std + ' · ' : '') + when) + '</small></div>' +
        '<div class="ss-a"><a class="k" href="' + u + '#slides" aria-label="Slides: ' + esc(l[1]) + '">Slides</a><a href="' + u + '#print" aria-label="Print: ' + esc(l[1]) + '">Print</a></div></li>';
    }).join('') + '</ul>' + (r.lessons.length > n ? '<button type="button" class="ss-more" data-ss-all>Show ' + (r.lessons.length > 60 ? 'the first 60' : 'all ' + r.lessons.length) + ' lessons</button>' : '') + '</section>');
    add(r.standards, 1, '<section><h3>Standards</h3><ul>' + r.standards.slice(0, 3).map(function (x) {
      var c = D.C[x.i], g = c[2]; return '<li class="ss-r">' + tile(g) + '<div class="ss-t"><a href="' + ROOT + 'index.html#std=' + encodeURIComponent(c[0]) + '&g=' + g + '" data-ss data-ss-std>' + esc(c[0]) + '</a><small>' + esc(c[1].length > 170 ? c[1].slice(0, c[1].lastIndexOf(' ', 165)).replace(/[,;:.]$/, '') + ' …' : c[1]) + '</small></div></li>';
    }).join('') + '</ul></section>');
    add(r.words, -2.5, '<section><h3>Key words</h3><ul>' + r.words.slice(0, 2).map(function (x) {
      var k = D.K[x.i]; return '<li class="ss-r"><div class="ss-t"><b>' + esc(k[0]) + (k[2] ? ' <span lang="ar" dir="rtl">' + esc(k[2]) + '</span>' + (k[3] ? '<small style="display:inline">(' + esc(k[3]) + ')</small>' : '') : '') + '</b><small>' + esc(k[1]) + '</small></div></li>';
    }).join('') + '</ul></section>');
    add(r.tools, 0, '<section><h3>Tools<small>pick a grade: it opens in a lesson that uses it</small></h3><ul>' + r.tools.slice(0, 3).map(function (x) {
      var t = D.T[x.i], gs = GO.filter(function (g) { return t[3][g] && (!q.grade || g === q.grade); });
      return '<li class="ss-r"><div class="ss-t"><b>' + esc(t[1]) + '</b></div><div class="ss-a">' + gs.map(function (g, i) {
        var v = t[3][g], l = D.L[v[0]]; return '<a class="g" style="background:' + COL[g] + '"' + (i ? '' : ' data-ss') + ' href="' + ROOT + 'lessons/' + l[0] + '/#slide=' + v[1] + '&slides&tool=' + t[0] + '" title="' + esc('Opens in: ' + l[1]) + '" aria-label="' + esc(t[1] + ', ' + gname(g) + ', in the lesson ' + l[1]) + '">' + short(g) + '</a>'; }).join('') + '</div></li>';
    }).join('') + '</ul></section>');
    add(r.fluency, -1, '<section><h3>Number Fluency</h3><ul>' + r.fluency.slice(0, 3).map(function (x) {
      var f = D.F[x.i], u = ROOT + 'number-fluency.html?skill=' + encodeURIComponent(f[0]); return '<li class="ss-r">' + tile(f[2]) + '<div class="ss-t"><a href="' + u + '" data-ss>' + esc(f[1]) + '</a><small>' + gname(f[2]) + ' · drill or practice sheet</small></div><div class="ss-a"><a class="k" href="' + u + '" aria-label="Open: ' + esc(f[1]) + '">Open</a></div></li>';
    }).join('') + '</ul></section>');
    sec.sort(function (a, b) { return b[0] - a[0]; });
    if (r.note && sec.length) h.push('<p class="ss-n">' + (r.note === 'close' ? 'Showing results for <b>' + esc(q.parts.map(function (p) { return p.was ? nearWord(D, p.own[0]) : p.own.join(' '); }).join(' ')) + '</b>.' : r.note === 'grade' ? 'Nothing in ' + (q.week ? 'that week' : gname(q.grade)) + '. Here is every grade.' : 'No match for all of those words. These are the closest.') + '</p>');
    sec.forEach(function (s) { h.push(s[1]); });
    if (!sec.length) h.push('<p class="ss-n">Nothing found. Try one word:<br>' + chips(['fractions', 'subtract', 'time', 'area', 'place value']) + '</p>');
    return h.join('');
  }
  // the whole word behind a shortened one, for "Showing results for"
  function nearWord(D, st) { for (var i = 0; i < D.L.length; i++) { var w = words(D.L[i][1]); for (var j = 0; j < w.length; j++) if (stem(w[j]) === st) return w[j]; } return st; }
  var chips = function (a) { return a.map(function (w) { return '<button type="button" data-ss-try="' + w + '">' + w + '</button>'; }).join(''); };
  var START = '<p class="ss-n"><b>Search for a lesson, standard, key word, tool or fluency skill.</b><br>' + chips(['perimeter', 'take away', 'grade 3 fractions', '4.NBT.B.5', 'ten frame', 'كسر']) + '</p>';

  api.mount = function (el) {
    if (!el || el.dataset.ssOn) return; el.dataset.ssOn = '1'; el.classList.add('ss'); el.setAttribute('role', 'search');
    if (!document.getElementById('ssCss')) { var st = document.createElement('style'); st.id = 'ssCss'; st.textContent = css; document.head.appendChild(st); }
    el.innerHTML = '<div class="ss-b"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20.5 20.5-4.4-4.4"/></svg>' +
      '<input type="search" dir="auto" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search" aria-label="Search lessons, standards, key words, tools and fluency skills" aria-controls="ssP" aria-expanded="false" placeholder="Search">' +
      '<button type="button" class="ss-x" aria-label="Clear and close the search" hidden>\u2715</button></div><div class="ss-p" id="ssP" role="region" aria-label="Search results" hidden></div><span class="ss-live" role="status"></span>';
    var box = el.querySelector('.ss-b'), inp = el.querySelector('input'), pan = el.querySelector('.ss-p'), x = el.querySelector('.ss-x'), live = el.querySelector('.ss-live'), D = null, all = false, timer = 0, seen = null;
    // how wide: the room left in the bar; open, wide enough to type in, over the buttons to its left
    function fit() {
      var r = el.getBoundingClientRect(), z = r.height / el.offsetHeight || 1, W = document.documentElement.clientWidth, w = r.width / z, on = el.classList.contains('open');
      el.classList.toggle('sm', w < 118); inp.placeholder = on || w > 250 ? 'Search lessons, words, tools' : 'Search';
      if (!on) { box.style.width = box.style.right = ''; return; }
      // on a phone or a wrapped bar the box can sit far left: then the list leans over to the right
      var want = Math.min(620, (W - 16) / z), right = (W - r.right) / z, shift = Math.max(0, want + right - (W - 8) / z), bw = Math.min(want, Math.max(Math.min(w, want), 400));
      pan.style.width = want + 'px'; pan.style.right = -shift + 'px'; box.style.width = bw + 'px'; box.style.right = -Math.max(0, bw + right - (W - 8) / z) + 'px';
      pan.style.maxHeight = Math.max(200, (window.innerHeight - r.bottom) / z - 24) + 'px';
    }
    function show(html) { if (html !== seen) { pan.innerHTML = seen = html; pan.scrollTop = 0; } pan.hidden = false; fit(); }
    function paint() {
      var t = inp.value.trim(); x.hidden = false;
      if (!t) { live.textContent = ''; return show(START); }
      if (!D) { show('<p class="ss-n">Looking…</p>'); return load().then(function (d) { D = d; if (el.classList.contains('open')) paint(); }, function () { show('<p class="ss-n">The search list could not load. Check the internet connection and type again.</p>'); }); }
      var r = find(D, inp.value.replace(/^\s+/, ''), { grade: pageGrade() }); show(draw(D, r, all)); live.textContent = r.lessons.length + (r.lessons.length === 1 ? ' lesson' : ' lessons');
    }
    function open() { if (el.classList.contains('open')) return; el.classList.add('open'); inp.setAttribute('aria-expanded', 'true'); load().then(function (d) { D = d; }, function () { }); paint(); }
    function close() { if (!el.classList.contains('open')) return; el.classList.remove('open'); inp.setAttribute('aria-expanded', 'false'); pan.hidden = true; x.hidden = true; fit(); }
    var links = function () { return [].slice.call(pan.querySelectorAll('[data-ss]')); };
    inp.addEventListener('focus', open); inp.addEventListener('click', open);
    inp.addEventListener('input', function () { all = false; open(); clearTimeout(timer); timer = setTimeout(paint, 60); });
    x.addEventListener('click', function () { inp.value = ''; close(); });
    el.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); inp.focus(); close(); return; }
      if (e.key === 'Enter' && e.target === inp) { e.preventDefault(); clearTimeout(timer); var go = function () { paint(); var a = links()[0]; if (a && inp.value.trim()) a.click(); }; if (D) go(); else load().then(function (d) { D = d; go(); }, paint); return; }
      if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
      var L = links(), i = L.indexOf(document.activeElement); if (i < 0 && e.target !== inp) { var row = e.target.closest('.ss-r'); i = row ? L.indexOf(row.querySelector('[data-ss]')) : -1; }
      e.preventDefault(); i += e.key === 'ArrowDown' ? 1 : -1; if (i < 0) inp.focus(); else if (L[i]) L[i].focus();
    });
    pan.addEventListener('click', function (e) {
      var t = e.target.closest('[data-ss-try]'); if (t) { inp.value = t.getAttribute('data-ss-try'); all = false; inp.focus(); paint(); return; }
      if (e.target.closest('[data-ss-all]')) { var n = links().length; all = true; paint(); var a = pan.querySelectorAll('[data-ss]')[n]; if (a) a.focus({ preventScroll: true }); return; }
      var s = e.target.closest('[data-ss-std]');   // the Standards page opens from the address: on the home page that needs a fresh start
      if (s && s.pathname.replace(/index\.html$/, '') === location.pathname.replace(/index\.html$/, '') && !e.ctrlKey && !e.metaKey && !e.shiftKey) { e.preventDefault(); location.hash = s.hash; location.reload(); }
    });
    document.addEventListener('pointerdown', function (e) { if (!el.contains(e.target) && !(e.target.closest && e.target.closest('.prp'))) close(); });
    el.addEventListener('focusout', function (e) { if (e.relatedTarget && !el.contains(e.relatedTarget) && !e.relatedTarget.closest('.prp')) close(); });
    window.addEventListener('resize', fit);
    if (window.ResizeObserver) new ResizeObserver(fit).observe(el);
    fit();
  };
  document.addEventListener('keydown', function (e) {
    if (e.key !== '/' || e.ctrlKey || e.metaKey || e.altKey || e.defaultPrevented) return;
    var a = document.activeElement; if (a && (a.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName)) || document.querySelector('.prp')) return;
    var i = document.querySelector('.ss input'); if (i && i.offsetParent) { e.preventDefault(); i.focus(); }
  });
})();
