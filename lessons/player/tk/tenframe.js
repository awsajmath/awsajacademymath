/* Kit tool: tenframe (Ten frame, five frame, double ten frame, more frames). Key and setup keys as before:
   { k: 'tenframe', count | n, count2, frames, five: true }.
   count fills the boxes in order with red counters; count2 adds yellow counters (a second number): in the second frame when
   count is 10 or less (8 + 7 on a double ten frame), else straight after count (13 + 7 = 20); frames: 1 keeps both numbers in
   one frame (3 + 2 in a ten frame); five: true is a five frame (and its count2 goes in the same frame). frames 3-10 (or a
   count over 20) draw one ten frame per 10, two to a row. With no set-up: one empty ten frame (the old slide piece).
   Gestures: tap an empty box = a counter (the one tool where a tap acts at once: nothing is lost); tap a counter = bubble
   (flip colour, colour, take away); drag a counter to another box (or out = take it away); ring counters = group bubble;
   + / − at the top. Every gesture is also a bubble action. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1; if (!TK || !W1) return;
  const { clamp, int, num, icon, NS, P2S, R2S, elC, ellipse, HELPBTN, pt, size } = TK.util;
  const B = 84, GX = 48, GY = 70;
  const N = s => s.f.filter(Boolean).length, NC = (s, c) => s.f.filter(x => x === c).length;
  const per = s => s.five ? 5 : 10;
  function geo(s) {
    const z = per(s), cols = s.nf > 1 ? 2 : 1, rows = Math.ceil(s.nf / cols), fw = 5 * B, fh = (s.five ? 1 : 2) * B;
    const W = cols * fw + (cols - 1) * GX + 40, H = rows * (fh + GY) + 4;
    const F = fi => [20 + (fi % cols) * (fw + GX), 16 + Math.floor(fi / cols) * (fh + GY)];
    const box = i => { const fi = Math.floor(i / z), j = i % z, [x, y] = F(fi); return [x + (j % 5) * B, y + Math.floor(j / 5) * B, B, B]; };
    return { z, cols, rows, fw, fh, W, H, F, box };
  }
  function boxAt(s, G, x, y) { for (let i = 0; i < s.f.length; i++) if (W1.inRect(G.box(i), x, y)) return i; return -1; }
  const words = (n, c) => `${n} ${c === 2 ? 'yellow' : 'red'} counter${n === 1 ? '' : 's'}`;

  const def = {
    key: 'tenframe', title: 'Ten frame', icon: '🔟', place: 'tab', kit: 'Counting', headH: 70, winId: 'p-tenframe',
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
    edit: {
      n: ctx => ({ title: `How many counters? (0 to ${10 * per(ctx.s)})`, value: N(ctx.s), ok: v => Number.isInteger(v) && v >= 0 && v <= 10 * per(ctx.s) ? def.setN(ctx.s, v) : false }),
      r: ctx => ({ title: `How many red? (0 to ${10 * per(ctx.s)})`, value: NC(ctx.s, 1), ok: v => Number.isInteger(v) && v >= 0 && v + NC(ctx.s, 2) <= 10 * per(ctx.s) ? def.setC(ctx.s, 1, v) : false, bad: 'That many do not fit' }),
      y: ctx => ({ title: `How many yellow? (0 to ${10 * per(ctx.s)})`, value: NC(ctx.s, 2), ok: v => Number.isInteger(v) && v >= 0 && v + NC(ctx.s, 1) <= 10 * per(ctx.s) ? def.setC(ctx.s, 2, v) : false, bad: 'That many do not fit' }),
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
    settings: {
      fr: ctx => ({ title: 'How many frames? (1 to 10)', value: ctx.s.nf, ok: v => Number.isInteger(v) && v >= 1 && v <= 10 ? def.frames(ctx.s, v) : false, bad: 'Take the counters out of those frames first' }),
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
    extras(ctx) {
      const s = ctx.s;
      return `<div class="wy-seg" role="group" aria-label="Frame">` + [[1, 'Five frame', '5'], [0, 'Ten frame', '10']].map(([f, l, sh]) => `<button type="button" data-five="${f}" aria-pressed="${s.five === !!f}" title="${l}" aria-label="${l}"><span class="lg">${l}</span><span class="sh">${sh}</span></button>`).join('') + '</div>' +
        `<div class="wy-seg" role="group" aria-label="New counters are">` + [[1, '#e53935', 'Red'], [2, '#fdd835', 'Yellow']].map(([p, c, l]) => `<button type="button" data-paint="${p}" aria-pressed="${s.paint === p}" title="New counters are ${l.toLowerCase()}" aria-label="New counters are ${l.toLowerCase()}"><i class="wy-sh" style="--sw:${c};border-radius:50%"></i></button>`).join('') + '</div>' +
        `<span class="wy-set small">Frames <button type="button" data-f="fr" title="How many frames" aria-label="How many frames: ${s.nf}">${s.nf}</button></span>`;
    },
    headClick(ctx, b) {
      if (b.dataset.five != null) ctx.act(() => { if (ctx.s.five === !!+b.dataset.five) return false; def.shape(ctx.s, !!+b.dataset.five); });
      if (b.dataset.paint) { ctx.s.paint = +b.dataset.paint; ctx.draw(); }
    },
    summary: ctx => { const s = ctx.s; return { frames: s.nf, five: s.five, count: NC(s, 1), count2: NC(s, 2), total: N(s), boxes: s.f.join(''), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, G = geo(s), sel = new Set(ctx.sel && ctx.sel.ids || []), fsel = ctx.sel && ctx.sel.frame;
      let g = '';
      for (let fi = 0; fi < s.nf; fi++) {
        const [x, y] = G.F(fi);
        g += `<rect class="tf-frame${fsel === fi ? ' hi' : ''}" x="${x}" y="${y}" width="${G.fw}" height="${G.fh}" rx="6"/>`;
        const n = s.f.slice(fi * G.z, fi * G.z + G.z).filter(Boolean).length;
        g += `<g class="tf-fl" data-frame="${fi}"><rect x="${x}" y="${y + G.fh + 6}" width="${G.fw}" height="52" rx="12" class="fb-bar"/>` +
          `<text x="${x + G.fw / 2}" y="${y + G.fh + 33}" font-size="${Math.min(40, 28 * (ctx.z || 1))}" text-anchor="middle" dominant-baseline="middle" class="tf-lab">${s.nf > 1 ? 'Frame ' + (fi + 1) : s.five ? 'Five frame' : 'Ten frame'}${n === G.z ? ' · full' : ''}</text></g>`;
      }
      s.f.forEach((c, i) => {
        const [bx, by] = G.box(i);
        g += `<rect class="tf-box${ctx.sel && ctx.sel.box === i ? ' hi' : ''}" data-box="${i}" x="${bx}" y="${by}" width="${B}" height="${B}"/>`;
      });
      for (let fi = 0; fi < s.nf; fi++) { const [x, y] = G.F(fi); if (!s.five) g += `<line class="tf-mid" x1="${x}" x2="${x + G.fw}" y1="${y + B}" y2="${y + B}"/>`; g += `<rect x="${x}" y="${y}" width="${G.fw}" height="${G.fh}" rx="6" fill="none" class="tf-mid"/>`; }
      s.f.forEach((c, i) => {
        if (!c) return; const [bx, by] = G.box(i), cx = bx + B / 2, cy = by + B / 2, r = B * 0.36, cc = s.col[i];
        g += `<g class="tf-ctr${sel.has(i) ? ' sel' : ''}" data-ctr="${i}"><rect class="hit" x="${bx + 4}" y="${by + 4}" width="${B - 8}" height="${B - 8}" rx="12"/>` +
          `<circle cx="${cx}" cy="${cy}" r="${r}" class="tf-c${c}"${cc ? ` style="fill:${cc}"` : ''}/><ellipse class="tf-shine" cx="${cx - r * 0.32}" cy="${cy - r * 0.38}" rx="${r * 0.34}" ry="${r * 0.2}" transform="rotate(-30 ${cx - r * 0.32} ${cy - r * 0.38})"/></g>`;
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="${s.five ? 'Five' : 'Ten'} frame">${g}</svg>`;
      ctx.minFs = Math.min(40, 28 * (ctx.z || 1)); size(ctx, G.W, G.H);
      if (!v.head.innerHTML) v.head.innerHTML = `<div class="wy-colh w1-colh" style="left:0;width:100%"><button type="button" class="wy-step" data-d="-1" title="Take away 1 counter" aria-label="Take away 1 counter">${icon('minus')}</button>` +
        `<span>Counters</span><button type="button" class="wy-step" data-d="1" title="Add 1 counter" aria-label="Add 1 counter">${icon('plus')}</button></div>`;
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
    ctrActs(ctx, ref) {
      const s = ctx.s, i = ref.i; if (!s.f[i]) return null; ctx.sel = { ids: [i] };
      const other = s.f[i] === 1 ? 'yellow' : 'red';
      return { title: s.f[i] === 2 ? 'Yellow counter' : 'Red counter', acts: [
        { id: 'flip', ic: 'reset', label: `Flip to ${other}`, hint: 'Two colours show two numbers', pri: true, run: () => this.flip(ctx, [i]) },
        { id: 'col', ic: 'palette', label: 'Colour', hint: 'Pick any colour for this counter', colour: { get: () => s.col[i] || null, set: x => this.setCol(ctx, 'c' + i, x) } },
        { id: 'take', ic: 'minus', label: 'Take it away', hint: 'Or drag it out of the frame', close: true, run: () => this.take(ctx, [i]) }] };
    },
    frameActs(ctx, fi) {
      const s = ctx.s, z = per(s); if (fi >= s.nf) return null; ctx.sel = { frame: fi };
      const part = s.f.slice(fi * z, fi * z + z), n = part.filter(Boolean).length;
      return { title: s.nf > 1 ? 'Frame ' + (fi + 1) : s.five ? 'Five frame' : 'Ten frame', acts: [
        { id: 'fill', ic: 'fill', label: 'Fill it', hint: 'Or tap each empty box', pri: true, dis: n === z, why: 'This frame is full', run: () => { for (let j = fi * z; j < fi * z + z; j++) if (!s.f[j]) s.f[j] = s.paint; } },
        { id: 'empty', ic: 'trash', label: 'Empty it', hint: 'Takes every counter out of this frame', dis: !n, why: 'This frame is empty', run: () => { for (let j = fi * z; j < fi * z + z; j++) { s.f[j] = 0; delete s.col[j]; } } },
        { id: 'addf', ic: 'plus', label: 'Add a frame', hint: 'Or change Frames at the top', dis: s.nf >= 10, why: 'Up to 10 frames', run: () => this.frames(s, s.nf + 1) },
        { id: 'shape', ic: 'split', label: s.five ? 'Make it a ten frame' : 'Make it a five frame', hint: 'Or use the switch at the top', run: () => this.shape(s, !s.five) }] };
    },
    groupActs(ctx, ref) {
      const s = ctx.s; if (ref.gone) return null; ref.ids = ref.ids.filter(i => s.f[i]); if (!ref.ids.length) return null;
      ctx.sel = { ids: ref.ids }; const n = ref.ids.length;
      return { title: `${n} counter${n === 1 ? '' : 's'} circled`, acts: [
        { id: 'flip', ic: 'reset', label: 'Flip them', hint: 'Red ones turn yellow, yellow ones red', pri: true, run: () => this.flip(ctx, ref.ids) },
        { id: 'col', ic: 'palette', label: 'Colour them', hint: 'Show this group in one colour', colour: { get: () => s.col[ref.ids[0]] || null, set: x => { ref.ids.forEach(i => this.setCol(ctx, 'c' + i, x)); } } },
        { id: 'take', ic: 'minus', label: 'Take them away', hint: 'Takes away the circled counters', close: true, run: () => { this.take(ctx, ref.ids); ref.gone = true; } }] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const c = el.closest && el.closest('[data-ctr]'), b = el.closest && el.closest('[data-box]'), f = el.closest && el.closest('[data-frame]');
      if (c) { const ref = { i: +c.dataset.ctr }; ctx.sel = { ids: [ref.i] }; ctx.draw(); return ctx.bubble(at, () => this.ctrActs(ctx, ref)); }
      if (b) return ctx.act(() => this.add(ctx, +b.dataset.box));          // an empty box: a counter at once
      if (f) { const fi = +f.dataset.frame; ctx.sel = { frame: fi }; ctx.draw(); return ctx.bubble(at, () => this.frameActs(ctx, fi)); }
    },
    mount(ctx) {
      const { v } = ctx;
      v.head.addEventListener('click', e => { const b = e.target.closest('[data-d]'); if (b) ctx.act(() => +b.dataset.d > 0 ? this.add(ctx) : this.takeLast(ctx)); });
      W1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-ctr]'); return c ? { i: +c.dataset.ctr } : null; },
        lift: (ref, on) => { const el = v.box.querySelector(`[data-ctr="${ref.i}"]`); if (el) el.classList.toggle('sel', on); },
        over: (ref, p) => { const s = ctx.s, G = geo(s), j = boxAt(s, G, p[0], p[1]); v.box.querySelectorAll('.tf-box').forEach(r => r.classList.toggle('hi', +r.dataset.box === j && j !== ref.i));
          return j < 0 ? { text: 'Take it away' } : j === ref.i ? null : { text: s.f[j] ? 'Swap' : 'Move here', go: true }; },
        drop: (ref, p) => { const s = ctx.s, G = geo(s), j = boxAt(s, G, p[0], p[1]); if (j < 0) return ctx.act(() => this.take(ctx, [ref.i])); if (j === ref.i) return ctx.draw(); ctx.act(() => this.move(ctx, ref.i, j)); },
        ring: (ids, r, e) => { const ref = { ids }; ctx.sel = { ids }; ctx.draw(); ctx.bubble(pt(e), () => this.groupActs(ctx, ref)); },
        inside: r => { const s = ctx.s, G = geo(s), ids = []; s.f.forEach((c, i) => { if (!c) return; const [x, y] = G.box(i), inn = W1.inRect(r, x + B / 2, y + B / 2); const el = v.box.querySelector(`[data-ctr="${i}"]`); if (el) el.classList.toggle('sel', inn); if (inn) ids.push(i); }); return ids; },
        good: ids => ids.length > 0,
      });
    },
    boxC(ctx, i) { const G = geo(ctx.s), [x, y] = G.box(clamp(i, 0, ctx.s.f.length - 1)); return P2S(ctx, x + B / 2, y + B / 2); },
    help: [
      { demo: 'tap', say: 'Tap an empty box to put a counter in it.', show: ctx => ({ tap: true, pts: [def.boxC(ctx, Math.max(0, ctx.s.f.indexOf(0)))] }) },
      { demo: 'colour', say: 'Tap a counter to flip it red or yellow, or colour it.', show: ctx => ({ tap: true, pts: [def.boxC(ctx, Math.max(0, ctx.s.f.findIndex(Boolean)))] }) },
      { demo: 'circle', say: 'Draw a ring around some counters to flip or colour them all.', show: ctx => { const G = geo(ctx.s), [x, y] = G.F(0); return { pts: ellipse(ctx, x + G.fw * 0.3, y + G.fh / 2, G.fw * 0.34, G.fh * 0.56) }; } },
      { demo: 'drag', say: 'Drag a counter to another box. Drag it out to take it away.', show: ctx => { const i = Math.max(0, ctx.s.f.findIndex(Boolean)); return { pts: [def.boxC(ctx, i), def.boxC(ctx, i + 2), def.boxC(ctx, i + 4)] }; } },
      { demo: 'field', say: 'Tap a ? to see how many, and how many more make 10.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="m"]')] }) },
    ],
    tips: ['Ask "How many more to make 10?" before showing it; the empty boxes are the answer.',
      'Two colours show two numbers: 8 red + 7 yellow, then move yellow counters to fill the first frame (make 10).',
      'The frame label (under each frame) opens Fill it / Empty it / Add a frame / Five or ten frame.',
      'Keep "How many?" hidden and let students subitise the rows of 5 first.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s), [x, y] = G.box(Math.max(0, ctx.s.f.indexOf(0))); return R2S(ctx, x, y, B, B); }, say: 'Tap an empty box to put a counter in it.', side: 'right' },
      { at: ctx => { const G = geo(ctx.s), [x, y] = G.F(0); return R2S(ctx, x, y, G.fw, G.fh); }, say: 'Tap a counter to flip its colour or take it away.', side: 'below' },
      HELPBTN],
    geo, N, NC,
  };
  TK.define(def);
})();
