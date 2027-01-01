/* Show answer on the mixed review days: works out the marks by itself, from the slide and its answer.
     an empty answer box in the picture gets its digit, number or sign; the right choice gets its ring; "Shade ..." with the answer
     n/d shades the first n parts of the last bar.
     Also (27 Dec): every "?" of the picture gets its number; a row of a picture graph gets its circles; pairs get their rings; the columns
     of a written sum, a long division and a times table get their digits; HAND (below) holds the few drawings that need a hand:
     jumps, bars, shapes to finish, points on a graph. A HAND entry names its answer, so a changed problem stops with an error.
   It writes the entries of the review slides in drawn.json and picks.json, and puts the same marks in the last Steps picture
   (steps-write "keep", {"k": "own", "marks": []}). Then run build_show_pics.js again.
     node lessons/_kit/show_pics/build_show_pics.js --list /tmp/list.json && node lessons/_kit/show_pics/review_marks.js /tmp/list.json
   It stops with an error when a slide has empty boxes that do not match its answer. */
'use strict';
const { chromium } = require(['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } }));
const fs = require('fs'), path = require('path'), LES = path.join(__dirname, '../..');
const list = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')).filter(o => /-mixed-review-\d+$/.test(o.s));
const read = f => JSON.parse(fs.readFileSync(f, 'utf8'));

/* the empty answer boxes of the pictures of slide i, in reading order (a stacked fraction: top, then bottom), and the parts of the last bar */
function boxesOf(i) {
  const sec = document.querySelectorAll('section[data-sec]')[i]; sec.hidden = false; sec.style.cssText = 'display:block;position:static;width:1280px;height:720px';
  const v = [...sec.querySelectorAll('svg')].filter(e => !e.parentElement.closest('svg') && !e.closest('.answer, .kd, button, .bar, .badge'))[0]; if (!v) return { boxes: [], parts: [], letters: {} };
  const inv = v.getScreenCTM().inverse(), at = e => { const b = e.getBBox(), m = inv.multiply(e.getScreenCTM()), p = (x, y) => new DOMPoint(x, y).matrixTransform(m), a = p(b.x, b.y), c = p(b.x + b.width, b.y + b.height); return { x: a.x, y: a.y, w: c.x - a.x, h: c.y - a.y }; };
  const white = e => /^(white|#fff|#ffffff)$/i.test(e.getAttribute('fill') || ''), inkd = e => { const s = e.getAttribute('stroke'); return s && !/^(none|white|#fff|#ffffff)$/i.test(s); }, texts = [...v.querySelectorAll('text')].map(e => Object.assign(at(e), { s: e.textContent.trim() }));
  const free = b => !texts.some(t => t.x + t.w / 2 > b.x && t.x + t.w / 2 < b.x + b.w && t.y + t.h / 2 > b.y && t.y + t.h / 2 < b.y + b.h), R = [...v.querySelectorAll('rect')];
  const boxes = R.filter(e => { const r = +(e.getAttribute('rx') || 0); return white(e) && inkd(e) && r > 0 && r < 7 && !e.dataset.cell; }).map(at).concat([...v.querySelectorAll('circle')].filter(e => white(e) && inkd(e) && +e.getAttribute('r') > 14).map(e => Object.assign(at(e), { round: 1 }))).filter(free);
  boxes.sort((a, b) => Math.abs(a.x + a.w / 2 - b.x - b.w / 2) < 6 ? a.y - b.y : a.x - b.x);
  // a number printed right under (or over) an empty box: that box is the top (or the bottom) of a fraction we already know a part of
  boxes.forEach(q => { const near = texts.filter(t => /^\d+$/.test(t.s) && Math.abs(t.x + t.w / 2 - q.x - q.w / 2) < 8), d = near.find(t => t.y + t.h / 2 > q.y + q.h && t.y - q.y - q.h < q.h), n = near.find(t => t.y + t.h / 2 < q.y && q.y - t.y - t.h < q.h);
    if (!q.round) { if (d) q.den = d.s; else if (n) q.num = n.s; } });
  const letters = {}; texts.filter(t => /^[A-F]$/.test(t.s)).forEach(t => { letters[t.s] = R.map(at).filter(r => r.w < 90 && t.x > r.x && t.x + t.w < r.x + r.w && t.y + t.h / 2 > r.y && t.y + t.h / 2 < r.y + r.h)[0] || { x: t.x - 6, y: t.y, w: t.w + 12, h: t.h }; });
  const plain = R.filter(e => white(e) && inkd(e) && !+(e.getAttribute('rx') || 0)).map(at), low = Math.max(0, ...plain.map(b => b.y));
  // the empty circles of a part-whole model (#fefefe): the parts are written in them
  const whole = [...v.querySelectorAll('circle')].filter(e => e.getAttribute('fill') === '#fefefe' && +e.getAttribute('r') >= 30).map(at).filter(free).sort((a, b) => a.x - b.x);
  // everything the drawing rules need: the texts, the circles, and for each "?" the color it stands on
  const tx = [...v.querySelectorAll('text')].map(e => Object.assign(at(e), { s: e.textContent.trim(), f: parseFloat(e.getAttribute('font-size')) || 24 })), circles = [...v.querySelectorAll('circle')].map(e => Object.assign(at(e), { f: e.getAttribute('fill') }));
  const all = [...v.querySelectorAll('rect,path,polygon,circle,ellipse,text')], ask = [...v.querySelectorAll('text')].filter(e => /(^|\s)\?(\s|$)/.test(e.textContent)).map(e => { const b = at(e), x = b.x + b.w / 2, y = b.y + b.h / 2; let on = 'white', wide = 0;
    all.slice(0, all.indexOf(e)).forEach(q => { const c = q.getAttribute('fill') || 'black', r = at(q); if (q.tagName !== 'text' && !/^none$/.test(c) && x > r.x && x < r.x + r.w && y > r.y && y < r.y + r.h && q.isPointInFill(new DOMPoint(x, y).matrixTransform(q.getScreenCTM().inverse().multiply(v.getScreenCTM())))) { on = c; wide = r.w; } }); return Object.assign(b, { s: e.textContent.trim(), f: parseFloat(e.getAttribute('font-size')) || 24, on, wide }); });
  return { tx, circles, cells: R.map(at), ask, boxes, whole, letters, parts: plain.filter(b => Math.abs(b.y - low) < 2).sort((a, b) => a.x - b.x) };
}

const mid = b => [b.x + b.w / 2, b.y + b.h / 2], RED = 'r', JUMP = '#e07b00', numb = x => +String(x).replace(/,/g, '');
/* the drawing rules. o: the slide in the list, g: boxesOf's answer, u: the size of 1 unit in the marks. */
const T = (x, y, s, size, u, col) => ['t', x, y, String(s), col || RED, size / u];
const digits = (xs, y, n, size, u) => { const d = String(n).replace(/,/g, '').split(''), k = xs.length - d.length; if (k < 0) throw Error('too many digits: ' + n); return d.map((c, i) => T(xs[k + i], y, c, size, u)); };
const RULES = [
  // "?" becomes the number: the same number in every equal part, or the next numbers in order. A 2 step problem shows its first step.
  (o, g, u) => { const a = String(o.a), A = g.ask; if (!A.length || /^k-/.test(o.s) || /closer to/.test(o.p)) return [];
    const eq = a.split(/; /).map(x => x.split(' = ').pop()), have = g.tx.map(t => t.s); let v = eq.length > 1 && !have.some(s => s === eq[0]) ? eq[0] : eq[eq.length - 1]; const list = v.match(/[\d,.]*\d/g) || [], seq = /^\d+(, | and )\d+$/.test(a);
    if (!list.length) return []; const rows = [...new Set(A.map(q => Math.round(q.y)))].sort((x, y) => x - y), steps = rows.length > 1; if (seq ? list.length !== A.length : steps && rows.length !== eq.length) return null;
    const unit = (/^[\d,.]+ (\S+)$/.exec(v) || [])[1], units = unit && have.some(s => new RegExp('\\d ' + unit + '$').test(s)), qr = /^QR/.test(v) && have.some(s => /^QR/.test(s)), long = / and .* dh|kg .* g$/.test(v);
    return A.flatMap((q, i) => { const n = seq ? list[i] : steps ? eq[rows.indexOf(Math.round(q.y))].match(/[\d,.]*\d/)[0] : list[0], s = q.s !== '?' ? q.s.replace('?', n) : long || units || qr || /^\d+°$/.test(v) ? v : n, [x, y] = mid(q), size = Math.min(q.f, q.wide ? q.wide * .9 / (s.length * .56) : 99), w = Math.max(q.w, 8) + 4;
      return [['svg', `<rect x="${(x - w / 2).toFixed(1)}" y="${(y - q.f * .45).toFixed(1)}" width="${w.toFixed(1)}" height="${(q.f * .86).toFixed(1)}" fill="${q.on}"/>`], T(x, y - q.f * .04, s, size, u)]; }); },
  // "How many (more) circles do we draw for X?": they are drawn in the row of X, like the ones that are there
  (o, g, u) => { const n = (/^(\d+) (circles|counters|dots)$/.exec(o.a) || [])[1], who = (/for (\w+) is not finished/.exec(o.p) || /draw for (\w+)\?/.exec(o.p) || /circles for (\w+)\./.exec(o.p) || [])[1]; if (!n || !who || !/ draw| not finished/i.test(o.p)) return [];
    const t = g.tx.filter(q => q.s.toLowerCase() === who.toLowerCase()).pop(), rows = {}; if (!t) return null; g.circles.forEach(c => { const k = Math.round(mid(c)[1]); (rows[k] = rows[k] || []).push(c); });
    const full = Object.values(rows).sort((a, b) => b.length - a.length)[0].sort((a, b) => a.x - b.x), y = mid(t)[1], mine = full.length && Object.entries(rows).filter(([k]) => Math.abs(k - y) < 14).map(e => e[1])[0] || [], yy = mine.length ? mid(mine[0])[1] : y;
    // as far apart as the others, or closer when the row of the table is too short for them
    const cell = g.cells.filter(c => full[0].x > c.x && full[0].x < c.x + c.w && yy > c.y && yy < c.y + c.h).sort((a, b) => b.w - a.w)[0], many = mine.length + +n, step = Math.min(full[1].x - full[0].x, cell && many > 1 ? (cell.x + cell.w - full[0].x - full[0].w - 6) / (many - 1) : 1e9);
    return Array.from({ length: +n }, (_, i) => ['c', mid(full[0])[0] + step * (mine.length + i), yy, full[0].w / 2, full[0].f]); },
  // pairs: a ring round each 2 neighbors of a row
  (o, g) => { if (!/pairs/i.test(o.p)) return []; const rows = {}; g.circles.forEach(c => { const k = Math.round(c.y); (rows[k] = rows[k] || []).push(c); });
    return Object.values(rows).flatMap(r => { r.sort((a, b) => a.x - b.x); const out = []; for (let i = 0; i + 1 < r.length; i += 2) out.push(['ring', r[i].x - 4, r[i].y - 4, r[i + 1].x + r[i + 1].w - r[i].x + 8, r[i].h + 8, RED]); return out; }); },
  // a times sum in columns: the 2 products named beside the rows, then the total
  (o, g, u) => { const P = g.tx.filter(t => /^[\d,]+ × \d+$/.test(t.s)).sort((a, b) => a.y - b.y), H = g.tx.filter(t => /^(TTh|Th|H|T|O)$/.test(t.s)); if (P.length !== 2 || !H.length) return [];
    const xs = H.map(t => mid(t)[0]).sort((a, b) => a - b), v = P.map(t => t.s.split(' × ').map(numb).reduce((a, b) => a * b)), y = P.map(t => mid(t)[1]), tot = v[0] + v[1]; if (tot !== numb((/[\d,]+/.exec(o.a) || [])[0])) return null;
    return [v[0], v[1], tot].flatMap((n, i) => digits(xs, i < 2 ? y[i] : 2 * y[1] - y[0], n, 34, u)); },
  // a long division on squared paper, 2 digits in the divisor: each product, the line under it, and what is left
  (o, g, u) => { const D = g.tx.filter(t => /^\d$/.test(t.s)).sort((a, b) => a.x - b.x); if (o.box[0][1] !== 248 || D.length !== 5 || !/^(k|g5)/.test(o.s)) return []; const d = +(D[0].s + D[1].s), N = D.slice(2).map(t => t.s), X = D.slice(2).map(t => mid(t)[0]), m = []; let y = mid(D[0])[1] - 40, row = y + 80, left = 0, q = '';
    N.forEach((c, i) => { left = left * 10 + +c; const k = Math.floor(left / d); if (!k && !q) return; q += k; m.push(T(X[i], y, k, 28, u)); const at = X.slice(0, i + 1);
      if (q.length > 1) { m.push(...digits(at, row, left, 28, u)); row += 40; } m.push(...digits(at, row, k * d, 28, u), ['svg', `<line x1="${X[0] - 18}" y1="${row + 20}" x2="${X[i] + 18}" y2="${row + 20}" stroke="#222" stroke-width="2.4"/>`]); row += 40; left -= k * d; if (i === N.length - 1) m.push(...digits(at, row, left, 28, u)); });
    if (g.tx.some(t => t.s === 'r')) m.push(T(X[2] + 80, y, left, 28, u)); return m; },
];

/* by hand: lesson day, problem: [the answer it belongs to, its marks] */
const ax = (x0, v0, step) => v => x0 + (v - v0) * step;
const jumps = (X, y, at, steps, label) => u => { const m = []; let v = at; steps.forEach(s => { const a = X(v), b = X(v + s), h = Math.min(Math.abs(b - a) * .9 + 14, 76); m.push(['path', `M${a} ${y}Q${(a + b) / 2} ${y - h} ${b} ${y}M${b} ${y}L${b} ${y}L${b} ${y}`, JUMP]); if (label) m.push(T((a + b) / 2, y - h / 2 - 16, (s > 0 ? '+' : '−') + Math.abs(s), 22, u, JUMP)); v += s; }); m.push(['dot', X(v), y, RED]); return m; };
const each = (n, s) => Array(n).fill(s), rects = L => () => L.map(q => ['ring', ...q, RED]), sides = P => () => P.slice(1).map((q, i) => ['line', ...P[i], ...q, RED]), bar = (x, y, w, h) => () => [['svg', `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#d32f2f" stroke="#222" stroke-width="2.4"/>`]];
const C5 = [82, 138, 194, 250, 306];
const HAND = {
  'g1-15 wedo-1': ['5', jumps(ax(34, 0, 57.2), 22, 9, each(4, -1))],
  'g1-19 wedo-2': ['3 sides', sides([[196, 80], [162, 186], [50, 186], [16, 80]])],
  'g1-24 wedo-2': ['2; 3; 33', jumps(ax(34, 24, 57.2), 64, 28, [2, 3], 1)],
  'g1-24 youdo-0': ['4; 3; 53', jumps(ax(34, 44, 57.2), 64, 46, [4, 3], 1)],
  'g1-28 wedo-1': ['9', jumps(ax(34, 0, 57.2), 64, 6, each(3, 1))],
  'g1-28 youdo-3': ['7', jumps(ax(34, 0, 57.2), 64, 4, each(3, 1))],
  'g1-34 youdo-1': ['3 parts', () => [[3, 3], [78, 3], [3, 78]].map(q => ['fill', ...q, 75, 75, 'b'])],
  'g1-35 wedo-1': ['7', jumps(ax(34, 0, 57.2), 64, 10, each(3, -1))],
  'g1-35 youdo-3': ['6', jumps(ax(34, 0, 57.2), 64, 8, each(2, -1))],
  'g2-7 wedo-3': ['2 sides', sides([[150, 194], [62, 194], [18, 106]])],
  'g2-7 youdo-1': ['3 sides', sides([[150, 194], [62, 194], [18, 106], [62, 18]])],
  'g2-12 youdo-2': ['1 hundred and 3 tens', rects([[-2, -3, 268, 144]])],
  'g2-14 youdo-2': ['5 groups', rects([0, 1, 2, 3, 4].map(i => [4 + 132 * i, 4, 128, 42]))],
  'g2-15 wedo-1': ['59', jumps(ax(34, 30, 16.3), 22, 35, [10, 10, 1, 1, 1, 1])],
  'g2-15 youdo-0': ['55', jumps(ax(34, 50, 16.3), 22, 87, [-10, -10, -10, -1, -1])],
  'g2-15 wedo-2': ['5', bar(602, 108, 80, 150)],
  'g2-15 youdo-3': ['7', bar(602, 90, 80, 168)],
  'g2-33 wedo-3': ['6', bar(572.6, 108, 56.2, 92)],
  'g2-33 youdo-1': ['7', bar(481.9, 39, 56.2, 161)],
  'g2-34 wedo-2': ['4 stars', rects([0, 1, 2, 3, 4].map(i => [5 + 76 * i, 4, 74, 76]))],
  'g2-34 youdo-3': ['8 counters', rects([0, 1].map(i => [5 + 152 * i, 4, 149, 76]))],
  'g3-21 wedo-3': ['12 and 20', u => [T(175, 137, 12, 24, u), T(175, 213, 20, 24, u)]],
  'g4-1 wedo-0': ['25,417', u => digits(C5, 198, 25417, 38, u)],
  'g4-1 wedo-3': ['6,942', u => digits([84, 144, 204, 264], 206, 6942, 40, u)],
  'g4-3 wedo-0': ['1,309', u => digits([82, 134, 186, 238], 58, 1309, 34, u)],
  'g4-4 wedo-0': ['64,225', u => digits(C5, 198, 64225, 38, u)],
  'g5-6 wedo-0': ['2.13', u => [T(77, 31, 2, 32, u), T(169, 31, 1, 32, u), T(215, 31, 3, 32, u)]],
  'g5-6 wedo-2': ['(9, 8)', u => [['c', 316.2, 93.6, 12.6, RED], T(334, 74, 'D', 26, u)]],
  'g5-6 youdo-0': ['(6, 8)', u => [['c', 226.2, 93.6, 12.6, RED], T(256, 72, 'shop', 26, u)]],
  'g5-8 wedo-0': ['23', u => [T(256, 52, 20, 28, u), T(476, 52, 3, 28, u), T(256, 157, 680, 28, u), T(476, 157, 102, 28, u), T(204.8, 288, 20, 28, u), T(319, 288, 3, 28, u), T(436, 288, 23, 28, u)]],
};

(async () => {
  const b = await chromium.launch(), dF = path.join(__dirname, 'drawn.json'), pF = path.join(__dirname, 'picks.json'), D = read(dF), P = read(pF), slugs = [...new Set(list.map(o => o.s))]; let bad = 0, n = 0; const more = [], used = new Set();
  await Promise.all([0, 1, 2, 3].map(async w => { const p = await b.newPage({ viewport: { width: 1280, height: 720 }, javaScriptEnabled: true });
    for (const s of slugs.filter((_, i) => i % 4 === w)) {
      delete D[s]; delete P[s]; const html = fs.readFileSync(path.join(LES, s, 'index.html'), 'utf8').replace(/<script[\s\S]*?<\/script>/g, ''); await p.setContent(html);
      const wF = path.join(LES, 'steps-write', s + '.json'), W = read(wF);
      for (const o of list.filter(x => x.s === s && x.q)) { n++;
        const g = await p.evaluate(boxesOf, o.i), { boxes, whole, parts, letters } = g, a = String(o.a), marks = [], u = o.box[0] ? Math.max(o.box[0][0] / 640, o.box[0][1] / 400, .18) : 1, k = /^Shade/.test(o.p) ? parseInt(a, 10) : 0;
        if (k) parts.slice(0, k).forEach(q => marks.push(['fill', q.x, q.y, q.w, q.h, 'b']));
        if (/^[A-F](?:(?:, | and )[A-F])*$/.test(a) && !/^Order/.test(o.p)) a.match(/[A-F]/g).forEach(l => { const r = letters[l]; if (r) marks.push(['ring', r.x - r.w * .18, r.y - r.h * .14, r.w * 1.36, r.h * 1.28, 'r']); });
        { const t = a.match(/\d+/g) || []; if (whole && whole.length && !boxes.length && t.length === whole.length) whole.forEach((q, i) => marks.push(['t', q.x + q.w / 2, q.y + q.h / 2, t[i], 'r', q.h * .42 / u])); }
        const fr = a.match(/\d+\/\d+/g) || [], known = fr.length > 0 && boxes.length > 0 && boxes.every(q => q.den || q.num);
        if (boxes.length) { let t = known ? boxes.map(q => (fr.map(x => x.split('/')).find(x => q.den ? x[1] === q.den : x[0] === q.num) || [])[q.den ? 0 : 1]).filter(Boolean) :  a.match(/[<>=]|\d+(?:,\d{3})*/g) || []; const signs = boxes.filter(q => q.round).length;
          t = known ? t : signs ? t.filter(x => /[<>=]/.test(x)) : t.filter(x => /\d/.test(x)); if (!known && !signs && t.length < boxes.length) t = t.join('').replace(/,/g, '').split('');
          t = t.slice(-boxes.length); if (t.length !== boxes.length) { bad++; console.log(`${s} ${o.q}: ${boxes.length} empty boxes, the answer is ${a}`); }
          else boxes.forEach((q, i) => marks.push(['t', q.x + q.w / 2, q.y + q.h / 2, t[i], 'r', Math.min(q.h * .74, q.w * 1.25 / Math.max(1, t[i].length * .8)) / u])); }
        if (g.tx) RULES.forEach((f, i) => { const r = f(o, g, u); if (!r) { bad++; console.log(`${s} ${o.q}: drawing rule ${i + 1} does not fit, the answer is ${a}`); } else marks.push(...r); });
        const hand = HAND[s.replace('-mixed-review', '') + ' ' + o.q]; if (hand) { used.add(hand); if (hand[0] !== a) { bad++; console.log(`${s} ${o.q}: HAND is for the answer ${hand[0]}, the answer is ${a}`); } else marks.push(...hand[1](u)); }
        const m = marks.map(q => q.map(x => typeof x === 'number' ? Math.round(x * 10) / 10 : x)); if (m.length) (D[s] = D[s] || {})[o.key] = m;
        if (o.ch.length) { const want = a.split(/[;,] | and /).map(x => x.replace(/\s/g, '')), at = o.ch.map((c, i) => want.includes(c.replace(/\s/g, '')) ? i : -1).filter(i => i >= 0); if (!at.length || /^Circle all/.test(o.p) && at.length !== want.length) { bad++; console.log(`${s} ${o.q}: the choices are ${o.ch.join(' | ')}, the answer is ${a}`); } else (P[s] = P[s] || {})[o.key] = at; }
        const last = ((W[o.q] || {}).keep || []).slice(-1)[0]; if (last && last.k === 'own' && Array.isArray(last.marks)) { if (!m.length) { bad++; console.log(`${s} ${o.q}: the last picture has nothing to finish`); } last.marks = m.map(q => q[0] === 't' && q[4] === 'r' ? [...q.slice(0, 4), 'b', q[5]] : q); }
        // the slide's picture with a sum under it: the answer goes in the picture's empty boxes too
        const pic = Array.isArray(last) && last.find(x => x.k === 'own'); if (pic && m.some(q => q[0] === 't')) { pic.marks = m.map(q => q[0] === 't' && q[4] === 'r' ? [...q.slice(0, 4), 'b', q[5]] : q); more.push(`${s} ${o.q}`); }
      }
      for (const q in W) if (W[q] && W[q].asks) delete W[q].asks;   // steps_ask.py puts the questions back, on one line
      fs.writeFileSync(wF, JSON.stringify(W, null, 1)); } }));
  Object.entries(HAND).forEach(([k, h]) => { if (!used.has(h) && slugs.some(s => s.replace('-mixed-review', '') === k.split(' ')[0])) { bad++; console.log(`HAND ${k}: no such problem`); } });
  await b.close(); if (process.argv[3] === '-v') console.log(more.join('\n'));
  // the other lines of the 2 files stay as they are
  const out = (f, O) => { const old = fs.readFileSync(f, 'utf8').trim().split('\n').slice(1, -1).map(l => l.replace(/,$/, '')).filter(l => !/^"[^"]*-mixed-review-\d+"/.test(l));
    fs.writeFileSync(f, '{\n' + old.concat(slugs.filter(s => O[s]).map(s => JSON.stringify(s) + ': ' + JSON.stringify(O[s]))).join(',\n') + '\n}\n'); };
  out(dF, D); out(pF, P); console.log(`${n} review problems, ${bad} to look at`); process.exit(bad ? 1 : 0);
})();
