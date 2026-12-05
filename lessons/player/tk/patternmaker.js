/* Kit tool: patternmaker (Pattern maker). Key and set-up keys as before: { k: 'patternmaker', pattern: 'AB' | 'AAB' | 'ABB' |
   'ABC' | 'AABB' (letters A-E), items: 'shapes' | 'colors' | 'shape' | 'objects', repeats (1-8), blanks (0-8 boxes to fill),
   mistake: 5 (the 5th item is wrong: find it), label }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a thing in the tray = put it in the next empty ? box (or drag
   it into a box: the box says if it fits); tap a filled box = empty it; tap an empty ? box = show what goes there (tap it
   again = hide it); tap a thing in the row = change it to the next thing (to fix the mistake). Under the picture: ? boxes
   − / +; the pattern unit (a ? to show). Behind the gear: Repeats − / +, the pattern AB | AAB | ABB | ABC | AABB | ABCD, the
   things (shapes, cubes, one color, pictures), Empty the boxes. Show steps: say the pattern, fix the mistake, each box in
   turn, then the part that repeats. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W3 = window.AwsajW3; if (!TK || !W1 || !W3) return;
  const { esc, clamp, int, NS, P2S, HELPBTN, elC, size } = TK.util;
  const PS0 = 92;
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
    key: 'patternmaker', title: 'Pattern maker', icon: '🔺', place: 'band', kit: 'Cards', ctrlAt: 'under', fluid: 'both', headH: 0, winId: 'p-patternmaker',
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
    controls(ctx) {
      const s = ctx.s, re = o => { def.build(Object.assign(s, o, { mistake: 0 })); s.rev = {}; ctx.sel = null; };
      return [
        { t: 'step', k: 'nb', label: '? boxes', val: s.bl.length, min: 0, max: 8,
          inc: () => { if (s.row.length + s.bl.length >= 18) { ctx.toast('Up to 18 things'); return false; } const u = letters(s.pat); s.bl.push({ w: u[(s.row.length + s.bl.length) % u.length], g: null }); s.nb = s.bl.length; },
          dec: () => { if (!s.bl.length) return false; s.bl.pop(); s.nb = s.bl.length; delete s.rev['b' + s.bl.length]; ctx.sel = null; } },
        { t: 'step', k: 'reps', label: 'Repeats', val: s.reps, min: 1, max: 8, opt: true, inc: () => re({ reps: s.reps + 1 }), dec: () => re({ reps: s.reps - 1 }) },
        { t: 'seg', k: 'pat', label: 'Pattern', val: s.pat, opt: true, opts: ['AB', 'AAB', 'ABB', 'ABC', 'AABB', 'ABCD'].map(x => [x, x]), pick: v => re({ pat: String(v) }) },
        { t: 'seg', k: 'set', label: 'Things', val: s.set, opt: true, opts: [['shapes', 'Shapes'], ['colors', 'Cubes'], ['shape', 'One color'], ['objects', 'Pictures']].filter(o => SETS()[o[0]]), pick: v => { s.set = v; } },
        { t: 'btn', k: 'empty', label: 'Empty the boxes', ic: 'trash', opt: true, dis: !s.bl.some((b, k) => b.g != null || s.rev['b' + k]), why: 'The boxes are empty',
          run: () => { s.bl.forEach((b, k) => { b.g = null; s.rev['b' + k] = false; }); s.all = false; } },
      ];
    },
    // what the model shows (tools_touch_test): the pattern unit when shown (the things are pictures, not numbers)
    shows(ctx) { return ctx.shown('u') ? [unitOf(ctx.s) || 'no repeat yet'] : []; },
    // Show steps (Tim, 4 Dec): one repeat of the pattern a step (the later ones together), lit, with how many repeats so
    // far; the mistake lit and fixed; one ? box a step (2 a step when there are many), lit, with what goes there; the last
    // step lights the part that repeats
    steps(ctx) {
      const s = ctx.s, u = letters(s.pat), out = [], L = u.length, reps = Math.floor(s.row.length / L), IT = i => `[data-it="${i}"] > rect.w3-hit`, BX = k => `[data-bl="${k}"] > rect.pm-box`;
      const nm = is => { const t = is.map(i => NAME(s, s.row[i] === u[i % L] ? s.row[i] : u[i % L])).join(', '); return t[0].toUpperCase() + t.slice(1); };
      const grp = [[0, 1]]; if (reps > 1) { if (reps <= 3) for (let r = 1; r < reps; r++) grp.push([r, r + 1]); else grp.push([1, 2], [2, reps]); }
      grp.forEach(([r0, r1]) => {
        const is = []; for (let i = r0 * L; i < r1 * L; i++) is.push(i);
        out.push({ say: r0 === 0 ? `${nm(is)}. That is ${s.pat} once.` : r1 - r0 > 1 ? `${r1 - r0} more times. ${s.pat} ${r1} times so far.` : `${nm(is)}. ${s.pat} again: ${r1} times so far.`, hi: is.map(IT), run: null });
      });
      if (s.mis != null && s.row[s.mis] !== u[s.mis % L]) { const k = s.mis, w = u[k % L];
        out.push({ say: `Thing ${k + 1} does not fit. It should be a ${NAME(s, w)}.`, hi: IT(k), run: S => { S.row[k] = w; } }); }
      const open = s.bl.map((b, k) => k).filter(k => !ctx.shown('b' + k)), per = open.length > 4 ? 2 : 1;
      for (let j = 0; j < open.length; j += per) {
        const ks = open.slice(j, j + per);
        out.push({ say: ks.map(k => `Box ${k + 1}: a ${NAME(s, s.bl[k].w)}`).join('. ') + '.', hi: ks.map(BX), run: S => ks.forEach(k => { S.rev['b' + k] = true; }) });
      }
      out.push({ say: `The part that repeats is ${s.pat}.`, hi: u.map((x, i) => IT(i)), run: S => { S.rev.u = true; } });
      return out;
    },
    summary: ctx => { const s = ctx.s; return { pattern: s.pat, set: s.set, row: s.row.slice(), blanks: s.bl.map(b => b.g), want: s.bl.map(b => b.w), shown: s.bl.map((b, k) => ctx.shown('b' + k)), right: s.bl.filter(b => b.g === b.w).length, unit: unitOf(s), mistake: s.mis, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    // the row and the tray as close as they can be, the drawing as wide as the wider of them (no wide empty margin); the
    // row wraps into rows (at a whole pattern unit when it can) when that draws the things bigger in the room (fluid: 'both')
    geo(s, per, ps0) {
      const n = s.row.length + s.bl.length, p = Math.max(1, Math.min(n, per || s._per || n)), R = Math.ceil(n / p), PS = ps0 || s._ps || PS0;
      const sz = clamp(Math.floor(880 / Math.max(p, 6)), 48, 132), N = this.trayN(s), tw = N * (PS + 18) + 18;
      const W = Math.max(p * sz, tw) + 12, Y = sz / 2 + 6, TY = 6 + R * sz + 22 + 14 + PS / 2;
      return { n, p, R, sz, PS, W, Y, TY, H: TY + PS / 2 + 16, x0: (W - p * sz) / 2, px0: (W - tw) / 2 + 18,
        at: i => [(W - p * sz) / 2 + (i % p) * sz + sz / 2, Y + Math.floor(i / p) * sz] };
    },
    // how many things in a row for this room: the biggest things
    fit(ctx) {
      const s = ctx.s, n = s.row.length + s.bl.length, rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, u = Math.max(1, letters(s.pat).length);
      let best = n, tp = PS0;
      if (rm.w > 40 && rm.h > 40 && n > 3) {
        const k = p => { const G = this.geo(s, p, PS0); return Math.min(rm.w / G.W, rm.h / G.H) * G.sz; };
        const ps = []; for (let p = Math.ceil(n / 3); p <= n; p++) ps.push([p, k(p)]);
        // rows of whole pattern units (AAB / AAB) when the things come out at least 80% as big: the unit lines up
        const top = Math.max(...ps.map(q => q[1])), by = (a, b) => b[1] - a[1];
        best = (ps.filter(q => (q[0] % u === 0 || q[0] === n) && q[1] >= top * 0.8).sort(by)[0] || ps.filter(q => q[1] >= top * 0.97).sort(by)[0])[0];
        // and the tray's things bigger while the room has height to spare (the row's things stay as big)
        const k0 = k(best), kp = q => { const G = this.geo(s, best, q); return Math.min(rm.w / G.W, rm.h / G.H) * G.sz; };
        tp = [128, 116, 104].find(q => kp(q) >= k0 * 0.99) || PS0;
      }
      Object.defineProperty(s, '_per', { value: best, writable: true, configurable: true, enumerable: false });
      Object.defineProperty(s, '_ps', { value: tp, writable: true, configurable: true, enumerable: false });
    },
    trayN: s => Math.min(SETS()[s.set].length, Math.max(...letters(s.pat), 1) + 2),
    draw(ctx) {
      this.fit(ctx);
      const { s, v } = ctx, G = this.geo(s), sel = ctx.sel || {}, { W, H, TY } = G;
      let g = '';
      s.row.forEach((x, i) => { const [cx, Y] = G.at(i); g += `<g data-it="${i}"><rect class="w3-hit${sel.it === i ? ' sel' : ''}" x="${cx - G.sz / 2 + 2}" y="${Y - G.sz / 2}" width="${G.sz - 4}" height="${G.sz}" rx="12"/>${shape(s, x, s.col['p' + i], cx, Y, G.sz * 0.92)}</g>`; });
      s.bl.forEach((b, k) => {
        const i = s.row.length + k, [cx, Y] = G.at(i), on = ctx.shown('b' + k), show = on ? b.w : b.g, ok = b.g != null && b.g === b.w;
        g += `<g data-bl="${k}"><rect class="pm-box${on ? ' on' : ok ? ' ok' : b.g != null ? ' no' : ''}${sel.bl === k ? ' hi' : ''}" x="${cx - G.sz * 0.44}" y="${Y - G.sz * 0.44}" width="${G.sz * 0.88}" height="${G.sz * 0.88}" rx="12"/>` +
          (show != null ? shape(s, show, null, cx, Y, G.sz * 0.8) : `<text class="pm-q" x="${cx}" y="${Y + 2}" font-size="${G.sz * 0.5}" text-anchor="middle" dominant-baseline="middle">?</text>`) + '</g>';
      });
      const N = this.trayN(s), ps = G.PS, px0 = G.px0;
      g += `<rect class="sc-tray" x="${px0 - 18}" y="${TY - ps / 2 - 14}" width="${N * (ps + 18) + 18}" height="${ps + 28}" rx="16"/>`;
      for (let k = 0; k < N; k++) { const x = px0 + k * (ps + 18) + ps / 2; g += `<g data-tray="${k}"><rect class="pm-ti${sel.tray === k ? ' hi' : ''}" x="${x - ps / 2}" y="${TY - ps / 2}" width="${ps}" height="${ps}" rx="14"/>${shape(s, k, null, x, TY, ps * 0.85)}</g>`; }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Pattern">${g}</svg>`;
      size(ctx, W, H);
    },
    trayX(s, k) { const G = this.geo(s); return G.px0 + k * (G.PS + 18) + G.PS / 2; },
    fill(ctx, k, v) { const b = ctx.s.bl[k]; b.g = v; ctx.toast(v === b.w ? 'Yes! It fits the pattern' : 'Look again: say the pattern out loud'); },
    nextBlank: s => s.bl.findIndex(b => b.g == null),
    parts: '[data-it], [data-bl], [data-tray]',
    partLabel: (ctx, el) => el.dataset.it != null ? 'A ' + NAME(ctx.s, ctx.s.row[+el.dataset.it]) : el.dataset.bl != null ? 'Box ' + (+el.dataset.bl + 1) : 'A ' + NAME(ctx.s, +el.dataset.tray) + ' in the tray',
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-it]'); return g ? 'p' + g.dataset.it : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^p\d+$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a tray thing goes in the next empty box; a filled box empties; an empty ? box shows
    // what goes there (tap it again: it hides); a thing in the row changes to the next thing
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const c = q => el.closest && el.closest(q), bl = c('[data-bl]'), it = c('[data-it]'), tr = c('[data-tray]');
      if (bl) { const k = +bl.dataset.bl, b = s.bl[k], on = ctx.shown('b' + k);
        return ctx.act(() => { ctx.sel = { bl: k }; if (on) { s.rev['b' + k] = false; s.all = false; b.g = null; } else if (b.g != null) b.g = null; else s.rev['b' + k] = true; }); }
      if (it) { const i = +it.dataset.it; return ctx.act(() => { ctx.sel = { it: i }; s.row[i] = (s.row[i] + 1) % this.trayN(s); if (s.mis === i && unitOf(s)) ctx.toast('Fixed: the pattern repeats now'); }); }
      if (tr) { const v = +tr.dataset.tray, k = this.nextBlank(s); if (k < 0) { ctx.toast(s.bl.length ? 'Every box is filled' : 'Add a ? box first'); return; } return ctx.act(() => { ctx.sel = { bl: k }; this.fill(ctx, k, v); }); }
    },
    blankAt(ctx, p) { const s = ctx.s, G = this.geo(s); let b = -1, d0 = G.sz * 0.7; s.bl.forEach((_, k) => { const q = G.at(s.row.length + k), d = Math.max(Math.abs(p[0] - q[0]), Math.abs(p[1] - q[1])); if (d < d0) { d0 = d; b = k; } }); return b; },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const t = el.closest && el.closest('[data-tray]'); return t ? { v: +t.dataset.tray } : null; },
        over: (ref, p) => this.blankAt(ctx, p) >= 0 ? { text: 'Put it here', go: true } : null,
        drop: (ref, p) => { const k = this.blankAt(ctx, p); if (k < 0) return ctx.draw(); ctx.act(() => this.fill(ctx, k, ref.v)); },
        noRing: () => true,
      });
    },
    blC(ctx, k) { const s = ctx.s, G = this.geo(s), q = G.at(s.row.length + k); return P2S(ctx, q[0], q[1]); },
    trayC(ctx, k) { return P2S(ctx, this.trayX(ctx.s, k), this.geo(ctx.s).TY); },
    help: [
      { demo: 'drag', say: 'Drag a thing from the tray into a ? box.', show: ctx => ({ pts: [def.trayC(ctx, ctx.s.bl.length ? ctx.s.bl[0].w : 0), ctx.s.bl.length ? def.blC(ctx, 0) : def.trayC(ctx, 1)] }) },
      { demo: 'tap', say: 'Or tap a thing in the tray: it goes in the next box. Tap a ? box to show it.', show: ctx => ({ tap: true, pts: [ctx.s.bl.length ? def.blC(ctx, 0) : def.trayC(ctx, 0)] }) },
      { demo: 'tap', say: 'Tap a thing in the pattern to change it.', show: ctx => { const q = def.geo(ctx.s).at(0); return { tap: true, pts: [P2S(ctx, q[0], q[1])] }; } },
      { demo: 'field', say: 'Tap the ? under the pattern to see the pattern unit.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="u"]')] }) },
    ],
    tips: ['Say the pattern together before filling a box: "red, blue, red, blue, ..."',
      'Find the mistake: set a mistake (from the problem) and ask which one does not fit; tap it to fix it.',
      'The pattern unit is the part that repeats (AB, AAB): show it under the pattern once students have said it.',
      'The gear has the pattern (AB, AAB, ...), the things and Empty the boxes.'],
    coach: [{ at: ctx => { const p = def.trayC(ctx, 0); return p && { left: p[0] - 46, top: p[1] - 46, right: p[0] + 46, bottom: p[1] + 46, width: 92, height: 92 }; }, say: 'Drag a thing into the ? box.', side: 'right' }, HELPBTN],
    unitOf,
  };
  TK.define(def);
})();
