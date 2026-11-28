/* Kit tool: partwhole (Part-whole "cherry" model, number bond) and factfamily (the same model with its fact family).
   Keys and setup keys as before: { k: 'partwhole', whole, parts: [6, '?'] (2 to 4), answer, answers, unit, label },
   { k: 'factfamily', whole, parts: [a, b], facts: true | 8 }. Any value may be "?" (worked out, or answers[i] / answer);
   words ("house", "roof") and money ("QR 6 and 21 dh") show as written. factfamily (or facts) lists the 4 (or 8) number
   sentences under the model, each "?" until tapped.
   Gestures: tap a circle -> bubble (show / hide, change, colour, counters); tap a "?" fact = show it; with counters on, drag a
   counter from one circle into a part = move 1 there (the whole stays). Every gesture is also a bubble action. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1; if (!TK || !W1) return;
  const { esc, clamp, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const { isQ, num, fin, fmtU } = W1;
  const W = 820;
  function solved(s) { return W1.solvePW(s.whole, s.parts, s.st); }
  function geo(s) {
    const n = s.parts.length, cx = W / 2, sp = n <= 2 ? 330 : n === 3 ? 250 : 190, pr = n > 3 ? 72 : 82, wr = 94;
    const xs = s.parts.map((_, i) => cx + (i - (n - 1) / 2) * sp), fy = 470, nf = facts(s).length, fh = nf ? Math.ceil(nf / 2) * 78 + 20 : 0;
    return { n, cx, wy: 112, py: 346, pr, wr, xs, fy, H: (nf ? fy + fh : 452) };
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
    read(ctx) {
      const s = ctx.s, firstQ = KEYS(s).find(k => this.isQk(s, k));
      return KEYS(s).map(k => ({ k, label: NAME(k), val: txt(s, this.val(s, k)), big: k === firstQ, small: s.parts.length > 3 && k !== firstQ }));
    },
    edit: new Proxy({}, { get: (o, k) => (typeof k === 'string' && /^(w|p\d)$/.test(k)) ? (ctx => def.editOf(ctx, k)) : undefined }),
    editOf(ctx, k) {
      const s = ctx.s, v = this.val(s, k); if (!isNum(v) && !isQ(v)) return null;
      return { title: `${NAME(k)}: type a number`, value: fin(num(v)) ? num(v) : '', dot: true, ok: n => { if (!(n >= 0) || n > 1e7) return false; if (k === 'w') s.whole = n; else s.parts[+k.slice(1)] = n; } };
    },
    extras(ctx) {
      const s = ctx.s, can = s.parts.length === 2;
      return `<div class="wy-seg" role="group" aria-label="Fact family">` + [[0, 'No facts'], [4, '4 facts'], [8, '8 facts']].map(([f, l]) => `<button type="button" data-facts="${f}" aria-pressed="${s.facts === f}" title="${l}" aria-label="${l}"${!can && f ? ' disabled' : ''}>${l}</button>`).join('') + '</div>';
    },
    headClick(ctx, b) { if (b.dataset.facts != null) ctx.act(() => { if (ctx.s.facts === +b.dataset.facts) return false; ctx.s.facts = +b.dataset.facts; }); },
    summary: ctx => { const s = ctx.s, S = solved(s); return { whole: S.whole.v, parts: S.parts.map(p => p.v), facts: s.facts, counters: s.ctr, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    hidden(ctx, k) { return (this.isQk(ctx.s, k) || ctx.s.hid[k]) && !ctx.shown(k); },
    draw(ctx) {
      // the facts go under the model or beside it, whichever lets the whole picture show bigger in its room (tool_read):
      // the model is never shrunk to make room for the facts; text grows with A− / A+ (tz)
      const { s, v } = ctx, G = geo(s), S = solved(s), sel = ctx.sel || {}, tz = ctx.z || 1, FS = facts(s), nf = FS.length;
      const fc = nf > 4 ? 2 : 1, FW = 400, side = { W: W + 20 + fc * (FW + 12), H: Math.max(452, 40 + Math.ceil(nf / fc) * 78) }, below = { W, H: G.H }, rm = ctx.room();
      const sc = L => Math.min(rm.w / L.W, (rm.h > 40 ? rm.h : 1e9) / L.H);
      const beside = nf > 0 && rm.w > 60 && sc(side) > sc(below) * 1.05, VW = beside ? side.W : W, VH = beside ? side.H : G.H;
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
        const rows = Math.ceil(nf / fc), x = beside ? W + 20 + Math.floor(i / rows) * (FW + 12) : i % 2 ? W / 2 + 12 : 40,
          y = beside ? Math.max(20, (VH - rows * 78) / 2) + (i % rows) * 78 : G.fy + Math.floor(i / 2) * 78, w = beside ? FW : W / 2 - 52, on = ctx.shown('f' + i);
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
    acts(ctx, k) {
      const s = ctx.s; if (k !== 'w' && +k.slice(1) >= s.parts.length) return null; ctx.sel = { k };
      const hid = this.hidden(ctx, k), v = this.val(s, k), numeric = isNum(v) || isQ(v), n = num(v);
      const acts = [
        hid ? { id: 'show', ic: 'eye', label: 'Show the number', hint: 'Or tap the ? at the top', pri: true, run: () => { s.rev[k] = true; } }
          : { id: 'hide', ic: 'eyeoff', label: 'Hide it (?)', hint: 'It shows ? until you tap it', run: () => { s.hid[k] = true; s.rev[k] = false; s.all = false; } },
        { id: 'chg', ic: 'pencil', label: 'Change the number', hint: 'Type a new number', pri: !hid, dis: !numeric, why: 'This part is a word, not a number', close: true, run: () => { s.rev[k] = true; setTimeout(() => { const b = ctx.v.vals.querySelector(`[data-k="${k}"]`); if (b) b.click(); }, 0); } },
        { id: 'col', ic: 'palette', label: 'Colour', hint: 'Colour this circle', colour: { get: () => s.col[k] || null, set: x => def.setCol(ctx, k, x) } }];
      if (s.ctr && k !== 'w' && s.parts.length === 2) acts.push({ id: 'move', ic: 'next', label: 'Move 1 counter here', hint: 'Or drag a counter into this part', dis: !this.canMove(s, k), why: 'The other part has no counters to move', run: () => this.move1(s, k) });
      else acts.push({ id: 'ctr', ic: 'fill', label: s.ctr ? 'Hide the counters' : 'Show counters', hint: 'Counters show each number (up to 20)', dis: !s.ctr && !(Number.isInteger(n) && n <= 20 && n > 0), why: 'Counters show whole numbers up to 20', run: () => { s.ctr = !s.ctr; } });
      return { title: NAME(k) + (hid ? ' (?)' : ': ' + txt(s, v)), acts };
    },
    factActs(ctx, i) {
      const s = ctx.s; if (i >= facts(s).length) return null;
      return { title: 'Fact ' + (i + 1), acts: [
        { id: 'hidef', ic: 'eyeoff', label: 'Hide this fact', hint: 'It shows ? until you tap it', pri: true, close: true, run: () => { s.rev['f' + i] = false; s.all = false; } },
        { id: 'allf', ic: 'eye', label: 'Show every fact', hint: 'Or tap each ?', run: () => { facts(s).forEach((_, j) => { s.rev['f' + j] = true; }); } }] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const c = el.closest && el.closest('[data-c]'), f = el.closest && el.closest('[data-fact]');
      if (f) { const i = +f.dataset.fact; if (!ctx.shown('f' + i)) return ctx.act(() => { ctx.s.rev['f' + i] = true; }); return ctx.bubble(at, () => this.factActs(ctx, i)); }
      if (c) { const k = c.dataset.c; ctx.sel = { k }; ctx.draw(); return ctx.bubble(at, () => this.acts(ctx, k)); }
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
      { demo: 'tap', say: 'Tap a circle. A bubble shows what you can do with it.', show: ctx => ({ tap: true, pts: [def.cC(ctx, 'p0')] }) },
      { demo: 'field', say: 'Tap a ? to see the number. Tap a number at the top to change it.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button')] }) },
      { demo: 'drag', say: 'Show counters, then drag a counter into the other part.', show: ctx => ({ pts: [def.cC(ctx, 'p0'), def.cC(ctx, 'w'), def.cC(ctx, 'p1')] }) },
      { demo: 'tap', say: 'Choose 4 facts or 8 facts at the top to see the fact family.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-facts="4"]')] }) },
    ],
    tips: ['Cover a part (Hide it) and ask: the whole is 10, one part is 6, what is the other part?',
      'Counters make the bond concrete: drag counters from one part to the other and watch the whole stay the same.',
      'The fact family uses the same three numbers: show the facts one at a time and ask for the next.',
      'Words work too (house: roof, door, window) for the PK-G1 idea of parts and a whole.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, G.xs[0] - G.pr, G.py - G.pr, 2 * G.pr, 2 * G.pr); }, say: 'Tap a part to show, hide or change it.', side: 'right' },
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, G.cx - G.wr, G.wy - G.wr, 2 * G.wr, 2 * G.wr); }, say: 'The whole is at the top: the parts make the whole.', side: 'right' },
      HELPBTN],
    facts, solved, geo,
  };
  void clamp;
  TK.define(def);
})();
