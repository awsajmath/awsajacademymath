/* Elementary Math: Regenerate engine, Grade 6 enrichment (Tim, 5 Dec: "Easier / Harder: a full ladder for every problem",
 * "for G5 and other top-of-strand problems, Grade 6 CCSS standards ... tag each with its 6.x code").
 *
 * These types are the top Enrichment levels of the ladders (lessons/regen/ladder.js): no lesson problem is matched to
 * them. Each has 3 tiers, easy to hard, and its Grade 6 CCSS code (def.std, shown on the level: "Enrichment: Grade 6,
 * 6.RP.A.3c Percent of a number"). Answers are digit boxes (whole numbers, decimals) or a stacked fraction.
 * They are made with grade 'G5' params (the box size and the wording of Grade 5) and labelled Grade 6.
 *   g6_fracdiv     6.NS.A.1   divide a fraction by a fraction
 *   g6_longdiv     6.NS.B.2   long division, multi-digit by 2-digit
 *   g6_decimal     6.NS.B.3   add, subtract and multiply multi-digit decimals
 *   g6_gcf         6.NS.B.4   greatest common factor and least common multiple
 *   g6_ratio       6.RP.A.3a  equivalent ratios
 *   g6_percent     6.RP.A.3c  percent of a number, and the whole from a part
 *   g6_exponent    6.EE.A.1   whole-number exponents
 *   g6_expression  6.EE.A.2c  evaluate an expression
 *   g6_equation    6.EE.B.7   one-step equations
 *   g6_triangle    6.G.A.1    area of a triangle
 *   g6_mean        6.SP.B.5c  the mean of a data set
 * Solvers: grade6_test.js.
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? require('../regen.js') : null);
  if (!Regen || !Regen.register) throw new Error('grade6.js: load regen.js first');
  var K = Regen.kit, ri = K.ri, pick = K.pick, fmt = K.fmt, svgWrap = K.svgWrap;
  function gcd(a, b) { while (b) { var t = a % b; a = b; b = t; } return a; }
  function F(n, d) { return n + '/' + d; }
  var SUP = { 2: '²', 3: '³', 4: '⁴', 5: '⁵', 6: '⁶', 7: '⁷' };
  // exact decimals as integer units
  function dstr(u, dp) { var s = String(u); while (s.length <= dp) s = '0' + s; var o = dp ? s.slice(0, s.length - dp) + '.' + s.slice(s.length - dp) : s; return o.indexOf('.') >= 0 ? o.replace(/0+$/, '').replace(/\.$/, '') : o; }
  function dfmt(s) { var p = String(s).split('.'); return fmt(Number(p[0])) + (p[1] ? '.' + p[1] : ''); }
  function num(s) { return { ans: [String(s)] }; }
  function frac(n, d) { return { ans: [String(n), String(d)], join: '/', leak: 'joined', meta: { format: 'fraction', answerText: F(n, d) } }; }
  function reg(name, std, title, def) {
    def.label = 'Grade 6, ' + std + ': ' + title; def.std = std; def.title6 = title; def.grades = ['G5']; def.defaults = { G5: 1 };
    def.gradeLabel = 'Grade 6'; def.enrichment = true;
    Regen.register(name, def);
  }
  function out(core, a) {
    core.ans = a.ans; if (a.join) core.join = a.join; if (a.leak) core.leak = a.leak;
    core.meta = Object.assign({ format: 'number' }, a.meta || {}, core.meta || {});
    return core;
  }

  // ---------------------------------------------------------------- 6.NS.A.1 fraction ÷ fraction
  reg('g6_fracdiv', '6.NS.A.1', 'divide a fraction by a fraction', {
    tiers: function () { return [{ k: 'unit' }, { k: 'whole' }, { k: 'frac' }]; },
    pick: function (r, t) {
      for (var i = 0; i < 500; i++) {
        var a, b, c, d;
        if (t.k === 'unit') { a = 1; c = 1; b = ri(r, 2, 6); d = b * ri(r, 2, 4); }
        else { b = ri(r, 2, 9); a = ri(r, 1, b - 1); d = ri(r, 2, 12); c = ri(r, 1, d - 1); }
        if (gcd(a, b) !== 1 || gcd(c, d) !== 1 || (a === c && b === d)) continue;
        var n = a * d, m = b * c, g = gcd(n, m); n /= g; m /= g;
        if (t.k === 'unit' && m !== 1) continue;
        if (t.k === 'whole' && (m !== 1 || n < 2 || (a === 1 && c === 1))) continue;
        if (t.k === 'frac' && (m === 1 || n >= m)) continue;
        return { a: a, b: b, c: c, d: d, n: n, m: m };
      }
      throw new Error('g6_fracdiv');
    },
    build: function (v) {
      var x = F(v.a, v.b) + ' ÷ ' + F(v.c, v.d), ans = v.m === 1 ? String(v.n) : F(v.n, v.m), wr = v.a * v.c, wd = v.b * v.d, g = gcd(wr, wd);
      return out({
        prompt: 'Find ' + x + '.', frame: x + ' = []',
        steps: [{ text: 'Dividing by a fraction is multiplying by its reciprocal.', change: F(v.c, v.d) + ' → ' + F(v.d, v.c), say: 'Flip the second fraction.' },
          { text: 'Multiply the numerators and the denominators.', change: F(v.a, v.b) + ' × ' + F(v.d, v.c) + ' = ' + F(v.a * v.d, v.b * v.c), say: 'Top times top, bottom times bottom.' },
          { text: 'Write it in simplest form.', change: x + ' = ' + ans, say: 'The answer is ' + ans + '.' }],
        mistake: F(wr / g, wd / g) + ' = multiplied, not divided.'
      }, v.m === 1 ? num(v.n) : frac(v.n, v.m));
    }
  });

  // ---------------------------------------------------------------- 6.NS.B.2 long division
  reg('g6_longdiv', '6.NS.B.2', 'divide multi-digit numbers', {
    tiers: function () { return [{ lo: 100, hi: 999 }, { lo: 1000, hi: 9999 }, { lo: 10000, hi: 99999 }]; },
    pick: function (r, t) {
      for (var i = 0; i < 500; i++) {
        var d = ri(r, 12, 48), q = ri(r, Math.ceil(t.lo / d), Math.floor(t.hi / d)), n = q * d;
        if (n < t.lo || n > t.hi || q < 11 || d % 10 === 0) continue;
        return { n: n, d: d, q: q };
      }
      throw new Error('g6_longdiv');
    },
    build: function (v) {
      var x = fmt(v.n) + ' ÷ ' + v.d, inner = /\d0\d/.test(String(v.q)), wrong = inner ? Number(String(v.q).replace(/0/g, '')) : v.q + 10;
      return out({
        prompt: 'Find ' + x + '.', frame: x + ' = []',
        steps: [{ text: 'Estimate first.', change: fmt(v.n) + ' ÷ ' + v.d + ' is about ' + fmt(Math.round(v.n / v.d / 10) * 10 || v.q), say: 'Round the numbers to estimate.' },
          { text: 'Divide, multiply, subtract, bring down.', change: 'one digit at a time', say: 'Work from the biggest place.' },
          { text: 'Check: multiply back.', change: fmt(v.q) + ' × ' + v.d + ' = ' + fmt(v.n), say: x + ' = ' + fmt(v.q) + '.' }],
        mistake: inner ? fmt(wrong) + ' = left out the 0 in the quotient.' : fmt(wrong) + ' = one ten too many: ' + fmt(wrong) + ' × ' + v.d + ' is more than ' + fmt(v.n) + '.'
      }, num(fmt(v.q)));
    }
  });

  // ---------------------------------------------------------------- 6.NS.B.3 decimals
  reg('g6_decimal', '6.NS.B.3', 'add, subtract and multiply decimals', {
    tiers: function () { return [{ op: '+' }, { op: '−' }, { op: '×' }]; },
    kindParam: null,
    pick: function (r, t) {
      for (var i = 0; i < 500; i++) {
        var a, b, ad, bd, res;
        if (t.op === '+') { a = ri(r, 1001, 9999); ad = 2; b = ri(r, 11, 999); bd = 1; if (a % 10 === 0 || b % 10 === 0) continue; res = a + b * 10; }
        else if (t.op === '−') { a = ri(r, 1001, 9999); ad = 2; b = ri(r, 11, 999); bd = 1; if (a % 10 === 0 || b % 10 === 0 || b * 10 >= a) continue; res = a - b * 10; }
        else { a = ri(r, 11, 99); ad = 1; b = ri(r, 11, 99); bd = 1; if (a % 10 === 0 || b % 10 === 0) continue; res = a * b; }
        return { a: a, ad: ad, b: b, bd: bd, res: res, dp: t.op === '×' ? 2 : 2, op: t.op };
      }
      throw new Error('g6_decimal');
    },
    build: function (v) {
      var A = dstr(v.a, v.ad), B = dstr(v.b, v.bd), ans = dstr(v.res, 2), x = A + ' ' + v.op + ' ' + B, wrong;
      var steps;
      if (v.op === '×') {
        wrong = dstr(v.res, 1);
        steps = [{ text: 'Multiply as if there were no points.', change: v.a + ' × ' + v.b + ' = ' + v.res, say: 'Leave out the points for now.' },
          { text: 'Count the decimal places: 1 + 1 = 2.', change: '2 places', say: 'There are 2 decimal places in the numbers.' },
          { text: 'Put the point 2 places from the right.', change: x + ' = ' + ans, say: 'The answer is ' + ans + '.' }];
      } else {
        wrong = dstr(v.op === '+' ? v.a + v.b : v.a - v.b, 2);
        steps = [{ text: 'Line up the decimal points.', change: A + ' ' + v.op + ' ' + B + '0', say: 'Write a 0 so both have 2 places.' },
          { text: (v.op === '+' ? 'Add' : 'Subtract') + ' from the right, place by place.', change: 'hundredths, tenths, ones, tens', say: 'Exchange where you need to.' },
          { text: 'Keep the point in line.', change: x + ' = ' + ans, say: 'The answer is ' + ans + '.' }];
      }
      if (Number(wrong) === Number(ans)) wrong = dstr(v.res, 3);
      return out({
        prompt: 'Find ' + x + '.', frame: x + ' = []', steps: steps,
        mistake: wrong + (v.op === '×' ? ' = put the point in the wrong place.' : ' = lined up the last digits, not the points.')
      }, num(ans));
    }
  });

  // ---------------------------------------------------------------- 6.NS.B.4 GCF and LCM
  reg('g6_gcf', '6.NS.B.4', 'greatest common factor and least common multiple', {
    tiers: function () { return [{ k: 'gcf', hi: 30 }, { k: 'gcf', hi: 100 }, { k: 'lcm', hi: 12 }]; },
    pick: function (r, t) {
      for (var i = 0; i < 500; i++) {
        var a = ri(r, 4, t.hi), b = ri(r, 4, t.hi);
        if (a >= b || (t.hi > 30 && t.k === 'gcf' && b <= 30)) continue;
        var g = gcd(a, b), l = a / g * b;
        if (t.k === 'gcf') {
          if (g < 2 || g === a) continue;
          var cf = []; for (var f = 2; f < g; f++) if (g % f === 0) cf.push(f);
          if (!cf.length) continue;
          return { k: 'gcf', a: a, b: b, ans: g, wrong: cf[cf.length - 1] };
        }
        if (g < 2 || l === b || l === a * b) continue;
        return { k: 'lcm', a: a, b: b, ans: l, wrong: a * b };
      }
      throw new Error('g6_gcf');
    },
    build: function (v) {
      if (v.k === 'gcf') return out({
        prompt: 'Find the greatest common factor of ' + v.a + ' and ' + v.b + '.', frame: 'GCF = []',
        steps: [{ text: 'List the factors of ' + v.a + '.', change: 'factors of ' + v.a, say: 'Find every factor pair.' },
          { text: 'List the factors of ' + v.b + '.', change: 'factors of ' + v.b, say: 'Find every factor pair.' },
          { text: 'The greatest factor in both lists.', change: 'GCF = ' + v.ans, say: 'The greatest common factor is ' + v.ans + '.' }],
        mistake: v.wrong + ' = a common factor, but not the greatest.'
      }, num(v.ans));
      return out({
        prompt: 'Find the least common multiple of ' + v.a + ' and ' + v.b + '.', frame: 'LCM = []',
        steps: [{ text: 'Count in ' + v.a + 's.', change: 'multiples of ' + v.a, say: 'Skip count.' },
          { text: 'Count in ' + v.b + 's.', change: 'multiples of ' + v.b, say: 'Skip count.' },
          { text: 'The first number in both lists.', change: 'LCM = ' + v.ans, say: 'The least common multiple is ' + v.ans + '.' }],
        mistake: v.wrong + ' = multiplied the numbers; that is a common multiple, not the least.'
      }, num(v.ans));
    }
  });

  // ---------------------------------------------------------------- 6.RP.A.3a equivalent ratios
  reg('g6_ratio', '6.RP.A.3a', 'equivalent ratios', {
    tiers: function () { return [{ k: 'up' }, { k: 'first' }, { k: 'unit' }]; },
    pick: function (r, t) {
      for (var i = 0; i < 500; i++) {
        var a = ri(r, 2, 9), b = ri(r, 2, 12);
        if (a === b || gcd(a, b) !== 1) continue;
        if (t.k === 'up') { var s = ri(r, 2, 9); return { a: a, b: b, c: a * s, d: b * s, blank: 'd' }; }
        if (t.k === 'first') { var s2 = ri(r, 3, 12); return { a: a, b: b, c: a * s2, d: b * s2, blank: 'c' }; }
        // through the unit ratio: 6 : 9 = 10 : [] (the scale is not a whole number)
        var p = ri(r, 2, 4), q = ri(r, 2, 6); if (p === q) continue;
        var A = a * p, B = b * p, C = a * q, D = b * q;
        if (C % A === 0 || A % C === 0) continue;
        return { a: A, b: B, c: C, d: D, blank: 'd' };
      }
      throw new Error('g6_ratio');
    },
    build: function (v) {
      var fr = v.a + ' : ' + v.b + ' = ' + (v.blank === 'c' ? '[] : ' + v.d : v.c + ' : []'), ans = v.blank === 'c' ? v.c : v.d;
      var add = v.blank === 'c' ? v.a + (v.d - v.b) : v.b + (v.c - v.a);
      if (add === ans || add <= 0) add = v.blank === 'c' ? v.d - v.b + v.a + 1 : v.b * (v.c - v.a + 1);
      var g = gcd(v.a, v.b), ua = v.a / g, ub = v.b / g;
      return out({
        prompt: 'Find the missing number in the equivalent ratios.', frame: fr,
        steps: [g === 1 ? { text: v.a + ' : ' + v.b + ' is already simple.', change: v.a + ' : ' + v.b, say: 'Start with this ratio.' } : { text: 'Simplify ' + v.a + ' : ' + v.b + '.', change: v.a + ' : ' + v.b + ' = ' + ua + ' : ' + ub, say: 'Find the simplest ratio.' },
          { text: 'Find the scale factor.', change: v.blank === 'c' ? v.d + ' ÷ ' + ub + ' = ' + v.d / ub : v.c + ' ÷ ' + ua + ' = ' + v.c / ua, say: 'How many times bigger?' },
          { text: 'Multiply the other number by it.', change: (v.blank === 'c' ? ua : ub) + ' × ' + (v.blank === 'c' ? v.d / ub : v.c / ua) + ' = ' + ans, say: 'The missing number is ' + ans + '.' }],
        mistake: add + ' = added the same number to both, not multiplied.'
      }, num(ans));
    }
  });

  // ---------------------------------------------------------------- 6.RP.A.3c percent
  reg('g6_percent', '6.RP.A.3c', 'percent of a number', {
    tiers: function () { return [{ k: 'easy' }, { k: 'any' }, { k: 'whole' }]; },
    pick: function (r, t) {
      for (var i = 0; i < 500; i++) {
        var p, w;
        if (t.k === 'easy') { p = pick(r, [10, 25, 50]); w = ri(r, 2, 40) * (p === 25 ? 4 : p === 50 ? 2 : 10); }
        else { p = pick(r, [5, 15, 20, 30, 35, 40, 45, 60, 70, 75, 80, 90]); w = ri(r, 2, 30) * 20; }
        var part = p * w / 100;
        if (part !== Math.round(part) || part === w - part || w > 900) continue;
        return { p: p, w: w, part: part, k: t.k };
      }
      throw new Error('g6_percent');
    },
    build: function (v) {
      if (v.k === 'whole') return out({
        prompt: v.p + '% of a number is ' + fmt(v.part) + '. What is the number?', frame: 'The number is []',
        steps: [{ text: 'Find 1% first.', change: fmt(v.part) + ' ÷ ' + v.p + ' = ' + (v.part / v.p), say: v.p + ' percent is ' + fmt(v.part) + '.' },
          { text: '100% is the whole number.', change: (v.part / v.p) + ' × 100 = ' + fmt(v.w), say: 'Multiply by 100.' },
          { text: 'Write the whole.', change: 'The number is ' + fmt(v.w), say: 'The number is ' + fmt(v.w) + '.' }],
        mistake: fmt(v.w - v.part) + ' = found the part that is left, not the whole.'
      }, num(fmt(v.w)));
      return out({
        prompt: 'Find ' + v.p + '% of ' + fmt(v.w) + '.', frame: v.p + '% of ' + fmt(v.w) + ' = []',
        steps: [{ text: 'Find 1% or 10% first.', change: '10% of ' + fmt(v.w) + ' = ' + fmt(v.w / 10), say: 'Divide by 10 for 10 percent.' },
          { text: 'Build ' + v.p + '% from it.', change: v.p + '% = ' + v.p + '/100 of ' + fmt(v.w), say: 'Percent means out of 100.' },
          { text: 'Write the answer.', change: v.p + '% of ' + fmt(v.w) + ' = ' + fmt(v.part), say: 'The answer is ' + fmt(v.part) + '.' }],
        mistake: fmt(v.w - v.part) + ' = found the part that is left, not ' + v.p + '%.'
      }, num(fmt(v.part)));
    }
  });

  // ---------------------------------------------------------------- 6.EE.A.1 exponents
  reg('g6_exponent', '6.EE.A.1', 'whole-number exponents', {
    tiers: function () { return [{ k: 'ten' }, { k: 'small' }, { k: 'big' }]; },
    pick: function (r, t) {
      for (var i = 0; i < 200; i++) {
        var b, e;
        if (t.k === 'ten') { b = 10; e = ri(r, 2, 6); }
        else if (t.k === 'small') { b = ri(r, 2, 9); e = b > 5 ? 2 : ri(r, 2, 3); }
        else { b = ri(r, 2, 4); e = b === 2 ? ri(r, 5, 7) : b === 3 ? ri(r, 4, 5) : 4; }
        if (b * e === Math.pow(b, e)) continue;
        return { b: b, e: e, v: Math.pow(b, e) };
      }
      throw new Error('g6_exponent');
    },
    build: function (v) {
      var x = v.b + SUP[v.e], rep = []; for (var i = 0; i < v.e; i++) rep.push(v.b);
      return out({
        prompt: 'Find ' + x + '.', frame: x + ' = []',
        steps: [{ text: 'The exponent says how many times to multiply.', change: x + ' = ' + rep.join(' × '), say: 'Multiply ' + v.e + ' ' + v.b + 's.' },
          { text: 'Multiply step by step.', change: rep.slice(1).map(function (z, i) { return fmt(Math.pow(v.b, i + 1)) + ' × ' + v.b + ' = ' + fmt(Math.pow(v.b, i + 2)); }).slice(-3).join(', '), say: 'Multiply by ' + v.b + ' each time.' },
          { text: 'Write the answer.', change: x + ' = ' + fmt(v.v), say: 'The answer is ' + fmt(v.v) + '.' }],
        mistake: fmt(v.b * v.e) + ' = multiplied ' + v.b + ' by ' + v.e + '.'
      }, num(fmt(v.v)));
    }
  });

  // ---------------------------------------------------------------- 6.EE.A.2c evaluate an expression
  reg('g6_expression', '6.EE.A.2c', 'evaluate an expression', {
    tiers: function () { return [{ k: 'ax+b' }, { k: 'a(x+b)' }, { k: 'x2+ax' }]; },
    pick: function (r, t) {
      for (var i = 0; i < 200; i++) {
        var a = ri(r, 2, 9), b = ri(r, 1, 12), x = ri(r, 2, 9), val, wrong;
        if (t.k === 'ax+b') { val = a * x + b; wrong = (a * 10 + x) + b; }
        else if (t.k === 'a(x+b)') { val = a * (x + b); wrong = a * x + b; }
        else { val = x * x + a * x; wrong = 2 * x + a * x; }
        if (val === wrong) continue;
        return { a: a, b: b, x: x, val: val, wrong: wrong, k: t.k };
      }
      throw new Error('g6_expression');
    },
    build: function (v) {
      var e = v.k === 'ax+b' ? v.a + 'x + ' + v.b : v.k === 'a(x+b)' ? v.a + '(x + ' + v.b + ')' : 'x² + ' + v.a + 'x';
      var sub = v.k === 'ax+b' ? v.a + ' × ' + v.x + ' + ' + v.b : v.k === 'a(x+b)' ? v.a + ' × (' + v.x + ' + ' + v.b + ')' : v.x + ' × ' + v.x + ' + ' + v.a + ' × ' + v.x;
      var why = v.k === 'ax+b' ? 'wrote ' + v.a + ' and ' + v.x + ' side by side, not ' + v.a + ' × ' + v.x
        : v.k === 'a(x+b)' ? 'multiplied only x by ' + v.a : 'doubled x instead of squaring it';
      return out({
        prompt: 'Find ' + e + ' when x = ' + v.x + '.', frame: e + ' = []',
        steps: [{ text: 'Put ' + v.x + ' in place of x.', change: sub, say: v.a + 'x means ' + v.a + ' times x.' },
          { text: 'Parentheses and powers first, then multiply, then add.', change: 'order of operations', say: 'Follow the order of operations.' },
          { text: 'Write the value.', change: e + ' = ' + v.val, say: 'The value is ' + v.val + '.' }],
        mistake: v.wrong + ' = ' + why + '.'
      }, num(v.val));
    }
  });

  // ---------------------------------------------------------------- 6.EE.B.7 one-step equations
  reg('g6_equation', '6.EE.B.7', 'solve one-step equations', {
    tiers: function () { return [{ k: 'add' }, { k: 'mul' }, { k: 'div' }]; },
    pick: function (r, t) {
      for (var i = 0; i < 200; i++) {
        var a = ri(r, 3, 12), x = ri(r, 4, 60);
        if (t.k === 'add') return { k: 'add', a: ri(r, 11, 89), x: x };
        if (t.k === 'mul') { if (x > 15) x = ri(r, 4, 15); return { k: 'mul', a: a, x: x }; }
        if (x % a !== 0) continue;
        return { k: 'div', a: a, x: x };
      }
      throw new Error('g6_equation');
    },
    build: function (v) {
      var eq, inv, wrong, why;
      if (v.k === 'add') { eq = 'x + ' + v.a + ' = ' + (v.x + v.a); inv = 'subtract ' + v.a + ' from both sides'; wrong = v.x + 2 * v.a; why = 'added ' + v.a + ' instead of subtracting'; }
      else if (v.k === 'mul') { eq = v.a + 'x = ' + v.a * v.x; inv = 'divide both sides by ' + v.a; wrong = v.a * v.x - v.a; why = 'took away ' + v.a + ', not divided'; }
      else { eq = 'x ÷ ' + v.a + ' = ' + v.x / v.a; inv = 'multiply both sides by ' + v.a; wrong = v.x / v.a + v.a; why = 'added ' + v.a + ', not multiplied'; }
      if (wrong === v.x) wrong = v.x + 1;
      return out({
        prompt: 'Solve ' + eq + '.', frame: 'x = []',
        steps: [{ text: 'Do the inverse to get x alone.', change: inv, say: 'Undo what was done to x.' },
          { text: 'Work it out.', change: 'x = ' + v.x, say: 'x is ' + v.x + '.' },
          { text: 'Check it in the equation.', change: eq.replace('x', '(' + v.x + ')').replace(/^(\d+)\(/, '$1 × (') + ' ✓ x = ' + v.x, say: 'It is true, so x = ' + v.x + '.' }],
        mistake: wrong + ' = ' + why + '.'
      }, num(v.x));
    }
  });

  // ---------------------------------------------------------------- 6.G.A.1 area of a triangle
  function triangle(b, h, kind) {
    var W = 360, H = 220, s = Math.min(300 / b, 170 / h), bw = b * s, hh = h * s, x0 = kind === 'right' ? 100 : 30, y0 = 190, apex = kind === 'right' ? x0 : kind === 'out' ? x0 + bw * 1.15 : x0 + bw * 0.4;
    var right = Math.max(x0 + bw, apex) + 30;
    var body = '<polygon points="' + x0 + ',' + y0 + ' ' + (x0 + bw).toFixed(1) + ',' + y0 + ' ' + apex.toFixed(1) + ',' + (y0 - hh).toFixed(1) + '" fill="#cfe5f7" stroke="#222" stroke-width="2.5"/>';
    if (kind !== 'right') body += '<line x1="' + apex.toFixed(1) + '" y1="' + (y0 - hh).toFixed(1) + '" x2="' + apex.toFixed(1) + '" y2="' + y0 + '" stroke="#c62828" stroke-width="2" stroke-dasharray="6 4"/>' +
      (kind === 'out' ? '<line x1="' + (x0 + bw).toFixed(1) + '" y1="' + y0 + '" x2="' + apex.toFixed(1) + '" y2="' + y0 + '" stroke="#555" stroke-width="1.5" stroke-dasharray="4 4"/>' : '');
    body += '<rect x="' + (apex - (kind === 'right' ? 0 : 0)).toFixed(1) + '" y="' + (y0 - 14) + '" width="14" height="14" fill="none" stroke="#222" stroke-width="1.5"/>';
    body += '<text x="' + (x0 + bw / 2).toFixed(1) + '" y="' + (y0 + 26) + '" text-anchor="middle" font-size="22" font-weight="700" font-family="Andika,sans-serif">' + b + ' cm</text>';
    // the height label never crosses a side: a right triangle has it on the left, the others beside the dashed line near the base
    body += '<text x="' + (kind === 'right' ? apex - 10 : apex + 8).toFixed(1) + '" y="' + (kind === 'right' ? y0 - hh / 2 + 8 : kind === 'in' ? y0 - Math.max(20, hh * 0.2) : y0 - hh / 2).toFixed(1) + '"' + (kind === 'right' ? ' text-anchor="end"' : '') + ' font-size="22" font-weight="700" fill="#c62828" font-family="Andika,sans-serif">' + h + ' cm</text>';
    return svgWrap(Math.max(W, right + 60), H + 26, body, 'triangle with base and height');
  }
  reg('g6_triangle', '6.G.A.1', 'area of a triangle', {
    tiers: function () { return [{ kind: 'right', hi: 12 }, { kind: 'in', hi: 20 }, { kind: 'out', hi: 30 }]; },
    pick: function (r, t) {
      for (var i = 0; i < 200; i++) {
        var b = ri(r, 3, t.hi), h = ri(r, 3, t.hi);
        if (t.kind === 'in' && (b < h || h < 0.3 * b)) continue; // wide enough for the height label inside
        if (t.kind === 'out' && b < 0.6 * h) continue; // not a thin line
        if ((b * h) % 2 || b === h) continue;
        return { b: b, h: h, kind: t.kind };
      }
      throw new Error('g6_triangle');
    },
    build: function (v) {
      var A = v.b * v.h / 2;
      return out({
        prompt: 'A triangle has base ' + v.b + ' cm and height ' + v.h + ' cm. Find its area.', frame: 'Area = [] square cm',
        picture: triangle(v.b, v.h, v.kind),
        steps: [{ text: 'A triangle is half of a rectangle.', change: 'area = base × height ÷ 2', say: 'Two of these triangles make a rectangle.' },
          { text: 'Multiply the base by the height.', change: v.b + ' × ' + v.h + ' = ' + v.b * v.h, say: 'That is the whole rectangle.' },
          { text: 'Halve it.', change: v.b * v.h + ' ÷ 2 = ' + A, say: 'The area is ' + A + ' square centimeters.' }],
        mistake: v.b * v.h + ' = multiplied base by height but did not halve.'
      }, num(fmt(A)));
    }
  });

  // ---------------------------------------------------------------- 6.SP.B.5c mean
  reg('g6_mean', '6.SP.B.5c', 'the mean of a data set', {
    tiers: function () { return [{ n: 3, hi: 20 }, { n: 4, hi: 50 }, { n: 5, hi: 99 }]; },
    pick: function (r, t) {
      for (var i = 0; i < 500; i++) {
        var xs = []; for (var j = 0; j < t.n; j++) xs.push(ri(r, 2, t.hi));
        var s = xs.reduce(function (a, b) { return a + b; }, 0);
        if (s % t.n || new Set(xs).size < t.n || xs.indexOf(s / t.n) >= 0) continue;
        return { xs: xs, s: s, m: s / t.n };
      }
      throw new Error('g6_mean');
    },
    build: function (v) {
      return out({
        prompt: 'Find the mean of ' + v.xs.join(', ') + '.', frame: 'mean = []',
        steps: [{ text: 'Add all the numbers.', change: v.xs.join(' + ') + ' = ' + v.s, say: 'Find the total.' },
          { text: 'Divide by how many numbers there are.', change: v.s + ' ÷ ' + v.xs.length + ' = ' + v.m, say: 'There are ' + v.xs.length + ' numbers.' },
          { text: 'The mean is the fair share.', change: 'mean = ' + v.m, say: 'The mean is ' + v.m + '.' }],
        mistake: v.s + ' = added the numbers but did not divide.'
      }, num(v.m));
    }
  });
})(typeof window !== 'undefined' ? window : this);
