/* Measurement, round 2: money (100 dh = QR 1). The coins and notes are clockmoney.js's own drawing.
 *
 *   ms_coin    a row of coins: circle the 10 dh coin, the greatest, the smallest; count one kind; count coins and notes
 *   ms_same    coins of one kind: count them, find how many are needed
 *   ms_cash    2 groups of money: circle the one that is worth more, or write the sign
 *   ms_mord    order amounts like QR 3 and 44 dh, circle the greatest
 *   ms_mround  round to the nearest riyal or 10 dirhams; estimate a total; is it enough?
 *   ms_mdec    QR 2 and 5 dh as a decimal: QR 2.05
 *   ms_mbig    add, subtract, change and stories with riyals and dirhams (P.e says how the answer is worked out)
 *   ms_msame   which amount is equal: 250 dh = QR 2 and 50 dh
 * Adding and subtracting starts with the dirhams, the smaller unit (Ana, 28 Dec 2026).
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? require('../regen.js') : null);
  var ms = (root && root.RegenMs) || (typeof require !== 'undefined' ? require('./ms_kit.js') : null);
  if (!Regen || !ms) throw new Error('money2.js: load regen.js and ms_kit.js first');
  if (!Regen.moneyPic && typeof require !== 'undefined') require('./clockmoney.js');
  var ri = ms.ri, pick = ms.pick, st = ms.st, AB = 'ABCDE', B = ' font-weight="700"', CIR = 'circle', COINS = [1, 5, 10, 25, 50], MINUS = ms.MINUS;
  function sum(v) { return v.reduce(function (a, b) { return a + b; }, 0); }
  function p2(n) { return (n < 10 ? '0' : '') + n; }
  function am(c) { var q = Math.floor(c / 100), d = c % 100; return q && d ? 'QR ' + q + ' and ' + d + ' dh' : q ? 'QR ' + q : d + ' dh'; }
  function lab(v) { return v >= 100 ? 'QR ' + v / 100 : v + ' dh'; }
  function rep(n, v) { var a = []; while (n--) a.push(v); return a; }
  function pic(v) { return Regen.moneyPic(v); }
  function inner(s, x, y, k, name) { var w = /viewBox="0 0 ([\d.]+) ([\d.]+)"/.exec(s); return { g: ms.part(name || 'cash', '<g transform="translate(' + x + ' ' + y + ') scale(' + k + ')">' + s.slice(s.indexOf('>') + 1, s.lastIndexOf('</svg>')) + '</g>'), w: w[1] * k, h: w[2] * k }; }
  function groups(a, names) {   // the groups of money one under the other, each in its own box with its letter
    var y = 6, W = 0, out = a.map(function (v, i) { var p = inner(pic(v), 62, y + 8, 0.9, 'cash'), h = p.h + 16; W = Math.max(W, p.w + 76); var o = [y, h, p.g, names[i]]; y += h + 12; return o; });
    return ms.svg(W + 4, y, out.map(function (o) { return ms.rect(4, o[0], W - 4, o[1], '#ffffff', 'rx="8" stroke="#2f6fd1" stroke-width="2.4"') + ms.txt(32, o[0] + o[1] / 2 + 9, o[3], 26, B + ' fill="#2f6fd1"') + o[2]; }).join(''), 'groups of money');
  }
  // ================================================================ 1. know the coins
  ms.fam('ms_coin', {
    label: 'Know the coins', grades: ['K', 'G1', 'G2'], tiers: [{ n: 3 }, { n: 4 }, { n: 5 }],
    make: function (r, t, P) {
      var ask = P.ask || 'find', c = {}, v, a, i;
      if (ask === 'count' || ask === 'kinds') {
        var n = [ri(r, 3, 4), ri(r, 5, 6), ri(r, 7, 8)][t.k];
        if (ask === 'kinds') { var nn = ri(r, 1, Math.min(3, n - 1)); v = []; for (i = 0; i < nn; i++) v.push(100 * pick(r, [1, 5, 10])); while (v.length < n) v.push(pick(r, COINS)); if (nn * 2 === n) return null; c.picture = pic(v); c.prompt = 'Coins and notes. How many coins? How many notes?'; c.frame = '[] coins\n[] notes'; c.ans = [n - nn, nn]; c.leak = 'joined'; c.meta = { answerText: (n - nn) + ' coins, ' + nn + (nn === 1 ? ' note' : ' notes') }; c.steps = [st('Count the round ones. They are coins.', n - nn, 'Coins are round.'), st('Count the paper ones. They are notes.', nn, 'Notes are paper money. Put them together: ' + (n - nn) + ' and ' + nn + '.')]; c.mistake = 'Counted all the money together.'; return c; }
        a = pick(r, COINS); var k = ri(r, 2, n - 1); v = rep(k, a); while (v.length < n) { i = pick(r, COINS); if (i !== a) v.push(i); } v = ms.shuffle(r, v); if (k === a) return null;
        c.prompt = 'How many ' + a + ' dh coins?'; c.picture = pic(v); c.frame = '[] coins'; c.ans = [k]; c.leak = 'joined'; c.steps = [st('Look at the number on each coin.', 'Find ' + a + ' dh', 'Find each ' + a + ' dh coin.'), st('Count only those coins.', k + ' coins', 'There are ' + k + '.')]; c.mistake = n + ' = counted all the coins.'; if (n === a || k === n) return null; return c;
      }
      v = ms.shuffle(r, COINS).slice(0, t.n); a = ask === 'most' ? Math.max.apply(0, v) : ask === 'least' ? Math.min.apply(0, v) : pick(r, v); i = v.indexOf(a);
      c.prompt = ask === 'find' ? 'Circle the ' + a + ' dh coin.' : 'Circle the coin with the ' + (ask === 'most' ? 'greatest' : 'smallest') + ' value.';
      var x = 10; c.picture = ms.svg(v.length * 86 + 8, 112, v.map(function (y, j) { var o = inner(pic([y]), x, 0, 1, 'cash'), g = o.g; g += ms.txt(x + o.w / 2, 102, AB[j], 26, B); x += 86; return g; }).join(''), 'coins');
      c.choices = { items: v.map(function (y, j) { return AB[j]; }), right: i, why: v.map(function (y) { return y === a ? '' : 'this is a ' + y + ' dh coin'; }), style: CIR }; if (t.n > 4) { return five(c, v, i, r, a); }
      c.steps = [st('Read the number on each coin.', v.map(lab).join(', '), 'The number is the value.'), st(ask === 'find' ? 'Find ' + a + ' dh.' : 'Find the ' + (ask === 'most' ? 'greatest' : 'smallest') + ' number.', AB[i], 'It is the ' + a + ' dh coin.')]; return c;
      function five() { var keep = ms.shuffle(r, [0, 1, 2, 3, 4].filter(function (z) { return z !== i; })).slice(0, 3).concat(i).sort(); c.choices = { items: keep.map(function (z) { return AB[z]; }), right: keep.indexOf(i), why: keep.map(function (z) { return z === i ? '' : 'this is a ' + v[z] + ' dh coin'; }), style: CIR }; c.steps = [st('Read the number on each coin.', v.map(lab).join(', '), 'The number is the value.'), st(ask === 'find' ? 'Find ' + a + ' dh.' : 'Find the ' + (ask === 'most' ? 'greatest' : 'smallest') + ' number.', AB[i], 'It is the ' + a + ' dh coin.')]; return c; }
    }
  });
  function run(k, d) { var o = []; for (var i = 1; i <= k; i++) o.push(i * d); return o.join(', '); }
  // ================================================================ 2. coins of one kind
  ms.fam('ms_same', {
    label: 'Coins of one kind', grades: ['K', 'G1', 'G2', 'G3'], tiers: [{ lo: 2, hi: 3 }, { lo: 4, hi: 7 }, { lo: 8, hi: 10 }],
    make: function (r, t, P) {
      var d = P.d || pick(r, [5, 10]), k = ri(r, t.lo, t.hi), c = {}, w = P.dh ? 'dh' : 'dirhams';
      if (P.ask === 'need') {
        var thing = pick(r, ['ticket', 'book', 'toy', 'juice', 'pen', 'snack']); c.prompt = 'A ' + thing + ' costs ' + k * d + ' dirhams. How many ' + d + ' dh coins do you need?'; c.frame = '[] coins'; c.ans = [k]; c.steps = [st('Count in ' + d + 's to ' + k * d + '.', run(k, d), 'Each coin is ' + d + ' dirhams.'), st('Count the coins.', k + ' coins', k + ' coins make ' + k * d + ' dirhams.')]; c.mistake = k * d + ' = the cost, not the coins.'; if (k === d) return null; return c;
      }
      c.picture = pic(rep(k, d)); c.prompt = 'Count in ' + d + 's. Find the total.'; c.frame = '[] ' + w; c.ans = [k * d]; c.leak = 'joined'; c.steps = [st('Each coin is ' + d + ' ' + (d === 1 && w === 'dirhams' ? 'dirham' : w) + '.', d + ' ' + (d === 1 && w === 'dirhams' ? 'dirham' : w), 'Read the number on the coin.'), st('Count in ' + d + 's.', run(k, d), 'There are ' + k * d + ' ' + w + '.')]; c.mistake = k + ' = counted the coins, not the dirhams.'; return c;
    }
  });
  // ================================================================ 3. which is worth more?
  ms.fam('ms_cash', {
    label: 'Which is worth more?', grades: ['K', 'G1', 'G2', 'G3'], tiers: function (P) { return P.lv === 2 ? [{ n: 3 }, { n: 4 }, { n: 6 }] : P.lv === 1 ? [{ n: 2 }, { n: 3 }, { n: 5 }] : [{ n: 2 }, { n: 4 }, { n: 6 }]; },
    make: function (r, t, P) {
      var lv = P.lv || 0, c = {}, mk = function (n) { var v = [], i; if (!lv) return rep(ri(r, Math.max(1, n - 2), n), pick(r, [1, 5, 10])); if (lv === 2) { v.push(100 * pick(r, [1, 1, 5])); if (r() < 0.5 && n > 3) v.push(100); } for (i = v.length; i < n; i++) v.push(pick(r, COINS)); return v.sort(function (a, b) { return b - a; }); };
      var n1 = t.n, a = mk(n1), b = mk(lv ? Math.max(1, n1 - ri(r, 0, 1)) : n1); if (Math.max(a.length, b.length) !== t.n) return null; if (!lv && a[0] === b[0]) return null; if (P.ask === 'sign' && r() < 0.15) { b = null; for (var g = 0; g < 60 && !b; g++) { var z = mk(n1); if (sum(z) === sum(a) && z.join() !== a.join()) b = z; } if (!b) return null; }
      var A = sum(a), Z = sum(b), s = A < Z ? '<' : A > Z ? '>' : '='; if (P.ask !== 'sign' && A === Z) return null; if (lv < 2 && (A >= 200 || Z >= 200)) return null;
      var f = lv === 2 ? am : function (x) { return x + ' dh'; }, sy = r() < 0.5; if (sy && lv) { a = ms.shuffle(r, a); b = ms.shuffle(r, b); }
      c.picture = groups([a, b], ['A', 'B']);
      c.steps = [st('Count box A.', f(A), a.map(lab).join(' + ')), st('Count box B.', f(Z), b.map(lab).join(' + '))]; if (a.length > 5) c.steps[0].say = 'Start with the greatest.'; if (b.length > 5) c.steps[1].say = 'Start with the greatest.';
      if (P.ask === 'sign') { c.prompt = 'Count each box. Write <, > or =.'; if (lv === 2) { c.frame = 'A: QR [] and [] dh\nB: QR [] and [] dh\nA [] B'; c.ans = [Math.floor(A / 100), A % 100, Math.floor(Z / 100), Z % 100, s]; if (!(A % 100) || !(Z % 100) || A < 100 || Z < 100) return null; } else { c.frame = 'A: [] dh\nB: [] dh\nA [] B'; c.ans = [A, Z, s]; } c.leak = 'joined'; c.meta = { answerText: f(A) + ' ' + s + ' ' + f(Z) }; c.steps.push(st('Compare. Riyals first, then dirhams.'.slice(0, lv === 2 ? 99 : 8), f(A) + ' ' + s + ' ' + f(Z), 'The open side goes to the greater amount.')); c.mistake = 'Counted how many coins, not the value.'; return c; }
      c.prompt = 'Which is more money? Circle.'; c.choices = { items: ['A', 'B'], right: A > Z ? 0 : 1, why: A > Z ? ['', 'box B is only ' + f(Z)] : ['box A is only ' + f(A), ''], style: CIR }; c.steps.push(st('Compare.', f(A) + ' ' + s + ' ' + f(Z) + ': ' + (A > Z ? 'A' : 'B'), 'Look at the value, not how many.')); return c;
    }
  });
  // ================================================================ 4. order amounts
  ms.fam('ms_mord', {
    label: 'Order amounts of money', grades: ['G2', 'G3'], tiers: [{}, {}, {}],
    make: function (r, t, P) {
      var n = P.n || 3, hi = P.big ? 59 : 9, q = ri(r, 2, hi), v = [], g = 0, c = {}, down = !!P.down, x;
      while (v.length < n && g++ < 80) { x = 100 * (t.k === 2 ? q : t.k === 1 && v.length < 2 ? q : ri(r, 1, hi)) + ri(r, 1, 19) * 5; if (v.indexOf(x) < 0 && (t.k !== 0 || !v.some(function (y) { return Math.floor(y / 100) === Math.floor(x / 100); }))) v.push(x); }
      if (v.length < n) return null; if (t.k === 1 && v.every(function (y) { return Math.floor(y / 100) === q; })) return null; v = ms.shuffle(r, v); var s = v.slice().sort(function (a, b) { return down ? b - a : a - b; });
      var cmp = st('Compare the riyals first.', v.map(function (y) { return 'QR ' + Math.floor(y / 100); }).join(', '), t.k ? 'Some riyals are the same.' : 'The riyals are all different.'), dhs = st('Same riyals? Compare the dirhams.', v.map(function (y) { return y % 100 + ' dh'; }).join(', '), 'More dirhams is more money.');
      if (P.ask === 'most') { var i = v.indexOf(Math.max.apply(0, v)); c.prompt = 'Which amount is the greatest? Circle one.'; c.choices = { items: v.map(am), right: i, why: v.map(function (y, j) { return j === i ? '' : 'compare the riyals first, then the dirhams'; }), style: CIR }; c.steps = [cmp].concat(t.k ? [dhs] : [], [st('Find the greatest.', am(v[i]), am(v[i]) + ' is the greatest.')]); return c; }
      var o = function (l) { return l.map(function (y) { return AB[v.indexOf(y)]; }).join(', '); }; if (String(s) === String(v)) return null;
      c.prompt = 'Order the amounts. Start with the ' + (down ? 'greatest' : 'smallest') + '.'; c.story = v.map(function (y, j) { return AB[j] + ': ' + am(y); }).join(' · ');
      var by = v.slice().sort(function (a, b) { return (a % 100 - b % 100) * (down ? -1 : 1); }), sw = s.slice(); x = sw[1]; sw[1] = sw[2]; sw[2] = x;
      c.choices = ms.choices(r, o(s), [[o(s.slice().reverse()), 'started at the wrong end'], [o(by), 'looked only at the dirhams'], [o(sw), 'mixed up 2 amounts']], 3); c.steps = [cmp].concat(t.k ? [dhs] : [], [st('Write the letters in order.', o(s), s.map(am).join(', '))]); return c;
    }
  });
  // ================================================================ 5. rounding
  ms.fam('ms_mround', {
    label: 'Round and estimate money', grades: ['G3'], tiers: [{ d: [10, 20, 80, 90] }, { d: [5, 15, 25, 30, 35, 65, 70, 75, 85, 95] }, { d: [41, 42, 44, 46, 47, 48, 49, 51, 52, 53, 55, 56, 57, 58] }],
    make: function (r, t, P) {
      var c = {}, q = ri(r, 2, 9), d = pick(r, t.d), x = q * 100 + d, R = q + (d >= 50 ? 1 : 0), why = function (y) { return y % 100 >= 50 ? y % 100 + ' dh is 50 or more: round up.' : y % 100 + ' dh is less than 50: round down.'; }, rd = function (y) { return Math.round(y / 100); };
      if (P.to === 10) { x = t.k === 2 ? 100 * q + 90 + ri(r, 5, 9) : t.k === 1 ? 100 * q + 10 * ri(r, 1, 8) + ri(r, 1, 9) : 10 * ri(r, 2, 9) + ri(r, 1, 9); if (x % 10 === 5 && t.k === 0) return null; R = 10 * Math.floor((x + 5) / 10); c.prompt = 'Round ' + x + ' dh to the nearest 10 dirhams.'; c.frame = 'about [] dh'; c.ans = [R]; c.steps = [st('Look at the ones.', x % 10, x % 10 >= 5 ? '5 or more: round up.' : 'Less than 5: round down.'), st('Write the nearest 10.', x + ' dh is about ' + R + ' dh', 'The 10s are ' + (Math.floor(x / 10) * 10) + ' and ' + (Math.floor(x / 10) * 10 + 10) + '.')]; c.mistake = (R > x ? R - 10 : R + 10) + ' = rounded the wrong way.'; return c; }
      if (P.ask === 'sum' || P.ask === 'enough') {
        var y = 100 * ri(r, 1, 8) + pick(r, t.d), a = rd(x), b = rd(y), T = a + b; if (x === y) return null;
        c.steps = [st('Round the first amount.', am(x) + ' → QR ' + a, why(x)), st('Round the second amount.', am(y) + ' → QR ' + b, why(y)), st('Add the riyals.', a + ' + ' + b + ' = ' + T, 'It is about QR ' + T + '.')];
        if (P.ask === 'enough') { var h = T + pick(r, [-3, -2, 0, 1, 2]); if (h < 3 || (x + y <= 100 * h) !== (T <= h)) return null; var ok = T <= h; c.prompt = pick(r, ['Sara', 'Noor', 'Omar', 'Ali', 'Huda']) + ' has QR ' + h + ' to buy 2 things for ' + am(x) + ' and ' + am(y) + '. Estimate. Is QR ' + h + ' enough?'; c.choices = { items: ['yes', 'no'], right: ok ? 0 : 1, why: ok ? ['', 'the total is about QR ' + T] : ['the total is about QR ' + T, ''], style: CIR }; c.steps.push(st('Compare with QR ' + h + '.', 'QR ' + T + ' and QR ' + h + ': ' + (ok ? 'yes' : 'no'), ok ? 'It is enough.' : 'It is not enough.')); return c; }
        if (P.abc) { c.prompt = 'What is the best estimate? ' + am(x) + ' + ' + am(y); c.choices = ms.choices(r, 'QR ' + T, [['QR ' + (T - 1), 'round each amount first'], ['QR ' + (T + 1), 'round each amount first'], ['QR ' + (T + 2), 'too much']], 3); c.steps[2].change += ': QR ' + T; return c; }
        c.prompt = 'Estimate the total of ' + am(x) + ' and ' + am(y) + '. Round to the nearest riyal.'; c.frame = P.one ? 'about QR []' : 'QR [] + QR [] = QR []'; c.ans = P.one ? [T] : [a, b, T]; if (!P.one) { c.leak = 'joined'; c.meta = { answerText: 'QR ' + a + ' + QR ' + b + ' = QR ' + T }; } c.mistake = (Math.floor(x / 100) + Math.floor(y / 100)) + ' = forgot to round up.'; if (T === Math.floor(x / 100) + Math.floor(y / 100)) c.mistake = (T + 1) + ' = rounded the wrong way.'; return c;
      }
      c.prompt = 'Round ' + am(x) + ' to the nearest riyal.'; c.frame = 'about QR []'; c.ans = [R]; c.steps = [st('Look at the dirhams.', d + ' dh', why(x)), st('Write the nearest riyal.', am(x) + ' → QR ' + R, 'It is between QR ' + q + ' and QR ' + (q + 1) + '.')]; c.mistake = (R > q ? q : q + 1) + ' = rounded the wrong way.'; return c;
    }
  });
  // ================================================================ 6. decimals
  ms.fam('ms_mdec', {
    label: 'Money as a decimal', grades: ['G3', 'G4'], tiers: [{}, {}, {}],
    make: function (r, t, P) {
      var q = ri(r, 1, t.k ? 15 : 9), d = t.k === 0 ? 5 * pick(r, [3, 5, 7, 9, 11, 13, 15, 17, 19]) : t.k === 1 ? pick(r, [10, 20, 30, 40, 60, 70, 80, 90]) : ri(r, 1, 9), D = q + '.' + p2(d), c = {}, x = 100 * q + d;
      c.steps = [st('Write the riyals before the point.', 'QR ' + q, 'The riyals are the whole number.'), st('Write the dirhams with 2 digits.', p2(d), d < 10 ? 'Put a 0 first: ' + p2(d) + '.' : '100 dh = QR 1, so ' + d + ' dh is ' + d + ' hundredths.'), st('Put them together.', 'QR ' + D, am(x) + ' = QR ' + D + '.')];
      if (P.ask === 'pick') { c.prompt = 'Which shows ' + am(x) + '? Circle one.'; c.choices = ms.choices(r, 'QR ' + D, [[d < 10 ? 'QR ' + q + '.' + d + '0' : d % 10 === 0 ? 'QR ' + q + '.0' + d / 10 : 'QR ' + q + '.' + d % 10 + Math.floor(d / 10), 'the dirhams have 2 places'], ['QR ' + q + (d % 10 === 0 ? d / 10 : p2(d)), 'the point is missing'], ['QR 0.' + p2(d), 'the riyals are missing']], 4); return c; }
      c.prompt = 'Write ' + am(x) + ' as a decimal.'; c.frame = 'QR []'; c.ans = [D]; c.mistake = d < 10 ? q + '.' + d + ' = forgot the 0.' : d % 10 === 0 ? q + '.0' + d / 10 + ' = ' + d / 10 + ' dirhams only.' : q + p2(d) + ' = forgot the point.'; return c;
    }
  });
  // ================================================================ 7. add, subtract, change, stories
  // P.e: x+y | x-y | w-y (from whole riyals) | 2x+y | nx | w-nx; P.q: the words with {x} {y} {n}; ask: box | pick | tf; bar: a bar model
  function amt(r, t, lo, hi) { return 100 * ri(r, lo, hi) + 5 * ri(r, 1, 19); }
  ms.fam('ms_mbig', {
    label: 'Riyals and dirhams: add, subtract, change', grades: ['G2', 'G3'], tiers: [{}, {}, {}],
    make: function (r, t, P) {
      var e = P.e || 'x+y', c = {}, x, y, n = 0, A, s = [], k = t.k;
      var add = function (a, b) { var d = a % 100 + b % 100, qa = Math.floor(a / 100) + Math.floor(b / 100); s.push(st('Add the dirhams first.', a % 100 + ' + ' + b % 100 + ' = ' + d + ' dh' + (d >= 100 ? ' = ' + am(d) : ''), d >= 100 ? '100 dh = QR 1.' : 'Keep dirhams with dirhams.')); s.push(st('Add the riyals.', Math.floor(a / 100) + ' + ' + Math.floor(b / 100) + (d >= 100 ? ' + 1 = ' + (qa + 1) : ' = ' + qa), 'So it is ' + am(a + b) + '.')); };
      var sub = function (a, b) { var da = a % 100, db = b % 100, qa = Math.floor(a / 100), qb = Math.floor(b / 100); if (da < db) { s.push(st('Change QR 1 to 100 dh.', am(a) + ' = QR ' + (qa - 1) + ' and ' + (da + 100) + ' dh', 'Now there are enough dirhams.')); qa--; da += 100; } s.push(st('Subtract the dirhams first.', da + ' ' + MINUS + ' ' + db + ' = ' + (da - db) + ' dh', 'Keep dirhams with dirhams.')); s.push(st('Subtract the riyals.', qa + ' ' + MINUS + ' ' + qb + ' = ' + (qa - qb), 'So it is ' + am(a - b) + '.')); };
      if (e === 'w-y' || e === 'w-nx') { x = 100 * [ri(r, 3, 5), pick(r, [5, 10]), pick(r, [10, 20])][k]; }
      if (e === 'w-y') { y = [100 * ri(r, 1, x / 100 - 1) + 50, 100 * ri(r, 1, x / 100 - 2) + 10 * ri(r, 1, 9), 100 * ri(r, 2, x / 100 - 2) + 5 * pick(r, [1, 3, 5, 7, 9, 11, 13, 15, 17, 19])][k]; if (k === 1 && y % 100 === 50) return null; if (P.p) x = 100 * P.p; if (P.p && y >= x) return null; A = x - y; sub(x, y); }
      else if (e === 'x+y' || e === 'x-y') {
        x = amt(r, t, 1, [4, 7, 12][k]); y = amt(r, t, 1, [4, 7, 12][k]); if (k === 0) { x = Math.round(x / 10) * 10; y = Math.round(y / 10) * 10; } var ca = e === 'x+y' ? x % 100 + y % 100 >= 100 : x % 100 < y % 100; if (P.easy ? ca !== (k === 2) : ca !== (k > 0)) return null;
        if (k > 0 && !P.easy && Math.max(x, y) < (k === 2 ? 800 : 0)) return null; if (!P.easy && k === 1 && Math.max(x, y) >= 800) return null; if (P.easy && k === 1 && Math.max(x, y) < 450 || P.easy && k === 0 && Math.max(x, y) >= 450) return null; if (!(x % 100) || !(y % 100) || x === y) return null;
        A = e === 'x+y' ? x + y : x - y; if (A <= 0 || (e === 'x+y' ? A % 100 === 0 : A % 100 === 0)) return null; if (e === 'x+y') add(x, y); else sub(x, y);
      } else { n = P.n2 ? 2 : [2, ri(r, 3, 4), ri(r, 5, 6)][k]; if (e === '2x+y') n = 2; x = 100 * ri(r, 1, [2, 4, 6][k]) + pick(r, [[10, 20, 30, 40], [25, 35, 45, 50], [60, 70, 75, 80]][k]); if (e === 'nx' && n * (x % 100) > 400) return null; y = 0; A = n * x; var dd = n * (x % 100); s.push(st('Multiply the dirhams first.', n + ' × ' + x % 100 + ' = ' + dd + ' dh' + (dd >= 100 ? ' = ' + am(dd) : ''), dd >= 100 ? '100 dh = QR 1.' : 'Keep dirhams with dirhams.')); s.push(st('Multiply the riyals. Put them together.', n + ' × ' + Math.floor(x / 100) + ' = ' + n * Math.floor(x / 100) + ': ' + am(A), n + ' cost ' + am(A) + '.')); if (e === '2x+y') { y = 100 * ri(r, 1, [3, 6, 9][k]) + 5 * pick(r, [1, 3, 5, 7, 9]); if (x === y) return null; add(A, y); A += y; } }
      if (A % 100 === 0) return null; var v = { x: am(x), y: am(y), n: n }, dq = Math.floor(A / 100), da = A % 100;
      s.push(st('Write the answer.', am(A), 'Riyals and dirhams.')); if (s.length > 6) s = s.slice(-6); c.steps = s;
      var op = e === 'x+y' ? '+' : MINUS, plain = am(x) + ' ' + op + ' ' + am(y); c.prompt = P.q ? ms.say(P.q, v) : (e === 'x+y' ? 'Add. ' : 'Subtract. ') + plain;
      var bad = e === 'x+y' ? am(A - 100 > 0 ? A - 100 : A + 100) : am(A + 100), bad2 = am(Math.abs(e === 'x+y' ? x - y : e === 'nx' || e === '2x+y' ? A + 50 : x + y));
      if (P.ask === 'pick') { c.prompt = P.q ? c.prompt.replace(/ ?(How much[^?]*\?|Find[^.]*\.)$/, '') + ' Circle the answer.' : plain + '. Circle the answer.'; c.choices = ms.choices(r, am(A), [[bad, 'QR 1 = 100 dh: check the riyals'], [am(A + 10 === 0 ? 5 : A + 10), 'the dirhams are wrong'], [bad2, 'used the wrong sign']], 3, CIR); return c; }
      if (P.ask === 'tf') { var ok = r() < 0.5; c.prompt = 'True or false? ' + plain + ' = ' + (ok ? am(A) : bad); c.choices = { items: ['True', 'False'], right: ok ? 0 : 1, why: ok ? ['', 'the answer is ' + am(A)] : ['the answer is ' + am(A), ''], style: CIR }; s[s.length - 1] = st('Compare.', am(A) + ': ' + (ok ? 'True' : 'False'), 'The answer is ' + am(A) + '.'); return c; }
      if (P.bar) { var W = 420, w1 = e === 'x+y' ? Math.max(150, Math.min(270, W * x / (x + y))) : Math.max(150, Math.min(270, W * y / x)), cell = function (x0, w, y0, tx, f) { return ms.rect(x0, y0, w, 56, f) + ms.txt(x0 + w / 2, y0 + 35, tx, 18, B); }; c.picture = ms.svg(W + 8, 122, e === 'x+y' ? cell(4, W, 4, '?', '#ffffff') + cell(4, w1, 60, am(x), '#d5ecd4') + cell(4 + w1, W - w1, 60, am(y), '#fbe5a6') : cell(4, W, 4, am(x), '#ffffff') + cell(4, w1, 60, am(y), '#d5ecd4') + cell(4 + w1, W - w1, 60, '?', '#fbe5a6'), 'a bar model'); c.prompt = 'Complete the bar model. Find the missing ' + (e === 'x+y' ? 'total' : 'part') + '.'; }
      c.frame = 'QR [] and [] dh'; c.ans = [dq, da]; c.leak = 'joined'; c.meta = { answerText: 'QR ' + dq + ' and ' + da + ' dh' }; c.mistake = bad + (s.some(function (z) { return /= QR/.test(z.change) || /^Change/.test(z.text); }) ? ' = forgot that QR 1 = 100 dh.' : ' = counted the riyals wrongly.'); if (dq === 0) return null; return c;
    }
  });
  // ================================================================ 8. equal amounts
  ms.fam('ms_msame', {
    label: 'The same amount', grades: ['G2', 'G3'], tiers: [{}, {}, {}],
    make: function (r, t, P) {
      var q = ri(r, 1, 9), d = [50, 10 * pick(r, [1, 2, 3, 4, 6, 7, 8, 9]), ri(r, 1, 9)][t.k], x = 100 * q + d, c = {}, c1 = function (n) { return String(n).replace(/\B(?=(\d{3})+$)/g, ',') + ' dh'; };
      if (t.k === 1 && r() < 0.5) d = ri(r, 11, 99); x = 100 * q + d; if (t.k === 1 && d === 50) return null;
      var back = P.back; c.prompt = 'Which is equal to ' + (back ? am(x) : c1(x)) + '? Circle.';
      c.choices = back ? ms.choices(r, c1(x), [[c1(d < 10 ? 10 * q + d : q * 100 + Math.floor(d / 10) + (d % 10 ? d : 0)), 'QR 1 = 100 dh'], [c1(q * 1000 + d), 'QR 1 = 100 dh, not 1,000 dh'], [c1(q + d), 'the riyals need changing first']], 3)
        : ms.choices(r, am(x), [[d < 10 ? 'QR ' + q + ' and ' + d * 10 + ' dh' : 'QR ' + q + ' and ' + (d % 10 ? d % 10 : d / 10) + ' dh', 'check the dirhams'], ['QR ' + (d % 10 ? x : x / 10), '100 dh = QR 1'], ['QR ' + (10 * q) + ' and ' + d + ' dh', '100 dh = QR 1, not 10 dh']], 3);
      c.steps = back ? [st('Change the riyals.', 'QR ' + q + ' = ' + q * 100 + ' dh', 'QR 1 = 100 dh.'), st('Add the dirhams.', q * 100 + ' + ' + d + ' = ' + c1(x), am(x) + ' = ' + c1(x) + '.')] : [st('Find the hundreds.', q * 100 + ' dh = QR ' + q, '100 dh = QR 1.'), st('Write the dirhams left.', d + ' dh: ' + am(x), c1(x) + ' = ' + am(x) + '.')]; return c;
    }
  });
})(typeof window !== 'undefined' ? window : (typeof globalThis !== 'undefined' ? globalThis : this));
