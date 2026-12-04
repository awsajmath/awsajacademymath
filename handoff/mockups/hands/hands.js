/* Original counting-hand set, 0 to 5 (0 = fist). Palm toward the viewer, wrist at the bottom.
   1 index; 2 index + middle in a V; 3 adds ring; 4 all four fingers, thumb folded across the palm; 5 open hand,
   thumb out. Folded fingers curl down into the palm (nails show at the bottom), the thumb rests across them.
   hand(n, {tone: 'light' | 'brown' | 'dark', side: 'R' | 'L'}) returns an SVG string (viewBox 108 x 140).
   side 'R' = right hand: thumb on the viewer's right. 'L' = left hand (mirror image). */
(function (root) {
  const TONES = {
    light: { skin: '#F7D7BC', line: '#B9805C', crease: '#C99878', nail: '#FBE9DD' },
    brown: { skin: '#C98E62', line: '#7E4C2C', crease: '#946240', nail: '#E2B795' },
    dark:  { skin: '#7B4B2F', line: '#3C2214', crease: '#4F2F1D', nail: '#A87658' },
  };
  // fingers, little to index (index sits next to the thumb): base x, top y when up, width
  const F = [
    { k: 'little', x: 29.5, top: 27, w: 11.6 },
    { k: 'ring',   x: 43,   top: 12, w: 12.8 },
    { k: 'middle', x: 56.5, top: 6,  w: 13.2 },
    { k: 'index',  x: 70,   top: 13, w: 12.8 },
  ];
  const BASE = 66;                          // where a raised finger meets the palm
  // which fingers are up, and their tilt in degrees (negative = toward the little-finger side)
  const POSE = {
    0: {},
    1: { index: 2 },
    2: { middle: -9, index: 11 },
    3: { ring: -9, middle: 0, index: 9 },
    4: { little: -11, ring: -4, middle: 2, index: 9 },
    5: { little: -12, ring: -5, middle: 1, index: 8 },
  };
  const f1 = v => +v.toFixed(2);
  function capsule(x, y1, y2, w) {          // a vertical finger: round tip at y1, square foot at y2
    const r = w / 2;
    return `M${f1(x - r)},${f1(y2)} L${f1(x - r)},${f1(y1 + r)} A${f1(r)},${f1(r)} 0 0 1 ${f1(x + r)},${f1(y1 + r)} L${f1(x + r)},${f1(y2)} Z`;
  }
  function hand(n, opt = {}) {
    const T = TONES[opt.tone || 'light'], side = opt.side || 'R', sw = opt.stroke || 2.6;
    const pose = POSE[Math.max(0, Math.min(5, n | 0))];
    const sil = [];                         // silhouette parts: outlined as one shape
    const over = [];                        // drawn on top with their own outline (folded parts)
    const det = [];                         // creases
    const C = `stroke="${T.crease}" stroke-width="1.3" fill="none" stroke-linecap="round"`;
    // palm and wrist (wrist runs off the bottom edge: no line there)
    sil.push(`<path d="M22,74 Q22,58 36,58 L66,58 Q80,58 80,72 L80,92 Q80,112 68,122 L68,150 L32,150 L32,122 Q22,112 22,96 Z"/>`);
    // raised fingers
    F.forEach(f => {
      if (!(f.k in pose)) return;
      const a = pose[f.k], len = BASE - f.top;
      const g = `transform="rotate(${a} ${f.x} ${BASE + 6})"`;
      sil.push(`<path ${g} d="${capsule(f.x, f.top, BASE + 10, f.w)}"/>`);
      const y1 = f.top + len * 0.36, y2 = f.top + len * 0.68;       // finger joint creases (palm side)
      det.push(`<g ${g}><path ${C} d="M${f1(f.x - f.w * 0.28)},${f1(y1)} Q${f.x},${f1(y1 + 1.4)} ${f1(f.x + f.w * 0.28)},${f1(y1)}"/>` +
               `<path ${C} d="M${f1(f.x - f.w * 0.3)},${f1(y2)} Q${f.x},${f1(y2 + 1.6)} ${f1(f.x + f.w * 0.3)},${f1(y2)}"/></g>`);
    });
    // thumb out (5): from the base of the palm, out to the side
    if (n >= 5) {
      sil.push(`<path transform="rotate(38 80 98)" d="${capsule(80, 56, 104, 14)}"/>`);
      det.push(`<path ${C} transform="rotate(38 80 98)" d="M75.5,78 Q80,79.6 84.5,78"/>`);
    }
    // folded fingers: curled down into the palm, nails at the bottom
    F.forEach(f => {
      if (f.k in pose) return;
      const w = f.w + 0.4, x = f.x, top = 52, bot = 84;
      over.push(`<rect x="${f1(x - w / 2)}" y="${top}" width="${f1(w)}" height="${bot - top}" rx="${f1(w / 2)}" fill="${T.skin}" stroke="${T.line}" stroke-width="${sw}"/>` +
                `<path ${C} d="M${f1(x - w * 0.32)},${top + 12} Q${x},${top + 13.6} ${f1(x + w * 0.32)},${top + 12}"/>` +
                `<rect x="${f1(x - w * 0.28)}" y="${bot - 9.5}" width="${f1(w * 0.56)}" height="7" rx="3" fill="${T.nail}" stroke="${T.crease}" stroke-width="1"/>`);
    });
    // palm creases
    det.push(`<path ${C} d="M25,82 Q40,90 56,84"/>`);
    det.push(`<path ${C} d="M63,121 Q55,104 66,86"/>`);
    // thumb folded: across the folded fingers (1 to 3, fist) or across the palm under the raised fingers (4)
    let thumb = '';
    if (n < 5) {
      const across = n === 4 ? { x1: 80, y1: 104, x2: 30, y2: 86 } : { x1: 80, y1: 104, x2: 33, y2: 79 };
      const ang = Math.atan2(across.y2 - across.y1, across.x2 - across.x1) * 180 / Math.PI;
      const L = Math.hypot(across.x2 - across.x1, across.y2 - across.y1), w = 14.5;
      // drawn lying along +x, then turned into place: base at (0,0), tip at (L,0)
      thumb = `<g transform="translate(${across.x1} ${across.y1}) rotate(${f1(ang)})">` +
        `<path d="M-4,${-w / 2} L${f1(L - w / 2)},${-w / 2} A${w / 2},${w / 2} 0 0 1 ${f1(L - w / 2)},${w / 2} L-4,${w / 2} Z" fill="${T.skin}" stroke="${T.line}" stroke-width="${sw}"/>` +
        `<rect x="${f1(L - 10.5)}" y="-3.6" width="8" height="7.2" rx="3.2" fill="${T.nail}" stroke="${T.crease}" stroke-width="1"/>` +
        `<path ${C} d="M${f1(L * 0.5)},${-w * 0.32} Q${f1(L * 0.5 + 1.5)},0 ${f1(L * 0.5)},${w * 0.32}"/></g>` +
        // the thumb's root, the soft pad at the base of the palm, covers the end of the folded thumb
        `<path d="M68,121 Q80,112 80,94 L80,92" fill="none" stroke="${T.line}" stroke-width="${sw}" stroke-linecap="round"/>` +
        `<path d="M66.6,119.6 Q78.6,111 78.6,94 L66.6,94 Z" fill="${T.skin}"/>`;
    }
    const silD = sil.join('');
    let body = `<g stroke="${T.line}" stroke-width="${sw * 2}" stroke-linejoin="round" fill="${T.line}">${silD}</g>` +
               `<g fill="${T.skin}">${silD}</g>` + det.join('') + over.join('') + thumb;
    if (side === 'L') body = `<g transform="translate(104 0) scale(-1 1)">${body}</g>`;
    const label = `${n === 0 ? 'a fist, 0 fingers' : n + (n === 1 ? ' finger' : ' fingers')} up`;
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 0 108 140" role="img" aria-label="${label}"${opt.attrs ? ' ' + opt.attrs : ''}>` +
           `<clipPath id="cp${uid}"><rect x="-2" y="0" width="108" height="140"/></clipPath><g clip-path="url(#cp${uid++})">${body}</g></svg>`;
  }
  let uid = 0;
  root.HANDS = { hand, TONES };
  if (typeof module !== 'undefined') module.exports = root.HANDS;
})(typeof window !== 'undefined' ? window : globalThis);
