/* Regenerate engine, shared problem family: YES OR NO, TRUE OR FALSE STATEMENTS (lessons/regen/types/yesno.js).
 *
 * L2 round 2 (11 Dec). Many number-strand lesson problems ask a question about a number, not about a number sentence:
 * "Is 24 a multiple of 6?", "Is 7 a factor of 56?", "Can 7 be shared into 2 equal groups?", "Is 13 a prime number?",
 * "Is 3/5 equivalent to 12/20?". This family makes that question again with new numbers, in the lesson's own words:
 *
 *   params.words 'yn' (default): the question, answered from A Yes, B No.
 *   params.words 'tf': the lesson writes a statement ("3 is a factor of 20."): the statement, then True or False?
 *                      answered from A True, B False.
 *
 *   yn_multiple  Is N a multiple of m? (params.ask: multiple, factor "Is m a factor of N?", divisible "Is N divisible
 *                by m?", remainder "Does N ÷ m have a remainder?", share "Can N be shared into m equal groups?", left "Share N
 *                into m equal groups. Is any left over?", rows "Can you make m equal rows with N counters?")
 *                params.m: the lesson's own m (the 2s, the 6s ...) stays; else m changes with the level.   K to G5
 *   yn_prime     Is N a prime number? (params.short: "Is N prime?")                                    G4, G5
 *   yn_equiv     Is a/b equivalent to c/d?  (params.dir 'down': the bigger fraction first, "Is 8/12 equivalent to 2/3?")  G3 to G5
 *
 * Yes and No come up about evenly by the seed. A wrong choice is always a real mistake, and the key names it
 * ("Yes = 45 ÷ 6 = 7 r 3: 3 are left over."). The solver (yesno_solve.js) works out the truth from the question alone.
 */
