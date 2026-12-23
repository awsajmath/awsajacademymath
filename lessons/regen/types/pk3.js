/* Regenerate engine, CPV problem family: DRAW ARROWS ON A NUMBER LINE and more K to G2 forms (lessons/regen/types/pk3.js),
 * regen-80 round 4 (18 Dec). The biggest "not yet" family left in the Counting and place value strand:
 *
 *   nl_draw    Draw an arrow to estimate 17. / Draw arrows to show 40 and 70. / Draw an arrow to 480. / Draw an arrow at
 *              550,000. / Estimate where 506, 545 and 599 belong. Draw arrows. (1 to 3 numbers, some in words at G1)
 *              The engine draws the EMPTY line (the lesson's kind: ends and a halfway mark, tens marks, ones marks, 100s
 *              ...); the teacher checks the arrows against meta.keyPicture (red arrows). A lesson frame keeps its boxes:
 *              59 is between [] and []. / Halfway is []. / Each interval is worth [].                       K to G5
 *
 * The lesson's own line is params.lv (a line kind in LINES); Easier and Harder are the line kinds before and after it
 * (the estimate words keep to estimate lines, "show" keeps to lines with a mark for each number).
 * The solvers (pk3_solve.js) read the labels and marks of the line and the arrows of the key picture.
 */
