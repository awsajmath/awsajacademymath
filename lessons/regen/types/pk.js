/* Regenerate engine, CPV problem family: PK AND K PICTURE PROBLEMS (lessons/regen/types/pk.js), regen-80 (18 Dec).
 *
 * The big PK / K "not yet" groups of the Counting and place value strand: circle the picture, draw it, part-whole
 * scenes, doubles, pairs (odd or even), one-to-one matching and circling a word in a sentence. Each type keeps the
 * lesson's own words (params.q, params.hw, params.obj) and its answer form:
 *
 *   pk_setpick  Circle the set with more / fewer / with 7 / with zero. Count each group. Circle the greatest group.
 *               2 or 3 sets (lesson objects, dots on plates, ten frames or cube towers); PK circles the picture,
 *               K circles the letter A, B, C by it (choices.style 'picture'; meta.keyPicture loops the right one)  PK K
 *   pk_draw     Draw it: Draw 6 counters. Color 7. Draw 1 counter for each bird. Draw counters to make 10. Draw the
 *               same number of dots. Draw counters to show 12. The engine draws the EMPTY picture; the answer is the
 *               number drawn (a teacher check, meta.keyPicture the finished picture) or a box in the lesson's frame PK K
 *   pk_parts    Part-whole scenes: frogs on the log and in the pool, beanbags inside and outside the hoop, spots on a
 *               ladybug's wings, dots on 2 plates. Count one part (circle the number), find the missing part, or draw
 *               the other part                                                                                     PK K
 *   pk_double   Doubles: Double or not double? (circle the words), Circle the double (picture), Find double 3.
 *               Circle the number., Draw the same in the bottom row. Show double 2. (drawing)                      PK
 *   pk_pairs    Pairs: Count the eyes. Find: odd or even. / Circle the apple with no partner. / Circle the group
 *               where everyone has a partner. / Draw a loop around each pair.                                      PK K
 *   pk_match    One-to-one: Draw lines. Can each bird have an apple? Yes / No (and a Tiny's claim to check)        K
 *   pk_words    Circle the word in the sentence: Ali has 5 cubes. Sara has 7 cubes. Ali has fewer / more (same).
 *               2 is less than / greater than (equal to) 3.                                                       K G1
 *
 * The lesson problem's own level: the rules (pk_rules.json) read the lesson's key number into params.d (the rule's
 * "nparam"), and each type's defaultTier puts Same on the tier with that number (never the lowest or the highest,
 * regen.js sameTier), so Easier and Harder are always real steps.
 * The solvers (pk_solve.js) count the picture: every counted thing is a lesson object (data-obj), a dot or counter
 * (data-dot="1") or a cube (data-cube="1"), inside its set (<g data-set="i">) or part (<g data-part="a|b">).
 */
