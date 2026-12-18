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
})(typeof window !== 'undefined' ? window : this);
