/* Kit tool: jug (Measuring jug). Key and set-up keys as before: { k: 'jug', value, max, step, minor (marks between numbers),
   unit } (a jug with a scale), or { k: 'jug', scale: false, jugs: [0.9, 0.2] } (2 or 3 containers to compare, how full each is),
   label. PK-K with no set-up: 2 containers; a lesson about cups: a cups jug (as before).
   Gestures: drag the water up or down (it snaps to the marks); tap a numbered mark -> bubble (fill to here, show the amount);
   tap a container -> bubble (fill, half, empty, colour). The numbers sit outside the jug so the water never covers them.
   Header: the amount (the answer, ? until shown) and the scale (up to, numbers every, unit); Compare: how full each one is. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { esc, clamp, num, int, NS, P2S, HELPBTN, elC, size } = TK.util;
  const W = 820, H = 540;
  const geo = (s, i) => {
    if (!s.plain) return { x: 330, y: 40, w: 300, h: 430 };
    const n = s.lv.length, sz = [[220, 380], [150, 250], [110, 170]][i] || [110, 170], cx = W / n * (i + 0.5);
    return { x: cx - sz[0] / 2, y: 470 - sz[1], w: sz[0], h: sz[1] };
  };
  const sub = s => s.step / s.minor;                    // the smallest mark
  const snapV = (s, v) => clamp(Math.round(v / sub(s)) * sub(s), 0, s.max);
  const word = v => v >= 0.97 ? 'full' : v <= 0.03 ? 'empty' : Math.abs(v - 0.5) < 0.08 ? 'half full' : v > 0.75 ? 'nearly full' : v < 0.25 ? 'nearly empty' : v > 0.5 ? 'more than half full' : 'less than half full';
  const NAMES = n => n === 2 ? ['big', 'small'] : ['big', 'middle', 'small'];
  const amt = s => W3.nice(Math.round(s.lv[0] * 1000) / 1000) + (s.unit ? ' ' + s.unit : '');
  const def = {
    key: 'jug', title: 'Measuring jug', icon: '🫗', place: 'tab', kit: 'Dial', headH: 0, winId: 'p-jug',
    winW: (ctx, AW) => Math.min(AW * 0.5, 680),
    init(cfg, ctx) {
      const early = /^(PK|K)/.test(String(ctx.grade || '')), cups = /cup|pint|quart|gallon/i.test(String((window.LESSON || {}).title || ''));
      const plain = cfg.scale === false || (early && cfg.value == null && cfg.max == null && cfg.scale !== true);
      const d = cups ? { max: 8, step: 1, minor: 2, unit: 'cups', value: 3 } : { max: 1000, step: 100, minor: 2, unit: 'ml', value: 600 };
      const max = num(cfg.max) > 0 ? num(cfg.max) : d.max, step = num(cfg.step) > 0 ? num(cfg.step) : (cfg.max != null ? max / 10 : d.step);
      const minor = clamp(int(cfg.minor, cfg.step != null || cfg.max != null ? 2 : d.minor), 1, 10), unit = cfg.unit != null ? String(cfg.unit) : d.unit;
      const s = { plain, max, step, minor, unit, lv: [] };
      s.lv = plain ? (Array.isArray(cfg.jugs) ? cfg.jugs : [0.9, 0.4]).slice(0, 3).map(v => clamp(num(v) || 0, 0, 1)) : [clamp(num(cfg.value != null ? cfg.value : d.value) || 0, 0, max)];
      if (!s.lv.length) s.lv = [0.9, 0.4];
      return s;
    },
    read(ctx) {
      const s = ctx.s;
      if (s.plain) return s.lv.map((v, i) => ({ k: 'w' + i, label: `The ${NAMES(s.lv.length)[i]} one is`, val: word(v) }));
      return [{ k: 'v', label: 'The jug holds', val: amt(s), big: true }];
    },
    edit: { v: ctx => ({ title: `How much water? (0 to ${W3.nice(ctx.s.max)})`, value: '', dot: true, ok: v => v >= 0 && v <= ctx.s.max ? void (ctx.s.lv[0] = v) : false }) },
    settings: {
      max: ctx => ({ title: 'The jug goes up to (1 to 10000)', value: '', ok: v => v > 0 && v <= 10000 ? void Object.assign(ctx.s, { max: v, step: v / ctx.s.step > 20 ? v / 10 : ctx.s.step, lv: [Math.min(ctx.s.lv[0], v)] }) : false }),
      step: ctx => ({ title: `A number every (up to ${W3.nice(ctx.s.max)})`, value: '', dot: true, ok: v => v > 0 && ctx.s.max / v <= 20 && ctx.s.max / v >= 1 ? void (ctx.s.step = v) : false, bad: 'Pick a step that gives 1 to 20 numbers' }),
      unit: ctx => ({ title: 'The unit', value: ctx.s.unit, choice: [['ml', 'ml'], ['L', 'L'], ['cups', 'cups'], ['fl oz', 'fl oz'], ['', 'none']], ok: v => { ctx.s.unit = v; } }),
    },
    extras(ctx) {
      const s = ctx.s;
      return W3.seg('Jug or containers', [['m', 'Measure'], ['c', 'Compare']], s.plain ? 'c' : 'm') +
        (s.plain ? '' : `<span class="wy-set small">Up to <button type="button" data-f="max" aria-label="Up to">${esc(W3.nice(s.max))}</button> every <button type="button" data-f="step" aria-label="Numbers every">${esc(W3.nice(s.step))}</button> <button type="button" data-f="unit" aria-label="Unit">${esc(s.unit || 'unit')}</button></span>`);
    },
    headClick(ctx, b) {
      const m = b.dataset.m; if (!m || (m === 'c') === ctx.s.plain) return;
      ctx.act(() => { const s = ctx.s; s.plain = m === 'c'; s.lv = s.plain ? [0.9, 0.4] : [snapV(s, s.max * 0.6)]; s.rev = {}; s.col = {}; });
    },
    summary: ctx => { const s = ctx.s; return { plain: s.plain, levels: s.lv.slice(), max: s.max, step: s.step, minor: s.minor, unit: s.unit, words: s.plain ? s.lv.map(word) : null, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {};
      let g = '';
      s.lv.forEach((lv, i) => {
        const { x, y, w, h } = geo(s, i), fr = s.plain ? lv : lv / s.max, wy = y + h - fr * h, c = s.col['w' + i];
        g += `<g data-jug="${i}"><rect class="jg-glass${sel.jug === i ? ' hi' : ''}" x="${x}" y="${y}" width="${w}" height="${h}"/>` +
          `<rect class="jg-water" x="${x}" y="${wy}" width="${w}" height="${y + h - wy}"${c ? ` style="fill:${c}"` : ''}/>` +
          `<path class="jg-edge" d="M${x} ${y - 10} V${y + h} H${x + w} V${y - 10}"/>` +
          (s.plain ? '' : `<path class="jg-edge" d="M${x + w} ${y + 70} c70 0 70 170 0 170"/>`) +
          `<line class="jg-lvl" x1="${x}" y1="${wy}" x2="${x + w}" y2="${wy}"/><circle class="w3-grip${sel.grip === i ? ' hi' : ''}" data-grip="${i}" cx="${x + w / 2}" cy="${wy}" r="20"/></g>`;
        if (!s.plain) {
          const n = Math.round(s.max / sub(s));
          for (let k = 0; k <= n; k++) {
            const yy = y + h - k / n * h, maj = k % s.minor === 0, val = k * sub(s);
            g += `<line class="jg-tick" x1="${x}" y1="${yy}" x2="${x + (maj ? 56 : 30)}" y2="${yy}" stroke-width="${maj ? 4 : 2.5}"/>`;
            if (maj && k) g += `<g data-mark="${k}"><rect class="w3-hit${sel.mark === k ? ' sel' : ''}" x="${x - 150}" y="${yy - 22}" width="146" height="44" rx="10"/><text class="w3-ink" x="${x - 14}" y="${yy + 1}" font-size="26" text-anchor="end" dominant-baseline="middle" font-weight="700">${esc(W3.nice(val))}</text></g>`;
          }
          g += `<text class="w3-mut" x="${x - 14}" y="${y + h + 4}" font-size="22" text-anchor="end" dominant-baseline="middle">0</text><text class="w3-mut" x="${x + w / 2}" y="${y + h + 36}" font-size="24" text-anchor="middle" dominant-baseline="middle">${esc(s.unit || '')}</text>`;
        } else g += `<text class="w3-mut" x="${x + w / 2}" y="${y + h + 34}" font-size="24" text-anchor="middle" dominant-baseline="middle">${NAMES(s.lv.length)[i]}</text>`;
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="${s.plain ? 'Containers' : 'Measuring jug'}">${g}</svg>`;
      size(ctx, W, H);
    },
    setLv(ctx, i, fr) { const s = ctx.s; fr = clamp(fr, 0, 1); s.lv[i] = s.plain ? Math.round(fr * 20) / 20 : snapV(s, fr * s.max); },
    parts: '[data-jug], [data-mark]',
    partLabel: (ctx, el) => el.dataset.mark ? 'Mark ' + W3.nice(el.dataset.mark * sub(ctx.s)) : (ctx.s.plain ? `The ${NAMES(ctx.s.lv.length)[+el.dataset.jug]} container` : 'The jug'),
    part(ctx, el) { const j = el.closest && el.closest('.wyt [data-jug]'); return j ? 'w' + j.dataset.jug : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^w\d$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    jugActs(ctx, i) {
      const s = ctx.s, full = s.plain ? 1 : s.max; ctx.sel = { jug: i };
      return { title: s.plain ? `The ${NAMES(s.lv.length)[i]} container: ${word(s.lv[i])}` : 'The jug', acts: [
        { id: 'fill', ic: 'plus', label: 'Fill it', hint: 'Or drag the water to the top', pri: s.lv[i] < full, dis: s.lv[i] >= full, why: 'It is full', run: () => { s.lv[i] = full; } },
        { id: 'half', ic: 'tap', label: 'Fill it half way', hint: 'Or drag the water to the middle', run: () => this.setLv(ctx, i, 0.5) },
        { id: 'empty', ic: 'minus', label: 'Empty it', hint: 'Or drag the water to the bottom', dis: s.lv[i] <= 0, why: 'It is empty', run: () => { s.lv[i] = 0; } },
        W3.colAct(() => s.col['w' + i] || null, c => this.setCol(ctx, 'w' + i, c), 'Colour the water')] };
    },
    markActs(ctx, k) {
      const s = ctx.s, val = k * sub(s); ctx.sel = { mark: k };
      return { title: `The ${W3.nice(val)} mark`, acts: [
        { id: 'to', ic: 'tap', label: `Fill to ${W3.nice(val)}`, hint: 'Or drag the water to this mark', pri: true, run: () => { s.lv[0] = val; } },
        { id: 'show', ic: 'eye', label: 'Show the amount', hint: 'Or tap the ? at the top', dis: ctx.shown('v'), why: 'The amount is showing', run: () => { s.rev.v = true; } }] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const m = el.closest && el.closest('[data-mark]'), j = el.closest && el.closest('[data-jug]');
      if (m && !ctx.s.plain) { const k = +m.dataset.mark; ctx.sel = { mark: k }; ctx.draw(); return ctx.bubble(at, () => this.markActs(ctx, k)); }
      if (j) { const i = +j.dataset.jug; ctx.sel = { jug: i }; ctx.draw(); return ctx.bubble(at, () => this.jugActs(ctx, i)); }
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: el => { const j = el.closest && el.closest('[data-jug]'); return j ? { i: +j.dataset.jug } : null; },
        move: (ref, p) => { const { y, h } = geo(ctx.s, ref.i); this.setLv(ctx, ref.i, (y + h - p[1]) / h); ctx.sel = { grip: ref.i }; },
        end: () => { ctx.sel = null; },
      });
    },
    waterC(ctx, i = 0, fr) { const s = ctx.s, { x, y, w, h } = geo(s, i), f = fr != null ? fr : (s.plain ? s.lv[i] : s.lv[0] / s.max); return P2S(ctx, x + w / 2, y + h - f * h); },
    markC(ctx, k) { const s = ctx.s, { x, y, h } = geo(s, 0), n = Math.round(s.max / sub(s)); return P2S(ctx, x - 40, y + h - k / n * h); },
    help: [
      { demo: 'drag', say: 'Drag the water up or down. It stops on the marks.', show: ctx => ({ pts: [def.waterC(ctx), def.waterC(ctx, 0, 0.85), def.waterC(ctx, 0, 0.3)] }) },
      { demo: 'tap', say: 'Tap a number on the side to fill to it.', show: ctx => ctx.s.plain ? { tap: true, pts: [def.waterC(ctx, 1)] } : { tap: true, pts: [def.markC(ctx, ctx.s.minor * 2)] } },
      { demo: 'field', say: 'Tap the ? at the top to see how much water.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Read the scale first: "What does each mark show?" Count the marks between two numbers.',
      'Hide the amount (tap it at the top) and ask students to read the water level; then tap the ? to check.',
      'Compare (at the top) shows 2 or 3 containers: full, half full, nearly empty.'],
    coach: [{ at: ctx => { const p = def.waterC(ctx); return p && { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Drag the water up or down.', side: 'right' }, HELPBTN],
    word, geo,
  };
  TK.define(def);
})();
