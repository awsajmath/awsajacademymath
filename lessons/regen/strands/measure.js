/* Elementary Math: Regenerate engine, Measurement strand, round 1: the kinds that need no new picture
 * (strand id measurement in lessons/intervention/pathways.json; its time and money lessons included), and the mean
 * (strand statistics-data).
 *
 * Load after lessons/regen/regen.js. Registers its types with Regen.register(type, def) and uses Regen.kit.
 * Types (each in the lesson's own words and frame; params from lessons/regen/strands/measure_params.py):
 *   measure_convert   one unit to another: 3 minutes = [] seconds, 7,000 m = [] km, 3.5 m = [] cm (1 to 3 lines)  G1 to G5
 *   measure_join      two units to one: 2 minutes and 17 seconds = [] seconds, QR 3 and 7 dh = [] dh, 2 kg 300 g = [] g  G1 to G5
 *   measure_split     one unit to two: 52 days = [] weeks and [] days, 718 dh = QR [] and [] dh                  G2 to G5
 *   measure_money     add, subtract and give change in riyals and dirhams: QR [] and [] dh                        G2 to G3
 *   measure_time24    a.m. and p.m. times on the 24-hour clock, and back                                         G3
 *   measure_perimeter the perimeter from given side lengths (rectangle, regular polygon), and back to a side   G3 to G4
 *   measure_compare   compare two amounts with < > =: 3 m [] 30 cm, 4 minutes [] 250 seconds, QR 7 and 43 dh [] QR 7 and 34 dh  K to G5
 *   stats_mean        the mean of a list of numbers, and the total from the mean                                 G5
 * Answers that are not one plain number (a time, an amount in riyals and dirhams, weeks and days) climb Tim's answer-style
 * ladder (11 Dec; handoff mockup q2b-answer-style-by-level.png): Easier = lettered choices whose wrong options are real
 * mistakes, Same = digit boxes with fixed printed words ("QR [] and [] dh", "[]:[]"), Harder = a writing line whose key
 * lists every right way to write the answer. Those types set def.formLadder: each size of numbers has three tiers, one per
 * answer form (tier field af: 'abc', 'box', 'line'), so Easier, Same and Harder are one step apart.
 * Money: QR beside amounts, "riyals" and "dirhams" in words; 100 dh = QR 1 (the Qatari dirham).
 * No pictures: every number is in the words. Solvers: measure_test.js (they read the words, never the engine's values).
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? require('../regen.js') : null);
  if (!Regen || !Regen.register) throw new Error('measure.js: load regen.js first');
  var K = Regen.kit, ri = K.ri, pick = K.pick, shuffle = K.shuffle, fmt = K.fmt;
  var MINUS = '−';

  // ------------------------------------------------------------ units
  // name: one / many (time: words in the frame; metric: the symbol in the frame, the word in "Convert ... to centimeters")
  var U = {
    s: ['second', 'seconds'], min: ['minute', 'minutes'], h: ['hour', 'hours'], day: ['day', 'days'], week: ['week', 'weeks'],
    month: ['month', 'months'], year: ['year', 'years'],
    mm: ['mm', 'mm', 'millimeters'], cm: ['cm', 'cm', 'centimeters'], m: ['m', 'm', 'meters'], km: ['km', 'km', 'kilometers'],
    g: ['g', 'g', 'grams'], kg: ['kg', 'kg', 'kilograms'], mL: ['mL', 'mL', 'milliliters'], L: ['L', 'L', 'liters'],
    dh: ['dh', 'dh', 'dirhams'], QR: ['QR', 'QR', 'riyals'],
    inch: ['inch', 'inches'], ft: ['foot', 'feet'], yd: ['yard', 'yards'], oz: ['ounce', 'ounces'], lb: ['pound', 'pounds'],
    cup: ['cup', 'cups'], pt: ['pint', 'pints'], qt: ['quart', 'quarts'], gal: ['gallon', 'gallons']
  };
  // big unit > small unit: how many small units make 1 big unit
  var FACT = {
    'min>s': 60, 'h>min': 60, 'day>h': 24, 'week>day': 7, 'year>month': 12, 'year>week': 52, 'year>day': 365,
    'cm>mm': 10, 'm>cm': 100, 'm>mm': 1000, 'km>m': 1000, 'kg>g': 1000, 'L>mL': 1000, 'QR>dh': 100,
    'ft>inch': 12, 'yd>ft': 3, 'yd>inch': 36, 'lb>oz': 16, 'gal>qt': 4, 'gal>pt': 8, 'qt>pt': 2, 'pt>cup': 2, 'qt>cup': 4
  };
  var TIME = { s: 1, min: 1, h: 1, day: 1, week: 1, month: 1, year: 1 };
  var CUST = { inch: 1, ft: 1, yd: 1, oz: 1, lb: 1, cup: 1, pt: 1, qt: 1, gal: 1 };
  function factor(a, b) { return FACT[a + '>' + b] || FACT[b + '>' + a] || 0; }
  function big(a, b) { return FACT[a + '>' + b] ? a : b; }
  function un(u, n) { return n === 1 ? U[u][0] : U[u][1]; }        // the unit beside a number
  function word(u) { return U[u][2] || U[u][1]; }                   // the unit in words ("centimeters", "hours")
  // an amount with its unit: "3 minutes", "4 kg", "QR 3"
  function amt(n, u) { return u === 'QR' ? 'QR ' + n : n + ' ' + un(u, typeof n === 'number' ? n : 2); }
  // exact decimals as integer units: dstr(475, 2) = "4.75" (no trailing zeros), with commas in the whole part
  function dstr(units, dp) {
    var s = String(units); while (s.length <= dp) s = '0' + s;
    var w = dp ? s.slice(0, s.length - dp) : s, f = dp ? s.slice(s.length - dp).replace(/0+$/, '') : '';
    return fmt(Number(w)) + (f ? '.' + f : '');
  }
  function band(n) { n = Math.abs(n); return n <= 5 ? 0 : n <= 10 ? 1 : n <= 20 ? 2 : n <= 99 ? 3 : 2 + String(Math.floor(n)).length; }
  function forms(sizes) {
    // each size, then its three answer forms (Easier lettered choices, Same boxes, Harder a writing line): one step apart
    var out = [];
    sizes.forEach(function (t) { ['abc', 'box', 'line'].forEach(function (af) { out.push(Object.assign({}, t, { af: af, simple: 1 })); }); });
    return out;
  }
  // 2 or 3 lettered choices (right first here; shuffled by the problem's own random numbers): [[text, why], ...]
  function choicesOf(r, right, wrong) {
    var seen = {}, items = [[right, '']];
    seen[right] = 1;
    // a wrong choice reads like an amount a child would write: no "QR 0 and ...", "... and 0 days"
    wrong.forEach(function (w) { if (w && w[0] && !seen[w[0]] && !/(?:^|\s)0 [a-z]|QR 0\b/.test(w[0]) && items.length < 3) { seen[w[0]] = 1; items.push(w); } });
    if (items.length < 2) throw new Error('measure: no wrong choice');
    var order = shuffle(r, items.map(function (x, i) { return i; }));
    return { items: order.map(function (i) { return items[i][0]; }), right: order.indexOf(0), why: order.map(function (i) { return items[i][1]; }) };
  }

  var D = {};

  // ================================================================ 1. one unit to another (plain numbers)
  // params.pairs = [[from, to], ...] (1 to 3 lines); params.ask: convert | bare (Convert.) | complete | find | change | howmany
  //   | arein (How many cm are in 3 m?) | writehow (Write how many cm are in 3 m.) | make (How many dirhams make QR 3?)
  //   | units (Convert inches to feet.) | none (no words: the frame alone)
  var CONV_SIZES = [{ s: 0, lo: 2, hi: 5, dp: 0 }, { s: 1, lo: 6, hi: 10, dp: 0 }, { s: 2, lo: 11, hi: 20, dp: 0 }, { s: 3, lo: 21, hi: 99, dp: 0 },
    { s: 4, lo: 1, hi: 20, dp: 1 }, { s: 5, lo: 1, hi: 9, dp: 2 }];
  function pairsOf(P) {
    var ps = (P.pairs && P.pairs.length ? P.pairs : [['h', 'min']]).filter(function (q) { return factor(q[0], q[1]); });
    return ps.length ? ps.slice(0, 3) : [['h', 'min']];
  }
  D.measure_convert = {
    label: 'Convert units: 3 minutes = [] seconds', grades: ['G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: { G1: 1, G2: 1, G3: 1, G4: 1, G5: 2 },
    tiers: function (P) {
      // decimals only where every line is metric and the decimal makes whole small units (cm>mm: tenths only)
      var ps = pairsOf(P), minF = Math.min.apply(null, ps.map(function (q) { return factor(q[0], q[1]); }));
      var metric = ps.every(function (q) { return !TIME[q[0]] && !CUST[q[0]] && q[0] !== 'QR' && q[1] !== 'QR'; });
      return CONV_SIZES.filter(function (t) { return !t.dp || metric && (gi(P.grade) >= 5) && minF >= Math.pow(10, t.dp); })
        .map(function (t) { return Object.assign({ simple: 1 }, t); });
    },
    pick: function (r, t, P) {
      var ps = pairsOf(P), lines = [];
      ps.forEach(function (q) {
        var f = factor(q[0], q[1]), u, tries = 0;
        do {
          // the big-unit amount, in units of 10^-dp
          u = t.dp ? ri(r, t.lo * Math.pow(10, t.dp), t.hi * Math.pow(10, t.dp)) : ri(r, t.lo, t.hi);
          tries++;
        } while (t.dp && (u % 10 === 0 || (f * u) % Math.pow(10, t.dp)) && tries < 200);
        lines.push({ from: q[0], to: q[1], u: u, dp: t.dp, f: f });
      });
      return { lines: lines, ask: P.ask || (ps.length > 1 ? 'bare' : 'convert'), fr: P.fr || 'eq' };
    },
    build: function (v) {
      var L = v.lines.map(function (x) {
        var bigU = big(x.from, x.to), toSmall = bigU === x.from, smallN = x.u * x.f / Math.pow(10, x.dp);
        var bigS = dstr(x.u, x.dp), smallS = fmt(smallN);
        return { from: x.from, to: x.to, f: x.f, toSmall: toSmall, give: toSmall ? bigS : smallS, ans: toSmall ? smallS : bigS };
      });
      var side = function (n, u) { return u === 'QR' ? 'QR ' + n : n + ' ' + (n === '1' ? U[u][0] : U[u][1]); };
      var one = L[0], prompt, frame;
      var lineOf = function (x) { return side(x.give, x.from) + ' = ' + (x.to === 'QR' ? 'QR []' : '[] ' + U[x.to][1]); };
      if (L.length > 1) { prompt = v.ask === 'complete' ? 'Complete.' : 'Convert.'; frame = L.map(lineOf).join('\n'); }
      else {
        prompt = v.ask === 'bare' ? 'Convert.' : v.ask === 'complete' ? 'Complete.' :
          v.ask === 'find' ? 'Find the ' + U[one.to][1] + ' in ' + side(one.give, one.from) + '.' :
          v.ask === 'change' ? 'Change ' + side(one.give, one.from) + ' to ' + word(one.to) + '.' :
          v.ask === 'howmany' ? 'How many ' + U[one.to][1] + ' in ' + side(one.give, one.from) + '?' :
          v.ask === 'arein' ? 'How many ' + U[one.to][1] + ' are in ' + side(one.give, one.from) + '?' :
          v.ask === 'writehow' ? 'Write how many ' + U[one.to][1] + ' are in ' + side(one.give, one.from) + '.' :
          v.ask === 'make' ? 'How many ' + word(one.to) + ' make ' + side(one.give, one.from) + '?' :
          v.ask === 'units' ? 'Convert ' + word(one.from) + ' to ' + word(one.to) + '.' :
          v.ask === 'none' ? '' :
          'Convert ' + side(one.give, one.from) + ' to ' + word(one.to) + '.';
        var unitOnly = { howmany: 1, arein: 1, writehow: 1, make: 1 };
        frame = unitOnly[v.ask] || (v.fr === 'unit' && v.ask !== 'bare' && v.ask !== 'complete' && v.ask !== 'units' && v.ask !== 'none') ? '[] ' + U[one.to][1] : lineOf(one);
      }
      var steps = [], facts = {};
      L.forEach(function (x) {
        var b = big(x.from, x.to), sm = b === x.from ? x.to : x.from, fact = amt(1, b) + ' = ' + fmt(x.f) + ' ' + U[sm][1];
        if (!facts[fact]) { facts[fact] = 1; steps.push({ text: 'Use the fact.', change: fact, say: 'Remember: ' + fact + '.' }); }
      });
      L.forEach(function (x, i) {
        var pre = L.length > 1 ? 'Line ' + (i + 1) + ': ' : '';
        steps.push(x.toSmall
          ? { text: pre + 'Multiply by ' + fmt(x.f) + '.', change: x.give + ' × ' + fmt(x.f) + ' = ' + x.ans, say: 'Big unit to small unit: there are more, so multiply.' }
          : { text: pre + 'Divide by ' + fmt(x.f) + '.', change: x.give + ' ÷ ' + fmt(x.f) + ' = ' + x.ans, say: 'Small unit to big unit: there are fewer, so divide.' });
      });
      if (steps.length > 6) steps = steps.slice(steps.length - 6);
      var last = L[L.length - 1];
      if (L.length === 1) steps.push({ text: 'Write the answer.', change: side(last.give, last.from) + ' = ' + side(last.ans, last.to), say: side(last.give, last.from) + ' is ' + side(last.ans, last.to) + '.' });
      var x0 = L[0], wrongF = x0.f === 60 ? 100 : x0.f === 100 ? 10 : x0.f === 1000 ? 100 : x0.f === 10 ? 100 : 10;
      return {
        prompt: prompt, frame: frame, picture: '', ans: L.map(function (x) { return x.ans; }), steps: steps.slice(-6),
        mistake: x0.toSmall ? 'Used ' + wrongF + ', not ' + fmt(x0.f) + ' (' + amt(1, x0.from) + ' = ' + fmt(x0.f) + ' ' + U[x0.to][1] + ').' : 'Multiplied, not divided: small unit to big unit is divide.',
        meta: { pairs: L.map(function (x) { return [x.from, x.to]; }) }
      };
    }
  };
  function gi(g) { return ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'].indexOf(g); }

  // ================================================================ 2. two units to one (plain number)
  // params.pair = [big, small]; params.ask: convert | bare | change | howmany; params.and: false writes "2 kg 300 g"
  var JOIN_SIZES = [{ s: 0, lo: 1, hi: 3 }, { s: 1, lo: 4, hi: 9 }, { s: 2, lo: 1, hi: 9, zero: 1 }, { s: 3, lo: 10, hi: 20 }];
  function pairOf(P, dflt) { var q = P.pair && factor(P.pair[0], P.pair[1]) ? P.pair : dflt; return [big(q[0], q[1]), big(q[0], q[1]) === q[0] ? q[1] : q[0]]; }
  function two(a, b, B, S, and) {
    if (B === 'QR') return 'QR ' + fmt(a) + ' and ' + fmt(b) + ' dh';
    return amt(a, B) + (and === false ? ' ' : ' and ') + amt(b, S);
  }
  D.measure_join = {
    label: 'Two units to one: QR 3 and 7 dh = [] dh', grades: ['G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: { G1: 0, G2: 1, G3: 1, G4: 1, G5: 1 },
    tiers: function (P) {
      var f = factor.apply(null, pairOf(P, ['min', 's']));
      return JOIN_SIZES.filter(function (t) { return !t.zero || f >= 100; }).map(function (t) { return Object.assign({ simple: 1 }, t); });
    },
    pick: function (r, t, P) {
      var q = pairOf(P, ['min', 's']), f = factor(q[0], q[1]), a = ri(r, t.lo, t.hi), b;
      // the small part: under the factor, never 0 or 1; a placeholder size (QR 3 and 7 dh, 2 kg 50 g) only in its own tier
      var lim = f >= 100 ? f / 10 : 0;
      for (var i = 0; i < 200; i++) {
        b = f >= 100 && !t.zero ? ri(r, lim, f - 1) : t.zero ? ri(r, 2, lim - 1) : ri(r, 2, f - 1);
        if (f >= 1000 && !t.zero && b % 10) b = b - b % 10 || 100;           // 2 kg 300 g, 4 kg 750 g
        if (f === 60 && i < 100 && b % 5) continue;                            // minutes and seconds in 5s first
        if (b >= 2) break;
      }
      return { B: q[0], S: q[1], a: a, b: b, f: f, ask: P.ask || 'convert', and: P.and !== false };
    },
    build: function (v) {
      var tot = v.a * v.f + v.b, given = two(v.a, v.b, v.B, v.S, v.and), prompt, frame = given + ' = [] ' + U[v.S][1];
      if (v.ask === 'bare') prompt = 'Convert.';
      else if (v.ask === 'tounit') prompt = 'Convert to ' + word(v.S) + '.';
      else if (v.ask === 'howmany') { prompt = given + '. How many ' + U[v.S][1] + '?'; frame = '[] ' + U[v.S][1]; }
      else if (v.ask === 'change') prompt = 'Change ' + given + ' to ' + word(v.S) + '.';
      else prompt = 'Convert ' + given + ' to ' + word(v.S) + '.';
      var A = amt(v.a, v.B), bigS = fmt(v.a * v.f);
      var steps = [
        { text: 'Change the ' + word(v.B) + ' to ' + word(v.S) + '.', change: A + ' = ' + bigS + ' ' + U[v.S][1], say: (v.B === 'QR' ? 'QR 1 is 100 dh' : '1 ' + U[v.B][0] + ' is ' + fmt(v.f) + ' ' + U[v.S][1]) + '.' },
        { text: 'Add the ' + word(v.S) + ' left.', change: bigS + ' + ' + fmt(v.b) + ' = ' + fmt(tot), say: 'Put the two parts together.' },
        { text: 'Write the answer.', change: fmt(tot) + ' ' + U[v.S][1], say: given + ' is ' + fmt(tot) + ' ' + U[v.S][1] + '.' }];
      return {
        prompt: prompt, frame: frame, picture: '', ans: [fmt(tot)], steps: steps,
        mistake: v.f >= 100 && v.b < v.f / 10 ? fmt(v.a) + fmt(v.b) + ' = wrote the numbers side by side; ' + fmt(v.b) + ' needs a 0 to hold the place.' : fmt(v.a * 100 + v.b === tot ? v.a * 10 + v.b : v.a * 100 + v.b) + ' = used the wrong number of ' + U[v.S][1] + ' in 1 ' + U[v.B][0].replace(/^QR$/, 'riyal') + '.',
        meta: { a: v.a, b: v.b, max: tot }
      };
    }
  };

  // ================================================================ 3. one unit to two (the answer-style ladder)
  // params.pair = [big, small]; params.ask (Same): convert | bare | write | howmany | change; params.and: false for "4 kg 750 g"
  var SPLIT_SIZES = [{ s: 0, lo: 2, hi: 3 }, { s: 1, lo: 4, hi: 9 }, { s: 2, lo: 10, hi: 30 }];
  function splitAccept(a, b, B, S, f) {
    // (not "718 dh": that is the question)
    if (B === 'QR') return ['QR ' + a + ' and ' + b + ' dh', 'QR ' + a + '.' + (b < 10 ? '0' : '') + b, a + ' ' + (a === 1 ? 'riyal' : 'riyals') + ' and ' + b + ' ' + (b === 1 ? 'dirham' : 'dirhams')];
    if (TIME[B]) return [amt(a, B) + ' and ' + amt(b, S), amt(a, B) + ' ' + amt(b, S)];
    var dp = String(f).length - 1, dec = dstr(a * f + b, dp);
    return [a + ' ' + B + ' ' + b + ' ' + S, a + ' ' + B + ' and ' + b + ' ' + S, dec + ' ' + B];
  }
  D.measure_split = {
    label: 'One unit to two: 52 days = [] weeks and [] days', grades: ['G2', 'G3', 'G4', 'G5'], formLadder: true,
    defaults: { G2: 1, G3: 1, G4: 4, G5: 4 },
    tiers: function () { return forms(SPLIT_SIZES); },
    defaultTier: function () { return 1; },
    pick: function (r, t, P) {
      var q = pairOf(P, ['week', 'day']), f = factor(q[0], q[1]), B = q[0], S = q[1];
      for (var i = 0; i < 400; i++) {
        var a = ri(r, t.lo, t.hi), b = f >= 100 ? ri(r, 2, f - 1) : ri(r, 2, f - 1);
        if (f >= 1000 && t.s < 2 && b % 10) continue;                         // 4,750 g first; 2,05x g in the top size
        if (f >= 100 && t.s < 2 && b < f / 10) continue;                       // a placeholder (QR 7 and 8 dh) only in the top size
        if (a === b) continue;
        return { B: B, S: S, f: f, a: a, b: b, af: t.af, ask: P.ask || 'convert', and: P.and !== false };
      }
      throw new Error('measure_split');
    },
    build: function (v) {
      var n = v.a * v.f + v.b, N = fmt(n) + ' ' + U[v.S][1], acc = splitAccept(v.a, v.b, v.B, v.S, v.f), ans = acc[0];
      var bw = v.B === 'QR' ? 'riyals' : U[v.B][1], sw = v.B === 'QR' ? 'dirhams' : U[v.S][1];
      var steps = [
        { text: 'How many ' + bw + ' fit?', change: (v.B === 'QR' ? 'QR 1 = 100 dh' : '1 ' + U[v.B][0] + ' = ' + fmt(v.f) + ' ' + U[v.S][1]) + '; ' + fmt(n) + ' ÷ ' + fmt(v.f) + ' = ' + v.a + ' r ' + v.b, say: 'Make as many ' + bw + ' as you can.' },
        { text: 'The rest stays in ' + sw + '.', change: fmt(n) + ' − ' + fmt(v.a * v.f) + ' = ' + v.b, say: v.b + ' ' + sw + ' are left.' },
        { text: v.af === 'abc' ? 'Circle the answer.' : 'Write both parts.', change: ans, say: N + ' is ' + ans + '.' }];
      var core = { picture: '', steps: steps, meta: { n: n, a: v.a, b: v.b, max: n } };
      // the real mistakes (never the same amount written another way): tens and ones, or the wrong number in 1 big unit;
      // the parts swapped; one group too few
      var M1 = [two(v.a - 1, v.b, v.B, v.S, v.and), 'counted 1 ' + (v.B === 'QR' ? 'riyal' : U[v.B][0]) + ' too few'];
      var M2 = v.f === 10 ? [two(v.b, v.a, v.B, v.S, v.and), 'swapped the ' + bw + ' and the ' + sw] :
        v.f === 1000 ? [two(Math.floor(n / 100), n % 100, v.B, v.S, v.and), 'used 100 ' + U[v.S][1] + ' in 1 ' + U[v.B][0] + ', not 1,000'] :
        v.f === 100 ? [two(Math.floor(n / 10), n % 10, v.B, v.S, v.and), 'split after the tens, like 10 ' + sw + ' in 1 ' + (v.B === 'QR' ? 'riyal' : U[v.B][0])] :
        [two(Math.floor(n / 10), n % 10, v.B, v.S, v.and), 'split the digits like tens and ones'];
      var M3 = [two(v.b, v.a, v.B, v.S, v.and), 'swapped the ' + bw + ' and the ' + sw];
      if (v.af === 'abc') {
        core.prompt = 'Which is equal to ' + N + '? Circle one.';
        core.ans = [ans]; core.choices = choicesOf(K.mulberry(n * 7 + v.a), ans, [M2, M3, M1]);
      } else if (v.af === 'line') {
        core.prompt = 'Write ' + N + ' in ' + bw + ' and ' + sw + '.'; core.ans = [ans]; core.line = acc;
      } else {
        var rest = v.B === 'QR' ? 'QR [] and [] dh' : '[] ' + U[v.B][1] + (v.and ? ' and ' : ' ') + '[] ' + U[v.S][1];
        core.prompt = v.ask === 'bare' ? (v.B === 'QR' ? 'Convert to riyals and dirhams.' : 'Convert.') :
          v.ask === 'write' ? 'Write ' + N + ' in ' + (v.B === 'QR' ? 'riyals and dirhams' : U[v.B][1] + ' and ' + U[v.S][1]) + '.' :
          v.ask === 'howmany' ? 'How many ' + U[v.B][1] + ' and ' + U[v.S][1] + ' are in ' + N + '?' :
          v.ask === 'change' ? 'Change ' + N + ' to ' + bw + ' and ' + sw + '.' :
          'Convert ' + N + ' to ' + bw + ' and ' + sw + '.';
        core.frame = N + ' = ' + rest; core.ans = [String(v.a), String(v.b)]; core.leak = 'joined'; core.meta.answerText = ans;
      }
      core.mistake = M2[0] + ' = ' + M2[1] + '.';
      return core;
    }
  };

  // ================================================================ 4. money: add, subtract, change (the answer-style ladder)
  // params.op: + | − | change; params.ask (Same): the (Add the money.) | short (Add. QR ... + QR ...)
  var MONEY_SIZES = {
    '+': [{ s: 0, d10: 1, x: 0, qhi: 5 }, { s: 1, d10: 0, x: 0, qhi: 6 }, { s: 2, d10: 0, x: 1, qhi: 6 }, { s: 3, d10: 0, x: 1, qhi: 40 }],
    '−': [{ s: 0, d10: 1, x: 0, qhi: 9 }, { s: 1, d10: 0, x: 0, qhi: 9 }, { s: 2, d10: 0, x: 1, qhi: 9 }, { s: 3, d10: 0, x: 1, qhi: 40 }],
    change: [{ s: 0, d10: 1, pays: [5, 10] }, { s: 1, d10: 0, pays: [5, 10] }, { s: 2, d10: 0, pays: [20, 50] }]
  };
  var THINGS = ['cap', 'ball', 'book', 'bag', 'kite', 'pencil case', 'toy car', 'notebook', 'puzzle', 'lunch box'];
  function qr(c) { var Q = Math.floor(c / 100), d = c % 100; return 'QR ' + fmt(Q) + ' and ' + d + ' dh'; }
  function qrRaw(Q, d) { return 'QR ' + fmt(Q) + ' and ' + d + ' dh'; }          // a mistake may keep 100 dh or more
  function moneyAccept(c) {
    var Q = Math.floor(c / 100), d = c % 100;
    return [qr(c), 'QR ' + fmt(Q) + '.' + (d < 10 ? '0' : '') + d, fmt(Q) + ' ' + (Q === 1 ? 'riyal' : 'riyals') + ' and ' + d + ' ' + (d === 1 ? 'dirham' : 'dirhams'), fmt(c) + ' dh'];
  }
  D.measure_money = {
    label: 'Money: add, subtract and change in QR and dh', grades: ['G2', 'G3'], formLadder: true,
    defaults: { G2: 1, G3: 4 },
    tiers: function (P) {
      var op = P.op === '−' || P.op === 'change' ? P.op : '+';
      return forms(MONEY_SIZES[op].map(function (t) { return Object.assign({ op: op }, t); }));
    },
    defaultTier: function () { return 1; },
    pick: function (r, t, P) {
      var dh = function () { return t.d10 ? 10 * ri(r, 1, 9) : 5 * ri(r, 1, 19); };
      for (var i = 0; i < 800; i++) {
        if (t.op === 'change') {
          var pay = pick(r, t.pays), q = ri(r, 1, pay - 2), d = dh(), c = q * 100 + d;
          if (pay * 100 - c < 110 || (pay * 100 - c) % 100 === 0) continue;
          return { op: 'change', a: c, pay: pay, thing: pick(r, THINGS), af: t.af, ask: P.ask || 'the' };
        }
        var lo = t.qhi > 9 ? 10 : 1, a = ri(r, lo, t.qhi) * 100 + dh(), b = ri(r, 1, t.qhi > 9 ? 9 : t.qhi) * 100 + dh();
        if (t.op === '+') {
          var x = a % 100 + b % 100 > 100, sum = a + b;
          if (x !== !!t.x || sum % 100 === 0 || a % 100 + b % 100 === 100) continue;
          return { op: '+', a: a, b: b, af: t.af, ask: P.ask || 'the' };
        }
        if (a < b) { var tmp = a; a = b; b = tmp; }
        var bor = a % 100 < b % 100;
        if (bor !== !!t.x || a - b < 110 || (a - b) % 100 === 0 || Math.floor(a / 100) === Math.floor(b / 100)) continue;
        return { op: '−', a: a, b: b, af: t.af, ask: P.ask || 'the' };
      }
      throw new Error('measure_money');
    },
    build: function (v) {
      var res, expr, steps, M = [], ans;
      var A = Math.floor(v.a / 100), a = v.a % 100;
      if (v.op === 'change') {
        res = v.pay * 100 - v.a;
        var R = Math.floor(res / 100), rr = res % 100;
        expr = '';
        steps = [
          { text: 'Count on to the next riyal.', change: qr(v.a) + ' + ' + (100 - a) + ' dh = QR ' + (A + 1), say: 'Make the dirhams up to 100.' },
          { text: 'Count on to QR ' + v.pay + '.', change: 'QR ' + (A + 1) + ' + QR ' + (v.pay - A - 1) + ' = QR ' + v.pay, say: 'Now count on in riyals.' },
          { text: 'Add the two jumps.', change: 'QR ' + (v.pay - A - 1) + ' + ' + (100 - a) + ' dh = ' + qr(res), say: 'The change is ' + qr(res) + '.' }];
        M = [[qr((v.pay - A) * 100 + (100 - a)), 'counted the dirhams up to 100 but did not take the riyal they make'],
          [qr((v.pay - A) * 100 + a), 'took away the riyals only and copied the dirhams'], [qr((v.pay - A - 1) * 100 + a), 'copied the dirhams of the price']];
        void R; void rr;
      } else {
        var B = Math.floor(v.b / 100), b = v.b % 100;
        if (v.op === '+') {
          res = v.a + v.b; expr = qr(v.a) + ' + ' + qr(v.b);
          var ds = a + b;
          steps = [{ text: 'Add the dirhams.', change: a + ' dh + ' + b + ' dh = ' + ds + ' dh', say: ds > 100 ? ds + ' dh is more than 100 dh.' : 'Dirhams first.' }];
          if (ds > 100) steps.push({ text: 'Exchange 100 dh for QR 1.', change: ds + ' dh = QR 1 and ' + (ds - 100) + ' dh', say: '100 dirhams make 1 riyal.' });
          steps.push({ text: 'Add the riyals.', change: 'QR ' + A + ' + QR ' + B + (ds > 100 ? ' + QR 1' : '') + ' = QR ' + (A + B + (ds > 100 ? 1 : 0)), say: ds > 100 ? 'Do not forget the new riyal.' : 'Now the riyals.' });
          steps.push({ text: 'Put them together.', change: qr(res), say: 'The total is ' + qr(res) + '.' });
          M = [ds > 100 ? [qrRaw(A + B, ds - 100), 'exchanged 100 dh but did not add the QR 1'] : [qr((A + B) * 100 + a), 'did not add the dirhams'],
            [qr(Math.abs(A - B) * 100 + Math.abs(a - b)), 'subtracted, not added'], [qr((A + B) * 100 + b), 'added only one of the dirham amounts']];
        } else {
          res = v.a - v.b; expr = qr(v.a) + ' ' + MINUS + ' ' + qr(v.b);
          if (a >= b) {
            steps = [{ text: 'Take away the dirhams.', change: a + ' dh − ' + b + ' dh = ' + (a - b) + ' dh', say: 'Dirhams first.' },
              { text: 'Take away the riyals.', change: 'QR ' + A + ' − QR ' + B + ' = QR ' + (A - B), say: 'Now the riyals.' },
              { text: 'Put them together.', change: qr(res), say: 'The answer is ' + qr(res) + '.' }];
            M = [[qr((A - B) * 100 + a), 'did not take away the dirhams'], [qr(v.a + v.b), 'added, not subtracted'], [qr((A - B) * 100 + a + b), 'added the dirhams, not took them away']];
          } else {
            steps = [{ text: 'Exchange QR 1 for 100 dh.', change: qr(v.a) + ' = QR ' + (A - 1) + ' and ' + (a + 100) + ' dh', say: 'There are not enough dirhams to take away ' + b + '.' },
              { text: 'Take away the dirhams, then the riyals.', change: (a + 100 - b) + ' dh and QR ' + (A - 1 - B), say: (a + 100) + ' − ' + b + ' = ' + (a + 100 - b) + '. ' + (A - 1) + ' − ' + B + ' = ' + (A - 1 - B) + '.' },
              { text: 'Write the answer.', change: qr(res), say: 'The answer is ' + qr(res) + '.' }];
            M = [[qr((A - B) * 100 + (b - a)), 'took the smaller dirhams from the bigger'], [qrRaw(A - B, a + 100 - b), 'did not take away the QR 1 used in the exchange']];
          }
        }
      }
      ans = qr(res);
      var core = { picture: '', steps: steps, meta: { res: res, max: Math.max(v.a, v.b || 0, v.pay * 100 || 0) } };
      var q1 = v.op === 'change' ? 'A ' + v.thing + ' costs ' + qr(v.a) + '. You pay with QR ' + v.pay + '. How much change?' : '';
      if (v.af === 'abc') {
        core.prompt = v.op === 'change' ? q1.replace('How much change?', 'Circle the change.') : expr + '. Circle the ' + (v.op === '+' ? 'total' : 'answer') + '.';
        // a wrong choice reads like money a child would write: no "QR 0 and ..." or "... and 0 dh"
        core.ans = [ans]; core.choices = choicesOf(K.mulberry(res * 13 + v.a), ans, M.filter(function (w) { return !/QR 0 and|and 0 dh/.test(w[0]); }));
      } else if (v.af === 'line') {
        core.prompt = v.op === 'change' ? q1 : (v.op === '+' ? 'Add the money.' : 'Subtract the money.');
        if (v.op !== 'change') core.frame = expr + ' =';
        core.ans = [ans]; core.line = moneyAccept(res);
      } else {
        if (v.op === 'change') { core.prompt = q1; core.frame = 'QR [] and [] dh'; }
        else if (v.ask === 'short') { core.prompt = (v.op === '+' ? 'Add. ' : 'Subtract. ') + expr; core.frame = 'QR [] and [] dh'; }
        else { core.prompt = v.op === '+' ? 'Add the money.' : 'Subtract the money.'; core.frame = expr + ' =\nQR [] and [] dh'; }
        core.ans = [String(Math.floor(res / 100)), String(res % 100)]; core.leak = 'joined'; core.meta.answerText = ans;
      }
      core.mistake = M[0][0] + ' = ' + M[0][1] + '.';
      return core;
    }
  };

  // ================================================================ 5. the 24-hour clock (the answer-style ladder)
  // params.dir: to24 (Write 8:45 p.m. on the 24-hour clock.) | from24 (Write 18:10 as a 12-hour time.); params.k: am | pm | twelve
  function two0(n) { return (n < 10 ? '0' : '') + n; }
  function per(H) { return H < 12 ? 'a.m.' : 'p.m.'; }
  function h12(H) { return H % 12 === 0 ? 12 : H % 12; }
  function t12(H, m) { return h12(H) + ':' + two0(m) + ' ' + per(H); }
  function t24(H, m) { return two0(H) + ':' + two0(m); }
  // every right way to write a 12-hour time: 6:10 p.m., 6:10 pm, 10 minutes past 6 p.m. (quarter past, half past, quarter to)
  function ways12(H, m) {
    var h = h12(H), p = per(H), nx = (H + 1) % 24, nxw = nx === 0 ? 'midnight' : nx === 12 ? 'noon' : h12(nx) + ' ' + per(nx);
    var out = [t12(H, m), h + ':' + two0(m) + ' ' + p.replace(/\./g, '')];
    if (m === 0) out.push(h + " o'clock " + p);
    else if (m === 15) out.push('quarter past ' + h + ' ' + p, '15 minutes past ' + h + ' ' + p);
    else if (m === 30) out.push('half past ' + h + ' ' + p, '30 minutes past ' + h + ' ' + p);
    else if (m === 45) out.push('quarter to ' + nxw, '15 minutes to ' + nxw);
    else if (m < 30) out.push(m + ' minutes past ' + h + ' ' + p);
    else out.push((60 - m) + ' minutes to ' + nxw);
    return out;
  }
  D.measure_time24 = {
    label: 'The 24-hour clock: a.m. and p.m. times', grades: ['G3', 'G4'], formLadder: true,
    defaults: { G3: 4, G4: 4 },
    tiers: function (P) {
      var dir = P.dir === 'from24' ? 'from24' : 'to24';
      return forms([{ k: 'am', s: 0 }, { k: 'pm', s: 1 }, { k: 'twelve', s: 2 }].map(function (t) { return Object.assign({ dir: dir }, t); }));
    },
    defaultTier: function () { return 4; },
    pick: function (r, t) {
      var H, m;
      if (t.k === 'twelve') { H = pick(r, [0, 12]); m = 5 * ri(r, 1, 11); if (r() < 0.4) m = ri(r, 1, 59); }
      else { H = ri(r, 1, 11) + (t.k === 'pm' ? 12 : 0); m = 5 * ri(r, 0, 11); }
      return { dir: t.dir, H: H, m: m, af: t.af };
    },
    build: function (v) {
      var H = v.H, m = v.m, a12 = t12(H, m), a24 = t24(H, m), core = { picture: '', meta: { H: H, m: m } }, steps, M;
      if (v.dir === 'to24') {
        steps = [{ text: 'Is it a.m. or p.m.?', change: per(H), say: H < 12 ? 'The times before noon are a.m.' : H === 12 ? 'The times from noon are p.m.' : 'The times after noon are p.m.' },
          H === 0 ? { text: '12 a.m. is midnight: write 00.', change: '12 → 00', say: 'The day starts at 00:00.' } :
          H === 12 ? { text: '12 p.m. is noon: keep 12.', change: '12 → 12', say: 'Noon is 12:00. Do not add 12.' } :
          H > 12 ? { text: 'It is p.m. Add 12 to the hour.', change: h12(H) + ' + 12 = ' + H, say: 'After noon the hours keep counting.' } :
          { text: 'It is a.m. Keep the hour. Write 2 digits.', change: h12(H) + ' → ' + two0(H), say: 'A 24-hour time has 4 digits.' },
          { text: 'The minutes stay the same.', change: a24, say: a12 + ' is ' + a24 + '.' }];
        M = H === 0 ? [['12:' + two0(m), 'kept 12: midnight is 00'], ['24:' + two0(m), 'added 12 to midnight']] :
          H === 12 ? [['24:' + two0(m), 'added 12 to noon'], ['00:' + two0(m), 'wrote noon as 00']] :
          H > 12 ? [[t24(H - 12, m), 'did not add 12 for p.m.'], [t24(H - 2, m), 'added 10, not 12']] :
          [[t24(H + 12, m), 'added 12 to an a.m. time'], [t24(H + 10, m), 'added 10 to an a.m. time']];
        if (v.af === 'abc') { core.prompt = 'Which is ' + a12 + '? Circle one.'; core.ans = [a24]; core.choices = choicesOf(K.mulberry(H * 60 + m + 7), a24, M); }
        else if (v.af === 'line') { core.prompt = 'Write ' + a12 + ' on the 24-hour clock.'; core.ans = [a24]; core.line = [a24]; }
        else { core.prompt = 'Write ' + a12 + ' on the 24-hour clock.'; core.frame = '[]:[]'; core.ans = [two0(H), two0(m)]; core.join = ':'; core.leak = 'joined'; }
      } else {
        steps = [{ text: H < 12 ? 'The hour is less than 12: a.m.' : 'The hour is 12 or more: p.m.', change: per(H), say: H === 0 ? '00 is midnight, the start of the day.' : H === 12 ? '12 is noon.' : H < 12 ? 'Before noon.' : 'After noon.' },
          H === 0 ? { text: '00 is 12 a.m.', change: '00 → 12', say: 'Midnight is 12 a.m.' } :
          H > 12 ? { text: 'Subtract 12 from the hour.', change: H + ' − 12 = ' + (H - 12), say: 'Take away the 12 morning hours.' } :
          { text: 'Keep the hour.', change: two0(H) + ' → ' + h12(H), say: H < 10 ? 'Drop the 0 in front.' : 'The hour is the same.' },
          { text: 'The minutes stay the same.', change: a12, say: a24 + ' is ' + a12 + '.' }];
        M = [[t12((H + 12) % 24, m), 'wrote ' + (H < 12 ? 'p.m.' : 'a.m.') + ', not ' + per(H)]];
        if (H > 12 && H - 10 !== 12 && H - 10 > 0) M.push([h12(H - 10) + ':' + two0(m) + ' p.m.', 'subtracted 10, not 12']);
        if (H === 0) M.push(['0:' + two0(m) + ' a.m.', 'wrote 00 as 0, not 12']);
        if (H > 0 && H < 12) M.push([(H + 12) + ':' + two0(m) + ' a.m.', 'added 12 to a morning hour']);
        if (H === 12) M.push(['0:' + two0(m) + ' p.m.', 'took 12 from noon']);
        if (v.af === 'abc') { core.prompt = 'Which is the same as ' + a24 + '? Circle one.'; core.ans = [a12]; core.choices = choicesOf(K.mulberry(H * 60 + m + 11), a12, M); }
        else if (v.af === 'line') { core.prompt = 'Write ' + a24 + ' as a 12-hour time.'; core.ans = [a12]; core.line = ways12(H, m); }
        else { core.prompt = 'Write ' + a24 + ' as a 12-hour time.'; core.frame = '[]:[] ' + per(H); core.ans = [String(h12(H)), two0(m)]; core.join = ':'; core.leak = 'joined'; core.meta.answerText = a12; }
      }
      core.steps = steps; core.mistake = M[0][0] + ' = ' + M[0][1] + '.';
      return core;
    }
  };

  // ================================================================ 6. perimeter from given sides (plain number)
  // params.kind: rect (A rectangle is 7 cm long and 5 cm wide.) | regular (A regular hexagon. Each side is 5 cm.) |
  //              side (A regular pentagon has a perimeter of 35 cm. Find the length of 1 side.) | width (perimeter and length: the width)
  var POLY = { 3: 'triangle', 4: 'square', 5: 'pentagon', 6: 'hexagon', 8: 'octagon' };
  var PER_SIZES = [{ s: 0, lo: 2, hi: 5, ns: [3, 4] }, { s: 1, lo: 6, hi: 9, ns: [4, 5, 6] }, { s: 2, lo: 10, hi: 15, ns: [5, 6, 8] }, { s: 3, lo: 16, hi: 25, ns: [4, 6, 8] }];
  D.measure_perimeter = {
    label: 'Perimeter from the side lengths', grades: ['G3', 'G4'],
    defaults: { G3: 1, G4: 2 },
    tiers: function () { return PER_SIZES.map(function (t) { return Object.assign({ simple: 1 }, t); }); },
    pick: function (r, t, P) {
      var kind = ['rect', 'regular', 'side', 'width'].indexOf(P.kind) >= 0 ? P.kind : 'rect', u = P.unit || 'cm';
      var L = ri(r, Math.max(3, t.lo), t.hi), W = ri(r, Math.max(1, L - 6), L - 1);
      return { kind: kind, u: u, L: L, W: W, n: pick(r, t.ns), a: ri(r, t.lo, t.hi) };
    },
    build: function (v) {
      var u = v.u, prompt, frame, ans, steps, mistake;
      if (v.kind === 'rect' || v.kind === 'width') {
        var p = 2 * (v.L + v.W);
        if (v.kind === 'rect') {
          prompt = 'A rectangle is ' + v.L + ' ' + u + ' long and ' + v.W + ' ' + u + ' wide. Find the perimeter.'; frame = 'Perimeter = [] ' + u; ans = p;
          steps = [{ text: 'A rectangle has 2 lengths and 2 widths.', change: v.L + ' + ' + v.W + ' + ' + v.L + ' + ' + v.W, say: 'Perimeter is the distance all the way around.' },
            { text: 'Add all 4 sides.', change: v.L + ' + ' + v.W + ' + ' + v.L + ' + ' + v.W + ' = ' + p, say: 'Add the length and the width, then double: ' + (v.L + v.W) + ' × 2 = ' + p + '.' },
            { text: 'Write the unit.', change: p + ' ' + u, say: 'The perimeter is ' + p + ' ' + u + '.' }];
          mistake = (v.L + v.W) + ' ' + u + ' = added only 2 sides.';
        } else {
          prompt = 'A rectangle has a perimeter of ' + p + ' ' + u + '. The length is ' + v.L + ' ' + u + '. Find the width.'; frame = 'Width = [] ' + u; ans = v.W;
          steps = [{ text: 'The 2 lengths together.', change: v.L + ' + ' + v.L + ' = ' + 2 * v.L, say: 'A rectangle has 2 lengths.' },
            { text: 'Take them from the perimeter.', change: p + ' − ' + 2 * v.L + ' = ' + 2 * v.W, say: 'What is left is the 2 widths.' },
            { text: 'Halve it for 1 width.', change: 2 * v.W + ' ÷ 2 = ' + v.W, say: 'The width is ' + v.W + ' ' + u + '.' }];
          mistake = (p - v.L) + ' ' + u + ' = took away only 1 length.';
        }
      } else {
        var n = v.n, name = POLY[n], P2 = n * v.a, reg = n === 4 ? 'square' : 'regular ' + name;
        if (v.kind === 'regular') {
          prompt = 'A ' + reg + ' has ' + n + ' equal sides. Each side is ' + v.a + ' ' + u + '. Find the perimeter.'; frame = 'Perimeter = [] ' + u; ans = P2;
          steps = [{ text: 'All ' + n + ' sides are ' + v.a + ' ' + u + '.', change: n + ' sides of ' + v.a, say: 'A ' + reg + ' has equal sides.' },
            { text: 'Multiply the side by ' + n + '.', change: n + ' × ' + v.a + ' = ' + P2, say: 'Or add ' + v.a + ', ' + n + ' times.' },
            { text: 'Write the unit.', change: P2 + ' ' + u, say: 'The perimeter is ' + P2 + ' ' + u + '.' }];
          mistake = (n + v.a) + ' ' + u + ' = added the number of sides, not multiplied.';
        } else {
          prompt = 'A ' + reg + ' has a perimeter of ' + P2 + ' ' + u + '. Find the length of 1 side.'; frame = '1 side = [] ' + u; ans = v.a;
          steps = [{ text: 'A ' + name + ' has ' + n + ' equal sides.', change: n + ' sides', say: 'Share the perimeter between the sides.' },
            { text: 'Divide the perimeter by ' + n + '.', change: P2 + ' ÷ ' + n + ' = ' + v.a, say: 'Check: ' + n + ' × ' + v.a + ' = ' + P2 + '.' },
            { text: 'Write the unit.', change: v.a + ' ' + u, say: '1 side is ' + v.a + ' ' + u + '.' }];
          mistake = (P2 - n) + ' ' + u + ' = subtracted, not divided.';
        }
      }
      return { prompt: prompt, frame: frame, picture: '', ans: [String(ans)], steps: steps, mistake: mistake, meta: { max: ans } };
    }
  };

  // ================================================================ 6b. compare two amounts (a symbol box)
  // params.pair = [left unit, right unit] (the same unit, or two with a fact: m and cm, hours and minutes, pounds and ounces);
  // params.money: true for "QR 37 and 40 dh [] QR 37 and 4 dh"; params.ask: write (Write <, > or =.) | compare (Compare. Write ...)
  // Sizes: s0 the same unit up to 10, s1 the same unit 11 to 99, s2 two units far apart (3 m and 500 cm, 3 m and 9 cm),
  // s3 two units, close amounts (4 minutes and 250 seconds: within one big unit, not equal). Grade 1: 1 or 2 big units. Money: s0 dh differ in the tens, s1 a dh trap
  // (7 dh and 70 dh), s2 the riyals differ too.
  var CMP_SIZES = [{ s: 0 }, { s: 1 }, { s: 2 }, { s: 3 }];
  function cmpPair(P) {
    var q = P.pair && P.pair.length === 2 ? P.pair : ['m', 'cm'];
    if (!U[q[0]] || !U[q[1]] || (q[0] !== q[1] && !factor(q[0], q[1]))) q = ['m', 'cm'];
    return q;
  }
  function sym(a, b) { return a < b ? '<' : a > b ? '>' : '='; }
  D.measure_compare = {
    label: 'Compare amounts: 3 m [] 30 cm', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: { K: 0, G1: 0, G2: 2, G3: 2, G4: 3, G5: 3 },
    tiers: function (P) {
      if (P.money) return [0, 1, 2].map(function (s) { return { s: s, simple: 1 }; });
      var q = cmpPair(P), two = q[0] !== q[1] || factor(q[0], q[1]);
      return CMP_SIZES.filter(function (t) { return t.s < 2 || two; }).map(function (t) { return Object.assign({ simple: 1 }, t); });
    },
    pick: function (r, t, P) {
      var want = pick(r, ['<', '>', '<', '>', '=']);
      if (P.money) {
        if (t.s === 1 || r() < 0.5) want = pick(r, ['<', '>']);
        for (var i = 0; i < 400; i++) {
          var qa = ri(r, 1, t.s === 2 ? 49 : 40), qb = t.s === 2 ? qa + pick(r, [-1, 1]) : qa, da, db;
          if (qb < 1) continue;
          if (t.s === 0) { da = ri(r, 1, 9) * 10 + ri(r, 1, 9); db = ri(r, 1, 9) * 10 + ri(r, 1, 9); if (Math.floor(da / 10) === Math.floor(db / 10)) continue; }
          else if (t.s === 1) { var d = ri(r, 1, 9); da = d; db = d * 10; if (r() < 0.5) { var x = da; da = db; db = x; } }
          else { da = ri(r, 10, 99); db = ri(r, 10, 99); if ((qa > qb) === (da > db)) continue; }
          if (want === '=' && t.s < 2) { db = da; }
          var A = qa * 100 + da, B = qb * 100 + db;
          return { money: true, a: [qa, da], b: [qb, db], A: A, B: B, ask: P.ask || 'write' };
        }
        throw new Error('measure_compare money');
      }
      var q = cmpPair(P), L = q[0], R = q[1];
      if (t.s < 2) {
        var lo = t.s ? 11 : 1, hi = t.s ? 99 : 10, u = L === R ? L : pick(r, [L, R]);
        var a = ri(r, lo, hi), b;
        do { b = want === '=' ? a : ri(r, lo, hi); } while (want !== '=' && b === a);
        return { L: u, R: u, a: a, b: b, A: a, B: b, f: 1, ask: P.ask || 'write' };
      }
      var bigU = big(L, R), smU = bigU === L ? R : L, f = factor(L, R);
      if (L === R) { bigU = L; smU = L; f = 1; }
      if (t.s === 3 && want === '=') want = pick(r, ['<', '>']);
      for (var k = 0; k < 400; k++) {
        // s2: the small amount is whole big units (3 m and 500 cm); s3: close, not whole (4 minutes and 250 seconds)
        var young = gi(P.grade) <= 2, n = young ? ri(r, 1, 2) : t.s === 2 ? ri(r, 1, 5) : ri(r, 2, 9), m;
        if (t.s === 2) {
          // far apart: whole big units (3 m and 500 cm), or a few small units (3 m and 9 cm)
          if (want === '>' && (young || r() < 0.5)) { m = ri(r, 1, Math.min(9, f - 1)); if (n * f - m < f) continue; }
          else m = (want === '=' ? n : want === '<' ? ri(r, n + 1, n + (young ? 1 : 4)) : ri(r, 1, n - 1)) * f;
        } else m = n * f + (want === '<' ? 1 : -1) * (f >= 100 ? 10 * ri(r, 1, f / 10 - 1) : ri(r, 1, f - 1));
        if (m < 1 || m === n) continue;
        // the big amount on the side of the lesson's big unit
        var bigLeft = bigU === L;
        return { L: L, R: R, a: bigLeft ? n : m, b: bigLeft ? m : n, A: bigLeft ? n * f : m, B: bigLeft ? m : n * f, f: f, big: bigU, sm: smU, ask: P.ask || 'write' };
      }
      throw new Error('measure_compare');
    },
    build: function (v) {
      var prompt = (v.ask === 'compare' ? 'Compare. ' : '') + 'Write <, > or =.', ans = sym(v.A, v.B), steps, mistake, frame;
      if (v.money) {
        var sa = 'QR ' + v.a[0] + ' and ' + v.a[1] + ' dh', sb = 'QR ' + v.b[0] + ' and ' + v.b[1] + ' dh';
        frame = sa + ' [] ' + sb;
        steps = [];
        if (v.a[0] !== v.b[0]) steps.push({ text: 'Compare the riyals first.', change: 'QR ' + v.a[0] + ' ' + sym(v.a[0], v.b[0]) + ' QR ' + v.b[0], say: 'The riyals are not the same, so they decide.' });
        else {
          steps.push({ text: 'The riyals are the same.', change: 'QR ' + v.a[0] + ' = QR ' + v.b[0], say: 'Now compare the dirhams.' });
          steps.push({ text: 'Compare the dirhams.', change: v.a[1] + ' dh ' + sym(v.a[1], v.b[1]) + ' ' + v.b[1] + ' dh', say: v.a[1] + ' and ' + v.b[1] + ': look at the tens.' });
        }
        steps.push({ text: 'Write the sign.', change: sa + ' ' + ans + ' ' + sb, say: ans === '=' ? 'The two amounts are equal.' : 'The mouth opens to the bigger amount.' });
        mistake = v.a[0] !== v.b[0] ? 'Compared the dirhams, not the riyals first.' : 'Compared the digits, not the values (' + Math.min(v.a[1], v.b[1]) + ' dh is less).';
        return { prompt: prompt, frame: frame, picture: '', ans: [ans], steps: steps, mistake: mistake, meta: { max: Math.max(v.A, v.B) } };
      }
      var left = amt(v.a, v.L), right = amt(v.b, v.R);
      frame = left + ' [] ' + right;
      if (v.L === v.R) {
        steps = [{ text: 'The units are the same.', change: U[v.L][1] + ' and ' + U[v.R][1], say: 'Compare the numbers.' },
          { text: 'Compare the numbers.', change: v.a + ' ' + ans + ' ' + v.b, say: v.a + (ans === '=' ? ' is equal to ' : ans === '<' ? ' is less than ' : ' is greater than ') + v.b + '.' },
          { text: 'Write the sign.', change: left + ' ' + ans + ' ' + right, say: ans === '=' ? 'The two amounts are equal.' : 'The mouth opens to the bigger amount.' }];
        mistake = ans === '=' ? '< or > = the amounts are the same, so the sign is =.' : sym(v.b, v.a) + ' = turned the sign the wrong way.';
      } else {
        var bigLeft = v.big === v.L, bn = bigLeft ? v.a : v.b, cv = bn * v.f;
        var fact = amt(1, v.big) + ' = ' + fmt(v.f) + ' ' + U[v.sm][1];
        steps = [{ text: 'Use the fact.', change: fact, say: 'Make the units the same.' },
          { text: 'Change ' + amt(bn, v.big) + ' to ' + word(v.sm) + '.', change: bn + ' × ' + fmt(v.f) + ' = ' + fmt(cv), say: amt(bn, v.big) + ' = ' + fmt(cv) + ' ' + U[v.sm][1] + '.' },
          { text: 'Compare.', change: (bigLeft ? fmt(cv) + ' ' + U[v.sm][1] + ' ' + ans + ' ' + amt(v.b, v.R) : amt(v.a, v.L) + ' ' + ans + ' ' + fmt(cv) + ' ' + U[v.sm][1]), say: 'Now the units are the same.' },
          { text: 'Write the sign.', change: left + ' ' + ans + ' ' + right, say: ans === '=' ? 'The two amounts are equal.' : 'The mouth opens to the bigger amount.' }];
        mistake = sym(v.a, v.b) !== ans ? 'Compared ' + v.a + ' and ' + v.b + ', not the amounts (' + fact + ').' : 'Forgot to change the units first (' + fact + ').';
      }
      return { prompt: prompt, frame: frame, picture: '', ans: [ans], steps: steps, mistake: mistake, meta: { max: Math.max(v.A, v.B) } };
    }
  };

  // ================================================================ 7. the mean (Statistics and Data; plain number)
  // params.kind: mean (Find the mean of 7, 3 and 5.) | total (The mean of 5 numbers is 6. What is the total?);
  // params.fr: bare (the lesson's answer line has no words: [] alone); params.ask: their (What is their total?)
  var MEAN_SIZES = [{ s: 0, n: 3, hi: 10 }, { s: 1, n: 3, hi: 20 }, { s: 2, n: 4, hi: 20 }, { s: 3, n: 4, hi: 50 }, { s: 4, n: 5, hi: 99 }];
  function list(xs) { return xs.slice(0, -1).join(', ') + ' and ' + xs[xs.length - 1]; }
  D.stats_mean = {
    label: 'The mean of a list of numbers', grades: ['G5'],
    defaults: { G5: 1 },
    tiers: function () { return MEAN_SIZES.map(function (t) { return Object.assign({ simple: 1 }, t); }); },
    pick: function (r, t, P) {
      var kind = P.kind === 'total' ? 'total' : 'mean';
      if (kind === 'total') { var mm = ri(r, [2, 6, 6, 11, 11][t.s], [5, 10, 10, 20, 20][t.s]); return { kind: kind, xs: new Array(t.n).fill(mm), s: mm * t.n, m: mm, ask: P.ask }; }
      for (var i = 0; i < 800; i++) {
        var xs = []; for (var j = 0; j < t.n; j++) xs.push(ri(r, 1, t.hi));
        var s = xs.reduce(function (a, b) { return a + b; }, 0), m = s / t.n;
        if (s % t.n || new Set(xs).size < t.n || xs.indexOf(m) >= 0 || Math.max.apply(null, xs) <= t.hi / 2) continue;
        return { kind: kind, xs: xs, s: s, m: m, fr: P.fr };
      }
      throw new Error('stats_mean');
    },
    build: function (v) {
      var n = v.xs.length;
      if (v.kind === 'total') {
        return {
          prompt: 'The mean of ' + n + ' numbers is ' + v.m + '. ' + (v.ask === 'their' ? 'What is their total?' : 'What is the total of the ' + n + ' numbers?'), frame: 'Total = []', picture: '', ans: [String(v.s)],
          steps: [{ text: 'The mean is the fair share of each number.', change: n + ' numbers of ' + v.m, say: 'If each number were the mean, they would all be ' + v.m + '.' },
            { text: 'Multiply the mean by how many numbers.', change: v.m + ' × ' + n + ' = ' + v.s, say: 'The total is ' + v.s + '.' }],
          mistake: (v.m + n) + ' = added, not multiplied.', meta: { max: v.s }
        };
      }
      return {
        prompt: 'Find the mean of ' + list(v.xs) + '.', frame: v.fr === 'bare' ? '[]' : 'Mean = []', picture: '', ans: [String(v.m)],
        steps: [{ text: 'Add all the numbers.', change: v.xs.join(' + ') + ' = ' + v.s, say: 'Find the total.' },
          { text: 'Divide by how many numbers there are.', change: v.s + ' ÷ ' + n + ' = ' + v.m, say: 'There are ' + n + ' numbers.' },
          { text: 'The mean is the fair share.', change: 'Mean = ' + v.m, say: 'The mean is ' + v.m + '.' }],
        mistake: v.s + ' = added the numbers but did not divide.', meta: { max: v.s }
      };
    }
  };

  Object.keys(D).forEach(function (k) { Regen.register(k, D[k]); });
  var api = { strand: 'measure', strandId: 'measurement', types: Object.keys(D), defs: D, util: { ways12: ways12, moneyAccept: moneyAccept, splitAccept: splitAccept } };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  if (root) { root.RegenStrands = root.RegenStrands || {}; root.RegenStrands.measure = api; }
})(typeof window !== 'undefined' ? window : (typeof globalThis !== 'undefined' ? globalThis : this));
