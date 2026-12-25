/* Regenerate engine, CPV problem family: PART-WHOLE MODELS, CIRCLE THE NUMBER and HALVES (lessons/regen/types/pk4.js),
 * regen-80 round 5 (18 Dec). The families of 3 or more "not yet" problems left in the Counting and place value strand:
 *
 *   pv_pwm    Complete the part-whole model. The whole on top, its place value parts below; the circles to fill are
 *             answer boxes (meta.slots, like addsub_pwmodel). params.ask: 'whole' (10 and 9 / 500, 20 and 7: write the
 *             whole), 'parts' (the whole is shown; params.blank 'all' or 1 or 2: the last parts are empty), 'flex' (one
 *             hundred or ten thousand moved to the next place: 352 is 200, [] and 2).                         K to G4
 *   pv_pick   Circle the one number (lettered choices; the wrong ones are real mistakes). params.ask: 'times' (a 4 worth
 *             10 times the 4 in 8,240), 'tenth' (a 4 worth 1/10 of the 4 in 32,427), 'place' (a 6 in the thousands
 *             place), 'round' (rounds to 40,000, nearest 10,000). params.q: the lesson's own wording.           G4 G5
 *   pv_half   Half of 10, 100, 1,000 ... (the midpoint lessons' warm-up): | 100 ÷ 2 = [] / Half of 10 = [] /
 *             Find half. 10,000 ÷ 2 = [].                                                                      G2 to G5
 *
 * The solvers (pk4_solve.js) read the circles of the model, the choices and the sum.
 */
