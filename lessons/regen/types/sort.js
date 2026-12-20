/* Regenerate engine: SORTING family (pick out the numbers in one group).
 *
 * The lessons ask "Circle all the numbers greater than 450", "... that round to 650 (nearest 10)",
 * "... with a 2 in the hundreds place". Circling in place is on hold, so the regenerated form is write-in:
 * 5 or 6 numbers big and centered (the frame), and the student writes the numbers in ONE group,
 * smallest first (2 or 3 of them; 2 for 6 and 7 digits, so the boxes fit). The prompt always says how many ("Write the 3 numbers ..."), so the box count never
 * gives anything away. The answer is joined digit boxes (like `order`: ans [...], join ', ', leak 'joined').
 *
 *   sort_compare  greater than / less than a number      K G1 G2 G3 G4 G5   params { dir: 'greater' | 'less' }
 *   sort_round    round to a number (nearest 10, 100 ...) G3 G4 G5            params { place: 10 | 100 | 1000 | 10000 | 100000 }
 *   sort_place    a digit in a place ("a 2 in the hundreds place", "a 4 worth 40,000")   G1 G2 G3 G4 G5
 *
 * Tiers go by size (digits), then near-miss numbers (49, 50, 51 against 50; the halfway numbers when
 * rounding; the digit in the wrong place), then the same leading digit or the "worth" wording.
 */
