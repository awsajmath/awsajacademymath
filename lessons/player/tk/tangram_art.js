/* Tangram: the drawings and the piece geometry (tools audit 18 Dec; Tim approved the mockup "Build it as shown"). Approved
   mockup: mockups/tangram_mock.html (panels A, B1, B, C, D, E, F), 38-tangram-rebuild-before-after.png. The mockup's draw
   functions are here as they were: the classic bright tangram colours (2 large triangles red and blue, the medium triangle
   purple, the small triangles green and orange, the square yellow, the parallelogram teal: "the blue-green piece" in the
   lessons), each piece a flat fill with a darker band bottom-right, a white shine near the top-left corner and a thick dark
   outline; the dashed target outline with a soft fill, round tick / cross badges, numbered dots, slide / turn / flip chips,
   a readout bubble, arrows whose heads follow the curve (a straight-ish one for a slide, an arc for a turn), the hand.
   window.AwsajTanArt is used by tk/tangram.js. Every draw function returns an SVG string; clip and pattern ids come from a
   counter that restarts with each picture (A.ids()), so the same picture draws the same text.
   Geometry, in units: u = 1 = a small triangle's short side = the square's side. Small triangle legs 1; medium triangle legs
   √2 (long side 2); large triangle legs 2 (long side 2√2); square side 1; parallelogram sides 1 and √2 at 45°. A piece is
   { kind, x, y, rot, flip }: its centre (x, y), turned rot degrees (clockwise on the screen), flipped over first when flip.
   polyOf(kind, pose) gives its corners; poseOf(kind, corners) finds the pose of a piece drawn by its corners; same(a, b):
   2 outlines with the same corners (a turned square is still the square: a piece fits a space when its corners are the
   space's corners). */
