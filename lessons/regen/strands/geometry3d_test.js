// Checker for lessons/regen/strands/geometry3d.js. A solid is read from its drawing: the faces that are drawn, the dashed
// hidden edges, and from them every vertex; the number of faces then follows (faces = edges - vertices + 2).
//   node lessons/regen/strands_test.js 60 geometry3d
'use strict';
const { at, lines, pickItem, choose } = require('./geometry_test.js').util;
const { P, shape, cells } = require('./geometry2d_test.js').util2;
const uniq = (a) => [...new Set(a)];
// what is drawn: { name, f, e, v } (a flat shape: flat true)
function read(svg) {
  const s = String(svg), cv = /data-solid="(\w+)"/.test(s);
  if (/data-flat2/.test(s)) { const p = /<polygon points="([^"]+)"/.exec(s); return { flat: true, name: p ? shape(P(p[1])).name : 'circle' }; }
  if (cv) { const b = /data-back/.test(s), fl = /<ellipse data-flat/.test(s); return { curved: true, name: !b ? 'sphere' : fl ? 'cylinder' : 'cone' }; }
  const F = [...s.matchAll(/<polygon data-face="1" points="([^"]+)"/g)].map((m) => P(m[1])), E = [], pts = [], id = (q) => { let i = pts.findIndex((z) => Math.hypot(z[0] - q[0], z[1] - q[1]) < 0.35); if (i < 0) { pts.push(q); i = pts.length - 1; } return i; }, ed = (a, b) => E.push([id(a), id(b)].sort((x, y) => x - y).join('-'));
  F.forEach((f) => f.forEach((q, i) => ed(q, f[(i + 1) % f.length]))); lines(s, 'hid').forEach((l) => ed([l.x1, l.y1], [l.x2, l.y2]));
  const e = uniq(E).length, v = pts.length, deg = {}; uniq(E).forEach((x) => x.split('-').forEach((q) => { deg[q] = (deg[q] || 0) + 1; })); const top = Math.max(...Object.values(deg)), f = e - v + 2;
  let name = v === f && e === 2 * (v - 1) ? { 4: 'triangular pyramid', 5: 'square-based pyramid', 6: 'pentagonal pyramid', 7: 'hexagonal pyramid' }[v] : { 5: 'triangular prism', 6: 'rectangular prism', 7: 'pentagonal prism', 8: 'hexagonal prism' }[f];
  if (name === 'rectangular prism') {   // Gauss: the 3 edges of a cube, seen from anywhere and read as complex numbers, have squares that add to 0
    const V = []; F.forEach((q) => q.forEach((z, i) => { const w = q[(i + 1) % 4], d = [w[0] - z[0], w[1] - z[1]]; if (!V.some((u) => Math.abs(u[0] * d[1] - u[1] * d[0]) < 0.03 * Math.hypot(...u) * Math.hypot(...d))) V.push(d); }));
    const re = V.reduce((a, d) => a + d[0] * d[0] - d[1] * d[1], 0), im = V.reduce((a, d) => a + 2 * d[0] * d[1], 0), sz = V.reduce((a, d) => a + d[0] * d[0] + d[1] * d[1], 0); if (V.length === 3 && Math.hypot(re, im) < 0.03 * sz) name = 'cube';
  }
  return { name, f, e, v, top };
}
const same = (n, s) => n === s || (n === 'pyramid' && s === 'square-based pyramid') || (n === 'square pyramid' && s === 'square-based pyramid') || (n === 'triangle-based pyramid' && s === 'triangular pyramid');
const lv3 = (s) => s.e <= 8 ? 0 : s.f <= 6 && s.name !== 'pentagonal pyramid' ? 1 : 2;
const FC = { faces: 'f', edges: 'e', vertices: 'v', straws: 'e', 'clay balls': 'v' };
const solve = {
  geo_solid(p, H) {
    const s = read(p.picture), young = ['PK', 'K', 'G1'].includes(p.grade), L = young ? [['cube', 'sphere', 'cone'], ['cylinder', 'rectangular prism']] : [['cube', 'sphere', 'cone', 'cylinder'], ['rectangular prism', 'square-based pyramid']], lv = L[0].includes(s.name) ? 0 : L[1].includes(s.name) ? 1 : 2;
    if (p.line) return { answer: [p.line.accept.find((a) => same(a, s.name))], value: (a) => same(a, s.name), score: [lv] };
    const it = p.choices.items.filter((x) => same(x, s.name)); H.ok(it.length === 1, 'geo_solid: one right name'); return Object.assign(choose(p, it[0]), { score: [lv] });
  },
  geo_solidcount(p, H) { const s = read(p.picture), w = [...p.frame.matchAll(/\[\] (clay balls|\w+)/g)].map((m) => m[1]); H.ok(w.every((x) => p.prompt.includes(x)), 'geo_solidcount: the boxes ask what the words ask'); const n = / does the ([\w -]+) have/.exec(p.prompt); if (n) H.ok(same(n[1], s.name), 'geo_solidcount: the name fits the picture'); return { answer: w.map((x) => String(s[FC[x]])), score: [lv3(s)] }; },
  geo_solidyn(p, H) { const s = read(p.picture), m = /has (\d+) (\w+)\./.exec(p.prompt), n = s[FC[m[2]]]; return { answer: [String(n)], right: n === +m[1] ? 0 : 1, score: [lv3(s)] }; },
  geo_solidpick(p, H) {
    const t = /Circle (?:all )?the (.*)\.$/.exec(p.prompt)[1].replace(/s$/, (m, o, z) => /faces$|rolls$|stacks$/.test(z) ? 's' : ''), many = /all the/.test(p.prompt), L = cells(p.picture).map(read);
    const R = { 'shape that rolls': (c) => c.curved, 'shapes that roll': (c) => c.curved, 'shape that stacks': (c) => !c.flat && ['cube', 'rectangular prism', 'cylinder'].includes(c.name), 'shape with a curved surface': (c) => c.curved, 'shapes with a curved surface': (c) => c.curved, 'shape with only flat faces': (c) => !c.flat && !c.curved, 'shapes with only flat faces': (c) => !c.flat && !c.curved, '3D shape': (c) => !c.flat, '2D shape': (c) => c.flat };
    R['shapes that stack'] = R['shape that stacks']; const ix = L.map((c, i) => (R[t] ? R[t](c) : !c.flat && same(t, c.name)) ? i : -1).filter((i) => i >= 0); H.ok(ix.length === (many ? 2 : 1), 'geo_solidpick: ' + t + ': the right number of right ones');
    const K = [...p.meta.keyPicture.matchAll(/data-key="1" x="([\d.]+)"/g)].map((m) => Math.round((+m[1] - 3) / 136)); H.ok(JSON.stringify(K) === JSON.stringify(ix), 'geo_solidpick: the key loops the right ones');
    const it = p.choices.items, O = ['1st', '2nd', '3rd', '4th'], i = many ? it.findIndex((x) => x === ix.map((k) => 'ABCD'[k]).join(' and ') || (/\(/.test(x) && O.every((o, k) => x.includes('(' + o + ')') === ix.includes(k)))) : ix[0]; return { answer: [it[i]], right: i, score: [p.tier] };
  },
  geo_facename(p, H) { const s = read(p.picture).name, a = { cube: 'square', cylinder: 'circle', cone: 'circle', 'rectangular prism': 'rectangle', 'triangular pyramid': 'triangle', 'hexagonal pyramid': 'hexagon', 'pentagonal pyramid': 'pentagon' }[s]; return Object.assign(pickItem(p, a), { score: [/cube|cyl/.test(s) ? 0 : /cone|rect/.test(s) ? 1 : 2] }); },
  geo_cubes(p, H) { const g = p.picture.split('data-cube="1"').slice(1), n = g.length; H.ok(uniq(g.map((x) => x.slice(0, 80))).length === n, 'geo_cubes: no cube is drawn twice'); return { answer: [String(n)], score: [n < 5 ? 0 : n < 8 ? 1 : 2] }; },
  geo_odd(p, H) {
    const L = cells(p.picture).map(read), k = L.map((c) => (c.flat ? '2 ' : '3 ') + c.name), d = L.map((c) => !!c.flat), by = (a) => { const o = a.map((x, i) => i).filter((i) => a.filter((y) => y === a[i]).length === 1); return o.length === 1 && a.length === 4 && uniq(a).length === 2 ? o[0] : -1; }; let i = by(k); if (i < 0) i = by(d);
    H.ok(i >= 0, 'geo_odd: one odd one'); const K = Math.round((+/data-key="1" x="([\d.]+)"/.exec(p.meta.keyPicture)[1] - 3) / 126); H.ok(K === i, 'geo_odd: the key loops it'); return { answer: [p.choices.items[i]], right: i, score: [p.tier] };
  }
};
const T = ['cube', 'sphere', 'cylinder', 'cone', 'pyramid', 'rectangular prism', 'shape that rolls', 'shape that stacks', 'shape with a curved surface', 'shape with only flat faces', '3D shape', '2D shape'];
const params = { geo_solid: [{}, { two: 1 }, { form: 'line' }, { form: 'list' }], geo_solidcount: [{}, { what: ['faces'] }, { what: ['edges'] }, { what: ['vertices'] }, { what: ['faces', 'vertices'] }, { build: 1 }], geo_solidyn: [{}, { w: 'faces' }, { w: 'vertices' }], geo_solidpick: T.map((t) => ({ t })).concat(T.map((t) => ({ t, all: 1 }))), geo_facename: [{}], geo_cubes: [{}], geo_odd: [{}, { d: 2 }, { d: 'm' }] };
// each box holds a different count; the runner's leak check reads the prompt's own claim as a leak only in geo_solidyn
const pages = [[[{ type: 'geo_solidcount', params: { grade: 'G2' } }, { type: 'geo_solid', params: { grade: 'G2' } }], { count: 8, level: 'mixed' }]];
module.exports = { strand: 'geometry3d', strandId: 'geometry', solve, params, pages, storyNoName: true, read };
