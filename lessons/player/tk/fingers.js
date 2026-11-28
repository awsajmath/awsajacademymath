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
  // the hand, drawn in its own 300 x 450 frame with the thumb on the right (the right hand is the same hand mirrored).
  // Fingers: [centre x, top y when up, width at the base, tilt]; up fingers sit behind the palm, curled ones fold over
  // its top edge. Each finger is tapered with a rounded tip, a nail, two joint creases and a soft highlight.
  const F = [[58, 100, 37, -10], [102, 58, 42, -3], [148, 40, 44, 1], [194, 62, 42, 7]];
  const PALM = 'M46 220 C29 220 24 238 25 258 L29 322 C33 372 50 400 72 416 L190 416 C203 403 212 386 220 364 C236 342 248 312 246 286 C244 258 238 226 212 220 Z';
  const fing = (cx, top, w, bot) => { const t = w * 0.88, r = t / 2; return `M${cx - w / 2} ${bot} L${cx - t / 2} ${top + r} A${r} ${r} 0 0 1 ${cx + t / 2} ${top + r} L${cx + w / 2} ${bot} Z`; };
  function hand(ctx, ox, mirror, base) {
    const s = ctx.s, sel = ctx.sel || {}, hi = sel.hand === (mirror ? 1 : 0), back = [], front = [];
    const st = k => s.col[k] ? ` style="fill:${s.col[k]}"` : '';
    for (let fi = 0; fi < 5; fi++) {
      const k = base + (mirror ? 4 - fi : fi), on = s.up[k];
      if (fi < 4) {
        const [cx, top, w, t] = F[fi], x = cx - w / 2;
        if (on) {
          const bot = 266, h = bot - top, c1 = top + h * 0.40, c2 = top + h * 0.66;
          back.push(`<g class="fg-finger" data-f="${k}" transform="rotate(${t} ${cx} 250)"><rect class="w2-hit" x="${x - 6}" y="${top - 8}" width="${w + 12}" height="${h - 24}" rx="18"/>` +
            `<path class="fg-f up" d="${fing(cx, top, w, bot)}"${st(k)}/>` +
            `<rect class="fg-shine" x="${cx - w * 0.3}" y="${top + w * 0.7}" width="${w * 0.15}" height="${h * 0.5}" rx="${w * 0.075}"/>` +
            `<path class="fg-nail" d="M${cx - w * 0.25} ${top + w * 0.62} L${cx - w * 0.25} ${top + w * 0.36} A${w * 0.25} ${w * 0.25} 0 0 1 ${cx + w * 0.25} ${top + w * 0.36} L${cx + w * 0.25} ${top + w * 0.62} Q${cx} ${top + w * 0.72} ${cx - w * 0.25} ${top + w * 0.62} Z"/>` +
            `<path class="fg-crease" d="M${cx - w * 0.28} ${c1} q${w * 0.28} 5 ${w * 0.56} 0M${cx - w * 0.3} ${c2} q${w * 0.3} 6 ${w * 0.6} 0"/></g>`);
        } else {
          // curled: the first bone folds forward over the palm, the knuckle on top, the middle joint as a crease
          front.push(`<g class="fg-finger" data-f="${k}"><rect class="w2-hit" x="${x - 4}" y="184" width="${w + 8}" height="84" rx="18"/>` +
            `<rect class="fg-f dn" x="${x + 1}" y="192" width="${w - 2}" height="70" rx="${(w - 2) / 2}"${st(k)}/>` +
            `<rect class="fg-shine" x="${x + w * 0.18}" y="200" width="${w * 0.14}" height="24" rx="${w * 0.07}"/>` +
            `<path class="fg-crease" d="M${x + 7} 232 q${w / 2 - 7} 7 ${w - 14} 0"/></g>`);
        }
      } else if (on) {
        // the thumb grows out of the palm's thumb mound (its base is hidden under the palm)
        back.push(`<g class="fg-finger" data-f="${k}" transform="rotate(36 214 326)"><rect class="w2-hit" x="184" y="190" width="62" height="130" rx="22"/>` +
          `<path class="fg-f up" d="${fing(214, 196, 54, 350)}"${st(k)}/><rect class="fg-shine" x="198" y="238" width="8" height="70" rx="4"/>` +
          `<path class="fg-nail" d="M202 238 L202 218 A12 12 0 0 1 226 218 L226 238 Q214 244 202 238 Z"/>` +
          `<path class="fg-crease" d="M199 280 q15 7 30 0"/></g>`);
      } else {
        // folded across the palm: tip and nail on the left, the root tucked into the thumb mound on the right
        front.push(`<g class="fg-finger" data-f="${k}"><rect class="w2-hit" x="96" y="286" width="150" height="70" rx="28"/>` +
          `<path class="fg-f dn" d="M232 292 C206 296 160 298 122 300 C108 301 102 311 102 321 C102 332 109 340 122 340 C160 340 200 340 228 336 C240 332 242 298 232 292 Z"${st(k)}/>` +
          `<path class="fg-nail" d="M110 310 L126 309 A12 12 0 0 1 126 333 L110 334 Q105 322 110 310 Z"/>` +
          `<rect class="fg-shine" x="140" y="306" width="60" height="6" rx="3"/><path class="fg-crease" d="M150 305 q-6 15 0 32"/></g>`);
      }
    }
    const palm = `<ellipse class="fg-shadow" cx="134" cy="444" rx="112" ry="7"/>` +
      `<path class="fg-palm${hi ? ' hi' : ''}" data-hand="${mirror ? 1 : 0}" d="${PALM}"${hi ? ' style="stroke:var(--accent);stroke-width:6"' : ''}/>` +
      `<path class="fg-line" d="M40 292 C90 270 150 266 214 278M50 330 C90 318 130 318 170 330M206 404 C182 360 180 318 222 284"/>` +
      `<path class="fg-cuff" d="M66 404 L198 404 Q206 404 206 412 L206 436 Q206 446 196 446 L68 446 Q58 446 58 436 L58 412 Q58 404 66 404 Z"/><path class="fg-cuffl" d="M60 418 L204 418"/>`;
    const tr = mirror ? `translate(${ox + 300} 0) scale(-1 1)` : `translate(${ox} 0)`;
    return `<g class="fg-hand" transform="${tr}">${back.join('')}${palm}${front.join('')}</g>`;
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
