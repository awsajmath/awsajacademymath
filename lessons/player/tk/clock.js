/* Kit tool: clock (Analogue clock, with a second clock and the time between). Key and set-up keys as before:
   { k: 'clock', time: '3:45' (am / pm kept), to: '4:10' (a second clock and the time between), digital: true (always shown) |
   false (no digital time) | not given (? to tap), hands: false (the hands hidden until "Show the hands") }; time: '?' or
   to: '?' with answer: '4:10' hides that time (to: the end clock's hands and time are a "?", the time line fills in by steps).
   The hands never cover the numbers (the minute hand stops inside the ring of numbers).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a hand = pick it (tap again = let go); tap a number = the
   picked hand goes there (else the minute hand); tap a clock = pick that clock; tap a "?" = show or hide it (the digital
   time, the hands, a hop on the time line). Drag the minute hand (the hour hand follows) or the hour hand. Under the
   picture: Hour − / + and Minutes − / + (5 minutes) for the picked clock (their values are "?" while its time is); on the
   picture, "Time between" is a "?" under the time line (two clocks side by side, or one above the other when that draws
   them bigger: fluid); no readings (digital: false shows the time in a plain box, not a digital clock). Behind the gear: Show /
   Hide the hands, The time under the clock Digital clock | Plain, Add an end clock / Take away the end clock. Show steps: where the short
   and long hands point, then the time; two clocks: hop to each hour, then the time between. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, NS, P2S, R2S, elC, HELPBTN, size, svgPt } = TK.util;
  const DAY = 1440;
  // a narrow tab (the A+ deck): Hour and Minutes − / + fit side by side (a slimmer number between the buttons)
  if (!document.getElementById('tk-css-clock')) {
    const st = document.createElement('style'); st.id = 'tk-css-clock';
    st.textContent = `.wyt.narrow[data-tool="clock"] .wy-sg { gap: 4px; }
.wyt.narrow[data-tool="clock"] .wy-cv { min-width: 44px; padding: 0 2px; }
.wyt[data-tool="clock"] .wy-vals.wy-stack, .wyt[data-tool="clock"] .wy-vals.wy-stack > * { align-items: flex-start; }
.wyt[data-tool="clock"] .ck-face.hi { stroke: var(--accent); stroke-width: 10; }`;
    document.head.appendChild(st);
  }
  function parseTime(v) {
    const m = String(v == null ? '' : v).trim().toLowerCase().match(/^(\d{1,2})(?:[:.](\d{1,2}))?\s*(am|pm|a\.m\.|p\.m\.)?$/); if (!m) return null;
    let h = +m[1], mi = m[2] != null ? +m[2] : 0; if (h > 23 || mi > 59) return null;
    const ap = !!m[3]; if (ap) { h = h % 12 + (/^p/.test(m[3]) ? 12 : 0); }
    return { t: h * 60 + mi, ap };
  }
  const h12 = t => ((Math.floor(t / 60) + 11) % 12) + 1;
  const clockTxt = (t, ap) => { t = ((t % DAY) + DAY) % DAY; return h12(t) + ':' + String(t % 60).padStart(2, '0') + (ap ? (t < 720 ? ' am' : ' pm') : ''); };
  const minsTxt = m => { const h = Math.floor(m / 60), r = m % 60; return (h ? W2.plural(h, 'hour') : '') + (h && r ? ' ' : '') + (r || !h ? W2.plural(r, 'minute') : ''); };
  // the picture fills the tool: a big face with a thin margin. Two clocks: side by side with the arrow between, or one above
  // the other (whichever draws bigger in the room), then the time line and the time between
  const M = 14;
  function geo(s, stk) {
    const two = s.ts.length > 1, r = two ? 200 : 224, gap = 112, dg = 80;
    if (!two) { const W = 2 * r + 2 * M; return { two, r, W, C: [[W / 2, M + r, r]], H: M + 2 * r + dg }; }
    let W, C, dy;
    if (stk) { W = 2 * r + 2 * M + 80; C = [[W / 2, M + r, r], [W / 2, M + 3 * r + dg + 56, r]]; dy = C[1][1] + r + dg; }
    else { W = 2 * (2 * r + 2 * M) + gap; C = [[M + r, M + r, r], [W - M - r, M + r, r]]; dy = M + 2 * r + dg; }
    const lineY = dy + 84;
    return { two, stk, r, W, C, dg, lineY, elY: lineY + 92, H: lineY + 126 };
  }
  // the layout for the room: two clocks stack when that draws them bigger
  function lay(ctx) {
    const s = ctx.s; if (s.ts.length < 2) return geo(s);
    const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, A = geo(s, false), B = geo(s, true);
    if (!(rm.w > 0 && rm.h > 0)) return A;
    const sc = G => Math.min(rm.w / G.W, rm.h / G.H);
    return sc(B) > sc(A) * 1.08 ? B : A;
  }
  const gl = ctx => geo(ctx.s, !!ctx._stk);
  const span = s => { const a = s.ts[0]; let z = s.ts[1]; while (z <= a) z += s.ap ? DAY : 720; return [a, z]; };
  // the time line's points: the start, each o'clock between, the end
  const hopPts = s => { const [a, z] = span(s), pts = [a]; for (let h = Math.floor(a / 60) + 1; h * 60 < z; h++) pts.push(h * 60); pts.push(z); return pts; };
  // hidden hands: clock 0 with hands: false, the end clock when its time is the answer
  const hidH = (s, i) => i ? !!s.endQ : !s.hands;
  const hk = i => i ? 'hands1' : 'hands';
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  const def = {
    key: 'clock', title: 'Clock', icon: '🕒', place: 'tab', kit: 'Dial', headH: 0, winId: 'p-clock', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.6, ctx.s.ts.length > 1 ? 940 : 600),
    init(cfg) {
      const ans = parseTime(cfg.answer);
      const a = (isQ(cfg.time) ? ans : parseTime(cfg.time)) || { t: 490, ap: false };
      const zq = isQ(cfg.to) && !!ans, z = zq ? ans : cfg.to != null && cfg.to !== '' ? parseTime(cfg.to) : null;
      const endQ = !!z && (zq || cfg.endQ === true);
      const dig = cfg.digital === true && !isQ(cfg.time) ? 'on' : cfg.digital === false ? 'off' : 'tap';
      const rev = dig === 'on' ? { d0: true, d1: !endQ } : {};
      if (endQ) rev.el = true;          // the time between is given: the end time is the "?"
      return { ts: z ? [a.t, z.t] : [a.t], ap: a.ap || !!(z && z.ap), dig, hands: cfg.hands !== false, endQ, cur: endQ ? 1 : 0, rev };
    },
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.ts) || !s.ts.length) s.ts = [490]; s.cur = clamp(s.cur || 0, 0, s.ts.length - 1); },
    // no readings under the picture: the times and the time between are "?" boxes on the picture (a bigger clock)
    read: () => [],
    controls(ctx) {
      const s = ctx.s, two = s.ts.length > 1, i = clamp(s.cur || 0, 0, s.ts.length - 1), t = s.ts[i], vis = ctx.shown('d' + i), sh = !hidH(s, i) || ctx.shown(hk(i));
      const pick = () => { s.cur = i; };
      return [
        { t: 'step', k: 'h', label: two ? (i ? 'End hour' : 'Start hour') : 'Hour', val: h12(t), html: vis ? String(h12(t)) : '?', inc: () => { pick(); this.add(ctx, i, 60); }, dec: () => { pick(); this.add(ctx, i, -60); } },
        { t: 'step', k: 'm', label: two ? (i ? 'End minutes' : 'Start minutes') : 'Minutes', val: t % 60, html: vis ? String(t % 60).padStart(2, '0') : '?',
          inc: () => { pick(); this.add(ctx, i, 5 - t % 5); }, dec: () => { pick(); this.add(ctx, i, -(t % 5 || 5)); } },
        { t: 'btn', k: 'hands', label: sh ? 'Hide the hands' : 'Show the hands', ic: sh ? 'eyeoff' : 'eye', opt: true,
          run: () => { const k = hk(i); if (sh) { if (i) s.endQ = true; else s.hands = false; s.rev[k] = false; s.all = false; } else s.rev[k] = true; } },
        { t: 'seg', k: 'dig', label: 'The time under the clock', val: s.dig === 'off' ? 'off' : 'tap', opt: true, opts: [['tap', 'Digital clock'], ['off', 'Plain']], pick: v => { s.dig = v === 'off' ? 'off' : 'tap'; } },
        two ? { t: 'btn', k: 'to', label: 'Take away the end clock', ic: 'minus', opt: true, run: () => { s.ts = s.ts.slice(0, 1); s.cur = 0; s.endQ = false; ctx.sel = null; } }
          : { t: 'btn', k: 'to', label: 'Add an end clock', ic: 'plus', opt: true, run: () => { s.ts = [s.ts[0], (s.ts[0] + 60) % DAY]; s.cur = 1; ctx.toast('An end clock 1 hour later: change it, then find the time between'); } },
      ];
    },
    // what the model shows (tools_touch_test): each time its hands (or digital time) show, the time line's labels on show,
    // the time between once shown
    shows(ctx) {
      const s = ctx.s, out = [];
      s.ts.forEach((t, i) => { if (!hidH(s, i) || ctx.shown(hk(i)) || ctx.shown('d' + i)) out.push(clockTxt(t, s.ap)); });
      if (s.ts.length > 1) {
        const pts = hopPts(s), endOn = !s.endQ || ctx.shown('d1') || ctx.shown(hk(1));
        pts.forEach((t, k) => { if (!k || endOn || ctx.shown('s' + k)) out.push(clockTxt(t, false)); if (k && (endOn || ctx.shown('s' + k)) && (ctx.shown('s' + k) || ctx.shown('el'))) out.push((t - pts[k - 1]) + ' min'); });
        if (ctx.shown('el')) { const [a, z] = span(s); out.push(minsTxt(z - a)); }
      }
      return out;
    },
    // a time that is the problem's answer becomes a "?": the end time (its hands and digital time), or the one time's digital
    hideAnswer(cfg, A) {
      const hit = p => p && A.hit(h12(p.t)) && (p.t % 60 === 0 || A.hit(p.t % 60));
      const z = cfg.to != null && !isQ(cfg.to) ? parseTime(cfg.to) : null;
      if (z) { if (hit(z)) cfg.endQ = true; }
      else if (cfg.digital === true && hit(parseTime(cfg.time))) delete cfg.digital;
      return cfg;
    },
    // Show steps: the short hand, the long hand, the time (each lit); two clocks: the start, each hop on the time line
    // (lit, with the minutes so far), then the end
    steps(ctx) {
      const s = ctx.s;
      if (s.ts.length < 2) {
        const t = s.ts[0], hr = h12(t), mm = t % 60;
        return [
          { say: mm ? `The short hand is just past ${hr}: ${hr} hours` : `The short hand points to ${hr}: ${hr} o'clock`, hi: '[data-hand="h0"]', run: S => { S.rev.hands = true; } },
          { say: !mm ? 'The long hand points to 12: 0 minutes' : mm % 5 ? `The long hand shows ${mm} minutes. ${hr} hours and ${mm} minutes` : `The long hand points to ${mm / 5}: ${mm / 5} × 5 = ${mm} minutes`, hi: '[data-hand="m0"]', run: () => { } },
          { say: mm ? `${hr} hours and ${mm} minutes: it is ${clockTxt(t, s.ap)}` : `It is ${hr} o'clock: ${clockTxt(t, s.ap)}`, hi: '[data-q="d0"]', run: S => { S.rev.d0 = true; } }];
      }
      const pts = hopPts(s), n = pts.length - 1, [a, z] = span(s);
      // hops: each one a step (at most 7); a long time: the first hop, the whole hours together, the last hop
      const groups = n <= 7 ? pts.slice(1).map((_, k) => [k + 1, k + 1]) : [[1, 1], [2, n - 1], [n, n]];
      const out = [{ say: `Start at ${clockTxt(a, s.ap)}`, hi: ['[data-face="0"]', '[data-q="d0"]'], run: S => { S.rev.d0 = true; } }];
      let tot = 0;
      groups.forEach(([k0, k1], gi) => {
        const d = pts[k1] - pts[k0 - 1], last = k1 === n, prev = tot; tot += d;
        const hops = []; for (let k = k0; k <= k1; k++) hops.push(`[data-hop="${k}"]`);
        out.push({ say: `${minsTxt(d)} ${last && s.endQ ? 'more makes' : 'to'} ${clockTxt(pts[k1], false)}${gi ? `. ${prev} + ${d} = ${tot} minutes` : ''}`,
          hi: hops, run: S => { for (let k = k0; k <= k1; k++) S.rev['s' + k] = true; } });
      });
      out.push({ say: s.endQ ? `It ends at ${clockTxt(z, s.ap)}` : `${minsTxt(z - a)} in all`, hi: s.endQ ? ['[data-face="1"]', '[data-q="d1"]'] : '[data-q="el"]', run: S => { S.rev.el = true; S.rev.d1 = true; S.rev.hands1 = true; } });
      return out;
    },
    summary: ctx => { const s = ctx.s; return { times: s.ts.map(t => clockTxt(t, s.ap)), ts: s.ts.slice(), hands: s.hands, endQ: !!s.endQ, dig: s.dig, cur: s.cur, between: s.ts.length > 1 ? span(s)[1] - span(s)[0] : null, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    face(ctx, i) {
      const s = ctx.s, G = gl(ctx), [cx, cy, r] = G.C[i], t = s.ts[i], sel = ctx.sel || {}, picked = G.two && s.cur === i;
      let g = `<g data-clock="${i}"><circle class="ck-face${sel.face === i || picked ? ' hi' : ''}" data-face="${i}" cx="${cx}" cy="${cy}" r="${r}"/>`;
      for (let k = 0; k < 60; k++) {
        const a = k * Math.PI / 30, l = k % 5 ? r * 0.04 : r * 0.085, w = k % 5 ? 2 : 4.5;
        g += `<line class="ck-tick" x1="${cx + Math.sin(a) * (r - 8)}" y1="${cy - Math.cos(a) * (r - 8)}" x2="${cx + Math.sin(a) * (r - 8 - l)}" y2="${cy - Math.cos(a) * (r - 8 - l)}" stroke-width="${w}"/>`;
      }
      const showH = !hidH(s, i) || ctx.shown(hk(i));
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
      if (!showH) g += W2.qbox(cx, cy, 230, 66, hk(i), false, '', 26).replace('>?<', '>Show the hands<');
      // the time under the clock: a digital clock (a plain "?" box with digital: false), "?" until tapped
      { const y = cy + r + 42, txt = clockTxt(t, s.ap);
        g += ctx.shown('d' + i) && s.dig !== 'off' ? `<g class="ck-dig" data-q="d${i}"><rect x="${cx - 115}" y="${y - 32}" width="230" height="64" rx="10"/><text x="${cx}" y="${y + 2}" font-size="40" text-anchor="middle" dominant-baseline="middle">${txt}</text></g>`
          : W2.qbox(cx, y, 230, 64, 'd' + i, false, txt, 38);
      }
      return g + '</g>';
    },
    draw(ctx) {
      const { s, v } = ctx, G = lay(ctx); ctx._stk = !!G.stk;
      let g = G.C.map((c, i) => this.face(ctx, i)).join('');
      if (G.two) {
        g += G.stk ? W2.arrow(G.W / 2, G.C[1][1] - G.r - 52, G.W / 2, G.C[1][1] - G.r - 8, { head: 20, w: 6, cls: 'ck-to' })
          : W2.arrow(G.C[0][0] + G.r + 14, G.C[0][1], G.C[1][0] - G.r - 14, G.C[1][1], { head: 24, w: 6, cls: 'ck-to' });
        // the end is a "?" (endQ): the hops and their labels come one by one (Show steps), the end label is a "?"
        const [a, z] = span(s), pts = hopPts(s), endOn = !s.endQ || ctx.shown('d1') || ctx.shown('hands1');
        const X0 = 56, X1 = G.W - 56, px = t => X0 + (t - a) / (z - a) * (X1 - X0), ly = G.lineY, small = pts.length > 7;
        g += `<line class="ck-line" x1="${X0 - 20}" y1="${ly}" x2="${X1 + 20}" y2="${ly}"/>`;
        pts.forEach((t, k) => {
          const on = !k || endOn || ctx.shown('s' + k);
          g += `<line class="ck-line" x1="${px(t)}" y1="${ly - 12}" x2="${px(t)}" y2="${ly + 12}"/>`;
          if (on || k === pts.length - 1) g += `<text class="w2-ink" x="${px(t)}" y="${ly + 34}" font-size="${small ? 18 : 24}" text-anchor="middle" dominant-baseline="middle" font-weight="${on ? 400 : 700}">${on ? clockTxt(t, false) : '?'}</text>`;
          if (k && (endOn || ctx.shown('s' + k))) {
            const x1 = px(pts[k - 1]), x2 = px(t), bend = -Math.min(60, (x2 - x1) * 0.45);
            g += `<g data-hop="${k}">` + W2.arrow(x1 + 3, ly - 6, x2 - 3, ly - 6, { bend, head: 14, w: 3.5, cls: 'ck-hop' });
            if (pts.length <= 8) { const [mx, my] = W2.arrowMid(x1, ly - 6, x2, ly - 6, bend); g += W2.qbox(mx, my - 18, Math.max(64, Math.min(110, x2 - x1 - 6)), 34, 's' + k, ctx.shown('s' + k) || ctx.shown('el'), (t - pts[k - 1]) + ' min', 18); }
            g += '</g>';
          }
        });
        // the time between: a "?" under the time line (given when the end time is the "?")
        g += `<text class="w2-ink" x="${G.W / 2 - 8}" y="${G.elY + 1}" font-size="26" text-anchor="end" dominant-baseline="middle" font-weight="700">Time between</text>` +
          W2.qbox(G.W / 2 + 118, G.elY, 236, 54, 'el', ctx.shown('el'), minsTxt(z - a), z - a >= 60 && (z - a) % 60 ? 22 : 28);
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Clock">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    setT(s, i, t) { s.ts[i] = ((t % DAY) + DAY) % DAY; },
    add(ctx, i, d) { const s = ctx.s; this.setT(s, i, s.ts[i] + d); },
    parts: '[data-hand], [data-num], [data-face], [data-q]',
    partLabel: (ctx, el) => el.dataset.q ? (ctx.shown(el.dataset.q) ? 'Hide this' : 'Show this') : el.dataset.hand ? (el.dataset.hand[0] === 'h' ? 'The hour hand' : 'The minute hand') : el.dataset.num ? 'Number ' + el.dataset.num : 'The clock face',
    part(ctx, el) { const h = el.closest && el.closest('.wyt [data-hand]'); return h ? h.dataset.hand : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^[hm][01]$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a number: the picked hand goes there (the minute hand when no hand is picked)
    toNum(ctx, i, k, hour) {
      const s = ctx.s, t = s.ts[i];
      if (hour) { const pm = t >= 720 ? 720 : 0; this.setT(s, i, pm + (k % 12) * 60 + t % 60); }
      else this.setT(s, i, Math.floor(t / 60) * 60 + (k % 12) * 5);
      if (s.ts[i] === t) return false;
    },
    // a tap acts at once (no pop-up): a "?" shows (or hides); a hand is picked; a number takes the picked hand; a clock is picked
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const q = el.closest && el.closest('[data-q]');
      if (q) { const k = q.dataset.q, on = ctx.shown(k); ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; }); return; }
      const h = el.closest && el.closest('[data-hand]'), n = el.closest && el.closest('[data-num]'), f = el.closest && el.closest('[data-clock]');
      if (h) { const id = h.dataset.hand; s.cur = +id[1]; ctx.sel = ctx.sel && ctx.sel.hand === id ? null : { hand: id }; return ctx.draw(); }
      if (n) {
        const k = +n.dataset.num, i = +n.dataset.c, ph = ctx.sel && ctx.sel.hand && +ctx.sel.hand[1] === i ? ctx.sel.hand : null;
        s.cur = i; const r = ctx.act(() => this.toNum(ctx, i, k, ph && ph[0] === 'h'));
        if (ph) ctx.sel = { hand: ph };
        return r;
      }
      if (f) { const i = +f.dataset.clock; s.cur = i; ctx.sel = s.ts.length > 1 ? { face: i } : null; return ctx.draw(); }
    },
    angle(ctx, i, p) { const [cx, cy] = gl(ctx).C[i]; return (Math.atan2(p[0] - cx, cy - p[1]) * 180 / Math.PI + 360) % 360; },
    turn(ctx, id, p) {        // a hand dragged to the point p: the new time (minute hand: 1 minute steps, crossing 12 moves the hour)
      const s = ctx.s, i = +id[1], t = s.ts[i], a = this.angle(ctx, i, p);
      if (id[0] === 'm') { const m = Math.round(a / 6) % 60, old = t % 60; let h = Math.floor(t / 60); if (old > 45 && m < 15) h++; else if (old < 15 && m > 45) h--; return ((h * 60 + m) % DAY + DAY) % DAY; }
      const half = t >= 720 ? 720 : 0; return half + (Math.round(a * 2 / 5) * 5) % 720;
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const h = el.closest && el.closest('[data-hand]'); return h ? { id: h.dataset.hand } : null; },
        over: (ref, p) => { const s = ctx.s, i = +ref.id[1]; if (!ref.saved) { ctx.save(); ref.saved = true; } s.cur = i; this.setT(s, i, this.turn(ctx, ref.id, p)); ctx.sel = { hand: ref.id }; ctx.draw(); return { text: ctx.shown('d' + i) ? clockTxt(s.ts[i], s.ap) : 'Let go here', go: true }; },
        drop: (ref, p) => { const i = +ref.id[1]; if (!ref.saved) ctx.save(); this.setT(ctx.s, i, this.turn(ctx, ref.id, p)); ctx.sel = null; ctx.draw(); },
        noRing: () => true,
      });
    },
    handC(ctx, id, f = 0.4) { const s = ctx.s, G = gl(ctx), i = +id[1], [cx, cy, r] = G.C[i], t = s.ts[i], a = (id[0] === 'h' ? ((t / 60) % 12) * 30 : (t % 60) * 6) * Math.PI / 180; return P2S(ctx, cx + Math.sin(a) * r * f, cy - Math.cos(a) * r * f); },
    numC(ctx, k, i = 0) { const [cx, cy, r] = gl(ctx).C[i], a = k * Math.PI / 6; return P2S(ctx, cx + Math.sin(a) * r * 0.8, cy - Math.cos(a) * r * 0.8); },
    help: [
      { demo: 'drag', say: 'Drag the long red hand. The short blue hand moves too.', show: ctx => { const [cx, cy, r] = gl(ctx).C[0]; return { pts: [def.handC(ctx, 'm0', 0.55), P2S(ctx, cx + r * 0.55, cy), P2S(ctx, cx, cy + r * 0.55)] }; } },
      { demo: 'tap', say: 'Tap a number: the long hand goes there. Tap the short hand first to move it instead.', show: ctx => ({ tap: true, pts: [def.numC(ctx, 3)] }) },
      { demo: 'step', say: 'Use Hour and Minutes − and + under the picture to change the time.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="m"][data-cd="1"]')] }) },
      { demo: 'field', say: 'Tap the ? under the clock to see the time.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-q="d0"]') || elC(ctx, '.wy-f [data-k="d0"]')] }) },
    ],
    tips: ['Ask "Where is the short hand? Where is the long hand?" before showing the digital time.',
      'Hide the hands (in the gear) to ask students to show a time; tap Show the hands to check.',
      'Add an end clock (in the gear) for the time between: the hops on the time line count the hours and minutes.',
      'Color the hands with the magic pen when students mix them up: hour hand blue, minute hand red.'],
    coach: [
      { at: ctx => { const p = def.handC(ctx, 'm0', 0.5); return p && { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Drag the long hand to change the time.', side: 'right' },
      { at: ctx => { const p = def.numC(ctx, 3); return p && { left: p[0] - 26, top: p[1] - 26, right: p[0] + 26, bottom: p[1] + 26, width: 52, height: 52 }; }, say: 'Tap a number to put the long hand on it.', side: 'right' },
      HELPBTN],
    geo, parseTime, clockTxt, span,
  };
  TK.define(def);
})();
