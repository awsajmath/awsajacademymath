/* Kit tool: cube (Unit cubes / cube towers) and its preset cubes. Keys and set-up keys as before:
   { k: 'cube', towers: [6, 4] } or { k: 'cube', n | count: 5 } (one tower), { k: 'cubes', towers: [5, 3] }. A tower of 0 keeps its
   place. With no set-up: one cube. The old tool put the cubes on the slide as pieces; here they snap into towers on a mat.
   Each tower starts in its own colour and a cube keeps its colour when it moves.
   Gestures: drag a cube (it takes the cubes above it) onto another tower, onto the dashed place (a new tower) or off the mat
   (take away); tap a cube -> bubble (break the tower here, add a cube on top, colour, take it away); tap a tower's count ->
   bubble (add / take a cube, colour the tower, take the tower away); ring cubes -> group bubble (join into one tower, colour, take away). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, int, NS, P2S, R2S, elC, ellipse, HELPBTN, pt, size } = TK.util;
  const Q = 56, GAP = 46, X0 = 24, TOP = 24, LAB = 70, MAXH = 30;
  const TCOL = ['#3b7dd8', '#e5484d', '#2fb36b', '#f5c518', '#f28c28', '#9b59b6', '#ec7fb0', '#9c6b3f'];
  const cnt = s => s.tw.reduce((a, t) => a + t.length, 0);
  function geo(s) {
    const T = s.tw.length, hi = Math.max(5, ...s.tw.map(t => t.length)) + 1, W = X0 * 2 + (T + 1) * (Q + GAP), H = TOP + hi * Q + LAB;
    const base = TOP + hi * Q, tx = i => X0 + i * (Q + GAP) + GAP / 2;
    return { T, W: Math.max(W, 520), H, base, tx, at: (i, j) => [tx(i), base - (j + 1) * Q] };
  }
  const where = (ctx, p) => { const s = ctx.s, G = geo(s); if (p[0] < 0 || p[1] < 0 || p[0] > G.W || p[1] > G.H) return -2; for (let i = 0; i <= G.T; i++) { const x = G.tx(i); if (p[0] >= x - GAP / 2 && p[0] < x + Q + GAP / 2) return i; } return -2; };
  const def = {
    key: 'cube', aliases: ['cubes'], title: 'Cubes', icon: '🧊', place: 'tab', kit: 'Counting', headH: 0, winId: 'p-cube',
    titleFor: k => k === 'cubes' ? 'Cube towers' : 'Cubes',
    winW: (ctx, AW) => Math.min(AW * 0.55, Math.max(640, geo(ctx.s).W * 0.85 + 60)),
    init(cfg) {
      let tw = W2.list(cfg.towers).map(x => clamp(int(x, 0), 0, MAXH));
      if (!tw.length) { const n = int(cfg.n != null ? cfg.n : cfg.count, 0); tw = [n > 0 ? clamp(n, 1, MAXH) : 1]; }
      tw = tw.slice(0, 10); let id = 0;
      const s = { tw: tw.map((h, i) => Array.from({ length: h }, () => ({ id: id++, b: i % TCOL.length }))), nid: id };
      s.rev = Object.assign({ T: true }, Object.fromEntries(Array.from({ length: 10 }, (x, i) => ['t' + i, true])));   // the towers' own counts show; the total (and a single tower's count) is ?
      return s;
    },
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.tw) || !s.tw.length) s.tw = [[]]; s.nid = Math.max(s.nid || 0, ...s.tw.flat().map(c => c.id + 1), 0); },
    read(ctx) {
      const s = ctx.s, T = s.tw.length, out = [];
      if (T === 1) return [{ k: 'n', label: 'How many cubes?', val: String(cnt(s)), big: true }];
      if (T <= 3) s.tw.forEach((t, i) => out.push({ k: 't' + i, label: 'Tower ' + (i + 1), val: String(t.length) }));
      else out.push({ k: 'T', label: 'Towers', val: String(T), small: true });
      if (T === 2) out.push({ k: 'd', label: 'Difference', val: String(Math.abs(s.tw[0].length - s.tw[1].length)), small: true });
      out.push({ k: 'n', label: 'Total', val: String(cnt(s)), big: true });
      return out;
    },
    edit: Object.assign({ n: ctx => ctx.s.tw.length === 1 ? def.towerEd(ctx, 0) : null },
      ...[0, 1, 2].map(i => ({ ['t' + i]: ctx => def.towerEd(ctx, i) }))),
    towerEd: (ctx, i) => ({ title: `How many cubes in tower ${i + 1}? (0 to ${MAXH})`, value: ctx.s.tw[i].length, ok: v => Number.isInteger(v) && v >= 0 && v <= MAXH ? def.setH(ctx.s, i, v) : false }),
    setH(s, i, v) { const t = s.tw[i]; while (t.length < v) t.push({ id: s.nid++, b: i % TCOL.length }); while (t.length > v) delete s.col[t.pop().id]; },
    summary: ctx => { const s = ctx.s; return { towers: s.tw.map(t => t.length), total: cnt(s), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    note(ctx) { const s = ctx.s; if (s.tw.length !== 2 || !ctx.shown('d')) return ''; const [a, b] = s.tw.map(t => t.length); return a === b ? '<span class="w2-big">The towers are the same height</span>' : `<span class="w2-big">Tower ${a > b ? 1 : 2} has ${Math.abs(a - b)} more</span>`; },
    colOf: (s, c) => s.col[c.id] || TCOL[c.b % TCOL.length],
    draw(ctx) {
      const { s, v } = ctx, G = geo(s), sel = new Set(ctx.sel && ctx.sel.ids || []), ts = ctx.sel && ctx.sel.tower;
      let g = `<rect class="w2-mat" x="4" y="4" width="${G.W - 8}" height="${G.H - 8}" rx="18"/>`;
      s.tw.forEach((t, i) => {
        const x = G.tx(i);
        g += `<line class="cu-base" x1="${x - 10}" x2="${x + Q + 10}" y1="${G.base + 3}" y2="${G.base + 3}"/>`;
        t.forEach((c, j) => {
          const [cx, cy] = G.at(i, j);
          g += `<g class="cu-it${sel.has(c.id) ? ' sel' : ''}" data-cube="${c.id}"><rect class="w2-hit" x="${cx - 6}" y="${cy - 1}" width="${Q + 12}" height="${Q + 2}" rx="8"/>` +
            `<rect class="cu-c" x="${cx}" y="${cy}" width="${Q}" height="${Q}" rx="5" style="fill:${this.colOf(s, c)}"/><rect class="cu-top" x="${cx + 5}" y="${cy + 5}" width="${Q - 10}" height="9" rx="3"/><rect class="cu-side" x="${cx + Q - 11}" y="${cy + 5}" width="6" height="${Q - 10}" rx="3"/></g>`;
        });
        const n = t.length, lab = s.tw.length > 1 ? ctx.shown('t' + i) : ctx.shown('n');
        g += `<g data-tower="${i}" class="w2-q${lab ? ' on' : ''}"><rect x="${x - 6}" y="${G.base + 14}" width="${Q + 12}" height="48" rx="12"${ts === i ? ' style="stroke:var(--accent);stroke-width:5"' : ''}/>` +
          `<text x="${x + Q / 2}" y="${G.base + 39}" font-size="28" text-anchor="middle" dominant-baseline="middle" font-weight="700" class="${lab ? 'w2-ink' : 'hs-q'}">${lab ? n : '?'}</text></g>`;
      });
      const nx = G.tx(G.T);
      g += `<rect class="cu-slot" data-new="1" x="${nx}" y="${G.base - Q * 3}" width="${Q}" height="${Q * 3}" rx="8"/><text class="w2-lab" x="${nx + Q / 2}" y="${G.base + 39}" font-size="18" text-anchor="middle" dominant-baseline="middle">new</text>`;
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
    cubeActs(ctx, ref) {
      const s = ctx.s, f = this.find(s, ref.id); if (!f) return null; const [i, j] = f; ctx.sel = { ids: [ref.id] };
      return { title: `Cube ${j + 1} of tower ${i + 1}`, acts: [
        { id: 'brk', ic: 'brk', label: 'Break the tower here', hint: 'Or drag this cube to the dashed place', pri: true, dis: j === 0, why: 'This is the bottom cube', run: () => this.moveUp(ctx, ref.id, s.tw.length) },
        { id: 'add', ic: 'plus', label: 'Add a cube on top', hint: 'The tower grows by 1', run: () => this.addTop(ctx, i) },
        W2.colAct(() => s.col[ref.id] || null, c => this.setCol(ctx, 'c' + ref.id, c), 'Colour this cube'),
        { id: 'take', ic: 'minus', label: 'Take it away', hint: 'Or drag it off the mat', close: true, run: () => this.take(ctx, [ref.id]) }] };
    },
    towerActs(ctx, i) {
      const s = ctx.s; if (i >= s.tw.length) return null; const t = s.tw[i]; ctx.sel = { tower: i };
      return { title: `Tower ${i + 1}: ${W2.plural(t.length, 'cube')}`, acts: [
        { id: 'add', ic: 'plus', label: 'Add a cube', hint: 'On top of this tower', pri: true, dis: t.length >= MAXH, why: `Up to ${MAXH} cubes in a tower`, run: () => this.addTop(ctx, i) },
        { id: 'sub', ic: 'minus', label: 'Take a cube', hint: 'From the top of this tower', dis: !t.length, why: 'This tower has no cubes', run: () => { delete s.col[t.pop().id]; } },
        W2.colAct(() => t.length ? s.col[t[0].id] || null : null, c => t.forEach(x => this.setCol(ctx, 'c' + x.id, c)), 'Colour every cube in this tower', 'Colour the tower'),
        { id: 'del', ic: 'trash', label: 'Take the tower away', hint: 'Takes away the tower and its cubes', dis: s.tw.length < 2, why: 'Keep at least 1 tower', close: true, run: () => { t.forEach(c => delete s.col[c.id]); s.tw.splice(i, 1); } }] };
    },
    groupActs(ctx, ref) {
      const s = ctx.s; if (ref.gone) return null; ref.ids = ref.ids.filter(i => this.find(s, i)); if (!ref.ids.length) return null; ctx.sel = { ids: ref.ids };
      return { title: `${W2.plural(ref.ids.length, 'cube')} circled`, acts: [
        { id: 'join', ic: 'join', label: 'Join them into 1 tower', hint: 'Count them in one tower', pri: true, dis: ref.ids.length < 2, why: 'Circle 2 or more cubes', run: () => {
          const ord = s.tw.flat().filter(c => ref.ids.includes(c.id)), to = this.find(s, ord[0].id)[0];
          if (s.tw[to].filter(c => !ref.ids.includes(c.id)).length + ord.length > MAXH) { ctx.toast(`Up to ${MAXH} cubes in a tower`); return false; }
          s.tw = s.tw.map(t => t.filter(c => !ref.ids.includes(c.id))); s.tw[to].push(...ord); } },
        W2.colAct(() => s.col[ref.ids[0]] || null, c => ref.ids.forEach(i => this.setCol(ctx, 'c' + i, c)), 'Show these cubes in one colour', 'Colour them'),
        { id: 'take', ic: 'minus', label: 'Take them away', hint: 'Takes away the circled cubes', close: true, run: () => { this.take(ctx, ref.ids); ref.gone = true; } }] };
    },
    tap(ctx, el, at) {
      TK.closePops(); const s = ctx.s;
      const c = el.closest && el.closest('[data-cube]'), t = el.closest && el.closest('[data-tower]'), nw = el.closest && el.closest('[data-new]');
      if (c) { const ref = { id: +c.dataset.cube }; ctx.sel = { ids: [ref.id] }; ctx.draw(); return ctx.bubble(at, () => this.cubeActs(ctx, ref)); }
      if (t) {
        const i = +t.dataset.tower, k = s.tw.length === 1 ? 'n' : 't' + i;
        if (!ctx.shown(k)) { ctx.act(() => { s.rev[k] = true; }); return; }
        ctx.sel = { tower: i }; ctx.draw(); return ctx.bubble(at, () => this.towerActs(ctx, i));
      }
      if (nw) ctx.act(() => { if (s.tw.length >= 10) { ctx.toast('Up to 10 towers'); return false; } s.tw.push([{ id: s.nid++, b: s.tw.length % TCOL.length }]); s.rev['t' + (s.tw.length - 1)] = true; });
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
          if (w === -2) return ctx.act(() => this.take(ctx, s.tw[f[0]].slice(f[1]).map(c => c.id)));
          ctx.act(() => this.moveUp(ctx, ref.id, w)); },
        ring: (ids, r, e) => { const ref = { ids }; ctx.sel = { ids }; ctx.draw(); ctx.bubble(pt(e), () => this.groupActs(ctx, ref)); },
        inside: r => { const s = ctx.s, G = geo(s), ids = []; s.tw.forEach((t, i) => t.forEach((c, j) => { const [x, y] = G.at(i, j), inn = W1.inRect(r, x + Q / 2, y + Q / 2); const el = v.box.querySelector(`[data-cube="${c.id}"]`); if (el) el.classList.toggle('sel', inn); if (inn) ids.push(c.id); })); return ids; },
        good: ids => ids.length > 1,
      });
    },
    cubeC(ctx, i, j) { const G = geo(ctx.s), [x, y] = G.at(i, j); return P2S(ctx, x + Q / 2, y + Q / 2); },
    newC(ctx) { const G = geo(ctx.s); return P2S(ctx, G.tx(G.T) + Q / 2, G.base - Q * 1.5); },
    help: [
      { demo: 'drag', say: 'Drag a cube onto another tower. The cubes above it come too.', show: ctx => { const s = ctx.s, j = Math.max(0, s.tw[0].length - 1); return { pts: [def.cubeC(ctx, 0, j), s.tw.length > 1 ? def.cubeC(ctx, 1, s.tw[1].length) : def.newC(ctx)] }; } },
      { demo: 'tap', say: 'Tap a cube to break the tower there, or colour it.', show: ctx => ({ tap: true, pts: [def.cubeC(ctx, 0, Math.max(0, ctx.s.tw[0].length - 1))] }) },
      { demo: 'circle', say: 'Draw a ring around cubes to join them into 1 tower.', show: ctx => { const G = geo(ctx.s); return { pts: ellipse(ctx, G.tx(0) + Q * 1.2, G.base - Q * 1.5, Q * 2.2, Q * 1.8) }; } },
      { demo: 'field', say: 'Tap a ? to see how many cubes.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]')] }) },
    ],
    tips: ['Ask "Which tower is taller? How many more?" Line the towers up at the bottom, then look at the difference.',
      'Break a tower of 10 into 6 and 4 (tap a cube) to show a number bond; join them again with a ring.',
      'Each tower starts in its own colour, so a moved cube shows where it came from.',
      'The dashed place on the right makes a new tower: drag cubes there.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s), j = Math.max(0, ctx.s.tw[0].length - 1), [x, y] = G.at(0, j); return R2S(ctx, x, y, Q, Q); }, say: 'Tap a cube to see what you can do.', side: 'right' },
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, G.tx(G.T), G.base - Q * 3, Q, Q * 3); }, say: 'Drag cubes here to make a new tower.', side: 'right' },
      HELPBTN],
    geo, cnt, TCOL,
  };
  TK.define(def);
})();
