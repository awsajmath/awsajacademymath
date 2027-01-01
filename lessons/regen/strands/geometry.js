/* Elementary Math: Regenerate engine, Geometry strand, part 1 of 4: angles, turns and lines, and the drawing kit
 * (Regen.geoKit) that geometry2d.js, geometry3d.js and geometrypos.js use. Load this file first.
 *   geo_angle       find a missing angle: in a right angle, on a straight line, around a point, a part or the whole
 *   geo_equal       equal angles in a corner, on a line, around a point
 *   geo_anglename   acute, right, obtuse, reflex: from a picture or from the degrees; "Is this a right angle?"
 *   geo_measure     read a protractor (and name the angle)
 *   geo_estimate    circle the best estimate
 *   geo_drawangle   draw an angle (teacher check, the key shows it)
 *   geo_turndeg     how many degrees does it turn: clock hand, compass, turn facts
 *   geo_face        which way does it face after a turn
 *   geo_turn        name the turn (quarter, half ...)
 *   geo_linename    line, line segment, ray
 *   geo_linepair    parallel or not, perpendicular or not
 * Every picture is drawn from the problem's own numbers; geometry_test.js measures the picture and works the answer out
 * again. Params come from geometry_params.py. params.lead = the lesson's own instruction (a template: {L} is the letter).
 */
