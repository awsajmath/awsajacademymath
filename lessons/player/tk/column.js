/* Kit tool: column (Column method + − × ÷). Key and setup keys as before: { k: 'column', op: '+' | '-' | '−' | 'x' | '×' | '÷',
   a, b, mode: 'steps' | 'manual', layout: 'long' | 'short' (÷), carry: 'below' | 'above' (+), label }.
   The worked model (rows, steps, captions, squares) is the old tool's (toolscol.js build(): the school's words, DMSB, regroup /
   exchange, the placeholder 0); this file draws it in the kit: one digit per square, place headers, the step band, carries.
   Steps mode: Next ▶ / ◀ Back (or swipe the picture left / right); tap a digit = bubble (the step that wrote it, hide it, colour);
   tap a heading = what the place means, colour the column. Manual mode ("Write it myself"): tap a square, type with the pad, Check. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1; if (!TK || !W1) return;
  const { esc, clamp, NS, P2S, R2S, elC, HELPBTN, size, icon } = TK.util;
  const C = 64, PAD = 14;
  const PV = { 7: ['TM', 'ten millions'], 6: ['M', 'millions'], 5: ['HTh', 'hundred thousands'], 4: ['TTh', 'ten thousands'], 3: ['Th', 'thousands'], 2: ['H', 'hundreds'], 1: ['T', 'tens'], 0: ['O', 'ones'], '-1': ['Tth', 'tenths'], '-2': ['Hth', 'hundredths'], '-3': ['Thth', 'thousandths'] };
  const GIVEN = new Set(['given', 'sign', 'ph', 'rlbl']);
  const SYM = { '+': '+', '-': '−', x: '×', '÷': '÷' };
  const r1 = v => Math.round(v * 10) / 10;
  const keyOf = (r, c, pre) => r + ',' + c + ',' + (pre ? 1 : 0);
  function normOp(o) {
    const s = String(o == null ? '+' : o).trim().toLowerCase();
    return ['-', '−', '–', 'minus', 'subtract'].includes(s) ? '-' : ['x', '×', '*', 'times', 'multiply'].includes(s) ? 'x' : ['÷', '/', 'divide'].includes(s) ? '÷' : '+';
  }
  // the worked model, cached per problem
  function model(ctx) {
    const s = ctx.s, sig = JSON.stringify([s.op, s.a, s.b, s.mode, s.layout, s.carry]);
    if (ctx._sig === sig) return ctx._m;
    ctx._sig = sig; ctx._m = null; ctx._err = '';
    const B = window.AwsajToolsCol && window.AwsajToolsCol.build;
    if (!B) { ctx._err = 'The column method is still loading.'; return null; }
    try { ctx._m = B({ op: s.op, a: s.a, b: s.b, mode: s.mode, layout: s.layout, carry: s.carry }); }
    catch (e) { ctx._err = /\?/.test(String(s.a) + String(s.b)) ? 'This problem has a missing digit (?). Tap the numbers at the top to type them.' : (e.user ? e.message : 'This problem cannot be shown.'); }
    return ctx._m;
  }
  function geom(m) {
    let y = PAD; const Y = [], H = [];
    m.rows.forEach(r => { const h = r.h === 'head' ? C * 0.72 : r.h === 'small' ? C * 0.56 : C; Y.push(y); H.push(h); y += (r.h === 'head' ? h + 6 : h); });
    return { Y, H, W: PAD * 2 + (m.left + m.ncol) * C, Ht: y + PAD, X: c => PAD + (c + m.left) * C };
  }
  const boxOf = (it, g) => { const x = g.X(it.c), y = g.Y[it.r], h = g.H[it.r]; return it.pre ? [x + 2, y + 2, C * 0.34, h * 0.46] : [x + 3, y + 3, C - 6, h - 6]; };
  function textOf(it, g, preAt) {
    const x = g.X(it.c), y = g.Y[it.r], h = g.H[it.r], small = h < C;
    if (it.pre) return [x + C * 0.19, y + h * 0.26, small ? h * 0.42 : C * 0.3];
    const shift = preAt[it.r + ',' + it.c] ? C * 0.09 : 0;
    return [x + C / 2 + shift, y + h / 2 + (small ? 0 : 1), small ? h * 0.72 : C * 0.62];
  }
  const T = (x, y, s, sz, cls) => `<text x="${r1(x)}" y="${r1(y)}" font-size="${r1(sz)}" font-weight="700" text-anchor="middle" dominant-baseline="central" class="${cls}" pointer-events="none">${esc(s)}</text>`;
  const cross = (t, it) => { const w = t[2] * 0.36 * Math.max(1, String(it.t).length), hh = t[2] * 0.42; return `<line class="cm-x" x1="${r1(t[0] - w)}" y1="${r1(t[1] + hh)}" x2="${r1(t[0] + w)}" y2="${r1(t[1] - hh)}" stroke-width="${t[2] > 30 ? 4 : 2.5}"/>`; };

  const def = {
    key: 'column', title: 'Column method', icon: '▦', place: 'split', kit: 'Column', headH: 0, winId: 'p-column',
    titleFor: (key, cfg) => { if (cfg.a == null || cfg.b == null) return 'Column method'; return 'Column method: ' + String(cfg.a) + ' ' + SYM[normOp(cfg.op)] + ' ' + String(cfg.b); },
    winW: (ctx, AW) => Math.min(AW * 0.5, 820),
    init(cfg) {
      const has = Object.keys(cfg).length > 0;
      const s = { op: normOp(cfg.op), a: cfg.a != null ? String(cfg.a) : has ? '' : '345', b: cfg.b != null ? String(cfg.b) : has ? '' : '278',
        mode: cfg.mode === 'manual' ? 'manual' : 'steps', layout: cfg.layout === 'short' ? 'short' : 'long', carry: cfg.carry === 'above' ? 'above' : 'below',
        k: 0, vals: {}, marks: null, crossed: {}, showAns: false, sel: null, hdr: null, typed: 0, note: '', hid: {} };
      s.rev = { a: true, b: true, o: true };
      return s;
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.vals = s.vals || {}; s.crossed = s.crossed || {}; s.hid = s.hid || {}; },
    read(ctx) {
      const s = ctx.s, m = model(ctx);
      return [{ k: 'a', label: 'First', val: s.a || '?', small: true }, { k: 'o', label: 'Sign', val: SYM[s.op], small: true }, { k: 'b', label: 'Second', val: s.b || '?', small: true }, { k: 'r', label: 'Answer', val: m ? m.answer : '?', big: true }];
    },
    rebuild(s) { Object.assign(s, { k: 0, vals: {}, marks: null, crossed: {}, showAns: false, sel: null, hdr: null, typed: 0, note: '', hid: {} }); },
    edit: {
      a: ctx => ({ title: 'The first number', value: ctx.s.a, dot: true, text: true, ok: v => { if (!/^\d+(\.\d+)?$/.test(v)) return false; ctx.s.a = v; def.rebuild(ctx.s); }, bad: 'Type a number like 345 or 12.5' }),
      b: ctx => ({ title: 'The second number', value: ctx.s.b, dot: true, text: true, ok: v => { if (!/^\d+(\.\d+)?$/.test(v)) return false; ctx.s.b = v; def.rebuild(ctx.s); }, bad: 'Type a number like 278 or 3.4' }),
      o: ctx => ({ title: 'The sign', value: ctx.s.op, choice: [['+', '+ add'], ['-', '− subtract'], ['x', '× multiply'], ['÷', '÷ divide']], ok: v => { ctx.s.op = normOp(v); def.rebuild(ctx.s); } }),
    },
    settings: {
      cy: ctx => ({ title: 'Addition: regroup where?', value: ctx.s.carry, choice: [['below', 'Below the answer line'], ['above', 'Above the numbers']], ok: v => { ctx.s.carry = v; def.rebuild(ctx.s); } }),
    },
    extras(ctx) {
      const s = ctx.s, m = model(ctx), N = m ? m.steps.length : 0, B = (a, ic, l, dis, cls = 'wy-tb') => `<button type="button" class="${cls}" data-cm="${a}" title="${l}" aria-label="${l}"${dis ? ' disabled' : ''}>${ic ? icon(ic) : ''}<span>${l}</span></button>`;
      let h = `<div class="wy-seg" role="group" aria-label="How to work">` + [['steps', 'Step by step', 'Steps'], ['manual', 'Write it myself', 'Write']].map(([mm, l, sh]) => `<button type="button" data-mode="${mm}" aria-pressed="${s.mode === mm}" title="${l}" aria-label="${l}"><span class="lg">${l}</span><span class="sh">${sh}</span></button>`).join('') + '</div>';
      if (s.op === '÷') h += `<div class="wy-seg" role="group" aria-label="Division">` + [['long', 'Long'], ['short', 'Short']].map(([l, t]) => `<button type="button" data-lay="${l}" aria-pressed="${s.layout === l}" title="${t} division" aria-label="${t} division">${t}</button>`).join('') + '</div>';
      if (s.op === '+') h += `<span class="wy-set small">Regroup <button type="button" data-f="cy" title="Where to write the regrouped digits" aria-label="Where to write the regrouped digits: ${s.carry}">${s.carry}</button></span>`;
      if (m && s.mode === 'steps') h += B('back', 'back', 'Back', s.k === 0) + B('next', 'next', 'Next step', s.k >= N - 1, 'wy-tb pri');
      if (m && s.mode === 'manual') h += B('check', 'check', 'Check', false, 'wy-tb pri');
      return h;
    },
    headClick(ctx, b) {
      const s = ctx.s, m = model(ctx), N = m ? m.steps.length : 0, a = b.dataset.cm;
      if (b.dataset.mode && b.dataset.mode !== s.mode) return ctx.act(() => { s.mode = b.dataset.mode; def.rebuild(s); });
      if (b.dataset.lay && b.dataset.lay !== s.layout) return ctx.act(() => { s.layout = b.dataset.lay; def.rebuild(s); });
      if (a === 'next') ctx.act(() => { if (s.k >= N - 1) return false; s.k++; });
      if (a === 'back') ctx.act(() => { if (s.k <= 0) return false; s.k--; });
      if (a === 'check') ctx.act(() => { const r = def.check(ctx); ctx.toast(r.bad ? `${r.ok} right, ${r.bad} to fix (red)` : 'All right! Well done.'); });
    },
    note(ctx) {
      const s = ctx.s, m = model(ctx); if (!m) return `<span class="cm-err">${esc(ctx._err)}</span>`;
      let o = '';
      if (s.hdr != null && PV[m.pv[s.hdr]]) o += `<b>${esc(PV[m.pv[s.hdr]][0])}</b> means <b>${esc(PV[m.pv[s.hdr]][1])}</b>. `;
      if (s.mode === 'steps') {
        const st = m.steps[s.k];
        if (m.legend) o += '<span class="cm-dmsb">' + [['D', 'Divide'], ['M', 'Multiply'], ['S', 'Subtract'], ['B', 'Bring down']].map(x => `<span class="${st.tag === x[0] ? 'on' : ''}"><b>${x[0]}</b> ${x[1]}</span>`).join('') + '</span><br>';
        o += `${st.tag ? `<span class="cm-tag">${st.tag}</span>` : ''}<span class="cm-cap">${esc(st.cap)}</span><span class="cm-n">Step ${s.k + 1} of ${m.steps.length}</span>`;
      } else o += `<span class="cm-cap">${esc(s.note || (m.cross ? 'Tap a square, then a digit. Tap a top digit and Cross out to exchange.' : 'Tap a square, then a digit. Small squares are for regrouping.'))}</span>`;
      return o;
    },
    answer(ctx, on) {
      const s = ctx.s, m = model(ctx); if (!m) return;
      if (s.mode === 'steps') { if (on) { s.kBefore = s.k; s.k = m.steps.length - 1; } else if (s.kBefore != null) { s.k = s.kBefore; delete s.kBefore; } }
      else s.showAns = on;
    },
    summary: ctx => { const s = ctx.s, m = model(ctx); return { op: s.op, a: s.a, b: s.b, mode: s.mode, step: s.k + 1, steps: m ? m.steps.length : 0, answer: m ? m.answer : null, typed: Object.keys(s.vals).length, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    check(ctx) {
      const s = ctx.s, m = model(ctx); s.marks = {}; let ok = 0, bad = 0;
      m.slots.forEach(sl => {
        const v = s.vals[sl.key] || '', e = m.exp[sl.key] || '';
        if (!v && !e) return; if (sl.small && !v) return;
        let good = v === e;
        if (!good && !e && v === '0' && m.zeroOK && m.zeroOK.includes(sl.key)) good = true;
        if (!good && !e && v === '0' && !sl.small) { const left = m.slots.filter(x => x.r === sl.r && !x.pre && x.c < sl.c).every(x => !m.exp[x.key]), right = m.slots.some(x => x.r === sl.r && !x.pre && x.c > sl.c && m.exp[x.key]); if (left && (right || m.rows[sl.r].q)) good = true; }
        s.marks[sl.key] = good; if (good) ok++; else bad++;
      });
      s.note = bad ? `${ok} right. ${bad} to fix (red).` : 'All right! Well done.';
      return { ok, bad };
    },
    type(ctx, d) {
      const s = ctx.s, m = model(ctx); if (!s.sel || s.sel[0] === 'g') return false;
      const sl = m.slots.find(x => x.key === s.sel); if (!sl) return false;
      const v = s.vals[sl.key] || ''; s.vals[sl.key] = sl.small && s.typed > 0 && v.length === 1 ? v + d : d; s.typed++;
      if (s.marks) delete s.marks[sl.key];
      if (!sl.small) { const dir = m.rows[sl.r].dir === 'R' ? 1 : -1, nx = m.slots.find(x => x.r === sl.r && !x.pre && x.c === sl.c + dir); if (nx) { s.sel = nx.key; s.typed = 0; } }
    },
    draw(ctx) {
      const { s, v } = ctx, m = model(ctx);
      if (!m) { v.box.innerHTML = `<svg viewBox="0 0 600 160" xmlns="${NS}" role="img" aria-label="Column method"><text x="300" y="80" font-size="30" text-anchor="middle" class="t-muted">Type two numbers at the top</text></svg>`; size(ctx, 600, 160); this.pad(ctx); return; }
      const g = geom(m), { Y, H, X } = g, last = m.steps.length - 1, manual = s.mode === 'manual', K = manual ? (s.showAns || s.all ? last : -1) : clamp(s.k, 0, last);
      if (!manual && s.k > last) s.k = last;
      const vis = it => manual ? (GIVEN.has(it.k) || s.showAns || s.all) : it.s <= K;
      let o = '';
      const sp = !manual && m.steps[K], bodyTop = Y[1], bodyBot = Y[Y.length - 1] + H[H.length - 1];
      if (sp && K > 0) { (sp.hc || []).forEach(c => { if (c >= 0 && c < m.ncol) o += `<rect class="cm-band" x="${r1(X(c))}" y="${r1(bodyTop)}" width="${C}" height="${r1(bodyBot - bodyTop)}"/>`; }); if (sp.hr != null) o += `<rect class="cm-band" x="${r1(X(0))}" y="${r1(Y[sp.hr])}" width="${C * m.ncol}" height="${r1(H[sp.hr])}"/>`; }
      Object.keys(s.col).forEach(id => { const mm = id.match(/^c(-?\d+)$/); if (mm && +mm[1] < m.ncol) o += `<rect x="${r1(X(+mm[1]))}" y="${r1(bodyTop)}" width="${C}" height="${r1(bodyBot - bodyTop)}" style="fill:${s.col[id]};fill-opacity:.18" pointer-events="none"/>`; });
      m.pv.forEach((p, c) => { if (p == null || !PV[p]) return; const on = s.hdr === c; o += `<g data-h="${c}"><rect class="cm-h${on ? ' on' : ''}" x="${r1(X(c) + 3)}" y="${r1(Y[0])}" width="${C - 6}" height="${r1(H[0])}" rx="8"/>${T(X(c) + C / 2, Y[0] + H[0] / 2, PV[p][0], PV[p][0].length > 3 ? C * 0.3 : C * 0.36, 'cm-ht')}</g>`; });
      m.rows.forEach((row, r) => { if (row.h !== 'big') return; const [c0, c1] = row.g || [0, m.ncol - 1]; for (let c = c0; c <= c1; c++) o += `<rect class="cm-sq" x="${r1(X(c))}" y="${r1(Y[r])}" width="${C}" height="${C}"/>`; });
      if (m.bracket) for (let c = -m.left; c < 0; c++) o += `<rect class="cm-sq" x="${r1(X(c))}" y="${r1(Y[m.bracket.r])}" width="${C}" height="${C}"/>`;
      if (sp && K > 0) m.items.forEach(it => { if (it.s !== K && it.x !== K) return; const b = boxOf(it, g); o += `<rect class="cm-new" x="${r1(b[0])}" y="${r1(b[1])}" width="${r1(b[2])}" height="${r1(b[3])}" rx="6"/>`; });
      m.lines.forEach(l => { if (manual || l.s <= K) o += `<line class="cm-line" x1="${r1(X(l.c0 - (l.c0 > 0 ? 0.15 : (m.op === '÷' ? 0.15 : 1))))}" x2="${r1(X(l.c1 + 1) + 4)}" y1="${r1(Y[l.r] + H[l.r])}" y2="${r1(Y[l.r] + H[l.r])}"/>`; });
      if (m.bracket) { const yt = Y[m.bracket.r], yb = yt + C, x0 = X(0); o += `<path class="cm-line" stroke-width="4.5" stroke-linejoin="round" d="M ${r1(x0 - 8)} ${r1(yb + 2)} Q ${r1(x0 + 8)} ${r1((yt + yb) / 2)} ${r1(x0 - 2)} ${r1(yt)} L ${r1(X(m.bracket.c1) + 4)} ${r1(yt)}"/>`; }
      m.dots.forEach(d => { if (manual || d.s <= K) o += `<circle class="cm-pt" cx="${r1(X(d.c + 1))}" cy="${r1(Y[d.r] + C * 0.82)}" r="${r1(C * 0.075)}"/>`; });
      const preAt = {};
      if (manual) m.slots.forEach(sl => { if (sl.pre) preAt[sl.r + ',' + sl.c] = 1; });
      m.items.forEach(it => { if (it.pre && vis(it)) preAt[it.r + ',' + it.c] = 1; });
      const selI = ctx.sel && ctx.sel.i;
      m.items.forEach((it, i) => {
        if (!vis(it)) return;
        const t = textOf(it, g, preAt), b = boxOf(it, g), hid = s.hid[i] && !s.all, c = s.col['i' + i];
        o += `<g class="cm-d${selI === i ? ' sel' : ''}" data-it="${i}"><rect class="hit" x="${r1(b[0])}" y="${r1(b[1])}" width="${r1(b[2])}" height="${r1(b[3])}" rx="6"/>` +
          (hid ? `<rect class="qbox" x="${r1(b[0] + 4)}" y="${r1(b[1] + 4)}" width="${r1(b[2] - 8)}" height="${r1(b[3] - 8)}" rx="6"/>` + T(t[0], t[1], '?', t[2] * 0.8, 'qtxt')
            : T(t[0], t[1], it.t, t[2], 'cm-' + (['given', 'sign', 'ph', 'work', 'ans', 'rlbl'].includes(it.k) ? it.k : 'given')).replace('class="cm-', c ? `style="fill:${esc(c)}" class="cm-` : 'class="cm-')) + '</g>';
        const crossed = manual ? (s.showAns ? it.x != null : s.crossed[keyOf(it.r, it.c, it.pre)]) : (it.x != null && it.x <= K);
        if (crossed && !hid) o += cross(t, it);
      });
      if (manual && !s.showAns && !s.all) {
        m.slots.forEach(sl => {
          const b = boxOf(sl, g), val = s.vals[sl.key] || '', mk = s.marks && s.marks[sl.key], sel = s.sel === sl.key;
          o += `<rect class="cm-slot${sl.small ? ' small' : ''}${sel ? ' sel' : ''}${mk === true ? ' ok' : mk === false ? ' bad' : ''}" data-slot="${sl.key}" x="${r1(b[0])}" y="${r1(b[1])}" width="${r1(b[2])}" height="${r1(b[3])}" rx="5"/>`;
          if (val) { const t = textOf(sl, g, preAt); o += T(t[0], t[1], val, t[2], mk === false ? 'cm-xt' : 't-ink'); if (s.crossed[sl.key]) o += cross(t, { t: val }); }
        });
        if (m.cross) m.items.forEach(it => { if (it.k === 'given' && it.c >= 0) { const b = boxOf(it, g), kk = 'g' + keyOf(it.r, it.c, false); if (s.sel === kk) o += `<rect x="${r1(b[0] + 2)}" y="${r1(b[1] + 2)}" width="${r1(b[2] - 4)}" height="${r1(b[3] - 4)}" rx="5" fill="none" stroke="var(--q)" stroke-width="3" pointer-events="none"/>`; o += `<rect class="cm-slot" data-slot="${kk}" x="${r1(b[0] + C * 0.4)}" y="${r1(b[1])}" width="${r1(b[2] - C * 0.4)}" height="${r1(b[3])}"/>`; } });
      }
      // bring-down arrows: the head's tip is the line's end, along the line (straight down)
      m.arrows.forEach(a => {
        if (!(manual ? (s.showAns || s.all) : a.s <= K)) return;
        const x = X(a.c) + C * 0.86, y0 = Y[a.r0] + C * 0.92, y1 = Y[a.r1] + C * 0.12, cur = !manual && a.s === K, w = cur ? 3.5 : 2.5;
        // the dashes stop short of the head and a solid piece runs into its tip, so the head never floats in a gap
        o += `<g class="cm-arrow${cur ? ' cur' : ''}" stroke-width="${w}" data-tip="${r1(x)},${r1(y1)}" data-dir="0,1"><line x1="${r1(x)}" x2="${r1(x)}" y1="${r1(y0)}" y2="${r1(y1 - 16)}" stroke-dasharray="7 5"/>` +
          `<line class="cm-shaft" x1="${r1(x)}" x2="${r1(x)}" y1="${r1(y1 - 16)}" y2="${r1(y1 - 1.5)}"/><path class="cm-head" d="M ${r1(x - 7)} ${r1(y1 - 12)} L ${r1(x)} ${r1(y1)} L ${r1(x + 7)} ${r1(y1 - 12)}"/></g>`;
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${r1(g.W)} ${r1(g.Ht)}" xmlns="${NS}" role="img" aria-label="Column method: ${esc(m.title)}">${o}</svg>`;
      size(ctx, g.W, g.Ht);
      this.pad(ctx);
    },
    pad(ctx) {       // manual mode: the digit pad under the picture
      const s = ctx.s, m = ctx._m; let p = ctx.root.querySelector('.cm-pad');
      if (s.mode !== 'manual' || !m) { if (p) p.remove(); return; }
      if (!p) { p = document.createElement('div'); p.className = 'cm-pad'; ctx.v.note.after(p); p.addEventListener('click', e => { const b = e.target.closest('[data-pd]'); if (b) this.padKey(ctx, b.dataset.pd); }); }
      p.innerHTML = '0123456789'.split('').map(d => `<button type="button" data-pd="${d}" aria-label="${d}">${d}</button>`).join('') +
        `<button type="button" class="wide" data-pd="erase">Erase</button>` + (m.cross ? `<button type="button" class="wide" data-pd="cross">Cross out</button>` : '');
    },
    padKey(ctx, k) {
      const s = ctx.s;
      if (/^\d$/.test(k)) { if (!s.sel || s.sel[0] === 'g') return ctx.toast('Tap a square first'); return ctx.act(() => this.type(ctx, k)); }
      if (!s.sel) return ctx.toast('Tap a square first');
      if (k === 'erase') ctx.act(() => { delete s.vals[s.sel]; delete s.crossed[s.sel]; delete s.crossed[s.sel.replace(/^g/, '')]; if (s.marks) delete s.marks[s.sel]; s.typed = 0; });
      if (k === 'cross') ctx.act(() => { const kk = s.sel.replace(/^g/, ''); s.crossed[kk] = !s.crossed[kk]; });
    },
    parts: '[data-it], [data-h], [data-slot]',
    partLabel: (ctx, el) => { const m = ctx._m; if (el.dataset.it != null && m) return 'Digit ' + m.items[+el.dataset.it].t; if (el.dataset.h != null && m) return PV[m.pv[+el.dataset.h]][1] + ' column'; return 'Square'; },
    part(ctx, el) { const d = el.closest && el.closest('.wyt [data-it], .wyt [data-h]'); return d ? (d.dataset.it != null ? 'i' + d.dataset.it : 'c' + d.dataset.h) : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol: (ctx, id, c) => { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    digActs(ctx, i) {
      const s = ctx.s, m = model(ctx); if (!m || !m.items[i]) return null; const it = m.items[i]; ctx.sel = { i };
      const hid = !!s.hid[i];
      const acts = [];
      if (s.mode === 'steps') acts.push({ id: 'step', ic: 'next', label: it.s === s.k ? 'This step' : 'Go to the step that wrote it', hint: 'Or Next / Back at the top', pri: true, dis: it.s === s.k, why: 'This digit was written in this step', run: () => { s.k = it.s; } });
      acts.push(hid ? { id: 'show', ic: 'eye', label: 'Show this digit', hint: 'It was hidden with ?', pri: s.mode !== 'steps', run: () => { delete s.hid[i]; } }
        : { id: 'hide', ic: 'eyeoff', label: 'Hide this digit (?)', hint: 'Ask: what goes here?', run: () => { s.hid[i] = true; s.all = false; } });
      acts.push({ id: 'col', ic: 'palette', label: 'Colour', hint: 'Colour this digit', colour: { get: () => s.col['i' + i] || null, set: x => def.setCol(ctx, 'i' + i, x) } });
      if (s.mode === 'steps') acts.push({ id: 'next', ic: 'fwd', label: 'Next step', hint: 'Or swipe the picture left', dis: s.k >= m.steps.length - 1, why: 'This is the last step', run: () => { s.k++; } });
      return { title: `Digit ${it.t}`, acts };
    },
    headActs(ctx, c) {
      const s = ctx.s, m = model(ctx); if (!m) return null; const p = PV[m.pv[c]]; ctx.sel = null;
      return { title: `${p[0]}: ${p[1]}`, acts: [
        { id: 'say', ic: 'tap', label: s.hdr === c ? 'Hide what it means' : 'Say what it means', hint: `${p[0]} means ${p[1]}`, pri: true, run: () => { s.hdr = s.hdr === c ? null : c; } },
        { id: 'col', ic: 'palette', label: 'Colour this column', hint: 'Link it to the same place in bundles', colour: { get: () => s.col['c' + c] || null, set: x => def.setCol(ctx, 'c' + c, x) } }] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const s = ctx.s, d = el.closest && el.closest('[data-it]'), h = el.closest && el.closest('[data-h]'), sl = el.closest && el.closest('[data-slot]');
      if (sl && s.mode === 'manual') { s.sel = sl.dataset.slot; s.typed = 0; ctx.draw(); return; }       // a square: select it (nothing changes)
      if (d) { const i = +d.dataset.it; ctx.sel = { i }; ctx.draw(); return ctx.bubble(at, () => this.digActs(ctx, i)); }
      if (h) return ctx.bubble(at, () => this.headActs(ctx, +h.dataset.h));
    },
    mount(ctx) {
      const { v } = ctx;
      // swipe the picture left / right = Next step / Back (steps mode)
      let sw = null;
      v.box.addEventListener('pointerdown', e => { if (e.button) return; sw = { x: e.clientX, y: e.clientY, el: e.target }; v.box.setPointerCapture(e.pointerId); });
      v.box.addEventListener('pointerup', e => {
        if (!sw) return; const g = sw; sw = null; const dx = e.clientX - g.x, dy = e.clientY - g.y, s = ctx.s, m = model(ctx);
        if (Math.hypot(dx, dy) < 12) return this.tap(ctx, g.el, TK.util.pt(e));
        if (s.mode === 'steps' && m && Math.abs(dx) > 70 && Math.abs(dx) > Math.abs(dy) * 1.5) {
          if (dx < 0) ctx.act(() => { if (s.k >= m.steps.length - 1) { ctx.toast('This is the last step'); return false; } s.k++; });
          else ctx.act(() => { if (s.k <= 0) { ctx.toast('This is the first step'); return false; } s.k--; });
        }
      });
      v.box.addEventListener('pointercancel', () => { sw = null; });
      ctx.root.addEventListener('keydown', e => {
        if (e.target.closest && e.target.closest('.wy-pop')) return;
        const s = ctx.s, m = model(ctx); if (!m) return;
        if (s.mode === 'steps' && (e.key === 'ArrowRight' || e.key === 'ArrowLeft') && !e.target.closest('.wy-svg [tabindex]')) { e.preventDefault(); ctx.act(() => { const k = s.k + (e.key === 'ArrowRight' ? 1 : -1); if (k < 0 || k >= m.steps.length) return false; s.k = k; }); }
        else if (s.mode === 'manual' && /^\d$/.test(e.key) && s.sel) { e.preventDefault(); this.padKey(ctx, e.key); }
      });
    },
    itC(ctx, pred) { const m = model(ctx); if (!m) return null; const g = geom(m), i = m.items.findIndex(pred); if (i < 0) return null; const b = boxOf(m.items[i], g); return P2S(ctx, b[0] + b[2] / 2, b[1] + b[3] / 2); },
    help: [
      { demo: 'tap', say: 'Tap Next step to see the next move and what it means.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cm="next"]') || elC(ctx, '[data-mode="steps"]')] }) },
      { demo: 'drag', say: 'Or swipe the picture left for the next step, right to go back.', show: ctx => { const r = TK.util.elR(ctx, '.wy-svg svg'); return { pts: r ? [[r.right - 40, r.top + r.height / 2], [r.left + r.width / 2, r.top + r.height / 2], [r.left + 40, r.top + r.height / 2]] : [null] }; } },
      { demo: 'tap', say: 'Tap a digit to hide it, colour it, or see the step that wrote it.', show: ctx => ({ tap: true, pts: [def.itC(ctx, it => it.k === 'given') || elC(ctx, '.wy-svg svg')] }) },
      { demo: 'tap', say: 'Tap a heading (H, T, O) to hear what the place means.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-h]') || elC(ctx, '.wy-svg svg')] }) },
      { demo: 'field', say: 'Write it myself: tap a square, then a digit. Check marks your work.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-mode="manual"]')] }) },
    ],
    tips: ['Step by step reads the school words (regroup, exchange, DMSB); pause on a step and ask what comes next.',
      'Hide a digit (tap it) to make a "what goes here?" question from any step.',
      'Write it myself turns the same problem into practice with Check (red squares to fix).',
      'Colour a place column to link it to the same column in bundles or the place value chart.'],
    coach: [
      { at: ctx => TK.util.elR(ctx, '[data-cm="next"]'), say: 'Tap Next step to work the problem one step at a time.', side: 'below' },
      { at: ctx => { const r = TK.util.elR(ctx, '.wy-svg svg'); return r && r.width ? r : null; }, say: 'Tap a digit or a heading to see what you can do.', side: 'right' },
      HELPBTN],
    model, normOp,
  };
  void R2S;
  TK.define(def);
})();
