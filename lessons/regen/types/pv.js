/* Regenerate engine, CPV problem family: PLACE VALUE SENTENCES AND QUICK CHECKS (lessons/regen/types/pv.js).
 *
 * The "not yet" CPV lesson problems that are short number sentences, circle-one checks and ten-frame statements
 * (L2 round 1, 11 Dec). Each type keeps the lesson's own question (params.q, params.ask) and form: boxes inside the
 * sentence, circle one number, lettered choices, or Yes / No and True / False.
 *
 *   pv_parts     13 has [] ten and [] ones.  17 is 1 ten and [] ones.  4 tens and 5 ones is [].
 *                4 ones and 2 tens = [] (ones first).  2 tens and 13 ones = [] (an exchange).            K to G3
 *   pv_missing   50 + 9 = [] (the whole).  86 = 80 + [] (a missing part).  53 = 40 + [] and
 *                365 = 200 + [] + 5 (a part with 1 ten or 1 hundred moved: flexible partitioning).       K to G5
 *   pv_units     3 tens = [].  Circle the value of 18 tens.  How many tens are in 2,000?                  K to G5
 *   pv_frames    full ten frames, rods or flats: How many tens? What number? / Count in 10s.             K to G3
 *   num_next     the number after or before: Circle the number that comes after 11. / After 14 is [].  PK to G1
 *   num_find     Circle 7. / Circle fourteen. (the numeral, from 2 or 3 to circle)                         PK, K
 *   cmp_most     Circle the greatest number. / Which number is the smallest? (3 or 4 numbers)            K to G5
 *   tf_frame     Is the ten frame full? / Noor says: "The ten frame shows 7." True or False             K
 *   round_range  A number rounds to 370 (nearest 10): the smallest and the greatest whole numbers.       G3 to G5
 *   pv_times     Compare the 6 in 600 and the 6 in 60. 600 is [] times 60.                              G4, G5
 *   pv_commas    Write the number with commas. 4104053 = []                                             G4, G5
 *
 * The types with boxes inside a sentence (several [] in one frame) are drawn the strand way (regenview.js S): this
 * file marks them with AwsajRegenView.strand() when the player has loaded it. The solvers (pv_solve.js) read only
 * the prompt, the frame, the choices and the picture.
 */
