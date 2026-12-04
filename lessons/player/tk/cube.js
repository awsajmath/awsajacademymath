/* Kit tool: cube (Unit cubes / cube towers) and its preset cubes. Keys and set-up keys as before:
   { k: 'cube', towers: [6, 4] } or { k: 'cube', n | count: 5 } (one tower), { k: 'cubes', towers: [5, 3] }. A tower of 0 keeps its
   place; a tower "?" (with answer) is that many cubes, its count hidden. With no set-up: one cube. The cubes snap into towers
   on a mat. Each tower starts in its own color and a cube keeps its color when it moves.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a cube = pick it (its tower's − / + and Break here show
   under the picture; tap it again = let go); tap a tower's count = show it or hide it ("?"); tap the dashed place = a new
   tower of 1 cube. Drag a cube (it takes the cubes above it) onto another tower, onto the dashed place (a new tower) or off
   the mat (take away); draw a ring round cubes = join them into 1 tower. Under the picture: the picked tower's cubes − / +
   (one tower: Cubes − / +, always there), Break here (a cube picked). Readings: Difference (2 towers) and Total, "?" until
   tapped. Behind the gear: Towers − / +, Join every tower into 1, Take the empty towers away. Show steps: count each tower, add them, the difference. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, int, num, NS, P2S, R2S, elC, ellipse, HELPBTN, size } = TK.util;
  const Q = 56, GAP = 46, X0 = 16, TOP = 14, LAB = 58, MAXH = 30;
  const TCOL = ['#3b7dd8', '#e5484d', '#2fb36b', '#f5c518', '#f28c28', '#9b59b6', '#ec7fb0', '#9c6b3f'];
  const cnt = s => s.tw.reduce((a, t) => a + t.length, 0);
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  /* the mat takes its room's shape (Tim, 4 Dec: the picture fills the tool area): the towers (and the dashed place) spread
     across the room's width, the cubes as tall as the room allows (no empty rows over the tallest tower) */
  function geo(s) {
    const T = s.tw.length, hi = Math.max(3, ...s.tw.map(t => t.length)), H0 = TOP + hi * Q + LAB, F = s._fit || {};
    let W = Math.max(X0 * 2 + (T + 1) * (Q + GAP), 520), H = H0;
    if (F.ra > 0) { W = Math.max(X0 * 2 + (T + 1) * Q + T * 24, H0 * F.ra); H = Math.max(H0, W / F.ra); }
    // the gap between towers: the spare width, up to 2 cubes wide (then the towers are centered)
    const g = T ? Math.min(Q * 2, (W - X0 * 2 - (T + 1) * Q) / T) : 0, x0 = (W - (T + 1) * Q - T * g) / 2;
    const base = (H - H0) / 2 + TOP + hi * Q, tx = i => x0 + i * (Q + g);
    return { T, W, H, base, g, tx, at: (i, j) => [tx(i), base - (j + 1) * Q] };
  }
  function fitRoom(ctx) {
    const rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
    Object.defineProperty(ctx.s, '_fit', { value: rm.w > 40 && rm.h > 40 ? { ra: rm.w / rm.h } : {}, writable: true, configurable: true, enumerable: false });
  }
  const where = (ctx, p) => { const s = ctx.s, G = geo(s); if (p[0] < 0 || p[1] < 0 || p[0] > G.W || p[1] > G.H) return -2; for (let i = 0; i <= G.T; i++) { const x = G.tx(i); if (p[0] >= x - G.g / 2 - 1 && p[0] < x + Q + G.g / 2 + 1) return i; } return -2; };
  // the key of a tower's count: one tower = the "How many?" (n), else t0, t1 ...
  const tk = (s, i) => s.tw.length === 1 ? 'n' : 't' + i;
  const def = {
    key: 'cube', aliases: ['cubes'], title: 'Cubes', icon: '🧊', place: 'tab', kit: 'Counting', headH: 0, winId: 'p-cube', fluid: 'both',
    titleFor: k => k === 'cubes' ? 'Cube towers' : 'Cubes',
    winW: (ctx, AW) => Math.min(AW * 0.55, Math.max(640, geo(ctx.s).W * 0.85 + 60)),
    init(cfg) {
      const raw = W2.list(cfg.towers), ans = num(cfg.answer, NaN), hide = new Set((Array.isArray(cfg.hide) ? cfg.hide : []).map(Number));
      let tw = raw.map((x, i) => { if (isQ(x)) { hide.add(i); return Number.isFinite(ans) ? clamp(Math.round(ans), 0, MAXH) : 0; } return clamp(int(x, 0), 0, MAXH); });
      if (!tw.length) { const n = int(cfg.n != null ? cfg.n : cfg.count, 0); tw = [n > 0 ? clamp(n, 1, MAXH) : 1]; }
      tw = tw.slice(0, 10); let id = 0;
      const s = { tw: tw.map((h, i) => Array.from({ length: h }, () => ({ id: id++, b: i % TCOL.length }))), nid: id };
      // the towers' own counts show (not a hidden one); the total, the difference and a single tower's count are "?"
      s.rev = Object.fromEntries(Array.from({ length: 10 }, (x, i) => ['t' + i, !hide.has(i)]));
      return s;
    },
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.tw) || !s.tw.length) s.tw = [[]]; s.nid = Math.max(s.nid || 0, ...s.tw.flat().map(c => c.id + 1), 0); },
    // the towers' counts are on the picture and the Towers stepper: only the difference and the total are readings
    read(ctx) {
      const s = ctx.s, T = s.tw.length, out = [];
      if (T === 1) return out;
      if (T === 2) out.push({ k: 'd', label: 'Difference', val: String(Math.abs(s.tw[0].length - s.tw[1].length)) });
      out.push({ k: 'n', label: 'Total', val: String(cnt(s)), big: true });
      return out;
    },
    // what the model shows (tools_touch_test): each tower's count on show, the total and difference on show
    shows(ctx) {
      const s = ctx.s, out = [];
      s.tw.forEach((t, i) => { if (ctx.shown(tk(s, i))) out.push(String(t.length)); });
      if (s.tw.length > 1 && ctx.shown('n')) out.push(String(cnt(s)));
      if (s.tw.length === 2 && ctx.shown('d')) out.push(String(Math.abs(s.tw[0].length - s.tw[1].length)));
      return out;
    },
    // a tower whose count is the problem's answer (not a number it gives) shows "?" over it
    hideAnswer(cfg, A) {
      const tw = W2.list(cfg.towers); if (tw.length < 2) return cfg;
      const h = tw.map((x, i) => !isQ(x) && A.hit(int(x, -1)) ? i : -1).filter(i => i >= 0);
      if (h.length) cfg.hide = h;
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one tower a step (one tower: a few cubes a step), lit, with its count and the running total;
    // 2 towers end with the difference (the taller tower's extra cubes lit)
    steps(ctx) {
      const s = ctx.s, h = s.tw.map(t => t.length), T = h.length, out = [], cu = cs => cs.map(c => `[data-cube="${c.id}"] .cu-c`), pl = n => n === 1 ? 'cube' : 'cubes';
      if (T === 1) {
        const t = s.tw[0], per = Math.max(1, Math.ceil(t.length / 8));
        if (!t.length) return [{ say: 'There are no cubes.', hi: '[data-tower="0"] rect', run: S => { S.rev.n = true; } }];
        for (let j = 0; j < t.length; j += per) { const grp = t.slice(j, j + per), to = j + grp.length; out.push({ say: grp.length === 1 ? `${to}.` : `${grp.length} more. ${j} + ${grp.length} = ${to}.`, hi: cu(grp), run: null }); }
        out.push({ say: `There are ${t.length} ${pl(t.length)}.`, hi: '[data-tower="0"] rect', run: S => { S.rev.n = true; } });
        return out;
      }
      let tot = 0;
      s.tw.forEach((t, i) => { const was = tot; tot += t.length; out.push({ say: i ? `Tower ${i + 1}: ${t.length}. ${was} + ${t.length} = ${tot}${i === T - 1 ? ' in all' : ''}.` : `Tower 1: ${t.length} ${pl(t.length)}.`, hi: cu(t).concat(`[data-tower="${i}"] rect`), run: S => { S.rev['t' + i] = true; if (i === T - 1) S.rev.n = true; } }); });
      if (T === 2) {
        const [a, b] = h, big = a >= b ? 0 : 1, d = Math.abs(a - b);
        out.push({ say: d ? `${Math.max(a, b)} − ${Math.min(a, b)} = ${d}. Tower ${big + 1} has ${d} more.` : 'The towers are the same height. The difference is 0.', hi: d ? cu(s.tw[big].slice(Math.min(a, b))) : ['[data-tower="0"] rect', '[data-tower="1"] rect'], run: S => { S.rev.d = true; } });
      }
      return out;
    },
    // the picked tower (ctx.sel.tower), or the only tower
    pick(ctx) { const s = ctx.s, i = ctx.sel && ctx.sel.tower; return i != null && i < s.tw.length ? i : s.tw.length === 1 ? 0 : -1; },
    controls(ctx) {
      const s = ctx.s, T = s.tw.length, i = this.pick(ctx), keep = () => { ctx.sel = Object.assign({}, ctx.sel, { tower: i }); };
      const id = ctx.sel && ctx.sel.ids && ctx.sel.ids[0], f = id != null ? this.find(s, id) : null;
      return [
        { t: 'step', k: 'T', label: 'Towers', val: T, min: 1, max: 10, opt: true, inc: () => this.addTower(ctx), dec: () => this.dropTower(ctx) },
        i >= 0 ? { t: 'step', k: 'h', label: T === 1 ? 'Cubes' : `Tower ${i + 1}`, val: s.tw[i].length, html: ctx.shown(tk(s, i)) ? String(s.tw[i].length) : '?', min: 0, max: MAXH,
          inc: () => { keep(); return this.addTop(ctx, i); }, dec: () => { keep(); if (!s.tw[i].length) return false; delete s.col[s.tw[i].pop().id]; ctx.sel = { tower: i }; } } : null,
        f ? { t: 'btn', k: 'brk', label: 'Break the tower here', html: 'Break here', ic: 'brk', dis: f[1] === 0, why: 'This is the bottom cube: pick a cube higher up',
          run: () => { if (this.moveUp(ctx, id, s.tw.length) === false) return false; s.rev['t' + (s.tw.length - 1)] = true; if (s.tw.length === 2) s.rev.t0 = s.rev.t0 !== false; ctx.sel = { tower: s.tw.length - 1 }; } } : null,
        { t: 'btn', k: 'join', label: 'Join every tower into 1', ic: 'join', opt: true, dis: T < 2, why: 'There is only 1 tower', run: () => { const all = s.tw.flat(); if (all.length > MAXH) { ctx.toast(`Up to ${MAXH} cubes in a tower`); return false; } s.tw = [all]; ctx.sel = null; } },
        { t: 'btn', k: 'tidy', label: 'Take the empty towers away', ic: 'trash', opt: true, dis: T < 2 || !s.tw.some(t => !t.length), why: 'No tower is empty', run: () => { s.tw = s.tw.filter(t => t.length); if (!s.tw.length) s.tw = [[]]; ctx.sel = null; } },
      ];
    },
    setH(s, i, v) { const t = s.tw[i]; while (t.length < v) t.push({ id: s.nid++, b: t.length ? t[t.length - 1].b : i % TCOL.length }); while (t.length > v) delete s.col[t.pop().id]; },
    addTower(ctx) { const s = ctx.s; if (s.tw.length >= 10) { ctx.toast('Up to 10 towers'); return false; } s.tw.push([{ id: s.nid++, b: s.tw.length % TCOL.length }]); s.rev['t' + (s.tw.length - 1)] = true; if (s.tw.length === 2) s.rev.t0 = s.rev.t0 !== false; ctx.sel = { tower: s.tw.length - 1 }; },
    dropTower(ctx) { const s = ctx.s; if (s.tw.length < 2) { ctx.toast('Keep at least 1 tower'); return false; } s.tw.pop().forEach(c => delete s.col[c.id]); ctx.sel = null; },
    summary: ctx => { const s = ctx.s; return { towers: s.tw.map(t => t.length), total: cnt(s), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    colOf: (s, c) => s.col[c.id] || TCOL[c.b % TCOL.length],
    draw(ctx) {
      fitRoom(ctx);
      const { s, v } = ctx, G = geo(s), sel = new Set(ctx.sel && ctx.sel.ids || []), ts = ctx.sel && ctx.sel.tower;
      let g = `<rect class="w2-mat" data-mat="1" x="4" y="4" width="${G.W - 8}" height="${G.H - 8}" rx="18"/>`;
      s.tw.forEach((t, i) => {
        const x = G.tx(i);
        g += `<line class="cu-base" x1="${x - 10}" x2="${x + Q + 10}" y1="${G.base + 3}" y2="${G.base + 3}"/>`;
        t.forEach((c, j) => {
          const [cx, cy] = G.at(i, j);
          g += `<g class="cu-it${sel.has(c.id) ? ' sel' : ''}" data-cube="${c.id}"><rect class="w2-hit" x="${cx - 6}" y="${cy - 1}" width="${Q + 12}" height="${Q + 2}" rx="8"/>` +
            `<rect class="cu-c" x="${cx}" y="${cy}" width="${Q}" height="${Q}" rx="5" style="fill:${this.colOf(s, c)}"/><rect class="cu-top" x="${cx + 5}" y="${cy + 5}" width="${Q - 10}" height="9" rx="3"/><rect class="cu-side" x="${cx + Q - 11}" y="${cy + 5}" width="6" height="${Q - 10}" rx="3"/></g>`;
        });
        const n = t.length, lab = ctx.shown(tk(s, i));
        g += `<g data-tower="${i}" class="w2-q${lab ? ' on' : ''}"><rect x="${x - 6}" y="${G.base + 10}" width="${Q + 12}" height="46" rx="12"${ts === i ? ' style="stroke:var(--accent);stroke-width:5"' : ''}/>` +
          `<text x="${x + Q / 2}" y="${G.base + 34}" font-size="28" text-anchor="middle" dominant-baseline="middle" font-weight="700" class="${lab ? 'w2-ink' : 'hs-q'}">${lab ? n : '?'}</text></g>`;
      });
      const nx = G.tx(G.T);
      g += `<rect class="cu-slot" data-new="1" x="${nx}" y="${G.base - Q * 3}" width="${Q}" height="${Q * 3}" rx="8"/><text class="w2-lab" x="${nx + Q / 2}" y="${G.base + 34}" font-size="18" text-anchor="middle" dominant-baseline="middle">new</text>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="${cnt(s)} cubes in ${s.tw.length} towers">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    find(s, id) { for (let i = 0; i < s.tw.length; i++) { const j = s.tw[i].findIndex(c => c.id === id); if (j >= 0) return [i, j]; } return null; },
    moveUp(ctx, id, to) {      // the cube and every cube above it go on top of tower `to` (to === towers: a new tower)
      const s = ctx.s, f = this.find(s, id); if (!f) return false; const [i, j] = f; if (i === to) return false;
      const stack = s.tw[i].splice(j);
      if (to >= s.tw.length) { if (s.tw.length >= 10) { s.tw[i].push(...stack); ctx.toast('Up to 10 towers'); return false; } s.tw.push(stack); }
      else { if (s.tw[to].length + stack.length > MAXH) { s.tw[i].push(...stack); ctx.toast(`Up to ${MAXH} cubes in a tower`); return false; } s.tw[to].push(...stack); }
    },
    take(ctx, ids) { const s = ctx.s; s.tw = s.tw.map(t => t.filter(c => !ids.includes(c.id))); ids.forEach(i => delete s.col[i]); },
    addTop(ctx, i) { const s = ctx.s; if (s.tw[i].length >= MAXH) { ctx.toast(`Up to ${MAXH} cubes in a tower`); return false; } s.tw[i].push({ id: s.nid++, b: s.tw[i].length ? s.tw[i][s.tw[i].length - 1].b : i % TCOL.length }); },
    parts: '[data-cube], [data-tower]',
    partLabel: (ctx, el) => el.dataset.cube ? 'A cube' : 'Tower ' + (+el.dataset.tower + 1),
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-cube]'); return c ? 'c' + c.dataset.cube : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const i = +id.slice(1); if (!def.find(ctx.s, i)) return; if (c) ctx.s.col[i] = c; else delete ctx.s.col[i]; },
    // a tap acts at once (no pop-up): a cube is picked (its tower's − / + and Break here), a count shows or hides, the dashed
    // place makes a new tower
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const c = el.closest && el.closest('[data-cube]'), t = el.closest && el.closest('[data-tower]'), nw = el.closest && el.closest('[data-new]');
      if (c) {
        const id = +c.dataset.cube, f = this.find(s, id); if (!f) return;
        ctx.sel = ctx.sel && ctx.sel.ids && ctx.sel.ids[0] === id ? null : { ids: [id], tower: f[0] }; return ctx.draw();
      }
      if (t) { const i = +t.dataset.tower, k = tk(s, i), on = ctx.shown(k); ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; }); return; }
      if (nw) return ctx.act(() => this.addTower(ctx));
      if (ctx.sel) { ctx.sel = null; ctx.draw(); }
    },
    mount(ctx) {
      const { v } = ctx;
      W1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-cube]'); return c ? { id: +c.dataset.cube } : null; },
        lift: (ref, on) => { const s = ctx.s, f = this.find(s, ref.id); if (!f) return; s.tw[f[0]].slice(f[1]).forEach(c => { const el = v.box.querySelector(`[data-cube="${c.id}"]`); if (el) el.classList.toggle('sel', on); }); },
        over: (ref, p) => { const s = ctx.s, f = this.find(s, ref.id), w = where(ctx, p), n = s.tw[f[0]].length - f[1];
          v.box.querySelector('.cu-slot').classList.toggle('hi', w === s.tw.length);
          return w === -2 ? { text: n > 1 ? `Take ${n} cubes away` : 'Take it away' } : w === f[0] ? null : w === s.tw.length ? { text: 'Make a new tower', go: true } : { text: `Put ${W2.plural(n, 'cube')} on tower ${w + 1}`, go: true }; },
        drop: (ref, p) => { const s = ctx.s, f = this.find(s, ref.id), w = where(ctx, p); if (!f || w === f[0]) return ctx.draw();
          ctx.sel = null;
          if (w === -2) return ctx.act(() => this.take(ctx, s.tw[f[0]].slice(f[1]).map(c => c.id)));
          const nw = w === s.tw.length; ctx.act(() => { if (this.moveUp(ctx, ref.id, w) === false) return false; if (nw) s.rev['t' + w] = true; }); },
        // a ring round cubes joins them into 1 tower at once (where the first of them is)
        ring: ids => { const s = ctx.s; ctx.sel = null; if (ids.length < 2) { ctx.toast('Draw a ring round 2 or more cubes to join them'); return ctx.draw(); }
          ctx.act(() => {
            const ord = s.tw.flat().filter(c => ids.includes(c.id)), to = this.find(s, ord[0].id)[0];
            if (s.tw[to].filter(c => !ids.includes(c.id)).length + ord.length > MAXH) { ctx.toast(`Up to ${MAXH} cubes in a tower`); return false; }
            s.tw = s.tw.map(t => t.filter(c => !ids.includes(c.id))); s.tw[to].push(...ord); ctx.toast(`${ord.length} cubes in 1 tower`);
          }); },
        inside: r => { const s = ctx.s, G = geo(s), ids = []; s.tw.forEach((t, i) => t.forEach((c, j) => { const [x, y] = G.at(i, j), inn = W1.inRect(r, x + Q / 2, y + Q / 2); const el = v.box.querySelector(`[data-cube="${c.id}"]`); if (el) el.classList.toggle('sel', inn); if (inn) ids.push(c.id); })); return ids; },
        good: ids => ids.length > 1,
      });
    },
    cubeC(ctx, i, j) { const G = geo(ctx.s), [x, y] = G.at(i, j); return P2S(ctx, x + Q / 2, y + Q / 2); },
    newC(ctx) { const G = geo(ctx.s); return P2S(ctx, G.tx(G.T) + Q / 2, G.base - Q * 1.5); },
    help: [
      { demo: 'drag', say: 'Drag a cube onto another tower. The cubes above it come too.', show: ctx => { const s = ctx.s, j = Math.max(0, s.tw[0].length - 1); return { pts: [def.cubeC(ctx, 0, j), s.tw.length > 1 ? def.cubeC(ctx, 1, s.tw[1].length) : def.newC(ctx)] }; } },
      { demo: 'tap', say: 'Tap a cube to pick it. Then use − and + under the picture, or Break here.', show: ctx => ({ tap: true, pts: [def.cubeC(ctx, 0, Math.max(0, ctx.s.tw[0].length - 1))] }) },
      { demo: 'tap', say: 'Tap the dashed place to make a new tower.', show: ctx => ({ tap: true, pts: [def.newC(ctx)] }) },
      { demo: 'circle', say: 'Draw a ring around cubes to join them into 1 tower.', show: ctx => { const G = geo(ctx.s); return { pts: ellipse(ctx, G.tx(0) + Q * 1.2, G.base - Q * 1.5, Q * 2.2, Q * 1.8) }; } },
      { demo: 'field', say: 'Tap a ? to see how many cubes.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]') || elC(ctx, '[data-tower="0"]')] }) },
    ],
    tips: ['Ask "Which tower is taller? How many more?" Line the towers up at the bottom, then look at the difference.',
      'Break a tower of 10 into 6 and 4 (tap a cube, then Break here) to show a number bond; join them again with a ring.',
      'Each tower starts in its own color, so a moved cube shows where it came from.',
      'Tap the dashed place on the right for a new tower, or drag cubes there.',
      'The gear has Towers − and +, Join every tower into 1 and Take the empty towers away.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s), j = Math.max(0, ctx.s.tw[0].length - 1), [x, y] = G.at(0, j); return R2S(ctx, x, y, Q, Q); }, say: 'Tap a cube to pick it, then use − and + under the picture.', side: 'right' },
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, G.tx(G.T), G.base - Q * 3, Q, Q * 3); }, say: 'Drag cubes here to make a new tower.', side: 'right' },
      HELPBTN],
    geo, cnt, TCOL,
  };
  TK.define(def);
})();
