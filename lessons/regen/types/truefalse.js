/* Regenerate engine, CPV problem family: TRUE OR FALSE (lessons/regen/types/truefalse.js).
 *
 * One statement about numbers, answered from a lettered list: A True, B False (fixed order).
 * True and false statements are mixed about evenly by the seed. A false statement is always a
 * real common mistake (tens and ones swapped, a 0 left out, rounded the wrong way, no exchange ...),
 * and the key's mistake line names it. The statement is in the prompt, the way the lessons write it
 * ("Noor says: ... Circle True or False.").
 *
 *   tf_compare   52 > 48.                                   K to G5
 *   tf_moreless  10 more than 96 is 106.  (params delta, dir) K to G5
 *   tf_place     3 tens and 5 ones is 35. / In 4,738, the 7 is worth 700.   K to G5
 *   tf_partition 538 = 500 + 30 + 8. / 7 + 60 = 67.         K to G5
 *   tf_round     4,050 rounded to the nearest 100 is 4,100. (params place)  G2 to G5
 *
 * Number size by grade: K to 20, G1 to 100, G2 and G3 to 1,000, G4 to 100,000 (Harder up to 999,999),
 * G5 to 1,000,000 (Harder up to 9,999,999). Tiers: number of digits, then the kind (plain first).
 * The solver (truefalse_solve.js) works out True or False from the prompt alone.
 */
