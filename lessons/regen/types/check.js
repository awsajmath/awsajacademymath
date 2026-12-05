/* Regenerate engine, strand problem family: TRUE OR FALSE for a number sentence (lessons/regen/types/check.js).
 *
 * The lessons of the Addition and Subtraction, Multiplication and Division, and Fractions strands often ask
 * "Tiny says 548 + 30 = 848. Is Tiny right?" or "Circle True or False. 4.6 - 1.9 = 3.3". This family makes
 * that problem again: one number sentence, said by a checked Qatar name, answered from A True, B False
 * (params.ask 'yesno': "Is Noor right?" with A Yes, B No, when the lesson asks it that way).
 * True and false sentences are mixed about evenly by the seed. A false sentence is always a real common
 * mistake for its kind (no exchange carried, added to the wrong place, wrong number of zeros, added the
 * denominators ...), and the key names it with the right answer.
 *
 *   check_addsub    a + b = c, a - b = c      K to G4  (within 5 ... 5-digit with an exchange)
 *   check_multdiv   a x b = c, a / b = c      G2 to G5 (x2 and x5 facts ... division with a 0 in the answer)
 *   check_decimal   decimal sentences         G3 to G5 (tenths, mixed places, x and / by 10, 100, 1,000, decimal x decimal)
 *   check_fraction  fraction sentences        G4, G5   (same denominator, x a whole number, related denominators)
 *   checkall_*      the same, 3 sentences on one card, True or False for each one (choices.style 'rows')
 *
 * The solver (check_solve.js) works out True or False from the sentence alone and sorts its kind.
 */