(function (root) {
  'use strict';
  var Regen = (typeof module !== 'undefined' && module.exports) ? require('../regen.js') : root.Regen;
  var K = Regen.kit, ri = K.ri, pick = K.pick, shuffle = K.shuffle, svgWrap = K.svgWrap, fmt = K.fmt;
  var WHOLE = '#fff8e1', NAVY = '#1F4E8C', F = ' font-family="Andika,sans-serif"';
  var PLACE = ['ones', 'tens', 'hundreds', 'thousands', 'ten thousands', 'hundred thousands', 'millions'];
  var PLACE1 = ['one', 'ten', 'hundred', 'thousand', 'ten thousand', 'hundred thousand', 'million'];
  function p10(k) { return Math.pow(10, k); }
  function nd(n) { return String(n).length; }
  function digitAt(n, k) { return Math.floor(n / p10(k)) % 10; }
  function pvParts(n) { var out = []; for (var k = nd(n) - 1; k >= 0; k--) if (digitAt(n, k)) out.push(digitAt(n, k) * p10(k)); return out; }
  function innerZero(n) { return /0/.test(String(n).slice(1)); }
  function list(a) { return a.length === 1 ? a[0] : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1]; }
  function sum(a) { return a.reduce(function (x, y) { return x + y; }, 0); }

  // ======================================================================== pv_pwm
  // Tiers: small (a whole to 10 in 2 parts: K, the whole only), teen (10 and the ones), D2 to D6 (the place value parts),
  // z (an inner 0: 2 parts, before the 3-part numbers). flex tiers: D2 (46 is 30 and []), D3 (352 is 200, [] and 2), D3h (352 is 200, 140 and []:
  // 2 parts moved), D4 to D6 (674,000 is 500,000, [] and 4,000).
  var PW_ALL = [{ id: 'small', D: 1 }, { id: 'teen', D: 2 }, { id: 'D2', D: 2 }, { id: 'D3z', D: 3, z: 1 }, { id: 'D3', D: 3 }, { id: 'D3x', D: 3, mix: 1 }, { id: 'D4', D: 4 }, { id: 'D5', D: 5 }, { id: 'D6', D: 6, zz: 1 }, { id: 'D6z', D: 6, zz: 2 }];
  var PW_FLEX = [{ id: 'f2', D: 2 }, { id: 'f3', D: 3 }, { id: 'f3h', D: 3, h: 1 }, { id: 'f4', D: 4 }, { id: 'f5', D: 5 }, { id: 'f6', D: 6 }, { id: 'f6h', D: 6, h: 1 }];
  var PW_GR = { K: 'small teen D2', G2: 'teen D2 D3 D3z D3x f2 f3 f3h', G3: 'D2 D3 D3z D3x D4 f2 f3 f3h f4', G4: 'D3 D3z D4 D5 D6 D6z f3 f3h f4 f5 f6 f6h' };
  var PW_MAX = { K: 50, G1: 99, G2: 999, G3: 9999, G4: 999999 };
  function pwTiers(P) {
    var gr = (PW_GR[P.grade] || '').split(' '), ask = P.ask || 'parts';
    var all = ask === 'flex' ? PW_FLEX : PW_ALL;
    // every part empty: a 0 place is the trap (Harder: 257, then 507); a part given: 540 is 500 and [] (2 parts) is first
    if (ask === 'parts' && P.blank !== 1 && P.blank !== 2) all = all.filter(function (t) { return !t.mix; }).map(function (t) { return t; }).sort(function (a, b) { return a.D - b.D || (a.z || 0) - (b.z || 0); });
    return all.filter(function (t) {
      if (gr.indexOf(t.id) < 0) return false;
      if (t.mix && ask === 'parts' && P.blank === 2) return false;
      if (ask === 'parts' && t.id === 'small') return false;                       // parts of 7: many right answers
      if (ask === 'parts' && P.blank === 2 && (t.id === 'teen' || t.z)) return false;   // 2 empty parts and one given (2 digits: both empty)
      return true;
    });
  }
  function pwPick(r, t, P) {
    var mx = PW_MAX[P.grade] || 999, ask = P.ask || 'parts';
    for (var tries = 0; tries < 500; tries++) {
      var w, parts;
      if (t.id === 'small') { w = ri(r, 4, 10); var a = ri(r, 1, w - 1); parts = [a, w - a]; }
      else if (t.id === 'teen') { w = ri(r, 11, 19); parts = [10, w - 10]; }
      else if (ask === 'flex') {
        w = ri(r, p10(t.D - 1) * 2, Math.min(p10(t.D) - 1, mx));
        var k = t.D - 1, top = digitAt(w, k) * p10(k), nxt = digitAt(w, k - 1) * p10(k - 1);
        if (t.D === 2) { if (w % 10 === 0) continue; parts = [top - 10, w - (top - 10)]; }
        else {
          var rest = pvParts(w % p10(k - 1));
          if (!nxt || !rest.length) continue;                                      // the next place and a part after it
          parts = [top - p10(k), nxt + p10(k)].concat(rest);
          if (t.h) {                                                               // 2 moved: 200, 140 and 12 / 500,000, 160,000 and 14,000
            var d3 = digitAt(w, k - 2) * p10(k - 2), after = pvParts(w % p10(k - 2));
            if (!d3 || nxt === p10(k - 1)) continue;                                // a next digit of 1 would leave 100 (a place value)
            parts = [top - p10(k), nxt + p10(k) - p10(k - 1), d3 + p10(k - 1)].concat(after);
          } else if (t.D <= 3 && rest.length !== 1) continue;
        }
        if (parts.length > 4) continue;
        return { w: w, parts: parts, fb: t.h ? 2 : 1 };
      }
      else {
        w = ri(r, t.D === 2 ? 21 : p10(t.D - 1), Math.min(p10(t.D) - 1, mx));
        if (t.D === 2 && w % 10 === 0) continue;
        if (t.D === 3 && !!t.z !== innerZero(w)) continue;
        if (t.D === 2 && innerZero(w)) continue;
        if (t.D === 3 && t.z && w % 100 === 0) continue;                           // 2 parts at least
        var zs = (String(w).slice(1).match(/0/g) || []).length;
        if (t.zz === 1 && zs !== 1 || t.zz === 2 && (zs < 2 || zs > 3)) continue;       // 204,539 / 204,039
        parts = pvParts(w);
        if (parts.length < 2 || parts.length > 5) continue;                       // 6 digits: an empty place (204,539)
      }
      if (ask === 'parts' && typeof P.blank === 'number' && parts.length <= P.blank && t.D > 2) continue;   // a 2-digit Easier: both parts empty
      var order = parts.map(function (x, i) { return i; }), bl = null;
      if (t.mix && ask === 'whole') { for (var sh = 0; sh < 20 && order.every(function (x, i) { return x === i; }); sh++) order = shuffle(r, order); }
      if (t.mix && ask === 'parts' && P.blank === 1) bl = ri(r, 0, parts.length - 2);   // the empty part is not the last one
      return { w: w, parts: order.map(function (i) { return parts[i]; }), bl: bl };
    }
    throw new Error('pv_pwm: no number');
  }
  function pwPic(whole, parts) {
    // whole: a string or '[]'; parts: strings or '[]'. The circles grow with the longest number.
    var longest = Math.max.apply(null, [whole].concat(parts).map(function (s) { return s === '[]' ? 3 : s.length; }));
    var r = Math.max(40, Math.round(longest * (parts.length >= 5 ? 7.5 : 8.5) + (parts.length >= 5 ? 6 : 10))),   // 5 parts: a bit tighter, to fit a page
         gap = parts.length > 3 ? 16 : 30, n = parts.length;
    var W = n * 2 * r + (n - 1) * gap + 8, wx = W / 2, wy = 4 + r, py = wy + 2.6 * r, body = '', slot = 0, fs = longest <= 3 ? 26 : longest <= 5 ? 22 : 19;
    function circle(cx, cy, v, fill, name) {
      if (v !== '[]') return '<g data-part="' + name + '"><circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="' + fill + '" stroke="#222" stroke-width="2.2"/>' +
        '<text x="' + cx + '" y="' + (cy + fs * 0.36).toFixed(1) + '"' + F + ' font-size="' + fs + '" font-weight="700" text-anchor="middle">' + v + '</text></g>';
      var bw = Math.round(r * 1.6), bh = 54;
      return '<g data-part="' + name + '"><circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="' + fill + '" stroke="#222" stroke-width="2.2"/></g>' +
        '<foreignObject data-slot="' + (slot++) + '" x="' + (cx - bw / 2) + '" y="' + (cy - bh / 2) + '" width="' + bw + '" height="' + bh + '"></foreignObject>';
    }
    parts.forEach(function (p, i) { var px = 4 + r + i * (2 * r + gap); body += '<line x1="' + wx + '" y1="' + wy + '" x2="' + px + '" y2="' + py + '" stroke="#222" stroke-width="2"/>'; });
    body += circle(wx, wy, whole, WHOLE, 'whole');
    parts.forEach(function (p, i) { body += circle(4 + r + i * (2 * r + gap), py, p, '#fff', 'part' + (i + 1)); });
    return svgWrap(W, py + r + 4, body, 'part-whole model');
  }
  Regen.register('pv_pwm', {
    label: 'Complete the part-whole model (place value)', grades: ['K', 'G2', 'G3', 'G4'], defaults: {},
    tiers: function (P) { return pwTiers(P); },
    defaultTier: function (P, list) {
      var want = P.tid;
      if (!want && P.num != null) {
        var D = nd(P.num);
        want = (P.ask === 'flex' ? 'f' + D : P.num <= 10 ? 'small' : P.num < 20 ? 'teen' : 'D' + D + (D === 3 && innerZero(P.num) ? 'z' : ''));
      }
      if (!want) want = P.ask === 'flex' ? { G2: 'f3', G3: 'f3', G4: 'f6' }[P.grade] : P.z ? 'D3z' : { K: 'teen', G2: 'D3', G3: 'D3', G4: 'D5' }[P.grade];
      if (P.ask === 'flex' && P.num != null && nd(P.num) === 6) want = 'f6';
      for (var i = 0; i < list.length; i++) if (list[i].id === want) return i;
      return Math.min(1, list.length - 1);
    },
    pick: function (r, t, P) { return pwPick(r, t, P); },
    build: function (v, P) {
      var ask = P.ask || 'parts', w = v.w, parts = v.parts, W = fmt(w), S = parts.map(fmt), blanks;
      if (ask === 'whole') blanks = [];
      else if (ask === 'flex') blanks = [v.fb || 1];
      else if (v.bl != null) blanks = [v.bl];
      else if (P.blank === 1 || P.blank === 2) { blanks = []; for (var i = Math.max(0, parts.length - P.blank); i < parts.length; i++) blanks.push(i); }
      else blanks = parts.map(function (x, i) { return i; });
      var shownParts = S.map(function (s, i) { return blanks.indexOf(i) >= 0 ? '[]' : s; });
      var pic = pwPic(ask === 'whole' ? '[]' : W, shownParts), ans, steps, mistake;
      if (ask === 'whole') {
        ans = [W];
        steps = [{ text: 'Read the parts: ' + list(S) + '.', change: list(S), say: 'The parts are ' + list(S) + '.' },
          { text: 'Add the parts.', change: S.join(' + ') + ' = ' + W, say: 'The parts make the whole.' },
          { text: 'Write the whole in the top circle.', change: W, say: 'The whole is ' + W + '.' }];
        var side = parts.map(String).join(''), lead = parts.map(function (x) { return String(x)[0]; }).join('');
        var mixedOrder = parts.some(function (x, i) { return i > 0 && x > parts[i - 1]; });
        // mixed order (60, 300, 4): the slip is to read the digits as shown (634)
        if (mixedOrder && parts.every(function (x) { return /^[1-9]0*$/.test(String(x)); }) && lead !== String(w)) mistake = fmt(+lead) + ' = wrote the digits in the order shown; put each one in its place.';
        else mistake = side !== String(w) ? fmt(+side) + ' = wrote the parts side by side; add them.' : 'Writing a part in the whole.';
      } else {
        ans = blanks.map(function (i) { return S[i]; });
        var given = parts.filter(function (x, i) { return blanks.indexOf(i) < 0; });
        steps = [{ text: 'Read the whole: ' + W + '.', change: 'whole ' + W, say: 'The whole is ' + W + '.' }];
        if (given.length) steps.push({ text: 'Read the parts you know: ' + list(given.map(fmt)) + '.', change: list(given.map(fmt)), say: 'Take them from the whole.' });
        if (ask === 'flex') steps.push({ text: 'Find what is left.', change: W + ' − ' + given.map(fmt).join(' − ') + ' = ' + ans[0], say: ans[0] + ' is the missing part.' });
        else steps.push({ text: 'Each part is the value of a digit.', change: ans.join(', '), say: list(ans) + (ans.length > 1 ? ' are' : ' is') + ' the missing ' + (ans.length > 1 ? 'parts' : 'part') + '.' });
        steps.push({ text: 'Check: the parts make the whole.', change: S.join(' + ') + ' = ' + W, say: 'The parts add to ' + W + '.' });
        var dig = blanks.map(function (i) { var x = parts[i]; return String(x).replace(/0+$/, '') || '0'; });
        if (ask === 'flex') { var std = pvParts(w)[blanks[0]]; mistake = std != null && fmt(std) !== ans[0] ? fmt(std) + ' = wrote the usual part; the parts would make ' + fmt(w - parts[blanks[0]] + std) + ', not ' + W + '.' : 'Writing the whole in a part circle.'; }
        else mistake = dig.join(', ') !== ans.join(', ') ? dig.join(', ') + ' = wrote the digit, not its value.' : W + ' = wrote the whole in a part circle.';
      }
      return { prompt: 'Complete the part-whole model.', frame: '', picture: pic, ans: ans, join: ', ', steps: steps, mistake: mistake,
        meta: { w: w, max: w, slots: ans.length, answerText: ans.join(', ') } };
    }
  });

  // ======================================================================== pv_pick
  // Lettered choices, exactly one right. Tiers: D (the number of digits) and k (3 or 4 choices); 'round' adds edge (the
  // wrong ones sit at the halfway numbers: 34,999 and 35,000).
  var PK_MAX = { G4: 6, G5: 7 };
  function pickTiers(P) {
    var mx = PK_MAX[P.grade] || 6, out = [];
    if (P.ask !== 'round') out.push({ D: 3, k: 3 });
    for (var D = 4; D <= mx; D++) {
      if (P.ask === 'round') { var kr = P.k === 3 ? 3 : 4; [0, 1, 2].forEach(function (e) { out.push({ D: D, k: kr, edge: e }); }); }
      else if (D === 4) { out.push({ D: 4, k: 3 }); out.push({ D: 4, k: 4 }); }
      else out.push({ D: D, k: 4 });
    }
    // place, top tier: one wrong number is a digit shorter, its digit in the same spot from the left (83,449 for 834,492)
    if (P.ask === 'place') out.push({ D: mx, k: 4, mix: 1 });
    return out;
  }
  function withDigit(r, D, d, k) {
    // a D-digit number with digit d at place k and nowhere else
    for (var tries = 0; tries < 200; tries++) {
      var s = '';
      for (var i = D - 1; i >= 0; i--) {
        if (i === k) { s += d; continue; }
        var x; do { x = ri(r, i === D - 1 ? 1 : 0, 9); } while (x === d);
        s += x;
      }
      if (s[0] !== '0') return +s;
    }
    throw new Error('pv_pick: digit');
  }
  function placeOf(n, d) { var s = String(n), i = s.indexOf(String(d)); return i < 0 || s.indexOf(String(d), i + 1) >= 0 ? -1 : s.length - 1 - i; }
  Regen.register('pv_pick', {
    label: 'Circle the number: a digit worth 10 times, a place, rounding', grades: ['G4', 'G5'], defaults: {},
    tiers: function (P) { return pickTiers(P); },
    defaultTier: function (P, list) {
      var D = P.num != null ? nd(P.num) : 4, k = P.k || 4, e = P.edge || 0;
      for (var i = 0; i < list.length; i++) if (list[i].D === D && !list[i].mix && (P.ask === 'round' ? list[i].edge === e : list[i].k === k)) return i;
      for (i = 0; i < list.length; i++) if (list[i].D === D && !list[i].mix) return i;
      return 1;
    },
    pick: function (r, t, P) {
      var ask = P.ask || 'times', D = t.D, k = t.k;
      for (var tries = 0; tries < 400; tries++) {
        if (ask === 'round') {
          var pl = p10(D - 1), h = pl / 2, T = ri(r, 2, 8) * pl;   // rounds to 40,000 (nearest 10,000): the top place
          var stepU = pl / 100, any = function (a, b) { return T + ri(r, Math.ceil(a / stepU), Math.floor(b / stepU)) * stepU; };
          // edge 0: far from halfway; 1: the wrong ones at halfway (249,999 and 350,000); 2: the right one at halfway too (35,000)
          var right = t.edge === 2 ? pick(r, [T - h, T + h - 1]) : any(-0.3 * pl, 0.3 * pl);
          var ok = function (x) { return x > 0 && nd(x) === D && K.roundTo(x, pl) !== T; };
          var wrong = t.edge ? shuffle(r, [T - h - 1, T + h]).filter(ok).slice(0, 1).concat(shuffle(r, [T - h - 1, T + h, any(1.05 * h, 1.4 * h), any(-1.4 * h, -1.05 * h)]))
            : shuffle(r, [any(-2.2 * pl, -0.8 * pl), any(0.8 * pl, 2.2 * pl), any(1.6 * pl, 3 * pl), any(-3 * pl, -1.6 * pl)]);
          wrong = wrong.filter(function (x, i) { return ok(x) && wrong.indexOf(x) === i; }).slice(0, k - 1);
          var items = [right].concat(wrong);
          if (items.length !== k || nd(right) !== D || K.roundTo(right, pl) !== T || items.some(function (x, i) { return items.indexOf(x) !== i; })) continue;
          return { ask: ask, T: T, pl: pl, items: shuffle(r, items), right: right };
        }
        var d = ri(r, 2, 9);
        if (ask === 'place') {
          var kk = ri(r, 1, D - 1), num = withDigit(r, D, d, kk), sD = String(num).split('');
          // the other choices: the same digits with d in another place (16,520 61,520 15,620 15,260)
          var others = [], spots = [];
          for (var q = 0; q < D; q++) if (q !== kk) spots.push(q);
          shuffle(r, spots).forEach(function (q) {
            var arr = sD.slice(), from = D - 1 - kk, to = D - 1 - q, ch = arr.splice(from, 1)[0];
            arr.splice(to, 0, ch);
            if (arr[0] !== '0') others.push(+arr.join(''));
          });
          others = others.filter(function (x) { return placeOf(x, d) >= 0 && placeOf(x, d) !== kk; });
          if (t.mix) {
            var cut = Math.floor(num / 10);
            if (placeOf(cut, d) !== kk - 1 || others.indexOf(cut) >= 0) continue;
            others = [cut].concat(shuffle(r, others));
          }
          if (others.length < k - 1) continue;
          var its = [num].concat(others.slice(0, k - 1));
          if (its.some(function (x, i) { return its.indexOf(x) !== i; })) continue;
          return { ask: ask, d: d, kp: kk, items: shuffle(r, its), right: num };
        }
        // times / tenth: the lesson's number has d at place kb; the right choice has d one place left (times) or right
        var kb = ask === 'tenth' ? ri(r, 1, D - 1) : ri(r, 0, D - 2), kr = ask === 'tenth' ? kb - 1 : kb + 1;
        var base = withDigit(r, D, d, kb), rightN = withDigit(r, D, d, kr);
        var wrongK = [kb, ask === 'tenth' ? kb + 1 : kb - 1, ask === 'tenth' ? kb - 2 : kb + 2].filter(function (x) { return x >= 0 && x <= D - 1 && x !== kr; });
        if (wrongK.length < k - 1) continue;
        var ws = shuffle(r, wrongK).slice(0, k - 1).map(function (x) { return withDigit(r, D, d, x); });
        var all = [rightN].concat(ws);
        if (all.concat([base]).some(function (x, i, a) { return a.indexOf(x) !== i; })) continue;
        return { ask: ask, d: d, base: base, kb: kb, items: shuffle(r, all), right: rightN };
      }
      throw new Error('pv_pick');
    },
    build: function (v, P) {
      var ask = v.ask, q = P.q || '', items = v.items.map(fmt), rightI = v.items.indexOf(v.right), prompt, why, steps;
      if (ask === 'round') {
        var T = fmt(v.T), pl = fmt(v.pl), lo = fmt(v.T - v.pl / 2), hi = fmt(v.T + v.pl / 2 - 1);
        prompt = q === 'circle' ? 'Circle the number that rounds to ' + T + ' (nearest ' + pl + ').' : q === 'short' ? 'Which rounds to ' + T + ' (nearest ' + pl + ')? Circle it.' : 'Which number rounds to ' + T + ' (nearest ' + pl + ')? Circle.';
        why = v.items.map(function (x) { return x === v.right ? '' : fmt(x) + ' rounds to ' + fmt(K.roundTo(x, v.pl)) + '.'; });
        steps = [{ text: 'Find the numbers that round to ' + T + '.', change: lo + ' to ' + hi, say: 'Halfway down is ' + lo + '. It rounds up to ' + T + '.' },
          { text: 'Round each number to the nearest ' + pl + '.', change: v.items.map(function (x) { return fmt(x) + ' → ' + fmt(K.roundTo(x, v.pl)); }).join(', '), say: 'Look at the next digit.' },
          { text: 'Circle the one that rounds to ' + T + '.', change: fmt(v.right), say: fmt(v.right) + ' rounds to ' + T + '.' }];
      } else if (ask === 'place') {
        prompt = 'Find the number with ' + (v.d === 8 ? 'an ' : 'a ') + v.d + ' in the ' + PLACE[v.kp] + ' place. Circle.';
        why = v.items.map(function (x) { return x === v.right ? '' : 'the ' + v.d + ' in ' + fmt(x) + ' is in the ' + PLACE[placeOf(x, v.d)] + ' place.'; });
        steps = [{ text: 'Name the places from the right: ones, tens, hundreds ...', change: PLACE[v.kp] + ' is place ' + (v.kp + 1) + ' from the right', say: 'Count the places from the right.' },
          { text: 'Find the ' + v.d + ' in each number.', change: v.items.map(function (x) { return fmt(x) + ': ' + PLACE[placeOf(x, v.d)]; }).join(', '), say: 'Say the place of each ' + v.d + '.' },
          { text: 'Circle the one with the ' + v.d + ' in the ' + PLACE[v.kp] + '.', change: fmt(v.right), say: fmt(v.right) + '.' }];
      } else {
        var art = v.d === 8 ? 'an ' : 'a ', bv = v.d * p10(v.kb), rv = ask === 'tenth' ? bv / 10 : bv * 10;
        var rel = ask === 'tenth' ? (q === 'words' ? 'one tenth of' : '1/10 of') : '10 times';
        prompt = q === 'look' ? 'Look at the ' + v.d + ' in ' + fmt(v.base) + '. Which number has ' + art + v.d + ' worth ' + (ask === 'tenth' ? (q === 'words' ? 'one tenth as much' : '1/10 as much') : '10 times as much') + '? Circle.'
          : 'Which number has ' + art + v.d + ' worth ' + rel + ' the ' + v.d + ' in ' + fmt(v.base) + '? Circle it.';
        why = v.items.map(function (x) {
          if (x === v.right) return '';
          var xv = v.d * p10(placeOf(x, v.d));
          return 'its ' + v.d + ' is worth ' + fmt(xv) + (xv === bv ? ': the same, not ' + (ask === 'tenth' ? 'one tenth' : '10 times') : xv === bv * 100 ? ': 100 times' : xv * 10 === bv ? ': one tenth' : xv === bv * 10 ? ': 10 times' : xv * 100 === bv ? ': one hundredth' : '') + '.';
        });
        steps = [{ text: 'Find the value of the ' + v.d + ' in ' + fmt(v.base) + '.', change: fmt(bv), say: 'The ' + v.d + ' is in the ' + PLACE[v.kb] + '. It is worth ' + fmt(bv) + '.' },
          { text: ask === 'tenth' ? 'One tenth is one place to the right.' : '10 times is one place to the left.', change: fmt(bv) + (ask === 'tenth' ? ' ÷ 10 = ' : ' × 10 = ') + fmt(rv), say: 'We need ' + art + v.d + ' in the ' + PLACE[ask === 'tenth' ? v.kb - 1 : v.kb + 1] + '.' },
          { text: 'Find the ' + v.d + ' worth ' + fmt(rv) + '.', change: fmt(v.right), say: 'In ' + fmt(v.right) + ' the ' + v.d + ' is worth ' + fmt(rv) + '.' }];
      }
      var wrongs = why.filter(Boolean);
      return { prompt: prompt, frame: '', picture: '', ans: [items[rightI]], steps: steps,
        choices: { items: items, right: rightI, why: why }, mistake: wrongs.length ? 'Choosing ' + items[why.indexOf(wrongs[0])] + ': ' +
          wrongs[0].replace(/^[\d,]+ rounds/, 'it rounds').replace(/^the (\d) in [\d,]+ is/, 'its $1 is') : '',
        meta: { max: Math.max.apply(null, v.items) } };
    }
  });

  // ======================================================================== pv_half
  // Half of 2 to 10 (even), then of 10, 100, 1,000 ... 10,000,000. params.q: 'div' (| 100 ÷ 2 = []), 'half' (Half of 10 =
  // []), 'find' (Find half. | 10,000 ÷ 2 = []).
  // A tier is one power of 10 (p = 10, 100 ...) and one kind of multiple: 'even' (1, 2, 4, 6 or 8 times p: 600 ÷ 2 = 300)
  // or 'odd' (3, 5, 7 or 9 times p: 500 ÷ 2 = 250, the half needs the next place down). The rank orders them: even 2k,
  // odd 2k + 1.5 (k = zeros), so 500 ÷ 2 sits above 800 ÷ 2 and below 1,000 ÷ 2 (the solver scores the same rank).
  // Tier 0 halves 2, 4, 6 or 8. G2 goes to 1,000 (its top tier is 1,000 alone: a Harder only).
  var HF_MAX = { G2: 1000, G3: 10000, G4: 1000000, G5: 10000000 };
  var HF_TIERS = [{ p: 0, kind: 'small', rank: 0 }];
  for (var hk = 1; hk <= 7; hk++) ['even', 'odd'].forEach(function (kd) { HF_TIERS.push({ p: Math.pow(10, hk), kind: kd, rank: kd === 'even' ? 2 * hk : 2 * hk + 1.5 }); });
  function hfKind(m) { return m % 2 === 1 && m > 1 ? 'odd' : 'even'; }
  var HF_M = { even: [1, 2, 4, 6, 8], odd: [3, 5, 7, 9] };
  Regen.register('pv_half', {
    label: 'Half of 10, 100, 1,000 ...', grades: ['G2', 'G3', 'G4', 'G5'], defaults: {},
    tiers: function (P) {
      var mx = HF_MAX[P.grade] || 1000;
      return HF_TIERS.filter(function (t) { return t.p * (t.kind === 'odd' ? 3 : 1) <= mx; });
    },
    defaultTier: function (P, list) {
      if (P.num == null) return 2;
      var n = Number(P.num), k = 0;
      if (n < 10) return 0;
      while (n % 10 === 0 && n >= 10) { n /= 10; k++; }
      var kind = n < 10 ? hfKind(n) : 'even';
      if (n >= 10) k = String(Math.round(Number(P.num))).length - 1;
      for (var i = 0; i < list.length; i++) if (list[i].p === Math.pow(10, k) && list[i].kind === kind) return i;
      return list.length - 1;
    },
    pick: function (r, t, P) {
      if (!t.p) return { n: 2 * ri(r, 1, 4) };
      var ms = HF_M[t.kind].filter(function (m) { return t.p * m <= (HF_MAX[P.grade] || 1e7); });
      return { n: t.p * pick(r, ms) };
    },
    build: function (v, P) {
      var n = v.n, h = n / 2, q = P.q || 'div', N = fmt(n), Hh = fmt(h);
      var prompt = q === 'find' ? 'Find half.' : 'Complete.', frame = q === 'half' ? 'Half of ' + N + ' = []' : N + ' ÷ 2 = []';
      var steps = n >= 10 ? [{ text: 'Half of 10 is 5.', change: '10 ÷ 2 = 5', say: 'Half of 10 is 5.' },
        { text: 'Share ' + N + ' into 2 equal parts.', change: N + ' ÷ 2 = ' + Hh, say: Hh + ' and ' + Hh + ' make ' + N + '.' }]
        : [{ text: 'Share ' + n + ' into 2 equal parts.', change: Hh + ' and ' + Hh, say: Hh + ' and ' + Hh + ' make ' + n + '.' }, { text: 'Half of ' + n + ' is ' + Hh + '.', change: Hh, say: 'Half of ' + n + ' is ' + Hh + '.' }];
      var wrong = n >= 100 ? fmt(n / 10) + ' = divided by 10, not by 2.' : n === 10 ? '2 = counted the 2 equal parts, not how many in each.' : fmt(n * 2) + ' = doubled, not halved.';
      return { prompt: prompt, frame: frame, picture: '', ans: [Hh], steps: steps, mistake: wrong, meta: { n: n, max: n } };
    }
  });

  // the player draws pv_pwm the strand way (the answer boxes sit in the circles: meta.slots)
  if (root && root.AwsajRegenView && root.AwsajRegenView.strand) root.AwsajRegenView.strand('pv_pwm', true);

  // ======================================================================== pv_ways (regen-80 round 6)
  // A 2-digit number partitioned 2 or 3 ways, one ten moved each line: "Partition 45 in 2 ways. | 45 = 40 + [] / 45 = 30 + []"
  // (params.say 'part'), "Find 3 ways to partition 45." (say 'find'), "Exchange 1 ten for 10 ones. Complete. | 47 = 4 tens and
  // [] ones / 47 = 3 tens and [] ones" (say 'exch', params.form 'tens'). params.ways 2 | 3; params.num: the lesson's number;
  // params.start 1: the first line has a ten moved already (63 = 50 + [] / 63 = 40 + []).
  var WY_TIERS = [{ lo: 21, hi: 39 }, { lo: 41, hi: 69 }, { lo: 71, hi: 99 }];
  Regen.register('pv_ways', {
    label: 'Break apart a number 2 or 3 ways (move a ten)', grades: ['G1', 'G2'], defaults: {},
    tiers: function () { return WY_TIERS; },
    defaultTier: function (P, list) { for (var i = 0; i < list.length; i++) if (P.num >= list[i].lo && P.num <= list[i].hi) return i; return 1; },
    pick: function (r, t, P) {
      var w = P.ways || 2;
      for (var tries = 0; tries < 200; tries++) {
        var n = ri(r, t.lo, t.hi);
        if (n % 10 === 0 || Math.floor(n / 10) < w + (P.start || 0)) continue;
        return { n: n };
      }
      throw new Error('pv_ways');
    },
    build: function (v, P) {
      var n = v.n, w = P.ways || 2, t = Math.floor(n / 10), o = n % 10, lines = [], ans = [], tens = P.form === 'tens';
      for (var i = P.start || 0; i < w + (P.start || 0); i++) {
        lines.push(tens ? n + ' = ' + (t - i) + ' ' + (t - i === 1 ? 'ten' : 'tens') + ' and [] ' + (o + 10 * i === 1 ? 'one' : 'ones') : n + ' = ' + (10 * (t - i)) + ' + []');
        ans.push(String(o + 10 * i));
      }
      var prompt = P.say === 'exch' ? 'Exchange 1 ten for 10 ones. Complete.' : P.say === 'find' ? 'Find ' + w + ' ways to break apart ' + n + '.' : 'Break apart ' + n + ' in ' + w + ' ways.';
      var steps = [{ text: 'Break apart by place first.', change: n + ' = ' + (10 * t) + ' + ' + o, say: n + ' is ' + t + ' tens and ' + o + (o === 1 ? ' one.' : ' ones.') },
        { text: '1 ten less means 10 more ones.', change: (10 * (t - 1)) + ' + ' + (o + 10), say: 'Move 1 ten to the ones.' },
        { text: 'Fill each line.', change: ans.join(', '), say: 'The parts still make ' + n + '.' }];
      return { prompt: prompt, frame: lines.join('\n'), picture: '', ans: ans, steps: steps,
        mistake: 'Writing ' + o + ' on every line: the ten that moved was not added to the ones.', meta: { n: n, max: n } };
    }
  });
})(typeof window !== 'undefined' ? window : this);
