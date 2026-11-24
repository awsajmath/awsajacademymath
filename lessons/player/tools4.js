/* Awsaj lesson player: more maths tools (objects, pattern maker, measuring, position, data, and more).
   Adds to window.LESSON_TOOLS_EXTRA = { key: [buttonLabel, fn(cfg)] }; loaded after tools.js, before player.js.
   Each tool opens already set up from its cfg (fields in lessons/_kit/TOOLS_SPEC.md, "tools4.js tools");
   with no cfg (or a click Event from the Tools menu) it opens a sensible default with its own controls.
   Values a student should find are orange dashed "?" boxes: tap to show. Every tool has Reset and "Change numbers". */
(function () {
  'use strict';
  const FONT = 'font-family="Andika, sans-serif"';
  const INK = '#1d2a3a', GREEN = '#1E7B34', ORANGE = '#E07B00', BLUE = '#2f6fbd', RED = '#d62839', GOLD = '#ffd23f', GRAY = '#8a94a3';
  const FILLS = ['#ffe08a', '#a8d5a2', '#f4b6a6', '#c9b3f0', '#9fd3f0', '#f7c6e0', '#d9c7a7', '#b9e4dc'];
  const COLORS = { red: '#e63946', blue: '#2f6fbd', green: '#3a9d48', yellow: '#ffd23f', orange: '#ff9f1c', purple: '#9b5de5', pink: '#f48fb1', brown: '#a0703c', black: '#333', white: '#ffffff', gray: '#9aa3ad', grey: '#9aa3ad', teal: '#2a9d8f' };
  const col = (c, d) => c == null ? d : (COLORS[String(c).toLowerCase()] || (/^#[0-9a-f]{3,8}$/i.test(c) ? c : d));
  const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  const fin = v => typeof v === 'number' && isFinite(v);
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const r1 = v => Math.round(v * 10) / 10;
  const sum = a => a.reduce((s, x) => s + x, 0);
  const arr = v => Array.isArray(v) ? v : v == null || v === '' ? [] : [v];
  const rnd = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
  // read a number from 7, "7", "1,200", "3/4", "1 1/2", "−2", "45 dh", "QR 2.50", "250 mL"
  function num(v) {
    if (typeof v === 'number') return v;
    if (typeof v !== 'string') return NaN;
    let s = v.replace(/[−–]/g, '-').replace(/,/g, '').replace(/\bQR\b|\bdh\b/gi, '').replace(/\s*[a-zA-Z°³²]+\.?$/, '').replace(/\s+/g, ' ').trim();
    let m = s.match(/^(-?)(\d+) (\d+)\/(\d+)$/); if (m) return (m[1] ? -1 : 1) * (+m[2] + m[3] / m[4]);
    m = s.match(/^(-?\d*\.?\d+)\/(\d*\.?\d+)$/); if (m) return m[1] / m[2];
    return /^-?\d*\.?\d+$/.test(s) ? parseFloat(s) : NaN;
  }
  const nn = (v, d) => { const x = num(v); return fin(x) ? x : d; };
  const ni = (v, d, lo, hi) => { let x = num(v); x = fin(x) ? Math.round(x) : d; return lo == null ? x : clamp(x, lo, hi); };
  const fmt = v => fin(v) ? (v < 0 ? '−' : '') + Math.abs(v).toLocaleString('en-US', { maximumFractionDigits: 3 }) : v == null ? '' : String(v);
  const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a || 1; };
  // a value as a fraction with denominator den ("3/4", "1 1/4", "2")
  function fracStr(v, den, simplify) {
    const t = Math.round(v * den), w = Math.trunc(t / den), r = Math.abs(t % den);
    if (!r) return String(w);
    const k = simplify ? gcd(r, den) : 1;
    return (w ? w + ' ' : (t < 0 ? '−' : '')) + r / k + '/' + den / k;
  }
  // a value as written: fractions and words stay as given, numbers get commas
  const disp = v => typeof v === 'string' && (/[\/a-z]/i.test(v) || !fin(num(v))) ? v : fmt(num(v));
  const shown = (st, key) => !!(st.all || (st.rev && st.rev[key]));
  // a cfg from the guide is a plain object; a click from a toolbar button passes an Event
  function norm(cfg) {
    if (!cfg || typeof cfg !== 'object' || Array.isArray(cfg) || typeof cfg.preventDefault === 'function' || cfg.nodeType) return {};
    try { return JSON.parse(JSON.stringify(cfg)); } catch (e) { return {}; }
  }
  // the value a "?" reveals: answers[i], then answer, then the worked-out value
  function ans(c, i, computed) {
    if (Array.isArray(c.answers) && c.answers[i] != null) return c.answers[i];
    if (fin(computed)) return Math.round(computed * 1000) / 1000;
    if (c.answer != null) return c.answer;
    return computed == null ? '?' : computed;
  }

  /* ---------- SVG pieces ---------- */
  const T = (x, y, s, size = 28, fill = INK, anchor = 'middle', weight = 700) =>
    `<text x="${r1(x)}" y="${r1(y)}" font-size="${r1(size)}" font-weight="${weight}" fill="${fill}" text-anchor="${anchor}" dominant-baseline="central" pointer-events="none" ${FONT}>${esc(s)}</text>`;
  const R = (x, y, w, h, fill, extra = '') => `<rect x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" fill="${fill}" stroke="${INK}" stroke-width="3" ${extra}/>`;
  const L = (x1, y1, x2, y2, c = INK, w = 3, extra = '') => `<line x1="${r1(x1)}" y1="${r1(y1)}" x2="${r1(x2)}" y2="${r1(y2)}" stroke="${c}" stroke-width="${w}" stroke-linecap="round" ${extra}/>`;
  const C = (x, y, r, fill, extra = '') => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(r)}" fill="${fill}" stroke="${INK}" stroke-width="3" ${extra}/>`;
  const P2 = pts => pts.map(p => r1(p[0]) + ',' + r1(p[1])).join(' ');
  const svgOpen = (w, h, cls = '') => `<svg class="tk-svg t4-svg ${cls}" viewBox="0 0 ${w} ${Math.round(h)}" width="${w}" height="${Math.round(h)}" xmlns="http://www.w3.org/2000/svg">`;
  const fitSize = (s, w, base) => clamp((w - 8) / (Math.max(1, String(s).length) * 0.6), 12, base);
  // a "?" box (or the plain value when known)
  function qbox(st, key, cx, cy, value, unknown = true, size = 28) {
    const v = fin(value) ? fmt(value) : String(value);
    if (!unknown) return T(cx, cy, v, size);
    const on = shown(st, key), w = Math.max(size * 1.9, v.length * size * 0.6 + 24), h = size * 1.55;
    return `<g class="tk-q" data-q="${esc(key)}"><rect x="${r1(cx - w / 2)}" y="${r1(cy - h / 2)}" width="${r1(w)}" height="${r1(h)}" rx="8" fill="#fff" stroke="${on ? GREEN : ORANGE}" stroke-width="3" stroke-dasharray="${on ? 'none' : '8 5'}"/>${T(cx, cy, on ? v : '?', size, on ? GREEN : ORANGE)}</g>`;
  }
  // an HTML "?" readout that shows its value on tap
  function hq(st, key, value) {
    const on = shown(st, key), v = fin(value) ? fmt(value) : String(value);
    return `<span class="tk-hq${on ? ' on' : ''}" data-q="${esc(key)}">${esc(on ? v : '?')}</span>`;
  }
  const hv = (st, key, value, unknown) => unknown ? hq(st, key, value) : `<span class="tk-num">${esc(fin(value) ? fmt(value) : value)}</span>`;
  function svgXY(svg, e) {
    const r = svg.getBoundingClientRect(), vb = svg.viewBox.baseVal;
    return [(e.clientX - r.left) * vb.width / (r.width || 1), (e.clientY - r.top) * vb.height / (r.height || 1)];
  }
  // pointer dragging inside a view: h.down(target, [x, y], e) returns truthy to start; h.move([x, y], s); h.up([x, y], moved, s)
  function drag(view, h) {
    let s = null;
    const svgOf = () => view.querySelector('svg');
    view.addEventListener('pointerdown', e => {
      const svg = svgOf(); if (!svg) return;
      const p = svgXY(svg, e), r = h.down(e.target, p, e); if (!r) return;
      s = { p0: p, moved: false, data: r }; try { view.setPointerCapture(e.pointerId); } catch (x) { /* jsdom */ }
      e.preventDefault();
    });
    view.addEventListener('pointermove', e => {
      if (!s) return; const svg = svgOf(); if (!svg) return; const p = svgXY(svg, e);
      if (Math.hypot(p[0] - s.p0[0], p[1] - s.p0[1]) > 6) s.moved = true;
      if (s.moved && h.move) h.move(p, s);
    });
    const up = e => { if (!s) return; const t = s; s = null; const svg = svgOf(); const p = svg ? svgXY(svg, e) : t.p0; if (h.up) h.up(p, t.moved, t); if (t.moved) view.dragEnd = Date.now(); };
    view.addEventListener('pointerup', up);
    view.addEventListener('pointercancel', () => { s = null; });
  }
  const justDragged = view => Date.now() - (view.dragEnd || 0) < 350;

  /* ---------- plain generic pictures (drawn in a 100 × 100 box) ---------- */
  const S4 = `stroke="${INK}" stroke-width="4" stroke-linejoin="round"`;
  const PIC = {
    apple: c => `<path d="M50 30C30 17 9 30 14 56C18 82 38 95 50 86C62 95 82 82 86 56C91 30 70 17 50 30Z" fill="${c}" ${S4}/><path d="M50 30Q51 17 59 8" stroke="#6b4423" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M54 19Q68 7 78 15Q67 27 54 19Z" fill="#3a9d48" stroke="${INK}" stroke-width="3"/>`,
    ball: c => `<circle cx="50" cy="50" r="40" fill="${c}" ${S4}/><path d="M12 42Q50 58 88 42" stroke="#fff" stroke-width="9" fill="none"/><circle cx="50" cy="50" r="40" fill="none" ${S4}/>`,
    car: c => `<path d="M7 68V52Q8 45 20 44L32 28H67L80 44Q93 46 93 55V68Z" fill="${c}" ${S4}/><path d="M37 33H48V44H28ZM53 33H64L73 44H53Z" fill="#d6ecff" stroke="${INK}" stroke-width="3"/><circle cx="28" cy="70" r="11" fill="#444" ${S4}/><circle cx="72" cy="70" r="11" fill="#444" ${S4}/>`,
    star: c => `<polygon points="50,6 62,37 95,38 69,58 78,91 50,72 22,91 31,58 5,38 38,37" fill="${c}" ${S4}/>`,
    flower: c => `<path d="M50 60V96" stroke="#3a9d48" stroke-width="7"/>${[0, 72, 144, 216, 288].map(a => `<circle cx="${r1(50 + 20 * Math.sin(a * Math.PI / 180))}" cy="${r1(38 - 20 * Math.cos(a * Math.PI / 180))}" r="15" fill="${c}" ${S4}/>`).join('')}<circle cx="50" cy="38" r="11" fill="#ffd23f" ${S4}/>`,
    fish: c => `<path d="M70 50L95 28V72Z" fill="${c}" ${S4}/><ellipse cx="44" cy="50" rx="36" ry="24" fill="${c}" ${S4}/><circle cx="26" cy="45" r="5" fill="${INK}"/>`,
    cookie: c => `<circle cx="50" cy="50" r="40" fill="${c}" ${S4}/>${[[35, 35], [60, 30], [65, 58], [40, 64], [50, 48], [28, 52]].map(p => `<circle cx="${p[0]}" cy="${p[1]}" r="5" fill="#5b3a1e"/>`).join('')}`,
    pencil: c => `<rect x="38" y="20" width="24" height="56" fill="${c}" ${S4}/><path d="M38 76L50 96L62 76Z" fill="#f2d2a9" ${S4}/><path d="M46 89L50 96L54 89Z" fill="${INK}"/><rect x="38" y="8" width="24" height="12" rx="3" fill="#f4a6b0" ${S4}/>`,
    cube: c => `<path d="M20 34L50 20L80 34L50 48Z" fill="#fff" fill-opacity=".45" ${S4}/><path d="M20 34V72L50 86V48Z" fill="${c}" ${S4}/><path d="M80 34V72L50 86V48Z" fill="${c}" ${S4}/><path d="M50 48V86L80 72V34Z" fill="#000" fill-opacity=".18"/><path d="M20 34L50 20L80 34L50 48Z" fill="${c}" fill-opacity=".75" ${S4}/>`,
    heart: c => `<path d="M50 88C20 66 6 50 10 31C14 13 38 10 50 28C62 10 86 13 90 31C94 50 80 66 50 88Z" fill="${c}" ${S4}/>`,
    bear: c => `<circle cx="24" cy="24" r="13" fill="${c}" ${S4}/><circle cx="76" cy="24" r="13" fill="${c}" ${S4}/><circle cx="50" cy="54" r="38" fill="${c}" ${S4}/><ellipse cx="50" cy="66" rx="15" ry="11" fill="#f2d9bf" stroke="${INK}" stroke-width="3"/><circle cx="37" cy="46" r="5" fill="${INK}"/><circle cx="63" cy="46" r="5" fill="${INK}"/><circle cx="50" cy="62" r="5" fill="${INK}"/>`,
    duck: c => `<ellipse cx="46" cy="66" rx="36" ry="22" fill="${c}" ${S4}/><circle cx="64" cy="34" r="18" fill="${c}" ${S4}/><path d="M80 32L96 38L80 44Z" fill="#ff9f1c" stroke="${INK}" stroke-width="3"/><circle cx="68" cy="30" r="4" fill="${INK}"/><path d="M28 62Q42 74 58 62" stroke="${INK}" stroke-width="3" fill="none"/>`,
    leaf: c => `<path d="M14 86C10 40 40 10 90 10C90 60 60 90 14 86Z" fill="${c}" ${S4}/><path d="M14 86L70 30" stroke="${INK}" stroke-width="3"/>`,
    cup: c => `<path d="M16 22H72L66 88H22Z" fill="${c}" ${S4}/><path d="M72 36Q94 38 90 56Q86 70 68 68" stroke="${INK}" stroke-width="6" fill="none"/>`,
    egg: c => `<path d="M50 8C26 8 16 50 18 64C20 84 34 94 50 94C66 94 80 84 82 64C84 50 74 8 50 8Z" fill="${c}" ${S4}/>`,
    block: c => `<rect x="12" y="12" width="76" height="76" rx="6" fill="${c}" ${S4}/><rect x="22" y="22" width="56" height="56" rx="4" fill="#fff" fill-opacity=".3"/>`,
    balloon: c => `<path d="M50 74Q48 86 54 96" stroke="${INK}" stroke-width="3" fill="none"/><ellipse cx="50" cy="40" rx="30" ry="34" fill="${c}" ${S4}/><path d="M45 74H55L50 80Z" fill="${c}" stroke="${INK}" stroke-width="3"/>`,
    banana: c => `<path d="M14 30Q22 82 86 74Q90 66 84 64Q40 66 30 26Q24 20 14 30Z" fill="${c}" ${S4}/>`,
    orange: c => `<circle cx="50" cy="54" r="38" fill="${c}" ${S4}/><path d="M50 16Q60 4 72 10Q64 22 50 16Z" fill="#3a9d48" stroke="${INK}" stroke-width="3"/>`,
    counter: c => `<circle cx="50" cy="50" r="40" fill="${c}" ${S4}/><circle cx="50" cy="50" r="27" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="5"/>`,
    button: c => `<circle cx="50" cy="50" r="40" fill="${c}" ${S4}/>${[[40, 40], [60, 40], [40, 60], [60, 60]].map(p => `<circle cx="${p[0]}" cy="${p[1]}" r="5" fill="${INK}"/>`).join('')}`,
    shell: c => `<path d="M50 88L10 46Q20 10 50 10Q80 10 90 46Z" fill="${c}" ${S4}/><path d="M50 88L30 18M50 88L50 12M50 88L70 18M50 88L16 34M50 88L84 34" stroke="${INK}" stroke-width="3"/>`,
    butterfly: c => `<path d="M50 50Q20 6 8 28Q4 50 50 50Q14 58 22 82Q36 94 50 50Q64 94 78 82Q86 58 50 50Q96 50 92 28Q80 6 50 50Z" fill="${c}" ${S4}/><path d="M50 30V80" stroke="${INK}" stroke-width="6" stroke-linecap="round"/>`,
    boat: c => `<path d="M10 64H90L76 86H24Z" fill="${c}" ${S4}/><path d="M50 10V64" stroke="${INK}" stroke-width="4"/><path d="M54 14L82 56H54Z" fill="#fff" ${S4}/>`,
    book: c => `<rect x="18" y="12" width="64" height="76" rx="4" fill="${c}" ${S4}/><rect x="18" y="12" width="12" height="76" fill="#000" fill-opacity=".2"/><rect x="40" y="28" width="32" height="10" fill="#fff" fill-opacity=".7"/>`,
    sweet: c => `<path d="M30 50L8 32V68Z" fill="${c}" ${S4}/><path d="M70 50L92 32V68Z" fill="${c}" ${S4}/><circle cx="50" cy="50" r="22" fill="${c}" ${S4}/><path d="M40 40Q50 60 60 40" stroke="#fff" stroke-width="4" fill="none"/>`,
    house: c => `<path d="M14 46L50 12L86 46Z" fill="${RED}" ${S4}/><rect x="22" y="46" width="56" height="44" fill="${c}" ${S4}/><rect x="42" y="64" width="16" height="26" fill="#8a5a2b" stroke="${INK}" stroke-width="3"/>`,
    tree: c => `<rect x="42" y="60" width="16" height="34" fill="#8a5a2b" ${S4}/><circle cx="50" cy="40" r="32" fill="${c}" ${S4}/>`,
    cat: c => `<path d="M18 40L22 8L42 26ZM82 40L78 8L58 26Z" fill="${c}" ${S4}/><circle cx="50" cy="54" r="36" fill="${c}" ${S4}/><circle cx="37" cy="48" r="5" fill="${INK}"/><circle cx="63" cy="48" r="5" fill="${INK}"/><path d="M44 62L50 68L56 62" stroke="${INK}" stroke-width="3" fill="none"/>`,
    bird: c => `<circle cx="46" cy="54" r="34" fill="${c}" ${S4}/><path d="M78 46L96 52L78 58Z" fill="#ff9f1c" stroke="${INK}" stroke-width="3"/><circle cx="60" cy="42" r="5" fill="${INK}"/><path d="M20 56Q36 76 52 58" stroke="${INK}" stroke-width="3" fill="none"/>`,
    carrot: c => `<path d="M34 30L66 30L50 96Z" fill="${c}" ${S4}/><path d="M50 30L38 6M50 30L50 4M50 30L62 6" stroke="#3a9d48" stroke-width="6" stroke-linecap="round"/>`,
    box: c => `<path d="M10 36L50 22L90 36L50 50Z" fill="#000" fill-opacity=".25" ${S4}/><path d="M10 36V78L50 94V50Z" fill="${c}" ${S4}/><path d="M90 36V78L50 94V50Z" fill="${c}" ${S4}/><path d="M50 50V94L90 78V36Z" fill="#000" fill-opacity=".12"/>`,
    triangle: c => `<polygon points="50,10 92,86 8,86" fill="${c}" ${S4}/>`,
    square: c => `<rect x="14" y="14" width="72" height="72" fill="${c}" ${S4}/>`,
    circle: c => `<circle cx="50" cy="50" r="38" fill="${c}" ${S4}/>`,
    rectangle: c => `<rect x="6" y="26" width="88" height="48" fill="${c}" ${S4}/>`,
    hexagon: c => `<polygon points="28,12 72,12 94,50 72,88 28,88 6,50" fill="${c}" ${S4}/>`,
  };
  const PIC_COL = { apple: '#e63946', ball: '#2f6fbd', car: '#2a9d8f', star: '#ffd23f', flower: '#f48fb1', fish: '#ff9f1c', cookie: '#d9a066', pencil: '#ffd23f', cube: '#2f6fbd', heart: '#e63946', bear: '#b5835a', duck: '#ffd23f', leaf: '#3a9d48', cup: '#7fb3d5', egg: '#fff4e0', block: '#ff9f1c', balloon: '#9b5de5', banana: '#ffd23f', orange: '#ff9f1c', counter: '#e63946', button: '#9b5de5', shell: '#f4b6a6', butterfly: '#9b5de5', boat: '#2f6fbd', book: '#2f6fbd', sweet: '#f48fb1', house: '#e9c46a', tree: '#3a9d48', cat: '#9aa3ad', bird: '#4cc9f0', carrot: '#ff9f1c', box: '#d9a066', triangle: '#3a9d48', square: '#2f6fbd', circle: '#e63946', rectangle: '#ffd23f', hexagon: '#ffd23f' };
  const PIC_ALIAS = { teddy: 'bear', 'teddy bear': 'bear', marble: 'ball', candy: 'sweet', chick: 'duck', dot: 'counter', biscuit: 'cookie', 'toy car': 'car', crayon: 'pencil', bead: 'button', stone: 'egg', bun: 'cookie', cake: 'cookie', present: 'box', gift: 'box', mug: 'cup', glass: 'cup', brick: 'block', bag: 'box', kitten: 'cat', chicken: 'bird', hen: 'bird', ladybird: 'bug', ladybug: 'bug', bug: 'butterfly', bee: 'butterfly' };
  function picKind(k) {
    let s = String(k || '').toLowerCase().trim();
    if (PIC[s]) return s;
    if (PIC_ALIAS[s]) return PIC_ALIAS[PIC_ALIAS[s]] ? PIC_ALIAS[PIC_ALIAS[s]] : PIC_ALIAS[s];
    for (const t of [s.replace(/ies$/, 'y'), s.replace(/es$/, ''), s.replace(/s$/, '')]) { if (PIC[t]) return t; if (PIC_ALIAS[t]) return PIC_ALIAS[t]; }
    const w = s.split(/\s+/).pop(); if (w !== s) return picKind(w);
    return 'counter';
  }
  // a picture centered on (x, y), size s; color is a name or #hex
  function pic(kind, x, y, s, color, extra = '') {
    const k = picKind(kind), c = col(color, PIC_COL[k]);
    return `<g transform="translate(${r1(x - s / 2)} ${r1(y - s / 2)}) scale(${r1(s / 100 * 1000) / 1000})" ${extra}>${PIC[k](c)}</g>`;
  }
  // long things to measure, drawn from x to x + w, centered on y (pencil, crayon, ribbon, stick, straw, worm, book, spoon, key, paintbrush, train, bar)
  function longPic(kind, x, y, w, h, color) {
    const k = String(kind || 'pencil').toLowerCase().replace(/s$/, ''), c = col(color, { pencil: '#ffd23f', crayon: '#e63946', ribbon: '#9b5de5', stick: '#a0703c', straw: '#4cc9f0', worm: '#f4a6b0', snake: '#3a9d48', book: '#2f6fbd', spoon: '#b8c2cc', key: '#e9c46a', paintbrush: '#a0703c', train: '#e63946', bar: '#ffd23f', rope: '#d9a066', scarf: '#e63946', shoe: '#2f6fbd', leaf: '#3a9d48', nail: '#9aa3ad', feather: '#c9b3f0' }[k] || '#ffd23f');
    const y0 = y - h / 2, s = `stroke="${INK}" stroke-width="3" stroke-linejoin="round"`;
    if (k === 'pencil' || k === 'crayon') {
      const tip = Math.min(h * 1.1, w * 0.25);
      return `<rect x="${r1(x + h * 0.4)}" y="${r1(y0)}" width="${r1(w - tip - h * 0.4)}" height="${r1(h)}" fill="${c}" ${s}/>` +
        (k === 'pencil' ? `<rect x="${r1(x)}" y="${r1(y0)}" width="${r1(h * 0.45)}" height="${r1(h)}" rx="3" fill="#f4a6b0" ${s}/><path d="M${r1(x + w - tip)} ${r1(y0)}L${r1(x + w)} ${r1(y)}L${r1(x + w - tip)} ${r1(y0 + h)}Z" fill="#f2d2a9" ${s}/><path d="M${r1(x + w - tip * 0.3)} ${r1(y - h * 0.15)}L${r1(x + w)} ${r1(y)}L${r1(x + w - tip * 0.3)} ${r1(y + h * 0.15)}Z" fill="${INK}"/>`
          : `<rect x="${r1(x)}" y="${r1(y0)}" width="${r1(h * 0.45)}" height="${r1(h)}" rx="3" fill="${c}" ${s}/><path d="M${r1(x + w - tip)} ${r1(y0 + h * 0.1)}L${r1(x + w)} ${r1(y - h * 0.15)}V${r1(y + h * 0.15)}L${r1(x + w - tip)} ${r1(y0 + h * 0.9)}Z" fill="${c}" ${s}/>`);
    }
    if (k === 'worm' || k === 'snake' || k === 'rope') {
      let d = `M${r1(x + h / 2)} ${r1(y)}`; const n = Math.max(2, Math.round(w / (h * 2)));
      for (let i = 0; i < n; i++) { const a = x + h / 2 + (w - h) * i / n, b = x + h / 2 + (w - h) * (i + 1) / n; d += `Q${r1((a + b) / 2)} ${r1(y + (i % 2 ? h * 0.35 : -h * 0.35))} ${r1(b)} ${r1(y)}`; }
      return `<path d="${d}" stroke="${INK}" stroke-width="${r1(h * 0.75 + 6)}" fill="none" stroke-linecap="round"/><path d="${d}" stroke="${c}" stroke-width="${r1(h * 0.75)}" fill="none" stroke-linecap="round"/>` + (k !== 'rope' ? `<circle cx="${r1(x + w - h * 0.5)}" cy="${r1(y - h * 0.08)}" r="${r1(h * 0.08 + 1)}" fill="${INK}"/>` : '');
    }
    if (k === 'spoon') return `<rect x="${r1(x)}" y="${r1(y - h * 0.15)}" width="${r1(w * 0.7)}" height="${r1(h * 0.3)}" rx="${r1(h * 0.15)}" fill="${c}" ${s}/><ellipse cx="${r1(x + w * 0.85)}" cy="${r1(y)}" rx="${r1(w * 0.15)}" ry="${r1(h / 2)}" fill="${c}" ${s}/>`;
    if (k === 'key') return `<rect x="${r1(x + h)}" y="${r1(y - h * 0.15)}" width="${r1(w - h)}" height="${r1(h * 0.3)}" fill="${c}" ${s}/><rect x="${r1(x + w - h * 0.8)}" y="${r1(y)}" width="${r1(h * 0.25)}" height="${r1(h * 0.45)}" fill="${c}" ${s}/><circle cx="${r1(x + h / 2)}" cy="${r1(y)}" r="${r1(h / 2)}" fill="${c}" ${s}/><circle cx="${r1(x + h / 2)}" cy="${r1(y)}" r="${r1(h / 6)}" fill="#fff" ${s}/>`;
    if (k === 'paintbrush') return `<rect x="${r1(x)}" y="${r1(y - h * 0.18)}" width="${r1(w * 0.6)}" height="${r1(h * 0.36)}" rx="4" fill="${c}" ${s}/><rect x="${r1(x + w * 0.6)}" y="${r1(y - h * 0.25)}" width="${r1(w * 0.12)}" height="${r1(h * 0.5)}" fill="#b8c2cc" ${s}/><path d="M${r1(x + w * 0.72)} ${r1(y - h * 0.3)}Q${r1(x + w)} ${r1(y - h * 0.2)} ${r1(x + w)} ${r1(y)}Q${r1(x + w)} ${r1(y + h * 0.2)} ${r1(x + w * 0.72)} ${r1(y + h * 0.3)}Z" fill="#e63946" ${s}/>`;
    if (k === 'train') { const n = Math.max(1, Math.round(w / (h * 1.6))), cw = w / n; let g = ''; for (let i = 0; i < n; i++) g += `<rect x="${r1(x + i * cw + 2)}" y="${r1(y0)}" width="${r1(cw - 4)}" height="${r1(h * 0.8)}" rx="4" fill="${c}" ${s}/><circle cx="${r1(x + i * cw + cw * 0.3)}" cy="${r1(y0 + h * 0.85)}" r="${r1(h * 0.14)}" fill="#444"/><circle cx="${r1(x + i * cw + cw * 0.7)}" cy="${r1(y0 + h * 0.85)}" r="${r1(h * 0.14)}" fill="#444"/>`; return g; }
    if (k === 'feather' || k === 'leaf') return `<path d="M${r1(x)} ${r1(y)}Q${r1(x + w / 2)} ${r1(y0 - h * 0.2)} ${r1(x + w)} ${r1(y)}Q${r1(x + w / 2)} ${r1(y0 + h * 1.2)} ${r1(x)} ${r1(y)}Z" fill="${c}" ${s}/><path d="M${r1(x)} ${r1(y)}H${r1(x + w)}" stroke="${INK}" stroke-width="2.5"/>`;
    if (k === 'nail') return `<rect x="${r1(x)}" y="${r1(y0)}" width="${r1(h * 0.25)}" height="${r1(h)}" fill="${c}" ${s}/><path d="M${r1(x + h * 0.25)} ${r1(y - h * 0.15)}H${r1(x + w - h * 0.4)}L${r1(x + w)} ${r1(y)}L${r1(x + w - h * 0.4)} ${r1(y + h * 0.15)}H${r1(x + h * 0.25)}Z" fill="${c}" ${s}/>`;
    return `<rect x="${r1(x)}" y="${r1(y0)}" width="${r1(w)}" height="${r1(h)}" rx="${k === 'ribbon' || k === 'straw' ? 3 : 6}" fill="${c}" ${s}/>` + (k === 'book' ? `<rect x="${r1(x)}" y="${r1(y0)}" width="${r1(w)}" height="${r1(h * 0.2)}" fill="#000" fill-opacity=".2"/>` : '');
  }

  /* ---------- panel frame: view, readouts, buttons, Reset, "Change numbers" ---------- */
  const pv = s => { s = String(s).trim(); if (s === '') return undefined; if (s === '?') return '?'; const n = Number(s.replace(/,/g, '')); return isNaN(n) ? s : n; };
  function btn(box, label, fn, cls) {
    const x = document.createElement('button'); x.type = 'button'; x.textContent = label; if (cls) x.className = cls;
    x.addEventListener('click', fn); box.appendChild(x); return x;
  }
  // build(f, cfg, fresh) draws the tool into f.view / f.out / f.btns and returns { st, draw, fields: [[key, label, type, options]] }.
  // Taps on any [data-q] toggle st.rev[key] and redraw. Reset rebuilds from the cfg the tool opened with.
  function mount(b, cfg0, cfg, fresh, build, setOpen) {
    b.innerHTML = '';
    b.classList.add('tk', 't4');
    b.innerHTML = '<div class="tk-view"></div><div class="tk-out"></div><div class="tk-btns"></div><details class="tk-set"><summary>Change numbers</summary><div class="tk-row"></div></details>';
    const q = s => b.querySelector(s), f = { b, view: q('.tk-view'), out: q('.tk-out'), btns: q('.tk-btns'), set: q('.tk-set'), row: q('.tk-row') };
    let r = {};
    try { r = build(f, JSON.parse(JSON.stringify(cfg)), fresh) || {}; }
    catch (e) { if (window.console) console.error(e); f.view.innerHTML = '<p class="t4-err">This tool could not open with these numbers.</p>'; }
    const st = r.st;
    if (st) {
      st.rev = st.rev || {};
      b.addEventListener('click', e => {
        const g = e.target.closest && e.target.closest('[data-q]'); if (!g || !b.contains(g)) return;
        if (f.view.contains(g) && justDragged(f.view)) return;
        const k = g.getAttribute('data-q'); st.rev[k] = !st.rev[k]; r.draw && r.draw();
      });
      if (r.answers !== false) {
        const x = btn(f.btns, 'Show answers', () => { st.all = !st.all; if (!st.all) st.rev = {}; x.textContent = st.all ? 'Hide answers' : 'Show answers'; r.draw && r.draw(); });
      }
    }
    btn(f.btns, 'Reset', () => mount(b, cfg0, cfg0, fresh, build, false), 't4-reset');
    // "Change numbers": each field edits the cfg and rebuilds the tool
    (r.fields || []).forEach(([key, label, t = 'num', o]) => {
      const lab = document.createElement('label'); lab.appendChild(document.createTextNode(label + ' '));
      let inp; const v = cfg[key];
      if (t === 'sel') {
        inp = document.createElement('select');
        o.forEach(x => { const op = document.createElement('option'); op.value = x[0]; op.textContent = x[1]; inp.appendChild(op); });
        inp.value = v == null ? o[0][0] : String(v);
      } else {
        inp = document.createElement('input');
        if (t === 'chk') { inp.type = 'checkbox'; inp.checked = !!v; }
        else { inp.type = 'text'; inp.value = t === 'list' ? (Array.isArray(v) ? v.map(x => Array.isArray(x) ? x.join(':') : (x && typeof x === 'object' ? JSON.stringify(x) : x)).join(', ') : (v == null ? '' : v)) : (v == null || typeof v === 'object' ? '' : v); inp.size = t === 'list' ? 14 : t === 'text' ? 10 : 4; }
      }
      inp.addEventListener('change', () => {
        let nv;
        if (t === 'chk') nv = inp.checked;
        else if (t === 'sel' || t === 'text') nv = inp.value;
        else if (t === 'list') nv = inp.value.split(',').map(s => s.trim()).filter(s => s !== '').map(s => s.includes(':') ? s.split(':').map(pv) : pv(s));
        else nv = pv(inp.value);
        const c2 = Object.assign({}, cfg); if (nv === undefined) delete c2[key]; else c2[key] = nv;
        mount(b, cfg0, c2, fresh, build, true);
      });
      lab.appendChild(inp); f.row.appendChild(lab);
    });
    if (!(r.fields || []).length) f.set.remove();
    else if (setOpen || (setOpen == null && fresh)) f.set.open = true;
    return r;
  }
  // open (or replace) a tool panel; with no cfg a second press closes it, like the other tools
  function open(id, title, cfg, build, x, y) {
    const AP = window.AwsajPlayer; if (!AP || !AP.panel) return;
    const given = norm(cfg); delete given.k;
    const has = Object.keys(given).length > 0 || (cfg && typeof cfg === 'object' && typeof cfg.k === 'string'), old = document.getElementById(id);
    let pos = null;
    if (old) { if (!has) { old.remove(); return; } pos = [old.style.left, old.style.top]; old.remove(); }
    const t = given.label ? String(given.label) : title; delete given.label;
    AP.panel(id, esc(t), b => mount(b, given, given, !has, build, null), x, y);
    const p = document.getElementById(id);
    if (p && pos) { p.style.left = pos[0]; p.style.top = pos[1]; }
  }
  const out = (f, html) => { f.out.innerHTML = html; };

  /* ========== objects: picture counters ========== */
  function objects(f, c, fresh) {
    const n0 = ni(c.n != null ? c.n : c.count, 5, 0, 60), kind = c.item || c.object || 'apple';
    let groups = Array.isArray(c.groups) ? c.groups.map(g => ni(g, 0, 0, 40)) : fin(num(c.groups)) && num(c.groups) > 1 ? Array(ni(c.groups, 1, 1, 10)).fill(0) : [n0];
    if (!Array.isArray(c.groups) && groups.length > 1) { const g = groups.length; groups = groups.map((x, i) => Math.floor(n0 / g) + (i < n0 % g ? 1 : 0)); }
    const kinds = arr(c.items), cols = arr(c.colors);
    const st = { rev: {} }, W = 900, mode = { cross: false };
    let items = [], order = 0;
    const total = () => items.filter(t => !t.cross).length;
    function layout() {
      const ng = groups.length, gw = (W - 20 * (ng + 1)) / ng, big = Math.max(...groups, 1);
      const per = ng === 1 ? ni(c.rows, big <= 5 ? big : big <= 10 ? 5 : 10, 1, 20) : ni(c.rows, Math.max(1, Math.ceil(Math.sqrt(big))), 1, 10);
      const s = clamp(Math.min((gw - 10) / per - 8, 90), 30, 90);
      items = []; order = 0;
      groups.forEach((g, gi) => {
        const x0 = 20 + gi * (gw + 20), rows = Math.ceil(g / per);
        for (let j = 0; j < g; j++) {
          const inRow = Math.min(per, g - Math.floor(j / per) * per), rx = x0 + gw / 2 - inRow * (s + 8) / 2;
          items.push({ x: rx + (j % per) * (s + 8) + (s + 8) / 2, y: 60 + Math.floor(j / per) * (s + 10) + s / 2, g: gi, s, kind: kinds[gi] || kind, color: cols[gi] || c.color, mark: 0, cross: !!(c.cross && j >= g - ni(c.cross, 0)) });
        }
        void rows;
      });
    }
    function height() { return Math.max(200, ...items.map(t => t.y + t.s / 2 + 30)); }
    let H = 200;
    function draw() {
      const ng = groups.length, gw = (W - 20 * (ng + 1)) / ng;
      let g = '';
      if (ng > 1) groups.forEach((x, gi) => { g += `<rect x="${r1(20 + gi * (gw + 20))}" y="14" width="${r1(gw)}" height="${r1(H - 28)}" rx="22" fill="${['#fff7e0', '#eaf5ff', '#eefae8', '#fdeef0'][gi % 4]}" stroke="${GRAY}" stroke-width="2" stroke-dasharray="10 6"/>`; });
      items.forEach((t, i) => {
        g += `<g class="t4-drag" data-i="${i}">${pic(t.kind, t.x, t.y, t.s, t.color)}<rect x="${r1(t.x - t.s / 2)}" y="${r1(t.y - t.s / 2)}" width="${r1(t.s)}" height="${r1(t.s)}" fill="transparent"/>`;
        if (t.cross) g += L(t.x - t.s / 2, t.y - t.s / 2, t.x + t.s / 2, t.y + t.s / 2, RED, 7) + L(t.x + t.s / 2, t.y - t.s / 2, t.x - t.s / 2, t.y + t.s / 2, RED, 7);
        if (t.mark) g += `<circle cx="${r1(t.x + t.s / 2 - 6)}" cy="${r1(t.y - t.s / 2 + 6)}" r="15" fill="#fff" stroke="${BLUE}" stroke-width="3"/>` + T(t.x + t.s / 2 - 6, t.y - t.s / 2 + 7, t.mark, 17, BLUE);
        g += '</g>';
      });
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      const tq = isQ(c.total) || c.total == null, crossed = items.some(t => t.cross);
      let o = `<span>How many? ${hv(st, 'tot', items.length, tq && !c.show)}</span>`;
      if (groups.length > 1) o += groups.map((x, gi) => `<span>Group ${gi + 1}: ${hv(st, 'g' + gi, items.filter(t => t.g === gi).length, !c.show)}</span>`).join('');
      if (crossed) o += `<span>Left: ${hv(st, 'left', total(), !c.show)}</span>`;
      out(f, o);
    }
    drag(f.view, {
      down: t => { const g = t.closest && t.closest('[data-i]'); return g ? { i: +g.getAttribute('data-i') } : null; },
      move: (p, s) => { const t = items[s.data.i]; t.x = clamp(p[0], t.s / 2, W - t.s / 2); t.y = clamp(p[1], t.s / 2, H - t.s / 2); draw(); },
      up: (p, moved, s) => {
        if (moved) return; const t = items[s.data.i];
        if (mode.cross) t.cross = !t.cross;
        else if (t.mark) { const m = t.mark; items.forEach(u => { if (u.mark > m) u.mark--; }); t.mark = 0; order--; } else t.mark = ++order;
        draw();
      },
    });
    const add = () => { const last = items[items.length - 1], s = last ? last.s : 70; groups[groups.length - 1]++; const k = items.length; items.push({ x: last ? Math.min(W - s / 2, last.x + s + 8) : 80, y: last ? last.y : 60 + s / 2, g: groups.length - 1, s, kind: (last && last.kind) || kind, color: last ? last.color : c.color, mark: 0 }); if (items[k].x >= W - s / 2 - 1 && last) { items[k].x = s; items[k].y = last.y + s + 10; } H = Math.max(H, height()); draw(); };
    btn(f.btns, '+ 1 more', add);
    btn(f.btns, '− 1 less', () => { const t = items.pop(); if (t) { groups[t.g] = Math.max(0, groups[t.g] - 1); if (t.mark) order--; } draw(); });
    const mb = btn(f.btns, 'Tap to: count', () => { mode.cross = !mode.cross; mb.textContent = mode.cross ? 'Tap to: cross out' : 'Tap to: count'; });
    btn(f.btns, 'Clear marks', () => { items.forEach(t => { t.mark = 0; t.cross = false; }); order = 0; draw(); });
    btn(f.btns, 'Line up', () => { groups = groups.map((x, gi) => items.filter(t => t.g === gi).length); const keep = items.map(t => t.cross); layout(); items.forEach((t, i) => { t.cross = keep[i]; }); H = height(); draw(); });
    layout(); H = height(); draw();
    return { st, draw, fields: [['n', 'How many'], ['item', 'Picture', 'sel', Object.keys(PIC).map(k => [k, k])], ['color', 'Color', 'sel', [['', 'picture color']].concat(Object.keys(COLORS).slice(0, 11).map(k => [k, k]))], ['rows', 'In a row'], ['groups', 'Groups (2 or 3, 2)', 'list']] };
  }

  /* ========== patternmaker: repeating and growing patterns ========== */
  const SHAPES = ['circle', 'square', 'triangle', 'rectangle', 'hexagon', 'star', 'heart'];
  function patternmaker(f, c, fresh) {
    const st = { rev: {} }, W = 900;
    if (c.grow || c.mode === 'grow') return growPattern(f, c, st);
    let unit = String(c.pattern || c.rule || 'AB').toUpperCase().replace(/[^A-Z]/g, '') || 'AB';
    const letters = [...new Set(unit.split(''))];
    let items = arr(c.items);
    const kindOf = v => { const s = String(v).toLowerCase(); return COLORS[s] || /^#/.test(s) ? 'color' : 'pic'; };
    const DEFS = { cubes: ['red', 'blue', 'yellow', 'green', 'purple'], counters: ['red', 'yellow', 'blue', 'green', 'purple'], shapes: ['circle', 'square', 'triangle', 'star', 'heart'], pictures: ['apple', 'banana', 'orange', 'flower', 'fish'] };
    const kind0 = c.kind || 'cubes';
    if (items.length < letters.length) items = items.concat((DEFS[kind0] || DEFS.cubes).filter(x => !items.includes(x)).slice(0, letters.length - items.length));
    const look = letters.map((l, i) => ({ l, v: items[i] }));
    const U = unit.length, showN = ni(c.show, U * 2, 0, 30), len = clamp(ni(c.length, showN + U * 2, 1, 30), showN, 30);
    const miss = arr(c.missing).map(x => ni(x, 0) - 1);
    const right = i => unit[i % U];
    let slots = []; let brackets = false, checked = false;
    const reset = () => { slots = []; for (let i = 0; i < len; i++) slots.push(i < showN && !miss.includes(i) ? right(i) : null); };
    const S = clamp(Math.floor(860 / Math.min(len, 12)) - 8, 44, 84), per = Math.min(len, 12);
    function drawItem(letter, x, y, s) {
      const it = look.find(o => o.l === letter); if (!it) return '';
      const v = it.v;
      if (kindOf(v) === 'color') return kind0 === 'counters' ? pic('counter', x, y, s, v) : pic('block', x, y, s, v);
      return pic(v, x, y, s, SHAPES.includes(String(v)) ? FILLS[look.indexOf(it) % FILLS.length].replace('#ffe08a', '#ffd23f') : undefined);
    }
    function draw() {
      const rows = Math.ceil(len / per), H = 50 + rows * (S + 46) + 10;
      let g = '';
      slots.forEach((v, i) => {
        const x = 20 + (W - 40 - per * (S + 8)) / 2 + (i % per) * (S + 8), y = 30 + Math.floor(i / per) * (S + 46), cx = x + S / 2, cy = y + S / 2;
        const isMiss = miss.includes(i), given = i < showN && !isMiss;
        let stroke = given ? 'none' : GRAY;
        if (checked && !given && v) stroke = v === right(i) ? GREEN : RED;
        g += `<g class="tk-sq" data-s="${i}"><rect x="${x}" y="${y}" width="${S}" height="${S}" rx="10" fill="${given ? '#fff' : '#fafafa'}" stroke="${stroke}" stroke-width="${checked && !given && v ? 5 : 2.5}" ${given ? '' : 'stroke-dasharray="8 5"'}/>`;
        if (v) g += drawItem(v, cx, cy, S * 0.82);
        else if (isMiss) g += T(cx, cy, '?', S * 0.5, ORANGE);
        g += '</g>' + T(cx, y + S + 14, i + 1, 15, GRAY, 'middle', 400);
        if (brackets && i % U === 0) { const x2 = x + Math.min(U, per - (i % per)) * (S + 8) - 8; g += `<path d="M${x + 2} ${y + S + 26}v8H${x2 - 2}v-8" stroke="${BLUE}" stroke-width="3" fill="none"/>`; }
      });
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      out(f, `<span>Pattern: ${hq(st, 'unit', unit.split('').join(' '))}</span><span>Repeats every: ${hq(st, 'len', U)} items</span>`);
    }
    f.view.addEventListener('click', e => {
      const s = e.target.closest && e.target.closest('[data-s]'); if (!s) return;
      const i = +s.getAttribute('data-s'); if (i < showN && !miss.includes(i)) return;
      const k = slots[i] == null ? 0 : letters.indexOf(slots[i]) + 1; slots[i] = k >= letters.length ? null : letters[k]; checked = false; draw();
    });
    look.forEach(o => btn(f.btns, 'Add ' + o.v, () => { const i = slots.indexOf(null); if (i >= 0) { slots[i] = o.l; checked = false; draw(); } }));
    btn(f.btns, 'Next ▶', () => { const i = slots.findIndex((v, j) => v !== right(j)); if (i >= 0) { slots[i] = right(i); draw(); } });
    btn(f.btns, 'Check', () => { checked = !checked; draw(); });
    btn(f.btns, 'Show the unit', () => { brackets = !brackets; draw(); });
    btn(f.btns, 'Clear', () => { reset(); checked = false; draw(); });
    reset(); draw();
    return { st, draw, fields: [['pattern', 'Pattern (AB, ABB, AABB, ABC)', 'text'], ['items', 'Colors or pictures', 'list'], ['kind', 'Kind', 'sel', [['cubes', 'cubes'], ['counters', 'counters'], ['shapes', 'shapes'], ['pictures', 'pictures']]], ['show', 'Shown'], ['length', 'Spaces'], ['missing', 'Missing places', 'list']] };
  }
  // growing pattern: term n has start + step × (n − 1) squares; the last terms are "?"
  function growPattern(f, c, st) {
    const W = 900, g0 = Array.isArray(c.grow) ? c.grow.map(x => ni(x, 1, 0, 60)) : null;
    const start = g0 ? g0[0] : ni(c.start, 1, 0, 40), step = g0 && g0.length > 1 ? g0[1] - g0[0] : ni(c.step, 2, -10, 20);
    const termOf = n => start + step * (n - 1);
    let nShown = ni(c.terms, g0 ? g0.length : 3, 1, 8);
    const ask = ni(c.ask, 1, 0, 3), per = ni(c.per, 0, 0, 12), color = col(c.color, '#2f6fbd');
    function draw() {
      const N = nShown + ask, cw = (W - 20) / N, maxT = Math.max(...Array.from({ length: N }, (x, i) => termOf(i + 1)), 1);
      const pr = per || Math.max(1, Math.ceil(Math.sqrt(maxT))), sq = clamp(Math.min((cw - 20) / pr, 50), 10, 50), rowsMax = Math.ceil(maxT / pr), H = 40 + rowsMax * sq + 90;
      let g = '';
      for (let i = 0; i < N; i++) {
        const t = termOf(i + 1), x0 = 10 + i * cw, q = i >= nShown, rows = Math.ceil(t / pr), hid = q && !shown(st, 't' + i);
        for (let j = 0; j < t; j++) {
          const rx = Math.min(pr, t - Math.floor(j / pr) * pr);
          void rx;
          const x = x0 + cw / 2 - pr * sq / 2 + (j % pr) * sq, y = 30 + (rowsMax - rows + Math.floor(j / pr)) * sq;
          if (!hid) g += `<rect x="${r1(x)}" y="${r1(y)}" width="${r1(sq)}" height="${r1(sq)}" fill="${q ? '#a8d5a2' : color}" stroke="${INK}" stroke-width="2"/>`;
        }
        if (hid) g += `<rect x="${r1(x0 + 12)}" y="30" width="${r1(cw - 24)}" height="${r1(rowsMax * sq)}" rx="10" fill="#fff8e6" stroke="${ORANGE}" stroke-width="3" stroke-dasharray="8 5" class="tk-q" data-q="t${i}"/>` + T(x0 + cw / 2, 30 + rowsMax * sq / 2, '?', 40, ORANGE);
        g += T(x0 + cw / 2, 50 + rowsMax * sq, 'Term ' + (i + 1), 18, GRAY, 'middle', 400) + qbox(st, 'n' + i, x0 + cw / 2, 82 + rowsMax * sq, t, q, 24);
      }
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      out(f, `<span>Rule: ${hq(st, 'rule', (step >= 0 ? 'add ' + step : 'subtract ' + -step) + ' each time')}</span><span>Term 10: ${hq(st, 't10', termOf(10))}</span>`);
    }
    btn(f.btns, 'Next term ▶', () => { if (nShown < 8) { nShown++; draw(); } });
    btn(f.btns, '◀ Back', () => { if (nShown > 1) { nShown--; draw(); } });
    draw();
    return { st, draw, fields: [['start', 'Term 1'], ['step', 'Add each time'], ['terms', 'Terms shown'], ['ask', 'Terms to find'], ['per', 'Squares in a row']] };
  }

  /* ========== unitmeasure: measure with non-standard units ========== */
  const UNIT_W = { cube: 1, block: 1, clip: 1, 'paper clip': 1, hand: 1, straw: 1, footprint: 1, foot: 1, counter: 1 };
  function unitShape(u, x, y, w, h, i) {
    const k = String(u).toLowerCase();
    if (k.includes('clip')) return `<path d="M${r1(x + w * 0.2)} ${r1(y + h * 0.32)}H${r1(x + w * 0.85)}Q${r1(x + w * 0.98)} ${r1(y + h * 0.5)} ${r1(x + w * 0.85)} ${r1(y + h * 0.68)}H${r1(x + w * 0.12)}Q${r1(x + w * 0.02)} ${r1(y + h * 0.5)} ${r1(x + w * 0.12)} ${r1(y + h * 0.4)}H${r1(x + w * 0.75)}Q${r1(x + w * 0.82)} ${r1(y + h * 0.5)} ${r1(x + w * 0.75)} ${r1(y + h * 0.58)}H${r1(x + w * 0.28)}" stroke="${['#2f6fbd', '#e63946', '#3a9d48', '#9b5de5'][i % 4]}" stroke-width="5" fill="none" stroke-linecap="round"/>`;
    if (k.includes('hand')) return `<g transform="translate(${r1(x)} ${r1(y)}) scale(${r1(w / 100 * 100) / 100} ${r1(h / 100 * 100) / 100})"><path d="M4 66Q2 40 20 36L60 32Q70 20 80 30L96 40Q98 48 88 48L74 44L96 52Q98 60 90 60L74 58L94 66Q96 74 86 74L72 70L88 78Q88 86 80 86L50 88Q10 90 4 66Z" fill="#f2c9a0" stroke="${INK}" stroke-width="4"/></g>`;
    if (k.includes('foot')) return `<g transform="translate(${r1(x)} ${r1(y)}) scale(${r1(w / 100 * 100) / 100} ${r1(h / 100 * 100) / 100})"><path d="M6 58Q4 34 30 32L70 34Q90 36 92 52Q94 70 72 70L30 72Q8 74 6 58Z" fill="#c9b3f0" stroke="${INK}" stroke-width="4"/></g>`;
    if (k.includes('straw')) return `<rect x="${r1(x + 1)}" y="${r1(y + h * 0.38)}" width="${r1(w - 2)}" height="${r1(h * 0.24)}" rx="4" fill="${i % 2 ? '#4cc9f0' : '#f48fb1'}" stroke="${INK}" stroke-width="2.5"/>`;
    if (k.includes('counter')) return C(x + w / 2, y + h / 2, Math.min(w, h) / 2 - 2, i % 2 ? GOLD : '#e63946');
    return `<rect x="${r1(x + 1)}" y="${r1(y + 1)}" width="${r1(w - 2)}" height="${r1(h - 2)}" rx="4" fill="${['#e63946', '#2f6fbd', '#ffd23f', '#3a9d48'][Math.floor(i / (k.includes('block') ? 1 : 1)) % 2 ? 1 : 0]}" stroke="${INK}" stroke-width="2.5"/><rect x="${r1(x + w * 0.3)}" y="${r1(y + h * 0.3)}" width="${r1(w * 0.4)}" height="${r1(h * 0.4)}" rx="3" fill="#fff" fill-opacity=".3"/>`;
  }
  function unitmeasure(f, c, fresh) {
    const st = { rev: {} }, W = 900;
    const things = (Array.isArray(c.objects) && c.objects.length ? c.objects : [{ object: c.object || c.item || 'pencil', length: c.length != null ? c.length : 5, color: c.color }])
      .slice(0, 4).map((o, i) => typeof o === 'object' ? o : { object: c.object || 'pencil', length: o })
      .map((o, i) => ({ object: o.object || o.item || 'pencil', len: clamp(nn(o.length, 5), 0.5, 20), color: o.color, ans: Array.isArray(c.answers) && c.answers[i] != null ? c.answers[i] : i === 0 && c.answer != null ? c.answer : null, placed: 0 }));
    const unit = String(c.unit || 'cube').toLowerCase(), uw = unit.includes('hand') || unit.includes('foot') ? 1.6 : unit.includes('clip') ? 1.4 : unit.includes('straw') ? 2.4 : 1;
    const maxL = Math.max(...things.map(t => t.len));
    const U = clamp(Math.floor(780 / maxL), 24, 110), uh = clamp(U / uw, 24, 60), x0 = 60;
    let sel = 0;
    const plural = n => n === 1 ? unit : (unit.endsWith('foot') ? unit.replace(/foot$/, 'feet') : unit + 's');
    function draw() {
      const rowH = Math.max(uh, 50) + 90, H = 30 + things.length * rowH;
      let g = '';
      things.forEach((t, i) => {
        const y = 30 + i * rowH, h = 46, w = t.len * U;
        g += `<g class="tk-sq" data-row="${i}">${i === sel && things.length > 1 ? `<rect x="6" y="${y - 10}" width="${W - 12}" height="${rowH - 8}" rx="14" fill="#f2f7ff" stroke="${BLUE}" stroke-width="2"/>` : ''}` + longPic(t.object, x0, y + h / 2, w, h, t.color);
        g += L(x0, y - 6, x0, y + h + uh + 20, GRAY, 2, 'stroke-dasharray="6 5"') + '</g>';
        for (let k = 0; k < t.placed; k++) {
          const ux = x0 + k * U;
          g += unitShape(unit, ux, y + h + 10, U, uh, k) + T(ux + U / 2, y + h + uh + 26, k + 1, 17, BLUE);
        }
      });
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      out(f, things.map((t, i) => {
        const v = t.ans != null ? t.ans : (Number.isInteger(t.len) ? t.len : 'about ' + Math.round(t.len));
        return `<span>The ${esc(t.object)} is ${hq(st, 'l' + i, v)} ${esc(plural(2))} long.</span>`;
      }).join('') + (things.length > 1 ? `<span>Longest: ${hq(st, 'long', things.slice().sort((a, b) => b.len - a.len)[0].object)}</span>` : ''));
    }
    f.view.addEventListener('click', e => { const r = e.target.closest && e.target.closest('[data-row]'); if (r) { sel = +r.getAttribute('data-row'); draw(); } });
    const cur = () => things[sel];
    btn(f.btns, 'Add a ' + unit, () => { const t = cur(); if (t.placed < Math.ceil(t.len) + 2) { t.placed++; draw(); } });
    btn(f.btns, 'Take one off', () => { const t = cur(); if (t.placed > 0) { t.placed--; draw(); } });
    btn(f.btns, 'Fill', () => { things.forEach(t => { t.placed = Math.ceil(t.len - 0.25); }); draw(); });
    btn(f.btns, 'Clear', () => { things.forEach(t => { t.placed = 0; }); draw(); });
    draw();
    return { st, draw, fields: [['object', 'Object', 'sel', ['pencil', 'crayon', 'ribbon', 'stick', 'straw', 'worm', 'snake', 'book', 'spoon', 'key', 'paintbrush', 'train', 'rope', 'scarf', 'feather', 'nail'].map(k => [k, k])], ['length', 'Length (units)'], ['unit', 'Unit', 'sel', [['cube', 'cubes'], ['paper clip', 'paper clips'], ['hand', 'hands'], ['footprint', 'footprints'], ['straw', 'straws'], ['counter', 'counters'], ['block', 'blocks']]]] };
  }
  void UNIT_W;

  /* ========== position: a scene with objects on, in, under, next to... ========== */
  function position(f, c, fresh) {
    const st = { rev: {} }, W = 900, H = 560, FLOOR = 520, s = 92;
    let list = arr(c.items).map(o => typeof o === 'string' ? { item: o } : o);
    if (!list.length) list = c.item ? [{ item: c.item, at: c.at || 'on' }] : [{ item: 'ball', at: 'on' }, { item: 'bear', at: 'under' }, { item: 'cat', at: 'next to' }];
    const scene = c.scene === 'box' || c.scene === 'table' ? c.scene : list.some(o => /^in$|inside/.test(String(o.at))) ? 'box' : 'table';
    const M = scene === 'box' ? { x0: 320, x1: 580, top: 300, bot: FLOOR, name: c.name || 'box' } : { x0: 270, x1: 630, top: 270, bot: FLOOR, name: c.name || 'table' };
    const mid = (M.x0 + M.x1) / 2;
    let side = 0;
    const items = list.slice(0, 6).map((o, i) => {
      const at = String(o.at || 'next to').toLowerCase().trim();
      let x = mid + (i % 2 ? 50 : -50) * Math.floor((i + 1) / 2) * 0, y = 0, z = 0;
      if (at === 'on' || at === 'on top of') y = M.top - s / 2 + (scene === 'table' ? 6 : -2);
      else if (at === 'in' || at === 'inside') { y = M.top + 6; z = -1; }
      else if (at === 'above' || at === 'over') y = M.top - s / 2 - 150;
      else if (at === 'under' || at === 'below' || at === 'underneath' || at === 'beneath') y = FLOOR - s / 2 - 4;
      else if (at === 'behind') { y = M.top - s / 2 + 34; x = mid + 40; z = -2; }
      else if (at === 'in front of') { y = FLOOR - s / 2 + 10; x = mid; z = 2; }
      else { const left = at.includes('left') || (!at.includes('right') && side++ % 2 === 0); x = left ? M.x0 - s / 2 - 30 - Math.floor(i / 2) * 6 : M.x1 + s / 2 + 30; y = FLOOR - s / 2 - 4; }
      return { item: o.item || o.object || 'ball', color: o.color, x, y, z, fixed: (at === 'behind' || at === 'in front of') ? at : null };
    });
    // on top of each other: spread items that start at the same place
    items.forEach((t, i) => { const same = items.filter((u, j) => j < i && Math.abs(u.x - t.x) < 40 && Math.abs(u.y - t.y) < 40).length; if (same) t.x += same * (s + 12) * (same % 2 ? 1 : -1); });
    function word(t) {
      if (t.fixed) return t.fixed;
      const over = t.x > M.x0 - 10 && t.x < M.x1 + 10, bottom = t.y + s / 2;
      if (scene === 'box') {
        if (over && t.y > M.top - 40 && t.y < M.bot) return 'in';
        if (over && t.y <= M.top - 40) return bottom >= M.top - 30 ? 'on' : 'above';
        return 'next to';
      }
      if (over && t.y < M.top) return bottom >= M.top - 30 ? 'on' : 'above';
      if (over && t.y > M.top + 20) return 'under';
      return 'next to';
    }
    function sceneBack() {
      if (scene === 'box') return `<path d="M${M.x0} ${M.top}L${M.x0 + 40} ${M.top - 40}H${M.x1 + 40}L${M.x1} ${M.top}Z" fill="#a0703c" stroke="${INK}" stroke-width="3"/><path d="M${M.x1} ${M.top}L${M.x1 + 40} ${M.top - 40}V${M.bot - 40}L${M.x1} ${M.bot}Z" fill="#b5835a" stroke="${INK}" stroke-width="3"/>`;
      return '';
    }
    function sceneFront() {
      if (scene === 'box') return `<rect x="${M.x0}" y="${M.top}" width="${M.x1 - M.x0}" height="${M.bot - M.top}" fill="#d9a066" stroke="${INK}" stroke-width="3"/>`;
      return `<rect x="${M.x0 - 20}" y="${M.top}" width="${M.x1 - M.x0 + 40}" height="24" rx="6" fill="#b5835a" stroke="${INK}" stroke-width="3"/><rect x="${M.x0}" y="${M.top + 24}" width="22" height="${M.bot - M.top - 24}" fill="#a0703c" stroke="${INK}" stroke-width="3"/><rect x="${M.x1 - 22}" y="${M.top + 24}" width="22" height="${M.bot - M.top - 24}" fill="#a0703c" stroke="${INK}" stroke-width="3"/>`;
    }
    function draw() {
      const one = t => `<g class="t4-drag" data-i="${items.indexOf(t)}">${pic(t.item, t.x, t.y, t.z === 2 ? s * 1.1 : s, t.color)}<rect x="${r1(t.x - s / 2)}" y="${r1(t.y - s / 2)}" width="${s}" height="${s}" fill="transparent"/></g>`;
      const behind = items.filter(t => word(t) === 'behind' || word(t) === 'in'), front = items.filter(t => !behind.includes(t));
      const g = `<rect x="0" y="${FLOOR}" width="${W}" height="${H - FLOOR}" fill="#e9e4d4"/>` + L(0, FLOOR, W, FLOOR, GRAY, 3) +
        sceneBack() + behind.filter(t => word(t) === 'behind').map(one).join('') + (scene === 'box' ? behind.filter(t => word(t) === 'in').map(one).join('') : '') + sceneFront() +
        (scene !== 'box' ? behind.filter(t => word(t) === 'in').map(one).join('') : '') + front.map(one).join('');
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      const ask = c.ask == null ? null : ni(c.ask, 1) - 1;
      out(f, items.map((t, i) => `<span>The ${esc(picKind(t.item) === 'counter' ? t.item : t.item)} is ${ask == null || ask === i ? hq(st, 'w' + i, word(t)) : `<b>${esc(word(t))}</b>`} the ${esc(M.name)}.</span>`).join(''));
    }
    drag(f.view, {
      down: t => { const g = t.closest && t.closest('[data-i]'); return g ? { i: +g.getAttribute('data-i') } : null; },
      move: (p, d) => { const t = items[d.data.i]; t.x = clamp(p[0], s / 2, W - s / 2); t.y = clamp(p[1], s / 2, FLOOR - s / 2 + 10); t.fixed = null; t.z = 0; st.rev['w' + d.data.i] = false; draw(); },
    });
    if (c.words !== false) btn(f.btns, 'Position words', () => { const w = f.b.querySelector('.t4-words'); if (w) w.remove(); else { const d = document.createElement('div'); d.className = 't4-words'; d.innerHTML = ['on', 'in', 'under', 'next to', 'above', 'below', 'behind', 'in front of', 'between'].map(x => `<span>${x}</span>`).join(''); f.out.after(d); } });
    draw();
    return { st, draw, fields: [['scene', 'Scene', 'sel', [['table', 'table'], ['box', 'box']]], ['item', 'Object', 'sel', Object.keys(PIC).map(k => [k, k])], ['at', 'Position', 'sel', ['on', 'in', 'under', 'next to', 'above', 'behind', 'in front of'].map(k => [k, k])]] };
  }

  /* ========== fingers: finger patterns 0 to 10 ========== */
  function fingers(f, c, fresh) {
    const st = { rev: {} };
    let n = ni(c.n != null ? c.n : c.count, 5, 0, 10);
    const hands = ni(c.hands, n > 5 ? 2 : (c.hands == null ? 2 : 1), 1, 2), thumbFirst = c.order === 'thumb';
    const ord = thumbFirst ? [0, 1, 2, 3, 4] : [1, 2, 3, 4, 0];
    let up = [];
    const setN = k => { up = Array(10).fill(false); for (let i = 0; i < k; i++) up[Math.floor(i / 5) * 5 + ord[i % 5]] = true; };
    setN(n);
    const SKIN = '#f2c9a0', SKIN2 = '#e2b088';
    // one hand, thumb on the right, at x; h = 0 or 1
    function hand(h, x, mirror) {
      const base = h * 5, fx = [null, 128, 92, 56, 20], fh = [null, 126, 142, 128, 100];
      let g = `<g transform="translate(${mirror ? x + 170 : x} 40) scale(${mirror ? -1 : 1} 1)">`;
      for (let k = 1; k <= 4; k++) {
        const on = up[base + k], hgt = on ? fh[k] : 34;
        g += `<rect class="tk-sq" data-f="${base + k}" x="${fx[k] - 16}" y="${200 - hgt}" width="32" height="${hgt + 30}" rx="16" fill="${on ? SKIN : SKIN2}" stroke="${INK}" stroke-width="3"/>`;
        if (on) g += `<path d="M${fx[k] - 8} ${200 - hgt + 12}h16" stroke="#fff" stroke-opacity=".6" stroke-width="5" stroke-linecap="round"/>`;
      }
      const ton = up[base];
      if (ton) g += `<rect class="tk-sq" data-f="${base}" x="132" y="180" width="36" height="120" rx="18" fill="${SKIN}" stroke="${INK}" stroke-width="3" transform="rotate(38 150 300)"/>`;
      g += `<rect x="2" y="190" width="160" height="150" rx="44" fill="${SKIN}" stroke="${INK}" stroke-width="3"/>`;
      if (!ton) g += `<rect class="tk-sq" data-f="${base}" x="70" y="262" width="84" height="32" rx="16" fill="${SKIN2}" stroke="${INK}" stroke-width="3"/>`;
      g += `<rect x="40" y="340" width="90" height="40" fill="${SKIN}" stroke="${INK}" stroke-width="3"/></g>`;
      return g;
    }
    function draw() {
      const W = hands === 2 ? 560 : 300, H = 400;
      let g = hands === 2 ? hand(0, 40, false) + hand(1, 340, true) : hand(0, 60, false);
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      const cnt = up.slice(0, hands * 5).filter(Boolean).length;
      out(f, `<span>How many fingers? ${hv(st, 'n', cnt, !c.show)}</span>` + (hands === 2 && cnt > 5 ? `<span>${hv(st, 'a', up.slice(0, 5).filter(Boolean).length, !c.show)} and ${hv(st, 'b', up.slice(5).filter(Boolean).length, !c.show)}</span>` : ''));
    }
    f.view.addEventListener('click', e => { const t = e.target.closest && e.target.closest('[data-f]'); if (t) { const i = +t.getAttribute('data-f'); up[i] = !up[i]; st.rev = {}; draw(); } });
    const cnt = () => up.slice(0, hands * 5).filter(Boolean).length;
    btn(f.btns, '+ 1 more', () => { setN(Math.min(hands * 5, cnt() + 1)); draw(); });
    btn(f.btns, '− 1 less', () => { setN(Math.max(0, cnt() - 1)); draw(); });
    let cov = false;
    btn(f.btns, 'Flash', () => { cov = false; f.view.style.visibility = ''; setTimeout(() => { f.view.style.visibility = 'hidden'; cov = true; }, 1500); });
    btn(f.btns, 'Show hands', () => { cov = false; f.view.style.visibility = ''; });
    void cov;
    draw();
    return { st, draw, fields: [['n', 'Fingers (0 to 10)'], ['hands', 'Hands (1 or 2)'], ['order', 'Start with', 'sel', [['index', 'pointer finger'], ['thumb', 'thumb']]]] };
  }

  /* ========== scale: weighing scale (dial) and pan balance ========== */
  const SCALE_DEF = { kg: [10, 1], g: [1000, 100], lb: [10, 1], oz: [16, 2] };
  function scale(f, c, fresh) {
    const st = { rev: {} };
    if (c.type === 'pans' || c.type === 'balance' || c.left != null || c.right != null) return pans(f, c, st);
    const unit = SCALE_DEF[c.unit] ? c.unit : 'kg', W = 900, H = 640, cx = 450, cy = 400, Rr = 200;
    const max = nn(c.max, SCALE_DEF[unit][0]), step = nn(c.step, SCALE_DEF[unit][1]), minor = ni(c.minor, step >= 100 ? 4 : step === 2 ? 2 : 2, 1, 10);
    const q = isQ(c.mass) || isQ(c.reading) || c.reading == null && c.show !== true;
    let v = clamp(nn(isQ(c.mass) ? ans(c, 0, NaN) : (c.mass != null ? c.mass : c.value), unit === 'g' ? 400 : unit === 'oz' ? 6 : 3), 0, max);
    const snap = x => { const m = step / minor; return clamp(Math.round(x / m) * m, 0, max); };
    const ang = x => (-150 + 300 * x / max) * Math.PI / 180;
    function draw() {
      let g = `<path d="M${cx - 200} 150H${cx + 200}L${cx + 170} 180H${cx - 170}Z" fill="#cfd6de" stroke="${INK}" stroke-width="3"/>` +
        (c.object || c.item ? pic(c.object || c.item, cx, 100, 110, c.color) : '') +
        `<rect x="${cx - 30}" y="180" width="60" height="22" fill="#9aa3ad" stroke="${INK}" stroke-width="3"/><rect x="${cx - 250}" y="196" width="500" height="430" rx="60" fill="#e63946" stroke="${INK}" stroke-width="3"/>` + C(cx, cy, Rr + 10, '#fff');
      const nT = Math.round(max / step) * minor;
      for (let i = 0; i <= nT; i++) {
        const val = i * step / minor, a = ang(val), big = i % minor === 0, r0 = big ? Rr - 30 : Rr - 16;
        g += L(cx + Rr * Math.sin(a), cy - Rr * Math.cos(a), cx + r0 * Math.sin(a), cy - r0 * Math.cos(a), INK, big ? 4 : 2);
        if (big) g += T(cx + (Rr - 58) * Math.sin(a), cy - (Rr - 58) * Math.cos(a), fmt(Math.round(val * 1000) / 1000), max >= 1000 ? 20 : 26);
      }
      const a = ang(v);
      g += `<g class="t4-needle"><line x1="${cx}" y1="${cy}" x2="${r1(cx + (Rr - 20) * Math.sin(a))}" y2="${r1(cy - (Rr - 20) * Math.cos(a))}" stroke="${RED}" stroke-width="7" stroke-linecap="round"/></g>` + C(cx, cy, 14, INK) + T(cx, cy + 80, unit, 30);
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      out(f, `<span>Mass: ${hv(st, 'm', fmt(Math.round(v * 1000) / 1000) + ' ' + unit, q)}</span><span>Each small mark: ${hq(st, 'mk', fmt(step / minor) + ' ' + unit)}</span>`);
    }
    drag(f.view, {
      down: (t, p) => Math.hypot(p[0] - cx, p[1] - cy) < Rr + 20 ? {} : null,
      move: p => { let a = Math.atan2(p[0] - cx, -(p[1] - cy)) * 180 / Math.PI; a = clamp(a, -150, 150); v = snap((a + 150) / 300 * max); st.rev = {}; draw(); },
    });
    btn(f.btns, '− ' + fmt(step / minor), () => { v = snap(v - step / minor); draw(); });
    btn(f.btns, '+ ' + fmt(step / minor), () => { v = snap(v + step / minor); draw(); });
    draw();
    return { st, draw, fields: [['mass', 'Mass'], ['unit', 'Unit', 'sel', [['kg', 'kg'], ['g', 'g'], ['lb', 'pounds'], ['oz', 'ounces']]], ['max', 'Up to'], ['step', 'Number every'], ['minor', 'Parts between numbers'], ['object', 'Object', 'sel', [['', 'none']].concat(Object.keys(PIC).map(k => [k, k]))]] };
  }
  // a pan balance: the heavier side goes down; cubes can be added to either side
  function pans(f, c, st) {
    const W = 900, H = 520;
    const side = (o, d) => { o = o == null ? d : o; if (typeof o !== 'object') o = fin(num(o)) ? { item: 'cube', n: num(o) } : { item: o, n: 1 }; const k = picKind(o.item || 'cube'); return { item: o.item || 'cube', n: ni(o.n, 1, 0, 20), mass: nn(o.mass, k === 'cube' || k === 'block' ? 1 : NaN), color: o.color }; };
    const Ls = side(c.left, { item: 'apple', n: 1, mass: 4 }), Rs = side(c.right, { item: 'cube', n: 4 });
    let addL = 0, addR = 0;
    const massOf = (s, add) => (fin(s.mass) ? s.mass * s.n : NaN) + add;
    function draw() {
      let mL = massOf(Ls, addL), mR = massOf(Rs, addR);
      let dir = c.heavier === 'left' ? -1 : c.heavier === 'right' ? 1 : c.heavier === 'equal' ? 0 : 0;
      if (fin(mL) && fin(mR)) dir = mL > mR ? -1 : mL < mR ? 1 : 0;
      else if (addL !== addR) dir = addL > addR ? -1 : 1;
      const a = dir * 12 * Math.PI / 180, cx = 450, py = 170, arm = 300;
      const lx = cx - arm * Math.cos(a), rx = cx + arm * Math.cos(a), yL = py - arm * Math.sin(a), yR = py + arm * Math.sin(a);
      const pan = (x, y, s, add, sideKey) => {
        let g = L(x, y, x - 110, y + 120, INK, 2) + L(x, y, x + 110, y + 120, INK, 2) + `<path d="M${x - 130} ${y + 120}H${x + 130}Q${x + 110} ${y + 160} ${x} ${y + 160}Q${x - 110} ${y + 160} ${x - 130} ${y + 120}Z" fill="#cfd6de" stroke="${INK}" stroke-width="3"/>`;
        const list = []; for (let i = 0; i < s.n; i++) list.push([s.item, s.color]); for (let i = 0; i < add; i++) list.push(['cube', '#3a9d48']);
        const sz = list.length > 8 ? 34 : list.length > 4 ? 44 : 62, per = Math.max(1, Math.floor(220 / (sz + 4)));
        list.forEach((it, i) => { g += pic(it[0], x - Math.min(list.length, per) * (sz + 4) / 2 + (i % per) * (sz + 4) + sz / 2, y + 120 - sz / 2 - Math.floor(i / per) * (sz - 4), sz, it[1]); });
        return `<g data-side="${sideKey}">` + g + '</g>';
      };
      let g = `<path d="M${cx - 90} ${H - 20}H${cx + 90}L${cx + 30} ${H - 60}H${cx - 30}Z" fill="#9aa3ad" stroke="${INK}" stroke-width="3"/>` + R(cx - 14, py, 28, H - 60 - py, '#cfd6de') +
        L(lx, yL, rx, yR, INK, 10) + C(cx, py, 14, GOLD) + pan(lx, yL, Ls, addL, 'L') + pan(rx, yR, Rs, addR, 'R');
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      const word = dir < 0 ? 'left' : dir > 0 ? 'right' : 'equal';
      out(f, dir === 0 ? `<span>The sides are ${hq(st, 'eq', 'equal (balanced)')}</span>` : `<span>Heavier: ${hq(st, 'h', 'the ' + word + ' side')}</span><span>Lighter: ${hq(st, 'l', 'the ' + (dir < 0 ? 'right' : 'left') + ' side')}</span>`);
    }
    btn(f.btns, '+ cube left', () => { addL++; st.rev = {}; draw(); });
    btn(f.btns, '+ cube right', () => { addR++; st.rev = {}; draw(); });
    btn(f.btns, 'Take cubes off', () => { addL = addR = 0; st.rev = {}; draw(); });
    draw();
    return { st, draw, fields: [] };
  }

  /* ========== dotcards: dot, dice and domino patterns ========== */
  const DICE = { 0: [], 1: [[1, 1]], 2: [[0, 0], [2, 2]], 3: [[0, 0], [1, 1], [2, 2]], 4: [[0, 0], [2, 0], [0, 2], [2, 2]], 5: [[0, 0], [2, 0], [1, 1], [0, 2], [2, 2]], 6: [[0, 0], [2, 0], [0, 1], [2, 1], [0, 2], [2, 2]], 7: [[0, 0], [2, 0], [0, 1], [1, 1], [2, 1], [0, 2], [2, 2]], 8: [[0, 0], [1, 0], [2, 0], [0, 1], [2, 1], [0, 2], [1, 2], [2, 2]], 9: [[0, 0], [1, 0], [2, 0], [0, 1], [1, 1], [2, 1], [0, 2], [1, 2], [2, 2]] };
  function dotsOn(n, layout, x, y, w, h, color, seed) {
    let pts = [];
    if (layout === 'frame') { const cols = 5, rws = n > 5 ? 2 : 1; for (let i = 0; i < (rws === 2 ? 10 : 5); i++) pts.push([(i % 5 + 0.5) / cols, (Math.floor(i / 5) + 0.5) / rws, i < n]); }
    else if (layout === 'line') for (let i = 0; i < n; i++) pts.push([(i + 0.5) / n, 0.5, true]);
    else if (layout === 'scatter') { let s = seed || 7; const rr = () => (s = (s * 9301 + 49297) % 233280) / 233280; for (let i = 0; i < n; i++) { let p, k = 0; do { p = [0.12 + rr() * 0.76, 0.12 + rr() * 0.76]; k++; } while (k < 40 && pts.some(q => Math.hypot(q[0] - p[0], q[1] - p[1]) < 0.22)); pts.push([p[0], p[1], true]); } }
    else if (n <= 9) pts = DICE[n].map(p => [(p[0] + 0.5) / 3, (p[1] + 0.5) / 3, true]);
    else { for (let i = 0; i < 10; i++) pts.push([(i % 5 + 0.5) / 5, (Math.floor(i / 5) * 2 + 0.5) / 3 + 0.17, true]); }
    const r = Math.min(w, h) * (layout === 'frame' ? 0.08 : layout === 'line' ? Math.min(0.09, 0.4 / Math.max(n, 1)) : n > 9 ? 0.07 : 0.1);
    let g = '';
    if (layout === 'frame') { const rws = n > 5 ? 2 : 1, cw = w / 5, ch = h / rws; for (let i = 0; i < rws * 5; i++) g += `<rect x="${r1(x + (i % 5) * cw)}" y="${r1(y + Math.floor(i / 5) * ch)}" width="${r1(cw)}" height="${r1(ch)}" fill="none" stroke="${INK}" stroke-width="2.5"/>`; }
    pts.forEach(p => { if (p[2]) g += `<circle cx="${r1(x + p[0] * w)}" cy="${r1(y + p[1] * h)}" r="${r1(r)}" fill="${color}"/>`; });
    return g;
  }
  function dotcards(f, c, fresh) {
    const st = { rev: {} }, LAY = ['dice', 'domino', 'frame', 'scatter', 'line'];
    let n = ni(c.n != null ? c.n : c.count, 5, 0, 10), n2 = c.n2 != null ? ni(c.n2, 0, 0, 10) : null;
    let layout = LAY.includes(c.layout) ? c.layout : 'dice', covered = false, seed = 7, timer = null;
    if (layout === 'domino' && n2 == null) { n2 = Math.floor(n / 2); n = n - n2; }
    const color = col(c.color, INK), max = ni(c.max, 6, 1, 10), secs = nn(c.flash, 2);
    function draw() {
      const two = n2 != null, W = two ? 620 : 340, H = 320;
      let g = '';
      const card = (x, k) => {
        const lay = layout === 'domino' ? 'dice' : layout;
        return `<rect x="${x}" y="20" width="280" height="280" rx="26" fill="${covered ? '#2f6fbd' : '#fff'}" stroke="${INK}" stroke-width="4"/>` + (covered ? `<path d="M${x + 40} 60l200 200M${x + 240} 60l-200 200" stroke="#fff" stroke-opacity=".35" stroke-width="10"/>` : dotsOn(k, lay, x + 28, 48, 224, 224, color, seed + k));
      };
      if (layout === 'domino' && two) g = `<rect x="20" y="20" width="580" height="280" rx="26" fill="${covered ? '#2f6fbd' : '#fff'}" stroke="${INK}" stroke-width="4"/>` + (covered ? '' : L(310, 40, 310, 280, INK, 4) + dotsOn(n, 'dice', 48, 48, 224, 224, color) + dotsOn(n2, 'dice', 348, 48, 224, 224, color));
      else { g = card(30, n); if (two) g += card(310, n2); }
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      out(f, `<span>How many dots? ${hv(st, 'n', n + (n2 || 0), !c.show)}</span>` + (two ? `<span>${hv(st, 'a', n, !c.show)} and ${hv(st, 'b', n2, !c.show)}</span>` : ''));
    }
    btn(f.btns, 'Flash', () => { clearTimeout(timer); covered = false; draw(); timer = setTimeout(() => { covered = true; draw(); }, secs * 1000); });
    btn(f.btns, 'Cover / show', () => { clearTimeout(timer); covered = !covered; draw(); });
    btn(f.btns, 'New card', () => { clearTimeout(timer); covered = false; st.rev = {}; seed = rnd(1, 9999); n = rnd(1, max); if (n2 != null) n2 = rnd(0, max); draw(); });
    btn(f.btns, '+ 1', () => { n = Math.min(10, n + 1); st.rev = {}; draw(); });
    btn(f.btns, '− 1', () => { n = Math.max(0, n - 1); st.rev = {}; draw(); });
    const lb = btn(f.btns, 'Pattern: ' + layout, () => { layout = LAY[(LAY.indexOf(layout) + 1) % LAY.length]; if (layout === 'domino' && n2 == null) n2 = 0; lb.textContent = 'Pattern: ' + layout; draw(); });
    draw();
    return { st, draw, fields: [['n', 'Dots (0 to 10)'], ['n2', 'Second card'], ['layout', 'Pattern', 'sel', LAY.map(k => [k, k])], ['flash', 'Flash (seconds)'], ['max', 'New card up to']] };
  }

  /* ========== ruler: cm or inch ruler with an object above it ========== */
  function ruler(f, c, fresh) {
    const st = { rev: {} }, inch = c.unit === 'in' || c.unit === 'inch' || c.unit === 'inches';
    const len = ni(c.length, inch ? 12 : 15, 1, inch ? 36 : 200), W = 960, x0 = 40, U = (W - 80) / len;
    const every = U >= 24 ? 1 : U >= 10 ? 5 : 10;
    const sub = U < 24 ? 1 : inch ? ({ halves: 2, half: 2, quarters: 4, quarter: 4, eighths: 8 }[c.marks] || 4) : (c.marks === 'mm' || c.mm ? 10 : c.marks === 'half' || c.marks === 'halves' ? 2 : 1);
    let a = nn(c.start, 0), b = c.end != null ? nn(c.end, NaN) : NaN;
    const olen = nn(c.size != null ? c.size : c.objlen, NaN);
    if (!fin(b)) b = a + (fin(olen) ? olen : Math.min(len, inch ? 5 : 8));
    a = clamp(a, 0, len); b = clamp(b, a, len);
    const unitW = inch ? 'inches' : 'cm', u1 = inch ? 'in' : 'cm', snapTo = inch ? 1 / 4 : (sub === 10 ? 0.1 : 0.5);
    const q = !c.show;
    function draw() {
      const H = 300, ry = 170;
      let g = longPic(c.object || c.item || 'pencil', x0 + a * U, 110, (b - a) * U, 50, c.color);
      g = `<g class="t4-drag" data-o="1">${g}<rect x="${r1(x0 + a * U)}" y="80" width="${r1((b - a) * U)}" height="60" fill="transparent"/></g>`;
      g += L(x0 + a * U, 70, x0 + a * U, ry, BLUE, 2, 'stroke-dasharray="6 5"') + L(x0 + b * U, 70, x0 + b * U, ry, BLUE, 2, 'stroke-dasharray="6 5"');
      g += `<rect x="${x0 - 24}" y="${ry}" width="${len * U + 48}" height="100" rx="6" fill="#fff3c4" stroke="${INK}" stroke-width="3"/>`;
      for (let i = 0; i <= len * sub; i++) {
        const x = x0 + i / sub * U, whole = i % sub === 0, h = whole ? (every > 1 && (i / sub) % every ? ((i / sub) % 5 === 0 ? 28 : 16) : 40) : (inch && i % (sub / 2) === 0) ? 28 : (inch && sub === 8 && i % 2 === 0) ? 20 : sub === 10 && i % 5 === 0 ? 26 : 16;
        g += L(x, ry, x, ry + h, INK, whole ? 3 : 1.6);
        if (whole && (i / sub) % every === 0) g += T(x, ry + 62, i / sub, every > 1 ? 20 : 24);
      }
      g += T(x0 + len * U + 8, ry + 86, u1, 18, GRAY, 'end', 400);
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      const L1 = Math.round((b - a) * 1000) / 1000, near = Math.round(b - a);
      const frac = inch && !Number.isInteger(L1) ? fracStr(L1, 4) : fmt(L1);
      const big = !inch && L1 >= 100 ? Math.floor(L1 / 100) + ' m ' + fmt(rnum(L1 % 100)) + ' cm' : inch && L1 >= 12 ? Math.floor(L1 / 12) + (Math.floor(L1 / 12) === 1 ? ' foot ' : ' feet ') + fmt(rnum(L1 % 12)) + ' inches' : '';
      out(f, (big ? `<span>Same as: ${hv(st, 'b', big, q)}</span>` : '') + (a ? `<span>Starts at ${fmt(a)}, ends at ${hv(st, 'e', fmt(b), q)}</span>` : '') + `<span>Length: ${hv(st, 'l', frac + ' ' + unitW, q)}</span>` + (!Number.isInteger(L1) ? `<span>To the nearest ${inch ? 'inch' : 'cm'}: ${hq(st, 'n', near + ' ' + unitW)}</span>` : ''));
    }
    drag(f.view, {
      down: t => t.closest && t.closest('[data-o]') ? { a0: a, b0: b } : null,
      move: (p, s) => { const d = Math.round((p[0] - s.p0[0]) / U / snapTo) * snapTo, w = s.data.b0 - s.data.a0; a = clamp(s.data.a0 + d, 0, len - w); b = a + w; st.rev = {}; draw(); },
    });
    btn(f.btns, 'Line up with 0', () => { const w = b - a; a = 0; b = w; st.rev = {}; draw(); });
    btn(f.btns, 'Longer', () => { b = Math.min(len, b + snapTo * (inch ? 2 : 1)); st.rev = {}; draw(); });
    btn(f.btns, 'Shorter', () => { b = Math.max(a + snapTo, b - snapTo * (inch ? 2 : 1)); st.rev = {}; draw(); });
    draw();
    return { st, draw, fields: [['unit', 'Unit', 'sel', [['cm', 'cm'], ['in', 'inches']]], ['length', 'Ruler length'], ['start', 'Object starts at'], ['end', 'Object ends at'], ['object', 'Object', 'sel', ['pencil', 'crayon', 'ribbon', 'stick', 'straw', 'worm', 'book', 'spoon', 'key', 'paintbrush', 'nail', 'feather'].map(k => [k, k])], ['marks', 'Marks', 'sel', [['', 'default'], ['halves', 'halves'], ['quarters', 'quarters'], ['eighths', 'eighths (in)'], ['mm', 'mm (cm)']]]] };
  }

  /* ========== jug: measuring jug, mL / L / cups ========== */
  const JUG_DEF = { mL: [1000, 100, 2], L: [5, 1, 2], cups: [4, 1, 4], 'fl oz': [32, 4, 4], pints: [4, 1, 2], quarts: [4, 1, 4] };
  function jug(f, c, fresh) {
    const st = { rev: {} }, u0 = String(c.unit || 'mL'), unit = JUG_DEF[u0] ? u0 : u0.toLowerCase() === 'ml' ? 'mL' : u0.toLowerCase() === 'l' ? 'L' : u0.toLowerCase().startsWith('cup') ? 'cups' : 'mL';
    const D = JUG_DEF[unit], max = nn(c.max, D[0]), step = nn(c.step, D[1]), minor = ni(c.minor, D[2], 1, 10);
    const list = (Array.isArray(c.amounts) && c.amounts.length ? c.amounts : [c.amount != null ? c.amount : c.level != null ? c.level : max * 0.4]).slice(0, 4);
    const lv = list.map((v, i) => clamp(nn(isQ(v) ? ans(c, i, NaN) : v, max * 0.4), 0, max));
    const q = c.show !== true, small = step / minor, snap = x => clamp(Math.round(x / small) * small, 0, max);
    const n = lv.length, jw = n === 1 ? 300 : Math.min(200, 760 / n - 40), W = Math.max(520, n * (jw + 120)), top = 70, bot = 470, H = 520;
    const yOf = v => bot - (bot - top) * v / max;
    function draw() {
      let g = '';
      lv.forEach((v, i) => {
        const x = (W - n * (jw + 120)) / 2 + 90 + i * (jw + 120);
        g += `<g data-j="${i}"><path d="M${x + jw} ${top + 40}Q${x + jw + 70} ${top + 60} ${x + jw + 60} ${top + 160}Q${x + jw + 50} ${top + 230} ${x + jw} ${top + 240}" stroke="${INK}" stroke-width="12" fill="none"/>`;
        g += `<rect x="${x}" y="${r1(yOf(v))}" width="${jw}" height="${r1(bot - yOf(v))}" fill="#7fc4ef" fill-opacity=".85"/>` + (v > 0 ? L(x, yOf(v), x + jw, yOf(v), '#2f6fbd', 4) : '');
        g += `<path d="M${x - 14} ${top - 20}L${x} ${top}V${bot}Q${x} ${bot + 14} ${x + 14} ${bot + 14}H${x + jw - 14}Q${x + jw} ${bot + 14} ${x + jw} ${bot}V${top - 20}" fill="#ffffff" fill-opacity=".25" stroke="${INK}" stroke-width="4"/>`;
        const nT = Math.round(max / small);
        for (let k = 0; k <= nT; k++) { const val = k * small, y = yOf(val), big = k % minor === 0; if (k === 0) continue; g += L(x, y, x + (big ? 46 : 26), y, INK, big ? 3 : 2); if (big) g += T(x + 54, y, fmt(Math.round(val * 1000) / 1000), n > 2 ? 18 : 22, INK, 'start'); }
        g += T(x + jw / 2, bot + 40, unit, 22, GRAY) + '</g>';
      });
      f.view.innerHTML = svgOpen(W, H + 20) + g + '</svg>';
      let o = lv.map((v, i) => `<span>${n > 1 ? 'Jug ' + (i + 1) + ': ' : 'Amount: '}${hv(st, 'v' + i, fmt(Math.round(v * 1000) / 1000) + ' ' + unit, q)}</span>`).join('');
      if (n > 1) { const mx = lv.indexOf(Math.max(...lv)), mn = lv.indexOf(Math.min(...lv)); o += `<span>Most: ${hq(st, 'most', 'Jug ' + (mx + 1))}</span><span>Least: ${hq(st, 'least', 'Jug ' + (mn + 1))}</span>`; }
      out(f, o);
    }
    drag(f.view, {
      down: t => { const g = t.closest && t.closest('[data-j]'); return g ? { i: +g.getAttribute('data-j') } : null; },
      move: (p, s) => { lv[s.data.i] = snap((bot - p[1]) / (bot - top) * max); st.rev = {}; draw(); },
      up: (p, moved, s) => { if (!moved) { lv[s.data.i] = snap((bot - p[1]) / (bot - top) * max); st.rev = {}; draw(); } },
    });
    btn(f.btns, '+ ' + fmt(small), () => { lv[0] = snap(lv[0] + small); draw(); });
    btn(f.btns, '− ' + fmt(small), () => { lv[0] = snap(lv[0] - small); draw(); });
    btn(f.btns, 'Empty', () => { lv.fill(0); draw(); });
    draw();
    return { st, draw, fields: [['amount', 'Amount'], ['unit', 'Unit', 'sel', Object.keys(JUG_DEF).map(k => [k, k])], ['max', 'Up to'], ['step', 'Number every'], ['minor', 'Parts between numbers'], ['amounts', 'Several jugs', 'list']] };
  }

  /* ========== numcards: number cards to put in order ========== */
  function numcards(f, c, fresh) {
    const st = { rev: {} };
    let cards = Array.isArray(c.cards) && c.cards.length ? c.cards.slice(0, 20) : null;
    if (!cards) { const a = ni(c.from, 1, -1000, 100000), b = ni(c.to, a + 4, -1000, 100000), d = Math.max(1, ni(c.step, 1, 1, 1000)); cards = []; for (let v = a; a <= b ? v <= b : v >= b; v += a <= b ? d : -d) { cards.push(v); if (cards.length >= 20) break; } }
    const hide = arr(c.hide).map(String);
    const shuf = a => { const x = a.slice(); for (let i = x.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [x[i], x[j]] = [x[j], x[i]]; } if (x.length > 1 && x.every((v, i) => v === a[i])) x.push(x.shift()); return x; };
    let row = c.shuffle === false ? cards.slice() : shuf(cards), checked = false, dragI = null, dx = 0;
    const order = c.order === 'down' || c.order === 'greatest' ? -1 : 1;
    const per = Math.min(row.length, 10), cw = clamp(Math.floor(860 / per) - 12, 60, 130), ch = Math.round(cw * 1.3), W = 900;
    const pos = i => [(W - per * (cw + 12)) / 2 + (i % per) * (cw + 12) + 6, 20 + Math.floor(i / per) * (ch + 24)];
    function draw() {
      const rows = Math.ceil(row.length / per), H = 40 + rows * (ch + 24);
      const sorted = row.slice().sort((x, y) => (num(x) - num(y)) * order);
      let g = '';
      row.forEach((v, i) => {
        let [x, y] = pos(i); if (i === dragI) x += dx;
        const hid = hide.includes(String(v)) && !shown(st, 'c' + i);
        const ok = checked ? (num(v) === num(sorted[i]) ? GREEN : RED) : INK;
        g += `<g class="t4-drag" data-i="${i}"${hid ? ` data-q="c${i}"` : ''}><rect x="${r1(x)}" y="${y}" width="${cw}" height="${ch}" rx="12" fill="${hid ? '#2f6fbd' : '#fff'}" stroke="${ok}" stroke-width="${checked ? 6 : 3}"/>${hid ? T(x + cw / 2, y + ch / 2, '?', cw * 0.5, '#fff') : T(x + cw / 2, y + ch / 2, disp(v), fitSize(disp(v), cw, cw * 0.48))}</g>`;
      });
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      out(f, checked ? (row.every((v, i) => num(v) === num(sorted[i])) ? '<span style="color:#1E7B34">In order!</span>' : '<span style="color:#d62839">Not yet: look at the red cards.</span>') : '');
    }
    drag(f.view, {
      down: t => { const g = t.closest && t.closest('[data-i]'); if (!g) return null; dragI = +g.getAttribute('data-i'); dx = 0; return { i: dragI }; },
      move: (p, s) => { dx = p[0] - s.p0[0]; draw(); },
      up: (p, moved, s) => {
        const i = s.data.i; dragI = null;
        if (moved) { let best = i, bd = 1e9; row.forEach((v, j) => { const [x, y] = pos(j), d = Math.hypot(x + cw / 2 - p[0], y + ch / 2 - p[1]); if (d < bd) { bd = d; best = j; } }); const v = row.splice(i, 1)[0]; row.splice(best, 0, v); checked = false; }
        draw();
      },
    });
    btn(f.btns, 'Shuffle', () => { row = shuf(row); checked = false; draw(); });
    btn(f.btns, 'Smallest first', () => { row.sort((x, y) => num(x) - num(y)); draw(); });
    btn(f.btns, 'Greatest first', () => { row.sort((x, y) => num(y) - num(x)); draw(); });
    btn(f.btns, 'Check', () => { checked = !checked; draw(); });
    draw();
    return { st, draw, fields: [['from', 'From'], ['to', 'To'], ['step', 'Step'], ['cards', 'Or these cards', 'list'], ['hide', 'Face down', 'list'], ['order', 'Order', 'sel', [['up', 'smallest first'], ['down', 'greatest first']]]] };
  }

  /* ========== dice: dice and spinner ========== */
  function dice(f, c, fresh) {
    const st = { rev: {} }, spinner = c.type === 'spinner' || Array.isArray(c.sections);
    const faces = ni(c.faces, 6, 2, 20), zero = faces === 10 && c.zero !== false;
    const nd = ni(c.dice != null ? c.dice : c.count, spinner ? 1 : 2, 1, 4);
    const secs = arr(c.sections).length ? arr(c.sections).slice(0, 12) : [1, 2, 3, 4];
    let vals = arr(c.values).length ? arr(c.values).map(v => ni(v, 1)) : Array.from({ length: nd }, () => zero ? rnd(0, 9) : rnd(1, faces));
    let sp = ni(c.value, 0, 0, secs.length - 1), spinAng = (sp + 0.5) * 360 / secs.length, iv = null;
    function face(x, y, s, v) {
      let g = `<rect x="${x}" y="${y}" width="${s}" height="${s}" rx="${s * 0.16}" fill="#fff" stroke="${INK}" stroke-width="4"/>`;
      if (faces === 6 && v >= 1 && v <= 6) g += DICE[v].map(p => `<circle cx="${r1(x + s * (0.2 + p[0] * 0.3))}" cy="${r1(y + s * (0.2 + p[1] * 0.3))}" r="${r1(s * 0.085)}" fill="${INK}"/>`).join('');
      else g += T(x + s / 2, y + s / 2, v, s * 0.5);
      return g;
    }
    function draw() {
      let g = '', W;
      if (spinner) {
        W = 520; const cx = 260, cy = 250, rr = 210, n = secs.length;
        for (let i = 0; i < n; i++) {
          const a0 = (i / n) * 2 * Math.PI, a1 = ((i + 1) / n) * 2 * Math.PI, s = secs[i], colr = col(s, FILLS[i % FILLS.length]);
          g += `<path d="M${cx} ${cy}L${r1(cx + rr * Math.sin(a0))} ${r1(cy - rr * Math.cos(a0))}A${rr} ${rr} 0 ${a1 - a0 > Math.PI ? 1 : 0} 1 ${r1(cx + rr * Math.sin(a1))} ${r1(cy - rr * Math.cos(a1))}Z" fill="${colr}" stroke="${INK}" stroke-width="3"/>`;
          if (!COLORS[String(s).toLowerCase()]) g += T(cx + rr * 0.65 * Math.sin((a0 + a1) / 2), cy - rr * 0.65 * Math.cos((a0 + a1) / 2), s, 34);
        }
        const a = spinAng * Math.PI / 180;
        g += `<path d="M${r1(cx + 170 * Math.sin(a))} ${r1(cy - 170 * Math.cos(a))}L${r1(cx + 16 * Math.cos(a))} ${r1(cy + 16 * Math.sin(a))}L${r1(cx - 16 * Math.cos(a))} ${r1(cy - 16 * Math.sin(a))}Z" fill="${INK}"/>` + C(cx, cy, 14, GOLD);
        f.view.innerHTML = svgOpen(W, 500) + g + '</svg>';
        out(f, `<span>Landed on: ${hv(st, 's', secs[sp], c.hide === true)}</span>`);
        return;
      }
      const s = 170; W = Math.max(420, nd * (s + 40) + 40);
      vals.forEach((v, i) => { g += face(20 + (W - 40 - nd * (s + 40)) / 2 + i * (s + 40) + 20, 20, s, v); });
      f.view.innerHTML = svgOpen(W, s + 40) + g + '</svg>';
      out(f, nd > 1 ? `<span>${vals.join(' + ')} = ${hv(st, 't', sum(vals), c.total !== true)}</span>` : `<span>Number: ${hv(st, 't', vals[0], c.hide === true)}</span>`);
    }
    btn(f.btns, spinner ? 'Spin' : 'Roll', () => {
      clearInterval(iv); st.rev = {}; let k = 0;
      if (spinner) { const target = rnd(0, secs.length - 1), endA = spinAng + 720 + ((target + 0.5) * 360 / secs.length - spinAng % 360 + 360) % 360, a0 = spinAng; iv = setInterval(() => { k++; const t = Math.min(1, k / 30); spinAng = a0 + (endA - a0) * (1 - Math.pow(1 - t, 3)); if (t >= 1) { clearInterval(iv); sp = target; } draw(); }, 40); return; }
      iv = setInterval(() => { k++; vals = vals.map(() => zero ? rnd(0, 9) : rnd(1, faces)); draw(); if (k >= 8) clearInterval(iv); }, 70);
    });
    if (!spinner) { btn(f.btns, '+ die', () => { if (vals.length < 4) { vals.push(zero ? rnd(0, 9) : rnd(1, faces)); draw(); } }); btn(f.btns, '− die', () => { if (vals.length > 1) { vals.pop(); draw(); } }); }
    draw();
    return { st, draw, fields: [['type', 'Type', 'sel', [['dice', 'dice'], ['spinner', 'spinner']]], ['dice', 'How many dice'], ['faces', 'Faces (6, 10 for 0 to 9)'], ['sections', 'Spinner parts', 'list']] };
  }

  /* ========== compare: <, >, = mat ========== */
  const QTY = { mm: ['L', 0.001], cm: ['L', 0.01], m: ['L', 1], km: ['L', 1000], in: ['I', 1], inch: ['I', 1], inches: ['I', 1], ft: ['I', 12], foot: ['I', 12], feet: ['I', 12], yd: ['I', 36], yard: ['I', 36], yards: ['I', 36], mi: ['I', 63360], mile: ['I', 63360], miles: ['I', 63360], g: ['M', 1], kg: ['M', 1000], oz: ['W', 1], lb: ['W', 16], ml: ['V', 1], l: ['V', 1000], dh: ['Q', 1], qr: ['Q', 100], min: ['T', 60], minutes: ['T', 60], h: ['T', 3600], hour: ['T', 3600], hours: ['T', 3600], s: ['T', 1], seconds: ['T', 1], days: ['T', 86400], day: ['T', 86400], weeks: ['T', 604800], week: ['T', 604800] };
  function qty(v) {
    if (typeof v !== 'string') return null;
    let s = v.trim().replace(/,/g, ''), m = s.match(/^QR\s*(\d*\.?\d+)$/i); if (m) return [+m[1] * 100, 'Q'];
    m = s.match(/^(-?\d*\.?\d+(?:\s+\d+\/\d+)?|\d+\/\d+)\s*([a-zA-Z]+)\.?$/); if (!m) return null;
    const u = QTY[m[2].toLowerCase()] || QTY[m[2]]; if (!u) return null;
    return [num(m[1]) * u[1], u[0]];
  }
  function compare(f, c, fresh) {
    const st = { rev: {} }, W = 900, H = 330;
    const a = c.a != null ? c.a : c.left != null ? c.left : 7, b = c.b != null ? c.b : c.right != null ? c.right : 5;
    const av = isQ(a) ? num(ans(c, 0, NaN)) : num(a), bv = isQ(b) ? num(ans(c, 1, NaN)) : num(b);
    // amounts with units (1 m and 1 cm, 2 kg and 900 g, QR 1 and 75 dh) compare in the same unit
    const qa = qty(a), qb = qty(b), same = qa && qb && qa[1] === qb[1];
    const ca = same ? qa[0] : av, cb = same ? qb[0] : bv;
    const signAns = ['<', '>', '='].includes(String(c.answer).trim()) ? String(c.answer).trim() : null;
    const right = signAns || (fin(ca) && fin(cb) ? (ca > cb ? '>' : ca < cb ? '<' : '=') : (c.sign && !isQ(c.sign) ? c.sign : '?'));
    const sign = c.sign && !isQ(c.sign) ? c.sign : null;
    const asPics = (c.item || c.pictures) && Number.isInteger(av) && Number.isInteger(bv) && av <= 20 && bv <= 20;
    let mine = sign || '', checked = false;
    const WORD = { '>': 'is greater than', '<': 'is less than', '=': 'is equal to' };
    function side(x, v, raw, key) {
      if (asPics) { let g = ''; const per = 5, s = v > 10 ? 44 : 60; for (let i = 0; i < v; i++) g += pic(c.item || 'counter', x - per * (s + 6) / 2 + (i % per) * (s + 6) + s / 2, 70 + Math.floor(i / per) * (s + 6), s, c.color); return g + (c.numbers === false ? '' : qbox(st, key, x, 290, fmt(v), isQ(raw), 36)); }
      return isQ(raw) ? qbox(st, key, x, 160, fin(v) ? fmt(v) : '?', true, 64) : T(x, 160, disp(raw), fitSize(disp(raw), 300, 90));
    }
    function draw() {
      let g = `<rect x="10" y="10" width="${W - 20}" height="${H - 20}" rx="20" fill="#f7f9fc" stroke="${GRAY}" stroke-width="2"/>` + L(W / 2 - 80, 30, W / 2 - 80, H - 30, '#d0d6de', 2) + L(W / 2 + 80, 30, W / 2 + 80, H - 30, '#d0d6de', 2);
      g += side(220, av, a, 'a') + side(680, bv, b, 'b');
      const okc = checked ? (mine === right ? GREEN : RED) : BLUE;
      g += `<g class="tk-sq" data-sign="1"><rect x="${W / 2 - 62}" y="100" width="124" height="124" rx="16" fill="#fff" stroke="${okc}" stroke-width="5" ${mine ? '' : 'stroke-dasharray="10 6"'}/>${T(W / 2, 160, mine || 'tap', mine ? 84 : 24, mine ? okc : GRAY)}</g>`;
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      const sa = isQ(a) ? (fin(av) ? fmt(av) : '?') : String(a), sb = isQ(b) ? (fin(bv) ? fmt(bv) : '?') : String(b);
      out(f, `<span>Sign: ${hq(st, 's', right)}</span><span>Say it: ${hq(st, 'w', sa + ' ' + (WORD[right] || '') + ' ' + sb)}</span>` + (checked ? `<span style="color:${mine === right ? GREEN : RED}">${mine === right ? 'Correct!' : 'Try again.'}</span>` : ''));
    }
    f.view.addEventListener('click', e => { if (e.target.closest && e.target.closest('[data-sign]')) { const o = ['', '<', '>', '=']; mine = o[(o.indexOf(mine) + 1) % 4]; checked = false; draw(); } });
    ['<', '>', '='].forEach(s => btn(f.btns, s, () => { mine = s; checked = false; draw(); }));
    btn(f.btns, 'Check', () => { checked = true; draw(); });
    draw();
    return { st, draw, fields: [['a', 'Left'], ['b', 'Right'], ['item', 'Pictures', 'sel', [['', 'numbers'], ['counter', 'counters'], ['apple', 'apples'], ['star', 'stars'], ['cube', 'cubes'], ['ball', 'balls']]]] };
  }

  /* ========== lineplot: line plot (dot plot) ========== */
  function lineplot(f, c, fresh) {
    const st = { rev: {} }, W = 900;
    const data = arr(c.data).length ? arr(c.data).map(num).filter(fin) : [2, 3, 3, 4, 4, 4, 5, 6];
    const den = ni(c.den, 0, 0, 16);
    const step = den ? 1 / den : nn(c.step, 1);
    let a = c.from != null ? nn(c.from, 0) : Math.floor(Math.min(...data, 0) / step) * step, b = c.to != null ? nn(c.to, 10) : Math.ceil(Math.max(...data, a + 4 * step) / step) * step;
    if (c.from == null && data.length) a = Math.floor(Math.min(...data) / step) * step;
    if (b <= a) b = a + 5 * step;
    const nT = Math.min(60, Math.round((b - a) / step)), x0 = 60, x1 = W - 60, dx = (x1 - x0) / nT;
    const key = v => Math.round((v - a) / step);
    let marks = {};
    const fill = () => { marks = {}; data.forEach(v => { const k = key(v); if (k >= 0 && k <= nT) marks[k] = (marks[k] || 0) + 1; }); };
    const label = k => { const v = a + k * step; return den ? fracStr(v, den, c.simplify !== false) : fmt(Math.round(v * 1000) / 1000); };
    function draw() {
      const top = Math.max(5, ...Object.values(marks).map(x => x + 1)), xs = Math.min(40, dx * 0.9), H = 120 + top * xs + 40, base = H - 100;
      let g = (c.title ? T(W / 2, 22, c.title, 24) : '') + L(x0 - 20, base, x1 + 20, base, INK, 4);
      for (let k = 0; k <= nT; k++) {
        const x = x0 + k * dx;
        g += `<rect class="tk-sq" data-k="${k}" x="${r1(x - dx / 2)}" y="40" width="${r1(dx)}" height="${r1(base - 40)}" fill="transparent"/>` + L(x, base - 10, x, base + 10, INK, 3);
        if (nT <= 24 || k % Math.ceil(nT / 24) === 0) g += T(x, base + 32, label(k), den ? 18 : 22, INK);
        for (let j = 0; j < (marks[k] || 0); j++) g += T(x, base - 22 - j * xs, '×', xs * 1.1, BLUE, 'middle', 700);
      }
      if (c.unit) g += T(W / 2, base + 70, c.unit, 20, GRAY, 'middle', 400);
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      const cnt = sum(Object.values(marks)), mx = Math.max(0, ...Object.values(marks)), modes = Object.keys(marks).filter(k => marks[k] === mx && mx > 0).map(k => label(+k));
      const vals = Object.keys(marks).filter(k => marks[k] > 0).map(Number);
      out(f, (c.build ? `<span class="t4-data">Data: ${data.map(v => den ? fracStr(v, den) : fmt(v)).join(', ')}</span>` : '') + `<span>How many ×: ${hq(st, 'n', cnt)}</span><span>Most often: ${hq(st, 'm', modes.join(' and ') || 'none')}</span>` + (vals.length ? `<span>Greatest − least: ${hq(st, 'r', den ? fracStr((Math.max(...vals) - Math.min(...vals)) * step, den) : fmt(Math.round((Math.max(...vals) - Math.min(...vals)) * step * 1000) / 1000))}</span>` : ''));
    }
    let rem = false;
    f.view.addEventListener('click', e => { const t = e.target.closest && e.target.closest('[data-k]'); if (!t) return; const k = +t.getAttribute('data-k'); marks[k] = Math.max(0, (marks[k] || 0) + (rem ? -1 : 1)); st.rev = {}; draw(); });
    const rb = btn(f.btns, 'Tap adds ×', () => { rem = !rem; rb.textContent = rem ? 'Tap takes × away' : 'Tap adds ×'; });
    btn(f.btns, 'Plot the data', () => { fill(); draw(); });
    btn(f.btns, 'Clear', () => { marks = {}; draw(); });
    if (!c.build) fill();
    draw();
    return { st, draw, fields: [['data', 'Data', 'list'], ['from', 'From'], ['to', 'To'], ['step', 'Step'], ['den', 'Fractions: parts in 1'], ['title', 'Title', 'text'], ['build', 'Start empty', 'chk']] };
  }

  /* ========== convert: conversion table / ladder ========== */
  const RATES = { 'ft>in': 12, 'yd>ft': 3, 'yd>in': 36, 'mi>ft': 5280, 'mi>yd': 1760, 'm>cm': 100, 'km>m': 1000, 'cm>mm': 10, 'm>mm': 1000, 'kg>g': 1000, 'lb>oz': 16, 'L>mL': 1000, 'l>ml': 1000, 'gal>qt': 4, 'qt>pt': 2, 'pt>c': 2, 'pt>cups': 2, 'qt>cups': 4, 'gal>cups': 16, 'gal>pt': 8, 'h>min': 60, 'hours>minutes': 60, 'min>s': 60, 'minutes>seconds': 60, 'day>h': 24, 'days>hours': 24, 'week>days': 7, 'weeks>days': 7, 'year>months': 12, 'years>months': 12, 'QR>dh': 100, 'T>lb': 2000 };
  const UNIT_NAME = { ft: 'feet', in: 'inches', yd: 'yards', mi: 'miles', m: 'meters', cm: 'centimeters', mm: 'millimeters', km: 'kilometers', kg: 'kilograms', g: 'grams', lb: 'pounds', oz: 'ounces', L: 'liters', mL: 'milliliters', gal: 'gallons', qt: 'quarts', pt: 'pints', c: 'cups', h: 'hours', min: 'minutes', s: 'seconds', QR: 'riyals', dh: 'dirhams' };
  function convert(f, c, fresh) {
    const st = { rev: {} }, W = 900;
    const ladder = Array.isArray(c.ladder) ? c.ladder : c.ladder === true ? ['km', 'm', 'cm', 'mm'] : null;
    if (ladder) {
      const steps = ladder.slice(0, -1).map((u, i) => nn(RATES[u + '>' + ladder[i + 1]], 10)), H = 90 + ladder.length * 90;
      function drawL() {
        let g = '';
        ladder.forEach((u, i) => {
          const x = 200 + i * Math.min(110, 360 / Math.max(1, ladder.length - 1)), y = 30 + i * 90;
          g += `<rect x="${x}" y="${y}" width="190" height="58" rx="12" fill="${FILLS[i % FILLS.length]}" stroke="${INK}" stroke-width="3"/>` + T(x + 95, y + 29, UNIT_NAME[u] || u, 22);
          if (i < steps.length) {
            const nx = 200 + (i + 1) * Math.min(110, 360 / Math.max(1, ladder.length - 1));
            g += `<path d="M${x + 200} ${y + 30}H${nx + 230}V${y + 100}" fill="none" stroke="${GREEN}" stroke-width="3" marker-end="url(#t4ar)"/>` + qbox(st, 'd' + i, nx + 300, y + 66, '× ' + fmt(steps[i]), true, 22);
            g += `<path d="M${nx - 10} ${y + 119}H${x - 30}V${y + 66}" fill="none" stroke="${RED}" stroke-width="3" marker-end="url(#t4ar2)"/>` + qbox(st, 'u' + i, x - 100, y + 96, '÷ ' + fmt(steps[i]), true, 22);
          }
        });
        f.view.innerHTML = svgOpen(W, H) + `<defs><marker id="t4ar" markerWidth="10" markerHeight="10" refX="6" refY="5" orient="auto"><path d="M0 0L10 5L0 10Z" fill="${GREEN}"/></marker><marker id="t4ar2" markerWidth="10" markerHeight="10" refX="6" refY="5" orient="auto"><path d="M0 0L10 5L0 10Z" fill="${RED}"/></marker></defs>` + g + '</svg>';
        out(f, '<span>Going down to a smaller unit: multiply. Going up to a bigger unit: divide.</span>');
      }
      drawL();
      return { st, draw: drawL, fields: [['ladder', 'Units, biggest first', 'list']] };
    }
    const from = c.from || 'ft', to = c.to || 'in';
    const rate = nn(c.rate, RATES[from + '>' + to] || (RATES[to + '>' + from] ? 1 / RATES[to + '>' + from] : 12));
    if (c.value != null && !Array.isArray(c.rows) && !arr(c.values).length) c.rows = [[c.value, '?']];
    let rows = Array.isArray(c.rows) && c.rows.length ? c.rows.map(r => Array.isArray(r) ? r.slice(0, 2) : [r, '?']) : (arr(c.values).length ? arr(c.values) : [1, 2, 3, 4, '?']).map((v, i, A) => isQ(v) ? ['?', null] : [v, '?']);
    rows = rows.map((r, i) => {
      let [x, y] = r;
      if (r[1] === null) { x = '?'; y = fin(num(rows[i - 1] && rows[i - 1][0])) ? (num(rows[i - 1][0]) + 1) * rate : 5 * rate; }
      return [x, y];
    });
    const val = (r, j) => { const x = num(r[0]), y = num(r[1]); if (j === 0) return isQ(r[0]) ? (fin(y) ? y / rate : NaN) : x; return isQ(r[1]) || r[1] == null ? (fin(x) ? x * rate : NaN) : y; };
    function draw() {
      const rh = 58, H = 110 + rows.length * rh, cw = 260, x0 = W / 2 - cw;
      let g = R(x0, 20, cw, 64, '#e6f0fb') + R(x0 + cw, 20, cw, 64, '#e6f4ea') + T(x0 + cw / 2, 52, UNIT_NAME[from] || from, 26) + T(x0 + cw * 1.5, 52, UNIT_NAME[to] || to, 26);
      rows.forEach((r, i) => {
        const y = 84 + i * rh;
        g += R(x0, y, cw, rh, '#fff') + R(x0 + cw, y, cw, rh, '#fff');
        [0, 1].forEach(j => { let v = val(r, j); const q = isQ(r[j]) || r[j] == null; if (q && rows.length === 1 && c.answer != null) v = num(c.answer); g += qbox(st, 'r' + i + j, x0 + cw / 2 + j * cw, y + rh / 2, fin(v) ? fmt(Math.round(v * 1000) / 1000) : '?', q, 26); });
      });
      f.view.innerHTML = svgOpen(W, H + 10) + g + '</svg>';
      out(f, `<span>1 ${esc(UNIT_NAME[from] ? from : from)} = ${hq(st, 'rate', fmt(rate) + ' ' + to)}</span><span>Rule: ${hq(st, 'rule', '× ' + fmt(rate))}</span>`);
    }
    btn(f.btns, 'Add a row', () => { const last = rows[rows.length - 1], x = num(last && last[0]); rows.push([fin(x) ? x + 1 : rows.length + 1, '?']); draw(); });
    btn(f.btns, 'Take a row off', () => { if (rows.length > 1) { rows.pop(); draw(); } });
    draw();
    return { st, draw, fields: [['from', 'From unit', 'text'], ['to', 'To unit', 'text'], ['rate', '1 from-unit is'], ['values', 'Values', 'list']] };
  }

  /* ========== angle: angle maker (and decomposed angles) ========== */
  const angleType = d => d < 90 ? 'acute' : d === 90 ? 'right angle' : d < 180 ? 'obtuse' : d === 180 ? 'straight' : d < 360 ? 'reflex' : 'full turn';
  function arcPath(cx, cy, r, a0, a1) { const p = a => [cx + r * Math.cos(-a * Math.PI / 180), cy + r * Math.sin(-a * Math.PI / 180)], s = p(a0), e = p(a1); return `M${r1(s[0])} ${r1(s[1])}A${r} ${r} 0 ${a1 - a0 > 180 ? 1 : 0} 0 ${r1(e[0])} ${r1(e[1])}`; }
  function angle(f, c, fresh) {
    const st = { rev: {} }, W = 900, H = 520, cx = 450, cy = 400, RL = 330;
    const parts0 = arr(c.parts);
    let deg = nn(isQ(c.deg) ? ans(c, 0, NaN) : c.deg, NaN);
    let parts = null;
    if (parts0.length) {
      const known = parts0.filter(p => !isQ(p)).map(p => nn(p, 0)), nq = parts0.filter(isQ).length;
      if (!fin(deg)) deg = sum(known) + (nq ? 30 * nq : 0);
      const fillQ = nq ? (deg - sum(known)) / nq : 0;
      parts = parts0.map(p => isQ(p) ? { v: fillQ, q: true } : { v: nn(p, 0), q: false });
    }
    if (!fin(deg)) deg = 60;
    deg = clamp(deg, 0, 360);
    const q = isQ(c.deg) || c.show !== true, snapD = ni(c.snap, 5, 1, 45);
    function draw() {
      const cyy = deg > 180 ? 270 : cy, Hh = deg > 180 ? 560 : H;
      const pt = (a, r) => [cx + r * Math.cos(-a * Math.PI / 180), cyy + r * Math.sin(-a * Math.PI / 180)];
      let g = '';
      if (parts) {
        let acc = 0;
        parts.forEach((p, i) => {
          g += `<path d="${arcPath(cx, cyy, 90 + i * 0, acc, acc + p.v)}L${cx} ${cyy}Z" fill="${FILLS[i % FILLS.length]}" stroke="${INK}" stroke-width="2"/>`;
          const m = pt(acc + p.v / 2, 150); g += qbox(st, 'p' + i, m[0], m[1], fmt(Math.round(p.v)) + '°', p.q, 24);
          acc += p.v; if (i < parts.length - 1) { const e = pt(acc, RL); g += L(cx, cyy, e[0], e[1], BLUE, 5); }
        });
      } else if (deg === 90) g += `<path d="M${cx + 40} ${cyy}V${cyy - 40}H${cx}" fill="none" stroke="${INK}" stroke-width="3"/>`;
      else g += `<path d="${arcPath(cx, cyy, 70, 0, deg)}" fill="none" stroke="${ORANGE}" stroke-width="4"/>`;
      const e = pt(deg, RL);
      g += L(cx, cyy, cx + RL, cyy, INK, 6) + L(cx, cyy, e[0], e[1], INK, 6) + `<circle class="t4-drag" data-arm="1" cx="${r1(e[0])}" cy="${r1(e[1])}" r="20" fill="${GOLD}" stroke="${INK}" stroke-width="3"/>` + C(cx, cyy, 8, INK);
      if (!parts && deg !== 90) { const m = pt(deg / 2, 120); g += qbox(st, 'd', m[0], m[1], fmt(Math.round(deg)) + '°', q, 26); }
      f.view.innerHTML = svgOpen(W, Hh) + g + '</svg>';
      out(f, (parts ? `<span>Whole angle: ${hv(st, 'tot', fmt(Math.round(deg)) + '°', isQ(c.deg))}</span>` + `<span>${parts.map((p, i) => p.q ? hq(st, 'e' + i, fmt(Math.round(p.v)) + '°') : fmt(p.v) + '°').join(' + ')} = ${fmt(Math.round(deg))}°</span>` : `<span>Angle: ${hv(st, 'd2', fmt(Math.round(deg)) + '°', q)}</span>`) + `<span>Type: ${hq(st, 'ty', angleType(Math.round(deg)))}</span>`);
    }
    drag(f.view, {
      down: t => t.closest && t.closest('[data-arm]') && !parts ? {} : null,
      move: p => { const cyy = deg > 180 ? 270 : cy; let a = Math.atan2(cyy - p[1], p[0] - cx) * 180 / Math.PI; if (a < 0) a += 360; if (deg <= 180 && a > 270) a = 0; deg = clamp(Math.round(a / snapD) * snapD, 0, 360); st.rev = {}; draw(); },
    });
    if (!parts) { btn(f.btns, '− ' + snapD + '°', () => { deg = Math.max(0, deg - snapD); st.rev = {}; draw(); }); btn(f.btns, '+ ' + snapD + '°', () => { deg = Math.min(360, deg + snapD); st.rev = {}; draw(); }); }
    draw();
    return { st, draw, fields: [['deg', 'Degrees'], ['parts', 'Parts (30, ?)', 'list'], ['snap', 'Step (degrees)']] };
  }

  /* ========== protractor ========== */
  function protractor(f, c, fresh) {
    const st = { rev: {} }, W = 900, H = 500, cx = 450, cy = 430, RR = 360;
    let deg = clamp(nn(isQ(c.deg) ? ans(c, 0, NaN) : c.deg, 50), 0, 180);
    const left = c.base === 'left', q = isQ(c.deg) || c.show !== true;
    const pt = (a, r) => [cx + r * Math.cos(-a * Math.PI / 180), cy + r * Math.sin(-a * Math.PI / 180)];
    function draw() {
      let g = `<path d="M${cx - RR} ${cy}A${RR} ${RR} 0 0 1 ${cx + RR} ${cy}Z" fill="#d6ecff" fill-opacity=".7" stroke="${INK}" stroke-width="3"/>` + `<path d="M${cx - 120} ${cy}A120 120 0 0 1 ${cx + 120} ${cy}" fill="none" stroke="${INK}" stroke-width="2"/>`;
      for (let a = 0; a <= 180; a++) {
        const big = a % 10 === 0, mid = a % 5 === 0, p0 = pt(a, RR), p1 = pt(a, RR - (big ? 28 : mid ? 18 : 10));
        g += L(p0[0], p0[1], p1[0], p1[1], INK, big ? 2.5 : 1);
        if (big) { const o = pt(a, RR - 46), i2 = pt(a, RR - 80); g += T(o[0], o[1], a, 17, INK) + T(i2[0], i2[1], 180 - a, 15, RED, 'middle', 400); }
      }
      const base = left ? 180 : 0, arm = left ? 180 - deg : deg, e = pt(arm, RR + 30), b = pt(base, RR + 30);
      g += `<path d="${left ? arcPath(cx, cy, 70, arm, 180) : arcPath(cx, cy, 70, 0, arm)}" fill="none" stroke="${ORANGE}" stroke-width="4"/>`;
      g += L(cx, cy, b[0], b[1], BLUE, 5) + L(cx, cy, e[0], e[1], BLUE, 5) + `<circle class="t4-drag" data-arm="1" cx="${r1(e[0])}" cy="${r1(e[1])}" r="18" fill="${GOLD}" stroke="${INK}" stroke-width="3"/>` + C(cx, cy, 7, INK);
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      out(f, `<span>Start at 0 on the ${left ? 'left' : 'right'}. Read the ${left ? 'inner (red)' : 'outer (black)'} numbers.</span><span>Angle: ${hv(st, 'd', Math.round(deg) + '°', q)}</span><span>Type: ${hq(st, 't', angleType(Math.round(deg)))}</span>`);
    }
    drag(f.view, {
      down: t => t.closest && t.closest('[data-arm]') ? {} : null,
      move: p => { let a = Math.atan2(cy - p[1], p[0] - cx) * 180 / Math.PI; a = clamp(a, 0, 180); deg = Math.round(left ? 180 - a : a); st.rev = {}; draw(); },
    });
    btn(f.btns, '− 1°', () => { deg = Math.max(0, deg - 1); st.rev = {}; draw(); });
    btn(f.btns, '+ 1°', () => { deg = Math.min(180, deg + 1); st.rev = {}; draw(); });
    draw();
    return { st, draw, fields: [['deg', 'Degrees'], ['base', 'Start at 0 on the', 'sel', [['right', 'right'], ['left', 'left']]]] };
  }

  /* ========== rules: "× 4", "+ 3", "× 2 + 1" applied in order (ruletable, functionmachine) ========== */
  function parseRule(r) {
    const s = (Array.isArray(r) ? r.join(' ') : String(r == null ? '× 2' : r)).replace(/[−–]/g, '-').replace(/\*/g, '×').replace(/(^|\s)x(?=\s*\d)/gi, '$1×').replace(/\//g, '÷');
    const ops = []; const re = /([+\-×÷])\s*(\d*\.?\d+)/g; let m;
    while ((m = re.exec(s))) ops.push([m[1], parseFloat(m[2])]);
    return ops.length ? ops : [['×', 2]];
  }
  const ruleStr = ops => ops.map(o => o[0].replace('-', '−') + ' ' + fmt(o[1])).join(', then ');
  const applyR = (ops, x) => ops.reduce((v, [o, n]) => o === '+' ? v + n : o === '-' ? v - n : o === '×' ? v * n : v / n, x);
  const invR = (ops, y) => ops.slice().reverse().reduce((v, [o, n]) => o === '+' ? v - n : o === '-' ? v + n : o === '×' ? v / n : v * n, y);
  const rnum = v => Math.round(v * 1000) / 1000;
  function ruletable(f, c, fresh) {
    const st = { rev: {} }, W = 900, ops = parseRule(c.rule);
    const ins = arr(c.inputs).length ? arr(c.inputs) : [1, 2, 3, 4, 5], outs = arr(c.outputs);
    const hide = c.hide || 'outputs';
    let rows = ins.map((x, i) => {
      const o = outs[i];
      let xv = isQ(x) ? (fin(num(o)) ? invR(ops, num(o)) : NaN) : num(x), yv = o != null && !isQ(o) ? num(o) : applyR(ops, xv);
      const qx = isQ(x) || hide === 'inputs', qy = isQ(o) || (o == null && (hide === 'outputs' || hide === 'both')) || hide === 'both';
      return { x: rnum(xv), y: rnum(yv), qx, qy };
    });
    const vertical = c.layout !== 'rows';
    function draw() {
      let g = '', H;
      if (vertical) {
        const rh = 56, cw = 220, x0 = W / 2 - cw; H = 100 + rows.length * rh;
        g = R(x0, 16, cw, 60, '#e6f0fb') + R(x0 + cw, 16, cw, 60, '#e6f4ea') + T(x0 + cw / 2, 46, c.inLabel || 'Input', 26) + T(x0 + cw * 1.5, 46, c.outLabel || 'Output', 26);
        rows.forEach((r, i) => { const y = 76 + i * rh; g += R(x0, y, cw, rh, '#fff') + R(x0 + cw, y, cw, rh, '#fff') + qbox(st, 'x' + i, x0 + cw / 2, y + rh / 2, r.x, r.qx, 26) + qbox(st, 'y' + i, x0 + cw * 1.5, y + rh / 2, r.y, r.qy, 26); });
      } else {
        const cw = Math.min(130, 700 / rows.length), x0 = 160; H = 170;
        g = R(20, 20, 140, 64, '#e6f0fb') + R(20, 84, 140, 64, '#e6f4ea') + T(90, 52, c.inLabel || 'Input', 22) + T(90, 116, c.outLabel || 'Output', 22);
        rows.forEach((r, i) => { const x = x0 + i * cw; g += R(x, 20, cw, 64, '#fff') + R(x, 84, cw, 64, '#fff') + qbox(st, 'x' + i, x + cw / 2, 52, r.x, r.qx, 24) + qbox(st, 'y' + i, x + cw / 2, 116, r.y, r.qy, 24); });
      }
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      out(f, `<span>Rule: ${hv(st, 'rule', ruleStr(ops), hide === 'rule' || c.showRule === false)}</span>`);
    }
    btn(f.btns, 'Add a row', () => { const last = rows[rows.length - 1], x = last ? last.x + (rows.length > 1 ? last.x - rows[rows.length - 2].x : 1) : 1; rows.push({ x: rnum(x), y: rnum(applyR(ops, x)), qx: false, qy: true }); draw(); });
    btn(f.btns, 'Take a row off', () => { if (rows.length > 1) { rows.pop(); draw(); } });
    draw();
    return { st, draw, fields: [['rule', 'Rule (× 4, + 3, × 2 + 1)', 'text'], ['inputs', 'Inputs', 'list'], ['outputs', 'Outputs', 'list'], ['hide', 'Hide', 'sel', [['outputs', 'outputs'], ['inputs', 'inputs'], ['rule', 'the rule'], ['none', 'nothing']]], ['layout', 'Layout', 'sel', [['columns', 'columns'], ['rows', 'rows']]]] };
  }

  /* ========== decimalgrid and percentgrid: hundred squares to shade ========== */
  function hundredGrid(f, c, percent) {
    const st = { rev: {} }, mode = c.mode === 'tenths' ? 'tenths' : c.mode === 'thousandths' ? 'thousandths' : 'hundredths';
    const per = mode === 'tenths' ? 10 : mode === 'thousandths' ? 1000 : 100;
    let v0 = percent ? nn(c.percent != null ? c.percent : c.value, 45) / 100 : nn(c.value != null ? c.value : c.decimal, NaN);
    if (!fin(v0)) v0 = c.shaded != null ? nn(c.shaded, 0) / per : 0.37;
    const grids = ni(c.grids, Math.max(1, Math.ceil(v0 - 1e-9)), 1, 4);
    const total = grids * (mode === 'tenths' ? 10 : 100);
    const cellV = mode === 'tenths' ? 0.1 : 0.01;
    let on = Array(total).fill(false); const nOn = Math.round(v0 / cellV); for (let i = 0; i < Math.min(total, nOn); i++) on[i] = true;
    const q = c.show !== true, color = col(c.color, '#2f6fbd');
    const S = clamp(Math.floor((900 - 30 * grids) / grids / 10), 22, 40), gw = S * 10, W = Math.max(500, grids * (gw + 30) + 10);
    let paint = null;
    function draw() {
      let g = '';
      for (let k = 0; k < grids; k++) {
        const x0 = (W - grids * (gw + 30)) / 2 + 15 + k * (gw + 30);
        for (let i = 0; i < (mode === 'tenths' ? 10 : 100); i++) {
          const idx = k * (mode === 'tenths' ? 10 : 100) + i;
          const x = mode === 'tenths' ? x0 + i * S : x0 + (i % 10) * S, y = mode === 'tenths' ? 20 : 20 + Math.floor(i / 10) * S, w = S, h = mode === 'tenths' ? gw : S;
          g += `<rect class="tk-sq" data-c="${idx}" x="${x}" y="${y}" width="${w}" height="${h}" fill="${on[idx] ? color : '#fff'}" stroke="${GRAY}" stroke-width="1.2"/>`;
          if (mode === 'thousandths' && on[idx]) g += '';
        }
        g += `<rect x="${x0}" y="20" width="${gw}" height="${gw}" fill="none" stroke="${INK}" stroke-width="3"/>`;
        if (mode === 'hundredths') for (let j = 1; j < 10; j++) g += L(x0 + j * S, 20, x0 + j * S, 20 + gw, '#c3cad3', 0.6);
      }
      f.view.innerHTML = svgOpen(W, gw + 40) + g + '</svg>';
      const n = on.filter(Boolean).length, val = rnum(n * cellV), den = mode === 'tenths' ? 10 : 100;
      const fr = n <= den ? n + '/' + den : fracStr(n / den, den);
      out(f, `<span>Shaded: ${hv(st, 'n', n + (mode === 'tenths' ? ' tenths' : ' hundredths'), q && !percent)}</span><span>Fraction: ${hv(st, 'f', fr, q)}</span><span>Decimal: ${hv(st, 'd', val.toLocaleString('en-US', { minimumFractionDigits: mode === 'tenths' ? 1 : 2 }), q)}</span>` + (percent || c.percent ? `<span>Percent: ${hv(st, 'p', rnum(val * 100) + '%', q)}</span>` : ''));
    }
    drag(f.view, {
      down: t => { const r = t.closest && t.closest('[data-c]'); if (!r) return null; const i = +r.getAttribute('data-c'); paint = !on[i]; on[i] = paint; st.rev = {}; draw(); return {}; },
      move: p => { const el = document.elementFromPoint ? null : null; void el; const svg = f.view.querySelector('svg'); if (!svg) return; for (const r of svg.querySelectorAll('[data-c]')) { const x = +r.getAttribute('x'), y = +r.getAttribute('y'), w = +r.getAttribute('width'), h = +r.getAttribute('height'); if (p[0] >= x && p[0] < x + w && p[1] >= y && p[1] < y + h) { const i = +r.getAttribute('data-c'); if (on[i] !== paint) { on[i] = paint; draw(); } break; } } },
    });
    btn(f.btns, 'Clear', () => { on.fill(false); st.rev = {}; draw(); });
    btn(f.btns, 'Fill to the value', () => { on.fill(false); for (let i = 0; i < Math.min(total, nOn); i++) on[i] = true; draw(); });
    draw();
    return { st, draw, fields: percent ? [['percent', 'Percent'], ['grids', 'Grids']] : [['value', 'Decimal'], ['mode', 'Grid', 'sel', [['hundredths', 'hundredths (10 × 10)'], ['tenths', 'tenths (10 strips)']]], ['grids', 'Grids'], ['percent', 'Show percent', 'chk']] };
  }
  const decimalgrid = (f, c) => hundredGrid(f, c, false);
  const percentgrid = (f, c) => hundredGrid(f, c, true);

  /* ========== countingstick ========== */
  function countingstick(f, c, fresh) {
    const st = { rev: {} }, W = 900, parts = ni(c.parts, 10, 2, 20), start = nn(c.start, 0), step = nn(c.step, 1), x0 = 50, x1 = W - 50, dx = (x1 - x0) / parts;
    const show = c.show == null ? 'ends' : c.show, hide = arr(c.hide).map(num);
    const isShown = i => { const v = rnum(start + i * step); if (hide.includes(v)) return false; if (Array.isArray(show)) return show.map(num).includes(v) || show.map(num).includes(i); return show === 'all' ? true : show === 'none' ? false : (i === 0 || i === parts); };
    let next = 1;
    function draw() {
      let g = '';
      for (let i = 0; i < parts; i++) g += `<rect x="${r1(x0 + i * dx)}" y="40" width="${r1(dx)}" height="60" fill="${i % 2 ? '#ffd23f' : '#2f6fbd'}" stroke="${INK}" stroke-width="3"/>`;
      for (let i = 0; i <= parts; i++) {
        const x = x0 + i * dx, v = rnum(start + i * step);
        g += L(x, 100, x, 122, INK, 3) + qbox(st, 'm' + i, x, 152, fmt(v), !isShown(i), parts > 12 ? 18 : 24);
      }
      f.view.innerHTML = svgOpen(W, 190) + g + '</svg>';
      out(f, `<span>Count in ${hv(st, 'step', fmt(step) + 's', !!c.hideStep)}</span>`);
    }
    btn(f.btns, 'Count on ▶', () => { while (next <= parts && (isShown(next) || st.rev['m' + next])) next++; if (next <= parts) { st.rev['m' + next] = true; next++; } draw(); });
    btn(f.btns, 'Hide all', () => { st.rev = {}; st.all = false; next = 1; draw(); });
    draw();
    return { st, draw, fields: [['start', 'Start'], ['step', 'Count in'], ['parts', 'Parts'], ['show', 'Show', 'sel', [['ends', 'the ends'], ['all', 'all'], ['none', 'none']]], ['hide', 'Hide numbers', 'list']] };
  }

  /* ========== arrowcards: place value arrow cards ========== */
  function arrowcards(f, c, fresh) {
    const st = { rev: {} }, W = 900;
    const s = String(c.number != null ? c.number : c.n != null ? c.n : 345).replace(/,/g, '');
    const [ip, dp = ''] = s.split('.');
    const cards = [];
    ip.split('').forEach((d, i) => { if (d !== '0' || ip.length === 1) cards.push({ d, p: ip.length - 1 - i }); });
    dp.split('').forEach((d, i) => { if (d !== '0') cards.push({ d, p: -(i + 1) }); });
    const label = cd => cd.p >= 0 ? cd.d + '0'.repeat(cd.p) : '0.' + '0'.repeat(-cd.p - 1) + cd.d;
    const val = cd => +cd.d * Math.pow(10, cd.p);
    let apart = c.apart === true, pulled = {};
    const cw = 64, chh = 96;
    function draw() {
      const intLen = Math.max(...cards.map(cd => cd.p >= 0 ? cd.p + 1 : 1)), decLen = Math.max(0, ...cards.map(cd => cd.p < 0 ? -cd.p : 0));
      const onesR = W / 2 + (intLen * cw - (decLen ? decLen * cw + cw * 0.4 : 0)) / 2;
      const rows = cards.length, H = apart ? 40 + rows * (chh + 20) : 40 + chh + (Object.keys(pulled).some(k => pulled[k]) ? (chh + 30) : 0);
      let g = '', np = 0;
      const order = cards.map((cd, i) => i).sort((i, j) => label(cards[j]).length - label(cards[i]).length);
      order.forEach(i => {
        const cd = cards[i], t = label(cd), rx = onesR + (cd.p < 0 ? cw * 0.4 + -cd.p * cw : 0);
        const w = t.split('').reduce((s1, ch) => s1 + (ch === '.' ? cw * 0.4 : cw), 0), x = rx - w - 6, xr = rx + 28;
        const y = apart ? 20 + i * (chh + 20) : pulled[i] ? 40 + chh + 10 * np++ : 20;
        g += `<g class="tk-sq" data-card="${i}"><path d="M${r1(x)} ${y}H${r1(rx)}L${r1(xr)} ${y + chh / 2}L${r1(rx)} ${y + chh}H${r1(x)}Z" fill="${FILLS[i % FILLS.length]}" stroke="${INK}" stroke-width="3"/>`;
        let cx = rx;
        // stacked cards show the whole number in place; cards pulled out show their own value
        if (apart || pulled[i]) t.split('').reverse().forEach(ch => { const cwi = ch === '.' ? cw * 0.4 : cw; g += T(cx - cwi / 2, y + chh / 2, ch, 60); cx -= cwi; });
        g += '</g>';
      });
      if (!apart) {
        const inStack = cards.map((cd, i) => i).filter(i => !pulled[i]);
        if (inStack.length) {
          const pmax = Math.max(...inStack.map(i => cards[i].p)), pmin = Math.min(0, ...inStack.map(i => cards[i].p));
          for (let p = pmax; p >= pmin; p--) {
            const cd = inStack.map(i => cards[i]).find(x => x.p === p), d = cd ? cd.d : '0';
            const xr2 = p >= 0 ? onesR - p * cw : onesR + cw * 0.4 + (-p) * cw;
            if (p >= 0 || cd || p > pmin) g += T(xr2 - cw / 2, 20 + chh / 2, d, 60);
            if (p === 0 && pmin < 0) g += T(onesR + cw * 0.2, 20 + chh / 2, '.', 60);
          }
        }
      }
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      out(f, `<span>${cards.map((cd, i) => hq(st, 'c' + i, label(cd))).join(' + ')} = ${esc(Number(s).toLocaleString('en-US', { maximumFractionDigits: 6 }))}</span>`);
    }
    f.view.addEventListener('click', e => { const t = e.target.closest && e.target.closest('[data-card]'); if (!t || apart) return; const i = +t.getAttribute('data-card'); pulled[i] = !pulled[i]; draw(); });
    btn(f.btns, 'Pull apart', () => { apart = true; draw(); });
    btn(f.btns, 'Push together', () => { apart = false; pulled = {}; draw(); });
    draw();
    return { st, draw, fields: [['number', 'Number', 'text']] };
  }

  /* ========== gattegno chart ========== */
  function gattegno(f, c, fresh) {
    const st = { rev: {} }, W = 900;
    const top = ni(c.top, 3, -3, 6), low = c.decimals ? ni(c.low, -2, -3, 3) : ni(c.low, 0, -3, top);
    const pows = []; for (let p = top; p >= low; p--) pows.push(p);
    const valStr = (d, p) => fmt(rnum(d * Math.pow(10, p)));
    let sel = {};
    const setNum = v => { sel = {}; const s = Math.abs(nn(v, 0)).toFixed(Math.max(0, -low)); const [ip, dp = ''] = s.split('.'); ip.split('').forEach((d, i) => { const p = ip.length - 1 - i; if (+d && pows.includes(p)) sel[p] = +d; }); dp.split('').forEach((d, i) => { if (+d && pows.includes(-(i + 1))) sel[-(i + 1)] = +d; }); };
    if (c.number != null) setNum(c.number);
    const total = () => rnum(Object.keys(sel).reduce((s, p) => s + sel[p] * Math.pow(10, +p), 0));
    function draw() {
      const cw = 96, ch = 52, x0 = (W - 9 * cw) / 2, H = 20 + pows.length * ch + 10;
      let g = '';
      pows.forEach((p, r) => {
        for (let d = 1; d <= 9; d++) {
          const on = sel[p] === d, x = x0 + (d - 1) * cw, y = 10 + r * ch, t = valStr(d, p);
          g += `<g class="tk-sq" data-g="${p}:${d}"><rect x="${x}" y="${y}" width="${cw}" height="${ch}" fill="${on ? GOLD : p < 0 ? '#eef6ff' : '#fff'}" stroke="${INK}" stroke-width="2"/>${T(x + cw / 2, y + ch / 2, t, fitSize(t, cw, 26), INK)}</g>`;
        }
      });
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      out(f, `<span>Number: ${hv(st, 'n', total(), !!c.hideNumber)}</span>`);
    }
    f.view.addEventListener('click', e => { const t = e.target.closest && e.target.closest('[data-g]'); if (!t) return; const [p, d] = t.getAttribute('data-g').split(':').map(Number); sel[p] = sel[p] === d ? 0 : d; if (!sel[p]) delete sel[p]; st.rev = {}; draw(); });
    const shift = k => { const ns = {}; Object.keys(sel).forEach(p => { const np = +p + k; if (pows.includes(np)) ns[np] = sel[p]; }); sel = ns; st.rev = {}; draw(); };
    btn(f.btns, '× 10 (up a row)', () => shift(1));
    btn(f.btns, '÷ 10 (down a row)', () => shift(-1));
    btn(f.btns, 'Clear', () => { sel = {}; draw(); });
    draw();
    return { st, draw, fields: [['number', 'Number'], ['top', 'Top row (3 = thousands)'], ['decimals', 'Decimals', 'chk']] };
  }

  /* ========== pvslider: digits slide for × and ÷ by 10, 100, 1,000 ========== */
  const PV_NAME = { 6: 'M', 5: 'HTh', 4: 'TTh', 3: 'Th', 2: 'H', 1: 'T', 0: 'O', '-1': 't', '-2': 'h', '-3': 'th' };
  function pvslider(f, c, fresh) {
    const st = { rev: {} }, W = 900;
    const s = String(c.number != null ? c.number : 3.45).replace(/,/g, '');
    const [ip, dp = ''] = s.split('.');
    const digs = []; ip.split('').forEach((d, i) => digs.push({ d, p: ip.length - 1 - i })); dp.split('').forEach((d, i) => digs.push({ d, p: -(i + 1) }));
    while (digs.length > 1 && digs[0].d === '0' && digs[0].p > 0) digs.shift();
    const by = ni(c.by, 10, 10, 1000), k0 = Math.round(Math.log10(by)) * (c.op === '÷' || c.op === '/' ? -1 : 1);
    let shift = 0;
    const hi = Math.min(6, Math.max(3, digs[0].p + Math.max(0, k0) + 1)), lo = Math.max(-3, Math.min(-2, digs[digs.length - 1].p + Math.min(0, k0)));
    const pows = []; for (let p = hi; p >= lo; p--) pows.push(p);
    const cw = Math.min(100, 820 / pows.length), x0 = (W - pows.length * cw) / 2, xOf = p => x0 + (hi - p) * cw;
    const valAt = sh => rnum(digs.reduce((t, dg) => t + +dg.d * Math.pow(10, dg.p + sh), 0));
    function build() {
      let g = '';
      pows.forEach(p => { g += R(xOf(p), 20, cw, 50, p < 0 ? '#eef6ff' : '#e6f0fb') + T(xOf(p) + cw / 2, 45, PV_NAME[p], 22) + R(xOf(p), 70, cw, 90, '#fff'); });
      g += `<circle cx="${xOf(0) + cw}" cy="150" r="7" fill="${INK}"/>`;
      g += '<g class="t4-zeros"></g>';
      digs.forEach((dg, i) => { g += `<g class="t4-dig" data-d="${i}" style="transform:translateX(0px)">${T(xOf(dg.p) + cw / 2, 115, dg.d, 56, BLUE)}</g>`; });
      f.view.innerHTML = svgOpen(W, 180) + g + '</svg>';
    }
    function draw() {
      const svg = f.view.querySelector('svg'); if (!svg) return;
      svg.querySelectorAll('.t4-dig').forEach(el => { const i = +el.getAttribute('data-d'), p = digs[i].p + shift; el.style.transform = `translateX(${r1(-shift * cw)}px)`; el.style.opacity = p > hi || p < lo ? '0' : '1'; });
      const ps = digs.map(d => d.p + shift), top = Math.max(...ps), bottom = Math.min(...ps);
      let z = '';
      for (let p = Math.min(bottom, 0); p <= Math.max(top, 0); p++) if (!ps.includes(p) && pows.includes(p) && (p < bottom ? p >= 0 : p > top ? p <= 0 : false)) z += T(xOf(p) + cw / 2, 115, '0', 56, GRAY);
      svg.querySelector('.t4-zeros').innerHTML = z;
      const sh = shift || k0 || 1, v0 = valAt(0), v1 = valAt(sh), opS = sh >= 0 ? '×' : '÷', bS = fmt(Math.pow(10, Math.abs(sh)));
      out(f, `<span>${fmt(v0)} ${opS} ${c.exponent ? '10<sup>' + Math.abs(sh) + '</sup>' : bS} = ${hq(st, 'r' + sh, fmt(v1))}</span>` + (shift ? `<span>The digits move ${hq(st, 'm' + shift, Math.abs(shift) + ' place' + (Math.abs(shift) > 1 ? 's' : '') + (shift > 0 ? ' to the left' : ' to the right'))}</span>` : ''));
    }
    const go = k => { if (digs[0].p + shift + k <= hi + 1 && digs[digs.length - 1].p + shift + k >= lo - 1) { shift += k; draw(); } };
    if (k0) btn(f.btns, (k0 > 0 ? '× ' : '÷ ') + fmt(by), () => go(k0));
    [[1, '× 10'], [-1, '÷ 10'], [2, '× 100'], [-2, '÷ 100'], [3, '× 1,000'], [-3, '÷ 1,000']].filter(x => x[0] !== k0).forEach(([k, l]) => btn(f.btns, l, () => go(k)));
    btn(f.btns, 'Back to start', () => { shift = 0; draw(); });
    build(); draw();
    return { st, draw, fields: [['number', 'Number', 'text'], ['op', 'Operation', 'sel', [['×', '×'], ['÷', '÷']]], ['by', 'By (10, 100, 1000)'], ['exponent', 'Write 10 with exponents', 'chk']] };
  }

  /* ========== roman: Roman numeral builder ========== */
  const ROM = [['M', 1000], ['CM', 900], ['D', 500], ['CD', 400], ['C', 100], ['XC', 90], ['L', 50], ['XL', 40], ['X', 10], ['IX', 9], ['V', 5], ['IV', 4], ['I', 1]];
  const toRoman = n => { let s = ''; ROM.forEach(([r, v]) => { while (n >= v) { s += r; n -= v; } }); return s; };
  const fromRoman = s => { const V = { I: 1, V: 5, X: 10, L: 50, C: 100, D: 500, M: 1000 }; let t = 0; for (let i = 0; i < s.length; i++) { const a = V[s[i]], b = V[s[i + 1]] || 0; t += a < b ? -a : a; } return t; };
  function roman(f, c, fresh) {
    const st = { rev: {} }, W = 900, tiles = String(c.tiles || (ni(c.number, 0) > 100 || /[DM]/i.test(c.numeral || '') ? 'IVXLCDM' : 'IVXLC')).toUpperCase().split('');
    const target = c.number != null ? ni(c.number, 0, 1, 3999) : c.numeral ? fromRoman(String(c.numeral).toUpperCase()) : null;
    let tray = c.numeral ? String(c.numeral).toUpperCase().replace(/[^IVXLCDM]/g, '').split('') : [];
    function draw() {
      const tw = 76;
      let g = T(W / 2, 30, target != null && !c.numeral ? 'Make ' + fmt(target) : 'Tap a tile to add it', 26, INK);
      tiles.forEach((t, i) => { const x = W / 2 - tiles.length * (tw + 12) / 2 + i * (tw + 12); g += `<g class="tk-sq" data-t="${t}">${R(x, 60, tw, tw, '#fff3c4', 'rx="10"')}${T(x + tw / 2, 60 + tw / 2, t, 44)}${T(x + tw / 2, 60 + tw + 18, ({ I: 1, V: 5, X: 10, L: 50, C: 100, D: 500, M: 1000 })[t], 17, GRAY, 'middle', 400)}</g>`; });
      g += `<rect x="40" y="190" width="${W - 80}" height="110" rx="14" fill="#f2f7ff" stroke="${BLUE}" stroke-width="3" stroke-dasharray="10 6"/>`;
      const sw = Math.min(70, (W - 120) / Math.max(1, tray.length));
      tray.forEach((t, i) => { const x = W / 2 - tray.length * sw / 2 + i * sw; g += `<g class="tk-sq" data-r="${i}">${R(x + 3, 205, sw - 6, 80, '#fff', 'rx="8"')}${T(x + sw / 2, 245, t, Math.min(50, sw * 0.7))}</g>`; });
      f.view.innerHTML = svgOpen(W, 320) + g + '</svg>';
      const s = tray.join(''), v = fromRoman(s), ok = s && toRoman(v) === s;
      out(f, `<span>Value: ${hv(st, 'v', s ? v : 0, !!c.numeral)}</span>` + (s && !ok ? `<span style="color:${RED}">Not written the usual way: ${esc(toRoman(v))}</span>` : '') + (target != null ? `<span>${fmt(target)} in Roman numerals: ${hq(st, 'r', toRoman(target))}</span>` : '') + (target != null && s && !c.numeral ? `<span style="color:${v === target && ok ? GREEN : GRAY}">${v === target && ok ? 'Yes!' : 'Not yet'}</span>` : ''));
    }
    f.view.addEventListener('click', e => {
      const t = e.target.closest && e.target.closest('[data-t]'), r = e.target.closest && e.target.closest('[data-r]');
      if (t && tray.length < 15) tray.push(t.getAttribute('data-t')); else if (r) tray.splice(+r.getAttribute('data-r'), 1); else return;
      st.rev = {}; draw();
    });
    btn(f.btns, 'Undo', () => { tray.pop(); draw(); });
    btn(f.btns, 'Clear', () => { tray = []; draw(); });
    draw();
    return { st, draw, fields: [['number', 'Make this number'], ['numeral', 'Or read this numeral', 'text']] };
  }

  /* ========== factfamily: fact family house ========== */
  function factfamily(f, c, fresh) {
    const st = { rev: {} }, W = 900, mult = c.op === '×' || c.op === 'x' || c.op === '*';
    let a = c.a, b = c.b, w = c.whole != null ? c.whole : c.total != null ? c.total : c.c;
    if (a == null && b == null && w == null) { a = mult ? 3 : 7; b = mult ? 4 : 3; }
    const qa = isQ(a), qb = isQ(b), qw = isQ(w) || w == null;
    let av = num(a), bv = num(b), wv = num(w);
    if (!fin(wv) && fin(av) && fin(bv)) wv = mult ? av * bv : av + bv;
    if (!fin(av) && fin(wv) && fin(bv)) av = mult ? wv / bv : wv - bv;
    if (!fin(bv) && fin(wv) && fin(av)) bv = mult ? wv / av : wv - av;
    [av, bv, wv] = [rnum(av), rnum(bv), rnum(wv)];
    const hideFacts = c.hide !== 'none';
    const facts = mult ? [`${fmt(av)} × ${fmt(bv)} = ${fmt(wv)}`, `${fmt(bv)} × ${fmt(av)} = ${fmt(wv)}`, `${fmt(wv)} ÷ ${fmt(av)} = ${fmt(bv)}`, `${fmt(wv)} ÷ ${fmt(bv)} = ${fmt(av)}`]
      : [`${fmt(av)} + ${fmt(bv)} = ${fmt(wv)}`, `${fmt(bv)} + ${fmt(av)} = ${fmt(wv)}`, `${fmt(wv)} − ${fmt(av)} = ${fmt(bv)}`, `${fmt(wv)} − ${fmt(bv)} = ${fmt(av)}`];
    if (c.eight && !mult) facts.push(`${fmt(wv)} = ${fmt(av)} + ${fmt(bv)}`, `${fmt(wv)} = ${fmt(bv)} + ${fmt(av)}`, `${fmt(bv)} = ${fmt(wv)} − ${fmt(av)}`, `${fmt(av)} = ${fmt(wv)} − ${fmt(bv)}`);
    function draw() {
      const rows = facts.length, H = 250 + rows * 62;
      let g = `<path d="M${W / 2} 16L${W / 2 + 300} 200H${W / 2 - 300}Z" fill="#f4b6a6" stroke="${INK}" stroke-width="4"/>` + R(W / 2 - 260, 200, 520, rows * 62 + 30, '#fffaf0');
      g += qbox(st, 'w', W / 2, 100, wv, isQ(w), 44) + qbox(st, 'a', W / 2 - 110, 170, av, qa, 40) + qbox(st, 'b', W / 2 + 110, 170, bv, qb, 40);
      facts.forEach((t, i) => { g += qbox(st, 'f' + i, W / 2, 230 + i * 62, t, hideFacts, 34); });
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      out(f, '');
    }
    draw();
    return { st, draw, fields: [['a', 'Part'], ['b', 'Part'], ['whole', mult ? 'Product' : 'Whole'], ['op', 'Facts', 'sel', [['+', '+ and −'], ['×', '× and ÷']]], ['hide', 'Facts', 'sel', [['facts', 'tap to show'], ['none', 'all shown']]], ['eight', 'The eight facts', 'chk']] };
  }

  /* ---------- expressions: tokens, values, order-of-operations steps ---------- */
  function tokens(src) {
    const s = String(src == null ? '' : src).replace(/[−–]/g, '-').replace(/[*·]/g, '×').replace(/\//g, '÷').replace(/,(?=\d{3})/g, '');
    const out1 = []; let i = 0;
    const prevIsVal = () => { const p = out1[out1.length - 1]; return p && (p.t === 'n' || p.t === '?' || p.t === ')'); };
    while (i < s.length) {
      const ch = s[i];
      if (/\s/.test(ch)) { i++; continue; }
      const m = s.slice(i).match(/^\d*\.?\d+/);
      if (m || (ch === '-' && !prevIsVal() && /^-\d*\.?\d/.test(s.slice(i)))) {
        const mm = s.slice(i).match(/^-?\d*\.?\d+/)[0];
        if (prevIsVal()) out1.push({ t: 'op', v: '×' });
        out1.push({ t: 'n', v: parseFloat(mm) }); i += mm.length; continue;
      }
      if (ch === '?' || ch === '□' || ch === '_') { if (prevIsVal()) out1.push({ t: 'op', v: '×' }); out1.push({ t: '?' }); i++; continue; }
      if ('([{'.includes(ch)) { if (prevIsVal()) out1.push({ t: 'op', v: '×' }); out1.push({ t: '(', v: ch }); i++; continue; }
      if (')]}'.includes(ch)) { out1.push({ t: ')', v: ch }); i++; continue; }
      if (ch === 'x' || ch === 'X') { out1.push({ t: 'op', v: '×' }); i++; continue; }
      if ('+-×÷^'.includes(ch)) { out1.push({ t: 'op', v: ch }); i++; continue; }
      i++;
    }
    return out1;
  }
  function evalT(tk, x) {
    let i = 0;
    const peek = () => tk[i];
    function factor() {
      const t = tk[i++]; if (!t) throw new Error('end');
      if (t.t === 'n') return t.v;
      if (t.t === '?') return x;
      if (t.t === '(') { const v = expr(); if (tk[i] && tk[i].t === ')') i++; return v; }
      if (t.t === 'op' && t.v === '-') return -factor();
      throw new Error('bad');
    }
    function power() { let v = factor(); while (peek() && peek().t === 'op' && peek().v === '^') { i++; v = Math.pow(v, factor()); } return v; }
    function term() { let v = power(); while (peek() && peek().t === 'op' && (peek().v === '×' || peek().v === '÷')) { const o = tk[i++].v, r = power(); v = o === '×' ? v * r : v / r; } return v; }
    function expr() { let v = term(); while (peek() && peek().t === 'op' && (peek().v === '+' || peek().v === '-')) { const o = tk[i++].v, r = term(); v = o === '+' ? v + r : v - r; } return v; }
    const v = expr(); return v;
  }
  const evalS = (s, x) => { try { const v = evalT(tokens(s), x); return fin(v) ? v : NaN; } catch (e) { return NaN; } };
  const tStr = t => t.t === 'n' ? fmt(rnum(t.v)) : t.t === '?' ? '?' : t.t === 'op' ? (t.v === '-' ? '−' : t.v) : t.v;
  const OPWORD = { '^': 'Exponent', '×': 'Multiply', '÷': 'Divide', '+': 'Add', '-': 'Subtract' };
  const BRWORD = { '(': 'parentheses', '[': 'brackets', '{': 'braces' };
  // one step of the order of operations: returns { tk: new tokens, hl: [start, end] in the old tokens, cap } or null
  function opStep(tk) {
    let lo = 0, hi = tk.length - 1, br = null;
    for (let j = 0; j < tk.length; j++) if (tk[j].t === '(') { let k = j + 1; while (k < tk.length && tk[k].t !== '(' && tk[k].t !== ')') k++; if (tk[k] && tk[k].t === ')') { lo = j + 1; hi = k - 1; br = j; break; } }
    if (br != null && hi === lo && tk[lo].t === 'n') {
      const nt = tk.slice(0, br).concat([tk[lo]], tk.slice(hi + 2));
      return { tk: nt, hl: [br, hi + 1], cap: 'Take away the ' + BRWORD[tk[br].v] + ' around ' + tStr(tk[lo]) };
    }
    let j = -1;
    for (const ops of [['^'], ['×', '÷'], ['+', '-']]) { for (let k = lo; k <= hi; k++) if (tk[k].t === 'op' && ops.includes(tk[k].v) && tk[k - 1] && tk[k - 1].t === 'n' && tk[k + 1] && tk[k + 1].t === 'n') { j = k; break; } if (j >= 0) break; }
    if (j < 0) return null;
    const a = tk[j - 1].v, b = tk[j + 1].v, o = tk[j].v, v = o === '^' ? Math.pow(a, b) : o === '×' ? a * b : o === '÷' ? a / b : o === '+' ? a + b : a - b;
    let nt = tk.slice(0, j - 1).concat([{ t: 'n', v: rnum(v) }], tk.slice(j + 2)), s0 = j - 1, s1 = j + 1;
    const where = br != null ? 'Inside the ' + BRWORD[tk[br].v] + ': ' : '';
    // a bracket that now holds one number goes in the same step
    if (br != null && hi - lo === 2) { nt = tk.slice(0, br).concat([{ t: 'n', v: rnum(v) }], tk.slice(hi + 2)); s0 = br; s1 = hi + 1; }
    return { tk: nt, hl: [s0, s1], cap: where + OPWORD[o] + ': ' + tStr(tk[j - 1]) + ' ' + tStr(tk[j]) + ' ' + tStr(tk[j + 1]) + ' = ' + fmt(rnum(v)) };
  }

  /* ========== expression: order of operations stepper ========== */
  function expression(f, c, fresh) {
    const st = { rev: {} }, W = 900;
    const src = c.expr || c.expression || '3 + 4 × (6 − 2)';
    const t0 = tokens(src);
    const steps = [{ tk: t0 }];
    for (let k = 0; k < 30; k++) { const s = opStep(steps[steps.length - 1].tk); if (!s) break; steps[steps.length - 1].hl = s.hl; steps[steps.length - 1].cap = s.cap; steps.push({ tk: s.tk }); }
    const result = evalS(src);
    let k = ni(c.step, 0, 0, steps.length - 1);
    function line(tk, hl, y, size, fade) {
      const parts = tk.map(tStr), ws = parts.map(p => Math.max(size * 0.62, p.length * size * 0.58) + size * 0.3), tot = sum(ws);
      let x = W / 2 - tot / 2, g = '';
      if (hl) { let hx = x; for (let i = 0; i < hl[0]; i++) hx += ws[i]; let hw = 0; for (let i = hl[0]; i <= hl[1]; i++) hw += ws[i]; g += `<rect x="${r1(hx - 4)}" y="${r1(y - size * 0.75)}" width="${r1(hw + 8)}" height="${r1(size * 1.5)}" rx="10" fill="#fff3c4" stroke="${ORANGE}" stroke-width="3"/>`; }
      parts.forEach((p, i) => { g += T(x + ws[i] / 2, y, p, size, fade ? GRAY : (tk[i].t === '(' || tk[i].t === ')') ? BLUE : INK); x += ws[i]; });
      return g;
    }
    function draw() {
      const H = 60 + (k + 1) * 70;
      let g = '';
      for (let i = 0; i <= k; i++) g += line(steps[i].tk, i === k ? steps[i].hl : null, 40 + i * 70, i === k ? 40 : 30, i < k) + (i > 0 ? T(60, 40 + i * 70, '=', 30, GRAY) : '');
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      const s = steps[k];
      out(f, `<span class="t4-cap">${esc(s.cap ? 'Next: ' + s.cap.replace(/ = [^=]*$/, '') : 'Done.')}</span><span>Step ${k} of ${steps.length - 1}</span><span>Answer: ${hq(st, 'ans', fin(result) ? fmt(rnum(result)) : '?')}</span>`);
    }
    btn(f.btns, '◀ Back', () => { if (k > 0) { k--; draw(); } });
    btn(f.btns, 'Next step ▶', () => { if (k < steps.length - 1) { k++; draw(); } });
    btn(f.btns, 'All steps', () => { k = steps.length - 1; draw(); });
    const help = document.createElement('div'); help.className = 't4-words'; help.innerHTML = '<span>1. ( ) [ ] { } first, inside out</span><span>2. exponents</span><span>3. × and ÷, left to right</span><span>4. + and −, left to right</span>'; f.btns.after(help);
    draw();
    return { st, draw, fields: [['expr', 'Expression', 'text']] };
  }

  /* ========== balance: equals balance ========== */
  function balance(f, c, fresh) {
    const st = { rev: {} }, W = 900, H = 480;
    const side = v => Array.isArray(v) ? v.join(' + ') : v == null ? '' : String(v);
    const Ls = side(c.left != null ? c.left : '3 + 4'), Rs = side(c.right != null ? c.right : '? + 5');
    const hasQ = /[?□_]/.test(Ls + Rs);
    let qv = NaN;
    if (hasQ) {
      const fL = x => evalS(Ls, x), fR = x => evalS(Rs, x), g0 = fL(0) - fR(0), g1 = fL(1) - fR(1);
      if (fin(g0) && fin(g1) && g1 !== g0) qv = rnum(-g0 / (g1 - g0));
      if (c.answer != null) qv = num(c.answer);
    }
    function draw() {
      const known = !hasQ || shown(st, 'q');
      const lv = evalS(Ls, qv), rv = evalS(Rs, qv), dir = known && fin(lv) && fin(rv) ? Math.sign(rv - lv) : 0;
      const a = dir * 10 * Math.PI / 180, cx = 450, py = 150, arm = 300, lx = cx - arm * Math.cos(a), rx = cx + arm * Math.cos(a), yL = py - arm * Math.sin(a), yR = py + arm * Math.sin(a);
      const card = (x, y, s, val, key) => {
        const tk = tokens(s), txt = tk.map(t => t.t === '?' ? (known ? fmt(qv) : '?') : tStr(t)).join(' ');
        return L(x, y, x - 120, y + 110, INK, 2) + L(x, y, x + 120, y + 110, INK, 2) + `<path d="M${x - 140} ${y + 110}H${x + 140}Q${x + 120} ${y + 150} ${x} ${y + 150}Q${x - 120} ${y + 150} ${x - 140} ${y + 110}Z" fill="#cfd6de" stroke="${INK}" stroke-width="3"/>` +
          `<g${/\?/.test(s) ? ` class="tk-q" data-q="q"` : ''}><rect x="${x - 130}" y="${y + 40}" width="260" height="66" rx="10" fill="#fff" stroke="${/\?/.test(s) && !known ? ORANGE : INK}" stroke-width="3" ${/\?/.test(s) && !known ? 'stroke-dasharray="8 5"' : ''}/>${T(x, y + 73, txt, fitSize(txt, 250, 40), /\?/.test(s) ? (known ? GREEN : ORANGE) : INK)}</g>` + qbox(st, key, x, y + 186, fin(val) ? fmt(rnum(val)) : '?', true, 24);
      };
      let g = `<path d="M${cx - 90} ${H - 10}H${cx + 90}L${cx + 30} ${H - 50}H${cx - 30}Z" fill="#9aa3ad" stroke="${INK}" stroke-width="3"/>` + R(cx - 14, py, 28, H - 50 - py, '#cfd6de') + L(lx, yL, rx, yR, INK, 10) + C(cx, py, 14, GOLD) + card(lx, yL, Ls, lv, 'lv') + card(rx, yR, Rs, rv, 'rv');
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      out(f, hasQ ? `<span>? = ${hq(st, 'q', fin(qv) ? fmt(qv) : '?')}</span><span>Both sides are equal: ${Ls.replace(/\?/g, '?')} = ${Rs}</span>` : `<span>${dir === 0 ? 'Equal: the balance is level.' : 'Not equal: the heavier side goes down.'}</span>`);
    }
    draw();
    return { st, draw, fields: [['left', 'Left side', 'text'], ['right', 'Right side', 'text'], ['answer', 'Value of ?']] };
  }

  /* ========== areamodel: area model (grid method) ========== */
  function pvSplit(v) {
    const s = String(v).replace(/,/g, ''), [ip, dp = ''] = s.split('.'), out1 = [];
    ip.split('').forEach((d, i) => { if (+d) out1.push(+d * Math.pow(10, ip.length - 1 - i)); });
    dp.split('').forEach((d, i) => { if (+d) out1.push(rnum(+d / Math.pow(10, i + 1))); });
    return out1.length ? out1 : [0];
  }
  function areamodel(f, c, fresh) {
    const st = { rev: {} }, W = 900;
    const a = c.a != null ? c.a : 23, b = c.b != null ? c.b : 14;
    const ap = arr(c.aParts).length ? arr(c.aParts).map(num) : pvSplit(a), bp = arr(c.bParts).length ? arr(c.bParts).map(num) : pvSplit(b);
    const showP = c.show === 'products' || c.show === true;
    const ws = (() => { const t = sum(ap.map(Math.abs)) || 1; let w = ap.map(x => Math.max(110, Math.abs(x) / t * 660)); const s = sum(w); return w.map(x => x * 660 / s); })();
    const hs = (() => { const t = sum(bp.map(Math.abs)) || 1; let w = bp.map(x => Math.max(80, Math.abs(x) / t * 340)); const s = sum(w); return w.map(x => x * 340 / s); })();
    const total = rnum(num(a) * num(b));
    function draw() {
      const x0 = 160, y0 = 70; let g = T(x0 - 70, y0 - 40, '×', 40, GRAY), x = x0;
      ap.forEach((v, i) => { g += T(x + ws[i] / 2, y0 - 34, fmt(v), 32, BLUE); x += ws[i]; });
      let y = y0, k = 0;
      bp.forEach((bv, j) => {
        g += T(x0 - 50, y + hs[j] / 2, fmt(bv), 32, RED); x = x0;
        ap.forEach((av, i) => { g += R(x, y, ws[i], hs[j], FILLS[(i + j * 2) % FILLS.length]) + qbox(st, 'p' + k, x + ws[i] / 2, y + hs[j] / 2, fmt(rnum(av * bv)), !showP, fitSize(fmt(rnum(av * bv)), ws[i], 30)); x += ws[i]; k++; });
        y += hs[j];
      });
      f.view.innerHTML = svgOpen(W, y0 + 340 + 20) + g + '</svg>';
      let i2 = 0; const prods = []; bp.forEach(bv => ap.forEach(av => { prods.push(hq(st, 'p' + i2++, fmt(rnum(av * bv)))); }));
      out(f, `<span>${fmt(num(a))} × ${fmt(num(b))} = ${prods.join(' + ')} = ${hq(st, 'tot', fmt(total))}</span>`);
    }
    draw();
    return { st, draw, fields: [['a', 'First number', 'text'], ['b', 'Second number', 'text'], ['aParts', 'Split first as', 'list'], ['bParts', 'Split second as', 'list']] };
  }

  /* ========== factorpairs: factor pairs rainbow ========== */
  function factorpairs(f, c, fresh) {
    const st = { rev: {} }, W = 900, n = ni(c.n != null ? c.n : c.number, 24, 1, 10000);
    const fs = []; for (let i = 1; i <= n; i++) if (n % i === 0) fs.push(i);
    const pairs = []; for (let i = 0; i < Math.ceil(fs.length / 2); i++) pairs.push([i, fs.length - 1 - i]);
    const show = c.show === true;
    let k = show ? pairs.length : ni(c.pairs, 0, 0, pairs.length);
    const dx = Math.min(110, 820 / fs.length), x0 = W / 2 - dx * (fs.length - 1) / 2, base = 60 + (fs.length - 1) * dx / 2 * 0.95;
    function draw() {
      const H = base + 80; let g = '';
      pairs.forEach(([i, j], p) => {
        if (p >= k && !st.all) return;
        const xa = x0 + i * dx, xb = x0 + j * dx, r = (xb - xa) / 2;
        g += i === j ? `<circle cx="${xa}" cy="${base - 46}" r="18" fill="none" stroke="${['#e63946', '#ff9f1c', '#ffd23f', '#3a9d48', '#2f6fbd', '#9b5de5'][p % 6]}" stroke-width="6"/>` : `<path d="M${r1(xa)} ${base - 30}A${r1(r)} ${r1(r * 0.95)} 0 0 1 ${r1(xb)} ${base - 30}" fill="none" stroke="${['#e63946', '#ff9f1c', '#ffd23f', '#3a9d48', '#2f6fbd', '#9b5de5'][p % 6]}" stroke-width="6"/>`;
      });
      fs.forEach((v, i) => { const p = pairs.findIndex(q => q.includes(i)); g += qbox(st, 'f' + i, x0 + i * dx, base, v, !(p < k), fitSize(String(v), dx, 30)); });
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      out(f, `<span>Factor pairs of ${fmt(n)}: ${pairs.map((q, p) => hq(st, 'pp' + p, fs[q[0]] + ' × ' + fs[q[1]])).join(' ')}</span><span>Number of factors: ${hq(st, 'nf', fs.length)}</span><span>${hq(st, 'pr', n === 1 ? '1 is not prime' : fs.length === 2 ? fmt(n) + ' is prime' : fmt(n) + ' is composite')}</span>`);
    }
    btn(f.btns, 'Next pair ▶', () => { if (k < pairs.length) { pairs[k].forEach(i => { st.rev['f' + i] = true; }); k++; draw(); } });
    btn(f.btns, 'Hide pairs', () => { k = 0; st.rev = {}; st.all = false; draw(); });
    draw();
    return { st, draw, fields: [['n', 'Number']] };
  }

  /* ========== ratiotable: ratio table / double number line ========== */
  function ratiotable(f, c, fresh) {
    const st = { rev: {} }, W = 900;
    let top = arr(c.top).length ? arr(c.top) : [1, 2, 3, '?'], bot = arr(c.bottom).length ? arr(c.bottom) : [];
    let rate = nn(c.rate, NaN);
    if (!fin(rate)) { for (let i = 0; i < top.length; i++) if (fin(num(top[i])) && fin(num(bot[i])) && num(top[i])) { rate = num(bot[i]) / num(top[i]); break; } }
    if (!fin(rate)) rate = 4;
    const n = Math.max(top.length, bot.length);
    const cols = Array.from({ length: n }, (x, i) => {
      const t = top[i], b = bot[i] == null ? '?' : bot[i];
      const tv = isQ(t) || t == null ? (fin(num(b)) ? num(b) / rate : NaN) : num(t), bv = isQ(b) ? tv * rate : num(b);
      return { t: rnum(tv), b: rnum(bv), qt: isQ(t) || t == null, qb: isQ(b) };
    });
    const labels = arr(c.labels).length ? arr(c.labels) : [c.topLabel || 'boxes', c.bottomLabel || 'pencils'];
    const line = c.mode === 'line';
    let q = 0;
    function draw() {
      let g = '', H;
      if (line) {
        H = 260; const mx = Math.max(...cols.map(x => x.t).filter(fin), 1), x0 = 200, x1 = W - 50, X = v => x0 + (x1 - x0) * v / mx;
        g = T(100, 80, labels[0], 24, BLUE) + T(100, 180, labels[1], 24, RED) + L(x0 - 20, 80, x1 + 10, 80, INK, 4) + L(x0 - 20, 180, x1 + 10, 180, INK, 4);
        g += L(X(0), 66, X(0), 94) + L(X(0), 166, X(0), 194) + T(X(0), 44, '0', 22) + T(X(0), 220, '0', 22);
        cols.forEach((cc, i) => { if (!fin(cc.t)) return; const x = X(cc.t); g += L(x, 66, x, 94) + L(x, 166, x, 194) + L(x, 100, x, 160, '#c3cad3', 2, 'stroke-dasharray="5 5"') + qbox(st, 't' + i, x, 42, cc.t, cc.qt, 22) + qbox(st, 'b' + i, x, 222, cc.b, cc.qb, 22); });
      } else {
        const cw = Math.min(130, 640 / n), x0 = 200; H = 170;
        g = R(20, 20, 180, 64, '#e6f0fb') + R(20, 84, 180, 64, '#fde8e8') + T(110, 52, labels[0], fitSize(labels[0], 180, 24)) + T(110, 116, labels[1], fitSize(labels[1], 180, 24));
        cols.forEach((cc, i) => { const x = x0 + i * cw; g += R(x, 20, cw, 64, '#fff') + R(x, 84, cw, 64, '#fff') + qbox(st, 't' + i, x + cw / 2, 52, cc.t, cc.qt, 24) + qbox(st, 'b' + i, x + cw / 2, 116, cc.b, cc.qb, 24); });
      }
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      out(f, `<span>1 : ${hq(st, 'rate', fmt(rnum(rate)))}</span><span>Rule: ${hq(st, 'rule', labels[1] + ' = ' + labels[0] + ' × ' + fmt(rnum(rate)))}</span>`);
      void q;
    }
    btn(f.btns, 'Add a column', () => { const last = cols[cols.length - 1], t = last && fin(last.t) ? last.t + (cols[0].t || 1) : 1; cols.push({ t: rnum(t), b: rnum(t * rate), qt: false, qb: true }); draw(); });
    btn(f.btns, line ? 'Show as a table' : 'Show as a double number line', () => { mount(f.b, c, Object.assign({}, c, { mode: line ? 'table' : 'line' }), false, ratiotable, false); });
    draw();
    return { st, draw, fields: [['top', 'Top row', 'list'], ['bottom', 'Bottom row', 'list'], ['labels', 'Labels', 'list'], ['mode', 'Show as', 'sel', [['table', 'table'], ['line', 'double number line']]]] };
  }

  /* ========== sorter: Venn and Carroll diagrams ========== */
  const isPrime = n => { if (!Number.isInteger(n) || n < 2) return false; for (let i = 2; i * i <= n; i++) if (n % i === 0) return false; return true; };
  function ruleTest(label, v) {
    let s = String(label || '').toLowerCase().trim(), neg = false;
    if (/^not\b|^not an?\b/.test(s)) { neg = true; s = s.replace(/^not\s+(an?\s+)?/, ''); }
    const x = num(v); if (!fin(x)) return null;
    let m, r = null;
    if (/\beven\b/.test(s)) r = x % 2 === 0;
    else if (/\bodd\b/.test(s)) r = Math.abs(x % 2) === 1;
    else if ((m = s.match(/multiples? of (\d+)/))) r = x % +m[1] === 0;
    else if ((m = s.match(/factors? of (\d+)/))) r = x !== 0 && +m[1] % x === 0;
    else if (/composite/.test(s)) r = Number.isInteger(x) && x > 1 && !isPrime(x);
    else if (/prime/.test(s)) r = isPrime(x);
    else if (/square/.test(s)) r = x >= 0 && Number.isInteger(Math.sqrt(x));
    else if ((m = s.match(/(?:greater|more|bigger|larger) than (-?\d*\.?\d+)|^> ?(-?\d*\.?\d+)/))) r = x > +(m[1] || m[2]);
    else if ((m = s.match(/(?:less|smaller|fewer) than (-?\d*\.?\d+)|^< ?(-?\d*\.?\d+)/))) r = x < +(m[1] || m[2]);
    else if ((m = s.match(/ends? (?:in|with) (\d)/))) r = Math.abs(x) % 10 === +m[1];
    else if ((m = s.match(/(\d)[- ]digit/))) r = String(Math.abs(Math.trunc(x))).length === +m[1];
    else return null;
    return neg ? !r : r;
  }
  function sorter(f, c, fresh) {
    const st = { rev: {} }, W = 900, carroll = c.type === 'carroll';
    const labels = arr(c.labels).length ? arr(c.labels).slice(0, 2) : ['even', 'multiple of 3'];
    const list = arr(c.items).length ? arr(c.items).slice(0, 24) : [2, 3, 4, 6, 9, 10, 12, 15, 7, 18];
    const two = labels.length > 1, H = 620, trayY = 520;
    let checked = false;
    const items = list.map((v, i) => ({ v, x: 60 + (i % 12) * 70, y: trayY + 20 + Math.floor(i / 12) * 48, placed: false }));
    // geometry of each region: [inA, inB] -> center
    const VA = [two ? 340 : 450, 250], VB = [560, 250], VR = 190;
    function regionOf(t) {
      if (t.y > trayY - 10) return null;
      if (carroll) { const col1 = t.x < W / 2 + 50 ? 0 : 1, row = two ? (t.y < 60 + (trayY - 80) / 2 + 30 ? 0 : 1) : 0; return [col1 === 0, two ? row === 0 : null]; }
      return [Math.hypot(t.x - VA[0], t.y - VA[1]) < VR, two ? Math.hypot(t.x - VB[0], t.y - VB[1]) < VR : null];
    }
    function spot(reg, k) {
      let cx, cy;
      if (carroll) { const cw = (W - 160) / 2, ch = two ? (trayY - 90) / 2 : trayY - 90; cx = 140 + (reg[0] ? 0 : 1) * cw + cw / 2; cy = 70 + (two && !reg[1] ? 1 : 0) * ch + ch / 2; }
      else if (reg[0] && reg[1]) [cx, cy] = [450, 250];
      else if (reg[0]) [cx, cy] = two ? [250, 250] : [450, 250];
      else if (reg[1]) [cx, cy] = [650, 250];
      else [cx, cy] = [80, 120];
      const spread = carroll ? 70 : (reg[0] && reg[1]) ? 48 : 60;
      return [cx + ((k % 3) - 1) * spread, cy + (Math.floor(k / 3) - 1) * 46 + (carroll ? 0 : 0)];
    }
    function draw() {
      let g = '';
      if (carroll) {
        const cw = (W - 160) / 2, ch = two ? (trayY - 90) / 2 : trayY - 90;
        g += R(140, 20, cw, 50, '#e6f0fb') + R(140 + cw, 20, cw, 50, '#f3f3f3') + T(140 + cw / 2, 45, labels[0], 22) + T(140 + cw * 1.5, 45, 'not ' + labels[0], 22);
        if (two) g += R(20, 70, 120, ch, '#fde8e8') + R(20, 70 + ch, 120, ch, '#f3f3f3') + T(80, 70 + ch / 2, labels[1], fitSize(labels[1], 120, 20)) + T(80, 70 + ch * 1.5, 'not ' + labels[1], fitSize('not ' + labels[1], 120, 20));
        for (let i = 0; i < 2; i++) for (let j = 0; j < (two ? 2 : 1); j++) g += R(140 + i * cw, 70 + j * ch, cw, ch, '#fff');
      } else {
        g += `<rect x="20" y="20" width="${W - 40}" height="${trayY - 40}" rx="14" fill="#fafafa" stroke="${INK}" stroke-width="3"/>`;
        g += `<circle cx="${VA[0]}" cy="${VA[1]}" r="${VR}" fill="#2f6fbd" fill-opacity=".12" stroke="${BLUE}" stroke-width="4"/>` + T(VA[0] - (two ? 60 : 0), 46, labels[0], 24, BLUE);
        if (two) g += `<circle cx="${VB[0]}" cy="${VB[1]}" r="${VR}" fill="#e63946" fill-opacity=".12" stroke="${RED}" stroke-width="4"/>` + T(VB[0] + 60, 46, labels[1], 24, RED);
      }
      g += `<rect x="20" y="${trayY}" width="${W - 40}" height="${H - trayY - 10}" rx="12" fill="#f3efe2" stroke="#c9bf9f" stroke-width="2"/>`;
      items.forEach((t, i) => {
        const txt = String(t.v), w = Math.max(56, txt.length * 16 + 22);
        let stroke = INK;
        const reg = regionOf(t);
        if (checked && reg) { const a = ruleTest(labels[0], t.v), b = two ? ruleTest(labels[1], t.v) : null; if (a != null && (!two || b != null)) stroke = a === reg[0] && (!two || b === reg[1]) ? GREEN : RED; }
        g += `<g class="t4-drag" data-i="${i}"><rect x="${r1(t.x - w / 2)}" y="${r1(t.y - 20)}" width="${w}" height="40" rx="10" fill="#fff" stroke="${stroke}" stroke-width="${stroke === INK ? 2.5 : 5}"/>${T(t.x, t.y, txt, 24)}</g>`;
      });
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      out(f, checked ? `<span>Green: right place. Red: think again.</span>` : '');
    }
    drag(f.view, {
      down: t => { const g = t.closest && t.closest('[data-i]'); return g ? { i: +g.getAttribute('data-i') } : null; },
      move: (p, s) => { const t = items[s.data.i]; t.x = clamp(p[0], 30, W - 30); t.y = clamp(p[1], 30, H - 30); checked = false; draw(); },
    });
    btn(f.btns, 'Sort for me', () => {
      const counts = {};
      items.forEach(t => { const a = ruleTest(labels[0], t.v), b = two ? ruleTest(labels[1], t.v) : false; if (a == null || b == null) return; const key = a + ':' + b; counts[key] = (counts[key] || 0); const p = spot([a, b], counts[key]++); t.x = p[0]; t.y = p[1]; });
      draw();
    });
    btn(f.btns, 'Check', () => { checked = !checked; draw(); });
    btn(f.btns, 'Back to the tray', () => { items.forEach((t, i) => { t.x = 60 + (i % 12) * 70; t.y = trayY + 20 + Math.floor(i / 12) * 48; }); checked = false; draw(); });
    draw();
    return { st, draw, answers: false, fields: [['type', 'Diagram', 'sel', [['venn', 'Venn'], ['carroll', 'Carroll']]], ['labels', 'Rules (even, multiple of 3)', 'list'], ['items', 'Numbers to sort', 'list']] };
  }

  /* ========== fractionstrips: fraction wall ========== */
  function fractionstrips(f, c, fresh) {
    const st = { rev: {} }, W = 900, dens = (arr(c.dens).length ? arr(c.dens) : [1, 2, 3, 4, 5, 6, 8, 10, 12]).map(d => ni(d, 1, 1, 20)).slice(0, 12);
    const x0 = 50, x1 = W - 50, rh = Math.min(56, 520 / dens.length);
    let on = {}; let labels = c.labels !== false, gx = null;
    arr(c.shade).forEach(s => { const m = String(s).match(/^(\d+)\/(\d+)$/); if (m) { const r = dens.indexOf(+m[2]); if (r >= 0) for (let i = 0; i < +m[1]; i++) on[r + ':' + i] = true; } });
    function draw() {
      const H = 20 + dens.length * rh + 20; let g = '';
      dens.forEach((d, r) => {
        const w = (x1 - x0) / d, y = 10 + r * rh;
        for (let i = 0; i < d; i++) {
          const k = r + ':' + i, t = d === 1 ? '1' : '1/' + d;
          g += `<rect class="tk-sq" data-p="${k}" x="${r1(x0 + i * w)}" y="${r1(y)}" width="${r1(w)}" height="${r1(rh - 4)}" fill="${on[k] ? FILLS[r % FILLS.length].replace('#ffe08a', '#ffd23f') : '#fff'}" stroke="${INK}" stroke-width="2.5"/>`;
          if (labels) g += T(x0 + i * w + w / 2, y + rh / 2 - 2, t, fitSize(t, w, rh * 0.45));
        }
      });
      if (gx != null) g += L(gx, 4, gx, H - 14, RED, 3, 'stroke-dasharray="8 5"');
      f.view.innerHTML = svgOpen(W, H) + `<g data-wall="1">${g}</g></svg>`;
      const parts = dens.map((d, r) => { let n = 0; for (let i = 0; i < d; i++) if (on[r + ':' + i]) n++; return n ? n + '/' + d : null; }).filter(Boolean);
      out(f, parts.length ? `<span>Shaded: ${parts.join(', ')}</span>` + (parts.length > 1 ? `<span>Equal? ${hq(st, 'eq', new Set(dens.map((d, r) => { let n = 0; for (let i = 0; i < d; i++) if (on[r + ':' + i]) n++; return n ? rnum(n / d) : null; }).filter(x => x != null)).size === 1 ? 'yes, they are equivalent' : 'no')}</span>` : '') : '<span>Tap pieces to shade them.</span>');
    }
    drag(f.view, {
      down: (t, p) => { const r = t.closest && t.closest('[data-p]'); if (r) { const k = r.getAttribute('data-p'); return { k }; } return null; },
      move: p => { gx = clamp(p[0], x0, x1); draw(); },
      up: (p, moved, s) => { if (!moved) { on[s.data.k] = !on[s.data.k]; st.rev = {}; } draw(); },
    });
    const lb = btn(f.btns, labels ? 'Labels off' : 'Labels on', () => { labels = !labels; lb.textContent = labels ? 'Labels off' : 'Labels on'; draw(); });
    btn(f.btns, 'Clear', () => { on = {}; gx = null; draw(); });
    draw();
    return { st, draw, fields: [['dens', 'Rows (denominators)', 'list'], ['shade', 'Shade (1/2, 2/4)', 'list'], ['labels', 'Labels', 'chk']] };
  }

  /* ========== fractioncircles ========== */
  function fractioncircles(f, c, fresh) {
    const st = { rev: {} }, W = 900;
    const dens = (arr(c.dens).length ? arr(c.dens) : [c.den != null ? c.den : 4]).map(d => ni(d, 4, 1, 16)).slice(0, 4);
    const sh0 = arr(c.dens).length ? arr(c.shaded).map(x => ni(x, 0)) : [ni(c.shaded, 1, 0, 64)];
    const wholes = !arr(c.dens).length ? ni(c.circles, Math.max(1, Math.ceil((sh0[0] || 0) / dens[0])), 1, 6) : 1;
    const circles = arr(c.dens).length ? dens.map((d, i) => ({ d, n: 1, sh: sh0[i] || 0 })) : Array.from({ length: wholes }, (x, i) => ({ d: dens[0], sh: clamp(sh0[0] - i * dens[0], 0, dens[0]) }));
    const on = circles.map(o => Array.from({ length: o.d }, (x, i) => i < o.sh));
    let labels = c.labels === true;
    const q = c.show !== true;
    function draw() {
      const n = circles.length, R0 = Math.min(150, (W - 40) / n / 2 - 14), H = 2 * R0 + 60; let g = '';
      circles.forEach((o, ci) => {
        const cx = W / 2 - n * (R0 * 2 + 28) / 2 + ci * (R0 * 2 + 28) + R0 + 14, cy = R0 + 20;
        for (let i = 0; i < o.d; i++) {
          const a0 = i / o.d * 2 * Math.PI, a1 = (i + 1) / o.d * 2 * Math.PI, fillc = on[ci][i] ? FILLS[ci % FILLS.length].replace('#ffe08a', '#ffd23f') : '#fff';
          g += o.d === 1 ? `<circle class="tk-sq" data-s="${ci}:${i}" cx="${cx}" cy="${cy}" r="${R0}" fill="${fillc}" stroke="${INK}" stroke-width="3"/>` : `<path class="tk-sq" data-s="${ci}:${i}" d="M${cx} ${cy}L${r1(cx + R0 * Math.sin(a0))} ${r1(cy - R0 * Math.cos(a0))}A${R0} ${R0} 0 ${a1 - a0 > Math.PI ? 1 : 0} 1 ${r1(cx + R0 * Math.sin(a1))} ${r1(cy - R0 * Math.cos(a1))}Z" fill="${fillc}" stroke="${INK}" stroke-width="3"/>`;
          if (labels && o.d > 1) g += T(cx + R0 * 0.62 * Math.sin((a0 + a1) / 2), cy - R0 * 0.62 * Math.cos((a0 + a1) / 2), '1/' + o.d, Math.min(26, R0 * 1.8 / o.d + 8));
        }
      });
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      const tot = on.map(a => a.filter(Boolean).length);
      if (arr(c.dens).length) out(f, circles.map((o, i) => `<span>${hv(st, 'c' + i, tot[i] + '/' + o.d, q)}</span>`).join(''));
      else { const s = sum(tot), d = dens[0]; out(f, `<span>Shaded: ${hv(st, 'f', s + '/' + d, q)}</span>` + (s > d ? `<span>Mixed number: ${hv(st, 'm', fracStr(s / d, d), q)}</span>` : '')); }
    }
    f.view.addEventListener('click', e => { const t = e.target.closest && e.target.closest('[data-s]'); if (!t) return; const [ci, i] = t.getAttribute('data-s').split(':').map(Number); on[ci][i] = !on[ci][i]; st.rev = {}; draw(); });
    const lb = btn(f.btns, labels ? 'Labels off' : 'Labels on', () => { labels = !labels; lb.textContent = labels ? 'Labels off' : 'Labels on'; draw(); });
    btn(f.btns, 'Clear', () => { on.forEach(a => a.fill(false)); draw(); });
    draw();
    return { st, draw, fields: [['den', 'Equal parts'], ['shaded', 'Shaded'], ['circles', 'Circles'], ['dens', 'Or compare (2, 4, 8)', 'list']] };
  }

  /* ========== partition: split shapes into equal (or unequal) parts ========== */
  function partition(f, c, fresh) {
    const st = { rev: {} }, W = 900, H = 420;
    let shape = ['rectangle', 'square', 'circle', 'triangle'].includes(c.shape) ? c.shape : 'rectangle';
    let n = ni(c.parts, 4, 1, 16), equal = c.equal !== false, dir = c.dir || (c.rows ? 'grid' : 'vertical');
    let on = Array(16).fill(false); for (let i = 0; i < ni(c.shaded, 0, 0, 16); i++) on[i] = true;
    const q = c.show !== true;
    const cuts = k => { if (equal) return Array.from({ length: k + 1 }, (x, i) => i / k); const w = Array.from({ length: k }, (x, i) => 1 + ((i * 7 + 3) % 5) * 0.45); const s = sum(w); let a = 0; return [0].concat(w.map(x => (a += x) / s)); };
    function pieces() {
      const ps = [];
      if (shape === 'circle') { const cx = 450, cy = 210, r = 180, ct = cuts(n); for (let i = 0; i < n; i++) { const a0 = ct[i] * 2 * Math.PI, a1 = ct[i + 1] * 2 * Math.PI; ps.push(n === 1 ? `<circle cx="${cx}" cy="${cy}" r="${r}"` : `<path d="M${cx} ${cy}L${r1(cx + r * Math.sin(a0))} ${r1(cy - r * Math.cos(a0))}A${r} ${r} 0 ${a1 - a0 > Math.PI ? 1 : 0} 1 ${r1(cx + r * Math.sin(a1))} ${r1(cy - r * Math.cos(a1))}Z"`); } return ps; }
      if (shape === 'triangle') { const ct = cuts(n), A = [450, 30], B = [180, 390], Cc = [720, 390]; for (let i = 0; i < n; i++) { const p = t => [B[0] + (Cc[0] - B[0]) * t, B[1]]; ps.push(`<polygon points="${P2([A, p(ct[i]), p(ct[i + 1])])}"`); } return ps; }
      const w = shape === 'square' ? 360 : 640, h = 360, x0 = (W - w) / 2, y0 = 30;
      if (dir === 'grid') { const rws = ni(c.rows, Math.round(Math.sqrt(n)) || 1, 1, 8), cls = Math.ceil(n / rws); for (let j = 0; j < rws; j++) for (let i = 0; i < cls; i++) if (j * cls + i < n) ps.push(`<rect x="${r1(x0 + i * w / cls)}" y="${r1(y0 + j * h / rws)}" width="${r1(w / cls)}" height="${r1(h / rws)}"`); return ps; }
      const ct = cuts(n);
      for (let i = 0; i < n; i++) ps.push(dir === 'horizontal' ? `<rect x="${x0}" y="${r1(y0 + ct[i] * h)}" width="${w}" height="${r1((ct[i + 1] - ct[i]) * h)}"` : `<rect x="${r1(x0 + ct[i] * w)}" y="${y0}" width="${r1((ct[i + 1] - ct[i]) * w)}" height="${h}"`);
      return ps;
    }
    function draw() {
      const ps = pieces(); let g = '';
      ps.forEach((p, i) => { g += p + ` class="tk-sq" data-pc="${i}" fill="${on[i] ? '#9fd3f0' : '#fff'}" stroke="${INK}" stroke-width="4"/>`; });
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      const k = on.slice(0, ps.length).filter(Boolean).length, np = ps.length;
      out(f, `<span>Equal parts? ${hq(st, 'eq', equal ? 'yes' : 'no')}</span>` + (equal ? `<span>Each part is ${hq(st, 'e', np === 2 ? 'one half (1/2)' : np === 3 ? 'one third (1/3)' : np === 4 ? 'one quarter (1/4)' : '1/' + np)}</span>` + (k ? `<span>Shaded: ${hv(st, 's', k + '/' + np, q)}</span>` : '') : ''));
    }
    f.view.addEventListener('click', e => { const t = e.target.closest && e.target.closest('[data-pc]'); if (!t) return; const i = +t.getAttribute('data-pc'); on[i] = !on[i]; st.rev = {}; draw(); });
    btn(f.btns, '+ part', () => { if (n < 16) { n++; st.rev = {}; draw(); } });
    btn(f.btns, '− part', () => { if (n > 1) { n--; st.rev = {}; draw(); } });
    const eb = btn(f.btns, equal ? 'Make unequal' : 'Make equal', () => { equal = !equal; eb.textContent = equal ? 'Make unequal' : 'Make equal'; st.rev = {}; draw(); });
    btn(f.btns, 'Shape', () => { const S = ['rectangle', 'square', 'circle', 'triangle']; shape = S[(S.indexOf(shape) + 1) % 4]; draw(); });
    btn(f.btns, 'Clear', () => { on.fill(false); draw(); });
    draw();
    return { st, draw, fields: [['shape', 'Shape', 'sel', [['rectangle', 'rectangle'], ['square', 'square'], ['circle', 'circle'], ['triangle', 'triangle']]], ['parts', 'Parts'], ['equal', 'Equal parts', 'chk'], ['dir', 'Cuts', 'sel', [['vertical', 'up and down'], ['horizontal', 'across'], ['grid', 'rows and columns']]], ['shaded', 'Shaded']] };
  }

  /* ========== patternblocks ========== */
  const PB = (() => {
    const s = 60, h3 = Math.sqrt(3) / 2;
    const poly = (angles) => { const pts = [[0, 0]]; let a = 0; angles.forEach((t, i) => { if (i === angles.length - 1) return; const L1 = t[1]; a += t[0]; const p = pts[pts.length - 1]; pts.push([p[0] + L1 * Math.cos(a * Math.PI / 180), p[1] - L1 * Math.sin(a * Math.PI / 180)]); }); const cx = sum(pts.map(p => p[0])) / pts.length, cy = sum(pts.map(p => p[1])) / pts.length; return pts.map(p => [p[0] - cx, p[1] - cy]); };
    return {
      hexagon: { c: '#ffd23f', pts: poly([[0, s], [60, s], [60, s], [60, s], [60, s], [60, s]]) },
      trapezoid: { c: '#e63946', pts: poly([[0, 2 * s], [120, s], [60, s], [60, s]]) },
      rhombus: { c: '#2f6fbd', pts: poly([[0, s], [60, s], [120, s], [60, s]]) },
      triangle: { c: '#3a9d48', pts: poly([[0, s], [120, s], [120, s]]) },
      square: { c: '#ff9f1c', pts: poly([[0, s], [90, s], [90, s], [90, s]]) },
      thin: { c: '#e9d8b4', pts: poly([[0, s], [30, s], [150, s], [30, s]]) },
      h3,
    };
  })();
  function patternblocks(f, c, fresh) {
    const st = { rev: {} }, W = 900, H = 560, KINDS = ['hexagon', 'trapezoid', 'rhombus', 'triangle', 'square', 'thin'];
    let blocks = arr(c.blocks).map(b => typeof b === 'string' ? { shape: b } : b).filter(b => PB[b.shape]).map((b, i) => ({ shape: b.shape, x: nn(b.x, 200 + i * 90), y: nn(b.y, 300), rot: nn(b.rot, 0) }));
    let sel = -1;
    const ptsOf = b => PB[b.shape].pts.map(p => { const a = b.rot * Math.PI / 180; return [b.x + p[0] * Math.cos(a) - p[1] * Math.sin(a), b.y + p[0] * Math.sin(a) + p[1] * Math.cos(a)]; });
    const outline = c.outline ? (() => { const k = c.big ? 2 : 1, h3 = Math.sqrt(3) / 2; return c.outline === 'triangle' ? [[450, 330 - 120 * k * h3], [450 + 60 * k, 330], [450 - 60 * k, 330]] : c.outline === 'trapezoid' ? [[390, 340], [510, 340], [480, 340 - 60 * h3], [420, 340 - 60 * h3]].map(p => [450 + (p[0] - 450) * k, 340 + (p[1] - 340) * k]) : Array.from({ length: 6 }, (x, i) => [450 + 60 * k * Math.cos(i * Math.PI / 3), 320 + 60 * k * Math.sin(i * Math.PI / 3)]); })() : null;
    function draw() {
      let g = `<rect x="0" y="0" width="${W}" height="110" fill="#f3f3f3"/>`;
      KINDS.forEach((k, i) => { const b = { shape: k, x: 75 + i * 150, y: 55, rot: 0 }; g += `<g class="tk-sq" data-add="${k}"><polygon points="${P2(ptsOf(b).map(p => [b.x + (p[0] - b.x) * 0.7, b.y + (p[1] - b.y) * 0.7]))}" fill="${PB[k].c}" stroke="${INK}" stroke-width="3"/></g>`; });
      if (outline) g += `<polygon points="${P2(outline)}" fill="none" stroke="${GRAY}" stroke-width="4" stroke-dasharray="12 8"/>`;
      blocks.forEach((b, i) => { g += `<polygon class="t4-drag" data-i="${i}" points="${P2(ptsOf(b))}" fill="${PB[b.shape].c}" stroke="${i === sel ? BLUE : INK}" stroke-width="${i === sel ? 6 : 3}" stroke-linejoin="round"/>`; });
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      const cnt = {}; blocks.forEach(b => { cnt[b.shape] = (cnt[b.shape] || 0) + 1; });
      out(f, Object.keys(cnt).map(k => `<span>${k === 'thin' ? 'thin rhombus' : k}: ${cnt[k]}</span>`).join('') || '<span>Tap a block at the top to add it. Drag to move.</span>');
    }
    const snap = i => {
      const me = ptsOf(blocks[i]); let best = null, bd = 18;
      blocks.forEach((b, j) => { if (j === i) return; ptsOf(b).forEach(p => me.forEach(m => { const d = Math.hypot(p[0] - m[0], p[1] - m[1]); if (d < bd) { bd = d; best = [p[0] - m[0], p[1] - m[1]]; } })); });
      if (!best && outline) outline.forEach(p => me.forEach(m => { const d = Math.hypot(p[0] - m[0], p[1] - m[1]); if (d < bd) { bd = d; best = [p[0] - m[0], p[1] - m[1]]; } }));
      if (best) { blocks[i].x += best[0]; blocks[i].y += best[1]; }
    };
    drag(f.view, {
      down: t => { const a = t.closest && t.closest('[data-add]'); if (a) { blocks.push({ shape: a.getAttribute('data-add'), x: 450 + (blocks.length % 5) * 20, y: 330, rot: 0 }); sel = blocks.length - 1; draw(); return null; } const g = t.closest && t.closest('[data-i]'); if (!g) return null; const i = +g.getAttribute('data-i'); return { i, x0: blocks[i].x, y0: blocks[i].y }; },
      move: (p, s) => { const b = blocks[s.data.i]; b.x = clamp(s.data.x0 + p[0] - s.p0[0], 30, W - 30); b.y = clamp(s.data.y0 + p[1] - s.p0[1], 130, H - 30); sel = s.data.i; draw(); },
      up: (p, moved, s) => { sel = s.data.i; if (moved) snap(s.data.i); draw(); },
    });
    btn(f.btns, 'Turn ↻', () => { if (blocks[sel]) { blocks[sel].rot = (blocks[sel].rot + 30) % 360; draw(); } });
    btn(f.btns, 'Remove', () => { if (blocks[sel]) { blocks.splice(sel, 1); sel = -1; draw(); } });
    btn(f.btns, 'Clear', () => { blocks = []; sel = -1; draw(); });
    draw();
    return { st, draw, answers: false, fields: [['outline', 'Outline to fill', 'sel', [['', 'none'], ['hexagon', 'hexagon'], ['triangle', 'big triangle'], ['trapezoid', 'trapezoid']]]] };
  }

  /* ========== thermometer ========== */
  function thermometer(f, c, fresh) {
    const st = { rev: {} }, F = c.unit === 'F', W = 520, H = 640;
    const min = nn(c.min, F ? 0 : -10), max = nn(c.max, F ? 120 : 50), step = nn(c.step, F ? 10 : 10), minor = ni(c.minor, 5, 1, 10);
    let t = clamp(nn(isQ(c.temp) ? ans(c, 0, NaN) : c.temp, F ? 70 : 20), min, max);
    const t2 = c.to != null ? clamp(nn(c.to, t), min, max) : null, q = c.show !== true;
    const top = 40, bot = 520, yOf = v => bot - (bot - top) * (v - min) / (max - min), small = step / minor;
    function draw() {
      const cx = 200;
      let g = `<rect x="${cx - 22}" y="${top - 20}" width="44" height="${bot - top + 40}" rx="22" fill="#fff" stroke="${INK}" stroke-width="4"/>` + C(cx, bot + 50, 46, '#e63946') + `<rect x="${cx - 12}" y="${r1(yOf(t))}" width="24" height="${r1(bot + 30 - yOf(t))}" fill="#e63946"/>`;
      for (let v = min, k = 0; v <= max + 1e-9; v = rnum(v + small), k++) { const y = yOf(v), big = k % minor === 0; g += L(cx + 24, y, cx + (big ? 60 : 42), y, INK, big ? 3 : 1.5); if (big) g += T(cx + 70, y, fmt(v), 22, INK, 'start'); }
      if (t2 != null) g += L(cx - 60, yOf(t2), cx - 24, yOf(t2), BLUE, 4) + T(cx - 66, yOf(t2), 'to', 18, BLUE, 'end');
      g += `<rect class="t4-drag" data-lv="1" x="${cx - 40}" y="${r1(yOf(t) - 14)}" width="80" height="28" rx="8" fill="#000" fill-opacity="0"/>` + T(cx - 70, top, '°' + (F ? 'F' : 'C'), 26, GRAY);
      f.view.innerHTML = svgOpen(W, H) + `<rect x="${cx - 60}" y="${top - 20}" width="200" height="${bot - top + 40}" fill="transparent" data-lv="1"/>` + g + '</svg>';
      out(f, `<span>Temperature: ${hv(st, 't', fmt(rnum(t)) + '°' + (F ? 'F' : 'C'), q)}</span>` + (t2 != null ? `<span>Change to ${fmt(t2)}°: ${hq(st, 'd', (t2 >= t ? 'up ' : 'down ') + fmt(rnum(Math.abs(t2 - t))) + '°')}</span>` : ''));
    }
    drag(f.view, {
      down: tg => tg.closest && tg.closest('[data-lv]') ? {} : null,
      move: p => { t = clamp(rnum(Math.round((min + (bot - p[1]) / (bot - top) * (max - min)) / small) * small), min, max); st.rev = {}; draw(); },
    });
    btn(f.btns, '− ' + fmt(small) + '°', () => { t = clamp(rnum(t - small), min, max); st.rev = {}; draw(); });
    btn(f.btns, '+ ' + fmt(small) + '°', () => { t = clamp(rnum(t + small), min, max); st.rev = {}; draw(); });
    if (t2 != null) btn(f.btns, 'Go to ' + fmt(t2) + '°', () => { t = t2; draw(); });
    draw();
    return { st, draw, fields: [['temp', 'Temperature'], ['to', 'Changes to'], ['unit', 'Unit', 'sel', [['C', '°C'], ['F', '°F']]], ['min', 'From'], ['max', 'To'], ['step', 'Number every']] };
  }

  /* ========== areatiles: area and perimeter on a grid ========== */
  function areatiles(f, c, fresh) {
    const st = { rev: {} }, gc = ni(c.gridCols, 14, 4, 24), gr = ni(c.gridRows, 9, 3, 16), S = Math.min(56, Math.floor(860 / gc)), W = gc * S + 40, H = gr * S + 40;
    let on = {};
    if (arr(c.cells).length) arr(c.cells).forEach(p => { if (Array.isArray(p)) on[p[0] + ',' + p[1]] = true; });
    else { const cw = ni(c.cols != null ? c.cols : c.length, 5, 1, gc), rh = ni(c.rows != null ? c.rows : c.width, 3, 1, gr), ox = Math.floor((gc - cw) / 2), oy = Math.floor((gr - rh) / 2); for (let i = 0; i < cw; i++) for (let j = 0; j < rh; j++) on[(ox + i) + ',' + (oy + j)] = true; }
    let trace = c.trace === true;
    const unit = c.unit || '';
    const area = () => Object.keys(on).filter(k => on[k]).length;
    const perim = () => { let p = 0; Object.keys(on).filter(k => on[k]).forEach(k => { const [x, y] = k.split(',').map(Number); [[1, 0], [-1, 0], [0, 1], [0, -1]].forEach(d => { if (!on[(x + d[0]) + ',' + (y + d[1])]) p++; }); }); return p; };
    function draw() {
      let g = '';
      for (let i = 0; i < gc; i++) for (let j = 0; j < gr; j++) { const k = i + ',' + j; g += `<rect class="tk-sq" data-t="${k}" x="${20 + i * S}" y="${20 + j * S}" width="${S}" height="${S}" fill="${on[k] ? '#a8d5a2' : '#fff'}" stroke="${on[k] ? INK : '#c3cad3'}" stroke-width="${on[k] ? 2 : 1}"/>`; }
      if (trace) {
        // walk the boundary clockwise so the unit edges are numbered in order
        const E = {}, key = (x, y) => x + ',' + y;
        Object.keys(on).filter(k => on[k]).forEach(k => { const [x, y] = k.split(',').map(Number);
          if (!on[key(x, y - 1)]) (E[key(x, y)] = E[key(x, y)] || []).push([x + 1, y, 0, -1]);
          if (!on[key(x + 1, y)]) (E[key(x + 1, y)] = E[key(x + 1, y)] || []).push([x + 1, y + 1, 1, 0]);
          if (!on[key(x, y + 1)]) (E[key(x + 1, y + 1)] = E[key(x + 1, y + 1)] || []).push([x, y + 1, 0, 1]);
          if (!on[key(x - 1, y)]) (E[key(x, y + 1)] = E[key(x, y + 1)] || []).push([x, y, -1, 0]); });
        let n = 0;
        const starts = () => Object.keys(E).filter(k => E[k].length).sort((p, q) => { const [ax, ay] = p.split(',').map(Number), [bx, by] = q.split(',').map(Number); return ay - by || ax - bx; });
        for (let st0 = starts(); st0.length; st0 = starts()) {
          let cur = st0[0];
          while (E[cur] && E[cur].length) {
            const [ex, ey, nx, ny] = E[cur].shift(), [sx, sy] = cur.split(',').map(Number), X1 = 20 + sx * S, Y1 = 20 + sy * S, X2 = 20 + ex * S, Y2 = 20 + ey * S;
            n++; g += L(X1, Y1, X2, Y2, RED, 6) + T((X1 + X2) / 2 + nx * 14, (Y1 + Y2) / 2 + ny * 14, n, 14, RED);
            cur = key(ex, ey);
          }
        }
      }
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      const u = unit ? ' ' + unit : ' units';
      out(f, `<span>Area: ${hq(st, 'a', area() + (unit ? ' square ' + unit : ' square units'))}</span><span>Perimeter: ${hq(st, 'p', perim() + u)}</span>`);
    }
    drag(f.view, {
      down: t => { const r = t.closest && t.closest('[data-t]'); if (!r) return null; const k = r.getAttribute('data-t'); const paint = !on[k]; on[k] = paint; st.rev = {}; draw(); return { paint }; },
      move: (p, s) => { const i = Math.floor((p[0] - 20) / S), j = Math.floor((p[1] - 20) / S); if (i >= 0 && j >= 0 && i < gc && j < gr && !!on[i + ',' + j] !== s.data.paint) { on[i + ',' + j] = s.data.paint; draw(); } },
    });
    const tb = btn(f.btns, trace ? 'Hide perimeter' : 'Trace perimeter', () => { trace = !trace; tb.textContent = trace ? 'Hide perimeter' : 'Trace perimeter'; draw(); });
    btn(f.btns, 'Clear', () => { on = {}; draw(); });
    draw();
    return { st, draw, fields: [['cols', 'Length (squares)'], ['rows', 'Width (squares)'], ['unit', 'Unit (cm, m)', 'text']] };
  }

  /* ========== timeline: time number line (elapsed time) ========== */
  function parseTime(s) {
    const m = String(s == null ? '' : s).trim().toLowerCase().match(/^(\d{1,2})(?::(\d{2}))?\s*(am|pm|a\.m\.|p\.m\.)?$/); if (!m) return NaN;
    let h = +m[1]; const mi = +(m[2] || 0), ap = m[3] ? m[3][0] : null;
    if (ap === 'p' && h < 12) h += 12; if (ap === 'a' && h === 12) h = 0;
    return h * 60 + mi;
  }
  const tFmt = (t, ampm) => { t = ((t % 1440) + 1440) % 1440; const h = Math.floor(t / 60), m = t % 60, h12 = h % 12 || 12; return h12 + ':' + String(m).padStart(2, '0') + (ampm ? (h < 12 ? ' a.m.' : ' p.m.') : ''); };
  const durFmt = m => { const h = Math.floor(m / 60), mm = m % 60; return (h ? h + (h === 1 ? ' hour' : ' hours') : '') + (h && mm ? ' ' : '') + (mm || !h ? mm + (mm === 1 ? ' minute' : ' minutes') : ''); };
  function timeline(f, c, fresh) {
    const st = { rev: {} }, W = 900, ampm = /[ap]\.?m/i.test(String(c.start) + String(c.end));
    let a = parseTime(c.start), b = parseTime(c.end);
    if (!fin(a)) a = parseTime('9:15'); if (!fin(b)) b = fin(num(c.minutes)) ? a + num(c.minutes) : parseTime('10:40'); if (b < a) b += 1440;
    let jumps = arr(c.jumps).map(x => ni(x, 0)).filter(x => x > 0);
    if (!jumps.length) { let t = a; if (t % 60 && Math.ceil(t / 60) * 60 <= b) { jumps.push(Math.ceil(t / 60) * 60 - t); t = Math.ceil(t / 60) * 60; } while (t + 60 <= b) { jumps.push(60); t += 60; } if (b > t) jumps.push(b - t); }
    const total = sum(jumps), x0 = 60, x1 = W - 60, X = t => x0 + (x1 - x0) * (t - a) / (total || 1);
    const qEnd = isQ(c.end), qStart = isQ(c.start);
    let k = c.show === true ? jumps.length : 0;
    function draw() {
      let g = L(x0 - 20, 200, x1 + 20, 200, INK, 4), t = a;
      g += L(X(a), 184, X(a), 216, INK, 3) + qbox(st, 'st', X(a), 246, tFmt(a, ampm), qStart, 22);
      jumps.forEach((j, i) => {
        const t2 = t + j, xa = X(t), xb = X(t2), mid = (xa + xb) / 2;
        g += L(xb, 184, xb, 216, INK, 3) + qbox(st, 'tm' + i, xb, 246 + (i % 2 && xb - xa < 110 ? 40 : 0), tFmt(t2, ampm), i === jumps.length - 1 ? qEnd : i >= k, 22);
        if (i < k || st.all) g += `<path d="M${r1(xa)} 190Q${r1(mid)} ${r1(190 - Math.min(150, (xb - xa) * 0.7 + 30))} ${r1(xb)} 190" fill="none" stroke="${BLUE}" stroke-width="4"/>` + T(mid, r1(178 - Math.min(150, (xb - xa) * 0.7 + 30) / 2), '+' + durFmt(j).replace(' minutes', ' min').replace(' minute', ' min'), 18, BLUE);
        t = t2;
      });
      f.view.innerHTML = svgOpen(W, 300) + g + '</svg>';
      out(f, `<span>From ${qStart ? '?' : tFmt(a, ampm)} to ${qEnd ? '?' : tFmt(b, ampm)}</span><span>Time taken: ${hq(st, 'tot', durFmt(total))}</span>`);
    }
    btn(f.btns, 'Next jump ▶', () => { if (k < jumps.length) { k++; draw(); } });
    btn(f.btns, 'Hide jumps', () => { k = 0; st.rev = {}; st.all = false; draw(); });
    draw();
    return { st, draw, fields: [['start', 'Start (9:15)', 'text'], ['end', 'End (10:40)', 'text'], ['jumps', 'Jumps (minutes)', 'list']] };
  }

  /* ========== calendar ========== */
  const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  const DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  function calendar(f, c, fresh) {
    const st = { rev: {} }, W = 900, now = new Date();
    let m = fin(num(c.month)) ? ni(c.month, 1, 1, 12) - 1 : MONTHS.findIndex(x => x.toLowerCase().startsWith(String(c.month || '').toLowerCase().slice(0, 3)) && c.month);
    if (m < 0) m = now.getMonth();
    let y = ni(c.year, now.getFullYear(), 1900, 2100);
    const ws = DAYS.findIndex(d => d.toLowerCase().startsWith(String(c.weekStart || 'sunday').toLowerCase().slice(0, 3)));
    let marks = {}; arr(c.mark).forEach(d => { marks[ni(d, 0)] = true; });
    const from = c.from != null ? ni(c.from, 1) : null, to = c.to != null ? ni(c.to, 1) : null;
    function draw() {
      const first = new Date(y, m, 1).getDay(), nd = new Date(y, m + 1, 0).getDate(), off = (first - ws + 7) % 7, rows = Math.ceil((off + nd) / 7), cw = 120, ch = 70, x0 = (W - 7 * cw) / 2, H = 120 + rows * ch + 10;
      let g = T(W / 2, 30, MONTHS[m] + ' ' + y, 32);
      for (let i = 0; i < 7; i++) g += R(x0 + i * cw, 60, cw, 50, '#e6f0fb') + T(x0 + i * cw + cw / 2, 85, DAYS[(i + ws) % 7].slice(0, 3), 22);
      for (let d = 1; d <= nd; d++) {
        const p = off + d - 1, x = x0 + (p % 7) * cw, yy = 110 + Math.floor(p / 7) * ch, inR = from != null && to != null && d >= Math.min(from, to) && d <= Math.max(from, to);
        g += `<g class="tk-sq" data-d="${d}">${R(x, yy, cw, ch, inR ? '#fff3c4' : '#fff')}${T(x + cw / 2, yy + ch / 2, d, 28)}${marks[d] ? `<circle cx="${x + cw / 2}" cy="${yy + ch / 2}" r="26" fill="none" stroke="${RED}" stroke-width="4"/>` : ''}</g>`;
      }
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      const md = Object.keys(marks).filter(k => marks[k]).map(Number).sort((a, b) => a - b);
      out(f, (from != null && to != null ? `<span>From ${MONTHS[m].slice(0, 3)} ${from} to ${MONTHS[m].slice(0, 3)} ${to}: ${hq(st, 'n', Math.abs(to - from) + ' days')}</span>` : '') + md.slice(0, 3).map(d => `<span>${MONTHS[m].slice(0, 3)} ${d} is a ${hq(st, 'w' + d, DAYS[new Date(y, m, d).getDay()])}</span>`).join('') + `<span>Days in ${MONTHS[m]}: ${hq(st, 'nd', nd)}</span>`);
    }
    f.view.addEventListener('click', e => { const t = e.target.closest && e.target.closest('[data-d]'); if (!t) return; const d = +t.getAttribute('data-d'); marks[d] = !marks[d]; draw(); });
    btn(f.btns, '◀ Month', () => { m--; if (m < 0) { m = 11; y--; } marks = {}; st.rev = {}; draw(); });
    btn(f.btns, 'Month ▶', () => { m++; if (m > 11) { m = 0; y++; } marks = {}; st.rev = {}; draw(); });
    btn(f.btns, 'Clear circles', () => { marks = {}; draw(); });
    draw();
    return { st, draw, fields: [['month', 'Month (1 to 12)'], ['year', 'Year'], ['mark', 'Circle days', 'list'], ['from', 'Count from day'], ['to', 'to day']] };
  }

  /* ========== nets: fold and unfold nets of 3D shapes ========== */
  const CUBE_NETS = [
    [[0, 0], [0, 1], [1, 1], [2, 1], [3, 1], [0, 2]], [[0, 0], [0, 1], [1, 1], [2, 1], [3, 1], [1, 2]], [[0, 0], [0, 1], [1, 1], [2, 1], [3, 1], [2, 2]], [[0, 0], [0, 1], [1, 1], [2, 1], [3, 1], [3, 2]],
    [[1, 0], [0, 1], [1, 1], [2, 1], [3, 1], [1, 2]], [[1, 0], [0, 1], [1, 1], [2, 1], [3, 1], [2, 2]],
    [[0, 0], [1, 0], [1, 1], [2, 1], [3, 1], [1, 2]], [[0, 0], [1, 0], [1, 1], [2, 1], [3, 1], [2, 2]], [[0, 0], [1, 0], [1, 1], [2, 1], [3, 1], [3, 2]],
    [[0, 0], [1, 0], [1, 1], [2, 1], [2, 2], [3, 2]], [[0, 0], [1, 0], [2, 0], [2, 1], [3, 1], [4, 1]],
  ];
  const NOT_NETS = [[[0, 0], [1, 0], [2, 0], [3, 0], [4, 0], [5, 0]], [[0, 0], [1, 0], [2, 0], [0, 1], [1, 1], [2, 1]], [[0, 0], [1, 0], [2, 0], [3, 0], [0, 1], [3, 1]]];
  // faces: {pts: [[x, y]], parent, hinge: [a, b], ang (degrees)}
  function netFaces(c) {
    const shape = String(c.shape || 'cube').toLowerCase(), F = [];
    const tri = (a, b, apexFn) => [a, b, apexFn(a, b)];
    if (shape === 'cube') {
      const bad = c.valid === false || c.net === 'not';
      const cells = (bad ? NOT_NETS[ni(c.variant, 0, 0, NOT_NETS.length - 1)] : CUBE_NETS[ni(c.net, 4, 0, 10)]), s = 100;
      const seen = [0], par = { 0: -1 };
      for (let q = 0; q < seen.length; q++) { const i = seen[q]; cells.forEach((cc, j) => { if (par[j] === undefined && Math.abs(cc[0] - cells[i][0]) + Math.abs(cc[1] - cells[i][1]) === 1) { par[j] = i; seen.push(j); } }); }
      seen.forEach(i => {
        const [x, y] = cells[i], pts = [[x * s, y * s], [x * s + s, y * s], [x * s + s, y * s + s], [x * s, y * s + s]];
        let hinge = null; const p = par[i];
        if (p >= 0) { const [px, py] = cells[p]; hinge = px < x ? [[x * s, y * s], [x * s, y * s + s]] : px > x ? [[x * s + s, y * s], [x * s + s, y * s + s]] : py < y ? [[x * s, y * s], [x * s + s, y * s]] : [[x * s, y * s + s], [x * s + s, y * s + s]]; }
        F.push({ pts, parent: p >= 0 ? seen.indexOf(p) : -1, hinge, ang: 90 });
      });
      return { F, faces: 6, edges: 12, verts: 8, fold: true, bad };
    }
    if (shape === 'cuboid' || shape === 'rectangular prism') {
      const l = nn(c.l, 3) * 50, w = nn(c.w, 2) * 50, h = nn(c.h, 1.5) * 50, x0 = h, y0 = w + h;
      const base = [[x0, y0], [x0 + l, y0], [x0 + l, y0 + w], [x0, y0 + w]];
      F.push({ pts: base, parent: -1 });
      F.push({ pts: [[x0, y0 - h], [x0 + l, y0 - h], [x0 + l, y0], [x0, y0]], parent: 0, hinge: [[x0, y0], [x0 + l, y0]], ang: 90 });
      F.push({ pts: [[x0, y0 - h - w], [x0 + l, y0 - h - w], [x0 + l, y0 - h], [x0, y0 - h]], parent: 1, hinge: [[x0, y0 - h], [x0 + l, y0 - h]], ang: 90 });
      F.push({ pts: [[x0, y0 + w], [x0 + l, y0 + w], [x0 + l, y0 + w + h], [x0, y0 + w + h]], parent: 0, hinge: [[x0, y0 + w], [x0 + l, y0 + w]], ang: 90 });
      F.push({ pts: [[x0 - h, y0], [x0, y0], [x0, y0 + w], [x0 - h, y0 + w]], parent: 0, hinge: [[x0, y0], [x0, y0 + w]], ang: 90 });
      F.push({ pts: [[x0 + l, y0], [x0 + l + h, y0], [x0 + l + h, y0 + w], [x0 + l, y0 + w]], parent: 0, hinge: [[x0 + l, y0], [x0 + l, y0 + w]], ang: 90 });
      return { F, faces: 6, edges: 12, verts: 8, fold: true };
    }
    if (shape === 'square pyramid' || shape === 'pyramid' || shape === 'square-based pyramid') {
      const s = 160, hp = 130, sl = Math.hypot(hp, s / 2), ang = 180 - Math.atan2(hp, s / 2) * 180 / Math.PI, x0 = sl, y0 = sl;
      const B = [[x0, y0], [x0 + s, y0], [x0 + s, y0 + s], [x0, y0 + s]];
      F.push({ pts: B, parent: -1 });
      for (let i = 0; i < 4; i++) { const a = B[i], b = B[(i + 1) % 4], mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2, nx = (b[1] - a[1]) / s, ny = -(b[0] - a[0]) / s; F.push({ pts: [a, b, [mx + nx * sl, my + ny * sl]], parent: 0, hinge: [a, b], ang }); }
      return { F, faces: 5, edges: 8, verts: 5, fold: true };
    }
    if (shape === 'triangular pyramid' || shape === 'tetrahedron') {
      const s = 180, h = s * Math.sqrt(3) / 2, A = [s, 0 + h], Bp = [2 * s, h], Cp = [1.5 * s, 2 * h];
      const base = [A, Bp, Cp]; F.push({ pts: base, parent: -1 });
      const ang = 180 - Math.acos(1 / 3) * 180 / Math.PI;
      for (let i = 0; i < 3; i++) { const a = base[i], b = base[(i + 1) % 3], o = base[(i + 2) % 3]; F.push({ pts: [a, b, [a[0] + b[0] - o[0], a[1] + b[1] - o[1]]], parent: 0, hinge: [a, b], ang }); }
      return { F, faces: 4, edges: 6, verts: 4, fold: true };
    }
    if (shape === 'triangular prism') {
      const s = 120, l = 200, th = s * Math.sqrt(3) / 2, x0 = 20, y0 = th + 10;
      for (let i = 0; i < 3; i++) F.push({ pts: [[x0 + i * s, y0], [x0 + (i + 1) * s, y0], [x0 + (i + 1) * s, y0 + l], [x0 + i * s, y0 + l]], parent: i === 1 ? -1 : 0, hinge: i === 0 ? [[x0 + s, y0], [x0 + s, y0 + l]] : i === 2 ? [[x0 + 2 * s, y0], [x0 + 2 * s, y0 + l]] : null, ang: 120 });
      F.unshift(F.splice(1, 1)[0]);
      F[1].parent = 0; F[2].parent = 0;
      F.push({ pts: [[x0 + s, y0], [x0 + 2 * s, y0], [x0 + 1.5 * s, y0 - th]], parent: 0, hinge: [[x0 + s, y0], [x0 + 2 * s, y0]], ang: 90 });
      F.push({ pts: [[x0 + s, y0 + l], [x0 + 2 * s, y0 + l], [x0 + 1.5 * s, y0 + l + th]], parent: 0, hinge: [[x0 + s, y0 + l], [x0 + 2 * s, y0 + l]], ang: 90 });
      return { F, faces: 5, edges: 9, verts: 6, fold: true };
    }
    void tri;
    return { F: [], flat: shape.includes('cone') ? 'cone' : 'cylinder', faces: shape.includes('cone') ? 2 : 3, edges: shape.includes('cone') ? 1 : 2, verts: shape.includes('cone') ? 1 : 0, fold: false };
  }
  const M3 = {
    id: () => ({ R: [[1, 0, 0], [0, 1, 0], [0, 0, 1]], t: [0, 0, 0] }),
    mul: (A, B) => ({ R: A.R.map(r => [0, 1, 2].map(j => r[0] * B.R[0][j] + r[1] * B.R[1][j] + r[2] * B.R[2][j])), t: A.R.map((r, i) => r[0] * B.t[0] + r[1] * B.t[1] + r[2] * B.t[2] + A.t[i]) }),
    ap: (M, p) => M.R.map((r, i) => r[0] * p[0] + r[1] * p[1] + r[2] * p[2] + M.t[i]),
    rot: (a, b, ang) => {
      const u = [b[0] - a[0], b[1] - a[1], 0], L1 = Math.hypot(u[0], u[1]) || 1; u[0] /= L1; u[1] /= L1;
      const cs = Math.cos(ang), sn = Math.sin(ang), [x, y, z] = u, k = 1 - cs;
      const R = [[cs + x * x * k, x * y * k - z * sn, x * z * k + y * sn], [y * x * k + z * sn, cs + y * y * k, y * z * k - x * sn], [z * x * k - y * sn, z * y * k + x * sn, cs + z * z * k]];
      const A = [a[0], a[1], 0], RA = R.map(r => r[0] * A[0] + r[1] * A[1] + r[2] * A[2]);
      return { R, t: [A[0] - RA[0], A[1] - RA[1], A[2] - RA[2]] };
    },
  };
  function nets(f, c, fresh) {
    const st = { rev: {} }, W = 900, H = 560, net = netFaces(c);
    let t = c.folded ? 1 : 0, yaw = -0.5, pitch = 0.55, anim = null;
    const FC = ['#9fd3f0', '#ffd23f', '#a8d5a2', '#f4b6a6', '#c9b3f0', '#ffb3c6', '#d9c7a7'];
    // the sign of each fold so the face goes up (towards +z) in its parent's frame
    net.F.forEach(fc => { if (!fc.hinge) return; const cx = sum(fc.pts.map(p => p[0])) / fc.pts.length, cy = sum(fc.pts.map(p => p[1])) / fc.pts.length; const z = M3.ap(M3.rot(fc.hinge[0], fc.hinge[1], 0.5), [cx, cy, 0])[2]; fc.sg = z > 0 ? 1 : -1; });
    function world() {
      const Ms = [];
      net.F.forEach((fc, i) => { Ms[i] = fc.parent < 0 ? M3.id() : M3.mul(Ms[fc.parent], M3.rot(fc.hinge[0], fc.hinge[1], fc.sg * fc.ang * t * Math.PI / 180)); });
      return net.F.map((fc, i) => fc.pts.map(p => M3.ap(Ms[i], [p[0], p[1], 0])));
    }
    function draw() {
      let g = '';
      if (!net.fold) {
        if (net.flat === 'cylinder') g = R(250, 160, 400, 240, FC[0]) + C(450, 95, 65, FC[1]) + C(450, 465, 65, FC[1]);
        else g = `<path d="M450 60L${450 - 230 * Math.sin(1.1)} ${60 + 230 * Math.cos(1.1)}A230 230 0 0 0 ${450 + 230 * Math.sin(1.1)} ${60 + 230 * Math.cos(1.1)}Z" fill="${FC[0]}" stroke="${INK}" stroke-width="3"/>` + C(450, 60 + 230 + 70, 70, FC[1]);
        f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      } else {
        const P = world(), all = [].concat(...P), cx = sum(all.map(p => p[0])) / all.length, cy = sum(all.map(p => p[1])) / all.length, cz = sum(all.map(p => p[2])) / all.length;
        const span = Math.max(...all.map(p => Math.hypot(p[0] - cx, p[1] - cy, p[2] - cz))) || 1, k = Math.min(1.6, 250 / span);
        const view = p => { let x = p[0] - cx, y = p[1] - cy, z = p[2] - cz; const x1 = x * Math.cos(yaw) - z * Math.sin(yaw), z1 = x * Math.sin(yaw) + z * Math.cos(yaw); const y1 = y * Math.cos(pitch) - z1 * Math.sin(pitch), z2 = y * Math.sin(pitch) + z1 * Math.cos(pitch); return [W / 2 + x1 * k, H / 2 + y1 * k, z2]; };
        const polys = P.map((pts, i) => { const v = pts.map(view), z = sum(v.map(p => p[2])) / v.length; const a = v[0], b = v[1], d = v[2], nz = (b[0] - a[0]) * (d[1] - a[1]) - (b[1] - a[1]) * (d[0] - a[0]); return { i, v, z, light: Math.min(1, 0.55 + 0.45 * Math.abs(nz) / (Math.hypot(b[0] - a[0], b[1] - a[1]) * Math.hypot(d[0] - a[0], d[1] - a[1]) || 1)) }; });
        polys.sort((p, q) => q.z - p.z);
        polys.forEach(p => { g += `<polygon points="${P2(p.v)}" fill="${FC[p.i % FC.length]}" fill-opacity="${t > 0.02 ? 0.88 : 1}" stroke="${INK}" stroke-width="3" stroke-linejoin="round" style="filter:brightness(${r1(p.light * 100) / 100})"/>`; });
        f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      }
      out(f, `<span>Faces: ${hq(st, 'f', net.faces)}</span>` + (String(c.shape || 'cube') === 'cube' ? `<span>Does it fold into a cube? ${hq(st, 'ok', net.bad ? 'no' : 'yes')}</span>` : `<span>Shape: ${hq(st, 's', String(c.shape || 'cube'))}</span>`));
    }
    const animate = to => { clearInterval(anim); anim = setInterval(() => { t += (to > t ? 1 : -1) * 0.05; if ((to - t) * (to > 0.5 ? 1 : -1) <= 0) { t = to; clearInterval(anim); } draw(); }, 40); };
    if (net.fold) {
      drag(f.view, { down: () => ({ y0: yaw, p0: pitch }), move: (p, s) => { yaw = s.data.y0 + (p[0] - s.p0[0]) / 150; pitch = clamp(s.data.p0 + (p[1] - s.p0[1]) / 150, -1.4, 1.4); draw(); } });
      btn(f.btns, 'Fold', () => animate(1));
      btn(f.btns, 'Unfold', () => animate(0));
      const rg = document.createElement('input'); rg.type = 'range'; rg.min = 0; rg.max = 100; rg.value = t * 100; rg.className = 't4-range';
      rg.addEventListener('input', () => { clearInterval(anim); t = rg.value / 100; draw(); }); f.btns.appendChild(rg);
      btn(f.btns, 'Flat view', () => { yaw = 0; pitch = 0; draw(); });
    }
    draw();
    return { st, draw, fields: [['shape', 'Shape', 'sel', [['cube', 'cube'], ['cuboid', 'rectangular prism'], ['square pyramid', 'square pyramid'], ['triangular prism', 'triangular prism'], ['triangular pyramid', 'triangular pyramid'], ['cylinder', 'cylinder'], ['cone', 'cone']]], ['net', 'Cube net (0 to 10)'], ['valid', 'A real net', 'chk']] };
  }

  /* ========== geoboard ========== */
  function geoboard(f, c, fresh) {
    const st = { rev: {} }, n = ni(c.pegs, 5, 3, 11), S = Math.min(90, Math.floor(560 / (n - 1))), W = (n - 1) * S + 80, H = W;
    const toPt = p => Array.isArray(p) ? [ni(p[0], 0, 0, n - 1), ni(p[1], 0, 0, n - 1)] : null;
    let bands = (arr(c.bands).length ? c.bands : (arr(c.shape).length ? [c.shape] : [])).map(b => ({ pts: arr(b).map(toPt).filter(Boolean), closed: true }));
    if (!bands.length || bands[bands.length - 1].closed) bands.push({ pts: [], closed: false });
    const BC = ['#e63946', '#2f6fbd', '#3a9d48', '#9b5de5', '#ff9f1c'];
    const X = i => 40 + i * S, Y = j => 40 + (n - 1 - j) * S;
    function draw() {
      let g = `<rect x="4" y="4" width="${W - 8}" height="${H - 8}" rx="16" fill="#f3efe2" stroke="#c9bf9f" stroke-width="3"/>`;
      bands.forEach((b, bi) => { if (b.pts.length > 1) g += `<${b.closed ? 'polygon' : 'polyline'} points="${P2(b.pts.map(p => [X(p[0]), Y(p[1])]))}" fill="${b.closed ? BC[bi % 5] : 'none'}" fill-opacity=".18" stroke="${BC[bi % 5]}" stroke-width="6" stroke-linejoin="round"/>`; });
      for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) g += `<circle class="tk-sq" data-pg="${i},${j}" cx="${X(i)}" cy="${Y(j)}" r="12" fill="#9aa3ad" stroke="${INK}" stroke-width="2"/>`;
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      const b = bands.filter(x => x.pts.length > 2).pop();
      if (!b) { out(f, '<span>Tap pegs to stretch a band. Tap the first peg to close it.</span>'); return; }
      const P = b.pts, A = Math.abs(sum(P.map((p, i) => p[0] * P[(i + 1) % P.length][1] - P[(i + 1) % P.length][0] * p[1]))) / 2;
      out(f, `<span>Sides: ${hq(st, 's', P.length)}</span><span>Vertices: ${hq(st, 'v', P.length)}</span>` + (b.closed ? `<span>Area: ${hq(st, 'a', fmt(A) + ' square units')}</span>` : ''));
    }
    f.view.addEventListener('click', e => {
      const t = e.target.closest && e.target.closest('[data-pg]'); if (!t) return;
      const p = t.getAttribute('data-pg').split(',').map(Number), b = bands[bands.length - 1];
      if (b.pts.length > 2 && p[0] === b.pts[0][0] && p[1] === b.pts[0][1]) { b.closed = true; bands.push({ pts: [], closed: false }); }
      else if (!b.pts.some(q => q[0] === p[0] && q[1] === p[1])) b.pts.push(p);
      st.rev = {}; draw();
    });
    btn(f.btns, 'Close the band', () => { const b = bands[bands.length - 1]; if (b.pts.length > 2) { b.closed = true; bands.push({ pts: [], closed: false }); draw(); } });
    btn(f.btns, 'Undo', () => { let b = bands[bands.length - 1]; if (!b.pts.length && bands.length > 1) { bands.pop(); b = bands[bands.length - 1]; b.closed = false; } else b.pts.pop(); draw(); });
    btn(f.btns, 'Clear', () => { bands = [{ pts: [], closed: false }]; st.rev = {}; draw(); });
    draw();
    return { st, draw, fields: [['pegs', 'Pegs in a row']] };
  }

  /* ========== symmetry: mirror line on a grid ========== */
  function symmetry(f, c, fresh) {
    const st = { rev: {} }, cols = ni(c.cols, 10, 2, 20), rows = ni(c.rows, 8, 2, 16), horiz = c.line === 'horizontal';
    const S = Math.min(54, Math.floor(800 / cols)), W = cols * S + 40, H = rows * S + 40;
    const given = {}; (arr(c.cells).length ? arr(c.cells) : [[3, 1], [4, 1], [4, 2], [2, 3], [3, 3], [4, 3], [4, 4], [3, 5], [4, 6]]).forEach(p => { if (Array.isArray(p)) given[p[0] + ',' + p[1]] = true; });
    let mine = {}, reflect = false, checked = false;
    const mirror = k => { const [x, y] = k.split(',').map(Number); return horiz ? x + ',' + (rows - 1 - y) : (cols - 1 - x) + ',' + y; };
    const want = {}; Object.keys(given).forEach(k => { want[mirror(k)] = true; });
    function draw() {
      let g = '';
      for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) {
        const k = i + ',' + j, isG = given[k], isM = mine[k], isW = want[k];
        let fill = isG ? '#2f6fbd' : isM ? '#9fd3f0' : '#fff', stroke = '#c3cad3', sw = 1;
        if (reflect && isW && !isM && !isG) fill = '#d6f0d0';
        if (checked && isM) { stroke = isW ? GREEN : RED; sw = 4; }
        g += `<rect class="tk-sq" data-c="${k}" x="${20 + i * S}" y="${20 + j * S}" width="${S}" height="${S}" fill="${fill}" stroke="${stroke}" stroke-width="${sw}"/>`;
      }
      g += horiz ? L(10, 20 + rows * S / 2, W - 10, 20 + rows * S / 2, RED, 5, 'stroke-dasharray="14 8"') : L(20 + cols * S / 2, 10, 20 + cols * S / 2, H - 10, RED, 5, 'stroke-dasharray="14 8"');
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      const right = Object.keys(want).every(k => mine[k] || given[k]) && Object.keys(mine).filter(k => mine[k]).every(k => want[k]);
      out(f, checked ? `<span style="color:${right ? GREEN : RED}">${right ? 'Symmetric!' : 'Not yet: look at the red squares.'}</span>` : '<span>Color the squares to make the other half.</span>');
    }
    f.view.addEventListener('click', e => { const t = e.target.closest && e.target.closest('[data-c]'); if (!t) return; const k = t.getAttribute('data-c'); if (given[k]) return; mine[k] = !mine[k]; checked = false; draw(); });
    btn(f.btns, 'Check', () => { checked = !checked; draw(); });
    btn(f.btns, 'Show reflection', () => { reflect = !reflect; draw(); });
    btn(f.btns, 'Clear', () => { mine = {}; checked = false; reflect = false; draw(); });
    draw();
    return { st, draw, answers: false, fields: [['line', 'Mirror line', 'sel', [['vertical', 'up and down'], ['horizontal', 'across']]], ['cols', 'Columns'], ['rows', 'Rows']] };
  }

  /* ---------- data rows: [["cats", 4], ...], {cats: 4}, or [{label, value}] ---------- */
  function dataRows(v, def) {
    let r = [];
    if (Array.isArray(v)) r = v.map((x, i) => Array.isArray(x) ? [String(x[0]), x[1]] : x && typeof x === 'object' ? [String(x.label != null ? x.label : x.name || 'Item ' + (i + 1)), x.value != null ? x.value : x.count] : ['Item ' + (i + 1), x]);
    else if (v && typeof v === 'object') r = Object.keys(v).map(k => [k, v[k]]);
    return r.length ? r.slice(0, 12) : def;
  }
  const rowQ = (rows, c) => { let qi = 0; return rows.map(r => { const q = isQ(r[1]); return { label: r[0], q, v: q ? num(ans(c, qi++, NaN)) : num(r[1]) }; }); };

  /* ========== tally chart ========== */
  function tally(f, c, fresh) {
    const st = { rev: {} }, W = 900;
    const rows = rowQ(dataRows(c.rows || c.data, [['cats', 7], ['dogs', 4], ['fish', 12]]), c);
    if (c.build) rows.forEach(r => { r.v = 0; r.q = false; });
    let take = false;
    const hide = c.hide !== false;
    function marks(n, x, y) {
      let g = '';
      for (let i = 0; i < n; i++) { const grp = Math.floor(i / 5), k = i % 5, gx = x + grp * 90; if (k < 4) g += L(gx + k * 16, y - 22, gx + k * 16, y + 22, INK, 4); else g += L(gx - 8, y + 16, gx + 56, y - 16, INK, 4); }
      return g;
    }
    function draw() {
      const rh = 70, H = 80 + rows.length * rh, cl = 200, cm = 520, cn = 140, x0 = 20;
      let g = R(x0, 10, cl, 60, '#e6f0fb') + R(x0 + cl, 10, cm, 60, '#e6f0fb') + R(x0 + cl + cm, 10, cn, 60, '#e6f0fb') + T(x0 + cl / 2, 40, c.labelHead || 'Item', 24) + T(x0 + cl + cm / 2, 40, 'Tally', 24) + T(x0 + cl + cm + cn / 2, 40, 'Total', 24);
      rows.forEach((r, i) => { const y = 70 + i * rh; g += `<g class="tk-sq" data-r="${i}">` + R(x0, y, cl, rh, '#fff') + R(x0 + cl, y, cm, rh, '#fff') + T(x0 + cl / 2, y + rh / 2, r.label, fitSize(r.label, cl, 24)) + (r.q && !shown(st, 't' + i) ? '' : marks(fin(r.v) ? r.v : 0, x0 + cl + 24, y + rh / 2)) + '</g>' + R(x0 + cl + cm, y, cn, rh, '#fff') + qbox(st, 'n' + i, x0 + cl + cm + cn / 2, y + rh / 2, fin(r.v) ? r.v : '?', hide || r.q, 26); });
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      out(f, `<span>Total of all: ${hq(st, 'all', sum(rows.map(r => fin(r.v) ? r.v : 0)))}</span>`);
    }
    f.view.addEventListener('click', e => { const t = e.target.closest && e.target.closest('[data-r]'); if (!t) return; const r = rows[+t.getAttribute('data-r')]; r.v = Math.max(0, (fin(r.v) ? r.v : 0) + (take ? -1 : 1)); r.q = false; st.rev = {}; draw(); });
    const tb = btn(f.btns, 'Tap a row: add a mark', () => { take = !take; tb.textContent = take ? 'Tap a row: take a mark away' : 'Tap a row: add a mark'; });
    btn(f.btns, 'All to 0', () => { rows.forEach(r => { r.v = 0; r.q = false; }); draw(); });
    draw();
    return { st, draw, fields: [['rows', 'Rows (cats:7, dogs:4)', 'list'], ['build', 'Start at 0', 'chk'], ['hide', 'Totals tap to show', 'chk']] };
  }

  /* ========== pictogram (picture graph) ========== */
  function pictogram(f, c, fresh) {
    const st = { rev: {} }, W = 900, key = Math.max(0.5, nn(c.key, 1)), item = c.item || 'star';
    const rows = rowQ(dataRows(c.rows || c.data, [['Monday', 4], ['Tuesday', 6], ['Wednesday', 3]]), c);
    function draw() {
      const rh = 76, H = 110 + rows.length * rh, cl = 200, s = 58, x0 = 20;
      let g = '';
      rows.forEach((r, i) => {
        const y = 10 + i * rh; g += `<g class="tk-sq" data-r="${i}">` + R(x0, y, cl, rh, '#e6f0fb') + R(x0 + cl, y, W - 40 - cl, rh, '#fff') + T(x0 + cl / 2, y + rh / 2, r.label, fitSize(r.label, cl, 24));
        const n = fin(r.v) ? r.v / key : 0, whole = Math.floor(n + 1e-9), part = n - whole;
        for (let k = 0; k < whole; k++) g += pic(item, x0 + cl + 20 + k * (s + 6) + s / 2, y + rh / 2, s, c.color);
        if (part > 0.01) { const id = 't4c' + i + Math.round(Math.random() * 1e6); g += `<clipPath id="${id}"><rect x="${x0 + cl + 20 + whole * (s + 6)}" y="${y}" width="${r1(s * part)}" height="${rh}"/></clipPath><g clip-path="url(#${id})">${pic(item, x0 + cl + 20 + whole * (s + 6) + s / 2, y + rh / 2, s, c.color)}</g>`; }
        g += '</g>';
      });
      const yk = 20 + rows.length * rh;
      g += pic(item, 60, yk + 30, 44, c.color) + T(96, yk + 30, '= ' + fmt(key), 26, INK, 'start');
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      out(f, rows.map((r, i) => `<span>${esc(r.label)}: ${hq(st, 'n' + i, fin(r.v) ? fmt(r.v) : '?')}</span>`).join(''));
    }
    f.view.addEventListener('click', e => { const t = e.target.closest && e.target.closest('[data-r]'); if (!t) return; const r = rows[+t.getAttribute('data-r')]; r.v = (fin(r.v) ? r.v : 0) + key; if (r.v / key > 12) r.v = 0; st.rev = {}; draw(); });
    draw();
    return { st, draw, fields: [['rows', 'Rows (Mon:4, Tue:6)', 'list'], ['key', 'Each picture is'], ['item', 'Picture', 'sel', Object.keys(PIC).map(k => [k, k])]] };
  }

  /* ========== barchart and linegraph: axes, drag to change ========== */
  function chartAxes(c, rows, W, H, x0, y0, x1, y1) {
    const vals = rows.map(r => r.v).filter(fin), mx0 = Math.max(1, ...vals);
    let step = nn(c.step, 0); if (!step) { const raw = mx0 / 8, p = Math.pow(10, Math.floor(Math.log10(raw || 1))); step = [1, 2, 5, 10].map(k => k * p).find(k => k >= raw) || p; step = Math.max(step, 1e-9); }
    const max = nn(c.max, Math.ceil(mx0 / step) * step), Y = v => y1 - (y1 - y0) * v / max;
    let g = (c.title ? T(W / 2, 20, c.title, 24) : '');
    for (let v = 0; v <= max + 1e-9; v = rnum(v + step)) g += L(x0, Y(v), x1, Y(v), '#dfe4ea', 1.5) + T(x0 - 12, Y(v), fmt(v), 18, INK, 'end', 400);
    g += L(x0, y0 - 10, x0, y1, INK, 3) + L(x0, y1, x1, y1, INK, 3);
    if (c.yLabel) g += `<text x="20" y="${(y0 + y1) / 2}" font-size="18" fill="${GRAY}" text-anchor="middle" transform="rotate(-90 20 ${(y0 + y1) / 2})" ${FONT}>${esc(c.yLabel)}</text>`;
    return { g, Y, max, step };
  }
  function barchart(f, c, fresh) {
    const st = { rev: {} }, W = 900, H = 520, x0 = 90, y0 = 50, x1 = W - 30, y1 = 440;
    const rows = rowQ(dataRows(c.bars || c.rows || c.data, [['red', 5], ['blue', 8], ['green', 3], ['yellow', 6]]), c);
    const hide = c.hide !== false, snap = nn(c.snap, 0);
    let A = chartAxes(c, rows, W, H, x0, y0, x1, y1);
    function draw() {
      A = chartAxes(c, rows, W, H, x0, y0, x1, y1);
      const bw = (x1 - x0) / rows.length; let g = A.g;
      rows.forEach((r, i) => {
        const x = x0 + i * bw + bw * 0.18, w = bw * 0.64, hid = r.q && !shown(st, 'b' + i), v = fin(r.v) && !hid ? r.v : 0;
        g += `<rect class="t4-drag" data-b="${i}" x="${r1(x)}" y="${r1(A.Y(v))}" width="${r1(w)}" height="${r1(y1 - A.Y(v))}" fill="${hid ? '#fff' : col(COLORS[r.label.toLowerCase()] ? r.label : null, FILLS[i % FILLS.length].replace('#ffe08a', '#ffd23f'))}" stroke="${hid ? ORANGE : INK}" stroke-width="3" ${hid ? 'stroke-dasharray="8 5"' : ''}/>`;
        g += T(x + w / 2, y1 + 24, r.label, fitSize(r.label, bw, 20)) + qbox(st, 'b' + i, x + w / 2, Math.max(y0 - 10, A.Y(v) - 24), fmt(fin(r.v) ? r.v : 0), hide || r.q, 20);
      });
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      const vs = rows.map(r => r.v), mi = vs.indexOf(Math.max(...vs)), lo = vs.indexOf(Math.min(...vs));
      out(f, `<span>Most: ${hq(st, 'most', rows[mi].label)}</span><span>Least: ${hq(st, 'least', rows[lo].label)}</span><span>Total: ${hq(st, 'tot', fmt(rnum(sum(vs.filter(fin)))))}</span>`);
    }
    drag(f.view, {
      down: t => { const g = t.closest && t.closest('[data-b]'); return g ? { i: +g.getAttribute('data-b') } : null; },
      move: (p, s) => { const r = rows[s.data.i], sn = snap || A.step / (A.step >= 2 && Number.isInteger(A.step / 2) ? 2 : 1); r.v = clamp(rnum(Math.round((y1 - p[1]) / (y1 - y0) * A.max / sn) * sn), 0, A.max); r.q = false; st.rev = {}; c.max = A.max; draw(); },
    });
    draw();
    return { st, draw, fields: [['bars', 'Bars (red:5, blue:8)', 'list'], ['max', 'Axis up to'], ['step', 'Axis every'], ['title', 'Title', 'text'], ['hide', 'Values tap to show', 'chk']] };
  }
  function linegraph(f, c, fresh) {
    const st = { rev: {} }, W = 900, H = 520, x0 = 90, y0 = 50, x1 = W - 40, y1 = 440;
    const rows = rowQ(dataRows(c.points || c.rows || c.data, [['8 a.m.', 18], ['10 a.m.', 22], ['12 p.m.', 27], ['2 p.m.', 29], ['4 p.m.', 25]]), c);
    const hide = c.hide !== false;
    let A;
    function draw() {
      A = chartAxes(c, rows, W, H, x0, y0, x1, y1);
      const dx = (x1 - x0) / rows.length, X = i => x0 + dx * (i + 0.5); let g = A.g;
      g += `<polyline points="${P2(rows.map((r, i) => [X(i), A.Y(fin(r.v) ? r.v : 0)]))}" fill="none" stroke="${BLUE}" stroke-width="4"/>`;
      rows.forEach((r, i) => { const y = A.Y(fin(r.v) ? r.v : 0); g += `<circle class="t4-drag" data-b="${i}" cx="${r1(X(i))}" cy="${r1(y)}" r="11" fill="${GOLD}" stroke="${INK}" stroke-width="3"/>` + T(X(i), y1 + 24, r.label, fitSize(r.label, dx, 18)) + qbox(st, 'b' + i, X(i), Math.max(y0 - 10, y - 32), fmt(r.v), hide || r.q, 18); });
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      const vs = rows.map(r => r.v); let bi = 0, bd = -Infinity; for (let i = 1; i < vs.length; i++) if (vs[i] - vs[i - 1] > bd) { bd = vs[i] - vs[i - 1]; bi = i; }
      out(f, `<span>Highest: ${hq(st, 'hi', rows[vs.indexOf(Math.max(...vs))].label)}</span>` + (vs.length > 1 ? `<span>Biggest rise: ${hq(st, 'rise', rows[bi - 1].label + ' to ' + rows[bi].label)}</span>` : ''));
    }
    drag(f.view, {
      down: t => { const g = t.closest && t.closest('[data-b]'); return g ? { i: +g.getAttribute('data-b') } : null; },
      move: (p, s) => { const r = rows[s.data.i]; r.v = clamp(rnum(Math.round((y1 - p[1]) / (y1 - y0) * A.max / (A.step / 2)) * (A.step / 2)), 0, A.max); r.q = false; st.rev = {}; c.max = A.max; draw(); },
    });
    draw();
    return { st, draw, fields: [['points', 'Points (Mon:4, Tue:6)', 'list'], ['max', 'Axis up to'], ['step', 'Axis every'], ['title', 'Title', 'text'], ['hide', 'Values tap to show', 'chk']] };
  }

  /* ========== datatable ========== */
  function datatable(f, c, fresh) {
    const st = { rev: {} }, W = 900;
    const head = arr(c.headers).length ? arr(c.headers).map(String) : ['Name', 'Height (cm)'];
    let rows = Array.isArray(c.rows) && c.rows.length ? c.rows.map(r => arr(r)) : [['Sara', 132], ['Ali', 128], ['Noor', '?']];
    const total = c.total === true;
    let qi = 0;
    const cells = rows.map(r => head.map((h, j) => { const v = r[j]; if (isQ(v)) return { q: true, v: ans(c, qi++, NaN) }; return { q: false, v: v == null ? '' : v }; }));
    function draw() {
      const nc = head.length, cw = Math.min(260, (W - 40) / nc), rh = 56, x0 = (W - nc * cw) / 2, nr = cells.length + (total ? 1 : 0), H = 80 + nr * rh;
      let g = '';
      head.forEach((h, j) => { g += R(x0 + j * cw, 10, cw, 60, '#e6f0fb') + T(x0 + j * cw + cw / 2, 40, h, fitSize(h, cw, 22)); });
      cells.forEach((r, i) => r.forEach((cc, j) => { const y = 70 + i * rh, v = String(fin(num(cc.v)) && !/[a-z]/i.test(String(cc.v)) ? fmt(num(cc.v)) : cc.v); g += R(x0 + j * cw, y, cw, rh, '#fff') + qbox(st, 'c' + i + '_' + j, x0 + j * cw + cw / 2, y + rh / 2, v, cc.q, fitSize(v, cw, 24)); }));
      if (total) { const y = 70 + cells.length * rh; head.forEach((h, j) => { const vs = cells.map(r => num(r[j].v)); const ok = vs.every(fin); g += R(x0 + j * cw, y, cw, rh, '#fff8e6') + (j === 0 ? T(x0 + cw / 2, y + rh / 2, 'Total', 22) : ok ? qbox(st, 'tot' + j, x0 + j * cw + cw / 2, y + rh / 2, fmt(rnum(sum(vs))), true, 24) : ''); }); }
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      out(f, '');
    }
    btn(f.btns, 'Add a row', () => { cells.push(head.map(() => ({ q: false, v: '' }))); draw(); });
    draw();
    return { st, draw, fields: [['headers', 'Headings', 'list'], ['total', 'Total row', 'chk']] };
  }

  /* ========== turns: turns and directions ========== */
  const DIRS = ['north', 'east', 'south', 'west'], DIRS8 = ['north', 'northeast', 'east', 'southeast', 'south', 'southwest', 'west', 'northwest'];
  function turns(f, c, fresh) {
    const st = { rev: {} }, W = 600, H = 600, cx = 300, cy = 300;
    const dirIx = d => { const s = String(d || 'north').toLowerCase(); const m = { up: 'north', down: 'south', right: 'east', left: 'west', n: 'north', e: 'east', s: 'south', w: 'west' }; const k = DIRS8.indexOf(m[s] || s); return k < 0 ? 0 : k * 45; };
    const TURN = { quarter: 90, half: 180, 'three-quarter': 270, 'three quarter': 270, threequarter: 270, full: 360, whole: 360 };
    let ang0 = dirIx(c.facing || c.start), ang = ang0;
    const tAmt = c.turn == null ? 90 : TURN[String(c.turn).toLowerCase().replace(/ turn$/, '')] || nn(c.turn, 90);
    const cw = !/^(anti|counter)/.test(String(c.dir || 'clockwise').toLowerCase()), endA = ang0 + (cw ? tAmt : -tAmt);
    const word8 = a => DIRS8[(((Math.round(a / 45) % 8) + 8) % 8)];
    const compass = c.compass !== false;
    function draw() {
      let g = C(cx, cy, 240, '#f7f9fc');
      const labels = compass ? ['N', 'E', 'S', 'W'] : ['', '', '', ''];
      for (let i = 0; i < 4; i++) { const a = i * Math.PI / 2; g += L(cx + 210 * Math.sin(a), cy - 210 * Math.cos(a), cx + 240 * Math.sin(a), cy - 240 * Math.cos(a), INK, 4) + T(cx + 270 * Math.sin(a) * 0.98, cy - 270 * Math.cos(a) * 0.98 + (i === 0 ? 8 : i === 2 ? -8 : 0), labels[i], 30, INK); }
      g += `<g style="transform-origin:${cx}px ${cy}px;transform:rotate(${ang}deg);transition:transform .7s ease"><path d="M${cx} ${cy - 190}L${cx + 46} ${cy - 110}H${cx + 18}V${cy + 60}H${cx - 18}V${cy - 110}H${cx - 46}Z" fill="${BLUE}" stroke="${INK}" stroke-width="4"/>${c.item ? pic(c.item, cx, cy, 100, c.color) : ''}</g>` + (c.item ? '' : C(cx, cy, 12, GOLD));
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      const tw = tAmt === 90 ? 'a quarter turn' : tAmt === 180 ? 'a half turn' : tAmt === 270 ? 'a three-quarter turn' : tAmt === 360 ? 'a full turn' : tAmt + '°';
      out(f, `<span>Start facing ${word8(ang0)}. Make ${tw} ${cw ? 'clockwise' : 'counterclockwise'}.</span><span>Ends facing: ${hq(st, 'end', word8(endA))}</span><span>Now facing: <b>${word8(ang)}</b></span>`);
    }
    const turn = d => { ang += d; draw(); };
    btn(f.btns, '↺ quarter', () => turn(-90));
    btn(f.btns, 'quarter ↻', () => turn(90));
    btn(f.btns, 'half ↻', () => turn(180));
    btn(f.btns, 'Do the turn', () => { ang = ang0; draw(); setTimeout(() => { ang = endA; draw(); }, 60); });
    btn(f.btns, 'Back to start', () => { ang = ang0; draw(); });
    draw();
    return { st, draw, fields: [['facing', 'Start facing', 'sel', DIRS.map(d => [d, d])], ['turn', 'Turn', 'sel', [['quarter', 'quarter'], ['half', 'half'], ['three-quarter', 'three-quarter'], ['full', 'full']]], ['dir', 'Direction', 'sel', [['clockwise', 'clockwise'], ['counterclockwise', 'counterclockwise']]]] };
  }

  /* ========== gridmap: moves on a grid map ========== */
  function gridmap(f, c, fresh) {
    const st = { rev: {} }, cols = ni(c.cols, 8, 3, 16), rows = ni(c.rows, 6, 3, 12), S = Math.min(80, Math.floor(820 / cols)), W = cols * S + 60, H = rows * S + 60;
    const P = v => Array.isArray(v) ? [ni(v[0], 0, 0, cols - 1), ni(v[1], 0, 0, rows - 1)] : null;
    const start = P(c.start) || [0, 0];
    const parseMoves = v => arr(v).join(',').split(/[,;]+/).map(s => s.trim().toLowerCase()).filter(Boolean).map(s => { const m = s.match(/(up|down|left|right|u|d|l|r|north|south|east|west|forward)\s*(\d+)?|(\d+)\s*(?:squares?\s*)?(up|down|left|right)/); if (!m) return null; const d = (m[1] || m[4])[0], n = +(m[2] || m[3] || 1); return [{ u: 'u', n: 'u', d: 'd', s: 'd', l: 'l', w: 'l', r: 'r', e: 'r', f: 'u' }[d], n]; }).filter(Boolean);
    const moves = parseMoves(c.moves);
    const things = arr(c.items).map(o => ({ at: P(o.at), item: o.item || 'tree', color: o.color })).filter(o => o.at);
    let pos = start.slice(), path = [start.slice()], k = 0;
    const X = i => 30 + i * S + S / 2, Y = j => 30 + (rows - 1 - j) * S + S / 2;
    const D = { u: [0, 1], d: [0, -1], l: [-1, 0], r: [1, 0] }, W2 = { u: 'up', d: 'down', l: 'left', r: 'right' };
    let end = start.slice(); moves.forEach(([d, n]) => { end = [clamp(end[0] + D[d][0] * n, 0, cols - 1), clamp(end[1] + D[d][1] * n, 0, rows - 1)]; });
    const target = P(c.target);
    function draw() {
      let g = '';
      for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) g += `<rect class="tk-sq" data-g="${i},${j}" x="${30 + i * S}" y="${30 + (rows - 1 - j) * S}" width="${S}" height="${S}" fill="${(i + j) % 2 ? '#f7f9fc' : '#fff'}" stroke="#c3cad3" stroke-width="1.5"/>`;
      if (target) g += `<rect x="${30 + target[0] * S + 4}" y="${30 + (rows - 1 - target[1]) * S + 4}" width="${S - 8}" height="${S - 8}" rx="8" fill="none" stroke="${GREEN}" stroke-width="5" stroke-dasharray="10 6"/>`;
      things.forEach(o => { g += pic(o.item, X(o.at[0]), Y(o.at[1]), S * 0.8, o.color); });
      if (path.length > 1) g += `<polyline points="${P2(path.map(p => [X(p[0]), Y(p[1])]))}" fill="none" stroke="${ORANGE}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>`;
      g += `<circle cx="${X(start[0])}" cy="${Y(start[1])}" r="${S * 0.18}" fill="none" stroke="${GRAY}" stroke-width="3"/>` + pic(c.mover || 'counter', X(pos[0]), Y(pos[1]), S * 0.7, c.moverColor || 'blue');
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      const mv = moves.map(([d, n]) => n + ' ' + W2[d]).join(', ');
      const at = things.find(o => o.at[0] === end[0] && o.at[1] === end[1]);
      out(f, (moves.length ? `<span>Moves: ${mv}</span><span>Ends at: ${hq(st, 'end', at ? 'the ' + at.item : '(' + end[0] + ', ' + end[1] + ')')}</span>` : '') + `<span>Steps taken: ${path.length - 1}</span>`);
    }
    const step = d => { const n = [clamp(pos[0] + D[d][0], 0, cols - 1), clamp(pos[1] + D[d][1], 0, rows - 1)]; if (n[0] !== pos[0] || n[1] !== pos[1]) { pos = n; path.push(n.slice()); draw(); } };
    btn(f.btns, '↑', () => step('u')); btn(f.btns, '↓', () => step('d')); btn(f.btns, '←', () => step('l')); btn(f.btns, '→', () => step('r'));
    if (moves.length) btn(f.btns, 'Next move ▶', () => { if (k < moves.length) { const [d, n] = moves[k++]; for (let i = 0; i < n; i++) step(d); } });
    btn(f.btns, 'Back to start', () => { pos = start.slice(); path = [start.slice()]; k = 0; draw(); });
    draw();
    return { st, draw, fields: [['cols', 'Columns'], ['rows', 'Rows'], ['moves', 'Moves (3 right, 2 up)', 'list']] };
  }

  /* ========== coordgrid: coordinate grid (first quadrant) ========== */
  function coordgrid(f, c, fresh) {
    const st = { rev: {} }, mx = ni(c.max, 10, 2, 20), my = ni(c.maxY, mx, 2, 20), S = Math.min(60, Math.floor(520 / Math.max(mx, my))), W = mx * S + 110, H = my * S + 100, x0 = 60, y0 = H - 50;
    const X = v => x0 + v * S, Y = v => y0 - v * S;
    let pts = arr(c.points).map((p, i) => Array.isArray(p) ? { x: p[0], y: p[1], l: p[2] || String.fromCharCode(65 + i) } : { x: p.x, y: p.y, l: p.label || String.fromCharCode(65 + i) });
    pts = pts.map(p => ({ x: num(p.x), y: num(p.y), qx: isQ(p.x), qy: isQ(p.y), l: p.l }));
    const hide = c.hide === true, connect = c.connect === true;
    let mine = [];
    function draw() {
      let g = '';
      for (let i = 0; i <= mx; i++) g += L(X(i), Y(0), X(i), Y(my), '#dfe4ea', 1.5) + T(X(i), y0 + 22, i, 17, INK, 'middle', 400);
      for (let j = 0; j <= my; j++) g += L(X(0), Y(j), X(mx), Y(j), '#dfe4ea', 1.5) + (j ? T(x0 - 16, Y(j), j, 17, INK, 'end', 400) : '');
      g += L(X(0), Y(0), X(mx) + 20, Y(0), INK, 3) + L(X(0), Y(0), X(0), Y(my) - 20, INK, 3) + T(X(mx) + 32, Y(0), 'x', 22, GRAY) + T(X(0), Y(my) - 34, 'y', 22, GRAY);
      for (let i = 0; i <= mx; i++) for (let j = 0; j <= my; j++) g += `<circle class="tk-sq" data-p="${i},${j}" cx="${X(i)}" cy="${Y(j)}" r="${S / 2.6}" fill="transparent"/>`;
      const all = pts.filter(p => fin(p.x) && fin(p.y)).concat(mine);
      if (connect && all.length > 1) g += `<polygon points="${P2(all.map(p => [X(p.x), Y(p.y)]))}" fill="${BLUE}" fill-opacity=".1" stroke="${BLUE}" stroke-width="3"/>`;
      all.forEach(p => { g += `<circle cx="${X(p.x)}" cy="${Y(p.y)}" r="9" fill="${p.m ? ORANGE : RED}" stroke="${INK}" stroke-width="2" pointer-events="none"/>` + T(X(p.x) + 16, Y(p.y) - 16, p.l, 20, p.m ? ORANGE : RED, 'start'); });
      f.view.innerHTML = svgOpen(W, H) + g + '</svg>';
      out(f, pts.map((p, i) => `<span>${esc(p.l)} = (${hv(st, 'x' + i, fin(p.x) ? p.x : '?', hide || p.qx)}, ${hv(st, 'y' + i, fin(p.y) ? p.y : '?', hide || p.qy)})</span>`).join('') + mine.map(p => `<span style="color:${ORANGE}">${p.l} = (${p.x}, ${p.y})</span>`).join(''));
    }
    f.view.addEventListener('click', e => { const t = e.target.closest && e.target.closest('[data-p]'); if (!t) return; const [x, y] = t.getAttribute('data-p').split(',').map(Number); const k = mine.findIndex(p => p.x === x && p.y === y); if (k >= 0) mine.splice(k, 1); else mine.push({ x, y, m: true, l: String.fromCharCode(65 + pts.length + mine.length) }); draw(); });
    btn(f.btns, 'Clear my points', () => { mine = []; draw(); });
    draw();
    return { st, draw, fields: [['max', 'Grid up to'], ['points', 'Points (2:3, 5:1)', 'list'], ['hide', 'Coordinates tap to show', 'chk'], ['connect', 'Join the points', 'chk']] };
  }

  /* ========== functionmachine ========== */
  function functionmachine(f, c, fresh) {
    const st = { rev: {} }, W = 900, H = 300, ops = parseRule(c.rule != null ? c.rule : c.rules);
    const hideRule = c.hideRule === true;
    let inV = c.input != null ? c.input : arr(c.inputs).length ? arr(c.inputs)[0] : 5, outV = c.output;
    let qIn = isQ(inV), qOut = !qIn && (outV == null || isQ(outV));
    let x = qIn ? rnum(invR(ops, num(outV))) : num(inV), y = rnum(applyR(ops, x)), stage = -1, hist = [], back = false;
    const list = arr(c.inputs).map(num).filter(fin); let li = 0;
    function draw() {
      const n = ops.length, mw = Math.min(200, 520 / n), x0 = 190, mid = x0 + n * (mw + 20);
      let g = R(20, 110, 140, 80, '#e6f0fb', 'rx="12"') + T(90, 90, 'In', 20, GRAY) + qbox(st, 'in', 90, 150, fmt(x), qIn, 34);
      ops.forEach((o, i) => {
        const bx = x0 + i * (mw + 20), active = stage === i;
        g += `<rect x="${bx}" y="90" width="${mw}" height="120" rx="16" fill="${active ? '#fff3c4' : '#d6ecff'}" stroke="${INK}" stroke-width="4"/>` + qbox(st, 'op' + i, bx + mw / 2, 150, (back ? ({ '+': '−', '-': '+', '×': '÷', '÷': '×' })[o[0]] : o[0].replace('-', '−')) + ' ' + fmt(o[1]), hideRule, 34) + `<path d="M${bx - 18} 150h14" stroke="${INK}" stroke-width="4" marker-end="url(#t4fm)"/>`;
        if (stage >= i) g += T(bx + mw / 2, 240, '= ' + fmt(rnum(applyR(ops.slice(0, i + 1), x))), 22, GREEN);
      });
      g += `<path d="M${mid - 18} 150h14" stroke="${INK}" stroke-width="4"/>` + R(mid, 110, 140, 80, '#e6f4ea', 'rx="12"') + T(mid + 70, 90, 'Out', 20, GRAY) + qbox(st, 'out', mid + 70, 150, fmt(y), qOut && stage < n - 1, 34);
      f.view.innerHTML = svgOpen(Math.max(W, mid + 180), H) + `<defs><marker id="t4fm" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="${INK}"/></marker></defs>` + g + '</svg>';
      out(f, (hist.length ? '<span class="t4-data">' + hist.map(h => `${fmt(h[0])} → ${fmt(h[1])}`).join('&nbsp;&nbsp; ') + '</span>' : '') + `<span>Rule: ${hv(st, 'rule', ruleStr(ops), hideRule)}</span>` + (qIn ? `<span>Work backwards: ${hq(st, 'inv', fmt(num(outV)) + ' ' + ops.slice().reverse().map(o => ({ '+': '−', '-': '+', '×': '÷', '÷': '×' })[o[0]] + ' ' + fmt(o[1])).join(' ') + ' = ' + fmt(x))}</span>` : ''));
    }
    btn(f.btns, 'Go ▶', () => { if (stage < ops.length - 1) { stage++; if (stage === ops.length - 1) { hist.push([x, y]); st.rev.out = true; } draw(); } });
    btn(f.btns, 'Next input', () => { x = list.length ? list[(++li) % list.length] : x + 1; y = rnum(applyR(ops, x)); qIn = false; qOut = true; stage = -1; st.rev = {}; draw(); });
    btn(f.btns, 'Backwards', () => { back = !back; draw(); });
    draw();
    return { st, draw, fields: [['rule', 'Rule (× 3, + 2)', 'text'], ['input', 'Input'], ['output', 'Output'], ['inputs', 'Inputs to step through', 'list'], ['hideRule', 'Hide the rule', 'chk']] };
  }

  /* ---------- aliases to tools in the other files (looked up when pressed, so load order does not matter) ---------- */
  function alias(key, map) {
    return c => {
      const t = (window.LESSON_TOOLS_EXTRA || {})[key] || ((window.AwsajPlayer || {}).TOOLS || {})[key]; if (!t) return;
      const g = norm(c), has = Object.keys(g).length > 0;
      t[1](map ? map(g, has) : (has ? Object.assign(g, { k: key }) : c));
    };
  }
  const T4 = {
    objects: ['🍎 Picture counters', c => open('p-objects', 'Picture counters: drag them, tap to count', c, objects, 100, 70)],
    patternmaker: ['🔁 Pattern maker', c => open('p-patternmaker', 'Pattern maker: tap a space to fill it', c, patternmaker, 90, 70)],
    unitmeasure: ['📎 Non-standard units', c => open('p-unitmeasure', 'Measure with units', c, unitmeasure, 100, 80)],
    position: ['📦 Position scene', c => open('p-position', 'Position: drag the objects', c, position, 110, 60)],
    fingers: ['✋ Finger patterns', c => open('p-fingers', 'Finger patterns: tap a finger', c, fingers, 140, 70)],
    scale: ['⚖ Weighing scale', c => open('p-scale', 'Weighing scale', c, scale, 120, 60)],
    dotcards: ['⚃ Dot and dice cards', c => open('p-dotcards', 'Dot cards', c, dotcards, 140, 80)],
    ruler: ['📏 Ruler', c => open('p-ruler', 'Ruler: drag the object', c, ruler, 60, 90)],
    jug: ['🫙 Measuring jug', c => open('p-jug', 'Measuring jug: drag the water', c, jug, 130, 60)],
    numcards: ['🃏 Number cards', c => open('p-numcards', 'Number cards: drag to put in order', c, numcards, 100, 90)],
    dice: ['🎲 Dice and spinner', c => open('p-dice', 'Dice and spinner', c, dice, 140, 80)],
    compare: ['⋚ Compare mat', c => open('p-compare', 'Compare: <, > or =', c, compare, 100, 80)],
    lineplot: ['✕ Line plot', c => open('p-lineplot', 'Line plot: tap to add an ×', c, lineplot, 90, 70)],
    convert: ['⇄ Conversion table', c => open('p-convert', 'Convert units', c, convert, 110, 70)],
    angle: ['∠ Angle maker', c => open('p-angle', 'Angle: drag the yellow dot', c, angle, 100, 60)],
    protractor: ['◠ Protractor', c => open('p-protractor', 'Protractor: drag the yellow dot', c, protractor, 100, 60)],
    ruletable: ['▤ Rule table', c => open('p-ruletable', 'Input and output table', c, ruletable, 120, 70)],
    decimalgrid: ['▦ Decimal grid', c => open('p-decimalgrid', 'Decimal grid: tap or drag to shade', c, decimalgrid, 100, 60)],
    percentgrid: ['% Percent grid', c => open('p-percentgrid', 'Percent grid: tap or drag to shade', c, percentgrid, 100, 60)],
    countingstick: ['🟦 Counting stick', c => open('p-countingstick', 'Counting stick: tap a box to show it', c, countingstick, 80, 100)],
    arrowcards: ['➡ Arrow cards', c => open('p-arrowcards', 'Place value arrow cards', c, arrowcards, 110, 80)],
    gattegno: ['▦ Gattegno chart', c => open('p-gattegno', 'Gattegno chart: tap to build a number', c, gattegno, 90, 60)],
    pvslider: ['⇆ Place value slider', c => open('p-pvslider', 'Place value slider', c, pvslider, 80, 80)],
    roman: ['Ⅻ Roman numerals', c => open('p-roman', 'Roman numeral builder', c, roman, 110, 70)],
    factfamily: ['🏠 Fact family house', c => open('p-factfamily', 'Fact family house: tap to show', c, factfamily, 140, 50)],
    balance: ['⚖ Equals balance', c => open('p-balance', 'Equals balance', c, balance, 100, 70)],
    areamodel: ['⊞ Area model', c => open('p-areamodel', 'Area model (grid method)', c, areamodel, 100, 60)],
    factorpairs: ['🌈 Factor pairs', c => open('p-factorpairs', 'Factor pairs rainbow', c, factorpairs, 100, 70)],
    ratiotable: ['⇶ Ratio table', c => open('p-ratiotable', 'Ratio table', c, ratiotable, 100, 80)],
    sorter: ['◎ Venn and Carroll sorter', c => open('p-sorter', 'Sorter: drag each one into place', c, sorter, 90, 50)],
    fractionstrips: ['▤ Fraction wall', c => open('p-fractionstrips', 'Fraction wall: tap to shade, drag to line up', c, fractionstrips, 90, 50)],
    fractioncircles: ['◔ Fraction circles', c => open('p-fractioncircles', 'Fraction circles: tap a part to shade it', c, fractioncircles, 110, 60)],
    partition: ['◫ Partition shapes', c => open('p-partition', 'Partition shapes: tap a part to shade it', c, partition, 110, 60)],
    patternblocks: ['⬡ Pattern blocks', c => open('p-patternblocks', 'Pattern blocks: tap to add, drag to move', c, patternblocks, 90, 50)],
    thermometer: ['🌡 Thermometer', c => open('p-thermometer', 'Thermometer: drag the red line', c, thermometer, 160, 50)],
    areatiles: ['▩ Area and perimeter tiles', c => open('p-areatiles', 'Area and perimeter: tap squares', c, areatiles, 90, 60)],
    timeline: ['⏳ Time number line', c => open('p-timeline', 'Time number line', c, timeline, 90, 80)],
    calendar: ['📅 Calendar', c => open('p-calendar', 'Calendar: tap a day to circle it', c, calendar, 110, 50)],
    nets: ['🧊 Nets', c => open('p-nets', 'Nets: fold and unfold, drag to turn', c, nets, 100, 50)],
    geoboard: ['📌 Geoboard', c => open('p-geoboard', 'Geoboard: tap pegs', c, geoboard, 140, 50)],
    symmetry: ['🪞 Mirror and symmetry', c => open('p-symmetry', 'Symmetry: color the other half', c, symmetry, 100, 50)],
    tally: ['𝍸 Tally chart', c => open('p-tally', 'Tally chart: tap a row to add a mark', c, tally, 100, 60)],
    pictogram: ['⭐ Pictogram', c => open('p-pictogram', 'Pictogram (picture graph)', c, pictogram, 100, 60)],
    barchart: ['📊 Bar chart', c => open('p-barchart', 'Bar chart: drag a bar to change it', c, barchart, 90, 50)],
    linegraph: ['📈 Line graph', c => open('p-linegraph', 'Line graph: drag a point', c, linegraph, 90, 50)],
    datatable: ['▦ Data table', c => open('p-datatable', 'Data table', c, datatable, 110, 70)],
    turns: ['🧭 Turns and directions', c => open('p-turns', 'Turns and directions', c, turns, 140, 40)],
    gridmap: ['🗺 Grid map moves', c => open('p-gridmap', 'Grid map: move with the arrows', c, gridmap, 100, 50)],
    coordgrid: ['⌗ Coordinate grid', c => open('p-coordgrid', 'Coordinate grid: tap to plot a point', c, coordgrid, 110, 40)],
    functionmachine: ['⚙ Function machine', c => open('p-functionmachine', 'Function machine', c, functionmachine, 80, 80)],
    expression: ['( ) Order of operations', c => open('p-expression', 'Order of operations', c, expression, 90, 70)],
    // aliases
    columnmethod: ['▦ Column method', alias('column')],
    divisionframe: ['⟌ Division frame', alias('column', (g, has) => Object.assign({ k: 'column', op: '÷', a: g.dividend != null ? g.dividend : g.a != null ? g.a : 936, b: g.divisor != null ? g.divisor : g.b != null ? g.b : 4 }, g.layout || g.type ? { layout: g.layout || g.type } : {}, g.mode ? { mode: g.mode } : {}, g.label ? { label: g.label } : {}))],
    volumecubes: ['🧊 Volume cubes', alias('volume', (g, has) => { const m = Object.assign({ layers: true }, g, { k: 'volume' }); if (g.length != null && m.l == null) m.l = g.length; if (g.width != null && m.w == null) m.w = g.width; if (g.height != null && m.h == null) m.h = g.height; if (!has) Object.assign(m, { l: 4, w: 3, h: 2 }); return m; })],
  };
  // never replace a tool another file already registered
  const X = window.LESSON_TOOLS_EXTRA = window.LESSON_TOOLS_EXTRA || {};
  const added = [];
  Object.keys(T4).forEach(k => { if (!X[k]) { X[k] = T4[k]; added.push(k); } });
  // for testing and for lessons that want to call a tool directly
  window.AwsajTools4 = { open, keys: added, all: Object.keys(T4), evalS, opStep, tokens, parseRule, ruleTest, toRoman, fromRoman };
})();
