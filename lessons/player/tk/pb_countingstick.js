/* Kit tool: countingstick (Counting stick, planned tool batch B). Set-up keys:
     step (the counting step: 7, 0.1, "1/4", "1 1/2"; 0 too: every mark is 0), from (the start, default 0), hide (true: the
     marks start blank), marks (which marks to show, by index), ask (marks shown as "?", by index: [4, 5] or 4), answer, label.
   The lessons use { step }, { step, ask: [i] }, { step, from } and { step, from, ask: i } (step 0 to 100,000, from up to
   500,000, ask 1 to 12). The stick has 10 equal sections (marks 0 to 10), more when an asked mark is past 10 (up to 12).
   Decimal steps are written as decimals, fraction steps as stacked fractions (mixed numbers past 1).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a number = hide it (a blank); tap a blank = show its
   number; tap a ? = show it (tap again: the ? comes back); tap a section = count to its end (tap the last jump's section
   again = take that jump away); drag along the stick from a mark = the jumps are drawn to where you stop. Under the
   picture: Jumps − / + and Count in − / + (the step, by 1, 0.1 or 1/4 as it is written). Behind the gear: Start − / +,
   Hide all the numbers / Show all the numbers, The middle and the end ("5 × 7 = 35"). Show steps: one jump lit a step
   with the count so far, the numbers past it blank until the count reaches them, to the last ? (or to the end). A mark that is the problem's answer loads as a "?". */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, PB = window.AwsajPB; if (!TK || !W1 || !W2 || !PB) return;
  const { esc, clamp, fmt, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  // a narrow tab (the A+ deck): Jumps and Count in − / + fit side by side (a slimmer number between the buttons)
  if (!document.getElementById('tk-css-countingstick')) {
    const st = document.createElement('style'); st.id = 'tk-css-countingstick';
    st.textContent = `.wyt.narrow[data-tool="countingstick"] .wy-sg { gap: 4px; }
.wyt.narrow[data-tool="countingstick"] .wy-cv { min-width: 44px; padding: 0 2px; }`;
    document.head.appendChild(st);
  }
  // W / X1: the stick is laid out for its room so the numbers show at the kit's readable size (tool_read; draw sets them)
  // SY / SH: the stick's top and thickness (draw sets them: room above for the jumps only when there are jumps, and a
  // thicker stick to fill a taller room)
  let W = 1100, X1 = 1010, X0 = 90, SY = 140, SH = 58; const FS = 36;
  // a number as a / b (b a power of 10 for decimals); null when it cannot be read
  function rat(v) {
    if (typeof v === 'number' && isFinite(v)) { const t = String(v), k = t.includes('.') ? t.split('.')[1].length : 0; return { a: Math.round(v * 10 ** k), b: 10 ** k, dec: k }; }
    const s = String(v == null ? '' : v).trim().replace(/,/g, '');
    let m = s.match(/^(\d+)\s+(\d+)\/(\d+)$/); if (m && +m[3]) return { a: +m[1] * +m[3] + +m[2], b: +m[3], dec: -1 };
    m = s.match(/^(\d+)\/(\d+)$/); if (m && +m[2]) return { a: +m[1], b: +m[2], dec: -1 };
    if (/^-?\d*\.?\d+$/.test(s)) return rat(parseFloat(s));
    return null;
  }
  const lcm = (a, b) => a / PB.gcd(a, b) * b;
  function valText(s, i) {
    const D = lcm(s.sb, s.fb), n = s.fa * (D / s.fb) + i * s.sa * (D / s.sb);
    if (s.frac) return PB.fracStr(n, D);
    const dp = Math.max(s.sdec, s.fdec); return fmt(n / D, dp > 0 ? dp : undefined);
  }
  const stepText = s => s.frac ? PB.fracStr(s.sa, s.sb) : fmt(s.sa / s.sb, s.sdec > 0 ? s.sdec : undefined);
  const xOf = (s, i) => X0 + (X1 - X0) * i / s.N;
  function layoutLabels(s) {      // one row, or two alternating rows when a label would be too small
    const sp = (X1 - X0) / s.N; let two = false;
    for (let i = 0; i <= s.N; i++) if (W1.fitSize(valText(s, i), sp - 6, FS) < FS - 2) two = true;
    // the jump labels (+10) too: in two rows when one is wider than its section
    const jt = '+' + stepText(s), jtwo = W1.fitSize(jt, sp - 4, FS) < FS - 2;
    return { two, w: two ? 2 * sp - 10 : sp - 6, jtwo, jw: jtwo ? 2 * sp - 12 : sp - 4 };
  }
  const H = s => SY + SH + (layoutLabels(s).two ? 150 : 96) + (s.mid ? 70 : 0);
  const labY = (s, i, L) => SY + SH + 46 + (L.two && i % 2 ? 56 : 0);
  // a mark's number shows: every mark (Show answer), a plain mark, or a ? that was tapped
  const shownM = (ctx, i) => { const s = ctx.s; return !!(s.all || s.m[i] === 'on' || (s.m[i] === 'q' && s.rev['m' + i])); };
  const num = (a, b) => a / b;
  const def = {
    key: 'countingstick', title: 'Counting stick', icon: '📏', place: 'tab', kit: 'Number', ctrlAt: 'under', headH: 0, winId: 'p-countingstick', fluid: 'both', short: 'Stick',
    winW: (ctx, AW) => Math.min(AW * 0.7, 1150),
    init(cfg) {
      const st = rat(cfg.step != null ? cfg.step : 1) || rat(1), fr = rat(cfg.from != null ? cfg.from : 0) || rat(0);
      const ask = (Array.isArray(cfg.ask) ? cfg.ask : cfg.ask != null ? [cfg.ask] : []).map(x => Math.round(+x)).filter(x => x >= 0 && x <= 12);
      const N = clamp(Math.max(10, ...ask), 10, 12);
      const marks = Array.isArray(cfg.marks) ? cfg.marks.map(x => Math.round(+x)) : null;
      const m = []; for (let i = 0; i <= N; i++) m.push(ask.includes(i) ? 'q' : marks ? (marks.includes(i) ? 'on' : 'off') : cfg.hide === true && i ? 'off' : 'on');
      return { sa: st.a, sb: st.b, sdec: Math.max(0, st.dec), fa: fr.a, fb: fr.b, fdec: Math.max(0, fr.dec), frac: st.dec < 0 || fr.dec < 0, N, m, cnt: 0, mid: false, rev: {} };
    },
    fix(ctx) { const s = ctx.s; s.m = s.m || []; while (s.m.length <= s.N) s.m.push('on'); },
    controls(ctx) {
      const s = ctx.s, allOn = s.m.every((x, i) => !i || x !== 'off'), sv = stepText(s);
      return [
        { t: 'step', k: 'j', label: 'Jumps', val: s.cnt, min: 0, max: s.N, inc: () => { def.count(ctx, s.cnt + 1); }, dec: () => { s.cnt = Math.max(0, s.cnt - 1); } },
        { t: 'step', k: 'st', label: 'Count in', val: num(s.sa, s.sb), html: PB.htmlNum(sv), min: 0, max: 100000,
          inc: () => { if (num(s.sa + 1, s.sb) > 100000) { ctx.toast('Count in 100,000 at most'); return false; } s.sa++; },
          dec: () => { if (s.sa <= 0) return false; s.sa--; } },
        { t: 'step', k: 'fr', label: 'Start', val: num(s.fa, s.fb), html: shownM(ctx, 0) ? PB.htmlNum(valText(s, 0)) : '?', min: 0, max: 1e6, opt: true,
          inc: () => { s.fa++; }, dec: () => { if (s.fa <= 0) return false; s.fa--; } },
        { t: 'btn', k: 'all', label: allOn ? 'Hide all the numbers' : 'Show all the numbers', ic: allOn ? 'eyeoff' : 'eye', opt: true,
          run: () => { s.m = s.m.map((x, i) => (x === 'q' ? 'q' : allOn ? (i ? 'off' : 'on') : 'on')); if (allOn) s.all = false; } },
        { t: 'btn', k: 'mid', label: 'The middle and the end', ic: 'hi', opt: true, on: !!s.mid, dis: s.N < 10, why: 'The stick is too short',
          run: () => { s.mid = !s.mid; if (s.mid) [5, 10].forEach(i => { if (s.m[i] === 'off') s.m[i] = 'on'; }); } },
      ];
    },
    // what the model shows (tools_touch_test): the step and the jumps (steppers), every number on show on the stick
    shows(ctx) {
      const s = ctx.s, out = [stepText(s), String(s.cnt)];
      for (let i = 0; i <= s.N; i++) if (shownM(ctx, i)) out.push(valText(s, i));
      if (s.mid) [5, 10].filter(i => i <= s.N).forEach(i => out.push(String(i)));
      return out;
    },
    // a mark whose number is the problem's answer (and not a number it gives) becomes a "?"
    hideAnswer(cfg, A) {
      const st = rat(cfg.step != null ? cfg.step : 1), fr = rat(cfg.from != null ? cfg.from : 0); if (!st || !fr) return cfg;
      const ask = (Array.isArray(cfg.ask) ? cfg.ask : cfg.ask != null ? [cfg.ask] : []).map(x => Math.round(+x));
      for (let i = 0; i <= 12; i++) { const v = fr.a / fr.b + i * st.a / st.b; if (A.hit(+v.toFixed(9)) && !ask.includes(i) && (i <= 10 || !cfg.marks)) ask.push(i); }
      if (ask.length) cfg.ask = ask;
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one jump a step, lit with its section, and the count so far ("11 + 11 = 22"), to the last ?
    // (with no ?: to the end of the stick); a ? shows when the count reaches it
    steps(ctx) {
      const s = ctx.s, sv = stepText(s), f0 = valText(s, 0), asks = s.m.map((x, i) => x === 'q' ? i : -1).filter(i => i > 0);
      const to = asks.length ? Math.max(...asks) : s.N, out = [];
      for (let i = 1; i <= to; i++) {
        const ii = i, ask = asks.includes(i);
        out.push({ say: `${i === 1 ? `Start at ${f0}. ` : ''}+${sv}. ${valText(s, i - 1)} + ${sv} = ${valText(s, i)}${ask ? (s.fa ? `. That is ${i} jumps from ${f0}` : `. ${i} × ${sv} = ${valText(s, i)}`) : ''}`,
          // the numbers come one by one (Tim, 12 Dec): the marks past this jump are blank until the count gets there
          run: S => { S.cnt = ii; if (S.m[0] === 'q') S.rev.m0 = true; for (let k = 1; k <= S.N; k++) { if (k <= ii) { if (S.m[k] === 'off') S.m[k] = 'on'; if (S.m[k] === 'q') S.rev['m' + k] = true; } else if (S.m[k] === 'on') S.m[k] = 'off'; } },
          hi: [`[data-j="${i - 1}"]`, `.cs-sec[data-sec="${i - 1}"]`] });
      }
      return out;
    },
    count(ctx, n) { const s = ctx.s; s.cnt = clamp(n, 0, s.N); for (let i = 1; i <= s.cnt; i++) if (s.m[i] === 'off') s.m[i] = 'on'; },
    summary: ctx => { const s = ctx.s; return { step: stepText(s), from: valText(s, 0), N: s.N, cnt: s.cnt, shown: s.m.map((x, i) => x === 'on' ? i : -1).filter(i => i >= 0), ask: s.m.map((x, i) => x === 'q' ? i : -1).filter(i => i >= 0), vals: s.m.map((x, i) => valText(s, i)), mid: s.mid, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      // the numbers at the readable size (txtPx), bigger (up to 1.9 x) when the panel has the height for it
      // the side margins: half the widest end number (the stick as long as it can be)
      const est = t => String(t).replace(/ \d+\/\d+/, ' 00').length * 0.56 * FS; X0 = clamp(Math.max(est(valText(ctx.s, 0)), est(valText(ctx.s, ctx.s.N))) / 2 + 12, 40, 90);
      SY = ctx.s.cnt ? 140 : 16; SH = 58;
      const rm = ctx.room(), T0 = ctx.txtPx(), lay = t => { W = rm.w > 60 ? clamp(Math.round(rm.w * FS / t), 420, 2600) : 1100; X1 = W - X0; };
      lay(T0); if (rm.w > 60 && rm.h > 60) lay(clamp(rm.h * FS / H(ctx.s), T0, T0 * 1.9));
      if (rm.w > 60 && rm.h > 60) { const Ht = W * rm.h / rm.w; SH = clamp(Math.floor(Ht - (H(ctx.s) - SH)), 58, Math.max(58, Math.min(170, (X1 - X0) / ctx.s.N * 3))); }
      const s = ctx.s, L = layoutLabels(s), sp = (X1 - X0) / s.N, hh = H(s);
      let mf = FS;
      let g = `<rect class="w2-hit" data-bg="1" x="0" y="0" width="${W}" height="${hh}"/>`;
      // jumps above the stick: the arrow head's tip is the mark it lands on
      for (let i = 0; i < s.cnt; i++) {
        const bd = -Math.min(sp * 0.8, 70), a = xOf(s, i), b = xOf(s, i + 1), mid = W2.arrowMid(a, SY - 8, b, SY - 8, bd);
        g += W2.arrow(a, SY - 8, b, SY - 8, { bend: bd, head: Math.min(22, sp * 0.26), w: 4, cls: 'cs-j', attrs: ` data-j="${i}"` });
        const jf = W1.fitSize('+' + stepText(s), L.jw, FS); mf = Math.min(mf, jf);
        g += PB.textSVG(mid[0], mid[1] - (s.frac ? 34 : 24) - (L.jtwo && i % 2 ? FS + 6 : 0), '+' + stepText(s), jf, 'cs-jl');
      }
      for (let i = 0; i < s.N; i++) g += `<rect class="cs-sec ${i % 2 ? 'b' : 'a'}" data-sec="${i}" x="${xOf(s, i)}" y="${SY}" width="${sp}" height="${SH}" rx="${i === 0 || i === s.N - 1 ? 8 : 0}"${s.col['s' + i] ? ` style="fill:${esc(s.col['s' + i])}"` : ''}/>`;
      for (let i = 0; i <= s.N; i++) {
        const x = xOf(s, i), y = labY(s, i, L), t = valText(s, i), fs = W1.fitSize(t, L.w, FS), on = shownM(ctx, i);
        g += `<line class="cs-tick" x1="${x}" x2="${x}" y1="${SY - 4}" y2="${SY + SH + 12}"/>`;
        g += `<g class="cs-mk" data-mk="${i}"><rect class="w2-hit" x="${x - Math.min(L.w, sp) / 2}" y="${SY + SH + 14}" width="${Math.min(L.w, sp)}" height="${y - SY - SH + 30}" rx="10"/>`;
        if (s.m[i] === 'q' && !on) g += W2.qbox(x, y, Math.min(L.w, sp) - 8, 50, 'm' + i, false, '?', 30);
        else if (on) { g += PB.textSVG(x, y, t, fs, 't-ink'); mf = Math.min(mf, fs); }
        else g += `<rect class="cs-blank" x="${x - Math.min(L.w, sp) / 2 + 8}" y="${y - 22}" width="${Math.min(L.w, sp) - 16}" height="44" rx="10"/>`;
        g += '</g>';
      }
      if (s.mid) {
        const y = hh - 40;
        [5, 10].filter(i => i <= s.N).forEach((i, k) => {
          const x = xOf(s, i), yy = labY(s, i, L), v = shownM(ctx, i) ? valText(s, i) : '?';
          g += `<ellipse class="cs-ring" cx="${x}" cy="${yy}" rx="${Math.min(L.w, sp) / 2 + 4}" ry="34"/>`;
          const t = s.fa === 0 ? `${i} × ${stepText(s)} = ${v}` : `${i} jumps: ${v}`;
          g += PB.textSVG(k ? W * 0.72 : W * 0.28, y, t, W1.fitSize(t, W * 0.42, 34), 't-ink');
        });
      }
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${hh}" xmlns="${NS}" role="img" aria-label="Counting stick, count in ${esc(stepText(s))}">${g}</svg>`;
      ctx.minFs = mf; size(ctx, W, hh);
    },
    answer() { /* Show answer: every mark shows (draw reads s.all) */ },
    parts: '[data-mk], [data-sec]',
    partLabel: (ctx, el) => el.dataset.sec != null ? 'Section ' + (+el.dataset.sec + 1) : 'Mark ' + el.dataset.mk,
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-sec]'); return c ? 's' + c.dataset.sec : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a ? shows (again: hides), a number hides, a blank shows, a section counts to its end
    tap(ctx, el) {
      TK.closePops(); ctx.sel = null;
      const s = ctx.s, mk = el.closest && el.closest('[data-mk]'), sec = el.closest && el.closest('[data-sec]');
      if (mk) {
        const i = +mk.dataset.mk;
        if (s.m[i] === 'q') { const on = shownM(ctx, i); return ctx.act(() => { s.rev['m' + i] = !on; if (on) s.all = false; }); }
        if (s.all) return ctx.toast('Hide the answer first');
        return ctx.act(() => { s.m[i] = s.m[i] === 'on' ? 'off' : 'on'; });
      }
      if (sec) { const i = +sec.dataset.sec; return ctx.act(() => { this.count(ctx, s.cnt === i + 1 ? i : i + 1); }); }
    },
    mount(ctx) {
      const near = p => clamp(Math.round((p[0] - X0) / ((X1 - X0) / ctx.s.N)), 0, ctx.s.N);
      W1.gestures(ctx, {
        grab: el => (el.closest && el.closest('[data-mk], [data-sec]')) ? { on: true } : null,
        over: (ref, p) => ({ text: `Count to ${shownM(ctx, near(p)) ? valText(ctx.s, near(p)) : near(p) + ' jumps'}`, go: true }),
        drop: (ref, p) => ctx.act(() => { this.count(ctx, near(p)); }),
        noRing: () => true,
      });
    },
    mkC(ctx, i) { const s = ctx.s; return P2S(ctx, xOf(s, i), labY(s, i, layoutLabels(s))); },
    secC(ctx, i) { const s = ctx.s; return P2S(ctx, xOf(s, i) + (X1 - X0) / s.N / 2, SY + SH / 2); },
    help: [
      { demo: 'tap', say: 'Tap a section of the stick to count to its end.', show: ctx => ({ tap: true, pts: [def.secC(ctx, 2)] }) },
      { demo: 'drag', say: 'Drag along the stick. The jumps show how you count.', show: ctx => ({ pts: [def.mkC(ctx, 0), def.mkC(ctx, 4)] }) },
      { demo: 'tap', say: 'Tap a number to hide it. Tap the blank to show it again.', show: ctx => ({ tap: true, pts: [def.mkC(ctx, 3)] }) },
      { demo: 'tap', say: 'Tap a ? to see the number. Was your count right?', show: ctx => ({ tap: true, pts: [def.mkC(ctx, ctx.s.m.indexOf('q') > 0 ? ctx.s.m.indexOf('q') : 5)] }) },
      { demo: 'step', say: 'Use Jumps − and + to count on or back one jump.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="j"][data-cd="1"]')] }) },
    ],
    tips: ['Count in the step together, pointing to each mark; then hide the numbers (in the gear) and count again.',
      'Point to a blank mark: "What is here?" Use the middle (5 jumps) and the end (10 jumps) to work it out.',
      'The gear has The middle and the end: 5 × 7 = 35, 10 × 7 = 70, so 6 × 7 = 42.',
      'Start the count at 0, not at the step.'],
    coach: [
      { at: ctx => R2S(ctx, X0, SY, X1 - X0, SH), say: 'Tap a section, or drag along the stick, to count in jumps.', side: 'below' },
      { at: ctx => { const p = def.mkC(ctx, 3); return p ? { left: p[0] - 40, top: p[1] - 30, right: p[0] + 40, bottom: p[1] + 30, width: 80, height: 60 } : null; }, say: 'Tap a number to hide it, or a ? to see it.', side: 'below' },
      HELPBTN],
    rat, valText,
  };
  TK.define(def);
})();