(function (root) {
  'use strict';
  var Regen = (typeof module !== 'undefined' && module.exports) ? require('../regen.js') : root.Regen;
  var K = Regen.kit, ri = K.ri, pick = K.pick, shuffle = K.shuffle, svgWrap = K.svgWrap;
  var RED = '#e04a3a', BLUE = '#2f6fbd', INK = '#222', KEYC = '#d62828';
  var THINGS = ['apple', 'orange', 'strawberry', 'cookie', 'duck', 'fish', 'frog', 'chick', 'bird', 'shell', 'car', 'ball', 'star', 'flower', 'beanbag', 'cube'];
  var KINDS = {};
  ['apple', 'orange', 'banana', 'strawberry', 'date', 'cookie', 'sweet', 'fish', 'frog', 'duck', 'chick', 'bird', 'camel', 'sheep', 'cow', 'shell',
    'car', 'ball', 'balloon', 'star', 'flower', 'beanbag', 'cube', 'counter', 'pencil', 'crayon'].forEach(function (k) { KINDS[k] = k; KINDS[Regen.objNoun(k, 2)] = k; });
  function kindOf(w) { return KINDS[String(w || '').toLowerCase()] || null; }
  function noun(kind, n) { return kind === 'dot' ? (n === 1 ? 'dot' : 'dots') : Regen.objNoun(kind, n); }
  function thereAre(n) { return 'There ' + (n === 1 ? 'is ' : 'are ') + n; }
  function r1(x) { return Math.round(x * 10) / 10; }
  function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
  function NUMW(n) { return K.words(n); }
  // the default Same tier: the tier whose key range holds the lesson's number (params.d), else the grade's usual one
  function tierOfD(list, d, key, dflt) {
    if (d == null) return dflt;
    for (var i = 0; i < list.length; i++) if (list[i][key + 'lo'] <= d && d <= list[i][key + 'hi']) return i;
    return d < list[0][key + 'lo'] ? 0 : list.length - 1;
  }

  // ---------------------------------------------------------------- drawing pieces
  function dot(cx, cy, r, col) { return '<circle data-dot="1" cx="' + r1(cx) + '" cy="' + r1(cy) + '" r="' + r1(r) + '" fill="' + (col || RED) + '" stroke="' + INK + '" stroke-width="1.5"/>'; }
  function thing(kind, cx, cy, s, col) { return kind === 'dot' || kind === 'counter' ? dot(cx, cy, s * 0.36, col) : Regen.drawObj(kind, cx, cy, s); }
  // n things in rows of cols, top-left at (x0, y0), cell s
  function grid(kind, n, cols, s, x0, y0, col) {
    var b = '';
    for (var i = 0; i < n; i++) b += thing(kind, x0 + (i % cols) * s + s / 2, y0 + Math.floor(i / cols) * s + s / 2, s, col);
    return b;
  }
  function cols5(n) { return n <= 5 ? Math.max(n, 1) : 5; }
  // a frame of per (5 or 10) cells with n counters from the top left (the first 'from' cells may hold another color)
  function frame(n, x0, y0, s, per, col, extra, extraCol) {
    var b = '';
    for (var i = 0; i < per; i++) {
      var cx = x0 + (i % 5) * s, cy = y0 + Math.floor(i / 5) * s;
      b += '<rect x="' + r1(cx) + '" y="' + r1(cy) + '" width="' + s + '" height="' + s + '" fill="#fff" stroke="#333" stroke-width="2"/>';
      if (i < n) b += dot(cx + s / 2, cy + s / 2, s * 0.36, col || RED);
      else if (extra && i < n + extra) b += dot(cx + s / 2, cy + s / 2, s * 0.36, extraCol || BLUE);
    }
    return b;
  }
  // dots on a round plate, in the usual dice and plate patterns (up to 10)
  var PLATE_PTS = {
    0: [], 1: [[0, 0]], 2: [[-0.4, -0.4], [0.4, 0.4]], 3: [[-0.45, -0.45], [0, 0], [0.45, 0.45]],
    4: [[-0.4, -0.4], [0.4, -0.4], [-0.4, 0.4], [0.4, 0.4]], 5: [[-0.45, -0.45], [0.45, -0.45], [0, 0], [-0.45, 0.45], [0.45, 0.45]],
    6: [[-0.4, -0.5], [0.4, -0.5], [-0.4, 0], [0.4, 0], [-0.4, 0.5], [0.4, 0.5]],
    7: [[-0.4, -0.5], [0.4, -0.5], [-0.4, 0], [0, 0], [0.4, 0], [-0.4, 0.5], [0.4, 0.5]],
    8: [[-0.5, -0.4], [-0.17, -0.4], [0.17, -0.4], [0.5, -0.4], [-0.5, 0.4], [-0.17, 0.4], [0.17, 0.4], [0.5, 0.4]],
    9: [[-0.45, -0.45], [0, -0.45], [0.45, -0.45], [-0.45, 0], [0, 0], [0.45, 0], [-0.45, 0.45], [0, 0.45], [0.45, 0.45]],
    10: [[-0.6, -0.3], [-0.3, -0.3], [0, -0.3], [0.3, -0.3], [0.6, -0.3], [-0.6, 0.3], [-0.3, 0.3], [0, 0.3], [0.3, 0.3], [0.6, 0.3]]
  };
  function plate(cx, cy, R, n, col, extra, extraCol) {
    var b = '<circle cx="' + r1(cx) + '" cy="' + r1(cy) + '" r="' + R + '" fill="#fff" stroke="#8a8a8a" stroke-width="3"/><circle cx="' + r1(cx) + '" cy="' + r1(cy) + '" r="' + r1(R * 0.82) + '" fill="none" stroke="#d0d0d0" stroke-width="2"/>';
    var all = n + (extra || 0), pts = PLATE_PTS[all], dr = all > 9 ? R * 0.1 : all > 7 ? R * 0.12 : R * 0.14;
    for (var i = 0; i < all; i++) b += dot(cx + pts[i][0] * R * 0.95, cy + pts[i][1] * R * 0.95, dr, i < n ? (col || RED) : (extraCol || BLUE));
    return b;
  }
  function tower(n, x, base, s) {
    var b = '';
    for (var i = 0; i < n; i++) b += '<rect data-cube="1" x="' + r1(x) + '" y="' + r1(base - (i + 1) * s) + '" width="' + s + '" height="' + s + '" fill="#3f9b3a" stroke="#1d5c1a" stroke-width="2"/>';
    return b;
  }
  function loop(x, y, w, h) { return '<rect data-key="1" x="' + r1(x - 8) + '" y="' + r1(y - 8) + '" width="' + r1(w + 16) + '" height="' + r1(h + 16) + '" rx="22" fill="none" stroke="' + KEYC + '" stroke-width="5"/>'; }
  function label(x, y, t) { return '<text x="' + r1(x) + '" y="' + r1(y) + '" text-anchor="middle" font-size="26" font-weight="700" font-family="Andika, sans-serif" fill="#1F4E8C">' + t + '</text>'; }

  // ======================================================================== pk_setpick
  // params.which: more | fewer | n (has n) | zero; params.look: obj | dots | frame | tower; params.hw: the lesson's word for
  // a set (set, group, box, plate, ten frame, tower, card, picture, bowl); params.obj: the lesson's things (look obj);
  // params.named: the prompt names the things ("Circle the box with more balls."); params.lt: K letters A, B, C;
  // params.k3: the lesson has 3 sets; params.q: 'circle' (Circle the set with more.) | 'find' (Find the group with more.) |
  // 'which' (Which set has more? Circle it.) | 'greatest' (Count each group. Circle the greatest group.) | 'shows'
  // (Circle the ten frame that shows 9.) | 'color' (Color the plate with 4 dots.); params.d: the lesson's number.
  var SP_HW = { obj: 'set', dots: 'plate', frame: 'ten frame', tower: 'tower' };
  function spTiers(P) {
    if (P.which === 'zero') return [{ k: 2, nlo: 2, nhi: 4, simple: 1 }, { k: 3, nlo: 2, nhi: 5, simple: 1 }, { k: 3, nlo: 1, nhi: 5, one: 1 }];
    if (P.which === 'n') {
      var t = [{ nlo: 1, nhi: 3, simple: 1 }, { nlo: 4, nhi: 5, simple: 1 }, { nlo: 6, nhi: 8, simple: 1 }, { nlo: 9, nhi: 10, simple: 1 }];
      if (P.look === 'frame' && P.grade === 'K') t.push({ nlo: 11, nhi: 20, simple: 1 });
      return t;
    }
    if (P.k3) return [{ k: 3, nlo: 1, nhi: 5, gap: 2, simple: 1 }, { k: 3, nlo: 6, nhi: 10, gap: 2, simple: 1 }, { k: 3, nlo: 6, nhi: 10, gap: 1 }];
    return [{ k: 2, nlo: 1, nhi: 5, gap: 2, simple: 1 }, { k: 2, nlo: 6, nhi: 10, gap: 2, simple: 1 }, { k: 2, nlo: 6, nhi: 10, gap: 1 }, { k: 3, nlo: 6, nhi: 10, gap: 1 }];
  }
  function spPic(counts, P, kind, right, key) {
    var look = P.look || 'obj', k = counts.length, body = '', x = 0, gap = P.hw === 'plate' || P.hw === 'bowl' ? 50 : 34, top = P.lt ? 38 : (P.hw === 'plate' || P.hw === 'bowl' ? 14 : 4), H = 0, boxes = [];
    var max = Math.max.apply(null, counts);
    counts.forEach(function (n, i) {
      var w, h, g = '';
      if (look === 'frame') {
        var s = 34, frames = max > 10 ? 2 : 1;
        w = 5 * s; h = frames * 2 * s + (frames - 1) * 12;
        for (var f = 0; f < frames; f++) g += frame(Math.max(0, Math.min(10, n - 10 * f)), x, top + f * (2 * s + 12), s, 10);
      } else if (look === 'dots') {
        var R = 62; w = 2 * R; h = 2 * R;
        g = plate(x + R, top + R, R, n);
      } else if (look === 'tower') {
        var cs = 30; w = cs + 40; h = Math.max(max, 3) * cs;
        g = tower(n, x + 20, top + h, cs);
      } else {
        var s2 = 40, c = max <= 2 ? 2 : max <= 6 ? 2 : max <= 9 ? 3 : max <= 16 ? 4 : 5  /* squarer sets: the picture fills a card, not a thin strip */, rows = Math.max(1, Math.ceil(max / c)), pad = 12;
        w = c * s2 + 2 * pad; h = rows * s2 + 2 * pad;
        var bg = P.hw === 'plate' || P.hw === 'bowl' ? '<ellipse cx="' + r1(x + w / 2) + '" cy="' + r1(top + h / 2) + '" rx="' + r1(w / 2 + 6) + '" ry="' + r1(h / 2 + 10) + '" fill="#fff" stroke="#8a8a8a" stroke-width="3"/>'
          : '<rect x="' + x + '" y="' + top + '" width="' + w + '" height="' + h + '" rx="14" fill="#f4f8ee" stroke="#4a7a2a" stroke-width="2.5"/>';
        g = bg + grid(kind, n, c, s2, x + pad, top + pad);
      }
      if (P.lt) body += label(x + w / 2, 28, 'ABC'[i]);
      body += '<g data-set="' + i + '">' + g + '</g>';
      boxes.push([x, top, w, h]);
      H = Math.max(H, top + h);
      x += w + gap;
    });
    if (look === 'tower') body += '<line x1="0" y1="' + H + '" x2="' + (x - gap) + '" y2="' + H + '" stroke="#888" stroke-width="3"/>';
    if (key) { var bx = boxes[right]; body += loop(bx[0], bx[1], bx[2], bx[3]); }
    var W = x - gap;
    return svgWrap(r1(W + 24), r1(H + 14), '<g transform="translate(12,4)">' + body + '</g>', 'sets to compare');
  }
  Regen.register('pk_setpick', {
    label: 'Circle the set (more, fewer, how many, zero)', grades: ['PK', 'K'], defaults: {},
    tiers: spTiers,
    ownTier: true,
    defaultTier: function (P, list) { return tierOfD(list, P.d, 'n', 1); },
    pick: function (r, t, P) {
      var which = P.which || 'more', k = t.k || (P.k3 ? 3 : 2);
      for (var tries = 0; tries < 300; tries++) {
        var counts = [], right;
        if (which === 'zero') {
          for (var i = 0; i < k; i++) counts.push(ri(r, t.nlo, t.nhi));
          if (t.one) counts[ri(r, 0, k - 1)] = 1;
          right = ri(r, 0, k - 1); counts[right] = 0;
          if (counts.filter(function (x) { return x === 0; }).length !== 1) continue;
          if (t.one && counts.indexOf(1) < 0) continue;
        } else if (which === 'n') {
          var n = ri(r, t.nlo, t.nhi); counts = [n];
          var near = n >= 4 ? [n - 1, n + 1, n - 2, n + 2] : [n + 1, n + 2, n - 1, n + 3];
          near = near.filter(function (x) { return x >= 1 && x <= (t.nhi > 10 ? 20 : 10); });
          if (k === 3 || P.k3) counts.push(near[0], near[1]); else counts.push(pick(r, near.slice(0, 2)));
          if (new Set(counts).size !== counts.length) continue;
          counts = shuffle(r, counts); right = counts.indexOf(n);
        } else {
          var hi = ri(r, Math.max(t.nlo, 2), t.nhi), g = t.gap === 1 ? 1 : ri(r, 2, Math.min(4, hi - 1));
          if (hi - g < 1) continue;
          counts = [hi, hi - g];
          if (k === 3) { var mid = hi - g - (t.gap === 1 ? 1 : ri(r, 1, 2)); if (mid < 1) continue; counts = [hi, hi - g, mid]; if (t.gap === 1) counts = [hi, hi - 1, hi - 1 - ri(r, 1, 2)]; if (counts[2] < 1) continue; }
          if (new Set(counts).size !== counts.length) continue;
          counts = shuffle(r, counts);
          right = counts.indexOf(which === 'fewer' ? Math.min.apply(null, counts) : Math.max.apply(null, counts));
        }
        var kind = kindOf(P.obj) || pick(r, THINGS);
        if ((P.look === 'dots') && Math.max.apply(null, counts) > 10) continue;
        return { counts: counts, right: right, kind: kind };
      }
      throw new Error('pk_setpick: no sets');
    },
    build: function (v, P) {
      var which = P.which || 'more', counts = v.counts, k = counts.length, look = P.look || 'obj', hw = P.hw || SP_HW[look];
      var kind = look === 'dots' ? 'dot' : look === 'frame' ? 'counter' : look === 'tower' ? 'cube' : v.kind;
      var things = noun(kind, 2), q = String(P.q || 'circle').toLowerCase(), n = counts[v.right], prompt;
      var withN = P.named ? ' ' + noun(kind, n) : '';
      if (which === 'zero') prompt = q === 'shows' ? 'Circle the ' + hw + ' that shows zero.' : q === 'none' ? 'Circle the ' + hw + ' with none.' : 'Circle the ' + hw + ' with zero' + (P.named ? ' ' + things : '') + '.';
      else if (which === 'n') prompt = (q === 'color' ? 'Color' : 'Circle') + ' the ' + hw + (q === 'shows' ? ' that shows ' + n : ' with ' + n + withN) + '.';
      else {
        var word = which === 'fewer' ? 'fewer' : 'more', most = which === 'fewer' ? 'fewest' : 'most', ns = P.named ? ' ' + things : '';
        if (q === 'greatest') prompt = 'Count each group. Circle the ' + (which === 'fewer' ? 'smallest' : 'greatest') + ' group.';
        else if (k === 3) prompt = (q === 'find' ? 'Find' : 'Circle') + ' the ' + hw + ' with the ' + most + ns + '.';
        else if (q === 'which') prompt = 'Which ' + hw + ' has ' + word + ns + '? Circle it.';
        else prompt = (q === 'find' ? 'Find' : 'Circle') + ' the ' + hw + ' with ' + word + ns + '.';
      }
      var names = P.lt ? ['A', 'B', 'C'].slice(0, k) : (k === 2 ? ['the ' + hw + ' on the left', 'the ' + hw + ' on the right'] : ['the ' + hw + ' on the left', 'the ' + hw + ' in the middle', 'the ' + hw + ' on the right']);
      var why = counts.map(function (c, i) {
        if (i === v.right) return '';
        if (which === 'zero') return 'it has ' + c;
        if (which === 'n') return c + ', not ' + n + (c === n + 1 || c === n - 1 ? ': counted one ' + (c > n ? 'twice' : 'too few') : '');
        return c + (which === 'fewer' ? ' is more than ' : ' is fewer than ') + n;
      });
      var counted = counts.join(', ');
      var steps = [{ text: 'Count each ' + hw + '.', change: counted, say: 'Touch and count: ' + counted + '.' },
        which === 'zero' ? { text: 'Zero means none.', change: 'none', say: 'Find the ' + hw + ' with nothing.' }
          : which === 'n' ? { text: 'Find the ' + hw + ' with ' + n + '.', change: String(n), say: 'Which one has ' + n + '?' }
            : { text: which === 'fewer' ? 'Find the fewest.' : 'Find the most.', change: n + (which === 'fewer' ? ' is the fewest' : ' is the most'), say: k === 2 ? (which === 'fewer' ? Math.min.apply(null, counts) + ' is fewer than ' + Math.max.apply(null, counts) + '.' : Math.max.apply(null, counts) + ' is more than ' + Math.min.apply(null, counts) + '.') : 'Compare all the groups.' },
        { text: (q === 'color' ? 'Color' : 'Circle') + ' it.', change: (q === 'color' ? 'color ' : 'circle ') + names[v.right], say: (q === 'color' ? 'Color ' : 'Circle ') + names[v.right] + '.' }];
      return {
        prompt: prompt, frame: '', picture: spPic(counts, P, kind, v.right, false), ans: [names[v.right]], steps: steps,
        mistake: counts.map(function (c, i) { return i === v.right ? '' : names[i] + ': ' + why[i]; }).filter(Boolean).join('; ') + '.',
        choices: { style: 'picture', items: names, right: v.right, why: why },
        meta: { keyPicture: spPic(counts, P, kind, v.right, true), counts: counts, max: which === 'zero' ? Math.max.apply(null, counts) : n }
      };
    }
  });

  // ======================================================================== pk_draw (Draw it)
  // params.ask:
  //   n      Draw 6 counters. / Draw 4 dots on the plate. / Draw 3 counters on the five frame. / Draw 9 counters on the ten frame.
  //          (params.holder box | plate | frame5 | frame10; params.obj the things; params.word: the number in words;
  //          params.top: "Fill the top row first.")
  //   color  Color 3 cups. (a row of empty circles) / Color 7. Fill the top row first. (params.holder frame10)
  //   each   Draw 1 counter for each bird. (the birds, an empty ten frame; params.box: I need [] counters.)
  //   more   Draw 1 more date. (PK, a drawing) / Draw 1 more counter. | 1 more than 7 is []. (K, params.box)
  //   less   Draw 1 less dot than this. (a plate of dots and an empty plate)
  //   same   Draw the same number of dots. (a plate of dots and an empty plate)
  //   make10 Draw counters to make 10. (a ten frame with some counters; params.box: 6 and [] make 10.)
  //   makeN  Make 8. Draw more counters. (a full top row)
  //   teen   Draw counters to show 12. (2 empty ten frames; params.box: 12 has 1 ten and [] ones. / params.box 'is10':
  //          12 is 10 and [].; params.q 'fill': Draw 18. Fill the first ten frame. Draw the ones in the next frame.)
  //   teen10 the first ten frame is full: Draw the counters for 13. (params.q 'for') / Draw 2 pom-poms in the empty box.
  //          Make 12. (params.q 'make', params.obj: a box of 10 and an empty box; regen-80 round 6)
  // A drawing has no boxes: meta.check 'teacher', meta.answerText what the drawing shows, meta.keyPicture the finished
  // picture (the drawn part in blue).
  var DR_TIERS = {
    n: [{ dlo: 1, dhi: 3, simple: 1 }, { dlo: 4, dhi: 6, simple: 1 }, { dlo: 7, dhi: 8, simple: 1 }, { dlo: 9, dhi: 10, simple: 1 }],
    n5: [{ dlo: 1, dhi: 1, simple: 1 }, { dlo: 2, dhi: 4, simple: 1 }, { dlo: 5, dhi: 5, simple: 1 }],
    teen: [{ dlo: 11, dhi: 12, simple: 1 }, { dlo: 13, dhi: 15, simple: 1 }, { dlo: 16, dhi: 18, simple: 1 }, { dlo: 19, dhi: 20, simple: 1 }],
    teen10: [{ dlo: 11, dhi: 12, simple: 1 }, { dlo: 13, dhi: 15, simple: 1 }, { dlo: 16, dhi: 17, simple: 1 }, { dlo: 18, dhi: 19, simple: 1 }],
    make10: [{ dlo: 1, dhi: 2, simple: 1 }, { dlo: 3, dhi: 6, simple: 1 }, { dlo: 7, dhi: 9, simple: 1 }],
    makeN: [{ dlo: 4, dhi: 5, simple: 1 }, { dlo: 6, dhi: 8, simple: 1 }, { dlo: 9, dhi: 10, simple: 1 }],
    more: [{ dlo: 1, dhi: 2, simple: 1 }, { dlo: 3, dhi: 5, simple: 1 }, { dlo: 6, dhi: 7, simple: 1 }, { dlo: 8, dhi: 9, simple: 1 }],
    less: [{ dlo: 2, dhi: 3, simple: 1 }, { dlo: 4, dhi: 6, simple: 1 }, { dlo: 7, dhi: 8, simple: 1 }, { dlo: 9, dhi: 10, simple: 1 }]
  };
  // teen with the box (12 has 1 ten and [] ones.): the number stays 12 to 19, as 20 has 2 tens
  var TEEN_BOX = [{ dlo: 12, dhi: 13, simple: 1 }, { dlo: 14, dhi: 16, simple: 1 }, { dlo: 17, dhi: 19, simple: 1 }];
  function drKey(P) {
    var a = P.ask || 'n';
    if ((a === 'n' || a === 'color') && P.holder === 'frame5') return 'n5';
    if (a === 'n' || a === 'color' || a === 'each' || a === 'same') return 'n';
    return a;
  }
  // the picture: the things given (left) and the empty place to draw; key: the drawn things in blue
  function drPic(v, P, key) {
    var a = P.ask || 'n', n = v.n, body = '', W = 0, H = 0, s = 44;
    if (a === 'teen10' && P.q === 'make') {
      var bs = 40, bw = 5 * bs + 24, bh = 2 * bs + 24;
      body += '<rect x="0" y="0" width="' + bw + '" height="' + bh + '" rx="14" fill="#fff" stroke="#4a7a2a" stroke-width="2.5"/><g data-part="given">' + grid('dot', 10, 5, bs, 12, 12, RED) + '</g>';
      body += '<rect x="' + (bw + 30) + '" y="0" width="' + bw + '" height="' + bh + '" rx="14" fill="#fff" stroke="#4a7a2a" stroke-width="2.5" stroke-dasharray="8 6"/>';
      body += '<g data-part="drawn">' + (key ? grid('dot', n - 10, 5, bs, bw + 42, 12, BLUE) : '') + '</g>';
      W = 2 * bw + 30; H = bh;
    } else if (a === 'teen10') {
      var fs2 = 40;
      body += '<g data-part="given">' + frame(10, 0, 0, fs2, 10, RED) + '</g><g data-part="drawn">' + frame(0, 5 * fs2 + 20, 0, fs2, 10, RED, key ? n - 10 : 0, BLUE) + '</g>';
      W = 10 * fs2 + 20; H = 2 * fs2;
    } else if (a === 'teen') {
      var fs = 40;
      body += '<g data-part="frames">' + frame(key ? 10 : 0, 0, 0, fs, 10, BLUE) + frame(key ? n - 10 : 0, 5 * fs + 20, 0, fs, 10, BLUE) + '</g>';
      W = 10 * fs + 20; H = 2 * fs;
    } else if (a === 'make10' || a === 'makeN') {
      body += '<g data-part="frames">' + frame(v.given, 0, 0, s, 10, RED, key ? v.draw : 0, BLUE) + '</g>';
      W = 5 * s; H = 2 * s;
    } else if (a === 'same' || a === 'less') {
      var R = 70;
      body += '<g data-part="given">' + plate(R, R, R, n) + '</g><g data-part="drawn">' + plate(3 * R + 40, R, R, 0, RED, key ? v.draw : 0, BLUE) + '</g>';
      W = 4 * R + 40; H = 2 * R;
    } else if (a === 'each') {
      var kind = v.kind, c = Math.min(n, 10);
      body += '<g data-part="given">' + grid(kind, n, c, s, 0, 0) + '</g>';
      body += '<g data-part="drawn">' + frame(0, 0, s + 22, s, 10, RED, key ? n : 0, BLUE) + '</g>';
      W = Math.max(c, 5) * s; H = s + 22 + 2 * s;
    } else if (a === 'more') {
      var kd = v.kind, cc = cols5(n + 1), rows = Math.ceil((n + 1) / cc), pad = 14;
      if (P.box) {
        body += '<g data-part="given">' + frame(n, 0, 0, s, 10, RED, key ? 1 : 0, BLUE) + '</g>';
        W = 5 * s; H = 2 * s;
      } else {
        W = cc * s + 2 * pad; H = rows * s + 2 * pad;
        body += '<rect x="0" y="0" width="' + W + '" height="' + H + '" rx="16" fill="#f4f8ee" stroke="#4a7a2a" stroke-width="2.5"/><g data-part="given">' + grid(kd, n, cc, s, pad, pad) + '</g>';
        if (key) body += '<g data-part="drawn">' + '<circle cx="' + r1(pad + (n % cc) * s + s / 2) + '" cy="' + r1(pad + Math.floor(n / cc) * s + s / 2) + '" r="' + r1(s * 0.5) + '" fill="none" stroke="' + BLUE + '" stroke-width="3" stroke-dasharray="5 4"/>' + thing(kd, pad + (n % cc) * s + s / 2, pad + Math.floor(n / cc) * s + s / 2, s) + '</g>';
      }
    } else if (a === 'color') {
      if (P.holder === 'frame10') {
        body += '<g data-part="drawn">' + frame(0, 0, 0, s, 10, RED, key ? n : 0, BLUE) + '</g>';
        W = 5 * s; H = 2 * s;
      } else {
        var m = v.m, c2 = Math.min(m, 6), b = '';
        for (var i = 0; i < m; i++) {
          var cx = (i % c2) * s + s / 2, cy = Math.floor(i / c2) * s + s / 2;
          b += i < n && key ? dot(cx, cy, s * 0.38, BLUE) : '<circle data-slot="1" cx="' + r1(cx) + '" cy="' + r1(cy) + '" r="' + r1(s * 0.38) + '" fill="#fff" stroke="' + INK + '" stroke-width="2"/>';
        }
        body += '<g data-part="drawn">' + b + '</g>';
        W = c2 * s; H = Math.ceil(m / c2) * s;
      }
    } else {   // n
      var h = P.holder || 'box';
      if (h === 'plate') { var R2 = 80; body += '<g data-part="drawn">' + plate(R2, R2, R2, 0, RED, key ? n : 0, BLUE) + '</g>'; W = H = 2 * R2; }
      else if (h === 'frame5' || h === 'frame10') { body += '<g data-part="drawn">' + frame(0, 0, 0, s, h === 'frame5' ? 5 : 10, RED, key ? n : 0, BLUE) + '</g>'; W = 5 * s; H = (h === 'frame5' ? 1 : 2) * s; }
      else {
        var c3 = cols5(Math.max(n, 5)); W = c3 * s + 40; H = Math.max(2, Math.ceil(n / c3)) * s + 40;
        body += '<rect x="0" y="0" width="' + W + '" height="' + H + '" rx="16" fill="#fff" stroke="#4a7a2a" stroke-width="2.5" stroke-dasharray="8 6"/>';
        if (key) body += '<g data-part="drawn">' + grid(kindOf(P.obj) || 'dot', n, c3, s, 20, 20, BLUE) + '</g>';
      }
    }
    return svgWrap(r1(W + 8), r1(H + 8), '<g transform="translate(4,4)">' + body + '</g>', 'draw it');
  }
  Regen.register('pk_draw', {
    label: 'Draw it (counters, dots, things)', grades: ['PK', 'K'], defaults: {},
    tiers: function (P) { var t = DR_TIERS[drKey(P)]; return (P.box === 1 || P.box === 'is10') && P.ask === 'teen' ? TEEN_BOX : t; },
    ownTier: true,
    defaultTier: function (P, list) { return tierOfD(list, P.d, 'd', 1); },
    pick: function (r, t, P) {
      var a = P.ask || 'n';
      for (var tries = 0; tries < 200; tries++) {
        var d = ri(r, t.dlo, t.dhi), v = { kind: kindOf(P.obj) || pick(r, THINGS), d: d };
        if (a === 'make10') { v.draw = d; v.given = 10 - d; v.n = 10; }
        else if (a === 'makeN') { v.n = d; v.given = ri(r, Math.max(1, d - 5), d - 1); v.draw = d - v.given; }
        else if (a === 'less') { v.n = d; v.draw = d - 1; }
        else if (a === 'more') { v.n = d; v.draw = 1; }
        else { v.n = d; v.draw = d; }
        if (a === 'teen' && P.box && d === 11) continue;
        if (a === 'teen' && P.box === 'is10' && d === 20) continue;
        if (a === 'color' && P.holder === 'frame10' && d >= 10) continue;   // color some: at least 1 stays white
        if (a === 'color') v.m = P.holder === 'frame10' ? 10 : Math.min(12, d + ri(r, 2, 3));
        if (a === 'n' && P.holder === 'frame5') v.dots = ri(r, 0, 1);   // only 5 numbers: dots or counters gives a full practice page
        return v;
      }
      throw new Error('pk_draw');
    },
    build: function (v, P) {
      var a = P.ask || 'n', n = v.n, kind = v.kind, thingN = P.obj && !kindOf(P.obj) ? P.obj : noun(kind, n), prompt, frameT = '', ans = [], txt;
      var said = P.word ? NUMW(n) : String(n), steps;
      var thingWord = function (k) { return P.obj ? (k === 1 ? String(P.obj).replace(/s$/, '') : P.obj) : 'counters'; };
      if (a === 'n') {
        var h = P.holder || 'box', what = h === 'plate' || (h === 'frame5' && v.dots) ? 'dots' : h === 'box' ? thingWord(n) : 'counters';
        if (n === 1) what = what.replace(/s$/, '');
        prompt = 'Draw ' + said + ' ' + what + (h === 'plate' ? ' on the plate' : h === 'frame5' ? ' on the five frame' : h === 'frame10' ? ' on the ten frame' : '') + '.' + (P.top ? ' Fill the top row first.' : '');
        txt = n + ' ' + what + ' drawn' + (h === 'frame10' && n > 5 ? ': 5 on top and ' + (n - 5) + ' below' : '');
        steps = [{ text: 'Say the number: ' + said + '.', change: String(n), say: 'We need ' + n + '.' }, { text: 'Draw one and count, one at a time.', change: (n > 3 ? '1, 2, 3 ... ' + n : [1, 2, 3].slice(0, n).join(', ')), say: 'Count as you draw.' }, { text: 'Stop at ' + n + '.', change: txt, say: 'The last number is ' + n + '.' }];
      } else if (a === 'color') {
        var cw = P.holder === 'frame10' ? '' : ' circles';
        if (n === 1) cw = cw.replace(/s$/, '');
        prompt = 'Color ' + n + cw + '.' + (P.holder === 'frame10' ? ' Fill the top row first.' : '');
        txt = n + ' colored' + (P.holder === 'frame10' ? (n > 5 ? ': the top row and ' + (n - 5) + ' below' : ' in the top row') : ', ' + (v.m - n) + ' left white');
        steps = [{ text: 'Say the number: ' + n + '.', change: String(n), say: 'We color ' + n + '.' }, { text: 'Color one and count.', change: (n > 3 ? '1, 2, 3 ... ' + n : [1, 2, 3].slice(0, n).join(', ')), say: 'Count as you color.' }, { text: 'Stop at ' + n + '.', change: txt, say: 'The rest stay white.' }];
      } else if (a === 'each') {
        prompt = 'Draw 1 counter for each ' + noun(kind, 1) + '.';
        if (P.box) { frameT = 'I need [] counters.'; ans = [String(n)]; }
        txt = n + (n === 1 ? ' counter' : ' counters');
        steps = [{ text: 'Count the ' + noun(kind, 2) + '.', change: String(n), say: 'Touch and count each one.' }, { text: 'Draw 1 counter for each one.', change: txt, say: 'One ' + noun(kind, 1) + ', one counter.' }, { text: 'I need ' + txt + '.', change: P.box ? String(n) : txt, say: 'The same number: ' + n + '.' }];
      } else if (a === 'more') {
        if (P.box) { prompt = 'Draw 1 more counter.'; frameT = '1 more than ' + n + ' is [].'; ans = [String(n + 1)]; }
        else prompt = 'Draw 1 more ' + noun(kind, 1) + '.';
        txt = '1 drawn: now there are ' + (n + 1);
        steps = [{ text: 'Count: ' + n + '.', change: String(n), say: thereAre(n) + '.' }, { text: 'Draw 1 more.', change: n + ', ' + (n + 1), say: 'Count on 1: ' + (n + 1) + '.' }, { text: '1 more than ' + n + ' is ' + (n + 1) + '.', change: P.box ? String(n + 1) : txt, say: 'Now there are ' + (n + 1) + '.' }];
      } else if (a === 'less' || a === 'same') {
        prompt = a === 'less' ? 'Draw 1 less dot than this.' : 'Draw the same number of dots.';
        txt = v.draw + (v.draw === 1 ? ' dot' : ' dots') + ' drawn';
        steps = [{ text: 'Count the dots on the plate.', change: String(n), say: thereAre(n) + '.' }, a === 'less' ? { text: '1 less: count back 1.', change: n + ', ' + (n - 1), say: '1 less than ' + n + ' is ' + (n - 1) + '.' } : { text: 'The same number: ' + n + '.', change: String(n), say: 'Draw the same amount.' }, { text: 'Draw ' + v.draw + (v.draw === 1 ? ' dot.' : ' dots.'), change: txt, say: 'Check: count again.' }];
      } else if (a === 'make10') {
        prompt = P.box ? 'Draw counters to fill the ten frame.' : 'Draw counters to make 10.';
        if (P.box) { frameT = v.given + ' and [] make 10.'; ans = [String(v.draw)]; }
        txt = v.draw + (v.draw === 1 ? ' counter' : ' counters') + ' drawn: the ten frame is full';
        steps = [{ text: 'Count the counters: ' + v.given + '.', change: String(v.given), say: thereAre(v.given) + '.' }, { text: 'Count the gaps.', change: String(v.draw), say: thereAre(v.draw) + (v.draw === 1 ? ' empty box.' : ' empty boxes.') }, { text: v.given + ' and ' + v.draw + ' make 10.', change: P.box ? String(v.draw) : txt, say: 'Fill the gaps to make 10.' }];
      } else if (a === 'makeN') {
        prompt = 'Make ' + n + '. Draw more counters.';
        txt = v.draw + (v.draw === 1 ? ' counter' : ' counters') + ' drawn: ' + v.given + ' and ' + v.draw + ' make ' + n;
        steps = [{ text: 'Count the counters: ' + v.given + '.', change: String(v.given), say: thereAre(v.given) + '.' }, { text: 'Count on to ' + n + '.', change: v.draw === 1 ? String(n) : (v.given + 1) + ' ... ' + n, say: 'Draw one and count on.' }, { text: v.given + ' and ' + v.draw + ' make ' + n + '.', change: txt, say: 'Stop at ' + n + '.' }];
      } else if (a === 'teen10') {
        var pw = P.obj || 'counters', ones = n - 10;
        prompt = P.q === 'make' ? 'Draw ' + ones + ' ' + (ones === 1 ? pw.replace(/s$/, '') : pw) + ' in the empty box. Make ' + n + '.' : 'Draw the counters for ' + n + '.';
        txt = ones + ' ' + (ones === 1 ? pw.replace(/s$/, '') : pw) + ' drawn in the empty ' + (P.q === 'make' ? 'box' : 'frame') + ': 10 and ' + ones + ' is ' + n;
        steps = [{ text: 'Count the full ' + (P.q === 'make' ? 'box' : 'ten frame') + ': 10.', change: '10', say: 'A full ten is 10.' }, { text: 'Count on from 10 to ' + n + '.', change: n === 11 ? '11' : '11 ... ' + n, say: 'Draw one and count on.' }, { text: '10 and ' + ones + ' is ' + n + '.', change: txt, say: 'Stop at ' + n + '.' }];
      } else {   // teen
        prompt = 'Draw counters to show ' + n + '.';
        if (P.q === 'fill') prompt = 'Draw ' + n + '. Fill the first ten frame. Draw the ones in the next frame.';
        if (P.box === 'is10') { frameT = n + ' is 10 and [].'; ans = [String(n - 10)]; }
        else if (P.box) { frameT = n + ' has 1 ten and [] ones.'; ans = [String(n - 10)]; }
        txt = '10 in the first frame and ' + (n - 10) + ' in the second';
        steps = [{ text: 'Fill the first ten frame: 10.', change: '10', say: 'A full ten frame is 10.' }, { text: 'Draw the ones in the next frame.', change: String(n - 10), say: '10 and ' + (n - 10) + ' make ' + n + '.' }, { text: n + ' has 1 ten and ' + (n - 10) + (n === 11 ? ' one.' : ' ones.'), change: P.box ? String(n - 10) : txt, say: 'Count on from 10 to check.' }];
      }
      var core = { prompt: prompt, frame: frameT, picture: drPic(v, P, false), ans: ans, steps: steps, mistake: '',
        meta: { keyPicture: drPic(v, P, true), max: v.d, n: n } };
      if (!ans.length) {
        core.meta.check = 'teacher'; core.meta.answerText = txt; core.meta.checkNote = 'Teacher check: ' + txt + '.';
        core.mistake = a === 'make10' ? 'Drawing ' + v.given + ' (the counters already there) instead of the gaps.' : a === 'less' ? 'Drawing ' + (n + 1) + ' (1 more, not 1 less).' : 'Drawing one too many or too few: count again.';
      } else core.mistake = a === 'make10' ? 10 + ' = counted all the boxes, not the gaps.' : a === 'more' ? n + ' = forgot the 1 more.' : a === 'teen' ? n + ' = the whole number, not the ones.' : (n + 1) + ' = counted one twice.';
      return core;
    }
  });

  // ======================================================================== pk_parts (part-whole scenes)
  // params.scene: pond (frogs on the log and in the pool) | hoop (beanbags inside and outside) | bug (spots on the 2 wings) |
  // plates (dots on 2 plates); params.ask: count (Count the frogs in the pool. Circle the number.; params.part a | b) |
  // both (How many frogs are on the log? How many are in the pool? | On the log: [] In the pool: []) |
  // missing (There are 5 frogs. 2 are on the log. How many are in the pool? Circle the number. / The whole is 6. How many
  // spots on the other wing? | The other wing: []) | draw (The whole is 4. Draw the frogs in the pool. / Draw 3 spots on the
  // other wing. Make 6. (params.q 'make') / The whole is 7. Draw the other part.); params.form circle | box.
  var PT_TIERS = [{ wlo: 2, whi: 3, simple: 1 }, { wlo: 4, whi: 5, simple: 1 }, { wlo: 6, whi: 7, simple: 1 }, { wlo: 8, whi: 10, simple: 1 }];
  var SCENE = {
    pond: { kind: 'frog', a: 'on the log', b: 'in the pool', whole: 'frogs' },
    hoop: { kind: 'beanbag', a: 'inside', b: 'outside', whole: 'beanbags' },
    bug: { kind: 'dot', a: 'on this wing', b: 'on the other wing', whole: 'spots' },
    plates: { kind: 'dot', a: 'on this plate', b: 'on the other plate', whole: 'dots' }
  };
  function ptPic(v, P, key) {
    var sc = P.scene || 'pond', a = v.a, b = v.b, body = '', W, H;
    var hidden = P.ask === 'draw' || (P.ask === 'missing' && (sc === 'bug' || sc === 'plates'));
    var bShown = hidden && !key ? 0 : b, bCol = hidden && key ? BLUE : null;
    if (sc === 'pond') {
      var s = 44, cA = Math.max(cols5(a), 2), cB = Math.max(cols5(Math.max(b, 2)), 2), wA = cA * s + 30, wB = cB * s + 30, hh = Math.ceil(Math.max(a, b, 1) / 5) * s + 30;
      body += '<rect x="0" y="0" width="' + wA + '" height="' + hh + '" rx="20" fill="#a0703a" stroke="#6b4421" stroke-width="3"/>' +
        '<g data-part="a">' + grid('frog', a, cA, s, 15, 15) + '</g>';
      body += '<ellipse cx="' + r1(wA + 30 + wB / 2) + '" cy="' + r1(hh / 2) + '" rx="' + r1(wB / 2 + 10) + '" ry="' + r1(hh / 2 + 2) + '" fill="#9fd3f0" stroke="#2f7fb5" stroke-width="3"/>' +
        '<g data-part="b">' + (bCol ? '<g data-key="1">' : '') + grid('frog', bShown, cB, s, wA + 30 + 15, 15) + (bCol ? '</g>' : '') + '</g>';
      W = wA + 30 + wB + 12; H = hh + 8;
    } else if (sc === 'hoop') {
      var s2 = 40, R = Math.max(80, Math.ceil(Math.sqrt(a)) * s2 * 0.75 + 20), cx = R + 4, cy = R + 4, inner = '';
      var cIn = a <= 4 ? 2 : 3;
      inner = grid('beanbag', a, cIn, s2, cx - cIn * s2 / 2, cy - Math.ceil(a / cIn) * s2 / 2);
      body += '<circle cx="' + cx + '" cy="' + cy + '" r="' + r1(R) + '" fill="#fff5f0" stroke="#e04a3a" stroke-width="6"/><g data-part="a">' + inner + '</g>';
      var outC = cols5(Math.max(bShown, 1)), ox = 2 * R + 40;
      body += '<g data-part="b">' + (bCol ? '<g data-key="1">' : '') + grid('beanbag', bShown, Math.min(outC, 3), s2, ox, 10) + (bCol ? '</g>' : '') + '</g>';
      W = ox + 3 * s2 + 10; H = 2 * R + 8;
    } else if (sc === 'bug') {
      var rx = 92, ry = 120, cx2 = rx + 10, cy2 = ry + 30;
      body += '<circle cx="' + (cx2 + rx) + '" cy="22" r="26" fill="#222"/>';
      body += '<ellipse cx="' + cx2 + '" cy="' + cy2 + '" rx="' + rx + '" ry="' + ry + '" fill="#e53935" stroke="#222" stroke-width="3"/>';
      body += '<ellipse cx="' + (cx2 + 2 * rx) + '" cy="' + cy2 + '" rx="' + rx + '" ry="' + ry + '" fill="#e53935" stroke="#222" stroke-width="3"/>';
      body += '<line x1="' + (cx2 + rx) + '" y1="' + (cy2 - ry) + '" x2="' + (cx2 + rx) + '" y2="' + (cy2 + ry) + '" stroke="#222" stroke-width="3"/>';
      var spots = function (n, x0, col) { var pts = PLATE_PTS[n], o = ''; for (var i = 0; i < n; i++) o += dot(x0 + pts[i][0] * rx * 0.85, cy2 + pts[i][1] * ry * 0.85, 13, col || '#222'); return o; };
      body += '<g data-part="a">' + spots(a, cx2) + '</g><g data-part="b">' + spots(bShown, cx2 + 2 * rx, bCol) + '</g>';
      W = 4 * rx + 20; H = cy2 + ry + 8;
    } else {   // plates
      var Rp = 74;
      body += '<g data-part="a">' + plate(Rp, Rp, Rp, a) + '</g><g data-part="b">' + plate(3 * Rp + 40, Rp, Rp, 0, RED, bShown, bCol || RED) + '</g>';
      W = 4 * Rp + 40; H = 2 * Rp;
    }
    return svgWrap(r1(W + 8), r1(H + 8), '<g transform="translate(4,4)">' + body + '</g>', 'parts and whole');
  }
  Regen.register('pk_parts', {
    label: 'Parts and whole in a picture', grades: ['PK', 'K'], defaults: {},
    tiers: function () { return PT_TIERS; },
    ownTier: true,
    defaultTier: function (P, list) { return tierOfD(list, P.d, 'w', 1); },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 200; tries++) {
        var w = ri(r, t.wlo, t.whi), a = ri(r, 1, w - 1), b = w - a;
        if ((P.scene === 'bug' || P.scene === 'plates') && (a > 10 || b > 10)) continue;
        if (P.ask === 'count' && ((P.part === 'a' ? a : b) < Math.ceil(w / 2) || (w >= 4 && (P.part === 'a' ? a : b) === w - 1 && r() < 0.6))) continue;
        if ((P.ask === 'missing' && P.form !== 'box') || P.ask === 'both') { if (b === a && r() < (P.ask === 'both' ? 0.5 : 1)) continue; }
        return { w: w, a: a, b: b };
      }
      throw new Error('pk_parts');
    },
    build: function (v, P) {
      var sc = SCENE[P.scene || 'pond'], ask = P.ask || 'count', w = v.w, a = v.a, b = v.b, thing = sc.whole, prompt, frameT = '', target = b, txt;
      var one = thing.replace(/s$/, ''), isAre = function (n) { return n === 1 ? 'is' : 'are'; };
      if (ask === 'both') {   // both parts: On the log: [] In the pool: []
        prompt = P.scene === 'hoop' ? w + ' ' + thing + '. How many are inside? How many are outside?' : 'How many ' + thing + ' are ' + sc.a + '? How many are ' + sc.b + '?';
        frameT = P.scene === 'hoop' ? 'Inside: [] Outside: []' : P.scene === 'bug' ? 'This wing: [] The other wing: []' : 'On the log: [] In the pool: []';   // bug: round 5
      } else if (ask === 'count') {
        target = P.part === 'a' ? a : b;
        prompt = 'Count the ' + thing + ' ' + (P.part === 'a' ? sc.a : sc.b) + '. Circle the number.';
      } else if (ask === 'missing') {
        if (P.scene === 'bug' || P.scene === 'plates') { prompt = 'The whole is ' + w + '. How many ' + thing + ' ' + sc.b + '?'; frameT = (P.scene === 'bug' ? 'The other wing' : 'The other plate') + ': []'; }
        else if (P.scene === 'hoop') prompt = w + ' ' + thing + '. ' + a + ' ' + isAre(a) + ' inside. How many are outside? Circle the number.';
        else prompt = 'There are ' + w + ' ' + thing + '. ' + a + ' ' + isAre(a) + ' ' + sc.a + '. How many are ' + sc.b + '? Circle the number.';
      } else {
        if (P.q === 'make') prompt = 'Draw ' + b + ' ' + (b === 1 ? one : thing) + ' ' + sc.b + '. Make ' + w + '.';
        else if (P.q === 'other') prompt = 'The whole is ' + w + '. Draw the other part.';
        else prompt = 'The whole is ' + w + '. Draw the ' + thing + ' ' + sc.b + '.';
      }
      var circle = ask !== 'draw' && !frameT;
      var steps = ask === 'count' ? [{ text: 'Find the ' + thing + ' ' + (P.part === 'a' ? sc.a : sc.b) + '.', change: 'one part', say: 'Look at one part only.' }, { text: 'Touch and count them.', change: String(target), say: thereAre(target) + '.' }]
        : [{ text: 'The whole is ' + w + '.', change: String(w), say: w + ' in all.' }, { text: 'One part is ' + a + '.', change: String(a), say: a + ' ' + sc.a + '.' }, { text: 'Count on from ' + a + ' to ' + w + '.', change: a + ' and ' + b + ' make ' + w, say: a + ' is a part and ' + b + ' is a part. The whole is ' + w + '.' }];
      var core = { prompt: prompt, frame: frameT, picture: ptPic(v, P, false), ans: [String(target)], steps: steps, mistake: '', meta: { keyPicture: ptPic(v, P, true), w: w, a: a, b: b, max: w } };
      if (ask === 'both') {
        core.ans = [String(a), String(b)];
        core.steps = [{ text: 'Count the ' + thing + ' ' + sc.a + '.', change: String(a), say: a + ' ' + sc.a + '.' },
          { text: 'Count the ' + thing + ' ' + sc.b + '.', change: String(b), say: b + ' ' + sc.b + '.' },
          { text: 'Check: ' + a + ' and ' + b + ' make ' + w + '.', change: a + ' and ' + b, say: a + ' is a part and ' + b + ' is a part. The whole is ' + w + '.' }];
        core.mistake = w + ' = the whole, not a part.';
      } else if (ask === 'draw') {
        txt = b + ' ' + (b === 1 ? one : thing) + ' ' + sc.b;
        core.ans = []; core.meta.check = 'teacher'; core.meta.answerText = txt; core.meta.checkNote = 'Teacher check: ' + txt + '.';
        steps.push({ text: 'Draw ' + b + '.', change: txt, say: 'Count all: ' + w + '.' });
        core.mistake = 'Drawing ' + w + ' (the whole) instead of the other part.';
      } else if (circle) {
        var its = [target - 1, target, target + 1].filter(function (x) { return x >= 1; });
        if (its.length < 3) its.push(target + 2);
        var why = its.map(function (x) { return x === target ? '' : ask === 'count' ? (x < target ? (target - x > 1 ? 'missed some' : 'missed one') : x - target > 1 ? 'counted too many' : 'counted one twice') : x === a ? 'the part given, not the missing part' : x < target ? 'counted on too few' : 'counted on too many'; });
        if (ask === 'missing' && its.indexOf(w) < 0 && w !== target) { its[its.length - 1] = w; why[why.length - 1] = 'the whole, not the part'; }
        var srt = its.map(function (x, i) { return [x, why[i]]; }).sort(function (p, q) { return p[0] - q[0]; });
        core.choices = { style: 'circle', items: srt.map(function (x) { return String(x[0]); }), right: srt.findIndex(function (x) { return x[0] === target; }), why: srt.map(function (x) { return x[1]; }) };
        steps.push({ text: 'Circle ' + target + '.', change: 'circle ' + target, say: 'Circle ' + target + '.' });
      } else {
        steps.push({ text: 'The other part is ' + b + '.', change: String(b), say: b + ' ' + sc.b + '.' });
        core.mistake = w + ' = the whole, not the part.';
      }
      return core;
    }
  });

  // ======================================================================== pk_double
  // params.ask: is (Double or not double? Circle.: circle the words double / not double) | pick (Circle the double.: 2 or 3
  // pictures) | find (Find double 3. Circle the number. / params.q 'count': Count. Circle the number. Double 3 is [5 6 7] /
  // params.q 'pot': Put 4 in the doubling pot. Circle what comes out.) | draw (Draw the same in the bottom row. Show double 2.
  // / params.q 'more': Make double 3. Draw 3 more. / 'wing': Draw the same spots on the other wing. / 'side': Draw the same
  // dots on the other side. / 'again': Draw the same again. Make double 2.); params.look: frame | bug | domino.
  var DB_TIERS = [{ hlo: 1, hhi: 1, simple: 1 }, { hlo: 2, hhi: 4, simple: 1 }, { hlo: 5, hhi: 5, simple: 1 }],
    DB_LONG = [{ hlo: 1, hhi: 2, simple: 1 }, { hlo: 3, hhi: 5, simple: 1 }, { hlo: 6, hhi: 9 }];
  function domino(x, y, l, r2, key, arr) {
    var w = 90, h = 90, b = '<rect x="' + x + '" y="' + y + '" width="' + (2 * w) + '" height="' + h + '" rx="12" fill="#fff" stroke="#333" stroke-width="3"/><line x1="' + (x + w) + '" y1="' + (y + 8) + '" x2="' + (x + w) + '" y2="' + (y + h - 8) + '" stroke="#333" stroke-width="3"/>';
    var side = function (n, x0, part) { var pts = spotPts(n, arr), o = ''; for (var i = 0; i < n; i++) o += dot(x0 + w / 2 + pts[i][0] * 34, y + h / 2 + pts[i][1] * 34, 8, '#222'); return '<g data-part="' + part + '">' + o + '</g>'; };
    return b + side(l, x, 'l') + side(r2, x + w, 'r');
  }
  // spots in the plate pattern, or (arr 1) in a line down the middle: the same number, another picture to copy
  function spotPts(n, arr) { if (!arr || n < 2) return PLATE_PTS[n]; var o = []; for (var i = 0; i < n; i++) o.push([0, -0.6 + 1.2 * i / (n - 1)]); return o; }
  function dbPic(l, rr, P, key, arr) {
    var look = P.look || 'frame', s = 46, body = '', W, H;
    var draw = P.ask === 'draw', shownR = draw && !key ? 0 : rr, col = draw && key ? BLUE : null;
    if (look === 'bug') {
      var rx = 80, ry = 105, cx = rx + 10, cy = ry + 30, sp = function (n, x0, c) { var pts = spotPts(n, arr), o = ''; for (var i = 0; i < n; i++) o += dot(x0 + pts[i][0] * rx * 0.85, cy + pts[i][1] * ry * 0.85, 12, c || '#222'); return o; };
      body += '<circle cx="' + (cx + rx) + '" cy="22" r="24" fill="#222"/><ellipse cx="' + cx + '" cy="' + cy + '" rx="' + rx + '" ry="' + ry + '" fill="#e53935" stroke="#222" stroke-width="3"/><ellipse cx="' + (cx + 2 * rx) + '" cy="' + cy + '" rx="' + rx + '" ry="' + ry + '" fill="#e53935" stroke="#222" stroke-width="3"/>';
      body += '<g data-part="l">' + sp(l, cx) + '</g><g data-part="r">' + sp(shownR, cx + 2 * rx, col) + '</g>';
      W = 4 * rx + 20; H = cy + ry + 6;
    } else if (look === 'domino') {
      body += domino(0, 0, l, shownR, false, arr); W = 180; H = 90;
    } else {
      var per = Math.max(l, rr) > 5 ? 10 : 5, fh = per === 10 ? 2 * s + 14 : s;
      body += '<g data-part="l">' + frame(l, 0, 0, s, per) + '</g><g data-part="r">' + frame(shownR, 0, fh, s, per, col || RED) + '</g>';
      W = 5 * s; H = per === 10 ? 4 * s + 14 : 2 * s;
    }
    return svgWrap(r1(W + 8), r1(H + 8), '<g transform="translate(4,4)">' + body + '</g>', 'double');
  }
  function dbPickPic(pairs, right, key) {
    var body = '', x = 0;
    pairs.forEach(function (pr, i) {
      body += '<g data-set="' + i + '">' + domino(x, 0, pr[0], pr[1]) + '</g>';
      if (key && i === right) body += loop(x, 0, 180, 90);
      x += 180 + 40;
    });
    return svgWrap(r1(x - 40 + 24), 114, '<g transform="translate(12,12)">' + body + '</g>', 'dominoes');
  }
  // the doubling pot (round 4): the things that go in on the left, an arrow, and the pot with a ? on it
  function potPic(h, kind) {
    var s = 46, cols = Math.min(h, 3), rows = Math.ceil(h / 3), bw = cols * s + 20, bh = Math.max(rows * s + 20, 110), body = '<g data-part="in">';
    body += '<rect x="2" y="2" width="' + bw + '" height="' + bh + '" rx="14" fill="#f4f8ee" stroke="#4a7a2a" stroke-width="2.5"/>';
    for (var i = 0; i < h; i++) body += thing(kind, 12 + (i % 3) * s + s / 2, 2 + (bh - rows * s) / 2 + Math.floor(i / 3) * s + s / 2, s);
    body += '</g>';
    var ax = bw + 14, cy = bh / 2 + 2;
    body += '<line x1="' + ax + '" y1="' + cy + '" x2="' + (ax + 44) + '" y2="' + cy + '" stroke="#1F4E8C" stroke-width="5"/><polygon points="' + (ax + 44) + ',' + (cy - 11) + ' ' + (ax + 62) + ',' + cy + ' ' + (ax + 44) + ',' + (cy + 11) + '" fill="#1F4E8C"/>';
    var px = ax + 80;
    body += '<path d="M' + px + ',' + (cy - 30) + ' L' + (px + 120) + ',' + (cy - 30) + ' L' + (px + 104) + ',' + (cy + 44) + ' Q' + (px + 60) + ',' + (cy + 58) + ' ' + (px + 16) + ',' + (cy + 44) + ' Z" fill="#8d6e63" stroke="#222" stroke-width="3"/>';
    body += '<rect x="' + (px - 8) + '" y="' + (cy - 42) + '" width="136" height="14" rx="7" fill="#6d4c41" stroke="#222" stroke-width="2.5"/>';
    body += '<text x="' + (px + 60) + '" y="' + (cy + 24) + '" text-anchor="middle" font-size="40" font-weight="700" fill="#fff" font-family="Andika,sans-serif">?</text>';
    return svgWrap(r1(px + 136), r1(bh + 6), body, 'doubling pot');
  }
  Regen.register('pk_double', {
    label: 'Doubles (PK)', grades: ['PK'], defaults: {},
    // round 4: the doubling pot and the ten frame forms go on to double 6 to 9 (two ten frames), so a page of 8 never repeats
    tiers: function (P) { return P.q === 'potobj' || (P.ask === 'draw' && (P.look || 'frame') === 'frame') ? DB_LONG : DB_TIERS; },
    ownTier: true,
    defaultTier: function (P, list) { return tierOfD(list, P.d, 'h', 1); },
    pick: function (r, t, P) {
      var h = ri(r, t.hlo, t.hhi), v = { h: h };
      v.alt = r() < 0.5; v.arr = P.look === 'bug' || P.look === 'domino' ? (r() < 0.5 ? 1 : 0) : 0;
      if (P.ask === 'is') {
        v.other = h;
        if (r() < 0.5) {
          var offs = (t.hlo <= 1 ? [1, 2] : [-1, 1]).map(function (d) { return h + d; }).filter(function (x) { return x >= 1 && x <= 5; });
          v.other = pick(r, offs);
        }
      }
      if (P.ask === 'pick') {
        var k = h >= 4 ? 3 : 2, pairs = [[h, h]];
        for (var i = 1; i < k; i++) { var a = ri(r, 1, 5), b = a + pick(r, [-1, 1, 2]); if (b < 1 || b > 5) b = a === 1 ? 2 : a - 1; pairs.push(r() < 0.5 ? [a, b] : [b, a]); }
        var keys = pairs.map(function (p) { return p.join('-'); });
        if (new Set(keys).size !== k) pairs[k - 1] = [h, h === 1 ? 3 : h - 1];
        pairs = shuffle(r, pairs); v.pairs = pairs; v.right = pairs.findIndex(function (p) { return p[0] === p[1]; });
      }
      return v;
    },
    build: function (v, P) {
      var h = v.h, ask = P.ask || 'find', q = P.q || '', prompt, core, steps;
      if (ask === 'pick') {
        var names = v.pairs.length === 2 ? ['the domino on the left', 'the domino on the right'] : ['the domino on the left', 'the domino in the middle', 'the domino on the right'];
        var why = v.pairs.map(function (p, i) { return i === v.right ? '' : p[0] + ' and ' + p[1] + ' are not the same'; });
        steps = [{ text: 'Count both sides of each domino.', change: v.pairs.map(function (p) { return p.join(' and '); }).join(', '), say: 'A double has the same on both sides.' },
          { text: 'Circle ' + h + ' and ' + h + '.', change: 'circle ' + names[v.right], say: 'Double ' + h + ' is ' + 2 * h + '.' }];
        return { prompt: 'Circle the double.', frame: '', picture: dbPickPic(v.pairs, v.right, false), ans: [names[v.right]], steps: steps,
          mistake: v.pairs.map(function (p, i) { return i === v.right ? '' : names[i] + ': ' + why[i]; }).filter(Boolean).join('; ') + '.',
          choices: { style: 'picture', items: names, right: v.right, why: why }, meta: { keyPicture: dbPickPic(v.pairs, v.right, true), max: h } };
      }
      if (ask === 'is') {
        var isD = v.other === h, word = isD ? 'double' : 'not double';
        steps = [{ text: 'Count each side.', change: h + ' and ' + v.other, say: 'This side has ' + h + '. That side has ' + v.other + '.' },
          { text: isD ? 'The sides are the same.' : 'The sides are not the same.', change: word, say: isD ? 'Double ' + h + ' is ' + 2 * h + '.' : h + ' and ' + v.other + ' are different.' },
          { text: 'Circle ' + word + '.', change: 'circle ' + word, say: 'Circle ' + word + '.' }];
        return { prompt: 'Double or not double? Circle.', frame: '', picture: dbPic(h, v.other, P, false), ans: [word], steps: steps,
          mistake: '', choices: { style: 'circle', items: ['double', 'not double'], right: isD ? 0 : 1, why: isD ? ['', 'the sides are the same'] : ['the sides are not the same', ''] }, meta: { max: h } };
      }
      if (ask === 'find' && q === 'potobj') {
        // round 4: Put 3 cubes into the doubling pot. What comes out? | Double 3 is []. (the things go in; the pot shows ?)
        var kind = kindOf(P.obj) || 'dot', tgt2 = 2 * h;
        steps = [{ text: 'Count what goes in: ' + h + '.', change: String(h), say: h + ' ' + noun(kind, h) + ' go in.' }, { text: 'Double is the same again: ' + h + ' and ' + h + '.', change: h + ' and ' + h, say: 'The same again comes out.' }, { text: 'Count them all.', change: String(tgt2), say: 'Double ' + h + ' is ' + tgt2 + '.' }];
        return { prompt: 'Put ' + h + ' ' + noun(kind, h) + ' into the doubling pot. What comes out?', frame: 'Double ' + h + ' is [].', picture: potPic(h, kind), ans: [String(tgt2)], steps: steps,
          mistake: h + ' = only what went in, not the double.', meta: { max: h } };
      }
      if (ask === 'find') {
        prompt = q === 'pot' ? 'Put ' + h + ' in the doubling pot. Circle what comes out.' : q === 'count' ? 'Count. Circle the number.' : 'Find double ' + h + '. Circle the number.';
        var tgt = 2 * h, its = [tgt - 1, tgt, tgt + 1];
        if (h >= 2) its = v.alt ? [h, tgt - 1, tgt] : [h, tgt, tgt + 1];
        var wy = its.map(function (x) { return x === tgt ? '' : x === h ? 'only one side, not double' : x < tgt ? 'counted one too few' : 'counted one too many'; });
        steps = [{ text: 'Double ' + h + ' is ' + h + ' and ' + h + '.', change: h + ' and ' + h, say: 'The same again.' }, { text: 'Count them all.', change: String(tgt), say: h + ' and ' + h + ' make ' + tgt + '.' }, { text: 'Circle ' + tgt + '.', change: 'circle ' + tgt, say: 'Double ' + h + ' is ' + tgt + '.' }];
        core = { prompt: prompt, frame: '', picture: dbPic(h, h, P, false), ans: [String(tgt)], steps: steps, mistake: '',
          choices: { style: 'circle', items: its.map(String), right: its.indexOf(tgt), why: wy }, meta: { max: h } };
        if (q === 'count') core.choices.pre = 'Double ' + h + ' is';
        return core;
      }
      // draw
      prompt = q === 'show' ? 'Show double ' + h + '.' : q === 'showis' ? 'Show double ' + h + '. Double ' + h + ' is ___.' : q === 'more' ? 'Make double ' + h + '. Draw ' + h + ' more.' : q === 'wing' ? 'Draw the same spots on the other wing.' : q === 'side' ? 'Draw the same dots on the other side.' : q === 'again' ? 'Draw the same again. Make double ' + h + '.' : 'Draw the same in the bottom ' + (h > 5 ? 'frame' : 'row') + '. Show double ' + h + '.';
      var txt = h + (h === 1 ? ' drawn' : ' drawn') + ': double ' + h + ' is ' + 2 * h;
      steps = [{ text: 'Count the first side: ' + h + '.', change: String(h), say: thereAre(h) + '.' }, { text: 'Draw the same: ' + h + ' more.', change: h + ' and ' + h, say: 'A double is the same again.' }, { text: 'Count all.', change: txt, say: 'Double ' + h + ' is ' + 2 * h + '.' }];
      if (q === 'showis') {   // round 4: draw it, then write the double in the box
        steps[2] = { text: 'Count all. Write it.', change: String(2 * h), say: 'Double ' + h + ' is ' + 2 * h + '.' };
        return { prompt: 'Show double ' + h + '.', frame: 'Double ' + h + ' is [].', picture: dbPic(h, h, P, false, v.arr), ans: [String(2 * h)], steps: steps, mistake: h + ' = only one side, not the double.',
          meta: { keyPicture: dbPic(h, h, P, true, v.arr), max: h } };
      }
      return { prompt: prompt, frame: '', picture: dbPic(h, h, P, false, v.arr), ans: [], steps: steps, mistake: 'Drawing a different number: the two sides are not the same.',
        meta: { keyPicture: dbPic(h, h, P, true, v.arr), check: 'teacher', answerText: txt, checkNote: 'Teacher check: ' + txt + '.', max: h } };
    }
  });

  // ======================================================================== pk_pairs (odd or even)
  // params.ask: oe (Count the eyes. Find: odd or even. / params.q 'pairs': Make pairs. Odd or even? Circle it. / 'circle':
  // Make pairs. Circle odd or even.) | alone (Circle the apple with no partner.) | group (Circle the group where everyone has
  // a partner.) | loops (Draw a loop around each pair.: a drawing; the answer is how many loops); params.obj.
  var PR_TIERS = [{ plo: 2, phi: 3, simple: 1 }, { plo: 4, phi: 7, simple: 1 }, { plo: 8, phi: 10, simple: 1 }, { plo: 11, phi: 12, simple: 1 }];
  function pairPic(n, kind, loose, key, pairsKey, low) {
    // things in 2 rows (pairs are columns); the odd one sits alone at the end of the top row (low: the bottom row)
    var s = 50, cols = Math.ceil(n / 2), body = '';
    for (var i = 0; i < n; i++) {
      var c = Math.floor(i / 2), row = (i % 2) ^ (low && n % 2 && i === n - 1 ? 1 : 0);
      body += thing(kind, 10 + c * (s + (loose ? 6 : 0)) + s / 2, 10 + row * s + s / 2, s);
    }
    if (key && n % 2) body += '<circle data-key="1" cx="' + r1(10 + (cols - 1) * (s + (loose ? 6 : 0)) + s / 2) + '" cy="' + r1(10 + (low ? 1.5 : 0.5) * s) + '" r="' + r1(s * 0.56) + '" fill="none" stroke="' + KEYC + '" stroke-width="4"/>';
    if (pairsKey) for (var p = 0; p < Math.floor(n / 2); p++) body += '<rect data-key="1" x="' + r1(10 + p * s + 3) + '" y="12" width="' + (s - 6) + '" height="' + (2 * s - 4) + '" rx="20" fill="none" stroke="' + BLUE + '" stroke-width="3"/>';
    return { body: body, w: 20 + cols * (s + (loose ? 6 : 0)), h: 20 + 2 * s };
  }
  Regen.register('pk_pairs', {
    label: 'Pairs: odd or even (PK)', grades: ['PK', 'K'], defaults: {},
    tiers: function (P) { return P.ask === 'alone' ? [{ plo: 3, phi: 3, simple: 1 }, { plo: 5, phi: 9, simple: 1 }, { plo: 11, phi: 13, simple: 1 }] : PR_TIERS; },
    ownTier: true,
    defaultTier: function (P, list) { return tierOfD(list, P.d, 'p', 1); },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 100; tries++) {
        var n = ri(r, t.plo, t.phi), v = { n: n, low: r() < 0.5, kind: kindOf(P.obj) || pick(r, ['apple', 'strawberry', 'car', 'duck', 'star', 'shell', 'counter']) };
        if (P.ask === 'alone' && n % 2 === 0) continue;
        if (P.ask === 'group') v.ns = shuffle(r, [n, n + 1]);
        return v;
      }
      throw new Error('pk_pairs');
    },
    build: function (v, P) {
      var n = v.n, kind = v.kind, ask = P.ask || 'oe', many = noun(kind, 2), odd = n % 2 === 1, steps, pic;
      if (ask === 'group') {
        var body = '', x = 0, boxes = [], ev = v.ns.findIndex(function (k) { return k % 2 === 0; }), H = 0;
        v.ns.forEach(function (k, i) { var pp = pairPic(k, kind, false); body += '<g data-set="' + i + '" transform="translate(' + x + ',0)">' + pp.body + '</g>'; boxes.push([x, 0, pp.w, pp.h]); H = Math.max(H, pp.h); x += pp.w + 40; });
        var names = ['the group on the left', 'the group on the right'], why = v.ns.map(function (k, i) { return i === ev ? '' : k + ' is odd: one has no partner'; });
        var mk = function (key) { return svgWrap(r1(x - 40 + 24), r1(H + 24), '<g transform="translate(12,12)">' + body + (key ? loop(boxes[ev][0], 0, boxes[ev][2], boxes[ev][3]) : '') + '</g>', 'groups'); };
        steps = [{ text: 'Make pairs in each group.', change: v.ns.join(' and '), say: 'Put them 2 by 2.' }, { text: 'Find the group with no one left over.', change: v.ns[ev] + ' is even', say: 'Everyone has a partner.' }, { text: 'Circle it.', change: 'circle ' + names[ev], say: 'Circle ' + names[ev] + '.' }];
        return { prompt: 'Circle the group where everyone has a partner.', frame: '', picture: mk(false), ans: [names[ev]], steps: steps, mistake: names[1 - ev] + ': ' + why[1 - ev] + '.',
          choices: { style: 'picture', items: names, right: ev, why: why }, meta: { keyPicture: mk(true), max: Math.max.apply(null, v.ns) } };
      }
      var pp2 = pairPic(n, kind, ask === 'alone', false, false, v.low), wrap = function (b) { return svgWrap(r1(pp2.w), r1(pp2.h), b, many); };
      pic = wrap(pp2.body);
      if (ask === 'alone') {
        var name = 'the ' + noun(kind, 1) + ' on its own';
        steps = [{ text: 'Make pairs: 2 by 2.', change: (n - 1) / 2 + (n === 3 ? ' pair' : ' pairs'), say: 'Each one finds a partner.' }, { text: 'Find the one left over.', change: '1 left over', say: n + ' is odd.' }, { text: 'Circle it.', change: 'circle ' + name, say: 'Circle the ' + noun(kind, 1) + ' with no partner.' }];
        return { prompt: 'Circle the ' + noun(kind, 1) + ' with no partner.', frame: '', picture: pic, ans: [name], steps: steps, mistake: 'Circling one that has a partner.',
          choices: { style: 'picture', items: [name, art(noun(kind, 1)) + ' in a pair'], right: 0, why: ['', 'it has a partner'] }, meta: { keyPicture: wrap(pairPic(n, kind, true, true, false, v.low).body), max: n } };
      }
      if (ask === 'loops') {
        var pr = Math.floor(n / 2), txt = pr + (pr === 1 ? ' loop' : ' loops') + (odd ? ' and 1 left over' : '');
        steps = [{ text: 'Find 2 that go together.', change: '2', say: 'A pair is 2.' }, { text: 'Draw a loop around them.', change: '1 loop', say: 'Then the next 2.' }, { text: 'Count the loops.', change: txt, say: odd ? 'One is left over.' : 'Everyone has a partner.' }];
        return { prompt: 'Draw a loop around each pair.', frame: '', picture: pic, ans: [], steps: steps, mistake: 'A loop around 1 or 3: a pair is 2.',
          meta: { keyPicture: wrap(pairPic(n, kind, false, false, true).body), check: 'teacher', answerText: txt, checkNote: 'Teacher check: ' + txt + '.', max: n } };
      }
      if ((P.q || '') === 'npairs') {   // round 4: 6 apples. Make pairs. | [] pairs. [] left over.
        var np = Math.floor(n / 2), lf = n % 2;
        steps = [{ text: 'Count: ' + n + '.', change: String(n), say: thereAre(n) + '.' }, { text: 'Make pairs: 2 by 2.', change: np + (np === 1 ? ' pair' : ' pairs'), say: 'Each one finds a partner.' }, { text: lf ? '1 is left over.' : 'None is left over.', change: np + ', ' + lf, say: n + ' is ' + (odd ? 'odd' : 'even') + '.' }];
        return { prompt: n + ' ' + many + '. Make pairs.', frame: '[] pairs. [] left over.', picture: pic, ans: [String(np), String(lf)], join: ', ', steps: steps, mistake: 'Counting each pair as 1 thing, or forgetting the one left over.', meta: { max: n } };
      }
      var q = P.q || 'find', prompt = q === 'noe' ? n + ' ' + many + '. Make pairs. Odd or even? Circle it.' : q === 'noe2' ? n + ' ' + many + '. Odd or even? Circle it.' : q === 'pairs' ? 'Make pairs. Odd or even? Circle it.' : q === 'circle' ? 'Make pairs. Circle odd or even.' : 'Count the ' + many + '. Find: odd or even. Circle it.';
      var word = odd ? 'odd' : 'even';
      steps = [{ text: 'Count: ' + n + '.', change: String(n), say: thereAre(n) + '.' }, { text: 'Make pairs.', change: Math.floor(n / 2) + (n < 4 ? ' pair' : ' pairs') + (odd ? ', 1 left over' : ''), say: odd ? 'One is left over.' : 'Everyone has a partner.' }, { text: n + ' is ' + word + '. Circle it.', change: 'circle ' + word, say: n + ' is ' + word + '.' }];
      return { prompt: prompt, frame: '', picture: pic, ans: [word], steps: steps, mistake: '',
        choices: { style: 'circle', items: ['odd', 'even'], right: odd ? 0 : 1, why: odd ? ['', 'one is left over'] : ['everyone has a partner', ''] }, meta: { max: n } };
    }
  });

  // ======================================================================== pk_match (one-to-one)
  // Draw lines. Can each bird have an apple? Yes / No. The animals on top, the things below, spread out more at Harder
  // ("spread out is not more"). params.a, params.b: the lesson's animal and thing (else chosen); params.claim: Tiny says:
  // "Each bird can have an apple." Draw lines. Is Tiny right?
  var MT_A = ['bird', 'duck', 'frog', 'chick', 'sheep', 'cow', 'camel', 'fish'], MT_B = ['apple', 'cookie', 'ball', 'strawberry', 'date', 'flower', 'star', 'shell'];
  var MT_TIERS = [{ lo: 2, hi: 4, gap: 2, simple: 1 }, { lo: 3, hi: 5, gap: 1, simple: 1 }, { lo: 6, hi: 8, gap: 1, simple: 1 }, { lo: 6, hi: 8, gap: 1, spread: 1 }];
  function mtPic(na, nb, ka, kb, spread) {
    var s = 52, gapB = spread ? 78 : s, wa = na * s, wb = nb * gapB, W = Math.max(wa, wb) + 20, body = '';
    body += '<g data-part="a">' + grid(ka, na, na, s, (W - wa) / 2, 6) + '</g>';
    body += '<g data-part="b">';
    for (var i = 0; i < nb; i++) body += thing(kb, (W - wb) / 2 + i * gapB + gapB / 2, 6 + s + 60 + s / 2, s);
    body += '</g>';
    return svgWrap(r1(W), r1(2 * s + 72), body, 'match');
  }
  function art(w) { return /^[aeiou]/.test(w) ? 'an ' + w : 'a ' + w; }
  Regen.register('pk_match', {
    label: 'One-to-one: can each one have one?', grades: ['K'], defaults: {},
    tiers: function () { return MT_TIERS; },
    defaultTier: function () { return 1; },
    pick: function (r, t, P) {
      var na = ri(r, t.lo, t.hi), yes = r() < 0.5, nb = yes ? na + (t.gap === 2 ? 2 : pick(r, [0, 1])) : na - t.gap;
      if (nb < 1) nb = na + 1;
      var ka = kindOf(P.a) && MT_A.indexOf(kindOf(P.a)) >= 0 ? kindOf(P.a) : pick(r, MT_A), kb = kindOf(P.b) && MT_B.indexOf(kindOf(P.b)) >= 0 ? kindOf(P.b) : pick(r, MT_B);
      return { na: na, nb: nb, ka: ka, kb: kb, spread: !!t.spread };
    },
    build: function (v, P) {
      var ok = v.nb >= v.na, a1 = noun(v.ka, 1), b1 = noun(v.kb, 1), ans = ok ? 'Yes' : 'No', prompt, story = '';
      if (P.claim) { prompt = 'Tiny says: "Each ' + a1 + ' can have ' + art(b1) + '." Draw lines. Is Tiny right? Circle Yes or No.'; }
      else prompt = 'Draw lines. Can each ' + a1 + ' have ' + art(b1) + '? Circle Yes or No.';
      var left = Math.abs(v.nb - v.na);
      var steps = [{ text: 'Draw a line from each ' + a1 + ' to ' + art(b1) + '.', change: 'one line each', say: 'One ' + a1 + ', one ' + b1 + '.' },
        { text: ok ? 'Every ' + a1 + ' has ' + art(b1) + '.' : left + ' ' + noun(v.ka, left) + ' ' + (left === 1 ? 'has' : 'have') + ' no ' + b1 + '.', change: ok ? (left ? left + ' ' + noun(v.kb, left) + ' left over' : 'the same') : left + ' with no ' + b1, say: v.spread ? 'Spread out does not mean more.' : 'Look for one with no line.' },
        { text: 'Circle ' + ans + '.', change: 'circle ' + ans, say: ans + '.' }];
      return { prompt: prompt, story: story, frame: '', picture: mtPic(v.na, v.nb, v.ka, v.kb, v.spread), ans: [ans], steps: steps, mistake: '',
        choices: { style: 'circle', items: ['Yes', 'No'], right: ok ? 0 : 1, why: ok ? ['', 'each ' + a1 + ' has ' + art(b1)] : [left + ' ' + noun(v.ka, left) + (left === 1 ? ' has no ' : ' have no ') + b1, ''] }, meta: { max: Math.max(v.na, v.nb) } };
    }
  });

  // ======================================================================== pk_words (circle the word in the sentence)
  // params.ask: fms (Ali has 5 cubes. Sara has 7 cubes. Circle the word. | Ali has [fewer more]; params.same: the lesson
  // shows "same" too: [fewer more same] and the sentence "Ali and Sara have the") | lgt (Count. Circle the words. / Circle
  // the words that fit. | 2 is [less than / greater than] 3.; params.eq: equal to is a choice too); params.lead: the lesson's
  // instruction (Count. Circle the words. / Circle the words. / Circle the words that fit.); params.obj: the things.
  var WD_TIERS = [{ xlo: 1, xhi: 5, simple: 1 }, { xlo: 6, xhi: 10, simple: 1 }, { xlo: 11, xhi: 20, simple: 1 }, { xlo: 21, xhi: 99, simple: 1 }];
  Regen.register('pk_words', {
    label: 'Circle the word: fewer, more, less than, greater than', grades: ['K', 'G1'], defaults: {},
    tiers: function (P) { return P.grade === 'G1' ? WD_TIERS : WD_TIERS.slice(0, 3); },
    ownTier: true,
    defaultTier: function (P, list) { return tierOfD(list, P.d, 'x', P.grade === 'G1' ? 2 : 1); },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 100; tries++) {
        var x = ri(r, Math.max(t.xlo, 1), t.xhi), y, eq = (P.same || P.eq) && r() < 0.3;
        y = eq ? x : ri(r, Math.max(1, t.xlo - 3), t.xhi);
        if (!eq && y === x) continue;
        if (Math.max(x, y) < t.xlo) continue;
        var names = shuffle(r, K.NAMES).slice(0, 2);
        return { x: x, y: y, names: names, kind: kindOf(P.obj) || 'cube', ask: r() < 0.5 ? 0 : 1 };
      }
      throw new Error('pk_words');
    },
    build: function (v, P) {
      var x = v.x, y = v.y, ask = P.ask || 'lgt', steps, ch, prompt;
      if (ask === 'fms') {
        var A = v.names[0], B = v.names[1], th = noun(v.kind, 2), who = v.ask ? B : A, mine = v.ask ? y : x, other = v.ask ? x : y;
        var items = P.same ? ['fewer', 'more', 'same'] : ['fewer', 'more'], word = mine === other ? 'same' : mine < other ? 'fewer' : 'more';
        prompt = A + ' has ' + x + ' ' + noun(v.kind, x) + '. ' + B + ' has ' + y + ' ' + noun(v.kind, y) + '. Circle the word.';
        var pre = word === 'same' ? A + ' and ' + B + ' have the' : who + ' has';
        var post = word === 'same' ? 'number of ' + th + '.' : th + '.';
        ch = { style: 'circle', items: items, right: items.indexOf(word), why: items.map(function (w) { return w === word ? '' : w === 'same' ? x + ' and ' + y + ' are not the same' : w === 'fewer' ? mine + ' is not fewer than ' + other : mine + ' is not more than ' + other; }), pre: pre, post: post };
        steps = [{ text: 'Compare ' + x + ' and ' + y + '.', change: x + ' and ' + y, say: 'Line them up and match.' }, { text: word === 'same' ? 'They have the same.' : who + ' has ' + word + '.', change: 'circle ' + word, say: word === 'same' ? x + ' and ' + y + ' are the same.' : mine + ' is ' + (word === 'fewer' ? 'fewer' : 'more') + ' than ' + other + '.' }];
        return { prompt: prompt, frame: '', picture: '', ans: [word], steps: steps, mistake: '', choices: ch, meta: { max: Math.max(x, y) } };
      }
      var its = P.eq ? ['less than', 'greater than', 'equal to'] : ['less than', 'greater than'];
      if (!P.eq && x === y) y = x + 1;
      var w2 = x < y ? 'less than' : x > y ? 'greater than' : 'equal to';
      prompt = P.lead ? P.lead.replace(/^Count\. /, '') : 'Circle the words that fit.';   // no picture: nothing to count
      ch = { style: 'circle', items: its, right: its.indexOf(w2), why: its.map(function (w) { return w === w2 ? '' : x + ' is not ' + w + ' ' + y; }), pre: x + ' is', post: y + '.' };
      steps = [{ text: 'Compare ' + x + ' and ' + y + '.', change: x + ' and ' + y, say: x > 10 || y > 10 ? 'Compare the tens, then the ones.' : 'Which number is more?' }, { text: x + ' is ' + w2 + ' ' + y + '.', change: 'circle ' + w2, say: 'Circle ' + w2 + '.' }];
      return { prompt: prompt, frame: '', picture: '', ans: [w2], steps: steps, mistake: '', choices: ch, meta: { max: Math.max(x, y) } };
    }
  });


  // ======================================================================== pk_colors (color the parts; regen-80 round 6)
  // A teacher-checked drawing with ONE right finished picture: "Color 1 red. Color 3 blue." / "Color 1 red. Color 4 yellow."
  // (a row of empty counters, as many as the whole) / "Draw 2 red dots and 2 blue dots." (an empty box) / "Color 6 red,
  // 2 yellow, 2 blue." (3 parts; the top tier 4 parts of 10) / "Color 10 cubes yellow. Color 9 cubes blue." (2 rows of 10
  // cubes). params.q color | draw | list | cubes; params.c1, c2, c3: the lesson's colors; params.a, b, c: its numbers (the
  // whole picks the Same tier). The key colors the counters part by part (<g data-part="c0">, "c1" ...).
  var PCOL = { red: RED, blue: BLUE, yellow: '#f2b705', green: '#3f9b3a' };
  var CO_TIERS = {
    two: [{ wlo: 2, whi: 3, k: 2, simple: 1 }, { wlo: 4, whi: 5, k: 2, simple: 1 }, { wlo: 6, whi: 8, k: 2, simple: 1 }, { wlo: 9, whi: 10, k: 2, simple: 1 }],
    list: [{ wlo: 3, whi: 5, k: 3, simple: 1 }, { wlo: 6, whi: 8, k: 3, simple: 1 }, { wlo: 10, whi: 10, k: 3, simple: 1 }, { wlo: 10, whi: 10, k: 4, simple: 1 }],
    cubes: [{ wlo: 11, whi: 13, k: 2, simple: 1 }, { wlo: 14, whi: 16, k: 2, simple: 1 }, { wlo: 17, whi: 19, k: 2, simple: 1 }, { wlo: 20, whi: 20, k: 2, simple: 1 }]
  };
  function coKey(P) { return P.q === 'list' ? 'list' : P.q === 'cubes' ? 'cubes' : 'two'; }
  function coCols(P, k) {
    var c = [P.c1 || 'red', P.c2 || 'blue', P.c3 || 'yellow'];
    var rest = ['red', 'blue', 'yellow', 'green'].filter(function (x) { return c.indexOf(x) < 0; });
    while (c.length < k) c.push(rest.shift());
    return c.slice(0, k);
  }
  function coPic(v, P, key) {
    var w = v.parts.reduce(function (x, y) { return x + y; }, 0), cols = coCols(P, v.parts.length), s = 52, body = '', W, H;
    var at = function (i) { var per = P.q === 'cubes' ? 10 : 5; return [(i % per) * s + s / 2, Math.floor(i / per) * s + s / 2]; };
    if (P.q === 'draw') {
      var c3 = cols5(Math.max(w, 5)); W = c3 * s + 40; H = Math.max(2, Math.ceil(w / c3)) * s + 40;
      body += '<rect x="0" y="0" width="' + W + '" height="' + H + '" rx="16" fill="#fff" stroke="#4a7a2a" stroke-width="2.5" stroke-dasharray="8 6"/>';
      if (key) { var j = 0; v.parts.forEach(function (n, pi) { var b = ''; for (var i = 0; i < n; i++, j++) b += dot(20 + (j % c3) * s + s / 2, 20 + Math.floor(j / c3) * s + s / 2, s * 0.36, PCOL[cols[pi]]); body += '<g data-part="c' + pi + '">' + b + '</g>'; }); }
    } else {
      var per = P.q === 'cubes' ? 10 : 5, idx = 0;
      W = Math.min(w, per) * s; H = Math.ceil(w / per) * s;
      if (!key) {
        for (var i2 = 0; i2 < w; i2++) {
          var q = at(i2);
          body += P.q === 'cubes' ? '<rect data-slot="1" x="' + r1(q[0] - s * 0.42) + '" y="' + r1(q[1] - s * 0.42) + '" width="' + r1(s * 0.84) + '" height="' + r1(s * 0.84) + '" fill="#fff" stroke="' + INK + '" stroke-width="2"/>'
            : '<circle data-slot="1" cx="' + r1(q[0]) + '" cy="' + r1(q[1]) + '" r="' + r1(s * 0.38) + '" fill="#fff" stroke="' + INK + '" stroke-width="2"/>';
        }
      } else {
        v.parts.forEach(function (n, pi) {
          var b = '';
          for (var i = 0; i < n; i++, idx++) {
            var q = at(idx);
            b += P.q === 'cubes' ? '<rect data-cube="1" x="' + r1(q[0] - s * 0.42) + '" y="' + r1(q[1] - s * 0.42) + '" width="' + r1(s * 0.84) + '" height="' + r1(s * 0.84) + '" fill="' + PCOL[cols[pi]] + '" stroke="' + INK + '" stroke-width="2"/>'
              : dot(q[0], q[1], s * 0.38, PCOL[cols[pi]]);
          }
          body += '<g data-part="c' + pi + '">' + b + '</g>';
        });
      }
    }
    return svgWrap(r1(W + 8), r1(H + 8), '<g transform="translate(4,4)">' + body + '</g>', key ? 'colored parts' : 'color the parts');
  }
  Regen.register('pk_colors', {
    label: 'Color the parts (a set number in each color)', grades: ['PK', 'K'], defaults: {},
    tiers: function (P) { return CO_TIERS[coKey(P)]; },
    defaultTier: function (P, list) {
      var w = (P.a || 0) + (P.b || 0) + (P.c || 0);
      if (!w) return 1;
      for (var i = 0; i < list.length; i++) if (list[i].wlo <= w && w <= list[i].whi) return i;
      return 1;
    },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 300; tries++) {
        var w = ri(r, t.wlo, t.whi), parts = [];
        if (P.q === 'cubes') parts = [10, w - 10];
        else {
          var left = w;
          for (var i = 0; i < t.k - 1; i++) { var x = ri(r, 1, left - (t.k - 1 - i)); parts.push(x); left -= x; }
          parts.push(left);
        }
        if (parts.some(function (x) { return x < 1; })) continue;
        if (t.k === 2 && P.q !== 'cubes' && parts[0] === parts[1] && w > 4) continue;
        return { parts: parts };
      }
      throw new Error('pk_colors');
    },
    build: function (v, P) {
      var parts = v.parts, cols = coCols(P, parts.length), w = parts.reduce(function (x, y) { return x + y; }, 0), prompt;
      var each = parts.map(function (n, i) { return n + ' ' + cols[i]; });
      var txt = (parts.length === 2 ? each.join(' and ') : each.slice(0, -1).join(', ') + ' and ' + each[each.length - 1]) + ': ' + w + ' in all';
      if (P.q === 'draw') prompt = 'Draw ' + parts.map(function (n, i) { return n + ' ' + cols[i] + ' ' + (n === 1 ? 'dot' : 'dots'); }).join(' and ') + '.';
      else if (P.q === 'list') prompt = 'Color ' + each.slice(0, -1).join(', ') + ', ' + each[each.length - 1] + '.';
      else if (P.q === 'cubes') prompt = parts.map(function (n, i) { return 'Color ' + n + ' ' + (n === 1 ? 'cube' : 'cubes') + ' ' + cols[i] + '.'; }).join(' ');
      else prompt = each.map(function (x) { return 'Color ' + x + '.'; }).join(' ');
      var steps = parts.map(function (n, i) { return { text: (P.q === 'draw' ? 'Draw ' : 'Color ') + n + ' ' + cols[i] + '.', change: n + ' ' + cols[i], say: 'Count ' + n + ' as you ' + (P.q === 'draw' ? 'draw' : 'color') + '.' }; });
      steps.push({ text: 'Count them all.', change: txt, say: each.join(' and ') + ' make ' + w + '.' });
      return { prompt: prompt, frame: '', picture: coPic(v, P, false), ans: [], steps: steps,
        mistake: (P.q === 'draw' ? 'Drawing' : 'Coloring') + ' one too many in a color: count each color again.',
        meta: { check: 'teacher', answerText: txt, checkNote: 'Teacher check: ' + txt + '.', keyPicture: coPic(v, P, true), max: w, n: w } };
    }
  });

  // ======================================================================== pk_split (any 2 parts; regen-80 round 6)
  // Show a number in 2 parts, any split: "Draw 3 dots in the 2 hoops." / "Draw 3 sheep in the 2 fields." (params.q 'hoops',
  // params.obj, params.place 'fields') / "Draw dots on both sides. Show 8." (q 'sides': a card with 2 sides) / "Color the
  // counters red and yellow." / "Color the five frame red and yellow." (q 'counters'; params.hw 'frame5': 5 is a five frame) /
  // "Color 2 parts: one red, one blue. Show 7." (q 'show') / "The whole is 4. Color 2 parts." (q 'whole') / "Show 2 parts of 5.
  // Color some red. Color the rest yellow." (q 'some').
  // Many drawings are right: the answer says "for example" and the key shows one split (both parts 1 or more).
  var SPL_TIERS = [{ wlo: 2, whi: 2, simple: 1 }, { wlo: 3, whi: 3, simple: 1 }, { wlo: 4, whi: 4, simple: 1 }, { wlo: 5, whi: 5, simple: 1 },
    { wlo: 6, whi: 7, simple: 1 }, { wlo: 8, whi: 9, simple: 1 }, { wlo: 10, whi: 10, simple: 1 }];
  function splCols(P) { return [P.c1 || 'red', P.c2 || (P.q === 'show' ? 'blue' : 'yellow')]; }
  function splPic(v, P, key) {
    var w = v.a + v.b, q = P.q || 'counters', s = 52, body = '', W, H, cols = splCols(P);
    if (q === 'hoops' || q === 'sides') {
      var kind = q === 'hoops' ? (kindOf(P.obj) || 'dot') : 'dot', cw = Math.max(3, Math.min(5, Math.ceil(Math.sqrt(w + 1)) + 1)) * s, ch = Math.max(2, Math.ceil(w / 3)) * s;
      var cell = function (x0, n, nm) {
        var b = '', c = Math.max(1, Math.min(3, n));
        for (var i = 0; i < n; i++) b += thing(kind, x0 + (cw - c * s) / 2 + (i % c) * s + s / 2, (ch - Math.ceil(n / c) * s) / 2 + Math.floor(i / c) * s + s / 2, s, BLUE);
        return '<g data-part="' + nm + '">' + b + '</g>';
      };
      for (var h = 0; h < 2; h++) {
        var x0 = h * (cw + (q === 'sides' ? 0 : 30));
        if (q === 'sides') body += '<rect x="' + x0 + '" y="0" width="' + cw + '" height="' + ch + '" fill="#fff" stroke="' + INK + '" stroke-width="3"/>';
        else if (P.place === 'fields') body += '<rect x="' + x0 + '" y="0" width="' + cw + '" height="' + ch + '" rx="10" fill="#cfe8b0" stroke="#4a7a2a" stroke-width="3"/>';
        else body += '<ellipse cx="' + r1(x0 + cw / 2) + '" cy="' + r1(ch / 2) + '" rx="' + r1(cw / 2) + '" ry="' + r1(ch / 2) + '" fill="#fff5f0" stroke="' + RED + '" stroke-width="5"/>';
        if (key) body += cell(x0, h ? v.b : v.a, h ? 'b' : 'a');
      }
      W = 2 * cw + (q === 'sides' ? 0 : 30); H = ch;
    } else {
      var five = P.hw === 'frame5' && w === 5;
      if (five) body += '<g>' + frame(0, 0, 0, s, 5, RED) + '</g>';
      var per = 5, slot = '', pa = '', pb = '';
      for (var i = 0; i < w; i++) {
        var cx = (i % per) * s + s / 2, cy = Math.floor(i / per) * s + s / 2;
        if (!key) { if (!five) slot += '<circle data-slot="1" cx="' + r1(cx) + '" cy="' + r1(cy) + '" r="' + r1(s * 0.38) + '" fill="#fff" stroke="' + INK + '" stroke-width="2"/>'; else slot += '<circle data-slot="1" cx="' + r1(cx) + '" cy="' + r1(cy) + '" r="' + r1(s * 0.36) + '" fill="#fff" stroke="' + INK + '" stroke-width="1.5"/>'; }
        else if (i < v.a) pa += dot(cx, cy, s * 0.36, PCOL[cols[0]]); else pb += dot(cx, cy, s * 0.36, PCOL[cols[1]]);
      }
      body += key ? '<g data-part="a">' + pa + '</g><g data-part="b">' + pb + '</g>' : slot;
      W = Math.min(w, per) * s; H = Math.ceil(w / per) * s;
    }
    return svgWrap(r1(W + 8), r1(H + 8), '<g transform="translate(4,4)">' + body + '</g>', key ? 'two parts' : 'show two parts');
  }
  Regen.register('pk_split', {
    label: 'Show a number in 2 parts (any split)', grades: ['PK'], defaults: {},
    tiers: function () { return SPL_TIERS; },
    defaultTier: function (P, list) { return tierOfD(list, P.d, 'w', 2); },
    pick: function (r, t) { var w = ri(r, t.wlo, t.whi), a = ri(r, 1, w - 1); return { a: a, b: w - a }; },
    build: function (v, P) {
      var w = v.a + v.b, q = P.q || 'counters', cols = splCols(P), prompt, txt, place = P.place || 'hoops';
      var objN = function (n) { return q === 'hoops' ? (P.obj && kindOf(P.obj) ? noun(kindOf(P.obj), n) : n === 1 ? 'dot' : 'dots') : n === 1 ? 'dot' : 'dots'; };
      if (q === 'hoops') { prompt = 'Draw ' + w + ' ' + objN(w) + ' in the 2 ' + place + '.'; txt = w + ' ' + objN(w) + ' in all, for example ' + v.a + ' in one ' + place.replace(/s$/, '') + ' and ' + v.b + ' in the other'; }
      else if (q === 'sides') { prompt = 'Draw dots on both sides. Show ' + w + '.'; txt = 'any 2 parts that make ' + w + ', for example ' + v.a + ' and ' + v.b; }
      else {
        if (q === 'show') prompt = 'Color 2 parts: one ' + cols[0] + ', one ' + cols[1] + '. Show ' + w + '.';
        else if (q === 'whole') prompt = 'The whole is ' + w + '. Color 2 parts.';
        else if (q === 'some') prompt = 'Show 2 parts of ' + w + '. Color some ' + cols[0] + '. Color the rest ' + cols[1] + '.';
        else prompt = P.hw === 'frame5' && w === 5 ? 'Color the five frame ' + cols[0] + ' and ' + cols[1] + '.' : 'Color the counters ' + cols[0] + ' and ' + cols[1] + '.';
        txt = 'any 2 parts that make ' + w + ', for example ' + (q === 'whole' ? v.a + ' and ' + v.b : v.a + ' ' + cols[0] + ' and ' + v.b + ' ' + cols[1]);
      }
      var steps = [{ text: 'Find the whole: ' + w + '.', change: String(w), say: 'We need ' + w + ' in all.' },
        { text: 'Make 2 parts.', change: v.a + ' and ' + v.b, say: 'For example ' + v.a + ' and ' + v.b + '.' },
        { text: 'Check: the parts make ' + w + '.', change: txt, say: v.a + ' and ' + v.b + ' make ' + w + '.' }];
      return { prompt: prompt, frame: '', picture: splPic(v, P, false), ans: [], steps: steps,
        mistake: 'The 2 parts do not make ' + w + ' in all: count all of them again.',
        meta: { check: 'teacher', answerText: txt, checkNote: 'Teacher check: ' + txt + '. Other splits of ' + w + ' are right too.', keyPicture: splPic(v, P, true), max: w, n: w } };
    }
  });


  // ======================================================================== pk_towers (draw towers to compare; regen-80 round 6)
  // "Draw towers to show 1 is less than 3." / "Draw towers to show 4 is greater than 3." / "Draw a picture to show 2 is equal
  // to 2." (params.rel lt | gt | eq). The picture: 2 empty places with the numbers under them; the key draws the 2 towers.
  // params.d: the lesson's bigger number.
  var TW_TIERS = { ne: [{ dlo: 2, dhi: 3, simple: 1 }, { dlo: 4, dhi: 5, simple: 1 }, { dlo: 6, dhi: 7, simple: 1 }, { dlo: 8, dhi: 10, simple: 1 }],
    eq: [{ dlo: 1, dhi: 2, simple: 1 }, { dlo: 3, dhi: 5, simple: 1 }, { dlo: 6, dhi: 7, simple: 1 }, { dlo: 8, dhi: 10, simple: 1 }] };
  function twPic(a, b, key) {
    var s = 34, gap = 120, base = 10 * s + 10, W = 2 * s + gap + 80, body = '';
    [a, b].forEach(function (n, i) {
      var x = 40 + i * (s + gap);
      body += '<line x1="' + (x - 20) + '" y1="' + base + '" x2="' + (x + s + 20) + '" y2="' + base + '" stroke="#555" stroke-width="3"/>';
      body += '<text x="' + r1(x + s / 2) + '" y="' + (base + 34) + '" text-anchor="middle" font-size="28" font-weight="700" font-family="Andika, sans-serif" fill="#1F4E8C">' + n + '</text>';
      body += '<g data-part="' + (i ? 'b' : 'a') + '">' + (key ? tower(n, x, base, s).replace(/#3f9b3a/g, BLUE).replace(/#1d5c1a/g, '#173a6b') : '') + '</g>';
    });
    return svgWrap(W, base + 46, body, key ? 'towers drawn' : 'draw towers');
  }
  Regen.register('pk_towers', {
    label: 'Draw towers to compare 2 numbers', grades: ['K'], defaults: {},
    tiers: function (P) { return TW_TIERS[P.rel === 'eq' ? 'eq' : 'ne']; },
    defaultTier: function (P, list) { return tierOfD(list, P.d, 'd', 1); },
    pick: function (r, t, P) {
      var hi = ri(r, t.dlo, t.dhi);
      if (P.rel === 'eq') return { a: hi, b: hi };
      var lo = ri(r, 1, hi - 1);
      return P.rel === 'gt' ? { a: hi, b: lo } : { a: lo, b: hi };
    },
    build: function (v, P) {
      var a = v.a, b = v.b, rel = P.rel === 'eq' ? 'is equal to' : P.rel === 'gt' ? 'is greater than' : 'is less than', sign = P.rel === 'eq' ? '=' : P.rel === 'gt' ? '>' : '<';
      var cubes = function (n) { return n + (n === 1 ? ' cube' : ' cubes'); };
      var txt = 'a tower of ' + cubes(a) + ' and a tower of ' + cubes(b) + ': ' + a + ' ' + sign + ' ' + b;
      var prompt = (P.rel === 'eq' ? 'Draw a picture to show ' : 'Draw towers to show ') + a + ' ' + rel + ' ' + b + '.';
      var steps = [{ text: 'Draw a tower of ' + cubes(a) + '.', change: cubes(a), say: 'Count as you draw.' }, { text: 'Draw a tower of ' + cubes(b) + '.', change: cubes(b), say: 'Count as you draw.' },
        { text: 'Compare the towers.', change: txt, say: a + ' ' + rel + ' ' + b + '.' }];
      return { prompt: prompt, frame: a + ' ' + b, picture: twPic(a, b, false), ans: [], steps: steps, mistake: a === b ? 'Drawing one tower taller: the numbers are the same, so the towers are the same height.' : 'Drawing the towers the same height: count the cubes in each tower.',
        meta: { check: 'teacher', answerText: txt, checkNote: 'Teacher check: ' + txt + '.', keyPicture: twPic(a, b, true), max: Math.max(a, b) } };
    }
  });

  if (typeof module !== 'undefined' && module.exports) module.exports = {};
})(typeof window !== 'undefined' ? window : this);
