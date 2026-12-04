/* Tool looks: the three real tools as plain models + drawings, shared by options W, X, Y and Z.
   Each option only decides the window, the controls and the gestures. */
(function () {
  'use strict';
  const TL = window.TL = {};
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const fmt = n => Number(n).toLocaleString('en-US');
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  Object.assign(TL, { esc, fmt, clamp });
  const T = (x, y, s, size, cls = 't-ink', anchor = 'middle', weight = 700) =>
    `<text x="${x}" y="${y}" font-size="${size}" text-anchor="${anchor}" font-weight="${weight}" dominant-baseline="middle" class="${cls}">${esc(s)}</text>`;
  TL.T = T;
  TL.fracHTML = (n, d) => `<span class="fr"><span>${n}</span><span>${d}</span></span>`;
  TL.shown = (s, k) => !!(s.all || s.rev[k]);
  // a readout value: the number (or fraction) when shown, else null
  TL.valHTML = it => it.frac ? TL.fracHTML(it.frac[0], it.frac[1]) : esc(it.val);
  TL.anyHidden = (s, items) => items.some(it => !TL.shown(s, it.k));

  /* ---------- icons (inline SVG, currentColor) ---------- */
  const P = {
    chat: '<path d="M4 5h16v11H9l-5 4z"/>',
    dock: '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M14 4v16"/>',
    undock: '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18"/>',
    close: '<path d="M6 6l12 12M18 6L6 18"/>',
    eye: '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    eyeoff: '<path d="M3 3l18 18M10.6 5.1A10 10 0 0 1 12 5c6 0 10 7 10 7a17 17 0 0 1-3.2 4M6.6 6.6C3.8 8.4 2 12 2 12s4 7 10 7c1.6 0 3-.4 4.3-1"/>',
    plus: '<path d="M12 5v14M5 12h14"/>', minus: '<path d="M5 12h14"/>',
    undo: '<path d="M9 14L4 9l5-5"/><path d="M4 9h10a6 6 0 0 1 0 12h-3"/>',
    reset: '<path d="M4 4v6h6"/><path d="M20 12a8 8 0 1 1-2.3-5.7L20 8"/>',
    make: '<path d="M7 3v13M10 3v13M13 3v13M16 3v13"/><path d="M5 10h13"/><path d="M12 22v-3"/>',
    brk: '<path d="M5 3v8M9 3v8M15 13v8M19 13v8"/><path d="M3 7h8M13 17h8"/>',
    split: '<rect x="3" y="3" width="18" height="18" rx="1"/><path d="M9 3v18M15 3v18M3 9h18M3 15h18"/>',
    join: '<rect x="3" y="3" width="18" height="18" rx="1"/><path d="M9 3v18M15 3v18"/>',
    jump: '<path d="M3 18c3-10 15-10 18 0"/><path d="M17 14l4 4-5 1"/>',
    jumpb: '<path d="M21 18C18 8 6 8 3 18"/><path d="M7 14l-4 4 5 1"/>',
    next: '<path d="M5 12h12M13 6l6 6-6 6"/>',
    sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    moon: '<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>',
    tap: '<path d="M9 11V5a2 2 0 0 1 4 0v6"/><path d="M13 9a2 2 0 0 1 4 0v2a2 2 0 0 1 4 0v3a7 7 0 0 1-7 7h-1a6 6 0 0 1-5-3l-3-5a2 2 0 0 1 3-2l2 2"/>',
    lasso: '<ellipse cx="12" cy="9" rx="9" ry="6" stroke-dasharray="3 3"/><path d="M8 15c-1 3 1 6 4 6"/>',
    drag: '<path d="M12 3v18M3 12h18M12 3l-3 3M12 3l3 3M12 21l-3-3M12 21l3-3M3 12l3-3M3 12l3 3M21 12l-3-3M21 12l-3 3"/>',
    pencil: '<path d="M4 20l4-1 11-11-3-3L5 16z"/><path d="M14 6l3 3"/>',
    mark: '<path d="M12 3l7 9h-14z"/><path d="M12 12v9"/>',
    clear: '<path d="M4 20h16"/><path d="M7 16l9-9 4 4-7 7H8z"/>',
  };
  TL.icon = (n, cls = '') => `<svg class="ic ${cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${P[n] || ''}</svg>`;

  /* ---------- theme ---------- */
  const qs = new URLSearchParams(location.search);
  TL.qs = qs;
  TL.theme = {
    get() { return document.documentElement.dataset.theme || 'light'; },
    set(t) {
      document.documentElement.dataset.theme = t;
      try { localStorage.setItem('tl-theme', t); } catch (e) { /* private mode */ }
      document.querySelectorAll('[data-theme-btn]').forEach(b => { b.innerHTML = TL.icon(t === 'dark' ? 'sun' : 'moon'); b.title = t === 'dark' ? 'Light theme' : 'Dark theme'; });
    },
    toggle() { TL.theme.set(TL.theme.get() === 'dark' ? 'light' : 'dark'); },
  };
  (function initTheme() {
    let t = qs.get('theme');
    if (!t) { try { t = localStorage.getItem('tl-theme'); } catch (e) { t = null; } }
    if (!t) t = matchMedia && matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    document.documentElement.dataset.theme = t;
  })();
  window.addEventListener('message', e => { if (e.data && e.data.tlTheme) TL.theme.set(e.data.tlTheme); });

  /* ---------- pointer helpers ---------- */
  TL.svgPt = (svg, e) => { const p = svg.createSVGPoint(); p.x = e.clientX; p.y = e.clientY; const q = p.matrixTransform(svg.getScreenCTM().inverse()); return [q.x, q.y]; };
  TL.hitAt = (x, y, sel) => { const el = document.elementFromPoint(x, y); return el && el.closest ? el.closest(sel) : null; };

  /* ---------- 1. Hundreds, tens and ones bundles ---------- */
  const B = TL.B = {
    LIM: { h: 9, t: 30, o: 40 },
    NAME: { h: 'hundred', t: 'ten', o: 'one' },
    init(n) { const s = { h: 2, t: 6, o: 10, rev: {}, all: false }; if (n != null) B.setNum(s, n); s.start = { h: s.h, t: s.t, o: s.o }; s.seen = { h: s.h, t: s.t, o: s.o }; return s; },
    value: s => s.h * 100 + s.t * 10 + s.o,
    make(s, c) {   // c: the place being made ('t' from 10 ones, 'h' from 10 tens)
      if (c === 't' && s.o >= 10 && s.t < 30) { s.o -= 10; s.t++; return true; }
      if (c === 'h' && s.t >= 10 && s.h < 9) { s.t -= 10; s.h++; return true; }
      return false;
    },
    brk(s, c) {
      if (c === 't' && s.t > 0 && s.o <= 30) { s.t--; s.o += 10; return true; }
      if (c === 'h' && s.h > 0 && s.t <= 20) { s.h--; s.t += 10; return true; }
      return false;
    },
    add(s, c, d) { const v = s[c] + d; if (v < 0 || v > B.LIM[c]) return false; s[c] = v; return true; },
    set(s, c, v) { s[c] = clamp(Math.round(v) || 0, 0, B.LIM[c]); },
    setNum(s, n) { n = clamp(Math.round(n) || 0, 0, 999); s.h = Math.floor(n / 100); s.t = Math.floor(n / 10) % 10; s.o = n % 10; },
    reset(s) { Object.assign(s, s.start); s.rev = {}; s.all = false; },
    why(s, op, c) {
      if (op === 'make') return c === 't' ? (s.o < 10 ? 'You need 10 ones to make a ten' : 'The tens are full') : (s.t < 10 ? 'You need 10 tens to make a hundred' : 'The bucket is full');
      if (op === 'brk') return c === 't' ? (s.t ? 'Too many ones to break another ten' : 'There are no tens to break') : (s.h ? 'Too many tens to break another hundred' : 'There are no hundreds to break');
      return op === 'add' ? 'That column is full' : 'That column is empty';
    },
    read: s => [
      { k: 'h', label: 'Hundreds', val: String(s.h) }, { k: 't', label: 'Tens', val: String(s.t) },
      { k: 'o', label: 'Ones', val: String(s.o) }, { k: 'n', label: 'Number', val: fmt(B.value(s)), big: true }],
    COLS: { h: [0, 380], t: [400, 520], o: [940, 290] }, W: 1230,
    rows: s => Math.max(3, Math.ceil(s.t / 4), Math.ceil(s.o / 10)),
    H: s => 24 + B.rows(s) * 135,
    stick: (x, y, w = 10) => `<rect class="st-stick" x="${x}" y="${y}" width="${w}" height="112" rx="3"/>`,
    ten(x, y) { let g = ''; for (let j = 0; j < 10; j++) g += B.stick(x + j * 10.6, y); return g + `<rect class="st-b10" x="${x - 4}" y="${y + 50}" width="114" height="15" rx="4"/>`; },
    hundred() {
      let g = '';
      for (let k = 0; k < 10; k++) { const bx = k * 21; for (let j = 0; j < 4; j++) g += `<rect class="st-stick" x="${bx + j * 4.5}" y="0" width="4" height="120" rx="1.5"/>`; g += `<rect class="st-b10" x="${bx - 1}" y="30" width="20" height="8" rx="2"/>`; }
      return g + `<rect class="st-b100" x="-6" y="52" width="220" height="18" rx="5"/>`;
    },
    // where item k of column c sits (for gestures); [x, y, w, h] in drawing units
    box(s, c, k) {
      if (c === 't') return [B.COLS.t[0] + 22 + (k % 4) * 124, 20 + Math.floor(k / 4) * 135, 108, 112];
      if (c === 'o') return [B.COLS.o[0] + 18 + (k % 10) * 26, 20 + Math.floor(k / 10) * 135, 14, 112];
      const H = B.H(s), by = 175, bw = 300, bx = 40, row = Math.floor(k / 2), col = k % 2;
      void H; return [bx + 28 + col * (bw - 56 - 110) + (row % 2) * 10, by - 40 - row * 13, 110, 60];
    },
    render(s, o = {}) {
      const W = B.W, H = B.H(s), sel = o.sel || new Set(), hi = o.hi || '';
      const isNew = (c, k) => k >= (s.seen[c] || 0) ? ' new' : '';
      let g = '';
      const top = o.labels ? 58 : 0, LB = { h: "Hundreds", t: "Tens", o: "Ones" };
      ['h', 't', 'o'].forEach(c => { const [x, w] = B.COLS[c]; g += `<rect class="colbg ${c}${hi === c ? ' hi' : ''}" data-col="${c}" x="${x + 2}" y="4" width="${w - 4}" height="${H + top - 8}" rx="20"/>` + (top ? `<g pointer-events="none">${T(x + w / 2, 36, LB[c], 30)}</g>` : ''); });
      g += `<g transform="translate(0 ${top})">`;
      // hundreds bucket
      const bx = 40, bw = 300, by = 175, bh = H - by - 30, cx = bx + bw / 2, inset = 36;
      g += `<defs><linearGradient id="tlPail" x1="0" x2="1"><stop offset="0" stop-color="var(--pail1)"/><stop offset=".4" stop-color="var(--pail2)"/><stop offset="1" stop-color="var(--pail3)"/></linearGradient></defs>`;
      g += `<path d="M${bx + 8} ${by + 4} C ${bx + 8} ${by - 74}, ${bx + bw - 8} ${by - 74}, ${bx + bw - 8} ${by + 4}" fill="none" stroke="var(--pail-edge)" stroke-width="6" stroke-linecap="round" pointer-events="none"/>`;
      g += `<path class="pail-body" data-col="h" d="M${bx} ${by} L${bx + bw} ${by} L${bx + bw - inset} ${by + bh} Q ${cx} ${by + bh + 16} ${bx + inset} ${by + bh} Z" fill="url(#tlPail)"/>`;
      g += `<ellipse cx="${cx}" cy="${by}" rx="${bw / 2}" ry="16" fill="var(--pail-in)" data-col="h"/>`;
      for (let k = 0; k < s.h; k++) {
        const [x, y] = B.box(s, 'h', k);
        g += `<g class="it hund${sel.has('h' + k) ? ' sel' : ''}${isNew('h', k)}" data-it="h" data-k="${k}"><g transform="translate(${x} ${y}) scale(.5)">${B.hundred()}</g><rect class="hit" x="${x - 6}" y="${y - 6}" width="122" height="56" rx="8"/></g>`;
      }
      g += `<path d="M${bx + 1} ${by + 2} A ${bw / 2} 16 0 0 0 ${bx + bw - 1} ${by + 2} L${bx + bw - 3} ${by + 40} L${bx + 3} ${by + 40} Z" fill="url(#tlPail)" pointer-events="none"/>` +
        `<path class="pail-rim" d="M${bx} ${by} A ${bw / 2} 16 0 0 0 ${bx + bw} ${by}" pointer-events="none"/>`;
      const ly = by + Math.min(bh * 0.48, 150), val = fmt(s.h * 100);
      g += `<rect class="pail-plate" x="${cx - 88}" y="${ly - 46}" width="176" height="88" rx="14" pointer-events="none"/>` + T(cx, ly, val, 58, 't-acc') +
        T(cx, ly + 76, `${s.h} hundred${s.h === 1 ? '' : 's'}`, 24, 't-ink');
      for (let k = 0; k < s.t; k++) {
        const [x, y] = B.box(s, 't', k);
        g += `<g class="it ten${sel.has('t' + k) ? ' sel' : ''}${isNew('t', k)}" data-it="t" data-k="${k}">${B.ten(x, y)}<rect class="hit" x="${x - 8}" y="${y - 6}" width="124" height="124" rx="10"/></g>`;
      }
      for (let k = 0; k < s.o; k++) {
        const [x, y] = B.box(s, 'o', k);
        g += `<g class="it one${sel.has('o' + k) ? ' sel' : ''}${isNew('o', k)}" data-it="o" data-k="${k}">${B.stick(x, y, 12)}<rect class="hit" x="${x - 6}" y="${y - 6}" width="24" height="124" rx="6"/></g>`;
      }
      g += '</g>'; if (o.extra) g += o.extra;
      s.seen = { h: s.h, t: s.t, o: s.o };
      return { svg: `<svg viewBox="0 0 ${W} ${H + top}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Hundreds, tens and ones">${g}</svg>`, W, H: H + top };
    },
  };

  /* ---------- 2. Decimal grid (tenths / hundredths) ---------- */
  const G = TL.G = {
    init() { const s = { s: 70, mode: 'tenths', rev: {}, all: false }; s.start = { s: 70, mode: 'tenths' }; s.seen = 70; return s; },
    step: s => s.mode === 'tenths' ? 10 : 1,
    setMode(s, m) { s.mode = m; if (m === 'tenths') s.s = Math.round(s.s / 10) * 10; },
    add(s, d) { const v = s.s + d * G.step(s); if (v < 0 || v > 100) return false; s.s = v; return true; },
    shadeTo(s, i) { const st = G.step(s), n = (i + 1) * st; s.s = s.s === n ? n - st : n; },
    paintTo(s, i) { s.s = (i + 1) * G.step(s); },
    setVal(s, v) { const n = Math.round(v * 100); if (!(n >= 0 && n <= 100)) return false; s.s = n; if (n % 10) s.mode = 'hundredths'; return true; },
    reset(s) { s.s = s.start.s; s.mode = s.start.mode; s.rev = {}; s.all = false; },
    dec: s => s.s === 100 ? '1' : (s.s / 100).toFixed(s.mode === 'tenths' ? 1 : 2),
    read(s) {
      const t = s.mode === 'tenths', n = t ? s.s / 10 : s.s, d = t ? 10 : 100;
      return [{ k: 'd', label: 'Decimal', val: G.dec(s), big: true }, { k: 'f', label: 'Fraction', val: `${n}/${d}`, frac: [n, d] },
        { k: 'w', label: 'In words', val: `${n} ${t ? 'tenth' : 'hundredth'}${n === 1 ? '' : 's'}` }];
    },
    render(s, o = {}) {
      let g = '';
      const t = s.mode === 'tenths', old = s.seen;
      if (t) for (let i = 0; i < 10; i++) { const on = i < s.s / 10; g += `<rect class="g-u${on ? ' on' : ''}${o.hi === i ? ' hi' : ''}" data-u="${i}" x="${10 + i * 50}" y="10" width="50" height="500"/>`; }
      else {
        for (let i = 0; i < 100; i++) { const c = Math.floor(i / 10), r = i % 10, on = i < s.s; g += `<rect class="g-u${on ? ' on' : ''}${o.hi === i ? ' hi' : ''}" data-u="${i}" x="${10 + c * 50}" y="${10 + r * 50}" width="50" height="50"/>`; }
        for (let c = 1; c < 10; c++) g += `<line class="g-strip" x1="${10 + c * 50}" y1="10" x2="${10 + c * 50}" y2="510"/>`;
      }
      g += `<rect class="g-edge" x="10" y="10" width="500" height="500" rx="2"/>`;
      s.seen = s.s; void old;
      return { svg: `<svg viewBox="0 0 520 520" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Decimal grid">${g}</svg>`, W: 520, H: 520 };
    },
  };

  /* ---------- 3. Number line 0 to 1,000, step 100, with jumps ---------- */
  const N = TL.N = {
    init() {
      const s = { from: 0, to: 1000, step: 100, jumps: [{ a: 200, b: 500 }, { a: 500, b: 700 }], shown: 1, marker: 200, hide: { 700: true }, jsize: 100, rev: {}, all: false };
      s.start = JSON.parse(JSON.stringify({ from: s.from, to: s.to, step: s.step, jumps: s.jumps, shown: s.shown, marker: s.marker, hide: s.hide }));
      return s;
    },
    reset(s) { Object.assign(s, JSON.parse(JSON.stringify(s.start))); s.rev = {}; s.all = false; },
    ticks(s) { const out = []; for (let v = s.from; v <= s.to + 1e-9; v += s.step) out.push(Math.round(v)); return out; },
    setRange(s, from, to, step) {
      if (!(to > from) || !(step > 0) || (to - from) / step > 20 || (to - from) / step < 2 || Math.abs((to - from) / step - Math.round((to - from) / step)) > 1e-9) return false;
      Object.assign(s, { from, to, step }); s.jumps = s.jumps.filter(j => j.a >= from && j.b <= to && j.a <= to && j.b >= from); s.shown = Math.min(s.shown, s.jumps.length);
      if (s.marker < from || s.marker > to) s.marker = from; return true;
    },
    X: (s, v) => 60 + (v - s.from) / (s.to - s.from) * 980,
    land(s) { return s.shown ? s.jumps[s.shown - 1].b : s.marker; },
    startAt(s) { return s.jumps.length ? s.jumps[0].a : s.marker; },
    addJump(s, a, b) { if (a === b) return false; s.jumps = s.jumps.slice(0, s.shown); s.jumps.push({ a, b }); s.shown = s.jumps.length; s.marker = b; return true; },
    jumpBy(s, d) { const a = N.land(s), b = a + d; if (b < s.from || b > s.to) return false; return N.addJump(s, a, b); },
    undo(s) { if (!s.shown) return false; s.jumps = s.jumps.slice(0, s.shown - 1); s.shown = s.jumps.length; s.marker = N.land(s); return true; },
    next(s) { if (s.shown >= s.jumps.length) return false; s.shown++; return true; },
    lbl: j => (j.b > j.a ? '+' : '−') + fmt(Math.abs(j.b - j.a)),
    read(s) {
      const js = s.jumps.slice(0, s.shown);
      return [{ k: 's', label: 'Start', val: fmt(N.startAt(s)) }, { k: 'j', label: 'Jumps', val: js.length ? js.map(N.lbl).join('  ') : 'none' },
        { k: 'l', label: 'Land on', val: fmt(N.land(s)), big: true }];
    },
    render(s, o = {}) {
      const W = 1100, H = 340, Y = 230, X = v => N.X(s, v);
      let g = `<line class="nl-line" x1="30" y1="${Y}" x2="1070" y2="${Y}"/>`;
      N.ticks(s).forEach(v => {
        const x = X(v), hid = s.hide[v] && !TL.shown(s, 'v' + v);
        g += `<rect class="nl-hit${o.hi === v ? ' hi' : ''}" data-tick="${v}" x="${x - 44}" y="${Y - 70}" width="88" height="${H - Y + 70}" rx="12"/>` +
          `<line class="nl-tick" x1="${x}" y1="${Y - 18}" x2="${x}" y2="${Y + 18}" pointer-events="none"/>`;
        g += hid ? `<rect class="qbox" data-q="v${v}" x="${x - 38}" y="${Y + 34}" width="76" height="54" rx="12"/>` + T(x, Y + 62, '?', 34, 'qtxt')
          : `<g pointer-events="none">${T(x, Y + 60, fmt(v), s.to >= 1000 ? 26 : 30, 't-ink')}</g>`;
      });
      s.jumps.slice(0, s.shown).forEach((j, i) => {
        const xa = X(j.a), xb = X(j.b), neg = j.b < j.a ? ' neg' : '', hh = Math.min(150, 40 + Math.abs(xb - xa) * 0.36), mx = (xa + xb) / 2, top = Y - 10 - hh;
        const dir = xb > xa ? 1 : -1, lab = N.lbl(j), q = (o.jq || (s.jhide && s.jhide[i])) && !TL.shown(s, 'j' + i);
        g += `<g class="nl-jump${o.selJ === i ? ' sel' : ''}" data-jump="${i}"><rect class="hit" x="${Math.min(xa, xb)}" y="${top - 46}" width="${Math.abs(xb - xa)}" height="${hh + 40}" rx="14"/>` +
          `<path class="nl-arc${neg}" d="M${xa} ${Y - 8} Q ${mx} ${Y - 8 - hh * 2} ${xb} ${Y - 8}"/>` +
          `<path class="nl-head${neg}" d="M${xb} ${Y - 6} l${-dir * 20} -10 l${dir * 4} 18 z"/>` +
          (q ? `<rect class="qbox" data-q="j${i}" x="${mx - 44}" y="${top - 42}" width="88" height="50" rx="12"/>` + T(mx, top - 16, '?', 32, 'qtxt') : T(mx, top - 18, lab, 30, 'nl-jl' + neg)) + '</g>';
      });
      if (o.ghostNext && s.shown < s.jumps.length) {
        const j = s.jumps[s.shown], xa = X(j.a), xb = X(j.b), hh = Math.min(150, 40 + Math.abs(xb - xa) * 0.36), mx = (xa + xb) / 2;
        g += `<g class="nl-next" data-nj="1"><rect class="hit" x="${Math.min(xa, xb)}" y="${Y - 60 - hh}" width="${Math.abs(xb - xa)}" height="${hh + 40}" fill="transparent"/>` +
          `<path class="nl-arc ghost" d="M${xa} ${Y - 8} Q ${mx} ${Y - 8 - hh * 2} ${xb} ${Y - 8}" opacity=".55"/>` + T(mx, Y - 30 - hh, o.ghostNext, 22, 't-muted', 'middle', 400) + '</g>';
      }
      if (o.preview) { const xa = X(o.preview.a), xb = o.preview.x, hh = Math.min(150, 40 + Math.abs(xb - xa) * 0.36); g += `<path class="nl-arc ghost" d="M${xa} ${Y - 8} Q ${(xa + xb) / 2} ${Y - 8 - hh * 2} ${xb} ${Y - 8}" pointer-events="none"/>`; }
      if (s.marker != null && s.marker >= s.from && s.marker <= s.to) { const x = X(s.marker); g += `<path class="nl-mark" d="M${x} ${Y - 10} l-14 -24 h28 z" pointer-events="none"/>`; }
      return { svg: `<svg viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Number line">${g}</svg>`, W, H };
    },
  };

  /* ---------- picture box that keeps the drawing's shape inside its host ---------- */
  TL.fitter = function (host, pic, headH = 0) {
    let W = 1, H = 1;
    const fit = () => {
      const aw = host.clientWidth, ah = host.clientHeight - headH;
      if (aw <= 0 || ah <= 0) return;
      const w = Math.min(aw, ah * W / H);
      pic.style.width = Math.floor(w) + 'px'; pic.style.height = Math.floor(w * H / W + headH) + 'px';
    };
    const ro = new ResizeObserver(fit); ro.observe(host);
    return { set(w, h) { W = w; H = h; fit(); }, fit, setHead(hh) { headH = hh; fit(); } };
  };

  /* ---------- popovers: keypad, digit picker, bubble, toast ---------- */
  let pop = null, popClose = null;
  TL.closePops = () => { if (pop) { pop.remove(); pop = null; const c = popClose; popClose = null; c && c(); } };
  document.addEventListener('pointerdown', e => { if (pop && !pop.contains(e.target) && !(e.target.closest && e.target.closest('[data-keep-pop]'))) TL.closePops(); }, true);
  document.addEventListener('keydown', e => { if (e.key === 'Escape') TL.closePops(); });
  TL.place = (el, r, pref = 'below') => {
    const pw = el.offsetWidth, ph = el.offsetHeight, m = 8;
    let x = r.left + r.width / 2 - pw / 2, y = pref === 'above' ? r.top - ph - 12 : r.bottom + 12;
    if (pref !== 'above' && y + ph > innerHeight - m) y = r.top - ph - 12;
    if (pref === 'above' && y < m) y = r.bottom + 12;
    if (pref === 'right') { x = r.right + 12; y = r.top + r.height / 2 - ph / 2; if (x + pw > innerWidth - m) x = r.left - pw - 12; }
    el.style.left = clamp(x, m, innerWidth - pw - m) + 'px'; el.style.top = clamp(y, m, innerHeight - ph - m) + 'px';
  };
  TL.popup = (html, r, cls = 'bub', pref, onClose) => {
    TL.closePops();
    pop = document.createElement('div'); pop.className = cls; pop.innerHTML = html; document.body.appendChild(pop);
    popClose = onClose || null; TL.place(pop, r, pref); return pop;
  };
  TL.keypad = function ({ anchor, title = 'Type a number', value = '', dot = false, onOk, pref }) {
    let v = String(value);
    const r = anchor.getBoundingClientRect ? anchor.getBoundingClientRect() : anchor;
    const keys = ['1', '2', '3', '4', '5', '6', '7', '8', '9', dot ? '.' : 'C', '0', '⌫'];
    const el = TL.popup(`<div class="kp-title">${esc(title)}</div><div class="kp-disp" aria-live="polite"></div><div class="kp-keys">` +
      keys.map(k => `<button data-k="${k}" aria-label="${k === '⌫' ? 'Delete' : k === 'C' ? 'Clear' : k}">${k}</button>`).join('') +
      `<button class="cx" data-k="x">Cancel</button><button class="ok" data-k="ok" style="grid-column:span 2">OK ✓</button></div>`, r, 'kp', pref);
    const disp = el.querySelector('.kp-disp'), show = () => { disp.textContent = v || ' '; };
    let fresh = true; show();
    const press = k => {
      if (k === 'x') return TL.closePops();
      if (k === 'ok') { const out = v; TL.closePops(); if (out !== '') onOk(out); return; }
      if (k === '⌫') v = fresh ? '' : v.slice(0, -1);
      else if (k === 'C') v = '';
      else if (k === '.') { if (fresh) v = '0'; if (!v.includes('.')) v += '.'; }
      else { if (fresh) v = ''; if (v.replace('.', '').length < 5) v += k; }
      fresh = false; show();
    };
    el.addEventListener('click', e => { const b = e.target.closest('[data-k]'); if (b) press(b.dataset.k); });
    el.tabIndex = -1; el.focus();
    el.addEventListener('keydown', e => { if (/^[0-9]$/.test(e.key) || (dot && e.key === '.')) press(e.key); else if (e.key === 'Backspace') press('⌫'); else if (e.key === 'Enter') press('ok'); });
    return el;
  };
  TL.digits = function ({ anchor, value, onPick, title = 'Pick a digit', max = 9 }) {
    const r = anchor.getBoundingClientRect();
    let h = `<div class="kp-title">${esc(title)}</div><div class="kp-keys">`;
    for (let d = 0; d <= 9; d++) h += `<button data-d="${d}"${d > max ? ' disabled' : ''}${+value === d ? ' class="ok"' : ''}>${d}</button>`;
    const el = TL.popup(h + '</div>', r, 'kp digits');
    el.addEventListener('click', e => { const b = e.target.closest('[data-d]'); if (!b) return; TL.closePops(); onPick(+b.dataset.d); });
    return el;
  };
  TL.toast = function (host, msg) {
    host.querySelectorAll('.toast').forEach(t => t.remove());
    const t = document.createElement('div'); t.className = 'toast'; t.setAttribute('role', 'status'); t.textContent = msg; host.appendChild(t);
    setTimeout(() => t.remove(), 1900);
  };

  /* ---------- the window shell (same parts in every option, styled per option) ---------- */
  TL.win = function (stage, { title, icon = '', opt }) {
    const w = document.createElement('section');
    w.className = 'win'; w.setAttribute('aria-label', title);
    w.innerHTML = `<div class="win-bar"><span class="win-ico" aria-hidden="true">${icon}</span><h2 class="win-title">${esc(title)}</h2><div class="win-slot"></div>` +
      `<div class="win-ctl"><button data-w="fb" title="Tell us about this tool">${TL.icon('chat')}</button><button data-w="zo" title="Smaller writing">A−</button>` +
      `<button data-w="zi" title="Bigger writing">A+</button><button data-w="dock" title="Dock to the side">${TL.icon('dock')}</button><button data-w="x" title="Close">${TL.icon('close')}</button></div></div><div class="win-body"></div>`;
    stage.appendChild(w);
    let z = 1;
    w.querySelector('.win-ctl').addEventListener('click', e => {
      const b = e.target.closest('[data-w]'); if (!b) return;
      const k = b.dataset.w;
      if (k === 'zo' || k === 'zi') { z = clamp(+(z + (k === 'zi' ? .15 : -.15)).toFixed(2), .7, 1.45); w.style.setProperty('--z', z); w.dispatchEvent(new Event('tl-resize')); }
      if (k === 'dock') { const on = stage.classList.toggle('docked'); b.innerHTML = TL.icon(on ? 'undock' : 'dock'); b.title = on ? 'Undock' : 'Dock to the side'; w.classList.toggle('is-docked', on); w.dispatchEvent(new Event('tl-resize')); }
      if (k === 'x') {
        w.hidden = true;
        const r = document.createElement('button'); r.className = 'reopen'; r.textContent = 'Tool closed: tap to open it again';
        r.onclick = () => { r.remove(); w.hidden = false; }; stage.appendChild(r);
      }
      if (k === 'fb') {
        const p = TL.popup(`<textarea aria-label="Feedback" placeholder="What should change in this tool?"></textarea><button class="send">Send to the team</button>`, b.getBoundingClientRect(), 'bub col');
        p.querySelector('textarea').focus();
        p.querySelector('.send').onclick = () => { TL.closePops(); TL.toast(w.querySelector('.win-body'), 'Thanks, your note is saved'); };
      }
    });
    return { el: w, bar: w.querySelector('.win-bar'), slot: w.querySelector('.win-slot'), body: w.querySelector('.win-body') };
  };

  /* ---------- page scaffold: option name, tool tabs, theme ---------- */
  TL.TOOLS = [['bundles', 'Hundreds, tens and ones', '🥢'], ['grid', 'Decimal grid', '▦'], ['line', 'Number line', '↔']];
  TL.page = function ({ opt, name, build }) {
    if (qs.get('embed')) document.body.classList.add('embed');
    const hdr = document.createElement('header'); hdr.className = 'pg';
    hdr.innerHTML = `<div class="pg-name">Option ${opt}<small>${esc(name)}</small></div><nav class="pg-tabs" aria-label="Tool">` +
      TL.TOOLS.map(([k, n]) => `<button data-tool="${k}">${esc(n)}</button>`).join('') + `</nav><button class="pg-theme" data-theme-btn></button>`;
    const stage = document.createElement('main'); stage.className = 'stage';
    document.body.append(hdr, stage);
    TL.theme.set(TL.theme.get());
    hdr.querySelector('[data-theme-btn]').onclick = () => TL.theme.toggle();
    const states = { bundles: B.init(), grid: G.init(), line: N.init() };
    TL.states = states;
    const go = k => {
      TL.closePops(); stage.innerHTML = ''; stage.classList.remove('docked');
      hdr.querySelectorAll('[data-tool]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.tool === k)));
      const [, title, icon] = TL.TOOLS.find(t => t[0] === k);
      build(k, states[k], TL.win(stage, { title, icon, opt }));
      try { history.replaceState(null, '', '?' + new URLSearchParams(Object.assign(Object.fromEntries(qs), { tool: k }))); } catch (e) { /* file: */ }
    };
    hdr.querySelector('.pg-tabs').addEventListener('click', e => { const b = e.target.closest('[data-tool]'); if (b) go(b.dataset.tool); });
    go(TL.TOOLS.some(t => t[0] === qs.get('tool')) ? qs.get('tool') : 'bundles');
    document.body.classList.add('ready');
  };
})();
