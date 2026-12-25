/* Word cards: the flat pictures (Tim, 25 Dec). One scene a word: {dur, draw(t) -> SVG inside a 640 x 400 view}; draw(dur) is the
   picture at rest and, with PAPER for the solid shapes, the 2-D picture that prints. Used by wordcards.js and wordwall.html. */
(function () {
'use strict';
if (window.AwsajWordPics) return;
const W = 640, H = 400;
const C = { ink: '#1d2a3a', red: '#d62839', blue: '#a9d2f5', blue2: '#7db8ea', gold: '#ffd66b', green: '#bfe3b4', lilac: '#d9ccf3', pale: '#eef2f6', grey: '#9aa5b1' };
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const ez = (t, a, b) => { const u = cl((t - a) / (b - a)); return u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2; };
const lerp = (a, b, u) => a + (b - a) * u;
const r = v => Math.round(v * 100) / 100, D = Math.PI / 180;
const pts = p => p.map(q => r(q[0]) + ',' + r(q[1])).join(' ');
const poly = (p, fill = C.blue, o = {}) => `<polygon points="${pts(p)}" fill="${fill}" stroke="${o.s || C.ink}" stroke-width="${o.w || 5}" stroke-linejoin="round"${o.d ? ` stroke-dasharray="${o.d}"` : ''}${o.o != null ? ` opacity="${r(o.o)}"` : ''}/>`;
const line = (a, b, s = C.ink, w = 5, o = {}) => `<line x1="${r(a[0])}" y1="${r(a[1])}" x2="${r(b[0])}" y2="${r(b[1])}" stroke="${s}" stroke-width="${w}" stroke-linecap="round"${o.d ? ` stroke-dasharray="${o.d}"` : ''}${o.o != null ? ` opacity="${r(o.o)}"` : ''}/>`;
const circ = (x, y, R, fill = C.blue, o = {}) => `<circle cx="${r(x)}" cy="${r(y)}" r="${r(R)}" fill="${fill}" stroke="${o.s || C.ink}" stroke-width="${o.w == null ? 5 : o.w}"${o.d ? ` stroke-dasharray="${o.d}"` : ''}${o.o != null ? ` opacity="${r(o.o)}"` : ''}/>`;
const text = (x, y, s, size = 30, fill = C.ink, o = {}) => `<text x="${r(x)}" y="${r(y)}" font-family="Lexend,sans-serif" font-weight="700" font-size="${size}" fill="${fill}" text-anchor="middle" dominant-baseline="central"${o.o != null ? ` opacity="${r(o.o)}"` : ''}>${s}</text>`;
const G = (s, o = {}) => `<g${o.o != null ? ` opacity="${r(o.o)}"` : ''}${o.t ? ` transform="${o.t}"` : ''}>${s}</g>`;
const badge = (x, y, n, u) => u <= 0 ? '' : G(circ(0, 0, 21, '#fff', { s: C.red, w: 4 }) + text(0, 1.5, n, 25, C.red), { t: `translate(${x} ${y}) scale(${r(u)})` });
const mv = (p, dx, dy, s = 1) => p.map(q => [q[0] * s + dx, q[1] * s + dy]);
const mix = (a, b, u) => [lerp(a[0], b[0], u), lerp(a[1], b[1], u)];
// an arc with an arrowhead. a0 to a1 in clock degrees (0 = up, clockwise is positive)
function arc(cx, cy, R, a0, a1, s = C.red, w = 10) {
  const at = (a, q = R) => [cx + q * Math.sin(a * D), cy - q * Math.cos(a * D)], dir = a1 > a0 ? 1 : -1;
  if (Math.abs(a1 - a0) < 16) return '';
  const back = a1 - dir * (22 / R) / D, A = at(a0), B = at(back), big = Math.abs(back - a0) > 180 ? 1 : 0;
  return `<path d="M${pts([A])}A${R} ${R} 0 ${big} ${dir > 0 ? 1 : 0} ${pts([B])}" fill="none" stroke="${s}" stroke-width="${w}" stroke-linecap="butt"/><polygon points="${pts([at(a1 + dir * 2), at(back, R + 19), at(back, R - 19)])}" fill="${s}"/>`;
}
const arrow = (a, b, u = 1) => { const e = [lerp(a[0], b[0], u), b[1]]; return u <= .05 ? '' : line(a, [e[0] - 16, e[1]], C.ink, 7) + `<polygon points="${pts([[e[0] + 4, e[1]], [e[0] - 20, e[1] - 15], [e[0] - 20, e[1] + 15]])}" fill="${C.ink}"/>`; };
const tick = (x, y, u) => u <= 0 ? '' : G('<path d="M-17 2L-5 15L19 -14" fill="none" stroke="#1E7B34" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>', { t: `translate(${x} ${y}) scale(${r(u)})` });
const cross = (x, y, u) => u <= 0 ? '' : G(line([-14, -14], [14, 14], C.red, 9) + line([14, -14], [-14, 14], C.red, 9), { t: `translate(${x} ${y}) scale(${r(u)})` });
const box = (x, y, w, h, o = {}) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="22" fill="${o.f || '#fff'}" stroke="${o.s || C.ink}" stroke-width="${o.w || 4}"${o.o != null ? ` opacity="${r(o.o)}"` : ''}/>`;

const TRI = [[320, 36], [496, 318], [144, 318]];
const out = (i, d = 40) => { const a = TRI[i], b = TRI[(i + 1) % 3], m = mix(a, b, .5), c = [320, 224], L = Math.hypot(m[0] - c[0], m[1] - c[1]); return [m[0] + (m[0] - c[0]) / L * d, m[1] + (m[1] - c[1]) / L * d]; };
const tri = (s = 1) => [[0, -62 * s], [66 * s, 50 * s], [-66 * s, 50 * s]];
const sq = (s = 1) => [[-52 * s, -52 * s], [52 * s, -52 * s], [52 * s, 52 * s], [-52 * s, 52 * s]];
const rect = (s = 1) => [[-72 * s, -40 * s], [72 * s, -40 * s], [72 * s, 40 * s], [-72 * s, 40 * s]];
const trap = (s = 1) => [[-42 * s, -44 * s], [42 * s, -44 * s], [76 * s, 44 * s], [-76 * s, 44 * s]];
const kite = (s = 1) => [[0, -64 * s], [50 * s, 0], [0, 64 * s], [-50 * s, 0]];
const rtri = (s = 1) => [[-50 * s, -56 * s], [58 * s, 50 * s], [-50 * s, 50 * s]];
const perim = p => p.reduce((n, q, i) => n + Math.hypot(q[0] - p[(i + 1) % p.length][0], q[1] - p[(i + 1) % p.length][1]), 0);
const drawn = (p, fill, u) => { const L = perim(p); return `<polygon points="${pts(p)}" fill="${fill}" fill-opacity="${r(cl(u * 2 - 1))}" stroke="${C.ink}" stroke-width="6" stroke-linejoin="round" stroke-dasharray="${u >= 1 ? 'none' : r(L * cl(u * 1.6)) + ' ' + r(L + 9)}"/>`; };

function clock(t, dir) {
  const cx = 320, cy = 206, R = 134; let s = circ(cx, cy, R, '#fff', { w: 6 });
  for (let i = 0; i < 60; i++) { const a = i * 6 * D, l = i % 5 ? 6 : 12; s += line([cx + (R - 8) * Math.sin(a), cy - (R - 8) * Math.cos(a)], [cx + (R - 8 - l) * Math.sin(a), cy - (R - 8 - l) * Math.cos(a)], C.ink, i % 5 ? 1.6 : 3.6); }
  for (let h = 1; h <= 12; h++) s += text(cx + 98 * Math.sin(h * 30 * D), cy - 98 * Math.cos(h * 30 * D) + 1, h, 23);
  const a = dir * 120 * ez(t, .5, 3.1), hand = (k, col, w) => line([cx, cy], [cx + 72 * Math.sin(k * D), cy - 72 * Math.cos(k * D)], col, w);
  s += hand(0, '#c6ced6', 8) + hand(a, C.ink, 10) + circ(cx, cy, 10, C.ink, { w: 0 }) + arc(cx, cy, R + 27, 0, a);
  return s;
}
const JOIN = { a: [[-70, -70], [70, 70], [-70, 70]], b: [[-70, -70], [70, -70], [70, 70]] };

const FLAT = {
  side: { dur: 4.4, draw(t) {
    let s = poly(TRI, C.blue, { w: 6 }); const back = 1 - ez(t, 3.6, 4.2);
    for (let i = 0; i < 3; i++) { const u = ez(t, .4 + i, 1 + i), k = i === 0 ? u : u * back; if (k > 0) { const a = TRI[i], b = TRI[(i + 1) % 3]; s += line(a, mix(a, b, u), C.red, 14, { o: i ? back : 1 }) + badge(...out(i), i + 1, ez(t, .8 + i, 1.2 + i) * back); } }
    return s; } },
  vertex: { dur: 4.4, draw(t) {   // left half only: the cube is the other half
    const T = [[168, 84], [286, 300], [50, 300]], O = [[168, 40], [306, 340], [30, 340]]; let s = poly(T, C.blue, { w: 6 }); const back = 1 - ez(t, 3.6, 4.2);
    for (let i = 0; i < 3; i++) { const u = ez(t, .4 + i * .9, .9 + i * .9) * (i ? back : 1); s += u > 0 ? circ(...T[i], 15 * u, C.red, { w: 0 }) : ''; s += badge(...O[i], i + 1, ez(t, .7 + i * .9, 1.1 + i * .9) * back); }
    return s; } },
  shape2d: { dur: 3.4, draw(t) {
    const u = i => ez(t, .2 + i * .8, 1.6 + i * .8), a = u(0), L = 2 * Math.PI * 82;
    return `<circle cx="112" cy="206" r="82" fill="${C.gold}" fill-opacity="${r(cl(a * 2 - 1))}" stroke="${C.ink}" stroke-width="6" transform="rotate(-90 112 206)" stroke-dasharray="${a >= 1 ? 'none' : r(L * cl(a * 1.6)) + ' 999'}"/>`
      + drawn([[320, 122], [412, 286], [228, 286]], C.blue, u(1)) + drawn([[448, 126], [608, 126], [608, 286], [448, 286]], C.green, u(2)); } },
  straight: { dur: 3.2, draw(t) {
    const u = ez(t, .2, 1.5), v = ez(t, 1.6, 2.8);
    return line([90, 128], [lerp(90, 474, u), 128], C.red, 14) + circ(90, 128, 13, C.ink, { w: 0 }) + circ(474, 128, 13, C.ink, { w: 0 }) + tick(556, 128, ez(t, 1.4, 1.8))
      + G(`<path d="M90 290C170 190 240 210 285 285S420 372 474 280" fill="none" stroke="${C.grey}" stroke-width="12" stroke-linecap="round" pathLength="100" stroke-dasharray="${v >= 1 ? 'none' : r(v * 100) + ' 200'}"/>` + circ(90, 290, 13, C.grey, { w: 0 }) + circ(474, 280, 13, C.grey, { w: 0 }), { o: ez(t, 1.4, 1.7) }) + cross(556, 284, ez(t, 2.7, 3.1)); } },
  sort: { dur: 5, draw(t) {
    let s = G(box(20, 74, 290, 306) + box(330, 74, 290, 306) + text(165, 38, '3 sides', 34) + text(475, 38, '4 sides', 34), { o: ez(t, .4, 1) });
    const it = [[tri(1), C.gold, 100, 140, 100, 158], [sq(.9), C.blue, 320, 140, 405, 150], [rtri(1), C.gold, 540, 140, 232, 166], [rect(.9), C.blue, 100, 300, 542, 156], [tri(.95), C.gold, 320, 300, 165, 306], [trap(1), C.blue, 540, 300, 475, 304]];
    it.forEach((q, i) => { const u = ez(t, 1.1 + i * .55, 1.9 + i * .55); s += poly(mv(q[0], lerp(q[2], q[4], u), lerp(q[3], q[5], u) - 26 * Math.sin(Math.PI * u)), q[1]); });
    return s; } },
  group: { dur: 3.2, draw(t) {
    const u = ez(t, .7, 2.3), dim = 1 - .55 * ez(t, 2.2, 2.9);
    return poly(mv(tri(1.05), 130, 130), C.gold) + poly(mv(rtri(1.05), 280, 132), C.gold) + poly(mv(tri(1.2), 205, 286), C.gold)
      + G(circ(540, 118, 54, C.pale) + poly(mv(sq(.95), 540, 288), C.pale), { o: dim })
      + `<ellipse cx="206" cy="206" rx="186" ry="184" fill="none" stroke="${C.red}" stroke-width="10" pathLength="100" stroke-linecap="round" stroke-dasharray="${u >= 1 ? 'none' : r(u * 100) + ' 200'}"/>`; } },
  rule: { dur: 5, draw(t) {
    const a = ez(t, 1.5, 2.5), b = ez(t, 3, 3.7) - ez(t, 4, 4.7), lab = ez(t, .3, 1);
    return box(24, 84, 392, 296) + G(`<rect x="70" y="12" width="300" height="58" rx="14" fill="#fff" stroke="${C.red}" stroke-width="6"/>` + text(220, 42, 'Rule: 4 sides', 33, C.red), { o: lab })
      + poly(mv(sq(1), 112, 168), C.blue) + poly(mv(trap(1), 296, 166), C.blue) + poly(mv(kite(.98), 118, 306), C.blue)
      + poly(mv(rect(1), lerp(536, 296, a), lerp(150, 306, a)), C.blue)
      + poly(mv(tri(1), 536 - 96 * b, 292), C.gold) + cross(604, 206, ez(t, 4, 4.4)); } },
  odd: { dur: 3.4, draw(t) {
    const u = ez(t, .8, 1.7), v = ez(t, 1.8, 2.8);
    return poly(mv(sq(1.12), 104, 114), C.blue) + poly(mv(rect(1.12), 312, 114), C.blue) + poly(mv(trap(1.12), 180, 292), C.blue)
      + poly(mv(tri(1.25), lerp(400, 498, u), lerp(292, 234, u)), C.gold)
      + (v > 0 ? `<circle cx="498" cy="232" r="112" fill="none" stroke="${C.red}" stroke-width="10" pathLength="100" stroke-linecap="round" transform="rotate(-90 498 232)" stroke-dasharray="${v >= 1 ? 'none' : r(v * 100) + ' 200'}"/>` : ''); } },
  compose: { dur: 3.6, draw(t) {
    const u = ez(t, 1.1, 2.6), f = ez(t, .5, .9);
    return poly(mv(JOIN.a, 116, 236), C.gold) + poly(mv(JOIN.b, 176, 164), C.blue) + arrow([282, 200], [372, 200], ez(t, .5, 1.3))
      + (f > 0 ? G(poly(mv(JOIN.a, lerp(116, 500, u), lerp(236, 200, u), lerp(1, 1.4, u)), C.gold) + poly(mv(JOIN.b, lerp(176, 500, u), lerp(164, 200, u), lerp(1, 1.4, u)), C.blue)) : ''); } },
  composite: { dur: 3.4, draw(t) {
    const g = 1 - ez(t, .8, 2), v = ez(t, 2.1, 3);
    const S = [[226, 176], [414, 176], [414, 364], [226, 364]], T = [[320, 40], [414, 176], [226, 176]], O = [[320, 40], [414, 176], [414, 364], [226, 364], [226, 176]], L = perim(O);
    return poly(mv(S, -120 * g, 0), C.blue) + poly(mv(T, 130 * g, 60 * g), C.gold) + (v > 0 ? `<polygon points="${pts(O)}" fill="none" stroke="${C.red}" stroke-width="10" stroke-linejoin="round" stroke-dasharray="${v >= 1 ? 'none' : r(L * v) + ' 9999'}"/>` : ''); } },
  half: { dur: 3.4, draw(t) {
    const u = ez(t, .3, 1.1), g = 20 * ez(t, 1.4, 2.4), f = ez(t, 2.2, 2.9);
    const top = `<path d="M176 ${206 - g}A144 144 0 0 1 464 ${206 - g}Z" fill="${C.gold}" stroke="${f > .5 ? C.red : C.ink}" stroke-width="${lerp(6, 9, f)}" stroke-linejoin="round"/>`;
    return `<path d="M176 ${206 + g}A144 144 0 0 0 464 ${206 + g}Z" fill="${C.gold}" fill-opacity="${r(1 - f * .8)}" stroke="${C.ink}" stroke-opacity="${r(1 - f * .6)}" stroke-width="6" stroke-linejoin="round"/>` + top
      + (g < .01 ? `<line x1="176" y1="206" x2="464" y2="206" stroke="${C.gold}" stroke-width="7"/>` + `<path d="M176 206A144 144 0 0 1 176 206" />` + line([176, 206], [lerp(176, 464, u), 206], u > 0 ? C.ink : C.gold, 6) : ''); } },
  turn: { dur: 3.4, draw(t) {
    const a = 90 * ez(t, .6, 2.6), A = [[-26, 92], [-26, -20], [-60, -20], [0, -112], [60, -20], [26, -20], [26, 92]];
    const at = (k, f, o) => G(poly(A, f, o), { t: `translate(320 212) rotate(${r(k)})` });
    return at(0, '#fff', { s: '#b4bec8', d: '12 11', w: 4 }) + at(a, C.blue, { w: 6 }) + circ(320, 212, 13, C.red, { w: 0 }) + arc(320, 212, 150, 0, a); } },
  cw: { dur: 3.3, draw: t => clock(t, 1) },
  ccw: { dur: 3.3, draw: t => clock(t, -1) },
};

// ---- flat 2D versions of the solid pictures, for paper. Same view as the moving models.
const yaw = -32 * D, pit = 22 * D;
const pr = (cx, cy, S) => ([x, y, z]) => { const x1 = x * Math.cos(yaw) + z * Math.sin(yaw), z1 = -x * Math.sin(yaw) + z * Math.cos(yaw); return [cx + S * x1, cy - S * (y * Math.cos(pit) - z1 * Math.sin(pit))]; };
function box3(cx, cy, S, w, h, d, f = {}) {   // front, top and right faces show; the 3 edges at the back are dashed
  const P = pr(cx, cy, S), v = (a, b, c) => P([a * w / 2, b * h / 2, c * d / 2]), back = v(-1, -1, -1), dash = { d: '9 9' };
  const s = poly([v(-1, -1, 1), v(1, -1, 1), v(1, 1, 1), v(-1, 1, 1)], f.front || C.blue) + poly([v(-1, 1, 1), v(1, 1, 1), v(1, 1, -1), v(-1, 1, -1)], f.top || '#d3e8fa')
    + poly([v(1, -1, 1), v(1, 1, 1), v(1, 1, -1), v(1, -1, -1)], f.side || C.blue2);
  return { s: s + [v(-1, -1, 1), v(1, -1, -1), v(-1, 1, -1)].map(q => line(back, q, '#5f7488', 3, dash)).join(''), v };
}
const cyl = (cx, cy, R, h, o = {}) => { const e = R * .36; return `<path d="M${cx - R} ${cy - h / 2}V${cy + h / 2}A${R} ${e} 0 0 0 ${cx + R} ${cy + h / 2}V${cy - h / 2}" fill="${o.side || C.blue}" stroke="${C.ink}" stroke-width="5" stroke-linejoin="round"/><path d="M${cx - R} ${cy + h / 2}A${R} ${e} 0 0 1 ${cx + R} ${cy + h / 2}" fill="none" stroke="${C.grey}" stroke-width="3.5" stroke-dasharray="9 9"/><ellipse cx="${cx}" cy="${cy - h / 2}" rx="${R}" ry="${e}" fill="${o.top || '#d3e8fa'}" stroke="${o.ts || C.ink}" stroke-width="${o.tw || 5}"/>`; };
const PAPER = {
  vertex: () => { const b = box3(478, 206, 172, 1, 1, 1); return FLAT.vertex.draw(9) + b.s + circ(...b.v(1, 1, 1), 15, C.red, { w: 0 }); },
  face: () => box3(320, 206, 238, 1, 1, 1, { front: C.gold }).s,
  edge: () => { const b = box3(320, 206, 238, 1, 1, 1, {}); return b.s + line(b.v(1, 1, 1), b.v(1, -1, 1), C.red, 15); },
  flat: () => cyl(320, 212, 118, 200, { top: C.gold, ts: C.red, tw: 8 }),
  curved: () => cyl(320, 212, 118, 200, { side: C.gold, top: '#fff' }),
  shape3d: () => box3(120, 208, 136, 1, 1, 1).s + cyl(330, 208, 66, 150, { side: C.green, top: '#e3f4de' }) + circ(524, 208, 88, C.gold) + `<ellipse cx="524" cy="208" rx="88" ry="27" fill="none" stroke="${C.grey}" stroke-width="3.5" stroke-dasharray="9 9"/>`,
  solid: () => poly([[66, 128], [214, 128], [214, 276], [66, 276]], '#fff', { s: '#8995a1' }) + arrow([252, 200], [340, 200]) + box3(490, 196, 170, 1, 1, 1, { front: C.gold, top: '#ffe9ad', side: '#f0bd45' }).s + text(140, 352, 'flat', 30, '#6b7682') + text(490, 352, 'solid', 32, C.red),
};
const paper = id => (PAPER[id] ? PAPER[id]() : FLAT[id].draw(FLAT[id].dur));
const svg = (inner, cls = '') => `<svg class="${cls}" viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg">${inner}</svg>`;
window.AwsajWordPics = { FLAT, PAPER, paper, svg, W, H, C, ez, lerp, text, arrow, poly };
})();
