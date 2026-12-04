/* Kit tool: paperfold (Paper folding: strips and squares). New key (planned in tools_catalog.py, built here).
   Set-up keys: { k: 'paperfold', shape: "strip"|"square", parts, folds: ["half", "third", ...], shade, line, refold, label,
   cols, rows, shadeCols, shadeRows }.
   strip: opens creased into `parts` equal parts with the first `shade` parts shaded (the problem's numbers); `folds` opens flat
   paper and Show answer / Show steps play the folds (["half","half"] -> 4 parts); line: true lays the opened strip on a 0 to 1
   number line (the creases are the marks). square: `folds` opens flat and plays them, one way then the other; cols / rows /
   shadeCols / shadeRows shade columns one way and rows the other, so the overlap is a fraction of a fraction; a square with
   `parts` is folded both ways when it can be (2 = 2 × 1, 4 = 2 × 2, 6 = 3 × 2, 8 = 4 × 2, 9 = 3 × 3, 16 = 4 × 4; otherwise
   `parts` columns). Folding is exact: parts are always equal.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap the grip (the round handle at the paper's edge) = fold in
   half that way (or drag it over to the other edge); tap the folded paper = open it; tap a part = shade it (tap again: rub
   it out; a square shades its column, or its row / one part as the gear says); drag across parts to shade them. Under the
   picture: Equal parts − / + (a square: Columns − / + and Rows − / +) and Fold in half / Open it. Behind the gear: Fold in 3
   (a square: also Fold in half the other way, and A tap shades A column | A row | One part), On the line and Fractions on
   the parts (a strip), Clear the shading, Flat paper. Show steps: each fold, open it, then how much is shaded. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, PC = window.AwsajPC; if (!TK || !W1 || !W2 || !PC) return;
  const { clamp, int, NS, P2S, R2S, elC, HELPBTN, size, fracHTML, COLORS } = TK.util;
  // drawing units: the strip (X0, SY, L × SH), its number line (LY), the square (QX, QY, SQ); the grips sit GP past an edge
  const X0 = 24, L = 1000, SY = 20, SQ = 500, QX = 16, QY = 16, GP = 44, MAXP = 30, MAXC = 12;
  const SW_A = '#f6c17a', SW_B = '#9ecbe8';
  const RM = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  const SQP = { 2: [2, 1], 4: [2, 2], 6: [3, 2], 8: [4, 2], 9: [3, 3], 12: [4, 3], 16: [4, 4] };
  const FOLDM = f => { const t = String(f).toLowerCase(); return /half|^2$/.test(t) ? 2 : /third|^3$/.test(t) ? 3 : /quarter|^4$/.test(t) ? 4 : /fifth|^5$/.test(t) ? 5 : int(t, 2); };
  // the strip's height grows to its room's shape (Tim, 4 Dec: the picture fills the tool area): kept on the state out of
  // its JSON (s._sh, not enumerable), 340 until the room is known; the number line sits LY under the strip
  const SHf = s => s._sh || 340, LYf = s => SY + SHf(s) + 130;
  let sqNow = false;      // the drawn paper is a square: no room fit (the frame may put the controls beside it)
  const gcd = (a, b) => b ? gcd(b, a % b) : a;
  const cnt = s => [...s.on].filter(x => x !== '0').length;
  const FW = m => m === 2 ? 'half' : m === 3 ? '3' : String(m);
  // a number of parts as folds (2s, 3s, 5s), or null
  const factor = n => { const out = []; for (const m of [2, 3, 5]) while (n > 1 && n % m === 0) { out.push(m); n /= m; } return n === 1 && out.length ? out : null; };
  const def = {
    key: 'paperfold', title: 'Paper folding', icon: '📄', place: 'tab', kit: 'Fractions', headH: 0, winId: 'p-paperfold',
    // a strip is a wide model: the controls go under it and it is laid out for its room; a square keeps a square fit
    ctrlAt: ctx => ctx.s.sq ? undefined : 'under',
    get fluid() { return sqNow ? undefined : 'both'; },
    // the strip as tall as the room's shape allows (the picture keeps L wide)
    fitRoom(ctx) {
      const s = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
      const set = v => Object.defineProperty(s, '_sh', { value: v, writable: true, configurable: true, enumerable: false });
      if (s.sq || !(rm.w > 40 && rm.h > 40)) return set(340);
      const W = X0 + L + GP + 40, extra = s.line && !this.folded(s) ? SY + 130 + 112 : SY + 34;
      set(Math.round(clamp(W * rm.h / rm.w - extra, 200, 760)));
    },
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
        return { sq: true, c, r, fc: 1, fr: 1, on: a.join(''), lab: false, plan, tap: 'c', rev: {} };
      }
      const p = plan.length ? 1 : clamp(int(cfg.parts, cfg.den != null ? int(cfg.den, 2) : 2), 1, MAXP), sh = clamp(int(cfg.shade, 0), 0, p);
      return { sq: false, p, f: 1, on: '1'.repeat(sh) + '0'.repeat(p - sh), line: cfg.line === true, lab: true, plan, rev: {} };
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; const n = s.sq ? s.c * s.r : s.p; if (typeof s.on !== 'string' || s.on.length !== n) s.on = '0'.repeat(n); },
    folded: s => s.sq ? s.fc * s.fr > 1 : s.f > 1,
    // the parts' count is a stepper under the picture: the readings are how much is shaded (a "?" until shown)
    read(ctx) {
      const s = ctx.s;
      if (s.sq) {
        const n = s.c * s.r, a = [...s.on].map(Number), A = a.filter(x => x & 1).length, B = a.filter(x => x & 2).length, Bo = a.filter(x => x === 3).length;
        const fr = (k, d) => { const g = gcd(k, d) || 1; return [k / g, d / g]; };
        const [an, ad] = fr(A, n), out = [{ k: 'a', label: B ? 'One way' : 'Shaded', val: `${an} out of ${ad}`, html: fracHTML(an, ad), big: !B }];
        if (B) { const [bn, bd] = fr(B, n); out.push({ k: 'b', label: 'Other way', val: `${bn} out of ${bd}`, html: fracHTML(bn, bd) }); out.push({ k: 'both', label: 'Both', val: `${Bo} out of ${n}`, html: fracHTML(Bo, n) }); }
        return out;
      }
      const c = cnt(s);
      return [{ k: 'f', label: 'Shaded', val: PC.fracWords(c, s.p), html: fracHTML(c, s.p), big: true }];
    },
    controls(ctx) {
      const s = ctx.s, fd = this.folded(s), out = [];
      if (s.sq) out.push(
        { t: 'step', k: 'c', label: 'Columns', val: s.c, min: 1, max: MAXC, inc: () => this.setGrid(ctx, s.c + 1, s.r), dec: () => this.setGrid(ctx, s.c - 1, s.r) },
        { t: 'step', k: 'r', label: 'Rows', val: s.r, min: 1, max: MAXC, inc: () => this.setGrid(ctx, s.c, s.r + 1), dec: () => this.setGrid(ctx, s.c, s.r - 1) });
      else out.push({ t: 'step', k: 'p', label: 'Equal parts', val: s.p, min: 1, max: MAXP, inc: () => this.setParts(ctx, s.p + 1), dec: () => this.setParts(ctx, s.p - 1) });
      const n = s.sq ? s.c : s.p, max = s.sq ? MAXC : MAXP;
      out.push(fd ? { t: 'btn', k: 'fold', label: 'Open it', ic: 'eye', pri: true, run: () => this.open(ctx) }
        : { t: 'btn', k: 'fold', label: 'Fold in half', ic: 'split', pri: true, dis: n * 2 > max, why: `Up to ${max} parts`, run: () => this.fold(ctx, 2, 'c') });
      if (s.sq) out.push(
        { t: 'btn', k: 'half2', label: 'Fold in half the other way', ic: 'split', opt: true, dis: s.r * 2 > MAXC, why: `Up to ${MAXC} parts`, run: () => this.fold(ctx, 2, 'r') },
        { t: 'btn', k: 'third', label: 'Fold in 3', ic: 'split', opt: true, dis: s.c * 3 > MAXC, why: `Up to ${MAXC} parts`, run: () => this.fold(ctx, 3, 'c') },
        { t: 'btn', k: 'third2', label: 'Fold in 3 the other way', ic: 'split', opt: true, dis: s.r * 3 > MAXC, why: `Up to ${MAXC} parts`, run: () => this.fold(ctx, 3, 'r') },
        { t: 'seg', k: 'tap', label: 'A tap shades', val: s.tap || 'c', opt: true, opts: [['c', 'A column'], ['r', 'A row'], ['p', 'One part']], pick: v => { s.tap = v; } });
      else out.push(
        { t: 'btn', k: 'third', label: 'Fold in 3', ic: 'split', opt: true, dis: s.p * 3 > MAXP, why: `Up to ${MAXP} parts`, run: () => this.fold(ctx, 3, 'c') },
        { t: 'btn', k: 'line', label: 'On the line', ic: 'jump', opt: true, on: !!s.line, run: () => { s.line = !s.line; if (s.line && s.f > 1) s.f = 1; } },
        { t: 'btn', k: 'lab', label: 'Fractions on the parts', ic: 'pencil', opt: true, on: !!s.lab, run: () => { s.lab = !s.lab; } });
      out.push(
        { t: 'btn', k: 'clear', label: 'Clear the shading', ic: 'trash', opt: true, dis: !/[1-3]/.test(s.on), why: 'Nothing is shaded', run: () => { s.on = '0'.repeat(s.on.length); s.col = {}; } },
        { t: 'btn', k: 'flat', label: 'Flat paper', ic: 'reset', opt: true, dis: (s.sq ? s.c * s.r : s.p) === 1, why: 'The paper is already flat', run: () => this.flat(ctx) });
      return out;
    },
    // what the model shows (tools_touch_test): the parts' count (steppers), the fractions written on it, the layers, a revealed "?"
    shows(ctx) {
      const s = ctx.s, out = [], fd = this.folded(s);
      if (s.sq) {
        out.push(String(s.c), String(s.r)); if (fd) out.push(String(s.fc * s.fr));
        this.read(ctx).forEach(it => { if (ctx.shown(it.k)) out.push(it.val.replace(' out of ', '/')); });
        return out;
      }
      out.push(String(s.p)); if (fd) out.push(String(s.f));
      if (!fd && s.lab && s.p > 1 && L / s.p >= 56) out.push(`1/${s.p}`);
      if (!fd && s.line) { out.push('0', '1'); if (s.p <= 16) for (let i = 1; i < s.p; i++) out.push(`${i}/${s.p}`); }
      if (ctx.shown('f')) out.push(`${cnt(s)}/${s.p}`);
      return out;
    },
    // a number of parts that is the problem's answer: the paper opens flat and its folds play on Show answer / Show steps
    hideAnswer(cfg, A) {
      const n = int(cfg.parts, NaN), f = Number.isFinite(n) && !Array.isArray(cfg.folds) && !int(cfg.shade, 0) && A.hit(n) ? factor(n) : null;
      if (f) { cfg.folds = f.map(m => m === 2 ? 'half' : m === 3 ? 'third' : 'fifth'); delete cfg.parts; }
      return cfg;
    },
    // Show steps: the folds (a set-up with folds), open it, then the shaded parts one at a time (a strip), each lit, with
    // the fraction so far; a square: its parts, then each way's shading
    steps(ctx) {
      const s = ctx.s, out = [], all = '[data-part]', on = bit => [...s.on].map((x, i) => (+x & bit) === bit ? `[data-part="${i}"]` : null).filter(Boolean);
      const plan = s.plan && s.plan.length && (s.sq ? s.c * s.r === 1 : s.p === 1) ? s.plan : null;
      if (plan) {
        plan.forEach((m, i) => out.push({ say: s.sq ? `Fold it in ${FW(m)}${i % 2 ? ' the other way' : ''}` : `Fold it in ${FW(m)}${i ? ' again' : ''}`, hi: '[data-folded]', run: S => {
          if (S.sq) { if (i % 2) { S.r = Math.min(MAXC, S.r * m); S.fr *= m; } else { S.c = Math.min(MAXC, S.c * m); S.fc *= m; } S.on = '0'.repeat(S.c * S.r); }
          else { S.p = Math.min(MAXP, S.p * m); S.f *= m; S.on = '0'.repeat(S.p); } } }));
        const n = plan.reduce((a, m) => a * m, 1);
        out.push({ say: `Open it: ${n} equal parts${s.sq ? '' : `, ${n - 1} creases`}`, hi: all, run: S => { S.f = 1; S.fc = S.fr = 1; } });
        return out;
      }
      if (s.sq) {
        const n = s.c * s.r, a = [...s.on].map(Number), A = a.filter(x => x & 1).length, B = a.filter(x => x & 2).length, Bo = a.filter(x => x === 3).length;
        out.push({ say: `${this.folded(s) ? 'Open it' : 'Count the parts'}: ${s.c} × ${s.r} = ${n} equal parts`, hi: all, run: S => { S.fc = S.fr = 1; } });
        out.push({ say: `${A} of the ${n} parts are shaded${B ? ' one way' : ''}: ${A}/${n}`, hi: on(1), run: S => { S.rev.a = true; } });
        if (B) out.push({ say: `${B} of the ${n} parts are shaded the other way: ${B}/${n}`, hi: on(2), run: S => { S.rev.b = true; } }, { say: `${Bo} of the ${n} parts are shaded both ways: ${Bo}/${n}`, hi: on(3), run: S => { S.rev.both = true; } });
        return out;
      }
      const c = cnt(s), p = s.p, ids = [...s.on].map((x, i) => x !== '0' ? i : -1).filter(i => i >= 0);
      if (this.folded(s) || !c) out.push({ say: `${this.folded(s) ? 'Open it' : 'Count the parts'}: ${p} equal parts, ${p - 1} crease${p === 2 ? '' : 's'}`, hi: all, run: S => { S.f = 1; } });
      const per = Math.max(1, Math.ceil(c / 10));
      for (let k = 0; k < c; k += per) {
        const e = Math.min(c, k + per), m = e - k, last = e === c;
        const nm = m === 1 ? `Part ${ids[k] + 1}` : `Parts ${ids[k] + 1} to ${ids[e - 1] + 1}`;
        let say = k ? `${nm}: ${m}/${p}. ${k}/${p} + ${m}/${p} = ${e}/${p}` : `${nm}: ${m}/${p}`;
        if (last) say += `. ${c} of the ${p} parts are shaded: ${PC.fracWords(c, p)}`;
        out.push({ say, hi: ids.slice(k, e).map(i => `[data-part="${i}"]`), run: last ? S => { S.f = 1; S.rev.f = true; } : S => { S.f = 1; } });
      }
      if (!c) out.push({ say: `0 of the ${p} parts are shaded`, run: S => { S.rev.f = true; } });
      return out;
    },
    note(ctx) {
      const s = ctx.s;
      if (this.folded(s)) return `Folded: ${s.sq ? s.fc * s.fr : s.f} layers. Tap the paper to open it.`;
      if (!s.sq && s.p === 1) return 'Flat paper. Tap the grip to fold it in half.';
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
      if (v < 1 || v > MAXP) { ctx.toast(v < 1 ? 'The paper is already flat' : `Up to ${MAXP} parts`); return false; }
      const s = ctx.s, c = cnt(s), old = s.p, a = [...s.on];
      s.on = v % old === 0 ? a.map(x => x.repeat(v / old)).join('') : '1'.repeat(Math.min(c, v)) + '0'.repeat(v - Math.min(c, v));
      s.col = {}; s.p = v; s.f = 1; ctx._anim = { fade: true };
    },
    setShade(ctx, v) { const s = ctx.s, a = [...s.on]; let n = cnt(s); for (let i = a.length - 1; i >= 0 && n > v; i--) if (a[i] !== '0') { a[i] = '0'; n--; } for (let i = 0; i < a.length && n < v; i++) if (a[i] === '0') { a[i] = '1'; n++; } s.on = a.join(''); },
    // more or fewer columns / rows: the parts that stay keep their shading and colour
    setGrid(ctx, c, r) {
      if (c < 1 || r < 1 || c > MAXC || r > MAXC) { ctx.toast(c < 1 || r < 1 ? 'At least 1 each way' : `Up to ${MAXC} parts each way`); return false; }
      const s = ctx.s, a = [...s.on], b = [], col = {};
      for (let y = 0; y < r; y++) for (let x = 0; x < c; x++) { const i = y * s.c + x, k = y * c + x; b.push(x < s.c && y < s.r ? a[i] : '0'); if (x < s.c && y < s.r && s.col['p' + i]) col['p' + k] = s.col['p' + i]; }
      s.c = c; s.r = r; s.fc = s.fr = 1; s.on = b.join(''); s.col = col; ctx._anim = { fade: true };
    },
    toggle(ctx, i, bit) { const s = ctx.s, a = [...s.on].map(Number); if (s.sq) a[i] ^= (bit || 1); else a[i] = a[i] ? 0 : 1; if (!a[i]) delete s.col['p' + i]; s.on = a.join(''); },
    line(ctx, i, dir) { const s = ctx.s, a = [...s.on].map(Number), x0 = i % s.c, y0 = Math.floor(i / s.c), bit = dir === 'r' ? 2 : 1, ids = [];
      for (let y = 0; y < s.r; y++) for (let x = 0; x < s.c; x++) if (dir === 'r' ? y === y0 : x === x0) ids.push(y * s.c + x);
      const on = !ids.every(j => a[j] & bit); ids.forEach(j => { a[j] = on ? a[j] | bit : a[j] & ~bit; }); s.on = a.join(''); },
    // ------------------------------------------------------------- picture
    rects(s) {               // the parts as rectangles in drawing units (open paper)
      if (s.sq) { const w = SQ / s.c, h = SQ / s.r, out = []; for (let y = 0; y < s.r; y++) for (let x = 0; x < s.c; x++) out.push([QX + x * w, QY + y * h, w, h]); return out; }
      const w = L / s.p; return Array.from({ length: s.p }, (_, i) => [X0 + i * w, SY, w, SHf(s)]);
    },
    // tight around the paper (and its grips): the picture fills the tool
    geo(s) { return s.sq ? { W: QX + SQ + GP + 40, H: QY + SQ + GP + 40 } : { W: X0 + L + GP + 40, H: s.line && !this.folded(s) ? LYf(s) + 112 : SY + SHf(s) + 34 }; },
    fillOf(ctx, i, v) { const s = ctx.s; if (s.col['p' + i]) return s.col['p' + i]; return v & 1 ? SW_A : SW_B; },
    draw(ctx) {
      sqNow = !!ctx.s.sq; this.fitRoom(ctx);
      const { s, v } = ctx, { W, H } = this.geo(s), an = RM() ? null : ctx._anim; ctx._anim = null;
      let g = '';
      if (this.folded(s)) {
        const fw = s.sq ? SQ / s.fc : L / s.f, fh = s.sq ? SQ / s.fr : SHf(s), x = s.sq ? QX : X0, y = s.sq ? QY : SY, n = Math.min(6, s.sq ? s.fc * s.fr : s.f);
        g += `<g data-folded="1" class="pf-fold${ctx.sel && ctx.sel.folded ? ' sel' : ''}">`;
        for (let k = n - 1; k >= 0; k--) g += `<rect class="pf-paper${k ? ' under' : ''}" x="${x + k * 5}" y="${y + k * 5}" width="${fw}" height="${fh}" rx="4"/>`;
        g += `<rect class="w2-hit" x="${x - 8}" y="${y - 8}" width="${Math.max(fw + 40, 120)}" height="${fh + 40}" rx="12"/>` +
          `<text class="pc-tm" x="${x + fw / 2}" y="${y + fh / 2}" font-size="${clamp(Math.min(fw / 4.6, fh / 3), 18, 48)}" text-anchor="middle" dominant-baseline="middle" pointer-events="none">${s.sq ? s.fc * s.fr : s.f} layers</text></g>`;
        if (an && an.m === 2 && !an.fade) {          // the half that comes over: it flips about the fold line
          const pw = s.sq ? (an.dir === 'r' ? fw : fw * 2) : fw * 2, ph = s.sq && an.dir === 'r' ? fh * 2 : fh, r = an.dir === 'r';
          const ox = r ? x : x + pw / 2, oy = r ? y + ph / 2 : y, w2 = r ? pw : pw / 2, h2 = r ? ph / 2 : ph;
          g += `<g class="pf-flap ${r ? 'v' : 'h'}" style="transform-origin:${r ? x + pw / 2 : x + pw / 2}px ${r ? y + ph / 2 : y + ph / 2}px"><rect class="pf-paper" x="${ox}" y="${oy}" width="${w2}" height="${h2}" rx="4"/></g>`;
        }
      } else {
        const R = this.rects(s), a = [...s.on].map(Number);
        if (s.sq) g += `<rect class="pf-paper" x="${QX}" y="${QY}" width="${SQ}" height="${SQ}" rx="4"/>`;
        else g += `<rect class="pf-paper" x="${X0}" y="${SY}" width="${L}" height="${SHf(s)}" rx="4"/>`;
        R.forEach(([x, y, w, h], i) => {
          const on = a[i], sel = ctx.sel && ctx.sel.part === i;
          g += `<g data-part="${i}"${sel ? ' class="sel"' : ''}><rect class="pf-part" x="${x}" y="${y}" width="${w}" height="${h}"/>`;
          if (on & 1 || (on && !s.sq)) g += `<rect class="pf-sh" x="${x + 2}" y="${y + 2}" width="${w - 4}" height="${h - 4}" style="fill:${s.sq ? (s.col['p' + i] || SW_A) : this.fillOf(ctx, i, 1)}"/>`;
          if (s.sq && on & 2) g += `<rect class="pf-sh b" x="${x + 2}" y="${y + 2}" width="${w - 4}" height="${h - 4}" style="fill:${SW_B}"/>`;
          if (sel) g += `<rect class="pf-selr" x="${x + 3}" y="${y + 3}" width="${w - 6}" height="${h - 6}"/>`;
          if (!s.sq && s.lab && s.p > 1 && w >= 56) g += `<g class="pc-onsh">${PC.fracSVG(x + w / 2, y + h / 2, 1, s.p, Math.min(Math.max(48, h * 0.15), w * 0.42, 80))}</g>`;
          g += '</g>';
        });
        if (s.sq) { for (let i = 1; i < s.c; i++) g += `<line class="pf-crease" x1="${QX + i * SQ / s.c}" x2="${QX + i * SQ / s.c}" y1="${QY}" y2="${QY + SQ}"/>`; for (let i = 1; i < s.r; i++) g += `<line class="pf-crease" y1="${QY + i * SQ / s.r}" y2="${QY + i * SQ / s.r}" x1="${QX}" x2="${QX + SQ}"/>`; }
        else for (let i = 1; i < s.p; i++) g += `<line class="pf-crease" x1="${X0 + i * L / s.p}" x2="${X0 + i * L / s.p}" y1="${SY}" y2="${SY + SHf(s)}"/>`;
        if (!s.sq && s.line) {
          const LY = LYf(s);
          g += `<g data-line="1"><rect class="w2-hit" x="${X0 - 30}" y="${LY - 40}" width="${L + 60}" height="110" rx="14"/><line class="pf-nl" x1="${X0}" x2="${X0 + L}" y1="${LY}" y2="${LY}"/>`;
          for (let i = 0; i <= s.p; i++) { const x = X0 + i * L / s.p;
            g += `<line class="pf-guide" x1="${x}" x2="${x}" y1="${SY + SHf(s)}" y2="${LY}"/><line class="pf-tick" x1="${x}" x2="${x}" y1="${LY - 16}" y2="${LY + 16}"/>`;
            if (i === 0 || i === s.p) g += `<text class="pc-t" x="${x}" y="${LY + 48}" font-size="40" text-anchor="middle" dominant-baseline="middle">${i ? 1 : 0}</text>`;
            else if (s.p <= 16) g += PC.fracSVG(x, LY + 60, i, s.p, s.p > 10 ? 24 : 32); }
          g += '</g>';
        }
        if (an && an.fade) g = `<g class="pf-fade">${g}</g>`;
      }
      // the grips: drag one over to fold (strip: the right edge; square: the right edge and the bottom edge)
      const gp = this.grips(s);
      gp.forEach(([x, y, d]) => { g += `<g data-grip="${d}" class="pf-grip${ctx.sel && ctx.sel.grip === d ? ' sel' : ''}"><circle class="w2-hit" cx="${x}" cy="${y}" r="${GP + 4}"/><circle class="pf-gc" cx="${x}" cy="${y}" r="32"/>` +
        `${d === 'r' ? W2.arrow(x - 4, y + 12, x - 4, y - 13, { bend: -12, head: 13, w: 4, cls: 'pf-garr' }) : W2.arrow(x + 12, y + 4, x - 13, y + 4, { bend: 12, head: 13, w: 4, cls: 'pf-garr' })}</g>`; });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="${s.sq ? 'Paper square' : 'Paper strip'}">${g}</svg>`;
      size(ctx, W, H);
    },
    grips(s) {
      const fd = this.folded(s), fw = s.sq ? SQ / s.fc : L / s.f, fh = s.sq ? SQ / s.fr : SHf(s);
      if (s.sq) return [[QX + (fd ? fw : SQ) + GP, QY + (fd ? fh : SQ) / 2, 'c'], [QX + (fd ? fw : SQ) / 2, QY + (fd ? fh : SQ) + GP, 'r']];
      return [[X0 + (fd ? fw : L) + GP, SY + SHf(s) / 2, 'c']];
    },
    // ------------------------------------------------------------- parts
    parts: '[data-part], [data-grip], [data-folded], [data-line]',
    partLabel(ctx, el) { const s = ctx.s; if (el.dataset.grip) return el.dataset.grip === 'r' ? 'The bottom edge: fold the other way' : 'The edge: fold the paper'; if (el.dataset.folded) return 'The folded paper'; if (el.dataset.line) return 'The number line';
      const i = +el.dataset.part; return s.sq ? `Part ${i + 1} of ${s.c * s.r}` : `Part ${i + 1}: 1 ${PC.denWord(s.p)}`; },
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-part]'); return c ? 'p' + c.dataset.part : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { const s = ctx.s, i = +id.slice(1); if (!/^p\d+$/.test(id) || i >= s.on.length) return; const a = [...s.on].map(Number);
      if (c) { s.col[id] = c; if (!a[i]) { a[i] = 1; s.on = a.join(''); } } else { delete s.col[id]; a[i] = 0; s.on = a.join(''); } },
    // a tap acts at once (no pop-up): the grip folds the paper in half that way, the folded paper opens, a part is shaded
    // (tap again: rubbed out; a square shades the part's column, its row or the one part, as the gear says)
    tap(ctx, el) {
      TK.closePops(); ctx.sel = null; const s = ctx.s;
      const pt_ = el.closest && el.closest('[data-part]'), gr = el.closest && el.closest('[data-grip]'), fo = el.closest && el.closest('[data-folded]');
      if (gr) { const d = gr.dataset.grip === 'r' ? 'r' : 'c'; return ctx.act(() => this.fold(ctx, 2, d)); }
      if (fo) return ctx.act(() => this.open(ctx));
      if (pt_ && !this.folded(s)) {
        const i = +pt_.dataset.part; if (i >= s.on.length) return;
        if (!s.sq) return ctx.act(() => this.toggle(ctx, i));
        const t = s.tap || 'c';
        return ctx.act(() => t === 'p' ? this.toggle(ctx, i, 1) : this.line(ctx, i, t));
      }
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const g = el.closest && el.closest('[data-grip]'); return g ? { grip: g.dataset.grip } : null; },
        over: (ref, p) => { const s = ctx.s, gp = this.grips(s).find(x => x[2] === ref.grip); const far = ref.grip === 'r' ? gp[1] - p[1] : gp[0] - p[0], span = ref.grip === 'r' ? (s.sq ? SQ / s.fr : SHf(s)) : (s.sq ? SQ / s.fc : L / s.f);
          return far > span * 0.4 ? { text: 'Let go to fold it in half', go: true } : { text: 'Drag it over to the other edge' }; },
        drop: (ref, p) => { const s = ctx.s, gp = this.grips(s).find(x => x[2] === ref.grip); const far = ref.grip === 'r' ? gp[1] - p[1] : gp[0] - p[0], span = ref.grip === 'r' ? (s.sq ? SQ / s.fr : SHf(s)) : (s.sq ? SQ / s.fc : L / s.f);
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
      { demo: 'tap', say: 'Tap the round grip to fold the paper in half. Or drag it over to the other edge.', show: ctx => ({ tap: true, pts: [def.gripC(ctx)] }) },
      { demo: 'tap', say: 'Tap the folded paper to open it. Count the equal parts.', show: ctx => ({ tap: true, pts: [P2S(ctx, ctx.s.sq ? QX + 60 : X0 + 60, ctx.s.sq ? QY + 60 : SY + SHf(ctx.s) / 2)] }) },
      { demo: 'tap', say: 'Tap a part to shade it. Tap it again to rub it out.', show: ctx => ({ tap: true, pts: [def.partC(ctx, 0)] }) },
      { demo: 'paint', say: 'Drag across parts to shade them.', show: ctx => ({ pts: [def.partC(ctx, 0), def.partC(ctx, 2)] }) },
      { demo: 'step', say: 'Use − and + under the picture to fold into more or fewer equal parts.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="p"][data-cd="1"]') || elC(ctx, '[data-cc="c"][data-cd="1"]')] }) },
      { demo: 'field', say: 'Tap the ? to see how much is shaded.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Fold in half, then in half again, then open: "How many equal parts? Count the creases." 3 creases make 4 parts.',
      'Fold the quarters in half: 3 quarters becomes 6 eighths. It is the same amount of paper.',
      'On the line (in the gear): the creases become the marks on a 0 to 1 number line.',
      'Square: shade columns one way and rows the other (A tap shades, in the gear). The overlap is the product (2 thirds of 4 fifths is 8 fifteenths).',
      'Equal parts − / + folds the strip straight into that many parts.'],
    coach: [
      { at: ctx => { const p = def.gripC(ctx); return p && { left: p[0] - 34, top: p[1] - 34, right: p[0] + 34, bottom: p[1] + 34, width: 68, height: 68 }; }, say: 'Tap the grip to fold the paper in half.', side: 'below' },
      { at: ctx => { const r = def.rects(ctx.s)[0]; return R2S(ctx, r[0], r[1], r[2], r[3]); }, say: 'Tap a part to shade it.', side: 'below' },
      HELPBTN],
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    paperfold: ['📄 Paper folding', c => TK.open('paperfold', c)],
  });
})();
