// Checker for lessons/regen/strands/geometrypos.js: places, moves and points are read from the drawing.
//   node lessons/regen/strands_test.js 60 geometrypos
'use strict';
const { at, texts, near, pickItem, letter } = require('./geometry_test.js').util;
const things = (svg) => [...String(svg).matchAll(/<g data-thing="([\w-]+)" transform="translate\(([\d.-]+),([\d.-]+)\)"/g)].map((m) => ({ k: m[1], x: +m[2], y: +m[3] }));
const key = (p) => { const m = /data-key="1" x="([\d.-]+)" y="([\d.-]+)" width="([\d.]+)" height="([\d.]+)"/.exec(p.meta.keyPicture || ''); return m && { x: +m[1], y: +m[2], w: +m[3], h: +m[4] }; };
const inside = (k, x, y) => !!k && x >= k.x - 1 && x <= k.x + k.w && y >= k.y - 1 && y <= k.y + k.h;
const nameT = (k) => ({ 's-cube': 'cube', 's-sphere': 'sphere', 's-cylinder': 'cylinder', 's-cone': 'cone' }[k] || k);
const O = (s) => parseInt(s, 10);
const solve = {
  geo_side(p, H) {
    const T = things(p.picture), ab = T.length > 1 && T[0].x === T[1].x, by = (k) => T.find((t) => t.k === k), c = ab ? 'y' : 'x', L = T.slice().sort((a, b) => a[c] - b[c]); let m, sc;
    const end = (t) => { H.ok(inside(key(p), t.x + 25, t.y + 25), 'geo_side: the key loops the right shape'); const n = p.choices.items.some((x) => /^the /.test(x)) ? 'the ' + t.k : 'ABCDE'[L.indexOf(t)]; return Object.assign(pickItem(p, n), { score: [T.length - 3] }); };
    if ((m = /between the (\w+) and the (\w+)/.exec(p.prompt))) { const a = by(m[1])[c], b = by(m[2])[c], r = T.filter((t) => (t[c] - a) * (t[c] - b) < 0); H.ok(r.length === 1, 'geo_side: one shape between'); return end(r[0]); }
    if ((m = /just (?:to the )?(left|right|above|below)(?: of)? the (\w+)/.exec(p.prompt))) { const i = L.indexOf(by(m[2])), d = /left|above/.test(m[1]) ? -1 : 1; H.ok(/above|below/.test(m[1]) === ab, 'geo_side: the words fit the picture'); return end(L[i + d]); }
    sc = T.length === 2 ? 0 : T.length === 3 ? 1 : 2; m = /[Tt]he (\w+) is (?:to the )?(___|left|right|above|below)(?: of)? the (\w+)\./.exec(p.prompt); const s = by(m[1])[c] < by(m[3])[c] ? (ab ? 'above' : 'left') : ab ? 'below' : 'right';
    return Object.assign(pickItem(p, m[2] === '___' ? s : m[2] === s ? 'True' : 'False'), { score: [sc] });
  },
  geo_move(p, H) {
    const car = /data-car="(\w+)"><path d="M([\d.]+),/.exec(p.picture), lt = +at(/<circle data-light[^>]*>/.exec(p.picture) || [''][0], 'cx'), w = 54, sq = (x) => Math.floor((x - 6) / w) + 1; let a, f = 0;
    if (car) { a = sq(lt); f = car[1] === 'right' ? 1 : -1; H.ok((lt > 6 + (a - 0.5) * w) === (f > 0), 'geo_move: the light is at the front'); } else a = sq(things(p.picture)[0].x + 20);
    const dotOf = (s) => { const m = /<circle cx="([\d.]+)"[^>]*data-stop="1"/.exec(s); return m ? sq(+m[1]) : null; }, m = /moves (\d+) squares? (forward|backward|to the left|to the right)/.exec(p.prompt), lev = (n) => [n < 3 ? 0 : n < 5 ? 1 : 2];
    if (m) { const d = /left|right/.test(m[2]) ? (/right/.test(m[2]) ? 1 : -1) : m[2] === 'forward' ? f : -f, e = a + d * m[1]; H.ok(dotOf(p.meta.keyPicture) === e && dotOf(p.picture) == null, 'geo_move: the key dot is where it stops'); return { answer: [], key: 'a dot in square ' + e, score: lev(+m[1]) }; }
    const e = dotOf(p.picture), n = Math.abs(e - a), d = Math.sign(e - a), wd = car ? (d === f ? 'forward' : 'backward') : d > 0 ? 'right' : 'left', given = /moves (?:to the )?(forward|backward|left|right)/.exec(p.prompt); if (given) H.ok(given[1] === wd, 'geo_move: the words give the true direction');
    if (p.choices && !p.choices.boxes) return Object.assign(pickItem(p, wd), { score: lev(n) }); return { answer: [String(n)], right: p.choices ? p.choices.items.indexOf(wd) : undefined, score: lev(n) };
  },
  geo_gridmove(p, H) {
    const z = 46, me = /data-me="1" cx="([\d.]+)" cy="([\d.]+)"/.exec(p.picture), st = /data-star="1" transform="translate\(([\d.]+),([\d.]+)\)/.exec(p.picture), c = (x) => Math.floor((x - 6) / z), a = [c(+me[1]), c(+me[2])], w = (dx, dy) => [dx > 0 ? 'right' : 'left', dy > 0 ? 'down' : 'up'];
    if (!st) { const e = /<circle cx="([\d.]+)" cy="([\d.]+)"[^>]*data-stop="1"/.exec(p.meta.keyPicture), dx = c(+e[1]) - a[0], dy = c(+e[2]) - a[1], M = [...p.prompt.matchAll(/(\d) squares? (?:to the )?(\w+)/g)]; let x = 0, y = 0; M.forEach((m) => { x += { right: 1, left: -1 }[m[2]] * m[1] || 0; y += { down: 1, up: -1 }[m[2]] * m[1] || 0; }); H.ok(x === dx && y === dy, 'geo_gridmove: the key dot is where it stops'); const pl = (n) => n + ' square' + (n === 1 ? ' ' : 's '); return { answer: [], key: 'a dot ' + M.map((m) => pl(+m[1]) + m[2]).join(' and '), score: [M.length, Math.abs(x) + Math.abs(y)] }; }
    const dx = c(+st[1]) - a[0], dy = c(+st[2]) - a[1], d = w(dx, dy), n = Math.abs(dx) + Math.abs(dy);
    if (/Complete/.test(p.prompt)) { H.ok(p.frame === '[] squares ' + d[0] + '\n[] squares ' + d[1], 'geo_gridmove: the 2 directions are right'); return { answer: [String(Math.abs(dx)), String(Math.abs(dy))], score: [n < 4 ? 0 : n < 6 ? 1 : 2] }; }
    H.ok(!dx || !dy, 'geo_gridmove: one straight move'); return { answer: [String(n)], right: p.choices.items.indexOf(dx ? d[0] : d[1]), score: [n] };
  },
  geo_ord(p, H) {
    const T = [...p.picture.matchAll(/<g data-place="1" data-c="(\w+)" transform="translate\(([\d.]+),/g)].map((m) => ({ c: m[1], x: +m[2] })), fx = texts(p.picture).find((t) => t.t === 'front').x, L = T.slice().sort((a, b) => Math.abs(a.x + 29 - fx) - Math.abs(b.x + 29 - fx)); H.ok(near(L[0].x + 29, fx, 2), 'geo_ord: the front is marked'); const sc = (n) => [n < 3 ? 0 : n < 5 ? 1 : 2]; let m;
    if ((m = /position is the (\w+)/.exec(p.prompt))) { const n = L.findIndex((t) => t.c === m[1]) + 1; return Object.assign(letter(p, p.choices.items.map(O).indexOf(n)), { score: sc(n) }); }
    m = /the (\d+)\w\w (\w+)\./.exec(p.prompt); const t = L[+m[1] - 1]; H.ok(inside(key(p), t.x + 29, 60), 'geo_ord: the key loops the right one'); return Object.assign(pickItem(p, 'the ' + t.c + ' ' + m[2]), { score: sc(+m[1]) });
  },
  geo_coord(p, H) {
    const pts = (svg, k) => [...String(svg).matchAll(new RegExp('<circle cx="([\\d.]+)" cy="([\\d.]+)"[^>]*data-' + k + '="(\\w)" data-u="(\\d+)" data-n="(\\d+)"', 'g'))].map((m) => ({ x: (m[1] - 40) / m[4], y: m[5] - (m[2] - 30) / m[4], l: m[3] })), tk = texts(p.picture).filter((t) => /data-tool/.test(t.a)), N = Math.max(...tk.map((t) => +t.t)), Q = pts(p.picture, 'pt');
    H.ok(Q.every((q) => Number.isInteger(q.x) && Number.isInteger(q.y)), 'geo_coord: every point is on the grid'); let m;
    if (/4th corner/.test(p.prompt)) { const odd = (k) => Q.map((q) => q[k]).find((v, i, a) => a.filter((w) => w === v).length === 1), A = pts(p.meta.keyPicture, 'ans')[0]; H.ok(A.x === odd('x') && A.y === odd('y'), 'geo_coord: the key draws the 4th corner'); return { answer: [String(odd('x')), String(odd('y'))], score: [N] }; }
    if ((m = /point at \((\d+), (\d+)\)/.exec(p.prompt))) { const r = Q.filter((q) => q.x === +m[1] && q.y === +m[2]); H.ok(r.length === 1, 'geo_coord: one point there'); return Object.assign(pickItem(p, r[0].l), { score: [N] }); }
    if (/^Plot/.test(p.prompt)) { const A = pts(p.meta.keyPicture, 'ans'), W = [...p.prompt.matchAll(/([A-D]) \((\d+), (\d+)\)/g)]; H.ok(!Q.length && W.length === A.length && W.every((w, i) => A[i].l === w[1] && A[i].x === +w[2] && A[i].y === +w[3]), 'geo_coord: the key plots the points'); return { answer: [], key: A.map((a) => a.l + ' (' + a.x + ', ' + a.y + ')').join(', '), score: [N, A.length] }; }
    const ls = [...p.frame.matchAll(/([A-D]) \(/g)].map((x) => x[1]); return { answer: ls.flatMap((l) => { const q = Q.find((z) => z.l === l); return [String(q.x), String(q.y)]; }), score: [N, ls.length] };
  },
  geo_pat(p, H) {
    const main = p.picture.split('<g data-card=')[0], T = things(main).map((t) => Object.assign(t, { r: Math.round(t.y / 60) })), g = [...main.matchAll(/<rect data-gap="1" x="([\d.]+)" y="([\d.]+)"/g)].map((m) => ({ k: null, x: +m[1], y: +m[2], r: Math.round(+m[2] / 60) })), S = T.concat(g).sort((a, b) => a.r - b.r || a.x - b.x), s = S.map((t) => t.k);
    const fit = (n, bad) => { const U = Array(n).fill(null); let e = 0; for (let j = 0; j < n; j++) { const c = {}; s.forEach((k, i) => { if (i % n === j && k) c[k] = (c[k] || 0) + 1; }); const o = Object.keys(c).sort((a, b) => c[b] - c[a]); if (!o.length) return null; U[j] = o[0]; e += o.slice(1).reduce((a, k) => a + c[k], 0); } return e === bad ? U : null; };
    const cards = p.picture.split('<g data-card=').slice(1).map((c) => things(c).map((t) => t.k)), err = /mistake/.test(p.prompt), sc = (U) => [U.length === 2 ? 0 : U.length === 3 ? 1 : 2]; let U = null;
    if (err) { // one change makes a pattern again
      const sols = []; for (let i = 0; i < s.length; i++) for (const k of new Set(s)) if (k !== s[i]) { const z = s.slice(); z[i] = k; for (let n = 2; n <= 4 && 2 * n <= z.length; n++) if (z.every((q, j) => q === z[j % n])) { sols.push([i, n]); break; } }
      const i = sols.length ? sols.sort((a, b) => a[1] - b[1])[0] : [-1, 0]; const k = key(p), j = S.findIndex((t) => inside(k, t.x + 28, t.y + 28)); H.ok(sols.some((q) => q[0] === j), 'geo_pat: changing the circled one mends the pattern'); H.ok(new Set(sols.map((q) => q[0])).size === 1, 'geo_pat: only one place is wrong'); const nm = p.choices.items.find((x) => O(x.replace('the ', '')) === i[0] + 1); return { answer: [nm], right: p.choices.items.indexOf(nm), score: [i[1] - 2] }; }
    for (let n = 2; n <= 4 && !U; n++) if (s.length >= 2 * n) U = fit(n, 0); H.ok(!!U, 'geo_pat: it repeats at least twice');
    if (/part that repeats/.test(p.prompt)) { const i = cards.findIndex((c) => JSON.stringify(c) === JSON.stringify(U)); H.ok(cards.filter((c) => JSON.stringify(c) === JSON.stringify(U)).length === 1, 'geo_pat: one card is the repeating part'); return { answer: [p.choices.items[i]], right: i, score: sc(U) }; }
    const m = /(\d+)\w\w (?:shape|one)/.exec(p.prompt), i = m ? +m[1] - 1 : s.indexOf(null), a = U[i % U.length]; if (cards.length) { const j = cards.findIndex((c) => c[0] === a); return { answer: [p.choices.items[j]], right: j, score: sc(U) }; } return Object.assign(pickItem(p, nameT(a)), { score: sc(U) });
  }
};
const params = {
  geo_side: [{}, { ax: 'ab' }, { form: 'tf' }, { form: 'tf', ax: 'ab' }, { form: 'pick' }, { form: 'pick', ax: 'ab' }, { form: 'between' }, { form: 'between', ax: 'ab' }], geo_move: [{}, { form: 'dir' }, { form: 'both' }, { form: 'dot' }, { who: 'shape' }, { who: 'shape', form: 'dot' }, { who: 'shape', form: 'both' }],
  geo_gridmove: [{}, { form: 'two' }, { form: 'dot' }], geo_ord: [{}, { it: 'ball' }, { form: 'what' }], geo_coord: [{}, { form: 'letter' }, { form: 'plot' }, { form: 'corner' }, { axis: 1 }, { form: 'plot', axis: 1 }],
  geo_pat: [].concat(...['shape', 'solid', 'color'].map((look) => ['next', 'miss', 'nth', 'rep', 'err'].map((ask) => ({ ask, look })))).concat([{ ans: 'pic' }, { ans: 'pic', look: 'solid', ask: 'miss' }, { ans: 'pic', look: 'color' }])
};
const pages = [[[{ type: 'geo_coord', params: { grade: 'G5' } }], { count: 8, level: 'mixed' }], [[{ type: 'geo_pat', params: { grade: 'K' } }, { type: 'geo_ord', params: { grade: 'K' } }], { count: 8, level: 'mixed' }]];
const noTool = require('./geometry_test.js').noTool, tool = (p, t, H) => /4th|coordinates/.test(p.prompt) ? false : noTool(p, H);
module.exports = { strand: 'geometrypos', strandId: 'geometry', solve, params, pages, leak: { geo_coord: tool }, storyNoName: true };
