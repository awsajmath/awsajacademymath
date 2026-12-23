/* Kit tool: rule table (input / output). Key and set-up keys as before: { k: 'ruletable', rule: '× 4' | '+ 3' | '× 5 + 2' | '× 5, + 4',
   inputs: [1, 2, 3, "?"], outputs: [given or "?"], hideRule: true, answer (the one unknown), answers: [unknowns in order] }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a "?" box = show it (tap it again = hide it); tap a box =
   pick it; tap the rule = show it / hide it. Drag an In number into the rule (or down to its Out box) = work it out (shows
   that Out). Under the picture: Next (shows the next "?" box), and for the picked box Hide (?) / Show. Behind the gear: the
   rule (+ − × ÷ and its number − / +; a two-step rule loads from the problem), Add a column, Take away a column. Show steps: each "?" box worked out with the rule
   (3 × 4 = 12, then 12 + 1 = 13), then the rule when it was hidden. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { esc, num, NS, P2S, R2S, elC, HELPBTN, size, fmt } = TK.util;
  const RY = 6, RH = 104, TY = 128, CH = 112, LX = 6, LW = 124;
  // the drawing as wide as its columns need (no wide empty margin); the machine row centered over it
  function geo(s) {
    const n = Math.max(1, s.ins.length), cw = Math.max(76, Math.min(124, Math.floor(1040 / n)));
    const W = Math.max(510, LX + LW + n * cw + LX), MX = W / 2;
    return { n, cw, W, MX, H: TY + 2 * CH + 6 };
  }
  const cx = (s, i) => { const G = geo(s); return LX + LW + i * G.cw + G.cw / 2; };
  // every cell's value and whether it is a "?" (hidden until shown)
  function cells(s) {
    const ops = W4.parseRule(s.rule), outs = s.outs, unk = [];
    s.ins.forEach((v, i) => { if (W4.isQ(v)) unk.push('i' + i); if (outs[i] == null || W4.isQ(outs[i])) unk.push('o' + i); });
    const ansFor = key => { const j = unk.indexOf(key); if (Array.isArray(s.answers) && s.answers[j] != null) return String(s.answers[j]); if (s.answer != null && unk.length === 1) return String(s.answer); return null; };
    return s.ins.map((v, i) => {
      const og = outs[i] != null && !W4.isQ(outs[i]) ? outs[i] : null, iq = W4.isQ(v);
      const iv = iq ? (ansFor('i' + i) || (og != null && ops.length && Number.isFinite(num(og, NaN)) ? fmt(W4.r3(W4.applyRule(W4.inverse(ops), num(og)))) : '?')) : String(v);
      const ov = og != null ? String(og) : (ansFor('o' + i) || (ops.length && Number.isFinite(num(iv, NaN)) ? fmt(W4.r3(W4.applyRule(ops, num(iv)))) : '?'));
      return { iq, oq: og == null, iv, ov };
    });
  }
  const ruleTxt = s => { const o = W4.parseRule(s.rule); return o.length ? W4.opTxt(o) : String(s.rule || '?'); };
  // one op at a time: "3 × 4 = 12, then 12 + 1 = 13"
  function chain(ops, x) {
    const out = []; let v = x;
    ops.forEach(([o, n]) => { const w = W4.r3(W4.applyRule([[o, n]], v)); out.push(`${fmt(v)} ${o === '-' ? '−' : o} ${fmt(n)} = ${fmt(w)}`); v = w; });
    return out.join(', then ');
  }
  const qKey = (C, i) => C[i].iq ? 'i' + i : 'o' + i;
  const def = {
    key: 'ruletable', title: 'Rule table', icon: '⇢', place: 'tab', kit: 'Table', ctrlAt: 'under', fluid: 'both', headH: 0, winId: 'p-ruletable',
    winW: (ctx, AW) => Math.min(AW * 0.55, 760),
    init(cfg) {
      const ins = (Array.isArray(cfg.inputs) ? cfg.inputs : W4.list(cfg.inputs)).slice(0, 10), outs = Array.isArray(cfg.outputs) ? cfg.outputs.slice(0, 10) : [];
      const s = { rule: String(cfg.rule != null ? cfg.rule : '+ 3'), ins: ins.length ? ins : [1, 2, 3, 4], outs: [], hideRule: !!cfg.hideRule, answer: cfg.answer != null ? cfg.answer : null, answers: Array.isArray(cfg.answers) ? cfg.answers : null, hid: [], rev: {} };
      s.outs = s.ins.map((_, i) => outs[i] == null || outs[i] === '' ? null : outs[i]);
      if (!s.hideRule && window.AwsajRule && window.AwsajRule.asks()) s.hideRule = true; // "Find the rule": the machine must not say it
      if (!s.hideRule) s.rev.rule = true;
      return s;
    },
    fix(ctx) { const s = ctx.s; s.hid = s.hid || []; },
    // the rule and every box are on the picture: no readings
    read: () => [],
    isQ(s, key) { const C = cells(s), i = +key.slice(1), c = C[i]; return !!c && ((key[0] === 'i' ? c.iq : c.oq) || s.hid.includes(key)); },
    hidden(ctx, key) { return this.isQ(ctx.s, key) && !ctx.shown(key); },
    next(ctx) {
      const s = ctx.s, C = cells(s); let key = null;
      C.forEach((c, i) => { if (key) return; if (this.hidden(ctx, 'o' + i) && !this.hidden(ctx, 'i' + i)) key = 'o' + i; else if (this.hidden(ctx, 'i' + i)) key = 'i' + i; else if (this.hidden(ctx, 'o' + i)) key = 'o' + i; });
      if (!key) { ctx.toast('Every box is shown'); return false; }
      s.rev[key] = true;
    },
    pickKey(ctx) { const k = ctx.sel && ctx.sel.cell; return k && +k.slice(1) < ctx.s.ins.length ? k : null; },
    controls(ctx) {
      const s = ctx.s, C = cells(s), key = this.pickKey(ctx), keep = () => { ctx.sel = { cell: key }; };
      let cellBtn = null;
      if (key) {
        const i = +key.slice(1), nm = (key[0] === 'i' ? 'In ' : 'Out ') + (i + 1);
        cellBtn = this.hidden(ctx, key) ? { t: 'btn', k: 'show', label: 'Show ' + nm, html: 'Show', ic: 'eye', run: () => { keep(); s.rev[key] = true; } }
          : { t: 'btn', k: 'hide', label: 'Hide (?)', ic: 'eyeoff', dis: (key[0] === 'i' ? C[i].iv : C[i].ov) === '?', why: 'This box has no number', run: () => { keep(); if (!this.isQ(s, key)) s.hid.push(key); s.rev[key] = false; s.all = false; } };
      }
      const ops = W4.parseRule(s.rule), o0 = ops[0] || ['+', 1], setR = (o, n) => { s.rule = `${o === '-' ? '−' : o} ${n}`; s.answer = null; s.answers = null; s.rev = { rule: true }; };
      return [
        { t: 'btn', k: 'next', label: 'Next: show the next ? box', html: 'Next', ic: 'next', pri: true, run: () => this.next(ctx) },
        cellBtn,
        { t: 'seg', k: 'rop', label: 'The rule', val: o0[0], opt: true, opts: [['+', '+'], ['-', '−'], ['×', '×'], ['÷', '÷']], pick: v => setR(v, o0[1]) },
        { t: 'step', k: 'rn', label: 'Rule number', html: esc(ruleTxt(s)), val: o0[1], min: 1, max: 100, opt: true,
          inc: () => setR(o0[0], W4.r3(o0[1] + 1)), dec: () => { if (o0[1] - 1 < 1) return false; setR(o0[0], W4.r3(o0[1] - 1)); } },
        { t: 'btn', k: 'add', label: 'Add a column', ic: 'plus', opt: true, dis: s.ins.length >= 10, why: 'Up to 10 columns', run: () => this.addCol(ctx) },
        { t: 'btn', k: 'sub', label: 'Take away a column', ic: 'minus', opt: true, dis: s.ins.length <= 1, why: 'One column is left', run: () => { s.ins.pop(); s.outs.pop(); ctx.sel = null; } },
      ];
    },
    // what the model shows (tools_touch_test): the rule when shown, every box on show
    shows(ctx) {
      const s = ctx.s, C = cells(s), out = []; if (ctx.shown('rule')) out.push(ruleTxt(s));
      C.forEach((c, i) => { if (!this.hidden(ctx, 'i' + i)) out.push(c.iv); if (!this.hidden(ctx, 'o' + i)) out.push(c.ov); });
      return out.filter(x => x !== '?');
    },
    // a given Out that is the problem's answer (not a number it gives) becomes a "?" (worked out with the rule)
    hideAnswer(cfg, A) {
      if (!Array.isArray(cfg.outputs)) return cfg;
      let hit = false; cfg.outputs = cfg.outputs.map(v => { if (!hit && v != null && v !== '' && !W4.isQ(v) && A.hit(num(v))) { hit = true; return '?'; } return v; });
      return cfg;
    },
    demo(ctx, P) { const s = JSON.parse(ctx.start || 'null'), R = window.AwsajRule; if (!s || !R || !window.AwsajSM) return null; const o = W4.isQ(s.rule) ? [] : W4.parseRule(s.rule); return R.demo(ctx, { ops: o.length ? o : null, ins: s.ins, outs: s.outs.map(v => v == null ? '?' : v), hide: s.hideRule }, P); },
    // Show steps: a column a step, left to right, the column lit: a given column checks the rule, a "?" box is worked out
    // with it (backwards for a "?" In); then the rule when it is hidden. Many columns: only the ones with a "?" box
    steps(ctx) {
      const s = ctx.s, C = cells(s), ops = W4.parseRule(s.rule), out = [], rs = ctx.shown('rule');
      const box = (i, io) => `[data-cell="${io}${i}"] > rect`, qs = i => this.hidden(ctx, 'i' + i) || this.hidden(ctx, 'o' + i);
      const all = C.length + (rs ? 0 : 1) <= 10;
      C.forEach((c, i) => {
        if (out.length >= 9) return;
        const ii = this.hidden(ctx, 'i' + i), oi = this.hidden(ctx, 'o' + i), hi = [box(i, 'i'), box(i, 'o')];
        if (!qs(i)) { if (all) out.push({ say: rs && ops.length && Number.isFinite(num(c.iv, NaN)) ? `In ${c.iv}: ${chain(ops, num(c.iv))}` : `In ${c.iv}, Out ${c.ov}`, hi }); return; }
        if (ii && ops.length && Number.isFinite(num(c.ov, NaN))) out.push({ say: `Work back from ${c.ov}: ${chain(W4.inverse(ops), num(c.ov))}`, hi, run: S => { S.rev['i' + i] = true; } });
        else if (ii) out.push({ say: `In ${i + 1} is ${c.iv}`, hi, run: S => { S.rev['i' + i] = true; } });
        if (oi) { const so = ops.length && Number.isFinite(num(c.iv, NaN)) ? `In ${c.iv}: ${chain(ops, num(c.iv))}` : `Out ${i + 1} is ${c.ov}`;
          if (ii) { const L = out[out.length - 1], r0 = L.run; L.say += `. ${so}`; L.run = S => { r0(S); S.rev['o' + i] = true; }; }
          else out.push({ say: so, hi, run: S => { S.rev['o' + i] = true; } }); }
      });
      if (!rs) out.push({ say: `The rule is ${ruleTxt(s)}`, hi: '[data-rule] > rect', run: S => { S.rev.rule = true; } });
      return out;
    },
    summary: ctx => { const s = ctx.s, C = cells(s); return { rule: s.rule, ins: C.map(c => c.iv), outs: C.map(c => c.ov), shown: Object.keys(s.rev).filter(k => s.rev[k]).sort(), hidden: s.hid.slice(), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return window.AwsajRule.draw(ctx, ctx.s.dm);
      const { s, v } = ctx, C = cells(s), G = geo(s), sel = ctx.sel || {}, w = G.cw, rs = ctx.shown('rule'), rt = rs ? ruleTxt(s) : 'Rule: ?', M = G.MX, cy = RY + RH / 2;
      let g = W2.arrow(M - 250, cy, M - 168, cy, { w: 6, head: 20 }) + W2.arrow(M + 168, cy, M + 250, cy, { w: 6, head: 20 });
      g += `<g data-rule="1"><rect class="w4-mach${sel.rule ? ' hi' : ''}${rs ? '' : ' q'}" x="${M - 160}" y="${RY}" width="320" height="${RH}" rx="20"${s.col.rule ? ` style="fill:${s.col.rule}"` : ''}/>${W4.txt(M, cy + 2, rt, W4.fitSize(rt, 300, 46), rs ? 'w4-t' : 'w4-tq')}</g>`;
      g += `<rect class="w4-rin" x="${LX}" y="${TY}" width="${LW}" height="${CH}"/>${W4.txt(LX + LW / 2, TY + CH / 2, 'In', 32)}<rect class="w4-rout" x="${LX}" y="${TY + CH}" width="${LW}" height="${CH}"/>${W4.txt(LX + LW / 2, TY + CH * 1.5, 'Out', 32)}`;
      C.forEach((c, i) => {
        const x = LX + LW + i * w, col = s.col['c' + i], st = col ? ` style="fill:${col}"` : '';
        const cell = (key, y, val) => { const q = this.isQ(s, key), on = !q || ctx.shown(key), hi = sel.cell === key ? ' hi' : '';
          return `<g data-cell="${key}"><rect class="w4-rc${hi}${q && !on ? ' q' : ''}" x="${x}" y="${y}" width="${w}" height="${CH}"${on ? st : ''}/>` +
          W4.txt(x + w / 2, y + CH / 2 + 1, on ? val : '?', W4.fitSize(on ? val : '?', w, 46), q ? (on ? 'w4-tok' : 'w4-tq') : 'w4-t') + '</g>'; };
        g += cell('i' + i, TY, c.iv) + cell('o' + i, TY + CH, c.ov);
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Rule table">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    parts: '[data-cell], [data-rule]',
    partLabel: (ctx, el) => el.dataset.rule ? 'The rule' : (el.dataset.cell[0] === 'i' ? 'In ' : 'Out ') + (+el.dataset.cell.slice(1) + 1),
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-cell], .wyt [data-rule]'); return c ? (c.dataset.rule ? 'rule' : 'c' + c.dataset.cell.slice(1)) : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (id !== 'rule' && !(/^c\d+$/.test(id) && +id.slice(1) < ctx.s.ins.length)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    addCol(ctx) {
      const s = ctx.s; if (s.ins.length >= 10) { ctx.toast('Up to 10 columns'); return false; }
      const a = s.ins.map(x => num(x, NaN)).filter(Number.isFinite), d = a.length > 1 ? a[a.length - 1] - a[a.length - 2] : 1;
      s.ins.push(a.length ? W4.r3(a[a.length - 1] + d) : 1); s.outs.push(null);
    },
    // a tap acts at once (no pop-up): a "?" box shows (tap the picked box again: it hides); a box is picked; the rule shows / hides
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const c = el.closest && el.closest('[data-cell]'), r = el.closest && el.closest('[data-rule]');
      if (c) {
        const key = c.dataset.cell;
        if (this.hidden(ctx, key)) return ctx.act(() => { s.rev[key] = true; ctx.sel = { cell: key }; });
        if (this.isQ(s, key) && ctx.sel && ctx.sel.cell === key) return ctx.act(() => { s.rev[key] = false; s.all = false; ctx.sel = { cell: key }; });
        ctx.sel = ctx.sel && ctx.sel.cell === key ? null : { cell: key }; return ctx.draw();
      }
      if (r) { const on = ctx.shown('rule'); return ctx.act(() => { s.rev.rule = !on; if (on) s.all = false; ctx.sel = null; }); }
    },
    mount(ctx) {
      const into = p => { const G = geo(ctx.s); return (p[1] > RY && p[1] < RY + RH && Math.abs(p[0] - G.MX) < 160) || p[1] > TY + CH; };
      W1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-cell^="i"]'); return c ? { i: +c.dataset.cell.slice(1) } : null; },
        over: (ref, p) => into(p) ? { text: 'Work it out', go: true } : { text: 'Drag into the rule' },
        drop: (ref, p) => {
          if (!into(p)) return ctx.draw();
          const C = cells(ctx.s); if (!this.isQ(ctx.s, 'o' + ref.i)) { ctx.toast('Out is given: ' + C[ref.i].ov); return ctx.draw(); }
          if (ctx.shown('o' + ref.i)) { ctx.toast('Out: ' + C[ref.i].ov); return ctx.draw(); }
          ctx.act(() => { ctx.s.rev['o' + ref.i] = true; });
        },
        noRing: () => true,
      });
    },
    cellC(ctx, key) { const s = ctx.s, i = Math.min(+key.slice(1), s.ins.length - 1); return P2S(ctx, cx(s, i), key[0] === 'i' ? TY + CH / 2 : TY + CH * 1.5); },
    ruleC(ctx) { return P2S(ctx, geo(ctx.s).MX, RY + RH / 2); },
    firstQ(ctx) { const s = ctx.s, C = cells(s), i = C.findIndex(c => c.oq); return 'o' + Math.max(0, i); },
    help: [
      { demo: 'drag', say: 'Drag an In number into the rule to work out its Out.', show: ctx => ({ pts: [def.cellC(ctx, 'i' + def.firstQ(ctx).slice(1)), def.ruleC(ctx)] }) },
      { demo: 'tap', say: 'Tap a ? box to show the number. Tap it again to hide it.', show: ctx => ({ tap: true, pts: [def.cellC(ctx, def.firstQ(ctx))] }) },
      { demo: 'tap', say: 'Tap the rule to hide or show it.', show: ctx => ({ tap: true, pts: [def.ruleC(ctx)] }) },
      { demo: 'tap', say: 'Next shows the next ? box. The gear has more rules and columns.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="next"]'), elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Ask "What is the rule? How do you know?" Hide the rule (hideRule) and show two Outs first.',
      'Next shows the next Out: predict it before tapping.',
      'Add a column (in the gear) to check a prediction with a new In number.',
      'Two-step rules (× 5 then + 2) load from the problem: say "times 5, then add 2".'],
    coach: [
      { at: ctx => { const p = def.cellC(ctx, 'i0'); return p && { left: p[0] - 40, top: p[1] - 36, right: p[0] + 40, bottom: p[1] + 36, width: 80, height: 72 }; }, say: 'Drag an In number into the rule.', side: 'below' },
      { at: ctx => R2S(ctx, geo(ctx.s).MX - 160, RY, 320, RH), say: 'Tap the rule to hide or show it.', side: 'below' },
      HELPBTN],
    cells,
  };
/*TRY*/
  if (window.AwsajDataTap) window.AwsajDataTap.tool(def, c => window.AwsajRule && window.AwsajRule.tryIt ? window.AwsajRule.tryIt(c) : null);   // Try it, one step at a time: tk/functionmachine.js
/*END TRY*/
  TK.define(def);
})();
