/* Kit tool: function machine. Key and set-up keys as before: { k: 'functionmachine', input: 4 | "?", rules: ["× 3", "+ 2"] | "?"
   (or rule), output: "?" | 14, answer, answers }. Gestures: drag the In number into a machine = it comes out (the Out shows);
   drag the Out number back into a machine = run it backwards (the In shows); tap a ? to show it; tap In or Out -> bubble
   (put it in, change it, colour); tap a machine -> bubble (hide / show the rule, change it, add a machine, colour).
   Header: In · each rule · Out (the answer, ? until shown). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { num, NS, P2S, R2S, elC, HELPBTN, size, fmt } = TK.util;
  const BW = 140, AG = 64, CY = 150, H = 260;
  const geo = s => { const n = s.rules.length, MW = Math.min(230, (900 - 2 * BW - 40 - (n + 1) * AG) / n), Wd = 20 + 2 * BW + n * MW + (n + 1) * AG + 20; return { n, MW, W: Math.max(900, Wd), mx: i => 20 + BW + AG + i * (MW + AG), ox: 20 + BW + n * MW + (n + 1) * AG }; };
  function vals(s) {
    const rq = s.rules.map(W4.isQ), iq = W4.isQ(s.inp), oq = s.out == null || s.out === '' || W4.isQ(s.out);
    const ops = s.rules.map(r => W4.isQ(r) ? null : W4.parseRule(r)), all = ops.every(Boolean) ? [].concat(...ops) : null;
    const nq = (iq ? 1 : 0) + (oq ? 1 : 0) + rq.filter(Boolean).length;
    const ans = (i, v) => Array.isArray(s.answers) && s.answers.length && nq === 1 ? s.answers.join(' or ') : s.answer != null && nq === 1 ? String(s.answer) : Array.isArray(s.answers) && s.answers[i] != null ? String(s.answers[i]) : v;
    const iv = num(s.inp, NaN), ov = num(s.out, NaN);
    const inV = iq ? ans(0, all && Number.isFinite(ov) ? fmt(W4.r3(W4.applyRule(W4.inverse(all), ov))) : '?') : String(s.inp);
    const outV = oq ? ans(0, all && Number.isFinite(iv) ? fmt(W4.r3(W4.applyRule(all, iv))) : '?') : String(s.out);
    const rV = s.rules.map((r, i) => rq[i] ? ans(i, '?') : (ops[i].length ? W4.opTxt(ops[i]) : String(r)));
    return { iq, oq, rq, inV, outV, rV };
  }
  const hidR = (s, i) => W4.isQ(s.rules[i]) || !!s.hr[i];
  const def = {
    key: 'functionmachine', title: 'Function machine', icon: '⚙', place: 'band', kit: 'Table', headH: 0, winId: 'p-functionmachine',
    winW: (ctx, AW) => Math.min(AW * 0.62, 900),
    init(cfg) {
      const rules = (Array.isArray(cfg.rules) ? cfg.rules : cfg.rules != null ? [cfg.rules] : cfg.rule != null ? [cfg.rule] : ['× 3']).slice(0, 3).map(String);
      const s = { inp: cfg.input != null ? cfg.input : 4, rules, out: cfg.output != null ? cfg.output : '?', answer: cfg.answer != null ? cfg.answer : null, answers: Array.isArray(cfg.answers) ? cfg.answers : null, hr: {}, rev: {} };
      const V = vals(s); if (!V.iq) s.rev.in = true; if (!V.oq) s.rev.out = true; rules.forEach((r, i) => { if (!V.rq[i]) s.rev['r' + i] = true; });
      return s;
    },
    fix(ctx) { ctx.s.hr = ctx.s.hr || {}; },
    read(ctx) {
      const s = ctx.s, V = vals(s);
      return [{ k: 'in', label: 'In', val: V.inV }].concat(s.rules.map((r, i) => ({ k: 'r' + i, label: s.rules.length > 1 ? 'Rule ' + (i + 1) : 'Rule', val: V.rV[i], small: s.rules.length > 1 })), [{ k: 'out', label: 'Out', val: V.outV, big: true }]);
    },
    edit: Object.assign({
      in: ctx => ({ title: 'The In number', value: '', dot: true, ok: v => { const s = ctx.s; s.inp = v; s.out = '?'; s.answer = s.answers = null; s.rev = def.keep(ctx, ['out']); } }),
      out: ctx => ({ title: 'The Out number (run it backwards)', value: '', dot: true, ok: v => { const s = ctx.s; s.out = v; s.inp = '?'; s.answer = s.answers = null; s.rev = def.keep(ctx, ['in']); } }),
    }, ...[0, 1, 2].map(i => ({ ['r' + i]: ctx => ({ title: 'Choose rule ' + (i + 1), value: ctx.s.rules[i], choice: W4.RULES.map(r => [r, r]), ok: v => { const s = ctx.s; if (i >= s.rules.length) return false; s.rules[i] = v; delete s.hr[i]; s.answer = s.answers = null; if (!W4.isQ(s.inp) && W4.isQ(s.out)) s.rev.out = false; } }) }))),
    keep(ctx, hide) { const r = Object.assign({}, ctx.s.rev); hide.forEach(k => { r[k] = false; }); ['in', 'out'].forEach(k => { if (!hide.includes(k)) r[k] = true; }); return r; },
    summary: ctx => { const s = ctx.s, V = vals(s); return { input: V.inV, rules: V.rV, output: V.outV, shown: Object.keys(s.rev).filter(k => s.rev[k]).sort(), hidden: Object.keys(s.hr).map(Number), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, V = vals(s), G = geo(s), sel = ctx.sel || {};
      const box = (key, x, val, q, cls, lab) => { const on = ctx.shown(key), t = on ? val : '?', c = s.col[key];
        return W4.txt(x + BW / 2, CY - 88, lab, 26, 'w4-lab') + `<g data-box="${key}"><rect class="w4-io ${cls}${sel.box === key ? ' hi' : ''}${q && !on ? ' q' : ''}" x="${x}" y="${CY - 50}" width="${BW}" height="100" rx="16"${c ? ` style="fill:${c}"` : ''}/>` +
          W4.txt(x + BW / 2, CY + 2, t, W4.fitSize(t, BW, 44), q ? (on ? 'w4-tok' : 'w4-tq') : 'w4-t') + '</g>'; };
      let g = box('in', 20, V.inV, V.iq, 'w4-rin', 'IN');
      s.rules.forEach((r, i) => {
        const x = G.mx(i), on = !hidR(s, i) || ctx.shown('r' + i), t = on ? V.rV[i] : '?', c = s.col['m' + i];
        g += W2.arrow(x - AG + 6, CY, x - 6, CY, { w: 5, head: 18 });
        g += `<g data-m="${i}"><rect class="w4-mach${sel.m === i ? ' hi' : ''}${on ? '' : ' q'}" x="${x}" y="${CY - 66}" width="${G.MW}" height="132" rx="20"${c ? ` style="fill:${c}"` : ''}/>` +
          `<circle class="w4-gear" cx="${x + 22}" cy="${CY - 44}" r="9"/><circle class="w4-gear" cx="${x + G.MW - 22}" cy="${CY + 44}" r="9"/>` +
          W4.txt(x + G.MW / 2, CY + 2, t, W4.fitSize(t, G.MW - 30, 42), on ? (W4.isQ(s.rules[i]) ? 'w4-tok' : 'w4-t') : 'w4-tq') + '</g>';
      });
      g += W2.arrow(G.ox - AG + 6, CY, G.ox - 6, CY, { w: 5, head: 18 });
      g += box('out', G.ox, V.outV, V.oq, 'w4-rout', 'OUT');
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${H}" xmlns="${NS}" role="img" aria-label="Function machine">${g}</svg>`;
      size(ctx, G.W, H);
    },
    run(ctx, back) {
      const s = ctx.s, V = vals(s), key = back ? 'in' : 'out', q = back ? V.iq : V.oq;
      if (!q) { ctx.toast(back ? 'In is given: ' + V.inV : 'Out is given: ' + V.outV); return false; }
      if (ctx.shown(key)) { ctx.toast(back ? 'In: ' + V.inV : 'Out: ' + V.outV); return false; }
      s.rev[key] = true; ctx.toast(`In ${V.inV}, out ${V.outV}`);
    },
    clickField(ctx, k) { setTimeout(() => { const q = () => ctx.v.vals.querySelector(`[data-k="${k}"]`); if (q() && !ctx.shown(k)) q().click(); if (q()) q().click(); }, 0); return false; },
    parts: '[data-box], [data-m]',
    partLabel: (ctx, el) => el.dataset.box ? (el.dataset.box === 'in' ? 'The In number' : 'The Out number') : 'Machine ' + (+el.dataset.m + 1),
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-box], .wyt [data-m]'); return c ? (c.dataset.box || 'm' + c.dataset.m) : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^(in|out|m[0-2])$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    boxActs(ctx, key) {
      const s = ctx.s, V = vals(s), back = key === 'out'; ctx.sel = { box: key };
      return { title: (back ? 'Out: ' : 'In: ') + (ctx.shown(key) ? (back ? V.outV : V.inV) : '?'), acts: [
        { id: 'go', ic: 'next', label: back ? 'Run it backwards' : 'Put it in the machine', hint: back ? 'Or drag Out into a machine' : 'Or drag In into a machine', pri: true, run: () => this.run(ctx, back) },
        { id: 'chg', ic: 'mark', label: 'Change the number', hint: 'Type a new ' + (back ? 'Out' : 'In') + ' number', close: true, run: () => this.clickField(ctx, key) },
        W2.colAct(() => s.col[key] || null, c => this.setCol(ctx, key, c), 'Colour this box')] };
    },
    machActs(ctx, i) {
      const s = ctx.s, q = W4.isQ(s.rules[i]), on = !hidR(s, i) || ctx.shown('r' + i); ctx.sel = { m: i };
      return { title: on ? 'Rule: ' + vals(s).rV[i] : 'Rule ' + (i + 1) + ': ?', acts: [
        { id: 'hide', ic: on ? 'eyeoff' : 'eye', label: on ? 'Hide the rule' : 'Show the rule', hint: on ? 'Find the rule from In and Out' : 'Check the rule', pri: true, run: () => { if (on) { if (!q) s.hr[i] = 1; s.rev['r' + i] = false; s.all = false; } else s.rev['r' + i] = true; } },
        { id: 'chg', ic: 'mark', label: 'Change the rule', hint: 'Pick a new rule', close: true, run: () => this.clickField(ctx, 'r' + i) },
        s.rules.length < 3 ? { id: 'more', ic: 'plus', label: 'Add a machine', hint: 'A second step: + 1', run: () => { s.rules.push('+ 1'); s.rev['r' + (s.rules.length - 1)] = true; s.answer = s.answers = null; if (W4.isQ(s.out)) s.rev.out = false; } }
          : { id: 'less', ic: 'minus', label: 'Take a machine away', hint: 'Back to 2 steps', run: () => { s.rules.pop(); delete s.hr[2]; s.answer = s.answers = null; } },
        W2.colAct(() => s.col['m' + i] || null, c => this.setCol(ctx, 'm' + i, c), 'Colour this machine')] };
    },
    tap(ctx, el, at) {
      TK.closePops(); const s = ctx.s, V = vals(s);
      const b = el.closest && el.closest('[data-box]'), m = el.closest && el.closest('[data-m]');
      if (b) { const k = b.dataset.box, q = k === 'in' ? V.iq : V.oq; if (q && !ctx.shown(k)) return ctx.act(() => { s.rev[k] = true; }); ctx.sel = { box: k }; ctx.draw(); return ctx.bubble(at, () => this.boxActs(ctx, k)); }
      if (m) { const i = +m.dataset.m; if (hidR(s, i) && !ctx.shown('r' + i)) return ctx.act(() => { s.rev['r' + i] = true; }); ctx.sel = { m: i }; ctx.draw(); return ctx.bubble(at, () => this.machActs(ctx, i)); }
    },
    mount(ctx) {
      const inM = p => { const G = geo(ctx.s); for (let i = 0; i < G.n; i++) { const x = G.mx(i); if (p[0] > x - 20 && p[0] < x + G.MW + 20 && p[1] > CY - 90 && p[1] < CY + 90) return true; } return false; };
      W1.gestures(ctx, {
        grab: el => { const b = el.closest && el.closest('[data-box]'); return b && ctx.shown(b.dataset.box) ? { k: b.dataset.box } : null; },
        over: (ref, p) => inM(p) ? { text: ref.k === 'in' ? 'Put it in' : 'Run it backwards', go: true } : { text: 'Drag into a machine' },
        drop: (ref, p) => { if (!inM(p)) return ctx.draw(); ctx.act(() => this.run(ctx, ref.k === 'out')); },
        noRing: () => true,
      });
    },
    boxC(ctx, k) { const G = geo(ctx.s); return P2S(ctx, (k === 'in' ? 20 : G.ox) + BW / 2, CY); },
    machC(ctx, i) { const G = geo(ctx.s); return P2S(ctx, G.mx(i) + G.MW / 2, CY); },
    help: [
      { demo: 'drag', say: 'Drag the In number into the machine. Out comes the answer.', show: ctx => ({ pts: [def.boxC(ctx, 'in'), def.machC(ctx, 0)] }) },
      { demo: 'tap', say: 'Tap a ? to show it.', show: ctx => ({ tap: true, pts: [def.boxC(ctx, 'out')] }) },
      { demo: 'tap', say: 'Tap a machine to hide, change or add a rule.', show: ctx => ({ tap: true, pts: [def.machC(ctx, 0)] }) },
      { demo: 'field', say: 'Tap In at the top to put in a new number.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="in"]')] }) },
    ],
    tips: ['Predict first: "4 goes in, × 3 then + 2. What comes out?" Then drag In into the machine.',
      'Hide the rule (tap the machine) and show In and Out: students find the rule.',
      'Run it backwards: tap Out, Change the number, and find what went in (the inverse operations).',
      'Add a machine for two-step rules.'],
    coach: [
      { at: ctx => R2S(ctx, 20, CY - 50, BW, 100), say: 'Drag the In number into the machine.', side: 'below' },
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, G.mx(0), CY - 66, G.MW, 132); }, say: 'Tap the machine to see what you can do.', side: 'below' },
      HELPBTN],
    vals,
  };
  TK.define(def);
})();
