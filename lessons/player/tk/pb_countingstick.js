/* Kit tool: countingstick (Counting stick, planned tool batch B). Set-up keys:
     step (the counting step: 7, 0.1, "1/4", "1 1/2"; 0 too: every mark is 0), from (the start, default 0), hide (true: the
     marks start blank), marks (which marks to show, by index), ask (marks shown as "?", by index: [4, 5] or 4), answer, label.
   The lessons use { step }, { step, ask: [i] }, { step, from } and { step, from, ask: i } (step 0 to 100,000, from up to
   500,000, ask 1 to 12). The stick has 10 equal sections (marks 0 to 10), more when an asked mark is past 10 (up to 12).
   Decimal steps are written as decimals, fraction steps as stacked fractions (mixed numbers past 1).
   Gestures: tap a number -> bubble (count to here, hide / show it, put a ? on it); tap a ? -> it shows; drag along the stick
   from a mark -> the jumps are drawn to where you stop; tap a section -> bubble (count to its end, colour); tap the stick's
   space -> count on / back one jump, hide / show all, the middle and the end ("5 × 7 = 35"). The header holds the jumps, the
   step and the number reached ("?" until tapped). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, PB = window.AwsajPB; if (!TK || !W1 || !W2 || !PB) return;
  const { esc, clamp, fmt, NS, P2S, R2S, elC, HELPBTN, size, parseNum } = TK.util;
  // W / X1: the stick is laid out for its room so the numbers show at the kit's readable size (tool_read; draw sets them)
  let W = 1100, X1 = 1010; const X0 = 90, SY = 190, SH = 58, FS = 36;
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
  const shownM = (ctx, i) => ctx.s.all || ctx.s.m[i] === 'on';
  function layoutLabels(s) {      // one row, or two alternating rows when a label would be too small
    const sp = (X1 - X0) / s.N; let two = false;
    for (let i = 0; i <= s.N; i++) if (W1.fitSize(valText(s, i), sp - 6, FS) < FS - 2) two = true;
    // the jump labels (+10) too: in two rows when one is wider than its section
    const jt = '+' + stepText(s), jtwo = W1.fitSize(jt, sp - 4, FS) < FS - 2;
    return { two, w: two ? 2 * sp - 10 : sp - 6, jtwo, jw: jtwo ? 2 * sp - 12 : sp - 4 };
  }
  const H = s => SY + SH + (layoutLabels(s).two ? 190 : 140) + (s.mid ? 70 : 0);
  const labY = (s, i, L) => SY + SH + 46 + (L.two && i % 2 ? 56 : 0);
  const def = {
    key: 'countingstick', title: 'Counting stick', icon: '📏', place: 'tab', kit: 'Number', headH: 0, winId: 'p-countingstick', fluid: 'both', short: 'Stick',
    winW: (ctx, AW) => Math.min(AW * 0.7, 1150),
    init(cfg) {
      const st = rat(cfg.step != null ? cfg.step : 1) || rat(1), fr = rat(cfg.from != null ? cfg.from : 0) || rat(0);
      const ask = (Array.isArray(cfg.ask) ? cfg.ask : cfg.ask != null ? [cfg.ask] : []).map(x => Math.round(+x)).filter(x => x >= 0 && x <= 12);
      const N = clamp(Math.max(10, ...ask), 10, 12);
      const marks = Array.isArray(cfg.marks) ? cfg.marks.map(x => Math.round(+x)) : null;
      const m = []; for (let i = 0; i <= N; i++) m.push(ask.includes(i) ? 'q' : marks ? (marks.includes(i) ? 'on' : 'off') : cfg.hide === true && i ? 'off' : 'on');
      return { sa: st.a, sb: st.b, sdec: Math.max(0, st.dec), fa: fr.a, fb: fr.b, fdec: Math.max(0, fr.dec), frac: st.dec < 0 || fr.dec < 0, N, m, cnt: 0, mid: false, rev: { j: true, st: true, fr: true } };
    },
    fix(ctx) { const s = ctx.s; s.m = s.m || []; while (s.m.length <= s.N) s.m.push('on'); },
    read(ctx) {
      const s = ctx.s, sv = stepText(s), vv = valText(s, s.cnt);
      return [{ k: 'j', label: 'Jumps', val: String(s.cnt) }, { k: 'st', label: 'Count in', val: sv, html: PB.htmlNum(sv) },
        { k: 'fr', label: 'Start', val: valText(s, 0), html: PB.htmlNum(valText(s, 0)), small: true }, { k: 'v', label: 'Number', val: vv, html: PB.htmlNum(vv), big: true }];
    },
    edit: {
      j: ctx => ({ title: `How many jumps? (0 to ${ctx.s.N})`, value: ctx.s.cnt, ok: v => Number.isInteger(v) && v >= 0 && v <= ctx.s.N ? def.count(ctx, v) : false }),
      st: ctx => ({ title: 'Count in (0 to 100,000)', value: ctx.s.frac ? '' : stepText(ctx.s).replace(/,/g, ''), dot: true,
        ok: v => { if (!(v >= 0 && v <= 100000)) return false; const r = rat(v), s = ctx.s; s.sa = r.a; s.sb = r.b; s.sdec = Math.max(0, r.dec); s.frac = s.fdec < 0; } }),
      fr: ctx => ({ title: 'Start at (0 to 1,000,000)', value: ctx.s.frac ? '' : valText(ctx.s, 0).replace(/,/g, ''), dot: true,
        ok: v => { if (!(v >= 0 && v <= 1e6)) return false; const r = rat(v), s = ctx.s; s.fa = r.a; s.fb = r.b; s.fdec = Math.max(0, r.dec); } }),
    },
    count(ctx, n) { const s = ctx.s; s.cnt = clamp(n, 0, s.N); for (let i = 1; i <= s.cnt; i++) if (s.m[i] === 'off') s.m[i] = 'on'; },
    summary: ctx => { const s = ctx.s; return { step: stepText(s), from: valText(s, 0), N: s.N, cnt: s.cnt, shown: s.m.map((x, i) => x === 'on' ? i : -1).filter(i => i >= 0), ask: s.m.map((x, i) => x === 'q' ? i : -1).filter(i => i >= 0), vals: s.m.map((x, i) => valText(s, i)), mid: s.mid, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      // the numbers at the readable size (txtPx), bigger (up to 1.5 x) when the panel has the height for it
      const rm = ctx.room(), T0 = ctx.txtPx(), lay = t => { W = rm.w > 60 ? clamp(Math.round(rm.w * FS / t), 640, 2600) : 1100; X1 = W - X0; };
      lay(T0); if (rm.w > 60 && rm.h > 60) lay(clamp(rm.h * FS / H(ctx.s), T0, T0 * 1.5));
      const s = ctx.s, sel = ctx.sel || {}, L = layoutLabels(s), sp = (X1 - X0) / s.N, hh = H(s);
      let mf = FS;
      let g = `<rect class="w2-hit" data-bg="1" x="0" y="0" width="${W}" height="${hh}"/>`;
      // jumps above the stick: the arrow head's tip is the mark it lands on
      for (let i = 0; i < s.cnt; i++) {
        const a = xOf(s, i), b = xOf(s, i + 1), mid = W2.arrowMid(a, SY - 8, b, SY - 8, -sp * 0.8);
        g += W2.arrow(a, SY - 8, b, SY - 8, { bend: -sp * 0.8, head: Math.min(22, sp * 0.26), w: 4, cls: 'cs-j', attrs: ` data-j="${i}"` });
        const jf = W1.fitSize('+' + stepText(s), L.jw, FS); mf = Math.min(mf, jf);
        g += PB.textSVG(mid[0], mid[1] - (s.frac ? 34 : 24) - (L.jtwo && i % 2 ? FS + 6 : 0), '+' + stepText(s), jf, 'cs-jl');
      }
      for (let i = 0; i < s.N; i++) g += `<rect class="cs-sec ${i % 2 ? 'b' : 'a'}${sel.sec === i ? ' sel' : ''}" data-sec="${i}" x="${xOf(s, i)}" y="${SY}" width="${sp}" height="${SH}" rx="${i === 0 || i === s.N - 1 ? 8 : 0}"${s.col['s' + i] ? ` style="fill:${esc(s.col['s' + i])}"` : ''}/>`;
      for (let i = 0; i <= s.N; i++) {
        const x = xOf(s, i), y = labY(s, i, L), t = valText(s, i), fs = W1.fitSize(t, L.w, FS), q = s.m[i] === 'q' && !s.all;
        g += `<line class="cs-tick" x1="${x}" x2="${x}" y1="${SY - 4}" y2="${SY + SH + 12}"/>`;
        g += `<g class="cs-mk${sel.mk === i ? ' sel' : ''}" data-mk="${i}"><rect class="w2-hit" x="${x - Math.min(L.w, sp) / 2}" y="${SY + SH + 14}" width="${Math.min(L.w, sp)}" height="${y - SY - SH + 30}" rx="10"/>`;
        if (q) g += W2.qbox(x, y, Math.min(L.w, sp) - 8, 50, 'm' + i, false, '?', 30);
        else if (shownM(ctx, i)) { g += PB.textSVG(x, y, t, fs, 't-ink'); mf = Math.min(mf, fs); }
        else g += `<rect class="cs-blank" x="${x - Math.min(L.w, sp) / 2 + 8}" y="${y - 22}" width="${Math.min(L.w, sp) - 16}" height="44" rx="10"/>`;
        g += '</g>';
      }
      if (s.mid) {
        const y = hh - 40;
        [5, 10].filter(i => i <= s.N).forEach((i, k) => {
          const x = xOf(s, i), yy = labY(s, i, L);
          g += `<ellipse class="cs-ring" cx="${x}" cy="${yy}" rx="${Math.min(L.w, sp) / 2 + 4}" ry="34"/>`;
          const t = s.fa === 0 ? `${i} × ${stepText(s)} = ${valText(s, i)}` : `${i} jumps: ${valText(s, i)}`;
          g += PB.textSVG(k ? W * 0.72 : W * 0.28, y, t, W1.fitSize(t, W * 0.42, 34), 't-ink');
        });
      }
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${hh}" xmlns="${NS}" role="img" aria-label="Counting stick, count in ${esc(stepText(s))}">${g}</svg>`;
      ctx.minFs = mf; size(ctx, W, hh);
    },
    answer() { /* 👁: every mark shows (draw reads s.all) */ },
    parts: '[data-mk], [data-sec]',
    partLabel: (ctx, el) => el.dataset.sec != null ? 'Section ' + (+el.dataset.sec + 1) : 'Mark ' + el.dataset.mk,
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-sec]'); return c ? 's' + c.dataset.sec : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    mkActs(ctx, i) {
      const s = ctx.s; ctx.sel = { mk: i }; const on = shownM(ctx, i);
      return { title: on ? valText(s, i) : 'Mark ' + i, acts: [
        { id: 'to', ic: 'jump', label: 'Count to here', hint: 'Or drag along the stick', pri: true, run: () => { this.count(ctx, i); } },
        on ? { id: 'hide', ic: 'eyeoff', label: 'Hide this number', hint: 'A blank: what is here?', dis: s.all, why: 'Hide the answer first', run: () => { s.m[i] = 'off'; } }
          : { id: 'show', ic: 'eye', label: 'Show this number', hint: 'Count on to check', run: () => { s.m[i] = 'on'; } },
        { id: 'ask', ic: 'mark', label: 'Put a ? here', hint: 'Ask: what is here?', dis: s.m[i] === 'q', why: 'It is a ? already', run: () => { s.m[i] = 'q'; s.all = false; } }] };
    },
    secActs(ctx, i) {
      const s = ctx.s; ctx.sel = { sec: i };
      return { title: `Section ${i + 1}`, acts: [
        { id: 'to', ic: 'jump', label: 'Count to its end', hint: `${i + 1} jumps of ${stepText(s)}`, pri: true, run: () => { this.count(ctx, i + 1); } },
        W2.colAct(() => s.col['s' + i] || null, c => this.setCol(ctx, 's' + i, c), 'Colour this section')] };
    },
    stickActs(ctx) {
      const s = ctx.s, allOn = s.m.every((x, i) => !i || x !== 'off'); ctx.sel = null;
      return { title: 'Count in ' + stepText(s), acts: [
        { id: 'on', ic: 'plus', label: 'Count on one jump', hint: 'Or drag along the stick', pri: true, dis: s.cnt >= s.N, why: 'This is the end of the stick', run: () => { this.count(ctx, s.cnt + 1); } },
        { id: 'back', ic: 'minus', label: 'Count back one jump', hint: 'Takes away the last jump', dis: !s.cnt, why: 'No jumps yet', run: () => { s.cnt--; } },
        { id: 'hideall', ic: allOn ? 'eyeoff' : 'eye', label: allOn ? 'Hide all the numbers' : 'Show all the numbers', hint: allOn ? 'Count to find each one' : 'Every mark shows its number', run: () => { s.m = s.m.map((x, i) => (allOn ? (i ? 'off' : 'on') : 'on')); if (allOn) s.all = false; } },
        { id: 'mid', ic: 'hi', label: s.mid ? 'Hide the middle and end' : 'The middle and the end', hint: 'Use 5 jumps and 10 jumps', dis: s.N < 10, why: 'The stick is too short', run: () => { s.mid = !s.mid; if (s.mid) [5, 10].forEach(i => { if (s.m[i] === 'off') s.m[i] = 'on'; }); } }] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const mk = el.closest && el.closest('[data-mk]'), sec = el.closest && el.closest('[data-sec]');
      if (mk) { const i = +mk.dataset.mk; if (ctx.s.m[i] === 'q' && !ctx.s.all) return ctx.act(() => { ctx.s.m[i] = 'on'; }); ctx.sel = { mk: i }; ctx.draw(); return ctx.bubble(at, () => this.mkActs(ctx, i)); }
      if (sec) { const i = +sec.dataset.sec; ctx.sel = { sec: i }; ctx.draw(); return ctx.bubble(at, () => this.secActs(ctx, i)); }
      return ctx.bubble(at, () => this.stickActs(ctx));
    },
    mount(ctx) {
      const near = p => clamp(Math.round((p[0] - X0) / ((X1 - X0) / ctx.s.N)), 0, ctx.s.N);
      W1.gestures(ctx, {
        grab: el => (el.closest && el.closest('[data-mk], [data-sec]')) ? { on: true } : null,
        over: (ref, p) => ({ text: `Count to ${shownM(ctx, near(p)) ? valText(ctx.s, near(p)) : near(p) + ' jumps'}`, go: true }),
        drop: (ref, p) => ctx.act(() => { this.count(ctx, near(p)); }),
      });
    },
    mkC(ctx, i) { const s = ctx.s; return P2S(ctx, xOf(s, i), labY(s, i, layoutLabels(s))); },
    secC(ctx, i) { const s = ctx.s; return P2S(ctx, xOf(s, i) + (X1 - X0) / s.N / 2, SY + SH / 2); },
    bgC(ctx) { return P2S(ctx, W - 40, 30); },
    help: [
      { demo: 'tap', say: 'Tap a number. Count to it, hide it or put a ? on it.', show: ctx => ({ tap: true, pts: [def.mkC(ctx, 3)] }) },
      { demo: 'drag', say: 'Drag along the stick. The jumps show how you count.', show: ctx => ({ pts: [def.mkC(ctx, 0), def.mkC(ctx, 4)] }) },
      { demo: 'tap', say: 'Tap above the stick to count on one jump.', show: ctx => ({ tap: true, pts: [def.bgC(ctx)] }) },
      { demo: 'tap', say: 'Tap a ? to see the number. Was your count right?', show: ctx => ({ tap: true, pts: [def.mkC(ctx, ctx.s.m.indexOf('q') > 0 ? ctx.s.m.indexOf('q') : 5)] }) },
      { demo: 'field', say: 'Tap the ? at the top to see the number you reach.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="v"]')] }) },
    ],
    tips: ['Count in the step together, pointing to each mark; then hide the numbers and count again.',
      'Point to a blank mark: "What is here?" Use the middle (5 jumps) and the end (10 jumps) to work it out.',
      'Tap the space above the stick for "The middle and the end": 5 × 7 = 35, 10 × 7 = 70, so 6 × 7 = 42.',
      'Start the count at 0, not at the step.'],
    coach: [
      { at: ctx => { const p = def.mkC(ctx, 3); return p ? { left: p[0] - 40, top: p[1] - 30, right: p[0] + 40, bottom: p[1] + 30, width: 80, height: 60 } : null; }, say: 'Tap a number to see what you can do.', side: 'below' },
      { at: ctx => R2S(ctx, X0, SY, X1 - X0, SH), say: 'Drag along the stick to count in jumps.', side: 'below' },
      HELPBTN],
    rat, valText,
  };
  void parseNum;
  TK.define(def);
})();
