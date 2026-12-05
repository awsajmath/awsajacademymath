/* Kit tool: bundles (Hundreds, tens and ones). Key and setup keys as before: { k: 'bundles', tens, ones, hundreds? }
   (+ number with tens / ones / hundreds "?": that count is worked out from the number and hidden until shown).
   Sticks in bundles of 10 and a bucket of 100. The Hundreds bucket shows when hundreds is set (even 0), when there are
   hundreds, or once a hundred is made (as the old tool). Each column has its name over it in the picture.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a ten = break it into 10 ones; tap a hundred = break it
   into 10 tens; tap a one = make 1 ten (with 10 ones or more); tap an empty part of a column (or the bucket) = add 1 there.
   Drags as before: a ten to the Ones (break), a ten into the bucket (make 100), a hundred to the Tens (break), a ring
   around 10 ones (make 10) or 10 tens (make 100). Under the picture: Hundreds (with the bucket; behind the gear in a narrow
   tab), Tens and Ones − / +, and the Number "?". Behind the gear: Make 1 ten, Break 1 ten, Make 1 hundred, Break 1 hundred, the Hundreds bucket on / off,
   Clear. Show steps: count the hundreds, the tens, then the ones, then the number. Colours follow the material (a red
   ten breaks into 10 red ones). */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { clamp, fmt, int, num, T, NS, P2S, R2S, elC, ellipse, HELPBTN, svgPt, pt, size } = TK.util;
  // a narrow tab (the A+ deck): the Tens and Ones − / + and the Number fit in one row (a slimmer number between the buttons)
  if (!document.getElementById('tk-css-bundles')) {
    const st = document.createElement('style'); st.id = 'tk-css-bundles';
    st.textContent = `.wyt.narrow[data-tool="bundles"] .wy-sg { gap: 4px; }
.wyt.narrow[data-tool="bundles"] .wy-cv { min-width: 44px; padding: 0 2px; }
.wyt[data-tool="bundles"] .wy-vals.wy-stack, .wyt[data-tool="bundles"] .wy-vals.wy-stack > * { align-items: flex-start; }`;
    document.head.appendChild(st);
  }
  const LIM = { h: 9, t: 30, o: 40 };
  const PLN = { h: 'hundred', t: 'ten', o: 'one' }, LAB = { h: 'Hundreds', t: 'Tens', o: 'Ones' }, LOW = { h: 't', t: 'o' }, UP = { o: 't', t: 'h' };
  const value = s => s.h * 100 + s.t * 10 + s.o;
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  const TOP = 64;      // the column names over the picture (drawing units)
  // columns in drawing units: [x, width]; the bucket column only when it shows
  const cols = s => s.showH ? { h: [0, 380], t: [400, 520], o: [940, 290], W: 1230 } : { t: [0, 520], o: [540, 290], W: 830 };
  const rows = s => Math.max(s.showH ? 3 : 1, Math.ceil(s.t / 4), Math.ceil(s.o / 10));
  // the sticks grow longer to fill a taller room (fluid: s._sh, the stick length draw picks for the room's shape)
  const SL = s => s._sh || 112, RS = s => SL(s) + 23;
  const Hh = s => TOP + 24 + rows(s) * RS(s);
  const BY = TOP + 175;
  function box(s, c, k) {
    const C = cols(s);
    if (c === 't') return [C.t[0] + 22 + (k % 4) * 124, TOP + 20 + Math.floor(k / 4) * RS(s), 108, SL(s)];
    if (c === 'o') return [C.o[0] + 18 + (k % 10) * 26, TOP + 20 + Math.floor(k / 10) * RS(s), 14, SL(s)];
    const bw = 300, bx = 40, row = Math.floor(k / 2), col = k % 2;
    return [bx + 28 + col * (bw - 56 - 110) + (row % 2) * 10, BY - 40 - row * 13, 110, 60];
  }
  const why = (s, op, c) => {
    if (op === 'make') return c === 't' ? (s.o < 10 ? 'You need 10 ones to make a ten' : 'The tens are full') : (s.t < 10 ? 'You need 10 tens to make a hundred' : 'The bucket is full');
    if (op === 'brk') return c === 't' ? (s.t ? 'Too many ones to break another ten' : 'There are no tens to break') : (s.h ? 'Too many tens to break another hundred' : 'There are no hundreds to break');
    return op === 'add' ? 'That column is full' : 'That column is empty';
  };
  // a count that is the problem's "?" shows as "?" until it is shown (Show answer, Show steps, or a tap on its "?")
  const hid = (ctx, c) => !!(ctx.s.hq && ctx.s.hq[c]) && !ctx.shown('q' + c);
  const stick = (x, y, w = 10, h = 112) => `<rect class="st-stick" x="${x}" y="${y}" width="${w}" height="${h}" rx="3"/>`;
  function ten(x, y, h = 112) { let g = ''; for (let j = 0; j < 10; j++) g += stick(x + j * 10.6, y, 10, h); return g + `<rect class="st-b10" x="${x - 4}" y="${y + h / 2 - 6}" width="114" height="15" rx="4"/>`; }
  function hundred() {
    let g = '';
    for (let k = 0; k < 10; k++) { const bx = k * 21; for (let j = 0; j < 4; j++) g += `<rect class="st-stick" x="${bx + j * 4.5}" y="0" width="4" height="120" rx="1.5"/>`; g += `<rect class="st-b10" x="${bx - 1}" y="30" width="20" height="8" rx="2"/>`; }
    return g + `<rect class="st-b100" x="-6" y="52" width="220" height="18" rx="5"/>`;
  }
  function render(s, o) {
    const C = cols(s), W = C.W, H = Hh(s), sel = o.sel || new Set(), hi = o.hi || '';
    const isNew = (c, k) => k >= (s.seen[c] || 0) ? ' new' : '';
    let g = '';
    ['h', 't', 'o'].forEach(c => {
      if (!C[c]) return; const [x, w] = C[c];
      g += `<rect class="colbg ${c}${hi === c ? ' hi' : ''}" data-col="${c}" x="${x + 2}" y="4" width="${w - 4}" height="${H - 8}" rx="20"/>`;
      g += `<g pointer-events="none">${T(x + w / 2, 40, LAB[c], 40, 't-ink')}</g>`;
    });
    if (C.h) {
      const bx = 40, bw = 300, by = BY, bh = H - by - 30, cx = bx + bw / 2, inset = 36;
      g += `<defs><linearGradient id="wyPail" x1="0" x2="1"><stop offset="0" stop-color="var(--pail1)"/><stop offset=".4" stop-color="var(--pail2)"/><stop offset="1" stop-color="var(--pail3)"/></linearGradient></defs>`;
      g += `<path d="M${bx + 8} ${by + 4} C ${bx + 8} ${by - 74}, ${bx + bw - 8} ${by - 74}, ${bx + bw - 8} ${by + 4}" fill="none" stroke="var(--pail-edge)" stroke-width="6" stroke-linecap="round" pointer-events="none"/>`;
      g += `<path class="pail-body" data-col="h" d="M${bx} ${by} L${bx + bw} ${by} L${bx + bw - inset} ${by + bh} Q ${cx} ${by + bh + 16} ${bx + inset} ${by + bh} Z" fill="url(#wyPail)"/>`;
      g += `<ellipse cx="${cx}" cy="${by}" rx="${bw / 2}" ry="16" fill="var(--pail-in)" data-col="h"/>`;
      for (let k = 0; k < s.h; k++) {
        const [x, y] = box(s, 'h', k);
        g += `<g class="it hund${sel.has('h' + k) ? ' sel' : ''}${isNew('h', k)}" data-it="h" data-k="${k}"><g transform="translate(${x} ${y}) scale(.5)">${hundred()}</g><rect class="hit" x="${x - 6}" y="${y - 6}" width="122" height="56" rx="8"/></g>`;
      }
      g += `<path d="M${bx + 1} ${by + 2} A ${bw / 2} 16 0 0 0 ${bx + bw - 1} ${by + 2} L${bx + bw - 3} ${by + 40} L${bx + 3} ${by + 40} Z" fill="url(#wyPail)" pointer-events="none"/>` +
        `<path class="pail-rim" d="M${bx} ${by} A ${bw / 2} 16 0 0 0 ${bx + bw} ${by}" pointer-events="none"/>`;
      const ly = by + Math.min(bh * 0.48, 150), val = o.hideH ? '?' : fmt(s.h * 100);
      g += `<rect class="pail-plate" x="${cx - 88}" y="${ly - 46}" width="176" height="88" rx="14" pointer-events="none"/><g pointer-events="none">` + T(cx, ly, val, 58, 't-acc') +
        (o.hideH ? '' : T(cx, ly + 76, `${s.h} hundred${s.h === 1 ? '' : 's'}`, 24, 't-ink')) + '</g>';
    }
    for (let k = 0; k < s.t; k++) { const [x, y] = box(s, 't', k); g += `<g class="it ten${sel.has('t' + k) ? ' sel' : ''}${isNew('t', k)}" data-it="t" data-k="${k}">${ten(x, y, SL(s))}<rect class="hit" x="${x - 8}" y="${y - 6}" width="124" height="${SL(s) + 12}" rx="10"/></g>`; }
    for (let k = 0; k < s.o; k++) { const [x, y] = box(s, 'o', k); g += `<g class="it one${sel.has('o' + k) ? ' sel' : ''}${isNew('o', k)}" data-it="o" data-k="${k}">${stick(x, y, 12, SL(s))}<rect class="hit" x="${x - 6}" y="${y - 6}" width="24" height="${SL(s) + 12}" rx="6"/></g>`; }
    s.seen = { h: s.h, t: s.t, o: s.o };
    return { svg: `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Hundreds, tens and ones">${g}</svg>`, W, H };
  }
  // a count a stepper shows ("?" while it is the hidden answer)
  const stepHtml = (ctx, c) => hid(ctx, c) ? '?' : String(ctx.s[c]);

  const def = {
    key: 'bundles', title: 'Hundreds, tens and ones', icon: '🥢', place: 'tab', kit: 'Counting', headH: 0, fluid: 'both',
    winW: (ctx, AW) => Math.min(ctx.s.showH ? 1000 : 820, AW * 0.62),
    init(cfg) {
      const c = Object.keys(cfg).length ? cfg : { tens: 2, ones: 4 };
      const n = num(c.number, NaN), from = { h: Math.floor(n / 100), t: Math.floor(n / 10) % 10, o: n % 10 };
      const hq = {}, get = (key, k, lim) => { if (isQ(c[key])) { hq[k] = true; return Number.isFinite(n) ? clamp(from[k], 0, lim) : 0; } return clamp(int(c[key], 0), 0, lim); };
      const s = { h: get('hundreds', 'h', 9), t: get('tens', 't', 30), o: get('ones', 'o', 40), showH: c.hundreds != null && c.hundreds !== '' };
      // hideAnswer: the counts that are the problem's answer (their values kept)
      String(c.hide || '').split('').forEach(k => { if (LIM[k] != null) hq[k] = true; });
      if (s.h) s.showH = true;
      s.hq = hq; s.seen = { h: s.h, t: s.t, o: s.o };
      return s;
    },
    col0: () => ({ h: [], t: [], o: [] }),
    fix(ctx) { const s = ctx.s; s.hq = s.hq || {}; s.seen = s.seen || { h: s.h, t: s.t, o: s.o }; ['h', 't', 'o'].forEach(c => { if (!Array.isArray(s.col[c])) s.col[c] = []; }); },
    // the counts are the steppers under the picture: the readings are the Number, and a count that is a "?" (tap to show)
    read(ctx) {
      const s = ctx.s, out = [];
      ['h', 't', 'o'].forEach(c => { if (s.hq[c] && (c !== 'h' || s.showH) && hid(ctx, c)) out.push({ k: 'q' + c, label: LAB[c], val: String(s[c]), small: true }); });
      out.push({ k: 'n', label: 'Number', val: fmt(value(s)), big: true });
      return out;
    },
    controls(ctx) {
      const s = ctx.s, out = [], narrow = !!(ctx.root && ctx.root.classList.contains('narrow'));
      // in a narrow tab Hundreds − / + goes behind the gear (the bucket shows how many hundreds; tap it to add one)
      ['h', 't', 'o'].forEach(c => {
        if (c === 'h' && !s.showH) return;
        out.push({ t: 'step', k: c, label: LAB[c], val: s[c], html: stepHtml(ctx, c), min: 0, max: LIM[c], opt: c === 'h' && narrow, inc: () => this.step(ctx, c, 1), dec: () => this.step(ctx, c, -1) });
      });
      out.push(
        { t: 'btn', k: 'mkt', label: 'Make 1 ten from 10 ones', ic: 'make', opt: true, dis: s.o < 10 || s.t >= LIM.t, why: why(s, 'make', 't'), run: () => this.make(ctx, 'o') },
        { t: 'btn', k: 'bkt', label: 'Break 1 ten into 10 ones', ic: 'brk', opt: true, dis: !s.t || s.o > 30, why: why(s, 'brk', 't'), run: () => this.brk(ctx, 't') },
        { t: 'btn', k: 'mkh', label: 'Make 1 hundred from 10 tens', ic: 'make', opt: true, dis: s.t < 10 || s.h >= LIM.h, why: why(s, 'make', 'h'), run: () => this.make(ctx, 't') },
        { t: 'btn', k: 'bkh', label: 'Break 1 hundred into 10 tens', ic: 'brk', opt: true, dis: !s.h || s.t > 20, why: why(s, 'brk', 'h'), run: () => this.brk(ctx, 'h') },
        { t: 'btn', k: 'pail', label: 'Hundreds bucket', ic: 'fill', opt: true, on: !!s.showH, dis: s.showH && s.h > 0, why: 'Take the hundreds out of the bucket first', run: () => { s.showH = !s.showH; } },
        { t: 'btn', k: 'clear', label: 'Clear', ic: 'trash', opt: true, dis: !value(s), why: 'There is nothing to clear', run: () => { s.h = 0; s.t = 0; s.o = 0; s.col = { h: [], t: [], o: [] }; } });
      return out;
    },
    // what the model shows (tools_touch_test): each count not hidden, the bucket's number, the Number once shown
    shows(ctx) {
      const s = ctx.s, out = [];
      if (s.showH && !hid(ctx, 'h')) out.push(String(s.h), String(s.h * 100));
      if (!hid(ctx, 't')) out.push(String(s.t)); if (!hid(ctx, 'o')) out.push(String(s.o));
      if (ctx.shown('n')) out.push(String(value(s)));
      return out;
    },
    // a count (hundreds, tens or ones) that is the problem's answer becomes a "?"; the Number is a "?" already
    hideAnswer(cfg, A) {
      const keys = [['hundreds', 'h'], ['tens', 't'], ['ones', 'o']];
      const k = keys.find(([key]) => Number.isFinite(num(cfg[key], NaN)) && A.hit(num(cfg[key], NaN)));
      if (k) cfg.hide = String(cfg.hide || '') + k[1];
      return cfg;
    },
    // Show steps: count the hundreds, then on in tens, then on in ones, one part (or a few) a step, each lit, with the
    // count so far; the last step is the number
    steps(ctx) {
      const s = ctx.s, out = [], V = { h: 100, t: 10, o: 1 }, n = s.h + s.t + s.o, per = Math.max(1, Math.ceil(n / 10));
      let at = 0;
      ['h', 't', 'o'].forEach(c => {
        for (let k = 0; k < s[c]; k += per) {
          const e = Math.min(s[c], k + per), m = e - k, add = m * V[c], hi = [], last = e === s[c];
          for (let i = k; i < e; i++) hi.push(`.it[data-it="${c}"][data-k="${i}"]`);
          const what = `${m} ${PLN[c]}${m === 1 ? '' : 's'}`;
          const say = at ? `${what}: ${fmt(at)} + ${fmt(add)} = ${fmt(at + add)}` : `${what}: ${fmt(add)}`;
          at += add;
          out.push({ say, hi, run: last ? S => { S.rev['q' + c] = true; } : null });
        }
      });
      const parts = ['h', 't', 'o'].filter(c => s[c]).map(c => `${s[c]} ${PLN[c]}${s[c] === 1 ? '' : 's'}`);
      if (!out.length) return [{ say: 'There is nothing here: the number is 0', run: S => { S.rev.n = true; } }];
      const L = out[out.length - 1], r0 = L.run;
      L.say += `. ${parts.join(' and ')} make ${fmt(value(s))}`;
      L.run = S => { if (r0) r0(S); S.rev.qh = S.rev.qt = S.rev.qo = true; S.rev.n = true; };
      return out;
    },
    summary: ctx => ({ hundreds: ctx.s.h, tens: ctx.s.t, ones: ctx.s.o, number: value(ctx.s), coloured: ['h', 't', 'o'].reduce((a, c) => a + ctx.s.col[c].filter(Boolean).length, 0), ink: ctx.s.ink.length }),
    sync(s) { ['h', 't', 'o'].forEach(c => { const a = s.col[c]; if (a.length > s[c]) a.length = s[c]; while (a.length < s[c]) a.push(null); }); },
    // moves keep colours with their parts: a broken part passes its colour on, 10 parts of one colour make a part of that colour
    brk(ctx, c, k) {
      const { s } = ctx; if (!LOW[c]) return false;
      const ok = c === 't' ? (s.t > 0 && s.o <= 30) : (s.h > 0 && s.t <= 20);
      if (!ok) { ctx.toast(why(s, 'brk', c)); return false; }
      if (c === 't') { s.t--; s.o += 10; } else { s.h--; s.t += 10; }
      const a = s.col[c], [col] = a.splice(clamp(k == null ? a.length - 1 : k, 0, Math.max(0, a.length - 1)), 1);
      for (let i = 0; i < 10; i++) s.col[LOW[c]].push(col || null);
      ctx.toast(c === 't' ? '1 ten makes 10 ones' : '1 hundred makes 10 tens'); return true;
    },
    make(ctx, lo, want) {
      const { s } = ctx, up = UP[lo]; if (!up) return false;
      const ok = up === 't' ? (s.o >= 10 && s.t < 30) : (s.t >= 10 && s.h < 9);
      if (!ok) { ctx.toast(why(s, 'make', up)); return false; }
      if (up === 't') { s.o -= 10; s.t++; } else { s.t -= 10; s.h++; s.showH = true; }
      const a = s.col[lo], ids = (want || []).filter(i => i < a.length).slice(0, 10);
      for (let i = a.length - 1; ids.length < 10 && i >= 0; i--) if (!ids.includes(i)) ids.push(i);
      const cs = ids.map(i => a[i]), same = cs.every(x => x && x === cs[0]) ? cs[0] : null;
      ids.sort((x, y) => y - x).forEach(i => a.splice(i, 1)); s.col[up].push(same);
      ctx.toast(lo === 'o' ? '10 ones make 1 ten' : '10 tens make 1 hundred'); return true;
    },
    step(ctx, c, d) {
      const { s } = ctx, v = s[c] + d;
      if (v < 0 || v > LIM[c]) { ctx.toast(why(s, d > 0 ? 'add' : 'sub', c)); return false; }
      s[c] = v; if (c === 'h') s.showH = true; if (d > 0) s.col[c].push(null); else s.col[c].pop();
    },
    draw(ctx) {
      const { s, v } = ctx, rm = ctx.room(); this.sync(s);
      Object.defineProperty(s, '_sh', { value: 0, writable: true, configurable: true, enumerable: false });
      if (rm.w > 40 && rm.h > 40) s._sh = clamp(Math.floor((cols(s).W * rm.h / rm.w - TOP - 24) / rows(s) - 23), 112, 260);
      const sel = new Set(ctx.sel && ctx.sel.ids ? ctx.sel.ids.map(k => ctx.sel.c + k) : []);
      const out = render(s, { sel, hi: '', hideH: hid(ctx, 'h') }); v.box.innerHTML = out.svg;
      size(ctx, out.W, out.H);
      ['h', 't', 'o'].forEach(c => s.col[c].forEach((col, k) => {
        if (!col) return; const g = v.box.querySelector(`.it[data-it="${c}"][data-k="${k}"]`);
        if (g) g.querySelectorAll('.st-stick').forEach(r => { r.style.fill = col; });
      }));
    },
    parts: '.it', partLabel: (ctx, el) => `1 ${PLN[el.dataset.it]}`,
    part: (ctx, el) => { const it = el.closest && el.closest('.wyt .it'); return it && it.dataset.it ? it.dataset.it + it.dataset.k : null; },
    getCol: (ctx, id) => (ctx.s.col[id[0]] || [])[+id.slice(1)] || null,
    setCol: (ctx, id, c) => { const a = ctx.s.col[id[0]]; if (a && +id.slice(1) < ctx.s[id[0]]) a[+id.slice(1)] = c; },
    // a tap acts at once (no pop-up): a ten or a hundred breaks, a one makes a ten (with 10 ones), an empty place adds 1
    tap(ctx, el) {
      TK.closePops(); ctx.sel = null;
      const it = el.closest && el.closest('.it'), col = el.closest && el.closest('[data-col]');
      if (it) {
        const c = it.dataset.it, k = +it.dataset.k;
        if (c === 'o') return ctx.act(() => this.make(ctx, 'o', [k]));
        return ctx.act(() => this.brk(ctx, c, k));
      }
      if (col) return ctx.act(() => this.step(ctx, col.dataset.col, 1));
    },
    mount(ctx) {
      const { v } = ctx;
      let g = null, ghost = null, lasso = null;
      const colAt = x => { const C = cols(ctx.s); return C.h && x < C.t[0] - 10 ? 'h' : x < C.o[0] - 10 ? 't' : 'o'; };
      const ORDER = { o: 0, t: 1, h: 2 };
      const selEl = (c, k, on) => { const el = v.box.querySelector(`.it[data-it="${c}"][data-k="${k}"]`); if (el) el.classList.toggle('sel', on); };
      v.box.addEventListener('pointerdown', e => {
        if (e.button || !ctx.svg()) return;
        const it = e.target.closest('.it');
        g = { x: e.clientX, y: e.clientY, p: svgPt(ctx.svg(), e), it: it ? [it.dataset.it, +it.dataset.k] : null, el: e.target, mode: null, ids: [] };
        v.box.setPointerCapture(e.pointerId);
      });
      v.box.addEventListener('pointermove', e => {
        if (!g) return; const s = ctx.s;
        if (!g.mode && Math.hypot(e.clientX - g.x, e.clientY - g.y) > 12) {
          TK.closePops(); g.mode = g.it ? 'drag' : 'lasso';
          if (g.mode === 'drag') { ghost = document.createElement('div'); ghost.className = 'wy wy-ghost'; document.body.appendChild(ghost); selEl(g.it[0], g.it[1], true); }
          else { g.c = colAt(g.p[0]); lasso = document.createElementNS(NS, 'rect'); lasso.setAttribute('class', 'wy-lasso'); lasso.setAttribute('rx', 16); ctx.svg().appendChild(lasso); }
        }
        if (!g.mode) return;
        const p = svgPt(ctx.svg(), e);
        if (g.mode === 'drag') {
          let tc = colAt(p[0]); const c = g.it[0];
          // a ten dragged left of the Tens with no bucket yet: the bucket is where a hundred is made
          if (!cols(s).h && c === 't' && p[0] < 0) tc = 'h';
          const d = ORDER[tc] - ORDER[c];
          ghost.style.left = e.clientX + 'px'; ghost.style.top = e.clientY + 'px';
          ghost.textContent = d === 1 ? `Make 1 ${PLN[tc]}` : d === -1 ? `Break into 10 ${PLN[tc]}s` : `1 ${PLN[c]}`;
          ghost.classList.toggle('go', Math.abs(d) === 1); g.tc = tc;
          v.box.querySelectorAll('.colbg').forEach(r => r.classList.toggle('hi', Math.abs(d) === 1 && r.dataset.col === tc));
        } else {
          const x = Math.min(p[0], g.p[0]), y = Math.min(p[1], g.p[1]), w = Math.abs(p[0] - g.p[0]), h = Math.abs(p[1] - g.p[1]);
          Object.entries({ x, y, width: w, height: h }).forEach(([a, b]) => lasso.setAttribute(a, b));
          g.ids = [];
          for (let k = 0; k < (s[g.c] || 0); k++) {
            const [bx, by, bw, bh] = box(s, g.c, k), cx = bx + bw / 2, cy = by + bh / 2, inn = cx > x && cx < x + w && cy > y && cy < y + h;
            selEl(g.c, k, inn); if (inn) g.ids.push(k);
          }
          lasso.classList.toggle('ten', g.ids.length >= 10 && g.c !== 'h');
        }
      });
      const end = e => {
        if (!g) return; const G0 = g; g = null;
        if (ghost) { ghost.remove(); ghost = null; } if (lasso) { lasso.remove(); lasso = null; }
        if (!G0.mode) return e.type === 'pointerup' && this.tap(ctx, G0.el, pt(e));
        if (G0.mode === 'drag') {
          const [c, k] = G0.it, tc = G0.tc, d = ORDER[tc] - ORDER[c];
          if (d === -1) return ctx.act(() => this.brk(ctx, c, k));
          if (d === 1) return ctx.act(() => this.make(ctx, c, [k]));
          return ctx.draw();
        }
        // a ring: 10 ones make a ten, 10 tens make a hundred; fewer says how many it needs
        if (G0.ids.length >= 10 && UP[G0.c]) return ctx.act(() => this.make(ctx, G0.c, G0.ids));
        if (G0.ids.length && UP[G0.c]) ctx.toast(`${G0.ids.length} ${PLN[G0.c]}${G0.ids.length === 1 ? '' : 's'}: ring 10 ${PLN[G0.c]}s to make 1 ${PLN[UP[G0.c]]}`);
        ctx.draw();
      };
      v.box.addEventListener('pointerup', end); v.box.addEventListener('pointercancel', end);
    },
    help: [
      { demo: 'tap', say: 'Tap a ten to break it into 10 ones.', show: ctx => { const s = ctx.s, c = s.t ? 't' : 'o', [x, y, w, h] = box(s, c, 0); return { tap: true, pts: [P2S(ctx, x + w / 2, y + h / 2)] }; } },
      { demo: 'circle', say: 'Draw a ring around 10 ones. They make 1 ten. Or tap a one when there are 10 or more.', show: ctx => { const C = cols(ctx.s); return { pts: ellipse(ctx, C.o[0] + C.o[1] / 2, TOP + 76, 150, 82) }; } },
      { demo: 'drag', say: 'Drag a ten to the Ones. It breaks into 10 ones.', show: ctx => { const s = ctx.s, C = cols(s), [x, y, w, h] = box(s, 't', 0); return { pts: [P2S(ctx, x + w / 2, y + h / 2), P2S(ctx, C.o[0] - 30, y + h / 2), P2S(ctx, C.o[0] + C.o[1] / 2, TOP + 300)] }; } },
      { demo: 'drag', say: 'Drag a ten into the bucket to make 1 hundred. You need 10 tens.', show: ctx => { const s = ctx.s, C = cols(s), [x, y, w, h] = box(s, 't', 0); return { pts: [P2S(ctx, x + w / 2, y + h / 2), P2S(ctx, C.h ? 300 : C.t[0] + 30, TOP + 200), P2S(ctx, C.h ? 190 : C.t[0] + 10, TOP + 320)] }; } },
      { demo: 'step', say: 'Use Tens and Ones − and + under the picture to add or take away 1.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="t"][data-cd="1"]')] }) },
      { demo: 'field', say: 'Tap the ? to see the number.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]')] }) },
    ],
    tips: ['Ask "How many ones are in 1 ten?" before you break a ten, then tap it to check.',
      'Circling 10 ones (a ring) is the same move as bundling real sticks with a rubber band.',
      'Color 3 of the tens red with the pen, then ask: how much is red? (30)',
      'Keep the Number "?" hidden and let students count the bundles first.',
      'The gear has Make 1 ten, Break 1 ten, the Hundreds bucket and Clear.'],
    coach: [
      { at: ctx => { const s = ctx.s, c = s.t ? 't' : 'o', [x, y, w, h] = box(s, c, 0); return R2S(ctx, x, y, w, h); }, say: 'Tap a ten to break it into 10 ones.', side: 'right' },
      { at: ctx => { const C = cols(ctx.s); return R2S(ctx, C.o[0] + 6, TOP + 10, C.o[1] - 10, 130); }, say: 'Draw a ring around 10 ones to make a ten.', side: 'below' },
      HELPBTN],
    box, cols, value,
  };
  TK.define(def);
})();