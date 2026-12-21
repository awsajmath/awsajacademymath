/* Kit tool: scale (Weighing scale; key balance = the same tool as a balance). Set-up keys as before:
   { k: 'scale', mode: 'dial', value (or "?" with answer), max, step, minor (marks between numbers), unit, hide,
   from (a sum of 2 masses: the needle starts here, value is the sum, a "?" until shown) } or
   { mode: 'balance', left: ['teddy'], right: ['leaf', 'leaf'] } (things on each pan: leaf cube ball cup apple teddy car book
   fish star), label.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Dial: drag the red needle (it snaps to the marks); tap a
   numbered mark = point the needle there. Balance: drag a thing from the tray onto a pan (the beam tilts), drag a thing off
   a pan to take it away; tap a thing in the tray = put it on the picked pan; tap a pan = pick it; tap a thing on a pan =
   take it off. Under the picture: Dial: the needle − / + (one small mark; a "?" when the reading is the problem's answer or
   hidden); Balance: Put things on Left | Right, Take one off. Behind the gear: Dial | Balance; Dial: Up to − / +, A number
   every − / +, Marks between − / +, the unit, Hide / Show the reading; Balance: Clear both pans.
   Readings: the reading while it is a "?"; Which is heavier? (a ?). Show steps: what each mark is worth, then the reading. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W3 = window.AwsajW3; if (!TK || !W1 || !W3) return;
  const { esc, clamp, num, int, NS, P2S, HELPBTN, elC, size } = TK.util;
  const WB = 900, WD = 520, CX = 260, CY = 290, R0 = 220, KINDS = ['leaf', 'cube', 'ball', 'cup', 'apple', 'teddy', 'car', 'fish'];
  const WT = { leaf: 0.3, apple: 3, teddy: 4, ball: 2, cube: 1, cup: 2, star: 1, car: 5, book: 6, fish: 2 };
  const wOf = k => WT[k] || 2, tot = a => a.reduce((x, k) => x + wOf(k), 0);
  const sub = s => s.step / s.minor;
  const ang = (s, v) => (-225 + 270 * v / s.max) * Math.PI / 180;
  const KC = k => (window.AwsajW2.COLN[(window.AwsajW2.KIND_COL || {})[k] || 'red']) || '#e5484d';
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  const fix3 = v => Math.round(v * 1000) / 1000;
  const snapV = (s, v) => clamp(fix3(Math.round(v / sub(s)) * sub(s)), 0, s.max);
  const MAXES = [1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 16, 20, 25, 30, 40, 50, 60, 80, 100, 200, 250, 300, 400, 500, 1000, 2000, 2500, 5000, 10000];
  const STEPS = [0.1, 0.2, 0.25, 0.5, 1, 2, 2.5, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 2500, 5000];
  const okStep = (max, v) => { const n = max / v; return Math.abs(n - Math.round(n)) < 1e-6 && n >= 1 && n <= 20; };
  const bestStep = max => STEPS.filter(v => okStep(max, v)).find(v => max / v <= 10) || STEPS.filter(v => okStep(max, v)).pop() || max / 10;
  const UNITS = [['g', 'g'], ['kg', 'kg'], ['lb', 'lb'], ['oz', 'oz'], ['', 'none']];
  const rdg = s => W3.nice(fix3(s.v)) + (s.unit ? ' ' + s.unit : '');
  const sumTxt = s => W3.nice(fix3(s.ans)) + (s.unit ? ' ' + s.unit : '');
  const res = s => { const d = tot(s.R) - tot(s.L); return d === 0 ? 'They balance' : d > 0 ? 'The right side is heavier' : 'The left side is heavier'; };
  const def = {
    key: 'scale', aliases: ['balance'], title: 'Scale', icon: '⚖️', place: 'tab', kit: 'Dial', headH: 0, winId: 'p-scale',
    winW: (ctx, AW) => Math.min(AW * 0.55, 720),
    init(cfg, ctx) {
      const early = /^(PK|K)/.test(String(ctx.grade || '')), bal = ctx.key === 'balance' || cfg.mode === 'balance' || (cfg.mode == null && early);
      const max = num(cfg.max) > 0 ? num(cfg.max) : 10, step = num(cfg.step) > 0 ? num(cfg.step) : (max > 20 ? max / 10 : 1);
      const L = (Array.isArray(cfg.left) ? cfg.left : []).map(String).slice(0, 6), R = (Array.isArray(cfg.right) ? cfg.right : []).map(String).slice(0, 6);
      if (bal && !L.length && !R.length && cfg.left == null) { L.push('teddy'); R.push('ball'); }
      const vq = isQ(cfg.value), v0 = vq ? cfg.answer : cfg.value, v1 = clamp(num(v0) || (v0 == null ? 4 : 0), 0, max);
      // from: a sum of 2 masses (450 g + 300 g): the needle starts at the first mass, the sum (value) is the answer, a "?"
      // until the last step or Show answer (tool audit 18 Dec: the dial opened on 750 g)
      let f = num(cfg.from, NaN);
      // no from: the problem's own sum when it makes the value ("450 g + 300 g =" and value 750)
      if (!Number.isFinite(f) && !bal && !vq && cfg.value != null) { try { const ex = TK.probExpr(String(TK.textOf(TK.probEl()) || '').replace(/(\d)\s*(kg|g|lb|oz)\b/g, '$1'));
        if (ex && ex.op === '+' && ex.a > 0 && ex.b > 0 && Math.abs(ex.a + ex.b - v1) < 1e-9) f = ex.a; } catch (e) { /* no problem on screen */ } }
      const add = !bal && Number.isFinite(f) && f > 0 && f < v1 ? f : null;
      // hq: the reading is a "?" (value "?", hide, hideAnswer, or a dial with no set-up: read the dial first)
      return { bal, max, step, minor: clamp(int(cfg.minor, 2), 1, 16), unit: cfg.unit != null ? String(cfg.unit) : 'lb', v: add != null ? add : v1, add, ans: add != null ? v1 : null, L, R,
        side: 0, hq: vq || !!cfg.hide || cfg.value == null || add != null, rev: {} };
    },
    fix(ctx) { const s = ctx.s; if (s.side !== 1) s.side = 0; if (s.ans == null) { s.ans = null; s.add = null; } },
    // readings: the balance's result (a "?"); the dial's reading only while it is a "?" (else it is on the − / +)
    read(ctx) {
      const s = ctx.s; if (s.bal) return [{ k: 'r', label: 'Which is heavier?', val: res(s) }];
      if (s.ans != null) return [{ k: 'v', label: `${W3.nice(s.add)}${s.unit ? ' ' + s.unit : ''} + ${W3.nice(fix3(s.ans - s.add))}${s.unit ? ' ' + s.unit : ''} =`, val: sumTxt(s), html: `<span style="color:var(--dm-blue)">${esc(sumTxt(s))}</span>`, big: true }];
      return s.hq && !ctx.shown('v') ? [{ k: 'v', label: 'The scale shows', val: rdg(s), html: (Number.isInteger(s.v) || s.step !== 1 ? esc(W3.nice(fix3(s.v))) : W3.fracH(s.v, s.minor)) + (s.unit ? ' ' + esc(s.unit) : ''), big: true }] : [];
    },
    controls(ctx) {
      const s = ctx.s;
      const mode = { t: 'seg', k: 'mode', label: 'Dial or balance', val: s.bal ? 'b' : 'd', opt: true, opts: [['d', 'Dial'], ['b', 'Balance']], pick: m => { if ((m === 'b') === s.bal) return false; s.bal = m === 'b'; s.rev = {}; } };
      if (s.bal) {
        const a = s.side ? s.R : s.L;
        return [
          { t: 'seg', k: 'side', label: 'Put things on', val: s.side, opts: [[0, 'Left'], [1, 'Right']], pick: v => { s.side = +v; } },
          { t: 'btn', k: 'take', label: `Take one off the ${s.side ? 'right' : 'left'}`, html: 'Take one off', ic: 'minus', dis: !a.length, why: 'That pan is empty', run: () => { a.pop(); } },
          mode,
          { t: 'btn', k: 'clear', label: 'Clear both pans', ic: 'trash', opt: true, dis: !s.L.length && !s.R.length, why: 'The pans are empty', run: () => { s.L = []; s.R = []; } },
        ];
      }
      const hid = s.hq && !ctx.shown('v'), u = sub(s), sts = STEPS.filter(v => okStep(s.max, v)), si = sts.indexOf(s.step);
      const setMax = m => { s.max = m; if (!okStep(m, s.step)) s.step = bestStep(m); s.v = Math.min(snapV(s, s.v), m); };
      return [
        { t: 'step', k: 'v', label: 'The needle', val: s.v, html: hid ? '?' : esc(rdg(s)), min: 0, max: s.max,
          inc: () => { if (s.v >= s.max) return false; s.v = fix3(Math.min(s.max, s.v + u)); }, dec: () => { if (s.v <= 0) return false; s.v = fix3(Math.max(0, s.v - u)); } },
        mode,
        { t: 'step', k: 'max', label: 'Up to', val: s.max, html: esc(W3.nice(s.max)), min: 1, max: 10000, opt: true,
          inc: () => { const m = MAXES.find(x => x > s.max); if (!m) return false; setMax(m); },
          dec: () => { const m = MAXES.filter(x => x < s.max).pop(); if (!m) return false; setMax(m); } },
        { t: 'step', k: 'step', label: 'A number every', val: s.step, html: esc(W3.nice(s.step)), min: 0, max: 1e5, opt: true,
          inc: () => { const v = si >= 0 ? sts[si + 1] : sts.find(x => x > s.step); if (!v) { ctx.toast('That is the biggest step for this dial'); return false; } s.step = v; },
          dec: () => { const v = si >= 0 ? sts[si - 1] : sts.filter(x => x < s.step).pop(); if (!v) { ctx.toast('Up to 20 numbers on the dial'); return false; } s.step = v; } },
        { t: 'step', k: 'minor', label: 'Marks between numbers', val: s.minor - 1, min: 0, max: 15, opt: true,
          inc: () => { if (s.minor >= 16) return false; s.minor++; }, dec: () => { if (s.minor <= 1) return false; s.minor--; s.v = snapV(s, s.v); } },
        { t: 'seg', k: 'unit', label: 'The unit', val: s.unit, opt: true, opts: UNITS, pick: v => { if (v === s.unit) return false; s.unit = v; } },
        { t: 'btn', k: 'hq', label: hid ? 'Show the reading' : 'Hide the reading (?)', ic: hid ? 'eye' : 'eyeoff', opt: true, run: () => { if (hid) s.rev.v = true; else { s.hq = true; s.rev.v = false; s.all = false; } } },
      ];
    },
    // what the model shows (tools_touch_test): the dial's numbers and its reading when it is not a "?"; the balance: how
    // many things on each pan, the result once shown
    shows(ctx) {
      const s = ctx.s, out = [];
      if (s.bal) { out.push(String(s.L.length), String(s.R.length)); if (ctx.shown('r')) out.push(res(s)); return out; }
      for (let v = 0; v <= s.max + 1e-9; v += s.step) out.push(W3.nice(fix3(v)));
      if (!s.hq || ctx.shown('v')) out.push(rdg(s));
      return out;
    },
    // the reading is the problem's answer: it becomes a "?" (the needle stays where it is)
    // with 2 given masses that make it (450 + 300 = 750), the needle starts at the first one (from)
    hideAnswer(cfg, A) {
      const v = num(cfg.value, NaN); if (cfg.mode === 'balance' || !Number.isFinite(v) || !A.hit(v)) return cfg;
      cfg.hide = true; const g = A.gives || [];
      const i = g.findIndex((a, j) => a > 0 && a < v && g.some((b, k) => k !== j && b > 0 && Math.abs(a + b - v) < 1e-9));
      if (i >= 0 && cfg.from == null) cfg.from = g[i];
      return cfg;
    },
    // the problem's sum (450 g + 300 g =): start at the first mass, the sum is the answer
    fromSum(cfg, ex) {
      if (cfg.mode === 'balance' || !ex || ex.op !== '+' || !(ex.a > 0) || !(ex.b > 0) || cfg.from != null) return null;
      const v = num(cfg.value, NaN); if (Number.isFinite(v) && Math.abs(ex.a + ex.b - v) > 1e-9) return null;
      return Object.assign({}, cfg, { value: ex.a + ex.b, from: ex.a, hide: true });
    },
    // Show steps (Tim, 4 Dec): Dial: what the numbers and the small marks are worth, then the count up to the needle (one
    // jump of a number a step, then one small mark a step, a few a step when there are many), each lit, with the reading
    // so far; the last step lights the needle. Balance: each pan lit, then the side that goes down
    steps(ctx) {
      const s = ctx.s;
      if (s.bal) {
        const d = tot(s.R) - tot(s.L), P = i => `[data-pan="${i}"] .sc-pan`;
        return [{ say: `Left: ${W3.plural(s.L.length, 'thing')}.`, hi: P(0), run: null },
          { say: `Right: ${W3.plural(s.R.length, 'thing')}.`, hi: P(1), run: null },
          { say: d === 0 ? 'The beam is level. They balance.' : `The ${d > 0 ? 'right' : 'left'} side goes down. ${res(s)}.`, hi: d === 0 ? [P(0), P(1), '.sc-beam'] : P(d > 0 ? 1 : 0), run: S => { S.rev.r = true; } }];
      }
      const un = s.unit ? ' ' + s.unit : '', u = sub(s), N = v => W3.nice(fix3(v)), MK = k => `[data-mark="${k}"] circle`, TI = k => `[data-tick="${k}"]`;
      if (s.ans != null) {
        const a = s.add, b = fix3(s.ans - s.add);
        return [{ say: `The needle starts at ${N(a)}${un}.`, hi: '[data-needle] .sc-needle', run: S => { S.v = S.add; } },
          { say: `Put on ${N(b)}${un} more. The needle turns on.`, hi: '[data-needle] .sc-needle', run: S => { S.v = S.ans; } },
          { say: `${N(a)} + ${N(b)} = ${N(s.ans)}${un}. The needle points to ${N(s.ans)}${un}.`, hi: '[data-needle] .sc-needle', run: S => { S.v = S.ans; S.rev.v = true; } }];
      }
      const out = [{ say: `The numbers go up in ${N(s.step)}s.`, hi: [MK(0), MK(s.minor)], run: null }];
      if (s.minor > 1) { const t = []; for (let k = 1; k < s.minor; k++) t.push(TI(k)); out.push({ say: `Each small mark is ${N(u)}${un}.`, hi: t, run: null }); }
      const kv = Math.round(s.v / u), big = Math.floor(kv / s.minor), small = kv - big * s.minor;
      const pb = Math.max(1, Math.ceil(big / 4)), ps = Math.max(1, Math.ceil(small / 3));
      let at = 0;
      for (let j = 0; j < big; j += pb) { const n = Math.min(pb, big - j), was = at; at = (j + n) * s.minor; out.push({ say: j ? `${N(was * u)} + ${N(n * s.step)} = ${N(at * u)}${un}.` : `${N(at * u)}${un}.`, hi: MK(at), run: null }); }
      for (let j = 0; j < small; j += ps) { const n = Math.min(ps, small - j), was = at; at += n; const t = []; for (let k = was + 1; k <= at; k++) t.push(TI(k)); out.push({ say: at - n ? `${N(was * u)} + ${N(n * u)} = ${N(at * u)}${un}.` : `${N(at * u)}${un}.`, hi: t, run: null }); }
      out.push({ say: `The needle points to ${rdg(s)}.`, hi: '[data-needle] .sc-needle', run: S => { S.rev.v = true; } });
      return out;
    },
    summary: ctx => { const s = ctx.s; return { mode: s.bal ? 'balance' : 'dial', value: s.v, max: s.max, step: s.step, minor: s.minor, unit: s.unit, left: s.L.slice(), right: s.R.slice(), result: s.bal ? res(s) : null, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    geoB(s) {
      const d = tot(s.R) - tot(s.L), a = clamp(d * 4, -16, 16) * Math.PI / 180, cx = WB / 2, cy = 150, arm = 290;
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
      let g = `<rect class="sc-body" x="${CX - 250}" y="16" width="500" height="512" rx="40"/><rect class="sc-plate" x="${CX - 170}" y="30" width="340" height="24" rx="8"/><circle class="sc-dial" cx="${CX}" cy="${CY}" r="${R0 + 14}"/>`;
      for (let k = 0; k <= n; k++) {
        const v = k * sub(s), a = ang(s, v), maj = k % s.minor === 0, r1 = R0 - (maj ? 30 : 16);
        g += `<line class="sc-tick" data-tick="${k}" x1="${CX + R0 * Math.cos(a)}" y1="${CY + R0 * Math.sin(a)}" x2="${CX + r1 * Math.cos(a)}" y2="${CY + r1 * Math.sin(a)}" stroke-width="${maj ? 4 : 2.2}"/>`;
        if (maj) { const x = CX + (R0 - 60) * Math.cos(a), y = CY + (R0 - 60) * Math.sin(a); g += `<g data-mark="${k}"><circle class="w3-hit${sel.mark === k ? ' sel' : ''}" cx="${x}" cy="${y}" r="28"/><text class="sc-num" x="${x}" y="${y + 1}" font-size="${String(W3.nice(v)).length > 3 ? 22 : 26}" text-anchor="middle" dominant-baseline="middle">${esc(W3.nice(v))}</text></g>`; }
      }
      const a = ang(s, s.v), c = s.col.needle, tx = CX + (R0 - 22) * Math.cos(a), ty = CY + (R0 - 22) * Math.sin(a);
      g += `<text class="w3-mut" x="${CX}" y="${CY + 96}" font-size="28" text-anchor="middle" dominant-baseline="middle">${esc(s.unit || '')}</text>`;
      g += `<g data-needle="1"><line class="sc-needle" x1="${CX}" y1="${CY}" x2="${tx}" y2="${ty}"${c ? ` style="stroke:${c}"` : ''}/><circle class="w3-hit" cx="${tx}" cy="${ty}" r="34"/><circle class="w3-grip${sel.needle ? ' hi' : ''}" cx="${tx}" cy="${ty}" r="16"/><circle class="sc-pin" cx="${CX}" cy="${CY}" r="12"/></g>`;
      return { g, H: 540 };
    },
    draw(ctx) {
      const { s, v } = ctx, d = s.bal ? this.drawBal(ctx) : this.drawDial(ctx);
      v.box.innerHTML = `<svg viewBox="0 0 ${s.bal ? WB : WD} ${d.H}" xmlns="${NS}" role="img" aria-label="${s.bal ? 'Balance' : 'Dial scale'}">${d.g}</svg>`;
      size(ctx, s.bal ? WB : WD, d.H);
    },
    put(ctx, side, k) { const a = side ? ctx.s.R : ctx.s.L; if (a.length >= 6) { ctx.toast('Up to 6 things on a pan'); return false; } a.push(k); },
    turnTo(ctx, p) { const s = ctx.s; let a = Math.atan2(p[1] - CY, p[0] - CX) * 180 / Math.PI, t = (a + 225) % 360; if (t < 0) t += 360; if (t > 300) t = 0; t = Math.min(t, 270); s.v = Math.round(t / 270 * s.max / sub(s)) * sub(s); },
    parts: '[data-pan], [data-tray], [data-needle], [data-mark]',
    partLabel: (ctx, el) => el.dataset.pan ? (el.dataset.pan === '1' ? 'The right pan' : 'The left pan') : el.dataset.tray ? 'A ' + el.dataset.tray : el.dataset.needle ? 'The needle' : 'Mark ' + W3.nice(el.dataset.mark * sub(ctx.s)),
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-pan], .wyt [data-needle]'); return !g ? null : g.dataset.pan ? 'pan' + g.dataset.pan : 'needle'; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^(pan[01]|needle)$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): Dial: a numbered mark points the needle there. Balance: a thing in the tray goes on the
    // picked pan; a thing on a pan comes off; a pan is picked (Put things on Left | Right)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const c = sel => el.closest && el.closest(sel), it = c('[data-it]'), pan = c('[data-pan]'), tr = c('[data-tray]'), mk = c('[data-mark]');
      if (s.bal) {
        if (tr) { const k = tr.dataset.tray; ctx.sel = { pan: s.side }; return ctx.act(() => this.put(ctx, s.side, k)); }
        if (it) { const [sd, i] = it.dataset.it.split(':').map(Number); return ctx.act(() => { (sd ? s.R : s.L).splice(i, 1); }); }
        if (pan) { s.side = +pan.dataset.pan; ctx.sel = { pan: s.side }; return ctx.draw(); }
        return;
      }
      if (mk) { const v = fix3(+mk.dataset.mark * sub(s)); ctx.sel = { mark: +mk.dataset.mark }; return ctx.act(() => { if (s.v === v) return false; s.v = v; }); }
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
        over: (ref, p) => p[1] > 520 ? (ref.from != null ? { text: 'Take it off', go: true } : null) : { text: `Put it on the ${p[0] > WB / 2 ? 'right' : 'left'}`, go: true },
        drop: (ref, p) => {
          if (p[1] > 520) { if (ref.from == null) return ctx.draw(); return ctx.act(() => { (ref.from ? ctx.s.R : ctx.s.L).splice(ref.i, 1); }); }
          const to = p[0] > WB / 2 ? 1 : 0; if (ref.from === to) return ctx.draw();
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
      { demo: 'tap', say: 'Dial: tap a number to point the needle there. Balance: tap a thing in the tray to put it on a pan.', show: ctx => ({ tap: true, pts: [ctx.s.bal ? def.trayC(ctx, 2) : def.markC(ctx, ctx.s.minor)] }) },
      { demo: 'step', say: 'Use − and + under the picture to move the needle one mark.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="v"][data-cd="1"]') || elC(ctx, '[data-cc="side"]')] }) },
      { demo: 'tap', say: 'Dial or Balance is behind the gear.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
      { demo: 'field', say: 'Tap the ? to check your answer.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Dial: count what each small mark is worth before reading the needle; hide the reading (behind the gear) and ask first.',
      'Balance: "Which is heavier? How do you know?" The heavier side goes down.',
      'Balance: put cubes on the other pan until it balances to measure with cubes.'],
    coach: [{ at: ctx => { const p = ctx.s.bal ? def.trayC(ctx, 1) : def.needleC(ctx); return p && { left: p[0] - 36, top: p[1] - 36, right: p[0] + 36, bottom: p[1] + 36, width: 72, height: 72 }; }, say: 'Drag this to weigh.', side: 'right' }, HELPBTN],
    res, tot,
  };
  TK.define(def);
})();
