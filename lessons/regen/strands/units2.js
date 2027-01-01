/* Measurement, round 2: units, changing units, adding and subtracting amounts, and stories.
 *
 *   ms_best    the best unit, or the best estimate, for a real thing (length, mass, capacity, time)
 *   ms_claim   "5 m = 50 cm." True or False, one claim or three, with the right number to write
 *   ms_circle  circle the longer (heavier, greater) amount; the longest of 3 or 4
 *   ms_ord     put 3 amounts in order
 *   ms_sum     add and subtract amounts: one unit, two units (3 L 500 mL), from 1 whole, mixed units (40 mm + 5 cm)
 *   ms_story   the lesson's own story with new numbers (params.q, params.v, params.e: how the answer is worked out)
 *   ms_rate    metric and customary: 1 inch is about 2.5 cm, 1 kg about 2.2 lb, 1 mile about 1.6 km, 5 miles about 8 km
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? require('../regen.js') : null);
  var ms = (root && root.RegenMs) || (typeof require !== 'undefined' ? require('./ms_kit.js') : null);
  if (!Regen || !ms) throw new Error('units2.js: load regen.js and ms_kit.js first');
  var ri = ms.ri, pick = ms.pick, fmt = ms.fmt, st = ms.st, MINUS = ms.MINUS;

  // ------------------------------------------------------------ units: one, many, size inside its family
  var U = { mm: ['mm', 'mm', 1], cm: ['cm', 'cm', 10], m: ['m', 'm', 1000], km: ['km', 'km', 1e6], g: ['g', 'g', 1], kg: ['kg', 'kg', 1000], mL: ['mL', 'mL', 1], L: ['L', 'L', 1000],
    s: ['second', 'seconds', 1], min: ['minute', 'minutes', 60], h: ['hour', 'hours', 3600], day: ['day', 'days', 86400], week: ['week', 'weeks', 604800], month: ['month', 'months', 1], year: ['year', 'years', 12],
    inch: ['inch', 'inches', 1], ft: ['foot', 'feet', 12], yd: ['yard', 'yards', 36], oz: ['ounce', 'ounces', 1], lb: ['pound', 'pounds', 16], cup: ['cup', 'cups', 1], pt: ['pint', 'pints', 2], qt: ['quart', 'quarts', 4], gal: ['gallon', 'gallons', 16], dh: ['dh', 'dh', 1], QR: ['QR', 'QR', 100] };
  function am(n, u) { return u === 'QR' ? 'QR ' + fmt(n) : fmt(n) + ' ' + (n === 1 ? U[u][0] : U[u][1]); }
  function fac(a, b) { return U[a][2] / U[b][2]; }
  ms.am = am; ms.U = U; ms.fac = fac;

  // ================================================================ 1. the best unit, the best estimate
  // [thing, amount, unit]; the wrong estimates keep the number or the unit, so the child thinks about the size
  var THINGS = {
    len: [['a pencil', 15, 'cm'], ['an ant', 5, 'mm'], ['a door', 2, 'm'], ['a crayon', 8, 'cm'], ['a bus', 12, 'm'], ['an eraser', 4, 'cm'], ['a football field', 100, 'm'], ['a spoon', 15, 'cm'], ['a grain of rice', 6, 'mm'], ['a classroom', 8, 'm'], ['a book', 25, 'cm'], ['a ladybug', 7, 'mm'], ['a car', 4, 'm'], ['a school hall', 20, 'm']],
    far: [['a long road', 50, 'km'], ['a trip from Doha to Al Khor', 50, 'km'], ['a desert road', 80, 'km']],
    mass: [['a paper clip', 1, 'g'], ['a melon', 2, 'kg'], ['an apple', 150, 'g'], ['a bag of rice', 5, 'kg'], ['a pencil', 5, 'g'], ['a chair', 4, 'kg'], ['an egg', 60, 'g'], ['a child', 30, 'kg'], ['a cookie', 20, 'g'], ['a dog', 15, 'kg'], ['a banana', 120, 'g'], ['a full school bag', 4, 'kg']],
    cap: [['a spoon', 5, 'mL'], ['a bucket', 10, 'L'], ['a cup', 250, 'mL'], ['a bath', 150, 'L'], ['a can of juice', 330, 'mL'], ['a fish tank', 40, 'L'], ['a glass', 200, 'mL'], ['a big water bottle', 5, 'L'], ['a baby bottle', 200, 'mL'], ['a sink', 15, 'L']],
    clen: [['a pencil', 7, 'inch'], ['a door', 7, 'ft'], ['a crayon', 4, 'inch'], ['a bed', 6, 'ft'], ['a teacher’s desk', 4, 'ft'], ['a spoon', 6, 'inch'], ['a teacher', 5, 'ft'], ['a key', 2, 'inch'], ['a rug', 6, 'ft'], ['an eraser', 2, 'inch']],
    cmass: [['an apple', 5, 'oz'], ['a laptop', 4, 'lb'], ['an egg', 2, 'oz'], ['a cat', 9, 'lb'], ['a cookie', 1, 'oz'], ['a melon', 5, 'lb'], ['a child', 60, 'lb'], ['a banana', 4, 'oz']],
    time: [['clap 5 times', 3, 's'], ['write your name', 10, 's'], ['eat lunch', 30, 'min'], ['have a shower', 5, 'min'], ['brush your teeth', 2, 'min'], ['sleep at night', 9, 'h'], ['have a school day', 6, 'h'], ['tie your shoes', 20, 's'], ['draw a picture', 15, 'min'], ['do 5 star jumps', 10, 's'], ['cook dinner', 45, 'min'], ['fly from Doha to London', 7, 'h']]
  };
  var UNITS = { len: ['mm', 'cm', 'm', 'km'], mass: ['g', 'kg'], cap: ['mL', 'L'], clen: ['inch', 'ft'], cmass: ['oz', 'lb'], time: ['s', 'min', 'h'] };
  var WORD = { len: 'length', mass: 'mass', cap: 'capacity', clen: 'length', cmass: 'mass' };
  ms.fam('ms_best', {
    label: 'The best unit and the best estimate', grades: ['G1', 'G2', 'G3', 'G4', 'G5'],
    tiers: [{ n: 2 }, { n: 3 }, { n: 4 }],
    make: function (r, t, P) {
      var k = P.fact || 'len', b = THINGS[k], x = pick(r, b), th = x[0], n = x[1], u = x[2], us = UNITS[k], c = { ans: [] }, w = WORD[k], tall = /door|teacher$/.test(th) && w === 'length' ? 'height' : w;
      if (P.ask === 'unit') {
        // the units of the other kinds fill the row when a kind has only 2
        var pool = us.filter(function (y) { return y !== u; }).concat({ len: [], mass: ['mL', 'cm'], cap: ['kg', 'cm'], clen: ['lb', 'cup'], cmass: ['ft', 'cup'], time: ['day'] }[k]);
        if (k === 'len' && t.n === 2) pool = pool.filter(function (y) { return Math.abs(us.indexOf(y) - us.indexOf(u)) >= 1; });
        var wrong = pool.slice(0, t.n - 1).map(function (y) { return [U[y][1], us.indexOf(y) < 0 ? 'it measures something else' : U[y][2] > U[u][2] ? 'too big for this' : 'too small for this']; });
        if (k === 'len' && u === 'm' && t.n === 2) wrong = [[pick(r, ['mm', 'cm']), 'too small for this']];
        c.prompt = k === 'time' ? 'It takes about ' + n + ' ___ to ' + th + '. Circle the unit.' : 'Circle the best unit for the ' + tall + ' of ' + th + '.';
        c.choices = ms.choices(r, U[u][1], wrong, t.n, 'circle');
        c.steps = [st(k === 'time' ? 'Think about how long it takes.' : 'Think about the real thing.', k === 'time' ? th : th.replace(/^an? /, ''), 'Picture it. Is it big or small?'), st('Choose the unit that fits.', am(n, u) + ': ' + U[u][1], 'It is about ' + am(n, u) + '.')];
      } else {
        // wrong estimates: the same number with another unit, or the same unit 10 or 100 times too big or too small
        var o = us.filter(function (y) { return y !== u; }), w2 = [], big = [], id = us.indexOf(u);
        o.forEach(function (y) { var f = U[y][2] / U[u][2]; if (k === 'time' ? true : f >= 10 || f <= 0.1 || U[u][2] !== 1000 || y !== 'km') w2.push([am(n, y), f > 1 ? 'much too big' : 'much too small', Math.abs(us.indexOf(y) - id)]); });
        if (n % 10 === 0) big.push([am(n / 10, u), 'too small']); big.push([am(n * 10, u), 'too big']); if (n * 100 <= 10000) big.push([am(n * 100, u), 'much too big']);
        if (k === 'time') big = [[am(n * 10, u), 'too long']];
        var all = ms.shuffle(r, w2).concat(big).slice(0, 5); if (all.length < t.n - 1) return null;
        c.prompt = k === 'time' ? 'About how long does it take to ' + th + '? Circle.' : 'Circle the best estimate for the ' + tall + ' of ' + th + '.';
        c.choices = ms.choices(r, am(n, u), all, t.n, 'circle'); if (c.choices.items.length < t.n) return null;
        c.steps = [st('Think about the real thing.', k === 'time' ? th : th.replace(/^an? /, ''), 'Picture it. Compare it with things you know.'), st('Choose the size that fits.', am(n, u), 'The others are too big or too small.')];
      }
      return c;
    }
  });

  // ================================================================ 2. True or False: "5 m = 50 cm"
  // params.pairs [[big unit, small unit], ...]; ask one | rows | mixed (1 m 5 cm = 150 cm); box: write the right number
  function wrongOf(r, n, f) { var a = n * f, w = [n * f * 10, a % 10 === 0 ? a / 10 : null, f === 1000 ? n * 100 : null, f === 60 ? n * 100 : null, f === 24 ? n * 12 : null, f === 7 ? n * 5 : null, f === 12 ? n * 10 : null, f <= 16 ? n + f : null, n * f + f].filter(function (x) { return x && x !== a && x !== n; }); if (f === 60 || f === 24 || f === 12 || f === 7 || f === 16 || f <= 4) w = w.filter(function (x) { return x !== n * f * 10 && x !== a / 10; }); return pick(r, w); }
  ms.fam('ms_claim', {
    label: 'True or False: changing units', grades: ['G1', 'G2', 'G3', 'G4', 'G5'],
    tiers: [{ lo: 1, hi: 2 }, { lo: 3, hi: 5 }, { lo: 6, hi: 9 }, { lo: 10, hi: 15 }],
    make: function (r, t, P) {
      var prs = P.pairs || [['m', 'cm']], c = { ans: [] };
      if (P.ask === 'sums') return sums(r, t, prs);
      var one = function (pr, n) {
        var f = fac(pr[0], pr[1]), ok = r() < 0.45, v = ok ? n * f : wrongOf(r, n, f), L = am(n, pr[0]), R = am(v, pr[1]);
        return { n: n, f: f, ok: ok, v: v, a: pr[0], b: pr[1], text: r() < 0.7 || P.ask === 'one' ? L + ' = ' + R : R + ' = ' + L };
      };
      if (P.ask === 'rows') {
        var ns = [ri(r, t.lo, t.hi), ri(r, t.lo, t.hi), ri(r, t.lo, t.hi)], pp = [prs[0], prs[1 % prs.length], prs[2 % prs.length]], q = pp.map(function (p, i) { return one(p, ns[i]); });
        if (q[0].text === q[1].text || q[1].text === q[2].text || q[0].text === q[2].text) return null;
        var k = q.filter(function (x) { return x.ok; }).length; if (k === 0 || k === 3) return null;
        c.prompt = 'Circle True or False for each one.';
        c.choices = { style: 'rows', items: ['True', 'False'], rows: q.map(function (x) { return { text: x.text, right: x.ok ? 0 : 1, why: x.ok ? '' : am(x.n, x.a) + ' = ' + am(x.n * x.f, x.b) }; }) };
        c.steps = q.map(function (x, i) { return st('Line ' + (i + 1) + ': change the bigger unit.', am(x.n, x.a) + ' = ' + am(x.n * x.f, x.b) + ': ' + (x.ok ? 'True' : 'False'), '1 ' + U[x.a][0] + ' = ' + am(x.f, x.b) + '.'); });
        c.mistake = 'Used the wrong number for 1 ' + U[q[0].a][0] + '.';
        return c;
      }
      var pr = pick(r, prs), n = ri(r, t.lo, t.hi), x, f = fac(pr[0], pr[1]);
      if (P.ask === 'mixed') {   // 1 m 5 cm = 150 cm
        var s = ri(r, 1, Math.min(f - 1, 99)), ok = r() < 0.45, a = n * f + s, w = f === 10 ? n + s : s < 10 && f === 100 ? n * f + s * 10 : f === 100 && s % 10 === 0 ? n * f + s / 10 : n * 10 + s; if (w === a) return null;
        c.prompt = 'Tiny says: “' + am(n, pr[0]) + ' ' + am(s, pr[1]) + ' = ' + am(ok ? a : w, pr[1]) + '.” Circle True or False.';
        c.choices = { items: ['True', 'False'], right: ok ? 0 : 1, why: ok ? ['', am(n, pr[0]) + ' = ' + am(n * f, pr[1])] : [f === 10 ? 'added without changing the unit' : 'wrote the digits side by side', ''], style: 'circle' };
        c.steps = [st('Change the bigger unit.', am(n, pr[0]) + ' = ' + am(n * f, pr[1]), '1 ' + U[pr[0]][0] + ' = ' + am(f, pr[1]) + '.'), st('Add the rest.', fmt(n * f) + ' + ' + s + ' = ' + fmt(a) + ': ' + (ok ? 'True' : 'False'), 'It is ' + am(a, pr[1]) + '.')];
        return c;
      }
      x = one(pr, n);
      c.prompt = 'Tiny says: “' + x.text + '.” Circle True or False.';
      c.choices = { items: ['True', 'False'], right: x.ok ? 0 : 1, why: x.ok ? ['', '1 ' + U[pr[0]][0] + ' = ' + am(f, pr[1])] : ['used the wrong number for 1 ' + U[pr[0]][0], ''], style: 'circle' };
      if (P.box) { c.choices.boxes = true; c.frame = (pr[0] === 'QR' ? 'QR ' + n : am(n, pr[0])) + ' = [] ' + U[pr[1]][1]; c.ans = [fmt(n * f)]; c.leak = 'joined'; }
      c.steps = [st('Start with 1 ' + U[pr[0]][0] + '.', '1 ' + U[pr[0]][0] + ' = ' + am(f, pr[1]), 'Learn this fact.'), st('Multiply by ' + n + '.', n + ' × ' + fmt(f) + ' = ' + fmt(n * f) + ': ' + (x.ok ? 'True' : 'False'), am(n, pr[0]) + ' = ' + am(n * f, pr[1]) + '.')];
      return c;
    }
  });

  // 20 mm + 10 cm = 30 cm: True or False (the wrong ones add the numbers and forget the units)
  function sums(r, t, prs) {
    var rows = [], k, i; for (i = 0; i < 2; i++) {
      var p = prs[i % prs.length], f = fac(p[0], p[1]), n = ri(r, [2, 4, 6, 10][t.k], [3, 5, 9, 15][t.k]), a = ri(r, 1, n - 1), add = r() < 0.5, big = f >= 1000 ? pick(r, [100, 200, 500]) : f === 100 ? 10 * ri(r, 1, 9) : 0, ok = r() < 0.5, v;
      if (f === 10) { v = add ? n + a : n - a; if (v === a) return null; var w = add ? a * 10 + n : Math.abs(a * 10 - n); if (w === v || w === 0) return null; rows.push({ text: (add ? am(a * 10, p[1]) + ' + ' + am(n, p[0]) : am(n, p[0]) + ' ' + MINUS + ' ' + am(a * 10, p[1])) + ' = ' + am(ok ? v : w, p[0]), ok: ok, line: am(a * 10, p[1]) + ' = ' + am(a, p[0]), fix: am(v, p[0]) }); }
      else { v = add ? n * f + big : n * f - big; var w2 = add ? n + big : Math.max(big - n, 1); rows.push({ text: am(n, p[0]) + ' ' + (add ? '+' : MINUS) + ' ' + am(big, p[1]) + ' = ' + am(ok ? v : w2, p[1]), ok: ok, line: am(n, p[0]) + ' = ' + am(n * f, p[1]), fix: am(v, p[1]) }); }
    }
    if (rows[0].ok === rows[1].ok || rows[0].text === rows[1].text) return null;
    return { prompt: 'Circle True or False for each one.', ans: [], choices: { style: 'rows', items: ['True', 'False'], rows: rows.map(function (x) { return { text: x.text, right: x.ok ? 0 : 1, why: x.ok ? '' : 'the answer is ' + x.fix }; }) },
      steps: rows.map(function (x, i) { return st('Line ' + (i + 1) + ': use the same unit.', x.line + ': ' + (x.ok ? 'True' : 'False'), 'The answer is ' + x.fix + '.'); }), mistake: 'Used the numbers and forgot the units.' };
  }

  // ================================================================ 3. circle the longer (heavier, greater) amount
  // params.pair [big, small] or one unit in params.u (3 or 4 amounts); say longer | heavier | greater | lighter ...; of: length, mass
  var LESS = { shorter: 1, lighter: 1, smaller: 1, shortest: 1, lightest: 1, smallest: 1, coldest: 1 };
  ms.fam('ms_circle', {
    label: 'Circle the greater amount', grades: ['G1', 'G2', 'G3', 'G4', 'G5'],
    tiers: function (P) { return P.u ? [{ lo: 2, hi: 10 }, { lo: 11, hi: 49 }, { lo: 50, hi: 99 }, { lo: 100, hi: 900 }] : [{ lo: 1, hi: 2 }, { lo: 3, hi: 5 }, { lo: 6, hi: 9 }, { lo: 10, hi: 15 }]; },
    make: function (r, t, P) {
      var say = P.say || 'longer', of = P.of || 'length', less = !!LESS[say], c = { ans: [] };
      if (P.u) {
        var n = P.n || 3, v = [ri(r, t.lo, t.hi)], g = 0; while (v.length < n && g++ < 60) { var y = ri(r, Math.max(1, t.lo), t.hi); if (r() < 0.4 && v[0] > 11 && v[0] < 100) y = v[0] % 10 * 10 + Math.floor(v[0] / 10); if (y >= t.lo && y <= t.hi && v.indexOf(y) < 0) v.push(y); }
        if (v.length < n) return null; v = ms.shuffle(r, v);
        var b = less ? Math.min.apply(0, v) : Math.max.apply(0, v), ix = v.indexOf(b);
        c.prompt = P.q || 'Circle the ' + say + ' ' + of + '.'; c.choices = { items: v.map(function (x) { return am2(x, P.u); }), right: ix, why: v.map(function (x) { return x === b ? '' : 'there is a ' + (less ? 'smaller' : 'greater') + ' number'; }), style: 'circle' };
        c.steps = [st('The unit is the same. Compare the numbers.', v.join(', '), 'Look at the tens first.'), st('Find the ' + (less ? 'smallest' : 'greatest') + ' number.', am2(b, P.u), 'It is the ' + say + '.')]; return c;
      }
      var p = pick(r, P.pairs || [P.pair || ['m', 'cm']]), f = fac(p[0], p[1]), a = ri(r, t.lo, t.hi), sm = f >= 60 ? pick(r, [a * f + (r() < 0.5 ? -1 : 1) * pick(r, f === 1000 ? [100, 200, 500] : f === 100 ? [10, 20, 40, 50] : [10, 15, 20, 30]), f >= 100 ? a * f / 10 : a * f + 10]) : a * f + (r() < 0.5 ? -1 : 1) * ri(r, 1, Math.max(1, Math.min(f, 9) - 1));
      if (sm <= a || sm === a * f || sm < 1) return null;
      var A = am(a, p[0]), B = am(sm, p[1]), aBig = a * f > sm, win = aBig !== less ? A : B, sw = r() < 0.5, it = sw ? [B, A] : [A, B], rt = it.indexOf(win);
      c.prompt = P.q || 'Circle the ' + say + ' ' + of + '.';
      c.choices = { items: it, right: rt, why: it.map(function (x, i) { return i === rt ? '' : 'compared only the numbers, not the units'; }), style: 'circle' };
      if (P.box) { c.choices.boxes = true; c.frame = (p[0] === 'QR' ? 'QR ' + a : A) + ' = [] ' + U[p[1]][1]; c.ans = [fmt(a * f)]; c.leak = 'joined'; }
      c.steps = [st('Use the same unit.', A + ' = ' + am(a * f, p[1]), '1 ' + U[p[0]][0] + ' = ' + am(f, p[1]) + '.'), st('Compare.', am(a * f, p[1]) + (aBig ? ' > ' : ' < ') + B + ': ' + win, win + ' is ' + say + '.')];
      if (P.box) c.steps = [c.steps[0], st('Compare.', win + ': ' + fmt(a * f) + (aBig ? ' > ' : ' < ') + fmt(sm), win + ' is ' + say + '.')];
      return c;
    }
  });
  function am2(n, u) { return u === 'C' ? n + ' °C' : am(n, u); }

  // ================================================================ 4. order 3 amounts
  // params.u: one unit (boxes); params.pair: two units (lettered orders)
  ms.fam('ms_ord', {
    label: 'Order amounts', grades: ['G1', 'G2', 'G3', 'G4'],
    tiers: function (P) { return P.u ? [{ lo: 2, hi: 9 }, { lo: 10, hi: 49 }, { lo: 50, hi: 99 }, { lo: 100, hi: 999 }] : [{ lo: 1, hi: 2 }, { lo: 3, hi: 5 }, { lo: 6, hi: 9 }, { lo: 10, hi: 15 }]; },
    make: function (r, t, P) {
      var down = !!P.down, first = P.first || (down ? 'longest' : 'shortest'), c = { ans: [] }, v = [], g = 0;
      c.prompt = P.q || 'Order from ' + first + '. Start with the ' + first + '.'; if (!P.q) c.prompt = 'Order the lengths. Start with the ' + first + '.';
      if (P.u) {
        while (v.length < 3 && g++ < 60) { var y = ri(r, t.lo, t.hi); if (v.indexOf(y) < 0) v.push(y); }
        if (v.length < 3) return null; var s = v.slice().sort(function (a, b) { return down ? b - a : a - b; }); if (String(s) === String(v)) return null;
        var un = U[P.u][1]; c.story = v.map(function (x) { return am(x, P.u); }).join(' · '); c.frame = '[] ' + un + ', [] ' + un + ', [] ' + un; c.ans = s; c.leak = 'joined';
        c.meta = { answerText: s.map(function (x) { return am(x, P.u); }).join(', ') };
        c.steps = [st('The unit is the same. Compare the numbers.', v.join(', '), 'Look at the tens first.'), st('Find the ' + first + '.', am(s[0], P.u), 'Write it first.'), st('Order the last 2.', s.join(', '), 'Check the order again.')];
        c.mistake = s.slice().reverse().join(', ') + ' = started at the wrong end.'; return c;
      }
      var p = P.pair || ['m', 'cm'], f = fac(p[0], p[1]), a = ri(r, t.lo, t.hi), step = Math.max(1, Math.round(f / 10)), b = a * f - step * ri(r, 1, 4), d = a * f + step * ri(r, 1, 6); if (r() < 0.4 && a > 1) b = Math.max(2, Math.round(a * f / 10)); if (b < 1 || b === a) return null;
      var it = [[b, am(b, p[1])], [a * f, am(a, p[0])], [d, am(d, p[1])]], ord = down ? it.slice().reverse() : it, nm = function (o) { return o.map(function (x) { return x[1]; }).join(', '); };
      c.story = nm(ms.shuffle(r, it)).replace(/, /g, ' · ');
      c.choices = ms.choices(r, nm(ord), [[nm([it[1], it[0], it[2]].slice(0, 3)), 'looked at the numbers, not the units'], [nm(ord.slice().reverse()), 'started at the wrong end'], [nm([it[0], it[2], it[1]]), 'mixed up 2 amounts']], 3);
      c.steps = [st('Use the same unit.', am(a, p[0]) + ' = ' + am(a * f, p[1]), '1 ' + U[p[0]][0] + ' = ' + am(f, p[1]) + '.'), st('Order the amounts.', nm(ord), 'Start with the ' + first + '.')]; c.mistake = 'Looked at the numbers, not the units.'; return c;
    }
  });

  // ================================================================ 5. add and subtract amounts
  // kind one (params.u) | two (params.pair: 3 L 500 mL + 2 L 400 mL) | whole (1 L take away mL) | mix (40 mm + 5 cm); op + or −; col: in columns
  ms.fam('ms_sum', {
    label: 'Add and subtract amounts', grades: ['G2', 'G3', 'G4'],
    tiers: function (P) {
      var k = P.kind || 'one';
      if (k === 'one' && P.small) return [{ lo: 3, hi: 5 }, { lo: 6, hi: 9 }, P.ten ? { lo: 10, hi: 15 } : { lo: 11, hi: 19 }];
      if (k === 'one') return P.round ? [{ lo: 2, hi: 4 }, { lo: 5, hi: 7 }, { lo: 8, hi: 9 }] : [{ lo: 5, hi: 19 }, { lo: 20, hi: 59 }, { lo: 60, hi: 99 }, { lo: 100, hi: 480 }];
      if (k === 'whole') return [{ g: 100 }, { g: 50 }, { g: 10 }];
      return [{ lo: 2, hi: 3 }, { lo: 4, hi: 6 }, { lo: 7, hi: 9 }];
    },
    make: function (r, t, P) {
      var op = P.op || '+', add = op === '+', k = P.kind || 'one', c = { ans: [] }, u = P.u || 'cm', a, b, s;
      var word = add ? 'Add.' : 'Subtract.';
      if (k === 'one') {
        a = ri(r, t.lo, t.hi); b = ri(r, Math.max(2, Math.floor(t.lo / 3)), add ? t.hi : a - 1); if (P.round) { a *= 100; b *= 100; if (P.round === 50) { a += pick(r, [0, 50]); b += pick(r, [0, 50]); } }
        if (P.ten) { a *= 10; b *= 10; }
        if (add && b > a) { s = a; a = b; b = s; if (a > t.hi * (P.round ? 151 : P.ten ? 10 : 1)) return null; } if (!add && b >= a) return null; if (P.col && t.lo >= 20 && (add ? a % 10 + b % 10 < 10 : a % 10 >= b % 10)) return null;
        s = add ? a + b : a - b; if (a === b || s === a || s === b) return null;
        c.prompt = P.q || word; c.frame = am(a, u) + ' ' + op + ' ' + am(b, u) + ' = [] ' + U[u][1]; c.ans = [fmt(s)]; if (u === 'QR') c.frame = c.frame.replace('= [] QR', '= QR []');
        if (P.q && /\{/.test(P.q)) c.prompt = ms.say(P.q, { a: add ? a : b, b: add ? b : a });
        if (P.q && /\{/.test(P.q)) c.frame = '[] ' + U[u][1];
        var h = function (x) { return a > 99 || b > 99 ? 100 : 10; }(), o1 = a % 10, o2 = b % 10;
        c.steps = [st('The unit is the same.', U[u][1] + ' and ' + U[u][1], 'So ' + (add ? 'add' : 'subtract') + ' the numbers.'), st('Start with the ones.', add ? o1 + ' + ' + o2 + ' = ' + (o1 + o2) : o1 >= o2 ? o1 + ' ' + MINUS + ' ' + o2 + ' = ' + (o1 - o2) : (o1 + 10) + ' ' + MINUS + ' ' + o2 + ' = ' + (o1 + 10 - o2), add ? (o1 + o2 > 9 ? 'Regroup 10 ones as 1 ten.' : 'Then add the tens.') : o1 < o2 ? 'Regroup 1 ten as 10 ones.' : 'Then subtract the tens.'), st('Finish the calculation.', fmt(a) + ' ' + op + ' ' + fmt(b) + ' = ' + fmt(s), 'The answer is ' + am(s, u) + '.')];
        if (a % 10 === 0 && b % 10 === 0 || a < 10 && b < 10) c.steps.splice(1, 1);
        c.mistake = add ? (a - b) + ' = subtracted, not added.' : (a + b) + ' = added, not subtracted.'; return c;
      }
      if (k === 'whole') {
        var W = P.w || 1000, p0 = P.pair || ['L', 'mL']; b = t.g * ri(r, 1, W / t.g - 1); if (t.g < 100 && b % (t.g === 50 ? 100 : 50) === 0) return null; if (W === 100) { b = t.g / 10 * ri(r, 1, 1000 / t.g - 1); if (t.g === 50 && b % 10 === 0 || t.g === 10 && b % 5 === 0) return null; if (t.g === 100) b = 10 * ri(r, 1, 9); }
        s = W - b; if (s === b) return null;
        c.prompt = P.q ? ms.say(P.q, { b: b }) : 'Find 1 ' + p0[0] + ' ' + MINUS + ' ' + am(b, p0[1]) + '.'; c.frame = P.fr === 'one' ? '[] ' + U[p0[1]][1] : fmt(W) + ' ' + p0[1] + ' ' + MINUS + ' ' + am(b, p0[1]) + ' = [] ' + U[p0[1]][1]; c.ans = [fmt(s)];
        if (P.fr === 'abc') { c.frame = ''; c.ans = []; c.choices = ms.choices(r, am(s, p0[1]), [[am(s + W / 10, p0[1]), 'subtracted ' + W / 10 + ' too little'], [am(W + b, p0[1]), 'added, not subtracted']], 3); }
        c.steps = [st('Change 1 ' + p0[0] + '.', '1 ' + p0[0] + ' = ' + am(W, p0[1]), 'Use the same unit.'), st('Subtract.', fmt(W) + ' ' + MINUS + ' ' + b + ' = ' + (P.fr === 'abc' ? am(s, p0[1]) : fmt(s)), am(s, p0[1]) + ' is left.')]; c.mistake = am(W + b, p0[1]) + ' = added, not subtracted.'; return c;
      }
      if (k === 'two') {
        var p = P.pair || ['L', 'mL'], f = fac(p[0], p[1]), g = f === 1000 ? 100 : f === 100 ? 10 : 5, A, B, a1, b1; A = ri(r, t.lo, t.hi); B = ri(r, 1, add ? A : A - 1); a1 = g * ri(r, 1, f / g - 1); b1 = g * ri(r, 1, f / g - 1);
        if (add ? a1 + b1 >= f : a1 <= b1) return null; var S = add ? A + B : A - B, s1 = add ? a1 + b1 : a1 - b1;
        var X = am(A, p[0]) + ' ' + am(a1, p[1]), Y = am(B, p[0]) + ' ' + am(b1, p[1]);
        if (P.q) c.prompt = ms.say(P.q, { A: A, a: a1, B: B, b: b1 }); else c.prompt = add ? 'Add ' + X + ' and ' + Y + '.' : 'Subtract ' + Y + ' from ' + X + '.';
        c.frame = P.fr === 'steps' ? a1 + ' ' + p[1] + ' ' + op + ' ' + b1 + ' ' + p[1] + ' = [] ' + p[1] + '\n' + A + ' ' + p[0] + ' ' + op + ' ' + B + ' ' + p[0] + ' = [] ' + p[0] : P.fr === 'line' ? X + ' ' + op + ' ' + Y + ' = [] ' + p[0] + ' [] ' + p[1] : '[] ' + p[0] + ' [] ' + p[1];
        if (P.fr === 'line' && !P.q) c.prompt = 'Complete.';
        c.ans = P.fr === 'steps' ? [s1, S] : [S, s1]; c.leak = 'joined'; c.meta = { answerText: am(S, p[0]) + ' ' + am(s1, p[1]) };
        c.steps = [st((add ? 'Add' : 'Subtract') + ' the smaller unit first.', a1 + ' ' + op + ' ' + b1 + ' = ' + s1 + ' ' + p[1], 'Keep ' + p[1] + ' with ' + p[1] + '.'), st((add ? 'Add' : 'Subtract') + ' the bigger unit.', A + ' ' + op + ' ' + B + ' = ' + S + ' ' + p[0], 'Keep ' + p[0] + ' with ' + p[0] + '.'), st('Put them together.', am(S, p[0]) + ' ' + am(s1, p[1]), 'The answer has 2 units.')]; c.mistake = 'Mixed up ' + p[0] + ' and ' + p[1] + '.';
        if (P.fr === 'abc') { c.frame = ''; c.ans = []; c.meta = null; c.leak = null; c.choices = ms.choices(r, am(S, p[0]) + ' ' + am(s1, p[1]), [[am(add ? S - 1 : S + 1, p[0]) + ' ' + am(s1, p[1]), 'counted the ' + p[0] + ' wrongly'], [am(add ? Math.abs(A - B) || 1 : A + B, p[0]) + ' ' + am(add ? Math.abs(a1 - b1) || g : s1, p[1]), 'used the wrong operation']], 3); }
        return c;
      }
      // mix: change the smaller unit first
      var m = P.pair || ['cm', 'mm'], fm = fac(m[0], m[1]), n = ri(r, 1, t.hi), big = add ? ri(r, t.lo, t.hi) : ri(r, t.lo, t.hi) + 0; if (n === big || (!add && n >= big)) return null; s = add ? n + big : big - n; if (s === n || s === big) return null;
      var small = am(n * fm, m[1]), L = am(big, m[0]); c.prompt = P.q || (add ? 'Find the total. Convert first.' : 'Subtract. Convert first.');
      c.frame = (P.fr === 'one' ? '' : small + ' = [] ' + m[0] + '\n') + (add ? small + ' + ' + L : L + ' ' + MINUS + ' ' + small) + ' = [] ' + m[0]; c.ans = P.fr === 'one' ? [s] : [n, s]; if (c.ans.length > 1) c.leak = 'joined';
      c.steps = [st('Change ' + m[1] + ' to ' + m[0] + '.', small + ' = ' + am(n, m[0]), am(fm, m[1]) + ' = 1 ' + m[0] + '.'), st(add ? 'Add.' : 'Subtract.', add ? n + ' + ' + big + ' = ' + s : big + ' ' + MINUS + ' ' + n + ' = ' + s, 'Now both are in ' + m[0] + '.')]; c.mistake = (add ? n * fm + big : Math.abs(n * fm - big)) + ' = did not change the unit first.'; return c;
    }
  });

  // ================================================================ 6. the lesson's story with new numbers
  // params: q (the story, {a} {b} {n}), v (the lesson's numbers), e (how the answer is worked out), u (its unit), f (the frame), bar (a bar model)
  var EXP = {
    'a+b': function (v) { return [v.a + v.b, [['Add.', v.a + ' + ' + v.b]]]; }, 'a-b': function (v) { return [v.a - v.b, [['Subtract.', v.a + ' ' + MINUS + ' ' + v.b]]]; }, 'b-a': function (v) { return [v.b - v.a, [['Subtract.', v.b + ' ' + MINUS + ' ' + v.a]]]; },
    '2a': function (v) { return [2 * v.a, [['Add 2 times.', v.a + ' + ' + v.a]]]; }, '4a': function (v) { return [4 * v.a, [['4 quarters fill it. Multiply by 4.', '4 × ' + v.a]]]; }, 'half': function (v) { return [2 * v.a, [['2 halves fill it. Double it.', '2 × ' + v.a]]]; },
    'n*a': function (v) { return [v.n * v.a, [['Multiply.', v.n + ' × ' + v.a]]]; }, 'a/b': function (v) { return [v.a / v.b, [['Divide.', v.a + ' ÷ ' + v.b]]]; },
    'W-nb': function (v, W) { return [W - v.n * v.b, [['Find what is used.', v.n + ' × ' + v.b + ' = ' + v.n * v.b], ['Subtract from the whole.', fmt(W) + ' ' + MINUS + ' ' + v.n * v.b]]]; },
    'kW-b': function (v, W) { return [v.a * W - v.b, [['Use the same unit.', v.a + ' × ' + fmt(W) + ' = ' + fmt(v.a * W)], ['Subtract.', fmt(v.a * W) + ' ' + MINUS + ' ' + v.b]]]; },
    'kW/b': function (v, W) { return [v.a * W / v.b, [['Use the same unit.', v.a + ' × ' + fmt(W) + ' = ' + fmt(v.a * W)], ['Divide.', fmt(v.a * W) + ' ÷ ' + v.b]]]; }
  };
  var SMALL = { n: 1 };
  function near(r, o, k, small) {   // a number like the lesson's own o, at level k (smaller, about the same, bigger)
    if (small) return k === 0 ? ri(r, 2, Math.max(2, Math.min(o, 3))) : k === 1 ? ri(r, Math.max(2, o - 1), o + 1) : ri(r, o + 1, o + 3);
    var g = o >= 100 && o % 100 === 0 ? (o >= 1000 ? 100 : o <= 300 ? 25 : 50) : o >= 10 && o % 10 === 0 ? (o > 100 ? 10 : 5) : o > 100 ? 1 : 1, R = [[0.35, 0.6], [0.75, 1.35], [1.6, 2.4]][k];
    var lo = Math.ceil(o * R[0] / g), hi = Math.floor(o * R[1] / g); return g * ri(r, Math.max(1, lo), Math.max(1, lo, hi));
  }
  ms.fam('ms_story', {
    label: 'Measurement stories', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    tiers: [{ k2: 0 }, { k2: 1 }, { k2: 2 }],
    make: function (r, t, P) {
      var v = {}, k, c = {}, u = P.u || 'cm', W = P.w || 1000, e = P.e || 'a+b';
      if (!P.q) { P = Object.assign({}, P, { q: 'A red ribbon is {a} cm. A blue ribbon is {b} cm. Find the total length.' }); }
      for (k in (P.v || { a: 26, b: 14 })) v[k] = near(r, (P.v || { a: 26, b: 14 })[k], t.k2, SMALL[k] || (P.sm && P.sm.indexOf(k) >= 0));
      if (e === 'W-nb') { v.n = [2, ri(r, 3, 4), ri(r, 4, 6)][t.k2]; k = t.k2 ? 50 : 100; v.b = k * ri(r, 1, Math.floor((W - 50) / v.n / k)); }
      if (P.two) { k = t.k2 ? 1 : 10; for (var z in v) v[z] = k * ri(r, [5, 45, 96][t.k2], [9, 95, 180][t.k2]); }
      if (/b/.test(e) && v.a === v.b) return null;
      var x = EXP[e](v, W), A = x[0]; if (!(A > 0) || A !== Math.floor(A)) return null; if (e === 'a/b' && v.b < 2) return null;
      for (k in v) if (v[k] === A) return null;
      if (P.max && A > P.max) return null; if (/^W|^kW-/.test(e) && A < 50) return null; if (e === 'kW-b' && t.k2 === 2 && v.b % 100 === 0) return null;
      c.prompt = ms.say(P.q, v); c.frame = P.f || '[] ' + (P.un || (u === 'none' ? '' : U[u] ? U[u][1] : u)); if (P.f) c.frame = ms.say(P.f, v); c.frame = c.frame.trim(); c.ans = [fmt(A)];
      if (P.two) { if (A <= 100 || A % 100 === 0) return null; c.frame = '[] cm\n[] cm = [] m and [] cm'; c.ans = [fmt(A), fmt(A), Math.floor(A / 100), A % 100]; c.leak = 'joined'; }
      if (P.dec) { c.frame = '[] ' + u + '\n[] ' + u + ' = [] ' + P.dec; c.ans = [fmt(A), fmt(A), dec(A, W)]; c.leak = 'joined'; if (A % W === 0) return null; }
      var given = Object.keys(v).map(function (z) { return fmt(v[z]); });
      c.steps = [st('Find the numbers in the story.', given.join(' and '), 'What does the story ask?')].concat(x[1].map(function (s, i) { return st(s[0], s[1].indexOf('=') > 0 ? s[1] : s[1] + ' = ' + fmt(A), i === x[1].length - 1 ? 'The answer is ' + fmt(A) + (U[u] ? ' ' + U[u][1] : '') + '.' : 'One step at a time.'); }));
      if (P.dec) c.steps.push(st('Change ' + u + ' to ' + P.dec + '.', fmt(A) + ' ' + u + ' = ' + dec(A, W) + ' ' + P.dec, 'Divide by ' + fmt(W) + '.'));
      if (P.two) c.steps.push(st('Change cm to m and cm.', A + ' cm = ' + Math.floor(A / 100) + ' m and ' + A % 100 + ' cm', '100 cm = 1 m.'));
      c.mistake = e === 'a+b' ? Math.abs(v.a - v.b) + ' = subtracted, not added.' : /-/.test(e) ? (v.b && v.a ? fmt(v.a + v.b) + ' = added, not subtracted.' : 'Stopped after the first step.') : e === 'n*a' ? (v.n + v.a) + ' = added, not multiplied.' : 'Used the wrong operation.';
      if (P.bar) c.picture = bar(P.bar, v, e, U[u][1]);
      return c;
    }
  });
  function dec(n, W) { var d = String(W).length - 1, s = String(n); while (s.length <= d) s = '0' + s; return s.slice(0, -d) + '.' + s.slice(-d).replace(/0+$/, ''); }
  // a comparison bar model: 2 bars from the same start; the gap (or the unknown bar) has the ?
  function bar(names, v, e, un) {
    var add = e === 'a+b', lo = add ? v.a : Math.min(v.a, v.b), hi = add ? v.a + v.b : Math.max(v.a, v.b), d = hi - lo, w = 380, nm = names.slice(), x0 = Math.max(96, 14 + 9 * Math.max(nm[0].length, nm[1].length)), s = w / hi, b = '';
    // names: [the first number's thing, the second's]; for "n longer" and "n shorter" the 2nd bar is the one to find
    var unk = names[2] === 'find', big, small, tb, ts, gap;
    if (unk) { big = add ? nm[1] : nm[0]; small = add ? nm[0] : nm[1]; tb = add ? '?' : v.a; ts = add ? v.a : '?'; gap = v.b; if (!add) { lo = v.a - v.b; hi = v.a; s = w / hi; d = v.b; } }
    else { big = v.a > v.b ? nm[0] : nm[1]; small = v.a > v.b ? nm[1] : nm[0]; tb = hi; ts = lo; gap = '?'; }
    var lab = function (y, t) { return ms.txt(x0 - 10, y + 25, t, 17).replace('text-anchor="middle"', 'text-anchor="end"'); };
    b += lab(6, big) + ms.rect(x0, 6, w, 38, ms.BLUE) + ms.txt(x0 + w / 2, 32, tb, 20, ' font-weight="700"') + lab(58, small) + ms.rect(x0, 58, lo * s, 38, ms.ORANGE) + ms.txt(x0 + lo * s / 2, 84, ts, 20, ' font-weight="700"');
    b += ms.rect(x0 + lo * s, 58, d * s, 38, 'none', 'stroke="' + ms.INK + '" stroke-width="1.6" stroke-dasharray="6 4"') + ms.txt(x0 + lo * s + d * s / 2, 84, gap, 20, ' font-weight="700" fill="' + ms.RED + '"');
    return ms.svg(x0 + w + 8, 104, ms.part('bars', b), 'a bar model');
  }

  // ================================================================ 7. metric and customary
  var RATE = { inch: { a: 'inch', b: 'cm', f: 2.5, m: [2, 4, 6, 8, 10, 12, 14, 16, 20], say: '1 inch ≈ 2.5 cm' }, kg: { a: 'kg', b: 'lb', f: 2.2, m: [2, 3, 4, 5, 6, 7, 8, 9, 10, 20], say: '1 kg ≈ 2.2 lb', B: 'lb' }, mile: { a: 'miles', b: 'km', f: 1.6, m: [2, 3, 4, 5, 6, 10, 15, 20, 30], say: '1 mile ≈ 1.6 km' }, m58: { a: 'miles', b: 'km', f: 1.6, m: [10, 15, 20, 25, 30, 35, 40, 45, 50, 60, 80, 100, 200], say: '5 miles ≈ 8 km' } };
  ms.fam('ms_rate', {
    label: 'Metric and customary units', grades: ['G4', 'G5'],
    tiers: function (P) { var m = RATE[P.fact || 'inch'].m, n = m.length; return P.fact === 'm58' ? [{ lo: 10, hi: 20 }, { lo: 25, hi: 40 }, { lo: 45, hi: 100 }, { lo: 200, hi: 200 }].slice(0, 3) : [{ lo: 2, hi: 4 }, { lo: 5, hi: 10 }, { lo: 12, hi: 30 }]; },
    make: function (r, t, P) {
      var R = RATE[P.fact || 'inch'], back = !!P.back, pool = []; for (var i = t.lo; i <= t.hi; i++) if ((P.fact !== 'm58' || i % 5 === 0) && (P.fact !== 'inch' && P.fact || i % (back ? 1 : 1) === 0)) pool.push(i);
      var n = pick(r, pool), x = Math.round(n * R.f * 10) / 10, c = {}, a = R.a === 'inch' ? 'inches' : R.a, b = R.b; if (back && x % 1 && P.fact !== 'mile' ) { if (P.fact === 'inch' || !P.fact) { n = n % 2 ? n + 1 : n; if (n > t.hi) return null; x = n * 2.5; } else return null; }
      if (back && P.fact === 'kg') return null;
      c.prompt = P.fact === 'm58' ? (back ? '5 miles ≈ 8 km. Convert ' + x + ' km to miles.' : '5 miles ≈ 8 km. Convert ' + n + ' miles to km.') : 'Use the fact: ' + R.say + '. ' + (back ? 'Convert ' + b + ' to ' + a + '.' : 'Convert.');
      c.frame = back ? fmt(x) + ' ' + b + ' is about [] ' + a : n + ' ' + a + ' is about [] ' + b; c.ans = [back ? String(n) : (x % 1 ? x.toFixed(1) : fmt(x))]; if (c.ans[0] === '5' || c.ans[0] === '8' && P.fact === 'm58') return null; if (/[.]/.test(c.ans[0]) && P.fact === 'm58') return null;
      if (P.fact === 'm58') { var g = n / 5; c.steps = [st(back ? 'Find how many 8s are in ' + x + '.' : 'Find how many 5s are in ' + n + '.', back ? x + ' ÷ 8 = ' + g : n + ' ÷ 5 = ' + g, '5 miles goes with 8 km.'), st(back ? 'Multiply 5 by ' + g + '.' : 'Multiply 8 by ' + g + '.', back ? g + ' × 5 = ' + n : g + ' × 8 = ' + x, back ? x + ' km is about ' + n + ' miles.' : n + ' miles is about ' + x + ' km.')]; c.mistake = back ? x * 8 / 5 + ' = went the wrong way.' : 'Used 5 and 8 the wrong way around.'; }
      else { c.steps = [st('Start with the fact.', R.say, 'Is the answer bigger or smaller?'), st(back ? 'Divide by ' + R.f + '.' : 'Multiply by ' + R.f + '.', back ? fmt(x) + ' ÷ ' + R.f + ' = ' + n : n + ' × ' + R.f + ' = ' + c.ans[0], 'It is about, not exact.')]; c.mistake = back ? 'Multiplied, not divided.' : 'Used the number without the fact.'; }
      return c;
    }
  });

  if (typeof module !== 'undefined' && module.exports) module.exports = { strand: 'units2', strandId: 'measurement', THINGS: THINGS };
})(typeof window !== 'undefined' ? window : (typeof globalThis !== 'undefined' ? globalThis : this));
