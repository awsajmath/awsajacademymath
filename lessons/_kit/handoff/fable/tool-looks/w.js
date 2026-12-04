/* Option W "Direct touch": act on the picture itself. Tap a bundle to break it, circle 10 to bundle them,
   drag tens into the bucket; +/- steppers live in the column headers; numbers are edited by tapping them. */
(function () {
  'use strict';
  const { B, G, N, icon, esc, fmt } = TL;
  const ORDER = { o: 0, t: 1, h: 2 };

  // body: picture, a one-line "how to" legend, the readout
  function scaffold(win, headH) {
    win.body.innerHTML = `<div class="w-main"><div class="pic-host"><div class="pic"><div class="pic-head" style="height:${headH}px"></div><div class="pic-svg"></div></div></div>` +
      `<div class="w-how"></div><div class="w-read"></div></div>`;
    const q = s => win.body.querySelector(s), pic = q('.pic');
    const f = TL.fitter(q('.pic-host'), pic, headH);
    win.el.addEventListener('tl-resize', () => f.fit());
    return { pic, head: q('.pic-head'), box: q('.pic-svg'), fit: f, how: q('.w-how'), read: q('.w-read') };
  }
  const how = (el, items) => { el.innerHTML = items.map(([ic, t]) => `<span>${icon(ic)}${esc(t)}</span>`).join(''); };

  // readout cards: "?" until tapped; a shown number is tapped again to change it (big keypad)
  function readout(el, s, items, { edit, redraw, eq }) {
    const all = !TL.anyHidden(s, items);
    el.innerHTML = items.map((it, i) => {
      const on = TL.shown(s, it.k), ed = on && edit && edit[it.k];
      return (eq && i === items.length - 1 ? '<span class="w-eq">=</span>' : '') +
        `<div class="w-card${it.big ? ' big' : ''}"><span class="w-lab">${esc(it.label)}</span>` +
        `<button class="w-val${on ? ' on' : ' q'}" data-k="${it.k}" aria-label="${esc(it.label)}${on ? ': ' + esc(it.val) + (ed ? ', tap to change' : '') : ', hidden, tap to show'}">` +
        (on ? TL.valHTML(it) + (ed ? `<i class="w-pen">${icon('pencil')}</i>` : '') : '?') + '</button></div>';
    }).join('') +
      `<div class="w-tools"><button class="w-round" data-all title="${all ? 'Hide the answers' : 'Show all the answers'}" aria-pressed="${all}">${icon(all ? 'eyeoff' : 'eye')}</button>` +
      `<button class="w-round" data-reset title="Start again">${icon('reset')}</button></div>`;
    el.onclick = e => {
      const b = e.target.closest('button'); if (!b) return;
      if (b.hasAttribute('data-all')) { s.all = !all; if (all) s.rev = {}; return redraw(); }
      if (b.hasAttribute('data-reset')) return redraw('reset');
      const k = b.dataset.k; if (!k) return;
      if (!TL.shown(s, k)) { s.rev[k] = true; return redraw(); }
      if (edit && edit[k]) { const [title, val, ok, dot] = edit[k](); TL.keypad({ anchor: b, title, value: val, dot, onOk: v => { ok(+v) === false ? TL.toast(el.parentNode, 'That number does not fit') : redraw(); }, pref: 'above' }); }
    };
  }

  /* ---------- hundreds, tens and ones ---------- */
  function bundles(s, win) {
    const v = scaffold(win, 84);
    const LAB = { h: 'Hundreds', t: 'Tens', o: 'Ones' };
    v.head.innerHTML = ['h', 't', 'o'].map(c => {
      const [x, w] = B.COLS[c];
      return `<div class="w-colh" style="left:${x / B.W * 100}%;width:${w / B.W * 100}%"><button class="w-step" data-c="${c}" data-d="-1" aria-label="Take away 1 ${B.NAME[c]}">${icon('minus')}</button>` +
        `<span>${LAB[c]}</span><button class="w-step" data-c="${c}" data-d="1" aria-label="Add 1 ${B.NAME[c]}">${icon('plus')}</button></div>`;
    }).join('');
    v.head.onclick = e => { const b = e.target.closest('[data-c]'); if (!b) return; if (!B.add(s, b.dataset.c, +b.dataset.d)) TL.toast(win.body, B.why(s, +b.dataset.d > 0 ? 'add' : 'sub', b.dataset.c)); draw(); };
    how(v.how, [['tap', 'Tap a bundle to break it'], ['lasso', 'Circle 10 to bundle them'], ['drag', 'Drag a ten into the bucket']]);
    const edit = {
      h: () => ['How many hundreds? (0 to 9)', s.h, n => n <= 9 && B.set(s, 'h', n)],
      t: () => ['How many tens? (0 to 30)', s.t, n => n <= 30 && B.set(s, 't', n)],
      o: () => ['How many ones? (0 to 40)', s.o, n => n <= 40 && B.set(s, 'o', n)],
      n: () => ['Make a number (0 to 999)', B.value(s), n => n <= 999 && B.setNum(s, n)],
    };
    function draw(r) {
      if (r === 'reset') B.reset(s);
      const out = B.render(s); v.box.innerHTML = out.svg; v.fit.set(out.W, out.H);
      readout(v.read, s, B.read(s), { edit, redraw: draw, eq: true });
    }
    // gestures
    let g = null, ghost = null, lasso = null;
    const colAt = x => x < 390 ? 'h' : x < 930 ? 't' : 'o';
    const svg = () => v.box.querySelector('svg');
    const sel = (c, k, on) => { const el = v.box.querySelector(`.it[data-it="${c}"][data-k="${k}"]`); if (el) el.classList.toggle('sel', on); };
    const hiCol = c => v.box.querySelectorAll('.colbg').forEach(r => r.classList.toggle('hi', r.dataset.col === c));
    v.box.addEventListener('pointerdown', e => {
      if (e.button) return;
      const p = TL.svgPt(svg(), e), it = e.target.closest('.it');
      g = { x: e.clientX, y: e.clientY, p, it: it ? [it.dataset.it, +it.dataset.k] : null, mode: null, n: 0 };
      v.box.setPointerCapture(e.pointerId);
    });
    v.box.addEventListener('pointermove', e => {
      if (!g) return;
      if (!g.mode && Math.hypot(e.clientX - g.x, e.clientY - g.y) > 12) {
        g.mode = g.it ? 'drag' : 'lasso';
        if (g.mode === 'drag') { ghost = document.createElement('div'); ghost.className = 'w-ghost'; document.body.appendChild(ghost); sel(g.it[0], g.it[1], true); }
        else { g.c = colAt(g.p[0]); lasso = document.createElementNS('http://www.w3.org/2000/svg', 'rect'); lasso.setAttribute('class', 'w-lasso'); lasso.setAttribute('rx', 16); svg().appendChild(lasso); }
      }
      const p = TL.svgPt(svg(), e);
      if (g.mode === 'drag') {
        const tc = colAt(p[0]), c = g.it[0], d = ORDER[tc] - ORDER[c];
        ghost.style.left = e.clientX + 'px'; ghost.style.top = e.clientY + 'px';
        ghost.textContent = d === 1 ? `Make 1 ${B.NAME[tc]}` : d === -1 ? `Break into 10 ${B.NAME[tc]}s` : `1 ${B.NAME[c]}`;
        ghost.classList.toggle('go', Math.abs(d) === 1); hiCol(Math.abs(d) === 1 ? tc : '');
        g.tc = tc;
      } else if (g.mode === 'lasso') {
        const x = Math.min(p[0], g.p[0]), y = Math.min(p[1], g.p[1]), w = Math.abs(p[0] - g.p[0]), h = Math.abs(p[1] - g.p[1]);
        Object.entries({ x, y, width: w, height: h }).forEach(([a, b]) => lasso.setAttribute(a, b));
        g.n = 0;
        const cnt = g.c === 't' ? s.t : g.c === 'o' ? s.o : 0;
        for (let k = 0; k < cnt; k++) {
          const [bx, by, bw, bh] = B.box(s, g.c, k), cx = bx + bw / 2, cy = by + bh / 2, inn = cx > x && cx < x + w && cy > y && cy < y + h;
          sel(g.c, k, inn); if (inn) g.n++;
        }
        lasso.classList.toggle('ten', g.n >= 10);
      }
    });
    const end = () => {
      if (!g) return;
      const G0 = g; g = null;
      if (ghost) { ghost.remove(); ghost = null; }
      if (lasso) { lasso.remove(); lasso = null; }
      if (!G0.mode) {
        if (!G0.it) return;
        const [c] = G0.it;
        if (c === 'o') return TL.toast(win.body, 'Circle 10 ones to make a ten');
        if (!B.brk(s, c)) TL.toast(win.body, B.why(s, 'brk', c));
        return draw();
      }
      if (G0.mode === 'drag') {
        const c = G0.it[0], tc = G0.tc, d = ORDER[tc] - ORDER[c];
        if (d === 1 && !B.make(s, tc)) TL.toast(win.body, B.why(s, 'make', tc));
        else if (d === -1 && !B.brk(s, c)) TL.toast(win.body, B.why(s, 'brk', c));
        return draw();
      }
      if (G0.n >= 10) { const to = G0.c === 'o' ? 't' : 'h'; if (B.make(s, to)) TL.toast(win.body, G0.c === 'o' ? '10 ones make 1 ten' : '10 tens make 1 hundred'); else TL.toast(win.body, B.why(s, 'make', to)); }
      else if (G0.n) TL.toast(win.body, `${G0.n} circled. Circle 10 to make a ${G0.c === 'o' ? 'ten' : 'hundred'}`);
      draw();
    };
    v.box.addEventListener('pointerup', end); v.box.addEventListener('pointercancel', end);
    draw();
  }

  /* ---------- decimal grid ---------- */
  function grid(s, win) {
    const v = scaffold(win, 84);
    v.head.innerHTML = `<div class="w-gh"><div class="w-colh in"><button class="w-step" data-gd="-1" aria-label="Shade one less">${icon('minus')}</button><span>Shade</span>` +
      `<button class="w-step" data-gd="1" aria-label="Shade one more">${icon('plus')}</button></div>` +
      `<div class="w-seg" role="group" aria-label="Cut the grid into"><button data-mode="tenths">Tenths</button><button data-mode="hundredths">Hundredths</button></div></div>`;
    v.head.onclick = e => {
      const b = e.target.closest('button'); if (!b) return;
      if (b.dataset.gd) { if (!G.add(s, +b.dataset.gd)) TL.toast(win.body, +b.dataset.gd > 0 ? 'The grid is full' : 'Nothing is shaded'); }
      if (b.dataset.mode) G.setMode(s, b.dataset.mode);
      draw();
    };
    how(v.how, [['tap', 'Tap a part to shade up to it'], ['drag', 'Drag across to paint'], ['split', 'Hundredths: see 0.7 = 0.70']]);
    const edit = { d: () => ['Type a decimal (0 to 1)', G.dec(s), n => G.setVal(s, n), true] };
    function draw(r) {
      if (r === 'reset') G.reset(s);
      v.head.querySelectorAll('[data-mode]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.mode === s.mode)));
      const out = G.render(s); v.box.innerHTML = out.svg; v.fit.set(out.W, out.H);
      readout(v.read, s, G.read(s), { edit, redraw: draw });
    }
    let g = null;
    v.box.addEventListener('pointerdown', e => {
      const u = e.target.closest('[data-u]'); if (!u || e.button) return;
      g = { i: +u.dataset.u, moved: false }; v.box.setPointerCapture(e.pointerId);
    });
    v.box.addEventListener('pointermove', e => {
      if (!g) return;
      const u = TL.hitAt(e.clientX, e.clientY, '[data-u]'); if (!u) return;
      const i = +u.dataset.u; if (i === g.i && !g.moved) return;
      g.moved = true; g.i = i; G.paintTo(s, i); draw();
    });
    const end = () => { if (!g) return; if (!g.moved) { G.shadeTo(s, g.i); draw(); } g = null; };
    v.box.addEventListener('pointerup', end); v.box.addEventListener('pointercancel', () => { g = null; });
    draw();
  }

  /* ---------- number line ---------- */
  function line(s, win) {
    const v = scaffold(win, 72);
    const head = () => {
      v.head.innerHTML = `<div class="w-range">From <button data-r="from">${fmt(s.from)}</button> to <button data-r="to">${fmt(s.to)}</button> counting by <button data-r="step">${fmt(s.step)}</button></div>`;
    };
    v.head.onclick = e => {
      const b = e.target.closest('[data-r]'); if (!b) return; const k = b.dataset.r;
      TL.keypad({ anchor: b, title: { from: 'Start the line at', to: 'End the line at', step: 'Count by' }[k], value: s[k], onOk: val => {
        const r = { from: s.from, to: s.to, step: s.step }; r[k] = +val;
        if (!N.setRange(s, r.from, r.to, r.step)) TL.toast(win.body, 'Use 2 to 20 equal steps'); draw();
      } });
    };
    how(v.how, [['jump', 'Drag from number to number to jump'], ['tap', 'Tap the faint jump to show it'], ['mark', 'Tap a number to mark it']]);
    let g = null, preview = null, hi = null;
    const nearest = x => TL.clamp(s.from + Math.round((x - 60) / 980 * (s.to - s.from) / s.step) * s.step, s.from, s.to);
    function draw(r) {
      if (r === 'reset') N.reset(s);
      head();
      const out = N.render(s, { ghostNext: 'tap to show the next jump', preview, hi }); v.box.innerHTML = out.svg; v.fit.set(out.W, out.H);
      readout(v.read, s, N.read(s), { redraw: draw });
    }
    v.box.addEventListener('pointerdown', e => {
      if (e.button) return;
      const q = e.target.closest('[data-q]'), nj = e.target.closest('[data-nj]'), jp = e.target.closest('[data-jump]'), tk = e.target.closest('[data-tick]');
      if (q) { s.rev[q.dataset.q] = true; return draw(); }
      if (nj) { N.next(s); return draw(); }
      g = { x: e.clientX, y: e.clientY, jump: jp ? +jp.dataset.jump : null, a: tk ? +tk.dataset.tick : null, moved: false };
      v.box.setPointerCapture(e.pointerId);
    });
    v.box.addEventListener('pointermove', e => {
      if (!g || g.a == null) return;
      if (!g.moved && Math.hypot(e.clientX - g.x, e.clientY - g.y) < 12) return;
      g.moved = true;
      const x = TL.svgPt(v.box.querySelector('svg'), e)[0];
      preview = { a: g.a, x }; hi = nearest(x); draw();
    });
    const end = () => {
      if (!g) return;
      g = null; preview = null; hi = null; draw();
    };
    v.box.addEventListener('pointerup', e => {
      if (!g) return;
      const G0 = g;
      if (G0.moved && G0.a != null) { const b = nearest(TL.svgPt(v.box.querySelector('svg'), e)[0]); if (b !== G0.a) { N.addJump(s, G0.a, b); TL.toast(win.body, `Jump ${N.lbl({ a: G0.a, b })}`); } }
      else if (G0.jump != null) { s.jumps = s.jumps.slice(0, G0.jump); s.shown = Math.min(s.shown, G0.jump); s.marker = N.land(s); TL.toast(win.body, 'Jump taken away'); }
      else if (G0.a != null) s.marker = G0.a;
      end();
    });
    v.box.addEventListener('pointercancel', end);
    draw();
  }

  TL.page({ opt: 'W', name: 'Direct touch', build(k, s, win) { ({ bundles, grid, line })[k](s, win); } });
})();
