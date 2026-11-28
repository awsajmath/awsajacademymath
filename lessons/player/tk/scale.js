/* Kit tool: scale (Weighing scale; key balance = the same tool as a balance). Set-up keys as before:
   { k: 'scale', mode: 'dial', value, max, step, minor (marks between numbers), unit } or { mode: 'balance', left: ['teddy'],
   right: ['leaf', 'leaf'] } (things on each pan: leaf cube ball cup apple teddy car book fish star), label.
   Dial: drag the red needle (it snaps to the marks); tap a numbered mark -> bubble (point here, show the reading);
   tap the needle -> bubble (one mark more / less, colour). Balance: drag a thing from the tray onto a pan (the beam tilts as
   you go); drag a thing off a pan to take it away; tap a pan -> bubble (add one, take one, colour); tap a thing in the tray ->
   bubble (put it on the left / right). Header: the reading (the answer) or which side is heavier; the dial's scale. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W3 = window.AwsajW3; if (!TK || !W1 || !W3) return;
  const { esc, clamp, num, int, NS, P2S, HELPBTN, elC, size, svgPt } = TK.util;
  const W = 900, CX = 450, CY = 280, R0 = 210, KINDS = ['leaf', 'cube', 'ball', 'cup', 'apple', 'teddy', 'car', 'fish'];
  const WT = { leaf: 0.3, apple: 3, teddy: 4, ball: 2, cube: 1, cup: 2, star: 1, car: 5, book: 6, fish: 2 };
  const wOf = k => WT[k] || 2, tot = a => a.reduce((x, k) => x + wOf(k), 0);
  const sub = s => s.step / s.minor;
  const ang = (s, v) => (-225 + 270 * v / s.max) * Math.PI / 180;
  const KC = k => (window.AwsajW2.COLN[(window.AwsajW2.KIND_COL || {})[k] || 'red']) || '#e5484d';
  const res = s => { const d = tot(s.R) - tot(s.L); return d === 0 ? 'They balance' : d > 0 ? 'The right side is heavier' : 'The left side is heavier'; };
  const def = {
    key: 'scale', aliases: ['balance'], title: 'Scale', icon: '⚖️', place: 'tab', kit: 'Dial', headH: 0, winId: 'p-scale',
    winW: (ctx, AW) => Math.min(AW * 0.55, 720),
    init(cfg, ctx) {
      const early = /^(PK|K)/.test(String(ctx.grade || '')), bal = ctx.key === 'balance' || cfg.mode === 'balance' || (cfg.mode == null && early);
      const max = num(cfg.max) > 0 ? num(cfg.max) : 10, step = num(cfg.step) > 0 ? num(cfg.step) : (max > 20 ? max / 10 : 1);
      const L = (Array.isArray(cfg.left) ? cfg.left : []).map(String).slice(0, 6), R = (Array.isArray(cfg.right) ? cfg.right : []).map(String).slice(0, 6);
      if (bal && !L.length && !R.length && cfg.left == null) { L.push('teddy'); R.push('ball'); }
      return { bal, max, step, minor: clamp(int(cfg.minor, 2), 1, 16), unit: cfg.unit != null ? String(cfg.unit) : 'lb', v: clamp(num(cfg.value) || (cfg.value == null ? 4 : 0), 0, max), L, R };
    },
    read(ctx) { const s = ctx.s; return s.bal ? [{ k: 'r', label: 'Which is heavier?', val: res(s) }] : [{ k: 'v', label: 'The scale shows', val: W3.nice(s.v) + (s.unit ? ' ' + s.unit : ''), html: (Number.isInteger(s.v) || s.step !== 1 ? esc(W3.nice(s.v)) : W3.fracH(s.v, s.minor)) + (s.unit ? ' ' + esc(s.unit) : ''), big: true }]; },
    edit: { v: ctx => ({ title: `What does the scale show? (0 to ${W3.nice(ctx.s.max)})`, value: '', dot: true, ok: v => v >= 0 && v <= ctx.s.max ? void (ctx.s.v = Math.round(v / sub(ctx.s)) * sub(ctx.s)) : false }) },
    settings: {
      max: ctx => ({ title: 'The dial goes up to (1 to 10000)', value: '', ok: v => v > 0 && v <= 10000 ? void Object.assign(ctx.s, { max: v, step: v / ctx.s.step > 20 ? v / 10 : ctx.s.step, v: Math.min(ctx.s.v, v) }) : false }),
      step: ctx => ({ title: `A number every (up to ${W3.nice(ctx.s.max)})`, value: '', dot: true, ok: v => v > 0 && ctx.s.max / v <= 20 && ctx.s.max / v >= 1 ? void (ctx.s.step = v) : false, bad: 'Pick a step that gives 1 to 20 numbers' }),
      unit: ctx => ({ title: 'The unit', value: ctx.s.unit, choice: [['g', 'g'], ['kg', 'kg'], ['lb', 'lb'], ['oz', 'oz'], ['', 'none']], ok: v => { ctx.s.unit = v; } }),
    },
    extras(ctx) {
      const s = ctx.s;
      return W3.seg('Dial or balance', [['d', 'Dial'], ['b', 'Balance']], s.bal ? 'b' : 'd') + (s.bal ? '' :
        `<span class="wy-set small">Up to <button type="button" data-f="max" aria-label="Up to">${esc(W3.nice(s.max))}</button> every <button type="button" data-f="step" aria-label="Numbers every">${esc(W3.nice(s.step))}</button> <button type="button" data-f="unit" aria-label="Unit">${esc(s.unit || 'unit')}</button></span>`);
    },
    headClick(ctx, b) { const m = b.dataset.m; if (m && (m === 'b') !== ctx.s.bal) ctx.act(() => { ctx.s.bal = m === 'b'; ctx.s.rev = {}; }); },
    summary: ctx => { const s = ctx.s; return { mode: s.bal ? 'balance' : 'dial', value: s.v, max: s.max, step: s.step, minor: s.minor, unit: s.unit, left: s.L.slice(), right: s.R.slice(), result: s.bal ? res(s) : null, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    geoB(s) {
      const d = tot(s.R) - tot(s.L), a = clamp(d * 4, -16, 16) * Math.PI / 180, cx = 450, cy = 150, arm = 290;
      return { a, L: [cx - arm * Math.cos(a), cy - arm * Math.sin(a)], R: [cx + arm * Math.cos(a), cy + arm * Math.sin(a)], cx, cy };
    },
    panXY(s, side, i) { const G = this.geoB(s), [x, y] = side ? G.R : G.L, n = (side ? s.R : s.L).length, sz = 66; return [x - Math.min(n, 3) * sz / 2 + (i % 3) * sz, y + 128 - sz - Math.floor(i / 3) * (sz - 12), sz]; },
    trayXY: i => [70 + i * 108, 580],
    drawBal(ctx) {
      const s = ctx.s, sel = ctx.sel || {}, G = this.geoB(s);
      let g = `<path class="sc-stand" d="M${G.cx - 60} 470 L${G.cx} ${G.cy} L${G.cx + 60} 470 Z"/><rect class="sc-base" x="${G.cx - 130}" y="464" width="260" height="22" rx="8"/>`;
      g += `<line class="sc-beam" x1="${G.L[0]}" y1="${G.L[1]}" x2="${G.R[0]}" y2="${G.R[1]}"/><circle class="sc-pin" cx="${G.cx}" cy="${G.cy}" r="12"/>`;
      [0, 1].forEach(side => {
        const [x, y] = side ? G.R : G.L, list = side ? s.R : s.L, c = s.col['pan' + side];
        g += `<path class="sc-str" d="M${x} ${y} L${x - 112} ${y + 128} M${x} ${y} L${x + 112} ${y + 128}"/>`;
        g += `<g data-pan="${side}"><path class="sc-pan${sel.pan === side ? ' hi' : ''}" d="M${x - 136} ${y + 128} h272 q-20 40 -136 40 q-116 0 -136 -40z"${c ? ` style="fill:${c}"` : ''}/><rect class="w3-hit" x="${x - 140}" y="${y - 40}" width="280" height="210"/>`;
        list.forEach((k, i) => { const [px, py, sz] = this.panXY(s, side, i); g += `<g data-it="${side}:${i}">${W3.pic(k, KC(k), px, py, sz)}</g>`; });
        g += '</g>';
      });
      g += `<rect class="sc-tray" x="14" y="530" width="872" height="100" rx="16"/>`;
      KINDS.forEach((k, i) => { const [x, y] = this.trayXY(i); g += `<g data-tray="${k}"><rect class="w3-hit${sel.tray === k ? ' sel' : ''}" x="${x - 48}" y="${y - 46}" width="96" height="92" rx="12"/>${W3.pic(k, KC(k), x - 34, y - 34, 68)}</g>`; });
      return { g, H: 640 };
    },
    drawDial(ctx) {
      const s = ctx.s, sel = ctx.sel || {}, n = Math.round(s.max / sub(s));
      let g = `<rect class="sc-body" x="${CX - 250}" y="20" width="500" height="500" rx="40"/><rect class="sc-plate" x="${CX - 170}" y="30" width="340" height="24" rx="8"/><circle class="sc-dial" cx="${CX}" cy="${CY}" r="${R0 + 14}"/>`;
      for (let k = 0; k <= n; k++) {
        const v = k * sub(s), a = ang(s, v), maj = k % s.minor === 0, r1 = R0 - (maj ? 30 : 16);
        g += `<line class="sc-tick" x1="${CX + R0 * Math.cos(a)}" y1="${CY + R0 * Math.sin(a)}" x2="${CX + r1 * Math.cos(a)}" y2="${CY + r1 * Math.sin(a)}" stroke-width="${maj ? 4 : 2.2}"/>`;
        if (maj) { const x = CX + (R0 - 60) * Math.cos(a), y = CY + (R0 - 60) * Math.sin(a); g += `<g data-mark="${k}"><circle class="w3-hit${sel.mark === k ? ' sel' : ''}" cx="${x}" cy="${y}" r="28"/><text class="sc-num" x="${x}" y="${y + 1}" font-size="${String(W3.nice(v)).length > 3 ? 22 : 26}" text-anchor="middle" dominant-baseline="middle">${esc(W3.nice(v))}</text></g>`; }
      }
      const a = ang(s, s.v), c = s.col.needle, tx = CX + (R0 - 22) * Math.cos(a), ty = CY + (R0 - 22) * Math.sin(a);
      g += `<text class="w3-mut" x="${CX}" y="${CY + 96}" font-size="28" text-anchor="middle" dominant-baseline="middle">${esc(s.unit || '')}</text>`;
      g += `<g data-needle="1"><line class="sc-needle" x1="${CX}" y1="${CY}" x2="${tx}" y2="${ty}"${c ? ` style="stroke:${c}"` : ''}/><circle class="w3-hit" cx="${tx}" cy="${ty}" r="34"/><circle class="w3-grip${sel.needle ? ' hi' : ''}" cx="${tx}" cy="${ty}" r="16"/><circle class="sc-pin" cx="${CX}" cy="${CY}" r="12"/></g>`;
      return { g, H: 540 };
    },
    draw(ctx) {
      const { s, v } = ctx, d = s.bal ? this.drawBal(ctx) : this.drawDial(ctx);
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${d.H}" xmlns="${NS}" role="img" aria-label="${s.bal ? 'Balance' : 'Dial scale'}">${d.g}</svg>`;
      size(ctx, W, d.H);
    },
    put(ctx, side, k) { const a = side ? ctx.s.R : ctx.s.L; if (a.length >= 6) { ctx.toast('Up to 6 things on a pan'); return false; } a.push(k); },
    turnTo(ctx, p) { const s = ctx.s; let a = Math.atan2(p[1] - CY, p[0] - CX) * 180 / Math.PI, t = (a + 225) % 360; if (t < 0) t += 360; if (t > 300) t = 0; t = Math.min(t, 270); s.v = Math.round(t / 270 * s.max / sub(s)) * sub(s); },
    parts: '[data-pan], [data-tray], [data-needle], [data-mark]',
    partLabel: (ctx, el) => el.dataset.pan ? (el.dataset.pan === '1' ? 'The right pan' : 'The left pan') : el.dataset.tray ? 'A ' + el.dataset.tray : el.dataset.needle ? 'The needle' : 'Mark ' + W3.nice(el.dataset.mark * sub(ctx.s)),
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-pan], .wyt [data-needle]'); return !g ? null : g.dataset.pan ? 'pan' + g.dataset.pan : 'needle'; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^(pan[01]|needle)$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    panActs(ctx, side) {
      const s = ctx.s, a = side ? s.R : s.L, k = a[a.length - 1] || 'cube'; ctx.sel = { pan: side };
      return { title: (side ? 'The right pan: ' : 'The left pan: ') + (a.length ? W3.plural(a.length, 'thing') : 'empty'), acts: [
        { id: 'add', ic: 'plus', label: 'Add a ' + k, hint: 'Or drag a thing from the tray', pri: true, dis: a.length >= 6, why: 'Up to 6 things on a pan', run: () => this.put(ctx, side, k) },
        { id: 'take', ic: 'minus', label: 'Take one off', hint: 'Or drag it off the pan', dis: !a.length, why: 'The pan is empty', run: () => { a.pop(); } },
        W3.colAct(() => s.col['pan' + side] || null, c => this.setCol(ctx, 'pan' + side, c), 'Colour this pan')] };
    },
    trayActs(ctx, k) {
      ctx.sel = { tray: k };
      return { title: 'A ' + k, acts: [0, 1].map(side => ({ id: side ? 'right' : 'left', ic: 'plus', label: `Put it on the ${side ? 'right' : 'left'}`, hint: 'Or drag it onto a pan', pri: !side, dis: (side ? ctx.s.R : ctx.s.L).length >= 6, why: 'Up to 6 things on a pan', run: () => this.put(ctx, side, k) })) };
    },
    needleActs(ctx) {
      const s = ctx.s; ctx.sel = { needle: true };
      return { title: 'The needle', acts: [
        { id: 'up', ic: 'plus', label: 'One mark more', hint: 'Or drag the needle round', pri: true, dis: s.v >= s.max, why: 'It is at the top', run: () => { s.v = Math.min(s.max, Math.round((s.v + sub(s)) / sub(s)) * sub(s)); } },
        { id: 'down', ic: 'minus', label: 'One mark less', hint: 'Or drag it back', dis: s.v <= 0, why: 'It is at 0', run: () => { s.v = Math.max(0, Math.round((s.v - sub(s)) / sub(s)) * sub(s)); } },
        W3.colAct(() => s.col.needle || null, c => this.setCol(ctx, 'needle', c), 'Colour the needle')] };
    },
    markActs(ctx, k) {
      const s = ctx.s, v = k * sub(s); ctx.sel = { mark: k };
      return { title: 'The ' + W3.nice(v) + ' mark', acts: [
        { id: 'to', ic: 'tap', label: 'Point the needle here', hint: 'Or drag the needle to it', pri: true, run: () => { s.v = v; } },
        { id: 'show', ic: 'eye', label: 'Show the reading', hint: 'Or tap the ? at the top', dis: ctx.shown('v'), why: 'The reading is showing', run: () => { s.rev.v = true; } }] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const c = sel => el.closest && el.closest(sel), pan = c('[data-pan]'), tr = c('[data-tray]'), nd = c('[data-needle]'), mk = c('[data-mark]');
      if (tr) { const k = tr.dataset.tray; ctx.sel = { tray: k }; ctx.draw(); return ctx.bubble(at, () => this.trayActs(ctx, k)); }
      if (pan) { const sd = +pan.dataset.pan; ctx.sel = { pan: sd }; ctx.draw(); return ctx.bubble(at, () => this.panActs(ctx, sd)); }
      if (nd) { ctx.sel = { needle: true }; ctx.draw(); return ctx.bubble(at, () => this.needleActs(ctx)); }
      if (mk) { const k = +mk.dataset.mark; ctx.sel = { mark: k }; ctx.draw(); return ctx.bubble(at, () => this.markActs(ctx, k)); }
    },
    mount(ctx) {
      // the dial: the needle follows the finger; the balance: things are dragged from the tray / between pans (a ghost)
      W3.live(ctx, {
        grab: el => !ctx.s.bal && el.closest && el.closest('[data-needle]') ? { n: 1 } : null,
        move: (ref, p) => { this.turnTo(ctx, p); ctx.sel = { needle: true }; },
        end: () => { ctx.sel = null; }, noTap: true,
      });
      W1.gestures(ctx, {
        grab: el => { if (!ctx.s.bal) return null; const t = el.closest && el.closest('[data-tray]'); if (t) return { k: t.dataset.tray }; const it = el.closest && el.closest('[data-it]'); if (!it) return null; const [sd, i] = it.dataset.it.split(':').map(Number); return { from: sd, i, k: (sd ? ctx.s.R : ctx.s.L)[i] }; },
        over: (ref, p) => p[1] > 520 ? (ref.from != null ? { text: 'Take it off', go: true } : null) : { text: `Put it on the ${p[0] > 450 ? 'right' : 'left'}`, go: true },
        drop: (ref, p) => {
          if (p[1] > 520) { if (ref.from == null) return ctx.draw(); return ctx.act(() => { (ref.from ? ctx.s.R : ctx.s.L).splice(ref.i, 1); }); }
          const to = p[0] > 450 ? 1 : 0; if (ref.from === to) return ctx.draw();
          ctx.act(() => { if (ref.from != null) (ref.from ? ctx.s.R : ctx.s.L).splice(ref.i, 1); return this.put(ctx, to, ref.k); });
        },
        noRing: () => true,
      });
    },
    needleC(ctx) { const s = ctx.s, a = ang(s, s.v); return P2S(ctx, CX + (R0 - 22) * Math.cos(a), CY + (R0 - 22) * Math.sin(a)); },
    trayC(ctx, i) { return P2S(ctx, ...this.trayXY(i)); },
    panC(ctx, side) { const G = this.geoB(ctx.s), [x, y] = side ? G.R : G.L; return P2S(ctx, x, y + 140); },
    markC(ctx, k) { const s = ctx.s, a = ang(s, k * sub(s)); return P2S(ctx, CX + (R0 - 60) * Math.cos(a), CY + (R0 - 60) * Math.sin(a)); },
    help: [
      { demo: 'drag', say: 'Dial: drag the red needle. Balance: drag a thing onto a pan.', show: ctx => ctx.s.bal ? { pts: [def.trayC(ctx, 1), def.panC(ctx, 0)] } : { pts: [def.needleC(ctx), def.markC(ctx, ctx.s.minor * 3)] } },
      { demo: 'tap', say: 'Tap a number on the dial, or a pan, to see what you can do.', show: ctx => ({ tap: true, pts: [ctx.s.bal ? def.panC(ctx, 1) : def.markC(ctx, ctx.s.minor)] }) },
      { demo: 'tap', say: 'Tap Dial or Balance at the top to change the scale.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-m="b"]')] }) },
      { demo: 'field', say: 'Tap the ? at the top to check your answer.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Dial: count what each small mark is worth before reading the needle; hide the reading and ask first.',
      'Balance: "Which is heavier? How do you know?" The heavier side goes down.',
      'Balance: put cubes on the other pan until it balances to measure with cubes.'],
    coach: [{ at: ctx => { const p = ctx.s.bal ? def.trayC(ctx, 1) : def.needleC(ctx); return p && { left: p[0] - 36, top: p[1] - 36, right: p[0] + 36, bottom: p[1] + 36, width: 72, height: 72 }; }, say: 'Drag this to weigh.', side: 'right' }, HELPBTN],
    res, tot,
  };
  TK.define(def);
})();
