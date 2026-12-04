/* Option Y "Context actions": nothing on screen but the picture until you tap it. Tapping a column, bundle,
   strip, number or jump opens a small bubble of actions right there. The values sit in the header as fields:
   "?" until tapped, then tap again to change them. One big eye toggle shows every answer. */
(function () {
  'use strict';
  const { B, G, N, icon, esc, fmt } = TL;

  function scaffold(win) {
    win.body.innerHTML = `<div class="y-vals"></div><div class="y-main"><div class="pic-host"><div class="pic"><div class="pic-head"></div><div class="pic-svg"></div></div></div>` +
      `<div class="y-foot"><p class="y-hint">${icon('tap')}Tap anything in the picture to see what you can do</p><button class="y-eye"></button></div></div>`;
    const q = s => win.body.querySelector(s), pic = q('.pic');
    const f = TL.fitter(q('.pic-host'), pic, 0);
    win.el.addEventListener('tl-resize', () => f.fit());
    return { vals: q('.y-vals'), box: q('.pic-svg'), fit: f, hint: q('.y-hint'), eye: q('.y-eye'), main: q('.y-main') };
  }
  // header value fields + quiet settings at the right
  function values(v, s, items, { edit, settings = [], redraw, win, reset }) {
    v.vals.innerHTML = '<div class="y-fields">' + items.map((it, i) => {
      const on = TL.shown(s, it.k);
      return (it.k === 'n' && i ? '<span class="y-eq">=</span>' : '') + `<label class="y-f${it.big ? ' big' : ''}"><span>${esc(it.label)}</span>` +
        `<button data-k="${it.k}" class="${on ? 'on' : 'q'}" aria-label="${esc(it.label)}${on ? ': ' + esc(it.val) : ', hidden'}">${on ? TL.valHTML(it) : '?'}</button></label>`;
    }).join('') + '</div>' + `<div class="y-set">${settings.map(p => typeof p === 'string' ? `<span>${esc(p)}</span>` : `<button data-f="${p.f}">${esc(p.v)}</button>`).join('')}` +
      `<button class="y-reset" data-reset title="Start again">${icon('reset')}<span>Start again</span></button></div>`;
    v.vals.onclick = e => {
      const b = e.target.closest('button'); if (!b) return;
      if (b.hasAttribute('data-reset')) { reset(); return redraw(); }
      if (b.dataset.f) { const p = settings.find(x => x.f === b.dataset.f); return TL.keypad({ anchor: b, title: p.title, value: p.raw, onOk: val => { p.ok(+val) === false && TL.toast(win.body, p.bad); redraw(); } }); }
      const k = b.dataset.k;
      if (!TL.shown(s, k)) { s.rev[k] = true; return redraw(); }
      if (edit && edit[k]) { const [title, val, ok, dot] = edit[k](); TL.keypad({ anchor: b, title, value: val, dot, onOk: x => { ok(+x) === false ? TL.toast(win.body, 'That number does not fit') : redraw(); } }); }
      else { s.all = false; s.rev[k] = false; redraw(); }
    };
    const all = !TL.anyHidden(s, items);
    v.eye.innerHTML = icon(all ? 'eyeoff' : 'eye') + `<span>${all ? 'Hide answer' : 'Show answer'}</span>`;
    v.eye.setAttribute('aria-pressed', String(all));
    v.eye.onclick = () => { s.all = !all; s.rev = {}; redraw(); };
  }
  // the action bubble: acts in place and stays open so a second tap repeats (+1, +1, ...)
  function bubble(v, at, actsFn, run) {
    const paint = el => {
      el.innerHTML = `<div class="y-bt">${esc(actsFn().title)}</div><div class="y-ba">` + actsFn().acts.map(a =>
        `<button data-a="${a.id}"${a.dis ? ' aria-disabled="true"' : ''}${a.pri ? ' class="pri"' : ''}>${icon(a.ic)}<span>${esc(a.label)}</span></button>`).join('') + '</div>';
    };
    const el = TL.popup('', at, 'bub y-bub', 'above', () => run(null));
    paint(el); TL.place(el, at, 'above');
    el.addEventListener('click', e => { const b = e.target.closest('[data-a]'); if (!b) return; run(b.dataset.a, b.getAttribute('aria-disabled') === 'true'); if (el.isConnected) paint(el); });
    v.hint.classList.add('gone');
  }
  // closing a bubble only drops the highlight (no redraw, so the tap that closed it still lands)
  const unhi = v => v.box.querySelectorAll('.hi, .sel').forEach(x => x.classList.remove('hi', 'sel'));
  const pt = e => ({ left: e.clientX - 4, top: e.clientY - 4, right: e.clientX + 4, bottom: e.clientY + 4, width: 8, height: 8 });

  /* ---------- hundreds, tens and ones ---------- */
  function bundles(s, win) {
    const v = scaffold(win);
    let hi = '';
    const PL = { h: 'hundred', t: 'ten', o: 'one' };
    const edit = {
      h: () => ['How many hundreds? (0 to 9)', s.h, n => n <= 9 && B.set(s, 'h', n)],
      t: () => ['How many tens? (0 to 30)', s.t, n => n <= 30 && B.set(s, 't', n)],
      o: () => ['How many ones? (0 to 40)', s.o, n => n <= 40 && B.set(s, 'o', n)],
      n: () => ['Make a number (0 to 999)', B.value(s), n => n <= 999 && B.setNum(s, n)],
    };
    function draw() {
      values(v, s, B.read(s), { edit, redraw: draw, win, reset: () => B.reset(s) });
      const out = B.render(s, { hi, labels: true }); v.box.innerHTML = out.svg; v.fit.set(out.W, out.H);
    }
    const acts = c => () => ({
      title: { h: 'Hundreds', t: 'Tens', o: 'Ones' }[c],
      acts: (c === 'h' ? [{ id: 'brk', ic: 'brk', label: 'Break into 10 tens', dis: !s.h, pri: true }]
        : c === 't' ? [{ id: 'brk', ic: 'brk', label: 'Break into 10 ones', dis: !s.t, pri: true }, { id: 'make', ic: 'make', label: 'Make a hundred', dis: s.t < 10 }]
          : [{ id: 'make', ic: 'make', label: 'Make a ten', dis: s.o < 10, pri: true }]).concat(
        [{ id: 'add', ic: 'plus', label: `Add a ${PL[c]}` }, { id: 'sub', ic: 'minus', label: `Take a ${PL[c]}`, dis: !s[c] }]),
    });
    v.box.addEventListener('click', e => {
      const it = e.target.closest('.it'), col = e.target.closest('[data-col]');
      const c = it ? it.dataset.it : col ? col.dataset.col : null; if (!c) return TL.closePops();
      hi = c; draw();
      bubble(v, pt(e), acts(c), (a, dis) => {
        if (!a) { hi = ''; return unhi(v); }
        if (a === 'brk') { if (!B.brk(s, c)) TL.toast(win.body, B.why(s, 'brk', c)); }
        else if (a === 'make') { const to = c === 'o' ? 't' : 'h'; if (!B.make(s, to)) TL.toast(win.body, B.why(s, 'make', to)); }
        else if (!B.add(s, c, a === 'add' ? 1 : -1)) TL.toast(win.body, B.why(s, a, c));
        void dis; draw();
      });
    });
    draw();
  }

  /* ---------- decimal grid ---------- */
  function grid(s, win) {
    const v = scaffold(win);
    let hi = null;
    const edit = { d: () => ['Type a decimal (0 to 1)', G.dec(s), n => G.setVal(s, n), true] };
    function draw() {
      values(v, s, G.read(s), { edit, redraw: draw, win, reset: () => G.reset(s) });
      const out = G.render(s, { hi }); v.box.innerHTML = out.svg; v.fit.set(out.W, out.H);
    }
    v.box.addEventListener('click', e => {
      const u = e.target.closest('[data-u]'); if (!u) return TL.closePops();
      let i = +u.dataset.u; hi = i; draw();
      const unit = () => s.mode === 'tenths' ? 'tenth' : 'hundredth';
      bubble(v, pt(e), () => ({
        title: `This ${unit()}`,
        acts: [{ id: 'to', ic: 'plus', label: 'Shade up to here', pri: true }, { id: 'from', ic: 'minus', label: 'Unshade from here', dis: s.s <= i * G.step(s) },
          s.mode === 'tenths' ? { id: 'cut', ic: 'split', label: 'Cut into hundredths' } : { id: 'cut', ic: 'join', label: 'Join into tenths' }],
      }), a => {
        if (!a) { hi = null; return unhi(v); }
        if (a === 'to') G.paintTo(s, i);
        else if (a === 'from') s.s = Math.min(s.s, i * G.step(s));
        else { const tenths = s.mode === 'tenths'; G.setMode(s, tenths ? 'hundredths' : 'tenths'); i = tenths ? i * 10 + 9 : Math.floor(i / 10); hi = i; }
        draw();
      });
    });
    draw();
  }

  /* ---------- number line ---------- */
  function line(s, win) {
    const v = scaffold(win);
    let hi = null, selJ = null;
    s.jhide = s.jhide || {};
    const edit = { s: () => ['Start at', N.startAt(s), n => { if (n < s.from || n > s.to) return false; s.jumps = []; s.shown = 0; s.marker = n; }] };
    function draw() {
      const rng = (f, t) => r => { const x = { from: s.from, to: s.to, step: s.step }; x[f] = r; return N.setRange(s, x.from, x.to, x.step); };
      values(v, s, N.read(s), { edit, redraw: draw, win, reset: () => { N.reset(s); s.jhide = {}; }, settings: [{ f: 'from', v: fmt(s.from), raw: s.from, title: 'Start the line at', ok: rng('from'), bad: 'Use 2 to 20 equal steps' }, ' to ',
        { f: 'to', v: fmt(s.to), raw: s.to, title: 'End the line at', ok: rng('to'), bad: 'Use 2 to 20 equal steps' }, ' by ', { f: 'step', v: fmt(s.step), raw: s.step, title: 'Count by', ok: rng('step'), bad: 'Use 2 to 20 equal steps' }] });
      const out = N.render(s, { hi, selJ, ghostNext: 'tap: next jump' }); v.box.innerHTML = out.svg; v.fit.set(out.W, out.H);
    }
    v.box.addEventListener('click', e => {
      const q = e.target.closest('[data-q]'), nj = e.target.closest('[data-nj]'), jp = e.target.closest('[data-jump]'), tk = e.target.closest('[data-tick]');
      if (q) { s.rev[q.dataset.q] = true; return draw(); }
      if (nj) { N.next(s); return draw(); }
      if (jp) {
        const i = +jp.dataset.jump; selJ = i; draw();
        return bubble(v, pt(e), () => ({ title: `Jump ${N.lbl(s.jumps[i] || { a: 0, b: 0 })}`, acts: [s.jhide[i] && !TL.shown(s, 'j' + i) ? { id: 'show', ic: 'eye', label: 'Show the size', pri: true } : { id: 'hide', ic: 'eyeoff', label: 'Hide the size (?)', pri: true },
          { id: 'del', ic: 'close', label: 'Take this jump away' }] }), a => {
          if (!a) { selJ = null; return unhi(v); }
          if (a === 'hide') { s.jhide[i] = true; s.rev['j' + i] = false; s.all = false; }
          if (a === 'show') s.rev['j' + i] = true;
          if (a === 'del') { s.jumps = s.jumps.slice(0, i); s.shown = Math.min(s.shown, i); s.marker = N.land(s); TL.closePops(); }
          draw();
        });
      }
      if (!tk) return TL.closePops();
      const t = +tk.dataset.tick; hi = t; draw();
      bubble(v, pt(e), () => ({ title: fmt(t), acts: [{ id: 'jump', ic: 'jump', label: `Jump here from ${fmt(N.land(s))}`, dis: N.land(s) === t, pri: true }, { id: 'start', ic: 'mark', label: 'Start here' },
        s.hide[t] ? { id: 'unhide', ic: 'eye', label: 'Show this number' } : { id: 'hide', ic: 'eyeoff', label: 'Hide this number (?)' }] }), a => {
        if (!a) { hi = null; return unhi(v); }
        if (a === 'jump') { if (!N.addJump(s, N.land(s), t)) TL.toast(win.body, 'You are already there'); }
        if (a === 'start') { s.jumps = []; s.shown = 0; s.marker = t; }
        if (a === 'hide') { s.hide[t] = true; s.rev['v' + t] = false; s.all = false; }
        if (a === 'unhide') { delete s.hide[t]; }
        draw();
      });
    });
    draw();
  }

  TL.page({ opt: 'Y', name: 'Context actions', build(k, s, win) { ({ bundles, grid, line })[k](s, win); } });
})();
