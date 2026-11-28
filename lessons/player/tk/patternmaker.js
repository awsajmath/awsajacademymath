/* Kit tool: patternmaker (Pattern maker). Key and set-up keys as before: { k: 'patternmaker', pattern: 'AB' | 'AAB' | 'ABB' |
   'ABC' | 'AABB' (letters A-E), items: 'shapes' | 'colors' | 'shape' | 'objects', repeats (1-8), blanks (0-8 boxes to fill),
   mistake: 5 (the 5th item is wrong: find it), label }.
   Gestures: drag a thing from the tray into a ? box (the box says if it fits); tap a ? box -> bubble (show it, what comes next,
   clear it); tap a thing in the row -> bubble (change it to the next thing, colour); tap a thing in the tray -> bubble (put it
   in the next box, add a box). Header: the pattern unit (the rule, ? until shown); pattern, repeats, boxes, things. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W3 = window.AwsajW3; if (!TK || !W1 || !W3) return;
  const { esc, clamp, int, NS, P2S, HELPBTN, elC, size } = TK.util;
  const W = 900, Y = 96, TY = 262;
  const T2 = () => window.AwsajTools2 || {};
  const SETS = () => T2().PSETS || { shapes: [['circle', 'red'], ['square', 'blue'], ['triangle', 'yellow'], ['star', 'green'], ['heart', 'purple']] };
  const letters = p => String(p || 'AB').toUpperCase().replace(/[^A-E]/g, '').split('').map(ch => ch.charCodeAt(0) - 65);
  const shape = (s, v, c, x, y, sz) => { const it = SETS()[s.set][v % SETS()[s.set].length]; return T2().pshape ? T2().pshape(it[0], c || it[1], x, y, sz) : `<circle cx="${x}" cy="${y}" r="${sz * 0.4}" fill="${c || '#e5484d'}"/>`; };
  const NAME = (s, v) => { const it = SETS()[s.set][v % SETS()[s.set].length]; return s.set === 'colors' || s.set === 'shape' ? (s.set === 'colors' ? it[1] + ' cube' : it[0]) : it[1] + ' ' + it[0]; };
  function unitOf(s) {
    const r = s.row; for (let L = 1; L <= r.length / 2; L++) if (r.every((v, i) => v === r[i % L])) return r.slice(0, L).map(v => String.fromCharCode(65 + v)).join('');
    return '';
  }
  const def = {
    key: 'patternmaker', title: 'Pattern maker', icon: '🔺', place: 'band', kit: 'Cards', headH: 0, winId: 'p-patternmaker',
    winW: (ctx, AW) => Math.min(AW * 0.6, 900),
    init(cfg) {
      const s = { set: SETS()[cfg.items] ? cfg.items : 'shapes', pat: String(cfg.pattern || 'AB').toUpperCase(), reps: clamp(int(cfg.repeats, 3), 1, 8), nb: clamp(int(cfg.blanks, 2), 0, 8), mistake: cfg.mistake != null ? int(cfg.mistake, 0) : 0 };
      return this.build(s);
    },
    build(s) {
      const u = letters(s.pat); if (!u.length) u.push(0, 1);
      s.row = []; for (let r = 0; r < s.reps; r++) u.forEach(x => s.row.push(x));
      s.bl = []; for (let i = 0; i < s.nb; i++) s.bl.push({ w: u[(s.reps * u.length + i) % u.length], g: null });
      s.mis = null;
      if (s.mistake) { const k = clamp(s.mistake - 1, 0, s.row.length - 1); s.row[k] = (s.row[k] + 1) % Math.max(2, Math.max(...u) + 1); s.mis = k; }
      return s;
    },
    read: ctx => [{ k: 'u', label: 'The pattern unit', val: unitOf(ctx.s) || 'no repeat yet', big: true }],
    settings: {
      pat: ctx => ({ title: 'The pattern', value: ctx.s.pat, choice: ['AB', 'AAB', 'ABB', 'ABC', 'AABB', 'ABCD'].map(p => [p, p]), ok: v => { Object.assign(ctx.s, { pat: v, mistake: 0, rev: {} }); def.build(ctx.s); } }),
      reps: ctx => ({ title: 'Repeats shown (1 to 8)', value: ctx.s.reps, digits: true, max: 8, ok: v => v >= 1 && v <= 8 ? void def.build(Object.assign(ctx.s, { reps: v, mistake: 0 })) : false }),
      nb: ctx => ({ title: '? boxes to fill (0 to 8)', value: ctx.s.nb, digits: true, max: 8, ok: v => v >= 0 && v <= 8 ? void def.build(Object.assign(ctx.s, { nb: v, mistake: 0 })) : false }),
      set: ctx => ({ title: 'Things', value: ctx.s.set, choice: [['shapes', 'shapes and colors'], ['colors', 'cubes (colors)'], ['shape', 'shapes (one color)'], ['objects', 'pictures']], ok: v => { ctx.s.set = v; } }),
    },
    extras: ctx => `<span class="wy-set small">Pattern <button type="button" data-f="pat" aria-label="Pattern">${esc(ctx.s.pat)}</button> repeats <button type="button" data-f="reps" aria-label="Repeats">${ctx.s.reps}</button> boxes <button type="button" data-f="nb" aria-label="Boxes">${ctx.s.nb}</button> <button type="button" data-f="set" aria-label="Things">${({ shapes: 'shapes', colors: 'cubes', shape: 'shapes', objects: 'pictures' })[ctx.s.set]}</button></span>`,
    summary: ctx => { const s = ctx.s; return { pattern: s.pat, set: s.set, row: s.row.slice(), blanks: s.bl.map(b => b.g), want: s.bl.map(b => b.w), shown: s.bl.map((b, k) => ctx.shown('b' + k)), right: s.bl.filter(b => b.g === b.w).length, unit: unitOf(s), mistake: s.mis, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    geo(s) { const n = s.row.length + s.bl.length, sz = clamp(Math.floor(860 / Math.max(n, 6)), 48, 110); return { n, sz, x0: (W - n * sz) / 2 }; },
    trayN: s => Math.min(SETS()[s.set].length, Math.max(...letters(s.pat), 1) + 2),
    draw(ctx) {
      const { s, v } = ctx, G = this.geo(s), sel = ctx.sel || {}, H = 330;
      let g = '';
      s.row.forEach((x, i) => { const cx = G.x0 + i * G.sz + G.sz / 2; g += `<g data-it="${i}"><rect class="w3-hit${sel.it === i ? ' sel' : ''}" x="${cx - G.sz / 2 + 2}" y="${Y - G.sz / 2}" width="${G.sz - 4}" height="${G.sz}" rx="12"/>${shape(s, x, s.col['p' + i], cx, Y, G.sz * 0.92)}</g>`; });
      s.bl.forEach((b, k) => {
        const i = s.row.length + k, cx = G.x0 + i * G.sz + G.sz / 2, on = ctx.shown('b' + k), show = on ? b.w : b.g, ok = b.g != null && b.g === b.w;
        g += `<g data-bl="${k}"><rect class="pm-box${on ? ' on' : ok ? ' ok' : b.g != null ? ' no' : ''}${sel.bl === k ? ' hi' : ''}" x="${cx - G.sz * 0.44}" y="${Y - G.sz * 0.44}" width="${G.sz * 0.88}" height="${G.sz * 0.88}" rx="12"/>` +
          (show != null ? shape(s, show, null, cx, Y, G.sz * 0.8) : `<text class="pm-q" x="${cx}" y="${Y + 2}" font-size="${G.sz * 0.5}" text-anchor="middle" dominant-baseline="middle">?</text>`) + '</g>';
      });
      const N = this.trayN(s), ps = 92, px0 = (W - N * (ps + 18) + 18) / 2;
      g += `<rect class="sc-tray" x="${px0 - 18}" y="${TY - ps / 2 - 14}" width="${N * (ps + 18) + 18}" height="${ps + 28}" rx="16"/>`;
      for (let k = 0; k < N; k++) { const x = px0 + k * (ps + 18) + ps / 2; g += `<g data-tray="${k}"><rect class="pm-ti${sel.tray === k ? ' hi' : ''}" x="${x - ps / 2}" y="${TY - ps / 2}" width="${ps}" height="${ps}" rx="14"/>${shape(s, k, null, x, TY, ps * 0.85)}</g>`; }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Pattern">${g}</svg>`;
      size(ctx, W, H);
    },
    trayX(s, k) { const N = this.trayN(s), ps = 92, px0 = (W - N * (ps + 18) + 18) / 2; return px0 + k * (ps + 18) + ps / 2; },
    fill(ctx, k, v) { const b = ctx.s.bl[k]; b.g = v; ctx.toast(v === b.w ? 'Yes! It fits the pattern' : 'Look again: say the pattern out loud'); },
    nextBlank: s => s.bl.findIndex(b => b.g == null),
    parts: '[data-it], [data-bl], [data-tray]',
    partLabel: (ctx, el) => el.dataset.it != null ? 'A ' + NAME(ctx.s, ctx.s.row[+el.dataset.it]) : el.dataset.bl != null ? 'Box ' + (+el.dataset.bl + 1) : 'A ' + NAME(ctx.s, +el.dataset.tray) + ' in the tray',
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-it]'); return g ? 'p' + g.dataset.it : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^p\d+$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    blActs(ctx, k) {
      const s = ctx.s, b = s.bl[k], on = ctx.shown('b' + k); ctx.sel = { bl: k };
      return { title: 'Box ' + (k + 1), acts: [
        { id: 'show', ic: 'eye', label: 'Show what goes here', hint: 'Or drag a thing from the tray', pri: !on, dis: on, why: 'It is showing', run: () => { s.rev['b' + k] = true; } },
        { id: 'next', ic: 'tap', label: 'What comes next?', hint: 'Say the pattern out loud', run: () => { ctx.toast('Say it: ' + s.row.slice(-Math.max(2, letters(s.pat).length)).map(v => NAME(s, v)).join(', ') + ', ...'); return false; } },
        { id: 'clear', ic: 'minus', label: 'Empty the box', hint: 'Try another thing', dis: b.g == null && !on, why: 'The box is empty', run: () => { b.g = null; s.rev['b' + k] = false; s.all = false; } }] };
    },
    itActs(ctx, i) {
      const s = ctx.s; ctx.sel = { it: i };
      return { title: 'A ' + NAME(s, s.row[i]), acts: [
        { id: 'swap', ic: 'next', label: 'Change it to the next thing', hint: 'To fix a mistake (or make one)', pri: s.mis === i, run: () => { s.row[i] = (s.row[i] + 1) % this.trayN(s); if (s.mis === i && unitOf(s)) ctx.toast('Fixed: the pattern repeats now'); } },
        W3.colAct(() => s.col['p' + i] || null, c => this.setCol(ctx, 'p' + i, c), 'Colour this one')] };
    },
    trayActs(ctx, v) {
      const s = ctx.s, k = this.nextBlank(s); ctx.sel = { tray: v };
      return { title: 'A ' + NAME(s, v), acts: [
        { id: 'put', ic: 'tap', label: 'Put it in the next box', hint: 'Or drag it into a ? box', pri: true, dis: k < 0, why: 'Every box is filled', run: () => this.fill(ctx, k, v) },
        { id: 'add', ic: 'plus', label: 'Add a ? box', hint: 'One more to fill', dis: s.row.length + s.bl.length >= 18, why: 'Up to 18 things', run: () => { const u = letters(s.pat); s.bl.push({ w: u[(s.row.length + s.bl.length) % u.length], g: null }); s.nb = s.bl.length; } }] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const c = q => el.closest && el.closest(q), bl = c('[data-bl]'), it = c('[data-it]'), tr = c('[data-tray]');
      if (bl) { const k = +bl.dataset.bl; ctx.sel = { bl: k }; ctx.draw(); return ctx.bubble(at, () => this.blActs(ctx, k)); }
      if (it) { const i = +it.dataset.it; ctx.sel = { it: i }; ctx.draw(); return ctx.bubble(at, () => this.itActs(ctx, i)); }
      if (tr) { const v = +tr.dataset.tray; ctx.sel = { tray: v }; ctx.draw(); return ctx.bubble(at, () => this.trayActs(ctx, v)); }
    },
    blankAt(ctx, p) { const s = ctx.s, G = this.geo(s); if (Math.abs(p[1] - Y) > G.sz * 0.7) return -1; const i = Math.floor((p[0] - G.x0) / G.sz) - s.row.length; return i >= 0 && i < s.bl.length ? i : -1; },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const t = el.closest && el.closest('[data-tray]'); return t ? { v: +t.dataset.tray } : null; },
        over: (ref, p) => this.blankAt(ctx, p) >= 0 ? { text: 'Put it here', go: true } : null,
        drop: (ref, p) => { const k = this.blankAt(ctx, p); if (k < 0) return ctx.draw(); ctx.act(() => this.fill(ctx, k, ref.v)); },
        noRing: () => true,
      });
    },
    blC(ctx, k) { const s = ctx.s, G = this.geo(s); return P2S(ctx, G.x0 + (s.row.length + k + 0.5) * G.sz, Y); },
    trayC(ctx, k) { return P2S(ctx, this.trayX(ctx.s, k), TY); },
    help: [
      { demo: 'drag', say: 'Drag a thing from the tray into a ? box.', show: ctx => ({ pts: [def.trayC(ctx, ctx.s.bl.length ? ctx.s.bl[0].w : 0), ctx.s.bl.length ? def.blC(ctx, 0) : def.trayC(ctx, 1)] }) },
      { demo: 'tap', say: 'Tap a ? box to show it or get a hint.', show: ctx => ({ tap: true, pts: [ctx.s.bl.length ? def.blC(ctx, 0) : def.trayC(ctx, 0)] }) },
      { demo: 'tap', say: 'Tap a thing in the pattern to change it.', show: ctx => { const G = def.geo(ctx.s); return { tap: true, pts: [P2S(ctx, G.x0 + G.sz / 2, Y)] }; } },
      { demo: 'field', say: 'Tap the ? at the top to see the pattern unit.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="u"]')] }) },
    ],
    tips: ['Say the pattern together before filling a box: "red, blue, red, blue, ..."',
      'Find the mistake: set a mistake (from the problem) and ask which one does not fit; tap it to fix it.',
      'The pattern unit is the part that repeats (AB, AAB): show it at the top once students have said it.'],
    coach: [{ at: ctx => { const p = def.trayC(ctx, 0); return p && { left: p[0] - 46, top: p[1] - 46, right: p[0] + 46, bottom: p[1] + 46, width: 92, height: 92 }; }, say: 'Drag a thing into the ? box.', side: 'right' }, HELPBTN],
    unitOf,
  };
  TK.define(def);
})();