(function (root) {
  'use strict';
  var Regen = (typeof module !== 'undefined' && module.exports) ? require('../regen.js') : root.Regen;
  var K = Regen.kit, ri = K.ri, pick = K.pick, shuffle = K.shuffle, fmt = K.fmt, nd = K.nd, digitAt = K.digitAt;
  var PLACE = K.PLACE, PLACE1 = K.PLACE1, unitWord = K.unitWord, svgWrap = K.svgWrap;
  var P10 = function (k) { return Math.pow(10, k); };
  // the biggest number each grade works with (CCSS ranges, as ladder.js GMAX)
  var GMAX = { PK: 20, K: 100, G1: 120, G2: 1000, G3: 1000, G4: 999999, G5: 9999999 };
  var BOXED = [];   // types drawn the strand way (boxes in the sentence)
  function reg(name, def, boxed) { Regen.register(name, def); if (boxed) BOXED.push(name); }

  // keep only the tiers that can be made for this grade and params (a few seeds each)
  var OK = {};
  function makeable(type, all, P) {
    var key = type + '|' + JSON.stringify(Object.keys(P).sort().filter(function (k) { return ['tier', 'avoid', 'story', 'n'].indexOf(k) < 0; }).map(function (k) { return [k, P[k]]; }));
    if (!OK[key]) OK[key] = all.map(function (t) {
      for (var s = 1; s <= 6; s++) { try { Regen.TYPES[type].pick(K.mulberry(s * 7919), t, P); return true; } catch (e) { /* next seed */ } }
      return false;
    });
    return all.filter(function (t, i) { return OK[key][i]; });
  }
  // the default Same tier: the first simple tier at or past a size, else the middle
  function firstAt(list, test) { for (var i = 0; i < list.length; i++) if (test(list[i])) return i; return Math.floor(list.length / 2); }
  function randIn(r, lo, hi) { if (lo > hi) throw new Error('pv: empty range'); return ri(r, lo, hi); }
  function digitsOf(n) { return String(n).split('').map(Number); }
  function noZeroInside(n) { return !/0/.test(String(n).slice(1)); }
  // "3 hundreds, 2 tens and 5 ones": the words for a list of [count, place] in that order
  function unitsText(list) {
    var bits = list.map(function (x) { return x[0] + ' ' + unitWord(x[1], x[0]); });
    return bits.length === 1 ? bits[0] : bits.slice(0, -1).join(', ') + ' and ' + bits[bits.length - 1];
  }
  function strip(s) { return String(s).replace(/\s+/g, ' ').trim(); }

  // ======================================================================== pv_parts
  // params.ask: 'split' (13 has [] ten and [] ones), 'ones' (17 is 1 ten and [] ones), 'join' (4 tens and 5 ones is []),
  //             'swap' (4 ones and 2 tens = []: the ones come first), 'exch' (2 tens and 13 ones = []: more than 9 ones)
  // params.sign: 'is' or '=' (the lesson's own word in join / swap / exch); params.pic: blocks under the sentence
  var PARTS_ASK = { split: 1, ones: 1, join: 1, swap: 1, exch: 1 };
  reg('pv_parts', {
    label: 'Tens and ones in a sentence', grades: ['K', 'G1', 'G2', 'G3'], defaults: {},
    tiers: function (P) {
      var ask = PARTS_ASK[P.ask] ? P.ask : 'split', all;
      // exch: o 10 = exactly 10 ones; o 11 = 11 to 19 ones; o 20 = 20 to 29 ones (2 tens to exchange); D 3: tens past 9 (x 1), tens and ones past 9 (x 2)
      if (ask === 'exch') all = [{ D: 2, o: 10, simple: 1 }, { D: 2, o: 11, simple: 1 }, { D: 2, o: 20 }, { D: 3, x: 1, simple: 1 }, { D: 3, x: 2 }];
      // swap: the teens; ones digit less than the tens digit; ones digit greater (writing them in the order said gives a bigger number)
      else if (ask === 'swap') all = [{ D: 2, teen: 1, simple: 1 }, { D: 2, up: 0, simple: 1 }, { D: 2, up: 1 }, { D: 3, simple: 1 }, { D: 3, z: 1 }];
      else all = [{ D: 2, teen: 1, simple: 1 }, { D: 2, simple: 1 }, { D: 2, z: 1 }, { D: 3, simple: 1 }, { D: 3, z: 1 }];
      return makeable('pv_parts', all, P);
    },
    defaultTier: function (P, list) { return firstAt(list, function (t) { return P.grade === 'K' ? t.D === 2 && !t.teen : t.D === (P.grade === 'G1' ? 2 : 3) && !t.teen && !t.z; }); },
    pick: function (r, t, P) {
      var ask = PARTS_ASK[P.ask] ? P.ask : 'split', max = GMAX[P.grade];
      if (t.D === 3 && max < 999) throw new Error('pv_parts: too big for the grade');
      for (var tries = 0; tries < 300; tries++) {
        var n, parts;
        if (ask === 'exch') {
          if (t.D === 2) {
            var oo = t.o === 10 ? 10 : t.o === 11 ? ri(r, 11, 19) : ri(r, 20, 29), tt = ri(r, 1, 9);
            n = 10 * tt + oo; parts = [[tt, 1], [oo, 0]];
          } else {
            var h = ri(r, 1, 8), te = ri(r, 10, 19), on = t.x === 2 ? ri(r, 10, 19) : ri(r, 1, 9);
            n = 100 * h + 10 * te + on; parts = [[h, 2], [te, 1], [on, 0]];
          }
          if (n > max || n > 999 || (t.D === 2 && n > 99)) continue;
          return { n: n, parts: parts, ctx: Math.floor(r() * 1e9) };
        }
        if (t.D === 2) n = t.teen ? ri(r, 11, 19) : t.z ? 10 * ri(r, 2, 9) : ri(r, 21, 99);
        else n = ri(r, 101, Math.min(999, max));
        if (t.D === 2 && !t.teen && !t.z && n % 10 === 0) continue;
        if (t.up != null && (n % 10 > Math.floor(n / 10)) !== !!t.up) continue;
        if (t.up != null && n % 10 === Math.floor(n / 10)) continue;
        if (t.D === 3 && (!!t.z) !== /0/.test(String(n).slice(1))) continue;
        if (t.D === 3 && n % 100 === 0) continue;
        if (ask === 'swap' && n % 10 === 0) continue;
        if (n > max) continue;
        return { n: n, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('pv_parts: no number');
    },
    build: function (v, P) {
      var ask = PARTS_ASK[P.ask] ? P.ask : 'split', sign = P.sign === '=' ? '=' : 'is', n = v.n, D = nd(n), steps = [], frame, ans, prompt, mistake;
      var ds = digitsOf(n), places = ds.map(function (d, i) { return [d, D - 1 - i]; });
      var say = unitsText(places.filter(function (x) { return x[0] || x[1] === 0; }));
      if (ask === 'split') {
        frame = fmt(n) + ' has ' + places.map(function (x) { return '[] ' + unitWord(x[1], x[0]); }).join(D === 3 ? ', ' : ' and ').replace(/, (\[\] ones?)$/, ' and $1') + '.';
        ans = ds.map(String); prompt = 'Complete the sentence.';
        places.forEach(function (x) { steps.push({ text: 'The ' + PLACE[x[1]] + ' digit is ' + x[0] + '.', change: x[0] + ' ' + unitWord(x[1], x[0]), say: 'Look at the ' + PLACE[x[1]] + ' place. ' + x[0] + ' ' + unitWord(x[1], x[0]) + '.' }); });
        steps.push({ text: 'Write the digits in the boxes.', change: ans.join(', '), say: fmt(n) + ' has ' + say + '.' });
        mistake = D === 2 && ds[0] !== ds[1] ? 'Writing ' + ds[1] + ' ' + unitWord(1, ds[1]) + ' and ' + ds[0] + ' ' + unitWord(0, ds[0]) + ': the tens and ones swapped.' : 'Reading the digits in the wrong places.';
      } else if (ask === 'ones') {
        frame = fmt(n) + ' is ' + unitsText(places.slice(0, -1)).replace(/ and ([^,]*)$/, ', $1').replace(/^(.*)$/, '$1') + ' and [] ' + unitWord(0, ds[D - 1]) + '.';
        if (D === 2) frame = fmt(n) + ' is ' + ds[0] + ' ' + unitWord(1, ds[0]) + ' and [] ' + unitWord(0, ds[1]) + '.';
        else frame = fmt(n) + ' is ' + ds[0] + ' ' + unitWord(2, ds[0]) + ', ' + ds[1] + ' ' + unitWord(1, ds[1]) + ' and [] ' + unitWord(0, ds[2]) + '.';
        ans = [String(ds[D - 1])]; prompt = 'Complete the sentence.';
        steps.push({ text: 'Find the ones digit in ' + fmt(n) + '.', change: 'ones: ' + ds[D - 1], say: 'The last digit tells the ones.' });
        steps.push({ text: 'Write the ones.', change: ans[0], say: fmt(n) + ' is ' + say + '.' });
        mistake = 'Writing ' + fmt(n) + ', the whole number, not the ones.';
      } else if (ask === 'join' || ask === 'swap') {
        var order = ask === 'swap' ? [places[D - 1]].concat(places.slice(0, D - 1)) : places;
        var shown = order.filter(function (x) { return x[0] || x[1] === 0 || ask === 'swap'; });
        frame = unitsText(shown) + ' ' + sign + ' [].';
        if (sign === '=') frame = frame.replace(/\.$/, '');
        ans = [fmt(n)]; prompt = ask === 'swap' ? 'Complete. The ones come first.' : 'Write the number.';
        if (ask === 'swap') steps.push({ text: 'Put the biggest place first.', change: say, say: 'Say the ' + PLACE[D - 1] + ' first, then the rest.' });
        places.filter(function (x) { return x[1] > 0; }).forEach(function (x) { steps.push({ text: x[0] + ' ' + unitWord(x[1], x[0]) + ' is ' + fmt(x[0] * P10(x[1])) + '.', change: fmt(x[0] * P10(x[1])), say: x[0] + ' ' + unitWord(x[1], x[0]) + (x[0] === 1 ? ' makes ' : ' make ') + fmt(x[0] * P10(x[1])) + '.' }); });
        steps.push({ text: 'Write the number.', change: fmt(n), say: say + ' is ' + fmt(n) + '.' });
        if (ask === 'swap') mistake = ds.slice().reverse().join('') !== String(n) ? 'Writing ' + ds[D - 1] + ds.slice(0, D - 1).join('') + ': the digits in the order they were said.' : 'Writing the digits in the order they were said.';
        else mistake = places.some(function (x) { return x[0] === 0 && x[1] > 0; }) ? 'Leaving out the 0 that holds the empty place.' : (D === 2 && ds[0] !== ds[1] ? 'Writing ' + ds[1] + ds[0] + ': the tens and ones swapped.' : 'Writing the digits in the wrong places.');
      } else {   // exch
        var pr = v.parts, words = unitsText(pr);
        frame = words + ' ' + sign + ' []' + (sign === '=' ? '' : '.');
        ans = [fmt(n)]; prompt = 'Write the number.';
        var o = pr[pr.length - 1][0];
        if (o >= 10) steps.push({ text: o + ' ones is 1 ten and ' + (o - 10) + ' ' + unitWord(0, o - 10) + '.', change: '10 ones → 1 ten', say: 'Exchange 10 ones for 1 ten.' });
        if (pr.length === 3 && pr[1][0] >= 10) steps.push({ text: pr[1][0] + ' tens is 1 hundred and ' + (pr[1][0] - 10) + ' ' + unitWord(1, pr[1][0] - 10) + '.', change: '10 tens → 1 hundred', say: 'Exchange 10 tens for 1 hundred.' });
        steps.push({ text: 'Add the parts.', change: pr.map(function (x) { return fmt(x[0] * P10(x[1])); }).join(' + '), say: 'Add the value of each part.' });
        steps.push({ text: 'Write the number.', change: fmt(n), say: words + ' is ' + fmt(n) + '.' });
        mistake = 'Writing ' + pr.map(function (x) { return x[0]; }).join('') + ': writing the counts side by side with no exchange.';
      }
      if (sign === '=' && ask !== 'split' && ask !== 'ones') frame = frame.replace(/\.$/, '');
      var pic = P.pic && ask !== 'exch' && ask !== 'swap' && n <= 999 ? K.blocks(n) : '';
      return { prompt: prompt, frame: frame, picture: pic, ans: ans, steps: steps.slice(-6), mistake: mistake, meta: { n: n, max: n, join: ', ' } };
    }
  }, true);

  // ======================================================================== pv_missing
  // params.ask: 'whole' (50 + 9 = []), 'part' (86 = 80 + []; params.side 'right': 10 + [] = 15), 'flex' (53 = 40 + [],
  // 365 = 200 + [] + 5: one ten or hundred moved to the next place). params.q: the lesson's own question.
  var MISS_Q = {
    whole: ['Find the whole.', 'Write the number.', 'Write the number in standard form.', 'Complete.'],
    part: ['Find the missing part.', 'Find the missing number.', 'Complete.'],
    flex: ['Complete.', 'Find the missing part.', 'Find the missing number.']
  };
  function missAsk(P) { return MISS_Q[P.ask] ? P.ask : 'part'; }
  function qText(list, q) {
    var want = strip(q || '').toLowerCase().replace(/\.$/, '');
    for (var i = 0; i < list.length; i++) if (list[i].toLowerCase().replace(/\.$/, '') === want) return list[i];
    return list[0];
  }
  reg('pv_missing', {
    label: 'Find the missing part or the whole', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'], defaults: {},
    tiers: function (P) {
      var ask = missAsk(P), all = [];
      if (ask === 'flex') {
        // m: how many units moved down one place; k: the place that gets them (0 ones, 1 tens ...)
        all.push({ D: 2, k: 0, m: 1, simple: 1 }, { D: 2, k: 0, m: 2 }, { D: 2, k: 0, m: 3 }, { D: 3, k: 0, m: 1, simple: 1 }, { D: 3, k: 1, m: 1 });
        for (var D = 4; D <= 7; D++) all.push({ D: D, k: D - 2, m: 1 });
      } else {
        all.push({ D: 2, lo: 11, hi: 15, simple: 1 }, { D: 2, lo: 16, hi: 19, simple: 1 }, { D: 2, lo: 21, hi: 99, simple: 1 });
        for (D = 3; D <= 7; D++) { all.push({ D: D, simple: 1 }); all.push({ D: D, z: 1 }); }
      }
      return makeable('pv_missing', all, P);
    },
    defaultTier: function (P, list) {
      var D = { K: 2, G1: 2, G2: 3, G3: 3, G4: 5, G5: 6 }[P.grade];
      return firstAt(list, function (t) { return t.D === D && (t.D > 2 || missAsk(P) === 'flex' || t.lo === (P.grade === 'K' ? 16 : 21)) && !t.z; });
    },
    pick: function (r, t, P) {
      var ask = missAsk(P), max = GMAX[P.grade], lo = t.lo || P10(t.D - 1), hi = Math.min(t.hi || P10(t.D) - 1, max);
      if (lo > hi) throw new Error('pv_missing: too big for the grade');
      for (var tries = 0; tries < 400; tries++) {
        var n = randIn(r, lo, hi), s = String(n), inner = /0/.test(s.slice(1));
        if (ask === 'flex') {
          // m units of place k+1 move to place k: the digit at k+1 is more than m, and no 0 inside the number
          if (inner || n % 10 === 0 || digitAt(n, t.k + 1) <= t.m) continue;
          return { n: n, k: t.k, m: t.m, ctx: Math.floor(r() * 1e9) };
        }
        if (n % 10 === 0 && !t.z) continue;
        if (t.D >= 3 && inner !== !!t.z) continue;
        if (t.z && /^.0*$/.test(s)) continue;
        var parts = digitsOf(n).map(function (d, i) { return d * P10(s.length - 1 - i); }).filter(Boolean);
        if (parts.length < 2) continue;
        var gap = ask === 'part' ? (P.side === 'right' && t.D === 2 ? 1 : ri(r, 0, parts.length - 1)) : -1;
        return { n: n, gap: gap, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('pv_missing: no number');
    },
    build: function (v, P) {
      var ask = missAsk(P), n = v.n, s = String(n), D = s.length, steps = [], frame, ans, mistake;
      var parts = digitsOf(n).map(function (d, i) { return d * P10(D - 1 - i); }).filter(Boolean);
      var right = P.side === 'right';
      if (ask === 'whole') {
        frame = parts.map(fmt).join(' + ') + ' = []';
        ans = [fmt(n)];
        steps.push({ text: 'Find the place of each part.', change: parts.map(function (x) { return fmt(x) + ': ' + PLACE[nd(x) - 1]; }).join(', '), say: 'Each part is one place.' });
        if (/0/.test(s.slice(1))) steps.push({ text: 'No part for a place? Write 0 there.', change: '0 holds the place', say: 'Zero holds the empty place.' });
        steps.push({ text: 'Write the digits in place.', change: fmt(n), say: parts.map(fmt).join(' + ') + ' = ' + fmt(n) + '.' });
        mistake = /0/.test(s.slice(1)) ? 'Writing ' + parts.map(function (x) { return String(x).replace(/0+$/, ''); }).join('').replace(/\B(?=(\d{3})+$)/g, ',') + ': no 0 for the empty place.' : 'Adding the digits, not the parts.';
      } else if (ask === 'part') {
        var gap = v.gap, miss = parts[gap], shown = parts.map(function (x, i) { return i === gap ? '[]' : fmt(x); }).join(' + ');
        frame = right ? shown + ' = ' + fmt(n) : fmt(n) + ' = ' + shown;
        ans = [fmt(miss)];
        steps.push({ text: 'Break apart ' + fmt(n) + ' by place.', change: fmt(n) + ' = ' + parts.map(fmt).join(' + '), say: 'Each digit makes one part.' });
        steps.push({ text: 'Find the part that is missing.', change: fmt(miss), say: 'The ' + PLACE[nd(miss) - 1] + ' part is ' + fmt(miss) + '.' });
        var dg = Number(String(miss)[0]);
        mistake = miss >= 10 ? 'Writing ' + dg + ', the digit, not its value ' + fmt(miss) + '.' : 'Writing the whole number, not the part.';
      } else {
        var k = v.k, big = P10(k + 1), all = digitsOf(n).map(function (d, i) { return d * P10(D - 1 - i); });   // every place, 0s too
        var hiIdx = D - 2 - k, loIdx = D - 1 - k;                                     // the place that gives 1 and the place that gets 10
        var moved = v.m || 1;
        var newP = all.slice(); newP[hiIdx] = all[hiIdx] - moved * big; newP[loIdx] = all[loIdx] + moved * big;
        var shownP = newP.map(function (x, i) { return i === loIdx ? '[]' : x ? fmt(x) : null; }).filter(function (x) { return x !== null; });
        frame = fmt(n) + ' = ' + shownP.join(' + ');
        ans = [fmt(newP[loIdx])];
        steps.push({ text: 'Break apart by place first.', change: fmt(n) + ' = ' + all.filter(Boolean).map(fmt).join(' + '), say: 'Start with the place value parts.' });
        steps.push({ text: fmt(all[hiIdx]) + ' became ' + fmt(newP[hiIdx]) + '.', change: fmt(moved * big) + ' moved', say: moved === 1 ? '1 ' + PLACE1[k + 1] + ' moved to the ' + PLACE[k] + '.' : moved + ' ' + PLACE[k + 1] + ' moved to the ' + PLACE[k] + '.' });
        steps.push({ text: 'Add it to the ' + PLACE[k] + ' part.', change: fmt(all[loIdx]) + ' + ' + fmt(moved * big) + ' = ' + fmt(newP[loIdx]), say: 'The parts still make ' + fmt(n) + '.' });
        mistake = 'Writing ' + fmt(all[loIdx]) + ': the ' + (moved === 1 ? PLACE1[k + 1] + ' that moved was' : PLACE[k + 1] + ' that moved were') + ' not added.';
      }
      var prompt = qText(MISS_Q[ask], P.q);
      return { prompt: prompt, frame: frame, picture: '', ans: ans, steps: steps, mistake: mistake, meta: { n: n, max: n } };
    }
  }, true);

  // ======================================================================== pv_units
  // params.ask 'make' (3 tens = []; params.form 'circle': Circle the value of 18 tens) or 'in' (How many tens are in
  // 2,000? params.q 'there': There are [] tens in 2,000.; 'eq': 2,000 = [] tens); params.u 10, 100 or 1,000.
  var UNIT = { 10: 1, 100: 2, 1000: 3 };
  function unitK(P) { return UNIT[P.u] || 1; }
  reg('pv_units', {
    label: 'Tens, hundreds and thousands in a number', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'], defaults: {},
    tiers: function (P) {
      var all = [];
      if (P.ask === 'in') { for (var D = unitK(P) + 1; D <= 7; D++) for (var z = 0; z <= 2; z++) all.push({ D: D, nz: z, simple: z === 0 ? 1 : 0 }); }
      else all = [{ lo: 2, hi: 5, simple: 1 }, { lo: 6, hi: 9, simple: 1 }, { lo: 10, hi: 10 }, { lo: 11, hi: 19 }, { lo: 20, hi: 99 }];   // how many units
      return makeable('pv_units', all, P);
    },
    defaultTier: function (P, list) { return P.ask === 'in' ? firstAt(list, function (t) { return t.D === unitK(P) + 2 && !t.nz; }) : 1; },
    pick: function (r, t, P) {
      var k = unitK(P), u = P10(k), max = GMAX[P.grade];
      if (P.ask === 'in') {
        // N has D digits; its nonzero digits sit at the unit's place and above, nz + 1 of them (2,000; 5,200; 2,340)
        if (t.nz + 1 > t.D - k) throw new Error('pv_units: no such number');
        for (var tries = 0; tries < 4000; tries++) {   // Grade 1 has only 110 and 120: 300 tries could miss both
          var top = t.D - 1, low = top - t.nz, ok = low >= k, n = 0;
          if (!ok) break;
          for (var j = top; j >= low; j--) n += ri(r, 1, 9) * P10(j);
          if (n > max) continue;
          return { n: n, ctx: Math.floor(r() * 1e9) };
        }
        throw new Error('pv_units: no number');
      }
      for (tries = 0; tries < 300; tries++) {
        var c = ri(r, t.lo, t.hi);
        if (c % 10 === 0 && t.lo === 20) continue;
        if (c * u > max) continue;
        return { c: c, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('pv_units: too big for the grade');
    },
    build: function (v, P) {
      var k = unitK(P), u = P10(k), word = PLACE[k], steps = [], out;
      if (P.ask === 'in') {
        var n = v.n, a = n / u, q = P.q === 'there' ? 'there' : P.q === 'eq' ? 'eq' : 'how';
        var frame = q === 'there' ? 'There are [] ' + word + ' in ' + fmt(n) + '.' : q === 'eq' ? fmt(n) + ' = [] ' + word : '[] ' + word;
        steps.push({ text: '1 ' + PLACE1[k] + ' is ' + fmt(u) + '.', change: '1 ' + PLACE1[k] + ' = ' + fmt(u), say: 'How many groups of ' + fmt(u) + ' make ' + fmt(n) + '?' });
        if (k < nd(n) - 1) steps.push({ text: 'Cover the digits to the right of the ' + word + '.', change: fmt(n) + ' → ' + fmt(a), say: 'The digits from the ' + word + ' place to the left tell how many ' + word + '.' });
        steps.push({ text: fmt(n) + ' ÷ ' + fmt(u) + ' = ' + fmt(a) + '.', change: fmt(a) + ' ' + unitWord(k, a), say: (a === 1 ? 'There is ' : 'There are ') + fmt(a) + ' ' + unitWord(k, a) + ' in ' + fmt(n) + '.' });
        var dig = digitAt(n, k);
        out = { prompt: q === 'how' ? 'How many ' + word + ' are in ' + fmt(n) + '?' : 'Complete.', frame: frame, picture: '', ans: [fmt(a)], steps: steps,
          mistake: a !== dig ? 'Writing ' + dig + ', the ' + word + ' digit only. Every ' + PLACE1[k] + ' to the left counts too.' : 'Counting the wrong place.', meta: { n: n, max: n } };
        return out;
      }
      var c = v.c, val = c * u;
      steps.push({ text: '1 ' + PLACE1[k] + ' is ' + fmt(u) + '.', change: '1 ' + PLACE1[k] + ' = ' + fmt(u), say: 'Each ' + PLACE1[k] + ' is worth ' + fmt(u) + '.' });
      if (c >= 10) steps.push({ text: '10 ' + word + ' make 1 ' + PLACE1[k + 1] + '.', change: c + ' ' + word + ' = ' + Math.floor(c / 10) + ' ' + unitWord(k + 1, Math.floor(c / 10)) + (c % 10 ? ' and ' + (c % 10) + ' ' + unitWord(k, c % 10) : ''), say: 'Exchange each 10 ' + word + ' for 1 ' + PLACE1[k + 1] + '.' });
      steps.push({ text: c + ' ' + word + ' = ' + c + ' × ' + fmt(u) + '.', change: fmt(val), say: c + ' ' + word + ' is worth ' + fmt(val) + '.' });
      out = { prompt: 'Complete.', frame: c + ' ' + word + ' = []', picture: P.pic && c <= 9 && val <= 999 ? K.blocks(val) : '', ans: [fmt(val)], steps: steps,
        mistake: 'Writing ' + c + ', the number of ' + word + ', not their value.', meta: { c: c, max: c } };   // sized by how many units (tierFor)
      if (P.form === 'circle') {
        var items = [[val, ''], [c, 'the number of ' + word + ', not the value'], [val * 10, 'one place too far: one 0 too many']];
        if (k >= 2 || c >= 10) items.push([val / 10, 'one place short: one 0 too few']);
        items = items.filter(function (x, i, a) { return x[0] >= 1 && Math.floor(x[0]) === x[0] && a.findIndex(function (y) { return y[0] === x[0]; }) === i; }).slice(0, 4);
        items.sort(function (a, b) { return a[0] - b[0]; });
        out.prompt = 'Circle the value of ' + c + ' ' + word + '.';
        out.frame = '';
        out.choices = { style: 'circle', items: items.map(function (x) { return fmt(x[0]); }), right: items.findIndex(function (x) { return x[0] === val; }), why: items.map(function (x) { return x[1]; }) };
        steps[steps.length - 1] = { text: c + ' ' + word + ' is worth ' + fmt(val) + '. Circle it.', change: 'circle ' + fmt(val), say: 'Circle ' + fmt(val) + '.' };
        out.picture = '';
      }
      return out;
    }
  }, true);

  // ======================================================================== pv_frames
  // a picture of full ten frames (params.model 'frames'), rods ('rods') or flats ('flats');
  // params.ask 'both' ([] tens = []; params.q 'there': There are [] tens. This is equal to [].), 'tens' ([] tens) or
  // 'count' (How many? Count in 10s.)
  var MODEL = { frames: { k: 1, max: 10 }, rods: { k: 1, max: 9 }, flats: { k: 2, max: 9 } };
  function framesPic(c) {
    // full ten frames, 2 across, counters in every cell
    var s = 20, fw = 5 * s, fh = 2 * s, gx = 18, gy = 14, cols = c > 1 ? 2 : 1, rows = Math.ceil(c / cols), body = '';
    for (var f = 0; f < c; f++) {
      var x0 = (f % cols) * (fw + gx), y0 = Math.floor(f / cols) * (fh + gy);
      for (var i = 0; i < 10; i++) {
        var cx = x0 + (i % 5) * s, cy = y0 + Math.floor(i / 5) * s;
        body += '<rect x="' + cx + '" y="' + cy + '" width="' + s + '" height="' + s + '" fill="#fff" stroke="#333" stroke-width="1.5"/>' +
          '<circle cx="' + (cx + s / 2) + '" cy="' + (cy + s / 2) + '" r="' + (s * 0.36) + '" fill="#e04a3a" stroke="#222" stroke-width="1"/>';
      }
    }
    return svgWrap(cols * fw + (cols - 1) * gx + 4, rows * fh + (rows - 1) * gy + 4, '<g transform="translate(2,2)">' + body + '</g>', 'full ten frames');
  }
  reg('pv_frames', {
    label: 'Count the tens (ten frames, rods, flats)', grades: ['K', 'G1', 'G2', 'G3'], defaults: {},
    tiers: function (P) {
      var m = MODEL[P.model] ? P.model : 'frames', all = [{ lo: 1, hi: 3, simple: 1 }, { lo: 4, hi: 6, simple: 1 }, { lo: 7, hi: MODEL[m].max }];
      return makeable('pv_frames', all, P);
    },
    defaultTier: function () { return 1; },
    pick: function (r, t, P) {
      var m = MODEL[P.model] ? P.model : 'frames', u = P10(MODEL[m].k), hi = Math.min(t.hi, Math.floor(GMAX[P.grade] / u));
      if (hi < t.lo) throw new Error('pv_frames: too big for the grade');
      return { c: ri(r, t.lo, hi) };
    },
    build: function (v, P) {
      var m = MODEL[P.model] ? P.model : 'frames', k = MODEL[m].k, u = P10(k), c = v.c, val = c * u, word = PLACE[k], ask = P.ask || 'both';
      var pic = m === 'frames' ? framesPic(c) : K.blocks(val), frame, ans, prompt, steps = [];
      var thing = m === 'frames' ? 'full ten frame' : m === 'rods' ? 'rod' : 'flat';
      steps.push({ text: 'Each ' + thing + ' is 1 ' + PLACE1[k] + ': ' + fmt(u) + '.', change: '1 ' + PLACE1[k] + ' = ' + fmt(u), say: 'Point to each ' + thing + '.' });
      var seq = []; for (var i = 1; i <= c; i++) seq.push(fmt(i * u));
      if (ask === 'count') {
        prompt = 'How many? Count in ' + fmt(u) + 's.'; frame = ''; ans = [fmt(val)];
        steps.push({ text: 'Count in ' + fmt(u) + 's.', change: seq.join(', '), say: 'Count with me: ' + seq.join(', ') + '.' });
        steps.push({ text: 'The last number tells how many.', change: fmt(val), say: 'There are ' + fmt(val) + '.' });
      } else if (ask === 'tens') {
        prompt = 'How many ' + word + '?'; frame = '[] ' + word; ans = [String(c)];
        steps.push({ text: 'Count the ' + thing + 's.', change: c + ' ' + unitWord(k, c), say: (c === 1 ? 'There is ' : 'There are ') + c + ' ' + unitWord(k, c) + '.' });
      } else {
        prompt = 'How many ' + word + '? What number?';
        frame = P.q === 'there' ? 'There are [] ' + word + '. This is equal to [].' : '[] ' + word + ' = []';
        ans = [String(c), fmt(val)];
        steps.push({ text: 'Count the ' + thing + 's.', change: c + ' ' + unitWord(k, c), say: (c === 1 ? 'There is ' : 'There are ') + c + ' ' + unitWord(k, c) + '.' });
        steps.push({ text: 'Count in ' + fmt(u) + 's.', change: seq.join(', '), say: c + ' ' + unitWord(k, c) + ' is ' + fmt(val) + '.' });
        steps.push({ text: 'Write both numbers.', change: c + ', ' + fmt(val), say: c + ' ' + unitWord(k, c) + ' = ' + fmt(val) + '.' });
      }
      return { prompt: prompt, frame: frame, picture: pic, ans: ans, steps: steps,
        mistake: ask === 'tens' ? 'Writing ' + fmt(val) + ', the number, not how many ' + word + '.' : 'Counting in 1s: ' + c + ', not ' + fmt(val) + '.', meta: { c: c, max: val } };
    }
  }, true);

  // ======================================================================== num_next: the number after or before
  // params.dir 'after' | 'before'; params.form 'circle' (3 numbers to circle) or the written box
  function nextTiers(P) {
    // the number asked about (before: one more, so the bigger number of the pair sits in the same band)
    var all = [{ lo: 1, hi: 4, simple: 1 }, { lo: 5, hi: 9, simple: 1 }, { lo: 10, hi: 18, simple: 1 }, { lo: 21, hi: 98, simple: 1 }, { lo: 29, hi: 89, cross: 1 },
      { lo: 100, hi: 118, simple: 1 }, { lo: 99, hi: 109, cross: 1, big: 1 }];
    return makeable('num_next', all, P);
  }
  var NEXT_MAX = { PK: 40, K: 100, G1: 120 };
  reg('num_next', {
    label: 'The number after or before', grades: ['PK', 'K', 'G1'], defaults: {},
    tiers: nextTiers,
    defaultTier: function (P, list) { var lo = { PK: 10, K: 21, G1: 21 }[P.grade]; return firstAt(list, function (t) { return t.lo === lo; }); },
    pick: function (r, t, P) {
      var after = String(P.dir).toLowerCase() !== 'before', max = NEXT_MAX[P.grade];
      if (P.dir === 'both') {   // 16 comes after [] and before []: no ten crossed on either side, unless the tier crosses
        for (var tb = 0; tb < 300; tb++) {
          var nb = t.cross ? (t.big ? pick(r, [100, 110]) : 10 * ri(r, 3, 9)) : ri(r, Math.max(2, t.lo), t.hi);
          if (!t.cross && (nb % 10 === 0 || nb % 10 === 9) && nb >= 19) continue;
          if (nb + 1 > max || nb - 1 < 1) continue;
          return { n: nb, ctx: Math.floor(r() * 1e9) };
        }
        throw new Error('num_next: too big for the grade');
      }
      for (var tries = 0; tries < 300; tries++) {
        var n = ri(r, t.lo, t.hi) + (after ? 0 : 1);
        if (t.cross) { if (t.big) n = pick(r, after ? [99, 109] : [100, 110]); else n = after ? 10 * ri(r, 2, 8) + 9 : 10 * ri(r, 3, 9); }
        else if (after ? n % 10 === 9 && n >= 19 : n % 10 === 0 && n >= 20) continue;
        if (!after && n < 2) continue;
        var m = after ? n + 1 : n - 1;
        if (Math.max(n, m) > max) continue;
        return { n: n, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('num_next: too big for the grade');
    },
    build: function (v, P) {
      if (P.dir === 'both') {   // regen-80 round 7 (PK): 16 comes after [] and before [].
        var nb = v.n, stb = [
          { text: 'Find ' + fmt(nb) + ' on the track.', change: fmt(nb), say: 'Point to ' + fmt(nb) + '.' },
          { text: 'Count back 1: the number before.', change: fmt(nb - 1), say: fmt(nb) + ' comes after ' + fmt(nb - 1) + '.' },
          { text: 'Count on 1: the number after.', change: fmt(nb - 1) + ', ' + fmt(nb + 1), say: fmt(nb) + ' comes before ' + fmt(nb + 1) + '.' }];
        return { prompt: 'Write the missing numbers.', frame: fmt(nb) + ' comes after [] and before [].', picture: K.track([null, nb, null]), ans: [fmt(nb - 1), fmt(nb + 1)], steps: stb,
          mistake: fmt(nb + 1) + ' and ' + fmt(nb - 1) + ': after and before swapped.', meta: { n: nb, max: nb + 1 } };
      }
      var after = String(P.dir).toLowerCase() !== 'before', n = v.n, m = after ? n + 1 : n - 1, word = after ? 'after' : 'before';
      var cells = after ? [n - 1, n, null] : [null, n, n + 1];
      if (after && n - 1 < 0) cells = [n, null, null];
      var steps = [
        { text: 'Find ' + fmt(n) + ' on the track.', change: fmt(n), say: 'Point to ' + fmt(n) + '.' },
        { text: after ? 'After means 1 more.' : 'Before means 1 less.', change: fmt(n) + (after ? ' + 1' : ' − 1'), say: after ? 'Count on 1.' : 'Count back 1.' },
        { text: 'The number ' + word + ' ' + fmt(n) + ' is ' + fmt(m) + '.', change: fmt(m), say: 'The number ' + word + ' ' + fmt(n) + ' is ' + fmt(m) + '.' }];
      var out = { prompt: 'Write the number ' + word + ' ' + fmt(n) + '.', frame: (after ? 'After ' : 'Before ') + fmt(n) + ' is [].', picture: K.track(cells), ans: [fmt(m)], steps: steps,
        mistake: 'Writing ' + fmt(after ? n - 1 : n + 1) + ': counting the wrong way.', meta: { n: n, max: Math.max(n, m) } };
      if (P.form === 'circle') {
        var wrong = after ? [[n - 1, 'the number before, not after'], [n + 2, 'skipped a number']] : [[n + 1, 'the number after, not before'], [n - 2, 'skipped a number']];
        if (after && n % 10 === 9 && n >= 19 && n < 100) wrong[1] = [Number(String(Math.floor(n / 10)) + '10'), 'wrote ' + Math.floor(n / 10) + ' and then 10'];
        wrong = wrong.filter(function (x) { return x[0] >= 1; });
        if (wrong.length < 2) wrong.push(after ? [n + 3, 'skipped two numbers'] : [n + 2, 'counted on, not back']);
        var it = shuffle(K.mulberry(v.ctx || 1), [[m, '']].concat(wrong));
        out.prompt = 'Circle the number that comes ' + word + ' ' + fmt(n) + '.';
        out.frame = '';
        out.choices = { style: 'circle', items: it.map(function (x) { return fmt(x[0]); }), right: it.findIndex(function (x) { return x[0] === m; }), why: it.map(function (x) { return x[1]; }) };
        steps[2] = { text: 'The number ' + word + ' ' + fmt(n) + ' is ' + fmt(m) + '. Circle it.', change: 'circle ' + fmt(m), say: 'Circle ' + fmt(m) + '.' };
      }
      return out;
    }
  }, true);

  // ======================================================================== num_find: Circle 7. / Circle fourteen.
  // params.say 'num' (the numeral is said: Circle 7.) or 'word' (Circle fourteen.)
  reg('num_find', {
    label: 'Find the number: circle it', grades: ['PK', 'K'], defaults: {},
    tiers: function (P) {
      var all = P.say === 'word' ? [{ lo: 1, hi: 5, simple: 1 }, { lo: 6, hi: 10, simple: 1 }, { lo: 11, hi: 19 }, { lo: 20, hi: 90, tens: 1 }, { lo: 21, hi: 99 }]
        : [{ lo: 0, hi: 5, simple: 1 }, { lo: 6, hi: 10, simple: 1 }, { lo: 11, hi: 19 }, { lo: 21, hi: 99 }];
      return makeable('num_find', all, P);
    },
    defaultTier: function (P, list) { return P.grade === 'PK' ? 1 : Math.min(2, list.length - 2); },
    pick: function (r, t, P) {
      var max = P.grade === 'PK' ? 20 : 100;
      if (t.lo > max) throw new Error('num_find: too big for the grade');
      for (var tries = 0; tries < 200; tries++) {
        var n = t.tens ? 10 * ri(r, 2, 9) : ri(r, t.lo, Math.min(t.hi, max));
        if (n > max) continue;
        if (!t.tens && t.lo >= 21 && (n % 10 === 0 || n % 11 === 0)) continue;
        if (t.lo === 11 && n === 11) continue;
        return { n: n, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('num_find');
    },
    build: function (v, P) {
      var n = v.n, w = K.words(n), wrong;
      if (n >= 13 && n <= 19) wrong = [[Number(String(n).split('').reverse().join('')), 'digits swapped: ' + w + ' starts with the ' + (n % 10) + ' sound but the 1 comes first'], [n % 10, 'only the ' + (n % 10) + ' in ' + w]];
      else if (n >= 20 && n % 10 === 0) wrong = [[10 + n / 10, w + ' sounds like ' + K.words(10 + n / 10)], [n / 10, 'only the ' + (n / 10)]];
      else if (n >= 21) wrong = [[Number(String(n).split('').reverse().join('')), 'digits swapped'], [n + 10, 'the tens digit is 1 too big']];
      else wrong = [[n + 1, '1 more than ' + n], [n === 0 ? 2 : n - 1, n === 0 ? '2 more than 0' : '1 less than ' + n]];
      if (n === 12) wrong = [[21, 'digits swapped'], [2, 'only the 2 in twelve']];
      if (n === 11) wrong = [[1, 'only one 1'], [10, '1 less than 11']];
      wrong = wrong.filter(function (x) { return x[0] !== n && x[0] >= 1; });
      if (wrong.length < 2) wrong.push([n + 2, '2 more than ' + n]);
      var it = shuffle(K.mulberry(v.ctx || 1), [[n, '']].concat(wrong));
      var said = P.say === 'word' ? w : fmt(n);
      return {
        prompt: 'Circle ' + said + '.', frame: '', picture: '', ans: [fmt(n)],
        choices: { style: 'circle', items: it.map(function (x) { return fmt(x[0]); }), right: it.findIndex(function (x) { return x[0] === n; }), why: it.map(function (x) { return x[1]; }) },
        steps: [
          { text: P.say === 'word' ? 'Say the word: ' + w + '.' : 'Say the number: ' + w + '.', change: fmt(n), say: P.say === 'word' ? w + ' is ' + fmt(n) + '.' : 'Look at each number. Say it.' },
          { text: n >= 10 ? 'Check the digits in order.' : 'Find the one that matches.', change: n >= 10 ? String(n).split('').join(' then ') : fmt(n), say: n >= 10 ? 'The tens digit comes first.' : 'Find ' + fmt(n) + '.' },
          { text: 'Circle ' + fmt(n) + '.', change: 'circle ' + fmt(n), say: 'Circle ' + fmt(n) + '.' }],
        mistake: '', meta: { n: n, max: n }
      };
    }
  });

  // ======================================================================== cmp_most: the greatest or the smallest of 3 or 4
  // params.which 'greatest' | 'smallest'; params.form 'circle' (Circle the greatest number.) or 'list' (Which number is the
  // greatest? A, B, C, D)
  reg('cmp_most', {
    label: 'The greatest or the smallest number', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'], defaults: {},
    tiers: function (P) {
      var all = [{ D: 1, kd: 0, simple: 1 }];
      for (var D = 2; D <= 7; D++) { all.push({ D: D, kd: 0, simple: 1 }); all.push({ D: D, kd: 1 }); all.push({ D: D, kd: 2 }); }
      return makeable('cmp_most', all, P);
    },
    defaultTier: function (P, list) { var D = { K: 2, G1: 2, G2: 3, G3: 3, G4: 5, G5: 6 }[P.grade]; return firstAt(list, function (t) { return t.D === D && t.kd === 0; }); },
    // kd 0: different first digits; 1: one number has fewer digits but the biggest first digit; 2: all share the first digit
    pick: function (r, t, P) {
      var max = GMAX[P.grade] === 1000 ? 999 : GMAX[P.grade], count = P.form === 'list' ? 4 : 3, lo = t.D === 1 ? 1 : P10(t.D - 1), hi = Math.min(P10(t.D) - 1, max);
      if (P.grade === 'K' && t.D === 2 && t.kd === 1) hi = 20;   // K: 12, 7, 15 (numbers to 20)
      if (lo > hi || (t.kd && t.D < 2)) throw new Error('cmp_most: too big');
      for (var tries = 0; tries < 400; tries++) {
        var ns = [], lead = +String(randIn(r, lo, hi))[0];
        for (var i = 0; i < count; i++) {
          if (t.kd === 1 && i === 0) ns.push(randIn(r, Math.max(1, P10(t.D - 2)), P10(t.D - 1) - 1));
          else if (t.kd === 2) ns.push(Math.min(hi, lead * P10(t.D - 1) + ri(r, 0, P10(t.D - 1) - 1)));
          else ns.push(randIn(r, lo, hi));
        }
        if (new Set(ns).size !== count || ns.some(function (x) { return x < 1; })) continue;
        var firsts = ns.map(function (x) { return String(x)[0]; });
        if (t.kd === 0 && new Set(firsts).size !== count) continue;
        if (t.kd === 1 && !ns.slice(1).every(function (x) { return +String(x)[0] < +firsts[0]; })) continue;
        if (t.kd === 2 && t.D >= 3 && new Set(ns.map(function (x) { return String(x)[1]; })).size < 2) continue;
        return { ns: shuffle(r, ns), ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('cmp_most: no numbers');
    },
    build: function (v, P) {
      var great = P.which !== 'smallest', ns = v.ns, best = great ? Math.max.apply(null, ns) : Math.min.apply(null, ns), word = great ? 'greatest' : 'smallest';
      var D = nd(Math.max.apply(null, ns)), mixed = ns.some(function (x) { return nd(x) !== D; });
      var why = ns.map(function (x) {
        if (x === best) return '';
        if (nd(x) !== nd(best)) return great ? 'fewer digits, so it is less' : 'more digits, so it is greater';
        var a = String(x), b = String(best), j = 0; while (a[j] === b[j]) j++;
        return great ? 'compare the ' + PLACE[a.length - 1 - j] + ': ' + a[j] + ' is less than ' + b[j] : 'compare the ' + PLACE[a.length - 1 - j] + ': ' + a[j] + ' is greater than ' + b[j];
      });
      var steps = [];
      steps.push({ text: 'Count the digits in each number.', change: mixed ? 'not all the same' : 'all ' + D + (D === 1 ? ' digit' : ' digits'), say: mixed ? 'More digits means a greater number.' : 'They all have ' + D + (D === 1 ? ' digit.' : ' digits.') });
      if (D > 1) steps.push({ text: 'Compare the biggest place first.', change: ns.map(function (x) { return String(x)[0]; }).join(', '), say: 'Start with the ' + PLACE[D - 1] + '. If they match, go to the next place.' });
      steps.push({ text: 'The ' + word + ' is ' + fmt(best) + '.', change: fmt(best), say: fmt(best) + ' is the ' + word + ' number.' });
      var out = { prompt: 'Circle the ' + word + ' number.', frame: '', picture: '', ans: [fmt(best)], steps: steps, mistake: '', meta: { ns: ns, max: Math.max.apply(null, ns) } };
      if (P.form === 'list') {
        out.prompt = 'Which number is the ' + word + '?';
        out.choices = { items: ns.map(fmt), right: ns.indexOf(best), why: why };
        out.mistake = ns.filter(function (x) { return x !== best; }).map(function (x) { return fmt(x) + ': ' + why[ns.indexOf(x)]; }).join('; ') + '.';
        steps[steps.length - 1] = { text: 'The ' + word + ' is ' + fmt(best) + '.', change: fmt(best) + ' (' + 'ABCD'[ns.indexOf(best)] + ')', say: 'Circle ' + 'ABCD'[ns.indexOf(best)] + '.' };
      } else {
        out.choices = { style: 'circle', items: ns.map(fmt), right: ns.indexOf(best), why: why };
        steps[steps.length - 1] = { text: 'The ' + word + ' is ' + fmt(best) + '. Circle it.', change: 'circle ' + fmt(best), say: 'Circle ' + fmt(best) + '.' };
      }
      return out;
    }
  });

  // ======================================================================== tf_frame: ten frame statements
  // params.ask 'full' (Is the ten frame full? / params.q 'ten': Does the ten frame show 10?) or 'shows' (Noor says: "The ten
  // frame shows 7." True or False; params.yn 1 (the lesson asks Is Noor right?): Yes / No)
  function frameRow(n, frames) {
    var s = 30, fw = 5 * s, gap = 16, body = '';
    for (var f = 0; f < frames; f++) {
      var y0 = f * (2 * s + gap);
      for (var i = 0; i < 10; i++) {
        var cx = (i % 5) * s, cy = y0 + Math.floor(i / 5) * s;
        body += '<rect x="' + cx + '" y="' + cy + '" width="' + s + '" height="' + s + '" fill="#fff" stroke="#333" stroke-width="2"/>';
        if (f * 10 + i < n) body += '<circle cx="' + (cx + s / 2) + '" cy="' + (cy + s / 2) + '" r="' + (s * 0.36) + '" fill="#e04a3a" stroke="#222" stroke-width="1.2"/>';
      }
    }
    return svgWrap(fw + 4, frames * 2 * s + (frames - 1) * gap + 4, '<g transform="translate(2,2)">' + body + '</g>', frames > 1 ? 'ten frames' : 'ten frame');
  }
  reg('tf_frame', {
    label: 'Yes or No / True or False: a ten frame', grades: ['K', 'G1'], defaults: {},
    tiers: function (P) {
      if (P.ask === 'shows') return [{ lo: 1, hi: 5, f: 1, simple: 1 }, { lo: 6, hi: 10, f: 1, simple: 1 }, { lo: 11, hi: 20, f: 2 }];
      return [{ f: 1, simple: 1 }, { f: 2, simple: 1 }, { f: 3 }];
    },
    defaultTier: function () { return 1; },
    pick: function (r, t, P) {
      var truth = r() < 0.5, ctx = Math.floor(r() * 1e9);
      if (P.ask === 'shows') {
        var n = ri(r, t.lo, t.hi), c = n;
        if (!truth) { c = n + pick(r, [-1, 1]); if (c < 1 || c > 10 * t.f) c = n === t.lo ? n + 1 : n - 1; }
        return { n: n, c: c, f: t.f, ctx: ctx };
      }
      var full = 10 * t.f, m = truth ? full : full - ri(r, 1, Math.min(4, full - 1));
      return { n: m, f: t.f, ctx: ctx };
    },
    build: function (v, P) {
      var r = K.mulberry(v.ctx || 1), name = K.storyName(r), steps = [], prompt, frame = '', story = '', truth, items, mistake;
      var many = v.f > 1, fr = many ? (v.f === 2 ? 'both ten frames' : 'all ' + v.f + ' ten frames') : 'the ten frame';
      if (P.ask === 'shows') {
        truth = v.c === v.n;
        var yn = !!P.yn;
        items = yn ? ['Yes', 'No'] : ['True', 'False'];
        story = name + ' says:';
        frame = (many ? 'The ten frames show ' : 'The ten frame shows ') + v.c + '.';
        prompt = yn ? 'Is ' + name + ' right?' : 'True or False?';
        steps.push({ text: v.n > 5 ? (v.n >= 10 ? 'A full frame is 10.' : 'A full row is 5.') : 'Count the counters.', change: v.n >= 10 ? '10' : v.n > 5 ? '5 and ' + (v.n - 5) : String(v.n), say: v.n > 5 ? 'Count on from ' + (v.n >= 10 ? 10 : 5) + '.' : 'Touch each counter once.' });
        steps.push({ text: 'There are ' + v.n + ' counters.', change: String(v.n), say: 'The ten frame shows ' + v.n + ', not ' + (truth ? 'another number' : v.c) + '.' });
        mistake = truth ? 'Choosing ' + items[1] + ' without counting: there are ' + v.n + '.' : (v.c === v.n + 1 ? 'Counting one counter twice.' : 'Missing one counter.') + ' There are ' + v.n + '.';
      } else {
        var full = 10 * v.f;
        truth = v.n === full;
        items = ['Yes', 'No'];
        if (P.q === 'ten') prompt = many ? 'Do the ten frames show ' + full + '?' : 'Does the ten frame show 10?';
        else prompt = many ? 'Are ' + fr + ' full?' : 'Is the ten frame full?';
        steps.push({ text: 'Look for empty boxes.', change: truth ? 'no empty boxes' : (full - v.n) + ' empty', say: 'A full ten frame has a counter in every box.' });
        steps.push({ text: truth ? 'Every box has a counter.' : 'Some boxes are empty.', change: v.n + ' counters', say: truth ? 'It is full: ' + full + '.' : (full - v.n) + (full - v.n === 1 ? ' more makes ' : ' more make ') + full + '.' });
        mistake = truth ? 'Choosing No without checking every box.' : 'Not seeing the empty boxes: there are ' + v.n + ', not ' + full + '.';
      }
      var right = truth ? 0 : 1, why = ['', ''];
      why[1 - right] = mistake;
      steps.push({ text: 'So the answer is ' + items[right] + '.', change: items[right], say: 'Circle ' + items[right] + '.' });
      return { prompt: prompt, story: story, frame: frame, picture: frameRow(v.n, v.f), ans: [items[right]], choices: { items: items.slice(), right: right, why: why },
        steps: steps, mistake: mistake, meta: { n: v.n, max: Math.max(v.n, v.c || 0, 10 * v.f) } };
    }
  });

  // ======================================================================== round_range
  // A number rounds to 370 (nearest 10): params.ask 'both' (the smallest and the greatest whole numbers) or 'greatest'
  reg('round_range', {
    label: 'The smallest and greatest numbers that round to a number', grades: ['G4', 'G5'], defaults: {},
    tiers: function (P) {
      var p = Math.round(Math.log10(P.place || 10)), all = [];
      for (var D = p + 1; D <= 7; D++) { all.push({ D: D, x: 0, simple: 1 }); all.push({ D: D, x: 1 }); }
      return makeable('round_range', all, P);
    },
    defaultTier: function (P, list) { return Math.min(1, list.length - 2); },
    // x 1: the round number is a multiple of the next place too (rounds to 400 to the nearest 10: 395 to 404)
    pick: function (r, t, P) {
      var place = P.place || 10, max = GMAX[P.grade];
      for (var tries = 0; tries < 300; tries++) {
        var R0 = randIn(r, Math.max(1, P10(t.D - 1) / place), (P10(t.D) - 1) / place) * place;
        if (nd(R0) !== t.D) continue;
        var cross = R0 % (place * 10) === 0;
        if (cross !== !!t.x) continue;
        if (R0 === place) continue;                       // rounds to 100: the smallest has fewer digits
        if (R0 + place / 2 - 1 > max) continue;
        return { R: R0 };
      }
      throw new Error('round_range: too big for the grade');
    },
    build: function (v, P) {
      var place = P.place || 10, R = v.R, lo = R - place / 2, hi = R + place / 2 - 1, both = P.ask !== 'greatest', pl = PLACE[Math.round(Math.log10(place))];
      var steps = [
        { text: 'Halfway down is ' + fmt(lo) + '. It rounds up.', change: fmt(lo) + ' → ' + fmt(R), say: 'A number halfway rounds up, so ' + fmt(lo) + ' rounds to ' + fmt(R) + '.' },
        { text: 'Halfway up is ' + fmt(R + place / 2) + '. It rounds up past.', change: fmt(R + place / 2) + ' → ' + fmt(R + place), say: fmt(R + place / 2) + ' rounds to ' + fmt(R + place) + ', so stop 1 before it.' },
        { text: both ? 'Smallest ' + fmt(lo) + ', greatest ' + fmt(hi) + '.' : 'The greatest is ' + fmt(hi) + '.', change: both ? fmt(lo) + ', ' + fmt(hi) : fmt(hi), say: 'From ' + fmt(lo) + ' to ' + fmt(hi) + ' all round to ' + fmt(R) + '.' }];
      return {
        prompt: both ? 'A number rounds to ' + fmt(R) + ' to the nearest ' + fmt(place) + '. What are the smallest and the greatest whole numbers it can be?'
          : 'Find the greatest whole number that rounds to ' + fmt(R) + ' to the nearest ' + fmt(place) + '.',
        frame: both ? 'Smallest: []  Greatest: []' : 'Greatest: []', picture: '', ans: both ? [fmt(lo), fmt(hi)] : [fmt(hi)], steps: steps,
        mistake: 'Writing ' + fmt(R + place / 2) + ' for the greatest: halfway rounds up, to ' + fmt(R + place) + '. Look at the ' + PLACE[Math.round(Math.log10(place)) - 1] + ', not the ' + pl + '.',
        meta: { R: R, max: hi }
      };
    }
  }, true);

  // ======================================================================== pv_times: 600 is [] times 60.
  // params.q 'size' (430 is [] times the size of 43.) or the digits form (Compare the 6 in 600 and the 6 in 60.)
  reg('pv_times', {
    label: 'How many times the size (×10, ×100)', grades: ['G4', 'G5'], defaults: {},
    tiers: function (P) {
      var all = [{ p: 1, D: 2, simple: 1 }, { p: 1, D: 3, simple: 1 }, { p: 1, D: 4, simple: 1 }, { p: 2, D: 3 }, { p: 2, D: 4 }, { p: 2, D: 5 }, { p: 3, D: 4 }, { p: 3, D: 6 }];
      return makeable('pv_times', all, P);
    },
    defaultTier: function (P, list) { return Math.min(1, list.length - 2); },
    pick: function (r, t, P) {
      var max = GMAX[P.grade];
      for (var tries = 0; tries < 300; tries++) {
        var small, big;
        if (P.q === 'size') { small = randIn(r, P10(t.D - t.p - 1), P10(t.D - t.p) - 1); if (small % 10 === 0 || small < 2) continue; }
        else small = ri(r, 1, 9) * P10(t.D - t.p - 1);
        big = small * P10(t.p);
        if (big > max || nd(big) !== t.D) continue;
        if (small === P10(t.p) || big === P10(t.p)) continue;   // 100 is [] times 10: the answer would be on the page
        return { small: small, big: big, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('pv_times: too big for the grade');
    },
    build: function (v, P) {
      var t = Math.round(Math.log10(v.big / v.small)), f = P10(t), size = P.q === 'size', d = String(v.small)[0];
      var steps = [
        { text: 'Compare the places.', change: size ? fmt(v.small) + ' → ' + fmt(v.big) : 'the ' + d + ' is ' + t + (t === 1 ? ' place' : ' places') + ' to the left', say: size ? 'Each digit is ' + t + (t === 1 ? ' place' : ' places') + ' to the left.' : 'The ' + d + ' moved ' + t + (t === 1 ? ' place' : ' places') + ' to the left.' },
        { text: 'Each place to the left is 10 times the size.', change: t === 1 ? '× 10' : Array(t).fill('× 10').join(', '), say: 'One place to the left is 10 times the size.' },
        { text: fmt(v.big) + ' is ' + fmt(f) + ' times ' + fmt(v.small) + '.', change: fmt(f), say: fmt(v.small) + ' × ' + fmt(f) + ' = ' + fmt(v.big) + '.' }];
      return {
        prompt: size ? 'Complete.' : 'Compare the ' + d + ' in ' + fmt(v.big) + ' and the ' + d + ' in ' + fmt(v.small) + '.',
        frame: size ? fmt(v.big) + ' is [] times the size of ' + fmt(v.small) + '.' : fmt(v.big) + ' is [] times ' + fmt(v.small) + '.',
        picture: '', ans: [fmt(f)], steps: steps,
        mistake: t > 1 ? 'Writing 10: each place is 10 times, and there are ' + t + ' places.' : 'Writing ' + fmt(v.big - v.small) + ', the difference, not how many times.',
        meta: { max: v.big }
      };
    }
  }, true);

  // ======================================================================== pv_commas: Write the number with commas.
  reg('pv_commas', {
    label: 'Write the number with commas', grades: ['G4', 'G5'], defaults: {},
    tiers: function (P) {
      var all = [{ D: 4, simple: 1 }, { D: 5, simple: 1 }, { D: 6, simple: 1 }, { D: 6, z: 1 }, { D: 7, simple: 1 }, { D: 7, z: 1 }];
      return makeable('pv_commas', all, P);
    },
    defaultTier: function (P) { return P.grade === 'G4' ? 1 : 2; },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 300; tries++) {
        var n = randIn(r, P10(t.D - 1), Math.min(P10(t.D) - 1, GMAX[P.grade]));
        var zs = (String(n).match(/0/g) || []).length;
        if (t.z ? zs < 2 : zs > 1) continue;
        return { n: n };
      }
      throw new Error('pv_commas: too big for the grade');
    },
    build: function (v) {
      var s = String(v.n), f = fmt(v.n), groups = f.split(',');
      return {
        prompt: 'Write the number with commas.', frame: s + ' = []', picture: '', ans: [f], leak: 'joined',
        steps: [
          { text: 'Start at the ones. Count 3 digits.', change: groups[groups.length - 1], say: 'Count from the right: ones, tens, hundreds.' },
          { text: 'Put a comma. Count 3 more.', change: groups.slice(-2).join(','), say: 'A comma after every 3 digits, from the right.' },
          { text: 'Write the number with its commas.', change: f, say: 'The number is ' + K.words(v.n) + '.' }],
        // 876,031: 3 digits from the left is right too; there the mistake is a comma after 2 digits
        mistake: s.length === 6 ? 'Putting the comma after 2 digits: ' + s.slice(0, 2) + ',' + s.slice(2) + '. Count 3 from the right.'
          : 'Counting the 3 digits from the left: ' + s.slice(0, 3) + ',' + s.slice(3) + '. Count from the right.', meta: { n: v.n, max: v.n }
      };
    }
  }, true);

  // ======================================================================== pv_inwords: Write 83 in words.
  // The answer is written on a line (regen.js lineAnswer): the usual way first, then the same words without the commas
  // between the groups (four hundred eighty-one thousand three hundred eighty-four) when the number has them.
  // The picture splits the number the way the lessons do: 83 = 80 and 3; 481,384 = 481,000 and 384 (none for 1 to 20,
  // the tens and the hundreds).
  function wordsSplit(n) {
    if (n >= 1000) {
      var out = [], g = [1000000, 1000, 1];
      g.forEach(function (u) { var q = Math.floor(n / u) % 1000; if (q) out.push(q * u); });
      return out.length > 1 ? out : null;
    }
    if (n > 20 && n < 100 && n % 10) return [n - n % 10, n % 10];
    return null;
  }
  function splitPic(n, parts) {
    var FS = 30, wOf = function (s) { var w = 0; for (var i = 0; i < s.length; i++) w += s[i] === ',' ? 0.32 : 0.62; return Math.ceil(w * FS + 34); };
    var cw = parts.map(function (x) { return Math.max(96, wOf(fmt(x))); }), gap = 26, W = cw.reduce(function (a, b) { return a + b; }, 0) + gap * (parts.length - 1);
    var tw = Math.max(120, wOf(fmt(n))), Wall = Math.max(W, tw) + 8, F = ' font-family="Andika,sans-serif" font-weight="700" font-size="' + FS + '" text-anchor="middle"';
    var tx = (Wall - tw) / 2, body = '<rect x="' + tx + '" y="4" width="' + tw + '" height="56" rx="8" fill="#eef4fb" stroke="#222" stroke-width="2.5"/>' +
      '<text x="' + Wall / 2 + '" y="43"' + F + '>' + fmt(n) + '</text>';
    var x = (Wall - W) / 2;
    parts.forEach(function (p, i) {
      var cx = x + cw[i] / 2;
      body += '<line x1="' + Wall / 2 + '" y1="60" x2="' + cx + '" y2="110" stroke="#222" stroke-width="2.5"/>' +
        '<rect x="' + x + '" y="110" width="' + cw[i] + '" height="56" rx="8" fill="#fff" stroke="#222" stroke-width="2.5"/>' +
        '<text x="' + cx + '" y="149"' + F + '>' + fmt(p) + '</text>';
      x += cw[i] + gap;
    });
    return svgWrap(Wall, 170, body, 'part-whole model');
  }
  reg('pv_inwords', {
    label: 'Write the number in words', grades: ['G1', 'G2', 'G3', 'G4', 'G5'], defaults: {},
    // params.kind 'dec' (the lesson writes a ten: 70) sizes the lesson problem among the tens; 'n' among the rest
    kindParam: 'kind',
    tiers: function (P) {
      // 1 to 9; the teens; the tens (20, 30 ...); 21 to 99; 3 digits (no 0 inside, then a 0); 4, 5, 6, 7 digits the same
      var all = [{ D: 1, simple: 1, kind: 'n' }, { D: 2, teen: 1, simple: 1, kind: 'n' }, { D: 2, dec: 1, simple: 1, kind: 'dec' }, { D: 2, simple: 1, kind: 'n' }];
      for (var D = 3; D <= 7; D++) { all.push({ D: D, simple: 1, kind: 'n' }); all.push({ D: D, z: 1, kind: 'n' }); }
      return makeable('pv_inwords', all, P);
    },
    defaultTier: function (P, list) {
      var D = { G1: 2, G2: 3, G3: 3, G4: 6, G5: 7 }[P.grade];
      return firstAt(list, function (t) { return t.D === D && !t.teen && !t.dec && !t.z; });
    },
    pick: function (r, t, P) {
      var max = GMAX[P.grade];
      for (var tries = 0; tries < 300; tries++) {
        var n;
        if (t.D === 1) n = ri(r, 1, 9);
        else if (t.teen) n = ri(r, 11, 19);
        else if (t.dec) n = 10 * ri(r, 2, 9);
        else if (t.D === 2) { n = ri(r, 21, 99); if (n % 10 === 0) continue; }
        else {
          n = randIn(r, P10(t.D - 1), Math.min(P10(t.D) - 1, max));
          var z = /0/.test(String(n).slice(1));
          if (!!t.z !== z) continue;
          if (t.z && /^\d0+$/.test(String(n))) continue;   // 300, 5,000: one word group, too plain for this step
        }
        if (n > max) continue;
        return { n: n };
      }
      throw new Error('pv_inwords: too big for the grade');
    },
    build: function (v) {
      var n = v.n, w = K.words(n), parts = wordsSplit(n), steps = [], mistake;
      if (n < 10) {
        steps.push({ text: 'Say the number: ' + w + '.', change: w, say: 'Point and say ' + w + '.' });
        steps.push({ text: 'Write the word.', change: w, say: n + ' is written ' + w + '.' });
        mistake = 'Writing the digit ' + n + ', not the word.';
      } else if (n < 20) {
        steps.push({ text: n + ' is 1 ten and ' + (n - 10) + ' ' + unitWord(0, n - 10) + '.', change: '1 ten, ' + (n - 10) + ' ' + unitWord(0, n - 10), say: n + ' is a teen number.' });
        steps.push({ text: 'Write the teen word.', change: w, say: n + ' is written ' + w + '.' });
        mistake = 'Writing ten-' + K.words(n - 10) + ': ' + n + ' has its own word.';
      } else if (n < 100) {
        var t = Math.floor(n / 10), o = n % 10;
        steps.push({ text: t + ' tens is ' + K.words(10 * t) + '.', change: K.words(10 * t), say: n + ' is ' + t + ' tens' + (o ? ' and ' + o + ' ' + unitWord(0, o) + '.' : '.') });
        if (o) steps.push({ text: o + ' ' + unitWord(0, o) + ' is ' + K.words(o) + '.', change: K.words(o), say: 'Then the ones.' });
        steps.push({ text: o ? 'Join them with a hyphen.' : 'Write the word.', change: w, say: n + ' is written ' + w + '.' });
        mistake = o ? K.words(t) + '-' + K.words(o) + ' = the tens said as ones.' : 'Writing ' + K.words(t) + ': the tens said as ones.';
      } else if (n < 1000) {
        var h = Math.floor(n / 100), rest = n % 100;
        steps.push({ text: h + ' ' + unitWord(2, h) + ' is ' + K.words(100 * h) + '.', change: K.words(100 * h), say: 'Start with the hundreds.' });
        if (rest) steps.push({ text: rest + ' is ' + K.words(rest) + '.', change: K.words(rest), say: 'Then the tens and ones.' });
        steps.push({ text: 'Write the words in order.', change: w, say: fmt(n) + ' is written ' + w + '.' });
        mistake = /0/.test(String(n).slice(1)) ? 'Saying zero for the empty place.' : 'Saying the digits one by one.';
      } else {
        var gs = fmt(n).split(','), names = gs.length === 3 ? ['million', 'thousand', ''] : ['thousand', ''];
        gs.forEach(function (g, i) {
          var q = Number(g);
          if (!q) return;
          steps.push({ text: 'Read ' + g + (names[i] ? ', then say ' + names[i] : '') + '.', change: K.words(q) + (names[i] ? ' ' + names[i] : ''), say: names[i] ? 'The comma says ' + names[i] + '.' : 'Then the last 3 digits.' });
        });
        steps.push({ text: 'Write the words in order.', change: w, say: fmt(n) + ' is written ' + w + '.' });
        mistake = 'Saying the digits one by one, or leaving out the word thousand.';
      }
      var accept = [w];
      if (w.indexOf(',') >= 0) accept.push(w.replace(/,/g, ''));
      return {
        prompt: 'Write ' + fmt(n) + ' in words.', picture: parts ? splitPic(n, parts) : '', ans: [w], line: accept,
        steps: steps, mistake: mistake, meta: { n: n, max: n }
      };
    }
  });

  // ======================================================================== pv_multtens: Find 3 × 40. (use the fact, then tens)
  // The G4 lesson's three lines: the fact, the same fact in tens (or hundreds), the answer.
  //   params.form  'ot'  3 × 4 = []  /  3 × 4 tens = [] tens  /  3 × 40 = []
  //                'to'  6 × 4 = []  /  6 tens × 4 = [] tens  /  60 × 4 = []
  //                'tt'  9 × 5 = []  /  9 tens × 5 tens = [] hundreds  /  90 × 50 = []
  //                'td'  8 ÷ 4 = []  /  8 tens ÷ 4 = [] tens  /  80 ÷ 4 = []
  //                'hd'  24 ÷ 6 = []  /  24 hundreds ÷ 6 = [] hundreds  /  2,400 ÷ 6 = []
  //                'dt'  48 ÷ 8 = []  /  480 tens ÷ 8 tens = []  /  4,800 ÷ 80 = []
  //   params.fill 1: the first two lines are filled in (only the answer is a box); params.short 1: no fact line
  // Tiers are the size of the fact (products to 10, 11 to 20, 21 to 99 with factors to 9, then the 11s and 12s), so
  // meta.max is the fact's product (the lesson problem is sized by it, not by the tens).
  var MT_FORMS = { ot: 1, to: 1, tt: 1, td: 1, hd: 1, dt: 1 };
  reg('pv_multtens', {
    label: 'Multiply and divide with tens: use the fact', grades: ['G4', 'G5'], defaults: {},
    tiers: function (P) {
      var all = [{ lo: 4, hi: 10, simple: 1 }, { lo: 11, hi: 20, simple: 1 }, { lo: 21, hi: 99, simple: 1 }, { lo: 100, hi: 144, big: 1, simple: 1 }];
      return makeable('pv_multtens', all, P);
    },
    defaultTier: function () { return 2; },
    pick: function (r, t, P) {
      var form = MT_FORMS[P.form] ? P.form : 'ot';
      for (var tries = 0; tries < 400; tries++) {
        var a = t.big ? pick(r, [11, 12]) : ri(r, 2, 9), b = t.big ? ri(r, 9, 12) : ri(r, 2, 9);
        if (b === 10) continue;
        if (r() < 0.5) { var x = a; a = b; b = x; }
        var f = a * b;
        if (f < t.lo || f > t.hi) continue;
        if ((form === 'td' || form === 'hd' || form === 'dt') && a === b) continue;   // the quotient must not be on the page
        return { a: a, b: b };
      }
      throw new Error('pv_multtens: no fact');
    },
    build: function (v, P) {
      var form = MT_FORMS[P.form] ? P.form : 'ot', a = v.a, b = v.b, f = a * b, L, ans, prompt, steps, mistake, big, unit;
      if (form === 'ot' || form === 'to' || form === 'tt') {
        var A = form === 'to' || form === 'tt' ? a * 10 : a, B = form === 'to' ? b : b * 10, res = A * B;
        unit = form === 'tt' ? 'hundreds' : 'tens';
        var mid = form === 'ot' ? a + ' × ' + b + ' tens' : form === 'to' ? a + ' tens × ' + b : a + ' tens × ' + b + ' tens';
        L = [[a + ' × ' + b + ' = ', f, ''], [mid + ' = ', f, ' ' + unit], [fmt(A) + ' × ' + fmt(B) + ' = ', res, '']];
        prompt = 'Find ' + fmt(A) + ' × ' + fmt(B) + '.'; big = res;
        steps = [{ text: 'Use the fact: ' + a + ' × ' + b + ' = ' + f + '.', change: String(f), say: 'Say the times table fact.' },
          { text: mid + ' is ' + f + ' ' + unit + '.', change: f + ' ' + unit, say: form === 'tt' ? 'Tens times tens make hundreds.' : 'The same fact, in tens.' },
          { text: f + ' ' + unit + ' is ' + fmt(res) + '.', change: fmt(res), say: fmt(A) + ' × ' + fmt(B) + ' = ' + fmt(res) + '.' }];
        mistake = form === 'tt' ? fmt(f * 10) + ' = only one 0: tens times tens make hundreds.' : fmt(f) + ' = the fact only; the tens were left out.';
      } else {
        var c = f, q = b;   // c ÷ a = q
        if (form === 'td') {
          L = [[c + ' ÷ ' + a + ' = ', q, ''], [c + ' tens ÷ ' + a + ' = ', q, ' tens'], [fmt(c * 10) + ' ÷ ' + a + ' = ', q * 10, '']];
          prompt = 'Find ' + fmt(c * 10) + ' ÷ ' + a + '.'; big = q * 10; unit = 'tens';
        } else if (form === 'hd') {
          L = [[c + ' ÷ ' + a + ' = ', q, ''], [c + ' hundreds ÷ ' + a + ' = ', q, ' hundreds'], [fmt(c * 100) + ' ÷ ' + a + ' = ', q * 100, '']];
          prompt = 'Find ' + fmt(c * 100) + ' ÷ ' + a + '.'; big = q * 100; unit = 'hundreds';
        } else {
          L = [[c + ' ÷ ' + a + ' = ', q, ''], [fmt(c * 10) + ' tens ÷ ' + a + ' tens = ', q * 10, ''], [fmt(c * 100) + ' ÷ ' + (a * 10) + ' = ', q * 10, '']];
          prompt = 'Find ' + fmt(c * 100) + ' ÷ ' + (a * 10) + '.'; big = q * 10; unit = 'tens';
        }
        var last = L[2];
        steps = [{ text: 'Use the fact: ' + c + ' ÷ ' + a + ' = ' + q + '.', change: String(q), say: 'Which times table fact helps?' },
          form === 'dt' ? { text: fmt(c * 10) + ' tens ÷ ' + a + ' tens = ' + fmt(q * 10) + '.', change: fmt(q * 10), say: 'Make both numbers tens.' }
            : { text: c + ' ' + unit + ' ÷ ' + a + ' = ' + q + ' ' + unit + '.', change: q + ' ' + unit, say: 'The same fact, in ' + unit + '.' },
          { text: 'So ' + last[0] + fmt(last[1]) + '.', change: fmt(last[1]), say: 'Check: ' + fmt(last[1]) + ' × ' + last[0].split(' ÷ ')[1].replace(' = ', '') + ' = ' + last[0].split(' ÷ ')[0] + '.' }];
        mistake = form === 'dt' ? fmt(q * 100) + ' = divided by ' + a + ', not ' + (a * 10) + '.' : fmt(q) + ' = the fact only; the ' + unit + ' were left out.';
      }
      if (P.short && form !== 'dt') { L = L.slice(1); steps = steps.slice(1); }
      var frameLines, out;
      if (P.fill) {
        frameLines = L.map(function (x, i) { return x[0] + (i < L.length - 1 ? fmt(x[1]) + x[2] : '[]' + x[2]); });
        out = [fmt(L[L.length - 1][1])];
      } else {
        frameLines = L.map(function (x) { return x[0] + '[]' + x[2]; });
        out = L.map(function (x) { return fmt(x[1]); });
      }
      return { prompt: prompt, frame: frameLines.join('\n'), picture: '', ans: out, steps: steps, mistake: mistake, meta: { a: a, b: b, max: f, big: big } };
    }
  }, true);

  // ======================================================================== ml_now: 1 more or 1 less, how many now?
  // The PK and K picture problems: the things in ten frames (five frames in PK up to 5) and 1 more beside them in a dashed
  // ring, or 1 crossed out (taken away). The words are the lesson's own (params.q):
  //   'pk'    3 ducks. 1 more. How many now? / 5 apples. 1 is taken away. How many now?
  //   'there' There are 4 cubes. Add 1 more cube. How many now? | 1 more than 4 is [].
  //   'take'  Take 1 cube away. How many now? | 1 less than 7 is [].
  //   'cnt'   17 counters. Add 1 more. How many now? | 1 more: [] / 22 counters. Take 1 away. How many now? | 1 less: []
  // params.dir 'more' | 'less'; params.obj the lesson's things (a lesson picture kind, else counters); params.form 'circle'.
  var NOW_OBJ = {};
  ['apple', 'orange', 'banana', 'strawberry', 'date', 'cookie', 'sweet', 'fish', 'frog', 'duck', 'chick', 'bird', 'camel', 'sheep', 'cow', 'shell',
    'car', 'ball', 'balloon', 'star', 'flower', 'beanbag', 'cube', 'counter'].forEach(function (k) { NOW_OBJ[k] = k; NOW_OBJ[Regen.objNoun(k, 2)] = k; });
  function nowKind(P) { return NOW_OBJ[String(P.obj || '').toLowerCase()] || 'counter'; }
  function nowPic(n, kind, less, five) {
    var s = 46, per = five ? 5 : 10, frames = Math.max(1, Math.ceil(n / per)), fh = (per === 5 ? 1 : 2) * s, gap = 16, body = '';
    for (var f = 0; f < frames; f++) {
      var y0 = 2 + f * (fh + gap);
      for (var i = 0; i < per; i++) {
        var cx = 2 + (i % 5) * s, cy = y0 + Math.floor(i / 5) * s, k = f * per + i;
        body += '<rect x="' + cx + '" y="' + cy + '" width="' + s + '" height="' + s + '" fill="#fff" stroke="#333" stroke-width="2"/>';
        if (k < n) {
          var o = Regen.drawObj(kind, cx + s / 2, cy + s / 2, s);
          if (less && k === n - 1) body += '<g data-off="1">' + o + '<line x1="' + (cx + 6) + '" y1="' + (cy + 6) + '" x2="' + (cx + s - 6) + '" y2="' + (cy + s - 6) + '" stroke="#111" stroke-width="5" stroke-linecap="round"/>' +
            '<line x1="' + (cx + s - 6) + '" y1="' + (cy + 6) + '" x2="' + (cx + 6) + '" y2="' + (cy + s - 6) + '" stroke="#111" stroke-width="5" stroke-linecap="round"/></g>';
          else body += o;
        }
      }
    }
    var W = 5 * s + 4, H = frames * fh + (frames - 1) * gap + 4;
    if (!less) {
      var ex = W + 30, ey = Math.min(H, fh + 4) / 2;
      body += '<circle cx="' + (ex + s / 2 + 6) + '" cy="' + ey + '" r="' + (s / 2 + 8) + '" fill="#fffbe6" stroke="#1F4E8C" stroke-width="2.5" stroke-dasharray="6 5"/>' +
        '<g data-more="1">' + Regen.drawObj(kind, ex + s / 2 + 6, ey, s) + '</g>';
      W = ex + s + 22;
    }
    return svgWrap(W, Math.max(H, s + 24), body, 'ten frame');
  }
  reg('ml_now', {
    label: '1 more or 1 less: how many now?', grades: ['PK', 'K'], defaults: {},
    tiers: function (P) {
      // by the bigger number of the two (meta.max): to 5; 6 to 9; across 10 (9 and 1 more, 10 and 1 less); 12 to 19;
      // across 20; 22 to 29; across 30
      var all = [{ lo: 1, hi: 5, simple: 1 }, { lo: 6, hi: 9, simple: 1 }, { x: 10 }, { lo: 12, hi: 19, simple: 1 }, { x: 20 }, { lo: 22, hi: 29, simple: 1 }, { x: 30 }];
      return makeable('ml_now', all, P);
    },
    defaultTier: function (P) { return P.grade === 'PK' ? 1 : 3; },
    pick: function (r, t, P) {
      var more = P.dir !== 'less', n;
      if (t.x) n = more ? t.x - 1 : t.x;
      else if (more) n = ri(r, Math.max(1, t.lo - 1), t.hi - 1);
      else n = t.lo === 1 ? pick(r, [1, 3, 4, 5]) : ri(r, t.lo, t.hi);   // 1 is on the page (1 less): the answer may not be 1
      var top = more ? n + 1 : n;
      if (top > (P.grade === 'PK' ? 20 : 30)) throw new Error('ml_now: too big for the grade');
      return { n: n, ctx: Math.floor(r() * 1e9) };
    },
    build: function (v, P) {
      var more = P.dir !== 'less', n = v.n, m = more ? n + 1 : n - 1, kind = nowKind(P), q = P.q || 'pk';
      var many = Regen.objNoun(kind, n), one = Regen.objNoun(kind, 1), five = P.grade === 'PK' && Math.max(n, m) <= 5;
      var prompt, frame = '', word = more ? 'more' : 'less';
      if (q === 'there') { prompt = (n === 1 ? 'There is 1 ' : 'There are ' + n + ' ') + many + '. ' + (more ? 'Add 1 more ' + one + '.' : 'Take 1 ' + one + ' away.') + ' How many now?'; frame = '1 ' + word + ' than ' + n + ' is [].'; }
      else if (q === 'take') { prompt = more ? 'Add 1 more ' + one + '. How many now?' : 'Take 1 ' + one + ' away. How many now?'; frame = '1 ' + word + ' than ' + n + ' is [].'; }
      else if (q === 'cnt') { prompt = n + ' ' + many + '. ' + (more ? 'Add 1 more.' : 'Take 1 away.') + ' How many now?'; frame = '1 ' + word + ': []'; }
      else if (q === 'away' && !more) {   // round 4: 1 fish swims away. How many fish now?
        var verb = { fish: 'swims away', car: 'drives away', bird: 'flies away', duck: 'flies away', chick: 'runs away', frog: 'hops away', ball: 'rolls away' }[kind] || 'is taken away';
        prompt = '1 ' + one + ' ' + verb + '. How many ' + Regen.objNoun(kind, 2) + ' now?';
      }
      else prompt = n + ' ' + many + '. ' + (more ? '1 more.' : '1 is taken away.') + ' How many now?';
      var steps = [{ text: 'Count the ' + many + ': ' + n + '.', change: String(n), say: 'Touch and count. There are ' + n + '.' },
        more ? { text: '1 more: count on 1.', change: n + ', ' + m, say: n + ', then ' + m + '.' } : { text: '1 is taken away: count back 1.', change: n + ', ' + m, say: n + ', then back to ' + m + '.' },
        { text: '1 ' + word + ' than ' + n + ' is ' + m + '.', change: String(m), say: 'There are ' + m + ' now.' }];
      var out = { prompt: prompt, frame: frame, picture: nowPic(n, kind, !more, five), ans: [String(m)], steps: steps,
        mistake: String(more ? n - 1 : n + 1) + ' = counted the wrong way.', meta: { n: n, max: Math.max(n, m) } };
      if (P.form === 'circle') {
        var wrong = [[n, 'nothing added or taken away'], [more ? n + 2 : n - 2, 'counted on or back 2']].filter(function (x) { return x[0] >= 0 && x[0] !== m; });
        if (wrong.length < 2) wrong.push([more ? n - 1 : n + 1, 'counted the wrong way']);
        var it = shuffle(K.mulberry(v.ctx || 1), [[m, '']].concat(wrong));
        out.prompt += ' Circle the number.'; out.frame = '';
        out.choices = { style: 'circle', items: it.map(function (x) { return String(x[0]); }), right: it.findIndex(function (x) { return x[0] === m; }), why: it.map(function (x) { return x[1]; }) };
        steps[2] = { text: '1 ' + word + ' than ' + n + ' is ' + m + '. Circle it.', change: 'circle ' + m, say: 'Circle ' + m + '.' };
      }
      return out;
    }
  }, true);

  // ======================================================================== nl_interval: Find the value of each interval.
  // A number line with only its two ends labelled and equal intervals. params.ask 'worth' (each interval is worth [])
  // or 'count' (count the intervals); params.q the lesson's words:
  //   'find'     Find the value of each interval. | Each interval is worth [].
  //   'complete' Complete. | Each interval is [].
  //   'words'    This line goes from 0 to 50 with 5 intervals. What is each interval worth? | Each interval is worth [].
  //   'parts'    A line from 0 to 10,000,000 has 5 equal parts. Find the value of each interval. | Each interval is worth [].
  var NL_CAP = { G1: 100, G2: 1000, G3: 1000, G4: 1000000, G5: 10000000 };
  // the line's end is past lo and at most end, so each tier is a bigger line than the one before (off: it does not start at 0)
  var NL_TIERS = [
    { w: [1, 2], k: [5, 10], lo: 0, end: 20, simple: 1 },
    { w: [5, 10, 20, 25], k: [4, 5, 10], lo: 20, end: 100, simple: 1 },
    { w: [2, 5, 10], k: [4, 5, 10], lo: 20, end: 100, off: 1 },
    { w: [25, 50, 100], k: [4, 5, 10], lo: 100, end: 1000, simple: 1 },
    { w: [10, 20, 50], k: [5, 10], lo: 100, end: 1000, off: 1 },
    { w: [10000, 20000, 50000, 100000], k: [5, 10], lo: 1000, end: 1000000, simple: 1 },
    { w: [25000, 250000, 50000], k: [4, 10], lo: 1000, end: 1000000, off: 1 },
    { w: [500000, 1000000, 2000000], k: [5, 10], lo: 1000000, end: 10000000, simple: 1 },
    { w: [250000, 1250000, 500000], k: [4, 8], lo: 1000000, end: 10000000, off: 1 }];
  reg('nl_interval', {
    label: 'Number line: the value of each interval', grades: ['G1', 'G2', 'G3', 'G4', 'G5'], defaults: {},
    tiers: function (P) { return makeable('nl_interval', NL_TIERS, P); },
    // params.end / params.off (round 4, the label ask): the lesson's own line (a G2 line to 100, a line that does not start at 0)
    defaultTier: function (P, list) { var e = P.end || { G1: 100, G2: 1000, G3: 1000, G4: 1000000, G5: 10000000 }[P.grade]; return firstAt(list, function (t) { return t.end === e && !t.off === !P.off; }); },
    pick: function (r, t, P) {
      var cap = NL_CAP[P.grade], count = P.ask === 'count';
      if (t.end > cap) throw new Error('nl_interval: too big for the grade');
      for (var tries = 0; tries < 300; tries++) {
        var w = pick(r, t.w), k = count ? pick(r, [4, 5, 6, 8, 10]) : pick(r, t.k), len = w * k, start = 0;
        if (t.off && (P.q === 'words' || P.q === 'parts')) throw new Error('nl_interval: these words start at 0');
        if (t.off) { var room = Math.floor((t.end - len) / len); if (room < 1) continue; start = len * ri(r, 1, Math.min(room, 6)); }
        var end = start + len, ans = count ? k : w;
        if (end > t.end || end <= t.lo) continue;
        if (ans === start || ans === end || (count && k < 4)) continue;
        if (P.ask === 'label') {
          // the marks to label: 2 or 3 inside marks (params.nb), lettered A, B, C on the line
          var nb = Math.min(P.nb || 3, k - 1);
          if (k < 3) continue;
          var inside = []; for (var j = 1; j < k; j++) inside.push(j);
          var mk = shuffle(r, inside).slice(0, nb).sort(function (x, y) { return x - y; });
          // "1. Write ... 2. Complete.": the step numbers 1 and 2 are on the page, so no answer may be 1 or 2
          if (/^steps/.test(P.q || '') && (w <= 2 || start + mk[0] * w <= 2)) continue;
          return { start: start, w: w, k: k, marks: mk };
        }
        return { start: start, w: w, k: k };
      }
      throw new Error('nl_interval: no line');
    },
    build: function (v, P) {
      var start = v.start, w = v.w, k = v.k, end = start + w * k, count = P.ask === 'count', q = P.q || 'find', prompt, frame;
      var diff = end - start;
      if (P.ask === 'label') return labelBuild(v, P);
      // the frame names the line's ends (as on the picture), so two lines with the same answer are different problems
      var ends = fmt(start) + ' to ' + fmt(end) + ': ';
      if (count) { prompt = 'Count the intervals.'; frame = ends + '[] intervals'; }
      else if (q === 'complete') { prompt = 'Complete.'; frame = ends + 'each interval is [].'; }
      else if (q === 'words') { prompt = 'This line goes from ' + fmt(start) + ' to ' + fmt(end) + ' with ' + k + ' intervals. What is each interval worth?'; frame = 'Each interval is worth [].'; }
      else if (q === 'parts') { prompt = 'A line from ' + fmt(start) + ' to ' + fmt(end) + ' has ' + k + ' equal parts. Find the value of each interval.'; frame = 'Each interval is worth [].'; }
      else { prompt = 'Find the value of each interval.'; frame = ends + 'each interval is worth [].'; }
      var steps = count ? [{ text: 'Find the gaps between the marks.', change: 'gaps, not marks', say: 'An interval is the space between two marks.' },
        { text: 'Count the gaps.', change: String(k), say: 'There are ' + k + ' intervals.' }] : [
        { text: 'Find the start and the end.', change: fmt(start) + ' to ' + fmt(end), say: 'The line goes from ' + fmt(start) + ' to ' + fmt(end) + '.' },
        start ? { text: 'Find the difference.', change: fmt(end) + ' − ' + fmt(start) + ' = ' + fmt(diff), say: 'How far is it from ' + fmt(start) + ' to ' + fmt(end) + '?' } : null,
        { text: 'Count the intervals: ' + k + '.', change: String(k), say: 'Count the gaps, not the marks.' },
        { text: fmt(diff) + ' ÷ ' + k + ' = ' + fmt(w) + '.', change: fmt(w), say: 'Each interval is worth ' + fmt(w) + '.' }].filter(Boolean);
      return { prompt: prompt, frame: frame, picture: K.numberLine(start, w, k, [0, k], null), ans: [fmt(count ? k : w)], steps: steps,
        mistake: count ? (k + 1) + ' = counted the marks, not the gaps.' : fmt(diff / (k + 1) === Math.floor(diff / (k + 1)) ? diff / (k + 1) : diff) + ' = ' + (diff % (k + 1) === 0 ? 'divided by the marks, not the intervals.' : 'the whole line, not one interval.'),
        meta: { start: start, w: w, k: k, max: count ? end : w } };   // sized by the answer (the lesson's own number)
    }
  }, true);

  // the label ask (round 4): What are the missing numbers? / Complete the number line. / Label the marks. The line has its
  // two ends labelled and 2 or 3 marks lettered A, B, C; params.f the lesson's sentence: 'worth' (Each interval is worth [].),
  // 'is' (Each interval is [].) or none; then A = [], B = [] ...
  var LABEL_Q = { missing: 'What are the missing numbers?', complete: 'Complete the number line.', write: 'Write the missing numbers.',
    label: 'Label the marks.', steps: '1. Write the missing numbers. 2. Complete.', steps2: '1. Complete. 2. Write the missing numbers.' };
  function letterLine(start, w, k, marks) {
    var pic = K.numberLine(start, w, k, [0, k], null), xs = [];
    pic.replace(/<line x1="([\d.]+)" y1="([\d.]+)" x2="\1"/g, function (m, x) { xs.push(+x); return m; });
    var add = marks.map(function (i, j) {
      var x = xs[i];
      return '<rect x="' + (x - 17) + '" y="10" width="34" height="34" rx="6" fill="#fff" stroke="#1F4E8C" stroke-width="2.5"/>' +
        '<text data-letter="1" x="' + x + '" y="37" text-anchor="middle" font-size="26" font-weight="700" fill="#1F4E8C" font-family="Andika,sans-serif">' + K.LETTERS[j] + '</text>';
    }).join('');
    return pic.replace('</svg>', add + '</svg>');
  }
  function labelBuild(v, P) {
    var start = v.start, w = v.w, k = v.k, end = start + w * k, diff = end - start, f = P.f || '';
    var L = v.marks.map(function (i, j) { return K.LETTERS[j]; }), vals = v.marks.map(function (i) { return start + i * w; });
    var frame = f === 'worth' ? 'Each interval is worth []. ' : f === 'is' ? 'Each interval is []. ' : '';
    var ans = f ? [fmt(w)] : [];
    frame += L.map(function (x) { return x + ' = []'; }).join(', ') + '.';
    ans = ans.concat(vals.map(fmt));
    var steps = [{ text: 'Find the start and the end.', change: fmt(start) + ' to ' + fmt(end), say: 'The line goes from ' + fmt(start) + ' to ' + fmt(end) + '.' },
      { text: 'Count the intervals: ' + k + '.', change: String(k), say: 'Count the gaps, not the marks.' },
      { text: fmt(diff) + ' ÷ ' + k + ' = ' + fmt(w) + '.', change: 'each is ' + fmt(w), say: 'Each interval is worth ' + fmt(w) + '.' },
      { text: 'Count on in ' + fmt(w) + 's from ' + fmt(start) + '.', change: vals.map(function (x, j) { return L[j] + ' = ' + fmt(x); }).join(', '), say: 'Say the number at each mark.' },
      { text: 'Write the numbers in the boxes.', change: ans.join(', '), say: 'Check: the last mark is ' + fmt(end) + '.' }];
    return { prompt: LABEL_Q[P.q] || LABEL_Q.missing, frame: frame, picture: letterLine(start, w, k, v.marks), ans: ans, join: ', ', steps: steps,
      mistake: 'Counting the marks, not the intervals.',
      meta: { start: start, w: w, k: k, max: end } };
  }

  // ======================================================================== pw_all: 2 groups, circle how many in all (PK)
  // The things sit on 2 mats (or 3 places); the child counts each group and circles the whole from 3 numbers in order.
  // params.q, the lesson's words: 'each' Count each group. Circle how many in all. / 'here' 4 here and 1 here. Circle
  // how many in all. / 'all' Circle how many in all. / 'whole' Count the whole. Circle the number. / 'parts' Find the
  // parts. Circle the whole. / 'place' Count the ducks in each place. Circle how many in all. (params.groups 3) /
  // 'tray' Count each tray. Circle how many. / 'spots' Count the spots. Circle the whole. (counters) / 'things' Count the flowers. Circle how many in all. params.obj: the lesson's things (a lesson picture kind), else one is chosen.
  var PW_KINDS = ['apple', 'duck', 'fish', 'flower', 'shell', 'star', 'ball', 'car', 'strawberry', 'frog'];
  function pwPic(parts, kind) {
    var s = 40, pad = 10, gap = 22, body = '', x = 0, H = 0;
    var boxes = parts.map(function (n) { var cols = Math.min(5, Math.max(2, n)), rows = Math.ceil(n / cols); return { n: n, cols: cols, w: cols * s + 2 * pad, h: rows * s + 2 * pad }; });
    H = Math.max.apply(null, boxes.map(function (b) { return b.h; }));
    boxes.forEach(function (b, gi) {
      body += '<g data-group="' + gi + '"><rect x="' + (x + 2) + '" y="2" width="' + b.w + '" height="' + H + '" rx="14" fill="#f4f8ee" stroke="#4a7a2a" stroke-width="2.5"/>';
      for (var i = 0; i < b.n; i++) body += Regen.drawObj(kind, x + 2 + pad + (i % b.cols) * s + s / 2, 2 + pad + Math.floor(i / b.cols) * s + s / 2, s);
      body += '</g>';
      x += b.w + gap;
    });
    return svgWrap(x - gap + 4, H + 4, body, 'groups');
  }
  reg('pw_all', {
    label: 'Two groups: how many in all?', grades: ['PK', 'K'], defaults: {},
    // kindParam: a lesson problem (params.k 'n') sizes to the 3-5, 6-8 or 9-10 tier; the whole of 2 is only an Easier
    kindParam: 'k',
    tiers: function (P) {
      // (round 4: 11 to 12 in all, so a whole of 10 has a Harder too)
      var all = [{ lo: 2, hi: 2, k: 'e', simple: 1 }, { lo: 3, hi: 5, k: 'n', simple: 1 }, { lo: 6, hi: 8, k: 'n', simple: 1 }, { lo: 9, hi: 10, k: 'n', simple: 1 }, { lo: 11, hi: 12, k: 'n', simple: 1 }];
      return makeable('pw_all', all, P);
    },
    // round 5: a rule with nparam "d" (the lesson's whole) picks the tier that holds it
    defaultTier: function (P, list) {
      if (P.d == null) return 1;
      for (var i = 0; i < list.length; i++) if (list[i].lo <= P.d && P.d <= list[i].hi) return i;
      return 1;
    },
    pick: function (r, t, P) {
      var g = P.groups === 3 ? 3 : 2;
      for (var tries = 0; tries < 200; tries++) {
        var w = ri(r, t.lo, t.hi), parts = [], left = w;
        if (w < g) continue;
        for (var i = 0; i < g - 1; i++) { var p = ri(r, 1, left - (g - 1 - i)); parts.push(p); left -= p; }
        parts.push(left);
        if (parts.some(function (x) { return x > 10; })) continue;
        return { parts: parts, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('pw_all: no groups');
    },
    build: function (v, P) {
      var parts = v.parts, w = parts.reduce(function (a, b) { return a + b; }, 0), r = K.mulberry(v.ctx || 1), q = P.q || 'each';
      var kind = NOW_OBJ[String(P.obj || '').toLowerCase()];
      if (!kind || PW_KINDS.indexOf(kind) < 0 && kind !== 'counter') kind = pick(r, PW_KINDS);
      if (q === 'spots' || ((q === 'see' || q === 'pw') && !P.obj)) kind = 'counter';
      var many = Regen.objNoun(kind, 2), prompt;
      if (q === 'here') prompt = parts[0] + ' here and ' + parts[1] + ' here. Circle how many in all.';
      else if (q === 'all') prompt = 'Circle how many in all.';
      else if (q === 'whole') prompt = 'Count the whole. Circle the number.';
      else if (q === 'parts') prompt = 'Find the parts. Circle the whole.';
      else if (q === 'place') prompt = 'Count the ' + many + ' in each place. Circle how many in all.';
      else if (q === 'tray') prompt = 'Count each tray. Circle how many.';
      else if (q === 'spots') prompt = 'Count the spots. Circle the whole.';
      else if (q === 'things') prompt = 'Count the ' + many + '. Circle how many in all.';
      else if (q === 'tenc') prompt = 'Count each part. Count all of them. Circle how many.';
      else prompt = 'Count each group. Circle how many in all.';
      // round 4: the boxed forms (no circling): How many in each group? How many in all? / How many on each mat? ... / Count
      // each part. Count all of them. / Find the parts. The whole is 5.
      var BOX = { eachall: 1, mat: 1, ten: 1, findparts: 1 };
      // round 5: the subitising forms (the lesson asks to say what you see; the paper form writes it): 'see' Find the small
      // groups. | I see [] and []. There are [] in all. / 'pw' What are the parts? What is the whole? | [] is a part and [] is a
      // part. The whole is []. / 'three' (params.groups 3) Count each part. | [] here, [] there and [] there. [] in all.
      if ((q === 'see' || q === 'pw') && parts.length === 2 || q === 'three' && parts.length === 3) {
        var fs, ps;
        if (q === 'see') { ps = 'Find the small groups.'; fs = 'I see [] and []. There are [] in all.'; }
        else if (q === 'pw') { ps = 'What are the parts? What is the whole?'; fs = '[] is a part and [] is a part. The whole is [].'; }
        else { ps = 'Count each part.'; fs = '[] here, [] there and [] there. [] in all.'; }
        var sts = parts.map(function (x, i) { return { text: 'Count ' + (i ? 'the next' : 'one') + ' group: ' + x + '.', change: String(x), say: x + (i ? ' there.' : ' here.') }; });
        sts.push({ text: 'Count them all: ' + w + '.', change: parts.join(', ') + ', ' + w, say: q === 'pw' ? 'The parts make the whole: ' + w + '.' : 'There are ' + w + ' in all.' });
        return { prompt: ps, frame: fs, picture: pwPic(parts, kind), ans: parts.map(String).concat([String(w)]), join: ', ', steps: sts,
          mistake: 'Counting one thing twice, or missing one.', meta: { parts: parts, max: w } };
      }
      if (BOX[q] && parts.length === 2) {
        var fr, an;
        if (q === 'eachall' || q === 'mat') {
          prompt = q === 'mat' ? 'How many on each mat? How many in all?' : P.named ? 'How many ' + many + ' in each group? How many in all?' : 'How many in each group? How many in all?';
          fr = 'There are [] here and [] here. There are [] in all.'; an = [String(parts[0]), String(parts[1]), String(w)];
        } else if (q === 'ten') { prompt = 'Count each part. Count all of them.'; fr = '[] here and [] here. [] in all.'; an = [String(parts[0]), String(parts[1]), String(w)]; }
        else { prompt = 'Find the parts. The whole is ' + w + '.'; fr = '[] is a part and [] is a part.'; an = [String(parts[0]), String(parts[1])]; }
        var st = [{ text: 'Count this group: ' + parts[0] + '.', change: String(parts[0]), say: 'Touch and count. ' + parts[0] + ' here.' },
          { text: 'Count that group: ' + parts[1] + '.', change: String(parts[1]), say: parts[1] + ' here.' },
          { text: q === 'findparts' ? parts[0] + ' and ' + parts[1] + ' make ' + w + '.' : 'Count them all: ' + w + '.', change: an.join(', '), say: q === 'findparts' ? 'The parts make the whole.' : 'There are ' + w + ' in all.' }];
        return { prompt: prompt, frame: fr, picture: pwPic(parts, kind), ans: an, join: ', ', steps: st, mistake: 'Counting one thing twice, or missing one.', meta: { parts: parts, max: w } };
      }
      var items = [w - 1, w, w + 1].filter(function (x) { return x >= 1; });
      if (items.length < 3) items.push(w + 2);
      var why = items.map(function (x) { return x === w ? '' : x < w ? 'missed ' + (w - x === 1 ? 'one' : 'some') : 'counted ' + (x - w === 1 ? 'one' : 'some') + ' twice'; });
      var said = parts.join(' and ');
      var steps = [{ text: 'Count each group: ' + said + '.', change: said, say: parts.map(function (x) { return x + ' here'; }).join(', ') + '.' },
        { text: 'Count them all.', change: parts.join(' and ') + ' make ' + w, say: 'Count on from the first group. ' + w + ' in all.' },
        { text: 'Circle ' + w + '.', change: 'circle ' + w, say: 'There are ' + w + ' in all.' }];
      return { prompt: prompt, frame: '', picture: pwPic(parts, kind), ans: [String(w)], steps: steps, mistake: '',
        choices: { style: 'circle', items: items.map(String), right: items.indexOf(w), why: why }, meta: { parts: parts, max: w } };
    }
  });

  // the player draws the boxed types the strand way (boxes inside the sentence)
  if (root && root.AwsajRegenView && root.AwsajRegenView.strand) BOXED.forEach(function (t) { root.AwsajRegenView.strand(t, true); });
  if (typeof module !== 'undefined' && module.exports) module.exports = { BOXED: BOXED };
})(typeof window !== 'undefined' ? window : this);
