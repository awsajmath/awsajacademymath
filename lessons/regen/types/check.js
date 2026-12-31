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
    { k: 'tens', g: ['G1', 'G2'] }, { k: 'place', g: ['G2', 'G3'] }, { k: '2dx', g: ['G1', 'G2', 'G3'] }, { k: '3d', g: ['G2', 'G3'] }, { k: '3dx', g: ['G2', 'G3', 'G4'] }, { k: '4dx', g: ['G3', 'G4'] }, { k: '5dx', g: ['G4'] }];
  Regen.register('check_addsub', {
    label: 'True or False: an addition or subtraction sentence', grades: ['K', 'G1', 'G2', 'G3', 'G4'], defaults: {},
    tiers: function (P) { return tiersOf(AS, P); },
    defaultTier: function (P, list) { return dflt(list, P, { K: 'w10', G1: 'w20', G2: 'place', G3: '3dx', G4: '4dx' }); },
    pick: function (r, t, P) {
      // params.op (Tim, 5 Dec): a card follows the lesson's one operation (a subtraction lesson gets only subtraction)
      var truth = r() < 0.5, add = r() < 0.5;
      if (P && (P.op === '+' || P.op === MINUS)) add = P.op === '+';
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
          if (a % 10 === 0 && b % 10 === 0) continue;                         // tens only is the next tier
        } else if (t.k === 'tens') {      // 20 + 70 = 90, 60 - 20 = 40 (bonds and related facts with tens)
          a = 10 * ri(r, 1, 9); b = 10 * ri(r, 1, 9);
          if (add ? a + b > 100 || a + b <= 20 : b >= a || a <= 20) continue;
        } else if (t.k === 'place') {
          a = ri(r, 101, 899); var pl = [1, 10, 100][ri(r, 0, 2)]; b = ri(r, 1, 9) * pl;
          if (add ? hasCarry(a, b) || a + b > 999 : b >= a || hasBorrow(a, b)) continue; // the place changes on its own
          if (!oneDigit(b) || a % 10 === 0) continue;
        } else if (t.k === '3d') {          // 476 − 52: a 3-digit number, no exchange
          a = ri(r, 121, 989); b = ri(r, 12, 689);
          if (oneDigit(b) || a % 10 === 0 || (add ? hasCarry(a, b) || a + b > 999 : b >= a - 9 || hasBorrow(a, b))) continue;
        } else {
          D = t.k === '2dx' ? 2 : t.k === '3dx' ? 3 : t.k === '4dx' ? 4 : 5;
          a = ri(r, Math.pow(10, D - 1), Math.pow(10, D) - 1); b = ri(r, Math.pow(10, D - (D > 3 ? 2 : 1)), Math.pow(10, D) - 1);
          if (oneDigit(b) || b >= a && !add) continue;
          if (add ? !hasCarry(a, b) : !hasBorrow(a, b)) continue;
          if (add && (P.grade === 'G1' && a + b > 100 || (P.grade === 'G2' || P.grade === 'G3') && D < 4 && a + b > 999)) continue; // inside the grade's numbers
          if (String(Math.max(a, b)).length !== D || Math.max(a, b) <= 20) continue;
        }
        var c = add ? a + b : a - b, wrong, why;
        if (t.k === 'w5' || t.k === 'w10' || t.k === 'w20') { wrong = c + (r() < 0.5 ? 1 : -1); why = fmt(wrong) + (add === wrong < c ? ' = counted the start number as a jump.' : ' = counted one jump too many.'); }
        else if (t.k === 'tens') {
          if (r() < 0.5) { wrong = c / 10; why = fmt(wrong) + ' = left off the 0 of the tens.'; } else { wrong = c + (r() < 0.5 ? 10 : -10); why = fmt(wrong) + ' = counted the tens wrong.'; }
        } else if (t.k === '2d' || t.k === '3d') { wrong = c + (r() < 0.5 ? 10 : -10); why = fmt(wrong) + ' = counted the tens wrong.'; }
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
      src: 'Grade 2 · Add and subtract 1s, 10s and 100s · "Dawood says 548 + 30 = 848. Circle True or False." (exact)' }]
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
          c = a * b; var nc = 0, p = 1, x = a; while (x > 0) { nc += (x < 10 ? x * b : (x % 10) * b % 10) * p; x = Math.floor(x / 10); p *= 10; }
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
      src: 'Grade 4 · Multiply by 10, 100 and 1,000 · "Tariq says 38 × 1,000 = 3,800. Is Tariq right?" (exact)' }]
  });

  // ======================================================================== check_decimal
  // decimals as (units, dp): 46 with dp 1 = 4.6
  function dec(u, dp) { var s = String(Math.abs(u)); while (s.length <= dp) s = '0' + s; var o = dp ? s.slice(0, s.length - dp) + '.' + s.slice(s.length - dp) : s; o = dp ? o.replace(/0+$/, '').replace(/\.$/, '') : o; var q = o.split('.'); q[0] = fmt(Number(q[0])); return (u < 0 ? '-' : '') + q.join('.'); }
  var DC = [
    { k: 'tadd', g: ['G3', 'G4'] }, { k: 'tsub', g: ['G3', 'G4', 'G5'] }, { k: 'mixdp', g: ['G4', 'G5'] }, { k: 'shift', g: ['G3', 'G4', 'G5'] }, { k: 'dint', g: ['G5'] }, { k: 'dmul', g: ['G5'] }];
  Regen.register('check_decimal', {
    label: 'True or False: a decimal sentence', grades: ['G3', 'G4', 'G5'], defaults: {},
    // a lesson whose sentences all x or all / (params.op): only the tiers with that operation, and x or / by 10, 100 and
    // 1,000 in three steps, so Easier, Same and Harder keep the lesson's operation (Tim, 5 Dec)
    tiers: function (P) {
      var L = tiersOf(DC, P);
      // a lesson whose claim is a + or a − keeps that sign too (11.84 − 5.3 never becomes 3.6 × 2; 22 Dec audit)
      if (P.op === '+' || P.op === MINUS) { var S = L.filter(function (t) { return t.k === 'mixdp' || t.k === (P.op === '+' ? 'tadd' : 'tsub'); }); return S.length ? S : L; }
      if (P.op !== TIMES && P.op !== DIV) return L;
      return [{ k: 'shift', e: 1 }, { k: 'shift', e: 2 }, { k: 'shift', e: 3 }].concat(L.filter(function (t) { return t.k === 'dint' || t.k === 'dmul' && P.op === TIMES; }));
    },
    defaultTier: function (P, list) { return P.op === TIMES || P.op === DIV ? 1 : dflt(list, P, { G3: 'tsub', G4: 'mixdp', G5: 'mixdp' }); },
    pick: function (r, t, P) {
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
          if (P && P.op === MINUS) {                                           // 0.65 - 0.2 = 0.45 (lined up on the right: 0.63)
            if (a3 % 10 < b3 || a3 < b3 * 10 + 1) continue;
            A = dec(a3, 2); B = dec(b3, 1); op = MINUS; C = dec(a3 - b3 * 10, 2);
            W = dec(a3 - b3, 2); why = W + ' = lined up the last digits, not the decimal points.';
          } else {
            if ((a3 % 10) + b3 >= 10) continue;                                // the right-aligned mistake stays in hundredths
            A = dec(a3, 2); B = dec(b3, 1); op = '+'; C = dec(a3 + b3 * 10, 2);
            W = dec(a3 + b3, 2); why = W + ' = lined up the last digits, not the decimal points.';
          }
        } else if (t.k === 'shift') {   // 4 / 10 = 0.4, 3.4 x 100 = 340 (the wrong way: 40, 0.034)
          var mul = P && (P.op === TIMES || P.op === DIV) ? P.op === TIMES : r() < 0.5, e = t.e || ri(r, 1, 3), f = Math.pow(10, e), u = ri(r, 1, 99), dp = ri(r, 0, 1);
          if (u % 10 === 0) continue;
          A = dec(u, dp); B = fmt(f); op = mul ? TIMES : DIV;
          C = mul ? dec(u * f, dp) : dec(u, dp + e); W = mul ? dec(u, dp + e) : dec(u * f, dp);
          why = W + ' = moved the digits the wrong way.';
        } else if (t.k === 'dint') {    // 0.08 x 3 = 0.24, 5.4 / 6 = 0.9 (the point in the wrong place: 2.4, 9)
          var k4 = ri(r, 2, 9), q4 = ri(r, 2, 99), dp4 = ri(r, 1, 2), mul4 = P && (P.op === TIMES || P.op === DIV) ? P.op === TIMES : r() < 0.5;
          if (q4 % 10 === 0) continue;
          var prod = q4 * k4;
          if (mul4) { A = dec(q4, dp4); B = String(k4); op = TIMES; C = dec(prod, dp4); W = dec(prod, dp4 - 1); }
          else { A = dec(prod, dp4); B = String(k4); op = DIV; C = dec(q4, dp4); W = dec(q4, dp4 - 1); }
          if (prod % 10 === 0 && mul4) continue;
          why = W + ' = put the decimal point in the wrong place.';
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
  var FR = [{ k: 'same', g: ['G4', 'G5'] }, { k: 'times', g: ['G4', 'G5'] }, { k: 'rel', g: ['G4', 'G5'] }, { k: 'relsub', g: ['G5'] },
    { k: 'mixtimes', g: ['G4', 'G5'] }, { k: 'divint', g: ['G5'] }, { k: 'samesub', g: ['G4', 'G5'] }];
  function mixed(n, d) { var w = Math.floor(n / d), f = n % d; return w ? (f ? w + ' ' + f + '/' + d : String(w)) : f + '/' + d; }
  Regen.register('check_fraction', {
    label: 'True or False: a fraction sentence', ownOrder: 'all', grades: ['G4', 'G5'], defaults: {},
    tiers: function (P) { return tiersOf(FR, P); },
    defaultTier: function (P, list) { return dflt(list, P, { G4: 'times', G5: 'rel' }); },
    pick: function (r, t) {
      var truth = r() < 0.5;
      for (var tries = 0; tries < 2000; tries++) {
        var e, C, W, why, d = ri(r, 3, 12);
        if (t.k === 'same') {          // 2/7 + 3/7 = 5/7 (added the denominators: 5/14)
          var a = ri(r, 1, d - 1), b = ri(r, 1, d - 1);
          e = a + '/' + d + ' + ' + b + '/' + d; C = (a + b) + '/' + d; W = (a + b) + '/' + (2 * d); why = W + ' = added the denominators too.';
        } else if (t.k === 'samesub') { // 7/9 - 2/9 = 5/9 (took away the denominators too: 5/0 is no fraction, so the wrong one adds them: 5/18, or adds: 9/9)
          var s1 = ri(r, 2, d - 1), s2 = ri(r, 1, s1 - 1);
          e = s1 + '/' + d + ' ' + MINUS + ' ' + s2 + '/' + d; C = (s1 - s2) + '/' + d;
          if (s1 + s2 < d && r() < 0.5) { W = (s1 + s2) + '/' + d; why = W + ' = added, not subtracted.'; } else { W = (s1 - s2) + '/' + (2 * d); why = W + ' = added the denominators.'; }
        } else if (t.k === 'times') {  // 3/5 x 2 = 6/5 (multiplied the denominator too: 6/10)
          var n = ri(r, 1, d - 1), k = ri(r, 2, 6);
          e = n + '/' + d + ' ' + TIMES + ' ' + k; C = (n * k) + '/' + d; W = (n * k) + '/' + (d * k); why = W + ' = multiplied the denominator too.';
        } else if (t.k === 'mixtimes') { // 1 1/3 x 2 = 2 2/3 (multiplied only the whole number: 2 1/3)
          var w0 = ri(r, 1, 4), f0 = ri(r, 1, d - 1), k2 = ri(r, 2, 5); d = ri(r, 3, 8); f0 = ri(r, 1, d - 1);
          e = w0 + ' ' + f0 + '/' + d + ' ' + TIMES + ' ' + k2; C = mixed((w0 * d + f0) * k2, d); W = (w0 * k2) + ' ' + f0 + '/' + d;
          why = W + ' = multiplied only the whole number.';
        } else if (t.k === 'divint') {   // 6/7 / 3 = 2/7; 1/6 / 2 = 1/12 (divided the denominator: 1/3)
          var k3 = ri(r, 2, 5), a3 = ri(r, 1, d - 1);
          C = a3 % k3 === 0 ? (a3 / k3) + '/' + d : a3 + '/' + (d * k3);
          if (d % k3 === 0 && d / k3 > a3 && r() < 0.6) { W = a3 + '/' + (d / k3); why = W + ' = divided the denominator, not the numerator.'; }
          else { W = (a3 * k3) + '/' + d; why = W + ' = multiplied, not divided.'; }
          if ((a3 * k3) >= d && W === (a3 * k3) + '/' + d) continue;            // keep the wrong answer a proper fraction
          e = a3 + '/' + d + ' ' + DIV + ' ' + k3;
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
        var fv = function (x) { var m = /^(?:(\d+) )?(\d+)(?:\/(\d+))?$/.exec(x), dd = m[3] ? +m[3] : 1; return [(+m[1] || 0) * dd + +m[2], dd]; };
        var cv = fv(C), wv = fv(W);
        if (+cv[0] * +wv[1] === +wv[0] * +cv[1]) continue;                     // the mistake is never worth the same
        return { e: e, C: C, shown: truth ? C : W, why: why, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('check_fraction: no sentence');
    },
    build: function (v, P) {
      return finish(P, v, v.e + ' = ' + v.shown + '.', v.e + ' = ' + v.C, v.shown === v.C, 'Work out ' + v.e + '.', v.why, {});
    },
    demo: [{ label: 'G4, 1/2 + 1/4 = 2/6', params: { grade: 'G4', tier: 2 }, values: { e: '1/2 + 1/4', C: '3/4', shown: '2/6', why: '2/6 = added the tops and the bottoms.', ctx: 1 },
      src: 'Grade 4 · Add fractions · "Nouf says 1/2 + 1/4 = 2/6. Is Nouf right?" (exact)' }]
  });

  // ======================================================================== statements (Tim, 5 Dec)
  // "Circle True or False for each one" cards whose lines are statements, not sums: one kind of statement per card.
  //   check_compare   0.09 > 0.1, 4.3 = 4.30, 0.25 < 0.205         (compare decimals)
  //   check_pvwords   3 tenths = 0.03, 1 tenth = 10 hundredths      (place value words)
  //   check_fracof    1/3 of 33 = 11, If 2/3 is 12, the whole is 18 (a fraction of an amount, find the whole)
  //   check_fracdec   1/4 = 0.25, 5/10 = 0.5                        (fractions and decimals)
  // decimals with exactly dp places written (4.30 keeps its 0): u units of 10^-dp
  function decw(u, dp) { var s = String(u); while (s.length <= dp) s = '0' + s; return dp ? fmt(Number(s.slice(0, s.length - dp))) + '.' + s.slice(s.length - dp) : fmt(u); }
  var PLACE = ['one', 'tenth', 'hundredth', 'thousandth'];
  function unit(n, pl) { return fmt(n) + ' ' + PLACE[pl] + (n === 1 ? '' : 's'); }
  function cmpDec(a, b) {
    a = a.replace(/,/g, '').split('.'); b = b.replace(/,/g, '').split('.');
    var fa = a[1] || '', fb = b[1] || '', L = Math.max(fa.length, fb.length);
    while (fa.length < L) fa += '0';
    while (fb.length < L) fb += '0';
    return Number(a[0] + fa) - Number(b[0] + fb);
  }

  // ---- check_compare: k d1 (tenths), d2 (hundredths), d12 (tenths and hundredths), d3 (thousandths), d23
  var CMP = [
    { k: 'd1', m: 1, g: ['G3', 'G4', 'G5'] }, { k: 'd2', m: 2, g: ['G3', 'G4', 'G5'] }, { k: 'd12', m: 2, mix: 1, g: ['G3', 'G4', 'G5'] },
    { k: 'd3', m: 3, g: ['G4', 'G5'] }, { k: 'd23', m: 3, mix: 1, g: ['G4', 'G5'] }];
  Regen.register('check_compare', {
    label: 'True or False: compare two decimals', grades: ['G3', 'G4', 'G5'], defaults: {},
    tiers: function (P) { return tiersOf(CMP, P); },
    defaultTier: function (P, list) { return dflt(list, P, { G3: 'd2', G4: 'd12', G5: 'd12' }); },
    pick: function (r, t) {
      var truth = r() < 0.5, m = t.m, n = t.mix ? m - 1 : m, M = Math.pow(10, m), N = Math.pow(10, n);
      for (var tries = 0; tries < 2000; tries++) {
        var X, Y, op, why, kind = ri(r, 0, t.mix ? 2 : 1), w = ri(r, 0, 9);
        if (kind === 0) {               // the wholes differ: 2.9 < 3.2 (looked at the digits after the point first: 2.9 > 3.2)
          var wa = ri(r, 0, 8), fa = ri(r, 1, M - 1), fb = ri(r, 1, N - 1);
          if (fa / M <= fb / N || fa % 10 === 0 || fb % 10 === 0) continue;
          X = decw(wa * M + fa, m); Y = decw((wa + 1) * N + fb, n);              // X < Y, but X's digits after the point are bigger
          op = truth ? '<' : '>'; why = 'looked at the digits after the point first, not the ones.';
          if (r() < 0.5) { var s0 = X; X = Y; Y = s0; op = op === '<' ? '>' : '<'; }
        } else if (kind === 1) {
          var a = ri(r, 1, N - 1), b = ri(r, 1, M - 1);
          if (a % 10 === 0 || b % 10 === 0) continue;
          var av = a * (M / N);
          if (t.mix) {                  // 0.25 > 0.205: the longer number is not the bigger one
            if (!(av > b && b > a)) continue;
            why = 'looked at how many digits, not the place values.';
          } else {                      // 0.45 < 0.54: compare the tenths first (the last digits say the other way)
            if (Math.floor(a / (N / 10)) === Math.floor(b / (M / 10))) continue;
            if ((a % 10 > b % 10) === (av > b) || a % 10 === b % 10) continue;
            why = 'compared the last digits, not the tenths first.';
          }
          X = decw(w * N + a, n); Y = decw(w * M + b, m);
          op = truth === (av > b) ? '>' : '<';
          if (r() < 0.5) { var s3 = X; X = Y; Y = s3; op = op === '<' ? '>' : '<'; }
        } else {                        // = : 4.3 = 4.30 (true); 0.5 = 0.05 (false: a 0 after the point moves the digit)
          var d1 = ri(r, 1, 9), u = ri(r, 0, N / 10 - 1) * 10 + d1;
          X = decw(w * N + u, n);
          if (truth) Y = decw((w * N + u) * (M / N), m);
          else { if (n !== 1) continue; Y = decw(w * M + d1, m); }
          op = '='; why = 'a 0 after the point moves the digit.';
          if (r() < 0.5) { var s1 = X; X = Y; Y = s1; }
        }
        return { X: X, Y: Y, op: op, truth: truth, why: why, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('check_compare: no statement');
    },
    build: function (v, P) {
      var c = cmpDec(v.X, v.Y), real = c > 0 ? '>' : c < 0 ? '<' : '=', truth = real === v.op;
      return finish(P, v, v.X + ' ' + v.op + ' ' + v.Y + '.', v.X + ' ' + real + ' ' + v.Y, truth, 'Line up the decimal points. Compare.', 'Not true: ' + v.why, {});
    }
  });

  // ---- check_pvwords: k tenths, hundredths, thousandths (the smallest place named)
  var PV = [{ k: 'tenths', m: 1, g: ['G3', 'G4', 'G5'] }, { k: 'hundredths', m: 2, g: ['G3', 'G4', 'G5'] }, { k: 'thousandths', m: 3, g: ['G3', 'G4', 'G5'] }];
  Regen.register('check_pvwords', {
    label: 'True or False: place value words and decimals', grades: ['G3', 'G4', 'G5'], defaults: {},
    tiers: function (P) { return tiersOf(PV, P); },
    defaultTier: function () { return 1; },
    pick: function (r, t) {
      var truth = r() < 0.5, m = t.m, M = Math.pow(10, m);
      for (var tries = 0; tries < 2000; tries++) {
        var kind = ri(r, 0, 2), L, R, why = '';
        if (kind === 0) {               // 4 ones and 5 tenths = 4.5; 1 one and 7 hundredths = 1.07 (a place off: 1.7)
          var o = ri(r, 0, 9), dg = ri(r, 1, 9);
          L = (o ? unit(o, 0) + ' and ' : '') + unit(dg, m);
          if (truth) R = decw(o * M + dg, m);
          else if (o && o !== dg && m === 1 && r() < 0.5) { R = decw(dg * 10 + o, 1); why = 'swapped the ones and the tenths.'; }
          else { var m2 = m === 1 ? 2 : m - 1; R = decw(o * Math.pow(10, m2) + dg, m2); why = 'the ' + dg + ' is in the ' + PLACE[m2] + 's place there.'; }
        } else if (kind === 1) {        // 1 tenth = 10 hundredths; 20 tenths = 2 (the mistake: 20 tenths = 0.20)
          if (m === 1) {
            var q = 10 * ri(r, 1, 5); L = unit(q, 1);
            R = truth ? fmt(q / 10) : decw(q, 2); why = q + ' tenths make ' + q / 10 + ', not ' + decw(q, 2) + '.';
          } else {
            var c = ri(r, 1, 9); L = unit(c, m - 1);
            R = unit(truth ? 10 * c : 100 * c, m); why = '1 ' + PLACE[m - 1] + ' is 10 ' + PLACE[m] + 's, not 100.';
          }
        } else {                        // 0.009 = 9 thousandths; 0.47 = 47 hundredths (counted the places wrong: 0.05 = 5 thousandths)
          var n0 = ri(r, 1, m === 1 ? 9 : 99);
          if (n0 % 10 === 0) continue;
          R = unit(n0, m);
          if (truth) L = decw(n0, m);
          else { var m3 = m === 3 ? 2 : m + 1; if (n0 >= Math.pow(10, m3)) continue; L = decw(n0, m3); why = 'counted the places after the point wrong.'; }
        }
        if (r() < 0.4) { var s2 = L; L = R; R = s2; }
        return { L: L, R: R, truth: truth, why: why, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('check_pvwords: no statement');
    },
    build: function (v, P) {
      var e = v.L + ' = ' + v.R;
      return finish(P, v, e + '.', v.truth ? e : v.L + ' is not ' + v.R, v.truth, 'Write each side in a place value chart.', 'Not equal: ' + v.why, {});
    }
  });

  // ---- check_fracof: k unit (1/4 of 20 = 5), nonunit (3/4 of 20 = 15), whole (If 3/4 is 9, the whole is 12)
  var FO = [{ k: 'unit', g: ['G3', 'G4', 'G5'] }, { k: 'nonunit', g: ['G3', 'G4', 'G5'] }, { k: 'whole', g: ['G3', 'G4', 'G5'] }];
  Regen.register('check_fracof', {
    label: 'True or False: a fraction of an amount', grades: ['G3', 'G4', 'G5'], defaults: {},
    tiers: function (P) { return tiersOf(FO, P); },
    defaultTier: function () { return 1; },
    pick: function (r, t, P) {
      var truth = r() < 0.5, big = P && P.grade === 'G3' ? 10 : 12;
      for (var tries = 0; tries < 2000; tries++) {
        var d = ri(r, 2, big), part = ri(r, 2, big), a = t.k === 'unit' ? 1 : ri(r, 1, d - 1), n = d * part, C, W, why;
        if (t.k === 'nonunit' && a === 1 || gcd(a, d) > 1 || t.k === 'whole' && (d > 10 || part > 9)) continue;
        if (t.k === 'whole') {
          var p = a * part; C = n;                                           // If a/d is p, the whole is n
          if (a > 1) { W = p * d; why = fmt(W) + ' = used ' + p + ' as one part.'; }
          else { W = p * (d - 1); why = fmt(W) + ' = counted ' + (d - 1) + ' parts, not ' + d + '.'; }
          if (W === C || d < 3) continue;
          return { a: a, d: d, p: p, k: t.k, C: C, shown: truth ? C : W, why: why, ctx: Math.floor(r() * 1e9) };
        }
        C = a * part;
        if (t.k === 'unit') {
          if (r() < 0.5) { W = n * d; why = fmt(W) + ' = multiplied by ' + d + ', not divided.'; }
          else { W = n - part; why = fmt(W) + ' = took 1/' + d + ' away.'; }
        } else { W = part; why = fmt(W) + ' = found 1/' + d + ', not ' + a + '/' + d + '.'; }
        if (W === C || W <= 0) continue;
        return { a: a, d: d, n: n, k: t.k, C: C, shown: truth ? C : W, why: why, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('check_fracof: no statement');
    },
    build: function (v, P) {
      var f = v.a + '/' + v.d, truth = v.shown === v.C;
      if (v.k === 'whole') {
        var s = 'If ' + f + ' is ' + fmt(v.p) + ', the whole is ' + fmt(v.shown) + '.';
        return finish(P, v, s, 'The whole is ' + fmt(v.C), truth, 'Find 1/' + v.d + '. Then ' + v.d + ' parts.', v.why, {});
      }
      var e = f + ' of ' + fmt(v.n);
      return finish(P, v, e + ' = ' + fmt(v.shown) + '.', e + ' = ' + fmt(v.C), truth, 'Divide by ' + v.d + '. Multiply by ' + v.a + '.', v.why, {});
    }
  });

  // ---- check_fracdec: k tenths (5/10 = 0.5), hundredths (7/100 = 0.07), halves (1/4 = 0.25), eighths (5/8 = 0.625)
  var FD = [{ k: 'tenths', g: ['G3', 'G4', 'G5'] }, { k: 'hundredths', g: ['G3', 'G4', 'G5'] }, { k: 'halves', g: ['G3', 'G4', 'G5'] }, { k: 'eighths', g: ['G5'] }];
  Regen.register('check_fracdec', {
    label: 'True or False: a fraction and a decimal', grades: ['G3', 'G4', 'G5'], defaults: {},
    tiers: function (P) { return tiersOf(FD, P); },
    defaultTier: function (P, list) { return dflt(list, P, { G3: 'hundredths', G4: 'hundredths', G5: 'halves' }); },
    pick: function (r, t) {
      var truth = r() < 0.5;
      for (var tries = 0; tries < 2000; tries++) {
        var w = r() < 0.3 ? ri(r, 1, 5) : 0, n, d, C, W, why;
        if (t.k === 'tenths') { d = 10; n = ri(r, 1, 9); C = decw(w * 10 + n, 1); W = decw(w * 100 + n, 2); why = W + ' = put the digit in the hundredths.'; }
        else if (t.k === 'hundredths') {
          d = 100; n = ri(r, 1, 99); if (n % 10 === 0) continue;
          C = decw(w * 100 + n, 2);
          W = n < 10 ? decw(w * 10 + n, 1) : decw(w * 1000 + n, 3); why = W + ' = put the digits in the wrong places.';
        } else if (t.k === 'halves') {
          d = [2, 4, 5][ri(r, 0, 2)]; n = ri(r, 1, d - 1); if (w || gcd(n, d) > 1) continue;
          C = decw(n * 100 / d, 2).replace(/0$/, '');
          if (r() < 0.5) { W = '0.' + d; why = W + ' = wrote the denominator after the point.'; } else { W = '0.' + n + d; why = W + ' = wrote the numerator and the denominator after the point.'; }
        } else {
          d = 8; n = [1, 3, 5, 7][ri(r, 0, 3)]; if (w) continue;
          C = decw(n * 125, 3);
          if (r() < 0.5 && n > 1 && n < 8) { W = String(Math.round(800 / n) / 100); why = W + ' = divided the denominator by the numerator.'; }
          else { W = '0.' + n + d; why = W + ' = wrote the numerator and the denominator after the point.'; }
        }
        if (W === C) continue;
        var F = (w ? w + ' ' : '') + n + '/' + d;
        return { F: F, C: C, shown: truth ? C : W, why: why, flip: r() < 0.3, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('check_fracdec: no statement');
    },
    build: function (v, P) {
      var truth = v.shown === v.C, s = v.flip ? v.shown + ' = ' + v.F : v.F + ' = ' + v.shown;
      return finish(P, v, s + '.', v.F + ' = ' + v.C, truth, 'Write ' + v.F + ' as a decimal.', v.why, {});
    }
  });

  // ======================================================================== checkall_* (several sentences on one card)
  // "Circle True or False for each one." (about 40 lesson problems): 3 sentences of one kind on one card, each with its
  // own True and False to circle (choices.style 'rows'); at least one is true and at least one is false; the key gives
  // each line's answer and names the mistake in every false one.
  ['check_addsub', 'check_multdiv', 'check_decimal', 'check_fraction', 'check_compare', 'check_pvwords', 'check_fracof', 'check_fracdec'].forEach(function (base) {
    var B = Regen.TYPES[base], N = 3;
    Regen.register(base.replace('check_', 'checkall_'), {
      label: B.label.replace(/^True or False: an? /, 'True or False for each one: 3 ').replace(/ sentence$/, ' sentences'),
      grades: B.grades, defaults: B.defaults, tiers: B.tiers, defaultTier: B.defaultTier,
      pick: function (r, t, P) {
        for (var tries = 0; tries < 200; tries++) {
          var vs = [], seen = {}, trues = 0;
          for (var k = 0; k < 40 && vs.length < N; k++) {
            var v = B.pick(K.mulberry(Math.floor(r() * 1e9) + 1), t, P), c = B.build(v, { grade: P.grade });
            if (seen[c.frame] || seen[c.steps[0].change]) continue;           // never the same statement twice (5/8 = 0.625, 0.625 = 5/8)
            seen[c.frame] = 1; seen[c.steps[0].change] = 1; vs.push(v); if (c.choices.right === 0) trues++;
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
          return { text: 'Work out line ' + (i + 1) + '. Compare.', change: right[i] + ', so ' + ans[i], say: rows[i].right ? 'Line ' + (i + 1) + ' does not match. It is false.' : 'Line ' + (i + 1) + ' matches. It is true.' };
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
