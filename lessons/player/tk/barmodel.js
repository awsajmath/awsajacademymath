/* Kit tool: barmodel (Bar model, tape diagram) and bar (its part-whole preset). Keys and setup keys as before:
   { k: 'barmodel', mode: 'partwhole' | 'compare' | 'equal' | 'share' | 'group', whole, parts, labels, bars: [{ label, value }],
     a, b (compare), diff, total, groups, each, unit, answer, answers, label }, { k: 'bar', parts: [41, 19], whole? }.
   Any value may be "?" (worked out from the others, or answers[i] / answer, in the old order). Units: words ("pencils"),
   lengths and masses ("1 kg 100 g" shows as written), money in QR / dh. No mode = part-whole (as the old tool).
   Gestures: tap a part -> bubble; drag a part's (or a bar's) right end = resize (whole numbers); tap a "?" = show it.
   Every gesture is also a bubble action ("Change the number"). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1; if (!TK || !W1) return;
  const { esc, clamp, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const { isQ, num, fin, sum, fmtU, pick } = W1;
  const DEF = {
    partwhole: { whole: 10, parts: [6, '?'] },
    compare: { bars: [{ label: 'A', value: 12 }, { label: 'B', value: 7 }], diff: '?' },
    equal: { groups: 3, each: 4, total: '?' }, share: { total: 12, groups: 3, each: '?' }, group: { total: 12, each: 4, groups: '?' },
  };
  const MODES = [['partwhole', 'Part-whole'], ['compare', 'Compare'], ['equal', 'Equal groups'], ['share', 'Share'], ['group', 'Group']];
  const X = 40, BW = 1000, W = 1080, LW = 180;
  const clone = o => JSON.parse(JSON.stringify(o));

  // every value of the model: { k, label, v (shown), q (a "?"), set(n) }
  function solve(s) {
    const m = s.m, st = s.st, out = [];
    if (s.mode === 'partwhole') {
      const S = W1.solvePW(m.whole, m.parts, st);
      out.push({ k: 'w', label: 'Whole', v: S.whole.v, q: S.whole.q, set: n => { m.whole = n; } });
      S.parts.forEach((p, i) => out.push({ k: 'p' + i, label: m.labels && m.labels[i] != null ? String(m.labels[i]) : 'Part ' + (i + 1), v: p.v, q: p.q, set: n => { m.parts[i] = n; } }));
    } else if (s.mode === 'compare') {
      const bars = m.bars, bq = bars.map(x => isQ(x.value)), dq = isQ(m.diff), hasD = m.diff !== undefined && m.diff !== null && bars.length >= 2;
      const nq = bq.filter(Boolean).length + (dq && hasD ? 1 : 0), vals = bars.map(x => num(x.value)), dn = num(m.diff);
      let i = 0;
      const sv = bars.map((x, j) => { if (!bq[j]) return x.value; let c = NaN; if (bars.length >= 2 && j < 2 && fin(dn) && fin(vals[1 - j])) c = j === 0 ? vals[1] + dn : vals[0] - dn; return pick(st, i++, c, nq); });
      const L = sv.map(num);
      bars.forEach((x, j) => out.push({ k: 'b' + j, label: x.label != null ? String(x.label) : 'Bar ' + (j + 1), v: sv[j], q: bq[j], set: n => { x.value = n; } }));
      if (hasD) out.push({ k: 'd', label: 'Difference', v: dq ? pick(st, i++, fin(L[0]) && fin(L[1]) ? Math.abs(L[0] - L[1]) : NaN, nq) : m.diff, q: dq, set: n => { m.diff = n; } });
    } else {
      const tq = isQ(m.total), gq = isQ(m.groups), eq = isQ(m.each), nq = (tq ? 1 : 0) + (gq ? 1 : 0) + (eq ? 1 : 0), tn = num(m.total), gn = num(m.groups), en = num(m.each);
      let i = 0;
      const T0 = tq ? pick(st, i++, fin(gn) && fin(en) ? gn * en : NaN, nq) : m.total;
      const G0 = gq ? pick(st, i++, fin(tn) && fin(en) && en ? tn / en : NaN, nq) : m.groups;
      const E0 = eq ? pick(st, i++, fin(tn) && fin(gn) && gn ? tn / gn : NaN, nq) : m.each;
      out.push({ k: 't', label: 'Total', v: T0, q: tq, set: n => { m.total = n; } }, { k: 'g', label: s.mode === 'group' ? 'Groups' : s.mode === 'share' ? 'Shared by' : 'Groups', v: G0, q: gq, set: n => { m.groups = n; } },
        { k: 'e', label: s.mode === 'share' ? 'Each gets' : 'In each', v: E0, q: eq, set: n => { m.each = n; } });
    }
    return out;
  }
  const item = (s, k) => solve(s).find(x => x.k === k);
  const txt = (s, v) => typeof v === 'number' ? fmtU(v, s.unit) : String(v == null ? '' : v);
  const len = v => { const n = num(v); if (fin(n)) return n; const m = String(v || '').match(/(\d+(?:\.\d+)?)\s*kg(?:\s+(\d+)\s*g)?|(\d+(?:\.\d+)?)\s*g\b/); return m ? (m[1] ? +m[1] * 1000 + (+m[2] || 0) : +m[3]) : NaN; };

  // the drawing: rects for every part, by key, in drawing units
  function layout(s) {
    const it = solve(s), R = {}, extra = {};
    let H = 0;
    if (s.mode === 'partwhole') {
      const ps = it.filter(x => x.k[0] === 'p'), kn = ps.filter(p => fin(len(p.v)) && len(p.v) > 0).map(p => len(p.v));
      const wv = len(it[0].v), fill = kn.length ? sum(kn) / kn.length : 1;
      const ws = W1.fitW(ps.map(p => fin(len(p.v)) && len(p.v) > 0 ? len(p.v) : fill), BW, 80);
      R.w = [X, 24, BW, 92];
      let x = X; ps.forEach((p, i) => { R[p.k] = [x, 132, ws[i], 92]; x += ws[i]; });
      extra.unitPx = fin(wv) && wv > 0 ? BW / wv : (kn.length ? BW / sum(ps.map((p, i) => ws[i] / BW * 1)) : 0);
      extra.scale = sum(ps.map(p => fin(len(p.v)) ? len(p.v) : 0)) || 1;
      H = s.m.labels ? 280 : 244;
    } else if (s.mode === 'compare') {
      const bs = it.filter(x => x.k[0] === 'b'), L = bs.map(b => len(b.v)), known = L.filter(fin), mx = Math.max(1, ...known), AW = W - LW - 40;
      bs.forEach((b, j) => { const l = fin(L[j]) && L[j] > 0 ? L[j] : mx * 0.6; R[b.k] = [LW, 24 + j * 122, Math.max(70, l / mx * AW), 84]; });
      extra.mx = mx; extra.AW = AW;
      const d = it.find(x => x.k === 'd');
      if (d && R.b0 && R.b1) {
        const a = R.b0, b = R.b1, short = a[2] < b[2] ? a : b, long = a[2] < b[2] ? b : a;
        if (long[2] - short[2] > 4) R.d = [LW + short[2], short[1], long[2] - short[2], 84];
        extra.long = long;
      }
      H = 24 + bs.length * 122;
    } else {
      const g = it.find(x => x.k === 'g'), e = it.find(x => x.k === 'e');
      let n = Math.round(num(g.v)); if (!fin(n) || n < 1) n = 4; n = Math.min(n, 60);
      R.t = [X, 24, BW, 92]; extra.n = n;
      if (g.q && !(s.rev.g || s.all)) { R.e0 = [X, 132, BW / n, 92]; R.rest = [X + BW / n, 132, BW - BW / n, 92]; }
      else for (let k = 0; k < n; k++) R['e' + k] = [X + k * BW / n, 132, BW / n, 92];
      extra.e = e; H = 320;
    }
    if (W1.unitWord(s.unit) && !it.some(x => typeof x.v === 'string' && /[a-z]/i.test(x.v))) H += 40;
    return { it, R, H: H + 10, extra };
  }

  const def = {
    key: 'barmodel', aliases: ['bar'], title: 'Bar model', icon: '▭', place: 'band', kit: 'Bar', headH: 0, winId: 'p-barmodel',
    winW: (ctx, AW) => Math.min(AW, 1300),
    init(cfg, ctx) {
      let c = Object.assign({}, cfg);
      if (ctx.key === 'bar' || c.k === 'bar') {            // bar: the whole is the parts' total unless whole is given
        const ps = Array.isArray(c.parts) ? c.parts : [], ok = ps.length && ps.every(p => fin(num(p)));
        if (Object.keys(c).filter(k => k !== 'k').length) c = Object.assign({ mode: 'partwhole', whole: ok ? sum(ps.map(num)) : '?' }, c);
      }
      const mode = DEF[c.mode] ? c.mode : 'partwhole';
      if (mode === 'compare' && !Array.isArray(c.bars) && (c.a != null || c.b != null)) { c.bars = [{ value: c.a != null ? c.a : '?' }, { value: c.b != null ? c.b : '?' }]; if (c.diff === undefined) c.diff = '?'; }
      const m = Object.assign(clone(DEF[mode]), {});
      Object.keys(c).forEach(k => { if (['whole', 'parts', 'labels', 'bars', 'diff', 'total', 'groups', 'each'].includes(k)) m[k] = clone(c[k]); });
      if (mode === 'partwhole' && (!Array.isArray(m.parts) || !m.parts.length)) m.parts = [6, '?'];
      if (mode === 'compare') m.bars = (Array.isArray(m.bars) && m.bars.length ? m.bars : clone(DEF.compare.bars)).map(x => (x && typeof x === 'object') ? x : { value: x });
      const s = { mode, m, unit: c.unit || '', st: { answers: c.answers, answer: c.answer }, hid: {} };
      s.rev = {}; solve(s).forEach(x => { if (!x.q) s.rev[x.k] = true; });
      return s;
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.hid = s.hid || {}; s.st = s.st || {}; },
    hidden(ctx, k) { const x = item(ctx.s, k); return !!x && (x.q || ctx.s.hid[k]) && !ctx.shown(k); },
    read(ctx) {
      const s = ctx.s, it = solve(s), firstQ = (it.find(x => x.q) || {}).k;
      return it.map(x => ({ k: x.k, label: x.label.length > 14 ? x.label.slice(0, 13) + '…' : x.label, val: txt(s, x.v), html: TK.util.fracText(txt(s, x.v)), big: x.k === firstQ, small: it.length > 4 && x.k !== firstQ && x.k !== 'w' }));
    },
    edit: new Proxy({}, { get: (o, k) => typeof k === 'string' && /^(w|p\d+|b\d+|d|t|g|e)$/.test(k) ? (ctx => def.editOf(ctx, k)) : undefined }),
    editOf(ctx, k) {
      const x = item(ctx.s, k); if (!x) return null;
      if (!fin(num(x.v)) && !isQ(x.v)) return null;
      const intOnly = k === 'g';
      return { title: `${x.label}: type a number${intOnly ? ' (1 to 60)' : ''}`, value: fin(num(x.v)) ? num(x.v) : '', dot: !intOnly, ok: n => { if (!(n >= 0) || n > 1e7 || (intOnly && (!Number.isInteger(n) || n < 1 || n > 60))) return false; x.set(n); } };
    },
    settings: {
      mode: ctx => ({ title: 'Which bar model?', value: ctx.s.mode, choice: MODES, ok: v => { const s = ctx.s; if (v === s.mode) return; s.mode = v; s.m = clone(DEF[v]); s.st = {}; s.hid = {}; s.rev = {}; solve(s).forEach(x => { if (!x.q) s.rev[x.k] = true; }); s.all = false; } }),
    },
    extras(ctx) { const s = ctx.s, l = MODES.find(m => m[0] === s.mode)[1]; return `<span class="wy-set">Model <button type="button" data-f="mode" title="Which bar model" aria-label="Which bar model: ${l}">${l}</button></span>`; },
    summary: ctx => { const s = ctx.s; return { mode: s.mode, values: solve(s).map(x => [x.k, x.v]), unit: s.unit, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      // text grows with A− / A+ (tz); the kit keeps the numbers readable (minFs: the bar numbers' own size)
      const { s, v } = ctx, L = layout(s), sel = ctx.sel || {}, tz = ctx.z || 1;
      let g = '', grips = '';
      const cell = (k, r, cls, val, showT) => {
        const hid = this.hidden(ctx, k), t = hid ? '?' : txt(s, val), c = s.col[k] || s.col[k.replace(/\d+$/, '') + '*'];
        return `<g data-p="${k}"><rect class="bm-p ${hid ? 'q' : cls}${sel.k === k ? ' hi' : ''}" x="${r[0]}" y="${r[1]}" width="${r[2]}" height="${r[3]}"${c && !hid ? ` style="fill:${c}"` : ''}/>` +
          (showT === false ? '' : W1.textSVG(r[0] + r[2] / 2, r[1] + r[3] / 2 + 2, t, hid ? 40 * tz : W1.fitSize(t, r[2], Math.min(r[3] * 0.62, 36 * tz)), hid ? 'qtxt' : 'bm-lab')) + '</g>';
      };
      const grip = (k, r) => `<rect class="bm-end" data-end="${k}" x="${r[0] + r[2] - 16}" y="${r[1] - 6}" width="32" height="${r[3] + 12}" rx="8"/><line class="bm-grip" x1="${r[0] + r[2] - 4}" x2="${r[0] + r[2] - 4}" y1="${r[1] + 26}" y2="${r[1] + r[3] - 26}"/><line class="bm-grip" x1="${r[0] + r[2] + 4}" x2="${r[0] + r[2] + 4}" y1="${r[1] + 26}" y2="${r[1] + r[3] - 26}"/>`;
      if (s.mode === 'partwhole') {
        g += cell('w', L.R.w, 'w', L.it[0].v);
        L.it.slice(1).forEach((p, i) => { g += cell(p.k, L.R[p.k], 'c' + (i % 4), p.v); });
        L.it.slice(1).forEach(p => { if (!p.q) grips += grip(p.k, L.R[p.k]); });
        if (Array.isArray(s.m.labels)) L.it.slice(1).forEach((p, i) => { if (s.m.labels[i] != null) { const r = L.R[p.k]; g += W1.textSVG(r[0] + r[2] / 2, 250, String(s.m.labels[i]), W1.fitSize(s.m.labels[i], r[2], 30 * tz), 't-muted'); } });
      } else if (s.mode === 'compare') {
        const bs = L.it.filter(x => x.k[0] === 'b');
        bs.forEach((b, j) => { const r = L.R[b.k]; g += W1.textSVG(LW / 2, r[1] + r[3] / 2, b.label, W1.fitSize(b.label, LW - 24, 32 * tz), 'bm-lab'); g += cell(b.k, r, 'c' + (j % 4), b.v); if (!b.q) grips += grip(b.k, r); });
        if (L.R.d) {
          const r = L.R.d, d = L.it.find(x => x.k === 'd'), hid = this.hidden(ctx, 'd'), t = hid ? '?' : txt(s, d.v), lg = L.extra.long;
          g += `<line class="bm-dash" x1="${lg[0] + lg[2]}" x2="${lg[0] + lg[2]}" y1="16" y2="${L.H - 12}"/>`;
          g += `<g data-p="d"><rect class="bm-gap${hid ? ' q' : ''}${sel.k === 'd' ? ' hi' : ''}" x="${r[0]}" y="${r[1]}" width="${r[2]}" height="${r[3]}"${s.col.d && !hid ? ` style="fill:${s.col.d};fill-opacity:.5"` : ''}/>` + W1.textSVG(r[0] + r[2] / 2, r[1] + r[3] / 2 + 2, t, hid ? 40 * tz : W1.fitSize(t, r[2], 34 * tz), hid ? 'qtxt' : 'atxt') + '</g>';
        }
      } else {
        const t = L.it.find(x => x.k === 't'), gi = L.it.find(x => x.k === 'g'), e = L.it.find(x => x.k === 'e');
        g += cell('t', L.R.t, 'w', t.v);
        Object.keys(L.R).filter(k => /^e\d+$/.test(k)).forEach(k => { g += cell(k, L.R[k], 'c0', e.v, L.R[k][2] >= 30); });
        if (L.R.rest) { const r = L.R.rest; g += `<g data-p="g"><rect class="bm-p q" x="${r[0]}" y="${r[1]}" width="${r[2]}" height="${r[3]}"/>` + W1.textSVG(r[0] + r[2] / 2, r[1] + r[3] / 2, '. . .', 36, 'qtxt') + '</g>'; }
        // the brace under the equal parts, and "n groups"
        g += `<path class="bm-br" d="M${X} 236 v12 Q${X} 256 ${X + 10} 256 H${X + BW / 2 - 12} Q${X + BW / 2} 256 ${X + BW / 2} 268 Q${X + BW / 2} 256 ${X + BW / 2 + 12} 256 H${X + BW - 10} Q${X + BW} 256 ${X + BW} 248 v-12"/>`;
        const hid = this.hidden(ctx, 'g'), n = num(gi.v), wd = s.mode === 'share' ? (n === 1 ? 'share' : 'shares') : (n === 1 ? 'group' : 'groups');
        g += `<g data-p="g">` + (hid ? `<rect class="qbox" x="${W / 2 - 140}" y="278" width="80" height="44" rx="10"/>` + W1.textSVG(W / 2 - 100, 300, '?', 32 * tz, 'qtxt') : W1.textSVG(W / 2 - 100, 300, txt(s, gi.v), 32 * tz, 'bm-lab')) +
          `<text x="${W / 2 - 50 + 8 * (tz - 1)}" y="301" font-size="${30 * tz}" dominant-baseline="middle" class="t-muted" pointer-events="none">${wd}</text></g>`;
      }
      g += grips;      // the resize handles on top (the compare gap starts where a bar ends)
      const uw = W1.unitWord(s.unit) && !L.it.some(x => typeof x.v === 'string' && /[a-z]/i.test(x.v)) ? W1.unitWord(s.unit) : ''; if (uw) g += `<text x="${W / 2}" y="${L.H - 22}" font-size="${30 * tz}" text-anchor="middle" dominant-baseline="middle" class="t-muted">${esc(uw)}</text>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${L.H}" xmlns="${NS}" role="img" aria-label="Bar model">${g}</svg>`;
      ctx.minFs = 32 * tz; size(ctx, W, L.H);
    },
    parts: '[data-p]',
    partLabel: (ctx, el) => { const k = el.dataset.p, x = item(ctx.s, k.replace(/^e\d+$/, 'e')); return x ? x.label : 'Part'; },
    part: (ctx, el) => { const c = el.closest && el.closest('.wyt [data-p]'); return c ? c.dataset.p : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol: (ctx, id, c) => { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // split part i of the part-whole bar into k equal parts (the values become value / k)
    split(s, i, k) {
      const it = solve(s).find(x => x.k === 'p' + i), v = num(it.v); if (!fin(v)) return false;
      const each = Math.round(v / k * 1000) / 1000, ps = s.m.parts.slice();
      ps.splice(i, 1, ...new Array(k).fill(each)); s.m.parts = ps;
      const c = s.col['p' + i]; const col = {}; Object.keys(s.col).forEach(id => { const m = id.match(/^p(\d+)$/); if (!m) { col[id] = s.col[id]; return; } const j = +m[1]; if (j < i) col[id] = s.col[id]; else if (j > i) col['p' + (j + k - 1)] = s.col[id]; });
      if (c) for (let j = 0; j < k; j++) col['p' + (i + j)] = c; s.col = col;
      if (Array.isArray(s.m.labels)) s.m.labels.splice(i, 1, ...new Array(k).fill(s.m.labels[i]));
    },
    acts(ctx, k) {
      const s = ctx.s, kk = /^e\d+$/.test(k) ? 'e' : k, x = item(s, kk); if (!x) return null; ctx.sel = { k };
      const hid = this.hidden(ctx, kk), n = num(x.v), canNum = fin(n) || isQ(x.v);
      const acts = [
        hid ? { id: 'show', ic: 'eye', label: k === 'd' ? 'Show the difference' : 'Show the value', hint: 'Or tap the ? at the top', pri: true, run: () => { s.rev[kk] = true; } }
          : { id: 'hide', ic: 'eyeoff', label: 'Hide the value (?)', hint: 'It shows ? until you tap it', run: () => { s.hid[kk] = true; s.rev[kk] = false; s.all = false; } },
        { id: 'chg', ic: 'pencil', label: 'Change the number', hint: /^(p|b)\d/.test(k) ? 'Or drag its right end' : 'Type a new number', pri: !hid, dis: !canNum, why: 'This value is not a single number', close: true, run: () => { s.rev[kk] = true; setTimeout(() => { const b = ctx.v.vals.querySelector(`[data-k="${kk}"]`); if (b) b.click(); }, 0); } },
        { id: 'col', ic: 'palette', label: 'Colour', hint: kk === 'e' ? 'Colour every equal part' : 'Colour this part', colour: { get: () => s.col[k] || null, set: c => { if (kk === 'e') { Object.keys(s.col).forEach(id => { if (/^e\d+$/.test(id)) delete s.col[id]; }); for (let j = 0; j < 60; j++) if (c) s.col['e' + j] = c; } else def.setCol(ctx, k, c); } } }];
      if (s.mode === 'partwhole' && k[0] === 'p') acts.push({ id: 'split', ic: 'split', label: 'Split into equal parts', hint: 'Pick 2 to 9 parts', dis: !fin(n) || s.m.parts.length >= 12, why: fin(n) ? 'Up to 12 parts' : 'Show or type the number first', close: true, run: () => { setTimeout(() => def.splitMenu(ctx, +k.slice(1)), 0); return false; } });
      return { title: x.label + (hid ? ' (?)' : ': ' + txt(s, x.v)), acts };
    },
    splitMenu(ctx, i) {
      const el = ctx.v.box.querySelector(`[data-p="p${i}"]`); if (!el) return;
      const box = document.createElement('div'); box.className = 'wy wy-pop wy-kp digits'; box.setAttribute('role', 'dialog');
      box.innerHTML = '<div class="kp-title">Split into how many equal parts?</div><div class="kp-keys">' + [2, 3, 4, 5, 6, 7, 8, 9].map(d => `<button type="button" data-d="${d}">${d}</button>`).join('') + '</div>';
      document.body.appendChild(box); const r = el.getBoundingClientRect();
      box.style.left = clamp(r.left, 8, innerWidth - box.offsetWidth - 8) + 'px'; box.style.top = clamp(r.bottom + 10, 8, innerHeight - box.offsetHeight - 8) + 'px';
      const close = () => { box.remove(); document.removeEventListener('pointerdown', out, true); }, out = e => { if (!box.contains(e.target)) close(); };
      setTimeout(() => document.addEventListener('pointerdown', out, true), 0);
      box.addEventListener('click', e => { const b = e.target.closest('[data-d]'); if (!b) return; close(); ctx.act(() => def.split(ctx.s, i, +b.dataset.d)); });
      box.tabIndex = -1; box.focus();
    },
    tap(ctx, el, at) {
      TK.closePops();
      const p = el.closest && el.closest('[data-p]'); if (!p) return;
      const k = p.dataset.p, kk = /^e\d+$/.test(k) ? 'e' : k;
      if (this.hidden(ctx, kk) && this.isQ(ctx, kk)) return ctx.act(() => { ctx.s.rev[kk] = true; });   // a "?": show it
      ctx.sel = { k }; ctx.draw(); ctx.bubble(at, () => this.acts(ctx, k));
    },
    isQ(ctx, k) { const x = item(ctx.s, k); return !!x && x.q; },
    mount(ctx) {
      const { v } = ctx;
      // drag a part's right end: its value in whole numbers (the units per pixel come from the drawing)
      let g = null;
      v.box.addEventListener('pointerdown', e => {
        const h = e.target.closest && e.target.closest('[data-end]'); if (!h || e.button) return;
        e.stopPropagation(); const k = h.dataset.end, L = layout(ctx.s), r = L.R[k], x = item(ctx.s, k), n = num(x.v); if (!fin(n) || n <= 0) return;
        g = { k, r, n, per: r[2] / n, p0: TK.util.svgPt(ctx.svg(), e)[0], moved: false }; v.box.setPointerCapture(e.pointerId); h.classList.add('on');
      }, true);
      v.box.addEventListener('pointermove', e => {
        if (!g) return; e.stopPropagation(); const dx = TK.util.svgPt(ctx.svg(), e)[0] - g.p0;
        const n = Math.max(1, Math.round((g.r[2] + dx) / g.per)); if (n === g.cur) return;
        if (!g.moved) { TK.closePops(); ctx.save(); g.moved = true; }
        g.cur = n; this.resize(ctx.s, g.k, n); ctx.draw(); ctx.toast(`${item(ctx.s, g.k).label}: ${txt(ctx.s, n)}`);
      }, true);
      const end = e => { if (!g) return; e.stopPropagation(); const G0 = g; g = null; if (!G0.moved && e.type === 'pointerup') { const el = v.box.querySelector(`[data-p="${G0.k}"]`); if (el) this.tap(ctx, el, TK.util.pt(e)); } else ctx.draw(); };
      v.box.addEventListener('pointerup', end, true); v.box.addEventListener('pointercancel', end, true);
      W1.gestures(ctx, { noRing: () => true });
    },
    resize(s, k, n) {
      const x = item(s, k); x.set(n);
      if (s.mode === 'partwhole') { const it = solve(s); if (!it.slice(1).some(p => p.q) && !isQ(s.m.whole) && fin(num(s.m.whole))) s.m.whole = sum(it.slice(1).map(p => num(p.v))); }
      if (s.mode === 'compare' && s.m.diff != null && !isQ(s.m.diff) && s.m.bars.length >= 2) { const a = num(item(s, 'b0').v), b = num(item(s, 'b1').v); if (fin(a) && fin(b)) s.m.diff = Math.abs(a - b); }
    },
    pC(ctx, k) { const L = layout(ctx.s), r = L.R[k] || L.R.w || L.R.t || L.R.b0; return P2S(ctx, r[0] + r[2] / 2, r[1] + r[3] / 2); },
    endC(ctx) { const L = layout(ctx.s), k = Object.keys(L.R).find(k => /^(p|b)\d/.test(k) && !item(ctx.s, k).q); if (!k) return null; const r = L.R[k]; return [P2S(ctx, r[0] + r[2], r[1] + r[3] / 2), P2S(ctx, r[0] + r[2] + 60, r[1] + r[3] / 2), P2S(ctx, r[0] + r[2] + 110, r[1] + r[3] / 2)]; },
    help: [
      { demo: 'tap', say: 'Tap a part of the bar. A bubble shows what you can do.', show: ctx => ({ tap: true, pts: [def.pC(ctx, ctx.s.mode === 'compare' ? 'b0' : ctx.s.mode === 'partwhole' ? 'p0' : 'e0')] }) },
      { demo: 'drag', say: 'Drag the right end of a part to make it bigger or smaller.', show: ctx => ({ pts: def.endC(ctx) || [def.pC(ctx, 'w'), def.pC(ctx, 't')] }) },
      { demo: 'split', say: 'Tap a part, then Split into equal parts.', show: ctx => ({ tap: true, pts: [def.pC(ctx, ctx.s.mode === 'partwhole' ? 'p0' : 'w')] }) },
      { demo: 'tap', say: 'Change Model at the top to compare two bars or make equal groups.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-f="mode"]')] }) },
      { demo: 'field', say: 'Tap a ? to see the value. Tap a value at the top to change it.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Cover the answer: keep the "?" and ask what the bar shows before revealing it (👁 shows every value).',
      'Drag a part\'s end to explore: the whole changes with it, or the "?" part takes up the rest.',
      'Split a part into equal parts to move from addition to multiplication (3 parts of 4).',
      'Compare bars line up at the left; the dashed box is the difference.'],
    coach: [
      { at: ctx => { const L = layout(ctx.s), k = Object.keys(L.R).find(k => k !== 'w' && k !== 't') || 'w', r = L.R[k]; return R2S(ctx, r[0], r[1], r[2], r[3]); }, say: 'Tap a part to show, hide, change or split it.', side: 'below' },
      { at: ctx => { const L = layout(ctx.s), k = Object.keys(L.R).find(k => /^(p|b)\d/.test(k) && !item(ctx.s, k).q); if (!k) return null; const r = L.R[k]; return R2S(ctx, r[0] + r[2] - 20, r[1], 40, r[3]); }, say: 'Drag the end of a part to change its size.', side: 'below' },
      HELPBTN],
    solve, layout,
  };
  TK.define(def);
})();