(function (root) {
  'use strict';
  var Regen = (typeof module !== 'undefined' && module.exports) ? require('../regen.js') : root.Regen;
  var K = Regen.kit, ri = K.ri, fmt = K.fmt;
  var ITEMS = ['True', 'False'], YESNO = ['Yes', 'No'], MINUS = '−', TIMES = '×', DIV = '÷';

  // tiers a grade uses: each tier lists its grades; the default Same tier is in the middle of the grade's list
  function tiersOf(all, P) { return all.filter(function (t) { return t.g.indexOf(P.grade) >= 0; }); }
  function dflt(list, P, want) { for (var i = 0; i < list.length; i++) if (list[i].k === want[P.grade]) return i; return 1; }

  // digit by digit without the exchange (the "no carry" and "smaller from bigger" mistakes)
  function noCarry(a, b) { var s = 0, p = 1; while (a > 0 || b > 0) { s += ((a % 10 + b % 10) % 10) * p; a = Math.floor(a / 10); b = Math.floor(b / 10); p *= 10; } return s; }
  function smallFromBig(a, b) { var s = 0, p = 1; while (a > 0 || b > 0) { s += Math.abs(a % 10 - b % 10) * p; a = Math.floor(a / 10); b = Math.floor(b / 10); p *= 10; } return s; }
  function hasCarry(a, b) { while (a > 0 && b > 0) { if (a % 10 + b % 10 >= 10) return true; a = Math.floor(a / 10); b = Math.floor(b / 10); } return false; }
  function hasBorrow(a, b) { while (b > 0) { if (a % 10 < b % 10) return true; a = Math.floor(a / 10); b = Math.floor(b / 10); } return false; }
  function oneDigit(n) { return String(n).replace(/0/g, '').length === 1; }

  // the common end: a name says the sentence; True or False; the key names the mistake.
  // params.ask 'yesno' (Tim, 5 Dec: follow the lesson's own words): a lesson that asks "Is Tiny right?" regenerates as
  // "Noor says: ... Is Noor right?" with A Yes, B No; otherwise "True or False?" with A True, B False.
  function finish(P, v, sentence, rightText, truth, workText, mistake, meta) {
    var r = K.mulberry(v.ctx || 1), right = truth ? 0 : 1, why = ['', ''], yn = !!(P && P.ask === 'yesno');
    var name = K.storyName(r), items = yn ? YESNO : ITEMS, it = items[right], no = items[1];
    why[1 - right] = truth ? 'Checking too fast: ' + rightText + ' is right.' : mistake;
    return {
      prompt: yn ? 'Is ' + name + ' right?' : 'True or False?', frame: sentence, story: name + ' says:', picture: '',
      ans: [it], choices: { items: items.slice(), right: right, why: why },
      steps: [
        { text: workText, change: rightText, say: 'Work it out first. Then compare.' },
        { text: 'Compare with the number in the sentence.', change: truth ? 'the same number' : 'a different number', say: truth ? 'The numbers match.' : 'The numbers do not match.' },
        { text: yn ? (truth ? 'So ' + name + ' is right.' : name + ' is not right.') : (truth ? 'So the sentence is true.' : 'So the sentence is false.'), change: it, say: 'Circle ' + it + '.' }],
      mistake: truth ? 'Choosing ' + no + ' without working it out: ' + rightText + '.' : mistake + ' ' + rightText + '.',
      meta: meta
    };
  }

  // ======================================================================== check_addsub
  var AS = [
    { k: 'w5', g: ['K'] }, { k: 'w10', g: ['K', 'G1'] }, { k: 'w20', g: ['K', 'G1', 'G2'] }, { k: '2d', g: ['G1', 'G2'] },
    { k: 'place', g: ['G2', 'G3'] }, { k: '2dx', g: ['G2', 'G3'] }, { k: '3dx', g: ['G3', 'G4'] }, { k: '4dx', g: ['G3', 'G4'] }, { k: '5dx', g: ['G4'] }];
  Regen.register('check_addsub', {
    label: 'True or False: an addition or subtraction sentence', grades: ['K', 'G1', 'G2', 'G3', 'G4'], defaults: {},
    tiers: function (P) { return tiersOf(AS, P); },
    defaultTier: function (P, list) { return dflt(list, P, { K: 'w10', G1: 'w20', G2: 'place', G3: '3dx', G4: '4dx' }); },
    pick: function (r, t) {
      var truth = r() < 0.5, add = r() < 0.5;
      for (var tries = 0; tries < 2000; tries++) {
        var a, b, D;
        if (t.k === 'w5' || t.k === 'w10' || t.k === 'w20') {
          var top = t.k === 'w5' ? 5 : t.k === 'w10' ? 10 : 20, lo = t.k === 'w5' ? 1 : t.k === 'w10' ? 6 : 11;
          var big = ri(r, lo, top); b = ri(r, 1, Math.min(9, big - 1));
          if (add) { a = big - b; if (a < 1) continue; } else a = big;
          if (Math.max(a, b) > top || (add ? a + b : a) < lo) continue;
          if (t.k === 'w20' && add && (a % 10) + b < 10) continue;          // within 20: across 10
          if (t.k === 'w20' && !add && a % 10 >= b) continue;
        } else if (t.k === '2d') {
          a = ri(r, 21, 99); b = ri(r, 11, 89);
          if (add ? (hasCarry(a, b) || a + b > 99) : (b >= a || hasBorrow(a, b))) continue;
        } else if (t.k === 'place') {
          a = ri(r, 101, 899); var pl = [1, 10, 100][ri(r, 0, 2)]; b = ri(r, 1, 9) * pl;
          if (add ? hasCarry(a, b) || a + b > 999 : b >= a || hasBorrow(a, b)) continue; // the place changes on its own
          if (!oneDigit(b) || a % 10 === 0) continue;
        } else {
          D = t.k === '2dx' ? 2 : t.k === '3dx' ? 3 : t.k === '4dx' ? 4 : 5;
          a = ri(r, Math.pow(10, D - 1), Math.pow(10, D) - 1); b = ri(r, Math.pow(10, D - (D > 3 ? 2 : 1)), Math.pow(10, D) - 1);
          if (oneDigit(b) || b >= a && !add) continue;
          if (add ? !hasCarry(a, b) : !hasBorrow(a, b)) continue;
          if (String(Math.max(a, b)).length !== D || Math.max(a, b) <= 20) continue;
        }
        var c = add ? a + b : a - b, wrong, why;
        if (t.k === 'w5' || t.k === 'w10' || t.k === 'w20') { wrong = c + (r() < 0.5 ? 1 : -1); why = fmt(wrong) + ' = counted the start number as a hop.'; }
        else if (t.k === '2d') { wrong = c + (r() < 0.5 ? 10 : -10); why = fmt(wrong) + ' = counted the tens wrong.'; }
        else if (t.k === 'place') {
          var up = b < 100 ? b * 10 : b / 10; wrong = add ? a + up : a - up;
          why = fmt(wrong) + ' = changed the ' + (up >= 100 ? 'hundreds' : up >= 10 ? 'tens' : 'ones') + ', not the ' + (b >= 100 ? 'hundreds' : b >= 10 ? 'tens' : 'ones') + '.';
        } else if (add) { wrong = noCarry(a, b); why = fmt(wrong) + ' = did not carry the exchange.'; }
        else { wrong = smallFromBig(a, b); why = fmt(wrong) + ' = took the smaller digit from the bigger one.'; }
        if (wrong === c || wrong < 0) continue;
        return { a: a, b: b, op: add ? '+' : MINUS, shown: truth ? c : wrong, wrong: wrong, why: why, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('check_addsub: no sentence');
    },
    build: function (v, P) {
      var c = v.op === '+' ? v.a + v.b : v.a - v.b, e = fmt(v.a) + ' ' + v.op + ' ' + fmt(v.b);
      return finish(P, v, e + ' = ' + fmt(v.shown) + '.', e + ' = ' + fmt(c), v.shown === c, 'Work out ' + e + '.', v.why, { a: v.a, b: v.b, op: v.op, max: Math.max(v.a, v.b, c) });
    },
    demo: [{ label: 'G2, 548 + 30 = 848', params: { grade: 'G2', tier: 1 }, values: { a: 548, b: 30, op: '+', shown: 848, wrong: 848, why: '848 = changed the hundreds, not the tens.', ctx: 5 },
      src: 'Grade 2 · Add and subtract 1s, 10s and 100s · "Tiny says 548 + 30 = 848. Circle True or False." (exact)' }]
  });

  // ======================================================================== check_multdiv
  var MD = [
    { k: 'f25', g: ['G2', 'G3'] }, { k: 'fact', g: ['G2', 'G3', 'G4'] }, { k: 'div', g: ['G2', 'G3', 'G4', 'G5'] }, { k: 'x10', g: ['G3', 'G4', 'G5'] },
    { k: 'd10', g: ['G4', 'G5'] }, { k: 'm2', g: ['G3', 'G4', 'G5'] }, { k: 'd0', g: ['G4', 'G5'] }];
  Regen.register('check_multdiv', {
    label: 'True or False: a multiplication or division sentence', grades: ['G2', 'G3', 'G4', 'G5'], defaults: {},
    tiers: function (P) { return tiersOf(MD, P); },
    defaultTier: function (P, list) { return dflt(list, P, { G2: 'fact', G3: 'div', G4: 'd10', G5: 'm2' }); },
    pick: function (r, t) {
      var truth = r() < 0.5;
      for (var tries = 0; tries < 2000; tries++) {
        var a, b, op = TIMES, c, wrong, why;
        if (t.k === 'f25' || t.k === 'fact') {
          a = t.k === 'f25' ? (r() < 0.5 ? 2 : 5) : ri(r, 3, 12); b = ri(r, t.k === 'f25' ? 2 : 3, 12);
          if (t.k === 'f25' && b === 10) continue;
          if (t.k === 'fact' && ([2, 5, 10].indexOf(a) >= 0 || [2, 5, 10].indexOf(b) >= 0)) continue;
          if (r() < 0.5) { var s = a; a = b; b = s; }
          c = a * b; var nb = b + (r() < 0.5 ? 1 : -1); wrong = a * nb; why = fmt(wrong) + ' = used the next fact, ' + a + ' ' + TIMES + ' ' + nb + '.';
        } else if (t.k === 'div') {
          b = ri(r, 3, 12); c = ri(r, 3, 12); a = b * c; op = DIV;
          if (b === 10 || a > 144) continue;
          wrong = c + (r() < 0.5 ? 1 : -1); why = fmt(wrong) + ' = counted one group too ' + (wrong > c ? 'many' : 'few') + '.';
        } else if (t.k === 'x10') {
          var e = ri(r, 1, 3); b = Math.pow(10, e); a = ri(r, 11, 999); if (a % 10 === 0) continue;
          c = a * b; wrong = a * b / 10; why = fmt(wrong) + ' = wrote one zero too few.';
        } else if (t.k === 'd10') {
          var e2 = ri(r, 1, 3); b = Math.pow(10, e2); c = ri(r, 2, 99) * (r() < 0.5 ? 10 : 1); a = c * b; op = DIV;
          if (a > 100000) continue;
          wrong = c * 10; why = fmt(wrong) + ' = took off one zero too few.';
        } else if (t.k === 'm2') {
          a = ri(r, 13, 999); b = ri(r, 3, 9); if (a % 10 === 0) continue;
          c = a * b; var nc = 0, p = 1, x = a; while (x > 0) { nc += ((x % 10) * b % 10) * p; x = Math.floor(x / 10); p *= 10; }
          wrong = nc; why = fmt(wrong) + ' = forgot to add the exchanged numbers.';
        } else {
          b = ri(r, 2, 9); c = ri(r, 101, 2999); op = DIV;
          var cs = String(c); if (!/[1-9]0+[1-9]/.test(cs)) continue;           // a 0 inside the answer
          a = b * c; if (a > 99999) continue;
          wrong = Number(cs.replace(/0/g, '')); why = fmt(wrong) + ' = left out the 0 in the answer.';
        }
        if (wrong === c || wrong <= 0) continue;
        return { a: a, b: b, op: op, shown: truth ? c : wrong, wrong: wrong, why: why, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('check_multdiv: no sentence');
    },
    build: function (v, P) {
      var c = v.op === TIMES ? v.a * v.b : v.a / v.b, e = fmt(v.a) + ' ' + v.op + ' ' + fmt(v.b);
      return finish(P, v, e + ' = ' + fmt(v.shown) + '.', e + ' = ' + fmt(c), v.shown === c, 'Work out ' + e + '.', v.why, { a: v.a, b: v.b, op: v.op, max: Math.max(v.a, c) });
    },
    demo: [{ label: 'G4, 38 × 1,000 = 3,800', params: { grade: 'G4', tier: 2 }, values: { a: 38, b: 1000, op: '×', shown: 3800, wrong: 3800, why: '3,800 = wrote one zero too few.', ctx: 4 },
      src: 'Grade 4 · Multiply by 10, 100 and 1,000 · "Tiny says 38 × 1,000 = 3,800. Is Tiny right?" (exact)' }]
  });

  // ======================================================================== check_decimal
  // decimals as (units, dp): 46 with dp 1 = 4.6
  function dec(u, dp) { var s = String(Math.abs(u)); while (s.length <= dp) s = '0' + s; var o = dp ? s.slice(0, s.length - dp) + '.' + s.slice(s.length - dp) : s; o = dp ? o.replace(/0+$/, '').replace(/\.$/, '') : o; var q = o.split('.'); q[0] = fmt(Number(q[0])); return (u < 0 ? '-' : '') + q.join('.'); }
  var DC = [
    { k: 'tadd', g: ['G3', 'G4'] }, { k: 'tsub', g: ['G3', 'G4', 'G5'] }, { k: 'mixdp', g: ['G4', 'G5'] }, { k: 'shift', g: ['G3', 'G4', 'G5'] }, { k: 'dmul', g: ['G5'] }];
  Regen.register('check_decimal', {
    label: 'True or False: a decimal sentence', grades: ['G3', 'G4', 'G5'], defaults: {},
    tiers: function (P) { return tiersOf(DC, P); },
    defaultTier: function (P, list) { return dflt(list, P, { G3: 'tsub', G4: 'mixdp', G5: 'mixdp' }); },
    pick: function (r, t) {
      var truth = r() < 0.5;
      for (var tries = 0; tries < 2000; tries++) {
        var A, B, op, C, W, why;
        if (t.k === 'tadd') {           // tenths: 10 tenths make 1 (0.6 + 0.4 = 1; 2.7 + 0.5 = 3.2)
          var a = ri(r, 1, 49), b = ri(r, 1, 9); if (a % 10 + b < 10 || a % 10 === 0) continue;
          A = dec(a, 1); B = dec(b, 1); op = '+'; C = dec(a + b, 1);
          W = Math.floor(a / 10) + '.' + (a % 10 + b); why = W + ' = wrote ' + (a % 10 + b) + ' tenths without the exchange.';
        } else if (t.k === 'tsub') {    // 4.6 - 1.9 = 2.7 (the smaller digit from the bigger: 3.3)
          var a2 = ri(r, 21, 99), b2 = ri(r, 11, a2 - 1); if (a2 % 10 >= b2 % 10 || a2 % 10 === 0) continue;
          A = dec(a2, 1); B = dec(b2, 1); op = MINUS; C = dec(a2 - b2, 1);
          W = dec(smallFromBig(a2, b2), 1); why = W + ' = took the smaller digit from the bigger one.';
        } else if (t.k === 'mixdp') {   // 0.15 + 0.4 = 0.55 (lined up on the right: 0.19)
          var a3 = ri(r, 11, 99), b3 = ri(r, 1, 9); if (a3 % 10 === 0) continue;
          if (r() < 0.3) a3 += 100 * ri(r, 1, 9);
          if ((a3 % 10) + b3 >= 10) continue;                                  // the right-aligned mistake stays in hundredths
          A = dec(a3, 2); B = dec(b3, 1); op = '+'; C = dec(a3 + b3 * 10, 2);
          W = dec(a3 + b3, 2); why = W + ' = lined up the last digits, not the decimal points.';
        } else if (t.k === 'shift') {   // 4 / 10 = 0.4, 3.4 x 100 = 340 (the wrong way: 40, 0.034)
          var mul = r() < 0.5, e = ri(r, 1, 3), f = Math.pow(10, e), u = ri(r, 1, 99), dp = ri(r, 0, 1);
          if (u % 10 === 0) continue;
          A = dec(u, dp); B = fmt(f); op = mul ? TIMES : DIV;
          C = mul ? dec(u * f, dp) : dec(u, dp + e); W = mul ? dec(u, dp + e) : dec(u * f, dp);
          why = W + ' = moved the digits the wrong way.';
        } else {                        // 0.3 x 0.3 = 0.09 (too few places: 0.9)
          var x = ri(r, 1, 9), y = ri(r, 2, 9); if (x * y >= 10 && r() < 0.5) continue;
          A = dec(x, 1); B = dec(y, 1); op = TIMES; C = dec(x * y, 2); W = dec(x * y, 1);
          why = W + ' = counted one decimal place, not two.';
        }
        if (W === C) continue;
        return { A: A, B: B, op: op, C: C, shown: truth ? C : W, why: why, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('check_decimal: no sentence');
    },
    build: function (v, P) {
      var e = v.A + ' ' + v.op + ' ' + v.B;
      return finish(P, v, e + ' = ' + v.shown + '.', e + ' = ' + v.C, v.shown === v.C, 'Work out ' + e + '.', v.why, { op: v.op });
    },
    demo: [{ label: 'G4, 4.6 − 1.9 = 3.3', params: { grade: 'G4', tier: 1 }, values: { A: '4.6', B: '1.9', op: '−', C: '2.7', shown: '3.3', why: '3.3 = took the smaller digit from the bigger one.', ctx: 2 },
      src: 'Grade 4 · Subtract decimals · "Circle True or False. 4.6 − 1.9 = 3.3" (exact)' }]
  });

  // ======================================================================== check_fraction
  function gcd(a, b) { while (b) { var t = a % b; a = b; b = t; } return a; }
  var FR = [{ k: 'same', g: ['G4', 'G5'] }, { k: 'times', g: ['G4', 'G5'] }, { k: 'rel', g: ['G4', 'G5'] }, { k: 'relsub', g: ['G5'] }];
  Regen.register('check_fraction', {
    label: 'True or False: a fraction sentence', grades: ['G4', 'G5'], defaults: {},
    tiers: function (P) { return tiersOf(FR, P); },
    defaultTier: function (P, list) { return dflt(list, P, { G4: 'times', G5: 'rel' }); },
    pick: function (r, t) {
      var truth = r() < 0.5;
      for (var tries = 0; tries < 2000; tries++) {
        var e, C, W, why, d = ri(r, 3, 12);
        if (t.k === 'same') {          // 2/7 + 3/7 = 5/7 (added the denominators: 5/14)
          var a = ri(r, 1, d - 1), b = ri(r, 1, d - 1);
          e = a + '/' + d + ' + ' + b + '/' + d; C = (a + b) + '/' + d; W = (a + b) + '/' + (2 * d); why = W + ' = added the denominators too.';
        } else if (t.k === 'times') {  // 3/5 x 2 = 6/5 (multiplied the denominator too: 6/10)
          var n = ri(r, 1, d - 1), k = ri(r, 2, 6);
          e = n + '/' + d + ' ' + TIMES + ' ' + k; C = (n * k) + '/' + d; W = (n * k) + '/' + (d * k); why = W + ' = multiplied the denominator too.';
        } else {                       // 1/2 + 1/4 = 3/4 (added the tops and the bottoms: 2/6); 5/6 - 1/2 = 2/6 (4/4)
          var m = ri(r, 2, 4), d1 = ri(r, 2, 6), d2 = d1 * m, sub = t.k === 'relsub';
          if (d2 > 24) continue;
          var a1 = ri(r, 1, d1 - 1), a2 = ri(r, 1, d2 - 1);
          if (sub) {
            if (a1 * m + 1 > d2 - 1) continue;
            a2 = ri(r, a1 * m + 1, d2 - 1); if (a2 >= d2 || a2 - a1 <= 0) continue;
            e = a2 + '/' + d2 + ' ' + MINUS + ' ' + a1 + '/' + d1; C = (a2 - a1 * m) + '/' + d2; W = (a2 - a1) + '/' + (d2 - d1);
            why = W + ' = took away the tops and the bottoms.';
          } else { e = a1 + '/' + d1 + ' + ' + a2 + '/' + d2; C = (a1 * m + a2) + '/' + d2; W = (a1 + a2) + '/' + (d1 + d2); why = W + ' = added the tops and the bottoms.'; }
        }
        var cv = C.split('/'), wv = W.split('/');
        if (+cv[0] * +wv[1] === +wv[0] * +cv[1]) continue;                     // the mistake is never worth the same
        return { e: e, C: C, shown: truth ? C : W, why: why, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('check_fraction: no sentence');
    },
    build: function (v, P) {
      return finish(P, v, v.e + ' = ' + v.shown + '.', v.e + ' = ' + v.C, v.shown === v.C, 'Work out ' + v.e + '.', v.why, {});
    },
    demo: [{ label: 'G4, 1/2 + 1/4 = 2/6', params: { grade: 'G4', tier: 2 }, values: { e: '1/2 + 1/4', C: '3/4', shown: '2/6', why: '2/6 = added the tops and the bottoms.', ctx: 1 },
      src: 'Grade 4 · Add fractions · "Tiny says 1/2 + 1/4 = 2/6. Is Tiny right?" (exact)' }]
  });

  // ======================================================================== checkall_* (several sentences on one card)
  // "Circle True or False for each one." (about 40 lesson problems): 3 sentences of one kind on one card, each with its
  // own True and False to circle (choices.style 'rows'); at least one is true and at least one is false; the key gives
  // each line's answer and names the mistake in every false one.
  ['check_addsub', 'check_multdiv', 'check_decimal', 'check_fraction'].forEach(function (base) {
    var B = Regen.TYPES[base], N = 3;
    Regen.register(base.replace('check_', 'checkall_'), {
      label: B.label.replace(/^True or False: an? /, 'True or False for each one: 3 ').replace(/ sentence$/, ' sentences'),
      grades: B.grades, defaults: B.defaults, tiers: B.tiers, defaultTier: B.defaultTier,
      pick: function (r, t, P) {
        for (var tries = 0; tries < 200; tries++) {
          var vs = [], seen = {}, trues = 0;
          for (var k = 0; k < 40 && vs.length < N; k++) {
            var v = B.pick(K.mulberry(Math.floor(r() * 1e9) + 1), t, P), c = B.build(v, { grade: P.grade });
            if (seen[c.frame]) continue;
            seen[c.frame] = 1; vs.push(v); if (c.choices.right === 0) trues++;
          }
          if (vs.length === N && trues >= 1 && trues < N) return { items: vs };
        }
        throw new Error(base + ': no 3 different sentences');
      },
      build: function (v, P) {
        var cores = v.items.map(function (x) { return B.build(x, { grade: P.grade }); });
        var rows = cores.map(function (c) { return { text: c.frame, right: c.choices.right, why: c.choices.why[1 - c.choices.right] }; });
        var right = cores.map(function (c) { return c.steps[0].change; });
        var ans = rows.map(function (x) { return ITEMS[x.right]; });
        var steps = cores.map(function (c, i) {
          return { text: 'Work out line ' + (i + 1) + '. Compare.', change: right[i] + ': ' + ans[i], say: rows[i].right ? 'The numbers do not match.' : 'The numbers match.' };
        });
        steps.push({ text: 'Circle True or False on each line.', change: ans.map(function (a, i) { return (i + 1) + ' ' + a; }).join(', '), say: 'Check each line on its own.' });
        var mistake = rows.map(function (x, i) {
          return (i + 1) + ': ' + (x.right ? 'False. ' + x.why + ' ' + right[i] + '.' : 'True, ' + right[i] + '.');
        }).join(' ');
        return {
          prompt: 'Circle True or False for each one.', frame: rows.map(function (x) { return x.text; }).join('\n'), picture: '',
          ans: [ans[0]], choices: { style: 'rows', items: ITEMS.slice(), rows: rows }, steps: steps, mistake: mistake,
          meta: { lines: N, max: Math.max.apply(null, cores.map(function (c) { return (c.meta && c.meta.max) || 0; })) }
        };
      }
    });
  });
})(typeof window !== 'undefined' ? window : this);
