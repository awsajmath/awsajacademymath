/* Regenerate engine, CPV family: A CLAIM TO CIRCLE, THEN THE RIGHT FACT IN A BOX (lessons/regen/types/claim.js).
 *
 * Round 8 (19 Dec). Many lesson problems give a claim, ask "Circle True or False." (or "Is Tiny right? Circle Yes or
 * No."), and then ask for the right fact in a box: "Tiny says: 50 x 40 = 200." True False, then "50 x 40 = []". The
 * engine draws both in one problem (choices.boxes, regen.js choiceAnswer): the row to circle first, then the frame and
 * its boxes. The claim is right about half the time (the seed decides) and otherwise shows a REAL mistake; the key
 * circles the right word, fills the boxes and names the mistake. The box always holds the right fact.
 *
 *   cb_powers   "x 10, then x 10 is x 100." / "Is 46 x 10 x 10 the same as 46 x 20?"   [] = 6 x 10 x 10      G4 G5
 *   cb_calc     mul "50 x 40 = 200" (2 boxes: 5 tens x 4 tens = [] hundreds, 50 x 40 = []), div "800 / 80 = 8",
 *               times "the 3 in 3,000 is 100 times the 3 in 300" ([] times)                          G4 G5
 *   cb_round    "562 rounded to the nearest 10 is 570."  [] = 562 rounded to the nearest 10            G3 G4 G5
 *   cb_units    tens "5 tens is equal to 5" (K G1), groups "9 groups of 10 and 10 more is 910" (G1), flex "2 tens
 *               and 13 ones is 213" (G1), order "2 tens, 6 ones and 3 hundreds is 263" (G2), ones "180 is 18 ones" (G2)
 *   cb_count    a picture to count: "There are 10 cars." [] = There are [] cars.                      K G1
 *   cb_midpoint "The midpoint of 1,000 and 2,000 is 1,005."  [] = the midpoint                       G4 G5
 *   cb_words    "Tiny writes three hundred four as 3004."  [] = three hundred four = []                 G2 G5
 *
 * params.ask 'yesno': "Is Tiny right? Circle Yes or No." (default: "Circle True or False."). Tiny is the class
 * character; regen.js nameMistakes gives each problem a local name. Solver: claim_solve.js.
 */
