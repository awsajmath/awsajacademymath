/* Our own example picture for every IXL skill (Tim, 23 Dec: "a large visual preview of the skill", look A).
   IXL's terms do not allow its pages or pictures to be copied, so nothing here comes from IXL: each skill has one example
   problem of our own, written as a short line of text in home/ixl_pics.json (lessons/_kit/build_ixl_pics.js) and drawn here.

   A picture is rows from top to bottom, split by "|". A row that starts with ":" is a drawing (KINDS below); any other row is
   words and numbers: 3/4 is a fraction, 2&3/4 a mixed number, _ an answer box, @ a compare circle, ~ a space inside one word.
   "T " in front makes it small text (a story problem). "C a, b, c" names the things of the drawing above it, one under each. Rows are stacked, centered and scaled to fit, so nothing is cut off.

   AwsajIxlPics.svg(spec): the picture. AwsajIxlPics.load(): the specs. AwsajIxlPics.of(url or "grade-3/slug"): one spec.
   AwsajIxlPics.tile({u, n, g, tip, p, cls}): a big picture tile (Tim, 23 Dec, look A), for an IXL skill, or for a sheet when p is the
   address of its first page. Used by the More resources panel (home/stdpop.js) and the lesson's Resources (lessons/player/resbtn.js). */
(function () {
  'use strict';
  const K = '#1A1614', B = '#1565C0', W = '#fff', G = '#2E7D32', O = '#EF8A17', R = '#C62828', Y = '#F6C342', P = '#7B4FA6', L = '#CFE0F5';
  const COL = { b: B, r: R, g: G, o: O, y: Y, p: P, w: W, l: L };
  const f1 = n => Math.round(n * 10) / 10;
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const rect = (x, y, w, h, f, o) => `<rect x="${f1(x)}" y="${f1(y)}" width="${f1(w)}" height="${f1(h)}" fill="${f || W}" stroke="${K}" stroke-width="2"${o || ''}/>`;
  const line = (x1, y1, x2, y2, o) => `<path d="M${f1(x1)} ${f1(y1)}L${f1(x2)} ${f1(y2)}" stroke="${K}" stroke-width="2.5" fill="none"${o || ''}/>`;
  const circ = (x, y, r, f, o) => `<circle cx="${f1(x)}" cy="${f1(y)}" r="${f1(r)}" fill="${f || W}" stroke="${K}" stroke-width="2"${o || ''}/>`;
  const poly = (p, f, o) => `<path d="M${p.map(a => f1(a[0]) + ' ' + f1(a[1])).join('L')}Z" fill="${f || W}" stroke="${K}" stroke-width="2.5" stroke-linejoin="round"${o || ''}/>`;
  const text = (x, y, t, s, o) => `<text x="${f1(x)}" y="${f1(y)}" font-size="${s || 18}" text-anchor="middle"${o || ''}>${esc(t)}</text>`;
  const at = (x, y, s) => `<g transform="translate(${f1(x)} ${f1(y)})">${s}</g>`;
  // letter widths of Lexend, in hundredths of the text size
  const WID = {}; '25\' 26.: 28’ 29,;| 30l 31! 32ij 39f() 40t 42[] 45r- 49s 52< 53×°> 54c? 55z7I2 56¢1 58−96 59e–/3 60v+÷85 61xL 62yF= 63hknS$ 64ouE 65dT 66abpqJP4 67g0 68Z 69ACY 70BRX 71V 74K 76U 77D 78GH 81NOQ 83w 88M 96m 97% 99W 100→'.split(' ').forEach(q => { const n = q.startsWith('100') ? 3 : 2; [...q.slice(n)].forEach(c => { WID[c] = +q.slice(0, n) / 100; }); });
  const tw = (t, s) => [...String(t)].reduce((a, c) => a + (WID[c] || (c === ' ' ? .3 : /\p{Extended_Pictographic}/u.test(c) ? 1.3 : .62)), 0) * s;
  // side by side, middle aligned
  const beside = (xs, gap) => { const h = Math.max(...xs.map(a => a.h)); let x = 0, s = ''; xs.forEach(a => { s += at(x, (h - a.h) / 2, a.s); x += a.w + gap; }); return { w: x - gap, h, s, xs }; };
  const stack = (xs, gap) => { const w = Math.max(...xs.map(a => a.w)); let y = 0, s = ''; xs.forEach(a => { s += at((w - a.w) / 2, y, a.s); y += a.h + gap; }); return { w, h: y - gap, s }; };

  /* ---------- words and numbers ---------- */
  function atom(t, z) {
    let m;
    if ((m = /^(.*\d\/\d+)([.,?!;:]+)$/.exec(t))) return beside([atom(m[1], z), atom(m[2], z)], 1);
    if (t === '_') return { w: z * 1.25, h: z * 1.2, s: rect(1, 1, z * 1.25 - 2, z * 1.2 - 2, W, ' rx="5"') };
    if (t === '@') return { w: z * 1.2, h: z * 1.2, s: circ(z * .6, z * .6, z * .56) };
    if ((m = /^(.+)&(.+\/.+)$/.exec(t))) return beside([atom(m[1], z), atom(m[2], z)], z * .12);
    if ((m = /^([^/\s]+)\/([^/\s]+)$/.exec(t)) && !/[a-z]{2}/i.test(t)) { const a = atom(m[1], z * .82), b = atom(m[2], z * .82), w = Math.max(a.w, b.w) + 6;
      return { w, h: a.h + b.h + 7, s: at((w - a.w) / 2, 0, a.s) + `<rect y="${f1(a.h + 2)}" width="${f1(w)}" height="3" fill="${K}"/>` + at((w - b.w) / 2, a.h + 7, b.s) }; }
    if ((m = /^(.+)\^(.+)$/.exec(t))) { const a = atom(m[1], z), b = atom(m[2], z * .6); return { w: a.w + b.w + 1, h: a.h, s: a.s + at(a.w + 1, 0, b.s) }; }
    // letters or digits with boxes among them: 3_7, $_ , _,000
    if (/_/.test(t)) return beside(t.split(/(_)/).filter(Boolean).map(q => atom(q, z)), 1);
    t = t.replace(/~/g, ' '); const w = tw(t, z);
    return { w, h: z * 1.2, s: text(w / 2, z * .96, t, z) };
  }
  // a list of numbers (2 4 6 _) gets wider gaps than words do
  const words = (r, z) => { const p = r.trim().split(/\s+/), list = p.length > 1 && p.every(t => /^([\d.,\/&¢$]+|_)$/.test(t)); return beside(p.map(t => atom(t, z)), z * (list ? .62 : .32)); };
  function story(r) { const out = [[]]; let n = 0; r.trim().split(/\s+/).forEach(t => { const k = tw(t, 17) + 5; if (n + k > 262) { out.push([]); n = 0; } out[out.length - 1].push(t); n += k; }); return stack(out.map(l => words(l.join(' '), 17)), 3); }

  /* ---------- small drawings ---------- */
  const star = (x, y, r, f) => poly([...Array(10)].map((_, i) => { const a = i * Math.PI / 5 - Math.PI / 2, q = i % 2 ? r * .45 : r; return [x + q * Math.cos(a), y + q * Math.sin(a)]; }), f);
  const reg = (x, y, r, n, f, turn) => poly([...Array(n)].map((_, i) => { const a = i * 2 * Math.PI / n - Math.PI / 2 + (turn || 0); return [x + r * Math.cos(a), y + r * Math.sin(a)]; }), f);
  // one thing in a box 26 x 26
  function thing(k, f) {
    const c = COL[f] || f;
    return k === 'star' ? star(13, 14, 13, c || Y) : k === 'dot' ? circ(13, 13, 11, c || B) : k === 'sq' ? rect(3, 3, 20, 20, c || O) : k === 'tri' ? poly([[13, 2], [25, 24], [1, 24]], c || G)
      : k === 'cube' ? rect(1, 1, 24, 24, c || B, ' rx="3"') : k === 'heart' ? `<path d="M13 24C-6 10 5-2 13 7C21-2 32 10 13 24Z" fill="${c || R}" stroke="${K}" stroke-width="2"/>`
      : k === 'apple' ? `<path d="M13 8C2 2-1 25 13 24C27 25 24 2 13 8Z" fill="${c || R}" stroke="${K}" stroke-width="2"/><path d="M13 8Q13 3 17 1" stroke="${K}" stroke-width="2.5" fill="none"/>`
      : text(13, 22, k, 23);
  }
  const X = `<path d="M3 3L23 23M23 3L3 23" stroke="${R}" stroke-width="4"/>`;
  function many(n, k, f, per, cross) { per = per || (n <= 5 ? n : n <= 10 ? 5 : 10); let s = ''; for (let i = 0; i < n; i++) s += at((i % per) * 32, Math.floor(i / per) * 32, thing(k, f) + (cross && i >= n - cross ? X : '')); return { w: Math.max(1, Math.min(n, per)) * 32 - 6, h: Math.max(1, Math.ceil(n / per)) * 32 - 6, s }; }
  const ring = a => ({ w: a.w + 20, h: a.h + 20, s: `<rect x="1" y="1" width="${f1(a.w + 18)}" height="${f1(a.h + 18)}" rx="18" fill="${W}" stroke="#6b6157" stroke-width="2"/>` + at(10, 10, a.s) });
  function train(ns, fs) { let s = '', x = 0; ns.forEach((n, j) => { for (let i = 0; i < n; i++) { s += rect(x, 0, 26, 26, COL[fs[j % fs.length]], ' rx="3"'); x += 26; } }); return { w: Math.max(26, x) + 2, h: 28, s }; }
  function frame(a, b) { const one = o => { let s = ''; for (let i = 0; i < 10; i++) { const n = o + i; s += rect((i % 5) * 34, Math.floor(i / 5) * 34, 34, 34) + (n < a + (b || 0) ? circ((i % 5) * 34 + 17, Math.floor(i / 5) * 34 + 17, 12, n < a ? B : O) : ''); } return { w: 172, h: 70, s }; };
    const k = Math.max(1, Math.ceil((a + (b || 0)) / 10)), fr = [...Array(k)].map((_, i) => one(i * 10)); return k < 3 ? stack(fr, 10) : stack([...Array(Math.ceil(k / 2))].map((_, i) => beside(fr.slice(i * 2, i * 2 + 2), 14)), 10); }
  const rod = (f) => { let s = ''; for (let i = 0; i < 10; i++) s += rect(0, i * 9, 11, 9, f || G, ' style="stroke-width:1.2"'); return { w: 12, h: 91, s }; };
  const flat = f => { let s = rect(0, 0, 90, 90, f || B); for (let i = 1; i < 10; i++) s += `<path d="M${i * 9} 0V90M0 ${i * 9}H90" stroke="#fff" stroke-width="1"/>`; return { w: 91, h: 91, s: s + `<rect width="90" height="90" fill="none" stroke="${K}" stroke-width="2"/>` }; };
  const big = () => ({ w: 116, h: 116, s: poly([[0, 26], [26, 0], [116, 0], [90, 26]], '#F3D9A0') + poly([[90, 26], [116, 0], [116, 90], [90, 116]], '#D9A94B') + at(0, 26, flat('#E8B84B').s) });
  function b10(th, h, t, o, x) { const c = []; for (let i = 0; i < th; i++) c.push(big());
    if (h) c.push(h > 3 ? stack([...Array(Math.ceil(h / 3))].map((_, i) => beside([...Array(Math.min(3, h - i * 3))].map(() => flat()), 5)), 5) : beside([...Array(h)].map(() => flat()), 5));
    if (t) c.push(beside([...Array(t)].map((_, i) => { const r = rod(); return x && i >= t - Math.floor(x / 10) ? { w: r.w, h: r.h, s: r.s + `<path d="M-2 4L14 87M14 4L-2 87" stroke="${R}" stroke-width="3.5"/>` } : r; }), 5));
    if (o) { let s = ''; for (let i = 0; i < o; i++) s += rect(Math.floor(i / 5) * 18, 76 - (i % 5) * 18, 14, 14, O) + (x && i >= o - x % 10 ? `<path d="M${Math.floor(i / 5) * 18} ${76 - (i % 5) * 18}l14 14m0 -14l-14 14" stroke="${R}" stroke-width="3"/>` : ''); c.push({ w: Math.ceil(o / 5) * 18 - 2, h: 91, s }); }
    return c.length ? beside(c, 14) : { w: 1, h: 1, s: '' }; }
  // a number line: from, to, step, then: pN a point, a>b a hop, _N a box in place of the label; labels are the text of each step
  // the arrowhead of a jump drawn M x1 y1 Q cx cy x2 y2, sw wide: its tip on the end of the curve (or `over` past it), pointing
  // the way the curve comes in (the same head as lessons/_kit/jump_heads.py). open: two lines in place of a triangle
  const jumpHead = (x1, y1, cx, cy, x2, y2, sw, over, open) => { const L = Math.min(Math.max(Math.min(4.2 * sw, 9 + 2.2 * sw), 9), Math.max(Math.abs(x2 - x1) * .45, 5)); let t = 1, dx = 0, dy = 0, d = 0;
    while (t > .02 && d < L) { t -= .02; const u = 1 - t; dx = x2 - (u * u * x1 + 2 * t * u * cx + t * t * x2); dy = y2 - (u * u * y1 + 2 * t * u * cy + t * t * y2); d = Math.hypot(dx, dy); }
    dx /= d || 1; dy /= d || 1; const x = x2 + dx * (over || 0), y = y2 + dy * (over || 0), p = k => `${(x - dx * L + dy * L * k).toFixed(1)},${(y - dy * L - dx * L * k).toFixed(1)}`, tip = `${x.toFixed(1)},${y.toFixed(1)}`;
    return open ? `M${p(.5)} L${tip} L${p(-.5)}` : `M${tip} L${p(.5)} L${p(-.5)} Z`; };
  function nline(a, b, st, o, lab) { const n = Math.round((b - a) / st), gap = Math.max(26, Math.min(60, 270 / n)), x = v => 14 + (v - a) / st * gap, y = 52; let s = line(2, y, 26 + n * gap, y), low = 0;
    s += `<path d="M9 ${y - 6}L1 ${y}L9 ${y + 6}M${f1(19 + n * gap)} ${y - 6}l8 6l-8 6" fill="none" stroke="${K}" stroke-width="2.5"/>`;
    const wide = lab ? 0 : Math.max(...[a, b].map(v => tw(v, 14))) > gap - 4 ? (n % 5 ? 2 : 5) : 0, hide = {}; o.forEach(q => { if (q[0] === '_') hide[+q.slice(1)] = 1; });
    for (let i = 0; i <= n; i++) { const v = Math.round((a + i * st) * 1000) / 1000, t = lab ? lab(i, v) : String(v); s += line(x(v), y - 7, x(v), y + 7); if (hide[v]) { s += at(x(v) - 13, y + 11, atom('_', 21).s); low = 38; } else if (t !== '' && !(wide && i % wide && !o.includes('p' + v) && !o.some(q => ('>' + q + '>').includes('>' + v + '>') && q.includes('>')))) { const A = atom(t, /\//.test(t) ? 15 : gap < 32 ? 14 : 17); s += at(x(v) - A.w / 2, y + 11, A.s); low = Math.max(low, A.h + 12); } }
    o.forEach(q => { let m; if (q[0] === 'p') s += circ(x(+q.slice(1)), y, 7, B); else if ((m = /^([\d.]+)>([\d.]+)$/.exec(q))) { const p = x(+m[1]), r = x(+m[2]), c = (p + r) / 2, h = Math.min(40, 14 + Math.abs(r - p) * .35); s += `<path d="M${f1(p)} ${y - 8}Q${f1(c)} ${f1(y - 8 - h * 1.7)} ${f1(r)} ${y - 9}" fill="none" stroke="${B}" stroke-width="3"/><path d="${jumpHead(p, y - 8, c, y - 8 - h * 1.7, r, y - 9, 3, 1)}" fill="${B}"/>`; } });
    const top = o.some(q => /^[\d.]+>/.test(q)) ? 0 : 38; return { w: 28 + n * gap, h: y + 6 + Math.max(low, 6) - top, s: at(0, -top, s) }; }
  function pie(n, d, r, f) { r = r || 42; if (d === 1) return { w: r * 2 + 2, h: r * 2 + 2, s: circ(r + 1, r + 1, r, n ? f || B : W) }; let s = ''; for (let i = 0; i < d; i++) { const a = i / d * 2 * Math.PI - Math.PI / 2, b = (i + 1) / d * 2 * Math.PI - Math.PI / 2; s += `<path d="M${r + 1} ${r + 1}L${f1(r + 1 + r * Math.cos(a))} ${f1(r + 1 + r * Math.sin(a))}A${r} ${r} 0 0 1 ${f1(r + 1 + r * Math.cos(b))} ${f1(r + 1 + r * Math.sin(b))}Z" fill="${i < n ? f || B : W}" stroke="${K}" stroke-width="2"/>`; } return { w: r * 2 + 2, h: r * 2 + 2, s }; }
  // a fraction bar; n may be "2+1" (two colors) or "4-1" (one crossed)
  function fbar(q, w, h) { w = w || 220; h = h || 34; const [ns, ds] = q.split('/'), d = +ds, m = /^(\d+)([+-])?(\d+)?$/.exec(ns), n = +m[1], k = +(m[3] || 0); let s = ''; for (let i = 0; i < d; i++) { s += rect(i * w / d + 1, 1, w / d, h, i < n ? B : m[2] === '+' && i < n + k ? O : W); if (m[2] === '-' && i >= n - k && i < n) s += `<path d="M${f1(i * w / d + 5)} 5L${f1((i + 1) * w / d - 3)} ${h - 3}M${f1((i + 1) * w / d - 3)} 5L${f1(i * w / d + 5)} ${h - 3}" stroke="#FFD54F" stroke-width="4"/>`; } return { w: w + 2, h: h + 2, s }; }
  function grid(r, c, on, z, f, f2, on2) { z = z || 20; let s = ''; for (let i = 0; i < r; i++) for (let j = 0; j < c; j++) s += `<rect x="${1 + j * z}" y="${1 + i * z}" width="${z}" height="${z}" fill="${on(i, j) ? f || L : on2 && on2(i, j) ? f2 : W}" stroke="${K}" stroke-width="${z < 12 ? .8 : 1.8}"/>`; return { w: c * z + 2, h: r * z + 2, s }; }
  const SH = {
    circle: (f) => ({ w: 62, h: 62, s: circ(31, 31, 29, f || B) }), oval: f => ({ w: 84, h: 56, s: `<ellipse cx="42" cy="28" rx="40" ry="25" fill="${f || P}" stroke="${K}" stroke-width="2.5"/>` }),
    square: f => ({ w: 60, h: 60, s: rect(2, 2, 56, 56, f || O) }), rect: f => ({ w: 94, h: 54, s: rect(2, 2, 90, 50, f || G) }), tall: f => ({ w: 44, h: 90, s: rect(2, 2, 40, 86, f || G) }),
    tri: f => ({ w: 70, h: 62, s: poly([[35, 3], [67, 59], [3, 59]], f || R) }), rtri: f => ({ w: 74, h: 62, s: poly([[4, 4], [70, 58], [4, 58]], f || R) + line(4, 46, 16, 46) + line(16, 46, 16, 58) }), otri: f => ({ w: 104, h: 48, s: poly([[4, 4], [100, 44], [44, 44]], f || Y) }), itri: f => ({ w: 48, h: 76, s: poly([[24, 3], [45, 72], [3, 72]], f || G) }), stri: f => ({ w: 98, h: 60, s: poly([[30, 3], [95, 57], [3, 57]], f || P) }),
    rhombus: f => ({ w: 72, h: 90, s: poly([[36, 3], [69, 45], [36, 87], [3, 45]], f || P) }), para: f => ({ w: 104, h: 54, s: poly([[26, 3], [101, 3], [78, 51], [3, 51]], f || P) }), trap: f => ({ w: 98, h: 54, s: poly([[26, 3], [72, 3], [95, 51], [3, 51]], f || Y) }), kite: f => ({ w: 60, h: 90, s: poly([[30, 3], [57, 30], [30, 87], [3, 30]], f || O) }),
    pent: f => ({ w: 66, h: 64, s: reg(33, 35, 31, 5, f || G) }), hex: f => ({ w: 66, h: 66, s: reg(33, 33, 31, 6, f || Y, Math.PI / 6) }), oct: f => ({ w: 66, h: 66, s: reg(33, 33, 32, 8, f || R, Math.PI / 8) }), dec: f => ({ w: 68, h: 68, s: reg(34, 34, 32, 10, f || P) }), dod: f => ({ w: 68, h: 68, s: reg(34, 34, 32, 12, f || B) }), sept: f => ({ w: 68, h: 68, s: reg(34, 34, 32, 7, f || O) }),
    open: () => ({ w: 70, h: 62, s: `<path d="M50 6H6V56H64V26" fill="none" stroke="${K}" stroke-width="4"/>` }), curve: f => ({ w: 76, h: 62, s: `<path d="M3 58V30A35 27 0 0 1 73 30V58Z" fill="${f || Y}" stroke="${K}" stroke-width="2.5"/>` }), ell: f => ({ w: 72, h: 72, s: poly([[3, 3], [36, 3], [36, 36], [69, 36], [69, 69], [3, 69]], f || B) }), irr: f => ({ w: 84, h: 66, s: poly([[4, 30], [40, 3], [80, 20], [60, 62], [16, 60]], f || O) }), heart: () => { const t = thing('heart'); return { w: 66, h: 66, s: `<g transform="scale(2.5)">${t}</g>` }; }, star: f => ({ w: 66, h: 64, s: star(33, 35, 32, f || Y) }),
    cube: () => ({ w: 76, h: 76, s: poly([[3, 24], [24, 3], [73, 3], [52, 24]], '#90B8E8') + poly([[52, 24], [73, 3], [73, 52], [52, 73]], '#3F74B5') + rect(3, 24, 49, 49, '#6A9BD8') }),
    prism: () => ({ w: 104, h: 66, s: poly([[3, 24], [24, 3], [101, 3], [80, 24]], '#A9D3A2') + poly([[80, 24], [101, 3], [101, 42], [80, 63]], '#4E8F48') + rect(3, 24, 77, 39, '#77B56E') }),
    cyl: () => ({ w: 60, h: 84, s: `<path d="M3 14V70A27 11 0 0 0 57 70V14" fill="#F2B26B" stroke="${K}" stroke-width="2.5"/><ellipse cx="30" cy="14" rx="27" ry="11" fill="#FAD9B0" stroke="${K}" stroke-width="2.5"/>` }),
    cone: () => ({ w: 66, h: 84, s: `<path d="M3 70L33 3L63 70A30 11 0 0 1 3 70Z" fill="#E58A80" stroke="${K}" stroke-width="2.5" stroke-linejoin="round"/><path d="M3 70A30 11 0 0 1 63 70" fill="none" stroke="${K}" stroke-width="1.5" stroke-dasharray="4 4"/>` }),
    sphere: () => ({ w: 70, h: 70, s: circ(35, 35, 32, '#C3A5DD') + `<path d="M3 35A32 10 0 0 0 67 35" fill="none" stroke="${K}" stroke-width="1.8"/><path d="M3 35A32 10 0 0 1 67 35" fill="none" stroke="${K}" stroke-width="1.5" stroke-dasharray="4 4"/>` }),
    pyr: () => ({ w: 84, h: 76, s: poly([[42, 3], [3, 60], [54, 73]], '#F6D37A') + poly([[42, 3], [54, 73], [81, 50]], '#D9A93A') })
  };
  const COIN = { p: ['1¢', 17, '#D08A5A'], n: ['5¢', 20, '#C9CDD2'], d: ['10¢', 15, '#C9CDD2'], q: ['25¢', 23, '#C9CDD2'], h: ['50¢', 26, '#C9CDD2'] };
  const coin = c => { const [t, r, f] = COIN[c]; return { w: r * 2 + 2, h: r * 2 + 2, s: circ(r + 1, r + 1, r, f) + text(r + 1, r + 6, t, r < 18 ? 13 : 15) }; };
  const bill = v => ({ w: 78, h: 38, s: rect(1, 1, 76, 36, '#BFDDB4', ' rx="3"') + circ(39, 19, 13, '#E3F1DC') + text(39, 25, '$' + v, v > 9 ? 13 : 16) });
  function clock(h, m) { const c = 52; let s = circ(c, c, 50); for (let i = 1; i <= 12; i++) { const a = i * Math.PI / 6 - Math.PI / 2; s += text(c + 39 * Math.cos(a), c + 39 * Math.sin(a) + 5, i, 13.5); } const hand = (a, l, w, f) => `<path d="M${c} ${c}L${f1(c + l * Math.cos(a))} ${f1(c + l * Math.sin(a))}" stroke="${f}" stroke-width="${w}" stroke-linecap="round"/>`;
    return { w: 104, h: 104, s: s + hand((h % 12 + m / 60) * Math.PI / 6 - Math.PI / 2, 20, 6, R) + hand(m * Math.PI / 30 - Math.PI / 2, 31, 4, B) + circ(c, c, 3.5, K) }; }
  const labels = q => q.split(',').map(a => a.split(':'));
  // an area rectangle: "8x5", labels free; u = unit words
  function box2(l, w, a, b, f) { const k = 150 / Math.max(l, w * 1.5), W1 = Math.max(46, l * k), H1 = Math.max(40, w * k); const A = atom(a, 19), C = atom(b, 19); return { w: W1 + C.w + 12, h: H1 + A.h + 6, s: rect(1, A.h + 4, W1, H1, f || L) + at(1 + W1 / 2 - A.w / 2, 0, A.s) + at(W1 + 9, A.h + 4 + H1 / 2 - C.h / 2, C.s) }; }
  function solidCubes(l, w, h) { const z = 24, d = 11; let s = ''; for (let y = 0; y < h; y++) for (let k = w - 1; k >= 0; k--) for (let x = 0; x < l; x++) { if (!(k === 0 || y === h - 1 || x === l - 1)) continue; const X0 = x * z + k * d, Y0 = (h - 1 - y) * z + (w - k) * d; s += poly([[X0, Y0], [X0 + d, Y0 - d], [X0 + z + d, Y0 - d], [X0 + z, Y0]], '#A9C9F0') + poly([[X0 + z, Y0], [X0 + z + d, Y0 - d], [X0 + z + d, Y0 + z - d], [X0 + z, Y0 + z]], '#3F74B5') + rect(X0, Y0, z, z, '#6A9BD8'); } return { w: l * z + w * d + 3, h: h * z + w * d + 3, s: at(1, 1, s) }; }
  function boxDim(l, w, h) { const a = 110, b = 60, d = 34, A = atom(l, 17), C = atom(w, 17), D = atom(h, 17); return { w: a + d + D.w + 10, h: b + d + A.h + 8, s: poly([[2, d], [2 + d, 2], [2 + d + a, 2], [2 + a, d]], '#C9DDF5') + poly([[2 + a, d], [2 + a + d, 2], [2 + a + d, b + 2], [2 + a, b + d]], '#7FA9DA') + rect(2, d, a, b, '#A6C6EC') + at(2 + a / 2 - A.w / 2, b + d + 5, A.s) + at(a + d * .6 + 6, b + d - 14, C.s) + at(a + d + 7, b / 2 - 8, D.s) }; }
  function angle(d, lab) { const r = 78, a = -d * Math.PI / 180, x = d > 90 ? 82 : 8, up = d >= 90 ? r : Math.sin(-a) * r, y = Math.max(20, up) + 6, q = 24; const ex = x + r * Math.cos(a), ey = y + r * Math.sin(a); let s = line(x, y, x + r, y) + line(x, y, ex, ey) + circ(x, y, 4, K);
    if (d === 90) s += `<path d="M${x + 14} ${y}V${y - 14}H${x}" fill="none" stroke="${B}" stroke-width="3"/>`; else s += `<path d="M${x + q} ${y}A${q} ${q} 0 ${d > 180 ? 1 : 0} 0 ${f1(x + q * Math.cos(a))} ${f1(y + q * Math.sin(a))}" fill="none" stroke="${B}" stroke-width="3"/>`;
    const low = d > 180 ? Math.max(24, Math.sin(-a) * -r) : 0; if (lab) { const A = atom(lab, 16), m = a / 2; s += at(x + 44 * Math.cos(m) - A.w / 2 + (d < 60 ? 14 : 0), y + 44 * Math.sin(m) - A.h / 2, A.s); } return { w: x + r + 6, h: y + low + 7, s }; }

  const num = a => a.map(Number);
  const KINDS = {
    // things: ":n 5 star r" n things; a second pair "5-2" crosses 2 out
    n: a => { const m = /^(\d+)(?:-(\d+))?$/.exec(a[0]); return many(+m[1], a[1] || 'star', a[2], +a[3] || 0, +(m[2] || 0)); },
    rows: a => stack(a.map(q => { const m = /^(\d+)(\D+?)(?:\.(\w))?$/.exec(q); return many(+m[1], m[2], m[3], 10); }), 12),
    left: a => { const xs = a.map(q => { const m = /^(\d+)(\D+?)(?:\.(\w))?$/.exec(q); return many(+m[1], m[2], m[3], 10); }), w = Math.max(...xs.map(x => x.w)); return stack(xs.map(x => ({ w, h: x.h, s: x.s })), 12); },
    mix: a => { const all = []; a.forEach(q => { const m = /^(\d+)(\D+?)(?:\.(\w))?$/.exec(q); for (let i = 0; i < +m[1]; i++) all.push([m[2], m[3]]); }); const o = all.map((v, i) => [(i * 7) % all.length + i / 100, v]).sort((x, y) => x[0] - y[0]); const per = Math.ceil(all.length / 2); let s = ''; o.forEach((v, i) => { s += at((i % per) * 38 + (i >= per ? 12 : 0), Math.floor(i / per) * 38 + (i % 2) * 7, thing(v[1][0], v[1][1])); }); return { w: per * 38 + 10, h: 72, s }; },
    scat: a => { const n = +a[0], pt = [[0, 12], [46, 0], [92, 20], [140, 4], [20, 52], [70, 60], [118, 54], [166, 46], [2, 94], [48, 100], [96, 94], [146, 92]]; let s = ''; for (let i = 0; i < n; i++) s += at(pt[i][0], pt[i][1], thing(a[1], a[2])); return { w: n < 4 ? 168 : 194, h: n < 5 ? 48 : n < 9 ? 90 : 128, s }; },
    around: a => { const n = +a[0], r = 52; let s = ''; for (let i = 0; i < n; i++) s += at(r + r * Math.cos(i * 2 * Math.PI / n - 1.57), r + r * Math.sin(i * 2 * Math.PI / n - 1.57), thing(a[1], a[2])); return { w: r * 2 + 26, h: r * 2 + 26, s }; },
    groups: a => { const [g, n] = num(a[0].split('x')), one = () => ring(many(n, a[1] || 'star', a[2], n > 6 ? 5 : n > 3 ? Math.ceil(n / 2) : n || 1)); const xs = [...Array(g)].map(() => n ? one() : ring({ w: 40, h: 40, s: '' })); return g > 3 ? stack([...Array(Math.ceil(g / 3))].map((_, i) => beside(xs.slice(i * 3, i * 3 + 3), 10)), 10) : beside(xs, 10); },
    pair: a => { const xs = a.map(q => { const m = /^(\d+)(\D+?)(?:\.(\w))?$/.exec(q); return ring(many(+m[1], m[2], m[3], +m[1] > 6 ? 5 : 3)); }); return beside(xs, 16); },
    arr: a => { const [r, c] = num(a[0].split('x')); return many(r * c, a[1] || 'dot', a[2], c); },
    cubes: a => train(num(a[0].split('+')), (a[1] || 'b,o').split(',')),
    trains: a => { const xs = a.map((q, i) => train(num(q.split('+')), i ? ['o', 'b'] : ['b', 'o'])), w = Math.max(...xs.map(x => x.w)); return stack(xs.map(x => ({ w, h: x.h, s: x.s })), 12); },
    frame: a => { const [x, y] = num(a[0].split('+')); return frame(x, y); },
    five: a => { let s = ''; for (let i = 0; i < 5; i++) s += rect(i * 40 + 1, 1, 40, 40) + (i < +a[0] ? circ(i * 40 + 21, 21, 14, B) : ''); return { w: 202, h: 42, s }; },
    b10: a => { const m = /^(\d+)(?:-(\d+))?$/.exec(a[0]), n = +m[1]; return b10(Math.floor(n / 1000), Math.floor(n / 100) % 10, Math.floor(n / 10) % 10, n % 10, +(m[2] || 0)); },
    // base ten by hand: th,h,t,o (lets 12 ones show)
    blocks: a => b10(...num(a[0].split(','))),
    nl: a => nline(+a[0], +a[1], +a[2], a.slice(3)),
    // labels only at the ends and every k-th step
    nlk: a => nline(+a[0], +a[1], +a[2], a.slice(4), (i, v) => i % +a[3] ? '' : String(v)),
    // a fraction line 0 to T, in D parts; labels a = all, e = whole numbers only
    fnl: a => { const T = +a[0], D = +a[1], all = a[2] === 'a'; return nline(0, T * D, 1, a.slice(3), i => i % D === 0 ? String(i / D) : all ? i + '/' + D : ''); },
    pie: a => beside(a.map(q => { const [n, d] = num(q.split('/')); return pie(n, d, a.length > 3 ? 32 : 42); }), 14),
    bars: a => stack(a.map(q => fbar(q)), 8),
    bar: a => beside(a.map(q => fbar(q, a.length > 1 ? 118 : 230)), 14),
    grid: a => { const [r, c] = num(a[0].split('x')), n = +(a[1] || 0); return grid(r, c, (i, j) => i * c + j < n, Math.min(24, 130 / r, 240 / c)); },
    // hundred squares, shaded down the columns; tenths as 10 columns
    dec: a => beside(a.map(q => { const m = /^(\d+)(?:([+-])(\d+))?$/.exec(q), n = +m[1], k = +(m[3] || 0); return grid(10, 10, (i, j) => j * 10 + i < n - (m[2] === '-' ? k : 0), 10, B, m[2] === '-' ? '#F3B3AD' : O, (i, j) => j * 10 + i < (m[2] === '+' ? n + k : n)); }), 14),
    ten: a => beside(a.map(q => fbar(q + '/10', a.length > 1 ? 120 : 230, 60)), 12),
    cross: a => { const [x, y] = num(a[0].split('x')); return grid(10, 10, (i, j) => i >= 10 - x && j < y, 11, B, L, (i, j) => i >= 10 - x || j < y); },
    // fraction of a fraction: 2/3x3/4
    fxf: a => { const [p, q] = a[0].split('x').map(z => num(z.split('/'))), w = 150 / q[1], h = 104 / p[1]; let s = ''; for (let i = 0; i < p[1]; i++) for (let j = 0; j < q[1]; j++) s += rect(1 + j * w, 1 + i * h, w, h, i < p[0] && j < q[0] ? B : i < p[0] || j < q[0] ? L : W); return { w: 152, h: 106, s }; },
    sh: a => beside(a.map(q => { const [k, c, z] = q.split('.'), o = SH[k](COL[c]); const m = +(z || 0); return m ? { w: o.w * m / 10, h: o.h * m / 10, s: `<g transform="scale(${m / 10})">${o.s}</g>` } : o; }), 14),
    // a shape cut into equal parts: sq|re|ci n/d
    cut: a => beside(a.map(q => { const [k, z] = q.split('.'), [n, d] = num(z.split('/')); return k === 'ci' ? pie(n, d, 40) : k === 'sq' && d === 4 ? grid(2, 2, (i, j) => i * 2 + j < n, 42, B) : k === 'dg' ? { w: 86, h: 86, s: poly([[2, 2], [84, 84], [2, 84]], n ? B : W) + poly([[2, 2], [84, 2], [84, 84]], W) } : k === 'un' ? { w: 122, h: 72, s: rect(1, 1, 30, 70, B) + rect(31, 1, 90, 70) } : fbar(z, 116, 72); }), 16),
    em: a => { const z = a.length > 6 ? 30 : a.length > 3 ? 40 : 54; return beside(a.map(q => ({ w: z * 1.3, h: z * 1.15, s: text(z * .65, z * .95, q, z) })), 8); },
    // two sizes of one thing: ":size 📏 2 1"
    size: a => { const xs = a.slice(1).map(k => 34 * +k); return beside(xs.map(z => ({ w: z * 1.3, h: z * 1.15, s: text(z * .65, z * .95, a[0], z) })), 24); },
    lens: a => { const w = 240; return { w, h: a.length * 34 - 8, s: a.map((q, i) => { const [n, c] = q.split('.'); return rect(1, i * 34 + 1, +n, 22, COL[c] || B, ' rx="5"'); }).join('') }; },
    talls: a => ({ w: a.length * 54 - 14, h: 122, s: a.map((q, i) => { const [n, c] = q.split('.'); return rect(i * 54 + 1, 121 - +n, 38, +n, COL[c] || G, ' rx="5"'); }).join('') + line(-6, 121, a.length * 54 - 8, 121) }),
    // position pictures
    pos: a => { const b = `<g>${rect(0, 0, 60, 52, '#E8C48A')}</g>`, c = circ(0, 0, 17, R), S = { in: [60, 74, at(0, 20, b) + `<circle cx="30" cy="42" r="15" fill="${R}" stroke="${K}" stroke-width="2"/>`], out: [110, 74, at(0, 20, b) + at(90, 54, c)], above: [60, 94, at(0, 42, b) + at(30, 18, c)], below: [60, 94, b + at(30, 74, c)], beside: [100, 54, b + at(82, 34, c)], behind: [74, 70, at(56, 24, c) + at(0, 16, b)], front: [74, 70, at(0, 4, b) + at(52, 50, c)] }; return beside(a.map(q => { const o = S[q]; return { w: o[0], h: o[1], s: o[2] }; }), 34); },
    coins: a => beside(a.map(q => /^\d/.test(q) ? bill(+q) : coin(q)), 7),
    money: a => stack(a.map(r => beside(r.split(',').map(q => /^\d/.test(q) ? bill(+q) : coin(q)), 7)), 10),
    clock: a => beside(a.map(q => { const [h, m] = num(q.split(':')); return clock(h, m); }), 18),
    dig: a => beside(a.map(q => ({ w: 100, h: 46, s: rect(1, 1, 98, 44, '#1b1b1f', ' rx="8"') + `<text x="50" y="33" font-size="28" text-anchor="middle" fill="#8CF08C" font-family="monospace">${esc(q)}</text>` })), 18),
    // a ruler: ":ruler 3.5 in 5 2" thing length, unit, ruler length, parts in each unit, a second thing
    ruler: a => { const n = +a[2], z = 230 / n, p = +(a[3] || 1), len = +a[0]; let s = rect(12, 4, len * z, a[4] ? 13 : 18, O, ' rx="6"') + (a[4] ? rect(12, 18, +a[4] * z, 13, B, ' rx="6"') : '') + rect(2, 32, 250, 40, '#FFF1C9'); for (let i = 0; i <= n * p; i++) { const x = 12 + i * z / p; s += line(x, 32, x, i % p ? i % p * 2 === p ? 45 : 41 : 50); if (i % p === 0) s += text(x, 67, i / p, 14); } return { w: 254, h: 74 + 16, s: s + text(127, 88, a[1], 13) }; },
    cubelen: a => { const n = +a[0]; return { w: n * 28 + 2, h: 62, s: rect(1, 1, n * 28, 22, O, ' rx="7"') + at(0, 32, [...Array(n)].map((_, i) => rect(i * 28 + 1, 1, 28, 28, B, ' rx="3"')).join('')) }; },
    cubetall: a => { const n = +a[0]; return { w: 74, h: n * 26 + 2, s: rect(1, 1, 30, n * 26, G, ' rx="7"') + [...Array(n)].map((_, i) => rect(44, i * 26 + 1, 26, 26, B, ' rx="3"')).join('') }; },
    // charts: "A:4,B:7" top step
    chart: a => { const d = labels(a[0]), top = +a[1], st = +a[2] || 1, H = 100, n = d.length, z = Math.min(54, 200 / n); let s = ''; for (let v = 0; v <= top; v += st) { const y = 8 + H - v / top * H; s += `<path d="M28 ${f1(y)}H${34 + n * z}" stroke="#cfc8bb" stroke-width="1.2"/>` + text(14, y + 5, v, 13); } d.forEach((q, i) => { if (q[1] !== '_') s += rect(34 + i * z + z * .16, 8 + H - q[1] / top * H, z * .68, q[1] / top * H, [B, O, G, P, R][i % 5]); s += text(34 + i * z + z / 2, 126, q[0], 14); }); return { w: 40 + n * z, h: 132, s: s + line(28, 8, 28, 108) + line(28, 108, 34 + n * z, 108) }; },
    pic: a => { const d = labels(a[0]), t = a[1] || 'star'; const rows = d.map((q, i) => { const full = Math.floor(+q[1]), half = q[1] % 1; let s = text(26, 23, q[0], 15) + line(54, -4, 54, 32); for (let k = 0; k < full; k++) s += at(62 + k * 30, 1, thing(t)); if (half) s += `<svg x="${62 + full * 30}" y="0" width="13" height="28">${at(0, 1, thing(t))}</svg>`; return { w: 62 + 30 * 5, h: 30, s }; }); return stack(rows, 6); },
    plot: a => { const d = labels(a[0]), z = Math.min(44, 250 / d.length), m = Math.max(...d.map(q => +q[1] || 0)); let s = ''; const y = m * 17 + 8; d.forEach((q, i) => { const x = 10 + z * (i + .5); for (let k = 0; k < +q[1]; k++) { const Y0 = y - 9 - k * 17; s += `<path d="M${f1(x - 6)} ${Y0 - 6}l12 12m0 -12l-12 12" stroke="${B}" stroke-width="3"/>`; } const A = atom(q[0], /\//.test(q[0]) ? 14 : 16); s += line(x, y - 4, x, y + 6) + at(x - A.w / 2, y + 8, A.s); }); return { w: 20 + z * d.length, h: y + 10 + atom(d[1][0], 14).h, s: s + line(4, y, 16 + z * d.length, y) }; },
    lines: a => { const v = num(a[0].split(',')), top = Math.max(...v), z = 44; let s = line(20, 4, 20, 108) + line(20, 108, 30 + z * v.length, 108); for (let i = 1; i < 5; i++) s += `<path d="M20 ${108 - i * 24}H${30 + z * v.length}" stroke="#ddd6c9" stroke-width="1.2"/>`; const p = v.map((q, i) => [40 + i * z, 108 - q / top * 92]); return { w: 34 + z * v.length, h: 112, s: s + `<path d="M${p.map(q => q.map(f1).join(' ')).join('L')}" fill="none" stroke="${B}" stroke-width="3"/>` + p.map(q => circ(q[0], q[1], 5, B)).join('') }; },
    scatter: () => ({ w: 180, h: 116, s: line(12, 4, 12, 110) + line(12, 110, 176, 110) + [[30, 96], [44, 84], [58, 88], [74, 70], [88, 74], [104, 54], [120, 58], [138, 36], [156, 26]].map(q => circ(q[0], q[1], 5, B)).join('') }),
    circleg: () => { const c = [B, O, G, Y], v = [50, 25, 12.5, 12.5]; let a = 0, s = ''; v.forEach((q, i) => { const p = t => [56 + 54 * Math.cos(t * Math.PI / 50 - Math.PI / 2), 56 + 54 * Math.sin(t * Math.PI / 50 - Math.PI / 2)].map(f1).join(' '); s += `<path d="M56 56L${p(a)}A54 54 0 0 1 ${p(a + q)}Z" fill="${c[i]}" stroke="${K}" stroke-width="2"/>`; a += q; }); return { w: 112, h: 112, s }; },
    tally: a => stack(labels(a[0]).map(q => { let s = text(28, 21, q[0], 16), x = 66; for (let i = 1; i <= +q[1]; i++) { if (i % 5) { s += line(x, 2, x, 26); x += 8; } else { s += line(x - 38, 24, x - 2, 4); x += 10; } } return { w: 170, h: 28, s }; }), 10),
    // a table: rows by ";", cells by ","; the first row is the head
    table: a => { const rw = a.join(' ').split(';').map(r => r.split(',').map(c => c.trim())), n = rw[0].length, w = [...Array(n)].map((_, j) => Math.max(...rw.map(r => words(r[j] || '~', 17).w)) + 20); let s = '', y = 0; rw.forEach((r, i) => { const hs = r.map(c => words(c || '~', 17)), h = Math.max(30, ...hs.map(c => c.h + 8)); let x = 0; hs.forEach((c, j) => { s += rect(x + 1, y + 1, w[j], h, i ? W : '#DCE8F7') + at(x + 1 + (w[j] - c.w) / 2, y + 1 + (h - c.h) / 2, c.s); x += w[j]; }); y += h; }); return { w: w.reduce((p, q) => p + q, 0) + 2, h: y + 2, s }; },
    // column sum: ":col + 356 278 _" ; the last one is under the line (a _ draws a box)
    col: a => { const z = 28, ns = a.slice(1), w = Math.max(...ns.map(n => [...n].length)) * z * .72 + z * 1.3; let s = '', y = 0; ns.forEach((n, i) => { const last = i === ns.length - 1; if (last) { s += `<rect x="0" y="${f1(y + 3)}" width="${f1(w)}" height="3" fill="${K}"/>`; y += 10; } if (n === '_') { s += rect(z * .9, y, w - z * .9 - 2, z * 1.15, W, ' rx="5"'); y += z * 1.2; return; } [...n].reverse().forEach((c, k) => { const x = w - (k + .5) * z * .72; s += c === '_' ? rect(x - z * .34, y + 2, z * .66, z * 1.02, W, ' rx="4"') : text(x, y + z * .95, c, z); }); if (i === ns.length - 2) s += text(z * .4, y + z * .95, a[0], z); y += z * 1.15; }); return { w, h: y, s }; },
    div: a => { const z = 28, A = atom(a[0], z), C = atom(a[1], z); return { w: A.w + C.w + 34, h: z * 2.6, s: at(0, z * 1.35, A.s) + `<path d="M${f1(A.w + 6)} ${f1(z * 2.55)}Q${f1(A.w + 18)} ${f1(z * 1.9)} ${f1(A.w + 6)} ${f1(z * 1.25)}H${f1(A.w + C.w + 32)}" fill="none" stroke="${K}" stroke-width="3"/>` + at(A.w + 22, z * 1.35, C.s) + rect(A.w + 24, 0, Math.max(30, C.w - 2), z * 1.08, W, ' rx="5"') }; },
    // a strip (bar) model: whole over its parts
    tape: a => { const ps = a.slice(1), w = 230; const vals = ps.map(p => parseFloat(p.replace(/[^\d.]/g, '')) || 0), known = vals.filter(Boolean); const sz = vals.map(v => Math.max(1, v ? Math.sqrt(v) : Math.sqrt(known[0] || 1))), t = sz.reduce((p, q) => p + q, 0); let s = '', x = 1; const T = words(a[0].replace(/\+/g, ' '), 20); s += at((w - T.w) / 2, 0, T.s) + `<path d="M2 ${f1(T.h + 14)}V${f1(T.h + 6)}H${w}V${f1(T.h + 14)}" fill="none" stroke="${K}" stroke-width="2.2"/>`; ps.forEach((p, i) => { const q = sz[i] / t * w, A = atom(p, ps.length > 5 ? 15 : 19); s += rect(x, T.h + 18, q, 38, [L, '#FBE0BD', '#D5ECD3'][ps.every(z => z === ps[0]) ? 0 : i % 3]) + at(x + (q - A.w) / 2, T.h + 18 + (38 - A.h) / 2, A.s); x += q; }); return { w: w + 2, h: T.h + 58, s }; },
    // compare bars: ":cmp 12 7"; "_:15" is an answer box on a bar as long as 15
    cmp: a => { const v = a.map(q => parseFloat(q.replace(/^_:/, '')) || 0), m = Math.max(...v), w = 200; return { w: w + 2, h: 82, s: a.map((q, i) => { const n = v[i] || m * .55, A = atom(q[0] === '_' ? '_' : q, 19); return rect(1, 1 + i * 42, n / m * w, 34, i ? '#FBE0BD' : L) + at(1 + n / m * w / 2 - A.w / 2, 6 + i * 42, A.s); }).join('') }; },
    // part whole circles
    bond: a => { const A = a.map(q => atom(q, 21)), p = [[90, 26], [34, 100], [146, 100]]; return { w: 180, h: 128, s: line(90, 26, 34, 100) + line(90, 26, 146, 100) + p.map((q, i) => circ(q[0], q[1], 25, i ? W : L) + at(q[0] - A[i].w / 2, q[1] - A[i].h / 2, A[i].s)).join('') }; },
    // area model: ":am 20,4 3 60,_" tops, sides, cells
    am: a => { const t = a[0].split(','), sd = a[1].split(','), c = (a[2] || '').split(','), v = t.map(q => Math.sqrt(parseFloat(q) || 1)), sum = v.reduce((p, q) => p + q, 0), w = 190, wid = v.map(q => Math.max(44, q / sum * w)), h = sd.length > 1 ? 44 : 62; let s = '', x = 40; t.forEach((q, j) => { const A = atom(q, 18); s += at(x + wid[j] / 2 - A.w / 2, 0, A.s); sd.forEach((r, i) => { const C = c[i * t.length + j]; s += rect(x, 26 + i * h, wid[j], h, (i + j) % 2 ? '#FBE0BD' : L); if (C) { const D = atom(C, 18); s += at(x + wid[j] / 2 - D.w / 2, 26 + i * h + h / 2 - D.h / 2, D.s); } }); x += wid[j]; }); sd.forEach((r, i) => { const A = atom(r, 18); s += at(34 - A.w, 26 + i * h + h / 2 - A.h / 2, A.s); }); return { w: x + 2, h: 28 + sd.length * h, s }; },
    // rectangles with side labels
    rectl: a => { const [l, w] = a[0].split('x'); return box2(parseFloat(a[2]) || 8, parseFloat(a[3]) || 5, l, w, a[1] === 'w' ? W : L); },
    // cells of a figure on squares: rows of 0/1
    cells: a => { const r = a[0].split(','), z = +(a[1] || 26); let s = ''; r.forEach((q, i) => [...q].forEach((c, j) => { if (c !== '0') s += rect(1 + j * z, 1 + i * z, z, z, c === '2' ? O : c === '3' ? W : L); })); return { w: r[0].length * z + 2, h: r.length * z + 2, s }; },
    // an L figure with labels: 8,6,3,2 (long, tall, top, foot)
    ell: a => { const A = a[0].split(',').map(q => atom(q, 16)); return { w: 176, h: 138, s: poly([[24, 22], [76, 22], [76, 72], [150, 72], [150, 116], [24, 116]], L) + at(87 - A[0].w / 2, 118, A[0].s) + at(20 - A[1].w, 60, A[1].s) + at(50 - A[2].w / 2, 0, A[2].s) + at(154, 84, A[3].s) }; },
    between: a => ({ w: 172, h: 116, s: rect(1, 1, 170, 112, L) + rect(48, 32, 74, 50, W) + (a[0] ? text(86, 25, a[0], 15) + text(85, 63, a[1], 15) : '') }),
    // a polygon with a label on every side: ":sides tri 5 4 3"
    sides: a => { const Q = { tri: [[90, 20], [160, 110], [20, 110]], quad: [[40, 22], [150, 22], [160, 106], [20, 106]], pent: [[90, 16], [156, 60], [132, 122], [48, 122], [24, 60]], rect: [[24, 24], [156, 24], [156, 100], [24, 100]], sq: [[50, 22], [130, 22], [130, 102], [50, 102]] }[a[0]], c = [90, 68]; const up = a.slice(1).some(q => /\//.test(q)) ? 18 : 0; return { w: 180, h: 146 + up * 2, s: `<g transform="translate(0 ${up})">` + poly(Q, L) + a.slice(1).map((q, i) => { const p = Q[i], r = Q[(i + 1) % Q.length], mx = (p[0] + r[0]) / 2, my = (p[1] + r[1]) / 2, d = Math.hypot(mx - c[0], my - c[1]) || 1, A = atom(q, 16); return at(mx + (mx - c[0]) / d * (10 + A.w / 2) - A.w / 2, my + (my - c[1]) / d * (4 + A.h / 2) - A.h / 2, A.s); }).join('') + '</g>' }; },
    ang: a => beside(a.map(q => { const [d, l] = q.split(':'); return angle(+d, l); }), 16),
    adj: a => { const x = 88, y = 92, r = 80, e = d => [x + r * Math.cos(-d * Math.PI / 180), y + r * Math.sin(-d * Math.PI / 180)], [p, q] = [+a[0], +a[1]]; const A = e(p), C = e(q), l = (d, t) => { const T = atom(t, 16); return at(x + 46 * Math.cos(-d * Math.PI / 180) - T.w / 2, y + 46 * Math.sin(-d * Math.PI / 180) - T.h / 2, T.s); }; return { w: 176, h: 100, s: line(x, y, x + r, y) + line(x, y, A[0], A[1]) + line(x, y, C[0], C[1]) + circ(x, y, 4, K) + l(p / 2, a[2]) + l((p + q) / 2, a[3]) }; },
    protractor: a => { const x = 100, y = 104, r = 94, d = +a[0]; let s = `<path d="M6 104A94 94 0 0 1 194 104Z" fill="#EAF2FC" stroke="${K}" stroke-width="2"/>`; for (let i = 0; i <= 180; i += 10) { const c = Math.cos(i * Math.PI / 180), n = Math.sin(i * Math.PI / 180); s += line(x + r * c, y - r * n, x + (r - (i % 30 ? 6 : 11)) * c, y - (r - (i % 30 ? 6 : 11)) * n); if (i % 30 === 0 && i % 180) s += text(x + (r - 21) * c, y - (r - 21) * n + 4, i, 11, ' stroke="#EAF2FC" stroke-width="3" paint-order="stroke"'); } const c = Math.cos(d * Math.PI / 180), n = Math.sin(d * Math.PI / 180); return { w: 200, h: 108, s: s + `<path d="M194 104H100L${f1(x + 90 * c)} ${f1(y - 90 * n)}" fill="none" stroke="${B}" stroke-width="4"/>` + circ(x, y, 4, K) }; },
    // lines: par, perp, int, line, seg, ray, point
    ln: a => beside(a.map(k => { const h = (x, y, d) => `<path d="M${x} ${y}l${-9 * d[0] - 5 * d[1]} ${-9 * d[1] + 5 * d[0]}M${x} ${y}l${-9 * d[0] + 5 * d[1]} ${-9 * d[1] - 5 * d[0]}" stroke="${K}" stroke-width="2.5"/>`; return { par: { w: 90, h: 56, s: line(4, 14, 86, 14) + line(4, 44, 86, 44) + h(86, 14, [1, 0]) + h(4, 14, [-1, 0]) + h(86, 44, [1, 0]) + h(4, 44, [-1, 0]) }, perp: { w: 80, h: 80, s: line(4, 42, 76, 42) + line(40, 4, 40, 76) + h(76, 42, [1, 0]) + h(4, 42, [-1, 0]) + h(40, 4, [0, -1]) + h(40, 76, [0, 1]) + `<path d="M50 42V32H40" fill="none" stroke="${B}" stroke-width="2.5"/>` }, int: { w: 90, h: 64, s: line(4, 10, 86, 54) + line(8, 58, 82, 6) + h(86, 54, [.88, .47]) + h(4, 10, [-.88, -.47]) + h(82, 6, [.82, -.57]) + h(8, 58, [-.82, .57]) }, line: { w: 90, h: 24, s: line(4, 12, 86, 12) + h(86, 12, [1, 0]) + h(4, 12, [-1, 0]) }, seg: { w: 90, h: 24, s: line(6, 12, 84, 12) + circ(6, 12, 5, K) + circ(84, 12, 5, K) }, ray: { w: 90, h: 24, s: line(6, 12, 86, 12) + circ(6, 12, 5, K) + h(86, 12, [1, 0]) }, point: { w: 14, h: 24, s: circ(7, 12, 5, K) } }[k]; }), 22),
    sym: a => ({ w: 116, h: 116, s: a[0] === 'heart' ? `<g transform="translate(14 14) scale(3.4)">${thing('heart')}</g>` + `<path d="M58 2V114" stroke="${K}" stroke-width="3" stroke-dasharray="7 5"/>` : a[0] === 'tri' ? poly([[58, 12], [106, 104], [10, 104]], G) + `<path d="M58 2V114" stroke="${K}" stroke-width="3" stroke-dasharray="7 5"/>` : rect(14, 14, 88, 88, L) + `<path d="M58 2V114M2 58H114M6 6L110 110M110 6L6 110" stroke="${B}" stroke-width="2.5" stroke-dasharray="7 5"/>` }),
    solid: a => solidCubes(...num(a[0].split('x'))),
    dims: a => boxDim(...a[0].split('x')),
    lsolid: () => ({ w: 134, h: 108, s: at(0, 26, solidCubes(4, 2, 1).s) + at(0, 1, solidCubes(2, 2, 2).s) }),
    // a coordinate grid: points "2,3" ; "2,3-5,1" joins them; "#" closes a figure
    xy: a => { const z = 20, n = 6, X0 = v => 18 + v * z, Y0 = v => 6 + (n - v) * z; let s = ''; for (let i = 0; i <= n; i++) s += `<path d="M${X0(i)} 6V${Y0(0)}M18 ${Y0(i)}H${X0(n)}" stroke="#cfc8bb" stroke-width="1.2"/>` + (i ? text(X0(i), Y0(0) + 14, i, 11) + text(9, Y0(i) + 4, i, 11) : ''); s += line(18, 2, 18, Y0(0)) + line(18, Y0(0), X0(n) + 5, Y0(0)); a.forEach(q => { const p = q.replace('#', '').split('-').map(t => t.split(',')); if (p.length > 1) s += `<path d="M${p.map(t => X0(+t[0]) + ' ' + Y0(+t[1])).join('L')}${q[0] === '#' ? 'Z' : ''}" fill="${q[0] === '#' ? L : 'none'}" stroke="${B}" stroke-width="3"/>`; p.forEach(t => { s += circ(X0(+t[0]), Y0(+t[1]), 5, B) + (t[2] ? text(X0(+t[0]) + 13, Y0(+t[1]) - 6, t[2], 14) : ''); }); }); return { w: X0(n) + 8, h: Y0(0) + 18, s }; },
    // part of a number chart: start, rows, across, then hidden numbers "_35" and shaded ones "35"
    chart100: a => { const [st, r, c] = num(a.slice(0, 3)), hid = a.slice(3).filter(q => q[0] === '_').map(q => +q.slice(1)), on = a.slice(3).filter(q => q[0] !== '_').map(Number); let s = ''; for (let i = 0; i < r; i++) for (let j = 0; j < c; j++) { const v = st + i * 10 + j, h = hid.includes(v); s += rect(1 + j * 34, 1 + i * 34, 34, 34, h ? '#FFF4C9' : on.includes(v) ? '#A9CBF2' : W) + (h ? '' : text(18 + j * 34, 24 + i * 34, v, v > 99 ? 14 : 17)); } return { w: c * 34 + 2, h: r * 34 + 2, s }; },
    venn: a => { const g = q => (q || '').split(',').filter(Boolean), put = (xs, x) => xs.map((q, i) => SH[q.split('.')[0]] ? at(x - 13, 44 + i * 34, `<g transform="scale(.4)">${SH[q.split('.')[0]](COL[q.split('.')[1]]).s}</g>`) : at(x - tw(q, 18) / 2, 42 + i * 28, atom(q, 18).s)).join(''); return { w: 210, h: 146, s: text(50, 14, a[0].replace(/~/g, ' '), 14) + text(160, 14, a[1].replace(/~/g, ' '), 14) + `<circle cx="72" cy="82" r="62" fill="#1565C022" stroke="${B}" stroke-width="2.5"/><circle cx="138" cy="82" r="62" fill="#EF8A1722" stroke="${O}" stroke-width="2.5"/>` + put(g(a[2]), 44) + put(g(a[3]), 105) + put(g(a[4]), 166) }; },
    cal: a => { const hot = +(a[1] || 0); let s = rect(1, 1, 210, 24, B) + `<text x="106" y="19" font-size="15" text-anchor="middle" fill="#fff">${esc(a[0])}</text>`; 'SMTWTFS'.split('').forEach((d, i) => { s += text(16 + i * 30, 40, d, 12); }); for (let i = 0; i < 28; i++) s += `<rect x="${1 + (i % 7) * 30}" y="${46 + Math.floor(i / 7) * 22}" width="30" height="22" fill="${i + 1 === hot ? '#F6C96A' : W}" stroke="#8a8175" stroke-width="1.2"/>` + text(16 + (i % 7) * 30, 62 + Math.floor(i / 7) * 22, i + 1, 13); return { w: 212, h: 136, s }; },
    therm: a => { const lo = +a[0], hi = +a[1], v = +a[2], H = 104, y = q => 8 + H - (q - lo) / (hi - lo) * H; let s = `<rect x="14" y="2" width="18" height="118" rx="9" fill="#fff" stroke="${K}" stroke-width="2"/>` + circ(23, 126, 14, R) + `<rect x="18" y="${f1(y(v))}" width="10" height="${f1(120 - y(v))}" fill="${R}"/>`; for (let q = lo; q <= hi; q += 10) s += line(34, y(q), 42, y(q)) + (q % 20 ? '' : text(60, y(q) + 5, q + '°', 14)); return { w: 80, h: 142, s }; },
    scale: a => { const v = +a[0], top = +a[1], c = 54; let s = circ(c, c + 14, 50) + rect(24, 2, 60, 9, '#C9CDD2'); for (let i = 0; i < top; i++) { const t = i / top * 2 * Math.PI - Math.PI / 2; s += line(c + 50 * Math.cos(t), c + 14 + 50 * Math.sin(t), c + 43 * Math.cos(t), c + 14 + 43 * Math.sin(t)) + text(c + 33 * Math.cos(t), c + 19 + 33 * Math.sin(t), i, 13); } const t = v / top * 2 * Math.PI - Math.PI / 2; return { w: 108, h: 138, s: s + `<path d="M${c} ${c + 14}L${f1(c + 38 * Math.cos(t))} ${f1(c + 14 + 38 * Math.sin(t))}" stroke="${R}" stroke-width="4"/>` + circ(c, c + 14, 4, K) + text(c, 134, a[2], 15) }; },
    jug: a => { const v = +a[0], top = +a[1], H = 100; let s = `<path d="M6 4V112H76V4" fill="#fff" stroke="${K}" stroke-width="2.5"/>` + `<rect x="8" y="${f1(110 - v / top * H)}" width="66" height="${f1(v / top * H)}" fill="#8EC5F0"/>`; for (let i = 1; i <= top; i++) s += line(76, 110 - i / top * H, 62, 110 - i / top * H) + text(94, 115 - i / top * H, i, 14); return { w: 104, h: 116, s: s + text(41, 100, a[2], 14) }; },
    balance: a => { const t = a[0] === 'l' ? 12 : a[0] === 'r' ? -12 : 0; return { w: 220, h: 118, s: line(30, 62 + t, 190, 62 - t) + poly([[110, 62], [130, 112], [90, 112]], '#C9CDD2') + text(44, 54 + t, a[1], 34) + text(176, 54 - t, a[2], 34) }; },
    // digit places: ":pv Thousands,Hundreds,Tens,Ones 4,3,_,7"
    pv: a => KINDS.table([a[0] + ';' + a[1]]),
    stem: a => KINDS.table(['Stem,Leaves;' + a.join(' ')]),
    fly: a => ({ w: a.length * 60 - 8, h: 44, s: a.map((q, i) => { const A = atom(q, 20); return rect(i * 60 + 1, 1, 50, 40, '#FFF4C9', ' rx="8"') + at(i * 60 + 26 - A.w / 2, 21 - A.h / 2, A.s); }).join('') }),
    cards: a => beside(a.map(q => { const A = words(q.replace(/\+\+/g, '~').replace(/;/g, ' '), 19); return { w: A.w + 22, h: Math.max(42, A.h + 12), s: rect(1, 1, A.w + 20, Math.max(40, A.h + 10), W, ' rx="9"') + at(11, (Math.max(42, A.h + 12) - A.h) / 2, A.s) }; }), 10),
  };
  // one row
  function row(r) { r = r.trim(); if (r[0] === ':') { const a = r.slice(1).split(/\s+/), k = KINDS[a[0]]; if (!k) throw Error('no drawing kind ' + a[0]); return k(a.slice(1)); } if (/^T /.test(r)) return story(r.slice(2)); return words(r, 30); }
  // the names under the things of a drawing
  function named(d, r) { const t = r.trim().slice(2).split(','), H = Math.max(...d.xs.map(x => x.h)); return beside(d.xs.map((x, i) => stack([{ w: x.w, h: H, s: at(0, (H - x.h) / 2, x.s) }, words(t[i], 19)], 6)), 16); }
  function svg(spec) {
    const rows = []; String(spec).split('|').forEach(r => { if (/^C /.test(r)) rows.push(named(rows.pop(), r)); else rows.push(row(r)); });
    const W0 = 300, H0 = 200, A = stack(rows, 14), k = Math.min((W0 - 20) / A.w, (H0 - 18) / A.h, 1.9);
    return `<svg viewBox="0 0 ${W0} ${H0}" class="ixp" font-family="Lexend,Archivo,sans-serif" font-weight="600" fill="${K}" aria-hidden="true" focusable="false"><g transform="translate(${f1((W0 - A.w * k) / 2)} ${f1((H0 - A.h * k) / 2)}) scale(${Math.round(k * 1000) / 1000})">${A.s}</g></svg>`;
  }

  const CSS = `.px-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}@media (max-width:760px){.px-g{grid-template-columns:repeat(2,minmax(0,1fr))}}
.px-t{display:flex;flex-direction:column;min-width:0;box-sizing:border-box;border:2px solid #cfd6e3;border-radius:12px;background:#fff;color:#1A1614;text-decoration:none;overflow:hidden}
.px-t[hidden]{display:none}.px-t:hover,.px-t:focus-visible{border-color:#1565C0;outline:2px solid #1565C0}
.px-p{display:block;background:#fff}.px-p svg{display:block;width:100%;height:auto}
.px-p.pg{aspect-ratio:1/1;overflow:hidden;display:flex;align-items:center;justify-content:center;font-weight:700;color:#6B6158}.px-p.pg img{width:100%;height:100%;object-fit:cover;object-position:top}
.px-n{display:flex;gap:7px;align-items:flex-start;flex:1;padding:8px 10px 10px;border-top:1px solid #dfe4ee;background:#f6f8fc;font-weight:600;font-size:14.5px;line-height:1.3}
.px-n>span{min-width:0;overflow-wrap:anywhere}.px-n i{flex:none;font-style:normal;font-size:12px;font-weight:700;border-radius:4px;padding:2px 5px;background:#EDE8DE;color:#1A1614}
.px-n i[data-g=PK]{background:#F2C8A0}.px-n i[data-g=K]{background:#F6C96A}.px-n i[data-g=G1]{background:#F2A79E}.px-n i[data-g=G2]{background:#B9D0AD}.px-n i[data-g=G3]{background:#A9C3E3}.px-n i[data-g=G4]{background:#DDB8D5}.px-n i[data-g=G5]{background:#B9B0E0}`;
  function css() { if (!document.getElementById('pxCss')) { const s = document.createElement('style'); s.id = 'pxCss'; s.textContent = CSS; document.head.appendChild(s);
    // a page that will not load says PDF
    document.addEventListener('error', e => { const t = e.target; if (t && t.matches && t.matches('.px-p.pg img')) t.parentNode.textContent = 'PDF'; }, true); } }
  function tile(o) { css(); const s = o.p ? '' : of(o.u); let d = ''; try { d = s && svg(s); } catch (e) { }
    return `<a class="px-t${o.cls ? ' ' + o.cls : ''}" href="${esc(o.u)}"${o.here ? '' : ' target="_blank" rel="noopener noreferrer"'} title="${esc(o.tip || o.n)}"${o.hidden ? ' hidden' : ''}>` +
      (o.p ? `<span class="px-p pg"><img src="${esc(o.p)}" alt="" loading="lazy" referrerpolicy="no-referrer"></span>` : d ? `<span class="px-p">${d}</span>` : '') +
      `<span class="px-n">${o.g ? `<i data-g="${esc(o.g)}">${esc(o.g)}</i>` : ''}<span>${esc(o.n)}</span></span></a>`; }
  const api = { svg, load, of, tile, css };
  let D = null, DP = null;
  const ME = typeof document !== 'undefined' && document.currentScript && document.currentScript.src || '';
  function load() { return DP || (DP = fetch(ME.replace(/ixlpics\.js.*$/, '') + 'ixl_pics.json').then(r => (r.ok ? r.json() : {})).catch(() => ({})).then(d => (D = d))); }
  // the picture's line for a skill: "grade-3/slug" or its address; a slug used in two grades has "grade/slug" when they differ
  function of(u) { const m = /(?:math\/)?([a-z0-9-]+)\/([^/?#]+)$/.exec(String(u || '')); return (D && m && (D[m[1] + '/' + m[2]] || D[m[2]])) || ''; }
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else window.AwsajIxlPics = api;
})();
