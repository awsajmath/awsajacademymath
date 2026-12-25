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

// ---- measuring (Grade 1, Length and height)
const INK2 = '#8995a1';
// a pencil from x to x + L, its middle at y. fade 1 = a grey one that is there to compare with
function pencil(x, y, L, h, col, o = {}) {
  const k = o.dim, tip = h * 1.15, er = h * .55, fe = h * .3, b = x + er + fe, e = x + L - tip, s = k ? INK2 : C.ink, w = o.w || 5, q = h / 2;
  return poly([[b, y - q], [e, y - q], [e, y + q], [b, y + q]], k ? C.pale : col, { s, w })
    + (k ? '' : `<rect x="${r(b)}" y="${r(y - h * .17)}" width="${r(e - b)}" height="${r(h * .34)}" fill="#fff" opacity=".38"/>`)
    + poly([[e, y - q], [x + L, y], [e, y + q]], k ? '#fff' : '#f6dfb8', { s, w }) + `<polygon points="${pts([[x + L - tip * .34, y - q * .34], [x + L, y], [x + L - tip * .34, y + q * .34]])}" fill="${s}"/>`
    + `<path d="M${r(b - fe)} ${r(y - q)}H${r(x + er * .5)}Q${r(x)} ${r(y - q)} ${r(x)} ${r(y - q * .4)}V${r(y + q * .4)}Q${r(x)} ${r(y + q)} ${r(x + er * .5)} ${r(y + q)}H${r(b - fe)}Z" fill="${k ? '#fff' : '#f3a6b4'}" stroke="${s}" stroke-width="${w}" stroke-linejoin="round"/>`
    + poly([[b - fe, y - q], [b, y - q], [b, y + q], [b - fe, y + q]], k ? C.pale : '#cfd6dd', { s, w });
}
const cube = (x, y, a, fill = C.blue, o = {}) => `<rect x="${r(x)}" y="${r(y)}" width="${a}" height="${a}" rx="5" fill="${fill}" stroke="${o.s || C.ink}" stroke-width="${o.w || 5}"${o.o != null ? ` opacity="${r(o.o)}"` : ''}/>`;
// a line with an arrowhead at both ends, along x (v = 0) or up y (v = 1). u = how much of it is drawn, from a
function span(a, b, at, u, v = 0) {
  if (u <= .12) return ''; const e = lerp(a, b, u), d = Math.sign(b - a), P = (k, off) => (v ? [at + off, k] : [k, at + off]);
  const head = (k, z) => `<polygon points="${pts([P(k, 0), P(k + z * 24, 15), P(k + z * 24, -15)])}" fill="${C.red}"/>`;
  return `<line x1="${r(P(a + d * 20, 0)[0])}" y1="${r(P(a + d * 20, 0)[1])}" x2="${r(P(e - d * 20, 0)[0])}" y2="${r(P(e - d * 20, 0)[1])}" stroke="${C.red}" stroke-width="10"/>` + head(a, d) + head(e, -d);
}
const guide = (x, y0, y1, o = 1) => o <= 0 ? '' : line([x, y0], [x, y1], '#5f7488', 3.5, { d: '9 9', o });
const START = line([70, 40], [70, 366], C.ink, 6);
// pencils that start on one line; the word's own pencil has its color and the red line
function bars(t, L, hit, y0, gap, h) {
  let s = START; const n = L.length;
  L.forEach((l, i) => { const u = ez(t, .2 + i * .5, 1 + i * .5); if (u > 0) s += G(pencil(70 + 40 * (1 - u), y0 + i * gap, l, h, C.gold, { dim: i !== hit && t > .2 + n * .5 + .5 }), { o: u }); });
  const a = .8 + n * .5, y = y0 + hit * gap + h / 2 + 24, u = ez(t, a, a + 1.1);
  return s + (u > 0 ? guide(70 + L[hit], y0 + hit * gap, y + 16, u) + span(70, 70 + L[hit], y, u) : '');
}
// a sunflower in a pot, h tall, that stands on the ground at y = 372
function flower(x, h, dim) {
  const g = 372, y = g - h, s = dim ? INK2 : C.ink, R = 30, top = y + R + 16; let p = line([x, g - 62], [x, top], dim ? INK2 : '#2f8f4e', 11);
  const leaf = (yy, d) => `<path d="M${x} ${r(yy)}q${d * 20} -34 ${d * 56} -26q${d * -8} 32 ${d * -56} 26Z" fill="${dim ? C.pale : C.green}" stroke="${s}" stroke-width="4" stroke-linejoin="round"/>`;
  if (h > 150) p += leaf(lerp(g - 62, top, .28), 1); if (h > 200) p += leaf(lerp(g - 62, top, .55), -1);
  for (let i = 0; i < 10; i++) p += `<ellipse cx="${x}" cy="${r(top - R - 1)}" rx="11" ry="16" fill="${dim ? '#fff' : C.gold}" stroke="${s}" stroke-width="3.5" transform="rotate(${i * 36} ${x} ${r(top)})"/>`;
  return p + circ(x, top, 21, dim ? C.pale : '#a8682f', { s, w: 4 }) + poly([[x - 38, g - 62], [x + 38, g - 62], [x + 28, g], [x - 28, g]], dim ? '#fff' : '#e59b6b', { s, w: 5 });
}
function flowers(t, H, X, hit) {
  let s = line([50, 375], [590, 375], C.ink, 6); const n = H.length;
  H.forEach((h, i) => { const u = ez(t, .2 + i * .4, 1.4 + i * .4); s += flower(X[i], lerp(116, h, u), i !== hit && t > 1.6 + n * .4); });
  const u = ez(t, 1.3 + n * .4, 2.4 + n * .4), x = X[hit] + 84;
  return s + (u > 0 ? line([X[hit] + 26, 372 - H[hit]], [x + 18, 372 - H[hit]], '#5f7488', 3.5, { d: '9 9', o: u }) + span(370, 372 - H[hit], x, u, 1) : '');
}

