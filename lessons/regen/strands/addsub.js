/* Regenerate strand: Addition and Subtraction (PK4 to G4).
 * Plug-in for lessons/regen/regen.js (see handoff/regen-strands/README.md).
 * Number, picture and model problems only; word problems come later from checked banks.
 * Pictures use the site's model colors (lessons/_kit/model_colors.py, svg.py): two-color counters
 * (#e63946 red, #ffd23f yellow) in ten frames, the part-whole model (whole #fff8e1), the bar model
 * (whole #fff8e1, parts #d6ecd0), base-ten blocks and place value colors from the kit.
 * Every counted part of a picture sits in <g data-part="..."> so the checker can count it.
 */
(function (root) {
  'use strict';
  var Regen = (typeof module !== 'undefined' && module.exports) ? require('../regen.js') : root.Regen;
  var K = Regen.kit, ri = K.ri, pick = K.pick, fmt = K.fmt, svgWrap = K.svgWrap, mulberry = K.mulberry;
  var RED = '#e63946', YEL = '#ffd23f', WHOLE = '#fff8e1', PART = '#d6ecd0', NAVY = '#1F4E8C', F = 'font-family="Andika,sans-serif"';
  var MINUS = '−';
  function sym(op) { return op === '+' ? '+' : MINUS; }
  function calc(a, op, b) { return op === '+' ? a + b : a - b; }
  function nd(n) { return String(Math.abs(n)).length; }
  function story(r, P, lines) { return P.story ? pick(r, lines).replace('{name}', K.storyName(r)) : ''; }

  // ------------------------------------------------------------ pictures
  function counter(x, y, s, color) { return '<circle cx="' + x + '" cy="' + y + '" r="' + (s * 0.4).toFixed(1) + '" fill="' + color + '" stroke="#222" stroke-width="1.5"/>'; }
  function cross(x, y, s) {
    var d = s * 0.36;
    return '<g data-x="1"><line x1="' + (x - d) + '" y1="' + (y - d) + '" x2="' + (x + d) + '" y2="' + (y + d) + '" stroke="' + NAVY + '" stroke-width="4" stroke-linecap="round"/>' +
      '<line x1="' + (x + d) + '" y1="' + (y - d) + '" x2="' + (x - d) + '" y2="' + (y + d) + '" stroke="' + NAVY + '" stroke-width="4" stroke-linecap="round"/></g>';
  }
  // ten frames stacked one above the other (a narrow card keeps them big); groups = [{cells: [{c: color, x: crossed}], name}]
  function frameStack(groups, s) {
    s = s || 44;
    var gap = 18, body = '', row = 0;
    groups.forEach(function (g) {
      var nf = Math.max(1, Math.ceil(g.cells.length / 10));
      body += '<g data-part="' + g.name + '">';
      for (var f = 0; f < nf; f++, row++) {
        var y0 = row * (2 * s + gap);
        for (var i = 0; i < 10; i++) {
          var cx = (i % 5) * s, cy = y0 + Math.floor(i / 5) * s, c = g.cells[f * 10 + i];
          body += '<rect x="' + cx + '" y="' + cy + '" width="' + s + '" height="' + s + '" fill="#fff" stroke="#333" stroke-width="2"/>';
          if (c) body += counter(cx + s / 2, cy + s / 2, s, c.c) + (c.x ? cross(cx + s / 2, cy + s / 2, s) : '');
        }
      }
      body += '</g>';
    });
    return svgWrap(5 * s + 4, row * 2 * s + (row - 1) * gap + 4, '<g transform="translate(2,2)">' + body + '</g>', 'ten frame');
  }
  function frames(cells, s, name) { return frameStack([{ cells: cells, name: name || 'frames' }], s); }
  function circ(cx, cy, r, v, fill, name) {
    var fs = String(v).length <= 3 ? 26 : 21;
    return '<g data-part="' + name + '"><circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="' + fill + '" stroke="#222" stroke-width="2.2"/>' +
      '<text x="' + cx + '" y="' + (cy + fs * 0.36).toFixed(1) + '" ' + F + ' font-size="' + fs + '" font-weight="700" text-anchor="middle"' + (v === '?' ? ' fill="' + NAVY + '"' : '') + '>' + v + '</text></g>';
  }
  // part-whole model: whole on top, two parts below (svg.py part_whole)
  function partWhole(whole, p1, p2) {
    var r = 40, gap = 70, W = 4 * r + gap + 8, wx = W / 2, wy = 4 + r, py = wy + 2.6 * r, x1 = 4 + r, x2 = 4 + 3 * r + gap, body = '';
    body += '<line x1="' + wx + '" y1="' + wy + '" x2="' + x1 + '" y2="' + py + '" stroke="#222" stroke-width="2"/>';
    body += '<line x1="' + wx + '" y1="' + wy + '" x2="' + x2 + '" y2="' + py + '" stroke="#222" stroke-width="2"/>';
    body += circ(wx, wy, r, whole, WHOLE, 'whole') + circ(x1, py, r, p1, '#fff', 'part1') + circ(x2, py, r, p2, '#fff', 'part2');
    return svgWrap(W, py + r + 4, body, 'part-whole model');
  }
  // bar model: the whole bar on top, the parts below, sized by value (svg.py bar_model)
  var BAR_W = 400;
  function barModel(whole, parts, labels, wlabel) {
    var W = BAR_W, h = 72, x0 = 6, y1 = 6, y2 = y1 + h + 12, u = W / whole, body = '', x = x0; // tall bars and big labels: the card is narrow
    body += '<g data-part="whole"><rect x="' + x0 + '" y="' + y1 + '" width="' + W + '" height="' + h + '" fill="' + WHOLE + '" stroke="#222" stroke-width="2"/>' +
      '<text x="' + (x0 + W / 2) + '" y="' + (y1 + h / 2 + 10) + '" ' + F + ' font-size="30" font-weight="700" text-anchor="middle"' + (wlabel === '?' ? ' fill="' + NAVY + '"' : '') + '>' + wlabel + '</text></g>';
    parts.forEach(function (v, i) {
      var w = v * u;
      body += '<g data-part="p' + (i + 1) + '"><rect x="' + x.toFixed(2) + '" y="' + y2 + '" width="' + w.toFixed(2) + '" height="' + h + '" fill="' + PART + '" stroke="#222" stroke-width="2"/>' +
        '<text x="' + (x + w / 2).toFixed(2) + '" y="' + (y2 + h / 2 + 10) + '" ' + F + ' font-size="28" font-weight="700" text-anchor="middle"' + (labels[i] === '?' ? ' fill="' + NAVY + '"' : '') + '>' + labels[i] + '</text></g>';
      x += w;
    });
    return svgWrap(W + 12, y2 + h + 6, body, 'bar model');
  }
  // number line with one tick per 1, labels on every 5 (longer ticks on the 10s), a dot on the start and one hop per 1
  // (gaps between hops). The drawing starts at the top of the tallest hop, so no empty band sits above it.
  // mul 10: each tick and each hop is 10 (560 + 90)
  function jumpLine(lo, hi, start, n, dir, scale, mul) {
    mul = mul || 1;
    var fs = fmt(hi * mul).length <= 3 ? 32 : 26, pad = Math.max(26, fmt(hi * mul).length * fs * 0.3 + 4), W = 480, L = pad, R = W - pad, u = (R - L) / (hi - lo), body = '';
    var hopH = Math.min(84, u * 1.7), y = Math.round(hopH + 24);
    var X = function (v) { return +(L + (v - lo) * u).toFixed(2); };
    body += '<line x1="' + (L - 12) + '" y1="' + y + '" x2="' + (R + 12) + '" y2="' + y + '" stroke="#222" stroke-width="2.5"/>';
    for (var v = lo; v <= hi; v++) {
      var big = v % 10 === 0, mid = !big && v % 5 === 0;
      body += '<line x1="' + X(v) + '" y1="' + (y - (big ? 14 : mid ? 12 : 9)) + '" x2="' + X(v) + '" y2="' + (y + (big ? 14 : mid ? 12 : 9)) + '" stroke="#222" stroke-width="' + (big ? 3 : 2) + '"/>';
      if (big || mid) body += '<text x="' + X(v) + '" y="' + (y + 46) + '" text-anchor="middle" font-size="' + fs + '" font-weight="700" ' + F + (scale ? ' data-scale="1"' : '') + '>' + fmt(v * mul) + '</text>';
    }
    body += '<g data-part="start"><circle cx="' + X(start) + '" cy="' + y + '" r="9" fill="' + NAVY + '"/></g>';
    var sg = dir === 'right' ? 1 : -1, gap = Math.min(4, u * 0.12);
    for (var i = 0; i < n; i++) {
      var a = X(start + sg * i) + sg * gap, b = X(start + sg * (i + 1)) - sg * gap, m = (a + b) / 2, top = y - 10 - hopH;
      // the arc ends where the arrowhead's base starts; the tip sits short of the next hop
      body += '<g data-part="hop"><path d="M' + a.toFixed(2) + ' ' + (y - 6) + ' Q' + m.toFixed(2) + ' ' + top.toFixed(2) + ' ' + b.toFixed(2) + ' ' + (y - 12) + '" fill="none" stroke="#C45500" stroke-width="3.5"/>' +
        '<polygon points="' + jumpHead(a, y - 6, m, top, b, y - 4, 3.5, 0) + '" fill="#C45500"/></g>';
    }
    return svgWrap(W, y + 58, body, 'number line with jumps');
  }
  // base-ten blocks (kit colors: flats #8cc63f, rods #f2c300, cubes #d62828) with the flats in a grid
  // of up to 3 across (2 rows above 3), so 3-digit numbers stay big on a narrow card; rods and cubes in a row under them
  function blocksGrid(n) {
    var c = 11, h = Math.floor(n / 100), t = Math.floor(n / 10) % 10, o = n % 10, S = 10 * c, gap = 10, body = '', x = 0, i, j;
    var cols = h <= 3 ? Math.max(h, 1) : Math.ceil(h / 2), rows = h ? Math.ceil(h / cols) : 0, y0 = rows * (S + gap), W0 = h ? cols * (S + gap) - gap : 0;
    for (i = 0; i < h; i++) {
      var fx = (i % cols) * (S + gap), fy = Math.floor(i / cols) * (S + gap);
      body += '<rect x="' + fx + '" y="' + fy + '" width="' + S + '" height="' + S + '" fill="#8cc63f" stroke="#3d6b12" stroke-width="1.5"/>';
      for (j = 1; j < 10; j++) body += '<line x1="' + (fx + j * c) + '" y1="' + fy + '" x2="' + (fx + j * c) + '" y2="' + (fy + S) + '" stroke="#5c8f22" stroke-width=".7"/>' +
        '<line x1="' + fx + '" y1="' + (fy + j * c) + '" x2="' + (fx + S) + '" y2="' + (fy + j * c) + '" stroke="#5c8f22" stroke-width=".7"/>';
    }
    for (i = 0; i < t; i++) {
      body += '<rect x="' + x + '" y="' + y0 + '" width="' + c + '" height="' + S + '" fill="#f2c300" stroke="#9a7a00" stroke-width="1.5"/>';
      for (j = 1; j < 10; j++) body += '<line x1="' + x + '" y1="' + (y0 + j * c) + '" x2="' + (x + c) + '" y2="' + (y0 + j * c) + '" stroke="#b89200" stroke-width=".7"/>';
      x += c * 1.6;
    }
    if (t) x += 8;
    for (i = 0; i < o; i++) body += '<rect x="' + (x + (i % 5) * (c + 3)) + '" y="' + (y0 + S - c - Math.floor(i / 5) * (c + 3)) + '" width="' + c + '" height="' + c + '" fill="#d62828" stroke="#7a1010" stroke-width="1.5"/>';
    if (o) x += Math.min(o, 5) * (c + 3);
    var low = t || o; // rods and cubes sit in a row under the flats
    return svgWrap(Math.max(x, W0, c) + 2, (low ? y0 + S : y0 - gap) + 2, '<g transform="translate(1,1)">' + body + '</g>', 'base ten blocks');
  }
  // column method: place value headers, the two numbers, a line, an empty answer row
  function columns(a, b, op) {
    var D = Math.max(nd(a), nd(b), nd(calc(a, op, b))), cw = 56, x0 = 46, body = '', W = x0 + D * cw + 4;
    var hy = 0, r1 = 34, r2 = 34 + 56, ly = 34 + 2 * 56 + 6;
    for (var k = D - 1; k >= 0; k--) {
      var x = x0 + (D - 1 - k) * cw;
      body += '<rect x="' + x + '" y="' + hy + '" width="' + cw + '" height="30" fill="' + K.PV_COLOR[k] + '" stroke="#555" stroke-width="1.5"/>' +
        '<text x="' + (x + cw / 2) + '" y="' + (hy + 21) + '" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">' + K.PLACE_SHORT[k] + '</text>';
    }
    function row(n, y, name) {
      var s = String(n), out = '<g data-part="' + name + '">';
      for (var i = 0; i < s.length; i++) out += '<text x="' + (x0 + (D - s.length + i) * cw + cw / 2) + '" y="' + (y + 40) + '" text-anchor="middle" font-size="38" font-weight="700" ' + F + '>' + s[i] + '</text>';
      return out + '</g>';
    }
    body += row(a, r1, 'top') + row(b, r2, 'bottom');
    body += '<g data-part="op"><text x="20" y="' + (r2 + 40) + '" text-anchor="middle" font-size="38" font-weight="700" ' + F + '>' + sym(op) + '</text></g>';
    body += '<line x1="4" y1="' + ly + '" x2="' + W + '" y2="' + ly + '" stroke="#222" stroke-width="3"/>';
    for (var j = 0; j < D; j++) body += '<rect x="' + (x0 + j * cw + 6) + '" y="' + (ly + 8) + '" width="' + (cw - 12) + '" height="50" rx="4" fill="none" stroke="#888" stroke-width="2" stroke-dasharray="6 5"/>';
    body += '<line x1="4" y1="' + (ly + 66) + '" x2="' + W + '" y2="' + (ly + 66) + '" stroke="#222" stroke-width="3"/>';
    return svgWrap(W + 2, ly + 70, body, 'column method');
  }
  // a cube train: first part red, second part yellow (add) or crossed out (take away)
  function train(a, b, op, name, s) {
    var body = '<g data-part="' + name + '">', n = op === '+' ? a + b : a;
    for (var i = 0; i < n; i++) {
      var x = i * s + Math.floor(i / 5) * 6, c = op === '+' && i >= a ? YEL : RED;
      body += '<rect x="' + x + '" y="0" width="' + s + '" height="' + s + '" fill="' + c + '" stroke="#222" stroke-width="1.5"/>';
      if (op !== '+' && i >= a - b) body += cross(x + s / 2, s / 2, s * 1.1);
    }
    return { svg: body + '</g>', w: n * s + Math.floor((n - 1) / 5) * 6 };
  }
  function twoTrains(L, Rt) {
    var s = 30, t1 = train(L[0], L[2], L[1], 'left', s), t2 = train(Rt[0], Rt[2], Rt[1], 'right', s), W = Math.max(t1.w, t2.w);
    return svgWrap(W + 4, 2 * s + 30, '<g transform="translate(2,2)">' + t1.svg + '</g><g transform="translate(2,' + (s + 26) + ')">' + t2.svg + '</g>', 'cube trains');
  }

  // ------------------------------------------------------------ 1. add or take away objects (ten frames)
  // tiers by the whole: 2-3, 4-5, 6-10, 11-20 (no crossing 10), 11-20 crossing 10
  var OBJ_TIERS = [{ lo: 2, hi: 3, simple: 1 }, { lo: 4, hi: 5, simple: 1 }, { lo: 6, hi: 10, simple: 1 }, { lo: 11, hi: 20, cross: false, simple: 1 }, { lo: 11, hi: 20, cross: true }];
  Regen.register('addsub_objects', {
    label: 'Add or take away: counters in ten frames', grades: ['PK', 'K', 'G1'],
    defaults: { PK: 1, K: 2, G1: 3 },
    tiers: function () { return OBJ_TIERS; },
    pick: function (r, t, P) {
      var op = P.op || '+';
      for (var tries = 0; tries < 500; tries++) {
        var w = ri(r, t.lo, t.hi), a, b;
        if (op === '+') {
          a = ri(r, 1, w - 1); b = w - a;
          // (not across 10: a teen and some more inside the same ten, 14 + 3; landing on 20, 14 + 6, makes the next ten)
          if (t.lo > 10) { var crosses = a < 10 && w > 10; if (crosses !== !!t.cross) continue; if (!t.cross && (a < 10 || w === 20)) continue; }
          if (b > 9) continue;
        } else {
          a = w; b = ri(r, 1, w - 1);
          if (t.lo > 10) { var cr = a - b < 10; if (cr !== !!t.cross) continue; }
          if (b > 9) continue;
        }
        return { a: a, b: b, op: op, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('addsub_objects');
    },
    build: function (v, P) {
      var add = v.op === '+', ans = calc(v.a, v.op, v.b), cells = [], i, r = mulberry(v.ctx || 1), young = P.grade === 'PK';
      if (add) { for (i = 0; i < v.a; i++) cells.push({ c: RED }); for (i = 0; i < v.b; i++) cells.push({ c: YEL }); }
      else for (i = 0; i < v.a; i++) cells.push({ c: RED, x: i >= v.a - v.b });
      var steps = add ? [
        { text: 'Count the red counters.', change: String(v.a), say: 'How many red? ' + v.a + '.' },
        { text: 'Count on the yellow counters.', change: v.a + ', then ' + v.b + ' more', say: 'Start at ' + v.a + '. Count on ' + v.b + ' more.' },
        { text: 'The last number tells how many in all.', change: v.a + ' + ' + v.b + ' = ' + ans, say: v.a + ' and ' + v.b + ' make ' + ans + '.' }]
        : [
        { text: 'Count all the counters.', change: String(v.a), say: 'First there are ' + v.a + '.' },
        { text: 'Count the ones crossed out.', change: v.b + ' taken away', say: v.b + ' are taken away.' },
        { text: 'Count the ones left.', change: v.a + ' ' + MINUS + ' ' + v.b + ' = ' + ans, say: ans + ' are left.' }];
      if (!add && v.a > 10 && v.a - v.b < 10) steps.splice(2, 0, { text: 'Take away the ones from the full ten frame too.', change: v.a - 10 + ' and ' + (v.b - (v.a - 10)), say: 'Take ' + (v.a - 10) + ' to get to 10, then ' + (v.b - (v.a - 10)) + ' more.' });
      if (add && v.a < 10 && ans > 10) steps.splice(2, 0, { text: 'Fill the first ten frame. Make 10.', change: v.a + ' + ' + (10 - v.a) + ' = 10', say: 'Make 10 first. Then ' + (ans - 10) + ' more.' });
      return {
        prompt: add ? 'How many in all?' : 'How many are left?',
        frame: young ? (add ? v.a + ' and ' + v.b + ' more' : v.a + ', take away ' + v.b) : v.a + ' ' + sym(v.op) + ' ' + v.b + ' = []',
        story: story(r, P, add ? ['{name} puts counters in a ten frame.', '{name} plays a counting game at school.'] : ['{name} takes some counters away.', '{name} plays a take away game at school.']),
        picture: frames(cells), ans: [String(ans)], steps: steps,
        mistake: add ? (ans - 1) + ' = counted the last red counter again when counting on.' : (v.a + v.b) + ' = added instead of taking away.',
        meta: { a: v.a, b: v.b, op: v.op, max: v.a + (add ? v.b : 0) }
      };
    },
    demo: [
      { label: 'K, add (3 red, 6 yellow)', params: { grade: 'K', op: '+' }, values: { a: 3, b: 6, op: '+' }, src: 'KG · Addition - add together · We Do: "3 red cars. 6 yellow cars. How many cars in all?" (numbers exact, counters for cars)' },
      { label: 'PK, take away (5, take 2)', params: { grade: 'PK', op: '−' }, values: { a: 5, b: 2, op: '−' }, src: 'PK4 · Take away · We Do: "First there were 5 buns. Then 2 were taken away." (numbers exact)' },
      { label: 'G1, take away across 10', params: { grade: 'G1', op: '−', tier: 4 }, values: { a: 13, b: 7, op: '−' }, src: 'Grade 1 · Subtract across 10 · I Do: "Find 13 − 7." (exact)' }]
  });

  // ------------------------------------------------------------ 2. number bonds: part-whole model, find the missing part
  var BOND_TIERS = [{ lo: 3, hi: 5, simple: 1 }, { lo: 6, hi: 9, simple: 1 }, { lo: 10, hi: 10, simple: 1 }, { lo: 11, hi: 20, simple: 1 }, { lo: 100, hi: 100, tens: true, simple: 1 }, { lo: 100, hi: 100, tens: false }, { lo: 1000, hi: 1000, tens: false }];
  Regen.register('addsub_bond', {
    label: 'Number bonds: find the missing part', grades: ['K', 'G1', 'G2'],
    defaults: { K: 2, G1: 3, G2: 4 },
    tiers: function () { return BOND_TIERS; },
    pick: function (r, t) {
      for (var tries = 0; tries < 400; tries++) {
        var w = ri(r, t.lo, t.hi), a;
        if (t.tens) a = ri(r, 1, 9) * 10;
        else if (w === 100) { a = ri(r, 11, 89); if (a % 10 === 0) continue; }
        else if (w === 1000) { a = ri(r, 11, 89) * 10; if (a % 100 === 0) continue; }
        else a = ri(r, 1, w - 1);
        if (w > 10 && w <= 20 && a < 10 && w - a < 10) continue; // a teen bond keeps one part 10 or more
        return { w: w, a: a, miss: ri(r, 0, 1), ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('addsub_bond');
    },
    build: function (v, P) {
      var b = v.w - v.a, r = mulberry(v.ctx || 1);
      // the lesson's form (addsub_bondwf, addsub_bondmake): the whole first (8 = 3 + []), or "3 and [] make 8."
      var frame = P.form === 'wf' ? fmt(v.w) + ' = ' + (v.miss ? fmt(v.a) + ' + []' : '[] + ' + fmt(v.a))
        : P.form === 'make' ? fmt(v.a) + ' and [] make ' + fmt(v.w) + '.'
          : v.miss ? fmt(v.a) + ' + [] = ' + fmt(v.w) : '[] + ' + fmt(v.a) + ' = ' + fmt(v.w);
      var pic = v.miss || P.form === 'make' ? partWhole(fmt(v.w), fmt(v.a), '?') : partWhole(fmt(v.w), '?', fmt(v.a));
      var steps = [
        { text: 'Find the whole and the part we know.', change: 'whole ' + v.w + ', part ' + v.a, say: 'The whole is ' + v.w + '. One part is ' + v.a + '.' },
        { text: 'Count on from the part to the whole.', change: v.a + ' to ' + v.w, say: v.w === 1000 ? 'Count on in hundreds, then in tens.' : v.w === 100 ? 'Count on in tens, then in ones.' : 'Count on from ' + v.a + ' to ' + v.w + '.' },
        { text: 'Write the missing part.', change: v.a + ' + ' + b + ' = ' + v.w, say: v.a + ' and ' + b + ' make ' + v.w + '.' }];
      if (v.w === 100 && !v.tens && v.a % 10) steps.splice(1, 1,
        { text: 'Count on to the next 10.', change: v.a + ' + ' + (10 - v.a % 10) + ' = ' + (v.a + 10 - v.a % 10), say: 'First make the next ten.' },
        { text: 'Count on in tens to 100.', change: '+ ' + (100 - (v.a + 10 - v.a % 10)), say: 'Then jump in tens to 100.' });
      return {
        prompt: 'Find the missing part.', frame: frame, picture: pic, ans: [String(b)], steps: steps,
        story: story(r, P, ['{name} makes a number bond.', '{name} splits the whole into two parts.']),
        mistake: (v.w + v.a) + ' = added the whole and the part.', meta: { w: v.w, a: v.a, max: v.w }
      };
    },
    demo: [
      { label: 'K, the whole is 8', params: { grade: 'K', tier: 1 }, values: { w: 8, a: 6, miss: 1 }, src: 'KG · Number bonds within 10 · Exit: "The whole is 8. One part is 6. Find the other part." 6 + [] = 8 (exact)' },
      { label: 'G1, bond to 100 in tens', params: { grade: 'G1', tier: 4 }, values: { w: 100, a: 70, miss: 1 }, src: 'Grade 1 · Bonds to 100 (tens) · I Do: 70 + [] = 100 (exact)' },
      { label: 'G2, complement to 100', params: { grade: 'G2', tier: 5 }, values: { w: 100, a: 28, miss: 1 }, src: 'Grade 2 · Complements to 100 · You Do: 28 + [] = 100 (exact)' }]
  });

  // ------------------------------------------------------------ 3. add or subtract on a number line (hops of 1)
  var NL_TIERS = [{ lo: 2, hi: 10, cross: false, simple: 1 }, { lo: 11, hi: 20, cross: false, simple: 1 }, { lo: 11, hi: 20, cross: true },
    { lo: 21, hi: 99, cross: false, simple: 1 }, { lo: 21, hi: 99, cross: true }, { lo: 101, hi: 999, cross: true }, { lo: 1001, hi: 9999, cross: true }];
  // params.unit 10: hops of 10 ("Use the number line. Work out 560 + 90."), the same tiers ten times as big (from 210)
  var NL10_TIERS = [{ lo: 21, hi: 99, cross: false, simple: 1 }, { lo: 21, hi: 99, cross: true }, { lo: 101, hi: 999, cross: true }];
  Regen.register('addsub_numberline', {
    label: 'Add or subtract on a number line', grades: ['K', 'G1', 'G2'],
    defaults: { K: 1, G1: 2, G2: 4 },
    tiers: function (P) { return P.unit === 10 ? NL10_TIERS : NL_TIERS; },
    pick: function (r, t, P) {
      var op = P.op || '+';
      for (var tries = 0; tries < 600; tries++) {
        var big = ri(r, t.lo, t.hi), b = ri(r, 2, t.lo <= 10 ? Math.min(5, big - 1) : 9), a = op === '+' ? big - b : big, ans = calc(a, op, b);
        if (a < 1 || ans < 1 || b >= a && op === '+' && t.lo <= 10 && a < 2) continue;
        if (op === '+' && a < b && t.lo > 10) continue; // count on from the greater number
        var lo = Math.min(a, ans), hi = Math.max(a, ans), cr = Math.floor(lo / 10) !== Math.floor(hi / 10) && hi % 10 !== 0;
        if (cr !== !!t.cross) continue;
        if (!t.cross && t.lo > 10 && hi % 10 === 0) continue;
        if (t.lo > 10 && hi <= 10) continue;
        if (P.unit === 10 && lo < 10) continue;
        return P.unit === 10 ? { a: 10 * a, b: 10 * b, op: op, ctx: Math.floor(r() * 1e9) } : { a: a, b: b, op: op, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('addsub_numberline');
    },
    build: function (v, P) {
      // the shortest line (10, 15 or 20 long, from a 5) that holds the start and the landing: bigger hops
      var u = P.unit === 10 ? 10 : 1, jn = v.b / u, next = u === 10 ? 'hundred' : 'ten';
      var ans = calc(v.a, v.op, v.b), add = v.op === '+', m = Math.min(v.a, ans) / u, M = Math.max(v.a, ans) / u, lo = Math.floor(m / 5) * 5, hi = lo + 10;
      while (hi < M) hi += 5;
      if (M <= 10) { lo = 0; hi = 10; } // within 10: the 0 to 10 line of the lessons
      var r = mulberry(v.ctx || 1), steps = [
        { text: 'Find ' + fmt(v.a) + ' on the number line.', change: 'start at ' + fmt(v.a), say: 'Put your finger on ' + fmt(v.a) + '.' },
        { text: (add ? 'Jump forward ' : 'Jump back ') + jn + ' times.' + (u === 10 ? ' Each jump is 10.' : ''), change: jn + ' jumps ' + (add ? 'forward' : 'back'), say: (add ? 'Count on ' : 'Count back ') + v.b + ': one jump for each' + (u === 10 ? ' 10.' : '.') }];
      var T10 = 10 * u, ten = add ? Math.ceil((v.a + 1) / T10) * T10 : Math.floor((v.a - 1) / T10) * T10;
      if ((add ? ans > ten : ans < ten) && ten !== v.a) steps.push({ text: 'Stop at the ' + next + ' on the way.', change: fmt(v.a) + ' ' + sym(v.op) + ' ' + Math.abs(ten - v.a) + ' = ' + fmt(ten), say: 'First jump to ' + fmt(ten) + '. Then ' + Math.abs(ans - ten) + ' more.' });
      steps.push({ text: 'Read where you land.', change: fmt(v.a) + ' ' + sym(v.op) + ' ' + v.b + ' = ' + fmt(ans), say: 'We land on ' + fmt(ans) + '.' });
      if (P.form === 'start') {
        // the lesson's form (addsub_counton, addsub_countback): "Start at 18. Count back 5. Where do you end?", no picture
        var seq = [];
        for (var q = 1; q <= v.b; q++) seq.push(fmt(v.a + (add ? q : -q)));
        return {
          prompt: 'Start at ' + fmt(v.a) + '. Count ' + (add ? 'on ' : 'back ') + v.b + '. Where do you end?', frame: 'I end at [].', picture: '', ans: [fmt(ans)],
          steps: [
            { text: 'Start at ' + fmt(v.a) + '.', change: 'start at ' + fmt(v.a), say: 'Say ' + fmt(v.a) + ' in your head. Do not count it.' },
            { text: 'Count ' + (add ? 'on ' : 'back ') + v.b + '. One finger for each.', change: seq.join(', '), say: 'Count ' + v.b + ' numbers, one finger for each.' },
            { text: 'The last number is where you end.', change: 'I end at ' + fmt(ans), say: fmt(v.a) + ' ' + sym(v.op) + ' ' + v.b + ' = ' + fmt(ans) + '.' }],
          mistake: fmt(add ? ans - 1 : ans + 1) + ' = counted the start number.', meta: { a: v.a, b: v.b, op: v.op, max: Math.max(v.a, ans) }
        };
      }
      return {
        prompt: 'Use the number line.', frame: fmt(v.a) + ' ' + sym(v.op) + ' ' + v.b + ' = []',
        story: story(r, P, ['{name} jumps on the number line.', '{name} counts ' + (add ? 'on' : 'back') + ' with jumps.']),
        picture: jumpLine(lo, hi, v.a / u, jn, add ? 'right' : 'left', false, u), ans: [fmt(ans)], steps: steps,
        mistake: fmt(add ? ans - u : ans + u) + ' = counted the start number as a jump.', meta: { a: v.a, b: v.b, op: v.op, max: Math.max(v.a, ans) }
      };
    },
    demo: [
      { label: 'K, 8 − 5', params: { grade: 'K', op: '−', tier: 0 }, values: { a: 8, b: 5, op: '−' }, src: 'KG · Subtraction on a number line · I Do: "Use the number line. Complete the subtraction." 8 − 5 (exact)' },
      { label: 'G1, 16 − 7 across 10', params: { grade: 'G1', op: '−' }, values: { a: 16, b: 7, op: '−' }, src: 'Grade 1 · Subtract across 10 · We Do: "Find 16 − 7. Draw the jumps." (exact)' },
      { label: 'G2, 536 + 6', params: { grade: 'G2', op: '+', tier: 5 }, values: { a: 536, b: 6, op: '+' }, src: 'Grade 2 · Add 1s across a 10 · We Do: "Complete the jumps: 536 + 6." (exact)' }]
  });

  // ------------------------------------------------------------ 4. add or subtract 1s, 10s or 100s (base-ten blocks)
  Regen.register('addsub_tens', {
    label: 'Add or subtract 1s, 10s or 100s', grades: ['G1', 'G2'],
    defaults: { G1: 1, G2: 2 },
    defaultTier: function (P) { return (P.grade === 'G2' ? 2 : 1) + ((P.unit || 1) === 1 ? 2 : 0); },
    tiers: function (P) {
      // the easiest start number has a digit in the changing place and one more: 42 - 20 (10s), 434 + 200 (100s)
      var D0 = Math.max(2, Math.round(Math.log10(P.unit || 1)) + 1);
      // 1s within 10 and within 20 (10 − 7, 14 − 6, 8 + 5) come first: those lesson problems stay that small
      if ((P.unit || 1) === 1) return [{ top: 10, simple: 1 }, { D: 2, top: 20, cross: false, simple: 1 }, { D: 2, small: true, cross: false, simple: 1 }, { D: 2, cross: false, simple: 1 },
        { D: 3, cross: false, simple: 1 }, { D: 2, top: 20, cross: true }, { D: 2, cross: true }, { D: 3, cross: true }];
      var L = [{ D: D0, small: true, cross: false, simple: 1 }, { D: D0, cross: false, simple: 1 }, { D: D0 + 1, cross: false, simple: 1 }];
      // subtracting across a place needs a digit to exchange from: 42 - 50 cannot, so 10s and 100s start one digit bigger
      if (P.op === '−' && P.unit >= 10) return L.concat([{ D: D0 + 1, cross: true }]);
      return L.concat([{ D: D0, cross: true }, { D: D0 + 1, cross: true }]);
    },
    pick: function (r, t, P) {
      var u = P.unit || 1, op = P.op || '+', k = Math.round(Math.log10(u));
      for (var tries = 0; tries < 600; tries++) {
        if (t.top) {
          var w = t.top === 10 ? ri(r, 4, 10) : ri(r, 11, 20), n1 = ri(r, 2, Math.min(9, w - 1)), a1 = op === '+' ? w - n1 : w;
          var c1 = op === '+' ? a1 % 10 + n1 >= 10 : a1 % 10 < n1;
          if (t.cross != null && c1 !== t.cross || op === '+' && a1 < n1 || op !== '+' && a1 === 2 * n1 && a1 < 10) continue;
          return { a: a1, b: n1, op: op, pic: t.cross === false };
        }
        var a = K.randD(r, t.D), m = t.small ? ri(r, 1, 3) : ri(r, 2, 9), d = K.digitAt(a, k), b = m * u, ans = calc(a, op, b);
        if (u === 1 && t.D === 2 && a < 21) continue; // within 20 has its own levels
        if (!t.small && m < 4 && !t.cross) continue;
        var cr = op === '+' ? d + m >= 10 : d < m;
        if (cr !== !!t.cross) continue;
        if (ans <= 0 || nd(ans) > t.D + (t.cross && op === '+' ? 1 : 0) || (op === '−' && nd(ans) < t.D - 1)) continue;
        if (a % u === 0 && t.D > 2 && r() < 0.7) continue;
        return { a: a, b: b, op: op, pic: !t.cross && a <= 999 };
      }
      throw new Error('addsub_tens');
    },
    build: function (v, P) {
      var u = P.unit || 1, k = Math.round(Math.log10(u)), ans = calc(v.a, v.op, v.b), d = K.digitAt(v.a, k), m = v.b / u, add = v.op === '+';
      var cr = add ? d + m >= 10 : d < m, pl = K.PLACE[k];
      var wrong = calc(v.a, v.op, v.b / (u === 1 ? 1 : 10) * (u === 1 ? 10 : 1)); // the wrong place changed
      var steps = [{ text: 'Look at the ' + pl + ' digit.', change: pl + ': ' + d, say: 'We ' + (add ? 'add ' : 'take away ') + m + ' ' + K.unitWord(k, m) + '. Look at the ' + pl + '.' }];
      if (!cr) steps.push({ text: (add ? 'Add ' : 'Take away ') + m + ' ' + K.unitWord(k, m) + '.', change: d + ' ' + sym(v.op) + ' ' + m + ' = ' + calc(d, v.op, m) + ' ' + pl, say: 'Only the ' + pl + ' digit changes.' });
      else if (add) {
        steps.push({ text: d + ' + ' + m + ' = ' + (d + m) + ' ' + pl + '.', change: (d + m) + ' ' + pl, say: 'That is 10 or more ' + pl + '.' });
        steps.push({ text: 'Exchange 10 ' + pl + ' for 1 ' + K.PLACE1[k + 1] + '.', change: (d + m - 10) + ' ' + pl + ', 1 more ' + K.PLACE1[k + 1], say: '10 ' + pl + ' make 1 ' + K.PLACE1[k + 1] + '.' });
      } else {
        steps.push({ text: 'Not enough ' + pl + '. Exchange 1 ' + K.PLACE1[k + 1] + '.', change: d + ' → ' + (d + 10) + ' ' + pl, say: 'We cannot take ' + m + ' from ' + d + ', so we exchange.' });
        steps.push({ text: 'Take away ' + m + ' ' + K.unitWord(k, m) + '.', change: (d + 10) + ' ' + MINUS + ' ' + m + ' = ' + (d + 10 - m), say: 'Now take them away.' });
      }
      steps.push({ text: 'Write the new number.', change: fmt(v.a) + ' ' + sym(v.op) + ' ' + fmt(v.b) + ' = ' + fmt(ans), say: fmt(v.a) + ' ' + (add ? 'plus ' : 'minus ') + fmt(v.b) + ' is ' + fmt(ans) + '.' });
      return {
        prompt: 'Find ' + fmt(v.a) + ' ' + sym(v.op) + ' ' + fmt(v.b) + '.', frame: fmt(v.a) + ' ' + sym(v.op) + ' ' + fmt(v.b) + ' = []',
        story: P.story && v.pic ? K.storyName(mulberry(v.a * 7 + v.b)) + ' makes ' + fmt(v.a) + ' with blocks.' : '',
        picture: v.pic ? blocksGrid(v.a) : '', ans: [fmt(ans)], steps: steps,
        mistake: wrong >= 0 ? fmt(wrong) + ' = ' + (u === 1 ? 'changed the tens, not the ones.' : 'changed the wrong place.') : fmt(calc(v.a, add ? '−' : '+', v.b)) + ' = ' + (add ? 'subtracted instead of adding.' : 'added instead of subtracting.'),
        meta: { a: v.a, b: v.b, op: v.op, cross: cr, pic: !!v.pic, max: Math.max(v.a, ans) }
      };
    },
    demo: [
      { label: 'G2, 275 − 30', params: { grade: 'G2', op: '−', unit: 10, tier: 2 }, values: { a: 275, b: 30, op: '−', pic: true }, src: 'Grade 2 · Add and subtract 10s · I Do: "Use base 10. Work out 275 − 30." (exact)' },
      { label: 'G1, 42 − 20', params: { grade: 'G1', op: '−', unit: 10, tier: 0 }, values: { a: 42, b: 20, op: '−', pic: true }, src: 'Grade 1 · Add and subtract 10s · I Do: "Use base 10. Find 20 less than 42." (exact)' },
      { label: 'G2, 434 + 200', params: { grade: 'G2', op: '+', unit: 100, tier: 1 }, values: { a: 434, b: 200, op: '+', pic: true }, src: 'Grade 2 · Add and subtract 100s · I Do: "Use base 10. Work out 434 + 200." (exact)' }]
  });

  // ------------------------------------------------------------ 5. column addition and subtraction
  function exchanges(a, b, op) {
    var n = 0, carry = 0, D = Math.max(nd(a), nd(b));
    for (var k = 0; k < D; k++) {
      var x = K.digitAt(a, k), y = K.digitAt(b, k);
      if (op === '+') { carry = x + y + carry >= 10 ? 1 : 0; n += carry; }
      else { carry = x - carry < y ? 1 : 0; n += carry; }
    }
    return n;
  }
  // the common mistake: each column on its own, no exchange (add: drop the carry; subtract: smaller from greater)
  function noExchange(a, b, op) {
    var D = Math.max(nd(a), nd(b)), out = 0;
    for (var k = 0; k < D; k++) { var x = K.digitAt(a, k), y = K.digitAt(b, k); out += (op === '+' ? (x + y) % 10 : Math.abs(x - y)) * Math.pow(10, k); }
    return out;
  }
  Regen.register('addsub_column', {
    label: 'Column addition and subtraction', grades: ['G2', 'G3', 'G4', 'G5'],
    defaults: { G2: { D: 3, ex: 1 }, G3: { D: 3, ex: 2 }, G4: { D: 5, ex: 1 }, G5: { D: 6, ex: 2 } },
    tiers: function () {
      var list = [{ D: 2, ex: 0, simple: 1 }, { D: 2, ex: 1 }];
      for (var D = 3; D <= 6; D++) { list.push({ D: D, ex: 0, simple: 1 }); list.push({ D: D, ex: 1 }); list.push({ D: D, ex: 2 }); }
      return list;
    },
    pick: function (r, t, P) {
      var op = P.op || '+';
      for (var tries = 0; tries < 2000; tries++) {
        var a = K.randD(r, t.D), b = K.randD(r, r() < 0.3 && t.D > 2 ? t.D - 1 : t.D);
        if (op === '−' && a <= b) { var x = a; a = b; b = x; }
        if (op === '−' && a === b) continue;
        if (op === '+' && t.D === 3 && a + b > 999 && (P.grade === 'G2' || P.grade === 'G3')) continue; // the lessons stay within 1,000
        if (op === '+' && nd(a + b) > t.D + (t.ex ? 1 : 0)) continue;
        if (op === '+' && !t.ex && nd(a + b) > t.D) continue;
        var e = exchanges(a, b, op);
        if (t.ex === 2 ? e < 2 : e !== t.ex) continue;
        if (op === '−' && nd(a - b) < t.D - 1) continue;
        return { a: a, b: b, op: op, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('addsub_column');
    },
    build: function (v, P) {
      var ans = calc(v.a, v.op, v.b), add = v.op === '+', e = exchanges(v.a, v.b, v.op), r = mulberry(v.ctx || 1);
      var steps = [{ text: 'Line up the digits in place value columns.', change: 'ones under ones', say: 'Start with the ones column.' }];
      if (!e) steps.push({ text: (add ? 'Add' : 'Subtract') + ' each column. No exchange.', change: 'no exchange', say: add ? 'Each column is less than 10. No exchange.' : 'We can take away in each column. No exchange.' });
      else if (add) steps.push({ text: '10 or more in a column? Exchange.', change: e + ' exchange' + (e > 1 ? 's' : ''), say: '10 in a column make 1 in the next column. Write the 1 there.' });
      else steps.push({ text: 'Not enough in a column? Exchange.', change: e + ' exchange' + (e > 1 ? 's' : ''), say: 'Take 1 from the next column. It is worth 10 here.' });
      steps.push({ text: (add ? 'Add' : 'Subtract') + ' the next columns, right to left.', change: 'right to left', say: e ? 'Go column by column. Remember the exchanges.' : 'Go column by column.' });
      steps.push({ text: 'Read the answer.', change: fmt(v.a) + ' ' + sym(v.op) + ' ' + fmt(v.b) + ' = ' + fmt(ans), say: 'The answer is ' + fmt(ans) + '.' });
      return {
        prompt: 'Work out ' + fmt(v.a) + ' ' + sym(v.op) + ' ' + fmt(v.b) + '.',
        story: story(r, P, ['{name} uses the column method.', '{name} works it out in columns at school in Doha.']),
        picture: columns(v.a, v.b, v.op), ans: [fmt(ans)], steps: steps,
        // with no exchange the no-exchange slip gives the right answer, so the mistake is the wrong operation
        mistake: e ? fmt(noExchange(v.a, v.b, v.op)) + (add ? ' = an exchange was not carried.' : ' = took the smaller digit from the greater.')
          : fmt(add ? Math.abs(v.a - v.b) : v.a + v.b) + (add ? ' = subtracted instead of adding.' : ' = added instead of subtracting.'),
        meta: { a: v.a, b: v.b, op: v.op, ex: e, max: Math.max(v.a, ans) }
      };
    },
    demo: [
      { label: 'G2, 136 + 457', params: { grade: 'G2', op: '+' }, values: { a: 136, b: 457, op: '+' }, src: 'Grade 2 · Add two numbers (across a 10) · Exit: "Work out 136 + 457." (exact)' },
      { label: 'G3, 829 − 145', params: { grade: 'G3', op: '−', tier: 3 }, values: { a: 829, b: 145, op: '−' }, src: 'Grade 3 · Subtract 4-digit numbers, one exchange · I Do: "Work out 829 − 145." (exact)' },
      { label: 'G4, 34,520 − 679', params: { grade: 'G4', op: '−', tier: 10 }, values: { a: 34520, b: 679, op: '−' }, src: 'Grade 4 · Subtract whole numbers with more than four digits · You Do: 34,520 − 679 (exact)' }]
  });

  // ------------------------------------------------------------ 6. missing number with a bar model
  var MISS_TIERS = [{ D: 1, kind: 0, simple: 1 }, { D: 2, kind: 0, simple: 1 }, { D: 2, kind: 1, simple: 1 }, { D: 2, kind: 2 },
    { D: 3, kind: 1, simple: 1 }, { D: 3, kind: 2 }, { D: 4, kind: 1, simple: 1 }, { D: 4, kind: 2 }, { D: 5, kind: 1, simple: 1 }, { D: 5, kind: 2 }, { D: 6, kind: 2 }];
  Regen.register('addsub_missing', {
    label: 'Missing number (bar model)', grades: ['G1', 'G2', 'G3', 'G4'],
    defaults: { G1: 1, G2: 3, G3: 5, G4: 7 },
    tiers: function () { return MISS_TIERS; },
    pick: function (r, t) {
      for (var tries = 0; tries < 800; tries++) {
        var w, a;
        if (t.D === 1) { w = ri(r, 5, 9); a = ri(r, 1, w - 1); }
        else if (t.kind === 0) { w = ri(r, 12, 20); a = ri(r, 2, w - 2); }
        else if (t.kind === 1) { var u = Math.pow(10, t.D - 1); w = ri(r, 3, 9) * u; a = ri(r, 1, w / u - 1) * u; }
        else { w = K.randD(r, t.D); a = ri(r, Math.ceil(w * 0.2), Math.floor(w * 0.8)); if (w % 10 === 0 || a % 10 === 0 || w <= 20) continue; }
        var b = w - a;
        if (a === b || b <= 0) continue;
        if (Math.min(a, b) / w < 0.12) continue; // each bar part wide enough for its label
        if (Math.min(a, b) / w * BAR_W < fmt(Math.min(a, b)).length * 28 * 0.56 + 12) continue; // the label fits inside its part
        return { w: w, a: a, form: ri(r, 0, 3) };
      }
      throw new Error('addsub_missing');
    },
    build: function (v) {
      var b = v.w - v.a, f = v.form, frame, ans, labels, wl = fmt(v.w);
      // form 0: [] + b = w ; 1: a + [] = w ; 2: w − [] = b ; 3: [] − a = b (the whole is missing)
      if (f === 0) { frame = '[] + ' + fmt(b) + ' = ' + fmt(v.w); ans = v.a; labels = ['?', fmt(b)]; }
      else if (f === 1) { frame = fmt(v.a) + ' + [] = ' + fmt(v.w); ans = b; labels = [fmt(v.a), '?']; }
      else if (f === 2) { frame = fmt(v.w) + ' ' + MINUS + ' [] = ' + fmt(b); ans = v.a; labels = ['?', fmt(b)]; }
      else { frame = '[] ' + MINUS + ' ' + fmt(v.a) + ' = ' + fmt(b); ans = v.w; labels = [fmt(v.a), fmt(b)]; wl = '?'; }
      var whole = f === 3, steps = [
        { text: 'Find the whole and the parts on the bar.', change: whole ? 'the whole is missing' : 'a part is missing', say: whole ? 'We know both parts. The whole is missing.' : 'We know the whole and one part.' },
        whole ? { text: 'Add the parts to find the whole.', change: fmt(v.a) + ' + ' + fmt(b), say: 'Part plus part makes the whole.' }
          : { text: 'Subtract the part from the whole.', change: fmt(v.w) + ' ' + MINUS + ' ' + (f === 1 ? fmt(v.a) : fmt(b)), say: 'Whole minus part gives the other part.' },
        { text: 'Write the missing number.', change: frame.replace('[]', fmt(ans)), say: 'The missing number is ' + fmt(ans) + '.' }];
      return {
        prompt: 'Find the missing number.', frame: frame, picture: barModel(v.w, [v.a, b], labels, wl), ans: [fmt(ans)], steps: steps,
        mistake: whole ? fmt(Math.abs(v.a - b)) + ' = subtracted instead of adding.' : fmt(v.w + (f === 1 ? v.a : b)) + ' = added instead of subtracting.',
        meta: { w: v.w, a: v.a, form: f, max: v.w }
      };
    },
    demo: [
      { label: 'G1, 13 + [] = 15', params: { grade: 'G1' }, values: { w: 15, a: 13, form: 1 }, src: 'Grade 1 · Fact families within 20 · Exit: 13 + [] = 15 (exact)' },
      { label: 'G2, [] − 40 = 255', params: { grade: 'G2', tier: 5 }, values: { w: 295, a: 40, form: 3 }, src: 'Grade 2 · Add and subtract 10s · You Do: [] − 40 = 255 (exact)' },
      { label: 'G4, 5,368 + [] = 10,000', params: { grade: 'G4', tier: 9 }, values: { w: 10000, a: 5368, form: 1 }, src: 'Grade 4 · Add whole numbers with more than four digits · We Do: 5,368 + ___ = 10,000 (exact)' }]
  });

  // ------------------------------------------------------------ 7. compare number sentences with < > =
  // D -1: within 5 with cube trains (the Easier step below the G1 lesson tier); D 0: within 10 with cube trains
  var CMP_TIERS = [{ D: -1, simple: 1 }, { D: 0, simple: 1 }, { D: 1, simple: 1 }, { D: 2, same: true }, { D: 3, same: false, simple: 1 }, { D: 3, same: true }, { D: 4, same: false, simple: 1 }, { D: 4, same: true }, { D: 5, same: true }];
  Regen.register('addsub_compare', {
    label: 'Compare number sentences with < > =', grades: ['G1', 'G2', 'G4'],
    defaults: { G1: 2, G2: 3, G4: 7 },
    tiers: function () { return CMP_TIERS; },
    pick: function (r, t) {
      for (var tries = 0; tries < 800; tries++) {
        var op = r() < 0.5 ? '+' : '−', L, R;
        if (t.D <= 1) {
          var mx = t.D === -1 ? 5 : t.D === 0 ? 10 : 20, a1 = ri(r, 1, mx - 1), b1 = ri(r, 1, op === '+' ? mx - a1 : a1 - 1), a2 = ri(r, 1, mx - 1), b2 = ri(r, 1, op === '+' ? mx - a2 : a2 - 1);
          if (b1 < 1 || b2 < 1 || a1 === a2 && b1 === b2) continue;
          if (t.D === 1 && Math.max(a1, a2) <= 10) continue;
          if (t.D === 0 && Math.max(a1, a2, b1, b2) <= 5) continue;
          if (t.D <= 0 && op === '−' && (b1 >= a1 || b2 >= a2)) continue;
          L = [a1, op, b1]; R = [a2, op, b2];
        } else if (t.same) {
          var A = K.randD(r, t.D), x = K.randD(r, Math.max(1, t.D - 1)), y = x + pick(r, [-1, 1, -2, 2, -10, 10]);
          if (y <= 0 || x === y || A < 20 || nd(y) > nd(A) || op === '−' && Math.max(x, y) >= A) continue;
          if (r() < 0.5) { L = [A, op, x]; R = [A, op, y]; } else { L = [x, '+', A]; R = [A, '+', y]; op = '+'; }
        } else {
          L = [K.randD(r, t.D), op, K.randD(r, t.D - 1)]; R = [K.randD(r, t.D), op, K.randD(r, t.D - 1)];
          if (String(L[0])[0] === String(R[0])[0]) continue;
        }
        var shared = L[1] === R[1] && L[0] === R[0] || L[1] === '+' && R[1] === '+' && [L[0], L[2]].some(function (q) { return q === R[0] || q === R[2]; });
        if (!t.same && shared) continue;
        var lv = calc(L[0], L[1], L[2]), rv = calc(R[0], R[1], R[2]);
        if (lv < 0 || rv < 0) continue;
        if (lv === rv && r() < 0.6) continue;
        return { L: L, R: R, pic: t.D <= 0 };
      }
      throw new Error('addsub_compare');
    },
    build: function (v) {
      var lv = calc(v.L[0], v.L[1], v.L[2]), rv = calc(v.R[0], v.R[1], v.R[2]), s = lv > rv ? '>' : lv < rv ? '<' : '=';
      var side = function (x) { return fmt(x[0]) + ' ' + sym(x[1]) + ' ' + fmt(x[2]); };
      var same = v.L[0] === v.R[0] && v.L[1] === v.R[1] || v.L[1] === '+' && v.R[1] === '+' && (v.L[0] === v.R[0] || v.L[2] === v.R[0] || v.L[0] === v.R[2] || v.L[2] === v.R[2]);
      var steps = same && nd(Math.max(lv, rv)) > 2 ? [
        { text: 'Find the number that is the same on both sides.', change: 'the same number', say: 'Both sides share a number. Compare the other numbers.' },
        { text: 'Compare the numbers that are not the same.', change: v.L[1] === '+' ? 'add more, get more' : 'take more, get less', say: v.L[1] === '+' ? 'Adding more makes a greater total.' : 'Taking away more leaves less.' },
        { text: 'Write the sign.', change: side(v.L) + ' ' + s + ' ' + side(v.R), say: 'So the sign is ' + (s === '>' ? 'greater than.' : s === '<' ? 'less than.' : 'equals.') }]
        : [
        { text: 'Work out the left side.', change: side(v.L) + ' = ' + fmt(lv), say: side(v.L) + ' is ' + fmt(lv) + '.' },
        { text: 'Work out the right side.', change: side(v.R) + ' = ' + fmt(rv), say: side(v.R) + ' is ' + fmt(rv) + '.' },
        { text: 'Compare and write the sign.', change: fmt(lv) + ' ' + s + ' ' + fmt(rv), say: fmt(lv) + (s === '>' ? ' is greater than ' : s === '<' ? ' is less than ' : ' is equal to ') + fmt(rv) + '.' }];
      // comparing only the first numbers is a mistake only when it gives the wrong sign
      var f1 = v.L[0] > v.R[0] ? '>' : v.L[0] < v.R[0] ? '<' : '=';
      var mistake = f1 !== s ? f1 + ' = compared only the first numbers.' : (s === '>' ? '<' : '>') + ' = turned the sign the wrong way.';
      return {
        prompt: 'Write <, > or =.', frame: side(v.L) + ' [] ' + side(v.R),
        picture: v.pic ? twoTrains(v.L, v.R) : '', ans: [s], steps: steps,
        mistake: mistake, meta: { lv: lv, rv: rv, max: Math.max(lv, rv, v.L[0], v.R[0]), pic: !!v.pic }
      };
    },
    demo: [
      { label: 'G1, 3 + 6 and 7 + 1', params: { grade: 'G1', tier: 1 }, values: { L: [3, '+', 6], R: [7, '+', 1], pic: true }, src: 'Grade 1 · Compare number sentences · I Do: "Compare. Use the bar models." 3 + 6 and 7 + 1 (exact; cube trains)' },
      { label: 'G2, 65 + 17 and 65 + 16', params: { grade: 'G2' }, values: { L: [65, '+', 17], R: [65, '+', 16], pic: false }, src: 'Grade 1 · Compare number sentences · You Do: 65 + 17 and 65 + 16 (exact)' }]
  });

  // ------------------------------------------------------------ 8. add three or four numbers
  var THREE_TIERS = [{ n: 3, d: 1, bond: true, simple: 1 }, { n: 3, d: 1, bond: false }, { n: 3, d: 2, tens: true, simple: 1 }, { n: 3, d: 2, tens: false }, { n: 4, d: 2, tens: false }, { n: 3, d: 3, tens: false }];
  Regen.register('addsub_three', {
    label: 'Add three or four numbers', grades: ['G1', 'G2'],
    defaults: { G1: 1, G2: 3 },
    tiers: function () { return THREE_TIERS; },
    pick: function (r, t) {
      for (var tries = 0; tries < 800; tries++) {
        var nums = [];
        for (var i = 0; i < t.n; i++) nums.push(t.d === 1 ? ri(r, 1, 9) : t.d === 3 ? ri(r, 101, 299) : t.tens ? ri(r, 1, 4) * 10 : ri(r, 11, 39));
        var hasBond = false;
        for (i = 0; i < t.n; i++) for (var j = i + 1; j < t.n; j++) if ((nums[i] + nums[j]) % 10 === 0) hasBond = true;
        if (t.d === 1 && hasBond !== !!t.bond) continue;
        if (t.d === 2 && !t.tens && nums.some(function (x) { return x % 10 === 0; })) continue;
        if (t.d === 2 && !t.tens && !hasBond && r() < 0.5) continue;
        var s = nums.reduce(function (a, b) { return a + b; });
        if (s > 99 && t.n === 3 && t.d < 3) continue;
        return { nums: nums };
      }
      throw new Error('addsub_three');
    },
    build: function (v) {
      var s = v.nums.reduce(function (a, b) { return a + b; }), bi = -1, bj = -1;
      for (var i = 0; i < v.nums.length && bi < 0; i++) for (var j = i + 1; j < v.nums.length; j++) if ((v.nums[i] + v.nums[j]) % 10 === 0) { bi = i; bj = j; break; }
      var steps = [];
      if (bi >= 0) {
        steps.push({ text: 'Find two numbers that make a ten.', change: v.nums[bi] + ' + ' + v.nums[bj] + ' = ' + (v.nums[bi] + v.nums[bj]), say: 'Look for a bond to 10 first.' });
        var rest = v.nums.filter(function (x, k) { return k !== bi && k !== bj; });
        steps.push({ text: 'Add the other number' + (rest.length > 1 ? 's.' : '.'), change: (v.nums[bi] + v.nums[bj]) + ' + ' + rest.join(' + '), say: 'Now add on the rest.' });
      } else {
        steps.push({ text: 'Add the first two numbers.', change: v.nums[0] + ' + ' + v.nums[1] + ' = ' + (v.nums[0] + v.nums[1]), say: 'Start with the first two.' });
        steps.push({ text: 'Add on the next number.', change: '+ ' + v.nums.slice(2).join(' + '), say: 'Then add on the next number.' });
      }
      steps.push({ text: 'Write the total.', change: v.nums.join(' + ') + ' = ' + s, say: 'The total is ' + s + '.' });
      return {
        prompt: 'Find the total.', frame: v.nums.join(' + ') + ' = []', picture: '', ans: [String(s)], steps: steps,
        mistake: (s - v.nums[v.nums.length - 1]) + ' = left out the last number.', meta: { nums: v.nums, max: s }
      };
    },
    demo: [
      { label: 'G1, 6 + 4 + 7', params: { grade: 'G1', tier: 0 }, values: { nums: [6, 4, 7] }, src: 'Grade 1 · Add three 1-digit numbers · You Do: 6 + 4 + 7 (exact)' },
      { label: 'G2, 16 + 24 + 35 + 12', params: { grade: 'G2', tier: 4 }, values: { nums: [16, 24, 35, 12] }, src: 'Grade 2 · Add up to four two-digit numbers · I Do: 16 + 24 + 35 + 12 (exact)' }]
  });

  // ------------------------------------------------------------ 9. doubles (two equal ten frames)
  var DBL_TIERS = [{ lo: 1, hi: 3, simple: 1 }, { lo: 4, hi: 6, simple: 1 }, { lo: 7, hi: 10, simple: 1 }, { lo: 11, hi: 20 }, { lo: 21, hi: 49 }];
  Regen.register('addsub_double', {
    label: 'Doubles', grades: ['K', 'G1', 'G2'],
    defaults: { K: 1, G1: 2, G2: 3 },
    tiers: function () { return DBL_TIERS; },
    pick: function (r, t) {
      for (var tries = 0; tries < 200; tries++) {
        var n = ri(r, t.lo, t.hi);
        if (t.lo > 20 && n % 10 > 4) continue; // no exchange in the tens
        return { n: n, pic: n <= 10 };
      }
      throw new Error('addsub_double');
    },
    build: function (v, P) {
      var d = 2 * v.n, cells1 = [], cells2 = [];
      for (var i = 0; i < v.n; i++) { cells1.push({ c: RED }); cells2.push({ c: YEL }); }
      var pic = v.pic ? frameStack([{ cells: cells1, name: 'left' }, { cells: cells2, name: 'right' }], 44) : '';
      var steps = v.n > 10 ? [
        { text: 'Double the tens.', change: Math.floor(v.n / 10) * 10 + ' + ' + Math.floor(v.n / 10) * 10 + ' = ' + Math.floor(v.n / 10) * 20, say: 'Double the tens first.' },
        { text: 'Double the ones.', change: v.n % 10 + ' + ' + v.n % 10 + ' = ' + (v.n % 10) * 2, say: 'Then double the ones.' },
        { text: 'Add them.', change: 'double ' + v.n + ' = ' + d, say: 'Double ' + v.n + ' is ' + d + '.' }]
        : [
        { text: 'Two groups, the same size.', change: v.n + ' and ' + v.n, say: 'A double has two equal groups.' },
        { text: 'Add the two groups.', change: v.n + ' + ' + v.n + ' = ' + d, say: 'Double ' + v.n + ' is ' + d + '.' }];
      // the lesson's form (addsub_doubleis, addsub_doubleis2): "Double 4 is []." (and "4 + 4 = []" under it)
      var form = P.form === 'is' || P.form === 'is2';
      if (P.form === 'inv') return {
        // "Use counters to help. Complete. Double [] is 8." (addsub_doubleinv): find the number that was doubled
        prompt: 'Use counters to help. Complete.', frame: 'Double [] is ' + d + '.', picture: pic, ans: [String(v.n)],
        steps: [{ text: 'Share ' + d + ' into two equal groups.', change: v.n + ' and ' + v.n, say: 'A double has two equal groups.' },
          { text: 'Check: add the two groups.', change: v.n + ' + ' + v.n + ' = ' + d, say: 'Double ' + v.n + ' is ' + d + '.' }],
        mistake: d + ' = wrote the double, not the number.', meta: { n: v.n, d: d, max: d, pic: !!v.pic }
      };
      return {
        prompt: P.form === 'is2' ? 'Complete the sentences.' : form ? 'Complete the sentence.' : 'Find the double.',
        frame: P.form === 'is2' ? 'Double ' + v.n + ' is [].\n' + v.n + ' + ' + v.n + ' = []' : form ? 'Double ' + v.n + ' is [].' : v.n + ' + ' + v.n + ' = []',
        picture: pic, ans: P.form === 'is2' ? [String(d), String(d)] : [String(d)], steps: steps,
        story: P.story ? K.storyName(mulberry(v.n * 31 + 7)) + ' makes a double.' : '',
        mistake: v.n === 1 ? '1 = counted only one group.' : (v.n + 1) + ' = said the next number, not the double.', meta: { n: v.n, max: d, pic: !!v.pic }
      };
    },
    demo: [
      { label: 'K, double 5', params: { grade: 'K' }, values: { n: 5, pic: true }, src: 'KG · Doubles · I Do: "Double 5 is ___. 5 + 5 =" (exact)' },
      { label: 'G1, double 3', params: { grade: 'G1', tier: 1 }, values: { n: 3, pic: true }, src: 'KG · Doubles · Exit: "Double 3 is ___. 3 + 3 =" (exact)' }]
  });


  // ------------------------------------------------------------ 10. 1, 10 or 100 more or less (hundred square, blocks)
  // rows of the hundred square (each row r*10+1 .. r*10+10); the start cell is yellow, the cell to find shows "?"
  function hundredRows(first, nrows, start, target) {
    var s = 46, body = '';
    for (var r = 0; r < nrows; r++) for (var c = 0; c < 10; c++) {
      var v = first + r * 10 + c, x = c * s, y = r * s, isS = v === start, isT = v === target, fs = v >= 100 ? 21 : 26;
      body += '<g data-part="' + (isS ? 'start' : isT ? 'target' : 'cell') + '"><rect x="' + x + '" y="' + y + '" width="' + s + '" height="' + s + '" fill="' + (isS ? '#ffe08a' : isT ? '#e7f0fb' : '#fff') + '" stroke="' + (isS || isT ? NAVY : '#666') + '" stroke-width="' + (isS || isT ? 3 : 1.5) + '"/>' +
        '<text x="' + (x + s / 2) + '" y="' + (y + s / 2 + fs * 0.36).toFixed(1) + '" text-anchor="middle" font-size="' + fs + '" font-weight="700" ' + F + (isT ? ' fill="' + NAVY + '"' : '') + '>' + (isT ? '?' : v) + '</text></g>';
    }
    return svgWrap(10 * s + 4, nrows * s + 4, '<g transform="translate(2,2)">' + body + '</g>', 'hundred square');
  }
  // tiers: 1 more or less within 10, within 20, within 100; 10 more or less within 100, across 100; 100 more or less
  var ML_TIERS = [{ d: 1, lo: 0, hi: 10, simple: 1 }, { d: 1, lo: 10, hi: 20, simple: 1 }, { d: 1, lo: 20, hi: 100, simple: 1 },
    { d: 10, lo: 10, hi: 100, simple: 1 }, { d: 10, lo: 100, hi: 120 }, { d: 100, lo: 200, hi: 999 }];
  Regen.register('addsub_moreless', {
    label: '1, 10 or 100 more or less', grades: ['K', 'G1', 'G2'],
    defaults: { K: 1, G1: 3, G2: 4 },
    tiers: function () { return ML_TIERS; },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 800; tries++) {
        var more = P.op ? P.op === 'more' : r() < 0.5, n = t.d === 100 ? ri(r, 101, 899) : ri(r, Math.max(1, t.lo - 10), t.hi), m = more ? n + t.d : n - t.d;
        if (m < 1 || Math.max(n, m) <= t.lo || Math.max(n, m) > t.hi) continue;
        if (t.d === 10 && n % 10 === 0 && r() < 0.7) continue;
        if (t.d === 10 && t.lo >= 100 && Math.min(n, m) > 100) continue; // across 100
        return { n: n, d: t.d, op: more ? 'more' : 'less' };
      }
      throw new Error('addsub_moreless');
    },
    build: function (v) {
      var more = v.op === 'more', m = more ? v.n + v.d : v.n - v.d, lo = Math.min(v.n, m), hi = Math.max(v.n, m), pic, how;
      if (v.d === 100) { pic = blocksGrid(v.n); how = (more ? 'Add' : 'Take away') + ' 1 hundred.'; }
      else {
        var first = Math.floor((lo - 1) / 10) * 10 + 1, rows = Math.floor((hi - 1) / 10) * 10 + 1 - first;
        pic = hundredRows(first, rows / 10 + 1, v.n, m);
        how = v.d === 10 ? (more ? '10 more: go down one row.' : '10 less: go up one row.') : (more ? '1 more: move one square right.' : '1 less: move one square left.');
      }
      var place = v.d === 1 ? 'ones' : v.d === 10 ? 'tens' : 'hundreds', wrongD = v.d === 1 ? 10 : v.d === 10 ? 1 : 10;
      var wrong = more ? v.n + wrongD : v.n - wrongD;
      return {
        prompt: v.d === 100 ? 'Use the blocks.' : 'Use the hundred square.', frame: v.d + ' ' + v.op + ' than ' + fmt(v.n) + ' is []',
        picture: pic, ans: [fmt(m)],
        steps: [
          { text: 'Find ' + fmt(v.n) + (v.d === 100 ? ' in the blocks.' : ' on the hundred square.'), change: 'start at ' + fmt(v.n), say: 'Put your finger on ' + fmt(v.n) + '.' },
          { text: how, change: 'the ' + place + ' digit ' + (more ? 'goes up' : 'goes down') + ' by 1', say: (more ? 'One more ' : 'One less ') + place.replace(/s$/, '') + '. The other digits stay the same.' },
          { text: 'Read the new number.', change: v.d + ' ' + v.op + ' than ' + fmt(v.n) + ' is ' + fmt(m), say: v.d + ' ' + v.op + ' than ' + fmt(v.n) + ' is ' + fmt(m) + '.' }],
        mistake: wrong > 0 ? fmt(wrong) + ' = changed the ' + (wrongD === 10 && v.d === 1 ? 'tens' : wrongD === 1 ? 'ones' : 'tens') + ', not the ' + place + '.' : fmt(more ? v.n - v.d : v.n + v.d) + ' = found ' + v.d + (more ? ' less' : ' more') + ' instead.',
        meta: { n: v.n, d: v.d, op: v.op, max: hi }
      };
    },
    demo: [
      { label: 'G1, 10 more than 32', params: { grade: 'G1', op: 'more' }, values: { n: 32, d: 10, op: 'more' }, src: 'Grade 1 · 10 more, 10 less · I Do: "Find 10 less and 10 more than 32." (exact; one question per problem, 10 more)' },
      { label: 'G1, 1 less than 38', params: { grade: 'G1', tier: 2, op: 'less' }, values: { n: 38, d: 1, op: 'less' }, src: 'Grade 1 · Add and subtract 1s · prereq: "Find 1 less than 38." (exact)' },
      { label: 'K, 1 less than 6', params: { grade: 'K', tier: 0, op: 'less' }, values: { n: 6, d: 1, op: 'less' }, src: 'KG · Missing number problems · prereq: "Write 1 less than 6." (exact)' }]
  });

  // ------------------------------------------------------------ 10b. two-part: 1, 10 or 100 less AND more on one number line
  // Tim, 4 Dec (choice C): one card, one number line, the start number in the middle, a minus hop (red) and a plus hop
  // (green), and the answer boxes where each hop lands. The boxes sit in the picture: <foreignObject data-slot="i">
  // (meta.slots), which the demo fills with answer box i.
  // the arrowhead of a jump drawn M x1 y1 Q cx cy x2 y2, sw wide: its tip `over` past the end of the curve, pointing the way the
  // curve comes in (the same head as lessons/_kit/jump_heads.py)
  function jumpHead(x1, y1, cx, cy, x2, y2, sw, over) {
    var L = Math.min(Math.max(Math.min(4.2 * sw, 9 + 2.2 * sw), 9), Math.max(Math.abs(x2 - x1) * .45, 5)), t = 1, dx = 0, dy = 0, d = 0;
    while (t > .02 && d < L) { t -= .02; var u = 1 - t; dx = x2 - (u * u * x1 + 2 * t * u * cx + t * t * x2); dy = y2 - (u * u * y1 + 2 * t * u * cy + t * t * y2); d = Math.sqrt(dx * dx + dy * dy); }
    dx /= d || 1; dy /= d || 1; var x = x2 + dx * over, y = y2 + dy * over, p = function (k) { return (x - dx * L + dy * L * k).toFixed(1) + ',' + (y - dy * L - dx * L * k).toFixed(1); };
    return p(.5) + ' ' + p(-.5) + ' ' + x.toFixed(2) + ',' + y.toFixed(2);
  }
  var LM_TIERS = [{ d: 1, lo: 2, hi: 9, simple: 1 }, { d: 1, lo: 11, hi: 19, simple: 1 }, { d: 1, lo: 21, hi: 98, simple: 1 },
    { d: 10, lo: 11, hi: 89, simple: 1 }, { d: 10, lo: 101, hi: 989 }, { d: 100, lo: 101, hi: 899 }];
  var LM_RED = '#C62828', LM_GREEN = '#2E7D32';
  function lessMoreLine(n, d) {
    var y = 104, M = 220, xs = [72, M, 368], lab = function (x, t, c, name) {
      return '<g data-part="' + name + '"><text x="' + ((x + M) / 2) + '" y="36" text-anchor="middle" font-size="30" font-weight="700" fill="' + c + '" ' + F + '>' + t + '</text></g>';
    };
    var hop = function (x, c, name) {
      return '<g data-part="' + name + '" data-from="' + M + '" data-to="' + x + '"><path d="M' + M + ',' + (y - 2) + ' Q' + ((x + M) / 2) + ',' + (y - 104) + ' ' + x + ',' + (y - 4) + '" fill="none" stroke="' + c + '" stroke-width="4.5"/>' +
        '<polygon points="' + jumpHead(M, y - 2, (x + M) / 2, y - 104, x, y - 4, 4.5, 2) + '" fill="' + c + '"/></g>';
    };
    return svgWrap(440, 200,
      '<line x1="12" y1="' + y + '" x2="428" y2="' + y + '" stroke="#222" stroke-width="4"/>' +
      xs.map(function (x) { return '<line x1="' + x + '" y1="' + (y - 13) + '" x2="' + x + '" y2="' + (y + 13) + '" stroke="#222" stroke-width="4"/>'; }).join('') +
      hop(xs[0], LM_RED, 'hopless') + hop(xs[2], LM_GREEN, 'hopmore') +
      lab(xs[0], MINUS + fmt(d), LM_RED, 'labless') + lab(xs[2], '+' + fmt(d), LM_GREEN, 'labmore') +
      '<g data-part="start"><text x="' + M + '" y="160" text-anchor="middle" font-size="40" font-weight="700" fill="#111" ' + F + '>' + fmt(n) + '</text></g>' +
      [0, 2].map(function (k, i) { return '<foreignObject data-slot="' + i + '" x="' + (xs[k] - 72) + '" y="' + (y + 20) + '" width="144" height="64"></foreignObject>'; }).join(''));
  }
  Regen.register('addsub_lessmore', {
    label: '1, 10 or 100 less and more (one number line)', grades: ['K', 'G1', 'G2'],
    defaults: { K: 1, G1: 3, G2: 4 },
    tiers: function () { return LM_TIERS; },
    pick: function (r, t) {
      for (var tries = 0; tries < 400; tries++) {
        var n = ri(r, t.lo, t.hi);
        if (n - t.d < 1) continue;
        if (t.d === 10 && n % 10 === 0 && r() < 0.8) continue;
        if (t.d === 100 && n % 100 === 0) continue;
        if (t.d === 10 && t.lo > 100 && Math.floor((n - 10) / 100) === Math.floor((n + 10) / 100) && r() < 0.5) continue; // often across a hundred
        return { n: n, d: t.d };
      }
      throw new Error('addsub_lessmore');
    },
    build: function (v, P) {
      var lo = v.n - v.d, hi = v.n + v.d, D = fmt(v.d), N = fmt(v.n), place = v.d === 1 ? 'ones' : v.d === 10 ? 'tens' : 'hundreds';
      var wrongD = v.d === 1 ? 10 : 1;
      return {
        prompt: 'Find ' + D + ' less and ' + D + ' more than ' + N + '.', frame: '', picture: lessMoreLine(v.n, v.d),
        ans: [fmt(lo), fmt(hi)], join: ' and ',
        steps: [
          { text: 'Start at ' + N + ' in the middle.', change: 'start at ' + N, say: 'Put your finger on ' + N + '.' },
          { text: 'Jump back ' + D + '. Write ' + D + ' less.', change: D + ' less than ' + N + ' is ' + fmt(lo), say: 'The ' + place + ' digit goes down by 1.' },
          { text: 'Jump on ' + D + '. Write ' + D + ' more.', change: D + ' more than ' + N + ' is ' + fmt(hi), say: 'The ' + place + ' digit goes up by 1.' }],
        mistake: fmt(v.n + wrongD) + ' = changed the ' + (v.d === 1 ? 'tens' : 'ones') + ', not the ' + place + '.',
        meta: { n: v.n, d: v.d, max: hi, slots: 2, answerText: fmt(lo) + ' and ' + fmt(hi) }
      };
    },
    demo: [
      { label: 'G1, 10 less and 10 more than 32', params: { grade: 'G1' }, values: { n: 32, d: 10 }, src: 'Grade 1 · 10 more, 10 less · I Do: "Find 10 less and 10 more than 32." (exact)' },
      { label: 'K, 1 less and 1 more than 7', params: { grade: 'K' }, values: { n: 7, d: 1 }, src: 'one number line, both jumps (Tim, 4 Dec, choice C)' }]
  });

  // ------------------------------------------------------------ 11. fact families (part-whole model, four facts)
  var FF_TIERS = [{ lo: 3, hi: 5, simple: 1 }, { lo: 6, hi: 10, simple: 1 }, { lo: 11, hi: 20, simple: 1 }, { D: 2, simple: 1 }, { D: 3, simple: 1 }, { D: 4, simple: 1 }, { D: 5 }];
  Regen.register('addsub_factfamily', {
    label: 'Fact families: complete the four facts', grades: ['K', 'G1', 'G2', 'G4'],
    defaults: { K: 1, G1: 2, G2: 3, G4: 5 },
    tiers: function () { return FF_TIERS; },
    pick: function (r, t) {
      for (var tries = 0; tries < 600; tries++) {
        var w = t.D ? K.randD(r, t.D) : ri(r, t.lo, t.hi), a = t.D ? ri(r, Math.ceil(w * 0.15), Math.floor(w * 0.85)) : ri(r, 1, w - 1), b = w - a;
        if (a === b || b < 1 || t.D && w <= 20) continue;
        if (t.D > 2 && (a % 10 === 0 || b % 10 === 0) && r() < 0.8) continue;
        return { a: a, b: b, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('addsub_factfamily');
    },
    build: function (v, P) {
      var w = v.a + v.b, A = fmt(v.a), B = fmt(v.b), W = fmt(w), r = mulberry(v.ctx || 1);
      return {
        prompt: 'Complete the fact family for ' + A + ', ' + B + ' and ' + W + '.',
        story: story(r, P, ['{name} writes a fact family.', '{name} uses a part-whole model.']),
        // one fact per line (the demo draws them two by two); one box per fact
        frame: A + ' + [] = ' + W + '\n' + B + ' + [] = ' + W + '\n' + W + ' ' + MINUS + ' ' + A + ' = []\n' + W + ' ' + MINUS + ' ' + B + ' = []',
        picture: partWhole(W, A, B), ans: [B, A, B, A], join: ', ', leak: 'joined',
        steps: [
          { text: 'Find the whole and the two parts.', change: 'parts ' + A + ' and ' + B + ', whole ' + W, say: 'The parts are ' + A + ' and ' + B + '. The whole is ' + W + '.' },
          { text: 'Part plus part makes the whole.', change: A + ' + ' + B + ' = ' + W + ', ' + B + ' + ' + A + ' = ' + W, say: 'We can add the parts in any order.' },
          { text: 'Whole minus one part leaves the other part.', change: W + ' ' + MINUS + ' ' + A + ' = ' + B + ', ' + W + ' ' + MINUS + ' ' + B + ' = ' + A, say: 'Take one part away from the whole. The other part is left.' }],
        mistake: W + ' = wrote the whole, not the missing part.',
        meta: { a: v.a, b: v.b, max: w, answerText: B + ', ' + A + ', ' + B + ', ' + A }
      };
    },
    demo: [
      { label: 'G1, 9, 8 and 17', params: { grade: 'G1' }, values: { a: 9, b: 8 }, src: 'Grade 1 · Fact families within 20 · Exit: "Write the fact family for 9, 8 and 17." 9 + [] = 17 ... (exact)' },
      { label: 'G1, 2, 15 and 17', params: { grade: 'G1' }, values: { a: 2, b: 15 }, src: 'Grade 1 · Fact families within 20 · You Do: "Complete the fact family for 2, 15 and 17." (exact)' },
      { label: 'G4, 2,417, 6,834 and 9,251', params: { grade: 'G4' }, values: { a: 2417, b: 6834 }, src: 'Grade 4 · Inverse operations · I Do: "2,417 + 6,834 = 9,251. Write the other facts in the fact family." (exact)' }]
  });

  // ------------------------------------------------------------ 12. estimate by rounding (nearest 10, 100, 1,000)
  function roundTo(n, u) { return Math.round(n / u) * u; }
  var EST_TIERS = [{ u: 10, D: 2, simple: 1 }, { u: 100, D: 3, simple: 1 }, { u: 1000, D: 4, simple: 1 }, { u: 1000, D: 5 }];
  Regen.register('addsub_estimate', {
    label: 'Estimate: round, then add or subtract', grades: ['G2', 'G4'],
    defaults: { G2: 1, G4: 2 },
    tiers: function () { return EST_TIERS; },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 800; tries++) {
        var op = P.op || (r() < 0.5 ? '+' : MINUS), a = K.randD(r, t.D), b = K.randD(r, t.D > 2 && r() < 0.35 ? t.D - 1 : t.D);
        if (op !== '+' && a < b) { var x = a; a = b; b = x; }
        var ok = [a, b].every(function (n) { return n % t.u !== 0 && n % t.u !== t.u / 2 && roundTo(n, t.u) > 0; });
        if (!ok) continue;
        var ra = roundTo(a, t.u), rb = roundTo(b, t.u);
        if (op !== '+' && ra <= rb) continue;
        if (nd(calc(ra, op === '+' ? '+' : '-', rb)) > t.D + 1) continue;
        return { a: a, b: b, op: op };
      }
      throw new Error('addsub_estimate');
    },
    build: function (v, P) {
      // round to the nearest 10 (2 digits), 100 (3 digits) or 1,000 (4 or more digits), as the lessons do
      var add = v.op === '+', u = nd(Math.max(v.a, v.b)) <= 2 ? 10 : nd(Math.max(v.a, v.b)) === 3 ? 100 : 1000;
      var ra = roundTo(v.a, u), rb = roundTo(v.b, u), res = add ? ra + rb : ra - rb, s = sym(add ? '+' : '-');
      var dn = function (n) { return Math.floor(n / u) * u; }, up = function (n) { return Math.ceil(n / u) * u; };
      var down = add ? dn(v.a) + dn(v.b) : dn(v.a) - dn(v.b), upv = add ? up(v.a) + up(v.b) : up(v.a) - up(v.b);
      // the first common slip that gives a different number from the estimate
      var slips = [[down, ' = rounded every number down.'], [upv, ' = rounded every number up.'], [add ? v.a + v.b : v.a - v.b, ' = worked out the exact answer, not an estimate.'],
        [add ? ra + v.b : ra - v.b, ' = rounded only the first number.']].filter(function (x) { return x[0] > 0 && x[0] !== res; });
      var mistake = fmt(slips[0][0]) + slips[0][1];
      var rs = function (n, rn) { return fmt(n) + ' is nearer ' + fmt(rn) + ' than ' + fmt(rn > n ? rn - u : rn + u) + '.'; };
      return {
        prompt: 'Estimate ' + fmt(v.a) + ' ' + s + ' ' + fmt(v.b) + '. Round to the nearest ' + fmt(u) + '.',
        frame: '[] ' + s + ' [] = []', picture: '', ans: [fmt(ra), fmt(rb), fmt(res)], join: ', ', leak: 'joined',
        steps: [
          { text: 'Round ' + fmt(v.a) + ' to the nearest ' + fmt(u) + '.', change: fmt(v.a) + ' → ' + fmt(ra), say: rs(v.a, ra) },
          { text: 'Round ' + fmt(v.b) + ' to the nearest ' + fmt(u) + '.', change: fmt(v.b) + ' → ' + fmt(rb), say: rs(v.b, rb) },
          { text: (add ? 'Add' : 'Subtract') + ' the rounded numbers.', change: fmt(ra) + ' ' + s + ' ' + fmt(rb) + ' = ' + fmt(res), say: 'The estimate is ' + fmt(res) + '.' }],
        mistake: mistake,
        meta: { a: v.a, b: v.b, op: v.op, u: u, max: Math.max(v.a, v.b), answerText: fmt(ra) + ' ' + s + ' ' + fmt(rb) + ' = ' + fmt(res), join: s }
      };
    },
    demo: [
      { label: 'G2, estimate 119 + 486', params: { grade: 'G2' }, values: { a: 119, b: 486, op: '+' }, src: 'Grade 2 · Estimate answers · I Do: "Estimate 119 + 486." (exact; round to the nearest 100)' },
      { label: 'G2, estimate 705 − 194', params: { grade: 'G2' }, values: { a: 705, b: 194, op: MINUS }, src: 'Grade 2 · Estimate answers · You Do: "Estimate 705 − 194." (exact)' },
      { label: 'G4, estimate 4,616 + 7,475', params: { grade: 'G4' }, values: { a: 4616, b: 7475, op: '+' }, src: 'Grade 4 · Round to check answers · I Do: "Estimate 4,616 + 7,475. Round to the nearest 1,000." (exact)' }]
  });

  // ------------------------------------------------------------ 13. how many were added or taken away? (first and now ten frames)
  function firstNow(f, n, add) {
    var s = 44, lw = 96, gap = 20, body = '', i;
    [['first', 'First', f, []], ['now', 'Now', add ? n : f, null]].forEach(function (g, k) {
      var y0 = k * (2 * s + gap);
      body += '<text x="0" y="' + (y0 + s + 9) + '" font-size="26" font-weight="700" ' + F + '>' + g[1] + '</text><g data-part="' + g[0] + '">';
      for (i = 0; i < 10; i++) {
        var cx = lw + (i % 5) * s, cy = y0 + Math.floor(i / 5) * s;
        body += '<rect x="' + cx + '" y="' + cy + '" width="' + s + '" height="' + s + '" fill="#fff" stroke="#333" stroke-width="2"/>';
        if (i < g[2]) {
          var yellow = k === 1 && add && i >= f, crossed = k === 1 && !add && i >= n;
          body += counter(cx + s / 2, cy + s / 2, s, yellow ? YEL : RED) + (crossed ? cross(cx + s / 2, cy + s / 2, s) : '');
        }
      }
      body += '</g>';
    });
    return svgWrap(lw + 5 * s + 4, 4 * s + gap + 4, '<g transform="translate(2,2)">' + body + '</g>', 'first and now ten frames');
  }
  var CH_TIERS = [{ lo: 2, hi: 5, simple: 1 }, { lo: 6, hi: 10, c: [1, 2], simple: 1 }, { lo: 6, hi: 10, c: [3, 7] }];
  Regen.register('addsub_change', {
    label: 'How many were added or taken away?', grades: ['PK', 'K'],
    defaults: { PK: 1, K: 1 },
    tiers: function () { return CH_TIERS; },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 500; tries++) {
        var add = P.op ? P.op === '+' : r() < 0.5, big = ri(r, t.lo, t.hi), c = t.c ? ri(r, t.c[0], t.c[1]) : ri(r, 1, big - 1), small = big - c;
        if (small < 1 || c === small || c === big) continue;
        return add ? { f: small, n: big, op: '+', ctx: Math.floor(r() * 1e9) } : { f: big, n: small, op: MINUS, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('addsub_change');
    },
    build: function (v, P) {
      var add = v.op === '+', c = Math.abs(v.n - v.f), young = P.grade === 'PK', r = mulberry(v.ctx || 1);
      return {
        prompt: add ? 'How many were added?' : 'How many were taken away?',
        story: story(r, P, add ? ['{name} adds some counters.', '{name} puts more counters in the ten frame.'] : ['{name} takes some counters away.', '{name} plays a take away game.']),
        frame: young ? 'First ' + v.f + '. Now ' + v.n + '.' : v.f + ' ' + sym(v.op) + ' [] = ' + v.n,
        picture: firstNow(v.f, v.n, add), ans: [String(c)],
        steps: [
          { text: 'Count the counters first.', change: 'first ' + v.f, say: 'First there ' + (v.f === 1 ? 'is 1.' : 'are ' + v.f + '.') },
          { text: 'Count the counters now.', change: 'now ' + v.n, say: 'Now there ' + (v.n === 1 ? 'is 1.' : 'are ' + v.n + '.') },
          add ? { text: 'Count the new yellow counters.', change: v.f + ' + ' + c + ' = ' + v.n, say: c + (c === 1 ? ' was added.' : ' were added.') }
            : { text: 'Count the ones crossed out.', change: v.f + ' ' + MINUS + ' ' + c + ' = ' + v.n, say: c + (c === 1 ? ' was taken away.' : ' were taken away.') }],
        mistake: v.n + (add ? ' = said how many now, not how many were added.' : ' = said how many are left, not how many were taken away.'),
        meta: { f: v.f, n: v.n, op: v.op, max: Math.max(v.f, v.n) }
      };
    },
    demo: [
      { label: 'PK, first 3, now 5', params: { grade: 'PK', op: '+' }, values: { f: 3, n: 5, op: '+' }, src: 'PK4 · How many did I add? · You Do: "First 3 cubes. Now 5. Circle how many were added." (numbers exact, counters for cubes)' },
      { label: 'PK, first 6, now 4', params: { grade: 'PK', op: MINUS }, values: { f: 6, n: 4, op: MINUS }, src: 'PK4 · How many did I take away? · We Do: "First 6 cubes. Now 4. How many were taken away?" (exact)' },
      { label: 'K, first 6, now 9', params: { grade: 'K', op: '+', tier: 2 }, values: { f: 6, n: 9, op: '+' }, src: 'PK4 · How many did I add? · We Do: "First there were 6. Now there are 9. How many were added?" (exact)' }]
  });

  // ------------------------------------------------------------ 14. balance: a + b = c + [] (same sum, same difference)
  // the bar picture: two bars of the same length, a | b on top and c | ? below (addition only)
  function barPair(a, b, c, x) {
    var W = 400, h = 60, tot = a + b, u = W / tot, body = '';
    [['top', [a, b], [fmt(a), fmt(b)]], ['bottom', [c, x], [fmt(c), '?']]].forEach(function (row, k) {
      var y = 6 + k * (h + 14), xx = 6;
      row[1].forEach(function (val, i) {
        var w = val * u;
        body += '<g data-part="' + row[0] + (i + 1) + '"><rect x="' + xx.toFixed(2) + '" y="' + y + '" width="' + w.toFixed(2) + '" height="' + h + '" fill="' + (k ? PART : WHOLE) + '" stroke="#222" stroke-width="2"/>' +
          '<text x="' + (xx + w / 2).toFixed(2) + '" y="' + (y + h / 2 + 10) + '" ' + F + ' font-size="26" font-weight="700" text-anchor="middle"' + (row[2][i] === '?' ? ' fill="' + NAVY + '"' : '') + '>' + row[2][i] + '</text></g>';
        xx += w;
      });
    });
    return svgWrap(W + 12, 2 * h + 26, body, 'two equal bars');
  }
  // a tier is all + (with the two bars) or all - (no picture): one model per tier
  var BAL_TIERS = [{ D: 2, op: '+', simple: 1 }, { D: 2, op: MINUS, simple: 1 }, { D: 3, op: '+' }, { D: 4, op: '+' }, { D: 3, op: MINUS }, { D: 4, op: MINUS }];
  Regen.register('addsub_balance', {
    label: 'Missing number: both sides equal', grades: ['G4'],
    defaults: { G4: 2 },
    tiers: function () { return BAL_TIERS; },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 800; tries++) {
        var op = t.op || P.op || '+', a = K.randD(r, t.D), b = K.randD(r, r() < 0.4 ? Math.max(2, t.D - 1) : t.D);
        if (op !== '+' && a <= b) { var y = a; a = b; b = y; }
        var form = op === '+' ? 0 : ri(r, 1, 2), k = pick(r, [-4, -3, -2, -1, 1, 2, 3, 4, 5]);
        if (r() < 0.3) { var base = form === 2 ? b : a, U = Math.pow(10, nd(base) - 1); k = Math.round(base / U) * U - base; if (!k) continue; } // to a round number
        var c = form === 2 ? b + k : a + k, x = op === '+' ? a + b - c : form === 1 ? c - (a - b) : (a - b) + c;
        if (c < 1 || x < 1 || a === b || [a, b, c].indexOf(x) >= 0 || nd(c) > t.D + (form === 2 ? 0 : 1)) continue;
        if (op === '+' && (Math.min(c, x) / (a + b) < 0.2 || Math.min(a, b) / (a + b) < 0.2)) continue; // the bar parts hold their labels
        return { a: a, b: b, c: c, op: op, form: form };
      }
      throw new Error('addsub_balance');
    },
    build: function (v) {
      var add = v.op === '+', s = sym(add ? '+' : '-'), A = fmt(v.a), B = fmt(v.b), C = fmt(v.c);
      var x = add ? v.a + v.b - v.c : v.form === 1 ? v.c - (v.a - v.b) : (v.a - v.b) + v.c, X = fmt(x);
      var frame = v.form === 2 ? A + ' ' + s + ' ' + B + ' = [] ' + s + ' ' + C : A + ' ' + s + ' ' + B + ' = ' + C + ' ' + s + ' []';
      var from = v.form === 2 ? v.b : v.a, k = v.c - from, K2 = Math.abs(k), dir = k > 0 ? ' more' : ' less';
      var other = v.form === 2 ? v.a : v.b, otherX = add ? other - k : other + k;
      var steps = [
        { text: 'Compare ' + fmt(from) + ' and ' + C + '.', change: C + ' is ' + K2 + dir + ' than ' + fmt(from), say: C + ' is ' + K2 + dir + ' than ' + fmt(from) + '.' },
        add ? { text: 'Same total: change the other number the other way.', change: B + (k > 0 ? ' ' + MINUS + ' ' : ' + ') + K2 + ' = ' + X, say: 'One number goes up, so the other goes down by the same.' }
          : { text: 'Same difference: change the other number the same way.', change: fmt(other) + (k > 0 ? ' + ' : ' ' + MINUS + ' ') + K2 + ' = ' + X, say: 'Both numbers move the same way. The difference stays the same.' },
        { text: 'Check that both sides are equal.', change: frame.replace('[]', X), say: 'Both sides are ' + fmt(add ? v.a + v.b : v.a - v.b) + '.' }];
      var wrongX = add ? other + k : other - k;
      return {
        prompt: 'Find the missing number.', frame: frame, picture: add ? barPair(v.a, v.b, v.c, x) : '', ans: [X], steps: steps,
        mistake: wrongX > 0 && wrongX !== x ? fmt(wrongX) + (add ? ' = changed both numbers the same way.' : ' = changed the numbers in opposite ways.') : fmt(add ? v.a + v.b : v.a - v.b) + ' = wrote the value of the left side.',
        meta: { a: v.a, b: v.b, c: v.c, op: v.op, form: v.form, otherX: otherX, max: Math.max(v.a, v.b, v.c) }
      };
    },
    demo: [
      { label: 'G4, 47 + 74 = 46 + []', params: { grade: 'G4', tier: 0 }, values: { a: 47, b: 74, c: 46, op: '+', form: 0 }, src: 'Grade 4 · Find missing numbers · I Do: 47 + 74 = 46 + □ (exact)' },
      { label: 'G4, 563 − 99 = [] − 100', params: { grade: 'G4' }, values: { a: 563, b: 99, c: 100, op: MINUS, form: 2 }, src: 'Grade 4 · Find missing numbers · We Do: 563 − 99 = □ − 100 (exact)' },
      { label: 'G4, 2,342 − 676 = 2,542 − []', params: { grade: 'G4', tier: 3 }, values: { a: 2342, b: 676, c: 2542, op: MINUS, form: 1 }, src: 'Grade 4 · Find missing numbers · You Do: 2,342 − 676 = 2,542 − □ (exact)' }]
  });

  // ------------------------------------------------------------ 10c. complete the part-whole model (boxes in the circles)
  // "Complete the part-whole model." (K to G2, about 20 lesson problems): the whole on top, the parts below; the parts
  // to find are answer boxes in their circles (<foreignObject data-slot="i">, meta.slots, like addsub_lessmore).
  //   teen1   16 is 10 and []                     K
  //   teen2   16 is [] and []  (10 and the ones)   K, G1
  //   tens    46 is [] and []  (tens and ones)     G1, G2
  //   flex    46 is 30 and []  (another split)     G1, G2
  //   hund    365 is [] and [] (hundreds and the rest)  G2
  //   flex3   365 is 200 and []                    G2
  var PW_TIERS = [{ k: 'teen1', simple: 1 }, { k: 'teen2', simple: 1 }, { k: 'tens', simple: 1 }, { k: 'flex' }, { k: 'hund', simple: 1 }, { k: 'flex3' }];
  function pwModel(whole, p1, p2) {
    var r = 50, gap = 64, W = 4 * r + gap + 8, wx = W / 2, wy = 4 + r, py = wy + 2.5 * r, x1 = 4 + r, x2 = 4 + 3 * r + gap, body = '', slot = 0;
    body += '<line x1="' + wx + '" y1="' + wy + '" x2="' + x1 + '" y2="' + py + '" stroke="#222" stroke-width="2"/>';
    body += '<line x1="' + wx + '" y1="' + wy + '" x2="' + x2 + '" y2="' + py + '" stroke="#222" stroke-width="2"/>';
    body += circ(wx, wy, r, whole, WHOLE, 'whole');
    [[x1, p1, 'part1'], [x2, p2, 'part2']].forEach(function (c) {
      if (c[1] !== '[]') { body += circ(c[0], py, r, c[1], '#fff', c[2]); return; }
      body += '<g data-part="' + c[2] + '"><circle cx="' + c[0] + '" cy="' + py + '" r="' + r + '" fill="#fff" stroke="#222" stroke-width="2.2"/></g>' +
        '<foreignObject data-slot="' + (slot++) + '" x="' + (c[0] - 38) + '" y="' + (py - 27) + '" width="76" height="54"></foreignObject>';
    });
    return svgWrap(W, py + r + 4, body, 'part-whole model');
  }
  Regen.register('addsub_pwmodel', {
    label: 'Complete the part-whole model', grades: ['K', 'G1', 'G2'], kindParam: 'k',
    defaults: { K: 1, G1: 2, G2: 4 },
    tiers: function (P) { return PW_TIERS.filter(function (t) { return ({ K: 'teen1 teen2', G1: 'teen1 teen2 tens flex', G2: 'teen2 tens flex hund flex3' })[P.grade].split(' ').indexOf(t.k) >= 0; }); },
    defaultTier: function (P, list) { var want = { K: 'teen2', G1: 'tens', G2: 'hund' }[P.grade]; for (var i = 0; i < list.length; i++) if (list[i].k === want) return i; return 1; },
    pick: function (r, t) {
      for (var tries = 0; tries < 400; tries++) {
        var w, a;
        if (t.k === 'teen1' || t.k === 'teen2') { w = ri(r, 11, 19); a = 10; }
        else if (t.k === 'tens') { w = ri(r, 21, 99); if (w % 10 === 0) continue; a = w - w % 10; }
        else if (t.k === 'flex') { w = ri(r, 31, 99); if (w % 10 === 0) continue; a = ri(r, 1, Math.floor(w / 10) - 1) * 10; }
        else if (t.k === 'hund') { w = ri(r, 101, 999); if (w % 100 < 11) continue; a = w - w % 100; }
        else { w = ri(r, 201, 999); if (w % 100 < 11) continue; a = ri(r, 1, Math.floor(w / 100) - 1) * 100; }
        return { w: w, a: a, k: t.k };
      }
      throw new Error('addsub_pwmodel');
    },
    build: function (v, P) {
      var b = v.w - v.a, W = fmt(v.w), A = fmt(v.a), B = fmt(b), both = v.k === 'teen2' || v.k === 'tens' || v.k === 'hund';
      var big = v.k === 'hund' || v.k === 'flex3' ? 'hundreds' : 'tens', unit = v.k === 'hund' || v.k === 'flex3' ? 100 : 10;
      var steps = both ? [
        { text: 'Look at the whole: ' + W + '.', change: 'whole ' + W, say: 'The whole is ' + W + '.' },
        { text: 'One part is the ' + big + '.', change: A, say: W + ' has ' + Math.floor(v.w / unit) + ' ' + (unit === 100 ? 'hundreds' : 'tens') + '. That is ' + A + '.' },
        { text: 'The other part is the rest.', change: B, say: W + ' is ' + A + ' and ' + B + '.' },
        { text: 'Write both parts.', change: A + ' and ' + B, say: A + ' + ' + B + ' = ' + W + '.' }] : [
        { text: 'Look at the whole and the part.', change: 'whole ' + W + ', part ' + A, say: 'The whole is ' + W + '. One part is ' + A + '.' },
        { text: 'Take the part from the whole.', change: W + ' − ' + A + ' = ' + B, say: 'What do we add to ' + A + ' to make ' + W + '?' },
        { text: 'Write the missing part.', change: B, say: W + ' is ' + A + ' and ' + B + '.' }];
      var wrong = v.k === 'flex' || v.k === 'flex3' ? fmt(v.w % unit) + ' = wrote only the ' + (unit === 100 ? 'tens and ones' : 'ones') + '; ' + A + ' and ' + fmt(v.w % unit) + ' make ' + fmt(v.a + v.w % unit) + ', not ' + W + '.'
        : v.k === 'teen1' ? fmt(v.w - 1) + ' = counted the whole, not the part.'
        : Math.floor(v.w / unit) !== b ? Math.floor(v.w / unit) + ' and ' + B + ' = wrote the digit, not its value: ' + Math.floor(v.w / unit) + ' ' + (unit === 100 ? 'hundreds' : 'tens') + ' is ' + A + '.'
        : W + ' = wrote the whole in a part circle; the parts are ' + A + ' and ' + B + '.';
      return {
        prompt: 'Complete the part-whole model.', frame: '', picture: pwModel(W, both ? '[]' : A, '[]'),
        ans: both ? [A, B] : [B], join: ' and ', steps: steps, mistake: wrong,
        meta: { w: v.w, a: v.a, max: v.w, slots: both ? 2 : 1, answerText: both ? A + ' and ' + B : B }
      };
    },
    demo: [
      { label: 'K, 16 is 10 and []', params: { grade: 'K', tier: 0 }, values: { w: 16, a: 10, k: 'teen1' }, src: 'KG · Understand 14, 15 and 16 · "Complete the part-whole model. 16 is 10 and []." (exact)' },
      { label: 'G1, 48 in tens and ones', params: { grade: 'G1', tier: 2 }, values: { w: 48, a: 40, k: 'tens' }, src: 'Grade 1 · Break apart numbers to 100 · "Complete the part-whole model." 40 and 8 (exact)' },
      { label: 'G1, 46 is 30 and []', params: { grade: 'G1', tier: 3 }, values: { w: 46, a: 30, k: 'flex' }, src: 'Grade 1 · Flexibly break apart numbers · "Complete the part-whole model. 46 = 30 + []" (exact)' }]
  });

  // ======================================================================== round 1 for the lesson problems (L2, 11 Dec)
  // The rules file sends a type only the grade and the lesson problem's size (coverage_strands.params_for), so a lesson
  // form that must stay (its operation, the whole first, "Double 4 is []." ...) is a type name of its own: a variant is
  // the same generator with that form fixed.
  function variant(name, base, fixed, extra) {
    var B = Regen.TYPES[base], merge = function (P) { return Object.assign({}, P, fixed); };
    var def = {
      label: B.label, grades: B.grades, defaults: B.defaults, kindParam: B.kindParam,
      tiers: function (P) { return B.tiers(merge(P)); },
      pick: function (r, t, P) { return B.pick(r, t, merge(P)); },
      build: function (v, P) { return B.build(v, merge(P)); }
    };
    if (B.defaultTier) def.defaultTier = function (P, list) { return B.defaultTier(merge(P), list); };
    Regen.register(name, Object.assign(def, extra || {}));
  }
  variant('addsub_bondwf', 'addsub_bond', { form: 'wf' }, { label: 'Number bonds: the whole first (8 = 3 + [])' });
  variant('addsub_bondmake', 'addsub_bond', { form: 'make' }, { label: 'Number bonds: 3 and [] make 8' });
  variant('addsub_doubleis', 'addsub_double', { form: 'is' }, { label: 'Doubles: Double 4 is []' });
  variant('addsub_doubleinv', 'addsub_double', { form: 'inv' }, { label: 'Doubles: Double [] is 8', grades: ['K', 'G1'] });
  variant('addsub_doubleis2', 'addsub_double', { form: 'is2' }, { label: 'Doubles: Double 4 is [], 4 + 4 = []', grades: ['K'] }); // K: the two lines fit the card with the ten frames
  variant('addsub_counton', 'addsub_numberline', { form: 'start', op: '+' }, { label: 'Start at a number. Count on.', grades: ['K', 'G1', 'G2'] });
  variant('addsub_countback', 'addsub_numberline', { form: 'start', op: MINUS }, { label: 'Start at a number. Count back.', grades: ['K', 'G1', 'G2'] });

  // ------------------------------------------------------------ 15. a bare fact or calculation: 9 + 7 = [], 55 + 37 = []
  // The lessons' Check boxes and "Find 18 - 8." problems: one line, no picture. Kinds, easiest first:
  //   w5 within 5 | w10 within 10 | w20 across 10 (9 + 7, 14 - 5) | 2d1 a 2-digit number and ones, no new ten (34 + 5)
  //   2d1x across a ten (38 + 5) | 2d10 add or take tens (45 + 30) | 2d2 two 2-digit numbers, no exchange | 2d2x one exchange
  //   3d2x a 3-digit and a 2-digit number, one exchange in the ones (the Harder step after 2d2x)
  // P.kind (fixed by the variant): 'fact' facts and a 2-digit number with ones (addsub_add, addsub_sub); 'two' two
  // 2-digit numbers (addsub_add2, addsub_add2x, addsub_sub2, addsub_sub2x: Same without or with an exchange, P.ex);
  // 'all' every kind (addsub_diffis)
  var CALC_ALL = ['w5', 'w10', 'w20', '2d1', '2d1x', '2d10', '2d2', '2d2x', '3d2x'];
  var CALC_KIND = { fact: CALC_ALL.slice(0, 5), two: CALC_ALL.slice(5), all: CALC_ALL };
  function calcTiers(P) { return CALC_KIND[P.kind || 'fact'].map(function (k) { return { k: k, simple: 1 }; }); }
  function calcDefault(P, list) {
    var want = P.kind === 'two' ? (P.ex ? '2d2x' : '2d2') : P.kind === 'all' ? { K: 'w10', G1: 'w20', G2: '2d1x', G3: '2d2', G4: '2d2' }[P.grade] : { K: 'w10', G1: 'w20', G2: 'w20', G3: 'w20', G4: 'w20' }[P.grade];
    for (var i = 0; i < list.length; i++) if (list[i].k === want) return i;
    return 1;
  }
  function calcPick(r, k, op) {
    var add = op === '+';
    for (var tries = 0; tries < 2000; tries++) {
      var a, b;
      if (k === 'w5' || k === 'w10') {
        var top = k === 'w5' ? ri(r, 2, 5) : ri(r, 6, 10);
        b = ri(r, 1, top - 1); a = add ? top - b : top;
      } else if (k === 'w20') {
        if (add) { a = ri(r, 2, 9); b = ri(r, 2, 9); if (a + b < 11) continue; }
        else { a = ri(r, 11, 18); b = ri(r, 2, 9); if (a - b >= 10) continue; }
      } else if (k === '2d1' || k === '2d1x') {
        a = ri(r, 21, 98); b = ri(r, 2, 9);
        var cr = add ? a % 10 + b >= 10 : a % 10 < b;
        if (cr !== (k === '2d1x') || (add && a + b > 99) || a % 10 === 0) continue;
      } else if (k === '2d10') {
        a = ri(r, 11, 89); b = 10 * ri(r, 1, 8);
        if (a % 10 === 0 || (add ? a + b > 99 || a + b <= 20 : b >= a || a <= 20)) continue;
      } else if (k === '3d2x') {
        a = ri(r, 101, 899); b = ri(r, 11, 89);
        if (a % 10 === 0 || b % 10 === 0) continue;
        var t1 = Math.floor(a / 10) % 10, t2 = Math.floor(b / 10) % 10;
        if (add ? a % 10 + b % 10 < 10 || t1 + t2 + 1 >= 10 : a % 10 >= b % 10 || t1 - 1 < t2) continue; // one exchange, in the ones
      } else {
        a = ri(r, 21, 89); b = ri(r, 11, 78);
        if (a % 10 === 0 || b % 10 === 0) continue;
        if (!add && b >= a) { var x = a; a = b; b = x; }
        if (!add && a === b) continue;
        var ex = add ? a % 10 + b % 10 >= 10 : a % 10 < b % 10;
        if (ex !== (k === '2d2x') || (add && a + b > 99)) continue;
      }
      if (b < 1 || calc(a, op, b) < 0 || !add && a === b) continue;
      return { a: a, b: b, op: op };
    }
    throw new Error('addsub_calc ' + k);
  }
  function calcSteps(k, a, op, b) {
    var add = op === '+', ans = calc(a, op, b), S = sym(op), big = Math.max(a, b), small = Math.min(a, b), seq = [];
    var last = { text: 'Write the answer.', change: fmt(a) + ' ' + S + ' ' + fmt(b) + ' = ' + fmt(ans), say: fmt(a) + (add ? ' plus ' : ' minus ') + fmt(b) + ' is ' + fmt(ans) + '.' };
    if (k === 'w5' || k === 'w10') {
      for (var i = 1; i <= (add ? small : b); i++) seq.push(add ? big + i : a - i);
      return [{ text: add ? 'Start at the bigger number.' : 'Start at ' + a + '.', change: 'start at ' + (add ? big : a), say: add ? 'Put ' + big + ' in your head.' : 'Put ' + a + ' in your head.' },
        { text: (add ? 'Count on ' : 'Count back ') + (add ? small : b) + '.', change: seq.join(', '), say: 'One finger for each number.' }, last];
    }
    if (k === 'w20') {
      if (add) return [{ text: 'Make 10 first.', change: big + ' + ' + (10 - big) + ' = 10', say: big + ' and ' + (10 - big) + ' make 10.' },
        { text: 'Add the rest.', change: '10 + ' + (small - (10 - big)) + ' = ' + ans, say: 'Split ' + small + ' into ' + (10 - big) + ' and ' + (small - (10 - big)) + '.' }, last];
      return [{ text: 'Take away to get to 10.', change: a + ' ' + MINUS + ' ' + (a - 10) + ' = 10', say: 'Split ' + b + ' into ' + (a - 10) + ' and ' + (b - (a - 10)) + '.' },
        { text: 'Take away the rest.', change: '10 ' + MINUS + ' ' + (b - (a - 10)) + ' = ' + ans, say: 'Then take away ' + (b - (a - 10)) + ' more.' }, last];
    }
    if (k === '2d1') return [{ text: (add ? 'Add the ones.' : 'Take away the ones.'), change: a % 10 + ' ' + S + ' ' + b + ' = ' + calc(a % 10, op, b), say: 'Only the ones change.' },
      { text: 'The tens stay the same.', change: Math.floor(a / 10) + ' tens', say: 'We do not make a new ten.' }, last];
    if (k === '2d1x') {
      var ten = add ? a + 10 - a % 10 : a - a % 10, first = Math.abs(ten - a);
      return [{ text: add ? 'Add to the next ten.' : 'Take away to the ten.', change: fmt(a) + ' ' + S + ' ' + first + ' = ' + fmt(ten), say: 'Split ' + b + ' into ' + first + ' and ' + (b - first) + '.' },
        { text: add ? 'Add the rest.' : 'Take away the rest.', change: fmt(ten) + ' ' + S + ' ' + (b - first) + ' = ' + fmt(ans), say: 'Then ' + (b - first) + ' more.' }, last];
    }
    if (k === '2d10') return [{ text: add ? 'Add the tens.' : 'Take away the tens.', change: Math.floor(a / 10) + ' tens ' + S + ' ' + b / 10 + ' tens = ' + Math.floor(ans / 10) + ' tens', say: 'Count in tens.' },
      { text: 'The ones stay the same.', change: a % 10 + ' ones', say: 'Only the tens change.' }, last];
    var o1 = a % 10, o2 = b % 10, t1 = Math.floor(a / 10) % 10, t2 = Math.floor(b / 10) % 10, ta = Math.floor(ans / 10) % 10;
    var hund = k === '3d2x' ? [{ text: 'The hundreds stay the same.', change: Math.floor(a / 100) + ' hundreds', say: 'No exchange in the tens.' }] : [];
    if (k === '2d2') return [{ text: add ? 'Add the ones.' : 'Subtract the ones.', change: o1 + ' ' + S + ' ' + o2 + ' = ' + calc(o1, op, o2), say: 'Start with the ones.' },
      { text: add ? 'Add the tens.' : 'Subtract the tens.', change: t1 + ' ' + S + ' ' + t2 + ' = ' + ta, say: 'Then the tens.' }, last];
    if (add) return [{ text: 'Add the ones. Exchange 10 ones for 1 ten.', change: o1 + ' + ' + o2 + ' = ' + (o1 + o2), say: (o1 + o2) + ' ones is 1 ten and ' + (o1 + o2 - 10) + ' ones.' },
      { text: 'Add the tens and the new ten.', change: t1 + ' + ' + t2 + ' + 1 = ' + ta, say: 'Do not forget the new ten.' }].concat(hund, [last]);
    return [{ text: 'Not enough ones. Exchange 1 ten for 10 ones.', change: (o1 + 10) + ' ' + MINUS + ' ' + o2 + ' = ' + (o1 + 10 - o2), say: 'We cannot take ' + o2 + ' from ' + o1 + '.' },
      { text: 'Subtract the tens. One ten is gone.', change: (t1 - 1) + ' ' + MINUS + ' ' + t2 + ' = ' + ta, say: 'We used one ten.' }].concat(hund, [last]);
  }
  function calcMistake(k, a, op, b) {
    var ans = calc(a, op, b);
    if (k === '2d2x' || k === '3d2x') return fmt(noExchange(a, b, op)) + (op === '+' ? ' = forgot the new ten.' : ' = took the smaller digit from the bigger.');
    if (k === '2d1x') return fmt(op === '+' ? ans - 10 : ans + 10) + (op === '+' ? ' = did not make the new ten.' : ' = did not take a ten.');
    if (k === '2d10') return fmt(calc(a, op, b / 10)) + ' = ' + (op === '+' ? 'added' : 'took away') + ' ones, not tens.';
    if (k === '2d2') return fmt(op === '+' ? Math.abs(a - b) : a + b) + (op === '+' ? ' = subtracted instead of adding.' : ' = added instead of subtracting.');
    return fmt(op === '+' ? ans - 1 : ans + 1) + ' = counted the start number.';
  }
  Regen.register('addsub_add', {
    label: 'Add: a fact or a calculation', grades: ['K', 'G1', 'G2', 'G3', 'G4'],
    defaults: {},
    tiers: calcTiers, defaultTier: calcDefault,
    pick: function (r, t, P) { return calcPick(r, t.k, P.op || '+'); },
    build: function (v, P) {
      var k = 'w5', ans = calc(v.a, v.op, v.b);
      // the kind from the numbers (the same test as pick)
      var add = v.op === '+', top = add ? v.a + v.b : v.a, other = add ? Math.min(v.a, v.b) : v.b;
      if (top <= 5) k = 'w5'; else if (top <= 10) k = 'w10'; else if (top <= 20) k = 'w20';
      else if (other < 10) k = (add ? v.a % 10 + v.b >= 10 : v.a % 10 < v.b) ? '2d1x' : '2d1';
      else if (other % 10 === 0 || add && Math.max(v.a, v.b) % 10 === 0) k = '2d10';
      else if (Math.max(v.a, v.b) > 99) k = '3d2x';
      else k = (add ? v.a % 10 + v.b % 10 >= 10 : v.a % 10 < v.b % 10) ? '2d2x' : '2d2';
      var e = fmt(v.a) + ' ' + sym(v.op) + ' ' + fmt(v.b);
      if (P.form === 'diff') {
        // "Find the difference." The difference between 7 and 4 is [].
        var st = calcSteps(k, v.a, v.op, v.b);
        st.unshift({ text: 'The difference: take the smaller from the bigger.', change: e, say: 'Difference means subtract.' });
        if (st.length > 4) st.splice(1, 1);
        st[st.length - 1] = { text: 'Write the difference.', change: e + ' = ' + fmt(ans), say: 'The difference between ' + fmt(v.a) + ' and ' + fmt(v.b) + ' is ' + fmt(ans) + '.' };
        return {
          prompt: 'Find the difference.', frame: 'The difference between ' + fmt(v.a) + ' and ' + fmt(v.b) + ' is [].', picture: '', ans: [fmt(ans)], steps: st,
          mistake: fmt(v.a + v.b) + ' = added, not found the difference.', meta: { a: v.a, b: v.b, op: v.op, k: k, max: Math.max(v.a, v.b) }
        };
      }
      return {
        prompt: 'Find ' + e + '.', frame: e + ' = []', picture: '', ans: [fmt(ans)], steps: calcSteps(k, v.a, v.op, v.b),
        mistake: calcMistake(k, v.a, v.op, v.b), meta: { a: v.a, b: v.b, op: v.op, k: k, max: Math.max(v.a, v.b, ans) }
      };
    }
  });
  variant('addsub_sub', 'addsub_add', { op: MINUS }, { label: 'Subtract: a fact or a calculation' });
  variant('addsub_add2', 'addsub_add', { kind: 'two', ex: 0 }, { label: 'Add two 2-digit numbers (no exchange)', grades: ['G1', 'G2', 'G3', 'G4'] });
  variant('addsub_add2x', 'addsub_add', { kind: 'two', ex: 1 }, { label: 'Add two 2-digit numbers (an exchange)', grades: ['G1', 'G2', 'G3', 'G4'] });
  variant('addsub_sub2', 'addsub_add', { op: MINUS, kind: 'two', ex: 0 }, { label: 'Subtract two 2-digit numbers (no exchange)', grades: ['G1', 'G2', 'G3', 'G4'] });
  variant('addsub_sub2x', 'addsub_add', { op: MINUS, kind: 'two', ex: 1 }, { label: 'Subtract two 2-digit numbers (an exchange)', grades: ['G1', 'G2', 'G3', 'G4'] });
  variant('addsub_diffis', 'addsub_add', { op: MINUS, form: 'diff', kind: 'all' }, { label: 'Find the difference between two numbers' });

  // ------------------------------------------------------------ 16. find the whole (part-whole model, the whole is "?")
  // "Find the whole." Kinds: within 5, within 10, within 20, 2-digit, tens to a 3-digit whole (150 and 130), 3-digit.
  var WHOLE_TIERS = [{ k: 'w5', simple: 1 }, { k: 'w10', simple: 1 }, { k: 'w20', simple: 1 }, { k: '2d', simple: 1 }, { k: 'tens3', simple: 1 }, { k: '3d', simple: 1 }];
  Regen.register('addsub_whole', {
    label: 'Find the whole (part-whole model)', grades: ['K', 'G1', 'G2', 'G3', 'G4'],
    defaults: { K: 1, G1: 2, G2: 3, G3: 4, G4: 4 },
    tiers: function () { return WHOLE_TIERS; },
    pick: function (r, t) {
      for (var tries = 0; tries < 800; tries++) {
        var a, b, w;
        if (t.k === 'w5') { w = ri(r, 2, 5); a = ri(r, 1, w - 1); }
        else if (t.k === 'w10') { w = ri(r, 6, 10); a = ri(r, 1, w - 1); }
        else if (t.k === 'w20') { w = ri(r, 11, 20); a = ri(r, 2, w - 2); }
        else if (t.k === '2d') { w = ri(r, 21, 99); a = ri(r, 11, w - 11); }
        else if (t.k === 'tens3') { w = 10 * ri(r, 11, 99); a = 10 * ri(r, 3, w / 10 - 3); if (w % 100 === 0) continue; }
        else { w = ri(r, 101, 999); a = ri(r, 21, w - 21); if (a % 10 === 0 || (w - a) % 10 === 0) continue; }
        b = w - a;
        if (a === b) continue;
        return { a: a, b: b, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('addsub_whole');
    },
    build: function (v, P) {
      var w = v.a + v.b, A = fmt(v.a), B = fmt(v.b), W = fmt(w), first = P.form === 'first';
      return {
        prompt: first ? 'Put the whole first. Complete.' : P.form === 'parts' ? 'The parts are ' + A + ' and ' + B + '. Write the whole.' : 'Find the whole.',
        frame: first ? '[] = ' + A + ' + ' + B : 'The whole is [].',
        picture: partWhole('?', A, B), ans: [W],
        steps: [
          { text: 'Find the two parts.', change: A + ' and ' + B, say: 'The parts are ' + A + ' and ' + B + '.' },
          { text: 'Add the parts to find the whole.', change: A + ' + ' + B, say: 'Part plus part makes the whole.' },
          { text: first ? 'Write the whole first.' : 'Write the whole.', change: W + ' = ' + A + ' + ' + B, say: 'The whole is ' + W + '.' }],
        mistake: fmt(Math.abs(v.a - v.b)) + ' = subtracted the parts, not added them.', meta: { a: v.a, b: v.b, max: w }
      };
    }
  });
  variant('addsub_wholeparts', 'addsub_whole', { form: 'parts' }, { label: 'The parts are 3 and 5. Write the whole.', grades: ['K', 'G1'] });
  variant('addsub_wholefirst', 'addsub_whole', { form: 'first' }, { label: 'Find the whole and write it first ([] = 5 + 3)', grades: ['K', 'G1'] });

  // ------------------------------------------------------------ 17. add and subtract in a column within 5 (K)
  // Tiers: within 3 and 4 to 5 with objects, then 5 without objects ("Write the answer.").
  // (The lesson's "Write the answer." problems have no Regenerate: the practice page tells problems apart by prompt, frame
  // and answer, and a column drawn as a picture with no objects has only 5 answers.)
  // "Count. Write the answer." The sum goes down (2, + 1, a line) with objects beside it: red counters for the first
  // number, yellow for the number added, or the last ones crossed out for take away. Without objects: "Write the answer."
  var KC_TIERS = [{ k: 'w3', pic: 1, simple: 1 }, { k: 'w5', pic: 1, simple: 1 }, { k: 't5', pic: 0, simple: 1 }];
  function kColumn(a, op, b, pic) {
    var fs = 60, dx = 56, body = '', add = op === '+', s = 52, x0 = 150;
    body += '<g data-part="ctop"><text x="' + (dx + 20) + '" y="64" text-anchor="middle" font-size="' + fs + '" font-weight="700" ' + F + '>' + a + '</text></g>';
    body += '<g data-part="cbot"><text x="22" y="160" text-anchor="middle" font-size="' + fs + '" font-weight="700" ' + F + '>' + sym(op) + '</text>' +
      '<text x="' + (dx + 20) + '" y="160" text-anchor="middle" font-size="' + fs + '" font-weight="700" ' + F + '>' + b + '</text></g>';
    body += '<line x1="2" y1="182" x2="' + (dx + 54) + '" y2="182" stroke="#222" stroke-width="4"/>';
    body += '<rect x="' + (dx - 6) + '" y="192" width="52" height="62" rx="5" fill="none" stroke="#888" stroke-width="2" stroke-dasharray="6 5"/>';
    if (pic) {
      body += '<g data-part="row1">';
      for (var i = 0; i < a; i++) body += counter(x0 + i * s + s / 2, 44, s, RED) + (!add && i >= a - b ? cross(x0 + i * s + s / 2, 44, s) : '');
      body += '</g><g data-part="row2">';
      if (add) for (var j = 0; j < b; j++) body += counter(x0 + j * s + s / 2, 140, s, YEL);
      body += '</g>';
    }
    return svgWrap(pic ? x0 + 5 * s + 4 : dx + 58, 260, body, 'column sum');
  }
  Regen.register('addsub_kcolumn', {
    label: 'Add or take away in a column within 5', grades: ['K'],
    defaults: { K: 1 },
    tiers: function () { return KC_TIERS; },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 300; tries++) {
        var add = P.op ? P.op === '+' : r() < 0.5, top = t.k === 'w3' ? ri(r, 2, 3) : t.k === 't5' ? 5 : ri(r, 4, 5), b = ri(r, 1, top - 1), a = add ? top - b : top;
        if (a < 1 || b < 1) continue;
        return { a: a, b: b, op: add ? '+' : MINUS };
      }
      throw new Error('addsub_kcolumn');
    },
    build: function (v, P, t) {
      var add = v.op === '+', ans = calc(v.a, v.op, v.b), pic = v.pic == null ? true : v.pic;
      return {
        prompt: pic ? 'Count. Write the answer.' : 'Write the answer.', frame: '', picture: kColumn(v.a, v.op, v.b, pic), ans: [String(ans)],
        steps: [
          { text: 'Read from the top. Look at the sign.', change: v.a + ', ' + (add ? 'add ' : 'take away ') + v.b, say: add ? 'The sign is add.' : 'The sign is take away.' },
          pic ? (add ? { text: 'Count all the objects.', change: 'red ' + v.a + ', yellow ' + v.b, say: 'Count the red, then count on the yellow.' }
            : { text: 'Count the ones not crossed out.', change: v.b + ' crossed out', say: 'Do not count the crossed out ones.' })
            : { text: add ? 'Count on with your fingers.' : 'Count back with your fingers.', change: (add ? 'count on ' : 'count back ') + v.b, say: 'One finger for each.' },
          { text: 'Write the answer under the line.', change: v.a + ' ' + sym(v.op) + ' ' + v.b + ' = ' + ans, say: v.a + (add ? ' add ' : ' take away ') + v.b + ' is ' + ans + '.' }],
        mistake: add ? (v.a + v.b + 1 <= 6 ? (ans + 1) + ' = counted 1 too many.' : (ans - 1) + ' = counted 1 too few.') : (v.a + v.b) + ' = added, not taken away.',
        meta: { a: v.a, b: v.b, op: v.op, max: Math.max(v.a, ans), pic: pic }
      };
    }
  });
  // the tier's picture flag reaches build through the values
  (function () { var T = Regen.TYPES.addsub_kcolumn, p0 = T.pick; T.pick = function (r, t, P) { var v = p0(r, t, P); v.pic = !!t.pic; return v; }; })();

  // ------------------------------------------------------------ 18. True or False / Yes or No for a fact said in words
  // "The difference between 11 and 4 is 7. Circle True or False." "8 and 2 are a bond to 10. True or false?"
  // "Tiny says 33 and 77 are complements to 100. Is Tiny right?"
  // A checked Qatar name says the fact; answered from A True, B False (params.ask 'yesno': "Is Noor right?" with A Yes,
  // B No, as the check_* family does: the type names start with check_ so coverage_strands reads the lesson's ask).
  // A false fact is a real common mistake for its kind; the key names it with the right fact.
  var TF_ITEMS = ['True', 'False'], YN_ITEMS = ['Yes', 'No'];
  var TF_TIERS = {
    diff: [{ k: 'w10', simple: 1 }, { k: 'w20', simple: 1 }, { k: '2d', simple: 1 }],
    bond: [{ k: 5, simple: 1 }, { k: 10, simple: 1 }, { k: 100, tens: 1, simple: 1 }, { k: 100, simple: 1 }, { k: 1000, simple: 1 }]
  };
  function tfPick(kind, r, t) {
    var truth = r() < 0.5;
    for (var tries = 0; tries < 500; tries++) {
      var v = { kind: kind, truth: truth, ctx: Math.floor(r() * 1e9) };
      if (kind === 'diff') {
        if (t.k === 'w10') { v.a = ri(r, 4, 10); v.b = ri(r, 1, v.a - 1); }
        else if (t.k === 'w20') { v.a = ri(r, 11, 20); v.b = ri(r, 2, 9); }
        else { v.a = ri(r, 31, 99); v.b = ri(r, 11, v.a - 11); }
        if (v.a - v.b === v.b) continue;
        var d = v.a - v.b;
        // the mistakes: added the numbers, or counted one too many or too few
        v.shown = truth ? d : r() < 0.5 && v.a + v.b <= 99 ? v.a + v.b : d + (r() < 0.5 ? 1 : -1);
        if (!truth && (v.shown === d || v.shown < 0)) continue;
        if (r() < 0.5) { var x = v.a; v.a = v.b; v.b = x; }   // either order: the difference is the same
      } else if (kind === 'bond') {
        var N = t.k;
        if (N === 100 && t.tens) v.a = 10 * ri(r, 1, 9);
        else if (N === 100) { v.a = ri(r, 11, 89); if (v.a % 10 === 0) continue; }
        else if (N === 1000) { v.a = 10 * ri(r, 11, 89); if (v.a % 100 === 0) continue; }
        else v.a = ri(r, 1, N - 1);
        v.N = N; var right = N - v.a;
        if (truth) v.b = right;
        else if (N === 1000) v.b = 1100 - v.a;                                   // 340 and 760: the tens make 10 and the hundreds make 10 too
        else if (N === 100 && !t.tens) v.b = 110 - v.a;                          // 33 and 77: the ones make 10 and the tens make 10 too
        else if (N === 100) v.b = right + (right < 90 ? 10 : -10);
        else v.b = right + (r() < 0.5 && right > 1 ? -1 : 1);
        if (v.b < 1 || v.b === v.a && !truth) continue;
      }
      return v;
    }
    throw new Error('check_as ' + kind);
  }
  function tfBuild(v, P) {
    var r = mulberry(v.ctx || 1), name = K.storyName(r), yn = P.ask === 'yesno', items = yn ? YN_ITEMS : TF_ITEMS;
    var claim, work, rightText, mistake, max;
    if (v.kind === 'diff') {
      var hi = Math.max(v.a, v.b), lo = Math.min(v.a, v.b), d = hi - lo;
      claim = 'The difference between ' + fmt(v.a) + ' and ' + fmt(v.b) + ' is ' + fmt(v.shown) + '.';
      work = 'Subtract the smaller from the bigger.'; rightText = fmt(hi) + ' ' + MINUS + ' ' + fmt(lo) + ' = ' + fmt(d);
      mistake = v.shown === v.a + v.b ? 'Added the numbers.' : 'Counted one too ' + (v.shown > d ? 'many.' : 'few.'); max = hi;
    } else if (v.kind === 'bond') {
      claim = fmt(v.a) + ' and ' + fmt(v.b) + (v.N >= 100 ? ' are complements to ' + fmt(v.N) + '.' : ' are a bond to ' + v.N + '.');
      work = 'Add the two numbers.'; rightText = fmt(v.a) + ' + ' + fmt(v.b) + ' = ' + fmt(v.a + v.b);
      mistake = v.N === 100 && v.a + v.b === 110 && v.a % 10 ? 'The ones make 10, so the tens must make 9.' : v.N === 1000 && v.a + v.b === 1100 && v.a % 100 ? 'The tens make 10, so the hundreds must make 9.'
        : 'The two numbers do not make ' + fmt(v.N) + '.'; max = v.N;
    }
    var truth = v.kind === 'bond' ? v.a + v.b === v.N : v.shown === Math.abs(v.a - v.b);
    var right = truth ? 0 : 1, why = ['', ''];
    why[1 - right] = truth ? 'Checking too fast: ' + rightText + '.' : mistake + ' ' + rightText + '.';
    return {
      prompt: yn ? 'Is ' + name + ' right?' : 'True or False?', story: name + ' says:', frame: claim, picture: '',
      ans: [items[right]], choices: { items: items.slice(), right: right, why: why },
      steps: [
        { text: work, change: rightText, say: 'Work it out first. Then compare.' },
        { text: 'Compare with ' + name + "'s number.", change: truth ? 'the same' : 'not the same', say: truth ? 'The numbers match.' : 'The numbers do not match.' },
        { text: yn ? (truth ? name + ' is right.' : name + ' is not right.') : (truth ? 'So it is true.' : 'So it is false.'), change: items[right], say: 'Circle ' + items[right] + '.' }],
      mistake: truth ? 'Choosing ' + items[1] + ' without working it out: ' + rightText + '.' : mistake + ' ' + rightText + '.',
      meta: { kind: v.kind, truth: truth, max: max }
    };
  }
  ['diff', 'bond'].forEach(function (kind) {
    Regen.register('check_as' + kind, {
      label: 'True or False: ' + ({ diff: 'the difference between two numbers', bond: 'a number bond or complement' })[kind],
      grades: ['K', 'G1', 'G2'], defaults: kind === 'bond' ? { K: 1, G1: 1, G2: 3 } : { K: 1, G1: 1, G2: 2 },
      tiers: function () { return TF_TIERS[kind]; },
      pick: function (r, t) { return tfPick(kind, r, t); },
      build: tfBuild
    });
  });

  // ======================================================================== round 3 (job 5b, 18 Dec)
  // The params come from strands/addsub_params.py (read by coverage_strands.params_for): the lesson's operation, form,
  // kind (tier field k, so Same keeps it) and its own instruction as params.lead ({a}, {b} are this problem's numbers).

  // ------------------------------------------------------------ 19. write the number sentence from a picture (K, G1)
  // "Count the dots. Write the number sentence. [] + [] = []" (red and yellow counters), "7 counters. 2 are taken away.
  // Write the subtraction. [] − [] = []" (the last ones crossed out), "Write the subtraction for the jumps." (hops back on
  // a 0 to 10 line), "Put the whole first. [] = [] + []", "Write the bond. [] + [] = 10". Tiers by the whole: 5, 10, 20.
  // P.form: add (default) | take | jumps | wf | ten
  var SENT_TIERS = [{ lo: 2, hi: 5, simple: 1 }, { lo: 6, hi: 10, simple: 1 }, { lo: 11, hi: 20, simple: 1 }];
  Regen.register('addsub_sentence', {
    label: 'Write the number sentence for the picture', grades: ['K', 'G1'],
    defaults: { K: 1, G1: 1 },
    tiers: function (P) { return P.form === 'ten' ? [{ lo: 5, hi: 5, simple: 1 }, { lo: 10, hi: 10, simple: 1 }, { lo: 20, hi: 20, simple: 1 }] : SENT_TIERS; },
    pick: function (r, t, P) {
      var form = P.form || 'add';
      for (var tries = 0; tries < 400; tries++) {
        var w = ri(r, Math.max(t.lo, 3), t.hi), a, b;
        if (form === 'take' || form === 'jumps') { a = w; b = ri(r, 1, w - 1); if (a - b === b) continue; }
        else { a = ri(r, 1, w - 1); b = w - a; if (a === b && w > 4 || form !== 'ten' && w >= 4 && Math.min(a, b) < 2) continue; } // (2 red cars, never 1 red cars)
        if (b > 10 || (form === 'ten' && a === b)) continue;
        return { a: a, b: b, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('addsub_sentence');
    },
    build: function (v, P) {
      var form = P.form || 'add', take = form === 'take' || form === 'jumps', w = take ? v.a : v.a + v.b, res = take ? v.a - v.b : w;
      var cells = [], i, pic, frame, ans, prompt;
      if (form === 'jumps') pic = jumpLine(0, v.a > 10 ? 20 : 10, v.a, v.b, 'left', true); // the line's labels are its scale
      else {
        if (take) for (i = 0; i < v.a; i++) cells.push({ c: RED, x: i >= v.a - v.b });
        else { for (i = 0; i < v.a; i++) cells.push({ c: RED }); for (i = 0; i < v.b; i++) cells.push({ c: YEL }); }
        pic = frames(cells);
      }
      if (take) { frame = '[] ' + MINUS + ' [] = []'; ans = [String(v.a), String(v.b), String(res)]; prompt = form === 'jumps' ? 'Write the subtraction for the jumps.' : 'Write the subtraction.'; }
      else if (form === 'wf') { frame = '[] = [] + []'; ans = [String(w), String(v.a), String(v.b)]; prompt = 'Write the sentence. Put the whole first.'; }
      else if (form === 'ten') { frame = '[] + [] = ' + w; ans = [String(v.a), String(v.b)]; prompt = 'Count the red. Count the yellow. Write the bond.'; }
      else { frame = '[] + [] = []'; ans = [String(v.a), String(v.b), String(w)]; prompt = 'Write the number sentence.'; }
      var full = take ? v.a + ' ' + MINUS + ' ' + v.b + ' = ' + res : form === 'wf' ? w + ' = ' + v.a + ' + ' + v.b : v.a + ' + ' + v.b + ' = ' + w;
      var steps = form === 'jumps' ? [
        { text: 'Find the start. That is the first number.', change: String(v.a), say: 'The jumps start at ' + v.a + '.' },
        { text: 'Count the jumps back.', change: v.b + ' jumps', say: 'Each jump takes away 1.' },
        { text: 'Write where the jumps land.', change: full, say: v.a + ' take away ' + v.b + ' is ' + res + '.' }]
        : take ? [
        { text: 'Count all the counters. That is the first number.', change: String(v.a), say: 'First there are ' + v.a + '.' },
        { text: 'Count the ones crossed out.', change: v.b + ' taken away', say: v.b + ' are taken away.' },
        { text: 'Count the ones left. Write the subtraction.', change: full, say: res + ' are left.' }]
        : [
        { text: 'Count the red counters.', change: String(v.a), say: 'How many red? ' + v.a + '.' },
        { text: 'Count the yellow counters.', change: String(v.b), say: 'How many yellow? ' + v.b + '.' },
        { text: form === 'wf' ? 'Write the whole first.' : 'Write the parts, then the whole.', change: full, say: v.a + ' and ' + v.b + ' make ' + w + '.' }];
      return {
        prompt: prompt, frame: frame, picture: pic, ans: ans, steps: steps, leak: 'joined', // the words may say the picture's numbers; strands test: never the one worked out
        mistake: take ? (v.a + v.b) + ' = added, not taken away.' : form === 'ten' ? (v.b + 1) + ' = counted one counter twice.' : (w + 1) + ' = counted one counter twice.',
        meta: { a: v.a, b: v.b, w: w, are: v.b === 1 ? 'is' : 'are', res: form === 'ten' ? null : res, form: form, max: w }
      };
    }
  });

  // ------------------------------------------------------------ 20. take away and complete "Now there are []." (K)
  // "8 counters. 3 are taken away. Complete the sentence." "5 frogs. 1 jumps away." "9 apples. 4 are eaten. Cross out 4
  // apples. Count how many are left." "First there were 5. Then 3 were taken away." The lesson's own objects (P.obj) and
  // form (P.form: sentence | cross | cross2 | first); the counters in a ten frame with the ones taken away crossed out.
  var TAKE_OBJ = {
    counters: ['counter', 'is taken away', 'are taken away'], birds: ['bird', 'flies away', 'fly away'], frogs: ['frog', 'jumps away', 'jump away'],
    'children on the bus': ['child', 'gets off', 'get off'], balls: ['ball', 'is taken away', 'are taken away'], apples: ['apple', 'is eaten', 'are eaten'],
    cookies: ['cookie', 'is eaten', 'are eaten'], cars: ['car', 'drives away', 'drive away']
  };
  Regen.register('addsub_takenow', {
    label: 'Take away: Now there are []', grades: ['K'],
    defaults: { K: 1 },
    tiers: function () { return SENT_TIERS; },
    pick: function (r, t) {
      for (var tries = 0; tries < 400; tries++) {
        var a = ri(r, Math.max(t.lo, 3), t.hi), b = ri(r, 1, Math.min(9, a - 1));
        if (a - b === b || a - b === a) continue;
        return { a: a, b: b };
      }
      throw new Error('addsub_takenow');
    },
    build: function (v, P) {
      var obj = TAKE_OBJ[P.obj] ? P.obj : 'counters', O = TAKE_OBJ[obj], form = P.form || 'sentence', res = v.a - v.b, verb = v.b === 1 ? O[1] : O[2];
      var noun = v.b === 1 ? O[0] : obj.replace(' on the bus', '');
      var prompt = form === 'first' ? 'First there were ' + v.a + '. Then ' + v.b + (v.b === 1 ? ' was' : ' were') + ' taken away. Complete the sentence.'
        : form === 'cross2' ? v.a + ' ' + obj + '. Cross out ' + v.b + '. Count how many are left.'
          : v.a + ' ' + obj + '. ' + v.b + ' ' + verb + '.' + (form === 'cross' ? ' Cross out ' + v.b + ' ' + noun + '. Count how many are left.' : ' Complete the sentence.');
      var cells = [];
      for (var i = 0; i < v.a; i++) cells.push({ c: RED, x: i >= v.a - v.b });
      return {
        prompt: prompt, frame: 'Now there are [].', picture: frames(cells), ans: [String(res)],
        steps: [
          { text: 'Count them all. That is the first number.', change: 'First ' + v.a, say: 'First there were ' + v.a + '.' },
          { text: 'Cross out the ones taken away.', change: v.b + ' crossed out', say: 'Then ' + v.b + (v.b === 1 ? ' was' : ' were') + ' taken away.' },
          { text: 'Count the ones left.', change: 'Now there are ' + res + '.', say: v.a + ' take away ' + v.b + ' is ' + res + '.' }],
        mistake: (v.a + v.b) + ' = added, not taken away.', meta: { a: v.a, b: v.b, obj: obj, form: form, max: v.a }
      };
    }
  });

  // ------------------------------------------------------------ 21. work it out and count the exchanges (G2, G3)
  // "Work out 754 + 66. How many exchanges?" "Find 834 − 157. Count the exchanges." Both answers in boxes. Tiers (k):
  // two 2-digit numbers, a 3-digit and a 2-digit number, two 3-digit numbers, two 4-digit numbers; 0 to 3 exchanges.
  var EXCH_TIERS = [{ k: '2d2', D: 2, E: 2, simple: 1 }, { k: '3d2', D: 3, E: 2, simple: 1 }, { k: '3d3', D: 3, E: 3, simple: 1 }, { k: '4d', D: 4, E: 4, simple: 1 }];
  function exchSteps(a, b, op) {
    var add = op === '+', D = Math.max(nd(a), nd(b)), carry = 0, st = [], PL = ['ones', 'tens', 'hundreds', 'thousands'];
    for (var k = 0; k < D; k++) {
      var x = K.digitAt(a, k), y = K.digitAt(b, k), ex;
      if (add) { var s = x + y + carry; ex = s >= 10; st.push({ text: 'Add the ' + PL[k] + '.' + (ex ? ' Exchange 10 for 1.' : ''), change: x + ' + ' + y + (carry ? ' + 1' : '') + ' = ' + s, say: ex ? s + ' ' + PL[k] + ' is 10 or more. Exchange.' : 'No exchange in the ' + PL[k] + '.' }); carry = ex ? 1 : 0; }
      else { var top = x - carry; ex = top < y; st.push({ text: 'Subtract the ' + PL[k] + '.' + (ex ? ' Exchange first.' : ''), change: (ex ? top + 10 : top) + ' ' + MINUS + ' ' + y + ' = ' + ((ex ? top + 10 : top) - y), say: ex ? 'Not enough ' + PL[k] + '. Exchange 1 from the next column.' : 'No exchange in the ' + PL[k] + '.' }); carry = ex ? 1 : 0; }
    }
    return st;
  }
  Regen.register('addsub_exch', {
    label: 'Work it out and count the exchanges', grades: ['G2', 'G3'],
    defaults: { G2: { k: '3d2' }, G3: { k: '3d3' } },
    tiers: function () { return EXCH_TIERS; },
    pick: function (r, t, P) {
      var op = P.op || '+', want = ri(r, 0, op === '+' ? Math.min(2, t.E) + (t.D >= 3 ? 1 : 0) - (t.k === '3d2' ? 1 : 0) : Math.min(2, t.D - 1));
      for (var tries = 0; tries < 3000; tries++) {
        var a = K.randD(r, t.D), b = K.randD(r, t.k === '3d2' ? 2 : t.D);
        if (op === MINUS && a <= b) { if (t.k === '3d2') continue; var x = a; a = b; b = x; }
        if (a === b || a % 10 === 0 || b % 10 === 0) continue;
        if (op === '+' && nd(a + b) > t.D + 1) continue;
        if (exchanges(a, b, op) !== want) { if (tries > 1500) want = exchanges(a, b, op); else continue; }
        return { a: a, b: b, op: op };
      }
      throw new Error('addsub_exch');
    },
    build: function (v) {
      var res = calc(v.a, v.op, v.b), e = exchanges(v.a, v.b, v.op), A = fmt(v.a), B = fmt(v.b), S = sym(v.op);
      var steps = exchSteps(v.a, v.b, v.op);
      steps.push({ text: 'Write the answer. Count the exchanges.', change: fmt(res) + ', ' + e + ' exchange' + (e === 1 ? '' : 's'), say: A + ' ' + (v.op === '+' ? 'plus' : 'minus') + ' ' + B + ' is ' + fmt(res) + '.' });
      if (steps.length > 6) steps.splice(0, steps.length - 6);
      return {
        prompt: 'Work out ' + A + ' ' + S + ' ' + B + '. How many exchanges?', frame: A + ' ' + S + ' ' + B + ' = []\nHow many exchanges? []',
        picture: '', ans: [fmt(res), String(e)], steps: steps,
        mistake: e ? fmt(noExchange(v.a, v.b, v.op)) + (v.op === '+' ? ' = an exchange was not carried.' : ' = took the smaller digit from the greater.') : fmt(v.op === '+' ? Math.abs(v.a - v.b) : v.a + v.b) + ' = used the wrong sign.',
        meta: { a: v.a, b: v.b, op: v.op, ex: e, max: Math.max(v.a, res) }
      };
    }
  });

  // ------------------------------------------------------------ 22. circle the answer to a calculation (K to G4)
  // "Circle the answer to 605 − 48. 643 557 567 553" (circle in place), "Find 803 − 447. Circle the correct answer.
  // a) 444 b) 356 ..." (lettered), "5,368 + ___ = 10,000. Which number is missing?" (form comp), "Circle the difference
  // between 9 and 5." (form diff). Each wrong choice is a real mistake (no exchange, the wrong sign, a place slip).
  var PICK_K = ['w10', 'w20', '2d1', '2d10', '3d1', '3d10', '2d2', '3d2', '3d3', '4d', '5d']; // (3d1, 3d10: a 3-digit number and ones or tens, before two 2-digit numbers)
  var COMP_K = ['comp3', 'comp4', 'comp5', 'comp6'];
  function pickNums(r, k, op) {
    var add = op === '+';
    for (var tries = 0; tries < 3000; tries++) {
      var a, b;
      if (k === 'w10' || k === 'w20') { var c = calcPick(r, k, op); a = c.a; b = c.b; }
      else if (k === '2d1') { c = calcPick(r, r() < 0.5 ? '2d1' : '2d1x', op); a = c.a; b = c.b; }
      else if (k === '2d10') { c = calcPick(r, '2d10', op); a = c.a; b = c.b; }
      else if (k === '2d2') { c = calcPick(r, r() < 0.4 ? '2d2' : '2d2x', op); a = c.a; b = c.b; }
      else if (k === '3d1') { a = ri(r, 101, 989); b = ri(r, 2, 9); }
      else if (k === '3d10') { a = ri(r, 101, 989); b = 10 * ri(r, 2, 9); }
      else if (k === '3d2') { a = ri(r, 101, 989); b = ri(r, 11, 99); if (b % 10 === 0) continue; }
      else if (k === '3d3') { a = ri(r, 101, 999); b = ri(r, 101, 999); }
      else if (k === '4d') { a = ri(r, 1001, 9999); b = ri(r, 1001, 9999); }
      else { a = ri(r, 10001, 99999); b = ri(r, 1001, 9999); }
      if (!add && a < b) { var x = a; a = b; b = x; }
      if (a === b || a % 10 === 0 && k.charAt(0) !== 'w' && k !== '2d10') continue;
      var res = calc(a, op, b);
      if (res <= 0 || (k.charAt(0) === '3' && nd(res) > 3) || (k === '4d' && nd(res) > 4) || (k === '5d' && nd(res) > 5)) continue;
      if (k.charAt(0) !== 'w' && k !== '2d10' && k !== '3d10' && exchanges(a, b, op) === 0 && r() < 0.7) continue;
      return { a: a, b: b };
    }
    throw new Error('addsub_pick ' + k);
  }
  Regen.register('addsub_pick', {
    label: 'Circle the answer to a calculation', grades: ['K', 'G1', 'G2', 'G3', 'G4'],
    defaults: {},
    tiers: function (P) {
      var L = P.form === 'comp' || P.form === 'from' ? COMP_K : PICK_K;
      return L.map(function (k) { return { k: k, simple: 1 }; });
    },
    defaultTier: function (P, list) {
      var want = P.form === 'comp' || P.form === 'from' ? 'comp5' : ({ K: 'w10', G1: 'w20', G2: '3d2', G3: '3d3', G4: '4d' })[P.grade];
      for (var i = 0; i < list.length; i++) if (list[i].k === want) return i;
      return 0;
    },
    pick: function (r, t, P) {
      var op = P.form === 'comp' || P.form === 'from' ? '+' : P.form === 'diff' ? MINUS : (P.op || MINUS), a, b, res;
      if (P.form === 'comp' || P.form === 'from') {
        var w = Math.pow(10, +t.k.slice(4) - 1);
        for (var tries = 0; tries < 500; tries++) { a = ri(r, w / 10 + 1, w - w / 10 - 1); if (a % 10 && (w - a) % 10) break; }
        b = w - a; res = b;
        return { a: a, b: b, w: w, op: '+', res: res, n: P.nc || 4, ord: Math.floor(r() * 1e9) };
      }
      var nb = pickNums(r, t.k, op);
      a = nb.a; b = nb.b; res = calc(a, op, b);
      return { a: a, b: b, op: op, res: res, n: P.nc || 4, ord: Math.floor(r() * 1e9) };
    },
    build: function (v, P) {
      var res = v.res, add = v.op === '+', A = fmt(v.a), B = fmt(v.b), S = sym(v.op), comp = P.form === 'comp' || P.form === 'from', from = P.form === 'from', diff = P.form === 'diff';
      var cand = [];
      if (comp) {
        var D = nd(v.a);
        cand = [[res + 10, 'each digit makes 10: the tens were not exchanged'], [res + 100, 'forgot one exchange in the hundreds'], [res + 110, 'made each place 10, not 9'], [res + Math.pow(10, D - 1), 'one too many in the greatest place'], [res - 10, 'took one ten too many']];
      } else {
        var ne = noExchange(v.a, v.b, v.op);
        if (ne !== res) cand.push([ne, add ? 'did not carry the exchange' : 'took the smaller digit from the greater']);
        cand.push([add ? Math.abs(v.a - v.b) : v.a + v.b, add ? 'subtracted, not added' : 'added, not subtracted']);
        if (res >= 20) cand.push([res + 10, 'one ten too many'], [res - 10, 'one ten too few']);
        if (res >= 200) cand.push([res + 100, 'one hundred too many'], [res - 100, 'one hundred too few']);
        cand.push([res + 1, 'counted one too many'], [res - 1, 'counted one too few']);
      }
      var seen = {}, wrong = [];
      seen[res] = 1;
      cand.forEach(function (c) { if (c[0] > 0 && !seen[c[0]] && wrong.length < v.n - 1) { seen[c[0]] = 1; wrong.push(c); } });
      var rr = mulberry(v.ord || 1), items = [[res, '']].concat(wrong), order = K.shuffle(rr, items.map(function (x, i) { return i; }));
      var list = order.map(function (i) { return items[i]; }), right = order.indexOf(0);
      var e = from ? fmt(v.w) + ' ' + MINUS + ' ' + A : comp ? A + ' + [] = ' + fmt(v.w) : A + ' ' + S + ' ' + B;
      var prompt = from ? 'Find ' + fmt(v.w) + ' ' + MINUS + ' ' + A + '. Circle the answer.' : comp ? A + ' + ? = ' + fmt(v.w) + '. Which number is missing? Circle it.' : diff ? 'Circle the difference between ' + A + ' and ' + B + '.' : 'Circle the answer to ' + e + '.';
      var work = comp ? fmt(v.w) + ' ' + MINUS + ' ' + A + ' = ' + fmt(res) : A + ' ' + S + ' ' + B + ' = ' + fmt(res);
      return {
        prompt: prompt, frame: '', picture: '', ans: [P.style === 'circle' ? fmt(res) : LETTERS_ABC[right]],
        choices: { style: P.style === 'circle' ? 'circle' : undefined, items: list.map(function (x) { return fmt(x[0]); }), right: right, why: list.map(function (x) { return x[1]; }) },
        steps: [
          { text: comp ? 'Find the missing part: subtract.' : diff ? 'The difference: take the smaller from the bigger.' : 'Work it out first.', change: comp ? fmt(v.w) + ' ' + MINUS + ' ' + A : e, say: comp ? 'The whole is ' + fmt(v.w) + '.' : 'Work it out before you look at the choices.' },
          { text: 'Check it.', change: comp ? A + ' + ' + fmt(res) + ' = ' + fmt(v.w) : add ? fmt(res) + ' ' + MINUS + ' ' + B + ' = ' + A : fmt(res) + ' + ' + B + ' = ' + A, say: 'Use the inverse to check.' },
          { text: 'Circle the right answer.', change: work, say: 'The answer is ' + fmt(res) + '.' }],
        mistake: fmt(wrong[0][0]) + ' = ' + wrong[0][1] + '.', meta: { a: v.a, b: v.b, w: v.w, op: v.op, max: Math.max(v.a, v.b, res) }
      };
    }
  });
  var LETTERS_ABC = ['A', 'B', 'C', 'D'];

  // ------------------------------------------------------------ 23. make 10: "9 + 7 is the same as 10 + []." (G1)
  // Tiers: 9 and a small number, 9 or 8 and more, 7 or 6 and more, a teen and ones (19 + 6 is the same as 20 + []).
  // P.two: two sentences on the card, as the lesson has.
  var SAME10_TIERS = [{ k: 'nine', simple: 1 }, { k: 'eight', simple: 1 }, { k: 'six', simple: 1 }, { k: 'teen', simple: 1 }];
  function same10Pick(r, k) {
    for (var tries = 0; tries < 300; tries++) {
      var a = k === 'nine' ? 9 : k === 'eight' ? ri(r, 8, 9) : k === 'six' ? ri(r, 6, 7) : ri(r, 17, 19), up = k === 'teen' ? 20 : 10;
      var b = k === 'nine' ? ri(r, 2, 4) : ri(r, up - a + 1, 9);
      if (a + b <= up || (k === 'eight' && a === 9 && b < 5)) continue;
      return [a, b];
    }
    throw new Error('addsub_same10');
  }
  Regen.register('addsub_same10', {
    label: 'Make 10: 9 + 7 is the same as 10 + []', grades: ['G1'],
    defaults: { G1: 1 },
    tiers: function () { return SAME10_TIERS; },
    pick: function (r, t, P) {
      var x = same10Pick(r, t.k), y = P.two ? same10Pick(r, t.k) : null;
      for (var i = 0; y && i < 20 && y[0] === x[0] && y[1] === x[1]; i++) y = same10Pick(r, t.k);
      return { a: x[0], b: x[1], c: y ? y[0] : 0, d: y ? y[1] : 0 };
    },
    build: function (v, P) {
      var up = v.a > 10 ? 20 : 10, line = function (a, b) { return a + ' + ' + b + ' is the same as ' + up + ' + []'; };
      var two = !!v.c, r1 = v.a + v.b - up, r2 = v.c + v.d - up, give = up - v.a;
      return {
        prompt: two ? 'Complete the sentences.' : 'Complete the sentence.', frame: line(v.a, v.b) + (two ? '\n' + line(v.c, v.d) : ''), picture: '',
        ans: two ? [String(r1), String(r2)] : [String(r1)],
        steps: [{ text: 'Make ' + up + ': ' + v.a + ' needs ' + give + ' more.', change: v.a + ' + ' + give + ' = ' + up, say: 'Take ' + give + ' from ' + v.b + '.' },
          { text: 'Find what is left of ' + v.b + '.', change: v.b + ' ' + MINUS + ' ' + give + ' = ' + r1, say: v.a + ' + ' + v.b + ' is the same as ' + up + ' + ' + r1 + '.' }]
          .concat(two ? [{ text: 'Do the same for the next one.', change: v.c + ' + ' + v.d + ' = ' + up + ' + ' + r2, say: v.c + ' needs ' + (up - v.c) + ' to make ' + up + '.' }] : []),
        mistake: (r1 + 1 === (two ? r2 : r1) ? r1 + 2 : r1 + 1) + ' = gave ' + v.a + ' one too few to make ' + up + '.', meta: { a: v.a, b: v.b, max: v.a + v.b }
      };
    }
  });

  // ------------------------------------------------------------ 24. add or subtract ones, tens or hundreds as units (G1, G2)
  // "7 tens + 6 tens = [] tens", "11 ones − 5 ones = [] ones". P.u: ones | tens | hundreds; P.op. Tiers: within 10,
  // across 10 (a teen), a teen and more (17 tens + 8 tens, 24 tens − 7 tens).
  var UNITS_TIERS = [{ k: 'small', simple: 1 }, { k: 'cross', simple: 1 }, { k: 'big', simple: 1 }];
  Regen.register('addsub_units', {
    label: 'Add or subtract ones, tens or hundreds', grades: ['G1', 'G2'],
    defaults: { G1: 0, G2: 1 },
    tiers: function () { return UNITS_TIERS; },
    pick: function (r, t, P) {
      var add = (P.op || '+') === '+';
      for (var tries = 0; tries < 300; tries++) {
        var a, b;
        if (t.k === 'small') { a = ri(r, 2, 7); b = ri(r, 2, 9 - a); if (!add) { a = ri(r, 4, 9); b = ri(r, 2, a - 1); } }
        else if (t.k === 'cross') { if (add) { a = ri(r, 3, 9); b = ri(r, 11 - a, 9); } else { a = ri(r, 11, 18); b = ri(r, a - 9, 9); } }
        else if (add) { a = ri(r, 12, 19); b = ri(r, 21 - a, 9); } else { a = ri(r, 21, 28); b = ri(r, a - 19, 9); }
        if (b < 2 || a === b || (!add && (a - b === b || a - b < 2))) continue;
        return { a: a, b: b, op: add ? '+' : MINUS };
      }
      throw new Error('addsub_units');
    },
    build: function (v, P) {
      var u = P.u || 'tens', res = calc(v.a, v.op, v.b), S = sym(v.op), add = v.op === '+';
      return {
        prompt: 'Complete.', frame: v.a + ' ' + u + ' ' + S + ' ' + v.b + ' ' + u + ' = [] ' + u, picture: '', ans: [String(res)],
        steps: [{ text: 'Count the ' + u + ' like ones.', change: v.a + ' ' + S + ' ' + v.b, say: v.a + ' ' + u + (add ? ' and ' : ' take away ') + v.b + ' ' + u + '.' },
          { text: (add ? 'Add' : 'Subtract') + ' the numbers.', change: v.a + ' ' + S + ' ' + v.b + ' = ' + res, say: 'The unit stays ' + u + '.' },
          { text: 'Write the ' + u + '.', change: res + ' ' + u, say: 'The answer is ' + res + ' ' + u + '.' }],
        mistake: (add ? Math.abs(v.a - v.b) : v.a + v.b) + ' = ' + (add ? 'subtracted, not added.' : 'added, not subtracted.'), meta: { a: v.a, b: v.b, op: v.op, max: Math.max(v.a, res) }
      };
    }
  });

  // ------------------------------------------------------------ 25. the next 10 (G1, G2)
  // "Write the next 10 after 43." (form after), "Find the next 10. The next 10 after 37 is []. 37 + [] = []" (both),
  // "Draw ones to make the next 10. 84 + [] = 90" (make), "Circle the number that makes the next 10." (pick: a, b, c).
  // Tiers: a teen (to 20), a 2-digit number, a 3-digit number.
  var NEXT_TIERS = [{ k: 'teen', simple: 1 }, { k: '2d', simple: 1 }, { k: '3d', simple: 1 }];
  Regen.register('addsub_nextten', {
    label: 'The next 10', grades: ['G1', 'G2'],
    defaults: { G1: 1, G2: 2 },
    tiers: function () { return NEXT_TIERS; },
    pick: function (r, t) {
      for (var tries = 0; tries < 300; tries++) {
        var a = t.k === 'teen' ? ri(r, 11, 19) : t.k === '2d' ? ri(r, 21, 98) : ri(r, 101, 998);
        if (a % 10 === 0 || a % 10 === 5) continue;
        return { a: a, ord: Math.floor(r() * 1e9) };
      }
      throw new Error('addsub_nextten');
    },
    build: function (v, P) {
      var T = v.a + 10 - v.a % 10, d = T - v.a, A = fmt(v.a), form = P.form || 'make', o = v.a % 10;
      var steps = [{ text: 'Look at the ones digit.', change: A + ' has ' + o + ' ones', say: 'The ones digit is ' + o + '.' },
        { text: 'Count on to the next 10.', change: A + ' + ' + d + ' = ' + fmt(T), say: o + ' and ' + d + ' make 10.' }];
      var out = { prompt: 'Draw ones to make the next 10.', frame: A + ' + [] = ' + fmt(T), picture: '', ans: [String(d)], steps: steps,
        mistake: o + ' = wrote the ones digit, not the ones to make 10.', meta: { a: v.a, t: T, max: T } };
      if (form === 'after') { out.prompt = 'Write the next 10 after ' + A + '.'; out.frame = '[]'; out.ans = [fmt(T)]; out.mistake = fmt(T - 10) + ' = went back to the 10 before.'; steps[1].text = 'Go up to the next 10.'; }
      else if (form === 'both') { out.prompt = 'Find the next 10.'; out.frame = 'The next 10 after ' + A + ' is [].\n' + A + ' + [] = []'; out.ans = [fmt(T), String(d), fmt(T)]; out.mistake = fmt(T - 10) + ' = went back to the 10 before.'; steps.push({ text: 'Write the next 10 and the jump.', change: fmt(T) + '; ' + A + ' + ' + d + ' = ' + fmt(T), say: 'The next 10 is ' + fmt(T) + '.' }); }
      else if (form === 'pick') {
        var items = [[d, ''], [o, 'the ones digit, not the ones to make 10'], [d + 10, 'one ten too many']], rr = mulberry(v.ord || 1), ord = K.shuffle(rr, [0, 1, 2]);
        if (o === d) items[1] = [10 - d === d ? d + 20 : d + 20, 'two tens too many'];
        out.prompt = 'Circle the number that makes the next 10.';
        out.choices = { items: ord.map(function (i) { return String(items[i][0]); }), right: ord.indexOf(0), why: ord.map(function (i) { return items[i][1]; }) };
        out.ans = [LETTERS_ABC[ord.indexOf(0)]];
        out.steps = steps.concat([{ text: 'Circle it.', change: String(d), say: 'The answer is ' + d + '.' }]);
        out.mistake = items[1][0] + ' = ' + items[1][1] + '.';
      }
      return out;
    }
  });

  // ------------------------------------------------------------ 26. two calculations with the same numbers (G1, G2)
  // "Use base 10. 45 + 23 = [] 45 − 23 = []" (form pm), "Does the order matter? 11 + 36 = [] 36 + 11 = []" (swap),
  // "Add. 21 + 13 = [] 17 + 32 = []" (two). Tiers: tens, 2-digit no exchange, an exchange, 3-digit, 3-digit exchange.
  var PAIR_TIERS = [{ k: '2d10', simple: 1 }, { k: '2d', simple: 1 }, { k: '2dx', simple: 1 }, { k: '3d', simple: 1 }, { k: '3dx', simple: 1 }];
  function pairNums(r, k, sub) {
    for (var tries = 0; tries < 2000; tries++) {
      var D = k.charAt(0) === '3' ? 3 : 2, a = K.randD(r, D), b = k === '2d10' ? 10 * ri(r, 1, 8) : K.randD(r, D);
      if (b >= a || a % 10 === 0 || (k !== '2d10' && b % 10 === 0)) continue;
      if (calc(a, '+', b) > (D === 2 ? 99 : 999)) continue;
      var ex = exchanges(a, b, '+') + (sub ? exchanges(a, b, MINUS) : 0), wantX = k === '2dx' || k === '3dx';
      if (wantX ? !ex : ex) continue;
      return [a, b];
    }
    throw new Error('addsub_pair ' + k);
  }
  Regen.register('addsub_pair', {
    label: 'Two calculations with the same numbers', grades: ['G1', 'G2'],
    defaults: { G1: 1, G2: 3 },
    tiers: function () { return PAIR_TIERS; },
    pick: function (r, t, P) {
      var form = P.form || 'pm', x = pairNums(r, t.k, form === 'pm'), y = form === 'two' ? pairNums(r, t.k, false) : null;
      return { a: x[1] > x[0] ? x[1] : x[0], b: Math.min(x[0], x[1]), c: y ? y[0] : 0, d: y ? y[1] : 0, flip: form === 'swap' && r() < 0.5 };
    },
    build: function (v, P) {
      var form = P.form || 'pm', A = fmt(v.a), B = fmt(v.b), l1, l2, r1 = v.a + v.b, r2;
      if (form === 'pm') { l1 = A + ' + ' + B; l2 = A + ' ' + MINUS + ' ' + B; r2 = v.a - v.b; }
      else if (form === 'swap') { l1 = v.flip ? B + ' + ' + A : A + ' + ' + B; l2 = v.flip ? A + ' + ' + B : B + ' + ' + A; r2 = r1; }
      else { l1 = A + ' + ' + B; l2 = fmt(v.c) + ' + ' + fmt(v.d); r2 = v.c + v.d; }
      var steps = [{ text: 'Work out the first one. Ones first.', change: l1 + ' = ' + fmt(r1), say: 'Start with the ones, then the tens.' },
        { text: form === 'pm' ? 'Read the sign. Now subtract.' : form === 'swap' ? 'Swap the numbers. The total stays the same.' : 'Work out the second one.', change: l2 + ' = ' + fmt(r2), say: form === 'pm' ? 'The same numbers, a new sign.' : form === 'swap' ? 'The order does not change the total.' : 'Ones first again.' }];
      return {
        prompt: (form === 'pm' ? 'Use base 10.' : form === 'swap' ? 'Work out both. Are the totals the same?' : 'Add.'), frame: l1 + ' = []\n' + l2 + ' = []', picture: '',
        ans: [fmt(r1), fmt(r2)], steps: steps,
        mistake: form === 'pm' ? fmt(noExchange(v.a, v.b, MINUS) === r2 ? r2 + 10 : noExchange(v.a, v.b, MINUS)) + ' = ' + (noExchange(v.a, v.b, MINUS) === r2 ? 'counted one ten too many.' : 'took the smaller digit from the greater.') : fmt(r2 + 10) + ' = counted one ten too many.',
        meta: { a: v.a, b: v.b, max: Math.max(r1, r2) }
      };
    }
  });

  // ------------------------------------------------------------ 27. which answer is greater? (G3, G4)
  // "Which answer is greater? Circle. 983 + 410 983 + 510" (form two, circle in place), "Circle the calculation with the
  // greatest answer. a) b) c)" (form three, lettered): the same calculation with one place changed, so the student
  // compares without working out. Tiers: 2-digit, 3-digit, 4-digit, 5-digit numbers.
  var GRT_TIERS = [{ D: 2, simple: 1 }, { D: 3, simple: 1 }, { D: 4, simple: 1 }, { D: 5, simple: 1 }];
  Regen.register('addsub_greater', {
    label: 'Which answer is greater?', grades: ['G3', 'G4'],
    defaults: { G3: 1, G4: 2 },
    tiers: function () { return GRT_TIERS; },
    pick: function (r, t, P) {
      var op = P.op || '+', three = P.form === 'three';
      for (var tries = 0; tries < 500; tries++) {
        var a = K.randD(r, t.D), b = K.randD(r, t.D), p = Math.pow(10, ri(r, Math.max(1, t.D - 2), t.D - 1)), up = ri(r, 1, 2);
        if (op === MINUS && a <= b + 2 * p) continue;
        if (K.digitAt(b, Math.round(Math.log10(p))) + (three ? 2 : up) > 9 || K.digitAt(a, Math.round(Math.log10(p))) + 1 > 9) continue;
        var calcs = three ? [[a, b], [a, b + p * 2], [a + p, b]] : [[a, b], [a, b + p * up]]; // (200 more beats 100 more: one greatest)
        return { op: op, c: calcs, ord: Math.floor(r() * 1e9) };
      }
      throw new Error('addsub_greater');
    },
    build: function (v, P) {
      var three = v.c.length === 3, S = sym(v.op), vals = v.c.map(function (x) { return calc(x[0], v.op, x[1]); });
      var best = vals.indexOf(Math.max.apply(null, vals)), rr = mulberry(v.ord || 1), ord = K.shuffle(rr, v.c.map(function (x, i) { return i; }));
      var items = ord.map(function (i) { return fmt(v.c[i][0]) + ' ' + S + ' ' + fmt(v.c[i][1]); }), right = ord.indexOf(best);
      var why = ord.map(function (i) { return i === best ? '' : v.op === MINUS && v.c[i][1] > v.c[0][1] ? 'took away more, so less is left' : 'a smaller number was added'; });
      return {
        prompt: three ? 'Circle the calculation with the greatest answer.' : 'Which answer is greater? Circle.', frame: '', picture: '',
        ans: [three ? LETTERS_ABC[right] : items[right]], choices: { style: three ? undefined : 'circle', items: items, right: right, why: why },
        steps: [{ text: 'Find what is the same.', change: 'one number changes', say: 'Look at each place. Only one number is different.' },
          { text: v.op === '+' ? 'Add more, get more.' : 'Take away less, more is left.', change: items[right], say: 'You do not need to work it out.' },
          { text: 'Check by working it out.', change: items[right] + ' = ' + fmt(vals[best]), say: 'Circle ' + items[right] + '.' }],
        mistake: fmt(Math.min.apply(null, vals)) + ' = chose the smaller answer.', meta: { op: v.op, max: Math.max.apply(null, vals) }
      };
    }
  });

  // ------------------------------------------------------------ 28. round and adjust: + 99, − 999 (G3, G4)
  // "Find 3,241 − 999. Round and adjust. 3,241 − 1,000 = [] So 3,241 − 999 = []". Tiers: 9, 99, 999, 9,999.
  var ADJ_TIERS = [{ k: 9, D: 3, simple: 1 }, { k: 99, D: 4, simple: 1 }, { k: 999, D: 4, simple: 1 }, { k: 9999, D: 5, simple: 1 }];
  Regen.register('addsub_adjust', {
    label: 'Round and adjust (+ 99, − 999)', grades: ['G3', 'G4'],
    defaults: { G3: 1, G4: 2 },
    tiers: function () { return ADJ_TIERS; },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 300; tries++) {
        var a = K.randD(r, t.D);
        if ((P.op || '+') === MINUS && a < 2 * (t.k + 1)) continue;
        if (a % 10 === 0) continue;
        return { a: a, b: t.k, op: P.op || '+' };
      }
      throw new Error('addsub_adjust');
    },
    build: function (v) {
      var R10 = v.b + 1, add = v.op === '+', S = sym(v.op), first = calc(v.a, v.op, R10), res = calc(v.a, v.op, v.b), A = fmt(v.a);
      return {
        prompt: 'Find ' + A + ' ' + S + ' ' + fmt(v.b) + '. Round and adjust.', frame: A + ' ' + S + ' ' + fmt(R10) + ' = []\nSo ' + A + ' ' + S + ' ' + fmt(v.b) + ' = []', picture: '',
        ans: [fmt(first), fmt(res)],
        steps: [{ text: 'Round ' + fmt(v.b) + ' to ' + fmt(R10) + '.', change: fmt(v.b) + ' is 1 less than ' + fmt(R10), say: fmt(R10) + ' is easy to ' + (add ? 'add.' : 'take away.') },
          { text: (add ? 'Add ' : 'Subtract ') + fmt(R10) + '.', change: A + ' ' + S + ' ' + fmt(R10) + ' = ' + fmt(first), say: 'Change one digit.' },
          { text: add ? 'We added 1 too many. Take away 1.' : 'We took away 1 too many. Add 1.', change: fmt(first) + (add ? ' ' + MINUS + ' 1 = ' : ' + 1 = ') + fmt(res), say: 'Adjust by 1.' }],
        mistake: fmt(add ? first + 1 : first - 1) + ' = adjusted the wrong way.', meta: { a: v.a, b: v.b, op: v.op, max: Math.max(v.a, res) }
      };
    }
  });

  // ------------------------------------------------------------ 29. circle the inverse (G3, G4)
  // "7,125 − 1,641 = 5,484. Circle the addition that is the inverse." The three additions use the three numbers; only
  // part + part makes the whole. Tiers: 3-digit, 4-digit, 5-digit numbers.
  var INVP_TIERS = [{ D: 3, simple: 1 }, { D: 4, simple: 1 }, { D: 5, simple: 1 }];
  Regen.register('addsub_invpick', {
    label: 'Circle the addition that checks a subtraction', grades: ['G3', 'G4'],
    defaults: { G3: 0, G4: 1 },
    tiers: function () { return INVP_TIERS; },
    pick: function (r, t) {
      for (var tries = 0; tries < 300; tries++) {
        var a = K.randD(r, t.D), b = K.randD(r, t.D - (r() < 0.3 ? 1 : 0));
        if (a - b < Math.pow(10, t.D - 2) || a - b === b) continue;
        return { a: a, b: b, ord: Math.floor(r() * 1e9) };
      }
      throw new Error('addsub_invpick');
    },
    build: function (v, P) {
      var c = v.a - v.b, A = fmt(v.a), B = fmt(v.b), C = fmt(c), rr = mulberry(v.ord || 1);
      var opts = [[C + ' + ' + B, ''], [A + ' + ' + B, 'adds the whole and a part'], [C + ' + ' + A, 'adds the whole and a part']], ord = K.shuffle(rr, [0, 1, 2]);
      if (rr() < 0.5) opts[0][0] = B + ' + ' + C;
      return {
        prompt: A + ' ' + MINUS + ' ' + B + ' = ' + C + '. Circle the addition that ' + (P.ask === 'checks' ? 'checks it.' : 'is the inverse.'), frame: '', picture: '',
        ans: [opts[0][0]], choices: { style: 'circle', items: ord.map(function (i) { return opts[i][0]; }), right: ord.indexOf(0), why: ord.map(function (i) { return opts[i][1]; }) },
        steps: [{ text: 'Find the whole: the first number.', change: 'whole ' + A, say: A + ' is the whole. ' + B + ' and ' + C + ' are the parts.' },
          { text: 'The inverse adds the two parts.', change: opts[0][0] + ' = ' + A, say: 'Part plus part makes the whole.' }],
        mistake: fmt(v.a + v.b) + ' = added the whole and a part.', meta: { a: v.a, b: v.b, c: c, max: v.a }
      };
    }
  });

  // ------------------------------------------------------------ 30. the same pattern in 1s, 10s, 100s (G2)
  // "Complete. What do you notice? 222 + 6 = [] 222 + 60 = [] 222 + 600 = []" (no exchange). Tiers: a 2-digit number
  // (two lines), a 3-digit number, a 4-digit number (four lines).
  var PAT_TIERS = [{ D: 2, simple: 1 }, { D: 3, simple: 1 }, { D: 4, simple: 1 }];
  Regen.register('addsub_pattern3', {
    label: 'The same pattern in 1s, 10s and 100s', grades: ['G2'],
    defaults: { G2: 1 },
    tiers: function () { return PAT_TIERS; },
    pick: function (r, t, P) {
      var add = (P.op || '+') === '+';
      for (var tries = 0; tries < 500; tries++) {
        var a = K.randD(r, t.D), d = ri(r, 2, 8), ok = true;
        for (var k = 0; k < t.D; k++) { var x = K.digitAt(a, k); if (add ? x + d > 9 : x < d) ok = false; }
        if (!ok || (!add && K.digitAt(a, t.D - 1) === d)) continue;
        return { a: a, d: d, op: add ? '+' : MINUS };
      }
      throw new Error('addsub_pattern3');
    },
    build: function (v) {
      var D = nd(v.a), S = sym(v.op), lines = [], ans = [], A = fmt(v.a);
      for (var k = 0; k < D; k++) { var b = v.d * Math.pow(10, k); lines.push(A + ' ' + S + ' ' + fmt(b) + ' = []'); ans.push(fmt(calc(v.a, v.op, b))); }
      return {
        prompt: 'Complete. What do you notice?', frame: lines.join('\n'), picture: '', ans: ans,
        steps: [{ text: (v.op === '+' ? 'Add ' : 'Take away ') + v.d + ' ones: the ones digit changes.', change: lines[0].replace('[]', ans[0]), say: 'Only the ones change.' },
          { text: (v.op === '+' ? 'Add ' : 'Take away ') + v.d + ' tens: the tens digit changes.', change: lines[1].replace('[]', ans[1]), say: 'Only the tens change.' }]
          .concat(D > 2 ? [{ text: 'The same digit changes in each next place.', change: lines.slice(2).map(function (l, i) { return l.replace('[]', ans[i + 2]); }).join('; '), say: 'One place changes each time.' }] : []),
        mistake: fmt(calc(v.a, v.op, v.d)) + ' = changed the ones in the last line, not the ' + K.PLACE[D - 1] + '.', meta: { a: v.a, d: v.d, op: v.op, max: Math.max(v.a, calc(v.a, v.op, v.d * Math.pow(10, D - 1))) }
      };
    }
  });

  // @@ROUND4@@

  // ======================================================================== round 4 (regen-80, 18 Dec): Tiny checks,
  // Draw it, Circle the picture and fill-in frames. Params come from strands/addsub_params.py as before.

  // ------------------------------------------------------------ 31. Tiny check: is it right? (K to G4)
  // "Tiny writes 4 = 9 + 5. Is Tiny right? Circle Yes or No." "Circle True or False. 20 − 7 = 8 + 5"
  // "Look at the ones. Circle Yes or No for an exchange. 43 + 21 / 27 + 35" (rows) "7 cars. 2 drive away. Tiny says now
  // there are 9." The statement is right about half the time; a wrong one is a real mistake (a part put first, one off,
  // the 10 given one too many, both numbers moved the same way, added instead of taken away, a part called the whole).
  // P.kind: wf | two | eq | exch | make | story | parts; P.ask: 'tf' (True / False) | 'yesno'; P.who: 'tiny' | 'name' |
  // 'none'; P.verb: 'says' | 'writes'; P.lines: 1 (one statement, A / B) or 2 to 4 (rows, each with its own pair);
  // P.op: the lesson's one operation (eq, exch, story); P.pform: 'other' (parts: "The whole is 9. One part is 3 ...").
  var TINY_TIERS = {
    wf: [{ k: 'w5', simple: 1 }, { k: 'w10', simple: 1 }, { k: 'w20', simple: 1 }, { k: '2d', simple: 1 }],
    two: [{ k: 'w20', simple: 1 }, { k: 'make10', simple: 1 }, { k: 'tens', simple: 1 }, { k: 'c3', simple: 1 }, { k: 'c4', simple: 1 }],
    eq: [{ k: 'w10', simple: 1 }, { k: 'w20', simple: 1 }, { k: '2d1', simple: 1 }, { k: '3d1', simple: 1 }, { k: '4d1', simple: 1 }],
    exch: [{ k: '2d', simple: 1 }, { k: '3d', simple: 1 }, { k: '4d', simple: 1 }],
    make: [{ k: 10, simple: 1 }, { k: 100, tens: 1, simple: 1 }, { k: 100, simple: 1 }, { k: 1000, simple: 1 }],
    story: [{ k: 'w5', simple: 1 }, { k: 'w10', simple: 1 }, { k: 'w20', simple: 1 }],
    parts: [{ k: 'w5', simple: 1 }, { k: 'w10', simple: 1 }, { k: 'w20', simple: 1 }],
    // round 3 (regen-80): "Tiny says double 4 is 44.", "10 more than 36 is 40.", "2 + 8 = 10, so 72 + 8 = 80."
    dbl: [{ k: 'w5', simple: 1 }, { k: 'w10', simple: 1 }, { k: 'w20', simple: 1 }],
    ml10: [{ k: 'd1', simple: 1 }, { k: 'd10', simple: 1 }, { k: 'x100', simple: 1 }],
    so: [{ k: 'tens', simple: 1 }, { k: 'next', simple: 1 }, { k: 'hund', simple: 1 }],
    // round 3: "Talal says 75 + 35 = 100. Check with subtraction." "Mo says 5,312 + 3,875 = 4,187. Estimate to check." (P.check inv | est | none)
    calc: [{ k: '2d', simple: 1 }, { k: '3d', simple: 1 }, { k: '4d', simple: 1 }, { k: '5d', simple: 1 }],
    // round 3: "4,821 + 3,109 is about 8,000." "7,000 − 5,000 = 2,000. So 2,000 is a good estimate for 7,151 − 5,957." (P.form about | good)
    about: [{ k: '2d', simple: 1 }, { k: '3d', simple: 1 }, { k: '4d', simple: 1 }, { k: '5d', simple: 1 }]
  };
  var TINY_DEF = {
    wf: { K: 'w10', G1: 'w20' }, two: { G1: 'w20', G2: 'tens', G3: 'c3', G4: 'c3' }, eq: { K: 'w10', G1: 'w20', G2: '3d1', G3: '3d1', G4: '4d1' },
    exch: { G1: '2d', G2: '3d', G3: '3d', G4: '4d' }, make: { K: 10, G1: 10, G2: 100 }, story: { K: 'w10' }, parts: { K: 'w10' },
    dbl: { K: 'w10', G1: 'w20' }, ml10: { G1: 'd10', G2: 'x100' }, so: { G1: 'tens', G2: 'next' }, calc: { G2: '2d', G3: '3d', G4: '4d' }, about: { G2: '3d', G3: '3d', G4: '4d' }
  };
  var STORY_OBJ = { take: [['cars', 'drive away'], ['candies', 'are eaten'], ['apples', 'fall down'], ['birds', 'fly away'], ['balloons', 'pop']],
    add: [['counters', 'more'], ['children', 'more come'], ['birds', 'more come'], ['cars', 'more come']] };
  function carry1(a, b) { return (a % 10) + (b % 10) >= 10; }
  function borrow1(a, b) { return (a % 10) < (b % 10); }
  function tinyOne(r, kind, t, P) {
    // one statement: { text, truth, fact (the right fact), why (the mistake when false), size }
    var truth = r() < 0.5, op = P.op === MINUS ? MINUS : P.op === '+' ? '+' : (r() < 0.5 ? '+' : MINUS), a, b, c, d, w;
    for (var tries = 0; tries < 400; tries++) {
      if (kind === 'about') {
        var AD = { '2d': 2, '3d': 3, '4d': 4, '5d': 5 }[t.k], U = Math.pow(10, AD - 1), rnd = function (x) { return Math.round(x / U) * U; };
        a = K.randD(r, AD); b = op === '+' ? K.randD(r, AD) : ri(r, U, a - U);
        var ra = rnd(a), rb = rnd(b), tb = Math.floor(b / U) * U;
        if (rb === tb || ra === a || rb === b || b % U < U / 2 + U / 10) continue;   // b rounds up, so cutting it off is the mistake
        var E = calc(ra, op, rb), Ebad = calc(ra, op, tb), shownB = truth ? rb : tb, shownE = truth ? E : Ebad;
        if (E <= 0 || Ebad <= 0 || op === MINUS && ra <= rb) continue;
        var e4 = fmt(a) + ' ' + op + ' ' + fmt(b), txt = P.form === 'good' ? fmt(ra) + ' ' + op + ' ' + fmt(shownB) + ' = ' + fmt(shownE) + '. So ' + fmt(shownE) + ' is a good estimate for ' + e4 + '.' : e4 + ' is about ' + fmt(shownE) + '.';
        return { text: txt, truth: truth, fact: fmt(ra) + ' ' + op + ' ' + fmt(rb) + ' = ' + fmt(E), why: fmt(b) + ' rounds to ' + fmt(rb) + ', not ' + fmt(tb) + '.', size: Math.pow(10, AD), unit: U };
      }
      if (kind === 'calc') {
        var CD = { '2d': 2, '3d': 3, '4d': 4, '5d': 5 }[t.k], lo2 = Math.pow(10, CD - 1);
        a = K.randD(r, CD); b = op === '+' ? K.randD(r, CD) : ri(r, lo2, a - lo2);
        if (op === MINUS && (b < lo2 || a - b < lo2 / 2)) continue;
        c = calc(a, op, b);
        var est = P.check === 'est', sh3 = c;
        if (!truth) {
          if (est) sh3 = c + (r() < 0.5 ? -1 : 1) * ri(r, 2, 6) * lo2 * (r() < 0.3 ? 10 : 1);
          else sh3 = c + pick(r, CD >= 3 ? [10, -10, 100, -100, 1, -1] : [10, -10, 1, -1]);
          if (sh3 < 1 || est && (Math.abs(sh3 - c) < 0.25 * c || sh3 < lo2)) continue;
        }
        var e3 = fmt(a) + ' ' + op + ' ' + fmt(b);
        return { text: e3 + ' = ' + fmt(sh3), truth: truth, fact: e3 + ' = ' + fmt(c),
          why: est ? 'The estimate is far from ' + fmt(sh3) + '.' : P.check === 'inv' ? 'The inverse does not give back ' + fmt(op === '+' ? b : a) + '.' : 'An exchange went wrong.', size: Math.pow(10, CD) };
      }
      if (kind === 'wf') {
        var lo = { w5: 2, w10: 6, w20: 11, '2d': 21 }[t.k], hi = { w5: 5, w10: 10, w20: 20, '2d': 99 }[t.k];
        w = ri(r, lo, hi); a = t.k === '2d' ? (r() < 0.5 ? 10 * ri(r, 1, Math.floor(w / 10)) : ri(r, 11, w - 1)) : ri(r, 1, w - 1); b = w - a;
        if (b < 1 || a === b || t.k === '2d' && (b < 1 || a % 10 === 0 && b > 9)) continue;
        var fact = fmt(w) + ' = ' + fmt(a) + ' + ' + fmt(b);
        if (truth) return { text: fact, truth: true, fact: fact, why: '', size: w };
        if (r() < 0.5 && t.k !== '2d') return { text: fmt(a) + ' = ' + fmt(w) + ' + ' + fmt(b), truth: false, fact: fact, why: 'A part is first. The whole goes first.', size: w };
        var w2 = w + (r() < 0.5 ? 1 : -1);
        if (w2 <= a || w2 <= b) continue;
        return { text: fmt(w2) + ' = ' + fmt(a) + ' + ' + fmt(b), truth: false, fact: fmt(a) + ' + ' + fmt(b) + ' = ' + fmt(w) + ', not ' + fmt(w2), why: 'Counted one too ' + (w2 > w ? 'many.' : 'few.'), size: w };
      }
      if (kind === 'two') {
        if (t.k === 'w20') {
          var L = P.op || (r() < 0.5 ? '+' : MINUS), Rr = P.op || (r() < 0.5 ? '+' : MINUS), v = ri(r, 8, 15);
          a = L === '+' ? ri(r, 2, v - 2) : ri(r, v + 2, 20); b = L === '+' ? v - a : a - v;
          c = Rr === '+' ? ri(r, 2, v - 2) : ri(r, v + 2, 20); d = Rr === '+' ? v - c : c - v;
          if (a === c || b < 2 || d < 2 || c === 10 || Math.max(a, b, c, d) > 20) continue;
          var swapped = false;
          if (!truth) {
            if (r() < 0.5 && L === MINUS && a + b <= 20) { c = a; d = b; Rr = '+'; swapped = true; }   // 14 − 5 = 14 + 5: the sign swapped
            else d = d + (r() < 0.5 ? 1 : -1);
            if (d < 1) continue;
          }
          var rv = calc(c, Rr, d), e1 = fmt(a) + ' ' + L + ' ' + fmt(b);
          if ((rv === v) !== truth) continue;
          return { text: e1 + ' = ' + fmt(c) + ' ' + Rr + ' ' + fmt(d), truth: truth, fact: e1 + ' = ' + v + ' and ' + fmt(c) + ' ' + Rr + ' ' + fmt(d) + ' = ' + rv,
            why: swapped ? 'Adding and taking away do not give the same.' : 'The two sides are not the same.', size: 20 };
        }
        if (t.k === 'make10') {
          a = ri(r, 6, 9); b = ri(r, 11 - a, 9); var o = a + b - 10, shown = truth ? o : o + 1;
          if (a === b && r() < 0.7) continue;
          return { text: a + ' + ' + b + ' = 10 + ' + shown, truth: truth, fact: a + ' + ' + b + ' = 10 + ' + o, why: 'Gave the 10 one too many. ' + a + ' needs ' + (10 - a) + ' to make 10.', size: 20 };
        }
        if (t.k === 'tens') {
          a = ri(r, 31, 98); b = 10 * ri(r, 1, 4); if (a % 10 === 0) continue;
          var Lop = P.op || (r() < 0.5 ? MINUS : '+'), val = calc(a, Lop, b), d2 = 10 * ri(r, 1, 5), Rop = P.op || (Lop === '+' ? MINUS : '+'), c2 = Rop === '+' ? val - d2 : val + d2;
          if (val < 10 || val > 99 || c2 < 11 || c2 > 99 || c2 === a) continue;
          var c2s = truth ? c2 : c2 + (r() < 0.5 ? 10 : -10);
          if (c2s < 11 || c2s > 99) continue;
          return { text: fmt(a) + ' ' + Lop + ' ' + fmt(b) + ' = ' + fmt(c2s) + ' ' + Rop + ' ' + fmt(d2), truth: truth, fact: fmt(a) + ' ' + Lop + ' ' + fmt(b) + ' = ' + val + ' and ' + fmt(c2s) + ' ' + Rop + ' ' + fmt(d2) + ' = ' + calc(c2s, Rop, d2), why: 'Counted the tens wrong.', size: 99 };
        }
        // c3: 564 + 478 = 563 + 479 (one up, one down); c4: 5,238 − 199 = 5,239 − 200 (both up for subtraction)
        var D = t.k === 'c3' ? 3 : 4, add = P.op ? P.op === '+' : t.k === 'c3';
        a = K.randD(r, D); b = add ? K.randD(r, D) : ri(r, Math.pow(10, D - 2), a - Math.pow(10, D - 2));
        if (add && nd(a + b) > D + 1 || !add && (b < 10 || a - b < 10)) continue;
        var k2 = ri(r, 1, 2), ok = add ? [a - k2, b + k2] : [a + k2, b + k2], bad = add ? [a - k2, b - k2] : [a - k2, b + k2];
        var right = add ? a + b : a - b, sh = truth ? ok : bad, S2 = add ? '+' : MINUS;
        return { text: fmt(a) + ' ' + S2 + ' ' + fmt(b) + ' = ' + fmt(sh[0]) + ' ' + S2 + ' ' + fmt(sh[1]), truth: truth, fact: fmt(a) + ' ' + S2 + ' ' + fmt(b) + ' = ' + fmt(right) + ' and ' + fmt(sh[0]) + ' ' + S2 + ' ' + fmt(sh[1]) + ' = ' + fmt(calc(sh[0], S2, sh[1])),
          why: add ? 'Both numbers went down. One goes down and one goes up.' : 'For the same difference, both numbers move the same way.', size: Math.pow(10, D) };
      }
      if (kind === 'eq') {
        if (t.k === 'w10' || t.k === 'w20') { var top = t.k === 'w10' ? 10 : 20; w = ri(r, t.k === 'w10' ? 4 : 11, top); b = ri(r, 1, Math.min(9, w - 1)); a = op === '+' ? w - b : w; }
        else { var DD = { '2d1': 2, '3d1': 3, '4d1': 4 }[t.k]; a = K.randD(r, DD); b = ri(r, 2, 9); if (op === '+' ? !carry1(a, b) : !borrow1(a, b)) continue; }
        if (a < 1 || b < 1 || op === MINUS && a <= b) continue;
        c = calc(a, op, b); var sh2 = c;
        var why = '';
        if (!truth) { if (t.k === 'w10' || t.k === 'w20') { sh2 = c + (r() < 0.5 ? 1 : -1); why = 'Counted one too ' + (sh2 > c ? 'many.' : 'few.'); } else { sh2 = op === '+' ? c - 10 : c + 10; why = op === '+' ? 'Did not cross the 10: the tens digit must go up.' : 'Did not cross the 10: the tens digit must go down.'; } }
        if (sh2 < 0) continue;
        return { text: fmt(a) + ' ' + op + ' ' + fmt(b) + ' = ' + fmt(sh2), truth: truth, fact: fmt(a) + ' ' + op + ' ' + fmt(b) + ' = ' + fmt(c), why: why, size: Math.max(a, c) };
      }
      if (kind === 'exch') {
        var D3 = { '2d': 2, '3d': 3, '4d': 4 }[t.k];
        a = K.randD(r, D3); b = K.randD(r, D3);
        if (op === MINUS && a <= b) { var x = a; a = b; b = x; }
        if (op === MINUS && a === b || op === '+' && nd(a + b) > D3) continue;
        var need = op === '+' ? carry1(a, b) : borrow1(a, b);
        if (need !== truth) continue;
        var oa = a % 10, ob = b % 10;
        return { text: fmt(a) + ' ' + op + ' ' + fmt(b), truth: need, fact: op === '+' ? oa + ' + ' + ob + ' = ' + (oa + ob) + ' ones' : oa + ' ones take away ' + ob + (need ? ': not enough' : ': enough'),
          why: need ? (op === '+' ? '10 or more ones: exchange 10 ones for 1 ten.' : 'Not enough ones: exchange 1 ten for 10 ones.') : (op === '+' ? 'Less than 10 ones: no exchange.' : 'Enough ones: no exchange.'), size: Math.pow(10, D3) };
      }
      if (kind === 'make') {
        var N = t.k;
        if (N === 10) a = ri(r, 1, 9); else if (N === 100 && t.tens) a = 10 * ri(r, 1, 9); else if (N === 100) { a = ri(r, 11, 89); if (a % 10 === 0) continue; } else { a = 10 * ri(r, 11, 89); if (a % 100 === 0) continue; }
        var bb = N - a;
        if (!truth) bb = N === 10 ? bb + (r() < 0.5 && bb > 1 ? -1 : 1) : N === 1000 ? 1100 - a : N === 100 && !t.tens ? 110 - a : bb + (bb < 90 ? 10 : -10);
        if (bb < 1) continue;
        return { text: fmt(a) + ' + ' + fmt(bb), truth: a + bb === N, fact: fmt(a) + ' + ' + fmt(bb) + ' = ' + fmt(a + bb), why: a + bb === N ? '' : (N === 100 && a + bb === 110 && a % 10 ? 'The ones make 10, so the tens must make 9.' : N === 1000 && a + bb === 1100 && a % 100 ? 'The tens make 10, so the hundreds must make 9.' : 'They make ' + fmt(a + bb) + ', not ' + fmt(N) + '.'), size: N };
      }
      if (kind === 'story') {
        var hiS = { w5: 5, w10: 10, w20: 20 }[t.k], loS = { w5: 3, w10: 6, w20: 11 }[t.k], takeS = op === MINUS;
        w = ri(r, loS, hiS); b = ri(r, 1, Math.min(takeS ? w - 1 : 9, 9)); a = takeS ? w : w - b;
        if (a < 1 || b < 1 || !takeS && a < 2) continue;
        c = takeS ? a - b : a + b;
        var claim = truth ? c : (r() < 0.5 && takeS && a + b <= 20 ? a + b : c + (r() < 0.5 ? 1 : -1));
        if (claim === c && !truth || claim < 1) continue;
        return { a: a, b: b, take: takeS, claim: claim, truth: claim === c, fact: a + ' ' + (takeS ? MINUS : '+') + ' ' + b + ' = ' + c,
          why: claim === a + b && takeS ? 'Added, not taken away.' : 'Counted one too ' + (claim > c ? 'many.' : 'few.'), size: w, obj: Math.floor(r() * 1e9) };
      }
      if (kind === 'dbl') {
        var dn = t.k === 'w5' ? ri(r, 1, 2) : t.k === 'w10' ? ri(r, 3, 5) : ri(r, 6, 10), dv = 2 * dn, dc = dv, dwhy = '';
        if (!truth) {
          var dm = ri(r, 0, 2);
          if (dm === 0 && dn < 10 && dn > 1) { dc = 11 * dn; dwhy = 'Wrote the number two times. Double means add it again.'; }
          else if (dm === 1) { dc = dn + 1; dwhy = 'Added 1, not the number again.'; if (dc === dv) continue; }
          else { dc = dv + (r() < 0.5 ? 1 : -1); dwhy = 'Counted one too ' + (dc > dv ? 'many.' : 'few.'); }
        }
        return { text: 'Double ' + dn + ' is ' + dc + '.', truth: dc === dv, fact: 'Double ' + dn + ' is ' + dn + ' + ' + dn + ' = ' + dv, why: dwhy, size: dv };
      }
      if (kind === 'ml10') {
        var md = t.k === 'd1' ? 1 : 10, more = P.op === MINUS ? false : P.op === '+' ? true : r() < 0.5;
        var mn = t.k === 'd1' ? ri(r, 4, 18) : t.k === 'd10' ? ri(r, 13, 86) : more ? ri(r, 92, 99) : ri(r, 101, 109), mv = more ? mn + md : mn - md, mc = mv, mwhy = '';
        if (mn % 10 === 0 || mn % 10 === md % 10 && md === 1) continue;
        if (!truth) {
          if (md === 10 && r() < 0.5) { mc = more ? mn + 1 : mn - 1; mwhy = 'Found 1 ' + (more ? 'more' : 'less') + ', not 10 ' + (more ? 'more.' : 'less.'); }
          else if (md === 10) { mc = more ? Math.ceil(mn / 10) * 10 : Math.floor(mn / 10) * 10; mwhy = 'Went to the ' + (more ? 'next' : 'last') + ' 10, not 10 ' + (more ? 'more.' : 'less.'); }
          else { mc = more ? mn + 10 : mn - 10; mwhy = 'Found 10 ' + (more ? 'more' : 'less') + ', not 1.'; }
          if (mc < 1 || mc === mv) continue;
        }
        return { text: md + ' ' + (more ? 'more' : 'less') + ' than ' + fmt(mn) + ' is ' + fmt(mc) + '.', truth: mc === mv, fact: md + ' ' + (more ? 'more' : 'less') + ' than ' + fmt(mn) + ' is ' + fmt(mv), why: mwhy, size: Math.max(mn, mv) };
      }
      if (kind === 'so') {
        var sa, sb, sA, sB, sc;
        if (t.k === 'tens') { sa = ri(r, 1, 7); sb = ri(r, 1, 9 - sa); sA = 10 * sa; sB = 10 * sb; }
        else if (t.k === 'next') { sa = ri(r, 1, 9); sb = 10 - sa; sA = 10 * ri(r, 1, 8) + sa; sB = sb; }
        else { sa = ri(r, 1, 7); sb = ri(r, 1, 9 - sa); sA = 100 * sa; sB = 100 * sb; }
        if (sa === sb && r() < 0.7) continue;
        var sv = sA + sB; sc = sv; var swhy = '';
        if (!truth) {
          if (t.k === 'next') { sc = sv + (r() < 0.5 ? 10 : -10); swhy = 'The ones make 10, so the tens go up by 1.'; if (sc <= sA) continue; }
          else { sc = sv * 10; swhy = 'Wrote too many zeros. ' + (sa + sb) + (t.k === 'tens' ? ' tens is ' : ' hundreds is ') + fmt(sv) + '.'; }
        }
        return { text: sa + ' + ' + sb + ' = ' + (sa + sb) + ', so ' + fmt(sA) + ' + ' + fmt(sB) + ' = ' + fmt(sc) + '.', truth: sc === sv, fact: fmt(sA) + ' + ' + fmt(sB) + ' = ' + fmt(sv), why: swhy, size: sv };
      }
      if (kind === 'parts') {
        var hiP = { w5: 5, w10: 10, w20: 20 }[t.k], loP = { w5: 3, w10: 6, w20: 11 }[t.k];
        w = ri(r, loP, hiP); a = ri(r, 1, w - 1); b = w - a;
        if (a === b) continue;
        var other = P.pform === 'other', ws = w, bs = b;
        if (!truth) { if (other) bs = b + (r() < 0.5 && b > 1 ? -1 : 1); else ws = r() < 0.5 ? Math.abs(a - b) : w + (r() < 0.5 ? 1 : -1); }
        if (ws < 1 || bs < 1 || !truth && ws === w && bs === b) continue;
        var tx = other ? 'The whole is ' + w + '. One part is ' + a + '. The other part is ' + bs + '.' : a + ' is a part. ' + b + ' is a part. The whole is ' + ws + '.';
        return { text: tx, truth: truth, fact: a + ' + ' + b + ' = ' + w, why: other ? 'The parts must make the whole.' : ws === Math.abs(a - b) ? 'Took away. Put the parts together to find the whole.' : 'Counted one too ' + (ws > w ? 'many.' : 'few.'), size: w };
      }
    }
    throw new Error('addsub_tiny: ' + kind);
  }
  function tinyWho(P, r) { return P.who === 'tiny' ? 'Tiny' : P.who === 'none' ? '' : K.storyName(r); }
  function tinyStoryPic(s) {
    // the story's objects: red counters in ten frames; the ones that go are crossed out, the ones that come are yellow
    var cells = [], n = s.take ? s.a : s.a + s.b;
    for (var i = 0; i < n; i++) cells.push({ c: s.take || i < s.a ? RED : YEL, x: s.take && i >= s.a - s.b });
    return frames(cells, 44, 'story');
  }
  Regen.register('addsub_tiny', {
    label: 'Check the claim: is it right?', grades: ['K', 'G1', 'G2', 'G3', 'G4'],
    defaults: {},
    tiers: function (P) { return TINY_TIERS[P.kind || 'wf']; },
    defaultTier: function (P, list) {
      var want = (TINY_DEF[P.kind || 'wf'] || {})[P.grade];
      for (var i = 0; i < list.length; i++) if (list[i].k === want) return i;
      return Math.min(1, list.length - 1);
    },
    pick: function (r, t, P) {
      var kind = P.kind || 'wf', n = P.lines || 1;
      for (var tries = 0; tries < 200; tries++) {
        var items = [], seen = {}, trues = 0;
        for (var k = 0; k < 60 && items.length < n; k++) {
          var s = tinyOne(mulberry(Math.floor(r() * 1e9) + 1), kind, t, P), key = s.text || (s.a + '|' + s.b + '|' + s.claim);
          if (seen[key]) continue;
          seen[key] = 1; items.push(s); if (s.truth) trues++;
        }
        if (items.length === n && (n === 1 || (trues >= 1 && trues < n))) return { items: items, ctx: Math.floor(r() * 1e9) };
      }
      throw new Error('addsub_tiny: no statements');
    },
    build: function (v, P) {
      var kind = P.kind || 'wf', r = mulberry(v.ctx || 1), who = tinyWho(P, r), yn = P.ask === 'yesno', items = yn ? YN_ITEMS : TF_ITEMS;
      var verb = P.verb === 'writes' ? 'writes' : 'says', rows = v.items.length > 1, s0 = v.items[0], pic = '', story = '', frame, prompt;
      var size = Math.max.apply(null, v.items.map(function (s) { return s.size; }));
      if (kind === 'story') {
        var objs = pick(mulberry(s0.obj), STORY_OBJ[s0.take ? 'take' : 'add']), noun = s0.take ? objs[0] : 'counters';
        var said = (who || 'Tiny') + ' says ' + (s0.take && /eaten|pop/.test(objs[1]) ? s0.claim + ' ' + (s0.claim === 1 ? 'is' : 'are') + ' left.' : 'now there ' + (s0.claim === 1 ? 'is 1.' : 'are ' + s0.claim + '.'));
        story = s0.a + ' ' + noun + '. ' + (s0.take ? s0.b + ' ' + objs[1].replace(/^are /, s0.b === 1 ? 'is ' : 'are ').replace(/^drive /, s0.b === 1 ? 'drives ' : 'drive ').replace(/^fall /, s0.b === 1 ? 'falls ' : 'fall ').replace(/^fly /, s0.b === 1 ? 'flies ' : 'fly ').replace(/^pop$/, s0.b === 1 ? 'pops' : 'pop') + '.' : s0.b + ' more.');
        story = story + ' ' + said; frame = ''; prompt = yn ? 'Is ' + (who || 'Tiny') + ' right? Circle Yes or No.' : 'Circle True or False.'; pic = tinyStoryPic(s0);
      } else if (rows || kind === 'exch' || kind === 'make') {
        prompt = kind === 'exch' ? (rows ? 'Look at the ones. Circle Yes or No for an exchange.' : 'Look at the ones. Is there an exchange? Circle Yes or No.') : kind === 'make' ? 'Do they make ' + fmt(s0.size) + '? Circle Yes or No.' : 'Circle True or False.';
        frame = v.items.map(function (s) { return s.text; }).join('\n');
      } else {
        story = who ? who + ' ' + verb + ':' : '';
        prompt = yn ? (who ? 'Is ' + who + ' right? Circle Yes or No.' : 'Is it right? Circle Yes or No.') : 'Circle True or False.';
        frame = s0.text;
        if (kind === 'about') prompt = 'Round to the nearest ' + fmt(s0.unit) + '. ' + prompt;
        if (kind === 'calc' && P.check) prompt = (P.check === 'est' ? 'Estimate to check.' : 'Check with ' + (/ \+ /.test(s0.text) ? 'subtraction.' : 'addition.')) + ' ' + prompt;
      }
      if (kind === 'exch' || kind === 'make') { items = YN_ITEMS; yn = true; }
      var ans = v.items.map(function (s) { return items[s.truth ? 0 : 1]; });
      var steps, mistake, choices;
      if (rows) {
        var rws = v.items.map(function (s) { return { text: s.text, right: s.truth ? 0 : 1, why: s.truth ? '' : s.why }; });
        choices = { style: 'rows', items: items.slice(), rows: rws };
        steps = v.items.map(function (s, i) { return { text: 'Check line ' + (i + 1) + '.', change: s.fact + ': ' + ans[i], say: s.truth ? (kind === 'exch' ? 'Yes, an exchange.' : 'It is right.') : (kind === 'exch' ? 'No exchange.' : 'It is not right.') }; });
        if (steps.length > 5) steps = steps.slice(0, 5);
        steps.push({ text: 'Circle ' + items[0] + ' or ' + items[1] + ' on each line.', change: ans.map(function (x, i) { return (i + 1) + ' ' + x; }).join(', '), say: 'Check each line on its own.' });
        mistake = v.items.map(function (s, i) { return (i + 1) + ': ' + (s.truth ? ans[i] + ', ' + s.fact + '.' : ans[i] + '. ' + s.why + ' ' + s.fact + '.'); }).join(' ');
      } else {
        var right = s0.truth ? 0 : 1, why = ['', ''];
        why[1 - right] = s0.truth ? 'Checking too fast: ' + s0.fact + '.' : s0.why + ' ' + s0.fact + '.';
        choices = { items: items.slice(), right: right, why: why };
        steps = [
          { text: kind === 'story' ? (s0.take ? 'Take away. Count what is left.' : 'Add. Count them all.') : kind === 'parts' ? 'Put the parts together.' : 'Work out each side.', change: s0.fact, say: 'Work it out first. Then compare.' },
          { text: 'Compare with ' + (who ? who + "'s" : 'the') + ' number.', change: s0.truth ? 'the same' : 'not the same', say: s0.truth ? 'They match.' : 'They do not match.' },
          { text: yn ? (s0.truth ? (who ? who + ' is right.' : 'It is right.') : (who ? who + ' is not right.' : 'It is not right.')) : (s0.truth ? 'So it is true.' : 'So it is false.'), change: items[right], say: 'Circle ' + items[right] + '.' }];
        mistake = s0.truth ? s0.fact + '. Choosing ' + items[1] + ' without working it out.' : s0.fact + '. ' + s0.why;
      }
      return {
        prompt: prompt, story: story, frame: frame, picture: pic, ans: ans, join: ', ', choices: choices, steps: steps, mistake: mistake,
        meta: { kind: kind, lines: v.items.length, max: size, truth: v.items.map(function (s) { return s.truth; }) }
      };
    },
    demo: [
      { label: 'K, writes 4 = 9 + 5', params: { grade: 'K', kind: 'wf', ask: 'yesno', who: 'tiny', verb: 'writes', tier: 1 },
        values: { items: [{ text: '4 = 9 + 5', truth: false, fact: '9 = 4 + 5', why: 'A part is first. The whole goes first.', size: 9 }], ctx: 3 },
        src: 'KG · Fact families, addition facts · We Do: "Bilal writes 4 = 9 + 5. Is Bilal right? Circle yes or no." (exact)' },
      { label: 'G1, 20 − 7 = 8 + 5', params: { grade: 'G1', kind: 'two', who: 'none', tier: 0 },
        values: { items: [{ text: '20 − 7 = 8 + 5', truth: true, fact: '20 − 7 = 13 and 8 + 5 = 13', why: '', size: 20 }], ctx: 3 },
        src: 'Grade 1 · Compare number sentences · Exit: "Circle True or False. 20 − 7 = 8 + 5" (exact)' }]
  });


  // ------------------------------------------------------------ 32. find the missing digits (column, G1 to G3)
  // "Find the missing digits." A column addition or subtraction (H T O headers) with 1 to 3 digits left out, at most one
  // in a column; an answer box sits in each gap (meta.slots), read top to bottom, left to right. The gaps are kept only
  // when exactly one set of digits fits. Tiers: 2-digit no exchange, 2-digit with one, 3-digit with 0, 1, 2, 4-digit.
  // P.op; P.miss: how many gaps (the lesson's own); P.lead: "What are the missing digits?"
  var DIG_TIERS = [{ D: 2, ex: 0, simple: 1 }, { D: 2, ex: 1, simple: 1 }, { D: 3, ex: 0, simple: 1 }, { D: 3, ex: 1, simple: 1 }, { D: 3, ex: 2, simple: 1 }, { D: 4, ex: 1, simple: 1 }];
  function digSolutions(rowsD, op, cap) {
    // rowsD: 3 arrays of digits or null (a gap), right-aligned strings; count the fills that make a true sum
    var gaps = [];
    rowsD.forEach(function (row, i) { row.forEach(function (d, j) { if (d === null) gaps.push([i, j]); }); });
    var n = 0, first = null;
    for (var code = 0; code < Math.pow(10, gaps.length); code++) {
      var fill = rowsD.map(function (row) { return row.slice(); }), c = code;
      gaps.forEach(function (g) { fill[g[0]][g[1]] = c % 10; c = Math.floor(c / 10); });
      if (fill.some(function (row) { return row.length > 1 && row[0] === 0; })) continue;
      var v = fill.map(function (row) { return +row.join(''); });
      if (calc(v[0], op, v[1]) === v[2]) { n++; if (!first) first = gaps.map(function (g) { return fill[g[0]][g[1]]; }); if (n >= cap) break; }
    }
    return { n: n, first: first };
  }
  function digitsPic(rowsD, op, D) {
    var cw = 74, rh = 78, x0 = 58, hy = 0, hh = 46, body = '', W = x0 + D * cw + 6, slot = 0, slots = [];
    for (var k = D - 1; k >= 0; k--) {
      var x = x0 + (D - 1 - k) * cw;
      body += '<rect x="' + x + '" y="' + hy + '" width="' + cw + '" height="' + hh + '" fill="' + K.PV_COLOR[k] + '" fill-opacity="0.25" stroke="#222" stroke-width="2.5"/>' +
        '<text x="' + (x + cw / 2) + '" y="' + (hy + 33) + '" text-anchor="middle" font-size="28" font-weight="700" ' + F + '>' + K.PLACE_SHORT[k] + '</text>';
    }
    ['top', 'bottom', 'res'].forEach(function (name, i) {
      var y = hh + i * rh + (i === 2 ? 10 : 0), row = rowsD[i], off = D - row.length;
      body += '<g data-part="' + name + '">';
      for (var j = 0; j < D; j++) body += '<rect x="' + (x0 + j * cw) + '" y="' + y + '" width="' + cw + '" height="' + rh + '" fill="#fff" stroke="#9aa3ad" stroke-width="1.5"/>';
      row.forEach(function (d, j) {
        var cx = x0 + (off + j) * cw;
        if (d === null) { body += '<foreignObject data-slot="' + slot + '" data-row="' + name + '" data-col="' + (off + j) + '" x="' + (cx + 8) + '" y="' + (y + 8) + '" width="' + (cw - 16) + '" height="' + (rh - 16) + '"></foreignObject>'; slots.push(slot++); }
        else body += '<text data-col="' + (off + j) + '" x="' + (cx + cw / 2) + '" y="' + (y + rh / 2 + 18) + '" text-anchor="middle" font-size="50" ' + F + '>' + d + '</text>';
      });
      body += '</g>';
    });
    body += '<g data-part="op"><text x="26" y="' + (hh + rh + rh / 2 + 18) + '" text-anchor="middle" font-size="54" font-weight="700" ' + F + '>' + sym(op) + '</text></g>';
    body += '<line x1="' + (x0 - 14) + '" y1="' + (hh + 2 * rh + 4) + '" x2="' + W + '" y2="' + (hh + 2 * rh + 4) + '" stroke="#222" stroke-width="5"/>';
    return svgWrap(W + 2, hh + 3 * rh + 14, body, 'column with missing digits');
  }
  Regen.register('addsub_digits', {
    label: 'Find the missing digits (column)', grades: ['G1', 'G2', 'G3'],
    defaults: { G1: 1, G2: 3, G3: 4 },
    tiers: function () { return DIG_TIERS; },
    pick: function (r, t, P) {
      var op = P.op === MINUS ? MINUS : '+', miss = Math.max(1, Math.min(3, P.miss || (t.D === 2 ? 2 : 2)));
      for (var tries = 0; tries < 3000; tries++) {
        var a = K.randD(r, t.D), b = K.randD(r, r() < 0.25 && t.D > 2 ? t.D - 1 : t.D);
        if (op === MINUS && a < b) { var x = a; a = b; b = x; }
        var c = calc(a, op, b);
        if (op === MINUS && (a === b || nd(c) < t.D - 1) || op === '+' && nd(c) > t.D) continue;
        if (exchanges(a, b, op) !== t.ex) continue;
        var rowsD = [a, b, c].map(function (v) { return String(v).split('').map(Number); }), cols = [];
        for (var j = 0; j < t.D; j++) cols.push(j);
        cols = K.shuffle(r, cols).slice(0, miss);
        var gaps = cols.map(function (col) { return [ri(r, 0, 2), col]; });
        var ok = true;
        gaps.forEach(function (g) { var row = rowsD[g[0]], j = g[1] - (t.D - row.length); if (j < 0) ok = false; else row[j] = null; });
        if (!ok) continue;
        if (digSolutions(rowsD, op, 2).n !== 1) continue;
        return { a: a, b: b, op: op, gaps: gaps };
      }
      throw new Error('addsub_digits');
    },
    build: function (v, P, t) {
      var c = calc(v.a, v.op, v.b), D = Math.max(nd(v.a), nd(c)), rowsD = [v.a, v.b, c].map(function (x) { return String(x).split('').map(Number); });
      (v.gaps || []).forEach(function (g) { var row = rowsD[g[0]], j = g[1] - (D - row.length); if (j >= 0) row[j] = null; });
      // the answer: the gaps read top to bottom, left to right (the slot order of the picture)
      var full = [v.a, v.b, c].map(function (x) { return String(x).split('').map(Number); }), ans = [], where = [];
      rowsD.forEach(function (row, i) { row.forEach(function (d, j) { if (d === null) { ans.push(String(full[i][j])); where.push(['top', 'bottom', 'answer'][i] + ' ' + K.PLACE[row.length - 1 - j]); } }); });
      var e = exchanges(v.a, v.b, v.op), add = v.op === '+', S = sym(v.op);
      var steps = [{ text: 'Start with the ones column.', change: 'ones first', say: 'Look at the ones. Which digit is missing?' },
        { text: add ? 'Ask: what adds to make the digit below?' : 'Ask: what takes away to leave the digit below?', change: ans.length === 1 ? 'the missing digit is ' + ans[0] : 'the missing digits are ' + ans.join(', '), say: e ? 'Remember the exchange.' : 'There is no exchange.' },
        { text: 'Check the whole calculation.', change: fmt(v.a) + ' ' + S + ' ' + fmt(v.b) + ' = ' + fmt(c) + ': ' + ans.join(', '), say: 'Read it again. Does it work?' }];
      var wrong = String((+ans[ans.length - 1] + 1) % 10);
      return {
        prompt: ans.length === 1 ? 'Find the missing digit.' : 'Find the missing digits.', frame: '', picture: digitsPic(rowsD, v.op, D), ans: ans, join: ', ', leak: 'joined',
        steps: steps, mistake: wrong + ' = ' + (e ? 'forgot the exchange.' : 'counted one too many.'),
        meta: { a: v.a, b: v.b, op: v.op, max: Math.max(v.a, c), slots: ans.length, answerText: ans.join(', ') }
      };
    },
    demo: [{ label: 'G3, 1?4 + 256 = 470', params: { grade: 'G3', op: '+', miss: 1, tier: 3 }, values: { a: 214, b: 256, op: '+', gaps: [[0, 1]] }, src: 'Grade 3 · Add two numbers, one exchange · We Do: "Find the missing digit." 1_4 + 256 = 470 (exact)' }]
  });


  // ------------------------------------------------------------ 33. parts and whole from a picture (K)
  // "The children sort the fruit." Two hoops (or two rows: "Frogs: some on the log, some in the pond.") of the lesson's
  // own kind of objects, then "[] and []. The whole is []."; "The whole is at the bottom. Complete it." A part-whole model
  // (whole on top, at the bottom or on the side) with objects in the parts and the whole empty ("Draw counters in the
  // whole.": the key draws them). P.form: hoops | rows | model; P.set: fruit | animals | hoop | log | sky | counters;
  // P.zero: one part is 0 (the lesson's "8 is a part. 0 is a part."); P.orient: top | bottom | side; P.ask: whole | all;
  // P.draw: the student draws the whole's counters. Tiers by the whole: 2 or 3, 4 or 5, 6 to 8, 9 or 10
  // (P.lo: the lesson's own whole, from its answer).
  var KP_TIERS = [{ lo: 2, hi: 3, simple: 1 }, { lo: 4, hi: 5, simple: 1 }, { lo: 6, hi: 8, simple: 1 }, { lo: 9, hi: 10, simple: 1 }];
  var KP_SETS = {
    fruit: [['apple', 'orange'], ['apples', 'oranges']], animals: [['camel', 'sheep'], ['camels', 'sheep']], hoop: [['ball', 'ball'], ['in the hoop', 'out']],
    log: [['frog', 'frog'], ['log', 'pond']], sky: [['bird', 'bird'], ['sky', 'tree']], counters: [['counter', 'counter'], ['red', 'yellow']]
  };
  var HOOP = '#2e8b3a';
  function kpObj(kind, x, y, s, k) {
    if (kind === 'counter') return counter(x, y, s, k ? YEL : RED);
    return Regen.drawObj(kind, x, y, s);
  }
  function kpGroup(kind, n, cx, cy, w, h, s, k, name, cols) {
    // n objects in rows of up to 4 (5 in a long row), centered in a w x h box
    var per = Math.max(1, Math.min(n, cols || (w / s >= 5.5 ? 6 : 4))), rows = Math.ceil(n / per) || 1, out = '<g data-part="' + name + '">';
    for (var i = 0; i < n; i++) {
      var inRow = Math.min(per, n - Math.floor(i / per) * per), col = i % per, row = Math.floor(i / per);
      out += kpObj(kind, cx + (col - (inRow - 1) / 2) * s * 1.1, cy + (row - (rows - 1) / 2) * s * 1.1, s, k);
    }
    return out + '</g>';
  }
  function kpPicture(v, P, key) {
    var form = P.form || 'hoops', set = KP_SETS[P.set || 'counters'], body = '', s = 40;
    if (form === 'hoops') {
      [0, 1].forEach(function (k) {
        var cx = 124 + k * 254, n = k ? v.b : v.a;
        body += '<ellipse cx="' + cx + '" cy="94" rx="116" ry="88" fill="#fff" stroke="' + HOOP + '" stroke-width="5"/>' + kpGroup(set[0][k], n, cx, 94, 200, 140, Math.max(v.a, v.b) > 8 ? 38 : 46, k, 'part' + (k + 1)) +
          '<text x="' + cx + '" y="218" text-anchor="middle" font-size="30" font-weight="700" ' + F + '>' + set[1][k] + '</text>';
      });
      return svgWrap(504, 228, body, 'two groups');
    }
    if (form === 'rows') {
      [0, 1].forEach(function (k) {
        var y = 6 + k * 92, n = k ? v.b : v.a;
        body += '<rect x="4" y="' + y + '" width="470" height="80" rx="12" fill="#f7f7f7" stroke="#222" stroke-width="3"/><text x="20" y="' + (y + 52) + '" font-size="30" font-weight="700" ' + F + '>' + set[1][k] + '</text>';
        body += '<g data-part="part' + (k + 1) + '">';
        for (var i = 0; i < n; i++) body += kpObj(set[0][k], 150 + i * 46, y + 40, 44, k);
        body += '</g>';
      });
      return svgWrap(480, 192, body, 'two rows');
    }
    // part-whole model: the whole circle (empty, or the key's counters) and two part circles of objects or numbers
    var R = 64, orient = P.orient || 'top', C = { top: [[200, 70], [80, 230], [320, 230]], bottom: [[200, 230], [80, 70], [320, 70]], side: [[74, 150], [300, 70], [300, 230]] }[orient];
    var W = orient === 'side' ? 380 : 400, Hh = 300;
    [1, 2].forEach(function (k) { body += '<line x1="' + C[0][0] + '" y1="' + C[0][1] + '" x2="' + C[k][0] + '" y2="' + C[k][1] + '" stroke="#222" stroke-width="3"/>'; });
    var whole = '<circle cx="' + C[0][0] + '" cy="' + C[0][1] + '" r="' + R + '" fill="' + WHOLE + '" stroke="#222" stroke-width="3"/>';
    if (key && P.draw) whole += kpGroup('counter', v.a + v.b, C[0][0], C[0][1], 110, 110, 22, 0, 'keywhole');
    body += '<g data-part="whole">' + whole + '</g>';
    [1, 2].forEach(function (k) {
      var n = k === 1 ? v.a : v.b;
      body += '<circle cx="' + C[k][0] + '" cy="' + C[k][1] + '" r="' + R + '" fill="#fff" stroke="#222" stroke-width="3"/>';
      if (P.show === 'numbers') body += '<g data-part="part' + k + '"><text x="' + C[k][0] + '" y="' + (C[k][1] + 17) + '" text-anchor="middle" font-size="48" font-weight="700" ' + F + '>' + n + '</text></g>';
      else body += kpGroup(set[0][k - 1], n, C[k][0], C[k][1], 110, 110, n > 9 ? 22 : n > 6 ? 26 : n > 4 ? 30 : 36, k - 1, 'part' + k, n > 9 ? 4 : n > 4 ? 3 : 2);   // inside the circle
    });
    return svgWrap(W, Hh, body, 'part-whole model');
  }
  Regen.register('addsub_kparts', {
    label: 'Parts and the whole from a picture', grades: ['K'],
    defaults: { K: 2 },
    tiers: function () { return KP_TIERS; },
    pick: function (r, t, P) {
      for (var tries = 0; tries < 300; tries++) {
        var w = ri(r, t.lo, t.hi), a = P.zero ? (r() < 0.5 ? w : 0) : ri(r, 1, w - 1), b = w - a;
        if (!P.zero && (a === b && r() < 0.7)) continue;
        if (P.form === 'rows' && Math.max(a, b) > 7) continue;
        return { a: a, b: b };
      }
      throw new Error('addsub_kparts');
    },
    build: function (v, P) {
      var w = v.a + v.b, form = P.form || 'hoops', set = KP_SETS[P.set || 'counters'], all = form !== 'model' || P.ask === 'all';
      var pic = kpPicture(v, P, false), names = set[1];
      var prompt = form === 'model' ? (P.draw ? 'Draw counters in the whole. Write the whole.' : P.orient === 'bottom' ? 'The whole is at the bottom. Complete it.' : P.orient === 'side' ? 'The whole is on the side. Complete it.' : all ? 'Complete the part-whole model.' : 'Write the whole in the circle.')
        : 'Find the parts and the whole.';
      var frame = all ? (form === 'model' ? '[] is the whole. [] is a part. [] is a part.' : '[] and []\nThe whole is []') : 'The whole is []';
      var ans = all ? (form === 'model' ? [String(w), String(v.a), String(v.b)] : [String(v.a), String(v.b), String(w)]) : [String(w)];
      var where = form === 'model' ? 'in each part' : form === 'rows' ? 'in each row' : 'in each group';
      var meta = { a: v.a, b: v.b, max: w, answerText: ans.join(', ') };
      if (P.draw) meta.keyPicture = kpPicture(v, P, true);
      return {
        prompt: prompt, frame: frame, picture: pic, ans: ans, join: ', ',
        steps: [
          { text: 'Count ' + where + '.', change: v.a + ' and ' + v.b, say: 'Count ' + (form === 'model' ? 'the first part' : names[0]) + ', then ' + (form === 'model' ? 'the second part.' : names[1] + '.') },
          { text: 'Put the parts together.', change: v.a + ' + ' + v.b + ' = ' + w, say: v.a + ' and ' + v.b + ' make ' + w + '.' },
          { text: P.draw ? 'Draw ' + w + ' counters in the whole.' : 'Write the parts and the whole.', change: ans.join(', '), say: 'The whole is ' + w + '.' }],
        mistake: (w + 1) + ' = counted one twice.', meta: meta
      };
    },
    demo: [
      { label: 'K, the children sort the fruit', params: { grade: 'K', form: 'hoops', set: 'fruit', tier: 1 }, values: { a: 5, b: 2 }, src: 'KG · Introduce parts and wholes · We Do: "The children sort the fruit." 5 apples, 2 pears (apples and oranges here)' },
      { label: 'K, the whole is at the bottom', params: { grade: 'K', form: 'model', orient: 'bottom', show: 'numbers', ask: 'whole', tier: 2 }, values: { a: 5, b: 4 }, src: 'KG · Part-whole model · You Do: "The whole is at the bottom. Complete it." (exact)' }]
  });


  // ------------------------------------------------------------ 34. PK: count, draw and circle how many (number cards)
  // "Draw an X on 2 apples. Circle how many are left." "Draw 4 more counters. Circle how many now." "Count the yellow
  // counters. Circle how many were added." "Count the empty circles. Circle how many were taken away." "Count all the
  // counters. Circle how many." "Start with 4. Add 3 more. Circle how many now." Three number cards: the answer and two
  // real mistakes (the other part, the whole). Draw it without cards: "There are 4 ducks. Draw more ducks to make 7.",
  // "First 6. Now 8. Color yellow counters to make 8.", "First 8. Now there are 6. Draw an X on the ones taken away."
  // (a box for how many; meta.keyPicture draws the finished picture). P.form: xleft | more | added | taken | all | start |
  // tomake | objmore ("There are 4 apples. Draw 2 more.") | color | xtaken; P.obj: apple | cookie | fish | duck (xleft, tomake). Tiers by the whole: 2 to 5, 6 to 8, 9, 10.
  var PK_TIERS = [{ lo: 3, hi: 5, simple: 1 }, { lo: 6, hi: 8, simple: 1 }, { lo: 9, hi: 10, simple: 1 }];
  var PK_CARD = '#fff3c4';
  function pkFrame(cells, s, label) {
    // one ten frame; cells: 'r' red, 'y' yellow, 'd' an empty dashed circle, 'x' red crossed out, '' empty
    var body = '', x0 = label ? 120 : 2;
    if (label) body += '<g data-part="label"><text x="56" y="' + (s * 0.95) + '" text-anchor="middle" font-size="64" font-weight="700" ' + F + '>' + label[0] + '</text><text x="56" y="' + (s * 1.85) + '" text-anchor="middle" font-size="28" font-weight="700" ' + F + '>' + label[1] + '</text></g>';
    body += '<g data-part="frame">';
    for (var i = 0; i < 10; i++) {
      var cx = x0 + (i % 5) * s, cy = 2 + Math.floor(i / 5) * s, c = cells[i] || '';
      body += '<rect x="' + cx + '" y="' + cy + '" width="' + s + '" height="' + s + '" fill="#fffdf5" stroke="#222" stroke-width="2.5"/>';
      if (c === 'r' || c === 'x') body += counter(cx + s / 2, cy + s / 2, s, RED) + (c === 'x' ? cross(cx + s / 2, cy + s / 2, s) : '');
      else if (c === 'y') body += counter(cx + s / 2, cy + s / 2, s, YEL);
      else if (c === 'd') body += '<circle data-empty="1" cx="' + (cx + s / 2) + '" cy="' + (cy + s / 2) + '" r="' + (s * 0.36) + '" fill="none" stroke="#999" stroke-width="3" stroke-dasharray="6 5"/>';
    }
    return { svg: body + '</g>', w: x0 + 5 * s + 4, h: 2 * s + 4 };
  }
  function pkObjects(kind, n, marks, s, label) {
    // n objects in rows of 5; marks[i]: 'x' crossed out, 'k' added in the key (drawn by the student)
    var body = '', x0 = label ? 130 : 4;
    if (label) body += '<g data-part="label"><text x="60" y="' + (s * 1.0) + '" text-anchor="middle" font-size="64" font-weight="700" ' + F + '>' + label[0] + '</text><text x="60" y="' + (s * 1.8) + '" text-anchor="middle" font-size="28" font-weight="700" ' + F + '>' + label[1] + '</text></g>';
    body += '<g data-part="objs">';
    for (var i = 0; i < n; i++) {
      var x = x0 + (i % 5) * s * 1.12 + s / 2, y = 4 + Math.floor(i / 5) * s * 1.1 + s / 2, m = marks[i] || '';
      body += (m === 'k' ? '<g data-key="1">' : '') + Regen.drawObj(kind, x, y, s) + (m === 'k' ? '</g>' : '') + (m === 'x' ? cross(x, y, s) : '');
    }
    return { svg: body + '</g>', w: x0 + 5 * s * 1.12 + 6, h: Math.max(Math.ceil(n / 5) * s * 1.1 + 8, label ? s * 2 + 4 : 0) };
  }
  function pkCards(nums, y, s) {
    var body = '<g data-part="cards">';
    nums.forEach(function (v, i) {
      var x = 10 + i * (s + 34);
      body += '<rect x="' + x + '" y="' + y + '" width="' + s + '" height="' + (s * 1.15) + '" rx="10" fill="' + PK_CARD + '" stroke="#222" stroke-width="3"/>' +
        '<text x="' + (x + s / 2) + '" y="' + (y + s * 0.82) + '" text-anchor="middle" font-size="' + (s * 0.66) + '" font-weight="700" ' + F + '>' + v + '</text>';
    });
    return body + '</g>';
  }
  function pkScene(v, P, key) {
    var f = P.form || 'xleft', s = 62, top, cells = [], i, marks = [];
    if (f === 'xleft' || f === 'tomake' || f === 'objmore') {
      if (f === 'xleft') for (i = 0; i < v.w; i++) marks.push(key && i >= v.w - v.k ? 'x' : '');
      var n = f === 'xleft' ? v.w : (key ? v.w : v.w - v.k);
      if (f !== 'xleft') for (i = 0; i < n; i++) marks.push(i >= v.w - v.k ? 'k' : '');
      top = pkObjects(P.obj || 'apple', n, marks, 58, f === 'tomake' ? [v.w, 'now'] : null);
    } else {
      for (i = 0; i < 10; i++) {
        var c = '';
        if (f === 'all' || f === 'added') c = i < v.w - v.k ? 'r' : i < v.w ? 'y' : '';
        else if (f === 'taken') c = i < v.w - v.k ? 'r' : i < v.w ? 'd' : '';
        else if (f === 'more' || f === 'start') c = i < v.w - v.k ? 'r' : i < v.w && key ? 'y' : '';
        else if (f === 'color') c = i < v.w - v.k ? 'r' : i < v.w && key ? 'y' : '';
        else if (f === 'xtaken') c = i < v.w ? (key && i >= v.w - v.k ? 'x' : 'r') : '';
        cells.push(c);
      }
      top = pkFrame(cells, s, f === 'color' ? [v.w, 'now'] : f === 'xtaken' ? [v.w, 'first'] : null);
    }
    var body = top.svg, W = top.w, H = top.h;
    if (v.cards) { body += pkCards(v.cards, H + 18, 78); W = Math.max(W, 10 + 3 * 112); H += 18 + 78 * 1.15 + 4; }
    return svgWrap(Math.ceil(W), Math.ceil(H), body, 'count and circle');
  }
  Regen.register('addsub_pk', {
    label: 'PK: count, draw and circle how many', grades: ['PK'],
    defaults: { PK: 1 },
    tiers: function () { return PK_TIERS; },
    pick: function (r, t, P) {
      var f = P.form || 'xleft';
      for (var tries = 0; tries < 300; tries++) {
        var w = ri(r, t.lo, t.hi), addOn = ['tomake', 'color', 'objmore', 'more', 'start'].indexOf(f) >= 0,
          k = ri(r, 1, addOn ? Math.min(w - 1, t.lo <= 3 ? 2 : t.lo <= 6 ? 3 : 4) : w - 1), rest = w - k;  // PK adds on a few at a time
        if (k === rest && r() < 0.8) continue;
        var v = { w: w, k: k };
        if (['tomake', 'color', 'xtaken', 'objmore'].indexOf(f) < 0) {
          var right = f === 'xleft' ? rest : f === 'added' || f === 'taken' ? k : w, other = f === 'xleft' ? [k, w] : f === 'added' || f === 'taken' ? [rest, w] : [rest, k];
          if (other[0] === right || other[1] === right || other[0] === other[1]) continue;
          v.cards = K.shuffle(r, [right].concat(other));
        }
        return v;
      }
      throw new Error('addsub_pk');
    },
    build: function (v, P) {
      var f = P.form || 'xleft', obj = P.obj || 'apple', w = v.w, k = v.k, rest = w - k, noun = function (n) { return Regen.objNoun(obj, n); };
      var Q = {
        xleft: ['Draw an X on ' + k + ' ' + noun(k) + '. Circle how many are left.', rest, 'Draw ' + k + ' X.', 'Count the ones with no X.'],
        more: ['Draw ' + k + ' more counter' + (k === 1 ? '' : 's') + '. Circle how many now.', w, 'Draw ' + k + ' more.', 'Count them all.'],
        start: ['Start with ' + rest + '. Add ' + k + ' more. Circle how many now.', w, 'Add ' + k + ' more.', 'Count them all.'],
        added: ['Count the yellow counters. Circle how many were added.', k, 'Find the yellow ones.', 'Count only the yellow.'],
        taken: ['Count the empty circles. Circle how many were taken away.', k, 'Find the empty circles.', 'Count only the empty circles.'],
        all: ['Count all the counters. Circle how many.', w, 'Count the red.', 'Count on the yellow.'],
        tomake: ['There ' + (rest === 1 ? 'is 1 ' : 'are ' + rest + ' ') + noun(rest) + '. Draw more ' + noun(2) + ' to make ' + w + '.', k, 'Count on from ' + rest + ' to ' + w + '.', 'Count what you drew.'],
        objmore: ['There ' + (rest === 1 ? 'is 1 ' : 'are ' + rest + ' ') + noun(rest) + '. Draw ' + k + ' more.', w, 'Draw ' + k + ' more.', 'Count them all.'],
        color: ['First ' + rest + '. Now ' + w + '. Color yellow counters to make ' + w + '.', k, 'Count on from ' + rest + ' to ' + w + '.', 'Count the yellow ones.'],
        xtaken: ['First ' + w + '. Now there ' + (rest === 1 ? 'is' : 'are') + ' ' + rest + '. Draw an X on the ones taken away.', k, 'Count back from ' + w + ' to ' + rest + '.', 'Count the X.']
      }[f];
      var ansN = Q[1], cards = !!v.cards, meta = { w: w, k: k, max: w };
      var why = {}; why[w] = 'counted them all'; why[k] = f === 'xleft' ? 'counted the ones with an X' : 'counted the ones added or taken'; why[rest] = 'counted the first ones only';
      var core = {
        prompt: Q[0] + (cards ? '' : ' How many?'), frame: cards ? '' : '[]', picture: pkScene(v, P, false),
        steps: [{ text: Q[2], change: f === 'xleft' || f === 'xtaken' ? k + ' X' : f === 'tomake' || f === 'objmore' || f === 'more' || f === 'start' || f === 'color' ? k + ' more' : 'count', say: 'Touch each one as you count.' },
          { text: Q[3], change: String(ansN), say: 'Say the numbers with me.' },
          { text: cards ? 'Circle the number.' : 'Write how many.', change: String(ansN), say: 'The answer is ' + ansN + '.' }],
        mistake: (ansN === w ? k : w) + ' = ' + (ansN === w ? 'counted only one part.' : 'counted them all.'), meta: meta
      };
      if (cards) {
        core.ans = [String(ansN)];
        core.choices = { style: 'circle', items: v.cards.map(String), right: v.cards.indexOf(ansN), why: v.cards.map(function (x) { return x === ansN ? '' : (why[x] || 'counted wrong'); }) };
        core.picture = pkScene(Object.assign({}, v, { cards: null }), P, false);
      } else core.ans = [String(ansN)];
      if (['more', 'start', 'xleft', 'tomake', 'objmore', 'color', 'xtaken'].indexOf(f) >= 0) meta.keyPicture = pkScene(Object.assign({}, v, { cards: null }), P, true);
      return core;
    },
    demo: [
      { label: 'PK, Draw an X on 4 fish', params: { grade: 'PK', form: 'xleft', obj: 'fish', tier: 2 }, values: { w: 10, k: 4, cards: [4, 6, 10] }, src: 'PK4 · Take away · You Do: "Draw an X on 4 fish. Circle how many are left." (exact)' },
      { label: 'PK, Draw more ducks to make 7', params: { grade: 'PK', form: 'tomake', obj: 'duck', tier: 1 }, values: { w: 7, k: 3 }, src: 'PK4 · How many did I add? · You Do: "There are 4 ducks. Draw more ducks to make 7." (exact)' }]
  });


  // ------------------------------------------------------------ 35. columns: write the answer under the line (K to G4)
  // "Add or subtract. Write the answer under the line." (6 + 4, 10 − 3 in two columns), "Write the answer." (K: 2 + 3
  // down a column), "Add in columns." (T O: 43 + 5), "Subtract. Write the answer under the line." (60 − 40, 80 − 30),
  // "Add. Is there an exchange?" (5-digit). One to three small columns side by side, each with its answer box under the
  // line (<foreignObject data-slot>). Tiers by the hardest kind of calculation (the addsub_pick kinds, with 5 and tens):
  // w5, w10, w20, 2d1, 10s, 2d10, 2d2, 3d1, 3d10, 3d2, 3d3, 4d, 5d. P.op: + | − | mix; P.cols: 1 to 3; P.pv: place headers.
  var COLS_K = ['w5', 'w10', 'w20', '2d1', '10s', '2d10', '2d2', '3d1', '3d10', '3d2', '3d3', '4d', '5d'];
  function colsNums(r, k, op) {
    if (k === 'w5') return calcPick(r, 'w5', op);
    if (k === '10s') {
      for (var tries = 0; tries < 500; tries++) {
        var a = 10 * ri(r, 2, 9), b = 10 * ri(r, 1, 8);
        if (op === '+' ? a + b > 90 || a + b <= 20 : b >= a || a <= 20) continue;
        return { a: a, b: b };
      }
    }
    return pickNums(r, k, op);
  }
  function colsPic(list, P) {
    var maxD = 0;
    list.forEach(function (c) { maxD = Math.max(maxD, nd(c.a), nd(c.b), nd(calc(c.a, c.op, c.b))); });
    var cw = maxD > 3 ? 42 : 46, colW = 34 + maxD * cw, gap = 34, hy = P.pv ? 30 : 0, r1 = hy + 4, r2 = r1 + 56, ly = r2 + 64, body = '';
    list.forEach(function (c, i) {
      var x0 = 6 + i * (colW + gap) + 30, g = '<g data-part="col' + i + '">';
      if (P.pv) for (var k = maxD - 1; k >= 0; k--) {
        var hx = x0 + (maxD - 1 - k) * cw;
        g += '<rect x="' + hx + '" y="0" width="' + cw + '" height="28" fill="' + K.PV_COLOR[k] + '" stroke="#555" stroke-width="1.5"/>' +
          '<text x="' + (hx + cw / 2) + '" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">' + K.PLACE_SHORT[k] + '</text>';
      }
      [[c.a, r1, 'top'], [c.b, r2, 'bottom']].forEach(function (row) {
        var str = String(row[0]);
        for (var j = 0; j < str.length; j++) g += '<text data-row="' + row[2] + '" x="' + (x0 + (maxD - str.length + j) * cw + cw / 2) + '" y="' + (row[1] + 42) + '" text-anchor="middle" font-size="40" font-weight="700" ' + F + '>' + str[j] + '</text>';
      });
      g += '<text data-row="op" x="' + (x0 - 15) + '" y="' + (r2 + 42) + '" text-anchor="middle" font-size="40" font-weight="700" ' + F + '>' + sym(c.op) + '</text>';
      g += '<line x1="' + (x0 - 28) + '" y1="' + ly + '" x2="' + (x0 + maxD * cw) + '" y2="' + ly + '" stroke="#222" stroke-width="3"/>';
      g += '<foreignObject data-slot="' + i + '" x="' + (x0 - 4) + '" y="' + (ly + 8) + '" width="' + (maxD * cw + 8) + '" height="58"></foreignObject>';
      body += g + '</g>';
    });
    return svgWrap(12 + list.length * colW + (list.length - 1) * gap, ly + 72, body, 'calculations in columns');
  }
  Regen.register('addsub_cols', {
    label: 'Write the answer under the line (columns)', grades: ['K', 'G1', 'G2', 'G3', 'G4', 'G5'],
    defaults: { K: { k: 'w5' }, G1: { k: '2d1' }, G2: { k: '2d2' }, G3: { k: '3d3' }, G4: { k: '5d' }, G5: { k: '5d' } },
    tiers: function () { return COLS_K.map(function (k) { return { k: k, simple: 1 }; }); },
    pick: function (r, t, P) {
      var n = Math.max(1, Math.min(3, P.cols || 2)), first = r() < 0.5 ? '+' : MINUS, list = [], seen = {};
      for (var tries = 0; list.length < n && tries < 200; tries++) {
        var op = P.op === 'mix' ? (list.length % 2 ? (first === '+' ? MINUS : '+') : first) : P.op || '+';
        var c = colsNums(r, t.k, op), key = c.a + op + c.b;
        if (seen[key]) continue;
        seen[key] = 1; list.push({ a: c.a, b: c.b, op: op });
      }
      return { list: list };
    },
    build: function (v, P) {
      var L = v.list, ops = L.map(function (c) { return c.op; }), res = L.map(function (c) { return calc(c.a, c.op, c.b); });
      var word = ops.every(function (o) { return o === '+'; }) ? 'Add.' : ops.every(function (o) { return o === MINUS; }) ? 'Subtract.' : 'Add or subtract.';
      var prompt = word + (P.under === 0 ? '' : L.length > 1 ? ' Write each answer under the line.' : ' Write the answer under the line.');
      var steps = [{ text: 'Look at the sign in each column.', change: ops.join(' '), say: 'Plus means add. Minus means take away.' }];
      L.forEach(function (c, i) {
        var e = Math.max(c.a, c.b) > 20 ? exchanges(c.a, c.b, c.op) : 0;
        steps.push({ text: (c.a < 10 && c.b < 10 ? '' : 'Start with the ones. ') + fmt(c.a) + ' ' + sym(c.op) + ' ' + fmt(c.b) + ' = ' + fmt(res[i]) + '.', change: fmt(res[i]),
          say: e ? 'Remember the exchange.' : c.a < 10 && c.b < 10 ? 'Count ' + (c.op === '+' ? 'on' : 'back') + '.' : 'No exchange this time.' });
      });
      steps.push({ text: 'Write each answer under the line.', change: res.map(fmt).join(', '), say: 'Check each answer.' });
      var last = L[L.length - 1], lr = res[res.length - 1], e = Math.max(last.a, last.b) > 20 ? exchanges(last.a, last.b, last.op) : 0, wrong = e ? noExchange(last.a, last.b, last.op) : calc(last.a, last.op === '+' ? MINUS : '+', last.b);
      if (wrong === lr || wrong < 0) wrong = lr + 1;
      return {
        prompt: prompt, frame: '', picture: colsPic(L, P), ans: res.map(fmt), join: ', ', leak: 'joined', steps: steps,
        mistake: fmt(wrong) + (e ? (last.op === '+' ? ' = an exchange was not carried.' : ' = took the smaller digit from the greater.') : wrong === lr + 1 ? ' = counted one too many.' : ' = used the wrong sign.'),
        meta: { slots: L.length, max: Math.max.apply(null, L.map(function (c) { return Math.max(c.a, c.b); }).concat(res)), answerText: res.map(fmt).join(', ') }
      };
    },
    demo: [
      { label: 'G1, add or subtract', params: { grade: "G1", op: "mix", cols: 2, tier: 1 }, values: { list: [{ a: 6, b: 4, op: '+' }, { a: 10, b: 3, op: '−' }] }, src: 'Grade 1 · Bonds to 10 · "Add or subtract. Write the answer under the line." 6 + 4, 10 − 3 (exact)' },
      { label: 'G1, subtract 10s', params: { grade: "G1", op: "−", cols: 2, tier: 4 }, values: { list: [{ a: 60, b: 40, op: '−' }, { a: 80, b: 30, op: '−' }] }, src: 'Grade 1 · Add and subtract 10s · "Subtract. Write the answer under the line." (exact)' }]
  });


  // ------------------------------------------------------------ 36. function machine: IN, + 50, OUT (G1 to G3)
  // "231 goes into the machine. What comes out?" (IN 231, + 50, OUT), "895 comes out of the machine. What number went
  // in?" (work back: the inverse), "476 goes into the machine. Write the number after each step. What comes out?"
  // (+ 200, + 20, + 2). The boxes to fill sit in the picture (data-slot). Tiers: add or take ones, tens, hundreds with
  // no exchange, then tens across a hundred. P.form: out | in | steps; P.op: + | −.
  var MACH_TIERS = [{ k: 1, simple: 1 }, { k: 10, simple: 1 }, { k: 100, simple: 1 }, { k: 'x', simple: 1 }];
  function machPic(start, rules, slots, outVal, form) {
    var bw = 104, bh = 62, mw = 108, gap = 30, x = 4, y = 28, body = '', slot = 0, W = 0;
    function box(val, name, label) {
      var g = '<g data-part="' + name + '">' + (label ? '<text x="' + (x + bw / 2) + '" y="18" text-anchor="middle" font-size="17" font-weight="700" fill="#555">' + label + '</text>' : '') +
        '<rect x="' + x + '" y="' + y + '" width="' + bw + '" height="' + bh + '" rx="8" fill="#fff" stroke="#222" stroke-width="3"/>';
      if (label) g = g.replace('y="18"', 'y="' + (y - 10) + '"');
      if (val === null) g += '<foreignObject data-slot="' + (slot++) + '" x="' + (x + 8) + '" y="' + (y + 6) + '" width="' + (bw - 16) + '" height="' + (bh - 12) + '"></foreignObject>';
      else g += '<text x="' + (x + bw / 2) + '" y="' + (y + 43) + '" text-anchor="middle" font-size="34" font-weight="700" ' + F + '>' + fmt(val) + '</text>';
      body += g + '</g>'; x += bw;
    }
    function arrow() { body += '<line x1="' + (x + 4) + '" y1="' + (y + bh / 2) + '" x2="' + (x + gap - 6) + '" y2="' + (y + bh / 2) + '" stroke="#222" stroke-width="3"/><polygon points="' + (x + gap - 4) + ',' + (y + bh / 2) + ' ' + (x + gap - 14) + ',' + (y + bh / 2 - 7) + ' ' + (x + gap - 14) + ',' + (y + bh / 2 + 7) + '" fill="#222"/>'; x += gap; }
    box(form === 'in' ? null : start, 'in', 'IN'); arrow();
    rules.forEach(function (ru, i) {
      body += '<g data-part="rule' + i + '"><rect x="' + x + '" y="' + (y - 8) + '" width="' + mw + '" height="' + (bh + 16) + '" rx="6" fill="#dbe9f6" stroke="#2f6fbd" stroke-width="3"/>' +
        '<text x="' + (x + mw / 2) + '" y="' + (y + 44) + '" text-anchor="middle" font-size="32" font-weight="700" ' + F + '>' + sym(ru.op) + ' ' + fmt(ru.n) + '</text></g>';
      x += mw; arrow();
      if (i < rules.length - 1) {
        box(null, 'mid' + i, '');
        if (x > 250) { W = Math.max(W, x + 4); x = 4; y += bh + 58; } // a long machine goes on to a second row
        arrow();
      }
    });
    box(form === 'in' ? outVal : null, 'out', 'OUT');
    return svgWrap(Math.max(W, x + 4), y + bh + 14, body, 'function machine');
  }
  function machCross(a, op, n) { var p = n >= 100 ? 100 : n >= 10 ? 10 : 1, d = Math.floor(a / p) % 10, m = n / p; return op === '+' ? d + m >= 10 : d < m; }
  Regen.register('addsub_machine', {
    label: 'Function machine: in, rule, out', grades: ['G1', 'G2', 'G3'],
    defaults: { G1: { k: 10 }, G2: { k: 10 }, G3: { k: 'x' } },
    tiers: function () { return MACH_TIERS; },
    pick: function (r, t, P) {
      var op = P.op || '+', form = P.form || 'out';
      var places = form === 'steps' ? (t.k === 1 ? [1] : t.k === 10 ? [10, 1] : [100, 10, 1]) : [t.k === 'x' ? 10 : t.k];
      for (var tries = 0; tries < 3000; tries++) {
        var a = ri(r, 101, 899), rules = [], cur = a, ok = true;
        places.forEach(function (pl) { rules.push({ op: op, n: pl * ri(r, 1, pl === 1 ? 8 : 6) }); });
        rules.forEach(function (ru) {
          var nx = calc(cur, ru.op, ru.n), want = t.k === 'x' && ru.n >= 10 && ru.n < 100;
          if (nx < 100 || nx > 999 || machCross(cur, ru.op, ru.n) !== want) ok = false;
          cur = nx;
        });
        if (ok) return { a: a, rules: rules };
      }
      throw new Error('addsub_machine');
    },
    build: function (v, P) {
      var form = P.form || 'out', vals = [v.a];
      v.rules.forEach(function (ru) { vals.push(calc(vals[vals.length - 1], ru.op, ru.n)); });
      var out = vals[vals.length - 1], R0 = v.rules[0], inv = R0.op === '+' ? MINUS : '+', ans, prompt, steps;
      if (form === 'in') {
        ans = [fmt(v.a)];
        prompt = fmt(out) + ' comes out of the machine. What number went in?';
        steps = [{ text: 'Work backward from OUT.', change: 'start at ' + fmt(out), say: 'Undo the machine.' },
          { text: 'Do the inverse: ' + sym(inv) + ' ' + fmt(R0.n) + '.', change: fmt(out) + ' ' + sym(inv) + ' ' + fmt(R0.n) + ' = ' + fmt(v.a), say: 'The inverse of ' + (R0.op === '+' ? 'add' : 'subtract') + ' is ' + (R0.op === '+' ? 'subtract.' : 'add.') },
          { text: 'Write the number that went in.', change: fmt(v.a), say: fmt(v.a) + ' goes in.' }];
      } else {
        ans = vals.slice(1).map(fmt);
        prompt = fmt(v.a) + ' goes into the machine. ' + (v.rules.length > 1 ? 'Write the number after each step. ' : '') + 'What comes out?';
        steps = [{ text: 'Start with the IN number.', change: 'start at ' + fmt(v.a), say: 'Read the rule in the machine.' }];
        v.rules.forEach(function (ru, i) { steps.push({ text: fmt(vals[i]) + ' ' + sym(ru.op) + ' ' + fmt(ru.n) + ' = ' + fmt(vals[i + 1]) + '.', change: fmt(vals[i + 1]), say: 'Watch the ' + (ru.n >= 100 ? 'hundreds' : ru.n >= 10 ? 'tens' : 'ones') + ' digit.' }); });
        steps.push({ text: 'Write what comes out.', change: ans.join(', '), say: fmt(out) + ' comes out.' });
      }
      var lastAns = form === 'in' ? v.a : out, wrong = form === 'in' ? calc(out, R0.op, R0.n) : calc(vals[vals.length - 2], inv, v.rules[v.rules.length - 1].n);
      return {
        prompt: prompt, frame: '', picture: machPic(v.a, v.rules, null, out, form), ans: ans, join: ', ', leak: 'joined', steps: steps,
        mistake: wrong > 0 && wrong !== lastAns ? fmt(wrong) + (form === 'in' ? ' = did the rule again, not the inverse.' : ' = used the wrong sign.')
          : fmt(lastAns + (R0.n >= 100 ? 100 : R0.n >= 10 ? 10 : 1)) + ' = moved one step too many.',
        meta: { slots: ans.length, max: Math.max.apply(null, vals), answerText: ans.join(', ') }
      };
    },
    demo: [
      { label: 'G2, 231 in, + 50', params: { grade: 'G2', form: 'out', tier: 1 }, values: { a: 231, rules: [{ op: '+', n: 50 }] }, src: 'Grade 2 · Spot the pattern · "231 goes into the machine. What comes out?" (exact)' },
      { label: 'G2, 895 out, + 50', params: { grade: 'G2', form: 'in', tier: 1 }, values: { a: 845, rules: [{ op: '+', n: 50 }] }, src: 'Grade 2 · Spot the pattern · "895 comes out of the machine. What number went in?" (exact)' }]
  });

  // ------------------------------------------------------------ 38. fill in the frame (regen-80 round 3)
  // Short frames the lessons use around the main skill, each in the lesson's own words (P.form):
  //   swap    "4 + 1 = 5. Swap the parts. Complete. | 1 + 4 = []" (K). The given fact is part of the picture, marked
  //           data-tool="1" (the tool the student reads, as a chart's labels: regen.js leaks leaves it out), with its counters.
  //   diff    "Find the difference. | The difference between 7 and 4 is []. 7 − 4 = []" (K)
  //   jumps   "Count the jumps from 9 to 5. Complete. | 9 − [] = 5" (P.draw: "Draw the jumps from 10 back to 4. Count them.")
  //   sides   "Find the missing number. Make both sides the same. | 10 + 6 = 12 + []" (G1)
  //   more10  "Complete the sentences. | 10 more than 23 is [] / 10 less than 23 is []" (P.lines 4: and the inverse lines)
  //   bridge  "Find 25 + 7. | 25 + [] = [] / [] + [] = []" (make the next 10, then add the rest; G1, G2)
  //   unit    "How many tens make 1 hundred?" (P.ask how), "1 hundred = [] tens" (eq), "40 = [] tens" (num) (G1 to G4)
  //   has     "342 has [] tens" (P.place: ones, tens, hundreds; P.pic: base 10 blocks)
  //   regroup "16 tens is 1 hundred and [] tens" (P.ask and), "12 ones = [] ten and [] ones" (two), "13 tens = [] hundred + [] tens" (plus)
  //   seq     "Count back. 9, 8, 7, []" "Count on from 5. 5, 6, 7, []" "Count back in tens. 150, 140, 130, []" (P.dir; P.circle:
  //           "Count in 10s: 470, 480, 490. Circle the next number." with 3 numbers to circle)
  var FILL_TIERS = {
    swap: [{ k: 'w3', simple: 1 }, { k: 'w5', simple: 1 }, { k: 'w10', simple: 1 }, { k: 'w20', simple: 1 }],
    diff: [{ k: 'w5', simple: 1 }, { k: 'w10', simple: 1 }, { k: 'w20', simple: 1 }],
    jumps: [{ k: 'w5', simple: 1 }, { k: 'w10', simple: 1 }, { k: 'w20', simple: 1 }],
    sides: [{ k: 'w10', simple: 1 }, { k: 'w20', simple: 1 }, { k: '2d', simple: 1 }],
    more10: [{ k: 'd1', d: 1, simple: 1 }, { k: 'd10', d: 10, simple: 1 }, { k: 'x100', d: 10, simple: 1 }, { k: 'd100', d: 100, simple: 1 }],
    bridge: [{ k: 'teen', simple: 1 }, { k: '2d', simple: 1 }, { k: '3d', simple: 1 }],
    unit: [{ k: 'o1', simple: 1 }, { k: 0, simple: 1 }, { k: 1, simple: 1 }, { k: 2, simple: 1 }],
    has: [{ k: 'teen', simple: 1 }, { k: '2d', simple: 1 }, { k: '3d', simple: 1 }, { k: '4d', simple: 1 }],
    regroup: [{ k: 0, simple: 1 }, { k: 1, simple: 1 }, { k: 2, simple: 1 }],
    nmore: [{ k: '2d', simple: 1 }, { k: '3d', simple: 1 }, { k: '4d', simple: 1 }],
    seq: [{ k: '1w5', d: 1, simple: 1 }, { k: '1w10', d: 1, simple: 1 }, { k: '1w20', d: 1, simple: 1 }, { k: '10', d: 10, simple: 1 }, { k: '10x', d: 10, simple: 1 }, { k: '100', d: 100, simple: 1 }]
  };
  var FILL_DEF = {
    swap: { K: 'w10', G1: 'w20' }, diff: { K: 'w10', G1: 'w20' }, jumps: { K: 'w10', G1: 'w20' }, sides: { K: 'w10', G1: 'w20', G2: '2d' },
    more10: { K: 'd1', G1: 'd10', G2: 'x100' }, bridge: { G1: '2d', G2: '3d' }, unit: { G1: 0, G2: 1, G3: 1, G4: 2 },
    has: { G1: '2d', G2: '3d', G3: '3d', G4: '4d' }, regroup: { G1: 0, G2: 1, G3: 1, G4: 0 }, nmore: { G2: '3d', G3: '3d', G4: '4d' }, seq: { K: '1w10', G1: '1w20', G2: '10' }
  };
  var UNIT1 = ['one', 'ten', 'hundred', 'thousand'], UNITS = ['ones', 'tens', 'hundreds', 'thousands'];
  function unitW(n, k) { return n === 1 ? UNIT1[k] : UNITS[k]; }
  // the given fact, as the tool the student reads (data-tool), over its counters: a red, then b yellow
  function swapPic(a, b) {
    var s = 40, n = a + b, W = Math.max(n * s + Math.floor((n - 1) / 5) * 8, 300), body = '';
    body += '<text data-tool="1" x="' + (W / 2) + '" y="44" text-anchor="middle" font-size="44" font-weight="700" ' + F + '>' + a + ' + ' + b + ' = ' + n + '</text>';
    body += '<g data-part="counters">';
    for (var i = 0; i < n; i++) body += counter(s / 2 + i * s + Math.floor(i / 5) * 8, 64 + s / 2, s, i < a ? RED : YEL);
    return svgWrap(W + 4, 64 + s + 6, body + '</g>', 'a fact and its counters');
  }
  function fillPick(r, t, P) {
    var f = P.form || 'swap', a, b, c, d, n;
    for (var tries = 0; tries < 600; tries++) {
      if (f === 'nmore') {
        // "Find 200 more than 345." "What is 20 more than 50?" (round 3): A is a few tens or hundreds (P.u), B a number of the tier's size
        var ND = { '2d': 2, '3d': 3, '4d': 4 }[t.k], u = Math.min(P.u || (ND === 2 ? 10 : 100), Math.pow(10, ND - 1)), less = P.op === MINUS;
        a = u * ri(r, 1, 9); b = P.round ? Math.pow(10, ND - 1) * ri(r, 1, 9) : ND === 2 ? 10 * ri(r, 1, 9) : K.randD(r, ND);
        c = less ? b - a : b + a;
        if (c < 1 || nd(c) > ND || a === b || a === c || (P.round && b % Math.pow(10, ND - 1)) || nd(b) !== ND && ND > 2) continue;
        return { a: a, b: b, c: c, op: less ? MINUS : '+' };
      }
      if (f === 'swap' || f === 'diff') {
        var lo = { w3: 3, w5: f === 'swap' ? 5 : 3, w10: 6, w20: 11 }[t.k], hi = { w3: 4, w5: 5, w10: 10, w20: 20 }[t.k];
        n = ri(r, lo, hi);
        if (f === 'swap') { a = ri(r, 1, n - 1); b = n - a; if (a === b) continue; return { a: a, b: b }; }
        a = n; b = ri(r, 1, a - 1); d = a - b;
        if (d === b || d === a || b === a) continue;
        return { a: a, b: b };
      }
      if (f === 'jumps') {
        var top = { w5: 5, w10: 10, w20: 20 }[t.k];
        a = ri(r, { w5: 3, w10: 6, w20: 11 }[t.k], top); d = ri(r, 2, Math.min(a - 1, t.k === 'w20' ? 9 : a - 1)); b = a - d;
        if (d === b || d === a || b < 1 && t.k !== 'w5') continue;
        if (t.k === 'w20' && a <= 10) continue;
        return { a: a, b: b };
      }
      if (f === 'sides') {
        if (t.k === 'w10') { a = ri(r, 2, 6); b = ri(r, 2, 9 - a); c = a + ri(r, 1, 2); }
        else if (t.k === 'w20') { a = ri(r, 10, 14); b = ri(r, 3, 9); c = a + ri(r, 1, 3); }
        else { a = ri(r, 21, 69); b = ri(r, 12, 29); c = a + ri(r, 2, 9); }
        d = a + b - c;
        if (d < 1 || new Set([a, b, c, d]).size < 4 || a + b > (t.k === 'w10' ? 10 : t.k === 'w20' ? 20 : 99)) continue;
        return { a: a, b: b, c: c };
      }
      if (f === 'more10') {
        var lines = P.lines === 4 ? 4 : 2, ns = [];
        for (var i = 0; i < lines; i++) {
          var x = t.k === 'd1' ? ri(r, 3, 18) : t.k === 'd10' ? ri(r, 13, 86) : t.k === 'x100' ? ri(r, 91, 109) : ri(r, 150, 850);
          if (t.k === 'x100' && (i < 2 ? x < 92 || x > 99 && x < 101 : false)) { i--; continue; }
          ns.push(x);
        }
        ns[1] = ns[0];
        if (ns.some(function (q) { return q % 10 === 0; })) continue;
        var shown = [], answers = [];
        ns.forEach(function (x, i) {
          var more = i % 2 === 0;
          if (i < 2) { shown.push(x); answers.push(more ? x + t.d : x - t.d); }
          else { shown.push(more ? x + t.d : x - t.d); answers.push(x); }
        });
        if (answers.some(function (y) { return y < 1 || shown.indexOf(y) >= 0 || y === t.d; }) || shown.indexOf(t.d) >= 0) continue;
        if (t.k === 'x100' && Math.max.apply(null, answers.concat(shown)) < 100) continue;
        return { ns: ns };
      }
      if (f === 'bridge') {
        a = t.k === 'teen' ? ri(r, 6, 9) : t.k === '2d' ? ri(r, 13, 88) : ri(r, 113, 988);
        var o = a % 10, need = 10 - o;
        if (o === 0 || need > 7 || need < 2 && t.k !== 'teen') continue;
        b = ri(r, need + 1, 9);
        if (b - need < 1 || b === need * 2 || b - need === need) continue;
        return { a: a, b: b };
      }
      if (f === 'unit') {
        if (P.ask === 'num') { n = t.k === 0 ? ri(r, 2, 9) : t.k === 1 ? (r() < 0.4 ? 10 * ri(r, 1, 9) : ri(r, 11, 99)) : (r() < 0.4 ? 10 * ri(r, 1, 9) : ri(r, 11, 99)); if (n % 10 !== 0 && n % 11 === 0) continue; return { n: n, k: t.k }; }
        n = t.k === 'o1' ? ri(r, 1, 2) : t.k === 0 ? ri(r, 3, 9) : ri(r, 1, 9); return { n: n, k: t.k };
      }
      if (f === 'has') {
        var D = { teen: 2, '2d': 2, '3d': 3, '4d': 4 }[t.k], place = P.place === 'ones' ? 0 : P.place === 'hundreds' ? 2 : P.place === 'thousands' ? 3 : 1;
        if (place >= D) place = D - 1;
        n = t.k === 'teen' ? ri(r, 12, 19) : K.randD(r, D);
        if (t.k === '2d' && n < 21) continue;
        var digs = String(n).split('').reverse(), dg = +digs[place];
        if (dg === 0 || digs.filter(function (q) { return +q === dg; }).length > 1) continue;
        return { n: n, place: place };
      }
      if (f === 'regroup') { n = ri(r, 12, 19); return { n: n, k: t.k }; }
      if (f === 'seq') {
        var back = P.dir === 'on' ? false : true, dd = t.d, s0;
        if (t.k === '1w5') s0 = back ? ri(r, 4, 5) : ri(r, 1, 2);
        else if (t.k === '1w10') s0 = back ? ri(r, 6, 10) : ri(r, 3, 7);
        else if (t.k === '1w20') s0 = back ? ri(r, 13, 20) : ri(r, 10, 16);
        else if (t.k === '10') { s0 = 10 * ri(r, back ? 5 : 2, back ? 19 : 15); if (Math.floor(s0 / 100) !== Math.floor((back ? s0 - 30 : s0 + 30) / 100)) continue; }
        else if (t.k === '10x') { s0 = 10 * ri(r, 12, 88) + (r() < 0.5 ? 0 : ri(r, 1, 9)); var e1 = back ? s0 - 30 : s0 + 30; if (Math.floor(s0 / 100) === Math.floor(e1 / 100) || (back ? (s0 - 20) % 100 > 30 : (s0 + 20) % 100 < 70)) continue; }
        else { s0 = 100 * ri(r, back ? 4 : 1, back ? 9 : 6) + (r() < 0.5 ? 0 : 10 * ri(r, 1, 9)); }
        var seq = [0, 1, 2, 3].map(function (i) { return back ? s0 - i * dd : s0 + i * dd; });
        if (seq[3] < 0) continue;
        return { seq: seq, ord: Math.floor(r() * 1e9) };
      }
    }
    throw new Error('addsub_fill: ' + f);
  }
  function fillBuild(v, P) {
    var f = P.form || 'swap', out = { prompt: 'Complete.', story: '', frame: '', picture: '', ans: [], steps: [], mistake: '', meta: {} }, a = v.a, b = v.b, c, d;
    if (f === 'nmore') {
      var mw = v.op === '+' ? 'more' : 'less';
      out.prompt = (P.ask === 'what' ? 'What is ' : 'Find ') + fmt(a) + ' ' + mw + ' than ' + fmt(b) + (P.ask === 'what' ? '?' : '.'); out.frame = '[]'; out.ans = [fmt(v.c)];
      out.steps = [{ text: mw === 'more' ? 'More than means add.' : 'Less than means take away.', change: fmt(b) + ' ' + v.op + ' ' + fmt(a), say: 'Start at ' + fmt(b) + '.' },
        { text: 'Work it out.', change: fmt(b) + ' ' + v.op + ' ' + fmt(a) + ' = ' + fmt(v.c), say: 'The answer is ' + fmt(v.c) + '.' }];
      out.mistake = fmt(v.op === '+' ? Math.abs(b - a) : b + a) + ' = ' + (v.op === '+' ? 'took away instead of adding.' : 'added instead of taking away.'); out.meta = { a: a, b: b, max: Math.max(b, v.c) };
      return out;
    }
    if (f === 'swap') {
      var w = a + b;
      out.prompt = 'Swap the parts. Complete.'; out.frame = b + ' + ' + a + ' = []'; out.picture = swapPic(a, b); out.ans = [String(w)];
      out.steps = [{ text: 'Read the fact.', change: a + ' + ' + b + ' = ' + w, say: a + ' and ' + b + ' make ' + w + '.' },
        { text: 'Swap the parts.', change: b + ' + ' + a, say: 'The parts change places.' },
        { text: 'The whole stays the same.', change: b + ' + ' + a + ' = ' + w, say: 'The answer is ' + w + '.' }];
      out.mistake = (w + 1) + ' = counted one more. Swapping the parts does not change the whole.'; out.meta = { a: a, b: b, max: w };
    } else if (f === 'diff') {
      d = a - b;
      out.prompt = 'Find the difference.'; out.frame = 'The difference between ' + a + ' and ' + b + ' is [].\n' + a + ' ' + MINUS + ' ' + b + ' = []'; out.ans = [String(d), String(d)];
      out.steps = [{ text: 'Start at the bigger number.', change: a + ' is bigger', say: 'Take the smaller number away.' },
        { text: 'Count on from ' + b + ' to ' + a + '.', change: b + ' + ' + d + ' = ' + a, say: 'That is ' + d + ' more.' },
        { text: 'Write the difference two times.', change: a + ' ' + MINUS + ' ' + b + ' = ' + d, say: 'The difference is ' + d + '.' }];
      out.mistake = (a + b) + ' = added, not found the difference.'; out.meta = { a: a, b: b, max: a };
    } else if (f === 'jumps') {
      d = a - b; var hi = a <= 10 ? 10 : 20, drawIt = !!P.draw;
      out.prompt = drawIt ? 'Draw the jumps from ' + a + ' back to ' + b + '. Count them. Complete.' : 'Count the jumps from ' + a + ' to ' + b + '. Complete.';
      out.frame = a + ' ' + MINUS + ' [] = ' + b; out.picture = jumpLine(0, hi, a, drawIt ? 0 : d, 'left', true); out.ans = [String(d)];
      out.steps = [{ text: 'Start on ' + a + '.', change: 'start at ' + a, say: 'Put your finger on ' + a + '.' },
        { text: (drawIt ? 'Draw' : 'Count') + ' the jumps back to ' + b + '.', change: d + ' jumps', say: 'One jump for each number.' },
        { text: 'Write the number of jumps.', change: a + ' ' + MINUS + ' ' + d + ' = ' + b, say: 'The answer is ' + d + '.' }];
      out.mistake = (d + 1) + ' = counted the start number too.'; out.meta = { a: a, b: b, draw: drawIt ? 1 : 0, max: a };
      if (drawIt) out.meta.keyPicture = jumpLine(0, hi, a, d, 'left', true);
    } else if (f === 'sides') {
      c = v.c; d = a + b - c;
      out.prompt = 'Find the missing number. Make both sides the same.'; out.frame = a + ' + ' + b + ' = ' + c + ' + []'; out.ans = [String(d)];
      out.steps = [{ text: 'Work out the left side.', change: a + ' + ' + b + ' = ' + (a + b), say: 'Both sides must make ' + (a + b) + '.' },
        { text: 'Find what ' + c + ' needs.', change: c + ' + ' + d + ' = ' + (a + b), say: c + ' is ' + (c - a) + ' more than ' + a + '.' },
        { text: 'So the other number is ' + (c - a) + ' less.', change: b + ' ' + MINUS + ' ' + (c - a) + ' = ' + d, say: 'The missing number is ' + d + '.' }];
      out.mistake = (a + b) + ' = wrote the total, not the missing part.'; out.meta = { a: a, b: b, c: c, max: a + b };
    } else if (f === 'more10') {
      var dd = P.d || [1, 10, 10, 100][['d1', 'd10', 'x100', 'd100'].indexOf(v.k)] || 0, lines = [], ans = [];
      dd = v.d;
      v.ns.forEach(function (x, i) {
        var more = i % 2 === 0, y = more ? x + dd : x - dd;
        if (i < 2) { lines.push(dd + ' ' + (more ? 'more' : 'less') + ' than ' + fmt(x) + ' is []'); ans.push(fmt(y)); }
        else { lines.push(dd + ' ' + (more ? 'more' : 'less') + ' than [] is ' + fmt(y)); ans.push(fmt(x)); }
      });
      var place = dd === 1 ? 'ones' : dd === 10 ? 'tens' : 'hundreds';
      out.prompt = 'Complete the sentences.'; out.frame = lines.join('\n'); out.ans = ans; out.join = ', ';
      out.steps = [{ text: 'Look at the ' + place + ' digit.', change: dd + ' more: up 1. ' + dd + ' less: down 1.', say: 'Only the ' + place + ' digit changes.' }];
      lines.forEach(function (l, i) { out.steps.push({ text: 'Line ' + (i + 1) + '.', change: l.replace('[]', ans[i]), say: i < 2 ? (i % 2 ? 'Take away ' : 'Add ') + dd + '.' : 'Work back: ' + (i % 2 ? 'add ' : 'take away ') + dd + '.' }); });
      if (out.steps.length > 5) out.steps = out.steps.slice(0, 5);
      out.steps.push({ text: 'Check each line.', change: ans.join(', '), say: 'The other digits stay the same.' });
      var w0 = v.ns[0] + (dd === 10 ? 1 : 10);
      out.mistake = fmt(w0) + ' = changed the ' + (dd === 10 ? 'ones' : 'tens') + ' digit, not the ' + place + '.';
      out.meta = { d: dd, lines: lines.length, max: Math.max.apply(null, v.ns.map(function (x) { return x + dd; })) };
    } else if (f === 'bridge') {
      var o = a % 10, need = 10 - o, T = a + need, rest = b - need, res = a + b;
      out.prompt = 'Find ' + fmt(a) + ' + ' + b + '.'; out.frame = fmt(a) + ' + [] = []\n[] + [] = []'; out.ans = [String(need), fmt(T), fmt(T), String(rest), fmt(res)];
      out.steps = [{ text: 'Make the next 10 first.', change: fmt(a) + ' + ' + need + ' = ' + fmt(T), say: o + ' and ' + need + ' make 10.' },
        { text: 'Split ' + b + ' into ' + need + ' and ' + rest + '.', change: b + ' = ' + need + ' + ' + rest, say: 'Use ' + need + ' to get to ' + fmt(T) + '.' },
        { text: 'Add the rest.', change: fmt(T) + ' + ' + rest + ' = ' + fmt(res), say: 'The answer is ' + fmt(res) + '.' }];
      out.mistake = fmt(res - 10) + ' = forgot the new ten.'; out.join = ', '; out.leak = 'joined'; out.meta = { a: a, b: b, max: res, answerText: fmt(a) + ' + ' + need + ' = ' + fmt(T) + ', ' + fmt(T) + ' + ' + rest + ' = ' + fmt(res) };
    } else if (f === 'unit') {
      var sm = v.k === 'o1' ? 0 : v.k, big = sm + 1, N = v.n, val = N * Math.pow(10, big), ask = P.ask || 'eq', A;
      if (ask === 'num') { sm = v.k === 2 ? 2 : 1; big = sm + 1; A = N; val = N * Math.pow(10, sm); out.frame = fmt(val) + ' = [] ' + UNITS[sm]; out.prompt = 'Complete.'; }
      else if (ask === 'how') { A = N * 10; out.prompt = 'How many ' + UNITS[sm] + ' make ' + N + ' ' + unitW(N, big) + '?'; out.frame = '[] ' + UNITS[sm]; }
      else { A = N * 10; out.frame = N + ' ' + unitW(N, big) + ' = [] ' + UNITS[sm]; out.prompt = 'Complete.'; }
      out.ans = [fmt(A)];
      if (ask === 'num') {
        out.steps = [{ text: 'Count in ' + UNITS[sm] + '.', change: '1 ' + UNIT1[sm] + ' = ' + fmt(Math.pow(10, sm)), say: 'Each ' + UNIT1[sm] + ' is ' + fmt(Math.pow(10, sm)) + '.' },
          { text: 'How many ' + fmt(Math.pow(10, sm)) + 's make ' + fmt(val) + '?', change: fmt(A) + ' × ' + fmt(Math.pow(10, sm)) + ' = ' + fmt(val), say: fmt(val) + ' is ' + fmt(A) + ' ' + unitW(A, sm) + '.' },
          { text: 'Write the ' + UNITS[sm] + '.', change: fmt(A) + ' ' + unitW(A, sm), say: 'The answer is ' + fmt(A) + '.' }];
        out.mistake = fmt(val) + ' = wrote the number, not the ' + UNITS[sm] + '.'; out.meta = { n: N, k: v.k, max: val };
        return out;
      }
      out.steps = [{ text: '1 ' + UNIT1[big] + ' = 10 ' + UNITS[sm] + '.', change: '1 ' + UNIT1[big] + ' = 10 ' + UNITS[sm], say: 'Ten ' + UNITS[sm] + ' make one ' + UNIT1[big] + '.' },
        { text: N + ' ' + unitW(N, big) + ' is ' + N + ' groups of 10.', change: N + ' × 10 = ' + fmt(A), say: 'Count in tens ' + N + (N === 1 ? ' time.' : ' times.') },
        { text: 'Write the ' + UNITS[sm] + '.', change: fmt(A) + ' ' + UNITS[sm], say: 'The answer is ' + fmt(A) + '.' }];
      out.mistake = (N === 1 ? '1' : String(N)) + ' = wrote the ' + UNITS[big] + ', not the ' + UNITS[sm] + '.';
      out.meta = { n: N, k: v.k, max: val };
    } else if (f === 'has') {
      var digs = String(v.n).split('').reverse(), dg = +digs[v.place];
      // the digit is asked for (614 also has 61 tens in all)
      out.prompt = (P.pic ? 'How many ' + UNITS[v.place] + '?' : P.ask === 'write' ? 'Write how many ' + UNITS[v.place] + ' are in ' + fmt(v.n) + '.' : 'Complete.') + ' Look at the ' + UNITS[v.place] + ' digit.';
      out.frame = P.ask === 'write' ? '[]' : fmt(v.n) + ' has [] ' + UNITS[v.place];
      if (P.pic && v.n < 1000) out.picture = blocksGrid(v.n);
      out.ans = [String(dg)];
      out.steps = [{ text: 'Read the digits.', change: fmt(v.n), say: 'Each digit has a place.' },
        { text: 'Find the ' + UNITS[v.place] + ' digit.', change: 'the ' + UNITS[v.place] + ' digit is ' + dg, say: 'Point to the ' + UNITS[v.place] + ' place.' },
        { text: 'Write it.', change: dg + ' ' + UNITS[v.place], say: 'The answer is ' + dg + '.' }];
      var oth = +digs[v.place === 0 ? 1 : 0];
      out.mistake = oth + ' = read the ' + (v.place === 0 ? 'tens' : 'ones') + ' digit.'; out.meta = { n: v.n, place: v.place, max: v.n };
    } else if (f === 'regroup') {
      var sm2 = v.k, bg = v.k + 1, rr = v.n - 10, ask2 = P.ask || 'two', sU = UNITS[sm2], bU1 = UNIT1[bg];
      if (ask2 === 'and') { out.frame = v.n + ' ' + sU + ' is 1 ' + bU1 + ' and [] ' + sU; out.ans = [String(rr)]; }
      else if (ask2 === 'plus') { out.frame = v.n + ' ' + sU + ' = [] ' + bU1 + ' + [] ' + sU; out.ans = ['1', String(rr)]; }
      else { out.frame = v.n + ' ' + sU + ' = [] ' + bU1 + ' and [] ' + sU; out.ans = ['1', String(rr)]; }
      if (ask2 !== 'and') { out.join = ', '; out.leak = 'joined'; out.meta.answerText = '1 ' + bU1 + ' and ' + rr + ' ' + sU; }
      out.steps = [{ text: '10 ' + sU + ' make 1 ' + bU1 + '.', change: '10 ' + sU + ' = 1 ' + bU1, say: 'Exchange 10 ' + sU + '.' },
        { text: 'Take 10 from ' + v.n + '.', change: v.n + ' ' + MINUS + ' 10 = ' + rr, say: rr + ' ' + sU + ' are left.' },
        { text: 'Write the ' + UNITS[bg] + ' and the ' + sU + '.', change: '1 ' + bU1 + ' and ' + rr + ' ' + sU, say: v.n + ' ' + sU + ' is 1 ' + bU1 + ' and ' + rr + ' ' + sU + '.' }];
      out.mistake = v.n + ' = did not exchange 10 ' + sU + '.'; Object.assign(out.meta, { n: v.n, k: v.k, max: v.n * Math.pow(10, sm2) });
    } else if (f === 'seq') {
      var sq = v.seq, back = sq[1] < sq[0], st = Math.abs(sq[1] - sq[0]), nx = sq[3], how = st === 1 ? '' : ' in ' + (st === 10 ? 'tens' : 'hundreds');
      out.prompt = st === 1 ? (back ? 'Count back.' : 'Count on from ' + sq[0] + '.') : 'Count ' + (back ? 'back' : 'on') + how + '.';
      out.frame = sq.slice(0, 3).map(fmt).join(', ') + ', []'; out.ans = [fmt(nx)];
      var place2 = st === 1 ? 'ones' : st === 10 ? 'tens' : 'hundreds';
      out.steps = [{ text: 'Read the numbers.', change: sq.slice(0, 3).map(fmt).join(', '), say: 'Each number is ' + st + (back ? ' less.' : ' more.') },
        { text: (back ? 'Take away ' : 'Add ') + st + '.', change: fmt(sq[2]) + ' ' + (back ? MINUS : '+') + ' ' + st + ' = ' + fmt(nx), say: 'The ' + place2 + ' digit goes ' + (back ? 'down.' : 'up.') },
        { text: 'Write the next number.', change: fmt(nx), say: 'The next number is ' + fmt(nx) + '.' }];
      var wrong1 = back ? sq[2] + st : sq[2] - st;
      out.mistake = fmt(wrong1 === sq[1] ? (back ? sq[2] - 1 : sq[2] + 1) : wrong1) + ' = counted the wrong way.';
      if (P.circle) {
        var opts = [[nx, '']], dir1 = back ? -1 : 1;
        if (st === 1) opts.push([nx + dir1, 'skipped a number'], [sq[2], 'wrote the last number again']);
        else {
          opts.push([sq[2] + dir1, 'counted in ones, not ' + place2]);
          var hh = Math.floor(sq[2] / (st * 10)), tt = Math.floor(sq[2] / st) % 10, oo = sq[2] % st;
          if (!back && tt === 9) opts.push([String(hh) + '10' + (st === 10 ? String(oo) : String(oo).padStart(2, '0')), 'did not exchange 10 ' + place2]);
          else opts.push([nx + dir1 * st, 'went one step too far']);
        }
        opts = opts.map(function (x) { return [typeof x[0] === 'number' ? fmt(x[0]) : x[0], x[1]]; });
        var rr2 = mulberry(v.ord || 1), ord = K.shuffle(rr2, [0, 1, 2]);
        out.prompt = 'Count ' + (back ? 'back' : st === 1 ? 'on' : '') + (st === 1 ? '' : (back ? ' ' : '') + 'in ' + st + 's') + ': ' + sq.slice(0, 3).map(fmt).join(', ') + '. Circle the next number.';
        out.frame = '';
        out.choices = { style: 'circle', items: ord.map(function (i) { return opts[i][0]; }), right: ord.indexOf(0), why: ord.map(function (i) { return opts[i][1]; }) };
        out.ans = [fmt(nx)];
      }
      out.meta = { d: st, dir: back ? 'back' : 'on', max: Math.max(sq[0], sq[3]) };
    }
    return out;
  }
  Regen.register('addsub_fill', {
    label: 'Fill in the frame (swap, difference, jumps, both sides, 10 more, next 10, units, count on)', grades: ['K', 'G1', 'G2', 'G3', 'G4'],
    defaults: {},
    tiers: function (P) { return FILL_TIERS[P.form || 'swap']; },
    defaultTier: function (P, list) {
      var want = (FILL_DEF[P.form || 'swap'] || {})[P.grade];
      for (var i = 0; i < list.length; i++) if (list[i].k === want) return i;
      return Math.min(1, list.length - 1);
    },
    pick: function (r, t, P) { var v = fillPick(r, t, P); v.k = t.k; if (t.d) v.d = t.d; return v; },
    build: fillBuild,
    demo: [
      { label: 'K, swap the parts', params: { grade: 'K', form: 'swap', tier: 1 }, values: { a: 4, b: 1, k: 'w10' }, src: 'KG · Fact families, addition facts · I Do: "4 + 1 = 5. Swap the parts. Complete. 1 + 4 = []" (exact)' },
      { label: 'K, count the jumps', params: { grade: 'K', form: 'jumps', tier: 1 }, values: { a: 9, b: 5, k: 'w10' }, src: 'KG · Subtraction, counting back · We Do: "Count the jumps from 9 to 5. Complete. 9 − [] = 5" (exact)' },
      { label: 'G1, find 25 + 7', params: { grade: 'G1', form: 'bridge', tier: 1 }, values: { a: 25, b: 7, k: '2d' }, src: 'Grade 1 · Add across a 10 · We Do: "Find 25 + 7. 25 + [] = [] + [] = []" (exact)' },
      { label: 'G3, tens in a hundred', params: { grade: 'G3', form: 'unit', ask: 'how', tier: 1 }, values: { n: 1, k: 1 }, src: 'Grade 3 · Add two 4-digit numbers · Check: "How many tens make 1 hundred? [] tens" (exact)' }]
  });

  // ------------------------------------------------------------ 39. circle all (a fixed number right; regen-80 round 3)
  // "Circle all that cross a 10. | a) 45 + 7 b) 62 + 3 c) 238 + 6 d) 514 + 9" and the like: 4 lettered cards, the lesson's
  // own number of right ones (P.right, 2 or 3), the answer is the letters on a writing line (as multdiv_circlex).
  // P.kind: cross10 | cross100 | noexch | tensonly | true | make | eq | gt | cmp; P.op; P.dir (gt: greater | less).
  // Tiers are the size of the numbers (k); a wrong card is a real near miss (stays in its ten, one exchange, one off).
  var CA_KIND = {
    cross10: { tiers: [2, 3, 4], def: { G1: 2, G2: 3, G3: 3 }, lead: function () { return 'Circle all that cross a 10.'; } },
    cross100: { tiers: [3, 4], def: { G2: 3, G3: 3 }, lead: function () { return 'Circle all that cross a hundred.'; } },
    noexch: { tiers: [2, 3, 4], def: { G1: 2, G2: 3, G3: 3 }, lead: function () { return 'Circle all that need no exchange.'; } },
    tensonly: { tiers: [2, 3, 4], def: { G2: 3, G3: 3 }, lead: function () { return 'Circle all the sums where only the tens digit changes.'; } },
    'true': { tiers: [2, 3, 4], def: { G1: 2, G2: 3, G3: 3 }, lead: function () { return 'Circle all the number sentences that are true.'; } },
    make: { tiers: [1, 2, 3], def: { K: 1, G1: 2, G2: 3 }, lead: function (v) { return 'Circle all that make ' + fmt(v.N) + '.'; } },
    eq: { tiers: [2, 3, 4], def: { G1: 2, G2: 3, G3: 3 }, lead: function (v) { return 'Circle all the sums that are equal to ' + fmt(v.N) + '.'; } },
    gt: { tiers: [3, 4, 5], def: { G2: 3, G3: 4, G4: 5 }, lead: function (v, P) { return 'Circle all the ' + ((P.op || '+') === '+' ? 'sums' : 'differences') + ' that are ' + (P.dir === 'less' ? 'less' : 'greater') + ' than ' + fmt(v.N) + '.'; } },
    cmp: { tiers: [2, 3, 4, 5], def: { G3: 3, G4: 4 }, lead: function (v, P) { return 'Circle all ' + (P.short ? 'with' : 'the calculations with') + ' an answer greater than ' + fmt(v.a) + ' ' + sym(v.op) + ' ' + fmt(v.b) + '.'; } }
  };
  function caCard(r, kind, D, P, v) {
    // one card: { text, truth, why }
    var op = P.op === MINUS ? MINUS : P.op === '+' ? '+' : (r() < 0.5 ? '+' : MINUS), a, b, c;
    var dD = function () { return D <= 2 ? 2 : ri(r, D - 1, D); };
    if (kind === 'cross10') {
      a = K.randD(r, dD()); b = ri(r, 2, 9);
      if (op === MINUS && a - b < 10) return null;
      var cr = op === '+' ? a % 10 + b >= 10 : a % 10 < b;
      return { text: fmt(a) + ' ' + op + ' ' + b, truth: cr, why: cr ? '' : fmt(a) + ' ' + op + ' ' + b + ' = ' + fmt(calc(a, op, b)) + ' stays in the same ten.' };
    }
    if (kind === 'cross100') {
      a = K.randD(r, D); b = 10 * ri(r, 1, 9);
      if (op === MINUS && a - b < 100) return null;
      var t = Math.floor(a / 10) % 10, cr2 = op === '+' ? t + b / 10 >= 10 : t < b / 10;
      return { text: fmt(a) + ' ' + op + ' ' + b, truth: cr2, why: cr2 ? '' : fmt(a) + ' ' + op + ' ' + b + ' = ' + fmt(calc(a, op, b)) + ' stays in the same hundred.' };
    }
    if (kind === 'noexch') {
      a = K.randD(r, D); b = K.randD(r, D);
      if (op === MINUS && a <= b) { var x = a; a = b; b = x; }
      if (op === MINUS && a - b < 10 || op === '+' && nd(a + b) > D) return null;
      var ex = exchanges(a, b, op);
      return { text: fmt(a) + ' ' + op + ' ' + fmt(b), truth: ex === 0, why: ex ? (ex === 1 ? '1 column needs an exchange.' : ex + ' columns need an exchange.') : '' };
    }
    if (kind === 'tensonly') {
      a = K.randD(r, D); var pl = pick(r, D >= 3 ? [0, 1, 1, 2] : [0, 1, 1]); b = ri(r, 1, 8) * Math.pow(10, pl);
      var s = a + b, ch = []; for (var i = 0; i <= D; i++) if (Math.floor(a / Math.pow(10, i)) % 10 !== Math.floor(s / Math.pow(10, i)) % 10) ch.push(i);
      var only = ch.length === 1 && ch[0] === 1;
      return { text: fmt(a) + ' + ' + fmt(b), truth: only, why: only ? '' : fmt(a) + ' + ' + fmt(b) + ' = ' + fmt(s) + ': ' + (ch.length > 1 ? 'more than one digit changes.' : ['the ones', 'the tens', 'the hundreds', 'the thousands'][ch[0]] + ' digit changes.') };
    }
    if (kind === 'true') {
      a = K.randD(r, D); b = ri(r, 2, 9);
      if (op === MINUS && (a % 10 < b)) return null;
      if (op === '+' && a % 10 + b >= 10) return null;
      c = calc(a, op, b); var tr = r() < 0.5, sh = c, why = '';
      if (!tr) { if (r() < 0.6) { sh = calc(a, op, 10 * b); why = 'Used ' + b + ' tens, not ' + b + ' ones.'; } else { sh = Math.floor(c / 10); why = 'Left out a digit.'; } if (sh <= 0 || sh === c) return null; }
      return { text: fmt(a) + ' ' + op + ' ' + b + ' = ' + fmt(sh), truth: sh === c, why: sh === c ? '' : why + ' ' + fmt(a) + ' ' + op + ' ' + b + ' = ' + fmt(c) + '.' };
    }
    if (kind === 'make') {
      var N = v.N; a = D === 3 ? ri(r, 11, N - 2) : ri(r, Math.max(1, N - 9), Math.min(9, N - 1)); b = N - a + (r() < 0.5 ? 0 : (r() < 0.5 ? 1 : -1));
      if (b < 1 || b > 9 || a === b && r() < 0.6) return null;
      return { text: fmt(a) + ' + ' + b, truth: a + b === N, why: a + b === N ? '' : fmt(a) + ' + ' + b + ' = ' + fmt(a + b) + '.' };
    }
    if (kind === 'eq') {
      var M = v.N, n3 = D >= 3, p1, p2, p3;
      p1 = 10 * ri(r, 1, Math.floor(M / 30)) + (r() < 0.5 ? 0 : ri(r, 1, 9)); p2 = ri(r, 11, Math.max(12, M - p1 - (n3 ? 11 : 0)));
      var want = r() < 0.5 ? M : M + pick(r, [-10, -5, 5, 10]);
      p3 = want - p1 - p2;
      if (n3 ? p3 < 5 : false) return null;
      if (!n3) { p2 = want - p1; if (p2 < 5) return null; return { text: fmt(p1) + ' + ' + fmt(p2), truth: want === M, why: want === M ? '' : fmt(p1) + ' + ' + fmt(p2) + ' = ' + fmt(want) + '.' }; }
      return { text: fmt(p1) + ' + ' + fmt(p2) + ' + ' + fmt(p3), truth: want === M, why: want === M ? '' : 'The total is ' + fmt(want) + '.' };
    }
    if (kind === 'gt') {
      var T2 = v.N, opg = P.op === MINUS ? MINUS : '+', u = Math.pow(10, D - 2), target = T2 + pick(r, [-3, -2, -1, 1, 2, 3]) * u / 2;
      if (opg === '+') { a = Math.round(ri(r, Math.floor(target * 0.3), Math.floor(target * 0.7)) / (u / 10)) * (u / 10); b = target - a; }
      else { b = Math.round(ri(r, Math.floor(target * 0.3), Math.floor(target * 0.8)) / (u / 10)) * (u / 10); a = target + b; }
      if (a <= 0 || b <= 0 || a === b) return null;
      var val = calc(a, opg, b), ok = P.dir === 'less' ? val < T2 : val > T2;
      return { text: fmt(a) + ' ' + opg + ' ' + fmt(b), truth: ok, why: ok ? '' : fmt(a) + ' ' + opg + ' ' + fmt(b) + ' = ' + fmt(val) + ', not ' + (P.dir === 'less' ? 'less' : 'greater') + ' than ' + fmt(T2) + '.' };
    }
    if (kind === 'cmp') {
      var A0 = v.a, B0 = v.b, o = v.op, base = calc(A0, o, B0), which = r() < 0.5 ? 0 : 1, step = pick(r, [1, 1, 10, 100, Math.pow(10, D - 1)]) * (r() < 0.5 ? 1 : -1);
      var A1 = which ? A0 : A0 + step, B1 = which ? B0 + step : B0;
      if (A1 <= 0 || B1 <= 0 || o === MINUS && A1 <= B1) return null;
      var v1 = calc(A1, o, B1);
      if (v1 === base) return null;
      return { text: fmt(A1) + ' ' + o + ' ' + fmt(B1), truth: v1 > base, why: v1 > base ? '' : (o === MINUS && which ? 'Takes away more, so the answer is less.' : 'The answer is less: ' + fmt(v1) + '.') };
    }
    return null;
  }
  Regen.register('addsub_circleall', {
    label: 'Circle all (lettered cards, a fixed number right)', grades: ['K', 'G1', 'G2', 'G3', 'G4'],
    defaults: {},
    tiers: function (P) { return (CA_KIND[P.kind || 'cross10'] || CA_KIND.cross10).tiers.map(function (d) { return { D: d, simple: 1 }; }); },
    defaultTier: function (P, list) {
      var want = (CA_KIND[P.kind || 'cross10'].def || {})[P.grade];
      for (var i = 0; i < list.length; i++) if (list[i].D === want) return i;
      return Math.min(1, list.length - 1);
    },
    pick: function (r, t, P) {
      var kind = P.kind || 'cross10', R = P.right === 3 ? 3 : 2, D = t.D;
      for (var tries = 0; tries < 300; tries++) {
        var v = { kind: kind };
        if (kind === 'make') v.N = D === 1 ? ri(r, 6, 10) : D === 2 ? ri(r, 11, 17) : ri(r, 21, 40);
        if (kind === 'eq') v.N = D === 2 ? 10 * ri(r, 4, 9) : D === 3 ? 10 * ri(r, 6, 9) : 10 * ri(r, 11, 19);
        if (kind === 'gt') v.N = ri(r, 2, 8) * Math.pow(10, D - 1);
        if (kind === 'cmp') { v.op = P.op === MINUS ? MINUS : '+'; v.a = K.randD(r, D); v.b = v.op === '+' ? K.randD(r, D) : ri(r, Math.pow(10, D - 1), v.a - Math.pow(10, D - 1)); if (v.b < Math.pow(10, D - 2) || v.b >= v.a && v.op === MINUS) continue; }
        var good = [], bad = [], seen = {};
        for (var k = 0; k < 80 && (good.length < R || bad.length < 4 - R); k++) {
          var c = caCard(r, kind, D, P, v);
          if (!c || seen[c.text]) continue;
          seen[c.text] = 1;
          if (c.truth && good.length < R) good.push(c); else if (!c.truth && bad.length < 4 - R) bad.push(c);
        }
        if (good.length !== R || bad.length !== 4 - R) continue;
        if (kind !== 'make' && kind !== 'eq' && kind !== 'gt' && good.concat(bad).every(function (c) { return nd(+c.text.split(' ')[0].replace(/,/g, '')) < D; })) continue;
        v.cards = K.shuffle(r, good.concat(bad));
        return v;
      }
      throw new Error('addsub_circleall: ' + kind);
    },
    build: function (v, P) {
      var L = 'abcd', right = [], lead = CA_KIND[v.kind].lead(v, P);
      v.cards.forEach(function (c, i) { if (c.truth) right.push(L[i]); });
      var lines = v.cards.map(function (c, i) { return L[i] + ') ' + c.text; }), wrong = v.cards.filter(function (c) { return !c.truth; });
      var test = { cross10: 'Look at the ones. Does it go past a 10?', cross100: 'Look at the tens. Does it go past a hundred?', noexch: 'Check each column. Does it need no exchange?',
        tensonly: 'Work it out. Which digits change?', 'true': 'Work out each one. Is it right?', make: 'Add each one.', eq: 'Add each one. Make 10s first.', gt: 'Work out each one. Compare.', cmp: 'Compare each one with the first one.' }[v.kind];
      return {
        prompt: lead + ' Write the letters.', frame: lines.join('\n'), picture: '', ans: right, join: ', ', leak: 'joined', line: andList(right),
        steps: [{ text: test, change: v.cards.map(function (c, i) { return L[i] + ': ' + (c.truth ? 'yes' : 'no'); }).join('; '), say: 'Check every card.' },
          { text: 'Circle the ' + right.length + ' that work.', change: right.join(', '), say: 'Write the letters: ' + right.join(', ') + '.' }],
        mistake: wrong[0].why.indexOf(wrong[0].text) === 0 ? wrong[0].why : wrong[0].text + ' = ' + wrong[0].why,
        meta: { kind: v.kind, right: right.length, max: Math.max.apply(null, v.cards.map(function (c) { return Math.max.apply(null, (c.text.match(/[\d,]+/g) || ['0']).map(function (x) { return +x.replace(/,/g, ''); })); })) }
      };
    }
  });
  function andList(Lr) { var w = [Lr.join(', ')]; if (Lr.length > 1) w.push(Lr.slice(0, -1).join(', ') + ' and ' + Lr[Lr.length - 1]); return w; }

  // ------------------------------------------------------------ 40. two-step word problems (regen-80 round 3)
  // The bank (types/wp.js) holds one-step stories only; these are the lessons' two-step ones, built from the same parts:
  // P.kind chain  : S, then + or − A, then + or − B ("then ... then"; P.ops '+−', '−−' ...; P.sold: "sells A on Monday and B on Tuesday")
  //        three  : three addends ("a red, b blue and c green")
  //        cmp    : A has a; B has d more (P.op '+') or fewer (P.op '−') than A; B and the total (P.days: Monday and Tuesday)
  //        diff   : a total and one part; the other part and the difference (P.ctx 'people': "the rest are boys")
  //        need   : needs T, has a, then gets b; how many more
  // P.frame steps | labels | none (the lesson's own working lines); P.u 1|10|100: A and B are 1-digit numbers of ones, tens
  // or hundreds (G2 "526 + 3, then − 2"); P.round 10|100: every number is a multiple of it. Tiers are the size (k).
  var WP2_K = { w5: [1, 4, 5], w10: [1, 9, 10], w20: [1, 19, 20], '2d': [10, 99, 99], '3d': [100, 999, 999], '4d': [1000, 9999, 9999], '5d': [10000, 99999, 999999] };
  var WP2_ORDER = ['w5', 'w10', 'w20', '2d', '3d', '4d', '5d'];
  function wp2Tiers(P) {
    var u = P.u || 0, ks = WP2_ORDER.filter(function (k) { return !u || WP2_K[k][0] >= u * (u === 1 ? 10 : 1); });
    if (P.kind !== 'cmp1') ks = ks.filter(function (k) { return k !== 'w5'; });
    else ks = ks.slice(0, 4);
    if (P.kind === 'diff') ks = ks.filter(function (k) { return k !== 'w10'; });
    if (P.kind === 'cmp2') ks = ks.filter(function (k) { return k !== 'w10' && (!P.d || WP2_K[k][2] > 2 * P.d + 1); });
    return ks.map(function (k) { return { k: k, simple: 1 }; });
  }
  var WP2_DEF = { K: 'w10', G1: '2d', G2: '3d', G3: '3d', G4: '4d' };
  var WP2_ITEMS = ['stickers', 'marbles', 'pencils', 'cards', 'stamps', 'shells', 'beads'];
  var WP2_COLOR = ['marbles', 'pencils', 'beads', 'cards'];
  var WP2_PLACE = [['{N}\'s shop', 'pens', 'gets', 'sells', 'Sold'], ['{N}\'s library', 'books', 'gets', 'lends', 'Lent'], ['{N}\'s farm', 'eggs', 'collects', 'sells', 'Sold'], ['{N}\'s bakery', 'cakes', 'bakes', 'sells', 'Sold']];
  function wp2Num(r, t, P, small) {
    var b = WP2_K[t.k], lo = b[0], hi = b[1], rd = P.round && P.round <= lo ? P.round : 1;
    if (small && lo >= 10) lo = Math.max(1, Math.round(lo / 10));
    if (rd > 1) return ri(r, Math.max(1, Math.ceil(lo / rd)), Math.floor(hi / rd)) * rd;
    return ri(r, lo, hi);
  }
  function wp2Step(r, t, P) { return P.small ? ri(r, 1, 2) : P.u ? P.u * ri(r, 1, 9) : wp2Num(r, t, P, r() < 0.3); }
  function wp2Pick(r, t, P) {
    var kind = P.kind || 'chain', cap = WP2_K[t.k][2], lo = WP2_K[t.k][0];
    for (var tries = 0; tries < 4000; tries++) {
      var v = { kind: kind, k: t.k, ctx: Math.floor(r() * 1e9) }, given, out;
      if (kind === 'chain') {
        var ops = P.ops || (P.sold ? MINUS + MINUS : pick(r, ['++', '+' + MINUS, MINUS + '+', MINUS + MINUS]));
        v.S = wp2Num(r, t, P); v.A = wp2Step(r, t, P); v.B = wp2Step(r, t, P); v.o1 = ops[0]; v.o2 = ops[1];
        v.m = calc(v.S, v.o1, v.A); v.res = calc(v.m, v.o2, v.B);
        if (v.m < 1 || v.res < 1 || v.m > cap || v.res > cap) continue;
        if (t.k === 'w20' && Math.max(v.S, v.m, v.res) <= 10) continue;
        given = [v.S, v.A, v.B]; out = [v.m, v.res, v.A + v.B];
      } else if (kind === 'three') {
        v.a = wp2Num(r, t, P); v.b = wp2Num(r, t, P); v.c = wp2Num(r, t, P); v.m = v.a + v.b; v.res = v.m + v.c;
        if (v.res > cap || (t.k === 'w20' && v.res <= 10)) continue;
        given = [v.a, v.b, v.c]; out = [v.m, v.res];
      } else if (kind === 'cmp') {
        v.a = wp2Num(r, t, P); v.d = wp2Num(r, t, P, r() < 0.5); v.op = P.op || '+'; v.b = calc(v.a, v.op, v.d); v.res = v.a + v.b;
        if (v.b < 1 || v.b === v.d || v.res > cap || (t.k !== 'w10' && v.b < lo)) continue;
        given = [v.a, v.d]; out = [v.b, v.res];
      } else if (kind === 'cmp1') {
        // one step, K (round 3): "Khadija has 1 more than Mo", "How many more does Fatima have?", "Tiny has 2 more than Khawla"
        v.ask = P.ask || 'res'; v.op = P.op || '+'; v.a = wp2Num(r, t, P); v.d = P.small ? ri(r, 1, 2) : wp2Num(r, t, P, true);
        if (v.ask === 'res') { v.res = calc(v.a, v.op, v.d); given = [v.a, v.d]; out = [v.res]; }
        else if (v.ask === 'diff') { v.b = v.a + v.d; v.res = v.d; given = [v.a, v.b]; out = [v.d]; }
        else { v.res = v.a - v.d; given = [v.a, v.d]; out = [v.res]; }
        if (v.res < 1 || Math.max(v.a, v.b || 0, v.res) > cap || (t.k !== 'w5' && Math.max(v.a, v.b || 0, v.res) <= WP2_K[WP2_ORDER[WP2_ORDER.indexOf(t.k) - 1]][2])) continue;
        if (P.small && v.ask === 'res' && t.k === 'w5' && v.res > 5) continue;
      } else if (kind === 'cmp2') {
        // "Mo has QR 27. Khadija has QR 10 more than Mo. Joud has QR 10 less than Mo." (G1, round 3): both, from the same start
        v.a = wp2Num(r, t, P); v.d = P.d || wp2Num(r, t, P, true); v.e = P.d || wp2Num(r, t, P, true); v.b = v.a + v.d; v.c = v.a - v.e; v.res = v.c;
        if (v.c < 1 || v.b > cap) continue;
        given = P.d ? [v.a, v.d] : [v.a, v.d, v.e]; out = [v.b, v.c];
      } else if (kind === 'think') {
        // "I add 4,550 to my number. I get 7,460." "1 less than my number is 6." (round 3): find the start with the inverse
        v.form = P.form || 'add'; v.x = wp2Num(r, t, P); v.A = P.small ? ri(r, 1, 2) : wp2Num(r, t, P, r() < 0.5);
        var up = v.form === 'add' || v.form === 'more' || v.form === 'adds';
        v.B = up ? v.x + v.A : v.x - v.A; v.res = v.x;
        if (v.B < 1 || v.B > cap) continue;
        given = [v.A, v.B]; out = [v.x];
      } else if (kind === 'diff') {
        v.T = wp2Num(r, t, P); v.p = wp2Num(r, t, P, r() < 0.5); v.o = v.T - v.p; v.res = Math.abs(v.o - v.p);
        if (v.o < 1 || v.res < 1 || v.p * 5 < v.T && r() < 0.5) continue;
        given = [v.T, v.p]; out = [v.o, v.res];
      } else {
        v.a = wp2Num(r, t, P); v.b = wp2Num(r, t, P); v.m = v.a + v.b; v.T = wp2Num(r, t, P); v.res = v.T - v.m;
        if (v.res < 1 || v.T > cap) continue;
        given = [v.a, v.b, v.T]; out = [v.m, v.res];
      }
      if (given.some(function (x, i) { return x < 2 && !(P.small && (kind === 'chain' || kind === 'cmp1') && i > 0) && !(kind === 'cmp1' && t.k === 'w5'); })) continue;
      var all = P.small && kind === 'chain' ? [v.S, v.m, v.res] : given.concat(out);
      if (new Set(all).size !== all.length || (P.small && kind === 'chain' && [v.m, v.res].some(function (x) { return x === v.A || x === v.B; }))) continue;
      if (t.k === 'w20' && Math.max.apply(null, all) <= 10) continue;
      if (t.k === '2d' && Math.max.apply(null, all) <= 20) continue;
      if (P.round && P.round <= lo && all.some(function (x) { return x % P.round; })) continue;
      return v;
    }
    throw new Error('addsub_wp2 ' + kind + ' ' + t.k);
  }
  function wp2Build(v, P) {
    var r = mulberry(v.ctx || 1), N = K.storyName(r), N2 = N, F2 = P.frame || 'steps', f = fmt, story = '', q = '', frame, ans, steps, mistake;
    while (N2 === N) N2 = K.storyName(r);
    var it = pick(r, WP2_ITEMS), money = !!P.money, place = P.place ? pick(r, WP2_PLACE) : null;
    if (place) it = place[1];
    var unit = money ? 'QR []' : '[] ' + it;
    function q2(o) { return money ? 'QR ' + f(o) : f(o) + ' ' + it; }
    if (v.kind === 'chain' && P.ctx === 'cmp') {
      // "Sara has 35. Noor has 16 less than Sara. Huda has 28 more than Noor." (G1, round 3)
      var N3 = N2; while (N3 === N || N3 === N2) N3 = K.storyName(r);
      var mw = function (o) { return o === '+' ? ' more than ' : ' less than '; };
      story = N + ' has ' + f(v.S) + '. ' + N2 + ' has ' + f(v.A) + mw(v.o1) + N + '. ' + N3 + ' has ' + f(v.B) + mw(v.o2) + N2 + '.';
      q = 'Find ' + N3 + '\'s number.';
      frame = N2 + ': ' + f(v.S) + ' ' + v.o1 + ' ' + f(v.A) + ' = []\n' + N3 + ': [] ' + v.o2 + ' ' + f(v.B) + ' = []'; ans = [v.m, v.m, v.res];
      steps = [{ text: 'Find ' + N2 + '\'s number first.', change: f(v.S) + ' ' + v.o1 + ' ' + f(v.A) + ' = ' + f(v.m), say: (v.o1 === '+' ? 'More' : 'Less') + ' than ' + N + '.' },
        { text: 'Then find ' + N3 + '\'s number.', change: f(v.m) + ' ' + v.o2 + ' ' + f(v.B) + ' = ' + f(v.res), say: N3 + '\'s number is ' + f(v.res) + '.' }];
      mistake = f(calc(v.S, v.o2, v.B)) + ' = started from ' + N + '\'s number, not ' + N2 + '\'s.';
    } else if (v.kind === 'chain') {
      var who = place ? place[0].replace('{N}', N) : N, he = place ? 'It' : N;
      var verb = function (op, x) {
        if (money) return he + (op === '+' ? ' gets QR ' + f(x) + '.' : ' spends QR ' + f(x) + '.');
        if (place) return he + ' ' + (op === '+' ? place[2] + ' ' + f(x) + ' more ' + it : place[3] + ' ' + f(x) + ' ' + it) + '.';
        return he + (op === '+' ? ' gets ' + f(x) + ' more ' + it : ' gives away ' + f(x) + ' ' + it) + '.';
      };
      story = who + ' has ' + (money ? 'QR ' + f(v.S) : f(v.S) + ' ' + it) + '. ';
      if (P.sold) story += he + ' ' + (place ? place[3] : 'uses') + ' ' + f(v.A) + ' ' + it + ' on Monday and ' + f(v.B) + ' ' + it + ' on Tuesday.';
      else story += verb(v.o1, v.A) + ' Then ' + verb(v.o2, v.B).replace(/^It/, 'it');
      q = money ? 'How much money does ' + (place ? 'it' : N) + ' have now?' : v.o1 === MINUS && v.o2 === MINUS ? 'How many ' + it + ' are left?' : 'How many ' + it + ' ' + (place ? 'does it' : 'does ' + N) + ' have now?';
      if (P.sold && F2 !== 'none') { frame = (place ? place[4] : 'Used') + ' = []\nLeft = []'; ans = [v.A + v.B, v.res]; }
      else if (F2 === 'none') { frame = unit; ans = [v.res]; }
      else { frame = f(v.S) + ' ' + v.o1 + ' ' + f(v.A) + ' = []\n[] ' + v.o2 + ' ' + f(v.B) + ' = []'; ans = [v.m, v.m, v.res]; }
      steps = P.sold ? [{ text: 'Add the two days.', change: f(v.A) + ' + ' + f(v.B) + ' = ' + f(v.A + v.B), say: 'Find how many go in all.' },
        { text: 'Subtract from the start.', change: f(v.S) + ' ' + MINUS + ' ' + f(v.A + v.B) + ' = ' + f(v.res), say: q2(v.res) + ' are left.' }]
        : [{ text: 'Do the first change.', change: f(v.S) + ' ' + v.o1 + ' ' + f(v.A) + ' = ' + f(v.m), say: 'First ' + (v.o1 === '+' ? 'add' : 'subtract') + '.' },
          { text: 'Then do the next change.', change: f(v.m) + ' ' + v.o2 + ' ' + f(v.B) + ' = ' + f(v.res), say: 'Then ' + (v.o2 === '+' ? 'add' : 'subtract') + '.' },
          { text: 'Write the answer.', change: q2(v.res), say: 'The answer is ' + f(v.res) + '.' }];
      mistake = (P.sold ? f(v.S - v.A) : f(v.m)) + ' = stopped after the first step.';
    } else if (v.kind === 'three') {
      if (WP2_K[v.k][0] >= 1000) { it = 'fans'; story = N + '\'s team plays 3 matches. ' + f(v.a) + ' fans come to match 1. ' + f(v.b) + ' fans come to match 2. ' + f(v.c) + ' fans come to match 3.'; q = 'How many fans come in total?'; }
      else if (WP2_K[v.k][0] >= 100 || place) { it = 'eggs'; story = N + '\'s farm collects ' + f(v.a) + ' eggs on Monday, ' + f(v.b) + ' eggs on Tuesday and ' + f(v.c) + ' eggs on Wednesday.'; q = 'How many eggs does it collect in all?'; }
      else { it = pick(r, WP2_COLOR); story = N + ' has ' + v.a + ' red, ' + v.b + ' blue and ' + v.c + ' green ' + it + '.'; q = 'How many ' + it + ' does ' + N + ' have in all?'; }
      if (F2 === 'none') { frame = '[] ' + it; ans = [v.res]; } else { frame = f(v.a) + ' + ' + f(v.b) + ' = []\n[] + ' + f(v.c) + ' = []'; ans = [v.m, v.m, v.res]; }
      steps = [{ text: 'Add the first two numbers.', change: f(v.a) + ' + ' + f(v.b) + ' = ' + f(v.m), say: 'Start with two of them.' },
        { text: 'Add the third number.', change: f(v.m) + ' + ' + f(v.c) + ' = ' + f(v.res), say: 'Then add the last one.' },
        { text: 'Write the total.', change: f(v.res) + ' ' + it, say: 'The total is ' + f(v.res) + '.' }];
      mistake = f(v.m) + ' = left out the third number.';
    } else if (v.kind === 'cmp') {
      var more = v.op === '+', B = P.days ? 'Tuesday' : N2;
      if (P.days) {
        it = WP2_K[v.k][0] >= 1000 ? 'points' : pick(r, ['pages', 'laps']); var vb = it === 'pages' ? 'reads' : it === 'laps' ? 'runs' : 'scores';
        story = N + ' ' + vb + ' ' + f(v.a) + ' ' + it + ' on Monday. On Tuesday ' + N + ' ' + vb + ' ' + f(v.d) + ' ' + it + (more ? ' more.' : ' fewer.');
        q = 'Find the ' + it + ' ' + N + ' ' + vb + ' altogether.';
      } else {
        story = N + ' has ' + (money ? 'QR ' + f(v.a) : f(v.a) + ' ' + it) + '. ' + N2 + ' has ' + (money ? 'QR ' + f(v.d) + (more ? ' more' : ' less') : f(v.d) + (more ? ' more ' : ' fewer ') + it) + ' than ' + N + '.';
        q = F2 === 'none' ? (money ? 'How much money do they have altogether?' : 'How many ' + it + ' do they have altogether?')
          : (money ? 'How much money does ' + N2 + ' have? How much do they have altogether?' : 'How many ' + it + ' does ' + N2 + ' have? How many ' + it + ' do they have altogether?');
      }
      if (F2 === 'none') { frame = P.days ? '[] ' + it : unit; ans = [v.res]; }
      else if (F2 === 'labels') { frame = B + ' = []\nAltogether = []'; ans = [v.b, v.res]; }
      else { frame = B + ': ' + f(v.a) + ' ' + sym(v.op) + ' ' + f(v.d) + ' = []\nAltogether: ' + f(v.a) + ' + [] = []'; ans = [v.b, v.b, v.res]; }
      steps = [{ text: 'Find ' + B + (P.days ? '\'s number.' : '\'s amount.'), change: f(v.a) + ' ' + sym(v.op) + ' ' + f(v.d) + ' = ' + f(v.b), say: (more ? 'More' : money ? 'Less' : 'Fewer') + ' means ' + (more ? 'add.' : 'subtract.') },
        { text: 'Add both amounts.', change: f(v.a) + ' + ' + f(v.b) + ' = ' + f(v.res), say: 'Altogether means add them.' }];
      mistake = f(v.a + v.d) === f(v.res) ? f(v.b) + ' = found one amount only.' : f(v.a + v.d) + ' = added the two numbers in the story.';
    } else if (v.kind === 'cmp1') {
      var mo = v.op === '+';
      if (v.ask === 'res') {
        story = N + ' has ' + v.a + ' ' + it + '. ' + N2 + ' has ' + v.d + (mo ? ' more ' : ' fewer ') + it + ' than ' + N + '.'; // always "than": "has 2 more shells" can mean 2 more of their own
        q = 'Find how many ' + it + ' ' + N2 + ' has.';
        frame = F2 === 'none' ? '[] ' + it : v.a + ' ' + sym(v.op) + ' ' + v.d + ' = []';
        steps = [{ text: mo ? 'More means add.' : 'Fewer means take away.', change: v.a + ' ' + sym(v.op) + ' ' + v.d + ' = ' + v.res, say: (mo ? 'Count on ' : 'Count back ') + v.d + ' from ' + v.a + '.' },
          { text: 'Write the answer.', change: v.res + ' ' + it, say: N2 + ' has ' + v.res + '.' }];
        mistake = calc(v.a, mo ? MINUS : '+', v.d) + ' = ' + (mo ? 'took away instead of adding.' : 'added instead of taking away.');
      } else if (v.ask === 'diff') {
        story = N + ' has ' + v.a + ' ' + it + '. ' + N2 + ' has ' + v.b + ' ' + it + '.';
        q = P.find ? 'Find the difference.' : mo ? 'How many more does ' + N2 + ' have?' : 'How many fewer does ' + N + ' have?';
        var hasL = mo ? N2 + ' has [] more than ' + N + '.' : N + ' has [] fewer than ' + N2 + '.', difL = 'The difference between ' + v.b + ' and ' + v.a + ' is [].';
        frame = F2 === 'both' ? hasL + '\n' + difL : F2 === 'diff' ? difL : F2 === 'short' ? (mo ? N2 + ' has [] more.' : N + ' has [] fewer.') : F2 === 'none' ? '[] ' + (mo ? 'more' : 'fewer') : hasL;
        ans = F2 === 'both' ? [v.d, v.d] : [v.d];
        steps = [{ text: 'Line them up. Find the extra ones.', change: v.b + ' ' + MINUS + ' ' + v.a + ' = ' + v.d, say: 'Count on from ' + v.a + ' to ' + v.b + '.' },
          { text: 'Write the difference.', change: String(v.d), say: 'The difference is ' + v.d + '.' }];
        mistake = v.b + ' = wrote the bigger number, not the difference.';
      } else {
        story = N + ' has ' + v.a + ' ' + it + '. ' + N + ' has ' + v.d + ' more ' + it + ' than ' + N2 + '.';
        q = 'How many ' + it + ' does ' + N2 + ' have?';
        frame = N2 + ' has [] ' + it + '.';
        steps = [{ text: N + ' has more, so ' + N2 + ' has fewer.', change: v.a + ' ' + MINUS + ' ' + v.d + ' = ' + v.res, say: 'Take away ' + v.d + '.' },
          { text: 'Write the answer.', change: v.res + ' ' + it, say: N2 + ' has ' + v.res + '.' }];
        mistake = (v.a + v.d) + ' = added because the story says more.';
      }
      if (!ans) ans = [v.res];
    } else if (v.kind === 'cmp2') {
      var N3b = N2; while (N3b === N || N3b === N2) N3b = K.storyName(r);
      var amt = function (x) { return money ? 'QR ' + f(x) : f(x) + ' ' + it; };
      story = N + ' has ' + amt(v.a) + '. ' + N2 + ' has ' + (money ? 'QR ' + f(v.d) + ' more' : f(v.d) + ' more ' + it) + ' than ' + N + '. ' + N3b + ' has ' + (money ? 'QR ' + f(v.e) + ' less' : f(v.e) + ' fewer ' + it) + ' than ' + N + '.';
      q = 'Write how ' + (money ? 'much ' : 'many ') + N2 + ' and ' + N3b + ' have.';
      frame = money ? N2 + ' has QR []\n' + N3b + ' has QR []' : N2 + ' has [] ' + it + '\n' + N3b + ' has [] ' + it; ans = [v.b, v.c];
      steps = [{ text: 'More: add to ' + N + '\'s amount.', change: f(v.a) + ' + ' + f(v.d) + ' = ' + f(v.b), say: N2 + ' has more.' },
        { text: (money ? 'Less' : 'Fewer') + ': take away from ' + N + '\'s amount.', change: f(v.a) + ' ' + MINUS + ' ' + f(v.e) + ' = ' + f(v.c), say: N3b + ' has ' + (money ? 'less.' : 'fewer.') }];
      mistake = f(v.b - v.e) + ' = started from ' + N2 + ', not ' + N + '.';
    } else if (v.kind === 'think') {
      var upw = v.form === 'add' || v.form === 'more' || v.form === 'adds', A = f(v.A), B = f(v.B);
      if (v.form === 'add' || v.form === 'sub') story = N + ' says, “I ' + (upw ? 'add ' + A + ' to' : 'subtract ' + A + ' from') + ' my number. I get ' + B + '.”';
      else if (v.form === 'more' || v.form === 'less') story = N + ' says, “' + A + (upw ? ' more' : ' less') + ' than my number is ' + B + '.”';
      else story = N + (upw ? ' adds ' + A + ' to' : ' subtracts ' + A + ' from') + ' a number. ' + N + ' gets ' + B + '.';
      q = /s$/.test(v.form) && v.form !== 'less' ? 'Find the number ' + N + ' started with.' : 'What is ' + N + '\'s number?';
      frame = F2 === 'eq' ? '[] ' + (upw ? '+' : MINUS) + ' ' + A + ' = ' + B : F2 === 'labels' ? 'Start: []' : '[]';
      ans = [v.x];
      steps = [{ text: 'Work backward. Do the inverse.', change: B + ' ' + (upw ? MINUS : '+') + ' ' + A + ' = ' + f(v.x), say: upw ? 'Adding is undone by taking away.' : 'Taking away is undone by adding.' },
        { text: 'Check it forward.', change: f(v.x) + ' ' + (upw ? '+' : MINUS) + ' ' + A + ' = ' + B, say: 'The number is ' + f(v.x) + '.' }];
      mistake = upw || v.B - v.A > 0 ? f(upw ? v.B + v.A : v.B - v.A) + ' = did the same step again, not the inverse.' : B + ' = wrote the number ' + N + ' gets, not the start.';
    } else if (v.kind === 'diff') {
      var big = v.o > v.p;
      if (P.ctx === 'people') {
        var pr = pick(r, [['students', 'girls', 'boys', 'school'], ['people', 'adults', 'children', 'school concert'], ['children', 'boys', 'girls', 'school sports day']]);
        story = 'There are ' + f(v.T) + ' ' + pr[0] + ' at ' + N + '\'s ' + pr[3] + '. ' + f(v.p) + ' are ' + pr[1] + '. The rest are ' + pr[2] + '.';
        q = 'How many more ' + (big ? pr[2] + ' than ' + pr[1] : pr[1] + ' than ' + pr[2]) + ' are there?';
        frame = pr[2].charAt(0).toUpperCase() + pr[2].slice(1) + ' = []\nMore ' + (big ? pr[2] : pr[1]) + ' = []';
      } else {
        story = ''; q = 'Two numbers have a total of ' + f(v.T) + '. One number is ' + f(v.p) + '. Find the difference between the numbers.'; frame = 'Other number = []\nDifference = []';
      }
      ans = [v.o, v.res];
      steps = [{ text: 'Find the other part.', change: f(v.T) + ' ' + MINUS + ' ' + f(v.p) + ' = ' + f(v.o), say: 'Whole take away the part.' },
        { text: 'Find the difference.', change: f(Math.max(v.o, v.p)) + ' ' + MINUS + ' ' + f(Math.min(v.o, v.p)) + ' = ' + f(v.res), say: 'Greater minus smaller.' }];
      mistake = f(v.o) + ' = found the other part, not the difference.';
    } else {
      story = N + ' needs ' + v.T + ' ' + it + '. ' + N + ' has ' + v.a + ', then gets ' + v.b + '.';
      q = 'How many more ' + it + ' does ' + N + ' need?';
      frame = F2 === 'none' ? '[] more' : v.a + ' + ' + v.b + ' = []\n[] + [] = ' + v.T; ans = F2 === 'none' ? [v.res] : [v.m, v.m, v.res];
      steps = [{ text: 'Find how many now.', change: v.a + ' + ' + v.b + ' = ' + v.m, say: N + ' has ' + v.m + ' now.' },
        { text: 'Count on to ' + v.T + '.', change: v.m + ' + ' + v.res + ' = ' + v.T, say: v.res + ' more.' }];
      mistake = v.m + ' = said how many ' + N + ' has, not how many more.';
    }
    story = story.replace(/(^|[^\d,])1 (more )?([a-z]+)s\b/g, '$11 $2$3');
    return {
      prompt: q, story: story, frame: frame, picture: '', ans: ans.map(function (x) { return fmt(x); }), steps: steps, mistake: mistake,
      meta: { kind: v.kind, max: Math.max.apply(null, (story.match(/[\d,]+/g) || ['0']).map(function (x) { return +x.replace(/,/g, '') || 0; })) }
    };
  }
  Regen.register('addsub_wp2', {
    label: 'Two-step word problems (then, three numbers, more than and altogether, total and difference)', grades: ['K', 'G1', 'G2', 'G3', 'G4'],
    defaults: {},
    tiers: wp2Tiers,
    defaultTier: function (P, list) {
      var want = WP2_DEF[P.grade];
      for (var i = 0; i < list.length; i++) if (list[i].k === want) return i;
      return Math.min(1, list.length - 1);
    },
    pick: wp2Pick,
    build: wp2Build,
    demo: [
      { label: 'G2, then and then', params: { grade: 'G2', kind: 'chain', ops: '+' + MINUS, u: 1, place: 1, tier: 1 }, values: { kind: 'chain', k: '3d', S: 526, A: 3, B: 2, o1: '+', o2: MINUS, m: 529, res: 527, ctx: 7 }, src: 'Grade 2 · Add and subtract 1s · You Do: "A school has 526 books. It gets 3 more books. Then 2 books are lost." (numbers exact)' },
      { label: 'G4, more and altogether', params: { grade: 'G4', kind: 'cmp', op: '+', frame: 'labels', days: 1, tier: 2 }, values: { kind: 'cmp', k: '2d', a: 45, d: 8, op: '+', b: 53, res: 98, ctx: 3 }, src: 'Grade 4 · Multi-step problems · Exit: "Huda runs 45 laps on Monday. On Tuesday Huda runs 8 laps more." (exact numbers)' },
      { label: 'G4, total and difference', params: { grade: 'G4', kind: 'diff', frame: 'labels', round: 100, tier: 3 }, values: { kind: 'diff', k: '4d', T: 2900, p: 800, o: 2100, res: 1300 }, src: 'Grade 4 · Multi-step problems · We Do: "Two numbers have a total of 2,900. One number is 800. Find the difference." (exact)' }]
  });

  // ------------------------------------------------------------ 41. exchanges: which one, how many, is the claim right (regen-80 round 3)
  // P.form which (P.cond ones | tens | two | none; P.n 3 or 4 cards; P.letters) | count ("How many exchanges are in 294 + 528?")
  //        | claim (P.claim one | onesonly | notens; "Ahmed says 567 + 345 has only one exchange.") | need ("Does 346 − 125 need an exchange?")
  // Tiers are the digits (D). Columns are read right to left; a carry or a borrow counts as an exchange in that column.
  function exCols(a, b, op) {
    var out = [], carry = 0, D = Math.max(nd(a), nd(b));
    for (var k = 0; k < D; k++) {
      var x = K.digitAt(a, k), y = K.digitAt(b, k);
      carry = op === '+' ? (x + y + carry >= 10 ? 1 : 0) : (x - carry < y ? 1 : 0);
      out.push(!!carry);
    }
    return out;
  }
  function xoneTest(cond, cols) {
    var n = cols.filter(Boolean).length;
    return cond === 'ones' ? cols[0] && n === 1 : cond === 'tens' ? cols[1] && n === 1 : cond === 'two' ? n === 2 : n === 0;
  }
  var XONE_COND = { ones: 'needs an exchange in the ones', tens: 'needs an exchange in the tens', two: 'has 2 exchanges', none: 'needs no exchange' };
  var XONE_CLAIM = { one: 'has only one exchange', onesonly: 'only has an exchange in the ones', notens: 'has no exchange in the tens' };
  function xoneClaim(claim, cols) { var n = cols.filter(Boolean).length; return claim === 'one' ? n === 1 : claim === 'onesonly' ? cols[0] && n === 1 : !cols[1]; }
  function xonePair(r, D, op, want) {
    for (var t = 0; t < 400; t++) {
      var a = K.randD(r, D), b = op === '+' ? K.randD(r, D) : ri(r, Math.pow(10, D - 1), a - 1);
      if (op === '+' && nd(a + b) > D) continue;
      if (op === MINUS && (a - b < 10 || b < Math.pow(10, D - 1))) continue;
      if (!want || want(exCols(a, b, op))) return { a: a, b: b };
    }
    return null;
  }
  Regen.register('addsub_xone', {
    label: 'Exchanges: which one, how many, is it right?', grades: ['G2', 'G3', 'G4'],
    defaults: { G2: 1, G3: 1, G4: 2 },
    tiers: function (P) { return [2, 3, 4].filter(function (D) { return !((P.form || 'which') === 'which' && (P.cond || 'tens') !== 'ones' && (P.cond || 'tens') !== 'none' && D < 3) && !(P.form === 'claim' && P.claim !== 'one' && D < 3); }).map(function (D) { return { D: D, simple: 1 }; }); },
    pick: function (r, t, P) {
      var op = P.op === MINUS ? MINUS : '+', form = P.form || 'which';
      for (var tries = 0; tries < 300; tries++) {
        if (form === 'which') {
          var cond = P.cond || 'tens', n = P.n || 3, right = xonePair(r, t.D, op, function (c) { return xoneTest(cond, c); }), cards = [right];
          if (!right) continue;
          for (var k = 0; k < 40 && cards.length < n; k++) {
            var w = xonePair(r, t.D, op, function (c) { return !xoneTest(cond, c) && !(cond === 'ones' && c[0] || cond === 'tens' && c[1]); }); // no other card has that exchange at all
            if (w && !cards.some(function (x) { return x.a === w.a && x.b === w.b; })) cards.push(w);
          }
          if (cards.length < n) continue;
          return { form: form, op: op, cond: cond, cards: cards, ord: Math.floor(r() * 1e9) };
        }
        var truth = r() < 0.5, p = xonePair(r, t.D, op, form === 'count' ? function (c) { return t.D === 2 || c.filter(Boolean).length === ri(r, 0, 2); } : form === 'claim' ? function (c) { return xoneClaim(P.claim || 'one', c) === truth && c.some(Boolean); } : function (c) { return c.some(Boolean) === truth; });
        if (p) return { form: form, op: op, a: p.a, b: p.b, claim: P.claim || 'one' };
      }
      throw new Error('addsub_xone');
    },
    build: function (v, P) {
      var S = v.op === '+' ? 'sum' : 'subtraction', ex = function (a, b) { return fmt(a) + ' ' + v.op + ' ' + fmt(b); };
      var colName = ['ones', 'tens', 'hundreds', 'thousands'], items, right, why, prompt, story = '', steps, mistake, size;
      if (v.form === 'which') {
        var rr = mulberry(v.ord || 1), ord = K.shuffle(rr, v.cards.map(function (c, i) { return i; }));
        items = ord.map(function (i, j) { var c = v.cards[i]; return (P.letters ? 'abcd'[j] + ') ' : '') + ex(c.a, c.b); });
        right = ord.indexOf(0);
        why = ord.map(function (i) { if (i === 0) return ''; var c = exCols(v.cards[i].a, v.cards[i].b, v.op), n = c.filter(Boolean).length; return n === 0 ? 'no exchange.' : n + (n === 1 ? ' exchange, in the ' + colName[c.indexOf(true)] + '.' : ' exchanges.'); });
        prompt = 'Which ' + S + ' ' + (v.cond === 'two' && v.op === MINUS ? 'needs 2 exchanges' : XONE_COND[v.cond]) + '? Circle ' + (P.it ? 'it.' : 'one.');
        var rc = exCols(v.cards[0].a, v.cards[0].b, v.op);
        steps = [{ text: 'Check each column, ones first.', change: 'look for ' + (v.op === '+' ? '10 or more' : 'a top digit that is too small'), say: v.op === '+' ? 'Add the digits in each column.' : 'Is the top digit big enough?' },
          { text: 'Find the one that fits.', change: items[right] + ': ' + (rc.filter(Boolean).length ? rc.map(function (x, k) { return x ? colName[k] : ''; }).filter(Boolean).join(' and ') : 'no exchange'), say: 'Circle ' + items[right] + '.' }];
        mistake = items[(right + 1) % items.length] + ' = has ' + why[(right + 1) % items.length];
        size = Math.max.apply(null, v.cards.map(function (c) { return c.a; }));
      } else {
        var cols = exCols(v.a, v.b, v.op), n = cols.filter(Boolean).length, where = cols.map(function (x, k) { return x ? colName[k] : ''; }).filter(Boolean).join(' and ') || 'none';
        size = v.a;
        if (v.form === 'count') {
          items = ['0', '1', '2']; right = n; prompt = 'How many exchanges are in ' + ex(v.a, v.b) + '? Circle one.';
          why = items.map(function (x, i) { return i === n ? '' : 'Count the columns that need an exchange: ' + where + '.'; });
        } else if (v.form === 'claim') {
          var truth = xoneClaim(v.claim, cols), who = K.storyName(mulberry(v.a * 7 + v.b));
          items = ['True', 'False']; right = truth ? 0 : 1;
          if (P.who === 'none') prompt = 'True or false? ' + ex(v.a, v.b) + ' ' + XONE_CLAIM[v.claim] + '.';
          else { story = who + ' says ' + ex(v.a, v.b) + ' ' + XONE_CLAIM[v.claim] + '.'; prompt = 'True or false? Circle one.'; }
          why = truth ? ['', 'Check again: exchanges in the ' + where + '.'] : ['Check again: exchanges in the ' + where + '.', ''];
        } else {
          items = P.lower ? ['yes', 'no'] : ['Yes', 'No']; right = n ? 0 : 1;
          prompt = 'Does ' + ex(v.a, v.b) + ' need an exchange? Circle ' + (P.lower ? 'yes or no.' : 'Yes or No.');
          why = n ? ['', 'Look again at the ' + colName[cols.indexOf(true)] + '.'] : ['Every column works without an exchange.', ''];
        }
        steps = [{ text: 'Work column by column, ones first.', change: ex(v.a, v.b) + ' = ' + fmt(calc(v.a, v.op, v.b)), say: 'Watch for exchanges.' },
          { text: 'Count the exchanges.', change: n + (n === 1 ? ' exchange: ' : ' exchanges: ') + where + ', so ' + items[right], say: 'Circle ' + items[right] + '.' }];
        mistake = items[right === 0 ? 1 : 0] + ' = ' + (why[right === 0 ? 1 : 0] || 'did not check each column.');
      }
      return { prompt: prompt, story: story, frame: '', picture: '', ans: [items[right]], choices: { style: 'circle', items: items, right: right, why: why }, steps: steps, mistake: mistake, meta: { form: v.form, max: size } };
    },
    demo: [
      { label: 'G3, exchange in the tens', params: { grade: 'G3', form: 'which', cond: 'tens', tier: 0 }, values: { form: 'which', op: '+', cond: 'tens', cards: [{ a: 365, b: 273 }, { a: 315, b: 421 }, { a: 204, b: 152 }], ord: 2 }, src: 'Grade 3 · Add two numbers, one exchange · You Do: "Which sum needs an exchange in the tens? Circle one. 315 + 421 / 365 + 273 / 204 + 152" (exact)' },
      { label: 'G3, how many exchanges', params: { grade: 'G3', form: 'count', tier: 1 }, values: { form: 'count', op: '+', a: 294, b: 528 }, src: 'Grade 3 · Add, more than one exchange · Exit: "How many exchanges are in 294 + 528? Circle one. 0 1 2" (exact)' }]
  });

  // ------------------------------------------------------------ the key's words: "1 ten", never "1 tens"
  var NOT_NOUN = { was: 1, has: 1, is: 1, less: 1, plus: 1, minus: 1, makes: 1, gives: 1, equals: 1, comes: 1, goes: 1, needs: 1, adds: 1 };
  function one(s) {
    return typeof s === 'string' ? s.replace(/(^|[^\d.,/]|[^\d][.,] ?)1 ([a-z]{2,}s)\b/g, function (m, p, w) { return NOT_NOUN[w] ? m : p + '1 ' + w.replace(/(sh|ch|x)es$/, '$1').replace(/([^aeiou])ies$/, '$1y').replace(/([^s])s$/, '$1'); }) : s;
  }
  Object.keys(Regen.TYPES).filter(function (t) { return /^addsub_/.test(t); }).forEach(function (t) {
    var def = Regen.TYPES[t], b0 = def.build;
    if (def.oneWord) return;
    def.oneWord = true;
    def.build = function () {
      var out = b0.apply(this, arguments);
      (out.steps || []).forEach(function (s) { ['text', 'change', 'say'].forEach(function (k) { s[k] = one(s[k]); }); });
      out.mistake = one(out.mistake);
      return out;
    };
  });

  if (typeof module !== 'undefined' && module.exports) module.exports = { strand: 'addsub' };
})(typeof window !== 'undefined' ? window : this);
