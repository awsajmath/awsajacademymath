/* Kit tool: fingers (Fingers on two hands, 0 to 10). Key and set-up keys as before: { k: 'fingers', n: 0-10, hide: true (the number is ?),
   flash: seconds }. Fingers count across the screen: left hand little finger ... thumb, then right hand thumb ... little finger.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a finger = up / down at once (a real finger move: nothing is
   lost; TOOL_DESIGN 2.4); tap a palm = that whole hand up (or down). Under the picture: Fingers − / + (1 less / 1 more, in
   counting order; a "?" when hidden), Flash (the hands show for a few seconds, then hide). Behind the gear:
   "5 and 2" On | Off (the note under the picture), Flash seconds − / +, Hide how many / Show how many, Every finger up, Every finger down.
   Show steps: count the fingers (a number on each), a full hand is 5, then count on. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W2 = window.AwsajW2; if (!TK || !W2) return;
  const { clamp, int, num, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  // the view is tight round the two hands (no empty band over the fingers): the hands draw as big as the room allows
  const X0 = 34, Y0 = 86, W = 642, H = 346, RX = 370;
  const N = s => s.up.filter(Boolean).length;
  const setN = (s, n) => { n = clamp(n, 0, 10); s.up = s.up.map((x, i) => i < n); };
  const F = [[28, 104, 38], [74, 132, 42], [122, 146, 42], [170, 132, 42]];
  // the count numbers (Show steps): the first s.cnt fingers that are up, in counting order
  const cntOf = (s, k) => { if (!s.cnt || !s.up[k]) return 0; const n = s.up.slice(0, k + 1).filter(Boolean).length; return n <= s.cnt ? n : 0; };
  const badge = (x, y, n, rot) => `<g pointer-events="none"${rot ? ` transform="rotate(${rot} ${x} ${y})"` : ''}><circle cx="${x}" cy="${y}" r="20" fill="#1f2a37"/><text x="${x}" y="${y + 1}" font-size="26" font-weight="700" fill="#fff" text-anchor="middle" dominant-baseline="middle">${n}</text></g>`;
  function hand(ctx, ox, mirror, base) {
    const s = ctx.s, px = x => mirror ? ox + 300 - x : ox + x, order = mirror ? [4, 3, 2, 1, 0] : [0, 1, 2, 3, 4];
    let g = `<rect class="fg-palm" data-hand="${mirror ? 1 : 0}" x="${px(mirror ? 206 : 6)}" y="230" width="200" height="190" rx="54"/>`;
    order.forEach((fi, pos) => {
      const k = base + pos, on = s.up[k], c = s.col[k], st = c ? ` style="fill:${c}"` : '', cn = cntOf(s, k);
      if (fi < 4) {
        const [cx, h, w] = F[fi], x = px(cx + 6) - w / 2, HH = on ? h : 34, y = 250 - HH;
        g += `<g class="fg-finger" data-f="${k}"><rect class="w2-hit" x="${x - 8}" y="${Math.min(y - 10, 250 - 56)}" width="${w + 16}" height="${Math.max(HH + 40, 66)}" rx="18"/>` +
          `<rect class="fg-f ${on ? 'up' : 'dn'}" x="${x}" y="${y}" width="${w}" height="${HH + 30}" rx="${w / 2}"${st}/>` + (on ? `<path class="fg-crease" d="M${x + 9} ${y + 22} q${w / 2 - 9} -10 ${w - 18} 0"/>` : '') + (cn ? badge(x + w / 2, y + 44, cn) : '') + '</g>';
      } else if (on) {
        const a = mirror ? 38 : -38, tr = `rotate(${a} ${px(196)} 330)`, bx = mirror ? ox + 300 - 214 - 56 : ox + 204;
        g += `<g class="fg-finger" data-f="${k}" transform="${tr}"><rect class="w2-hit" x="${bx - 8}" y="246" width="66" height="114" rx="20"/><rect class="fg-f up" x="${bx}" y="250" width="50" height="104" rx="25"${st}/>${cn ? badge(bx + 25, 284, cn, -a) : ''}</g>`;
      } else {
        const bx = mirror ? ox + 100 : ox + 80;
        g += `<g class="fg-finger" data-f="${k}"><rect class="w2-hit" x="${bx - 4}" y="280" width="128" height="64" rx="24"/><rect class="fg-f dn" x="${bx}" y="292" width="120" height="48" rx="24"${st}/></g>`;
      }
    });
    return g;
  }
  const def = {
    key: 'fingers', title: 'Fingers', icon: '✋', place: 'tab', kit: 'Counting', headH: 0, winId: 'p-fingers',
    winW: (ctx, AW) => Math.min(AW * 0.5, 640),
    init(cfg) { const s = { up: new Array(10).fill(false), five: true, flash: clamp(num(cfg.flash, 2), 0.5, 10), cnt: 0 }; setN(s, int(cfg.n, 3)); s.rev = cfg.hide ? {} : { n: true }; return s; },
    fix(ctx) { if (!Array.isArray(ctx.s.up)) ctx.s.up = new Array(10).fill(false); ctx.s.cnt = ctx.s.cnt || 0; },
    // how many is the Fingers − / + value (a "?" until shown): no readings row, so the picture keeps its room
    read: () => [],
    note(ctx) { const s = ctx.s, n = N(s), l = s.up.slice(0, 5).filter(Boolean).length; return s.five && ctx.shown('n') && n > 5 && l === 5 ? `<span class="w2-big">5 and ${n - 5}</span>` : ''; },
    controls(ctx) {
      const s = ctx.s, n = N(s), on = ctx.shown('n');
      const set = d => () => { const m = n + d; if (m < 0 || m > 10) { ctx.toast(m < 0 ? 'Every finger is down' : 'Every finger is up'); return false; } s.cnt = 0; setN(s, m); };
      return [
        { t: 'step', k: 'n', label: 'Fingers', val: n, html: on ? String(n) : '?', min: 0, max: 10, inc: set(1), dec: set(-1) },
        { t: 'btn', k: 'flash', label: `Flash: show the hands for ${s.flash} seconds`, html: 'Flash', ic: 'eye', noUndo: true, run: () => this.flash(ctx) },
        { t: 'seg', k: 'five', label: 'Say "5 and 2"', val: s.five ? 1 : 0, opt: true, opts: [[1, 'On'], [0, 'Off']], pick: v => { s.five = !!+v; } },
        { t: 'step', k: 'fl', label: 'Flash seconds', val: s.flash, min: 1, max: 10, opt: true, inc: () => { s.flash = clamp(Math.floor(s.flash) + 1, 1, 10); }, dec: () => { s.flash = clamp(Math.ceil(s.flash) - 1, 1, 10); } },
        on ? { t: 'btn', k: 'hide', label: 'Hide how many (?)', ic: 'eyeoff', opt: true, run: () => { s.rev.n = false; s.all = false; } }
          : { t: 'btn', k: 'hide', label: 'Show how many', ic: 'eye', opt: true, run: () => { s.rev.n = true; } },
        { t: 'btn', k: 'up', label: 'Every finger up', ic: 'plus', opt: true, dis: n === 10, why: 'Every finger is up', run: () => { s.cnt = 0; setN(s, 10); } },
        { t: 'btn', k: 'dn', label: 'Every finger down', ic: 'minus', opt: true, dis: n === 0, why: 'Every finger is down', run: () => { s.cnt = 0; setN(s, 0); } },
      ];
    },
    // what the model shows (tools_touch_test): how many (when shown), the "5 and 2" note, the count numbers on the fingers
    shows(ctx) {
      const s = ctx.s, n = N(s), out = []; if (ctx.cov) return out;
      if (ctx.shown('n')) { out.push(String(n)); const l = s.up.slice(0, 5).filter(Boolean).length; if (s.five && n > 5 && l === 5) out.push(`5 and ${n - 5}`); }
      for (let k = 0; k < 10; k++) { const c = cntOf(s, k); if (c) out.push(String(c)); }
      return out;
    },
    // how many fingers is the problem's answer (not a number it gives): it is a "?" until shown
    hideAnswer(cfg, A) { const n = int(cfg.n, 3); if (A.hit(n)) cfg.hide = true; return cfg; },
    // Show steps: a number on each finger as it is counted; a full hand is 5, then count on
    steps(ctx) {
      const s = ctx.s, n = N(s), l = s.up.slice(0, 5).filter(Boolean).length, seq = (a, b) => Array.from({ length: b - a + 1 }, (_, i) => a + i).join(', ');
      const last = { say: n > 5 && l === 5 ? `5 and ${n - 5} make ${n}: ${n} fingers` : `${n} ${n === 1 ? 'finger' : 'fingers'}`, run: S => { S.cnt = n; S.rev.n = true; } };
      if (!n) return [{ say: 'Every finger is down: 0 fingers', run: S => { S.rev.n = true; } }];
      if (n <= 5 || l === 0 || l === n) return [{ say: `Count each finger: ${seq(1, n)}`, run: S => { S.cnt = n; } }, last];
      return [{ say: l === 5 ? 'One full hand is 5' : `Count the first hand: ${seq(1, l)}`, run: S => { S.cnt = l; } },
        { say: `Count on: ${seq(l + 1, n)}`, run: S => { S.cnt = n; } }, last];
    },
    summary: ctx => { const s = ctx.s; return { n: N(s), up: s.up.map(x => x ? 1 : 0).join(''), covered: !!ctx.cov, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { v } = ctx;
      let g = hand(ctx, 40, false, 0) + hand(ctx, RX, true, 5);
      if (ctx.cov) g += `<g data-cover="1"><rect class="w2-cover" x="${X0 + 6}" y="${Y0 + 6}" width="${W - 12}" height="${H - 12}" rx="24"/><text class="w2-cover-t" x="${X0 + W / 2}" y="240" font-size="42" text-anchor="middle" dominant-baseline="middle">How many fingers?</text><text class="w2-cover-t" x="${X0 + W / 2}" y="300" font-size="26" text-anchor="middle" dominant-baseline="middle">Tap to see them again</text></g>`;
      v.box.innerHTML = `<svg viewBox="${X0} ${Y0} ${W} ${H}" xmlns="${NS}" role="img" aria-label="Two hands">${g}</svg>`;
      size(ctx, W, H);
    },
    flash(ctx) { clearTimeout(ctx._fl); ctx.cov = false; ctx.draw(); ctx._fl = setTimeout(() => { if (!ctx.root.isConnected) return; ctx.cov = true; ctx.draw(); }, ctx.s.flash * 1000); ctx.toast(`Look! The hands hide in ${ctx.s.flash} seconds`); },
    onReset(ctx) { ctx.cov = false; clearTimeout(ctx._fl); },
    parts: '[data-f], [data-hand]',
    partLabel: (ctx, el) => el.dataset.hand ? (el.dataset.hand === '0' ? 'The left hand' : 'The right hand') : `Finger ${+el.dataset.f + 1}, ${ctx.s.up[+el.dataset.f] ? 'up' : 'down'}`,
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-f]'); return c ? 'f' + c.dataset.f : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const i = +id.slice(1); if (!(i >= 0 && i < 10)) return; if (c) ctx.s.col[i] = c; else delete ctx.s.col[i]; },
    // a tap acts at once (no pop-up): a finger goes up or down; a palm puts that whole hand up (or down when it is all up)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      if (ctx.cov) { ctx.cov = false; clearTimeout(ctx._fl); return ctx.draw(); }
      const f = el.closest && el.closest('[data-f]'), h = el.closest && el.closest('[data-hand]');
      if (f) { const k = +f.dataset.f; return ctx.act(() => { s.up[k] = !s.up[k]; s.cnt = 0; }); }
      if (h) { const ks = [0, 1, 2, 3, 4].map(i => +h.dataset.hand * 5 + i), all = ks.every(k => s.up[k]); return ctx.act(() => { ks.forEach(k => { s.up[k] = !all; }); s.cnt = 0; }); }
    },
    mount(ctx) { window.AwsajW1.gestures(ctx, { noRing: () => true }); },
    fingerC(ctx, k) { const el = ctx.v.box.querySelector(`[data-f="${k}"] .fg-f`); if (!el) return null; const r = el.getBoundingClientRect(); return [r.left + r.width / 2, r.top + Math.min(r.height / 2, 30)]; },
    help: [
      { demo: 'tap', say: 'Tap a finger to put it up or down.', show: ctx => ({ tap: true, pts: [def.fingerC(ctx, 3)] }) },
      { demo: 'step', say: 'Use Fingers − and + under the hands for 1 less or 1 more finger.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="n"][data-cd="1"]')] }) },
      { demo: 'tap', say: 'Tap a palm to put that whole hand up or down.', show: ctx => ({ tap: true, pts: [P2S(ctx, 140, 380)] }) },
      { demo: 'tap', say: 'Tap Flash: the hands show, then hide. How many fingers?', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="flash"]')] }) },
    ],
    tips: ['Flash the hands and ask "How many fingers? How did you know so fast?"',
      'A full hand is 5: "5 and 2 make 7". The note under the hands says it.',
      'Ask "How many fingers are down?" to talk about bonds to 10.'],
    coach: [
      { at: ctx => { const el = ctx.v.box.querySelector('[data-f="3"] .fg-f'); return el && el.getBoundingClientRect(); }, say: 'Tap a finger to put it up or down.', side: 'right' },
      { at: ctx => R2S(ctx, 46, 230, 200, 190), say: 'Tap a palm for the whole hand.', side: 'right' },
      HELPBTN],
    N, setN,
  };
  TK.define(def);
})();
