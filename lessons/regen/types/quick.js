/* Regenerate engine, CPV family: QUICK PLACE VALUE AND COUNTING ASKS (lessons/regen/types/quick.js).
 *
 * Round 9 (19 Dec). Short asks that the CPV lessons use often (prereq checks, Complete. frames) and no type made yet.
 * Each type keeps the lesson's own words and form; every rule sets the lesson's own tier (Same = the lesson's level).
 *
 *   qk_digit    form 'worth': In 45,627 the 4 is worth [].   'digit': What is the tens digit in 384? []
 *               'has': 538 has [] hundreds. (q 'write': Write the tens in 67.)   'has2': 832 has [] tens. / 73 has [] hundreds.
 *   qk_units2   two lines: 100 = [] tens / 600 = [] tens (form 'eq'), or There are [] tens in 200. (form 'there')
 *   qk_steps    form 'delta': 50 more than 150 is []. / 50 less than 600 is [].   'ba': Before 31: [] / After 47: []
 *   qk_count    form 'list': 10, 20, 30, [], [] (Count in tens.)   'both': 37, [], [], [] forwards and backwards
 *               'track': a number track of 6, the last 3 empty (Amir counts forwards from 50. Fill the 3 empty boxes.)
 *   qk_between  exactly 2 whole numbers fit: "I am greater than 32 and less than 35." I could be [] or [].
 *   qk_times10  form 'times': What is 10 times 600? 10 x 600 = []   'ratio': What is 700 / 70? 700 / 70 = []
 *   qk_change   What is 100 more than 718? Circle the digit that changes. (a row to circle, then the box: choices.boxes)
 *   qk_tens     K: 20 is [] tens. / 20 is [] ones.   (form 'num': 2 tens. Write the number.)
 *   qk_jumps    K: How many jumps from 8 to 5? [] jumps (a number line 0 to 10)
 *   qk_teen     K: ten frames; 10 + [] = []
 *
 * Solver: quick_solve.js (reads only the prompt, the story, the frame and the picture).
 */
