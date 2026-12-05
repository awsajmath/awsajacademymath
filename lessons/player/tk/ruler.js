/* Kit tool: ruler (Ruler). Key and set-up keys as before: { k: 'ruler', unit: 'in' | 'cm', length (the ruler: up to 12 in or
   30 cm), start, end (where the object starts and ends on the ruler), object ('pencil' | 'crayon' | 'ribbon' | 'stick'),
   mm: true (cm with mm marks), marks: 1 | 2 | 4 | 8 (inch marks) }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups, no keypad. Taps act at once: tap the ruler = put a pin on the
   nearest mark (it shows the number there); tap a pin = take it away; tap the object = line it up at 0. Drags stay: drag
   the ruler; drag the object; drag the white circle at the object's end (its length, snapped to the marks). The object's
   length (the answer, stacked fractions) is the "?" reading. Under the picture: Line up 0, Start at 2. Behind the gear:
   Unit (inches, cm), Ruler − / +, Marks, Length − / + (one mark at a time), Take the pins away. Show steps: where the
   object starts, where it ends, then its length. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { esc, clamp, num, int, NS, P2S, HELPBTN, elC, size, svgPt } = TK.util;
  const H = 340, RY = 200, OY = 92, OH = 72, RX0 = 60;
  const OBJC = { pencil: '#f5c518', crayon: '#3b7dd8', ribbon: '#e5484d', stick: '#b07a46' };
  function objSVG(k, x, y, w, h, c) {
    const tip = Math.min(40, w / 3);
    if (k === 'crayon') return `<path class="ru-o" d="M${x} ${y + h / 2} l${Math.min(26, w / 4)} ${-h * 0.35} h${w - Math.min(26, w / 4)} v${h * 0.7} h${-(w - Math.min(26, w / 4))} z" style="fill:${c}"/>`;
    if (k === 'ribbon') return `<rect class="ru-o" x="${x}" y="${y + h * 0.15}" width="${w}" height="${h * 0.7}" style="fill:${c}"/>`;
    if (k === 'stick') return `<rect class="ru-o" x="${x}" y="${y + h * 0.2}" width="${w}" height="${h * 0.6}" rx="${h * 0.3}" style="fill:${c}"/>`;
    return `<path class="ru-o" d="M${x} ${y + h / 2} l${tip} ${-h / 2} h${w - tip} v${h} h${-(w - tip)} z" style="fill:${c}"/><path class="ru-lead" d="M${x} ${y + h / 2} l${Math.min(14, w / 8)} ${-h * 0.17} v${h * 0.34} z"/>`;
  }
  const P = s => Math.min(s.cm ? 90 : 140, 880 / s.len);          // drawing units per cm / inch (the ruler fills the width)
  const WOf = s => RX0 + s.len * P(s) + 60;                          // the drawing is as wide as the ruler (no empty margin)
  const D = s => s.cm ? (s.mm ? 10 : 2) : s.sub;                      // marks per unit
  const val = (s, x) => (x - s.rx) / P(s);                            // a point on the ruler, in units
  const snapU = (s, v) => Math.round(v * D(s)) / D(s);
  const uWord = (s, v) => s.cm ? 'cm' : (Math.abs(v - 1) < 1e-9 ? 'inch' : 'inches');
  // a length written for the board and the steps: 4 1/2 (mixed, lowest terms)
  const ftx = (s, v) => { const { w, n, d } = W3.parts(v, D(s)); return n ? (w ? `${w} ${n}/${d}` : `${n}/${d}`) : String(w); };
  const MARKS_IN = [[1, 'Whole'], [2, 'Halves'], [4, 'Quarters'], [8, 'Eighths']];
  const def = {
    key: 'ruler', title: 'Ruler', icon: '📏', place: 'overlay', kit: 'Line', ctrlAt: 'under', headH: 0, winId: 'p-ruler',
    winW: (ctx, AW) => Math.min(AW * 0.62, 960),
    init(cfg) {
      const cm = /^c/i.test(cfg.unit || ''), len = clamp(int(cfg.length, cm ? 30 : 12), 2, cm ? 30 : 12);
      const s = { cm, len, mm: !!cfg.mm, sub: cm ? 2 : [1, 2, 4, 8].includes(int(cfg.marks, 4)) ? int(cfg.marks, 4) : 4, object: OBJC[cfg.object] ? cfg.object : 'pencil', pins: [] };
      const a = Number.isFinite(num(cfg.start)) ? num(cfg.start) : 0, z = Number.isFinite(num(cfg.end)) ? num(cfg.end) : Math.min(len - 1, cm ? 9 : 5);
      s.rx = RX0; s.ox = s.rx + clamp(a, 0, len) * P(s); s.olen = clamp(z - a, 1 / D(s), len);
      return s;
    },
    // the numbers on the ruler are on the picture: only the length is a reading (a "?" until tapped)
    read(ctx) { const s = ctx.s; return [{ k: 'l', label: 'Length', val: W3.fracT(s.olen, D(s), uWord(s, s.olen)), html: W3.fracH(s.olen, D(s), uWord(s, s.olen)), big: true }]; },
    // what the model shows (tools_touch_test): the ruler's numbers, the pins' numbers, the length once shown
    shows(ctx) {
      const s = ctx.s, out = [];
      for (let k = 0; k <= s.len; k++) out.push(String(k));
      s.pins.forEach(u => out.push(ftx(s, u)));
      if (ctx.shown('l')) out.push(ftx(s, s.olen));
      return out;
    },
    reset(s, o) { Object.assign(s, o); s.len = clamp(s.len, 2, s.cm ? 30 : 12); s.rx = RX0; s.ox = RX0; s.olen = Math.min(s.olen, s.len); s.pins = []; s.rev = {}; s.all = false; },
    start: s => snapU(s, val(s, s.ox)),
    controls(ctx) {
      const s = ctx.s, a = val(s, s.ox), lined = Math.abs(a) < 1e-6, two = Math.min(2, s.len - s.olen), at2 = Math.abs(a - two) < 1e-6;
      return [
        { t: 'btn', k: 'zero', label: 'Line up 0 with the ' + s.object, html: 'Line up 0', ic: 'tap', pri: !lined, dis: lined, why: 'It starts at 0 already', run: () => { s.rx = s.ox; } },
        { t: 'btn', k: 'two', label: 'Start it at ' + ftx(s, two), html: 'Start at ' + ftx(s, two), ic: 'next', dis: at2 || two <= 0, why: two <= 0 ? 'It is as long as the ruler' : 'It starts there already', run: () => { s.ox = s.rx + two * P(s); } },
        { t: 'seg', k: 'unit', label: 'Unit', val: s.cm ? 'cm' : 'in', opt: true, opts: [['in', 'inches'], ['cm', 'cm']], pick: v => { const cm = v === 'cm'; this.reset(s, { cm, len: cm ? 15 : 12, sub: cm ? 2 : 4, olen: cm ? 8 : 5 }); } },
        { t: 'step', k: 'len', label: 'Ruler', val: s.len, min: 2, max: s.cm ? 30 : 12, opt: true, inc: () => this.reset(s, { len: s.len + 1 }), dec: () => this.reset(s, { len: s.len - 1 }) },
        s.cm ? { t: 'seg', k: 'sub', label: 'Marks', val: s.mm ? 'mm' : 'half', opt: true, opts: [['half', 'Half cm'], ['mm', 'mm']], pick: v => { s.mm = v === 'mm'; } }
          : { t: 'seg', k: 'sub', label: 'Marks', val: s.sub, opt: true, opts: MARKS_IN, pick: v => { s.sub = +v; s.olen = Math.max(1 / s.sub, snapU(s, s.olen)); s.pins = s.pins.map(u => snapU(s, u)); } },
        { t: 'step', k: 'olen', label: 'Length', val: s.olen, html: ctx.shown('l') ? W3.fracH(s.olen, D(s)) : '?', min: 1 / D(s), max: s.len, opt: true,
          inc: () => { s.olen = Math.min(s.len, snapU(s, s.olen + 1 / D(s))); }, dec: () => { s.olen = Math.max(1 / D(s), snapU(s, s.olen - 1 / D(s))); } },
        { t: 'btn', k: 'pins', label: 'Take the pins away', ic: 'trash', opt: true, dis: !s.pins.length, why: 'There are no pins', run: () => { s.pins = []; } },
      ];
    },
    // the object's length in units along the ruler, from where it starts: [from, to] (the last one may be part of a unit)
    pieces(s) { const a = this.start(s), b = snapU(s, a + s.olen), out = []; for (let u = a; u < b - 1e-9 && out.length < 40;) { const z = Math.min(b, snapU(s, u + 1)); out.push([u, z]); u = z; } return out; },
    // Show steps (Tim, 4 Dec): where it starts (lit), then one unit a step (a few a step on a long one), lit on the ruler,
    // with the length so far; the last step: where it ends and its length
    steps(ctx) {
      const s = ctx.s, a = this.start(s), b = snapU(s, a + s.olen), u = s.cm ? 'cm' : 'inches', o = s.object, PC = this.pieces(s), out = [];
      const pin = (S, v) => { if (!S.pins.some(x => Math.abs(x - v) < 1e-9) && S.pins.length < 6) S.pins.push(v); };
      const uw = v => s.cm ? 'cm' : Math.abs(v - 1) < 1e-9 ? 'inch' : 'inches';
      out.push({ say: Math.abs(a) < 1e-9 ? `The ${o} starts at 0.` : `The ${o} starts at ${ftx(s, a)}, not 0.`, hi: '[data-guide="a"]', run: S => pin(S, a) });
      const per = Math.max(1, Math.ceil(PC.length / 7));
      let so = 0;
      for (let j = 0; j < PC.length; j += per) {
        const grp = PC.slice(j, j + per), add = snapU(s, grp.reduce((t, q) => t + q[1] - q[0], 0)), was = so; so = snapU(s, so + add);
        out.push({ say: j ? `${ftx(s, add)} more. ${ftx(s, was)} + ${ftx(s, add)} = ${ftx(s, so)} ${uw(so)}.` : `${ftx(s, add)} ${uw(add)}.`, hi: grp.map((q, k) => `[data-unit="${j + k}"]`), run: null });
      }
      out.push({ say: `It ends at ${ftx(s, b)}. The ${o} is ${ftx(s, s.olen)} ${u} long.`, hi: '[data-guide="b"]', run: S => { pin(S, b); S.rev.l = true; } });
      return out;
    },
    summary: ctx => { const s = ctx.s, a = val(s, s.ox); return { unit: s.cm ? 'cm' : 'in', len: s.len, marks: D(s), length: Math.round(s.olen * 1000) / 1000, start: Math.round(a * 1000) / 1000, end: Math.round((a + s.olen) * 1000) / 1000, pins: s.pins.slice(), object: s.object, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {}, W = WOf(s), p = P(s), n = s.len * D(s), RW = s.len * p + 40, ex = s.ox + s.olen * p;
      let g = `<g data-obj="1"${sel.obj ? ' class="sel"' : ''}><rect class="w3-hit" x="${s.ox - 8}" y="${OY - 10}" width="${s.olen * p + 16}" height="${OH + 20}" rx="10"/>${objSVG(s.object, s.ox, OY, s.olen * p, OH, s.col.obj || OBJC[s.object])}</g>`;
      g += `<line class="ru-guide" data-guide="a" x1="${s.ox}" y1="${OY - 14}" x2="${s.ox}" y2="${RY + 54}"/><line class="ru-guide" data-guide="b" x1="${ex}" y1="${OY - 14}" x2="${ex}" y2="${RY + 54}"/>`;
      g += `<g data-end="1"><rect class="w3-hit" x="${ex - 26}" y="${OY - 26}" width="52" height="${OH + 52}" rx="12"/><circle class="w3-grip${sel.end ? ' hi' : ''}" cx="${ex}" cy="${OY - 30}" r="18"/></g>`;
      g += `<g data-ruler="1"><rect class="ru-body${sel.ruler != null ? ' hi' : ''}" x="${s.rx - 20}" y="${RY}" width="${RW}" height="120" rx="8"${s.col.ruler ? ` style="fill:${s.col.ruler}"` : ''}/>`;
      for (let k = 0; k <= n; k++) {
        const x = s.rx + k * p / D(s), d = D(s), whole = k % d === 0, half = !whole && (2 * k) % d === 0, q = !whole && !half && (4 * k) % d === 0;
        const h = whole ? 44 : half ? (s.cm && s.mm ? 30 : 32) : q ? 24 : 15;
        g += `<line class="ru-tick" x1="${x}" y1="${RY}" x2="${x}" y2="${RY + h}" stroke-width="${whole ? 3.2 : 2}"/>`;
        if (whole) g += `<text class="ru-num" x="${x}" y="${RY + 70}" font-size="${p < 34 ? 22 : p < 60 ? 28 : 34}" text-anchor="middle" dominant-baseline="middle">${k / d}</text>`;
      }
      g += `<text class="ru-unit" x="${s.rx + s.len * p / 2}" y="${RY + 102}" font-size="22" text-anchor="middle" dominant-baseline="middle">${s.cm ? 'centimeters' : 'inches'}</text></g>`;
      // each unit of the object's length on the ruler, unseen until Show steps lights it (data-unit)
      this.pieces(s).forEach((q, j) => { g += `<rect data-unit="${j}" x="${s.rx + q[0] * p}" y="${RY + 2}" width="${(q[1] - q[0]) * p}" height="46" rx="4" fill="none" stroke="none" pointer-events="none"/>`; });
      s.pins.forEach((u, i) => {
        const x = s.rx + u * p, c = s.col['p' + i];
        g += `<g data-pin="${i}"><path class="ru-pin" d="M${x} ${RY - 4} l-12 -22 h24 z"${c ? ` style="fill:${c}"` : ''}/>` + this.lab(s, x, RY - 52, u, 'ru-pinlab') + '</g>';
      });
      if (sel.ruler != null) g += `<line class="ru-read" x1="${s.rx + sel.ruler * p}" y1="${RY - 6}" x2="${s.rx + sel.ruler * p}" y2="${RY + 50}"/>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Ruler">${g}</svg>`;
      size(ctx, W, H);
    },
    lab(s, x, y, u, cls) { const pr = W3.parts(u, D(s)); return `<rect class="ru-lb" x="${x - 34}" y="${y - 30}" width="68" height="60" rx="10"/>` + W3.mixed(x, y, pr.w, pr.n, pr.d, 18, cls); },
    near(ctx, at) { const s = ctx.s, svg = ctx.svg(); if (!svg) return 0; const p = svgPt(svg, { clientX: at.left + at.width / 2, clientY: at.top + at.height / 2 }); return clamp(snapU(s, val(s, p[0])), 0, s.len); },
    parts: '[data-ruler], [data-obj], [data-end], [data-pin]',
    partLabel: (ctx, el) => el.dataset.ruler ? 'The ruler' : el.dataset.obj ? 'The ' + ctx.s.object : el.dataset.end ? 'The end of the ' + ctx.s.object : 'A pin',
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-ruler], .wyt [data-obj], .wyt [data-pin]'); return !g ? null : g.dataset.ruler ? 'ruler' : g.dataset.obj ? 'obj' : 'p' + g.dataset.pin; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^(ruler|obj|p\d+)$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): the ruler gets a pin on the nearest mark, a pin goes, the object lines up at 0
    tap(ctx, el, at) {
      TK.closePops();
      const s = ctx.s, r = el.closest && el.closest('[data-ruler]'), o = el.closest && el.closest('[data-obj], [data-end]'), pn = el.closest && el.closest('[data-pin]');
      ctx.sel = null;
      if (pn) { const i = +pn.dataset.pin; return ctx.act(() => { s.pins.splice(i, 1); }); }
      if (r) {
        const u = this.near(ctx, at), has = s.pins.findIndex(x => Math.abs(x - u) < 1e-9);
        if (has >= 0) return ctx.act(() => { s.pins.splice(has, 1); });
        if (s.pins.length >= 6) return ctx.toast('Up to 6 pins: tap a pin to take it away');
        ctx.act(() => { s.pins.push(u); }); return ctx.toast(`At ${ftx(s, u)} ${uWord(s, u)}`);
      }
      if (o) { if (Math.abs(val(s, s.ox)) < 1e-6) return ctx.toast('It starts at 0 already'); return ctx.act(() => { s.rx = s.ox; }); }
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: (el, p) => { const s = ctx.s; const e = el.closest && el.closest('[data-end]'); if (e) return { k: 'end' }; const o = el.closest && el.closest('[data-obj]'); if (o) return { k: 'obj', dx: p[0] - s.ox }; const r = el.closest && el.closest('[data-ruler]'); return r ? { k: 'rul', dx: p[0] - s.rx } : null; },
        move: (ref, p) => { const s = ctx.s, W = WOf(s); if (ref.k === 'end') { s.olen = clamp(snapU(s, (p[0] - s.ox) / P(s)), 1 / D(s), s.len); ctx.sel = { end: true }; } else if (ref.k === 'obj') s.ox = clamp(p[0] - ref.dx, 0, W - 20 - s.olen * P(s)); else s.rx = clamp(p[0] - ref.dx, 40 - s.len * P(s), W - 60); },
        end: ref => { const s = ctx.s; if (ref.k === 'obj') s.ox = s.rx + snapU(s, val(s, s.ox)) * P(s); if (ref.k === 'rul') s.rx = s.ox - snapU(s, val(s, s.ox)) * P(s); ctx.sel = null; },
      });
    },
    endC(ctx) { const s = ctx.s; return P2S(ctx, s.ox + s.olen * P(s), OY - 30); },
    rulerC(ctx, u) { const s = ctx.s; return P2S(ctx, s.rx + u * P(s), RY + 30); },
    help: [
      { demo: 'drag', say: 'Drag the ruler so 0 lines up with the end of the object.', show: ctx => ({ pts: [def.rulerC(ctx, 3), def.rulerC(ctx, 4)] }) },
      { demo: 'drag', say: 'Drag the white circle to make the object longer or shorter.', show: ctx => { const a = def.endC(ctx); return { pts: [a, [a[0] + 60, a[1]], [a[0] - 30, a[1]]] }; } },
      { demo: 'tap', say: 'Tap the ruler to put a pin on a mark and read it. Tap a pin to take it away.', show: ctx => ({ tap: true, pts: [def.rulerC(ctx, 2)] }) },
      { demo: 'tap', say: 'Line up 0 and Start at 2 are under the picture.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="zero"]') || def.rulerC(ctx, 0)] }) },
      { demo: 'tap', say: 'The gear has inches or cm, the ruler, the marks and the length.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Ask "Where does it start? Where does it end?" Line up 0 first; then try Start at 2 and count on.',
      'Inches: pick halves or quarters (behind the gear) to match the lesson; the length reads as a stacked fraction.',
      'Put pins on the two ends (tap the ruler) to show the start and the end numbers.'],
    coach: [{ at: ctx => { const p = def.endC(ctx); return p && { left: p[0] - 28, top: p[1] - 28, right: p[0] + 28, bottom: p[1] + 28, width: 56, height: 56 }; }, say: 'Drag the white circle to change the length.', side: 'right' },
      { at: ctx => { const p = def.rulerC(ctx, 1); return p && { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Drag the ruler, or tap it to put a pin.', side: 'below' }, HELPBTN],
  };
  TK.define(def);
})();
