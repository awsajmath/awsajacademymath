/* Elementary Math: Regenerate engine, percents and ratios (Grades 4 and 5; Grade 2 to 4 "times as many").
 * Each type has kinds (params.k); a kind has its own tiers, easy to hard, and keeps one picture model.
 *   rp_pctof     percent of a number                 one, two (10% first), money
 *   rp_pctshow   what percent is shaded              one, both (shaded and not shaded)
 *   rp_pctconv   fractions, decimals and percents    f2p, p2d, d2p, all
 *   rp_pcttf     True or False for each one          eq, of, way, cmp
 *   rp_pctpick   circle the one                      frac, pfrac, dec, great, calc, of
 *   rp_pctclaim  Is ... right? then the percent      dec, frac, of
 *   rp_ratio     write the ratio from the picture    two, both, three, words
 *   rp_forevery  For every [] red, there are [] blue pic, simple, find
 *   rp_scale     ratio problems                      one, all
 *   rp_ratiofrac ratios and fractions of the whole   parts, frac, ratio
 *   rp_ratiopick which ratio is the same             pick, tf, order
 *   rp_rate      the cost of more or fewer           cost, count, pick
 *   rp_addmul    link two numbers, next number       link, next, tf
 *   rp_times     twice, 3 times as many              find, pic, pick, tf
 * Solvers: ratio_test.js (each answer worked out from the student text and the picture).
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? require('../regen.js') : null);
  if (!Regen || !Regen.register) throw new Error('ratio.js: load regen.js first');
  var K = Regen.kit, ri = K.ri, pick = K.pick, fmt = K.fmt, svgWrap = K.svgWrap, shuffle = K.shuffle;
  function gcd(a, b) { while (b) { var t = a % b; a = b; b = t; } return a; }
  function F(n, d) { return n + '/' + d; }
  function hd(u) { var s = (u / 100).toFixed(2).replace(/0+$/, '').replace(/\.$/, ''); return s; }   // hundredths as a decimal
  function qr(c) { return c % 100 ? fmt(Math.floor(c / 100)) + '.' + ('0' + c % 100).slice(-2) : fmt(c / 100); }  // cents as riyals
  function st(text, change, say) { return { text: text, change: change, say: say || text }; }
  function fail(n) { throw new Error(n); }
  function loop(name, f) { for (var i = 0; i < 800; i++) { var v = f(i); if (v) return v; } return fail(name); }
  function type(name, label, grades, kinds, def) {
    def.label = label; def.grades = grades; def.ownOrder = 'all'; def.kindParam = 'k';
    var first = Object.keys(kinds)[0];
    def.tiers = function (P) { return kinds[P.k] || kinds[first]; };
    def.defaultTier = function () { return 1; };
    var pk = def.pick, bd = def.build;
    def.pick = function (r, t, P) { var k = kinds[P.k] ? P.k : first; return loop(name + ' ' + k, function () { var v = pk[k](r, t, P); if (v) v.k = k; return v; }); };
    def.build = function (v, P) { var c = bd(v, P); c.meta = Object.assign({ format: 'number', kind: v.k }, c.meta || {}); return c; };
    Regen.register(name, def);
  }
  // True or False rows: rows = [{ s, truth, fact }], never all the same
  function mix(r, n) { var a; do { a = []; for (var i = 0; i < n; i++) a.push(r() < 0.5); } while (a.every(function (x) { return x === a[0]; })); return a; }
  function distinct(rows) { return rows.every(function (x) { return x; }) && rows.every(function (x, i) { return rows.every(function (y, j) { return i === j || x.s !== y.s; }); }); }
  function rowsCard(rows, how) {
    var tf = rows.map(function (x) { return x.truth ? 'True' : 'False'; });
    return { prompt: 'Circle True or False for each one.', ans: tf,
      choices: { style: 'rows', items: ['True', 'False'], rows: rows.map(function (x) { return { text: x.s, right: x.truth ? 0 : 1, why: x.truth ? '' : 'The right fact: ' + x.fact + '.' }; }) },
      steps: [st(how, rows.map(function (x) { return x.fact; }).join('; '), 'Work it out first. Then compare.'), st('Circle True or False each time.', tf.join(', '), 'True if it matches. False if not.')],
      mistake: rows.filter(function (x) { return !x.truth; }).map(function (x) { return x.s.replace(/\.$/, '') + ' is false: ' + x.fact + '.'; }).join(' ') };
  }
  function listCard(prompt, items, right, why, steps) {
    return { prompt: prompt, ans: [K.LETTERS[right]], choices: { items: items, right: right, why: why }, steps: steps, mistake: why.map(function (w, i) { return i === right ? '' : items[i] + ' = ' + w; }).filter(Boolean).join('; ') + '.' };
  }
  // the right item and 3 wrong ones in a new order: { items, right, why }
  function order4(r, right, wrong) {
    var a = [[right, '']].concat(wrong.slice(0, 3)); if (a.length < 4 || a.some(function (x, i) { return a.some(function (y, j) { return i !== j && String(x[0]) === String(y[0]); }); })) return null;
    a = shuffle(r, a); return { items: a.map(function (x) { return String(x[0]); }), why: a.map(function (x) { return x[1]; }), right: a.findIndex(function (x) { return String(x[0]) === String(right); }) };
  }

  // ---------------------------------------------------------------- pictures
  var INK = '#1A1614', FILL = '#2f6fbd', PALE = '#ffffff';
  var COL = { red: '#e04a3a', blue: '#2f6fbd', yellow: '#f2b705', green: '#3f9b3a', orange: '#e8862e', purple: '#8e44ad' };
  var COLORS = Object.keys(COL);
  function square100(n) {
    var c = 20, s = '';
    for (var i = 0; i < 100; i++) { var x = Math.floor(i / 10), y = i % 10; s += '<rect data-cell="' + (i < n ? 1 : 0) + '" x="' + (4 + x * c) + '" y="' + (4 + y * c) + '" width="' + c + '" height="' + c + '" fill="' + (i < n ? FILL : PALE) + '" stroke="#5b6470" stroke-width="1"/>'; }
    return svgWrap(208, 208, s + '<rect x="4" y="4" width="200" height="200" fill="none" stroke="' + INK + '" stroke-width="2.5"/>', 'percent picture');
  }
  function bar(d, n) {
    var W = 480, w = W / d, s = '';
    for (var i = 0; i < d; i++) s += '<rect data-cell="' + (i < n ? 1 : 0) + '" x="' + (4 + i * w) + '" y="4" width="' + w + '" height="64" fill="' + (i < n ? FILL : PALE) + '" stroke="' + INK + '" stroke-width="2"/>';
    return svgWrap(W + 8, 72, s, 'percent picture');
  }
  // the percent bar of a number: 0% to 100% above, 0 and the number below, the asked part colored
  function pctBar(p, n, d) {
    var W = 520, w = W / d, k = p * d / 100, s = '', tx = function (x, y, t, an) { return '<text x="' + x + '" y="' + y + '" font-family="Lexend, Arial, sans-serif" font-size="19" font-weight="600" fill="' + INK + '" text-anchor="' + (an || 'middle') + '">' + t + '</text>'; };
    for (var i = 0; i < d; i++) s += '<rect data-cell="' + (i < k ? 1 : 0) + '" x="' + (34 + i * w) + '" y="32" width="' + w + '" height="46" fill="' + (i < k ? '#bcd3ee' : PALE) + '" stroke="' + INK + '" stroke-width="1.8"/>';
    s += tx(34, 22, '0%') + tx(34 + W, 22, '100%') + tx(34, 102, '0') + tx(34 + W, 102, fmt(n));
    s += p < 100 && p > 8 && p < 90 ? tx(34 + W * p / 100, 22, p + '%') : '';
    return svgWrap(W + 82, 110, s, 'percent bar');
  }
  // rows of counters, one row for each color: groups = [['red', 3], ['blue', 2]]
  function counters(groups) {
    var m = Math.max.apply(null, groups.map(function (g) { return g[1]; })), c = 40, s = '';
    groups.forEach(function (g, y) { s += '<g data-part="' + g[0] + '">'; for (var i = 0; i < g[1]; i++) s += '<circle cx="' + (24 + i * c) + '" cy="' + (24 + y * 46) + '" r="16" fill="' + COL[g[0]] + '" stroke="' + INK + '" stroke-width="1.8"/>'; s += '</g>'; });
    return svgWrap(8 + m * c, groups.length * 46 + 4, s, 'counters in rows');
  }
  function twoColors(r) { var a = shuffle(r, COLORS); return [a[0], a[1], a[2]]; }

  // ---------------------------------------------------------------- percent of a number
  function pctSteps(p, n, a) {
    var q = function (x) { return fmt(n * x / 100); };
    if (p === 50) return [st('50% is one half.', fmt(n) + ' ÷ 2 = ' + fmt(a), 'Halve the number.')];
    if (p === 25) return [st('25% is one fourth.', fmt(n) + ' ÷ 4 = ' + fmt(a), 'Divide by 4.')];
    if (p === 75) return [st('Find 25% first.', fmt(n) + ' ÷ 4 = ' + q(25)), st('75% is 3 groups of 25%.', '3 × ' + q(25) + ' = ' + fmt(a))];
    if (p === 10) return [st('10% is one tenth.', fmt(n) + ' ÷ 10 = ' + fmt(a), 'Divide by 10.')];
    if (p === 1) return [st('1% is one hundredth.', fmt(n) + ' ÷ 100 = ' + fmt(a), 'Divide by 100.')];
    if (p === 5) return [st('Find 10% first.', fmt(n) + ' ÷ 10 = ' + q(10)), st('5% is half of 10%.', q(10) + ' ÷ 2 = ' + fmt(a))];
    if (p === 99) return [st('Find 1% first.', fmt(n) + ' ÷ 100 = ' + q(1)), st('99% is 100% take away 1%.', fmt(n) + ' − ' + q(1) + ' = ' + fmt(a))];
    if (p % 10 === 0) return [st('Find 10% first.', fmt(n) + ' ÷ 10 = ' + q(10)), st(p + '% is ' + p / 10 + ' groups of 10%.', p / 10 + ' × ' + q(10) + ' = ' + fmt(a))];
    var t = p - 5;
    return [st('Find 10%. Then find ' + t + '%.', '10% = ' + q(10) + ', ' + t + '% = ' + q(t)), st('5% is half of 10%.', '5% = ' + q(5)), st('Add the two parts.', q(t) + ' + ' + q(5) + ' = ' + fmt(a))];
  }
  var OF = [{ ps: [50, 10], lo: 2, hi: 12, u: 10 }, { ps: [20, 25, 30, 40, 60], lo: 2, hi: 20, u: 20 }, { ps: [70, 80, 90, 75, 5], lo: 6, hi: 45, u: 20 }, { ps: [15, 35, 45, 55, 65], lo: 4, hi: 40, u: 20 }, { ps: [99, 1], lo: 11, hi: 90, u: 100 }];
  function ofPick(r, t) { var p = pick(r, t.ps), n = ri(r, t.lo, t.hi) * t.u, a = p * n / 100; return a % 1 || a === p || a === n || a < 2 || String(a) === '10' ? null : { p: p, n: n, a: a }; }
  type('rp_pctof', 'Find a percent of a number', ['G5'], { one: OF, bar: OF.slice(0, 3), money: OF.slice(0, 4),
    two: [{ ps: [20, 30], lo: 2, hi: 12, u: 10 }, { ps: [40, 60, 70], lo: 4, hi: 50, u: 10 }, { ps: [80, 90], lo: 11, hi: 90, u: 20 }] }, {
    pick: { one: ofPick, bar: ofPick, two: ofPick, money: function (r, t) { var v = ofPick(r, t); if (v) v.w = pick(r, ['A school bag costs', 'A game costs', 'A school trip costs', 'A tablet costs', 'A bike costs']); return v; } },
    build: function (v) {
      var x = v.p + '% of ' + (v.k === 'money' ? 'QR ' : '') + fmt(v.n), s = pctSteps(v.p, v.n, v.a), wrong = v.p === 10 ? v.n - 10 : v.p === 50 ? v.n - 50 : v.n / v.p, o = {};
      if (v.k === 'two') { var t = v.n / 10; o = { prompt: 'Find ' + x + '.', frame: '10% of ' + fmt(v.n) + ' = []\n' + x + ' = []', ans: [fmt(t), fmt(v.a)] }; }
      else if (v.k === 'money') o = { prompt: v.w + ' QR ' + fmt(v.n) + '. Find ' + x + '.', frame: x + ' = QR []', ans: [fmt(v.a)] };
      else o = { prompt: 'Find ' + x + '.' + (v.k === 'bar' ? ' Use the percent bar.' : ''), frame: x + ' = []', ans: [fmt(v.a)] };
      if (v.k === 'bar') o.picture = pctBar(v.p, v.n, v.p % 25 === 0 && v.p !== 50 ? 4 : v.p === 5 ? 20 : 10);
      if (s.length < 2) s.unshift(st('The whole number is 100%.', '100% = ' + fmt(v.n)));
      o.steps = s; o.mistake = v.p === 1 || v.p === 99 || wrong % 1 || wrong <= 0 || wrong === v.a ? 'The whole is 100%, so the answer is less than ' + fmt(v.n) + '.' : fmt(wrong) + ' = ' + (v.p === 10 || v.p === 50 ? 'took away ' + v.p + ', not ' + v.p + '%.' : 'divided by ' + v.p + '. ' + v.p + '% is not ÷ ' + v.p + '.');
      return o;
    }
  });

  // ---------------------------------------------------------------- what percent is shaded
  var SH = [{ d: [10] }, { d: [100], tens: 1 }, { d: [100] }, { d: [5, 4] }, { d: [20, 25] }];
  function shPick(r, t) { var d = pick(r, t.d), n = ri(r, 1, d - 1); if (d === 100 && (t.tens ? n % 10 : n % 10 === 0 || n < 11)) return null; if (n * 100 / d === 50) return null; return { d: d, n: n }; }
  type('rp_pctshow', 'What percent is shaded?', ['G4', 'G5'], { one: SH, both: SH }, {
    pick: { one: shPick, both: shPick },
    build: function (v) {
      var e = 100 / v.d, p = v.n * e, both = v.k === 'both';
      var s = v.d === 100 ? [st('The square has 100 equal parts.', '1 part = 1%'), st('Count the shaded parts.', p + ' parts = ' + p + '%')] : [st('The bar is 100%. It has ' + v.d + ' equal parts.', '100% ÷ ' + v.d + ' = ' + e + '%'), st('Count the shaded parts.', v.n + ' × ' + e + '% = ' + p + '%')];
      if (both) s.push(st('The rest is not shaded.', '100% − ' + p + '% = ' + (100 - p) + '%'));
      return { prompt: both ? 'Find the percent that is shaded and the percent that is not shaded.' : 'Find the percent that is shaded.', frame: both ? 'Shaded: []%\nNot shaded: []%' : 'This is []%.',
        picture: v.d === 100 ? square100(v.n) : bar(v.d, v.n), ans: both ? [String(p), String(100 - p)] : [String(p)], steps: s,
        mistake: v.d === 100 ? 100 - p + '% = counted the parts that are not shaded.' : v.n + '% = counted the parts. Each part is ' + e + '%, not 1%.' };
    }
  });

  // ---------------------------------------------------------------- fractions, decimals and percents
  var FD = [{ d: [10] }, { d: [2, 4, 5] }, { d: [20, 25, 50] }], PC = [{ lo: 1, hi: 9, u: 10 }, { lo: 11, hi: 99, u: 1 }, { lo: 2, hi: 9, u: 1 }];
  function frPick(r, t) { var d = pick(r, t.d), n = ri(r, 1, d - 1); return gcd(n, d) !== 1 && d !== 10 ? null : { n: n, d: d, p: n * 100 / d }; }
  function pcPick(r, t) { var p = ri(r, t.lo, t.hi) * t.u; return t.lo === 11 && p % 10 === 0 ? null : { p: p }; }
  type('rp_pctconv', 'Fractions, decimals and percents', ['G4', 'G5'], { f2p: FD, all: FD, p2d: PC, d2p: PC }, {
    pick: { f2p: frPick, all: frPick, p2d: pcPick, d2p: pcPick },
    build: function (v) {
      var p = v.p, d = hd(p), h = p + ' hundredths';
      if (v.k === 'p2d') return { prompt: 'Write the percent as a decimal.', frame: p + '% = []', ans: [d], steps: [st('Percent means out of 100.', p + '% = ' + h), st('Write the hundredths as a decimal.', p + '% = ' + d)], mistake: (p < 10 ? '0.' + p + ' = ' + p + ' tenths. ' + p + '% is ' + p + ' hundredths.' : p % 10 ? (p / 10) + ' = divided by 10, not by 100.' : p / 10 + ' = divided by 10, not by 100.') };
      if (v.k === 'd2p') return { prompt: 'Write the decimal as a percent.', frame: d + ' = []%', ans: [String(p)], steps: [st('Read the decimal in hundredths.', d + ' = ' + h), st('Hundredths are percents.', d + ' = ' + p + '%')], mistake: (p % 10 === 0 ? p / 10 + '% = read the tenths as hundredths.' : p < 10 ? p * 10 + '% = read ' + p + ' hundredths as ' + p + ' tenths.' : 'Read all the digits: ' + d + ' is ' + h + '.') };
      var m = 100 / v.d, f = F(v.n, v.d), s = [st('Make the denominator 100.', v.d + ' × ' + m + ' = 100'), st('Multiply the numerator by ' + m + ' too.', v.n + ' × ' + m + ' = ' + p), st('Hundredths are percents.', f + ' = ' + p + '%')];
      if (v.k === 'f2p') return { prompt: 'Write the fraction as a percent.', frame: f + ' = []/100 = []%', ans: [String(p), String(p)], steps: s, mistake: v.n + '% = used only the numerator.' };
      s[2] = st('Write the decimal and the percent.', p + '/100 = ' + d + ' = ' + p + '%');
      return { prompt: 'Write ' + f + ' as hundredths, a decimal and a percent.', frame: f + ' = []/100 = [] = []%', ans: [String(p), d, String(p)], steps: s, mistake: v.n + '% = used only the numerator.' };
    }
  });

  // ---------------------------------------------------------------- True or False for each one
  function eqRow(r, t, ok) {
    if (t.f) { var q = frPick(r, t); if (!q) return null; if (!ok && q.n === q.p) return null; return { s: F(q.n, q.d) + ' = ' + (ok ? q.p : pick(r, [q.n, q.p + 10])) + '%', truth: ok, fact: F(q.n, q.d) + ' = ' + q.p + '%', p: q.p }; }
    var v = pcPick(r, { lo: 1, hi: t.two ? 99 : 9, u: t.two ? 1 : 10 }); if (!v) return null; var w = v.p % 10 ? (v.p < 10 ? v.p * 10 : 0) : v.p / 10; if (!ok && !w) return null;
    return { s: hd(v.p) + ' = ' + (ok ? v.p : w) + '%', truth: ok, fact: hd(v.p) + ' = ' + v.p + '%' };
  }
  function ofRow(r, t, ok) { var v = ofPick(r, t); if (!v) return null; var w = ok ? v.a : v.p === 10 || v.p === 50 ? v.n / (v.p === 10 ? 5 : 10) : v.n / v.p; if (w % 1 || (!ok && w === v.a)) return null; return { s: v.p + '% of ' + fmt(v.n) + ' = ' + fmt(w), truth: ok, fact: v.p + '% of ' + fmt(v.n) + ' = ' + fmt(v.a) }; }
  function wayRow(r, t, ok, P) {
    var k = pick(r, t.w), a, b, s, p;
    if (k === '+') { a = ri(r, 1, 8) * 10; b = ri(r, 1, 9 - a / 10) * 10; p = a + b; s = a + '% + ' + b + '%'; }
    else if (k === '−') { b = t.five ? ri(r, 0, 8) * 10 + 5 : ri(r, 1, 9) * 10; p = 100 - b; s = '100% − ' + b + '%'; }
    else { b = pick(r, t.five ? [5, 15, 25] : [10, 20]); a = ri(r, 2, 6); p = a * b; if (p >= 100) return null; s = a + ' × ' + b + '%'; }
    var x = ok ? p : p + pick(r, [10, -10]); if (x <= 0 || x > 100) return null;
    return { s: x + '% = ' + s, truth: ok, fact: s + ' = ' + p + '%' };
  }
  function cmpRow(r, t, ok) {
    var p = ri(r, 1, 9) * 10, q = ri(r, 2, 95), f = t.f ? frPick(r, { d: t.f }) : null; if (t.f && !f) return null; if (f) p = f.p; if (p === q || q % 10 === 0 || Math.abs(p - q) > 45) return null;
    var g = p > q, a = f ? F(f.n, f.d) : hd(p), say = ok ? g : !g;
    return { s: a + ' is ' + (say ? 'greater' : 'less') + ' than ' + q + '%.', truth: ok, fact: a + ' = ' + p + '%, and ' + p + '% is ' + (g ? 'greater' : 'less') + ' than ' + q + '%' };
  }
  function rowsPick(row) { return function (r, t, P) { var rows = mix(r, 3).map(function (ok) { for (var i = 0; i < 60; i++) { var x = row(r, t, ok, P); if (x) return x; } return null; }); return distinct(rows) ? { rows: rows } : null; }; }
  type('rp_pcttf', 'True or False for each one (percents)', ['G4', 'G5'], { eq: [{ two: 0 }, { f: 1, d: [10] }, { f: 1, d: [2, 4, 5] }, { f: 1, d: [20, 25, 50] }], of: OF.slice(0, 4), way: [{ w: ['+'] }, { w: ['−', '×'] }, { w: ['−', '×'], five: 1 }], cmp: [{ dec: 1 }, { f: [2, 4, 5] }, { f: [20, 25, 50] }] }, {
    pick: { eq: rowsPick(eqRow), of: rowsPick(ofRow), way: rowsPick(wayRow), cmp: rowsPick(cmpRow) },
    build: function (v) { return rowsCard(v.rows, v.k === 'cmp' ? 'Write each amount as a percent.' : 'Work out each percent.'); }
  });

  // ---------------------------------------------------------------- circle the one
  type('rp_pctpick', 'Circle the one that is equal (percents)', ['G4', 'G5'], { frac: FD, pfrac: PC, dec: [{ lo: 1, hi: 9, u: 10 }, { lo: 2, hi: 9, u: 1 }, { lo: 11, hi: 99, u: 1 }], great: [{ d: [10] }, { d: [2, 4, 5] }, { d: [20, 25, 50] }], calc: [{ ps: [50, 10] }, { ps: [25, 1] }, { ps: [20, 5] }], of: OF.slice(1, 4) }, {
    pick: {
      frac: function (r, t) { var q = frPick(r, t); if (!q) return null; var o = order4(r, q.p + '%', [[q.n + '%', 'used only the numerator'], [q.d + '%', 'used only the denominator'], [(q.p > 50 ? q.p - 15 : q.p + 15) + '%', 'is not ' + q.p + ' hundredths']]); return o && Object.assign(q, o); },
      dec: function (r, t) { var q = pcPick(r, t); if (!q) return null; var p = q.p, o = order4(r, hd(p), [[p % 10 || p < 10 ? String(p / 10) : hd(p / 10), 'is ' + (p % 10 || p < 10 ? p * 10 : p / 10) + '%'], [String(p), 'is ' + p + ' wholes'], ['0.00' + String(p).replace(/0$/, ''), 'is less than 1%']]); return o && Object.assign(q, o); },
      pfrac: function (r, t) { var q = pcPick(r, t); if (!q || q.p === 10) return null; var p = q.p, o = order4(r, F(p, 100), [[F(p, 10), 'is ' + p + ' tenths'], [F(100, p), 'is upside down'], [F(1, p), 'is only 1 part of ' + p]]); return o && Object.assign(q, o); },
      great: function (r, t) {
        var q = frPick(r, t), b = q && q.p; if (!q || b < 20) return null; var x = b - ri(r, 1, 9), y = b - ri(r, 2, 12), big = r() < 0.5 ? null : ri(r, 1, 4); if (x <= 0 || y <= 0 || x === y || x % 10 === 0) return null;
        var top = big && b + big < 100 ? b + big : b, items = [[F(q.n, q.d), b], [hd(top === b ? x : top), top === b ? x : top], [y + '%', y], [hd(Math.max(1, b - 13)), Math.max(1, b - 13)]];
        if (new Set(items.map(function (i) { return i[1]; })).size < 4) return null; var m = Math.max.apply(null, items.map(function (i) { return i[1]; })); items = shuffle(r, items);
        return { n: q.n, d: q.d, items: items.map(function (i) { return i[0]; }), ps: items.map(function (i) { return i[1]; }), right: items.findIndex(function (i) { return i[1] === m; }), why: items.map(function (i) { return i[1] === m ? '' : i[1] + '%'; }), p: m };
      },
      calc: function (r, t) { var p = pick(r, t.ps), n = ri(r, 2, 9) * 100, d = 100 / p, o = order4(r, fmt(n) + ' ÷ ' + d, [[fmt(n) + ' ÷ ' + (p === d ? 100 : p), 'divided by the percent'], [fmt(n) + ' × ' + p, 'multiplied by the percent'], [fmt(n) + ' − ' + p, 'took away the number, not the percent']]); return o && Object.assign({ p: p, n: n, dv: d }, o); },
      of: function (r, t) { var v = ofPick(r, t); if (!v || v.a * 10 === v.n) return null; var o = order4(r, fmt(v.a), [[fmt(v.a * 10), '10 times too big'], [v.n > v.p ? fmt(v.n - v.p) : fmt(v.n + v.p), v.n > v.p ? 'took away the number, not the percent' : 'added the number, not the percent'], [fmt(v.n - v.a), 'found the part that is left']]); return o && Object.assign(v, o); }
    },
    build: function (v) {
      var R = v.items[v.right], s;
      if (v.k === 'frac') return listCard('Which percent is equal to ' + F(v.n, v.d) + '? Circle it.', v.items, v.right, v.why, [st('Make the denominator 100.', F(v.n, v.d) + ' = ' + F(v.p, 100)), st('Hundredths are percents.', F(v.p, 100) + ' = ' + R)]);
      if (v.k === 'dec') return listCard('Which decimal is equal to ' + v.p + '%? Circle it.', v.items, v.right, v.why, [st('Percent means out of 100.', v.p + '% = ' + v.p + ' hundredths'), st('Write the hundredths as a decimal.', v.p + '% = ' + R)]);
      if (v.k === 'pfrac') return listCard('Which fraction is equal to ' + v.p + '%? Circle it.', v.items, v.right, v.why, [st('Percent means out of 100.', v.p + '% = ' + v.p + ' out of 100'), st('Write it as a fraction.', v.p + '% = ' + R)]);
      if (v.k === 'great') return listCard('Which is the greatest? Circle it.', v.items, v.right, v.why.map(function (w, i) { return i === v.right ? '' : w; }), [st('Write each one as a percent.', v.items.map(function (x, i) { return x + (x.slice(-1) === '%' ? '' : ' = ' + v.ps[i] + '%'); }).join(', ')), st('Find the greatest percent.', v.p + '% is the greatest: ' + R)]);
      if (v.k === 'calc') return listCard('Which one finds ' + v.p + '% of ' + fmt(v.n) + '? Circle it.', v.items, v.right, v.why, [st('How many groups of ' + v.p + '% make 100%?', '100 ÷ ' + v.p + ' = ' + v.dv), st('Divide the number by ' + v.dv + '.', v.p + '% of ' + fmt(v.n) + ' = ' + R)]);
      s = pctSteps(v.p, v.n, v.a); if (s.length < 2) s.unshift(st('The whole number is 100%.', '100% = ' + fmt(v.n)));
      return listCard('What is ' + v.p + '% of ' + fmt(v.n) + '? Circle it.', v.items, v.right, v.why, s);
    }
  });

  // ---------------------------------------------------------------- a claim: circle True or False, then write it
  function claim(name) { return function (r, t, P) { var q = name(r, t, P); if (!q) return null; q.ok = r() < 0.35; return q; }; }
  type('rp_pctclaim', 'True or False, then write the percent', ['G4', 'G5'], { dec: [{ lo: 1, hi: 9, u: 10 }, { lo: 2, hi: 9, u: 1 }], frac: FD, of: OF.slice(0, 3) }, {
    pick: { dec: claim(pcPick), frac: claim(frPick), of: claim(function (r, t) { var v = ofPick(r, t); return v && v.a !== v.p && v.n / v.p !== v.a ? v : null; }) },
    build: function (v) {
      var L, right, wrong, ask = 'Circle True or False. Then write the right percent.', s;
      if (v.k === 'of') { L = v.p + '% of ' + fmt(v.n); right = fmt(v.a); wrong = v.p === 10 || v.p === 50 ? String(v.p) : fmt(Math.floor(v.n / v.p)); ask = 'Circle True or False. Then write the right number.'; s = pctSteps(v.p, v.n, v.a).slice(-1); if (wrong === right) wrong = fmt(v.a + 10); }
      else { L = v.k === 'dec' ? hd(v.p) : F(v.n, v.d); right = v.p + ''; wrong = v.k === 'dec' ? String(v.p % 10 ? v.p * 10 : v.p / 10) : String(v.n); s = [st('Write it in hundredths.', L + ' = ' + v.p + ' hundredths')]; }
      var u = v.k === 'of' ? '' : '%', shown = v.ok ? right : wrong;
      return { story: 'Tiny says: “' + L + ' is ' + shown + u + '.”', prompt: ask, frame: L + ' = []' + u, ans: [right],
        choices: { style: 'circle', boxes: true, items: ['True', 'False'], right: v.ok ? 0 : 1, why: ['it is ' + right + u + ', not ' + shown + u, 'it is ' + right + u + ', so the claim is true'] },
        steps: s.concat([st('Compare with what Tiny says.', L + ' = ' + right + u + ', so it is ' + (v.ok ? 'true' : 'false') + ': ' + right)]), mistake: '' };
    }
  });

  // ---------------------------------------------------------------- write the ratio
  var RT = [{ lo: 1, hi: 3 }, { lo: 2, hi: 6 }, { lo: 4, hi: 9 }];
  function abPick(r, t) { var a = ri(r, t.lo, t.hi), b = ri(r, t.lo, t.hi); if (a === b || Math.max(a, b) !== t.hi && Math.max(a, b) !== t.hi - 1 || (t.hi === 6 && Math.max(a, b) < 5) || (t.hi === 3 && Math.max(a, b) > 3)) return null; return { a: a, b: b, c: twoColors(r) }; }
  type('rp_ratio', 'Write the ratio', ['G5'], { two: RT, both: RT, words: RT, three: RT }, {
    pick: { two: abPick, both: abPick, words: abPick, three: function (r, t) { var v = abPick(r, t); if (!v) return null; v.e = ri(r, t.lo, t.hi); return v.e === v.a || v.e === v.b ? null : v; } },
    build: function (v) {
      var a = v.c[0], b = v.c[1], c = v.c[2], x = v.a + ' : ' + v.b, y = v.b + ' : ' + v.a;
      if (v.k === 'three') return { prompt: 'Write the ratio of ' + a + ' to ' + b + ' to ' + c + '.', frame: a + ' : ' + b + ' : ' + c + ' = [] : [] : []', picture: counters([[a, v.a], [b, v.b], [c, v.e]]), ans: [String(v.a), String(v.b), String(v.e)],
        steps: [st('Count each color.', v.a + ' ' + a + ', ' + v.b + ' ' + b + ', ' + v.e + ' ' + c), st('Write the numbers in the same order.', x + ' : ' + v.e)], mistake: v.e + ' : ' + v.b + ' : ' + v.a + ' = wrote the colors in another order.' };
      var both = v.k !== 'two', o = { prompt: 'Write the ratio of ' + a + ' to ' + b + '.' + (both ? ' Then write ' + b + ' to ' + a + '.' : ''), frame: a + ' to ' + b + ': [] : []' + (both ? '\n' + b + ' to ' + a + ': [] : []' : ''), ans: both ? [v.a, v.b, v.b, v.a].map(String) : [String(v.a), String(v.b)],
        steps: [st('Find each number.', v.a + ' ' + a + ', ' + v.b + ' ' + b), st('The first color named goes first.', a + ' to ' + b + ': ' + x)], mistake: both ? 'The order changes the ratio: ' + x + ' is not ' + y + '.' : y + ' = wrote ' + b + ' first.' };
      if (both) o.steps.push(st('Change the order.', b + ' to ' + a + ': ' + y));
      if (v.k === 'words') { o.story = 'For every ' + v.a + ' ' + a + ', there ' + (v.b === 1 ? 'is ' : 'are ') + v.b + ' ' + b + '.'; o.leak = 'joined'; } else o.picture = counters([[a, v.a], [b, v.b]]);
      return o;
    }
  });

  // ---------------------------------------------------------------- For every ...
  function ev(a, x, b, y) { return 'For every ' + a + ' ' + x + ', there are ' + b + ' ' + y + '.'; }
  var MANY = [['cats', 'birds'], ['squares', 'circles'], ['apples', 'pears'], ['pens', 'pencils'], ['cows', 'sheep'], ['forks', 'spoons'], ['boys', 'girls']];
  type('rp_forevery', 'Ratio words: for every ...', ['G5'], { pic: RT, simple: [{ s: [2, 3], hi: 3 }, { s: [4, 5], hi: 4 }, { s: [6, 8], hi: 6 }], find: [{ b: [2, 3], g: [2, 5] }, { b: [4, 6], g: [3, 8] }, { b: [7, 9], g: [4, 12] }] }, {
    pick: { pic: function (r, t) { var v = abPick(r, t); return v && gcd(v.a, v.b) === 1 ? v : null; },
      simple: function (r, t) { var s = pick(r, t.s), a = ri(r, 1, t.hi), b = ri(r, 1, t.hi); return a === b || gcd(a, b) !== 1 || a * s === b || b * s === a ? null : { s: s, a: a, b: b, w: pick(r, MANY) }; },
      find: function (r, t) { var b = ri(r, t.b[0], t.b[1]), g = ri(r, t.g[0], t.g[1]); return b === g ? null : { b: b, g: g, c: twoColors(r) }; } },
    build: function (v) {
      if (v.k === 'pic') return { prompt: 'Complete the sentence.', frame: 'For every [] ' + v.c[0] + ', there are [] ' + v.c[1] + '.', picture: counters([[v.c[0], v.a], [v.c[1], v.b]]), ans: [String(v.a), String(v.b)], steps: [st('Count the ' + v.c[0] + '. Count the ' + v.c[1] + '.', v.a + ' and ' + v.b), st('Write the numbers in the sentence.', ev(v.a, v.c[0], v.b, v.c[1]))], mistake: 'Read the color after each box: ' + v.c[0] + ' is ' + v.a + '.' };
      if (v.k === 'simple') { var A = v.a * v.s, B = v.b * v.s; return { prompt: 'There are ' + A + ' ' + v.w[0] + ' and ' + B + ' ' + v.w[1] + '. Write the simplest sentence.', frame: 'For every [] ' + v.w[0] + ', there are [] ' + v.w[1] + '.', ans: [String(v.a), String(v.b)], leak: 'joined',
        steps: [st('Find the greatest common factor.', 'GCF of ' + A + ' and ' + B + ' = ' + v.s), st('Divide both numbers by ' + v.s + '.', A + ' ÷ ' + v.s + ' = ' + v.a + ', ' + B + ' ÷ ' + v.s + ' = ' + v.b), st('Write the sentence.', ev(v.a, v.w[0], v.b, v.w[1]))], mistake: 'Divide both numbers by the same number, ' + v.s + '.' }; }
      var n = v.b * v.g;
      return { prompt: 'For every 1 ' + v.c[0] + ' counter, there are ' + v.b + ' ' + v.c[1] + ' counters. There are ' + n + ' ' + v.c[1] + ' counters. How many ' + v.c[0] + ' counters?', frame: 'There are [] ' + v.c[0] + ' counters.', ans: [String(v.g)],
        steps: [st('Make groups of ' + v.b + ' ' + v.c[1] + '.', n + ' ÷ ' + v.b + ' = ' + v.g + ' groups'), st('Each group has 1 ' + v.c[0] + '.', v.g + ' groups = ' + v.g + ' ' + v.c[0])], mistake: n * v.b + ' = multiplied. Find how many groups first.' };
    }
  });

  // ---------------------------------------------------------------- ratio problems
  type('rp_scale', 'Ratio problems', ['G5'], { one: [{ a: [1, 1], b: [2, 5], s: [2, 6] }, { a: [2, 3], b: [2, 5], s: [2, 5] }, { a: [4, 6], b: [5, 9], s: [3, 9] }], all: [{ a: [1, 1], b: [2, 4], s: [2, 6] }, { a: [2, 3], b: [2, 5], s: [2, 6] }, { a: [4, 6], b: [5, 9], s: [4, 9] }] }, {
    pick: { one: scPick, all: scPick },
    build: function (v) {
      var x = v.w[0], y = v.w[1], X = x.charAt(0).toUpperCase() + x.slice(1), A = v.a * v.s, B = v.b * v.s, rs = X + ' : ' + y + ' = ' + v.a + ' : ' + v.b + '.';
      if (v.k === 'one') return { prompt: rs + ' There are ' + A + ' ' + x + '. Find the number of ' + y + '.', frame: '[] ' + y, ans: [String(B)], steps: [st('How many groups of ' + v.a + '?', A + ' ÷ ' + v.a + ' = ' + v.s), st('Multiply the other part by ' + v.s + '.', v.b + ' × ' + v.s + ' = ' + B)], mistake: (A + v.b - v.a === B ? 'Multiply both parts by the same number.' : A + v.b - v.a + ' = added the difference. Multiply both parts instead.') };
      var T = v.a + v.b;
      return { prompt: rs + ' There are ' + T * v.s + ' in all. Find the number of ' + x + '.', frame: '[] ' + x, ans: [String(A)], steps: [st('Find how many parts there are.', v.a + ' + ' + v.b + ' = ' + T + ' parts'), st('Find 1 part.', T * v.s + ' ÷ ' + T + ' = ' + v.s), st('Find ' + v.a + (v.a === 1 ? ' part.' : ' parts.'), v.a + ' × ' + v.s + ' = ' + A)], mistake: B + ' = found the ' + y + '.' };
    }
  });
  function scPick(r, t) { var a = ri(r, t.a[0], t.a[1]), b = ri(r, t.b[0], t.b[1]), s = ri(r, t.s[0], t.s[1]); return a === b || gcd(a, b) !== 1 || s === a || s === b || a * s === b || b * s === a ? null : { a: a, b: b, s: s, w: pick(r, MANY) }; }

  // ---------------------------------------------------------------- ratios and fractions
  type('rp_ratiofrac', 'Ratios and fractions of the whole', ['G5'], { frac: RT, parts: RT, ratio: RT }, {
    pick: { frac: rfPick, parts: rfPick, ratio: rfPick },
    build: function (v) {
      var a = v.c[0], b = v.c[1], T = v.a + v.b, x = v.a + ' : ' + v.b;
      if (v.k === 'parts') return { prompt: a + ' : ' + b + ' = ' + x + '. Find how many parts there are in all.', frame: '[] parts', ans: [String(T)], steps: [st('A ratio counts the parts of each color.', v.a + ' ' + a + ', ' + v.b + ' ' + b), st('Add all the parts.', v.a + ' + ' + v.b + ' = ' + T)], mistake: v.b + ' = counted only the ' + b + ' parts.' };
      if (v.k === 'frac') return { prompt: a + ' : ' + b + ' = ' + x + '. Find the fraction of the whole that is ' + a + '.', frame: 'The fraction that is ' + a + ' = []', ans: [String(v.a), String(T)], join: '/', leak: 'joined', meta: { format: 'fraction', answerText: F(v.a, T) }, steps: [st('Find how many parts there are in all.', v.a + ' + ' + v.b + ' = ' + T), st('Write the ' + a + ' parts over all the parts.', F(v.a, T))], mistake: F(v.a, v.b) + ' = compared ' + a + ' with ' + b + ', not with the whole.' };
      return { prompt: F(v.a, T) + ' of the counters are ' + a + '. The rest are ' + b + '. Write ' + a + ' : ' + b + '.', frame: a + ' : ' + b + ' = [] : []', ans: [String(v.a), String(v.b)], join: ' : ', leak: 'joined', steps: [st('Find the ' + b + ' parts.', T + ' − ' + v.a + ' = ' + v.b), st('Write ' + a + ' first, then ' + b + '.', x)], mistake: v.a + ' : ' + T + ' = compared ' + a + ' with the whole.' };
    }
  });
  function rfPick(r, t) { var v = abPick(r, t); return v && gcd(v.a, v.b) === 1 ? v : null; }

  // ---------------------------------------------------------------- the same ratio
  var SR = [{ a: [1, 1], b: [2, 4], s: [2, 5] }, { a: [2, 3], b: [2, 5], s: [2, 4] }, { a: [4, 6], b: [5, 9], s: [3, 6] }];
  type('rp_ratiopick', 'Which ratio is the same?', ['G5'], { pick: SR, tf: SR, order: RT }, {
    pick: {
      pick: function (r, t) { var v = scPick(r, t); if (!v) return null; var A = v.a * v.s, B = v.b * v.s, n = ri(r, 2, 9), o = order4(r, A + ' : ' + B, [[(v.a + n) + ' : ' + (v.b + n), 'added ' + n + ' to both'], [B + ' : ' + A, 'changed the order'], [A + ' : ' + (B + v.a), 'multiplied only one part']]); return o && (v.a + n) * v.b !== (v.b + n) * v.a ? Object.assign(v, o) : null; },
      tf: function (r, t) {
        var b = scPick(r, t); if (!b) return null;
        var rows = mix(r, 3).map(function (ok) { var s = ri(r, 2, 6), A = b.a * s, B = b.b * s, w = pick(r, [[A + 1, B + 1], [B, A], [b.a + s, b.b + s]]); if (w[0] * b.b === w[1] * b.a) return null; var q = ok ? [A, B] : w; return { s: q[0] + ' : ' + q[1] + ' is the same as ' + b.a + ' : ' + b.b + '.', truth: ok, fact: A + ' : ' + B + ' is the same as ' + b.a + ' : ' + b.b }; });
        return distinct(rows) ? { a: b.a, b: b.b, rows: rows } : null;
      },
      order: function (r, t) {
        var v = abPick(r, t); if (!v) return null; var a = v.c[0], b = v.c[1], x = v.a + ' : ' + v.b, y = v.b + ' : ' + v.a, o = mix(r, 3);
        return { a: v.a, b: v.b, c: v.c, rows: [{ s: a + ' : ' + b + ' = ' + (o[0] ? x : y), truth: o[0], fact: a + ' : ' + b + ' = ' + x }, { s: b + ' : ' + a + ' = ' + (o[1] ? y : x), truth: o[1], fact: b + ' : ' + a + ' = ' + y }, { s: 'There are ' + (o[2] ? v.a + v.b : v.a + v.b + 1) + ' parts in all.', truth: o[2], fact: 'There are ' + (v.a + v.b) + ' parts in all' }] };
      }
    },
    build: function (v) {
      if (v.k === 'pick') return listCard('Which ratio is the same as ' + v.a + ' : ' + v.b + '? Circle it.', v.items, v.right, v.why, [st('Multiply both parts by the same number.', v.a + ' × ' + v.s + ' and ' + v.b + ' × ' + v.s), st('Find that ratio in the list.', v.a + ' : ' + v.b + ' = ' + v.items[v.right])]);
      var o = rowsCard(v.rows, v.k === 'tf' ? 'Multiply both parts by the same number.' : 'Read the order of the colors.');
      if (v.k === 'order') { o.picture = counters([[v.c[0], v.a], [v.c[1], v.b]]); o.prompt = 'Look at the counters. ' + o.prompt; }
      return o;
    }
  });

  // ---------------------------------------------------------------- the cost of more or fewer (unit rate)
  var IT = ['pens', 'books', 'tickets', 'juices', 'pizzas', 'notebooks', 'erasers', 'stickers'], ONE = { boxes: 'box' };
  var RA = [{ k: 'x', a: [1, 1] }, { k: 'x', a: [2, 4] }, { k: 'u', a: [3, 6] }, { k: 'c', a: [3, 6] }];
  function raPick(r, t) {
    var a = ri(r, t.a[0], t.a[1]), b = t.k === 'x' ? a * ri(r, 2, 5) : ri(r, 2, 9), u = t.k === 'c' ? ri(r, 5, 19) * 10 : ri(r, 3, t.k === 'u' ? 15 : 9) * 100;
    if (a === b || (t.k !== 'x' && (b % a === 0 || a % b === 0)) || (t.k === 'c' && (u % 100 === 0 || a * u % 100 === 0 || b * u % 100 === 0))) return null;
    if ([a, b, a * u / 100, u / 100].indexOf(b * u / 100) >= 0) return null;
    return { a: a, b: b, u: u, it: pick(r, IT), up: t.k };
  }
  function n1(n, it) { return n + ' ' + (n === 1 ? it.replace(/s$/, '') : it); }
  type('rp_rate', 'Find the cost of more or fewer', ['G5'], { cost: RA, count: RA.slice(0, 3), pick: RA }, {
    pick: { cost: raPick, count: function (r, t) { var v = raPick(r, t); if (v) v.it = pick(r, ['pencils', 'crayons', 'eggs', 'cookies']); return v; },
      pick: function (r, t) { var v = raPick(r, t); if (!v) return null; var c = v.b * v.u, o = order4(r, 'QR ' + qr(c), [['QR ' + qr(v.a * v.u), 'the cost of ' + n1(v.a, v.it)], ['QR ' + qr(v.u * (v.b + 1)), 'one too many'], ['QR ' + qr(v.a * v.u + (v.b - v.a) * 100), 'added QR ' + (v.b - v.a)]]); return v.b > v.a && o ? Object.assign(v, o) : null; } },
    build: function (v) {
      var c = v.b * v.u, A = v.a * v.u, m = v.k === 'count', q = function (x) { return (m ? '' : 'QR ') + qr(x); }, s;
      if (v.a === 1) s = [st('Start with 1.', '1 ' + (m ? 'box' : v.it.replace(/s$/, '')) + ' = ' + q(A)), st('Multiply by ' + v.b + '.', q(A) + ' × ' + v.b + ' = ' + q(c))];
      else if (v.up === 'x' && v.b % v.a === 0) { var k = v.b / v.a; s = [st('How many times as many?', v.b + ' ÷ ' + v.a + ' = ' + k), st('Multiply by ' + k + ' too.', q(A) + ' × ' + k + ' = ' + q(c))]; }
      else s = [st('Find 1 first.', q(A) + ' ÷ ' + v.a + ' = ' + q(v.u)), st('Multiply by ' + v.b + '.', q(v.u) + ' × ' + v.b + ' = ' + q(c))];
      var bx = function (n) { return n === 1 ? '1 box holds' : n + ' boxes hold'; }, head = m ? bx(v.a) + ' ' + qr(A) + ' ' + v.it + '.' : n1(v.a, v.it) + (v.a === 1 ? ' costs QR ' : ' cost QR ') + qr(A) + '.', ask = m ? ' Find the ' + v.it + ' in ' + v.b + ' boxes.' : ' Find the cost of ' + n1(v.b, v.it) + '.';
      if (v.k === 'pick') return listCard(head + ask + ' Circle it.', v.items, v.right, v.why, s);
      var add = A + (v.b - v.a) * 100;
      return { prompt: head + ask, frame: m ? '[] ' + v.it : 'QR []', ans: [qr(c)], steps: s, mistake: add > 0 && add !== c ? q(add) + ' = added or took away ' + Math.abs(v.b - v.a) + '. Multiply instead.' : 'Find 1 first. Then multiply.' };
    }
  });

  // ---------------------------------------------------------------- add or multiply
  var AM = [{ a: [2, 3], m: [2, 4] }, { a: [4, 6], m: [2, 5] }, { a: [7, 12], m: [3, 6] }];
  function amPick(r, t) { var a = ri(r, t.a[0], t.a[1]), m = ri(r, t.m[0], t.m[1]); var b = a * m, d = b - a; return d === m || d === a || m === a || d + b === b * m ? null : { a: a, m: m, b: b, d: d }; }
  type('rp_addmul', 'Add or multiply', ['G5'], { link: AM, next: AM, tf: AM }, {
    pick: { link: amPick, next: amPick, tf: function (r, t) {
      var o = mix(r, 3), rows = o.map(function (ok, i) { var v = amPick(r, t); if (!v) return null; return i % 2 ? { s: v.b + ' is ' + (ok ? v.d : v.m) + ' more than ' + v.a + '.', truth: ok, fact: v.b + ' is ' + v.d + ' more than ' + v.a } : { s: v.b + ' is ' + (ok ? v.m : v.d) + ' times the size of ' + v.a + '.', truth: ok, fact: v.b + ' is ' + v.m + ' times the size of ' + v.a }; });
      return distinct(rows) ? { rows: rows } : null; } },
    build: function (v) {
      if (v.k === 'tf') return rowsCard(v.rows, 'More than: add. Times the size: multiply.');
      if (v.k === 'link') return { prompt: 'Link ' + v.a + ' and ' + v.b + ' by adding. Then link them by multiplying.', frame: v.b + ' is [] more than ' + v.a + '.\n' + v.b + ' is [] times the size of ' + v.a + '.', ans: [String(v.d), String(v.m)], steps: [st('More than: subtract to find it.', v.b + ' − ' + v.a + ' = ' + v.d), st('Times the size: divide to find it.', v.b + ' ÷ ' + v.a + ' = ' + v.m)], mistake: v.b + ' is ' + v.m + ' times the size, not ' + v.m + ' more.' };
      return { prompt: v.a + ', ' + v.b + ', ... What comes next? Find 2 answers.', frame: 'Add ' + v.d + ': []\nMultiply by ' + v.m + ': []', ans: [String(v.b + v.d), String(v.b * v.m)], steps: [st('Use the adding rule.', v.b + ' + ' + v.d + ' = ' + (v.b + v.d)), st('Use the multiplying rule.', v.b + ' × ' + v.m + ' = ' + v.b * v.m)], mistake: v.a + v.b + ' = added the 2 numbers. Use the same rule again.' };
    }
  });

  // ---------------------------------------------------------------- twice, 3 times as many
  var TW = { 2: 'twice', 3: '3 times', 4: '4 times', 5: '5 times', 6: '6 times' }, TM = [{ a: [2, 5], m: [2, 2] }, { a: [2, 6], m: [3, 5] }, { a: [7, 12], m: [3, 6] }];
  function twPick(r, t) { var a = ri(r, t.a[0], t.a[1]), m = ri(r, t.m[0], t.m[1]); if (a === m || a * m === a + m) return null; var n = shuffle(r, K.NAMES); return { a: a, m: m, x: n[0], y: n[1], it: pick(r, ['stickers', 'marbles', 'cards', 'shells', 'balloons']) }; }
  type('rp_times', 'Twice, 3 times as many', ['G2', 'G3', 'G4'], { find: TM, pic: [{ a: [2, 4], m: [2, 2] }, { a: [2, 3], m: [3, 3] }, { a: [2, 3], m: [4, 5] }], pick: TM, tf: TM }, {
    pick: { find: twPick, pic: function (r, t) { var v = twPick(r, t); if (v) v.c = twoColors(r); return v; }, tf: function (r, t) { var v = twPick(r, t); if (v) v.ok = r() < 0.35; return v; },
      pick: function (r, t) { var v = twPick(r, t); if (!v) return null; var o = order4(r, fmt(v.a * v.m), [[v.a + v.m, 'added ' + v.m], [v.a * v.m + v.a, 'one group too many'], ['' + v.m + v.a, 'wrote the 2 numbers side by side']]); return o && Object.assign(v, o); } },
    build: function (v) {
      var n = v.a * v.m, tw = TW[v.m], s = [st('Draw ' + v.m + ' equal groups of ' + v.a + '.', Array(v.m + 1).join(v.a + ' + ').replace(/ \+ $/, '')), st('Multiply.', v.m + ' × ' + v.a + ' = ' + n)];
      if (v.k === 'find') return { story: v.x + ' has ' + v.a + ' ' + v.it + '. ' + v.y + ' has ' + tw + ' as many.', prompt: 'Find how many ' + v.it + ' ' + v.y + ' has.', frame: '[] ' + v.it, ans: [String(n)], steps: s, mistake: v.a + v.m + ' = added ' + v.m + '. ' + tw.charAt(0).toUpperCase() + tw.slice(1) + ' as many means multiply.' };
      if (v.k === 'pic') return { prompt: 'Complete the sentence.', frame: 'There are [] times as many ' + v.c[1] + ' as ' + v.c[0] + '.', picture: counters([[v.c[0], v.a], [v.c[1], n]]), ans: [String(v.m)], steps: [st('Count each color.', v.a + ' ' + v.c[0] + ' and ' + n + ' ' + v.c[1]), st('How many groups of ' + v.a + '?', n + ' ÷ ' + v.a + ' = ' + v.m)], mistake: n - v.a + ' = counted how many more, not how many times.' };
      if (v.k === 'pick') return listCard('Which number is ' + tw + ' as many as ' + v.a + '? Circle it.', v.items, v.right, v.why, s);
      var w = v.a + v.m, sh = v.ok ? n : w;
      return { story: 'Tiny says: “' + tw.charAt(0).toUpperCase() + tw.slice(1) + ' as many as ' + v.a + ' is ' + sh + '.”', prompt: 'Is Tiny right? Circle Yes or No. Then complete.', frame: v.m + ' × ' + v.a + ' = []', ans: [String(n)],
        choices: { style: 'circle', boxes: true, items: ['Yes', 'No'], right: v.ok ? 0 : 1, why: ['it is ' + n + ', not ' + sh, 'it is ' + n + ', so the claim is right'] }, steps: s.concat([st('Compare with what Tiny says.', (v.ok ? 'Yes' : 'No') + ': ' + n)]), mistake: '' };
    }
  });

  if (typeof module !== 'undefined' && module.exports) module.exports = { strand: 'ratio' };
})(typeof window !== 'undefined' ? window : this);
