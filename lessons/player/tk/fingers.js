/* Kit tool: fingers (Fingers on two hands, 0 to 10). Key and set-up keys as before: { k: 'fingers', n: 0-10, hide: true (the number is ?),
   flash: seconds }. The hands are OUR counting hands, drawn only by HANDS.hand(n, {tone, side}) from tk/hands.js (a copy of
   handoff/mockups/hands/hands.js, the source of truth; never draw hands any other way). Palm toward you, as a child holds up
   their own hands: the left hand (side 'L') on the left, the right hand (side 'R') on the right. Each hand shows a fixed pose,
   0 to 5 fingers up (1 index, 2 adds middle, 3 adds ring, 4 adds little, 5 open hand), so the count fills the left hand first,
   then the right hand. Both hands are one child's hands, so they share one skin tone (Skin, behind the gear; brown by default).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a hand = 1 more finger on that hand (after 5 it goes back to
   a fist, 0). Under the picture: Fingers − / + (1 less / 1 more, in counting order; a "?" when hidden), Flash (the hands show
   for a few seconds, then hide). Behind the gear: "5 and 2" On | Off (the note under the picture), Skin Light | Brown |
   Dark brown, Flash seconds − / +, Hide how many / Show how many, Every finger up, Every finger down.
   Show steps: a number on each raised finger, counting on: the left hand 1, 2, 3 ... (a full hand is 5), then the right hand 6, 7 ...
   State: s.up (10 true / false, left hand index ... thumb, then right hand index ... thumb; kept as a run from each hand's index). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W2 = window.AwsajW2, HANDS = window.HANDS; if (!TK || !W2 || !HANDS) return;
  const { clamp, int, num, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  // the view is just the two hands (each 120 x 160, as hands.js draws them) with a small gap: they draw as big as the room allows
  const HW = 120, HH = 160, GAP = 14, W = HW * 2 + GAP, H = HH, HX = [0, HW + GAP];
  const N = s => s.up.filter(Boolean).length;
  const cntH = (s, h) => s.up.slice(h * 5, h * 5 + 5).filter(Boolean).length;
  const setH = (s, h, c) => { for (let i = 0; i < 5; i++) s.up[h * 5 + i] = i < c; };
  const setN = (s, n) => { n = clamp(n, 0, 10); setH(s, 0, Math.min(n, 5)); setH(s, 1, Math.max(0, n - 5)); };
  const TONES = [['light', 'Light'], ['brown', 'Brown'], ['dark', 'Dark brown']];
  // where each raised finger's pad is in a left hand (side 'L') drawn by hands.js, for poses 1 to 5, in counting order
  // (index, middle, ring, little, thumb); a right hand is its mirror image. Used only to place the Show steps numbers.
  const TIP = { 1: [[39.7, 22.1]], 2: [[34, 22.7], [59.5, 16.4]], 3: [[32.1, 23.8], [58.1, 16.3], [82.6, 23.2]],
    4: [[26.2, 24], [51.2, 16.4], [75.1, 22.7], [94, 37.9]], 5: [[32, 24.5], [58.6, 16.4], [84.1, 23], [104, 38.9], [14, 67]] };
  // the count numbers (Show steps): the first s.cnt fingers that are up, in counting order
  const cntOf = (s, k) => { if (!s.cnt || !s.up[k]) return 0; const n = s.up.slice(0, k + 1).filter(Boolean).length; return n <= s.cnt ? n : 0; };
  const badge = (x, y, n) => `<g data-fn="${n}" pointer-events="none"><circle cx="${x}" cy="${y}" r="9" fill="#1f2a37" stroke="#fff" stroke-width="1.5"/><text x="${x}" y="${y + 0.5}" font-size="11" font-weight="700" fill="#fff" text-anchor="middle" dominant-baseline="middle">${n}</text></g>`;
  function hand(ctx, h) {
    const s = ctx.s, c = cntH(s, h), x0 = HX[h], side = h ? 'R' : 'L';
    let g = `<g class="fg-hand" data-hand="${h}"><rect class="w2-hit" x="${x0}" y="0" width="${HW}" height="${HH}" rx="12"/>` +
      HANDS.hand(c, { tone: s.tone, side, attrs: `x="${x0}" y="0" width="${HW}" height="${HH}" pointer-events="none"` });
    (TIP[c] || []).forEach(([tx, ty], i) => { const n = cntOf(s, h * 5 + i); if (n) g += badge(x0 + (h ? HW - tx : tx), ty + 3, n); });
    return g + '</g>';
  }
  const handName = h => h ? 'The right hand' : 'The left hand';
  const def = {
    key: 'fingers', title: 'Fingers', icon: '✋', place: 'tab', kit: 'Counting', headH: 0, winId: 'p-fingers',
    winW: (ctx, AW) => Math.min(AW * 0.5, 640),
    init(cfg) { const s = { up: new Array(10).fill(false), five: true, tone: 'brown', flash: clamp(num(cfg.flash, 2), 0.5, 10), cnt: 0 }; setN(s, int(cfg.n, 3)); s.rev = cfg.hide ? {} : { n: true }; return s; },
    // an older saved state: each hand keeps how many fingers it had up, drawn as that hand's pose
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.up)) s.up = new Array(10).fill(false); const a = cntH(s, 0), b = cntH(s, 1); setH(s, 0, a); setH(s, 1, b); s.cnt = s.cnt || 0; if (!HANDS.TONES[s.tone]) s.tone = 'brown'; },
    // how many is the Fingers − / + value (a "?" until shown): no readings row, so the picture keeps its room
    read: () => [],
    note(ctx) { const s = ctx.s, n = N(s), l = cntH(s, 0); return s.five && ctx.shown('n') && n > 5 && l === 5 ? `<span class="w2-big">5 and ${n - 5}</span>` : ''; },
    controls(ctx) {
      const s = ctx.s, n = N(s), on = ctx.shown('n');
      const set = d => () => { const m = n + d; if (m < 0 || m > 10) { ctx.toast(m < 0 ? 'Every finger is down' : 'Every finger is up'); return false; } s.cnt = 0; setN(s, m); };
      return [
        { t: 'step', k: 'n', label: 'Fingers', val: n, html: on ? String(n) : '?', min: 0, max: 10, inc: set(1), dec: set(-1) },
        { t: 'btn', k: 'flash', label: `Flash: show the hands for ${s.flash} seconds`, html: 'Flash', ic: 'eye', noUndo: true, run: () => this.flash(ctx) },
        { t: 'seg', k: 'five', label: 'Say "5 and 2"', val: s.five ? 1 : 0, opt: true, opts: [[1, 'On'], [0, 'Off']], pick: v => { s.five = !!+v; } },
        { t: 'seg', k: 'tone', label: 'Skin', val: s.tone, opt: true, opts: TONES, pick: v => { s.tone = HANDS.TONES[v] ? v : 'brown'; } },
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
      if (ctx.shown('n')) { out.push(String(n)); if (s.five && n > 5 && cntH(s, 0) === 5) out.push(`5 and ${n - 5}`); }
      for (let k = 0; k < 10; k++) { const c = cntOf(s, k); if (c) out.push(String(c)); }
      return out;
    },
    // how many fingers is the problem's answer (not a number it gives): it is a "?" until shown
    hideAnswer(cfg, A) { const n = int(cfg.n, 3); if (A.hit(n)) cfg.hide = true; return cfg; },
    // Show steps: each raised finger lit as it is counted (its number on it), the left hand first; a full left hand is
    // one step (5), then count on with the right hand; the last step is how many
    steps(ctx) {
      const s = ctx.s, n = N(s), l = cntH(s, 0), pl = k => `${k} ${k === 1 ? 'finger' : 'fingers'}`;
      if (!n) return [{ say: 'Both hands are fists: 0 fingers', hi: '[data-hand] > .w2-hit', run: S => { S.rev.n = true; } }];
      const out = []; let k0 = 0;
      if (l === 5 && n > 5) { out.push({ say: 'The left hand is a full hand: 5', hi: '[data-hand="0"] > .w2-hit', run: S => { S.cnt = 5; } }); k0 = 5; }
      for (let k = k0 + 1; k <= n; k++) out.push({ say: k === 1 ? '1 finger' : `${k - 1} + 1 = ${pl(k)}`, hi: `[data-fn="${k}"]`, run: S => { S.cnt = k; } });
      out.push({ say: n > 5 && l === 5 ? `5 and ${n - 5} make ${n}: ${pl(n)}` : `There are ${pl(n)}`, hi: '[data-hand] > .w2-hit', run: S => { S.cnt = n; S.rev.n = true; } });
      return out;
    },
    summary: ctx => { const s = ctx.s; return { n: N(s), up: s.up.map(x => x ? 1 : 0).join(''), left: cntH(s, 0), right: cntH(s, 1), tone: s.tone, covered: !!ctx.cov, ink: s.ink.length }; },
    draw(ctx) {
      const { v } = ctx;
      let g = hand(ctx, 0) + hand(ctx, 1);
      if (ctx.cov) g += `<g data-cover="1"><rect class="w2-cover" x="2" y="2" width="${W - 4}" height="${H - 4}" rx="12"/><text class="w2-cover-t" x="${W / 2}" y="70" font-size="20" text-anchor="middle" dominant-baseline="middle">How many fingers?</text><text class="w2-cover-t" x="${W / 2}" y="98" font-size="12" text-anchor="middle" dominant-baseline="middle">Tap to see them again</text></g>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Two hands: the left hand shows ${cntH(ctx.s, 0)}, the right hand shows ${cntH(ctx.s, 1)}">${g}</svg>`;
      size(ctx, W, H);
    },
    flash(ctx) { clearTimeout(ctx._fl); ctx.cov = false; ctx.draw(); ctx._fl = setTimeout(() => { if (!ctx.root.isConnected) return; ctx.cov = true; ctx.draw(); }, ctx.s.flash * 1000); ctx.toast(`Look! The hands hide in ${ctx.s.flash} seconds`); },
    onReset(ctx) { ctx.cov = false; clearTimeout(ctx._fl); },
    parts: '[data-hand]',
    partLabel: (ctx, el) => { const h = +el.dataset.hand, c = cntH(ctx.s, h); return `${handName(h)}, ${c} ${c === 1 ? 'finger' : 'fingers'} up. Tap for 1 more`; },
    // a tap acts at once (no pop-up): that hand shows 1 more finger; after 5 it goes back to a fist (0)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      if (ctx.cov) { ctx.cov = false; clearTimeout(ctx._fl); return ctx.draw(); }
      const h = el.closest && el.closest('[data-hand]'); if (!h) return;
      const k = +h.dataset.hand, c = (cntH(s, k) + 1) % 6;
      return ctx.act(() => { setH(s, k, c); s.cnt = 0; });
    },
    mount(ctx) { window.AwsajW1.gestures(ctx, { noRing: () => true }); },
    handC: (ctx, h) => P2S(ctx, HX[h] + HW / 2, HH * 0.6),
    help: [
      { demo: 'tap', say: 'Tap a hand for 1 more finger on that hand. After 5 it goes back to a fist.', show: ctx => ({ tap: true, pts: [def.handC(ctx, 0)] }) },
      { demo: 'step', say: 'Use Fingers − and + under the hands for 1 less or 1 more finger. The left hand fills first.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="n"][data-cd="1"]')] }) },
      { demo: 'tap', say: 'Tap Flash: the hands show, then hide. How many fingers?', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="flash"]')] }) },
    ],
    tips: ['Flash the hands and ask "How many fingers? How did you know so fast?"',
      'A full hand is 5: "5 and 2 make 7". The note under the hands says it.',
      'Tap the right hand to show 5 and 1, 5 and 2 ... Ask "How many fingers are down?" to talk about bonds to 10.',
      'Change the skin tone behind the gear (Skin).'],
    coach: [
      { at: ctx => R2S(ctx, HX[0], 0, HW, HH), say: 'Tap a hand for 1 more finger. After 5 it is a fist again.', side: 'right' },
      HELPBTN],
    N, setN,
  };
  TK.define(def);
})();
