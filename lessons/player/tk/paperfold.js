/* Kit tool: paperfold (Paper folding: strips and squares). New key (planned in tools_catalog.py, built here).
   Set-up keys: { k: 'paperfold', shape: "strip"|"square", parts, folds: ["half", "third", ...], shade, line, refold, label,
   cols, rows, shadeCols, shadeRows }.
   strip: opens creased into `parts` equal parts with the first `shade` parts shaded (the problem's numbers); `folds` opens flat
   paper and 👁 plays the folds (["half","half"] -> 4 parts); line: true lays the opened strip on a 0 to 1 number line (the
   creases are the marks). square: `folds` opens flat and 👁 plays them, one way then the other; cols / rows / shadeCols / shadeRows shade columns one way and rows the other, so the overlap
   is a fraction of a fraction; a square with `parts` is folded both ways when it can be (2 = 2 × 1, 4 = 2 × 2, 6 = 3 × 2,
   8 = 4 × 2, 9 = 3 × 3, 16 = 4 × 4; otherwise `parts` columns). Folding is exact: parts are always equal.
   Gestures: drag the paper's edge grip over to fold it in half (animated); tap the grip -> fold in half / in 3 / open / flat;
   tap the folded paper -> open it; tap a part -> bubble (shade, colour, fold again, label the parts); drag across parts to shade. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, PC = window.AwsajPC; if (!TK || !W1 || !W2 || !PC) return;
  const { clamp, int, NS, P2S, R2S, elC, HELPBTN, size, fracHTML, COLORS } = TK.util;
  const X0 = 50, L = 1000, SY = 60, SH = 150, LY = 360, SQ = 500, QX = 60, QY = 40, MAXP = 30, MAXC = 12;
  const SW_A = '#f6c17a', SW_B = '#9ecbe8';
  const RM = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  const SQP = { 2: [2, 1], 4: [2, 2], 6: [3, 2], 8: [4, 2], 9: [3, 3], 12: [4, 3], 16: [4, 4] };
  const FOLDM = f => { const t = String(f).toLowerCase(); return /half|^2$/.test(t) ? 2 : /third|^3$/.test(t) ? 3 : /quarter|^4$/.test(t) ? 4 : /fifth|^5$/.test(t) ? 5 : int(t, 2); };
  const gcd = (a, b) => b ? gcd(b, a % b) : a;
  const cnt = s => [...s.on].filter(x => x !== '0').length;
  const def = {
    key: 'paperfold', title: 'Paper folding', icon: '📄', place: 'tab', kit: 'Fractions', headH: 0, winId: 'p-paperfold',
    swatches: [[SW_A, 'Orange pencil'], [SW_B, 'Blue pencil']].concat(COLORS),
    winW: (ctx, AW) => Math.min(AW * 0.62, ctx.s.sq ? 720 : 1000),
    init(cfg) {
      const sq = /square|rect/i.test(String(cfg.shape || '')) || cfg.cols != null || cfg.rows != null;
      const plan = Array.isArray(cfg.folds) ? cfg.folds.map(FOLDM).filter(m => m >= 2 && m <= 5) : [];
      if (sq) {
        let c, r;
        if (cfg.cols != null || cfg.rows != null) { c = clamp(int(cfg.cols, 1), 1, MAXC); r = clamp(int(cfg.rows, 1), 1, MAXC); }
        else { const n = clamp(int(cfg.parts, plan.length ? 1 : 4), 1, MAXC * MAXC); [c, r] = SQP[n] || (n <= MAXC ? [n, 1] : [MAXC, clamp(Math.ceil(n / MAXC), 1, MAXC)]); }
        const a = new Array(c * r).fill(0), sc = clamp(int(cfg.shadeCols, 0), 0, c), sr = clamp(int(cfg.shadeRows, 0), 0, r), sh = clamp(int(cfg.shade, 0), 0, c * r);
        for (let y = 0; y < r; y++) for (let x = 0; x < c; x++) a[y * c + x] = (x < sc ? 1 : 0) | (y < sr ? 2 : 0);
        for (let i = 0; i < sh; i++) a[i] |= 1;
        return { sq: true, c, r, fc: 1, fr: 1, on: a.join(''), lab: false, plan, rev: {} };
      }
      const p = plan.length ? 1 : clamp(int(cfg.parts, cfg.den != null ? int(cfg.den, 2) : 2), 1, MAXP), sh = clamp(int(cfg.shade, 0), 0, p);
      return { sq: false, p, f: 1, on: '1'.repeat(sh) + '0'.repeat(p - sh), line: cfg.line === true, lab: true, plan, rev: {} };
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; const n = s.sq ? s.c * s.r : s.p; if (typeof s.on !== 'string' || s.on.length !== n) s.on = '0'.repeat(n); },
    folded: s => s.sq ? s.fc * s.fr > 1 : s.f > 1,
    read(ctx) {
      const s = ctx.s;
      if (s.sq) {
        const n = s.c * s.r, a = [...s.on].map(Number), A = a.filter(x => x & 1).length, B = a.filter(x => x & 2).length, Bo = a.filter(x => x === 3).length;
        const fr = (k, d) => { const g = gcd(k, d) || 1; return [k / g, d / g]; };
        const [an, ad] = fr(A, n), out = [{ k: 'a', label: B ? 'One way' : 'Shaded', val: `${an} out of ${ad}`, html: fracHTML(an, ad), big: !B }];
        if (B) { const [bn, bd] = fr(B, n); out.push({ k: 'b', label: 'Other way', val: `${bn} out of ${bd}`, html: fracHTML(bn, bd) }); out.push({ k: 'both', label: 'Both', val: `${Bo} out of ${n}`, html: fracHTML(Bo, n) }); }
        out.push({ k: 'c', label: 'Columns', val: String(s.c), small: true }, { k: 'r', label: 'Rows', val: String(s.r), small: true });
        return out;
      }
      const c = cnt(s);
      return [{ k: 'f', label: 'Shaded', val: PC.fracWords(c, s.p), html: fracHTML(c, s.p), big: true }, { k: 'p', label: 'Equal parts', val: String(s.p) },
        { k: 'cr', label: 'Creases', val: String(s.p - 1), small: true }, { k: 'w', label: 'In words', val: PC.fracWords(c, s.p), small: true }];
    },
    edit: {
      p: ctx => ({ title: `Fold into how many equal parts? (1 to ${MAXP})`, value: ctx.s.p, ok: v => Number.isInteger(v) && v >= 1 && v <= MAXP ? def.setParts(ctx, v) : false }),
      f: ctx => ({ title: `How many parts shaded? (0 to ${ctx.s.p})`, value: cnt(ctx.s), ok: v => Number.isInteger(v) && v >= 0 && v <= ctx.s.p ? def.setShade(ctx, v) : false }),
      c: ctx => ({ title: `Fold into how many columns? (1 to ${MAXC})`, value: ctx.s.c, ok: v => Number.isInteger(v) && v >= 1 && v <= MAXC ? def.setGrid(ctx, v, ctx.s.r) : false }),
      r: ctx => ({ title: `Fold into how many rows? (1 to ${MAXC})`, value: ctx.s.r, ok: v => Number.isInteger(v) && v >= 1 && v <= MAXC ? def.setGrid(ctx, ctx.s.c, v) : false }),
    },
    extras(ctx) { return ctx.s.sq ? '' : `<div class="wy-seg" role="group" aria-label="Number line"><button type="button" data-line="1" aria-pressed="${!!ctx.s.line}" title="Lay the strip on a 0 to 1 number line" aria-label="On the line">0 ┼ 1 On the line</button></div>`; },
    headClick(ctx, b) { if (b.dataset.line) ctx.act(() => { ctx.s.line = !ctx.s.line; if (ctx.s.line && ctx.s.f > 1) ctx.s.f = 1; }); },
    note(ctx) {
      const s = ctx.s;
      if (this.folded(s)) return s.sq ? `Folded: ${s.fc * s.fr} layers. Tap the paper to open it.` : `Folded: ${s.f} layers. Tap the paper to open it.`;
      if (!s.sq && s.p === 1) return 'Flat paper. Drag the grip over to fold it in half.';
      return '';
    },
    answer(ctx, on) {
      const s = ctx.s;
      if (on) { s.pre = { p: s.p, f: s.f, on: s.on, line: s.line, c: s.c, r: s.r, fc: s.fc, fr: s.fr };
        if (s.sq && s.plan && s.plan.length && s.c * s.r === 1) { s.plan.forEach((m, i) => { if (i % 2) s.r = Math.min(MAXC, s.r * m); else s.c = Math.min(MAXC, s.c * m); }); s.fc = s.fr = 1; s.on = '0'.repeat(s.c * s.r); return; } if (!s.sq && s.plan && s.plan.length && s.p === 1) { const p = clamp(s.plan.reduce((a, m) => a * m, 1), 1, MAXP); s.p = p; s.f = 1; s.on = '0'.repeat(p); } else if (s.sq) { s.fc = s.fr = 1; } else s.f = 1; }
      else if (s.pre) { Object.assign(s, s.pre); delete s.pre; }
    },
    summary(ctx) { const s = ctx.s; return s.sq ? { shape: 'square', cols: s.c, rows: s.r, folded: s.fc * s.fr, on: s.on, coloured: Object.keys(s.col).length, ink: s.ink.length } : { shape: 'strip', parts: s.p, folded: s.f, shaded: cnt(s), on: s.on, line: !!s.line, lab: !!s.lab, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    // ------------------------------------------------------------- the model's moves (all inside act)
    fold(ctx, m, dir) {
      const s = ctx.s;
      if (s.sq) {
        const c2 = dir === 'r' ? s.c : s.c * m, r2 = dir === 'r' ? s.r * m : s.r; if (c2 > MAXC || r2 > MAXC) { ctx.toast(`Up to ${MAXC} parts each way`); return false; }
        const a = [...s.on].map(Number), b = [], col = {};
        for (let y = 0; y < r2; y++) for (let x = 0; x < c2; x++) { const ox = dir === 'r' ? x : Math.floor(x / m), oy = dir === 'r' ? Math.floor(y / m) : y, i = oy * s.c + ox; b.push(a[i]); if (s.col['p' + i]) col['p' + (y * c2 + x)] = s.col['p' + i]; }
        ctx._anim = { m, dir, w: L, fc: s.fc, fr: s.fr };
        s.c = c2; s.r = r2; s.on = b.join(''); s.col = col; if (dir === 'r') s.fr *= m; else s.fc *= m; return;
      }
      if (s.p * m > MAXP) { ctx.toast(`Up to ${MAXP} parts`); return false; }
      const col = {}, on = [...s.on].map(x => x.repeat(m)).join('');
      Object.keys(s.col).forEach(id => { const i = +id.slice(1); for (let j = 0; j < m; j++) col['p' + (i * m + j)] = s.col[id]; });
      ctx._anim = { m, f: s.f };
      s.p *= m; s.f *= m; s.on = on; s.col = col;
    },
    open(ctx) {
      const s = ctx.s; if (!this.folded(s)) return false;
      if (s.sq) { s.fc = s.fr = 1; ctx.toast(`${s.c * s.r} equal parts`); return; }
      s.f = 1; ctx.toast(`${s.p} equal parts. Count the creases: ${s.p - 1}.`);
    },
    flat(ctx) { const s = ctx.s; s.col = {}; if (s.sq) { s.c = s.r = 1; s.fc = s.fr = 1; s.on = '0'; } else { s.p = 1; s.f = 1; s.on = '0'; } },
    setParts(ctx, v) {
      const s = ctx.s, c = cnt(s), old = s.p, a = [...s.on];
      s.on = v % old === 0 ? a.map(x => x.repeat(v / old)).join('') : '1'.repeat(Math.min(c, v)) + '0'.repeat(v - Math.min(c, v));
      s.col = {}; s.p = v; s.f = 1; ctx._anim = { fade: true };
    },
    setShade(ctx, v) { const s = ctx.s, a = [...s.on]; let n = cnt(s); for (let i = a.length - 1; i >= 0 && n > v; i--) if (a[i] !== '0') { a[i] = '0'; n--; } for (let i = 0; i < a.length && n < v; i++) if (a[i] === '0') { a[i] = '1'; n++; } s.on = a.join(''); },
    setGrid(ctx, c, r) { const s = ctx.s; s.c = c; s.r = r; s.fc = s.fr = 1; s.on = '0'.repeat(c * r); s.col = {}; ctx._anim = { fade: true }; },
    toggle(ctx, i, bit) { const s = ctx.s, a = [...s.on].map(Number); if (s.sq) a[i] ^= (bit || 1); else a[i] = a[i] ? 0 : 1; if (!a[i]) delete s.col['p' + i]; s.on = a.join(''); },
    line(ctx, i, dir) { const s = ctx.s, a = [...s.on].map(Number), x0 = i % s.c, y0 = Math.floor(i / s.c), bit = dir === 'r' ? 2 : 1, ids = [];
      for (let y = 0; y < s.r; y++) for (let x = 0; x < s.c; x++) if (dir === 'r' ? y === y0 : x === x0) ids.push(y * s.c + x);
      const on = !ids.every(j => a[j] & bit); ids.forEach(j => { a[j] = on ? a[j] | bit : a[j] & ~bit; }); s.on = a.join(''); },
    // ------------------------------------------------------------- picture
    rects(s) {               // the parts as rectangles in drawing units (open paper)
      if (s.sq) { const w = SQ / s.c, h = SQ / s.r, out = []; for (let y = 0; y < s.r; y++) for (let x = 0; x < s.c; x++) out.push([QX + x * w, QY + y * h, w, h]); return out; }
      const w = L / s.p; return Array.from({ length: s.p }, (_, i) => [X0 + i * w, SY, w, SH]);
    },
    geo(s) { return s.sq ? { W: QX + SQ + 120, H: QY + SQ + 110 } : { W: X0 + L + 100, H: s.line && !this.folded(s) ? LY + 120 : SY + SH + 80 }; },
    fillOf(ctx, i, v) { const s = ctx.s; if (s.col['p' + i]) return s.col['p' + i]; return v & 1 ? SW_A : SW_B; },
    draw(ctx) {
      const { s, v } = ctx, { W, H } = this.geo(s), an = RM() ? null : ctx._anim; ctx._anim = null;
      let g = '';
      if (this.folded(s)) {
        const fw = s.sq ? SQ / s.fc : L / s.f, fh = s.sq ? SQ / s.fr : SH, x = s.sq ? QX : X0, y = s.sq ? QY : SY, n = Math.min(6, s.sq ? s.fc * s.fr : s.f);
        g += `<g data-folded="1" class="pf-fold${ctx.sel && ctx.sel.folded ? ' sel' : ''}">`;
        for (let k = n - 1; k >= 0; k--) g += `<rect class="pf-paper${k ? ' under' : ''}" x="${x + k * 5}" y="${y + k * 5}" width="${fw}" height="${fh}" rx="4"/>`;
        g += `<rect class="w2-hit" x="${x - 8}" y="${y - 8}" width="${Math.max(fw + 40, 120)}" height="${fh + 40}" rx="12"/>` +
          `<text class="pc-tm" x="${x + fw / 2}" y="${y + fh + 40}" font-size="24" text-anchor="middle">${s.sq ? s.fc * s.fr : s.f} layers</text></g>`;
        if (an && an.m === 2 && !an.fade) {          // the half that comes over: it flips about the fold line
          const pw = s.sq ? (an.dir === 'r' ? fw : fw * 2) : fw * 2, ph = s.sq && an.dir === 'r' ? fh * 2 : fh, r = an.dir === 'r';
          const ox = r ? x : x + pw / 2, oy = r ? y + ph / 2 : y, w2 = r ? pw : pw / 2, h2 = r ? ph / 2 : ph;
          g += `<g class="pf-flap ${r ? 'v' : 'h'}" style="transform-origin:${r ? x + pw / 2 : x + pw / 2}px ${r ? y + ph / 2 : y + ph / 2}px"><rect class="pf-paper" x="${ox}" y="${oy}" width="${w2}" height="${h2}" rx="4"/></g>`;
        }
      } else {
        const R = this.rects(s), a = [...s.on].map(Number);
        if (s.sq) g += `<rect class="pf-paper" x="${QX}" y="${QY}" width="${SQ}" height="${SQ}" rx="4"/>`;
        else g += `<rect class="pf-paper" x="${X0}" y="${SY}" width="${L}" height="${SH}" rx="4"/>`;
        R.forEach(([x, y, w, h], i) => {
          const on = a[i], sel = ctx.sel && ctx.sel.part === i;
          g += `<g data-part="${i}"${sel ? ' class="sel"' : ''}><rect class="pf-part" x="${x}" y="${y}" width="${w}" height="${h}"/>`;
          if (on & 1 || (on && !s.sq)) g += `<rect class="pf-sh" x="${x + 2}" y="${y + 2}" width="${w - 4}" height="${h - 4}" style="fill:${s.sq ? (s.col['p' + i] || SW_A) : this.fillOf(ctx, i, 1)}"/>`;
          if (s.sq && on & 2) g += `<rect class="pf-sh b" x="${x + 2}" y="${y + 2}" width="${w - 4}" height="${h - 4}" style="fill:${SW_B}"/>`;
          if (sel) g += `<rect class="pf-selr" x="${x + 3}" y="${y + 3}" width="${w - 6}" height="${h - 6}"/>`;
          if (!s.sq && s.lab && s.p > 1 && w >= 56) g += `<g class="pc-onsh">${PC.fracSVG(x + w / 2, y + h / 2, 1, s.p, Math.min(34, w * 0.42))}</g>`;
          g += '</g>';
        });
        if (s.sq) { for (let i = 1; i < s.c; i++) g += `<line class="pf-crease" x1="${QX + i * SQ / s.c}" x2="${QX + i * SQ / s.c}" y1="${QY}" y2="${QY + SQ}"/>`; for (let i = 1; i < s.r; i++) g += `<line class="pf-crease" y1="${QY + i * SQ / s.r}" y2="${QY + i * SQ / s.r}" x1="${QX}" x2="${QX + SQ}"/>`; }
        else for (let i = 1; i < s.p; i++) g += `<line class="pf-crease" x1="${X0 + i * L / s.p}" x2="${X0 + i * L / s.p}" y1="${SY}" y2="${SY + SH}"/>`;
        if (!s.sq && s.line) {
          g += `<g data-line="1"><rect class="w2-hit" x="${X0 - 30}" y="${LY - 40}" width="${L + 60}" height="110" rx="14"/><line class="pf-nl" x1="${X0}" x2="${X0 + L}" y1="${LY}" y2="${LY}"/>`;
          for (let i = 0; i <= s.p; i++) { const x = X0 + i * L / s.p;
            g += `<line class="pf-guide" x1="${x}" x2="${x}" y1="${SY + SH}" y2="${LY}"/><line class="pf-tick" x1="${x}" x2="${x}" y1="${LY - 16}" y2="${LY + 16}"/>`;
            if (i === 0 || i === s.p) g += `<text class="pc-t" x="${x}" y="${LY + 48}" font-size="34" text-anchor="middle" dominant-baseline="middle">${i ? 1 : 0}</text>`;
            else if (s.p <= 16) g += PC.fracSVG(x, LY + 58, i, s.p, s.p > 10 ? 22 : 28); }
          g += '</g>';
        }
        if (an && an.fade) g = `<g class="pf-fade">${g}</g>`;
      }
      // the grips: drag one over to fold (strip: the right edge; square: the right edge and the bottom edge)
      const gp = this.grips(s);
      gp.forEach(([x, y, d]) => { g += `<g data-grip="${d}" class="pf-grip${ctx.sel && ctx.sel.grip === d ? ' sel' : ''}"><circle class="w2-hit" cx="${x}" cy="${y}" r="48"/><circle class="pf-gc" cx="${x}" cy="${y}" r="30"/>` +
        `${d === 'r' ? W2.arrow(x - 4, y + 12, x - 4, y - 13, { bend: -12, head: 13, w: 4, cls: 'pf-garr' }) : W2.arrow(x + 12, y + 4, x - 13, y + 4, { bend: 12, head: 13, w: 4, cls: 'pf-garr' })}</g>`; });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="${s.sq ? 'Paper square' : 'Paper strip'}">${g}</svg>`;
      size(ctx, W, H);
    },
    grips(s) {
      const fd = this.folded(s), fw = s.sq ? SQ / s.fc : L / s.f, fh = s.sq ? SQ / s.fr : SH;
      if (s.sq) return [[QX + (fd ? fw : SQ) + 40, QY + (fd ? fh : SQ) / 2, 'c'], [QX + (fd ? fw : SQ) / 2, QY + (fd ? fh : SQ) + 40 + (fd ? 30 : 0), 'r']];
      return [[X0 + (fd ? fw : L) + 36, SY + SH / 2, 'c']];
    },
    // ------------------------------------------------------------- parts, bubbles
    parts: '[data-part], [data-grip], [data-folded], [data-line]',
    partLabel(ctx, el) { const s = ctx.s; if (el.dataset.grip) return el.dataset.grip === 'r' ? 'The bottom edge: fold the other way' : 'The edge: fold the paper'; if (el.dataset.folded) return 'The folded paper'; if (el.dataset.line) return 'The number line';
      const i = +el.dataset.part; return s.sq ? `Part ${i + 1} of ${s.c * s.r}` : `Part ${i + 1}: 1 ${PC.denWord(s.p)}`; },
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-part]'); return c ? 'p' + c.dataset.part : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { const s = ctx.s, i = +id.slice(1); if (!/^p\d+$/.test(id) || i >= s.on.length) return; const a = [...s.on].map(Number);
      if (c) { s.col[id] = c; if (!a[i]) { a[i] = 1; s.on = a.join(''); } } else { delete s.col[id]; a[i] = 0; s.on = a.join(''); } },
    partActs(ctx, i) {
      const s = ctx.s, a = [...s.on].map(Number); if (i >= a.length || this.folded(s)) return null; ctx.sel = { part: i };
      if (s.sq) return { title: `Part ${i + 1} of ${s.c * s.r}`, acts: [
        { id: 'colsh', ic: 'fill', label: 'Shade this column', hint: 'Shades one way (orange)', pri: true, run: () => this.line(ctx, i, 'c') },
        { id: 'rowsh', ic: 'fill', label: 'Shade this row', hint: 'Shades the other way (blue)', run: () => this.line(ctx, i, 'r') },
        { id: 'shade', ic: 'tap', label: a[i] ? 'Rub out this part' : 'Shade just this part', hint: 'Or drag across parts to shade', run: () => { if (a[i]) { a[i] = 0; s.on = a.join(''); delete s.col['p' + i]; } else this.toggle(ctx, i, 1); } },
        W2.colAct(() => s.col['p' + i] || null, c => this.setCol(ctx, 'p' + i, c), 'Colour this part')] };
      return { title: `1 ${PC.denWord(s.p)} of the strip`, acts: [
        { id: 'shade', ic: 'tap', label: a[i] ? 'Rub out this part' : 'Shade this part', hint: 'Or drag across parts to shade them', pri: true, run: () => this.toggle(ctx, i) },
        W2.colAct(() => s.col['p' + i] || null, c => this.setCol(ctx, 'p' + i, c), 'Shade it in a colour'),
        { id: 'again', ic: 'split', label: 'Fold it in half again', hint: 'Twice as many parts, each half the size', dis: s.p * 2 > MAXP, why: `Up to ${MAXP} parts`, close: true, run: () => this.fold(ctx, 2) },
        { id: 'lab', ic: 'pencil', label: s.lab ? 'Hide the fractions' : 'Write the fractions', hint: 'Names each part', run: () => { s.lab = !s.lab; } }] };
    },
    gripActs(ctx, d) {
      const s = ctx.s, fd = this.folded(s), n = s.sq ? (d === 'r' ? s.r : s.c) : s.p, max = s.sq ? MAXC : MAXP; ctx.sel = { grip: d };
      const way = s.sq ? (d === 'r' ? ' the other way' : ' this way') : '';
      return { title: s.sq ? (d === 'r' ? 'Fold the other way' : 'Fold this way') : fd ? 'The folded edge' : 'The edge of the strip', acts: [
        { id: 'half', ic: 'split', label: 'Fold in half' + way, hint: 'Or drag this edge over to the other edge', pri: true, dis: n * 2 > max, why: `Up to ${max} parts`, run: () => this.fold(ctx, 2, d === 'r' ? 'r' : 'c') },
        { id: 'third', ic: 'split', label: 'Fold in 3' + way, hint: 'Three equal layers', dis: n * 3 > max, why: `Up to ${max} parts`, run: () => this.fold(ctx, 3, d === 'r' ? 'r' : 'c') },
        fd ? { id: 'open', ic: 'eye', label: 'Open it', hint: 'See the creases', close: true, run: () => this.open(ctx) }
          : { id: 'flat', ic: 'reset', label: 'Flat paper again', hint: 'No creases: fold it yourself', dis: (s.sq ? s.c * s.r : s.p) === 1, why: 'The paper is already flat', close: true, run: () => this.flat(ctx) }] };
    },
    foldedActs(ctx) {
      const s = ctx.s; if (!this.folded(s)) return null; ctx.sel = { folded: true };
      return { title: `Folded: ${s.sq ? s.fc * s.fr : s.f} layers`, acts: [
        { id: 'open', ic: 'eye', label: 'Open it', hint: 'See the equal parts and the creases', pri: true, close: true, run: () => this.open(ctx) },
        { id: 'half', ic: 'split', label: 'Fold in half again', hint: 'Or drag the grip over', dis: (s.sq ? s.c : s.p) * 2 > (s.sq ? MAXC : MAXP), why: 'That is as small as it folds', run: () => this.fold(ctx, 2, 'c') },
        { id: 'third', ic: 'split', label: 'Fold in 3 again', hint: 'Three equal layers', dis: (s.sq ? s.c : s.p) * 3 > (s.sq ? MAXC : MAXP), why: 'That is as small as it folds', run: () => this.fold(ctx, 3, 'c') },
        { id: 'flat', ic: 'reset', label: 'Flat paper again', hint: 'Start the folding again', close: true, run: () => this.flat(ctx) }] };
    },
    lineActs(ctx) {
      const s = ctx.s; ctx.sel = null;
      return { title: 'The number line from 0 to 1', acts: [
        { id: 'off', ic: 'minus', label: 'Take the strip off the line', hint: 'Or tap On the line at the top', pri: true, close: true, run: () => { s.line = false; } },
        { id: 'again', ic: 'split', label: 'Fold the strip in half again', hint: 'More marks on the line', dis: s.p * 2 > MAXP, why: `Up to ${MAXP} parts`, close: true, run: () => this.fold(ctx, 2) },
        { id: 'lab', ic: 'pencil', label: s.lab ? 'Hide the fractions on the parts' : 'Write the fractions on the parts', hint: 'The marks keep their numbers', run: () => { s.lab = !s.lab; } }] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const pt_ = el.closest && el.closest('[data-part]'), gr = el.closest && el.closest('[data-grip]'), fo = el.closest && el.closest('[data-folded]'), ln = el.closest && el.closest('[data-line]');
      if (gr) { const d = gr.dataset.grip; ctx.sel = { grip: d }; ctx.draw(); return ctx.bubble(at, () => this.gripActs(ctx, d)); }
      if (fo) { ctx.sel = { folded: true }; ctx.draw(); return ctx.bubble(at, () => this.foldedActs(ctx)); }
      if (pt_) { const i = +pt_.dataset.part; ctx.sel = { part: i }; ctx.draw(); return ctx.bubble(at, () => this.partActs(ctx, i)); }
      if (ln) return ctx.bubble(at, () => this.lineActs(ctx));
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const g = el.closest && el.closest('[data-grip]'); return g ? { grip: g.dataset.grip } : null; },
        over: (ref, p) => { const s = ctx.s, gp = this.grips(s).find(x => x[2] === ref.grip); const far = ref.grip === 'r' ? gp[1] - p[1] : gp[0] - p[0], span = ref.grip === 'r' ? (s.sq ? SQ / s.fr : SH) : (s.sq ? SQ / s.fc : L / s.f);
          return far > span * 0.4 ? { text: 'Let go to fold it in half', go: true } : { text: 'Drag it over to the other edge' }; },
        drop: (ref, p) => { const s = ctx.s, gp = this.grips(s).find(x => x[2] === ref.grip); const far = ref.grip === 'r' ? gp[1] - p[1] : gp[0] - p[0], span = ref.grip === 'r' ? (s.sq ? SQ / s.fr : SH) : (s.sq ? SQ / s.fc : L / s.f);
          if (far > span * 0.4) return ctx.act(() => this.fold(ctx, 2, ref.grip === 'r' ? 'r' : 'c')); ctx.draw(); },
        paint: (g, el, first) => { const pp = el.closest && el.closest('[data-part]'); if (!pp || this.folded(ctx.s)) return; const i = +pp.dataset.part, a = [...ctx.s.on].map(Number);
          if (first) { ctx.save(); g.to = a[i] ? 0 : 1; g.seen = {}; } if (g.seen[i]) return; g.seen[i] = 1;
          if (ctx.s.sq) a[i] = g.to ? a[i] | 1 : 0; else a[i] = g.to; if (!a[i]) delete ctx.s.col['p' + i]; ctx.s.on = a.join(''); ctx.draw(); },
        paintEnd: () => ctx.draw(),
      });
    },
    gripC(ctx, d) { const g = this.grips(ctx.s).find(x => x[2] === (d || 'c')); return P2S(ctx, g[0], g[1]); },
    partC(ctx, i) { const r = this.rects(ctx.s)[clamp(i, 0, (ctx.s.sq ? ctx.s.c * ctx.s.r : ctx.s.p) - 1)]; return P2S(ctx, r[0] + r[2] / 2, r[1] + r[3] / 2); },
    help: [
      { demo: 'drag', say: 'Drag the grip over to the other edge to fold the paper in half.', show: ctx => ({ pts: [def.gripC(ctx), P2S(ctx, ctx.s.sq ? QX + 20 : X0 + 20, ctx.s.sq ? QY + SQ / 2 : SY + SH / 2)] }) },
      { demo: 'tap', say: 'Tap the folded paper and open it. Count the equal parts.', show: ctx => ({ tap: true, pts: [P2S(ctx, ctx.s.sq ? QX + 60 : X0 + 60, ctx.s.sq ? QY + 60 : SY + SH / 2)] }) },
      { demo: 'paint', say: 'Drag across parts to shade them.', show: ctx => ({ pts: [def.partC(ctx, 0), def.partC(ctx, 2)] }) },
      { demo: 'tap', say: 'Tap a part to shade it, colour it or fold again.', show: ctx => ({ tap: true, pts: [def.partC(ctx, 0)] }) },
      { demo: 'field', say: 'Tap the ? to see how much is shaded.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f.big button')] }) },
    ],
    tips: ['Fold in half, then in half again, then open: "How many equal parts? Count the creases." 3 creases make 4 parts.',
      'Fold the quarters in half: 3 quarters becomes 6 eighths. It is the same amount of paper.',
      'On the line: the creases become the marks on a 0 to 1 number line.',
      'Square: shade columns one way and rows the other. The overlap is the product (2 thirds of 4 fifths is 8 fifteenths).',
      'Tap a number in the header to fold straight into that many parts.'],
    coach: [
      { at: ctx => { const p = def.gripC(ctx); return p && { left: p[0] - 34, top: p[1] - 34, right: p[0] + 34, bottom: p[1] + 34, width: 68, height: 68 }; }, say: 'Drag the grip over to fold the paper.', side: 'below' },
      { at: ctx => { const r = def.rects(ctx.s)[0]; return R2S(ctx, r[0], r[1], r[2], r[3]); }, say: 'Tap a part to shade it.', side: 'below' },
      HELPBTN],
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    paperfold: ['📄 Paper folding', c => TK.open('paperfold', c)],
  });
})();
