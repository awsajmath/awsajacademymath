/* Kit tool: pvslide (Place value slider). New tool (Job 3, 13 Dec; design: Fable 5.2 brief). Its own file: tk/pvchart.js stays.
   What it does: multiplies or divides by 10, 100 or 1,000 on a place value chart. The digits slide left (×) or right (÷), the
   decimal point stays still. Empty whole-number places fill with an orange 0; a 0 that slides past the point drops off.
   Why it was made: 94 lesson set-ups (G3 to G5) named pvslide, and the place value chart had no slide.
   Set-up (as the lessons write it): { n: 30 | '4,200' | '7.3', op: '×' | '÷', by: 10 | 100 | 1000, steps } (steps is ignored).
   Touch (Try it): drag the digit row (row 2) left or right; the digits move together and snap one column at a time; the small
   arrows at its ends move it one place. A counter says "1 place", "2 places". Columns are added when the digits need them.
   Show me: 1 put the number in the chart, 2 slide each digit (an animated slide), 3 the answer in blue; Why and Class echo. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, NS, HELPBTN, size, clamp, svgPt } = TK.util;
  const BLUE = '#1857b8', INK = '#1d2733', GREY = '#8a93a0', C_Y = '#fde68a', C_YB = '#d4a514', C_O = '#ffd8b5', C_OB = '#e07a1f';
  const B = x => `<b>${esc(x)}</b>`;
  const SP = (c, x) => `<span class="dm-${c}">${esc(x)}</span>`;
  // [power, name (two lines), one, many]
  const PV = { 6: ['Millions', 'million', 'millions'], 5: ['Hundred|thousands', 'hundred thousand', 'hundred thousands'], 4: ['Ten|thousands', 'ten thousand', 'ten thousands'],
    3: ['Thousands', 'thousand', 'thousands'], 2: ['Hundreds', 'hundred', 'hundreds'], 1: ['Tens', 'ten', 'tens'], 0: ['Ones', 'one', 'ones'],
    '-1': ['Tenths', 'tenth', 'tenths'], '-2': ['Hundredths', 'hundredth', 'hundredths'], '-3': ['Thousandths', 'thousandth', 'thousandths'], '-4': ['Ten-|thousandths', 'ten-thousandth', 'ten-thousandths'] };
  const HI = 6, LO = -4;
  const comma = s => s.replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  const fmtN = n => comma(String(n));

  // "4,200" / 7.3 / "0.86" -> digits [{ p, d }] (no leading zeros in the whole part, no trailing zeros after the point)
  function digitsOf(v) {
    let t = String(v == null ? '' : v).replace(/[,\s]/g, '');
    if (!/^\d*\.?\d*$/.test(t) || !/\d/.test(t)) t = '0';
    let [I, F] = t.split('.'); I = (I || '').replace(/^0+/, ''); F = (F || '').replace(/0+$/, '');
    const out = [];
    for (let k = 0; k < I.length; k++) out.push({ p: I.length - 1 - k, d: +I[k] });
    for (let k = 0; k < F.length; k++) out.push({ p: -(k + 1), d: +F[k] });
    return out;
  }
  // the digits at a shift: each kept digit, the 0s that drop off (past the point, or in front), the orange 0 places, the value
  function layout(dg, sh) {
    const at = dg.map(x => ({ p: x.p + sh, d: x.d }));
    const nz = at.filter(x => x.d);
    if (!nz.length) return { at: at.map(x => Object.assign(x, { drop: false })), zeros: [0], txt: '0', hi: 0, lo: 0 };
    const top = Math.max(...nz.map(x => x.p)), bot = Math.min(...nz.map(x => x.p));
    at.forEach(x => { x.drop = x.d === 0 && ((x.p < 0 && x.p < bot) || x.p > Math.max(top, 0)); });
    const kept = at.filter(x => !x.drop), hi = Math.max(top, 0), lo = Math.min(...kept.map(x => x.p), 0);
    const zeros = [], map = {}; kept.forEach(x => { map[x.p] = x.d; });
    let I = '', F = '';
    for (let p = hi; p >= lo; p--) { const d = map[p] == null ? (zeros.push(p), 0) : map[p]; if (p >= 0) I += d; else F += d; }
    return { at, zeros, txt: comma(I) + (F ? '.' + F : ''), hi, lo };
  }
  const plc = n => `${n} place${n === 1 ? '' : 's'}`;
  const dname = (p, d) => `${d} ${d === 1 ? PV[p][1] : PV[p][2]}`;

  function parse(cfg) {
    cfg = cfg || {};
    const op = /[÷\/]|div/i.test(String(cfg.op || '')) ? '÷' : '×';
    const by0 = parseInt(String(cfg.by == null ? 10 : cfg.by).replace(/[,\s]/g, ''), 10);
    const by = [10, 100, 1000].includes(by0) ? by0 : 10, k = String(by).length - 1;
    const dg = digitsOf(cfg.n), nTxt = layout(dg, 0).txt;
    return { dg, nTxt, op, by, k, tgt: op === '×' ? k : -k, shift: 0, row2: true, done: false, lit: '' };
  }
  function cols(s) {
    let hi = 1, lo = 0;
    [0, s.tgt, s.shift].forEach(sh => { const L = layout(s.dg, sh); L.at.forEach(x => { hi = Math.max(hi, x.p); lo = Math.min(lo, x.p); }); hi = Math.max(hi, L.hi); lo = Math.min(lo, L.lo); });
    hi = clamp(hi, 0, HI); lo = clamp(lo, LO, 0);
    hi = Math.max(hi, lo < 0 ? 0 : 2); while (hi - lo + 1 < 4 && hi < HI) hi++;
    const out = []; for (let p = hi; p >= lo; p--) out.push(p); return out;
  }
  function shiftRange(s) { const ps = s.dg.map(x => x.p); if (!ps.length) return [0, 0]; return [Math.max(-3, LO - Math.min(...ps)), Math.min(3, HI - Math.max(...ps))]; }

  const HB = 92, R1 = 112, RH = 116, R2 = R1 + RH + 30, H = R2 + RH + 92, LX = 150;
  function geo(s) {
    const C = cols(s), n = C.length, cw = Math.min(130, 860 / n), x0 = LX, W = LX + n * cw + 150;
    return { C, cw, x0, W, X: p => x0 + C.indexOf(p) * cw };
  }
  function card(x, y, w, h, d, f, st, tx, extra = '') {
    return `<g${extra}><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="14" fill="${f}" stroke="${st}" stroke-width="4"/>` +
      `<text x="${x + w / 2}" y="${y + h / 2 + 3}" text-anchor="middle" dominant-baseline="middle" font-size="${Math.min(72, w * 0.7)}" font-weight="800" fill="${tx}" pointer-events="none">${d}</text></g>`;
  }

  // one move of the Show me on the shared motion kit (tk/motion.js): it waits, then plays
  const seqOf = svg => { const M = window.AwsajMotion; if (!svg || !M || !Element.prototype.animate) return null; const q = M.seq(svg); let n = 0;
    return { go: (el, kf, delay, dur, ease) => { if (!el) return; n++; const T = delay + dur, e = ease || 'cubic-bezier(.3,.7,.25,1)'; q.to(el, [Object.assign({}, kf[0], { offset: 0 })].concat(kf.map((k, i) => Object.assign({ easing: e }, k, { offset: (delay + dur * (k.offset != null ? k.offset : i / (kf.length - 1))) / T }))), { ms: T, with: true }); }, play: () => n ? q.play() : null }; };
  const BACK = t => { const m = t.match(/(?:^|[.:?!]) ?([×÷]) (10{1,3}|1,000) = ([\d,]*\d(?:\.\d+)?)/); return m ? { n: m[3], op: m[1] === '×' ? '÷' : '×', by: +m[2].replace(',', '') } : null; };
  const FADE = [{ opacity: 0 }, { opacity: 1 }];
  const def = {
    key: 'pvslide', title: 'Place value slider', icon: '↔️', place: 'tab', kit: 'Number', headH: 0, winId: 'p-pvslide', ctrlAt: 'under',
    winW: (ctx, AW) => Math.min(AW * 0.62, 980),
    init(cfg) { return parse(cfg); },
    // "[ ] × 100 = 52,000": the missing number is found by sliding back (52,000 ÷ 100)
    fromProb(cfg, P) { const b = BACK((P && P.text) || ''); return b && digitsOf(cfg.n).map(x => x.d).join('') === digitsOf(b.n).map(x => x.d).join('') ? Object.assign({}, cfg, b) : null; },
    fix(ctx) { ctx.s.rev = ctx.s.rev || {}; },
    hideAnswer(cfg) { return Object.assign({}, cfg); },
    read() { return []; },
    controls(ctx) {
      const s = ctx.s;
      return [{ t: 'btn', k: 'clear', label: 'Start again', ic: 'rotate-ccw', clear: true, run: () => { const n = JSON.parse(ctx.start || 'null'); if (n) Object.keys(n).forEach(k => { if (k !== 'ink') s[k] = n[k]; }); s.all = false; } }];
    },
    shows(ctx) {
      const s = ctx.s, out = [s.nTxt, fmtN(s.by)];
      if (ctx.mode !== 'show' || s.row2) { out.push(layout(s.dg, s.shift).txt); if (s.shift) out.push(plc(Math.abs(s.shift))); }
      return out;
    },
    steps(ctx) { const p = def.demo(ctx, {}); return p ? p.steps.map(x => ({ say: x.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), run: x.run })) : []; },
    demo(ctx, P) {
      const s0 = JSON.parse(ctx.start || 'null'); if (!s0 || !s0.dg.length || +(ctx.loaded || {}).by === 1) return null;      // (× 1 and ÷ 1: no digit moves)
      // "380 ÷ 10²", "5.82 × 10³": the power of 10 in the words is not the one on this chart
      { const x = String((P && P.text) || '').replace(/,/g, ''), n = String(s0.nTxt).replace(/,/g, ''), E = { '¹': 1, '²': 2, '³': 3, 1: 1, 2: 2, 3: 3 }, m = x.match(new RegExp(`(?<![\\d.])${n.replace('.', '\\.')} [${s0.op}] 10\\^?([¹²³123])(?!\\d)`)); if (m && E[m[1]] !== s0.k && !new RegExp(`${s0.op} ${s0.by}(?!\\d)`).test(x)) return null; }
      const L0 = layout(s0.dg, 0), L1 = layout(s0.dg, s0.tgt), res = L1.txt, k = s0.k, mul = s0.op === '×', dir = mul ? 'left' : 'right';
      const parts = []; for (let p = L0.hi; p >= L0.lo; p--) { const x = s0.dg.find(q => q.p === p); parts.push(dname(p, x ? x.d : 0)); }
      const s1 = parts.length <= 4 ? `Put ${s0.nTxt} in the chart: ${parts.join(', ')}.` : `Put ${s0.nTxt} in the chart.`;
      const s2 = `${mul ? 'Multiply' : 'Divide'} by ${fmtN(s0.by)}. Each digit slides ${plc(k)} ${dir}.`;
      const big = L1.at.filter(x => x.d && !x.drop).sort((a, b) => b.p - a.p)[0];
      let s3 = big ? `${big.d} is now in the ${PV[big.p][2]}. ` : '';
      const zs = L1.zeros, nd = L1.at.filter(x => x.drop).length;
      if (zs.length) s3 += mul ? `0 fills the empty place${zs.length > 1 ? 's' : ''}. ` : `0 goes in the ${zs.map(p => PV[p][2]).join(' and ')}. `;
      if (nd) s3 += `The 0${nd > 1 ? 's' : ''} after the point drop${nd > 1 ? '' : 's'} off. `;
      const bk = BACK((P && P.text) || ''), miss = bk && bk.op === s0.op && bk.by === s0.by && fmtN(bk.n).replace(/,/g, '') === s0.nTxt.replace(/,/g, '');
      const why = miss ? `Check: ${res} ${mul ? '÷' : '×'} ${fmtN(s0.by)} = ${s0.nTxt}.` : `Each digit moves to a place that is worth ${mul ? `${fmtN(s0.by)} times as much` : `1/${fmtN(s0.by)} as much`}.`;
      const echo = `${mul ? 'Multiply' : 'Divide'} by ${esc(fmtN(s0.by))}. Slide ${k} place${k > 1 ? 's' : ''} ${dir}.`;   // givens: plain
      const steps = [
        { say: s1, run: S => { S.row2 = false; S.shift = 0; S.lit = 'r1'; }, anim: c => def.inOrder(c, '[data-r1]') },
        { say: s2, run: S => { S.row2 = true; S.shift = S.tgt; S.lit = 'r2'; }, anim: c => def.slide(c, s0.tgt) },
        { say: s3 + `${s0.nTxt} ${s0.op} ${fmtN(s0.by)} = ${SP('a', res)}.${miss ? `<br>The missing number is ${SP('a', res)}.` : ''}` + TK.EQ.end(why, echo), run: S => { S.lit = ''; S.done = true; }, anim: c => def.inOrder(c, '[data-r2]') },
      ];
      // Try it: read the number in the chart, slide the digits (a move), read the answer
      if (TK.hand) { if (parts.length <= 4) steps[0].try = { ask: `Put ${s0.nTxt} in the chart: ${parts.map(x => x.replace(/^\d/, '[[$&]]')).join(', ')}.` };
        steps[1].try = { move: true, m: 1, ask: `${mul ? 'Multiply' : 'Divide'} by ${fmtN(s0.by)}.<br>Slide the digits. Tap an arrow.`, start: S => { steps[1].run(S); S.shift = 0; S.tm = { t: 'slide', sh: 0, want: s0.tgt }; },
          check: S => S.shift === s0.tgt ? true : !S.shift ? 'Tap an arrow to slide the digits.' : S.shift * s0.tgt < 0 ? `${mul ? 'Multiply: the number gets bigger' : 'Divide: the number gets smaller'}. Slide the other way.` : `You slid ${plc(Math.abs(S.shift))}. Count the 0s in ${fmtN(s0.by)}.` }; }
      return { eq: d => `${TK.EQ.g(s0.nTxt)}${TK.EQ.op(s0.op)}${TK.EQ.g(fmtN(s0.by))}<span class="eq-op">=</span>${TK.EQ.a(res, d)}`, steps, hint: 'Drag the digits left or right.', hidden: true };
    },
    // Show me step 2: the row comes down from row 1, then slides across (Web Animations); the orange 0s come in after
    inOrder(ctx, sel) { const svg = ctx.svg(), mq = seqOf(svg); if (!mq) return null; [...svg.querySelectorAll(sel)].forEach((e, k) => mq.go(e, [{ opacity: 0, transform: 'translate(0px,-18px)' }, { opacity: 1, transform: 'none' }], k * 260, 380)); return mq.play(); },
    slide(ctx, sh) {
      const svg = ctx.v.box.querySelector('svg'), g = svg && svg.querySelector('[data-row2]'); if (!g || !g.animate) return null;
      const G = geo(ctx.s), dx = sh * G.cw, mq = seqOf(svg); if (!mq) return null;
      mq.go(g, [{ transform: `translate(${dx}px, ${R1 - R2}px)`, opacity: 0.5 }, { transform: `translate(${dx}px, 0px)`, opacity: 1, offset: 0.35 }, { transform: 'translate(0px, 0px)', opacity: 1 }], 0, 1700, 'ease-in-out');
      svg.querySelectorAll('[data-arw]').forEach((el, k) => mq.go(el, FADE, 1500 + k * 120, 320));
      svg.querySelectorAll('[data-z]').forEach((el, k) => mq.go(el, FADE, 1800 + k * 160, 320));
      svg.querySelectorAll('[data-drop]').forEach(el => mq.go(el, [{ opacity: 1 }, { opacity: 0.4 }], 1700, 500));
      return mq.play();
    },
    draw(ctx) {
      const s = ctx.s, G = geo(s), W = G.W, cw = G.cw, mv = !!(TK.hand && TK.hand.on(ctx)), gr = !!ctx.tr, ask0 = gr && !ctx.tr.done && !ctx.tr.k && !!TK.hand, show = ctx.mode === 'show' || gr, on2 = !ask0 && (!show || s.row2), HT = H + (mv ? 24 : 0), fin = s.done || s.all;
      const cwI = cw - 18, ch = RH - 12;
      let g = `<rect x="0" y="0" width="${W}" height="${HT}" fill="#fff"/>`;
      // headers and column bodies
      G.C.forEach(p => {
        const x = G.X(p), nm = PV[p][0].split('|'), dec = p < 0;
        g += `<rect x="${x + 3}" y="4" width="${cw - 6}" height="${HB - 8}" rx="12" fill="${dec ? '#eef3fb' : '#f1f4f8'}" stroke="#d5dce5" stroke-width="2"/>`;
        const fs = Math.min(21, (cw - 12) / (Math.max(...nm.map(t => t.length)) * 0.55));
        nm.forEach((t, i) => { g += `<text x="${x + cw / 2}" y="${HB / 2 + (i - (nm.length - 1) / 2) * (fs + 3) + 1}" text-anchor="middle" dominant-baseline="middle" font-size="${fs}" font-weight="800" fill="${INK}">${t}</text>`; });
        g += `<rect x="${x + 3}" y="${R1 - 6}" width="${cw - 6}" height="${R2 + RH - R1 + 6}" rx="12" fill="${dec ? '#f7f9fd' : '#fafbfc'}" stroke="#e1e6ec" stroke-width="2"/>`;
      });
      // the fixed decimal point (only when the chart has decimal places)
      const hasPt = G.C.includes(-1) && G.C.includes(0), px = hasPt ? G.X(-1) : 0;
      // row labels
      const lab = (y, t, f, st) => `<g pointer-events="none"><rect x="10" y="${y + RH / 2 - 30}" width="${LX - 30}" height="56" rx="14" fill="${f}" stroke="${st}" stroke-width="3"/><text x="${10 + (LX - 30) / 2}" y="${y + RH / 2}" text-anchor="middle" dominant-baseline="middle" font-size="${Math.min(30, (LX - 44) / (t.length * 0.56))}" font-weight="800" fill="${INK}">${esc(t)}</text></g>`;
      g += lab(R1, s.nTxt, C_Y, s.lit === 'r1' ? C_OB : C_YB);
      if (on2) g += lab(R2, `${s.op} ${fmtN(s.by)}`, C_O, C_OB);
      // row 1: the number, yellow cards (its own 0 places light)
      const L0 = layout(s.dg, 0);
      if (!ask0) s.dg.forEach(x => { if (G.C.includes(x.p)) g += `<g data-r1="1">${card(G.X(x.p) + 9, R1 + 6, cwI, ch, x.d, C_Y, s.lit === 'r1' ? C_OB : C_YB, INK)}</g>`; });
      if (!ask0) L0.zeros.forEach(p => { if (G.C.includes(p)) g += `<g opacity=".7">${card(G.X(p) + 9, R1 + 6, cwI, ch, 0, '#fff8dc', C_YB, INK)}</g>`; });
      // row 2: where the digits land
      if (!on2) g += `<rect x="${G.x0 + 6}" y="${R2 + 6}" width="${G.C.length * cw - 12}" height="${ch}" rx="14" fill="none" stroke="#c5ccd6" stroke-width="3" stroke-dasharray="10 8"/>`;
      else {
        const L = layout(s.dg, s.shift), idle = !show && s.shift === 0;
        // arrows from each digit in row 1 to where it lands (orange), once it has moved
        if (s.shift) s.dg.forEach(x => { if (!G.C.includes(x.p) || !G.C.includes(x.p + s.shift)) return; const ax = G.X(x.p) + cw / 2, bx = G.X(x.p + s.shift) + cw / 2; g += `<path data-arw="1" d="M${ax} ${R1 + ch + 10} L${bx} ${R2 - 4}" stroke="${C_OB}" stroke-width="4" fill="none" marker-end="url(#pvs-ah)" opacity=".85"/>`; });
        L.zeros.forEach(p => { if (G.C.includes(p) && !idle) g += card(G.X(p) + 9, R2 + 6, cwI, ch, 0, fin ? '#fff' : C_O, fin ? BLUE : C_OB, fin ? BLUE : INK, ' data-z="1"'); });
        let row = '';
        L.at.forEach((x, i) => {
          const X = G.X(s.dg[i].p) + 9 - s.shift * cw;
          if (x.drop) row += `<g data-drop="1" opacity="${fin ? 0.25 : 0.4}">${card(X, R2 + 6, cwI, ch, x.d, '#fff', GREY, GREY)}<path d="M${X + 14} ${R2 + ch - 6} L${X + cwI - 14} ${R2 + 18}" stroke="${GREY}" stroke-width="4"/></g>`;
          else row += '<g data-r2="1">' + (idle ? card(X, R2 + 6, cwI, ch, x.d, '#fff', '#b9c2cc', GREY) : card(X, R2 + 6, cwI, ch, x.d, fin ? '#fff' : C_Y, fin ? BLUE : C_YB, fin ? BLUE : INK)) + '</g>';
        });
        // the row is one part: drag it (Try it); the small arrows at its ends move it one place
        const rl = G.X(s.dg[0] ? s.dg[0].p : 0) - s.shift * cw, rr = rl + s.dg.length * cw;
        g += `<g data-row2="1" class="w2-hit"><rect x="${rl}" y="${R2}" width="${rr - rl}" height="${RH}" fill="transparent"/>${row}</g>`;
        if (!show) {
          const [mn, mx] = shiftRange(s), ay = R2 + RH + 41, arw = (x, d, ok) => `<g data-nudge="${d}" opacity="${ok ? 1 : 0.25}"><circle cx="${x}" cy="${ay}" r="26" fill="#fff" stroke="${C_OB}" stroke-width="3"/><path d="M${x + d * 9} ${ay - 12} L${x - d * 9} ${ay} L${x + d * 9} ${ay + 12}" fill="none" stroke="${C_OB}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>`;
          g += arw(G.x0 + 28, 1, s.shift < mx) + arw(G.x0 + G.C.length * cw - 28, -1, s.shift > mn);
          if (idle) g += `<text x="${(G.x0 + G.x0 + G.C.length * cw) / 2}" y="${R2 + RH + 40}" text-anchor="middle" font-size="24" font-weight="700" fill="${GREY}">Drag the digits left or right</text>`;
        }
        // the counter: "2 places" and which way
        if (s.shift) {
          const n = Math.abs(s.shift), t = `${plc(n)} ${s.shift > 0 ? 'left' : 'right'}`, cx = (G.x0 + G.x0 + G.C.length * cw) / 2, y = R2 + RH + 18;
          g += `<g data-z="1" pointer-events="none"><rect x="${cx - 110}" y="${y}" width="220" height="46" rx="23" fill="${C_O}" stroke="${C_OB}" stroke-width="3"/><text x="${cx}" y="${y + 25}" text-anchor="middle" dominant-baseline="middle" font-size="24" font-weight="800" fill="${INK}">${s.shift > 0 ? '← ' : ''}${t}${s.shift < 0 ? ' →' : ''}</text></g>`;
          // the result as text (Try it only; in Show me the title shows it)
          const vx = W - 18;
          if (!show) g += `<text x="${vx}" y="${y + 25}" text-anchor="end" dominant-baseline="middle" font-size="30" font-weight="800" fill="${fin ? BLUE : INK}">= ${esc(L.txt)}</text>`;
        }
      }
      if (hasPt) [R1, R2].forEach(y => { g += `<circle cx="${px}" cy="${y + RH - 14}" r="11" fill="${INK}" pointer-events="none"/>`; });
      const defs = `<defs><marker id="pvs-ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="${C_OB}"/></marker></defs>`;
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${HT}" xmlns="${NS}" role="img" aria-label="Place value chart: ${esc(s.nTxt)} ${s.op} ${fmtN(s.by)}">${defs}${g}</svg>`;
      size(ctx, W, HT); if (!mv) return;
      { const [mn, mx] = shiftRange(s), y = R2 + RH + 40, xr = G.x0 + G.C.length * cw, go = n => { n = clamp(n, Math.max(mn, -3), Math.min(mx, 3)); if (n === s.shift) return false; s.shift = n; s.tm.sh = n; };
        TK.hand.show(ctx, [{ b: [G.x0, y, 96, 66], k: 'left', l: 'Slide 1 place left', f: () => go(s.shift + 1) }, { b: [xr - 96, y, 96, 66], k: 'right', l: 'Slide 1 place right', f: () => go(s.shift - 1) }], {
          down: p => { if (p[1] < R2 || p[1] > R2 + RH) return false; ctx._sl = [p[0], s.shift]; },
          move: p => { if (!ctx._sl) return; const n = clamp(ctx._sl[1] - Math.round((p[0] - ctx._sl[0]) / cw), Math.max(mn, -3), Math.min(mx, 3)); if (n !== ctx.s.shift) ctx.act(() => { ctx.s.shift = n; ctx.s.tm.sh = n; }); },
          up: () => { ctx._sl = null; } }); }
    },
    parts: '[data-row2], [data-nudge]',
    partLabel: (ctx, el) => el.dataset.nudge != null ? (el.dataset.nudge === '1' ? 'Slide one place left' : 'Slide one place right') : 'The digits (drag left or right)',
    nudge(ctx, d) {
      const s = ctx.s, [mn, mx] = shiftRange(s), n = s.shift + d;
      if (n < mn || n > mx) return ctx.toast('The chart has no more places that way');
      ctx.act(() => { s.shift = n; s.done = false; });
    },
    tap(ctx, el) {
      if (ctx.mode === 'show') return;
      const nd = el.closest && el.closest('[data-nudge]'); if (nd) return def.nudge(ctx, +nd.dataset.nudge);
    },
    mount(ctx) {
      const box = ctx.v.box;
      box.addEventListener('pointerdown', e => { const sv = ctx.svg && ctx.svg(); if (sv) ctx._pd = svgPt(sv, e); }, true);
      if (!window.AwsajW1 || !window.AwsajW1.gestures) return;
      const snapTo = (ref, p) => { const s = ctx.s, G = geo(s), [mn, mx] = shiftRange(s); return clamp(ref.sh - Math.round((p[0] - ref.x) / G.cw), mn, mx); };
      window.AwsajW1.gestures(ctx, {
        grab: el => { if (ctx.mode === 'show') return null; const r = el.closest && el.closest('[data-row2]'); return r && ctx._pd ? { x: ctx._pd[0], sh: ctx.s.shift } : null; },
        over: (ref, p) => {
          const s = ctx.s, n = snapTo(ref, p), r = box.querySelector('[data-row2]');
          if (r) r.setAttribute('transform', `translate(${(s.shift - n) * geo(s).cw} 0)`);
          return { text: n ? `${plc(Math.abs(n))} ${n > 0 ? 'left' : 'right'}` : 'No move', go: true };
        },
        drop: (ref, p) => { const s = ctx.s, n = snapTo(ref, p); if (n === s.shift) return ctx.draw(); ctx.act(() => { s.shift = n; s.done = false; }); },
        noRing: () => true,
      });
    },
    summary: ctx => ({ n: ctx.s.nTxt, op: ctx.s.op, by: ctx.s.by, shift: ctx.s.shift, value: layout(ctx.s.dg, ctx.s.shift).txt }),
    help: [{ demo: 'drag', say: 'Drag the digits left to multiply, right to divide. One place for 10, two for 100, three for 1,000.', show: () => ({ pts: [] }) }],
    tips: ['Say "The digits move. The point stays."', 'Ask "Times 100: how many places? Which way?"'],
    coach: [HELPBTN],
    layout, digitsOf,
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { pvslide: ['↔️ Place value slider', c => TK.open('pvslide', c)] });
})();
