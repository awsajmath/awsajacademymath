/* Kit tool: rule table (input / output). Key and set-up keys as before: { k: 'ruletable', rule: '× 4' | '+ 3' | '× 5 + 2' | '× 5, + 4',
   inputs: [1, 2, 3, "?"], outputs: [given or "?"], hideRule: true, answer (the one unknown), answers: [unknowns in order] }.
   Gestures: drag an In number into the rule (or down to its Out box) = work it out (shows that Out); tap a ? box to show it;
   tap a shown box -> bubble (hide it, next, add a column, colour the column); tap the rule -> bubble (show / hide, next, colour).
   Header: the rule (? when hideRule; tap to change it) and Next ▶. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { esc, num, NS, P2S, R2S, elC, HELPBTN, size, fmt } = TK.util;
  const W = 900, RY = 18, RH = 96, TY = 160, CH = 80, LX = 20, LW = 140;
  const cw = s => Math.min(140, (W - LX - LW - 20) / Math.max(1, s.ins.length));
  const cx = (s, i) => LX + LW + i * cw(s) + cw(s) / 2;
  // every cell's value and whether it is a "?" (hidden until shown)
  function cells(s) {
    const ops = W4.parseRule(s.rule), outs = s.outs, unk = [];
    s.ins.forEach((v, i) => { if (W4.isQ(v)) unk.push('i' + i); if (outs[i] == null || W4.isQ(outs[i])) unk.push('o' + i); });
    let q = 0; const ansFor = key => { const j = unk.indexOf(key); if (Array.isArray(s.answers) && s.answers[j] != null) return String(s.answers[j]); if (s.answer != null && unk.length === 1) return String(s.answer); return null; };
    return s.ins.map((v, i) => {
      const og = outs[i] != null && !W4.isQ(outs[i]) ? outs[i] : null, iq = W4.isQ(v);
      const iv = iq ? (ansFor('i' + i) || (og != null && ops.length && Number.isFinite(num(og, NaN)) ? fmt(W4.r3(W4.applyRule(W4.inverse(ops), num(og)))) : '?')) : String(v);
      const ov = og != null ? String(og) : (ansFor('o' + i) || (ops.length && Number.isFinite(num(iv, NaN)) ? fmt(W4.r3(W4.applyRule(ops, num(iv)))) : '?'));
      q++; return { iq, oq: og == null, iv, ov };
    });
  }
  const ruleTxt = s => { const o = W4.parseRule(s.rule); return o.length ? W4.opTxt(o) : String(s.rule || '?'); };
  const def = {
    key: 'ruletable', title: 'Rule table', icon: '⇢', place: 'tab', kit: 'Table', headH: 0, winId: 'p-ruletable',
    winW: (ctx, AW) => Math.min(AW * 0.55, 760),
    init(cfg) {
      const ins = (Array.isArray(cfg.inputs) ? cfg.inputs : W4.list(cfg.inputs)).slice(0, 10), outs = Array.isArray(cfg.outputs) ? cfg.outputs.slice(0, 10) : [];
      const s = { rule: String(cfg.rule != null ? cfg.rule : '+ 3'), ins: ins.length ? ins : [1, 2, 3, 4], outs: [], hideRule: !!cfg.hideRule, answer: cfg.answer != null ? cfg.answer : null, answers: Array.isArray(cfg.answers) ? cfg.answers : null, rev: { left: true } };
      s.outs = s.ins.map((_, i) => outs[i] == null || outs[i] === '' ? null : outs[i]);
      if (!s.hideRule) s.rev.rule = true;
      return s;
    },
    read(ctx) { const s = ctx.s, C = cells(s), hid = C.filter((c, i) => (c.iq && !ctx.shown('i' + i)) || (c.oq && !ctx.shown('o' + i))).length;
      return [{ k: 'rule', label: 'Rule', val: ruleTxt(s), big: true }, { k: 'left', label: 'Still ?', val: String(hid), small: true }]; },
    edit: { rule: ctx => ({ title: 'Choose the rule', value: ctx.s.rule, choice: W4.RULES.concat(W4.RULES.includes(ctx.s.rule) ? [] : [ctx.s.rule]).map(r => [r, r]), ok: v => { ctx.s.rule = v; ctx.s.answer = null; ctx.s.answers = null; ctx.s.rev = { rule: true, left: true }; } }) },
    extras: () => `<button type="button" class="wy-tb w4-next" data-next="1" title="Show the next Out" aria-label="Next: show the next Out"><span>Next</span>${TK.util.icon('next')}</button>`,
    headClick(ctx, b) { if (b.dataset.next) def.next(ctx); },
    next(ctx) {
      const s = ctx.s, C = cells(s), i = C.findIndex((c, j) => (c.oq && !ctx.shown('o' + j)) || (c.iq && !ctx.shown('i' + j)));
      if (i < 0) { ctx.toast('Every box is shown'); return false; }
      ctx.act(() => { if (C[i].iq && !ctx.shown('i' + i)) s.rev['i' + i] = true; else s.rev['o' + i] = true; });
    },
    note(ctx) { const s = ctx.s; return ctx.shown('rule') ? `<span>In <b>${esc(ruleTxt(s))}</b> = Out</span>` : '<span>What is the rule?</span>'; },
    summary: ctx => { const s = ctx.s, C = cells(s); return { rule: s.rule, ins: C.map(c => c.iv), outs: C.map(c => c.ov), shown: Object.keys(s.rev).filter(k => s.rev[k]).sort(), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, C = cells(s), sel = ctx.sel || {}, w = cw(s), H = TY + 2 * CH + 20, rs = ctx.shown('rule'), rt = rs ? ruleTxt(s) : 'Rule: ?';
      let g = W4.txt(170, RY + RH / 2, 'IN', 30) + W2.arrow(212, RY + RH / 2, 292, RY + RH / 2, { w: 5, head: 18 }) + W2.arrow(608, RY + RH / 2, 688, RY + RH / 2, { w: 5, head: 18 }) + W4.txt(740, RY + RH / 2, 'OUT', 30);
      g += `<g data-rule="1"><rect class="w4-mach${sel.rule ? ' hi' : ''}${rs ? '' : ' q'}" x="300" y="${RY}" width="300" height="${RH}" rx="20"${s.col.rule ? ` style="fill:${s.col.rule}"` : ''}/>${W4.txt(450, RY + RH / 2 + 2, rt, W4.fitSize(rt, 280, 40), rs ? 'w4-t' : 'w4-tq')}</g>`;
      g += `<rect class="w4-rin" x="${LX}" y="${TY}" width="${LW}" height="${CH}"/>${W4.txt(LX + LW / 2, TY + CH / 2, 'In', 30)}<rect class="w4-rout" x="${LX}" y="${TY + CH}" width="${LW}" height="${CH}"/>${W4.txt(LX + LW / 2, TY + CH * 1.5, 'Out', 30)}`;
      C.forEach((c, i) => {
        const x = LX + LW + i * w, col = s.col['c' + i], st = col ? ` style="fill:${col}"` : '', hi = sel.cell && sel.cell.slice(1) == i ? ' hi' : '';
        const cell = (key, y, q, val) => { const on = !q || ctx.shown(key); return `<g data-cell="${key}"><rect class="w4-rc${hi}${q && !on ? ' q' : ''}" x="${x}" y="${y}" width="${w}" height="${CH}"${st}/>` +
          W4.txt(x + w / 2, y + CH / 2 + 1, on ? val : '?', W4.fitSize(on ? val : '?', w, 34), q ? (on ? 'w4-tok' : 'w4-tq') : 'w4-t') + '</g>'; };
        g += cell('i' + i, TY, c.iq, c.iv) + cell('o' + i, TY + CH, c.oq, c.ov);
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Rule table">${g}</svg>`;
      size(ctx, W, H);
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
    cellActs(ctx, key) {
      const s = ctx.s, i = +key.slice(1), C = cells(s), c = C[i], q = key[0] === 'i' ? c.iq : c.oq; ctx.sel = { cell: key };
      return { title: (key[0] === 'i' ? 'In: ' + c.iv : 'Out: ' + c.ov), acts: [
        { id: 'hide', ic: 'eyeoff', label: 'Hide it', hint: 'It shows ? again', pri: q, dis: !q, why: 'This number is given', run: () => { s.rev[key] = false; s.all = false; } },
        { id: 'next', ic: 'next', label: 'Next ▶', hint: 'Show the next ? box', pri: !q, run: () => { const j = C.findIndex((cc, k) => (cc.oq && !ctx.shown('o' + k)) || (cc.iq && !ctx.shown('i' + k))); if (j < 0) { ctx.toast('Every box is shown'); return false; } if (C[j].iq && !ctx.shown('i' + j)) s.rev['i' + j] = true; else s.rev['o' + j] = true; } },
        { id: 'add', ic: 'plus', label: 'Add a column', hint: 'The next In number', dis: s.ins.length >= 10, why: 'Up to 10 columns', run: () => this.addCol(ctx) },
        W2.colAct(() => s.col['c' + i] || null, cc => this.setCol(ctx, 'c' + i, cc), 'Colour this column')] };
    },
    ruleActs(ctx) {
      const s = ctx.s, on = ctx.shown('rule'); ctx.sel = { rule: true };
      return { title: on ? 'Rule: ' + ruleTxt(s) : 'The rule', acts: [
        { id: 'show', ic: on ? 'eyeoff' : 'eye', label: on ? 'Hide the rule' : 'Show the rule', hint: on ? 'Find the rule from the numbers' : 'Check your rule', pri: !on, run: () => { s.rev.rule = !on; if (on) s.all = false; } },
        { id: 'next', ic: 'next', label: 'Next ▶', hint: 'Or drag an In number into the rule', pri: on, run: () => { def.next(ctx); return false; } },
        W2.colAct(() => s.col.rule || null, c => this.setCol(ctx, 'rule', c), 'Colour the rule')] };
    },
    tap(ctx, el, at) {
      TK.closePops(); const s = ctx.s;
      const c = el.closest && el.closest('[data-cell]'), r = el.closest && el.closest('[data-rule]');
      if (c) {
        const key = c.dataset.cell, i = +key.slice(1), C = cells(s), q = key[0] === 'i' ? C[i].iq : C[i].oq;
        if (q && !ctx.shown(key)) return ctx.act(() => { s.rev[key] = true; });       // a ? box: show it (nothing is lost)
        ctx.sel = { cell: key }; ctx.draw(); return ctx.bubble(at, () => this.cellActs(ctx, key));
      }
      if (r) { ctx.sel = { rule: true }; ctx.draw(); return ctx.bubble(at, () => this.ruleActs(ctx)); }
    },
    mount(ctx) {
      const into = p => (p[1] > RY && p[1] < RY + RH && p[0] > 300 && p[0] < 600) || p[1] > TY + CH;
      W1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-cell^="i"]'); return c ? { i: +c.dataset.cell.slice(1) } : null; },
        over: (ref, p) => into(p) ? { text: 'Work it out', go: true } : { text: 'Drag into the rule' },
        drop: (ref, p) => {
          if (!into(p)) return ctx.draw();
          const C = cells(ctx.s); if (!C[ref.i].oq) { ctx.toast('Out is given: ' + C[ref.i].ov); return ctx.draw(); }
          if (ctx.shown('o' + ref.i)) { ctx.toast('Out: ' + C[ref.i].ov); return ctx.draw(); }
          ctx.act(() => { ctx.s.rev['o' + ref.i] = true; });
        },
        noRing: () => true,
      });
    },
    cellC(ctx, key) { const s = ctx.s, i = Math.min(+key.slice(1), s.ins.length - 1); return P2S(ctx, cx(s, i), key[0] === 'i' ? TY + CH / 2 : TY + CH * 1.5); },
    firstQ(ctx) { const s = ctx.s, C = cells(s), i = C.findIndex(c => c.oq); return 'o' + Math.max(0, i); },
    help: [
      { demo: 'drag', say: 'Drag an In number into the rule to work out its Out.', show: ctx => ({ pts: [def.cellC(ctx, 'i' + def.firstQ(ctx).slice(1)), P2S(ctx, 450, RY + RH / 2)] }) },
      { demo: 'tap', say: 'Tap a ? box to show the number.', show: ctx => ({ tap: true, pts: [def.cellC(ctx, def.firstQ(ctx))] }) },
      { demo: 'tap', say: 'Tap the rule to hide or show it.', show: ctx => ({ tap: true, pts: [P2S(ctx, 450, RY + RH / 2)] }) },
      { demo: 'field', say: 'Tap the rule at the top to change it.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="rule"]')] }) },
    ],
    tips: ['Ask "What is the rule? How do you know?" Hide the rule (hideRule) and show two Outs first.',
      'Next ▶ shows the next Out: predict it before tapping.',
      'Add a column to test a prediction with a new In number.',
      'Two-step rules (× 5 + 2) work: say "times 5, then add 2".'],
    coach: [
      { at: ctx => { const p = def.cellC(ctx, 'i0'); return p && { left: p[0] - 40, top: p[1] - 36, right: p[0] + 40, bottom: p[1] + 36, width: 80, height: 72 }; }, say: 'Drag an In number into the rule.', side: 'below' },
      { at: ctx => R2S(ctx, 300, RY, 300, RH), say: 'Tap the rule to see what you can do.', side: 'below' },
      HELPBTN],
    cells,
  };
  TK.define(def);
})();