(function (root) {
  'use strict';
  var Regen = (typeof module !== 'undefined' && module.exports) ? require('../regen.js') : root.Regen;
  var K = Regen.kit, ri = K.ri, pick = K.pick, shuffle = K.shuffle, svgWrap = K.svgWrap, fmt = K.fmt;
  var KEYC = '#d62828', INK = '#222', F = ' font-family="Andika,sans-serif"';
  function r2(x) { return Math.round(x * 100) / 100; }
  function list(a) { return a.length === 1 ? a[0] : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1]; }
  function ord(n) { var s = n % 100 >= 11 && n % 100 <= 13 ? 'th' : ['th', 'st', 'nd', 'rd'][n % 10] || 'th'; return n + s; }

  // ======================================================================== nl_draw
  // LINES: span (hi - lo), t (a mark every t), lab (a label every lab; 0: the two ends only), lo (the start: a number or
  // a list to pick from; 'odd': a 2-digit start that is not a multiple of 10), on (1: the numbers sit on marks; 0: the
  // numbers are estimated between labels). Ordered from the easiest line to the hardest.
  var LINES = [
    { id: 'e10', lo: 0, span: 10, t: 5, lab: 0, on: 0 },
    { id: 'e20', lo: 10, span: 10, t: 5, lab: 0, on: 0 },
    { id: 'm1sk', lo: [1, 2, 3, 4, 5, 6, 7, 8, 9], span: 10, t: 1, lab: 0, on: 1 },
    { id: 'e50', lo: [20, 30, 40], span: 10, t: 5, lab: 0, on: 0 },
    { id: 'm100', lo: 0, span: 100, t: 10, lab: 0, on: 1 },
    { id: 'm1s', lo: 'odd', span: 10, t: 1, lab: 0, on: 1 },
    { id: 'e100', lo: 0, span: 100, t: 10, lab: 10, on: 0 },
    { id: 'e100b', lo: 0, span: 100, t: 10, lab: 20, on: 0 },
    { id: 'm5', lo: 0, span: 50, t: 5, lab: 25, on: 1 },
    { id: 'm1000', lo: 0, span: 1000, t: 100, lab: 0, on: 1 },
    { id: 'm400', lo: [100, 200, 300, 400, 500, 600, 700, 800], span: 100, t: 10, lab: 0, on: 1 },
    { id: 'e1000', lo: 0, span: 1000, t: 100, lab: 500, on: 0 },
    { id: 'e1000h', lo: [100, 200, 300, 400, 500, 600, 700, 800], span: 100, t: 25, lab: 50, on: 0 },
    { id: 'e1m', lo: 0, span: 1000000, t: 100000, lab: 0, on: 0 },
    { id: 'e10m', lo: 0, span: 10000000, t: 1000000, lab: 0, on: 0 },
    { id: 'e10mh', lo: [1, 2, 3, 4, 5, 6, 7, 8].map(function (x) { return x * 1000000; }), span: 1000000, t: 100000, lab: 0, on: 0 }
  ];
  var CAP = { K: 100, G1: 100, G2: 1000, G3: 1000, G4: 1000000, G5: 10000000 };
  var EST = { est: 1, where: 1, go: 1, estwhere: 1, showgo: 1 }, SHOW = { show: 1, showwhere: 1 };
  var OKT = {};
  function drawTiers(P) {
    var key = JSON.stringify([P.grade, P.ask, P.k, P.words, P.frame]);
    if (!OKT[key]) {
      OKT[key] = LINES.filter(function (L) {
        if ((L.lo === 'odd' ? 89 : Array.isArray(L.lo) ? L.lo[L.lo.length - 1] : L.lo) + L.span > CAP[P.grade]) return false;
        if (EST[P.ask] && L.on) return false;
        if (SHOW[P.ask] && !L.on) return false;
        for (var s = 1; s <= 8; s++) { try { drawPick(K.mulberry(s * 7919), L, P); return true; } catch (e) { /* next */ } }
        return false;
      });
    }
    return OKT[key];
  }
  function labelled(L, lo, v) { return v === lo || v === lo + L.span || (L.lab && (v - lo) % L.lab === 0); }
  function drawPick(r, L, P) {
    var k = P.k || 1, lo, hi, cand, u = L.on ? L.t : L.span <= 100 ? 1 : L.t === 25 ? 1 : L.t / 2;
    if (P.words && L.span + (Array.isArray(L.lo) ? L.lo[L.lo.length - 1] : L.lo === 'odd' ? 89 : L.lo) > 100) throw new Error('nl_draw: number words to 100');
    if (P.frame === 'between' && (L.span > 100 || L.lab === 10 || L.lab === 20)) throw new Error('nl_draw: between two tens that are not labelled');
    if (P.frame === 'halfway' && (L.lab || L.span !== 10)) throw new Error('nl_draw: halfway is labelled');
    if ((P.frame === 'worth' || P.frame === 'mark') && (!L.on || L.t === 1 || (L.lab && L.t % L.lab === 0))) throw new Error('nl_draw: the mark value is on the line');
    for (var lt = 0; lt < 30; lt++) {
      lo = L.lo === 'odd' ? pick(r, [11, 12, 13, 14, 15, 16, 17, 18, 19].map(function (x) { return x + 10 * ri(r, 1, 7); }).filter(function (x) { return x % 10; })) : Array.isArray(L.lo) ? pick(r, L.lo) : L.lo;
      hi = lo + L.span; cand = [];
      // the numbers to place: on a mark (on lines) or between labels (estimate lines: whole numbers, or halfway steps on big lines)
      for (var v = lo + u; v < hi; v += u) {
        if (labelled(L, lo, v)) continue;
        if (!L.on && L.t === 5 && v === lo + 5) continue;          // the halfway mark is the answer to "Halfway is []"
        if (!L.on && L.span === 100 && L.t === 10 && v % 10 === 0) continue;
        if (!L.on && L.t === 25 && v % 25 === 0) continue;
        if (P.frame === 'between' && !(v % 10 && v >= 10)) continue;
        if ((P.frame === 'worth' || P.frame === 'mark') && v === L.t) continue;
        cand.push(v);
      }
      if (cand.length >= k + (k > 1 ? 1 : 0)) break;
    }
    if (cand.length < k + (k > 1 ? 1 : 0)) throw new Error('nl_draw: too few numbers');
    var vals;
    for (var tries = 0; tries < 60; tries++) {
      vals = shuffle(r, cand).slice(0, k).sort(function (a, b) { return a - b; });
      // arrows apart from each other (a quarter of a mark at least), not all in one gap
      if (vals.every(function (x, i) { return i === 0 || x - vals[i - 1] >= Math.max(u, L.t / 2); })) break;
    }
    return { id: L.id, lo: lo, vals: vals };
  }
  function numText(v, P, i, k) {
    var w = P.words === 'all' || (P.words === 'last' && i === k - 1) || (P.words === 'mid' && i === 1 && k === 3);
    return w ? K.words(v) : fmt(v);
  }
  function linePic(L, lo, vals, key) {
    var hi = lo + L.span, FS = L.span >= 1000000 ? 22 : 28, W = 620;
    var labs = [];
    for (var v = lo; v <= hi; v += L.t) if (labelled(L, lo, v)) labs.push(v);
    var room = Math.max(40, Math.max.apply(null, labs.map(function (x) { return fmt(x).length; })) * FS * 0.3 + 8);
    var xL = room, xR = W - room, y = 92, X = function (v) { return r2(xL + (v - lo) / L.span * (xR - xL)); };
    var body = '<line x1="' + r2(xL - 16) + '" y1="' + y + '" x2="' + r2(xR + 16) + '" y2="' + y + '" stroke="' + INK + '" stroke-width="3"/>';
    for (v = lo; v <= hi; v += L.t) {
      var big = labelled(L, lo, v), h = big ? 15 : 10;
      body += '<line data-tick="1" x1="' + X(v) + '" y1="' + (y - h) + '" x2="' + X(v) + '" y2="' + (y + h) + '" stroke="' + INK + '" stroke-width="' + (big ? 3 : 2) + '"/>';
      if (big) body += '<text data-lab="1" x="' + X(v) + '" y="' + (y + 46) + '" text-anchor="middle" font-size="' + FS + '" font-weight="700"' + F + '>' + fmt(v) + '</text>';
    }
    if (key) vals.forEach(function (v) {
      var ax = X(v);
      body += '<g data-arrow="1"><line x1="' + ax + '" y1="' + 30 + '" x2="' + ax + '" y2="' + (y - 28) + '" stroke="' + KEYC + '" stroke-width="5"/>' +
        '<polygon points="' + r2(ax - 11) + ',' + (y - 28) + ' ' + r2(ax + 11) + ',' + (y - 28) + ' ' + ax + ',' + (y - 13) + '" fill="' + KEYC + '"/></g>' +
        '<text data-al="1" x="' + ax + '" y="24" text-anchor="middle" font-size="20" font-weight="700" fill="' + KEYC + '"' + F + '>' + fmt(v) + '</text>';
    });
    return svgWrap(W, y + 58, body, 'number line from ' + fmt(lo) + ' to ' + fmt(hi));
  }
  function place(L, lo, v) {
    if ((v - lo) % L.t === 0) return fmt(v) + ': the ' + ord((v - lo) / L.t) + ' mark after ' + fmt(lo);
    var a = lo + Math.floor((v - lo) / L.t) * L.t, b = a + L.t;
    if (2 * v === a + b) return fmt(v) + ': halfway between ' + fmt(a) + ' and ' + fmt(b);
    return fmt(v) + ': between ' + fmt(a) + ' and ' + fmt(b) + ', closer to ' + fmt(2 * v < a + b ? a : b);
  }
  Regen.register('nl_draw', {
    label: 'Draw arrows on a number line', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'], defaults: {},
    tiers: function (P) { return drawTiers(P); },
    namedTier: function (P, list) { return list.map(function (t) { return t.id; }).indexOf(P.lv); },
    defaultTier: function (P, list) {
      for (var i = 0; i < list.length; i++) if (list[i].id === P.lv) return i;
      return Math.floor(list.length / 2);
    },
    pick: function (r, t, P) { return drawPick(r, t, P); },
    build: function (v, P) { return drawBuild(v, P); }
  });
  function drawBuild(v, P) {
    var L = LINES.filter(function (x) { return x.id === v.id; })[0], lo = v.lo, hi = lo + L.span, vals = v.vals, k = vals.length;
    var names = vals.map(function (x, i) { return numText(x, P, i, k); }), ask = P.ask || 'est', one = k === 1, prompt;
    if (ask === 'est') prompt = one ? 'Draw an arrow to estimate ' + names[0] + '.' : 'Draw arrows to estimate ' + list(names) + '.';
    else if (ask === 'show') prompt = one ? 'Draw an arrow to show ' + names[0] + '.' : 'Draw arrows to show ' + list(names) + '.';
    else if (ask === 'showwhere') prompt = one ? 'Draw an arrow to show where ' + names[0] + ' belongs.' : 'Draw arrows to show where ' + list(names) + ' belong.';
    else if (ask === 'showgo') prompt = 'Draw arrows to show where ' + list(names) + ' go.';
    else if (ask === 'to') prompt = one ? 'Draw an arrow to ' + names[0] + '.' : 'Draw an arrow to ' + names.slice(0, -1).join(', to ') + ' and to ' + names[k - 1] + '.';
    else if (ask === 'at') prompt = one ? 'Draw an arrow at ' + names[0] + '.' : 'Draw arrows at ' + list(names) + '.';
    else if (ask === 'where') prompt = one ? 'Estimate where ' + names[0] + ' belongs. Draw an arrow.' : 'Estimate where ' + list(names) + ' belong. Draw arrows.';
    else if (ask === 'go') prompt = 'Estimate where ' + list(names) + ' go. Draw arrows.';
    else prompt = 'Draw an arrow to estimate where ' + names[0] + ' belongs.';
    var spots = vals.map(function (x) { return place(L, lo, x); }), txt = spots.join(' · ');
    var steps = [{ text: 'Read the line: ' + fmt(lo) + ' to ' + fmt(hi) + '.', change: 'each mark is ' + fmt(L.t), say: 'Each mark is worth ' + fmt(L.t) + '.' }];
    if (!L.on && L.t === 5) steps.push({ text: 'Halfway is ' + fmt(lo + 5) + '.', change: 'halfway ' + fmt(lo + 5), say: 'The middle mark is ' + fmt(lo + 5) + '.' });
    spots.slice(0, 3).forEach(function (s, i) { steps.push({ text: s + '.', change: 'arrow at ' + fmt(vals[i]), say: 'Draw an arrow at ' + fmt(vals[i]) + '.' }); });
    var out = { prompt: prompt, frame: '', picture: linePic(L, lo, vals, false), steps: steps,
      mistake: lo ? 'Starting from 0: this line starts at ' + fmt(lo) + '.' : 'Counting the labels, not the marks.',
      meta: { keyPicture: linePic(L, lo, vals, true), max: hi } };
    if (P.frame) {
      var f = vals[0], a0 = Math.floor(f / 10) * 10;
      if (P.frame === 'between') { out.frame = names[0].replace(/^./, function (c) { return c.toUpperCase(); }) + ' is between [] and [].'; out.ans = [fmt(a0), fmt(a0 + 10)]; }
      else if (P.frame === 'halfway') { out.frame = 'Halfway is [].'; out.ans = [fmt(lo + 5)]; }
      else { out.frame = P.frame === 'mark' ? 'Each mark is worth [].' : 'Each interval is worth [].'; out.ans = [fmt(L.t)]; }
      steps.push({ text: 'Write the numbers in the boxes.', change: out.ans.join(' and '), say: 'Read the line again to check.' });
      return out;
    }
    out.ans = [];
    steps.push({ text: 'Check each arrow.', change: txt, say: 'Each arrow points at its number.' });
    out.meta.check = 'teacher'; out.meta.answerText = txt; out.meta.checkNote = 'Teacher check: ' + txt + '.';
    return out;
  }

  // ======================================================================== pk_circlen (count out from a bigger group)
  // params.q: 'last' (Circle 4 balls. | The last number I said was ___.: a drawing, the teacher checks the circled group)
  // or 'not' (Circle 3 apples. How many apples are not circled? | [] are not circled.); params.obj the lesson's things;
  // params.d the number to circle. The picture: a row (or 2 rows) of the things, more than the number to circle.
  var CN_TIERS = [{ dlo: 1, dhi: 2, xlo: 2, xhi: 3 }, { dlo: 3, dhi: 4, xlo: 2, xhi: 5 }, { dlo: 5, dhi: 6, xlo: 2, xhi: 4 }, { dlo: 7, dhi: 9, xlo: 3, xhi: 6 }];
  var CN_KINDS = ['ball', 'apple', 'car', 'frog', 'duck', 'star', 'fish', 'shell'];
  function cnPic(m, n, kind, key) {
    var s = 56, per = m > 8 ? Math.ceil(m / 2) : m, body = '';
    for (var i = 0; i < m; i++) {
      var cx = s / 2 + 6 + (i % per) * s, cy = s / 2 + 6 + Math.floor(i / per) * s;
      body += Regen.drawObj(kind, cx, cy, s * 0.82);
      if (key && i < n) body += '<circle data-key="1" cx="' + cx + '" cy="' + cy + '" r="' + (s * 0.46) + '" fill="none" stroke="' + KEYC + '" stroke-width="4"/>';
    }
    return svgWrap(per * s + 12, Math.ceil(m / per) * s + 12, body, Regen.objNoun(kind, 2));
  }
  Regen.register('pk_circlen', {
    label: 'Count out a number from a group', grades: ['K'], defaults: {},
    tiers: function () { return CN_TIERS; },
    ownTier: true,
    defaultTier: function (P, list) {
      for (var i = 0; i < list.length; i++) if (P.d != null && list[i].dlo <= P.d && P.d <= list[i].dhi) return i;
      return 1;
    },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 50; tries++) {
        var n = ri(r, t.dlo, t.dhi), m = n + ri(r, t.xlo, t.xhi);
        if (P.q === 'not' && m - n === n) continue;   // the answer is not the number in the words
        var obj = String(P.obj || '').toLowerCase(), kind = CN_KINDS.filter(function (k) { return Regen.objNoun(k, 2) === obj || k === obj; })[0] || pick(r, CN_KINDS);
        return { n: n, m: m, kind: kind };
      }
      throw new Error('pk_circlen');
    },
    build: function (v, P) {
      var n = v.n, m = v.m, many = Regen.objNoun(v.kind, 2), nn = Regen.objNoun(v.kind, n), steps;
      if (P.q === 'not') {
        steps = [{ text: 'Count ' + n + ' ' + nn + '. Circle them.', change: n + ' circled', say: 'Stop at ' + n + '.' },
          { text: 'Count the ' + many + ' not circled.', change: String(m - n), say: (m - n) + (m - n === 1 ? ' is' : ' are') + ' not circled.' },
          { text: 'Check: ' + n + ' and ' + (m - n) + ' make ' + m + '.', change: String(m - n), say: 'There are ' + m + ' in all.' }];
        return { prompt: 'Circle ' + n + ' ' + nn + '. How many ' + many + ' are not circled?', frame: '[] are not circled.', picture: cnPic(m, n, v.kind, false), ans: [String(m - n)], steps: steps,
          mistake: m + ' = counted them all, not only the ones not circled.', meta: { keyPicture: cnPic(m, n, v.kind, true), max: m } };
      }
      var txt = n + ' ' + nn + ' circled; the last number said is ' + n;
      steps = [{ text: 'Touch and count: 1, 2, 3 ...', change: 'count', say: 'Say one number for each ' + Regen.objNoun(v.kind, 1) + '.' },
        { text: 'Stop at ' + n + '. Circle them.', change: n + ' circled', say: 'The last number I said was ' + n + '.' },
        { text: 'Check the group.', change: txt, say: 'There ' + (n === 1 ? 'is ' : 'are ') + n + ' in the circle.' }];
      return { prompt: 'Circle ' + n + ' ' + nn + '.', frame: 'The last number I said was ___.', picture: cnPic(m, n, v.kind, false), ans: [], steps: steps,
        mistake: 'Circling all of them: count and stop at ' + n + '.', meta: { keyPicture: cnPic(m, n, v.kind, true), check: 'teacher', answerText: txt, checkNote: 'Teacher check: ' + txt + '.', max: m } };
    }
  });

  // ======================================================================== pk_wordpair (a numeral for each word)
  // Write the numeral for each word. | seven = [], zero = [] (2 words; 0 to 5, 0 to 10, 11 to 20)
  var WP_TIERS = [{ lo: 0, hi: 5 }, { lo: 0, hi: 10 }, { lo: 11, hi: 20 }];
  Regen.register('pk_wordpair', {
    label: 'Write the numeral for each word', grades: ['K'], defaults: {},
    tiers: function () { return WP_TIERS; },
    defaultTier: function () { return 1; },
    pick: function (r, t) {
      var a = ri(r, t.lo, t.hi), b;
      do { b = ri(r, t.lo, t.hi); } while (b === a);
      if (t.lo === 0 && t.hi === 10 && a <= 5 && b <= 5) b = ri(r, 6, 10);   // one of 6 to 10 on the middle tier
      return { a: a, b: b };
    },
    build: function (v) {
      var wa = K.words(v.a), wb = K.words(v.b);
      return { prompt: 'Write the numeral for each word.', frame: wa + ' = [], ' + wb + ' = [].', picture: '', ans: [String(v.a), String(v.b)], join: ', ',
        steps: [{ text: 'Read the first word: ' + wa + '.', change: wa + ' = ' + v.a, say: wa + ' is ' + v.a + '.' }, { text: 'Read the next word: ' + wb + '.', change: v.a + ', ' + v.b, say: wb + ' is ' + v.b + '.' }],
        mistake: 'Mixing up words that look alike (six and seven, four and five).', meta: { max: Math.max(v.a, v.b) } };
    }
  });

  // ======================================================================== ml_missing (1 more than [] is 5)
  // params.delta 1, 10 or 100; params.dir more | less | both (2 sentences: 1 more than [] is 24. 1 less than [] is 27.);
  // params.q: the lesson's words: 'box' (params.lead: Use the track. Write the missing number in the box. ...), 'what'
  // (10 more than what number is 297? | 10 more than [] is 297.), 'say' (Noor says: "1 more than my number is 14." What is
  // Noor's number? | Noor's number is []). params.d: the number given.
  var MM_TIERS = { 1: [{ lo: 2, hi: 5 }, { lo: 6, hi: 10 }, { lo: 11, hi: 19 }, { lo: 21, hi: 99 }, { lo: 101, hi: 999 }],
    10: [{ lo: 20, hi: 99 }, { lo: 110, hi: 999, cross: 0 }, { lo: 110, hi: 999, cross: 1 }, { lo: 1010, hi: 9999, cross: 1 }],
    100: [{ lo: 200, hi: 999 }, { lo: 1100, hi: 9999, cross: 0 }, { lo: 1100, hi: 9999, cross: 1 }] };
  var MM_MAX = { K: 100, G1: 120, G2: 1000, G3: 1000, G4: 1000000, G5: 10000000 };
  Regen.register('ml_missing', {
    label: 'The missing number: 1 more than [] is 5', grades: ['K', 'G1', 'G2'], defaults: {},
    tiers: function (P) { var mx = MM_MAX[P.grade] || 1000; return (MM_TIERS[P.delta || 1] || MM_TIERS[1]).filter(function (t) { return t.lo <= mx; }); },
    defaultTier: function (P, list) {
      for (var i = 0; i < list.length; i++) if (P.d != null && list[i].lo <= P.d && P.d <= list[i].hi) return i;
      return 1;
    },
    pick: function (r, t, P) {
      var dl = P.delta || 1, mx = MM_MAX[P.grade] || 1000;
      for (var tries = 0; tries < 200; tries++) {
        var g = ri(r, t.lo, Math.min(t.hi, mx)), g2 = ri(r, t.lo, Math.min(t.hi, mx));
        var crosses = function (x, more) { var s = more ? x - dl : x + dl; return Math.floor(s / (10 * dl)) !== Math.floor(x / (10 * dl)); };
        if (t.cross != null && crosses(g, P.dir !== 'less') !== !!t.cross) continue;
        if (P.dir === 'both' && (g2 === g || g2 + dl > mx)) continue;
        if (P.dir === 'less' && g + dl > mx) continue;
        if (P.dir !== 'less' && g - dl < 0) continue;
        return { g: g, g2: g2 };
      }
      throw new Error('ml_missing');
    },
    build: function (v, P) {
      var dl = P.delta || 1, dir = P.dir || 'more', q = P.q || 'box', d = fmt(dl);
      var start = function (g, more) { return more ? g - dl : g + dl; };
      if (dir === 'both') {
        var a1 = start(v.g, true), a2 = start(v.g2, false);
        return { prompt: 'Fill in the missing numbers.', frame: d + ' more than [] is ' + fmt(v.g) + '. ' + d + ' less than [] is ' + fmt(v.g2) + '.', picture: '', ans: [fmt(a1), fmt(a2)], join: ', ',
          steps: [{ text: d + ' more than what is ' + fmt(v.g) + '? Count back ' + d + '.', change: fmt(a1), say: d + ' more than ' + fmt(a1) + ' is ' + fmt(v.g) + '.' },
            { text: d + ' less than what is ' + fmt(v.g2) + '? Count on ' + d + '.', change: fmt(a1) + ', ' + fmt(a2), say: d + ' less than ' + fmt(a2) + ' is ' + fmt(v.g2) + '.' }],
          mistake: fmt(v.g + dl) + ' = counted on, not back.', meta: { g: v.g, max: Math.max(v.g, a2) } };
      }
      var more = dir !== 'less', a = start(v.g, more), word = more ? 'more' : 'less', prompt, frame;
      if (q === 'say') {
        var nm = K.storyName(K.mulberry(v.g * 31 + 7));
        prompt = nm + ' says: “' + d + ' ' + word + ' than my number is ' + fmt(v.g) + '.” What is ' + nm + '\u2019s number?'; frame = nm + '\u2019s number is [].';
      } else if (q === 'what') { prompt = d + ' ' + word + ' than what number is ' + fmt(v.g) + '?'; frame = d + ' ' + word + ' than [] is ' + fmt(v.g) + '.'; }
      else { prompt = 'Write the missing number.'; frame = d + ' ' + word + ' than [] is ' + fmt(v.g) + '.'; }
      var steps = [{ text: 'The missing number is ' + d + ' ' + (more ? 'less' : 'more') + ' than ' + fmt(v.g) + '.', change: more ? 'count back ' + d : 'count on ' + d, say: 'Go the other way.' },
        { text: (more ? 'Count back ' : 'Count on ') + d + ' from ' + fmt(v.g) + '.', change: fmt(a), say: d + ' ' + word + ' than ' + fmt(a) + ' is ' + fmt(v.g) + '.' }];
      return { prompt: prompt, frame: frame, picture: '', ans: [fmt(a)], steps: steps, mistake: fmt(more ? v.g + dl : v.g - dl) + ' = went the wrong way.', meta: { g: v.g, max: Math.max(v.g, a) } };
    }
  });

  // ======================================================================== ml_plus (add or take away 10, 100, 1,000 ...)
  // Find 2,950 + 100. | 2,950 + 100 = [] (params.q 'find'), Complete. | 4,382 + 1,000 = [] 4,382 + 10 = [] ('two'), Add 30 to
  // 36,847. Then add 300 to 36,847. ('then'). params.m: 1 (100, 1,000 ...) or 3 (300, 30 ...: a digit times a power of 10).
  // Tiers by the number of digits; the harder half of a tier changes the next place too (9 hundreds + 1 hundred).
  var PL_TIERS = [{ D: 3, cross: 0 }, { D: 3, cross: 1 }, { D: 4, cross: 0 }, { D: 4, cross: 1 }, { D: 5, cross: 0 }, { D: 5, cross: 1 }, { D: 6, cross: 1 }];
  Regen.register('ml_plus', {
    label: 'Add 10, 100 or 1,000', grades: ['G4'], defaults: {},
    tiers: function () { return PL_TIERS; },
    defaultTier: function (P, list) {
      var D = P.d != null ? String(P.d).length : 4;
      for (var i = 0; i < list.length; i++) if (list[i].D === D && list[i].cross === (P.cross ? 1 : 0)) return i;
      return 2;
    },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 300; tries++) {
        var n = ri(r, Math.pow(10, t.D - 1), Math.pow(10, t.D) - 1), ks = [];
        for (var k = 1; k <= t.D - 1; k++) ks.push(k);
        k = pick(r, ks);
        var mult = P.m === 3 ? ri(r, 2, 4) : 1, dlt = mult * Math.pow(10, k), m = n + dlt;
        var cr = K.digitAt(n, k) + mult >= 10;
        if (cr !== !!t.cross || String(m).length !== t.D) continue;
        var k2 = pick(r, ks.filter(function (x) { return x !== k; }).concat(t.D > 2 ? [] : [k]));
        var dlt2 = (P.m === 3 ? ri(r, 2, 4) : 1) * Math.pow(10, k2);
        if (P.q !== 'find' && (dlt2 === dlt || String(n + dlt2).length !== t.D)) continue;
        return { n: n, d: dlt, d2: dlt2 };
      }
      throw new Error('ml_plus');
    },
    build: function (v, P) {
      var n = v.n, q = P.q || 'find', s1 = fmt(n) + ' + ' + fmt(v.d), a1 = fmt(n + v.d), a2 = fmt(n + v.d2), prompt, frame, ans;
      if (q === 'two') { prompt = 'Complete.'; frame = s1 + ' = [] ' + fmt(n) + ' + ' + fmt(v.d2) + ' = []'; ans = [a1, a2]; }
      else if (q === 'then') { prompt = 'Add ' + fmt(v.d) + ' to ' + fmt(n) + '. Then add ' + fmt(v.d2) + ' to ' + fmt(n) + '.'; frame = s1 + ' = [] ' + fmt(n) + ' + ' + fmt(v.d2) + ' = []'; ans = [a1, a2]; }
      else { prompt = 'Find ' + s1 + '.'; frame = s1 + ' = []'; ans = [a1]; }
      var place = function (dl) { return PLACE_W[String(dl).length - 1]; };
      var steps = [{ text: 'Find the ' + place(v.d) + ' digit.', change: place(v.d) + ': ' + K.digitAt(n, String(v.d).length - 1), say: 'Adding ' + fmt(v.d) + ' changes the ' + place(v.d) + '.' },
        { text: s1 + ' = ' + a1 + '.', change: a1, say: 'The other digits stay the same, unless the ' + place(v.d) + ' make 10.' }];
      if (ans.length > 1) steps.push({ text: fmt(n) + ' + ' + fmt(v.d2) + ' = ' + a2 + '.', change: a1 + ', ' + a2, say: 'Now the ' + place(v.d2) + ' change.' });
      return { prompt: prompt, frame: frame, picture: '', ans: ans, join: ', ', steps: steps, mistake: fmt(n + v.d / 10) + ' = added to the wrong place.', meta: { n: n, max: n + Math.max(v.d, v.d2) } };
    }
  });

  // ======================================================================== rd_between (73 is between 70 and [].)
  // The rounding lessons' warm-up: the multiple of 10 (100, 1,000) just after the number. params.num the lesson's number,
  // params.a the multiple before it (the unit comes from it: 70 -> 10, 200 -> 100, 2,000 -> 1,000).
  var RB_TIERS = [{ u: 10, D: 2, small: 1 }, { u: 10, D: 2 }, { u: 10, D: 3 }, { u: 100, D: 3 }, { u: 100, D: 4 }, { u: 1000, D: 4 }, { u: 1000, D: 5 }, { u: 10000, D: 5 }, { u: 10000, D: 6 }];
  var RB_MAX = { G2: 1000, G3: 100000, G4: 1000000, G5: 10000000 };
  function rbUnit(n, a) { var best = 10; for (var u = 10; u <= 10000; u *= 10) if (a > 0 && a % u === 0 && a < n && n < a + u) best = u; return best; }
  Regen.register('rd_between', {
    label: 'Between two multiples: 73 is between 70 and []', grades: ['G3', 'G4', 'G5'], defaults: {},
    tiers: function (P) { var mx = RB_MAX[P.grade] || 10000; return RB_TIERS.filter(function (t) { return Math.pow(10, t.D - 1) < mx; }); },
    defaultTier: function (P, list) {
      if (P.num == null || P.a == null) return 1;
      var u = rbUnit(P.num, P.a), D = String(P.num).length;
      for (var i = 0; i < list.length; i++) if (list[i].u === u && list[i].D === D && !list[i].small) return i;
      return 1;
    },
    pick: function (r, t, P) {
      var mx = RB_MAX[P.grade] || 10000;
      for (var tries = 0; tries < 200; tries++) {
        var n = t.small ? ri(r, 11, 49) : ri(r, t.D === 2 ? 51 : Math.pow(10, t.D - 1), Math.min(Math.pow(10, t.D) - 1, mx - 1));
        if (n % t.u === 0) continue;
        var a = n - n % t.u;
        if (a === 0 || a + t.u > mx) continue;
        return { n: n, a: a, u: t.u };
      }
      throw new Error('rd_between');
    },
    build: function (v) {
      var b = v.a + v.u, uw = { 10: 'ten', 100: 'hundred', 1000: 'thousand', 10000: 'ten thousand' }[v.u], k = v.a / v.u;
      var ps = { 10: 'tens', 100: 'hundreds', 1000: 'thousands', 10000: 'ten thousands' }[v.u];
      return { prompt: 'Find the next multiple of ' + fmt(v.u) + '.', frame: fmt(v.n) + ' is between ' + fmt(v.a) + ' and [].', picture: '', ans: [fmt(b)],
        steps: [{ text: fmt(v.n) + ' has ' + fmt(k) + ' ' + (k === 1 ? uw : ps) + ' and a bit more.', change: fmt(v.a) + ' and a bit', say: fmt(v.a) + ' is ' + fmt(k) + ' ' + (k === 1 ? uw : ps) + '.' },
          { text: 'The next multiple is 1 ' + uw + ' more.', change: fmt(v.a) + ' + ' + fmt(v.u) + ' = ' + fmt(b), say: fmt(v.n) + ' is between ' + fmt(v.a) + ' and ' + fmt(b) + '.' }],
        mistake: 'Writing ' + fmt(v.a + v.u / 10) + ': adding 1 to the wrong place.', meta: { n: v.n, max: b } };
    }
  });
  var PLACE_W = ['ones', 'tens', 'hundreds', 'thousands', 'ten thousands', 'hundred thousands', 'millions'];
})(typeof window !== 'undefined' ? window : this);