// ---- clocks (Grade 1, Time)
// a clock face; hands = [[clock degrees, length, color, width], ...], the last one on top; under = what lies under the numbers
function face(cx, cy, R, hands, under = '') {
  let s = circ(cx, cy, R, '#fff', { w: 7 }) + under; const at = (a, q) => [cx + q * Math.sin(a * D), cy - q * Math.cos(a * D)];
  for (let i = 0; i < 60; i++) s += line(at(i * 6, R - 9), at(i * 6, R - 9 - (i % 5 ? R * .045 : R * .09)), C.ink, i % 5 ? 2 : 4);
  for (let h = 1; h <= 12; h++) s += text(...at(h * 30, R * .74).map((v, i) => v + i), h, r(R * .175));
  hands.forEach(([a, l, col, w]) => { s += line([cx, cy], at(a, l * R), col, w); });
  return s + circ(cx, cy, 11, C.ink, { w: 0 });
}
const wedge = (cx, cy, R, a0, a1, fill) => { if (a1 - a0 < .2) return ''; if (a1 - a0 >= 359.9) return circ(cx, cy, R, fill, { w: 0 }); const p = a => [cx + R * Math.sin(a * D), cy - R * Math.cos(a * D)];
  return `<path d="M${cx} ${cy}L${pts([p(a0)])}A${R} ${R} 0 ${a1 - a0 > 180 ? 1 : 0} 1 ${pts([p(a1)])}Z" fill="${fill}"/>`; };
const HR = .42, MN = .62, SOFT = '#b4bec8';
const moon = (x, y, k) => G(`<path d="M12 -34A36 36 0 1 0 34 14A29 29 0 1 1 12 -34Z" fill="${C.gold}" stroke="${C.ink}" stroke-width="4" stroke-linejoin="round"/>`, { t: `translate(${r(x)} ${r(y)}) scale(${k})` });
const star = (x, y, k = 1) => `<path d="M${x} ${y - 9 * k}L${x + 3 * k} ${y - 3 * k}L${x + 9 * k} ${y}L${x + 3 * k} ${y + 3 * k}L${x} ${y + 9 * k}L${x - 3 * k} ${y + 3 * k}L${x - 9 * k} ${y}L${x - 3 * k} ${y - 3 * k}Z" fill="#fff"/>`;
const sun = (x, y) => { let s = ''; for (let i = 0; i < 12; i++) { const a = i * 30 * D; s += line([x + 50 * Math.sin(a), y - 50 * Math.cos(a)], [x + 66 * Math.sin(a), y - 66 * Math.cos(a)], '#e8a400', 7); } return s + circ(x, y, 38, C.gold, { w: 5 }); };

