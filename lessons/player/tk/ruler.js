/* Kit tool: ruler (Ruler). Key and set-up keys as before: { k: 'ruler', unit: 'in' | 'cm', length (the ruler: up to 12 in or
   30 cm), start, end (where the object starts and ends on the ruler), object ('pencil' | 'crayon' | 'ribbon' | 'stick'),
   mm: true (cm with mm marks), marks: 1 | 2 | 4 | 8 (inch marks) }.
   Gestures: drag the ruler; drag the object; drag the dashed end of the object (its length, snapped to the marks);
   tap the ruler -> bubble at the nearest mark (read here, put a pin, line up 0 with the object); tap the object -> bubble
   (line up at 0, move the ruler away, colour). Header: the object's length (the answer, stacked fractions), the unit, the marks. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { esc, clamp, num, int, NS, P2S, HELPBTN, elC, size, svgPt } = TK.util;
  const W = 1000, H = 360, RY = 200, OY = 92, OH = 72;
  const OBJC = { pencil: '#f5c518', crayon: '#3b7dd8', ribbon: '#e5484d', stick: '#b07a46' };
  function objSVG(k, x, y, w, h, c) {
    const tip = Math.min(40, w / 3);
    if (k === 'crayon') return `<path class="ru-o" d="M${x} ${y + h / 2} l${Math.min(26, w / 4)} ${-h * 0.35} h${w - Math.min(26, w / 4)} v${h * 0.7} h${-(w - Math.min(26, w / 4))} z" style="fill:${c}"/>`;
    if (k === 'ribbon') return `<rect class="ru-o" x="${x}" y="${y + h * 0.15}" width="${w}" height="${h * 0.7}" style="fill:${c}"/>`;
    if (k === 'stick') return `<rect class="ru-o" x="${x}" y="${y + h * 0.2}" width="${w}" height="${h * 0.6}" rx="${h * 0.3}" style="fill:${c}"/>`;
    return `<path class="ru-o" d="M${x} ${y + h / 2} l${tip} ${-h / 2} h${w - tip} v${h} h${-(w - tip)} z" style="fill:${c}"/><path class="ru-lead" d="M${x} ${y + h / 2} l${Math.min(14, w / 8)} ${-h * 0.17} v${h * 0.34} z"/>`;
  }
  const P = s => Math.min(s.cm ? 60 : 110, 860 / s.len);           // drawing units per cm / inch
  const D = s => s.cm ? (s.mm ? 10 : 2) : s.sub;                      // marks per unit
  const val = (s, x) => (x - s.rx) / P(s);                            // a point on the ruler, in units
  const snapU = (s, v) => Math.round(v * D(s)) / D(s);
  const uWord = (s, v) => s.cm ? 'cm' : (Math.abs(v - 1) < 1e-9 ? 'inch' : 'inches');
  const def = {
    key: 'ruler', title: 'Ruler', icon: '📏', place: 'overlay', kit: 'Line', headH: 0, winId: 'p-ruler',
    winW: (ctx, AW) => Math.min(AW * 0.62, 960),
    init(cfg) {
      const cm = /^c/i.test(cfg.unit || ''), len = clamp(int(cfg.length, cm ? 30 : 12), 2, cm ? 30 : 12);
      const s = { cm, len, mm: !!cfg.mm, sub: cm ? 2 : [1, 2, 4, 8].includes(int(cfg.marks, 4)) ? int(cfg.marks, 4) : 4, object: OBJC[cfg.object] ? cfg.object : 'pencil', pins: [] };
      const a = Number.isFinite(num(cfg.start)) ? num(cfg.start) : 0, z = Number.isFinite(num(cfg.end)) ? num(cfg.end) : Math.min(len - 1, cm ? 9 : 5);
      s.rx = 60; s.ox = s.rx + clamp(a, 0, len) * P(s); s.olen = clamp(z - a, 1 / D(s), len);
      return s;
    },
    read(ctx) { const s = ctx.s; return [{ k: 'l', label: 'Length', val: W3.fracT(s.olen, D(s), uWord(s, s.olen)), html: W3.fracH(s.olen, D(s), uWord(s, s.olen)), big: true }]; },
    edit: { l: ctx => ({ title: `How long? (up to ${ctx.s.len} ${ctx.s.cm ? 'cm' : 'inches'}; 2.5 is 2 and a half)`, value: '', dot: true, ok: v => v > 0 && v <= ctx.s.len ? void (ctx.s.olen = snapU(ctx.s, v) || 1 / D(ctx.s)) : false }) },
    settings: {
      len: ctx => ({ title: `Ruler length (2 to ${ctx.s.cm ? 30 : 12})`, value: '', ok: v => v >= 2 && v <= (ctx.s.cm ? 30 : 12) ? void def.reset(ctx.s, { len: Math.round(v) }) : false }),
      sub: ctx => ctx.s.cm ? { title: 'Marks', value: ctx.s.mm ? 'mm' : 'half', choice: [['half', 'half centimeters'], ['mm', 'millimeters']], ok: v => { ctx.s.mm = v === 'mm'; } }
        : { title: 'Inch marks', value: ctx.s.sub, choice: [[1, 'whole inches'], [2, 'halves'], [4, 'quarters'], [8, 'eighths']], ok: v => { ctx.s.sub = +v; ctx.s.olen = Math.max(1 / ctx.s.sub, snapU(ctx.s, ctx.s.olen)); } },
    },
    reset(s, o) { Object.assign(s, o); s.len = clamp(s.len, 2, s.cm ? 30 : 12); s.rx = 60; s.ox = 60; s.olen = Math.min(s.olen, s.len); s.pins = []; },
    extras(ctx) {
      const s = ctx.s;
      return W3.seg('Unit', [['in', 'inches'], ['cm', 'cm']], s.cm ? 'cm' : 'in', 'data-u') +
        `<span class="wy-set small">Ruler <button type="button" data-f="len" aria-label="Ruler length">${s.len}</button> marks <button type="button" data-f="sub" aria-label="Marks">${s.cm ? (s.mm ? 'mm' : 'half cm') : ({ 1: 'whole', 2: 'halves', 4: 'quarters', 8: 'eighths' })[s.sub]}</button></span>`;
    },
    headClick(ctx, b) { const u = b.dataset.u; if (u && (u === 'cm') !== ctx.s.cm) ctx.act(() => { const s = ctx.s; s.cm = u === 'cm'; this.reset(s, { len: s.cm ? 15 : 12, sub: s.cm ? 2 : 4, olen: s.cm ? 8 : 5 }); }); },
    summary: ctx => { const s = ctx.s, a = val(s, s.ox); return { unit: s.cm ? 'cm' : 'in', len: s.len, marks: D(s), length: Math.round(s.olen * 1000) / 1000, start: Math.round(a * 1000) / 1000, end: Math.round((a + s.olen) * 1000) / 1000, pins: s.pins.slice(), object: s.object, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {}, p = P(s), n = s.len * D(s), RW = s.len * p + 40, ex = s.ox + s.olen * p;
      let g = `<g data-obj="1"${sel.obj ? ' class="sel"' : ''}><rect class="w3-hit" x="${s.ox - 8}" y="${OY - 10}" width="${s.olen * p + 16}" height="${OH + 20}" rx="10"/>${objSVG(s.object, s.ox, OY, s.olen * p, OH, s.col.obj || OBJC[s.object])}</g>`;
      g += `<line class="ru-guide" x1="${s.ox}" y1="${OY - 14}" x2="${s.ox}" y2="${RY + 54}"/><line class="ru-guide" x1="${ex}" y1="${OY - 14}" x2="${ex}" y2="${RY + 54}"/>`;
      g += `<g data-end="1"><rect class="w3-hit" x="${ex - 26}" y="${OY - 26}" width="52" height="${OH + 52}" rx="12"/><circle class="w3-grip${sel.end ? ' hi' : ''}" cx="${ex}" cy="${OY - 30}" r="18"/></g>`;
      g += `<g data-ruler="1"><rect class="ru-body${sel.ruler != null ? ' hi' : ''}" x="${s.rx - 20}" y="${RY}" width="${RW}" height="120" rx="8"${s.col.ruler ? ` style="fill:${s.col.ruler}"` : ''}/>`;
      for (let k = 0; k <= n; k++) {
        const x = s.rx + k * p / D(s), d = D(s), whole = k % d === 0, half = !whole && (2 * k) % d === 0, q = !whole && !half && (4 * k) % d === 0;
        const h = whole ? 44 : half ? (s.cm && s.mm ? 30 : 32) : q ? 24 : 15;
        g += `<line class="ru-tick" x1="${x}" y1="${RY}" x2="${x}" y2="${RY + h}" stroke-width="${whole ? 3.2 : 2}"/>`;
        if (whole) g += `<text class="ru-num" x="${x}" y="${RY + 70}" font-size="${p < 34 ? 19 : 26}" text-anchor="middle" dominant-baseline="middle">${k / d}</text>`;
      }
      g += `<text class="ru-unit" x="${s.rx + s.len * p / 2}" y="${RY + 102}" font-size="18" text-anchor="middle" dominant-baseline="middle">${s.cm ? 'centimeters' : 'inches'}</text></g>`;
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
    rulerActs(ctx, u) {
      const s = ctx.s, has = s.pins.findIndex(x => Math.abs(x - u) < 1e-9); ctx.sel = { ruler: u };
      return { title: `At ${W3.fracT(u, D(s))} ${uWord(s, u)}`, acts: [
        has < 0 ? { id: 'pin', ic: 'plus', label: 'Put a pin here', hint: 'It shows the number on this mark', pri: true, dis: s.pins.length >= 6, why: 'Up to 6 pins', run: () => { s.pins.push(u); } }
          : { id: 'pin', ic: 'minus', label: 'Take the pin away', hint: 'The pin on this mark goes', run: () => { s.pins.splice(has, 1); } },
        { id: 'zero', ic: 'tap', label: 'Line up 0 with the ' + s.object, hint: 'Or drag the ruler', run: () => { s.rx = s.ox; } },
        W3.colAct(() => s.col.ruler || null, c => this.setCol(ctx, 'ruler', c), 'Colour the ruler')] };
    },
    objActs(ctx) {
      const s = ctx.s, a = val(s, s.ox), lined = Math.abs(a) < 1e-6; ctx.sel = { obj: true };
      return { title: 'The ' + s.object, acts: [
        { id: 'zero', ic: 'tap', label: 'Line up at 0', hint: 'Or drag the ' + s.object + ' to 0', pri: !lined, dis: lined, why: 'It starts at 0 already', run: () => { s.ox = s.rx; } },
        { id: 'away', ic: 'next', label: 'Start it at 2', hint: 'Count on from 2 to find the length', run: () => { s.ox = s.rx + Math.min(2, s.len - s.olen) * P(s); } },
        W3.colAct(() => s.col.obj || null, c => this.setCol(ctx, 'obj', c), 'Colour the ' + s.object)] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const r = el.closest && el.closest('[data-ruler]'), o = el.closest && el.closest('[data-obj], [data-end]'), pn = el.closest && el.closest('[data-pin]');
      if (pn) { const u = ctx.s.pins[+pn.dataset.pin]; ctx.sel = { ruler: u }; ctx.draw(); return ctx.bubble(at, () => this.rulerActs(ctx, u)); }
      if (r) { const u = this.near(ctx, at); ctx.sel = { ruler: u }; ctx.draw(); return ctx.bubble(at, () => this.rulerActs(ctx, u)); }
      if (o) { ctx.sel = { obj: true }; ctx.draw(); return ctx.bubble(at, () => this.objActs(ctx)); }
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: (el, p) => { const s = ctx.s; const e = el.closest && el.closest('[data-end]'); if (e) return { k: 'end' }; const o = el.closest && el.closest('[data-obj]'); if (o) return { k: 'obj', dx: p[0] - s.ox }; const r = el.closest && el.closest('[data-ruler]'); return r ? { k: 'rul', dx: p[0] - s.rx } : null; },
        move: (ref, p) => { const s = ctx.s; if (ref.k === 'end') { s.olen = clamp(snapU(s, (p[0] - s.ox) / P(s)), 1 / D(s), s.len); ctx.sel = { end: true }; } else if (ref.k === 'obj') s.ox = clamp(p[0] - ref.dx, 0, W - 20 - s.olen * P(s)); else s.rx = clamp(p[0] - ref.dx, 40 - s.len * P(s), W - 60); },
        end: ref => { const s = ctx.s; if (ref.k === 'obj') s.ox = s.rx + snapU(s, val(s, s.ox)) * P(s); if (ref.k === 'rul') s.rx = s.ox - snapU(s, val(s, s.ox)) * P(s); ctx.sel = null; },
      });
    },
    endC(ctx) { const s = ctx.s; return P2S(ctx, s.ox + s.olen * P(s), OY - 30); },
    rulerC(ctx, u) { const s = ctx.s; return P2S(ctx, s.rx + u * P(s), RY + 30); },
    help: [
      { demo: 'drag', say: 'Drag the ruler so 0 lines up with the end of the object.', show: ctx => ({ pts: [def.rulerC(ctx, 3), def.rulerC(ctx, 4)] }) },
      { demo: 'drag', say: 'Drag the white circle to make the object longer or shorter.', show: ctx => { const a = def.endC(ctx); return { pts: [a, [a[0] + 60, a[1]], [a[0] - 30, a[1]]] }; } },
      { demo: 'tap', say: 'Tap the ruler to put a pin on a mark and read it.', show: ctx => ({ tap: true, pts: [def.rulerC(ctx, 2)] }) },
      { demo: 'field', say: 'Tap the ? at the top to see the length.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="l"]')] }) },
    ],
    tips: ['Ask "Where does it start? Where does it end?" Line up 0 first; then try a start that is not 0 and count on.',
      'Inches: pick halves or quarters (at the top) to match the lesson; the length reads as a stacked fraction.',
      'Put pins on the two ends (tap the ruler) to show the start and the end numbers.'],
    coach: [{ at: ctx => { const p = def.endC(ctx); return p && { left: p[0] - 28, top: p[1] - 28, right: p[0] + 28, bottom: p[1] + 28, width: 56, height: 56 }; }, say: 'Drag the white circle to change the length.', side: 'right' },
      { at: ctx => { const p = def.rulerC(ctx, 1); return p && { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Drag the ruler, or tap it to read a mark.', side: 'below' }, HELPBTN],
  };
  TK.define(def);
})();
