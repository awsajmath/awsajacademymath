/* The pictures of the "Exit ticket corrections" page that are not base-ten blocks (exitcorrections.js draws those): fractions, clocks, money, arrays,
   shapes, angles, graphs, number lines with ticks, rulers, tables, grids ... One small list of numbers per picture; the Python names are in
   lessons/_kit/exit_corrections/kit.py. Loaded by exitcorrections.js only when a lesson has corrections.
   window.AwsajExitPics = { draw(p) -> [width, height, svg inside] or null, frac(text) } */
(function () {
  'use strict';
  if (window.AwsajExitPics) return;
  const BL = '#7A9AC2', BD = '#1F4E8C', YE = '#F6C96A', PE = '#F2C8A0', INK = '#1A1614', RED = '#C62828', ANS = '#0D47A1', LT = '#EAF1FB', HI = '#FFF1C9', GN = '#8DBB8F', GR = '#D6CDBD';
  const COL = { b: BL, y: YE, r: '#E58A84', g: GN, p: '#B79AD0', o: '#F0A45D', w: '#fff', n: '#A9A29A', k: '#5B534C', l: LT, h: HI }, col = c => COL[c] || c || BL;
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const r1 = v => Math.round(v * 10) / 10, len = s => [...String(s)].reduce((a, c) => a + (/[ilI.,:'’ ]/.test(c) ? .36 : /[mwMW%]/.test(c) ? .88 : .58), 0);
  const plain = (x, y, s, z, c, an, e) => `<text x="${r1(x)}" y="${r1(y)}" font-size="${z}" fill="${c || INK}" text-anchor="${an || 'middle'}" font-family="Andika,Lexend,sans-serif" font-weight="700" ${e || ''}>${esc(s)}</text>`;
  const FR = /^([+−×÷=<>] ?(?:\d+ )?|−?\d+ )?(\d+|\?)\/(\d+|\?)$/;
  // text; "3/4" and "2 3/4" are written one number over the other. y = the baseline
  function T(x, y, s, z, c, an) {
    s = String(s == null ? '' : s); const m = s.match(FR); if (!m) return plain(x, y, s, z, c, an);
    const f = z * .78, w = Math.max(len(m[2]), len(m[3])) * f + 4, p = m[1] ? m[1].trim() : '', pw = p ? len(p) * z + 4 : 0, x0 = an === 'start' ? x : an === 'end' ? x - w - pw : x - (w + pw) / 2, mid = x0 + pw + w / 2, k = y - z * .34;
    return (p ? plain(x0 + pw / 2 - 2, y, p, z, c) : '') + plain(mid, k - 4, m[2], f, c) + `<path d="M${r1(mid - w / 2)} ${r1(k)}h${r1(w)}" stroke="${c || INK}" stroke-width="2.4"/>` + plain(mid, k + f * .86, m[3], f, c);
  }
  const wide = (s, z) => { const m = String(s).match(FR); return m ? (m[1] ? len(m[1].trim()) * z + 4 : 0) + Math.max(len(m[2]), len(m[3])) * z * .78 + 4 : len(s) * z; };
  const X = (x, y, w, h) => `<path d="M${r1(x - 2)} ${r1(y - 2)}L${r1(x + w + 2)} ${r1(y + h + 2)}M${r1(x + w + 2)} ${r1(y - 2)}L${r1(x - 2)} ${r1(y + h + 2)}" stroke="${RED}" stroke-width="3.5" fill="none"/>`;
  const box = (x, y, w, h, f, k, e) => `<rect x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" fill="${f}" stroke="${INK}" stroke-width="${k || 2}" ${e || ''}/>`;
  const pol = (cx, cy, r, a) => [r1(cx + r * Math.cos(a)), r1(cy + r * Math.sin(a))];
  const D2 = Math.PI / 180;

  /* fraction bars: r = [[shaded, parts, word, color, crossed out]]; more than 1 whole = more bars in the row */
  function fbars(p) {
    const H = p.r.length > 3 ? 32 : 40, lw = Math.max(0, ...p.r.map(r => (r[2] ? wide(r[2], 24) + 12 : 0))), wh = Math.max(...p.r.map(r => Math.max(p.w || 1, Math.ceil(r[0] / r[1])))), W = wh > 1 ? Math.max(120, 300 / wh) : 260; let s = '', y = 4;
    p.r.forEach(([n, d, t, c, x]) => { if (t) s += T(lw - 10, y + H / 2 + 9, t, 24, INK, 'end'); const rw = Math.max(p.w || 1, Math.ceil(n / d));
      for (let i = 0; i < rw; i++) { const a = lw + 3 + i * (W + 10); for (let k = 0; k < d; k++) { const on = i * d + k < n; s += box(a + k * W / d, y, W / d, H, on ? col(c || 'b') : '#fff', 1.6); if (on && x && i * d + k >= n - x) s += X(a + k * W / d + 3, y + 5, W / d - 6, H - 10); } s += box(a, y, W, H, 'none', 3); }
      y += H + 14; });
    return [lw + wh * (W + 10) - 4, y - 8, s];
  }
  /* fraction circles: r = [[shaded, parts, word, color]] */
  function fcircles(p) {
    const R = p.r.length > 3 ? 40 : 54; let s = '', x = 4;
    p.r.forEach(([n, d, t, c]) => { const cx = x + R, cy = R + 4; if (d === 1) s += `<circle cx="${cx}" cy="${cy}" r="${R}" fill="${n ? col(c) : '#fff'}" stroke="${INK}" stroke-width="3"/>`;
      else { for (let k = 0; k < d; k++) { const a = pol(cx, cy, R, (k / d - .25) * 2 * Math.PI), b = pol(cx, cy, R, ((k + 1) / d - .25) * 2 * Math.PI); s += `<path d="M${cx} ${cy}L${a}A${R} ${R} 0 0 1 ${b}Z" fill="${k < n ? col(c) : '#fff'}" stroke="${INK}" stroke-width="2.4"/>`; } }
      if (t) s += T(cx, 2 * R + 34, t, 24); x += 2 * R + 16; });
    return [x - 12, 2 * R + (p.r.some(r => r[2]) ? 50 : 8), s];
  }
  /* clocks: r = [[hour, minute, word]]; hi = 'h' or 'm' the hand to look at; five = 5, 10, 15 ... outside */
  function clocks(p) {
    const R = p.r.length > 2 ? 60 : 72, o = p.five ? 22 : 4; let s = '', x = 0;
    p.r.forEach(([h, m, t]) => { const cx = x + R + o, cy = R + o; s += `<circle cx="${cx}" cy="${cy}" r="${R}" fill="#fff" stroke="${INK}" stroke-width="3.5"/>`;
      for (let i = 0; i < 60; i++) { const a = (i * 6 - 90) * D2, b = pol(cx, cy, R - 2, a), c = pol(cx, cy, R - (i % 5 ? 5 : 9), a); s += `<path d="M${b}L${c}" stroke="${INK}" stroke-width="${i % 5 ? 1 : 2.4}"/>`; }
      for (let i = 1; i <= 12; i++) { const a = (i * 30 - 90) * D2, b = pol(cx, cy, R - 20, a); s += plain(b[0], b[1] + 6, i, R > 60 ? 17 : 13.5); if (p.five) { const q = pol(cx, cy, R + 12, a); s += plain(q[0], q[1] + 5, i * 5 % 60 || (p.five === 2 ? 60 : 0), 14, ANS); } }
      const hd = (a, l, w, c) => { const q = pol(cx, cy, l, (a - 90) * D2); return `<path d="M${cx} ${cy}L${q}" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/>`; };
      if (m != null) s += hd(m * 6, R - 13, 5, p.hi === 'm' ? RED : BD); if (h != null) s += hd((h % 12) * 30 + (m || 0) / 2, R * .5, 7.5, p.hi === 'h' ? RED : INK); s += `<circle cx="${cx}" cy="${cy}" r="5" fill="${INK}"/>`;
      if (t) s += T(cx, 2 * (R + o) + 26, t, 24); x += 2 * (R + o) + 14; });
    return [x - 12, 2 * (R + o) + (p.r.some(r => r[2]) ? 36 : 2), s];
  }
  /* money: i = ['10r', '50d', '5$', '25c'] (r riyals, d dirhams, $ dollars, c cents); x = the last x are taken away; notes from 1 riyal or 1 dollar up */
  function money(p) {
    let s = '', x = 3, y = 3, w = 0; const lim = p.i.length > 6 ? 330 : 280;
    p.i.forEach((v, k) => { const n = parseFloat(v), u = v.replace(/[\d.]/g, ''), coin = u === 'd' || u === 'c', ww = coin ? 50 : 92; if (x + ww > lim) { x = 3; y += 58; }
      if (coin) s += `<circle cx="${x + 23}" cy="${y + 24}" r="22" fill="#D9D4CB" stroke="${INK}" stroke-width="2.4"/><circle cx="${x + 23}" cy="${y + 24}" r="18" fill="none" stroke="#8A8178"/>` + plain(x + 23, y + 25, n, 18) + plain(x + 23, y + 37, u === 'd' ? 'dirhams' : 'cents', 8.5);
      else s += box(x, y + 2, 86, 44, { 1: '#CFE3CF', 5: '#D9E8B8', 10: '#CBDDF2', 20: '#E6D3EE', 50: '#F3C9CB', 100: '#BFE0DD', 200: '#F3DDB3', 500: '#C7CDEB' }[n] || LT, 2.2, 'rx="5"') + plain(x + 43, y + 27, (u === '$' ? '$' : '') + n, 23) + (u === '$' ? '' : plain(x + 43, y + 40, n === 1 ? 'riyal' : 'riyals', 10.5));
      if (k >= p.i.length - (p.x || 0)) s += X(x, y + 4, ww - 8, 40); x += ww; w = Math.max(w, x); });
    return [w, y + 52, s];
  }
  /* small things to count */
  function thing(t, x, y, z, c) { // a z by z picture
    const m = x + z / 2, n = y + z / 2, f = col(c), k = `stroke="${INK}" stroke-width="1.6"`;
    if (t === 'star') { let d = ''; for (let i = 0; i < 10; i++) d += (i ? 'L' : 'M') + pol(m, n + 1, i % 2 ? z * .21 : z * .5, (i * 36 - 90) * D2); return `<path d="${d}Z" fill="${col(c || 'y')}" ${k}/>`; }
    if (t === 'cube' || t === 'sq') return `<rect x="${r1(x + 1)}" y="${r1(y + 1)}" width="${z - 2}" height="${z - 2}" rx="2" fill="${f}" ${k}/>`;
    if (t === 'tri') return `<path d="M${r1(m)} ${r1(y + 1)}L${r1(x + z - 1)} ${r1(y + z - 1)}H${r1(x + 1)}Z" fill="${f}" ${k}/>`;
    if (t === 'apple') return `<path d="M${r1(m)} ${r1(y + z * .3)}C${r1(x + z * .1)} ${r1(y + z * .05)} ${r1(x - z * .1)} ${r1(y + z * .8)} ${r1(m)} ${r1(y + z * .96)}C${r1(x + z * 1.1)} ${r1(y + z * .8)} ${r1(x + z * .9)} ${r1(y + z * .05)} ${r1(m)} ${r1(y + z * .3)}" fill="${col(c || 'r')}" ${k}/><path d="M${r1(m)} ${r1(y + z * .3)}q0 -${r1(z * .2)} ${r1(z * .14)} -${r1(z * .26)}" fill="none" stroke="#5a3417" stroke-width="2.4"/>`;
    if (t === 'box') return `<path d="M${r1(x + 1)} ${r1(y + z * .35)}h${z - 2}v${r1(z * .6)}h-${z - 2}Z" fill="${col(c || 'o')}" ${k}/><path d="M${r1(x + 1)} ${r1(y + z * .35)}l${r1(z * .2)} -${r1(z * .25)}h${r1(z * .55)}l${r1(z * .2)} ${r1(z * .25)}" fill="${col(c || 'o')}" ${k}/>`;
    if (t === 'cup') return `<path d="M${r1(x + z * .12)} ${r1(y + z * .1)}h${r1(z * .62)}l-${r1(z * .1)} ${r1(z * .8)}h-${r1(z * .42)}Z" fill="${f}" ${k}/><path d="M${r1(x + z * .72)} ${r1(y + z * .28)}q${r1(z * .3)} ${r1(z * .15)} -${r1(z * .05)} ${r1(z * .38)}" fill="none" ${k}/>`;
    if (t === 'heart') return `<path d="M${r1(m)} ${r1(y + z * .92)}C${r1(x - z * .3)} ${r1(y + z * .4)} ${r1(x + z * .2)} ${r1(y - z * .1)} ${r1(m)} ${r1(y + z * .3)}C${r1(x + z * .8)} ${r1(y - z * .1)} ${r1(x + z * 1.3)} ${r1(y + z * .4)} ${r1(m)} ${r1(y + z * .92)}Z" fill="${col(c || 'r')}" ${k}/>`;
    if (t === 'pencil') return `<path d="M${r1(x + z * .35)} ${r1(y + z)}V${r1(y + z * .25)}L${r1(m)} ${r1(y)}L${r1(x + z * .65)} ${r1(y + z * .25)}V${r1(y + z)}Z" fill="${col(c || 'y')}" ${k}/>`;
    return `<circle cx="${r1(m)}" cy="${r1(n)}" r="${r1(z / 2 - 1)}" fill="${f}" ${k}/>`;
  }
  /* rows of things: r = [[how many, thing, color, word, crossed out]]; num = write 1, 2, 3 under; match = lines between row 1 and row 2; ten = a gap after 5 */
  function rows(p) {
    const most = Math.max(...p.r.map(r => r[0])), per = p.per || (most > 12 ? 10 : 12), z = p.z || (most > 10 ? 24 : 32), g = 7, lw = Math.max(0, ...p.r.map(r => (r[3] ? len(r[3]) * 20 + 10 : 0))); let s = '', y = 4, w = 0; const at = [];
    p.r.forEach(([n, t, c, l, x], q) => { const lines = Math.max(1, Math.ceil(n / per)), st = z + g + (p.num ? 20 : 0); if (l) s += plain(lw - 8, y + z / 2 + 7, l, 20, INK, 'end');
      for (let i = 0; i < n; i++) { const a = lw + 3 + (i % per) * (z + g) + (p.gap && i % per >= p.gap ? 10 : 0), b = y + Math.floor(i / per) * st; s += thing(t, a, b, z, c); if (i >= n - (x || 0)) s += X(a + 2, b + 2, z - 4, z - 4); if (p.num) s += plain(a + z / 2, b + z + 18, (p.num === 1 ? 0 : p.num - 1) + i + 1, 17, ANS); if (!q) at.push([a + z / 2, b + z]); else if (p.match && q === 1 && at[i]) s = `<path d="M${at[i]}L${a + z / 2} ${b}" stroke="${BD}" stroke-width="3"/>` + s; w = Math.max(w, a + z); }
      y += lines * st + (p.match ? 26 : 8); });
    return [w + 4, y - (p.match ? 26 : 8) + 2, s];
  }
  /* an array: r rows of c; s = first s rows in another color (or s columns with by = 'c'); sq = squares that touch; x = the last x crossed out; lb = numbers at the side */
  function array(p) {
    const z = Math.min(30, 200 / Math.max(p.r, p.c * .7)), g = p.sq ? 0 : Math.min(6, z * .2), lb = p.lb ? 30 : 0; let s = '';
    for (let i = 0; i < p.r; i++) for (let j = 0; j < p.c; j++) { const a = lb + 4 + j * (z + g) + (p.s && p.by === 'c' && !p.sq && j >= p.s ? 10 : 0), b = lb + 4 + i * (z + g) + (p.s && p.by !== 'c' && !p.sq && i >= p.s ? 10 : 0), on = p.s && (p.by === 'c' ? j >= p.s : i >= p.s), k = i * p.c + j, c = p.fill != null && k >= p.fill ? 'w' : on ? 'y' : 'b';
      s += p.sq ? box(a, b, z, z, col(c), 1.5) : thing(p.t || 'c', a, b, r1(z), c); if (k >= p.r * p.c - (p.x || 0)) s += X(a + 3, b + 3, z - 6, z - 6); if (p.num) s += plain(a + z / 2, b + z / 2 + z * .19, k + 1, r1(z * .5), INK); }
    const w = lb + 8 + p.c * (z + g) - g + (p.s && p.by === 'c' && !p.sq ? 10 : 0), h = lb + 8 + p.r * (z + g) - g + (p.s && p.by !== 'c' && !p.sq ? 10 : 0);
    if (lb) s += plain(lb + (w - lb) / 2, 24, p.lb[1] == null ? p.c : p.lb[1], 23, ANS) + plain(13, lb + (h - lb) / 2 + 8, p.lb[0] == null ? p.r : p.lb[0], 23, ANS);
    return [w, h, s];
  }
  /* equal groups: g = [3, 3, 3] things in each ring; t thing; w = words under each ring */
  function groups(p) {
    const n = p.g.length, most = Math.max(1, ...p.g), cols = Math.ceil(Math.sqrt(most)), z = most > 6 ? 15 : 20, R = Math.max(30, cols * (z + 4) * .74 + 6), per = n > 4 ? Math.ceil(n / 2) : n, wd = p.w ? 28 : 0; let s = '';
    p.g.forEach((k, i) => { const cx = 4 + R + (i % per) * (2 * R + 12), cy = 4 + R + Math.floor(i / per) * (2 * R + 10 + wd); s += `<circle cx="${r1(cx)}" cy="${r1(cy)}" r="${r1(R)}" fill="${LT}" stroke="${BD}" stroke-width="3"/>`;
      const c = Math.ceil(Math.sqrt(k)) || 1, rr = Math.ceil(k / c); for (let q = 0; q < k; q++) { const row = Math.floor(q / c), inrow = Math.min(c, k - row * c); s += thing(p.t || 'c', cx + (q % c - inrow / 2) * (z + 4) + 2, cy + (row - rr / 2) * (z + 4) + 2, z, p.c || 'y'); }
      if (p.w) s += T(cx, cy + R + 24, Array.isArray(p.w) ? p.w[i] : p.w, 21, ANS); });
    const gw = 8 + per * (2 * R + 12) - 12, ex = p.w && per === 1 ? Math.max(0, ...[].concat(p.w).map(w => wide(w, 21) / 2 + 4 - gw / 2)) : 0; if (ex) s = `<g transform="translate(${r1(ex)} 0)">${s}</g>`;
    return [gw + 2 * ex, Math.ceil(n / per) * (2 * R + 10 + wd), s];
  }
  /* shapes in a row: i = [{t, c, l, rot, z, x, ring, dots, sq, sym}]  t: circle, triangle, right-triangle, isosceles, scalene, square, rectangle, pentagon, hexagon, octagon (or a number of sides),
     rhombus, parallelogram, trapezoid, kite, oval, half, quarter, semicircle, L, cube, prism, tri-prism, cylinder, cone, sphere, pyramid; p = [[x, y] ...] any shape from 0 to 100
     dots = mark the corners, side = write 1, 2, 3 on the sides, sym = [degrees] lines of symmetry */
  const SHP = { square: [[12, 12], [88, 12], [88, 88], [12, 88]], rectangle: [[2, 26], [98, 26], [98, 76], [2, 76]], triangle: [[50, 8], [98, 91], [2, 91]], isosceles: [[50, 2], [82, 96], [18, 96]], scalene: [[22, 12], [98, 90], [2, 90]], 'right-triangle': [[14, 6], [14, 92], [92, 92]], rhombus: [[50, 2], [86, 50], [50, 98], [14, 50]], parallelogram: [[26, 24], [98, 24], [74, 78], [2, 78]], trapezoid: [[26, 22], [74, 22], [98, 80], [2, 80]], kite: [[50, 2], [84, 34], [50, 98], [16, 34]], L: [[8, 6], [44, 6], [44, 56], [94, 56], [94, 94], [8, 94]], pentagon: 5, hexagon: 6, octagon: 8 };
  const FACE = (d, f) => `<path d="${d}" fill="${f}" stroke="${INK}" stroke-width="2.6" stroke-linejoin="round"/>`, DASH = d => `<path d="${d}" fill="none" stroke="${INK}" stroke-width="1.8" stroke-dasharray="5 4"/>`;
  function solid(t, f) {
    if (t === 'cube') return FACE('M8 32H68V92H8Z', f) + FACE('M8 32L30 10H90L68 32Z', '#fff') + FACE('M68 32L90 10V70L68 92Z', LT);
    if (t === 'prism') return FACE('M2 46H76V88H2Z', f) + FACE('M2 46L22 26H96L76 46Z', '#fff') + FACE('M76 46L96 26V68L76 88Z', LT);
    if (t === 'tri-prism') return FACE('M30 24L56 84H4Z', f) + FACE('M30 24L70 12L96 72L56 84Z', LT) + DASH('M4 84L44 72H96M44 72L70 12');
    if (t === 'cylinder') return FACE('M16 20V80A34 12 0 0 0 84 80V20', f) + `<ellipse cx="50" cy="20" rx="34" ry="12" fill="#fff" stroke="${INK}" stroke-width="2.6"/>`;
    if (t === 'cone') return FACE('M50 6L88 82A38 11 0 0 1 12 82Z', f) + DASH('M12 82A38 11 0 0 1 88 82');
    if (t === 'sphere') return `<circle cx="50" cy="50" r="42" fill="${f}" stroke="${INK}" stroke-width="2.6"/>` + DASH('M8 50A42 12 0 0 1 92 50') + `<path d="M8 50A42 12 0 0 0 92 50" fill="none" stroke="${INK}" stroke-width="1.8"/>`;
    if (t === 'pyramid') return FACE('M46 8L62 92H6Z', f) + FACE('M46 8L62 92L94 66Z', LT) + DASH('M6 92L38 66H94M38 66L46 8');
    return null;
  }
  function shape(o) {
    const f = col(o.c || 'b'), t = o.t; let s = solid(t, f), P = null; if (s) return (o.rot ? `<g transform="rotate(${o.rot} 50 50)">${s}</g>` : s) + (o.x ? X(8, 8, 84, 84) : '');
    if (t === 'circle') s = `<circle cx="50" cy="50" r="44" fill="${f}" stroke="${INK}" stroke-width="3"/>`; else if (t === 'oval') s = `<ellipse cx="50" cy="50" rx="48" ry="30" fill="${f}" stroke="${INK}" stroke-width="3"/>`;
    else if (t === 'semicircle') s = FACE('M4 72A46 46 0 0 1 96 72Z', f);
    else { P = o.p || SHP[t] || t; if (typeof P === 'number') { const n = P, a0 = n % 2 ? -90 : -90 + 180 / n; P = Array.from({ length: n }, (_, i) => pol(50, 50, 46, (a0 + i * 360 / n) * D2)); }
      s = FACE('M' + P.map(q => q.join(' ')).join('L') + 'Z', f); }
    const c = [50, 50];
    if (o.rot) { const a = o.rot * D2, R = ([x, y]) => [r1(50 + (x - 50) * Math.cos(a) - (y - 50) * Math.sin(a)), r1(50 + (x - 50) * Math.sin(a) + (y - 50) * Math.cos(a))]; s = `<g transform="rotate(${o.rot} 50 50)">${s}</g>`; if (P) P = P.map(R); }
    if (P) { const m = [P.reduce((a, q) => a + q[0], 0) / P.length, P.reduce((a, q) => a + q[1], 0) / P.length];
      if (o.sides) P.forEach((q, i) => { const e = P[(i + 1) % P.length], x = (q[0] + e[0]) / 2, y = (q[1] + e[1]) / 2, k = .74, w = Array.isArray(o.sides) ? o.sides[i] : i + 1; if (w !== '') s += plain(m[0] + (x - m[0]) * k, m[1] + (y - m[1]) * k + 6, w, Array.isArray(o.sides) ? 14 : 17, ANS); });
      if (o.dots) P.forEach((q, i) => { s += `<circle cx="${q[0]}" cy="${q[1]}" r="6.5" fill="${RED}"/>`; });
      if (o.sq) (o.sq === 1 ? P.map((_, i) => i) : o.sq).forEach(i => { const q = P[i], a = P[(i + P.length - 1) % P.length], b = P[(i + 1) % P.length], u = v => { const d = Math.hypot(v[0] - q[0], v[1] - q[1]); return [(v[0] - q[0]) / d * 13, (v[1] - q[1]) / d * 13]; }, A = u(a), B = u(b); s += `<path d="M${r1(q[0] + A[0])} ${r1(q[1] + A[1])}l${r1(B[0])} ${r1(B[1])}L${r1(q[0] + B[0])} ${r1(q[1] + B[1])}" fill="none" stroke="${RED}" stroke-width="3"/>`; }); }
    (o.sym || []).forEach(a => { const q = pol(c[0], c[1], 56, a * D2), b = pol(c[0], c[1], 56, (a + 180) * D2); s += `<path d="M${q}L${b}" stroke="${RED}" stroke-width="3" stroke-dasharray="7 5"/>`; });
    if (o.x) s += X(8, 8, 84, 84); return s;
  }
  function shapes(p) {
    const n = p.i.length, per = p.per || (n > 6 ? Math.ceil(n / 2) : n), z = p.z || (n > 6 ? 46 : n > 4 ? 56 : n > 2 ? 84 : 110), lab = p.i.some(o => o.l != null), H = z + 16 + (lab ? 28 : 0), W = Math.max(z + 16, ...p.i.map(o => wide(o.l || '', 20) + 12)); let s = '';
    p.i.forEach((o, i) => { const x = 8 + (i % per) * W + (W - 16 - z) / 2, y = 8 + Math.floor(i / per) * H, k = z * (o.z || 1); if (o.ring) s += `<rect x="${r1(x - 6)}" y="${r1(y - 6)}" width="${z + 12}" height="${z + 12}" rx="14" fill="${HI}" stroke="${RED}" stroke-width="4"/>`; if (o.t === '?') s += `<rect x="${x}" y="${y}" width="${z}" height="${z}" rx="10" fill="#fff" stroke="${INK}" stroke-width="2.5" stroke-dasharray="6 5"/>` + plain(x + z / 2, y + z * .68, '?', z * .55, RED);
      else s += `<g transform="translate(${r1(x + (z - k) / 2)} ${r1(y + (z - k) / 2)}) scale(${r1(k) / 100})">${shape(o)}</g>`; if (o.l != null) s += T(x + z / 2, y + z + 26, o.l, 20); });
    return [16 + per * W - 16 + 4, Math.ceil(n / per) * H, s];
  }
  /* angles: r = [[degrees, word, start degrees]]; pro = 1 draws a protractor; sq is drawn for 90 */
  function angles(p) {
    const n = p.r.length, L = n > 2 ? 64 : 96; let s = '', x = 4, H = 0;
    p.r.forEach(([d, t, st]) => { st = st || 0; const big = p.pro || d > 90, cx = x + (big ? L + 8 : 12), cy = L + 14; const a = pol(cx, cy, L, -st * D2), b = pol(cx, cy, L, -(st + d) * D2), low = d > 180;
      if (p.pro) { const R = L - 14; s += `<path d="M${cx - R} ${cy}A${R} ${R} 0 0 1 ${cx + R} ${cy}Z" fill="${LT}" stroke="${BD}" stroke-width="2"/>`; for (let i = 0; i <= 180; i += 10) { const q = pol(cx, cy, R, -i * D2), v = pol(cx, cy, R - (i % 30 ? 6 : 10), -i * D2); s += `<path d="M${q}L${v}" stroke="${BD}" stroke-width="1.6"/>`; if (i % 30 === 0) { const w = pol(cx, cy, R - 20, -i * D2); s += plain(w[0], w[1] + (i % 180 ? 4 : -3), i, 11, BD); } } }
      const r = 28, u = pol(cx, cy, r, -st * D2), v = pol(cx, cy, r, -(st + d) * D2);
      if (d === 90) { const m = pol(cx, cy, 20, -st * D2), k = pol(cx, cy, 20, -(st + 90) * D2); s += `<path d="M${m}L${r1(m[0] + k[0] - cx)} ${r1(m[1] + k[1] - cy)}L${k}" fill="none" stroke="${RED}" stroke-width="3.5"/>`; } else if (d === 360) s += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="${RED}" stroke-width="3.5"/>`; else s += `<path d="M${u}A${r} ${r} 0 ${d > 180 ? 1 : 0} 0 ${v}" fill="none" stroke="${RED}" stroke-width="3.5"/>`;
      s += `<path d="M${a}L${cx} ${cy}L${b}" fill="none" stroke="${INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>`; const bot = cy + (low ? L : 0); if (t) s += T(cx + (big ? 0 : L / 2 - 4), bot + 34, t, 23, INK); H = Math.max(H, bot + (t ? 50 : 10)); x += big ? 2 * L + 26 : L + 34; });
    return [x, H, s];
  }
  /* angle parts round a point or on a line: a = [degrees ...], w = words; tot 180 or 90 or 360 */
  function parts(p) {
    const R = 100, full = p.a.reduce((a, b) => a + b, 0) > 180, cx = 112, cy = 112; let at = 0, s = '', C = ['b', 'y', 'g', 'r', 'p'];
    p.a.forEach((d, i) => { const a = pol(cx, cy, R, -at * D2), b = pol(cx, cy, R, -(at + d) * D2), m = pol(cx, cy, R * .64, -(at + d / 2) * D2); s += `<path d="M${cx} ${cy}L${a}A${R} ${R} 0 ${d > 180 ? 1 : 0} 0 ${b}Z" fill="${col(C[i % 5])}" fill-opacity=".55" stroke="${INK}" stroke-width="3" stroke-linejoin="round"/>` + T(m[0], m[1] + 7, p.w ? p.w[i] : d + '°', d < 32 ? 16 : 21); at += d; });
    return [224, full ? 224 : 122, s];
  }
  /* graphs: k2 bar, dots (line plot), pic, tally, line; d = [[name, value]]; step, max; key = [picture is worth]; hi = the one to look at */
  function graph(p) {
    const n = p.d.length, hi = p.hi, T2 = p.g || 'bar'; let s = '';
    if (T2 === 'pic' || T2 === 'tally') { const lw = Math.max(...p.d.map(r => len(r[0]) * 19)) + 22, H = 36, k = p.key || 1, w = lw + Math.max(...p.d.map(r => (T2 === 'pic' ? Math.ceil(r[1] / k) * 32 : (Math.ceil(r[1] / 5)) * 44))) + 12;
      p.d.forEach(([a, v], i) => { const y = 3 + i * H; s += box(3, y, w - 6, H, hi === i ? HI : '#fff', 1.8) + plain(12, y + 25, a, 18, INK, 'start');
        if (T2 === 'tally') for (let q = 0; q < v; q++) { const g = Math.floor(q / 5), x = lw + g * 44 + (q % 5) * 8 + 6; s += q % 5 === 4 ? `<path d="M${lw + g * 44 + 1} ${y + 28}L${lw + g * 44 + 36} ${y + 8}" stroke="${INK}" stroke-width="3"/>` : `<path d="M${x} ${y + 7}v22" stroke="${INK}" stroke-width="3"/>`; }
        else { const m = Math.floor(v / k), rest = v / k - m; for (let q = 0; q < m; q++) s += thing(p.t || 'c', lw + q * 32, y + 5, 26, 'y'); if (rest) { const id = 'xp' + (++uid); s += `<clipPath id="${id}"><rect x="${lw + m * 32}" y="${y}" width="${26 * rest}" height="${H}"/></clipPath><g clip-path="url(#${id})">${thing(p.t || 'c', lw + m * 32, y + 5, 26, 'y')}</g><path d="M${r1(lw + m * 32 + 26 * rest)} ${y + 6}v24" stroke="${INK}" stroke-width="1.6"/>`; } } });
      if (T2 === 'pic') { s += plain(12, 3 + n * H + 27, 'Key:', 18, INK, 'start') + thing(p.t || 'c', 62, 3 + n * H + 8, 26, 'y') + plain(96, 3 + n * H + 27, '= ' + k, 20, ANS, 'start'); }
      return [Math.max(w, 150), 6 + n * H + (T2 === 'pic' ? 36 : 0), s]; }
    if (T2 === 'dots') { const W = Math.max(42, 300 / n), top = Math.max(...p.d.map(r => r[1])), H = Math.max(3, top) * 22 + 10; s += `<path d="M4 ${H}H${n * W + 4}" stroke="${INK}" stroke-width="3"/>`;
      p.d.forEach(([a, v], i) => { const x = 4 + i * W + W / 2; if (hi === i) s = box(x - W / 2 + 3, 0, W - 6, H + 40, HI, .01) + s; for (let q = 0; q < v; q++) s += `<path d="M${x - 7} ${H - 21 - q * 22}l14 14m0 -14l-14 14" stroke="${BD}" stroke-width="3.5"/>`; s += `<path d="M${x} ${H - 5}v10" stroke="${INK}" stroke-width="2.6"/>` + T(x, H + 28, a, 20); }); return [n * W + 8, H + 44, s]; }
    const st = p.step || 1, max = p.max || Math.ceil(Math.max(...p.d.map(r => r[1])) / st) * st, N = max / st, H = 170, x0 = 14 + len(max) * 17, W = Math.max(T2 === 'line' ? 44 : 54, 260 / n, ...p.d.map(r => len(r[0]) * 16 + 8)), y = v => 8 + H - v / max * H, every = Math.ceil(N / 10);
    for (let i = 0; i <= N; i++) s += `<path d="M${x0} ${r1(y(i * st))}h${r1(n * W)}" stroke="${GR}" stroke-width="1.4"/>` + (i % every ? '' : plain(x0 - 7, y(i * st) + 6, r1(i * st * 10) / 10, 16, INK, 'end'));
    p.d.forEach(([a, v], i) => { const x = x0 + i * W; if (T2 !== 'line') s += box(x + W * .18, y(v), W * .64, 8 + H - y(v), hi === i ? YE : BL, 2); if (hi === i) s += `<path d="M${x0} ${r1(y(v))}H${r1(x + W * .5)}" stroke="${RED}" stroke-width="3" stroke-dasharray="7 5"/>`; s += plain(x + W / 2, H + 30, a, 16); });
    if (T2 === 'line') { s += `<path d="M${p.d.map((r, i) => r1(x0 + i * W + W / 2) + ' ' + r1(y(r[1]))).join('L')}" fill="none" stroke="${BD}" stroke-width="3.5"/>`; p.d.forEach((r, i) => { s += `<circle cx="${r1(x0 + i * W + W / 2)}" cy="${r1(y(r[1]))}" r="6" fill="${hi === i ? RED : BD}"/>`; }); }
    s += `<path d="M${x0} 4V${8 + H}H${x0 + n * W}" fill="none" stroke="${INK}" stroke-width="3"/>`; return [x0 + n * W + 6, H + 38, s];
  }
  let uid = 0;
  /* a number line with ticks: a to b in steps of st; t = [[value, word]] words under the line (default all); m = [[value, word, color]] arrows above; j = [[from, to, word]] jumps */
  function ticks(p) {
    const n = Math.round((p.b - p.a) / p.st), W = p.W || 320, at = v => 24 + (v - p.a) / (p.b - p.a) * W, up = p.j ? 62 : p.m ? 54 : 6; let s = `<path d="M6 ${up + 12}H${W + 42}" stroke="${INK}" stroke-width="3"/>`;
    const big = p.big || 0; for (let i = 0; i <= n; i++) { const v = p.a + i * p.st, l = !big || Math.abs(v / big - Math.round(v / big)) < 1e-6; s += `<path d="M${r1(at(v))} ${up + (l ? 2 : 6)}V${up + (l ? 22 : 18)}" stroke="${INK}" stroke-width="${l ? 2.6 : 1.6}"/>`; }
    const every = p.t ? 1 : [1, 2, 5, 10, 20, 50].find(k => (n + 1) / k * (wide((Math.max(Math.abs(p.a), Math.abs(p.b))).toLocaleString('en-US'), 15) + 8) <= W + 20) || 100, lab = p.t || Array.from({ length: Math.floor(n / every) + 1 }, (_, i) => { i *= every; const v = +(p.a + i * p.st).toFixed(4); return [v, v < 0 ? '−' + -v : v.toLocaleString('en-US')]; }), z = lab.length > 1 ? Math.max(12, Math.min(20, 20 * Math.min(...lab.slice(1).map((r, i) => (at(r[0]) - at(lab[i][0])) / ((wide(r[1], 20) + wide(lab[i][1], 20)) / 2 + 7))))) : 20;
    lab.forEach(([v, w]) => { s += T(at(v), up + 26 + z * (FR.test(w) ? 1.15 : .8), w, r1(z), INK); });
    let lo = 0, hi = W + 48; const room = (x, w, z) => { lo = Math.min(lo, x - wide(w, z) / 2 - 4); hi = Math.max(hi, x + wide(w, z) / 2 + 4); }; lab.forEach(([v, w]) => room(at(v), w, z)); (p.m || []).forEach(([v, w]) => room(at(v), w, 21)); (p.j || []).forEach(([a, b, w]) => w && room((at(a) + at(b)) / 2, w, 18));
    (p.m || []).forEach(([v, w, c]) => { const x = at(v), k = c === 'r' ? RED : BD; s += `<path d="M${r1(x)} ${up - 24}V${up - 4}" stroke="${k}" stroke-width="4"/><path d="M${r1(x)} ${up + 2}l-7 -13h14Z" fill="${k}"/>` + T(x, up - (FR.test(w) ? 40 : 32), w, 21, k); });
    (p.j || []).forEach(([a, b, w]) => { const x = at(a), y = at(b), m = (x + y) / 2, d = Math.sign(y - x), h = Math.min(54, 20 + Math.abs(y - x) * .5); s += `<path d="M${r1(x)} ${up + 6}Q${r1(m)} ${r1(up + 6 - h * 1.5)} ${r1(y - d * 3)} ${up}" fill="none" stroke="${BD}" stroke-width="3"/><path d="M${r1(y)} ${up + 8}l${-d * 11} -7l${d * 8} -7Z" fill="${BD}"/>` + (w ? T(m, up + 2 - h * .78 - (FR.test(w) ? 9 : 0), w, 18, ANS) : ''); });
    const top = (p.m || []).some(r => FR.test(r[1])) ? 22 : (p.j || []).some(r => FR.test(r[2])) ? 14 : 0; if (lo || top) s = `<g transform="translate(${r1(-lo)} ${top})">${s}</g>`;
    return [hi - lo, top + up + 34 + z * (lab.some(r => FR.test(r[1])) ? 1.5 : .8), s];
  }
  /* hundred grids: r = [[squares shaded, word, squares in a second color]]; t = 1 cuts it in tenths only */
  function hundred(p) {
    const S = p.r.length > 2 ? 90 : 130; let s = '', x = 4; p.r.forEach(([n, t, n2]) => { const c = S / 10; for (let i = 0; i < 100; i++) { const k = Math.floor(i / 10), q = i % 10; if (i < n + (n2 || 0)) s += `<rect x="${r1(x + k * c)}" y="${r1(4 + q * c)}" width="${c}" height="${c}" fill="${i < n ? BL : YE}"/>`; }
      let d = ''; for (let i = 1; i < 10; i++) d += `M${r1(x + i * c)} 4v${S}` + (p.t ? '' : `M${x} ${r1(4 + i * c)}h${S}`); s += `<path d="${d}" stroke="${INK}" stroke-width="1"/>` + box(x, 4, S, S, 'none', 3); if (t) s += T(x + S / 2, S + 34, t, 24); x += S + 16; }); return [x - 12, S + (p.r.some(r => r[1]) ? 50 : 8), s];
  }
  /* a ruler: n long (whole units), o = [from, to] the thing over it, sub = parts of one unit, u = unit, a = first number */
  function ruler(p) {
    const n = p.n, W = 320, c = W / n, f = p.a || 0; let s = ''; if (p.o) { const x = 16 + (p.o[0] - f) * c, w = (p.o[1] - p.o[0]) * c; s += box(x, 8, w, 26, YE, 2.4, 'rx="4"') + (p.w ? plain(x + w / 2, 28, p.w, 18) : '') + `<path d="M${r1(x)} 36V52M${r1(x + w)} 36V52" stroke="${RED}" stroke-width="3" stroke-dasharray="4 3"/>`; }
    s += box(6, 50, W + 20, 54, '#FBF6EA', 2.4, 'rx="4"'); const sub = p.sub || 1; for (let i = 0; i <= n * sub; i++) { const x = 16 + i * c / sub, l = i % sub === 0 ? 20 : i % (sub / 2) === 0 ? 14 : 9; s += `<path d="M${r1(x)} 51v${l}" stroke="${INK}" stroke-width="${i % sub ? 1.3 : 2.4}"/>`; if (i % sub === 0) s += plain(x, 90, f + i / sub, n > 12 ? 13 : 17); } s += plain(W + 22, 101, p.u || 'cm', 11, INK, 'end'); return [W + 34, 108, s];
  }
  /* a table: r = rows of cells, h = 1 when row 1 is the heading, hi = [[row, column]] cells to look at */
  function table(p) {
    const n = Math.max(...p.r.map(r => r.length)), z = p.z || 24, on = (i, j) => (p.hi || []).some(c => (c[0] == null || c[0] === i) && (c[1] == null || c[1] === j)), hz = i => (p.h && !i ? Math.min(z, 17) : z), W = Array.from({ length: n }, (_, j) => Math.max(38, ...p.r.map((r, i) => wide(r[j] == null ? '' : r[j], hz(i)) + 18))); let s = '', y = 3;
    p.r.forEach((r, i) => { const fr = r.some(c => FR.test(c)), H = p.h && !i ? 32 : fr ? z * 2 + 8 : z * 1.75; let x = 3; W.forEach((w, j) => { const v = r[j] == null ? '' : r[j]; s += box(x, y, w, H, on(i, j) ? HI : p.h && !i ? LT : '#fff', 2) + T(x + w / 2, y + H / 2 + hz(i) * (fr ? .3 : .36), v, hz(i), v === '?' ? RED : on(i, j) ? ANS : INK); x += w; }); y += H; }); return [W.reduce((a, b) => a + b, 6), y + 3, s];
  }
  /* a coordinate grid: n squares wide, m high, neg = 1 for four quadrants; pt = [[x, y, word, color]], pg = [[[x, y] ...], color] shapes, ar = [[x1, y1, x2, y2]] arrows, mir = mirror line [x1, y1, x2, y2]; nonum = no numbers */
  function coords(p) {
    const n = p.n || 8, m = p.m || n, a = p.neg ? -n : 0, b = p.neg ? -m : 0, c = Math.min(26, 210 / (m - b), 320 / (n - a)), L = p.nonum ? 4 : 24, X0 = v => L + (v - a) * c, Y0 = v => 8 + (m - v) * c; let s = '', d = ''; for (let i = a; i <= n; i++) d += `M${r1(X0(i))} ${r1(Y0(b))}V${r1(Y0(m))}`; for (let i = b; i <= m; i++) d += `M${r1(X0(a))} ${r1(Y0(i))}H${r1(X0(n))}`; s += `<path d="${d}" stroke="#B9AF9F" stroke-width="1"/>`;
    const e = Math.ceil(17 / c); if (!p.nonum) { s += `<path d="M${r1(X0(a))} ${r1(Y0(0))}H${r1(X0(n))}M${r1(X0(0))} ${r1(Y0(b))}V${r1(Y0(m))}" stroke="${INK}" stroke-width="3"/>`; for (let i = a; i <= n; i += e) if (i || !p.neg) s += plain(X0(i), Y0(0) + 16, i < 0 ? '−' + -i : i, 13); for (let i = b; i <= m; i += e) if (i) s += plain(X0(0) - 5, Y0(i) + 5, i < 0 ? '−' + -i : i, 13, INK, 'end'); }
    (p.pg || []).forEach(([q, k]) => { s += `<path d="M${q.map(v => r1(X0(v[0])) + ' ' + r1(Y0(v[1]))).join('L')}Z" fill="${col(k)}" fill-opacity=".7" stroke="${INK}" stroke-width="2.6"/>`; }); if (p.mir) s += `<path d="M${r1(X0(p.mir[0]))} ${r1(Y0(p.mir[1]))}L${r1(X0(p.mir[2]))} ${r1(Y0(p.mir[3]))}" stroke="${RED}" stroke-width="3.5" stroke-dasharray="8 5"/>`;
    (p.ar || []).forEach(([x, y, u, v]) => { const g = Math.atan2(Y0(v) - Y0(y), X0(u) - X0(x)), q = [X0(u), Y0(v)], l = pol(q[0], q[1], 12, g + 2.7), r = pol(q[0], q[1], 12, g - 2.7); s += `<path d="M${r1(X0(x))} ${r1(Y0(y))}L${r1(q[0])} ${r1(q[1])}" stroke="${RED}" stroke-width="3.5"/><path d="M${r1(q[0])} ${r1(q[1])}L${l}L${r}Z" fill="${RED}"/>`; });
    (p.pt || []).forEach(([x, y, w, k]) => { s += `<circle cx="${r1(X0(x))}" cy="${r1(Y0(y))}" r="6" fill="${k ? col(k) : BD}" stroke="${INK}"/>` + (w ? plain(X0(x) + 9, Y0(y) - 7, w, 17, ANS, 'start') : ''); }); const xr = Math.max(0, ...(p.pt || []).map(q => X0(q[0]) + 9 + len(q[2] || '') * 17)); return [Math.max(X0(n) + 8, xr + 4), Y0(b) + (p.nonum ? 6 : 22), s];
  }
  /* squares colored on a grid: r = rows of letters ('bb.y' = blue, blue, empty, yellow) ; num = count the colored ones */
  function squares(p) {
    const n = Math.max(...p.r.map(r => r.length)), m = p.r.length, c = Math.min(34, 200 / m, 320 / n); let s = '', k = 0; p.r.forEach((r, i) => [...r.padEnd(n, '.')].forEach((q, j) => { if (q === ' ') return; s += `<rect x="${r1(4 + j * c)}" y="${r1(4 + i * c)}" width="${r1(c)}" height="${r1(c)}" fill="${q === '.' ? '#fff' : col(q)}" stroke="${q === '.' ? '#B9AF9F' : INK}" stroke-width="${q === '.' ? 1 : 1.6}"/>`; if (q !== '.' && p.num) s += plain(4 + j * c + c / 2, 4 + i * c + c * .68, ++k, r1(c * .5)); })); return [n * c + 8, m * c + 8, s];
  }
  /* lengths side by side: r = [[word, length, color, word on it]]; up = 1 stands them up (heights) */
  function lengths(p) {
    const most = Math.max(...p.r.map(r => r[1])); let s = ''; if (p.up) { const W = Math.max(66, ...p.r.map(r => len(r[0]) * 19 + 10)); p.r.forEach(([a, v, c, w], i) => { const h = v / most * 150, x = 6 + i * W + (W - 40) / 2; s += box(x, 156 - h, 40, h, col(c || 'bygrpo'[i % 6]), 2.4) + plain(x + 20, 180, a, 19) + (w ? T(x + 20, 156 - h / 2 + 7, w, 19) : ''); }); return [p.r.length * W + 12, 188, `<path d="M4 157H${p.r.length * W + 8}" stroke="${INK}" stroke-width="3"/>` + s]; }
    const lw = Math.max(...p.r.map(r => len(r[0]) * 20)) + 12; p.r.forEach(([a, v, c, w], i) => { const y = 5 + i * 46; s += plain(lw - 8, y + 25, a, 20, INK, 'end') + box(lw, y, v / most * 240, 34, col(c || 'bygrpo'[i % 6]), 2.4) + (w ? T(lw + v / most * 120, y + 25, w, 21) : ''); }); return [lw + 246, p.r.length * 46, `<path d="M${lw} 0V${p.r.length * 46 - 4}" stroke="${RED}" stroke-width="3" stroke-dasharray="6 4"/>` + s];
  }
  /* a bar model: r = [[[share, word, color] ...] ...] each row one bar; l = words before the rows; top = word over a bracket on row 1 */
  function model(p) {
    const lw = p.l ? Math.max(...p.l.map(w => len(w) * 19)) + 12 : 3, tot = Math.max(...p.r.map(r => r.reduce((a, c) => a + c[0], 0))), up = p.top ? 38 : 4; let s = ''; p.r.forEach((r, i) => { let x = lw; const y = up + i * 60; if (p.l) s += plain(lw - 8, y + 33, p.l[i], 19, INK, 'end'); r.forEach(([v, w, c]) => { const W = v / tot * 300, z = Math.max(8, Math.min(26, 26 * (W - 6) / Math.max(1, wide(w || '', 26)))); s += c === 'x' ? '' : box(x, y, W, 50, col(c || 'l'), 2.5, c === 'd' ? 'stroke-dasharray="6 5" style="fill:#fff"' : ''); s += T(x + W / 2, y + 34, w, r1(z), w === '?' ? RED : INK); x += W; }); });
    if (p.top) { const W = p.r[0].reduce((a, c) => a + c[0], 0) / tot * 300; s += `<path d="M${lw} 35v-8h${r1(W)}v8" fill="none" stroke="${INK}" stroke-width="2.4"/>` + T(lw + W / 2, 21, p.top, 22, p.top === '?' ? RED : ANS); } return [lw + 304, up + p.r.length * 60 - 6, s];
  }
  /* part-whole circles: w whole, p parts, hi = 'w' or a part number */
  function whole(p) {
    const n = p.p.length, W = n * 82, c = W / 2 + 4; let s = ''; p.p.forEach((v, i) => { s += `<path d="M${c} 40L${45 + i * 82} 134" stroke="${INK}" stroke-width="3.5"/>`; }); const o = (x, y, v, on) => `<circle cx="${x}" cy="${y}" r="36" fill="${on ? HI : '#fff'}" stroke="${INK}" stroke-width="3"/>` + T(x, y + 10, v, Math.min(28, 28 * 62 / Math.max(1, wide(v, 28))), v === '?' ? RED : INK); s += o(c, 40, p.w, p.hi === 'w'); p.p.forEach((v, i) => { s += o(45 + i * 82, 134, v, p.hi === i); }); return [W + 8, 174, s];
  }
  /* the area model: c = [20, 3] over the columns, r = [10, 4] beside the rows, a = [[200, 30], [80, 12]] */
  function area(p) {
    const z = 23, W = p.c.map((v, j) => Math.max(j ? 72 : 104, ...p.a.map(r => wide(r[j], z) + 16), wide(v, 21) + 10)), lw = Math.max(...p.r.map(v => wide(v, 21))) + 14, H = p.r.map((_, i) => (p.r.length > 1 && i ? 54 : 72)); let s = '', y = 32; p.r.forEach((v, i) => { s += T(lw - 9, y + H[i] / 2 + 8, v, 21, ANS, 'end'); let x = lw; p.c.forEach((c, j) => { const q = p.a[i][j]; if (!i) s += T(x + W[j] / 2, 23, c, 21, ANS); s += box(x, y, W[j], H[i], (i + j) % 2 ? HI : LT, 2.6) + T(x + W[j] / 2, y + H[i] / 2 + 8, q, z, q === '?' ? RED : INK); x += W[j]; }); y += H[i]; }); return [lw + W.reduce((a, b) => a + b, 0) + 4, y + 4, s];
  }
  /* long or short division: d outside, n inside, q on top (spaces keep the places), l = lines under it ('−84', '  6'); top = small numbers before the digits of n (short division) */
  function divide(p) {
    const c = 30, x0 = len(p.d) * 32 + 22, at = i => x0 + 10 + i * c + c / 2; let s = plain(x0 - 12, 80, p.d, 32, INK, 'end') + `<path d="M${x0 - 4} 88Q${x0 + 8} 66 ${x0 - 2} 46H${x0 + 18 + p.n.length * c}" fill="none" stroke="${INK}" stroke-width="3.5"/>`; [...p.n].forEach((d, i) => { s += plain(at(i), 80, d, 32); }); [...(p.q || '')].forEach((d, i) => { if (d !== ' ') s += plain(at(i), 36, d, 32, ANS); }); Object.entries(p.top || {}).forEach(([i, d]) => { s += plain(at(+i) - 15, 64, d, 17, RED); });
    let y = 80; (p.l || []).forEach(l => { y += 34; const sub = /^\s*−/.test(l); [...l.replace('−', '')].forEach((d, i) => { if (d !== ' ') s += plain(at(i), y, d, 30, sub ? INK : ANS); }); if (sub) { const f = l.replace('−', '').search(/\S/), e = l.replace('−', '').length; s += plain(at(f) - 20, y, '−', 26) + `<path d="M${at(f) - 14} ${y + 7}H${at(e - 1) + 15}" stroke="${INK}" stroke-width="2.6"/>`; y += 4; } }); if (p.rem) s += plain(at(p.n.length - 1) + 20, 36, p.rem, 26, ANS, 'start'); return [x0 + 24 + p.n.length * c + (p.rem ? len(p.rem) * 26 + 24 : 0), y + 12, s];
  }
  /* part of a number chart: a to b, c in a row, hi = numbers to look at, by = count by */
  function chart(p) {
    const c = p.c || 10, by = p.by || 1, N = Math.round((p.b - p.a) / by) + 1, W = Math.max(32, len(p.b) * 17 + 10); let s = ''; for (let i = 0; i < N; i++) { const v = p.a + i * by, on = (p.hi || []).includes(v); s += box(3 + (i % c) * W, 3 + Math.floor(i / c) * 32, W, 32, on ? YE : '#fff', 1.6) + plain(3 + (i % c) * W + W / 2, 3 + Math.floor(i / c) * 32 + 22, (p.q || []).includes(v) ? '?' : v, 17, (p.q || []).includes(v) ? RED : INK); } return [Math.min(N, c) * W + 6, Math.ceil(N / c) * 32 + 6, s];
  }
  /* a balance: l and r words, t = 'l' or 'r' the side that goes down, '' level; n = [left cubes, right cubes] */
  function balance(p) {
    const k = p.t === 'l' ? 20 : p.t === 'r' ? -20 : 0; let s = `<path d="M150 60V150M110 152H190" stroke="${INK}" stroke-width="6"/><path d="M50 ${60 + k}L250 ${60 - k}" stroke="${INK}" stroke-width="6"/><path d="M150 46l12 18h-24Z" fill="${INK}"/>`; [[50, k, p.l, 0], [250, -k, p.r, 1]].forEach(([x, d, w, i]) => { const y = 60 + d; s += `<path d="M${x} ${y}L${x - 40} ${y + 46}H${x + 40}Z" fill="none" stroke="${INK}" stroke-width="2"/><path d="M${x - 46} ${y + 46}h92q-10 16 -46 16t-46 -16Z" fill="${BL}" stroke="${INK}" stroke-width="2.4"/>`; const wd = Math.max(44, wide(w, 19) + 12); s += box(x - wd / 2, y + 14, wd, 32, YE, 2.2, 'rx="4"') + T(x, y + 37, w, 19); }); const ex = Math.max(0, wide(p.l, 19) / 2 + 8 - 48, wide(p.r, 19) / 2 + 8 - 48); return [304 + 2 * ex, 158, `<g transform="translate(${r1(ex)} 0)">${s}</g>`];
  }
  /* jugs: r = [[how full, full amount, word, step]]; step draws the marks with numbers; th = thermometers */
  function jugs(p) {
    let s = '', x = 6; p.r.forEach(([v, m, t, st]) => { const lb = st ? len(m) * 15 + 8 : 0, W = p.th ? 26 : 74, H = 150, lo = p.lo || 0, y = q => 158 - (q - lo) / (m - lo) * (H - 12); x += lb; s += `<rect x="${x}" y="${r1(y(v))}" width="${W}" height="${r1(160 - y(v))}" fill="${p.th ? '#E58A84' : '#9CC7E8'}"/><path d="M${x} 6V160H${x + W}V6" fill="none" stroke="${INK}" stroke-width="3.5" stroke-linejoin="round"/>`; if (st) { const N = Math.round((m - lo) / st), e = Math.ceil(N / 8); for (let i = 0; i <= N; i++) { const q = lo + i * st; s += `<path d="M${x} ${r1(y(q))}h${i % e ? 9 : 16}" stroke="${INK}" stroke-width="2"/>`; if (i % e === 0) s += plain(x - 6, y(q) + 5, q < 0 ? '−' + -q : q, 15, INK, 'end'); } } if (t) s += T(x + W / 2, 186, t, 20); x += Math.max(W, t ? wide(t, 20) / 2 + W / 2 : 0) + 22; }); return [x - 14, p.r.some(r => r[2]) ? 196 : 166, s];
  }
  /* unit cubes: l long, w deep, h high (up to about 6); top = 1 colors the top layer */
  function cubes(p) {
    const c = Math.min(30, 170 / Math.max(p.l + p.w * .5, p.h + p.w * .5)), d = c * .45, X0 = 6, Y0 = 6 + p.w * d + p.h * c; let s = ''; const f = (pts, k) => `<path d="M${pts.map(q => r1(q[0]) + ' ' + r1(q[1])).join('L')}Z" fill="${k}" stroke="${INK}" stroke-width="1.5" stroke-linejoin="round"/>`;
    for (let i = 0; i < p.l; i++) for (let k = 0; k < p.h; k++) { const x = X0 + i * c, y = Y0 - k * c; s += f([[x, y], [x + c, y], [x + c, y - c], [x, y - c]], p.top && k === p.h - 1 ? YE : BL); } for (let i = 0; i < p.l; i++) for (let j = 0; j < p.w; j++) { const x = X0 + i * c + j * d, y = Y0 - p.h * c - j * d; s += f([[x, y], [x + c, y], [x + c + d, y - d], [x + d, y - d]], p.top ? YE : '#DCE8F5'); } for (let j = 0; j < p.w; j++) for (let k = 0; k < p.h; k++) { const x = X0 + p.l * c + j * d, y = Y0 - k * c - j * d; s += f([[x, y], [x + d, y - d], [x + d, y - d - c], [x, y - c]], p.top && k === p.h - 1 ? '#E8B95A' : '#5F82AF'); }
    const w = X0 + p.l * c + p.w * d; if (p.lb) s += plain(X0 + p.l * c / 2, Y0 + 24, p.lb[0], 19, ANS) + plain(X0 + p.l * c + p.w * d / 2 + 9, Y0 - p.w * d / 2 + 18, p.lb[1], 19, ANS, 'start') + plain(w + 8, Y0 - p.w * d - p.h * c / 2 + 7, p.lb[2], 19, ANS, 'start'); return [w + (p.lb ? 16 + Math.max(len(p.lb[1]), len(p.lb[2])) * 19 : 6), Y0 + (p.lb ? 32 : 6), s];
  }
  /* a shape with measures: p = corners (0 to 100, y down), w = words beside its sides, sq = right-angle corners, in = word inside, c color; ln = extra dashed lines [[x1, y1, x2, y2, word]] */
  function measured(p) {
    const P = p.p.map(q => [q[0] * 2.1 + 62, q[1] * 1.5 + 34]), m = [P.reduce((a, q) => a + q[0], 0) / P.length, P.reduce((a, q) => a + q[1], 0) / P.length]; let s = `<path d="M${P.map(q => q.map(r1).join(' ')).join('L')}Z" fill="${col(p.c || 'l')}" stroke="${INK}" stroke-width="3.5" stroke-linejoin="round"/>`, ar = 0; P.forEach((q, i) => { const e = P[(i + 1) % P.length]; ar += q[0] * e[1] - e[0] * q[1]; }); const sg = ar > 0 ? 1 : -1, xs = [], put = (x, y, w) => { xs.push([x, y, wide(w, 20)]); return T(x, y, w, 20, ANS); };
    P.forEach((q, i) => { const w = (p.w || [])[i]; if (!w) return; const e = P[(i + 1) % P.length], dx = e[0] - q[0], dy = e[1] - q[1], L = Math.hypot(dx, dy), nx = dy / L * sg, ny = -dx / L * sg; s += put((q[0] + e[0]) / 2 + nx * (14 + Math.abs(nx) * wide(w, 20) / 2 - 4 * Math.abs(nx)), (q[1] + e[1]) / 2 + ny * 17 + 7, w); });
    (p.sq || []).forEach(i => { const q = P[i], a = P[(i + P.length - 1) % P.length], b = P[(i + 1) % P.length], u = v => { const d = Math.hypot(v[0] - q[0], v[1] - q[1]); return [(v[0] - q[0]) / d * 15, (v[1] - q[1]) / d * 15]; }, A = u(a), B = u(b); s += `<path d="M${r1(q[0] + A[0])} ${r1(q[1] + A[1])}l${r1(B[0])} ${r1(B[1])}L${r1(q[0] + B[0])} ${r1(q[1] + B[1])}" fill="none" stroke="${RED}" stroke-width="2.6"/>`; }); (p.ln || []).forEach(([a, b, c, d, w]) => { const x = a * 2.1 + 62, y = b * 1.5 + 34, u = c * 2.1 + 62, v = d * 1.5 + 34; s += `<path d="M${r1(x)} ${r1(y)}L${r1(u)} ${r1(v)}" stroke="${RED}" stroke-width="3" stroke-dasharray="7 5"/>` + (w ? T((x + u) / 2 + 7, (y + v) / 2 + 7, w, 20, RED, 'start') : ''); });
    if (p.in) (Array.isArray(p.in) ? p.in : [[null, null, p.in]]).forEach(([x, y, w]) => { s += T(x == null ? m[0] : x * 2.1 + 62, y == null ? m[1] + 7 : y * 1.5 + 41, w, 21); });
    const x0 = Math.min(...P.map(q => q[0]), ...xs.map(q => q[0] - q[2] / 2)) - 6, x1 = Math.max(...P.map(q => q[0]), ...xs.map(q => q[0] + q[2] / 2)) + 6, y0 = Math.min(...P.map(q => q[1]), ...xs.map(q => q[1] - 20)) - 6, y1 = Math.max(...P.map(q => q[1]), ...xs.map(q => q[1] + 5)) + 6; return [x1 - x0, y1 - y0, `<g transform="translate(${r1(-x0)} ${r1(-y0)})">${s}</g>`];
  }
  /* counters for negative and positive numbers, or 2 colors in a line, are rows(); lines: parallel, perpendicular ... l = [[x1, y1, x2, y2, color, end]] end: a arrows both ends, r one arrow, d dots; w = [[x, y, word]] */
  function lines(p) {
    const f = p.s || 1; let s = ''; p.l.forEach(([a, b, c, d, k, e]) => { const g = Math.atan2(d - b, c - a), kk = k === 'r' ? RED : k === 'b' ? BD : INK; s += `<path d="M${a} ${b}L${c} ${d}" stroke="${kk}" stroke-width="4.5"/>`; const hd = (x, y, q) => `<path d="M${x} ${y}L${pol(x, y, 14, q + 2.7)}L${pol(x, y, 14, q - 2.7)}Z" fill="${kk}"/>`, dot = (x, y) => `<circle cx="${x}" cy="${y}" r="6.5" fill="${kk}"/>`; if (e === 'a') s += hd(c, d, g) + hd(a, b, g + Math.PI); if (e === 'r') s += hd(c, d, g) + dot(a, b); if (e === 'd') s += dot(a, b) + dot(c, d); });
    (p.sq || []).forEach(([x, y, r]) => { s += `<path transform="translate(${x} ${y}) rotate(${r || 0})" d="M16 0V-16H0" fill="none" stroke="${RED}" stroke-width="3"/>`; }); (p.w || []).forEach(([x, y, w, c]) => { s += T(x, y, w, 20, c === 'r' ? RED : ANS); }); return [p.W || 240, p.H || 150, s];
  }
  /* the picture of the lesson's own exit ticket: i = which one */
  function own(p) { const v = [...document.querySelectorAll('#stage section[data-sec="Exit"] .ecell svg, #stage section[data-sec="Exit"] svg')].filter((e, i, a) => a.indexOf(e) === i && !e.parentElement.closest('svg'))[p.i || 0]; if (!v) return null; const b = v.viewBox.baseVal, w = (b && b.width) || +v.getAttribute('width') || 300, h = (b && b.height) || +v.getAttribute('height') || 200, k = Math.min(1.6, 300 / w), c = v.cloneNode(true); c.setAttribute('width', r1(w * k)); c.setAttribute('height', r1(h * k)); c.removeAttribute('style'); c.removeAttribute('class'); c.setAttribute('x', 0); c.setAttribute('y', 0); c.setAttribute('viewBox', `${b ? b.x : 0} ${b ? b.y : 0} ${w} ${h}`); return [w * k, h * k, c.outerHTML]; }
  /* any drawing: [width, height, svg] */
  const raw = p => [p.w, p.h, p.s];
  const K = { fr: fbars, fc: fcircles, ck: clocks, mo: money, ob: rows, ar: array, gr: groups, sh: shapes, an: angles, ap: parts, bg: graph, nl: ticks, dg: hundred, rl: ruler, tb: table, co: coords, sq: squares, lb: lengths, bm: model, pw: whole, gm: area, dv: divide, hc: chart, bs: balance, jg: jugs, cu: cubes, ms: measured, ln: lines, x: own, s: raw };
  /* side by side (or one under the other): i = [[picture, word] ...] */
  function many(p, draw) { const q = p.i.map(([a, w]) => [draw(a), w]), H = p.v ? 0 : 170; let s = '', x = 2, y = 2, W = 0, M = 0; q.forEach(([[w, h, b], t]) => { const k = p.v ? 1 : Math.min(1.5, H / h), ww = w * k, hh = h * k, tw = t ? wide(t, 21) : 0, c = Math.max(ww, tw); if (p.v) { s += `<svg x="${x}" y="${r1(y)}" width="${r1(ww)}" height="${r1(hh)}" viewBox="0 0 ${r1(w)} ${r1(h)}">${b}</svg>` + (t ? T(x + ww + 10, y + hh / 2 + 7, t, 21, INK, 'start') : ''); y += hh + 12; W = Math.max(W, x + ww + (t ? 12 + tw : 0)); } else { s += `<svg x="${r1(x + (c - ww) / 2)}" y="${r1(y + (H - hh) / 2)}" width="${r1(ww)}" height="${r1(hh)}" viewBox="0 0 ${r1(w)} ${r1(h)}">${b}</svg>` + (t ? T(x + c / 2, H + 26, t, 21) : ''); x += c + 20; W = x - 18; M = Math.max(M, H + (t ? 38 : 4)); } }); return [W + 2, p.v ? y - 8 : M, s]; }
  const frac = h => h.replace(/(^|[^\d/.,])(\d+)[ \u00a0](\d+|\?)\/(\d+|\?)(?![\d/])/g, (_, a, w, n, d) => `${a}<span class="tm-fw">${w}\u00a0<span class="tm-f"><span>${n}</span><span>${d}</span></span></span>`).replace(/(^|[^\d/.])(\d+|\?)\/(\d+|\?)(?![\d/])/g, (_, a, n, d) => `${a}<span class="tm-f"><span>${n}</span><span>${d}</span></span>`);
  window.AwsajExitPics = { draw: (p, more) => (p.k === 'm' ? many(p, more) : K[p.k] ? K[p.k](p) : null), frac, T, has: k => k === 'm' || !!K[k] };
})();
