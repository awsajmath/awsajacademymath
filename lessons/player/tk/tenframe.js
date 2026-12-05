/* Kit tool: tenframe (Ten frame, five frame, double ten frame, more frames). Key and setup keys as before:
   { k: 'tenframe', count | n, count2, frames, five: true }.
   count fills the boxes in order with red counters; count2 adds yellow counters (a second number): in the second frame when
   count is 10 or less (8 + 7 on a double ten frame), else straight after count (13 + 7 = 20); frames: 1 keeps both numbers in
   one frame (3 + 2 in a ten frame); five: true is a five frame (and its count2 goes in the same frame). frames 3-10 (or a
   count over 20) draw one ten frame per 10, two to a row. With no set-up: one empty ten frame (the old slide piece).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap an empty box = a counter; tap a counter = flip it red /
   yellow; drag a counter to another box (onto a counter = swap), drag it off the tool = take it away. Under the picture:
   Counters − / + (hold to go faster); behind the gear: New counters Red | Yellow, Five frame | Ten
   frame, Frames − / +, Fill every frame, Empty every frame. Show steps: count in fives, then how many more make 10. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1; if (!TK || !W1) return;
  const { clamp, int, num, icon, NS, P2S, R2S, elC, ellipse, HELPBTN, pt, size } = TK.util;
  const B = 84, GX = 48, GY = 70;
  const N = s => s.f.filter(Boolean).length, NC = (s, c) => s.f.filter(x => x === c).length;
  const per = s => s.five ? 5 : 10;
  function geo(s) {
    const z = per(s), cols = s.nf > 1 ? (s._cols || 2) : 1, rows = Math.ceil(s.nf / cols), fw = 5 * B, fh = (s.five ? 1 : 2) * B;
    // one frame has no label under it (the tab's title names it): the frame fills the picture (Tim, 4 Dec)
    const gy = s.nf > 1 ? GY : 0, W = cols * fw + (cols - 1) * GX + 16, H = rows * (fh + gy) + (s.nf > 1 ? 4 : 0) + 16;
    const F = fi => [8 + (fi % cols) * (fw + GX), 8 + Math.floor(fi / cols) * (fh + gy)];
    const box = i => { const fi = Math.floor(i / z), j = i % z, [x, y] = F(fi); return [x + (j % 5) * B, y + Math.floor(j / 5) * B, B, B]; };
    return { z, cols, rows, fw, fh, W, H, F, box };
  }
  function boxAt(s, G, x, y) { for (let i = 0; i < s.f.length; i++) if (W1.inRect(G.box(i), x, y)) return i; return -1; }
  const words = (n, c) => `${n} ${c === 2 ? 'yellow' : 'red'} counter${n === 1 ? '' : 's'}`;

  const def = {
    key: 'tenframe', title: 'Ten frame', icon: '🔟', place: 'tab', kit: 'Counting', headH: 0, winId: 'p-tenframe', fluid: 'both',
    // more frames: two to a row, or one under another when that draws them bigger in this room (kept off the saved state)
    fitRoom(ctx) {
      const s = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, set = c => Object.defineProperty(s, '_cols', { value: c, writable: true, configurable: true, enumerable: false });
      set(2); if (s.nf < 2 || !(rm.w > 40 && rm.h > 40)) return;
      const k = c => { set(c); const G = geo(s); return Math.min(rm.w / G.W, rm.h / G.H); }, k2 = k(2);
      set(k(1) > k2 * 1.05 ? 1 : 2);
    },
    winW: (ctx, AW) => Math.min(AW * 0.6, ctx.s.nf > 1 ? 1000 : 700),
    swatches: [['#e53935', 'Red'], ['#fdd835', 'Yellow']].concat(TK.util.COLORS.filter(c => !/E53935|FDD835/i.test(c[0]))),
    init(cfg) {
      const c = Object.assign({}, cfg); if (c.count == null && c.n != null) c.count = c.n;
      const five = !!c.five, z = five ? 5 : 10, has2 = Number.isFinite(num(c.count2, NaN));
      const n1 = Math.max(0, int(c.count, 0)), n2 = has2 ? Math.max(0, int(c.count2, 0)) : 0, fr = int(c.frames, 0);
      let nf, f;
      const seq = () => { nf = clamp(Math.max(fr, Math.ceil((n1 + n2) / z), 1), 1, 10); f = new Array(nf * z).fill(0); let i = 0; for (let k = 0; k < n1 && i < f.length; k++) f[i++] = 1; for (let k = 0; k < n2 && i < f.length; k++) f[i++] = 2; };
      if (five || !has2 || fr === 1 || n1 > z) seq();
      else { nf = clamp(Math.max(fr, 2), 2, 10); f = new Array(nf * z).fill(0); for (let k = 0; k < n1; k++) f[k] = 1; for (let k = 0; k < Math.min(n2, z); k++) f[z + k] = 2; }
      return { five, nf, f, paint: 1, two: has2 || n2 > 0 };
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.f)) s.f = new Array(10).fill(0); s.nf = Math.max(1, Math.ceil(s.f.length / per(s))); },
    read(ctx) {
      const s = ctx.s, n = N(s), to = s.five && s.nf === 1 ? 5 : Math.max(10, Math.ceil(n / 10) * 10 || 10), more = to - n;
      const out = [{ k: 'n', label: 'How many?', val: String(n), big: true }, { k: 'm', label: `More to make ${to}`, val: String(more) }];
      if (s.two || NC(s, 2)) out.push({ k: 'r', label: 'Red', val: String(NC(s, 1)), small: true }, { k: 'y', label: 'Yellow', val: String(NC(s, 2)), small: true });
      return out;
    },
    // what the model shows (tools_touch_test: Load puts every given number on the tool, the answer hidden)
    shows(ctx) { const s = ctx.s, out = [String(NC(s, 1))]; if (s.two || NC(s, 2)) out.push(String(NC(s, 2))); if (ctx.shown('n')) out.push(String(N(s))); if (ctx.shown('m')) out.push(def.read(ctx)[1].val); return out; },
    controls(ctx) {
      const s = ctx.s, z = per(s), n = N(s);
      return [
        { t: 'step', k: 'n', label: 'Counters', val: n, min: 0, max: 10 * z, inc: () => def.add(ctx), dec: () => def.takeLast(ctx) },
        { t: 'seg', k: 'paint', label: 'New counters', val: s.paint, opt: true, opts: [[1, '<i class="wy-sh" style="--sw:#e53935;border-radius:50%"></i> Red'], [2, '<i class="wy-sh" style="--sw:#fdd835;border-radius:50%"></i> Yellow']], pick: v => { s.paint = +v; s.two = s.two || +v === 2; } },
        { t: 'seg', k: 'five', label: 'Frame', val: s.five ? 1 : 0, opt: true, opts: [[1, 'Five frame'], [0, 'Ten frame']], pick: v => { def.shape(s, !!+v); } },
        { t: 'step', k: 'fr', label: 'Frames', val: s.nf, min: 1, max: 10, opt: true, inc: () => def.frames(s, s.nf + 1), dec: () => { if (def.frames(s, s.nf - 1) === false) { ctx.toast('Take the counters out of the last frame first'); return false; } } },
        { t: 'btn', k: 'fill', label: 'Fill every frame', ic: 'fill', opt: true, dis: n === s.f.length, why: 'Every frame is full', run: () => { s.f = s.f.map(x => x || s.paint); } },
        { t: 'btn', k: 'empty', label: 'Empty every frame', ic: 'trash', opt: true, dis: !n, why: 'The frames are empty', run: () => { s.f = s.f.map(() => 0); s.col = {}; } },
      ];
    },
    // Show steps: one row of 5 at a time (lit, with the running total), a frame at a time when there are many rows,
    // then the empty boxes (how many more make 10)
    steps(ctx) {
      const s = ctx.s, n = N(s); if (!n) return [];
      const z = per(s), pl = (k, w) => `${k} ${w}${k === 1 ? '' : 's'}`, rows = [];
      for (let r = 0; r * 5 < s.f.length; r++) { const ids = []; for (let i = r * 5; i < r * 5 + 5 && i < s.f.length; i++) if (s.f[i]) ids.push(i); if (ids.length) rows.push({ ids, name: `Row ${r + 1}` }); }
      let parts = rows;
      if (rows.length > 8) { parts = []; for (let fi = 0; fi < s.nf; fi++) { const ids = []; for (let i = fi * z; i < fi * z + z; i++) if (s.f[i]) ids.push(i); if (ids.length) parts.push({ ids, name: `Frame ${fi + 1}` }); } }
      let tot = 0;
      const out = parts.map((p, k) => {
        const prev = tot, c = p.ids.length, last = k === parts.length - 1; tot += c;
        return { say: `${p.name}: ${pl(c, 'counter')}${k ? `. ${prev} + ${c} = ${tot}` : ''}`, hi: p.ids.map(i => `[data-ctr="${i}"]`), run: S => { if (last) S.rev.n = true; } };
      });
      const to = s.five && s.nf === 1 ? 5 : Math.max(10, Math.ceil(n / 10) * 10), more = to - n;
      const empty = []; for (let i = 0; i < Math.min(to, s.f.length) && empty.length < more; i++) if (!s.f[i]) empty.push(i);
      out.push({ say: more ? `${pl(more, 'empty box')}: ${n} + ${more} = ${to}. ${more} more make ${to}` : `${n} fills the frame${n > 10 ? 's' : ''}`,
        hi: more ? empty.map(i => `[data-box="${i}"]`) : '[data-ctr]', run: S => { S.rev.n = true; S.rev.m = true; } });
      return out;
    },
    grow(s, need) { const z = per(s); while (s.f.length < need && s.nf < 10) { s.nf++; s.f = s.f.concat(new Array(z).fill(0)); } },
    setN(s, v) {    // v counters, filled in order (keeps the counters that stay)
      this.grow(s, v); let n = N(s);
      for (let i = 0; i < s.f.length && n < v; i++) if (!s.f[i]) { s.f[i] = s.paint; n++; }
      for (let i = s.f.length - 1; i >= 0 && n > v; i--) if (s.f[i]) { s.f[i] = 0; delete s.col[i]; n--; }
    },
    setC(s, c, v) {
      let k = NC(s, c); this.grow(s, v + NC(s, 3 - c));
      for (let i = 0; i < s.f.length && k < v; i++) if (!s.f[i]) { s.f[i] = c; k++; }
      for (let i = s.f.length - 1; i >= 0 && k > v; i--) if (s.f[i] === c) { s.f[i] = 0; delete s.col[i]; k--; }
      s.two = true;
    },
    frames(s, v) {
      const z = per(s); if (v < s.nf && s.f.slice(v * z).some(Boolean)) return false;
      s.f = v > s.nf ? s.f.concat(new Array((v - s.nf) * z).fill(0)) : s.f.slice(0, v * z); s.nf = v;
      Object.keys(s.col).forEach(i => { if (+i >= s.f.length) delete s.col[i]; });
    },
    shape(s, five) {         // five frame <-> ten frame: the counters keep their order
      if (s.five === five) return; const list = s.f.map((x, i) => [x, s.col[i]]).filter(x => x[0]), z = five ? 5 : 10;
      s.five = five; s.nf = clamp(Math.ceil(list.length / z) || 1, 1, 10); s.f = new Array(s.nf * z).fill(0); s.col = {};
      list.slice(0, s.f.length).forEach(([x, c], i) => { s.f[i] = x; if (c) s.col[i] = c; });
    },
    summary: ctx => { const s = ctx.s; return { frames: s.nf, five: s.five, count: NC(s, 1), count2: NC(s, 2), total: N(s), boxes: s.f.join(''), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      this.fitRoom(ctx);
      const { s, v } = ctx, G = geo(s), sel = new Set(ctx.sel && ctx.sel.ids || []), fsel = ctx.sel && ctx.sel.frame;
      let g = '';
      for (let fi = 0; fi < s.nf; fi++) {
        const [x, y] = G.F(fi);
        g += `<rect class="tf-frame${fsel === fi ? ' hi' : ''}" x="${x}" y="${y}" width="${G.fw}" height="${G.fh}" rx="6"/>`;
        const n = s.f.slice(fi * G.z, fi * G.z + G.z).filter(Boolean).length;
        if (s.nf > 1) g += `<g class="tf-fl" data-frame="${fi}"><rect x="${x}" y="${y + G.fh + 6}" width="${G.fw}" height="52" rx="12" class="fb-bar"/>` +
          `<text x="${x + G.fw / 2}" y="${y + G.fh + 33}" font-size="${Math.min(40, 28 * (ctx.z || 1))}" text-anchor="middle" dominant-baseline="middle" class="tf-lab">${s.nf > 1 ? 'Frame ' + (fi + 1) : s.five ? 'Five frame' : 'Ten frame'}${n === G.z ? ' · full' : ''}</text></g>`;
      }
      s.f.forEach((c, i) => {
        const [bx, by] = G.box(i);
        g += `<rect class="tf-box${ctx.sel && ctx.sel.box === i ? ' hi' : ''}" data-box="${i}" x="${bx}" y="${by}" width="${B}" height="${B}"/>`;
      });
      for (let fi = 0; fi < s.nf; fi++) { const [x, y] = G.F(fi); if (!s.five) g += `<line class="tf-mid" x1="${x}" x2="${x + G.fw}" y1="${y + B}" y2="${y + B}"/>`; g += `<rect x="${x}" y="${y}" width="${G.fw}" height="${G.fh}" rx="6" fill="none" class="tf-mid"/>`; }
      s.f.forEach((c, i) => {
        if (!c) return; const [bx, by] = G.box(i), cx = bx + B / 2, cy = by + B / 2, r = B * 0.39, cc = s.col[i];
        g += `<g class="tf-ctr${sel.has(i) ? ' sel' : ''}" data-ctr="${i}"><rect class="hit" x="${bx + 4}" y="${by + 4}" width="${B - 8}" height="${B - 8}" rx="12"/>` +
          `<circle cx="${cx}" cy="${cy}" r="${r}" class="tf-c${c}"${cc ? ` style="fill:${cc}"` : ''}/><ellipse class="tf-shine" cx="${cx - r * 0.32}" cy="${cy - r * 0.38}" rx="${r * 0.34}" ry="${r * 0.2}" transform="rotate(-30 ${cx - r * 0.32} ${cy - r * 0.38})"/></g>`;
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="${s.five ? 'Five' : 'Ten'} frame">${g}</svg>`;
      if (s.nf > 1) ctx.minFs = Math.min(40, 28 * (ctx.z || 1)); size(ctx, G.W, G.H);
    },
    add(ctx, i) { const s = ctx.s; if (i == null) i = s.f.indexOf(0); if (i < 0) { if (s.nf >= 10) { ctx.toast('Every frame is full'); return false; } this.grow(s, s.f.length + 1); i = s.f.indexOf(0); } s.f[i] = s.paint; delete s.col[i]; },
    takeLast(ctx) { const s = ctx.s; for (let i = s.f.length - 1; i >= 0; i--) if (s.f[i]) { s.f[i] = 0; delete s.col[i]; return; } ctx.toast('There are no counters to take away'); return false; },
    take(ctx, ids) { ids.forEach(i => { ctx.s.f[i] = 0; delete ctx.s.col[i]; }); },
    flip(ctx, ids) { ids.forEach(i => { if (ctx.s.f[i]) { ctx.s.f[i] = 3 - ctx.s.f[i]; delete ctx.s.col[i]; } }); ctx.s.two = true; },
    move(ctx, i, j) {        // to an empty box; onto a counter = swap
      const s = ctx.s; if (i === j) return false;
      const a = [s.f[i], s.col[i]], b = [s.f[j], s.col[j]];
      s.f[j] = a[0]; s.f[i] = b[0]; if (a[1]) s.col[j] = a[1]; else delete s.col[j]; if (b[1]) s.col[i] = b[1]; else delete s.col[i];
    },
    parts: '[data-ctr], [data-box], [data-frame]',
    partLabel: (ctx, el) => el.dataset.ctr ? (ctx.s.f[+el.dataset.ctr] === 2 ? 'Yellow counter' : 'Red counter') : el.dataset.box ? 'Empty box ' + (+el.dataset.box % per(ctx.s) + 1) : 'Frame ' + (+el.dataset.frame + 1),
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-ctr]'); return c ? 'c' + c.dataset.ctr : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const i = +id.slice(1); if (!ctx.s.f[i]) return; if (c) ctx.s.col[i] = c; else delete ctx.s.col[i]; },
    // a tap acts at once (no pop-up): an empty box gets a counter, a counter flips red / yellow
    tap(ctx, el) {
      TK.closePops();
      const c = el.closest && el.closest('[data-ctr]'), b = el.closest && el.closest('[data-box]');
      if (c) { const i = +c.dataset.ctr; return ctx.act(() => this.flip(ctx, [i])); }
      if (b) return ctx.act(() => this.add(ctx, +b.dataset.box));
    },
    mount(ctx) {
      const { v } = ctx;
      W1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-ctr]'); return c ? { i: +c.dataset.ctr } : null; },
        lift: (ref, on) => { const el = v.box.querySelector(`[data-ctr="${ref.i}"]`); if (el) el.classList.toggle('sel', on); },
        over: (ref, p) => { const s = ctx.s, G = geo(s), j = boxAt(s, G, p[0], p[1]); v.box.querySelectorAll('.tf-box').forEach(r => r.classList.toggle('hi', +r.dataset.box === j && j !== ref.i));
          return j < 0 ? { text: 'Take it away' } : j === ref.i ? null : { text: s.f[j] ? 'Swap' : 'Move here', go: true }; },
        drop: (ref, p) => { const s = ctx.s, G = geo(s), j = boxAt(s, G, p[0], p[1]); if (j < 0) return ctx.act(() => this.take(ctx, [ref.i])); if (j === ref.i) return ctx.draw(); ctx.act(() => this.move(ctx, ref.i, j)); },
        noRing: () => true,
      });
    },
    boxC(ctx, i) { const G = geo(ctx.s), [x, y] = G.box(clamp(i, 0, ctx.s.f.length - 1)); return P2S(ctx, x + B / 2, y + B / 2); },
    help: [
      { demo: 'tap', say: 'Tap an empty box to put a counter in it.', show: ctx => ({ tap: true, pts: [def.boxC(ctx, Math.max(0, ctx.s.f.indexOf(0)))] }) },
      { demo: 'colour', say: 'Tap a counter to flip it red or yellow.', show: ctx => ({ tap: true, pts: [def.boxC(ctx, Math.max(0, ctx.s.f.findIndex(Boolean)))] }) },
      { demo: 'step', say: 'Use Counters − and + to add or take away counters.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="n"][data-cd="1"]')] }) },
      { demo: 'drag', say: 'Drag a counter to another box. Drag it out to take it away.', show: ctx => { const i = Math.max(0, ctx.s.f.findIndex(Boolean)); return { pts: [def.boxC(ctx, i), def.boxC(ctx, i + 2), def.boxC(ctx, i + 4)] }; } },
      { demo: 'field', say: 'Tap a ? to see how many, and how many more make 10.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="m"]')] }) },
    ],
    tips: ['Ask "How many more to make 10?" before showing it; the empty boxes are the answer.',
      'Two colors show two numbers: 8 red + 7 yellow, then move yellow counters to fill the first frame (make 10).',
      'The gear has Five frame | Ten frame, more frames, Fill every frame and Empty every frame.',
      'Keep "How many?" hidden and let students subitize the rows of 5 first.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s), [x, y] = G.box(Math.max(0, ctx.s.f.indexOf(0))); return R2S(ctx, x, y, B, B); }, say: 'Tap an empty box to put a counter in it.', side: 'right' },
      { at: ctx => { const G = geo(ctx.s), [x, y] = G.F(0); return R2S(ctx, x, y, G.fw, G.fh); }, say: 'Tap a counter to flip its color. Drag it off to take it away.', side: 'below' },
      HELPBTN],
    geo, N, NC,
  };
  TK.define(def);
})();
