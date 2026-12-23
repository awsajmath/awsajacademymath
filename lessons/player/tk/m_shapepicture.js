/* Kit tool: shapepicture (Shape picture). New tool (Job 3, 13 Dec; design: Fable 5.2 brief 6). Home tool: tk/shapes2d.js (look
   only; that file stays as it is).
   What it does: a picture built from flat colored shapes with dark outlines (house, rocket, boat, dog, flower, tree, car, or the
   lesson's own grid of shapes). Describe it (name and count the shapes, or say where a shape is: above, below, next to,
   between), lift its outlines, copy it from a tray of loose shapes, find the missing shape, or spot what changed between two
   pictures (left in a yellow frame = the start).
   Why it was made: 124 lesson set-ups (4 lessons) name shapepicture, and the 2D shapes tool cannot build a picture.
   Set-up keys: { picture: 'house' | 'rocket' | 'boat' | 'dog' | 'flower' | 'tree' | 'car' | [{ name, x, y }, ...] (a grid:
   x across, y down from the top), mode: 'describe' | 'outline' | 'copy' | 'spot' | 'missing', diff: { shape, kind: 'turned' |
   'missing' | 'swapped' }, ask: 'between' | 'next to the circle' | 'above the square' | 'below' | 'orange square' |
   'draw a triangle above' ..., colors: true }.
   Touch (Try it): describe: tap a shape = its name and a count badge. outline: tap a shape = it lights and lifts. copy and
   missing: drag a shape from the tray onto the picture (or tap it, then tap its place); a wrong shape slides back. spot: tap
   the shape that is different in the right picture (a tick on each shape that is the same).
   Show me: count or name the shapes, the position word, the missing shape, or the changed shape, in blue. No Show me for
   copy, outline, a grid with no ask, or spot with no difference (nothing to find). */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, NS, HELPBTN, size } = TK.util;
  const C_Y = '#fde68a', C_YB = '#d4a514', C_O = '#ffd8b5', C_OB = '#e07a1f', BLUE = '#1857b8', INK = '#1d2733', GREY = '#8a93a0';
  const SP = (c, x) => `<span class="dm-${c}">${esc(x)}</span>`;
  const B = x => `<b>${esc(x)}</b>`;
  const lc = w => String(w == null ? '' : w).trim().toLowerCase();
  const cap = w => String(w).charAt(0).toUpperCase() + String(w).slice(1);
  const NUMW = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten'];
  const plural = (n, w) => `${n} ${n === 1 ? w : w + 's'}`;
  const aan = w => (/^[aeiou]/i.test(w) ? 'an ' : 'a ') + w;

  /* ---------------- the pictures (a 400 x 400 box): each part is a shape with a color and the part's name */
  const RED = '#e5484d', YEL = '#f5c518', BLU = '#4a90e2', GRN = '#3fae5a', BRN = '#9c6b3f', ORG = '#f28c28', PUR = '#8e5bd6', GRY = '#cfd6de', TAN = '#f6c26b';
  const P = (n, x, y, w, h, c, part, o = {}) => Object.assign({ n, x, y, w, h, c, part, rot: 0 }, o);
  const PICS = {
    house: () => [P('square', 90, 180, 220, 210, TAN, 'wall'), P('triangle', 66, 50, 268, 130, RED, 'roof'), P('circle', 160, 240, 80, 80, BLU, 'window')],
    rocket: () => [P('triangle', 92, 256, 62, 90, RED, 'fin'), P('triangle', 246, 256, 62, 90, RED, 'fin'), P('rectangle', 150, 110, 100, 236, GRY, 'body'),
      P('triangle', 150, 14, 100, 96, RED, 'top'), P('circle', 172, 150, 56, 56, BLU, 'window')],
    boat: () => [P('rectangle', 192, 40, 16, 236, BRN, 'mast'), P('triangle', 210, 56, 120, 196, YEL, 'sail', { right: true }), P('trapezoid', 50, 276, 300, 86, RED, 'bottom', { inv: true })],
    dog: () => [P('rectangle', 30, 150, 74, 18, BRN, 'tail', { rot: -30 }), P('rectangle', 100, 266, 22, 92, BRN, 'leg'), P('rectangle', 138, 266, 22, 92, BRN, 'leg'),
      P('rectangle', 230, 266, 22, 92, BRN, 'leg'), P('rectangle', 266, 266, 22, 92, BRN, 'leg'), P('rectangle', 90, 176, 210, 96, '#c98a4a', 'body'),
      P('triangle', 252, 54, 40, 50, BRN, 'ear'), P('triangle', 318, 54, 40, 50, BRN, 'ear'), P('circle', 250, 80, 116, 116, '#e0a96d', 'head')],
    flower: () => {
      const out = [P('rectangle', 191, 230, 18, 166, GRN, 'stem')];
      for (let k = 0; k < 6; k++) { const a = k * 60, r = 100, cx = 200 + r * Math.sin(a * Math.PI / 180), cy = 134 - r * Math.cos(a * Math.PI / 180); out.push(P('triangle', cx - 27, cy - 30, 54, 60, k % 2 ? '#ec4f9b' : PUR, 'petal', { rot: a })); }
      out.push(P('circle', 146, 80, 108, 108, YEL, 'middle'));
      return out;
    },
    tree: () => [P('rectangle', 172, 282, 56, 108, BRN, 'trunk'), P('triangle', 80, 150, 240, 150, GRN, 'leaves'), P('triangle', 104, 30, 192, 150, '#2f9e44', 'leaves')],
    car: () => [P('trapezoid', 96, 96, 208, 90, RED, 'top'), P('rectangle', 26, 184, 348, 96, RED, 'body'), P('square', 128, 116, 58, 58, '#dff1ff', 'window'),
      P('square', 214, 116, 58, 58, '#dff1ff', 'window'), P('circle', 64, 236, 96, 96, '#3a4654', 'wheel'), P('circle', 240, 236, 96, 96, '#3a4654', 'wheel')],
  };
  const PICWORD = { house: ['house', 'houses'], rocket: ['rocket', 'rockets'], boat: ['boat', 'boats'], dog: ['dog', 'dogs'], flower: ['flower', 'flowers'], tree: ['tree', 'trees'], car: ['car', 'cars'] };
  // a grid picture: one shape a cell (130 units), colors by name (a second shape of a name gets the next color)
  const GC = 130;
  const COLW = { red: RED, yellow: YEL, blue: BLU, green: GRN, orange: ORG, purple: PUR, brown: BRN, pink: '#ec4f9b' };
  const BYNAME = { triangle: ['red', 'purple', 'orange'], square: ['blue', 'orange', 'purple'], circle: ['yellow', 'purple', 'orange'], rectangle: ['green', 'orange', 'purple'] };
  function gridParts(list, ask) {
    const seen = {}, parts = list.filter(q => q && q.name).map(q => {
      const n = lc(q.name), k = seen[n] = (seen[n] || 0) + 1, cw = (BYNAME[n] || ['orange', 'purple', 'green'])[(k - 1) % 3];
      const w = n === 'rectangle' ? 108 : 92, h = n === 'rectangle' ? 64 : 92, x = (+q.x || 0) * GC, y = (+q.y || 0) * GC;
      return P(n, x + (GC - w) / 2, y + (GC - h) / 2, w, h, COLW[cw], n, { gx: +q.x || 0, gy: +q.y || 0, cw });
    });
    // a color the ask names ("orange square"): the first shape of that name gets it
    const m = lc(ask).match(/\b(red|yellow|blue|green|orange|purple|pink|brown)\s+(triangle|square|circle|rectangle)\b/);
    if (m) {
      const t = parts.find(p => p.n === m[2]);
      if (t && t.cw !== m[1]) { const o = parts.find(p => p.cw === m[1] && p !== t); if (o) { o.cw = t.cw; o.c = t.c; } t.cw = m[1]; t.c = COLW[m[1]]; }
    }
    return parts;
  }

  /* ---------------- drawing one shape (in picture units) */
  function pts(p) {
    const { x, y, w, h } = p;
    if (p.n === 'triangle') return p.right ? [[x, y], [x + w, y + h], [x, y + h]] : [[x + w / 2, y], [x + w, y + h], [x, y + h]];
    if (p.n === 'trapezoid') return p.inv ? [[x, y], [x + w, y], [x + w * 0.84, y + h], [x + w * 0.16, y + h]] : [[x + w * 0.2, y], [x + w * 0.8, y], [x + w, y + h], [x, y + h]];
    return null;
  }
  const cen = p => [p.x + p.w / 2, p.y + p.h / 2];
  function shapeSVG(p, o = {}) {
    const [cx, cy] = cen(p), rot = p.rot ? ` transform="rotate(${p.rot} ${cx} ${cy})"` : '';
    const at = `fill="${o.fill || p.c}" stroke="${o.stroke || INK}" stroke-width="${o.sw || 3.5}" stroke-linejoin="round"${o.dash ? ` stroke-dasharray="${o.dash}"` : ''}${o.op != null ? ` fill-opacity="${o.op}"` : ''}`;
    if (p.n === 'circle') return `<ellipse cx="${cx}" cy="${cy}" rx="${p.w / 2}" ry="${p.h / 2}" ${at}${rot}/>`;
    const q = pts(p);
    if (q) return `<polygon points="${q.map(a => a.map(v => +v.toFixed(1)).join(',')).join(' ')}" ${at}${rot}/>`;
    return `<rect x="${p.x}" y="${p.y}" width="${p.w}" height="${p.h}" ${at}${rot}/>`;
  }
  // a shape fitted in a box (the tray)
  function shapeIn(p, x, y, s, o) {
    const k = Math.min(s / p.w, s / p.h, 1.1), q = Object.assign({}, p, { x: x + (s - p.w * k) / 2, y: y + (s - p.h * k) / 2, w: p.w * k, h: p.h * k });
    return shapeSVG(q, o);
  }

  /* ---------------- the set-up */
  const SWAP = { circle: 'square', square: 'circle', triangle: 'circle', rectangle: 'circle', trapezoid: 'rectangle' };
  function parse(cfg) {
    const named = typeof cfg.picture === 'string' && PICS[lc(cfg.picture)] ? lc(cfg.picture) : null;
    const grid = Array.isArray(cfg.picture);
    const parts = named ? PICS[named]() : grid ? gridParts(cfg.picture, cfg.ask) : PICS.house();
    const pic = named || (grid ? null : 'house');
    let m = lc(cfg.mode) || 'describe'; if (!['describe', 'outline', 'copy', 'spot', 'missing'].includes(m)) m = 'describe';
    const s = { m, pic, grid, parts, ask: String(cfg.ask || ''), colors: !!cfg.colors, seen: [], tick: {}, found: false, placed: {}, sel: -1, lit: [], ref: [], fin: false, lift: -1 };
    // the box the picture fills
    if (grid) { const X = Math.max(...parts.map(p => p.gx), 0) + 1, Y = Math.max(...parts.map(p => p.gy), 0) + 1; s.box = [X * GC, Y * GC]; } else s.box = [400, 400];
    // a "draw a triangle above" ask: place a new shape next to the picture's shape
    const dr = lc(s.ask).match(/^draw an? (triangle|square|circle|rectangle) (above|below|next to)/);
    if (dr && grid && parts.length) {
      const ref = parts[0], dy = dr[2] === 'above' ? -1 : dr[2] === 'below' ? 1 : 0, dx = dr[2] === 'next to' ? 1 : 0;
      const gx = ref.gx + dx, gy = ref.gy + dy, np = gridParts([{ name: dr[1], x: Math.max(0, gx), y: Math.max(0, gy) }], '')[0];
      if (gy < 0) { s.parts.forEach(p => { p.y += GC; p.gy += 1; }); np.y = (GC - np.h) / 2; np.gy = 0; }
      s.m = 'place'; s.want = np; s.word = dr[2]; s.refI = 0; s.box = [Math.max(s.box[0], (np.gx + 1) * GC), s.box[1] + (gy < 0 || gy >= s.box[1] / GC ? GC : 0)];
      s.tray = ['triangle', 'square', 'circle'].map(n => n === dr[1] ? np : gridParts([{ name: n, x: 0, y: 0 }], '')[0]);
      return s;
    }
    if (m === 'spot' || m === 'missing') {
      const d = cfg.diff && typeof cfg.diff === 'object' ? cfg.diff : null;
      let kind = d ? lc(d.kind) : m === 'missing' ? 'missing' : '';
      let i = -1;
      // the shape the diff names: the top one of that shape (the rocket's top triangle, not a fin)
      if (d && d.shape) parts.forEach((p, j) => { if (p.n === lc(d.shape) && (i < 0 || p.y < parts[i].y)) i = j; });
      if (m === 'missing' && i < 0) i = pic === 'dog' ? parts.findIndex(p => p.part === 'head') : pic === 'house' ? 1 : parts.length - 1;
      if (kind === 'turned' && i >= 0 && !['triangle', 'trapezoid', 'rectangle'].includes(parts[i].n)) kind = 'swapped';
      if (kind && i >= 0) s.diff = { i, kind, to: kind === 'swapped' ? SWAP[parts[i].n] || 'circle' : null };
      if (s.diff && s.diff.kind === 'missing' && m === 'missing') {
        const ans = parts[i].n, others = ['circle', 'square', 'triangle', 'rectangle'].filter(n => n !== ans).slice(0, 2);
        s.tray = [ans].concat(others).sort().map(n => n === ans ? parts[i] : P(n, 0, 0, n === 'rectangle' ? 110 : 90, n === 'rectangle' ? 64 : 90, n === 'circle' ? YEL : n === 'square' ? BLU : n === 'triangle' ? RED : GRN, n));
      }
    }
    if (m === 'copy') s.tray = parts.map((p, i) => i).sort((a, b) => ((a * 5 + 2) % 7) - ((b * 5 + 2) % 7) || a - b);
    if (m === 'describe') s.q = grid ? askOf(parts, s.ask) : countAsk(parts, pic);
    return s;
  }
  // the right picture of spot / missing: the start with the one change
  function copyParts(s) {
    return s.parts.map((p, i) => {
      if (!s.diff || s.diff.i !== i) return p;
      if (s.diff.kind === 'turned') return Object.assign({}, p, { rot: (p.rot || 0) + 180 });
      if (s.diff.kind === 'swapped') { const n = s.diff.to, sq = Math.min(p.w, p.h); return Object.assign({}, p, { n, c: ORG, x: p.x + (p.w - sq) / 2, y: p.y + (p.h - sq) / 2, w: sq, h: sq, right: false, inv: false }); }
      return null;
    });
  }
  // describe a named picture: the shape it has most of (more than 1), else how many shapes
  function countAsk(parts, pic) {
    const cnt = {}; parts.forEach(p => { cnt[p.n] = (cnt[p.n] || 0) + 1; });
    const ks = Object.keys(cnt).sort((a, b) => cnt[b] - cnt[a] || (a === 'circle' ? -1 : b === 'circle' ? 1 : 0));
    const k = ks[0];
    if (cnt[k] > 1) return { count: k, n: cnt[k], idx: parts.map((p, i) => i).filter(i => parts[i].n === k) };
    return { count: null, n: parts.length, idx: parts.map((p, i) => i) };
  }
  // a grid's ask: the shape it names, and the answer (a shape, or a position word)
  function askOf(parts, ask) {
    const a = lc(ask); if (!a || !parts.length) return null;
    const at = (x, y) => parts.findIndex(p => p.gx === x && p.gy === y);
    const colorOn = /\b(red|yellow|blue|green|orange|purple|pink|brown)\b/.test(a);
    const nm = i => colorOn ? `${parts[i].cw} ${parts[i].n}` : parts[i].n;
    const findN = n => parts.findIndex(p => p.n === n);
    let m;
    if (/^between/.test(a)) {
      const only = (a.match(/between the (\w+?)s?$/) || [])[1];
      const i = parts.findIndex(p => { const L = at(p.gx - 1, p.gy), R = at(p.gx + 1, p.gy); return L >= 0 && R >= 0 && (!only || (parts[L].n === only && parts[R].n === only)); });
      if (i < 0) return null;
      const L = at(parts[i].gx - 1, parts[i].gy), R = at(parts[i].gx + 1, parts[i].gy);
      const two = parts[L].n === parts[R].n ? `the ${parts[L].n}s` : `the ${nm(L)} and the ${nm(R)}`;
      return { kind: 'shape', ans: i, ref: [L, R], q: `Which shape is between ${two}?`, find: `Find ${two}.`, say: `The ${nm(i)} is between ${two}.`, why: 'It has a shape on each side.', ansT: nm(i) };
    }
    if ((m = a.match(/^(next to|above|below)(?: the (\w+))?$/))) {
      const w = m[1]; let r = m[2] ? findN(m[2]) : -1, i = -1;
      if (r < 0 && !m[2]) {           // "above" / "below" alone: the two shapes one over the other
        if (w === 'above') { i = parts.findIndex(p => at(p.gx, p.gy + 1) >= 0); if (i >= 0) r = at(parts[i].gx, parts[i].gy + 1); }
        else if (w === 'below') { i = parts.findIndex(p => at(p.gx, p.gy - 1) >= 0); if (i >= 0) r = at(parts[i].gx, parts[i].gy - 1); }
      } else if (r >= 0) {
        const g = parts[r];
        i = w === 'above' ? at(g.gx, g.gy - 1) : w === 'below' ? at(g.gx, g.gy + 1) : (at(g.gx + 1, g.gy) >= 0 ? at(g.gx + 1, g.gy) : at(g.gx - 1, g.gy));
      }
      if (i < 0 || r < 0) return null;
      const why = w === 'above' ? 'Above means higher up.' : w === 'below' ? 'Below means lower down.' : 'Next to means at the side.';
      return { kind: 'shape', ans: i, ref: [r], q: `Which shape is ${w} the ${nm(r)}?`, find: `Find the ${nm(r)}.`, say: `The ${nm(i)} is ${w} the ${nm(r)}.`, why, ansT: nm(i) };
    }
    // a shape named ("orange square", "the square"): where is it? next to (at its side) first, else above / below
    const mm = a.match(/(triangle|square|circle|rectangle)/); if (!mm) return null;
    const cw = (a.match(/\b(red|yellow|blue|green|orange|purple|pink|brown)\b/) || [])[1];
    const t = parts.findIndex(p => p.n === mm[1] && (!cw || p.cw === cw)); if (t < 0) return null;
    const g = parts[t]; let r = at(g.gx - 1, g.gy) >= 0 ? at(g.gx - 1, g.gy) : at(g.gx + 1, g.gy), w = 'next to';
    if (r < 0) { r = at(g.gx, g.gy - 1); w = 'below'; } if (r < 0) { r = at(g.gx, g.gy + 1); w = 'above'; }
    if (r < 0) return null;
    const why = w === 'next to' ? 'It is at the side of it.' : w === 'below' ? 'It is lower down.' : 'It is higher up.';
    return { kind: 'shape', ans: r, ref: [t], q: `The ${nm(t)} is ${w} the`, find: `Find the ${nm(t)}.`, say: `The ${nm(t)} is ${w} the ${nm(r)}.`, why, ansT: nm(r), pre: true };
  }

  /* ---------------- geometry: one big picture, or two side by side (and a tray under them) */
  function geo(s) {
    const two = ['spot', 'missing', 'copy'].includes(s.m) || (s.m === 'outline' && s.colors);
    const [bw, bh] = s.box, CS = two ? 400 : 500, k = Math.min(CS / bw, CS / bh, two ? 1.2 : 1.4), pw = bw * k, ph = bh * k;
    const tray = !s.fin && (s.m === 'copy' || s.m === 'missing' || s.m === 'place');
    const W = two ? Math.max(900, 2 * pw + 120) : Math.max(700, pw + 80), top = 40;
    const L = two ? [W / 2 - 30 - pw, top] : [(W - pw) / 2, top], R = two ? [W / 2 + 30, top] : null;
    const tn = tray ? s.tray.length : 0, ts = tn > 6 ? 72 : 96, tg = 16, tw = tn * ts + (tn - 1) * tg, ty = top + ph + 54;
    return { two, k, pw, ph, W, H: tray ? ty + ts + 30 : top + ph + 30, L, R, ts, ty, tray: j => [(W - tw) / 2 + j * (ts + tg), ty], tw };
  }
  const toSvg = (G, o, p) => { const [cx, cy] = cen(p); return [o[0] + cx * G.k, o[1] + cy * G.k]; };

  const def = {
    key: 'shapepicture', title: 'Shape picture', icon: '🏠', place: 'tab', kit: 'Shapes', headH: 0, winId: 'p-shapepicture', ctrlAt: 'under',
    winW: (ctx, AW) => Math.min(AW * 0.66, 980),
    init(cfg) { const s = parse(cfg || {}); s.k = (cfg || {}).k; s.rev = {}; return s; },
    fix(ctx) { const s = ctx.s; s.lit = s.lit || []; s.ref = s.ref || []; s.seen = s.seen || []; s.tick = s.tick || {}; s.placed = s.placed || {}; s.rev = s.rev || {}; },
    hideAnswer(cfg) { return Object.assign({}, cfg); },
    read() { return []; },
    controls(ctx) {
      const s = ctx.s;
      return [{ t: 'btn', k: 'clear', label: 'Start again', ic: 'rotate-ccw', clear: true, run: () => { const n = JSON.parse(ctx.start || 'null'); if (n) Object.keys(n).forEach(k => { if (k !== 'ink') s[k] = n[k]; }); s.all = false; } }];
    },
    shows(ctx) {
      const s = ctx.s, out = [];
      s.seen.forEach(i => { const p = s.parts[i]; out.push(p.n); out.push(String(s.seen.filter(j => s.parts[j].n === p.n).indexOf(i) + 1)); });
      return out;
    },
    steps(ctx) { const p = def.demo(ctx, {}); return p ? p.steps.map(x => ({ say: x.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), run: x.run })) : []; },
    demo(ctx, P) { const s0 = JSON.parse(ctx.start || 'null'), p = s0 ? plan(s0, P) : null, SM = window.AwsajSM; if (!p || !SM) return p; const d = SM.demo(ctx, Object.assign(p, { kind: s0.m })); return d && Object.assign(d, { hidden: true }); },
    draw(ctx) {
      const s = ctx.s, G = geo(s); let g = '';
      const frame = (o, col, w) => `<rect x="${o[0] - 14}" y="${o[1] - 14}" width="${G.pw + 28}" height="${G.ph + 28}" rx="18" fill="${col === C_YB ? '#fffbea' : '#fafbfc'}" stroke="${col}" stroke-width="${w}"/>`;
      const label = (G0, o, p, t, col, badge) => {
        const [x, y] = toSvg(G0, o, p), fs = 30, w = t.length * fs * 0.6 + 22;
        return `<g pointer-events="none"><rect x="${x - w / 2}" y="${y - 21}" width="${w}" height="42" rx="12" fill="#fff" stroke="${col}" stroke-width="2.5" opacity=".95"/><text x="${x}" y="${y + 10}" text-anchor="middle" font-size="${fs}" font-weight="800" fill="${col}">${esc(t)}</text>` +
          (badge ? `<circle cx="${x + w / 2}" cy="${y - 18}" r="15" fill="#fff" stroke="${col}" stroke-width="2.5"/><text x="${x + w / 2}" y="${y - 11}" text-anchor="middle" font-size="19" font-weight="800" fill="${col}">${badge}</text>` : '') + '</g>';
      };
      // a label next to a shape (above it, else beside it, else below), so it never hides the shape
      const labelNear = (G0, o, p, t, col) => {
        const [x, y] = toSvg(G0, o, p), fs = 30, w = t.length * fs * 0.6 + 22, a = (p.rot || 0) * Math.PI / 180;
        const hw = (Math.abs(p.w * Math.cos(a)) + Math.abs(p.h * Math.sin(a))) / 2 * G.k, hh = (Math.abs(p.w * Math.sin(a)) + Math.abs(p.h * Math.cos(a))) / 2 * G.k;
        const x0 = o[0] + 4, x1 = o[0] + G.pw - 4, y0 = o[1] + 4, y1 = o[1] + G.ph - 4;
        let lx = x, ly = y - hh - 26;
        if (ly - 18 < y0 || lx - w / 2 < x0 || lx + w / 2 > x1) {
          if (x + hw + 10 + w <= x1) { lx = x + hw + 10 + w / 2; ly = y; }
          else if (x - hw - 10 - w >= x0) { lx = x - hw - 10 - w / 2; ly = y; }
          else { lx = Math.min(Math.max(x, x0 + w / 2), x1 - w / 2); ly = Math.min(y + hh + 26, y1 - 16); }
        }
        return label(G0, [o[0] + lx - x, o[1] + ly - y], p, t, col, 0);
      };
      const badgeAt = (G0, o, p, n, col) => { const [x, y] = toSvg(G0, o, p); return `<g pointer-events="none"><circle cx="${x}" cy="${y}" r="17" fill="#fff" stroke="${col}" stroke-width="2.5"/><text x="${x}" y="${y + 7}" text-anchor="middle" font-size="20" font-weight="800" fill="${col}">${n}</text></g>`; };
      const pic = (o, parts, opt) => {
        let h = `<g transform="translate(${o[0]} ${o[1]}) scale(${G.k})">`;
        parts.forEach((p, i) => {
          if (!p) return;
          const ans = opt.ans && opt.ans.includes(i), lit = opt.lit && opt.lit.includes(i), lift = opt.lift === i;
          const outl = opt.outline && !(opt.filled && opt.filled[i]);
          const o2 = outl ? { fill: '#fff', sw: 4 } : {};
          if (opt.ghost) Object.assign(o2, { fill: '#f3f5f8', stroke: '#9aa5b1', dash: '10 8', sw: 3 });
          const halo = ans || lit ? shapeSVG(p, { fill: 'none', stroke: ans ? BLUE : opt.litC || C_YB, sw: ans ? 16 : 14 }) : '';
          h += `<g ${opt.attr ? `${opt.attr}="${i}"` : ''}${lift ? ` transform="translate(-6 -10)"` : ''}>${lift ? shapeSVG(p, { fill: '#000', stroke: 'none', op: 0.18 }).replace('<', '<g transform="translate(8 12)"><').replace(/\/>$/, '/></g>') : ''}${halo}${shapeSVG(p, Object.assign(o2, lift ? { sw: 6 } : {}))}</g>`;
        });
        return h + '</g>';
      };
      const rightParts = s.m === 'spot' || s.m === 'missing' ? copyParts(s) : null;
      if (!G.two) {
        // one big picture (describe, outline, place)
        const parts = s.m === 'place' && s.placed.w ? s.parts.concat([s.want]) : s.parts;
        if (s.m === 'place' && !s.placed.w) g += `<g transform="translate(${G.L[0]} ${G.L[1]}) scale(${G.k})"><g data-ghost="0">${shapeSVG(s.want, { fill: '#f3f5f8', stroke: s.sel >= 0 ? BLUE : '#9aa5b1', dash: '10 8', sw: 3 })}</g></g>`;
        const ansI = s.fin && s.q ? (s.q.kind === 'shape' ? [s.q.ans] : s.q.idx || []) : [];
        if (s.m === 'place' && s.fin) ansI.push(s.parts.length);
        g += pic(G.L, parts, { attr: 'data-p', ans: ansI, lit: s.lit.concat(s.ref), outline: s.m === 'outline', filled: s.tick, lift: s.lift });
        if (s.m === 'describe' || s.m === 'outline') s.seen.forEach(i => { const p = s.parts[i], n = s.seen.filter(j => s.parts[j].n === p.n).indexOf(i) + 1, A = ansI.includes(i); g += (n === 1 || s.m !== 'describe') && (ctx.mode !== 'show' || s.grid || p.n.length * 18 + 22 < p.w * G.k) ? label(G, G.L, p, p.n, A ? BLUE : INK, s.m === 'describe' ? n : 0) : badgeAt(G, G.L, p, n, A ? BLUE : INK); });
        if (s.fin && s.q && s.q.kind === 'shape') { const p = s.parts[s.q.ans]; if (!s.seen.includes(s.q.ans)) g += label(G, G.L, p, p.n, BLUE, 0); }
        if (s.m === 'place' && s.placed.w) g += label(G, G.L, s.want, s.want.n, s.fin ? BLUE : INK, 0);
      } else {
        g += frame(G.L, C_YB, 4) + frame(G.R, '#b9c2cc', 2.5);
        g += `<text x="${G.L[0] + G.pw / 2}" y="${G.L[1] - 20}" text-anchor="middle" font-size="28" font-weight="800" fill="#8a6500">${s.m === 'copy' || s.m === 'outline' ? 'Model' : 'Start'}</text>` +
          `<text x="${G.R[0] + G.pw / 2}" y="${G.R[1] - 20}" text-anchor="middle" font-size="28" font-weight="800" fill="${GREY}">${s.m === 'copy' ? 'Build it here' : s.m === 'outline' ? 'Outline' : 'Copy'}</text>`;
        g += pic(G.L, s.parts, { lit: s.lit.filter(x => typeof x === 'number'), litC: C_YB, ans: (s.fin || s.found) && s.diff && s.diff.kind === 'swapped' ? [s.diff.i] : [] });
        if (s.m === 'outline') g += pic(G.R, s.parts, { attr: 'data-p', outline: true, filled: s.tick, lift: s.lift });
        else if (s.m === 'copy') {
          g += pic(G.R, s.parts, { attr: 'data-ghost', ghost: true });
          g += pic(G.R, s.parts.map((p, i) => s.placed[i] ? p : null), { attr: 'data-pl' });
        } else {
          const d = s.diff, fin = s.fin || s.found;
          const placed = s.m === 'missing' && s.placed.w;
          const R = rightParts.map((p, i) => p || (placed && d && d.i === i ? s.parts[i] : null));
          g += pic(G.R, R, { attr: 'data-p', ans: fin && d ? [d.i] : [], lit: s.lit.filter(x => x === 'r').length && d ? [d.i] : [], litC: C_OB });
          // the empty place of a missing shape (a dashed hole once it is found)
          if (d && d.kind === 'missing' && !placed) {
            const p = s.parts[d.i];
            g += `<g transform="translate(${G.R[0]} ${G.R[1]}) scale(${G.k})"><g data-p="${d.i}">${shapeSVG(p, fin ? { fill: '#fff', stroke: BLUE, dash: '12 8', sw: 6 } : { fill: '#000', stroke: 'none', op: 0 })}</g></g>`;
          }
          // ticks on the shapes checked as the same
          Object.keys(s.tick).forEach(i => { const p = R[+i]; if (!p) return; const [x, y] = toSvg(G, G.R, p); g += `<g pointer-events="none"><circle cx="${x}" cy="${y}" r="16" fill="#fff" stroke="${INK}" stroke-width="2.5"/><path d="M${x - 8} ${y} l6 6 l10 -12" fill="none" stroke="${INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>`; });
          if (d && fin) { const p = R[d.i] || s.parts[d.i]; g += labelNear(G, G.R, p, d.kind === 'swapped' ? d.to : p.n, d.kind === 'swapped' ? C_OB : BLUE); }
        }
      }
      // the tray of loose shapes
      if (s.tray && !s.fin) {
        g += `<rect x="${(G.W - G.tw) / 2 - 16}" y="${G.ty - 14}" width="${G.tw + 32}" height="${G.ts + 28}" rx="18" fill="#eef1f5"/>`;
        s.tray.forEach((t, j) => {
          const p = s.m === 'copy' ? s.parts[t] : t, gone = s.m === 'copy' ? s.placed[t] : (s.m === 'missing' || s.m === 'place') && s.placed.w && p.n === (s.m === 'place' ? s.want : s.parts[s.diff.i]).n;
          const [x, y] = G.tray(j);
          g += `<g data-t="${j}" opacity="${gone ? 0.25 : 1}"><rect class="w2-hit" x="${x}" y="${y}" width="${G.ts}" height="${G.ts}" rx="14" fill="#fff" stroke="${s.sel === j ? BLUE : '#b9c2cc'}" stroke-width="${s.sel === j ? 4 : 2}"/>${shapeIn(Object.assign({}, p, { rot: 0 }), x + 8, y + 8, G.ts - 16, {})}</g>`;
        });
      }
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Shape picture">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    parts: '[data-p], [data-t], [data-ghost], [data-pl]',
    partLabel: (ctx, el) => el.dataset.t != null ? 'A shape in the tray' : el.dataset.ghost != null ? 'A place for a shape' : 'A shape',
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s, q = x => el.closest && el.closest(x);
      const p = q('[data-p]'), t = q('[data-t]'), gh = q('[data-ghost]'), pl = q('[data-pl]');
      if (s.m === 'describe' && p) { const i = +p.dataset.p; return ctx.act(() => { const j = s.seen.indexOf(i); if (j >= 0) s.seen.splice(j, 1); else s.seen.push(i); }); }
      if (s.m === 'outline' && p) { const i = +p.dataset.p; return ctx.act(() => { s.tick[i] = !s.tick[i]; if (!s.tick[i]) delete s.tick[i]; s.lift = s.tick[i] ? i : -1; const j = s.seen.indexOf(i); if (j >= 0) s.seen.splice(j, 1); else s.seen.push(i); }); }
      if (s.m === 'spot' || (s.m === 'missing' && !s.tray)) {
        if (!p) return; const i = +p.dataset.p;
        if (s.diff && s.diff.i === i) return ctx.act(() => { s.found = true; });
        return ctx.act(() => { s.tick[i] = !s.tick[i]; if (!s.tick[i]) delete s.tick[i]; });
      }
      if (t) { const j = +t.dataset.t; if (s.m === 'missing' || s.m === 'place') return def.put(ctx, j); return ctx.act(() => { s.sel = s.sel === j ? -1 : j; }); }
      if (s.m === 'copy' && pl) { const i = +pl.dataset.pl; return ctx.act(() => { delete s.placed[i]; }); }
      if (s.m === 'copy' && gh && s.sel >= 0) { const i = +gh.dataset.ghost; return def.drop(ctx, s.sel, i); }
      if (s.m === 'place' && s.placed.w && p && +p.dataset.p === s.parts.length) return ctx.act(() => { s.placed = {}; });
    },
    // missing / place: the right shape goes in; a wrong one stays in the tray
    put(ctx, j) {
      const s = ctx.s, want = s.m === 'place' ? s.want : s.parts[s.diff.i], t = s.tray[j];
      if (t.n !== want.n) { ctx.toast && ctx.toast(`Not ${aan(t.n)}. Look at the picture again.`); return; }
      ctx.act(() => { s.placed = { w: true }; s.sel = -1; });
    },
    // copy: a tray shape onto a place of the same shape
    drop(ctx, j, i) {
      const s = ctx.s, p = s.parts[s.tray[j]];
      if (i == null || i < 0 || s.parts[i].n !== p.n || s.placed[i]) { s.sel = -1; return ctx.draw(); }
      ctx.act(() => { s.placed[i] = true; s.sel = -1; });
    },
    mount(ctx) {
      if (!window.AwsajW1 || !window.AwsajW1.gestures) return;
      const near = (p, n) => {
        const s = ctx.s, G = geo(s); let best = -1, bd = 1e9;
        s.parts.forEach((q, i) => { if (n && q.n !== n) return; if (s.placed[i]) return; const [x, y] = toSvg(G, G.R, q), d = Math.hypot(p[0] - x, p[1] - y); if (d < bd) { bd = d; best = i; } });
        return bd < 90 ? best : -1;
      };
      window.AwsajW1.gestures(ctx, {
        grab: el => { const t = el.closest && el.closest('[data-t]'); return t && ctx.s.tray ? { j: +t.dataset.t } : null; },
        over: (ref, p) => { const s = ctx.s; const n = s.m === 'copy' ? s.parts[s.tray[ref.j]].n : s.tray[ref.j].n; return { text: n, go: true }; },
        drop: (ref, p) => {
          const s = ctx.s;
          if (s.m === 'copy') { const i = near(p, s.parts[s.tray[ref.j]].n); return def.drop(ctx, ref.j, i); }
          const G = geo(s); if (p[1] > G.ty - 20) return ctx.draw();
          return def.put(ctx, ref.j);
        },
        noRing: () => true,
      });
    },
    summary: ctx => { const s = ctx.s; return { m: s.m, pic: s.pic, seen: s.seen.length, found: !!s.found, placed: Object.keys(s.placed).length }; },
    help: [{ demo: 'tap', say: 'Tap a shape to name it. Drag shapes from the tray to build the picture.', show: () => ({ tap: true, pts: [] }) }],
    tips: ['Ask "What shape is the roof? How do you know?"', 'Say where: "The triangle is above the square."', 'Same shape, same place, same turn.'],
    coach: [HELPBTN],
    parse, geo,
  };

  /* ---------------- Show me plans */
  const EQ = TK.EQ;
  // the sentence with the answer words in blue (the first time they come, or the last)
  // top / bottom / left / right of a part among the parts with its name ('' if it is alone or not at one end)
  function posWord(parts, i) {
    const p = parts[i], same = parts.filter(q => q && q.n === p.n);
    if (same.length < 2) return '';
    const c = q => [q.x + q.w / 2, q.y + q.h / 2], [px, py] = c(p), others = same.filter(q => q !== p).map(c), T = 8;
    if (others.every(o => o[1] > py + T)) return 'top';
    if (others.every(o => o[1] < py - T)) return 'bottom';
    if (others.every(o => o[0] > px + T)) return 'left';
    if (others.every(o => o[0] < px - T)) return 'right';
    return '';
  }
  function hl(t, w, last) { const k = last ? t.lastIndexOf(w) : t.indexOf(w); return k < 0 ? esc(t) : esc(t.slice(0, k)) + SP('a', w) + esc(t.slice(k + w.length)); }
  // build it: one kind of shape a step, the biggest first; then the two are the same (or: these shapes make the picture)
  function buildPlan(s, I) {
    const kinds = [...new Set(s.parts.map((p, i) => i).sort((a, b) => s.parts[b].w * s.parts[b].h - s.parts[a].w * s.parts[a].h).map(i => s.parts[i].n))], W1 = s.pic ? PICWORD[s.pic][0] : 'picture';
    if (!kinds.length || kinds.length > 4) return null; const of = n => s.parts.map((p, i) => i).filter(i => s.parts[i].n === n), key = s.m === 'copy' ? 'placed' : 'tick';
    const make = I && /shapes that make the (\w+)/.exec(I.low), the = n => of(n).length > 1 ? `${of(n).length} ${n}s` : n, all = kinds.map(n => `the ${the(n)}`), join = L => L.length > 1 ? L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1] : L[0];
    const mo = ids => (q, svg, c) => { const G = geo(c.s); if (s.m !== 'copy') { q.appear(ids.map(i => svg.querySelector(`[data-p="${i}"]`)).filter(Boolean), { gap: 260 }); return; } ids.forEach(i => { const el = svg.querySelector(`[data-pl="${i}"]`); if (!el) return; const j = s.tray.indexOf(i), [tx, ty] = G.tray(j), [cx, cy] = toSvg(G, G.R, s.parts[i]); q.move(el, { dx: (tx + G.ts / 2 - cx) / G.k, dy: (ty + G.ts / 2 - cy) / G.k, s: Math.min(1, (G.ts - 16) / Math.max(s.parts[i].w, s.parts[i].h) / G.k) }); }); };
    const steps = [{ say: make ? `Look at the ${esc(make[1])}. What shapes can you see?` : `Look at the ${esc(W1)}. Name each shape: ${esc(join(all))}.`, run: S => { S.lit = S.m === 'copy' ? S.parts.map((_, i) => i) : []; } }];
    kinds.forEach((n, k) => { const ids = of(n), L = k === kinds.length - 1, w = ids.length > 1 ? `the ${ids.length} ${n}s` : `the ${n}`, plc = ids.length > 1 ? 'their places' : 'its place';
      steps.push({ say: `${k ? (L ? 'Then' : 'Next') : 'First'} ${s.colors ? `color ${esc(w)}` : `put ${esc(w)} in ${plc}`}.${L ? ' ' + (make ? `${cap(join(kinds.map(x => 'the ' + SP('a', x))))} make the ${esc(make[1])}.` : `The copy is the ${SP('a', 'same')}.`) : ''}` + (L ? EQ.end(make ? (kinds.includes('triangle') && kinds.includes('square') ? 'The roof is a triangle. The wall is a square.' : 'These are its shapes.') : 'Same shapes, same places, same turns.', make ? `${esc(cap(join(kinds.map(x => `the ${x}`))))} make the ${B(make[1])}.` : `${B('Same shapes')}. ${B('Same places')}.`) : ''), run: S => { S.lit = []; ids.forEach(i => { S[key][i] = true; }); if (L) S.fin = true; }, mo: mo(ids) }); });
    return { eq: d => make ? `<span class="eq-op">Shapes that make the ${esc(make[1])}:</span>${EQ.a(kinds.join(' and '), d)}` : `<span class="eq-op">Is the copy the same?</span>${EQ.a('Yes', d)}`, hidden: true, hint: s.m === 'copy' ? 'Drag each shape to its place.' : 'Tap each shape to color it.', steps };
  }
  // "What shapes can you see?": every kind of shape in the picture, one kind a step
  function namePlan(s) {
    const kinds = [...new Set(s.parts.map(p => p.n))], of = n => s.parts.map((p, i) => i).filter(i => s.parts[i].n === n).sort((a, b) => s.parts[a].x - s.parts[b].x); if (kinds.length < 2 || kinds.length > 4) return null; const W1 = PICWORD[s.pic][0], t = kinds.map(n => plural(of(n).length, n));
    const part = n => { const L = [...new Set(of(n).map(i => s.parts[i].part))].map(w => of(n).filter(i => s.parts[i].part === w).length > 1 ? w.replace(/f$/, 'ves').replace(/([^s])$/, '$1s') : w); return L.length > 1 ? L.slice(0, -1).join(', the ') + ' and the ' + L[L.length - 1] : L[0]; };
    const steps = kinds.map((n, k) => { const L = k === kinds.length - 1; return { say: `${k ? 'Now find' : 'Find'} each ${esc(n)}: the ${esc(part(n))}. That is ${L ? SP('a', plural(of(n).length, n)) : B(plural(of(n).length, n))}.` + (L ? EQ.end('We look at the sides and corners of each shape.', `I see ${t.map(x => B(x)).join(', ')}.`) : ''), run: S => { S.lit = of(n).slice(); S.seen = (S.seen || []).concat(of(n)); if (L) { S.lit = []; S.fin = true; S.q = Object.assign({}, S.q, { idx: S.parts.map((_, i) => i) }); } } }; });
    return { eq: d => `<span class="eq-op">I see</span>${t.map(x => EQ.a(x, d)).join('')}`, hidden: true, hint: 'Tap each shape to name and count it.', steps };
  }
  function plan(s, P) {
    const SM = window.AwsajSM, I = SM && P && P.text ? SM.info(P) : null, q = I ? I.low : '';
    if (s.m === 'copy' || s.m === 'outline') return buildPlan(s, I);
    if (I && s.m === 'describe' && s.pic && /what shapes can you see/.test(q)) return namePlan(s) || plan0(s);
    if (I && s.m === 'describe' && s.grid && !s.q) { const m = q.match(/(above|below|next to) the (?:\w+ )?(triangle|square|circle|rectangle)/) || q.match(/between the 2 (circle|square|triangle)s/), a = m ? (m[2] ? `${m[1]} the ${m[2]}` : `between the ${m[1]}s`) : '', k = a ? askOf(s.parts, a) : null; if (!k) return null;
      s.q = k; s.ask = a; const p = plan0(s); if (p) { const f = p.steps[0].run; p.steps[0].run = S => { S.q = k; S.ask = a; f(S); }; } return p; }
    // "Draw the 2 missing shapes" with 1 shape gone, or the named part is not the one that changed: not this set-up
    if (I && s.diff) { const m = q.match(/(\d) missing shapes/), w = /with the window/.test(q) ? 'window' : null; if ((m && +m[1] !== 1) || (w && s.parts[s.diff.i].part !== w)) return null; }
    const p = plan0(s);
    if (p && s.diff && /copy that is the same/.test(q)) { const L = p.steps[p.steps.length - 1], k = L.say.indexOf('<span class="dm-whyl"'); L.say = `${L.say.slice(0, k)} This copy is ${SP('a', 'not the same')}. Circle the one with no change.` + L.say.slice(k); }
    return p;
  }
  function plan0(s) {
    const W1 = s.pic ? PICWORD[s.pic][0] : 'picture', Ws = s.pic ? PICWORD[s.pic][1] : 'pictures';
    if (s.m === 'describe' && s.q && !s.grid) {
      const q = s.q;
      if (q.count) {
        const nums = q.idx.map((_, k) => k + 1).join(', ');
        return { eq: d => `<span class="eq-op">The ${esc(W1)} has</span>${EQ.a(q.n, d)}<span class="eq-op">${esc(q.count)}s.</span>`, hidden: true, hint: 'Tap each shape to name and count it.',
          steps: [{ say: `Look at the ${esc(W1)}. Find each ${esc(q.count)}.`, run: S => { S.lit = q.idx.slice(); } },
            { say: `Count the ${esc(q.count)}s: ${nums}.`, run: S => { S.lit = []; S.seen = q.idx.slice(); } },
            { say: `The ${esc(W1)} has ${SP('a', q.n)} ${esc(q.count)}s.` + EQ.end(`We count each ${q.count} once.`, `${B(plural(q.n, q.count))} in the ${esc(W1)}.`), run: S => { S.fin = true; } }] };
      }
      const names = s.parts.map(p => aan(p.n));
      return { eq: d => `<span class="eq-op">The ${esc(W1)} has</span>${EQ.a(q.n, d)}<span class="eq-op">shapes.</span>`, hidden: true, hint: 'Tap each shape to name and count it.',
        steps: [{ say: `Look at the ${esc(W1)}.`, run: S => { S.lit = S.parts.map((_, i) => i); } },
          { say: `Name each shape: ${esc(names.join(', '))}.`, run: S => { S.lit = []; S.seen = S.parts.map((_, i) => i); } },
          { say: `The ${esc(W1)} has ${SP('a', q.n)} shapes.` + EQ.end('We count each shape once.', `${B(plural(q.n, 'shape'))}. ${esc(cap(names.join(', ')))}.`), run: S => { S.fin = true; } }] };
    }
    if (s.m === 'describe' && s.q && s.grid) {
      const q = s.q;
      return { eq: d => q.pre ? `<span class="eq-op">${esc(q.q)}</span>${EQ.a(q.ansT, d)}` : `<span class="eq-op">${esc(q.q)}</span>${EQ.a(q.ansT, d)}`, hidden: true, hint: 'Tap a shape to name it.',
        steps: [{ say: esc(q.find), run: S => { S.ref = q.ref.slice(); } },
          { say: q.pre ? `Look at its side, then up and down.` : `Look ${/between/.test(q.q) ? 'in the middle' : /above/.test(q.q) ? 'higher up' : /below/.test(q.q) ? 'lower down' : 'at its side'}.`, run: S => { S.lit = [q.ans]; } },
          { say: hl(q.say, q.ansT, q.pre) + EQ.end(q.why, esc(q.say)), run: S => { S.lit = []; S.fin = true; } }] };
    }
    if (s.m === 'place') {
      const r = s.parts[0], w = s.want;
      return { eq: d => `<span class="eq-op">Where does the ${esc(w.n)} go?</span>${EQ.a(`${s.word} the ${r.n}`, d)}`, hidden: true, hint: 'Drag the shape to its place.',
        steps: [{ say: `Find the ${esc(r.n)}.`, run: S => { S.ref = [0]; } },
          { say: s.word === 'above' ? 'Above means higher up.' : s.word === 'below' ? 'Below means lower down.' : 'Next to means at the side.', run: S => { S.ref = []; S.lit = [0]; } },
          { say: `The ${esc(w.n)} goes ${SP('a', s.word)} the ${esc(r.n)}.` + EQ.end(`It is ${s.word === 'above' ? 'higher up than' : s.word === 'below' ? 'lower down than' : 'at the side of'} the ${r.n}.`, `The ${esc(w.n)} is ${B(s.word)} the ${esc(r.n)}.`), run: S => { S.lit = []; S.placed = { w: true }; S.fin = true; } }] };
    }
    if ((s.m === 'spot' || s.m === 'missing') && s.diff) {
      const d = s.diff, p = s.parts[d.i], part = s.grid ? p.n : p.part;
      // several parts with this name (a rocket's 3 triangles): name it by where it is (the top triangle)
      const pos = posWord(s.parts, d.i), pn = pos ? `${pos} ${p.n}` : p.n;
      const last = d.kind === 'turned' ? `The ${pn} is turned.` : d.kind === 'missing' ? `The ${pn} is missing.` : `The ${pn} is now ${aan(d.to)}.`;
      // the way it points now: only for a plain triangle turned to straight up, down, left or right
      const r = ((((p.rot || 0) + 180) % 360) + 360) % 360, dir = p.n === 'triangle' && !p.right ? { 0: 'up', 90: 'right', 180: 'down', 270: 'left' }[r] : null;
      const why = d.kind === 'turned' ? (dir ? `It points ${dir} now.` : 'It points another way now.') : d.kind === 'missing' ? `The copy has no ${p.n}.` : 'It is a different shape.';
      const qq = d.kind === 'missing' ? 'Which shape is missing?' : 'Which shape changed?';
      const lastHtml = hl(last, p.n, false);
      return { eq: dn => `<span class="eq-op">${qq}</span>${EQ.a(p.n, dn)}`, hidden: true, hint: s.tray ? 'Drag the missing shape into the copy.' : 'Tap the shape that is different.',
        steps: [{ say: `Look at both ${esc(Ws)}.`, run: S => { S.lit = []; } },
          { say: `Check each shape. The ${esc(part)} is different.`, run: S => { S.lit = [d.i, 'r']; } },
          { say: lastHtml + EQ.end(why, esc(last)), run: S => { S.lit = []; S.fin = true; if (S.tray) S.placed = { w: true }; } }] };
    }
    return null;
  }

  // Try it by hand (tk/shapes2d.js): touch the places of each kind of shape
  function handOf(p, X) {
    const s = JSON.parse(X.ctx.start || 'null'); if (!s) return; const st = p.steps, L = st[st.length - 1], at = (c, k, a) => { const e = X.els(c.v.box, `[data-p="${k}"]`)[0], r = e && X.boxOf(e); return r && Object.assign(r, a); };
    // find each kind of shape: touch them all
    if (s.m === 'describe') {
      const ks = {}; s.parts.forEach((z, k) => (ks[z.n] = ks[z.n] || []).push(k)); let n = 0;
      st.forEach((q, i) => { const S = { lit: [], seen: [], ref: [], tick: {}, placed: {}, parts: s.parts }, m = X.text(q.say).match(/[Ff]ind each (\w+)\b/), I = m && ks[m[1]]; void S; if (!I || n > 1 || I.length === s.parts.length) return; n++; q.try = X.move({ t: 'pick', ask: `Find ${I.length > 1 ? 'each' : 'the'} ${m[1]}. Tap ${I.length > 1 ? 'them all' : 'it'}.`, hint: `Look at the sides and corners. Find ${I.length > 1 ? 'every' : 'the'} ${m[1]}.`, places: c => s.parts.map((_, k) => at(c, k, { ok: I.includes(k), l: 'A shape' })).filter(Boolean) }); });
      if (s.q && s.q.count && st.length === 3 && !n) L.try = undefined;
      // where is it: tap the shape that is there
      const S = {}; try { st.forEach(q => { Object.assign(S, { lit: [], seen: [], ref: [], tick: {}, placed: {} }); q.run(S); }); } catch (e) { return; }
      const Q = S.q || s.q; if (s.grid && Q && Q.kind === 'shape' && Q.q && !Q.pre) L.try = X.move({ t: 'pick', one: true, ask: `${esc(Q.q)} Tap it.`, hint: 'Find the other shape first. Then look again.', places: c => s.parts.map((_, k) => at(c, k, { ok: k === Q.ans, l: 'A shape' })).filter(Boolean) });
      return;
    }
    if (s.m !== 'copy' && s.m !== 'outline') return; const q = s.m === 'copy' ? 'data-ghost' : 'data-p', done = []; let n = 0;
    p.steps.forEach((st, i) => { const S = { lit: [], placed: {}, tick: {}, m: s.m, parts: s.parts }; try { st.run(S); } catch (e) { return; } const ids = Object.keys(s.m === 'copy' ? S.placed : S.tick).map(Number); if (!ids.length) return; const free = s.parts.map((_, k) => k).filter(k => !done.includes(k)); ids.forEach(k => done.push(k)); if (n > 1 || free.length === ids.length && ids.length < 2) return; n++;
      const m = X.text(st.say).match(/^(?:First|Next|Then) ((?:put|color) .*?)( in (?:its|their) places?)?\./), nm = s.parts[ids[0]].n, all = free.length === ids.length;
      st.try = X.move({ t: all ? 'each' : 'pick', round: all ? 1 : 0, ask: `${m ? m[1].replace(/^./, c => c.toUpperCase()) + (m[2] || '') : 'Find the ' + nm + (ids.length > 1 ? 's' : '')}. Tap ${ids.length > 1 ? 'the places' : 'the place'}.`, hint: 'Look at the shape of each place.', places: c => free.map(k => { const e = X.els(c.v.box, `[${q}="${k}"]`)[0], r = e && X.boxOf(e); return r && Object.assign(r, { ok: ids.includes(k), l: 'A place' }); }).filter(Boolean) }); });
  }
  if (window.AwsajTap) window.AwsajTap.wrap(def, handOf);
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { shapepicture: ['🏠 Shape picture', c => TK.open('shapepicture', c)] });
})();
