/* Kit tool: fracamount (Fraction of an amount; Tim 18 Dec picked the mockup /mnt/project-files/tools-missing/3-fraction-of-amount-before-after.png).
   Why it was made: 72 lesson set-ups named "fractionofset" stayed a grey coming-soon chip: totals over 100 (3/5 of 200) and
   every "find the whole" problem (5/8 of a number is 75). (A total up to 100 still opens the counters share mat: player.js SWAP.)
   Set-up as the lessons write it: { k: 'fractionofset', total: 200, num: 3, den: 5, answer: 120 } (find the part) or
   { total: '?', num: 5, den: 8, answer: 120, unknown: 'whole' } (find the whole; the answer is the whole).
   One bar = the whole, cut into den equal parts; num parts are shaded orange with the part under them; the whole is on top.
   Show me (3 steps): find the part = cut the whole, one part = whole ÷ den, num parts = num × one part (blue);
   find the whole = the part is num parts, one part = part ÷ num, den parts = den × one part (blue). Then Why + Class echo.
   Touch (Try it): tap a part to shade up to it (tap a shaded part to shade fewer); "One part" writes one part's value in
   every part. With the right number shaded and the parts filled, the answer shows in blue.
   Shapes (shared kit, TK.FS): the whole can be a bar (the default), a circle, square, triangle or hexagon cut into den exactly
   equal parts (pill row over the picture, or the gear); the steps and numbers are the same in every shape. No Mixed |
   Improper view here: a fraction of an amount never goes past 1 whole. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, NS, HELPBTN, size } = TK.util;
  const FS = TK.FS, SHAPES = ['bar', 'circle', 'square', 'triangle', 'hexagon'];
  const shapeOf = ctx => FS.cur(ctx, ctx.s && ctx.s.shp0, 'bar');
  const SW = 760, SH = 300, SY = 14, SS = 272;   // a shape's picture: its width, height, the shape's top and size (the numbers at its sides)
  const BLUE = '#1857b8', INK = '#1d2733', GREY = '#8a93a0', OR = '#e07a1f', ORF = '#ffd8b5', ORT = '#b85a14';
  const W = 720, H = 300, X0 = 24, BW = 672, BY = 96, BH = 108;
  const B = x => `<b>${esc(x)}</b>`;
  const A = x => `<span class="dm-a">${esc(x)}</span>`;
  const fmt = n => String(Math.round(n * 1000) / 1000);
  const NAMES = { 2: ['half', 'halves'], 3: ['third', 'thirds'], 4: ['fourth', 'fourths'], 5: ['fifth', 'fifths'], 6: ['sixth', 'sixths'], 7: ['seventh', 'sevenths'], 8: ['eighth', 'eighths'], 9: ['ninth', 'ninths'], 10: ['tenth', 'tenths'], 12: ['twelfth', 'twelfths'], 100: ['hundredth', 'hundredths'] };
  const nm = (n, d) => { const w = NAMES[d] || [d + 'th', d + 'ths']; return (n === 1 ? 'One' : String(n)) + ' ' + (n === 1 ? w[0] : w[1]); };
  const FR = (n, d) => `<span class="fa-fr" style="display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1.05;font-size:.8em;margin:0 .15em"><span>${n}</span><span style="border-top:.12em solid currentColor;padding:0 .2em">${d}</span></span>`;

  function parse(cfg, text) {
    let den = Math.round(+cfg.den) || 4, num = Math.round(+cfg.num) || 1;
    den = Math.max(2, Math.min(12, den)); num = Math.max(1, Math.min(den, num));
    // a total that the words never give, with its part in the words ("125 people voted"): the whole is the answer
    const nums = (String(text || '').replace(/(\d),(?=\d{3})/g, '$1').match(/\d+(?:\.\d+)?/g) || []).map(Number), tot = +cfg.total, inv = tot > 0 && !cfg.answer && nums.length > 2 && !nums.includes(tot) && nums.includes(tot * num / den);
    if (inv) cfg = Object.assign({}, cfg, { unknown: 'whole', answer: tot });
    const unk = cfg.unknown === 'whole' || (cfg.total === '?' || cfg.total == null) ? 'whole' : 'part';
    let whole, part;
    if (unk === 'whole') {
      whole = +cfg.answer;
      if (!(whole > 0)) { const m = String(text || '').match(/\bis\s+(?:QR\s*)?(\d+(?:\.\d+)?)/i); part = m ? +m[1] : 12; whole = part * den / num; }
      else part = whole * num / den;
    } else { whole = +cfg.total > 0 ? +cfg.total : 12; part = whole * num / den; }
    const pre = /\bQR\b/.test(String(text || '')) ? 'QR ' : '';
    return { pre, den, num, whole, part, unk, shaded: 0, vals: false, fin: false, all: false, cut: true };
  }
  const one = s => s.whole / s.den;
  const M = (s, n) => (s.pre || '') + fmt(n);

  /* ---------------- Show me */
  // a second part of the problem (1/4 of what is left): the lesson's own next sums, after the one that gives this part
  function moreOf(s, P) {
    const ARR = window.AwsajArr; if (!ARR || !P || s.unk === 'whole') return null; const t = ARR.words(P).t, at = ARR.words(P).at.replace(/\s+/g, ' '), m = at.match(new RegExp('= (?:QR )?' + fmt(s.part) + '(?![\\d.]*\\d)')); if (!m || !/\?|find/i.test(t)) return null;
    const rest = at.slice(m.index + m[0].length).replace(/[()]/g, ' ').replace(/^[^.;]*[.;]\s*/, '').trim().replace(/[.;]\s*$/, ''); if (!/=/.test(rest)) return null;
    const L = rest.split(/[.;]\s+/), end = L[L.length - 1].match(/^(.*= (?:QR )?)(\d+(?:\.\d+)?)(.*)$/); return end ? { L: L.slice(0, -1), end } : null;
  }
  // the moves of a step: the cuts draw, one part's number goes in every part, the shaded parts light up and the total comes in
  const move = how => ctx => {
    const M = window.AwsajMotion, svg = ctx.svg(); if (!M || !svg) return null; const q = M.seq(svg), pt = [...svg.querySelectorAll('[data-pt]')], on = pt.filter((e, i) => i < ctx.s.shaded), v = [...svg.querySelectorAll('.fa-v')], pn = [...svg.querySelectorAll('.fa-p')], wn = [...svg.querySelectorAll('.fa-w')];
    if (how === 'cut') q.appear(pt, { gap: Math.min(260, 1600 / pt.length) });
    if (how === 'part') { q.light(on); if (pn.length) q.fade(pn); }
    if (how === 'fill') q.appear(v, { gap: Math.min(260, 1800 / v.length) });
    if (how === 'take') { q.ring(on, { gap: Math.min(420, 2400 / on.length) }); q.fade(pn); }
    if (how === 'whole') { q.ring(pt, { gap: Math.min(420, 2400 / pt.length) }); q.fade(wn); }
    if (how === 'end') q.fade(pn);
    return q.play();
  };
  function plan(s, P) {
    const p = plan0(s), hs = s.unk === 'whole' ? ['part', 'fill', 'whole'] : ['cut', 'fill', 'take'], mo = moreOf(s, P); p.steps.forEach((x, i) => { x.anim = move(hs[i]); });
    if (mo) {      // this part is not the end: it stays orange, the next sums follow, the last number is the answer
      const x = p.steps[2], r3 = x.run; x.say = x.say.split(TK.EQ.end('\u0001', '\u0001').split('\u0001')[0])[0].replace('dm-a', 'dm-o'); x.run = X => { r3(X); X.mid = true; };
      p.steps.push({ say: `${mo.L.map(esc).join('.<br>')}${mo.L.length ? '.<br>' : ''}${esc(mo.end[1])}${A(mo.end[2])}${esc(mo.end[3])}.` + TK.EQ.end('Find the first part. Then use it for the next part.', `First find the part. / Then go on.`), run: X => { r3(X); X.mid = true; }, anim: move('take') });
      p.eq = d => `<b>answer</b> ${TK.EQ.a(mo.end[2], d)}`;
    }
    return p;
  }
  function plan0(s) {
    const { den, num, whole, part } = s, o = one(s);
    // Try it: the student shades the parts (one tap a part, or tap the last one); the rest are boxes
    const shade = (ask, h) => ({ ask, move: true, start: X => { X.shaded = 0; }, check: X => X.shaded === num || h(X.shaded) });
    const cnt = n => n ? `You shaded ${n} part${n === 1 ? '' : 's'}.` : 'Tap the parts to shade them.';
    if (s.unk === 'whole') {
      const steps = [
        { say: `${B(fmt(part))} is ${B(num)} of the ${den} equal parts.`, try: shade(`${B(M(s, part))} is ${FR(num, den)} of the whole. Shade ${FR(num, den)}.`, cnt), run: X => { X.shaded = num; X.vals = false; X.fin = false; } },
        { say: num === 1 ? `One part is ${B(fmt(o))}, so every part is ${fmt(o)}.` : `One part: ${fmt(part)} ÷ ${num} = ${B(fmt(o))}. Every part is ${fmt(o)}.`, try: num === 1 ? false : { ask: `${num} parts make ${B(fmt(part))}. Find one part: ${fmt(part)} ÷ ${num} = [[${fmt(o)}]].`, hint: 'Share it into equal parts.' }, run: X => { X.shaded = num; X.vals = true; X.fin = false; } },
        { try: { ask: `Find all ${den} parts: ${den} × ${fmt(o)} = [[${fmt(whole)}]].`, hint: 'Add every part.' }, say: `${den} parts: ${den} × ${fmt(o)} = ${A(fmt(whole))}. The whole is ${A(M(s, whole))}.` + TK.EQ.end(
            `${fmt(part)} is ${num} of the ${den} equal parts, so one part is ${fmt(o)} and the whole is ${den} parts.`,
            `${fmt(part)} is ${num} part${num > 1 ? 's' : ''}. / One part is ${fmt(o)}. / The whole is ${fmt(whole)}.`),
          run: X => { X.shaded = num; X.vals = true; X.fin = true; } }];
      return { eq: d => `<span class="eq-op">${FR(num, den)} of</span>${TK.EQ.a(fmt(whole), d)}<span class="eq-op">= ${fmt(part)}</span>`, steps, hint: `Shade ${num} parts. What is one part?`, hidden: true };
    }
    const steps = [
      { say: `The whole is ${B(fmt(whole))}. Cut it into ${B(den)} equal parts.`, try: { ask: `We want ${FR(num, den)} of ${B(M(s, whole))}. Cut it into [[${den}]] equal parts.`, hint: 'Look at the bottom number.' }, run: X => { X.shaded = 0; X.vals = false; X.fin = false; } },
      { say: `One part: ${fmt(whole)} ÷ ${den} = ${B(fmt(o))}. Every part is ${fmt(o)}.`, try: { ask: `Find one part: ${fmt(whole)} ÷ ${den} = [[${fmt(o)}]].`, hint: 'Share it into equal parts.' }, run: X => { X.shaded = 0; X.vals = true; X.fin = false; } },
      { try: shade(`Shade ${FR(num, den)}. How much is it? [[${fmt(part)}]]`, cnt), say: `${num} part${num > 1 ? 's' : ''}: ${num} × ${fmt(o)} = ${A(M(s, part))}.` + TK.EQ.end(
          `Cut ${fmt(whole)} into ${den} equal parts: each is ${fmt(o)}. Take ${num} of them.`,
          num === 1 ? `${nm(1, den)} of ${fmt(whole)} is ${fmt(o)}.` : `${nm(1, den)} of ${fmt(whole)} is ${fmt(o)}. / ${nm(num, den)} is ${fmt(part)}.`),
        run: X => { X.shaded = num; X.vals = true; X.fin = true; } }];
    return { eq: d => `<span class="eq-op">${FR(num, den)} of ${fmt(whole)} =</span>${TK.EQ.a(fmt(part), d)}`, steps, hint: `Cut ${fmt(whole)} into ${den} equal parts.`, hidden: true };
  }

  // Try it, one step at a time: a step the student has not answered yet; a move is on; the blue dashed place to tap
  const asking = ctx => !!(ctx.tr && !ctx.tr.done && !ctx.tr.read), moving = ctx => asking(ctx) && !!ctx.tr.move;
  const uncut = ctx => asking(ctx) && ctx.tr.k === 0 && ctx.s.unk === 'part';
  const HALO = 'fill="rgba(24,87,184,.10)" stroke="#1857b8" stroke-width="5" stroke-dasharray="11 8" stroke-linejoin="round" pointer-events="none"';

  /* ---------------- drawing helpers */
  const braceUp = (x1, x2, y, c) => { const m = (x1 + x2) / 2; return `<path d="M${x1} ${y} q0 -16 16 -16 H${m - 14} q14 0 14 -16 q0 16 14 16 H${x2 - 16} q16 0 16 16" fill="none" stroke="${c}" stroke-width="3.5" pointer-events="none"/>`; };
  const braceDn = (x1, x2, y, c) => { const m = (x1 + x2) / 2; return `<path d="M${x1} ${y} q0 16 16 16 H${m - 14} q14 0 14 16 q0 -16 14 -16 H${x2 - 16} q16 0 16 -16" fill="none" stroke="${c}" stroke-width="3.5" pointer-events="none"/>`; };

  /* ---------------- the tool */
  const def = {
    key: 'fracamount', title: 'Fraction of an amount', icon: '▭', place: 'tab', kit: 'Cells', headH: 0, winId: 'p-fracamount', ctrlAt: 'under', fsTool: true,
    winW: (ctx, AW) => Math.min(AW * 0.6, 820),
    init(cfg) { let t = ''; try { t = TK.textOf(TK.probEl()) || ''; } catch (e) { t = ''; } const S0 = parse(cfg || {}, t); S0.shp0 = FS.norm((cfg || {}).shape); return S0; },
    fsPick(ctx, v, inAct) { const k = FS.norm(v); if (!k) return; ctx._fsShp = k; FS.setPick(k, ctx); if (!inAct) ctx.draw(); },
    fix(ctx) { const s = ctx.s; s.shaded = s.shaded || 0; },
    hideAnswer(cfg) { return Object.assign({}, cfg); },
    controls(ctx) {
      const s = ctx.s;
      return [
        { t: 'btn', k: 'one', label: 'Write one part in every part', html: 'One part', ic: 'pencil', on: !!s.vals, run: () => { s.vals = !s.vals; def.check(s); } },
        { t: 'seg', k: 'shp', label: 'Shape', val: shapeOf(ctx), opt: true, opts: FS.KINDS.filter(k => SHAPES.includes(k[0])), pick: v => { def.fsPick(ctx, v, true); } },
        { t: 'btn', k: 'clear', label: 'Start again', ic: 'rotate-ccw', clear: true, run: () => { const z = JSON.parse(ctx.start || 'null') || def.init(ctx.cfg || {}); Object.keys(z).forEach(k => { if (k !== 'ink') s[k] = z[k]; }); s.all = false; } },
      ];
    },
    check(s) { s.fin = s.shaded === s.num && s.vals; },
    shows(ctx) { const s = ctx.s, done = s.fin || s.all; return [s.unk === 'whole' && !done ? '?' : fmt(s.whole), s.unk === 'part' && !done ? '?' : fmt(s.part)]; },
    steps(ctx) { const p = def.demo(ctx); return p ? p.steps.map(x => ({ say: x.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), run: x.run })) : []; },
    demo(ctx, P) { const s0 = JSON.parse(ctx.start || 'null'); return s0 ? plan(s0, P) : null; },
    answer(ctx, on) { const s = ctx.s; s.all = !!on; if (on) { s.shaded = s.num; s.vals = true; } },
    draw(ctx) {
      const s = ctx.s, done = s.fin || s.all, pw = BW / s.den, o = one(s), fs = s.den <= 6 ? 30 : s.den <= 8 ? 26 : 22, shp = shapeOf(ctx);
      FS.head(ctx, { kinds: SHAPES, shape: shp, hide: !!ctx.tr || ctx.v.host.clientHeight < 250 });
      if (shp !== 'bar') return def.drawShape(ctx, shp);
      let g = '';
      if (uncut(ctx)) g += `<rect x="${X0}" y="${BY}" width="${BW}" height="${BH}" fill="#fff"/>`;
      else for (let i = 0; i < s.den; i++) {
        const x = X0 + i * pw, on = i < s.shaded;
        g += `<rect data-pt="${i}" x="${x.toFixed(1)}" y="${BY}" width="${pw.toFixed(1)}" height="${BH}" fill="${on ? ORF : '#fff'}" stroke="${on ? OR : '#9aa3ad'}" stroke-width="3"/>`;
        if (s.vals) g += `<text class="fa-v" x="${(x + pw / 2).toFixed(1)}" y="${BY + BH / 2 + fs * 0.36}" text-anchor="middle" font-size="${fs}" font-weight="800" fill="${on ? ORT : INK}" pointer-events="none">${fmt(o)}</text>`;
      }
      g += `<rect x="${X0}" y="${BY}" width="${BW}" height="${BH}" fill="none" stroke="${INK}" stroke-width="4" rx="3" pointer-events="none"/>`;
      if (moving(ctx) && s.shaded < s.den) g += `<rect class="fa-halo" x="${(X0 + s.shaded * pw + 6).toFixed(1)}" y="${BY + 6}" width="${(pw - 12).toFixed(1)}" height="${BH - 12}" rx="8" ${HALO}/>`;
      // the whole on top: given (ink), or "?" until found (then blue)
      const wq = s.unk === 'whole' && !done, wc = s.unk === 'whole' && done ? BLUE : wq ? GREY : INK;
      g += braceUp(X0, X0 + BW, BY - 12, wc) + `<text class="fa-w" x="${X0 + BW / 2}" y="${BY - 56}" text-anchor="middle" font-size="34" font-weight="800" fill="${wq ? '#d33' : wc}" pointer-events="none">${wq ? '?' : esc(M(s, s.whole))}</text>`;
      // the part under the shaded parts: shown once the right number is shaded ("?" until found when it is the answer)
      if (s.shaded === s.num && !moving(ctx)) {
        const pq = s.unk === 'part' && !done, pc = s.unk === 'part' ? (done ? (s.mid ? ORT : BLUE) : GREY) : ORT, x2 = X0 + s.num * pw;
        g += braceDn(X0, x2, BY + BH + 12, pc) + `<text class="fa-p" x="${(X0 + x2) / 2}" y="${BY + BH + 76}" text-anchor="middle" font-size="34" font-weight="800" fill="${pq ? '#d33' : pc}" pointer-events="none">${pq ? '?' : esc(M(s, s.part))}</text>`;
      } else if (ctx.mode === 'try' && !ctx.tr) g += `<text x="${W / 2}" y="${BY + BH + 60}" text-anchor="middle" font-size="22" font-weight="700" fill="${GREY}" pointer-events="none">${s.shaded ? s.shaded + ' of ' + s.den + ' parts shaded' : 'Tap the parts to shade ' + FRt(s)}</text>`;
      // while a step waits, a picture with nothing under the bar is cut close, so the bar stays big beside the keys
      const y0 = asking(ctx) ? 12 : 0, H1 = asking(ctx) && (moving(ctx) || s.shaded !== s.num) ? 204 : H - y0;
      ctx.v.box.innerHTML = `<svg viewBox="0 ${y0} ${W} ${H1}" xmlns="${NS}" role="img" aria-label="Fraction of an amount">${g}</svg>`;
      size(ctx, W, H1);
    },
    // the whole as one shape cut into den equal parts: the whole's number over it, the shaded parts' number under it
    drawShape(ctx, shp) {
      const s = ctx.s, done = s.fin || s.all, o = one(s), P = FS.parts(shp, s.den, SW / 2 - SS / 2, SY, SS, SS);
      let g = '';
      if (uncut(ctx)) g += `<path d="${P.edge}" fill="#fff"/>`; else P.parts.forEach((p, i) => { const on = i < s.shaded, ar = Math.sqrt(FS.area(p.poly)), fz = Math.max(14, Math.min(40, ar * 0.4, ar * 1.6 / Math.max(1, fmt(o).length)));
        g += `<path data-pt="${i}" d="${p.path}" fill="${on ? ORF : '#fff'}" stroke="${on ? OR : '#9aa3ad'}" stroke-width="3" stroke-linejoin="round"/>`;
        if (s.vals) g += `<text class="fa-v" x="${p.c[0].toFixed(1)}" y="${p.c[1].toFixed(1)}" text-anchor="middle" dominant-baseline="central" font-size="${fz.toFixed(1)}" font-weight="800" fill="${on ? ORT : INK}" pointer-events="none">${fmt(o)}</text>`; });
      g += `<path d="${P.edge}" fill="none" stroke="${INK}" stroke-width="4" stroke-linejoin="round" pointer-events="none"/>`;
      if (moving(ctx) && s.shaded < s.den) g += `<path class="fa-halo" d="${P.parts[s.shaded].path}" ${HALO}/>`;
      // the whole at the left, the shaded parts' amount at the right (a short wide room, like the bar's)
      const wq = s.unk === 'whole' && !done, wc = s.unk === 'whole' && done ? BLUE : wq ? GREY : INK, xl = (SW / 2 - SS / 2) / 2, xr = SW - xl, ym = SY + SS / 2;
      const two = (x, a, b, ca, cb) => `<text x="${x}" y="${ym - 26}" text-anchor="middle" font-size="28" font-weight="800" fill="${ca}" pointer-events="none">${a}</text><text x="${x}" y="${ym + 30}" text-anchor="middle" font-size="48" font-weight="800" fill="${cb}" pointer-events="none">${b}</text>`;
      g += two(xl, 'The whole', wq ? '?' : esc(M(s, s.whole)), wc, wq ? '#d33' : wc);
      if (s.shaded === s.num && !moving(ctx)) {
        const pq = s.unk === 'part' && !done, pc = s.unk === 'part' ? (done ? (s.mid ? ORT : BLUE) : GREY) : ORT;
        g += two(xr, `${s.num}/${s.den} of it`, pq ? '?' : esc(M(s, s.part)), ORT, pq ? '#d33' : pc);
      } else if (ctx.mode === 'try' && !ctx.tr) g += `<text x="${xr}" y="${ym}" text-anchor="middle" font-size="22" font-weight="700" fill="${GREY}" pointer-events="none">${s.shaded ? s.shaded + ' of ' + s.den + ' shaded' : 'Tap ' + s.num + ' parts'}</text>`;
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${SW} ${SH}" xmlns="${NS}" role="img" aria-label="Fraction of an amount, as a ${shp}">${g}</svg>`;
      size(ctx, SW, SH);
    },
    // taps on the picture reach def.tap through the shared touch frame
    mount(ctx) { if (window.AwsajW1 && window.AwsajW1.gestures) window.AwsajW1.gestures(ctx, { noRing: () => true }); },
    parts: '[data-pt]',
    partLabel: (ctx, el) => 'Part ' + (+el.dataset.pt + 1),
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s, e = el.closest && el.closest('[data-pt]'); if (!e || s.all) return;
      const i = +e.dataset.pt;
      return ctx.act(() => { s.shaded = i < s.shaded && i + 1 === s.shaded ? i : i + 1; if (ctx.tr) return; def.check(s);
        if (s.shaded > s.num) ctx.toast(`How many parts is ${s.num}/${s.den}?`); });
    },
    summary: ctx => { const s = ctx.s; return { den: s.den, num: s.num, whole: s.whole, part: s.part, unk: s.unk, shaded: s.shaded, shape: shapeOf(ctx) }; },
    help: [{ demo: 'tap', say: 'Tap the parts to shade them. Tap One part to write each part.', show: () => ({ tap: true, pts: [] }) }],
    tips: ['Ask "How many equal parts is the whole cut into?"', 'Ask "What is one part?" before "What are the shaded parts?"', 'For find the whole: "Is the number we know the whole, or only some parts?"'],
    coach: [HELPBTN],
    parse, plan,
  };
  function FRt(s) { return s.num + ' of ' + s.den + ' parts'; }
  TK.define(def);
  const open = c => TK.open('fracamount', c);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { fracamount: ['▭ Fraction of an amount', open] });
})();
