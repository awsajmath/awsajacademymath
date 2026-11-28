/* Kit tool: areamodel (Area model / grid method; planned tool, batch A). Set-up keys (every shape the lessons use):
     multiply: { k: 'areamodel', a, b, split: "place" | [[parts of a], [parts of b]], units: true | false, showParts, write, answer }
     divide:   { k: 'areamodel', mode: 'divide', area, b, a: "?", answer }      (b = the known side; a = the missing side)
     fraction: { k: 'areamodel', mode: 'fraction', a: "1/2", b: "1/3" }       (mixed numbers "1 1/2" too)
   Multiply: the side that splits into more parts runs across (a on a tie), so "7 rows of 12" has 12 across; "place" splits by
   place value (34 -> 30 + 4, 2.5 -> 2 + 0.5). Unit squares (units mode) when units is true or a × b <= 225 with both sides
   up to 15; else a sketch roughly to scale (every part at least a thumb wide, marked "not to scale" when the minimum changed it).
   Divide: the area is built up in chunks of the known side (partial quotients); the "?" side is the sum of the chunks.
   Fraction: a unit square (two when a side is over 1), a shaded across, b shaded down, the overlap hatched; the product is
   written stacked. Gestures: tap a part -> bubble (show / type its product, colour); drag a red split handle = move the split
   (the total stays the same: distributive property); tap a side's number -> bubble (split by place value, split it yourself,
   do not split); divide: tap the "?" part -> take a chunk. Header: the two sides and the total (tap ? to show, tap a value to
   change it). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, PA = window.AwsajPA; if (!TK || !W1 || !PA) return;
  const { esc, clamp, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const { num, fin, round, nfmt, frac, fracStr, expr } = PA;
  const W = 1100, LX = 170, TY = 110, RW = 860, RHmax = 520;
  const sum = a => round(a.reduce((x, y) => x + y, 0), 6);
  // place-value parts: 7423 -> [7000, 400, 20, 3]; 2.5 -> [2, 0.5]
  function place(v) {
    const out = [], s = String(round(Math.abs(v), 6)), [ip, fp] = s.split('.');
    [...ip].forEach((d, i) => { if (+d) out.push(+d * 10 ** (ip.length - 1 - i)); });
    [...(fp || '')].forEach((d, i) => { if (+d) out.push(round(+d / 10 ** (i + 1), 6)); });
    return out.length ? out.slice(0, 5) : [v];
  }
  const okParts = (p, v) => Array.isArray(p) && p.length && p.every(x => fin(num(x)) && num(x) > 0) && Math.abs(sum(p.map(num)) - v) < 1e-6;
  function init(cfg) {
    const c = cfg || {}, mode = c.mode === 'divide' ? 'div' : c.mode === 'fraction' ? 'frac' : 'mul';
    if (mode === 'frac') {
      const fa = frac(c.a) || { n: 1, d: 2 }, fb = frac(c.b) || { n: 1, d: 3 };
      return { mode, fa, fb, rev: { fa: true, fb: true } };
    }
    if (mode === 'div') {
      let A = num(c.area), d = num(c.b);
      if (!(A > 0)) A = 91; if (!(d > 0) || !Number.isInteger(d)) d = 7;
      return { mode, A: Math.round(A), d, ch: [], ans: c.answer != null ? c.answer : null, rev: { A: true, d: true } };
    }
    let a = num(c.a), b = num(c.b); if (!(a > 0)) a = 23; if (!(b > 0)) b = 14;
    let pa = place(a), pb = place(b);
    if (Array.isArray(c.split)) { if (okParts(c.split[0], a)) pa = c.split[0].map(num); if (okParts(c.split[1], b)) pb = c.split[1].map(num); }
    const across = pb.length > pa.length ? 'b' : 'a';
    const s = { mode, a, b, across, xs: across === 'a' ? pa : pb, ys: across === 'a' ? pb : pa, units: false, write: !!c.write, ans: c.answer != null ? c.answer : null, rev: { a: true, b: true } };
    const X = sum(s.xs), Y = sum(s.ys), int = Number.isInteger(X) && Number.isInteger(Y);
    s.units = int && (c.units === true ? Math.max(X, Y) <= 30 : c.units === false ? false : X * Y <= 225 && Math.max(X, Y) <= 15);
    if (c.showParts) s.ys.forEach((y, i) => s.xs.forEach((x, j) => { s.rev['r' + i + '_' + j] = true; }));
    return s;
  }
  // multiply geometry: column widths, row heights (drawing units), cell size (units mode)
  function geo(s) {
    const X = sum(s.xs), Y = sum(s.ys);
    if (s.units) { const cell = Math.min(RW / X, RHmax / Y, 90); return { X, Y, cell, w: X * cell, h: Y * cell, ws: s.xs.map(x => x * cell), hs: s.ys.map(y => y * cell), ns: false }; }
    const w = RW, h = clamp(RW * Y / X, 220, RHmax), ws = W1.fitW(s.xs, w, 118), hs = W1.fitW(s.ys, h, 96);
    const ns = ws.some((v, i) => Math.abs(v - s.xs[i] / X * w) > 3) || hs.some((v, i) => Math.abs(v - s.ys[i] / Y * h) > 3) || Math.abs(h - RW * Y / X) > 3;
    return { X, Y, cell: 0, w, h, ws, hs, ns };
  }
  const cum = a => a.reduce((o, v) => (o.push(o[o.length - 1] + v), o), [0]);
  const tone = v => v >= 100 ? 'r0' : v >= 10 ? 'r1' : 'r2';
  // divide: the chunks so far and what is left
  const divLeft = s => round(s.A - s.d * sum(s.ch), 6);
  const quo = s => { const q = Math.floor(s.A / s.d + 1e-9), r = round(s.A - q * s.d, 6); return { q, r }; };
  const divAns = s => s.ans != null ? String(s.ans) : (() => { const { q, r } = quo(s); return r ? `${q} r ${nfmt(r)}` : String(q); })();
  // fraction mode: the product in lowest terms (stacked on screen)
  const fprod = s => fracStr(s.fa.n * s.fb.n, s.fa.d * s.fb.d, true);
  const fstr = f => fracStr(f.n, f.d);

  const def = {
    key: 'areamodel', title: 'Area model', icon: '▦', place: 'split', kit: 'Cells', headH: 0, winId: 'p-areamodel',
    winW: (ctx, AW) => Math.min(AW * 0.62, 1100),
    init,
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; if (s.mode === 'div') s.ch = s.ch || []; },
    read(ctx) {
      const s = ctx.s;
      if (s.mode === 'frac') return [{ k: 'fa', label: 'Across', val: fstr(s.fa), html: PA.fhtml(fstr(s.fa)) }, { k: 'fb', label: 'Down', val: fstr(s.fb), html: PA.fhtml(fstr(s.fb)) }, { k: 'p', label: 'Overlap', val: fprod(s), html: PA.fhtml(fprod(s)), big: true }];
      if (s.mode === 'div') return [{ k: 'A', label: 'Area', val: nfmt(s.A) }, { k: 'd', label: 'Side', val: nfmt(s.d) }, { k: 'q', label: 'Missing side', val: divAns(s), big: true }];
      const tot = s.ans != null && Math.abs(num(s.ans) - s.a * s.b) < 1e-6 ? s.ans : round(s.a * s.b, 6);
      return [{ k: 'a', label: s.across === 'a' ? 'Across' : 'Down', val: nfmt(s.a) }, { k: 'b', label: s.across === 'b' ? 'Across' : 'Down', val: nfmt(s.b) }, { k: 'p', label: `${nfmt(s.a)} × ${nfmt(s.b)}`, val: nfmt(num(tot)), big: true }];
    },
    edit: {
      a: ctx => def.sideEd(ctx, 'a'), b: ctx => def.sideEd(ctx, 'b'),
      A: ctx => ({ title: 'The area (up to 99,999)', value: ctx.s.A, ok: v => { if (!(v > 0 && v < 1e5 && Number.isInteger(v))) return false; ctx.s.A = v; ctx.s.ch = []; ctx.s.ans = null; } }),
      d: ctx => ({ title: 'The side you know (1 to 99)', value: ctx.s.d, ok: v => { if (!(v >= 1 && v <= 99 && Number.isInteger(v))) return false; ctx.s.d = v; ctx.s.ch = []; ctx.s.ans = null; } }),
      fa: ctx => { def.pickFrac(ctx, 'fa'); return null; }, fb: ctx => { def.pickFrac(ctx, 'fb'); return null; },
    },
    sideEd(ctx, k) {
      const s = ctx.s;
      return { title: `Type the ${k === s.across ? 'across' : 'down'} side (up to 9,999)`, value: s[k], dot: true, bad: 'Up to 9,999 and 2 decimal places',
        ok: v => { if (!(v > 0 && v < 1e4) || PA.places(v) > 2) return false; s[k] = v; const p = place(v); if (k === s.across) s.xs = p; else s.ys = p; s.ans = null; s.units = s.units && Number.isInteger(v) && Math.max(sum(s.xs), sum(s.ys)) <= 30; s.rev = { a: true, b: true }; s.all = false; } };
    },
    pickFrac(ctx, k) {
      const b = ctx.v.vals.querySelector(`[data-k="${k}"]`) || ctx.v.box;
      PA.fracPick(ctx, b, k === 'fa' ? 'The fraction across' : 'The fraction down', fstr(ctx.s[k]), PA.FRACS, v => ctx.act(() => { ctx.s[k] = frac(v); ctx.s.rev.p = false; ctx.s.all = false; }));
    },
    settings: {
      mode: ctx => ({ title: 'Which area model?', value: ctx.s.mode, choice: [['mul', 'Multiply'], ['div', 'Divide'], ['frac', 'Fractions']], ok: v => { if (v === ctx.s.mode) return; const n = init(v === 'div' ? { mode: 'divide' } : v === 'frac' ? { mode: 'fraction' } : {}); Object.keys(ctx.s).forEach(x => { if (!['ink'].includes(x)) delete ctx.s[x]; }); Object.assign(ctx.s, n, { col: {}, all: false }); } }),
      _pa: ctx => PA.edit(ctx),
    },
    extras(ctx) { const l = { mul: 'Multiply', div: 'Divide', frac: 'Fractions' }[ctx.s.mode]; return `<span class="wy-set small">Model <button type="button" data-f="mode" aria-label="Which area model: ${l}">${l}</button></span>`; },
    summary(ctx) {
      const s = ctx.s;
      if (s.mode === 'frac') return { mode: 'fraction', a: fstr(s.fa), b: fstr(s.fb), product: fprod(s), coloured: Object.keys(s.col).length, ink: s.ink.length };
      if (s.mode === 'div') return { mode: 'divide', area: s.A, side: s.d, chunks: s.ch.slice(), left: divLeft(s), answer: divAns(s), coloured: Object.keys(s.col).length, ink: s.ink.length };
      return { mode: 'multiply', a: s.a, b: s.b, across: s.xs.slice(), down: s.ys.slice(), units: s.units, parts: s.ys.map(y => s.xs.map(x => round(x * y, 6))), shown: Object.keys(s.rev).filter(k => /^r/.test(k) && s.rev[k]).length, total: round(s.a * s.b, 6), coloured: Object.keys(s.col).length, ink: s.ink.length };
    },
    draw(ctx) { const s = ctx.s; if (s.mode === 'frac') return def.drawFrac(ctx); if (s.mode === 'div') return def.drawDiv(ctx); return def.drawMul(ctx); },
    drawMul(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {}, G = geo(s), cx = cum(G.ws), cy = cum(G.hs);
      let g = '';
      s.ys.forEach((y, i) => s.xs.forEach((x, j) => {
        const id = 'r' + i + '_' + j, p = round(x * y, 6), on = ctx.shown(id), c = s.col[id], rx = LX + cx[j], ry = TY + cy[i], rw = G.ws[j], rh = G.hs[i];
        g += `<g data-reg="${i}_${j}"><rect class="pa-reg ${tone(p)}${on ? '' : ' blank'}${sel.k === id ? ' hi' : ''}" x="${rx}" y="${ry}" width="${rw}" height="${rh}"${c ? ` style="fill:${c}"` : ''}/>`;
        if (s.units) { for (let a = 1; a < x; a++) g += `<line class="pa-unitsq" x1="${rx + a * G.cell}" x2="${rx + a * G.cell}" y1="${ry}" y2="${ry + rh}"/>`; for (let b = 1; b < y; b++) g += `<line class="pa-unitsq" x1="${rx}" x2="${rx + rw}" y1="${ry + b * G.cell}" y2="${ry + b * G.cell}"/>`; }
        const lab = `${nfmt(y)} × ${nfmt(x)}`, big = Math.min(rh * 0.36, 44), fs = W1.fitSize(lab, rw - 8, Math.min(30, rh * 0.3));
        if (on) g += `<rect class="pa-pv" x="${rx + rw / 2 - Math.min(rw - 12, nfmt(p).length * big * 0.6 + 24) / 2}" y="${ry + rh / 2 - big * 0.62 + (rh > 110 ? 14 : 0)}" width="${Math.min(rw - 12, nfmt(p).length * big * 0.6 + 24)}" height="${big * 1.24}" rx="10" pointer-events="none"/>` + PA.label(rx + rw / 2, ry + rh / 2 + (rh > 110 ? 14 : 0), nfmt(p), W1.fitSize(nfmt(p), rw - 20, big), 'pa-pt');
        if (!on || rh > 110) g += PA.label(rx + rw / 2, on ? ry + Math.min(28, rh * 0.22) : ry + rh / 2, lab, Math.max(fs, 18), 'pa-side');
        g += '</g>';
      }));
      // split lines and their handles (drag to move a split)
      for (let j = 1; j < s.xs.length; j++) { const x = LX + cx[j]; g += `<line class="pa-split" x1="${x}" x2="${x}" y1="${TY - 6}" y2="${TY + G.h + 6}"/><g data-grip="x${j}"><circle class="pa-griphit" cx="${x}" cy="${TY + G.h + 30}" r="34"/><circle class="pa-grip" cx="${x}" cy="${TY + G.h + 30}" r="17"/></g>`; }
      for (let i = 1; i < s.ys.length; i++) { const y = TY + cy[i]; g += `<line class="pa-split" x1="${LX - 6}" x2="${LX + G.w + 6}" y1="${y}" y2="${y}"/><g data-grip="y${i}"><circle class="pa-griphit" cx="${LX + G.w + 32}" cy="${y}" r="34"/><circle class="pa-grip" cx="${LX + G.w + 32}" cy="${y}" r="17"/></g>`; }
      // side numbers outside the rectangle
      s.xs.forEach((x, j) => { g += `<g data-side="x${j}"><rect class="pa-hit${sel.k === 'sx' + j ? ' hi' : ''}" x="${LX + cx[j] + 2}" y="${TY - 82}" width="${G.ws[j] - 4}" height="74" rx="10"/>` + PA.label(LX + cx[j] + G.ws[j] / 2, TY - 42, nfmt(x), W1.fitSize(nfmt(x), G.ws[j] - 8, 40), 'pa-side') + '</g>'; });
      s.ys.forEach((y, i) => { g += `<g data-side="y${i}"><rect class="pa-hit${sel.k === 'sy' + i ? ' hi' : ''}" x="${LX - 160}" y="${TY + cy[i] + 2}" width="148" height="${G.hs[i] - 4}" rx="10"/>` + PA.label(LX - 82, TY + cy[i] + G.hs[i] / 2, nfmt(y), W1.fitSize(nfmt(y), 140, 40), 'pa-side') + '</g>'; });
      let y0 = TY + G.h + 74;
      if (G.ns) { g += `<text x="${LX + G.w}" y="${y0 - 8}" font-size="22" text-anchor="end" class="pa-ns">not to scale</text>`; }
      // "add the parts": once the total is shown or every part is
      const ps = []; s.ys.forEach((y, i) => s.xs.forEach((x, j) => ps.push([round(x * y, 6), ctx.shown('r' + i + '_' + j)])));
      if (ps.length > 1 && (ctx.shown('p') || ps.every(p => p[1]))) {
        const toks = []; ps.forEach((p, i) => { if (i) toks.push('+'); toks.push(p[1] ? nfmt(p[0]) : { t: '?', q: true }); });
        toks.push('='); toks.push(ctx.shown('p') ? nfmt(round(s.a * s.b, 6)) : { t: '?', q: true });
        const e = expr(W / 2, y0 + 36, toks, ps.length > 6 ? 30 : 38); g += `<g data-sum="1" pointer-events="none">${e.svg}</g>`; y0 += 80;
      }
      const H = Math.max(y0 + 10, TY + G.h + 90);
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Area model ${esc(nfmt(s.a))} times ${esc(nfmt(s.b))}">${g}</svg>`;
      size(ctx, W, H);
    },
    drawDiv(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {}, left = divLeft(s), h = 300;
      const vals = s.ch.slice(), restQ = left / s.d; if (left > 1e-9) vals.push(restQ);
      const ws = W1.fitW(vals.length ? vals : [1], RW, 150), cx = cum(ws);
      let g = '';
      s.ch.forEach((q, j) => {
        const id = 'c' + j, c = s.col[id], rx = LX + cx[j], on = ctx.shown('ca' + j) || s.all;
        g += `<g data-chunk="${j}"><rect class="pa-reg ${tone(q * s.d)}${sel.k === id ? ' hi' : ''}" x="${rx}" y="${TY}" width="${ws[j]}" height="${h}"${c ? ` style="fill:${c}"` : ''}/>` +
          PA.label(rx + ws[j] / 2, TY + h / 2 - 26, `${nfmt(s.d)} × ${nfmt(q)}`, W1.fitSize(`${s.d} × ${q}`, ws[j] - 10, 30), 'pa-side') +
          PA.label(rx + ws[j] / 2, TY + h / 2 + 26, on ? nfmt(q * s.d) : '?', W1.fitSize(nfmt(q * s.d), ws[j] - 12, 42), on ? 'pa-pt' : 'qtxt') + '</g>';
        g += `<g data-side="c${j}">` + PA.label(rx + ws[j] / 2, TY - 42, nfmt(q), W1.fitSize(nfmt(q), ws[j] - 8, 40), 'pa-side') + '</g>';
      });
      if (left > 1e-9) {
        const j = s.ch.length, rx = LX + cx[j], c = s.col.rest, more = left >= s.d;
        g += `<g data-rest="1"><rect class="pa-rem${sel.k === 'rest' ? ' hi' : ''}" x="${rx}" y="${TY}" width="${ws[j]}" height="${h}"${c ? ` style="fill:${c}"` : ''}/>` +
          PA.label(rx + ws[j] / 2, TY + h / 2 - 24, more ? 'left' : 'remainder', W1.fitSize('remainder', ws[j] - 12, 28), 't-muted') +
          PA.label(rx + ws[j] / 2, TY + h / 2 + 24, nfmt(left), W1.fitSize(nfmt(left), ws[j] - 12, 42), 'pa-pt') + '</g>';
        g += PA.label(rx + ws[j] / 2, TY - 42, more ? '?' : '', 40, 'qtxt');
      }
      g += `<g data-side="d">` + PA.label(LX - 82, TY + h / 2, nfmt(s.d), 44, 'pa-side') + '</g>';
      let y0 = TY + h + 30;
      if (s.ch.length) {
        const toks = [nfmt(s.A), '÷', nfmt(s.d), '='], qs = s.ch.map(nfmt);
        qs.forEach((q, i) => { if (i) toks.push('+'); toks.push(q); });
        const done = left < s.d - 1e-9;
        if (done && s.ch.length > 1) { toks.push('='); toks.push(nfmt(sum(s.ch))); }
        if (done && left > 1e-9) { toks.push('r'); toks.push(nfmt(left)); }
        g += `<g pointer-events="none">${expr(W / 2, y0 + 34, toks, 36).svg}</g>`; y0 += 74;
      } else g += `<text x="${W / 2}" y="${y0 + 30}" font-size="24" text-anchor="middle" class="pa-empty" pointer-events="none">Tap the part that is left to take a chunk of ${esc(nfmt(s.d))}s</text>`, y0 += 60;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${y0 + 10}" xmlns="${NS}" role="img" aria-label="Area model: ${esc(nfmt(s.A))} divided by ${esc(nfmt(s.d))}">${g}</svg>`;
      size(ctx, W, y0 + 10);
    },
    drawFrac(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {}, A = s.fa.n / s.fa.d, B = s.fb.n / s.fb.d, cols = Math.max(1, Math.ceil(A - 1e-9)), rows = Math.max(1, Math.ceil(B - 1e-9));
      const U = Math.min(RW / cols, 440 / rows), w = cols * U, h = rows * U, x0 = LX + (RW - w) / 2;
      let g = `<defs><pattern id="paHatch" width="18" height="18" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="18" height="18" class="pa-fb" style="fill-opacity:0"/><line class="pa-hatch" x1="0" y1="0" x2="0" y2="18"/></pattern></defs>`;
      g += `<rect class="pa-reg r3" x="${x0}" y="${TY}" width="${w}" height="${h}" pointer-events="none"/>`;
      const ca = s.col.fa, cb = s.col.fb, co = s.col.fo;
      g += `<g data-fp="fa"><rect class="pa-fa" x="${x0}" y="${TY}" width="${A * U}" height="${h}"${ca ? ` style="fill:${ca};fill-opacity:.45"` : ''}/><rect class="pa-hit${sel.k === 'fa' ? ' hi' : ''}" x="${x0}" y="${TY - 90}" width="${A * U}" height="82"/></g>`;
      g += `<g data-fp="fb"><rect class="pa-fb" x="${x0}" y="${TY}" width="${w}" height="${B * U}"${cb ? ` style="fill:${cb};fill-opacity:.45"` : ''}/><rect class="pa-hit${sel.k === 'fb' ? ' hi' : ''}" x="${x0 - 160}" y="${TY}" width="150" height="${B * U}"/></g>`;
      // the small parts' lines, then the unit squares' edges
      for (let c = 0; c < cols; c++) for (let i = 1; i < s.fa.d; i++) { const x = x0 + (c + i / s.fa.d) * U; g += `<line class="pa-unitsq" x1="${x}" x2="${x}" y1="${TY}" y2="${TY + h}"/>`; }
      for (let r = 0; r < rows; r++) for (let i = 1; i < s.fb.d; i++) { const y = TY + (r + i / s.fb.d) * U; g += `<line class="pa-unitsq" x1="${x0}" x2="${x0 + w}" y1="${y}" y2="${y}"/>`; }
      for (let c = 0; c <= cols; c++) g += `<line class="nl-line" pointer-events="none" x1="${x0 + c * U}" x2="${x0 + c * U}" y1="${TY}" y2="${TY + h}"/>`;
      for (let r = 0; r <= rows; r++) g += `<line class="nl-line" pointer-events="none" x1="${x0}" x2="${x0 + w}" y1="${TY + r * U}" y2="${TY + r * U}"/>`;
      g += `<g data-fp="fo"><rect class="pa-fo${sel.k === 'fo' ? ' hi' : ''}" x="${x0}" y="${TY}" width="${A * U}" height="${B * U}"${co ? ` style="stroke:${co}"` : ''}/></g>`;
      // side lengths outside, stacked
      g += `<g pointer-events="none">${expr(x0 + A * U / 2, TY - 46, [fstr(s.fa)], 44).svg}${expr(x0 - 80, TY + B * U / 2, [fstr(s.fb)], 44).svg}</g>`;
      const toks = [fstr(s.fa), '×', fstr(s.fb), '=', ctx.shown('p') ? fprod(s) : { t: '?', q: true }];
      g += `<g pointer-events="none">${expr(W / 2, TY + h + 70, toks, 44).svg}</g>`;
      const H = TY + h + 130;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Area model for fractions">${g}</svg>`;
      size(ctx, W, H);
    },
    parts: '[data-reg], [data-side], [data-grip], [data-chunk], [data-rest], [data-fp]',
    part(ctx, el) {
      const c = el.closest && el.closest('.wyt [data-reg], .wyt [data-chunk], .wyt [data-rest], .wyt [data-fp]'); if (!c) return null;
      return c.dataset.reg ? 'r' + c.dataset.reg : c.dataset.chunk ? 'c' + c.dataset.chunk : c.dataset.rest ? 'rest' : c.dataset.fp;
    },
    partLabel(ctx, el) {
      const s = ctx.s, d = el.dataset;
      if (d.reg) { const [i, j] = d.reg.split('_').map(Number); return `${nfmt(s.ys[i])} times ${nfmt(s.xs[j])}`; }
      if (d.side) return 'Side ' + (d.side === 'd' ? nfmt(s.d) : d.side[0] === 'x' ? nfmt(s.xs[+d.side.slice(1)]) : d.side[0] === 'y' ? nfmt(s.ys[+d.side.slice(1)]) : nfmt(s.ch[+d.side.slice(1)]));
      if (d.grip) return 'Split handle: drag it'; if (d.chunk) return 'Chunk ' + (+d.chunk + 1); if (d.rest) return 'The part that is left';
      return { fa: 'Across fraction', fb: 'Down fraction', fo: 'The overlap' }[d.fp] || 'Part';
    },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol: (ctx, id, c) => { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    regBub(ctx, i, j) {
      const s = ctx.s, id = 'r' + i + '_' + j, x = s.xs[j], y = s.ys[i], p = round(x * y, 6), on = ctx.shown(id);
      const type = { id: 'type', ic: 'pencil', label: 'Type the product', hint: `What is ${nfmt(y)} × ${nfmt(x)}?`, pri: s.write && !on, close: true, run: () => { setTimeout(() => def.typeProd(ctx, i, j), 0); return false; } };
      return { title: `${nfmt(y)} × ${nfmt(x)}` + (on ? ' = ' + nfmt(p) : ''), acts: [
        on ? { id: 'hide', ic: 'eyeoff', label: 'Hide the product (?)', hint: 'Ask the class first', run: () => { s.rev[id] = false; s.all = false; } }
          : { id: 'show', ic: 'eye', label: 'Show the product', hint: 'Or type it to check', pri: !s.write, run: () => { s.rev[id] = true; } },
        type,
        { id: 'all', ic: 'eye', label: 'Show every product', hint: 'Then add the parts', dis: s.ys.every((_, a) => s.xs.every((_, b) => ctx.shown('r' + a + '_' + b))), why: 'They all show already', run: () => { s.ys.forEach((_, a) => s.xs.forEach((_, b) => { s.rev['r' + a + '_' + b] = true; })); } },
        PA.colAct(() => s.col[id] || null, c => def.setCol(ctx, id, c), 'Colour this part')] };
    },
    typeProd(ctx, i, j) {
      const s = ctx.s, x = s.xs[j], y = s.ys[i], p = round(x * y, 6);
      PA.ask(ctx, { title: `${nfmt(y)} × ${nfmt(x)} = ?`, value: '', dot: !Number.isInteger(p), ok: n => { if (Math.abs(n - p) > 1e-6) return `Check ${nfmt(y)} × ${nfmt(x)}`; s.rev['r' + i + '_' + j] = true; setTimeout(() => ctx.toast(`Yes: ${nfmt(y)} × ${nfmt(x)} = ${nfmt(p)}`), 0); } });
    },
    sideBub(ctx, key) {
      const s = ctx.s, ax = key[0] === 'x', arr = ax ? s.xs : s.ys, k = ax ? s.across : (s.across === 'a' ? 'b' : 'a'), v = s[k];
      const set = p => { if (ax) s.xs = p; else s.ys = p; s.rev = { a: true, b: true }; s.all = false; };
      const pv = place(v);
      return { title: `Side ${nfmt(v)}: ${arr.map(nfmt).join(' + ')}`, acts: [
        { id: 'place', ic: 'split', label: 'Split by place value', hint: pv.map(nfmt).join(' + '), pri: true, dis: JSON.stringify(pv) === JSON.stringify(arr), why: 'It is split by place value already', run: () => set(pv) },
        { id: 'mine', ic: 'pencil', label: 'Split it yourself', hint: 'Type the two parts', close: true, run: () => { setTimeout(() => def.mySplit(ctx, ax, v, set), 0); return false; } },
        { id: 'one', ic: 'none', label: 'Do not split this side', hint: 'One part only', dis: arr.length === 1, why: 'It is one part already', run: () => set([v]) }] };
    },
    mySplit(ctx, ax, v, set) {
      let first = null;
      PA.ask(ctx, { title: `Split ${nfmt(v)}: type the first part`, value: '', dot: !Number.isInteger(v), ok: n => {
        if (!(n > 0 && n < v)) return `Pick a part smaller than ${nfmt(v)}`;
        first = n; setTimeout(() => PA.ask(ctx, { title: `${nfmt(v)} = ${nfmt(first)} + ?`, value: '', dot: !Number.isInteger(v), ok: m => {
          if (Math.abs(first + m - v) > 1e-6) return `${nfmt(first)} + ${nfmt(m)} is ${nfmt(round(first + m, 6))}, not ${nfmt(v)}`;
          set([first, m]);
        } }), 0);
        return 'Now type the other part';
      } });
    },
    // divide: take a chunk of q lots of d (refused when it is more than is left)
    chunk(s, q) { const left = divLeft(s); if (!(q > 0) || !Number.isInteger(q) || q * s.d > left + 1e-9 || s.ch.length >= 6) return false; s.ch.push(q); },
    bigChunk(s) { const left = divLeft(s), q = Math.floor(left / s.d + 1e-9); if (q < 1) return 0; const p = 10 ** Math.floor(Math.log10(q)); return Math.floor(q / p) * p; },
    restBub(ctx) {
      const s = ctx.s, left = divLeft(s), can = left >= s.d - 1e-9, big = def.bigChunk(s);
      return { title: `${nfmt(left)} left`, acts: [
        { id: 'chunk', ic: 'pencil', label: `Take a chunk of ${nfmt(s.d)}s`, hint: `How many ${nfmt(s.d)}s?`, pri: true, dis: !can || s.ch.length >= 6, why: can ? 'Up to 6 chunks' : `Less than ${nfmt(s.d)} is left: the remainder`, close: true, run: () => { setTimeout(() => def.askChunk(ctx), 0); return false; } },
        { id: 'big', ic: 'plus', label: `Take ${nfmt(big)} × ${nfmt(s.d)}`, hint: 'The biggest easy chunk', dis: !big || s.ch.length >= 6, why: can ? 'Up to 6 chunks' : `Less than ${nfmt(s.d)} is left`, run: () => def.chunk(s, big) },
        PA.colAct(() => s.col.rest || null, c => def.setCol(ctx, 'rest', c), 'Colour what is left')] };
    },
    askChunk(ctx) {
      const s = ctx.s, left = divLeft(s);
      PA.ask(ctx, { title: `How many ${nfmt(s.d)}s? (${nfmt(left)} left)`, value: '', ok: q => { if (!(q > 0) || !Number.isInteger(q)) return 'Type a whole number'; if (q * s.d > left + 1e-9) return `${nfmt(s.d)} × ${nfmt(q)} is ${nfmt(q * s.d)}: more than ${nfmt(left)}`; def.chunk(s, q); } });
    },
    chunkBub(ctx, j) {
      const s = ctx.s, q = s.ch[j], id = 'c' + j, on = ctx.shown('ca' + j);
      return { title: `${nfmt(s.d)} × ${nfmt(q)}`, acts: [
        on ? { id: 'hide', ic: 'eyeoff', label: 'Hide its area', hint: 'Ask the class first', run: () => { s.rev['ca' + j] = false; s.all = false; } } : { id: 'show', ic: 'eye', label: 'Show its area', hint: `${nfmt(s.d)} × ${nfmt(q)}`, pri: true, run: () => { s.rev['ca' + j] = true; } },
        { id: 'del', ic: 'trash', label: 'Give this chunk back', hint: 'It goes back to what is left', close: true, run: () => { s.ch.splice(j, 1); const c = {}; Object.keys(s.col).forEach(k => { const m = k.match(/^c(\d+)$/); if (!m) c[k] = s.col[k]; else if (+m[1] < j) c[k] = s.col[k]; else if (+m[1] > j) c['c' + (+m[1] - 1)] = s.col[k]; }); s.col = c; } },
        PA.colAct(() => s.col[id] || null, c => def.setCol(ctx, id, c), 'Colour this chunk')] };
    },
    fracBub(ctx, k) {
      const s = ctx.s;
      if (k === 'fo') return { title: 'The overlap', acts: [
        ctx.shown('p') ? { id: 'hide', ic: 'eyeoff', label: 'Hide its size (?)', hint: 'Ask the class first', run: () => { s.rev.p = false; s.all = false; } } : { id: 'show', ic: 'eye', label: 'Show its size', hint: 'Or tap ? at the top', pri: true, run: () => { s.rev.p = true; } },
        { id: 'count', ic: 'eye', label: 'Count the small parts', hint: 'How many in one whole square?', run: () => { setTimeout(() => ctx.toast(`${s.fa.n * s.fb.n} small parts are shaded twice. One whole square has ${s.fa.d * s.fb.d}.`), 0); return false; } },
        PA.colAct(() => s.col.fo || null, c => def.setCol(ctx, 'fo', c), 'Colour the overlap')] };
      return { title: k === 'fa' ? 'Across: ' + fstr(s.fa).replace('/', ' over ') : 'Down: ' + fstr(s.fb).replace('/', ' over '), acts: [
        { id: 'chg', ic: 'pencil', label: 'Change this fraction', hint: 'Or tap it at the top', pri: true, close: true, run: () => { setTimeout(() => def.pickFrac(ctx, k), 0); return false; } },
        PA.colAct(() => s.col[k] || null, c => def.setCol(ctx, k, c), 'Colour this shading')] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const s = ctx.s, d = el.closest && el.closest('[data-reg], [data-side], [data-chunk], [data-rest], [data-fp], [data-grip]'); if (!d) return;
      const ds = d.dataset;
      if (ds.grip) return ctx.toast('Drag the red handle to move the split');
      if (ds.reg) { const [i, j] = ds.reg.split('_').map(Number); ctx.sel = { k: 'r' + ds.reg }; ctx.draw(); return ctx.bubble(at, () => def.regBub(ctx, i, j)); }
      if (ds.side) {
        if (s.mode === 'div') { if (ds.side === 'd') return ctx.v.vals.querySelector('[data-k="d"]').click(); const j = +ds.side.slice(1); ctx.sel = { k: 'c' + j }; ctx.draw(); return ctx.bubble(at, () => def.chunkBub(ctx, j)); }
        ctx.sel = { k: 's' + ds.side }; ctx.draw(); return ctx.bubble(at, () => def.sideBub(ctx, ds.side));
      }
      if (ds.chunk) { const j = +ds.chunk; ctx.sel = { k: 'c' + j }; ctx.draw(); return ctx.bubble(at, () => def.chunkBub(ctx, j)); }
      if (ds.rest) { ctx.sel = { k: 'rest' }; ctx.draw(); return ctx.bubble(at, () => def.restBub(ctx)); }
      if (ds.fp) { ctx.sel = { k: ds.fp }; ctx.draw(); return ctx.bubble(at, () => def.fracBub(ctx, ds.fp)); }
    },
    answer(ctx, on) {
      const s = ctx.s; if (s.mode !== 'div') return;
      if (on) { s.eyeCh = s.ch.slice(); s.ch = []; const { q } = quo(s); place(q).forEach(p => def.chunk(s, p)); }
      else if (s.eyeCh) { s.ch = s.eyeCh; delete s.eyeCh; }
    },
    mount(ctx) {
      // drag a split handle: the two parts beside it change, the side (and the total area) stays the same
      PA.drag(ctx, '[data-grip]', {
        start: el => { const s = ctx.s; if (s.mode !== 'mul') return null; const ax = el.dataset.grip[0] === 'x', j = +el.dataset.grip.slice(1); return { ax, j, saved: false }; },
        move: (st, p) => {
          const s = ctx.s, G = geo(s), arr = st.ax ? s.xs : s.ys, tot = sum(arr), before = sum(arr.slice(0, st.j - 1)), pair = arr[st.j - 1] + arr[st.j];
          const frac0 = st.ax ? (p[0] - LX) / G.w : (p[1] - TY) / G.h, stepV = s.units ? 1 : Math.max(Number.isInteger(tot) ? 1 : 0.1, 10 ** (Math.floor(Math.log10(tot)) - 1));
          const at = round(clamp(Math.round((frac0 * tot - before) / stepV) * stepV, stepV, pair - stepV), 6); if (!(at > 0) || Math.abs(at - arr[st.j - 1]) < 1e-9) return;
          if (!st.saved) { ctx.save(); st.saved = true; }
          arr[st.j - 1] = at; arr[st.j] = round(pair - at, 6); ctx.draw();
          ctx.toast(`${nfmt(tot)} = ${arr.map(nfmt).join(' + ')}`);
        },
        end: () => ctx.draw(),
      });
      W1.gestures(ctx, { noRing: () => true });
    },
    regC(ctx, i, j) { const s = ctx.s; if (s.mode !== 'mul') return null; const G = geo(s), cx = cum(G.ws), cy = cum(G.hs); i = clamp(i, 0, s.ys.length - 1); j = clamp(j, 0, s.xs.length - 1); return P2S(ctx, LX + cx[j] + G.ws[j] / 2, TY + cy[i] + G.hs[i] / 2); },
    gripC(ctx) { const g = (ctx.win || ctx.root).querySelector('[data-grip] .pa-grip'); if (!g) return null; const r = g.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; },
    mainC(ctx) { const s = ctx.s, el = (ctx.win || ctx.root).querySelector(s.mode === 'mul' ? '[data-reg]' : s.mode === 'div' ? '[data-rest], [data-chunk]' : '[data-fp="fo"]'); if (!el) return elC(ctx, '.wy-f button'); const r = el.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; },
    help: [
      { demo: 'tap', say: 'Tap a part of the rectangle. A bubble shows what you can do.', show: ctx => ({ tap: true, pts: [def.mainC(ctx)] }) },
      { demo: 'tap', say: 'Tap Show the product, or Type the product to check your answer.', show: ctx => ({ tap: true, pts: [def.mainC(ctx)] }) },
      { demo: 'drag', say: 'Drag a red handle to move a split. The whole area stays the same.', show: ctx => { const a = def.gripC(ctx) || def.mainC(ctx); return { pts: [a, [a[0] + 50, a[1]], [a[0] + 90, a[1]]] }; } },
      { demo: 'tap', say: 'Tap a side number to split it by place value or your own way.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-side]') || def.mainC(ctx)] }) },
      { demo: 'field', say: 'Tap the ? at the top to see the total. Tap a side to change it.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="p"]') || elC(ctx, '.wy-f [data-k="q"]') || elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Name the sides first: "This side is 34: 30 and 4." Then find one part at a time: 30 × 20 is 6 hundreds.',
      'All four parts: point at each box before adding, so no cross part (30 × 3, 4 × 20) is missed.',
      'Drag a split on a small array (7 × 12: 10 + 2, then 6 + 6): the total never changes. That is the distributive property.',
      'Divide: take a big easy chunk first (10 lots), then what is left. The chunks add up to the missing side.',
      'Fractions: the overlap is smaller than both shadings. Multiplying by a fraction less than 1 makes it smaller.'],
    coach: [
      { at: ctx => { const el = (ctx.win || ctx.root).querySelector('[data-reg] rect, [data-rest] rect, [data-chunk] rect, [data-fp="fo"] rect'); return el ? el.getBoundingClientRect() : null; }, say: 'Tap a part to see or type its product.', side: 'right' },
      { at: ctx => { const el = (ctx.win || ctx.root).querySelector('[data-grip] .pa-griphit, [data-side] rect'); return el ? el.getBoundingClientRect() : null; }, say: 'Drag a red handle to move the split, or tap a side number.', side: 'below' },
      HELPBTN],
    pvParts: place, init, geo,
  };
  TK.define(def);
})();
