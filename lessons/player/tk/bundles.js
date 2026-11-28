/* Kit tool: bundles (Hundreds, tens and ones). Key and setup keys as before: { k: 'bundles', tens, ones, hundreds? }.
   Sticks in bundles of 10 and a bucket of 100. The Hundreds bucket shows when hundreds is set (even 0), when there are
   hundreds, or once a hundred is made (as the old tool). Gestures: drag a ten to the Ones (break), drag a ten into the bucket
   (make 100), ring 10 ones (make 10; fewer = a group bubble), drag a hundred to the Tens (break), + / − on the headings.
   Every gesture is also a bubble action (the parity rule). Colours follow the material (a red ten breaks into 10 red ones). */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, clamp, fmt, int, T, icon, NS, P2S, R2S, elC, ellipse, HELPBTN, svgPt, pt, size } = TK.util;
  const LIM = { h: 9, t: 30, o: 40 };
  const PLN = { h: 'hundred', t: 'ten', o: 'one' }, LAB = { h: 'Hundreds', t: 'Tens', o: 'Ones' }, LOW = { h: 't', t: 'o' }, UP = { o: 't', t: 'h' };
  const value = s => s.h * 100 + s.t * 10 + s.o;
  // columns in drawing units: [x, width]; the bucket column only when it shows
  const cols = s => s.showH ? { h: [0, 380], t: [400, 520], o: [940, 290], W: 1230 } : { t: [0, 520], o: [540, 290], W: 830 };
  const rows = s => Math.max(s.showH ? 3 : 1, Math.ceil(s.t / 4), Math.ceil(s.o / 10));
  const Hh = s => 24 + rows(s) * 135;
  function box(s, c, k) {
    const C = cols(s);
    if (c === 't') return [C.t[0] + 22 + (k % 4) * 124, 20 + Math.floor(k / 4) * 135, 108, 112];
    if (c === 'o') return [C.o[0] + 18 + (k % 10) * 26, 20 + Math.floor(k / 10) * 135, 14, 112];
    const bw = 300, bx = 40, by = 175, row = Math.floor(k / 2), col = k % 2;
    return [bx + 28 + col * (bw - 56 - 110) + (row % 2) * 10, by - 40 - row * 13, 110, 60];
  }
  const why = (s, op, c) => {
    if (op === 'make') return c === 't' ? (s.o < 10 ? 'You need 10 ones to make a ten' : 'The tens are full') : (s.t < 10 ? 'You need 10 tens to make a hundred' : 'The bucket is full');
    if (op === 'brk') return c === 't' ? (s.t ? 'Too many ones to break another ten' : 'There are no tens to break') : (s.h ? 'Too many tens to break another hundred' : 'There are no hundreds to break');
    return op === 'add' ? 'That column is full' : 'That column is empty';
  };
  const stick = (x, y, w = 10) => `<rect class="st-stick" x="${x}" y="${y}" width="${w}" height="112" rx="3"/>`;
  function ten(x, y) { let g = ''; for (let j = 0; j < 10; j++) g += stick(x + j * 10.6, y); return g + `<rect class="st-b10" x="${x - 4}" y="${y + 50}" width="114" height="15" rx="4"/>`; }
  function hundred() {
    let g = '';
    for (let k = 0; k < 10; k++) { const bx = k * 21; for (let j = 0; j < 4; j++) g += `<rect class="st-stick" x="${bx + j * 4.5}" y="0" width="4" height="120" rx="1.5"/>`; g += `<rect class="st-b10" x="${bx - 1}" y="30" width="20" height="8" rx="2"/>`; }
    return g + `<rect class="st-b100" x="-6" y="52" width="220" height="18" rx="5"/>`;
  }
  function render(s, o) {
    const C = cols(s), W = C.W, H = Hh(s), sel = o.sel || new Set(), hi = o.hi || '';
    const isNew = (c, k) => k >= (s.seen[c] || 0) ? ' new' : '';
    let g = '';
    ['h', 't', 'o'].forEach(c => { if (!C[c]) return; const [x, w] = C[c]; g += `<rect class="colbg ${c}${hi === c ? ' hi' : ''}" data-col="${c}" x="${x + 2}" y="4" width="${w - 4}" height="${H - 8}" rx="20"/>`; });
    if (C.h) {
      const bx = 40, bw = 300, by = 175, bh = H - by - 30, cx = bx + bw / 2, inset = 36;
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
      const ly = by + Math.min(bh * 0.48, 150), val = fmt(s.h * 100);
      // the bucket's number and caption: at least the kit's readable size for the room (o.cap, drawing units)
      const cap = clamp(o.cap || 30, 24, 52), vf = Math.max(58, cap * 1.6), pw = Math.max(176, val.length * vf * 0.62 + 24);
      g += `<rect class="pail-plate" x="${cx - pw / 2}" y="${ly - vf * 0.8}" width="${pw}" height="${vf * 1.52}" rx="14" pointer-events="none"/><g pointer-events="none">` + T(cx, ly, val, vf, 't-acc') +
        T(cx, ly + vf * 0.72 + cap * 0.75, `${s.h} hundred${s.h === 1 ? '' : 's'}`, cap, 't-ink') + '</g>';
    }
    for (let k = 0; k < s.t; k++) { const [x, y] = box(s, 't', k); g += `<g class="it ten${sel.has('t' + k) ? ' sel' : ''}${isNew('t', k)}" data-it="t" data-k="${k}">${ten(x, y)}<rect class="hit" x="${x - 8}" y="${y - 6}" width="124" height="124" rx="10"/></g>`; }
    for (let k = 0; k < s.o; k++) { const [x, y] = box(s, 'o', k); g += `<g class="it one${sel.has('o' + k) ? ' sel' : ''}${isNew('o', k)}" data-it="o" data-k="${k}">${stick(x, y, 12)}<rect class="hit" x="${x - 6}" y="${y - 6}" width="24" height="124" rx="6"/></g>`; }
    s.seen = { h: s.h, t: s.t, o: s.o };
    return { svg: `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Hundreds, tens and ones">${g}</svg>`, W, H };
  }
  const set = (s, c, v) => { s[c] = clamp(Math.round(v) || 0, 0, LIM[c]); if (c === 'h' && s.h) s.showH = true; };
  const setNum = (s, n) => { n = clamp(Math.round(n) || 0, 0, 999); s.h = Math.floor(n / 100); s.t = Math.floor(n / 10) % 10; s.o = n % 10; if (s.h) s.showH = true; };

  const def = {
    key: 'bundles', title: 'Hundreds, tens and ones', short: 'Bundles', icon: '🥢', place: 'tab', kit: 'Counting', headH: 84, fluid: true,
    winW: (ctx, AW) => Math.min(ctx.s.showH ? 1000 : 820, AW * 0.62),
    init(cfg) {
      const c = Object.keys(cfg).length ? cfg : { tens: 2, ones: 4 };
      const s = { h: clamp(int(c.hundreds, 0), 0, 9), t: clamp(int(c.tens, 0), 0, 30), o: clamp(int(c.ones, 0), 0, 40), showH: c.hundreds != null && c.hundreds !== '' };
      if (s.h) s.showH = true;
      s.seen = { h: s.h, t: s.t, o: s.o };
      return s;
    },
    col0: () => ({ h: [], t: [], o: [] }),
    fix(ctx) { const s = ctx.s; s.seen = s.seen || { h: s.h, t: s.t, o: s.o }; ['h', 't', 'o'].forEach(c => { if (!Array.isArray(s.col[c])) s.col[c] = []; }); },
    read(ctx) {
      const s = ctx.s, out = [];
      if (s.showH) out.push({ k: 'h', label: 'Hundreds', val: String(s.h) });
      out.push({ k: 't', label: 'Tens', val: String(s.t) }, { k: 'o', label: 'Ones', val: String(s.o) }, { k: 'n', label: 'Number', val: fmt(value(s)), big: true });
      return out;
    },
    edit: {
      h: ctx => ({ title: 'How many hundreds?', value: ctx.s.h, digits: true, ok: n => set(ctx.s, 'h', n) }),
      t: ctx => ({ title: 'How many tens? (0 to 30)', value: ctx.s.t, ok: n => n >= 0 && n <= 30 && Number.isInteger(n) ? set(ctx.s, 't', n) : false }),
      o: ctx => ({ title: 'How many ones? (0 to 40)', value: ctx.s.o, ok: n => n >= 0 && n <= 40 && Number.isInteger(n) ? set(ctx.s, 'o', n) : false }),
      n: ctx => ({ title: 'Make a number (0 to 999)', value: value(ctx.s), ok: n => n >= 0 && n <= 999 && Number.isInteger(n) ? setNum(ctx.s, n) : false }),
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
    take(ctx, c, ids) { const { s } = ctx; ids.slice().sort((x, y) => y - x).forEach(i => { if (i < s[c]) { s[c]--; s.col[c].splice(i, 1); } }); },
    draw(ctx) {
      const { s, v } = ctx; this.sync(s);
      const sel = new Set(ctx.sel && ctx.sel.ids ? ctx.sel.ids.map(k => ctx.sel.c + k) : []);
      const rm = ctx.room(), CW = cols(s).W, cap = rm.w > 60 ? ctx.txtPx() * CW / rm.w : 30 * (ctx.z || 1);
      const out = render(s, { sel, hi: ctx.sel && ctx.sel.col ? ctx.sel.c : '', cap }); v.box.innerHTML = out.svg;
      ctx.minFs = s.showH ? clamp(cap, 24, 52) : 0; size(ctx, out.W, out.H);
      ['h', 't', 'o'].forEach(c => s.col[c].forEach((col, k) => {
        if (!col) return; const g = v.box.querySelector(`.it[data-it="${c}"][data-k="${k}"]`);
        if (g) g.querySelectorAll('.st-stick').forEach(r => { r.style.fill = col; });
      }));
      this.heads(ctx);
    },
    heads(ctx) {      // the column headings with the only +/- steppers (one pair per heading)
      // every column's heading fits its column: a narrow column puts its name above its − + (no side scroll)
      const { v, s } = ctx, C = cols(s), pw = Math.min(ctx.room().w || 9999, v.pic.offsetWidth || 9999), tight = ['h', 't', 'o'].some(c => C[c] && pw * C[c][1] / C.W < 250);
      v.head.classList.toggle('tight', tight);
      const key = Object.keys(C).join('');
      if (v.head.dataset.cols === key) return; v.head.dataset.cols = key;
      v.head.innerHTML = ['h', 't', 'o'].filter(c => C[c]).map(c => {
        const [x, w] = C[c];
        return `<div class="wy-colh" style="left:${x / C.W * 100}%;width:${w / C.W * 100}%"><button type="button" class="wy-step" data-c="${c}" data-d="-1" title="Take away 1 ${PLN[c]}" aria-label="Take away 1 ${PLN[c]}">${icon('minus')}</button>` +
          `<span>${LAB[c]}</span><button type="button" class="wy-step" data-c="${c}" data-d="1" title="Add 1 ${PLN[c]}" aria-label="Add 1 ${PLN[c]}">${icon('plus')}</button></div>`;
      }).join('');
    },
    parts: '.it', partLabel: (ctx, el) => `1 ${PLN[el.dataset.it]}`,
    part: (ctx, el) => { const it = el.closest && el.closest('.wyt .it'); return it && it.dataset.it ? it.dataset.it + it.dataset.k : null; },
    getCol: (ctx, id) => (ctx.s.col[id[0]] || [])[+id.slice(1)] || null,
    setCol: (ctx, id, c) => { const a = ctx.s.col[id[0]]; if (a && +id.slice(1) < ctx.s[id[0]]) a[+id.slice(1)] = c; },
    itemActs(ctx, c, ref) {
      const { s } = ctx; if (!s[c]) return null;
      const k = ref.k = Math.min(ref.k, s[c] - 1); ctx.sel = { c, ids: [k] };
      const acts = [];
      if (c === 't') acts.push({ id: 'brk', ic: 'brk', label: 'Break into 10 ones', hint: 'Or drag it to the Ones', pri: true, dis: s.o > 30, why: why(s, 'brk', 't'), run: () => this.brk(ctx, 't', k) },
        { id: 'make', ic: 'make', label: 'Make 1 hundred', hint: 'Or drag it into the bucket', dis: s.t < 10 || s.h >= 9, why: why(s, 'make', 'h'), run: () => this.make(ctx, 't', [k]) });
      if (c === 'o') acts.push({ id: 'make', ic: 'make', label: 'Make 1 ten', hint: 'Or draw a ring around 10 ones', pri: true, dis: s.o < 10 || s.t >= 30, why: why(s, 'make', 't'), run: () => this.make(ctx, 'o', [k]) });
      if (c === 'h') acts.push({ id: 'brk', ic: 'brk', label: 'Break into 10 tens', hint: 'Or drag it to the Tens', pri: true, dis: s.t > 20, why: why(s, 'brk', 'h'), run: () => this.brk(ctx, 'h', k) });
      acts.push({ id: 'col', ic: 'palette', label: 'Colour', hint: `Colour this ${PLN[c]} to show a group`, colour: { get: () => s.col[c][ref.k] || null, set: x => { s.col[c][ref.k] = x; } } },
        { id: 'take', ic: 'minus', label: 'Take it away', hint: `Or tap − above ${LAB[c]}`, run: () => this.take(ctx, c, [k]) });
      return { title: `1 ${PLN[c]}`, acts };
    },
    colActs(ctx, c) {
      const { s } = ctx; ctx.sel = { c, ids: [], col: true };
      const acts = [{ id: 'add', ic: 'plus', label: `Add 1 ${PLN[c]}`, hint: `Or tap + above ${LAB[c]}`, pri: true, dis: s[c] >= LIM[c], why: why(s, 'add', c), run: () => this.step(ctx, c, 1) },
        { id: 'sub', ic: 'minus', label: `Take 1 ${PLN[c]}`, hint: `Or tap − above ${LAB[c]}`, dis: !s[c], why: why(s, 'sub', c), run: () => this.step(ctx, c, -1) }];
      if (UP[c]) acts.push({ id: 'make', ic: 'make', label: `Make 1 ${PLN[UP[c]]}`, hint: c === 'o' ? 'Or draw a ring around 10 ones' : 'Or drag a ten into the bucket', dis: s[c] < 10, why: why(s, 'make', UP[c]), run: () => this.make(ctx, c) });
      else acts.push({ id: 'brk', ic: 'brk', label: 'Break 1 hundred', hint: 'Or drag a hundred to the Tens', dis: !s.h || s.t > 20, why: why(s, 'brk', 'h'), run: () => this.brk(ctx, 'h') });
      acts.push({ id: 'col', ic: 'palette', label: 'Colour them all', hint: `Every ${PLN[c]} in this column`, colour: { get: () => s.col[c][0] || null, set: x => { s.col[c] = s.col[c].map(() => x); } } });
      return { title: LAB[c], acts };
    },
    groupActs(ctx, c, ref) {
      const { s } = ctx; if (ref.gone || !ref.ids.length) return null;
      ctx.sel = { c, ids: ref.ids }; const n = ref.ids.length;
      return { title: `${n} ${PLN[c]}${n === 1 ? '' : 's'} circled`, acts: [
        { id: 'col', ic: 'palette', label: 'Colour them', hint: 'Show this group in one colour', pri: true, colour: { get: () => s.col[c][ref.ids[0]] || null, set: x => { ref.ids.forEach(i => { s.col[c][i] = x; }); } } },
        UP[c] ? { id: 'make', ic: 'make', label: `Make 1 ${PLN[UP[c]]}`, hint: `Circle 10 ${PLN[c]}s to make 1 ${PLN[UP[c]]}`, dis: true, why: `Circle 10 ${PLN[c]}s to make 1 ${PLN[UP[c]]}` } : null,
        { id: 'take', ic: 'minus', label: 'Take them away', hint: 'Takes away the circled ones', close: true, run: () => { this.take(ctx, c, ref.ids); ref.gone = true; } }].filter(Boolean) };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const it = el.closest && el.closest('.it'), col = el.closest && el.closest('[data-col]');
      if (it) { const ref = { k: +it.dataset.k }, c = it.dataset.it; ctx.sel = { c, ids: [ref.k] }; ctx.draw(); return ctx.bubble(at, () => this.itemActs(ctx, c, ref)); }
      if (col) { ctx.sel = { c: col.dataset.col, ids: [], col: true }; ctx.draw(); return ctx.bubble(at, () => this.colActs(ctx, col.dataset.col)); }
    },
    mount(ctx) {
      const { v } = ctx;
      v.head.addEventListener('click', e => { const b = e.target.closest('[data-c]'); if (b) ctx.act(() => this.step(ctx, b.dataset.c, +b.dataset.d)); });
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
        if (G0.ids.length >= 10 && UP[G0.c]) return ctx.act(() => this.make(ctx, G0.c, G0.ids));
        if (G0.ids.length) { const ref = { ids: G0.ids }; ctx.sel = { c: G0.c, ids: G0.ids }; ctx.draw(); return ctx.bubble(pt(e), () => this.groupActs(ctx, G0.c, ref)); }
        ctx.draw();
      };
      v.box.addEventListener('pointerup', end); v.box.addEventListener('pointercancel', end);
    },
    help: [
      { demo: 'tap', say: 'Tap a bundle, a stick or a column. A bubble shows what you can do.', show: ctx => { const s = ctx.s, c = s.t ? 't' : 'o', [x, y, w, h] = box(s, c, 0); return { tap: true, pts: [P2S(ctx, x + w / 2, y + h / 2)] }; } },
      { demo: 'drag', say: 'Drag a ten to the Ones. It breaks into 10 ones.', show: ctx => { const s = ctx.s, C = cols(s), [x, y, w, h] = box(s, 't', 0); return { pts: [P2S(ctx, x + w / 2, y + h / 2), P2S(ctx, C.o[0] - 30, y + h / 2), P2S(ctx, C.o[0] + C.o[1] / 2, 300)] }; } },
      { demo: 'circle', say: 'Draw a ring around 10 ones. They make 1 ten.', show: ctx => { const C = cols(ctx.s); return { pts: ellipse(ctx, C.o[0] + C.o[1] / 2, 76, 150, 82) }; } },
      { demo: 'drag', say: 'Drag a ten into the bucket to make 1 hundred. You need 10 tens.', show: ctx => { const s = ctx.s, C = cols(s), [x, y, w, h] = box(s, 't', 0); return { pts: [P2S(ctx, x + w / 2, y + h / 2), P2S(ctx, C.h ? 300 : C.t[0] + 30, 200), P2S(ctx, C.h ? 190 : C.t[0] + 10, 320)] }; } },
      { demo: 'step', say: 'Tap + or − at the top to add or take away 1.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-step[data-c="t"][data-d="1"]')] }) },
      { demo: 'colour', say: 'Tap a ten, then Colour. Colour 3 tens red to show 30.', show: ctx => { const s = ctx.s, [x, y, w, h] = box(s, s.t > 1 ? 't' : 'o', s.t > 1 ? 1 : 0); return { tap: true, pts: [P2S(ctx, x + w / 2, y + h / 2)] }; } },
      { demo: 'field', say: 'Tap a ? to see the number. Tap the number to change it.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]')] }) },
    ],
    tips: ['Ask "How many ones are in 1 ten?" before you break a ten, then break it to check.',
      'Circling 10 ones (a ring) is the same move as bundling real sticks with a rubber band.',
      'Colour 3 of the tens red, then ask: how much is red? (30)',
      'Keep the Number "?" hidden and let students count the bundles first; 👁 shows every answer at once.',
      'Undo takes back the last move; Start again goes back to the problem\'s own numbers.'],
    coach: [
      { at: ctx => { const s = ctx.s, c = s.t ? 't' : 'o', [x, y, w, h] = box(s, c, 0); return R2S(ctx, x, y, w, h); }, say: 'Tap a ten to see what you can do with it.', side: 'right' },
      { at: ctx => { const C = cols(ctx.s); return R2S(ctx, C.o[0] + 6, 10, C.o[1] - 10, 130); }, say: 'Fast way: draw a ring around 10 ones to make a ten.', side: 'below' },
      HELPBTN],
    box, cols, value,
  };
  void esc;
  TK.define(def);
})();
