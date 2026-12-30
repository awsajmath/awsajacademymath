/* Measurement, round 2: reading scales, dials, jugs, thermometers, rulers and cubes, in the lessons' own pictures.
 *
 *   ms_scale   a straight scale with only its ends numbered: what is 1 interval worth, the arrow, 2 arrows, the marks (also 1 kg to 2 kg)
 *   ms_dial    a round scale: grams to 100, kg, or kg and g
 *   ms_pitcher a pitcher: mL to 100, 1 L in equal parts, or L and mL
 *   ms_weights add the weights on the pan
 *   ms_therm   a thermometer: the value of 1 mark and the temperature; which of 2 is warmer
 *   ms_inch    a ruler in half or quarter inches (a mixed number), an arrow on it, arrows on a mm ruler
 *   ms_cubelen an object over cubes or paper clips: how long is it?
 *   ms_jumps   add and subtract on a number line with jumps of 10 and 1
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? require('../regen.js') : null);
  var ms = (root && root.RegenMs) || (typeof require !== 'undefined' ? require('./ms_kit.js') : null);
  if (!Regen || !ms) throw new Error('scales2.js: load regen.js and ms_kit.js first');
  var ri = ms.ri, pick = ms.pick, fmt = ms.fmt, st = ms.st, MINUS = ms.MINUS, B = ' font-weight="700"', GRAY = '#c9d3de', WATER = '#8ec8f0', WOOD = '#fbeecb';
  function each(n, f) { var s = ''; for (var i = 0; i < n; i++) s += f(i); return s; }
  function ln(a, b, c, d, w, col) { return ms.line(a, b, c, d, 'stroke="' + (col || ms.INK) + '" stroke-width="' + (w || 2) + '"'); }
  function arrow(x, y, name) { return ms.part('arrow', ln(x, y - 40, x, y - 12, 4, ms.RED) + ms.poly([[x - 8, y - 16], [x + 8, y - 16], [x, y - 2]], ms.RED, 'stroke="none"') + (name ? ms.txt(x, y - 46, name, 20, B + ' fill="' + ms.RED + '"') : ''), ' data-x="' + ms.r1(x) + '"'); }
  // a thing lying flat from x0 to x1
  function lie(kind, x0, x1, y, h) {
    var w = x1 - x0, e = 'stroke="' + ms.INK + '" stroke-width="1.8"', m = y + h / 2, s;
    if (kind === 'pencil') s = ms.rect(x0, y, 10, h, '#f3a4b5', e) + ms.rect(x0 + 10, y, w - 34, h, '#f6d868', e) + ms.poly([[x1 - 24, y], [x1, m], [x1 - 24, y + h]], '#fbe0bd', e + ' stroke-linejoin="round"') + ms.poly([[x1 - 8, m - h / 6], [x1, m], [x1 - 8, m + h / 6]], ms.INK, 'stroke="none"');
    else if (kind === 'crayon') s = ms.rect(x0, y, w - 14, h, '#7d4fb8', e) + ms.poly([[x1 - 14, y + 4], [x1, m], [x1 - 14, y + h - 4]], '#7d4fb8', e) + ln(x0 + 9, y, x0 + 9, y + h, 3, '#4b2a7a');
    else if (kind === 'straw') s = ms.rect(x0, y + h / 4, w, h / 2, '#fff', e) + each(Math.floor(w / 14), function (i) { return ms.rect(x0 + 4 + i * 14, y + h / 4 + 1, 6, h / 2 - 2, '#ef6aa0', 'stroke="none"'); });
    else if (kind === 'marker') s = ms.rect(x0, y, w * 0.72, h, '#2f9b4b', e) + ms.rect(x0 + w * 0.72, y + 2, w * 0.28 - 6, h - 4, '#1f6f35', e) + ms.rect(x1 - 6, m - 3, 6, 6, '#1f6f35', e);
    else s = ms.rect(x0, y, w, h, '#e4572e', e);
    return ms.part('thing', s, ' data-x0="' + ms.r1(x0) + '" data-x1="' + ms.r1(x1) + '"');
  }
  var LONG = ['pencil', 'crayon', 'straw', 'marker', 'ribbon'];
  function dash(x, a, b) { return ln(x, a, x, b, 1.6, ms.RED).replace('/>', ' stroke-dasharray="4 3"/>'); }

  // ================================================================ 1. a straight scale
  // o: { lo, hi, n, u ('kg': the ends are "1 kg", "2 kg"), hl (color 1 interval), at [marks], boxes }
  function line(o) {
    var up = (o.at || []).length > 1 ? 22 : 0, w = 420, x0 = 46, y = 62 + up, X = function (i) { return x0 + w * i / o.n; }, b = '';
    if (o.hl) b += ms.rect(X(0), y - 16, w / o.n, 32, '#fff07a', 'stroke="none"');
    b += ms.part('scale', ln(x0, y, x0 + w, y, 3) + each(o.n + 1, function (i) { return ln(X(i), y - (i % o.n ? 13 : 20), X(i), y + (i % o.n ? 13 : 20), i % o.n ? 2 : 3); }));
    b += ms.num(X(0), y + 50, o.u ? o.lo + ' ' + o.u : o.lo, 26, B) + ms.num(X(o.n), y + 50, o.u ? o.hi + ' ' + o.u : o.hi, 26, B);
    (o.at || []).forEach(function (i, k) { b += arrow(X(i), y - 12, o.at.length > 1 ? 'AB'[k] : ''); });
    if (o.boxes) b += each(o.n - 1, function (i) { return ms.rect(X(i + 1) - 24, y + 24, 48, 34, '#fff'); });
    return ms.svg(x0 + w + 50, 124 + up, b, 'a scale');
  }
  ms.fam('ms_scale', {
    label: 'Intervals on a scale', grades: ['G1', 'G2', 'G3'],
    tiers: function (P) { return P.u ? [{ n: [10] }, { n: [5] }, { n: [4] }] : [{ s: [[100, 10], [100, 2], [50, 5], [20, 2], [20, 4], [40, 4]] }, { s: [[100, 4], [100, 5], [200, 4], [200, 5], [200, 10]] }, { s: [[300, 6], [400, 5], [400, 8], [500, 10], [500, 4], [120, 4], [600, 5], [1000, 4]] }]; },
    make: function (r, t, P) {
      var k = P.ask || 'read', c = {}, lo = 0, hi, n, i, j;
      if (P.u) {
        lo = ri(r, 1, t.k ? 8 : 3); hi = lo + 1; n = pick(r, t.n); var g = 1000 / n;
        if (k === 'worth') { c.prompt = P.q || 'Find what each interval is worth.'; c.picture = line({ lo: lo, hi: hi, n: n, u: 'kg', hl: 1 }); c.frame = '1,000 g ÷ ' + n + ' = [] g'; c.ans = [fmt(g)]; c.leak = 'scale'; c.steps = [st('Count the intervals.', n + ' intervals', 'Count the spaces, not the marks.'), st('Divide 1,000 g by ' + n + '.', '1,000 ÷ ' + n + ' = ' + g, 'Each interval is ' + g + ' g.')]; c.mistake = 'Counted the marks, not the spaces.'; return c; }
        i = ri(r, 1, n - 1); if (t.k === 0 && i > 5) return null;
        c.prompt = P.q || 'Write the mass.'; c.picture = line({ lo: lo, hi: hi, n: n, u: 'kg', at: [i] }); c.frame = (k === 'both' ? 'Each interval is [] g.\n' : '') + '[] kg [] g'; c.ans = (k === 'both' ? [fmt(g)] : []).concat([lo, fmt(g * i)]); c.leak = 'joined'; if (k === 'both' && g === g * i) return null;
        c.meta = { answerText: (k === 'both' ? g + ' g; ' : '') + lo + ' kg ' + g * i + ' g' };
        c.steps = [st('Find what 1 interval is worth.', '1,000 g ÷ ' + n + ' = ' + g + ' g', 'There are ' + n + ' intervals.'), st('Count on from ' + lo + ' kg.', i + ' × ' + g + ' g = ' + g * i + ' g', 'Count the spaces to the arrow.'), st('Write the mass.', lo + ' kg ' + g * i + ' g', 'It is more than ' + lo + ' kg.')]; c.mistake = lo + ' kg ' + i + ' g = counted each interval as 1 g.'; return c;
      }
      j = pick(r, t.s); hi = j[0]; n = j[1]; var v = hi / n;
      var s1 = st('Count the intervals.', n + ' intervals', 'Count the spaces, not the marks.'), s2 = st('Divide ' + fmt(hi) + ' by ' + n + '.', fmt(hi) + ' ÷ ' + n + ' = ' + v, 'Each interval is ' + v + '.');
      c.prompt = P.q || { worth: 'Find what each interval is worth.', read: 'Write the number the arrow points to.', two: 'Write the numbers the arrows point to.', both: 'Find 1 interval. Then read the arrow.', fill: 'Write the numbers on the marks.' }[k];
      c.leak = 'scale';
      if (k === 'worth') { c.picture = line({ lo: 0, hi: hi, n: n, hl: 1 }); c.frame = hi + ' ÷ ' + n + ' = []'; c.ans = [fmt(v)]; if (v === n) return null; c.steps = [s1, s2]; c.mistake = 'Counted the marks, not the spaces.'; return c; }
      if (k === 'fill') { if (n > 5 || n < 4) return null; c.picture = line({ lo: 0, hi: hi, n: n, boxes: 1 }); c.ans = []; for (i = 1; i < n; i++) c.ans.push(fmt(v * i)); c.frame = c.ans.map(function () { return '[]'; }).join(', '); c.leak = 'joined'; c.steps = [s1, s2, st('Count in ' + v + 's.', c.ans.join(', '), 'The last mark is ' + hi + '.')]; c.mistake = 'Counted in 10s.'; return c; }
      i = ri(r, 1, n - 1); if (n > 2 && i === 1 && k !== 'two') return null;
      if (k === 'two') { if (n < 4) return null; j = ri(r, 1, n - 1); if (j <= i) return null; c.picture = line({ lo: 0, hi: hi, n: n, at: [i, j] }); c.frame = 'A = []\nB = []'; c.ans = [fmt(v * i), fmt(v * j)]; c.leak = 'joined'; c.meta = { answerText: 'A = ' + v * i + ', B = ' + v * j }; c.steps = [s1, s2, st('Count in ' + v + 's to each arrow.', 'A = ' + v * i + ', B = ' + fmt(v * j), 'Start at 0.')]; c.mistake = 'Counted the marks in 1s.'; return c; }
      c.picture = line({ lo: 0, hi: hi, n: n, at: [i] });
      if (k === 'both') { if (i < 2) return null; c.frame = 'Each interval is [].\nThe arrow is at [].'; c.ans = [fmt(v), fmt(v * i)]; c.leak = 'joined'; c.meta = { answerText: v + '; ' + v * i }; } else { c.frame = '[]'; c.ans = [fmt(v * i)]; }
      c.steps = [s1, s2, st('Count in ' + v + 's to the arrow.', i > 1 ? i + ' × ' + v + ' = ' + fmt(v * i) : fmt(v), 'Start at 0.')]; c.mistake = i + ' = counted the marks in 1s.'; return c;
    }
  });

  // ================================================================ 2. a round scale
  function dial(o, v) {
    var R = 146, cx = 154, cy = 176, A = function (x) { return (360 * x / o.max - 90) * Math.PI / 180; }, P = function (q, a) { return [cx + q * Math.cos(a), cy + q * Math.sin(a)]; }, b = '<rect x="50" y="4" width="208" height="16" rx="8" fill="' + GRAY + '" stroke="#222" stroke-width="2.5"/>' + ms.rect(142, 20, 24, 14, GRAY);
    b += '<circle cx="154" cy="176" r="146" fill="#dfe6ee" stroke="#222" stroke-width="2.5"/><circle cx="154" cy="176" r="130" fill="#fff" stroke="#222" stroke-width="2"/>';
    b += each(Math.round(o.max / o.minor), function (i) { var x = i * o.minor, a = A(x), big = Math.abs(x / o.every - Math.round(x / o.every)) < 1e-9, p = P(130, a), q = P(big ? 110 : 119, a); return ln(p[0], p[1], q[0], q[1], big ? 3 : 1.8) + (big ? ms.num(P(90, a)[0], P(90, a)[1] + 9, Math.round(x), o.max > 50 ? 21 : 26, B) : ''); });
    b += ms.txt(cx, cy + 48, o.u, 22, B + ' fill="#666"') + ms.part('pointer', ln(cx, cy, P(118, A(v))[0], P(118, A(v))[1], 5, ms.RED)) + '<circle cx="154" cy="176" r="8" fill="#222"/>';
    return ms.svg(308, 326, b, 'a scale');
  }
  ms.fam('ms_dial', {
    label: 'Read a round scale', grades: ['G1', 'G2', 'G3'],
    tiers: function (P) { return P.kind === 'kg' ? [{ m: 5 }, { m: 8 }, { m: 12 }] : [{}, {}, {}]; },
    make: function (r, t, P) {
      var c = { leak: 'scale' }, k = P.kind || 'g', v, a, b;
      if (k === 'g') {
        a = ri(r, 1, 9) * 10; v = t.k === 0 ? a : a + (t.k === 1 ? 2 * ri(r, 1, 2) : 2 * ri(r, 3, 4)); c.picture = dial({ max: 100, minor: 2, every: 10, u: 'g' }, v); c.prompt = P.q || 'Read the scale.'; c.frame = '[] g'; c.ans = [fmt(v)];
        c.steps = [st('Find the number just before the pointer.', String(a), 'Read around from 0.'), v > a ? st('Count on in 2s.', a + ' + ' + (v - a) + ' = ' + v, 'Each small mark is 2 g.') : st('The pointer is on the number.', v + ' g', 'The mass is ' + v + ' g.')]; c.mistake = v > a ? a + (v - a) / 2 + ' = counted the small marks in 1s.' : 'Read the next number.'; return c;
      }
      if (k === 'kg') { v = ri(r, t.k ? 2 : 1, t.m - 1); c.picture = dial({ max: t.m, minor: 0.5, every: 1, u: 'kg' }, v); c.prompt = P.q || 'Write the mass.'; c.frame = '[] kg'; c.ans = [String(v)]; c.steps = [st('Find the pointer.', 'It is on ' + v + '.', 'Start at 0 at the top.'), st('Write the mass.', v + ' kg', 'The unit is kg.')]; c.mistake = 'Read the next number.'; return c; }
      a = ri(r, 1, 3); b = 100 * (t.k === 0 ? pick(r, [1, 5]) : t.k === 1 ? ri(r, 2, 4) : ri(r, 6, 9)); v = a + b / 1000; c.picture = dial({ max: 4, minor: 0.1, every: 1, u: 'kg' }, v); c.prompt = P.q || 'Write the mass.'; c.frame = '[] kg [] g'; c.ans = [a, b]; c.leak = 'joined'; c.meta = { answerText: a + ' kg ' + b + ' g' };
      c.steps = [st('Find the whole kilograms.', a + ' kg', 'The pointer is past ' + a + '.'), st('Count the small marks after ' + a + '.', b / 100 + ' × 100 g = ' + b + ' g', 'Each small mark is 100 g.'), st('Write the mass.', a + ' kg ' + b + ' g', 'Write kg and g.')]; c.mistake = a + ' kg ' + b / 100 + ' g = counted each mark as 1 g.'; return c;
    }
  });

  // ================================================================ 3. a pitcher
  // o: { max, step, big, lab {value: words} } values in mL
  function jug(o, v) {
    var x = 120, w = 140, y0 = 26, h = 260, Y = function (q) { return y0 + h - h * q / o.max; }, b = ms.part('water', ms.rect(x, Y(v), w, y0 + h - Y(v), WATER, 'stroke="none"')) + ln(x, Y(v), x + w, Y(v), 2.5, '#2f7fc1');
    b += each(Math.round(o.max / o.step), function (i) { var q = (i + 1) * o.step, big = q % o.big === 0; return ln(x, Y(q), x + (big ? 36 : 20), Y(q), big ? 2.6 : 1.8); });
    for (var k in o.lab) b += ms.num(x - 12, Y(+k) + 8, o.lab[k], 24, B).replace('text-anchor="middle"', 'text-anchor="end"');
    b += '<path d="M' + (x - 9) + ' 6 L' + x + ' 20 V' + (y0 + h) + ' H' + (x + w) + ' V6" fill="none" stroke="#222" stroke-width="3.4"/><path d="M' + (x + w) + ' 60 C' + (x + w + 52) + ' 56 ' + (x + w + 52) + ' 186 ' + (x + w) + ' 182" fill="none" stroke="#222" stroke-width="3"/>';
    return ms.svg(x + w + 56, y0 + h + 16, b, 'a pitcher');
  }
  ms.fam('ms_pitcher', {
    label: 'Read a pitcher', grades: ['G1', 'G2', 'G3'],
    tiers: function (P) { return P.kind === 'L2' ? [{ n: [2, 4], m: 2 }, { n: [5, 10], m: 2 }, { n: [5, 10, 4], m: 3 }] : P.kind === 'L1' ? [{ n: P.both ? [4] : [2, 4, 4], h: 1 }, { n: P.half ? [10] : [4, 5] }, { n: P.half ? [20] : [10] }] : [{}, {}, {}]; },
    make: function (r, t, P) {
      var c = { leak: 'scale' }, k = P.kind || 'ml', v, i, n, g, o;
      if (k === 'ml') {
        v = t.k === 0 ? 20 * ri(r, 1, 4) : t.k === 1 ? 10 + 20 * ri(r, 0, 4) : 5 + 10 * ri(r, 1, 8); o = { max: 100, step: t.k === 2 || P.five ? 5 : 10, big: 10, lab: { 0: '0', 20: '20', 40: '40', 60: '60', 80: '80', 100: '100' } }; var lo = Math.floor(v / 20) * 20;
        c.picture = jug(o, v); c.prompt = P.q || 'Read the volume.'; c.frame = '[] mL'; c.ans = [fmt(v)]; c.steps = [st('Look at the top of the water.', 'It is ' + (v === lo ? 'on ' + lo : 'past ' + lo) + '.', 'The numbers go up in 20s.'), v === lo ? st('Write the volume.', v + ' mL', 'The unit is mL.') : st('Count on from ' + lo + '.', lo + ' + ' + (v - lo) + ' = ' + v, 'Each ' + (o.step === 5 ? 'small mark is 5 mL.' : 'mark is 10 mL.'))]; c.mistake = 'Read the line above the water.'; return c;
      }
      n = pick(r, t.n); g = 1000 / n; var max = k === 'L2' ? t.m * 1000 : 1000; i = ri(r, 1, max / g - 1); v = i * g; if (k === 'L2' && (v < 1000 || v % 1000 === 0)) return null; if (k === 'L1' && P.both && i < 2 || t.k && k === 'L1' && i > 1 && v === 500) return null;
      o = { max: max, step: g, big: k === 'L2' ? 1000 : g, lab: { 1000: '1 L' } }; if (k === 'L2') { o.lab[2000] = '2 L'; if (t.m === 3) o.lab[3000] = '3 L'; } else if (t.h || P.half) o.lab[500] = '500 mL';
      c.picture = jug(o, v); c.prompt = P.q || 'Write the volume.'; var s1 = st('Find what 1 interval is worth.', '1,000 mL ÷ ' + n + ' = ' + g + ' mL', '1 L has ' + n + ' equal parts.');
      if (k === 'L1') { c.frame = (P.both ? 'Each interval is [] mL.\nThe volume is ' : '') + '[] mL' + (P.both ? '.' : ''); c.ans = (P.both ? [fmt(g)] : []).concat([fmt(v)]); if (P.both) { c.leak = 'joined'; c.meta = { answerText: g + ' mL; ' + v + ' mL' }; } c.steps = [s1, st('Count up to the water.', i > 1 ? i + ' × ' + g + ' = ' + v : v + ' mL', 'The volume is ' + v + ' mL.')]; c.mistake = i + ' = counted the marks in 1s.'; if (t.h && v === 500 && !P.both && n > 2) return null; return c; }
      var L = Math.floor(v / 1000), m = v % 1000; c.frame = (P.both ? 'Each interval is [] mL.\n' : '') + '[] L [] mL'; c.ans = (P.both ? [fmt(g)] : []).concat([L, m]); c.leak = 'joined'; c.meta = { answerText: (P.both ? g + ' mL; ' : '') + L + ' L ' + m + ' mL' };
      c.steps = [s1, st('Count on from ' + L + ' L.', m / g + ' × ' + g + ' = ' + m + ' mL', 'The water is past ' + L + ' L.'), st('Write the volume.', L + ' L ' + m + ' mL', 'Write L and mL.')]; c.mistake = L + ' L ' + m / g + ' mL = counted each mark as 1 mL.'; return c;
    }
  });

  // ================================================================ 4. add the weights
  ms.fam('ms_weights', {
    label: 'Add the weights', grades: ['G1', 'G2'], tiers: [{ n: 2, w: [1, 2, 5, 10, 20] }, { n: 3, w: [1, 2, 5, 10, 20, 50] }, { n: 4, w: [1, 2, 5, 10, 20, 50] }],
    make: function (r, t, P) {
      var w = ms.shuffle(r, t.w).slice(0, t.n).sort(function (a, b) { return b - a; }), s = w.reduce(function (a, b) { return a + b; }, 0), c = {}; if (s > 99) return null;
      var x = 250, b = '<path d="M20 118 Q250 146 ' + (270 + 62 * t.n) + ' 118" fill="#d9dee4" stroke="#222" stroke-width="2.4"/>' + ms.poly([[236, 132], [264, 132], [282, 186], [218, 186]], '#9aa3ad') + lie(pick(r, ['pencil', 'crayon', 'marker']), 60, 200, 92, 24);
      b += w.map(function (q, i) { var a = x + i * 62; return ms.part('weight', '<path d="M' + (a + 18) + ' 72 a9 9 0 0 1 18 0" fill="none" stroke="#222" stroke-width="3"/>' + ms.poly([[a + 10, 72], [a + 44, 72], [a + 54, 118], [a, 118]], '#4a4f57') + ms.txt(a + 27, 103, q + ' g', 17, B + ' fill="#fff"')); }).join('');
      c.prompt = 'Add the weights. Write the mass.'; c.picture = ms.svg(280 + 62 * t.n, 190, b, 'weights on a scale'); c.frame = w.join(' + ') + ' = [] g'; if (P.bare) c.frame = '[] g'; c.ans = [fmt(s)];
      var run = w[0]; c.steps = [st('Start with the heaviest weight.', w[0] + ' g', 'Then add the next one.')].concat(w.slice(1).map(function (q) { run += q; return st('Add ' + q + ' g.', (run - q) + ' + ' + q + ' = ' + run, 'Now it is ' + run + ' g.'); })); c.mistake = t.n + ' = counted the weights.'; return c;
    }
  });

  // ================================================================ 5. a thermometer
  function thermo(max, step, v, y, name) {
    var x0 = 110, w = 380, X = function (q) { return x0 + w * q / max; }, b = '<rect x="56" y="' + (y - 12) + '" width="' + (w + 82) + '" height="24" rx="12" fill="#fff" stroke="#222" stroke-width="2.4"/>' + ms.part('red', ms.rect(60, y - 6, X(v) - 60, 12, ms.RED, 'stroke="none"')) + '<circle cx="58" cy="' + y + '" r="25" fill="' + ms.RED + '" stroke="#222" stroke-width="2.4"/>';
    b += each(Math.round(max / step) + 1, function (i) { var q = i * step, big = q % 10 === 0; return ln(X(q), y + 13, X(q), y + (big ? 34 : 25), big ? 3 : 1.8) + (big ? ms.num(X(q), y + 60, q, 26, B) : ''); });
    return b + ms.txt(x0 + w + 54, y + 9, '°C', 26, B + ' fill="#555"') + (name ? ms.txt(16, y + 10, name, 28, B) : '');
  }
  ms.fam('ms_therm', {
    label: 'Read a thermometer', grades: ['G1', 'G2'], tiers: [{ m: 20, s: [5] }, { m: 20, s: [2] }, { m: 30, s: [2] }],
    make: function (r, t, P) {
      var c = { leak: 'scale' }, s = pick(r, t.s), v = s * ri(r, 1, t.m / s - 1), a;
      if (P.ask === 'warm') {
        s = 2; a = 2 * ri(r, 2, 14); v = 2 * ri(r, 2, 14); var d = Math.abs(a - v); if (t.k === 0 ? d < 10 : t.k === 1 ? d < 4 || d > 8 : d !== 2) return null; var up = !P.cold; c.prompt = 'Which is ' + (up ? 'warmer' : 'colder') + '? Circle A or B.'; c.picture = ms.svg(560, 200, ms.part('A', thermo(30, 2, a, 34, 'A')) + ms.part('B', thermo(30, 2, v, 136, 'B')), '2 thermometers');
        c.choices = { items: ['A', 'B'], right: (a > v) === up ? 0 : 1, why: (a > v) === up ? ['', 'the red line is ' + (up ? 'shorter' : 'longer')] : ['the red line is ' + (up ? 'shorter' : 'longer'), ''], style: 'circle' }; c.steps = [st('Read both thermometers.', 'A is ' + a + ' °C. B is ' + v + ' °C.', 'Each mark is 2 °C.'), st('Compare.', Math.max(a, v) + ' > ' + Math.min(a, v) + ': ' + 'AB'[c.choices.right], 'AB'[c.choices.right] + ' is ' + (up ? 'warmer' : 'colder') + '.')]; return c;
      }
      if (v % 10 === 0 && t.k) return null; if (v === s) return null; var lo = Math.floor(v / 10) * 10, n = 10 / s;
      c.prompt = P.q || 'Read the thermometer.'; c.picture = ms.svg(560, 100, thermo(t.m, s, v, 34), 'a thermometer'); c.frame = P.bare ? '[] °C' : '1 mark = [] °C\n[] °C'; c.ans = P.bare ? [String(v)] : [String(s), String(v)]; if (!P.bare) c.leak = 'joined'; if (!P.bare) c.meta = { answerText: s + ' · ' + v + ' °C' };
      c.steps = [st('Find what 1 mark is worth.', '10 ÷ ' + n + ' = ' + s, 'There are ' + n + ' spaces from 0 to 10.'), v === lo ? st('Read the end of the red line.', v + ' °C', 'It is on a number.') : st('Count on from ' + lo + '.', lo + ' + ' + (v - lo) + ' = ' + v, 'Count in ' + s + 's.')]; c.mistake = lo + (v - lo) / s + ' = counted the marks in 1s.'; return c;
    }
  });

  // ================================================================ 6. rulers: half and quarter inches, mm
  function ruler(n, sub, wpu, y, x0, every) {   // sub: small marks in 1 unit
    return ms.rect(x0 - 14, y, n * wpu + 28, 62, WOOD, 'stroke="#222" stroke-width="2"') + each(n * sub + 1, function (i) { var x = x0 + i * wpu / sub, big = i % sub === 0, half = i % (sub / 2) === 0; return ln(x, y, x, y + (big ? 28 : half ? 20 : 13), big ? 2.6 : 1.6) + (big ? ms.num(x, y + 52, (i / sub) * (every || 1), 20, B) : ''); });
  }
  var HF = { 2: ['1/2'], 4: ['1/4', '2/4', '3/4'] };
  ms.fam('ms_inch', {
    label: 'Half and quarter inches', grades: ['G2', 'G3', 'G4'],
    tiers: function (P) { return P.ask === 'mm' ? [{ n: 3 }, { n: 4 }, { n: 6 }] : [{ lo: 1, hi: 2, n: 3 }, { lo: 2, hi: 4, n: 5 }, { lo: 4, hi: 6, n: 7 }]; },
    make: function (r, t, P) {
      var c = {}, d = P.d || 2, w, x0 = 30, wpu, f, x, b, th = pick(r, LONG);
      if (P.ask === 'mm') {   // the arrows on a ruler in mm (0, 10, 20 ...)
        var one = P.one, mk = function () { return t.k ? ri(r, 2, t.n * 10 - 2) : 5 + 10 * ri(r, 0, t.n - 1); }, a = mk(), a2 = mk(); if (a % 10 === 0 || a2 % 10 === 0 || !one && a2 - a < 6 || t.k === 0 && (a % 5 || a2 % 5) || t.k && a % 5 === 0) return null; wpu = 480 / t.n;
        b = ruler(t.n, 10, wpu, 70, x0, 10) + arrow(x0 + a * wpu / 10, 68, 'A') + (one ? '' : arrow(x0 + a2 * wpu / 10, 68, 'B')); c.picture = ms.svg(540, 136, b, 'a ruler in mm'); c.prompt = one ? 'Find the length that arrow A points to.' : 'Find the lengths that the arrows point to.'; c.frame = one ? 'A = [] mm' : 'A = [] mm\nB = [] mm'; c.ans = one ? [String(a)] : [String(a), String(a2)]; c.leak = one ? 'scale' : 'joined'; if (!one) c.meta = { answerText: 'A = ' + a + ' mm, B = ' + a2 + ' mm' };
        c.steps = [a].concat(one ? [] : [a2]).map(function (q, i) { var l = Math.floor(q / 10) * 10; return st('Read arrow ' + 'AB'[i] + '.', l ? l + ' + ' + (q - l) + ' = ' + q : q + ' mm', 'Start at ' + l + '. Each small mark is 1 mm.'); }); if (one) c.steps.unshift(st('Look at the numbers.', '0, 10, 20', 'They go up in 10s.')); c.mistake = 'Counted the marks from the wrong number.'; return c;
      }
      w = ri(r, t.lo, t.hi); f = d === 4 ? pick(r, [1, 3]) : 1; wpu = Math.min(96, 560 / t.n); x = x0 + (w + f / d) * wpu; var F = w + ' ' + f + '/' + d;
      if (P.ask === 'mark') { b = ruler(t.n, 4, wpu, 8, x0) + ms.part('arrow', ms.poly([[x - 9, 92], [x + 9, 92], [x, 74]], ms.RED, 'stroke="none"'), ' data-x="' + ms.r1(x) + '"'); c.picture = ms.svg(x0 + t.n * wpu + 20, 96, b, 'a ruler'); c.prompt = 'Write the mark the arrow points to.'; }
      else { b = lie(th, x0, x, 8, 28) + dash(x0, 36, 50) + dash(x, 22, 50) + ruler(t.n, d, wpu, 50, x0); c.picture = ms.svg(x0 + t.n * wpu + 20, 116, b, 'a ruler'); c.prompt = 'Measure the ' + th + ' to the nearest ' + (d === 2 ? 'half' : 'quarter') + ' inch.'; }
      c.frame = '[] inches'; c.ans = [String(w), String(f), String(d)]; c.join = '/'; c.leak = 'joined'; c.meta = { format: 'mixed', answerText: F };
      c.steps = [st('Find the last whole inch before the end.', w + (w === 1 ? ' inch' : ' inches'), 'The end is past ' + w + '.'), st('Count the ' + (d === 2 ? 'halves' : 'quarters') + ' after ' + w + '.', f + '/' + d, 'Each space is 1/' + d + ' of an inch.'), st('Write the length.', F, 'It is ' + F + ' inches.')]; c.mistake = w + 1 + ' = went to the next whole inch.'; return c;
    }
  });

  // ================================================================ 7. an object over cubes or paper clips
  function clip(x, y, w) { return '<rect x="' + (x + 2) + '" y="' + y + '" width="' + (w - 4) + '" height="20" rx="10" fill="none" stroke="#5b6570" stroke-width="3"/><rect x="' + (x + 12) + '" y="' + (y + 5) + '" width="' + (w - 24) + '" height="10" rx="5" fill="none" stroke="#5b6570" stroke-width="2.4"/>'; }
  ms.fam('ms_cubelen', {
    label: 'Measure with cubes', grades: ['K', 'G1'],
    tiers: function (P) { return P.unit === 'clips' ? [{ lo: 1, hi: 2 }, { lo: 3, hi: 4 }, { lo: 5, hi: 6 }] : [{ lo: 2, hi: 4 }, { lo: 5, hi: 7 }, { lo: 8, hi: 10 }]; },
    make: function (r, t, P) {
      var c = {}, n = ri(r, t.lo, t.hi), cl = P.unit === 'clips', w = cl ? 78 : 44, x0 = 16, off = P.off ? ri(r, 1, 3) : 0, th = pick(r, cl ? ['pencil', 'marker', 'straw'] : LONG), u = cl ? 'paper clip' : 'cube', us = u + (n === 1 ? '' : 's'), g1 = P.look === 'g1', col = g1 ? '#7dc26d' : '#f7c325', b;
      if (P.tall) { var H = 34; b = ln(10, 12 + n * H, 200, 12 + n * H, 3) + ms.part('units', each(n, function (i) { return ms.rect(60, 12 + i * H, H, H, col); })); c.picture = ms.svg(210, 18 + n * H, b, 'a tower'); c.prompt = P.q || 'How tall is the tower? Count the cubes.'; c.frame = 'It is [] cubes tall.'; }
      else {
        if (n === 1 && !cl) return null; if (P.half && n % 2) return null;
        var tot = n + off + (P.off || P.more ? ri(r, 0, 2) : 0); b = lie(th, x0 + off * w, x0 + (off + n) * w, 8, 26) + dash(x0 + off * w, 4, 46) + dash(x0 + (off + n) * w, 4, 46) + ms.part('units', each(tot, function (i) { return cl ? clip(x0 + i * w, 48, w) : ms.rect(x0 + i * w, 46, w, 40, g1 && (i < off || i >= off + n) ? '#e8e8e8' : col) + (g1 ? '' : '<circle cx="' + (x0 + i * w + w / 2) + '" cy="66" r="9" fill="none" stroke="#c98d00" stroke-width="1.6"/>'); }));
        c.picture = ms.svg(x0 * 2 + tot * w, 90, b, 'a ' + th + ' and ' + u + 's');
        if (P.ask === 'claim') {
          var say = P.gap ? n : off ? n + off : r() < 0.4 ? n : n + pick(r, [-1, 1]); if (off && r() < 0.4) say = n; c.prompt = 'Tiny says: “The ' + th + ' is ' + say + ' ' + u + (say === 1 ? '' : 's') + ' long.” Is Tiny right? Circle Yes or No.'; c.choices = { items: ['Yes', 'No'], right: say === n ? 0 : 1, why: say === n ? ['', 'count only the ' + u + 's under the ' + th] : ['counted ' + u + 's that are not under it', ''], style: 'circle' };
          c.steps = [st('Look at both ends of the ' + th + '.', off ? 'It starts at ' + u + ' ' + (off + 1) + '.' : 'It starts at the first ' + u + '.', 'Count only the ' + u + 's under it.'), st('Count.', n + ' ' + us + ': ' + (say === n ? 'Yes' : 'No'), 'The ' + th + ' is ' + n + ' ' + us + ' long.')]; return c;
        }
        c.prompt = off ? 'The ' + th + ' starts over ' + u + ' ' + (off + 1) + '. How many ' + u + 's long is it?' : P.q ? ms.say(P.q, { x: th }) : 'How many ' + u + 's long is the ' + th + '?'; c.frame = 'It is [] ' + (cl ? 'paper clips' : 'cubes') + ' long.';
      }
      c.ans = [String(n)]; c.leak = 'joined'; c.steps = [st(P.tall ? 'Start at the bottom.' : 'Start where the ' + th + ' starts.', off ? 'Start at ' + u + ' ' + (off + 1) + '.' : '1', 'Point to each ' + u + '.'), st('Count to the ' + (P.tall ? 'top' : 'other end') + '.', n + ' ' + us, 'It is ' + n + ' ' + us + (P.tall ? ' tall.' : ' long.'))]; c.mistake = off ? n + off + ' = counted all the ' + u + 's from the first one.' : n + 1 + ' = counted one ' + u + ' 2 times.'; return c;
    }
  });

  // ================================================================ 8. jumps of 10 and 1 on a number line
  ms.fam('ms_jumps', {
    label: 'Jumps on a number line', grades: ['G1', 'G2', 'G3'], tiers: [{ T: [1, 2], O: [1, 2] }, { T: [3, 3], O: [2, 4] }, { T: [4, 5], O: [4, 6] }],
    make: function (r, t, P) {
      var op = P.op || '+', T = ri(r, t.T[0], t.T[1]), O = P.tens ? 0 : ri(r, t.O[0], t.O[1]), b = 10 * T + O, a = ri(r, 11, 98), add = op === '+', s = add ? a + b : a - b, c = {}, i; if (s > 99 || s < 5 || a % 10 === 0 || add && a % 10 + O > 9 || !add && a % 10 < O || s === b || a === b) return null;
      var lo = Math.min(a, s) - 3, hi = Math.max(a, s) + 3, w = 560, X = function (q) { return 20 + w * (q - lo) / (hi - lo); }, y = 78, g = ln(12, y, 28 + w, y, 3), at = a, show = P.ask === 'write' || 1;
      var js = []; for (i = 0; i < T; i++) js.push(10); for (i = 0; i < O; i++) js.push(1); var arcs = js.map(function (j) { var z = add ? at + j : at - j, x1 = X(at), x2 = X(z), h = j === 10 ? 46 : 16, o = '<path d="M' + ms.r1(x1) + ' ' + y + ' Q' + ms.r1((x1 + x2) / 2) + ' ' + (y - h * 1.5) + ' ' + ms.r1(x2) + ' ' + y + '" fill="none" stroke="' + (j === 10 ? '#2f6fd1' : '#e4572e') + '" stroke-width="3" data-jump="' + ms.r1(x1) + ',' + ms.r1(x2) + '"/>' + (j === 10 ? ms.txt((x1 + x2) / 2, y - h * 0.75 - 6, (add ? '+' : MINUS) + '10', 17, B) : ''); at = z; return o + ln(x2, y - 6, x2, y + 6, 2); }).join('');
      g += ln(X(a), y - 10, X(a), y + 10, 3) + ms.txt(X(a), y + 32, a, 20, B) + ms.part('jumps', arcs) + (P.ask === 'write' ? ms.txt(X(s), y + 32, s, 20, B) : ms.rect(X(s) - 21, y + 14, 42, 28, '#fff'));
      if (Math.abs(X(a) - X(s)) < 60) return null;
      c.picture = ms.svg(w + 40, 124, g, 'a number line'); c.leak = 'joined';
      if (P.ask === 'write') { c.prompt = 'Write the number sentence for these jumps.'; c.frame = '[] ' + op + ' [] = []'; c.ans = [a, b, s]; c.meta = { answerText: a + ' ' + op + ' ' + b + ' = ' + s }; }
      else { c.prompt = P.q ? ms.say(P.q, { a: a, b: b }) : 'Find ' + a + ' ' + op + ' ' + b + '. Use the jumps.'; c.frame = a + ' ' + op + ' ' + b + ' = []' + (P.u ? ' ' + P.u : ''); c.ans = [s]; }
      var mid = add ? a + 10 * T : a - 10 * T; c.steps = [st('Start at ' + a + '.', String(a), add ? 'Jump forward to add.' : 'Jump back to subtract.'), st('Jump the tens.', a + ' ' + op + ' ' + 10 * T + ' = ' + mid, T + (T === 1 ? ' jump of 10.' : ' jumps of 10.'))]; if (O) c.steps.push(st('Jump the ones.', mid + ' ' + op + ' ' + O + ' = ' + s, O + (O === 1 ? ' jump of 1.' : ' jumps of 1.'))); if (P.ask === 'write') c.steps.push(st('Write the number sentence.', a + ' ' + op + ' ' + b + ' = ' + s, 'The jumps make ' + b + '.')); c.mistake = add && a <= b ? 'Jumped the wrong way.' : (add ? a - b : a + b) + ' = jumped the wrong way.'; return c;
    }
  });
  ms.lie = lie; ms.ruler = ruler; ms.dash = dash; ms.ln = ln; ms.each = each; ms.WATER = WATER;
  if (typeof module !== 'undefined' && module.exports) module.exports = { strand: 'scales2', strandId: 'measurement' };
})(typeof window !== 'undefined' ? window : (typeof globalThis !== 'undefined' ? globalThis : this));
