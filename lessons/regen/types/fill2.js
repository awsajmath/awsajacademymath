/* Regenerate engine, CPV family: FILL IN THE PICTURE, PART 2 (lessons/regen/types/fill2.js).
 *
 * Round 10 (19 Dec). More lesson shapes with 3 or more problems each. Answer boxes sit in the picture (meta.slots) or
 * in the frame. Every rule sets the lesson's own tier (Same = the lesson's level).
 *
 *   fl_arrows   K to G4: arrows with boxes on a number line. Write the number. / Estimate the numbers the arrows
 *               point to. / Write the number at the arrow. / 1. Complete. 2. Write the number. (Each interval is [])
 *   fl_bundles  K, G1: Count the straws. Use the bundles. / Count the groups of ten. Count the ones. / Circle groups of
 *               ten. Count.
 *   fl_fifties  G2: Each box has 50 pencils. Count in 50s. How many pencils? / How much money? (50 dh coins)
 *   fl_hidden   G2, G3: The number is 327. Some pieces are hidden. Find the hidden pieces. / Aisha wants to make 452.
 *               She has these counters. What counters are missing?
 *   fl_addc     G4, G5: Add 3 counters to the ten thousands. What is the number now? (a place value chart of counters)
 *
 * Solver: fill2_solve.js (reads only the prompt, the story, the frame and the picture).
 */
