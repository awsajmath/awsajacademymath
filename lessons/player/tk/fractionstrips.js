/* Kit tool: fractionstrips (Fraction wall / strips). TOOL_SPECS 3.2. Built on the Touch + Context kit (tk.js).
   Set-up keys (every shape the lessons use, scanned 28 Nov from lessons/_kit/defs):
     dens     the rows, e.g. [1, 4, 8] (any denominator 1 to 100; the lessons use up to 100, and 2 to 5 rows)
     shade    parts shaded per row, from the left, e.g. { "4": 3, "8": 6 } (a row that is not in dens is added)
     line     where the ruler line stands: "3/4", improper "7/4", mixed "2 3/4", "107/10". A line past 1 makes the wall that
              many wholes long (up to 12). When no row has a part end at the line ("1/3" with dens [1, 8]) the line's own
              row (its denominator, in lowest terms) is added, so the line always stands at part ends.
     pieces   pieces in the tray at the start: "3/8" = 3 pieces of 1 eighth (["9/12", "1/12"] = 10 twelfths)
     labels   "fraction" (default: stacked unit fractions), "word" ("quarter") or "none"; wholes (1 to 12);
     compare  two fractions, e.g. ["5/8", "5/7"]: shaded in their rows, "more" by the bigger; answer; label.
   Every fraction is drawn stacked (numerator over a bar over the denominator), never with a slash.
   Gestures: tap a part -> bubble (shade / clear, cut every part in 2, colour, copy to the tray); tap a row's name -> bubble
   (shade all, join pairs, line the ruler up with the shading, take the row away); drag a row's name to move the strip next to
   another; drag the ruler handle (it snaps to part ends: the rows that line up are ringed and written as equal fractions);
   drag a part into the tray (pieces snap end to end from 0, a new whole starts past 1); ring parts -> group bubble. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, P1 = window.AwsajP1; if (!TK || !W1 || !W2 || !P1) return;
  const { esc, clamp, int, T, NS, P2S, R2S, elC, ellipse, HELPBTN, pt, size, fracHTML, parseNum } = TK.util;
  const COL = { 1: '#9ec5f0', 2: '#f6a6a6', 3: '#ffd58a', 4: '#a8dba8', 5: '#c9b3f0', 6: '#f7c29e', 7: '#9fe0dc', 8: '#f3b0d6', 9: '#d7e39a', 10: '#b5c7f5', 11: '#e8c4a0', 12: '#f4a259' };
  const PAL = Object.values(COL);
  const colOf = d => COL[d] || PAL[d % PAL.length];
  const gcd = (a, b) => b ? gcd(b, a % b) : Math.abs(a);
  const EPS = 1e-7;
  const X0 = 190, SL = 1080, RO = 150, RH = 88, GAP = 14, TOP = 84;
  // "3/4" -> { n: 3, d: 4 }; "2 3/4" -> 11/4; 0.5 -> 1/2 (d up to 100)
  function frac(v) {
    if (v == null || v === '') return null;
    const s = String(v).trim().replace(/[−–]/g, '-');
    let m = s.match(/^(\d+)\s+(\d+)\/(\d+)$/); if (m && +m[3]) return { n: +m[1] * +m[3] + +m[2], d: +m[3] };
    m = s.match(/^(\d+)\/(\d+)$/); if (m && +m[2]) return { n: +m[1], d: +m[2] };
    const x = parseNum(s); if (!Number.isFinite(x) || x < 0) return null;
    for (let d = 1; d <= 100; d++) if (Math.abs(x * d - Math.round(x * d)) < 1e-6) return { n: Math.round(x * d), d };
    return null;
  }
  const fv = f => f ? f.n / f.d : 0;
  const shN = r => r.sh.length;
  const contig = r => r.sh.every((x, i) => r.sh.includes(i)) && r.sh.length && Math.max(...r.sh) === r.sh.length - 1;
  // the ruler line always stands at a part end of some row
  const ends = s => { const o = []; s.rows.forEach(r => { for (let i = 0; i <= r.d * s.W; i++) o.push(i / r.d); }); return o; };
  const snap = (s, v) => ends(s).reduce((b, x) => Math.abs(x - v) < Math.abs(b - v) ? x : b, 0);
  const aligned = (s, v) => v > EPS ? s.rows.filter(r => Math.abs(v * r.d - Math.round(v * r.d)) < 1e-6) : [];
  const trayLen = s => s.tray.reduce((a, p) => a + 1 / p.d, 0);
  const fr = (n, d) => d === 1 ? String(n) : fracHTML(n, d);
  const words = (n, d) => `${n} ${P1.partWord(d, n)}`;
  function sumOf(s) {               // the tray: a + b + ... = total (one denominator when the pieces share one)
    if (!s.tray.length) return null;
    const ds = [...new Set(s.tray.map(p => p.d))], L = ds.reduce((a, d) => a * d / gcd(a, d), 1);
    const runs = []; s.tray.forEach(p => { const r = runs[runs.length - 1]; if (r && r.d === p.d) r.n++; else runs.push({ n: 1, d: p.d }); });
    const tot = runs.reduce((a, r) => a + r.n * L / r.d, 0);
    return { runs, n: tot, d: L, html: runs.map(r => fr(r.n, r.d)).join(' + ') + ' = ' + fr(tot, L), txt: runs.map(r => words(r.n, r.d)).join(' + ') + ' = ' + words(tot, L) };
  }
  const wholesNeeded = s => Math.max(1, Math.ceil(Math.max(s.line || 0, ...s.rows.map(r => shN(r) / r.d)) - EPS));
  function geo(s) {
    const TW = Math.max(1, Math.ceil(trayLen(s) - EPS)), span = Math.max(s.W, TW), Lw = SL / span;
    const ry = s.rows.map((r, i) => TOP + i * (RH + GAP)), trayY = TOP + s.rows.length * (RH + GAP) + 26;
    return { Lw, span, TW, ry, trayY, W: X0 + SL + RO + 20, H: trayY + RH + 20 };
  }
  function addRow(s, d) { const r = { id: s.nid++, d: clamp(d, 1, 100), sh: [] }; s.rows.push(r); return r; }
  const rowOf = (s, d) => s.rows.find(r => r.d === d);
  const def = {
    key: 'fractionstrips', title: 'Fraction wall', icon: '🟦', place: 'band', kit: 'Fractions', headH: 0, winId: 'p-fractionstrips',
    winW: (ctx, AW) => Math.min(AW * 0.94, 1240),
    init(cfg) {
      const s = { rows: [], nid: 0, tray: [], tid: 0, line: null, lab: ['word', 'none'].includes(cfg.labels) ? cfg.labels : 'fraction', cmp: null, W: 1 };
      let dens = (Array.isArray(cfg.dens) ? cfg.dens : cfg.dens != null ? [cfg.dens] : cfg.den != null ? [1, cfg.den] : [1, 2, 3, 4, 6, 8]).map(d => int(d, 0)).filter(d => d >= 1);
      if (!dens.length) dens = [1];
      dens.slice(0, 8).forEach(d => addRow(s, d));
      const sh = cfg.shade && typeof cfg.shade === 'object' && !Array.isArray(cfg.shade) ? cfg.shade : {};
      Object.keys(sh).forEach(k => { const d = int(k, 0); if (d < 1 || d > 100) return; const r = rowOf(s, d) || (s.rows.length < 8 ? addRow(s, d) : null); if (r) r.sh = Array.from({ length: clamp(int(sh[k], 0), 0, d * 12) }, (_, i) => i); });
      if (Array.isArray(cfg.compare)) { s.cmp = cfg.compare.slice(0, 2).map(frac).filter(Boolean); s.cmp.forEach(f => { const r = rowOf(s, f.d) || (s.rows.length < 8 ? addRow(s, f.d) : null); if (r) r.sh = Array.from({ length: f.n }, (_, i) => i); }); }
      const L = frac(cfg.line);
      if (L) { s.line = fv(L); }
      (Array.isArray(cfg.pieces) ? cfg.pieces : []).forEach(p => { const f = frac(p); if (!f || f.d > 100) return; for (let i = 0; i < Math.min(f.n, 60); i++) s.tray.push({ id: s.tid++, d: f.d }); });
      s.W = clamp(int(cfg.wholes, 0) || wholesNeeded(s), 1, 12);
      if (s.line != null) { s.line = Math.min(s.line, s.W); if (!aligned(s, s.line).length && L) { const g = gcd(L.n, L.d), d = L.d / g; if (d <= 100 && s.rows.length < 8) addRow(s, d); } }
      return s;
    },
    fix(ctx) { const s = ctx.s; s.rows = s.rows || []; s.tray = s.tray || []; },
    read(ctx) {
      const s = ctx.s, out = [], shd = s.rows.filter(r => r.d > 1 && shN(r));
      if (s.line != null && s.line > EPS) {
        const al = aligned(s, s.line).filter(r => r.d > 1 || Math.abs(s.line - Math.round(s.line)) < EPS);
        const fine = s.rows.reduce((a, r) => Math.max(a, r.d), 1), n = Math.round(s.line * fine), g = gcd(n, fine);
        out.push({ k: 'line', label: 'Line at', val: words(n / g, fine / g), html: fr(n / g, fine / g) });
        if (al.length >= 2) out.push({ k: 'eq', label: 'Equal', val: al.map(r => words(Math.round(s.line * r.d), r.d)).join(' = '), html: al.map(r => fr(Math.round(s.line * r.d), r.d)).join(' = '), big: true });
      }
      if (shd.length) out.push({ k: 'sh', label: 'Shaded', val: shd.map(r => words(shN(r), r.d)).join(', '), html: shd.slice(0, 3).map(r => fr(shN(r), r.d)).join(' , ') });
      if (shd.length >= 2 && !out.some(o => o.k === 'eq')) {
        const [a, b] = shd, va = shN(a) / a.d, vb = shN(b) / b.d, c = Math.abs(va - vb) < EPS ? '=' : va > vb ? '>' : '<';
        out.push({ k: 'cmp', label: 'Compare', val: `${words(shN(a), a.d)} ${c} ${words(shN(b), b.d)}`, html: `${fr(shN(a), a.d)} ${c} ${fr(shN(b), b.d)}`, big: true });
      }
      const sm = sumOf(s); if (sm) out.push({ k: 'sum', label: 'Tray', val: sm.txt, html: sm.html, big: !out.some(o => o.big) });
      if (!out.length) out.push({ k: 'rows', label: 'Strips', val: String(s.rows.length) });
      return out;
    },
    edit: {
      line: ctx => { const s = ctx.s, fine = s.rows.reduce((a, r) => Math.max(a, r.d), 1);
        return { title: `Put the line at how many ${P1.partWord(fine, 2)}? (0 to ${fine * s.W})`, value: Math.round((s.line || 0) * fine), ok: v => Number.isInteger(v) && v >= 0 && v <= fine * s.W ? void (s.line = v / fine) : false }; },
      rows: ctx => ({ title: 'Add a strip cut into how many equal parts? (1 to 100)', value: '', ok: v => Number.isInteger(v) && v >= 1 && v <= 100 && ctx.s.rows.length < 8 ? void addRow(ctx.s, v) : false, bad: 'Up to 8 strips, 1 to 100 parts' }),
    },
    settings: { add: ctx => def.edit.rows(ctx) },
    extras: ctx => `<span class="wy-set small">Add a strip <button type="button" data-f="add" title="Add a strip cut into equal parts" aria-label="Add a strip">+</button></span>`,
    note(ctx) {
      const s = ctx.s, sm = sumOf(s);
      if (sm && sm.n > sm.d) return `<b>The tray is more than 1 whole: a new whole starts.</b>`;
      const al = s.line != null ? aligned(s, s.line).filter(r => r.d > 1) : [];
      if (al.length >= 2 && ctx.shown('eq')) return `<b>The ringed strips end at the same place: they are equal.</b>`;
      return s.line == null ? 'Drag the red handle across the wall to find equal fractions.' : '';
    },
    summary: ctx => { const s = ctx.s; return { W: s.W, rows: s.rows.map(r => [r.d, shN(r)]), line: s.line, aligned: s.line != null ? aligned(s, s.line).map(r => r.d) : [], tray: s.tray.map(p => p.d), lab: s.lab, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    fluid: true,                   // drawn again when its room's width changes (the label size follows the room)
    draw(ctx) {
      const { s, v } = ctx, G = geo(s), sel = ctx.sel || {}, al = s.line != null ? aligned(s, s.line) : [];
      // readable in a narrow panel (tool audit D15): the labels grow (up to 3x) so they show at the readable size; each still fits its part
      const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, kx = rm.w > 0 ? Math.min(rm.w / G.W, rm.h > 0 ? rm.h / G.H : 9) : 0;
      const F = kx > 0 ? Math.max(1, Math.min(3, (ctx.txtPx ? ctx.txtPx() : 16) / (20 * kx))) : 1;
      let g = '';
      // equal shading without a line: rows shaded from the left to the same amount
      const eqSh = {}; s.rows.filter(r => contig(r)).forEach(r => { const k = (shN(r) / r.d).toFixed(6); (eqSh[k] = eqSh[k] || []).push(r.id); });
      s.rows.forEach((r, ri) => {
        const y = G.ry[ri], pw = G.Lw / r.d, n = r.d * s.W, on = new Set(r.sh), c = colOf(r.d);
        g += `<g class="fs-row" data-row="${r.id}"><rect class="fs-grip${sel.row === r.id ? ' sel' : ''}" data-rowg="${r.id}" x="8" y="${y}" width="${X0 - 24}" height="${RH}" rx="14"/>`;
        g += r.d === 1 ? T((X0 - 16) / 2 + 4, y + RH / 2, '1 whole', W1.fitSize('1 whole', X0 - 24, Math.min(24 * F, RH * 0.6)), 't-ink')
          : F > 1.4 ? W1.fracSVG((X0 - 16) / 2, y + RH / 2, 1, r.d, Math.min(24 * F, RH * 0.42)) : W1.fracSVG(46, y + RH / 2, 1, r.d, 24) + T(118, y + RH / 2, P1.partWord(r.d, 2), W1.fitSize(P1.partWord(r.d, 2), 96, 18), 't-muted');
        for (let i = 0; i < n; i++) {
          const x = X0 + i * pw, cc = s.col['p' + r.id + '_' + i], sl = sel.parts && sel.parts.includes(r.id + ':' + i);
          g += `<rect class="fs-p${on.has(i) ? ' on' : ''}${sl ? ' sel' : ''}" data-part="${r.id}:${i}" x="${x}" y="${y}" width="${pw}" height="${RH}" style="--fs:${cc || c}"/>`;
          if (s.lab !== 'none' && pw >= 54) {
            const tc = on.has(i) ? 'fs-t on' : 'fs-t';
            if (r.d === 1) g += T(x + pw / 2, y + RH / 2, '1 whole', W1.fitSize('1 whole', pw, Math.min(26 * F, RH * 0.6)), tc);
            else if (s.lab === 'word' && pw >= P1.ordinal(r.d).length * 12) g += T(x + pw / 2, y + RH / 2, P1.ordinal(r.d), W1.fitSize(P1.ordinal(r.d), pw, 22 * F), tc);
            else if (s.lab !== 'word') g += `<g class="${on.has(i) ? 'fs-on' : ''}">` + W1.fracSVG(x + pw / 2, y + RH / 2, 1, r.d, Math.min(26 * F, RH * 0.42, F > 1 ? pw / 1.5 : pw / 2.6), tc) + '</g>';
          }
        }
        if (r.d === 1) for (let w = 0; w < s.W; w++) g += `<rect class="fs-whole" x="${X0 + w * G.Lw + 3}" y="${y - 5}" width="${G.Lw - 6}" height="${RH + 10}" rx="18"/>`;
        if (al.includes(r) && s.line > EPS) g += `<rect class="fs-eq" x="${X0 - 4}" y="${y - 4}" width="${s.line * G.Lw + 8}" height="${RH + 8}" rx="10"/>`;
        const ek = contig(r) && r.d > 1 ? (shN(r) / r.d).toFixed(6) : null;
        if (ek && eqSh[ek] && eqSh[ek].length >= 2 && s.line == null) g += `<rect class="fs-eq" x="${X0 - 4}" y="${y - 4}" width="${shN(r) * pw + 8}" height="${RH + 8}" rx="10"/>` + T(X0 + shN(r) * pw + 40, y + 16, 'equal', Math.min(18 * F, 30), 'fs-eqt');
        // the shaded amount beside the row (? until tapped)
        const rx = X0 + SL + 16, q = 'r' + r.id, shw = ctx.shown(q);
        if (r.d > 1 && shN(r)) {
          g += `<g class="w2-q${shw ? ' on' : ''}" data-q="${q}"><rect x="${rx}" y="${y + 4}" width="${RO - 22}" height="${RH - 8}" rx="12"/>` + (shw ? W1.fracSVG(rx + (RO - 22) / 2, y + RH / 2, shN(r), r.d, Math.min(26 * F, RH * 0.42)) : T(rx + (RO - 22) / 2, y + RH / 2, '?', Math.min(30 * F, RH * 0.7), '')) + '</g>';
          const other = s.rows.filter(o => o !== r && o.d > 1 && shN(o));
          if (other.length === 1 && shw && ctx.shown('r' + other[0].id) && shN(r) / r.d > shN(other[0]) / other[0].d + EPS) g += T(rx + (RO - 22) / 2, y - 2, 'more', Math.min(18 * F, 30), 'fs-more');
        }
        g += '</g>';
      });
      // the tray
      const ty = G.trayY, sm = sumOf(s);
      g += `<rect class="fs-tray${sel.tray ? ' hi' : ''}" data-tray="1" x="${X0}" y="${ty}" width="${G.TW * G.Lw}" height="${RH}" rx="10"/>` + (F > 1.4 ? T(X0 / 2, ty + RH / 2, 'Tray', W1.fitSize('Tray', X0 - 24, Math.min(22 * F, RH * 0.5)), 't-ink') : T(X0 / 2, ty + RH / 2 - 12, 'Tray', 22, 't-ink') + T(X0 / 2, ty + RH / 2 + 16, 'drag parts here', W1.fitSize('drag parts here', X0 - 20, 18), 't-muted'));
      let tx = X0; s.tray.forEach(p => { const w = G.Lw / p.d, cc = s.col['t' + p.id];
        g += `<g class="fs-tpg" data-tp="${p.id}"><rect class="fs-tp${sel.tp === p.id ? ' sel' : ''}" x="${tx}" y="${ty + 6}" width="${w}" height="${RH - 12}" style="--fs:${cc || colOf(p.d)}"/>` + (w >= 54 && s.lab !== 'none' ? W1.fracSVG(tx + w / 2, ty + RH / 2, 1, p.d, Math.min(24 * F, RH * 0.42, F > 1 ? w / 1.5 : w / 2.6), 'fs-t on') : '') + '</g>'; tx += w; });
      for (let w = 0; w < G.TW; w++) if (trayLen(s) >= w + 1 - EPS) g += `<rect class="fs-whole" x="${X0 + w * G.Lw + 3}" y="${ty - 2}" width="${G.Lw - 6}" height="${RH + 4}" rx="16"/>`;
      if (sm) { const shw = ctx.shown('sum'), rx = X0 + SL + 16; g += `<g class="w2-q${shw ? ' on' : ''}" data-q="sum"><rect x="${rx}" y="${ty + 4}" width="${RO - 22}" height="${RH - 8}" rx="12"/>` + (shw ? W1.fracSVG(rx + (RO - 22) / 2, ty + RH / 2, sm.n, sm.d, Math.min(26 * F, RH * 0.42)) : T(rx + (RO - 22) / 2, ty + RH / 2, '?', Math.min(30 * F, RH * 0.7), '')) + '</g>'; }
      // the ruler line and its handle (parked at 0 until dragged)
      const lv = s.line == null ? 0 : s.line, lx = X0 + lv * G.Lw;
      g += `<g class="fs-ruler" data-ruler="1"><path class="fs-rl${s.line == null ? ' park' : ''}" d="M${lx} ${TOP - 22}V${G.ry[G.ry.length - 1] + RH + 8}"/>` +
        `<g class="fs-h" data-rh="1"><circle cx="${lx}" cy="${TOP - 46}" r="34"/>${T(lx, TOP - 46, '⇔', 30, '')}</g></g>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Fraction wall with ${s.rows.length} strips">${g}</svg>`;
      ctx.minFs = 30;                // the kit keeps the labels readable: a band asks for the height they need (tool audit D15)
      size(ctx, G.W, G.H);
    },
    parts: '[data-part], [data-rowg], [data-tp], [data-rh]',
    partLabel(ctx, el) {
      const s = ctx.s;
      if (el.dataset.part) { const [id, i] = el.dataset.part.split(':').map(Number), r = s.rows.find(x => x.id === id); return r ? `1 ${P1.ordinal(r.d)}, part ${i + 1}` : 'Part'; }
      if (el.dataset.rowg) { const r = s.rows.find(x => x.id === +el.dataset.rowg); return r ? `Strip of ${P1.partWord(r.d, 2)}` : 'Strip'; }
      if (el.dataset.tp) return 'Piece in the tray';
      return 'Ruler line handle';
    },
    part(ctx, el) {
      const p = el.closest && el.closest('.wyt [data-part]'); if (p) { const [id, i] = p.dataset.part.split(':'); return 'p' + id + '_' + i; }
      const t = el.closest && el.closest('.wyt [data-tp]'); return t ? 't' + t.dataset.tp : null;
    },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // moves
    shade(s, r, idx, on) { const set = new Set(r.sh); idx.forEach(i => on ? set.add(i) : set.delete(i)); r.sh = [...set].sort((a, b) => a - b); },
    split(ctx, r) { const s = ctx.s; if (r.d * 2 > 100) { ctx.toast('Up to 100 parts in a strip'); return false; } r.sh = r.sh.flatMap(i => [2 * i, 2 * i + 1]); r.d *= 2; Object.keys(s.col).forEach(k => { if (k.startsWith('p' + r.id + '_')) delete s.col[k]; }); },
    joinWhy: r => r.d % 2 ? 'Join pairs needs an even number of parts' : r.sh.some(i => !r.sh.includes(i ^ 1)) ? 'The shading does not fit bigger parts' : '',
    join(ctx, r) { const s = ctx.s, w = this.joinWhy(r); if (w) { ctx.toast(w); return false; } r.sh = r.sh.filter(i => i % 2 === 0).map(i => i / 2); r.d /= 2; Object.keys(s.col).forEach(k => { if (k.startsWith('p' + r.id + '_')) delete s.col[k]; }); },
    toTray(ctx, d, k = 1) { const s = ctx.s; if (s.tray.length + k > 60 || trayLen(s) + k / d > 12 + EPS) { ctx.toast('The tray is full'); return false; } for (let i = 0; i < k; i++) s.tray.push({ id: s.tid++, d }); s.rev.sum = s.rev.sum || false; },
    fixW(s) { s.W = clamp(Math.max(s.W, wholesNeeded(s)), 1, 12); },
    partActs(ctx, ref) {
      const s = ctx.s, r = s.rows.find(x => x.id === ref.id); if (!r) return null; const on = r.sh.includes(ref.i);
      ctx.sel = { parts: [r.id + ':' + ref.i] };
      return { title: `1 ${P1.ordinal(r.d)} · ${words(shN(r), r.d)} shaded`, acts: [
        { id: 'shade', ic: on ? 'none' : 'fill', label: on ? 'Clear it' : 'Shade it', hint: 'The shaded amount is written beside the strip', pri: true, run: () => this.shade(s, r, [ref.i], !on) },
        { id: 'split', ic: 'split', label: 'Cut every part in 2', hint: `${P1.partWord(r.d, 2)} become ${P1.partWord(r.d * 2, 2)}: the shading stays the same size`, dis: r.d * 2 > 100, why: 'Up to 100 parts in a strip', close: true, run: () => this.split(ctx, r) },
        W2.colAct(() => s.col['p' + r.id + '_' + ref.i] || null, x => this.setCol(ctx, 'p' + r.id + '_' + ref.i, x), 'Pick any color for this part'),
        { id: 'tray', ic: 'next', label: 'Put a copy in the tray', hint: 'Or drag the part down to the tray', run: () => this.toTray(ctx, r.d) }] };
    },
    rowActs(ctx, ref) {
      const s = ctx.s, r = s.rows.find(x => x.id === ref.id); if (!r) return null; ctx.sel = { row: r.id };
      const all = shN(r) >= r.d * s.W;
      return { title: `Strip of ${P1.partWord(r.d, 2)}`, acts: [
        { id: 'all', ic: all ? 'none' : 'fill', label: all ? 'Clear the strip' : 'Shade the whole strip', hint: r.d > 1 ? `${r.d} ${P1.partWord(r.d, 2)} make 1 whole` : 'This strip is 1 whole', pri: true, run: () => { r.sh = all ? [] : Array.from({ length: r.d * s.W }, (_, i) => i); } },
        { id: 'join', ic: 'join', label: 'Join parts in pairs', hint: `${P1.partWord(r.d, 2)} become ${r.d % 2 ? 'bigger parts' : P1.partWord(r.d / 2, 2)}`, dis: !!this.joinWhy(r), why: this.joinWhy(r), close: true, run: () => this.join(ctx, r) },
        { id: 'line', ic: 'mark', label: 'Line up the ruler with the shading', hint: 'Which other strips end there?', dis: !shN(r), why: 'Shade some parts first', run: () => { s.line = shN(r) / r.d; } },
        { id: 'del', ic: 'trash', label: 'Take this strip away', hint: 'Start again brings it back', dis: s.rows.length < 2, why: 'The wall needs a strip', close: true, run: () => { s.rows = s.rows.filter(x => x !== r); } }] };
    },
    wallActs(ctx) {
      const s = ctx.s; ctx.sel = null; const nd = [2, 3, 4, 5, 6, 8, 10, 12].find(d => !rowOf(s, d)) || 12; const nx = { fraction: 'word', word: 'none', none: 'fraction' }[s.lab];
      return { title: 'The fraction wall', acts: [
        { id: 'add', ic: 'plus', label: `Add a strip of ${P1.partWord(nd, 2)}`, hint: 'Any number of parts: "Add a strip" at the top', pri: true, dis: s.rows.length >= 8, why: 'Up to 8 strips', run: () => { addRow(s, nd); } },
        { id: 'lab', ic: 'mark', label: nx === 'word' ? 'Labels: words' : nx === 'none' ? 'Labels: none' : 'Labels: fractions', hint: 'Hide the labels: "What is each part called?"', run: () => { s.lab = nx; } },
        { id: 'clear', ic: 'eraser', label: 'Clear all the shading', hint: 'The strips stay', dis: !s.rows.some(shN), why: 'Nothing is shaded', run: () => { s.rows.forEach(r => { r.sh = []; }); } },
        { id: 'empty', ic: 'trash', label: 'Empty the tray', hint: 'Or drag pieces out of the tray', dis: !s.tray.length, why: 'The tray is empty', run: () => { s.tray = []; } }] };
    },
    rulerActs(ctx) {
      const s = ctx.s, E = ends(s).filter((x, i, a) => a.indexOf(x) === i).sort((a, b) => a - b), cur = s.line || 0;
      const nxt = E.find(x => x > cur + EPS), prv = [...E].reverse().find(x => x < cur - EPS);
      return { title: 'The ruler line', acts: [
        { id: 'right', ic: 'fwd', label: 'Move to the next part end', hint: 'Or drag the red handle', pri: true, dis: nxt == null, why: 'This is the end of the wall', run: () => { s.line = nxt; } },
        { id: 'left', ic: 'back', label: 'Move back a part end', hint: 'The ringed strips line up with the line', dis: prv == null, why: 'This is the start of the wall', run: () => { s.line = prv; } },
        { id: 'park', ic: 'none', label: 'Put the line away', hint: 'It waits at the start', dis: s.line == null, why: 'The line is put away', close: true, run: () => { s.line = null; } }] };
    },
    trayActs(ctx, ref) {
      const s = ctx.s, p = s.tray.find(x => x.id === ref.id); if (!p) return null; ctx.sel = { tp: p.id };
      return { title: `1 ${P1.ordinal(p.d)} in the tray`, acts: [
        { id: 'out', ic: 'minus', label: 'Take it out', hint: 'Or drag it out of the tray', pri: true, close: true, run: () => { s.tray = s.tray.filter(x => x !== p); delete s.col['t' + p.id]; } },
        { id: 'more', ic: 'plus', label: `Add another ${P1.ordinal(p.d)}`, hint: 'Pieces snap end to end', run: () => this.toTray(ctx, p.d) },
        W2.colAct(() => s.col['t' + p.id] || null, x => this.setCol(ctx, 't' + p.id, x), 'Pick any color for this piece')] };
    },
    groupActs(ctx, ref) {
      const s = ctx.s; ctx.sel = { parts: ref.parts };
      const items = ref.parts.map(k => k.split(':').map(Number)).map(([id, i]) => ({ r: s.rows.find(x => x.id === id), i })).filter(x => x.r);
      if (!items.length) return null;
      const by = r => items.filter(x => x.r === r).map(x => x.i), rs = [...new Set(items.map(x => x.r))];
      return { title: `${W2.plural(items.length, 'part')} circled`, acts: [
        { id: 'shade', ic: 'fill', label: 'Shade them', hint: 'The shaded amount is written beside each strip', pri: true, run: () => rs.forEach(r => this.shade(s, r, by(r), true)) },
        { id: 'clear', ic: 'none', label: 'Clear them', hint: 'Takes the shading off these parts', run: () => rs.forEach(r => this.shade(s, r, by(r), false)) },
        W2.colAct(() => s.col['p' + ref.parts[0].replace(':', '_')] || null, x => ref.parts.forEach(k => this.setCol(ctx, 'p' + k.replace(':', '_'), x)), 'Show these parts in one color', 'Color them'),
        { id: 'tray', ic: 'next', label: 'Put copies in the tray', hint: 'Pieces snap end to end from 0', run: () => { for (const x of items) if (this.toTray(ctx, x.r.d) === false) break; } }] };
    },
    tap(ctx, el, at) {
      TK.closePops(); const s = ctx.s;
      const q = el.closest && el.closest('[data-q]'); if (q) { const k = q.dataset.q; s.rev[k] = !ctx.shown(k); if (s.all && !s.rev[k]) s.all = false; ctx.draw(); return; }
      if (el.closest && el.closest('[data-rh]')) return ctx.bubble(at, () => this.rulerActs(ctx));
      const p = el.closest && el.closest('[data-part]');
      if (p) { const [id, i] = p.dataset.part.split(':').map(Number), ref = { id, i }; ctx.sel = { parts: [id + ':' + i] }; ctx.draw(); return ctx.bubble(at, () => this.partActs(ctx, ref)); }
      const rg = el.closest && el.closest('[data-rowg]');
      if (rg) { const ref = { id: +rg.dataset.rowg }; ctx.sel = { row: ref.id }; ctx.draw(); return ctx.bubble(at, () => this.rowActs(ctx, ref)); }
      const tp = el.closest && el.closest('[data-tp]');
      if (tp) { const ref = { id: +tp.dataset.tp }; ctx.sel = { tp: ref.id }; ctx.draw(); return ctx.bubble(at, () => this.trayActs(ctx, ref)); }
      if (el.closest && el.closest('svg')) return ctx.bubble(at, () => this.wallActs(ctx));
    },
    rowAtY(s, G, y) { let k = -1; G.ry.forEach((ry, i) => { if (y >= ry - GAP / 2 && y < ry + RH + GAP / 2) k = i; }); return k; },
    inTray: (s, G, p) => p[1] >= G.trayY - 30 && p[1] <= G.trayY + RH + 30 && p[0] >= X0 - 40,
    mount(ctx) {
      const { v } = ctx;
      W1.gestures(ctx, {
        grab: el => {
          if (el.closest && el.closest('[data-rh]')) return { t: 'ruler' };
          const p = el.closest && el.closest('[data-part]'); if (p) { const [id, i] = p.dataset.part.split(':').map(Number); return { t: 'part', id, i }; }
          const r = el.closest && el.closest('[data-rowg]'); if (r) return { t: 'row', id: +r.dataset.rowg };
          const tp = el.closest && el.closest('[data-tp]'); return tp ? { t: 'tp', id: +tp.dataset.tp } : null;
        },
        lift: (ref, on) => { if (ref.t === 'row') { const el = v.box.querySelector(`[data-rowg="${ref.id}"]`); if (el) el.classList.toggle('sel', on); } },
        over: (ref, p) => {
          const s = ctx.s, G = geo(s);
          if (ref.t === 'ruler') { const val = snap(s, clamp((p[0] - X0) / G.Lw, 0, s.W)); ref.v = val; const lx = X0 + val * G.Lw, g = v.box.querySelector('.fs-ruler'); if (g) { g.querySelector('.fs-rl').setAttribute('d', `M${lx} ${TOP - 22}V${G.ry[G.ry.length - 1] + RH + 8}`); g.querySelector('circle').setAttribute('cx', lx); g.querySelector('text').setAttribute('x', lx); } return null; }
          if (ref.t === 'part') return this.inTray(s, G, p) ? { text: 'Put it in the tray', go: true } : null;
          if (ref.t === 'row') { const k = this.rowAtY(s, G, p[1]); return k >= 0 && s.rows[k].id !== ref.id ? { text: 'Move the strip here', go: true } : null; }
          if (ref.t === 'tp') return this.inTray(s, G, p) ? null : { text: 'Take it out', go: true };
        },
        drop: (ref, p) => {
          const s = ctx.s, G = geo(s);
          if (ref.t === 'ruler') return ctx.act(() => { s.line = ref.v != null ? ref.v : snap(s, clamp((p[0] - X0) / G.Lw, 0, s.W)); });
          if (ref.t === 'part') { const r = s.rows.find(x => x.id === ref.id); if (r && this.inTray(s, G, p)) return ctx.act(() => this.toTray(ctx, r.d)); return ctx.draw(); }
          if (ref.t === 'row') { const k = this.rowAtY(s, G, p[1]), i = s.rows.findIndex(x => x.id === ref.id); if (k < 0 || k === i) return ctx.draw(); return ctx.act(() => { const [r] = s.rows.splice(i, 1); s.rows.splice(k, 0, r); }); }
          if (ref.t === 'tp') { if (this.inTray(s, G, p)) return ctx.draw(); return ctx.act(() => { s.tray = s.tray.filter(x => x.id !== ref.id); delete s.col['t' + ref.id]; }); }
        },
        ring: (ids, r, e) => { const ref = { parts: ids }; ctx.sel = { parts: ids }; ctx.draw(); ctx.bubble(pt(e), () => this.groupActs(ctx, ref)); },
        inside: rr => { const s = ctx.s, G = geo(s), out = [];
          s.rows.forEach((r, ri) => { const pw = G.Lw / r.d; for (let i = 0; i < r.d * s.W; i++) { const cx = X0 + (i + 0.5) * pw, cy = G.ry[ri] + RH / 2, inn = W1.inRect(rr, cx, cy);
            const el = v.box.querySelector(`[data-part="${r.id}:${i}"]`); if (el) el.classList.toggle('sel', inn); if (inn) out.push(r.id + ':' + i); } });
          return out; },
        good: ids => ids.length > 0,
        noRing: el => !!(el.closest && el.closest('[data-q]')),
      });
    },
    partC(ctx, ri, i) { const s = ctx.s, G = geo(s), r = s.rows[ri]; if (!r) return null; const pw = G.Lw / r.d; return P2S(ctx, X0 + (i + 0.5) * pw, G.ry[ri] + RH / 2); },
    help: [
      { demo: 'tap', say: 'Tap a part to shade it, or to cut every part of its strip in 2 (the same amount, more parts).', show: ctx => ({ tap: true, pts: [def.partC(ctx, Math.min(1, ctx.s.rows.length - 1), 0)] }) },
      { demo: 'jump', say: 'Drag the red handle across the wall. The strips that end at the line are ringed: those fractions are equal.', show: ctx => { const s = ctx.s, G = geo(s), a = P2S(ctx, X0 + (s.line || 0) * G.Lw, TOP - 46); return { pts: [a, P2S(ctx, X0 + G.Lw * 0.5 * s.W, TOP - 46)] }; } },
      { demo: 'drag', say: 'Drag a part down into the tray. Pieces snap end to end, so you can add them and see past 1 whole.', show: ctx => { const s = ctx.s, G = geo(s); return { pts: [def.partC(ctx, Math.min(1, s.rows.length - 1), 0), P2S(ctx, X0 + 40, G.trayY + RH / 2)] }; } },
      { demo: 'circle', say: 'Draw a ring around parts to shade them all at once.', show: ctx => { const s = ctx.s, G = geo(s), ri = Math.min(1, s.rows.length - 1); return { pts: ellipse(ctx, X0 + G.Lw * 0.3, G.ry[ri] + RH / 2, G.Lw * 0.3, RH * 0.7) }; } },
      { demo: 'tap', say: 'Tap the name of a strip (at the left) to shade it all, join parts or take it away. Drag the name to move the strip.', show: ctx => { const G = geo(ctx.s); return { tap: true, pts: [P2S(ctx, X0 / 2, G.ry[0] + RH / 2)] }; } },
      { demo: 'field', say: 'Tap a ? to show the shaded fraction or the equal fractions.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button') || def.partC(ctx, 0, 0)] }) },
    ],
    tips: ['Name the whole first: "This strip is 1 whole. How many fourths make 1 whole?"',
      '"Which is bigger, 1 third or 1 fourth?" Put one of each in the tray: more parts means smaller parts.',
      'Shade 3 fourths, then drag the ruler line to the end of the shading: "Which other strips end here?"',
      'Adding: drag 3 eighths and 2 eighths into the tray. "The pieces are still eighths: the bottom number stays 8."'],
    coach: [
      { at: ctx => { const p = def.partC(ctx, Math.min(1, ctx.s.rows.length - 1), 0); return p ? { left: p[0] - 40, top: p[1] - 40, right: p[0] + 40, bottom: p[1] + 40, width: 80, height: 80 } : null; }, say: 'Tap a part to shade it or cut it.', side: 'below' },
      { at: ctx => { const s = ctx.s, G = geo(s); return R2S(ctx, X0 + (s.line || 0) * G.Lw - 40, TOP - 86, 80, 80); }, say: 'Drag the red handle to find equal fractions.', side: 'below' },
      HELPBTN],
    geo, frac, aligned, sumOf,
  };
  // the wall grows to fit the shading, the line and the tray (Start again shrinks it back)
  const draw0 = def.draw; def.draw = function (ctx) { this.fixW(ctx.s); return draw0.call(this, ctx); };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    fractionstrips: ['🟦 Fraction wall', c => TK.open('fractionstrips', c)],
  });
})();