(function (root) {
  'use strict';
  var Regen = (typeof module !== 'undefined' && module.exports) ? require('../regen.js') : root.Regen;
  var K = Regen.kit, ri = K.ri, pick = K.pick, fmt = K.fmt;
  var YN = ['Yes', 'No'], TF = ['True', 'False'];

  // the common end: the question (or the statement, then True or False?), the two choices, the key's mistake
  function finishYN(P, v, q, statement, truth, steps, wrongWhy, meta) {
    var tf = P.words === 'tf', items = tf ? TF : YN, right = truth ? 0 : 1, why = ['', ''];
    why[1 - right] = wrongWhy;
    steps.push({ text: tf ? (truth ? 'So it is true.' : 'So it is false.') : (truth ? 'So the answer is yes.' : 'So the answer is no.'),
      change: items[right], say: 'Circle ' + items[right] + '.' });
    return {
      prompt: tf ? 'True or False?' : q, frame: tf ? statement : '', story: '', picture: '',
      ans: [items[right]], choices: { items: items.slice(), right: right, why: why },
      steps: steps, mistake: items[1 - right] + ' = ' + wrongWhy, meta: meta
    };
  }
  // Yes about half the time: the seed decides first, then the numbers are drawn to fit
  function coin(r) { return r() < 0.5; }
  function inRange(r, lo, hi, test) {
    for (var i = 0; i < 400; i++) { var x = ri(r, lo, hi); if (test(x)) return x; }
    throw new Error('yesno: no number');
  }

  // ======================================================================== yn_multiple
  var ASKS = ['multiple', 'factor', 'divisible', 'remainder', 'share', 'left', 'rows'];
  function askOf(P) { return ASKS.indexOf(P.ask) >= 0 ? P.ask : 'multiple'; }
  function fixedM(P) { return P.m >= 2 && P.m <= 12 ? P.m : 0; }
  // m free: the small tables first (2, 5, 10), then 3 and 4, then 6 to 9, then 3-digit and 4-digit numbers (the
  // divisibility rules). m fixed (the lesson's own m): how many m's make N (to 5, to 10, more), then 3 and 4 digits.
  var FREE = [{ k: 0, ms: [2, 5, 10], lo: 4, hi: 50, simple: 1 }, { k: 1, ms: [3, 4], lo: 6, hi: 50, simple: 1 }, { k: 2, ms: [6, 7, 8, 9], lo: 12, hi: 99, simple: 1 },
    { k: 3, ms: [2, 3, 5, 9, 10], lo: 100, hi: 999, simple: 1 }, { k: 4, ms: [2, 3, 4, 5, 6, 9, 10], lo: 1000, hi: 9999, simple: 1 }];
  function fixedTiers(m) {
    // 2-digit tiers stop at 99, so a tier's numbers are all 2-digit or all 3-digit (the solver scores by digits first)
    var t = [{ k: 0, lo: m + 1, hi: Math.min(5 * m, 99), simple: 1 }, { k: 1, lo: 5 * m + 1, hi: Math.min(10 * m, 99), simple: 1 },
      { k: 2, lo: 10 * m + 1, hi: 99, simple: 1 }, { k: 3, lo: 100, hi: 999, simple: 1 }, { k: 4, lo: 1000, hi: 9999, simple: 1 }];
    return t.filter(function (x) { return x.hi >= x.lo; });
  }
  var MAXN = { K: 99, G1: 99, G2: 999, G3: 999, G4: 9999, G5: 9999 };
  function multTiers(P) {
    var m = fixedM(P), all = m ? fixedTiers(m) : FREE;
    if (['share', 'left', 'rows'].indexOf(askOf(P)) >= 0) all = all.filter(function (t) { return t.k <= 2; });   // sharing, rows: small numbers only
    var max = MAXN[P.grade] || 9999;
    return all.filter(function (t) { return t.lo <= max; });
  }
  function ruleSteps(N, m) {
    // a big number: the divisibility rule for m (the ones digit, the digit sum, the last two digits)
    var s = String(N), ds = s.split('').reduce(function (a, d) { return a + +d; }, 0), last = +s.slice(-1), two = +s.slice(-2);
    if (m === 2) return { text: 'Look at the ones digit.', change: 'the ones digit is ' + last, say: 'Multiples of 2 end in 0, 2, 4, 6 or 8.' };
    if (m === 5) return { text: 'Look at the ones digit.', change: 'the ones digit is ' + last, say: 'Multiples of 5 end in 0 or 5.' };
    if (m === 10) return { text: 'Look at the ones digit.', change: 'the ones digit is ' + last, say: 'Multiples of 10 end in 0.' };
    if (m === 3 || m === 9) return { text: 'Add the digits.', change: s.split('').join(' + ') + ' = ' + ds, say: 'Is ' + ds + ' a multiple of ' + m + '?' };
    if (m === 4) return { text: 'Look at the last two digits.', change: 'the last two digits make ' + two, say: 'Is ' + two + ' a multiple of 4?' };
    return { text: 'Is it even? Add the digits.', change: (last % 2 ? 'odd' : 'even') + ', digit sum ' + ds, say: 'A multiple of 6 is even, and its digit sum is a multiple of 3.' };
  }
  Regen.register('yn_multiple', {
    label: 'Yes or No: is it a multiple (a factor, divisible, shared equally)?', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: { K: 1, G1: 0, G2: 1, G3: 2, G4: 2, G5: 3 },
    tiers: multTiers,
    pick: function (r, t, P) {
      var m = fixedM(P) || pick(r, t.ms), yes = coin(r), max = MAXN[P.grade] || 9999, hi = Math.min(t.hi, max);
      if (t.lo > hi) throw new Error('yn_multiple: too big for the grade');
      var N = inRange(r, Math.max(t.lo, m + 1), hi, function (x) { return (x % m === 0) === yes && (yes || x > m) && x !== m; });
      return { N: N, m: m, ctx: Math.floor(r() * 1e9) };
    },
    build: function (v, P) {
      var N = v.N, m = v.m, ask = askOf(P), q = Math.floor(N / m), rem = N % m, ok = rem === 0, n = fmt(N);
      var truth = ask === 'remainder' || ask === 'left' ? !ok : ok;
      var Q = {
        multiple: ['Is ' + n + ' a multiple of ' + m + '?', n + ' is a multiple of ' + m + '.'],
        factor: ['Is ' + m + ' a factor of ' + n + '?', m + ' is a factor of ' + n + '.'],
        divisible: ['Is ' + n + ' divisible by ' + m + '?', n + ' is divisible by ' + m + '.'],
        remainder: ['Does ' + n + ' ÷ ' + m + ' have a remainder?', n + ' ÷ ' + m + ' has a remainder.'],
        share: ['Can ' + n + ' be shared into ' + m + ' equal groups?', n + ' can be shared into ' + m + ' equal groups.'],
        left: ['Share ' + n + ' into ' + m + ' equal groups. Is any left over?', 'Share ' + n + ' into ' + m + ' equal groups. Some are left over.'],
        rows: ['Can you make ' + m + ' equal rows with ' + n + ' counters?', 'You can make ' + m + ' equal rows with ' + n + ' counters.']
      }[ask];
      var steps = [], young = ['K', 'G1', 'G2'].indexOf(P.grade) >= 0;
      // K to G2 say it with groups (no ÷ and no r): "18 is 9 groups of 2." / "5 is 2 groups of 2 and 1 more."
      var grp = function (x) { return x + (x === 1 ? ' group of ' : ' groups of ') + m; };
      var how = young ? (ok ? n + ' is ' + grp(q) + '.' : n + ' is ' + grp(q) + ' and ' + rem + ' more.') : n + ' ÷ ' + m + ' = ' + fmt(q) + (ok ? '' : ' r ' + rem);
      if (ask === 'rows') {
        how = n + ' in ' + m + ' rows is ' + fmt(q) + ' in each row' + (ok ? '.' : ' and ' + rem + ' left over.');
        steps.push({ text: 'Put ' + n + ' counters in ' + m + ' rows, one at a time.', change: fmt(q) + ' in each row', say: 'One in each row, again and again.' });
      } else if (ask === 'share' || ask === 'left') {
        // sharing: one at a time into m groups, "9 each and 1 left over"
        how = n + ' shared into ' + m + ' groups is ' + fmt(q) + ' each' + (ok ? '.' : ' and ' + rem + ' left over.');
        steps.push({ text: 'Share ' + n + ' into ' + m + ' groups, one at a time.', change: fmt(q) + ' in each group', say: 'Give one to each group, again and again.' });
      } else if (N >= 100) steps.push(ruleSteps(N, m));
      else steps.push({ text: 'Count in ' + m + 's. Stop near ' + n + '.', change: young ? grp(q) + ' = ' + fmt(m * q) : m + ' × ' + q + ' = ' + fmt(m * q), say: young ? 'Count in ' + m + 's on your fingers.' : 'Use the ' + m + ' times table.' });
      steps.push(ok ? { text: 'None are left over.', change: how, say: young ? n + ' makes ' + grp(q) + ' exactly.' : m + ' × ' + fmt(q) + ' = ' + n + '.' }
        : { text: 'Some are left over.', change: how, say: rem + ' left over, so it does not divide.' });
      // the wrong choice and its mistake
      var why = ok ? (ask === 'remainder' || ask === 'left' ? 'thought some are left over, but ' + m + ' × ' + fmt(q) + ' = ' + n + '.' : young ? 'did not see that ' + n + ' is ' + grp(q) + '.' : 'did not find ' + m + ' × ' + fmt(q) + ' = ' + n + '.')
        : (N % 10 === m % 10 && m < 10 ? 'looked only at the ones digit: ' + how : 'missed the ' + rem + ' left over: ' + how);
      return finishYN(P, v, Q[0], Q[1], truth, steps, why, { N: N, m: m, max: N });
    }
  });

  // ======================================================================== yn_prime
  function factorsOf(n) { var f = []; for (var i = 1; i <= n; i++) if (n % i === 0) f.push(i); return f; }
  var PRIME_T = [{ lo: 2, hi: 20, simple: 1 }, { lo: 21, hi: 50, simple: 1 }, { lo: 51, hi: 100, simple: 1 }];
  Regen.register('yn_prime', {
    label: 'Yes or No: is it a prime number?', grades: ['G4', 'G5'], defaults: { G4: 1, G5: 1 },
    tiers: function () { return PRIME_T; },
    pick: function (r, t) {
      var yes = coin(r);
      // a No is a composite that looks prime to a student: odd, and not ending in 5 (or 2-digit, even, near a prime)
      var N = inRange(r, t.lo, t.hi, function (x) { var p = factorsOf(x).length === 2; return p === yes && (yes || (x % 2 === 1 && x % 5 !== 0) || x < 10 || r() < 0.2); });
      return { N: N, ctx: Math.floor(r() * 1e9) };
    },
    build: function (v, P) {
      var N = v.N, f = factorsOf(N), prime = f.length === 2, n = String(N);
      var pair = prime ? null : [f[1], N / f[1]];
      var steps = [
        { text: 'Find the factors of ' + n + '.', change: f.join(', '), say: prime ? 'Only 1 and ' + n + ' divide it.' : pair[0] + ' × ' + pair[1] + ' = ' + n + '.' },
        { text: 'A prime number has exactly 2 factors.', change: f.length + ' factors', say: prime ? 'It has exactly 2 factors.' : 'It has more than 2 factors.' }];
      var why = prime ? (N === 2 ? 'thought an even number cannot be prime: 2 has only the factors 1 and 2.' : 'looked for factors that are not there: ' + n + ' has only 1 and ' + n + '.')
        : (N % 2 ? 'thought every odd number is prime: ' + n + ' = ' + pair[0] + ' × ' + pair[1] + '.' : 'missed a factor: ' + n + ' = ' + pair[0] + ' × ' + pair[1] + '.');
      return finishYN(P, v, P.short ? 'Is ' + n + ' prime?' : 'Is ' + n + ' a prime number?', n + ' is a prime number.', prime, steps, why, { N: N, max: N });
    }
  });

  // ======================================================================== yn_equiv
  // the tiers: the bigger denominator to 12, to 30, to 100 (k: the number the top and bottom are multiplied by)
  var EQ_T = [{ lo: 4, hi: 12, simple: 1 }, { lo: 13, hi: 30, simple: 1 }, { lo: 31, hi: 100, simple: 1 }];
  function gcd(a, b) { return b ? gcd(b, a % b) : a; }
  Regen.register('yn_equiv', {
    label: 'Yes or No: are the fractions equivalent?', grades: ['G3', 'G4', 'G5'], defaults: { G3: 0, G4: 1, G5: 1 },
    tiers: function () { return EQ_T; },
    pick: function (r, t) {
      var yes = coin(r);
      for (var i = 0; i < 2000; i++) {
        var b = ri(r, 2, 12), a = ri(r, 1, b - 1), k = ri(r, 2, 10);
        if (gcd(a, b) !== 1) continue;
        var c = a * k, d = b * k, kind = 0;
        if (!yes) {
          // the common mistakes: a different number on the bottom (x k on top, x j on the bottom), or the same number added
          kind = ri(r, 1, 2);
          if (kind === 1) { var j = k + (r() < 0.5 ? -1 : 1); if (j < 2) j = k + 1; d = b * j; }
          else { if (k > 4) continue; c = a + k; d = b + k; }
        }
        if (c >= d || (c * b === a * d) !== yes || d < t.lo || d > t.hi) continue;
        return { a: a, b: b, c: c, d: d, kind: kind, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('yn_equiv');
    },
    build: function (v, P) {
      var down = P.dir === 'down', x = down ? [v.c, v.d] : [v.a, v.b], y = down ? [v.a, v.b] : [v.c, v.d];
      var f1 = x[0] + '/' + x[1], f2 = y[0] + '/' + y[1], truth = v.a * v.d === v.b * v.c;
      var kt = v.c / v.a, kb = v.d / v.b, op = down ? '÷' : '×';
      var steps = [
        { text: 'Look at the numerators: ' + x[0] + ' and ' + y[0] + '.', change: Number.isInteger(down ? kt : kt) && v.c % v.a === 0 ? x[0] + ' ' + op + ' ' + (v.c / v.a) + ' = ' + y[0] : 'not ' + op + ' a whole number', say: 'What did the top ' + (down ? 'divide by' : 'multiply by') + '?' },
        { text: 'Look at the denominators: ' + x[1] + ' and ' + y[1] + '.', change: v.d % v.b === 0 ? x[1] + ' ' + op + ' ' + (v.d / v.b) + ' = ' + y[1] : 'not ' + op + ' a whole number', say: 'Equivalent: top and bottom ' + (down ? 'divide' : 'multiply') + ' by the same number.' }];
      var why = truth ? 'missed that the top and the bottom are both ' + op + ' ' + kt + '.'
        : v.kind === 2 ? 'added ' + (v.c - v.a) + ' to the top and the bottom. Equivalent fractions multiply.'
          : 'the top is ' + op + ' ' + kt + ' but the bottom is ' + op + ' ' + kb + '.';
      return finishYN(P, v, 'Is ' + f1 + ' equivalent to ' + f2 + '?', f1 + ' = ' + f2 + '.', truth, steps, why, { a: v.a, b: v.b, c: v.c, d: v.d, max: v.d });
    }
  });
})(typeof window !== 'undefined' ? window : this);