(function (root) {
  'use strict';
  var Regen = (typeof module !== 'undefined' && module.exports) ? require('../regen.js') : root.Regen;
  var K = Regen.kit, ri = K.ri, fmt = K.fmt, shuffle = K.shuffle;

  // the largest number a grade's CPV lessons use, as a digit count and a cap
  var CAP = { K: 50, G1: 99, G2: 999, G3: 9999, G4: 999999, G5: 9999999 };
  var DMAX = { K: 2, G1: 2, G2: 3, G3: 4, G4: 6, G5: 7 };
  var GAP = '     ';
  function pow(k) { return Math.pow(10, k); }
  function nd(n) { return String(n).length; }
  function up(a, b) { return a - b; }
  function uniq(a) { return a.filter(function (x, i) { return a.indexOf(x) === i; }); }
  // the frame must not show the answer group side by side in order (the joined answer would be on the page)
  function safeShow(r, nums, ans) {
    var joined = ans.map(fmt).join(' ');
    for (var i = 0; i < 40; i++) {
      var s = shuffle(r, nums);
      if (s.map(fmt).join(' ').indexOf(joined) < 0) return s;
    }
    return null;
  }
  function story(P, v, n) {
    return P.story ? K.storyName(K.mulberry(v.ctx || 1)) + ' has ' + n + ' number cards.' : '';
  }
  function yesNo(nums, test) { return nums.map(function (x) { return fmt(x) + (test(x) ? ' yes' : ' no'); }).join(', '); }

  // ------------------------------------------------------------ greater than / less than
  // N has two leading digits (45, 350, 4,500, 50,000, 2,500,000); 1-digit N for the smallest tiers.
  // far: no number is next to N and the numbers start with different digits; near: N - 1, N or N + 1 is
  // there too; lead: every number starts with N's leading digit (and a near miss is there).
  Regen.register('sort_compare', {
    label: 'Sort: greater than or less than', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: { K: { D: 2, kind: 'near' }, G1: { D: 2, kind: 'near' }, G2: { D: 3, kind: 'near' }, G3: { D: 4, kind: 'near' },
      G4: { D: 5, kind: 'near' }, G5: { D: 7, kind: 'near' } },
    tiers: function (P) {
      var top = DMAX[P.grade], lo = { K: 1, G1: 1, G2: 2, G3: 2, G4: 3, G5: 4 }[P.grade], list = [];
      for (var D = lo; D <= top; D++) {
        list.push({ D: D, kind: 'far', simple: 1 });
        list.push({ D: D, kind: 'near' });
        if (D > 1) list.push({ D: D, kind: 'lead' });
      }
      return list;
    },
    pick: function (r, t, P) {
      var dir = P.dir === 'less' ? 'less' : 'greater', cap = CAP[P.grade], D = t.D;
      var m = D <= 2 ? 5 : 6;
      for (var tries = 0; tries < 4000; tries++) {
        var N, lead, unit = pow(D - 1), k = D >= 6 ? 2 : ri(r, 2, 3);
        if (D === 1) { N = ri(r, 3, 7); lead = -1; }
        else { lead = ri(r, 1, 9); N = lead * unit + ri(r, 2, 7) * unit / 10; }
        if (N >= cap) continue;
        var draw = function () {
          if (D === 1) return ri(r, 0, 10);
          if (t.kind === 'lead') return lead * unit + ri(r, 0, unit - 1);
          return ri(r, unit, Math.min(cap, pow(D) - 1));
        };
        var nums = [];
        if (t.kind !== 'far') nums.push(N + ri(r, -1, 1));
        while (nums.length < m) nums.push(draw());
        nums = uniq(nums);
        if (nums.length !== m || nums.some(function (x) { return x > cap || x < 0; })) continue;
        var near = nums.some(function (x) { return Math.abs(x - N) <= 1; });
        var same = D > 1 && nums.every(function (x) { return nd(x) === D && Math.floor(x / unit) === lead; });
        if (t.kind === 'far' && (near || (D > 1 && nums.some(function (x) { return Math.floor(x / unit) === lead; })))) continue;
        if (t.kind === 'far' && D === 1 && nums.some(function (x) { return Math.abs(x - N) < 2; })) continue;
        if (t.kind === 'near' && (!near || same)) continue;
        if (t.kind === 'lead' && (!near || !same)) continue;
        var ans = nums.filter(function (x) { return dir === 'greater' ? x > N : x < N; }).sort(up);
        if (ans.length !== k) continue;
        var shown = safeShow(r, nums, ans);
        if (!shown) continue;
        return { shown: shown, N: N, dir: dir, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('sort_compare');
    },
    build: function (v, P) {
      var gt = v.dir !== 'less', N = v.N, rel = gt ? 'greater than' : 'less than';
      var fits = function (x) { return gt ? x > N : x < N; };
      var ans = v.shown.filter(fits).sort(up), steps = [];
      var nearOnes = v.shown.filter(function (x) { return Math.abs(x - N) <= 1; });
      steps.push({ text: 'Read the rule.', change: rel + ' ' + fmt(N), say: 'We want the numbers ' + rel + ' ' + fmt(N) + '.' });
      steps.push({ text: 'Compare each number with ' + fmt(N) + '.', change: yesNo(v.shown, fits), say: 'Look at the biggest place first.' });
      if (nearOnes.length) {
        var x = nearOnes[0];
        steps.push({ text: 'Look closely at the numbers next to ' + fmt(N) + '.', change: fmt(x) + (fits(x) ? ' fits' : ' does not fit'),
          say: x === N ? fmt(N) + ' is equal. It is not ' + rel + ' ' + fmt(N) + '.' : fmt(x) + ' is ' + (x > N ? 'greater' : 'less') + ' than ' + fmt(N) + '.' });
      }
      steps.push({ text: 'Write them, smallest first.', change: ans.map(fmt).join(', '), say: 'The numbers ' + rel + ' ' + fmt(N) + ' are ' + ans.map(fmt).join(', ') + '.' });
      var wrong = v.shown.filter(function (x) { return x === N; });
      return {
        prompt: 'Write the ' + ans.length + ' numbers ' + rel + ' ' + fmt(N) + ', smallest first.', story: story(P, v, v.shown.length),
        frame: v.shown.map(fmt).join(GAP), picture: '', ans: ans.map(fmt), join: ', ', leak: 'joined', steps: steps,
        mistake: wrong.length ? 'Wrote ' + fmt(N) + ' (equal is not ' + rel + ').' : 'Wrote the numbers ' + (gt ? 'less' : 'greater') + ' than ' + fmt(N) + '.',
        meta: { N: N, nums: v.shown, max: Math.max.apply(null, v.shown), n: ans.length }
      };
    },
    demo: [
      { label: 'Greater than 450 (Grade 2)', params: { grade: 'G2', dir: 'greater' }, values: { shown: [405, 504, 499, 450, 540], N: 450, dir: 'greater' },
        src: 'Grade 2 · Order numbers to 1,000 · You Do (exact numbers; circle form becomes write-in)' },
      { label: 'Greater than 50,500 (Grade 4)', params: { grade: 'G4', dir: 'greater' }, values: { shown: [50050, 55000, 50499, 51000], N: 50500, dir: 'greater' },
        src: 'Grade 4 · Compare and order numbers to 100,000 · You Do (exact numbers)' },
      { label: 'Greater than 2,500,000 (Grade 5)', params: { grade: 'G5', dir: 'greater' }, values: { shown: [2050000, 2500001, 999999, 3000000], N: 2500000, dir: 'greater' },
        src: 'Grade 5 · Compare and order any integers · You Do (exact numbers)' },
      { label: 'Less than 8 (KG)', params: { grade: 'K', dir: 'less' }, values: { shown: [9, 7, 8, 2], N: 8, dir: 'less' },
        src: 'KG · Compare numbers · Exit ticket ("8 is greater than my number")' }
    ]
  });

  // ------------------------------------------------------------ round to a number
  // The group: the numbers that round to T (nearest p), from T - p/2 to T + p/2 - 1.
  // clear: the group sits near T and the others are a whole p or more away; edge: a halfway number
  // (T - p/2 is in, T + p/2 is out) or its neighbor is there.
  function roundTo(n, p) { return Math.floor((n + p / 2) / p) * p; }
  Regen.register('sort_round', {
    label: 'Sort: the numbers that round to a number', grades: ['G3', 'G4', 'G5'],
    defaultTier: function (P, list) {
      var want = P.grade === 'G3' ? 3 : P.grade === 'G4' ? 4 : 5;
      for (var i = 0; i < list.length; i++) if (list[i].D >= want && list[i].kind === 'edge') return i;
      return 1;
    },
    defaults: {},
    tiers: function (P) {
      var p = P.place || 10, k = Math.round(Math.log10(p)), list = [];
      for (var D = Math.max(2, k + 1); D <= DMAX[P.grade]; D++) { list.push({ D: D, kind: 'clear', simple: 1 }); list.push({ D: D, kind: 'edge' }); }
      return list;
    },
    pick: function (r, t, P) {
      var p = P.place || 10, D = t.D, cap = CAP[P.grade], h = p / 2;
      for (var tries = 0; tries < 4000; tries++) {
        var k = D >= 6 ? 2 : ri(r, 2, 3), m = ri(r, 5, 6);
        var lo = Math.ceil(pow(D - 1) / p) + 1, hi = Math.floor(Math.min(cap, pow(D) - 1) / p) - 1;
        if (hi < lo) throw new Error('sort_round: no room');
        var T = ri(r, lo, hi) * p, nums = [], step = p >= 100 ? p / 100 : 1;
        var any = function (a, b) { return T + ri(r, Math.ceil(a / step), Math.floor(b / step)) * step; };
        if (t.kind === 'clear') {
          while (nums.length < k) nums.push(any(-0.3 * p, 0.3 * p));
          while (nums.length < m) nums.push(r() < 0.5 ? any(-3 * p, -p) : any(p, 3 * p));
        } else {
          nums.push(pick2(r, [T - h, T + h, T - h - step, T + h - step]));
          while (nums.length < m) nums.push(any(-2 * p, 2 * p));
        }
        nums = uniq(nums);
        if (nums.length !== m || nums.some(function (x) { return x <= 0 || nd(x) !== D || x > cap; })) continue;
        var edge = nums.some(function (x) { return Math.abs(x - (T - h)) <= p / 10 || Math.abs(x - (T + h)) <= p / 10; });
        if ((t.kind === 'edge') !== edge) continue;
        var ans = nums.filter(function (x) { return roundTo(x, p) === T; }).sort(up);
        if (ans.length !== k) continue;
        var shown = safeShow(r, nums, ans);
        if (!shown) continue;
        return { shown: shown, T: T, place: p, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('sort_round');
    },
    build: function (v, P) {
      var p = v.place || P.place || 10, T = v.T, h = p / 2, steps = [];
      var fits = function (x) { return roundTo(x, p) === T; }, ans = v.shown.filter(fits).sort(up);
      steps.push({ text: 'Find the numbers that round to ' + fmt(T) + '.', change: fmt(T - h) + ' to ' + fmt(T + h - 1),
        say: 'Halfway down is ' + fmt(T - h) + '. Halfway up is ' + fmt(T + h) + '.' });
      steps.push({ text: 'Check each number.', change: yesNo(v.shown, fits), say: 'Round each number to the nearest ' + fmt(p) + '.' });
      var half = v.shown.filter(function (x) { return x === T - h || x === T + h; });
      if (half.length) steps.push({ text: 'A halfway number rounds up.', change: fmt(half[0]) + ' rounds to ' + fmt(roundTo(half[0], p)), say: 'Halfway goes to the next ' + fmt(p) + '.' });
      steps.push({ text: 'Write them, smallest first.', change: ans.map(fmt).join(', '), say: 'These round to ' + fmt(T) + ': ' + ans.map(fmt).join(', ') + '.' });
      return {
        prompt: 'Write the ' + ans.length + ' numbers that round to ' + fmt(T) + ' (nearest ' + fmt(p) + '), smallest first.', story: story(P, v, v.shown.length),
        frame: v.shown.map(fmt).join(GAP), picture: '', ans: ans.map(fmt), join: ', ', leak: 'joined', steps: steps,
        mistake: half.length ? 'Halfway rounded the wrong way (' + fmt(T + h) + ' rounds to ' + fmt(T + p) + ').' : 'Rounded to the wrong place.',
        meta: { T: T, nums: v.shown, max: T, n: ans.length }
      };
    },
    demo: [
      { label: 'Round to 650, nearest 10 (Grade 4)', params: { grade: 'G4', place: 10 }, values: { shown: [653, 655, 645, 545, 648, 641], T: 650, place: 10 },
        src: 'Grade 4 · Round to the nearest 10, 100 or 1,000 · We Do (exact numbers)' },
      { label: 'Round to 5,400, nearest 100 (Grade 4)', params: { grade: 'G4', place: 100 }, values: { shown: [5430, 5450, 5380, 5340, 5425, 5325], T: 5400, place: 100 },
        src: 'Grade 4 · Round to the nearest 10, 100 or 1,000 · You Do (exact numbers)' },
      { label: 'Round to 90,000, nearest 10,000 (Grade 4)', params: { grade: 'G4', place: 10000 }, values: { shown: [84999, 85000, 91500, 95000], T: 90000, place: 10000 },
        src: 'Grade 4 · Round within 100,000 · We Do (exact numbers)' },
      { label: 'Round to 38,000, nearest 1,000 (Grade 5)', params: { grade: 'G5', place: 1000 }, values: { shown: [37500, 38499, 38500, 37499, 38050], T: 38000, place: 1000 },
        src: 'Grade 5 · Round any integer · We Do (exact numbers)' }
    ]
  });
  function pick2(r, arr) { return arr[Math.floor(r() * arr.length)]; }

  // ------------------------------------------------------------ a digit in a place
  // clear: the other numbers have no d at all; swap: some other number has d in the place next door;
  // worth: the same, asked as "a 4 worth 40,000".
  Regen.register('sort_place', {
    label: 'Sort: a digit in a place', grades: ['G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: { G1: { D: 2, kind: 'swap' }, G2: { D: 3, kind: 'swap' }, G3: { D: 4, kind: 'swap' }, G4: { D: 5, kind: 'swap' }, G5: { D: 6, kind: 'worth' } },
    tiers: function (P) {
      var top = DMAX[P.grade], lo = { G1: 2, G2: 2, G3: 2, G4: 3, G5: 4 }[P.grade], list = [];
      for (var D = lo; D <= top; D++) { list.push({ D: D, kind: 'clear', simple: 1 }); list.push({ D: D, kind: 'swap' }); list.push({ D: D, kind: 'worth' }); }
      return list;
    },
    pick: function (r, t, P) {
      var D = t.D;
      for (var tries = 0; tries < 4000; tries++) {
        var k = D >= 6 ? 2 : ri(r, 2, 3), m = D <= 2 ? 5 : 6, place = ri(r, D === 2 ? 1 : 0, D - 1), d = ri(r, 1, 9), nums = [];
        var make = function (want, other) { // a D-digit number with d at `place` when want, and d at `other` when other >= 0
          var s = '';
          for (var j = D - 1; j >= 0; j--) {
            var c;
            if (j === place && want) c = d;
            else if (j === other) c = d;
            else { do { c = ri(r, j === D - 1 ? 1 : 0, 9); } while (c === d); }
            s += c;
          }
          return Number(s);
        };
        while (nums.length < k) nums.push(make(true, -1));
        if (t.kind !== 'clear') {
          var nb = place === D - 1 ? place - 1 : place === 0 ? 1 : place + (r() < 0.5 ? 1 : -1);
          nums.push(make(false, nb));
        }
        while (nums.length < m) nums.push(make(false, -1));
        nums = uniq(nums);
        if (nums.length !== m) continue;
        var ans = nums.filter(function (x) { return K.digitAt(x, place) === d; }).sort(up);
        if (ans.length !== k) continue;
        var shown = safeShow(r, nums, ans);
        if (!shown) continue;
        return { shown: shown, d: d, place: place, worth: t.kind === 'worth', ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('sort_place');
    },
    build: function (v, P) {
      var d = v.d, k = v.place, val = d * pow(k), fits = function (x) { return K.digitAt(x, k) === d; };
      var ans = v.shown.filter(fits).sort(up), steps = [];
      var a = d === 8 ? 'an ' : 'a ', A = d === 8 ? 'An ' : 'A ';
      var rule = v.worth ? a + d + ' worth ' + fmt(val) : a + d + ' in the ' + K.PLACE[k] + ' place';
      if (v.worth) steps.push({ text: 'Find the place.', change: fmt(val) + ' is ' + d + ' ' + K.unitWord(k, d), say: A + d + ' worth ' + fmt(val) + ' is in the ' + K.PLACE[k] + ' place.' });
      steps.push({ text: 'Find the ' + K.PLACE[k] + ' digit in each number.', change: v.shown.map(function (x) { return fmt(x) + ': ' + K.digitAt(x, k); }).join(', '),
        say: 'Count the places from the ones.' });
      var trap = v.shown.filter(function (x) { return !fits(x) && String(x).indexOf(String(d)) >= 0; });
      if (trap.length) steps.push({ text: A + d + ' in another place does not fit.', change: fmt(trap[0]) + ' does not fit', say: 'Its ' + d + ' is in a different place.' });
      steps.push({ text: 'Write them, smallest first.', change: ans.map(fmt).join(', '), say: 'These have ' + rule + ': ' + ans.map(fmt).join(', ') + '.' });
      return {
        prompt: 'Write the ' + ans.length + ' numbers with ' + rule + ', smallest first.', story: story(P, v, v.shown.length),
        frame: v.shown.map(fmt).join(GAP), picture: '', ans: ans.map(fmt), join: ', ', leak: 'joined', steps: steps,
        mistake: trap.length ? 'Picked ' + fmt(trap[0]) + ' (the ' + d + ' is in the wrong place).' : 'Looked at the wrong place.',
        meta: { d: d, place: k, nums: v.shown, max: Math.max.apply(null, v.shown), n: ans.length }
      };
    },
    demo: [
      { label: 'A 2 in the hundreds place (Grade 4)', params: { grade: 'G4' }, values: { shown: [295, 2095, 8216, 1207], d: 2, place: 2, worth: false },
        src: 'Grade 4 · Numbers to 10,000 · You Do (exact numbers)' },
      { label: 'A 7 in the ten thousands place (Grade 4)', params: { grade: 'G4' }, values: { shown: [71035, 17350, 70503, 7350], d: 7, place: 4, worth: false },
        src: 'Grade 4 · Numbers to 100,000 · You Do (exact numbers)' },
      { label: 'A 4 worth 40,000 (Grade 5)', params: { grade: 'G5' }, values: { shown: [142300, 41230, 400123, 324001], d: 4, place: 4, worth: true },
        src: 'Grade 5 · Numbers to 1,000,000 · You Do (exact numbers)' }
    ]
  });

  // ------------------------------------------------------------ the numbers we say when we count (regen-80 round 6)
  // "Circle the numbers you say when you count in 3s from 0." / "We count in 50s from 0. Circle the numbers we say." /
  // "Circle the multiples of 10." / "Aisha counts forwards from 71. Circle the numbers Aisha says." / "Noor counts back
  // from 16 to 10. Circle all the numbers Noor says." A circle-all with a FIXED set: the regenerated form says how many
  // numbers fit and the student writes them (like sort_compare; leak 'joined').
  //   params.kind  step (count in s from 0; params.q 'mult': "Write the 3 multiples of 10") | from (forwards from S, to 20, 50
  //                or 100) | range (up from a to b; params.dir 'back': back from b to a, written in the order said)
  //   params.who   'we' (We count ...) | 'name' (a story name counts ...) | 'you' (the numbers you say ...)
  //   params.step / params.top: the lesson's step and biggest number (its Same tier)
  var SC_STEP = {
    K: [{ s: 10, top: 50, simple: 1 }, { s: 10, top: 100, mx: 51, simple: 1 }, { s: 10, top: 100, mx: 51, near: 1 }],
    G1: [{ s: 10, top: 50, simple: 1 }, { s: 2, top: 30, simple: 1 }, { s: 5, top: 50, simple: 1 }, { s: 5, top: 100, mx: 51, near: 1 }, { s: 3, top: 30, simple: 1 }, { s: 3, top: 45, mx: 31 }],
    G2: [{ s: 10, top: 100, simple: 1 }, { s: 5, top: 100, simple: 1 }, { s: 100, top: 1000, simple: 1 }, { s: 50, top: 1000, simple: 1 }, { s: 50, top: 1000, near: 1 }],
    G3: [{ s: 10, top: 100, simple: 1 }, { s: 10, top: 1000, mx: 101, simple: 1 }, { s: 10, top: 1000, mx: 101, near: 1 }, { s: 100, top: 10000, mx: 1001 }]
  };
  var SC_RANGE = [{ top: 10, simple: 1 }, { top: 20, simple: 1 }, { top: 50, simple: 1 }, { top: 100, simple: 1 }, { top: 100, near: 1 }];
  function scWho(P, v) {
    var nm = v.name;
    if (P.who === 'we') return { sub: 'We', verb: 'count', obj: 'we say' };
    if (P.who === 'you') return { sub: 'You', verb: 'count', obj: 'you say' };
    return { sub: nm, verb: 'counts', obj: nm + ' says' };
  }
  function scRev(x) { var s = String(x); return s.length === 2 && s[1] !== '0' ? Number(s[1] + s[0]) : -1; }
  Regen.register('sort_count', {
    label: 'Sort: the numbers we say when we count', grades: ['K', 'G1', 'G2', 'G3'], defaults: {},
    tiers: function (P) { return P.kind === 'step' || !P.kind ? (SC_STEP[P.grade] || SC_STEP.G1) : SC_RANGE; },
    defaultTier: function (P, list) {
      var best = 1;
      for (var i = 0; i < list.length; i++) {
        if (P.kind === 'step' || !P.kind) { if (list[i].s === P.step && list[i].top >= (P.top || 0)) return i; }
        else if (list[i].top >= (P.top || 0)) return i;
      }
      return best;
    },
    pick: function (r, t, P) {
      var kind = P.kind || 'step';
      for (var tries = 0; tries < 4000; tries++) {
        var m = t.top <= 20 ? 5 : 6, k = ri(r, 2, m === 5 ? 3 : 4), nums = [], fits, lo = 0, hi = t.top, S = t.s;
        if (kind === 'step') {
          fits = function (x) { return x % S === 0; };
          var mult = [], thr = S >= 50 ? 10 : S === 5 || S === 10 ? 1 : 0;
          var dist = function (x) { return Math.min(x % S, S - x % S); };
          for (var x = S; x <= t.top; x += S) mult.push(x);
          if (mult.length < k + 1) continue;
          while (nums.length < k) nums.push(mult[ri(r, 0, mult.length - 1)]);
          nums = uniq(nums);
          var guard = 0;
          while (nums.length < m && guard++ < 400) {
            var y;
            if (t.near && nums.length === k) y = mult[ri(r, 0, mult.length - 1)] + (thr === 10 ? pick2(r, [-10, -5, 5, 10, 1, -1]) : pick2(r, [-1, 1]));
            else if (S >= 100 && r() < 0.3) y = mult[ri(r, 0, mult.length - 1)] / 10;   // 50 for 500: a count in 10s
            else y = ri(r, 1, t.top);
            if (!(y > 0 && y <= t.top) || fits(y)) continue;
            if (!(t.near && nums.length === k) && dist(y) <= thr) continue;
            nums.push(y);
            nums = uniq(nums);
          }
          if (t.mx && Math.max.apply(null, nums) < t.mx) continue;
        } else {
          var span = t.top <= 10 ? ri(r, 4, 6) : t.top <= 20 ? ri(r, 5, 7) : t.top <= 50 ? ri(r, 10, 16) : ri(r, 12, 20);
          if (kind === 'from') { lo = t.top === 10 ? ri(r, 1, 5) : t.top === 20 ? ri(r, 10, 14) : t.top === 50 ? ri(r, 20, 38) : ri(r, 50, 88); hi = t.top; }
          else { lo = t.top === 10 ? ri(r, 0, 10 - span) : t.top === 20 ? ri(r, 10 - span + 1, 20 - span) : ri(r, t.top / 2 - 4, t.top - span); hi = lo + span; }
          fits = function (x) { return x > lo && x < hi || (kind === 'from' && x === hi); };
          var inside = function () { return ri(r, lo + 1, kind === 'from' ? hi : hi - 1); };
          while (nums.length < k) nums.push(inside());
          nums = uniq(nums);
          var tries2 = 0;
          while (nums.length < m && tries2++ < 200) {
            var z;
            if (t.near && r() < 0.5) z = scRev(nums[ri(r, 0, nums.length - 1)]);              // 17 for 71: the digits swapped
            else z = r() < 0.5 ? ri(r, Math.max(0, lo - 12), lo - 1) : kind === 'from' ? -1 : ri(r, hi + 1, hi + 10);
            if (z >= 0 && !fits(z) && z !== lo && z !== hi && z <= (kind === 'from' ? hi : t.top + 10)) nums.push(z);
            nums = uniq(nums);
          }
        }
        if (nums.length !== m) continue;
        if (kind !== 'step' && (t.near ? 1 : 0) !== (nums.some(function (x) { return !fits(x) && scRev(x) >= 0 && fits(scRev(x)); }) ? 1 : 0)) continue;
        var ans = nums.filter(fits).sort(up);
        if (ans.length !== k) continue;
        var shown = safeShow(r, nums, ans);
        if (!shown) continue;
        return { shown: shown, s: S, lo: lo, hi: hi, name: K.storyName(K.mulberry(Math.floor(r() * 1e9))) };
      }
      throw new Error('sort_count');
    },
    build: function (v, P) {
      var kind = P.kind || 'step', w = scWho(P, v), back = kind === 'range' && P.dir === 'back', fits, rule, prompt, steps = [];
      if (kind === 'step') {
        fits = function (x) { return x % v.s === 0; };
        rule = 'count in ' + v.s + 's from 0';
      } else {
        fits = function (x) { return x > v.lo && x < v.hi || (kind === 'from' && x === v.hi); };
        rule = kind === 'from' ? 'count forwards from ' + v.lo : back ? 'count back from ' + v.hi + ' to ' + v.lo : 'count up from ' + v.lo + ' to ' + v.hi;
      }
      var ans = v.shown.filter(fits).sort(up);
      if (back) ans.reverse();
      var order = back ? ', in the order ' + w.obj.replace(/ says$/, ' says them').replace(/ say$/, ' say them') : ', smallest first';
      if (kind === 'step' && P.q === 'mult') prompt = 'Write the ' + ans.length + ' multiples of ' + v.s + ', smallest first.';
      else if (P.who === 'you') prompt = 'Write the ' + ans.length + ' numbers you say when you ' + rule + order + '.';
      else prompt = w.sub + ' ' + (w.verb === 'counts' ? rule.replace(/^count/, 'counts') : rule) + '. Write the ' + ans.length + ' numbers ' + w.obj + order + '.';
      if (kind === 'step') {
        steps.push({ text: 'Say the count.', change: [1, 2, 3, 4].map(function (i) { return fmt(i * v.s); }).join(', ') + ' ...', say: 'Count in ' + v.s + 's: ' + fmt(v.s) + ', ' + fmt(2 * v.s) + ', ' + fmt(3 * v.s) + '.' });
        steps.push({ text: 'Check each number.', change: yesNo(v.shown, fits), say: v.s === 10 || v.s === 100 ? 'A count in ' + v.s + 's ends in ' + (v.s === 10 ? '0' : '00') + '.' : 'Is it in the count?' });
      } else {
        steps.push({ text: 'Find where the count starts and stops.', change: kind === 'from' ? fmt(v.lo) + ' to ' + fmt(v.hi) : back ? fmt(v.hi) + ' to ' + fmt(v.lo) : fmt(v.lo) + ' to ' + fmt(v.hi),
          say: kind === 'from' ? 'The count starts at ' + v.lo + ' and goes up.' : 'The numbers we say are between ' + v.lo + ' and ' + v.hi + '.' });
        steps.push({ text: 'Check each number.', change: yesNo(v.shown, fits), say: 'Is it in the count?' });
      }
      steps.push({ text: back ? 'Write them in the order we say them.' : 'Write them, smallest first.', change: ans.map(fmt).join(', '), say: 'We say ' + ans.map(fmt).join(', ') + '.' });
      var bad = v.shown.filter(function (x) { return !fits(x); }), trap = bad.filter(function (x) { return kind === 'step' ? x % 5 === 0 || x % 10 === 0 : scRev(x) >= 0 && fits(scRev(x)); })[0];
      if (trap == null) trap = bad[0];
      var why = kind === 'step' ? fmt(trap) + (P.q === 'mult' ? ' is not a multiple of ' + v.s : ' is not in the count in ' + v.s + 's') : fmt(trap) + (trap < v.lo ? ' comes before ' + v.lo : scRev(trap) >= 0 && fits(scRev(trap)) ? ' has the digits of ' + scRev(trap) + ' swapped' : ' comes after ' + v.hi);
      return {
        prompt: prompt, story: '', frame: v.shown.map(fmt).join(GAP), picture: '', ans: ans.map(fmt), join: ', ', leak: 'joined', steps: steps,
        mistake: 'Wrote ' + fmt(trap) + ': ' + why + '.',
        meta: { nums: v.shown, max: Math.max.apply(null, v.shown), n: ans.length }
      };
    },
    demo: [
      { label: 'Count in 50s (Grade 2)', params: { grade: 'G2', kind: 'step', who: 'we', step: 50, top: 950 }, values: { shown: [505, 750, 75, 350, 240, 800], s: 50, lo: 0, hi: 0, name: 'Noor' },
        src: 'Grade 2 · Count in 50s · You Do (6 of the lesson numbers)' },
      { label: 'Counts back from 16 to 10 (KG)', params: { grade: 'K', kind: 'range', dir: 'back', top: 16 }, values: { shown: [15, 19, 13, 17, 12], s: 0, lo: 10, hi: 16, name: 'Noor' },
        src: 'KG · Count within 20 · You Do (exact numbers)' }
    ]
  });
})(typeof window !== 'undefined' ? window : this);
