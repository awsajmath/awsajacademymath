/* Measurement, round 2: comparing and ordering things in the lessons' own pictures (kindergarten to Grade 1).
 *
 *   ms_abc    2 to 4 bars, lines, towers or glasses of water with letters: order them, the longest (most), the word, the sign
 *   ms_full   how full is the glass: empty, nearly empty, half full, nearly full, full
 *   ms_cups   containers and the cups that fill them: count, compare
 *   ms_groups count each group, find the total, more or fewer
 *   ms_bal    things that balance cubes: how much heavier, heavier or lighter, order
 *   ms_both   measure 2 things on a ruler, then compare
 *   ms_string compare with a string
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? require('../regen.js') : null);
  var ms = (root && root.RegenMs) || (typeof require !== 'undefined' ? require('./ms_kit.js') : null);
  if (Regen && ms && !ms.lie && typeof require !== 'undefined') require('./scales2.js');
  if (!Regen || !ms || !ms.lie) throw new Error('things2.js: load regen.js, ms_kit.js and scales2.js first');
  var ri = ms.ri, pick = ms.pick, st = ms.st, MINUS = ms.MINUS, B = ' font-weight="700"', AB = 'ABCD', ln = ms.ln, each = ms.each;
  var COL = ['#2f6fd1', '#e07b1a', '#2f9b4b', '#e5589a'];

  // sizes for n things: gap = the least difference; all different
  function sizes(r, n, lo, hi, gap) { var v = [], g = 0, x; while (v.length < n && g++ < 80) { x = ri(r, lo, hi); if (v.every(function (y) { return Math.abs(x - y) >= gap; })) v.push(x); } return v.length === n ? v : null; }
  function glass(x, y, w, h, f) { return ms.part('glass', (f > 0 ? ms.rect(x, y + h * (1 - f), w, h * f, ms.WATER, 'stroke="none"') : ms.rect(x, y + h, w, 0, ms.WATER, 'stroke="none"')) + '<path d="M' + x + ' ' + y + ' V' + (y + h) + ' H' + (x + w) + ' V' + y + '" fill="none" stroke="#222" stroke-width="3"/>'); }
  // the picture of the lettered things; v = sizes (bars: cm; towers: cubes; water: tenths)
  function things(k, v, lab) {
    var n = v.length, b = '', w, i, m = Math.max.apply(0, v), s;
    if (k === 'water') { w = 110 * n + 10; for (i = 0; i < n; i++) b += glass(20 + 110 * i, 8, 70, 130, v[i] / 10) + ms.txt(55 + 110 * i, 168, AB[i], 24, B); return ms.svg(w, 176, b, 'glasses of water'); }
    if (k === 'tower') { s = Math.min(26, 200 / m); w = 90 * n + 20; for (i = 0; i < n; i++) b += ms.part('unit', each(v[i], function (j) { return ms.rect(35 + 90 * i, 8 + m * s - (j + 1) * s, 44, s, COL[i], 'stroke="#222" stroke-width="1.6"'); })) + ms.txt(57 + 90 * i, 36 + m * s, AB[i], 24, B); return ms.svg(w, m * s + 46, b + ln(10, 8 + m * s, w - 10, 8 + m * s, 3), 'towers'); }
    s = 400 / Math.max(m, 6); b = '<line x1="50" y1="0" x2="50" y2="' + 46 * n + '" stroke="#555" stroke-width="2" stroke-dasharray="4 3"/>';
    for (i = 0; i < n; i++) { var y = 8 + 46 * i; b += ms.txt(22, y + 23, AB[i], 24, B) + ms.part('len', k === 'line' ? '<line x1="50" y1="' + (y + 15) + '" x2="' + ms.r1(50 + v[i] * s) + '" y2="' + (y + 15) + '" stroke="' + COL[i] + '" stroke-width="9" stroke-dasharray="1 11" stroke-linecap="round"/>' : ms.rect(50, y, v[i] * s, 30, COL[i], 'stroke="#222" stroke-width="2"'), ' data-v="' + v[i] + '"') + (lab ? ms.txt(50 + v[i] * s + 34, y + 23, v[i] + ' cm', 20, B) : ''); }
    return ms.svg(lab ? 530 : 470, 46 * n + 6, b, k === 'line' ? 'lines' : 'bars');
  }
  var W = { bar: ['longest', 'shortest', 'longer', 'shorter', 'bar', 'long'], line: ['longest', 'shortest', 'longer', 'shorter', 'line', 'long'], tower: ['tallest', 'shortest', 'taller', 'shorter', 'tower', 'tall'], water: ['most water', 'least water', 'more', 'less', 'glass', 'full'] };
  ms.fam('ms_abc', {
    label: 'Compare and order', grades: ['PK', 'K', 'G1', 'G2'],
    tiers: [{ g: 4, n: 2 }, { g: 2, n: 3 }, { g: 1, n: 4 }],
    make: function (r, t, P) {
      var k = P.pic || 'bar', a = P.ask || 'order', w = W[k], water = k === 'water', n = a === 'word' || a === 'sign' ? 2 : P.n || (a === 'order' ? 3 : Math.min(4, t.n + (P.n3 ? 1 : 0))), top = k === 'tower' ? 9 : water ? 10 : 14, g = water ? Math.min(t.g, 3) : t.g, c = {};
      if (n >= 3 && g > 3) g = 3; if (n === 4 && g > 2) g = 2; var v = sizes(r, n, water ? 1 : 3, top, g), i, small = P.down ? 0 : 1; if (!v) return null;
      if (t.g < 4) { var s0 = v.slice().sort(function (x, y) { return x - y; }), dmin = Math.min.apply(0, s0.slice(1).map(function (x, j) { return x - s0[j]; })); if (dmin !== g) return null; }
      var ord = v.map(function (x, j) { return j; }).sort(function (x, y) { return P.down ? v[y] - v[x] : v[x] - v[y]; }), let_ = function (o) { return o.map(function (j) { return AB[j]; }).join(', '); };
      var cmp = water ? 'Look at the height of the water.' : k === 'tower' ? 'All start on the same line. Look at the tops.' : 'All start on the same line. Look at the ends.';
      c.picture = things(k, v, P.lab);
      if (a === 'order') {
        var f = w[P.down ? 0 : 1], q = P.q || (water ? 'Order the glasses. Start with the ' + f + '.' : 'Order the ' + w[4] + 's. Start with the ' + f + '.'); c.prompt = q;
        c.choices = ms.choices(r, let_(ord), [[let_(ord.slice().reverse()), 'started at the wrong end'], [let_([ord[1], ord[0], ord[2]]), 'mixed up the first 2'], [let_([ord[0], ord[2], ord[1]]), 'mixed up the last 2']], 3);
        c.steps = [st('Find the ' + f + '.', AB[ord[0]], cmp), st('Find the next one.', AB[ord[1]], 'Look at the 2 that are left.'), st('Write the order.', let_(ord), 'The last one is ' + AB[ord[2]] + '.')]; c.mistake = 'Started at the wrong end.'; return c;
      }
      if (a === 'word') {
        i = v[0] > v[1] ? 0 : 1; c.prompt = water ? 'Glass A has ___ water than glass B. Circle the word.' : 'A is ___ than B. Circle the word.'; var it = [w[2], w[3]]; c.choices = { items: it, right: i, why: it.map(function (x, j) { return j === i ? '' : 'that is true for B'; }), style: 'circle' };
        c.steps = [st('Look at A. Then look at B.', 'A and B', cmp), st('Choose the word for A.', it[i], water ? 'A has ' + it[i] + ' water than B.' : 'A is ' + it[i] + ' than B.')]; return c;
      }
      if (a === 'sign') {
        if (water && r() < 0.2 && t.g === 2) { v[1] = v[0]; c.picture = things(k, v, P.lab); } var sg = v[0] < v[1] ? '<' : v[0] > v[1] ? '>' : '='; c.prompt = 'Compare the water. Circle the sign for A ___ B.'; c.choices = { items: ['<', '>', '='], right: '<>='.indexOf(sg), why: ['<', '>', '='].map(function (x) { return x === sg ? '' : 'turned the sign the wrong way'; }), style: 'circle' }; c.steps = [st('Compare A and B.', sg === '=' ? 'the same' : 'A is ' + (water ? (sg === '>' ? 'more' : 'less') : sg === '>' ? w[2] : w[3]), cmp), st('Choose the sign.', 'A ' + sg + ' B', 'The open side goes to the bigger one.')]; return c;
      }
      small = a === 'least'; i = v.indexOf(small ? Math.min.apply(0, v) : Math.max.apply(0, v)); f = n === 2 ? (water ? w[small ? 3 : 2] + ' water' : w[small ? 3 : 2]) : w[small ? 1 : 0];
      c.prompt = water ? 'Circle the glass with ' + (n === 2 ? '' : 'the ') + f + '.' : 'Circle the ' + f + ' ' + w[4] + '.'; c.choices = { items: v.map(function (x, j) { return AB[j]; }), right: i, why: v.map(function (x, j) { return j === i ? '' : 'one is ' + (small ? 'smaller' : 'bigger') + ' than this'; }), style: 'circle' };
      c.steps = [st('Look at all of them.', c.choices.items.join(', '), cmp), st('Choose the ' + (small ? 'smallest' : 'biggest') + '.', AB[i], AB[i] + ' is the answer.')]; return c;
    }
  });

  // ================================================================ 2. how full?
  var FULL = [['empty', 0], ['nearly empty', 0.12], ['half full', 0.5], ['nearly full', 0.86], ['full', 1]];
  ms.fam('ms_full', {
    label: 'Full and empty', grades: ['PK', 'K', 'G1'],
    tiers: [{ f: [0, 4], n: 2 }, { f: [1, 3, 0, 4], n: 3 }, { f: [1, 2, 3], n: 4 }],
    make: function (r, t, P) {
      var a = pick(r, t.f), c = {}, all = [0, 1, 2, 3, 4], ord = all.filter(function (x) { return x !== a && (P.nohalf ? x !== 2 && a !== 2 : 1); }), o; if (P.nohalf && a === 2) return null;
      if (t.k === 0) ord = [4 - a]; else ord = ms.shuffle(r, ord); o = ms.shuffle(r, [a].concat(ord.slice(0, t.n - 1)));
      var w = r() < 0.5 ? 70 : 100, h = 130, i = o.indexOf(a);
      if (P.ask === 'which') {
        c.prompt = 'Circle the glass that is ' + FULL[a][0] + '.'; c.picture = ms.svg(110 * o.length + 10, 176, o.map(function (x, j) { return glass(20 + 110 * j, 8, 70, 130, FULL[x][1]) + ms.txt(55 + 110 * j, 168, AB[j], 24, B); }).join(''), 'glasses'); c.choices = { items: o.map(function (x, j) { return AB[j]; }), right: i, why: o.map(function (x) { return x === a ? '' : 'this glass is ' + FULL[x][0]; }), style: 'circle' };
      } else { o.sort(function (x, y) { return x - y; }); i = o.indexOf(a); c.prompt = 'Circle the word' + (t.k ? 's' : '') + ' for the glass.'; c.picture = ms.svg(w + 40, h + 16, glass(20, 8, w, h, FULL[a][1]), 'a glass'); c.choices = { items: o.map(function (x) { return FULL[x][0]; }), right: i, why: o.map(function (x) { return x === a ? '' : 'look at the top of the water'; }), style: 'circle' }; }
      c.steps = [st('Look at the top of the water.', a ? 'the blue part' : 'no water', a === 4 ? 'The water is at the top.' : a === 0 ? 'There is no water.' : a === 2 ? 'The water is in the middle.' : a === 1 ? 'There is a little water.' : 'There is a little space at the top.'), st('Choose the answer.', c.choices.items[i], P.ask === 'which' ? 'Glass ' + AB[i] + ' is ' + FULL[a][0] + '.' : 'The glass is ' + FULL[a][0] + '.')]; return c;
    }
  });

  // ================================================================ 3. cups that fill a container
  function box(kind, x, y, w, h) {   // the bottom left corner is (x, y)
    if (kind === 'bucket') return '<path d="M' + x + ' ' + (y - h) + ' H' + (x + w) + ' L' + (x + w - 14) + ' ' + y + ' H' + (x + 14) + ' Z" fill="' + ms.WATER + '" stroke="#222" stroke-width="3"/><path d="M' + x + ' ' + (y - h) + ' Q' + (x + w / 2) + ' ' + (y - h - 26) + ' ' + (x + w) + ' ' + (y - h) + '" fill="none" stroke="#222" stroke-width="2.4"/>';
    var s = ms.rect(x, y - h + 10, w, h - 10, ms.WATER, 'stroke="none"') + '<path d="M' + x + ' ' + (y - h) + ' V' + y + ' H' + (x + w) + ' V' + (y - h) + '" fill="none" stroke="#222" stroke-width="3"/>';
    if (kind === 'pitcher') s += '<path d="M' + (x + w) + ' ' + (y - h + 20) + ' q30 4 30 28 q0 26 -30 28" fill="none" stroke="#222" stroke-width="3"/>';
    if (kind === 'bottle') s += '<path d="M' + x + ' ' + (y - h) + ' L' + (x + w / 3) + ' ' + (y - h - 16) + ' V' + (y - h - 30) + ' M' + (x + w) + ' ' + (y - h) + ' L' + (x + 2 * w / 3) + ' ' + (y - h - 16) + ' V' + (y - h - 30) + '" fill="none" stroke="#222" stroke-width="3"/>';
    return s;
  }
  function cup(x, y) { return '<path d="M' + x + ' ' + y + ' H' + (x + 30) + ' L' + (x + 25) + ' ' + (y + 28) + ' H' + (x + 5) + ' Z" fill="#a9d4f4" stroke="#222" stroke-width="2" data-cup="1"/>'; }
  var CON = ['pitcher', 'bucket', 'bottle', 'glass'];
  function cupset(x, kind, n, L) { var w = { pitcher: 80, bucket: 96, bottle: 60, glass: 60 }[kind], b = box(kind, x + 90 - w / 2, 140, w, 60 + n * 5); b += ms.part('cups', each(n, function (i) { var row = Math.floor(i / 5), k = Math.min(5, n - row * 5); return cup(x + 90 - k * 17 + (i % 5) * 34 + 2, 152 + 34 * row); })); return b + (L ? ms.txt(x + 90, 252, L, 26, B) : ''); }
  ms.fam('ms_cups', {
    label: 'How many cups fill it?', grades: ['PK', 'K', 'G1'], tiers: [{ lo: 2, hi: 4, g: 2, n: 2 }, { lo: 5, hi: 7, g: 1, n: 2 }, { lo: 8, hi: 10, g: 1, n: 3 }],
    make: function (r, t, P) {
      var c = {}, k = P.ask || 'count', n = ri(r, Math.max(2, t.lo), t.hi), kd = ms.shuffle(r, CON), i;
      if (k === 'count') { c.prompt = 'Count the full cups that fill the ' + kd[0] + '.'; c.picture = ms.svg(200, 226, cupset(10, kd[0], n), 'a ' + kd[0] + ' and cups'); c.frame = P.cap ? 'The capacity is [] cups.' : '[] cups fill the ' + kd[0] + '.'; c.ans = [String(n)]; c.steps = [st('Point to each cup. Count.', each(n, function (j) { return (j ? ', ' : '') + (j + 1); }), 'Count every cup one time.'), st('Write the number.', n + ' cups', 'The ' + kd[0] + ' holds ' + n + ' cups.')]; c.mistake = 'Counted a cup 2 times.'; c.leak = 'joined'; return c; }
      var m = k === 'sign' ? 2 : P.n || t.n, v = [], g = 0; while (v.length < m && g++ < 60) { i = ri(r, Math.max(1, t.lo - 2), t.hi); if (v.indexOf(i) < 0 || k === 'sign' && r() < 0.4) v.push(i); } if (v.length < m || m === 2 && v[0] !== v[1] && Math.abs(v[0] - v[1]) < t.g || Math.max.apply(0, v) < t.lo) return null;
      c.picture = ms.svg(200 * m + 10, 262, v.map(function (x, j) { return cupset(10 + 200 * j, kd[j], x, AB[j]); }).join(''), 'containers and cups'); var cs = v.map(function (x, j) { return AB[j] + ': ' + x; }).join(', ');
      if (k === 'sign') { var sg = v[0] < v[1] ? '<' : v[0] > v[1] ? '>' : '='; c.prompt = 'Count the cups. Write <, > or =.'; c.frame = 'A: [] cups\nB: [] cups\nA [] B'; c.ans = [String(v[0]), String(v[1]), sg]; c.leak = 'joined'; c.meta = { answerText: v[0] + ' ' + sg + ' ' + v[1] }; c.steps = [st('Count the cups.', cs, 'Count A. Then count B.'), st('Write the sign.', v[0] + ' ' + sg + ' ' + v[1], 'The open side goes to the bigger number.')]; c.mistake = 'Turned the sign the wrong way.'; return c; }
      if (v[0] === v[1]) return null; var less = k === 'less', w = less ? Math.min.apply(0, v) : Math.max.apply(0, v); i = v.indexOf(w); c.prompt = 'Circle the container with the ' + (less ? (m > 2 ? 'smallest' : 'smaller') : m > 2 ? 'greatest' : 'greater') + ' capacity.';
      c.choices = { items: v.map(function (x, j) { return AB[j]; }), right: i, why: v.map(function (x, j) { return j === i ? '' : 'it holds ' + (less ? 'more' : 'fewer') + ' cups'; }), style: 'circle' }; c.steps = [st('Count the cups.', cs, 'Each cup is the same size.'), st('Choose the ' + (less ? 'smallest' : 'greatest') + ' number.', w + (w === 1 ? ' cup: ' : ' cups: ') + AB[i], AB[i] + ' holds the ' + (less ? 'least' : 'most') + '.')]; return c;
    }
  });

  // ================================================================ 4. count each group, find the total
  var OB = [['apple', 'apples'], ['car', 'cars'], ['star', 'stars'], ['fish', 'fish'], ['ball', 'balls'], ['duck', 'ducks'], ['flower', 'flowers'], ['banana', 'bananas'], ['shell', 'shells'], ['balloon', 'balloons']];
  ms.fam('ms_groups', {
    label: 'Count each group', grades: ['PK', 'K', 'G1'], tiers: [{ lo: 1, hi: 3, g: 1 }, { lo: 3, hi: 5, g: 1 }, { lo: 5, hi: 8, g: 1 }],
    make: function (r, t, P) {
      var o = ms.shuffle(r, OB), a = ri(r, t.lo, t.hi), b = ri(r, t.lo, t.hi), c = {}, k = P.ask || 'total', X = o[0], Y = o[1]; if (a === b || Math.max(a, b) < 3 || a + b === a) return null;
      var grp = function (x, n, ob) { return '<rect x="' + x + '" y="4" width="230" height="124" rx="22" fill="#fdf8ee" stroke="#8a744c" stroke-width="2"/>' + ms.part('grp', each(n, function (i) { return '<g data-one="1">' + Regen.drawObj(ob[0], x + 34 + (i % 4) * 54, n > 4 ? 38 + Math.floor(i / 4) * 54 : 66, 42) + '</g>'; }), ' data-n="1"'); };
      c.picture = ms.svg(490, 132, grp(4, a, X) + grp(254, b, Y), X[1] + ' and ' + Y[1]);
      if (k !== 'total') { var more = k === 'more', i = (a > b) === more ? 0 : 1; c.prompt = 'Count each group. Circle the group with ' + k + '.'; c.choices = { items: [X[1], Y[1]], right: i, why: [0, 1].map(function (j) { return j === i ? '' : 'this group has ' + (more ? 'fewer' : 'more'); }), style: 'circle' }; c.steps = [st('Count each group.', a + ' ' + X[1] + ', ' + b + ' ' + Y[1], 'Point to each one.'), st('Compare the numbers.', (more ? Math.max(a, b) : Math.min(a, b)) + ': ' + [X[1], Y[1]][i], 'It has ' + k + '.')]; return c; }
      var nm = function (x) { return x[1].charAt(0).toUpperCase() + x[1].slice(1); }; c.prompt = 'Count each group. Find the total.'; c.frame = nm(X) + ': []\n' + nm(Y) + ': []\nTotal: []'; c.ans = [a, b, a + b].map(String); c.leak = 'joined'; c.meta = { answerText: X[1] + ' ' + a + ', ' + Y[1] + ' ' + b + ', total ' + (a + b) };
      c.steps = [st('Count the ' + X[1] + '.', String(a), 'Point to each one.'), st('Count the ' + Y[1] + '.', String(b), 'Point to each one.'), st('Count all.', a + ' + ' + b + ' = ' + (a + b), 'The total is ' + (a + b) + '.')]; c.mistake = 'Counted one group only.'; return c;
    }
  });

  // ================================================================ 5. things that balance cubes
  var HE = ['book', 'can', 'apple', 'cup', 'ball', 'bag', 'pear', 'shoe', 'melon', 'bottle'];
  function plank(x, n, name, L) { return ln(x + 6, 150, x + 214, 150, 10, '#c98a4b') + ms.poly([[x + 110, 156], [x + 84, 192], [x + 136, 192]], '#9aa3ad') + ms.rect(x + 14, 112, 84, 32, '#fff7df') + ms.txt(x + 56, 134, name, 18, B) + ms.part('cubes', each(n, function (i) { return ms.rect(x + 134 + 24 * (i % 2), 120 - 24 * Math.floor(i / 2), 24, 24, '#e0524d', 'stroke="#222" stroke-width="1.6"'); })) + (L ? ms.txt(x + 110, 222, L, 26, B) : ''); }
  ms.fam('ms_bal', {
    label: 'Things that balance cubes', grades: ['K', 'G1'], tiers: [{ lo: 1, hi: 4 }, { lo: 3, hi: 7 }, { lo: 5, hi: 10 }],
    make: function (r, t, P) {
      var k = P.ask || 'diff', m = k === 'order' ? 3 : 2, v = sizes(r, m, t.lo, t.hi, 1), o = ms.shuffle(r, HE).slice(0, m), c = {}, i, d; if (!v || Math.max.apply(0, v) < t.hi - 1) return null;
      var pic = ms.svg(230 * m + 4, 232, v.map(function (x, j) { return plank(2 + 230 * j, x, o[j], AB[j]); }).join(''), 'things that balance cubes'), hi = v.indexOf(Math.max.apply(0, v)); c.picture = pic;
      if (k === 'diff') { d = Math.abs(v[0] - v[1]); if (d === Math.min(v[0], v[1])) return null; c.prompt = 'How much heavier is the ' + o[hi] + '?'; c.frame = P.fr ? v[hi] + ' ' + MINUS + ' ' + v[1 - hi] + ' = [] cubes' : '[] cubes'; c.ans = [String(d)]; c.leak = 'joined'; if (P.fr && (d === v[0] || d === v[1])) return null; c.steps = [st('Count the cubes.', o[0] + ' ' + v[0] + ', ' + o[1] + ' ' + v[1], 'Count each tower.'), st('Subtract.', v[hi] + ' ' + MINUS + ' ' + v[1 - hi] + ' = ' + d, 'It is ' + d + (d === 1 ? ' cube' : ' cubes') + ' heavier.')]; c.mistake = (v[0] + v[1]) + ' = added, not subtracted.'; return c; }
      if (k === 'order') { var ord = [0, 1, 2].sort(function (x, y) { return v[x] - v[y]; }), L = function (q) { return q.map(function (j) { return AB[j]; }).join(', '); }; c.prompt = 'Order from lightest to heaviest.'; c.choices = ms.choices(r, L(ord), [[L(ord.slice().reverse()), 'started with the heaviest'], [L([ord[1], ord[0], ord[2]]), 'mixed up 2 of them']], 3); c.steps = [st('Count the cubes.', v.map(function (x, j) { return AB[j] + ' ' + x; }).join(', '), 'Fewer cubes means lighter.'), st('Order the numbers.', L(ord), 'Start with the fewest cubes.')]; c.mistake = 'Started with the heaviest.'; return c; }
      var light = k === 'lighter'; i = light ? 1 - hi : hi; if (P.words) { c.picture = ''; c.prompt = 'The ' + o[0] + ' balances ' + v[0] + ' cube' + (v[0] === 1 ? '' : 's') + '. The ' + o[1] + ' balances ' + v[1] + ' cube' + (v[1] === 1 ? '' : 's') + '. Circle the ' + k + ' one.'; } else c.prompt = 'Count the cubes. Circle the ' + k + ' one.';
      c.choices = { items: [o[0], o[1]], right: i, why: [0, 1].map(function (j) { return j === i ? '' : 'it balances ' + (light ? 'more' : 'fewer') + ' cubes'; }), style: 'circle' }; c.steps = [st(P.words ? 'Find the 2 numbers.' : 'Count the cubes.', v[0] + ' and ' + v[1], 'More cubes means heavier.'), st('Choose the ' + k + ' one.', v[i] + ': ' + o[i], 'The ' + o[i] + ' is ' + k + '.')]; return c;
    }
  });

  // ================================================================ 6. measure both on a ruler
  ms.fam('ms_both', {
    label: 'Measure and compare', grades: ['K', 'G1', 'G2'], tiers: [{ n: 8, g: 3 }, { n: 12, g: 2 }, { n: 15, g: 1 }],
    make: function (r, t, P) {
      var v = sizes(r, 2, 3, t.n - 1, 1), c = {}, w = 520 / t.n, o = ['pencil', 'ribbon', 'crayon', 'marker']; if (!v || Math.abs(v[0] - v[1]) < t.g || Math.max(v[0], v[1]) < t.n - 3) return null; o = ms.shuffle(r, o);
      var x0 = 46, b = v.map(function (q, i) { var y = 8 + 36 * i; return ms.txt(16, y + 20, AB[i], 24, B) + ms.lie(o[i], x0, x0 + q * w, y, 26) + ms.dash(x0 + q * w, y, 84); }).join('') + ms.dash(x0, 4, 84) + ms.ruler(t.n, 2, w, 84, x0); c.picture = ms.svg(x0 + 550, 150, b, '2 things and a cm ruler'); var sg = v[0] < v[1] ? '<' : '>';
      if (P.ask === 'longer') { var i = v[0] > v[1] ? 0 : 1; c.prompt = 'Which is longer? Circle.'; c.choices = { items: ['A', 'B'], right: i, why: [0, 1].map(function (j) { return j === i ? '' : 'it is only ' + v[j] + ' cm'; }), style: 'circle' }; c.steps = [st('Measure A and B.', 'A ' + v[0] + ' cm, B ' + v[1] + ' cm', 'Read the number under the end.'), st('Choose the longer one.', Math.max(v[0], v[1]) + ' cm: ' + AB[i], AB[i] + ' is longer.')]; return c; }
      c.prompt = 'Measure both. Write <, > or =.'; c.frame = 'A: [] cm\nB: [] cm\nA [] B'; c.ans = [String(v[0]), String(v[1]), sg]; c.leak = 'joined'; c.meta = { answerText: 'A ' + v[0] + ' cm ' + sg + ' B ' + v[1] + ' cm' };
      c.steps = [st('Measure A.', v[0] + ' cm', 'Read the number under the end.'), st('Measure B.', v[1] + ' cm', 'It starts at 0 too.'), st('Compare the numbers.', v[0] + ' ' + sg + ' ' + v[1], 'The open side goes to the longer one.')]; c.mistake = 'Turned the sign the wrong way.'; return c;
    }
  });

  // ================================================================ 7. compare with a string
  var FU = ['shelf', 'desk', 'bench', 'mat', 'rug', 'board', 'table', 'belt', 'scarf', 'window', 'box'];
  ms.fam('ms_string', {
    label: 'Compare with a string', grades: ['K', 'G1'], tiers: [{ g: 60 }, { g: 35 }, { g: 18 }],
    make: function (r, t, P) {
      var o = ms.shuffle(r, FU), s = ri(r, 130, 260), up = r() < 0.5, d = t.g + ri(r, 0, 12), a = s + (P.same ? 0 : (up ? -1 : 1) * Math.round(t.g / 2 + 4)), b = s + (P.same ? (up ? 1 : -1) : up ? 1 : -1) * Math.round(d / 1), less = P.ask === 'shorter', c = {}, x0 = 96; if (P.same) a = s;
      var bar = function (y, w, n, col) { return ms.txt(x0 - 10, y + 23, n, 20, B).replace('text-anchor="middle"', 'text-anchor="end"') + ms.part('len', ms.rect(x0, y, w, 32, col)); }, i = (a > b) !== less ? 0 : 1;
      c.picture = ms.svg(x0 + 360, 150, bar(6, a, o[0], '#d9a066') + ms.txt(x0 - 10, 80, 'string', 20, B).replace('text-anchor="middle"', 'text-anchor="end"') + ln(x0, 74, x0 + s, 74, 5, '#e07b00') + '<circle cx="' + x0 + '" cy="74" r="7" fill="#e07b00"/><circle cx="' + (x0 + s) + '" cy="74" r="7" fill="#e07b00"/>' + bar(108, b, o[1], '#8fbce8') + '<line x1="' + (x0 + s) + '" y1="0" x2="' + (x0 + s) + '" y2="150" stroke="#444" stroke-width="2" stroke-dasharray="5 4"/>', 'a string between 2 things');
      c.prompt = P.same ? 'The string is as long as the ' + o[0] + '. Which is ' + (less ? 'shorter' : 'longer') + '? Circle.' : 'Which is ' + (less ? 'shorter' : 'longer') + ', the ' + o[0] + ' or the ' + o[1] + '? Use the string.'; c.choices = { items: [o[0], o[1]], right: i, why: [0, 1].map(function (j) { return j === i ? '' : 'its end is ' + (less ? 'past the other end' : 'before the other end'); }), style: 'circle' };
      c.steps = [st('Compare each thing with the string.', o[0] + ': ' + (P.same ? 'the same' : a > s ? 'longer' : 'shorter') + ', ' + o[1] + ': ' + (b > s ? 'longer' : 'shorter'), 'Look at the dashed line.'), st('Choose the ' + (less ? 'shorter' : 'longer') + ' one.', o[i], 'The ' + o[i] + ' is ' + (less ? 'shorter' : 'longer') + '.')]; return c;
    }
  });
  if (typeof module !== 'undefined' && module.exports) module.exports = { strand: 'things2', strandId: 'measurement' };
})(typeof window !== 'undefined' ? window : (typeof globalThis !== 'undefined' ? globalThis : this));