Object.assign(FLAT, {
  measure: { dur: 5, draw(t) {   // cubes go under the pencil, one at a time, and are counted
    let s = pencil(70, 130, 500, 74, C.gold) + guide(70, 60, 330, 1) + guide(570, 60, 330, ez(t, 4.2, 4.8));
    for (let i = 0; i < 5; i++) { const u = ez(t, .5 + i * .72, 1.1 + i * .72); if (u > 0) s += cube(70 + i * 100, 214 + 60 * (1 - u), 100, C.blue, { o: u }) + (u > .9 ? text(120 + i * 100, 266, i + 1, 44) : ''); }
    return s; } },
  length: { dur: 3, draw(t) {
    const u = ez(t, .8, 2.4); return pencil(70, 150, 500, 80, C.gold) + guide(70, 80, 306, ez(t, .3, .8)) + guide(570, 80, 306, ez(t, 2.2, 2.7)) + span(70, 570, 268, u); } },
  unit: { dur: 3.6, draw(t) {
    let s = ''; for (let i = 1; i < 5; i++) { const u = ez(t, 1.2 + i * .35, 1.7 + i * .35); if (u > 0) s += cube(70 + i * 100, 150, 100, C.pale, { o: u, s: INK2 }); }
    const p = ez(t, .2, .9); return s + G(cube(70, 150, 100, C.gold, { s: C.red, w: 10 }), { o: p }) + G(text(120, 296, '1 unit', 38, C.red), { o: ez(t, .8, 1.3) }); } },
  nogaps: { dur: 4, draw(t) {
    const u = 1 - ez(t, .6, 2), v = ez(t, 2.6, 3.2); let s = '';
    for (let i = 0; i < 5; i++) s += cube(50 + i * 88 + i * 16 * u, 66, 88) + (v > 0 ? cube([50, 158, 260, 356, 402 + 48][i], 256, 72, C.pale, { s: INK2, o: v }) : '');
    return s + tick(578, 110, ez(t, 2, 2.5) * 1.3) + cross(578, 292, ez(t, 3.3, 3.8) * 1.3); } },
  longer: { dur: 3.2, draw: t => bars(t, [500, 310], 0, 110, 150, 66) },
  shorter: { dur: 3.2, draw: t => bars(t, [500, 310], 1, 110, 150, 66) },
  taller: { dur: 3.4, draw: t => flowers(t, [330, 210], [200, 430], 0) },
  longest: { dur: 3.7, draw: t => bars(t, [350, 500, 230], 1, 84, 112, 52) },
  shortest: { dur: 3.7, draw: t => bars(t, [350, 500, 230], 2, 84, 112, 52) },
  tallest: { dur: 3.8, draw: t => flowers(t, [240, 335, 180], [120, 300, 510], 1) },
  oclock: { dur: 3.6, draw(t) { const u = ez(t, .4, 3); return face(320, 200, 180, [[60 + 30 * u, HR, C.ink, 15], [360 * u, MN, C.red, 11]]); } },
  halfpast: { dur: 3.4, draw(t) { const u = ez(t, .5, 2.6); return face(320, 200, 180, [[90 + 15 * u, HR, C.ink, 15], [180 * u, MN, C.red, 11]], wedge(320, 200, 162, 0, 180 * u, '#ffeebf')); } },
  hourhand: { dur: 3.6, draw(t) { const u = ez(t, .4, 3); return face(320, 200, 180, [[360 * u, MN, SOFT, 9], [60 + 30 * u, HR, C.red, 18]]); } },
  minutehand: { dur: 3.6, draw(t) { const u = ez(t, .4, 3); return face(320, 200, 180, [[60 + 30 * u, HR, SOFT, 14], [360 * u, MN, C.red, 13]]); } },
  hour: { dur: 4.4, draw(t) {   // the minute hand goes around 1 time
    const u = ez(t, .4, 3.6), m = Math.round(60 * u);
    return face(212, 200, 160, [[60 + 30 * u, HR, C.ink, 14], [360 * u, MN, C.red, 11]], wedge(212, 200, 143, 0, 360 * u, '#ffeebf')) + arc(212, 200, 184, 0, 350 * u, C.red, 9) + text(520, 170, m, 92, C.red) + text(520, 246, 'minutes', 38); } },
  minute: { dur: 3.8, draw(t) {   // the thin hand goes around 1 time, the minute hand moves 1 small mark
    const u = ez(t, .4, 2.8), a = 6 * u; return face(212, 200, 172, [[90, HR, SOFT, 13], [360 * u, MN, SOFT, 4], [a, MN, C.red, 9]], wedge(212, 200, 172, 0, a, '#f59aa5'))
      + G(text(520, 168, '1', 92, C.red) + text(520, 244, 'minute', 38), { o: ez(t, 2.6, 3.2) }); } },
  day: { dur: 5, draw(t) {   // midnight to midnight: night, day, night. One box is one hour
    const X = 32, w = 24, u = 24 * ez(t, .4, 4), night = '#2d4373', sky = '#cfe6fa';
    let s = `<rect x="${X}" y="28" width="576" height="190" fill="${sky}"/><rect x="${X}" y="28" width="144" height="190" fill="${night}"/><rect x="${X + 432}" y="28" width="144" height="190" fill="${night}"/>`
      + star(62, 62) + star(142, 82, .8) + star(70, 180, .8) + star(498, 70, .8) + star(580, 58) + star(566, 186, .8) + moon(104, 126, 1.05) + moon(536, 126, 1.05) + sun(320, 124)
      + `<rect x="${X}" y="28" width="576" height="190" fill="none" stroke="${C.ink}" stroke-width="5"/>`;
    for (let i = 0; i < 24; i++) s += `<rect x="${X + i * w}" y="240" width="${w}" height="46" fill="${i + .5 < u ? (i < 6 || i >= 18 ? night : C.gold) : '#fff'}" stroke="${C.ink}" stroke-width="3"/>`;
    return s + text(320, 340, Math.round(u) + ' hours', 50, C.red); } },
});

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