(function (root) {
  'use strict';
  var Regen = (typeof module !== 'undefined' && module.exports) ? require('../regen.js') : root.Regen;
  var K = Regen.kit, ri = K.ri, pick = K.pick, shuffle = K.shuffle, fmt = K.fmt, nd = K.nd, digitAt = K.digitAt, PLACE = K.PLACE, unitWord = K.unitWord;

  var ITEMS = ['True', 'False'];
  var MAXN = { PK: 20, K: 20, G1: 99, G2: 999, G3: 999, G4: 999999, G5: 9999999 };
  var DDEF = { PK: 2, K: 2, G1: 2, G2: 3, G3: 3, G4: 5, G5: 6 };
  var P10 = function (k) { return Math.pow(10, k); };

  // numbers with exactly D digits that the grade uses (min D can push past the grade's top number: 100 more, nearest 1,000)
  function maxFor(P, minD) { var m = MAXN[P.grade]; return nd(m) >= minD ? m : P10(minD) - 1; }
  function randIn(r, D, max) {
    var lo = D === 1 ? 1 : P10(D - 1), hi = Math.min(P10(D) - 1, max);
    if (lo > hi) throw new Error('truefalse: no number');
    return ri(r, lo, hi);
  }
  function hasZero(n) { return /0/.test(String(n)); }
  function plural(n, word) { return n === 1 ? word : word + 's'; }

  // keep only the tiers that can be made for this grade and params
  var OK = {};
  function makeable(type, all, P) {
    var key = type + '|' + P.grade + '|' + (P.delta || '') + (P.dir || '') + (P.place || '');
    if (!OK[key]) OK[key] = all.map(function (t) {
      for (var s = 1; s <= 4; s++) { try { Regen.TYPES[type].pick(K.mulberry(s * 7919), t, P); return true; } catch (e) { /* try again */ } }
      return false;
    });
    return all.filter(function (t, i) { return OK[key][i]; });
  }
  function defaultAt(list, D) {
    for (var i = 0; i < list.length; i++) if (list[i].D === D && list[i].simple) return i;
    for (i = 0; i < list.length; i++) if (list[i].D >= D) return i;
    return 1;
  }

  // the common end of every build: story, prompt, choices, key
  // params.ask 'yesno' (11 Dec, the lesson's own question, like the check_* family): "Tiny says the number is 63.
  // Is Tiny correct?" regenerates as "Noor says: ... Is Noor right?" with A Yes, B No.
  function finishTF(v, P, statement, truth, steps, mistake, meta) {
    var r = K.mulberry(v.ctx || 1), right = truth ? 0 : 1, yn = P.ask === 'yesno', items = yn ? ['Yes', 'No'] : ITEMS;
    var name = P.story || yn ? K.storyName(r) : '';
    steps.push({ text: yn ? (truth ? 'So ' + name + ' is right.' : 'So ' + name + ' is not right.') : (truth ? 'So the statement is true.' : 'So the statement is false.'), change: items[right],
      say: (truth ? 'It matches. ' : 'It does not match. ') + 'Circle ' + items[right] + '.' });
    var why = ['', ''];
    if (yn) mistake = mistake.replace(/^Choosing False/, 'Choosing No');   // the choices are Yes and No
    why[1 - right] = mistake;
    return {
      prompt: yn ? 'Is ' + name + ' right?' : 'True or False?', frame: statement, story: name ? name + ' says:' : '', picture: '',
      ans: [items[right]], choices: { items: items.slice(), right: right, why: why },
      steps: steps, mistake: mistake, meta: meta
    };
  }

  // ======================================================================== tf_compare: 52 > 48.
  Regen.register('tf_compare', {
    label: 'True or False: compare with < and >', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: {},
    tiers: function (P) {
      var all = [{ D: 1, kind: 'far', simple: 1 }, { D: 1, kind: 'near' }];
      for (var D = 2; D <= 7; D++) {
        if (D > 2 || MAXN[P.grade] > 20) all.push({ D: D, kind: 'lead', simple: 1 });   // to 20, a different first digit always means 20
        all.push({ D: D, kind: 'digits' }); all.push({ D: D, kind: 'inner' });
      }
      return makeable('tf_compare', all, P);
    },
    defaultTier: function (P, list) { return defaultAt(list, DDEF[P.grade]); },
    pick: function (r, t, P) {
      var max = MAXN[P.grade];
      if (t.D > nd(max)) throw new Error('tf_compare: too big for the grade');
      var truth = r() < 0.5;   // True or False is drawn once, so a hard-to-make false statement never tips the mix
      for (var tries = 0; tries < 400; tries++) {
        var a, b;
        if (t.D === 1) {
          a = ri(r, 1, 9); b = ri(r, 1, 9);
          if (t.kind === 'far' && Math.abs(a - b) < 3) continue;
          if (t.kind === 'near' && Math.abs(a - b) !== 1) continue;
        } else if (t.kind === 'digits') {
          a = randIn(r, t.D, max); b = randIn(r, t.D - 1, max);
          if (String(b)[0] <= String(a)[0]) continue;          // the trap: the shorter number has the bigger first digit
        } else {
          a = randIn(r, t.D, max); b = randIn(r, t.D, max);
          var sa = String(a), sb = String(b);
          if (a === b) continue;
          if (t.kind === 'lead' && sa[0] === sb[0]) continue;
          if (t.kind === 'inner') {
            if (sa[0] !== sb[0]) continue;
            if (t.D >= 3) {                                     // the ones point the other way (a real trap)
              var j = 0; while (sa[j] === sb[j]) j++;
              if (j >= t.D - 1 || (sa[t.D - 1] > sb[t.D - 1]) === (a > b) || sa[t.D - 1] === sb[t.D - 1]) continue;
            }
          }
        }
        if (a === b) continue;
        var big = Math.max(a, b), small = Math.min(a, b), x, y, sym;
        if (truth) { if (r() < 0.5) { x = big; sym = '>'; y = small; } else { x = small; sym = '<'; y = big; } }
        else if (t.kind === 'digits' || t.kind === 'inner' || r() < 0.5) { x = small; sym = '>'; y = big; }
        else { x = big; sym = '<'; y = small; }
        return { x: x, sym: sym, y: y, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('tf_compare: no pair');
    },
    build: function (v, P) {
      var big = Math.max(v.x, v.y), small = Math.min(v.x, v.y), truth = v.sym === '>' ? v.x > v.y : v.x < v.y;
      var Db = nd(big), Ds = nd(small), steps = [];
      steps.push({ text: 'Read the sign.', change: v.sym === '>' ? '> is greater than' : '< is less than', say: 'The open side faces the greater number.' });
      var mistake;
      if (Db !== Ds) {
        steps.push({ text: 'Count the digits.', change: Db + ' digits and ' + Ds + (Ds === 1 ? ' digit' : ' digits'), say: 'More digits means a greater number.' });
        mistake = truth ? 'Choosing False by looking at the first digits; ' + fmt(big) + ' has more digits.' :
          'Comparing the first digits only. ' + fmt(big) + ' has more digits, so it is greater.';
      } else if (Db === 1) {
        steps.push({ text: 'Find both numbers on a number line.', change: v.x + ' and ' + v.y, say: 'The number further along is greater.' });
        mistake = truth ? 'Reading the sign the wrong way.' : 'The sign is turned around: ' + fmt(small) + ' < ' + fmt(big) + '.';
      } else {
        var sb = String(big), ss = String(small), j = 0; while (sb[j] === ss[j]) j++;
        var k = Db - 1 - j;
        steps.push({ text: 'Compare the ' + PLACE[k] + '. Start with the biggest place.', change: PLACE[k] + ': ' + sb[j] + ' and ' + ss[j], say: (j ? 'The places before are the same. ' : '') + sb[j] + ' is greater than ' + ss[j] + '.' });
        mistake = truth ? 'Choosing False by comparing the ones, not the biggest place.' :
          (j > 0 && sb[Db - 1] < ss[Db - 1] ? 'Comparing the ones, not the ' + PLACE[k] + '. ' + fmt(big) + ' is greater.' : 'The sign is turned around: ' + fmt(big) + ' > ' + fmt(small) + '.');
      }
      steps.push({ text: 'Find the greater number.', change: fmt(big) + ' > ' + fmt(small), say: fmt(big) + ' is greater than ' + fmt(small) + '.' });
      return finishTF(v, P, fmt(v.x) + ' ' + v.sym + ' ' + fmt(v.y) + '.', truth, steps, mistake, { x: v.x, y: v.y, truth: truth, max: big });
    },
    demo: [
      { label: 'K, 7 > 4', params: { grade: 'K', tier: 0 }, values: { x: 7, sym: '>', y: 4, ctx: 3 }, src: 'KG · Less than, greater than, equal to · You Do: "Asma says: 7 > 4. Circle True or False." (exact)' },
      { label: 'G4, 32,011 > 31,520', params: { grade: 'G4', tier: 13 }, values: { x: 32011, sym: '>', y: 31520, ctx: 5 }, src: 'Grade 4 · Compare and order numbers to 100,000 · You Do: "32,011 > 31,520. Circle True or False." (exact)' },
      { label: 'G4, 7,489 > 74,890', params: { grade: 'G4', tier: 12 }, values: { x: 7489, sym: '>', y: 74890, ctx: 8 }, src: 'Grade 4 · Compare and order numbers to 1,000,000 · We Do: "7,489 > 74,890 because 7 > 4." (exact numbers)' }
    ]
  });

  // ======================================================================== tf_moreless: 10 more than 96 is 106.
  Regen.register('tf_moreless', {
    label: 'True or False: 1, 10, 100 ... more or less', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: {},
    tiers: function (P) {
      var k = Math.round(Math.log10(P.delta || 1)), Dmax = nd(maxFor(P, k + 2)), all = [];
      for (var D = k + 1; D <= Dmax; D++) { all.push({ D: D, cross: false, simple: 1 }); all.push({ D: D, cross: true }); }
      return makeable('tf_moreless', all, P);
    },
    defaultTier: function (P, list) { return defaultAt(list, Math.max(DDEF[P.grade], Math.round(Math.log10(P.delta || 1)) + 1)); },
    pick: function (r, t, P) {
      var d = P.delta || 1, k = Math.round(Math.log10(d)), dir = P.dir || 'more', max = maxFor(P, k + 2);
      var truth = r() < 0.5;
      for (var tries = 0; tries < 400; tries++) {
        var n = randIn(r, t.D, max), dk = digitAt(n, k), cross = dir === 'more' ? dk === 9 : dk === 0;
        if (cross !== t.cross) continue;
        if (dir === 'less' && n - d < 0) continue;
        if (n % P10(k + 1) === 0 && !t.cross) continue;
        var m = dir === 'more' ? n + d : n - d, c = m, opts = [];
        if (!truth) {
          if (t.cross && dir === 'more' && Math.floor(n / P10(k + 1)) > 0) opts.push(n - 9 * d);   // 9 → 0, no exchange
          if (t.cross && dir === 'less') opts.push(n + 9 * d);                                       // 0 → 9, no exchange
          opts.push(dir === 'more' ? n - d : n + d);                                                 // went the wrong way
          if (k > 0) opts.push(dir === 'more' ? n + d / 10 : n - d / 10);                            // wrong place (smaller)
          if (!t.cross && digitAt(n, k + 1) !== (dir === 'more' ? 9 : 0) && n >= P10(k + 1)) opts.push(dir === 'more' ? n + d * 10 : n - d * 10); // wrong place (bigger)
          opts = opts.filter(function (x) { return x >= 0 && x !== m; });
          if (!opts.length) continue;
          c = pick(r, opts);
        }
        return { n: n, c: c, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('tf_moreless: no number');
    },
    build: function (v, P) {
      var d = P.delta || 1, k = Math.round(Math.log10(d)), dir = P.dir || 'more', more = dir === 'more';
      var m = more ? v.n + d : v.n - d, dk = digitAt(v.n, k), cross = more ? dk === 9 : dk === 0, truth = v.c === m, steps = [];
      steps.push({ text: 'Find the ' + PLACE[k] + ' digit.', change: PLACE[k] + ': ' + dk, say: fmt(d) + ' ' + dir + ': look at the ' + PLACE[k] + '.' });
      if (!cross) steps.push({ text: fmt(d) + ' ' + dir + ': ' + (more ? 'add' : 'take away') + ' 1 ' + K.PLACE1[k] + '.', change: dk + ' → ' + (more ? dk + 1 : dk - 1) + ' ' + unitWord(k, more ? dk + 1 : dk - 1), say: 'Only the ' + PLACE[k] + ' digit changes.' });
      else if (more) steps.push({ text: '10 ' + PLACE[k] + ' make 1 ' + K.PLACE1[k + 1] + '. Exchange.', change: '9 → 10 ' + PLACE[k] + ' → 0', say: 'A place holds only one digit.' });
      else steps.push({ text: 'No ' + PLACE[k] + '. Exchange 1 ' + K.PLACE1[k + 1] + ' first.', change: '0 → 10 → 9 ' + PLACE[k], say: 'There are 0 ' + PLACE[k] + ', so we exchange first.' });
      steps.push({ text: 'Read the new number.', change: fmt(m), say: fmt(d) + ' ' + dir + ' than ' + fmt(v.n) + ' is ' + fmt(m) + '.' });
      steps.push({ text: 'Compare with ' + fmt(v.c) + '.', change: truth ? 'the same' : fmt(m) + ', not ' + fmt(v.c), say: truth ? 'The statement says ' + fmt(v.c) + ' too.' : 'The statement says ' + fmt(v.c) + '.' });
      var mistake;
      if (truth) mistake = 'Choosing False: ' + (cross ? 'forgetting the exchange.' : k === 0 ? 'counting the wrong way.' : 'changing the wrong place.');
      else if (v.c === (more ? v.n - 9 * d : v.n + 9 * d)) mistake = 'No exchange: the next place did not change. It is ' + fmt(m) + '.';
      else if (v.c === (more ? v.n - d : v.n + d)) mistake = 'Went the wrong way: that is ' + fmt(d) + (more ? ' less' : ' more') + '. It is ' + fmt(m) + '.';
      else mistake = 'The wrong place changed. ' + fmt(d) + ' ' + dir + ' changes the ' + PLACE[k] + ': ' + fmt(m) + '.';
      return finishTF(v, P, fmt(d) + ' ' + dir + ' than ' + fmt(v.n) + ' is ' + fmt(v.c) + '.', truth, steps, mistake, { n: v.n, c: v.c, truth: truth, cross: cross, max: v.n });
    },
    demo: [
      { label: 'K, 1 more than 5', params: { grade: 'K', delta: 1, dir: 'more', tier: 0 }, values: { n: 5, c: 4, ctx: 2 }, src: 'KG · 1 more · We Do: "Luay says: 1 more than 5 is 4. Circle True or False." (exact)' },
      { label: 'K, 1 less than 6', params: { grade: 'K', delta: 1, dir: 'less', tier: 0 }, values: { n: 6, c: 7, ctx: 4 }, src: 'KG · 1 less · We Do: "Jaber says: 1 less than 6 is 7." (exact)' },
      { label: 'G4, 100 less than 2,062', params: { grade: 'G4', delta: 100, dir: 'less', tier: 2 }, values: { n: 2062, c: 2962, ctx: 6 }, src: 'Grade 4 · 10, 100, 1,000 ... more or less · We Do: "100 less than 2,062 is 2,962." (exact)' },
      { label: 'G4, 10 more than 312,368', params: { grade: 'G4', delta: 10, dir: 'more', tier: 8 }, values: { n: 312368, c: 312468, ctx: 9 }, src: 'Grade 4 · 10, 100, 1,000 ... more or less · You Do: "10 more than 312,368 ..." (modeled: the claim shows a wrong-place mistake)' }
    ]
  });

  // ======================================================================== tf_place: 3 tens and 5 ones is 35. / In 4,738, the 7 is worth 700.
  var PLACE_KINDS = ['units', 'zero', 'value', 'valuezero'];
  function unitsText(n) {
    var bits = [];
    for (var k = nd(n) - 1; k >= 0; k--) { var d = digitAt(n, k); if (d) bits.push(d + ' ' + unitWord(k, d)); }
    return bits.length === 1 ? bits[0] : bits.slice(0, -1).join(', ') + ' and ' + bits[bits.length - 1];
  }
  Regen.register('tf_place', {
    label: 'True or False: place value', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: {},
    tiers: function (P) {
      var all = [];
      for (var D = 2; D <= 7; D++) {
        if (D <= 3) { all.push({ D: D, kind: 'units', simple: 1 }); all.push({ D: D, kind: 'zero' }); }
        all.push({ D: D, kind: 'value', simple: 1 });
        if (D >= 3) all.push({ D: D, kind: 'valuezero' });
      }
      return makeable('tf_place', all, P);
    },
    defaultTier: function (P, list) { return defaultAt(list, DDEF[P.grade]); },
    pick: function (r, t, P) {
      var max = MAXN[P.grade];
      if (t.D > nd(max)) throw new Error('tf_place: too big for the grade');
      var truth = r() < 0.5;
      for (var tries = 0; tries < 400; tries++) {
        var n = randIn(r, t.D, max), s = String(n), c, opts = [], ctx = Math.floor(r() * 1e9);
        if (t.kind === 'units' || t.kind === 'zero') {
          if ((t.kind === 'zero') !== hasZero(n)) continue;
          if (t.kind === 'zero' && t.D === 3 && n % 100 === 0) continue;
          if (truth) return { form: 'units', n: n, c: n, ctx: ctx };
          if (t.kind === 'units') {
            if (t.D === 2) { if (s[0] !== s[1]) opts.push(Number(s[1] + s[0])); opts.push(Number(s[0] + '0' + s[1])); }
            else { if (s[1] !== s[2]) opts.push(Number(s[0] + s[2] + s[1])); if (s[0] !== s[2]) opts.push(Number(s.split('').reverse().join(''))); }
          } else {
            opts.push(Number(s.replace(/0/g, '')));                                  // the 0 left out
            if (t.D === 3 && n % 10 !== 0 && digitAt(n, 1) === 0) opts.push(n - n % 10 + (n % 10) * 10); // the ones put in the tens
          }
          opts = opts.filter(function (x) { return x !== n; });
          if (!opts.length) continue;
          return { form: 'units', n: n, c: pick(r, opts), ctx: ctx };
        }
        // value: one digit's worth
        if (t.kind === 'value' && hasZero(n)) continue;
        var ks = [];
        for (var k = 1; k < t.D; k++) {
          var d = digitAt(n, k);
          if (!d || s.split(String(d)).length !== 2) continue;
          if (t.kind === 'valuezero' && !/0/.test(s.slice(t.D - k))) continue;   // a 0 below the digit
          ks.push(k);
        }
        if (!ks.length) continue;
        k = pick(r, ks); d = digitAt(n, k);
        var val = d * P10(k);
        if (truth) return { form: 'value', n: n, k: k, c: val, ctx: ctx };
        if (t.kind === 'valuezero') opts.push(d * P10(k - 1));                     // a 0 not counted
        else { opts.push(d); if (k > 1) opts.push(d * P10(k - 1)); if (k + 1 <= nd(MAXN[P.grade])) opts.push(d * P10(k + 1)); }
        opts = opts.filter(function (x) { return x !== val; });
        return { form: 'value', n: n, k: k, c: pick(r, opts), ctx: ctx };
      }
      throw new Error('tf_place: no number');
    },
    build: function (v, P) {
      var steps = [], truth, statement, mistake, s = String(v.n), D = s.length, kind;
      if (v.form === 'units') {
        kind = hasZero(v.n) ? 'zero' : 'units';
        truth = v.c === v.n;
        statement = unitsText(v.n) + ' is ' + fmt(v.c) + '.';
        var cols = [];
        for (var k = D - 1; k >= 0; k--) cols.push(K.PLACE_SHORT[k] + ' ' + digitAt(v.n, k));
        steps.push({ text: 'Write each digit in its place.', change: cols.join(' | '), say: 'Start with the biggest place.' });
        if (kind === 'zero') steps.push({ text: 'A place with nothing gets a 0.', change: '0 holds the place', say: 'Zero holds the place.' });
        steps.push({ text: 'Read the number.', change: fmt(v.n), say: unitsText(v.n) + ' is ' + fmt(v.n) + '.' });
        if (truth) mistake = kind === 'zero' ? 'Choosing False: thinking the 0 is not needed.' : 'Choosing False: reading the places in the wrong order.';
        else if (kind === 'zero' && v.c === Number(s.replace(/0/g, ''))) mistake = 'The 0 is left out. A place with nothing needs a 0: ' + fmt(v.n) + '.';
        else if (kind === 'zero') mistake = 'A digit is in the wrong place. It is ' + fmt(v.n) + '.';
        else if (String(v.c).length > D) mistake = 'Writing ' + fmt(v.n - v.n % 10) + ' and then ' + (v.n % 10) + '. It is ' + fmt(v.n) + '.';
        else mistake = 'The places are swapped. It is ' + fmt(v.n) + '.';
      } else {
        var d = digitAt(v.n, v.k), val = d * P10(v.k);
        kind = /0/.test(s.slice(D - v.k)) ? 'valuezero' : 'value';
        truth = v.c === val;
        statement = 'In ' + fmt(v.n) + ', the ' + d + ' is worth ' + fmt(v.c) + '.';
        steps.push({ text: 'Find the ' + d + '. Name its place.', change: PLACE[v.k], say: 'The ' + d + ' is in the ' + PLACE[v.k] + ' place.' });
        if (kind === 'valuezero') steps.push({ text: 'Count every place, the 0s too.', change: v.k + ' places after the ' + d, say: 'Zeros hold places. Count them.' });
        steps.push({ text: d + ' ' + unitWord(v.k, d) + ' is worth ' + fmt(val) + '.', change: fmt(val), say: 'The value of the ' + d + ' is ' + fmt(val) + '.' });
        if (truth) mistake = 'Choosing False: giving the digit, not its value.';
        else if (v.c === d) mistake = 'The digit, not its value. The ' + d + ' is worth ' + fmt(val) + '.';
        else if (kind === 'valuezero') mistake = 'A 0 place is not counted. The ' + d + ' is worth ' + fmt(val) + '.';
        else mistake = 'The wrong place. The ' + d + ' is in the ' + PLACE[v.k] + ': ' + fmt(val) + '.';
      }
      steps.push({ text: 'Compare with ' + fmt(v.c) + '.', change: truth ? 'the same' : 'not the same', say: 'The statement says ' + fmt(v.c) + '.' });
      return finishTF(v, P, statement, truth, steps, mistake, { n: v.n, c: v.c, truth: truth, kind: kind, max: v.n });
    },
    demo: [
      { label: 'K, 1 ten and 4 ones', params: { grade: 'K', tier: 0 }, values: { form: 'units', n: 14, c: 41, ctx: 1 }, src: 'KG · Understand 14, 15 and 16 · We Do: "Esraa says: 1 ten and 4 ones is 41." (exact)' },
      { label: 'G1, 3 tens and 5 ones', params: { grade: 'G1', tier: 0 }, values: { form: 'units', n: 35, c: 53, ctx: 7 }, src: 'Grade 1 · Use a place value chart · You Do: "3 tens and 5 ones is 53. True or False" (exact)' },
      { label: 'G1, 2 tens', params: { grade: 'G1', tier: 1 }, values: { form: 'units', n: 20, c: 2, ctx: 4 }, src: 'Grade 1 · Numbers to 20 · You Do: "Jaber makes a number with 2 tens. Jaber says: That is 2." (exact)' },
      { label: 'G4, 40,020', params: { grade: 'G4', tier: 10 }, values: { form: 'value', n: 40020, k: 4, c: 4000, ctx: 2 }, src: 'Grade 4 · Numbers to 100,000 · We Do: "40,020 is 4,020." (modeled: the 4 is worth 40,000)' }
    ]
  });

  // ======================================================================== tf_partition: 538 = 500 + 30 + 8.
  function pvParts(n) { var out = []; for (var k = nd(n) - 1; k >= 0; k--) { var d = digitAt(n, k); if (d) out.push(d * P10(k)); } return out; }
  Regen.register('tf_partition', {
    label: 'True or False: break apart (expanded form)', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: {},
    tiers: function (P) {
      var all = [{ D: 2, kind: 'plain', lo: 11, hi: 15, simple: 1 }, { D: 2, kind: 'plain', lo: 16, simple: 1 }, { D: 2, kind: 'order' }, { D: 2, kind: 'flex' }];
      for (var D = 3; D <= 7; D++) { all.push({ D: D, kind: 'plain', simple: 1 }); all.push({ D: D, kind: 'order' }); all.push({ D: D, kind: 'zero' }); all.push({ D: D, kind: 'flex' }); }
      return makeable('tf_partition', all, P);
    },
    defaultTier: function (P, list) {
      var D = DDEF[P.grade];
      for (var i = list.length - 1; i >= 0; i--) if (list[i].D === D && list[i].simple) return i;
      return 1;
    },
    pick: function (r, t, P) {
      var max = MAXN[P.grade];
      if (t.D > nd(max)) throw new Error('tf_partition: too big for the grade');
      var truth = r() < 0.5;
      for (var tries = 0; tries < 400; tries++) {
        var n = t.lo ? ri(r, t.lo, Math.min(t.hi || 99, max)) : randIn(r, t.D, max);
        if (t.kind === 'order' && t.D > 3) {                    // big numbers: 3 or 4 parts, the other places 0
          var pos = shuffle(r, Array.from({ length: t.D - 1 }, function (x, i) { return i; })).slice(0, ri(r, 2, 3));
          n = ri(r, 1, 9) * P10(t.D - 1);
          pos.forEach(function (q) { n += ri(r, 1, 9) * P10(q); });
          if (n > max) continue;
        }
        var s = String(n), ctx = Math.floor(r() * 1e9);
        if (n % 10 === 0 && t.kind !== 'zero') continue;
        var parts = pvParts(n), opts = [];
        if (t.kind === 'plain') {
          if (hasZero(n)) continue;
          if (truth) return { form: 'eq', n: n, parts: parts, ctx: ctx };
          var j = ri(r, 0, parts.length - 2), dig = parts.slice(); dig[j] = Number(String(parts[j])[0]);        // one part written as its digit
          opts.push(dig);
          if (t.D === 3) opts.push(parts.map(function (p) { return Number(String(p)[0]); }));                 // only the digits
          return { form: 'eq', n: n, parts: pick(r, opts), ctx: ctx };
        }
        if (t.kind === 'flex') {
          if (hasZero(n) || s[0] === '1') continue;
          var a = parts.slice(), k1 = t.D - 1;
          a[0] = (Number(s[0]) - 1) * P10(k1);
          a[1] = parts[1] + (truth ? P10(k1) : 0);            // false: 1 ten moved but not added to the next part
          return { form: 'eq', n: n, parts: a, ctx: ctx };
        }
        if (t.kind === 'order') {
          if (t.D <= 3 ? hasZero(n) : parts.length > 4) continue;            // big numbers: 4 parts at most, like the lessons
          if (parts.length < 2) continue;
          var shown = shuffle(r, parts);
          if (shown.join() === parts.join()) continue;
          if (truth) return { form: 'sum', parts: shown, c: n, ctx: ctx };
          if (t.D <= 3) opts.push(Number(shown.map(function (p) { return String(p)[0]; }).join('')));        // digits in the order shown
          else {
            var p = pick(r, shown.filter(function (x) { return x !== parts[0]; })), pk = nd(p) - 1;
            if (digitAt(n, pk + 1) === 0 && pk + 1 < t.D) opts.push(n - p + p * 10);                       // a part one place too high
            if (pk > 0 && digitAt(n, pk - 1) === 0) opts.push(n - p + p / 10);                               // a part one place too low
          }
          opts = opts.filter(function (x) { return x !== n; });
          if (!opts.length) continue;
          return { form: 'sum', parts: shown, c: pick(r, opts), ctx: ctx };
        }
        // zero: a 0 inside the number; parts in place value order
        if (!/0/.test(s.slice(1)) || parts.length < 2) continue;
        if (truth) return { form: 'sum', parts: parts, c: n, ctx: ctx };
        opts.push(Number(s.replace(/0/g, '')));                                                              // the 0s left out
        var low = parts[parts.length - 1], lk = nd(low) - 1;
        for (var zk = lk + 1; zk < t.D; zk++) if (digitAt(n, zk) === 0) { opts.push(n - low + Number(String(low)[0]) * P10(zk)); break; } // a part in a 0 place
        opts = opts.filter(function (x) { return x !== n; });
        return { form: 'sum', parts: parts, c: pick(r, opts), ctx: ctx };
      }
      throw new Error('tf_partition: no number');
    },
    build: function (v, P) {
      var sum = v.parts.reduce(function (a, b) { return a + b; }, 0), plus = v.parts.map(fmt).join(' + '), steps = [], truth, statement, mistake, n;
      if (v.form === 'eq') {
        n = v.n; truth = sum === n; statement = fmt(n) + ' = ' + plus + '.';
        var flex = String(v.parts[0])[0] !== String(n)[0];
        steps.push({ text: 'Say the value of each part.', change: plus, say: 'Each part is worth what it shows.' });
        steps.push({ text: 'Add the parts.', change: plus + ' = ' + fmt(sum), say: 'Put the parts back together.' });
        steps.push({ text: 'Compare with ' + fmt(n) + '.', change: truth ? 'the same' : fmt(sum) + ', not ' + fmt(n), say: 'Do the parts make ' + fmt(n) + '?' });
        if (truth) mistake = flex ? 'Choosing False: ' + plus + ' is a new way to make ' + fmt(n) + '.' : 'Choosing False without adding the parts.';
        else if (flex) mistake = '1 ' + K.PLACE1[nd(n) - 1] + ' was taken away but not added to the next part.';
        else mistake = 'A digit, not its value: ' + fmt(n) + ' = ' + pvParts(n).map(fmt).join(' + ') + '.';
      } else {
        n = sum; truth = v.c === n; statement = plus + ' = ' + fmt(v.c) + '.';
        var sorted = v.parts.slice().sort(function (a, b) { return b - a; }), inOrder = sorted.join() === v.parts.join();
        if (!inOrder) steps.push({ text: 'Put the parts in place value order.', change: sorted.map(fmt).join(' + '), say: 'Start with the biggest part.' });
        else steps.push({ text: 'Put each digit in its place.', change: sorted.map(fmt).join(' + '), say: 'Each part fills one place.' });
        if (/0/.test(String(n))) steps.push({ text: 'A place with no part gets a 0.', change: '0 holds the place', say: 'Zero holds the place.' });
        steps.push({ text: 'Write the number.', change: fmt(n), say: 'The parts make ' + fmt(n) + '.' });
        steps.push({ text: 'Compare with ' + fmt(v.c) + '.', change: truth ? 'the same' : 'not the same', say: 'The statement says ' + fmt(v.c) + '.' });
        if (truth) mistake = inOrder ? 'Choosing False: forgetting the 0 that holds a place.' : 'Choosing False: writing the digits in the order shown.';
        else if (!inOrder && v.c === Number(v.parts.map(function (p) { return String(p)[0]; }).join(''))) mistake = 'The digits are written in the order shown. It is ' + fmt(n) + '.';
        else if (v.c === Number(String(n).replace(/0/g, ''))) mistake = 'The 0s that hold places are left out. It is ' + fmt(n) + '.';
        else mistake = 'A part is in the wrong place. It is ' + fmt(n) + '.';
      }
      return finishTF(v, P, statement, truth, steps, mistake, { n: n, truth: truth, max: n });
    },
    demo: [
      { label: 'G1, 7 + 60 = 76', params: { grade: 'G1', tier: 2 }, values: { form: 'sum', parts: [7, 60], c: 76, ctx: 3 }, src: 'Grade 1 · Write numbers to 100 in expanded form · Exit ticket: "Is 7 + 60 = 76? Circle True or False." (exact)' },
      { label: 'G1, 56 = 40 + 6', params: { grade: 'G1', tier: 3 }, values: { form: 'eq', n: 56, parts: [40, 6], ctx: 5 }, src: 'Grade 1 · Break apart numbers to 100 in different ways · We Do: "Bilal says: 56 = 40 + 6." (exact)' },
      { label: 'G2, 538 = 500 + 3 + 8', params: { grade: 'G2' }, values: { form: 'eq', n: 538, parts: [500, 3, 8], ctx: 2 }, src: 'Grade 2 · Break apart numbers to 1,000 · You Do: "538 = 500 + 3 + 8. Circle True or False." (exact)' },
      { label: 'G4, 900,000 + 4,000 + 6', params: { grade: 'G4', tier: 18 }, values: { form: 'sum', parts: [900000, 4000, 6], c: 904600, ctx: 6 }, src: 'Grade 4 · Read and write numbers to 1,000,000 · You Do: "900,000 + 4,000 + 6 = 904,600." (exact)' }
    ]
  });

  // ======================================================================== tf_round: 4,050 rounded to the nearest 100 is 4,100.
  Regen.register('tf_round', {
    label: 'True or False: rounding', grades: ['G2', 'G3', 'G4', 'G5'],
    defaults: {},
    tiers: function (P) {
      var k = Math.round(Math.log10(P.place || 10)), Dmax = nd(maxFor(P, k + 1)), all = [];
      for (var D = k + 1; D <= Dmax; D++) { all.push({ D: D, kind: 'clear', simple: 1 }); all.push({ D: D, kind: 'half' }); all.push({ D: D, kind: 'bridge' }); }
      return makeable('tf_round', all, P);
    },
    defaultTier: function (P, list) { return defaultAt(list, Math.max(DDEF[P.grade], Math.round(Math.log10(P.place || 10)) + 1)); },
    pick: function (r, t, P) {
      var p = P.place || 10, k = Math.round(Math.log10(p)), max = maxFor(P, k + 1);
      var truth = r() < 0.5;
      for (var tries = 0; tries < 600; tries++) {
        var n = randIn(r, t.D, max), dd = digitAt(n, k - 1), dk = digitAt(n, k);
        if (n % p === 0) continue;
        if (t.kind === 'clear' && (dd === 5 || dk === 9)) continue;
        if (t.kind === 'half' && (dd !== 5 || dk === 9)) continue;
        if (t.kind === 'bridge' && (dd < 5 || dk !== 9)) continue;
        var ans = K.roundTo(n, p), lo = Math.floor(n / p) * p;
        if (ans === 0) continue;
        if (truth) return { n: n, c: ans, ctx: Math.floor(r() * 1e9) };
        var opts = [ans === lo ? lo + p : lo];                                      // rounded the wrong way
        if (t.kind === 'clear' && k >= 2 && n % (p / 10) !== 0) opts.push(K.roundTo(n, p / 10));   // rounded to the wrong place
        opts = opts.filter(function (x) { return x !== ans && x > 0; });
        if (!opts.length) continue;
        return { n: n, c: pick(r, opts), ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('tf_round: no number');
    },
    build: function (v, P) {
      var p = P.place || 10, k = Math.round(Math.log10(p)), lo = Math.floor(v.n / p) * p, hi = lo + p, dd = digitAt(v.n, k - 1);
      var ans = K.roundTo(v.n, p), truth = v.c === ans, steps = [];
      steps.push({ text: 'Find the two multiples of ' + fmt(p) + '.', change: fmt(lo) + ' and ' + fmt(hi), say: fmt(v.n) + ' is between ' + fmt(lo) + ' and ' + fmt(hi) + '.' });
      steps.push({ text: 'Look at the ' + PLACE[k - 1] + ' digit.', change: dd + (dd >= 5 ? ': 5 or more, round up' : ': less than 5, round down'), say: dd === 5 ? 'Halfway or more: we round up.' : 'Is it 5 or more?' });
      steps.push({ text: 'Round.', change: fmt(ans), say: fmt(v.n) + ' rounded to the nearest ' + fmt(p) + ' is ' + fmt(ans) + '.' });
      steps.push({ text: 'Compare with ' + fmt(v.c) + '.', change: truth ? 'the same' : 'not the same', say: 'The statement says ' + fmt(v.c) + '.' });
      var mistake;
      if (truth) mistake = 'Choosing False: ' + (dd === 5 ? 'thinking 5 rounds down.' : 'looking at the wrong digit.');
      else if (v.c === lo || v.c === hi) mistake = (dd === 5 ? 'Rounding 5 down. Halfway rounds up: ' : 'Rounded the wrong way: ') + fmt(ans) + '.';
      else mistake = 'Rounded to the nearest ' + fmt(p / 10) + ', not ' + fmt(p) + '. It is ' + fmt(ans) + '.';
      return finishTF(v, P, fmt(v.n) + ' rounded to the nearest ' + fmt(p) + ' is ' + fmt(v.c) + '.', truth, steps, mistake, { n: v.n, c: v.c, truth: truth, max: v.n });
    },
    demo: [
      { label: 'G3, 523 to the nearest 100', params: { grade: 'G3', place: 100, tier: 0 }, values: { n: 523, c: 520, ctx: 4 }, src: 'Grade 3 · Round to the nearest 100 · We Do: "Dhiyab says 523 rounded to the nearest 100 is 520." (exact)' },
      { label: 'G4, 53,555 to the nearest 10,000', params: { grade: 'G4', place: 10000, tier: 0 }, values: { n: 53555, c: 60000, ctx: 6 }, src: 'Grade 4 · Round within 100,000 · We Do: "53,555 rounded to the nearest 10,000 is 60,000." (exact)' },
      { label: 'G4, 849,999 to the nearest 100,000', params: { grade: 'G4', place: 100000, tier: 0 }, values: { n: 849999, c: 900000, ctx: 1 }, src: 'Grade 4 · Round within 1,000,000 · You Do: "849,999 rounds to 900,000 (nearest 100,000)." (exact)' },
      { label: 'G5, 4,050 to the nearest 100', params: { grade: 'G5', place: 100, tier: 4 }, values: { n: 4050, c: 4000, ctx: 8 }, src: 'Grade 5 · Round any integer (modeled: a halfway number)' }
    ]
  });
})(typeof window !== 'undefined' ? window : this);
