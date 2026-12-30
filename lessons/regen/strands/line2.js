/* Measurement, round 2: line plots and tables of lengths.
 *
 *   ms_plot   a line plot of Xs (whole numbers, halves, quarters, eighths): count one length, the most common length, how many in all,
 *             how many are longer, how many more, the difference of the longest and the shortest, the total of one length
 *   ms_ltab   a table of lengths: circle the longest or the shortest, count one length, how much longer
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? require('../regen.js') : null);
  var ms = (root && root.RegenMs) || (typeof require !== 'undefined' ? require('./ms_kit.js') : null);
  if (!Regen || !ms) throw new Error('line2.js: load regen.js and ms_kit.js first');
  var ri = ms.ri, pick = ms.pick, st = ms.st, B = ' font-weight="700"', CIR = 'circle', MINUS = ms.MINUS;
  function val(n, d) { var w = Math.floor(n / d), f = n % d; return d === 1 ? String(n) : f ? (w ? w + ' ' : '') + f + '/' + d : String(w); }   // the lessons keep the denominator of the line (2/4, not 1/2)
  function low(n, d) { while (d > 1 && n % 2 === 0) { n /= 2; d /= 2; } return [n, d]; }
  function lab(x, y, n, d) {
    var w = Math.floor(n / d), f = n % d; if (!f || d === 1) return ms.num(x, y + 32, w, 24, B);
    var X = x + (w ? 10 : 0); return (w ? ms.num(x - 10, y + 40, w, 24, B) : '') + ms.num(X, y + 28, f, 20, B) + ms.line(X - 9, y + 33, X + 9, y + 33, 'stroke="#222" stroke-width="2"') + ms.num(X, y + 52, d, 20, B);
  }
  function on(k, s) { return s.split(/[^\d]+/).indexOf(String(k)) >= 0; }   // the answer is in the words already
  function many(u, n, d) { var one = u === 'inch' ? (n <= d ? 'inch' : 'inches') : u === 'liter' ? (n <= d ? 'liter' : 'liters') : u === 'foot' ? (n <= d ? 'foot' : 'feet') : u; return one; }
  var TH = ['crayon', 'pencil', 'ribbon', 'shell', 'stick', 'straw'];
  ms.fam('ms_plot', {
    label: 'Line plots of lengths', grades: ['G2', 'G3', 'G4', 'G5'], tiers: [{ lo: 5, hi: 6 }, { lo: 7, hi: 9 }, { lo: 10, hi: 13 }],
    make: function (r, t, P) {
      var d = P.d || 1, ask = P.ask || 'count', u = P.u || 'inch', th = P.th || pick(r, TH), n = 5, a = d === 1 ? ri(r, 2, 7) : P.wide ? ri(r, d - 1, 3 * d) : ri(r, 1, Math.max(1, d === 8 ? 3 : d + 1)), i, N = [], c = {}, T = 0, ths = th + 's', long = P.long || 'longest', short = { longest: 'shortest', heaviest: 'lightest', most: 'least' }[long];
      if (d === 8) n = Math.min(6, 9 - a); for (i = 0; i < n; i++) N.push(0); T = ri(r, t.lo, t.hi); for (i = 0; i < T; i++) { var k = ri(r, 0, n - 1); if (r() < 0.4) k = ri(r, 0, n - 1) % 3 + 1; if (N[k] > 4) return null; N[k]++; } if (N[0] === 0 && N[1] === 0) return null; if (N.filter(function (x) { return x; }).length < 3) return null;
      var mx = Math.max.apply(0, N), W = 40 + 74 * n, y = 24 + 26 * mx + 6, b = ms.line(16, y, W - 6, y, 'stroke="#222" stroke-width="3"');
      N.forEach(function (k, j) { var x = 58 + 74 * j; b += ms.line(x, y - 8, x, y + 8, 'stroke="#222" stroke-width="3"') + lab(x, y, a + j, d); for (var q = 0; q < k; q++) b += ms.txt(x, y - 14 - 26 * q, 'X', 26, B + ' fill="#1f57b5" data-x="' + (a + j) + '"'); });
      var ttl = ths.charAt(0).toUpperCase() + ths.slice(1) + ' (' + (u === 'inch' ? 'inches' : u === 'liter' ? 'liters' : u === 'foot' ? 'feet' : u) + ')'; c.picture = ms.svg(W + 10, y + (d === 1 ? 68 : 86), b + ms.txt(W / 2, y + (d === 1 ? 60 : 78), ttl, 18, ' data-d="' + d + '"'), 'a line plot');
      var L = function (j) { return val(a + j, d) + ' ' + many(u, a + j, d); }, x = ri(r, 0, n - 1), is = u === 'inch' || u === 'foot' ? ' long' : '', first = N.findIndex(function (k) { return k; }), last = n - 1; while (!N[last]) last--; 
      if (ask === 'count') { if (N[x] < 2 || on(N[x], L(x))) return null; c.prompt = 'Count the ' + ths + ' that are ' + L(x) + is + '.'; c.frame = '[] ' + ths; c.ans = [N[x]]; c.steps = [st('Find ' + val(a + x, d) + ' on the line.', val(a + x, d), 'Look under the line.'), st('Count the Xs above it.', N[x] + ' Xs', 'Each X is 1 ' + th + '.')]; c.mistake = T + ' = counted all the Xs.'; return c; }
      if (ask === 'all') { c.prompt = 'Count all the ' + ths + '.'; c.frame = '[] ' + ths; c.ans = [T]; var nz = N.filter(function (k) { return k; }); c.steps = [st('Each X is 1 ' + th + '.', '1 X = 1 ' + th, 'Count every X.'), st('Add the Xs above each number.', nz.join(' + ') + ' = ' + T, 'There are ' + T + '.')]; c.mistake = nz.length + ' = counted the numbers, not the Xs.'; return c; }
      if (ask === 'longer') { x = ri(r, 1, n - 2); var g = 0; for (i = x + 1; i < n; i++) g += N[i]; if (!g || !N[x] || g === T || on(g, L(x))) return null; c.prompt = 'Find how many ' + ths + ' are longer than ' + L(x) + '.'; c.frame = '[] ' + ths; c.ans = [g]; c.steps = [st('Find ' + val(a + x, d) + ' on the line.', val(a + x, d), 'Longer means to the right of it.'), st('Count the Xs to the right.', N.slice(x + 1).filter(function (k) { return k; }).join(' + ') + (N.slice(x + 1).filter(function (k) { return k; }).length > 1 ? ' = ' + g : ' Xs'), 'Do not count the Xs above ' + val(a + x, d) + '.')]; c.mistake = (g + N[x]) + ' = counted ' + val(a + x, d) + ' too.'; return c; }
      if (ask === 'more') { var z = ri(r, 0, n - 1); if (z === x || N[x] - N[z] < 1 || !N[z] || on(N[x] - N[z], L(x) + ' ' + L(z))) return null; c.prompt = 'Find how many more ' + ths + ' are ' + L(x) + ' than ' + L(z) + '.'; c.frame = '[] more'; c.ans = [N[x] - N[z]]; c.steps = [st('Count the Xs above both numbers.', N[x] + ' and ' + N[z], val(a + x, d) + ' has ' + N[x] + '. ' + val(a + z, d) + ' has ' + N[z] + '.'), st('Subtract.', N[x] + ' ' + MINUS + ' ' + N[z] + ' = ' + (N[x] - N[z]), 'More means the difference.')]; c.mistake = (N[x] + N[z]) + ' = added, not subtracted.'; return c; }
      var A, W2, ch = d > 1, wd = many(u, 9, 1);
      if (ask === 'most') { x = N.indexOf(mx); if (N.lastIndexOf(mx) !== x) return null; c.prompt = 'Find the most common length.'; if (is === '') c.prompt = 'Find the most common amount.'; var o = ms.shuffle(r, N.map(function (k, j) { return j; }).filter(function (j) { return j !== x && N[j]; })); A = a + x; W2 = [[L(o[0]), 'it has fewer Xs'], [L(o[1]), 'it has fewer Xs']]; c.steps = [st('Find the tallest line of Xs.', mx + ' Xs', 'Most common means the most Xs.'), st('Read the number under it.', ch ? L(x) : A, L(x) + ' is the most common.')]; c.mistake = mx + ' = counted the Xs. Read the length.'; if (!ch && mx === A) return null; }
      else if (ask === 'diff') { A = last - first; if (A < 1) return null; c.prompt = 'Find the difference between the ' + long + ' ' + th + ' and the ' + short + ' ' + th + '.'; var hiS = val(a + last, d), loS = val(a + first, d); W2 = [[val(a + last, d) + ' ' + many(u, a + last, d), 'this is the ' + long + ' one'], [val(A + 1, d) + ' ' + many(u, A + 1, d), 'counted 1 mark too many'], [val(a + first, d) + ' ' + many(u, a + first, d), 'this is the ' + short + ' one']]; c.steps = [st('Find the last X and the first X.', hiS + ' and ' + loS, 'The last X is the ' + long + '.'), st('Subtract.', hiS + ' ' + MINUS + ' ' + loS + ' = ' + val(A, d) + (ch ? ' ' + many(u, A, d) : ''), 'The difference is ' + val(A, d) + '.')]; c.mistake = (a + last) + ' = the ' + long + ', not the difference.'; }
      else { if (N[x] < 2) return null; A = N[x] * (a + x); c.prompt = is ? 'Find the total length of the ' + ths + ' that are ' + L(x) + ' long.' : 'Find the total in the ' + ths + ' of ' + L(x) + '.'; W2 = [[val(a + x + N[x], d) + ' ' + many(u, a + x + N[x], d), 'multiply, do not add'], [val(A + (a + x), d) + ' ' + many(u, A + (a + x), d), 'counted 1 X too many'], [N[x] + ' ' + many(u, N[x], 1), 'this is how many Xs']]; c.steps = [st('Count the Xs above ' + val(a + x, d) + '.', N[x] + ' Xs', 'Each X is ' + L(x) + '.'), st('Multiply.', N[x] + ' × ' + val(a + x, d) + ' = ' + val(A, d) + (ch ? ' ' + many(u, A, d) : ''), 'The total is ' + val(A, d) + '.')]; c.mistake = N[x] + ' = counted the Xs.'; if (N[x] === A || !ch && on(A, L(x))) return null; }
      if (!ch) { c.frame = '[] ' + wd; c.ans = [A]; return c; }
      var R = ask === 'most' ? L(x) : val(A, d) + ' ' + many(u, A, d); c.choices = ms.choices(r, R, W2, 3); c.leak = null; return c;
    }
  });

  // ================================================================ a table of lengths
  var OB = ['pencil', 'crayon', 'eraser', 'marker', 'brush', 'spoon', 'stick', 'ribbon'], WHO = ['Omar', 'Sara', 'Ali', 'Noor', 'Dana', 'Hamad', 'Mona', 'Reem'];
  ms.fam('ms_ltab', {
    label: 'A table of lengths', grades: ['G2'], tiers: [{ n: 3 }, { n: 4 }, { n: 5 }],
    make: function (r, t, P) {
      var ask = P.ask || 'longest', u = P.u || 'in', un = u === 'in' ? 'inches' : 'cm', who = !!P.who || ask === 'count', nm = ms.shuffle(r, who ? WHO : OB).slice(0, t.n), th = P.th || 'pencil', v = nm.map(function () { return ri(r, 2, ask === 'count' ? 7 : 12); }), c = {};
      if (ask !== 'count' && new Set(v).size < t.n) return null; var W = 330, h = 44, b = ms.rect(4, 4, 170, h, '#d9e9fb') + ms.rect(174, 4, 150, h, '#d9e9fb') + ms.txt(89, 34, who ? 'Name' : 'Object', 21, B) + ms.txt(249, 34, 'Length (' + u + ')', 21, B);
      nm.forEach(function (x, i) { var y = 4 + h * (i + 1); b += ms.rect(4, y, 170, h, '#ffffff') + ms.rect(174, y, 150, h, '#ffffff') + ms.txt(89, y + 30, x, 22, ' data-n="1"') + ms.num(249, y + 30, v[i], 22, ' data-v="1"'); }); c.picture = ms.svg(W, 8 + h * (t.n + 1), b, 'a table of lengths');
      if (ask === 'count') { var x = pick(r, v), k = v.filter(function (y) { return y === x; }).length; if (k < 2 && t.k || k === x || k === t.n) return null; c.prompt = 'Count the ' + th + 's that are ' + x + ' ' + un + ' long.'; c.frame = '[] ' + (k === 1 ? th : th + 's'); c.ans = [k]; c.leak = 'joined'; c.steps = [st('Look down the lengths.', v.join(', '), 'Find each ' + x + '.'), st('Count the ' + x + 's.', k + (k === 1 ? ' ' + th : ' ' + th + 's'), 'There ' + (k === 1 ? 'is' : 'are') + ' ' + k + '.')]; c.mistake = x + ' = the length, not how many.'; return c; }
      if (ask === 'diff') { var i = ri(r, 0, t.n - 1), j = ri(r, 0, t.n - 1), g = v[i] - v[j]; if (g < 1 || g === v[j]) return null; c.prompt = 'Find how much longer ' + (who ? nm[i] + '’s ' + th + ' is than ' + nm[j] + '’s ' + th : 'the ' + nm[i] + ' is than the ' + nm[j]) + '.'; c.frame = '[] ' + un; c.ans = [g]; c.leak = 'joined'; c.steps = [st('Find both lengths in the table.', v[i] + ' and ' + v[j], nm[i] + ': ' + v[i] + '. ' + nm[j] + ': ' + v[j] + '.'), st('Subtract.', v[i] + ' ' + MINUS + ' ' + v[j] + ' = ' + g, 'It is ' + g + ' ' + un + ' longer.')]; c.mistake = (v[i] + v[j]) + ' = added, not subtracted.'; return c; }
      var up = ask === 'longest', m = up ? Math.max.apply(0, v) : Math.min.apply(0, v), a = v.indexOf(m), keep = [a].concat(ms.shuffle(r, nm.map(function (q, z) { return z; }).filter(function (z) { return z !== a; })).slice(0, 3)).sort();
      c.prompt = who ? 'Circle the name with the ' + ask + ' ' + th + '.' : 'Circle the ' + ask + ' object in the table.'; c.choices = { items: keep.map(function (z) { return nm[z]; }), right: keep.indexOf(a), why: keep.map(function (z) { return z === a ? '' : 'it is ' + v[z] + ' ' + un; }), style: CIR };
      c.steps = [st('Look down the lengths.', v.join(', '), 'Find the ' + (up ? 'greatest' : 'smallest') + ' number.'), st('Read the name beside it.', m + ' ' + un + ': ' + nm[a], nm[a] + ' is the ' + ask + '.')]; if (who) c.steps[1].say = nm[a] + ' has the ' + ask + ' ' + th + '.'; return c;
    }
  });
})(typeof window !== 'undefined' ? window : (typeof globalThis !== 'undefined' ? globalThis : this));
