// Checker for lessons/regen/strands/geometry2d.js: every shape is measured from its drawn points.
//   node lessons/regen/strands_test.js 60 geometry2d
'use strict';
const { at, lines, dir, texts, near, pickItem, letter, choose } = require('./geometry_test.js').util;
const P = (s) => s.trim().split(/\s+/).map((q) => q.split(',').map(Number));
const polys = (svg) => [...String(svg).matchAll(/<polygon\b[^>]*points="([^"]+)"[^>]*>/g)].map((m) => P(m[1]));
const len = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
const ang = (p, i) => { const n = p.length, a = p[(i + n - 1) % n], b = p[i], c = p[(i + 1) % n]; let d = (Math.atan2(a[1] - b[1], a[0] - b[0]) - Math.atan2(c[1] - b[1], c[0] - b[0])) * 180 / Math.PI; d = Math.abs(d); return d > 180 ? 360 - d : d; };
function shape(p) {
  const n = p.length, L = p.map((q, i) => len(q, p[(i + 1) % n])), A = p.map((q, i) => ang(p, i)), M = Math.max(...L), eq = (a, b) => Math.abs(a - b) < M * 0.02, all = L.every((l) => eq(l, L[0])), alla = A.every((a) => near(a, A[0], 1.2));
  const d = p.map((q, i) => { const r = p[(i + 1) % n]; return (Math.atan2(r[1] - q[1], r[0] - q[0]) * 180 / Math.PI + 360) % 180; }), par = (i, j) => { const x = Math.abs(d[i] - d[j]); return x < 1.2 || x > 178.8; };
  const s = { n, L, A, equal: all, reg: all && alla, rights: A.filter((a) => near(a, 90, 1)).length, flat: d.some((x) => x < 0.6 || x > 179.4 || near(x, 90, 0.6)), par: 0, d };
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) if (par(i, j)) s.par++;
  if (n === 4) { const o = par(0, 2) + par(1, 3); s.square = all && s.rights === 4; s.rect = s.rights === 4; s.rhombus = all; s.para = o === 2; s.trap = o === 1; s.kite = !all && ((eq(L[0], L[1]) && eq(L[2], L[3])) || (eq(L[1], L[2]) && eq(L[3], L[0]))); s.name = s.square ? 'square' : s.rect ? 'rectangle' : all ? 'rhombus' : o === 2 ? 'parallelogram' : o === 1 ? 'trapezoid' : s.kite ? 'kite' : 'quadrilateral'; }
  else s.name = { 3: 'triangle', 5: 'pentagon', 6: 'hexagon', 7: 'heptagon', 8: 'octagon', 10: 'star', 12: 'cross' }[n];
  s.lines = 0; const c = [p.reduce((a, q) => a + q[0], 0) / n, p.reduce((a, q) => a + q[1], 0) / n];
  const seen = [];   // a line of symmetry passes through the middle and a vertex or the middle of a side
  p.concat(p.map((q, i) => [(q[0] + p[(i + 1) % n][0]) / 2, (q[1] + p[(i + 1) % n][1]) / 2])).forEach((q) => { const g = len(q, c); if (g < M * 0.05) return; const u = [(q[0] - c[0]) / g, (q[1] - c[1]) / g]; if (!seen.some((v) => Math.abs(u[0] * v[1] - u[1] * v[0]) < 0.03) && mirrors(p, c, u, 0.02 * M)) seen.push(u); });
  s.lines = seen.length;
  return s;
}
const mirrors = (p, c, u, e) => p.every((q) => { const x = q[0] - c[0], y = q[1] - c[1], d = x * u[0] + y * u[1], m = [c[0] + 2 * d * u[0] - x, c[1] + 2 * d * u[1] - y]; return p.some((z) => len(z, m) < e); });
function cells(svg) { const out = [], s = String(svg), re = /<g data-cell="(\d+)"[^>]*>/g; let m, ix = []; while ((m = re.exec(s))) ix.push(m.index + m[0].length); ix.forEach((a, i) => out.push(s.slice(a, i + 1 < ix.length ? ix[i + 1] : s.length))); return out; }
const N = { triangle: 3, square: 4, rectangle: 4, pentagon: 5, hexagon: 6, octagon: 8 };
// what a cell shows
function look(H, b) {
  const pg = polys(b), arms = lines(b, 'arm'), l = lines(b, 'l');
  if (arms.length) { const x = dir(arms[0]), y = dir(arms[1]), d = ((y - x) + 360) % 360; return { a: near(d, 90, 1.5) ? 'right' : d < 90 ? 'acute' : d < 180 ? 'obtuse' : 'reflex', flat: near(x % 90, 0, 1) }; }
  if (/<circle[^>]*stroke/.test(b)) return { name: 'circle', n: 0 }; if (/<ellipse/.test(b)) return { name: 'oval', n: 0 }; if (/<path/.test(b)) return { name: 'half', n: 0 }; if (/<polyline/.test(b)) return { name: 'open', n: 0 };
  const dots = (b.match(/<circle/g) || []).length;
  if (dots || (pg.length && pg.every((q) => q.length === 3) && /<line/.test(b))) { const h = pg.length; const m = /<line[^>]*>/.exec(b)[0], d = dir({ x1: +at(m, 'x1'), y1: +at(m, 'y1'), x2: +at(m, 'x2'), y2: +at(m, 'y2') }) % 180, t = Math.min(d, 180 - d); return { l: ['line segment', 'ray', 'line'][h], sl: t < 1 ? 0 : t < 45 ? 1 : 2 }; }
  if (l.length === 1) { const d = dir(l[0]) % 180; return { dir: near(d, 0) || near(d, 180) ? 'horizontal' : near(d, 90) ? 'vertical' : 'diagonal' }; }
  if (l.length === 2) { const x = Math.abs(dir(l[0]) - dir(l[1])) % 180, d = Math.min(x, 180 - x); return { pair: d < 1.5 ? 'parallel' : near(d, 90, 1.5) ? 'perpendicular' : 'none', flat: near(dir(l[0]) % 90, 0, 1) }; }
  return Object.assign(shape(pg[0]), { ok: 1 });
}
const NUM = /shapes? with (\d) (?:sides|vertices)/;
function fits(t, c) {
  const m = NUM.exec(t); if (m) return c.n === +m[1];
  t = t.replace(/uses$/, 'us').replace(/([^su])s$/, '$1').replace(/^pairs/, 'pair').replace(/^shapes/, 'shape');
  const F = { rectangle: () => c.rect && !c.square, square: () => c.square, quadrilateral: () => c.n === 4, polygon: () => c.n > 2, 'regular polygon': () => c.reg, 'right triangle': () => c.n === 3 && c.rights === 1, 'acute angle': () => c.a === 'acute', 'right angle': () => c.a === 'right', 'obtuse angle': () => c.a === 'obtuse', line: () => c.l === 'line', ray: () => c.l === 'ray', 'line segment': () => c.l === 'line segment',
    'horizontal line': () => c.dir === 'horizontal', 'vertical line': () => c.dir === 'vertical', 'diagonal line': () => c.dir === 'diagonal', 'pair of parallel line': () => c.pair === 'parallel', 'pair of perpendicular line': () => c.pair === 'perpendicular', 'shape with a line of symmetry': () => c.lines > 0, 'shape with parallel side': () => c.par > 0, 'shape with a right angle': () => c.rights > 0, 'shape with parallel sides': () => c.par > 0 };
  return !!(F[t] ? F[t]() : c.name === t);
}
// turned or not, usual or not; null when the picture cannot tell (a circle)
const lev = (s, tier) => s.flat && !(s.L && Math.max(...s.L) / Math.min(...s.L) > 3) && (s.reg || s.lines) ? 0 : s.reg && !(s.square && near(s.d[0] % 90, 45, 1)) ? 1 : tier;
const solve = {
  geo_sides(p, H) {
    const s = shape(polys(p.picture)[0]);
    if (/right/.test(p.prompt)) return { answer: [String(s.rights)], score: [!s.flat ? 2 : s.rights === 4 ? 0 : 1] };
    H.ok(new RegExp(/both|sides and/.test(p.prompt) ? 'sides' : p.frame.replace('[] ', '')).test(p.prompt), 'geo_sides: the box asks for what the words say');
    return { answer: /and/.test(p.prompt) ? [String(s.n), String(s.n)] : [String(s.n)], score: [s.n === 3 ? 0 : s.n === 4 ? 1 : s.n < 7 ? 2 : s.n < 9 ? 3 : 4] };
  },
  geo_name(p, H) {
    const c = look(H, p.picture), g1 = c.n >= 5 ? (c.reg ? 1 : 2) : 0, lvl = p.choices && p.choices.items.some((x) => /pent|hexa|octa/.test(x)) || c.n > 4 ? g1 : /rhom|trap|para|kite/.test(c.name) && c.flat || c.name === 'kite' || c.name === 'rhombus' && p.tier < 2 ? 1 : c.n ? p.tier : p.tier;
    if (p.line) return { answer: [c.name], value: (a) => a === c.name, score: [p.tier === lvl || c.n < 5 ? p.tier : -9] };
    H.ok(p.choices.items.filter((x) => x === c.name).length === 1, 'geo_name: the right name is one of the choices'); return Object.assign(choose(p, c.name), { score: [c.n > 4 ? g1 : p.tier] });
  },
  geo_yn(p, H) { const s = shape(polys(p.picture)[0]), c = /it is an? (\w+)\./.exec(p.prompt)[1], yes = N[c] === s.n && (s.n !== 4 || c === s.name); return { answer: [String(s.n)], right: yes ? 0 : 1, score: [s.n < 5 ? 0 : s.reg ? 1 : 2] }; },
  geo_pick(p, H) {
    const t = /Circle (?:all )?the (.*)\.$/.exec(p.prompt)[1], L = cells(p.picture).map((b) => look(H, b)), right = L.map((c, i) => fits(t, c) ? i : -1).filter((i) => i >= 0), nm = right.map((i) => 'ABCDEF'[i]), many = /all the/.test(p.prompt);
    H.ok(right.length === (many ? 2 : 1), 'geo_pick: ' + t + ': the right number of right ones');
    const K = [...p.meta.keyPicture.matchAll(/data-key="1" x="([\d.]+)"/g)].map((m) => Math.round((+m[1] - 3) / 136)); H.ok(JSON.stringify(K) === JSON.stringify(right), 'geo_pick: ' + t + ': the key loops the right ones');
    const it = p.choices.items, ORD = ['1st', '2nd', '3rd', '4th', '5th', '6th'], i = many ? it.findIndex((x) => x === nm.join(' and ') || (/\(/.test(x) && ORD.every((o, k) => x.includes('(' + o + ')') === right.includes(k)))) : right[0];
    if (!many && !/^[A-F]$/.test(it[0])) H.ok(it[i].startsWith('the '), 'geo_pick: named by its place');
    return { answer: [it[i]], right: i, score: [p.tier] };
  },
  geo_tri(p, H) {
    const s = texts(p.picture).map((t) => parseInt(t.t, 10)), Q = shape(polys(p.picture)[0]), u = new Set(s).size, k = Math.max(...Q.L) / Math.max(...s);
    H.ok(s.every((x, i) => Math.abs(Q.L[i] / k - x) < 0.15), 'geo_tri: the sides are drawn to their lengths'); const v = [...new Set(s)].sort((a, b) => a - b), df = u === 1 ? null : Math.min(...v.slice(1).map((x, i) => x - v[i]));
    const nm = { 1: 'equilateral', 2: 'isosceles', 3: 'scalene' }[u]; return Object.assign(choose(p, nm), { score: [df == null || p.tier === 0 && u === 3 ? p.tier : /data-tick/.test(p.picture) ? 0 : df > 1 ? 1 : 2] });
  },
  geo_sym(p, H) {
    const Q = polys(p.picture)[0], m = lines(p.picture, 'm')[0], a = dir(m) * Math.PI / 180, yes = mirrors(Q, [(m.x1 + m.x2) / 2, (m.y1 + m.y2) / 2], [Math.cos(a), -Math.sin(a)], 3), d = dir(m) % 180;
    return Object.assign(pickItem(p, yes ? 'Yes' : 'No'), { score: [near(d, 90) ? 0 : near(d, 0) || near(d, 180) ? 1 : 2] });
  },
  geo_symcount(p, H) { const s = shape(polys(p.picture)[0]), k = lines(p.meta.keyPicture, 'm').length; H.ok(k === s.lines, 'geo_symcount: the key draws every line'); return { answer: [String(s.lines)], score: [s.lines < 2 ? 0 : s.lines < 4 ? 1 : 2] }; },
  geo_symdraw(p, H) {
    const R = (svg, k) => [...svg.matchAll(new RegExp('<rect data-sq="' + k + '" x="(\\d+)" y="(\\d+)"', 'g'))].map((m) => [+m[1], +m[2]]), g = R(p.meta.keyPicture, 1), k = R(p.meta.keyPicture, 2), m = lines(p.picture, 'm')[0], v = m.x1 === m.x2;
    H.ok(g.length === k.length && g.every((q) => k.some((z) => v ? z[1] === q[1] && z[0] + 34 + q[0] === 2 * m.x1 : z[0] === q[0] && z[1] + 34 + q[1] === 2 * m.y1)) && !R(p.picture, 2).length, 'geo_symdraw: every square has its partner in the key only'); return { answer: [], key: 'shade ' + g.length + ' more squares', score: [g.length] };
  },
  geo_regular(p, H) { const s = shape(polys(p.picture)[0]); return Object.assign(pickItem(p, s.reg ? 'regular' : 'irregular'), { score: [!s.flat && (s.square || s.rect || s.rhombus) ? 2 : s.reg && s.flat && p.tier === 0 ? 0 : p.tier] }); },
  geo_perim(p, H) { const m = /^A (?:regular )?(\w+) has sides of (\d+) cm/.exec(p.prompt), s = shape(polys(p.picture)[0]), n = N[m[1]]; H.ok(s.n === n && s.reg, 'geo_perim: the polygon is drawn regular'); return { answer: [String(n * m[2])], score: [n < 5 ? 0 : n * m[2] < 55 ? 1 : 2] }; },
  geo_quadtf(p) {
    const m = /All (\w+) are (\w+)\./.exec(p.prompt), F = { squares: 15, rectangles: 11, rhombuses: 7, parallelograms: 3, trapezoids: 17, quadrilaterals: 1, triangles: 64 };   // bits: 1 four sides, 2 two pairs parallel, 4 equal sides, 8 right angles
    const t = (F[m[1]] & F[m[2]]) === F[m[2]], b = m[1] + m[2]; return Object.assign(pickItem(p, t ? 'True' : 'False'), { score: [/triangles/.test(b) || /quadrilaterals$/.test(b) ? 0 : /squares/.test(b) && !/paral/.test(b) ? 1 : 2] });
  },
  geo_compose(p, H) {
    const J = (k) => [...p.meta.keyPicture.matchAll(new RegExp('<polygon points="([^"]+)"[^>]*data-' + k + '="\\d"', 'g'))].map((m) => P(m[1])); let nm, lv;
    if (/data-half/.test(p.picture)) { nm = 'circle'; lv = 0; H.ok(/data-half="l"/.test(p.picture) && /data-half="r"/.test(p.picture), 'geo_compose: a left and a right half'); }
    else {   // the outline of the 2 joined pieces: drop the shared side, then the straight corners
      const j = J('join'), a = j[0], same = (x, y) => len(x, y) < 0.6; let b = j[1], out = null; const area = (q) => q.reduce((s, z, i) => s + z[0] * q[(i + 1) % q.length][1] - q[(i + 1) % q.length][0] * z[1], 0); if (area(a) * area(b) < 0) b = b.slice().reverse();
      a.forEach((x, i) => b.forEach((y, k) => { if (same(x, b[(k + 1) % b.length]) && same(a[(i + 1) % a.length], y)) { out = []; for (let t = 1; t <= a.length; t++) out.push(a[(i + t) % a.length]); for (let t = 2; t < b.length; t++) out.push(b[(k + t) % b.length]); } }));
      H.ok(!!out, 'geo_compose: the pieces share a whole side'); let q = out.filter((z, i) => ang(out, i) < 178.5); nm = shape(q).name; if (nm === 'square' && q.length !== 4) nm = '?';
      lv = shape(a).n === 3 ? (shape(a).reg ? 2 : 1) : shape(a).name === 'trapezoid' ? 2 : 0; const c = J('piece'), z = polys(p.picture); H.ok(z.length === 2 && z.every((x, i) => shape(x).name === shape(j[i]).name && near(shape(x).L[0], shape(j[i]).L[0], 0.5)), 'geo_compose: the same 2 pieces on the student page');
    }
    return Object.assign(pickItem(p, nm), { score: [lv] });
  },
  geo_tiles(p, H) { const t = polys(p.picture); const w = /Count the (\w+)s in/.exec(p.prompt)[1]; H.ok(t.every((q) => shape(q).name === w), 'geo_tiles: every tile is a ' + w); return { answer: [String(t.length)], score: [t.length < 4 ? 0 : t.length < 7 ? 1 : 2] }; },
  geo_grid(p, H) { const m = /data-ans="1" x="(\d+)" y="(\d+)" width="(\d+)" height="(\d+)"/.exec(p.meta.keyPicture), w = m[3] / 32, h = m[4] / 32, q = p.prompt.match(/\d+/g).map(Number); H.ok(q[0] === w && (q[1] || w) === h && +m[1] + +m[3] <= 356 && +m[2] + +m[4] <= 228, 'geo_grid: the key fits the words and the paper'); return { answer: [], key: w === h ? 'a square, ' + w + ' by ' + w : 'a rectangle, ' + w + ' by ' + h, score: [q.length === 1 ? (p.tier) : w < 5 ? 0 : w < 7 ? 1 : 2] }; }
};
const T = ['circle', 'triangle', 'square', 'rectangle', 'pentagon', 'hexagon', 'octagon', 'rhombus', 'shape with 3 sides', 'shape with 4 sides', 'shape with 5 sides', 'shape with 6 sides', 'shape with 4 vertices', 'shape with 5 vertices', 'shape with 6 vertices', 'quadrilateral', 'polygon', 'regular polygon', 'right triangle', 'acute angle', 'right angle', 'obtuse angle', 'line', 'ray', 'line segment', 'horizontal line', 'vertical line', 'diagonal line', 'pair of parallel lines', 'pair of perpendicular lines', 'shape with a line of symmetry', 'shape with parallel sides', 'shape with a right angle'];
const ONE = ['line', 'ray', 'line segment', 'horizontal line', 'vertical line', 'diagonal line'];
const params = {
  geo_sides: [{}, { what: 'vertices' }, { what: 'corners' }, { what: 'both' }, { what: 'right' }], geo_name: [{}, { two: 1 }, { set: 'k' }, { set: 'quad' }, { form: 'line' }, { form: 'list' }], geo_yn: [{}, { w: 'vertices' }],
  geo_pick: T.map((t) => ({ t })).concat(T.filter((t) => ONE.indexOf(t) < 0).map((t) => ({ t, all: 1, grades: ['PK', 'K', 'G2', 'G4'] }))), geo_tri: [{}], geo_sym: [{}], geo_symcount: [{}], geo_symdraw: [{}], geo_regular: [{}], geo_perim: [{}], geo_quadtf: [{}], geo_compose: [{}], geo_tiles: [{}, { s: 'triangle' }], geo_grid: [{}, { k: 'square' }]
};
const pages = [[[{ type: 'geo_sides', params: { grade: 'G1' } }, { type: 'geo_name', params: { grade: 'G1' } }], { count: 8, level: 'mixed' }]];
module.exports = { strand: 'geometry2d', strandId: 'geometry', solve, params, pages, storyNoName: true, util2: { P, polys, shape, cells, look, len } };
