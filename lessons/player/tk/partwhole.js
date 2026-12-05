/* Kit tool: partwhole (Part-whole "cherry" model, number bond) and factfamily (the same model with its fact family).
   Keys and setup keys as before: { k: 'partwhole', whole, parts: [6, '?'] (2 to 4), answer, answers, unit, label },
   { k: 'factfamily', whole, parts: [a, b], facts: true | 8 }. Any value may be "?" (worked out, or answers[i] / answer);
   words ("house", "roof") and money ("QR 6 and 21 dh") show as written. factfamily (or facts) lists the 4 (or 8) number
   sentences under the model, each "?" until tapped.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups, no keypad. Tap a circle to pick it (a "?" shows); under the
   picture, for the picked circle: its number − / +, Hide (?) / Show; tap a fact to show or hide it; with counters on, drag a
   counter from one part into the other = move 1 there (the whole stays). Behind the gear: No facts | 4 facts | 8 facts,
   Counters. Show steps: how the "?" is worked out (6 + 4 = 10, 10 − 6 = 4). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1; if (!TK || !W1) return;
  const { esc, clamp, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const { isQ, num, fin, fmtU } = W1;
  // the model laid out for its room (Tim, 4 Dec: the picture fills the tool area): the circles keep their size and the
  // spread of the parts (sp) and the drop to them (dy) stretch to the room's shape; the facts go under the model or beside
  // it, whichever draws the whole picture bigger (kept on s._fit, not saved)
  const M = 8, FW = 400;
  function solved(s) { return W1.solvePW(s.whole, s.parts, s.st); }
  function geo(s, f) {
    f = f || s._fit || {};
    const n = s.parts.length, pr = n > 3 ? 72 : 82, wr = 94, sp0 = 2 * pr + 40, dy0 = wr + pr + 50;
    const sp = Math.max(sp0, f.sp || (n <= 2 ? 330 : n === 3 ? 250 : 190)), dy = Math.max(dy0, f.dy || 234);
    const mw = Math.max(2 * wr, (n - 1) * sp + 2 * pr) + 2 * M, mh = 2 * wr + dy - wr + pr + 2 * M;
    const nf = facts(s).length, beside = nf > 0 && !!f.beside, fc = nf > 4 ? 2 : 1;
    const VW = !nf ? mw : beside ? mw + 20 + fc * (FW + 12) : Math.max(mw, 720), VH = !nf ? mh : beside ? Math.max(mh, Math.ceil(nf / fc) * 78) : mh + 16 + Math.ceil(nf / 2) * 78;
    const cx = beside ? mw / 2 : VW / 2, wy = M + wr + (beside ? (VH - mh) / 2 : 0), py = wy + dy;
    const xs = s.parts.map((_, i) => cx + (i - (n - 1) / 2) * sp);
    return { n, cx, wy, py, pr, wr, xs, sp, dy, sp0, dy0, mw, mh, nf, fc, beside, fy: M + mh + 8, VW, VH, H: VH };
  }
  function fitRoom(ctx) {
    const s = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
    const set = f => Object.defineProperty(s, '_fit', { value: f, writable: true, configurable: true, enumerable: false });
    if (!(rm.w > 40 && rm.h > 40)) return set({});
    const k = f => { const G = geo(s, f); return Math.min(rm.w / G.VW, rm.h / G.VH); };
    let best = null, bk = 0;
    [false, true].forEach(beside => {
      const G0 = geo(s, { beside, sp: 1, dy: 1 }), f = { beside, sp: G0.sp0, dy: G0.dy0 }, k0 = k(f);
      // then the spare width spreads the parts, the spare height drops them lower (the circles stay as big)
      for (let i = 0; i < 60 && k(Object.assign({}, f, { sp: f.sp + 10 })) >= k0 * 0.995; i++) f.sp += 10;
      for (let i = 0; i < 40 && k(Object.assign({}, f, { dy: f.dy + 10 })) >= k0 * 0.995; i++) f.dy += 10;
      if (k0 > bk * 1.05) { bk = k0; best = f; }
    });
    set(best);
  }
  const txt = (s, v) => typeof v === 'number' ? fmtU(v, s.unit) : String(v == null ? '' : v);
  function facts(s) {
    if (!s.facts || s.parts.length !== 2) return [];
    const S = solved(s), w = num(S.whole.v), a = num(S.parts[0].v), c = num(S.parts[1].v);
    if (![w, a, c].every(fin)) return [];
    const F = x => fmtU(x, s.unit);
    let fs = [`${F(a)} + ${F(c)} = ${F(w)}`, `${F(c)} + ${F(a)} = ${F(w)}`, `${F(w)} − ${F(a)} = ${F(c)}`, `${F(w)} − ${F(c)} = ${F(a)}`];
    if (s.facts === 8) fs = fs.concat([`${F(w)} = ${F(a)} + ${F(c)}`, `${F(w)} = ${F(c)} + ${F(a)}`, `${F(c)} = ${F(w)} − ${F(a)}`, `${F(a)} = ${F(w)} − ${F(c)}`]);
    return fs;
  }
  const isNum = v => typeof v === 'number' || (typeof v === 'string' && !isQ(v) && fin(num(v)) && !/[a-z]/i.test(v.replace(/\bQR\b|\bdh\b/g, '')));
  const KEYS = s => ['w'].concat(s.parts.map((_, i) => 'p' + i));
  const NAME = k => k === 'w' ? 'Whole' : 'Part ' + (+k.slice(1) + 1);

  const def = {
    key: 'partwhole', aliases: ['factfamily'], title: 'Part-whole model', titleFor: key => key === 'factfamily' ? 'Fact family' : 'Part-whole model', icon: '🍒', place: 'tab', kit: 'Bar', headH: 0, winId: 'p-partwhole', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.5, 760),
    init(cfg, ctx) {
      const ff = ctx.key === 'factfamily' || cfg.k === 'factfamily';
      let parts = Array.isArray(cfg.parts) ? cfg.parts.slice(0, 4) : null;
      if (!parts || parts.length < 2) parts = [parts && parts[0] != null ? parts[0] : 6, '?'];
      const s = { whole: cfg.whole != null ? cfg.whole : 10, parts, unit: cfg.unit || '', st: { answers: cfg.answers, answer: cfg.answer },
        facts: (ff || cfg.facts) ? (cfg.facts === 8 || cfg.facts === '8' ? 8 : 4) : 0, ctr: false, hid: {} };
      if (ff && !Object.keys(cfg).filter(k => k !== 'k').length) { s.whole = 10; s.parts = [6, 4]; }
      s.rev = {}; KEYS(s).forEach(k => { if (!def.isQk(s, k)) s.rev[k] = true; });
      return s;
    },
    isQk: (s, k) => k === 'w' ? isQ(s.whole) : isQ(s.parts[+k.slice(1)]),
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.hid = s.hid || {}; s.st = s.st || {}; },
    val(s, k) { const S = solved(s); return k === 'w' ? S.whole.v : S.parts[+k.slice(1)].v; },
    // the circles show every number (a "?" until shown): no readings row, so the picture keeps its room
    read: () => [],
    pick(ctx) { const k = ctx.sel && ctx.sel.k; return k && KEYS(ctx.s).includes(k) ? k : null; },
    controls(ctx) {
      const s = ctx.s, k = this.pick(ctx), v = k ? this.val(s, k) : null, n = num(v), hid = !!k && this.hidden(ctx, k), keep = () => { ctx.sel = { k }; };
      const set = x => { if (k === 'w') s.whole = x; else s.parts[+k.slice(1)] = x; };
      const can2 = s.parts.length === 2;
      return [
        k && !hid && isNum(v) && fin(n) ? { t: 'step', k: 'val', label: NAME(k), val: n, html: esc(txt(s, v)), min: 0, max: 1e7, inc: () => { keep(); set(Math.round((n + 1) * 1000) / 1000); }, dec: () => { keep(); if (n - 1 < 0) return false; set(Math.round((n - 1) * 1000) / 1000); } } : null,
        !k ? null : hid ? { t: 'btn', k: 'show', label: `Show ${NAME(k)}`, ic: 'eye', pri: true, run: () => { keep(); s.rev[k] = true; } }
          : { t: 'btn', k: 'hide', label: 'Hide (?)', ic: 'eyeoff', run: () => { keep(); s.hid[k] = true; s.rev[k] = false; s.all = false; } },
        { t: 'seg', k: 'facts', label: 'Fact family', val: s.facts, opt: true, dis: !can2, opts: can2 ? [[0, 'No facts'], [4, '4 facts'], [8, '8 facts']] : [[0, 'No facts']], pick: x => { s.facts = +x; } },
        { t: 'btn', k: 'ctr', label: s.ctr ? 'Hide the counters' : 'Show counters', ic: 'fill', opt: true, on: !!s.ctr, run: () => { s.ctr = !s.ctr; } },
      ];
    },
    // what the model shows (tools_touch_test): each circle's number on show, the facts on show
    shows(ctx) { const s = ctx.s, out = []; KEYS(s).forEach(k => { if (!this.hidden(ctx, k)) out.push(txt(s, this.val(s, k))); }); facts(s).forEach((f, i) => { if (ctx.shown('f' + i)) out.push(f); }); return out; },
    // a number that is the problem's answer (not one it gives) becomes a "?" (worked out from the others)
    hideAnswer(cfg, A) { const q = v => v != null && !isQ(v) && A.hit(num(v)); if (q(cfg.whole)) cfg.whole = '?'; if (Array.isArray(cfg.parts)) cfg.parts = cfg.parts.map(v => q(v) ? '?' : v); return cfg; },
    // Show steps (Tim, 4 Dec): one circle a step, lit, with its number and the running result; the last step is the answer
    steps(ctx) {
      const s = ctx.s, S = solved(s), T = v => txt(s, v), N = k => num(this.val(s, k)), C = k => `[data-c="${k}"] > circle.pw-c`, out = [];
      const ps = KEYS(s).slice(1), all = X => { KEYS(s).forEach(k => { X.rev[k] = true; }); };
      if (this.isQk(s, 'w')) {
        let tot = 0;
        ps.forEach((k, i) => { const was = tot; tot += N(k); out.push({ say: i ? `${T(N(k))}. ${T(was)} + ${T(N(k))} = ${T(tot)}.` : `${T(N(k))}.`, hi: C(k), run: X => { X.rev[k] = true; } }); });
        out.push({ say: `The whole is ${T(S.whole.v)}.`, hi: C('w'), run: all });
      } else {
        let left = N('w');
        out.push({ say: `The whole is ${T(S.whole.v)}.`, hi: C('w'), run: X => { X.rev.w = true; } });
        ps.filter(k => !this.isQk(s, k)).forEach(k => { const was = left; left -= N(k); out.push({ say: `${T(N(k))}. ${T(was)} − ${T(N(k))} = ${T(left)} left.`, hi: C(k), run: X => { X.rev[k] = true; } }); });
        const qs = ps.filter(k => this.isQk(s, k));
        out.push({ say: qs.length === 1 ? `The missing part is ${T(this.val(s, qs[0]))}.` : `The missing parts are ${qs.map(k => T(this.val(s, k))).join(' and ')}.`, hi: qs.map(C), run: all });
      }
      return out;
    },
    summary: ctx => { const s = ctx.s, S = solved(s); return { whole: S.whole.v, parts: S.parts.map(p => p.v), facts: s.facts, counters: s.ctr, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    hidden(ctx, k) { return (this.isQk(ctx.s, k) || ctx.s.hid[k]) && !ctx.shown(k); },
    draw(ctx) {
      // the facts go under the model or beside it, whichever lets the whole picture show bigger in its room (tool_read):
      // the model is never shrunk to make room for the facts; text grows with A− / A+ (tz)
      fitRoom(ctx);
      const { s, v } = ctx, G = geo(s), S = solved(s), sel = ctx.sel || {}, tz = ctx.z || 1, FS = facts(s), nf = FS.length;
      const { fc, beside, VW, VH } = G;
      let g = '';
      const edge = (x1, y1, r1, x2, y2, r2) => { const d = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / d, uy = (y2 - y1) / d; return `<line class="pw-link" x1="${x1 + ux * r1}" y1="${y1 + uy * r1}" x2="${x2 - ux * r2}" y2="${y2 - uy * r2}"/>`; };
      G.xs.forEach(x => { g += edge(G.cx, G.wy, G.wr, x, G.py, G.pr); });
      const circ = (k, x, y, r, p) => {
        const hid = this.hidden(ctx, k), t = hid ? '?' : txt(s, p.v), c = s.col[k], cls = hid ? 'q' : k === 'w' ? 'w' : 'p';
        let o = `<g class="pw-g" data-c="${k}"><circle class="pw-c ${cls}${sel.k === k ? ' hi' : ''}" cx="${x}" cy="${y}" r="${r}"${c && !hid ? ` style="fill:${c}"` : ''}/>`;
        const n = num(p.v);
        if (s.ctr && !hid && Number.isInteger(n) && n > 0 && n <= 20) {
          const per = n <= 5 ? n : Math.ceil(n / Math.ceil(n / 5)), rows = Math.ceil(n / per), d = Math.min(r * 1.5 / per, r * 1.3 / rows, 30), rr = d * 0.4;
          for (let j = 0; j < n; j++) { const cx = x + ((j % per) - (per - 1) / 2) * d, cy = y + 16 + (Math.floor(j / per) - (rows - 1) / 2) * d; o += `<circle class="pw-dot" data-dot="${k}" cx="${cx}" cy="${cy}" r="${rr}"/>`; }
          o += `<text x="${x}" y="${y - r * 0.62}" font-size="${Math.min(40, 30 * tz)}" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="t-ink" pointer-events="none">${esc(t)}</text>`;
        } else o += W1.textSVG(x, y, t, hid ? 52 * Math.min(tz, 1.3) : W1.fitSize(t, r * 1.85, Math.min(r * 0.8, 46 * tz)), hid ? 'qtxt' : 't-ink');
        return o + '</g>';
      };
      g += circ('w', G.cx, G.wy, G.wr, S.whole);
      S.parts.forEach((p, i) => { g += circ('p' + i, G.xs[i], G.py, G.pr, p); });
      const ff = Math.min(46, 32 * tz);
      FS.forEach((f, i) => {
        const rows = Math.ceil(nf / fc), x = beside ? G.mw + 20 + Math.floor(i / rows) * (FW + 12) : i % 2 ? VW / 2 + 6 : M,
          y = beside ? (VH - rows * 78 + 14) / 2 + (i % rows) * 78 : G.fy + Math.floor(i / 2) * 78, w = beside ? FW : VW / 2 - 6 - M, on = ctx.shown('f' + i);
        g += `<g data-fact="${i}"><rect class="pw-fact${on ? '' : ' q'}" x="${x}" y="${y}" width="${w}" height="64" rx="14"/>` + W1.textSVG(x + w / 2, y + 32, on ? f : '?', on ? W1.fitSize(f, w, ff) : 36 * Math.min(tz, 1.3), on ? 't-ink' : 'qtxt') + '</g>';
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${VW} ${VH}" xmlns="${NS}" role="img" aria-label="Part-whole model">${g}</svg>`;
      ctx.minFs = nf ? Math.min(ff, Math.min(40, 30 * tz)) : Math.min(40, 30 * tz); size(ctx, VW, VH);
    },
    parts: '[data-c], [data-fact]',
    partLabel: (ctx, el) => el.dataset.c ? NAME(el.dataset.c) : 'Fact ' + (+el.dataset.fact + 1),
    part: (ctx, el) => { const c = el.closest && el.closest('.wyt [data-c]'); return c ? c.dataset.c : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol: (ctx, id, c) => { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    canMove(s, k) { if (k === 'w') return false; const S = solved(s), i = +k.slice(1), j = s.parts.length === 2 ? 1 - i : -1; return j >= 0 && Number.isInteger(num(S.parts[j].v)) && num(S.parts[j].v) > 0 && Number.isInteger(num(S.parts[i].v)); },
    move1(s, k) {      // 1 from the other part into this one (2 parts; the whole stays)
      const S = solved(s), i = +k.slice(1), j = 1 - i;
      s.parts[i] = num(S.parts[i].v) + 1; s.parts[j] = num(S.parts[j].v) - 1;
    },
    // a tap acts at once (no pop-up): a fact shows or hides; a circle's "?" shows; a circle is picked (its − / + under it)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const c = el.closest && el.closest('[data-c]'), f = el.closest && el.closest('[data-fact]');
      if (f) { const i = +f.dataset.fact, on = ctx.shown('f' + i); return ctx.act(() => { s.rev['f' + i] = !on; if (on) s.all = false; }); }
      if (c) { const k = c.dataset.c; if (this.hidden(ctx, k)) return ctx.act(() => { s.rev[k] = true; ctx.sel = { k }; }); ctx.sel = { k }; ctx.draw(); }
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const d = el.closest && el.closest('[data-dot]'); return d ? { k: d.dataset.dot } : null; },
        over: (ref, p) => { const t = def.circAt(ctx, p); return t && t !== ref.k && t !== 'w' ? (def.canMove(ctx.s, t) ? { text: 'Move 1 here', go: true } : { text: 'Not here' }) : { text: '1 counter' }; },
        drop: (ref, p) => { const t = def.circAt(ctx, p), s = ctx.s; if (t && t !== ref.k && t !== 'w' && this.canMove(s, t)) return ctx.act(() => this.move1(s, t)); ctx.draw(); },
        noRing: () => true,
      });
    },
    circAt(ctx, p) { const G = geo(ctx.s); if (Math.hypot(p[0] - G.cx, p[1] - G.wy) < G.wr) return 'w'; const i = G.xs.findIndex(x => Math.hypot(p[0] - x, p[1] - G.py) < G.pr + 10); return i >= 0 ? 'p' + i : null; },
    cC(ctx, k) { const G = geo(ctx.s); return k === 'w' ? P2S(ctx, G.cx, G.wy) : P2S(ctx, G.xs[+k.slice(1)], G.py); },
    help: [
      { demo: 'tap', say: 'Tap a circle, then change it with − and + under the model.', show: ctx => ({ tap: true, pts: [def.cC(ctx, 'p0')] }) },
      { demo: 'field', say: 'Tap a ? to see the number.', show: ctx => ({ tap: true, pts: [def.cC(ctx, 'w')] }) },
      { demo: 'drag', say: 'Show counters, then drag a counter into the other part.', show: ctx => ({ pts: [def.cC(ctx, 'p0'), def.cC(ctx, 'w'), def.cC(ctx, 'p1')] }) },
      { demo: 'tap', say: 'The gear has 4 facts or 8 facts: the fact family.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Cover a part (Hide it) and ask: the whole is 10, one part is 6, what is the other part?',
      'Counters make the bond concrete: drag counters from one part to the other and watch the whole stay the same.',
      'The fact family uses the same three numbers: show the facts one at a time and ask for the next.',
      'Words work too (house: roof, door, window) for the PK-G1 idea of parts and a whole.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, G.xs[0] - G.pr, G.py - G.pr, 2 * G.pr, 2 * G.pr); }, say: 'Tap a part, then use − and + under the model.', side: 'right' },
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, G.cx - G.wr, G.wy - G.wr, 2 * G.wr, 2 * G.wr); }, say: 'The whole is at the top: the parts make the whole.', side: 'right' },
      HELPBTN],
    facts, solved, geo,
  };
  void clamp;
  TK.define(def);
})();
