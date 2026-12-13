/* Kit tool: topview (Side view and top view). New tool (Job 3, 13 Dec; design: Fable 5.2 brief). Its own file: tk/gridmap.js
   stays as it is.
   What it does: the same things two ways. Side view: pictures standing on the ground, the nearest row in front (bigger, lower).
   Top view: a grid seen from above, each thing a flat tile with its name. An eye shows where we look from (front or back).
   view 'side' = the side view only (position words: in front of, behind, on, to the left of); copy = drag the tiles from a
   tray onto the empty top view.
   Why it was made: 320 lesson set-ups (12 lessons: position words, maps, side and top views) named topview.
   Set-up (as the lessons write it): { items: [[x, y, 'box'], ...] (x across, y = row; row 0 is nearest us), cols, rows,
   view: 'side' | 'both', copy, words, from: 'front' | 'back', route: [[x, y], ...] (a path drawn on the top view) }.
   Two things in one square: a table, bench, box or log holds the other one (it sits on it); else they stand side by side.
   Touch (Try it): tap a thing (either view) = it lights in both views; tap the eye = look from the other side (front, back).
   copy: drag a tile from the tray onto its square (or tap the tile, then the square); a wrong square sends it back.
   Show me (2 things, side view): find the first thing, look from the front (or back) and find the other, the position word
   in blue; Why and Class echo. No Show me for view 'both' or a map with many things (no single answer). */