(function (root) {
  'use strict';
  var Regen = (typeof module !== 'undefined' && module.exports) ? require('../regen.js') : root.Regen;
  var K = Regen.kit, T = Regen.TYPES, ri = K.ri, pick = K.pick, fmt = K.fmt, nd = K.nd, digitAt = K.digitAt, PLACE = K.PLACE;
  var TF = ['True', 'False'], YN = ['Yes', 'No'];
  var P10 = function (k) { return Math.pow(10, k); };
  function st(text, change, say) { return { text: text, change: change, say: say }; }
  function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
  function coin(r) { return r() < 0.5; }

  // the common end. o = { claim (Tiny's words, no end mark) or story, q (the question, if not the usual one), truth,
  // right (the right fact, for the key), why (Tiny's mistake when the claim is wrong), work (steps), frame, ans, picture }
  function claimForm(P, o) {
    var yn = P.ask === 'yesno', items = yn ? YN : TF, right = o.truth ? 0 : 1, it = items[right], whys = ['', ''];
    var who = o.q ? '' : 'Tiny ';   // a plain question (no claim) names no one
    whys[1 - right] = o.truth ? 'checking too fast: ' + o.right + ' is right' : who + o.why.replace(/\.$/, '');
    var steps = o.work.slice(0, 4), box = o.ans.join(' and ');
    steps.push(st((o.q ? (o.truth ? 'So the answer is yes.' : 'So the answer is no.') : yn ? (o.truth ? 'So Tiny is right.' : 'So Tiny is not right.') : (o.truth ? 'So it is true.' : 'So it is false.')) + ' Write ' + box + '.',
      it + '; ' + box, (o.truth ? 'It matches. ' : 'It does not match. ') + 'Circle ' + it + '. Write ' + box + ' in the box.'));
    return {
      story: o.story != null ? o.story : 'Tiny says: \u201c' + cap(o.claim) + '.\u201d',
      prompt: (o.q || (yn ? 'Is Tiny right? Circle Yes or No.' : 'Circle True or False.')) + ' Then write the number' + (o.ans.length > 1 ? 's.' : '.'),
      frame: o.frame, picture: o.picture || '', focus: '', ans: o.ans, join: ', ',
      choices: { style: 'circle', items: items.slice(), right: right, why: whys, boxes: true },
      steps: steps, mistake: o.truth ? 'Circling ' + items[1] + ' without checking: ' + o.right + '.' : cap(who + o.why.replace(/\.$/, '')) + '. Right: ' + o.right + '.',
      meta: Object.assign({ truth: !!o.truth }, o.meta || {})
    };
  }
  // the lesson's own tier (rules give params.tier); else the type's default for the grade
  function defTier(def) { return function (P, list) { var d = typeof def === 'function' ? def(P, list) : def[P.grade]; return Math.max(0, Math.min(list.length - 1, d == null ? 1 : d)); }; }

  // ======================================================================== cb_powers
  // tiers: the two powers of 10, then the size of the number (1 digit, 2 digits)
  var POW = [{ a: 1, b: 1, D: 1 }, { a: 1, b: 1, D: 2 }, { a: 1, b: 2, D: 1 }, { a: 1, b: 2, D: 2 }, { a: 2, b: 2, D: 2 }, { a: 2, b: 3, D: 2 }];
  Regen.register('cb_powers', {
    label: 'True or False, then write: multiply by 10 twice', grades: ['G4', 'G5'], defaults: { G4: 0, G5: 1 },
    tiers: function () { return POW.map(function (t, i) { return Object.assign({ simple: 1 }, t); }); },
    defaultTier: defTier({ G4: 0, G5: 1 }),
    pick: function (r, t, P) {
      var n = t.D === 1 ? ri(r, 2, 9) : ri(r, 11, 99), a = t.a, b = t.b;
      if (n % 10 === 0) n += 1;
      if (coin(r)) { var s = a; a = b; b = s; }
      var truth = coin(r), wrong = pick(r, [{ c: P10(a) + P10(b), why: 'added the ' + fmt(P10(a)) + ' and the ' + fmt(P10(b)) + '. Multiply them' }, { c: P10(a + b + 1), why: 'counted one zero too many' }]);
      return { n: n, a: a, b: b, truth: truth, wc: wrong.c, why: wrong.why };
    },
    build: function (v, P) {
      var A = P10(v.a), B = P10(v.b), C = A * B, c = v.truth ? C : v.wc, same = P.form === 'same';
      var e = fmt(v.n) + ' \u00d7 ' + fmt(A) + ' \u00d7 ' + fmt(B), total = v.n * C;
      var work = [st('Multiply by ' + fmt(A) + ' first.', fmt(v.n) + ' \u00d7 ' + fmt(A) + ' = ' + fmt(v.n * A), 'Each digit moves ' + (v.a === 1 ? '1 place' : v.a + ' places') + ' left.'),
        st('Then multiply by ' + fmt(B) + '.', fmt(v.n * A) + ' \u00d7 ' + fmt(B) + ' = ' + fmt(total), 'Now it moves ' + (v.b === 1 ? '1 more place' : v.b + ' more places') + '.'),
        st('Both steps together.', '\u00d7 ' + fmt(A) + ', then \u00d7 ' + fmt(B) + ' is \u00d7 ' + fmt(C), 'Multiply the powers of 10: ' + fmt(A) + ' \u00d7 ' + fmt(B) + ' = ' + fmt(C) + '.')];
      if (same) {
        return claimForm(Object.assign({}, P, { ask: 'yesno' }), {
          story: '', q: 'Is ' + e + ' the same as ' + fmt(v.n) + ' \u00d7 ' + fmt(c) + '? Circle Yes or No.', truth: v.truth,
          right: e + ' = ' + fmt(v.n) + ' \u00d7 ' + fmt(C), why: v.why, work: work.concat([st('Work out the other side.', fmt(v.n) + ' \u00d7 ' + fmt(c) + ' = ' + fmt(v.n * c), 'Is it the same number?')]),
          frame: e + ' = []\n' + fmt(v.n) + ' \u00d7 ' + fmt(c) + ' = []', ans: [fmt(total), fmt(v.n * c)], meta: { n: v.n, a: A, b: B, c: c }
        });
      }
      return claimForm(P, {
        claim: '\u00d7 ' + fmt(A) + ', then \u00d7 ' + fmt(B) + ' is \u00d7 ' + fmt(c), truth: v.truth,
        right: '\u00d7 ' + fmt(A) + ', then \u00d7 ' + fmt(B) + ' is \u00d7 ' + fmt(C), why: v.why, work: work,
        frame: e + ' = []', ans: [fmt(total)], meta: { n: v.n, a: A, b: B, c: c }
      });
    },
    demo: [
      { label: 'G4, x 10 twice', params: { grade: 'G4', tier: 0 }, values: { n: 6, a: 1, b: 1, truth: false, wc: 20, why: 'added the 10 and the 10. Multiply them' }, src: 'Grade 4 · Powers of 10 · We Do 4: "Hamad says: x 10, then x 10 is x 20." Circle True or False. 6 x 10 x 10 = []' },
      { label: 'G5, the same as?', params: { grade: 'G5', tier: 1, form: 'same' }, values: { n: 46, a: 1, b: 1, truth: false, wc: 20, why: 'added the 10 and the 10. Multiply them' }, src: 'Grade 5 · Powers of 10 · Exit 2: "Is 46 x 10 x 10 the same as 46 x 20? Circle Yes or No." 46 x 10 x 10 = [], 46 x 20 = []' }]
  });

  // ======================================================================== cb_calc
  // mul: d1 x 10^i times d2 x 10^j; div: A / B with a basic fact inside; times: the digit d in d x 10^i and d x 10^j
  var CALC = {
    mul: [{ i: 0, j: 1, simple: 1 }, { i: 1, j: 1, z: 0, simple: 1 }, { i: 1, j: 1, z: 1 }, { i: 2, j: 1, simple: 1 }, { i: 2, j: 2, simple: 1 }],
    div: [{ A: 2, B: 2, simple: 1 }, { A: 3, B: 2, simple: 1 }, { A: 4, B: 2, simple: 1 }, { A: 4, B: 3, simple: 1 }, { A: 5, B: 3, simple: 1 }],
    times: [{ d: 1, lo: 1, hi: 2, simple: 1 }, { d: 1, lo: 3, hi: 4, simple: 1 }, { d: 2, lo: 3, hi: 4, simple: 1 }, { d: 3, lo: 4, hi: 5, simple: 1 }]
  };
  var UNIT = ['ones', 'tens', 'hundreds', 'thousands', 'ten thousands'];
  function opOf(P) { return CALC[P.op] ? P.op : 'mul'; }
  Regen.register('cb_calc', {
    label: 'True or False, then write: multiples of 10', grades: ['G4', 'G5'], defaults: { G4: 1, G5: 1 },
    tiers: function (P) { return CALC[opOf(P)].map(function (t) { return Object.assign({}, t); }); },
    defaultTier: defTier({ G4: 1, G5: 2 }),
    pick: function (r, t, P) {
      var op = opOf(P), truth = coin(r);
      for (var tries = 0; tries < 400; tries++) {
        if (op === 'mul') {
          var d1 = ri(r, 2, 9), d2 = ri(r, 2, 9), pr = d1 * d2;
          if (t.z != null && (pr % 10 === 0) !== !!t.z) continue;
          var a = d1 * P10(t.i), b = d2 * P10(t.j), ans = a * b;
          // Tiny drops a zero (a zero of the fact, when it has one), or writes one zero too many
          var w = pick(r, [{ w: ans / 10, why: (pr % 10 === 0 ? 'did not keep the 0 of ' + d1 + ' \u00d7 ' + d2 + ' = ' + pr : 'left out a zero') }, { w: ans * 10, why: 'wrote one zero too many' }]);
          return { op: op, a: a, b: b, ans: ans, wrong: w.w, why: w.why, truth: truth, d1: d1, d2: d2 };
        }
        if (op === 'div') {
          var q = ri(r, 2, 9), e = ri(r, 2, 9), B = e * P10(t.B - 1), A = q * B;
          var qa = 1;
          while (nd(A) < t.A) { A *= 10; qa *= 10; }
          if (nd(A) !== t.A) continue;
          var ansd = A / B;
          var wd = pick(r, [{ w: ansd / 10, why: 'took away one zero too many' }, { w: ansd * 10, why: 'kept a zero that the divisor takes away' }]);
          if (wd.w !== Math.floor(wd.w) || wd.w < 1) continue;
          return { op: op, a: A, b: B, ans: ansd, wrong: wd.w, why: wd.why, truth: truth };
        }
        var d = ri(r, 2, 9), i = ri(r, t.lo, t.hi), j = i - t.d;
        if (j < 0) continue;
        var X = d * P10(i), Y = d * P10(j), k = P10(t.d);
        var wt = pick(r, [{ w: k * 10, why: 'counted one place too many' }].concat(t.d > 1 ? [{ w: k / 10, why: 'counted one place too few' }] : [{ w: P10(i), why: 'counted all the zeros in ' + fmt(X) }]));
        if (wt.w === k) continue;
        return { op: op, d: d, x: X, y: Y, ans: k, wrong: wt.w, why: wt.why, truth: truth };
      }
      throw new Error('cb_calc');
    },
    build: function (v, P) {
      var c = v.truth ? v.ans : v.wrong, x = '\u00d7', dv = '\u00f7';
      if (v.op === 'mul') {
        var i = nd(v.a) - 1, j = nd(v.b) - 1, pr = v.d1 * v.d2;
        var fact = v.d1 + ' ' + UNIT[i] + ' ' + x + ' ' + v.d2 + ' ' + UNIT[j] + ' = [] ' + UNIT[i + j];
        return claimForm(P, {
          claim: fmt(v.a) + ' ' + x + ' ' + fmt(v.b) + ' = ' + fmt(c), truth: v.truth, right: fmt(v.a) + ' ' + x + ' ' + fmt(v.b) + ' = ' + fmt(v.ans), why: v.why,
          work: [st('Find the basic fact.', v.d1 + ' ' + x + ' ' + v.d2 + ' = ' + pr, 'Look at the digits that are not 0.'),
            st('Count the ' + UNIT[i] + ' and ' + UNIT[j] + '.', v.d1 + ' ' + UNIT[i] + ' ' + x + ' ' + v.d2 + ' ' + UNIT[j] + ' = ' + pr + ' ' + UNIT[i + j], UNIT[i] + ' times ' + UNIT[j] + ' make ' + UNIT[i + j] + '.'),
            st('Write ' + pr + ' ' + UNIT[i + j] + ' as a number.', fmt(v.ans), pr + ' ' + UNIT[i + j] + ' is ' + fmt(v.ans) + '.')],
          frame: fact + '\n' + fmt(v.a) + ' ' + x + ' ' + fmt(v.b) + ' = []', ans: [String(pr), fmt(v.ans)], meta: { op: 'mul', a: v.a, b: v.b }
        });
      }
      if (v.op === 'div') {
        return claimForm(P, {
          claim: fmt(v.a) + ' ' + dv + ' ' + fmt(v.b) + ' = ' + fmt(c), truth: v.truth, right: fmt(v.a) + ' ' + dv + ' ' + fmt(v.b) + ' = ' + fmt(v.ans), why: v.why,
          work: [st('Check with multiplication.', fmt(v.b) + ' ' + x + ' ? = ' + fmt(v.a), 'Division undoes multiplication.'),
            st('Try Tiny\'s answer.', fmt(v.b) + ' ' + x + ' ' + fmt(c) + ' = ' + fmt(v.b * c), fmt(v.b * c) + (v.b * c === v.a ? ' matches.' : ' is not ' + fmt(v.a) + '.')),
            st('Find the right answer.', fmt(v.b) + ' ' + x + ' ' + fmt(v.ans) + ' = ' + fmt(v.a), fmt(v.a) + ' ' + dv + ' ' + fmt(v.b) + ' = ' + fmt(v.ans) + '.')],
          frame: fmt(v.a) + ' ' + dv + ' ' + fmt(v.b) + ' = []', ans: [fmt(v.ans)], meta: { op: 'div', a: v.a, b: v.b }
        });
      }
      return claimForm(P, {
        claim: 'the ' + v.d + ' in ' + fmt(v.x) + ' is ' + fmt(c) + ' times the ' + v.d + ' in ' + fmt(v.y), truth: v.truth,
        right: fmt(v.x) + ' is ' + fmt(v.ans) + ' times ' + fmt(v.y), why: v.why,
        work: [st('Find the place of each ' + v.d + '.', v.d + ' ' + PLACE[nd(v.x) - 1] + ' and ' + v.d + ' ' + PLACE[nd(v.y) - 1], 'Look at where the ' + v.d + ' is.'),
          st('Count the places between them.', (nd(v.x) - nd(v.y)) + (nd(v.x) - nd(v.y) === 1 ? ' place' : ' places'), 'Each place to the left is 10 times as much.'),
          st('Multiply by 10 for each place.', fmt(v.y) + ' ' + x + ' ' + fmt(v.ans) + ' = ' + fmt(v.x), fmt(v.x) + ' is ' + fmt(v.ans) + ' times ' + fmt(v.y) + '.')],
        frame: fmt(v.x) + ' is [] times ' + fmt(v.y) + '.', ans: [fmt(v.ans)], meta: { op: 'times', x: v.x, y: v.y }
      });
    },
    demo: [
      { label: 'G4, 50 x 40', params: { grade: 'G4', op: 'mul', tier: 2, ask: 'yesno' }, values: { op: 'mul', a: 50, b: 40, ans: 2000, wrong: 200, why: 'did not keep the 0 of 5 \u00d7 4 = 20', truth: false, d1: 5, d2: 4 }, src: 'Grade 4 · Multiply and divide multiples of 10 · We Do 4: "Tiny says 50 x 40 = 200. Circle Yes or No." 5 tens x 4 tens = [] hundreds, 50 x 40 = []' },
      { label: 'G4, 800 / 80', params: { grade: 'G4', op: 'div', tier: 1, ask: 'yesno' }, values: { op: 'div', a: 800, b: 80, ans: 10, wrong: 8, why: 'took away all the zeros', truth: false }, src: 'Grade 4 · Place value: 10 times and one tenth · You Do 13: "Yousef says 800 / 80 = 8. Circle Yes or No." 800 / 80 = []' },
      { label: 'G4, 10 times', params: { grade: 'G4', op: 'times', tier: 1, ask: 'yesno' }, values: { op: 'times', d: 3, x: 3000, y: 300, ans: 10, wrong: 100, why: 'counted one place too many', truth: false }, src: 'Grade 4 · Place value: 10 times and one tenth · We Do 4: "Tiny says the 3 in 3,000 is 100 times the 3 in 300." 3,000 is [] times 300.' }]
  });

  // ======================================================================== cb_round
  function roundWrong(r, n, p, ans) {
    var lo = Math.floor(n / p) * p, opts = [{ w: ans === lo ? lo + p : lo, why: 'rounded the wrong way' }];
    var other = p >= 100 ? p / 10 : p * 10, wp = K.roundTo(n, other);
    if (wp !== ans && wp !== n && wp > 0) opts.push({ w: wp, why: 'rounded to the nearest ' + fmt(other) + ', not ' + fmt(p) });
    var kept = ans + n % (p / 10);
    if (p >= 100 && kept !== ans && kept !== n) opts.push({ w: kept, why: 'kept the other digits; a multiple of ' + fmt(p) + ' ends in ' + String(p).slice(1) });
    return pick(r, opts);
  }
  Regen.register('cb_round', {
    label: 'True or False, then write: round', grades: ['G3', 'G4', 'G5'], defaults: T.round.defaults,
    tiers: function (P) { return T.round.tiers(P); },
    defaultTier: function (P, list) { return T.round.defaultTier(P, list); },
    pick: function (r, t, P) {
      var v = T.round.pick(r, t, P), m = roundWrong(r, v.n, P.place || 10, v.ans);
      v.wrong = m.w; v.why = m.why; v.truth = coin(r);
      return v;
    },
    build: function (v, P) {
      var p = P.place || 10, base = T.round.build(v, Object.assign({}, P, { noline: 1 })), q = fmt(v.n) + ' rounded to the nearest ' + fmt(p) + ' is ';
      return claimForm(P, {
        claim: q + fmt(v.truth ? v.ans : v.wrong), truth: v.truth, right: q + fmt(v.ans), why: v.why,
        work: [base.steps[0], base.steps[3], base.steps[4]], frame: q + '[].', ans: [fmt(v.ans)], meta: base.meta
      });
    },
    demo: [
      { label: 'G3, nearest 10', params: { grade: 'G3', place: 10, tier: 3, ask: 'yesno' }, values: { n: 562, ans: 560, wrong: 570, why: 'rounded the wrong way', truth: false }, src: 'Grade 3 · Round to the nearest 10 · You Do 7: "Mona says 562 rounded to the nearest 10 is 570. Is Mona right?" 562 rounds to []' },
      { label: 'G4, nearest 100 (under 100)', params: { grade: 'G4', place: 100, tier: 0 }, values: { n: 37, ans: 0, wrong: 100, why: 'rounded the wrong way', truth: true }, src: 'Grade 4 · Round to the nearest 10, 100 or 1,000 · You Do 8: "Omar says 37 rounds to 0 (nearest 100)." True or False. 37 is closer to []' }]
  });

  // ======================================================================== cb_units
  var UFORMS = {
    tens: [{ lo: 2, hi: 5, simple: 1 }, { lo: 6, hi: 9, simple: 1 }, { lo: 10, hi: 10, simple: 1 }],
    groups: [{ lo: 1, hi: 4, m: 0, simple: 1 }, { lo: 5, hi: 8, m: 0, simple: 1 }, { lo: 3, hi: 9, m: 1, simple: 1 }, { lo: 2, hi: 8, m: 2, simple: 1 }],
    flex: [{ lo: 1, hi: 4, mlo: 10, mhi: 12, simple: 1 }, { lo: 1, hi: 6, mlo: 13, mhi: 19, simple: 1 }, { lo: 7, hi: 9, mlo: 13, mhi: 19, simple: 1 }],
    order: [{ parts: 2, simple: 1 }, { parts: 3, simple: 1 }, { parts: 3, zero: 1, simple: 1 }],
    ones: [{ D: 2, simple: 1 }, { D: 3, simple: 1 }, { D: 3, h: 1, simple: 1 }]
  };
  function uform(P) { return UFORMS[P.form] ? P.form : 'tens'; }
  function plural(n, w) { return n === 1 ? w.replace(/s$/, '') : w; }
  Regen.register('cb_units', {
    label: 'True or False, then write: tens and ones', grades: ['K', 'G1', 'G2'], defaults: { K: 0, G1: 1, G2: 1 },
    tiers: function (P) { return UFORMS[uform(P)].map(function (t) { return Object.assign({}, t); }); },
    defaultTier: defTier({ K: 0, G1: 1, G2: 1 }),
    pick: function (r, t, P) {
      var f = uform(P), truth = coin(r);
      for (var tries = 0; tries < 400; tries++) {
        if (f === 'tens') {
          var N = ri(r, t.lo, t.hi), w = pick(r, [{ w: N, why: 'counted the tens as ones' }, { w: (N + 1) * 10, why: 'counted one ten too many' }]);
          return { f: f, a: N, ans: N * 10, wrong: w.w, why: w.why, truth: truth };
        }
        if (f === 'groups') {
          var g = ri(r, t.lo, t.hi), m = t.m === 0 ? ri(r, 1, 9) : t.m === 1 ? 10 : ri(r, 11, 19), ansg = g * 10 + m;
          var opts = [{ w: g + m, why: 'counted each group of 10 as 1' }];
          if (m >= 10) opts.push({ w: Number(String(g) + String(m)), why: 'wrote ' + g + ' and then ' + m + '. ' + m + ' more makes a new ten' });
          else opts.push({ w: Number(String(m) + String(g)), why: 'wrote the ones first' });
          var wg = pick(r, opts);
          if (wg.w === ansg) continue;
          return { f: f, a: g, m: m, ans: ansg, wrong: wg.w, why: wg.why, truth: truth };
        }
        if (f === 'flex') {
          var a = ri(r, t.lo, t.hi), b = ri(r, t.mlo, t.mhi), ansf = a * 10 + b;
          var wf = pick(r, [{ w: Number(String(a) + String(b)), why: 'wrote ' + a + ' and then ' + b + '. ' + b + ' ones is 1 ten' + (b > 10 ? ' and ' + (b - 10) + ' ' + plural(b - 10, 'ones') : '') }, { w: a + b, why: 'counted the tens as ones' }]);
          return { f: f, a: a, m: b, ans: ansf, wrong: wf.w, why: wf.why, truth: truth };
        }
        if (f === 'order') {
          if (t.parts === 2) {
            var tn = ri(r, 2, 9), on = ri(r, 1, 9);
            if (tn === on) continue;
            return { f: f, h: 0, t: tn, o: on, said: ['o', 't'], ans: tn * 10 + on, wrong: on * 10 + tn, why: 'wrote the digits in the order they were said', truth: truth };
          }
          var h = ri(r, 1, 9), tt = t.zero ? 0 : ri(r, 1, 9), oo = ri(r, 1, 9);
          if (h === tt || h === oo || tt === oo) continue;
          var said = t.zero ? pick(r, [['o', 'h'], ['h', 'o']]) : pick(r, [['t', 'o', 'h'], ['o', 'h', 't'], ['t', 'h', 'o']]);
          var dig = { h: h, t: tt, o: oo }, wo = Number(said.map(function (k) { return dig[k]; }).join('')), ans3 = h * 100 + tt * 10 + oo;
          var why = t.zero ? 'left out the 0 that holds the tens place' : 'wrote the digits in the order they were said';
          if (t.zero) wo = Number(String(h) + String(oo));
          if (wo === ans3) continue;
          return { f: f, h: h, t: tt, o: oo, said: said, ans: ans3, wrong: wo, why: why, truth: truth };
        }
        // ones: X is Y tens (true) or X ones (true); Y ones (tens called ones) or X tens (ones called tens) is wrong
        var Y = t.D === 2 ? ri(r, 2, 9) : t.h ? ri(r, 1, 9) * 10 : ri(r, 11, 99);
        if (t.D === 3 && !t.h && Y % 10 === 0) continue;
        var X = Y * 10, alt = coin(r);
        return { f: f, x: X, y: Y, say: truth ? (alt ? 'tens' : 'ones') : (alt ? 'ones' : 'tens'), ans: Y, truth: truth };
      }
      throw new Error('cb_units');
    },
    build: function (v, P) {
      var c = v.truth ? v.ans : v.wrong;
      if (v.f === 'tens') {
        return claimForm(P, {
          claim: v.a + ' tens is equal to ' + fmt(c), truth: v.truth, right: v.a + ' tens is equal to ' + fmt(v.ans), why: v.why,
          work: [st('Count in tens.', v.a + ' tens', 'Each ten is 10 ones.'), st('Count in 10s ' + v.a + ' times.', Array.apply(null, Array(Math.min(v.a, 5))).map(function (x, i) { return (i + 1) * 10; }).join(', ') + (v.a > 5 ? ', ...' : ''), 'Count in 10s with me.'),
            st(v.a + ' tens is ' + fmt(v.ans) + '.', fmt(v.ans), v.a + ' tens is equal to ' + fmt(v.ans) + '.')],
          frame: v.a + ' tens = []', ans: [fmt(v.ans)], meta: { f: v.f, a: v.a }
        });
      }
      if (v.f === 'groups') {
        return claimForm(P, {
          story: 'Tiny has ' + v.a + ' ' + plural(v.a, 'groups') + ' of 10. Tiny has ' + v.m + ' more. Tiny says: \u201cThat is ' + fmt(c) + '.\u201d',
          truth: v.truth, right: v.a + ' ' + plural(v.a, 'groups') + ' of 10 and ' + v.m + ' more is ' + fmt(v.ans), why: v.why,
          work: [st('Count the groups in 10s.', fmt(v.a * 10), v.a + ' ' + plural(v.a, 'groups') + ' of 10 is ' + fmt(v.a * 10) + '.'),
            st('Count on the ' + v.m + ' more.', fmt(v.a * 10) + ' + ' + v.m + ' = ' + fmt(v.ans), v.m >= 10 ? v.m + ' more has a ten in it.' : 'Count on the ones.')],
          frame: 'The number is [].', ans: [fmt(v.ans)], meta: { f: v.f, a: v.a, m: v.m }
        });
      }
      if (v.f === 'flex') {
        var q = v.a + ' ' + plural(v.a, 'tens') + ' and ' + v.m + ' ones is ', left = v.m - 10, now = (v.a + 1) + ' tens and ' + left + ' ' + plural(left, 'ones');
        return claimForm(P, {
          claim: q + fmt(c), truth: v.truth, right: q + fmt(v.ans), why: v.why,
          work: [st(v.m + ' ones is 1 ten' + (left ? ' and ' + left + ' ' + plural(left, 'ones') + '.' : '.'), now, 'Make a new ten from the ones.'),
            st('Write the tens and the ones.', fmt(v.ans), now + ' is ' + fmt(v.ans) + '.')],
          frame: q + '[].', ans: [fmt(v.ans)], meta: { f: v.f, a: v.a, m: v.m }
        });
      }
      if (v.f === 'order') {
        var NAME = { h: [v.h, 'hundreds'], t: [v.t, 'tens'], o: [v.o, 'ones'] };
        var bits = v.said.map(function (k) { return NAME[k][0] + ' ' + plural(NAME[k][0], NAME[k][1]); });
        var said = bits.length === 2 ? bits.join(' and ') : bits[0] + ', ' + bits[1] + ' and ' + bits[2];
        return claimForm(P, {
          claim: said + ' is ' + fmt(c), truth: v.truth, right: said + ' is ' + fmt(v.ans), why: v.why,
          work: [st('Put each digit in its place.', (v.h ? v.h + ' ' + plural(v.h, 'hundreds') + ', ' : '') + v.t + ' ' + plural(v.t, 'tens') + ', ' + v.o + ' ' + plural(v.o, 'ones'), 'Hundreds first, then tens, then ones.'),
            st(v.t ? 'Write the digits in place order.' : 'No tens: write 0 in the tens.', fmt(v.ans), 'The number is ' + fmt(v.ans) + '.')],
          frame: 'The number is [].', ans: [fmt(v.ans)], meta: { f: v.f, said: v.said }
        });
      }
      var truthText = fmt(v.x) + ' is ' + fmt(v.y) + ' tens';
      return claimForm(P, {
        claim: fmt(v.x) + ' is ' + fmt(v.say === 'tens' ? (v.truth ? v.y : v.x) : (v.truth ? v.x : v.y)) + ' ' + v.say, truth: v.truth, right: truthText,
        why: v.say === 'ones' ? 'called the tens ones' : 'called the ones tens',
        work: [st('Count the tens in ' + fmt(v.x) + '.', fmt(v.x) + ' = ' + fmt(v.y) + ' tens', 'How many 10s make ' + fmt(v.x) + '?'),
          st('Each ten is 10 ones.', fmt(v.x) + ' = ' + fmt(v.x) + ' ones', fmt(v.y) + ' tens is ' + fmt(v.x) + ' ones.')],
        frame: fmt(v.x) + ' = [] tens', ans: [fmt(v.y)], meta: { f: v.f, x: v.x }
      });
    },
    demo: [
      { label: 'K, 5 tens', params: { grade: 'K', form: 'tens', tier: 0, ask: 'yesno' }, values: { f: 'tens', a: 5, ans: 50, wrong: 5, why: 'counted the tens as ones', truth: false }, src: 'KG · 20, 30, 40 and 50 · You Do 10: "Tiny says: 5 tens is equal to 5." Is Tiny right? 5 tens = []' },
      { label: 'G1, 9 groups and 10 more', params: { grade: 'G1', form: 'groups', tier: 2, ask: 'yesno' }, values: { f: 'groups', a: 9, m: 10, ans: 100, wrong: 910, why: 'wrote 9 and then 10. 10 more makes a new ten', truth: false }, src: 'Grade 1 · Count objects to 100 by making 10s · You Do 9: "Ali has 9 groups of 10. Ali has 10 more. Ali says: That is 910." The number is []' },
      { label: 'G1, 2 tens and 13 ones', params: { grade: 'G1', form: 'flex', tier: 1 }, values: { f: 'flex', a: 2, m: 13, ans: 33, wrong: 213, why: 'wrote 2 and then 13. 13 ones is 1 ten and 3 ones', truth: false }, src: 'Grade 1 · Break apart numbers to 100 in different ways · You Do 9: "Tiny says: 2 tens and 13 ones is 213." 2 tens and 13 ones is []' },
      { label: 'G2, mixed order', params: { grade: 'G2', form: 'order', tier: 1, ask: 'yesno' }, values: { f: 'order', h: 3, t: 2, o: 6, said: ['t', 'o', 'h'], ans: 326, wrong: 263, why: 'wrote the digits in the order they were said', truth: false }, src: 'Grade 2 · Hundreds, tens and ones · Exit 2: "Tiny says: 2 tens, 6 ones and 3 hundreds is 263." The number is []' },
      { label: 'G2, 180 is 18 ones', params: { grade: 'G2', form: 'ones', tier: 1, ask: 'yesno' }, values: { f: 'ones', x: 180, y: 18, say: 'ones', ans: 18, truth: false }, src: 'Grade 2 · Break apart numbers to 1,000 in different ways · You Do 8: "Tiny says: 180 is 18 ones." 180 = [] tens' }]
  });

  // ======================================================================== cb_count
  Regen.register('cb_count', {
    label: 'True or False, then write: count the picture', grades: ['K', 'G1'], defaults: { K: 2, G1: 4 },
    tiers: function (P) { return T.count.tiers(P).slice(0, 6); },
    defaultTier: defTier({ K: 2, G1: 4 }),
    pick: function (r, t, P) {
      var v = T.count.pick(r, t, P), n = v.n, opts = [{ w: n + 1, why: 'counted one twice' }];
      if (n > 1) opts.push({ w: n - 1, why: 'missed one' });
      if (v.show === 'frame' && n < 10 && n >= 6) opts.push({ w: 10, why: 'did not count. The frame is not full' });
      if (v.show === 'frame' && n > 10 && n < 20) opts.push({ w: Number('10' + (n - 10)), why: 'wrote 10 and then the ones' });
      var w = pick(r, opts);
      v.wrong = w.w; v.why = w.why; v.truth = coin(r);
      return v;
    },
    build: function (v, P) {
      var base = T.count.build(v, Object.assign({}, P, { story: false })), noun = Regen.objNoun(v.obj, 2), c = v.truth ? v.n : v.wrong;
      return claimForm(P, {
        claim: 'there are ' + c + ' ' + Regen.objNoun(v.obj, c), truth: v.truth, right: 'there are ' + v.n + ' ' + Regen.objNoun(v.obj, v.n), why: v.why,
        work: base.steps.slice(0, -1).concat([st('The last number tells how many.', String(v.n), 'There are ' + v.n + ' ' + Regen.objNoun(v.obj, v.n) + '.')]),
        picture: base.picture, frame: 'There are [] ' + noun + '.', ans: [String(v.n)], meta: base.meta
      });
    },
    demo: [
      { label: 'K, 9 cars in a ten frame', params: { grade: 'K', tier: 2 }, values: { n: 9, obj: 'car', show: 'frame', layout: 1, wrong: 10, why: 'did not count. The frame is not full', truth: false }, src: 'KG · Count objects · We Do 5: "Noor says: There are 10 cars." Circle True or False. There are [] cars.' },
      { label: 'K, 18 counters', params: { grade: 'K', tier: 4 }, values: { n: 18, obj: 'counter', show: 'frame', layout: 1, wrong: 108, why: 'wrote 10 and then the ones', truth: false }, src: 'KG · Understand 17, 18 and 19 · You Do 9: "Tiny says: This shows 108." It shows []' }]
  });

  // ======================================================================== cb_midpoint
  Regen.register('cb_midpoint', {
    label: 'True or False, then write: the midpoint', grades: ['G4', 'G5'], defaults: { G4: 1, G5: 4 },
    tiers: function (P) { return [2, 3, 4, 5, 6].filter(function (k) { return P.grade === 'G5' || k <= 5; }).map(function (k) { return { k: k, simple: 1 }; }); },
    defaultTier: defTier({ G4: 1, G5: 4 }),
    pick: function (r, t) {
      var u = P10(t.k), a = ri(r, 1, 8) * u, mid = a + u / 2;
      var w = pick(r, [{ w: a + u / 20, why: 'put the 5 one place too far right' }, { w: a + 5, why: 'added 5 ones, not half of ' + fmt(u) }]);
      return { a: a, b: a + u, mid: mid, wrong: w.w, why: w.why, truth: coin(r) };
    },
    build: function (v, P) {
      var q = 'the midpoint of ' + fmt(v.a) + ' and ' + fmt(v.b) + ' is ', gap = v.b - v.a;
      return claimForm(P, {
        claim: q + fmt(v.truth ? v.mid : v.wrong), truth: v.truth, right: q + fmt(v.mid), why: v.why,
        work: [st('Find the gap.', fmt(v.b) + ' \u2212 ' + fmt(v.a) + ' = ' + fmt(gap), 'How far apart are the ends?'),
          st('Find half of the gap.', 'half of ' + fmt(gap) + ' is ' + fmt(gap / 2), 'Half the way is the midpoint.'),
          st('Add it to the start.', fmt(v.a) + ' + ' + fmt(gap / 2) + ' = ' + fmt(v.mid), 'The midpoint is ' + fmt(v.mid) + '.')],
        frame: 'The midpoint is [].', ans: [fmt(v.mid)], meta: { a: v.a, b: v.b }
      });
    },
    demo: [
      { label: 'G4, 1,000 and 2,000', params: { grade: 'G4', tier: 1 }, values: { a: 1000, b: 2000, mid: 1500, wrong: 1005, why: 'added 5 ones, not half of 1,000', truth: false }, src: 'Grade 4 · Number line to 1,000,000 · You Do 8: "Noor says: The midpoint of 1,000 and 2,000 is 1,005." The midpoint is []' },
      { label: 'G5, 3,000,000 and 4,000,000', params: { grade: 'G5', tier: 4 }, values: { a: 3000000, b: 4000000, mid: 3500000, wrong: 3050000, why: 'put the 5 one place too far right', truth: false }, src: 'Grade 5 · Number line to 10,000,000 · We Do 4: "Tiny says: The midpoint of 3,000,000 and 4,000,000 is 3,050,000." The midpoint is []' }]
  });

  // ======================================================================== cb_words
  // G2: three hundred four (Tiny writes the parts side by side: 3004); G5: one million, seventy thousand, twelve (Tiny
  // writes a short group with its zeros at the end: 1,700,012)
  var WTIERS = {
    G2: [{ D: 3, kind: 'o0', simple: 1 }, { D: 3, kind: 'none', simple: 1 }, { D: 3, kind: 't0', simple: 1 }],
    G5: [{ D: 6, si: 2, simple: 1 }, { D: 7, si: 2, simple: 1 }, { D: 7, si: 1, simple: 1 }]
  };
  Regen.register('cb_words', {
    label: 'True or False, then write: numbers in words', grades: ['G2', 'G5'], defaults: { G2: 2, G5: 2 },
    tiers: function (P) { return WTIERS[P.grade === 'G5' ? 'G5' : 'G2'].map(function (t) { return Object.assign({}, t); }); },
    defaultTier: defTier({ G2: 2, G5: 2 }),
    pick: function (r, t) {
      var truth = coin(r);
      for (var tries = 0; tries < 400; tries++) {
        if (t.D === 3) {
          var h = ri(r, 1, 9), tn = t.kind === 't0' ? 0 : ri(r, 1, 9), o = t.kind === 'o0' ? 0 : ri(r, 1, 9);
          if (t.kind === 'none' && tn === 1) continue;  // no teens: "three hundred fifteen" is said another way
          var n = h * 100 + tn * 10 + o, rest = n % 100;
          return { n: n, wrong: Number(String(h * 100) + String(rest)), why: 'wrote ' + (h * 100) + ' and then ' + rest + ' side by side', truth: truth };
        }
        var g = [t.D === 7 ? ri(r, 1, 9) : 0, ri(r, 100, 999), ri(r, 100, 999)];
        g[t.si] = ri(r, 10, 99);
        var N = g[0] * 1e6 + g[1] * 1e3 + g[2], wrong = N + g[t.si] * 9 * (t.si === 1 ? 1000 : 1);
        var why = 'wrote ' + g[t.si] + ' as ' + (g[t.si] * 10) + '. ' + cap(K.words(g[t.si])) + (t.si === 1 ? ' thousand' : '') + ' is written 0' + g[t.si];
        return { n: N, wrong: wrong, why: why, truth: truth };
      }
      throw new Error('cb_words');
    },
    build: function (v, P) {
      var w = K.words(v.n), c = v.truth ? v.n : v.wrong, grp = [Math.floor(v.n / 1e6), Math.floor(v.n / 1e3) % 1000, v.n % 1000];
      var work = v.n >= 1000 ? [st('Write each group of 3 digits.', grp.filter(function (x, i) { return i > 0 || x; }).map(function (x, i) { return i === 0 && v.n >= 1e6 ? String(x) : ('00' + x).slice(-3); }).join(', '), 'Each group has 3 digits. Fill with 0s.'),
        st('Put the groups together.', fmt(v.n), w + ' is ' + fmt(v.n) + '.')]
        : [st('Write the digit for each place.', [[Math.floor(v.n / 100), 'hundreds'], [Math.floor(v.n / 10) % 10, 'tens'], [v.n % 10, 'ones']].map(function (x) { return x[0] + ' ' + plural(x[0], x[1]); }).join(', '), 'One digit in each place.'),
          st('A place with nothing gets 0.', fmt(v.n), w + ' is ' + fmt(v.n) + '.')];
      return claimForm(P, {
        story: 'Tiny writes ' + w + ' as ' + fmt(c) + '.', truth: v.truth, right: w + ' = ' + fmt(v.n), why: v.why, work: work,
        frame: v.n < 1000 ? w + ' = []' : 'The number is [].', ans: [fmt(v.n)], meta: { n: v.n }   // long words: the story has them
      });
    },
    demo: [
      { label: 'G2, three hundred four', params: { grade: 'G2', tier: 2, ask: 'yesno' }, values: { n: 304, wrong: 3004, why: 'wrote 300 and then 4 side by side', truth: false }, src: 'Grade 2 · Read and write numbers to 1,000 · You Do 10: "Tiny writes three hundred four as 3004. Is Tiny right?" three hundred four = []' },
      { label: 'G5, one million, seventy thousand, twelve', params: { grade: 'G5', tier: 2 }, values: { n: 1070012, wrong: 1700012, why: 'wrote 70 as 700. Seventy thousand is written 070', truth: false }, src: 'Grade 5 · Read and write numbers to 10,000,000 · You Do 9: "Ali writes one million, seventy thousand, twelve as 1,700,012." Write the correct number.' }]
  });

  // ======================================================================== cb_next
  // form 'after' (K, G1): "After 79 comes 90." [] = After 79 comes []. (wrong: the ten after that, 7 tens and 10
  // ones written 710, back to the start of the ten; in the teens one number skipped)
  // form 'fifty' (G2): Tiny counts in 50s: "850, 900, 950, 100." [] = After 950 comes []. (wrong: 1,000 written 100,
  // 5 added, not 50, or 100 added)
  var NX = { after: [{ band: 0, simple: 1 }, { band: 1, simple: 1 }, { band: 2, simple: 1 }, { band: 3, simple: 1 }],
    fifty: [{ kind: 0, simple: 1 }, { kind: 1, simple: 1 }, { kind: 2, simple: 1 }, { kind: 3, simple: 1 }, { kind: 4, simple: 1 }] };
  Regen.register('cb_next', {
    label: 'True or False, then write: the next number', grades: ['K', 'G1', 'G2'], defaults: {},
    tiers: function (P) {
      if (P.grade === 'G2' || P.form === 'fifty') return NX.fifty.map(function (t) { return Object.assign({}, t); });
      return NX.after.filter(function (t) { return P.grade === 'G1' ? t.band >= 1 : true; }).map(function (t) { return Object.assign({}, t); });
    },
    defaultTier: defTier(function (P, list) { return P.tier != null ? P.tier : P.grade === 'G2' ? 2 : 1; }),
    pick: function (r, t, P) {
      var truth = coin(r);
      if (P.grade === 'G2' || P.form === 'fifty') {
        var c;
        for (var tries = 0; tries < 200; tries++) {
          c = t.kind === 3 ? 950 : t.kind === 4 ? ri(r, 3, 17) * 50 + pick(r, [10, 20, 30, 40]) : t.kind === 2 ? ri(r, 11, 18) * 50 : ri(r, 3, 9) * 50;
          if (t.kind === 0 && c % 100) continue;
          if (t.kind === 1 && c % 100 === 0) continue;
          break;
        }
        var ws = [{ w: c + 5, why: 'added 5, not 50' }, { w: c + 100, why: 'added 100, not 50' }];
        if (c === 950) ws = [{ w: 100, why: 'wrote 1,000 as 100' }, { w: 1050, why: 'added 100, not 50' }];
        var w = pick(r, ws);
        return { c: c, wrong: w.w, why: w.why, truth: truth };
      }
      var x;
      if (t.band === 0) x = ri(r, 11, 18);
      else if (t.band === 1) x = ri(r, 1, 4) * 10 + 9;
      else if (t.band === 2) x = ri(r, 5, 8) * 10 + 9;
      else x = P.grade === 'K' ? 99 : pick(r, [99, 109]);   // K counts to 100
      var opts = t.band === 0 ? [{ w: x + 2, why: 'skipped a number' }, { w: x - 1, why: 'said the number before' }]
        : x >= 99 ? [{ w: x === 99 ? 1000 : 200, why: x === 99 ? 'wrote one hundred as 1000' : 'went to the next hundred, not the next ten' }, { w: (x + 1) + 10, why: 'went one ten too far' }]
        : [{ w: x + 11, why: 'went to the ten after that' }, { w: Number(String(Math.floor(x / 10)) + '10'), why: 'wrote ' + Math.floor(x / 10) + (x < 20 ? ' ten' : ' tens') + ' and 10 ones as ' + Math.floor(x / 10) + '10' }, { w: x - 9, why: 'went back to the start of the ten' }];
      var o = pick(r, opts);
      return { x: x, wrong: o.w, why: o.why, truth: truth };
    },
    build: function (v, P) {
      if (v.c != null) {
        var seq = [v.c - 100, v.c - 50, v.c], nx = v.c + 50, shown = v.truth ? nx : v.wrong;
        return claimForm(P, {
          story: 'Tiny counts in 50s: \u201c' + seq.map(fmt).join(', ') + ', ' + fmt(shown) + '.\u201d', truth: v.truth, right: 'after ' + fmt(v.c) + ' comes ' + fmt(nx), why: v.why,
          work: [st('Each step adds 50.', fmt(seq[0]) + ' + 50 = ' + fmt(seq[1]), 'Check the step: 50 more each time.'),
            st('Add 50 to the last number.', fmt(v.c) + ' + 50 = ' + fmt(nx), 'The next number is ' + fmt(nx) + '.')],
          frame: 'After ' + fmt(v.c) + ' comes [].', ans: [fmt(nx)], meta: { c: v.c }
        });
      }
      var x = v.x, n = x + 1, c2 = v.truth ? n : v.wrong;
      return claimForm(P, {
        claim: 'after ' + x + ' comes ' + c2, truth: v.truth, right: 'after ' + x + ' comes ' + n, why: v.why,
        work: [st('Count on 1 from ' + x + '.', x + ' + 1 = ' + n, x % 10 === 9 ? 'After 9 ones comes a new ten.' : 'Say the next number.'),
          st('The number after ' + x + ' is ' + n + '.', String(n), x + ', ' + n + '.')],
        frame: 'After ' + x + ' comes [].', ans: [String(n)], meta: { x: x }
      });
    },
    demo: [
      { label: 'K, after 79', params: { grade: 'K', tier: 2 }, values: { x: 79, wrong: 90, why: 'went to the ten after that', truth: false }, src: 'KG · Count from 50 to 100 · Exit ticket 2: "Noor says: After 79 comes 90." Circle True or False. After 79 comes []' },
      { label: 'G2, counting in 50s to 1,000', params: { grade: 'G2', ask: 'yesno', tier: 3 }, values: { c: 950, wrong: 100, why: 'wrote 1,000 as 100', truth: false }, src: 'Grade 2 · Count in 50s · You Do 10: "Tiny counts in 50s: 850, 900, 950, 100. Is Tiny right?" After 950 comes []' }]
  });
})(typeof window !== 'undefined' ? window : this);
