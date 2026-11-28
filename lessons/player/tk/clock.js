/* Kit tool: clock (Analogue clock, with a second clock and the time between). Key and set-up keys as before:
   { k: 'clock', time: '3:45' (am / pm kept), to: '4:10' (a second clock and the time between), digital: true (always shown) |
   false (no digital time) | not given (? to tap), hands: false (the hands hidden until "Show the hands") }.
   The hands never cover the numbers (the minute hand stops inside the ring of numbers).
   Gestures: drag the minute hand (the hour hand follows), drag the hour hand; tap a number -> bubble (minute hand here, hour hand
   here); tap a hand -> bubble (+ 5 / − 5 minutes or + / − 1 hour, colour); tap the face -> bubble (hide / show hands, show the
   time, add / take away the end time). The time between is drawn as hops (arrows) on a time line. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, NS, P2S, R2S, elC, HELPBTN, size, svgPt } = TK.util;
  const DAY = 1440;
  function parseTime(v) {
    const m = String(v == null ? '' : v).trim().toLowerCase().match(/^(\d{1,2})(?:[:.](\d{1,2}))?\s*(am|pm|a\.m\.|p\.m\.)?$/); if (!m) return null;
    let h = +m[1], mi = m[2] != null ? +m[2] : 0; if (h > 23 || mi > 59) return null;
    const ap = !!m[3]; if (ap) { h = h % 12 + (/^p/.test(m[3]) ? 12 : 0); }
    return { t: h * 60 + mi, ap };
  }
  const h12 = t => ((Math.floor(t / 60) + 11) % 12) + 1;
  const clockTxt = (t, ap) => { t = ((t % DAY) + DAY) % DAY; return h12(t) + ':' + String(t % 60).padStart(2, '0') + (ap ? (t < 720 ? ' am' : ' pm') : ''); };
  const minsTxt = m => { const h = Math.floor(m / 60), r = m % 60; return (h ? W2.plural(h, 'hour') : '') + (h && r ? ' ' : '') + (r || !h ? W2.plural(r, 'minute') : ''); };
  function geo(s) {
    const two = s.ts.length > 1, r = two ? 170 : 210, W = two ? 1000 : 640;
    const C = two ? [[250, 30 + r, r], [750, 30 + r, r]] : [[W / 2, 30 + r, r]];
    const dy = 30 + 2 * r + (s.dig !== 'off' ? 78 : 18), lineY = dy + 96;
    return { two, r, W, C, dy, lineY, H: two ? lineY + 90 : dy + 6 };
  }
  const span = s => { const a = s.ts[0]; let z = s.ts[1]; while (z <= a) z += s.ap ? DAY : 720; return [a, z]; };
  const def = {
    key: 'clock', title: 'Clock', icon: '🕒', place: 'tab', kit: 'Dial', headH: 0, winId: 'p-clock',
    winW: (ctx, AW) => Math.min(AW * 0.6, ctx.s.ts.length > 1 ? 940 : 640),
    init(cfg) {
      const a = parseTime(cfg.time) || { t: 490, ap: false }, z = cfg.to != null && cfg.to !== '' ? parseTime(cfg.to) : null;
      const dig = cfg.digital === true ? 'on' : cfg.digital === false ? 'off' : 'tap';
      return { ts: z ? [a.t, z.t] : [a.t], ap: a.ap || !!(z && z.ap), dig, hands: cfg.hands !== false, rev: dig === 'on' ? { d0: true, d1: true } : {} };
    },
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.ts) || !s.ts.length) s.ts = [490]; },
    read(ctx) {
      const s = ctx.s, out = [{ k: 'd0', label: s.ts.length > 1 ? 'Start' : 'The time', val: clockTxt(s.ts[0], s.ap), big: s.ts.length < 2 }];
      if (s.ts.length > 1) { const [a, z] = span(s); out.push({ k: 'd1', label: 'End', val: clockTxt(s.ts[1], s.ap) }, { k: 'el', label: 'Time between', val: minsTxt(z - a), big: true }); }
      return out;
    },
    edit: {
      d0: ctx => def.timeEd(ctx, 0), d1: ctx => def.timeEd(ctx, 1),
    },
    timeEd: (ctx, i) => ({ title: 'Type the time (3.45 is 3:45)', value: '', dot: true, text: true, ok: x => { const p = parseTime(String(x).replace(/\.(\d)$/, '.$10')); if (!p) return false; ctx.s.ts[i] = ctx.s.ap ? p.t : p.t % 720 + (ctx.s.ts[i] >= 720 ? 720 : 0); }, bad: 'Type a time like 3.45' }),
    settings: {
      to: ctx => ({ title: 'End time (3.45 is 3:45; 0 takes it away)', value: '', dot: true, text: true, ok: x => {
        if (+x === 0) { if (ctx.s.ts.length < 2) return false; ctx.s.ts = ctx.s.ts.slice(0, 1); return; }
        const p = parseTime(String(x).replace(/\.(\d)$/, '.$10')); if (!p) return false; ctx.s.ts = [ctx.s.ts[0], p.t % 720 + (ctx.s.ap ? Math.floor(p.t / 720) * 720 : 0)]; }, bad: 'Type a time like 4.15' }),
    },
    extras(ctx) { const s = ctx.s; return `<span class="wy-set small">End time <button type="button" data-f="to" aria-label="End time">${s.ts.length > 1 ? clockTxt(s.ts[1], s.ap) : 'none'}</button></span>`; },
    summary: ctx => { const s = ctx.s; return { times: s.ts.map(t => clockTxt(t, s.ap)), ts: s.ts.slice(), hands: s.hands, dig: s.dig, between: s.ts.length > 1 ? span(s)[1] - span(s)[0] : null, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    face(ctx, i) {
      const s = ctx.s, G = geo(s), [cx, cy, r] = G.C[i], t = s.ts[i], sel = ctx.sel || {};
      let g = `<g data-clock="${i}"><circle class="ck-face${sel.face === i ? ' hi' : ''}" data-face="${i}" cx="${cx}" cy="${cy}" r="${r}"/>`;
      for (let k = 0; k < 60; k++) {
        const a = k * Math.PI / 30, l = k % 5 ? r * 0.04 : r * 0.085, w = k % 5 ? 2 : 4.5;
        g += `<line class="ck-tick" x1="${cx + Math.sin(a) * (r - 8)}" y1="${cy - Math.cos(a) * (r - 8)}" x2="${cx + Math.sin(a) * (r - 8 - l)}" y2="${cy - Math.cos(a) * (r - 8 - l)}" stroke-width="${w}"/>`;
      }
      const showH = s.hands || ctx.shown('hands');
      if (showH) {
        const hA = ((t / 60) % 12) * 30, mA = (t % 60) * 6, ch = s.col['h' + i], cm = s.col['m' + i];
        g += `<g class="ck-hand${sel.hand === 'h' + i ? ' sel' : ''}" data-hand="h${i}" transform="rotate(${hA} ${cx} ${cy})"><rect class="w2-hit" x="${cx - 26}" y="${cy - r * 0.5}" width="52" height="${r * 0.5}" rx="20"/>` +
          `<line class="ck-h" x1="${cx}" y1="${cy + r * 0.08}" x2="${cx}" y2="${cy - r * 0.46}" stroke-width="${r * 0.075}"${ch ? ` style="stroke:${ch}"` : ''}/></g>` +
          `<g class="ck-hand${sel.hand === 'm' + i ? ' sel' : ''}" data-hand="m${i}" transform="rotate(${mA} ${cx} ${cy})"><rect class="w2-hit" x="${cx - 22}" y="${cy - r * 0.68}" width="44" height="${r * 0.38}" rx="18"/>` +
          `<line class="ck-m" x1="${cx}" y1="${cy + r * 0.1}" x2="${cx}" y2="${cy - r * 0.66}" stroke-width="${r * 0.045}"${cm ? ` style="stroke:${cm}"` : ''}/></g>`;
      }
      // the numbers are drawn after the hands (on top) and the minute hand stops inside their ring, so no number is ever covered
      for (let k = 1; k <= 12; k++) {
        const a = k * Math.PI / 6, nx = cx + Math.sin(a) * r * 0.8, ny = cy - Math.cos(a) * r * 0.8;
        g += `<g data-num="${k}" data-c="${i}"><circle class="ck-numhit" cx="${nx}" cy="${ny}" r="${r * 0.13}"/><text class="ck-num" x="${nx}" y="${ny + 1}" font-size="${r * 0.17}" text-anchor="middle" dominant-baseline="middle">${k}</text></g>`;
      }
      g += `<circle class="ck-pin" cx="${cx}" cy="${cy}" r="${r * 0.05}"/>`;
      if (!showH) g += W2.qbox(cx, cy, 220, 64, 'hands', false, '', 26).replace('>?<', '>Show the hands<');
      if (s.dig !== 'off') {
        const y = 30 + 2 * r + 44, txt = clockTxt(t, s.ap);
        g += ctx.shown('d' + i) ? `<g class="ck-dig" data-q="d${i}"><rect x="${cx - 110}" y="${y - 30}" width="220" height="60" rx="10"/><text x="${cx}" y="${y + 2}" font-size="38" text-anchor="middle" dominant-baseline="middle">${txt}</text></g>`
          : W2.qbox(cx, y, 220, 60, 'd' + i, false, txt, 36);
      }
      return g + '</g>';
    },
    draw(ctx) {
      const { s, v } = ctx, G = geo(s);
      let g = G.C.map((c, i) => this.face(ctx, i)).join('');
      if (G.two) {
        g += W2.arrow(G.C[0][0] + G.r + 24, G.C[0][1], G.C[1][0] - G.r - 24, G.C[1][1], { head: 24, w: 6, cls: 'ck-to' });
        const [a, z] = span(s), pts = [a]; for (let h = Math.floor(a / 60) + 1; h * 60 < z; h++) pts.push(h * 60); pts.push(z);
        const X0 = 70, X1 = G.W - 70, px = t => X0 + (t - a) / (z - a) * (X1 - X0), ly = G.lineY, small = pts.length > 7;
        g += `<line class="ck-line" x1="${X0 - 20}" y1="${ly}" x2="${X1 + 20}" y2="${ly}"/>`;
        pts.forEach((t, k) => {
          g += `<line class="ck-line" x1="${px(t)}" y1="${ly - 12}" x2="${px(t)}" y2="${ly + 12}"/><text class="w2-ink" x="${px(t)}" y="${ly + 36}" font-size="${small ? 16 : 22}" text-anchor="middle" dominant-baseline="middle" font-weight="400">${clockTxt(t, false)}</text>`;
          if (k) {
            const x1 = px(pts[k - 1]), x2 = px(t), bend = -Math.min(60, (x2 - x1) * 0.45);
            g += W2.arrow(x1 + 3, ly - 6, x2 - 3, ly - 6, { bend, head: 14, w: 3.5, cls: 'ck-hop' });
            if (pts.length <= 8) { const [mx, my] = W2.arrowMid(x1, ly - 6, x2, ly - 6, bend); g += W2.qbox(mx, my - 18, Math.max(64, Math.min(110, x2 - x1 - 6)), 34, 's' + k, ctx.shown('s' + k) || ctx.shown('el'), (t - pts[k - 1]) + ' min', 18); }
          }
        });
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Clock">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    setT(s, i, t) { s.ts[i] = ((t % DAY) + DAY) % DAY; },
    add(ctx, i, d) { const s = ctx.s; this.setT(s, i, s.ts[i] + d); },
    parts: '[data-hand], [data-num], [data-face]',
    partLabel: (ctx, el) => el.dataset.hand ? (el.dataset.hand[0] === 'h' ? 'The hour hand' : 'The minute hand') : el.dataset.num ? 'Number ' + el.dataset.num : 'The clock face',
    part(ctx, el) { const h = el.closest && el.closest('.wyt [data-hand]'); return h ? h.dataset.hand : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^[hm][01]$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    handActs(ctx, id) {
      const s = ctx.s, i = +id[1], hour = id[0] === 'h'; ctx.sel = { hand: id };
      return { title: hour ? 'The hour hand' : 'The minute hand', acts: [
        { id: 'fwd', ic: 'plus', label: hour ? '1 hour later' : '5 minutes later', hint: hour ? 'Or drag the hour hand' : 'Or drag the minute hand round', pri: true, run: () => this.add(ctx, i, hour ? 60 : 5) },
        { id: 'back', ic: 'minus', label: hour ? '1 hour earlier' : '5 minutes earlier', hint: 'The other hand moves too', run: () => this.add(ctx, i, hour ? -60 : -5) },
        W2.colAct(() => s.col[id] || null, c => this.setCol(ctx, id, c), 'Colour this hand')] };
    },
    numActs(ctx, k, i) {
      const s = ctx.s; ctx.sel = { num: k };
      return { title: 'Number ' + k, acts: [
        { id: 'min', ic: 'tap', label: `Minute hand to ${k}`, hint: `${(k % 12) * 5} minutes past. Or drag the minute hand`, pri: true, run: () => { const t = s.ts[i]; this.setT(s, i, Math.floor(t / 60) * 60 + (k % 12) * 5); } },
        { id: 'hour', ic: 'tap', label: `Hour hand to ${k}`, hint: 'Keeps the minutes. Or drag the hour hand', run: () => { const t = s.ts[i], pm = t >= 720 ? 720 : 0; this.setT(s, i, pm + (k % 12) * 60 + t % 60); } }] };
    },
    faceActs(ctx, i) {
      const s = ctx.s; ctx.sel = { face: i }; const sh = s.hands || ctx.shown('hands');
      return { title: s.ts.length > 1 ? (i ? 'The end clock' : 'The start clock') : 'The clock', acts: [
        { id: 'hands', ic: sh ? 'eyeoff' : 'eye', label: sh ? 'Hide the hands' : 'Show the hands', hint: sh ? 'Read the time first, then show it' : 'Or tap Show the hands', pri: !sh, run: () => { if (sh) { s.hands = false; s.rev.hands = false; s.all = false; } else s.rev.hands = true; } },
        { id: 'dig', ic: 'eye', label: 'Show the time', hint: 'Or tap the ? under the clock', dis: s.dig === 'off' ? false : ctx.shown('d' + i), why: 'The time is showing', run: () => { if (s.dig === 'off') s.dig = 'tap'; s.rev['d' + i] = true; } },
        s.ts.length > 1 ? { id: 'to', ic: 'minus', label: 'Take away the end clock', hint: 'Back to one clock', close: true, run: () => { s.ts = s.ts.slice(0, 1); } }
          : { id: 'to', ic: 'plus', label: 'Add an end clock', hint: '1 hour later, to find the time between', close: true, run: () => { s.ts = [s.ts[0], (s.ts[0] + 60) % DAY]; } }] };
    },
    tap(ctx, el, at) {
      TK.closePops(); const s = ctx.s;
      const q = el.closest && el.closest('[data-q]');
      if (q && !ctx.shown(q.dataset.q)) { ctx.act(() => { s.rev[q.dataset.q] = true; }); return; }
      const h = el.closest && el.closest('[data-hand]'), n = el.closest && el.closest('[data-num]'), f = el.closest && el.closest('[data-clock]');
      if (h) { ctx.sel = { hand: h.dataset.hand }; ctx.draw(); return ctx.bubble(at, () => this.handActs(ctx, h.dataset.hand)); }
      if (n) { const k = +n.dataset.num, i = +n.dataset.c; ctx.sel = { num: k }; ctx.draw(); return ctx.bubble(at, () => this.numActs(ctx, k, i)); }
      if (f) { const i = +f.dataset.clock; ctx.sel = { face: i }; ctx.draw(); return ctx.bubble(at, () => this.faceActs(ctx, i)); }
    },
    angle(ctx, i, p) { const [cx, cy] = geo(ctx.s).C[i]; return (Math.atan2(p[0] - cx, cy - p[1]) * 180 / Math.PI + 360) % 360; },
    turn(ctx, id, p) {        // a hand dragged to the point p: the new time (minute hand: 1 minute steps, crossing 12 moves the hour)
      const s = ctx.s, i = +id[1], t = s.ts[i], a = this.angle(ctx, i, p);
      if (id[0] === 'm') { const m = Math.round(a / 6) % 60, old = t % 60; let h = Math.floor(t / 60); if (old > 45 && m < 15) h++; else if (old < 15 && m > 45) h--; return ((h * 60 + m) % DAY + DAY) % DAY; }
      const half = t >= 720 ? 720 : 0; return half + (Math.round(a * 2 / 5) * 5) % 720;
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const h = el.closest && el.closest('[data-hand]'); return h ? { id: h.dataset.hand } : null; },
        over: (ref, p) => { const s = ctx.s, i = +ref.id[1]; if (!ref.saved) { ctx.save(); ref.saved = true; } this.setT(s, i, this.turn(ctx, ref.id, p)); ctx.sel = { hand: ref.id }; ctx.draw(); return { text: clockTxt(s.ts[i], s.ap), go: true }; },
        drop: (ref, p) => { const i = +ref.id[1]; if (!ref.saved) ctx.save(); this.setT(ctx.s, i, this.turn(ctx, ref.id, p)); ctx.sel = null; ctx.draw(); },
        noRing: () => true,
      });
    },
    handC(ctx, id, f = 0.4) { const s = ctx.s, G = geo(s), i = +id[1], [cx, cy, r] = G.C[i], t = s.ts[i], a = (id[0] === 'h' ? ((t / 60) % 12) * 30 : (t % 60) * 6) * Math.PI / 180; return P2S(ctx, cx + Math.sin(a) * r * f, cy - Math.cos(a) * r * f); },
    numC(ctx, k, i = 0) { const [cx, cy, r] = geo(ctx.s).C[i], a = k * Math.PI / 6; return P2S(ctx, cx + Math.sin(a) * r * 0.8, cy - Math.cos(a) * r * 0.8); },
    help: [
      { demo: 'drag', say: 'Drag the long red hand. The short blue hand moves too.', show: ctx => { const [cx, cy, r] = geo(ctx.s).C[0]; return { pts: [def.handC(ctx, 'm0', 0.55), P2S(ctx, cx + r * 0.55, cy), P2S(ctx, cx, cy + r * 0.55)] }; } },
      { demo: 'tap', say: 'Tap a number to put a hand on it.', show: ctx => ({ tap: true, pts: [def.numC(ctx, 3)] }) },
      { demo: 'tap', say: 'Tap a hand to move it 5 minutes or 1 hour.', show: ctx => ({ tap: true, pts: [def.handC(ctx, 'h0', 0.3)] }) },
      { demo: 'field', say: 'Tap the ? to see the time.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="d0"]')] }) },
    ],
    tips: ['Ask "Where is the short hand? Where is the long hand?" before showing the digital time.',
      'Hide the hands (tap the face) to ask students to show a time; tap Show the hands to check.',
      'Add an end clock (tap the face, or End time at the top) for the time between: the hops on the time line count the hours and minutes.',
      'Colour the hands (tap a hand) when students mix them up: hour hand blue, minute hand red.'],
    coach: [
      { at: ctx => { const p = def.handC(ctx, 'm0', 0.5); return p && { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Drag the long hand to change the time.', side: 'right' },
      { at: ctx => { const p = def.numC(ctx, 3); return p && { left: p[0] - 26, top: p[1] - 26, right: p[0] + 26, bottom: p[1] + 26, width: 52, height: 52 }; }, say: 'Tap a number to put a hand on it.', side: 'right' },
      HELPBTN],
    geo, parseTime, clockTxt, span,
  };
  TK.define(def);
})();