(function (root) {
  'use strict';
  var Regen = (root && root.Regen) || (typeof require !== 'undefined' ? require('../regen.js') : null);
  if (!Regen || !Regen.register) throw new Error('geometry.js: load regen.js first');
  var K = Regen.kit, ri = K.ri, pick = K.pick, shuffle = K.shuffle, svgWrap = K.svgWrap;
  var INK = '#222', RED = '#d62828', BLUE = '#2f6fd1';
  var PASTEL = ['#cfe0f5', '#fde0c2', '#e3d4f3', '#fdf0b8', '#d3efd0', '#fbd3e2'];
  var BOLD = ['#4f97dd', '#5cb85c', '#f2c418', '#9473d0', '#f28c28', '#e8609a'];

  // ================================================================ the drawing kit
  function f1(x) { return String(Math.round(x * 10) / 10); }
  function rad(d) { return d * Math.PI / 180; }
  function pol(cx, cy, r, d) { return [cx + r * Math.cos(rad(d)), cy - r * Math.sin(rad(d))]; }   // d: degrees, counterclockwise from the right
  function line(a, b, o) { o = o || {}; return '<line x1="' + f1(a[0]) + '" y1="' + f1(a[1]) + '" x2="' + f1(b[0]) + '" y2="' + f1(b[1]) + '" stroke="' + (o.c || INK) + '" stroke-width="' + (o.w || 4) + '" stroke-linecap="' + (o.cap || 'round') + '"' + (o.dash ? ' stroke-dasharray="' + o.dash + '"' : '') + (o.at || '') + '/>'; }
  function txt(x, y, s, o) {
    o = o || {};
    return '<text' + (o.tool ? ' data-tool="1"' : '') + (o.at || '') + ' x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (o.anchor || 'middle') + '" font-family="Andika,sans-serif" font-size="' + (o.s || 26) + '"' + (o.n ? '' : ' font-weight="700"') + ' fill="' + (o.c || INK) + '">' + s + '</text>';
  }
  function dot(p, r, c, at) { return '<circle cx="' + f1(p[0]) + '" cy="' + f1(p[1]) + '" r="' + (r || 6) + '" fill="' + (c || INK) + '"' + (at || '') + '/>'; }
  function pts(P) { return P.map(function (p) { return f1(p[0]) + ',' + f1(p[1]); }).join(' '); }
  function poly(P, fill, o) { o = o || {}; return '<polygon points="' + pts(P) + '" fill="' + (fill || 'none') + '" stroke="' + (o.c || INK) + '" stroke-width="' + (o.w || 4) + '" stroke-linejoin="round"' + (o.at || '') + '/>'; }
  // an arc from angle a, turning s degrees counterclockwise (s < 0: clockwise)
  function arcPath(cx, cy, r, a, s) {
    var A = pol(cx, cy, r, a), B = pol(cx, cy, r, a + s);
    return 'M' + f1(A[0]) + ',' + f1(A[1]) + ' A' + r + ',' + r + ' 0 ' + (Math.abs(s) > 180 ? 1 : 0) + ' ' + (s > 0 ? 0 : 1) + ' ' + f1(B[0]) + ',' + f1(B[1]);
  }
  function arc(cx, cy, r, a, s, o) { o = o || {}; return '<path d="' + arcPath(cx, cy, r, a, s) + '" fill="none" stroke="' + (o.c || BLUE) + '" stroke-width="' + (o.w || 4) + '"' + (o.dash ? ' stroke-dasharray="' + o.dash + '"' : '') + ' stroke-linecap="round"' + (o.at || '') + '/>'; }
  function sector(cx, cy, r, a, s, fill) { return '<path d="' + arcPath(cx, cy, r, a, s) + ' L' + f1(cx) + ',' + f1(cy) + ' Z" fill="' + fill + '"/>'; }
  function corner(cx, cy, a, s, c) { var A = pol(cx, cy, s, a), B = pol(cx, cy, s * Math.SQRT2, a + 45), C = pol(cx, cy, s, a + 90); return '<polyline data-right="1" points="' + pts([A, B, C]) + '" fill="none" stroke="' + (c || BLUE) + '" stroke-width="3.5"/>'; }
  // an arrow: a line from p to q with a solid head at q
  function arrow(p, q, o) {
    o = o || {}; var h = o.h || 16, d = Math.atan2(q[1] - p[1], q[0] - p[0]), b = [q[0] - h * Math.cos(d), q[1] - h * Math.sin(d)], n = [-Math.sin(d) * h * 0.55, Math.cos(d) * h * 0.55];
    return line(p, b, { c: o.c, w: o.w || 5, cap: 'butt', at: o.at }) + '<polygon points="' + pts([q, [b[0] + n[0], b[1] + n[1]], [b[0] - n[0], b[1] - n[1]]]) + '" fill="' + (o.c || INK) + '"/>';
  }
  // the red pencil loop on the key's picture
  function loop(x, y, w, h) { return '<rect data-key="1" x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(h) + '" rx="' + f1(Math.min(w, h) * 0.32) + '" fill="none" stroke="#d62828" stroke-width="5"/>'; }
  function addTo(svg, body) { return svg.replace(/<\/svg>$/, body + '</svg>'); }
  // cells side by side (2 to 6), each drawn by its own function in a w x h box, with a letter over it (none in PK):
  // the student circles in the picture. Returns { pic, key(list of right cells) }
  function cells(list, o) {
    var n = list.length, w = o.w || 120, h = o.h || 120, gap = o.gap == null ? 16 : o.gap, top = o.letters ? 34 : 8, per = o.per || (n > 5 ? 3 : n), body = '', at = [];
    list.forEach(function (d, i) {
      var x = 8 + (i % per) * (w + gap), y = Math.floor(i / per) * (h + top + 8);
      at.push([x - 5, y + 2, w + 10, h + top + 2]);
      if (o.letters) body += txt(x + w / 2, y + 26, 'ABCDEF'[i], { tool: 1, s: 25 });
      body += '<g data-cell="' + i + '" transform="translate(' + f1(x) + ',' + f1(y + top) + ')">' + d + '</g>';
    });
    var W = 16 + per * w + (per - 1) * gap, H = Math.ceil(n / per) * (h + top + 8) + 2, pic = svgWrap(W, H, body, o.label);
    return { pic: pic, key: function (ix) { return addTo(pic, ix.map(function (i) { return loop.apply(null, at[i]); }).join('')); } };
  }
  var PLACE_N = { 2: ['left', 'right'], 3: ['left', 'middle', 'right'], 4: ['1st', '2nd', '3rd', '4th'], 5: ['1st', '2nd', '3rd', '4th', '5th'], 6: ['1st', '2nd', '3rd', '4th', '5th', '6th'] };
  // the choices for a "circle it in the picture" problem. right: the list of right cells. One right: every cell is a
  // choice. More: the right set and 3 other sets of the same kind ("A and C"), so exactly one answer is right.
  function setName(ix, names) { var t = ix.map(function (i) { return names[i]; }); return t.length === 1 ? t[0] : t.slice(0, -1).join(', ') + ' and ' + t[t.length - 1]; }
  function pictureChoices(n, right, names, why, whySet) {
    if (right.length === 1 && n <= 4) return { style: 'picture', items: names, right: right[0], why: names.map(function (x, i) { return i === right[0] ? '' : why[i]; }) };
    var sets = [right], ws = [''], m = right.length;
    for (var i = 0; i < n && sets.length < 4; i++) {
      var s;
      if (right.indexOf(i) >= 0) { if (m < 2) continue; s = right.filter(function (x) { return x !== i; }); ws.push('missed ' + names[i]); } else { s = right.concat([i]).sort(); ws.push(names[i] + ' does not fit, ' + (why[i] || 'look again')); }
      sets.push(s);
    }
    var items = sets.map(function (x) { return setName(x, names); });
    return { style: 'picture', items: items, right: 0, why: whySet ? items.map(function (x, i) { return i ? whySet : ''; }) : ws };
  }
  function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
  function an(w) { return (/^[aeio]/.test(w) ? 'an ' : 'a ') + w; }
  // a type: every level keeps the type's own order, easy to hard
  function reg(name, def) { def.ownOrder = 'all'; if (!def.defaults) { def.defaults = {}; def.grades.forEach(function (g) { def.defaults[g] = 1; }); } Regen.register(name, def); }
  function tryPick(what, f) { for (var i = 0; i < 800; i++) { var v = f(); if (v) return v; } throw new Error(what + ': no problem found'); }
  var LET = ['a', 'b', 'c', 'x', 'y', 'n', 'm'];
  function yesNo(yes, whyWrong) { return { style: 'circle', items: ['Yes', 'No'], right: yes ? 0 : 1, why: yes ? ['', whyWrong] : [whyWrong, ''] }; }
  function trueFalse(t, whyWrong) { return { style: 'circle', items: ['True', 'False'], right: t ? 0 : 1, why: t ? ['', whyWrong] : [whyWrong, ''] }; }
  // choices in the lesson's own look: a lettered list, or words to circle
  function words(P, items, right, why) { return P.form === 'list' && items.length <= 4 ? { items: items, right: right, why: why } : { style: 'circle', items: items, right: right, why: why }; }
  Regen.geoKit = { INK: INK, RED: RED, BLUE: BLUE, PASTEL: PASTEL, BOLD: BOLD, f1: f1, rad: rad, pol: pol, line: line, txt: txt, dot: dot, pts: pts, poly: poly, arc: arc, sector: sector, corner: corner, arrow: arrow, loop: loop,
    addTo: addTo, cells: cells, PLACE_N: PLACE_N, setName: setName, pictureChoices: pictureChoices, cap: cap, an: an, reg: reg, tryPick: tryPick, yesNo: yesNo, trueFalse: trueFalse, words: words, angleCell: angleCell };

  // ================================================================ geo_angle: the missing angle
  // params: k line | right | point | part | whole; sq (a line problem with a marked right angle); fr 'calc' (the
  // calculation is written); tf (a claim, True or False); q ('?' for the unknown, no letter)
  var TOT = { line: 180, right: 90, point: 360 };
  function roundness(ns) { return ns.every(function (x) { return x % 10 === 0; }) ? 0 : ns.every(function (x) { return x % 5 === 0; }) ? 1 : 2; }
  function angleTiers(P) {
    if (P.sq) return [{ n: 1, u: 10 }, { n: 1, u: 5 }, { n: 1, u: 1 }];
    var two = [{ n: 1, u: 10 }, { n: 1, u: 5 }, { n: 1, u: 1 }, { n: 2, u: 5 }, { n: 2, u: 1 }];
    if (P.k === 'whole') return [{ n: 2, u: 10 }, { n: 2, u: 5 }, { n: 2, u: 1 }, { n: 3, u: 5 }, { n: 3, u: 1 }];
    if (P.k === 'part') return [{ n: 1, u: 10 }, { n: 1, u: 5 }, { n: 1, u: 1 }];
    if (P.k === 'right') return [{ n: 1, u: 10 }, { n: 1, u: 5 }, { n: 1, u: 1 }, { n: 2, u: 1 }];
    return two;
  }
  function calcText(v) {
    if (v.k === 'whole') return v.g.map(function (x) { return x + '°'; }).join(' + ');
    return v.tot + '°' + (v.sq ? ' − 90°' : '') + v.g.map(function (x) { return ' − ' + x + '°'; }).join('');
  }
  reg('geo_angle', {
    label: 'Find the missing angle', grades: ['G4', 'G5'],
    tiers: angleTiers,
    pick: function (r, t, P) {
      var k = P.k || 'line', U = P.q ? '?' : P.L || pick(r, LET);
      return tryPick('geo_angle', function () {
        var tot = TOT[k] || 0, g = [], i, lo = k === 'right' && t.n > 1 ? 15 : k === 'point' ? 45 : 25;
        if (k === 'part') tot = Math.round(ri(r, 40, 170) / t.u) * t.u;
        var room = k === 'whole' ? 170 : tot - (P.sq ? 90 : 0);
        for (i = 0; i < t.n; i++) g.push(Math.round(ri(r, lo, Math.max(lo, room - lo)) / t.u) * t.u);
        var all = k === 'part' ? g.concat([tot]) : g;
        if (roundness(all) !== (t.u === 10 ? 0 : t.u === 5 ? 1 : 2)) return null;
        var s = g.reduce(function (a, b) { return a + b; }, 0), a = k === 'whole' ? s : room - s;
        if (a < (k === 'whole' ? 40 : lo) || a > 300 || (k === 'whole' && a > 170)) return null;
        if (g.concat([90, 180, 360, tot]).indexOf(a) >= 0 || (g.length > 1 && g[0] === g[1])) return null;
        return { k: k, g: g, tot: tot, a: a, L: U, at: k === 'whole' ? 0 : ri(r, 0, g.length), sq: P.sq ? 1 : 0, c: ri(r, 0, 5), turn: k === 'point' ? ri(r, 0, 7) * 45 : 0, claim: P.tf ? ri(r, 0, 1) : 0, flip: ri(r, 0, 1) };
      });
    },
    build: function (v, P) {
      var L = v.L, un = L === '?' ? '' : L + ' = ', whole = v.k === 'whole', parts = v.g.map(function (x) { return { s: x, t: x + '°' }; });
      if (v.sq) parts.splice(v.flip ? 0 : parts.length, 0, { s: 90, sq: 1 });
      if (!whole) parts.splice(v.sq ? (v.at ? parts.length : 0) : v.at, 0, { s: v.a, t: L, un: 1 });
      var body = '', W = 460, Hh = 236, cx = 230, cy = 212, R = 100, a0 = 0, lab = 96, sum = 0, H = Hh;
      if (v.k === 'right') { W = 300; H = 300; cx = 46; cy = 262; R = 120; lab = 142; }
      if (v.k === 'point') { W = H = 340; cx = cy = 170; R = 146; lab = 92; a0 = v.turn; }
      parts.forEach(function (p, i) { body += sector(cx, cy, R, a0 + sum, p.s, PASTEL[(v.c + i) % 6]); sum += p.s; });
      sum = 0;
      var arms = [], arcs = '';
      parts.forEach(function (p, i) {
        var a = a0 + sum, m = a + p.s / 2, r = lab;
        arms.push(a);
        if (p.sq) body += corner(cx, cy, a, 26);
        else { arcs += '<path d="' + arcPath(cx, cy, v.k === 'point' ? 40 : 52, a, p.s) + '" fill="none" stroke="' + (p.un ? RED : BLUE) + '" stroke-width="4"/>'; }
        if (p.s < 32 && v.k !== 'point') r = lab + 26;
        if (p.t) { var q = pol(cx, cy, r, m); body += txt(q[0], q[1] + 11, p.t, { s: p.un ? 36 : 30, c: p.un ? RED : INK }); }
        sum += p.s;
      });
      if (v.k !== 'point') arms.push(a0 + sum);
      var len = v.k === 'point' ? 146 : v.k === 'right' ? 226 : 200;
      body += arcs + arms.map(function (a, i) { return line([cx, cy], pol(cx, cy, (v.k === 'part' || whole) && i && i < arms.length - 1 ? 142 : len, a), { w: 5, at: ' data-arm="1"' }); }).join('') + dot([cx, cy], 6);
      if (v.k === 'right') body += corner(cx, cy, 0, 20);
      if (v.k === 'part' || whole) {
        body += arc(cx, cy, 160, 0, sum, { dash: '9 7', c: BLUE, w: 4 });
        var q = pol(cx, cy, 188, sum / 2), edge = whole ? L : v.tot + '°';
        body += txt(Math.max(34, Math.min(W - 40, q[0])), Math.max(30, q[1] + 10), edge, { s: whole ? 36 : 30, c: whole ? RED : INK, at: ' data-whole="1"' });
      }
      var pic = svgWrap(W, H, body, 'angle picture'), sumG = v.g.reduce(function (a, b) { return a + b; }, 0) + (v.sq ? 90 : 0), steps = [], calc = calcText(v), rest = whole ? '' : v.tot + '° − ' + sumG + '° = ' + v.a + '°';
      if (whole) steps = [{ text: 'The parts make the whole angle.', change: v.g.map(function (x) { return x + '°'; }).join(' and '), say: 'The parts fit together with no gap. Point to each part.' },
        { text: 'Add the parts.', change: calc + ' = ' + v.a + '°', say: 'The whole angle is ' + v.a + ' degrees.' }];
      else {
        steps.push(v.k === 'part' ? { text: 'Find the whole angle.', change: 'whole = ' + v.tot + '°', say: 'The dashed arc shows the whole angle.' } :
          { text: { line: 'Angles on a straight line add to 180°.', right: 'The parts of a right angle add to 90°.', point: 'Angles around a point add to 360°.' }[v.k], change: 'total = ' + v.tot + '°', say: { line: 'It is a straight line, so the total is 180 degrees.', right: 'The square corner shows a right angle, 90 degrees.', point: 'All the way around is a full turn, 360 degrees.' }[v.k] });
        if (v.g.length > 1 || v.sq) steps.push({ text: 'Add the angles you know.', change: (v.sq ? ['90°'] : []).concat(v.g.map(function (x) { return x + '°'; })).join(' + ') + ' = ' + sumG + '°', say: v.sq ? 'The small square means 90 degrees. Add it too.' : 'Add the known angles first.' });
        steps.push({ text: 'Subtract from the total.', change: rest, say: (L === '?' ? 'The missing angle' : 'Angle ' + L) + ' is ' + v.a + ' degrees.' });
      }
      var wrong = whole ? Math.abs(v.g[0] - v.g[1]) : v.k === 'line' && !v.sq ? 360 - sumG : v.sq ? 180 - (sumG - 90) : v.k === 'part' || v.k === 'right' ? (v.k === 'right' ? 180 - sumG : v.tot + sumG) : sumG;
      var mistake = wrong + '°: ' + (whole ? 'subtracted, not added.' : v.k === 'line' && !v.sq ? 'used 360°, but a straight line is 180°.' : v.sq ? 'forgot the right angle, 90°.' : v.k === 'right' ? 'used 180°, but a right angle is 90°.' : v.k === 'part' ? 'added, not subtracted.' : 'added the angles, but did not subtract from 360°.');
      if (P.tf) {
        var shown = v.claim ? v.a : wrong;
        steps[steps.length - 1].change += '. ' + (v.claim ? 'True' : 'False');
        return { prompt: 'Tiny says: “' + (L === '?' ? 'The missing angle' : 'Angle ' + L) + ' is ' + shown + '°.” Circle True or False.', picture: pic, ans: ['1'], steps: steps, mistake: mistake, choices: trueFalse(v.claim, 'the angle is ' + v.a + '°'), meta: { L: L, k: v.k, max: v.tot || v.a } };
      }
      return { prompt: L === '?' ? (whole ? 'Find the whole angle.' : 'Find the missing angle.') : 'Find angle ' + L + '.', picture: pic, frame: P.fr === 'calc' ? un + calc + ' = []°' : un + '[]°', ans: [String(v.a)], steps: steps, mistake: mistake,
        meta: { format: 'number', L: L, k: v.k, w: v.tot, max: v.tot || v.a } };
    }
  });

  // ================================================================ geo_equal: equal angles
  reg('geo_equal', {
    label: 'Equal angles', grades: ['G4', 'G5'],
    tiers: function (P) { var k = P.k || 'line'; return k === 'right' ? [{ ns: [2] }, { ns: [3] }, { ns: [5, 6] }] : k === 'point' ? [{ ns: [3, 4] }, { ns: [5, 6] }, { ns: [8, 9, 10, 12] }] : [{ ns: [2, 3] }, { ns: [4, 5, 6] }, { ns: [9, 10, 12] }]; },
    pick: function (r, t, P) { return { k: P.k || 'line', n: pick(r, t.ns), L: P.L || pick(r, LET), c: ri(r, 0, 5), turn: ri(r, 0, 5) * 15 }; },
    build: function (v, P) {
      var T = TOT[v.k], a = T / v.n, W = 460, H = 236, cx = 230, cy = 212, R = 130, len = 200, a0 = 0, body = '', i, q;
      if (v.k === 'right') { W = H = 300; cx = 46; cy = 262; R = 150; len = 226; }
      if (v.k === 'point') { W = H = 340; cx = cy = 170; R = 146; len = 146; a0 = v.turn; }
      for (i = 0; i < v.n; i++) body += sector(cx, cy, R, a0 + i * a, a, PASTEL[v.c]);
      for (i = 0; i < v.n; i++) { q = pol(cx, cy, R * (a < 40 ? 0.82 : 0.64), a0 + (i + 0.5) * a); body += txt(q[0], q[1] + 9, v.L, { s: a < 25 ? 24 : 32, c: RED }); }
      for (i = 0; i < v.n + (v.k === 'point' ? 0 : 1); i++) body += line([cx, cy], pol(cx, cy, len, a0 + i * a), { w: 5, at: ' data-arm="1"' });
      if (v.k === 'right') body += corner(cx, cy, 0, 20);
      var nm = { line: 'straight line', right: 'right angle', point: 'full turn' }[v.k];
      return { prompt: 'The ' + v.n + ' angles are equal. Find angle ' + v.L + '.', picture: svgWrap(W, H, body + dot([cx, cy], 6), 'equal angles picture'), frame: P.fr === 'calc' ? v.L + ' = ' + T + '° ÷ ' + v.n + ' = []°' : v.L + ' = []°', ans: [String(a)],
        steps: [{ text: 'Find the total.', change: 'a ' + nm + ' = ' + T + '°', say: 'The angles make a ' + nm + ', ' + T + ' degrees.' }, { text: 'Count the equal angles.', change: v.n + ' equal angles', say: 'The angles are all the same size.' },
          { text: 'Share the total equally.', change: T + '° ÷ ' + v.n + ' = ' + a + '°', say: 'Each angle is ' + a + ' degrees.' }],
        mistake: (T - v.n) + '°: subtracted, but the total is shared equally.', meta: { format: 'number', L: v.L, n: v.n, max: T } };
    }
  });

  // ================================================================ one angle in a cell or a card
  // d degrees; b: the direction of the first arm; len: arm length. sq: a right angle gets its square (or no mark)
  function angleBody(cx, cy, d, b, len, o) {
    o = o || {}; var r = Math.min(46, len * 0.34), A = pol(cx, cy, len, b), B = pol(cx, cy, o.len2 || len, b + d);
    return (d === 90 && !o.nosq ? corner(cx, cy, b, r * 0.62) : arc(cx, cy, Math.round(r), b, d, { w: 4 })) + line([cx, cy], A, { w: 5, at: ' data-arm="1"' }) + line([cx, cy], B, { w: 5, at: ' data-arm="2"' }) + dot([cx, cy], 5);
  }
  // the angle centered in a w x h box
  function fitAngle(d, b, w, h, o) {
    var len = Math.min(w, h) * 0.8, A, B, box, P;
    for (; len > 10; len -= 2) {
      A = pol(0, 0, len, b); B = pol(0, 0, len, b + d); P = [[0, 0], A, B]; if (d > 180) { var r = len * 0.34; P.push([-r, -r], [r, r]); }
      var xs = P.map(function (p) { return p[0]; }), ys = P.map(function (p) { return p[1]; });
      box = [Math.min.apply(null, xs), Math.min.apply(null, ys), Math.max.apply(null, xs), Math.max.apply(null, ys)];
      if (box[2] - box[0] <= w - 14 && box[3] - box[1] <= h - 14) break;
    }
    return angleBody(w / 2 - (box[0] + box[2]) / 2, h / 2 - (box[1] + box[3]) / 2, d, b, len, o);
  }
  function angleCell(d, b, w, h) { return fitAngle(d, b, w || 120, h || 120, { nosq: 1 }); }
  var kindOf = function (d) { return d < 90 ? 'acute' : d === 90 ? 'right' : d < 180 ? 'obtuse' : 'reflex'; };
  var SAYK = { acute: 'An acute angle is less than 90 degrees.', right: 'A right angle is exactly 90 degrees, a square corner.', obtuse: 'An obtuse angle is more than 90 and less than 180 degrees.', reflex: 'A reflex angle is more than 180 degrees.' };
  var RULEK = { acute: 'less than 90°', right: '90°', obtuse: 'between 90° and 180°', reflex: 'more than 180°' };
  // an angle of a level: 0 clear, one arm flat; 1 turned; 2 turned and close to 90° (or 180°)
  function pickAngle(r, lv, kind) {
    var d;
    if (kind === 'right') d = 90;
    else if (kind === 'acute') d = lv === 2 ? ri(r, 80, 85) : ri(r, 5, 13) * 5;
    else if (kind === 'obtuse') d = lv === 2 ? ri(r, 95, 100) : ri(r, 23, 31) * 5;
    else d = lv === 2 ? ri(r, 190, 197) : ri(r, 42, 62) * 5;
    return { d: d, b: lv === 0 ? 0 : tryPick('arm', function () { var b = ri(r, 1, 23) * 15; return b % 90 && (b + d) % 90 && b; }) };
  }

  // ================================================================ geo_anglename
  // params: ask name | right (Is this a right angle?) | acute | cmp (less or greater than a right angle); src pic | deg;
  // set 3 (acute right obtuse), 4 (and reflex), 2 (acute, obtuse), 'r' (acute obtuse reflex); form list
  reg('geo_anglename', {
    label: 'Name the angle', grades: ['G2', 'G3', 'G4', 'G5'],
    tiers: function () { return [{ lv: 0 }, { lv: 1 }, { lv: 2 }]; },
    pick: function (r, t, P) {
      var set = P.ask === 'right' ? ['acute', 'right', 'right', 'obtuse'] : P.ask ? ['acute', 'obtuse'] : { 2: ['acute', 'obtuse'], 3: ['acute', 'right', 'obtuse'], 4: ['acute', 'right', 'obtuse', 'reflex'], r: ['acute', 'obtuse', 'reflex'] }[P.set || 3];
      if (t.lv && P.src === 'deg') set = set.filter(function (k) { return k !== 'right'; });
      var k = pick(r, set), a = pickAngle(r, t.lv, k);
      if (P.src === 'deg') a.d = k === 'right' ? 90 : k === 'acute' ? (t.lv === 0 ? ri(r, 1, 7) * 10 : t.lv === 1 ? tryPick('d', function () { var x = ri(r, 11, 78); return x % 10 && x; }) : ri(r, 86, 89)) :
        k === 'obtuse' ? (t.lv === 0 ? ri(r, 11, 16) * 10 : t.lv === 1 ? tryPick('d', function () { var x = ri(r, 102, 168); return x % 10 && x; }) : pick(r, [91, 92, 93, 94, 176, 177, 178, 179])) : (t.lv === 0 ? ri(r, 20, 34) * 10 : t.lv === 1 ? tryPick('d', function () { var x = ri(r, 192, 347); return x % 10 && x; }) : ri(r, 181, 184));
      return { d: a.d, b: a.b };
    },
    build: function (v, P) {
      var k = kindOf(v.d), deg = P.src === 'deg', pic = deg ? '' : svgWrap(300, 210, fitAngle(v.d, v.b, 300, 210, { nosq: 1 }), 'angle'), items, right, why, prompt, last;
      if (P.ask === 'right') {
        items = ['Yes', 'No']; right = k === 'right' ? 0 : 1; why = k === 'right' ? ['', 'the square corner fits, also when it is turned'] : ['the angle is ' + (k === 'acute' ? 'smaller' : 'bigger') + ' than a square corner', ''];
        prompt = 'Is this a right angle? Circle Yes or No.'; last = k === 'right' ? 'It fits: Yes' : (k === 'acute' ? 'smaller' : 'bigger') + ' than a right angle: No';
      } else if (P.ask === 'acute') {
        items = ['Yes', 'No']; right = k === 'acute' ? 0 : 1; why = right ? ['the angle is bigger than a right angle', ''] : ['', 'the angle is smaller than a right angle'];
        prompt = 'Is this angle acute? Circle Yes or No.'; last = right ? 'bigger than a right angle: No' : 'smaller than a right angle: Yes';
      } else if (P.ask === 'cmp') {
        items = ['less than', 'greater than']; right = k === 'acute' ? 0 : 1; why = right ? ['it opens wider than a square corner', ''] : ['', 'a square corner opens wider'];
        prompt = 'Compare with a right angle. Circle the words.'; last = 'The angle is ' + items[right] + ' a right angle.';
      } else {
        items = { 2: ['acute', 'obtuse'], 3: ['acute', 'right', 'obtuse'], 4: ['acute', 'right', 'obtuse', 'reflex'], r: ['acute', 'obtuse', 'reflex'] }[P.set || 3];
        right = items.indexOf(k); why = items.map(function (x) { return x === k ? '' : 'this angle is ' + (x === 'right' ? 'not exactly 90°' : 'not ' + RULEK[x]); });
        prompt = deg ? 'An angle measures ' + v.d + '°. Circle its type.' : 'Circle the name of the angle.'; last = (deg ? v.d + '° is ' : '') + RULEK[k] + ': ' + k;
      }
      var out = { prompt: prompt, picture: pic, ans: ['1'], choices: words(P, items, right, why),
        steps: [deg ? { text: 'Compare the number with 90° and 180°.', change: v.d + '° and 90°', say: '90 degrees is a right angle. 180 degrees is a straight line.' } : { text: 'Hold a square corner on the angle.', change: 'compare with a right angle', say: 'Use the corner of a page. Turn it to fit one arm.' },
          { text: k === 'right' ? 'The arms match the corner.' : k === 'acute' ? 'It is smaller than a right angle.' : k === 'obtuse' ? 'It is bigger than a right angle.' : 'It is bigger than a straight line.', change: last, say: SAYK[k] }],
        mistake: 'The length of the arms does not change the angle.', meta: { d: v.d, max: 0 } };
      if (deg) out.meta.max = v.d;
      return out;
    }
  });

  // ================================================================ geo_measure: read the protractor
  // params: typ (also circle the type of angle), step 5
  function protractor(d, flip, o) {
    var cx = 240, cy = 236, R = 200, b = '<path d="M' + (cx - R) + ',' + cy + ' A' + R + ',' + R + ' 0 0 1 ' + (cx + R) + ',' + cy + ' Z" fill="#eef5fb" stroke="#5b6b7a" stroke-width="2.5"/>', i, p;
    for (i = 0; i <= 180; i += o.fine ? 1 : 5) b += line(pol(cx, cy, R, i), pol(cx, cy, R - (i % 10 === 0 ? 16 : i % 5 === 0 ? 11 : 7), i), { c: '#33424f', w: i % 10 === 0 ? 2 : 1.1, cap: 'butt' });
    for (i = 0; i <= 180; i += 10) { p = pol(cx, cy, R - 29, i); b += txt(p[0], p[1] + 5, 180 - i, { tool: 1, s: 14, n: 1, c: '#33424f' }); p = pol(cx, cy, R - 52, i); b += txt(p[0], p[1] + 5, i, { tool: 1, s: 14, n: 1, c: BLUE }); }
    var base = flip ? 180 : 0, arm = flip ? 180 - d : d;
    b += arc(cx, cy, 62, base, flip ? -d : d, { c: RED, w: 4 }) + line([cx, cy], pol(cx, cy, 214, base), { c: INK, w: 5, at: ' data-arm="1"' }) + line([cx, cy], pol(cx, cy, 226, arm), { c: INK, w: 5, at: ' data-arm="2"' }) + dot([cx, cy], 6, INK);
    return svgWrap(480, 256, b, 'protractor');
  }
  reg('geo_measure', {
    label: 'Measure the angle', grades: ['G4', 'G5'],
    tiers: function () { return [{ u: 10 }, { u: 5 }, { u: 1 }]; },
    pick: function (r, t, P) { return tryPick('geo_measure', function () { var d = ri(r, 20, 160); if (Math.abs(d - 90) < 4 || (t.u === 10 ? d % 10 : t.u === 5 ? d % 10 !== 5 : d % 5 === 0)) return null; return { d: d, flip: ri(r, 0, 1), claim: P.tf ? ri(r, 0, 1) : 0 }; }); },
    build: function (v, P) {
      var pic = protractor(v.d, v.flip, { fine: v.d % 5 !== 0 }), k = kindOf(v.d), other = 180 - v.d;
      var steps = [{ text: 'Find the 0 on the flat arm.', change: 'start at 0 on the ' + (v.flip ? 'left' : 'right'), say: 'Use the scale that starts at 0 on the arm that lies flat.' },
        { text: 'Is the angle acute or obtuse?', change: k + ', ' + RULEK[k], say: SAYK[k] }, { text: 'Read that scale at the other arm.', change: v.d + '°', say: 'The angle is ' + v.d + ' degrees.' }], mk = other + '°: read the wrong scale.';
      if (P.tf) {
        var sh = v.claim ? v.d : other;
        steps[2].change += v.claim ? ': True' : ', not ' + other + '°: False';
        return { prompt: 'Tiny says: “This angle is ' + sh + '°.” Circle True or False.', picture: pic, ans: ['1'], steps: steps, mistake: mk, choices: trueFalse(v.claim, 'the angle is ' + v.d + '°'), meta: { max: 180 } };
      }
      var out = { prompt: P.typ ? 'Measure the angle. Then circle its type.' : 'Measure the angle.', picture: pic, frame: P.typ ? '[]°' : 'The angle is []°.', ans: [String(v.d)], steps: steps, mistake: mk, meta: { format: 'number', max: 180 } };
      if (P.typ) out.choices = { style: 'circle', boxes: true, items: ['acute', 'right', 'obtuse'], right: k === 'acute' ? 0 : 2, why: ['less than 90°', 'exactly 90°', 'more than 90°'] };
      return out;
    }
  });

  // ================================================================ geo_estimate
  reg('geo_estimate', {
    label: 'Estimate the angle', grades: ['G4', 'G5'],
    tiers: function () { return [{ gap: 60 }, { gap: 40 }, { gap: 20 }]; },
    pick: function (r, t) {
      return tryPick('geo_estimate', function () {
        var c = ri(r, 1, 17) * 10, o = [c - 2 * t.gap, c - t.gap, c, c + t.gap, c + 2 * t.gap], i = ri(r, 0, 2), it = o.slice(i, i + 3);
        if (it[0] < 10 || it[2] > 170) return null;
        var d = c + ri(r, -3, 3); if (d < 12 || d > 170) return null;
        return { d: d, items: it, right: 2 - i, b: pick(r, [0, 0, 15, 30, 345]) };
      });
    },
    build: function (v, P) {
      var c = v.items[v.right], k = c < 90 ? 'smaller than' : c > 90 ? 'bigger than' : 'about the same as';
      return { prompt: 'Circle the best estimate.', picture: svgWrap(320, 210, fitAngle(v.d, v.b, 320, 210, { nosq: 1 }), 'angle'), ans: ['1'], choices: { items: v.items.map(function (x) { return x + '°'; }), right: v.right, why: v.items.map(function (x) { return x < c ? 'too small' : x > c ? 'too big' : ''; }) },
        steps: [{ text: 'Compare with a right angle, 90°.', change: k + ' 90°', say: 'Picture a square corner on the angle.' }, { text: 'Compare with half a right angle or a line.', change: c < 90 ? 'half of 90° is 45°' : 'a straight line is 180°', say: 'Use 45 degrees and 180 degrees to help.' }, { text: 'Circle the closest size.', change: 'about ' + c + '°', say: 'The best estimate is ' + c + ' degrees.' }],
        mistake: v.items[v.right === 0 ? 1 : 0] + '°: did not compare with 90°.', meta: { max: 180 } };
    }
  });

  // ================================================================ geo_drawangle (teacher check)
  reg('geo_drawangle', {
    label: 'Draw an angle', grades: ['G4', 'G5'],
    tiers: function () { return [{ u: 10 }, { u: 5 }, { u: 1 }]; },
    pick: function (r, t) { return tryPick('geo_drawangle', function () { var d = ri(r, 20, 160); return !(Math.abs(d - 90) < 4 || (t.u === 10 ? d % 10 : t.u === 5 ? d % 10 !== 5 : d % 5 === 0)) && { d: d, flip: ri(r, 0, 1) }; }); },
    build: function (v, P) {
      var V = [v.flip ? 300 : 160, 204], b = v.flip ? 180 : 0, a = v.flip ? 180 - v.d : v.d, body = line(V, pol(V[0], V[1], 150, b), { w: 5, at: ' data-arm="1"' }) + dot(V, 7, RED), pic = svgWrap(460, 226, body, 'a line and a point'), k = kindOf(v.d);
      return { prompt: 'Draw ' + (/^(8|11$|18)/.test(String(v.d)) ? 'an ' : 'a ') + v.d + '° angle. The vertex is the red dot.', picture: pic, ans: [], 
        steps: [{ text: 'Put the protractor center on the red dot.', change: 'line up 0 with the line', say: 'The line must point to 0.' }, { text: 'Count up from that 0.', change: k + ', ' + RULEK[k], say: SAYK[k] + ' Use the scale that starts at 0 on the line.' }, { text: 'Make a mark. Join it to the dot.', change: (/^(8|11$|18)/.test(String(v.d)) ? 'an ' : 'a ') + v.d + '° angle', say: 'Use a ruler to draw the second arm.' }],
        mistake: (180 - v.d) + '° angle: used the wrong scale.',
        meta: { check: 'teacher', d: v.d, answerText: (/^(8|11$|18)/.test(String(v.d)) ? 'an ' : 'a ') + v.d + '° angle', checkNote: 'Teacher check: the angle is ' + v.d + '° (2° more or less is fine).', max: 180,
          keyPicture: addTo(pic, line(V, pol(V[0], V[1], 150, a), { c: RED, w: 5, at: ' data-arm="2"' }) + arc(V[0], V[1], 44, b, v.flip ? -v.d : v.d, { c: RED })) } };
    }
  });

  // ================================================================ turns
  var DIRS = ['north', 'east', 'south', 'west'], LETTER = ['N', 'E', 'S', 'W'], QN = { 1: 'quarter', 2: 'half', 3: 'three-quarter', 4: 'full' };
  function compass(from, o) {   // from: 0 N, 1 E ... ; o.to: the end arrow and the turn's arc
    var c = 130, b = '<circle cx="130" cy="130" r="92" fill="#fff" stroke="#8a96a3" stroke-width="2.5" stroke-dasharray="7 6"/>';
    LETTER.forEach(function (l, i) { var p = pol(c, c, 112, 90 - 90 * i); b += txt(p[0], p[1] + 10, l, { tool: 1, s: 28 }); });
    b += arrow([c, c], pol(c, c, 84, 90 - 90 * from), { c: o && o.to != null ? '#8a96a3' : RED, w: 8, h: 24, at: ' data-hand="start"' });
    if (o && o.to != null) b += turnArc(c, c, 40, 90 - 90 * from, -90 * o.q) + (o.q === 4 ? '' : arrow([c, c], pol(c, c, 84, 90 - 90 * o.to), { c: RED, w: 8, h: 24, at: ' data-hand="end"' }));
    return b + dot([c, c], 6);
  }
  function turnArc(cx, cy, r, a, s) {   // the orange arc of a turn (s < 0: clockwise), with its head
    var end = s > 0 ? s - 14 : s + 14, big = Math.abs(end) > 180, A = pol(cx, cy, r, a), M = pol(cx, cy, r, a + end / 2), B = pol(cx, cy, r, a + end), sw = s > 0 ? 0 : 1, C = pol(cx, cy, r, a + s), n = pol(0, 0, 9, a + end), u = [cx + (r + 11) * Math.cos(rad(a + end)), cy - (r + 11) * Math.sin(rad(a + end))], w = [cx + (r - 11) * Math.cos(rad(a + end)), cy - (r - 11) * Math.sin(rad(a + end))];
    return '<path data-turn="1" d="M' + f1(A[0]) + ',' + f1(A[1]) + ' A' + r + ',' + r + ' 0 0 ' + sw + ' ' + f1(M[0]) + ',' + f1(M[1]) + ' A' + r + ',' + r + ' 0 0 ' + sw + ' ' + f1(B[0]) + ',' + f1(B[1]) + '" fill="none" stroke="#f28c28" stroke-width="5"/><polygon points="' + pts([C, u, w]) + '" fill="#f28c28"/>';
  }
  function clockFace(h1, h2) {   // the minute hand turns from h1 to h2 (clockwise)
    var c = 130, b = '<circle cx="130" cy="130" r="118" fill="#fff" stroke="#222" stroke-width="4"/>', i, p;
    for (i = 1; i <= 12; i++) { p = pol(c, c, 97, 90 - 30 * i); b += txt(p[0], p[1] + 9, i, { tool: 1, s: 24 }); }
    var s = ((h2 - h1 + 12) % 12 || 12) * 30;
    return b + turnArc(c, c, 38, 90 - 30 * h1, -s) + line([c, c], pol(c, c, 78, 90 - 30 * h1), { c: '#8a96a3', w: 7, at: ' data-hand="start"' }) + (s === 360 ? '' : line([c, c], pol(c, c, 78, 90 - 30 * h2), { c: BLUE, w: 7, at: ' data-hand="end"' })) + dot([c, c], 7);
  }
  var FACT = { 1: ['A quarter turn', '1 right angle', 'A square corner', '1 quarter turn'], 2: ['A half turn', '2 right angles', 'A straight line', '2 quarter turns'], 3: ['A three-quarter turn', '3 right angles', '3 quarter turns'], 4: ['A full turn', '4 right angles', '4 quarter turns', '2 half turns'] };
  // params: k clock | compass | fact
  reg('geo_turndeg', {
    label: 'Turns in degrees', grades: ['G4', 'G5'],
    tiers: function (P) { return P.k === 'fact' ? [{ q: 1 }, { q: 2 }, { q: 3 }, { q: 4 }] : P.k === 'compass' ? [{ q: 1 }, { q: 2 }, { q: 3 }] : [{ q: 1 }, { q: 2 }, { q: 3 }, { q: 0 }]; },
    pick: function (r, t, P) { return { k: P.k || 'clock', q: t.q, h: t.q ? 0 : pick(r, [1, 2, 4, 5]), from: ri(r, 0, 3), w: ri(r, 0, FACT[t.q || 1].length - 1), name: pick(r, K.NAMES) }; },
    build: function (v, P) {
      var d = v.q ? v.q * 90 : v.h * 30, qs = v.q > 1 ? Array(v.q).fill('90°').join(' + ') + ' = ' : '', st, prompt, frame, pic = '', wd = v.q ? QN[v.q] : '';
      if (v.k === 'fact') { prompt = 'Write the degrees.'; frame = FACT[v.q][v.w] + ' = []°'; }
      else if (v.k === 'compass') { var to = (v.from + v.q) % 4; prompt = v.name + ' faces ' + DIRS[v.from] + '. ' + v.name + ' turns clockwise to face ' + DIRS[to] + '. How many degrees does ' + v.name + ' turn?'; frame = v.name + ' turns []°.'; pic = svgWrap(260, 260, compass(v.from, null), 'compass'); }
      else { var h1 = v.from * 3 || 12, h2 = v.q ? ((h1 + 3 * v.q - 1) % 12) + 1 : ((h1 + v.h - 1) % 12) + 1; prompt = 'The minute hand turns from ' + h1 + ' to ' + h2 + '. How many degrees does it turn?'; frame = 'It turns []°.'; pic = svgWrap(260, 260, clockFace(h1, h2), 'clock'); }
      if (v.q) st = [{ text: 'A quarter turn is a right angle: 90°.', change: 'quarter turn = 90°', say: 'A quarter turn makes a square corner.' }, { text: v.q === 1 ? 'This is 1 quarter turn.' : 'Count the quarter turns. Add 90° each time.', change: v.q === 1 ? '1 quarter turn = 90°' : qs + d + '°', say: 'A ' + wd + ' turn is ' + d + ' degrees.' }];
      else st = [{ text: 'A quarter turn is 3 numbers on the clock.', change: '90° ÷ 3 = 30°', say: 'From one number to the next is 30 degrees.' }, { text: 'Count the numbers it passes.', change: v.h + ' × 30° = ' + d + '°', say: 'It turns ' + d + ' degrees.' }];
      return { prompt: prompt, frame: frame, picture: pic, ans: [String(d)], steps: st, mistake: v.q === 1 ? '45°: that is half of a quarter turn.' : v.q ? (d - 90) + '°: missed one quarter turn.' : (v.h * 5) + '°: wrote the minutes, not the degrees.', meta: { format: 'number', max: d, n: v.name } };
    }
  });

  // which way does it face now. params: unit deg | turn; ans word (east) | letter (E) | arrow (circle the arrow, G1); who arrow | child; q0: keep the size
  reg('geo_face', {
    label: 'Turn: which way now?', grades: ['G1', 'G2', 'G3', 'G4', 'G5'],
    tiers: function () { return [{ o: [[1, 1]] }, { o: [[1, -1], [2, 1], [2, -1]] }, { o: [[3, 1], [3, -1]] }]; },
    pick: function (r, t, P) { var o = pick(r, t.o); return { q: o[0], s: o[1], from: ri(r, 0, 3), name: P.who === 'arrow' ? '' : pick(r, K.NAMES), ord: shuffle(r, [0, 1, 2, 3]) }; },
    build: function (v, P) {
      var to = (v.from + v.s * v.q + 8) % 4, back = (v.from - v.s * v.q + 8) % 4, dw = v.s > 0 ? 'clockwise' : 'counterclockwise', arr = P.ans === 'arrow', UPS = ['up', 'right', 'down', 'left'];
      var nm = function (i) { return arr ? UPS[i] : P.ans === 'letter' ? LETTER[i] : DIRS[i]; }, size = P.unit === 'deg' ? v.q * 90 + '°' : 'a ' + QN[v.q] + ' turn', who = v.name || 'The arrow';
      var prompt = arr ? 'The arrow points ' + nm(v.from) + '. It does ' + size + ' ' + dw + '. Circle the arrow after.' : v.name ? v.name + ' faces ' + nm(v.from) + '. ' + v.name + (P.unit === 'deg' ? ' turns ' : ' makes ') + size + ' ' + dw + '. Which way does ' + v.name + ' face now?' : 'The arrow faces ' + nm(v.from) + '. It makes ' + size + ' ' + dw + '. Circle where it faces now.';
      var whyOf = function (i) { return i === v.from ? 'that is the start' : i === back ? 'turned the other way' : 'turned too little or too far'; };
      var steps = [{ text: 'Find the start.', change: who + ': ' + nm(v.from), say: (v.name ? v.name + ' faces ' : 'It points ') + nm(v.from) + ' at the start.' }, { text: v.s > 0 ? 'Clockwise: the way clock hands turn.' : 'Counterclockwise: the other way from clock hands.', change: dw, say: 'Show the turn with your arm.' },
        { text: v.q === 1 ? 'Turn 1 quarter.' : 'Turn ' + v.q + ' quarters, one at a time.', change: [0, 1, 2, 3].slice(0, v.q + 1).map(function (i) { return nm((v.from + v.s * i + 8) % 4); }).join(', '), say: 'Now it faces ' + nm(to) + '.' }], mk = nm(back === to ? v.from : back) + ': turned the wrong way.';
      if (arr) {
        var one = function (i, c) { return arrow(pol(60, 60, 44, 270 - 90 * i), pol(60, 60, 48, 90 - 90 * i), { w: 10, h: 28, c: c, at: ' data-hand="' + (c === RED ? 'start' : 'opt') + '"' }); };
        var C = cells(v.ord.map(function (i) { return one(i, BLUE); }), { letters: 1, w: 120, h: 120, label: 'arrows' }), up = function (s) { return s.replace(/^<svg[^>]*>/, '').replace(/<\/svg>$/, ''); };
        var wrap = function (s) { return svgWrap(560, 330, txt(280, 24, 'Start', { s: 24 }) + '<g transform="translate(220,30)">' + one(v.from, RED) + '</g><g transform="translate(0,162)">' + up(s) + '</g>', 'arrows'); }, ri0 = v.ord.indexOf(to), L4 = ['A', 'B', 'C', 'D'];
        steps[2].change += ': ' + L4[ri0];
        return { prompt: prompt, picture: wrap(C.pic), ans: ['1'], choices: { style: 'picture', items: L4, right: ri0, why: v.ord.map(function (i) { return i === to ? '' : whyOf(i); }) }, steps: steps, mistake: mk, meta: { keyPicture: wrap(C.key([ri0])), max: 0 } };
      }
      return { prompt: prompt, picture: svgWrap(260, 260, compass(v.from, null), 'compass'), ans: ['1'], choices: { style: 'circle', items: [0, 1, 2, 3].map(nm), right: to, why: [0, 1, 2, 3].map(function (i) { return i === to ? '' : whyOf(i); }) }, steps: steps, mistake: mk, meta: { max: 0 } };
    }
  });

  // name the turn. params: look arrow (Start and End) | compass | clock; dir 1 (the choices say clockwise or
  // counterclockwise); form list | circle; two (2 choices, K)
  reg('geo_turn', {
    label: 'Name the turn', grades: ['K', 'G1', 'G2', 'G3', 'G4'],
    tiers: function (P) { return P.dir && P.look === 'clock' ? [{ q: [1], s: [1] }, { q: [2], s: [1] }, { q: [3], s: [1] }] : P.dir ? [{ q: [1, 2], s: [1] }, { q: [1, 2], s: [-1] }, { q: [3], s: [1, -1] }] : [{ q: [2, 4] }, { q: [1, 2] }, { q: [3, 1] }]; },
    pick: function (r, t, P) { return { q: pick(r, t.q), s: t.s ? pick(r, t.s) : P.look === 'clock' ? 1 : pick(r, [1, 1, -1]), from: P.look === 'arrow' || !P.look ? ri(r, 0, 3) : ri(r, 0, 3), lv: t.q.indexOf(4) >= 0 ? 0 : t.q.indexOf(3) >= 0 ? 2 : 1 }; },
    build: function (v, P) {
      var look = P.look || 'arrow', cw = v.s > 0 ? 'clockwise' : 'counterclockwise', name = QN[v.q] + ' turn' + (P.dir ? ' ' + cw : ''), items, pic, a = 90 - 90 * v.from;
      if (P.dir) items = v.q === 3 ? ['quarter turn ' + cw, 'half turn ' + cw, 'three-quarter turn ' + cw] : v.q === 1 ? ['quarter turn clockwise', 'quarter turn counterclockwise', 'half turn ' + cw] : ['quarter turn clockwise', 'quarter turn counterclockwise', 'half turn ' + cw];
      else items = P.two ? (v.lv === 0 ? ['half turn', 'full turn'] : v.lv === 1 ? ['quarter turn', 'half turn'] : ['quarter turn', 'three-quarter turn']) : v.lv === 2 ? ['quarter turn', 'half turn', 'three-quarter turn'] : ['quarter turn', 'half turn', 'full turn'];
      if (look === 'compass') pic = svgWrap(260, 260, compass(v.from, { to: (v.from + v.s * v.q + 8) % 4, q: v.s * v.q === 4 ? 4 : v.s * v.q }), 'turn on a compass');
      else if (look === 'clock') { var h1 = v.from * 3 || 12; pic = svgWrap(260, 260, clockFace(h1, ((h1 + 3 * v.q - 1) % 12) + 1), 'turn on a clock'); }
      else {
        var ar = function (cx, d, c, w) { return arrow(pol(cx, 90, 52, d + 180), pol(cx, 90, 56, d), { w: 13, h: 36, c: c, at: ' data-hand="' + w + '"' }); };
        pic = svgWrap(500, 200, ar(90, a, '#8a96a3', 'start') + ar(410, a - 90 * v.s * v.q, BLUE, 'end') + turnArc(250, 90, 46, a, -90 * v.s * v.q) + dot([250, 90], 5, '#f28c28') + txt(90, 188, 'Start', { s: 24 }) + txt(410, 188, 'End', { s: 24 }), 'a turn');
      }
      var right = items.indexOf(name);
      return { prompt: 'Circle the turn.', picture: pic, ans: ['1'], choices: words(P, items, right, items.map(function (x, i) { return i === right ? '' : /counter/.test(x) !== /counter/.test(name) && P.dir ? 'the other way' : 'the arrow turns ' + v.q + ' quarter' + (v.q > 1 ? 's' : ''); })),
        steps: [{ text: 'Follow the orange arrow with your finger.', change: P.dir ? cw : 'start to end', say: P.dir ? (v.s > 0 ? 'It turns the way clock hands turn.' : 'It turns the other way from clock hands.') : 'Start at the first arrow. Turn to the end.' }, { text: 'Count the quarter turns.', change: v.q + (v.q > 1 ? ' quarters' : ' quarter') + ': ' + name, say: v.q + (v.q > 1 ? ' quarter turns make' : ' quarter turn makes') + ' a ' + name + '.' }],
        mistake: 'Looked only at the start and the end, not at the arrow.', meta: { max: 0 } };
    }
  });

  // ================================================================ lines
  // params: (none) circle line / line segment / ray; tf "Tiny says this is a ray"
  reg('geo_linename', {
    label: 'Line, line segment or ray', grades: ['G4', 'G5'],
    tiers: function () { return [{ b: [0] }, { b: [15, 20, 30, -15, -20, -30] }, { b: [60, 70, 90, -60, -70] }]; },
    pick: function (r, t, P) { var L = shuffle(r, 'ABCDEFGHJKLMNPQRS'.split('')); return { k: ri(r, 0, 2), b: pick(r, t.b), back: ri(r, 0, 1), A: L[0], B: L[1], claim: ri(r, 0, 2) }; },
    build: function (v, P) {
      var N = ['line', 'line segment', 'ray'], c = [200, 120], up = Math.abs(v.b) > 45, len = up ? 100 : 150, A = pol(c[0], c[1], len, v.b + (v.back ? 0 : 180)), B = pol(c[0], c[1], len, v.b + (v.back ? 180 : 0)), a2 = [c[0] + (A[0] - c[0]) * 0.55, c[1] + (A[1] - c[1]) * 0.55], b2 = [c[0] + (B[0] - c[0]) * 0.55, c[1] + (B[1] - c[1]) * 0.55];
      var PA = v.k === 0 ? a2 : A, PB = v.k === 1 ? B : b2, off = up ? [24, 4] : [0, -16];
      var body = (v.k === 0 ? arrow(c, A, { h: 20 }) + arrow(c, B, { h: 20 }) : v.k === 2 ? arrow(A, B, { h: 20 }) : line(A, B, { w: 5 })) + dot(PA, 8, BLUE, ' data-end="1"') + dot(PB, 8, BLUE, ' data-end="1"') + txt(PA[0] + off[0], PA[1] + off[1], v.A, { s: 28 }) + txt(PB[0] + off[0], PB[1] + off[1], v.B, { s: 28 });
      var ends = [2, 0, 1][v.k], pic = svgWrap(400, 240, body, 'a line drawing'), say = ['A line goes on both ways.', 'A line segment stops at 2 endpoints.', 'A ray has 1 endpoint and goes on one way.'][v.k];
      var st = [{ text: 'Count the arrows.', change: ends + (ends === 1 ? ' arrow' : ' arrows'), say: 'An arrow means it goes on and on.' }, { text: ['2 arrows: it is a line.', 'No arrows: it is a line segment.', '1 arrow: it is a ray.'][v.k], change: N[v.k] + ' ' + v.A + v.B, say: say }];
      if (P.tf) { var yes = v.claim === v.k; st[1].change += yes ? ': Yes' : ', not a ' + N[v.claim] + ': No'; return { prompt: 'Tiny says this is a ' + N[v.claim] + '. Circle Yes or No.', picture: pic, ans: ['1'], choices: yesNo(yes, yes ? 'count the arrows: ' + ends : 'it is a ' + N[v.k]), steps: st, mistake: 'Did not count the arrows.', meta: { max: 0 } }; }
      return { prompt: 'Circle the name.', picture: pic, ans: ['1'], choices: words(P, N, v.k, N.map(function (x, i) { return i === v.k ? '' : ['a line has 2 arrows', 'a line segment has no arrows', 'a ray has 1 arrow'][i]; })), steps: st, mistake: 'Did not count the arrows.', meta: { max: 0 } };
    }
  });
  // params: ask par | perp; w: 'word' (parallel / not parallel) or Yes / No
  reg('geo_linepair', {
    label: 'Parallel or perpendicular', grades: ['G4', 'G5'],
    tiers: function () { return [{ lv: 0 }, { lv: 1 }, { lv: 2 }]; },
    pick: function (r, t, P) { var yes = ri(r, 0, 1), par = P.ask !== 'perp'; var b = t.lv === 0 ? pick(r, [0, 90]) : ri(r, 1, 11) * 15; if (t.lv && b === 90) b = 75; return { yes: yes, b: b, off: yes ? 0 : (t.lv === 2 ? 12 : pick(r, [25, 30, 35])) * pick(r, [1, -1]), gap: ri(r, 60, 84), sl: ri(r, -18, 18), par: par ? 1 : 0 }; },
    build: function (v, P) {
      var c = [160, 125], n = [Math.cos(rad(v.b + 90)), -Math.sin(rad(v.b + 90))], body, u = [Math.cos(rad(v.b)), -Math.sin(rad(v.b))];
      var seg = function (o, d, l) { return line(pol(o[0], o[1], l, d), pol(o[0], o[1], l, d + 180), { w: 5, c: BLUE, at: ' data-l="1"' }); };
      if (v.par) { var p1 = [c[0] + n[0] * v.gap / 2 + u[0] * v.sl, c[1] + n[1] * v.gap / 2 + u[1] * v.sl], p2 = [c[0] - n[0] * v.gap / 2, c[1] - n[1] * v.gap / 2]; body = seg(p1, v.b, 85) + seg(p2, v.b + v.off, 85); }
      else body = seg(c, v.b, 95) + seg(c, v.b + 90 + v.off, 95);
      var w = v.par ? 'parallel' : 'perpendicular', word = P.w === 'word', right = v.yes ? 0 : 1, items = word ? [w, 'not ' + w] : ['Yes', 'No'], why = v.yes ? ['', v.par ? 'the lines stay the same distance apart' : 'the lines meet at a right angle'] : [v.par ? 'the lines get closer at one end' : 'the corner is not a right angle', ''];
      return { prompt: 'Are these lines ' + w + '?', picture: svgWrap(320, 250, body, 'two lines'), ans: ['1'], choices: { style: 'circle', items: items, right: right, why: why },
        steps: [v.par ? { text: 'Look at the gap at each end.', change: v.yes ? 'the same gap' : 'the gap changes', say: 'Parallel lines stay the same distance apart.' } : { text: 'Hold a square corner where they meet.', change: v.yes ? 'the corner fits' : 'the corner does not fit', say: 'Perpendicular lines meet at a right angle.' }, { text: v.yes ? 'So they are ' + w + '.' : 'So they are not ' + w + '.', change: items[right], say: 'The answer is ' + items[right] + '.' }],
        mistake: v.par ? 'Looked only at one end of the lines.' : 'Lines that cross are not always perpendicular.', meta: { max: 0 } };
    }
  });
  Regen.geoKit.arrowAt = arrow; Regen.geoKit.turnArc = turnArc;
  if (typeof module !== 'undefined' && module.exports) module.exports = { strand: 'geometry' };
})(typeof window !== 'undefined' ? window : this);
