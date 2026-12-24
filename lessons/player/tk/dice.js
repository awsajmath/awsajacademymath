/* Kit tool: dice. Key and set-up keys as before: { k: 'dice', n: 1 | 2, value, values: [a, b], doubles: true, sides: 6 | 9 | 10 | 12,
   numerals: true }. On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a die = roll it; drag (flick) a die = roll
   it. Under the picture: Roll (every die), 1 die | 2 dice, and how many dots (1 die) or the total (2 dice), a "?" to show.
   Behind the gear: First die − / +, Second die − / +, Sides (1-6 | 1-9 | 0-9 | 1-12), Dots | Numbers, Doubles On | Off.
   Show steps: count the dots (1 die); the first die, count on the second, the total (2 dice). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { clamp, int, NS, P2S, R2S, elC, HELPBTN, size, grade } = TK.util;
  const S = 220, GAP = 80, PAD = 20, Y = PAD;
  const lo = s => s.sides === 10 ? 0 : 1, hi = s => s.sides === 10 ? 9 : s.sides;
  const rnd = s => lo(s) + Math.floor(Math.random() * (hi(s) - lo(s) + 1));
  // the drawing is as wide as the dice, no wider: the picture fills the tool
  const Wd = s => s.n * S + (s.n - 1) * GAP + PAD * 2, H = S + PAD * 2;
  const x0 = () => PAD;
  const total = s => s.n === 2 ? s.v[0] + s.v[1] : s.v[0];
  const PIPS = () => (W4.T2().PIPS || {});
  // Show me: the dots on the dice, counted; a sum with a number above 6 is done with the kit's counters
  const DICEG = { plain: true, fs: D => D.lay === 'free' ? 29 : 0, pic: (c, t, D) => `<circle r="${D.lay === 'free' ? S * 0.1 : 38}" fill="${c || '#1d2733'}"/>` };
  const def = {
    demo(ctx, P) {
      const C = window.AwsajCount, s = ctx.start ? JSON.parse(ctx.start) : ctx.s, OWN = s.n === 2 ? { a: s.v[0], b: s.v[1] } : { n: s.v[0] }, J = C.jobs(P, OWN)[0], SP = C.SP, PP = PIPS(); if (!J) return null;
      const n2 = J.kind === 'sum' && J.op === '+' || J.kind === 'double' || J.kind === 'one' && J.w === 'more' || J.kind === 'match' && J.dl, a = J.kind === 'count' ? J.n : J.kind === 'one' ? J.n : J.a, b = J.kind === 'one' ? 1 : J.kind === 'double' ? J.a : J.b;
      const vs = J.kind === 'count' ? (s.n === 2 && s.v[0] + s.v[1] === J.n ? s.v.slice(0, 2) : s.v[0] === J.n ? [J.n] : null) : n2 ? [a, b] : null;
      if (!vs || J.role === 'a' || J.same || J.tf != null || vs.some(x => !PP[x] || x < 1 || x > 6)) return C.things(ctx, P, ['dot', 'dots'], null, { set: OWN });
      const pts = [], w = []; vs.forEach((x, i) => PP[x].forEach(([cc, rr]) => { pts.push([PAD + i * (S + GAP) + S * (0.24 + cc * 0.26), Y + S * (0.24 + rr * 0.26)]); w.push(i); })); const W = vs.length * S + (vs.length - 1) * GAP + PAD * 2;
      const bg = vs.map((x, i) => `<rect class="w4-die" x="${PAD + i * (S + GAP)}" y="${Y}" width="${S}" height="${S}" rx="${S * 0.16}"/>`).join('') + (vs.length === 2 && J.kind !== 'match' ? `<text class="w4-t" x="${W / 2}" y="${Y + S / 2 + 4}" font-size="72" text-anchor="middle" dominant-baseline="middle">+</text>` : '');
      const mk = f => ({ lay: 'free', W, H, pts, bg, it: pts.map((q, i) => Object.assign({ id: i, at: i, c: '' }, f && f(i, w[i]))) }), t = vs.reduce((x, y) => x + y, 0), so = J.kind === 'sum' ? `<br>${C.so(J)}` : '';
      if (vs.length === 1) return C.fromScenes(J, [{ say: 'Look at the dots. Touch each dot once.', D: mk() }, { say: `Count: ${C.upto(1, t, 1)}.`, D: mk(i => ({ c: 'o', n: i + 1 })) }, { say: `There ${t === 1 ? 'is' : 'are'} ${SP('a', t)}.`, D: mk(i => ({ c: 'o', n: i + 1 })) }]);
      if (J.kind === 'match') return C.fromScenes(J, [{ say: `The first die has ${SP('o', vs[0])}.`, q: `How many orange dots? [[${vs[0]}]]`, D: mk((i, d) => ({ c: d ? '' : 'o' })) }, { say: `The second die has ${SP('g', vs[1])}.`, q: `How many green dots? [[${vs[1]}]]`, D: mk((i, d) => ({ c: d ? 'g' : 'o' })) }, { ask: `${vs[0]} and ${vs[1]}. Is it a double? [[Yes|No:${J.yes ? 'Yes' : 'No'}]]`, say: J.yes ? `They are the same. It is a ${SP('a', 'double')}.` : `They are not the same. It is ${SP('a', 'not a double')}.`, D: mk((i, d) => ({ c: d ? 'g' : 'o', n: (d ? i - vs[0] : i) + 1 })) }]);
      if (J.role === 'b') return C.fromScenes(J, [{ say: `This die has ${SP('o', a)}.`, D: Object.assign(mk((i, d) => ({ c: 'o' })), { it: mk((i, d) => ({ c: 'o' })).it.filter((x, i) => !w[i]) }) }, { say: `Put in more to make ${SP('y', J.r)}.`, D: mk((i, d) => ({ c: d ? 'g' : 'o' })) }, { say: `Count the green: ${C.upto(1, b, 1, 1)}.${so}`, D: mk((i, d) => ({ c: d ? 'g' : 'o', n: d ? i - a + 1 : 0 })) }]);
      return C.fromScenes(J, [{ say: `The first die has ${SP('o', vs[0])}.`, q: `How many orange dots? [[${vs[0]}]]`, D: mk((i, d) => ({ c: d ? '' : 'o' })) }, { say: `The second die has ${SP('g', vs[1])}.`, q: `How many green dots? [[${vs[1]}]]`, D: mk((i, d) => ({ c: d ? 'g' : 'o' })) },
        { say: `Count on from ${vs[0]}: ${C.upto(vs[0] + 1, t, 1, 1)}.${so}`, D: mk((i, d) => ({ c: d ? 'g' : 'o', n: d ? i + 1 : 0 })) }]);
    },
    fromProb(c, P) { const C = window.AwsajCount, J = C && C.jobs(P)[0]; if (!J || J.role === 'a' || J.role === 'b' || !(J.kind === 'double' || J.kind === 'sum' && J.op === '+' && !J.same)) return null; const a = J.a, b = J.kind === 'double' ? J.a : J.b, vs = W4.list(c.values).map(x => int(x, NaN));
      return a < 1 || b < 1 || a > 6 || b > 6 || (vs[0] === a && vs[1] === b) ? null : { n: 2, values: [a, b], numerals: c.numerals }; },
    key: 'dice', title: 'Dice', icon: '🎲', place: 'tab', kit: 'Counting', headH: 0, winId: 'p-dice',
    winW: (ctx, AW) => Math.min(AW * 0.5, 640),
    init(cfg) {
      const sides = [6, 9, 10, 12].includes(int(cfg.sides, 6)) ? int(cfg.sides, 6) : 6;
      const n = clamp(int(cfg.n, /^(PK|K)/.test(grade()) ? 1 : 2), 1, 2), s = { n, sides, dbl: !!cfg.doubles, numer: !!cfg.numerals, rolls: 0, rev: { d0: n === 2, d1: true } };
      const vs = W4.list(cfg.values).map(x => int(x, NaN));
      s.v = [0, 1].map(i => Number.isFinite(vs[i]) ? vs[i] : i === 0 && cfg.value != null && Number.isFinite(int(cfg.value, NaN)) ? int(cfg.value, 1) : rnd(s)).map(x => clamp(x, lo(s), hi(s)));
      if (s.dbl) { s.n = 2; s.v[1] = s.v[0]; s.rev.d0 = true; }
      return s;
    },
    // the dice values are on the picture: only how many dots (1 die) or the total (2 dice) is a reading (a "?" to show)
    read(ctx) {
      const s = ctx.s;
      return s.n === 1 ? [{ k: 'd0', label: 'How many dots?', val: String(s.v[0]), big: true }] : [{ k: 't', label: `${s.v[0]} + ${s.v[1]}`, val: String(total(s)), big: true }];
    },
    controls(ctx) {
      const s = ctx.s;
      const val = i => ({ t: 'step', k: 'v' + i, label: s.n === 1 ? 'The die' : i ? 'Second die' : 'First die', val: s.v[i], min: lo(s), max: hi(s), opt: true,
        inc: () => this.setV(ctx, i, s.v[i] + 1), dec: () => this.setV(ctx, i, s.v[i] - 1) });
      return [
        { t: 'btn', k: 'roll', label: s.n === 1 ? 'Roll the die' : 'Roll both dice', html: 'Roll', ic: 'reset', pri: true, run: () => this.roll(ctx, s.n === 1 || s.dbl ? [0] : [0, 1]) },
        { t: 'seg', k: 'n', label: '', val: s.n, opts: [[1, '1 die'], [2, '2 dice']], pick: v => { const n = +v; s.n = n; if (n === 1) s.dbl = false; s.rev.t = false; s.rev.d0 = n === 2; s.all = false; } },
        val(0), s.n === 2 ? val(1) : null,
        { t: 'seg', k: 'sides', label: 'Sides', val: s.sides, opt: true, opts: [[6, '1-6'], [9, '1-9'], [10, '0-9'], [12, '1-12']], pick: v => { s.sides = +v; s.v = s.v.map(x => clamp(x, lo(s), hi(s))); s.rev.t = false; if (s.n === 1) s.rev.d0 = false; s.all = false; } },
        { t: 'seg', k: 'numer', label: 'Show', val: s.numer || s.sides > 6 ? 1 : 0, opt: true, dis: s.sides > 6, opts: [[0, 'Dots'], [1, 'Numbers']], pick: v => { if (s.sides > 6) { ctx.toast('Dice above 6 show numbers'); return false; } s.numer = !!+v; } },
        { t: 'seg', k: 'dbl', label: 'Doubles', val: s.dbl ? 1 : 0, opt: true, opts: [[1, 'On'], [0, 'Off']], pick: v => { s.dbl = !!+v; if (s.dbl) { s.n = 2; s.v[1] = s.v[0]; s.rev.d0 = true; } s.rev.t = false; s.all = false; } },
      ];
    },
    setV(ctx, i, v) {
      const s = ctx.s; if (v < lo(s) || v > hi(s)) { ctx.toast(`This die goes from ${lo(s)} to ${hi(s)}`); return false; }
      s.v[i] = v; if (s.dbl) s.v[1 - i] = v; s.rev.t = false; if (s.n === 1) s.rev.d0 = false; s.all = false;
    },
    // what the model shows (tools_touch_test): the dice values (2 dice; 1 die only as a number on it or when shown), the total when shown
    shows(ctx) {
      const s = ctx.s, out = [];
      if (s.n === 2) { out.push(String(s.v[0]), String(s.v[1])); if (ctx.shown('t')) out.push(String(total(s))); }
      else if (s.numer || !PIPS()[s.v[0]] || ctx.shown('d0')) out.push(String(s.v[0]));
      return out;
    },
    // how many dots on 1 die is the problem's answer: dots, not a number, until shown
    hideAnswer(cfg, A) { const vs = W4.list(cfg.values).map(x => int(x, NaN)), v = cfg.value != null ? int(cfg.value, NaN) : vs[0]; if (int(cfg.n, 2) === 1 && A.hit(v)) cfg.numerals = false; return cfg; },
    // Show steps (Tim, 4 Dec): 1 die with dots: one dot a step, lit, counted; else the die. 2 dice: the bigger die, then
    // the other one counted on, with the total
    steps(ctx) {
      const s = ctx.s, P = PIPS(), seq = (a, b) => Array.from({ length: Math.max(0, b - a + 1) }, (_, i) => a + i).join(', ');
      const die = i => `[data-die="${i}"] .w4-die`;
      if (s.n === 1) {
        const v = s.v[0];
        if (!s.numer && P[v] && v > 0 && v <= 10) return P[v].map((_, k) => ({ say: k === v - 1 ? `${k + 1}. There ${v === 1 ? 'is 1 dot' : `are ${v} dots`}.` : `${k + 1}.`, run: k === v - 1 ? S => { S.rev.d0 = true; } : () => { }, hi: `[data-die="0"] [data-pip="${k}"]` }));
        return [{ say: v ? `Count the dots: ${seq(1, v)}.` : 'No dots: 0.', run: S => { S.rev.d0 = true; }, hi: die(0) }];
      }
      const [a, b] = s.v, bi = a >= b ? 0 : 1, big = s.v[bi], sm = s.v[1 - bi];
      return [{ say: `Start with the bigger number: ${big}. So far: ${big}.`, run: () => { }, hi: die(bi) },
        { say: (sm ? `Count on ${sm}: ${seq(big + 1, big + sm)}.` : 'Add 0: it stays the same.') + ` ${a} + ${b} = ${a + b}.${a === b ? ' A double!' : ''}`, run: S => { S.rev.t = true; }, hi: die(1 - bi) }];
    },
    note(ctx) { if (ctx.mode === 'show') return ''; const s = ctx.s; return s.n === 2 && s.v[0] === s.v[1] && ctx.shown('t') ? '<span class="w2-big">Double!</span>' : ''; },
    summary: ctx => { const s = ctx.s; return { n: s.n, sides: s.sides, v: s.v.slice(0, s.n), total: total(s), dbl: s.dbl, numer: s.numer, rolls: s.rolls, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      if (window.AwsajCount && window.AwsajCount.scene(ctx, DICEG)) return;
      const { s, v } = ctx, sel = ctx.sel || {}, P = PIPS(), roll = ctx._roll || [];
      const W = Wd(s);
      let g = `<rect class="w4-mat${sel.bg ? ' hi' : ''}" data-bg="1" x="4" y="4" width="${W - 8}" height="${H - 8}" rx="22"/>`;
      for (let i = 0; i < s.n; i++) {
        const x = x0(s) + i * (S + GAP), val = s.v[i], c = s.col['d' + i], cx = x + S / 2, cy = Y + S / 2;
        g += `<g data-die="${i}" class="w4-dieg${roll.includes(i) ? ' w4-roll' : ''}" style="transform-origin:${cx}px ${cy}px"><rect class="w4-die${sel.die === i ? ' hi' : ''}" x="${x}" y="${Y}" width="${S}" height="${S}" rx="${S * 0.16}"${c ? ` style="fill:${c}"` : ''}/>`;
        if (s.numer || !P[val]) g += `<text class="w4-pipn" x="${cx}" y="${cy + 4}" font-size="${S * 0.55}" text-anchor="middle" dominant-baseline="middle" pointer-events="none">${val}</text>`;
        else P[val].forEach(([cc, rr], k) => { g += `<circle class="w4-pip" data-pip="${k}" cx="${x + S * (0.24 + cc * 0.26)}" cy="${Y + S * (0.24 + rr * 0.26)}" r="${S * 0.095}"/>`; });
        g += '</g>';
      }
      if (s.n === 2) g += `<text class="w4-t" x="${W / 2}" y="${Y + S / 2 + 4}" font-size="72" text-anchor="middle" dominant-baseline="middle" pointer-events="none">+</text>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="${s.n === 1 ? '1 die' : s.n + ' dice'}">${g}</svg>`;
      size(ctx, W, H);
    },
    roll(ctx, which) {
      const s = ctx.s; which.forEach(i => { s.v[i] = rnd(s); }); if (s.dbl) s.v[1] = s.v[0];
      s.rolls++; s.rev.t = false; if (s.n === 1) s.rev.d0 = false; ctx._roll = which.slice(); clearTimeout(ctx._rollT); ctx._rollT = setTimeout(() => { ctx._roll = []; }, 700);
    },
    parts: '[data-die], [data-bg]',
    partLabel: (ctx, el) => el.dataset.die != null ? (ctx.s.n === 1 ? 'The die' : el.dataset.die === '0' ? 'The first die' : 'The second die') : 'The mat',
    part(ctx, el) { const d = el.closest && el.closest('.wyt [data-die]'); return d ? 'd' + d.dataset.die : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^d[01]$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a die rolls (with doubles on, both roll together)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const d = el.closest && el.closest('[data-die]');
      if (d) return ctx.act(() => this.roll(ctx, s.dbl ? [0] : [+d.dataset.die]));
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const d = el.closest && el.closest('[data-die]'); return d ? { i: +d.dataset.die } : null; },
        over: () => ({ text: 'Let go to roll', go: true }),
        drop: ref => ctx.act(() => this.roll(ctx, ctx.s.dbl ? [0] : [ref.i])),
        noRing: () => true,
      });
    },
    dieC(ctx, i) { const s = ctx.s; return P2S(ctx, x0(s) + Math.min(i, s.n - 1) * (S + GAP) + S / 2, Y + S / 2); },
    help: [
      { demo: 'tap', say: 'Tap a die to roll it. Or flick it.', show: ctx => ({ tap: true, pts: [def.dieC(ctx, 0)] }) },
      { demo: 'tap', say: 'Tap Roll under the dice to roll them all.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="roll"]')] }) },
      { demo: 'tap', say: 'Pick 1 die or 2 dice.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="n"][data-cv="2"]')] }) },
      { demo: 'field', say: 'Count the dots. Then tap the ? to check.', show: ctx => ({ tap: true, pts: [elC(ctx, ctx.s.n === 1 ? '.wy-f [data-k="d0"]' : '.wy-f [data-k="t"]')] }) },
    ],
    tips: ['Roll and ask "How many? How do you know without counting?" (subitizing the dice patterns).',
      'With 2 dice, ask for the total before showing it: count on from the bigger number.',
      'Doubles on (in the gear): both dice match, for doubles facts (4 + 4).',
      'Sides 1-9, 0-9 or 1-12 (in the gear) show numbers for bigger facts.'],
    coach: [
      { at: ctx => { const p = def.dieC(ctx, 0); return p && { left: p[0] - 50, top: p[1] - 50, right: p[0] + 50, bottom: p[1] + 50, width: 100, height: 100 }; }, say: 'Tap a die to roll it.', side: 'right' },
      { at: ctx => { const el = ctx.root.querySelector('[data-cc="roll"]'); return el && el.getBoundingClientRect(); }, say: 'Roll every die at once.', side: 'right' },
      HELPBTN],
    total, R2S,
  };
  TK.define(def);
})();
