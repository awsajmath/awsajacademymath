/* Elementary Math: the skill-fit check of the Extra practice sheet (Tim, 13 Dec: "every problem on the sheet practices the
 * lesson's skill, at the lesson's level").
 *
 * The lesson's skill is read from its OWN taught problems (I Do, We Do, You Do: their words and answers), its title and its
 * "I can" line, and written down once as the lesson's signature (lessons/regen/build_xpskills.js ->
 * lessons/player/xpsheet_skills.json). A made problem fits when
 *   - it has the lesson's kind of numbers (whole numbers, decimals, fractions, money, time, units of measure), and
 *   - each of its number sentences is like one of the lesson's own: the same operation, the same key feature (crosses a
 *     ten or a hundred, an exchange or none, adds 1s / 10s / 100s, a multiple of 10, 2-digit x 2-digit, a remainder or
 *     none, the same or different denominators, mixed numbers, the decimal places ...) and numbers of about the same size
 *     (one digit fewer is easier, one more is harder: the same feature either way), and
 *   - the lesson's named feature (its title and I can line: "across a 100", "no exchange", "2-digit by 2-digit",
 *     "remainders", "the 7 times table", "to 20" ...) holds, and
 *   - a problem with no number sentence (count, read a clock, a shaded fraction, a chart) stays in the lesson's numbers
 *     (its size band), its units, its denominators and its clock times.
 * Runs in node (the build, the audits, the tests) and in the browser (lessons/player/xpsheet.js).
 *
 *   SkillFit.parse(text)                    -> { eqs, nums, fracs, units, times, money, dp }
 *   SkillFit.problemText(p)                 -> the made problem's words with its answers filled in
 *   SkillFit.signature(rows, meta)          -> the lesson's signature (rows: [{ q, text, answer, pictext }])
 *   SkillFit.check(sig, p)                  -> { ok, why }
 */
