/* Measurement, round 2: small families of time, money and size problems.
 *
 *   ms_size    big and small: circle the big ball, the biggest star (PK, K)
 *   ms_ampm    a.m. and p.m. times: the earliest, the latest, in order
 *   ms_tfact   time facts: days in a week, months in a year, hours in a day, minutes in an hour (choose, write, True or False)
 *   ms_change  whole-riyal notes and change; change from QR 1 in dirhams
 *   ms_notes   notes and coins in words: 6 notes of QR 1 and 3 coins of 10 dh
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? require('../regen.js') : null);
  var ms = (root && root.RegenMs) || (typeof require !== 'undefined' ? require('./ms_kit.js') : null);
  if (!Regen || !ms) throw new Error('more2.js: load regen.js and ms_kit.js first');
  var ri = ms.ri, pick = ms.pick, st = ms.st, AB = 'ABCD', B = ' font-weight="700"', CIR = 'circle', MINUS = ms.MINUS;
  // ================================================================ 1. big and small
  var DRAW = {   // drawn in a 100 by 100 square
    ball: function (c) { return '<circle cx="50" cy="50" r="46" fill="' + c + '" stroke="#222" stroke-width="3"/><path d="M8 38 Q50 62 92 38" fill="none" stroke="#222" stroke-width="3"/>'; },
    star: function (c) { var p = []; for (var i = 0; i < 10; i++) { var a = Math.PI * (i / 5 - 0.5), q = i % 2 ? 20 : 48; p.push((50 + q * Math.cos(a)).toFixed(1) + ',' + (52 + q * Math.sin(a)).toFixed(1)); } return '<polygon points="' + p.join(' ') + '" fill="' + c + '" stroke="#222" stroke-width="3" stroke-linejoin="round"/>'; },
    fish: function (c) { return '<path d="M4 50 Q34 14 72 50 L96 26 V74 L72 50 Q34 86 4 50 Z" fill="' + c + '" stroke="#222" stroke-width="3" stroke-linejoin="round"/><circle cx="24" cy="45" r="4" fill="#222"/>'; },
    cup: function (c) { return '<path d="M12 14 H72 L64 90 H20 Z" fill="' + c + '" stroke="#222" stroke-width="3" stroke-linejoin="round"/><path d="M71 30 q24 2 18 24 q-4 16 -21 14" fill="none" stroke="#222" stroke-width="4"/>'; },
    box: function (c) { return '<path d="M6 32 L30 10 H94 V68 L70 92 H6 Z" fill="' + c + '" stroke="#222" stroke-width="3" stroke-linejoin="round"/><path d="M6 32 H70 V92 M70 32 L94 10" fill="none" stroke="#222" stroke-width="3"/>'; }
  };
  ms.fam('ms_size', {
    label: 'Big and small', grades: ['PK', 'K'], tiers: [{ n: 2, g: 80 }, { n: 2, g: 45 }, { n: 3, g: 30 }],
    make: function (r, t, P) {
      var o = pick(r, Object.keys(DRAW)), col = pick(r, ['#f28b82', '#8ab4f8', '#f7d774', '#a5d6a7', '#f6b26b']), big = ri(r, 14, 15) * 10, v = t.n === 2 ? [big, big - t.g - ri(r, 0, 1) * 5] : [big, big - t.g - 10, big - 2 * t.g - 20], up = P.small ? 0 : 1, c = {};
      v = ms.shuffle(r, v); var x = 10, m = up ? Math.max.apply(0, v) : Math.min.apply(0, v), i = v.indexOf(m), w = t.n === 3 ? (up ? 'biggest' : 'smallest') : (up ? 'big' : 'small');
      c.prompt = 'Circle the ' + w + ' ' + o + '.'; c.picture = ms.svg(sum(v) + 34 * v.length + 10, 200, v.map(function (s, j) { var g = ms.part('thing', '<g data-s="' + s + '" transform="translate(' + x + ' ' + (158 - s) + ') scale(' + s / 100 + ')">' + DRAW[o](col) + '</g>') + ms.txt(x + s / 2, 190, AB[j], 26, B); x += s + 34; return g; }).join(''), 'big and small');
      c.choices = { items: v.map(function (s, j) { return AB[j]; }), right: i, why: v.map(function (s) { return s === m ? '' : 'this one is ' + (up ? 'smaller' : 'bigger'); }), style: CIR };
      c.steps = [st('Look at the size of each one.', v.length + ' ' + (o === 'fish' ? 'fish' : o === 'box' ? 'boxes' : o + 's'), 'They look the same. The size is different.'), st('Circle the ' + w + ' one.', AB[i], AB[i] + ' is the ' + w + ' one.')]; return c;
    }
  });
  function sum(v) { return v.reduce(function (a, b) { return a + b; }, 0); }
  function p2(n) { return (n < 10 ? '0' : '') + n; }
  // ================================================================ 2. a.m. and p.m.
  function ap(t) { var h = Math.floor(t / 60); return (h % 12 || 12) + ':' + p2(t % 60) + (h >= 12 ? ' p.m.' : ' a.m.'); }
  ms.fam('ms_ampm', {
    label: 'Earlier and later: a.m. and p.m.', grades: ['G2', 'G3'], tiers: [{}, {}, {}],
    make: function (r, t, P) {
      var n = P.ask === 'order' ? 3 : [2, 3, 4][t.k], v = [], g = 0, c = {}, half = r() < 0.5 ? 0 : 720, m = function () { return pick(r, P.ask === 'order' ? [0, 0, 30] : [0, 10, 15, 30, 45, 50]); };
      while (v.length < n && g++ < 90) { var y = t.k === 0 ? half + 60 * ri(r, 1, 11) + m() : t.k === 1 ? pick(r, [0, 720]) + 60 * ri(r, 1, 11) + m() : v.length === 0 ? pick(r, [0, 720]) + m() : pick(r, [0, 720]) + 60 * ri(r, 1, 11) + m(); if (!v.some(function (z) { return Math.abs(z - y) < 20; })) v.push(y); }
      if (v.length < n) return null; if (t.k && (v.every(function (z) { return z < 720; }) || v.every(function (z) { return z >= 720; }))) return null; if (t.k && n > 2 && v.map(function (z) { return z % 720; }).every(function (z, i, a) { return !i || z > a[i - 1]; })) return null;
      v = ms.shuffle(r, v); var s = v.slice().sort(function (a, b) { return a - b; }), am = s.filter(function (z) { return z < 720; }).map(ap), pm = s.filter(function (z) { return z >= 720; }).map(ap);
      c.steps = [st('a.m. comes before p.m.', (am.length ? 'a.m.: ' + am.length : 'no a.m.') + ', ' + (pm.length ? 'p.m.: ' + pm.length : 'no p.m.'), 'a.m. is before noon. p.m. is after noon.')]; if (t.k === 2) c.steps.push(st('Look at the 12.', v.some(function (z) { return z < 60; }) ? '12 a.m. is midnight' : '12 p.m. is noon', '12 comes before 1.'));
      if (P.ask === 'order') { var o = function (l) { return l.map(ap).join(', '); }; if (String(s) === String(v)) return null; c.prompt = 'Order the times. Start with the earliest.'; c.story = v.map(ap).join(' · '); var by = v.slice().sort(function (a, b) { return a % 720 - b % 720; }), sw = [s[0], s[2], s[1]]; c.choices = ms.choices(r, o(s), [[o(s.slice().reverse()), 'started with the latest'], [o(by), 'look at a.m. and p.m. first'], [o(sw), 'mixed up 2 times'], [o([s[1], s[0], s[2]]), 'mixed up 2 times']], 3); c.steps.push(st('Write the times in order.', o(s), 'Start with the earliest.')); return c; }
      var L = P.ask === 'latest', b = L ? s[n - 1] : s[0], w = n === 2 ? (L ? 'later' : 'earlier') : (L ? 'latest' : 'earliest'); c.prompt = 'Circle the ' + w + ' time.'; c.choices = { items: v.map(ap), right: v.indexOf(b), why: v.map(function (z) { return z === b ? '' : L ? 'another time is later' : 'another time is earlier'; }), style: CIR }; c.steps.push(st('Compare the times.', ap(b), ap(b) + ' is the ' + w + '.')); return c;
    }
  });
  // ================================================================ 3. time facts
  var FACT = [['days', 'week', 7, [5, 10, 12]], ['months', 'year', 12, [10, 7, 11]], ['hours', 'day', 24, [12, 60, 20]], ['minutes', 'hour', 60, [100, 12, 24]], ['seconds', 'minute', 60, [100, 10, 24]]];
  ms.fam('ms_tfact', {
    label: 'Time facts', grades: ['K', 'G1', 'G2', 'G3'], tiers: [{}, {}, {}],
    make: function (r, t, P) {
      var gr = P.grade || 'G2', F = pick(r, FACT.slice(0, gr === 'K' ? 2 : gr === 'G1' ? 4 : 5)), u = F[0], one = F[1], f = F[2], n = t.k === 2 ? (gr === 'K' ? 2 : ri(r, 2, 3)) : 1, A = n * f, c = {}, w = n * pick(r, F[3]), many = n + ' ' + one + (n > 1 ? 's' : '');
      c.steps = [st('Start with the fact.', '1 ' + one + ' = ' + f + ' ' + u, 'Learn this fact.')]; var how = n === 1 ? String(f) : (n === 2 ? f + ' + ' + f : f + ' + ' + f + ' + ' + f) + ' = ' + A;
      if (t.k === 0 || P.ask === 'pick' || gr === 'K' && P.ask !== 'tf') { c.prompt = 'How many ' + u + ' are in ' + many + '? Circle.'; c.choices = ms.choices(r, String(A), (t.k ? F[3] : [pick(r, F[3])]).map(function (x) { return [String(x * n), '1 ' + one + ' = ' + f + ' ' + u]; }), t.k === 0 ? 2 : t.k === 1 ? 3 : 4, CIR); c.steps.push(st('Choose the number.', how, many + ' = ' + A + ' ' + u + '.')); return c; }
      if (P.ask === 'tf') { var ok = r() < 0.45; c.prompt = 'Tiny says: “There are ' + (ok ? A : w) + ' ' + u + ' in ' + many + '.” Circle True or False.'; c.choices = { items: ['True', 'False'], right: ok ? 0 : 1, why: ok ? ['', many + ' = ' + A + ' ' + u] : ['1 ' + one + ' = ' + f + ' ' + u, ''], style: CIR }; c.steps.push(st('Compare the numbers.', how + ': ' + (ok ? 'True' : 'False'), many + ' = ' + A + ' ' + u + '.')); return c; }
      c.prompt = 'How many ' + u + ' are in ' + many + '?'; c.frame = '[] ' + u; c.ans = [A]; c.steps.push(st('Write the number.', how, many + ' = ' + A + ' ' + u + '.')); c.mistake = w + ' = the wrong fact.'; return c;
    }
  });
  // ================================================================ 4. change in whole riyals, or from QR 1
  var BUY = ['bag', 'book', 'ball', 'cap', 'toy', 'pen', 'juice', 'notebook'], WHO = ['Amir', 'Sara', 'Omar', 'Dana', 'Ali', 'Noor', 'Huda', 'Khalid'];
  ms.fam('ms_change', {
    label: 'Change', grades: ['G2', 'G3'], tiers: [{}, {}, {}],
    make: function (r, t, P) {
      var x = pick(r, BUY), who = pick(r, WHO), c = {}, a, b;
      if (P.dh) { a = 100; b = [10 * ri(r, 2, 9), 10 * ri(r, 1, 9) + 5, 10 * ri(r, 1, 9) + pick(r, [1, 2, 3, 4, 6, 7, 8, 9])][t.k]; if (b === 50) return null; if (x === 'bag' || x === 'ball' || x === 'book') return null; c.prompt = 'A ' + x + ' costs ' + b + ' dh. ' + who + ' pays with QR 1. How much change?'; c.frame = '100 dh ' + MINUS + ' ' + b + ' dh = [] dh'; c.steps = [st('Change QR 1 to dirhams.', 'QR 1 = 100 dh', 'Now both are in dirhams.')]; }
      else { a = [5, 10, pick(r, [20, 50])][t.k]; b = t.k === 2 ? ri(r, 3, a - 2) : ri(r, 1, a - 1); if (2 * b === a) return null; c.prompt = 'A ' + x + ' costs QR ' + b + '. ' + who + ' pays with a QR ' + a + ' note. How much change?'; c.frame = 'QR ' + a + ' ' + MINUS + ' QR ' + b + ' = QR []'; c.steps = [st('Start with the money paid.', 'QR ' + a, 'The ' + x + ' costs QR ' + b + '.')]; }
      c.ans = [a - b]; c.steps.push(st('Subtract the cost.', a + ' ' + MINUS + ' ' + b + ' = ' + (a - b), 'The change is ' + (P.dh ? a - b + ' dh.' : 'QR ' + (a - b) + '.'))); c.mistake = (a + b) + ' = added, not subtracted.'; return c;
    }
  });
  // ================================================================ 5. notes and coins in words
  ms.fam('ms_notes', {
    label: 'Notes and coins in words', grades: ['G2', 'G3'], tiers: [{}, {}, {}],
    make: function (r, t, P) {
      var q = t.k === 2 ? pick(r, [5, 10]) : 1, n = t.k === 2 ? ri(r, 2, 4) : ri(r, 2, 9), d = t.k === 0 ? 10 : t.k === 1 ? pick(r, [5, 25]) : pick(r, [5, 10, 25]), k = d === 25 ? ri(r, 2, 3) : ri(r, 2, 9), c = {}; if (n === k) return null;
      c.prompt = 'There are ' + n + ' notes of QR ' + q + ' and ' + k + ' coins of ' + d + ' dh. Write the amount.'; c.frame = 'QR [] and [] dh'; c.ans = [n * q, k * d]; c.leak = 'joined'; c.meta = { answerText: 'QR ' + n * q + ' and ' + k * d + ' dh' };
      c.steps = [st('Count the notes.', n + ' × QR ' + q + ' = QR ' + n * q, 'The notes are riyals.'), st('Count the coins.', k + ' × ' + d + ' dh = ' + k * d + ' dh', 'The coins are dirhams.'), st('Write the amount.', 'QR ' + n * q + ' and ' + k * d + ' dh', 'Riyals first, then dirhams.')]; c.mistake = 'QR ' + n * q + ' and ' + k + ' dh = counted the coins, not the dirhams.'; return c;
    }
  });
})(typeof window !== 'undefined' ? window : (typeof globalThis !== 'undefined' ? globalThis : this));
