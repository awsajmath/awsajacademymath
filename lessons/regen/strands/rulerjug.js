/* Elementary Math: Regenerate engine, Measurement strand, the picture kinds (L4): measure with a RULER, read a JUG, a
 * kitchen SCALE (dial) or a THERMOMETER.
 *
 * Load after lessons/regen/regen.js. Registers its types with Regen.register(type, def) and uses Regen.kit.
 * Types (params from lessons/regen/strands/rulerjug_params.py, read from the lesson problem's words and picture):
 *   rj_ruler   an object (or a colored line) above a ruler: its length in cm, inches or mm         G1 to G3
 *              ("Find the length of the crayon.", "The straw starts at 4. Find its length.", "... to the nearest inch.")
 *   rj_jug     the water in a measuring jug: "Read the liquid volume." [] mL                           G3 to G4
 *   rj_scale   the pointer on a kitchen scale (round dial): "Read the mass." [] g / kg                  G3
 *   rj_thermo  the red line on a thermometer (lying down): "Read the thermometer." It is [] °C.         G1
 *
 * Tim's decisions (L4, 12 Dec; mockups l4-ruler-mockup.png and l4-jug-mockup.png):
 *  - One ruler look, the lessons' own: a cream ruler (cm with mm marks, or inches with quarter marks), red dashed lines
 *    from the object's two ends. Lengths are honest: a 9 cm object spans 9 cm of marks.
 *    Easier and Same start at 0; Harder starts part way ("The straw starts at 4."), as the lessons' 3-star problems do.
 *    A lesson problem that already starts part way keeps that start on every level.
 *  - Jugs, scales and thermometers copy the LESSON'S OWN scale style: which marks carry numbers is the skill (G3 jugs
 *    number every 200 mL or every 100 mL with long and short marks between; the G4 jug numbers only 500 and 1,000 mL).
 *    The G4 jug has room on the left, so "1,000 mL" is never cut at the edge.
 *  - The answer ladder: Easier = A/B/C choices whose wrong options are real mistakes (reading the end number, counting the
 *    marks, not the spaces, starting at 1; the line above the water, counting the lines); Same = number boxes with the
 *    unit printed ([] mL); Harder = a writing line whose key lists every right way ("450 mL", "450 milliliters",
 *    "halfway between 400 and 500 mL"; "9 cm", "9 centimeters", "13 − 4 = 9 cm"). So each lesson has 3 tiers.
 *  - Where the reading lands climbs too: Easier on a numbered mark, Same on any long mark, Harder on a short mark.
 *
 * The scale numbers in a picture carry data-scale="1": they are what the child reads, so the leak check leaves them out
 * (core.leak 'scale'; regen.js leaks()). Solvers (rulerjug_test.js) READ THE PICTURE: the ruler numbers under the red end
 * lines, the water level against the numbered marks, the pointer's angle, the end of the red line; never the engine's values.
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? require('../regen.js') : null);
  if (!Regen || !Regen.register) throw new Error('rulerjug.js: load regen.js first');
  var K = Regen.kit, ri = K.ri, pick = K.pick, shuffle = K.shuffle, fmt = K.fmt;
  var MINUS = '−', INK = '#222', QRED = '#d12f2f', FONT = 'font-family="Andika, sans-serif"';

  function r1(x) { return Math.round(x * 10) / 10; }
  function txt(x, y, s, fs, extra) {
    return '<text x="' + r1(x) + '" y="' + r1(y) + '" ' + FONT + ' font-size="' + r1(fs) + '"' + (extra || '') + '>' + s + '</text>';
  }
  // a scale number (the thing the child reads): data-scale="1" keeps it out of the leak check
  function num(x, y, s, fs, extra) { return txt(x, y, s, fs, ' data-scale="1"' + (extra || '')); }
  function svg(w, h, body, label) { return K.svgWrap(Math.round(w), Math.round(h), body, label); }
  // 2 or 3 lettered choices: [[text, why], ...] (the right one first here; shuffled by the problem's own numbers)
  function choicesOf(seed, right, wrong) {
    var seen = {}, items = [[right, '']];
    seen[right] = 1;
    wrong.forEach(function (w) { if (w && w[0] && !seen[w[0]] && items.length < 3) { seen[w[0]] = 1; items.push(w); } });
    if (items.length < 2) throw new Error('rulerjug: no wrong choice');
    var order = shuffle(K.mulberry(seed), items.map(function (x, i) { return i; }));
    return { items: order.map(function (i) { return items[i][0]; }), right: order.indexOf(0), why: order.map(function (i) { return items[i][1]; }) };
  }
  var FORMS = ['abc', 'box', 'line'];
  function uniq(a) { return a.filter(function (x, i) { return a.indexOf(x) === i; }); }
  var D = {};

  // ================================================================ objects (the lessons' _cc_b2.thing shapes)
  var COL = { pencil: '#f2c300', crayon: '#e04a3a', ribbon: '#4f8fd6', straw: '#7cc16b', marker: '#8b6fc9', eraser: '#f4a6b8',
    glue: '#f7f7f7', stick: '#c8955a', brush: '#5fb3a8' };
  var LINE_COL = { green: '#2e9b4f', blue: '#2f6fd1', purple: '#8b4fc9', red: '#d12f2f', orange: '#e07b1a' };
  var NOUN = { pencil: 'pencil', crayon: 'crayon', marker: 'marker', eraser: 'eraser', glue: 'glue stick', straw: 'straw',
    brush: 'paintbrush', stick: 'stick', ribbon: 'ribbon' };
  var KINDS = ['pencil', 'crayon', 'marker', 'straw', 'ribbon', 'stick', 'brush', 'glue', 'eraser'];
  function thing(kind, x0, x1, y, h) {
    var c = COL[kind] || '#f2c300', L = x1 - x0, s = 'stroke="' + INK + '" stroke-width="1.6"';
    var R = function (x, yy, w, hh, f, rx) { return '<rect x="' + r1(x) + '" y="' + r1(yy) + '" width="' + r1(w) + '" height="' + r1(hh) + '"' + (rx ? ' rx="' + rx + '"' : '') + ' fill="' + f + '" ' + s + '/>'; };
    var P = function (pts, f) { return '<polygon points="' + pts.map(function (p) { return r1(p[0]) + ',' + r1(p[1]); }).join(' ') + '" fill="' + f + '" ' + s + '/>'; };
    if (kind === 'pencil') {
      var tip = Math.min(30, L * 0.25), e = Math.min(14, L * 0.1);
      return R(x0, y, e, h, '#f4a6b8') + R(x0 + e, y, L - tip - e, h, c) + P([[x1 - tip, y], [x1, y + h / 2], [x1 - tip, y + h]], '#f6dcb4') +
        '<polygon points="' + r1(x1 - tip * 0.3) + ',' + r1(y + h * 0.35) + ' ' + r1(x1) + ',' + r1(y + h / 2) + ' ' + r1(x1 - tip * 0.3) + ',' + r1(y + h * 0.65) + '" fill="' + INK + '"/>';
    }
    if (kind === 'crayon') {
      var t2 = Math.min(18, L * 0.25);
      return R(x0, y, L - t2, h, c, 3) + '<rect x="' + r1(x0 + L * 0.2) + '" y="' + r1(y + 4) + '" width="' + r1(L * 0.45) + '" height="' + r1(h - 8) + '" fill="white" opacity="0.6"/>' +
        P([[x1 - t2, y + 3], [x1, y + h / 2], [x1 - t2, y + h - 3]], c);
    }
    if (kind === 'marker') { var cap = Math.min(34, L * 0.3); return R(x0, y, L - cap, h, 'white', 5) + R(x1 - cap, y - 2, cap, h + 4, c, 6); }
    if (kind === 'eraser') return R(x0, y - 4, L, h + 8, c, 7) + R(x0 + L * 0.3, y - 4, L * 0.4, h + 8, '#4f8fd6');
    if (kind === 'glue') { var gc = Math.min(26, L * 0.25); return R(x0, y - 3, L - gc, h + 6, '#fff6c9', 5) + R(x1 - gc, y - 5, gc, h + 10, '#e04a3a', 5); }
    if (kind === 'straw') {
      var b = R(x0, y + h * 0.25, L, h * 0.5, 'white'), q = x0 + 6;
      while (q < x1 - 8) { b += '<line x1="' + r1(q) + '" y1="' + r1(y + h * 0.25) + '" x2="' + r1(q + 8) + '" y2="' + r1(y + h * 0.75) + '" stroke="' + c + '" stroke-width="4"/>'; q += 16; }
      return b;
    }
    if (kind === 'brush') {
      var hd = Math.min(30, L * 0.25);
      return R(x0, y + h * 0.3, L - hd, h * 0.4, c, 3) + '<path d="M' + r1(x1 - hd) + ',' + r1(y + h * 0.2) + ' L' + r1(x1) + ',' + r1(y + h * 0.45) + ' L' + r1(x1) + ',' + r1(y + h * 0.55) + ' L' + r1(x1 - hd) + ',' + r1(y + h * 0.8) + ' Z" fill="#7a5230" ' + s + '/>';
    }
    if (kind === 'stick') return R(x0, y + h * 0.2, L, h * 0.6, c, r1(h * 0.3));
    return R(x0, y, L, h, c, 3);   // ribbon
  }

  // ================================================================ 1. the ruler
  // cm: the lessons' _yb16.on_ruler / ruler_mm (cream #fdf3c4, a long mark every cm, a middle mark at 5 mm, short marks at
  // every mm, "cm" at the left end; lab 'mm' numbers the cm marks 0, 10, 20 ...). in: the lessons' _cc_b1.ruler (cream
  // #fff4c9, half and quarter marks, "inches" at the right end).
  // a, b: the object's two ends in units (b may fall between marks: "to the nearest inch").
  function rulerPic(o) {
    var unit = o.unit, n = o.n, cm = unit !== 'in', ppu = cm ? Math.min(44, 600 / n) : Math.min(60, 420 / n);
    var x0 = 26, oy = 12, h = cm ? 24 : 28, ry = oy + h + 16, rh = cm ? 58 : 66;
    var wide = o.lab === 'mm' && n >= 10 ? 8 : 0;   // the last number is 100 or more: it stays on the ruler
    var xa = x0 + o.a * ppu, xb = x0 + o.b * ppu, body = '';
    if (o.kind === 'line') body += '<g data-part="object"><line x1="' + r1(xa) + '" y1="' + r1(oy + h / 2) + '" x2="' + r1(xb) + '" y2="' + r1(oy + h / 2) + '" stroke="' + LINE_COL[o.color] + '" stroke-width="5"/></g>';
    else body += '<g data-part="object">' + thing(o.kind, xa, xb, oy, h) + '</g>';
    [xa, xb].forEach(function (x) { body += '<line data-end="1" x1="' + r1(x) + '" y1="' + r1(oy + h / 2) + '" x2="' + r1(x) + '" y2="' + ry + '" stroke="' + QRED + '" stroke-width="1.6" stroke-dasharray="4 3"/>'; });
    var g = '<rect x="' + (x0 - 14) + '" y="' + ry + '" width="' + r1(n * ppu + 28 + wide) + '" height="' + rh + '" rx="3" fill="' + (cm ? '#fdf3c4' : '#fff4c9') + '" stroke="' + INK + '" stroke-width="1.8"/>';
    var fs = cm ? Math.min(22, ppu * (o.lab === 'mm' ? 0.42 : 0.55)) : 22, sub = cm ? 10 : 4;
    for (var i = 0; i <= n * sub; i++) {
      var x = x0 + i * ppu / sub, L, w;
      if (i % sub === 0) { L = rh * 0.42; w = 2; } else if (cm ? i % 5 === 0 : i % 2 === 0) { L = rh * 0.3; w = 1.4; } else { L = rh * 0.2; w = 1; }
      g += '<line x1="' + r1(x) + '" y1="' + ry + '" x2="' + r1(x) + '" y2="' + r1(ry + L) + '" stroke="' + INK + '" stroke-width="' + w + '"/>';
      if (i % sub === 0) g += num(x, ry + rh * 0.42 + fs, String(cm && o.lab === 'mm' ? i : i / sub), fs, ' text-anchor="middle"');
    }
    // the unit word is drawn first, so the picture's text never reads "10 cm" (the numbers come after it)
    g = (cm ? txt(x0 + ppu * 0.5, ry + rh - 5, o.lab === 'mm' ? 'mm' : 'cm', Math.max(12, Math.min(16, fs * 0.7)), ' font-weight="700" text-anchor="middle"')
      : txt(x0 + n * ppu - 4, ry + rh - 4, 'inches', 13, ' text-anchor="end"')) + g;
    body += '<g data-part="ruler" data-unit="' + (cm ? (o.lab === 'mm' ? 'mm' : 'cm') : 'in') + '">' + g + '</g>';
    return svg(x0 + n * ppu + 26 + wide, ry + rh + 2, body, 'an object above a ruler');
  }

  var UW = { cm: ['cm', 'cm', 'centimeter', 'centimeters'], in: ['inch', 'inches', 'inch', 'inches'], mm: ['mm', 'mm', 'millimeter', 'millimeters'] };
  function uOf(u, n) { return n === 1 ? UW[u][0] : UW[u][1]; }
  function wOf(u, n) { return n === 1 ? UW[u][2] : UW[u][3]; }
  function lenS(n, u) { return fmt(n) + ' ' + uOf(u, n); }

  // params: unit cm | in | mm (an mm answer on a cm ruler; lab 'mm': the ruler is numbered 0, 10, 20 ... in mm)
  //   ask: of (Find the length of the crayon.) | bare (Find the length.) | howlong (How long is the crayon?)
  //        | starts (The straw starts at 4. Find its length.) | notzero (The pencil does not start at 0. Find its length.)
  //        | count (The ribbon does not start at 0. Count the inches.)
  //   kind: line (a colored line: "the green line") or an object; rn: the lesson's ruler (its last number);
  //   near: 1 = "to the nearest inch / centimeter" (the end falls between two marks); mid: 1 = the lesson starts part way
  function rulerTiers(P) {
    var mid = !!P.mid;
    return FORMS.map(function (af, i) { return { af: af, st: mid || i === 2 ? 1 : 0, simple: 1 }; });
  }
  // cmmm ("[] cm and [] mm") is read like mm (the length in mm on a cm ruler) and written in two units
  function unitOf(P) { return P.unit === 'in' || P.unit === 'mm' ? P.unit : P.unit === 'cmmm' ? 'mm' : 'cm'; }
  function rulerN(P, t, u) {
    // the ruler the lesson draws (its last number); Harder may use a longer one (more room to start part way)
    var lab = P.lab === 'mm' && u === 'mm';
    var n = P.rn ? (lab ? Math.round(P.rn / 10) : P.rn) : (u === 'in' ? 6 : 10);
    n = Math.max(u === 'in' ? 4 : 5, Math.min(u === 'in' ? 8 : 15, n));
    if (t.st && !P.mid) n = Math.max(n, u === 'in' ? 7 : u === 'mm' ? 8 : 12);
    return n;
  }
  D.rj_ruler = {
      label: 'Measure with a ruler: Find the length of the crayon. [] cm', grades: ['G1', 'G2', 'G3'],
      defaults: { G1: 1, G2: 1, G3: 1 },
      tiers: rulerTiers,
      pick: function (r, t, P) {
        var u = unitOf(P), n = rulerN(P, t, u), near = !!P.near && u !== 'mm', mm = u === 'mm', lab = mm && P.lab === 'mm';
        var kind = P.kind === 'line' ? 'line' : pick(r, KINDS), color = pick(r, Object.keys(LINE_COL));
        for (var k = 0; k < 400; k++) {
          var a = 0, b, len;
          if (t.st && !mm) {
            // part way: the length first (4 or more, 5 or more on the writing line), then a start that leaves room.
            // A short inch ruler (6 inches, the lesson's own) has room for 4 only: there 2 or more, so the lengths vary
            var sl = ri(r, Math.min(t.af === 'line' ? 5 : u === 'in' && n <= 6 ? 2 : 4, n - 2), n - 2);
            var amax = Math.min(n - 1 - sl, 6);
            a = ri(r, Math.min(2, amax), amax);   // 2 or more when there is room: the end number and the mark count differ
          } else if (t.st) a = ri(r, 1, Math.max(1, Math.min(n - 3, 6)));
          if (mm) {
            // length in mm; a ruler numbered in cm: never a whole cm (the small marks are the point); numbered in mm: 10s first
            var mhi = (n - a) * 10 - 5;
            var mlo = Math.min(t.st ? 25 : 21, mhi - 5);
            if (!t.st && t.af === 'abc') mhi = Math.max(mlo + 5, Math.min(mhi, n * 5));
            if (!t.st && t.af === 'box') mlo = Math.min(mhi - 5, Math.max(mlo, n * 5));
            len = lab && t.af === 'abc' ? 10 * ri(r, 2, Math.max(2, Math.min(n - a - 1, Math.ceil(n / 2)))) : ri(r, mlo, mhi);
            if (!lab && len % 10 === 0) continue;
            b = a + len / 10;
          } else {
            // from 0: Easier a short object, Same one as long as the lesson's (the top half of its ruler); part way: 4 or more
            var hi = t.st ? sl : n - a - 1, lo = t.st ? sl : Math.min(3, hi);
            if (!t.st && t.af === 'abc') hi = Math.max(lo, Math.min(hi, 8, Math.floor(n / 2) + 1));
            if (!t.st && t.af === 'box') lo = Math.min(hi, Math.max(lo, Math.ceil(n / 2)));
            if (hi < lo) continue;
            len = ri(r, lo, hi);
            b = a + len;
            if (near) b = Math.round((a + len + pick(r, [-0.3, -0.2, 0.2, 0.3])) * 10) / 10;
          }
          if (b > n - 0.2) continue;
          return { u: u, n: n, a: a, b: b, len: len, kind: kind, color: color, near: near, lab: lab, af: t.af, st: t.st,
            ask: P.ask || 'of', mid: !!P.mid, cm2: P.unit === 'cmmm' && !lab };
        }
        throw new Error('rj_ruler');
      },
      build: function (v) {
        var u = v.u, noun = v.kind === 'line' ? 'the ' + v.color + ' line' : 'the ' + NOUN[v.kind];
        var Noun = noun.charAt(0).toUpperCase() + noun.slice(1), nearW = v.near ? ' to the nearest ' + wOf(u === 'mm' ? 'cm' : u, 1) : '';
        var inMM = v.cm2 ? (v.af === 'line' ? ' in cm and mm' : '') : u === 'mm' ? ' in millimeters' : '';
        var startS = u === 'mm' ? (v.lab ? fmt(v.a * 10) + ' mm' : v.a + ' cm') : String(v.a);
        var prompt;
        if (v.st) {
          // part way along: the lesson's own words, else "The straw starts at 4. Find its length."
          prompt = v.ask === 'notzero' ? Noun + ' does not start at 0. Find its length' + inMM + nearW + '.' :
            v.ask === 'count' ? Noun + ' does not start at 0. Count the ' + wOf(u, 2) + '.' :
            Noun + ' starts at ' + startS + '. Find its length' + inMM + nearW + '.';
        } else {
          prompt = v.ask === 'bare' && !v.near ? 'Find the length' + inMM + '.' : v.ask === 'howlong' ? 'How long is ' + noun + '?' :
            'Find the length of ' + noun + inMM + nearW + '.';
        }
        var show = function (q) { return v.cm2 ? Math.floor(q / 10) + ' cm and ' + q % 10 + ' mm' : lenS(q, u); };
        var ans = String(v.len), A = show(v.len), Aab = v.near ? 'about ' + A : A;
        var endCm = Math.floor(v.b), endMM = Math.round(v.b * 10), startMM = v.a * 10;
        var steps = [];
        var where = function (x) { return u === 'mm' && !v.lab ? (Math.round(x * 10) % 10 ? Math.floor(x) + ' cm and ' + (Math.round(x * 10) % 10) + ' small marks' : x + ' cm') : u === 'mm' ? fmt(Math.round(x * 10)) + ' mm' : String(x); };
        steps.push({ text: v.st ? 'Find where it starts.' : 'Check it starts at 0.', change: 'Starts at ' + where(v.a), say: v.st ? 'Follow the red line down from the left end.' : 'The left end lines up with 0.' });
        if (v.near) steps.push({ text: 'Find the closest number to the end.', change: 'Ends near ' + Math.round(v.b), say: 'The end is between ' + Math.floor(v.b) + ' and ' + Math.ceil(v.b) + '. ' + Math.round(v.b) + ' is closer.' });
        else steps.push({ text: 'Find where it ends.', change: 'Ends at ' + where(v.b), say: 'Follow the red line down from the right end.' });
        if (u === 'mm' && !v.lab && !(v.cm2 && !v.st)) steps.push({ text: 'Change the end to millimeters.', change: endCm + ' cm = ' + endCm * 10 + ' mm; ' + endCm * 10 + ' + ' + (endMM - endCm * 10) + ' = ' + endMM + ' mm', say: '1 cm is 10 mm. Add the small marks.' });
        if (v.st) steps.push({ text: 'Subtract: end ' + MINUS + ' start.', change: (u === 'mm' ? endMM + ' ' + MINUS + ' ' + startMM : Math.round(v.b) + ' ' + MINUS + ' ' + v.a) + ' = ' + v.len, say: 'Count the spaces from the start, not from 0.' });
        steps.push({ text: v.af === 'abc' ? 'Circle the length.' : 'Write the length.', change: Aab, say: Noun + ' is ' + (v.near ? 'about ' : '') + (v.cm2 ? A : v.len + ' ' + wOf(u, v.len)) + ' long.' });
        var core = { prompt: prompt, picture: rulerPic({ unit: u === 'in' ? 'in' : 'cm', n: v.n, a: v.a, b: v.b, kind: v.kind, color: v.color, lab: v.lab ? 'mm' : '' }),
          steps: steps, leak: 'scale', meta: { max: v.n * (u === 'mm' ? 10 : 1), len: v.len, start: v.a } };
        // the real mistakes: the end number (did not take away the start), counting the marks not the spaces (one more),
        // starting at 1 (one less); mm: stopped at the cm mark, or read the next cm
        var endN = u === 'mm' ? endMM : Math.round(v.b), W = [];
        if (v.st) W.push([endN, 'read the end number, not end ' + MINUS + ' start']);
        if (v.cm2) { W.push([v.len + 10, 'read the next cm mark']); if (v.len % 10 < 9) W.push([v.len + 1, 'counted the marks, not the spaces']); W.push([v.len - 1, 'started counting at 1']); }
        else if (u === 'mm' && !v.lab) { W.push([endCm * 10 - startMM, 'stopped at the cm mark (left out the small marks)']); W.push([(endCm + 1) * 10 - startMM, 'read the next cm mark']); }
        else if (u === 'mm') { W.push([v.len + 10, 'counted the numbered marks, not the spaces']); W.push([v.len - 10, 'started counting at 10']); }
        else { W.push([v.len + 1, 'counted the marks, not the spaces']); W.push([v.len - 1, 'started counting at 1']); }
        W = W.filter(function (w) { return w[0] > 0 && w[0] !== v.len; });
        W = W.filter(function (w) { return !v.cm2 || w[0] % 10; });
        core.mistake = show(W[0][0]) + ' = ' + W[0][1] + '.';
        if (v.af === 'abc') {
          core.ans = [Aab];
          core.choices = choicesOf(v.len * 31 + v.a * 7 + endMM, Aab, W.map(function (w) { return [(v.near ? 'about ' : '') + show(w[0]), w[1]]; }));
        } else if (v.af === 'line') {
          var acc = v.cm2 ? [A, Math.floor(v.len / 10) + ' ' + wOf('cm', Math.floor(v.len / 10)) + ' and ' + v.len % 10 + ' ' + wOf('mm', v.len % 10), lenS(v.len, 'mm')] : [A, fmt(v.len) + ' ' + wOf(u, v.len)];
          if (u === 'in') acc.push(fmt(v.len) + ' in');
          if (u === 'mm' && v.len % 10 && !v.cm2) acc.push(Math.floor(v.len / 10) + ' cm and ' + v.len % 10 + ' mm');
          if (v.st && !v.near) acc.push((u === 'mm' ? endMM + ' ' + MINUS + ' ' + startMM : Math.round(v.b) + ' ' + MINUS + ' ' + v.a) + ' = ' + lenS(v.len, u));
          if (v.near) acc = ['about ' + A].concat(acc, ['about ' + fmt(v.len) + ' ' + wOf(u, v.len)]);
          core.ans = [acc[0]]; core.line = uniq(acc);
        } else {
          if (v.cm2) { core.frame = '[] cm and [] mm'; core.ans = [String(Math.floor(v.len / 10)), String(v.len % 10)]; core.meta.answerText = A; }
          else { core.frame = (v.near ? 'about ' : '') + '[] ' + uOf(u, 2); core.ans = [ans]; }
        }
        return core;
      }
  };

  // ================================================================ 2. jugs, scales and thermometers: one reading model
  // A scale: { max, major (long marks), minor (short marks, = major when none), every (numbered marks), lo (0) }.
  // tier spot: 'label' (Easier: on a numbered mark), 'major' (Same: on any long mark), 'minor' (Harder: on a short mark;
  // a scale with no short marks: a long mark with no number, as far from the numbers as it can be).
  function spots(S, spot) {
    var out = [], eps = 1e-9, isM = function (v, m) { return Math.abs(v / m - Math.round(v / m)) < eps; };
    for (var v = (S.from != null ? S.from : S.minor); v <= S.max - (S.wrap ? S.minor : 0) + eps; v = Math.round((v + S.minor) * 1000) / 1000) {
      if (v <= 0) continue;
      if (S.full === false && v >= S.max - eps) continue;
      var lab = isM(v, S.every) && (!S.labels || S.labels.indexOf(v) >= 0), maj = isM(v, S.major);
      if (spot === 'label' && lab) out.push(v);
      if (spot === 'major' && maj && v >= 2 * S.major) out.push(v);
      if (spot === 'any' && v >= 2 * S.minor) out.push(v);
      if (spot === 'minor' && !maj && v > S.major) out.push(v);
      if (spot === 'unlab' && maj && !lab && gap(S, v) >= 2) out.push(v);
      if (spot === 'nearlab' && maj && gap(S, v) <= 1 && v >= S.major) out.push(v);
    }
    if (spot === 'minor' && !out.length) return spots(S, 'unlab').length ? spots(S, 'unlab') : spots(S, 'major');
    if (spot === 'label' && out.length < 2) return spots(S, 'nearlab');
    return out;
  }
  // how many marks v is from the nearest numbered mark (0 counts as one)
  function gap(S, v) {
    var labs = [0].concat(S.labels || []), best = 1e9;
    if (!S.labels) for (var q = 0; q <= S.max + 1e-9; q += S.every) labs.push(q);
    labs.forEach(function (q) { best = Math.min(best, Math.abs(v - q) / S.minor); });
    return Math.round(best);
  }
  var SPOT = { abc: 'label', box: 'major', line: 'minor' };
  function readTiers() { return FORMS.map(function (af) { return { af: af, simple: 1 }; }); }
  // the numbered marks just below and above v
  function around(S, v) {
    var below = Math.floor(v / S.every + 1e-9) * S.every, above = below + S.every;
    if (S.labels) { below = Math.max.apply(null, [0].concat(S.labels.filter(function (x) { return x <= v; }))); above = Math.min.apply(null, S.labels.filter(function (x) { return x > v; }).concat([S.max])); }
    return [below, above];
  }
  // the right ways to write a reading, and the real mistakes
  function readCore(S, v, af, u, opt) {
    var uw = { mL: ['mL', 'milliliters'], g: ['g', 'grams'], kg: ['kg', 'kilograms'], C: ['°C', 'degrees Celsius'] }[u];
    var A = fmt(v) + ' ' + uw[0], ab = around(S, v), lab = ab[0] === v, half = !lab && Math.abs(v - (ab[0] + ab[1]) / 2) < 1e-9;
    var steps = [
      { text: 'Find what each line is worth.', change: '1 ' + (S.minor < S.major ? 'short' : '') + (S.minor < S.major ? ' ' : '') + 'line = ' + fmt(S.minor) + ' ' + uw[0], say: opt.numbers + ' Count the lines between them.' },
      { text: opt.look, change: lab ? 'It is on ' + fmt(v) + '.' : 'It is between ' + fmt(ab[0]) + ' and ' + fmt(ab[1]) + '.', say: lab ? 'It is on a number.' : 'Count on from ' + fmt(ab[0]) + ' in ' + fmt(S.minor) + 's.' },
      { text: af === 'abc' ? 'Circle the answer.' : 'Read the number.', change: A, say: opt.say + ' ' + fmt(v) + ' ' + uw[1] + '.' }];
    var core = { prompt: opt.prompt, picture: opt.pic, steps: steps, leak: 'scale', meta: { max: S.max, value: v } };
    // the real mistakes: the line above (or below), counting the lines not the steps, the number below
    var lines = Math.abs(v / S.major - Math.round(v / S.major)) < 1e-9 ? Math.round(v / S.major) : Math.round(v / S.minor), W = [];
    if (v + S.minor < S.max || (v + S.minor === S.max && !S.wrap)) W.push([v + S.minor, 'read the line above']);
    if (!lab && ab[0] > 0) W.push([ab[0], 'read the number below']);
    if (lines !== v) W.push([lines, 'counted the lines, not what each line is worth']);
    if (v - S.minor > 0) W.push([v - S.minor, 'read the line below']);
    W = W.filter(function (w) { return w[0] > 0 && w[0] !== v; });
    core.mistake = fmt(W[0][0]) + ' ' + uw[0] + ' = ' + W[0][1] + '.';
    if (af === 'abc') { core.ans = [A]; core.choices = choicesOf(Math.round(v * 13 + S.max), A, W.map(function (w) { return [fmt(w[0]) + ' ' + uw[0], w[1]]; })); }
    else if (af === 'line') {
      var acc = [A, fmt(v) + ' ' + uw[1]];
      if (u === 'C') acc.push(fmt(v) + ' degrees');
      var lo = Math.floor(v / S.major + 1e-9) * S.major;
      if (S.major / S.minor === 2 && Math.abs(v - lo - S.minor) < 1e-9) acc.push('halfway between ' + fmt(lo) + ' and ' + fmt(lo + S.major) + ' ' + uw[0]);
      else if (half) acc.push('halfway between ' + fmt(ab[0]) + ' and ' + fmt(ab[1]) + ' ' + uw[0]);
      core.ans = [A]; core.line = uniq(acc);
    } else { core.frame = opt.frame; core.ans = [String(v)]; }
    return core;
  }

  // ---------------------------------------------------------------- the jug
  // style g3: the lessons' _cc_b3.jug (a number every `every` mL; long marks every major, short every minor; "mL" under it)
  // style g4: the lessons' _yb47.jug (n equal marks, numbers only at the top and the middle: "500 mL", "1,000 mL"), with
  // the room on the left of _yb66.jugw, so "1,000 mL" is never cut.
  function jugPic(S, v) {
    var body = '', g = '';
    if (S.style === 'g4') {
      var fs = 32, w = 150, h = 300, pad = 40, x0 = Math.round(fs * 4.3) + pad, y0 = 24, bot = y0 + h, sh = h - 26;
      body += handle(x0 + w, y0, h, 58);
      var lv = bot - sh * v / S.max;
      body += '<g data-part="level"><rect x="' + x0 + '" y="' + r1(lv) + '" width="' + w + '" height="' + r1(bot - lv) + '" fill="#8cc8f0"/><line x1="' + x0 + '" y1="' + r1(lv) + '" x2="' + (x0 + w) + '" y2="' + r1(lv) + '" stroke="#2f7fc0" stroke-width="3"/></g>';
      body += '<path d="M' + (x0 - 8) + ' ' + y0 + ' L' + x0 + ' ' + (y0 + 16) + ' L' + x0 + ' ' + bot + ' L' + (x0 + w) + ' ' + bot + ' L' + (x0 + w) + ' ' + y0 + '" fill="none" stroke="' + INK + '" stroke-width="4"/>';
      for (var k = 1; k * S.minor <= S.max + 1e-9; k++) {
        var val = k * S.minor, y = bot - sh * val / S.max;
        g += '<line data-v="mark" x1="' + x0 + '" y1="' + r1(y) + '" x2="' + (x0 + 36) + '" y2="' + r1(y) + '" stroke="' + INK + '" stroke-width="3"/>';
        if (S.labels.indexOf(val) >= 0) g += num(x0 - 10, y + fs * 0.36, fmt(val) + ' mL', fs, ' font-weight="700" fill="' + INK + '" text-anchor="end"');
      }
      return svg(x0 + w + 64, bot + 10, body + '<g data-part="scale">' + g + '</g>', 'a measuring pitcher');
    }
    var X0 = 76, Y0 = 20, W = 170, Hh = 230, top = Y0 + 20, sh2 = Hh - 30, bot2 = Y0 + Hh;
    body += handle(X0 + W, Y0, Hh, 60);
    var lv2 = bot2 - sh2 * v / S.max;
    body += '<g data-part="level"><rect x="' + X0 + '" y="' + r1(lv2) + '" width="' + W + '" height="' + r1(bot2 - lv2) + '" fill="#9fd0f2"/><line x1="' + X0 + '" y1="' + r1(lv2) + '" x2="' + (X0 + W) + '" y2="' + r1(lv2) + '" stroke="#2f7fc0" stroke-width="3"/></g>';
    body += '<path d="M' + (X0 - 8) + ' ' + Y0 + ' L' + X0 + ' ' + top + ' L' + X0 + ' ' + bot2 + ' L' + (X0 + W) + ' ' + bot2 + ' L' + (X0 + W) + ' ' + Y0 + '" fill="none" stroke="' + INK + '" stroke-width="3.5"/>';
    for (var i = 1; i * S.minor <= S.max + 1e-9; i++) {
      var vv = Math.round(i * S.minor * 1000) / 1000, yy = bot2 - sh2 * vv / S.max, big = Math.abs(vv / S.major - Math.round(vv / S.major)) < 1e-9;
      g += '<line data-v="mark" x1="' + X0 + '" y1="' + r1(yy) + '" x2="' + (X0 + (big ? 30 : 16)) + '" y2="' + r1(yy) + '" stroke="' + INK + '" stroke-width="' + (big ? 3 : 1.6) + '"/>';
      if (Math.abs(vv / S.every - Math.round(vv / S.every)) < 1e-9) g += num(X0 - 10, yy + 8, String(vv), 24, ' font-weight="700" fill="' + INK + '" text-anchor="end"');
    }
    g += txt(X0 + W / 2, bot2 + 30, 'mL', 22, ' font-weight="700" fill="' + INK + '" text-anchor="middle"');
    return svg(X0 + W + 64, bot2 + 40, body + '<g data-part="scale">' + g + '</g>', 'a measuring pitcher');
  }
  function handle(x, y0, h, k) {
    var d = 'M' + x + ' ' + (y0 + 40) + ' C' + (x + k) + ' ' + (y0 + 40) + ' ' + (x + k) + ' ' + r1(y0 + h * 0.55) + ' ' + x + ' ' + r1(y0 + h * 0.6);
    return '<path d="' + d + '" fill="none" stroke="' + INK + '" stroke-width="10"/><path d="' + d + '" fill="none" stroke="#eef3f8" stroke-width="5"/>';
  }
  function jugScale(P) {
    if (P.style === 'g4') return { style: 'g4', max: 1000, major: 100, minor: 100, every: 500, labels: [500, 1000] };
    var mx = P.max === 500 ? 500 : 1000, ev = P.every === 100 || mx === 500 ? 100 : 200;
    return { style: 'g3', max: mx, major: 100, minor: 50, every: ev };
  }
  D.rj_jug = {
    label: 'Read a measuring pitcher: Read the liquid volume. [] mL', grades: ['G3', 'G4'], defaults: { G3: 1, G4: 1 },
    tiers: readTiers,
    pick: function (r, t, P) {
      var S = jugScale(P), ok = spots(Object.assign({ full: false }, S), SPOT[t.af]);
      return { S: S, v: pick(r, ok), af: t.af, ask: P.ask || 'liquid' };
    },
    build: function (v) {
      var S = v.S, numbers = S.style === 'g4' ? 'Only 500 and 1,000 have numbers.' : 'The numbers go up in ' + S.every + 's.';
      return readCore(S, v.v, v.af, 'mL', { prompt: v.ask === 'jug' ? 'Read the pitcher.' : v.ask === 'full' ? 'Read the pitcher. The pitcher holds 1,000 mL when full.' : 'Read the liquid volume.',
        pic: jugPic(S, v.v), frame: v.ask === 'full' ? 'Volume: [] mL' : '[] mL', numbers: numbers, look: 'Look at the top of the water.', say: 'The liquid volume is' });
    }
  };

  // ---------------------------------------------------------------- the kitchen scale (the lessons' _cc_b3.dial)
  function dialPic(S, v) {
    var r = 110, cx = r + 20, cy = r + 44, b = '', labs = '', ticks = '';
    b += '<rect x="' + r1(cx - r * 0.8) + '" y="4" width="' + r1(r * 1.6) + '" height="16" rx="8" fill="#c9d3de" stroke="' + INK + '" stroke-width="2.5"/>';
    b += '<rect x="' + (cx - 12) + '" y="20" width="24" height="' + (cy - r - 30) + '" fill="#c9d3de" stroke="' + INK + '" stroke-width="2"/>';
    b += '<circle cx="' + cx + '" cy="' + cy + '" r="' + (r + 14) + '" fill="#dfe6ee" stroke="' + INK + '" stroke-width="3"/>';
    b += '<circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="white" stroke="' + INK + '" stroke-width="2"/>';
    var n = Math.round(S.max / S.minor);
    for (var i = 0; i < n; i++) {
      var val = Math.round(i * S.minor * 1000) / 1000, a = (360 * val / S.max - 90) * Math.PI / 180;
      var big = Math.abs(val / S.major - Math.round(val / S.major)) < 1e-9, rr = r - (big ? 18 : 10);
      ticks += '<line x1="' + r1(cx + r * Math.cos(a)) + '" y1="' + r1(cy + r * Math.sin(a)) + '" x2="' + r1(cx + rr * Math.cos(a)) + '" y2="' + r1(cy + rr * Math.sin(a)) + '" stroke="' + INK + '" stroke-width="' + (big ? 3 : 1.6) + '"/>';
      if (Math.abs(val / S.every - Math.round(val / S.every)) < 1e-9)
        labs += num(cx + (r - 40) * Math.cos(a), cy + (r - 40) * Math.sin(a) + 8, fmt(val), 23, ' font-weight="700" fill="' + INK + '" text-anchor="middle" stroke="white" stroke-width="4" paint-order="stroke"');
    }
    b += ticks + txt(cx, cy - r * 0.22, S.unit, 24, ' font-weight="700" fill="#555" text-anchor="middle"');
    var pa = (360 * v / S.max - 90) * Math.PI / 180;
    b += '<g data-part="pointer"><line x1="' + cx + '" y1="' + cy + '" x2="' + r1(cx + (r - 14) * Math.cos(pa)) + '" y2="' + r1(cy + (r - 14) * Math.sin(pa)) + '" stroke="#C0392B" stroke-width="5" stroke-linecap="round"/></g>';
    b += '<g data-part="scale" data-cx="' + cx + '" data-cy="' + cy + '">' + labs + '</g><circle cx="' + cx + '" cy="' + cy + '" r="8" fill="' + INK + '"/>';
    return svg(2 * cx, cy + r + 18, b, 'a kitchen scale');
  }
  function dialScale(P) {
    if (P.unit === 'kg') return { max: 5, major: 1, minor: 1, every: 1, unit: 'kg', wrap: true };
    var mx = P.max === 500 ? 500 : 1000;
    return { max: mx, major: 100, minor: 50, every: P.every === 100 || mx === 500 ? 100 : 200, unit: 'g', wrap: true };
  }
  D.rj_scale = {
    label: 'Read a kitchen scale: Read the mass. [] g', grades: ['G3'], defaults: { G3: 1 },
    tiers: readTiers,
    pick: function (r, t, P) {
      var S = dialScale(P);
      return { S: S, v: pick(r, spots(S, SPOT[t.af])), af: t.af };
    },
    build: function (v) {
      var S = v.S;
      return readCore(S, v.v, v.af, S.unit, { prompt: 'Read the mass.', pic: dialPic(S, v.v), frame: '[] ' + S.unit, numbers: 'Start at 0 at the top. The numbers go up in ' + fmt(S.every) + 's.',
        look: 'Look at the red pointer.', say: 'The mass is' });
    }
  };

  // ---------------------------------------------------------------- the thermometer (the lessons' _yb65.hthermo, lying down)
  function thermoPic(S, v) {
    var w = 380, fs = 36, bx = 40, ty = 46, th = 30, x0 = 92, x1 = x0 + w, unit = w / S.max, X = function (q) { return x0 + q * unit; };
    var b = '<rect x="' + bx + '" y="' + ty + '" width="' + (x1 - bx + 26) + '" height="' + th + '" rx="15" fill="white" stroke="' + INK + '" stroke-width="3"/>' +
      '<circle cx="' + bx + '" cy="' + (ty + th / 2) + '" r="32" fill="#d62828" stroke="' + INK + '" stroke-width="3"/>';
    b += '<g data-part="level"><rect x="' + bx + '" y="' + (ty + 8) + '" width="' + r1(X(v) - bx) + '" height="' + (th - 16) + '" fill="#d62828"/></g>';
    b += '<circle cx="' + bx + '" cy="' + (ty + th / 2) + '" r="24" fill="#d62828"/>';
    var yb = ty + th, g = '';
    for (var q = 0; q <= S.max + 1e-9; q = Math.round((q + S.minor) * 1000) / 1000) {
      var x = X(q), maj = Math.abs(q / S.every - Math.round(q / S.every)) < 1e-9;
      g += '<line x1="' + r1(x) + '" y1="' + yb + '" x2="' + r1(x) + '" y2="' + (yb + (maj ? 26 : 15)) + '" stroke="' + INK + '" stroke-width="' + (maj ? 3 : 2) + '"/>';
      if (maj) g += num(x, yb + 30 + fs * 0.85, fmt(q), fs, ' font-weight="700" fill="' + INK + '" text-anchor="middle"');
    }
    b += '<g data-part="scale">' + g + '</g>' + txt(x1 + 52, ty + th / 2 + fs * 0.33, '°C', fs, ' font-weight="700" fill="#555" text-anchor="middle"');
    return svg(x1 + 84, yb + 30 + fs * 1.3, b, 'a thermometer');
  }
  function thermoScale(P) {
    var hi = [20, 40, 50, 100].indexOf(P.hi) >= 0 ? P.hi : 50, ev = P.every || (hi === 20 ? 5 : hi === 100 ? 20 : 10);
    var st = P.step || (ev === 5 ? 1 : ev === 20 ? 10 : ev === 10 ? (hi === 40 ? 2 : 5) : 2);
    return { max: hi, major: ev, minor: st, every: ev };
  }
  D.rj_thermo = {
    label: 'Read a thermometer: Read the thermometer. It is [] °C.', grades: ['G1'], defaults: { G1: 1 },
    tiers: readTiers,
    pick: function (r, t, P) {
      var S = thermoScale(P);
      // a thermometer numbers every long mark: Same reads any mark (9 °C on a 0 to 20 scale, as the lesson)
      var sp = t.af === 'box' && S.major === S.every && S.minor < S.major ? 'any' : SPOT[t.af];
      return { S: S, v: pick(r, spots(Object.assign({ full: false }, S), sp)), af: t.af };
    },
    build: function (v) {
      return readCore(v.S, v.v, v.af, 'C', { prompt: 'Read the thermometer.', pic: thermoPic(v.S, v.v), frame: 'It is [] °C.', numbers: 'The numbers go up in ' + v.S.every + 's.',
        look: 'Look at the end of the red line.', say: 'It is' });
    }
  };

  // the lessons' own problems (demo_strands.html: Original = Regen.build(type, params, values))
  D.rj_ruler.demo = [
    { label: 'G2 Find the length of the crayon (cm, from 0)', params: { grade: 'G2', unit: 'cm', rn: 10, ask: 'of', af: 'box', st: 0, tier: 1 },
      values: { u: 'cm', n: 10, a: 0, b: 8, len: 8, kind: 'crayon', color: 'red', near: false, lab: false, af: 'box', st: 0, ask: 'of', mid: false },
      src: 'G2_Measure_in_metres_and_centimetres, You Do 2: Find the length of the crayon. [] cm (8 cm)' },
    { label: 'G2 The straw starts at 4 (cm, part way)', params: { grade: 'G2', unit: 'cm', rn: 15, ask: 'starts', mid: 1, af: 'box', st: 1, tier: 1 },
      values: { u: 'cm', n: 15, a: 4, b: 13, len: 9, kind: 'straw', color: 'green', near: false, lab: false, af: 'box', st: 1, ask: 'starts', mid: true },
      src: 'G2_Measure_in_metres_and_centimetres, You Do 8: The straw starts at 4. Find its length. [] cm (9 cm)' },
    { label: 'G2 Find the length of the pencil (inches)', params: { grade: 'G2', unit: 'in', rn: 6, ask: 'of', af: 'box', st: 0, tier: 1 },
      values: { u: 'in', n: 6, a: 0, b: 5, len: 5, kind: 'pencil', color: 'blue', near: false, lab: false, af: 'box', st: 0, ask: 'of', mid: false },
      src: 'G2_Measure_estimate_inches_feet, I Do 1: Find the length of the pencil. [] inches (5 inches)' }
  ];
  D.rj_jug.demo = [
    { label: 'G3 Read the liquid volume (numbers every 200 mL)', params: { grade: 'G3', max: 1000, every: 200, af: 'box', tier: 1 },
      values: { S: jugScale({ max: 1000, every: 200 }), v: 600, af: 'box', ask: 'liquid' }, src: 'G3_Measure_and_estimate_mass_and_liquid_volume, I Do 2: Read the liquid volume. [] mL (600 mL)' },
    { label: 'G4 Read the pitcher (numbers only at 500 and 1,000 mL)', params: { grade: 'G4', style: 'g4', ask: 'jug', af: 'box', tier: 1 },
      values: { S: jugScale({ style: 'g4' }), v: 600, af: 'box', ask: 'jug' }, src: 'G4_Estimate_capacity, You Do 2: Read the pitcher. (600 mL)' }
  ];
  D.rj_scale.demo = [{ label: 'G3 Read the mass (numbers every 200 g)', params: { grade: 'G3', max: 1000, every: 200, af: 'box', tier: 1 },
    values: { S: dialScale({ max: 1000, every: 200 }), v: 400, af: 'box' }, src: 'G3_Measure_and_estimate_mass_and_liquid_volume, I Do 1: Read the mass. [] g (400 g)' }];
  D.rj_thermo.demo = [{ label: 'G1 Read the thermometer (0 to 50)', params: { grade: 'G1', hi: 50, every: 10, step: 5, af: 'box', tier: 1 },
    values: { S: thermoScale({ hi: 50, every: 10, step: 5 }), v: 35, af: 'box' }, src: 'G1_Temperature, I Do 2: Read the thermometer. It is [] °C. (35 °C)' }];

  Object.keys(D).forEach(function (k) { Regen.register(k, D[k]); });
  var api = { strand: 'rulerjug', strandId: 'measurement', types: Object.keys(D), defs: D, util: { spots: spots, jugScale: jugScale, dialScale: dialScale, thermoScale: thermoScale } };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  if (root) { root.RegenStrands = root.RegenStrands || {}; root.RegenStrands.rulerjug = api; }
})(typeof window !== 'undefined' ? window : (typeof globalThis !== 'undefined' ? globalThis : this));