(function (root) {
  'use strict';
  var Regen = (typeof module !== 'undefined' && module.exports) ? require('../regen.js') : root.Regen;
  var K = Regen.kit, ri = K.ri, pick = K.pick, shuffle = K.shuffle, fmt = K.fmt, nd = K.nd, digitAt = K.digitAt, PLACE = K.PLACE;
  var P10 = function (k) { return Math.pow(10, k); };
  var GMAX = { PK: 20, K: 100, G1: 120, G2: 1000, G3: 9999, G4: 999999, G5: 9999999 };
  var TYPES = [];
  function reg(name, def) { Regen.register(name, def); TYPES.push(name); }
  // keep only the tiers that can be made for these params (a few seeds each)
  var OK = {};
  function keep(type, all, P) {
    var key = type + '|' + JSON.stringify(Object.keys(P).sort().filter(function (k) { return ['tier', 'avoid', 'story', 'n'].indexOf(k) < 0; }).map(function (k) { return [k, P[k]]; }));
    if (!OK[key]) OK[key] = all.map(function (t) {
      for (var s = 1; s <= 6; s++) { try { Regen.TYPES[type].pick(K.mulberry(s * 7919), t, P); return true; } catch (e) { /* next seed */ } }
      return false;
    });
    return all.filter(function (t, i) { return OK[key][i]; });
  }
  function st(text, change, say) { return { text: text, change: change, say: say }; }
  function clampTier(list, i) { return Math.max(0, Math.min(list.length - 1, i)); }
  // a number with D digits, all different and none 0 (the digit asked about is easy to find)
  function distinct(r, D, noZero) {
    var ds = shuffle(r, noZero ? [1, 2, 3, 4, 5, 6, 7, 8, 9] : [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]).slice(0, D);
    if (ds[0] === 0) ds.push(ds.shift());
    if (ds[0] === 0) ds[0] = 1;
    return Number(ds.join(''));
  }
  // "796 has 7 hundreds and [] tens.": the bigger places are given, so [] is the tens digit, never the 79 tens in 796
  // (audit, 22 Dec). With more than 2 bigger places: "In 45,627 the hundreds digit is []."
  function hasLine(n, k) {
    var up = [];
    for (var j = nd(n) - 1; j > k; j--) up.push(digitAt(n, j) + ' ' + K.unitWord(j, digitAt(n, j)));
    if (up.length > 2) return 'In ' + fmt(n) + ' the ' + PLACE[k] + ' digit is [].';
    return fmt(n) + ' has ' + (up.length ? up.join(', ') + ' and ' : '') + '[] ' + PLACE[k] + '.';
  }
  function placeName(k, c) { return c === 1 ? K.PLACE1[k] : PLACE[k]; }

  // ======================================================================== qk_digit
  // worth/digit/has tiers: D digits and the place k of the digit asked (score: D, then k)
  var DT = [];
  [[2, 0], [2, 1], [3, 0], [3, 1], [3, 2], [4, 1], [4, 2], [4, 3], [5, 2], [5, 3], [5, 4], [6, 3], [6, 4], [6, 5], [7, 4], [7, 5], [7, 6]].forEach(function (x) { DT.push({ D: x[0], k: x[1], simple: 1 }); });
  // has2: two lines (a third for the top tier); z: a digit asked is 0 (209 has [] tens; 73 has [] hundreds)
  var H2 = [{ D: 2, z: 0, lines: 2, simple: 1 }, { D: 3, z: 0, lines: 2, simple: 1 }, { D: 3, z: 1, lines: 2, simple: 1 }, { D: 3, z: 1, lines: 3, simple: 1 }, { D: 4, z: 1, lines: 3, simple: 1 }];
  function digitMax(P) { return P.form === 'worth' ? GMAX[P.grade] : Math.min(GMAX[P.grade], P.grade === 'G4' || P.grade === 'G5' ? 9999999 : 9999); }
  reg('qk_digit', {
    label: 'The value or the digit in a place', grades: ['G1', 'G2', 'G3', 'G4', 'G5'], defaults: {},
    tiers: function (P) {
      var max = digitMax(P), Dmax = nd(max);
      if (P.grade === 'G1' || P.grade === 'G2') Dmax = Math.min(Dmax, 3);
      if (P.form === 'has2') return H2.filter(function (t) { return t.D <= Math.max(3, Dmax); }).map(function (t) { return Object.assign({}, t); });
      return DT.filter(function (t) { return t.D <= Dmax && (P.form !== 'worth' || t.k > 0); }).map(function (t) { return Object.assign({}, t); });
    },
    defaultTier: function (P, list) {
      if (P.tier != null) return clampTier(list, P.tier);
      if (P.form === 'has2') return 1;
      // the lesson's own number (params.num) and its digit (params.dig) or place (params.pl): that tier
      if (P.num != null) {
        var s = String(P.num), kk = P.pl ? PLACE.indexOf(P.pl) : P.dig != null && s.indexOf(String(P.dig)) >= 0 ? s.length - 1 - s.indexOf(String(P.dig)) : -1;
        var at = list.findIndex(function (t) { return t.D === s.length && t.k === kk; });
        if (at >= 0) return at;
      }
      var D = { G1: 2, G2: 3, G3: 3, G4: 5, G5: 6 }[P.grade], i = list.findIndex(function (t) { return t.D === D; });
      return clampTier(list, i < 1 ? 1 : i);
    },
    pick: function (r, t, P) {
      if (P.form === 'has2') {
        for (var round = 0; round < 100; round++) {
        var lines = [], used = {};
        for (var tries = 0; tries < 200 && lines.length < t.lines; tries++) {
          var j = lines.length, D = t.D, n, k;
          if (t.z && j === 0) {          // a 0 digit inside: 209 has [] tens
            n = distinct(r, D, true); k = ri(r, 1, D - 2); n -= digitAt(n, k) * P10(k);
          } else if (t.z && j === 1) {   // a place past the number's digits: 73 has [] hundreds
            n = distinct(r, D - 1, true); k = D - 1;
          } else { n = distinct(r, D, true); k = ri(r, 0, D - 1); }
          if (used[k] || used['n' + n]) continue;
          if (j > 0 && lines.every(function (x) { return x.k === k; })) continue;
          used[k] = 1; used['n' + n] = 1; lines.push({ n: n, k: k });
        }
        if (lines.length === t.lines) return { lines: lines };
        }
        throw new Error('qk_digit: no lines');
      }
      // Grade 1 works to 120: its 3-digit numbers are 101 to 120 (a digit may repeat; the place names the digit)
      if (P.grade === 'G1' && t.D === 3) return { n: ri(r, 101, 120), k: t.k };
      return { n: distinct(r, t.D, true), k: t.k };
    },
    build: function (v, P) {
      var form = P.form || 'worth';
      if (form === 'has2') {
        var ans = v.lines.map(function (x) { return String(digitAt(x.n, x.k)); });
        var frame = v.lines.map(function (x) { return hasLine(x.n, x.k); }).join('\n');
        var steps = v.lines.map(function (x, i) {
          var d = digitAt(x.n, x.k), out = x.k >= nd(x.n);
          return st('Find the ' + PLACE[x.k] + ' digit in ' + fmt(x.n) + '.', out ? fmt(x.n) + ' has no ' + PLACE[x.k] + ' digit: 0' : 'the ' + PLACE[x.k] + ' digit is ' + d,
            out ? fmt(x.n) + ' is less than ' + fmt(P10(x.k)) + ', so it has 0 ' + PLACE[x.k] + '.' : 'Point to the ' + PLACE[x.k] + ' place. Read the digit.');
        });
        steps.push(st('Write the digits.', ans.join(', '), 'The answers are ' + ans.join(' and ') + '.'));
        var zero = ans.indexOf('0') >= 0;
        return { prompt: 'Complete.', frame: frame, picture: '', ans: ans, join: ', ', steps: steps,
          mistake: zero ? 'Writing a digit from another place when the place is empty. An empty place has 0.' : 'Reading the digit in the wrong place.', meta: { lines: v.lines } };
      }
      var n = v.n, k = v.k, d = digitAt(n, k), val = d * P10(k), pl = PLACE[k];
      var find = st('Find the ' + (form === 'worth' ? d : pl + ' digit') + '.', fmt(n), form === 'worth' ? 'Point to the ' + d + '.' : 'Count the places from the right: ones, tens, hundreds.');
      if (form === 'worth') {
        return { prompt: 'Complete.', frame: 'In ' + fmt(n) + ' the ' + d + ' is worth [].', picture: '', ans: [fmt(val)],
          steps: [find, st('Name its place.', pl, 'The ' + d + ' is in the ' + pl + ' place.'), st(d + ' ' + placeName(k, d) + ' is worth ' + fmt(val) + '.', fmt(val), 'The ' + d + ' is worth ' + fmt(val) + '.')],
          mistake: 'Writing ' + d + ', the digit, not its value.', meta: { n: n, k: k } };
      }
      var last = st('The ' + pl + ' digit is ' + d + '.', String(d), 'Write ' + d + '.');
      var wrong = 'Reading the digit in the wrong place' + (k > 0 ? ', or writing the value ' + fmt(val) + ', not the digit.' : '.');
      if (form === 'digit') return { prompt: 'What is the ' + pl + ' digit in ' + fmt(n) + '?', frame: '[]', picture: '', ans: [String(d)], steps: [find, last], mistake: wrong, meta: { n: n, k: k } };
      // has: 538 has [] hundreds. (q 'write': the lesson asks "Write the tens in 67." first)
      return { prompt: P.q === 'write' ? 'Write the ' + pl + ' in ' + fmt(n) + '.' : 'Complete.', frame: hasLine(n, k), picture: '', ans: [String(d)],
        steps: [find, st('Read the digit in the ' + pl + ' place.', 'the ' + pl + ' digit is ' + d, fmt(n) + ' has ' + d + ' in the ' + pl + ' place.'), last], mistake: wrong, meta: { n: n, k: k } };
    },
    demo: [
      { label: 'G4, In 45,627 the 4 is worth', params: { grade: 'G4', form: 'worth', tier: 10 }, values: { n: 45627, k: 4 }, src: 'Grade 4 · Partition numbers to 100,000 · You Do 5: "Complete. In 45,627 the 4 is worth ___."' },
      { label: 'G3, the tens digit in 384', params: { grade: 'G3', form: 'digit', tier: 3 }, values: { n: 384, k: 1 }, src: 'Grade 3 · Round to the nearest 100 · Check 2: "What is the tens digit in 384?"' },
      { label: 'G2, 209 has [] tens', params: { grade: 'G2', form: 'has2', tier: 2 }, values: { lines: [{ n: 209, k: 1 }, { n: 73, k: 2 }] }, src: 'Grade 2 · Hundreds, tens and ones · You Do 6: "Complete. 209 has ___ tens. 73 has ___ hundreds."' }]
  });

  // ======================================================================== qk_units2
  // two lines, each a number made of whole units (tens, hundreds ...): 100 = [] tens / 600 = [] tens (form 'eq'),
  // There are [] tens in 200. (form 'there'). params.u 10, 100 or 1,000. Tiers: the harder line (score: nonzero
  // digits, then how many places above the unit)
  var UT = [{ nz: 1, e: 1, simple: 1 }, { nz: 1, e: 2, simple: 1 }, { nz: 2, e: 1, simple: 1 }, { nz: 2, e: 2, simple: 1 }, { nz: 3, e: 3, simple: 1 }];
  function unitNum(r, u, nz, e) {   // a number of u's with nz nonzero digits, its top digit e places above u
    var n = 0; for (var j = e; j > e - nz; j--) n += ri(r, 1, 9) * P10(j);
    return n * u;
  }
  reg('qk_units2', {
    label: 'How many tens or hundreds in a number (2 lines)', grades: ['G2', 'G3', 'G4', 'G5'], defaults: {},
    tiers: function (P) {
      var u = P.u || 10, max = GMAX[P.grade];
      return UT.filter(function (t) { return 9 * P10(t.e) * u <= Math.max(max, 1000) || (t.nz === 1 && P10(t.e) * u <= max); }).map(function (t) { return Object.assign({}, t); });
    },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 1); },
    pick: function (r, t, P) {
      var u = P.u || 10, max = GMAX[P.grade];
      for (var tries = 0; tries < 400; tries++) {
        // line 1 is the easier one (the lesson starts with 100 = 10 tens), line 2 is at the tier
        var a = t.e === 1 ? (r() < 0.4 ? 10 * u : unitNum(r, u, 1, 1)) : unitNum(r, u, 1, t.e - 1 >= 1 ? ri(r, 1, t.e - 1) : 1);
        var b = unitNum(r, u, t.nz, t.e);
        if (t.e === 1 && t.nz === 1 && b === a) continue;
        if (a > max || b > max || a === b) continue;
        return { a: a, b: b };
      }
      throw new Error('qk_units2');
    },
    build: function (v, P) {
      var u = P.u || 10, k = nd(u) - 1, w = PLACE[k], nums = [v.a, v.b], ans = nums.map(function (x) { return fmt(x / u); });
      var frame = nums.map(function (x) { return P.form === 'there' ? 'There are [] ' + w + ' in ' + fmt(x) + '.' : fmt(x) + ' = [] ' + w; }).join('\n');
      var steps = [st('1 ' + K.PLACE1[k] + ' is ' + fmt(u) + '.', '1 ' + K.PLACE1[k] + ' = ' + fmt(u), 'How many groups of ' + fmt(u) + '?')];
      nums.forEach(function (x, i) { steps.push(st('Cover the digits to the right of the ' + w + '.', fmt(x) + ' = ' + ans[i] + ' ' + w, fmt(x) + ' ÷ ' + fmt(u) + ' = ' + ans[i] + '.')); });
      steps.push(st('Write the numbers of ' + w + '.', ans.join(', '), 'There are ' + ans[0] + ' and ' + ans[1] + ' ' + w + '.'));
      var dig = digitAt(v.b, k);
      return { prompt: 'Complete.', frame: frame, picture: '', ans: ans, join: ', ', steps: steps,
        mistake: 'Writing only the ' + w + ' digit (' + dig + ' for ' + fmt(v.b) + '). Every ' + K.PLACE1[k] + ' to the left counts too.', meta: { a: v.a, b: v.b, u: u } };
    },
    demo: [
      { label: 'G2, 100 and 600 in tens', params: { grade: 'G2', form: 'eq', u: 10, tier: 0 }, values: { a: 100, b: 600 }, src: 'Grade 2 · Hundreds · Exit ticket 1: "Complete. 100 = ___ tens. 600 = ___ tens."' },
      { label: 'G4, hundreds in 2,000 and 5,200', params: { grade: 'G4', form: 'there', u: 100, tier: 2 }, values: { a: 2000, b: 5200 }, src: 'Grade 4 · Powers of 10 · You Do 4: "There are ___ hundreds in 2,000. There are ___ hundreds in 5,200."' }]
  });

  // ======================================================================== qk_steps
  // form 'delta' (params.d, 50): 2 or 3 lines "50 more than 150 is []." / "50 less than 600 is []."
  // form 'ba' (K): 2 or 3 lines "Before 31: []" / "After 47: []" (params.q 'write': "Write the number before 44 and the
  // number after 32." for 2 lines). params.lines 2 or 3.
  var DTI = [{ kind: 0, simple: 1 }, { kind: 1, simple: 1 }, { kind: 2, simple: 1 }, { kind: 3, simple: 1 }];
  var BTI = [{ band: 0, cross: 0, simple: 1 }, { band: 1, cross: 0, simple: 1 }, { band: 1, cross: 1, simple: 1 }, { band: 2, cross: 1, simple: 1 }];
  reg('qk_steps', {
    label: 'More or less, before or after (lines)', grades: ['K', 'G1', 'G2', 'G3'], defaults: {},
    tiers: function (P) { return (P.form === 'ba' ? BTI : DTI).map(function (t) { return Object.assign({}, t); }); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : P.form === 'ba' ? 1 : 2); },
    pick: function (r, t, P) {
      var L = P.lines || (P.q === 'write' ? 2 : 3);
      if (P.q === 'write' && L !== 2) throw new Error('qk_steps: 2 lines');
      var crossOf = function (x) { return Math.floor(x.n / 10) !== Math.floor(x.m / 10); };
      for (var round = 0; round < 200; round++) {
        var out = [], tries;
        if (P.form === 'ba') {
          var lo = [1, 21, 51][t.band], hi = [19, 49, 99][t.band];
          for (tries = 0; tries < 200 && out.length < L; tries++) {
            var after = P.q === 'write' ? out.length === 1 : L === 3 && out.length === 2 && out[0].after === out[1].after ? !out[0].after : r() < 0.5;
            var n = ri(r, lo, hi), m = after ? n + 1 : n - 1, x = { n: n, m: m, after: after };
            if (m < 0 || m > 100) continue;
            if (!t.cross && crossOf(x)) continue;
            if (t.cross && out.length === 0 && !crossOf(x)) continue;
            if (out.some(function (y) { return y.n === n || y.m === m || y.n === m || y.m === n; })) continue;
            out.push(x);
          }
        } else {
          var d = P.d || 50, top = t.kind >= 2 ? 1000 : 500, unit = t.kind === 0 ? 100 : t.kind === 3 ? 10 : 50;
          for (tries = 0; tries < 200 && out.length < L; tries++) {
            var more = L > 1 && out.length === L - 1 && out.every(function (y) { return y.more; }) ? false : L > 1 && out.length === L - 1 && out.every(function (y) { return !y.more; }) ? true : r() < 0.6;
            var sv = unit * ri(r, 1, Math.floor(top / unit)), e = more ? sv + d : sv - d;
            if (e <= 0 || e > top) continue;
            if (t.kind === 3 && sv % 50 === 0) continue;
            if (out.some(function (y) { return y.s === sv || y.e === e; })) continue;
            out.push({ s: sv, e: e, more: more });
          }
          if (out.length === L && t.kind === 2 && !out.some(function (y) { return Math.max(y.s, y.e) > 500; })) continue;
          if (out.length === L && t.kind === 1 && out.every(function (y) { return y.s % 100 === 0; })) continue;
        }
        if (out.length === L) return { lines: out };
      }
      throw new Error('qk_steps: no lines');
    },
    build: function (v, P) {
      var ans, frame, steps = [];
      if (P.form === 'ba') {
        ans = v.lines.map(function (x) { return String(x.m); });
        frame = v.lines.map(function (x) { return (x.after ? 'After ' : 'Before ') + x.n + ': []'; }).join('\n');
        steps.push(st('Before means 1 less. After means 1 more.', 'before: − 1 · after: + 1', 'Count back 1 for before. Count on 1 for after.'));
        v.lines.forEach(function (x) { steps.push(st((x.after ? 'Count on 1 from ' : 'Count back 1 from ') + x.n + '.', (x.after ? 'after ' : 'before ') + x.n + ' is ' + x.m, x.n + ', ' + x.m + '.')); });
        steps.push(st('Write the numbers.', ans.join(', '), 'The numbers are ' + ans.join(', ') + '.'));
        var q = P.q === 'write' ? 'Write the number ' + (v.lines[0].after ? 'after ' : 'before ') + v.lines[0].n + ' and the number ' + (v.lines[1].after ? 'after ' : 'before ') + v.lines[1].n + '.' : 'Fill in the numbers.';
        var cr = v.lines.find(function (x) { return Math.floor(x.n / 10) !== Math.floor(x.m / 10); });
        return { prompt: q, frame: frame, picture: '', ans: ans, join: ', ', steps: steps.slice(0, 6),
          mistake: cr ? (cr.after ? 'Writing ' + (cr.n + 1 - 10) + ' after ' + cr.n + ': after 9 ones comes the next ten.' : 'Writing ' + (cr.n + 9) + ' before ' + cr.n + ': before the ten comes 9 ones.') : 'Counting the wrong way: before is 1 less, after is 1 more.', meta: { lines: v.lines } };
      }
      var d = P.d || 50;
      ans = v.lines.map(function (x) { return fmt(x.e); });
      frame = v.lines.map(function (x) { return fmt(d) + (x.more ? ' more than ' : ' less than ') + fmt(x.s) + ' is [].'; }).join('\n');
      steps.push(st('More means add. Less means subtract.', '+ ' + fmt(d) + ' · − ' + fmt(d), 'Count on or back in ' + fmt(d) + 's.'));
      v.lines.forEach(function (x) { steps.push(st(fmt(x.s) + (x.more ? ' + ' : ' − ') + fmt(d) + '.', fmt(x.s) + (x.more ? ' + ' : ' − ') + fmt(d) + ' = ' + fmt(x.e), fmt(x.s) + ', then ' + fmt(x.e) + '.')); });
      steps.push(st('Write the answers.', ans.join(', '), 'The answers are ' + ans.join(', ') + '.'));
      return { prompt: 'Complete.', frame: frame, picture: '', ans: ans, join: ', ', steps: steps.slice(0, 6),
        mistake: 'Adding or taking away ' + fmt(d / 10 >= 1 && d % 10 === 0 ? d / 10 : d * 10) + ', not ' + fmt(d) + ', or counting the wrong way.', meta: { lines: v.lines, d: d } };
    },
    demo: [
      { label: 'G2, 50 more and 50 less', params: { grade: 'G2', form: 'delta', d: 50, lines: 3, tier: 2 }, values: { lines: [{ s: 150, e: 200, more: true }, { s: 350, e: 400, more: true }, { s: 600, e: 550, more: false }] }, src: 'Grade 2 · Count in 50s · You Do 5: "Complete. 50 more than 150 is ___. 50 more than 350 is ___. 50 less than 600 is ___."' },
      { label: 'K, before and after', params: { grade: 'K', form: 'ba', lines: 3, tier: 2 }, values: { lines: [{ n: 31, m: 30, after: false }, { n: 47, m: 48, after: true }, { n: 39, m: 40, after: true }] }, src: 'KG · Count from 20 to 50 · You Do 7: "Fill in the numbers. Before 31: ___ After 47: ___ After 39: ___"' }]
  });

  // ======================================================================== qk_count
  // form 'list': 10, 20, 30, [], [] (params.step; params.blanks 1 or 2; params.given how many shown, 2 to 4;
  //   params.sep ', ' or ' · '; params.q 'count' "Count in 10s." / 'tens' "Count in tens." / 'up' "The numbers go up
  //   by 100. Complete." / 'none' "Complete.")
  // form 'both': "Count in 10s from 37, forwards and backwards." 37, [], [], [] / 37, [], [], []
  // form 'track' (K, G1): a track of 6, the first 3 shown, the last 3 empty; params.dir 'on' or 'back'; params.q 'name'
  //   (Amir counts forwards from 50. Fill the 3 empty boxes.), 'from' (Count backwards from 75.), 'track' (Count
  //   backwards. Complete the track.)
  var CT = [{ off: 0, from1: 1, cross: 0, simple: 1 }, { off: 0, from1: 0, cross: 0, simple: 1 }, { off: 1, from1: 0, cross: 0, simple: 1 }, { off: 1, from1: 0, cross: 1, simple: 1 }];
  var TT = [{ band: 0, ten: 0, pass: 0, simple: 1 }, { band: 1, ten: 0, pass: 0, simple: 1 }, { band: 1, ten: 1, pass: 0, simple: 1 }, { band: 1, ten: 1, pass: 1, simple: 1 }];
  var STEPW = { 2: 'twos', 5: 'fives', 10: 'tens', 100: 'hundreds' };
  function seqOf(a, s, len) { var out = []; for (var i = 0; i < len; i++) out.push(a + i * s); return out; }
  var countDef = {
    label: 'Count in steps: write the next numbers', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'], defaults: {},
    tiers: function (P) { return keep(P.form === 'track' ? 'qk_track' : 'qk_count', (P.form === 'track' ? TT : CT).map(function (t) { return Object.assign({}, t); }), P); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 1); },
    pick: function (r, t, P) {
      var max = GMAX[P.grade], s = P.step || (P.form === 'track' ? 1 : 10);
      if (P.form === 'track') {
        if (P.grade !== 'K' && P.grade !== 'G1') throw new Error('qk_count: track is K and G1');
        var back = P.dir === 'back', lo = t.band === 0 ? 1 : Math.max(21, P.lo || 21), hi = t.band === 0 ? 20 : max;   // params.lo: the lesson's range (50 to 100)
        for (var tries = 0; tries < 600; tries++) {
          var a = ri(r, lo, hi), seq = seqOf(a, back ? -1 : 1, 6);
          if (Math.min.apply(null, seq) < (t.band === 0 ? 0 : lo) || Math.max.apply(null, seq) > hi) continue;
          var tens = seq.map(function (x, i) { return i > 0 && x % 10 === (back ? 9 : 0) ? i : -1; }).filter(function (i) { return i > 0; });
          // ten: the count reaches a new ten inside the 3 empty boxes; pass: it goes on past it (more boxes after)
          var tenIn = back ? seq.slice(3).some(function (x) { return x % 10 === 0; }) : tens.some(function (i) { return i >= 3; });
          var cross = seq.some(function (x, i) { return i > 0 && Math.floor(x / 10) !== Math.floor(seq[i - 1] / 10); });
          var passes = back ? seq.slice(3, 5).some(function (x) { return x % 10 === 0; }) : tens.some(function (i) { return i >= 3 && i <= 4; });
          if (t.band === 0) { if (cross || seq.some(function (x) { return x % 10 === 0 && x > 0; })) continue; }
          else if (!t.ten) { if (cross || tenIn || seq.slice(1).some(function (x) { return x % 10 === 0; })) continue; }
          else if (!t.pass) { if (!tenIn || passes) continue; if (back ? seq[5] % 10 !== 0 : seq[5] % 10 !== 0) continue; }
          else { if (!passes) continue; }
          if (!t.ten && seq.slice(3).some(function (x) { return x % 10 === 0 && x !== seq[0]; })) continue;
          return { seq: seq, back: back, name: K.storyName(r) };
        }
        throw new Error('qk_count: track');
      }
      var given = P.given || 3, blanks = P.blanks || 2, len = given + blanks, big = s * 10;
      for (tries = 0; tries < 600; tries++) {
        var start;
        if (t.from1) start = s * ri(r, 1, 2);   // from the step, or the next one: 10, 20, 30 or 20, 30, 40
        else if (!t.off) start = s * ri(r, 3, Math.min(99, Math.floor(max / s)));   // 100s: to 9,900, a step up from 100, 200 (audit, 22 Dec)
        else start = s * ri(r, 1, Math.floor(max / s)) + (s >= 10 ? (s / 10) * ri(r, 1, 9) + (s >= 100 && r() < 0.5 ? (s / 100) * ri(r, 1, 9) : 0) : ri(r, 1, s - 1));
        if (t.off && s === 1) throw new Error('qk_count: step 1 has no offset');
        if (P.form === 'both') {
          var up = seqOf(start, s, 4), down = seqOf(start, -s, 4);
          if (up[3] > max || down[3] < 0) continue;
          var cb = function (q) { return q.some(function (x, i) { return i > 0 && Math.floor(x / big) !== Math.floor(q[i - 1] / big); }); };
          if (!!t.cross !== (cb(up) || cb(down))) continue;
          if (t.from1 && down[3] < 0) continue;
          return { start: start, up: up, down: down };
        }
        var sq = seqOf(start, s, len);
        if (sq[len - 1] > max) continue;
        var cr = sq.some(function (x, i) { return i > 0 && Math.floor(x / big) !== Math.floor(sq[i - 1] / big); });
        if (t.off && !!t.cross !== cr) continue;
        return { seq: sq, given: given };
      }
      throw new Error('qk_count: list');
    },
    build: function (v, P) {
      var s = P.step || (P.form === 'track' ? 1 : 10), ans, steps;
      if (P.form === 'track') {
        var cells = v.seq.map(function (x, i) { return i < 3 ? x : null; }), way = v.back ? 'backwards' : 'forwards';
        ans = v.seq.slice(3).map(String);
        var q = P.q === 'name' ? v.name + ' counts ' + way + ' from ' + v.seq[0] + '. Fill the 3 empty boxes.' : P.q === 'track' ? 'Count ' + way + '. Complete the track.' : 'Count ' + way + ' from ' + v.seq[0] + '.';
        steps = [st('Read the numbers.', v.seq.slice(0, 3).join(', '), 'The numbers get ' + (v.back ? 'smaller' : 'bigger') + ': 1 ' + (v.back ? 'less' : 'more') + ' each time.'),
          st('Say the number ' + (v.back ? 'before ' : 'after ') + v.seq[2] + '.', String(v.seq[3]), (v.back ? 'Before ' : 'After ') + v.seq[2] + ' comes ' + v.seq[3] + '.'),
          st('Keep counting ' + way + '.', ans.join(', '), 'Write ' + ans.join(', ') + '.')];
        var tenB = v.seq.slice(3).find(function (x) { return v.back ? x % 10 === 9 : x % 10 === 0; });
        var tenAt = v.back ? v.seq.slice(3).find(function (x) { return x % 10 === 0 && x > 0; }) : null;
        if (v.back && tenB == null && tenAt != null) {
          return { prompt: q, frame: '', picture: K.track(cells), ans: ans, join: ', ', steps: steps,
            mistake: 'Writing ' + (tenAt - 10) + ' after ' + (tenAt + 1) + ': the tens digit stays ' + (tenAt / 10) + ' down to ' + tenAt + '.', meta: { seq: v.seq, back: v.back } };
        }
        return { prompt: q, frame: '', picture: K.track(cells), ans: ans, join: ', ', steps: steps,
          mistake: tenB != null ? (v.back ? 'Writing ' + (tenB + 10) + ' after ' + (tenB + 1) + ': before a ten comes 9 ones.' : 'Writing ' + (tenB - 10) + ' or ' + (tenB - 1) + '0 after ' + (tenB - 1) + ': after 9 comes the next ten.') : 'Counting the wrong way: ' + (v.back ? 'backwards is 1 less each time.' : 'forwards is 1 more each time.'),
          meta: { seq: v.seq, back: v.back } };
      }
      if (P.form === 'both') {
        ans = v.up.slice(1).concat(v.down.slice(1)).map(fmt);
        steps = [st('Forwards: add ' + fmt(s) + ' each time.', v.up.map(fmt).join(', '), 'Only the ' + PLACE[nd(s) - 1] + ' digit goes up.'),
          st('Backwards: take away ' + fmt(s) + ' each time.', v.down.map(fmt).join(', '), 'Now the ' + PLACE[nd(s) - 1] + ' digit goes down.'),
          st('Write the numbers.', ans.join(', '), 'The ' + PLACE[0] + ' digit stays the same.')];
        return { prompt: 'Count in ' + fmt(s) + 's from ' + fmt(v.start) + ', forwards and backwards.', frame: fmt(v.start) + ', [], [], []\n' + fmt(v.start) + ', [], [], []', picture: '', ans: ans, join: ', ', steps: steps,
          mistake: 'Counting in 1s (' + fmt(v.start + 1) + ', ' + fmt(v.start + 2) + '), not in ' + fmt(s) + 's.', meta: { up: v.up, down: v.down, s: s } };
      }
      var sep = P.sep || ', ', shown = v.seq.slice(0, v.given).map(fmt);
      ans = v.seq.slice(v.given).map(fmt);
      var prompt = P.q === 'tens' && STEPW[s] ? 'Count in ' + STEPW[s] + '.' : P.q === 'up' ? 'The numbers go up by ' + fmt(s) + '. Complete.' : P.q === 'none' ? 'Complete.' : 'Count in ' + fmt(s) + 's.';
      steps = [st('Find the step.', '+ ' + fmt(s) + ' each time', shown[0] + ', then ' + shown[1] + ': ' + fmt(s) + ' more.'),
        st('Add ' + fmt(s) + ' to ' + shown[shown.length - 1] + '.', shown[shown.length - 1] + ' + ' + fmt(s) + ' = ' + ans[0], 'Only the ' + PLACE[nd(s) - 1] + ' digit goes up, unless it passes 9.')];
      if (ans.length > 1) steps.push(st('Add ' + fmt(s) + ' again.', ans[0] + ' + ' + fmt(s) + ' = ' + ans[1], 'Keep adding ' + fmt(s) + '.'));
      steps.push(st('Write the numbers.', ans.join(', '), 'The missing number' + (ans.length > 1 ? 's are ' + ans.join(' and ') : ' is ' + ans[0]) + '.'));
      return { prompt: prompt, frame: shown.join(sep) + sep + ans.map(function () { return '[]'; }).join(sep), picture: '', ans: ans, join: ', ', steps: steps,
        mistake: 'Adding 1 or 10 in the wrong place, not ' + fmt(s) + '.', meta: { seq: v.seq, s: s } };
    },
    demo: [
      { label: 'G1, count in tens', params: { grade: 'G1', form: 'list', step: 10, q: 'tens', tier: 0 }, values: { seq: [10, 20, 30, 40, 50], given: 3 }, src: 'Grade 1 · Recognise tens and ones · Check 2: "Count in tens. 10, 20, 30, ___, ___"' },
      { label: 'G4, up by 100', params: { grade: 'G4', form: 'list', step: 100, q: 'up', sep: ' · ', given: 2, tier: 2 }, values: { seq: [45320, 45420, 45520, 45620], given: 2 }, src: 'Grade 4 · 10, 100, 1,000 more or less · We Do 2: "The numbers go up by 100. Complete. 45,320 · 45,420 · ___ · ___"' },
      { label: 'G1, 10s from 37 both ways', params: { grade: 'G1', form: 'both', step: 10, tier: 2 }, values: { start: 37, up: [37, 47, 57, 67], down: [37, 27, 17, 7] }, src: 'Grade 1 · Count in 2s, 5s and 10s · You Do 9: "Count in 10s from 37, forwards and backwards."' }]
  };
  // the list forms (boxes in the line) and the track (a picture, boxes below) are 2 types: they are drawn 2 ways
  function withForm(def, form, extra) {
    var f = function (P) { return Object.assign({}, P, { form: form === 'track' ? 'track' : P.form === 'both' ? 'both' : 'list' }); };
    return Object.assign({}, def, extra, {
      tiers: function (P) { return def.tiers(f(P)); }, defaultTier: function (P, list) { return def.defaultTier(f(P), list); },
      pick: function (r, t, P) { return def.pick(r, t, f(P)); }, build: function (v, P) { return def.build(v, f(P)); } });
  }
  reg('qk_count', withForm(countDef, 'list', {}));
  reg('qk_track', withForm(countDef, 'track', { label: 'Count on or back: fill the number track', grades: ['K', 'G1'],
    demo: [{ label: 'K, count backwards from 85', params: { grade: 'K', dir: 'back', q: 'name', tier: 2 }, values: { seq: [85, 84, 83, 82, 81, 80], back: true, name: 'Aisha' }, src: 'KG · Count from 50 to 100 · You Do 2: "Aisha counts backwards from 85. Fill the 3 empty boxes."' },
      { label: 'K, count forwards from 50', params: { grade: 'K', dir: 'on', q: 'name', tier: 1 }, values: { seq: [50, 51, 52, 53, 54, 55], back: false, name: 'Amir' }, src: 'KG · Count from 50 to 100 · You Do 1: "Amir counts forwards from 50. Fill the 3 empty boxes."' }] }));

  // ======================================================================== qk_between
  // exactly 2 whole numbers fit between a and a + 3. params.q 'riddle' ("I am greater than 32 and less than 35."),
  // 'name' (Salma's number is greater than 43. It is less than 46.), 'cubes' (Hamad has more than 3 cubes ...)
  var BT = [{ lo: 0, hi: 2, cross: 0, simple: 1 }, { lo: 3, hi: 7, cross: 0, simple: 1 }, { lo: 10, hi: 17, cross: 0, simple: 1 }, { lo: 20, hi: 50, cross: 0, simple: 1 }, { lo: 20, hi: 50, cross: 1, simple: 1 }, { lo: 51, hi: 97, cross: 1, simple: 1 }, { lo: 98, hi: 117, cross: 0, simple: 1 }];
  reg('qk_between', {
    label: 'The 2 numbers between', grades: ['K', 'G1'], defaults: {},
    tiers: function (P) { return BT.filter(function (t) { return t.lo + 3 <= GMAX[P.grade]; }).map(function (t) { return Object.assign({}, t); }); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 3); },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 400; tries++) {
        var a = ri(r, t.lo, Math.min(t.hi, GMAX[P.grade] - 3)), b = a + 3;
        var cr = Math.floor((a + 1) / 10) !== Math.floor((a + 2) / 10) || (a + 1) % 10 === 0 || (a + 2) % 10 === 0;
        if (t.lo >= 10 && !!t.cross !== cr) continue;
        if (t.lo === 98 && a < 98) continue;
        var names = shuffle(r, K.NAMES.slice()).slice(0, 3);
        return { a: a, b: b, names: names };
      }
      throw new Error('qk_between');
    },
    build: function (v, P) {
      var a = v.a, b = v.b, n1 = a + 1, n2 = a + 2, q = P.q || 'riddle', story = '', prompt, frame, nm = v.names;
      if (q === 'name') {
        story = nm[0] + '\u2019s number is ' + a + '. ' + nm[1] + '\u2019s number is ' + b + '. ' + nm[2] + '\u2019s number is greater than ' + a + '. It is less than ' + b + '.';
        prompt = 'What can ' + nm[2] + '\u2019s number be?'; frame = nm[2] + '\u2019s number can be [] or [].';
      } else if (q === 'cubes') {
        story = nm[0] + ' has more than ' + a + ' cubes. ' + nm[0] + ' has fewer than ' + b + ' cubes.';
        prompt = 'How many cubes could ' + nm[0] + ' have?'; frame = nm[0] + ' could have [] or [] cubes.';
      } else { prompt = '\u201cI am greater than ' + a + ' and less than ' + b + '.\u201d Write the numbers I could be.'; frame = 'I could be [] or [].'; }
      var steps = [st('Count on from ' + a + '.', a + ', ' + n1 + ', ' + n2 + ', ' + b, 'Say the numbers from ' + a + ' to ' + b + '.'),
        st('Leave out ' + a + ' and ' + b + '.', 'between: ' + n1 + ' and ' + n2, a + ' and ' + b + ' do not fit: not greater, not less.'),
        st('Write the 2 numbers.', n1 + ', ' + n2, 'It can be ' + n1 + ' or ' + n2 + '.')];
      return { story: story, prompt: prompt, frame: frame, picture: '', ans: [String(n1), String(n2)], join: ', ', steps: steps,
        mistake: 'Writing ' + a + ' or ' + b + '. The number must be greater than ' + a + ' and less than ' + b + '.', meta: { a: a, b: b } };
    },
    demo: [
      { label: 'G1, greater than 32 and less than 35', params: { grade: 'G1', q: 'riddle', tier: 2 }, values: { a: 32, b: 35, names: ['Omar', 'Noor', 'Ali'] }, src: 'Grade 1 · Compare numbers · You Do 9: "I am greater than 32 and less than 35." Write the numbers I could be.' },
      { label: 'K, more than 3 and fewer than 6 cubes', params: { grade: 'K', q: 'cubes', tier: 0 }, values: { a: 3, b: 6, names: ['Hamad', 'Noor', 'Ali'] }, src: 'KG · Fewer, more, same · You Do 8: "Hamad has more than 3 cubes. Hamad has fewer than 6 cubes. How many cubes could Hamad have?"' }]
  });

  // ======================================================================== qk_times10
  // form 'times': What is 10 times 600? 10 x 600 = [] (10 first, as the lesson writes it)
  // form 'ratio': What is 700 / 70? (the answer is 10, or 100 at the top tier)
  var XT = [{ D: 1, nz: 1, simple: 1 }, { D: 2, nz: 1, simple: 1 }, { D: 2, nz: 2, simple: 1 }, { D: 3, nz: 1, simple: 1 }, { D: 3, nz: 2, simple: 1 }, { D: 4, nz: 2, simple: 1 }];
  var RT = [{ D: 2, nz: 1, f: 10, simple: 1 }, { D: 3, nz: 1, f: 10, simple: 1 }, { D: 4, nz: 1, f: 10, simple: 1 }, { D: 4, nz: 2, f: 10, simple: 1 }, { D: 4, nz: 1, f: 100, simple: 1 }];
  reg('qk_times10', {
    label: '10 times a number; a number divided by a tenth of it', grades: ['G3', 'G4', 'G5'], defaults: {},
    tiers: function (P) { return (P.form === 'ratio' ? RT : XT).filter(function (t) { return P.grade !== 'G3' || t.D <= 3 || P.form === 'ratio'; }).map(function (t) { return Object.assign({}, t); }); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : P.form === 'ratio' ? 1 : 3); },
    pick: function (r, t, P) {
      var n = ri(r, 1, 9) * P10(t.D - 1);
      if (t.nz === 2) n += ri(r, 1, 9) * P10(t.D - 2);
      return t.f ? { n: n, f: t.f } : { n: n };
    },
    build: function (v, P) {
      var n = v.n;
      if (P.form === 'ratio') {
        var f = v.f || 10, m = n / f;
        return { prompt: 'What is ' + fmt(n) + ' ÷ ' + fmt(m) + '?', frame: fmt(n) + ' ÷ ' + fmt(m) + ' = []', picture: '', ans: [fmt(f)],
          steps: [st('Compare the two numbers.', fmt(m) + ' × ' + fmt(f) + ' = ' + fmt(n), 'How many ' + fmt(m) + 's make ' + fmt(n) + '?'),
            st('Each digit moves ' + (f === 10 ? '1 place' : '2 places') + '.', fmt(n) + ' is ' + fmt(f) + ' times ' + fmt(m), 'Count the places the digits move.'),
            st(fmt(n) + ' ÷ ' + fmt(m) + ' = ' + fmt(f) + '.', fmt(f), 'So the answer is ' + fmt(f) + '.')],
          mistake: 'Writing 1 because the digits are the same. ' + fmt(n) + ' is ' + fmt(f) + ' times ' + fmt(m) + '.', meta: { n: n, m: m, f: f } };
      }
      var a = 10 * n;
      return { prompt: 'What is 10 times ' + fmt(n) + '?', frame: '10 × ' + fmt(n) + ' = []', picture: '', ans: [fmt(a)],
        steps: [st('10 times is the same as × 10.', '10 × ' + fmt(n) + ' = ' + fmt(n) + ' × 10', 'The order does not change the answer.'),
          st('Each digit moves 1 place left.', fmt(n) + ' → ' + fmt(a), 'Put a 0 in the ones place.'),
          st('10 × ' + fmt(n) + ' = ' + fmt(a) + '.', fmt(a), 'So the answer is ' + fmt(a) + '.')],
        mistake: 'Adding 10 (' + fmt(n + 10) + ') instead of multiplying by 10.', meta: { n: n } };
    },
    demo: [
      { label: 'G4, 10 times 600', params: { grade: 'G4', form: 'times', tier: 3 }, values: { n: 600 }, src: 'Grade 4 · Place value: 10 times and one tenth · We Do 3: "What is 10 times 600? 10 × 600 = ___"' },
      { label: 'G4, 700 ÷ 70', params: { grade: 'G4', form: 'ratio', tier: 1 }, values: { n: 700, f: 10 }, src: 'Grade 4 · Place value: 10 times and one tenth · I Do 3: "What is 700 ÷ 70?"' }]
  });

  // ======================================================================== qk_tens
  // K: a number of whole tens. form 'both': 20 is [] tens. / 20 is [] ones. (the 20 is on the page by design: leak
  // 'joined', the answer pair is not); 'num': 2 tens. Write the number. []
  var TN = [{ lo: 1, hi: 1, simple: 1 }, { lo: 2, hi: 4, simple: 1 }, { lo: 5, hi: 7, simple: 1 }, { lo: 8, hi: 9, simple: 1 }];
  reg('qk_tens', {
    label: 'Whole tens: tens and ones', grades: ['K', 'G1'], defaults: {},
    tiers: function () { return TN.map(function (t) { return Object.assign({}, t); }); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 1); },
    pick: function (r, t) { return { c: ri(r, t.lo, t.hi), ctx: Math.floor(r() * 1e9) }; },
    build: function (v, P) {
      var c = v.c, n = 10 * c, tw = c === 1 ? 'ten' : 'tens', form = P.form || 'both';
      if (form === 'num') {
        return { prompt: c + ' ' + tw + '. Write the number.', frame: '[]', picture: '', ans: [String(n)],
          steps: [st('Count in tens.', Array.apply(null, Array(c)).map(function (x, i) { return 10 * (i + 1); }).join(', '), 'Say one ten for each.'), st(c + ' ' + tw + ' is ' + n + '.', String(n), 'Write ' + n + '.')],
          mistake: 'Writing ' + c + ', the number of tens, not the number.', meta: { c: c } };
      }
      var ans = [String(c), String(n)], frame = n + ' is [] tens.\n' + n + ' is [] ones.';
      var steps = [st('Count in tens to ' + n + '.', Array.apply(null, Array(c)).map(function (x, i) { return 10 * (i + 1); }).join(', '), 'How many tens?'),
        st('Each ten is 10 ones.', c + ' ' + tw + ' = ' + n + ' ones', n + ' ones make ' + c + ' ' + tw + '.'),
        st('Write the numbers.', ans.join(', '), 'The answer' + (ans.length > 1 ? 's are ' + ans.join(' and ') : ' is ' + ans[0]) + '.')];
      return { prompt: 'Complete the sentences.', frame: frame, picture: '', ans: ans, join: ', ', leak: 'joined', steps: steps,
        mistake: 'Writing ' + c + (c === 1 ? ' one' : ' ones') + ': every ten is 10 ones.', meta: { c: c } };
    },
    demo: [
      { label: 'K, 20 is [] tens', params: { grade: 'K', form: 'both', tier: 1 }, values: { c: 2, ctx: 1 }, src: 'KG · Understand 20 · I Do 2: "Complete the sentences. 20 is ___ tens. 20 is ___ ones."' }]
  });


  // ======================================================================== qk_change
  // more or less, then circle the digit (place) that changes (choices.boxes: the row to circle, then the box).
  // params.delta 1, 10, 100, 1,000; params.dir 'more' or 'less'; params.q 'what' ("What is 100 more than 718? Circle
  // the digit that changes." 100 more: []), 'complete' ("Complete. Circle the digit that changes." [] is 1 less than
  // 699.), 'find' ("Find 1,256 − 100. Circle the place that changes." 1,256 − 100 = []); params.order 'up' (ones
  // first, as the Grade 2 lessons) or 'down'. No exchange: only the digit in the delta's place changes.
  reg('qk_change', {
    label: 'More or less: circle the digit that changes', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'], defaults: {},
    tiers: function (P) {
      var k = nd(P.delta || 1) - 1, max = GMAX[P.grade], out = [];
      if (k === 0) out.push({ D: 2, lo: 11, hi: 19, simple: 1 }, { D: 2, lo: 21, hi: 49, simple: 1 }, { D: 2, lo: 51, hi: 99, simple: 1 });
      if (k > 0) out.push({ D: Math.max(3, k + 1), round: 1, simple: 1 });   // round: 0s below the place (700 + 100)
      for (var D = Math.max(3, k + 1); D <= Math.min(nd(max), 7); D++) out.push({ D: D, z: 0, simple: 1 }, { D: D, z: 1, simple: 1 });   // z: a 0 digit inside
      return keep('qk_change', out, P);
    },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 1); },
    pick: function (r, t, P) {
      var d = P.delta || 1, k = nd(d) - 1, more = P.dir !== 'less', max = GMAX[P.grade];
      for (var tries = 0; tries < 400; tries++) {
        var n = t.lo ? ri(r, t.lo, t.hi) : ri(r, P10(t.D - 1), Math.min(P10(t.D) - 1, max)), dk;
        if (t.round) n = n - n % d;
        dk = digitAt(n, k);
        if (more ? dk === 9 : dk === 0) continue;          // no exchange: one digit changes
        if (k > 0 && !!t.round !== (n % d === 0)) continue;
        if (t.D >= 3 && !t.round && !!t.z !== /0/.test(String(n))) continue;
        var m = more ? n + d : n - d;
        if (m > max || nd(m) !== nd(n)) continue;
        return { n: n, m: m };
      }
      throw new Error('qk_change');
    },
    build: function (v, P) {
      var d = P.delta || 1, k = nd(d) - 1, more = P.dir !== 'less', D = nd(v.n), q = P.q || 'what';
      var places = []; for (var j = 0; j < Math.min(D, 4); j++) places.push(j);
      if (places.indexOf(k) < 0) places = [k - 3, k - 2, k - 1, k].filter(function (j) { return j >= 0; });
      if (P.order !== 'up') places.reverse();
      var items = places.map(function (j) { return PLACE[j]; }), right = places.indexOf(k);
      var why = places.map(function (j) { return j === k ? '' : 'the ' + PLACE[j] + ' digit stays ' + digitAt(v.n, j) + ': only the ' + PLACE[k] + ' change'; });
      var word = more ? ' more' : ' less', sign = more ? ' + ' : ' − ', calc = fmt(v.n) + sign + fmt(d) + ' = ' + fmt(v.m);
      var prompt, frame;
      if (q === 'find') { prompt = 'Find ' + fmt(v.n) + sign + fmt(d) + '. Circle the place that changes.'; frame = fmt(v.n) + sign + fmt(d) + ' = []'; }
      else if (q === 'complete') { prompt = 'Complete. Circle the digit that changes.'; frame = '[] is ' + fmt(d) + word + ' than ' + fmt(v.n) + '.'; }
      else { prompt = 'What is ' + fmt(d) + word + ' than ' + fmt(v.n) + '? Circle the digit that changes.'; frame = fmt(d) + word + ': []'; }
      var steps = [st(fmt(d) + ' is 1 ' + K.PLACE1[k] + '.', fmt(d) + ' = 1 ' + K.PLACE1[k], 'Only the ' + PLACE[k] + ' place changes.'),
        st((more ? 'Add 1 to the ' : 'Take 1 from the ') + PLACE[k] + ' digit.', digitAt(v.n, k) + ' → ' + digitAt(v.m, k), 'The other digits stay the same.'),
        st('Write the number. Circle ' + PLACE[k] + '.', PLACE[k] + '; ' + fmt(v.m), calc + '. The ' + PLACE[k] + ' digit changes.')];
      return { prompt: prompt, frame: frame, picture: '', focus: '', ans: [fmt(v.m)],
        choices: { style: 'circle', items: items, right: right, why: why, boxes: true }, steps: steps,
        mistake: items.filter(function (x, i) { return i !== right; }).map(function (x) { return x + ' = ' + why[items.indexOf(x)]; }).join('; ') + '.',
        meta: { n: v.n, m: v.m, d: d } };
    },
    demo: [
      { label: 'G2, 100 more than 718', params: { grade: 'G2', delta: 100, dir: 'more', q: 'what', order: 'up', tier: 1 }, values: { n: 718, m: 818 }, src: 'Grade 2 · Find 1, 10 or 100 more or less · You Do 6: "What is 100 more than 718? Circle the digit that changes."' },
      { label: 'G4, 1,256 − 100', params: { grade: 'G4', delta: 100, dir: 'less', q: 'find', tier: 3 }, values: { n: 1256, m: 1156 }, src: 'Grade 4 · Numbers to 10,000 · Exit ticket 2: "Find 1,256 − 100. Circle the place that changes."' }]
  });

  // ======================================================================== qk_jumps
  // K: How many jumps from 8 to 5? [] jumps. A number line 0 to 10 with 0, 10 and the two numbers labelled.
  // Tiers: forwards 2 jumps, 3 jumps, 4 or 5 jumps; backwards 2 or 3, 4 to 6.
  var JT = [{ back: 0, lo: 2, hi: 2, simple: 1 }, { back: 0, lo: 3, hi: 3, simple: 1 }, { back: 0, lo: 4, hi: 5, simple: 1 }, { back: 1, lo: 2, hi: 3, simple: 1 }, { back: 1, lo: 4, hi: 6, simple: 1 }];
  reg('qk_jumps', {
    label: 'Number line: how many jumps', grades: ['K', 'G1'], defaults: {},
    tiers: function (P) { return JT.map(function (t) { return Object.assign({}, t); }); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 1); },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 400; tries++) {
        var j = ri(r, t.lo, t.hi), a = ri(r, 0, 10), b = t.back ? a - j : a + j;
        if (b < 0 || b > 10 || j === a || j === b || a === 0 && !t.back) continue;   // the answer is not a number on the page
        return { a: a, b: b };
      }
      throw new Error('qk_jumps');
    },
    build: function (v, P) {
      var j = Math.abs(v.b - v.a), back = v.b < v.a, labels = [0, 10, v.a, v.b].filter(function (x, i, s) { return s.indexOf(x) === i; });
      var steps = [st('Put your finger on ' + v.a + '.', 'start at ' + v.a, 'Find ' + v.a + ' on the line.'),
        st('Jump ' + (back ? 'back' : 'on') + ' to ' + v.b + ', 1 at a time.', (back ? 'back ' : 'on ') + 'to ' + v.b, 'Each jump goes to the next mark.'),
        st('Count the jumps.', j + ' jumps', 'From ' + v.a + ' to ' + v.b + ' is ' + j + ' jumps.')];
      return { prompt: 'How many jumps from ' + v.a + ' to ' + v.b + '?', frame: '[] jumps', picture: K.numberLine(0, 1, 10, labels, null), ans: [String(j)], steps: steps,
        mistake: (j + 1) + ' = counted the numbers, not the jumps.', meta: { a: v.a, b: v.b, max: 10 } };
    },
    demo: [
      { label: 'K, from 8 to 5', params: { grade: 'K', tier: 3 }, values: { a: 8, b: 5 }, src: 'KG · The number line · I Do 2: "How many jumps from 8 to 5?"' },
      { label: 'K, from 1 to 5', params: { grade: 'K', tier: 2 }, values: { a: 1, b: 5 }, src: 'KG · The number line · You Do 6: "How many jumps from 1 to 5?"' }]
  });

  // ======================================================================== qk_teen
  // K: Complete the number sentence. Ten frames show a teen number; 10 + [] = [] (the ones, then the number).
  // Tiers: 11 to 13, 14 to 16, 17 to 19, 20 (two full frames).
  var ET = [{ lo: 11, hi: 13, simple: 1 }, { lo: 14, hi: 16, simple: 1 }, { lo: 17, hi: 19, simple: 1 }, { lo: 20, hi: 20, simple: 1 }];
  reg('qk_teen', {
    label: 'Teen numbers: 10 and some more', grades: ['K', 'G1'], defaults: {},
    tiers: function (P) { return ET.map(function (t) { return Object.assign({}, t); }); },
    defaultTier: function (P, list) { return clampTier(list, P.tier != null ? P.tier : 1); },
    pick: function (r, t, P) { return { n: ri(r, t.lo, t.hi) }; },
    build: function (v, P) {
      var o = v.n - 10;
      var steps = [st('Count the full ten frame.', '10', 'A full ten frame is 10.'),
        st('Count the counters in the next frame.', String(o), 'There ' + (o === 1 ? 'is 1 more' : 'are ' + o + ' more') + '.'),
        st('Write the number sentence.', '10 + ' + o + ' = ' + v.n, '10 and ' + o + ' make ' + v.n + '.')];
      return { prompt: 'Complete the number sentence.', frame: '10 + [] = []', picture: K.tenFrames(v.n, 'counters', 34), ans: [String(o), String(v.n)], join: ', ', leak: 'joined', steps: steps,
        mistake: o === 10 ? 'Writing 0 in the first box: the second full frame is 10 more.' : (o + 1) + ' = counted 1 too many in the second frame.', meta: { n: v.n, max: v.n } };
    },
    demo: [{ label: 'K, 10 + 7', params: { grade: 'K', tier: 2 }, values: { n: 17 }, src: 'KG · Understand 17, 18 and 19 · We Do 1: "Complete the number sentence. 10 + ___ = ___"' }]
  });


  if (root && root.AwsajRegenView && root.AwsajRegenView.strand) TYPES.forEach(function (t) { if (t !== 'qk_track' && t !== 'qk_change') root.AwsajRegenView.strand(t, true); });
  if (typeof module !== 'undefined' && module.exports) module.exports = { TYPES: TYPES };
})(typeof window !== 'undefined' ? window : this);