(function () {
  'use strict';
  const OL = '#2B211B', LW = 5, R2 = Math.SQRT2;
  const C = { ink: '#1A1614', mut: '#6B6158', bl: '#1857b8', bk: '#0D47A1', o: '#FFD8B5', oe: '#E07A1F', ot: '#7A3A00', g: '#CDEEDB', ge: '#1E8A4C', gt: '#0E5A2E',
    gnd: '#1E8A4C', ord: '#C8620F', paper: '#F6F3EC', hint: '#FFF4DC', hinte: '#E8D2A8', hintt: '#5A3D00', slot: '#5B4E44', glow: '#FFE066', sea: '#5FA8E8' };
  // the classic tangram set: flat fill (f) and one shade (d)
  const TC = {
    red: { f: '#FF5D52', d: '#D93A30' }, blue: { f: '#4FA0FF', d: '#2B72D6' }, purple: { f: '#B57FF2', d: '#8753CC' },
    green: { f: '#5ED47F', d: '#2DA352' }, orange: { f: '#FFA346', d: '#E07715' }, yellow: { f: '#FFD23F', d: '#F0A50C' },
    teal: { f: '#3CCFC6', d: '#1C9F97' } };
  // a piece's corners before it is placed (its centre is moved to 0, 0 below); C: a half of a 2 by 1.3 rectangle (cut on the
  // line from corner to corner: not a tangram piece, the lesson's paper rectangle)
  const RAW = {
    S: [[0, 0], [1, 0], [0, -1]], M: [[0, 0], [R2, 0], [0, -R2]], L: [[0, 0], [2, 0], [0, -2]],
    Q: [[0, 0], [1, 0], [1, -1], [0, -1]], P: [[0, 0], [1, 0], [2, -1], [1, -1]], C: [[0, 0], [2, 0], [0, -1.3]] };
  const cen = pts => { let x = 0, y = 0; pts.forEach(p => { x += p[0]; y += p[1]; }); return [x / pts.length, y / pts.length]; };
  const BASE = {}; Object.keys(RAW).forEach(k => { const c = cen(RAW[k]); BASE[k] = RAW[k].map(p => [p[0] - c[0], p[1] - c[1]]); });
  const NAME = { S: 'small triangle', M: 'medium triangle', L: 'large triangle', Q: 'square', P: 'parallelogram', C: 'triangle' };
  const SIDES = { S: 3, M: 3, L: 3, Q: 4, P: 4, C: 3 };
  // a pose's matrix (units): corner = R(rot) · F(fx) · base + (x, y); fx 1, or −1 when flipped (a flip passes through 0)
  const mat = (pose, fx) => { const a = (pose.rot || 0) * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), f = fx != null ? fx : pose.flip ? -1 : 1; return [c * f, s * f, -s, c, pose.x, pose.y]; };
  const app = (m, p) => [m[0] * p[0] + m[2] * p[1] + m[4], m[1] * p[0] + m[3] * p[1] + m[5]];
  const polyOf = (kind, pose) => { const m = mat(pose); return (BASE[kind] || BASE.S).map(p => app(m, p)); };
  const same = (a, b, tol = 0.02) => a.length === b.length && a.every(p => b.some(q => Math.abs(p[0] - q[0]) < tol && Math.abs(p[1] - q[1]) < tol));
  function poseOf(kind, pts) {
    const [x, y] = cen(pts);
    for (const flip of [false, true]) for (let rot = 0; rot < 360; rot += 45) { const ps = { x, y, rot, flip }; if (same(polyOf(kind, ps), pts, 0.01)) return ps; }
    return null;
  }
  // 2 × 3 affine matrices (pixels): compose (a after b) and invert
  const mul = (a, b) => [a[0] * b[0] + a[2] * b[1], a[1] * b[0] + a[3] * b[1], a[0] * b[2] + a[2] * b[3], a[1] * b[2] + a[3] * b[3], a[0] * b[4] + a[2] * b[5] + a[4], a[1] * b[4] + a[3] * b[5] + a[5]];
  const inv = m => { const d = m[0] * m[3] - m[1] * m[2] || 1e-9; return [m[3] / d, -m[1] / d, -m[2] / d, m[0] / d, (m[2] * m[5] - m[3] * m[4]) / d, (m[1] * m[4] - m[0] * m[5]) / d]; };
  // is a point inside a polygon
  const inside = (q, pts) => { let c = false; for (let i = 0, j = pts.length - 1; i < pts.length; j = i++) { const a = pts[i], b = pts[j]; if ((a[1] > q[1]) !== (b[1] > q[1]) && q[0] < (b[0] - a[0]) * (q[1] - a[1]) / (b[1] - a[1]) + a[0]) c = !c; } return c; };
  const bbox = pts => ({ x0: Math.min(...pts.map(p => p[0])), x1: Math.max(...pts.map(p => p[0])), y0: Math.min(...pts.map(p => p[1])), y1: Math.max(...pts.map(p => p[1])) });

  let _u = 0, _p = 't';
  const ids = p => { _u = 0; _p = p || 't'; };
  const uid = k => `${_p}${k}${++_u}`;
  const f2 = n => +(+n).toFixed(2);
  const esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const P = pts => 'M' + pts.map(p => f2(p[0]) + ' ' + f2(p[1])).join('L') + 'Z';
  const G = (x, y, s, inner, rot = 0) => `<g transform="translate(${f2(x)} ${f2(y)})${rot ? ` rotate(${rot})` : ''} scale(${s})">${inner}</g>`;
  const SK = (s, w = LW, c = OL) => `stroke="${c}" stroke-width="${f2(w / s)}" stroke-linejoin="round" stroke-linecap="round"`;
  const RR = (x, y, w, h, r) => `M${f2(x + r)} ${f2(y)}H${f2(x + w - r)}A${r} ${r} 0 0 1 ${f2(x + w)} ${f2(y + r)}V${f2(y + h - r)}A${r} ${r} 0 0 1 ${f2(x + w - r)} ${f2(y + h)}H${f2(x + r)}A${r} ${r} 0 0 1 ${f2(x)} ${f2(y + h - r)}V${f2(y + r)}A${r} ${r} 0 0 1 ${f2(x + r)} ${f2(y)}Z`;
  const TX = (x, y, t, { c = C.ink, sz = 22, w = 800, a = 'middle', halo = false } = {}) => `<text class="tg-t" x="${f2(x)}" y="${f2(y)}" text-anchor="${a}" dominant-baseline="central" font-size="${sz}" font-weight="${w}" fill="${c}"${halo ? ` stroke="${halo === true ? C.paper : halo}" stroke-width="7" stroke-linejoin="round" paint-order="stroke"` : ''}>${esc(t)}</text>`;
  // the width of a text (Lexend, weight 800) in drawing units
  const wOf = (t, sz) => [...String(t)].reduce((a, ch) => a + (/[ .,:]/.test(ch) ? 0.3 : /[0-9]/.test(ch) ? 0.62 : /[A-Z]/.test(ch) ? 0.7 : /[mw]/.test(ch) ? 0.88 : /[il]/.test(ch) ? 0.3 : 0.56), 0) * sz;

  /* an arrow with a head that follows the curve. bend > 0 curves to the left of travel */
  function arrow(x1, y1, x2, y2, { c = C.bl, w = 6, bend = 0, head = 20, halo = true } = {}) {
    const dx = x2 - x1, dy = y2 - y1, L = Math.hypot(dx, dy) || 1, nx = dy / L, ny = -dx / L;
    const cx = (x1 + x2) / 2 + nx * bend, cy = (y1 + y2) / 2 + ny * bend;
    let ux = x2 - cx, uy = y2 - cy; const ul = Math.hypot(ux, uy) || 1; ux /= ul; uy /= ul;
    const bx = x2 - ux * head, by = y2 - uy * head, px = -uy, py = ux, hw = head * 0.62;
    const ex = x2 - ux * head * 0.6, ey = y2 - uy * head * 0.6;
    const d = `M${f2(x1)} ${f2(y1)}Q${f2(cx)} ${f2(cy)} ${f2(ex)} ${f2(ey)}`;
    const h = `M${f2(x2)} ${f2(y2)}L${f2(bx + px * hw)} ${f2(by + py * hw)}L${f2(bx - px * hw)} ${f2(by - py * hw)}Z`;
    let o = '';
    if (halo) o += `<path d="${d}" fill="none" stroke="${C.paper}" stroke-width="${w + 7}" stroke-linecap="round"/><path d="${h}" fill="${C.paper}" stroke="${C.paper}" stroke-width="8" stroke-linejoin="round"/>`;
    o += `<path class="tg-arc" d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/>`;
    o += `<path d="${h}" fill="${c}" stroke="${c}" stroke-width="3" stroke-linejoin="round"/>`;
    return o;
  }
  /* an arc arrow round a centre (a turn), its head along the arc */
  function arcArrow(cx, cy, r, a0, a1, { c = C.bl, w = 6, head = 20 } = {}) {
    const rad = d => d * Math.PI / 180, pt = d => [cx + r * Math.cos(rad(d)), cy + r * Math.sin(rad(d))];
    const dir = Math.sign(a1 - a0) || 1, hd = head / r * 180 / Math.PI * dir, aEnd = a1 - hd * 0.6;
    const p0 = pt(a0), pe = pt(aEnd), large = Math.abs(aEnd - a0) > 180 ? 1 : 0, sw = dir > 0 ? 1 : 0;
    const d = `M${f2(p0[0])} ${f2(p0[1])}A${f2(r)} ${f2(r)} 0 ${large} ${sw} ${f2(pe[0])} ${f2(pe[1])}`;
    const tip = pt(a1), bc = pt(a1 - hd), tx = -Math.sin(rad(a1 - hd / 2)) * dir, ty = Math.cos(rad(a1 - hd / 2)) * dir;
    const hw = head * 0.62, nx = -ty, ny = tx, h = `M${f2(tip[0])} ${f2(tip[1])}L${f2(bc[0] + nx * hw)} ${f2(bc[1] + ny * hw)}L${f2(bc[0] - nx * hw)} ${f2(bc[1] - ny * hw)}Z`;
    return `<path d="${d}" fill="none" stroke="${C.paper}" stroke-width="${w + 7}" stroke-linecap="round"/><path d="${h}" fill="${C.paper}" stroke="${C.paper}" stroke-width="8" stroke-linejoin="round"/><path class="tg-arc" d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/><path d="${h}" fill="${c}" stroke="${c}" stroke-width="3" stroke-linejoin="round"/>`;
  }
  /* a readout bubble (the answer, blue) */
  function readout(x, y, txt, { c = C.bl, w = 0, h = 54, sz = 30 } = {}) {
    const ww = w || Math.max(92, wOf(txt, sz) + 34);
    return `<path d="${RR(x - ww / 2, y - h / 2, ww, h, 14)}" fill="#fff" stroke="${c}" stroke-width="4"/>` + TX(x, y + 1, txt, { c, sz });
  }
  /* a chip label: slide (green), turn (orange), flip (green) */
  function chip(x, y, txt, fill, edge, { w = 0, sz = 21, c = C.ink, h = 38 } = {}) {
    const ww = w || wOf(txt, sz) + 26;
    return `<path d="${RR(x - ww / 2, y - h / 2, ww, h, h / 2)}" fill="${fill}" stroke="${edge}" stroke-width="3"/>` + TX(x, y + 1, txt, { sz, c });
  }
  const MOVE_CHIP = { slide: [C.g, C.ge], turn: [C.o, C.oe], flip: [C.g, C.ge] };
  const moveChip = (x, y, mv, o) => chip(x, y, mv, MOVE_CHIP[mv][0], MOVE_CHIP[mv][1], Object.assign({ sz: 20, h: 36 }, o || {}));
  /* the hand (where to touch) */
  function hand(x, y, s = 1, rot = 0, { skin = '#FFDDBF', skinD = '#F2C29C', line = OL, cuff = '#F6B26B', shine = '#fff' } = {}) {
    const K = (w = LW) => SK(s, w, line);
    const hd = 'M-11 11A11 11 0 0 1 11 11V48C11 38 29 36 30 47C30 40 45 40 46 51C46 46 57 48 57 58V88Q55 106 38 108H6Q-9 106 -11 94V88Q-30 86 -36 68Q-40 54 -29 54Q-20 55 -11 66Z';
    const id = uid('h');
    let o = `<path d="${RR(-10, 104, 60, 18, 5)}" fill="${cuff}" ${K(4)}/>`;
    o += `<clipPath id="${id}"><path d="${hd}"/></clipPath><path d="${hd}" fill="${skin}"/><g clip-path="url(#${id})"><path d="M30 60Q44 58 60 62V112H30Z" fill="${skinD}"/></g><path d="${hd}" fill="none" ${K()}/>`;
    o += `<path d="M11 48V66M30 47V62M46 51V63M-11 66Q-4 74 2 86" fill="none" ${K(3)}/>`;
    o += `<path d="M-5 16Q-4 9 2 8" fill="none" stroke="${shine}" stroke-width="${f2(3.2 / s)}" stroke-linecap="round"/>`;
    return G(x, y, s, o, rot);
  }
  /* round badges */
  const tick = (x, y, r = 22) => `<circle cx="${f2(x)}" cy="${f2(y)}" r="${r}" fill="${C.gnd}" stroke="#fff" stroke-width="5"/><path d="M${f2(x - r * 0.45)} ${f2(y + r * 0.02)}L${f2(x - r * 0.1)} ${f2(y + r * 0.36)}L${f2(x + r * 0.48)} ${f2(y - r * 0.34)}" fill="none" stroke="#fff" stroke-width="${f2(r * 0.26)}" stroke-linecap="round" stroke-linejoin="round"/>`;
  const cross = (x, y, r = 22) => `<circle cx="${f2(x)}" cy="${f2(y)}" r="${r}" fill="${C.ord}" stroke="#fff" stroke-width="5"/><path d="M${f2(x - r * 0.36)} ${f2(y - r * 0.36)}L${f2(x + r * 0.36)} ${f2(y + r * 0.36)}M${f2(x + r * 0.36)} ${f2(y - r * 0.36)}L${f2(x - r * 0.36)} ${f2(y + r * 0.36)}" stroke="#fff" stroke-width="${f2(r * 0.26)}" stroke-linecap="round"/>`;
  const numDot = (x, y, n, fill = C.bl, r = 19) => `<circle cx="${f2(x)}" cy="${f2(y)}" r="${r}" fill="${fill}" stroke="#fff" stroke-width="4"/>` + TX(x, y + 1, n, { sz: r * 1.15, c: '#fff' });
  /* a little round "turn" badge (a circular arrow): Try it, tap a piece to turn it */
  function turnBadge(x, y, r = 20) {
    const a1 = -150 * Math.PI / 180, a2 = 110 * Math.PI / 180, rr = r * 0.52;
    const p1 = [x + rr * Math.cos(a1), y + rr * Math.sin(a1)], p2 = [x + rr * Math.cos(a2), y + rr * Math.sin(a2)];
    return `<circle cx="${f2(x)}" cy="${f2(y)}" r="${r}" fill="${C.bl}" stroke="#fff" stroke-width="4"/><path d="M${f2(p1[0])} ${f2(p1[1])}A${f2(rr)} ${f2(rr)} 0 1 1 ${f2(p2[0])} ${f2(p2[1])}" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round"/><path d="M${f2(p1[0] - 5)} ${f2(p1[1] - 1)}L${f2(p1[0] + 1)} ${f2(p1[1] + 6)}L${f2(p1[0] + 4)} ${f2(p1[1] - 4)}Z" fill="#fff" stroke="#fff" stroke-width="2" stroke-linejoin="round"/>`;
  }

  /* ---------- pieces ---------- */
  // a piece: the flat fill, a darker band bottom-right, a white shine at the top-left corner, a thick outline
  function shapeArt(pts, col, { sh = 8, shine = true, w = LW } = {}) {
    const d = P(pts), id = uid('k');
    let o = `<clipPath id="${id}"><path d="${d}"/></clipPath><path d="${d}" fill="${col.d}"/><g clip-path="url(#${id})"><path d="${d}" transform="translate(${-sh} ${-sh})" fill="${col.f}"/></g>`;
    if (shine && pts.length >= 3) {
      let k = 0, best = 1e9; pts.forEach((p, i) => { const v = p[0] + p[1]; if (v < best) { best = v; k = i; } });
      const n = pts.length, a = pts[(k - 1 + n) % n], v = pts[k], b = pts[(k + 1) % n];
      const la = Math.hypot(a[0] - v[0], a[1] - v[1]) || 1, lb = Math.hypot(b[0] - v[0], b[1] - v[1]) || 1;
      const bis = [(a[0] - v[0]) / la + (b[0] - v[0]) / lb, (a[1] - v[1]) / la + (b[1] - v[1]) / lb];
      const bl = Math.hypot(...bis) || 1, inset = Math.min(20, Math.min(la, lb) * 0.22), V = [v[0] + bis[0] / bl * inset, v[1] + bis[1] / bl * inset];
      const ln = (q, t) => { const L = Math.hypot(q[0] - v[0], q[1] - v[1]) || 1; return [V[0] + (q[0] - v[0]) / L * t, V[1] + (q[1] - v[1]) / L * t]; };
      const ta = Math.min(46, la * 0.3), tb = Math.min(46, lb * 0.3), A2 = ln(a, ta), B2 = ln(b, tb);
      o += `<path d="M${f2(A2[0])} ${f2(A2[1])}L${f2(V[0])} ${f2(V[1])}L${f2(B2[0])} ${f2(B2[1])}" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" opacity=".9"/>`;
      if (la > 60) { const D2 = ln(a, ta + 16); o += `<circle cx="${f2(D2[0])}" cy="${f2(D2[1])}" r="4" fill="#fff" opacity=".9"/>`; }
    }
    o += `<path d="${d}" fill="none" ${SK(1, w)}/>`;
    return o;
  }
  const piece = (pts, c, o) => shapeArt(pts, TC[c] || TC.blue, o);
  /* the target outline: thick dashed with a soft fill */
  const slot = (pts, { fill = '#FFFFFF', c = C.slot, w = 5, dash = '14 10' } = {}) => `<path d="${P(pts)}" fill="${fill}" stroke="${c}" stroke-width="${w}" stroke-dasharray="${dash}" stroke-linejoin="round"/>`;
  const soft = (pts, dy = 14) => { const b = bbox(pts); return `<ellipse cx="${f2((b.x0 + b.x1) / 2 + 6)}" cy="${f2(b.y1 + dy)}" rx="${f2((b.x1 - b.x0) * 0.5)}" ry="10" fill="#3A2A1A" opacity=".13"/>`; };
  /* a glow ring round a piece (the one that fits) */
  const glow = (pts, c = C.glow) => `<path d="${P(pts)}" fill="none" stroke="${c}" stroke-width="26" stroke-linejoin="round" opacity=".85"/><path d="${P(pts)}" fill="none" stroke="#fff" stroke-width="10" stroke-linejoin="round"/>`;
  const hatchDef = (id, c) => `<pattern id="${id}" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="12" height="12" fill="#FFF1E2"/><rect width="5" height="12" fill="${c}" opacity=".55"/></pattern>`;
  /* a space a piece does not fit: orange stripes where it stays empty (the piece is drawn over it) */
  const gapSlot = pts => { const hid = uid('p'); return `<defs>${hatchDef(hid, C.ord)}</defs><path d="${P(pts)}" fill="url(#${hid})" stroke="${C.ord}" stroke-width="4" stroke-dasharray="9 7" stroke-linejoin="round"/>`; };
  const waves = (x0, x1, y) => { let d = `M${f2(x0)} ${f2(y)}`; for (let x = x0; x < x1 - 1; x += 40) d += 'q10 -9 20 0t20 0'; return `<path d="${d}" fill="none" stroke="${C.sea}" stroke-width="6" stroke-linecap="round"/>`; };
  const pill = (cx, y, w, t, sz = 17) => `<path d="${RR(cx - w / 2, y - 22, w, 44, 22)}" fill="${C.hint}" stroke="${C.hinte}" stroke-width="3"/>` + TX(cx, y, t, { sz, c: C.hintt, w: 700 });

  window.AwsajTanArt = {
    C, TC, OL, LW, R2, BASE, NAME, SIDES, ids, uid, f2, esc, P, G, SK, RR, TX, wOf, cen, bbox, inside, mat, app, mul, inv, polyOf, poseOf, same,
    arrow, arcArrow, readout, chip, moveChip, hand, tick, cross, numDot, turnBadge, shapeArt, piece, slot, soft, glow, hatchDef, gapSlot, waves, pill,
  };
})();
