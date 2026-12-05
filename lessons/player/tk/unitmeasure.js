/* Kit tool: unitmeasure (Measure with units). Key and set-up keys as before: { k: 'unitmeasure', mode: 'length' | 'height',
   items: [{ name, len, color }] (up to 4; len 1 to 15), unit: 'cubes' | 'clips', units: true (the units shown), aligned: false
   (the ends start apart), label }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a thing = pick it (its length − / + goes under the
   picture); tap a "?" by a name = show how many units (again: hide it); drag a thing along (or a tower up onto a box);
   drag the white circle at its end (its length; a tower's top). Under the picture: Which is longer? (a "?" to show), the
   picked thing's length − / +, Measure with cubes / Hide the cubes, Line up the ends (when they are not lined up). Behind
   the gear: Length | Height, Cubes | Paperclips. Show steps: count the units of each thing, then which is longer and by
   how much. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { esc, clamp, num, NS, P2S, HELPBTN, elC, size } = TK.util;
  const W = 900, X0 = 160, TOPY = 10;
  const COLS = ['red', 'blue', 'yellow', 'green'];
  /* the layout for the room's shape (s._ra, set in draw; Tim, 4 Dec: the picture fills the tool area, large and centered):
     the unit as big as the width allows; lengths: the bars grow taller (B: a bar's band) and the rows are centered in a
     taller room; heights: the towers' cubes grow with a taller room (the floor at base) */
  function lay(s) {
    const mx = Math.max(...s.it.map(x => x.len), 6), ra = s._ra || 0, n = s.it.length;
    if (s.h) {
      const gap = 840 / n, u0 = Math.min(60, 400 / mx), Ht = ra > 0 ? W / ra : 0;
      const u = Ht > 576 ? Math.max(u0, Math.min(gap * 0.42, 84, (Ht - 126 - 56) / mx)) : u0;
      const H = Math.max(576, Ht);
      return { u, base: H - 126, H, B: 68, ty: TOPY };
    }
    const u = Math.min(110, (W - X0 - 26) / (mx + 0.4)), row = B => B + 6 + (s.units ? u : 0) + 22, H0 = TOPY + n * row(68), Ht = ra > 0 ? W / ra : 0;
    const B = Ht > H0 ? 68 + Math.min(32, (Ht - H0) / n) : 68, H1 = TOPY + n * row(B), H = Math.max(H1, Ht);
    return { u, B, H, ty: TOPY + (H - H1) / 2, base: 450 };
  }
  const U = s => lay(s).u;
  const RH = s => { const L = lay(s); return L.B + 6 + (s.units ? L.u : 0) + 22; };
  const uw = (s, n) => s.unit === 'clips' ? W3.plural(n, 'paperclip') : W3.plural(n, 'cube');
  const fmtL = v => W3.nice(Math.round(v * 10) / 10);
  function which(s) {
    const L = s.it.map(o => o.len), mx = Math.max(...L), mn = Math.min(...L); if (s.it.length < 2) return '';
    if (mx === mn) return 'They are the same';
    const w = s.h ? (s.it.length > 2 ? 'the tallest' : 'taller') : (s.it.length > 2 ? 'the longest' : 'longer');
    const by = s.units && s.it.length === 2 ? ` by ${uw(s, fmtL(mx - mn))}` : '';
    return `The ${s.it[L.indexOf(mx)].name} is ${w}${by}`;
  }
  const def = {
    key: 'unitmeasure', title: 'Measure with units', icon: '📐', place: 'band', kit: 'Line', ctrlAt: ctx => (ctx.s && ctx.s.h ? 'side' : 'under'), headH: 0, winId: 'p-unitmeasure', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.6, 860),
    init(cfg) {
      const h = cfg.mode === 'height' || /tall|height|tower/i.test(cfg.label || '');
      let items = Array.isArray(cfg.items) ? cfg.items : h ? [{ name: 'red tower', len: 7, color: 'red' }, { name: 'blue tower', len: 4, color: 'blue' }] : [{ name: 'red ribbon', len: 8, color: 'red' }, { name: 'blue ribbon', len: 5, color: 'blue' }];
      const it = items.slice(0, 4).map((x, i) => typeof x === 'object' && x ? { name: String(x.name || 'item ' + (i + 1)), len: clamp(num(x.len != null ? x.len : x.value) || 4, 1, 15), c: W3.colHex(x.color || COLS[i]) || W3.colHex(COLS[i]) } : { name: 'item ' + (i + 1), len: clamp(num(x) || 4, 1, 15), c: W3.colHex(COLS[i]) });
      return { h, unit: cfg.unit === 'clips' ? 'clips' : 'cubes', units: cfg.units != null ? !!cfg.units : h, it, off: it.map((_, i) => cfg.aligned === false ? [0, 60, 25, 90][i] : 0) };
    },
    // how many units each thing is: a "?" box by its name, on the picture; which is longer: the one reading
    read(ctx) {
      const s = ctx.s;
      return s.it.length > 1 ? [{ k: 'w', label: s.h ? 'Which is taller?' : 'Which is longer?', val: which(s) }] : [];
    },
    pickI(ctx) { const i = ctx.sel && (ctx.sel.it != null ? ctx.sel.it : ctx.sel.end); return i != null && ctx.s.it[i] ? i : null; },
    controls(ctx) {
      const s = ctx.s, i = this.pickI(ctx), lined = s.off.every(x => !x), o = i != null ? s.it[i] : null, keep = () => { ctx.sel = { it: i }; };
      return [
        o ? { t: 'step', k: 'len', label: o.name[0].toUpperCase() + o.name.slice(1), val: o.len, html: s.units && ctx.shown('u' + i) ? fmtL(o.len) : '?', min: 1, max: 15,
          inc: () => { keep(); o.len = Math.min(15, Math.floor(o.len) + 1); }, dec: () => { keep(); o.len = Math.max(1, Math.ceil(o.len) - 1); } } : null,
        { t: 'btn', k: 'units', label: s.units ? (s.unit === 'clips' ? 'Hide the paperclips' : 'Hide the cubes') : (s.unit === 'clips' ? 'Measure with paperclips' : 'Measure with cubes'),
          html: s.units ? 'Hide units' : 'Measure', ic: s.units ? 'eyeoff' : 'plus', pri: !s.units, on: s.units, run: () => { if (i != null) keep(); s.units = !s.units; } },
        { t: 'btn', k: 'line', label: 'Line up the ends', html: 'Line up', ic: 'tap', pri: !lined, opt: lined, dis: lined, why: 'The ends are lined up', run: () => { s.off = s.off.map(() => 0); } },
        { t: 'seg', k: 'mode', label: 'Length or height', val: s.h ? 'h' : 'l', opt: true, opts: [['l', 'Length'], ['h', 'Height']],
          pick: v => { s.h = v === 'h'; s.off = s.it.map(() => 0); s.it.forEach(x => { x.len = Math.max(1, Math.round(x.len)); }); } },
        { t: 'seg', k: 'unit', label: 'Unit', val: s.unit, opt: true, opts: [['cubes', 'Cubes'], ['clips', 'Paperclips']], pick: v => { s.unit = v; s.units = true; } },
      ];
    },
    // what the model shows (tools_touch_test): each count on show, which is longer when shown
    shows(ctx) {
      const s = ctx.s, out = s.it.map(o => o.name);
      if (s.units) s.it.forEach((o, i) => { if (ctx.shown('u' + i)) out.push(uw(s, fmtL(o.len))); });
      if (s.it.length > 1 && ctx.shown('w')) out.push(which(s));
      return out;
    },
    // Show steps: line up the ends, then each thing lit with its count of units, then which is longer (and by how much)
    steps(ctx) {
      const s = ctx.s, out = [], name = o => o.name[0].toUpperCase() + o.name.slice(1);
      if (s.off.some(x => x)) out.push({ say: 'Line up the ends first', hi: '[data-it]', run: S => { S.off = S.off.map(() => 0); } });
      s.it.slice(0, 4).forEach((o, i) => out.push({ say: `${name(o)}: ${uw(s, fmtL(o.len))}${s.h ? ' tall' : ' long'}`, hi: [`[data-it="${i}"]`, `[data-q="u${i}"]`],
        run: S => { S.units = true; S.off = S.off.map(() => 0); S.rev['u' + i] = true; } }));
      if (s.it.length > 1) {
        const S2 = Object.assign({}, s, { units: true }), L = s.it.map(o => o.len), mx = Math.max(...L), mn = Math.min(...L), big = L.indexOf(mx);
        const diff = s.it.length === 2 && mx !== mn ? `. ${fmtL(mx)} − ${fmtL(mn)} = ${fmtL(mx - mn)}` : '';
        out.push({ say: which(S2) + diff, hi: mx === mn ? '[data-it]' : `[data-it="${big}"]`, run: S => { S.units = true; S.rev.w = true; } });
      }
      return out;
    },
    summary: ctx => { const s = ctx.s; return { mode: s.h ? 'height' : 'length', unit: s.unit, units: s.units, lens: s.it.map(o => o.len), names: s.it.map(o => o.name), off: s.off.slice(), which: which(s), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    unitSVG(s, x, y, u, k) {
      if (s.unit === 'clips') return `<rect class="um-clip" x="${x + 2}" y="${y + u * 0.3}" width="${u - 4}" height="${u * 0.4}" rx="${u * 0.2}"/><rect class="um-clip" x="${x + 8}" y="${y + u * 0.38}" width="${u - 20}" height="${u * 0.24}" rx="${u * 0.12}"/>`;
      return `<rect class="um-cube${k % 2 ? ' b' : ''}" x="${x}" y="${y}" width="${u}" height="${u}"/>`;
    },
    rowY: (s, i) => lay(s).ty + i * RH(s),
    draw(ctx) {
      const rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
      Object.defineProperty(ctx.s, '_ra', { value: rm.w > 40 && rm.h > 40 ? rm.w / rm.h : 0, writable: true, configurable: true, enumerable: false });
      const { s, v } = ctx, L = lay(s), u = L.u, B = L.B, BASE = L.base, sel = ctx.sel || {}, tz = ctx.z || 1, pi = this.pickI(ctx);
      let g = '', H;
      // the count by each name: "8 cubes" or a "?" (tap to show), only while the units are out
      const cnt = (x, y, w, i, o) => s.units ? W3.qbox(x, y, w, 52, 'u' + i, ctx.shown('u' + i), uw(s, fmtL(o.len)), Math.min(30 * Math.min(tz, 1.2), w / 6.5 * 1.7)) : '';
      if (!s.h) {
        H = L.H;
        g += `<line class="um-start" x1="${X0}" y1="4" x2="${X0}" y2="${H - 4}"/>`;
        s.it.forEach((o, i) => {
          const y = this.rowY(s, i), x = X0 + s.off[i], w = o.len * u, c = s.col['i' + i] || o.c;
          g += `<text class="w3-ink" x="${X0 - 12}" y="${y + B / 2}" font-size="${Math.min(34 * Math.min(tz, 1.3), (X0 - 18) / Math.max(4, o.name.length) * 1.8)}" text-anchor="end" dominant-baseline="middle" font-weight="700">${esc(o.name)}</text>`;
          g += cnt(X0 / 2 - 2, y + B + 6 + u / 2, X0 - 16, i, o);
          g += `<g data-it="${i}"><rect class="w3-hit${pi === i ? ' sel' : ''}" x="${x - 6}" y="${y}" width="${w + 12}" height="${B}" rx="10"/><rect class="um-bar" x="${x}" y="${y + 8}" width="${w}" height="${B - 16}" rx="10" style="fill:${c}"/></g>`;
          g += `<g data-end="${i}"><circle class="w3-hit" cx="${x + w}" cy="${y + B / 2}" r="32"/><circle class="w3-grip${sel.end === i ? ' hi' : ''}" cx="${x + w}" cy="${y + B / 2}" r="18"/></g>`;
          if (s.units) for (let k = 0; k < Math.ceil(o.len - 1e-9); k++) g += this.unitSVG(s, x + k * u, y + B + 6, u, k);
        });
      } else {
        H = L.H; const gap = 840 / s.it.length;
        g += `<line class="um-floor" x1="30" y1="${BASE}" x2="870" y2="${BASE}"/>`;
        s.it.forEach((o, i) => {
          const cx = 30 + gap * (i + 0.5), yb = BASE - s.off[i], n = Math.round(o.len), c = s.col['i' + i] || o.c, top = yb - n * u;
          if (s.off[i]) g += `<rect class="um-box" x="${cx - u}" y="${yb}" width="${2 * u}" height="${s.off[i]}"/>`;
          g += `<g data-it="${i}"><rect class="w3-hit${pi === i ? ' sel' : ''}" x="${cx - u / 2 - 8}" y="${top - 4}" width="${u + 16}" height="${n * u + 8}" rx="8"/>`;
          for (let k = 0; k < n; k++) g += `<rect class="um-tw" x="${cx - u / 2}" y="${yb - (k + 1) * u}" width="${u}" height="${u}" style="fill:${c}"/>`;
          g += `</g><g data-end="${i}"><circle class="w3-hit" cx="${cx}" cy="${top - 22}" r="28"/><circle class="w3-grip${sel.end === i ? ' hi' : ''}" cx="${cx}" cy="${top - 22}" r="15"/></g>`;
          if (s.units) for (let k = 0; k < n; k++) g += `<text class="w3-mut" x="${cx + u / 2 + 14}" y="${yb - (k + 0.5) * u}" font-size="${Math.min(22, u * 0.6)}" dominant-baseline="middle">${k + 1}</text>`;
          g += `<text class="w3-ink" x="${cx}" y="${BASE + 30}" font-size="${Math.min(30 * Math.min(tz, 1.3), (gap - 10) / Math.max(4, o.name.length) * 1.7)}" text-anchor="middle" dominant-baseline="middle" font-weight="700">${esc(o.name)}</text>`;
          g += cnt(cx, BASE + 88, Math.min(gap - 16, 220), i, o);
        });
      }
      if (s.it.some((_, i) => s.off[i])) g += `<text class="um-warn" x="${W - 12}" y="${H - 10}" font-size="24" text-anchor="end">The ends are not lined up!</text>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Measure with units">${g}</svg>`;
      size(ctx, W, H);
    },
    parts: '[data-it], [data-end], [data-q]',
    partLabel: (ctx, el) => { if (el.dataset.q) return 'How many units: tap to show'; const i = +(el.dataset.it || el.dataset.end); return (el.dataset.end ? 'The end of the ' : 'The ') + ctx.s.it[i].name; },
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-it]'); return g ? 'i' + g.dataset.it : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^i\d$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a "?" shows (again: hides); a thing is picked (its − / + under the picture)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const q = el.closest && el.closest('[data-q]');
      if (q) { const k = q.dataset.q, on = ctx.shown(k); return ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; }); }
      const g = el.closest && el.closest('[data-it], [data-end]'); if (!g) return;
      const i = +(g.dataset.it != null ? g.dataset.it : g.dataset.end); ctx.sel = this.pickI(ctx) === i ? null : { it: i }; ctx.draw();
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: (el, p) => { const e = el.closest && el.closest('[data-end]'); if (e) return { e: +e.dataset.end }; const g = el.closest && el.closest('[data-it]'); return g ? { i: +g.dataset.it, p, o: ctx.s.off[+g.dataset.it] } : null; },
        move: (ref, p) => {
          const s = ctx.s, u = U(s), BASE = lay(s).base;
          if (ref.e != null) { const o = s.it[ref.e]; o.len = s.h ? clamp(Math.round((BASE - s.off[ref.e] - p[1]) / u), 1, 15) : clamp(Math.round((p[0] - X0 - s.off[ref.e]) / u * 2) / 2, 1, 15); ctx.sel = { end: ref.e }; }
          else s.off[ref.i] = s.h ? clamp(Math.round(ref.o - (p[1] - ref.p[1])), 0, 120) : clamp(Math.round(ref.o + p[0] - ref.p[0]), -100, 300);
        },
        end: ref => { const s = ctx.s; if (ref.i != null && Math.abs(s.off[ref.i]) < 14) s.off[ref.i] = 0; ctx.sel = ref.e != null ? { it: ref.e } : null; },
      });
    },
    itC(ctx, i) { const s = ctx.s, u = U(s), o = s.it[i], BASE = lay(s).base; if (!s.h) return P2S(ctx, X0 + s.off[i] + o.len * u / 2, this.rowY(s, i) + lay(s).B / 2); const gap = 840 / s.it.length; return P2S(ctx, 30 + gap * (i + 0.5), BASE - s.off[i] - o.len * u / 2); },
    endC(ctx, i) { const s = ctx.s, u = U(s), o = s.it[i], BASE = lay(s).base; if (!s.h) return P2S(ctx, X0 + s.off[i] + o.len * u, this.rowY(s, i) + lay(s).B / 2); const gap = 840 / s.it.length; return P2S(ctx, 30 + gap * (i + 0.5), BASE - s.off[i] - Math.round(o.len) * u - 22); },
    help: [
      { demo: 'drag', say: 'Drag the white circle to make it longer or shorter.', show: ctx => { const a = def.endC(ctx, 0); return { pts: [a, ctx.s.h ? [a[0], a[1] - 50] : [a[0] + 60, a[1]]] }; } },
      { demo: 'drag', say: 'Drag a thing to move it. Line up the ends to compare.', show: ctx => { const a = def.itC(ctx, 0); return { pts: [a, ctx.s.h ? [a[0], a[1] - 40] : [a[0] + 70, a[1]], a] }; } },
      { demo: 'tap', say: 'Tap a thing, then use − and + under the picture.', show: ctx => ({ tap: true, pts: [def.itC(ctx, ctx.s.it.length - 1)] }) },
      { demo: 'tap', say: 'Measure puts cubes under each thing. Tap a ? to see how many.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="units"]')] }) },
      { demo: 'field', say: 'Tap the ? under the picture to see which is longer.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Start with the ends apart: "Can we tell which is longer?" Then line up the ends.',
      'Measure with cubes, then with paperclips (in the gear): why are the numbers different?',
      'Height (in the gear): towers stand on the floor; drag one up onto a box to show why the bottoms must line up.'],
    coach: [{ at: ctx => { const p = def.endC(ctx, 0); return p && { left: p[0] - 28, top: p[1] - 28, right: p[0] + 28, bottom: p[1] + 28, width: 56, height: 56 }; }, say: 'Drag the white circle to change the length.', side: 'right' }, HELPBTN],
    which,
  };
  TK.define(def);
})();
