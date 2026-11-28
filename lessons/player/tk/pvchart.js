/* Kit tool: pvchart (Place value chart). Key and setup keys as before: { k: 'pvchart', cols: ['Th','H','T','O','t','h'], digits | n | value, show: 'hidden' | 'number' | 'digits' }.
   Columns millions to thousandths with place value counters (or digit cards), exchange 10 for 1 and break 1 into 10.
   As the old tool: the number's digits load as counters; the columns run from the highest to the lowest place the
   number needs (never losing a digit); with no cols the chart has at least H T O; show 'number' shows the number at once,
   'hidden' has no number field, 'digits' opens with digit cards. pv100 / pv10 / pv1 (the old one-counter pieces) add one
   counter to Hundreds / Tens / Ones (opening the chart in Counters mode).
   Gestures: + / − on the headings; drag a counter one column left = exchange 10 for 1 (right = break 1 into 10); ring 10
   counters = exchange (fewer = a group bubble); drag a counter out of the chart = take it away. Every gesture is a bubble action. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1; if (!TK || !W1) return;
  const { esc, clamp, fmt, icon, NS, P2S, R2S, elC, ellipse, HELPBTN, pt, size } = TK.util;
  // [power, heading, name, counter label, colour, one]
  const PV = [[6, 'M', 'Millions', '1,000,000', '#16a085', 'million'], [5, 'HTh', 'Hundred thousands', '100,000', '#d35400', 'hundred thousand'], [4, 'TTh', 'Ten thousands', '10,000', '#8e44ad', 'ten thousand'],
    [3, 'Th', 'Thousands', '1,000', '#2f6fbd', 'thousand'], [2, 'H', 'Hundreds', '100', '#3f9b3a', 'hundred'], [1, 'T', 'Tens', '10', '#f2b705', 'ten'], [0, 'O', 'Ones', '1', '#e04a3a', 'one'],
    [-1, 't', 'Tenths', '0.1', '#e86fa6', 'tenth'], [-2, 'h', 'Hundredths', '0.01', '#7d5ba6', 'hundredth'], [-3, 'th', 'Thousandths', '0.001', '#2e9fb0', 'thousandth']];
  const INFO = p => PV.find(c => c[0] === p);
  const MAX = 20;
  const pvCol = x => { const s = String(x).trim(), lo = s.toLowerCase(); const e = PV.find(c => c[1] === s) || PV.find(c => c[2].toLowerCase() === lo || c[2].toLowerCase().replace(/s$/, '') === lo); return e ? e[0] : null; };
  function pvParse(v) {     // "3,045.27" -> {3: 3, 2: 0, 1: 4, 0: 5, -1: 2, -2: 7}
    const s = typeof v === 'number' ? (Number.isInteger(v) ? String(v) : v.toFixed(3).replace(/0+$/, '')) : String(v == null ? '' : v).replace(/[,\s$¢]/g, '');
    const m = s.match(/^(\d*)(?:\.(\d*))?$/); if (!m || s === '') return null;
    const I = (m[1] || '').replace(/^0+(?=\d)/, ''), F = (m[2] || '').slice(0, 3), out = {};
    for (let k = 0; k < I.length; k++) { const p = I.length - 1 - k; if (p <= 6) out[p] = +I[k]; }
    for (let k = 0; k < F.length; k++) out[-(k + 1)] = +F[k];
    return out;
  }
  const one = (p, n) => n === 1 ? INFO(p)[5] : INFO(p)[5] + 's';
  const cnt = (s, p) => s.n[p] || 0;
  // the value in thousandths (whole numbers, so no rounding errors)
  const milli = s => s.cols.reduce((a, p) => a + cnt(s, p) * Math.pow(10, p + 3), 0);
  function valueTxt(s) {
    const tot = milli(s), dec = Math.max(0, -Math.min(...s.cols)), I = Math.floor(tot / 1000), F = Math.round(tot % 1000);
    return fmt(I) + (dec ? '.' + String(F).padStart(3, '0').slice(0, dec) : '');
  }
  const range = (hi, lo) => { const o = []; for (let p = hi; p >= lo; p--) o.push(p); return o; };
  function geo(s) {
    const n = s.cols.length, hasPt = s.cols.includes(0) && s.cols.includes(-1), PT = hasPt ? 36 : 0, cw = n > 7 ? 136 : 150;
    const per = 3, r = Math.min(23, cw / (2 * per) - 3), sp = 2 * r + 6;
    const maxN = Math.max(9, ...s.cols.map(p => cnt(s, p))), rows = Math.ceil(maxN / per);
    const by = 92, bodyH = s.mode === 'digits' ? 170 : rows * sp + 22, dy = by + bodyH + 12;
    const W = n * cw + PT + 20, H = s.mode === 'digits' ? by + bodyH + 12 : dy + 88;
    const X = p => 10 + s.cols.indexOf(p) * cw + (p < 0 && hasPt ? PT : 0);
    const at = (p, k) => [X(p) + cw / 2 + ((k % per) - (per - 1) / 2) * sp, by + 12 + r + Math.floor(k / per) * sp];
    return { n, hasPt, PT, cw, per, r, sp, by, bodyH, dy, W, H, X, at };
  }
  // the column under a drawing point (or null outside the chart)
  function colAt(s, G, x, y) {
    if (y < 0 || y > G.H + 30) return null;
    for (const p of s.cols) { const x0 = G.X(p); if (x >= x0 - (p === -1 && G.hasPt ? G.PT / 2 : 0) && x < x0 + G.cw + (p === 0 && G.hasPt ? G.PT / 2 : 0)) return p; }
    return null;
  }

  const def = {
    key: 'pvchart', aliases: ['pv100', 'pv10', 'pv1'], title: 'Place value chart', icon: '▥', place: 'band', kit: 'Counting', headH: 70, winId: 'p-pvchart',
    winW: (ctx, AW) => Math.min(AW, 1400, ctx.s.cols.length * 170 + 120),
    init(cfg, ctx) {
      const key = ctx.key, piece = { pv100: 2, pv10: 1, pv1: 0 }[key] != null ? { pv100: 2, pv10: 1, pv1: 0 }[key] : (cfg.k && { pv100: 2, pv10: 1, pv1: 0 }[cfg.k]);
      const has = Object.keys(cfg).length > 0;
      let dg = cfg.digits != null ? cfg.digits : cfg.n != null ? cfg.n : cfg.value;
      if (!has && dg == null && piece == null) dg = 245;
      const d = pvParse(dg) || {};
      let want = (Array.isArray(cfg.cols) ? cfg.cols : typeof cfg.cols === 'string' ? cfg.cols.split(/[\s,]+/) : []).map(pvCol).filter(p => p != null);
      if (!want.length) want = [2, 1, 0];
      if (cfg.cols == null) want.push(2, 1, 0);
      Object.keys(d).forEach(k => { if (d[k] || +k < 0) want.push(+k); });       // never lose a digit
      const cols = range(Math.max(...want), Math.min(...want)), n = {};
      cols.forEach(p => { n[p] = d[p] || 0; });
      if (piece != null) { if (!cols.includes(piece)) cols.push(piece); n[piece] = (n[piece] || 0) + 1; }
      // where it goes (TOOL_AUDIT): a wide chart (6+ columns) is a band across the stage, a smaller one a tab beside the problem
      ctx.def.place = cols.length >= 6 ? 'band' : 'tab';
      const show = cfg.show === 'hidden' || cfg.show === 'number' ? cfg.show : 'tap';
      const s = { cols, n, mode: cfg.show === 'digits' ? 'digits' : 'counters', show };
      s.rev = show === 'number' ? { n: true } : {};
      if (s.mode === 'digits') cols.forEach(p => { s.rev['d' + p] = true; });
      return s;
    },
    col0: () => ({ c: {}, d: {}, k: {} }),
    fix(ctx) { const s = ctx.s; ['c', 'd', 'k'].forEach(x => { if (!s.col[x] || typeof s.col[x] !== 'object') s.col[x] = {}; }); s.n = s.n || {}; },
    sync(s) { s.cols.forEach(p => { const a = s.col.c[p] = s.col.c[p] || [], c = cnt(s, p); if (a.length > c) a.length = c; while (a.length < c) a.push(null); }); },
    read(ctx) { const s = ctx.s; return s.show === 'hidden' ? [] : [{ k: 'n', label: 'Number', val: valueTxt(s), big: true }]; },
    edit: {
      n: ctx => ({ title: 'Make a number (up to 9,999,999.999)', value: valueTxt(ctx.s).replace(/,/g, ''), dot: true, ok: v => def.setNum(ctx.s, v), bad: 'That number does not fit the chart' }),
    },
    setNum(s, v) {
      if (!(v >= 0) || v >= 1e7) return false;
      const d = pvParse(String(+v.toFixed(3))); if (!d) return false;
      const ks = Object.keys(d).map(Number).filter(k => d[k] || k < 0), hi = Math.max(...s.cols, ...ks), lo = Math.min(...s.cols, ...ks);
      s.cols = range(hi, lo); s.cols.forEach(p => { s.n[p] = d[p] || 0; }); s.col.c = {};
    },
    settings: {
      hi: ctx => ({ title: 'The first column', value: ctx.s.cols[0], choice: PV.filter(c => c[0] >= ctx.s.cols[ctx.s.cols.length - 1]).map(c => [c[0], c[2]]), ok: v => def.cut(ctx, +v, ctx.s.cols[ctx.s.cols.length - 1]), bad: 'Take the counters out of that column first' }),
      lo: ctx => ({ title: 'The last column', value: ctx.s.cols[ctx.s.cols.length - 1], choice: PV.filter(c => c[0] <= ctx.s.cols[0]).map(c => [c[0], c[2]]), ok: v => def.cut(ctx, ctx.s.cols[0], +v), bad: 'Take the counters out of that column first' }),
    },
    cut(ctx, hi, lo) {
      const s = ctx.s, cols = range(hi, lo);
      if (s.cols.some(p => !cols.includes(p) && cnt(s, p))) return false;
      s.cols = cols; cols.forEach(p => { if (s.n[p] == null) s.n[p] = 0; }); Object.keys(s.n).forEach(p => { if (!cols.includes(+p)) delete s.n[p]; });
    },
    extras(ctx) {
      const s = ctx.s, a = INFO(s.cols[0]), z = INFO(s.cols[s.cols.length - 1]);
      return `<div class="wy-seg" role="group" aria-label="Show the places with">` + [['counters', 'Counters'], ['digits', 'Digits']].map(([m, l]) => `<button type="button" data-mode="${m}" aria-pressed="${s.mode === m}" title="${l}" aria-label="${l}">${l}</button>`).join('') + '</div>' +
        `<span class="wy-set small">Columns <button type="button" data-f="hi" title="The first column" aria-label="The first column: ${a[2]}">${a[1]}</button> to <button type="button" data-f="lo" title="The last column" aria-label="The last column: ${z[2]}">${z[1]}</button></span>`;
    },
    headClick(ctx, b) {
      if (b.dataset.mode && b.dataset.mode !== ctx.s.mode) ctx.act(() => { ctx.s.mode = b.dataset.mode; if (ctx.s.mode === 'digits') ctx.s.cols.forEach(p => { ctx.s.rev['d' + p] = true; }); });
    },
    answer(ctx, on) { void on; },
    summary: ctx => { const s = ctx.s; return { cols: s.cols.map(p => INFO(p)[1]), counts: s.cols.map(p => cnt(s, p)), number: valueTxt(s), mode: s.mode, coloured: Object.values(s.col.c).reduce((a, x) => a + x.filter(Boolean).length, 0) + Object.keys(s.col.d).length + Object.keys(s.col.k).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx; this.sync(s);
      // text grows with A− / A+ (tz) up to what the heading and the counters hold; the kit keeps it readable (minFs)
      const G = geo(s), sel = ctx.sel || {}, selIds = new Set(sel.ids || []), tz = ctx.z || 1;
      let g = '', mf = 99;
      s.cols.forEach(p => {
        const [, sh, name, lab, col] = INFO(p), x = G.X(p), c = cnt(s, p), kc = s.col.k[p], nf = Math.min(26, 22 * tz, (G.cw - 10) / (name.length * 0.54)); mf = Math.min(mf, nf);
        g += `<g class="pv-head" pointer-events="none"><rect class="pv-hbg" x="${x + 3}" y="4" width="${G.cw - 6}" height="80" rx="14" style="fill:${kc || col}"/>` +
          `<text x="${x + G.cw / 2}" y="32" font-size="${Math.min(40, 34 * tz)}" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="t-ink">${sh}</text>` +
          `<text x="${x + G.cw / 2}" y="66" font-size="${nf}" text-anchor="middle" dominant-baseline="middle" class="t-muted">${name}</text></g>`;
        g += `<rect class="pv-col${sel.col === p ? ' hi' : ''}" data-col="${p}" x="${x + 3}" y="${G.by}" width="${G.cw - 6}" height="${G.bodyH}" rx="14"${kc ? ` style="fill:${kc};fill-opacity:.18"` : ''}/>`;
        if (s.mode === 'digits') {
          const on = ctx.shown('d' + p), dc = s.col.d[p];
          g += `<g class="pv-dig${on ? '' : ' q'}" data-dg="${p}"><rect x="${x + G.cw / 2 - 48}" y="${G.by + G.bodyH / 2 - 60}" width="96" height="120" rx="14" class="${on ? 'pv-card' : 'qbox'}"${dc ? ` style="stroke:${dc};stroke-width:6"` : ''}/>` +
            `<text x="${x + G.cw / 2}" y="${G.by + G.bodyH / 2 + 4}" font-size="${c > 9 ? 64 : 86}" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="${on ? 't-ink' : 'qtxt'}"${on && dc ? ` style="fill:${dc}"` : ''}>${on ? c : '?'}</text></g>`;
        } else {
          for (let k = 0; k < c; k++) {
            const [cx, cy] = G.at(p, k), cc = s.col.c[p][k], fs = Math.min(26, 23 * tz, (2 * G.r - 5) / (lab.length * 0.56)); mf = Math.min(mf, fs);
            g += `<g class="pv-ctr${selIds.has(p + '_' + k) ? ' sel' : ''}" data-ctr="${p}_${k}"><circle class="pv-ring" cx="${cx}" cy="${cy}" r="${G.r + 4}"/><circle cx="${cx}" cy="${cy}" r="${G.r}" class="pv-disc" style="fill:${cc || col}"/>` +
              `<circle cx="${cx}" cy="${cy}" r="${G.r - 4}" class="pv-in"/><text x="${cx}" y="${cy + 1}" font-size="${fs}" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="${(cc || col) === '#f2b705' || cc === '#FDD835' ? 'pv-lab dk' : 'pv-lab'}" pointer-events="none">${lab}</text></g>`;
          }
          const on = ctx.shown('d' + p), dc = s.col.d[p], cx = x + G.cw / 2;
          g += `<g class="pv-dig${on ? '' : ' q'}" data-dg="${p}"><rect x="${cx - 40}" y="${G.dy}" width="80" height="76" rx="12" class="${on ? 'pv-card' : 'qbox'}"${dc ? ` style="stroke:${dc};stroke-width:5"` : ''}/>` +
            `<text x="${cx}" y="${G.dy + 40}" font-size="${c > 9 ? 40 : 50}" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="${on ? 't-ink' : 'qtxt'}"${on && dc ? ` style="fill:${dc}"` : ''}>${on ? c : '?'}</text></g>`;
        }
      });
      if (G.hasPt) { const x = G.X(-1) - G.PT / 2; g += `<circle cx="${x}" cy="${G.by + G.bodyH - 18}" r="9" class="pv-pt"/>` + (s.mode === 'counters' ? `<circle cx="${x}" cy="${G.dy + 62}" r="7" class="pv-pt"/>` : ''); }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Place value chart">${g}</svg>`;
      this.heads(ctx, G);
      ctx.minFs = mf < 99 ? mf : 0; size(ctx, G.W, G.H);
    },
    heads(ctx, G) {        // + / − on each heading (hidden when a column is too narrow for them: the column bubble has Add / Take)
      const { v, s } = ctx; G = G || geo(s);
      // the coloured headings in the drawing name the columns, so this row has only the steppers (44 px when narrow);
      // a column too narrow even for those: no row at all (the column bubble has Add / Take)
      const px = Math.min(ctx.room().w || 9999, v.pic.clientWidth || 800) * G.cw / G.W, steps = px >= 96, tight = px < 124, key = s.cols.join(',') + ':' + steps + tight;
      const h0 = ctx.headH; ctx.headH = steps ? null : 0; if (h0 !== ctx.headH && ctx.W > 1) requestAnimationFrame(() => size(ctx, ctx.W, ctx.H)); v.head.style.height = (steps ? def.headH : 0) + 'px'; v.head.classList.toggle('tight', steps && tight);
      if (v.head.dataset.cols === key) return; v.head.dataset.cols = key;
      v.head.innerHTML = !steps ? '' : s.cols.map(p => {
        const x = G.X(p);
        return `<div class="wy-colh w1-colh" style="left:${x / G.W * 100}%;width:${G.cw / G.W * 100}%"><button type="button" class="wy-step" data-c="${p}" data-d="-1" title="Take away 1 ${one(p, 1)}" aria-label="Take away 1 ${one(p, 1)}">${icon('minus')}</button>` +
          `<button type="button" class="wy-step" data-c="${p}" data-d="1" title="Add 1 ${one(p, 1)}" aria-label="Add 1 ${one(p, 1)}">${icon('plus')}</button></div>`;
      }).join('');
    },
    step(ctx, p, d) {
      const s = ctx.s, c = cnt(s, p) + d;
      if (c < 0) { ctx.toast(`There are no ${one(p, 2)} to take away`); return false; }
      if (c > MAX) { ctx.toast(`That column is full (${MAX})`); return false; }
      s.n[p] = c; if (d > 0) s.col.c[p].push(null); else s.col.c[p].pop();
    },
    why(s, op, p) {
      if (op === 'up') return p + 1 > 6 ? 'There is no bigger place' : cnt(s, p) < 10 ? `You need 10 ${one(p, 2)} to exchange` : `The ${INFO(p + 1)[2]} column is full`;
      return p - 1 < -3 ? 'There is no smaller place' : !cnt(s, p) ? `There are no ${one(p, 2)} to break` : `The ${INFO(p - 1)[2]} column is too full`;
    },
    canUp: (s, p) => p + 1 <= 6 && cnt(s, p) >= 10 && cnt(s, p + 1) < MAX,
    canDown: (s, p) => p - 1 >= -3 && cnt(s, p) >= 1 && cnt(s, p - 1) <= MAX - 10,
    addCol(s, p) { if (s.cols.includes(p)) return; if (p > s.cols[0]) s.cols.unshift(p); else s.cols.push(p); s.n[p] = 0; s.col.c[p] = []; },
    // 10 counters (these first) -> 1 counter one place left; its colour is theirs when all 10 match
    up(ctx, p, want) {
      const s = ctx.s; if (!this.canUp(s, p)) { ctx.toast(this.why(s, 'up', p)); return false; }
      this.addCol(s, p + 1); this.sync(s);
      const a = s.col.c[p], ids = (want || []).filter(i => i < a.length).slice(0, 10);
      for (let i = a.length - 1; ids.length < 10 && i >= 0; i--) if (!ids.includes(i)) ids.push(i);
      const cs = ids.map(i => a[i]), same = cs.every(x => x && x === cs[0]) ? cs[0] : null;
      ids.sort((x, y) => y - x).forEach(i => a.splice(i, 1));
      s.n[p] -= 10; s.n[p + 1] = cnt(s, p + 1) + 1; s.col.c[p + 1].push(same);
      ctx.toast(`10 ${one(p, 2)} make 1 ${one(p + 1, 1)}`);
    },
    down(ctx, p, k) {
      const s = ctx.s; if (!this.canDown(s, p)) { ctx.toast(this.why(s, 'down', p)); return false; }
      this.addCol(s, p - 1); this.sync(s);
      const a = s.col.c[p], [c] = a.splice(clamp(k == null ? a.length - 1 : k, 0, a.length - 1), 1);
      s.n[p]--; s.n[p - 1] = cnt(s, p - 1) + 10; for (let i = 0; i < 10; i++) s.col.c[p - 1].push(c || null);
      ctx.toast(`1 ${one(p, 1)} makes 10 ${one(p - 1, 2)}`);
    },
    take(ctx, p, ids) { const s = ctx.s; ids.slice().sort((x, y) => y - x).forEach(i => { if (i < cnt(s, p)) { s.n[p]--; s.col.c[p].splice(i, 1); } }); },
    parts: '[data-ctr], [data-dg], [data-col]',
    partLabel: (ctx, el) => el.dataset.ctr ? `1 ${one(+el.dataset.ctr.split('_')[0], 1)} counter` : el.dataset.dg != null ? `${INFO(+el.dataset.dg)[2]} digit` : `${INFO(+el.dataset.col)[2]} column`,
    part(ctx, el) {
      const c = el.closest && el.closest('.wyt [data-ctr], .wyt [data-dg], .wyt [data-col]'); if (!c) return null;
      return c.dataset.ctr ? 'c' + c.dataset.ctr : c.dataset.dg != null ? 'd' + c.dataset.dg : 'k' + c.dataset.col;
    },
    getCol(ctx, id) { const s = ctx.s, t = id[0], r = id.slice(1); if (t === 'c') { const [p, k] = r.split('_'); return (s.col.c[p] || [])[+k] || null; } return s.col[t][r] || null; },
    setCol(ctx, id, c) {
      const s = ctx.s, t = id[0], r = id.slice(1);
      if (t === 'c') { const [p, k] = r.split('_'), a = s.col.c[p]; if (a && +k < a.length) a[+k] = c; return; }
      if (c) s.col[t][r] = c; else delete s.col[t][r];
    },
    ctrActs(ctx, p, ref) {
      const s = ctx.s; if (!cnt(s, p)) return null;
      const k = ref.k = Math.min(ref.k, cnt(s, p) - 1); ctx.sel = { ids: [p + '_' + k] };
      const L = p + 1 <= 6 ? INFO(p + 1)[2] : '', R = p - 1 >= -3 ? INFO(p - 1)[2] : '';
      return { title: `1 ${one(p, 1)}`, acts: [
        { id: 'up', ic: 'make', label: `Exchange 10 for 1 ${p + 1 <= 6 ? one(p + 1, 1) : ''}`.trim(), hint: L ? `Or drag it to the ${L}` : 'No bigger place', pri: cnt(s, p) >= 10, dis: !this.canUp(s, p), why: this.why(s, 'up', p), run: () => this.up(ctx, p, [k]) },
        { id: 'down', ic: 'brk', label: p - 1 >= -3 ? `Break into 10 ${one(p - 1, 2)}` : 'Break into 10', hint: R ? `Or drag it to the ${R}` : 'No smaller place', pri: cnt(s, p) < 10, dis: !this.canDown(s, p), why: this.why(s, 'down', p), run: () => this.down(ctx, p, k) },
        { id: 'col', ic: 'palette', label: 'Colour', hint: `Colour this ${one(p, 1)} to show a group`, colour: { get: () => s.col.c[p][ref.k] || null, set: x => { s.col.c[p][ref.k] = x; } } },
        { id: 'take', ic: 'minus', label: 'Take it away', hint: 'Or drag it out of the chart', run: () => this.take(ctx, p, [k]) }] };
    },
    colActs(ctx, p) {
      const s = ctx.s; if (!s.cols.includes(p)) return null; ctx.sel = { col: p };
      const on = ctx.shown('d' + p), name = INFO(p)[2];
      return { title: name, acts: [
        { id: 'add', ic: 'plus', label: `Add 1 ${one(p, 1)}`, hint: `Or tap + above ${name}`, pri: true, dis: cnt(s, p) >= MAX, why: `That column is full (${MAX})`, run: () => this.step(ctx, p, 1) },
        { id: 'sub', ic: 'minus', label: `Take 1 ${one(p, 1)}`, hint: `Or tap − above ${name}`, dis: !cnt(s, p), why: `There are no ${one(p, 2)} to take away`, run: () => this.step(ctx, p, -1) },
        { id: 'dig', ic: on ? 'eyeoff' : 'eye', label: on ? 'Hide this digit' : 'Show this digit', hint: on ? 'It shows ? until you tap it' : 'Or tap the ? under the column', run: () => { s.rev['d' + p] = !on; if (on) s.all = false; } },
        { id: 'col', ic: 'palette', label: 'Colour this column', hint: `Every ${one(p, 1)} in this column`, colour: { get: () => s.col.k[p] || null, set: x => { if (x) s.col.k[p] = x; else delete s.col.k[p]; s.col.c[p] = (s.col.c[p] || []).map(() => x); } } }] };
    },
    digActs(ctx, p) {
      const s = ctx.s; if (!s.cols.includes(p)) return null; ctx.sel = { col: p };
      const name = INFO(p)[2];
      return { title: `${name} digit`, acts: [
        { id: 'chg', ic: 'pencil', label: 'Change the digit', hint: 'Pick 0 to 9', pri: true, close: true, run: () => { setTimeout(() => { const el = ctx.v.box.querySelector(`[data-dg="${p}"]`); if (el) this.pickDigit(ctx, el, p); }, 0); return false; } },
        { id: 'dig', ic: 'eyeoff', label: 'Hide this digit (?)', hint: 'Tap the ? to show it again', run: () => { s.rev['d' + p] = false; s.all = false; } },
        { id: 'col', ic: 'palette', label: 'Colour', hint: 'Colour the digit card', colour: { get: () => s.col.d[p] || null, set: x => { if (x) s.col.d[p] = x; else delete s.col.d[p]; } } }] };
    },
    groupActs(ctx, p, ref) {
      const s = ctx.s; if (ref.gone || !ref.ids.length) return null;
      ctx.sel = { ids: ref.ids.map(k => p + '_' + k) }; const n = ref.ids.length;
      return { title: `${n} ${one(p, n)} circled`, acts: [
        { id: 'col', ic: 'palette', label: 'Colour them', hint: 'Show this group in one colour', pri: true, colour: { get: () => s.col.c[p][ref.ids[0]] || null, set: x => { ref.ids.forEach(i => { s.col.c[p][i] = x; }); } } },
        { id: 'up', ic: 'make', label: 'Exchange 10 for 1', hint: `Circle 10 ${one(p, 2)} to exchange`, dis: true, why: `Circle 10 ${one(p, 2)} to exchange them` },
        { id: 'take', ic: 'minus', label: 'Take them away', hint: 'Takes away the circled counters', close: true, run: () => { this.take(ctx, p, ref.ids); ref.gone = true; } }] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const c = el.closest && el.closest('[data-ctr]'), d = el.closest && el.closest('[data-dg]'), k = el.closest && el.closest('[data-col]');
      const s = ctx.s;
      if (c) { const [p, kk] = c.dataset.ctr.split('_').map(Number), ref = { k: kk }; ctx.sel = { ids: [p + '_' + kk] }; ctx.draw(); return ctx.bubble(at, () => this.ctrActs(ctx, p, ref)); }
      if (d) {
        const p = +d.dataset.dg;
        if (!ctx.shown('d' + p)) return ctx.act(() => { s.rev['d' + p] = true; });             // a "?" digit: show it (nothing lost)
        if (s.mode === 'counters') { ctx.sel = { col: p }; ctx.draw(); return ctx.bubble(at, () => this.colActs(ctx, p)); }
        ctx.sel = { col: p }; ctx.draw();
        return ctx.bubble(at, () => this.digActs(ctx, p));
      }
      if (k) { const p = +k.dataset.col; ctx.sel = { col: p }; ctx.draw(); return ctx.bubble(at, () => this.colActs(ctx, p)); }
    },
    pickDigit(ctx, anchor, p) {
      const s = ctx.s, h = `<div class="kp-title">${INFO(p)[2]}: pick a digit</div><div class="kp-keys">` + Array.from({ length: 10 }, (_, d) => `<button type="button" data-d="${d}"${cnt(s, p) === d ? ' class="ok"' : ''}>${d}</button>`).join('') + '</div>';
      const box = document.createElement('div'); box.className = 'wy wy-pop wy-kp digits'; box.innerHTML = h; document.body.appendChild(box);
      const r = anchor.getBoundingClientRect(); box.style.left = clamp(r.left, 8, innerWidth - box.offsetWidth - 8) + 'px'; box.style.top = clamp(r.bottom + 10, 8, innerHeight - box.offsetHeight - 8) + 'px';
      const close = () => { box.remove(); document.removeEventListener('pointerdown', out, true); };
      const out = e => { if (!box.contains(e.target)) close(); };
      setTimeout(() => document.addEventListener('pointerdown', out, true), 0);
      box.addEventListener('click', e => { const b = e.target.closest('[data-d]'); if (!b) return; close(); ctx.act(() => { s.n[p] = +b.dataset.d; }); });
      box.addEventListener('keydown', e => { if (/^\d$/.test(e.key)) { close(); ctx.act(() => { s.n[p] = +e.key; }); } if (e.key === 'Escape') close(); });
      box.tabIndex = -1; box.focus();
    },
    // pv100 / pv10 / pv1: one more counter in that place (opens the chart if it is not open)
    piece(key) {
      const p = { pv100: 2, pv10: 1, pv1: 0 }[key];
      const live = TK.live().find(c => c.def === def && c.win);
      if (!live) return TK.open(key, { k: key });
      live.act(() => { live.s.mode = 'counters'; this.addCol(live.s, p); this.sync(live.s); return this.step(live, p, 1); });
      live.toast(`1 ${one(p, 1)} added`);
      return live;
    },
    mount(ctx) {
      const { v } = ctx;
      v.head.addEventListener('click', e => { const b = e.target.closest('[data-c]'); if (b) ctx.act(() => this.step(ctx, +b.dataset.c, +b.dataset.d)); });
      if (window.ResizeObserver) { const ro = new ResizeObserver(() => this.heads(ctx)); ro.observe(v.pic); }
      const G = () => geo(ctx.s);
      const lift = (ref, on) => { const el = v.box.querySelector(`[data-ctr="${ref.p}_${ref.k}"]`); if (el) el.classList.toggle('sel', on); };
      W1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-ctr]'); if (!c || ctx.s.mode !== 'counters') return null; const [p, k] = c.dataset.ctr.split('_').map(Number); return { p, k }; },
        lift,
        over: (ref, pnt) => {
          const s = ctx.s, g = G(), t = colAt(s, g, pnt[0], pnt[1]), out = pnt[1] > g.H + 10 || pnt[1] < -10 || t == null && (pnt[0] < 0 || pnt[0] > g.W);
          v.box.querySelectorAll('.pv-col').forEach(r => r.classList.toggle('hi', t != null && t !== ref.p && +r.dataset.col === t));
          if (out) return { text: 'Take it away' };
          if (t === ref.p + 1 || (t == null && pnt[0] < g.X(s.cols[0]))) return this.canUp(s, ref.p) ? { text: `Exchange 10 for 1 ${one(ref.p + 1, 1)}`, go: true } : { text: this.why(s, 'up', ref.p) };
          if (t === ref.p - 1 || (t == null && pnt[0] > g.W - 10)) return this.canDown(s, ref.p) ? { text: `Break into 10 ${one(ref.p - 1, 2)}`, go: true } : { text: this.why(s, 'down', ref.p) };
          return { text: `1 ${one(ref.p, 1)}` };
        },
        drop: (ref, pnt) => {
          const s = ctx.s, g = G(), t = colAt(s, g, pnt[0], pnt[1]);
          if (pnt[1] > g.H + 10 || pnt[1] < -10 || (t == null && (pnt[0] < -20 || pnt[0] > g.W + 20))) return ctx.act(() => this.take(ctx, ref.p, [ref.k]));
          if (t === ref.p + 1 || (t == null && pnt[0] < g.X(s.cols[0]))) return ctx.act(() => this.up(ctx, ref.p, [ref.k]));
          if (t === ref.p - 1 || (t == null && pnt[0] > g.W - 10)) return ctx.act(() => this.down(ctx, ref.p, ref.k));
          ctx.draw();
        },
        ring: (ids, rect, e) => {
          const s = ctx.s, p = this._ringP; if (p == null) return ctx.draw();
          if (ids.length >= 10 && this.canUp(s, p)) return ctx.act(() => this.up(ctx, p, ids));
          const ref = { ids }; ctx.sel = { ids: ids.map(k => p + '_' + k) }; ctx.draw(); ctx.bubble(pt(e), () => this.groupActs(ctx, p, ref));
        },
        inside: r => {
          const s = ctx.s, g = G(); if (s.mode !== 'counters') return [];
          const p = colAt(s, g, r[0] + Math.min(r[2], 30), r[1] + 4); this._ringP = p; if (p == null) return [];
          const ids = [];
          for (let k = 0; k < cnt(s, p); k++) { const [cx, cy] = g.at(p, k), inn = W1.inRect(r, cx, cy); const el = v.box.querySelector(`[data-ctr="${p}_${k}"]`); if (el) el.classList.toggle('sel', inn); if (inn) ids.push(k); }
          return ids;
        },
        good: ids => ids.length >= 10,
      });
    },
    ctrC(ctx, p, k) { const g = geo(ctx.s), [x, y] = g.at(p, k); return P2S(ctx, x, y); },
    help: [
      { demo: 'step', say: 'Tap + or − above a column to add or take away a counter.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-step[data-d="1"]') || def.ctrC(ctx, ctx.s.cols[ctx.s.cols.length - 1], 0)] }) },
      { demo: 'drag', say: 'Drag a counter one column left to exchange 10 for 1. Right breaks it into 10.', show: ctx => { const s = ctx.s, p = s.cols.find(q => cnt(s, q)) ?? s.cols[s.cols.length - 1], g = geo(s); return { pts: [def.ctrC(ctx, p, 0), P2S(ctx, g.X(p) - g.cw * 0.2, g.by + 40), P2S(ctx, g.X(p) - g.cw * 0.5, g.by + 60)] }; } },
      { demo: 'circle', say: 'Draw a ring around 10 counters. They make 1 of the next place.', show: ctx => { const s = ctx.s, p = s.cols[s.cols.length - 1], g = geo(s); return { pts: ellipse(ctx, g.X(p) + g.cw / 2, g.by + 110, g.cw * 0.5, 110) }; } },
      { demo: 'tap', say: 'Tap a counter or a column. A bubble shows what you can do.', show: ctx => { const s = ctx.s, p = s.cols.find(q => cnt(s, q)) ?? s.cols[0], g = geo(s); return { tap: true, pts: [cnt(s, p) && s.mode === 'counters' ? def.ctrC(ctx, p, 0) : P2S(ctx, g.X(p) + g.cw / 2, g.by + 30)] }; } },
      { demo: 'field', say: 'Tap a ? to see the digit or the number. Tap the number to change it.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]') || elC(ctx, '[data-dg]')] }) },
    ],
    tips: ['Ask "How many tens make 1 hundred?" before a student drags 10 tens to the Hundreds, then let them check.',
      'Counters mode is the concrete step; switch to Digits to read the same number as digit cards.',
      'Keep the digits hidden (?) and ask students to count each column first; 👁 shows them all.',
      'Ringing 10 counters is the same move as exchanging 10 real counters for 1.',
      'Use Columns (top right) to add thousands or decimal places; counters are never lost.'],
    coach: [
      { at: ctx => { const s = ctx.s, g = geo(s), p = s.cols[s.cols.length - 1]; return R2S(ctx, g.X(p), g.by, g.cw, Math.min(g.bodyH, 160)); }, say: 'Tap a counter or a column to see what you can do.', side: 'above' },
      { at: ctx => { const s = ctx.s, g = geo(s), p = s.cols[Math.max(0, s.cols.length - 2)]; return R2S(ctx, g.X(p), g.by, g.cw * 2, 120); }, say: 'Drag a counter one column left to exchange 10 for 1.', side: 'above' },
      HELPBTN],
    geo, valueTxt, cnt, pvParse,
  };
  void esc;
  TK.define(def);
})();
