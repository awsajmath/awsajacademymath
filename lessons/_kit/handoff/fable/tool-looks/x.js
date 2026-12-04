/* Option X "Side rail": the picture fills the window; one slim rail of big labelled buttons grouped by meaning
   (Place, Make/Break, Add/Take, Show); the start numbers sit in a calm strip under the title, always visible. */
(function () {
  'use strict';
  const { B, G, N, icon, esc, fmt } = TL;

  function scaffold(win) {
    win.body.innerHTML = `<div class="x-strip"></div><div class="x-main"><nav class="x-rail" aria-label="Actions"></nav>` +
      `<div class="x-pic"><div class="pic-host"><div class="pic"><div class="pic-head"></div><div class="pic-svg"></div></div></div><div class="x-read"></div></div></div>`;
    const q = s => win.body.querySelector(s), pic = q('.pic');
    const f = TL.fitter(q('.pic-host'), pic, 0);
    win.el.addEventListener('tl-resize', () => f.fit());
    return { strip: q('.x-strip'), rail: q('.x-rail'), box: q('.pic-svg'), fit: f, read: q('.x-read') };
  }
  // rail: [{group}, {id, ic, label, dis, on}] -> buttons; returns nothing, click handled by caller via data-a
  function rail(el, items) {
    el.innerHTML = items.map(it => it.group != null ? `<div class="x-grp">${esc(it.group)}</div>`
      : it.seg ? `<div class="x-seg" role="group" aria-label="${esc(it.seg)}">${it.opts.map(([v, l, on]) => `<button data-a="${it.id}" data-v="${v}" aria-pressed="${!!on}">${esc(l)}</button>`).join('')}</div>`
      : `<button class="x-btn${it.on ? ' on' : ''}${it.wide ? ' wide' : ''}" data-a="${it.id}"${it.dis ? ' aria-disabled="true"' : ''} title="${esc(it.tip || it.label)}">${icon(it.ic)}<span>${esc(it.label)}</span></button>`).join('');
  }
  // the calm strip: "Start with [2] hundreds ..." chips open the keypad
  function strip(el, parts, onEdit, onReset, lead = 'Start with') {
    el.innerHTML = `<span class="x-k">${esc(lead)}</span>` + parts.map(p => typeof p === 'string' ? `<span>${esc(p)}</span>`
      : `<button class="x-chip" data-f="${p.f}" title="Change">${esc(p.v)}</button>`).join('') +
      `<button class="x-again" data-reset>${icon('reset')}<span>Start again</span></button>`;
    el.onclick = e => {
      const b = e.target.closest('button'); if (!b) return;
      if (b.hasAttribute('data-reset')) return onReset();
      const p = parts.find(x => x.f === b.dataset.f); TL.keypad({ anchor: b, title: p.title, value: p.raw != null ? p.raw : p.v, dot: p.dot, onOk: v => onEdit(p.f, v) });
    };
  }
  function readout(el, s, items, redraw) {
    el.innerHTML = items.map(it => `<span class="x-ri${it.big ? ' big' : ''}"><span class="x-rl">${esc(it.label)}</span>` +
      (TL.shown(s, it.k) ? `<button class="x-rv" data-k="${it.k}" aria-label="Hide ${esc(it.label)}">${TL.valHTML(it)}</button>` : `<button class="q" data-k="${it.k}" aria-label="Show ${esc(it.label)}">?</button>`) + '</span>').join('');
    el.onclick = e => { const b = e.target.closest('[data-k]'); if (!b) return; const k = b.dataset.k; if (TL.shown(s, k)) { s.all = false; s.rev[k] = false; } else s.rev[k] = true; redraw(); };
  }
  const eyeBtn = (s, items) => { const all = !TL.anyHidden(s, items); return { id: 'eye', ic: all ? 'eyeoff' : 'eye', label: all ? 'Hide answer' : 'Show answer', on: all, wide: true }; };
  const toggleAll = (s, items) => { const all = !TL.anyHidden(s, items); s.all = !all; s.rev = {}; };

  /* ---------- hundreds, tens and ones ---------- */
  function bundles(s, win) {
    const v = scaffold(win);
    let place = 't';
    const PL = { h: 'hundred', t: 'ten', o: 'one' }, LOW = { h: 't', t: 'o' };
    function draw() {
      const items = B.read(s);
      strip(v.strip, [{ f: 'h', v: s.start.h, title: 'Hundreds at the start (0 to 9)' }, ' hundreds', { f: 't', v: s.start.t, title: 'Tens at the start (0 to 30)' }, ' tens',
        { f: 'o', v: s.start.o, title: 'Ones at the start (0 to 40)' }, ' ones'], (f, val) => {
        const n = +val, max = B.LIM[f]; if (!(n >= 0 && n <= max)) return TL.toast(win.body, `Use 0 to ${max}`);
        s.start[f] = Math.round(n); B.reset(s); draw();
      }, () => { B.reset(s); draw(); });
      const canMake = place !== 'o' && (place === 't' ? s.o >= 10 : s.t >= 10), canBrk = place !== 'o' && s[place] > 0;
      rail(v.rail, [{ group: 'Place' }, { seg: 'Place', id: 'place', opts: [['h', '100', place === 'h'], ['t', '10', place === 't'], ['o', '1', place === 'o']] },
        { group: 'Make · Break' },
        { id: 'make', ic: 'make', label: place === 'o' ? 'Make' : `Make a ${PL[place]}`, dis: !canMake, tip: place === 'o' ? 'Pick 10 or 100 to make one' : `10 ${PL[LOW[place]]}s make 1 ${PL[place]}` },
        { id: 'brk', ic: 'brk', label: place === 'o' ? 'Break' : `Break a ${PL[place]}`, dis: !canBrk },
        { group: 'Add · Take' }, { id: 'add', ic: 'plus', label: `Add a ${PL[place]}` }, { id: 'sub', ic: 'minus', label: `Take a ${PL[place]}` },
        { group: 'Show' }, eyeBtn(s, items)]);
      const out = B.render(s, { hi: place, labels: true }); v.box.innerHTML = out.svg; v.fit.set(out.W, out.H);
      readout(v.read, s, items, draw);
    }
    v.rail.onclick = e => {
      const b = e.target.closest('[data-a]'); if (!b) return; const a = b.dataset.a;
      if (a === 'place') place = b.dataset.v;
      else if (a === 'make') { if (place === 'o') TL.toast(win.body, 'Pick 10 or 100 first'); else if (!B.make(s, place)) TL.toast(win.body, B.why(s, 'make', place)); }
      else if (a === 'brk') { if (place === 'o') TL.toast(win.body, 'A one cannot break'); else if (!B.brk(s, place)) TL.toast(win.body, B.why(s, 'brk', place)); }
      else if (a === 'add' || a === 'sub') { if (!B.add(s, place, a === 'add' ? 1 : -1)) TL.toast(win.body, B.why(s, a, place)); }
      else if (a === 'eye') toggleAll(s, B.read(s));
      draw();
    };
    // the picture still answers a tap: a column picks the place, a bundle breaks
    v.box.addEventListener('click', e => {
      const it = e.target.closest('.it'), col = e.target.closest('[data-col]');
      if (it && it.dataset.it !== 'o') { place = it.dataset.it; if (!B.brk(s, place)) TL.toast(win.body, B.why(s, 'brk', place)); }
      else if (it) place = 'o';
      else if (col) place = col.dataset.col;
      else return;
      draw();
    });
    draw();
  }

  /* ---------- decimal grid ---------- */
  function grid(s, win) {
    const v = scaffold(win);
    function draw() {
      const items = G.read(s), u = s.mode === 'tenths' ? 'tenth' : 'hundredth';
      strip(v.strip, [{ f: 'v', v: G.dec({ s: s.start.s, mode: s.start.mode }), dot: true, title: 'Shaded at the start (0 to 1)' }, ' shaded'], (f, val) => {
        const t = { s: 0, mode: 'tenths' }; if (!G.setVal(t, +val)) return TL.toast(win.body, 'Use 0 to 1');
        s.start = { s: t.s, mode: t.mode }; G.reset(s); draw();
      }, () => { G.reset(s); draw(); });
      rail(v.rail, [{ group: 'Cut into' }, { seg: 'Cut into', id: 'mode', opts: [['tenths', '0.1', s.mode === 'tenths'], ['hundredths', '0.01', s.mode === 'hundredths']] },
        { group: 'Shade' }, { id: 'add', ic: 'plus', label: `Shade a ${u}`, dis: s.s >= 100 }, { id: 'sub', ic: 'minus', label: `Unshade a ${u}`, dis: s.s <= 0 },
        { id: 'clr', ic: 'clear', label: 'Clear all', dis: !s.s, wide: true }, { group: 'Show' }, eyeBtn(s, items)]);
      const out = G.render(s); v.box.innerHTML = out.svg; v.fit.set(out.W, out.H);
      readout(v.read, s, items, draw);
    }
    v.rail.onclick = e => {
      const b = e.target.closest('[data-a]'); if (!b) return; const a = b.dataset.a;
      if (a === 'mode') G.setMode(s, b.dataset.v);
      else if (a === 'add' || a === 'sub') { if (!G.add(s, a === 'add' ? 1 : -1)) TL.toast(win.body, a === 'add' ? 'The grid is full' : 'Nothing is shaded'); }
      else if (a === 'clr') s.s = 0;
      else if (a === 'eye') toggleAll(s, G.read(s));
      draw();
    };
    v.box.addEventListener('click', e => { const u = e.target.closest('[data-u]'); if (!u) return; G.shadeTo(s, +u.dataset.u); draw(); });
    draw();
  }

  /* ---------- number line ---------- */
  function line(s, win) {
    const v = scaffold(win);
    function draw() {
      const items = N.read(s);
      strip(v.strip, [{ f: 'from', v: fmt(s.from), raw: s.from, title: 'Start the line at' }, ' to ', { f: 'to', v: fmt(s.to), raw: s.to, title: 'End the line at' },
        ', count by ', { f: 'step', v: fmt(s.step), raw: s.step, title: 'Count by' }, ', jump by ', { f: 'jsize', v: fmt(s.jsize), raw: s.jsize, title: 'Each jump is' }], (f, val) => {
        const n = +val;
        if (f === 'jsize') { if (n > 0 && n <= s.to - s.from) s.jsize = n; else TL.toast(win.body, 'That jump does not fit'); return draw(); }
        const r = { from: s.from, to: s.to, step: s.step }; r[f] = n;
        if (!N.setRange(s, r.from, r.to, r.step)) TL.toast(win.body, 'Use 2 to 20 equal steps'); draw();
      }, () => { N.reset(s); draw(); }, 'Line from');
      rail(v.rail, [{ group: 'Jump' }, { id: 'fw', ic: 'jump', label: `Jump +${fmt(s.jsize)}` }, { id: 'bk', ic: 'jumpb', label: `Jump −${fmt(s.jsize)}` },
        { id: 'undo', ic: 'undo', label: 'Undo jump', dis: !s.shown, wide: true }, { group: 'Show' },
        { id: 'next', ic: 'next', label: 'Next jump', dis: s.shown >= s.jumps.length, wide: true }, eyeBtn(s, items)]);
      const out = N.render(s); v.box.innerHTML = out.svg; v.fit.set(out.W, out.H);
      readout(v.read, s, items, draw);
    }
    v.rail.onclick = e => {
      const b = e.target.closest('[data-a]'); if (!b) return; const a = b.dataset.a;
      if (a === 'fw' || a === 'bk') { if (!N.jumpBy(s, a === 'fw' ? s.jsize : -s.jsize)) TL.toast(win.body, 'That jump goes off the line'); }
      else if (a === 'undo') N.undo(s);
      else if (a === 'next') N.next(s);
      else if (a === 'eye') { toggleAll(s, N.read(s)); if (s.all) N.ticks(s).forEach(t => { if (s.hide[t]) s.rev['v' + t] = true; }); }
      draw();
    };
    v.box.addEventListener('click', e => {
      const q = e.target.closest('[data-q]'), tk = e.target.closest('[data-tick]');
      if (q) { s.rev[q.dataset.q] = true; return draw(); }
      if (tk) { s.jumps = []; s.shown = 0; s.marker = +tk.dataset.tick; TL.toast(win.body, `Start at ${fmt(s.marker)}`); draw(); }
    });
    draw();
  }

  TL.page({ opt: 'X', name: 'Side rail', build(k, s, win) { ({ bundles, grid, line })[k](s, win); } });
})();
