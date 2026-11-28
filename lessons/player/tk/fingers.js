/* Kit tool: fingers (Fingers on two hands, 0 to 10). Key and set-up keys as before: { k: 'fingers', n: 0-10, hide: true (the number is ?),
   flash: seconds }. Fingers count across the screen: left hand little finger ... thumb, then right hand thumb ... little finger.
   Gestures: tap a finger = up / down at once (a real finger move: nothing is lost; TOOL_DESIGN 2.4); tap a hand -> bubble
   (flash, show "5 and 2", all up / all down, colour); − / + at the top (1 less / 1 more, in counting order). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W2 = window.AwsajW2; if (!TK || !W2) return;
  const { clamp, int, num, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const W = 840, H = 450;
  const N = s => s.up.filter(Boolean).length;
  const setN = (s, n) => { n = clamp(n, 0, 10); s.up = s.up.map((x, i) => i < n); };
  const F = [[28, 104, 38], [74, 132, 42], [122, 146, 42], [170, 132, 42]];
  function hand(ctx, ox, mirror, base) {
    const s = ctx.s, px = x => mirror ? ox + 300 - x : ox + x, order = mirror ? [4, 3, 2, 1, 0] : [0, 1, 2, 3, 4], sel = ctx.sel || {};
    let g = `<rect class="fg-palm${sel.hand === (mirror ? 1 : 0) ? ' hi' : ''}" data-hand="${mirror ? 1 : 0}" x="${px(mirror ? 206 : 6)}" y="230" width="200" height="190" rx="54"${sel.hand === (mirror ? 1 : 0) ? ' style="stroke:var(--accent);stroke-width:6"' : ''}/>`;
    order.forEach((fi, pos) => {
      const k = base + pos, on = s.up[k], c = s.col[k], st = c ? ` style="fill:${c}"` : '';
      if (fi < 4) {
        const [cx, h, w] = F[fi], x = px(cx + 6) - w / 2, HH = on ? h : 34, y = 250 - HH;
        g += `<g class="fg-finger" data-f="${k}"><rect class="w2-hit" x="${x - 8}" y="${Math.min(y - 10, 250 - 56)}" width="${w + 16}" height="${Math.max(HH + 40, 66)}" rx="18"/>` +
          `<rect class="fg-f ${on ? 'up' : 'dn'}" x="${x}" y="${y}" width="${w}" height="${HH + 30}" rx="${w / 2}"${st}/>` + (on ? `<path class="fg-crease" d="M${x + 9} ${y + 22} q${w / 2 - 9} -10 ${w - 18} 0"/>` : '') + '</g>';
      } else if (on) {
        const tr = `rotate(${mirror ? 38 : -38} ${px(196)} 330)`, bx = mirror ? ox + 300 - 214 - 56 : ox + 204;
        g += `<g class="fg-finger" data-f="${k}" transform="${tr}"><rect class="w2-hit" x="${bx - 8}" y="246" width="66" height="114" rx="20"/><rect class="fg-f up" x="${bx}" y="250" width="50" height="104" rx="25"${st}/></g>`;
      } else {
        const bx = mirror ? ox + 100 : ox + 80;
        g += `<g class="fg-finger" data-f="${k}"><rect class="w2-hit" x="${bx - 4}" y="280" width="128" height="64" rx="24"/><rect class="fg-f dn" x="${bx}" y="292" width="120" height="48" rx="24"${st}/></g>`;
      }
    });
    return g;
  }
  const def = {
    key: 'fingers', title: 'Fingers', icon: '✋', place: 'tab', kit: 'Counting', headH: 70, winId: 'p-fingers',
    winW: (ctx, AW) => Math.min(AW * 0.5, 640),
    init(cfg) { const s = { up: new Array(10).fill(false), five: true, flash: clamp(num(cfg.flash, 2), 0.5, 10) }; setN(s, int(cfg.n, 3)); s.rev = cfg.hide ? {} : { n: true }; return s; },
    fix(ctx) { if (!Array.isArray(ctx.s.up)) ctx.s.up = new Array(10).fill(false); },
    read(ctx) { return [{ k: 'n', label: 'How many fingers?', val: String(N(ctx.s)), big: true }]; },
    edit: { n: ctx => ({ title: 'How many fingers? (0 to 10)', value: N(ctx.s), ok: v => Number.isInteger(v) && v >= 0 && v <= 10 ? setN(ctx.s, v) : false }) },
    note(ctx) { const s = ctx.s, n = N(s), l = s.up.slice(0, 5).filter(Boolean).length; return s.five && ctx.shown('n') && n > 5 && l === 5 ? `<span class="w2-big">5 and ${n - 5}</span>` : ''; },
    summary: ctx => { const s = ctx.s; return { n: N(s), up: s.up.map(x => x ? 1 : 0).join(''), covered: !!ctx.cov, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { v } = ctx;
      let g = hand(ctx, 40, false, 0) + hand(ctx, 500, true, 5);
      if (ctx.cov) g += `<g data-cover="1"><rect class="w2-cover" x="20" y="20" width="800" height="420" rx="24"/><text class="w2-cover-t" x="420" y="210" font-size="46" text-anchor="middle" dominant-baseline="middle">How many fingers?</text><text class="w2-cover-t" x="420" y="270" font-size="24" text-anchor="middle" dominant-baseline="middle">Tap to see them again</text></g>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Two hands">${g}</svg>`;
      size(ctx, W, H);
      W2.stepHead(ctx, 'Fingers', '1 less finger', '1 more finger');
    },
    flash(ctx) { clearTimeout(ctx._fl); ctx.cov = false; ctx.draw(); ctx._fl = setTimeout(() => { if (!ctx.root.isConnected) return; ctx.cov = true; ctx.draw(); }, ctx.s.flash * 1000); ctx.toast(`Look! The hands hide in ${ctx.s.flash} seconds`); },
    onReset(ctx) { ctx.cov = false; clearTimeout(ctx._fl); },
    parts: '[data-f], [data-hand]',
    partLabel: (ctx, el) => el.dataset.hand ? (el.dataset.hand === '0' ? 'The left hand' : 'The right hand') : `Finger ${+el.dataset.f + 1}, ${ctx.s.up[+el.dataset.f] ? 'up' : 'down'}`,
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-f]'); return c ? 'f' + c.dataset.f : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const i = +id.slice(1); if (!(i >= 0 && i < 10)) return; if (c) ctx.s.col[i] = c; else delete ctx.s.col[i]; },
    handActs(ctx, h) {
      const s = ctx.s, ks = [0, 1, 2, 3, 4].map(i => h * 5 + i), allUp = ks.every(k => s.up[k]); ctx.sel = { hand: h };
      return { title: h ? 'The right hand' : 'The left hand', acts: [
        { id: 'flash', ic: 'eye', label: 'Flash', hint: `Shows the hands for ${s.flash} seconds`, pri: true, close: true, run: () => { setTimeout(() => this.flash(ctx), 0); return false; } },
        { id: 'five', ic: 'split', label: s.five ? 'Hide "5 and 2"' : 'Show "5 and 2"', hint: 'Under the header, when the first hand is full', run: () => { s.five = !s.five; } },
        { id: 'all', ic: allUp ? 'minus' : 'plus', label: allUp ? 'Put this hand down' : 'Put this hand up', hint: 'Or tap each finger', run: () => { ks.forEach(k => { s.up[k] = !allUp; }); } },
        W2.colAct(() => s.col[ks[0]] || null, c => ks.forEach(k => this.setCol(ctx, 'f' + k, c)), 'Colour the fingers of this hand')] };
    },
    tap(ctx, el, at) {
      TK.closePops(); const s = ctx.s;
      if (ctx.cov) { ctx.cov = false; clearTimeout(ctx._fl); return ctx.draw(); }
      const f = el.closest && el.closest('[data-f]'), h = el.closest && el.closest('[data-hand]');
      if (f) { const k = +f.dataset.f; return ctx.act(() => { s.up[k] = !s.up[k]; }); }      // a finger: up / down at once
      if (h) { const i = +h.dataset.hand; ctx.sel = { hand: i }; ctx.draw(); return ctx.bubble(at, () => this.handActs(ctx, i)); }
    },
    mount(ctx) {
      const { v } = ctx;
      v.head.addEventListener('click', e => { const b = e.target.closest('[data-d]'); if (!b) return; ctx.act(() => { const s = ctx.s, n = N(s) + +b.dataset.d; if (n < 0 || n > 10) { ctx.toast(n < 0 ? 'Every finger is down' : 'Every finger is up'); return false; } setN(s, n); }); });
      window.AwsajW1.gestures(ctx, { noRing: () => true });
    },
    fingerC(ctx, k) { const el = ctx.v.box.querySelector(`[data-f="${k}"] .fg-f`); if (!el) return null; const r = el.getBoundingClientRect(); return [r.left + r.width / 2, r.top + Math.min(r.height / 2, 30)]; },
    help: [
      { demo: 'tap', say: 'Tap a finger to put it up or down.', show: ctx => ({ tap: true, pts: [def.fingerC(ctx, 3)] }) },
      { demo: 'step', say: 'Tap + or − at the top for 1 more or 1 less finger.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-head .wy-step[data-d="1"]')] }) },
      { demo: 'tap', say: 'Tap a hand to flash the fingers, then say how many.', show: ctx => ({ tap: true, pts: [P2S(ctx, 140, 380)] }) },
      { demo: 'field', say: 'Tap the ? to see how many fingers.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]')] }) },
    ],
    tips: ['Flash the hands (tap a hand) and ask "How many fingers? How did you know so fast?"',
      'A full hand is 5: "5 and 2 make 7". The note under the header says it.',
      'Ask "How many fingers are down?" to talk about bonds to 10.'],
    coach: [
      { at: ctx => { const el = ctx.v.box.querySelector('[data-f="3"] .fg-f'); return el && el.getBoundingClientRect(); }, say: 'Tap a finger to put it up or down.', side: 'right' },
      { at: ctx => R2S(ctx, 46, 230, 200, 190), say: 'Tap a hand to flash it.', side: 'right' },
      HELPBTN],
    N, setN,
  };
  TK.define(def);
})();
