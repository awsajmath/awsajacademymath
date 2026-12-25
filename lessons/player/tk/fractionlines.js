/* Kit tool: fractionlines (Compare fraction lines). Key and set-up keys as before: { k: 'fractionlines', dens: [3, 12] (one line
   each, up to 5), to: 1 (up to 3 wholes), marks: ['2/3', '4/12'] (or { at, show: '?' }), labels: false, align: false }.
   Each mark sits on the line with its own parts (or the first line where it falls on a tick); its fraction shows beside it
   (a "?" when it is the question, and its tick's label is a "?" too).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a "?" = show it; tap a mark = pick it (its − / + and
   Hide (?) / Show go under the picture); tap a tick = line up the others here (a guide line and which fractions are the
   same); tap a line = pick it (Hide its labels / Show its labels under the picture); drag a mark along its line (it snaps
   to the ticks). Under the picture: Marks − / + and the picked mark or line. Behind the gear: the lines (2, 4, 8 ...),
   Wholes − / +, Labels On | Off, Hide every label / Show every label. Show steps: find each "?" mark on its line, then
   its fraction (or, with no "?", which mark is greater). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { clamp, num, NS, P2S, HELPBTN, elC, size, fracHTML, parseNum } = TK.util;
  if (!document.getElementById('tk-css-fractionlines')) {
    const st = document.createElement('style'); st.id = 'tk-css-fractionlines';
    st.textContent = `.wyt[data-tool="fractionlines"] .wy-gear .wy-c[data-ck="dens"] .wy-seg { flex-wrap: wrap; }
.wyt[data-tool="fractionlines"] .wy-gear .wy-c[data-ck="dens"] .wy-seg button { white-space: nowrap; }
.wyt[data-tool="fractionlines"] .fl-mk.ans, .wyt[data-tool="fractionlines"] .fl-ml.ans { fill: var(--dm-blue); }
.wyt[data-tool="fractionlines"] .fl-ans .w1-fbar { stroke: var(--dm-blue); }`;
    document.head.appendChild(st);
  }
  // the drawing is 920 wide, or narrower when its room is tall (fewer lines): then the picture draws bigger (fluid)
  const X0 = 118, RH = 130, TOP = 84;
  const WOf = s => s._w || 920, LOf = s => WOf(s) - 30 - X0, X1Of = s => WOf(s) - 30;
  const DEN_WORD = ['', 'wholes', 'halves', 'thirds', 'fourths', 'fifths', 'sixths', 'sevenths', 'eighths', 'ninths', 'tenths', 'elevenths', 'twelfths'];
  const SETS = [[2, 4, 8], [3, 6, 12], [2, 3, 6], [2, 4], [3, 6], [4, 8], [3, 12], [5, 10], [2, 5, 10], [4, 6, 12], [2, 3, 4, 6, 12]];
  const fracOf = m => { if (m && typeof m === 'object' && m.at == null && m.num != null) return [Math.round(num(m.num)), Math.round(num(m.den)) || 1]; const t = m && typeof m === 'object' ? (m.at != null ? m.at : m.v) : m, s = String(t == null ? '' : t).trim(), x = s.match(/^(\d+)\s*\/\s*(\d+)$/); if (x) return [+x[1], +x[2]]; const y = s.match(/^(\d+)\s+(\d+)\s*\/\s*(\d+)$/); if (y) return [+y[1] * +y[3] + +y[2], +y[3]]; const v = parseNum(s); return Number.isFinite(v) ? [v, 1] : null; };
  const px = (s, v) => X0 + v / s.to * LOf(s);
  const val = (s, m) => m.k / s.dens[m.li];
  const LET = i => String.fromCharCode(65 + i);
  const ftxt = (k, d) => `${k}/${d}`;
  const onTick = (v, d) => Math.abs(v * d - Math.round(v * d)) < 1e-9;
  const word = d => DEN_WORD[d] || d + 'ths';
  const def = {
    key: 'fractionlines', title: 'Compare fraction lines', icon: '📏', place: 'band', kit: 'Line', ctrlAt: 'under', headH: 0, winId: 'p-fractionlines', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.62, 940),
    init(cfg) {
      let dens = (Array.isArray(cfg.dens) ? cfg.dens : typeof cfg.dens === 'string' ? cfg.dens.split(/[\s,]+/) : [2, 4, 8]).map(x => clamp(Math.round(num(x)) || 2, 1, 24)).slice(0, 5);
      if (!dens.length) dens = [2];
      const to = clamp(Math.round(num(cfg.to)) || 1, 1, 3), rev = {};
      const marks = (Array.isArray(cfg.marks) ? cfg.marks : cfg.marks != null ? [cfg.marks] : []).map(m => {
        const fr = fracOf(m); if (!fr || !fr[1]) return null; const v = fr[0] / fr[1]; if (v < 0 || v > to) return null;
        let li = dens.indexOf(fr[1]); if (li < 0) li = dens.findIndex(d => onTick(v, d)); if (li < 0) li = 0;
        const sh = m && typeof m === 'object' ? String(m.show == null ? '' : m.show).trim() : '';
        return { li, k: Math.round(v * dens[li]), v, q: sh === '?', open: sh !== '' && sh !== '?' };
      }).filter(Boolean).slice(0, 4);
      // a mark equal to one before it (3/4 then 6/8) is the answer: a "?" until shown (tool audit 18 Dec: both marked at
      // once gave 6/8 away); show: true keeps it on show. Answer marks are blue once shown
      marks.forEach((m, i) => { if (!m.q && !m.open && marks.slice(0, i).some(o => Math.abs(o.v - m.v) < 1e-9)) m.q = true; });
      marks.forEach((m, i) => { if (m.q) m.a = true; else rev['m' + i] = true; delete m.q; delete m.open; delete m.v; });
      return { dens, to, marks, labels: cfg.labels !== false, align: cfg.align !== false, guide: null, hid: [], rev, sc: {} };
    },
    // each mark's fraction is on the picture (a "?" until shown): no readings row, so the picture keeps its room
    read: () => [],
    hidM: (ctx, i) => !ctx.shown('m' + i),
    // the tick label under a hidden mark is a "?" too (it would give the answer away)
    qTick(ctx, li, k) { return ctx.s.marks.findIndex((m, i) => m.li === li && m.k === k && this.hidM(ctx, i)); },
    // what the model shows (tools_touch_test): the marks on show, the tick labels on show
    shows(ctx) {
      const s = ctx.s, out = [];
      s.marks.forEach((m, i) => { if (!this.hidM(ctx, i)) out.push(ftxt(m.k, s.dens[m.li])); });
      if (s.labels) s.dens.forEach((d, li) => {
        const n = s.to * d, every = LOf(s) / n >= 30 ? 1 : d;
        for (let k = 0; k <= n; k += every) { const id = li + '_' + k; if (s.hid.includes(id) || this.qTick(ctx, li, k) >= 0) continue; out.push(k % d ? ftxt(k, d) : String(k / d)); }
      });
      return out;
    },
    // a mark that is the problem's answer (not a number it gives) becomes a "?"
    hideAnswer(cfg, A) {
      if (!Array.isArray(cfg.marks)) return cfg;
      cfg.marks = cfg.marks.map(m => {
        const fr = fracOf(m); if (!fr || !fr[1]) return m; const v = fr[0] / fr[1];
        const hit = A.hit(v) || (!A.gives.some(g => Math.abs(g - v) < 1e-9) && A.hit(fr[0]));
        if (!hit) return m;
        return m && typeof m === 'object' ? Object.assign({}, m, { show: '?' }) : { at: ftxt(fr[0], fr[1]), show: '?' };
      });
      return cfg;
    },
    pickM(ctx) { const i = ctx.sel && ctx.sel.mark; return Number.isInteger(i) && i < ctx.s.marks.length ? i : -1; },
    pickL(ctx) { const li = ctx.sel && ctx.sel.line; return Number.isInteger(li) && li < ctx.s.dens.length ? li : -1; },
    lineHid(s, li) { let n = 0, h = 0; for (let k = 0; k <= s.to * s.dens[li]; k++) if (k % s.dens[li]) { n++; if (s.hid.includes(li + '_' + k)) h++; } return n && h === n; },
    controls(ctx) {
      const s = ctx.s, i = this.pickM(ctx), li = this.pickL(ctx), m = i >= 0 ? s.marks[i] : null;
      const keepM = () => { ctx.sel = { mark: i }; }, keepL = () => { ctx.sel = { line: li }; };
      const hidM = m ? this.hidM(ctx, i) : false, d = m ? s.dens[m.li] : 1;
      const setsOf = SETS.some(a => a.join(',') === s.dens.join(',')) ? SETS : SETS.concat([s.dens.slice()]);
      return [
        { t: 'step', k: 'marks', label: 'Marks', val: s.marks.length, min: 0, max: 4,
          inc: () => { const j = s.marks.length; s.marks.push({ li: 0, k: Math.min(1, s.to * s.dens[0]) }); s.rev['m' + j] = true; ctx.sel = { mark: j }; },
          dec: () => { const j = s.marks.length - 1; s.marks.pop(); delete s.rev['m' + j]; delete s.col['m' + j]; ctx.sel = null; } },
        m ? { t: 'step', k: 'mk', label: 'Mark ' + LET(i), val: m.k, html: hidM ? '?' : fracHTML(m.k, d), min: 0, max: s.to * d,
          inc: () => { keepM(); m.k++; }, dec: () => { keepM(); m.k--; } } : null,
        m ? (hidM ? { t: 'btn', k: 'show', label: 'Show mark ' + LET(i), html: 'Show', ic: 'eye', pri: true, run: () => { keepM(); s.rev['m' + i] = true; } }
          : { t: 'btn', k: 'hide', label: 'Hide (?)', ic: 'eyeoff', run: () => { keepM(); s.rev['m' + i] = false; s.all = false; } }) : null,
        li >= 0 && !m ? (this.lineHid(s, li) ? { t: 'btn', k: 'lab', label: 'Show its labels', ic: 'eye', run: () => { keepL(); s.hid = s.hid.filter(id => +id.split('_')[0] !== li); } }
          : { t: 'btn', k: 'lab', label: 'Hide its labels', ic: 'eyeoff', run: () => { keepL(); this.hideLine(s, li); } }) : null,
        { t: 'seg', k: 'dens', label: 'The lines (parts in a whole)', val: s.dens.join(','), opt: true, opts: setsOf.map(a => [a.join(','), a.join(', ')]),
          pick: v => { const dd = String(v).split(',').map(Number); s.marks = s.marks.map(mm => { const x = val(s, mm), j = Math.max(0, dd.findIndex(q => onTick(x, q))); return { li: j, k: clamp(Math.round(x * dd[j]), 0, s.to * dd[j]) }; }); s.dens = dd; s.hid = []; s.guide = null; s.col = {}; s.sc = {}; ctx.sel = null; } },
        { t: 'step', k: 'to', label: 'Wholes', val: s.to, min: 1, max: 3, opt: true,
          inc: () => { s.to++; s.hid = []; }, dec: () => { if (s.marks.some(mm => val(s, mm) > s.to - 1 + 1e-9)) { ctx.toast('Move the marks back first'); return false; } s.to--; s.hid = []; if (s.guide != null && s.guide > s.to) s.guide = null; } },
        { t: 'seg', k: 'labels', label: 'Labels', val: s.labels ? 1 : 0, opt: true, opts: [[1, 'On'], [0, 'Off']], pick: v => { s.labels = !!+v; } },
        s.hid.length ? { t: 'btn', k: 'hideall', label: 'Show every label', ic: 'eye', opt: true, run: () => { s.hid = []; } }
          : { t: 'btn', k: 'hideall', label: 'Hide every label', ic: 'eyeoff', opt: true, run: () => { s.dens.forEach((_, j) => this.hideLine(s, j)); } },
      ];
    },
    hideLine(s, li) { for (let k = 0; k <= s.to * s.dens[li]; k++) { const id = li + '_' + k; if (k % s.dens[li] && !s.hid.includes(id)) s.hid.push(id); } },
    // Show steps (Tim, 4 Dec): for each "?" mark: the mark lit on its line, then its line's parts counted (one part a step,
    // a few a step when there are many), lit, with the count so far; the last step gives the mark's fraction. With no
    // "?": each mark lit with its fraction, then which is greater
    steps(ctx) {
      const J0 = TK.FJ ? TK.FJ.parse() : null, js = J0 && this.joinSteps(ctx, J0); if (js) return js;
      const s = ctx.s, L2 = [], MK = i => `[data-mark="${i}"] .fl-mk`, hq = s.marks.filter((m, i) => this.hidM(ctx, i)).length;
      s.marks.forEach((m, i) => {
        if (!this.hidM(ctx, i)) return; const d = s.dens[m.li], v = val(s, m), o = this.others(s, v, m.li);
        L2.push({ say: `Mark ${LET(i)} is on the ${word(d)} line.`, hi: MK(i), run: S => { S.guide = v; } });
        const per = Math.max(1, Math.ceil(m.k / Math.max(2, Math.floor(8 / hq) - 2)));
        for (let k = 0; k < m.k; k += per) {
          const to = Math.min(m.k, k + per), segs = []; for (let j = k; j < to; j++) segs.push(`[data-seg="${m.li}_${j}"]`);
          L2.push({ say: to - k > 1 ? `${to - k} more ${word(d)}. ${ftxt(k, d)} + ${ftxt(to - k, d)} = ${ftxt(to, d)}.` : k ? `1 more. ${ftxt(k, d)} + ${ftxt(1, d)} = ${ftxt(to, d)}.` : `1 ${word(d).replace(/s$/, '').replace(/ve$/, 'f')}: ${ftxt(1, d)}.`, hi: segs, run: S => { S.guide = v; } });
        }
        L2.push({ say: `Mark ${LET(i)} is ${ftxt(m.k, d)}${o.length ? ', the same as ' + o.join(' and ') : ''}.${this.why(s, i)}`, hi: [MK(i)].concat(s.marks.map((x, j) => j !== i && Math.abs(val(s, x) - v) < 1e-9 ? MK(j) : null).filter(Boolean)), run: S => { S.rev['m' + i] = true; } });
      });
      if (!L2.length && s.marks.length >= 2) {
        s.marks.forEach((m, i) => L2.push({ say: `Mark ${LET(i)} is ${ftxt(m.k, s.dens[m.li])}.`, hi: MK(i), run: null }));
        const o = s.marks.map((m, i) => ({ i, v: val(s, m), t: ftxt(m.k, s.dens[m.li]) })).sort((a, b) => b.v - a.v);
        L2.push({ say: Math.abs(o[0].v - o[1].v) < 1e-9 ? `${o[0].t} and ${o[1].t} are at the same place. They are equal.` : `${o[0].t} is further right, so it is greater.`, hi: MK(o[0].i), run: S => { S.guide = o[0].v; } });
      }
      return L2.length > 10 ? L2.slice(0, 9).concat(L2[L2.length - 1]) : L2;
    },
    // 3/8 + 4/8 (Tim 14 Dec): on the line of that size, part 1's pieces in blue, part 2's in orange, then put together at
    // the total (its mark shown); take away: the whole amount, the part to take away marked, then what is left
    joinSteps(ctx, J) {
      const s = ctx.s, li = s.dens.indexOf(J.d), big = Math.max(J.total, J.n[0]), F = TK.FJ.fill;
      if (li < 0 || big > s.to * J.d) return null;
      const mi = s.marks.findIndex(m => Math.abs(val(s, m) - J.total / J.d) < 1e-9); if (s.marks.length && mi < 0) return null;
      const ids = (a, b) => { const l = []; for (let k = a; k < b; k++) l.push(`[data-seg="${li}_${k}"]`); return l; };
      const set = (S, rg, at) => { S.sc = {}; rg.forEach(([a, b, f]) => { for (let k = a; k < b; k++) S.sc[li + '_' + k] = f; }); S.guide = at / J.d; };
      const done = S => { if (mi >= 0) S.rev['m' + mi] = true; }, out = [];
      if (J.op === '+') {
        let at = 0; const rg = J.n.map((n, i) => { const r = [at, at + n, F[i % 4]]; at += n; return r; });
        rg.forEach((r, k) => out.push({ say: TK.FJ.say(J, k), html: true, hi: ids(r[0], r[1]), run: S => set(S, rg.slice(0, k + 1), r[1]) }));
        out.push({ say: TK.FJ.say(J, J.n.length), html: true, hi: ids(0, J.total), run: S => { set(S, rg, J.total); done(S); } });
      } else {
        const a = J.n[0], b = J.n[1];
        out.push({ say: TK.FJ.say(J, 0), html: true, hi: ids(0, a), run: S => set(S, [[0, a, F[0]]], a) });
        out.push({ say: TK.FJ.say(J, 1), html: true, hi: ids(a - b, a), run: S => set(S, [[0, a - b, F[0]], [a - b, a, F[1]]], a) });
        out.push({ say: TK.FJ.say(J, 2), html: true, hi: ids(0, J.total), run: S => { set(S, [[0, J.total, F[0]]], J.total); done(S); } });
      }
      return out;
    },
    joinFirst: true,
    // Show me: the shared fraction steps (TK.FracShow, tk/fracplan.js) on number lines. A set-up without the problem's
    // lines gets them, and a mark on the answer opens as a "?"
    demo: ctx => (TK.FracShow ? TK.FracShow.demo(ctx) : null),
    fromProb(cfg) {
      const X = TK.FracShow; if (!X) return null; const c0 = X.src(cfg), p = X.now(cfg, 'fractionlines'); if (!p || !p.tr) return null;
      const s = def.init(c0), G = p.tr.filter(t => t.d <= 24), dens = s.dens.slice(), miss = G.map(t => t.d).filter((d, i, a) => !dens.includes(d) && a.indexOf(d) === i); let hit = false;
      const to = Math.min(3, Math.max(s.to, ...G.map(t => t.W || 1))), marks = (Array.isArray(c0.marks) ? c0.marks : c0.marks != null ? [c0.marks] : []).map(m => { const f = fracOf(m); if (f && f[1] && !(m && typeof m === 'object' && m.show != null) && X.tells(p, f[0] / f[1])) { hit = true; return { at: f[0] + '/' + f[1], show: '?' }; } return m; });
      if (!miss.length && !hit && to === s.to) return null;
      const L = miss.length ? miss.concat(dens).slice(0, Math.max(G.map(t => t.d).filter((d, i, a) => a.indexOf(d) === i).length, dens.length)).slice(0, 5).sort((a, b) => a - b) : dens;
      return Object.assign({}, c0, { dens: L, to, marks, _c0: c0 });
    },
    fromFJ: J => J.d <= 24 ? { dens: [J.d], to: Math.max(1, Math.ceil(Math.max(J.total, J.n[0]) / J.d)), marks: [{ at: J.total + '/' + J.d, show: '?' }] } : null,
    summary: ctx => { const s = ctx.s; return { dens: s.dens.slice(), to: s.to, marks: s.marks.map(m => m.k + '/' + s.dens[m.li]), values: s.marks.map(m => Math.round(val(s, m) * 1e6) / 1e6), guide: s.guide, hidden: s.hid.slice(), labels: s.labels, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    lineY: (s, li) => TOP + li * RH,
    draw(ctx) {
      if (TK.FracShow && TK.FracShow.draw(ctx)) return;
      const { s, v } = ctx, sel = ctx.sel || {}, H = this.lineY(s, s.dens.length - 1) + 70, rm = ctx.room();
      Object.defineProperty(s, '_w', { value: rm.w > 40 && rm.h > 40 ? clamp(Math.round(H * rm.w / rm.h), 640, 920) : 920, writable: true, configurable: true, enumerable: false });
      const W = WOf(s), L = LOf(s), X1 = X1Of(s);
      let g = '';
      if (s.align) for (let w = 0; w <= s.to; w++) g += `<line class="fl-whole" x1="${px(s, w)}" y1="${TOP - 60}" x2="${px(s, w)}" y2="${H - 8}"/>`;
      s.dens.forEach((d, li) => {
        const y = this.lineY(s, li), n = s.to * d, sp = L / n, c = s.col['l' + li], fs = clamp(sp * 0.4, 15, 24), every = sp >= 30 ? 1 : d;
        g += `<text class="w3-mut" x="${X0 - 16}" y="${y - 8}" font-size="22" text-anchor="end" dominant-baseline="middle">${word(d)}</text>`;
        g += `<g data-line="${li}">`;
        for (let k = 0; k < n; k++) g += `<rect data-seg="${li}_${k}" class="fl-seg${k % 2 ? ' b' : ''}${sel.line === li ? ' hi' : ''}" x="${px(s, k / d)}" y="${y - 22}" width="${sp}" height="22"${(s.sc || {})[li + '_' + k] || c ? ` style="fill:${(s.sc || {})[li + '_' + k] || c}"` : ''}/>`;
        g += '</g>';
        for (let k = 0; k <= n; k++) {
          const x = px(s, k / d), id = li + '_' + k, whole = k % d === 0, q = s.hid.includes(id) || this.qTick(ctx, li, k) >= 0;
          g += `<g data-tick="${id}"><rect class="w3-hit${sel.tick === id ? ' sel' : ''}" x="${x - Math.max(14, Math.min(28, sp / 2))}" y="${y - 28}" width="${Math.max(28, Math.min(56, sp))}" height="${RH - 50}" rx="8"/><line class="fl-tick" x1="${x}" y1="${y - 28}" x2="${x}" y2="${y + 8}" stroke-width="${whole ? 4 : 2.4}"/>`;
          if (s.labels && k % every === 0) g += q ? `<text class="fl-q" x="${x}" y="${y + 40}" font-size="${fs * 1.4}" text-anchor="middle" dominant-baseline="middle">?</text>` : whole ? `<text class="w3-ink" x="${x}" y="${y + 40}" font-size="${fs * 1.35}" text-anchor="middle" dominant-baseline="middle" font-weight="700">${k / d}</text>` : W3.frac(x, y + 40, k, d, fs);
          g += '</g>';
        }
      });
      if (s.guide != null) g += `<line class="fl-guide" x1="${px(s, s.guide)}" y1="${TOP - 64}" x2="${px(s, s.guide)}" y2="${H - 6}"/>`;
      s.marks.forEach((m, i) => {
        const x = px(s, val(s, m)), y = this.lineY(s, m.li) - 24, c = s.col['m' + i], hid = this.hidM(ctx, i), d = s.dens[m.li], an = m.a && !hid ? ' ans' : '';
        const lx = x + (x > X1 - 50 ? -40 : 40), ly = y - 30;
        g += `<g data-mark="${i}" aria-label="Mark ${LET(i)}"><circle class="w3-hit" cx="${x}" cy="${y - 14}" r="28"/><rect class="w3-hit" x="${lx - 26}" y="${ly - 30}" width="52" height="60" rx="10"/><path class="fl-mk${an}${sel.mark === i ? ' hi' : ''}" d="M${x} ${y} l-15 -26 h30 z"${c ? ` style="fill:${c}"` : ''}/>` +
          (hid ? `<rect class="qbox" x="${lx - 22}" y="${ly - 26}" width="44" height="52" rx="10"/><text class="qtxt" x="${lx}" y="${ly + 2}" font-size="34" text-anchor="middle" dominant-baseline="middle">?</text>` : `<g class="${an ? 'fl-ans' : ''}">${W3.frac(lx, ly, m.k, d, 22, 'fl-ml' + an)}</g>`) + '</g>';
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Fraction lines">${g}</svg>`;
      ctx.minFs = 15; size(ctx, W, H);
    },
    parts: '[data-line], [data-mark], [data-tick]',
    partLabel: (ctx, el) => el.dataset.mark != null ? 'Mark ' + LET(+el.dataset.mark) : el.dataset.tick != null ? 'A tick mark' : 'The ' + word(ctx.s.dens[+el.dataset.line]) + ' line',
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-line], .wyt [data-mark]'); return !g ? null : g.dataset.mark != null ? 'm' + g.dataset.mark : 'l' + g.dataset.line; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^[lm]\d$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // why an answer mark equals the given mark before it: 4 × 2 = 8 and 3 × 2 = 6 (or 12 ÷ 3 = 4 and 9 ÷ 3 = 3)
    why(s, i) {
      const m = s.marks[i], d = s.dens[m.li], g = s.marks.slice(0, i).find(o => Math.abs(val(s, o) - val(s, m)) < 1e-9 && o.li !== m.li); if (!g) return '';
      const d0 = s.dens[g.li], k0 = g.k;
      if (d % d0 === 0) { const f = d / d0; return ` ${d0} × ${f} = ${d} and ${k0} × ${f} = ${m.k}.`; }
      if (d0 % d === 0) { const f = d0 / d; return ` ${d0} ÷ ${f} = ${d} and ${k0} ÷ ${f} = ${m.k}.`; }
      return '';
    },
    others(s, v, li) { return s.dens.map((d, j) => j !== li && onTick(v, d) ? ftxt(Math.round(v * d), d) : null).filter(Boolean); },
    // a tap acts at once (no pop-up): a "?" shows; a mark or a line is picked (its buttons under the picture); a tick lines
    // up the others there
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s, c = q => el.closest && el.closest(q), mk = c('[data-mark]'), tk = c('[data-tick]'), ln = c('[data-line]');
      if (mk) {
        const i = +mk.dataset.mark;
        if (this.hidM(ctx, i)) return ctx.act(() => { s.rev['m' + i] = true; ctx.sel = { mark: i }; });
        ctx.sel = this.pickM(ctx) === i ? null : { mark: i }; return ctx.draw();
      }
      if (tk) {
        const id = tk.dataset.tick, [li, k] = id.split('_').map(Number), d = s.dens[li], v = k / d, qi = this.qTick(ctx, li, k);
        if (s.hid.includes(id)) return ctx.act(() => { s.hid.splice(s.hid.indexOf(id), 1); });
        if (qi >= 0) return ctx.act(() => { s.rev['m' + qi] = true; });
        return ctx.act(() => {
          s.guide = s.guide != null && Math.abs(s.guide - v) < 1e-9 ? null : v; ctx.sel = { tick: id };
          if (s.guide != null) { const o = this.others(s, v, li); ctx.toast(o.length ? `${k % d ? ftxt(k, d) : k / d} is the same as ${o.join(' and ')}` : 'No other line has a tick mark here'); }
        });
      }
      if (ln) { const li = +ln.dataset.line; ctx.sel = this.pickL(ctx) === li ? null : { line: li }; ctx.draw(); }
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: el => { const m = el.closest && el.closest('[data-mark]'); return m ? { i: +m.dataset.mark } : null; },
        move: (ref, p) => { const s = ctx.s, m = s.marks[ref.i], d = s.dens[m.li]; m.k = clamp(Math.round((p[0] - X0) / LOf(s) * s.to * d), 0, s.to * d); ctx.sel = { mark: ref.i }; },
        end: ref => { ctx.sel = { mark: ref.i }; },
      });
    },
    tickC(ctx, li, k) { const s = ctx.s; return P2S(ctx, px(s, k / s.dens[li]), this.lineY(s, li) - 8); },
    markC(ctx, i) { const s = ctx.s, m = s.marks[i]; return P2S(ctx, px(s, val(s, m)), this.lineY(s, m.li) - 38); },
    help: [
      { demo: 'tap', say: 'Tap a tick mark to line up the others there.', show: ctx => ({ tap: true, pts: [def.tickC(ctx, 0, 1)] }) },
      { demo: 'drag', say: 'Drag a mark along its line. It stops on the tick marks.', show: ctx => ctx.s.marks.length ? { pts: [def.markC(ctx, 0), P2S(ctx, px(ctx.s, Math.min(ctx.s.to, val(ctx.s, ctx.s.marks[0]) + 0.3)), def.lineY(ctx.s, ctx.s.marks[0].li) - 38)] } : { pts: [def.tickC(ctx, 0, 0), def.tickC(ctx, 0, 1)] } },
      { demo: 'step', say: 'Use Marks − and + to add or take away a mark.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="marks"][data-cd="1"]')] }) },
      { demo: 'tap', say: 'Tap a line, then Hide its labels. Tap a ? to see it.', show: ctx => ({ tap: true, pts: [P2S(ctx, X0 + LOf(ctx.s) * 0.3, def.lineY(ctx.s, ctx.s.dens.length - 1) - 11)] }) },
      { demo: 'tap', say: 'The gear has other lines, Wholes and Labels.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Ask "Which fractions land on the same spot?" Tap a tick mark to line up the others and find equal fractions.',
      'Hide a line\'s labels (tap the line, then Hide its labels) and ask students to name the tick marks.',
      'Compare 2 marks: the one further right is greater.'],
    coach: [{ at: ctx => { const p = def.tickC(ctx, 0, 1); return p && { left: p[0] - 28, top: p[1] - 28, right: p[0] + 28, bottom: p[1] + 28, width: 56, height: 56 }; }, say: 'Tap a tick mark to line up the others.', side: 'below' }, HELPBTN],
  };
  TK.define(def);
})();
