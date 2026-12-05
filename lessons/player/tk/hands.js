/* COPY of handoff/mockups/hands/hands.js (the source of truth: change the hands there, then copy the file here again unchanged).
   The lesson player loads this copy (tools.js, before tk/fingers.js) so it never depends on handoff/ at run time. */
/* Original counting-hand set, 0 to 5 (0 = fist). Palm toward the viewer, wrist at the bottom.
   1 index; 2 index + middle in a relaxed V; 3 adds the ring finger; 4 all four fingers, thumb folded across the palm;
   5 open hand, thumb out to the side. Folded fingers curl into the palm as rounded knuckles, tips tucked under the thumb.
   Soft cel shading in the skin's own hue (shade toward the edges, highlights on the light side), a warm outline a little
   darker than the skin, faint joint creases (palm side, so no nails).
   hand(n, {tone: 'light' | 'brown' | 'dark', side: 'R' | 'L'}) returns an SVG string (viewBox 120 x 160; every pose is
   drawn at the same scale with the wrist on the bottom edge and the drawing centered left to right).
   side 'R' = right hand: thumb on the viewer's right. 'L' = left hand (mirror image). */
(function (root) {
  const TONES = {
    light: { line: '#DD6B4D', shade: '#F6B392', base: '#FACDAE', hi: '#FDE1CD' },
    brown: { line: '#7B3F22', shade: '#B4764B', base: '#C98B5F', hi: '#DBA47C' },
    dark:  { line: '#4A2413', shade: '#714127', base: '#8A5536', hi: '#A26A49' },
  };
  const W = 120, H = 160;
  const f = v => +v.toFixed(2);
  const pt = (x, y) => `${f(x)},${f(y)}`;

  // a raised finger, drawn pointing up with its base center at (bx, by), then rotated by a degrees about that point
  function fingerD(F) {
    const { bx, by, len, wb, wt } = F, ext = 18, rb = wb / 2, rt = wt / 2, top = by - len, yt = top + rt;
    return `M${pt(bx - rb, by + ext)} L${pt(bx - rb, by)} C${pt(bx - rb, by - len * 0.42)} ${pt(bx - rt - 0.3, yt + len * 0.28)} ${pt(bx - rt, yt)}` +
      ` C${pt(bx - rt, yt - rt * 0.62)} ${pt(bx - rt * 0.6, top)} ${pt(bx, top)} C${pt(bx + rt * 0.6, top)} ${pt(bx + rt, yt - rt * 0.62)} ${pt(bx + rt, yt)}` +
      ` C${pt(bx + rt + 0.3, yt + len * 0.28)} ${pt(bx + rb, by - len * 0.42)} ${pt(bx + rb, by)} L${pt(bx + rb, by + ext)} Z`;
  }
  const rotT = F => `rotate(${F.a} ${F.bx} ${F.by})`;

  // convex hull of two circles: a tapered capsule (used for folded fingers)
  function hull(x1, y1, r1, x2, y2, r2) {
    const dx = x2 - x1, dy = y2 - y1, L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L, nx = -uy, ny = ux;
    const ph = Math.acos((r1 - r2) / L), c = Math.cos(ph), s = Math.sin(ph);
    const ma = [ux * c - nx * s, uy * c - ny * s], mb = [ux * c + nx * s, uy * c + ny * s];
    const P = (x, y, r, m) => pt(x + r * m[0], y + r * m[1]);
    return `M${P(x1, y1, r1, ma)} L${P(x2, y2, r2, ma)} A${f(r2)},${f(r2)} 0 0 1 ${pt(x2 + r2 * ux, y2 + r2 * uy)}` +
      ` A${f(r2)},${f(r2)} 0 0 1 ${P(x2, y2, r2, mb)} L${P(x1, y1, r1, mb)} A${f(r1)},${f(r1)} 0 0 1 ${pt(x1 - r1 * ux, y1 - r1 * uy)}` +
      ` A${f(r1)},${f(r1)} 0 0 1 ${P(x1, y1, r1, ma)} Z`;
  }

  // ---- shared parts (drawn for the left hand: thumb on the viewer's left)
  const WRIST = 'M42.5,118 L77.5,118 L77.5,129 C77.5,138 78.2,145 79,149.6 C79.6,153 78,154.6 75,154.6 L45,154.6 C42,154.6 40.4,153 41,149.6 C41.8,145 42.5,138 42.5,129 Z';
  const PALM = 'M33.2,66 C32.6,75 28.8,88 28.6,100.5 C28.6,112.5 33,121.5 40,126.5 C42,128 45,129.5 48,130.5 Q60,134 72,130.5 C75,129.5 78,128 80,126.5 C86,121.5 89,113 89.2,102 C89.4,92 88.4,83 86,75 Q60,63 33.2,66 Z';
  const FING = {
    index:  { bx: 40,   by: 72,   len: 60,   wb: 14.2, wt: 12.2 },
    middle: { bx: 54,   by: 69,   len: 63,   wb: 14.6, wt: 12.6 },
    ring:   { bx: 67.5, by: 70.5, len: 58.5, wb: 14.2, wt: 12.2 },
    little: { bx: 80.5, by: 75,   len: 49,   wb: 12.6, wt: 11 },
  };
  // folded fingers: knuckle circle (top) and fingertip circle (bottom, tucked toward the thumb side)
  const FOLD = {
    index:  [41, 71.5, 9.2,  37, 91, 6.6],
    middle: [55.5, 70, 9.8,  47.5, 91, 6.8],
    ring:   [70, 75, 9.2,    61, 97, 6.6],
    little: [82, 82.5, 8.2,  73, 101.5, 6.2],
  };
  const FOLD_POSE = {                       // a lone folded finger or two get a little more room
    2: { ring: [69.5, 73.5, 10, 61, 96, 6.8], little: [82, 82, 9, 73.5, 101.5, 6.4] },
    3: { little: [80.5, 80, 9.6, 74, 102, 6.6] },
  };
  // folded thumb: its outline from the palm's outer edge, over the tip, back along the lower edge and down the crease
  // of the thumb pad to the wrist
  const THUMB = {
    0: 'M30.3,87 C36,80 48,76.5 58.5,75.5 C65.5,74.9 70.8,78 70.4,83.2 C70,87.6 66.2,89.4 61.5,89.6 C56,89.8 51,91.8 47.8,94.8 C45.4,97.3 45.2,101.3 46.4,105.5 C48.4,113 54,119.5 57.5,126',
    1: 'M30.3,86.5 C36.5,79.5 50,75.5 61,74.4 C68.2,73.7 73.4,77 73,82.2 C72.6,86.6 68.8,88.6 64,88.8 C58.5,89 53,91.2 49.5,94.3 C46.8,96.8 46.4,100.8 47.8,105.3 C50.2,113 55,119.5 57.5,126',
    2: 'M30.1,87.5 C37.5,81 51,78.5 62.5,78 C69.6,77.7 74.6,81.2 74.2,86.4 C73.8,90.8 70,92.8 65.2,92.9 C59,93 53.5,95.4 50.2,98.6 C47.6,101.1 47.4,104.9 48.6,108.8 C50.8,115.5 55,120.8 57.5,126',
    3: 'M29.6,91.5 C38,85.5 53,83.5 65,84 C72.5,84.3 77.6,88.2 77,93.6 C76.4,98.2 72.2,100.2 67.2,100 C61,99.8 55.5,101.4 51.6,103.8 C48.8,105.6 48.4,108.6 49.4,111.6 C51.2,117 55,121.5 57.5,126',
    4: 'M29.6,93 C38,87.5 55,83.5 68,83.2 C75.5,83 80.6,86.8 80,92.2 C79.4,96.8 75.2,98.8 70.4,98.8 C63,98.8 56.5,100.6 52,103 C49,104.8 48.4,108 49.4,111 C51.2,116.5 55,121.5 57.5,126',
  };
  const POSE = {
    0: { up: {} },
    1: { up: { index: -1 } },
    2: { up: { index: -9, middle: 4 } },
    3: { up: { index: -15, middle: -1, ring: 12 } },
    4: { up: { index: -16, middle: -3, ring: 9, little: 20 } },
    5: { up: { index: -18, middle: -3, ring: 11, little: 24 } },
  };
  // the open thumb of 5 (part of the silhouette)
  const THUMB5 = 'M37,80 L34,86 C30.5,79.5 26,73.5 20.5,68.5 C16.5,64.8 12.5,61.4 8.5,60.4 C4.5,59.4 1,62 1.2,66 C1.4,69.6 3.8,72.4 7.6,74.6 ' +
                 'C13,77.8 16.8,83.5 20,89.5 C24.5,98 29,107.5 33.5,115.5 C36.5,120.5 40,125.5 43,129 L52,118 L42,95 Z';
  const PALM5 = 'M33.2,66 C33,72 32.4,77 30.5,81.5 C28.5,86 30,94 33,102 C35.5,110 41,119 44,126.5 C45,128 46.5,129.5 48,130.5 Q60,134 72,130.5 C75,129.5 78,128 80,126.5 C86,121.5 89,113 89.2,102 C89.4,92 88.4,83 86,75 Q60,63 33.2,66 Z';
  // split a folded-thumb outline into the thumb itself (to the end of its lower edge) and the crease below it; its fill
  // takes in the thumb pad down to the wrist (clipped to the palm), so no seam shows inside the palm
  function thumbFold(d) {
    const segs = d.split(' C');
    const edge = segs.slice(0, 6).join(' C'), end = segs[5].trim().split(' ').pop();
    const U = segs[0].slice(1).split(',').map(Number);
    return { edge, crease: `M${end} C` + segs.slice(6).join(' C'), fill: d + ` C58.3,128.6 58.9,131 59.3,134 L59.3,142 L15,142 L15,${U[1]} Z` };
  }

  // a line that swells and thins: d is "M x,y C ... C ...", wid(s) gives the width at s (0 at the start, 1 at the end)
  function taper(d, wid) {
    const v = d.match(/-?[0-9.]+/g).map(Number), P = [];
    let x0 = v[0], y0 = v[1];
    for (let i = 2; i + 5 < v.length; i += 6) {
      const [a, b, c, e, g, h] = v.slice(i, i + 6);
      for (let k = (i === 2 ? 0 : 1); k <= 12; k++) {
        const t = k / 12, u = 1 - t;
        P.push([u * u * u * x0 + 3 * u * u * t * a + 3 * u * t * t * c + t * t * t * g, u * u * u * y0 + 3 * u * u * t * b + 3 * u * t * t * e + t * t * t * h]);
      }
      x0 = g; y0 = h;
    }
    const L = [], R = [], N = P.length - 1;
    P.forEach((p, i) => {
      const q0 = P[Math.max(0, i - 1)], q1 = P[Math.min(N, i + 1)], [tx, ty] = norm(q1[0] - q0[0], q1[1] - q0[1]), w = wid(i / N) / 2;
      L.push(pt(p[0] - ty * w, p[1] + tx * w)); R.unshift(pt(p[0] + ty * w, p[1] - tx * w));
    });
    return `M${L.join(' L')} L${R.join(' L')} Z`;
  }
  function norm(x, y) { const L = Math.hypot(x, y); return [x / L, y / L]; }

  const DX = [0.6, 0.6, 1.8, 5, 0, 7.4];
  let uid = 0;
  function hand(n, opt = {}) {
    n = Math.max(0, Math.min(5, n | 0));
    const T = TONES[opt.tone] || TONES.light, side = opt.side || 'R', sw = 1.5;
    const id = 'hd' + (uid++);
    const pose = POSE[n];
    const sil = [WRIST, n === 5 ? PALM5 : PALM];             // silhouette parts: outlined together as one shape
    const raised = Object.keys(pose.up);
    raised.forEach(k => sil.push({ d: fingerD(FING[k]), t: rotT({ ...FING[k], a: pose.up[k] }) }));
    if (n === 5) sil.push(THUMB5);
    const folded = n >= 4 ? [] : ['little', 'ring', 'middle', 'index'].filter(k => !(k in pose.up));
    const FD = { ...FOLD, ...(FOLD_POSE[n] || {}) };
    folded.forEach(k => sil.push(hull(...FD[k])));
    const el = (p, attrs = '') => typeof p === 'string' ? `<path d="${p}"${attrs}/>` : `<path d="${p.d}" transform="${p.t}"${attrs}/>`;
    const silEls = sil.map(p => el(p)).join('');

    let s = `<defs><clipPath id="${id}s">${silEls}</clipPath></defs>`;
    // outline (a fat stroke behind) and base fill
    s += `<g fill="${T.line}" stroke="${T.line}" stroke-width="${sw * 2}" stroke-linejoin="round">${silEls}</g>`;
    s += `<g clip-path="url(#${id}s)"><rect width="${W}" height="${H}" fill="${T.shade}"/>` +
         `<g fill="${T.base}" transform="translate(-2.1 -1.4)">${sil.map(p => el(p)).join('')}</g>`;
    // wrist: shadow under the palm, light front
    s += `<path d="M38,126 C42,128 45,129.5 48,130.5 Q60,134 72,130.5 C75,129.5 78,128 82,126 L82,131 Q60,141 38,131 Z" fill="${T.shade}"/>`;
    s += `<path d="M44.6,137 C46.5,135.6 52.5,135.6 54.5,137 L54.5,149.5 C52.5,151.4 46.5,151.4 44.6,149.5 Z" fill="${T.hi}" opacity="0.5"/>`;
    // finger highlights
    raised.forEach(k => {
      const F = FING[k], x = F.bx - F.wt * 0.17, w = F.wt * 0.34;
      s += `<rect transform="${rotT({ ...F, a: pose.up[k] })}" x="${f(x - w / 2)}" y="${f(F.by - F.len + F.wt * 0.55)}" width="${f(w)}" height="${f(F.len * 0.66)}" rx="${f(w / 2)}" fill="${T.hi}" opacity="0.8"/>`;
    });
    if (n < 5) s += `<path d="M50,104 C56,100.5 65,102 69.5,108 C73,113 72,121 66.5,125.5 C62,129 57,128 55.6,122 C54.2,115 49,108.5 50,104 Z" fill="${T.shade}" opacity="0.65"/>`;
    // faint joint creases on the raised fingers (palm side: no nails)
    raised.forEach(k => {
      const F = FING[k], g = rotT({ ...F, a: pose.up[k] }), r = F.wt / 2;
      [0.33, 0.62].forEach((q, j) => {
        const y = F.by - F.len * (1 - q) + 2, hw = r * (j ? 0.62 : 0.55);
        s += `<path transform="${g}" d="M${pt(F.bx - hw, y)} Q${pt(F.bx, y + 1.5)} ${pt(F.bx + hw, y)}" fill="none" stroke="${T.shade}" stroke-width="1" stroke-linecap="round"/>`;
      });
    });
    // palm: light pad on the little-finger side
    if (n < 5) s += `<path d="M72,100 C77,96 85,98.5 86.4,106 C87.6,114 82.5,122 75.5,124 C70.5,125.2 68.4,120 68.8,114 C69.2,108 69.6,103 72,100 Z" fill="${T.hi}" opacity="0.7"/>`;
    if (n === 5) {
      s += `<path d="M46,84.5 C55,80.5 70,80.5 79,83 C84.6,84.6 86.4,91 86.2,99.5 C86,108.5 82.6,117 75.6,122 C70.6,125.4 65,126.2 61,125.6 C58.4,116.5 53.4,104.6 45.4,95 C42.6,91.6 42.4,86.6 46,84.5 Z" fill="${T.hi}" opacity="0.6"/>`;
      s += `<path d="M5.5,64 C10.5,62.8 17,66.2 22.5,72" fill="none" stroke="${T.hi}" stroke-width="2.6" stroke-linecap="round" opacity="0.9"/>`;
    }
    s += `</g>`;

    // the palm crease of the open hand
    if (n === 5) s += `<path d="${taper('M33.6,84.5 C42,92.5 51,106 55.5,124.5', u => 1.7 * Math.pow(Math.sin(Math.PI * Math.min(1, 0.15 + u * 0.95)), 0.5))}" fill="${T.line}"/>`;
    // folded fingers (their shadow on the palm first), then the thumb across them
    if (folded.length) s += `<g clip-path="url(#${id}s)" fill="${T.shade}">${folded.map(k => `<path d="${hull(...FD[k])}" transform="translate(1.2 2.4)"/>`).join('')}</g>`;
    folded.forEach((k, i) => {
      const d = hull(...FD[k]), cid = `${id}f${i}`;
      const [x1, y1, r1] = FD[k];
      s += `<clipPath id="${cid}"><path d="${d}"/></clipPath>`;
      s += `<g clip-path="url(#${cid})"><path d="${d}" fill="${T.shade}"/><path d="${d}" fill="${T.base}" transform="translate(-2 -1.2)"/>` +
           `<ellipse cx="${f(x1 - r1 * 0.35)}" cy="${f(y1 - r1 * 0.35)}" rx="${f(r1 * 0.32)}" ry="${f(r1 * 0.5)}" fill="${T.hi}" transform="rotate(25 ${f(x1)} ${f(y1)})"/></g>`;
      s += `<path d="${d}" fill="none" stroke="${T.line}" stroke-width="1.2" stroke-linejoin="round"/>`;
    });
    if (n < 5) {
      const t = thumbFold(THUMB[n]), cid = `${id}t`;
      s += `<clipPath id="${cid}"><path d="${t.fill}"/></clipPath><clipPath id="${id}p"><path d="${PALM}"/></clipPath>`;
      s += `<g clip-path="url(#${id}p)"><path d="${t.edge}" fill="none" stroke="${T.shade}" stroke-width="5" transform="translate(1.2 2.8)"/></g>`;
      s += `<g clip-path="url(#${id}p)"><g clip-path="url(#${cid})"><path d="${t.fill}" fill="${T.shade}"/><path d="${t.fill}" fill="${T.base}" transform="translate(-1.2 -2.6)"/>` +
           `<path d="${t.edge}" fill="none" stroke="${T.hi}" stroke-width="2.6" transform="translate(0.4 3)" opacity="0.9"/>` +
           `<ellipse cx="37" cy="111" rx="5" ry="9" transform="rotate(18 37 111)" fill="${T.hi}" opacity="0.7"/></g></g>`;
      s += `<path d="${t.edge}" fill="none" stroke="${T.line}" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round"/>`;
      s += `<path d="${taper(t.crease, u => 1.3 * Math.pow(1 - u, 0.7))}" fill="${T.line}"/>`;
    }

    const dx = (opt.dx ?? DX[n]);                   // centers the drawing in the box
    if (dx) s = `<g transform="translate(${dx} 0)">${s}</g>`;
    if (side === 'R') s = `<g transform="translate(${W} 0) scale(-1 1)">${s}</g>`;
    const label = `${n === 0 ? 'a fist, 0 fingers' : n + (n === 1 ? ' finger' : ' fingers')} up`;
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" role="img" aria-label="${label}"${opt.attrs ? ' ' + opt.attrs : ''}>${s}</svg>`;
  }
  root.HANDS = { hand, TONES };
  if (typeof module !== 'undefined') module.exports = root.HANDS;
})(typeof window !== 'undefined' ? window : globalThis);
