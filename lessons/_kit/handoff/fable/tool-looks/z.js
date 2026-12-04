/* Option Z "Steps and readout": a segmented mode switch in the title bar (Explore · Make · Break); the readout
   is a big place value chart under the picture where each digit is tapped to show it, then tapped to change it;
   one primary button whose job follows the mode. */
(function () {
  'use strict';
  const { B, G, N, icon, esc, fmt } = TL;

  function scaffold(win, modes, mode, onMode) {
    const seg = document.createElement('div'); seg.className = 'z-modes'; seg.setAttribute('role', 'tablist'); seg.setAttribute('aria-label', 'Mode');
    win.slot.appendChild(seg);
    const paintModes = m => { seg.innerHTML = modes.map(([k, l]) => `<button role="tab" data-m="${k}" aria-selected="${k === m}">${esc(l)}</button>`).join(''); };
    paintModes(mode);
    seg.onclick = e => { const b = e.target.closest('[data-m]'); if (b) { paintModes(b.dataset.m); onMode(b.dataset.m); } };
    win.body.innerHTML = `<div class="z-main"><div class="z-tip"><span class="z-tipt"></span><button class="z-again">${icon('reset')}<span>Start again</span></button></div>` +
      `<div class="pic-host"><div class="pic"><div class="pic-head"></div><div class="pic-svg"></div></div></div><div class="z-foot"><div class="z-chart"></div><button class="z-pri"></button></div></div>`;
    const q = s => win.body.querySelector(s), pic = q('.pic');
    const f = TL.fitter(q('.pic-host'), pic, 0);
    win.el.addEventListener('tl-resize', () => f.fit());
    return { tip: q('.z-tipt'), again: q('.z-again'), box: q('.pic-svg'), fit: f, chart: q('.z-chart'), pri: q('.z-pri') };
  }
  // chart: [{k, head, val, cls, edit: () => {...}}] ; cells show "?" until tapped
  function chart(v, s, cells, redraw, win) {
    v.chart.innerHTML = cells.map(c => c.sep ? `<div class="z-sep">${esc(c.sep)}</div>` : `<div class="z-cell ${c.cls || ''}"><div class="z-h">${esc(c.head)}</div>` +
      `<button class="z-d${TL.shown(s, c.k) ? '' : ' q'}" data-k="${c.k}" aria-label="${esc(c.head)}${TL.shown(s, c.k) ? ': ' + esc(c.val) : ', hidden'}">${TL.shown(s, c.k) ? (c.html || esc(c.val)) : '?'}</button></div>`).join('');
    v.chart.onclick = e => {
      const b = e.target.closest('[data-k]'); if (!b) return; const c = cells.find(x => x.k === b.dataset.k);
      if (!TL.shown(s, c.k)) { s.rev[c.k] = true; return redraw(); }
      if (!c.edit) return;
      const ed = c.edit();
      if (ed.digit) TL.digits({ anchor: b, value: c.val, max: ed.max, title: ed.title, onPick: d => { if (ed.ok(d) === false) TL.toast(win.body, ed.bad || 'That does not fit'); redraw(); } });
      else TL.keypad({ anchor: b, title: ed.title, value: ed.value, dot: ed.dot, pref: 'above', onOk: x => { if (ed.ok(+x) === false) TL.toast(win.body, ed.bad || 'That does not fit'); redraw(); } });
    };
  }
  function primary(v, { ic, label, sub, dis, on }) {
    v.pri.innerHTML = icon(ic) + `<span><b>${esc(label)}</b>${sub ? `<small>${esc(sub)}</small>` : ''}</span>`;
    v.pri.classList.toggle('dim', !!dis); v.pri.setAttribute('aria-pressed', String(!!on));
  }
  const allKeys = (s, keys) => keys.every(k => TL.shown(s, k));
  const toggleAll = (s, keys) => { const a = allKeys(s, keys); s.all = !a; s.rev = {}; };

  /* ---------- hundreds, tens and ones ---------- */
  function bundles(s, win) {
    let mode = 'explore';
    const TIP = { explore: 'Tap a column to add one. Tap a stick or bundle to take it away.', make: 'Tap the ones to make a ten. Tap the tens to make a hundred.', brk: 'Tap a ten or a hundred to break it.' };
    const v = scaffold(win, [['explore', 'Explore'], ['make', 'Make'], ['brk', 'Break']], mode, m => { mode = m; draw(); });
    const KEYS = ['h', 't', 'o', 'n'];
    const lim = c => ({ digit: true, max: 9, title: `How many ${{ h: 'hundreds', t: 'tens', o: 'ones' }[c]}?`, ok: d => B.set(s, c, d) });
    function draw() {
      v.tip.textContent = TIP[mode];
      chart(v, s, [{ k: 'h', head: 'Hundreds', val: String(s.h), cls: 'h', edit: () => lim('h') }, { k: 't', head: 'Tens', val: String(s.t), cls: 't', edit: () => lim('t') },
        { k: 'o', head: 'Ones', val: String(s.o), cls: 'o', edit: () => lim('o') }, { sep: '=' },
        { k: 'n', head: 'Number', val: fmt(B.value(s)), cls: 'n', edit: () => ({ title: 'Make a number (0 to 999)', value: B.value(s), ok: n => n <= 999 && B.setNum(s, n) }) }], draw, win);
      if (mode === 'explore') { const a = allKeys(s, KEYS); primary(v, { ic: a ? 'eyeoff' : 'eye', label: a ? 'Hide the answer' : 'Show the answer', on: a }); }
      if (mode === 'make') { const to = s.o >= 10 ? 't' : 'h'; primary(v, { ic: 'make', label: to === 't' ? 'Make a ten' : 'Make a hundred', sub: to === 't' ? '10 ones → 1 ten' : '10 tens → 1 hundred', dis: s.o < 10 && s.t < 10 }); }
      if (mode === 'brk') { const c = s.t ? 't' : 'h'; primary(v, { ic: 'brk', label: c === 't' ? 'Break a ten' : 'Break a hundred', sub: c === 't' ? '1 ten → 10 ones' : '1 hundred → 10 tens', dis: !s.t && !s.h }); }
      const out = B.render(s, { labels: true }); v.box.innerHTML = out.svg; v.fit.set(out.W, out.H);
    }
    v.pri.onclick = () => {
      if (mode === 'explore') toggleAll(s, KEYS);
      if (mode === 'make') { const to = s.o >= 10 ? 't' : 'h'; if (!B.make(s, to)) TL.toast(win.body, 'You need 10 ones or 10 tens to make a bundle'); }
      if (mode === 'brk') { const c = s.t ? 't' : 'h'; if (!B.brk(s, c)) TL.toast(win.body, B.why(s, 'brk', c)); }
      draw();
    };
    v.again.onclick = () => { B.reset(s); draw(); };
    v.box.addEventListener('click', e => {
      const it = e.target.closest('.it'), col = e.target.closest('[data-col]'); if (!it && !col) return;
      const c = it ? it.dataset.it : col.dataset.col;
      if (mode === 'explore') { if (!B.add(s, c, it ? -1 : 1)) TL.toast(win.body, B.why(s, it ? 'sub' : 'add', c)); }
      if (mode === 'make') { if (c === 'h') TL.toast(win.body, 'Tap the ones or the tens to make a bundle'); else { const to = c === 'o' ? 't' : 'h'; if (!B.make(s, to)) TL.toast(win.body, B.why(s, 'make', to)); } }
      if (mode === 'brk') { if (c === 'o') TL.toast(win.body, 'A one cannot break'); else if (!B.brk(s, c)) TL.toast(win.body, B.why(s, 'brk', c)); }
      draw();
    });
    draw();
  }

  /* ---------- decimal grid ---------- */
  function grid(s, win) {
    let mode = 'shade';
    const TIP = { explore: 'Tap a part to hear what it is worth.', shade: 'Tap or drag across the grid to shade.', split: 'Cut each tenth into 10 hundredths, or join them back.' };
    const v = scaffold(win, [['explore', 'Explore'], ['shade', 'Shade'], ['split', 'Split']], mode, m => { mode = m; draw(); });
    const KEYS = ['d0', 'd1', 'd2', 'f'];
    const dig = () => { const n = s.s; return [n === 100 ? 1 : 0, Math.floor((n % 100) / 10), n % 10]; };
    const setDig = (p, d) => { const g = dig(); g[p] = d; const n = g[0] * 100 + g[1] * 10 + g[2]; if (n > 100) return false; s.s = n; if (p === 2 && d) s.mode = 'hundredths'; };
    function draw() {
      v.tip.textContent = TIP[mode];
      const [o, t, h] = dig(), tm = s.mode === 'tenths', n = tm ? s.s / 10 : s.s, d = tm ? 10 : 100;
      const cells = [{ k: 'd0', head: 'Ones', val: String(o), cls: 'o', edit: () => ({ digit: true, max: 1, title: 'Ones', ok: x => setDig(0, x), bad: 'The grid shows up to 1' }) }, { sep: '.' },
        { k: 'd1', head: 'Tenths', val: String(t), cls: 't', edit: () => ({ digit: true, max: 9, title: 'Tenths', ok: x => setDig(1, x), bad: 'The grid shows up to 1' }) }];
      if (!tm) cells.push({ k: 'd2', head: 'Hundredths', val: String(h), cls: 'h', edit: () => ({ digit: true, max: 9, title: 'Hundredths', ok: x => setDig(2, x), bad: 'The grid shows up to 1' }) });
      cells.push({ sep: '=' }, { k: 'f', head: 'Fraction', val: `${n}/${d}`, html: TL.fracHTML(n, d), cls: 'n' });
      chart(v, s, cells, draw, win);
      const keys = tm ? KEYS.filter(k => k !== 'd2') : KEYS;
      if (mode === 'explore') { const a = allKeys(s, keys); primary(v, { ic: a ? 'eyeoff' : 'eye', label: a ? 'Hide the answer' : 'Show the answer', on: a }); }
      if (mode === 'shade') primary(v, { ic: 'plus', label: `Shade 1 more ${tm ? 'tenth' : 'hundredth'}`, dis: s.s >= 100 });
      if (mode === 'split') primary(v, tm ? { ic: 'split', label: 'Cut into hundredths', sub: '1 tenth → 10 hundredths' } : { ic: 'join', label: 'Join into tenths', sub: '10 hundredths → 1 tenth' });
      const out = G.render(s); v.box.innerHTML = out.svg; v.fit.set(out.W, out.H);
    }
    v.pri.onclick = () => {
      if (mode === 'explore') toggleAll(s, s.mode === 'tenths' ? KEYS.filter(k => k !== 'd2') : KEYS);
      if (mode === 'shade' && !G.add(s, 1)) TL.toast(win.body, 'The grid is full');
      if (mode === 'split') G.setMode(s, s.mode === 'tenths' ? 'hundredths' : 'tenths');
      draw();
    };
    v.again.onclick = () => { G.reset(s); draw(); };
    let g = null;
    v.box.addEventListener('pointerdown', e => {
      const u = e.target.closest('[data-u]'); if (!u || e.button) return;
      if (mode === 'explore') return TL.toast(win.body, s.mode === 'tenths' ? '1 tenth = 0.1 = 10 hundredths' : '1 hundredth = 0.01');
      if (mode === 'split') { G.setMode(s, s.mode === 'tenths' ? 'hundredths' : 'tenths'); return draw(); }
      g = { i: +u.dataset.u, moved: false }; v.box.setPointerCapture(e.pointerId);
    });
    v.box.addEventListener('pointermove', e => {
      if (!g) return; const u = TL.hitAt(e.clientX, e.clientY, '[data-u]'); if (!u) return;
      const i = +u.dataset.u; if (i === g.i && !g.moved) return; g.moved = true; g.i = i; G.paintTo(s, i); draw();
    });
    v.box.addEventListener('pointerup', () => { if (!g) return; if (!g.moved) { G.shadeTo(s, g.i); draw(); } g = null; });
    v.box.addEventListener('pointercancel', () => { g = null; });
    draw();
  }

  /* ---------- number line ---------- */
  function line(s, win) {
    let mode = 'explore';
    const TIP = { explore: 'Show the jumps one at a time. Tap a ? to check it.', jump: 'Tap a number to jump there.', hide: 'Tap a number to hide it behind a ?' };
    const v = scaffold(win, [['explore', 'Explore'], ['jump', 'Jump'], ['hide', 'Hide']], mode, m => { mode = m; draw(); });
    const keys = () => ['s', 'l'].concat(s.jumps.slice(0, s.shown).map((j, i) => 'j' + i));
    const resize = (i, d) => {   // change jump i to size d (keeps direction); the later jumps move along
      const j = s.jumps[i], old = j.b - j.a, nd = Math.sign(old || 1) * Math.abs(d), delta = nd - old;
      const js = s.jumps.map((x, k) => k < i ? x : k === i ? { a: x.a, b: x.b + delta } : { a: x.a + delta, b: x.b + delta });
      if (!d || js.some(x => x.a < s.from || x.b < s.from || x.a > s.to || x.b > s.to)) return false;
      s.jumps = js; s.marker = N.land(s);
    };
    function draw() {
      v.tip.textContent = TIP[mode];
      const cells = [{ k: 's', head: 'Start', val: fmt(N.startAt(s)), cls: 'o', edit: () => ({ title: 'Start at', value: N.startAt(s), ok: n => { if (n < s.from || n > s.to) return false; s.jumps = []; s.shown = 0; s.marker = n; } }) }];
      s.jumps.slice(0, s.shown).forEach((j, i) => cells.push({ k: 'j' + i, head: `Jump ${i + 1}`, val: N.lbl(j), cls: 't', edit: () => ({ title: `Jump ${i + 1} is`, value: Math.abs(j.b - j.a), ok: n => resize(i, n), bad: 'That jump goes off the line' }) }));
      cells.push({ sep: '→' }, { k: 'l', head: 'Land on', val: fmt(N.land(s)), cls: 'n' });
      chart(v, s, cells, draw, win);
      if (mode === 'explore') primary(v, s.shown < s.jumps.length ? { ic: 'next', label: 'Next jump', sub: `${s.shown} of ${s.jumps.length} shown` } : { ic: allKeys(s, keys()) ? 'eyeoff' : 'eye', label: allKeys(s, keys()) ? 'Hide the answer' : 'Show the answer', on: allKeys(s, keys()) });
      if (mode === 'jump') primary(v, { ic: 'undo', label: 'Undo jump', dis: !s.shown });
      if (mode === 'hide') { const any = Object.keys(s.hide).length; primary(v, { ic: 'eye', label: 'Show every number', dis: !any }); }
      const out = N.render(s, { hi: null }); v.box.innerHTML = out.svg; v.fit.set(out.W, out.H);
    }
    v.pri.onclick = () => {
      if (mode === 'explore') { if (!N.next(s)) toggleAll(s, keys()); }
      if (mode === 'jump' && !N.undo(s)) TL.toast(win.body, 'No jumps to undo');
      if (mode === 'hide') s.hide = {};
      draw();
    };
    v.again.onclick = () => { N.reset(s); draw(); };
    v.box.addEventListener('click', e => {
      const q = e.target.closest('[data-q]'), tk = e.target.closest('[data-tick]');
      if (q && mode !== 'hide') { s.rev[q.dataset.q] = true; return draw(); }
      if (!tk && !q) return;
      const t = tk ? +tk.dataset.tick : +q.dataset.q.slice(1);
      if (mode === 'explore') s.marker = t;
      if (mode === 'jump') { if (!N.addJump(s, N.land(s), t)) TL.toast(win.body, 'You are already there'); }
      if (mode === 'hide') { if (s.hide[t]) delete s.hide[t]; else { s.hide[t] = true; s.rev['v' + t] = false; s.all = false; } }
      draw();
    });
    draw();
  }

  TL.page({ opt: 'Z', name: 'Steps and readout', build(k, s, win) { ({ bundles, grid, line })[k](s, win); } });
})();
