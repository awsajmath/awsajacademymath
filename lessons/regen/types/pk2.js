/* Regenerate engine, CPV problem family: MORE PK, K, G1 AND G2 PICTURE PROBLEMS (lessons/regen/types/pk2.js), regen-80
 * round 3 (18 Dec). The next biggest "not yet" groups of the Counting and place value strand:
 *
 *   pk_plates   Find 2 plates that make 7. / Circle 2 plates that make 7. (4 plates of dots, exactly 1 pair makes the
 *               number; the teacher checks the 2 plates circled, meta.keyPicture loops them)                         PK
 *   pk_side     Where does 43 go? 43 goes [left / right] of 45. / Is 7 to the left or right of 5? / Halfway is 500.
 *               Circle left or right. (2 lines) / Is 39 before or after the middle? (a number line)               K G1 G2
 *   pk_counton  Start at 3. Count on 4. Where do you end? I end at []. (a number card and the dots to count on);
 *               G1: Write where you land. / Circle where you land.                                                 K G1
 *   pk_groups   Groups of ten (and of 2, 3, 5, 50, 100): Circle groups of ten. Count. [] in all / Count the groups of
 *               ten. Count the ones. [] tens and [] ones. [] in all. / Each pack has 10 pencils. / Each rod is 10
 *               cubes. / Count the stars. [] groups of 10. [] in all. / Each pack has 50 cards. How many cards? /
 *               Count the counters in 3s. 3, [], [], [] / Who made the greater number? Circle the name.          K G1 G2
 *   pk_sort     Sorting: Circle all the red buttons. (teacher check) / Circle the odd one out. / My rule is: all red.
 *               Circle the one that does not belong. / Circle the rule. (2 hoops: color, size, shape, holes) /
 *               Count only the red cubes. There are [] red cubes.                                                  PK K
 *   pk_drawpv   Draw base 10 to show 47. / Draw counters to show 423. / Draw 43 with lines and dots. / Draw tens
 *               and ones to show 23. (an empty place value chart; the key draws the blocks; or boxes:
 *               [] tens and [] ones)                                                                           K G1 G2 G3
 *
 * As in pk.js: the rules (pk2_rules.json) read the lesson's key number into params.d ("nparam") and defaultTier puts
 * Same on the tier holding it. The solvers (pk2_solve.js) count the picture (dots, objects, cubes, buttons, blocks).
 */
