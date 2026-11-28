/* Kit tool: classroom timer. Key as before: { k: 'timer', label } (no other set-up keys; minutes / seconds are optional new keys).
   Gestures: drag the dial's handle round to set the minutes; tap the dial -> bubble (start / pause, start again, 1 more minute,
   colour). Header: minutes · seconds (tap to change). The time left is drawn on the dial and in the middle. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { clamp, int, NS, P2S, elC, HELPBTN, size } = TK.util;
  const W = 600, H = 560, CX = 300, CY = 290, R = 230;
  const left = s => s.run ? Math.max(0, Math.ceil((s.endAt - Date.now()) / 1000)) : s.left;
  const mmss = t => Math.floor(t / 60) + ':' + String(t % 60).padStart(2, '0');
  const pt = (deg, r) => [CX + r * Math.sin(deg * Math.PI / 180), CY - r * Math.cos(deg * Math.PI / 180)];
  const def = {
    key: 'timer', title: 'Timer', icon: '⏱', place: 'tab', kit: 'Dial', headH: 0, winId: 'p-timer',
    winW: (ctx, AW) => Math.min(AW * 0.45, 560),
    init(cfg) {
      const lm = String(cfg.label || '').match(/(\d+)\s*min/i), m = clamp(int(cfg.minutes, lm ? +lm[1] : 1), 0, 60), sec = clamp(int(cfg.seconds, 0), 0, 59), t = Math.max(1, m * 60 + sec);
      return { total: t, left: t, run: false, endAt: 0, rev: { m: true, sec: true, left: true } };
    },
    fix(ctx) { const s = ctx.s; if (s.run && left(s) <= 0) { s.run = false; s.left = 0; } },
    read(ctx) { const s = ctx.s; return [{ k: 'm', label: 'Minutes', val: String(Math.floor(s.total / 60)) }, { k: 'sec', label: 'Seconds', val: String(s.total % 60) }, { k: 'left', label: 'Time left', val: mmss(left(s)), big: true }]; },
    edit: {
      m: ctx => ({ title: 'Minutes (0 to 60)', value: '', ok: v => def.set(ctx, v * 60 + ctx.s.total % 60, v >= 0 && v <= 60) }),
      sec: ctx => ({ title: 'Seconds (0 to 59)', value: '', ok: v => def.set(ctx, Math.floor(ctx.s.total / 60) * 60 + v, v >= 0 && v <= 59) }),
    },
    set(ctx, t, good = true) { const s = ctx.s; if (!good || !Number.isInteger(t) || t < 1 || t > 3600) return false; s.total = t; s.left = t; s.run = false; },
    note(ctx) { const s = ctx.s; return !s.run && left(s) === 0 ? '<span class="w2-big">Time is up!</span>' : s.run ? '<span>Running…</span>' : ''; },
    summary: ctx => { const s = ctx.s; return { total: s.total, left: left(s), run: s.run, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, t = left(s), sel = ctx.sel || {}, c = s.col.d || '#e5484d', a = Math.min(360, t / 3600 * 360 * (s.total > 600 ? 1 : 6));
      // the dial: up to 10 minutes (0-10 round the face) or up to 60 minutes; the red sector is the time left
      const big = s.total > 600, max = big ? 60 : 10;
      let g = `<g data-dial="1"><circle class="w4-face${sel.dial ? ' hi' : ''}" cx="${CX}" cy="${CY}" r="${R}"/>`;
      if (t > 0) { const [x, y] = pt(a, R - 18), lg = a > 180 ? 1 : 0;
        g += a >= 359.9 ? `<circle cx="${CX}" cy="${CY}" r="${R - 18}" style="fill:${c}" class="w4-sec"/>` : `<path class="w4-sec" d="M${CX} ${CY} L${CX} ${CY - R + 18} A${R - 18} ${R - 18} 0 ${lg} 1 ${x.toFixed(1)} ${y.toFixed(1)} Z" style="fill:${c}"/>`; }
      for (let i = 0; i < max; i++) { const [x1, y1] = pt(i * 360 / max, R - 4), [x2, y2] = pt(i * 360 / max, R - 24); g += `<line class="w4-tk" x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}"/>`; }
      for (let i = 0; i < max; i += big ? 5 : 1) { const [x, y] = pt(i * 360 / max, R + 26); g += W4.txt(x, y, String(i), 22, 'w4-lab'); }
      g += `<circle class="w4-mid" cx="${CX}" cy="${CY}" r="96"/>` + W4.txt(CX, CY + 4, mmss(t), 64, 'w4-t') + '</g>';
      const [hx, hy] = pt(a, R - 18);
      g += `<g data-handle="1"><circle class="w4-grip" cx="${hx}" cy="${hy}" r="24"/></g>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Timer: ${mmss(t)} left">${g}</svg>`;
      size(ctx, W, H);
    },
    start(ctx) { const s = ctx.s; if (s.run) { s.left = left(s); s.run = false; return; } if (left(s) <= 0) s.left = s.total; s.endAt = Date.now() + s.left * 1000; s.run = true; },
    parts: '[data-dial], [data-handle]',
    partLabel: (ctx, el) => el.dataset.handle ? 'The handle: drag to set the time' : 'The timer',
    part(ctx, el) { return el.closest && el.closest('.wyt [data-dial]') ? 'd' : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (id !== 'd') return; if (c) ctx.s.col.d = c; else delete ctx.s.col.d; },
    dialActs(ctx) {
      const s = ctx.s; ctx.sel = { dial: true };
      return { title: 'Timer: ' + mmss(left(s)), acts: [
        { id: 'go', ic: s.run ? 'minus' : 'next', label: s.run ? 'Pause' : 'Start', hint: s.run ? 'Stop the clock for now' : 'Count down to 0', pri: true, close: true, run: () => this.start(ctx) },
        { id: 'again', ic: 'reset', label: 'Back to ' + mmss(s.total), hint: 'Start the time again', run: () => { s.run = false; s.left = s.total; } },
        { id: 'more', ic: 'plus', label: '1 more minute', hint: 'Or drag the handle round', dis: s.total + 60 > 3600, why: 'Up to 60 minutes', run: () => { const l = left(s); s.total += 60; if (s.run) s.endAt += 60000; else s.left = l + 60; } },
        W2.colAct(() => s.col.d || null, c => this.setCol(ctx, 'd', c), 'Colour the time')] };
    },
    tap(ctx, el, at) { TK.closePops(); if (el.closest && el.closest('[data-dial], [data-handle]')) { ctx.sel = { dial: true }; ctx.draw(); return ctx.bubble(at, () => this.dialActs(ctx)); } },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => el.closest && el.closest('[data-handle]') ? {} : null,
        over: (ref, p) => { if (!ref.saved) { ctx.save(); ref.saved = true; } const t = this.angT(ctx, p); this.set(ctx, t); ctx.draw(); return { text: mmss(t), go: true }; },
        drop: (ref, p) => { if (!ref.saved) ctx.save(); this.set(ctx, this.angT(ctx, p)); ctx.draw(); },
        noRing: () => true,
      });
      const iv = setInterval(() => { if (!ctx.root.isConnected) return clearInterval(iv); const s = ctx.s; if (!s.run) return; if (left(s) <= 0) { s.run = false; s.left = 0; ctx.toast('Time is up!'); } ctx.draw(); }, 500);
    },
    angT(ctx, p) { let a = Math.atan2(p[0] - CX, CY - p[1]) * 180 / Math.PI; if (a < 0) a += 360; const big = ctx.s.total > 600, max = big ? 3600 : 600, t = Math.round(a / 360 * max / (big ? 60 : 30)) * (big ? 60 : 30); return clamp(t || max, 30, max); },
    handC(ctx, da = 0) { const s = ctx.s, a = Math.min(360, left(s) / 3600 * 360 * (s.total > 600 ? 1 : 6)) + da, [x, y] = pt(a, R - 18); return P2S(ctx, x, y); },
    help: [
      { demo: 'drag', say: 'Drag the handle round to set the time.', show: ctx => ({ pts: [def.handC(ctx), def.handC(ctx, 40), def.handC(ctx, 80)] }) },
      { demo: 'tap', say: 'Tap the timer, then Start. Tap again to pause.', show: ctx => ({ tap: true, pts: [P2S(ctx, CX, CY)] }) },
      { demo: 'field', say: 'Tap Minutes at the top to type the time.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="m"]')] }) },
    ],
    tips: ['The red part is the time left: students see time shrink, even before they read 2:30.',
      'Set it with the handle (half minutes up to 10 minutes, whole minutes beyond).',
      'Use 1 more minute instead of stopping when a task runs long.'],
    coach: [
      { at: ctx => { const p = def.handC(ctx); return p && { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Drag the handle to set the time.', side: 'right' },
      { at: ctx => { const p = P2S(ctx, CX, CY); return { left: p[0] - 50, top: p[1] - 50, right: p[0] + 50, bottom: p[1] + 50, width: 100, height: 100 }; }, say: 'Tap the timer to start it.', side: 'right' },
      HELPBTN],
    left, mmss,
  };
  TK.define(def);
})();
