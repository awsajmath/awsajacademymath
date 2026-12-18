/* Kit tool: jug (Measuring jug). Key and set-up keys as before: { k: 'jug', value (or "?" with answer), max, step, minor
   (marks between numbers), unit, hide (the amount is a "?" until shown unless hide: false) } (a jug with a scale), or { k: 'jug', scale: false, jugs: [0.9, 0.2] } (2 or 3
   containers to compare, how full each is), label. PK-K with no set-up: 2 containers; a lesson about cups: a cups jug.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Drag the water up or down (it snaps to the marks); tap a
   numbered mark = fill to it; Compare: tap a container to pick it. Beside the picture (a tall model, layout 'side'):
   Water − / + (one small mark; a "?" when the amount is the problem's answer or hidden), or for Compare: Fill, Half,
   Empty for the picked container. Behind the gear: Measure | Compare, Up to − / +, A number every − / +, Marks between
   − / +, the unit, Hide / Show the amount, Fill, Empty; Compare: 2 | 3 containers. The numbers sit outside the jug so
   the water never covers them. Show steps: one mark lit a step, counting up to the water, then the amount. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { esc, clamp, num, int, NS, P2S, HELPBTN, elC, size } = TK.util;
  const MW = 440, H = 552;                               // the measuring jug's picture
  const mL = u => /^ml$/i.test(u) ? 'mL' : u;          // always written "mL" (not "ml")
  // the numbers the problem gives: its words, and its data's gives (LESSON.best)
  const gives = () => { const P = window.AwsajPlayer, L = window.LESSON || {}, q = P && P.currentProblem && P.currentProblem(), r = L.best && L.best[q ? (q.key || q.label || 'slide') : 'none'];
    return TK.numsIn(TK.textOf(TK.probEl())).concat(r && Array.isArray(r.gives) ? TK.numsIn(r.gives.join(' ')) : []); };
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  const PSZ = [[200, 450], [140, 300], [104, 200]], PG = 44, PX = 24;
  const plainW = s => PX * 2 + s.lv.reduce((t, _, i) => t + (PSZ[i] || PSZ[2])[0], 0) + PG * (s.lv.length - 1);
  const geo = (s, i) => {
    if (!s.plain) return { x: 118, y: 26, w: 260, h: 468 };
    let x = PX; for (let j = 0; j < i; j++) x += (PSZ[j] || PSZ[2])[0] + PG;
    const sz = PSZ[i] || PSZ[2];
    return { x, y: 494 - sz[1], w: sz[0], h: sz[1] };
  };
  const sub = s => s.step / s.minor;                    // the smallest mark
  const snapV = (s, v) => clamp(Math.round(v / sub(s)) * sub(s), 0, s.max);
  const fix3 = v => Math.round(v * 1000) / 1000;
  const word = v => v >= 0.97 ? 'full' : v <= 0.03 ? 'empty' : Math.abs(v - 0.5) < 0.08 ? 'half full' : v > 0.75 ? 'nearly full' : v < 0.25 ? 'nearly empty' : v > 0.5 ? 'more than half full' : 'less than half full';
  const NAMES = n => n === 2 ? ['big', 'small'] : ['big', 'middle', 'small'];
  const amt = s => W3.nice(fix3(s.lv[0])) + (s.unit ? ' ' + mL(s.unit) : '');
  // the scale's choices (gear): Up to, A number every (1 to 20 numbers on the jug)
  const MAXES = [1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 16, 20, 25, 30, 40, 50, 60, 80, 100, 200, 250, 300, 400, 500, 600, 800, 1000, 1500, 2000, 2500, 3000, 4000, 5000, 10000];
  const STEPS = [0.1, 0.2, 0.25, 0.5, 1, 2, 2.5, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 2500, 5000];
  const okStep = (max, v) => { const n = max / v; return Math.abs(n - Math.round(n)) < 1e-6 && n >= 1 && n <= 20; };
  const bestStep = max => STEPS.filter(v => okStep(max, v)).find(v => max / v <= 10) || STEPS.filter(v => okStep(max, v)).pop() || max / 10;
  const UNITS = [['mL', 'mL'], ['L', 'L'], ['cups', 'cups'], ['fl oz', 'fl oz'], ['', 'none']];
  const def = {
    key: 'jug', title: 'Measuring jug', icon: '🫗', place: 'tab', kit: 'Dial', ctrlAt: 'side', headH: 0, winId: 'p-jug',
    winW: (ctx, AW) => Math.min(AW * 0.5, 680),
    init(cfg, ctx) {
      const early = /^(PK|K)/.test(String(ctx.grade || '')), cups = /cup|pint|quart|gallon/i.test(String((window.LESSON || {}).title || ''));
      const plain = cfg.scale === false || (early && cfg.value == null && cfg.max == null && cfg.scale !== true);
      const d = cups ? { max: 8, step: 1, minor: 2, unit: 'cups', value: 3 } : { max: 1000, step: 100, minor: 2, unit: 'mL', value: 600 };
      const max = num(cfg.max) > 0 ? num(cfg.max) : d.max, step = num(cfg.step) > 0 ? num(cfg.step) : (cfg.max != null ? max / 10 : d.step);
      const minor = clamp(int(cfg.minor, cfg.step != null || cfg.max != null ? 2 : d.minor), 1, 10), unit = cfg.unit != null ? String(cfg.unit) : d.unit;
      const vq = isQ(cfg.value), v0 = vq ? cfg.answer : cfg.value;
      // hq: the amount is a "?" until Show steps, Show answer or a tap (tool audit 18 Dec: "1/4 of 1,000" opened reading
      // 250 mL), unless the problem gives it; hide: false shows it at once
      let giv = false; if (cfg.hide == null && !vq && cfg.value != null) { try { const x = num(cfg.value, NaN); giv = gives().some(g => Math.abs(g - x) < 1e-9); } catch (e) { giv = false; } }
      const s = { plain, max, step, minor, unit, lv: [], hq: cfg.hide != null ? cfg.hide !== false : !giv, rev: {} };
      s.lv = plain ? (Array.isArray(cfg.jugs) ? cfg.jugs : [0.9, 0.4]).slice(0, 3).map(v => clamp(num(v) || 0, 0, 1)) : [clamp(num(v0 != null ? v0 : d.value) || 0, 0, max)];
      if (!s.lv.length) s.lv = [0.9, 0.4];
      return s;
    },
    // readings: Compare: how full each one is (a "?" to show); Measure: the amount only while it is a "?"
    read(ctx) {
      const s = ctx.s;
      if (s.plain) return s.lv.map((v, i) => ({ k: 'w' + i, label: `The ${NAMES(s.lv.length)[i]} one is`, val: word(v) }));
      return s.hq ? [{ k: 'v', label: 'The jug holds', val: amt(s), html: `<span style="color:var(--dm-blue)">${esc(amt(s))}</span>`, big: true }] : [];
    },
    pick(ctx) { const j = ctx.sel && ctx.sel.jug; return Number.isInteger(j) && j < ctx.s.lv.length ? j : 0; },
    controls(ctx) {
      const s = ctx.s;
      const mode = { t: 'seg', k: 'mode', label: 'Jug or containers', val: s.plain ? 'c' : 'm', opt: true, opts: [['m', 'Measure'], ['c', 'Compare']],
        pick: m => { if ((m === 'c') === s.plain) return false; s.plain = m === 'c'; s.lv = s.plain ? [0.9, 0.4] : [snapV(s, s.max * 0.6)]; s.rev = {}; s.col = {}; } };
      if (s.plain) {
        const i = this.pick(ctx), nm = NAMES(s.lv.length)[i], keep = () => { ctx.sel = { jug: i }; };
        return [
          { t: 'btn', k: 'fill', label: `Fill the ${nm} one`, html: 'Fill', ic: 'plus', dis: s.lv[i] >= 1, why: 'It is full', run: () => { keep(); s.lv[i] = 1; } },
          { t: 'btn', k: 'half', label: `Fill the ${nm} one half way`, html: 'Half', ic: 'tap', run: () => { keep(); if (s.lv[i] === 0.5) return false; s.lv[i] = 0.5; } },
          { t: 'btn', k: 'empty', label: `Empty the ${nm} one`, html: 'Empty', ic: 'minus', dis: s.lv[i] <= 0, why: 'It is empty', run: () => { keep(); s.lv[i] = 0; } },
          mode,
          { t: 'seg', k: 'n', label: 'Containers', val: s.lv.length, opt: true, opts: [[2, '2 containers'], [3, '3 containers']], pick: v => { v = +v; if (v === s.lv.length) return false; s.lv = v === 3 ? s.lv.concat([0.2]).slice(0, 3) : s.lv.slice(0, 2); s.rev = {}; } },
        ];
      }
      const hid = s.hq && !ctx.shown('v'), u = sub(s), mi = MAXES.indexOf(s.max), sts = STEPS.filter(v => okStep(s.max, v)), si = sts.indexOf(s.step);
      const setMax = m => { s.max = m; if (!okStep(m, s.step)) s.step = bestStep(m); s.lv = [Math.min(snapV(s, s.lv[0]), m)]; };
      return [
        { t: 'step', k: 'v', label: 'Water', val: s.lv[0], html: hid ? '?' : esc(amt(s)), min: 0, max: s.max,
          inc: () => { if (s.lv[0] >= s.max) { ctx.toast('The jug is full'); return false; } s.lv[0] = fix3(Math.min(s.max, s.lv[0] + u)); },
          dec: () => { if (s.lv[0] <= 0) { ctx.toast('The jug is empty'); return false; } s.lv[0] = fix3(Math.max(0, s.lv[0] - u)); } },
        mode,
        { t: 'step', k: 'max', label: 'Up to', val: s.max, html: esc(W3.nice(s.max)), min: 1, max: 10000, opt: true,
          inc: () => { const m = MAXES.find(x => x > s.max); if (!m) return false; setMax(m); },
          dec: () => { const m = MAXES.filter(x => x < s.max).pop(); if (!m || m < s.step && !STEPS.some(v => okStep(m, v))) return false; setMax(m); } },
        { t: 'step', k: 'step', label: 'A number every', val: s.step, html: esc(W3.nice(s.step)), min: 0, max: 1e5, opt: true,
          inc: () => { const v = si >= 0 ? sts[si + 1] : sts.find(x => x > s.step); if (!v) { ctx.toast('That is the biggest step for this jug'); return false; } s.step = v; },
          dec: () => { const v = si >= 0 ? sts[si - 1] : sts.filter(x => x < s.step).pop(); if (!v) { ctx.toast('Up to 20 numbers on the jug'); return false; } s.step = v; } },
        { t: 'step', k: 'minor', label: 'Marks between numbers', val: s.minor - 1, min: 0, max: 9, opt: true,
          inc: () => { if (s.minor >= 10) return false; s.minor++; }, dec: () => { if (s.minor <= 1) return false; s.minor--; s.lv = [snapV(s, s.lv[0])]; } },
        { t: 'seg', k: 'unit', label: 'The unit', val: mL(s.unit), opt: true, opts: UNITS, pick: v => { if (v === mL(s.unit)) return false; s.unit = v; } },
        { t: 'btn', k: 'hq', label: hid ? 'Show the amount' : 'Hide the amount (?)', ic: hid ? 'eye' : 'eyeoff', opt: true, run: () => { if (hid) s.rev.v = true; else { s.hq = true; s.rev.v = false; s.all = false; } } },
        { t: 'btn', k: 'fill', label: 'Fill it', ic: 'plus', opt: true, dis: s.lv[0] >= s.max, why: 'It is full', run: () => { s.lv[0] = s.max; } },
        { t: 'btn', k: 'empty', label: 'Empty it', ic: 'minus', opt: true, dis: s.lv[0] <= 0, why: 'It is empty', run: () => { s.lv[0] = 0; } },
      ];
    },
    // what the model shows (tools_touch_test): the numbers on the scale, the amount when it is not a "?"
    shows(ctx) {
      const s = ctx.s; if (s.plain) return s.lv.map((v, i) => ctx.shown('w' + i) ? word(v) : '').filter(Boolean);
      const out = []; for (let v = s.step; v <= s.max + 1e-9; v += s.step) out.push(W3.nice(fix3(v)));
      if (!s.hq || ctx.shown('v')) out.push(amt(s));
      return out;
    },
    // the amount is the problem's answer: it stays a "?" (the water stays where it is); a number the problem gives shows
    hideAnswer(cfg, A) { const v = num(cfg.value, NaN); if (cfg.scale !== false && Number.isFinite(v) && cfg.hide == null) cfg.hide = A.hit(v) || !(A.gives || []).some(g => Math.abs(g - v) < 1e-9); return cfg; },
    // Show steps (Tim, 4 Dec): one mark lit a step, counting up the jug to the water: the numbered marks ("100, 200"), then
    // the small marks ("200 + 50 = 250"), then the water line with the amount. Compare: each container's water in turn
    steps(ctx) {
      const s = ctx.s;
      if (s.plain) return s.lv.map((v, i) => ({ say: `The ${NAMES(s.lv.length)[i]} one is ${word(v)}`, run: S => { S.rev['w' + i] = true; }, hi: `[data-jug="${i}"] .jg-water` }));
      const n = W3.nice, un = s.unit ? ' ' + mL(s.unit) : '', d = sub(s), v = fix3(s.lv[0]), K = Math.round(v / d), M = Math.floor(K / s.minor), r = K - M * s.minor;
      const tk = k => `[data-tick="${k}"]`, out = [];
      // the numbered marks up to the water (more than 5: the first, then the last)
      const maj = []; for (let j = 1; j <= M; j++) maj.push(j);
      (maj.length > 5 ? [1, M] : maj).forEach((j, x, A) => out.push({ say: j === 1 ? `The numbers go up in ${n(s.step)}s: ${n(fix3(s.step))}${un}` : `${A.length === 2 && maj.length > 5 ? 'Count up in ' + n(s.step) + 's to ' : ''}${n(fix3(j * s.step))}${un}`, run: () => { }, hi: [`[data-mark="${j * s.minor}"] text`, tk(j * s.minor)] }));
      // the small marks past the last number (more than 4: together)
      const base = M * s.step;
      if (r) {
        if (!out.length) out.push({ say: `Each small mark is ${n(fix3(d))}${un}`, run: () => { }, hi: tk(1) });
        const g = r > 4 ? [r] : Array.from({ length: r }, (_, k) => k + 1);
        g.forEach(k => { const ks = []; for (let q = (r > 4 ? 1 : k); q <= k; q++) ks.push(tk(M * s.minor + q));
          out.push({ say: `${r > 4 ? `${k} small marks of ${n(fix3(d))}` : `A small mark: ${n(fix3(d))} more`}. ${n(fix3(base))} + ${n(fix3(k * d))} = ${n(fix3(base + k * d))}${un}`, run: () => { }, hi: ks }); });
      }
      out.push({ say: `The water is at ${amt(s)}`, run: S => { S.rev.v = true; }, hi: '[data-jug="0"] .jg-lvl' });
      return out;
    },
    summary: ctx => { const s = ctx.s; return { plain: s.plain, levels: s.lv.slice(), max: s.max, step: s.step, minor: s.minor, unit: s.unit, words: s.plain ? s.lv.map(word) : null, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {}, W = s.plain ? plainW(s) : MW, pk = s.plain ? this.pick(ctx) : -1;
      let g = '';
      s.lv.forEach((lv, i) => {
        const { x, y, w, h } = geo(s, i), fr = s.plain ? lv : lv / s.max, wy = y + h - fr * h, c = s.col['w' + i];
        g += `<g data-jug="${i}"><rect class="jg-glass${sel.jug === i || pk === i && s.lv.length > 1 && sel.jug != null ? ' hi' : ''}" x="${x}" y="${y}" width="${w}" height="${h}"/>` +
          `<rect class="jg-water" x="${x}" y="${wy}" width="${w}" height="${y + h - wy}"${c ? ` style="fill:${c}"` : ''}/>` +
          `<path class="jg-edge" d="M${x} ${y - 10} V${y + h} H${x + w} V${y - 10}"/>` +
          (s.plain ? '' : `<path class="jg-edge" d="M${x + w} ${y + 70} c56 0 56 170 0 170"/>`) +
          `<line class="jg-lvl" x1="${x}" y1="${wy}" x2="${x + w}" y2="${wy}"/><circle class="w3-grip${sel.grip === i ? ' hi' : ''}" data-grip="${i}" cx="${x + w / 2}" cy="${wy}" r="22"/></g>`;
        if (!s.plain) {
          const n = Math.round(s.max / sub(s));
          for (let k = 0; k <= n; k++) {
            const yy = y + h - k / n * h, maj = k % s.minor === 0, val = k * sub(s);
            g += `<line class="jg-tick" data-tick="${k}" x1="${x}" y1="${yy}" x2="${x + (maj ? 60 : 32)}" y2="${yy}" stroke-width="${maj ? 4 : 2.5}"/>`;
            if (maj && k) g += `<g data-mark="${k}"><rect class="w3-hit${sel.mark === k ? ' sel' : ''}" x="${x - 116}" y="${yy - 22}" width="112" height="44" rx="10"/><text class="w3-ink" x="${x - 14}" y="${yy + 1}" font-size="${n / s.minor > 12 ? 24 : 30}" text-anchor="end" dominant-baseline="middle" font-weight="700">${esc(W3.nice(fix3(val)))}</text></g>`;
          }
          g += `<text class="w3-mut" x="${x - 14}" y="${y + h + 4}" font-size="24" text-anchor="end" dominant-baseline="middle">0</text><text class="w3-mut" x="${x + w / 2}" y="${y + h + 36}" font-size="28" text-anchor="middle" dominant-baseline="middle">${esc(mL(s.unit || ''))}</text>`;
        } else g += `<text class="w3-mut" x="${x + w / 2}" y="${y + h + 36}" font-size="28" text-anchor="middle" dominant-baseline="middle">${NAMES(s.lv.length)[i]}</text>`;
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="${s.plain ? 'Containers' : 'Measuring jug'}">${g}</svg>`;
      size(ctx, W, H);
    },
    setLv(ctx, i, fr) { const s = ctx.s; fr = clamp(fr, 0, 1); s.lv[i] = s.plain ? Math.round(fr * 20) / 20 : fix3(snapV(s, fr * s.max)); },
    parts: '[data-mark], [data-jug]',
    partLabel: (ctx, el) => el.dataset.mark ? 'Mark ' + W3.nice(fix3(el.dataset.mark * sub(ctx.s))) : (ctx.s.plain ? `The ${NAMES(ctx.s.lv.length)[+el.dataset.jug]} container` : 'The jug'),
    part(ctx, el) { const j = el.closest && el.closest('.wyt [data-jug]'); return j ? 'w' + j.dataset.jug : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^w\d$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a numbered mark fills the jug to it; a container (Compare) is picked for Fill / Half / Empty
    tap(ctx, el) {
      TK.closePops();
      const m = el.closest && el.closest('[data-mark]'), j = el.closest && el.closest('[data-jug]');
      if (m && !ctx.s.plain) { const val = fix3(+m.dataset.mark * sub(ctx.s)); ctx.sel = null; return ctx.act(() => { if (ctx.s.lv[0] === val) return false; ctx.s.lv[0] = val; }); }
      if (j && ctx.s.plain) { ctx.sel = { jug: +j.dataset.jug }; ctx.draw(); }
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: el => { const j = el.closest && el.closest('[data-jug]'); return j ? { i: +j.dataset.jug } : null; },
        move: (ref, p) => { const { y, h } = geo(ctx.s, ref.i); this.setLv(ctx, ref.i, (y + h - p[1]) / h); ctx.sel = { grip: ref.i }; },
        end: ref => { ctx.sel = ctx.s.plain ? { jug: ref.i } : null; },
      });
    },
    waterC(ctx, i = 0, fr) { const s = ctx.s, { x, y, w, h } = geo(s, i), f = fr != null ? fr : (s.plain ? s.lv[i] : s.lv[0] / s.max); return P2S(ctx, x + w / 2, y + h - f * h); },
    markC(ctx, k) { const s = ctx.s, { x, y, h } = geo(s, 0), n = Math.round(s.max / sub(s)); return P2S(ctx, x - 40, y + h - k / n * h); },
    help: [
      { demo: 'drag', say: 'Drag the water up or down. It stops on the marks.', show: ctx => ({ pts: [def.waterC(ctx), def.waterC(ctx, 0, 0.85), def.waterC(ctx, 0, 0.3)] }) },
      { demo: 'tap', say: 'Tap a number on the side to fill the jug to it. Compare: tap a container to pick it.', show: ctx => ctx.s.plain ? { tap: true, pts: [def.waterC(ctx, 1)] } : { tap: true, pts: [def.markC(ctx, ctx.s.minor * 2)] } },
      { demo: 'step', say: 'Use Water − and + to move the water one mark.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="v"][data-cd="1"]') || elC(ctx, '[data-cc="fill"]')] }) },
      { demo: 'field', say: 'Tap the ? to see how much water.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Read the scale first: "What does each mark show?" Count the marks between two numbers.',
      'Hide the amount (behind the gear) and ask students to read the water level; then tap the ? to check.',
      'Compare (behind the gear) shows 2 or 3 containers: full, half full, nearly empty.',
      'The gear also changes the scale: Up to, A number every, the marks between numbers and the unit.'],
    coach: [{ at: ctx => { const p = def.waterC(ctx); return p && { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Drag the water up or down.', side: 'right' },
      { at: ctx => TK.util.elR(ctx, '[data-cc="v"], [data-cc="fill"]'), say: 'Or use these buttons.', side: 'above' }, HELPBTN],
    word, geo,
  };
  TK.define(def);
})();