(function (root) {
  'use strict';
  function pvW(k, w) { return k + ' ' + (k === 1 ? w : w + 's'); }
  var Regen = (typeof module !== 'undefined' && module.exports) ? require('../regen.js') : root.Regen;
  var K = Regen.kit, ri = K.ri, pick = K.pick, shuffle = K.shuffle, svgWrap = K.svgWrap, fmt = K.fmt;
  var RED = '#e04a3a', BLUE = '#2f6fbd', INK = '#222', KEYC = '#d62828', NAVY = '#1F4E8C';
  var F = ' font-family="Andika, sans-serif"';
  function thereAre(n) { return 'There ' + (n === 1 ? 'is ' : 'are ') + n; }
  function r1(x) { return Math.round(x * 10) / 10; }
  function tierOfD(list, d, key, dflt) {
    if (d == null) return dflt;
    for (var i = 0; i < list.length; i++) if (list[i][key + 'lo'] <= d && d <= list[i][key + 'hi']) return i;
    return d < list[0][key + 'lo'] ? 0 : list.length - 1;
  }
  function dot(cx, cy, r, col) { return '<circle data-dot="1" cx="' + r1(cx) + '" cy="' + r1(cy) + '" r="' + r1(r) + '" fill="' + (col || RED) + '" stroke="' + INK + '" stroke-width="1.5"/>'; }
  function text(x, y, t, fs, col, extra) { return '<text x="' + r1(x) + '" y="' + r1(y) + '" text-anchor="middle" font-size="' + (fs || 26) + '" font-weight="700"' + F + ' fill="' + (col || '#111') + '"' + (extra || '') + '>' + t + '</text>'; }
  function loopRect(x, y, w, h) { return '<rect data-key="1" x="' + r1(x - 8) + '" y="' + r1(y - 8) + '" width="' + r1(w + 16) + '" height="' + r1(h + 16) + '" rx="22" fill="none" stroke="' + KEYC + '" stroke-width="5"/>'; }
  function loopCircle(cx, cy, R) { return '<circle data-key="1" cx="' + r1(cx) + '" cy="' + r1(cy) + '" r="' + r1(R) + '" fill="none" stroke="' + KEYC + '" stroke-width="5"/>'; }
  var PLATE_PTS = {
    1: [[0, 0]], 2: [[-0.4, -0.4], [0.4, 0.4]], 3: [[-0.45, -0.45], [0, 0], [0.45, 0.45]],
    4: [[-0.4, -0.4], [0.4, -0.4], [-0.4, 0.4], [0.4, 0.4]], 5: [[-0.45, -0.45], [0.45, -0.45], [0, 0], [-0.45, 0.45], [0.45, 0.45]],
    6: [[-0.4, -0.5], [0.4, -0.5], [-0.4, 0], [0.4, 0], [-0.4, 0.5], [0.4, 0.5]],
    7: [[-0.4, -0.5], [0.4, -0.5], [-0.4, 0], [0, 0], [0.4, 0], [-0.4, 0.5], [0.4, 0.5]],
    8: [[-0.5, -0.4], [-0.17, -0.4], [0.17, -0.4], [0.5, -0.4], [-0.5, 0.4], [-0.17, 0.4], [0.17, 0.4], [0.5, 0.4]],
    9: [[-0.45, -0.45], [0, -0.45], [0.45, -0.45], [-0.45, 0], [0, 0], [0.45, 0], [-0.45, 0.45], [0, 0.45], [0.45, 0.45]],
    10: [[-0.6, -0.3], [-0.3, -0.3], [0, -0.3], [0.3, -0.3], [0.6, -0.3], [-0.6, 0.3], [-0.3, 0.3], [0, 0.3], [0.3, 0.3], [0.6, 0.3]]
  };
  function plate(cx, cy, R, n) {
    var b = '<circle cx="' + r1(cx) + '" cy="' + r1(cy) + '" r="' + R + '" fill="#fff" stroke="#8a8a8a" stroke-width="3"/><circle cx="' + r1(cx) + '" cy="' + r1(cy) + '" r="' + r1(R * 0.82) + '" fill="none" stroke="#d0d0d0" stroke-width="2"/>';
    var pts = PLATE_PTS[n] || [], dr = n > 9 ? R * 0.1 : n > 7 ? R * 0.12 : R * 0.14;
    for (var i = 0; i < n; i++) b += dot(cx + pts[i][0] * R * 0.95, cy + pts[i][1] * R * 0.95, dr);
    return b;
  }
  function noun(kind, n) { return Regen.objNoun(kind, n); }

  // ======================================================================== pk_plates
  // params.q: find (Find 2 plates that make 7.) | circle (Circle 2 plates that make 7.) | findc (Find 2 plates that make 6.
  // Circle them.); params.d: the whole. 4 plates (5 on the top tier); exactly one pair makes the whole.
  var PL_TIERS = [{ dlo: 4, dhi: 5, k: 4 }, { dlo: 6, dhi: 7, k: 4 }, { dlo: 8, dhi: 9, k: 4 }, { dlo: 10, dhi: 10, k: 5 }];
  function plPic(c, keyPair) {
    var R = 58, gap = 26, per = c.length > 4 ? 3 : 4, body = '';
    c.forEach(function (n, i) {
      var cx = R + (i % per) * (2 * R + gap), cy = R + Math.floor(i / per) * (2 * R + gap);
      body += '<g data-set="' + i + '">' + plate(cx, cy, R, n) + (keyPair && keyPair.indexOf(i) >= 0 ? loopCircle(cx, cy, R + 8) : '') + '</g>';
    });
    var cols = Math.min(per, c.length), rows = Math.ceil(c.length / per);
    return svgWrap(r1(cols * (2 * R + gap) - gap + 24), r1(rows * (2 * R + gap) - gap + 24), '<g transform="translate(12,12)">' + body + '</g>', 'plates of dots');
  }
  Regen.register('pk_plates', {
    label: 'Find 2 plates that make a number', grades: ['PK'], defaults: {},
    tiers: function () { return PL_TIERS; },
    ownTier: true,
    defaultTier: function (P, list) { return tierOfD(list, P.d, 'd', 1); },
    pick: function (r, t) {
      for (var tries = 0; tries < 400; tries++) {
        var N = ri(r, t.dlo, t.dhi), a = ri(r, 1, N - 1), b = N - a;
        if (a > 9 || b > 9) continue;
        var c = [a, b];
        while (c.length < t.k) c.push(ri(r, 1, Math.min(9, N)));
        var pairs = 0;
        for (var i = 0; i < c.length; i++) for (var j = i + 1; j < c.length; j++) if (c[i] + c[j] === N) pairs++;
        if (pairs !== 1) continue;
        if (new Set(c).size < c.length - 1) continue;
        c = shuffle(r, c);
        var pi = -1, pj = -1;
        for (i = 0; i < c.length && pi < 0; i++) for (j = i + 1; j < c.length; j++) if (c[i] + c[j] === N) { pi = i; pj = j; break; }
        return { N: N, c: c, pair: [pi, pj] };
      }
      throw new Error('pk_plates');
    },
    build: function (v, P) {
      var q = P.q || 'find', N = v.N, a = v.c[v.pair[0]], b = v.c[v.pair[1]], txt = a + ' and ' + b;
      var prompt = q === 'circle' ? 'Circle 2 plates that make ' + N + '.' : q === 'findc' ? 'Find 2 plates that make ' + N + '. Circle them.' : 'Find 2 plates that make ' + N + '.';
      var near = v.c.filter(function (x, i) { return v.pair.indexOf(i) < 0; });
      var steps = [{ text: 'Count the dots on each plate.', change: v.c.join(', '), say: 'Look at each plate: ' + v.c.join(', ') + '.' },
        { text: 'Find 2 plates that make ' + N + '.', change: a + ' and ' + b + ' make ' + N, say: a + ' and ' + b + ' make ' + N + '. The whole is ' + N + '.' },
        { text: 'Circle the 2 plates.', change: 'circle ' + txt, say: 'Circle ' + txt + '.' }];
      return { prompt: prompt, frame: '', picture: plPic(v.c, null), ans: [], steps: steps,
        mistake: 'Other plates do not make ' + N + ' (' + near.join(', ') + ').',
        meta: { check: 'teacher', answerText: txt, keyPicture: plPic(v.c, v.pair), max: N } };
    }
  });

  // ======================================================================== pk_side (left or right on a number line)
  // params.ask: where (Where does 43 go? Circle. | 43 goes [left / right] of 45.) | lr (Is 7 to the left or right of 5?) |
  // rows (Halfway is 500. Circle left or right. | 300 is to the [left / right] (2 lines)) | ba (On a 0 to 100 line, is 39
  // before or after the middle?). The line: its ends and its middle labeled (or 0 to 10 every number for lr).
  function sdTiers(P) {
    var a = P.ask || 'where';
    if (a === 'rows') return [{ span: 100 }, { span: 1000 }, { span: 1000, close: 1 }];
    if (a === 'ba') return [{ span: 10 }, { span: 100 }, { span: 100, close: 1 }];
    if (a === 'lr') return [{ lo: 0 }, { lo: 0, near: 1 }, { lo: 10, near: 1 }];
    return [{ lo0: 1 }, {}, { close: 1 }];
  }
  function sdLine(lo, hi, ref, every, arrowN) {
    var W = 600, L = 50, R = W - 50, y = 60, body = '', count = 10, u = (R - L) / count, step = (hi - lo) / count;
    body += '<line x1="' + (L - 16) + '" y1="' + y + '" x2="' + (R + 16) + '" y2="' + y + '" stroke="#222" stroke-width="3"/>';
    for (var i = 0; i <= count; i++) {
      var v = lo + i * step, x = L + i * u, lab = every || v === lo || v === hi || v === ref;
      body += '<line x1="' + r1(x) + '" y1="' + (y - (lab ? 13 : 8)) + '" x2="' + r1(x) + '" y2="' + (y + (lab ? 13 : 8)) + '" stroke="' + (v === ref && !every ? KEYC : '#222') + '" stroke-width="' + (lab ? 3 : 2) + '"/>';
      if (lab) body += text(x, y + 44, fmt(v), v === ref && !every ? 28 : 26, v === ref && !every ? KEYC : '#111', ' data-tick="' + v + '"');
    }
    return svgWrap(W, 116, body, 'number line');
  }
  Regen.register('pk_side', {
    label: 'Left or right on the number line', grades: ['K', 'G1', 'G2'], defaults: {},
    tiers: sdTiers,
    defaultTier: function () { return 1; },
    pick: function (r, t, P) {
      var a = P.ask || 'where';
      for (var tries = 0; tries < 300; tries++) {
        var lo, hi, ref, nums = [], sg = function () { return r() < 0.5 ? -1 : 1; };
        if (a === 'lr') {
          lo = t.lo; hi = lo + 10; ref = ri(r, lo + 1, hi - 1);
          nums.push(ref + sg() * (t.near ? ri(r, 1, 2) : ri(r, 3, 4)));
        } else if (a === 'where') {
          lo = t.lo0 ? 0 : 10 * ri(r, 1, 4); hi = lo + 10; ref = lo + 5;
          nums.push(ref + sg() * (t.close ? 1 : ri(r, 2, 4)));
        } else {
          lo = 0; hi = t.span; ref = t.span / 2;
          var unit = t.span / 10;
          for (var j = 0; j < (a === 'rows' ? 2 : 1); j++) {
            if (t.close) nums.push(ref + sg() * (unit >= 100 ? ri(r, 1, 9) : 1));
            else nums.push(ref + sg() * ri(r, 2, 4) * unit + (unit >= 10 ? ri(r, -Math.floor(unit / 2) + 1, Math.floor(unit / 2) - 1) : 0));
          }
        }
        if (nums.some(function (n) { return n <= lo || n >= hi || n === ref; })) continue;
        if (nums.length === 2 && (nums[0] === nums[1] || ((nums[0] < ref) === (nums[1] < ref) && r() < 0.7))) continue;
        return { lo: lo, hi: hi, ref: ref, nums: nums };
      }
      throw new Error('pk_side');
    },
    build: function (v, P) {
      var a = P.ask || 'where', ref = v.ref, n = v.nums[0], left = n < ref, pic = sdLine(v.lo, v.hi, ref, a === 'lr');
      var bw = a === 'ba', items = bw ? ['before', 'after'] : ['left', 'right'], word = bw ? (left ? 'before' : 'after') : (left ? 'left' : 'right');
      var why = function (x, w) { return (w === 'left' || w === 'before') ? fmt(x) + ' is greater than ' + fmt(ref) : fmt(x) + ' is less than ' + fmt(ref); };
      if (a === 'rows') {
        var rows = v.nums.map(function (x) { var w = x < ref ? 'left' : 'right'; return { text: fmt(x) + ' is to the', right: items.indexOf(w), why: why(x, w === 'left' ? 'right' : 'left') }; });
        var ansR = v.nums.map(function (x, i) { return (i + 1) + ' ' + (x < ref ? 'left' : 'right'); }).join(', ');
        return { prompt: 'Halfway is ' + fmt(ref) + '. Circle left or right.', frame: '', picture: pic, ans: [ansR],
          steps: [{ text: 'Find halfway: ' + fmt(ref) + '.', change: fmt(ref), say: 'The middle of the line is ' + fmt(ref) + '.' },
            { text: 'Less than halfway goes left.', change: 'less: left, greater: right', say: 'Compare each number with ' + fmt(ref) + '.' },
            { text: 'Circle left or right.', change: ansR, say: v.nums.map(function (x) { return fmt(x) + ' is to the ' + (x < ref ? 'left' : 'right') + '.'; }).join(' ') }],
          mistake: rows.map(function (q, i) { return (i + 1) + ' ' + items[1 - q.right] + ' = mixed up less and greater: ' + q.why; }).join('; ') + '.', choices: { style: 'rows', items: items, rows: rows }, meta: { max: v.hi } };
      }
      var prompt, pre, post;
      if (a === 'lr') { prompt = 'Is ' + n + ' to the left or right of ' + ref + '? Circle.'; pre = n + ' is to the'; post = 'of ' + ref + '.'; }
      else if (a === 'ba') { prompt = 'On a 0 to ' + fmt(v.hi) + ' line, is ' + fmt(n) + ' before or after the middle? Circle.'; pre = fmt(n) + ' is'; post = 'the middle.'; }
      else { prompt = 'Where does ' + n + ' go? Circle.'; pre = n + ' goes'; post = 'of ' + ref + '.'; }
      var steps = [{ text: bw ? 'The middle is ' + fmt(ref) + '.' : 'Find ' + ref + ' on the line.', change: fmt(ref), say: 'Put your finger on ' + fmt(ref) + '.' },
        { text: left ? fmt(n) + ' is less than ' + fmt(ref) + '.' : fmt(n) + ' is greater than ' + fmt(ref) + '.', change: left ? 'less' : 'greater', say: left ? 'Less goes to the left.' : 'Greater goes to the right.' },
        { text: 'Circle ' + word + '.', change: 'circle ' + word, say: fmt(n) + ' ' + (bw ? 'is ' + word + ' the middle.' : 'goes ' + word + ' of ' + fmt(ref) + '.') }];
      return { prompt: prompt, frame: '', picture: pic, ans: [word], steps: steps, mistake: '',
        choices: { style: 'circle', items: items, right: items.indexOf(word), why: items.map(function (w) { return w === word ? '' : why(n, w); }), pre: pre, post: post },
        meta: { max: v.hi } };
    }
  });

  // ======================================================================== pk_counton
  // params.q: end (Where do you end? | I end at [].) | land (Write where you land. | I land on [].) | circle (Circle where you
  // land.: 4 numbers); params.d: the start number. The picture: a card with the start number and the dots to count on.
  var CO_TIERS = {
    K: [{ dlo: 1, dhi: 4, klo: 1, khi: 2, max: 7 }, { dlo: 2, dhi: 7, klo: 3, khi: 4, max: 10 }, { dlo: 8, dhi: 15, klo: 3, khi: 5, min: 11, max: 20 }],
    G1: [{ dlo: 20, dhi: 44, klo: 2, khi: 4, max: 49 }, { dlo: 45, dhi: 95, klo: 5, khi: 8, min: 51, max: 99, cross: 1 }, { dlo: 96, dhi: 113, klo: 6, khi: 10, min: 101, max: 120 }]
  };
  function coPic(s, k) {
    var cw = Math.max(80, String(s).length * 22 + 30), body = '<rect x="0" y="0" width="' + cw + '" height="80" rx="10" fill="#fff8d8" stroke="#a08000" stroke-width="3"/>' + text(cw / 2, 54, s, 40, '#111');
    body += text(cw + 30, 54, '+', 36, NAVY);
    var x0 = cw + 60, d = 40, per = Math.min(k, 5);
    var g = '';
    for (var i = 0; i < k; i++) g += dot(x0 + (i % 5) * d + d / 2, (k > 5 ? 20 : 40) + Math.floor(i / 5) * d, 15, BLUE);
    body += '<g data-part="on">' + g + '</g>';
    return svgWrap(r1(x0 + per * d + 6), 86, '<g transform="translate(3,3)">' + body + '</g>', 'count on');
  }
  Regen.register('pk_counton', {
    label: 'Count on from a number', grades: ['K', 'G1'], defaults: {},
    tiers: function (P) { return CO_TIERS[P.grade === 'G1' ? 'G1' : 'K']; },
    ownTier: true,
    defaultTier: function (P, list) { return tierOfD(list, P.d, 'd', 1); },
    pick: function (r, t) {
      for (var tries = 0; tries < 300; tries++) {
        var s = ri(r, t.dlo, t.dhi), k = ri(r, t.klo, t.khi), e = s + k;
        if (e > t.max || (t.min && e < t.min)) continue;
        if (t.cross && Math.floor(s / 10) === Math.floor(e / 10)) continue;
        return { s: s, k: k };
      }
      throw new Error('pk_counton');
    },
    build: function (v, P) {
      var q = P.q || 'end', s = v.s, k = v.k, e = s + k, list = [];
      for (var i = 1; i <= k; i++) list.push(s + i);
      var prompt = 'Start at ' + s + '. Count on ' + k + '. ' + (q === 'land' ? 'Write where you land.' : q === 'circle' ? 'Circle where you land.' : 'Where do you end?');
      var steps = [{ text: 'Say ' + s + '. Do not count it.', change: String(s), say: 'Put ' + s + ' in your head.' },
        { text: 'Count on ' + k + ': touch each dot.', change: list.join(', '), say: list.join(', ') + '.' },
        { text: q === 'end' ? 'Write where you end.' : q === 'circle' ? 'Circle where you land.' : 'Write where you land.', change: q === 'circle' ? 'circle ' + e : String(e), say: 'I ' + (q === 'end' ? 'end at ' : 'land on ') + e + '.' }];
      var out = { prompt: prompt, frame: q === 'end' ? 'I end at [].' : q === 'land' ? 'I land on [].' : '', picture: coPic(s, k), ans: [String(e)], steps: steps,
        mistake: (e - 1) + ' = counted ' + s + ' as 1', meta: { max: e } };
      if (q === 'circle') {
        var wrong = [[e - 1, 'counted ' + s + ' as one of the ' + k], [e + 1, 'counted 1 too many'], [e + 10, 'counted 1 ten too many']];
        var items = [e].concat(wrong.map(function (w) { return w[0]; })), why = [''].concat(wrong.map(function (w) { return w[1]; }));
        var order = items.map(function (x, i) { return i; }).sort(function (x, y) { return items[x] - items[y]; });
        out.choices = { style: 'circle', items: order.map(function (i) { return String(items[i]); }), right: order.indexOf(0), why: order.map(function (i) { return why[i]; }) };
        out.mistake = '';
      }
      return out;
    }
  });

  // ======================================================================== pk_groups (groups of ten, and of 2, 3, 5, 50, 100)
  // params.ask:
  //   all      [] in all. (params.q: circle "Circle groups of ten. Count." (rows of 10 to loop) | pack "Each pack has 10
  //            pencils. Count the pencils." | rod "Each rod is 10 cubes. Count the cubes." | counters "Count the counters." |
  //            total "Count the groups of ten. Write the total." (no ones))
  //   tensall  Count the groups of ten. Count the ones. | [] tens and [] ones. [] in all.
  //   tens     Count the groups of ten. | [] tens (no ones)
  //   gall     G1: Count the stars. | [] groups of 10. [] in all. (params.q circle: Circle groups of 10. Count.)
  //   bags     Each bag has 10 candies. How many candies? | There are [] candies. (params.size 10, 50, 100; params.q
  //            each: There are 100 pencils in each box. How many pencils? | [] pencils)
  //   skip     Count the counters in 3s. | 3, [], [], [] (params.size 2, 3, 5, 10; params.q total: Count the cubes in 2s. |
  //            [] in all.)
  //   who      Who made the greater number? Circle the name. (K: rods and cubes) / Who has more marbles? Each bag has 10.
  //            Circle the name. (G1: bags of 10 and loose) (params.q more | fewer | greater)
  // params.obj: the lesson's things; params.d: the lesson's number (the total; skip: the last number).
  var GR_T2 = [{ dlo: 11, dhi: 19 }, { dlo: 20, dhi: 39 }, { dlo: 40, dhi: 59 }, { dlo: 60, dhi: 99 }];
  function grTiers(P) {
    var a = P.ask || 'all', z = +(P.size || 10);
    if (a === 'teen') return [{ dlo: 11, dhi: 13 }, { dlo: 14, dhi: 16 }, { dlo: 17, dhi: 19 }];
    if (a === 'skip') return [{ glo: 3, ghi: 5 }, { glo: 6, ghi: 8 }, { glo: 9, ghi: 10 }];
    if (a === 'bags') return z === 100 ? [{ glo: 2, ghi: 3 }, { glo: 4, ghi: 6 }, { glo: 7, ghi: 9 }] : z === 50 ? [{ glo: 2, ghi: 3 }, { glo: 4, ghi: 7 }, { glo: 8, ghi: 12 }, { glo: 13, ghi: 19 }] : [{ glo: 2, ghi: 3 }, { glo: 4, ghi: 6 }, { glo: 7, ghi: 9 }];
    if (a === 'who') return [{ one: 1 }, { dlo: 11, dhi: 19, close: 1 }, { dlo: 21, dhi: 60 }, { dlo: 21, dhi: 99, close: 1 }];
    if (a === 'tens' || (a === 'all' && P.q === 'total')) return [{ glo: 1, ghi: 3 }, { glo: 4, ghi: 6 }, { glo: 7, ghi: 9 }];
    return GR_T2;
  }
  var GR_THINGS = ['pencil', 'star', 'apple', 'ball', 'shell', 'crayon', 'counter', 'cube'];
  function grKind(P) { var k = String(P.obj || '').toLowerCase().replace(/ies$/, 'y').replace(/s$/, ''); return GR_THINGS.indexOf(k) >= 0 ? k : k === 'candy' ? 'sweet' : null; }
  // one pack of 10 things (2 rows of 5) at (x, y): a rounded box; size s per thing
  function pack(kind, x, y, s, n) {
    n = n || 10;
    if (kind === 'pencil' || kind === 'crayon') {   // thin things: 1 row of 10, standing up, in a box as wide as 2 rows of 5
      var w0 = 5 * s + 12, h0 = 2 * s + 12, b0 = '<rect x="' + r1(x) + '" y="' + r1(y) + '" width="' + r1(w0) + '" height="' + r1(h0) + '" rx="10" fill="#eef4fb" stroke="#2f6fbd" stroke-width="2.5"/>', dx = (w0 - 12) / 10;
      for (var k = 0; k < n; k++) b0 += Regen.drawObj(kind, x + 6 + k * dx + dx / 2, y + h0 / 2, 2 * s, 1);
      return b0;
    }
    var w = 5 * s + 12, h = 2 * s + 12, b = '<rect x="' + r1(x) + '" y="' + r1(y) + '" width="' + r1(w) + '" height="' + r1(h) + '" rx="10" fill="#eef4fb" stroke="#2f6fbd" stroke-width="2.5"/>';
    for (var i = 0; i < n; i++) b += thing(kind, x + 6 + (i % 5) * s + s / 2, y + 6 + Math.floor(i / 5) * s + s / 2, s);
    return b;
  }
  function thing(kind, cx, cy, s) { return kind === 'counter' ? dot(cx, cy, s * 0.36) : kind === 'cube' ? cubeAt(cx, cy, s * 0.78, '#3f9b3a') : Regen.drawObj(kind, cx, cy, s, 1); }
  function cubeAt(cx, cy, w, col) { return '<rect data-cube="1" x="' + r1(cx - w / 2) + '" y="' + r1(cy - w / 2) + '" width="' + r1(w) + '" height="' + r1(w) + '" fill="' + col + '" stroke="#333" stroke-width="1.5"/>'; }
  function rodAt(x, y, c) { var b = ''; for (var i = 0; i < 10; i++) b += '<rect data-cube="1" x="' + r1(x) + '" y="' + r1(y + i * c) + '" width="' + c + '" height="' + c + '" fill="#f2c300" stroke="#9a7a00" stroke-width="1.2"/>'; return b; }
  // the groups picture: g groups of 10 (look pack | rod | rows) and o loose things; key: loop each ten (rows)
  function grPic(v, P, key) {
    var look = v.look, g = v.g, o = v.o, kind = v.kind, body = '', W = 0, H = 0;
    if (look === 'rod') {
      var c = 16, x = 0;
      for (var i = 0; i < g; i++) { body += '<g data-group="10">' + rodAt(x, 0, c) + '</g>'; x += c + 12; }
      x += 14; var lo = '';
      for (i = 0; i < o; i++) lo += '<rect data-cube="1" x="' + r1(x + (i % 5) * (c + 4)) + '" y="' + r1(10 * c - c - Math.floor(i / 5) * (c + 4)) + '" width="' + c + '" height="' + c + '" fill="#f2c300" stroke="#9a7a00" stroke-width="1.2"/>';
      body += '<g data-part="loose">' + lo + '</g>';
      W = x + (o ? Math.min(o, 5) * (c + 4) : 0); H = 10 * c;
    } else if (look === 'rows') {
      var s = 30, rows = g + (o ? 1 : 0);
      for (i = 0; i < rows; i++) {
        var nn = i < g ? 10 : o, gg = '';
        for (var j = 0; j < nn; j++) gg += thing(kind, j * s + s / 2 + (j >= 5 ? 8 : 0), i * (s + 14) + s / 2 + 8, s);
        if (key && i < g) gg += loopRect(5, i * (s + 14) + 11, 10 * s - 2, s - 6);
        body += i < g ? '<g data-row="10">' + gg + '</g>' : '<g data-part="loose">' + gg + '</g>';
      }
      W = 10 * s + 18; H = rows * (s + 14) + 8;
    } else {   // packs
      var s2 = g > 6 ? 18 : 22, pw = 5 * s2 + 12, ph = 2 * s2 + 12, per = Math.min(v.cap || 9, g > 4 ? Math.ceil(g / 2) : Math.max(g, 1));
      for (i = 0; i < g; i++) body += '<g data-group="10">' + pack(kind, (i % per) * (pw + 12), Math.floor(i / per) * (ph + 12), s2) + '</g>';
      var gx = g ? per * (pw + 12) + 8 : 0, lo2 = '';
      var thin = kind === 'pencil' || kind === 'crayon';
      for (i = 0; i < o; i++) lo2 += thin ? Regen.drawObj(kind, gx + (i % 5) * 16 + 8, (i / 5 | 0) * (ph + 12) + ph / 2, 2 * s2, 1) : thing(kind, gx + (i % 3) * (s2 + 6) + s2 / 2, (i / 3 | 0) * (s2 + 6) + s2 / 2 + 4, s2);
      if (thin) { W = gx + (o ? Math.min(o, 5) * 16 : -20); H = Math.max(Math.ceil(g / per) * (ph + 12) - 12, Math.ceil(o / 5) * (ph + 12) - 12); body += '<g data-part="loose">' + lo2 + '</g>'; return svgWrap(r1(W + 12), r1(H + 12), '<g transform="translate(6,6)">' + body + '</g>', 'groups of ten'); }
      body += '<g data-part="loose">' + lo2 + '</g>';
      W = gx + (o ? Math.min(o, 3) * (s2 + 6) : -20); H = Math.max(Math.ceil(g / per) * (ph + 12) - 12, Math.ceil(o / 3) * (s2 + 6) + 4);
    }
    return svgWrap(r1(W + 12), r1(H + 12), '<g transform="translate(6,6)">' + body + '</g>', 'groups of ten');
  }
  // bags of 50 or 100 (a number on each), or plates of 2, 3, 5 (skip counting), or rods of 10
  function bagPic(g, z, word) {
    var bw = 92, bh = 96, per = g > 10 ? Math.ceil(g / 2) : Math.min(g, 5), body = '';
    if (g > 5 && g <= 10) per = Math.ceil(g / 2);
    if (g > 12) per = g > 18 ? 7 : 6;   // more than 6 or 7 in a row printed small
    for (var i = 0; i < g; i++) {
      var x = (i % per) * (bw + 12), y = Math.floor(i / per) * (bh + 12);
      body += '<g data-bag="1"><path d="M' + r1(x + 14) + ' ' + r1(y + 22) + ' L' + r1(x + bw - 14) + ' ' + r1(y + 22) + ' L' + r1(x + bw) + ' ' + r1(y + bh) + ' L' + r1(x) + ' ' + r1(y + bh) + ' Z" fill="#f3e2c0" stroke="#8a6a2a" stroke-width="3"/>' +
        '<rect x="' + r1(x + 24) + '" y="' + r1(y + 6) + '" width="' + r1(bw - 48) + '" height="18" rx="6" fill="#d9c08a" stroke="#8a6a2a" stroke-width="2"/>' +
        text(x + bw / 2, y + 72, String(z), 30, '#111', ' data-size="1"') + '</g>';
    }
    var rows = Math.ceil(g / per);
    return svgWrap(r1(per * (bw + 12) - 12 + 8), r1(rows * (bh + 12) - 12 + 8), '<g transform="translate(4,4)">' + body + '</g>', word || 'bags');
  }
  function skipPic(g, z, kind) {
    var body = '';
    if (z === 10) { var c = 16; for (var i = 0; i < g; i++) body += '<g data-group="10">' + rodAt(i * (c + 12), 0, c) + '</g>'; return svgWrap(r1(g * (c + 12) + 6), 10 * c + 6, '<g transform="translate(3,3)">' + body + '</g>', 'rods'); }
    var R = 44, per = g > 5 ? Math.ceil(g / 2) : g;
    var PTS = { 2: [[-0.35, 0], [0.35, 0]], 3: [[-0.4, 0.3], [0.4, 0.3], [0, -0.38]], 5: [[-0.45, -0.45], [0.45, -0.45], [0, 0], [-0.45, 0.45], [0.45, 0.45]] }[z];
    for (i = 0; i < g; i++) {
      var cx = R + (i % per) * (2 * R + 14), cy = R + Math.floor(i / per) * (2 * R + 14), gg = '<circle cx="' + cx + '" cy="' + cy + '" r="' + R + '" fill="#fff" stroke="#8a8a8a" stroke-width="3"/>';
      PTS.forEach(function (p) { gg += kind === 'cube' ? cubeAt(cx + p[0] * R * 0.95, cy + p[1] * R * 0.95, R * 0.34, '#3f9b3a') : dot(cx + p[0] * R * 0.95, cy + p[1] * R * 0.95, R * 0.17); });
      body += '<g data-group="' + z + '">' + gg + '</g>';
    }
    return svgWrap(r1(per * (2 * R + 14) - 14 + 8), r1(Math.ceil(g / per) * (2 * R + 14) - 14 + 8), '<g transform="translate(4,4)">' + body + '</g>', 'groups');
  }
  // who has more: two named sets (K: rods and cubes; G1: packs of 10 and loose)
  function whoPic(v, P) {
    var body = '', x = 0, H = 0;
    var parts = v.names.map(function (nm, k) {
      var n = v.nums[k], inner = grPic({ look: v.look, g: Math.floor(n / 10), o: n % 10, kind: v.kind, cap: 4 }, P, false);
      return { nm: nm, w: +/width="([\d.]+)"/.exec(inner)[1], h: +/height="([\d.]+)"/.exec(inner)[1], svg: inner.replace(/^<svg[^>]*>/, '').replace(/<\/svg>$/, '') };
    });
    // 2 wide sets side by side printed at about half size: they go one under the other, tens under tens
    if (parts.reduce(function (a, p) { return a + Math.max(p.w, 130); }, 40 * (parts.length - 1)) > 720) {
      var y = 0, wide = Math.max.apply(null, parts.map(function (p) { return p.w; }));
      parts.forEach(function (p, k) {
        body += '<text x="96" y="' + r1(y + p.h / 2 + 9) + '" text-anchor="end" font-size="26" font-weight="700" font-family="Andika, sans-serif" fill="' + NAVY + '">' + p.nm + '</text><g data-set="' + k + '" transform="translate(110,' + r1(y) + ')">' + p.svg + '</g>';
        y += p.h + 26;
      });
      return svgWrap(r1(wide + 114), r1(y - 22), body, 'who has more');
    }
    v.names.forEach(function (nm, k) {
      var n = v.nums[k], g = Math.floor(n / 10), o = n % 10, sub = { look: v.look, g: g, o: o, kind: v.kind };
      var inner = grPic(sub, P, false), w = +/width="([\d.]+)"/.exec(inner)[1], h = +/height="([\d.]+)"/.exec(inner)[1];
      var svgBody = inner.replace(/^<svg[^>]*>/, '').replace(/<\/svg>$/, '');
      var cw = Math.max(w, 130);   // room for the name
      body += text(x + cw / 2, 28, nm, 26, NAVY) + '<g data-set="' + k + '" transform="translate(' + r1(x + (cw - w) / 2) + ',40)">' + svgBody + '</g>';
      x += cw + 40; H = Math.max(H, h + 40);
    });
    return svgWrap(r1(x - 40), r1(H + 4), body, 'who has more');
  }
  Regen.register('pk_groups', {
    label: 'Count groups of ten (and of 2, 3, 5, 50, 100)', grades: ['K', 'G1', 'G2'], defaults: {},
    tiers: grTiers,
    ownTier: true,
    defaultTier: function (P, list) {
      var a = P.ask || 'all', z = +(P.size || 10);
      if (a === 'who') return P.grade === 'K' ? 1 : 2;
      if (P.d == null) return 1;
      if (a === 'skip' || a === 'bags' || a === 'tens' || (a === 'all' && P.q === 'total')) return tierOfD(list, a === 'tens' ? P.d : Math.round(P.d / z), 'g', 1);
      return Math.max(1, Math.min(list.length - 2, tierOfD(list, P.d, 'd', 1)));
    },
    pick: function (r, t, P) {
      var a = P.ask || 'all', z = +(P.size || 10), kind = grKind(P);
      for (var tries = 0; tries < 300; tries++) {
        if (a === 'who') {
          var x = t.one ? ri(r, 3, 9) : ri(r, t.dlo, t.dhi), y = t.one ? ri(r, 11, 19) : ri(r, t.dlo, t.dhi);
          if (x === y || (x % 10 === 0 && x < 20) || (y % 10 === 0 && y < 20)) continue;
          var sameT = Math.floor(x / 10) === Math.floor(y / 10);
          if (!!t.close !== sameT) continue;
          if (r() < 0.5) { var sw = x; x = y; y = sw; }
          return { nums: [x, y], names: shuffle(r, K.NAMES).slice(0, 2), look: P.grade === 'K' ? 'rod' : 'pack', kind: kind || 'counter' };
        }
        if (a === 'skip') return { g: ri(r, t.glo, t.ghi), z: z, kind: kind === 'cube' ? 'cube' : 'counter' };
        if (a === 'bags') return { g: ri(r, t.glo, t.ghi), z: z };
        var g, o;
        if (t.glo) { g = ri(r, t.glo, t.ghi); o = 0; }
        else { var n = ri(r, t.dlo, t.dhi); g = Math.floor(n / 10); o = n % 10; if (!o && a !== 'all') continue; if (!o && P.q === 'circle') continue; }
        if (g < 1) continue;
        var look = P.q === 'rod' || a === 'teen' ? 'rod' : (P.q === 'circle' || a === 'gall' && P.q === 'circle') ? 'rows' : 'pack';
        if (look === 'rows' && g > 6) continue;
        return { g: g, o: o, look: look, kind: look === 'rod' ? 'cube' : (kind || (P.q === 'counters' ? 'counter' : look === 'rows' ? 'star' : 'pencil')) };
      }
      throw new Error('pk_groups');
    },
    build: function (v, P) {
      var a = P.ask || 'all', z = +(P.size || 10), q = P.q || '', steps, prompt, frame = '', ans, pic, key = null;
      if (a === 'who') {
        var w = q === 'fewer' ? 'fewer' : q === 'more' ? 'more' : 'greater', x = v.nums[0], y = v.nums[1];
        var win = (w === 'fewer' ? x < y : x > y) ? 0 : 1, things = noun(v.kind, 2);
        var ow = P.obj || things;
        prompt = w === 'greater' ? 'Who made the greater number? Circle the name.' : v.names[0] + ' and ' + v.names[1] + ' have ' + ow + '. Each bag has 10 ' + ow + '. Who has ' + w + '? Circle the name.';
        var nm = v.names;
        steps = [{ text: 'Count ' + nm[0] + '\'s tens and ones.', change: String(x), say: nm[0] + ' has ' + pvW(Math.floor(x / 10), 'ten') + ' and ' + pvW(x % 10, 'one') + ': ' + x + '.' },
          { text: 'Count ' + nm[1] + '\'s tens and ones.', change: String(y), say: nm[1] + ' has ' + pvW(Math.floor(y / 10), 'ten') + ' and ' + pvW(y % 10, 'one') + ': ' + y + '.' },
          { text: 'Compare. Circle the name.', change: 'circle ' + nm[win], say: (w === 'fewer' ? Math.min(x, y) + ' is less than ' + Math.max(x, y) : Math.max(x, y) + ' is greater than ' + Math.min(x, y)) + '. ' + nm[win] + '.' }];
        return { prompt: prompt, frame: '', picture: whoPic(v, P), ans: [nm[win]], steps: steps, mistake: '',
          choices: { style: 'circle', items: nm.slice(), right: win, why: nm.map(function (n2, i) { return i === win ? '' : n2 + ' has ' + v.nums[i]; }) }, meta: { max: Math.max(x, y) } };
      }
      if (a === 'skip') {
        var list = []; for (var i = 1; i <= v.g; i++) list.push(i * z);
        var obj = v.kind === 'cube' ? 'cubes' : 'counters', N = v.g * z;
        pic = skipPic(v.g, z, v.kind);
        if (q === 'total') {
          prompt = 'Count the ' + obj + ' in ' + z + 's.'; frame = '[] in all.'; ans = [String(N)];
        } else {
          prompt = z === 10 ? 'Count the rods in 10s.' : 'Count the ' + obj + ' in ' + z + 's.';
          frame = z + ', ' + list.slice(1).map(function () { return '[]'; }).join(', '); ans = list.slice(1).map(String);
        }
        steps = [{ text: 'Each group has ' + z + '.', change: z + ' in each', say: 'Count ' + z + ' in one group.' },
          { text: 'Count in ' + z + 's. Touch each group.', change: list.join(', '), say: list.join(', ') + '.' },
          { text: q === 'total' ? 'Write how many in all.' : 'Write the numbers.', change: q === 'total' ? String(N) : list.slice(1).join(', '), say: 'There are ' + N + ' in all.' }];
        return { prompt: prompt, frame: frame, picture: pic, ans: ans, steps: steps, mistake: q === 'total' ? (N - z) + ' = missed a group' : 'Count on ' + z + ' each time, not 1.', meta: { max: N } };
      }
      if (a === 'bags') {
        var N2 = v.g * z, obj2 = P.obj || (z === 10 ? 'candies' : z === 50 ? 'cards' : 'pencils'), bag = P.bag || (z === 50 ? 'pack' : z === 100 ? 'box' : 'bag'), list2 = [];
        for (i = 1; i <= v.g; i++) list2.push(fmt(i * z));
        prompt = q === 'each' ? 'There are ' + z + ' ' + obj2 + ' in each ' + bag + '. How many ' + obj2 + '?' : 'Each ' + bag + ' has ' + z + ' ' + obj2 + '. How many ' + obj2 + '?';
        frame = q === 'there' ? 'There are [] ' + obj2 + '.' : '[] ' + obj2;
        steps = [{ text: 'Each ' + bag + ' has ' + z + '.', change: String(z), say: 'Count in ' + z + 's.' },
          { text: 'Count in ' + z + 's. Touch each ' + bag + '.', change: list2.join(', '), say: list2.join(', ') + '.' },
          { text: 'Write how many.', change: fmt(N2), say: 'There are ' + fmt(N2) + ' ' + obj2 + '.' }];
        return { prompt: prompt, frame: frame, picture: bagPic(v.g, z, bag + 's'), ans: [fmt(N2)], steps: steps, mistake: v.g + ' = counted the ' + bag + 's, not in ' + z + 's', meta: { max: N2 } };
      }
      var g = v.g, o = v.o, tot = 10 * g + o, things2 = noun(v.kind, 2), tensW = g === 1 ? 'ten' : 'tens', onesW = o === 1 ? 'one' : 'ones';
      pic = grPic(v, P, false);
      if (v.look === 'rows') key = grPic(v, P, true);
      if (a === 'teen') { prompt = q === 'complete' ? 'Count the tens. Count the ones. Complete.' : 'How many tens? How many ones?'; frame = q === 'complete' ? '[] ten and [] ones' : '[] ten [] ones'; ans = [String(g), String(o)]; }
      else if (a === 'tensall') { prompt = 'Count the groups of ten. Count the ones.'; frame = '[] ' + tensW + ' and [] ' + onesW + '. [] in all.'; ans = [String(g), String(o), String(tot)]; }
      else if (a === 'tens') { prompt = 'Count the groups of ten.'; frame = '[] tens'; ans = [String(g)]; }
      else if (a === 'gall') { prompt = q === 'circle' ? 'Circle groups of 10. Count.' : 'Count the ' + things2 + '.'; frame = '[] groups of 10. [] in all.'; ans = [String(g), String(tot)]; }
      else {
        prompt = q === 'circle' ? 'Circle groups of ten. Count.' : q === 'pack' ? 'Each pack has 10 ' + things2 + '. Count the ' + things2 + '.' : q === 'rod' ? 'Each rod is 10 cubes. Count the cubes.'
          : q === 'total' ? 'Count the groups of ten. Write the total.' : 'Count the ' + things2 + '.';
        frame = '[] in all.'; ans = [String(tot)];
      }
      var tl = []; for (i = 1; i <= g; i++) tl.push(10 * i);
      var ol = []; for (i = 1; i <= o; i++) ol.push(10 * g + i);
      steps = [{ text: q === 'circle' ? 'Circle each group of ten.' : 'Find the groups of ten.', change: g + ' ' + tensW, say: 'There ' + (g === 1 ? 'is 1 ten' : 'are ' + g + ' tens') + '.' },
        { text: 'Count in tens.', change: tl.join(', '), say: tl.join(', ') + '.' }];
      if (o) steps.push({ text: 'Count on the ones.', change: ol.join(', '), say: o + ' ' + onesW + ': ' + ol.join(', ') + '.' });
      steps.push({ text: 'Write the numbers.', change: ans.join(', '), say: a === 'tens' ? g + ' ' + tensW + '.' : g + ' ' + tensW + (o ? ' and ' + o + ' ' + onesW : '') + ' is ' + tot + '.' });
      var out = { prompt: prompt, frame: frame, picture: pic, ans: ans, steps: steps,
        mistake: a === 'tens' ? (10 * g) + ' = counted the things, not the groups' : (g + o) + ' = counted each ten as 1', meta: { max: tot } };
      if (key) out.meta.keyPicture = key;
      return out;
    }
  });

  // ======================================================================== pk_sort (sorting by color, size, shape, holes)
  // buttons: color red | blue | yellow | green, size big | small, shape round | square, holes 2 | 4.
  // params.ask:
  //   all    Circle all the red buttons. / Circle all the buttons with 2 holes. (a teacher check; params.attr color | size |
  //          shape | holes, params.val the lesson's value)
  //   odd    Circle the odd one out. / Circle the one that does not belong. (params.q not) (things: 3 of a kind and 1 other)
  //   rule   My rule is: all red. Circle the one that does not belong. (params.q in: Circle the one that belongs.)
  //   hoops  Circle the rule. (2 hoops; circle color, size, shape or holes) (params.q how: How have the buttons been sorted?)
  //   count  Count only the red cubes. | There are [] red cubes. (params.obj cubes | counters; params.val the color)
  var COLS = { red: '#e04a3a', blue: '#2f6fbd', yellow: '#f2c300', green: '#3f9b3a' };
  var VALS = { color: ['red', 'blue', 'yellow', 'green'], size: ['big', 'small'], shape: ['round', 'square'], holes: ['2', '4'] };
  function button(b, cx, cy) {
    var R = b.size === 'big' ? 30 : 19, out = '<g data-btn="1">';
    out += b.shape === 'round' ? '<circle cx="' + r1(cx) + '" cy="' + r1(cy) + '" r="' + R + '" fill="' + COLS[b.color] + '" stroke="#333" stroke-width="2.5"/>'
      : '<rect x="' + r1(cx - R) + '" y="' + r1(cy - R) + '" width="' + 2 * R + '" height="' + 2 * R + '" rx="5" fill="' + COLS[b.color] + '" stroke="#333" stroke-width="2.5"/>';
    var hr = R * 0.17, hd = R * 0.34, pts = b.holes === '2' ? [[-1, 0], [1, 0]] : [[-1, -1], [1, -1], [-1, 1], [1, 1]];
    pts.forEach(function (p) { out += '<circle data-hole="1" cx="' + r1(cx + p[0] * hd) + '" cy="' + r1(cy + p[1] * hd) + '" r="' + r1(hr) + '" fill="#fff" stroke="#333" stroke-width="1.2"/>'; });
    return out + '</g>';
  }
  function randBtn(r, fix, vary) {
    var b = {};
    Object.keys(VALS).forEach(function (k) { b[k] = fix[k] != null ? fix[k] : (vary.indexOf(k) >= 0 ? pick(r, VALS[k]) : VALS[k][0]); });
    return b;
  }
  function btnRow(list, keyIdx, cell) {
    cell = cell || 76;
    var per = list.length > 6 ? Math.ceil(list.length / 2) : list.length, body = '';
    list.forEach(function (b, i) {
      var cx = (i % per) * cell + cell / 2, cy = Math.floor(i / per) * cell + cell / 2;
      body += '<g data-set="' + i + '">' + button(b, cx, cy) + (keyIdx && keyIdx.indexOf(i) >= 0 ? loopCircle(cx, cy, 38) : '') + '</g>';
    });
    return svgWrap(per * cell + 4, Math.ceil(list.length / per) * cell + 4, '<g transform="translate(2,2)">' + body + '</g>', 'buttons');
  }
  var CATS = { fruit: ['apple', 'orange', 'banana', 'strawberry', 'date'], animal: ['fish', 'frog', 'duck', 'chick', 'bird', 'camel', 'sheep', 'cow'], toy: ['car', 'ball', 'balloon'] };
  function attrWords(attr, val) { return attr === 'holes' ? 'buttons with ' + val + ' holes' : val + ' buttons'; }
  function stTiers(P) {
    var a = P.ask || 'all';
    if (a === 'odd') return [{ k: 3 }, { k: 4 }, { k: 4, btn: 1 }];
    if (a === 'count') return [{ nlo: 2, nhi: 4, others: 2, cols: 2 }, { nlo: 5, nhi: 7, others: 3, cols: 2 }, { nlo: 8, nhi: 10, others: 4, cols: 3 }];
    if (a === 'hoops') return [{ k: 4, vary: 0 }, { k: 6, vary: 1 }, { k: 8, vary: 2 }];
    if (a === 'rule') return [{ k: 3, vary: 0 }, { k: 4, vary: 1 }, { k: 4, vary: 3, need: 2 }];
    return [{ k: 5, right: 2, vary: 1 }, { k: 7, right: 3, vary: 2 }, { k: 9, right: 4, vary: 3 }];
  }
  Regen.register('pk_sort', {
    label: 'Sorting: circle all, odd one out, the rule', grades: ['PK', 'K'], defaults: {},
    tiers: stTiers,
    ownTier: true,
    defaultTier: function (P, list) { return P.ask === 'count' ? tierOfD(list, P.d, 'n', 1) : 1; },
    pick: function (r, t, P) {
      // the rule to find is a new one each time (color, size, shape, holes): with the lesson's own rule the answer is always the same
      var a = P.ask || 'all', attr = a === 'hoops' ? pick(r, Object.keys(VALS)) : P.attr || 'color', others = Object.keys(VALS).filter(function (k) { return k !== attr; });
      for (var tries = 0; tries < 400; tries++) {
        if (a === 'odd' && t.btn) {
          // 4 buttons: 3 share one attribute, the odd one does not; the others vary, so no other button stands alone
          var oa = pick(r, ['color', 'size', 'shape', 'holes']), ov = shuffle(r, VALS[oa]).slice(0, 2), bl = [];
          for (var q2 = 0; q2 < 4; q2++) { var fo = {}; fo[oa] = q2 === 0 ? ov[1] : ov[0]; bl.push(randBtn(r, fo, Object.keys(VALS).filter(function (k) { return k !== oa; }))); }
          bl = shuffle(r, bl);
          var oddI = bl.findIndex(function (b) { return b[oa] === ov[1]; });
          var lone = Object.keys(VALS).filter(function (k) { return k !== oa; }).some(function (k) { var cnt = {}; bl.forEach(function (b) { cnt[b[k]] = (cnt[b[k]] || 0) + 1; }); return Object.keys(cnt).some(function (x) { return cnt[x] === 1 && Object.keys(cnt).length === 2; }); });
          if (lone) continue;
          return { btns: bl, odd: oddI, oa: oa };
        }
        if (a === 'odd') {
          var cats = Object.keys(CATS).filter(function (c) { return CATS[c].length >= t.k - 1; }), ca = pick(r, cats), cb = pick(r, Object.keys(CATS).filter(function (c) { return c !== ca; }));
          var kinds = shuffle(r, CATS[ca]).slice(0, t.k - 1).concat([pick(r, CATS[cb])]);
          kinds = shuffle(r, kinds);
          return { kinds: kinds, odd: kinds.findIndex(function (x) { return CATS[cb].indexOf(x) >= 0; }) };
        }
        if (a === 'count') {
          var n = ri(r, t.nlo, t.nhi), col = P.val || 'red', pal = ['red', 'yellow', 'blue'].filter(function (c) { return c !== col; }).slice(0, t.cols - 1), list = [];
          for (var i = 0; i < n; i++) list.push(col);
          for (i = 0; i < t.others + ri(r, 0, 1); i++) list.push(pick(r, pal));
          list = shuffle(r, list);
          if (list[0] === col && list[1] === col && list[2] === col) continue;
          return { list: list, n: n, col: col };
        }
        var vary = shuffle(r, others).slice(0, t.vary);
        if (a === 'hoops') {
          var vals = shuffle(r, VALS[attr]).slice(0, 2), A = [], B = [], k2 = t.k / 2;
          for (i = 0; i < k2; i++) { var fa = {}; fa[attr] = vals[0]; A.push(randBtn(r, fa, vary)); var fb = {}; fb[attr] = vals[1]; B.push(randBtn(r, fb, vary)); }
          // no other attribute may split the hoops too
          var bad = vary.some(function (k) { var sa = new Set(A.map(function (b) { return b[k]; })), sb = new Set(B.map(function (b) { return b[k]; })); return sa.size === 1 && sb.size === 1; });
          if (bad) continue;
          return { A: A, B: B, attr: attr, vary: vary };
        }
        if (a === 'rule') {
          var val = P.val || pick(r, VALS[attr]), q = P.q === 'in' ? 'in' : 'not', list2 = [], fixv = {};
          var otherVal = VALS[attr].filter(function (x) { return x !== val; });
          for (i = 0; i < t.k; i++) { fixv = {}; fixv[attr] = q === 'in' ? pick(r, otherVal) : val; list2.push(randBtn(r, fixv, vary)); }
          var j = ri(r, 0, t.k - 1); fixv = {}; fixv[attr] = q === 'in' ? val : pick(r, otherVal); list2[j] = randBtn(r, fixv, vary);
          if (t.need && others.filter(function (k) { return new Set(list2.map(function (b) { return b[k]; })).size > 1; }).length < t.need) continue;
          return { list: list2, right: j, attr: attr, val: val };
        }
        // all
        var val2 = P.val || pick(r, VALS[attr]), other2 = VALS[attr].filter(function (x) { return x !== val2; }), list3 = [];
        for (i = 0; i < t.k; i++) { var f3 = {}; f3[attr] = i < t.right ? val2 : pick(r, other2); list3.push(randBtn(r, f3, vary)); }
        list3 = shuffle(r, list3);
        if (list3.filter(function (b) { return b[attr] === val2; }).length !== t.right) continue;
        return { list: list3, attr: attr, val: val2 };
      }
      throw new Error('pk_sort');
    },
    build: function (v, P) {
      var a = P.ask || 'all', steps, prompt;
      if (a === 'odd' && v.btns) {
        var bn = v.btns.map(function (b, i) { return 'button ' + (i + 1); }), ob = v.btns[v.odd], same = v.btns[(v.odd + 1) % 4][v.oa];
        var sw = function (b) { return v.oa === 'holes' ? b.holes + ' holes' : b[v.oa]; };
        prompt = P.q === 'not' ? 'Circle the one that does not belong.' : 'Circle the odd one out.';
        steps = [{ text: 'Look at the color, size, shape and holes.', change: v.btns.map(sw).join(', '), say: 'What is the same for 3 buttons?' },
          { text: '3 buttons are ' + (v.oa === 'holes' ? 'with ' + same + ' holes' : same) + '.', change: 'all ' + (v.oa === 'holes' ? same + ' holes' : same), say: 'The rule is ' + v.oa + '.' },
          { text: 'Circle the one that is different.', change: 'circle ' + bn[v.odd], say: bn[v.odd] + ' is ' + sw(ob) + '.' }];
        return { prompt: prompt, frame: '', picture: btnRow(v.btns, null), ans: [bn[v.odd]], steps: steps, mistake: '',
          choices: { style: 'picture', items: bn, right: v.odd, why: bn.map(function (n, i) { return i === v.odd ? '' : 'it is ' + sw(v.btns[i]) + ', like 2 others'; }) },
          meta: { keyPicture: btnRow(v.btns, [v.odd]), max: 4 } };
      }
      if (a === 'odd') {
        var names = v.kinds.map(function (k) { return 'the ' + noun(k, 1); }), s = 70, body = '';
        v.kinds.forEach(function (k, i) { body += '<g data-set="' + i + '">' + Regen.drawObj(k, i * (s + 24) + s / 2, s / 2 + 6, s) + '</g>'; });
        var keyB = body.replace('<g data-set="' + v.odd + '">', '<g data-set="' + v.odd + '">' + loopRect(v.odd * (s + 24), 6, s, s));
        var W = v.kinds.length * (s + 24) - 24 + 24, Hh = s + 24;
        var oddK = v.kinds[v.odd], rest = v.kinds.filter(function (k, i) { return i !== v.odd; }), catOf = function (k) { return Object.keys(CATS).filter(function (c) { return CATS[c].indexOf(k) >= 0; })[0]; };
        var cw = { fruit: 'fruits', animal: 'animals', toy: 'toys' };
        prompt = P.q === 'not' ? 'Circle the one that does not belong.' : 'Circle the odd one out.';
        steps = [{ text: 'Look at each one.', change: v.kinds.map(function (k) { return noun(k, 1); }).join(', '), say: 'Say what each one is.' },
          { text: 'Find what is the same.', change: 'all ' + cw[catOf(rest[0])], say: 'These are ' + cw[catOf(rest[0])] + '.' },
          { text: 'Circle the one that is different.', change: 'circle the ' + noun(oddK, 1), say: 'The ' + noun(oddK, 1) + ' is not one of the ' + cw[catOf(rest[0])] + '.' }];
        return { prompt: prompt, frame: '', picture: svgWrap(W, Hh, '<g transform="translate(12,6)">' + body + '</g>', 'things'), ans: [names[v.odd]], steps: steps, mistake: '',
          choices: { style: 'picture', items: names, right: v.odd, why: names.map(function (n, i) { return i === v.odd ? '' : 'it is one of the ' + cw[catOf(rest[0])]; }) },
          meta: { keyPicture: svgWrap(W, Hh, '<g transform="translate(12,6)">' + keyB + '</g>', 'things'), max: v.kinds.length } };
      }
      if (a === 'count') {
        var obj = P.obj === 'counters' ? 'counters' : 'cubes', c = 46, pb = '', per = v.list.length > 9 ? Math.ceil(v.list.length / 2) : v.list.length;
        v.list.forEach(function (col, i) {
          var cx = (i % per) * (c + 10) + c / 2, cy = Math.floor(i / per) * (c + 12) + c / 2;
          pb += obj === 'counters' ? '<circle data-col="1" cx="' + r1(cx) + '" cy="' + r1(cy) + '" r="' + r1(c * 0.45) + '" fill="' + COLS[col] + '" stroke="#333" stroke-width="2"/>'
            : '<rect data-col="1" x="' + r1(cx - c / 2) + '" y="' + r1(cy - c / 2) + '" width="' + c + '" height="' + c + '" fill="' + COLS[col] + '" stroke="#333" stroke-width="2"/>';
        });
        var rowsN = Math.ceil(v.list.length / per);
        var cnt = []; for (var i = 1; i <= v.n; i++) cnt.push(i);
        steps = [{ text: 'Find only the ' + v.col + ' ' + obj + '.', change: v.col + ' only', say: 'Touch only the ' + v.col + ' ones.' },
          { text: 'Count them.', change: cnt.join(', '), say: cnt.join(', ') + '.' },
          { text: 'Write how many.', change: String(v.n), say: thereAre(v.n) + ' ' + v.col + ' ' + obj + '.' }];
        return { prompt: 'Count only the ' + v.col + ' ' + obj + '.', frame: 'There are [] ' + v.col + ' ' + obj + '.', picture: svgWrap(per * (c + 10) - 10 + 8, rowsN * (c + 12) - 12 + 8, '<g transform="translate(4,4)">' + pb + '</g>', obj),
          ans: [String(v.n)], steps: steps, mistake: v.list.length + ' = counted all the ' + obj, meta: { max: v.list.length } };
      }
      if (a === 'hoops') {
        var cell = 70, pad = 35, hw = 2 * cell + 2 * pad, hh = Math.ceil(v.A.length / 2) * cell + 2 * pad, hb = '';   // pad: the corner of a big square button stays inside the hoop
        [v.A, v.B].forEach(function (L, h) {
          var x0 = h * (hw + 30), g = '';
          L.forEach(function (b, i) { g += button(b, x0 + pad + (i % 2) * cell + cell / 2, pad + Math.floor(i / 2) * cell + cell / 2); });
          hb += '<ellipse cx="' + r1(x0 + hw / 2) + '" cy="' + r1(hh / 2) + '" rx="' + r1(hw / 2) + '" ry="' + r1(hh / 2) + '" fill="none" stroke="#7a4fb0" stroke-width="4"/><g data-part="hoop' + h + '">' + g + '</g>';
        });
        var items = v.attr === 'holes' ? ['color', 'size', 'holes'] : ['color', 'size', 'shape'];
        if (items.indexOf(v.attr) < 0) items[2] = v.attr;
        var va = v.A[0][v.attr], vb = v.B[0][v.attr], say = v.attr === 'holes' ? va + ' holes and ' + vb + ' holes' : va + ' and ' + vb;
        prompt = P.q === 'how' ? 'How have the buttons been sorted? Circle.' : 'Circle the rule.';
        steps = [{ text: 'Look at one hoop. What is the same?', change: v.attr === 'holes' ? 'all ' + va + ' holes' : 'all ' + va, say: 'In this hoop they all ' + (v.attr === 'holes' ? 'have ' + va + ' holes' : 'are ' + va) + '.' },
          { text: 'Look at the other hoop.', change: v.attr === 'holes' ? 'all ' + vb + ' holes' : 'all ' + vb, say: 'In the other hoop they all ' + (v.attr === 'holes' ? 'have ' + vb + ' holes' : 'are ' + vb) + '.' },
          { text: 'Circle the rule.', change: 'circle ' + v.attr, say: 'They are sorted by ' + v.attr + ': ' + say + '.' }];
        return { prompt: prompt, frame: '', picture: svgWrap(2 * hw + 30 + 8, hh + 8, '<g transform="translate(4,4)">' + hb + '</g>', 'sorted buttons'), ans: [v.attr], steps: steps, mistake: '',
          choices: { style: 'circle', items: items, right: items.indexOf(v.attr), why: items.map(function (w) { return w === v.attr ? '' : 'each hoop has more than one ' + w; }) }, meta: { max: v.A.length * 2 } };
      }
      if (a === 'rule') {
        var nm = v.list.map(function (b, i) { return 'button ' + (i + 1); }), inQ = P.q === 'in', rw = v.attr === 'holes' ? 'all have ' + v.val + ' holes' : 'all ' + v.val;
        prompt = 'My rule is: ' + rw + '. ' + (inQ ? 'Circle the one that belongs.' : 'Circle the one that does not belong.');
        steps = [{ text: 'Check each button: ' + (v.attr === 'holes' ? v.val + ' holes?' : v.val + '?'), change: v.list.map(function (b) { return b[v.attr] === v.val ? 'yes' : 'no'; }).join(', '), say: 'Look at each button.' },
          { text: inQ ? 'Find the one that fits the rule.' : 'Find the one that does not fit.', change: nm[v.right], say: 'Only one is ' + (inQ ? '' : 'not ') + (v.attr === 'holes' ? 'with ' + v.val + ' holes' : v.val) + '.' },
          { text: 'Circle it.', change: 'circle ' + nm[v.right], say: 'Circle ' + nm[v.right] + '.' }];
        return { prompt: prompt, frame: '', picture: btnRow(v.list, null), ans: [nm[v.right]], steps: steps, mistake: '',
          choices: { style: 'picture', items: nm, right: v.right, why: nm.map(function (n, i) { return i === v.right ? '' : (inQ ? 'it is not ' : 'it is ') + (v.attr === 'holes' ? v.list[i].holes + ' holes' : v.list[i][v.attr]); }) },
          meta: { keyPicture: btnRow(v.list, [v.right]), max: v.list.length } };
      }
      var right = v.list.map(function (b, i) { return b[v.attr] === v.val ? i : -1; }).filter(function (i) { return i >= 0; });
      var txt = 'the ' + right.length + ' ' + attrWords(v.attr, v.val);
      prompt = v.attr === 'holes' ? 'Circle all the buttons with ' + v.val + ' holes.' : 'Circle all the ' + v.val + ' buttons.';
      steps = [{ text: 'Look at each button.', change: v.list.length + ' buttons', say: (v.attr === 'holes' ? 'Does it have ' + v.val + ' holes' : 'Is it ' + v.val) + '?' },
        { text: 'Circle each one that fits.', change: right.length + ' fit', say: 'Count them: ' + right.length + '.' },
        { text: 'Check you circled them all.', change: txt, say: 'I circled ' + txt + '.' }];
      return { prompt: prompt, frame: '', picture: btnRow(v.list, null), ans: [], steps: steps, mistake: 'Circle every one that fits, not just one.',
        meta: { check: 'teacher', answerText: txt, keyPicture: btnRow(v.list, right), max: v.list.length } };
    }
  });

  // ======================================================================== pk_drawpv (draw a number with tens and ones)
  // params.how: base10 (Draw base 10 to show 47.) | counters (Draw counters to show 423.) | lines (Draw 43 with lines and
  // dots.) | tens (Draw tens and ones to show 23.); params.box: the boxes "[] tens and [] ones" (else a teacher check);
  // params.box 'plus' / 'and' (regen-80 round 6): "47 = [] + []" / "[] and []" with params.q 'with' (Draw 47 with tens and
  // ones. Then complete.) or 'parts' (Draw tens and ones to show 26. Write the parts.);
  // params.d: the number. The picture: an empty place value chart (Tens Ones, or Hundreds Tens Ones); the key draws it.
  var DP2 = [{ dlo: 11, dhi: 19 }, { dlo: 20, dhi: 39 }, { dlo: 40, dhi: 69 }, { dlo: 70, dhi: 99 }];
  var DP3 = [{ dlo: 101, dhi: 299 }, { dlo: 300, dhi: 599 }, { dlo: 600, dhi: 999 }];
  function dpTiers(P) { return ({ G2: 1, G3: 1 }[P.grade] && P.how !== 'lines' && !P.box) ? DP3 : DP2; }
  function dpChart(n, D, how, key) {
    var cw = D === 3 ? 170 : 190, ch = 190, heads = D === 3 ? ['Hundreds', 'Tens', 'Ones'] : ['Tens', 'Ones'], body = '';
    var digs = [Math.floor(n / 100), Math.floor(n / 10) % 10, n % 10].slice(3 - D);
    heads.forEach(function (h, i) {
      var x = i * cw, k = D - 1 - i;
      body += '<rect x="' + x + '" y="0" width="' + cw + '" height="34" fill="' + K.PV_COLOR[k] + '" stroke="#555" stroke-width="1.5"/>' + text(x + cw / 2, 25, h, 20, '#fff') +
        '<rect x="' + x + '" y="34" width="' + cw + '" height="' + ch + '" fill="#fff" stroke="#555" stroke-width="1.5"/>';
      if (!key) return;
      var d = digs[i], g = '', place = Math.pow(10, k);
      for (var j = 0; j < d; j++) {
        if (how === 'counters') {
          var cx = x + 26 + (j % 4) * 40, cy = 34 + 26 + Math.floor(j / 4) * 40;
          g += '<g data-pv="' + place + '"><circle cx="' + cx + '" cy="' + cy + '" r="17" fill="' + K.PV_COLOR[k] + '" stroke="#222" stroke-width="1.5"/>' + text(cx, cy + 5, String(place), place >= 100 ? 11 : 13, '#fff') + '</g>';
        } else if (how === 'lines') {
          if (k === 1) g += '<line data-pv="10" x1="' + (x + 16 + j * 18) + '" y1="48" x2="' + (x + 16 + j * 18) + '" y2="' + (34 + ch - 14) + '" stroke="' + BLUE + '" stroke-width="5" stroke-linecap="round"/>';
          else g += '<circle data-pv="1" cx="' + (x + 24 + (j % 4) * 40) + '" cy="' + (34 + 30 + Math.floor(j / 4) * 40) + '" r="9" fill="' + BLUE + '"/>';
        } else {
          if (k === 2) { var fx = x + 10 + (j % 3) * 52, fy = 44 + Math.floor(j / 3) * 52; g += '<rect data-pv="100" x="' + fx + '" y="' + fy + '" width="48" height="48" fill="#8cc63f" stroke="#4a7a1a" stroke-width="1.5"/>'; }
          else if (k === 1) g += '<rect data-pv="10" x="' + (x + 10 + j * 18) + '" y="44" width="14" height="140" fill="#f2c300" stroke="#9a7a00" stroke-width="1.5"/>';
          else g += '<rect data-pv="1" x="' + (x + 16 + (j % 4) * 40) + '" y="' + (50 + Math.floor(j / 4) * 40) + '" width="26" height="26" fill="#d62828" stroke="#7a1010" stroke-width="1.5"/>';
        }
      }
      body += g;
    });
    return svgWrap(D * cw + 4, ch + 38, '<g transform="translate(2,2)">' + body + '</g>', 'place value chart');
  }
  function dpText(n, how) {
    var h = Math.floor(n / 100), t = Math.floor(n / 10) % 10, o = n % 10, pl = function (x, a, b) { return x + ' ' + (x === 1 ? a : b); };
    var W = how === 'base10' ? [['flat', 'flats'], ['rod', 'rods'], ['cube', 'cubes']] : how === 'lines' ? [null, ['line', 'lines'], ['dot', 'dots']] : [['hundred', 'hundreds'], ['ten', 'tens'], ['one', 'ones']];
    var parts = (n >= 100 ? [pl(h, W[0][0], W[0][1])] : []).concat([pl(t, W[1][0], W[1][1]), pl(o, W[2][0], W[2][1])]);
    return parts.length === 3 ? parts[0] + ', ' + parts[1] + ' and ' + parts[2] : parts.join(' and ');
  }
  Regen.register('pk_drawpv', {
    label: 'Draw a number with tens and ones', grades: ['K', 'G1', 'G2', 'G3'], defaults: {},
    tiers: dpTiers,
    ownTier: true,
    defaultTier: function (P, list) { return tierOfD(list, P.d, 'd', 1); },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 200; tries++) {
        var n = ri(r, t.dlo, t.dhi);
        if (P.box && n % 10 === Math.floor(n / 10) % 10) continue;
        if ((P.box === 'plus' || P.box === 'and') && n % 10 === 0) continue;
        if (n >= 100 && Math.floor(n / 100) > 9) continue;
        if (P.how === 'counters' && n >= 100 && (Math.floor(n / 10) % 10 > 8 || n % 10 > 8)) continue;
        return { n: n };
      }
      throw new Error('pk_drawpv');
    },
    build: function (v, P) {
      var how = P.how || 'base10', n = v.n, D = n >= 100 ? 3 : 2, t = Math.floor(n / 10) % 10, o = n % 10, h = Math.floor(n / 100), txt = dpText(n, how);
      var prompt = how === 'counters' ? 'Draw counters to show ' + n + '.' : how === 'lines' ? 'Draw ' + n + ' with lines and dots.' : how === 'tens' ? 'Draw tens and ones to show ' + n + '.' : 'Draw base 10 to show ' + n + '.';
      var pieces = how === 'lines' ? 'lines for tens, dots for ones' : how === 'counters' ? 'a counter for each' : (D === 3 ? 'flats for hundreds, ' : '') + 'rods for tens, cubes for ones';
      var steps = [{ text: 'Find the digits of ' + n + '.', change: (D === 3 ? pvW(h, 'hundred') + ', ' : '') + pvW(t, 'ten') + ', ' + pvW(o, 'one'), say: n + ' has ' + (D === 3 ? pvW(h, 'hundred') + ', ' : '') + pvW(t, 'ten') + ' and ' + pvW(o, 'one') + '.' },
        { text: 'Draw ' + pieces + '.', change: txt, say: 'Draw each one in its column.' }];
      var keyPic = dpChart(n, D, how, true), pic = dpChart(n, D, how, false);
      if (P.q === 'with') prompt = 'Draw ' + n + ' with tens and ones. Then complete.';
      else if (P.q === 'parts') prompt = 'Draw tens and ones to show ' + n + '. Write the parts.';
      if (P.box === 'plus' || P.box === 'and') {   // regen-80 round 6: 47 = [] + [] / [] and []
        steps.push({ text: 'Write the parts: the tens and the ones.', change: (10 * t) + ' and ' + o, say: pvW(t, 'ten') + ' is ' + (10 * t) + '. ' + pvW(o, 'one') + ' is ' + o + '.' });
        return { prompt: prompt, frame: P.box === 'plus' ? n + ' = [] + []' : '[] and []', picture: pic, ans: [String(10 * t), String(o)], steps: steps, mistake: t + ' and ' + o + ' = the digits, not what the tens are worth', meta: { keyPicture: keyPic, max: n } };
      }
      if (P.box) {
        steps.push({ text: 'Write the tens and the ones.', change: t + ', ' + o, say: pvW(t, 'ten') + ' and ' + pvW(o, 'one') + '.' });
        return { prompt: prompt, frame: '[] ' + (t === 1 ? 'ten' : 'tens') + ' and [] ' + (o === 1 ? 'one' : 'ones'), picture: pic, ans: [String(t), String(o)], steps: steps, mistake: pvW(o, 'ten') + ' and ' + pvW(t, 'one') + ' = the digits swapped', meta: { keyPicture: keyPic, max: n } };
      }
      steps.push({ text: 'Check: count them all.', change: txt, say: 'It makes ' + n + '.' });
      return { prompt: prompt, frame: '', picture: pic, ans: [], steps: steps, mistake: 'Draw the ' + (D === 3 ? 'hundreds in the Hundreds column, the tens in the Tens column' : 'tens in the Tens column') + ' and the ones in the Ones column.',
        meta: { check: 'teacher', answerText: txt, keyPicture: keyPic, max: n } };
    }
  });

  // ======================================================================== pk_shows (circle every card that shows the number)
  // params.look: cards (plates, ten frames, things and numerals) | plates (all plates of dots); params.lt: K letters A, B, C;
  // params.q: find (Find the cards that show 3.) | circle (Circle the cards that show 3.) | every (Circle every card that shows
  // 10.) | plates (Circle the plates with 2 dots.) | two (Circle the 2 plates with 5 dots.) | all (K: Circle all the pictures
  // that show 13.; params.hw pictures | sets); params.d: the number. A teacher check: the key loops every right card.
  function shTiers(P) {
    if (P.lt) return [{ nlo: 2, nhi: 5, k: 3, right: 2 }, { nlo: 6, nhi: 10, k: 3, right: 2 }, { nlo: 11, nhi: 15, k: 3, right: 2 }, { nlo: 16, nhi: 20, k: 3, right: 2 }];
    if (P.q === 'two') return [{ nlo: 2, nhi: 3, k: 4, right: 2 }, { nlo: 4, nhi: 6, k: 4, right: 2 }, { nlo: 7, nhi: 9, k: 5, right: 2 }];
    return [{ nlo: 1, nhi: 2, k: 4, right: 2 }, { nlo: 3, nhi: 5, k: 5, right: 2 }, { nlo: 6, nhi: 8, k: 5, right: 3 }, { nlo: 9, nhi: 10, k: 6, right: 3 }];
  }
  var SH_THINGS = ['apple', 'duck', 'star', 'fish', 'car', 'ball', 'strawberry', 'chick'];
  function shCard(c, x, y, W, H) {
    var g = '<rect x="' + r1(x) + '" y="' + r1(y) + '" width="' + W + '" height="' + H + '" rx="12" fill="#fff" stroke="#7a7a7a" stroke-width="2.5"/>', n = c.n;
    if (c.kind === 'numeral') g += text(x + W / 2, y + H / 2 + 22, String(n), 64, NAVY, ' data-numeral="1"');
    else if (c.kind === 'plate') { if (n <= 10) g += plate(x + W / 2, y + H / 2, Math.min(W, H) / 2 - 8, n); else { for (var i = 0; i < n; i++) g += dot(x + 18 + (i % 5) * ((W - 36) / 4), y + H / 2 - 16 + Math.floor(i / 5) * 32, 10); } }
    else if (c.kind === 'frame') {
      var fr = n > 10 ? 2 : 1, s = Math.min((W - 16) / 5, (H - 16 - (fr - 1) * 8) / (2 * fr));
      for (var f = 0; f < fr; f++) for (var j = 0; j < 10; j++) {
        var cx = x + (W - 5 * s) / 2 + (j % 5) * s, cy = y + (H - (2 * fr * s + (fr - 1) * 8)) / 2 + f * (2 * s + 8) + Math.floor(j / 5) * s;
        g += '<rect x="' + r1(cx) + '" y="' + r1(cy) + '" width="' + r1(s) + '" height="' + r1(s) + '" fill="#fff" stroke="#333" stroke-width="1.5"/>';
        if (f * 10 + j < n) g += dot(cx + s / 2, cy + s / 2, s * 0.34);
      }
    } else {
      var cols = n <= 4 ? 2 : n <= 9 ? 3 : n <= 12 ? 4 : 5, rows = Math.ceil(n / cols), sz = Math.min((W - 12) / cols, (H - 12) / rows);
      for (var k = 0; k < n; k++) g += Regen.drawObj(c.obj, x + (W - cols * sz) / 2 + (k % cols) * sz + sz / 2, y + (H - rows * sz) / 2 + Math.floor(k / cols) * sz + sz / 2, sz, 1);
    }
    return g;
  }
  function shPic(cards, P, keys) {
    var W = 150, H = 150, gap = 18, per = cards.length > 4 ? 3 : cards.length, top = P.lt ? 42 : 0, body = '';
    cards.forEach(function (c, i) {
      var x = (i % per) * (W + gap), y = top + Math.floor(i / per) * (H + gap + top);
      if (P.lt) body += text(x + W / 2, y - 14, 'ABCDEF'[i], 26, NAVY);
      body += '<g data-set="' + i + '">' + shCard(c, x, y, W, H) + (keys && keys.indexOf(i) >= 0 ? loopRect(x, y, W, H) : '') + '</g>';
    });
    var rows = Math.ceil(cards.length / per);
    return svgWrap(per * (W + gap) - gap + 20, rows * (H + gap + top) - gap + 20, '<g transform="translate(10,10)">' + body + '</g>', 'cards');
  }
  Regen.register('pk_shows', {
    label: 'Circle every card that shows the number', grades: ['PK', 'K'], defaults: {},
    tiers: shTiers,
    ownTier: true,
    defaultTier: function (P, list) { return tierOfD(list, P.d, 'n', 1); },
    pick: function (r, t, P) {
      var plates = P.look === 'plates' || P.q === 'two' || P.q === 'plates';
      for (var tries = 0; tries < 300; tries++) {
        var n = ri(r, t.nlo, t.nhi), cards = [], kinds = plates ? ['plate'] : n > 10 ? ['frame', 'objs'] : P.lt ? ['frame', 'objs', 'plate'] : ['plate', 'frame', 'objs', 'numeral'];
        var obj = pick(r, SH_THINGS);
        for (var i = 0; i < t.k; i++) {
          var m = i < t.right ? n : n + pick(r, t.nlo >= 6 ? [-1, 1] : [-2, -1, 1, 2]);
          if (m < 1) m = n + 1; if (m > (n > 10 ? 20 : 10)) m = n - 1;
          cards.push({ n: m, kind: kinds[i % kinds.length], obj: obj });
        }
        if (cards.filter(function (c) { return c.n === n; }).length !== t.right) continue;
        if (plates && cards.some(function (c) { return c.n > 9; })) continue;
        cards = shuffle(r, cards);
        return { n: n, cards: cards };
      }
      throw new Error('pk_shows');
    },
    build: function (v, P) {
      var n = v.n, right = v.cards.map(function (c, i) { return c.n === n ? i : -1; }).filter(function (i) { return i >= 0; }), q = P.q || 'find', hw = P.hw || 'pictures';
      var plates = P.look === 'plates' || q === 'two' || q === 'plates', prompt;
      if (P.lt) prompt = 'Circle all the ' + hw + ' that show ' + n + '.';
      else if (q === 'two') prompt = 'Circle the 2 plates with ' + n + ' dots.';
      else if (q === 'plates') prompt = 'Circle the plates with ' + n + (n === 1 ? ' dot.' : ' dots.');
      else if (q === 'every') prompt = 'Circle every card that shows ' + n + '.';
      else prompt = (q === 'circle' ? 'Circle' : 'Find') + ' the cards that show ' + n + '.';
      var txt = P.lt ? right.map(function (i) { return 'ABCDEF'[i]; }).join(' and ') : 'the ' + right.length + ' ' + (plates ? 'plates' : 'cards') + ' that show ' + n;
      var counts = v.cards.map(function (c) { return c.n; }).join(', ');
      var steps = [{ text: 'Count each ' + (plates ? 'plate' : 'card') + '.', change: counts, say: 'Touch and count: ' + counts + '.' },
        { text: 'Find every one with ' + n + '.', change: right.length + ' show ' + n, say: thereAre(right.length) + ' with ' + n + '.' },
        { text: 'Circle them all.', change: txt, say: 'I circle ' + txt + '.' }];
      return { prompt: prompt, frame: '', picture: shPic(v.cards, P, null), ans: [], steps: steps, mistake: 'Count each one. ' + v.cards.filter(function (c) { return c.n !== n; })[0].n + ' is not ' + n + '.',
        meta: { check: 'teacher', answerText: txt, keyPicture: shPic(v.cards, P, right), max: n } };
    }
  });

  // ======================================================================== pk_toframe (Show the dots on the ten frame.)
  // A card of dots and an empty ten frame; the key fills the top row first. params.d: the number.
  var TF_TIERS = [{ dlo: 3, dhi: 5 }, { dlo: 6, dhi: 8 }, { dlo: 9, dhi: 10 }];
  var TF_PTS = { 3: [[1, 1], [2, 2], [3, 3]], 4: [[1, 1], [3, 1], [1, 3], [3, 3]], 5: [[1, 1], [3, 1], [2, 2], [1, 3], [3, 3]], 6: [[1, 1], [3, 1], [1, 2], [3, 2], [1, 3], [3, 3]],
    7: [[1, 1], [3, 1], [1, 2], [2, 2], [3, 2], [1, 3], [3, 3]], 8: [[1, 1], [2, 1], [3, 1], [1, 2], [3, 2], [1, 3], [2, 3], [3, 3]], 9: [[1, 1], [2, 1], [3, 1], [1, 2], [2, 2], [3, 2], [1, 3], [2, 3], [3, 3]],
    10: [[0.6, 1], [1.4, 1], [2.2, 1], [3, 1], [3.8, 1], [0.6, 3], [1.4, 3], [2.2, 3], [3, 3], [3.8, 3]] };
  function tfPic(n, key) {
    var body = '<rect x="0" y="0" width="150" height="150" rx="12" fill="#fff" stroke="#7a7a7a" stroke-width="2.5"/><g data-part="given">';
    TF_PTS[n].forEach(function (p) { body += dot(p[0] * 36, p[1] * 36 + 3, n > 9 ? 11 : 13); });
    body += '</g>';
    var s = 50, x0 = 190, y0 = 25, g = '';
    for (var i = 0; i < 10; i++) {
      var cx = x0 + (i % 5) * s, cy = y0 + Math.floor(i / 5) * s;
      g += '<rect x="' + cx + '" y="' + cy + '" width="' + s + '" height="' + s + '" fill="#fff" stroke="#333" stroke-width="2"/>';
      if (key && i < n) g += dot(cx + s / 2, cy + s / 2, s * 0.34, BLUE);
    }
    return svgWrap(x0 + 5 * s + 6, 156, '<g transform="translate(3,3)">' + body + '<g data-part="frame">' + g + '</g></g>', 'dots and a ten frame');
  }
  Regen.register('pk_toframe', {
    label: 'Show the dots on the ten frame', grades: ['PK'], defaults: {},
    tiers: function () { return TF_TIERS; },
    defaultTier: function (P, list) { return tierOfD(list, P.d, 'd', 1); },
    pick: function (r, t) { return { n: ri(r, t.dlo, t.dhi) }; },
    build: function (v) {
      var n = v.n, txt = n > 5 ? n + ': 5 on top and ' + (n - 5) + ' more' : n + ' on the top row';
      var steps = [{ text: 'Count the dots.', change: String(n), say: thereAre(n) + '.' },
        { text: 'Fill the top row first.', change: Math.min(n, 5) + ' on top', say: 'Put ' + Math.min(n, 5) + ' on the top row.' },
        { text: n > 5 ? 'Put the rest below.' : 'Check: count again.', change: txt, say: n > 5 ? '5 and ' + (n - 5) + ' more is ' + n + '.' : 'There are ' + n + '.' }];
      return { prompt: 'Show the dots on the ten frame.', frame: '', picture: tfPic(n, false), ans: [], steps: steps, mistake: 'Fill the top row first, then the bottom row.',
        meta: { check: 'teacher', answerText: txt, keyPicture: tfPic(n, true), max: n } };
    }
  });

  // ======================================================================== pk_tower (the missing tower in a staircase)
  // Towers 1 more each time; one is missing (an empty dashed place). params.q: find (Find the missing tower. Circle its number.) |
  // which (Which tower is missing? Circle its number.); params.d: the missing number. Teen towers: 10 yellow and some blue.
  var TW_TIERS = [{ dlo: 2, dhi: 5, k: 4 }, { dlo: 6, dhi: 10, k: 4 }, { dlo: 11, dhi: 15, k: 5 }, { dlo: 16, dhi: 19, k: 5 }];
  function twPic(list, gap) {
    var c = 13, w = 30, body = '', max = Math.max.apply(null, list), H = max * c;
    list.forEach(function (n, i) {
      var x = i * (w + 16), g = '';
      if (i === gap) g = '<rect data-gap="1" x="' + x + '" y="' + (H - n * c) + '" width="' + w + '" height="' + (n * c) + '" fill="none" stroke="#999" stroke-width="2" stroke-dasharray="6 5"/>';
      else for (var j = 0; j < n; j++) g += '<rect data-cube="1" x="' + x + '" y="' + (H - (j + 1) * c) + '" width="' + w + '" height="' + c + '" fill="' + (j < 10 && n >= 10 ? '#f2c300' : n > 10 ? BLUE : '#3f9b3a') + '" stroke="#333" stroke-width="1"/>';
      body += '<g data-set="' + i + '">' + g + '</g>';
    });
    body += '<line x1="-6" y1="' + (H + 1) + '" x2="' + (list.length * (w + 16) - 10) + '" y2="' + (H + 1) + '" stroke="#888" stroke-width="3"/>';
    return svgWrap(list.length * (w + 16) + 6, H + 8, '<g transform="translate(8,3)">' + body + '</g>', 'towers');
  }
  Regen.register('pk_tower', {
    label: 'Find the missing tower', grades: ['PK'], defaults: {},
    tiers: function () { return TW_TIERS; },
    ownTier: true,
    defaultTier: function (P, list) { return tierOfD(list, P.d, 'd', 1); },
    pick: function (r, t) {
      for (var tries = 0; tries < 100; tries++) {
        var m = ri(r, t.dlo, t.dhi), pos = ri(r, 1, t.k - 2), start = m - pos;
        if (start < 1) continue;
        var list = []; for (var i = 0; i < t.k; i++) list.push(start + i);
        return { list: list, gap: pos, m: m };
      }
      throw new Error('pk_tower');
    },
    build: function (v, P) {
      var m = v.m, prev = m - 1, next = m + 1;
      var items = [prev, m, next], why = [prev + ' is there already', '', next + ' is there already'];
      var steps = [{ text: 'Count the cubes in each tower.', change: v.list.filter(function (x, i) { return i !== v.gap; }).join(', '), say: 'Each tower is 1 more.' },
        { text: 'Find the gap.', change: 'after ' + prev + ', before ' + next, say: m + ' comes after ' + prev + ' and before ' + next + '.' },
        { text: 'Circle its number.', change: 'circle ' + m, say: 'The tower of ' + m + ' is missing.' }];
      return { prompt: P.q === 'which' ? 'Which tower is missing? Circle its number.' : 'Find the missing tower. Circle its number.', frame: '', picture: twPic(v.list, v.gap), ans: [String(m)], steps: steps, mistake: '',
        choices: { style: 'circle', items: items.map(String), right: 1, why: why }, meta: { max: m } };
    }
  });

  // ======================================================================== pv_shows (circle all the base 10 pictures; regen-80 round 6)
  // "Which pictures show 30? Circle the letters." (K: tens only) / "Circle all the pictures that show 32." / "Circle the models
  // that show 45." (G1, G2). 3 or 4 lettered pictures of rods (tens) and cubes (ones); a FIXED number of them show the number
  // (2, or 3 at the top tier). The others are real mistakes: the digits swapped (54 for 45), a ten too few, one too few, only
  // the ones (4 cubes for 40). The right pictures differ: rods and cubes, place value counters (10s and 1s); flex tiers: a right picture may show a ten as 10 ones (3 tens and 15 ones for 45).
  // params.q which | all | models; params.k: 3 or 4 pictures; params.d: the lesson's number (its Same tier); params.flex; params.r3 (3 right).
  // A teacher check: the key loops every right picture; the answer is their letters.
  var PS_TIERS = {
    K: [{ nlo: 10, nhi: 20, tens: 1 }, { nlo: 30, nhi: 50, tens: 1 }, { nlo: 60, nhi: 90, tens: 1 }, { nlo: 60, nhi: 90, tens: 1, near: 1 }],
    G: [{ nlo: 11, nhi: 19 }, { nlo: 21, nhi: 49 }, { nlo: 51, nhi: 98 }, { nlo: 21, nhi: 98, flex: 1 }, { nlo: 21, nhi: 49, flex: 1, r3: 1 }, { nlo: 51, nhi: 98, flex: 1, r3: 1 }]
  };
  // the widest a card's rods and cubes (or counters) get at full size; when one card of a picture is too wide (8 or 9 tens and
  // many ones), all its cards use thinner rods and smaller counters, so nothing leaves its box
  function psWide(c, W) {
    if (c.s === 'disks') return (c.t ? (c.t > 4 ? 3 : 2) * 39 : 0) + (c.o ? (c.o > 4 ? 3 : 2) * 39 : 0) + (c.t && c.o ? 14 : 0) > W - 16;
    return c.t * 19 + (c.o ? (c.o > 10 ? 4 : c.o > 6 ? 3 : 2) * 21 + 12 : 0) > W - 16;
  }
  function psThin(cards, W) { return cards.some(function (c) { return psWide(c, W); }); }
  function psCard(c, x, y, W, H, thin) {
    var g = '<rect x="' + r1(x) + '" y="' + r1(y) + '" width="' + W + '" height="' + H + '" rx="12" fill="#fff" stroke="#7a7a7a" stroke-width="2.5"/>';
    if (c.s === 'disks') {   // place value counters: a 10 counter for each ten, a 1 counter for each one
      var R = thin ? 14 : 17, d = 2 * R + 5, tc = c.t > 4 ? 3 : 2, oc = c.o > 4 ? 3 : 2, tw = c.t ? tc * d : 0, ow = c.o ? oc * d : 0;
      var dx = x + (W - tw - ow - (c.t && c.o ? 14 : 0)) / 2, ty = y + (H - Math.ceil(c.t / tc) * d) / 2, oy = y + (H - Math.ceil(c.o / oc) * d) / 2;
      for (var a = 0; a < c.t; a++) { var ax = dx + (a % tc) * d + d / 2, ay = ty + Math.floor(a / tc) * d + d / 2; g += '<g data-pv="10"><circle cx="' + r1(ax) + '" cy="' + r1(ay) + '" r="' + R + '" fill="#f2c300" stroke="#222" stroke-width="1.5"/>' + text(ax, ay + 5, '10', thin ? 13 : 15, '#222') + '</g>'; }
      var ox = dx + tw + (c.t ? 14 : 0);
      for (var b = 0; b < c.o; b++) { var bx = ox + (b % oc) * d + d / 2, by = oy + Math.floor(b / oc) * d + d / 2; g += '<g data-pv="1"><circle cx="' + r1(bx) + '" cy="' + r1(by) + '" r="' + R + '" fill="#d62828" stroke="#222" stroke-width="1.5"/>' + text(bx, by + 5, '1', thin ? 14 : 16, '#fff') + '</g>'; }
      return g;
    }
    var rw = thin ? 11 : 14, rh = 120, gap = thin ? 3 : 5, rodsW = c.t * (rw + gap), cs = 18, ccols = c.o > 10 ? 4 : c.o > 6 ? 3 : 2, cubesW = c.o ? ccols * (cs + 3) : 0;
    var x0 = x + (W - rodsW - (c.o ? cubesW + 12 : 0)) / 2, y0 = y + (H - rh) / 2;
    for (var i = 0; i < c.t; i++) g += '<rect data-pv="10" x="' + r1(x0 + i * (rw + gap)) + '" y="' + r1(y0) + '" width="' + rw + '" height="' + rh + '" fill="#f2c300" stroke="#9a7a00" stroke-width="1.5"/>';
    var cx0 = x0 + rodsW + 12, cy0 = y + (H - Math.ceil(c.o / ccols) * (cs + 3)) / 2;
    for (var j = 0; j < c.o; j++) g += '<rect data-pv="1" x="' + r1(cx0 + (j % ccols) * (cs + 3)) + '" y="' + r1(cy0 + Math.floor(j / ccols) * (cs + 3)) + '" width="' + cs + '" height="' + cs + '" fill="#d62828" stroke="#7a1010" stroke-width="1.5"/>';
    return g;
  }
  function psPic(cards, keys) {
    var W = 230, H = 170, gap = 22, top = 42, body = '';
    cards.forEach(function (c, i) {
      var x = (i % 2) * (W + gap), y = top + Math.floor(i / 2) * (H + gap + top);
      body += text(x + W / 2, y - 14, 'ABCD'[i], 26, NAVY) + '<g data-set="' + i + '">' + psCard(c, x, y, W, H, psThin(cards, W)) + (keys && keys.indexOf(i) >= 0 ? loopRect(x, y, W, H) : '') + '</g>';
    });
    var rows = Math.ceil(cards.length / 2);
    return svgWrap(2 * W + gap + 20, rows * (H + gap + top) - gap + 20, '<g transform="translate(10,10)">' + body + '</g>', 'base 10 pictures');
  }
  function psWhy(c, n) {
    var v = 10 * c.t + c.o, t = Math.floor(n / 10), o = n % 10;
    if (c.t === 0) return v + ': only ' + v + (v === 1 ? ' one' : ' ones') + ', no tens';
    if (c.o === t && c.t === o && v !== n) return v + ': the tens and ones are swapped';
    return v + ': ' + c.t + (c.t === 1 ? ' ten' : ' tens') + ' and ' + c.o + (c.o === 1 ? ' one' : ' ones');
  }
  Regen.register('pv_shows', {
    label: 'Circle all the base 10 pictures that show a number', grades: ['K', 'G1', 'G2'], defaults: {},
    tiers: function (P) { return PS_TIERS[P.grade === 'K' ? 'K' : 'G']; },
    defaultTier: function (P, list) {
      if (P.d == null) return 1;
      for (var i = 0; i < list.length; i++) if (list[i].nlo <= P.d && P.d <= list[i].nhi && !!list[i].flex === !!P.flex && !!list[i].r3 === !!P.r3) return i;
      return 1;
    },
    pick: function (r, t, P) {
      var k = t.r3 ? 4 : P.k || 4, right = t.r3 ? 3 : 2;
      for (var tries = 0; tries < 500; tries++) {
        var n = t.tens ? 10 * ri(r, t.nlo / 10, t.nhi / 10) : ri(r, t.nlo, t.nhi), tn = Math.floor(n / 10), o = n % 10;
        if (!t.tens && (o === 0 || o === tn)) continue;
        var good = [{ t: tn, o: o, s: 'rods' }];
        if (t.flex) good.push({ t: tn - 1, o: o + 10, s: 'rods' });
        if (good.length < right) good.push({ t: tn, o: o, s: 'disks' });
        var bad = t.tens ? [{ t: 0, o: tn }, { t: tn - 1, o: 0 }, { t: tn + 1, o: 0 }, { t: tn - 1, o: 1 }, { t: tn - 1, o: 5 }]
          : [{ t: o, o: tn }, { t: tn - 1, o: o }, { t: tn, o: o - 1 }, { t: tn - 1, o: o + 1 }, { t: tn + 1, o: o }];
        if (t.near) bad = [{ t: tn - 1, o: 9 }, { t: tn, o: 1 }];
        bad = bad.filter(function (c) { return c.t >= 0 && c.o >= 0 && c.t <= 9 && c.o <= 9 && 10 * c.t + c.o !== n && (c.t > 0 || c.o > 0); });
        bad = shuffle(r, bad).slice(0, k - right).map(function (c) { c.s = r() < 0.5 ? 'rods' : 'disks'; return c; });
        if (bad.length < k - right) continue;
        var cards = shuffle(r, good.concat(bad));
        return { n: n, cards: cards };
      }
      throw new Error('pv_shows');
    },
    build: function (v, P) {
      var n = v.n, right = v.cards.map(function (c, i) { return 10 * c.t + c.o === n ? i : -1; }).filter(function (i) { return i >= 0; }), L = 'ABCD';
      var q = P.q || 'all', prompt = q === 'which' ? 'Which pictures show ' + n + '? Circle the letters.' : q === 'models' ? 'Circle the models that show ' + n + '.' : 'Circle all the pictures that show ' + n + '.';
      var txt = right.map(function (i) { return L[i]; }).join(right.length === 3 ? ', ' : ' and ').replace(/, (\w)$/, ' and $1');
      var vals = v.cards.map(function (c, i) { return L[i] + ' is ' + (10 * c.t + c.o); }).join(', ');
      var wrong = v.cards.map(function (c, i) { return 10 * c.t + c.o === n ? '' : L[i] + ' is ' + psWhy(c, n); }).filter(Boolean);
      var steps = [{ text: 'Count the tens, then the ones, in each picture.', change: vals, say: 'Count the rods in tens: 10, 20, 30. Then count on the cubes.' },
        { text: 'Find every picture that makes ' + n + '.', change: right.length + ' pictures', say: right.length + ' pictures show ' + n + '.' },
        { text: 'Circle their letters.', change: txt, say: 'I circle ' + txt + '.' }];
      if (v.cards.some(function (c) { return c.o >= 10; })) steps.splice(1, 0, { text: '10 ones make 1 ten.', change: 'exchange 10 ones', say: 'More than 9 cubes: make a ten.' });
      return { prompt: prompt, frame: '', picture: psPic(v.cards, null), ans: [], steps: steps, mistake: wrong.join('; ') + '.',
        meta: { check: 'teacher', answerText: txt, checkNote: 'Teacher check: ' + txt + '.', keyPicture: psPic(v.cards, right), max: n } };
    }
  });

  // ======================================================================== pk_matchlines (draw lines to match; regen-80 round 6)
  // "Match each card to its number." / "Match the numbers to the dot plates." / "Match each picture to its number." (cards on
  // the left, numerals on the right in another order) / "Match the plate to the ten frame." (params.to 'frame') / "Match each
  // group to 1 less." (params.to 'less': groups of the lesson's things) / "Match the parts that make 10." (params.to 'bond':
  // numerals to numerals). params.say: the lesson's own words (no numbers in them); params.look: plate | mixed; params.k: 2 or
  // 3 cards; params.d: the lesson's biggest number. ONE right set of lines: a teacher check, meta.keyPicture draws the lines.
  var ML_SAY = ['Match the cards to the numbers.', 'Match each card to its number.', 'Match the numbers to the dot plates.', 'Match the plates to the numbers.',
    'Match the number to the plate.', 'Match the number.', 'Match the same number.', 'Match each picture to its number.', 'Match the plate to the ten frame.',
    'Match each group to 1 less.'];
  var ML_TIERS = {
    num: [{ nlo: 1, nhi: 2, k: 2 }, { nlo: 1, nhi: 3 }, { nlo: 3, nhi: 5 }, { nlo: 6, nhi: 8 }, { nlo: 8, nhi: 10 }, { nlo: 11, nhi: 15 }, { nlo: 15, nhi: 20 }, { nlo: 11, nhi: 20, k: 3 }],
    frame: [{ nlo: 2, nhi: 4 }, { nlo: 3, nhi: 5 }, { nlo: 6, nhi: 8 }, { nlo: 8, nhi: 10 }, { nlo: 6, nhi: 10, k: 3 }],
    less: [{ nlo: 2, nhi: 3 }, { nlo: 3, nhi: 5 }, { nlo: 5, nhi: 7 }, { nlo: 7, nhi: 10 }, { nlo: 5, nhi: 10, k: 3 }],
    bond: [{ tot: 5, k: 2 }, { tot: 10, k: 2 }, { tot: 10, k: 3 }, { tot: 10, k: 4 }]
  };
  function mlTo(P) { return P.to === 'frame' || P.to === 'less' || P.to === 'bond' ? P.to : 'num'; }
  function mlPic(v, P, key) {
    var k = v.left.length, W = 170, Hh = 130, gap = 26, colGap = 150, body = '', to = mlTo(P);
    var rx = W + colGap, rW = to === 'num' || to === 'bond' ? 90 : W;
    v.left.forEach(function (c, i) { body += '<g data-set="' + i + '">' + shCard(c, 0, i * (Hh + gap), W, Hh) + '</g>'; });
    v.right.forEach(function (c, j) { body += '<g data-set="' + (k + j) + '">' + shCard(c, rx, j * (Hh + gap), rW, Hh) + '</g>'; });
    if (key) v.pairs.forEach(function (j, i) {
      body += '<line data-key="1" data-l="' + i + '" data-r="' + j + '" x1="' + (W + 6) + '" y1="' + r1(i * (Hh + gap) + Hh / 2) + '" x2="' + (rx - 6) + '" y2="' + r1(j * (Hh + gap) + Hh / 2) + '" stroke="' + KEYC + '" stroke-width="5" stroke-linecap="round"/>';
    });
    return svgWrap(rx + rW + 8, k * (Hh + gap) - gap + 8, '<g transform="translate(4,4)">' + body + '</g>', key ? 'lines drawn' : 'match');
  }
  function mlName(c) {
    if (c.kind === 'numeral') return String(c.n);
    if (c.n > 10) return '10 and ' + (c.n - 10);
    var w = c.kind === 'plate' ? (c.n === 1 ? 'dot' : 'dots') : c.kind === 'frame' ? (c.n === 1 ? 'counter' : 'counters') : Regen.objNoun(c.obj, c.n);
    return c.n + ' ' + w;
  }
  Regen.register('pk_matchlines', {
    label: 'Match: draw lines (cards to numbers)', grades: ['PK', 'K'], defaults: {},
    tiers: function (P) { return ML_TIERS[mlTo(P)]; },
    defaultTier: function (P, list) {
      if (mlTo(P) === 'bond') { for (var b = 0; b < list.length; b++) if (list[b].tot === (P.d || 10) && list[b].k === (P.k || 2)) return b; return 1; }
      if (P.d == null) return 1;
      for (var i = 0; i < list.length; i++) if (list[i].nlo <= P.d && P.d <= list[i].nhi && !list[i].k) return i;
      return 1;
    },
    pick: function (r, t, P) {
      var to = mlTo(P), k = t.k || P.k || 2;
      for (var tries = 0; tries < 400; tries++) {
        var left = [], right = [], ns = [], obj = pick(r, SH_THINGS);
        if (to === 'bond') {
          var avail = []; for (var a = 1; a < t.tot; a++) if (a !== t.tot - a) avail.push(a);
          ns = shuffle(r, avail).slice(0, k);
          if (ns.some(function (x, i) { return ns.indexOf(t.tot - x) >= 0; })) continue;
          left = ns.map(function (x) { return { n: x, kind: 'numeral' }; });
          right = ns.map(function (x) { return { n: t.tot - x, kind: 'numeral' }; });
        } else {
          var pool = []; for (var x = t.nlo; x <= t.nhi; x++) pool.push(x);
          if (pool.length < k) continue;
          ns = shuffle(r, pool).slice(0, k);
          if (ns.indexOf(t.nhi) < 0) continue;   // the tier's top number is always there (each tier is a real step up)
          var kinds = P.look === 'plate' || to === 'frame' ? ['plate'] : ns.some(function (q) { return q > 10; }) ? ['frame'] : ['objs', 'plate', 'frame'];
          kinds = shuffle(r, kinds);
          left = ns.map(function (q, i) { var kd = kinds[i % kinds.length]; if (kd === 'plate' && q > 10) kd = 'frame'; return { n: q, kind: kd, obj: obj }; });
          if (to === 'less' || P.obj) left.forEach(function (c) { c.kind = 'objs'; c.obj = kindOfObj(P.obj) || obj; });
          right = ns.map(function (q) { return to === 'frame' ? { n: q, kind: 'frame' } : to === 'less' ? { n: q - 1, kind: 'objs', obj: left[0].obj } : { n: q, kind: 'numeral' }; });
        }
        var order = shuffle(r, right.map(function (c, i) { return i; }));
        if (order.every(function (j, i) { return j === i; })) continue;   // the lines must cross: not straight across
        var rr = order.map(function (j) { return right[j]; }), pairs = left.map(function (c, i) { return order.indexOf(i); });
        if (to === 'less' && rr.some(function (c) { return c.n < 1; })) continue;
        return { left: left, right: rr, pairs: pairs, tot: t.tot || 0 };
      }
      throw new Error('pk_matchlines');
    },
    build: function (v, P) {
      var to = mlTo(P), prompt = to === 'bond' ? 'Match the parts that make ' + v.tot + '.' : ML_SAY.indexOf(P.say) >= 0 ? P.say : to === 'frame' ? 'Match the plate to the ten frame.' : to === 'less' ? 'Match each group to 1 less.' : 'Match each card to its number.';
      // past 10 the cards are ten frames: the words name what is drawn, never a plate
      if (to === 'num' && v.left.some(function (c) { return c.kind === 'frame'; })) prompt = prompt.replace('dot plates', 'ten frames').replace('plates', 'ten frames').replace('plate', 'ten frame');
      var lines = v.left.map(function (c, i) { var rc = v.right[v.pairs[i]]; return (to === 'frame' ? 'the plate of ' + c.n : mlName(c)) + ' to ' + (to === 'frame' ? 'the ten frame of ' + rc.n : mlName(rc)); });
      var txt = lines.join('; ');
      var steps = [{ text: to === 'bond' ? 'Read each number.' : 'Count each card.', change: v.left.map(function (c) { return c.n; }).join(', '), say: to === 'bond' ? 'Find the part that makes ' + v.tot + '.' : 'Touch and count.' },
        { text: to === 'less' ? 'Find the group with 1 less.' : to === 'bond' ? 'Find its partner to make ' + v.tot + '.' : 'Find the same number.', change: lines[0], say: to === 'less' ? '1 less: count back 1.' : 'They match.' },
        { text: 'Draw a line for each one.', change: txt, say: 'Each card gets one line.' }];
      return { prompt: prompt, frame: '', picture: mlPic(v, P, false), ans: [], steps: steps, mistake: to === 'less' ? 'Drawing a line to the same number, not to 1 less.' : to === 'bond' ? 'Drawing a line to a number that does not make ' + v.tot + ': check the total.' : 'Drawing a line to a number next to it, not the same number: count again.',
        meta: { check: 'teacher', answerText: txt, checkNote: 'Teacher check: ' + txt + '.', keyPicture: mlPic(v, P, true), max: Math.max.apply(null, v.left.concat(v.right).map(function (c) { return c.n; })) } };
    }
  });
  function kindOfObj(w) {
    if (!w) return null;
    var m = { frogs: 'frog', frog: 'frog', fish: 'fish', ducks: 'duck', duck: 'duck', apples: 'apple', apple: 'apple' };
    return m[String(w).toLowerCase()] || null;
  }

  // ======================================================================== pv_orderpic (count base 10 groups, then order; regen-80 round 6)
  // "Count each group. Write the numbers from smallest to greatest. | [], [], []": 3 groups A, B, C of rods (tens) and cubes
  // (ones). The tiers go by the biggest number: teens, 20s, 30 to 49, 50 to 69, 70 to 99. params.d: the lesson's biggest number.
  var OP_TIERS = [{ lo: 11, hi: 19 }, { lo: 20, hi: 29 }, { lo: 30, hi: 49 }, { lo: 50, hi: 69 }, { lo: 70, hi: 99 }];
  function opPic(ns) {
    var W = 230, H = 170, gap = 22, top = 36, body = '', cards = ns.map(function (n) { return { t: Math.floor(n / 10), o: n % 10, s: 'rods' }; });
    ns.forEach(function (n, i) {
      var x = i * (W + gap);
      body += text(x + W / 2, top - 8, 'ABC'[i], 26, NAVY) + '<g data-set="' + i + '">' + psCard({ t: Math.floor(n / 10), o: n % 10, s: 'rods' }, x, top, W, H, psThin(cards, W)) + '</g>';
    });
    return svgWrap(3 * W + 2 * gap + 8, top + H + 8, '<g transform="translate(4,4)">' + body + '</g>', 'base 10 groups');
  }
  Regen.register('pv_orderpic', {
    label: 'Count base 10 groups, then order them', grades: ['G1', 'G2'], defaults: {},
    tiers: function () { return OP_TIERS; },
    defaultTier: function (P, list) { for (var i = 0; i < list.length; i++) if (P.d >= list[i].lo && P.d <= list[i].hi) return i; return 2; },
    pick: function (r, t) {
      for (var tries = 0; tries < 300; tries++) {
        var mx = ri(r, t.lo, t.hi), ns = [mx], g = 0;
        while (ns.length < 3 && g++ < 50) { var x = ri(r, Math.max(11, mx - 20), mx - 1); if (ns.indexOf(x) < 0) ns.push(x); }
        if (ns.length < 3) continue;
        if (ns.some(function (x) { return x % 10 === 0 && x < 20; })) continue;
        var sorted = ns.slice().sort(function (a, b) { return a - b; });
        ns = shuffle(r, ns);
        if (ns.join() === sorted.join()) continue;   // not in order already
        return { ns: ns };
      }
      throw new Error('pv_orderpic');
    },
    build: function (v) {
      var ns = v.ns, sorted = ns.slice().sort(function (a, b) { return a - b; });
      var steps = [{ text: 'Count each group: tens, then ones.', change: ns.map(function (n, i) { return 'ABC'[i] + ' = ' + n; }).join(', '), say: 'Count the rods in tens, then count on the cubes.' },
        { text: 'Compare the tens first.', change: 'smallest ' + sorted[0], say: 'Fewer tens is smaller. Same tens? Look at the ones.' },
        { text: 'Write them from smallest to greatest.', change: sorted.join(', '), say: sorted.join(', ') + '.' }];
      return { prompt: 'Count each group. Write the numbers from smallest to greatest.', frame: '[], [], []', picture: opPic(ns), ans: sorted.map(String), steps: steps,
        mistake: 'Writing ' + ns.join(', ') + ': that is the order A, B, C, not smallest to greatest.', meta: { max: sorted[2], nums: ns } };
    }
  });
})(typeof window !== 'undefined' ? window : this);
