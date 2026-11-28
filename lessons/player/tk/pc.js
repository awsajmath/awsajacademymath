/* Tool kit, planned tools batch C shared helpers: geoboard, paperfold, partition, matchline.
   Loaded by tools.js after tk/tk.js, tk/w1a.js and tk/w2.js (it uses AwsajW1.fracSVG and AwsajW2.pic) and before those tool files;
   adds tk/pc.css. Additive: the shell (tk.js) is not changed. Gives these tools: fraction words ("3 quarters"), stacked fractions
   in SVG (never a slash), the extra pictures matchline needs (counter, cookie, balloon, sweet, banana, bun, saucer), polygon
   helpers (area, point in polygon, segments crossing). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2 || window.AwsajPC) return;
  const ME = (document.currentScript && document.currentScript.src) || '';
  if (ME && !document.querySelector('link[href*="tk/pc.css"]')) {
    const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = ME.replace(/pc\.js(\?.*)?$/, 'pc.css'); (document.head || document.documentElement).appendChild(l);
  }
  /* fraction words: denWord(4) "quarter", denWord(4, true) "quarters"; fracWords(3, 4) "3 quarters"; fracWords(4, 4) "4 quarters" */
  const ORD = { 2: 'half', 3: 'third', 4: 'quarter', 5: 'fifth', 6: 'sixth', 7: 'seventh', 8: 'eighth', 9: 'ninth', 10: 'tenth', 11: 'eleventh', 12: 'twelfth',
    13: 'thirteenth', 14: 'fourteenth', 15: 'fifteenth', 16: 'sixteenth', 20: 'twentieth', 100: 'hundredth' };
  function denWord(d, many) {
    if (d === 1) return many ? 'wholes' : 'whole';
    let w = ORD[d]; if (!w) { const t = d % 10, h = d % 100; w = d + (t === 1 && h !== 11 ? 'st' : t === 2 && h !== 12 ? 'nd' : t === 3 && h !== 13 ? 'rd' : 'th'); }
    return many ? (w === 'half' ? 'halves' : w + 's') : w;
  }
  const fracWords = (n, d) => `${n} ${denWord(d, n !== 1)}`;
  const fracSVG = (x, y, n, d, size, cls) => W1.fracSVG(x, y, n, d, size, cls || 't-ink');
  /* polygons: points [[x, y], ...] */
  const area = pts => { let a = 0; for (let i = 0; i < pts.length; i++) { const p = pts[i], q = pts[(i + 1) % pts.length]; a += p[0] * q[1] - q[0] * p[1]; } return a / 2; };
  const inPoly = (pts, x, y) => { let c = false; for (let i = 0, j = pts.length - 1; i < pts.length; j = i++) { const [xi, yi] = pts[i], [xj, yj] = pts[j]; if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) c = !c; } return c; };
  const cross = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]);
  const segX = (a, b, c, d) => { const d1 = cross(c, d, a), d2 = cross(c, d, b), d3 = cross(a, b, c), d4 = cross(a, b, d); return ((d1 > 0 && d2 < 0) || (d1 < 0 && d2 > 0)) && ((d3 > 0 && d4 < 0) || (d3 < 0 && d4 > 0)); };
  const pstr = pts => pts.map(p => `${Math.round(p[0] * 100) / 100},${Math.round(p[1] * 100) / 100}`).join(' ');
  /* the extra pictures (100 × 100 box), outlines in the kit's ink colour (#1d2a3a is swapped for the theme's edge by w2.css) */
  const E = '#1d2a3a';
  const XPIC = {
    counter: f => `<circle cx="50" cy="50" r="40" fill="${f}" stroke="${E}" stroke-width="4"/><circle cx="50" cy="50" r="26" fill="none" stroke="${E}" stroke-width="2" opacity=".35"/>`,
    cookie: f => `<circle cx="50" cy="50" r="40" fill="${f}" stroke="${E}" stroke-width="4"/>` + [[36, 38], [60, 34], [52, 58], [34, 62], [66, 60]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="5" fill="#5a3515"/>`).join(''),
    balloon: f => `<ellipse cx="50" cy="40" rx="28" ry="34" fill="${f}" stroke="${E}" stroke-width="4"/><path d="M50 74 l-5 7 h10 z" fill="${f}" stroke="${E}" stroke-width="3"/><path d="M50 81 q-8 9 0 17" fill="none" stroke="${E}" stroke-width="3"/>`,
    sweet: f => `<path d="M8 50 l16 -14 v28 z M92 50 l-16 -14 v28 z" fill="${f}" stroke="${E}" stroke-width="4" stroke-linejoin="round"/><circle cx="50" cy="50" r="27" fill="${f}" stroke="${E}" stroke-width="4"/><path d="M38 40 q12 -8 24 0" fill="none" stroke="#fff" stroke-width="4" opacity=".7"/>`,
    banana: f => `<path d="M18 30 q6 44 52 46 q16 0 22 -8 q-34 4 -50 -40 z" fill="${f}" stroke="${E}" stroke-width="4" stroke-linejoin="round"/><path d="M14 26 l8 6" stroke="${E}" stroke-width="5" stroke-linecap="round"/>`,
    bun: f => `<path d="M10 62 q0 -40 40 -40 q40 0 40 40 z" fill="${f}" stroke="${E}" stroke-width="4" stroke-linejoin="round"/><rect x="10" y="62" width="80" height="14" rx="6" fill="${f}" stroke="${E}" stroke-width="4"/><path d="M34 38 l5 -3 M50 34 l5 -3 M64 40 l5 -3" stroke="#fff3cf" stroke-width="4" stroke-linecap="round"/>`,
    saucer: f => `<ellipse cx="50" cy="56" rx="44" ry="18" fill="${f}" stroke="${E}" stroke-width="4"/><ellipse cx="50" cy="52" rx="20" ry="7" fill="none" stroke="${E}" stroke-width="3" opacity=".5"/>`,
  };
  const XCOL = { counter: '#e5484d', cookie: '#d9a066', balloon: '#e5484d', sweet: '#ec7fb0', banana: '#f5c518', bun: '#e0a458', saucer: '#9fc6e8' };
  const KINDS = () => [...new Set(W2.KINDS().concat(Object.keys(XPIC)))];
  const kindCol = k => XCOL[k] || W2.COLN[W2.KIND_COL[k] || 'red'] || '#e5484d';
  function pic(kind, fill, x, y, s) {
    if (XPIC[kind]) return `<svg class="w2-pic" x="${x}" y="${y}" width="${s}" height="${s}" viewBox="0 0 100 100" overflow="visible">${XPIC[kind](fill)}</svg>`;
    return W2.pic(kind, fill, x, y, s);
  }
  const hasKind = k => !!XPIC[k] || W2.KINDS().includes(k);
  window.AwsajPC = { denWord, fracWords, fracSVG, area, inPoly, segX, pstr, pic, KINDS, kindCol, hasKind };
})();
