/* Kit tool: decimalgrid (Decimal grid). Key and setup keys as before: { k: 'decimalgrid', grid: 10 | 100 | 1000, shaded, shaded2, show: 'hidden' }.
   Keeps the hlfix behaviour of the old tool (tools2.js): the Tenths / Hundredths (/ Thousandths in G4-G5) switch at the top;
   with no grid in the set-up it reads the problem (0.7 or "tenths" -> tenths, 0.07 or "hundredths" -> hundredths,
   G4-G5 0.007 or "thousandths" -> thousandths) and converts the hundredths counts; switching keeps the shading
   (3 tenths -> 30 hundredths; a coarser grid rounds and says so); more than one whole draws up to 3 grids; a full whole is
   ringed "1 whole"; shaded is the lessons' blue (#9ecbe8), shaded2 their orange (#f6c17a); the last grid and shading are
   remembered for this lesson and problem (the kit's saved state, and the old awsajDecGrid: key so the old tool agrees).
   Gestures: paint (drag across cells), tap a cell -> bubble. Recolour any cell (6 colours); colours follow a cut / join. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, clamp, int, num, NS, P2S, R2S, elC, HELPBTN, pt, size, grade, COLORS, LS, fracHTML } = TK.util;
  const DG_KEY = 'awsajDecGrid:', A = '#9ecbe8', B = '#f6c17a';
  const has = (o, k) => o && o[k] != null && o[k] !== '';
  const big = () => /^G[45]/.test(grade());
  const UNIT = { 10: 'tenth', 100: 'hundredth', 1000: 'thousandth' }, MODE = { 10: 'Tenths', 100: 'Hundredths', 1000: 'Thousandths' };
  function problem() { try { const P = window.AwsajPlayer; return P && P.currentProblem ? P.currentProblem() : null; } catch (e) { return null; } }
  // the same reading of the problem as the old tool (tools2.js dgInfer)
  function infer(cfg) {
    const pr = problem(), gp = pr && pr.key && ((window.LESSON || {}).guideProblems || {})[pr.key];
    const t = [JSON.stringify(cfg || {}), pr && pr.text, pr && pr.label, gp && gp.intro, gp && gp.html && String(gp.html).replace(/<[^>]+>/g, ' ')].filter(Boolean).join(' ');
    if (big() && (/thousandths?/i.test(t) || /\d?\.\d{3}(?!\d)/.test(t))) return 1000;
    if (/hundredths?/i.test(t) || /(^|[^\d.])\d*\.\d{2}(?!\d)/.test(t) || /\/\s*100\b/.test(t)) return 100;
    if (/tenths?/i.test(t) || /(^|[^\d.])\d*\.\d(?!\d)/.test(t) || /\/\s*10\b/.test(t)) return 10;
    return 0;
  }
  const memKey = cfg => { const pr = problem(), L = window.LESSON || {}; return DG_KEY + (L.id || location.pathname) + ':' + ((pr && pr.key) || (cfg && Object.keys(cfg).length ? 'set-up' : 'menu')); };
  const cells = s => s.c.split('').map(Number);
  const setCells = (s, a) => { s.c = a.join(''); };
  const count = (s, v) => s.c.split('').filter(x => v == null ? x !== '0' : x === String(v)).length;
  const dp = n => n === 10 ? 1 : n === 100 ? 2 : 3;
  const dec = (k, n) => { const v = k / n; return Number.isInteger(v) ? String(v) : v.toFixed(dp(n)); };
  const words = (k, n) => `${k} ${UNIT[n]}${k === 1 ? '' : 's'}`;
  function layout(s) {     // one grid per whole (up to 3), side by side in a 900-wide drawing
    const G = s.G, S = G > 1 ? Math.min(460, (860 - (G - 1) * 40) / G) : 460;
    return { S, x0: gi => (900 - (G * S + (G - 1) * 40)) / 2 + gi * (S + 40), y0: 24, W: 900, H: S + 48 };
  }
  function cellRect(s, L, i) {
    const n = s.n, gi = Math.floor(i / n), j = i % n, x0 = L.x0(gi), y0 = L.y0, S = L.S, w = S / 10;
    if (n === 10) return [x0 + j * w, y0, w, S];
    if (n === 100) return [x0 + Math.floor(j / 10) * w, y0 + (j % 10) * S / 10, w, S / 10];
    return [x0 + Math.floor(j / 100) * w + (j % 10) * w / 10, y0 + (Math.floor(j / 10) % 10) * S / 10, w / 10, S / 10];
  }
  // a different grid: each cell maps to k finer cells (its colour too); a coarser grid shades a group when most of it is
  function regrid(s, g) {
    const n0 = s.n; if (g === n0) return;
    const a = cells(s), col = s.col, out = [], oc = {};
    if (g > n0) {
      const k = g / n0;
      a.forEach((v, i) => { for (let m = 0; m < k; m++) { out.push(v); if (col[i]) oc[i * k + m] = col[i]; } });
      s.rounded = false;
    } else {
      const k = n0 / g; let rounded = false;
      for (let i = 0; i < a.length / k; i++) {
        const grp = a.slice(i * k, i * k + k), on = grp.filter(Boolean).length, nb = grp.filter(x => x === 2).length;
        if (on && on < k) rounded = true;
        out.push(on * 2 >= k ? (nb * 2 > on ? 2 : 1) : 0);
        const cs = grp.map((_, m) => col[i * k + m] || null);
        if (cs.every(x => x && x === cs[0])) oc[i] = cs[0];
      }
      s.rounded = rounded;
    }
    s.n = g; s.c = out.join(''); s.col = oc;
  }
  function setTotal(s, k) {   // shade k cells from the start (keeping the orange cells first in their place), grow / shrink the wholes
    const n = s.n; k = clamp(Math.round(k), 0, 3 * n);
    const G = clamp(Math.ceil(k / n) || 1, 1, 3);
    let a = cells(s); if (a.length < G * n) a = a.concat(new Array(G * n - a.length).fill(0)); else a = a.slice(0, Math.max(G * n, a.length));
    const on = a.filter(Boolean).length;
    if (k > on) { for (let i = 0, d = k - on; i < a.length && d; i++) if (!a[i]) { a[i] = s.paint; d--; } }
    else if (k < on) { for (let i = a.length - 1, d = on - k; i >= 0 && d; i--) if (a[i]) { a[i] = 0; d--; delete s.col[i]; } }
    s.G = G; a = a.slice(0, G * n); setCells(s, a);
    Object.keys(s.col).forEach(i => { if (+i >= a.length) delete s.col[i]; });
  }
  // a third whole only when the shading needs it: grow when the last grid is full, shrink trailing empty grids
  function wholes(s) {
    const n = s.n; let a = cells(s), G = Math.max(1, Math.ceil(a.length / n));
    while (G > 1 && a.slice((G - 1) * n, G * n).every(x => !x)) G--;
    a = a.slice(0, G * n); while (a.length < G * n) a.push(0);
    s.G = G; setCells(s, a);
  }

  const def = {
    key: 'decimalgrid', title: 'Decimal grid', icon: '▦', place: 'tab', kit: 'Cells', headH: 0, winId: 'p-decimalgrid',
    winW: (ctx, AW) => Math.min(ctx.s.G > 1 ? 1000 : 760, AW * 0.55),
    swatches: [[A, 'Light blue (the lesson\'s shading)'], [B, 'Light orange (the second number)']].concat(COLORS),
    init(cfg, ctx) {
      const st = Object.assign({ grid: 100 }, cfg);
      // no grid in the set-up: its counts are hundredths (the old default), converted to the grid the problem uses
      if (!has(cfg, 'grid')) {
        const g = infer(cfg), ks = ['shaded', 'shaded2'].filter(k => has(st, k) && Number.isFinite(num(st[k], NaN)));
        if (g === 10 && ks.every(k => num(st[k]) % 10 === 0)) { st.grid = 10; ks.forEach(k => { st[k] = num(st[k]) / 10; }); }
        else if (g === 1000) { st.grid = 1000; ks.forEach(k => { st[k] = num(st[k]) * 10; }); }
      }
      let n = int(st.grid, 100); n = n === 10 ? 10 : n === 1000 ? 1000 : 100;
      const a0 = Math.max(0, int(st.shaded, 0)), c0 = Math.max(0, int(st.shaded2, 0)), G = clamp(Math.ceil((a0 + c0) / n) || 1, 1, 3);
      const a = new Array(n * G).fill(0), sa = clamp(a0, 0, n * G), sc = clamp(c0, 0, n * G - sa);
      for (let i = 0; i < sa; i++) a[i] = 1; for (let i = sa; i < sa + sc; i++) a[i] = 2;
      const s = { n, G, c: a.join(''), paint: 1, rounded: false, thou: big() || n === 1000 };
      // the reading shows unless the set-up hides it (show: "hidden")
      if (st.show !== 'hidden') s.rev = { f: true, d: true, w: true, s: true };
      void ctx; return s;
    },
    load(ctx) {      // first time on this problem with the new tool: the old tool's memory of the grid and shading
      const m = LS.get(memKey(ctx.cfg), null), s = ctx.s, same = m && (m.cfg != null ? m.cfg === JSON.stringify(ctx.cfg) : !Object.keys(ctx.cfg).length);
      if (same && [10, 100, 1000].includes(m.grid) && (m.grid !== 1000 || s.thou)) {
        if (m.grid !== s.n) regrid(s, m.grid);
        if (typeof m.cells === 'string' && /^[012]+$/.test(m.cells) && m.cells.length % m.grid === 0 && m.cells.length <= 3 * m.grid) { s.c = m.cells; s.G = m.cells.length / m.grid; s.col = {}; }
      }
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; if (typeof s.c !== 'string') s.c = '0'.repeat(s.n || 100); s.G = Math.max(1, Math.ceil(s.c.length / s.n)); },
    remember(ctx) { LS.set(memKey(ctx.cfg), { grid: ctx.s.n, cells: ctx.s.c, cfg: JSON.stringify(ctx.cfg) }); },
    read(ctx) {
      const s = ctx.s, n = s.n, t = count(s), a = count(s, 1), b = count(s, 2), out = [
        { k: 'f', label: 'Fraction', val: `${t}/${n}`, html: fracHTML(t, n) },
        { k: 'd', label: 'Decimal', val: dec(t, n), big: true },
        { k: 'w', label: 'In words', val: words(t, n), small: true }];
      if (a && b) out.push({ k: 's', label: 'Blue + orange', val: `${dec(a, n)} + ${dec(b, n)}`, small: true });
      return out;
    },
    note(ctx) {
      const s = ctx.s, n = s.n, t = count(s), bits = [];
      if (n >= 100 && t && t % (n / 10) === 0 && ctx.shown('f')) bits.push(`${fracHTML(t / (n / 10), 10)} = ${fracHTML(t, n)}`);
      if (s.rounded) bits.push('<span class="warn">Rounded: this grid cannot show that amount exactly</span>');
      return bits.join(' &nbsp; ');
    },
    edit: {
      d: ctx => ({ title: 'Type a decimal (0 to 3)', value: dec(count(ctx.s), ctx.s.n), dot: true, ok: v => { const s = ctx.s, k = v * s.n; if (!(v >= 0 && v <= 3) || Math.abs(k - Math.round(k)) > 1e-6) return false; s.rounded = false; setTotal(s, k); } , bad: 'That decimal does not fit this grid' }),
      f: ctx => ({ title: `How many ${UNIT[ctx.s.n]}s? (0 to ${3 * ctx.s.n})`, value: count(ctx.s), ok: k => { const s = ctx.s; if (!(k >= 0 && k <= 3 * s.n) || !Number.isInteger(k)) return false; s.rounded = false; setTotal(s, k); } }),
    },
    extras(ctx) {
      const s = ctx.s, opts = [10, 100].concat(s.thou ? [1000] : []);
      return `<div class="wy-seg" role="group" aria-label="Cut the whole into">` + opts.map(m => `<button type="button" data-mode="${m}" aria-pressed="${s.n === m}" title="${MODE[m]}" aria-label="${MODE[m]}"><span class="lg">${MODE[m]}</span><span class="sh">${m}ths</span></button>`).join('') + '</div>' +
        `<div class="wy-seg" role="group" aria-label="Shade with">` + [[1, A, 'Blue'], [2, B, 'Orange']].map(([p, c, l]) => `<button type="button" data-paint="${p}" aria-pressed="${s.paint === p}" title="Shade with ${l.toLowerCase()}" aria-label="Shade with ${l.toLowerCase()}"><i class="wy-sh" style="--sw:${c}"></i></button>`).join('') + '</div>';
    },
    headClick(ctx, b) {
      if (b.dataset.mode && +b.dataset.mode !== ctx.s.n) { ctx.act(() => { regrid(ctx.s, +b.dataset.mode); ctx.sel = null; }); if (ctx.s.rounded) ctx.toast('Rounded: this grid cannot show that amount exactly'); }
      if (b.dataset.paint) { ctx.s.paint = +b.dataset.paint; ctx.draw(); }
    },
    summary: ctx => { const s = ctx.s; return { grid: s.n, wholes: s.G, shaded: count(s, 1), shaded2: count(s, 2), decimal: dec(count(s), s.n), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const { s, v } = ctx, L = layout(s), a = cells(s), n = s.n, sel = ctx.sel;
      let g = '';
      a.forEach((x, i) => {
        const [cx, cy, cw, ch] = cellRect(s, L, i), fill = s.col[i] || (x === 1 ? A : x === 2 ? B : null);
        g += `<rect class="g-u${sel === i ? ' hi' : ''}" data-u="${i}" x="${cx.toFixed(2)}" y="${cy.toFixed(2)}" width="${cw.toFixed(2)}" height="${ch.toFixed(2)}" stroke-width="${n === 1000 ? 0.5 : 1.5}"${fill ? ` style="fill:${esc(fill)}"` : ''}/>`;
      });
      for (let gi = 0; gi < s.G; gi++) {
        const x0 = L.x0(gi), y0 = L.y0, S = L.S;
        if (n === 1000) for (let k = 1; k < 10; k++) g += `<line class="g-line" x1="${x0}" y1="${y0 + k * S / 10}" x2="${x0 + S}" y2="${y0 + k * S / 10}" stroke-width="1.5"/>`;
        for (let k = 1; k < 10; k++) g += `<line class="g-line" x1="${x0 + k * S / 10}" y1="${y0}" x2="${x0 + k * S / 10}" y2="${y0 + S}" stroke-width="${n === 10 ? 3 : 2.5}"/>`;
        g += `<rect class="g-edge" x="${x0}" y="${y0}" width="${S}" height="${S}"/>`;
        if (a.slice(gi * n, gi * n + n).every(Boolean)) {
          const cx = x0 + S / 2, ty = y0 - 12;
          g += `<rect class="g-whole" x="${x0 - 12}" y="${y0 - 12}" width="${S + 24}" height="${S + 24}" rx="18"/><g class="g-wtag" pointer-events="none"><rect x="${cx - 52}" y="${ty - 14}" width="104" height="28" rx="14"/>` +
            `<text x="${cx}" y="${ty + 1}" font-size="18" font-weight="700" text-anchor="middle" dominant-baseline="central">1 whole</text></g>`;
        }
      }
      v.box.innerHTML = `<svg viewBox="-14 -14 ${L.W + 28} ${L.H + 28}" xmlns="${NS}" role="img" aria-label="Decimal grid">${g}</svg>`;
      size(ctx, L.W + 28, L.H + 28);
      this.remember(ctx);
    },
    parts: '[data-u]', partLabel: (ctx, el) => `${UNIT[ctx.s.n][0].toUpperCase() + UNIT[ctx.s.n].slice(1)} ${+el.dataset.u % ctx.s.n + 1}${ctx.s.G > 1 ? ' of whole ' + (Math.floor(+el.dataset.u / ctx.s.n) + 1) : ''}`,
    part: (ctx, el) => { const u = el.closest && el.closest('.wyt [data-u]'); return u ? 'c' + u.dataset.u : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const s = ctx.s, i = +id.slice(1), a = cells(s); if (i >= a.length) return; if (c) { s.col[i] = c; if (!a[i]) { a[i] = c === B ? 2 : 1; setCells(s, a); } } else delete s.col[i]; },
    paint(s, i, v) { const a = cells(s); if (i >= a.length) return; a[i] = v; if (!v) delete s.col[i]; setCells(s, a); },
    acts(ctx, ref) {
      const s = ctx.s, i = ref.i, n = s.n, unit = UNIT[n], a = cells(s); if (i >= a.length) return null; ctx.sel = i;
      const on = !!a[i], finer = n === 10 ? 100 : n === 100 && s.thou ? 1000 : 0, coarser = n === 1000 ? 100 : n === 100 ? 10 : 0;
      const acts = [
        { id: 'to', ic: 'fill', label: 'Shade up to here', hint: 'Or drag across the grid', pri: true, run: () => { const b = cells(s); for (let j = 0; j <= i; j++) if (!b[j]) b[j] = s.paint; setCells(s, b); s.rounded = false; } },
        on ? { id: 'off', ic: 'minus', label: `Unshade this ${unit}`, hint: 'Takes the shading off this part', run: () => { this.paint(s, i, 0); s.rounded = false; } }
          : { id: 'on', ic: 'plus', label: `Shade this ${unit}`, hint: 'Or drag over it', run: () => { this.paint(s, i, s.paint); s.rounded = false; } },
        { id: 'col', ic: 'palette', label: 'Colour', hint: 'Two colours show 0.3 + 0.4', colour: { get: () => s.col[ref.i] || null, set: x => this.setCol(ctx, 'c' + ref.i, x) } }];
      if (finer) acts.push({ id: 'cut', ic: 'split', label: `Cut into ${UNIT[finer]}s`, hint: 'Or use the switch at the top', run: () => { regrid(s, finer); ref.i = ref.i * (finer / n) + (finer / n) - 1; ctx.sel = ref.i; } });
      else if (coarser) acts.push({ id: 'join', ic: 'join', label: `Join into ${UNIT[coarser]}s`, hint: 'Or use the switch at the top', run: () => { regrid(s, coarser); ref.i = Math.floor(ref.i / (n / coarser)); ctx.sel = ref.i; if (s.rounded) ctx.toast('Rounded: this grid cannot show that amount exactly'); } });
      return { title: `This ${unit}`, acts };
    },
    tap(ctx, el, at) {
      TK.closePops(); const u = el.closest && el.closest('[data-u]'); if (!u) return;
      const ref = { i: +u.dataset.u }; ctx.sel = ref.i; ctx.draw(); ctx.bubble(at, () => this.acts(ctx, ref));
    },
    mount(ctx) {
      const { v } = ctx; let g = null;
      v.box.addEventListener('pointerdown', e => { const u = e.target.closest('[data-u]'); if (!u || e.button) return; g = { i: +u.dataset.u, moved: false, el: u, seen: new Set([+u.dataset.u]) }; v.box.setPointerCapture(e.pointerId); });
      v.box.addEventListener('pointermove', e => {
        if (!g) return; const u = TK.util.hitAt(e.clientX, e.clientY, '.wyt [data-u]'); if (!u || !v.box.contains(u)) return;
        const i = +u.dataset.u; if (g.seen.has(i) && g.moved) return;
        if (i === g.i && !g.moved) return;
        const s = ctx.s;
        if (!g.moved) { TK.closePops(); ctx.save(); g.moved = true; g.val = cells(s)[g.i] ? 0 : s.paint; this.paint(s, g.i, g.val); }
        g.seen.add(i); this.paint(s, i, g.val); s.rounded = false; ctx.draw();
      });
      const end = e => { if (!g) return; const G0 = g; g = null; if (G0.moved) { wholes(ctx.s); ctx.draw(); } else if (e.type === 'pointerup') this.tap(ctx, G0.el, pt(e)); };
      v.box.addEventListener('pointerup', end); v.box.addEventListener('pointercancel', () => { g = null; });
    },
    cellC(ctx, i) { const s = ctx.s, L = layout(s), [x, y, w, h] = cellRect(s, L, Math.min(i, s.c.length - 1)); return P2S(ctx, x + w / 2, y + h / 2); },
    help: [
      { demo: 'paint', say: 'Drag across the grid to shade it.', show: ctx => { const L = layout(ctx.s); return { pts: [P2S(ctx, L.x0(0) + 20, L.y0 + L.S / 2), P2S(ctx, L.x0(0) + L.S * 0.35, L.y0 + L.S / 2), P2S(ctx, L.x0(0) + L.S * 0.65, L.y0 + L.S / 2)] }; } },
      { demo: 'tap', say: 'Tap a part. A bubble shows what you can do with it.', show: ctx => ({ tap: true, pts: [def.cellC(ctx, Math.floor(ctx.s.n * 0.35))] }) },
      { demo: 'colour', say: 'Colour parts in two colours to show 0.3 + 0.4.', show: ctx => ({ tap: true, pts: [def.cellC(ctx, Math.floor(ctx.s.n * 0.15))] }) },
      { demo: 'step', say: 'Switch to hundredths: 0.7 is the same as 0.70.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-mode="100"]')] }) },
      { demo: 'field', say: 'Tap a ? to see it. Tap the decimal to type a new one.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="d"]')] }) },
    ],
    tips: ['Shade 7 tenths, then switch to hundredths: the shading stays, so 0.7 = 0.70 is seen, not told.',
      'Use the two shades for addition: 3 tenths blue + 4 tenths orange = 0.7 (the header adds them).',
      'The 🪄 Colour parts pen (✎ in the title bar) colours many parts fast: drag it across the strips.',
      'Hide the reading (tap a value, or set show: "hidden") and ask students to read the shading first.'],
    coach: [
      { at: ctx => { const L = layout(ctx.s); return R2S(ctx, L.x0(0), L.y0, L.S * 0.3, L.S); }, say: 'Drag across the grid to shade it.', side: 'right' },
      { at: ctx => { const L = layout(ctx.s); return R2S(ctx, L.x0(0) + L.S * 0.3, L.y0, L.S * 0.1, L.S); }, say: 'Tap a part to colour it or cut it into hundredths.', side: 'right' },
      HELPBTN],
    regrid, setTotal, count,
  };
  TK.define(def);
})();