(function (root) {
  'use strict';

  // ------------------------------------------------------------------ reading numbers and number sentences
  var UNITS = {
    mm: 'mm', millimeter: 'mm', millimeters: 'mm', cm: 'cm', centimeter: 'cm', centimeters: 'cm', m: 'm', meter: 'm', meters: 'm',
    km: 'km', kilometer: 'km', kilometers: 'km', g: 'g', gram: 'g', grams: 'g', kg: 'kg', kilogram: 'kg', kilograms: 'kg',
    ml: 'ml', mL: 'ml', milliliter: 'ml', milliliters: 'ml', l: 'l', L: 'l', liter: 'l', liters: 'l',
    inch: 'in', inches: 'in', foot: 'ft', feet: 'ft', yard: 'yd', yards: 'yd', mile: 'mi', miles: 'mi',
    ounce: 'oz', ounces: 'oz', oz: 'oz', pound: 'lb', pounds: 'lb', lb: 'lb', pint: 'pt',
    pints: 'pt', quart: 'qt', quarts: 'qt', gallon: 'gal', gallons: 'gal',
    second: 's', seconds: 's', minute: 'min', minutes: 'min', hour: 'h', hours: 'h', day: 'day', days: 'day', week: 'wk', weeks: 'wk',
    month: 'mo', months: 'mo', year: 'yr', years: 'yr', decade: 'dec', decades: 'dec', century: 'cent', centuries: 'cent'
  };
  // money as a skill (its notation: QR and dh, $ and ¢), not money in a story (riyals)
  var MONEY = /\bQR\b|\d\s*dh\b|\$|¢|\d\s*cents?\b/;
  var FW = { half: 2, halves: 2, third: 3, thirds: 3, quarter: 4, quarters: 4, fourth: 4, fourths: 4, fifth: 5, fifths: 5, sixth: 6, sixths: 6, seventh: 7, sevenths: 7, eighth: 8, eighths: 8, ninth: 9, ninths: 9, tenth: 10, tenths: 10, twelfth: 12, twelfths: 12, hundredth: 100, hundredths: 100, thousandth: 1000, thousandths: 1000 };
  var NW = { a: 1, one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9 };
  function clean(s) {
    return String(s == null ? '' : s)
      // a fraction in words before "of" is a fraction: half of 8, a quarter of 20, three quarters of 12
      .replace(/\b(?:(a|one|two|three|four|five|six|seven|eight|nine|\d) )?(half|halves|thirds?|quarters?|fourths?|fifths?|sixths?|eighths?|tenths?) of\b/gi, function (x, n, w) { return (n ? (NW[n.toLowerCase()] || +n) : 1) + '/' + FW[w.toLowerCase()] + ' of'; })
      // (a fraction that lost its bar: "1 2 of 10" is 1/2 of 10)
      .replace(/\b([1-9]) ([2-9]) of\b/g, '$1/$2 of').replace(/[−–]/g, '−').replace(/ /g, ' ').replace(/&nbsp;/g, ' ')
      .replace(/(\d),(\d{3})(?=\D|$)/g, '$1$2').replace(/(\d),(\d{3})(?=\D|$)/g, '$1$2').replace(/(\d),(\d{3})(?=\D|$)/g, '$1$2');
  }
  var gcd = function (a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = a % b; a = b; b = t; } return a; };
  // a number token: a mixed number 2 1/8, a fraction 3/8, a decimal 0.18, a whole number
  var NUMRE = /(\d+)\s+(\d+)\/(\d+)|(\d+)\/(\d+)|(\d+\.\d+)|(\d+)/g;
  function tokens(s) {
    s = clean(s);
    var out = [], mark = false, re = /(\d+)\s+(\d+)\/(\d+)(?!\d|\.\d)|(\d+)\/(\d+)(?!\d|\.\d)|(\d+\.\d+)|(\d+)|(×|\*|÷|\+|−|-|=|≈|<|>|\bof\b|\br\b|\bx\b)|([A-Za-z]+)|(\[\]|_+|\?)|([.;:·|,!]\s|[;·|!]|\n|$)|(⟦|⟧)/g, m;
    while ((m = re.exec(s))) {
      if (m[12]) { mark = m[12] === '⟦'; continue; }
      if (m[1]) out.push({ t: 'n', v: +m[1] + m[2] / m[3], w: +m[1], n: +m[2], d: +m[3], mixed: true, frac: true, s: m[0] });
      else if (m[4]) out.push({ t: 'n', v: m[4] / m[5], n: +m[4], d: +m[5], frac: true, s: m[0] });
      else if (m[6]) out.push({ t: 'n', v: +m[6], dp: m[6].split('.')[1].length, s: m[6] });
      else if (m[7]) out.push({ t: 'n', v: +m[7], s: m[7] });
      else if (m[8]) { var o = m[8]; out.push({ t: 'o', v: o === '*' || o === 'x' ? '×' : o === '-' ? '−' : o }); }
      else if (m[9]) out.push({ t: 'w', v: m[9] });
      else if (m[10]) out.push({ t: 'b' });
      else { out.push({ t: 'x' }); if (!m[0].length) break; }
      if (mark && out.length && out[out.length - 1].t === 'n') out[out.length - 1].blank = true;
    }
    // a lesson's empty answer space leaves no mark ("9 +  = 10", "34 + 25 = "): a blank goes there
    var res = [];
    var isOp = function (t) { return t && t.t === 'o' && /^[+−×÷]$|^of$/.test(t.v); }, isEq = function (t) { return t && t.t === 'o' && t.v === '='; };
    out.forEach(function (t, i) {
      var prev = res[res.length - 1];
      if (isOp(t) && (!prev || prev.t === 'x' || isEq(prev)) && out[i + 1] && out[i + 1].t === 'n') res.push({ t: 'b' });
      res.push(t);
      // two questions in a row, their answers left out: "50 + 30 = 500 + 300 =" is 50 + 30 = [] and 500 + 300 = []
      if (isEq(t) && out[i + 1] && out[i + 1].t === 'n' && isOp(out[i + 2]) && out[i + 3] && out[i + 3].t === 'n' && isEq(out[i + 4]) && (!out[i + 5] || out[i + 5].t !== 'n')) { res.push({ t: 'b' }); res.push({ t: 'x' }); return; }
      var nx = out[i + 1];
      if ((isOp(t) && (!nx || isEq(nx) || nx.t === 'x')) || (isEq(t) && (!nx || nx.t === 'x' || (nx.t === 'w' && !UNITS[nx.v] && nx.v !== 'QR') || isOp(nx) && !(out[i + 2] && out[i + 2].t === 'n')))) res.push({ t: 'b' });
    });
    return res;
  }
  // number sentences: a op b (op c ...) = r [r rem]; a unit word or QR between the parts is skipped
  // blankRes: the answer's number, for a sentence written with its result left blank (2/3 of 36 = ___)
  function equations(s, blankRes, blankList) {
    s = clean(s)
      // (the two-part and the "is" sentences first: 1 less and 1 more than 89, 45 is 10 more than 35)
      .replace(/\b(\d+) less and (\d+) more than (\d+)/gi, function (x, n1, n2, a) { return a + ' − ' + n1 + ' = ' + (a - n1) + ' . ' + a + ' + ' + n2 + ' = ' + (+a + +n2) + ' . '; })
      .replace(/\b(\d+) more and (\d+) less than (\d+)/gi, function (x, n1, n2, a) { return a + ' + ' + n1 + ' = ' + (+a + +n1) + ' . ' + a + ' − ' + n2 + ' = ' + (a - n2) + ' . '; })
      .replace(/\b(\d+)\s+is\s+(\d+)\s+(more|less)\s+than\s+(\d+)/gi, function (x, r, n, w, a) { return a + (/more/i.test(w) ? ' + ' : ' − ') + n + ' = ' + r; })
      .replace(/\b(\d+)\s+(more|less|fewer)\s+than\s+(\d+)\s*(is|=)?/gi, function (x, n, w, a, is) { return a + (/more/i.test(w) ? ' + ' : ' − ') + n + (is ? ' = ' : ' '); })
      .replace(/\b(\d+) (?:equal )?groups of (\d+)/gi, '$1 × $2').replace(/\bdouble\s+(\d+)\s*(is|=)/gi, '$1 × 2 =').replace(/\b(one )?half of\s+(\d+)/gi, '1/2 of $2').replace(/\b(a |one )?quarter of\s+(\d+)/gi, '1/4 of $2');
    var T = tokens(s), eqs = [];
    // the lesson's blanks, one answer number each, in order (5 + ___ = 10, 3 + ___ = 10 => 5, 7)
    var bl = T.map(function (t, i) { return t.t === 'b' ? i : -1; }).filter(function (i) { return i >= 0; });
    if (blankList && bl.length > 1 && bl.length === blankList.length) { bl.forEach(function (i, k) { T[i] = Object.assign({}, blankList[k], { blank: true }); }); blankRes = null; }
    // a blank inside a sentence (465 + ___ = 525, 1/3 of ___ = 4) is the answer's number
    if (blankRes != null) {
      var bi = T.map(function (t, i) { return t.t === 'b' && ((T[i - 1] && T[i - 1].t === 'o') || (T[i + 1] && T[i + 1].t === 'o' && T[i + 1].v !== 'r')) ? i : -1; }).filter(function (i) { return i >= 0; });
      if (bi.length === 1) { var bt = T[bi[0] - 1], at = T[bi[0] + 1]; if (!(bt && bt.t === 'o' && /^[=≈]$/.test(bt.v) && !(at && at.t === 'o'))) { T[bi[0]] = Object.assign({}, blankRes, { blank: true }); blankRes = null; } }
    }
    if (blankRes != null) blankRes = Object.assign({}, blankRes, { blank: true });
    {
    }
    var skip = function (i) { while (i < T.length && T[i].t === 'w' && (UNITS[T[i].v] || /^(QR|dh|tens?|ones?|hundreds?)$/.test(T[i].v))) i++; return i; };
    for (var i = 0; i < T.length; i++) {
      var j = skip(i);
      if (T[j] && T[j].t === 'w' && /^(QR)$/.test(T[j].v)) j = skip(j + 1);
      if (!T[j] || T[j].t !== 'n') continue;
      var terms = [T[j]], ops = [], k = skip(j + 1);
      while (T[k] && T[k].t === 'o' && /^[+−×÷]$|^of$/.test(T[k].v)) {
        var k2 = skip(k + 1); if (T[k2] && T[k2].t === 'w' && T[k2].v === 'QR') k2 = skip(k2 + 1);
        if (!T[k2] || T[k2].t !== 'n') break;
        ops.push(T[k].v); terms.push(T[k2]); k = skip(k2 + 1);
      }
      // the whole first: 5/6 = 2/6 + 3/6, 7 = 4 + []
      if (!ops.length && T[k] && T[k].t === 'o' && T[k].v === '=') {
        var w = [], wo = [], q = skip(k + 1);
        if (T[q] && (T[q].t === 'n' || T[q].t === 'b')) {
          w.push(T[q]); q = skip(q + 1);
          while (T[q] && T[q].t === 'o' && /^[+−×÷]$/.test(T[q].v) && T[skip(q + 1)] && (T[skip(q + 1)].t === 'n' || T[skip(q + 1)].t === 'b')) { wo.push(T[q].v); w.push(T[skip(q + 1)]); q = skip(skip(q + 1) + 1); }
          if (wo.length && w.every(function (x) { return x.t === 'n'; })) { eqs.push({ ops: wo, terms: w, res: T[j], rem: null, first: true }); i = q - 1; continue; }
        }
      }
      if (ops.length && blankRes != null && (!T[k] || T[k].t === 'x' || T[k].t === 'w') && !(T[k] && T[k].t === 'w' && UNITS[T[k].v])) {
        eqs.push({ ops: ops, terms: terms, res: blankRes, rem: null, blank: true }); i = k - 1; continue;
      }
      if (!ops.length || !T[k] || T[k].t !== 'o' || !/^[=≈]$/.test(T[k].v)) continue;
      var k3 = skip(k + 1); if (T[k3] && T[k3].t === 'w' && T[k3].v === 'QR') k3 = skip(k3 + 1);
      if (!T[k3] || T[k3].t !== 'n') { if (blankRes != null && (!T[k3] || T[k3].t === 'x' || T[k3].t === 'b')) eqs.push({ ops: ops, terms: terms, res: blankRes, rem: null, blank: true }); continue; }
      var res = T[k3], rem = null, k4 = skip(k3 + 1);
      if (T[k4] && T[k4].t === 'o' && T[k4].v === 'r' && T[k4 + 1] && T[k4 + 1].t === 'n') rem = T[k4 + 1].v;
      // both sides worked out (68 − 40 = 70 − 42): a balance
      var bal = T[k4] && T[k4].t === 'o' && /^[+−×÷]$/.test(T[k4].v) && T[skip(k4 + 1)] && T[skip(k4 + 1)].t === 'n';
      // a chain of steps (82 × 7 = 492 + 82 = 574): the sentence is 82 × 7 = 574
      var k5 = bal ? skip(skip(k4 + 1) + 1) : -1;
      if (bal && T[k5] && T[k5].t === 'o' && T[k5].v === '=' && T[skip(k5 + 1)] && T[skip(k5 + 1)].t === 'n') { eqs.push({ ops: ops, terms: terms, res: T[skip(k5 + 1)], rem: null }); i = skip(k5 + 1); continue; }
      // (a balance keeps its other side: 10 + 6 = 12 + 4)
      var rhs = bal ? { op: T[k4].v, b: T[skip(k4 + 1)] } : null;
      eqs.push({ ops: ops, terms: terms, res: res, rem: rem, bal: bal, rhs: rhs });
      if (bal) k3 = skip(k4 + 1);
      i = k3;
    }
    return eqs;
  }
  // bare calculations to compare (54 ÷ 6 ○ 54 ÷ 3, 3 × 8 ○ 5 × 3): each one is a sentence with its worked-out result
  function exprs(s) {
    var T = tokens(s), out = [];
    for (var i = 0; i + 2 < T.length; i++) {
      var a = T[i], o = T[i + 1], b = T[i + 2], pv = T[i - 1], nx = T[i + 3];
      if (a.t !== 'n' || b.t !== 'n' || o.t !== 'o' || !/^[+−×÷]$/.test(o.v) || a.frac || b.frac || a.dp || b.dp) continue;
      if ((pv && pv.t === 'o') || (nx && nx.t === 'o' && nx.v !== '<' && nx.v !== '>')) continue;
      var r = o.v === '+' ? a.v + b.v : o.v === '−' ? a.v - b.v : o.v === '×' ? a.v * b.v : a.v / b.v;
      if (r < 0 || r !== Math.floor(r)) continue;
      out.push({ ops: [o.v], terms: [a, b], res: { t: 'n', v: r, s: String(r) }, rem: null }); i += 2;
    }
    return out;
  }
  function times(s) {
    var out = [], re = /\b(\d{1,2}):(\d{2})\b/g, m;
    s = String(s || '');
    while ((m = re.exec(s))) out.push({ h: +m[1], m: +m[2] });
    var w = /\b(o'clock|o’clock|half past|quarter past|quarter to|minutes? past|minutes? to)\b/gi;
    while ((m = w.exec(s))) out.push({ word: m[1].toLowerCase().replace('’', "'") });
    return out;
  }
  function parse(text, blankRes) {
    var s = clean(text), T = tokens(s), nums = [], fracs = [], units = {}, dp = 0;
    T.forEach(function (t) {
      if (t.t === 'n') { nums.push(t.v); if (t.frac) fracs.push(t); if (t.dp) dp = Math.max(dp, t.dp); }
      if (t.t === 'w' && UNITS[t.v] && !(t.v === 'm' && /\b\d+\s*m\b/.test(s) === false) && !(t.v === 'l' || t.v === 'g') || (t.t === 'w' && (t.v === 'g' || t.v === 'l' || t.v === 'L') && /\d\s*(g|l|L)\b/.test(s))) units[UNITS[t.v]] = 1;
    });
    // "m" and "s" alone are units only right after a number
    if (units.m && !/\d\s*m\b/.test(s)) delete units.m;
    return { eqs: equations(s, blankRes), nums: nums, fracs: fracs, units: Object.keys(units).sort(), times: times(s), money: MONEY.test(s), dp: dp };
  }

  // ------------------------------------------------------------------ the features of one number sentence
  var digits = function (v) { return String(Math.floor(Math.abs(v))).length; };
  var dpOf = function (t) { return t.dp || 0; };
  // a single non-zero digit times a power of ten (40, 300, 7): the power; else -1
  var unitPow = function (v) { if (v !== Math.floor(v) || v <= 0) return -1; var k = 0; while (v % 10 === 0) { v /= 10; k++; } return v < 10 ? k : -1; };
  // the exchanges of a column addition or subtraction of whole numbers (the places that carry or borrow)
  function carries(a, b, op) {
    var out = [], c = 0;
    for (var k = 0; k < 8; k++) {
      var x = Math.floor(a / Math.pow(10, k)) % 10, y = Math.floor(b / Math.pow(10, k)) % 10;
      if (op === '+') { c = x + y + c >= 10 ? 1 : 0; } else { c = x - y - c < 0 ? 1 : 0; }
      if (c) out.push(k);
    }
    return out;
  }
  function eqFeat(e) {
    var vals = e.terms.map(function (t) { return t.v; }), op = e.ops.every(function (o) { return o === e.ops[0]; }) ? e.ops[0] : 'mix';
    var frac = e.terms.some(function (t) { return t.frac; }) || !!e.res.frac;
    var dec = !frac && (e.terms.some(function (t) { return t.dp; }) || !!e.res.dp);
    var f = { op: op, n: vals.length, kind: frac ? 'frac' : dec ? 'dec' : 'int', vals: vals, res: e.res.v, rem: e.rem, bal: !!e.bal, first: !!e.first };
    // the missing number: the result (2/3 of 36 = ?) or a part (1/3 of ? = 4)
    f.miss = e.terms.some(function (t) { return t.blank; }) ? (e.first ? 'res' : 'part') : e.res.blank ? (e.first ? 'part' : 'res') : '';
    // an "Is it right?" sentence may be wrong on purpose: its feature is the sum it shows, so the true result is used
    if (f.kind === 'int' && vals.length === 2 && !e.first && !e.bal) { if (op === '+') f.res = vals[0] + vals[1]; else if (op === '−') f.res = vals[0] - vals[1]; else if (op === '×') f.res = vals[0] * vals[1]; }
    if (f.kind === 'int' && (op === '+' || op === '−') && vals.length === 2) {
      var a = vals[0], b = vals[1];
      // a missing-number sentence reads as written: [] + 300 = 500 is an addition, 610 + [] = 700 too
      f.da = digits(a); f.db = digits(b); f.ub = unitPow(b); f.ua = unitPow(a);
      var cs = carries(a, b, op); f.carry = cs.length; f.cplace = cs.length ? cs[0] : -1; f.cplaces = cs;
      f.round = a % 10 === 0 && b % 10 === 0 && a > 0 && b > 0;
      f.bond = op === '+' && unitPow(f.res) >= 1 && digits(f.res) <= 4 && f.res >= 10 && (f.res === 10 || f.res === 100 || f.res === 1000 || f.res === 20);
    } else if (f.kind === 'int' && op === '+' && vals.length > 2) {
      f.three = true; f.dmax = Math.max.apply(null, vals.map(digits));
    } else if (f.kind === 'int' && op === '×') {
      var ds = vals.map(digits).sort(function (x, y) { return y - x; });
      f.dmax = ds[0]; f.dmin = ds[ds.length - 1];
      f.round = vals.some(function (v) { return unitPow(v) >= 1; });
      f.round2 = vals.filter(function (v) { return unitPow(v) >= 1; }).length;
      f.factors = vals.slice();
    } else if (f.kind === 'int' && op === '÷') {
      f.dA = digits(vals[0]); f.dB = digits(vals[1]); f.dQ = digits(e.res.v); f.rem = e.rem ? 1 : 0; f.divisor = vals[1];
      f.round = unitPow(vals[1]) >= 1 || (unitPow(vals[0]) >= 1 && vals[0] >= 10 && unitPow(e.res.v) >= 1);
    } else if (f.kind === 'frac') {
      var fr = e.terms.concat([e.res]).filter(function (t) { return t.frac; });
      var dens = fr.map(function (t) { return t.d; });
      f.dens = dens; f.dmax = Math.max.apply(null, dens.concat([1]));
      var ins = e.terms.filter(function (t) { return t.frac; }).map(function (t) { return t.d; });
      f.same = ins.length >= 2 ? ins.every(function (d) { return d === ins[0]; }) : null;
      f.related = ins.length >= 2 && !f.same ? ins.every(function (d) { return d % Math.min.apply(null, ins) === 0; }) : null;
      f.mixed = e.terms.some(function (t) { return t.mixed; });
      f.nmixed = e.terms.filter(function (t) { return t.mixed; }).length;
      f.whole = e.terms.some(function (t) { return !t.frac; });
      f.unit = e.terms.filter(function (t) { return t.frac; }).every(function (t) { return t.n === 1 && !t.mixed; });
    } else if (f.kind === 'dec') {
      f.dp = Math.max.apply(null, e.terms.concat([e.res]).map(dpOf));
      f.whole = e.terms.some(function (t) { return !t.dp; });
      f.dpSame = e.terms.every(function (t) { return dpOf(t) === dpOf(e.terms[0]); });
      f.ub = unitPow(vals[1]);
      f.int10 = vals.some(function (v) { return v === 10 || v === 100 || v === 1000; });
      f.bond = op === '+' && (Math.abs(e.res.v - 1) < 1e-9 || Math.abs(e.res.v - 10) < 1e-9);
    }
    return f;
  }

  // ------------------------------------------------------------------ a made problem's words, answers filled in
  function problemText(p) {
    var parts = (p.answerParts || []).slice(), fr = String(p.frame || '');
    // a row to circle with boxes (choices.boxes): the boxes' own answer, after "False; "
    var A = p.choices && p.choices.boxes ? String(p.answer).slice(String(p.choices.items[p.choices.right]).length + 2) : String(p.answer);
    var nb = (fr.match(/\[\]/g) || []).length;
    if (nb === 1 && !/\[\]\/|\/\[\]/.test(fr)) parts = [A.replace(/ \(circled\)$/, '')];
    // (the answer's own numbers, when there is one for each blank: 2 + 0.5 + 0.08, not the boxes' digits 05, 008)
    else if (nb > 1 && !/\[\]\/|\/\[\]/.test(fr)) { var an = A.replace(/(\d),(\d{3})/g, '$1$2').match(/\d+(?:\.\d+)?(?:\/\d+)?/g) || []; if (an.length === nb) parts = an; }
    // a filled blank is marked (⟦5⟧): the number that was missing
    var filled = fr.indexOf('[]') >= 0 && parts.length === nb
      ? fr.replace(/\[\]/g, function () { return '⟦' + parts.shift() + '⟧'; })
      : fr.indexOf('[]') >= 0 && A.indexOf('=') >= 0 ? A : fr.replace(/\[\]/g, '⟦' + A + '⟧');
    if (!nb && !p.choices) filled += ' . ⟦' + String(p.answer) + '⟧';
    if (p.meta && p.meta.wp && p.meta.wp.eqKey) filled += ' . ' + p.meta.wp.eqKey;
    if (p.meta && p.meta.seq) filled += ' . ' + p.meta.seq.join(', ');
    var ch = '';
    if (p.choices && p.choices.items && p.choices.style !== 'rows') ch = p.choices.items[p.choices.right] != null ? String(p.choices.items[p.choices.right]) : '';
    if (p.choices && p.choices.rows) ch = p.choices.rows.map(function (r) { return r.text; }).join(' . ');
    return [p.story, p.prompt, filled.replace(/\n/g, ' . '), ch].filter(Boolean).join(' . ');
  }
  // the numbers drawn in a picture (its <text> labels)
  function picText(p) {
    var out = [], re = /<text[^>]*>([^<]*)<\/text>/g, m, s = String(p.picture || '');
    while ((m = re.exec(s))) out.push(m[1]);
    return out.join(' ');
  }


  // ------------------------------------------------------------------ the lesson's signature
  var band = function (n) { n = Math.abs(n); return n <= 5 ? 0 : n <= 10 ? 1 : n <= 20 ? 2 : n <= 100 ? 3 : n <= 1000 ? 4 : 2 + String(Math.floor(n)).length; };
  var eqKey = function (e) { return e.ops.join('') + ':' + e.terms.map(function (t) { return t.s; }).join(',') + '=' + (e.res && e.res.s) + (e.rem ? 'r' + e.rem : ''); };
  // the main number sentences of one lesson problem: its own (a blank result takes the answer's last number) and the
  // answer's sentences that use the problem's numbers (not the small steps inside the method: 7 ÷ 2 = 3 r 1)
  function truth(e) {
    var v = e.terms.map(function (t) { return t.v; }), r = e.res.v, o = e.ops[0];
    if (!e.ops.every(function (x) { return x === o; })) return true;
    var c = o === '+' ? v.reduce(function (a, b) { return a + b; }, 0) : o === '×' ? v.reduce(function (a, b) { return a * b; }, 1) : o === '−' && v.length === 2 ? v[0] - v[1] : o === '÷' && v.length === 2 && !e.rem ? v[0] / v[1] : null;
    if (c == null) return true;
    // a balance: both sides the same (50 + 30 = 500 + 300 is two questions, not a balance)
    if (e.bal) { var q = e.rhs, rv = q.op === '+' ? r + q.b.v : q.op === '−' ? r - q.b.v : q.op === '×' ? r * q.b.v : r / q.b.v; return Math.abs(c - rv) < 1e-6 * Math.max(1, Math.abs(rv)); }
    return Math.abs(c - r) < 1e-6 * Math.max(1, Math.abs(r));
  }
  function rowEqs(text, answer) {
    var at = tokens(answer).filter(function (t) { return t.t === 'n'; }), last = at.length ? at[at.length - 1] : null;
    // (the answers for the blanks, one each: "80 (8 tens). 800 (8 hundreds)" is 80 and 800)
    var at2 = tokens(String(answer || '').replace(/\([^)]*\)/g, ' ')).filter(function (t) { return t.t === 'n'; });
    var te = equations(text, last, at2), ae = equations(answer), tn = tokens(text).filter(function (t) { return t.t === 'n'; }).map(function (t) { return t.v; });
    var out = [], seen = {};
    // (a sentence that is not true, "Tiny says 3 + 6 = 10", is not one of the lesson's own sentences)
    var add = function (e) { var k = eqKey(e); if (!seen[k] && truth(e)) { seen[k] = 1; out.push(e); } };
    var same = function (a, b) { return a.ops.join() === b.ops.join() && a.terms.map(function (t) { return t.s; }).join() === b.terms.map(function (t) { return t.s; }).join(); };
    var big = function (e) { return Math.max.apply(null, e.terms.map(function (t) { return t.v; }).concat([e.res.v])); };
    // the problem's own question (a sentence with its answer left blank) is its main sentence; the answer's own
    // sentence for it, when there is one, gives the result; a known fact in the words (I know 3 + 4 = 7) is not the question
    var q = te.filter(function (e) { return e.blank || e.terms.some(function (t) { return t.blank; }); });
    if (q.length) { q.forEach(function (e) { var a = ae.filter(function (x) { return same(x, e); })[0]; add(a || e); }); return out; }
    if (te.length) { te.forEach(add); return out; }
    // a comparison of calculations (4 ÷ 1 ○ 4 ÷ 4): its calculations
    var ex = exprs(text);
    if (ex.length && !ae.length) { ex.forEach(add); return out; }
    // else the answer's sentences that use the problem's numbers; the biggest ones (not the small steps of the method)
    var use = ae.filter(function (e) { return !tn.length || e.terms.some(function (t) { return tn.indexOf(t.v) >= 0 && t.v > 1; }); });
    if (!use.length) use = ae;
    if (use.length > 1) { var mb = Math.max.apply(null, use.map(function (e) { return digits(big(e)); })); use = use.filter(function (e) { return digits(big(e)) >= mb; }); }
    use.forEach(add);
    return out;
  }
  // count in steps: "in 3s", or a list of 3 or more numbers with the same gap (12, 14, 16)
  function steps(s) {
    var out = {}, m, re = /\bin (\d+)s\b/gi;
    s = clean(s);
    while ((m = re.exec(s))) out[+m[1]] = 1;
    var lists = s.split(/[.;|·]\s|\n/);
    lists.forEach(function (x) {
      var ns = (x.match(/\d+(?:\.\d+)?(?=\s*(,|$))/g) || []).map(Number);
      for (var i = 0; i + 2 < ns.length; i++) { var d = ns[i + 1] - ns[i]; if (d && ns[i + 2] - ns[i + 1] === d) out[Math.abs(+d.toFixed(3))] = 1; }
    });
    return Object.keys(out).map(Number);
  }
  var WORDG = { "o'clock": 60, 'half past': 30, 'quarter past': 15, 'quarter to': 15, 'minutes past': 5, 'minute past': 1, 'minutes to': 5, 'minute to': 1 };
  var GRAN = function (m) { return m % 60 === 0 ? 60 : m % 30 === 0 ? 30 : m % 15 === 0 ? 15 : m % 5 === 0 ? 5 : 1; };
  // the lesson's named feature: its title and I can line
  function named(title, ican) {
    var t = (String(title || '') + ' . ' + String(ican || '')).toLowerCase().replace(/[−–]/g, '-'), R = {};
    var W = { one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6 };
    // "Recognize a quarter", "Find a half": that unit fraction (not 3 quarters)
    var mu = /\b(a|one|1) (half|third|quarter|fourth)\b/.exec(String(title || '').toLowerCase());
    if (mu) R.unitOnly = { half: 2, third: 3, quarter: 4, fourth: 4 }[mu[2]];
    // the numbers a PreK or Kindergarten lesson is about: "Find 6, 7 and 8", "Represent 4 and 5", "20, 30, 40 and 50"
    var mfoc = /\b(\d+)((?:, \d+)*),? (?:and|or) (\d+)\b/.exec(String(title || ''));
    if (mfoc && !/\b(within|to|from|beyond|more|less|times|add|subtract|multiply|divide|multiples|by)\b/i.test(String(title || ''))) { var fl = mfoc[0].match(/\d+/g).map(Number); R.focus = [Math.min.apply(null, fl), Math.max.apply(null, fl), fl.length > 1 ? Math.abs(fl[1] - fl[0]) || 1 : 1]; }
    // "with more than four digits": 5 digits or more
    var mm4 = /more than (four|4|five|5|six|6) digits/.exec(t);
    if (mm4) R.minDigits = W[mm4[1]] + 1;
    // "1 less" (or "1 more") on its own
    if (/\b(1|one) less\b/.test(t) && !/more/.test(t)) R.lessOnly = true;
    else if (/\b(1|one) more\b/.test(t) && !/less/.test(t)) R.moreOnly = true;
    // a list of fraction words: "halves, quarters and fifths" (as decimals by making hundredths)
    var FL = { halves: 2, thirds: 3, quarters: 4, fourths: 4, fifths: 5, sixths: 6, eighths: 8 };
    var ml = /\b(?:\d+ )?(halves|thirds|quarters|fourths|fifths|sixths|eighths)((, | and |, and )(?:\d+ )?(halves|thirds|quarters|fourths|fifths|sixths|eighths))+/.exec(t);
    if (ml) R.denList = ml[0].match(/halves|thirds|quarters|fourths|fifths|sixths|eighths/g).map(function (w) { return FL[w]; });
    // counting back (not "on and back"); counting "from 50 to 100"
    if (/count(ing|s)? back|backwards?/.test(t) && !/forwards?|and back|on and back/.test(t)) R.back = true;
    var mf = /\bfrom (\d+) to (\d+)\b/.exec(String(title || '').toLowerCase());
    if (mf && +mf[1] >= 10 && /count/.test(t)) R.from = +mf[1];
    var mb = /\b(beyond|count(ing)? past) (\d+)\b/.exec(String(title || '').toLowerCase() + ' . ' + String(ican || '').toLowerCase());
    if (mb) R.from = +mb[3] + 1;
    // take away, or add more (PreK and Kindergarten keep to the one action)
    if (/take away|taken away|takes away/.test(t) && !/\badd/.test(t)) R.takeAway = true;
    else if (/\badd(ed|s)?\b|add more/.test(t) && !/take|subtract|less|differen|famil|sentence|bond|part/.test(t)) R.addOn = true;
    if (/across (a |the )?(10|ten)\b|cross(es|ing)? (a |the )?(10|ten)\b|bridg\w* (10|ten)\b|mak(e|ing) (a )?10 first|to the next 10 first/.test(t) && !/not across|no exchange/.test(t)) R.cross = 0;
    if (/across (a |the )?(100|hundred)\b|cross(es|ing)? (a |the )?(100|hundred)\b|past the next hundred/.test(t)) R.cross = 1;
    if (/no exchang|without (an )?exchang|without regroup|no regroup|not cross/.test(t)) R.carry = 0;
    else if (/with (an |one )?exchang|with regroup|\bregroup|exchange/.test(t) && /add|subtract|column/.test(t)) R.carry = 1;
    var m = /\b(up to (a |an )?)?(one|two|three|four|[1-6])[- ]digit (numbers? )?(by|and|×|x|from) (a |an )?(one|two|three|four|[1-6])[- ]digit/.exec(t);
    // add or subtract: "two 2-digit numbers", "a 3-digit and a 1-digit number"
    var m2 = /\btwo (one|two|three|four|[1-6])[- ]digit numbers\b/.exec(t);
    if (m2 && /\b(add|subtract)/.test(t)) R.as = [W[m2[1]], W[m2[1]]];
    else if (m && /\b(add|subtract)/.test(t) && !/multipl|divid/.test(t)) R.as = [Math.max(W[m[3]], W[m[7]]), Math.min(W[m[3]], W[m[7]])];
    // (the title) add to the next 10 (or 100): the total is that 10
    m2 = /\bto the next (10|ten|100|hundred)\b/.exec(String(title || '').toLowerCase());
    if (m2) R.next = /^(10|ten)$/.test(m2[1]) ? 10 : 100;
    if (m && /multipl/.test(t)) R.mul = [Math.max(W[m[3]], W[m[7]]), Math.min(W[m[3]], W[m[7]])].concat(m[1] ? ['upto'] : []);
    if (m && /divid/.test(t)) R.div = [W[m[3]], W[m[7]]].concat(m[1] ? ['upto'] : []);
    if (/(add|subtract|multiply)\w* (to |from )?(two |a )?mixed numbers?/.test(t)) R.mixed = 1;
    // multiply a unit fraction / a non-unit fraction by a whole number
    if (/multiply (a |an )?non-unit fraction/.test(t)) R.unit = false;
    else if (/multiply (a |an )?unit fraction/.test(t)) R.unit = true;
    // rounding: to the nearest 10, 100 ..., whole number, tenth (1 decimal place)
    if (/\bround/.test(t)) {
      var rt = {}, rr = /nearest ((?:(?:\d[\d,]*\d|\d)(?:, | or | and |,? or |,? and ))*(?:\d[\d,]*\d|\d|whole number|tenth|hundredth))|to (1|2|one|two) decimal places?/g, mm;
      while ((mm = rr.exec(t))) {
        if (mm[2]) rt[/^(1|one)$/.test(mm[2]) ? 'tenth' : 'hundredth'] = 1;
        else mm[1].split(/,? or |,? and |, /).forEach(function (x) { rt[x.replace(/,/g, '').trim()] = 1; });
      }
      if (Object.keys(rt).length) R.round = Object.keys(rt);
    }
    // tenths, hundredths or thousandths as decimals: the decimals have that many places
    var tl0 = String(title || '').toLowerCase(), dw = /\b(tenths|hundredths|thousandths)\b/.exec(tl0);
    if (dw && /decimal|place value/.test(tl0) && !/fraction|and (tenths|hundredths|thousandths)/.test(tl0)) {
      // (decimals "to thousandths": up to 3 places; "thousandths as decimals": 3 places)
      if (/\bto (tenths|hundredths|thousandths)/.test(tl0)) R.dpMax = { tenths: 1, hundredths: 2, thousandths: 3 }[dw[1]];
      else R.dp = { tenths: 1, hundredths: 2, thousandths: 3 }[dw[1]];
    }
    if (/\bwithin (1|one)\b(?!,?\d)/.test(t)) R.max1 = 1;
    // a digit is worth 10 times as much: × and ÷ by 10, 100, 1,000
    if (/\b(10|ten) times (as much|the size|as big|bigger|greater)/.test(t)) R.tables = (R.tables || []).concat([10, 100, 1000]);
    // a lesson on an operation (its title starts Add, Subtract, Multiply, Divide): each problem has a sentence with it
    var tm = /^(add|subtract|multiply|divide)\b(?! more)(?: and (add|subtract|multiply|divide)\b)?/.exec(String(title || '').toLowerCase());
    if (tm) { var OPW = { add: '+', subtract: '−', multiply: '×', divide: '÷' }; R.ops = [OPW[tm[1]]].concat(tm[2] ? [OPW[tm[2]]] : []); }
    // decimals across 1 (0.7 + 0.5 = 1.2); fractions greater than 1; a lesson on comparing
    if (/\bacross (1|one)\b|\bcross(es|ing)? (1|one)\b/.test(t)) R.crossOne = 1;
    if (/greater than (1|one)\b/.test(String(title || '').toLowerCase())) R.gt1 = 1;
    if (/^(compare|comparing)\b(?! digit)/.test(String(title || '').toLowerCase())) R.cmp = 1;
    if (/different numbers? of decimal places/.test(t)) R.dpSame = false;
    else if (/same numbers? of decimal places/.test(t)) R.dpSame = true;
    // divide by 1 and by itself; multiply by 1 and 0
    if (/divide \w* ?(a )?number by 1 and (by )?itself/.test(t)) R.self = 1;
    if (/multiply \w* ?by (0 and 1|1 and 0)\b/.test(t)) R.zeroOne = 1;
    // a lesson on one fraction (Recognize a quarter, Find a half, Find three quarters): its denominator only
    var fw = {}, fre = /\b(halves|half|thirds?|quarters?|fourths?|tenths?|hundredths?|thousandths?)\b/g, tl = String(title || '').toLowerCase();
    while ((m = fre.exec(tl))) fw[FW[m[1]]] = 1;
    if (Object.keys(fw).length === 1 && !/equivalent|compare|order|add|subtract|mixed|improper|decimal|of an amount|multipl|divid/.test(tl)) R.den = +Object.keys(fw)[0];
    if (/remainder/.test(t) && !/no remainder|without remainder/.test(t)) R.rem = 1;
    if (/no remainder|without remainder/.test(t)) R.rem = 0;
    // × or ÷ by 10, 100 or 1,000: "Divide a 1- or 2-digit number by 100", "Multiply by 10, 100 and 1,000"
    var mby = /\b(multiply|divide|multiplying|dividing)\b[^.]*?\bby ((?:1,?0+)(?:(?:, | and | or |, and )1,?0+)*)\b/.exec(String(title || '').toLowerCase());
    if (mby) R.by = mby[2].match(/1,?0+/g).map(function (x) { return +x.replace(/,/g, ''); });
    // the times tables: "the 7 times-table", "the 3, 6 and 9 times-tables", "multiply and divide by 12", "multiples of 4"
    // (multiples of 10 or 100 are the round numbers 20, 300 ..., not a table)
    var tb = {}, re2 = /\b((?:\d+, )*\d+(?: and \d+)?) times[- ]tables?|\b(?:multiply|divide|multiply and divide) by (\d+)\b|\bmultiples of (\d+)\b/g;
    while ((m = re2.exec(t))) (m[1] || m[2] || m[3]).match(/\d+/g).forEach(function (x) { x = +x; if (x > 1 && !(m[3] && x % 10 === 0)) tb[x] = 1; });
    if (Object.keys(tb).length) R.tables = Object.keys(tb).map(Number).sort(function (a, b) { return a - b; });
    m = /\b(add|subtract|count on|count back)\w* (\d+)s\b/.exec(t) || /\d+s, \d+s|\d+s or \d+s/.test(t) ? null : (/\d+, \d+ or \d+|\d+ or \d+ (more|less)/.test(t) ? null : /\b()(\d+) more\b|\b()(\d+) less\b/.exec(t));
    if (m && /^(1|10|100|1000)$/.test(m[2] || m[4])) R.ub = Math.round(Math.log10(+(m[2] || m[4])));
    m = /\b(within|to|up to) (\d[\d,]*)\b(?! (minutes|o'clock|first))/.exec(t);
    if (m && !/round|nearest|convert|equal|compare|count to|times|next|bonds?|make|total/.test(t.slice(Math.max(0, m.index - 14), m.index))) { var n = +m[2].replace(/,/g, ''); if (n >= 5) R.max = n; }
    return R;
  }
  function signature(rows, meta) {
    meta = meta || {};
    var nFrac = 0, nDec = 0, nEq = 0;
    var eqs = [], units = {}, dens = {}, grans = {}, stp = {}, money = false, bands = [], dps = {}, kinds = {}, ops = {}, nrows = 0, neg = false, top = 0;
    (rows || []).forEach(function (r) {
      nrows++;
      var all = [r.text, r.answer].join(' . ');
      var re3 = rowEqs(r.text || '', r.answer || '');
      re3.forEach(function (e) { var f = eqFeat(e); delete f.vals; eqs.push(f); kinds[f.kind] = 1; ops[f.op] = 1; });
      var P = parse(all);
      if (re3.length) nEq++;
      if (P.fracs.length || /\b(halves|half|thirds?|quarters?|fourths?|fifths?|sixths?|sevenths?|eighths?|ninths?|twelfths?)\b/i.test(all)) nFrac++;
      if (P.dp || /tenths?|hundredths?/i.test(all)) nDec++;
      P.units.forEach(function (u) { units[u] = 1; });
      P.fracs.forEach(function (x) { dens[x.d] = 1; });
      // the fractions a lesson names in words (one quarter, three quarters, 2 thirds)
      (all.match(/\b(half|halves|thirds?|quarters?|fourths?|fifths?|sixths?|sevenths?|eighths?|ninths?|twelfths?)\b/gi) || []).forEach(function (w) { dens[FW[w.toLowerCase()]] = 1; });
      P.times.forEach(function (x) { var g = x.word ? WORDG[x.word] : GRAN(x.m); if (g) grans[g] = 1; });
      if (P.money) money = true;
      if (/(^|[\s,(])[-−]\d|below zero|negative/.test(all)) neg = true;
      steps([r.text, r.answer, r.pictext].join(' . ')).forEach(function (x) { stp[x] = 1; });
      if (P.dp) dps[P.dp] = 1;
      var nn = tokens(all + ' . ' + (r.pictext || '')).filter(function (t) { return t.t === 'n' && !t.frac; }).map(function (t) { return t.v; });
      if (nn.length) bands.push(band(Math.max.apply(null, nn)));
      // the biggest number a child writes (the answers), not the wrong choices
      tokens(r.answer || '').forEach(function (t) { if (t.t === 'n' && !t.frac && t.v === Math.floor(t.v)) top = Math.max(top, t.v); });
    });
    bands.sort(function (a, b) { return a - b; });
    tokens([meta.title, meta.ican].join(' . ')).forEach(function (t) { if (t.t === 'n' && !t.frac && t.v === Math.floor(t.v)) top = Math.max(top, t.v); });
    return {
      id: meta.id || '', grade: meta.grade || '', title: meta.title || '', ican: meta.ican || '', rows: nrows,
      eqs: eqs, kinds: Object.keys(kinds), ops: Object.keys(ops), units: Object.keys(units).sort(), money: money,
      dens: Object.keys(dens).map(Number).sort(function (a, b) { return a - b; }), steps: Object.keys(stp).map(Number).sort(function (a, b) { return a - b; }), grans: Object.keys(grans), dps: Object.keys(dps).map(Number),
      band: bands.length ? [bands[0], bands[bands.length - 1]] : null, neg: neg, top: top,
      share: nrows ? { frac: +(nFrac / nrows).toFixed(2), dec: +(nDec / nrows).toFixed(2), eq: +(nEq / nrows).toFixed(2) } : null,
      named: named(meta.title, meta.ican), over: meta.over || null,
      // most of the lesson's + and − sentences are with multiples of 10 (30 + 50, 70 − 10): the sheet's are too
      round: (function () { var as = eqs.filter(function (e) { return e.kind === 'int' && (e.op === '+' || e.op === '−') && e.da != null && !e.bal; }), r = as.filter(function (e) { return e.round; }); return as.length >= 3 && r.length / as.length >= 0.6; })()
    };
  }

  // ------------------------------------------------------------------ does a made sentence match a lesson sentence?
  var near = function (x, y) { return Math.abs(x - y) <= 1; };
  function compat(g, l) {
    if (g.op !== l.op || g.kind !== l.kind || g.bal !== l.bal) return false;
    if (g.bal) return true;
    // a number split up (92 = 60 + 32, 456 = 400 + 50 + 6): the parts and their sizes
    if (g.first || l.first) return !!g.first === !!l.first && g.n === l.n && g.op === l.op && near(digits(g.res), digits(l.res));
    if (g.kind === 'int' && (g.op === '+' || g.op === '−') && g.da != null && l.da != null) {
      if ((g.ub >= 0) !== (l.ub >= 0) || (l.ub >= 0 && g.ub !== l.ub)) return false;
      if (Math.min(g.carry, 2) !== Math.min(l.carry, 2)) return false;
      if (l.ub >= 0 && l.carry && g.cplace !== l.cplace) return false;
      if (!!l.bond !== !!g.bond) return false;
      // the same digits, or (3 digits and more) one digit fewer or more in both numbers: smaller or bigger numbers, the same feature
      // (adding or taking 1s, 10s or 100s: the start number may have one digit fewer or more, 96 + 40 is an easier 583 + 50)
      if (l.ub >= 0 && g.db === l.db && Math.abs(g.da - l.da) === 1 && g.da >= g.db) return true;
      return (g.da === l.da && g.db === l.db) || (l.da >= 3 && l.db >= 2 && Math.abs(g.da - l.da) === 1 && g.da - g.db === l.da - l.db);
    }
    if (g.kind === 'int' && g.op === '+' && (g.three || l.three)) return !!g.three === !!l.three && (g.dmax === l.dmax || (l.dmax >= 3 && Math.abs(g.dmax - l.dmax) === 1));
    if (g.kind === 'int' && g.op === '×') return g.dmin === l.dmin && g.dmax === l.dmax && g.round === l.round && (g.n === l.n);
    // (a times-table division fact: 8 ÷ 4 is an easier 56 ÷ 7)
    if (g.kind === 'int' && g.op === '÷') return g.dB === l.dB && (g.dA === l.dA || (l.dA === 2 && l.dB === 1 && g.dA === 1)) && g.dQ >= Math.min(l.dQ, 2) && !!g.rem === !!l.rem && g.round === l.round;
    if (g.kind === 'frac') {
      if (g.same != null && l.same != null && g.same !== l.same) return false;
      if (g.related != null && l.related != null && g.related !== l.related) return false;
      if ((g.op === 'of' || l.op === 'of') && g.miss && l.miss && g.miss !== l.miss) return false;
      // (a fraction of an amount: a unit fraction, 1/5 of 20, or not, 3/5 of 20, is the lesson's own)
      return g.mixed === l.mixed && g.nmixed === l.nmixed && g.whole === l.whole && (g.op === 'of' ? g.unit === l.unit : (!l.unit || g.unit)) && g.n === l.n;
    }
    if (g.kind === 'dec') return g.dp === l.dp && g.whole === l.whole && g.int10 === l.int10 && (g.n !== 2 || l.n !== 2 || g.dpSame === l.dpSame) && !!g.bond === !!l.bond;
    return g.n === l.n;
  }
  // the lesson's named feature, for one made sentence: null (fits) or why not
  function namedWhy(N, f, e) {
    if (f.kind === 'int' && (f.op === '+' || f.op === '−') && f.da != null) {
      var a = f.op === '+' ? Math.max(e.terms[0].v, e.terms[1].v) : f.res, c = f.op === '+' ? f.res : e.terms[0].v;
      if (N.cross === 0 && (!(f.carry && f.cplace === 0) || (f.op === '+' ? f.res : e.terms[0].v) % 10 === 0 || (f.op === '−' && f.res % 10 === 0))) return 'does not cross a ten';
      // across a 100: adding 10s jumps past a hundred (875 + 40); two 3-digit numbers exchange 10 tens (147 + 162)
      if (N.cross === 1 && (f.ub >= 0 ? Math.floor(a / 100) === Math.floor(c / 100) : f.cplaces.indexOf(1) < 0)) return 'does not cross a hundred';
      if (N.carry === 0 && f.carry) return 'has an exchange';
      if (N.carry === 1 && !f.carry) return 'has no exchange';
      if (N.as && (Math.max(f.da, f.db) !== N.as[0] || Math.min(f.da, f.db) !== N.as[1])) return 'is not ' + N.as[0] + '-digit and ' + N.as[1] + '-digit';
      if (N.next && f.op === '+' && f.res % N.next !== 0) return 'does not make the next ' + N.next;
      if (N.ub != null && f.ub !== N.ub && !(f.op === '−' && f.res >= 0 && unitPow(f.res) === N.ub)) return 'does not add or subtract ' + Math.pow(10, N.ub) + 's';
    }
    if (f.kind === 'int' && f.op === '×' && N.mul) {
      if (N.mul[2] === 'upto' ? (f.dmin !== N.mul[1] || f.dmax > N.mul[0]) : (f.dmin !== N.mul[1] || f.dmax !== N.mul[0])) return 'is not ' + N.mul[0] + '-digit by ' + N.mul[1] + '-digit';
    }
    if (f.kind === 'int' && f.op === '÷' && N.div && (f.dB !== N.div[1] || (N.div[2] ? f.dA > N.div[0] || f.dQ < 2 : f.dA !== N.div[0]))) return 'is not ' + N.div[0] + '-digit by ' + N.div[1] + '-digit';
    if (N.mixed && f.kind === 'frac' && (f.op === '+' || f.op === '−' || f.op === '×') && !f.mixed) return 'has no mixed number';
    if (N.unit != null && f.kind === 'frac' && f.op === '×' && !f.mixed && f.unit !== N.unit) return N.unit ? 'is not a unit fraction' : 'is a unit fraction';
    if (N.unit != null && f.kind === 'frac' && f.op !== '×' && f.op !== 'of') return 'is not multiplying a fraction';
    if (N.crossOne && f.kind === 'dec' && (f.op === '+' || f.op === '−') && e.terms.length === 2) {
      // an exchange out of the tenths into the ones (0.7 + 0.5, 3.1 − 0.4), not only a bigger whole number (4.2 + 7.5)
      var sc = Math.pow(10, f.dp), ex = carries(Math.round(e.terms[0].v * sc), Math.round(e.terms[1].v * sc), f.op);
      if (ex.indexOf(f.dp - 1) < 0) return 'does not cross a whole one';
    }
    if (N.dpSame != null && f.kind === 'dec' && (f.op === '+' || f.op === '−') && e.terms.length === 2 && f.dpSame !== N.dpSame) return N.dpSame ? 'has different decimal places' : 'has the same decimal places';
    if (N.self && f.kind === 'int' && f.op === '÷' && !(f.divisor === 1 || e.terms[0].v === e.terms[1].v)) return 'is not dividing by 1 or by itself';
    if (N.zeroOne && f.kind === 'int' && f.op === '×' && !e.terms.some(function (t) { return t.v === 0 || t.v === 1; })) return 'is not multiplying by 0 or 1';
    if (f.kind === 'int' && f.op === '÷' && N.rem != null && !!f.rem !== !!N.rem) return N.rem ? 'has no remainder' : 'has a remainder';
    if (N.tables && f.kind === 'int' && (f.op === '×' || f.op === '÷')) {
      var vs = e.terms.map(function (t) { return t.v; }).concat([f.res]);
      if (!vs.some(function (v) { return N.tables.indexOf(v) >= 0; })) return 'is not in the ' + N.tables.join(', ') + ' times table';
      // a times-table fact goes up to 12 × the table (31 × 12 is not a 12 times-table fact)
      var tv = e.terms.map(function (t) { return t.v; }), small = N.tables.filter(function (x) { return x <= 12 && x !== 10; });
      if (small.length && f.op === '×' && tv.length === 2 && !tv.some(function (v, i) { return small.indexOf(v) >= 0 && tv[1 - i] <= 12; })) return 'is past the ' + small.join(', ') + ' times table';
      if (small.length && f.op === '÷' && tv.length === 2 && !(small.indexOf(tv[1]) >= 0 && f.res <= 12) && !(small.indexOf(f.res) >= 0 && tv[1] <= 12)) return 'is past the ' + small.join(', ') + ' times table';
    }
    return null;
  }
  function check(sig, p) {
    if (!sig) return { ok: true, why: '' };
    // a problem with no frame (Work out 221 + 718 in columns): its answer is the bare sum's result
    var text = problemText(p), at = !String(p.frame || '').trim() && !p.choices ? tokens(String(p.answer)).filter(function (t) { return t.t === 'n'; }) : [];
    var P = parse(text, at.length === 1 ? at[0] : null), N = sig.named || {}, why = [];
    // "Is it right? 31 ÷ 10 = 0.31": a sentence that is not right is read as the right one (31 ÷ 10 = 3.1), the skill it asks
    var fixed = text;
    P.eqs.forEach(function (e) {
      if (e.bal || truth(e) || e.res.frac || e.terms.some(function (t) { return t.frac; }) || !e.ops.every(function (o) { return o === e.ops[0]; })) return;
      var v = e.terms.map(function (t) { return t.v; }), o = e.ops[0];
      var c = o === '+' ? v.reduce(function (a, b) { return a + b; }, 0) : o === '×' ? v.reduce(function (a, b) { return a * b; }, 1) : o === '−' && v.length === 2 ? v[0] - v[1] : o === '÷' && v.length === 2 && !e.rem ? v[0] / v[1] : null;
      if (c == null || c < 0) return;
      var cs = String(+c.toFixed(6)), i = fixed.indexOf('= ' + e.res.s);
      if (i >= 0) fixed = fixed.slice(0, i) + '= ' + cs + fixed.slice(i + 2 + e.res.s.length);
    });
    if (fixed !== text) { text = fixed; P = parse(text, at.length === 1 ? at[0] : null); }
    var over = sig.over || {};
    // the kind of numbers: units, money, clock times
    // (units in a word problem's story are its context, unless the lesson itself works with units)
    if (sig.units.length || !/^wp_/.test(p.type)) P.units.forEach(function (u) { if (sig.units.indexOf(u) < 0 && !(over.units && over.units.indexOf(u) >= 0)) why.push('unit ' + u + ' is not in the lesson'); });
    if (P.money && !sig.money) why.push('money is not in the lesson');
    if (P.fracs.length && sig.kinds.indexOf('frac') < 0 && !sig.dens.length) why.push('fractions are not in the lesson');
    if (p.meta && p.meta.h != null && p.meta.m != null && sig.grans.length) {
      var fine = Math.min.apply(null, sig.grans.map(Number));
      if (p.meta.m % fine !== 0) why.push('the time ' + p.meta.h + ':' + (p.meta.m < 10 ? '0' : '') + p.meta.m + ' is not like the lesson\'s times');
    }
    // the number sentences: each like one of the lesson's own
    if (/[<>]|<, >/.test(text) && /Write <|compare|greater|smaller|less than/i.test(text)) P.eqs = P.eqs.concat(exprs(text.replace(/⟦[^⟧]*⟧/g, ' . ')));
    var seen = {}, ge = P.eqs.filter(function (e) { var k = eqKey(e); if (seen[k]) return false; seen[k] = 1; return true; });
    var big = function (e) { return Math.max.apply(null, e.terms.map(function (t) { return t.v; }).concat([e.res.v])); };
    var main = ge.length ? ge.reduce(function (a, e) { return big(e) >= big(a) ? e : a; }) : null;
    if (N.tables && ge.some(function (e) { var f = eqFeat(e); return f.kind === 'int' && (f.op === '×' || f.op === '÷'); })) {
      // (the sentences with a missing number are the question: "Use 3 × 4 = 12 to find 4 × 4" asks 4 × 4)
      var asked = ge.filter(function (e) { var f = eqFeat(e); return f.kind === 'int' && (f.op === '×' || f.op === '÷') && (e.res.blank || e.terms.some(function (t) { return t.blank; })); });
      if (!asked.length) asked = ge;
      if (!asked.some(function (e) { return !namedWhy({ tables: N.tables }, eqFeat(e), e); })) why.push('not in the ' + N.tables.join(', ') + ' times table');
    }
    if (N.by) {
      var md = ge.filter(function (e) { return e.ops.length === 1 && (e.ops[0] === '×' || e.ops[0] === '÷'); });
      if (md.length && !md.some(function (e) { return e.terms.some(function (t, i) { return N.by.indexOf(t.v) >= 0 && (e.ops[0] === '×' || i === 1); }); })) why.push('not × or ÷ by ' + N.by.join(', '));
    }
    // counting in the table's steps (Count on in 7s): up to 12 times the table, like its facts
    var smallT = (N.tables || []).filter(function (x) { return x <= 12 && x !== 10; }), cin = /count(?:s| on| back)? in (\d+)s/i.exec(text);
    if (smallT.length && cin && smallT.indexOf(+cin[1]) >= 0 && Math.max.apply(null, P.nums.concat([0])) > 12 * +cin[1]) why.push('counts past 12 × ' + cin[1]);
    if (N.minDigits && main && String(Math.floor(Math.max.apply(null, main.terms.map(function (t) { return t.v; }).concat([main.res.v])))).length < N.minDigits) why.push('its numbers have fewer than ' + N.minDigits + ' digits');
    var N2 = Object.assign({}, N); delete N2.tables;
    ge.forEach(function (e) {
      if (e !== main) return;
      var f = eqFeat(e);
      var nw = namedWhy(N2, f, e); if (nw) { why.push(eqKey(e) + ' ' + nw); return; }
      if (sig.round && f.kind === 'int' && (f.op === '+' || f.op === '−') && f.da != null && !f.bal && !f.round) { why.push(eqKey(e) + ' is not with multiples of 10, like the lesson'); return; }
      if (!sig.eqs.length) return;
      var same = sig.eqs.filter(function (l) { return l.op === f.op && l.kind === f.kind; });
      if (!same.length) { why.push(eqKey(e) + ': the lesson has no ' + f.kind + ' ' + f.op + ' sentence'); return; }
      if (!same.some(function (l) { return compat(f, l); })) why.push(eqKey(e) + ': not like the lesson\'s ' + f.kind + ' ' + f.op + ' sentences');
    });
    // the size: the lesson's numbers (a named "to 20"), and for a problem with no sentence the lesson's size band
    var pn = tokens(picText(p)).filter(function (t) { return t.t === 'n' && !t.frac; }).map(function (t) { return t.v; });
    var nn = P.nums.concat(pn).filter(function (v) { return v === Math.floor(v); });
    var mx = nn.length ? Math.max.apply(null, nn) : 0;
    if (N.max && mx > N.max && !(over.max && mx <= over.max)) why.push(mx + ' is past ' + N.max);
    if (N.back && !/back|before|backwards?/i.test(text)) why.push('not counting back');
    if (N.from && mx < N.from) why.push('its numbers are below ' + N.from);
    if (/^(PK|K)$/.test(sig.grade)) {
      if (N.takeAway && (/\b(added|in all|more)\b|\+/.test(text) && !/take|taken|left|−/.test(text))) why.push('adds; the lesson takes away');
      if (N.addOn && /take away|taken away|\bleft\b|−/.test(text)) why.push('takes away; the lesson adds');
    }
    if (/^(PK|K)$/.test(sig.grade) && N.focus) {
      // (from the first number to one step past the last: 6 to 9 for "6, 7 and 8", 20 to 60 for "20, 30, 40 and 50")
      // (the biggest number: "2 tens = 20" is about 20)
      var mf2 = Math.max.apply(null, P.nums.filter(function (v) { return v === Math.floor(v); }).concat([-1]));
      var outF = mf2 >= 0 && (mf2 < N.focus[0] || mf2 > N.focus[1] + N.focus[2]) ? [mf2] : [];
      if (outF.length) why.push(outF[0] + ' is not near ' + N.focus.join(' to ') + ' (the lesson\'s numbers)');
    }
    // PreK and Kindergarten keep to the lesson's own numbers (to 5, to 10, to 20, to 50)
    var cap = sig.top <= 5 ? 5 : sig.top <= 10 ? 10 : sig.top <= 20 ? 20 : sig.top;
    if (/^(PK|K)$/.test(sig.grade) && sig.top && mx > cap && !(over.max && mx <= over.max)) why.push(mx + ' is past the lesson\'s numbers (to ' + cap + ')');
    var nn2 = nn.filter(function (v) { return v >= 2; });
    if (!ge.length && sig.band && nn2.length && !P.fracs.length && !P.dp && !P.times.length && !over.anyBand) {
      var b = band(mx);
      if (b > sig.band[1] + (over.bandUp || 0)) why.push(mx + ' is bigger than the lesson\'s numbers');
      else if (b < sig.band[0] - 1 - (over.bandDown || 0)) why.push(mx + ' is smaller than the lesson\'s numbers');
    }
    if (N.ops && !P.money && !P.eqs.some(function (e) { return e.ops.some(function (o) { return N.ops.indexOf(o) >= 0 || (o === 'of' && N.ops.indexOf('×') >= 0); }); })) why.push('no ' + N.ops.join(' or ') + ' sentence');
    if (N.lessOnly && !/less|before|back|−/i.test(text)) why.push('not 1 less');
    if (N.moreOnly && !/more|after|count(s)? on|\+/i.test(text)) why.push('not 1 more');
    if (N.unitOnly && P.fracs.some(function (x) { return Math.abs(x.v - 1 / N.unitOnly) > 1e-9; })) why.push('a fraction is not 1/' + N.unitOnly);
    // Grades 1 and 2 (CCSS 1.G.3, 2.G.3): halves, thirds and fourths only
    if (/^G[12]$/.test(sig.grade)) {
      var wd = (text.match(/\b(fifths?|sixths?|sevenths?|eighths?|ninths?|tenths?|twelfths?)\b/gi) || []).length;
      if (wd || P.fracs.some(function (x) { return x.d > 4; })) why.push('a fraction past halves, thirds and fourths (Grade ' + sig.grade.slice(1) + ')');
    }
    // Grades 3 and 4 (CCSS 3.NF, 4.NF): the grade's denominators, or the lesson's own
    var CD = { G3: [2, 3, 4, 6, 8], G4: [2, 3, 4, 5, 6, 8, 10, 12, 100] }[sig.grade];
    if (CD) P.fracs.forEach(function (x) { if (CD.indexOf(x.d) < 0 && (sig.dens || []).indexOf(x.d) < 0 && x.d !== 1000) why.push('denominator ' + x.d + ' is past Grade ' + sig.grade.slice(1)); });
    if (N.denList && P.fracs.length) {
      var okd = function (d) { return N.denList.indexOf(d) >= 0 || (d !== 10 && d !== 100 && (sig.dens || []).indexOf(d) >= 0); };
      if (!P.fracs.some(function (x) { return okd(x.d); })) why.push('no ' + N.denList.join(', ') + ' fractions');
    }
    if (P.dp && !sig.dps.length && !N.dp && !N.dpMax && !P.money && !sig.money) why.push('it has decimals; the lesson has none');
    if (N.dpMax && P.dp > N.dpMax) why.push('its decimals have more than ' + N.dpMax + ' places');
    if (N.dp && P.dp !== N.dp) why.push('its decimals do not have ' + N.dp + ' places');
    if (N.max1 && P.nums.some(function (v) { return v > 1; })) why.push('a number is past 1');
    if (N.gt1 && P.fracs.length && !P.fracs.some(function (x) { return x.v > 1; })) why.push('no fraction greater than 1');
    if (N.cmp && !/[<>]|greater|greatest|smaller|smallest|less than|more than|order|compare|same|equal|true or false|right\?/i.test(text)) why.push('not a comparison');
    // rounding to the lesson's place
    if (N.round && /\bround/i.test(text)) {
      var tg = /nearest (1,?000,?000|100,?000|10,?000|1,?000|100|10|whole number|tenth|hundredth)\b|to (1|2|one|two) decimal places?/i.exec(text);
      if (tg) { var tk = (tg[1] || (/^(1|one)$/i.test(tg[2]) ? 'tenth' : 'hundredth')).replace(/,/g, '').toLowerCase(); if (N.round.indexOf(tk) < 0) why.push('rounds to the nearest ' + tk + ', the lesson to ' + N.round.join(', ')); }
    }
    // the same (or different) numbers of decimal places in a comparison
    var dps = tokens(text.replace(/⟦[^⟧]*⟧/g, ' ')).filter(function (t) { return t.t === 'n' && t.dp; }).map(function (t) { return t.dp; });
    if (N.dpSame === true && dps.length >= 2 && dps.some(function (d) { return d !== dps[0]; }) && !P.eqs.length) why.push('the decimals do not have the same number of places');
    // the lesson's kind of problem: a lesson that is all fractions (or decimals, or number sentences) keeps to them
    var hasFrac = P.fracs.length > 0 || /\b(halves|half|thirds?|quarters?|fourths?|fifths?|sixths?|sevenths?|eighths?|ninths?|twelfths?)\b/i.test(text);
    if (sig.share && sig.share.frac >= 0.8 && !hasFrac) why.push('no fraction (the lesson is all fractions)');
    if (sig.share && sig.share.dec >= 0.8 && !P.dp && !/tenths?|hundredths?/i.test(text)) why.push('no decimal (the lesson is all decimals)');
    if (sig.share && sig.share.eq >= 0.8 && !P.eqs.length && !/[<>]/.test(text)) why.push('no number sentence (the lesson is all number sentences)');
    if (N.den) P.fracs.forEach(function (x) { if (x.d !== N.den) why.push(x.s + ' is not in ' + N.den + 'ths (the lesson\'s fraction)'); });
    // numbers below zero only where the lesson has them
    var neg = (p.meta && p.meta.seq || []).some(function (v) { return +v < 0; }) || /^[-−]\d/.test(String(p.answer));
    if (neg && !sig.neg) why.push('numbers below zero are not in the lesson');
    if (P.fracs.length && sig.dens.length) {
      var dm = Math.max.apply(null, sig.dens);
      // a lesson with few denominators (halves, quarters) keeps to them; with more, any denominator up to its biggest
      var few = sig.dens.length <= 4;
      P.fracs.forEach(function (x) { if (sig.dens.indexOf(x.d) < 0 && (few || x.d > dm) && !(over.dens && over.dens.indexOf(x.d) >= 0)) why.push('denominator ' + x.d + ' is not the lesson\'s'); });
    }
    // counting in steps: the lesson's steps (count in 10s is not count in 1s)
    if (sig.steps && sig.steps.length && !ge.length) {
      var gs = steps(text);
      if (gs.length && !gs.some(function (x) { return sig.steps.indexOf(x) >= 0; })) why.push('counts in ' + gs.join(', ') + 's, the lesson in ' + sig.steps.join(', ') + 's');
    }
    if (over.test) { var w = over.test(p, P, ge.map(eqFeat)); if (w) why.push(w); }
    return { ok: !why.length, why: why.join('; ') };
  }

  // a type's params kept on the lesson's skill (the sheet's own copy; regen_matches.json is not changed): a times-table fact
  // type matched with no table (it makes the 3 times table) makes the lesson's table
  var TABLED = { multdiv_fact: 1, multdiv_missing: 1 };
  function adjust(sig, type, params) {
    var N = (sig && sig.named) || {}, P = Object.assign({}, params);
    if (TABLED[type] && N.tables && N.tables.indexOf(P.table) < 0) P.table = N.tables[N.tables.length - 1];
    // a PreK "how many were added?" lesson asks only that (the engine picks + or − at random)
    if (type === 'addsub_change' && !P.op && (N.addOn || N.takeAway)) P.op = N.addOn ? '+' : '\u2212';
    return P;
  }
  var SkillFit = { adjust: adjust, exprs: exprs, parse: parse, tokens: tokens, equations: equations, eqFeat: eqFeat, problemText: problemText, picText: picText, unitPow: unitPow, carries: carries, rowEqs: rowEqs, steps: steps, signature: signature, check: check, compat: compat, named: named, band: band };
  if (typeof module !== 'undefined' && module.exports) module.exports = SkillFit; else root.SkillFit = SkillFit;
})(typeof window !== 'undefined' ? window : this);
