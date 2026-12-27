/* Kit tool: countingstick (Counting stick, planned tool batch B). Set-up keys:
     step (the counting step: 7, 0.1, "1/4", "1 1/2"; 0 too: every mark is 0), from (the start, default 0), hide (true: the
     marks start blank), marks (which marks to show, by index), ask (marks shown as "?", by index: [4, 5] or 4), answer, label.
   The lessons use { step }, { step, ask: [i] }, { step, from } and { step, from, ask: i } (step 0 to 100,000, from up to
   500,000, ask 1 to 12). With no plan the stick has 10 equal sections (marks 0 to 10), more when an asked mark is past 10
   (up to 12). Decimal steps are written as decimals, fraction steps as stacked fractions (mixed numbers past 1).
   Rebuild (tools audit 18 Dec, Tim: "Build it as shown", 17-countingstick-rebuild-before-after.png):
   Show me: def.demo reads the problem (the set-up rarely says the kind) and plays it on its own picture (s.dm), a stick only
   as long as the problem needs, ONE row of numbers under the marks, the asked numbers a dashed "?" until the count gets
   there, the jumps blue arcs above the stick (they hop: tk/hop.js), backwards red:
     times    "6 × 9 =": count in 6s, a hop a step (5 jumps: the middle, 5 × 6 = 30, then a hop a step); 9 (or 11) of a step,
              or a 9 times fact: the known fact 6 × 10 = 60, then one 6 back (a red hop, "− 6")
     divide   "72 ÷ 8 =", "8 × __ = 80": count in 8s to 72, the jumps counted
     count    "Count in 5s: 5, 10, 15, __" (the sequence's numbers shown, the blanks "?"), "4 hands" (the set-up's "?" marks)
     back     "Count back from 25" (from the high end, red hops), "40, 30, __", "2, 1, 0, __"
     next     "What comes after 24?", "I say 22. You say the next number."
     add      "50 + 50 =": start at 50, jump on 50
   The answer is blue at the end with a Why line and a Class echo (TK.EQ.end). Never a plan that does not land on the problem's
   answer (P.ans), and no plan for a problem the stick does not fit (a sum that is not the set-up's, true or false, a compare).
   Try it (mockup panel D): the stick fills the panel's width; tap the stick = one more jump (tap the last jump = take it
   back), tap a mark = show or hide its number; where a jump lands is a "?" until tapped (the class says the number first);
   short "tap" hints under the next blank marks. With a plan the stick is the plan's (its length, its start, backwards for a
   count back). Jumps − / + and Count in − / + are behind the gear (rarely used), with Start − / +, Hide all the numbers /
   Show all the numbers and The middle and the end ("5 × 7 = 35"). Drag along the stick = the jumps drawn to where you stop. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, PB = window.AwsajPB; if (!TK || !W1 || !W2 || !PB) return;
  const { esc, clamp, fmt, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const RMQ = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  const BL = 'var(--dm-blue, #1857b8)', RD = '#c0392b', QC = '#b4530a', JC = { r: RD, o: '#c05a00', g: '#1e7b34' };      // jumps: back red, the parts of a split orange and green
  if (!document.getElementById('tk-css-countingstick')) {
    const st = document.createElement('style'); st.id = 'tk-css-countingstick';
    st.textContent = `.wyt.narrow[data-tool="countingstick"] .wy-sg { gap: 4px; }
.wyt.narrow[data-tool="countingstick"] .wy-cv { min-width: 44px; padding: 0 2px; }
.wyt .cs-dm .cs-sec { cursor: default; }
.wyt .cs-arc { fill: none; stroke-linecap: round; pointer-events: none; }
.wyt .cs-qb { fill: var(--win); stroke: ${QC}; stroke-width: 3.5; stroke-dasharray: 9 6; }
.wyt .cs-qt { fill: ${QC}; }
.wyt .cs-ab { fill: var(--win); stroke: ${BL}; stroke-width: 4; }
.wyt .cs-bt, .wyt .cs-bt text, .wyt .cs-tap { fill: ${BL}; }
.wyt .cs-tap { font-weight: 700; pointer-events: none; }
.wyt .cs-cap { fill: var(--ink); font-weight: 700; pointer-events: none; }
.wyt .cs-cap tspan.q { fill: ${BL}; }
.wyt .cs-mk.cs-j .w2-q rect { stroke: ${QC}; stroke-dasharray: 9 6; }
.wyt.narrow.dmstack.wy-hasdm:not(.wy-dmon)[data-tool="countingstick"] .wy-mrow { flex-wrap: wrap; }
.wyt.narrow.dmstack.wy-hasdm:not(.wy-dmon)[data-tool="countingstick"] .wy-eqn { flex-basis: auto; min-width: 0; }`;
    document.head.appendChild(st);
  }
  // W / X1: the stick is laid out for its room so the numbers show at the kit's readable size (tool_read; draw sets them)
  // SY / SH: the stick's top and thickness (draw sets them)
  let W = 1100, X1 = 1010, X0 = 90, SY = 140, SH = 58; const FS = 36;
  // a number as a / b (b a power of 10 for decimals); null when it cannot be read
  function rat(v) {
    if (typeof v === 'number' && isFinite(v)) { const t = String(+v.toFixed(9)), k = t.includes('.') ? t.split('.')[1].length : 0; return { a: Math.round(v * 10 ** k), b: 10 ** k, dec: k }; }
    const s = String(v == null ? '' : v).trim().replace(/,/g, '').replace(/[−–]/g, '-');
    let m = s.match(/^(\d+)\s+(\d+)\/(\d+)$/); if (m && +m[3]) return { a: +m[1] * +m[3] + +m[2], b: +m[3], dec: -1 };
    m = s.match(/^(\d+)\/(\d+)$/); if (m && +m[2]) return { a: +m[1], b: +m[2], dec: -1 };
    if (/^-?\d*\.?\d+$/.test(s)) return rat(parseFloat(s));
    return null;
  }
  const lcm = (a, b) => a / PB.gcd(a, b) * b;
  function valText(s, i) {
    const D = lcm(s.sb, s.fb), n = s.fa * (D / s.fb) + i * s.sa * (D / s.sb);
    if (s.frac) return n < 0 ? '−' + PB.fracStr(-n, D) : PB.fracStr(n, D);
    const dp = Math.max(s.sdec, s.fdec); return fmt(n / D, dp > 0 ? dp : undefined);
  }
  const stepText = s => s.frac ? PB.fracStr(s.sa, s.sb) : fmt(s.sa / s.sb, s.sdec > 0 ? s.sdec : undefined);
  const vOf = (s, i) => +(s.fa / s.fb + i * s.sa / s.sb).toFixed(9);
  const xOf = (s, i) => X0 + (X1 - X0) * i / s.N;
  // Try it's jumps: from the start mark k0, forwards or (a count back) backwards; jump j goes from at(j) to at(j + 1)
  const k0Of = s => clamp(s.k0 || 0, 0, s.N), dirOf = s => s.back ? -1 : 1;
  const atJ = (s, j) => k0Of(s) + dirOf(s) * j;
  const maxJ = s => s.back ? k0Of(s) : s.N - k0Of(s);
  const landOf = s => s.cnt ? atJ(s, s.cnt) : -1;
  // a jump's arc above the stick and its arrow head (tip on the mark it lands on); the hop (tk/hop.js) runs along the arc
  function arc(xa, xb, y, h, col, sw, attrs, label, lfs) {
    const xm = (xa + xb) / 2, d = `M${xa.toFixed(1)} ${y} Q${xm.toFixed(1)} ${(y - 2 * h).toFixed(1)} ${xb.toFixed(1)} ${y}`;
    const ang = Math.atan2(2 * h, xb - xm), hl = clamp(sw * 4.2, 14, 24), hw = hl * 0.6;
    const bx = xb - hl * Math.cos(ang), by = y - hl * Math.sin(ang), nx = -Math.sin(ang), ny = Math.cos(ang);
    const head = `M${xb.toFixed(1)} ${y}L${(bx + nx * hw).toFixed(1)} ${(by + ny * hw).toFixed(1)}L${(bx - nx * hw).toFixed(1)} ${(by - ny * hw).toFixed(1)}Z`;
    return `<g class="cs-hop"${attrs || ''}><path class="cs-arc" d="${d}" stroke="${col}" stroke-width="${sw}"/><path class="cs-head" d="${head}" fill="${col}" pointer-events="none"/>` +
      (label ? `<text class="cs-hl" x="${xm.toFixed(1)}" y="${(y - h - 18).toFixed(1)}" font-size="${lfs || 30}" font-weight="700" text-anchor="middle" dominant-baseline="middle" fill="${col}" pointer-events="none">${esc(label)}</text>` : '') + '</g>';
  }
  function hopIt(ctx, root, gs, fast) {
    const H = window.AwsajHop; if (!H || !root || !gs.length) return null;
    const items = gs.map(g => ({ path: g.el.querySelector('.cs-arc'), head: [...g.el.querySelectorAll('.cs-head')], show: [...g.el.querySelectorAll('.cs-hl')].concat(g.show || []) })).filter(x => x.path);
    const k = items.length, many = fast || k > 2;
    return items.length ? H.play(root, items, many ? { ms: clamp(Math.round(2200 / k), 170, 560), bounce: k > 5 ? 1 : 300, gap: k > 5 ? 10 : 60 } : {}) : null;
  }

  /* ---------------- Show me: the plan's picture (s.dm). D = the stick ({ sa, sb, sdec, fa, fb, fdec, frac, N }) and
     L: each mark's number: '' (not yet), 'on', 'q' (a dashed "?"), 'a' (the answer: blue, boxed), 'b' (blue: the start of a
     count back, a known fact), H: the jumps [{ a, b, c: 'b' | 'r', t: label }] */
  const DW = 1000;
  const digits = t => String(t).replace(/(\d+)\/(\d+)/g, '00').length, len = t => digits(t) - (String(t).match(/[, ]/g) || []).length * 0.5 + (String(t).match(/[A-Zm]/g) || []).length * 0.4;
  function dmLay(D, H) {
    const vals = D.L.map((x, i) => D.T && D.T[i] != null ? String(D.T[i]) : valText(D, i));
    const wide = Math.max(...vals.map(digits));
    const x0 = clamp(wide * 13 + 24, 44, 110), x1 = DW - x0, sp = (x1 - x0) / D.N;
    let fs = Math.round(clamp(Math.min(...vals.map(t => W1.fitSize(t, Math.min(sp - 6, 260), 46))), 18, 46)), show = null; const frac = D.frac;
    // told steps (showmore.js): D.use = the marks written in any step, D.bx = the ones that get a box. The numbers are as big as fits between neighbors
    if (D.use) { const u = D.use, fit = (i, k) => (sp * (k - i) - 11 - (D.bx.includes(i) ? 8 : 0) - (D.bx.includes(k) ? 8 : 0)) / ((len(vals[i]) + len(vals[k])) / 2 * 0.62); fs = Math.round(clamp(Math.min(46, 200 / Math.max(...u.map(i => len(vals[i]))) / 0.62, ...u.slice(1).map((k, j) => fit(u[j], k))), 18, 46)); }
    // a long stick or wide numbers (18 tens, 1,000 to 2,000): fewer numbers, big enough to read. First the "?", the answers and the
    // number the count is on, then the ends, every fifth mark, and the others where they fit
    if (fs < (D.use ? 22 : 30) && !frac && !D.T) {
      fs = D.use ? 26 : 34; show = new Set(); const last = D.H.length ? D.H[D.H.length - 1].b : -1, w = i => digits(vals[i]) * fs * 0.6 + 16, put = i => { if (D.L[i] && ![...show].some(k => k !== i && Math.abs(k - i) * sp < (w(i) + w(k)) / 2)) show.add(i); };
      const all = D.L.map((x, i) => i); all.filter(i => D.L[i] === 'q' || D.L[i] === 'a').forEach(put); if (last >= 0) put(last); put(0); put(D.N); all.filter(i => i % 5 === 0).forEach(put); all.filter(i => i % 2 === 0).forEach(put); all.forEach(put);
    }
    const hl = D.H.some(h => h.t), ah = D.big ? 80 : clamp(sp * 0.42, 26, 86);
    const top = 14 + (hl ? 44 : 0) + ah * 1.05, sh0 = clamp(sp * 0.55, 64, 96);
    const rest = 30 + fs * (frac ? 1.1 : 0.62) + fs * (frac ? 1.2 : 0.8) + 22;
    // a taller room: a thicker stick (up to 140), the rest of the room shared above and below
    const sh = clamp(sh0 + (H - (top + sh0 + rest)) * 0.35, sh0, Math.max(sh0, 140));
    const ly = top + sh + 30 + fs * (frac ? 1.1 : 0.62), cont = ly + fs * (frac ? 1.2 : 0.8) + 22;
    return { x0, x1, sp, fs, ah, sy: top, sh, ly, cont, dy: Math.max(0, (H - cont) / 2), vals, show };
  }
  function renderDemo(D, H) {
    const G = dmLay(D, H), xs = i => G.x0 + G.sp * i; let g = '';
    for (let i = 0; i < D.N; i++) g += `<rect class="cs-sec ${i % 2 ? 'b' : 'a'}" x="${xs(i).toFixed(1)}" y="${G.sy.toFixed(1)}" width="${G.sp.toFixed(1)}" height="${G.sh.toFixed(1)}"/>`;
    g += `<rect x="${G.x0}" y="${G.sy.toFixed(1)}" width="${(G.x1 - G.x0).toFixed(1)}" height="${G.sh.toFixed(1)}" rx="6" fill="none" stroke="var(--pb-edge)" stroke-width="4" pointer-events="none"/>`;
    for (let i = 0; i <= D.N; i++) g += `<line class="cs-tick" x1="${xs(i).toFixed(1)}" x2="${xs(i).toFixed(1)}" y1="${(G.sy - 9).toFixed(1)}" y2="${(G.sy + G.sh + 10).toFixed(1)}"/>`;
    D.L.forEach((st, i) => {
      if (!st || G.show && !G.show.has(i)) return;
      const x = xs(i), t = G.vals[i], fs = G.fs, bw = D.use ? Math.max(len(t) * fs * 0.62 + 16, fs * 1.25) : Math.min(G.show ? 999 : G.sp - 4, Math.max(digits(t) * fs * 0.62 + 26, fs * 1.5)), bh = fs * (D.frac ? 2.2 : 1.45);
      let inner = '';
      if (st === 'q') inner = `<rect class="cs-qb" x="${(x - bw / 2).toFixed(1)}" y="${(G.ly - bh / 2).toFixed(1)}" width="${bw.toFixed(1)}" height="${bh.toFixed(1)}" rx="10"/><text class="cs-qt" x="${x.toFixed(1)}" y="${(G.ly + 1).toFixed(1)}" font-size="${fs}" font-weight="700" text-anchor="middle" dominant-baseline="middle">?</text>`;
      else if (st === 'a') inner = `<rect class="cs-ab" x="${(x - bw / 2).toFixed(1)}" y="${(G.ly - bh / 2).toFixed(1)}" width="${bw.toFixed(1)}" height="${bh.toFixed(1)}" rx="10"/><g class="cs-bt">${PB.textSVG(x, G.ly, t, fs, 'cs-bt')}</g>`;
      else inner = `<g class="${st === 'b' ? 'cs-bt' : ''}">${PB.textSVG(x, G.ly, t, fs, st === 'b' ? 'cs-bt' : 't-ink')}</g>`;
      g += `<g class="cs-lab" data-l="${i}" data-st="${st}">${inner}</g>`;
    });
    D.H.forEach((h, k) => {
      const xa = xs(h.a), xb = xs(h.b), ht = Math.min(G.ah, Math.abs(xb - xa) * 0.5);
      g += arc(xa, xb, G.sy - 8, ht, JC[h.c] || BL, 5, ` data-h="${h.a}-${h.b}-${h.c}" data-k="${k}"`, h.t, 32);
    });
    const Ht = Math.max(H, Math.ceil(G.cont));
    return { svg: `<svg viewBox="0 0 ${DW} ${Ht}" xmlns="${NS}" class="cs-dm" role="img" aria-label="Counting stick, count in ${esc(stepText(D))}"><g class="cs-g" transform="translate(0 ${G.dy.toFixed(1)})">${g}</g></svg>`, W: DW, H: Ht, fs: G.fs };
  }
  // one step to the next: the new jumps hop one after another (the number where each lands shows as it lands), any other
  // number that changed fades in
  function morph(ctx, D0, D1) {
    const svg = ctx.svg(), root = svg && svg.querySelector('.cs-g'); if (!root) return null;
    const had = new Set(D0.H.map(h => `${h.a}-${h.b}-${h.c}`));
    const hops = [...root.querySelectorAll('.cs-hop[data-h]')].filter(el => !had.has(el.dataset.h));
    const lab = i => root.querySelector(`.cs-lab[data-l="${i}"]`), changed = new Set();
    D1.L.forEach((st, i) => { if (st && st !== D0.L[i]) changed.add(i); });
    const gs = hops.map(el => { const b = +el.dataset.h.split('-')[1]; const sh = changed.has(b) && lab(b) ? [lab(b)] : []; changed.delete(b); return { el, show: sh }; });
    const an = [];
    if (Element.prototype.animate) changed.forEach(i => { const el = lab(i); if (el) { try { an.push(el.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 420, delay: 120, easing: 'ease-out', fill: 'backwards' })); } catch (e) { /* */ } } });
    const hp = hopIt(ctx, root, gs);
    if (!hp && Element.prototype.animate) gs.forEach((x, k) => { try { an.push(x.el.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 300, delay: k * 120, fill: 'backwards' })); } catch (e) { /* */ } });
    return { ms: Math.max((hp && hp.ms) || 0, 540, hp ? 0 : gs.length * 120 + 300), stop: () => { if (hp) hp.stop(); an.forEach(a => { try { a.finish(); } catch (e) { /* */ } }); } };
  }
  /* Try it: the student jumps on the stick (a tap = the next jump, its number shows as it lands; a "?" stays a "?"). After the
     first move, a step of 1 jump asks for the number on the card, as the last step does (tk.js). */
  function handOf(list, i, moves) {
    const D = list[i].D, P = i ? list[i - 1].D : null; if (!P || i === list.length - 1) return undefined;
    const nh = D.H.slice(P.H.length), n = nh.length; if (!n || n > 6 || D.H.length <= P.H.length || P.H.some((h, k) => h.a !== D.H[k].a || h.b !== D.H[k].b)) return undefined;
    const sv = PB.htmlNum(stepText(D)), back = nh[0].b < nh[0].a, bx = k => PB.htmlNum(valText(D, k)).replace(/(^|>)(−?[\d,.]+)(?=<|$)/g, '$1[[$2]]'), q = nh.map(h => h.b).filter(b => P.L[b] === 'q' || n === 1 && P.L[b] !== 'on' && P.L[b] !== 'b').filter(b => n === 1 || new RegExp(`(?<![\\d,.])${valText(D, b).replace(/[.]/g, '\\.')}(?![\\d]|,\\d)`).test(list[i].say.replace(/<[^>]+>/g, ' ')));
    const w = back ? ' back' : '', more = P.H.length && !P.H.some(h => h.t), ask = `Make ${n} ${more ? 'more ' : ''}jump${n === 1 ? '' : 's'}${w} of ${sv}. Tap the stick.`;
    const hint = q => q.length ? `Start at ${PB.htmlNum(valText(D, back ? q[0] + 1 : q[0] - 1))}. ${back ? 'Take away' : 'Add'} ${sv}.` : undefined;
    const dir = back ? -1 : 1, st = nh[0].a, end = back ? 0 : D.N, max = Math.min(Math.abs(end - st), n + 1);
    if (moves >= 2 || n === 1 && moves) return n > 1 ? undefined : { ask: `Jump${w} ${sv}${more ? ' more' : ''}. You land on ${bx(nh[0].b)}.`, hint: hint(q) };
    return { move: true, ask, start: S => { S.dm = JSON.parse(JSON.stringify(P)); S.T = { m: 'jump', n: 0, to: n, max, st, dir, c: nh[0].c, ts: nh.map(h => h.t), L: D.L, H0: P.H.length }; }, 
      check: S => S.T.n === n ? true : S.T.n ? `You made ${S.T.n} jump${S.T.n === 1 ? '' : 's'}.` : 'Tap the stick to jump.' };
  }
  function drawHand(ctx, rm) {
    const s = ctx.s, T = s.T, D = JSON.parse(JSON.stringify(s.dm)), Hd = clamp(Math.round(DW * (rm.w > 40 && rm.h > 40 ? rm.h / rm.w : 0.45)), 300, 900);
    for (let k = 1; k <= T.n; k++) { const b = T.st + T.dir * k; D.H.push({ a: b - T.dir, b, c: T.c, t: T.ts[k - 1] || '' }); if (!D.L[b] || D.L[b] === 'on') D.L[b] = 'on'; }
    const out = renderDemo(D, Hd), G = dmLay(D, Hd), k = Math.max(out.W / Math.max(60, rm.w), out.H / Math.max(60, rm.h)), at = T.st + T.dir * T.n, can = T.n < T.max, x = G.x0 + G.sp * Math.min(at, at + T.dir), y = G.sy + G.dy;
    const hy = Math.min(48 * k, 140), top = Math.min(y, y + G.sh / 2 - hy / 2), hh = Math.max(G.sh, hy);
    let g = can ? `<g data-hand="jump" role="button" tabindex="0" aria-label="Make 1 jump" style="cursor:pointer;outline:none;touch-action:manipulation"><rect x="${G.x0 - 10}" y="${top - 10}" width="${G.x1 - G.x0 + 20}" height="${hh + 20}" fill="transparent"/><rect x="${x + 1}" y="${y - 3}" width="${G.sp - 2}" height="${G.sh + 6}" rx="8" fill="rgba(255,255,255,.55)" stroke="#1857b8" stroke-width="6" stroke-dasharray="13 8"/></g>` : '';
    if (T.n) g += window.AwsajArr.backBtn(T.dir < 0 ? 30 * k : DW - 30 * k, 30 * k, k);
    ctx.v.box.innerHTML = out.svg.replace('<svg ', '<svg data-try="jump" ').replace(/<\/svg>$/, g + '</svg>'); ctx._dmSvg = null; ctx.minFs = out.fs; size(ctx, out.W, out.H);
    window.AwsajArr.touch(ctx, h => { if (ctx.hop && ctx.hop.stop) ctx.hop.stop(); ctx.act(() => { const t = ctx.s.T; if (h === 'jump') t.n++; else t.n--; }); const el = h === 'jump' && [...ctx.svg().querySelectorAll('.cs-hop')].pop(); if (el && !RMQ()) ctx.hop = hopIt(ctx, ctx.svg(), [{ el }], true); });
  }
  const frameSteps = list => { let mv = 0; return list.map((x, i) => {
    const j = JSON.stringify(x.D), prev = i ? list[i - 1].D : null;
    const tr = x.try !== undefined ? x.try : handOf(list, i, mv); if (tr && tr.move) mv++;
    return { say: x.say, try: tr, run: S => { S.dm = JSON.parse(j); }, anim: prev ? ctx => morph(ctx, prev, x.D) : null };
  }); };

  /* ---------------- the plans */
  const cl = o => JSON.parse(JSON.stringify(o));
  function geo(step, from, N) {
    const st = typeof step === 'object' ? step : rat(step), fr = typeof from === 'object' ? from : rat(from); if (!st || !fr) return null;
    return { sa: st.a, sb: st.b, sdec: Math.max(0, st.dec), fa: fr.a, fb: fr.b, fdec: Math.max(0, fr.dec), frac: st.dec < 0 || fr.dec < 0, N };
  }
  const geoOf = (S, N) => ({ sa: S.sa, sb: S.sb, sdec: S.sdec, fa: S.fa, fb: S.fb, fdec: S.fdec, frac: S.frac, N });
  const A = x => `<span class="dm-a">${x}</span>`, B = x => `<b>${x}</b>`, Y = x => `<span class="dm-y">${x}</span>`;
  const NW = { 2: 'twos', 3: 'threes', 4: 'fours', 5: 'fives', 6: 'sixes', 7: 'sevens', 8: 'eights', 9: 'nines', 10: 'tens', 11: 'elevens', 12: 'twelves', 100: 'hundreds' };
  const SG = { 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine', 10: 'ten', 11: 'eleven', 12: 'twelve', 100: 'hundred' };
  const ofW = (n, m) => n === 1 ? `1 ${SG[m] || fmt(m)}` : `${n} ${NW[m] || fmt(m) + 's'}`;
  // a list of numbers to say: all of them, or the first few … the last
  const runTxt = (vals, boldLast) => { const v = vals.length > 8 ? [vals[0], vals[1], vals[2], '…', vals[vals.length - 1]] : vals; return v.map((x, i) => i === v.length - 1 && boldLast ? B(x) : x).join(', ').replace(', …,', ' …'); };
  /* a count along the stick from mark k0 (dir +1 on, −1 back) to the targets (the "?" marks); the steps: the stick (the start
     and the given numbers, "?" on the targets), then one step a hop (a run of given numbers in one step; a long count: 5
     jumps, the middle, then a hop a step), at most 5 hop steps; the last is the answer with Why and Class echo */
  function countPlan(G, o) {
    const dir = o.dir || 1, k0 = o.k0 || 0, sv = stepText(G), given = o.given || new Set();
    const tg = [...new Set(o.targets)].filter(i => (i - k0) * dir > 0).sort((a, b) => (a - b) * dir);
    if (!tg.length) return null;
    const end = tg[tg.length - 1], pOf = i => (i - k0) * dir, mk = p => k0 + dir * p, n = pOf(end);
    const D0 = Object.assign(cl(G), { L: [], H: [] });
    for (let i = 0; i <= G.N; i++) D0.L.push(given.has(i) || (o.before && (i - k0) * dir < 0) ? 'on' : '');
    D0.L[k0] = o.startB ? 'b' : 'on';
    tg.forEach(i => { D0.L[i] = 'q'; });
    if (o.keep != null) D0.L[o.keep] = 'b';
    // where each step ends (in jumps from the start)
    let ends = [], e = 0;
    tg.map(pOf).forEach(t => {
      const gap = t - e;
      if (gap > 1 && given.has(mk(t - 1))) ends.push(t - 1);
      else if (gap > 5) { ends.push(e + 5); if (gap - 5 >= 5) ends.push(e + 10); for (let p = ends[ends.length - 1] + 1; p < t; p++) ends.push(p); }
      else for (let p = e + 1; p < t; p++) ends.push(p);
      ends.push(t); e = t;
    });
    if (o.split && n >= 4) ends = [Math.ceil(n / 2), n];
    ends = [...new Set(ends)].sort((a, b) => a - b);
    const isT = new Set(tg.map(pOf));
    while (ends.length > 5) {      // merge: drop the end with the smallest step, a target last
      let best = -1, bw = 1e9;
      for (let k = 0; k < ends.length - 1; k++) { const w = (ends[k] - (k ? ends[k - 1] : 0)) + (ends[k + 1] - ends[k]) + (isT.has(ends[k]) ? 100 : 0); if (w < bw) { bw = w; best = k; } }
      ends.splice(best, 1);
    }
    const out = [{ say: o.intro, D: cl(D0) }];
    let D = cl(D0), prev = 0;
    const lead = [];
    ends.forEach((f, k) => {
      D = cl(D);
      for (let p = prev + 1; p <= f; p++) {
        const a = mk(p - 1), b = mk(p); D.H.push({ a, b, c: dir > 0 ? 'b' : 'r', t: o.num ? String(p) : '' });
        if (b === o.keep) continue;
        D.L[b] = D.L[b] === 'q' ? 'a' : D.L[b] === 'b' ? 'b' : 'on';
      }
      const vals = []; for (let p = prev + 1; p <= f; p++) vals.push(valText(G, mk(p)));
      const last = k === ends.length - 1, m = f - prev;
      let say;
      if (m === 1) say = `${o.num ? `Jump ${f}: ` : `${dir > 0 ? '+' : '−'}${sv}: `}${B(vals[0])}.`;
      else if (o.mid && prev === 0 && f === 5 && vOf(G, k0) === 0) say = `5 jumps: ${runTxt(vals, false)}. ${B(`5 × ${sv} = ${vals[4]}`)}, the middle.`;
      else if (o.mid && prev === 5 && f === 10 && vOf(G, k0) === 0) say = `5 more jumps: ${runTxt(vals, false)}. ${B(`10 × ${sv} = ${vals[4]}`)}.`;
      else say = `${m} jumps: ${runTxt(vals, true)}.`;
      lead.push(...vals);
      if (last) {
        const all = (vOf(G, k0) !== 0 || dir < 0 ? [valText(G, k0)] : []).concat(lead);
        say = `${o.listEnd === false ? '' : runTxt(all.slice(0, -1).concat([A(all[all.length - 1])]), false) + '. '}${o.lead}` + TK.EQ.end(o.why, o.echo);
      }
      out.push({ say, D: cl(D) }); prev = f;
    });
    return out.length >= 2 && out.length <= 6 ? out : null;
  }
  // a times fact from a known fact (Tim's mockup A): 6 × 9 = 6 × 10 − 6 (9 of a step), 6 × 11 = 6 × 10 + 6
  function knownPlan(m, n, a, b, R) {
    const N = n === 9 ? 10 : 11, G = geo(m, 0, N), more = n === 11, sv = fmt(m), ten = fmt(10 * m);
    const D0 = Object.assign(cl(G), { L: [], H: [] });
    for (let i = 0; i <= N; i++) D0.L.push(''); D0.L[0] = 'on'; D0.L[n] = 'q';
    const out = [{ say: `${fmt(a)} × ${fmt(b)} is ${ofW(n, m)}. ${n} is 1 ${more ? 'more' : 'less'} than 10, so use ${sv} × 10.`, D: cl(D0) }];
    const D1 = cl(D0); for (let i = 1; i <= 10; i++) { D1.H.push({ a: i - 1, b: i, c: 'b', t: '' }); if (i !== n) D1.L[i] = 'on'; } D1.L[10] = 'b';
    out.push({ say: `Count in ${sv}s, 10 jumps: ${runTxt([...Array(10)].map((x, i) => fmt((i + 1) * m)), false)}. ${B(`${sv} × 10 = ${ten}`)}.`, D: D1 });
    const D2 = cl(D1); D2.H = [{ a: 10, b: n, c: more ? 'b' : 'r', t: `${more ? '+' : '−'} ${sv}` }]; D2.L[n] = 'a';
    out.push({ say: `${ten} ${more ? 'and' : 'take away'} ${sv} ${more ? 'more ' : ''}is ${A(fmt(R))}. So ${fmt(a)} × ${fmt(b)} = ${fmt(R)}.` +
      TK.EQ.end(`${ofW(n, m)} is one ${sv} ${more ? 'more' : 'less'} than ${ofW(10, m)}.`, `${sv} times 10 is ${B(ten)}. ${ten} ${more ? 'and' : 'take away'} ${sv} is ${B(fmt(R))}.`), D: D2 });
    return out;
  }

  /* ---------------- read the problem: which plan, with which numbers (null: no plan) */
  function cleanText(P) {
    let t = String(P.text || '').replace(/Feedback[\s\S]*$/, '').replace(/\s+/g, ' ');
    // the lesson's title is in the problem's text ("Count in 2s, 5s and 10s"): its words are not the question's
    t = t.replace(/\b[MSWK](?:Make|See|Write|Know) it ›/g, ' ');
    const ttl = String(document.title || '').split(' · ')[0].trim();
    if (ttl.length > 3) t = t.replace(new RegExp('((?:\\b(?:I|We|You) Do|Know it|Practice)\\s*)' + ttl.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')), '$1 ');
    return t.replace(/(\d),(\d{3})(?!\d)/g, '$1$2').replace(/(\d),(\d{3})(?!\d)/g, '$1$2').replace(/[−–]/g, '−');
  }
  // the guide's words for this problem (its teaching point): "6 × 10 = 60. Take away 6."
  function guideText() {
    try { const q = window.AwsajPlayer && window.AwsajPlayer.currentProblem && window.AwsajPlayer.currentProblem(), gp = (window.LESSON || {}).guideProblems || {}, g = q && gp[q.key || q.label];
      return g && g.html ? String(g.html).replace(/<details[\s\S]*?<\/details>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/&[a-z]+;/g, ' ') : ''; } catch (e) { return ''; }
  }
  // "10, 20, , 40," / "2, 1, 0, " / "Count in 3s: 30, 33, 36, , ,": the numbers (null: a blank), the first run with 2 numbers or more
  function seqOf(t) {
    const re = /(?<![\d.\/])(−?\d+(?:\.\d+)?)(?![\d\/]|\.\d)/g; let m;
    while ((m = re.exec(t))) {
      const it = [m[1]]; let i = m.index + m[0].length;
      for (;;) {
        const c = t.slice(i).match(/^\s*,\s*/); if (!c) break; i += c[0].length;
        const n = t.slice(i).match(/^(−?\d+(?:\.\d+)?)(?![\d\/]|\.\d)/);
        if (n) { it.push(n[1]); i += n[0].length; } else it.push(null);
      }
      const nums = it.filter(x => x != null);
      if (nums.length >= 2 && it.length >= 3) return it.map(x => x == null ? null : +x.replace('−', '-'));
    }
    return null;
  }
  const NOUN = /^(hands?|pairs?|box(?:es)?|coins?|jars?|bags?|groups?|rows?|packs?|towers?|weeks?|cars?|bikes?|tables?|plates?|vases?|trays?|teams?|bunches|bunch|nests?|cups?|tens|hundreds|thousands)$/i;
  function readProb(P, S0) {
    const t = cleanText(P), low = t.toLowerCase();
    const ans = (P.ans || []).map(Number).filter(Number.isFinite), has = v => ans.some(x => Math.abs(x - v) < 1e-7 || (v < 0 && Math.abs(x + v) < 1e-7));
    const lands = (...v) => !ans.length || v.every(has);
    const sS = S0.sa / S0.sb;
    const tStep = (low.match(/count(?:ing)? (?:on |back |up )?(?:in|by) (\d+)s\b/) || [])[1];
    const step = tStep ? +tStep : null;
    let m;
    if (/true or false|\btrue\b.*\bfalse\b|[<>]|circle <|\bcompare\b|odd or even|\bround\b/i.test(t)) return null;
    // count back from 25 (to the set-up's start, or the answer's lowest number)
    if ((m = low.match(/counts? back (?:in (\d+)s )?from (−?\d+)(?!\d)|counting back (?:in (\d+)s )?from (−?\d+)(?!\d)/))) {
      if (m[4] != null) { m[1] = m[3]; m[2] = m[4]; }
      const s = +(m[1] || step || sS), H0 = +m[2].replace('−', '-'); if (!(s > 0) || !Number.isInteger(s)) return null;
      const lowV = ans.length ? Math.min(...ans.filter(v => v < H0 && Math.abs((H0 - v) / s - Math.round((H0 - v) / s)) < 1e-9)) : vOf(S0, 0);
      const n = Math.round((H0 - lowV) / s); if (!(n >= 1 && n <= 12)) return null;
      return { kind: 'back', s, hi: H0, n, lo: lowV };
    }
    // what comes after / before N; "I say 22. You say the next number."
    let nx = null;
    if ((m = low.match(/comes? (?:just )?(after|before) (−?\d+)(?!\d)/))) nx = { after: m[1] === 'after', N: +m[2].replace('−', '-') };
    else if ((m = low.match(/\bsay (\d+)\.? (?:you say )?(?:the )?next number/) || low.match(/\bthe next number after (\d+)/))) nx = { after: true, N: +m[1] };
    if (nx && !seqOf(t)) {
      const s = step || 1, N = nx.N, R = nx.after ? N + s : N - s;
      if (!Number.isInteger(N) || !lands(R)) return null;
      return { kind: 'next', s, N, R, after: nx.after };
    }
    // a sum: times, divide, a missing factor, add
    const ops = (t.match(/\d\s*[×÷]\s*(?:\d|_|□|\?)|(?:_|□|\?)\s*[×÷]\s*\d|\d\s*\+\s*\d/g) || []).length;
    const ex = P.ex && !P.ex.miss ? P.ex : null, exm = P.ex && P.ex.miss ? P.ex : P.exA || null;
    const isInt = v => Number.isInteger(v) && v >= 0;
    // every answer is a number of this sum (a box with 3 questions has 3 answers)
    const only = (...v) => !ans.length || ans.every(x => v.some(y => Math.abs(x - y) < 1e-9));
    // the known fact in the words: "Find 6 × 9. Find 6 × 10, then take away 6."
    if ((m = t.match(/(?<![\d.])(\d+) × (9|11)(?!\d|\.\d)/)) && new RegExp(`(?<![\\d.])${m[1]} × 10(?!\\d)`).test(t) && /take away|less|subtract|add|more/i.test(t)) {
      const a = +m[1], n = +m[2], R = a * n;
      if (a >= 2 && a <= 12 && lands(R) && only(R, a * 10, a, n, 10)) return { kind: 'times', a, b: n, s: a, n, R };
    }
    if ((ops > 1 && /[×÷+]/.test(t)) || (t.match(/[×÷]/g) || []).length > 1) return null;
    if (ex && ex.op === '*' && isInt(ex.a) && isInt(ex.b)) {
      const R = ex.a * ex.b; if (!lands(R) || (ex.r != null && ex.r !== R && !has(R))) return null;
      const s = [ex.a, ex.b].includes(sS) ? sS : null; if (s == null || s < 1) return null;
      const n = s === ex.a ? ex.b : ex.a; if (n < 1 || n > 12 || !only(R, ex.a, ex.b)) return null;
      return { kind: 'times', a: ex.a, b: ex.b, s, n, R };
    }
    if (ex && ex.op === '/' && isInt(ex.a) && isInt(ex.b) && ex.b > 0) {
      const q = ex.a / ex.b; if (!Number.isInteger(q) || q < 1 || q > 12 || ex.b !== sS || !lands(q) || !only(q, ex.a, ex.b)) return null;
      return { kind: 'div', R: ex.a, s: ex.b, q, eq: 'div' };
    }
    if (exm && exm.op === '*' && isInt(exm.r)) {
      const k = exm.miss === 'a' ? exm.b : exm.a; if (k !== sS || !k || exm.r % k) return null;
      const q = exm.r / k; if (q < 1 || q > 12 || !lands(q) || !only(q, k, exm.r)) return null;
      return { kind: 'div', R: exm.r, s: k, q, eq: exm.miss === 'a' ? 'missA' : 'missB' };
    }
    if (ex && ex.op === '+' && isInt(ex.a) && isInt(ex.b) && sS >= 1 && ex.a % sS === 0 && ex.b % sS === 0) {
      const R = ex.a + ex.b, N = R / sS; if (N < 1 || N > 12 || !lands(R) || !only(R, ex.a, ex.b) || (ex.r != null && ex.r !== R)) return null;
      return { kind: 'add', a: ex.a, b: ex.b, s: sS, R };
    }
    if (/\d\s*[×÷+]\s*\d|\d\s+[−-]\s+\d/.test(t)) return null;      // a sum that does not fit the set-up
    // a sequence: "5, 10, 15, __", "10, 20, , 40,", "2, 1, 0, __"; the blanks are the answers
    let sq = seqOf(t);
    if (sq) {
      const given = sq.map((v, i) => [v, i]).filter(x => x[0] != null);
      // the picture's numbers glued after the list ("10, 20, 30, 102030"): a blank
      const L = given[given.length - 1];
      if (given.length >= 3 && L[1] === sq.length - 1 && String(L[0]).length > 3 && String(L[0]).startsWith(String(given[0][0])) && !has(L[0])) { sq[L[1]] = null; given.pop(); }
      if (!sq.some(v => v == null) && /next|comes after|keep counting|what comes/i.test(t)) sq.push(null);
      // the answer already on show ("5, 10, 15, 20" after the answer): the last number is the blank
      if (!sq.some(v => v == null) && ans.length === 1 && sq[sq.length - 1] === ans[0]) sq[sq.length - 1] = null;
      const gv = sq.map((v, i) => [v, i]).filter(x => x[0] != null);
      if (gv.length >= 2 && sq.some(v => v == null)) {
        const d = +((gv[1][0] - gv[0][0]) / (gv[1][1] - gv[0][1])).toFixed(9), a0 = +(gv[0][0] - d * gv[0][1]).toFixed(9);
        const okSeq = d !== 0 && gv.every(([v, i]) => Math.abs(a0 + d * i - v) < 1e-7) && (!step || Math.abs(Math.abs(d) - step) < 1e-9);
        const blanks = sq.map((v, i) => v == null ? +(a0 + d * i).toFixed(9) : null).filter(v => v != null);
        if (okSeq && blanks.length <= 9 && lands(...blanks)) return { kind: 'seq', d, a0, len: sq.length, blank: sq.map(v => v == null) };
        if (okSeq) return null;
      }
    }
    if (/counts? back|counting back|\bbackwards?\b/i.test(t) && !/count on and back/i.test(t)) return null;
    if (/\d\s*[−-]\s*\d/.test(t.replace(/(?<![\d])−\d/g, ''))) return null;
    // "2 coins of 10 dh", "3 boxes of 10"
    if ((m = t.match(/(?<![\d.])(\d+) ([a-z]+) of (\d+)(?!\d)/i)) && NOUN.test(m[2]) && +m[3] === sS && +m[1] >= 1 && +m[1] <= 12) {
      const R = +m[1] * sS; if (!lands(R)) return null;
      return { kind: 'jumps', s: sS, n: +m[1], R, noun: m[2], of: true };
    }
    // the set-up's "?" marks (asked numbers): count to them ("4 hands", "Count the counters in 5s", "What number is the arrow on?")
    const q = S0.m.map((x, i) => x === 'q' ? i : -1).filter(i => i > 0);
    if (!q.length) return null;
    let k0 = 0;
    if ((m = low.match(/\bstart(?:ing)? at (−?\d+)(?!\d)/))) { const v = +m[1].replace('−', '-'), i = Math.round((v - vOf(S0, 0)) / sS); if (i >= 0 && i <= 12 && Math.abs(vOf(S0, i) - v) < 1e-7) k0 = i; }
    const tg = q.filter(i => i > k0); if (!tg.length) return null;
    const top = Math.max(...tg); if (top > 12) return null;
    if (ans.length) {
      if (!tg.every(i => has(vOf(S0, i)))) return null;
      const ok = new Set([sS, vOf(S0, k0)].concat(tg.map(i => i - k0)).concat(tg.map(i => vOf(S0, i))).map(v => +v.toFixed(9)));
      for (let i = k0 + 1; i < top; i++) if (has(vOf(S0, i)) && !ok.has(vOf(S0, i))) { tg.push(i); ok.add(vOf(S0, i)); }
      if (!ans.every(v => ok.has(+v.toFixed(9)) || ok.has(-v))) return null;
    }
    tg.sort((a, b) => a - b);
    const n1 = tg.length === 1 ? tg[0] - k0 : 0;
    const nm = n1 ? t.match(new RegExp(`(?<![\\d.])${n1} ([a-z]+)\\b`, 'i')) : null;
    const unit = (low.match(/how many ([a-z]+)/) || [])[1];
    return { kind: 'ask', tg, k0, noun: nm && NOUN.test(nm[1]) ? nm[1] : null, unit: unit && !/more|less|jumps?|times?/.test(unit) ? unit : null };
  }

  /* ---------------- more kinds, read from the problem's words with its blanks (□) and its picture (AwsajNL: the drawn track,
     number line or clock). Each gives a ready plan { st, eq, G, k0, back } or a Q the plans above know:
       facts   "10 × 9 = □, 5 × 9 = □", "88 ÷ 11, 66 ÷ 11", a fact family, true or false facts: one stick, count to each
       split   "5 × 6 = □, 2 × 6 = □, 7 × 6 = □": 5 jumps (orange) and 2 more (green)
       same    5 + 5 + 5 + 5: a jump for each       multiples   "Circle the multiples of 9": count, then check the numbers
       track   a drawn track or number line with gaps, an arrow to read or to draw (1 kg 300 g too)
       clock   the minutes in 5s, a jump for each number on the clock       slip   "5, 10, 15, 21": where the count goes wrong */
  function readMore(P, S0) {
    const NL = window.AwsajNL, q = NL && NL.problem && NL.problem(); if (!q || !NL.pic) return null;
    const W = q.words.replace(/(\d),(\d{3})(?!\d)/g, '$1$2').replace(/(\d),(\d{3})(?!\d)/g, '$1$2'), An = String(q.ans || ''), Aw = q.A || [], has = v => Aw.some(x => Math.abs(x - v) < 1e-6), hit = v => !Aw.length || has(v), pc = NL.pic(q.el), sS = S0.sa / S0.sb, E = TK.EQ, F = fmt, wd = x => `<span class="eq-w">${x}</span>`, eqO = '<span class="eq-op">=</span>';
    const yn = /true or false|\btrue\b.*\bfalse\b|yes no|yes or no|\bis \w+ (?:right|correct)|find the mistake/i.test(W);
    const word = ok => { const m = /^\W*(true|false|yes|no)\b/i.exec(An); if (m) return /^(true|yes)$/i.test(m[1]) === ok ? m[1][0].toUpperCase() + m[1].slice(1).toLowerCase() : null; return /\btrue\b/i.test(W) ? (ok ? 'True' : 'False') : ok ? 'Yes' : 'No'; };
    const blank = N => { const L = []; for (let i = 0; i <= N; i++) L.push(''); L[0] = 'on'; return L; };
    const J = (D, a, b, c, lab) => { const d = b > a ? 1 : -1; for (let i = a; i !== b; i += d) { D.H.push({ a: i, b: i + d, c: c || (d > 0 ? 'b' : 'r'), t: lab ? String(lab(i + d)) : '' }); if (!D.L[i + d]) D.L[i + d] = 'on'; } };
    const list = (s, a, b) => { const v = []; for (let i = a + 1; i <= b; i++) v.push(F(i * s)); return runTxt(v, false); };
    const jn = n => `${n} jump${n === 1 ? '' : 's'}`, mj = n => `${n} more jump${n === 1 ? '' : 's'}`;
    let m;
    /* a clock: each number on it is 5 minutes */
    if (/o.clock|time|hands|minutes? (?:past|to)|clock/i.test(W) && !/later|after|before|start|finish|until|duration|how long/i.test(W)) {
      const dr = /draw/i.test(W) && /(\d+) minutes (past|to) (\d+)/i.exec(W); let h, mi, to = false;
      if (dr) { h = +dr[3]; mi = +dr[1]; to = /to/i.test(dr[2]); }
      else if ((m = /hand on (\d+) means (\d+) minutes past/i.exec(W)) && +m[1] < 12 && new RegExp(`(?<!\\d)${m[1] * 5} minutes past`).test(An)) { const v = +m[1], G = geo(5, 0, v), w = word(+m[2] === v * 5); if (w == null || v < 2) return null; const st = countPlan(G, { k0: 0, targets: [v], num: true, intro: `Each number on the clock is 5 minutes. Count in 5s from 12 to ${v}.`, lead: `The long hand on ${v} means ${A(v * 5)} minutes past${+m[2] === v * 5 ? '' : `, not ${m[2]}`}. The answer is ${A(w)}.`, why: `Each number on the clock is 5 minutes.`, echo: `${ofW(v, 5)} is ${B(v * 5)}.` }); return st && { st, G, clk: 1, eq: done => `${E.g(v)}${wd('jumps of 5')}${eqO}${E.a(v * 5, done)}${wd('minutes')}` }; }
      else { let k = pc.clocks.length === 1 ? pc.clocks[0] : null; if (!k && !yn) { const t = [...An.matchAll(/(?<!\d)(\d{1,2}):(\d\d)(?!\d)|(\d+) minutes (past|to) (\d+)/g)]; if (t.length === 1 && /what time|write the time|read the (?:time|clock)|tell the time/i.test(W)) { const z = t[0]; k = z[1] ? { h: +z[1], m: +z[2] } : z[4] === 'past' ? { h: +z[5], m: +z[3] } : { h: (+z[5] + 10) % 12 + 1, m: 60 - z[3] }; } } if (k) { h = k.h; mi = k.m; const nh = h % 12 + 1, p = new RegExp(`(?<!\\d)${h}:${String(mi).padStart(2, '0')}(?!\\d)|(?<!\\d)${mi} minutes past ${h}(?!\\d)`).test(An), t = new RegExp(`(?<!\\d)${60 - mi} minutes to ${nh}(?!\\d)`).test(An); if (!p && !t) return null; if (t && !p) { to = true; h = nh; mi = 60 - mi; } } }
      if (h && mi > 0 && mi % 5 === 0 && mi <= 55) {
        const n = mi / 5, G = geo(5, 0, n), hand = to ? 12 - n : n, cl2 = yn ? /(\d+) minutes (past|to) (\d+)/i.exec(W) : null, D0 = Object.assign(cl(G), { L: blank(n), H: [] }); let tail = '';
        if (yn) { if (!cl2) return null; const w = word(+cl2[1] === mi && /to/i.test(cl2[2]) === to && +cl2[3] === h); if (w == null) return null; tail = `${+cl2[1] === hand && hand !== mi ? ` The long hand is on the number ${hand}, not on ${hand} minutes.` : ''} The answer is ${A(w)}.`; }
        const say = `${mi} minutes ${to ? 'to' : 'past'} ${h}`, dg = !dr && !to && new RegExp(`(?<!\\d)${h}:`).test(An) ? `${h}:${String(mi).padStart(2, '0')}` : '', lb = i => to ? 12 - i : i, st = []; D0.L[n] = 'q';
        st.push({ say: dr ? `Show ${say}. Each number on the clock is 5 minutes.` : `The long hand is on ${B(hand)}. Each number on the clock is 5 minutes.`, D: D0 });
        const mid = n > 6 ? 6 : n > 2 ? Math.ceil(n / 2) : 0, D1 = cl(D0); if (mid) { J(D1, 0, mid, '', lb); st.push({ say: `Start at 12. ${to ? 'Go back' : 'Count'} in 5s, one jump for each number: ${list(5, 0, mid)}.`, D: D1 }); }
        const D2 = cl(D1); D2.L[n] = 'a'; J(D2, mid, n, '', lb);
        st.push({ say: `${mid ? mj(n - mid) : `Start at 12. ${jn(n)}${to ? ' back' : ''}`}: ${list(5, mid, n)}. ${dr ? `The long hand is on ${A(hand)}. The short hand is ${to ? (mi > 30 ? 'after ' + ((h + 10) % 12 + 1) : 'just before ' + h) : mi < 30 ? 'just after ' + h : 'past ' + h}.` : `The time is ${dg ? A(dg) : A(say)}.`}${tail}` + E.end(`${jn(n)} of 5 is ${mi}.`, `${ofW(n, 5)} is ${B(mi)}. ${dg ? `The time is ${B(dg)}.` : `It is ${B(say)}.`}`), D: D2 });
        return { st, G, clk: 1, eq: done => dr ? `${wd('Long hand on')}${E.a(hand, done)}` : `${E.a(mi, done)}${wd(`minutes ${to ? 'to' : 'past'} ${h}`)}` };
      }
      if (pc.clocks.length) return null;
    }
    /* a drawn track, or the drawn line's boxes and arrow */
    if (!yn && pc.rows.length === 1 && !pc.rows[0].hd) { const c = pc.rows[0].c, K = c.map((v, i) => [v, i]).filter(x => x[0] != null); if (c.length <= 13 && c.length >= 3 && K.length >= 2 && K.length < c.length) { const d = +((K[1][0] - K[0][0]) / (K[1][1] - K[0][1])).toFixed(9), a0 = +(K[0][0] - K[0][1] * d).toFixed(9), v = c.map((x, i) => +(a0 + i * d).toFixed(9)); if (d && K.every(([x, i]) => Math.abs(x - v[i]) < 1e-6) && v.every((x, i) => c[i] != null || x >= 0) && (v.every((x, i) => c[i] != null || hit(x)) || Aw.every(x => v.some((z, i) => c[i] == null && z === x))) && (!(m = /count(?:s|ing)?(?: back)? in (\d+)s/i.exec(W)) || +m[1] === Math.abs(d))) return { kind: 'seq', d, a0, len: c.length, blank: c.map(x => x == null) }; } }
    if (pc.lines.length === 1 && !yn && !pc.lines[0].xs.length) {
      const L = pc.lines[0], kg = L.un === 'kg' || L.un === 'L', u1 = L.un, u2 = L.un === 'L' ? 'mL' : 'g', K = kg ? 1000 : 1, R = v => +(v * K).toFixed(6), stp = R(L.st), a = R(L.a), big = x => { const k = Math.floor(x / 1000), g = x % 1000; return k ? `${k} ${u1}${g ? ` ${g} ${u2}` : ''}` : `${g} ${u2}`; };
      let T = null, draw = false; if (/draw/i.test(W)) { const k = kg && /(\d+) (?:kg|L)(?: and)? (\d+) (?:g|mL)/.exec(W); if (k) { T = [+k[1] * 1000 + +k[2]]; draw = true; } } else if (L.arrows.length === 1 && !L.arrows[0].name) T = [a + Math.round((R(L.arrows[0].v) - a) / stp) * stp]; else if (L.boxes.length && !L.arrows.length) T = L.boxes.map(R);
      if (T && T.length && stp >= 1 && Number.isInteger(stp) && !/round|halfway|estimate/i.test(W) && (!/midpoint/i.test(W) || L.n === 2)) {
        T = T.map(x => +x.toFixed(6)).filter((x, i, l) => l.indexOf(x) === i).sort((x, y) => x - y); const lb = L.labels.map(R).filter((x, i, l) => l.indexOf(x) === i).sort((x, y) => x - y), nl = lb.filter(x => !T.includes(x));
        let f = Math.max(a, ...nl.filter(x => x < T[0])), t = Math.min(R(L.b), ...nl.filter(x => x > T[T.length - 1])); if ((t - a) / stp <= 12) f = a; if ((R(L.b) - f) / stp <= 12) t = R(L.b);
        const N = Math.round((t - f) / stp), ix = x => Math.round((x - f) / stp), okA = draw || !An || (kg ? T.every(x => An.includes(big(x))) : T.every(hit) || T.length > 5 && /…|\.\.\./.test(An) && hit(T[0]) && hit(T[T.length - 1]));
        if (N >= 2 && N <= 12 && okA && T.every(x => Math.abs((x - f) / stp - ix(x)) < 1e-6 && x > f)) {
          const G = geo(stp, f, N), sv = F(stp), giv = new Set(nl.filter(x => x >= f && x <= t).map(ix)), top = nl.filter(x => x > f && x <= t), w = top.length ? top[0] : null, tx = x => kg ? `${F(x)} ${u2}` : F(x);
          const st = countPlan(G, { k0: 0, targets: T.map(ix), given: giv, intro: `${kg ? `1 ${u1} is 1,000 ${u2}. ` : ''}${w != null && ix(w) > 1 ? `From ${tx(f)} to ${tx(w)} there are ${ix(w)} equal spaces. ` : ''}${w != null && !kg && ix(w) > 1 && /÷/.test(W) ? `${F(w - f)} ÷ ${ix(w)} = ${sv}. ` : ''}Each space is ${sv}${kg ? ' ' + u2 : ''}.`,
            lead: T.length > 1 ? `The missing numbers are ${T.map(x => A(F(x))).join(', ')}.` : draw ? `Draw the arrow on mark ${A(ix(T[0]))} after ${big(f)}. That is ${A(big(T[0]))}.` : kg ? `The arrow is on ${tx(T[0])}. That is ${A(big(T[0]))}.` : L.arrows.length ? `The arrow is on ${A(F(T[0]))}.` : `The missing number is ${A(F(T[0]))}.`,
            why: `Each space is ${sv}${kg ? ' ' + u2 : ''} more.`, echo: T.length > 1 ? `Count in ${sv}s: ${T.slice(0, 4).map(x => B(F(x))).join(', ')}.` : `${jn(ix(T[0]))} of ${sv}. It is ${B(kg ? big(T[0]) : F(T[0]))}.`, listEnd: false });
          if (st) return { st, G, eq: done => T.length > 1 ? T.map(x => E.a(F(x), done)).join(wd(',')) : `${E.g(tx(f))}${wd(`and ${jn(ix(T[0]))} of ${sv} is`)}${E.a(kg ? big(T[0]) : F(T[0]), done)}` };
        }
      }
    }
    const qm = S0.m.map((x, i) => x === 'q' ? i : -1).filter(i => i > 0), q1 = qm.length === 1 ? qm[0] : 0, qv = q1 ? vOf(S0, q1) : null;
    if (q1 && !yn && !S0.frac && /mass|volume|scale/i.test(W) && (m = /^\W*(\d+) (kg|L)(?: and)? (\d+) (g|mL)(?!\w)/.exec(An)) && +m[3] === qv && 1000 % sS === 0 && 1000 / sS <= 12 && sS > 1) { const f = m[1] * 1000, G = geo(sS, f, 1000 / sS), D = `${m[1]} ${m[2]} ${m[3]} ${m[4]}`, st = countPlan(G, { k0: 0, targets: [q1], given: new Set([G.N]), intro: `1 ${m[2]} is 1,000 ${m[4]}. Start at ${m[1]} ${m[2]}. Each mark is ${F(sS)} ${m[4]} more.`, lead: `The arrow is on ${F(f + qv)} ${m[4]}. That is ${A(D)}.`, why: `${F(f)} ${m[4]} is ${m[1]} ${m[2]}. ${F(qv)} ${m[4]} more is ${D}.`, echo: `${jn(q1)} of ${F(sS)}. It is ${B(D)}.`, listEnd: false }); if (st) return { st, G, eq: done => `${E.g(m[1] + ' ' + m[2])}${wd(`and ${jn(q1)} of ${F(sS)} is`)}${E.a(D, done)}` }; }
    if (q1 && yn && (m = /so the (\w+) is (\d+) ?(g|kg|L|mL|cm)\b/i.exec(W)) && new RegExp(`(?<!\\d)${qv} ?${m[3]}\\b`).test(An)) { const w = word(+m[2] === qv); if (w) { const G = geoOf(S0, q1), v0 = vOf(S0, 0), u = m[3], bad = +m[2] !== qv, st = countPlan(G, { k0: 0, targets: [q1], intro: `${v0 ? `Start at ${F(v0)}. ` : ''}Each line is ${F(sS)} ${u} more.`, lead: `The ${m[1]} is ${A(F(qv) + ' ' + u)}${bad ? `, not ${m[2]} ${u}` : ''}. The answer is ${A(w)}.`, why: `${v0 ? `From ${F(v0)}, ` : ''}${jn(q1)} of ${F(sS)} is ${F(qv)}.`, echo: `${v0 ? `${F(v0)} and ${jn(q1)}` : jn(q1)} of ${F(sS)}: ${B(F(qv))}.` }); if (st) return { st, G, eq: done => `${E.g(F(v0))}${wd(`and ${jn(q1)} of ${F(sS)} is`)}${E.a(F(qv) + ' ' + u, done)}` }; } }
    if (S0.frac && qm.length === 2 && S0.fa === 0 && S0.sa === 1 && !yn && /<|>|compare/i.test(W)) { const d = S0.sb, t = [...(An + ' ' + W).matchAll(/(\d+)\/(\d+)/g)].map(z => [+z[1], +z[2]]).filter(z => z[1] === d).slice(0, 2), [p, r] = t; if (p && r && p[0] !== r[0] && qm.includes(p[0]) && qm.includes(r[0]) && (An.match(/[<>]/g) || []).length < 2) { const sy = p[0] < r[0] ? '<' : '>', sm = (An.match(/[<>]/) || [])[0] || (/less/i.test(An) ? '<' : /greater/i.test(An) ? '>' : null); if (sm && sm !== sy) return null; const [lo, hi] = [Math.min(p[0], r[0]), Math.max(p[0], r[0])], G = geoOf(S0, hi), D0 = Object.assign(cl(G), { L: blank(hi), H: [] }); D0.L[lo] = 'q'; D0.L[hi] = 'q'; const D1 = cl(D0); J(D1, 0, lo, 'o'); D1.L[lo] = 'on'; const D2 = cl(D1); J(D2, lo, hi, 'g'); D2.L[hi] = 'on'; const D3 = cl(D2); D3.L[hi] = 'a'; const f = n => `${n}/${d}`, X = n => PB.htmlNum(f(n)), tx = `${X(p[0])} ${esc(sy)} ${X(r[0])}`;
      return { G, st: [{ say: `Each jump is ${X(1)}.`, D: D0 }, { say: `${jn(lo)}: ${X(lo)}.`, D: D1 }, { say: `${mj(hi - lo)}: ${X(hi)}.`, D: D2 }, { say: `${X(hi)} is farther right. It is greater. So ${A(tx)}.` + E.end('More jumps of the same size go farther.', `Same size jumps. More jumps is greater. ${B(X(hi))} is greater.`), D: D3 }], eq: done => `${E.g(X(p[0]))}${E.a(esc(sy), done)}${E.g(X(r[0]))}` }; } }
    /* a count that goes wrong: 5, 10, 15, 21 */
    if (yn && (m = /(\d+(?:, ?\d+){2,})/.exec(W))) { const v = m[1].split(/, ?/).map(Number), by = /count(?:s|ing)?(?: back)? in (\d+)s/i.exec(W), d = by ? +by[1] * Math.sign(v[1] - v[0]) : v[1] - v[0], i = v.findIndex((x, k) => k && x - v[k - 1] !== d);
      if (d > 0 && i > 1 && i <= 10) { const e = v[i - 1] + d, w = word(false); if (w && hit(e)) { const G = geo(d, v[0], i), giv = new Set([...Array(i).keys()]), st = countPlan(G, { k0: 0, targets: [i], given: giv, intro: `Count in ${F(d)}s. Each jump is ${F(d)} more. Check each number.`, lead: `After ${F(v[i - 1])} comes ${A(F(e))}, not ${F(v[i])}. The answer is ${A(w)}.`, why: `${F(v[i - 1])} and ${F(d)} more is ${F(e)}.`, echo: `${F(v[i - 1])} and ${F(d)} more is ${B(F(e))}.`, listEnd: false }); if (st) return { st, G, eq: done => `${E.g(F(v[i - 1]))}<span class="eq-op">+</span>${E.g(F(d))}${eqO}${E.a(F(e), done)}` }; } } return null; }
    /* each space is worth ... : true? */
    if (yn && pc.lines.length === 1 && (m = /each (?:interval|line|space|mark) is (?:worth )?(\d+)/i.exec(W))) { const L = pc.lines[0], n = L.n, d = L.st, c = +m[1], w = word(Math.abs(c - d) < 1e-9); if (w == null || n > 12 || n < 2 || !Number.isInteger(d) || L.a !== 0) return null; const G = geo(d, 0, n), D0 = Object.assign(cl(G), { L: blank(n), H: [] }); D0.L[n] = 'on'; const D1 = cl(D0); D1.L[1] = 'q'; const D2 = cl(D0), h = Math.ceil(n / 2); J(D2, 0, h); const D3 = cl(D2); J(D3, h, n); D3.L[1] = 'a';
      return { G, st: [{ say: `The line goes from 0 to ${F(L.b)}. Count the spaces: ${n}.`, D: D0 }, { say: `${B(`${F(L.b)} ÷ ${n} = ${F(d)}`)}. Try jumps of ${F(d)}.`, D: D1 }, { say: `${jn(h)}: ${list(d, 0, h)}.`, D: D2 }, { say: `${mj(n - h)}: ${list(d, h, n)}. It fits. Each space is ${A(F(d))}${Math.abs(c - d) > 1e-9 ? `, not ${F(c)}` : ''}. The answer is ${A(w)}.` + E.end(`${n} equal jumps of ${F(d)} go from 0 to ${F(L.b)}.`, `${n} jumps of ${F(d)} is ${F(L.b)}. Each space is ${B(F(d))}.`), D: D3 }], eq: done => `${E.g(F(L.b))}<span class="eq-op">÷</span>${E.g(n)}${eqO}${E.a(F(d), done)}` }; }
    /* 5 + 5 + 5 + 5 */
    if (!yn && (m = /(?<![+×÷−] ?|\d|\d\.)(?<!\.)(\d+)((?: \+ \1(?![\d.])){2,})(?! ?[+×÷−])/.exec(W))) { const s = +m[1], n = m[2].split('+').length, R = s * n, mb = new RegExp(`${m[0].replace(/\+/g, '\\+')} = □ × ${s}(?!\\d)`).test(W); if (s >= 2 && n <= 12 && !/−/.test(W) && (mb ? hit(n) : hit(R))) { const G = geo(s, 0, n), t = m[0], st = countPlan(G, { k0: 0, targets: [n], num: true, intro: `${t} is ${ofW(n, s)}. One jump for each ${F(s)}.`, lead: mb ? `${n} jumps. So ${t} = ${A(n)} × ${F(s)}.` : `${t} = ${A(F(R))}.${/×/.test(W) ? ` ${n} × ${F(s)} = ${F(R)}.` : ''}`, why: `Adding ${F(s)} again and again is counting in ${F(s)}s.`, echo: `${ofW(n, s)} is ${B(F(R))}.` }); if (st) return { st, G, eq: done => mb ? `${wd(t)}${eqO}${E.a(n, done)}<span class="eq-op">×</span>${E.g(F(s))}` : `${wd(t)}${eqO}${E.a(F(R), done)}` }; } return null; }
    /* circle the multiples of 9 */
    if ((m = /circle (?:all )?(?:the )?multiples of (\d+)[.:]?(.*)/i.exec(W))) { const s = +m[1], v = [...m[2].replace(/how do you know.*|I know.*/i, '').matchAll(/(?<![\d.])\d+(?![\d.])/g)].map(x => +x[0]), ok = v.filter(x => x % s === 0).sort((x, y) => x - y), no = v.filter(x => x % s), N = Math.ceil(Math.max(...v) / s);
      if (s < 2 || v.length < 3 || N > 12 || N < 3 || !ok.length || new Set(v).size !== v.length || Aw.length && !(ok.every(has) && !no.some(has))) return null;
      const G = geo(s, 0, N), D0 = Object.assign(cl(G), { L: blank(N), H: [] }), h = N > 5 ? 5 : Math.ceil(N / 2), D1 = cl(D0); J(D1, 0, h); const D2 = cl(D1); J(D2, h, N); const D3 = cl(D2); ok.forEach(x => { D3.L[x / s] = 'a'; });
      const st = [{ say: `A multiple of ${s} is a number we say when we count in ${s}s.`, D: D0 }, { say: `Count in ${s}s. ${jn(h)}: ${list(s, 0, h)}.`, D: D1 }, { say: `${mj(N - h)}: ${list(s, h, N)}.${no.length ? ` ${no.length > 1 ? `We do not say ${no.join(', ')}.` : `${no[0]} is between ${Math.floor(no[0] / s) * s} and ${Math.ceil(no[0] / s) * s}. We do not say ${no[0]}.`}` : ''}`, D: D2 }, { say: `Circle ${ok.map(A).join(', ')}.` + E.end(`Each one is a number of ${NW[s] || F(s) + 's'}: ${ok.map(x => `${x / s} × ${s} = ${x}`).join(', ')}.`, `Multiples of ${s}: ${ok.map(x => B(x)).join(', ')}.`), D: D3 }];
      return { st, G, eq: done => `${wd(`Multiples of ${s}:`)}${ok.map(x => E.a(x, done)).join(' ')}` }; }
    /* start at 23, keep counting */
    if ((m = /start at (\d+)\.? keep counting/i.exec(W)) && Aw.length >= 4 && Aw.length <= 12) { const f = +m[1], v = Aw.slice().sort((x, y) => x - y); if (v.every((x, i) => x === f + i)) return { kind: 'seq', d: 1, a0: f, len: v.length, blank: v.map((x, i) => i > 0) }; }
    /* facts with one step */
    { const k = /(?<![\d.])(?:(\d+) × 10|10 × (\d+)) = /.exec(W), s = k && +(k[1] || k[2]), dv2 = s && new RegExp(`(?<![\\d.])${9 * s} ÷ (9|${s}) = □`).exec(W);
      if (s >= 2 && s <= 12 && new RegExp(`(?<![\\d.])(?:9 × ${s}|${s} × 9)(?!\\d)`).test(W) && new RegExp(`− ${s}(?!\\d)`).test(W) && hit(9 * s) && !/[−+] \d+ =.*[−+] \d+ =/.test(W)) return { kind: 'times', a: k[1] ? s : 9, b: k[1] ? 9 : s, s, n: 9, R: 9 * s, more: dv2 ? ` So ${9 * s} ÷ ${dv2[1]} = ${A(9 * s / dv2[1])}.` : '' };
      if (s >= 2 && s <= 12 && new RegExp(`(?<![\\d.])(?:11 × ${s}|${s} × 11)(?!\\d)`).test(W) && new RegExp(`\\+ ${s}(?!\\d)`).test(W) && hit(11 * s)) return { kind: 'times', a: k[1] ? s : 11, b: k[1] ? 11 : s, s, n: 11, R: 11 * s }; }
    const U = '(?: ?(?:g|kg|mL|L|cm|m|dh)(?![A-Za-z]))?', X = '(\\d+|□)', fs = [...W.matchAll(new RegExp(`(?<![+−×÷=] ?)(?<![\\d.])${X}${U} ([×÷]) ${X}${U} = (?:QR )?${X}(?![\\d.]|,\\d| ?[+−×÷])`, 'g'))].map(z => { const p = x => x === '□' ? null : +x, f = { a: p(z[1]), o: z[2], b: p(z[3]), r: p(z[4]) }; f.q = ['a', 'b', 'r'].find(k => f[k] == null) || null; return f; });
    if (!fs.length || fs.length > 5 || /[<>]|\btens\b|\bhundreds\b|\/|share|remain/i.test(W)) return null;
    const tf = yn && fs.length > 1 && fs.every(f => !f.q); if (yn && !tf) return null;
    if (fs.some(f => ['a', 'b', 'r'].filter(k => f[k] == null).length > 1)) return null;
    fs.forEach(f => { f.c = f.r; if (f.o === '×') { if (f.a == null) f.a = f.r / f.b; else if (f.b == null) f.b = f.r / f.a; f.p = f.a * f.b; f.r = f.p; } else { if (f.a == null) f.a = f.r * f.b; else if (f.b == null) f.b = f.a / f.r; f.r = f.a / f.b; f.p = f.a; } });
    if (fs.some(f => ![f.a, f.b, f.r].every(x => Number.isInteger(x) && x > 0) || f.q && !hit(f[f.q]))) return null;
    const nOf = (f, s) => f.o === '×' ? (f.b === s ? f.a : f.a === s ? f.b : null) : f.b === s ? f.r : f.r === s ? f.b : null, cand = [sS].concat(fs.flatMap(f => f.o === '×' ? [f.b, f.a] : [f.b, f.r]).sort((x, y) => y - x)).filter((x, i, l) => x >= 2 && l.indexOf(x) === i);
    const s = cand.find(x => fs.every(f => { const n = nOf(f, x); return n != null && n >= 1 && n <= (fs.length === 3 && fs.every(z => z.o === '×') ? 18 : 12); }) && !(fs.length === 1 && x !== sS && fs[0].o === '÷' && fs[0].b !== x)); if (!s) return null;
    fs.forEach(f => { f.n = nOf(f, s); });
    if (/ [−+] /.test(W.replace(/split .*?\d \+ \d/i, '').replace(/\d+ \+ \d+ = □/, ''))) return null;
    const tx = f => `${F(f.a)} ${f.o} ${F(f.b)}`, sv = F(s), ns = [...new Set(fs.map(f => f.n))].sort((x, y) => x - y), N = ns[ns.length - 1], G = geo(s, 0, N), D0 = Object.assign(cl(G), { L: blank(N), H: [] });
    if (fs.length === 1) { const f = fs[0]; if (N < 1 || !f.q) return null; if (f.o === '×' && f.q === 'r') return { kind: 'times', a: f.a, b: f.b, s, n: f.n, R: f.r }; if (f.b === s || f.o === '×') return { kind: 'div', R: f.p, s, q: f.n, eq: f.o === '÷' ? 'div' : f.q === 'a' ? 'missA' : 'missB' }; return null; }
    if (ns.length > 4 || N > 12 && !(fs.length === 3 && fs[0].n + fs[1].n === N)) return null;
    const eqL = fs.length <= 2 && !tf ? done => fs.map(f => `${f.q === 'a' ? E.a(F(f.a), done) : E.g(F(f.a))}<span class="eq-op">${f.o}</span>${f.q === 'b' ? E.a(F(f.b), done) : E.g(F(f.b))}${eqO}${f.q === 'r' ? E.a(F(f.r), done) : E.g(F(f.r))}`).join(wd('&nbsp; ')) : () => wd(`Count in ${sv}s`);
    // 5 sixes and 2 sixes is 7 sixes
    if (fs.length === 3 && fs.every(f => f.o === '×') && fs[0].n + fs[1].n === fs[2].n) { const [p, r, t] = fs, a = p.n, D = cl(D0); D.L[N] = 'q'; const D1 = cl(D); J(D1, 0, a, 'o'); const D2 = cl(D1); J(D2, a, N, 'g'); D2.L[N] = 'q'; const D3 = cl(D2); D3.L[N] = 'a'; D3.L[a] = 'on';
      return { G, eq: done => `${E.g(F(t.a))}<span class="eq-op">×</span>${E.g(F(t.b))}${eqO}${E.a(F(t.r), done)}`, st: [{ say: `${tx(t)} is ${ofW(N, s)}. Split ${N} into ${a} and ${r.n}.`, D }, { say: `${jn(a)} of ${sv}: ${list(s, 0, a)}. ${B(`${tx(p)} = ${F(p.r)}`)}.`, D: D1 }, { say: `${mj(r.n)} of ${sv}. ${B(`${tx(r)} = ${F(r.r)}`)}.`, D: D2 }, { say: `Put the parts together: ${F(p.r)} + ${F(r.r)} = ${A(F(t.r))}. So ${tx(t)} = ${A(F(t.r))}.` + E.end(`${ofW(a, s)} and ${ofW(r.n, s)} make ${ofW(N, s)}.`, `${F(p.r)} plus ${F(r.r)} is ${B(F(t.r))}.`), D: D3 }] }; }
    const wL = tf ? (An.match(/\b(true|false)\b/gi) || []) : null; if (tf && (wL.length !== fs.length && An || fs.some((f, i) => An && /true/i.test(wL[i]) !== (f.c === f.r)))) return null;
    const st = []; let D = cl(D0), pv = 0; if (!tf) fs.forEach(f => { if (f.o === '×' && f.q === 'r') D.L[f.n] = 'q'; else if (!D.L[f.n]) D.L[f.n] = 'on'; });
    const dv = fs.some(f => f.o === '÷' || f.q !== 'r'), res = f => tf ? (f.c === f.r ? `${tx(f)} = ${F(f.r)}: ${B('true')}` : `${tx(f)} = ${F(f.r)}, not ${F(f.c)}: ${B('false')}`) : B(`${tx(f)} = ${F(f.r)}`);
    st.push({ say: `Count in ${sv}s. One stick shows all the facts.`, D: cl(D) });
    ns.forEach((n, k) => { D = cl(D); const l = fs.filter(f => f.n === n); if (D.L[n] === 'q') D.L[n] = 'a'; J(D, pv, n, '', dv ? i => i : null); const last = k === ns.length - 1;
      st.push({ say: `${pv ? mj(n - pv) : jn(n)}: ${list(s, pv, n)}. ${pv && dv ? `That is ${jn(n)}. ` : ''}${l.map(res).join('. ')}.` + (last ? ` ${tf ? `The answers are ${fs.map(f => A(f.c === f.r ? 'True' : 'False')).join(', ')}.` : `The answers are ${fs.filter(f => f.q).map(f => A(F(f[f.q]))).join(', ')}.`}` + E.end(dv ? `The jumps say how many ${NW[s] || sv + 's'}.` : `Each jump is one more ${sv}.`, `${ns.slice(-1).map(x => `${ofW(x, s)} is ${B(F(x * s))}.`).join(' ')}`) : ''), D: cl(D) }); pv = n; });
    return { st, G, eq: eqL };
  }

  /* steps told as a list by showmore.js (tk/more/stick.js): _p = { kind 'told', G: { step, from, N, T the writing of a mark by index }, st: [{ s words,
     L marks by index, H jumps }], end: { s, why, echo, L, H }, eq: [[ 'g' given, 'a' answer, 'o' sign or 'w' word, text ]] }. In the words {y:} {o:} {g:} are colored, {a:} is the answer */
  function toldPlan(T) {
    const gOf = g => { const G = geo(g.step, g.from || 0, g.N); if (g.T) G.T = [...Array(G.N + 1)].map((x, i) => g.T[i] == null ? '' : g.T[i]); if (g.big) G.big = 1; return G; }, G = gOf(T.G);      // a step may stand on another stick (o.G): the same length counted in 5s, then in 10s
    const fx = t => esc(t).replace(/(\d+ )?(\d+)\/(\d+)(?!\d)/g, m => PB.htmlNum(m)), tk = s => fx(s).replace(/\{([yogab]):([^}]*)\}/g, (_, c, t) => c === 'b' ? B(t) : c === 'a' ? A(t) : `<span class="dm-${c}">${t}</span>`);
    const L = T.st.concat(T.end).map((o, i, l) => { const D = Object.assign(cl(o.G ? gOf(o.G) : G), { L: [], H: o.H || [] }); for (let k = 0; k <= D.N; k++) D.L.push((o.L || {})[k] || ''); const S = l.filter(q => (q.G || 0) === (o.G || 0) || q.G && o.G && q.G.step === o.G.step && q.G.N === o.G.N), at = f => D.L.map((x, k) => k).filter(k => S.some(q => f((q.L || {})[k])));
      D.use = at(v => v); D.bx = at(v => v === 'a' || v === 'q'); return { say: i < l.length - 1 ? tk(o.s) : tk(o.s) + TK.EQ.end(tk(o.why), tk(o.echo)), D }; });
    // the student jumps only where the new jumps go space by space from where the last one landed
    L.forEach((x, i) => { const P = i ? L[i - 1].D.H : [], n = x.D.H.slice(P.length), d = n.length ? n[0].b - n[0].a : 0; if (i && (T.noTry || T.st.some(o => o.G) || G.T || Math.abs(d) !== 1 || n.some((h, k) => h.b - h.a !== d || k && h.a !== n[k - 1].b))) x.try = null; });
    const eq = T.eq && (done => T.eq.map(([c, t]) => c === 'a' ? TK.EQ.a(t, done) : c === 'g' ? TK.EQ.g(t) : c === 'o' ? TK.EQ.op(t) : `<span class="eq-w">${esc(t)}</span>`).join(''));
    return { eq: eq || null, steps: frameSteps(L), stick: { G: L[0].D, L: L[0].D.L, back: !!T.back, k0: T.k0 || 0 } };
  }
  function demo(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start);
    if (ctx.loaded && ctx.loaded._p && ctx.loaded._p.kind === 'told') return toldPlan(ctx.loaded._p);
    try { ctx._P = P; } catch (e) { /* the problem as read (tests) */ }
    if (!S0 || !Array.isArray(S0.m) || !(S0.sb > 0) || !(S0.sa > 0)) return null;
    let Q = readProb(P, S0), M = null; if (!Q || Q.kind === 'ask') { try { M = readMore(P, S0); } catch (e) { M = null; } }
    if (M && (!Q || M.clk || M.kind === 'seq')) Q = M; if (!Q) return null;
    const E = TK.EQ, Wd = x => x === ',' ? '<span class="eq-w" style="padding:0 6px 0 0">,</span>' : `<span class="eq-w">${x}</span>`, eqOp = '<span class="eq-op">=</span>', F = fmt;
    let st = null, eq = null, tr = null;
    const setT = (G, plan, dir, k0) => { if (plan && plan[0]) tr = { G, L: plan[0].D.L, back: dir < 0, k0 }; };
    if (Q.kind === 'times') {
      const { a, b, s, n, R } = Q;
      if (n === 9 || n === 11) st = knownPlan(s, n, a, b, R);
      else if (s === 9 && n >= 6 && n <= 8) st = knownPlan(n, 9, a, b, R);
      else {
        const G = geo(s, 0, n);
        st = countPlan(G, { k0: 0, targets: [n], mid: true, intro: `${F(a)} × ${F(b)} is ${ofW(n, s)}. Count in ${F(s)}s, one jump for each ${F(s)}.`,
          lead: `${F(a)} × ${F(b)} = ${A(F(R))}.`, why: n === 1 ? `1 jump of ${F(s)} is ${F(s)}.` : `${n} jumps of ${F(s)} make ${n} × ${F(s)}.`, echo: `${runTxt([...Array(n)].map((x, i) => F((i + 1) * s)), false).replace(/(\d[\d,]*)$/, '<b>$1</b>')}. ${F(a)} × ${F(b)} = <b>${F(R)}</b>.` });
      }
      if (st && Q.more) { const z = st[st.length - 1], k = `So ${fmt(a)} × ${fmt(b)} = ${fmt(R)}.`; if (!z.say.includes(k)) return null; z.say = z.say.replace(k, k + Q.more); }
      if (st) setT(geo(st[0].D.sa / st[0].D.sb, 0, st[0].D.N), st, 1, 0);
      eq = done => `${E.g(F(a))}${E.op('*')}${E.g(F(b))}${eqOp}${E.a(F(R), done)}`;
    } else if (Q.kind === 'div') {
      const { R, s, q } = Q, G = geo(s, 0, q);
      st = countPlan(G, { k0: 0, targets: [q], keep: q, num: true, mid: false, listEnd: false,
        intro: Q.eq === 'div' ? `${F(R)} ÷ ${F(s)}: how many jumps of ${F(s)} make ${F(R)}? Count in ${F(s)}s.` : `How many ${F(s)}s make ${F(R)}? Count in ${F(s)}s.`,
        lead: `${q} ${q === 1 ? 'jump' : 'jumps'} of ${F(s)} ${q === 1 ? 'makes' : 'make'} ${F(R)}. So ${Q.eq === 'div' ? `${F(R)} ÷ ${F(s)} = ${A(q)}` : Q.eq === 'missA' ? `${A(q)} × ${F(s)} = ${F(R)}` : `${F(s)} × ${A(q)} = ${F(R)}`}.`,
        why: `Count the jumps: each jump is ${F(s)}.`, echo: `${runTxt([...Array(q)].map((x, i) => F((i + 1) * s)), false)}. That is <b>${q}</b> ${q === 1 ? 'jump' : 'jumps'}.` });
      setT(G, st, 1, 0);
      eq = Q.eq === 'div' ? done => `${E.g(F(R))}${E.op('/')}${E.g(F(s))}${eqOp}${E.a(q, done)}` : Q.eq === 'missA' ? done => `${E.a(q, done)}${E.op('*')}${E.g(F(s))}${eqOp}${E.g(F(R))}` : done => `${E.g(F(s))}${E.op('*')}${E.a(q, done)}${eqOp}${E.g(F(R))}`;
    } else if (Q.kind === 'add') {
      const { a, b, s, R } = Q, G = geo(s, 0, R / s), k0 = a / s;
      st = countPlan(G, { k0, targets: [R / s], startB: true, before: true, intro: `Start at ${F(a)}. Jump on ${F(b)}: jumps of ${F(s)}.`,
        lead: `${F(a)} + ${F(b)} = ${A(F(R))}.`, why: `${b / s} jump${b / s === 1 ? '' : 's'} of ${F(s)} is ${F(b)}.`, echo: `${F(a)} and ${F(b)} more is <b>${F(R)}</b>.` });
      setT(G, st, 1, k0);
      eq = done => `${E.g(F(a))}${E.op('+')}${E.g(F(b))}${eqOp}${E.a(F(R), done)}`;
    } else if (Q.kind === 'back') {
      const { s, hi, n, lo } = Q, G = geo(s, lo, n);
      st = countPlan(G, { k0: n, dir: -1, targets: [0], startB: true, split: true, intro: `Start at ${F(hi)}. Each jump back is ${B(s === 1 ? '1 less' : F(s) + ' less')}.`,
        lead: `${s === 1 ? `Before ${F(lo + 1)} comes ${F(lo)}.` : `${F(lo)} is ${n} jumps back from ${F(hi)}.`}`, why: `Count back: each jump is ${F(s)} less.`, echo: `${F(s)} less each time. <b>${F(lo)}</b>.` });
      setT(G, st, -1, n);
      eq = done => `${Wd('Count back')}${E.g(F(hi))}${Wd('…')}${E.a(F(lo), done)}`;
    } else if (Q.kind === 'next') {
      const { s, N, R, after } = Q;
      let from; if (s === 1) from = after ? Math.min(Math.floor(N / 10) * 10, N - 2) : N - 1; else from = after && (N + s) / s <= 10 && N % s === 0 ? 0 : after ? N - 4 * s : N - s;
      if (s === 1 && after && N - from > 9) from = N - 9;
      const nS = after ? Math.round((R - from) / s) : Math.round((N + 2 * s - from) / s), G = geo(s, from, nS), kN = Math.round((N - from) / s), kR = Math.round((R - from) / s);
      const giv = new Set(); for (let i = 0; i <= nS; i++) if (i !== kR) giv.add(i);
      st = countPlan(G, { k0: kN, dir: after ? 1 : -1, targets: [kR], given: giv, startB: true,
        intro: after ? `${s === 1 ? 'Count on' : `Count in ${F(s)}s`}: ${runTxt([...Array(kN + 1)].map((x, i) => valText(G, i)), true)}. What comes next?` : `Count back from ${F(N)}. What comes before?`,
        lead: after ? `After ${F(N)} comes ${F(R)}.` : `Before ${F(N)} comes ${F(R)}.`,
        why: s === 1 ? (after ? (R % 10 === 0 && R > 0 ? `${F(N)} + 1 = ${F(R)}: a new ten.` : 'The next number is 1 more.') : 'The number before is 1 less.') : `Each jump is ${F(s)} ${after ? 'more' : 'less'}.`,
        echo: `${F(N)}, <b>${F(R)}</b>.`, listEnd: false });
      setT(G, st, after ? 1 : -1, kN);
      eq = done => `${Wd(after ? 'After' : 'Before')}${E.g(F(N))}${Wd('comes')}${E.a(F(R), done)}`;
    } else if (Q.kind === 'seq') {
      const { d, a0, len, blank } = Q, s = Math.abs(d), vals = blank.map((b, i) => +(a0 + d * i).toFixed(9));
      const lo = Math.min(...vals), hi = Math.max(...vals);
      const zero = Number.isInteger(s) && lo >= 0 && Math.abs(lo / s - Math.round(lo / s)) < 1e-9 && hi / s <= 6 && lo > 0;
      const from = zero ? 0 : lo, N = Math.round((hi - from) / s), G = geo(s, from, N);
      if (N < 1 || N > 12) return null;
      const idx = v => Math.round((v - from) / s), giv = new Set(), tg = [];
      vals.forEach((v, i) => { if (blank[i]) tg.push(idx(v)); else giv.add(idx(v)); });
      const dir = d > 0 ? 1 : -1, k0 = dir > 0 ? 0 : N, sv = F(s), bl = vals.filter((v, i) => blank[i]).map(v => valText(G, idx(v)));
      st = countPlan(G, { k0, dir, targets: tg, given: giv, startB: dir < 0,
        intro: dir > 0 ? `Count in ${sv}s${zero ? ' from 0' : ''}. Each jump is ${sv} more.` : `Count back in ${sv}s from ${F(hi)}. Each jump is ${sv} less.`,
        lead: `The missing number${bl.length > 1 ? 's are' : ' is'} ${bl.map(A).join(', ')}.`, why: `Each number is ${sv} ${dir > 0 ? 'more' : 'less'} than the one before.`,
        echo: `${vals.map(v => F(v)).map((x, i) => blank[i] ? `<b>${x}</b>` : x).slice(...(vals.length > 6 ? [Math.min(Math.max(0, blank.indexOf(true) - 1), vals.length - 4), Math.min(Math.max(0, blank.indexOf(true) - 1), vals.length - 4) + 4] : [0])).join(', ')}.`, listEnd: false });
      if (st && blank[0] && idx(vals[0]) === k0 && !zero) {       // the first number is a gap: count from the first number we know, then go one step the other way
        const f0 = blank.indexOf(false), k1 = idx(vals[f0]), t2 = tg.filter(i => (i - k1) * dir > 0), st2 = t2.length && f0 === 1 ? countPlan(G, { k0: k1, dir, targets: t2, given: giv, startB: true, listEnd: false, why: `Each number is ${sv} ${dir > 0 ? 'more' : 'less'} than the one before.`,
          intro: `Start at ${F(vals[1])}, a number we know. Count ${dir > 0 ? 'on' : 'back'} in ${sv}s.`, lead: `${F(vals[0])} comes before ${F(vals[1])}. The missing numbers are ${bl.map(A).join(', ')}.`, echo: `${vals.slice(0, 4).map((v, i) => blank[i] ? `<b>${F(v)}</b>` : F(v)).join(', ')}.` }) : null;
        if (!st2) return null; st2.forEach((x, i) => { x.D.L[k0] = i === st2.length - 1 ? 'a' : 'q'; }); st = st2;
      }
      setT(G, st, dir, k0);
      void len;
      eq = done => blank.map((b, i) => b ? E.a(valText(G, idx(vals[i])), done) : E.g(valText(G, idx(vals[i])))).join(Wd(','));
    } else if (Q.kind === 'jumps') {
      const { s, n, R, noun } = Q, G = geo(s, 0, n);
      st = countPlan(G, { k0: 0, targets: [n], mid: true, intro: `${n} ${noun} of ${F(s)}. One jump for each.`,
        lead: `${n} ${noun} of ${F(s)} is ${A(F(R))}.`, why: `Count in ${F(s)}s, one jump for each.`, echo: `${runTxt([...Array(n)].map((x, i) => F((i + 1) * s)), false)}.` });
      setT(G, st, 1, 0);
      eq = done => `${E.g(n)}${Wd(noun + ' of')}${E.g(F(s))}${eqOp}${E.a(F(R), done)}`;
    } else if (Q.kind === 'ask') {
      const { tg, k0 } = Q, top = Math.max(...tg), G = geoOf(S0, top), sv = stepText(G), one = tg.length === 1, n = top - k0, R = valText(G, top);
      const unit = Q.unit ? ' ' + Q.unit : '';
      st = countPlan(G, { k0, targets: tg, mid: vOf(G, 0) === 0 && one, startB: k0 > 0, before: k0 > 0,
        intro: `${k0 ? `Start at ${valText(G, k0)}. ` : ''}Count in ${sv}s.${Q.noun ? ` One jump for each ${Q.noun.replace(/(es|s)$/, '').replace(/^bo$/, 'box')}.` : ''}`,
        lead: one ? (Q.noun ? `${n} ${Q.noun} is ${A(R)}${unit}.` : `${n} jump${n === 1 ? '' : 's'} of ${sv} is ${A(R)}${unit}.`) : `The numbers are ${tg.map(i => A(valText(G, i))).join(', ')}.`,
        why: `Each jump is ${sv} more.`, echo: `${runTxt(tg.length > 1 ? tg.map(i => valText(G, i)) : [...Array(n)].map((x, i) => valText(G, k0 + i + 1)), false)}.` });
      setT(G, st, 1, k0);
      eq = one ? (Q.noun ? done => `${E.g(n)}${Wd(Q.noun)}${eqOp}${E.a(R, done)}` : done => `${E.g(n)}${Wd(n === 1 ? 'jump of' : 'jumps of')}${E.g(sv)}${eqOp}${E.a(R, done)}`)
        : done => `${E.g(sv + 's')}${Wd(':')}${tg.map(i => E.a(valText(G, i), done)).join(Wd(','))}`;
    }
    if (Q.st) { st = Q.st; eq = Q.eq; tr = { G: st[0].G || Q.G, L: st[0].D.L, back: !!Q.back, k0: Q.k0 || 0 }; }
    if (!st || st.length < 2 || st.length > 6) return null;
    const plan = { eq, steps: frameSteps(st) };
    if (tr) plan.stick = tr;
    return plan;
  }

  /* ---------------- Try it */
  function layoutLabels(s) {      // one row; the numbers as big as their sections allow
    const sp = (X1 - X0) / s.N; let fs = FS;
    for (let i = 0; i <= s.N; i++) fs = Math.min(fs, W1.fitSize(valText(s, i), sp - 6, FS));
    return { fs: Math.max(16, fs), w: sp - 6 };
  }
  const H = s => SY + SH + 96 + (s.frac ? 30 : 0) + 56 + (s.mid ? 70 : 0);
  const labY = (s) => SY + SH + 46 + (s.frac ? 14 : 0);
  // a mark's number shows: every mark (Show answer), a plain mark, or a ? that was tapped
  const shownM = (ctx, i) => { const s = ctx.s; return !!(s.all || s.m[i] === 'on' || ((s.m[i] === 'q' || s.m[i] === 'j') && s.rev['m' + i])); };
  const num = (a, b) => a / b;
  // the plan's stick in Try it: its length, start and direction, the numbers the problem gives shown, its "?" marks
  function applyStick(s, T) {
    const key = JSON.stringify([T.G.sa, T.G.sb, T.G.fa, T.G.fb, T.G.N, T.k0, T.back]);
    if (s.gk === key) return;
    Object.assign(s, { sa: T.G.sa, sb: T.G.sb, sdec: T.G.sdec, fa: T.G.fa, fb: T.G.fb, fdec: T.G.fdec, frac: T.G.frac, N: T.G.N, k0: T.k0, back: !!T.back, cnt: 0, mid: false, gk: key });
    s.m = T.L.map(x => x === 'q' ? 'q' : x ? 'on' : 'off'); s.rev = {};
  }
  const def = {
    key: 'countingstick', title: 'Counting stick', icon: '📏', place: 'tab', kit: 'Number', ctrlAt: 'under', headH: 0, winId: 'p-countingstick', fluid: 'both', short: 'Stick',
    demo,
    winW: (ctx, AW) => Math.min(AW * 0.7, 1150),
    init(cfg) {
      const st = rat(cfg.step != null ? cfg.step : 1) || rat(1), fr = rat(cfg.from != null ? cfg.from : 0) || rat(0);
      const ask = (Array.isArray(cfg.ask) ? cfg.ask : cfg.ask != null ? [cfg.ask] : []).map(x => Math.round(+x)).filter(x => x >= 0 && x <= 12);
      const N = clamp(Math.max(10, ...ask), 10, 12);
      const marks = Array.isArray(cfg.marks) ? cfg.marks.map(x => Math.round(+x)) : null;
      const m = []; for (let i = 0; i <= N; i++) m.push(ask.includes(i) ? 'q' : marks ? (marks.includes(i) ? 'on' : 'off') : cfg.hide === true && i ? 'off' : 'on');
      return { sa: st.a, sb: st.b, sdec: Math.max(0, st.dec), fa: fr.a, fb: fr.b, fdec: Math.max(0, fr.dec), frac: st.dec < 0 || fr.dec < 0, N, m, cnt: 0, mid: false, rev: {}, k0: 0, back: false };
    },
    fix(ctx) { const s = ctx.s; s.m = s.m || []; while (s.m.length <= s.N) s.m.push('on'); s.k0 = s.k0 || 0; s.back = !!s.back; },
    controls(ctx) {
      const s = ctx.s, allOn = s.m.every((x, i) => !i || x !== 'off'), sv = stepText(s);
      // Jumps and Count in are rarely used (mockup panel D): behind the gear, so the stick has the room
      return [
        { t: 'step', k: 'j', label: 'Jumps', val: s.cnt, min: 0, max: maxJ(s), opt: true, inc: () => { if (s.cnt >= maxJ(s)) return false; def.count(ctx, s.cnt + 1); }, dec: () => { if (!s.cnt) return false; def.count(ctx, s.cnt - 1); } },
        { t: 'step', k: 'st', label: 'Count in', val: num(s.sa, s.sb), html: PB.htmlNum(sv), min: 0, max: 100000, opt: true,
          inc: () => { if (num(s.sa + 1, s.sb) > 100000) { ctx.toast('Count in 100,000 at most'); return false; } s.sa++; },
          dec: () => { if (s.sa <= 0) return false; s.sa--; } },
        { t: 'step', k: 'fr', label: 'Start', val: num(s.fa, s.fb), html: shownM(ctx, 0) ? PB.htmlNum(valText(s, 0)) : '?', min: 0, max: 1e6, opt: true,
          inc: () => { s.fa++; }, dec: () => { if (s.fa <= 0) return false; s.fa--; } },
        { t: 'btn', k: 'all', label: allOn ? 'Hide all the numbers' : 'Show all the numbers', ic: allOn ? 'eyeoff' : 'eye', opt: true,
          run: () => { s.m = s.m.map((x, i) => (x === 'q' ? 'q' : allOn ? (i === k0Of(s) ? 'on' : 'off') : 'on')); if (allOn) s.all = false; } },
        { t: 'btn', k: 'mid', label: 'The middle and the end', ic: 'hi', opt: true, on: !!s.mid, dis: s.N < 10, why: 'The stick is too short',
          run: () => { s.mid = !s.mid; if (s.mid) [5, 10].forEach(i => { if (s.m[i] === 'off' || s.m[i] === 'j') s.m[i] = 'on'; }); } },
      ];
    },
    // what the model shows (tools_touch_test): the step and the jumps, every number on show on the stick
    shows(ctx) {
      const s = ctx.s, out = [stepText(s), String(s.cnt)];
      for (let i = 0; i <= s.N; i++) if (shownM(ctx, i)) out.push(valText(s, i));
      if (s.mid) [5, 10].filter(i => i <= s.N).forEach(i => out.push(String(i)));
      return out;
    },
    // a mark whose number is the problem's answer (and not a number it gives) becomes a "?"
    hideAnswer(cfg, Aa) {
      const st = rat(cfg.step != null ? cfg.step : 1), fr = rat(cfg.from != null ? cfg.from : 0); if (!st || !fr) return cfg;
      const ask = (Array.isArray(cfg.ask) ? cfg.ask : cfg.ask != null ? [cfg.ask] : []).map(x => Math.round(+x));
      for (let i = 0; i <= 12; i++) { const v = fr.a / fr.b + i * st.a / st.b; if (Aa.hit(+v.toFixed(9)) && !ask.includes(i) && (i <= 10 || !cfg.marks)) ask.push(i); }
      if (ask.length) cfg.ask = ask;
      return cfg;
    },
    // Show steps (Try it with no plan; Tim, 4 Dec): one jump lit a step with the count so far, to the last ? (or the end)
    steps(ctx) {
      const s = ctx.s, sv = stepText(s), k0 = k0Of(s), dir = dirOf(s), f0 = valText(s, k0);
      const asks = s.m.map((x, i) => x === 'q' ? i : -1).filter(i => (i - k0) * dir > 0), out = [];
      const to = asks.length ? Math.max(...asks.map(i => (i - k0) * dir)) : maxJ(s);
      for (let j = 1; j <= to; j++) {
        const jj = j, a = atJ(s, j - 1), b = atJ(s, j), ask = asks.includes(b);
        out.push({ say: `${j === 1 ? `Start at ${f0}. ` : ''}${dir > 0 ? '+' : '−'}${sv}. ${valText(s, a)} ${dir > 0 ? '+' : '−'} ${sv} = ${valText(s, b)}${ask ? (vOf(s, k0) || dir < 0 ? `. That is ${j} jumps from ${f0}` : `. ${j} × ${sv} = ${valText(s, b)}`) : ''}`,
          // the numbers come one by one (Tim, 12 Dec): the marks past this jump are blank until the count gets there
          run: S => { S.cnt = jj; for (let k = 0; k <= S.N; k++) { const p = (k - k0Of(S)) * dirOf(S); if (p <= 0) continue; if (p <= jj) { if (S.m[k] === 'off' || S.m[k] === 'j') S.m[k] = 'on'; if (S.m[k] === 'q') S.rev['m' + k] = true; } else if (S.m[k] === 'on') S.m[k] = 'off'; } },
          hi: [`[data-j="${j - 1}"]`, `.cs-sec[data-sec="${Math.min(a, b)}"]`] });
      }
      return out;
    },
    // n jumps from the start: the marks passed show their numbers, the mark the last jump lands on is a "?" (tap to show)
    count(ctx, n) {
      const s = ctx.s; s.cnt = clamp(n, 0, maxJ(s));
      for (let i = 0; i <= s.N; i++) if (s.m[i] === 'j') s.m[i] = 'on';
      for (let j = 1; j < s.cnt; j++) { const i = atJ(s, j); if (s.m[i] === 'off') s.m[i] = 'on'; }
      const L = landOf(s); if (L >= 0 && s.m[L] === 'off') { s.m[L] = 'j'; delete s.rev['m' + L]; }
    },
    summary: ctx => { const s = ctx.s; return { step: stepText(s), from: valText(s, 0), N: s.N, cnt: s.cnt, k0: k0Of(s), back: !!s.back, shown: s.m.map((x, i) => x === 'on' ? i : -1).filter(i => i >= 0), ask: s.m.map((x, i) => x === 'q' ? i : -1).filter(i => i >= 0), vals: s.m.map((x, i) => valText(s, i)), mid: s.mid, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const s = ctx.s, rm = ctx.room();
      // a tap in Show me leaves the steps: Try it goes on from the plan's stick (below)
      if (s.dm && !(ctx.stp && ctx.stp.demo)) delete s.dm;
      if (s.dm && s.T && ctx.tr && ctx.tr.move && !ctx.tr.done && window.AwsajArr) return drawHand(ctx, rm);
      if (s.dm) {
        const Hd = clamp(Math.round(DW * (rm.w > 40 && rm.h > 40 ? rm.h / rm.w : 0.45)), 300, 900), out = renderDemo(s.dm, Hd);
        // the same picture is not drawn again (a hop in flight keeps going)
        if (ctx._dmSvg !== out.svg || !ctx.svg()) { ctx.v.box.innerHTML = out.svg; ctx._dmSvg = out.svg; }
        ctx.minFs = out.fs; size(ctx, out.W, out.H); return;
      }
      ctx._dmSvg = null;
      if (ctx.dplan && ctx.dplan.stick && !ctx.stp) applyStick(s, ctx.dplan.stick);
      // the numbers at the readable size (txtPx), bigger (up to 1.9 x) when the panel has the height for it; the side
      // margins: half the widest end number (the stick as long as it can be)
      const est = t => String(t).replace(/ \d+\/\d+/, ' 00').length * 0.56 * FS; X0 = clamp(Math.max(est(valText(s, 0)), est(valText(s, s.N))) / 2 + 12, 40, 90);
      SY = 150; SH = 70;
      const T0 = ctx.txtPx(), lay = t => { W = rm.w > 60 ? clamp(Math.round(rm.w * FS / t), 420, 2600) : 1100; X1 = W - X0; };
      lay(T0); if (rm.w > 60 && rm.h > 60) lay(clamp(rm.h * FS / H(s), T0, T0 * 1.9));
      if (rm.w > 60 && rm.h > 60) { const Ht = W * rm.h / rm.w; SH = clamp(Math.floor(Ht - (H(s) - SH)), 70, Math.max(70, Math.min(170, (X1 - X0) / s.N * 1.6))); }
      const L = layoutLabels(s), sp = (X1 - X0) / s.N, hh = H(s), ly = labY(s);
      let mf = L.fs;
      let g = `<rect class="w2-hit" data-bg="1" x="0" y="0" width="${W}" height="${hh}"/>`;
      for (let i = 0; i < s.N; i++) g += `<rect class="cs-sec ${i % 2 ? 'b' : 'a'}" data-sec="${i}" x="${xOf(s, i)}" y="${SY}" width="${sp}" height="${SH}"${s.col['s' + i] ? ` style="fill:${esc(s.col['s' + i])}"` : ''}/>`;
      g += `<rect x="${X0}" y="${SY}" width="${X1 - X0}" height="${SH}" rx="6" fill="none" stroke="var(--pb-edge)" stroke-width="4" pointer-events="none"/>`;
      // jumps above the stick, blue (red going back); the arrow head's tip is the mark it lands on
      for (let j = 0; j < s.cnt; j++) {
        const a = atJ(s, j), b = atJ(s, j + 1), ht = Math.min(SY - 40, sp * 0.45, 90);
        g += arc(xOf(s, a), xOf(s, b), SY - 8, ht, s.back ? RD : BL, 5, ` data-j="${j}"`);
      }
      const land = landOf(s); let taps = 0;
      for (let i = 0; i <= s.N; i++) {
        const x = xOf(s, i), t = valText(s, i), on = shownM(ctx, i), qh = Math.min(52, L.fs * 1.4 + 6), bw = Math.min(sp * 0.8, Math.max(qh, String(t).length * L.fs * 0.62 + 20));
        g += `<line class="cs-tick" x1="${x}" x2="${x}" y1="${SY - 9}" y2="${SY + SH + 10}"/>`;
        g += `<g class="cs-mk${s.m[i] === 'j' ? ' cs-j' : ''}" data-mk="${i}"><rect class="w2-hit" x="${x - sp / 2}" y="${SY + SH + 12}" width="${sp}" height="${ly - SY - SH + 34}" rx="10"/>`;
        if ((s.m[i] === 'q' || s.m[i] === 'j') && !on) g += W2.qbox(x, ly, bw, qh, 'm' + i, false, '?', Math.min(30, L.fs));
        else if (on) { g += PB.textSVG(x, ly, t, L.fs, s.m[i] === 'q' || (s.m[i] === 'j') ? 'cs-bt' : 't-ink'); }
        else if (taps < 2 && ((i - k0Of(s)) * dirOf(s) > 0) && (land < 0 || (i - land) * dirOf(s) > 0) && sp > 70) { g += `<text class="cs-tap" x="${x}" y="${ly}" font-size="${Math.min(30, L.fs)}" text-anchor="middle" dominant-baseline="middle">tap</text>`; taps++; }
        g += '</g>';
      }
      // what the jumps say (mockup D): "3 jumps of 7. What number comes next?"
      if (s.cnt && !s.mid) {
        const sv = stepText(s), unk = land >= 0 && !shownM(ctx, land), cap = `${s.cnt} jump${s.cnt === 1 ? '' : 's'} ${s.back ? 'back ' : ''}of ${sv}.`, end = unk ? 'What is the ?' : valText(s, land);
        g += `<text class="cs-cap" x="${W / 2}" y="${hh - 30}" font-size="${Math.round(Math.min(34, L.fs + 4, W1.fitSize(cap + ' ' + end, W * 0.9, 40)))}" text-anchor="middle" dominant-baseline="middle">${esc(cap)} <tspan class="q">${esc(end)}</tspan></text>`;
      }
      if (s.mid) {
        const y = hh - 40;
        [5, 10].filter(i => i <= s.N).forEach((i, k) => {
          const x = xOf(s, i), v = shownM(ctx, i) ? valText(s, i) : '?';
          g += `<ellipse class="cs-ring" cx="${x}" cy="${ly}" rx="${Math.min(L.w, sp) / 2 + 4}" ry="34"/>`;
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
    // a tap acts at once (no pop-up): a ? shows (again: hides), a number hides, a blank shows; the stick: one more jump (the
    // last jump's section: take it back; a section already jumped: jump to there)
    tap(ctx, el) {
      if (ctx.s.dm) return;          // the Show me picture is the plan's: Next / Back move it
      TK.closePops(); ctx.sel = null;
      const s = ctx.s, mk = el.closest && el.closest('[data-mk]'), sec = el.closest && el.closest('[data-sec]');
      if (mk) {
        const i = +mk.dataset.mk;
        if (s.m[i] === 'q' || s.m[i] === 'j') { const on = shownM(ctx, i); return ctx.act(() => { if (s.m[i] === 'j' && !on) { s.m[i] = 'on'; return; } s.rev['m' + i] = !on; if (on) s.all = false; }); }
        if (s.all) return ctx.toast('Hide the answer first');
        return ctx.act(() => { s.m[i] = s.m[i] === 'on' ? 'off' : 'on'; });
      }
      if (sec) {
        const i = +sec.dataset.sec, p = s.back ? k0Of(s) - i : i + 1 - k0Of(s);      // the jumps from the start to the far end of this section
        if (p <= 0) return ctx.toast(s.back ? 'The jumps go back from the start' : 'The jumps start at the start');
        return ctx.act(() => {
          if (p === s.cnt) return this.count(ctx, s.cnt - 1);
          if (p < s.cnt) return this.count(ctx, p);
          if (s.cnt >= maxJ(s)) { ctx.toast('That is the end of the stick'); return false; }
          this.count(ctx, s.cnt + 1); ctx._anim = () => { const svg = ctx.svg(), el2 = svg && svg.querySelector(`.cs-hop[data-j="${s.cnt - 1}"]`); if (el2 && !RMQ()) { if (ctx.hop && ctx.hop.stop) ctx.hop.stop(); ctx.hop = hopIt(ctx, svg, [{ el: el2 }]); } };
        });
      }
    },
    mount(ctx) {
      const near = p => clamp(Math.round((p[0] - X0) / ((X1 - X0) / ctx.s.N)), 0, ctx.s.N);
      const jt = p => { const s = ctx.s; return clamp((near(p) - k0Of(s)) * dirOf(s), 0, maxJ(s)); };
      W1.gestures(ctx, {
        grab: el => (!ctx.s.dm && el.closest && el.closest('[data-mk], [data-sec]')) ? { on: true } : null,
        over: (ref, p) => ({ text: `Count to ${shownM(ctx, near(p)) ? valText(ctx.s, near(p)) : jt(p) + ' jumps'}`, go: true }),
        drop: (ref, p) => ctx.act(() => { this.count(ctx, jt(p)); }),
        noRing: () => true,
      });
    },
    mkC(ctx, i) { const s = ctx.s; return P2S(ctx, xOf(s, i), labY(s)); },
    secC(ctx, i) { const s = ctx.s; return P2S(ctx, xOf(s, i) + (X1 - X0) / s.N / 2, SY + SH / 2); },
    help: [
      { demo: 'tap', say: 'Tap the stick to jump one more.', show: ctx => ({ tap: true, pts: [def.secC(ctx, clamp(ctx.s.back ? k0Of(ctx.s) - ctx.s.cnt - 1 : k0Of(ctx.s) + ctx.s.cnt, 0, ctx.s.N - 1))] }) },
      { demo: 'drag', say: 'Drag along the stick. The jumps show how you count.', show: ctx => ({ pts: [def.mkC(ctx, 0), def.mkC(ctx, Math.min(4, ctx.s.N))] }) },
      { demo: 'tap', say: 'Tap a mark to show its number. Tap it again to hide it.', show: ctx => ({ tap: true, pts: [def.mkC(ctx, Math.min(3, ctx.s.N))] }) },
      { demo: 'tap', say: 'Tap a ? to see the number. Was your count right?', show: ctx => ({ tap: true, pts: [def.mkC(ctx, ctx.s.m.findIndex(x => x === 'q' || x === 'j') > 0 ? ctx.s.m.findIndex(x => x === 'q' || x === 'j') : Math.min(5, ctx.s.N))] }) },
      { demo: 'step', say: 'Jumps and Count in are behind the gear.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Count in the step together, pointing to each mark; then hide the numbers (in the gear) and count again.',
      'Point to a blank mark: "What is here?" Use the middle (5 jumps) and the end (10 jumps) to work it out.',
      'A 9 times fact from 10: 6 × 10 = 60, one 6 back is 54.',
      'Start the count at 0, not at the step.'],
    coach: [
      { at: ctx => R2S(ctx, X0, SY, X1 - X0, SH), say: 'Tap the stick to jump one more, or drag along it.', side: 'below' },
      { at: ctx => { const p = def.mkC(ctx, Math.min(3, ctx.s.N)); return p ? { left: p[0] - 40, top: p[1] - 30, right: p[0] + 40, bottom: p[1] + 30, width: 80, height: 60 } : null; }, say: 'Tap a mark to show its number, or a ? to see it.', side: 'below' },
      HELPBTN],
    rat, valText, readProb,
  };
  TK.define(def);
})();
