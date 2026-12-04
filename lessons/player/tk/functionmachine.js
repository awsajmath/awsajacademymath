/* Kit tool: function machine. Key and set-up keys as before: { k: 'functionmachine', input: 4 | "?", rules: ["× 3", "+ 2"] | "?"
   (or rule), output: "?" | 14, answer, answers }. A given In or Out that is the problem's answer loads as "?".
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a "?" (In, Out or a hidden rule) to show it; tap a box or a
   machine to pick it. Drag the In number into a machine = it comes out (Out shows); drag Out into a machine = run it
   backwards (In shows). Under the picture, for the picked part: In − / + (Out becomes a "?"), Out − / + (In becomes a "?"),
   or the machine's rule (+ − × ÷ and its number − / +), and Hide (?) / Show. Behind the gear: Machines − / + (1 to 3),
   Hide every rule / Show every rule. No readings: In, the rules and Out are on the picture. Show steps: each machine in
   turn (forwards, or backwards with the inverse), then the "?". */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { num, NS, P2S, R2S, elC, HELPBTN, size, fmt } = TK.util;
  /* laid out for its room (fluid): one row (In, the machines, Out), or, when that draws bigger, Out under the last machine
     (s._L); the boxes grow taller to fill a taller room (s._bh, the In / Out box height; a machine is 28 taller) */
  const BW = 150, AG = 64, LT = 46, AV = 60, BH0 = 112;
  const geo = s => {
    const n = s.rules.length, L = !!s._L, BH = s._bh || BH0, MH = BH + 28, cy = LT + MH / 2;
    const MW = L ? (n > 2 ? 170 : 220) : Math.min(230, (900 - 2 * BW - 40 - (n + 1) * AG) / n), mx = i => 20 + BW + AG + i * (MW + AG);
    if (!L) { const ox = 20 + BW + n * MW + (n + 1) * AG; return { n, L, BH, MH, cy, MW, mx, ox, oy: cy, W: ox + BW + 20, H: cy + MH / 2 + 10 }; }
    const ox = mx(n - 1) + MW / 2 - BW / 2, oy = cy + MH / 2 + AV + BH / 2;
    return { n, L, BH, MH, cy, MW, mx, ox, oy, W: mx(n - 1) + MW + 20, H: oy + BH / 2 + 10 };
  };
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
  const OPS = [['+', '+'], ['−', '−'], ['×', '×'], ['÷', '÷']];
  const opOf = r => { const o = W4.isQ(r) ? [] : W4.parseRule(r); return o.length === 1 ? [o[0][0] === '-' ? '−' : o[0][0] === '*' ? '×' : o[0][0] === '/' ? '÷' : o[0][0], o[0][1]] : null; };
  const N = v => { const x = num(v, NaN); return Number.isFinite(x) ? x : null; };
  const def = {
    key: 'functionmachine', title: 'Function machine', icon: '⚙', place: 'band', kit: 'Table', headH: 0, winId: 'p-functionmachine', ctrlAt: 'under', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.62, 900),
    init(cfg) {
      const rules = (Array.isArray(cfg.rules) ? cfg.rules : cfg.rules != null ? [cfg.rules] : cfg.rule != null ? [cfg.rule] : ['× 3']).slice(0, 3).map(String);
      const s = { inp: cfg.input != null ? cfg.input : 4, rules, out: cfg.output != null ? cfg.output : '?', answer: cfg.answer != null ? cfg.answer : null, answers: Array.isArray(cfg.answers) ? cfg.answers : null, hr: {}, rev: {} };
      const V = vals(s); if (!V.iq) s.rev.in = true; if (!V.oq) s.rev.out = true; rules.forEach((r, i) => { if (!V.rq[i]) s.rev['r' + i] = true; });
      return s;
    },
    fix(ctx) { ctx.s.hr = ctx.s.hr || {}; },
    // In, the rules and Out are all on the picture (a "?" until shown): no readings
    read: () => [],
    // the part under the picture's buttons: the picked one, else In (or Out when In is the "?")
    pick(ctx) { const s = ctx.s, sel = ctx.sel || {}; if (sel.box) return sel.box; if (sel.m != null && sel.m < s.rules.length) return 'm' + sel.m; return vals(s).iq ? 'out' : 'in'; },
    hid(ctx, k) { if (k[0] === 'm') { const i = +k.slice(1); return hidR(ctx.s, i) && !ctx.shown('r' + i); } return !ctx.shown(k); },
    controls(ctx) {
      const s = ctx.s, V = vals(s), k = this.pick(ctx), hid = this.hid(ctx, k), keep = () => { ctx.sel = k[0] === 'm' ? { m: +k.slice(1) } : { box: k }; };
      const out = [];
      if (k[0] === 'm') {
        const i = +k.slice(1), o = opOf(s.rules[i]);
        if (!hid && o) {
          const setR = (op, n) => { keep(); s.rules[i] = op + ' ' + fmt(n); delete s.hr[i]; this.fresh(s); };
          out.push({ t: 'seg', k: 'op', label: 'Machine ' + (i + 1), val: o[0], opts: OPS, pick: v => setR(v, (v === '÷' || v === '×') && !o[1] ? 1 : o[1]) },
            { t: 'step', k: 'rn', label: 'Number', val: o[1], min: o[0] === '÷' || o[0] === '×' ? 1 : 0, max: 100, inc: () => setR(o[0], o[1] + 1), dec: () => setR(o[0], o[1] - 1) });
        }
        out.push(hid ? { t: 'btn', k: 'show', label: 'Show the rule', html: 'Show', ic: 'eye', pri: true, run: () => { keep(); s.rev['r' + i] = true; } }
          : { t: 'btn', k: 'hide', label: 'Hide the rule (?)', html: 'Hide (?)', ic: 'eyeoff', run: () => { keep(); s.hr[i] = 1; s.rev['r' + i] = false; s.all = false; } });
      } else {
        const back = k === 'out', n = N(back ? V.outV : V.inV);
        if (!hid && n != null) out.push({ t: 'step', k: k, label: back ? 'Out' : 'In', val: n, min: 0, max: 1000,
          inc: () => { keep(); this.setIO(s, back, W4.r3(n + 1)); }, dec: () => { keep(); this.setIO(s, back, W4.r3(n - 1)); } });
        out.push(hid ? { t: 'btn', k: 'show', label: 'Show ' + (back ? 'Out' : 'In'), html: 'Show', ic: 'eye', pri: true, run: () => { keep(); s.rev[k] = true; } }
          : { t: 'btn', k: 'hide', label: 'Hide ' + (back ? 'Out' : 'In') + ' (?)', html: 'Hide (?)', ic: 'eyeoff', run: () => { keep(); s.rev[k] = false; s.all = false; } });
      }
      const allHid = s.rules.every((r, i) => hidR(s, i) && !ctx.shown('r' + i));
      out.push({ t: 'step', k: 'mach', label: 'Machines', val: s.rules.length, min: 1, max: 3, opt: true,
        inc: () => { s.rules.push('+ 1'); s.rev['r' + (s.rules.length - 1)] = true; this.fresh(s); },
        dec: () => { const j = s.rules.length - 1; s.rules.pop(); delete s.hr[j]; delete s.rev['r' + j]; if (ctx.sel && ctx.sel.m === j) ctx.sel = null; this.fresh(s); } },
        { t: 'btn', k: 'hideall', label: allHid ? 'Show every rule' : 'Hide every rule', ic: allHid ? 'eye' : 'eyeoff', opt: true,
          run: () => { s.rules.forEach((r, i) => { if (allHid) s.rev['r' + i] = true; else { if (!W4.isQ(r)) s.hr[i] = 1; s.rev['r' + i] = false; } }); if (!allHid) s.all = false; } });
      return out;
    },
    // a changed rule: the end that was worked out becomes a "?" again (predict, then check)
    fresh(s) { s.answer = s.answers = null; if (!W4.isQ(s.inp) && N(s.inp) != null) { s.out = '?'; s.rev.out = false; } else if (N(s.out) != null) { s.inp = '?'; s.rev.in = false; } },
    setIO(s, back, v) { s.answer = s.answers = null; if (back) { s.out = v; s.inp = '?'; s.rev.out = true; s.rev.in = false; } else { s.inp = v; s.out = '?'; s.rev.in = true; s.rev.out = false; } },
    // what the model shows (tools_touch_test): In, each rule and Out when on show
    shows(ctx) {
      const s = ctx.s, V = vals(s), out = [];
      if (!this.hid(ctx, 'in')) out.push(V.inV);
      s.rules.forEach((r, i) => { if (!hidR(s, i) || ctx.shown('r' + i)) out.push(V.rV[i]); });
      if (!this.hid(ctx, 'out')) out.push(V.outV);
      return out;
    },
    // a given In or Out that is the problem's answer becomes the "?"
    hideAnswer(cfg, A) {
      const q = v => v != null && !W4.isQ(v) && A.hit(v);
      if (q(cfg.output)) { if (cfg.answer == null) cfg.answer = cfg.output; cfg.output = '?'; }
      else if (q(cfg.input)) { if (cfg.answer == null) cfg.answer = cfg.input; cfg.input = '?'; }
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one box a step, lit: In, then each machine with the number so far (6 × 2 = 12), then Out;
    // backwards (In the "?"): Out, each machine undone, the last one first, then In; a hidden rule: In, Out, then the rule
    steps(ctx) {
      const s = ctx.s, V = vals(s), ops = s.rules.map(r => W4.isQ(r) ? null : W4.parseRule(r));
      const BX = k => `[data-box="${k}"] rect`, M = i => `[data-m="${i}"] .w4-mach`, showR = S => s.rules.forEach((r, i) => { S.rev['r' + i] = true; });
      const ri = V.rq.findIndex(Boolean);
      if (ri >= 0 || !ops.every(o => o && o.length)) {
        return [{ say: `In is ${V.inV}.`, hi: BX('in'), run: S => { S.rev.in = true; } },
          { say: `Out is ${V.outV}. What does the machine do?`, hi: BX('out'), run: S => { S.rev.out = true; } },
          { say: `The rule is ${V.rV.join(', then ')}.`, hi: s.rules.map((r, i) => M(i)), run: showR }];
      }
      const out = [], f = x => fmt(W4.r3(x));
      if (V.iq) {
        let v = N(V.outV); if (v == null) return [];
        out.push({ say: `Out is ${V.outV}. Undo each machine, the last one first.`, hi: BX('out'), run: S => { S.rev.out = true; showR(S); } });
        for (let i = ops.length - 1; i >= 0; i--) { const inv = W4.inverse(ops[i]), w = W4.applyRule(inv, v); out.push({ say: `Undo ${V.rV[i]}: ${f(v)} ${W4.opTxt(inv)} = ${f(w)}.`, hi: M(i), run: null }); v = w; }
        out.push({ say: `In is ${V.inV}.`, hi: BX('in'), run: S => { S.rev.in = true; } });
        return out;
      }
      let v = N(V.inV); if (v == null) return [];
      out.push({ say: `Put ${V.inV} in.`, hi: BX('in'), run: S => { S.rev.in = true; showR(S); } });
      ops.forEach((o, i) => { const w = W4.applyRule(o, v); out.push({ say: `${f(v)} ${W4.opTxt(o)} = ${f(w)}.`, hi: M(i), run: null }); v = w; });
      out.push({ say: `Out is ${V.outV}.`, hi: BX('out'), run: S => { S.rev.out = true; } });
      return out;
    },
    summary: ctx => { const s = ctx.s, V = vals(s); return { input: V.inV, rules: V.rV, output: V.outV, shown: Object.keys(s.rev).filter(k => s.rev[k]).sort(), hidden: Object.keys(s.hr).map(Number), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, V = vals(s), pk = this.pick(ctx), rm = ctx.room();
      // the layout that draws biggest in this room (one row, or Out under the last machine), then taller boxes to fill it
      const set = (L, bh) => { ['_L', '_bh'].forEach((k, j) => Object.defineProperty(s, k, { value: j ? bh : L, writable: true, configurable: true, enumerable: false })); return geo(s); };
      const ok = rm.w > 40 && rm.h > 40, kOf = G => Math.min(rm.w / G.W, rm.h / G.H);
      const L = ok && s.rules.length > 1 && kOf(set(true, BH0)) > kOf(set(false, BH0)) * 1.05;
      let G = set(L, BH0);
      if (ok) { const Ht = G.W * rm.h / rm.w; if (Ht > G.H) G = set(L, Math.min(L ? 170 : 220, BH0 + (Ht - G.H) / (L ? 2 : 1))); }
      const BH = G.BH, MH = G.MH, CY = G.cy, kz = Math.min(1.5, BH / BH0);
      const box = (key, x, y, val, q, cls, lab, side) => { const on = !this.hid(ctx, key), t = on ? val : '?', c = s.col[key];
        return (side ? W4.txt(x - 14, y, lab, 26, 'w4-lab', 'end') : W4.txt(x + BW / 2, y - BH / 2 - 24, lab, 26, 'w4-lab')) + `<g data-box="${key}"><rect class="w4-io ${cls}${pk === key ? ' hi' : ''}${!on ? ' q' : ''}" x="${x}" y="${y - BH / 2}" width="${BW}" height="${BH}" rx="16"${c ? ` style="fill:${c}"` : ''}/>` +
          W4.txt(x + BW / 2, y + 2, t, W4.fitSize(t, BW - 16, 52 * kz), q ? (on ? 'w4-tok' : 'w4-tq') : on ? 'w4-t' : 'w4-tq') + '</g>'; };
      let g = box('in', 20, CY, V.inV, V.iq, 'w4-rin', 'IN');
      s.rules.forEach((r, i) => {
        const x = G.mx(i), on = !hidR(s, i) || ctx.shown('r' + i), t = on ? V.rV[i] : '?', c = s.col['m' + i];
        g += W2.arrow(x - AG + 6, CY, x - 6, CY, { w: 5, head: 18 });
        g += `<g data-m="${i}"><rect class="w4-mach${pk === 'm' + i ? ' hi' : ''}${on ? '' : ' q'}" x="${x}" y="${CY - MH / 2}" width="${G.MW}" height="${MH}" rx="20"${c ? ` style="fill:${c}"` : ''}/>` +
          `<circle class="w4-gear" cx="${x + 22}" cy="${CY - MH / 2 + 22}" r="9"/><circle class="w4-gear" cx="${x + G.MW - 22}" cy="${CY + MH / 2 - 22}" r="9"/>` +
          W4.txt(x + G.MW / 2, CY + 2, t, W4.fitSize(t, G.MW - 30, 48 * kz), on ? (W4.isQ(s.rules[i]) ? 'w4-tok' : 'w4-t') : 'w4-tq') + '</g>';
      });
      if (G.L) { const ax = G.ox + BW / 2; g += W2.arrow(ax, CY + MH / 2 + 6, ax, G.oy - BH / 2 - 6, { w: 5, head: 18 }); }
      else g += W2.arrow(G.ox - AG + 6, CY, G.ox - 6, CY, { w: 5, head: 18 });
      g += box('out', G.ox, G.oy, V.outV, V.oq, 'w4-rout', 'OUT', G.L);
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Function machine">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    run(ctx, back) {
      const s = ctx.s, V = vals(s), key = back ? 'in' : 'out';
      if (!this.hid(ctx, key)) { ctx.toast(back ? 'In: ' + V.inV : 'Out: ' + V.outV); return false; }
      s.rev[key] = true; ctx.toast(`In ${V.inV}, out ${V.outV}`);
    },
    parts: '[data-box], [data-m]',
    partLabel: (ctx, el) => el.dataset.box ? (el.dataset.box === 'in' ? 'The In number' : 'The Out number') : 'Machine ' + (+el.dataset.m + 1),
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-box], .wyt [data-m]'); return c ? (c.dataset.box || 'm' + c.dataset.m) : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^(in|out|m[0-2])$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a "?" shows; else the box or machine is picked (its buttons under the picture)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const b = el.closest && el.closest('[data-box]'), m = el.closest && el.closest('[data-m]');
      if (b) { const k = b.dataset.box; if (this.hid(ctx, k)) return ctx.act(() => { s.rev[k] = true; ctx.sel = { box: k }; }); ctx.sel = { box: k }; return ctx.draw(); }
      if (m) { const i = +m.dataset.m; if (hidR(s, i) && !ctx.shown('r' + i)) return ctx.act(() => { s.rev['r' + i] = true; ctx.sel = { m: i }; }); ctx.sel = { m: i }; return ctx.draw(); }
    },
    mount(ctx) {
      const inM = p => { const G = geo(ctx.s); for (let i = 0; i < G.n; i++) { const x = G.mx(i); if (p[0] > x - 20 && p[0] < x + G.MW + 20 && p[1] > G.cy - G.MH / 2 - 20 && p[1] < G.cy + G.MH / 2 + 20) return true; } return false; };
      W1.gestures(ctx, {
        grab: el => { const b = el.closest && el.closest('[data-box]'); return b && !this.hid(ctx, b.dataset.box) ? { k: b.dataset.box } : null; },
        over: (ref, p) => inM(p) ? { text: ref.k === 'in' ? 'Put it in' : 'Run it backwards', go: true } : { text: 'Drag into a machine' },
        drop: (ref, p) => { if (!inM(p)) return ctx.draw(); ctx.act(() => this.run(ctx, ref.k === 'out')); },
        noRing: () => true,
      });
    },
    boxC(ctx, k) { const G = geo(ctx.s); return P2S(ctx, (k === 'in' ? 20 : G.ox) + BW / 2, k === 'in' ? G.cy : G.oy); },
    machC(ctx, i) { const G = geo(ctx.s); return P2S(ctx, G.mx(i) + G.MW / 2, G.cy); },
    help: [
      { demo: 'drag', say: 'Drag the In number into the machine. Out comes the answer.', show: ctx => ({ pts: [def.boxC(ctx, 'in'), def.machC(ctx, 0)] }) },
      { demo: 'tap', say: 'Tap a ? to show it.', show: ctx => ({ tap: true, pts: [def.boxC(ctx, 'out')] }) },
      { demo: 'tap', say: 'Tap a machine, then change its rule with the buttons under the picture.', show: ctx => ({ tap: true, pts: [def.machC(ctx, 0)] }) },
      { demo: 'step', say: 'Use In − and + to put in a new number.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="in"][data-cd="1"]')] }) },
    ],
    tips: ['Predict first: "4 goes in, × 3 then + 2. What comes out?" Then drag In into the machine.',
      'Hide the rule (tap the machine, then Hide) and show In and Out: students find the rule.',
      'Run it backwards: tap Out and use Out − / +; In becomes a ? to find (the inverse operations).',
      'The gear adds a machine for two-step rules, or hides every rule.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, 20, G.cy - G.BH / 2, BW, G.BH); }, say: 'Drag the In number into the machine.', side: 'below' },
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, G.mx(0), G.cy - G.MH / 2, G.MW, G.MH); }, say: 'Tap the machine to change its rule.', side: 'below' },
      HELPBTN],
    vals,
  };
  TK.define(def);
})();