(function (root) {
  'use strict';
  var Regen = (typeof module !== 'undefined' && module.exports) ? require('../regen.js') : root.Regen;
  var K = Regen.kit, ri = K.ri, shuffle = K.shuffle, fmt = K.fmt, svgWrap = K.svgWrap;
  var F = ' font-family="Andika,sans-serif"', NAVY = '#1F4E8C', ORANGE = '#E07B00', HEAD = '#dbe9f8';
  var GMAX = { PK: 20, K: 100, G1: 120, G2: 1000, G3: 9999, G4: 999999, G5: 9999999 };
  var TYPES = [];
  function reg(name, def) { Regen.register(name, def); TYPES.push(name); }
  function st(text, change, say) { return { text: text, change: change, say: say }; }
  function clampTier(list, i) { return Math.max(0, Math.min(list.length - 1, i)); }
  function copy(list) { return list.map(function (t) { return Object.assign({}, t); }); }
  var OK = {};
  function keep(type, all, P) {
    var key = type + '|' + JSON.stringify(Object.keys(P).sort().filter(function (k) { return ['tier', 'avoid', 'story', 'n'].indexOf(k) < 0; }).map(function (k) { return [k, P[k]]; }));
    if (!OK[key]) OK[key] = all.map(function (t) {
      for (var s = 1; s <= 8; s++) { try { Regen.TYPES[type].pick(K.mulberry(s * 7919), t, P); return true; } catch (e) { /* next seed */ } }
      return false;
    });
    return all.filter(function (t, i) { return OK[key][i]; });
  }
  function slot(i, x, y, w, h) { return '<foreignObject data-slot="' + i + '" x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '"></foreignObject>'; }
  function txt(x, y, v, fs, extra) { return '<text x="' + x + '" y="' + y + '" text-anchor="middle" font-size="' + fs + '"' + F + (extra || '') + '>' + v + '</text>'; }

  // ======================================================================== fl_arrows
  // params.q 'write' | 'at' | 'est' | 'iv' | 'name' (K: Omar draws an arrow on the number line. What is Omar's number?);
  // params.arrows how many (est: 2 or 3); params.labels 'ends' | 'mid' (the middle mark has its number too).
  // A line: from a to a + span in m equal intervals; the tier says which lines and whether the start is 0.
  var AL_SMALL = [{ lines: [[10, 10]] }, { lines: [[100, 10]] }, { lines: [[10, 10]], off: 1 }, { lines: [[50, 5]], off: 1 }];
  var AL_BIG = [{ lines: [[100, 10]] }, { lines: [[1000, 10]] }, { lines: [[200, 10], [500, 10], [1000, 2]] },
    { lines: [[10, 10], [100, 10], [200, 2]], off: 1 }, { lines: [[200, 10], [500, 10]], off: 1 }];
  var SCALE = { K: 1, G1: 1, G2: 1, G3: 1, G4: 1000, G5: 10000 }, AMAX = { K: 100, G1: 120, G2: 1000, G3: 1000, G4: 1000000, G5: 10000000 };
  function arrowsPic(v, P, slotsAt) {
    var m = v.m, ip = m === 10 ? 46 : m === 5 ? 80 : 180, x0 = fmt(v.a + v.span).length >= 9 ? 66 : 50, W = x0 * 2 + m * ip, y = 118, body = '';
    var iv = v.span / m, q = P.q || 'write', H = q === 'iv' ? 212 : 168;
    body += '<line x1="' + (x0 - 14) + '" y1="' + y + '" x2="' + (x0 + m * ip + 14) + '" y2="' + y + '" stroke="#222" stroke-width="3"/>';
    for (var k = 0; k <= m; k++) {
      var x = x0 + k * ip;
      body += '<line data-tick="' + x + '" x1="' + x + '" y1="' + (y - 11) + '" x2="' + x + '" y2="' + (y + 11) + '" stroke="#222" stroke-width="3"/>';
      if (v.labels.indexOf(k) >= 0) body += '<text data-label="' + x + '" x="' + x + '" y="' + (y + 40) + '" text-anchor="middle" font-size="24"' + F + '>' + fmt(v.a + k * iv) + '</text>';
    }
    var si = q === 'iv' ? 1 : 0;
    v.pos.forEach(function (p) {
      var len = fmt(v.a + p * iv).length, x = x0 + p * ip, bw = Math.max(64, 24 * len + 16), bx = Math.max(2, Math.min(W - bw - 2, x - bw / 2));
      body += '<g data-arrow="' + x + '"><line x1="' + x + '" y1="64" x2="' + x + '" y2="92" stroke="' + ORANGE + '" stroke-width="3"/>' +
        '<polygon points="' + (x - 7) + ',90 ' + (x + 7) + ',90 ' + x + ',104" fill="' + ORANGE + '"/></g>';
      if (slotsAt) body += slot(si++, bx, 10, bw, 50);
    });
    if (q === 'iv') body += '<text x="' + x0 + '" y="196" font-size="22"' + F + '>Each interval is</text>' + slot(0, x0 + 176, 164, Math.max(64, 24 * fmt(iv).length + 16), 48);
    return svgWrap(W, H, body, 'number line');
  }
  reg('fl_arrows', {
    label: 'Arrows on a number line', grades: ['K', 'G1', 'G2', 'G3', 'G4'], defaults: {},
    tiers: function (P) {
      var all = (P.grade === 'K' || P.grade === 'G1') ? AL_SMALL : AL_BIG;
      return keep('fl_arrows', copy(all), P);
    },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 1); },
    pick: function (r, t, P) {
      var q = P.q || 'write', n = q === 'est' ? (P.arrows || 3) : 1, sc = SCALE[P.grade] || 1, mid = P.labels === 'mid';
      for (var tries = 0; tries < 300; tries++) {
        var L = t.lines[ri(r, 0, t.lines.length - 1)], span = L[0] * sc, m = L[1], iv = span / m, a = 0;
        if (t.off) { var u = (L[0] >= 100 ? 100 : 10) * sc; a = u * ri(r, 1, Math.floor((AMAX[P.grade] - span) / u)); }
        if (a + span > AMAX[P.grade] || a < 0) continue;
        if (q === 'est' && iv % 2) continue;
        var labels = [0, m]; if (mid && m % 2 === 0) labels.push(m / 2);
        var cand = [];
        if (q === 'est') { for (var k = 0; k < m; k++) cand.push(k + 0.5); }
        else for (var k2 = 1; k2 < m; k2++) if (labels.indexOf(k2) < 0) cand.push(k2);
        var gap = m === 10 ? 2 : 1, pos = null;
        for (var s = 0; s < 40 && !pos; s++) {
          var c = shuffle(r, cand.slice()).slice(0, n).sort(function (x, y) { return x - y; });
          if (c.length === n && c.every(function (x, i) { return i === 0 || x - c[i - 1] >= gap; })) pos = c;
        }
        if (!pos) continue;
        var vals = pos.map(function (p) { return a + p * iv; }), labs = labels.map(function (k) { return a + k * iv; });
        if (vals.some(function (x) { return x !== Math.round(x); })) continue;
        if (q === 'iv' && (labs.indexOf(iv) >= 0 || vals.indexOf(iv) >= 0)) continue;
        return { a: a, span: span, m: m, labels: labels, pos: pos };
      }
      throw new Error('fl_arrows: no line');
    },
    build: function (v, P) {
      var q = P.q || 'write', iv = v.span / v.m, vals = v.pos.map(function (p) { return v.a + p * iv; }), name = P.name || 'Omar';
      var ans = vals.map(fmt);
      if (q === 'iv') ans = [fmt(iv)].concat(ans);
      var prompt = { write: 'Write the number.', at: 'Write the number at the arrow.', est: 'Estimate the numbers the arrows point to.',
        iv: '1. Complete. 2. Write the number.', name: name + ' draws an arrow on the number line. What is ' + name + '\u2019s number?' }[q];
      var ends = fmt(v.a) + ' to ' + fmt(v.a + v.span);
      var steps = [st('Read the numbers at the ends.', ends, 'The line goes from ' + ends + '.'),
        st('Count the intervals: ' + v.m + '.', String(v.m), 'There are ' + v.m + ' equal jumps.'),
        st(fmt(v.span) + ' \u00f7 ' + v.m + ' = ' + fmt(iv) + '. Each interval is ' + fmt(iv) + '.', fmt(iv), 'Each jump is ' + fmt(iv) + '.')];
      if (q === 'est') steps.push(st('Each arrow is halfway between 2 marks.', ans.join(', '), 'Find the number halfway.'));
      else steps.push(st('Count on in ' + fmt(iv) + 's to the arrow.', ans.join(', '), 'The arrow points to ' + ans[ans.length - 1] + '.'));
      var p0 = v.pos[0], est = q === 'est', mistake;
      if (est) mistake = fmt(v.a + Math.floor(p0) * iv) + ' = wrote the mark before the arrow; the arrow is halfway to the next mark.';
      else if (iv !== 1) mistake = fmt(v.a + (p0 + 1) * iv) + ' = counted the first mark as 1 jump; start at ' + fmt(v.a) + '.';
      else { var w1 = v.a + v.span - p0; if (w1 === vals[0]) w1 = vals[0] + 1; mistake = fmt(w1) + ' = counted the marks back from the end; count on from ' + fmt(v.a) + '.'; }
      return { prompt: prompt, frame: '', picture: arrowsPic(v, P, true), ans: ans, join: ', ', steps: steps, mistake: mistake,
        meta: { slots: ans.length, answerText: ans.join(', '), keyNote: q === 'est' ? 'Close answers are fine. Each arrow is about halfway between 2 marks.' : null } };
    },
    demo: [
      { label: 'G2, 210 to 220', params: { grade: 'G2', q: 'write', tier: 3 }, values: { a: 210, span: 10, m: 10, labels: [0, 10], pos: [4] }, src: 'Grade 2 · Number line to 1,000 · We Do 4: "Write the number." (210 to 220, arrow at 214)' },
      { label: 'G2, estimate 0 to 1,000', params: { grade: 'G2', q: 'est', arrows: 3, labels: 'mid', tier: 1 }, values: { a: 0, span: 1000, m: 10, labels: [0, 10, 5], pos: [0.5, 3.5, 7.5] }, src: 'Grade 2 · Estimate on a number line to 1,000 · We Do 3: "Estimate the numbers the arrows point to." (about 50, 350, 750)' },
      { label: 'G4, 0 to 500,000', params: { grade: 'G4', q: 'at', tier: 2 }, values: { a: 0, span: 500000, m: 10, labels: [0, 10], pos: [6] }, src: 'Grade 4 · Number line to 1,000,000 · We Do 0: "Write the number at the arrow." (300,000)' },
      { label: 'K, Omar 30 to 40', params: { grade: 'K', q: 'name', tier: 2 }, values: { a: 30, span: 10, m: 10, labels: [0, 10], pos: [7] }, src: 'KG · The number line to 50 · We Do 3: "Omar draws an arrow on the number line. What is Omar\u2019s number?" (37)' }]
  });

  // ======================================================================== fl_bundles
  // params.form 'bundles' (Count the straws. Use the bundles. [] groups of 10 / [] straws), 'count' (Count the straws. []
  // straws), 'apples' (Count the groups of ten. Count the ones.: circled groups of 10 apples and loose ones), 'loose'
  // (Circle groups of ten. Count.: a long row of crayons). params.loose 1: loose straws next to the bundles.
  var BT = [{ lo: 1, hi: 2 }, { lo: 3, hi: 5 }, { lo: 6, hi: 10 }, { lo: 11, hi: 12 }];
  function bundle(x, y) {
    var s = '<g data-part="bundle">';
    for (var i = 0; i < 10; i++) s += '<rect x="' + (x + i * 3.4) + '" y="' + y + '" width="3" height="80" fill="#f5d76e" stroke="#b8941f" stroke-width="0.6"/>';
    return s + '<rect x="' + (x - 3) + '" y="' + (y + 34) + '" width="40" height="9" rx="3" fill="#d32f2f"/></g>';
  }
  function straw(x, y) { return '<rect data-straw="1" x="' + x + '" y="' + y + '" width="5" height="80" fill="#f5d76e" stroke="#b8941f" stroke-width="0.8"/>'; }
  function apple(x, y, one) { return '<circle' + (one ? ' data-one="1"' : '') + ' cx="' + x + '" cy="' + y + '" r="9" fill="#d32f2f" stroke="#8b1a1a" stroke-width="1.2"/>'; }
  function crayon(x, y) { return '<g data-one="1"><rect x="' + (x - 5) + '" y="' + y + '" width="10" height="30" rx="2" fill="#d32f2f" stroke="#7a1111"/><polygon points="' + (x - 5) + ',' + (y + 30) + ' ' + (x + 5) + ',' + (y + 30) + ' ' + x + ',' + (y + 40) + '" fill="#7a1111"/></g>'; }
  function bundlesPic(v, P) {
    var form = P.form || 'bundles', body = '', W, H;
    if (form === 'bundles' || form === 'count') {
      var per = 8, n = v.g + v.l, rows = Math.ceil(v.g / per) + (v.l ? 1 : 0);
      for (var i = 0; i < v.g; i++) body += bundle(8 + (i % per) * 52, 6 + Math.floor(i / per) * 96);
      for (var j = 0; j < v.l; j++) body += straw(12 + j * 14, 6 + Math.ceil(v.g / per) * 96);
      W = 8 + Math.min(per, Math.max(v.g, 1)) * 52 + 4; W = Math.max(W, 12 + v.l * 14 + 8); H = rows * 96 + 6;
      return svgWrap(W, H, body, 'straws');
    }
    if (form === 'apples') {
      for (var g = 0; g < v.g; g++) {
        var gx = 6 + (g % 3) * 150, gy = 6 + Math.floor(g / 3) * 64;
        body += '<g data-part="group"><rect x="' + gx + '" y="' + gy + '" width="138" height="56" rx="12" fill="none" stroke="#1565c0" stroke-width="2.5"/>';
        for (var k = 0; k < 10; k++) body += apple(gx + 21 + (k % 5) * 24, gy + 16 + Math.floor(k / 5) * 24);
        body += '</g>';
      }
      var oy = 6 + Math.ceil(v.g / 3) * 64 + 10;
      for (var o = 0; o < v.l; o++) body += apple(20 + (o % 5) * 24, oy + 10 + Math.floor(o / 5) * 24, true);
      W = 6 + Math.min(3, v.g) * 150; H = oy + (v.l ? Math.ceil(v.l / 5) * 24 + 8 : 0);
      return svgWrap(W, H, body, 'apples');
    }
    var tot = 10 * v.g + v.l, perRow = 16;
    for (var c = 0; c < tot; c++) body += crayon(14 + (c % perRow) * 26, 6 + Math.floor(c / perRow) * 50);
    return svgWrap(14 + perRow * 26, 6 + Math.ceil(tot / perRow) * 50, body, 'crayons');
  }
  reg('fl_bundles', {
    label: 'Count the tens and ones', grades: ['K', 'G1'], defaults: {},
    tiers: function (P) { return keep('fl_bundles', copy(BT), P); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 1); },
    pick: function (r, t, P) {
      var form = P.form || 'bundles', cap = form === 'apples' || form === 'loose' ? 7 : 12;
      var hasLoose = form === 'apples' || form === 'loose' || P.loose;
      for (var tries = 0; tries < 100; tries++) {
        var g = ri(r, t.lo, Math.min(t.hi, cap)), l = hasLoose ? ri(r, 1, 9) : 0;
        if (t.lo > cap) break;
        if (10 * g + l > GMAX[P.grade]) continue;
        if (form === 'bundles' && (g === 10 || 10 * g + l === 10)) continue;   // "groups of 10" is on the page
        return { g: g, l: l };
      }
      throw new Error('fl_bundles: no count');
    },
    build: function (v, P) {
      var form = P.form || 'bundles', tot = 10 * v.g + v.l, ans, frame, prompt;
      if (form === 'bundles') { prompt = 'Count the straws. Use the bundles.'; frame = '[] groups of 10\n[] straws'; ans = [String(v.g), fmt(tot)]; }
      else if (form === 'count') { prompt = 'Count the straws.'; frame = '[] straws'; ans = [fmt(tot)]; }
      else { prompt = form === 'apples' ? 'Count the groups of ten. Count the ones.' : 'Circle groups of ten. Count.'; frame = '[] tens and [] ones\n[] in all'; ans = [String(v.g), String(v.l), fmt(tot)]; }
      var tensWord = v.g === 1 ? '1 ten' : v.g + ' tens';
      var steps = [st(form === 'loose' ? 'Circle 10 crayons at a time.' : 'Count the groups of 10.', tensWord, 'Each group has 10.'),
        st('Count in tens: ' + Array.from({ length: Math.min(v.g, 6) }, function (x, i) { return (i + 1) * 10; }).join(', ') + (v.g > 6 ? ' \u2026' : '') + '.', fmt(10 * v.g), tensWord + ' is ' + 10 * v.g + '.')];
      if (v.l) steps.push(st('Count on the ones: ' + v.l + '.', String(v.l), 'Count on from ' + 10 * v.g + '.'));
      steps.push(st('Write the numbers.', ans.join(', '), 'There are ' + fmt(tot) + ' in all.'));
      var mistake = v.l ? fmt(v.g + v.l) + ' = counted each group of 10 as 1; each group is 10.' : fmt(v.g) + ' = counted the bundles as ones; each bundle is 10 straws.';
      if (form === 'bundles') mistake = fmt(v.g) + ' straws = counted the bundles as ones; each bundle is 10 straws.';
      return { prompt: prompt, frame: frame, picture: bundlesPic(v, P), ans: ans, join: ', ', steps: steps, mistake: mistake, meta: { tens: v.g } };
    },
    demo: [
      { label: 'K, 4 bundles', params: { grade: 'K', form: 'bundles', tier: 1 }, values: { g: 4, l: 0 }, src: 'KG · Tens to 100 · I Do 0: "Count the straws. Use the bundles." (4 groups of 10, 40 straws)' },
      { label: 'K, 2 groups and 6 apples', params: { grade: 'K', form: 'apples', tier: 0 }, values: { g: 2, l: 6 }, src: 'KG · Count by making groups of tens · We Do 0: "Count the groups of ten. Count the ones." (26)' },
      { label: 'K, 34 crayons', params: { grade: 'K', form: 'loose', tier: 1 }, values: { g: 3, l: 4 }, src: 'KG · Count by making groups of tens · Exit 0: "Circle groups of ten. Count." (3 tens 4 ones, 34)' }]
  });

  // ======================================================================== fl_fifties
  // params.form 'box' (Each box has 50 pencils. Count in 50s. How many pencils?) | 'coins' (How much money?);
  // params.frame 'list' (box only: 50, 100, 150, 200, []) | 'total'.
  var FT = [{ lo: 2, hi: 4 }, { lo: 5, hi: 7 }, { lo: 8, hi: 12 }, { lo: 13, hi: 19 }];
  var THINGS = ['pencils', 'crayons', 'straws', 'stickers'];
  function fiftiesPic(n, form) {
    var body = '', per = form === 'coins' ? 6 : 7, cw = form === 'coins' ? 86 : 70;
    for (var i = 0; i < n; i++) {
      var x = 6 + (i % per) * cw, y = 6 + Math.floor(i / per) * (form === 'coins' ? 86 : 120);
      if (form === 'coins') body += '<g data-coin="50"><circle cx="' + (x + 37) + '" cy="' + (y + 37) + '" r="36" fill="#eee" stroke="#555" stroke-width="2"/>' + txt(x + 37, y + 45, '50 dh', 21, ' font-weight="700"') + '</g>';
      else body += '<g data-box="50"><rect x="' + x + '" y="' + (y + 12) + '" width="60" height="100" rx="5" fill="#ffe8b0" stroke="#555" stroke-width="2"/><rect x="' + (x - 3) + '" y="' + y + '" width="66" height="14" rx="3" fill="#f2c25e" stroke="#555" stroke-width="2"/>' + txt(x + 30, y + 70, '50', 26, ' font-weight="700"') + '</g>';
    }
    var rows = Math.ceil(n / per);
    return svgWrap(6 + Math.min(n, per) * cw + 6, 6 + rows * (form === 'coins' ? 86 : 120), body, form === 'coins' ? 'coins' : 'boxes');
  }
  reg('fl_fifties', {
    label: 'Count in 50s', grades: ['G2'], defaults: {},
    tiers: function (P) { return keep('fl_fifties', copy(FT), P); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 1); },
    pick: function (r, t, P) {
      var n = ri(r, t.lo, t.hi);
      if (P.frame === 'list' && n < 3) n = 3;
      return { n: n, thing: THINGS[ri(r, 0, THINGS.length - 1)] };
    },
    build: function (v, P) {
      var form = P.form || 'box', n = v.n, tot = 50 * n, thing = form === 'coins' ? 'dirhams' : v.thing, prompt, frame;
      if (form === 'coins') { prompt = 'How much money?'; frame = '[] dirhams'; }
      else {
        prompt = 'Each box has 50 ' + thing + '. Count in 50s. How many ' + thing + '?';
        frame = P.frame === 'list' ? Array.from({ length: n - 1 }, function (x, i) { return fmt(50 * (i + 1)); }).join(', ') + ', [] ' + thing : 'There are [] ' + thing + '.';
      }
      var count = Array.from({ length: Math.min(n, 6) }, function (x, i) { return fmt(50 * (i + 1)); }).join(', ') + (n > 6 ? ' \u2026' : '');
      var steps = [st('Count the ' + (form === 'coins' ? 'coins' : 'boxes') + ': ' + n + '.', String(n), 'There are ' + n + '.'),
        st('Count in 50s: ' + count + '.', count, 'Each one is 50.'),
        st('Write the total.', fmt(tot), 'There are ' + fmt(tot) + ' ' + thing + '.')];
      return { prompt: prompt, frame: frame, picture: fiftiesPic(n, form), ans: [fmt(tot)], join: ', ', steps: steps,
        mistake: fmt(n) + ' = counted the ' + (form === 'coins' ? 'coins' : 'boxes') + '; count in 50s.', meta: { n: n } };
    },
    demo: [
      { label: 'G2, 7 boxes', params: { grade: 'G2', form: 'box', tier: 1 }, values: { n: 7, thing: 'pencils' }, src: 'Grade 2 · Count in 50s · I Do 0: "Each box has 50 pencils. Count in 50s. How many pencils?" (350)' },
      { label: 'G2, 11 coins', params: { grade: 'G2', form: 'coins', tier: 2 }, values: { n: 11, thing: 'pencils' }, src: 'Grade 2 · Count in 50s · You Do 8: "How much money?" (11 coins of 50 dh, 550 dirhams)' }]
  });

  // ======================================================================== fl_hidden
  // params.form 'blocks' (G2: The number is 327. Some pieces are hidden. Find the hidden pieces. base 10 blocks),
  // 'counters' (G3: Aisha wants to make 452. She has these counters. What counters are missing?), 'text' (He has 3
  // hundreds, 1 ten and 3 ones.). The answer: how many hundreds, tens and ones are hidden (missing).
  var HT = [{ lo: 200, hi: 499 }, { lo: 500, hi: 999 }, { lo: 500, hi: 999, zero: 1 }];
  function blocksPic(h, t, o) {
    // flats 64 wide, 4 to a row; then the rods; then the cubes (3 to a row)
    var body = '', F0 = 64, c = F0 / 10, rowsF = Math.max(1, Math.ceil(h / 4)), H = rowsF * (F0 + 6), x = 6;
    for (var i = 0; i < h; i++) {
      var fx = 6 + (i % 4) * (F0 + 6), fy = 6 + Math.floor(i / 4) * (F0 + 6);
      body += '<g data-part="flat"><rect x="' + fx + '" y="' + fy + '" width="' + F0 + '" height="' + F0 + '" fill="#8bc34a" stroke="#3d6b12" stroke-width="1.5"/>';
      for (var k = 1; k < 10; k++) body += '<line x1="' + (fx + k * c) + '" y1="' + fy + '" x2="' + (fx + k * c) + '" y2="' + (fy + F0) + '" stroke="#3d6b12" stroke-width="0.5"/><line x1="' + fx + '" y1="' + (fy + k * c) + '" x2="' + (fx + F0) + '" y2="' + (fy + k * c) + '" stroke="#3d6b12" stroke-width="0.5"/>';
      body += '</g>';
    }
    x = 6 + Math.min(Math.max(h, 1), 4) * (F0 + 6) + 6;
    var ry = 6 + (H - 6 - F0) / 2 * 0;
    for (var j = 0; j < t; j++) { body += '<g data-part="rod"><rect x="' + x + '" y="' + ry + '" width="' + c + '" height="' + F0 + '" fill="#f5c518" stroke="#8a6d00" stroke-width="1.2"/></g>'; x += c + 5; }
    x += 8;
    var cs = 9, base = 6 + F0;
    for (var q = 0; q < o; q++) body += '<g data-part="cube"><rect x="' + (x + (q % 3) * (cs + 3)) + '" y="' + (base - cs - Math.floor(q / 3) * (cs + 3)) + '" width="' + cs + '" height="' + cs + '" fill="#d32f2f" stroke="#7a1111"/></g>';
    if (o) x += Math.min(3, o) * (cs + 3);
    return svgWrap(Math.max(x + 6, 60), Math.max(H, F0 + 6) + 6, body, 'base 10 blocks');
  }
  function countersPic(h, t, o) {
    var body = '', cols = [[h, 100, '#43a047'], [t, 10, '#f5b400'], [o, 1, '#e53935']], x = 6;
    cols.forEach(function (c) {
      for (var i = 0; i < c[0]; i++) {
        var cx = x + 22 + (i % 2) * 44, cy = 26 + Math.floor(i / 2) * 44;
        body += '<g data-v="' + c[1] + '"><circle cx="' + cx + '" cy="' + cy + '" r="20" fill="' + c[2] + '" stroke="#333" stroke-width="1.5"/>' + txt(cx, cy + 6, c[1], c[1] === 100 ? 15 : 17, ' font-weight="700" fill="#fff"') + '</g>';
      }
      if (c[0]) x += (c[0] > 1 ? 88 : 44) + 16;
    });
    var rows = Math.max(Math.ceil(h / 2), Math.ceil(t / 2), Math.ceil(o / 2), 1);
    return svgWrap(Math.max(x, 60), rows * 44 + 8, body, 'place value counters');
  }
  reg('fl_hidden', {
    label: 'Find the hidden pieces', grades: ['G2', 'G3'], defaults: {},
    tiers: function (P) { return keep('fl_hidden', copy(HT), P); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 1); },
    pick: function (r, t, P) {
      var form = P.form || 'blocks';
      for (var tries = 0; tries < 400; tries++) {
        var n = ri(r, t.lo, t.hi), d = [Math.floor(n / 100), Math.floor(n / 10) % 10, n % 10];
        var have = d.map(function (x) { return x === 0 ? 0 : ri(r, 0, x - 1); });
        if (t.zero && r() < 0.6) { var z = ri(r, 0, 2); have[z] = d[z]; }   // all of one piece shows
        if (form === 'blocks' && have.some(function (x, i) { return x === 0 && d[i] > 0 && tries < 200; })) continue;   // some of each piece show
        if (have.every(function (x) { return x === 0; })) continue;
        var miss = d.map(function (x, i) { return x - have[i]; });
        var zeros = miss.filter(function (x) { return x === 0; }).length;
        if (t.zero ? zeros !== 1 : zeros !== 0) continue;
        if (miss.reduce(function (s, x) { return s + x; }, 0) > 12 || have.some(function (x) { return x > 8; })) continue;
        if (form === 'counters' && miss.indexOf(1) >= 0) continue;   // the counters say 1, 10 and 100
        if (form === 'text' && miss.some(function (x) { return have.indexOf(x) >= 0; })) continue;   // the story's numbers
        return { n: n, have: have, name: K.storyName(r) };
      }
      throw new Error('fl_hidden: no number');
    },
    build: function (v, P) {
      var form = P.form || 'blocks', d = [Math.floor(v.n / 100), Math.floor(v.n / 10) % 10, v.n % 10], miss = d.map(function (x, i) { return x - v.have[i]; });
      var W = ['hundreds', 'tens', 'ones'], prompt, pic = '', story = '';
      function plural(x, i) { return x + ' ' + (x === 1 ? ['hundred', 'ten', 'one'][i] : W[i]); }
      if (form === 'blocks') { prompt = 'The number is ' + v.n + '. Some pieces are hidden. Find the hidden pieces.'; pic = blocksPic(v.have[0], v.have[1], v.have[2]); }
      else if (form === 'counters') { prompt = v.name + ' wants to make ' + v.n + '. ' + v.name + ' has these counters. What counters are missing?'; pic = countersPic(v.have[0], v.have[1], v.have[2]); }
      else { prompt = v.name + ' wants to make ' + v.n + '. ' + v.name + ' has ' + v.have.map(plural).filter(function (s, i) { return true; }).join(', ').replace(/, ([^,]*)$/, ' and $1') + '. What counters are missing?'; }
      var ans = miss.map(String);
      var steps = [st(v.n + ' is ' + d.map(plural).join(', ') + '.', d.join(', '), 'Read the digits.'),
        form === 'text' ? st('Read what ' + v.name + ' has.', v.have.join(', '), v.name + ' has these counters now.') : st('Count the pieces you see.', v.have.join(', '), 'These are shown.'),
        st('Take away: ' + d.map(function (x, i) { return x + ' \u2212 ' + v.have[i]; }).join(', ') + '.', ans.join(', '), 'Find what is missing.')];
      var mistake = d.join(', ') + ' = wrote the digits of ' + v.n + '; take away the ' + (form === 'text' ? 'counters ' + v.name + ' has.' : 'pieces you see.');
      return { prompt: prompt, story: story, frame: '[] hundreds\n[] tens\n[] ones', picture: pic, ans: ans, join: ', ', steps: steps, mistake: mistake, meta: { n: v.n } };
    },
    demo: [
      { label: 'G2, 327', params: { grade: 'G2', form: 'blocks', tier: 0 }, values: { n: 327, have: [2, 1, 4], name: 'Aisha' }, src: 'Grade 2 · Represent numbers to 1,000 · We Do 3: "The number is 327. Some pieces are hidden. Find the hidden pieces." (1, 1, 3)' },
      { label: 'G2, 573', params: { grade: 'G2', form: 'blocks', tier: 1 }, values: { n: 573, have: [3, 5, 1], name: 'Aisha' }, src: 'Grade 2 · Represent numbers to 1,000 · You Do 5 (2, 2, 2)' },
      { label: 'G3, 857 in words', params: { grade: 'G3', form: 'text', tier: 1 }, values: { n: 857, have: [3, 1, 2], name: 'Rami' }, src: 'Grade 3 · Represent numbers to 1,000 · Exit 1: "Rami wants to make 634. He has 3 hundreds, 1 ten and 3 ones. What counters are missing?"' }]
  });

  // ======================================================================== fl_addc
  // A place value chart of counters (Th H T O, or the Thousands and Ones groups H T O | H T O); "Add 3 counters to the
  // ten thousands. What is the number now?" Tiers: 4 columns; 6 columns; the column is empty; the column goes past 9.
  var ACT = [{ cols: 4 }, { cols: 6 }, { cols: 6, empty: 1 }, { cols: 6, cross: 1 }];
  var PLACE = ['ones', 'tens', 'hundreds', 'thousands', 'ten thousands', 'hundred thousands'];
  function chartPic(digits) {
    var n = digits.length, cw = 66, top = n === 6 ? 34 : 0, hh = 32, body = '', y0 = top + hh;
    var letters = n === 6 ? ['H', 'T', 'O', 'H', 'T', 'O'] : ['Th', 'H', 'T', 'O'];
    if (n === 6) body += '<rect x="2" y="2" width="' + 3 * cw + '" height="' + top + '" fill="' + HEAD + '" stroke="#333"/>' + txt(2 + 1.5 * cw, 27, 'Thousands', 22, ' font-weight="700"') +
      '<rect x="' + (2 + 3 * cw) + '" y="2" width="' + 3 * cw + '" height="' + top + '" fill="#f8d7d3" stroke="#333"/>' + txt(2 + 4.5 * cw, 27, 'Ones', 22, ' font-weight="700"');
    digits.forEach(function (d, i) {
      var x = 2 + i * cw;
      body += '<rect x="' + x + '" y="' + (2 + top) + '" width="' + cw + '" height="' + hh + '" fill="#eef3f8" stroke="#333"/>' + txt(x + cw / 2, top + 26, letters[i], 20, ' font-weight="700"');
      body += '<g data-col="' + i + '"><rect x="' + x + '" y="' + (2 + y0) + '" width="' + cw + '" height="130" fill="#fff" stroke="#333" stroke-width="1.5"/>';
      for (var k = 0; k < d; k++) body += '<circle cx="' + (x + 20 + (k % 2) * 26) + '" cy="' + (y0 + 18 + Math.floor(k / 2) * 25) + '" r="11" fill="#5f6b7a" stroke="#222"/>';
      body += '</g>';
    });
    return svgWrap(n * cw + 4, y0 + 136, body, 'place value chart');
  }
  reg('fl_addc', {
    label: 'Add counters to a column', grades: ['G4', 'G5'], defaults: {},
    tiers: function (P) { return keep('fl_addc', copy(ACT), P); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 1); },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 300; tries++) {
        var digits = [], n = t.cols;
        for (var i = 0; i < n; i++) digits.push(ri(r, i === 0 ? 1 : 0, 7));
        var col = ri(r, t.cols === 6 ? 0 : 0, n - 2), add = ri(r, 2, 4), d = digits[col];
        if (t.cols === 6 && col === 0 && !t.empty && !t.cross && r() < 0.5) continue;
        if (t.empty ? d !== 0 : d === 0) continue;
        if (t.cross ? d + add < 10 : d + add > 9) continue;
        if (t.cross && col === 0) continue;
        if (digits.filter(function (x) { return x === 0; }).length > 2) continue;
        return { digits: digits, col: col, add: add };
      }
      throw new Error('fl_addc: no chart');
    },
    build: function (v, P) {
      var n = v.digits.length, k = n - 1 - v.col, num = +v.digits.join(''), now = num + v.add * Math.pow(10, k), place = PLACE[k];
      var steps = [st('Read the number in the chart: ' + fmt(num) + '.', fmt(num), 'Count the counters in each column.'),
        st('Add ' + v.add + ' counters to the ' + place + '.', fmt(v.add * Math.pow(10, k)), v.add + ' ' + place + ' is ' + fmt(v.add * Math.pow(10, k)) + '.')];
      if (v.digits[v.col] + v.add > 9) steps.push(st('10 counters make 1 in the next column.', 'exchange', 'Exchange 10 for 1.'));
      steps.push(st(fmt(num) + ' + ' + fmt(v.add * Math.pow(10, k)) + ' = ' + fmt(now) + '.', fmt(now), 'The number is ' + fmt(now) + ' now.'));
      var wrong = k === 0 ? num + v.add * 10 : num + v.add;
      return { prompt: 'Add ' + v.add + ' counters to the ' + place + '. What is the number now?', frame: '', picture: chartPic(v.digits), ans: [fmt(now)], join: ', ', steps: steps,
        mistake: fmt(wrong) + ' = added the counters to the wrong column; add them to the ' + place + '.', meta: { n: num } };
    },
    demo: [
      { label: 'G4, 406,320', params: { grade: 'G4', tier: 2 }, values: { digits: [4, 0, 6, 3, 2, 0], col: 1, add: 3 }, src: 'Grade 4 · Numbers to 1,000,000 · I Do 1: "Add 3 counters to the ten thousands. What is the number now?" (436,320)' },
      { label: 'G4, 304,521', params: { grade: 'G4', tier: 1 }, values: { digits: [3, 0, 4, 5, 2, 1], col: 0, add: 2 }, src: 'Grade 4 · Numbers to 1,000,000 · You Do 7: "Add 2 counters to the hundred thousands." (504,521)' },
      { label: 'G5, 245,130', params: { grade: 'G5', tier: 1 }, values: { digits: [2, 4, 5, 1, 3, 0], col: 2, add: 2 }, src: 'Grade 5 · Numbers to 1,000,000 · We Do 2: "Add 2 counters to the thousands." (247,130)' }]
  });

  // ======================================================================== fl_rods
  // G2: rods of ten. params.form 'how' (Count the tens. How many groups of 100 can you make? [] tens / [] group of 100 and
  // [] tens left) | 'make' (Count the tens. Make groups of 100. Complete. [] hundred / [] tens left).
  var RT = [{ lo: 11, hi: 13 }, { lo: 14, hi: 19 }, { lo: 21, hi: 29 }, { lo: 31, hi: 39 }];
  // params.form 'ten' (10 tens make 100. Count the tens. How many groups of 100?): whole hundreds only, never 10 tens
  // (10 is on the page); tiers 20 to 30, 40 to 60, 70 to 90 tens
  var RT10 = [{ lo: 2, hi: 3 }, { lo: 4, hi: 6 }, { lo: 7, hi: 9 }];
  reg('fl_rods', {
    label: 'Make groups of 100 from tens', grades: ['G2'], defaults: {},
    tiers: function (P) { return keep('fl_rods', copy(P.form === 'ten' ? RT10 : RT), P); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 1); },
    pick: function (r, t, P) { return { tens: P.form === 'ten' ? 10 * ri(r, t.lo, t.hi) : ri(r, t.lo, t.hi) }; },
    build: function (v, P) {
      var T = v.tens, h = Math.floor(T / 10), left = T % 10, body = '', form = P.form || 'how';
      // 'ten': a block of 10 tens for each hundred, small, up to 3 blocks side by side past 3 hundreds (9 rows ran off the
      // card, so not every ten could be counted); otherwise up to 20 tens a row
      var side = form === 'ten' && h > 3 ? (h === 4 ? 2 : 3) : 1, per = form === 'ten' ? 10 * side : 20, rows = Math.ceil(T / per), hole = 16, rh = form === 'ten' ? 60 : 90, rw = form === 'ten' ? 7 : 10, dx = rw + 4, c9 = rh / 10;
      for (var i = 0; i < T; i++) {
        var x = 6 + (i % per) * dx + (side > 1 ? Math.floor((i % per) / 10) * hole : 0), y = 6 + Math.floor(i / per) * (rh + 10);
        body += '<g data-part="rod"><rect x="' + x + '" y="' + y + '" width="' + rw + '" height="' + rh + '" fill="#f5c518" stroke="#8a6d00" stroke-width="1.2"/>';
        for (var k = 1; k < 10; k++) body += '<line x1="' + x + '" y1="' + (y + k * c9) + '" x2="' + (x + rw) + '" y2="' + (y + k * c9) + '" stroke="#8a6d00" stroke-width="0.5"/>';
        body += '</g>';
      }
      var pic = svgWrap(Math.min(T, per) * dx + 10 + (side - 1) * hole, rows * (rh + 10) + 2, body, 'tens'), gw = h === 1 ? 'group' : 'groups', hw = h === 1 ? 'hundred' : 'hundreds';
      var prompt = form === 'how' ? 'Count the tens. How many groups of 100 can you make?' : form === 'ten' ? '10 tens make 100. Count the tens. How many groups of 100?' : 'Count the tens. Make groups of 100. Complete.';
      var frame = form === 'how' ? '[] tens\n[] ' + gw + ' of 100 and [] tens left' : form === 'ten' ? 'There are [] tens.\n[] tens = [] groups of 100' : '[] ' + hw + '\n[] tens left';
      var ans = form === 'how' ? [String(T), String(h), String(left)] : form === 'ten' ? [String(T), String(T), String(h)] : [String(h), String(left)];
      var steps = [st('Count the tens: ' + T + '.', String(T), 'There are ' + T + ' tens.'),
        st('10 tens make 1 hundred.', '10 tens = 100', 'Make a group of 10 tens.'),
        form === 'ten' ? st(T + ' tens is ' + h + ' groups of 10 tens.', ans.join(', '), T + ' tens make ' + h + ' hundreds.') :
        st(T + ' tens is ' + h + ' ' + gw + ' of 10 tens and ' + left + ' more.', ans.join(', '), h + ' ' + hw + ' and ' + left + (left === 1 ? ' ten left.' : ' tens left.'))];
      return { prompt: prompt, frame: frame, picture: pic, ans: ans, join: ', ', steps: steps,
        mistake: T + ' hundreds = called each ten a hundred; 10 tens make 1 hundred.', meta: { tens: T } };
    },
    demo: [
      { label: 'G2, 15 tens', params: { grade: 'G2', form: 'how', tier: 1 }, values: { tens: 15 }, src: 'Grade 2 · Hundreds · You Do 4: "Count the tens. How many groups of 100 can you make?" (15 tens, 1 group, 5 tens left)' },
      { label: 'G2, 20 tens', params: { grade: 'G2', form: 'ten', tier: 0 }, values: { tens: 20 }, src: 'Grade 2 · Represent numbers to 100 · You Do 6: "10 tens make 100. Count the tens. How many groups of 100?" (10 tens in the lesson; 10 is on the page, so 20 to 90 tens here)' },
      { label: 'G2, 15 tens, complete', params: { grade: 'G2', form: 'make', tier: 1 }, values: { tens: 15 }, src: 'Grade 2 · Hundreds · You Do 6: "Count the tens. Make groups of 100. Complete." (1 hundred, 5 tens left)' }]
  });

  // ======================================================================== fl_blocks
  // G2: params.form 'blocks' (What is the number? base 10 blocks; at the higher tiers more than 9 tens or ones) |
  // 'pwm' (What is the number? Complete the part-whole model.: a chart of place value counters and a part-whole model).
  var BKT = [{ ex: 0, lo: 100, hi: 499 }, { ex: 1, lo: 100, hi: 499 }, { ex: 2, lo: 100, hi: 499 }];
  var PWT = [{ lo: 200, hi: 499, small: 1 }, { lo: 200, hi: 499 }, { lo: 500, hi: 999 }];
  function pvChartCounters(d) {
    var cw = 130, body = '', names = ['Hundreds', 'Tens', 'Ones'], fills = ['#d9ead3', '#fff2cc', '#f4cccc'], cf = ['#43a047', '#f5b400', '#e53935'], vals = [100, 10, 1];
    d.forEach(function (n, i) {
      var x = 2 + i * cw;
      body += '<rect x="' + x + '" y="2" width="' + cw + '" height="34" fill="' + fills[i] + '" stroke="#222" stroke-width="2"/>' + txt(x + cw / 2, 27, names[i], 20, ' font-weight="700"');
      body += '<g data-col="' + i + '"><rect x="' + x + '" y="36" width="' + cw + '" height="120" fill="#fff" stroke="#222" stroke-width="2"/>';
      for (var k = 0; k < n; k++) { var cx = x + 22 + (k % 3) * 40, cy = 58 + Math.floor(k / 3) * 36; body += '<g data-v="' + vals[i] + '"><circle cx="' + cx + '" cy="' + cy + '" r="16" fill="' + cf[i] + '" stroke="#333"/>' + txt(cx, cy + 5, vals[i], vals[i] === 100 ? 12 : 14, ' font-weight="700" fill="#fff"') + '</g>'; }
      body += '</g>';
    });
    // the part-whole model: the whole on top, 3 parts below, each an answer slot
    var wy = 230, py = 352, R = 56, xs = [64, 196, 328];
    xs.forEach(function (x) { body += '<line x1="196" y1="' + wy + '" x2="' + x + '" y2="' + py + '" stroke="#222" stroke-width="2"/>'; });
    body += '<g data-part="whole"><circle cx="196" cy="' + wy + '" r="' + R + '" fill="#fff8e1" stroke="#222" stroke-width="2.2"/></g>' + slot(0, 196 - 48, wy - 24, 96, 48);
    xs.forEach(function (x, i) { body += '<g data-part="part' + (i + 1) + '"><circle cx="' + x + '" cy="' + py + '" r="' + R + '" fill="#fff" stroke="#222" stroke-width="2.2"/></g>' + slot(i + 1, x - 48, py - 24, 96, 48); });
    return svgWrap(3 * cw + 4, py + R + 4, body, 'place value chart and part-whole model');
  }
  reg('fl_blocks', {
    label: 'What is the number?', grades: ['G2'], defaults: {},
    tiers: function (P) { return keep('fl_blocks', copy(P.form === 'pwm' ? PWT : BKT), P); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 1); },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 300; tries++) {
        var n = ri(r, t.lo, t.hi), d = [Math.floor(n / 100), Math.floor(n / 10) % 10, n % 10];
        if (P.form === 'pwm') {
          if (d.some(function (x) { return x < 2; })) continue;   // the counters say 100, 10 and 1; no empty place
          if (t.small ? Math.max.apply(null, d) > 5 : t.lo < 500 && Math.max.apply(null, d) <= 5) continue;
          return { n: n, show: d };
        }
        var show = d.slice();
        if (t.ex >= 1) { if (d[0] < 2) continue; show[0] -= 1; show[1] += 10; }
        if (t.ex >= 2) { show[1] -= 1; show[2] += 10; if (show[1] <= 9) continue; }
        if (show[1] > 16 || show[2] > 16 || show[0] < 1) continue;
        if (!t.ex && (d[1] === 0 || d[2] === 0)) continue;
        return { n: n, show: show };
      }
      throw new Error('fl_blocks: no number');
    },
    build: function (v, P) {
      var s = v.show, n = v.n;
      if (P.form === 'pwm') {
        var parts = [s[0] * 100, s[1] * 10, s[2]], ans = [String(n)].concat(parts.map(String));
        return { prompt: 'What is the number? Complete the part-whole model.', frame: '', picture: pvChartCounters(s), ans: ans, join: ', ',
          steps: [st('Count each column: ' + s.join(', ') + '.', s.join(', '), s[0] + ' hundreds, ' + s[1] + ' tens, ' + s[2] + ' ones.'),
            st('Write the parts: ' + parts.join(', ') + '.', parts.join(', '), 'Each part goes in a circle.'),
            st(parts.join(' + ') + ' = ' + n + '. ' + n + ' is the whole.', ans.join(', '), 'The number is ' + n + '.')],
          mistake: s.join(', ') + ' = wrote the counter counts as the parts; ' + s[0] + ' hundreds is ' + parts[0] + '.', meta: { slots: 4, answerText: ans.join(', '), n: n } };
      }
      var pic = blocksPic(s[0], s[1], s[2]);
      var steps = [st('Count the hundreds: ' + s[0] + '.', String(s[0] * 100), s[0] + (s[0] === 1 ? ' hundred is ' : ' hundreds is ') + s[0] * 100 + '.'),
        st('Count the tens: ' + s[1] + '. That is ' + s[1] * 10 + '.', String(s[1] * 10), 'Count in tens.'),
        st('Count the ones: ' + s[2] + '.', String(s[2]), 'Count the cubes.'),
        st(s[0] * 100 + ' + ' + s[1] * 10 + ' + ' + s[2] + ' = ' + n + '.', String(n), 'The number is ' + n + '.')];
      // more than 9 in a place: the counts side by side (1, 12, 3 as 1,123); else each block counted as 1 (3, 5, 2 as 10)
      var side = s[1] > 9 || s[2] > 9, wrong = side ? fmt(+s.join('')) : String(s[0] + s[1] + s[2]);
      return { prompt: 'What is the number?', frame: '', picture: pic, ans: [String(n)], join: ', ', steps: steps,
        mistake: wrong + (side ? ' = wrote the counts side by side; add ' : ' = counted each block as 1; add ') + s[0] * 100 + ' + ' + s[1] * 10 + ' + ' + s[2] + '.', meta: { n: n } };
    },
    demo: [
      { label: 'G2, 1 hundred 12 tens 3 ones', params: { grade: 'G2', form: 'blocks', tier: 1 }, values: { n: 223, show: [1, 12, 3] }, src: 'Grade 2 · Break apart numbers to 1,000 in different ways · We Do 2: "What is the number?" (223)' },
      { label: 'G2, 352 part-whole', params: { grade: 'G2', form: 'pwm', tier: 0 }, values: { n: 352, show: [3, 5, 2] }, src: 'Grade 2 · Break apart numbers to 1,000 · You Do 1: "What is the number? Complete the part-whole model." (315 in the lesson)' }]
  });

  // ======================================================================== pk_fitwords
  // K: Circle the words that fit. "7 is ___ seven." Tiers: a number and a word to 10; to 20; tens and ones and a number.
  var FWT = [{ hi: 10 }, { lo: 11, hi: 20 }, { tens: 1 }];
  var REL = ['equal to', 'greater than', 'less than'];
  reg('pk_fitwords', {
    label: 'Circle the words that fit', grades: ['K'], defaults: {},
    tiers: function (P) { return copy(FWT); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 1); },
    pick: function (r, t) {
      var a, b, wordLeft = r() < 0.5;
      if (t.tens) { a = ri(r, 11, 19); b = a + (r() < 0.3 ? 0 : (r() < 0.5 ? -1 : 1) * ri(r, 1, 3)); if (b < 10 || b > 20) b = a; }
      else { a = ri(r, t.lo || 1, t.hi); b = r() < 0.5 ? a : ri(r, t.lo || 1, t.hi); }
      var rel = a === b ? 0 : a > b ? 1 : 2, other = [0, 1, 2].filter(function (x) { return x !== rel; })[ri(r, 0, 1)];
      return { a: a, b: b, wordLeft: wordLeft, rel: rel, other: other, first: r() < 0.5, tens: !!t.tens };
    },
    build: function (v, P) {
      var W = K.words, cap = function (x) { return x[0].toUpperCase() + x.slice(1); }, left, right;
      if (v.tens) { left = '1 ten and ' + (v.a - 10) + (v.a - 10 === 1 ? ' one' : ' ones'); right = String(v.b); }
      else { left = v.wordLeft ? cap(W(v.a)) : String(v.a); right = v.wordLeft ? String(v.b) : W(v.b); }
      var items = v.first ? [REL[v.rel], REL[v.other]] : [REL[v.other], REL[v.rel]], ri0 = items.indexOf(REL[v.rel]);
      var why = ['', ''];
      why[1 - ri0] = v.a === v.b ? 'they are the same number' : REL[v.other] === 'equal to' ? 'they are not the same number' : REL[v.other] === 'greater than' ? 'mixed up greater and less' : 'mixed up less and greater';
      return { prompt: 'Circle the words that fit.', frame: left + (v.tens ? '\n' : ' ') + 'is ___ ' + right + '.', picture: '', ans: [REL[v.rel]], choices: { style: 'circle', items: items, right: ri0, why: why },
        steps: [st('Read both numbers: ' + v.a + ' and ' + v.b + '.', v.a + ', ' + v.b, 'A word can show a number.'),
          st(v.a === v.b ? 'They are the same number.' : v.a + (v.a > v.b ? ' is more than ' : ' is less than ') + v.b + '.', REL[v.rel], 'Compare them.'),
          st('Circle ' + REL[v.rel] + '.', REL[v.rel], left + ' is ' + REL[v.rel] + ' ' + right + '.')],
        mistake: REL[v.other] + ' = ' + why[1 - ri0] + '.', meta: { a: v.a, b: v.b } };
    },
    demo: [
      { label: 'K, 7 and seven', params: { grade: 'K', tier: 0 }, values: { a: 7, b: 7, wordLeft: false, rel: 0, other: 1, first: true }, src: 'KG · Compare numbers · You Do 7: "Circle the words that fit." 7 is equal to / greater than seven.' },
      { label: 'K, twenty and 20', params: { grade: 'K', tier: 1 }, values: { a: 20, b: 20, wordLeft: true, rel: 0, other: 1, first: true }, src: 'KG · Compare numbers to 20 · We Do 2: "Twenty is equal to / greater than 20."' }]
  });

  if (root && root.AwsajRegenView && root.AwsajRegenView.strand) TYPES.forEach(function (t) { root.AwsajRegenView.strand(t, true); });
  if (typeof module !== 'undefined' && module.exports) module.exports = { TYPES: TYPES };
})(typeof window !== 'undefined' ? window : this);