(function () {
  'use strict';
  const TK = window.AwsajTK, P1 = window.AwsajP1; if (!TK) return;
  const { esc, NS, HELPBTN, size, clamp } = TK.util;
  const BLUE = '#1857b8', INK = '#1d2733', GREY = '#8a93a0', C_Y = '#fde68a', C_YB = '#d4a514', C_O = '#ffd8b5', C_OB = '#e07a1f';
  const SW = `stroke="${INK}" stroke-width="3" stroke-linejoin="round"`;
  const B = x => `<b>${esc(x)}</b>`;
  const SP = (c, x) => `<span class="dm-${c}">${esc(x)}</span>`;
  const lc = w => String(w == null ? '' : w).trim().toLowerCase();
  const cap = w => String(w).charAt(0).toUpperCase() + String(w).slice(1);

  /* ---------------- pictures in a 100 x 100 box, standing on y = 92 (some from tk/placescene.js) */
  const OWN = {
    cat: c => `<path d="M24 40 l6 -26 l16 16 h8 l16 -16 l6 26" fill="${c}" ${SW}/><ellipse cx="50" cy="52" rx="28" ry="24" fill="${c}" ${SW}/><ellipse cx="50" cy="84" rx="26" ry="10" fill="${c}" ${SW}/><circle cx="40" cy="48" r="4" fill="${INK}"/><circle cx="60" cy="48" r="4" fill="${INK}"/><path d="M46 58 q4 4 8 0" fill="none" ${SW}/>`,
    dog: c => `<ellipse cx="50" cy="54" rx="26" ry="24" fill="${c}" ${SW}/><ellipse cx="24" cy="50" rx="9" ry="20" fill="#7a4a24" ${SW}/><ellipse cx="76" cy="50" rx="9" ry="20" fill="#7a4a24" ${SW}/><circle cx="42" cy="48" r="4" fill="${INK}"/><circle cx="58" cy="48" r="4" fill="${INK}"/><ellipse cx="50" cy="62" rx="7" ry="5" fill="${INK}"/><ellipse cx="50" cy="86" rx="22" ry="7" fill="${c}" ${SW}/>`,
    bird: c => `<ellipse cx="50" cy="66" rx="30" ry="22" fill="${c}" ${SW}/><circle cx="72" cy="46" r="15" fill="${c}" ${SW}/><path d="M86 46 l12 4 l-12 4z" fill="#f5a623" ${SW}/><circle cx="75" cy="42" r="3" fill="${INK}"/><path d="M44 88 v4 M56 88 v4" ${SW}/>`,
    house: () => `<path d="M12 48 L50 14 L88 48z" fill="#c0504d" ${SW}/><rect x="20" y="48" width="60" height="44" fill="#f3d9a4" ${SW}/><rect x="42" y="64" width="16" height="28" fill="#8a5a2b" ${SW}/>`,
    school: () => `<path d="M8 44 L50 16 L92 44z" fill="#c0504d" ${SW}/><rect x="14" y="44" width="72" height="48" fill="#e8b973" ${SW}/><rect x="44" y="64" width="12" height="28" fill="#6b4423" ${SW}/><rect x="22" y="54" width="14" height="12" fill="#dff1ff" ${SW}/><rect x="64" y="54" width="14" height="12" fill="#dff1ff" ${SW}/><path d="M50 16 V4 h14 v8 h-14" fill="#e53935" ${SW}/>`,
    tree: () => `<rect x="44" y="58" width="12" height="34" fill="#8a5a2b" ${SW}/><circle cx="50" cy="40" r="28" fill="#5cb85c" ${SW}/>`,
    cow: () => `<rect x="14" y="40" width="62" height="32" rx="14" fill="#fff" ${SW}/><circle cx="32" cy="54" r="7" fill="${INK}"/><circle cx="58" cy="60" r="6" fill="${INK}"/><rect x="70" y="28" width="22" height="22" rx="8" fill="#fff" ${SW}/><path d="M22 72 v20 M66 72 v20" ${SW}/>`,
    pond: () => `<ellipse cx="50" cy="80" rx="46" ry="12" fill="#5bb8e8" ${SW}/>`,
    park: () => `<rect x="6" y="76" width="88" height="16" rx="8" fill="#9bd47a" ${SW}/><path d="M26 76 V40 M74 76 V40 M22 40 H78" stroke="${INK}" stroke-width="5"/><path d="M40 40 V62 M60 40 V62 M36 62 h28" stroke="${INK}" stroke-width="3"/>`,
    ducks: () => [30, 66].map(x => `<ellipse cx="${x}" cy="80" rx="14" ry="10" fill="#f5c518" ${SW}/><circle cx="${x + 10}" cy="66" r="7" fill="#f5c518" ${SW}/><path d="M${x + 16} 66 l7 2 l-7 2z" fill="#f28c28"/>`).join(''),
    fence: () => `<rect x="4" y="46" width="92" height="9" fill="#c98a4a" ${SW}/><rect x="4" y="68" width="92" height="9" fill="#c98a4a" ${SW}/>` + [10, 36, 62, 88].map(x => `<path d="M${x - 6} 92 V36 l6 -8 l6 8 V92z" fill="#e0b07a" ${SW}/>`).join(''),
    hay: () => `<rect x="10" y="48" width="80" height="44" rx="8" fill="#e9c46a" ${SW}/><path d="M18 60 h64 M18 72 h64 M18 84 h64" stroke="#b8902e" stroke-width="3"/><path d="M36 48 v44 M64 48 v44" stroke="#9c6b3f" stroke-width="4"/>`,
    hen: () => `<ellipse cx="46" cy="66" rx="28" ry="20" fill="#fff" ${SW}/><circle cx="70" cy="44" r="12" fill="#fff" ${SW}/><path d="M64 32 q4 -8 8 0 q4 -8 8 2" fill="#e53935" ${SW}/><path d="M82 44 l9 3 l-9 3z" fill="#f5a623" ${SW}/><circle cx="72" cy="42" r="2.5" fill="${INK}"/><path d="M40 86 v6 M52 86 v6" stroke="#f5a623" stroke-width="4"/>`,
    table: () => `<rect x="4" y="38" width="92" height="12" rx="4" fill="#c98a4a" ${SW}/><rect x="12" y="50" width="10" height="42" fill="#c98a4a" ${SW}/><rect x="78" y="50" width="10" height="42" fill="#c98a4a" ${SW}/>`,
    box: () => `<rect x="14" y="44" width="72" height="48" fill="#d9a05b" ${SW}/><rect x="10" y="40" width="80" height="12" fill="#c98a4a" ${SW}/>`,
    log: () => `<rect x="10" y="62" width="74" height="30" rx="4" fill="#9c6b3f" ${SW}/><ellipse cx="84" cy="77" rx="9" ry="15" fill="#d9a46a" ${SW}/><circle cx="84" cy="77" r="4" fill="none" stroke="#9c6b3f" stroke-width="2"/>`,
    bench: () => `<rect x="6" y="38" width="88" height="10" rx="3" fill="#c98a4a" ${SW}/><rect x="6" y="58" width="88" height="10" rx="3" fill="#c98a4a" ${SW}/><path d="M16 68 V92 M84 68 V92" stroke="#555" stroke-width="7"/>`,
    cube: c => `<rect x="18" y="26" width="66" height="66" rx="4" fill="${c}" ${SW}/><path d="M18 26 l12 -12 h66 l-12 12z M84 26 l12 -12 v66 l-12 12z" fill="${c}" fill-opacity=".75" ${SW}/>`,
    roof: () => `<path d="M6 92 L50 40 L94 92z" fill="#c0504d" ${SW}/>`,
    plate: () => `<ellipse cx="50" cy="84" rx="40" ry="9" fill="#fff" ${SW}/><ellipse cx="50" cy="84" rx="24" ry="5" fill="none" stroke="#b9c2cc" stroke-width="2"/>`,
    giraffe: () => `<ellipse cx="40" cy="60" rx="24" ry="13" fill="#f5c542" ${SW}/><path d="M54 56 L66 14 h10 L66 60z" fill="#f5c542" ${SW}/><ellipse cx="74" cy="14" rx="12" ry="7" fill="#f5c542" ${SW}/><path d="M24 70 v22 M34 72 v20 M48 72 v20 M58 70 v22" ${SW}/><circle cx="34" cy="58" r="4" fill="#9c6b3f"/><circle cx="46" cy="62" r="3.5" fill="#9c6b3f"/><circle cx="64" cy="34" r="3" fill="#9c6b3f"/>`,
    road: () => `<rect x="2" y="70" width="96" height="22" fill="#9aa1aa" ${SW}/><path d="M8 81 h16 M38 81 h16 M68 81 h16" stroke="#fff" stroke-width="3"/>`,
    'parking lot': () => `<rect x="2" y="70" width="96" height="22" fill="#b9bec5" ${SW}/><path d="M24 70 v22 M50 70 v22 M76 70 v22" stroke="#fff" stroke-width="3"/><rect x="40" y="20" width="22" height="22" rx="4" fill="#3b82f6" ${SW}/><text x="51" y="37" text-anchor="middle" font-size="18" font-weight="900" fill="#fff">P</text><path d="M51 42 V70" ${SW}/>`,
    garden: () => `<rect x="4" y="76" width="92" height="16" rx="4" fill="#8a5a2b" ${SW}/>` + [18, 40, 62, 84].map((x, i) => `<path d="M${x} 76 V58" stroke="#2f9e44" stroke-width="4"/><circle cx="${x}" cy="54" r="7" fill="${['#e53935', '#f5c518', '#ec4f9b', '#8e5bd6'][i]}" ${SW}/>`).join(''),
    playground: () => `<path d="M14 92 V40 M34 92 V40" stroke="${INK}" stroke-width="4"/><path d="M14 46 h20" stroke="${INK}" stroke-width="4"/><path d="M34 44 L72 90" stroke="#e53935" stroke-width="10" stroke-linecap="round"/><path d="M60 92 L70 40 L94 40 L98 92" fill="none" stroke="#3b82f6" stroke-width="4"/><path d="M82 40 V70" stroke="${INK}" stroke-width="2"/><rect x="76" y="70" width="12" height="5" fill="#f5c518"/>`,
    'soccer field': () => `<rect x="2" y="66" width="96" height="26" fill="#6cc04a" ${SW}/><path d="M50 66 v26" stroke="#fff" stroke-width="3"/><ellipse cx="50" cy="79" rx="9" ry="6" fill="none" stroke="#fff" stroke-width="3"/><path d="M6 62 V44 H20 V62" fill="none" stroke="#fff" stroke-width="3"/><path d="M6 62 V44 H20 V62" fill="none" stroke="${INK}" stroke-width="1.5"/>`,
  };
  const ALIAS = { girl: 'child', boy: 'child', kid: 'child', block: 'cube', blocks: 'cube', cubes: 'cube' };
  const COLW = { red: '#e53935', blue: '#3b82f6', yellow: '#f5c518', green: '#22a559', orange: '#f28c28', purple: '#8e5bd6', pink: '#ec4f9b', brown: '#9c6b3f', white: '#ffffff', black: '#333333' };
  const TOWER = k => /\b(cube|block)s?$/.test(lc(k));
  const SUPPORT = { table: 0.58, bench: 0.56, box: 0.54, log: 0.32, chair: 0.5, desk: 0.58, shelf: 0.6 };
  // where each picture's top is (a share of its box): a name over a half-hidden thing sits just over it
  const TOPF = { log: 0.6, plate: 0.72, pond: 0.66, road: 0.68, 'parking lot': 0.2, garden: 0.46, ducks: 0.55, hay: 0.46, box: 0.38, table: 0.36, bench: 0.36, fence: 0.26, 'soccer field': 0.42, cube: 0.12, roof: 0.38, cow: 0.26, hen: 0.3, playground: 0.38, park: 0.38, house: 0.12, school: 0.04 };
  const topOf = k => { const m = lc(k).match(/^(\w+)\s+(.+)$/), b = m && COLW[m[1]] ? m[2] : lc(k); return TOPF[ALIAS[b] || b] || 0.06; };
  const TILE = ['#e3f0fc', '#e6f4e3', '#fff1de', '#f1e6f7', '#fde6ee', '#ddf3f5', '#f4efe0'];
  function pic(kind, x, y, s) {
    let k0 = lc(kind), cw = null; const m = k0.match(/^(\w+)\s+(.+)$/); if (m && COLW[m[1]]) { cw = COLW[m[1]]; k0 = m[2]; }
    const k = ALIAS[k0] || k0, T2 = (window.AwsajTools2 || {}).ICON || {};
    let c = cw || (P1 && P1.kindCol ? P1.kindCol(k) : '#f28c28');
    // blue is the answer's color: a thing with no color word that comes out blue (a ball) is drawn red
    if (!cw) { const h = /^#([0-9a-f]{6})$/i.exec(String(c).trim()); if (h) { const v = parseInt(h[1], 16), r = v >> 16, gg = (v >> 8) & 255, b = v & 255; if (b > r + 40 && b > gg) c = '#e53935'; } }
    const body = OWN[k] ? OWN[k](cw ? c : k === 'cat' ? '#f28c28' : k === 'dog' ? '#c98a4a' : k === 'bird' ? '#4a90e2' : c) : T2[k] ? T2[k](c) : null;
    if (body) return `<svg x="${x}" y="${y}" width="${s}" height="${s}" viewBox="0 0 100 100" overflow="visible">${body}</svg>`;
    if (P1 && P1.hasKind && P1.hasKind(k)) return P1.pic(k, c, x, y, s);
    return `<g><rect x="${x + s * 0.06}" y="${y + s * 0.42}" width="${s * 0.88}" height="${s * 0.4}" rx="10" fill="#fff" ${SW}/><text x="${x + s / 2}" y="${y + s * 0.68}" text-anchor="middle" font-size="${Math.min(24, s * 0.88 / Math.max(3, k.length) * 1.6)}" font-weight="800" fill="${INK}">${esc(kind)}</text></g>`;
  }
  const pairs = v => (Array.isArray(v) ? v : []).filter(p => Array.isArray(p) && p.length >= 2).map(p => [+p[0], +p[1]]).filter(p => p.every(Number.isFinite));

  /* ---------------- the set-up */
  function parse(cfg) {
    cfg = cfg || {};
    const raw = (Array.isArray(cfg.items) ? cfg.items : []).filter(x => Array.isArray(x) && x.length >= 3);
    const C = clamp(parseInt(cfg.cols, 10) || Math.max(1, ...raw.map(x => +x[0] + 1)), 1, 10), R = clamp(parseInt(cfg.rows, 10) || Math.max(1, ...raw.map(x => +x[1] + 1)), 1, 8);
    const items = raw.map((x, i) => ({ x: clamp(Math.round(+x[0]) || 0, 0, C - 1), y: clamp(Math.round(+x[1]) || 0, 0, R - 1), k: String(x[2]), i }));
    const view = cfg.view === 'both' ? 'both' : /^(above|top)$/.test(lc(cfg.view)) ? 'top' : 'side', copy = !!cfg.copy;
    return { items, C, R, view, copy, top: view !== 'side' || copy, words: !!cfg.words, from: lc(cfg.from) === 'back' ? 'back' : 'front', hasFrom: !!cfg.from,
      route: pairs(cfg.route).filter(p => p[0] >= 0 && p[1] >= 0 && p[0] < C && p[1] < R), placed: {}, lit: [], ylit: [], pick: -1, eyeLit: false, word: '', done: false };
  }
  // the position word for item b next to item a, as seen from s.from (null: no single word)
  function relation(s, a, b) {
    const dep = it => s.from === 'front' ? it.y : s.R - 1 - it.y, col = it => s.from === 'front' ? it.x : s.C - 1 - it.x;
    const dd = dep(b) - dep(a), dx = col(b) - col(a);
    if (!dd && !dx) return SUPPORT[lc(a.k)] != null ? 'on' : null;
    if (!dx) return dd < 0 ? 'in front of' : 'behind';
    if (!dd) return dx > 0 ? 'to the right of' : 'to the left of';
    return null;
  }
  function question(s) {
    if (s.view === 'both' || s.items.length < 2 || s.items.length > 3) return null;
    const a = s.items[0], b = s.items[s.items.length - 1];
    if (s.items.slice(1, -1).some(it => it.x !== a.x || it.y !== a.y)) return null;
    const w = relation(s, a, b); return w ? { a: a.i, b: b.i, w } : null;
  }

  /* ---------------- layout: the side view alone, or the side view over the top view (and the tray under them) */
  function layout(s) {
    const tray = s.copy ? 132 : 0;
    if (!s.top) return { W: 820, H: 430, side: { x: 0, y: 0, w: 820, h: 430 } };
    if (s.view === 'top') { const q = Math.floor(Math.min(110, 820 / s.C, 600 / s.R)), th = q * s.R + 104; return { W: 900, H: th + tray, topP: { x: 0, y: 0, w: 900, h: th }, tray: tray && { x: 0, y: th, w: 900, h: tray } }; }
    const W = 900, sh = 340, q = Math.floor(Math.min(100, (W - 80) / s.C, (980 - sh - 104 - tray) / s.R)), th = q * s.R + 104;
    return { W, H: sh + th + tray, side: { x: 0, y: 0, w: W, h: sh }, topP: { x: 0, y: sh, w: W, h: th }, tray: tray && { x: 0, y: sh + th, w: W, h: tray } };
  }
  function topGeo(s, P) {
    const eye = 54, q = Math.floor(Math.min(130, (P.w - 40) / s.C, (P.h - 50 - eye - 10) / s.R)), gw = q * s.C, gh = q * s.R;
    const x0 = P.x + (P.w - gw) / 2, y0 = P.y + 46 + (s.from === 'back' ? eye : 0);
    return { q, gw, gh, x0, y0, cx: x => x0 + (x + 0.5) * q, cy: y => y0 + (s.R - 1 - y + 0.5) * q, eye };
  }
  const isPlaced = (s, ctx, i) => !s.copy || !!s.placed[i] || s.all;

  function eyeSVG(cx, cy, r, lit, flip) {
    const w = r, h = r * 0.62;
    return `<g data-eye="1" class="w2-hit"><circle cx="${cx}" cy="${cy}" r="${r + 6}" fill="${lit ? C_O : '#fff'}" stroke="${lit ? C_OB : '#b9c2cc'}" stroke-width="3"/>` +
      `<path d="M${cx - w} ${cy} Q${cx} ${cy - h * 1.6} ${cx + w} ${cy} Q${cx} ${cy + h * 1.6} ${cx - w} ${cy}z" fill="#fff" ${SW}/><circle cx="${cx}" cy="${cy + (flip ? -2 : 2)}" r="${r * 0.32}" fill="#3b6fb6" stroke="${INK}" stroke-width="2"/><circle cx="${cx}" cy="${cy + (flip ? -2 : 2)}" r="${r * 0.13}" fill="${INK}"/></g>`;
  }

  /* ---------------- drawing */
  function sideSVG(ctx, s, P) {
    const show = ctx.mode === 'show', gt = P.y + P.h * (s.top ? 0.36 : 0.3), gb = P.y + P.h - 16, R = s.R, C = s.C;
    let g = `<rect x="${P.x}" y="${P.y}" width="${P.w}" height="${gt - P.y}" fill="#eef6fd"/><rect x="${P.x}" y="${gt}" width="${P.w}" height="${P.y + P.h - gt}" fill="#e4efd4"/>`;
    g += `<text x="${P.x + 18}" y="${P.y + 32}" font-size="24" font-weight="800" fill="${GREY}">${cap(s.from)} view</text>`;
    const dep = it => s.from === 'front' ? it.y : R - 1 - it.y, col = it => s.from === 'front' ? it.x : C - 1 - it.x;
    const cw = (P.w - 40) / C, z0 = Math.min(cw * 0.9, P.h * 0.38, 180), mid = P.x + P.w / 2;
    let base = d => gb - 8 - (R > 1 ? d * (gb - 8 - gt - 26) / (R - 1) : 0), sc = d => R > 1 ? 1 - 0.5 * d / (R - 1) : 1;
    let xAt = (c, d) => { const x = P.x + 20 + (c + 0.5) * cw; return mid + (x - mid) * (R > 1 ? 1 - 0.22 * d / (R - 1) : 1); };
    // "in front of" / "behind" (one thing behind the other): both on one ground line; the back one bigger and peeking out,
    // the front one a bit lower, over its lower front (far up the picture would read as "on")
    const Q0 = !s.top && question(s);
    if (Q0 && (Q0.w === 'in front of' || Q0.w === 'behind')) {
      const ds = [Q0.a, Q0.b].map(i => dep(s.items.find(it => it.i === i))), d0 = Math.min(...ds), d1 = Math.max(...ds), t = d => d1 > d0 ? clamp((d - d0) / (d1 - d0), 0, 1) : 0;
      base = d => gb - 8 - t(d) * z0 * 0.2; sc = d => 0.74 + 0.26 * t(d); xAt = c => P.x + 20 + (c + 0.5) * cw;
    }
    // the cells, far first; in a cell: a support first, the things on it after
    const cells = {}; s.items.forEach(it => { const key = it.x + '_' + it.y; (cells[key] = cells[key] || []).push(it); });
    const order = Object.values(cells).sort((A, Bc) => dep(Bc[0]) - dep(A[0]));
    const labs = [], spots = {};
    order.forEach(L => {
      const d = dep(L[0]), z = z0 * sc(d), cx = xAt(col(L[0]), d), by = base(d), sup = SUPPORT[lc(L[0].k)];
      const place = (it, x, y, zz) => {
        const lit = s.lit.includes(it.i), yl = s.ylit.includes(it.i), hl = lit ? [C_O, C_OB] : yl ? [C_Y, C_YB] : null;
        spots[it.i] = { x, y, z: zz };
        g += `<g data-it="${it.i}">${hl ? `<rect x="${x - zz / 2 - 6}" y="${y - zz - 4}" width="${zz + 12}" height="${zz + 12}" rx="14" fill="${hl[0]}" fill-opacity=".45" stroke="${hl[1]}" stroke-width="4"/>` : `<rect class="w2-hit" x="${x - zz / 2}" y="${y - zz}" width="${zz}" height="${zz}" fill="transparent"/>`}${pic(it.k, x - zz / 2, y - zz * 0.92, zz)}</g>`;
        // the name under it, or over it when a thing in front of it would cover the name
        const hid = s.items.some(o => o.i !== it.i && col(o) === col(it) && dep(o) < dep(it));
        if (!s.top || lit || yl) labs.push([it, x, hid ? y - zz * 0.92 + zz * topOf(it.k) - 18 : y + 22]);
      };
      if (L.length > 1 && L.every(it => TOWER(it.k))) {
        // a tower: each cube on the one before
        L.forEach((it, k) => place(it, cx, by - k * z * 0.6, z * 0.9));
      } else if (sup != null && L.length > 1) {
        place(L[0], cx, by, z);
        const rest = L.slice(1), zz = z * 0.55;
        rest.forEach((it, k) => place(it, cx + (k - (rest.length - 1) / 2) * zz * 0.9, by - z * sup + zz * 0.06, zz));
      } else {
        const n = L.length, zz = n > 1 ? z * 0.72 : z;
        L.forEach((it, k) => place(it, cx + (k - (n - 1) / 2) * zz * 0.82, by, zz));
      }
    });
    // names (white tags), the position word (blue, last step)
    labs.forEach(([it, x, y]) => { const t = it.k, fs = 20, w = t.length * fs * 0.56 + 16; g += `<g pointer-events="none"><rect x="${x - w / 2}" y="${y - 16}" width="${w}" height="28" rx="8" fill="#fff" fill-opacity=".92" stroke="#cfd6df" stroke-width="2"/><text x="${x}" y="${y + 3}" text-anchor="middle" dominant-baseline="middle" font-size="${fs}" font-weight="800" fill="${INK}">${esc(t)}</text></g>`; });
    if (s.word && (s.done || s.all)) {
      const Q = question(s), a = Q && spots[Q.a], b = Q && spots[Q.b];
      if (a && b) {
        const x = clamp((a.x + b.x) / 2, P.x + 120, P.x + P.w - 120), y = Math.max(P.y + 70, Math.min(a.y - a.z, b.y - b.z) - 64), w = s.word.length * 15 + 34;
        g += `<g pointer-events="none"><rect x="${x - w / 2}" y="${y - 24}" width="${w}" height="46" rx="12" fill="#fff" stroke="${BLUE}" stroke-width="4"/><text x="${x}" y="${y + 1}" text-anchor="middle" dominant-baseline="middle" font-size="26" font-weight="900" fill="${BLUE}">${esc(s.word)}</text></g>`;
      }
    }
    // the eye (side view alone: in the corner, with words); tap it to look from the other side
    if (!s.top) g += eyeSVG(P.x + 46, P.y + P.h - 44, 22, s.eyeLit, false) + `<text x="${P.x + 82}" y="${P.y + P.h - 36}" font-size="22" font-weight="800" fill="${INK}" pointer-events="none">From the ${s.from}</text>`;
    return g;
  }
  function topSVG(ctx, s, P) {
    const T = topGeo(s, P), q = T.q;
    let g = `<rect x="${P.x}" y="${P.y}" width="${P.w}" height="${P.h}" fill="#f7f9fb"/><text x="${P.x + 18}" y="${P.y + 32}" font-size="24" font-weight="800" fill="${GREY}">Top view</text>`;
    for (let x = 0; x < s.C; x++) for (let y = 0; y < s.R; y++) {
      const hot = s.pick >= 0 && !s.placed[s.pick];
      g += `<rect data-cell="${x}_${y}" x="${T.x0 + x * q}" y="${T.y0 + (s.R - 1 - y) * q}" width="${q}" height="${q}" fill="${(x + y) % 2 ? '#eef3e6' : '#f6f9f0'}" stroke="${hot ? '#9aa5b1' : '#cfd6df'}" stroke-width="2"${hot ? ' stroke-dasharray="6 5"' : ''}/>`;
    }
    g += `<rect x="${T.x0}" y="${T.y0}" width="${T.gw}" height="${T.gh}" fill="none" stroke="${INK}" stroke-width="3" pointer-events="none"/>`;
    // the route (an orange dashed path from its start)
    if (s.route.length > 1) g += `<polyline points="${s.route.map(p => T.cx(p[0]) + ',' + T.cy(p[1])).join(' ')}" fill="none" stroke="${C_OB}" stroke-width="7" stroke-dasharray="14 10" stroke-linecap="round" stroke-linejoin="round" pointer-events="none"/><circle cx="${T.cx(s.route[0][0])}" cy="${T.cy(s.route[0][1])}" r="10" fill="${C_OB}" pointer-events="none"/>`;
    // the tiles: flat, with the thing's picture and name; things in one square share it
    const cells = {}; s.items.forEach(it => { if (isPlaced(s, ctx, it.i)) { const k = it.x + '_' + it.y; (cells[k] = cells[k] || []).push(it); } });
    Object.values(cells).forEach(L => g += L.map((it, k) => tileSVG(s, it, T.x0 + it.x * q + 5 + k * (q - 10) / L.length, T.y0 + (s.R - 1 - it.y) * q + 5, (q - 10) / L.length - (L.length > 1 ? 3 : 0), q - 10)).join(''));
    // the eye: in front (under the grid) or at the back (over it); row 0 stays nearest the front
    const ex = T.x0 + T.gw / 2, ey = s.from === 'back' ? T.y0 - T.eye / 2 - 2 : T.y0 + T.gh + T.eye / 2 + 4;
    g += eyeSVG(ex, ey, 20, s.eyeLit, s.from === 'back') + `<text x="${ex + 36}" y="${ey + 8}" font-size="20" font-weight="800" fill="${GREY}" pointer-events="none">${s.from}</text>`;
    return g;
  }
  function tileSVG(s, it, x, y, w, h, tray) {
    const lit = s.lit.includes(it.i) || s.pick === it.i, yl = s.ylit.includes(it.i), f = lit ? C_O : yl ? C_Y : TILE[it.i % TILE.length], st = lit ? C_OB : yl ? C_YB : '#9aa5b1';
    const z = Math.min(w * 0.8, h * 0.58), fs = Math.max(11, Math.min(20, w / Math.max(3, it.k.length) * 1.7));
    return `<g data-${tray ? 'tray' : 'it'}="${it.i}"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="10" fill="${f}" stroke="${st}" stroke-width="${lit || yl ? 4 : 2.5}"/>${pic(it.k, x + (w - z) / 2, y + 4, z)}` +
      `<text x="${x + w / 2}" y="${y + h - 10}" text-anchor="middle" font-size="${fs}" font-weight="800" fill="${INK}" pointer-events="none">${esc(it.k)}</text></g>`;
  }
  function traySVG(ctx, s, P) {
    const left = s.items.filter(it => !isPlaced(s, ctx, it.i));
    let g = `<rect x="${P.x}" y="${P.y}" width="${P.w}" height="${P.h}" fill="#fffdf6"/><line x1="${P.x}" y1="${P.y}" x2="${P.x + P.w}" y2="${P.y}" stroke="#e1e6ec" stroke-width="3"/>`;
    if (!left.length) return g + `<text x="${P.x + P.w / 2}" y="${P.y + P.h / 2 + 8}" text-anchor="middle" font-size="24" font-weight="800" fill="${GREY}">Every thing is on the map.</text>`;
    const tw = Math.min(118, (P.w - 40) / left.length - 10), tot = left.length * (tw + 10) - 10; let x = P.x + (P.w - tot) / 2;
    left.forEach(it => { g += tileSVG(s, it, x, P.y + 16, tw, P.h - 30, true); x += tw + 10; });
    return g;
  }

  const def = {
    key: 'topview', title: 'Side and top view', icon: '👁️', place: 'tab', kit: 'Shapes', headH: 0, winId: 'p-topview', ctrlAt: 'under',
    winW: (ctx, AW) => Math.min(AW * 0.62, 960),
    init(cfg) { return parse(cfg); },
    fix(ctx) { const s = ctx.s; s.rev = s.rev || {}; s.placed = s.placed || {}; s.lit = s.lit || []; s.ylit = s.ylit || []; },
    hideAnswer(cfg) { return Object.assign({}, cfg); },
    read() { return []; },
    controls(ctx) {
      const s = ctx.s;
      return [{ t: 'btn', k: 'clear', label: 'Start again', ic: 'rotate-ccw', clear: true, run: () => { const n = JSON.parse(ctx.start || 'null'); if (n) Object.keys(n).forEach(k => { if (k !== 'ink') s[k] = n[k]; }); s.all = false; } }];
    },
    shows(ctx) {
      const s = ctx.s, out = [];
      s.items.forEach(it => { if ((s.top && isPlaced(s, ctx, it.i)) || (s.copy) || (!s.top) || s.lit.includes(it.i)) out.push(it.k); });
      if (s.word && (s.done || s.all)) out.push(s.word);
      out.push(s.from);
      return [...new Set(out)];
    },
    steps(ctx) { const p = def.demo(ctx, {}); return p ? p.steps.map(x => ({ say: x.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), run: x.run })) : []; },
    demo(ctx) {
      const s0 = JSON.parse(ctx.start || 'null'); if (!s0) return null;
      const Q = question(s0); if (!Q) return null;
      const a = s0.items[Q.a].k, b = s0.items[Q.b].k, w = Q.w, back = s0.from === 'back';
      const WHY = { 'in front of': `The ${b} is closer to us.`, behind: `The ${a} is closer to us. The ${b} is farther away.`, on: `The ${b} sits on top of the ${a}.`,
        'to the right of': back ? 'We look from the back, so left and right swap.' : `The ${b} is on our right side.`, 'to the left of': back ? 'We look from the back, so left and right swap.' : `The ${b} is on our left side.` };
      const why = back && (w === 'in front of' || w === 'behind') ? `We look from the back. ${WHY[w]}` : WHY[w];
      const steps = [
        { say: `Find the ${a}.`, run: S => { S.ylit = [Q.a]; S.lit = []; S.placed[Q.a] = true; S.items.forEach(it => { if (it.x === S.items[Q.a].x && it.y === S.items[Q.a].y && it.i !== Q.b) S.placed[it.i] = true; }); } },
        { say: `Look from the ${s0.from}. Find the ${b}.`, run: S => { S.lit = [Q.b]; S.eyeLit = true; S.placed[Q.b] = true; } },
        { say: `The ${b} is ${SP('a', w)} the ${a}.` + TK.EQ.end(why, `The ${b} is ${B(w)} the ${a}.`), run: S => { S.eyeLit = false; S.word = w; S.done = true; } },
      ];
      return { eq: d => `<span class="eq-op">The ${esc(b)} is</span>${TK.EQ.a(w, d)}<span class="eq-op">the ${esc(a)}.</span>`, steps, hint: s0.copy ? 'Drag each tile onto the top view.' : 'Tap a thing. Tap the eye to look from the other side.', hidden: true };
    },
    draw(ctx) {
      const s = ctx.s, L = layout(s);
      let g = L.side ? sideSVG(ctx, s, L.side) : '';
      if (L.topP) g += topSVG(ctx, s, L.topP);
      if (L.tray) g += traySVG(ctx, s, L.tray);
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${L.W} ${L.H}" xmlns="${NS}" role="img" aria-label="Side view${s.top ? ' and top view' : ''}">${g}</svg>`;
      size(ctx, L.W, L.H);
    },
    parts: '[data-it], [data-tray], [data-eye], [data-cell]',
    partLabel: (ctx, el) => el.dataset.eye ? 'The eye: look from the other side' : el.dataset.cell ? 'A square' : el.dataset.tray ? 'A tile to put on the map' : 'A thing',
    // put item i on square (x, y): it, or a thing with the same name that belongs there; false = wrong square
    place(ctx, i, x, y) {
      const s = ctx.s, k = lc(s.items[i].k), j = s.items.find(it => !s.placed[it.i] && lc(it.k) === k && it.x === x && it.y === y);
      if (!j) { ctx.toast('Look at the side view again.'); s.pick = -1; ctx.draw(); return false; }
      ctx.act(() => { s.placed[j.i] = true; s.pick = -1; s.lit = []; });
      return true;
    },
    tap(ctx, el) {
      if (ctx.mode === 'show') return;
      const s = ctx.s, q = x => el.closest && el.closest(x), eye = q('[data-eye]'), tr = q('[data-tray]'), it = q('[data-it]'), cell = q('[data-cell]');
      if (eye) return ctx.act(() => { s.from = s.from === 'front' ? 'back' : 'front'; });
      if (tr) { const i = +tr.dataset.tray; return ctx.act(() => { s.pick = s.pick === i ? -1 : i; s.lit = s.pick >= 0 ? [i] : []; }); }
      if (it) { const i = +it.dataset.it; return ctx.act(() => { s.lit = s.lit.includes(i) ? [] : [i]; s.pick = -1; }); }
      if (cell && s.copy && s.pick >= 0) { const [x, y] = cell.dataset.cell.split('_').map(Number); return def.place(ctx, s.pick, x, y); }
    },
    mount(ctx) {
      if (!window.AwsajW1 || !window.AwsajW1.gestures) return;
      const cellAt = p => { const s = ctx.s, L = layout(s); if (!L.topP) return null; const T = topGeo(s, L.topP), x = Math.floor((p[0] - T.x0) / T.q), y = s.R - 1 - Math.floor((p[1] - T.y0) / T.q); return x >= 0 && y >= 0 && x < s.C && y < s.R ? [x, y] : null; };
      window.AwsajW1.gestures(ctx, {
        grab: el => { if (ctx.mode === 'show') return null; const t = el.closest && el.closest('[data-tray]'); return t ? { i: +t.dataset.tray } : null; },
        over: (ref, p) => { const c = cellAt(p); return { text: c ? `Put the ${ctx.s.items[ref.i].k} here` : ctx.s.items[ref.i].k, go: !!c }; },
        drop: (ref, p) => { const c = cellAt(p); if (!c) return ctx.draw(); def.place(ctx, ref.i, c[0], c[1]); },
        noRing: () => true,
      });
    },
    summary: ctx => ({ from: ctx.s.from, view: ctx.s.view, copy: ctx.s.copy, placed: Object.keys(ctx.s.placed).length, items: ctx.s.items.length, lit: ctx.s.lit }),
    help: [{ demo: 'tap', say: 'Tap a thing: it lights in both views. Tap the eye to look from the other side.', show: () => ({ tap: true, pts: [] }) }],
    tips: ['Ask "What is closest to us? What is farthest away?"', 'Swap the eye to the back: ask what is in front now.'],
    coach: [HELPBTN],
    relation, question,
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { topview: ['👁️ Side and top view', c => TK.open('topview', c)] });
})();
