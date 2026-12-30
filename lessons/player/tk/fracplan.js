/* Shared code of the fraction tools (not a tool): the Show me steps, TK.FracShow. Loaded before its users (tools.js). */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK || TK.FracShow) return;
  const { esc, clamp, NS, size, fracHTML } = TK.util, FS = TK.FS;
  /* ================================================================ the shared Show me of the fraction tools (Tim, 22 Dec:
     a Best tool works through its problem step by step). One planner and one picture for fractionbar, fractionstrips,
     decimalgrid, fractioncircles / mixedfrac, fractionlines and partition: the steps and the words are the same in every
     tool, each tool draws them its own way (bars, circles or other shapes, a fraction wall, number lines, a tenths or
     hundredths grid).
       read(el)            the problem's words: { q, A, pic, pf }. A stacked fraction is n/d, an answer box is [its answer],
                           a choice is {choice}; A is the lesson's own answer (when the page has it), pf the fractions drawn in the picture
       plan(Q, cfg, key)   -> { kind, eq(done), steps: [{ say, D }], ans, setup } or null. The planner works the answer out from
                           the words; a plan whose answer is not the lesson's own answer (or its answer box) is dropped
       demo(ctx)           the plan as def.demo gives it. The state then holds the picture (s.dm = D) while Show me is on
       draw(ctx)           draws s.dm; true when it did (a tool's draw starts with: if (TK.FracShow.draw(ctx)) return;)
     A picture D: { rows: [row], note, rep }. A row: { d (parts in a whole), W (wholes), c (one letter a part: w white,
     o orange, g green, b blue, n shaded but not one of the two parts yet, x crossed out), lab (at the left), lc, val (at the right / over the point), vc, pt (a text in
     each part), over / under ({ a, b, t, c }: a brace from part a to part b), cut (k: each old part cut in k, the new cuts
     dashed), end (a dashed line down at the end of the shading), ring, uq (part sizes, for parts that are not equal) }.
     Two rows always use the same size whole. Every step moves with AwsajMotion.seq; the drawing is the step's end picture. */
  const SH = (function () {
    const COLS = { w: ['#FFFFFF', '#6B6158'], n: ['#DDD5CB', '#6B6158'], o: ['#F6B26B', '#A85F0C'], g: ['#93C47D', '#3C7424'], b: ['#BBD3F5', '#1565C0'], x: ['#FBE9D6', '#C9A07A'] };
    const TC = { k: '#1A1614', o: '#A3520A', g: '#2F6B1C', a: '#0D47A1', m: '#5B5148', q: '#B4530A' };
    const FF = 'Lexend, Andika, sans-serif';
    const f1 = v => (+v).toFixed(1);
    const txt = (x, y, t, fs, col, a, id) => `<text${id ? ` data-id="${id}"` : ''} x="${f1(x)}" y="${f1(y)}" font-size="${f1(fs)}" font-weight="700" text-anchor="${a || 'middle'}" dominant-baseline="central" fill="${TC[col] || col || TC.k}" font-family="${FF}" pointer-events="none">${esc(t)}</text>`;
    // words with stacked fractions in them: "1 2/5", "3/4 = 6/8", "0.7", "5 tenths"
    const toks = s => String(s == null ? '' : s).split(' ').filter(x => x !== '').map(t => { const m = t.match(/^(\?|\d+)\/(\?|\d+)([.,]?)$/); return m ? { n: m[1], d: m[2], p: m[3] } : { t }; });
    const CW = 0.6;
    const tw = (tk, fs) => tk.n != null ? Math.max(tk.n.length, tk.d.length) * fs * 0.8 * CW + fs * 0.22 : [...tk.t].reduce((a, ch) => a + (/[il.,:;|!'1 ]/.test(ch) ? 0.4 : /[mwMW%]/.test(ch) ? 0.9 : CW), 0) * fs;
    const width = (s, fs) => { const T = toks(s); return T.reduce((a, t) => a + tw(t, fs), 0) + Math.max(0, T.length - 1) * fs * 0.28; };
    const hasF = s => /\/(\?|\d)/.test(String(s || ''));
    function rich(x, y, s, fs, col, a, id) {
      const T = toks(s), w = width(s, fs), c = TC[col] || col || TC.k; let at = a === 'start' ? x : a === 'end' ? x - w : x - w / 2, g = '';
      T.forEach(t => { const wt = tw(t, fs);
        if (t.n != null) { const f = fs * 0.8, cx = at + wt / 2, hw = Math.max(t.n.length, t.d.length) * f * CW / 2 + fs * 0.05;
          g += txt(cx, y - f * 0.6, t.n, f, c) + `<line x1="${f1(cx - hw)}" x2="${f1(cx + hw)}" y1="${f1(y)}" y2="${f1(y)}" stroke="${c}" stroke-width="${f1(Math.max(2.5, f * 0.09))}" stroke-linecap="round" pointer-events="none"/>` + txt(cx, y + f * 0.66, t.d, f, c); }
        else g += txt(at + wt / 2, y, t.t, fs, c);
        at += wt + fs * 0.28; });
      return `<g${id ? ` data-id="${id}"` : ''} pointer-events="none">${g}</g>`;
    }
    const fitF = (s, w, fs, lo) => { while (fs > (lo || 14) && width(s, fs) > w) fs -= 1; return fs; };
    const nOn = r => [...r.c].filter(x => x !== 'w').length;
    const endOf = r => { const c = r.c; let i = c.length; while (i && c[i - 1] === 'w') i--; return i; };
    /* parts of one whole that are not equal: strips, or a fan at unequal steps */
    function uqParts(kind, wts, x, y, w, h) {
      const S = wts.reduce((a, b) => a + b, 0); let c = 0; const cum = [0].concat(wts.map(v => (c += v) / S));
      const pth = p => 'M' + p.map(q => f1(q[0]) + ' ' + f1(q[1])).join('L') + 'Z', cen = p => [p.reduce((a, q) => a + q[0], 0) / p.length, p.reduce((a, q) => a + q[1], 0) / p.length];
      if (kind === 'bar' || kind === 'square') { const s = kind === 'square' ? Math.min(w, h) : 0, X = s ? x + (w - s) / 2 : x, Y = s ? y + (h - s) / 2 : y, Wd = s || w, Hh = s || h;
        return { edge: `M${f1(X)} ${f1(Y)}h${f1(Wd)}v${f1(Hh)}h${f1(-Wd)}Z`, bb: { x: X, y: Y, w: Wd, h: Hh }, parts: wts.map((_, i) => { const a = X + cum[i] * Wd, b = X + cum[i + 1] * Wd, poly = [[a, Y], [b, Y], [b, Y + Hh], [a, Y + Hh]]; return { path: pth(poly), poly, c: cen(poly) }; }) }; }
      const E0 = FS.parts(kind, 1, x, y, w, h), pts = kind === 'circle' ? Array.from({ length: 120 }, (_, i) => { const a = -Math.PI / 2 + i * Math.PI / 60; return [E0.cx + E0.r * Math.cos(a), E0.cy + E0.r * Math.sin(a)]; }) : FS.outline(kind, x, y, w, h), G = FS.geo(pts, kind === 'triangle');
      return { edge: E0.edge, bb: E0.bb, parts: FS.fan(G, cum.slice(0, -1)).map(poly => { const m = cen(poly.slice(1)); return { path: pth(poly), poly, c: [G.c[0] + (m[0] - G.c[0]) * 0.75, G.c[1] + (m[1] - G.c[1]) * 0.75] }; }) };
    }
    const brace = (x1, x2, y, up, c, id) => { const m = (x1 + x2) / 2, s = up ? -1 : 1, r = Math.min(12, (x2 - x1) / 5);
      return `<path data-id="${id}" d="M${f1(x1)} ${f1(y)}q0 ${s * r} ${r} ${s * r}H${f1(m - r)}q${r} 0 ${r} ${s * r}q0 ${-s * r} ${r} ${-s * r}H${f1(x2 - r)}q${r} 0 ${r} ${-s * r}" fill="none" stroke="${c}" stroke-width="4" pointer-events="none"/>`; };
    const cross = (p, bar) => { const x0 = Math.min(...p.poly.map(q => q[0])), w0 = Math.max(...p.poly.map(q => q[0])) - x0, h0 = Math.max(...p.poly.map(q => q[1])) - Math.min(...p.poly.map(q => q[1]));
      if (bar && w0 < 26 && h0 > w0 * 2) { const k = Math.min(h0 * 0.32, 24); return `<path class="fh-x" d="M${f1(x0 + w0 * 0.2)} ${f1(p.c[1] + k)}L${f1(x0 + w0 * 0.8)} ${f1(p.c[1] - k)}" stroke="#A3320A" stroke-width="${w0 < 12 ? 2.5 : 4}" stroke-linecap="round" fill="none" pointer-events="none"/>`; }
      const xs = p.poly.map(q => q[0]), ys = p.poly.map(q => q[1]), w = Math.max(...xs) - Math.min(...xs), h = Math.max(...ys) - Math.min(...ys), r = bar ? Math.min(26, w * 0.32, h * 0.32) : clamp(Math.sqrt(FS.area(p.poly)) * 0.3, 5, 24), [cx, cy] = p.c;
      return `<path class="fh-x" d="M${f1(cx - r)} ${f1(cy - r)}L${f1(cx + r)} ${f1(cy + r)}M${f1(cx + r)} ${f1(cy - r)}L${f1(cx - r)} ${f1(cy + r)}" stroke="#A3320A" stroke-width="5" stroke-linecap="round" fill="none" pointer-events="none"/>`; };
    /* ---------------- the picture, in a room of W x H (css px, so a font size is its size on screen) */
    function render(D, rep, W, H, z) {
      const R = D.rows, n = R.length, F = clamp(Math.min(H * 0.075, W * 0.042), 24, 46) * Math.min(z || 1, 1.25), pad = 16;
      if (H < 250 && rep !== 'bar' && rep !== 'line' && D.rows.length > 1 && D.nc === 'a' || (D.L && D.L.note && H < 250 && rep !== 'bar' && rep !== 'line' && D.rows.length > 1)) { D = Object.assign({}, D, { note: null, L: Object.assign({}, D.L, { note: null }) }); }
      const nt = D.note || (D.L && D.L.note), noteFs = nt ? fitF(nt, W - 40, F, 18) : 0, noteH = nt ? noteFs * (hasF(nt) ? 2.3 : 1.6) + 8 : 0;
      const HH = H - noteH - pad * 2; let g = '';
      const maxW = Math.max(...R.map(r => r.W || 1)), L0 = D.L || { labs: [], vals: [], ov: {}, un: {} };
      const partOf = (ri, i, r, p, o) => { const ch = r.c[i] || 'w', f = COLS[ch] || COLS.w;
        return `<g data-id="p${ri}_${i}" data-on="${ch}"><path d="${p.path}" fill="${f[0]}" stroke="${o.thin ? 'none' : TC.k}" stroke-width="${o.sw}" stroke-linejoin="round"/>${ch === 'x' ? cross(p, o.bar) : ''}</g>`; };
      const ptxt = (ri, i, r, p, w, h, fs0) => { const t = r.pt && r.pt[i]; if (t == null || t === '') return ''; const lt = r.pt.reduce((a, b) => (b && width(b, 20) > width(a, 20) ? b : a), t), fs = fitF(r.uq ? t : lt, w * (/^\d+$/.test(lt) ? 0.74 : 0.86), Math.min(fs0, hasF(t) ? h * 0.36 : h * 0.62), 9); return fs < 13 ? '' : rich(p.c[0], p.c[1], t, fs, r.pc || 'k', 'middle', `t${ri}_${i}`); };
      if (D.turns) { const m = D.turns.length, sm = HH < 260 || W / m < 260, F2 = sm ? clamp(HH * 0.13, 15, F * 1.05) : F * 1.05, lw = Math.max(...D.turns.flatMap(t => [t.lab[1], t.lab[3]]).map(t => width(t || '', F2))), R0 = sm ? Math.max(24, Math.min((HH - 2 * F2 * 1.15 - 28) / 2, (W / m - 2 * lw - 44) / 2)) : Math.min((HH - 2 * F2 * 1.5 - 44) / 2, (W / m - 2 * lw - (lw ? 84 : 60)) / 2, 260);      // a small room: smaller words and arrows, so the circle stays big
        D.turns.forEach((t, i) => { g += turnPic(t, i, W * (i + 0.5) / m, pad + HH / 2, R0, F2, sm); }); }
      else if (rep === 'bar') {
        const Ls = R.map(r => r.lab).concat(L0.labs).filter(Boolean), Rs = R.map(r => r.val).concat(L0.vals).filter(Boolean), lf = F * 1.05;
        const lw = Ls.length ? clamp(Math.max(...Ls.map(s => width(s, lf))) + 30, 70, W * 0.26) : pad, rw = Math.max(Rs.length ? clamp(Math.max(...Rs.map(s => width(s, lf))) + 30, 70, W * 0.3) : 0, D.rr ? W * D.rr : pad);
        const bw = Math.min(W - lw - rw, 1300), X = lw + (W - lw - rw - bw) / 2, wg = maxW > 1 ? 14 : 0, wrap = n === 1 && maxW > 3, cols = wrap ? Math.ceil(maxW / 2) : maxW, Uw = (bw - (cols - 1) * wg) / cols, lg = wrap ? F * 1.7 : 0;
        const oT = r => (r.over && r.over.t) || L0.ov[R.indexOf(r)], uT = r => (r.under && r.under.t) || L0.un[R.indexOf(r)], oh = r => wrap ? 0 : (oT(r) ? F * (hasF(oT(r)) ? 2.5 : 1.5) + 34 : 0), uh = r => (uT(r) ? F * (hasF(uT(r)) ? 2.5 : 1.5) + 34 : 0), pw0 = r => Uw / r.d, fewR = r => n === 1 && r.pt && /^\d+$/.test(String(r.pt.filter(Boolean).pop() || '')) && width(String(r.pt.filter(Boolean).pop()), 19) > pw0(r) * 0.74, extra = R.reduce((a, r) => a + oh(r) + uh(r), 0), hF = wrap || fewR(R[0]) ? F * 1.5 : 0;
        const gapR = 0.34, rh = wrap ? clamp((HH - hF - lg) / 2, 16, 200) : clamp((HH - extra - hF) / (n + (n - 1) * gapR), 16, n === 1 ? Math.min(300, HH * 0.6, maxW > 2 ? Math.max(90, Uw) : 999) : Math.min(200, HH * 0.42)), gp = rh * gapR;
        let y = pad + (hF && (wrap || !R[0].over) ? hF : 0) + Math.max(0, (HH - hF - (wrap ? 2 * rh + lg : n * rh + (n - 1) * gp + extra)) / 2); const tops = [], ends = [];
        const px = (r, i) => { const k = Math.min((r.W || 1) - 1, Math.floor(i / r.d)); return X + k * (Uw + wg) + (i - k * r.d) * Uw / r.d; };
        const pe = (r, i) => { const k = Math.max(0, Math.ceil(i / r.d) - 1); return X + k * (Uw + wg) + (i - k * r.d) * Uw / r.d; };
        R.forEach((r, ri) => {
          y += oh(r); tops.push(y); const Wn = r.W || 1, y0 = y; let cuts = '';
          for (let k = 0; k < Wn; k++) {
            y = y0 + (wrap && k >= cols ? rh + lg : 0); const bx = X + (k % cols) * (Uw + wg), P = r.uq ? uqParts('bar', r.uq, bx, y, Uw, rh) : FS.parts('bar', r.d, bx, y, Uw, rh), pw = Uw / r.d, thin = pw < 9;
            P.parts.forEach((p, j) => { const i = k * r.d + j; g += partOf(ri, i, r, p, { sw: 0, thin: true, bar: true }); });
            const cx = r.uq ? P.parts.slice(1).map(p => p.poly[0][0]) : Array.from({ length: r.d - 1 }, (_, j) => bx + (j + 1) * pw);
            cx.forEach((x, j) => { const isNew = r.cut && (j + 1) % r.cut; if (r.hide) return;
              cuts += `<path data-id="c${ri}_${k}_${j}${isNew ? 'n' : ''}" d="M${f1(x)} ${f1(y)}V${f1(y + rh)}" fill="none" stroke="${isNew ? TC.q : TC.k}" stroke-width="${thin ? (j % 10 === 9 ? 2.5 : 1) : isNew ? 4 : 3}"${isNew && !thin ? ' stroke-dasharray="9 6"' : ''} pointer-events="none"/>`; });
            cuts += `<path data-id="e${ri}_${k}" d="M${f1(bx)} ${f1(y)}h${f1(Uw)}v${f1(rh)}h${f1(-Uw)}Z" fill="none" stroke="${TC.k}" stroke-width="5" stroke-linejoin="round" pointer-events="none"/>`;
            // parts too narrow for their count: the count stands over the last counted part of each whole
            const pn = r.pt ? r.pt.slice(k * r.d, k * r.d + r.d) : [], wide = String(pn.filter(Boolean).pop() || ''), few = fewR(r) && wide;
            if (few && !(wrap && r.over)) { const j = pn.reduce((a, t, i) => (t ? i : a), 0), ov = r.over; cuts += rich(bx + (j + 0.5) * pw, ov ? y + rh + F * 0.8 : y - F * 0.75, wide, F, 'k', 'middle', `t${ri}_${k}n`); }
            else P.parts.forEach((p, j) => { cuts += ptxt(ri, k * r.d + j, r, p, r.uq ? p.poly[1][0] - p.poly[0][0] : pw, rh, F * (n === 1 ? 1.35 : 1)); });
          }
          if (wrap && r.over && r.over.b % r.d === 0) for (let k = 0; k < r.over.b / r.d; k++) cuts += rich(X + (k % cols) * (Uw + wg) + Uw / 2, y0 + (k >= cols ? rh + lg : 0) - F * 0.78, k ? `${k + 1} wholes` : '1 whole', F * 0.9, r.over.c || 'k', 'middle', `ot${ri}_${k}`);
          y = wrap ? y0 + (rh + lg) / 2 : y0;
          g += cuts;
          if (r.lab) g += rich(X - 18, y + rh / 2, r.lab, Math.min(fitF(r.lab, lw - 26, lf, 16), hasF(r.lab) ? rh * 0.5 : 99), r.lc || 'k', 'end', `l${ri}`);
          if (r.val) g += rich(X + bw + 18, y + rh / 2, r.val, Math.min(fitF(r.val, rw - 26, lf * 1.05, 16), hasF(r.val) ? rh * 0.55 : 99), r.vc || 'a', 'start', `v${ri}`);
          if (r.over && !wrap) g += brace(px(r, r.over.a), pe(r, r.over.b), y - 10, true, TC[r.over.c] || TC.k, `bo${ri}`) + rich((px(r, r.over.a) + pe(r, r.over.b)) / 2, y - 32 - F * (hasF(r.over.t) ? 1.1 : 0.6), r.over.t, F, r.over.c || 'k', 'middle', `ot${ri}`);
          if (r.under) g += brace(px(r, r.under.a), pe(r, r.under.b), y + rh + 10, false, TC[r.under.c] || TC.k, `bu${ri}`) + rich((px(r, r.under.a) + pe(r, r.under.b)) / 2, y + rh + 32 + F * (hasF(r.under.t) ? 1.1 : 0.6), r.under.t, F, r.under.c || 'k', 'middle', `ut${ri}`);
          if (r.ring) g += `<rect data-id="r${ri}" x="${f1(X - 9)}" y="${f1(y - 9)}" width="${f1((Wn * Uw) + (Wn - 1) * wg + 18)}" height="${f1(rh + 18)}" rx="12" fill="none" stroke="${TC.a}" stroke-width="6" pointer-events="none"/>`;
          if (r.end) ends.push([pe(r, endOf(r)), ri]);
          y += rh + gp + uh(r);
        });
        const yT = tops[0] - 10, yB = tops[n - 1] + rh + 10;
        ends.forEach(([x, ri]) => { g += `<path data-id="d${ri}" d="M${f1(x)} ${f1(yT)}V${f1(yB)}" fill="none" stroke="${TC.a}" stroke-width="5" stroke-dasharray="12 8" pointer-events="none"/>`; });
      } else if (rep === 'line') {
        const F0 = F, tk0 = R.some(r => r.tk), k0 = 1.35 + (tk0 ? 0.75 : 0) + (R.some(r => r.pt) ? 1.4 : R.some(r => r.val) ? 1.4 : 0.3) + 1; return drawLines(n > 2 ? clamp((HH / n - 14) / k0, 12, F0) : F0); function drawLines(F) {
        const Ls = R.map(r => r.lab).concat(L0.labs).filter(Boolean), lf = Math.max(F, n > 4 ? Math.min(18, HH / n * 0.4) : 18), lw = Ls.length ? clamp(Math.max(...Ls.map(s => width(s, lf))) + 24, 60, W * 0.24) : 34, X = lw + 14, U = (W - X - 40) / maxW;
        const tkH = R.some(r => r.tk) ? F * (R.some(r => r.tk && (r.W || 1) > 1 || r.tk && Object.keys(r.tk).length > 2 && Math.max(...Object.values(r.tk).map(t => width(t, 15))) > U / r.d * 0.7) ? 3.2 : 2.1) : F * 1.35, vH = (R.some(r => r.val || r.pt) || L0.vals.length ? F * (R.some(r => hasF(r.val)) || L0.vals.some(hasF) ? 2.1 : 1.4) : 14) + (n === 1 && L0.vals.length ? F * 0.95 : 0);
        const block = clamp(HH / n, n > 2 ? 0 : vH + tkH + 40, vH + tkH + 110), y0 = pad + Math.max(0, (HH - block * n) / 2); const ys = [], ends = [];
        R.forEach((r, ri) => {
          const y = y0 + block * ri + (block - vH - tkH) / 2 + vH, Wn = r.W || 1, st = U / r.d, tl = clamp(F * 0.55, 7, 24); ys.push(y);
          g += `<path data-id="a${ri}" d="M${f1(X - 12)} ${f1(y)}H${f1(X + Wn * U + 12)}" fill="none" stroke="${TC.k}" stroke-width="5" stroke-linecap="round"/>`;
          for (let i = 0; i < r.c.length; i++) { const ch = r.c[i], f = COLS[ch]; if (ch === 'w') { g += `<g data-id="p${ri}_${i}" data-on="w"></g>`; continue; } g += `<g data-id="p${ri}_${i}" data-on="${ch}"><path d="M${f1(X + i * st)} ${f1(y - 7)}h${f1(st)}v14h${f1(-st)}Z" fill="${f[0]}" stroke="${f[1]}" stroke-width="2.5"${ch === 'x' ? ' stroke-dasharray="6 5"' : ''}/></g>`; }
          // labels wider than a step stand on two levels
          const tkW = r.tk ? Math.max(...Object.values(r.tk).map(t => width(t, 15))) : 0, many = r.tk && Object.keys(r.tk).length > 2, two = tkW > st * 0.7 && many, low = r.tk && !many && Wn > 1 && Object.entries(r.tk).some(([i, t]) => i % r.d && width(t, F) > st * 0.8);
          let lowP = null; for (let i = 0; i <= Wn * r.d; i++) { const wh = i % r.d === 0, isNew = r.cut && i % r.cut; if (r.hide && !wh) continue; g += `<path data-id="c${ri}_${i}${isNew ? 'n' : ''}" d="M${f1(X + i * st)} ${f1(y - (wh ? tl * 1.35 : tl))}V${f1(y + (wh ? tl * 1.35 : tl))}" stroke="${isNew ? TC.q : TC.k}" stroke-width="${wh ? 5 : st < 12 ? 2 : 3.5}" fill="none"/>`;
            const t = r.tk && r.tk[i] != null ? r.tk[i] : wh ? String(i / r.d) : ''; if (r.up && r.up[i]) g += txt(X + i * st, y - tl - F * 0.7, r.up[i], F, 'a', 'middle', `u${ri}_${i}`); if (t === '') continue; const lo1 = low && !wh; if (lo1) { const nr = lowP != null && (i - lowP) * st < (width(t, F) + width(r.tk[lowP], F)) / 2 + 14; lowP = nr ? null : i; g += rich(X + i * st, nr ? y - tl - F * 1.25 : y + tl * 1.35 + 8 + F * 2.05, t, F, r.tkc && r.tkc[i] || 'k', 'middle', `k${ri}_${i}`); continue; } const fs = r.tk && r.tk[i] != null && !wh ? fitF(t, Math.max(st * (two ? 1.75 : 0.92), 22), F * 0.95, 13) : F; g += rich(X + i * st, y + tl * 1.35 + 8 + (hasF(t) ? fs : fs * 0.55) + (two && i % 2 ? fs * (hasF(t) ? 1.9 : 1.15) : 0), t, fs, r.tkc && r.tkc[i] || 'k', 'middle', `k${ri}_${i}`); }
          (n > 2 && F < 18 ? [] : r.pt || []).forEach((t, i) => { if (t != null && t !== '' && st > 20) g += rich(X + (i + 0.5) * st, y - tl - F * 0.55, t, fitF(t, st * 0.9, F * 0.8, 12), r.pc || 'm', 'middle', `t${ri}_${i}`); });
          const nx = r.c.indexOf('x'), e = nx >= 0 ? nx : endOf(r), gs = r.c.indexOf('g'), at = r.took ? [nx, endOf(r)] : r.over && gs >= 0 ? [gs, endOf(r)] : null, vx = X + (at ? (at[0] + at[1]) / 2 : e) * st;
          const dots = Object.keys(r.tkc || {}).filter(i => r.tkc[i] === 'a'); if (dots.length > 1) dots.forEach(i => { g += `<circle data-id="od${ri}_${i}" cx="${f1(X + i * st)}" cy="${f1(y)}" r="${f1(clamp(F * 0.3, 9, 14))}" fill="${TC.a || COLS.a && COLS.a[1] || '#1857b6'}" stroke="#fff" stroke-width="3"/>`; });
          else if (e && !r.nodot) g += `<circle data-id="o${ri}" cx="${f1(X + e * st)}" cy="${f1(y)}" r="${f1(clamp(F * 0.3, 9, 14))}" fill="${(COLS[r.c[e - 1]] || COLS.o)[1]}" stroke="#fff" stroke-width="3"/>`;
          if (r.val) g += rich(clamp(vx, X, W - 20 - width(r.val, F * 1.05) / 2), y - tl - 10 - F * (hasF(r.val) ? 0.95 : 0.5) - (r.pt && st > 20 ? F * 0.95 : 0), r.val, F * 1.05, r.vc || 'a', 'middle', `v${ri}`);
          if (r.lab) g += rich(X - 30, y, r.lab, fitF(r.lab, lw - 20, lf, 15), r.lc || 'k', 'end', `l${ri}`);
          if (r.ring) g += `<rect data-id="r${ri}" x="${f1(X - 22)}" y="${f1(y - tl * 1.9)}" width="${f1(Wn * U + 44)}" height="${f1(tl * 3.8)}" rx="14" fill="none" stroke="${TC.a}" stroke-width="5"/>`;
          if (r.end) ends.push([X + e * st, ri]);
        });
        if (n > 1) ends.forEach(([x, ri]) => { g += `<path data-id="d${ri}" d="M${f1(x)} ${f1(ys[0] - 26)}V${f1(ys[n - 1] + 26)}" fill="none" stroke="${TC.a}" stroke-width="5" stroke-dasharray="12 8" pointer-events="none"/>`; });
        if (D.note) g += rich(W / 2, H - pad - noteH / 2 + 2, D.note, noteFs, D.nc || 'k', 'middle', 'note'); return g; }
      } else {
        // shapes or grids: the rows side by side (or one under the other), the label under (or beside) each; every whole the same size
        let lh; const lf = F * 1.05, allT = R.flatMap(r => [r.lab, r.val, r.under && r.under.t]).concat(L0.labs, L0.vals, Object.values(L0.un)).filter(Boolean), lh0 = allT.length ? lf * (allT.some(hasF) ? 2.35 : 1.5) + 6 : 0, ovh = R.some(r => r.over) || Object.keys(L0.ov).length ? F * (R.some(r => r.over && hasF(r.over.t)) || Object.values(L0.ov).some(hasF) ? 2.5 : 1.6) : 0;
        lh = lh0; const cg = 18, gg = 46; let best = null;
        // one whole in a wide room: its label at the left and its value at the right, so the shape can be tall
        const side = n === 1 && maxW === 1 && W > HH * 1.5, HS = side ? HH + 16 : HH; if (side) lh = 0;
        const labW = r => Math.max(width(r.lab || '', lf), width(r.val || '', lf), r.lab && r.val ? width(r.lab, lf) + width(r.val, lf) + 30 : 0);
        for (let p = 1; p <= n; p++) for (let c = 1; c <= maxW; c++) {
          const lines = Math.ceil(n / p); let ww = 0, hh = 0;
          for (let l = 0; l < lines; l++) { const L = R.slice(l * p, l * p + p), cols = L.reduce((a, r) => a + Math.min(c, r.W || 1), 0), gaps = L.reduce((a, r) => a + (Math.min(c, r.W || 1) - 1) * cg, 0) + (L.length - 1) * gg; ww = Math.max(ww, cols + 0); hh += Math.max(...L.map(r => Math.ceil((r.W || 1) / c))); best = best || { cs: 0 }; best._g = Math.max(l ? best._g : 0, gaps); }
          let cs = Math.min((W - 40 - best._g) / ww, (HS - lines * (lh + ovh) - (hh - 1) * cg) / hh, 430);
          if (cs > best.cs + 1) best = { cs, p, c, _g: best._g };
        }
        let { cs, p, c } = best; cs = Math.max(cs, 40); const lines = Math.ceil(n / p); let tot = 0; const LH = [];
        for (let l = 0; l < lines; l++) { const L = R.slice(l * p, l * p + p), k = Math.max(...L.map(r => Math.ceil((r.W || 1) / c))); LH.push(k); tot += k * cs + (k - 1) * cg + lh + ovh; }
        tot += (lines - 1) * cg; let y = pad - (HS - HH) / 2 + Math.max(0, (HS - tot) / 2);
        for (let l = 0; l < lines; l++) {
          const L = R.slice(l * p, l * p + p), wr = L.map(r => { const k = Math.min(c, r.W || 1); return k * cs + (k - 1) * cg; }), need = L.map((r, i) => Math.max(wr[i], Math.min(labW(r), W / L.length - 10))), tw0 = need.reduce((a, b) => a + b, 0) + (L.length - 1) * gg; let x = (W - tw0) / 2;
          L.forEach((r, li) => { const ri = l * p + li, x0 = x + (need[li] - wr[li]) / 2, lx = x + need[li] / 2;
            for (let k = 0; k < (r.W || 1); k++) {
              const cx = x0 + (k % c) * (cs + cg), cy = y + ovh + Math.floor(k / c) * (cs + cg);
              if (rep === 'grid') g += gridCells(r, ri, k, cx, cy, cs, F, ptxt);
              else { const P = r.uq ? uqParts(rep, r.uq, cx + 3, cy + 3, cs - 6, cs - 6) : FS.parts(rep, r.d, cx + 3, cy + 3, cs - 6, cs - 6);
                P.parts.forEach((q, j) => { g += partOf(ri, k * r.d + j, r, q, { sw: r.d > 24 ? 1.5 : 3 }); });
                if (r.cut) P.parts.forEach((q, j) => { if (!(j % r.cut)) return; const a = q.poly[0], b = q.poly[1]; g += `<path data-id="c${ri}_${k}_${j}n" d="M${f1(a[0])} ${f1(a[1])}L${f1(b[0])} ${f1(b[1])}" stroke="${TC.q}" stroke-width="5" stroke-dasharray="9 6" fill="none"/>`; });
                g += `<path data-id="e${ri}_${k}" d="${P.edge}" fill="none" stroke="${TC.k}" stroke-width="5" stroke-linejoin="round" pointer-events="none"/>`;
                P.parts.forEach((q, j) => { const a = Math.sqrt(FS.area(q.poly)); g += ptxt(ri, k * r.d + j, r, q, a * 0.8, a, F * 0.95); }); }
            }
            const yb = y + ovh + LH[l] * cs + (LH[l] - 1) * cg, u = r.under && r.under.t, ly = yb + lh / 2 + 4;
            if (r.over) g += rich(lx, y + ovh / 2, r.over.t, F, r.over.c || 'k', 'middle', `ot${ri}`);
            const lt = r.lab || (u && !r.val ? u : ''), lc = r.lab ? r.lc || 'k' : (r.under && r.under.c) || 'k', rt = r.val || (r.lab && u ? u : ''), rc = r.val ? r.vc || 'a' : (r.under && r.under.c) || 'k';
            const wl = width(lt, lf), wr2 = width(rt, lf), sum = wl + wr2 + (lt && rt ? 24 : 0), fz = sum > need[li] + gg - 8 ? lf * (need[li] + gg - 8) / sum : lf, kf = fz / lf;
            if (side) { const my = y + ovh + cs / 2, sw = (W - cs) / 2 - 44; if (lt) g += rich(x0 - 22, my, lt, fitF(lt, sw, lf * 1.1, 14), lc, 'end', `l${ri}`); if (rt) g += rich(x0 + cs + 22, my, rt, fitF(rt, sw, lf * 1.1, 14), rc, 'start', `v${ri}`); }
            else if (lt) g += rich(lx - sum * kf / 2, ly, lt, fz, lc, 'start', `l${ri}`); if (rt && !side) g += rich(lx + sum * kf / 2, ly, rt, fz, rc, 'end', `v${ri}`);
            if (r.ring) g += `<rect data-id="r${ri}" x="${f1(x0 - 9)}" y="${f1(y + ovh - 9)}" width="${f1(wr[li] + 18)}" height="${f1(yb - y - ovh + 18)}" rx="16" fill="none" stroke="${TC.a}" stroke-width="6" pointer-events="none"/>`;
            x += need[li] + gg; });
          y += LH[l] * cs + (LH[l] - 1) * cg + lh + ovh + cg;
        }
      }
      if (D.note) g += rich(W / 2, H - pad - noteH / 2 + 2, D.note, noteFs, D.nc || 'k', 'middle', 'note');
      return g;
    }
    /* a turn on a circle cut into 4 quarters (22 Dec): the start arrow, the quarters it turns through (numbered), the curved
       arrow round the outside, and at the end the arrow after the turn. T: { st (0 up, 1 right, 2 down, 3 left), q, cw, fin,
       lab: the 4 words round the circle, st2: a second turn from the same start }; two circles: D.turns */
    function turnPic(T, ti, cx, cy, R, F, sm) {
      let g = ''; const P = (h, r) => [cx + r * Math.sin(h * Math.PI / 2), cy - r * Math.cos(h * Math.PI / 2)], dir = T.cw ? 1 : -1, f = T.c || 'o', arc = (h0, h1, r) => { const a = P(h0, r), b = P(h1, r), big = Math.abs(h1 - h0) > 2 ? 1 : 0; return `${big && Math.abs(h1 - h0) > 3.9 ? `A${f1(r)} ${f1(r)} 0 0 ${h1 > h0 ? 1 : 0} ${P((h0 + h1) / 2, r).map(f1).join(' ')}` : ''}A${f1(r)} ${f1(r)} 0 ${big && Math.abs(h1 - h0) <= 3.9 ? 1 : 0} ${h1 > h0 ? 1 : 0} ${b.map(f1).join(' ')}`; };
      for (let i = 0; i < 4; i++) { const h0 = T.st + dir * i, on = i < T.q; g += `<g data-id="p${ti}_${i}" data-on="${on ? f : 'w'}"><path d="M${f1(cx)} ${f1(cy)}L${P(h0, R).map(f1).join(' ')}${arc(h0, h0 + dir, R)}Z" fill="${COLS[on ? f : 'w'][0]}" stroke="${TC.k}" stroke-width="3" stroke-linejoin="round"/></g>`; }
      g += `<circle data-id="e${ti}_0" cx="${f1(cx)}" cy="${f1(cy)}" r="${f1(R)}" fill="none" stroke="${TC.k}" stroke-width="5"/>`;
      const arrow = (h, col, id, dash) => { const u = [Math.sin(h * Math.PI / 2), -Math.cos(h * Math.PI / 2)], v = [-u[1], u[0]], L = R * 0.9, hd = clamp(R * (sm ? 0.26 : 0.2), sm ? 9 : 16, 40), b = [cx + u[0] * (L - hd), cy + u[1] * (L - hd)], sw = clamp(R * 0.075, sm ? 4 : 7, 15); return `<g data-id="${id}"><path d="M${f1(cx)} ${f1(cy)}L${b.map(f1).join(' ')}" stroke="${col}" stroke-width="${f1(sw)}" stroke-linecap="round" fill="none"${dash ? ` stroke-dasharray="${f1(sw * 0.9)} ${f1(sw * 1.5)}"` : ''}/><path d="M${f1(cx + u[0] * L)} ${f1(cy + u[1] * L)}L${f1(b[0] + v[0] * hd * 0.72)} ${f1(b[1] + v[1] * hd * 0.72)}L${f1(b[0] - v[0] * hd * 0.72)} ${f1(b[1] - v[1] * hd * 0.72)}Z" fill="${dash ? '#fff' : col}" stroke="${col}" stroke-width="${dash ? (sm ? 2.5 : 4) : 1}" stroke-linejoin="round"/></g>`; };
      if (T.q) { const h1 = T.st + dir * (T.q - 0.09), r = R + (sm ? 8 : 13), b = P(h1, r), t = (h1 * 90 + (T.cw ? 90 : -90)) * Math.PI / 180, u = [Math.sin(t), -Math.cos(t)], v = [-u[1], u[0]], hd = sm ? 8 : 15;
        g += `<path data-id="c${ti}_turnn" d="M${P(T.st + dir * 0.03, r).map(f1).join(' ')}${arc(T.st + dir * 0.03, h1, r)}" fill="none" stroke="${TC[f]}" stroke-width="${sm ? 4 : 7}" stroke-linecap="round"/><path data-id="bo${ti}" d="M${f1(b[0] + u[0] * hd)} ${f1(b[1] + u[1] * hd)}L${f1(b[0] + v[0] * hd)} ${f1(b[1] + v[1] * hd)}L${f1(b[0] - v[0] * hd)} ${f1(b[1] - v[1] * hd)}Z" fill="${TC[f]}" stroke="${TC[f]}" stroke-width="3" stroke-linejoin="round"/>`;
        for (let i = 0; i < T.q; i++) { const c = P(T.st + dir * (i + 0.5), R * 0.62); g += txt(c[0], c[1], String(i + 1), Math.min(F * 1.3, R * 0.3), 'k', 'middle', `t${ti}_${i}`); } }
      g += arrow(T.st, T.q ? '#5B5148' : TC.k, `d${ti}`, !!T.q) + (T.fin ? arrow(T.st + dir * T.q, TC.a, `v${ti}`) : '') + `<circle cx="${f1(cx)}" cy="${f1(cy)}" r="${f1(clamp(R * 0.06, sm ? 4 : 7, 12))}" fill="${TC.k}"/>`;
      const at = !T.lab[0] ? -1 : (((T.st + dir * T.q) % 4) + 4) % 4; (T.lab || []).forEach((t, h) => { if (!t) return; const p = P(h, R + (sm ? 18 : 32)), hit = T.fin && h === at; g += txt(p[0], p[1] + (h === 0 ? -F * 0.35 : h === 2 ? F * 0.4 : 0), t, F, hit ? 'a' : h === (T.st % 4) || at < 0 ? 'k' : 'm', h === 1 ? 'start' : h === 3 ? 'end' : 'middle', `${hit ? 'v' : 'l'}${ti}${h + 1}`); });
      return g;
    }
    // one whole of a tenths, hundredths or thousandths grid: tenths are the columns
    function gridCells(r, ri, k, x, y, S, F, ptxt) {
      const n = r.d, w = S / 10; let g = '';
      for (let j = 0; j < n; j++) { const i = k * n + j, ch = r.c[i] || 'w', f = COLS[ch];
        const [cx, cy, cw, h] = n === 1 ? [x, y, S, S] : n === 10 ? [x + j * w, y, w, S] : n === 100 ? [x + Math.floor(j / 10) * w, y + (j % 10) * w, w, w] : [x + Math.floor(j / 100) * w + (j % 10) * w / 10, y + (Math.floor(j / 10) % 10) * w, w / 10, w];
        const poly = [[cx, cy], [cx + cw, cy], [cx + cw, cy + h], [cx, cy + h]], q = { path: `M${f1(cx)} ${f1(cy)}h${f1(cw)}v${f1(h)}h${f1(-cw)}Z`, poly, c: [cx + cw / 2, cy + h / 2] };
        g += `<g data-id="p${ri}_${i}" data-on="${ch}"><path d="${q.path}" fill="${f[0]}" stroke="${n === 1000 && S < 420 ? 'none' : ch === 'w' ? '#A79C8E' : f[1]}" stroke-width="${n === 1000 ? 0.6 : 1.5}"/>${ch === 'x' ? cross(q, true) : ''}</g>`;
        if (n === 10) g += ptxt(ri, i, r, q, cw, S * 0.3, F); }
      for (let j = 1; j < 10 && n > 1; j++) g += `<path data-id="c${ri}_${k}_${j}" d="M${f1(x + j * w)} ${f1(y)}v${f1(S)}" stroke="${TC.k}" stroke-width="${n === 10 ? 3 : 2.5}" fill="none" pointer-events="none"/>`;
      if (n === 1000) for (let j = 1; j < 10; j++) g += `<path data-id="c${ri}_${k}_h${j}" d="M${f1(x)} ${f1(y + j * w)}h${f1(S)}" stroke="#8d8375" stroke-width="1.2" fill="none" pointer-events="none"/>`;
      return g + `<path data-id="e${ri}_${k}" d="M${f1(x)} ${f1(y)}h${f1(S)}v${f1(S)}h${f1(-S)}Z" fill="none" stroke="${TC.k}" stroke-width="5" stroke-linejoin="round" pointer-events="none"/>`;
    }
    /* ---------------- reading the problem */
    const NM = { 1: 'whole', 2: 'half', 3: 'third', 4: 'fourth', 5: 'fifth', 6: 'sixth', 7: 'seventh', 8: 'eighth', 9: 'ninth', 10: 'tenth', 11: 'eleventh', 12: 'twelfth', 13: 'thirteenth', 14: 'fourteenth', 15: 'fifteenth', 16: 'sixteenth', 18: 'eighteenth', 20: 'twentieth', 24: 'twenty-fourth', 25: 'twenty-fifth', 30: 'thirtieth', 40: 'fortieth', 50: 'fiftieth', 60: 'sixtieth', 100: 'hundredth', 1000: 'thousandth' };
    [17, 19].forEach(d => { NM[d] = d === 17 ? 'seventeenth' : 'nineteenth'; });
    ['twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety'].forEach((t, i) => { NM[(i + 2) * 10] = NM[(i + 2) * 10] || t.slice(0, -1) + 'ieth'; ['first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth'].forEach((o, j) => { NM[(i + 2) * 10 + j + 1] = `${t}-${o}`; }); });
    const U = (d, n) => n === 1 ? NM[d] || d + 'th' : d === 2 ? 'halves' : (NM[d] || d + 'th') + 's';
    const WN = { a: 1, an: 1, one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10 };
    const WD = { half: 2, halves: 2, quarter: 4, quarters: 4 }; Object.keys(NM).forEach(d => { if (+d > 1) { WD[NM[d]] = +d; WD[NM[d] + 's'] = +d; } });
    const WRX = new RegExp('(?<![\\w/])(?:(\\d+|a|an|one|two|three|four|five|six|seven|eight|nine|ten)[ -])?(' + Object.keys(WD).sort((a, b) => b.length - a.length).join('|') + ')\\b(?: \\((?:quarters?|fourths?)\\))?', 'gi');
    const gcd = (a, b) => b ? gcd(b, a % b) : Math.abs(a), lcm = (a, b) => a / gcd(a, b) * b;
    const near = (a, b) => Math.abs(a - b) < 1e-6;
    function read(el) {
      if (!el) return null;
      const c = el.cloneNode(true), pic = [];
      c.querySelectorAll('style, script, .badge, .pp-n, .wtag, .st, .ps-btn, .psb, .pm, .np-strip, .bar, .ms-n, .ms-ck, .ms-key, .wk').forEach(x => x.remove());
      [...c.querySelectorAll('svg')].filter(v => !v.parentElement || !v.parentElement.closest('svg')).forEach(v => { v.querySelectorAll('text').forEach(t => pic.push(t.textContent.trim())); v.remove(); });
      c.querySelectorAll('.svgx').forEach(v => { pic.push(...(v.dataset.t || '').split('|').filter(Boolean)); v.remove(); });   // (tests: a picture kept as its words)
      // the ends of a drawn number line come before the sum: "0 1 3 8 + 4 8" is 3/8 + 4/8 on a line from 0 to 1, not 1 3/8
      const op1 = pic.findIndex(t => /^[+\-−–×÷]$/.test(t));
      if (op1 >= 4 && pic[0] === '0' && pic[1] === '1' && pic.slice(0, op1).every(t => /^\d+$/.test(t))) pic.splice(0, (op1 - 2) % 2 && pic[2] === '2' ? 3 : 2);
      const an = [...c.querySelectorAll('.answer, .wansv, .a')].filter(x => !x.parentElement || !x.parentElement.closest('.answer, .wansv, .a'));
      const flat = n => {
        n.querySelectorAll('.jbox').forEach(b => { b.textContent = '[' + (b.dataset.an || b.textContent || '').trim() + ']'; });
        n.querySelectorAll('.sbox').forEach(b => { b.textContent = ' [] '; });
        n.querySelectorAll('.sfrac, .fr, .frac').forEach(f => { const p = [...f.children].map(x => x.textContent.trim()); if (p.length >= 2) f.textContent = ' ' + (p[0] || '[]') + '/' + (p[p.length - 1] || '[]') + ' '; });
        n.querySelectorAll('.sch, .spick').forEach(b => { b.textContent = ' {' + b.textContent.trim() + '} '; });
        n.querySelectorAll('div, p, li, td, th, h1, h2, h3, h4, br, button, .q, .yw, .yq, .ymini').forEach(x => x.after(document.createTextNode(' ; ')));
        return n.textContent.replace(/[−–]/g, '-').replace(/\s+/g, ' ').replace(/( ;)+/g, ' ;').replace(/^[ ;]+|[ ;]+$/g, '').trim();
      };
      const A = an.map(x => { const t = flat(x.cloneNode(true)); x.remove(); return t.replace(/^Answer\s*:?\s*/i, ''); }).filter(Boolean).join(' ; ');
      return { q: flat(c), A, pic };
    }
    // the sum drawn in the picture ("3 7 + 2 7 = 7"): two numbers side by side are a stacked fraction, three a mixed number
    function picSum(pic) {
      const L = []; let cur = []; let any = false;
      const push = () => { const c = cur; cur = []; if (!c.length) return; if (c.length === 1) L.push({ one: c[0] }); else if (c.length === 2) L.push(c[0] + '/' + c[1]); else if (c.length === 3) L.push(c[0] + ' ' + c[1] + '/' + c[2]); else L.push('#'); };
      for (const t0 of pic) { const t = t0.replace(/[−–]/g, '-').trim(); if (/^a\)?$|^A$/.test(t)) break; if (/^\d+$/.test(t)) cur.push(t); else if (/^\d+\.\d+%?$|^\d+%$/.test(t)) { push(); L.push(t); } else if (/^[+\-×÷=<>]$/.test(t)) { push(); L.push(t); any = true; } else if (/^\?$|^_+$|^□$/.test(t)) { push(); L.push('[]'); } else if (cur.length || L.length) { push(); if (any) break; } }
      push(); if (!any || L.includes('#')) return '';
      const isFr = L.some(x => typeof x === 'string' && /\//.test(x)), at = L.indexOf('=');
      return L.map((x, i) => typeof x === 'string' ? x : isFr && at >= 0 && i > at ? '[]/' + x.one : x.one).join(' ') + (L[L.length - 1] === '=' ? ' []' : '');
    }
    // tokens: { k: 'n', v, t (as written), f: { w, n, d } (a fraction), dec, pct, box (its answer; '' when the page does not give it), at: 'n' | 'd' | 'w' | 'v' (which number is the box) } | { k: 'op', t } | { k: 'w', t }
    const TRX = /(?:(\d+|\[[\d]*\])\s+)?(\d+|\[\d*\]|\?)\/(\d+|\[\d*\]|\?)|\[([^\]]*)\]|(\d[\d,]*(?:\.\d+)?|\.\d+)(\s?%)?|([+\-×÷=<>])|([A-Za-z][A-Za-z'’-]*)|(\S)/g;
    function tokens(s) {
      const out = []; let m; TRX.lastIndex = 0;
      while ((m = TRX.exec(s))) {
        if (m[2] != null) { const N = x => { if (x == null) return { v: 0 }; if (x === '?') return { b: '' }; const z = x.match(/^\[(\d*)\]$/); return z ? { b: z[1], v: z[1] === '' ? null : +z[1] } : { v: +x }; }, w = N(m[1]), n = N(m[2]), d = N(m[3]);
          const bx = [['w', w], ['n', n], ['d', d]].filter(q => q[1].b != null), f = { w: w.v == null ? null : w.v, n: n.v == null ? null : n.v, d: d.v == null ? null : d.v, mix: m[1] != null };
          out.push({ k: 'n', f, v: f.w != null && f.n != null && f.d ? f.w + f.n / f.d : null, box: bx.length ? bx[0][1].b : null, at: bx.map(q => q[0]).join(''), nb: bx.length }); }
        else if (m[4] != null) { const t = m[4].trim(), x = num1(t); out.push(/^[<>=]$/.test(t) ? { k: 'op', t, box: t } : { k: 'n', v: Number.isFinite(x) ? x : null, box: t, at: 'v', nb: 1, dec: /\./.test(t), pct: /^\s*%/.test(s.slice(TRX.lastIndex)) }); if (/^\s*%/.test(s.slice(TRX.lastIndex))) { TRX.lastIndex = s.indexOf('%', TRX.lastIndex) + 1; if (out[out.length - 1].v != null) out[out.length - 1].v /= 100; } }
        else if (m[5] != null) { const v = +m[5].replace(/,/g, ''); out.push({ k: 'n', v: m[6] ? v / 100 : v, t: m[5], dec: /\./.test(m[5]), pct: !!m[6], int: !m[6] && !/\./.test(m[5]) }); }
        else if (m[7] != null) out.push({ k: 'op', t: m[7] });
        else if (m[8] != null) out.push({ k: 'w', t: m[8] });
        else out.push({ k: 'w', t: m[9] });
      }
      return out;
    }
    function num1(t) { const m = String(t).replace(/,/g, '').match(/^(\d+(?:\.\d+)?|\.\d+)(%?)$/); return m ? +m[1] / (m[2] ? 100 : 1) : NaN; }
    // "3 fourths", "one half", "three quarters" -> 3/4 ... ; words such as "a quarter turn" are left alone by the caller
    const wordFr = s => s.replace(WRX, (m, a, b) => { const n = a == null ? null : WN[a.toLowerCase()] || +a, d = WD[b.toLowerCase()]; const pl = /s$|halves/.test(b.toLowerCase()); if (n == null) return pl ? m : ' 1/' + d + ' '; return ' ' + n + '/' + d + ' '; });
    // every value in the lesson's answer
    function values(A) { const t = wordFr(String(A || '')).replace(/(\d+) and (\d+\/\d+)/g, '$1 $2'); const out = []; tokens(t).forEach(x => { if (x.k === 'n' && x.v != null) out.push(x.v); }); return out; }
    /* ---------------- the plans. A row's codes from runs: run(d, W, [['o', 3], ['g', 1]]) */
    const run = (d, W, L) => { let c = ''; (L || []).forEach(([k, n]) => { c += k.repeat(Math.max(0, n)); }); return (c + 'w'.repeat(Math.max(0, d * W - c.length))).slice(0, d * W); };
    const row = (d, W, L, o) => Object.assign({ d, W, c: run(d, W, L) }, o || {});
    const T = (n, d) => d === 1 ? String(n) : n + '/' + d;
    const mx = (c, d) => { const w = Math.floor(c / d), r = c % d; return r ? (w ? w + ' ' : '') + r + '/' + d : String(w); };
    const cntW = (n, d) => n + ' ' + U(d, n);
    const wh = n => n === 1 ? '1 whole' : n + ' wholes';
    const pl = (n, w) => n + ' ' + w + (n === 1 ? '' : 's');
    const O = x => `<span class="dm-o">${x}</span>`, Gr = x => `<span class="dm-g">${x}</span>`, An = x => `<span class="dm-a">${x}</span>`, Bo = x => `<b>${x}</b>`;
    // words -> html: every n/d is stacked, a mixed number never breaks over two lines
    const H = s => String(s).replace(/(\d+) (\d+)\/(\d+)/g, (m, w, n, d) => `<span style="white-space:nowrap">${w}&#8202;${fracHTML(n, d)}</span>`).replace(/(?<![\w/])(\d+|\?)\/(\d+|\?)(?![\w/])/g, (m, n, d) => fracHTML(n, d));
    const end = (why, echo) => TK.EQ.end(why, echo);
    const EQg = x => `<span class="eq-g">${H(x)}</span>`, EQa = (x, on) => on ? `<span class="eq-a">${H(x)}</span>` : TK.EQ.a('', false), EQo = o => TK.EQ.op(o), EQt = t => `<span class="eq-op">${H(t)}</span>`;
    const nums = (n, from) => Array.from({ length: n }, (_, i) => String(i + (from || 1)));
    const cap1 = s => s.charAt(0).toUpperCase() + s.slice(1);
    const okD = d => d >= 1 && d <= 100;

    /* names a shaded fraction: n of d equal parts */
    function pName(n, d, o) {
      o = o || {}; const W = Math.max(1, Math.ceil(n / d)); if (!okD(d) || W > 4 || d > 24) return null;
      const L = [['o', n]], a = n % d === 0 && n ? null : n > d ? `${T(n, d)} = ${mx(n, d)}` : T(n, d);
      const st = [];
      if (n > d) return pToMixed(n, d);
      st.push({ say: `Count all the equal parts: ${Bo(d)}. The bottom number is ${Bo(d)}.`, D: { rows: [row(d, W, L, { pt: nums(d), lab: `?/${d}` })] } });
      st.push({ say: n === 0 ? `Count the shaded parts: ${Bo(0)}. No parts are shaded.` : `Count the shaded parts: ${O(n)}. The top number is ${O(n)}.`, D: { rows: [row(d, W, L, n === d ? { lab: `${n}/${d}`, lc: 'o' } : { pt: nums(n), lab: `?/${d}` })] } });
      const tail = o.tail ? ' ' + o.tail : '';
      st.push({ say: `${n} of the ${d} equal parts ${n === 1 ? 'is' : 'are'} shaded: ${An(T(n, d))}.${n === d ? ` That is ${An('1 whole')}.` : ''}${tail}` + end('Bottom number: all the equal parts. Top number: the shaded parts.', `${Bo(n)} of ${Bo(d)} equal parts is ${Bo(cntW(n, d))}.`), D: { rows: [row(d, W, L, { val: n === d ? `${T(n, d)} = 1` : a || T(n, d) })] } });
      return { kind: 'name', ans: n / d, st, eq: f => EQt('Shaded') + EQo('=') + EQa(T(n, d), f), tr: [{ d, W, n, q: false }] };
    }
    /* shades a fraction the problem gives */
    function pShade(n, d, o) {
      o = o || {}; const W = Math.max(1, Math.ceil(n / d)); if (!okD(d) || W > 4) return null; const f = T(n, d), few = d <= 24;
      const st = [{ say: `Look at ${Bo(f)}. The bottom number is ${Bo(d)}: cut ${W > 1 ? 'each' : 'the'} whole into ${Bo(d)} equal parts.`, D: { rows: [row(d, W, [], { pt: few && W === 1 ? nums(d) : null, lab: f })] } },
        { say: `The top number is ${O(n)}: shade ${O(pl(n, 'part'))}.`, D: { rows: [row(d, W, [['o', n]], { pt: few ? nums(n) : null, lab: f })] } }];
      st.push({ say: `${n > d ? `${cap1(cntW(n, d))} are` : `${n} of the ${d} equal parts ${n === 1 ? 'is' : 'are'}`} shaded. This shows ${An(f)}.${n === d ? ' It is 1 whole.' : ''}${o.tail ? ' ' + o.tail : ''}` + end('Bottom number: how many equal parts. Top number: how many to shade.', n > d ? `${Bo(cntW(d, d))} make 1 whole.` : `${Bo(n)} of ${Bo(d)} equal parts is ${Bo(cntW(n, d))}.`), D: { rows: [row(d, W, [['o', n]], { val: f })] } });
      return { kind: 'shade', ans: n / d, st, eq: x => EQt('Show') + EQg(f) + (x ? EQt('✓') : ''), tr: [{ d, W, n: 0, name: f }] };
    }
    /* how many equal parts are there? */
    function pParts(d, o) {
      o = o || {}; if (d < 2 || d > 24) return null; const n = o.n || 0, L = [['o', n]];
      return { kind: 'parts', ans: d, st: [
        { say: 'Look at the parts. Every part is the same size. They are equal parts.', D: { rows: [row(d, 1, L)] } },
        { say: `Count the parts: 1 to ${d}. Count each part one time.`, D: { rows: [row(d, 1, L, { pt: nums(d) })] } },
        { say: `There are ${An(d + ' equal parts')}. Each part is 1 ${U(d, 1)}.` + end('Equal parts are all the same size.', `${Bo(d)} equal parts: each is ${Bo('1 ' + U(d, 1))}.`), D: { rows: [row(d, 1, L, { pt: nums(d), val: String(d), over: { a: 0, b: d, t: '1 whole', c: 'k' } })] } }],
        eq: f => EQt('Equal parts') + EQo('=') + EQa(String(d), f), tr: [{ d, W: 1, n }] };
    }
    /* d parts make 1 whole */
    function pWhole(d) {
      if (d === 100) return { kind: 'whole', ans: d, st: [
        { say: `1 whole is cut into ${Bo(100)} equal parts. Each part is ${Bo('1 hundredth')}.`, D: { rows: [row(100, 1, [['o', 1]])] } },
        { say: `Each column is 10 hundredths. Count the columns by 10: 10, 20, 30, and so on.`, D: { rows: [row(100, 1, [].concat(...Array.from({ length: 5 }, () => [['o', 10], ['g', 10]])))] } },
        { say: `10 columns of 10: ${An(100)} hundredths make 1 whole.` + end('10 tens is 100, so the whole has 100 equal parts.', `${Bo('100 hundredths')} make ${Bo('1 whole')}.`), D: { rows: [row(100, 1, [['o', 100]], { val: '100/100 = 1' })] } }],
        eq: f => EQg('1 whole') + EQo('=') + EQa('100', f) + EQt('hundredths'), tr: [{ d, W: 1, n: 0, name: '1 whole' }] };
      if (d < 2 || d > 24) return null;
      return { kind: 'whole', ans: d, st: [
        { say: `1 whole is cut into ${U(d, 2)}. Each part is ${Bo(`1/${d}`)}.`, D: { rows: [row(d, 1, [['o', 1]], { pt: [`1/${d}`], over: { a: 0, b: d, t: '1 whole', c: 'k' } })] } },
        { say: `Count the ${U(d, 2)} until the whole is full.`, D: { rows: [row(d, 1, [['o', d]], { pt: nums(d), over: { a: 0, b: d, t: '1 whole', c: 'k' } })] } },
        { say: `${An(d)} ${U(d, d)} make 1 whole: ${d}/${d} = 1.` + end(`The bottom number is ${d}, so the whole has ${d} equal parts.`, `${Bo(cntW(d, d))} make ${Bo('1 whole')}.`), D: { rows: [row(d, 1, [['o', d]], { val: `${d}/${d} = 1`, over: { a: 0, b: d, t: '1 whole', c: 'k' } })] } }],
        eq: f => EQg('1 whole') + EQo('=') + EQa(String(d), f) + EQt(U(d, d)), tr: [{ d, W: 1, n: 0, name: '1 whole' }] };
    }
    /* equivalent fractions: a = {n, d, w}; to: the other bottom number (or top number) of each partner; names: what the box is */
    function pEquiv(L) {
      // L: [{ c, d (parts of the given), D (the new bottom number), form: 'mix' | '' , ask: 'n' | 'd' }]
      if (L.length === 1 && L[0].D === 1 && L[0].c === L[0].d) return Object.assign(pWhole(L[0].d), { ans: null });
      if (!L.length || L.length > 3) return null; const st = [], ans = [], eqs = [], fl = [];
      for (const e of L) { if (!okD(e.d) || !okD(e.D) || e.d === e.D || (e.D % e.d && e.d % e.D)) return null; const C = e.c * e.D / e.d; if (Math.abs(C - Math.round(C)) > 1e-9) return null; e.C = Math.round(C); e.W = Math.max(1, Math.ceil(e.c / e.d)); if (e.W > 4 || e.W * Math.max(e.d, e.D) > 100) return null; }
      const W = Math.max(...L.map(e => e.W)), nt = (e, c, d) => e.form === 'mix' ? mx(c, d) : T(c, d), given = [];
      L.forEach((e, i) => {
        const same = i && L[i - 1].d === e.d && L[i - 1].D === e.D, up = e.D > e.d, k = up ? e.D / e.d : e.d / e.D, a = nt(e, e.c, e.d), b = nt(e, e.C, e.D);
        const r1 = row(e.d, W, [['o', e.c]], { lab: a, lc: 'o' });
        if (!same && !(i && L[i - 1].c * e.d === e.c * L[i - 1].d && e.c === L[i - 1].c)) st.push({ say: `Show ${O(a)}: ${e.d} equal parts${e.W > 1 ? ' in each whole' : ''}, ${pl(e.c, 'part')} shaded.`, D: { rows: [r1] } });
        if (!same) st.push({ say: up ? `Under it, the same size whole. Cut each ${U(e.d, 1)} into ${Bo(k)}: now there are ${Bo(e.D)} equal parts${W > 1 ? ' in each whole' : ''}.` : `Under it, the same size whole. Join the parts in groups of ${Bo(k)}: now there are ${Bo(e.D)} equal parts${W > 1 ? ' in each whole' : ''}.`, D: { rows: [r1, row(e.D, W, [], { cut: up ? k : 0, lab: `?/${e.D}` })] } });
        const r2 = row(e.D, W, [['g', e.C]], { lab: b, lc: 'a', end: true, pt: e.D * W <= 24 && e.C > 1 ? nums(e.C) : null });
        st.push({ say: `${same ? `Now ${O(a)}. ` : ''}Shade the same amount: ${Gr(cntW(e.C, e.D))}. So ${a} = ${An(b)}.`, D: { rows: [r1, r2] } });
        ans.push(e.ask === 'd' ? e.D : e.C); fl.push(T(e.C, e.D)); if (e.form === 'mix') fl.push(T(e.C % e.D, e.D)); eqs.push([a, b]); given.push(e);
      });
      const e = L[L.length - 1], e0 = L[0], k = Math.max(e.D / e.d, e.d / e.D);
      st[st.length - 1].say += end(e.D > e.d ? `Each part is cut into ${k}. The shaded amount does not change.` : `Every ${k} parts are joined. The shaded amount does not change.`, `${Bo(cntW(e.c, e.d))} is the same amount as ${Bo(cntW(e.C, e.D))}.`);
      if (st.length > 6) return null;
      return { kind: 'equiv', ans, full: fl, st, eq: f => eqs.slice(0, 2).map(([a, b]) => EQg(a) + EQo('=') + EQa(b, f)).join('<span style="width:18px"></span>'), tr: [{ d: e0.d, W, n: e0.c, name: nt(e0, e0.c, e0.d) }, { d: e0.D, W, q: true, n: 0, a: e0.C }] };
    }
    /* are two fractions equal? (yes / no, agree) */
    const why2 = (a, b) => { const va = a.v, vb = b.v;
      if (near(va, vb)) return 'The shaded amounts end at the same place.';
      const [L, S] = va > vb ? [a, b] : [b, a];
      if (a.W0 !== b.W0 && a.mix && b.mix) return `Compare the wholes first: ${wh(L.W0)} is more than ${wh(S.W0)}.`;
      if (a.d === b.d) return `The parts are the same size, and ${L.c} parts is more than ${S.c}.`;
      if (a.c === b.c && a.c < Math.min(a.d, b.d)) return `${cap1(U(L.d, 2))} are bigger parts than ${U(S.d, 2)}.`;
      return `The shaded part of ${L.t} is longer.`; };
    const item = (t, d, c, extra) => Object.assign({ t, d, c, v: c / d, W0: Math.floor(c / d), mix: / /.test(t) }, extra || {});
    /* compare two amounts; more: a tail for the last step (True / False, a name) */
    function pCmp(P2, o) {
      // P2: [[a, b], ...] pairs
      o = o || {}; if (!P2.length || P2.length > 3) return null; const st = [], signs = [], eqs = [], all = P2.flat();
      if (all.some(x => !x.d || !(okD(x.d) || (o.dec && x.d === 1000)))) return null; const W = Math.max(1, Math.ceil(Math.max(...all.map(x => x.v)) - 1e-9)); if (W > 5 || all.some(x => W * x.d > (o.dec ? 3000 : 120))) return null;
      P2.forEach(([a, b], i) => {
        const s = near(a.v, b.v) ? '=' : a.v < b.v ? '<' : '>'; signs.push(s); eqs.push([a.t, s, b.t]);
        const ra = row(a.d, W, [['o', a.c]], { lab: a.t, lc: 'o' }), rb = row(b.d, W, [['g', b.c]], { lab: b.t, lc: 'g' });
        const word = s === '=' ? 'is equal to' : s === '<' ? 'is less than' : 'is greater than';
        if (P2.length === 1) { st.push({ say: `Show ${O(a.t)}: ${a.dec ? cntW(a.c, a.d) : `${pl(a.c, 'part')} of size 1/${a.d}`}.`, D: { rows: [ra, row(b.d, W, [], { lab: b.t, lc: 'g' })] } });
          st.push({ say: `Show ${Gr(b.t)} on the same size whole${b.dec ? `: ${cntW(b.c, b.d)}` : `: ${pl(b.c, 'part')} of size 1/${b.d}`}.`, D: { rows: [ra, rb] } }); }
        else st.push({ say: `${i ? 'Next, show' : 'Show'} ${O(a.t)} and ${Gr(b.t)} on the same size whole.`, D: { rows: [ra, rb] } });
        const wy = o.why ? o.why(a, b) : why2(a, b);
        st.push({ say: `${wy} So ${a.t} ${An(s)} ${b.t}.`, D: { rows: [Object.assign({}, ra, { end: true, ring: s === '>' }), Object.assign({}, rb, { end: true, ring: s === '<' })], note: `${a.t} ${s} ${b.t}`, nc: 'a' }, s, a, b, word });
      });
      const l = st[st.length - 1]; l.say = `${o.why ? o.why(l.a, l.b) : why2(l.a, l.b)} So ${l.a.t} ${An(l.s)} ${l.b.t}.${o.tail ? ' ' + o.tail(signs[0]) : ''}` + end('The wholes are the same size, so we can compare the shaded amounts.', `${Bo(l.a.dec ? l.a.t : cntW(l.a.c, l.a.d))} ${l.word} ${Bo(l.b.dec ? l.b.t : cntW(l.b.c, l.b.d))}.`);
      if (st.length > 6) return null;
      return { kind: 'compare', signs, ans: signs, st, eq: f => eqs.slice(0, 2).map(([a, s, b]) => EQg(a) + EQa(s, f) + EQg(b)).join('<span style="width:24px"></span>'), tr: P2[0].map(x => ({ d: x.d, W, n: x.c, name: x.t })) };
    }
    /* order three or more */
    function pOrder(L, up) {
      if (L.length < 3 || L.length > 6) return null; const W = Math.max(1, Math.ceil(Math.max(...L.map(x => x.v)) - 1e-9)); if (W > 8 || L.some(x => W * x.d > (x.d === 1000 && L.length < 5 ? 1000 : x.dec ? 300 : 120))) return null;
      const S = L.slice().sort((a, b) => up ? a.v - b.v : b.v - a.v), cd = (x, i) => i % 2 ? 'g' : 'o', R = (x, i, m) => row(x.d, W, [[cd(x, i), x.c]], Object.assign({ lab: x.t, lc: 'k' }, m));
      const sd = L.every(x => x.d === L[0].d), sn = L.every(x => x.c === L[0].c), idx = L.indexOf(S[0]);
      const how = sd ? `The parts are the same size. ${up ? 'Fewer' : 'More'} shaded parts is ${up ? 'less' : 'more'}.` : sn ? `Each one has ${pl(L[0].c, 'part')}. ${up ? 'Smaller parts make a smaller' : 'Bigger parts make a greater'} fraction.` : `Look where the shading ends.`;
      const wd = up ? 'smallest' : 'greatest', L2 = S.map(x => x.t);
      return { kind: 'order', ans: S.map(x => x.v), seq: true, st: [
        { say: `Show each number on the same size whole: ${L.map(x => x.t).join(', ')}.`, D: { rows: L.map((x, i) => R(x, i)) } },
        { say: `${how} The ${wd} is ${Bo(S[0].t)}.`, D: { rows: L.map((x, i) => R(x, i, i === idx ? { ring: true, end: true } : {})) } },
        { say: `Put them in order, ${up ? 'smallest first' : 'greatest first'}: ${L2.map(An).join(', ')}.` + end(sd ? 'Same size parts: compare the top numbers.' : sn ? 'Same top number: a bigger bottom number means smaller parts.' : 'The wholes are the same size, so we compare the shaded amounts.', sd ? `Same size parts: ${Bo('count the parts')}.` : sn ? `More parts in the whole: ${Bo('smaller parts')}.` : `Same size whole: ${Bo('compare the shading')}.`), D: { rows: S.map(x => R(x, L.indexOf(x), { lc: 'a' })) } }],
        eq: f => EQt(up ? 'Smallest first:' : 'Greatest first:') + L2.map(t => EQa(t, f)).join(''), tr: L.map(x => ({ d: x.d, W, n: x.c, name: x.t })) };
    }
    /* which of these are greater / less than / equal to a number (choices), or the greatest of them */
    function pPick(ref, L, rel) {
      if (!L.length || L.length > 6) return null; const all = [ref].concat(L), W = Math.max(1, Math.ceil(Math.max(...all.map(x => x.v)) - 1e-9)); if (W > 4 || all.some(x => W * x.d > (x.d === 1000 && gridKey && L.length < 5 && all.every(y => DEC10(y.d)) ? 1000 : 100))) return null;
      const hit = L.filter(x => rel === '=' ? near(x.v, ref.v) : rel === '>' ? x.v > ref.v + 1e-9 : x.v < ref.v - 1e-9); if (!hit.length) return null;
      const r0 = row(ref.d, W, [['o', ref.c]], { lab: ref.t, lc: 'o', end: true }), wd = rel === '=' ? 'equal to' : rel === '>' ? 'greater than' : 'less than';
      return { kind: 'pick', ans: hit.map(x => x.v), set: true, st: [
        { say: `Show ${O(ref.t)}. The dashed line marks its end.`, D: { rows: [r0].concat(L.map(x => row(x.d, W, [], { lab: x.t }))) } },
        { say: `Show each choice on the same size whole.`, D: { rows: [r0].concat(L.map(x => row(x.d, W, [['g', x.c]], { lab: x.t }))) } },
        { say: `${rel === '=' ? 'Which ends at the line?' : rel === '>' ? 'Which goes past the line?' : 'Which stops before the line?'} ${hit.map(x => An(x.t)).join(' and ')} ${hit.length === 1 ? 'is' : 'are'} ${wd} ${ref.t}.` + end('The wholes are the same size, so we compare where the shading ends.', `${Bo(cntW(hit[0].c, hit[0].d))} is ${wd} ${Bo(cntW(ref.c, ref.d))}.`), D: { rows: [r0].concat(L.map(x => row(x.d, W, [['g', x.c]], { lab: x.t, lc: hit.includes(x) ? 'a' : 'k', ring: hit.includes(x) }))) } }],
        eq: f => EQa(hit.map(x => x.t).join(' , '), f) + EQt((hit.length === 1 ? 'is ' : 'are ') + wd) + EQg(ref.t), tr: all.map(x => ({ d: x.d, W, n: x.c, name: x.t })) };
    }
    function pMost(L, big) {
      if (L.length < 2 || L.length > 5) return null; const W = Math.max(1, Math.ceil(Math.max(...L.map(x => x.v)) - 1e-9)); if (W > 4 || L.some(x => W * x.d > (x.d === 1000 && gridKey && L.length < 5 && L.every(y => DEC10(y.d)) ? 1000 : 120))) return null;
      const S = L.slice().sort((a, b) => big ? b.v - a.v : a.v - b.v); if (near(S[0].v, S[1].v)) return null; const w = S[0], wd = L.length === 2 ? (big ? 'greater' : 'less') : big ? 'the greatest' : 'the smallest', cd = i => i % 2 ? 'g' : 'o';
      const sd = L.every(x => x.d === L[0].d), sn = L.every(x => x.c === L[0].c);
      return { kind: 'most', ans: [w.v], st: [
        { say: `Each whole is the same size. Cut each one into its equal parts.`, D: { rows: L.map(x => row(x.d, W, [], { lab: x.t })) } },
        { say: `Shade each number: ${L.map(x => x.t).join(', ')}.`, D: { rows: L.map((x, i) => row(x.d, W, [[cd(i), x.c]], { lab: x.t })) } },
        { say: `${L.length === 2 ? why2(L[0], L[1]) : sd ? 'The parts are the same size, so count the shaded parts.' : sn ? 'Fewer equal parts means bigger parts.' : 'Look where the shading ends.'} ${An(w.t)} is ${wd}.` + end(sn && !sd ? 'Same top number: a smaller bottom number means bigger parts.' : 'The wholes are the same size, so we compare the shaded amounts.', `${Bo(cntW(w.c, w.d))} is ${wd}.`), D: { rows: L.map((x, i) => row(x.d, W, [[cd(i), x.c]], { lab: x.t, lc: x === w ? 'a' : 'k', ring: x === w, end: x === w })) } }],
        eq: f => EQt(cap1(wd.replace('the ', '')) + ':') + EQa(w.t, f), tr: L.map(x => ({ d: x.d, W, n: x.c, name: x.t })) };
    }
    /* add with one or more bottom numbers. N: [{ c, d, t }] */
    function pAdd(N, o) {
      o = o || {}; if (N.length < 2 || N.length > 4) return null; const D = N.reduce((a, x) => lcm(a, x.d), 1); if (D < 2 || D > (o.dec || D === 1000 ? 1000 : D === 100 ? 100 : 60)) return null;
      const conv = N.some(x => x.d !== D && x.d !== 1), C = N.map(x => x.c * D / x.d), S = C.reduce((a, b) => a + b, 0), W = Math.max(1, Math.ceil(S / D)); if (W > 8 || W * D > (o.dec || D === 1000 ? 3000 : D === 100 ? 300 : 140) || S === 0) return null;
      const cd = i => i % 2 ? 'g' : 'o', sp = (i, x) => (i % 2 ? Gr : O)(x), rt = o.dec ? decT(S, D) : S % D === 0 || S > D ? (S % D ? `${T(S, D)} = ${mx(S, D)}` : o.mixed ? mx(S, D) : `${T(S, D)} = ${mx(S, D)}`) : T(S, D), rs = o.mixed && S > D && !o.dec ? mx(S, D) : o.dout ? `${T(S, D)} = ${decT(S, D)}` : rt;
      const st = [], ct = (c) => o.dec ? cntW(c, D) : cntW(c, D);
      if (conv) {
        if (N.length > 3) return null;
        st.push({ say: `Show ${N.map((x, i) => sp(i, x.t)).join(' and ')}. The parts are not the same size, so we cannot add yet.`, D: { rows: N.map((x, i) => row(x.d, Math.max(1, Math.ceil(x.c / x.d)), [[cd(i), x.c]], { lab: x.t, lc: cd(i) })) } });
        const ch = N.map((x, i) => x.d === D ? null : `${x.t} = ${mxc(C[i], D, x)}`).filter(Boolean);
        st.push({ say: `Make the parts the same size: ${U(D, 2)}. ${ch.join(' and ')}.`, D: { rows: N.map((x, i) => row(D, Math.max(1, Math.ceil(C[i] / D)), [[cd(i), C[i]]], { cut: x.d === D || x.d === 1 ? 0 : D / x.d, lab: mxc(C[i], D, x), lc: cd(i) })) } });
      }
      const run2 = k => N.slice(0, k).map((x, i) => [cd(i), C[i]]), lt = i => conv ? mxc(C[i], D, N[i]) : N[i].t;
      if (!conv && N.length <= 3) N.forEach((x, i) => st.push({ say: i ? `Add ${sp(i, x.t)}: ${ct(C[i])} more, on the same whole${W > 1 ? 's' : ''}.` : `Show ${sp(0, x.t)}: ${x.d === 1 ? wh(x.c) : ct(C[0])}.`, D: { rows: [row(D, W, run2(i + 1), { pt: null })] } }));
      else st.push({ say: `Put them together on one whole${W > 1 ? ' and then the next' : ''}: ${N.map((x, i) => sp(i, lt(i))).join(' + ')}.`, D: { rows: [row(D, W, run2(N.length))] } });
      const same = `Same size parts: add the top numbers. The bottom number stays ${D}.`;
      st.push({ say: `Count all the ${U(D, 2)}: ${C.join(' + ')} = ${S}. ${N.map((x, i) => lt(i)).join(' + ')} = ${An(rs)}.` + end(o.dec ? `${cap1(U(D, 2))} add with ${U(D, 2)}.` : same, C.length > 2 ? `${C.map(Bo).join(' plus ')} is ${Bo(cntW(S, D))}.` : `${Bo(cntW(C[0], D))} plus ${Bo(cntW(C[1], D))} is ${Bo(cntW(S, D))}.`), D: { rows: [row(D, W, run2(N.length), { pt: D * W <= 24 ? nums(S) : null, val: rs })], rr: rs.length > 9 ? 0.24 : 0 } });
      if (st.length > 5) return null;
      return { kind: conv ? 'add-unlike' : 'add', ans: S / D, st, eq: f => N.map(x => EQg(x.t)).join(EQo('+')) + EQo('=') + EQa(rs, f), tr: N.map(x => ({ d: x.d === 1 ? D : x.d, W: Math.max(1, Math.ceil(x.c / x.d)), n: x.d === 1 ? x.c * D : x.c, name: x.t })).concat([{ d: D, W, q: true, n: 0, a: S }]), J: true };
    }
    const mxc = (c, d, x) => x && x.dec ? decT(c, d) : x && x.mix && c > d ? mx(c, d) : T(c, d);
    const decT = (c, d) => { const p = d === 10 ? 1 : d === 100 ? 2 : d === 1000 ? 3 : 0; return p ? (c / d).toFixed(p) : String(c / d); };
    function pSub(a, b, o) {
      o = o || {}; const D = lcm(a.d, b.d); if (D < 2 || D > (o.dec ? 1000 : 60)) return null; const ca = a.c * D / a.d, cb = b.c * D / b.d, S = ca - cb, W = Math.max(1, Math.ceil(ca / D)); if (o.on) return pMiss(b, a, o); if (S < 0 || cb === 0 || W > 10 || W * D > (o.dec ? 3000 : 140)) return null;
      const conv = (a.d !== D && a.d !== 1) || (b.d !== D && b.d !== 1), la = conv ? mxc(ca, D, a) : a.t, lb = conv ? mxc(cb, D, b) : b.t, rt = a.pct && b.pct ? S + '%' : o.dec ? decT(S, D) : S % D === 0 ? String(S / D) : S > D ? (o.mixed ? mx(S, D) : `${T(S, D)} = ${mx(S, D)}`) : T(S, D), st = [], R0 = row(D, W, [['o', ca]]);
      if (conv) { st.push({ say: `Show ${O(a.t)} and ${Gr(b.t)}. The parts are not the same size.`, D: { rows: [row(a.d, W, [['o', a.c]], { lab: a.t, lc: 'o' }), row(b.d, W, [['g', b.c]], { lab: b.t, lc: 'g' })] } });
        st.push({ say: `Make the parts the same size: ${U(D, 2)}. ${[[a, ca], [b, cb]].filter(q => q[0].d !== D && q[0].d !== 1).map(q => `${q[0].t} = ${mxc(q[1], D, q[0])}`).join(' and ')}.`, D: { rows: [row(D, W, [['o', ca]], { lab: la, lc: 'o', cut: a.d === D ? 0 : D / a.d }), row(D, W, [['g', cb]], { lab: lb, lc: 'g', cut: b.d === D ? 0 : D / b.d })] } }); }
      else st.push({ say: a.d === 1 ? `Show ${O(wh(a.c))}. Cut ${a.c === 1 ? 'it' : 'each one'} into ${U(D, 2)}: ${a.t} = ${O(T(ca, D))}.` : `Show ${O(a.t)}: ${cntW(ca, D)}.`, D: { rows: [Object.assign({}, R0, { pt: D * W <= 24 ? nums(ca) : null })] } });
      st.push({ say: `Take away ${b.L ? b.L.map(O).join(' and ') : O(lb)}: cross out ${cntW(cb, D)}.`, D: { rows: [row(D, W, [['o', S], ['x', cb]])] } });
      st.push({ say: `Count what is left: ${An(cntW(S, D))}. ${la} − ${b.L ? b.L.join(' − ') : lb} = ${An(rt)}.` + end(o.dec ? `Take ${U(D, 2)} from ${U(D, 2)}.` : `Same size parts: take away the top numbers. The bottom number stays ${D}.`, `${Bo(cntW(ca, D))} minus ${Bo(cntW(cb, D))} is ${Bo(cntW(S, D))}.`), D: { rows: [row(D, W, [['o', S], ['x', cb]], { pt: D * W <= 24 ? nums(S) : null, val: rt })] } });
      return { kind: conv ? 'sub-unlike' : a.d === 1 ? 'sub-whole' : 'sub', ans: S / D, st, eq: f => EQg(a.t) + (b.L || [b.t]).map(t => EQo('-') + EQg(t)).join('') + EQo('=') + EQa(rt, f), tr: conv ? [{ d: a.d, W, n: a.c, name: a.t }, { d: b.d, W, n: b.c, name: b.t }] : [{ d: D, W, n: ca, name: a.t }] };
    }
    /* a + ? = t (make a whole when t = 1) */
    function pMiss(a, t, o) {
      o = o || {}; if (t.mix && a.d === 1 && a.t === a.c + '/1') a = Object.assign({}, a, { t: String(a.c) });      // a whole beside a mixed number is written 3, not 3/1
      const D = lcm(a.d, t.d); if (D < 2 || D > (o.dec || D === 1000 ? 1000 : 100)) return null; const ca = a.c * D / a.d, ct = t.c * D / t.d, S = ct - ca, W = Math.max(1, Math.ceil(ct / D)); if (S <= 0 || W > 8 || W * D > (o.dec || D === 1000 ? 3000 : 140)) return null;
      const one = near(t.v, 1), rt = o.dec ? decT(S, D) : S % D ? (S > D && (t.mix || a.mix || t.d === 1) ? mx(S, D) : T(S, D)) : t.d > 1 && !t.mix && !a.mix ? T(S, D) : String(S / D), tt = one ? '1 whole' : t.t, conv = a.d !== D && a.d !== 1;
      const goal = one ? `1 whole is ${o.dec ? `${D} ${U(D, D)}` : T(D, D)}` : `${t.t} is ${cntW(ct, D)}`, few = D * W <= 24;
      return { kind: one ? 'make-whole' : 'missing', ans: S / D, st: [
        { say: `Show ${O(a.t)}: ${cntW(ca, D)}${conv ? ` (${a.t} = ${T(ca, D)})` : ''}.`, D: { rows: [row(D, W, [['o', ca]], { pt: few ? nums(ca) : null })] } },
        { say: `${goal}. Fill the empty parts in green up to ${tt}.`, D: { rows: [row(D, W, [['o', ca], ['g', S]], { over: { a: 0, b: ct, t: tt, c: 'k' } })] } },
        { say: `Count the green parts: ${Gr(cntW(S, D))}. ${a.t} + ${An(rt)} = ${t.t}.` + end(one ? `The whole has ${D} equal parts: ${ca} + ${S} = ${D}.` : `${ca} + ${S} = ${ct}.`, `${Bo(cntW(ca, D))} plus ${Bo(cntW(S, D))} is ${Bo(one ? '1 whole' : cntW(ct, D))}.`), D: { rows: [row(D, W, [['o', ca], ['g', S]], { pt: few ? Array(ca).fill('').concat(nums(S)) : null, over: { a: 0, b: ct, t: tt, c: 'k' }, val: rt })] } }],
        eq: f => (o.rev ? EQa(rt, f) + EQo('+') + EQg(a.t) : EQg(a.t) + EQo('+') + EQa(rt, f)) + EQo('=') + EQg(t.t), tr: [{ d: D, W, n: ca, name: a.t }] };
    }
    /* a - ? = r : what was taken away */
    function pTook(a, r) {
      const D = lcm(a.d, r.d); if (D < 2 || D > 60) return null; const ca = a.c * D / a.d, cr = r.c * D / r.d, S = ca - cr, W = Math.max(1, Math.ceil(ca / D)); if (S <= 0 || W > 4 || W * D > 100) return null; const rt = S % D ? T(S, D) : String(S / D);
      return { kind: 'took', ans: S / D, st: [
        { say: `Show ${O(a.t)}: ${cntW(ca, D)}.`, D: { rows: [row(D, W, [['o', ca]], { pt: D * W <= 24 ? nums(ca) : null })] } },
        { say: `Keep ${O(r.t)}: ${cntW(cr, D)}. Cross out the rest.`, D: { rows: [row(D, W, [['o', cr], ['x', S]])] } },
        { say: `Count the crossed out parts: ${An(cntW(S, D))}. ${a.t} − ${An(rt)} = ${r.t}.` + end(`${ca} − ${S} = ${cr}. The parts are the same size.`, `${Bo(cntW(ca, D))} minus ${Bo(cntW(S, D))} is ${Bo(cntW(cr, D))}.`), D: { rows: [row(D, W, [['o', cr], ['x', S]], { val: rt, took: true })] } }],
        eq: f => EQg(a.t) + EQo('-') + EQa(rt, f) + EQo('=') + EQg(r.t), tr: [{ d: D, W, n: ca, name: a.t }] };
    }
    /* a fraction times a whole number (in simplest form when the problem asks for it, or when a choice is written so) */
    let QT = ''; const SIMPLE = v => /simplest form/i.test(QT) || new RegExp(`[({ ]${v}\\}`).test(QT);
    function pMul(f, n, o) {
      o = o || {}; if (n < 2 || n > 12 || f.c < 1 || f.d < 2) return null; const S = f.c * n, W = Math.max(1, Math.ceil(S / f.d)); if (W > 8 || W * f.d > 100) return null;
      const L = Array.from({ length: n }, (_, i) => [i % 2 ? 'g' : 'o', f.c]), a = o.first === 'n' ? `${n} × ${f.t}` : `${f.t} × ${n}`, rt = S % f.d ? (S > f.d ? (o.mixed || f.mix ? mx(S, f.d) : `${T(S, f.d)} = ${mx(S, f.d)}`) : T(S, f.d)) : `${T(S, f.d)} = ${S / f.d}`, few = W * f.d <= 24, g = gcd(S, f.d), sm = g > 1 && S % f.d ? mx(S / g, f.d / g) : '', rs = sm && SIMPLE(sm) ? `${rt} = ${sm}` : rt;
      return { kind: 'multiply', ans: S / f.d, st: [
        { say: `${a} means ${Bo(n)} groups of ${O(f.t)}. Show 1 group: ${cntW(f.c, f.d)}.`, D: { rows: [row(f.d, W, L.slice(0, 1))] } },
        { say: `Show all ${Bo(n)} groups, one after the other: orange, green, orange ...`.replace(n === 2 ? ', orange ...' : '~', n === 2 ? '' : '~'), D: { rows: [row(f.d, W, L)] } },
        { say: `Count the ${U(f.d, 2)}: ${n} × ${f.c} = ${S}. So ${a} = ${An(rs)}.` + end(`${n} groups of ${cntW(f.c, f.d)} is ${cntW(S, f.d)}. The size of the parts does not change.`, `${Bo(n)} groups of ${Bo(cntW(f.c, f.d))} is ${Bo(cntW(S, f.d))}.`), D: { rows: [row(f.d, W, L, { pt: few ? nums(S) : null, val: rs })] } }],
        eq: x => (o.first === 'n' ? EQg(String(n)) + EQo('*') + EQg(f.t) : EQg(f.t) + EQo('*') + EQg(String(n))) + EQo('=') + EQa(rs, x), tr: [{ d: f.d, W, n: f.c, name: '1 group' }] };
    }
    /* a fraction times a fraction: 3/4 × 2/3 is 3/4 of 2/3. Every part of the second one is cut, and some of each piece is taken */
    function pTimes(f, g, o) {
      const D = f.d * g.d, W = Math.max(1, Math.ceil(g.c / g.d)), S = f.c * g.c; if (f.d < 2 || g.d < 2 || f.c < 1 || g.c < 1 || f.c >= f.d || W > 3 || W * D > 72) return null;
      const take = [].concat(...Array.from({ length: g.c }, () => [['g', f.c], ['o', f.d - f.c]])), k = gcd(S, D), lo = k > 1 ? mx(S / k, D / k) : '', big = S > D ? mx(S, D) : '', rt = [T(S, D)].concat(lo || big || []).join(' = '), imp = g.mix ? ` It is ${O(T(g.c, g.d))}.` : '';
      return { kind: 'times-fraction', ans: S / D, st: [
        { say: `${f.t} × ${g.t} means ${Gr(f.t)} of ${O(g.t)}. Show ${O(g.t)}.${imp}`, D: { rows: [row(g.d, W, [['o', g.c]], { val: g.mix ? T(g.c, g.d) : g.t })] } },
        { say: `Cut every part into ${Bo(f.d)}. Now 1 whole has ${g.d} × ${f.d} = ${Bo(D)} equal parts.`, D: { rows: [row(D, W, [['o', g.c * f.d]], { cut: f.d })] } },
        { say: `Take ${Gr(f.c)} of every ${f.d} parts: ${f.c} × ${g.c} = ${Gr(S)} parts.`, D: { rows: [row(D, W, take)] } },
        { say: `${S} of the ${U(D, 2)}. So ${f.t} × ${g.t} = ${An(rt)}.` + end(`Multiply the top numbers: ${f.c} × ${g.c}. Multiply the bottom numbers: ${f.d} × ${g.d}.`, `${Bo(cntW(f.c, f.d))} of ${Bo(cntW(g.c, g.d))} is ${Bo(cntW(S, D))}.`), D: { rows: [row(D, W, take, { val: rt })] } }],
        eq: x => EQg(f.t) + EQo('*') + EQg(g.t) + EQo('=') + EQa(rt, x), tr: [{ d: g.d, W, n: g.c, name: g.t }] };
    }
    /* sharing wholes: 3 ÷ 4 = 3/4. Every whole is cut into 4, and one person gets 1 part of each */
    function pShare(a, b) {
      if (a < 1 || a >= b || b > 12 || a > 8) return null; const one = [].concat(...Array.from({ length: a }, () => [['o', 1], ['w', b - 1]])), r = T(a, b);
      return { kind: 'share-wholes', ans: a / b, st: [
        { say: `${a} ÷ ${b} means: share ${O(wh(a))} between ${Bo(b)}. Show ${wh(a)}.`, D: { rows: [row(1, a, [['o', a]])] } },
        { say: `Cut ${a === 1 ? 'the whole' : 'each whole'} into ${Bo(b)} equal parts: ${U(b, 2)}.`, D: { rows: [row(b, a, [['o', a * b]], { cut: b })] } },
        { say: `One share gets 1 part ${a === 1 ? 'of it' : 'from each whole'}: ${cntW(a, b)}. So ${a} ÷ ${b} = ${An(r)}.` + end(`The top number is what we share. The bottom number is how many shares.`, `${Bo(a)} shared by ${Bo(b)} is ${Bo(cntW(a, b))}.`), D: { rows: [row(b, a, one, { val: r })] } }],
        eq: x => EQg(String(a)) + EQo('/') + EQg(String(b)) + EQo('=') + EQa(r, x), tr: [{ d: 1, W: a, n: a, name: String(a) }] };
    }
    /* repeated groups backwards: n/d is ? groups of u/d */
    function pGroups(c, d, u) {
      if (c % u || c > 12 || d > 24) return null; const n = c / u, W = Math.max(1, Math.ceil(c / d)); if (W > 4) return null; const L = Array.from({ length: n }, (_, i) => [i % 2 ? 'g' : 'o', u]);
      return { kind: 'groups', ans: n, st: [
        { say: `Show ${O(T(c, d))}: ${cntW(c, d)}.`, D: { rows: [row(d, W, [['o', c]])] } },
        { say: `One group is ${Bo(T(u, d))}. Color the groups: orange, then green.`, D: { rows: [row(d, W, L, { pt: u === 1 ? Array(c).fill(`1/${d}`) : null })] } },
        { say: `Count the groups: ${An(n)}. ${T(c, d)} is ${An(n)} groups of ${T(u, d)}.` + end(`${n} × ${T(u, d)} = ${T(c, d)}.`, `${Bo(cntW(c, d))} is ${Bo(n)} groups of ${Bo(cntW(u, d))}.`), D: { rows: [row(d, W, L, { pt: u === 1 ? nums(n) : null, val: String(n) })] } }],
        eq: f => EQg(T(c, d)) + EQo('=') + EQa(String(n), f) + EQo('*') + EQg(T(u, d)), tr: [{ d, W, n: c, name: T(c, d) }] };
    }
    /* a whole number divided by 1/d */
    function pDivW(n, f) {
      if (n < 1 || n > 6 || f.d < 2 || n * f.d > 60 || (n * f.d) % f.c) return null; const q = n * f.d / f.c; if (f.c > 1 && q > 12) return null; const L = Array.from({ length: q }, (_, i) => [i % 2 ? 'g' : 'o', f.c]);
      return { kind: 'divide-whole', ans: q, st: [
        { say: `${n} ÷ ${f.t} asks: how many ${O(f.t)}s are in ${n}? Show ${wh(n)}.`, D: { rows: [row(1, n, [], { })] } },
        { say: `Cut each whole into ${Bo(f.d)} equal parts: ${U(f.d, 2)}.`, D: { rows: [row(f.d, n, L.slice(0, 1), {})] } },
        { say: f.c === 1 ? `Count the ${U(f.d, 2)}: ${n} × ${f.d} = ${An(q)}. So ${n} ÷ ${f.t} = ${An(q)}.` : `Count the groups of ${f.t}: ${An(q)}. So ${n} ÷ ${f.t} = ${An(q)}.`, D: { rows: [row(f.d, n, L, { pt: f.c === 1 && n * f.d <= 36 ? nums(q) : null, val: String(q) })] } }].map((s, i) => { if (i === 2) s.say += end(f.c === 1 ? `Each whole has ${f.d} ${U(f.d, 2)}, and there are ${wh(n)}.` : `${q} × ${f.t} = ${n}.`, `${Bo(q)} ${f.c === 1 ? U(f.d, 2) : `groups of ${cntW(f.c, f.d)}`} are in ${Bo(n)}.`); return s; }),
        eq: x => EQg(String(n)) + EQo('/') + EQg(f.t) + EQo('=') + EQa(String(q), x), tr: [{ d: f.d, W: n, n: 0, name: String(n) }] };
    }
    /* a decimal divided by a decimal (0.48 ÷ 0.12): the same small parts, ringed in groups */
    function pDecDiv(a, b) {
      const d = Math.max(a.d, b.d), n = a.c * d / a.d, m = b.c * d / b.d; if (![10, 100].includes(d) || b.d === 1 || n < 1 || m < 1 || n % m) return null;
      const q = n / m, W = Math.ceil(n / d); if (q > 12 || W > 2) return null; const L = Array.from({ length: q }, (_, i) => [i % 2 ? 'g' : 'o', m]), at = a.t, bt = b.t;
      return { kind: 'divide-decimal', ans: q, st: [
        { say: `${at} ÷ ${bt} asks: how many groups of ${O(bt)} are in ${at}? Shade ${O(cntW(n, d))}.`, D: { rows: [row(d, W, [['o', n]])] } },
        { say: `One group is ${bt}: ${O(cntW(m, d))}.`, D: { rows: [row(d, W, [['o', m], ['w', n - m]])] } },
        { say: `Count the groups: ${n} ÷ ${m} = ${An(q)}. So ${at} ÷ ${bt} = ${An(q)}.` + end('Both numbers use the same small parts, so we count groups.', `${Bo(q)} groups of ${bt} make ${at}.`), D: { rows: [row(d, W, L, { val: String(q) })] } }],
        eq: x => EQg(at) + EQo('/') + EQg(bt) + EQo('=') + EQa(String(q), x), tr: [{ d, W, n, name: at }] };
    }
    /* a fraction divided by a whole number: every part is cut in n */
    function pDivF(f, n) {
      if (n < 2 || n > 12 || f.c < 1 || f.c > f.d || f.d * n > 72) return null;
      if (f.c % n === 0) { const q = f.c / n, L = Array.from({ length: n }, (_, i) => [i % 2 ? 'g' : 'o', q]);
        return { kind: 'divide-fraction', ans: q / f.d, st: [
          { say: `Show ${O(f.t)}: ${cntW(f.c, f.d)}.`, D: { rows: [row(f.d, 1, [['o', f.c]], { pt: nums(f.c) })] } },
          { say: `Share the ${f.c} parts into ${Bo(n)} equal groups.`, D: { rows: [row(f.d, 1, L)] } },
          { say: `Each group has ${f.c} ÷ ${n} = ${q}: ${An(cntW(q, f.d))}. So ${f.t} ÷ ${n} = ${An(T(q, f.d))}.` + end('The parts stay the same size. We share how many there are.', `${Bo(cntW(f.c, f.d))} shared by ${Bo(n)} is ${Bo(cntW(q, f.d))}.`), D: { rows: [row(f.d, 1, L.map((x, i) => i ? ['x', q] : x).map(x => x[0] === 'x' ? ['w', q] : x), { pt: nums(q), val: T(q, f.d) })] } }],
          eq: x => EQg(f.t) + EQo('/') + EQg(String(n)) + EQo('=') + EQa(T(q, f.d), x), tr: [{ d: f.d, W: 1, n: f.c, name: f.t }] }; }
      const D = f.d * n, C = f.c * n, one = []; for (let i = 0; i < f.c; i++) { one.push(['o', 1]); one.push(['x', n - 1]); }
      const lite = one.map(([k, v]) => [k === 'x' ? 'w' : k, v]);
      return { kind: 'divide-fraction', ans: f.c / D, st: [
        { say: `Show ${O(f.t)}: ${cntW(f.c, f.d)}.`, D: { rows: [row(f.d, 1, [['o', f.c]])] } },
        { say: `Share it by ${n}: cut every part into ${Bo(n)}. Now the whole has ${f.d} × ${n} = ${Bo(D)} equal parts.`, D: { rows: [row(D, 1, [['o', C]], { cut: n })] } },
        { say: `One share is ${f.c === 1 ? '1 part' : `1 part from each piece: ${pl(f.c, 'part')}`} of ${D}. So ${f.t} ÷ ${n} = ${An(T(f.c, D))}.` + end(`Cutting each part into ${n} makes ${n} times as many parts.`, `${Bo(cntW(f.c, f.d))} shared by ${Bo(n)} is ${Bo(cntW(f.c, D))}.`), D: { rows: [row(D, 1, lite, { val: T(f.c, D) })] } }],
        eq: x => EQg(f.t) + EQo('/') + EQg(String(n)) + EQo('=') + EQa(T(f.c, D), x), tr: [{ d: f.d, W: 1, n: f.c, name: f.t }] };
    }
    /* a fraction of an amount */
    const fmtN = v => { const x = Math.round(v * 1000) / 1000; return x >= 1000 && Number.isInteger(x) ? x.toLocaleString('en-US') : String(x); };
    function pOf(n, d, tot, u) {
      if (d < 2 || d > 20 || n < 1 || n > d || !(tot > 0)) return null; const p = tot / d; if (Math.abs(p * 100 - Math.round(p * 100)) > 1e-6) return null; const a = p * n, ut = x => u === 'QR' ? 'QR ' + fmtN(x) : u ? fmtN(x) + ' ' + u : fmtN(x), P = Array(d).fill(fmtN(p));
      const ov = { a: 0, b: d, t: ut(tot), c: 'k' }, st = [
        { say: `The whole is ${Bo(ut(tot))}. The bottom number is ${Bo(d)}: cut it into ${Bo(d)} equal parts.`, D: { rows: [row(d, 1, [], { over: ov })] } },
        { say: `Find 1 part: ${fmtN(tot)} ÷ ${d} = ${Bo(fmtN(p))}. Every part is ${fmtN(p)}.`, D: { rows: [row(d, 1, [], { over: ov, pt: P })] } },
        { say: `The top number is ${O(n)}: take ${pl(n, 'part')}. ${n === 1 ? '' : `${n} × ${fmtN(p)} = ${fmtN(a)}. `}${T(n, d)} of ${fmtN(tot)} = ${An(ut(a))}.` + end(`${fmtN(tot)} is shared into ${d} equal parts. We take ${n}.`, n === 1 ? `${Bo('1 ' + U(d, 1))} of ${Bo(fmtN(tot))} is ${Bo(fmtN(a))}.` : `${Bo('1 ' + U(d, 1))} is ${Bo(fmtN(p))}, so ${Bo(cntW(n, d))} is ${Bo(fmtN(a))}.`), D: { rows: [row(d, 1, [['o', n]], { over: ov, pt: P, under: { a: 0, b: n, t: ut(a), c: 'a' } })] } }];
      return { kind: 'of-amount', ans: a, st, eq: f => EQg(T(n, d)) + EQt('of') + EQg(ut(tot)) + EQo('=') + EQa(ut(a), f), tr: [{ d, W: 1, n: 0, name: T(n, d) }] };
    }
    /* n/d of the whole is part: find the whole */
    function pFindW(n, d, part) {
      const p = part / n; if (d < 2 || d > 20 || n < 1 || n > d || Math.abs(p * 100 - Math.round(p * 100)) > 1e-6) return null; const tot = p * d;
      return { kind: 'find-whole', ans: tot, st: [
        { say: `${O(T(n, d))} of the whole is ${O(fmtN(part))}. The whole has ${Bo(d)} equal parts.`, D: { rows: [row(d, 1, [['o', n]], { under: { a: 0, b: n, t: fmtN(part), c: 'o' }, over: { a: 0, b: d, t: '?', c: 'q' } })] } },
        { say: n === 1 ? `1 part is ${Bo(fmtN(p))}, so every part is ${Bo(fmtN(p))}.` : `Find 1 part: ${fmtN(part)} ÷ ${n} = ${Bo(fmtN(p))}. Every part is ${fmtN(p)}.`, D: { rows: [row(d, 1, [['o', n]], { pt: Array(d).fill(fmtN(p)), under: { a: 0, b: n, t: fmtN(part), c: 'o' }, over: { a: 0, b: d, t: '?', c: 'q' } })] } },
        { say: `The whole is ${d} parts: ${d} × ${fmtN(p)} = ${An(fmtN(tot))}.` + end(`All ${d} parts are the same size, so the whole is ${d} times 1 part.`, `${Bo(d)} parts of ${Bo(fmtN(p))} is ${Bo(fmtN(tot))}.`), D: { rows: [row(d, 1, [['o', n], ['g', d - n]], { pt: Array(d).fill(fmtN(p)), under: { a: 0, b: n, t: fmtN(part), c: 'o' }, over: { a: 0, b: d, t: fmtN(tot), c: 'a' } })] } }],
        eq: f => EQg(T(n, d)) + EQt('of') + EQa(fmtN(tot), f) + EQo('=') + EQg(fmtN(part)), tr: [{ d, W: 1, n, name: T(n, d) }] };
    }
    /* improper fraction <-> mixed number */
    function pToMixed(c, d) {
      const W = Math.ceil(c / d), w = Math.floor(c / d), r = c % d; if (d < 2 || W > 8 || W * d > 100 || c < d) return null; const L = []; for (let k = 0; k < w; k++) L.push(['o', d]); L.push(['g', r]);
      return { kind: 'to-mixed', ans: c / d, st: [
        { say: `Show ${O(T(c, d))}: ${cntW(c, d)}.`, D: { rows: [row(d, W, [['o', c]], { pt: W * d <= 24 ? nums(c) : null })] } },
        { say: `${T(d, d)} is 1 whole. Count the full wholes: ${O(wh(w))}.${r ? ` Then ${Gr(cntW(r, d))} left.` : ' Nothing is left.'}`, D: { rows: [row(d, W, L, { over: { a: 0, b: w * d, t: wh(w), c: 'o' } })] } },
        { say: `${c} ÷ ${d} = ${w}${r ? ` with ${r} left` : ''}. So ${T(c, d)} = ${An(mx(c, d))}.` + end(`Every ${cntW(d, d)} make 1 whole.`, `${Bo(cntW(c, d))} is ${Bo(wh(w))}${r ? ` and ${Bo(cntW(r, d))}` : ''}.`), D: { rows: [row(d, W, L, { over: { a: 0, b: w * d, t: wh(w), c: 'o' }, val: mx(c, d) })] } }],
        eq: f => EQg(T(c, d)) + EQo('=') + EQa(mx(c, d), f), tr: [{ d, W, n: c, name: T(c, d) }] };
    }
    function pToImproper(w, n, d) {
      const c = w * d + n, W = Math.ceil(c / d); if (d < 2 || w < 1 || W > 8 || W * d > 100) return null; const t = n ? `${w} ${n}/${d}` : String(w);
      return { kind: 'to-improper', ans: c / d, st: [
        { say: `Show ${O(t)}: ${wh(w)}${n ? ` and ${Gr(cntW(n, d))}` : ''}.`, D: { rows: [Object.assign(row(d, W, [['o', w * d], ['g', n]]), { over: { a: 0, b: w * d, t: wh(w), c: 'o' } })] } },
        n ? { say: `Each whole is ${T(d, d)}. ${wh(w)}: ${w} × ${d} = ${Bo(cntW(w * d, d))}.`, D: { rows: [row(d, W, [['o', w * d], ['g', n]], { pt: W * d <= 24 ? nums(w * d) : null, over: { a: 0, b: w * d, t: `${w * d}/${d}`, c: 'o' } })] } } : { say: `Cut each whole into ${Bo(d)} equal parts. 1 whole is ${Bo(cntW(d, d))}.`, D: { rows: [row(d, W, [['o', w * d]], { pt: W * d <= 24 ? nums(d) : null, over: w > 1 ? { a: 0, b: d, t: '1 whole', c: 'o' } : null })] } },
        { say: `${n ? `Add the ${n} more: ${w * d} + ${n} = ${c}. ` : w > 1 ? `${wh(w)}: ${w} × ${d} = ${c}. ` : `Count all the ${U(d, 2)}: ${c}. `}So ${t} = ${An(T(c, d))}.` + end(`Count every ${U(d, 1)}: the full wholes first${n ? ', then the rest' : ''}.`, `${Bo(wh(w))}${n ? ` and ${Bo(cntW(n, d))}` : ''} is ${Bo(cntW(c, d))}.`), D: { rows: [row(d, W, [['o', w * d], ['g', n]], { pt: W * d <= 24 ? nums(c) : null, val: T(c, d) })] } }],
        eq: f => EQg(t) + EQo('=') + EQa(T(c, d), f), tr: [{ d, W, n: c, name: t }] };
    }
    /* tenths, hundredths, thousandths: a fraction, a decimal and a percent are one amount. from / to: 'f' 'd' 'p' 'w' (words) */
    function pDec(c, d, from, to, o) {
      o = o || {}; if (![10, 100, 1000].includes(d) || c < 0) return null; const W = Math.max(1, Math.ceil(c / d)); if (W > 3 || (d === 1000 && W > 2)) return null;
      const FT = { f: T(c, d), d: decT(c, d), p: fmtN(c * 100 / d) + '%', w: cntW(c, d) }; const a = o.at || FT[from], b = o.bt || FT[to]; if (a === b) return null;
      const place = d === 10 ? '1 place' : d === 100 ? '2 places' : '3 places', w = Math.floor(c / d), rs = c - w * d;
      const s3 = to === 'd' ? `${cntW(c, d)} is ${T(c, d)}. As a decimal, ${U(d, 2)} are ${place} after the point: ${An(b)}.` : to === 'p' ? `Percent means out of 100. ${T(fmtN(c * 100 / d), 100)} is ${An(b)}.` : to === 'w' ? `The shaded amount is ${An(b)}.` : `The shaded amount is ${cntW(c, d)}: ${An(b)}.`;
      const why = to === 'p' || from === 'p' ? 'The whole is 100 percent: 100 equal parts.' : `The whole is cut into ${d} equal parts, so each part is 1 ${U(d, 1)}.`;
      return { kind: 'decimal', ans: c / d, st: [
        { say: `1 whole is cut into ${Bo(d)} equal parts. Each part is 1 ${U(d, 1)}${from === 'p' || to === 'p' ? (d === 100 ? ': 1%' : `: ${100 / d}%`) : ''}.`, D: { rows: [row(d, W, [['o', from === 'pic' ? c : 1]])] } },
        { say: from === 'pic' ? `Count the shaded parts: ${O(cntW(c, d))}.${d >= 100 && rs >= 10 ? ` Each full column is ${d / 10}.${d === 100 && rs % 10 ? ` Then ${Gr(rs % 10 + ' more')}.` : ''}` : ''}` : `Show ${O(a)}: shade ${O(cntW(c, d))}.${w ? ` That is ${wh(w)}${rs ? ` and ${cntW(rs, d)}` : ''}.` : d === 100 && rs >= 10 ? ` That is ${pl(Math.floor(rs / 10), 'full column')}${rs % 10 ? ` and ${rs % 10} more` : ''}.` : ''}`, D: { rows: [from === 'pic' ? row(d, W, d === 100 && rs >= 10 && rs % 10 ? [['o', c - rs % 10], ['g', rs % 10]] : [['o', c]], d === 10 ? { pt: Array.from({ length: c }, (_, i) => String(i + 1)) } : { val: cntW(c, d), vc: 'o' }) : row(d, W, [['o', c]], { lab: a, lc: 'o' })] } },
        { say: s3 + end(why, `${Bo(FT.w)} is ${Bo(to === 'w' ? a : b)}.`), D: { rows: [row(d, W, [['o', c]], { lab: from === 'pic' ? null : `${a} =`, lc: 'o', val: b })] } }],
        eq: f => (from === 'pic' ? EQt('Shaded') : EQg(a)) + EQo('=') + EQa(b, f), tr: [{ d, W, n: from === 'pic' ? c : 0, name: a }] };
    }
    /* a fraction whose bottom number is not 10 or 100, as a decimal or a percent: first the same amount in tenths or hundredths */
    function pConv(n, d, to, o) {
      o = o || {}; const D = [10, 100, 1000].find(x => x % d === 0 && (to !== 'p' || x === 100)); if (!D || D === 1000 || d === D) return null; const k = D / d, c = n * k; if (c > 3 * D) return null; const W = Math.max(1, Math.ceil(c / D)), b = to === 'p' ? c * 100 / D + '%' : decT(c, D), a = T(n, d), r1 = row(d, W, [['o', n]], { lab: a, lc: 'o' });
      return { kind: 'convert', ans: c / D, bars: true, st: [
        { say: `Show ${O(a)}: ${d} equal parts, ${n} shaded.`, D: { rows: [r1] } },
        { say: `Cut each part into ${Bo(k)}: ${d} × ${k} = ${Bo(D)} equal parts. The amount is the same: ${n} × ${k} = ${Gr(c)}. So ${a} = ${Gr(T(c, D))}.`, D: { rows: [r1, row(D, W, [['g', c]], { lab: T(c, D), lc: 'g', end: true })] } },
        { say: (to === 'p' ? `Percent means out of 100. ${T(c, D)} is ${An(b)}.` : `${cntW(c, D)} as a decimal is ${An(b)}.`) + end(to === 'p' ? 'Percent means parts out of 100.' : `${cap1(U(D, 2))} can be written as a decimal.`, `${Bo(cntW(n, d))} is ${Bo(b)}.`), D: { rows: [r1, row(D, W, [['g', c]], { lab: T(c, D), lc: 'g', end: true, val: b })] } }],
        eq: f => EQg(a) + EQo('=') + EQa(b, f), tr: [{ d, W, n, name: a }, { d: D, W, q: true, n: 0, a: c }] };
    }
    /* counting on in 1/d: the numbers asked for (each c of c/d) */
    function pCount(d, from, list, W, mixed, back, fw, dec) {
      if (d < 2 || d > 12 || !list.length || W > 4) return null; const t = c => c % d === 0 && !(fw && c === d) ? String(c / d) : dec && (d === 10 || d === 100) ? decT(c, d) : mixed && c > d ? mx(c, d) : T(c, d), max = Math.max(...list), lo = Math.max(0, from);
      const tk = c => { const o = {}; for (let i = 1; i <= c; i++) if (i % d) o[i] = t(i); return o; }, col = {}; list.forEach(c => { col[c] = 'a'; }); const giv = {}; for (let i = 1; i < d * W; i++) if (i % d && !list.includes(i)) giv[i] = t(i);
      const ln = L => L.map(c => An(t(c))).join(', '), seen = list.filter(c => c < max).length, st0 = back ? Math.min(d * W, max + 1) : Math.max(1, max - (seen ? seen + 1 : 1)), lst = list[list.length - 1];
      return { kind: 'count', ans: list.map(c => c / d), st: [
        { say: `From 0 to 1 there are ${Bo(d)} equal parts. Each part is ${Bo(t(1))}.`, D: { rows: [row(d, W, [['o', 1]], { tk: { 1: t(1) } })] } },
        { say: back ? `Count back in ${U(d, 2)}: ${dec ? `each number is ${t(1)} less` : 'the top number goes down by 1 each time'}.` : `Count on in ${U(d, 2)}: ${dec ? `each number is ${t(1)} more` : 'the top number goes up by 1 each time'}.`, D: { rows: [row(d, W, [['o', st0]], { tk: Object.assign({}, giv, Object.fromEntries(list.filter(c => c % d).map(c => [c, '?']))) })] } },
        { say: `Write the missing number${list.length > 1 ? 's' : ''}: ${ln(list)}.` + end(dec ? `The parts are the same size: 1 ${U(d, 1)} each.` : `The parts are the same size, so the bottom number stays ${d}.`, `Count ${back ? 'back ' : ''}in ${U(d, 2)}: ${Bo(cntW(list[0], d))}.`), D: { rows: [row(d, W, [['o', back ? lst : max]], { tk: Object.assign({}, giv, tk(max)), tkc: col, val: null })] } }],
        eq: f => EQt('Count in ' + U(d, 2) + ':') + list.slice(0, 4).map(c => EQa(t(c), f)).join(''), tr: [{ d, W, q: true, n: 0, a: list[0] }] };
    }
    /* are the parts equal? A shape cut into parts that are not equal, or that are */
    function pEqual(d, eq, shape, q) {
      if (d < 2 || d > 8) return null; const w = [1.5, 0.7, 1.2, 0.8, 1.4, 0.6, 1.1, 0.9].slice(0, d), u = eq ? null : w, un = `not equal`;
      return { kind: 'equal', ans: eq ? 'yes' : 'no', eqv: eq, st: [
        { say: `Count the parts: ${Bo(d)}.`, D: { rows: [row(d, 1, [], { uq: u, pt: nums(d) })] } },
        { say: `Compare part ${O(1)} and part ${Gr(2)}. Are they the same size?`, D: { rows: [row(d, 1, [['o', 1], ['g', 1]], { uq: u })] } },
        { say: (eq ? `All the parts are the same size. The parts are ${An('equal')}: each part is ${An(`1/${d}`)}.` : `Some parts are bigger. The parts are ${An(un)}, so they are not ${U(d, 2)}.`) + end('Equal parts are all the same size.', eq ? `${Bo(d)} equal parts are ${Bo(U(d, 2))}.` : `Same size parts? ${Bo('No')}. Not ${U(d, 2)}.`), D: { rows: [row(d, 1, eq ? [['o', d]] : [['o', 1], ['g', 1]], { uq: u, pt: eq ? Array(d).fill(`1/${d}`) : null, val: eq ? 'equal' : un })] } }],
        eq: f => EQt('The parts are') + EQa(eq ? 'equal' : un, f), tr: null, keep: true };
    }
    /* a number on a line: how many equal parts to 1, then the jumps to the arrow */
    const listAnd = a => a.length < 3 ? a.join(' and ') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
    function pArrow(L, d, W, t0, o) {
      o = o || {}; const two = L.length > 1 && L.every(c => c === L[0]) && L[0] > d && L[0] % d; L = L.filter((c, i) => L.indexOf(c) === i); if (d < 2 || d > 12 || !L.length || L.length > 5 || W > 6 || W * d > 60) return null; const t = c => o.dec ? decT(c, d) : o.imp ? T(c, d) : c % d === 0 ? String(c / d) : c > d ? mx(c, d) : T(c, d), max = Math.max(...L), col = {}, tk = {}; L.forEach(c => { col[c] = 'a'; tk[c] = t(c); }); const q = {}; L.forEach(c => { q[c] = '?'; });
      return { kind: 'arrow', ans: L.map(c => c / d), st: [
        { say: `Count the equal parts from 0 to 1: ${Bo(d)}. Each part is ${Bo(o.dec ? decT(1, d) : `1/${d}`)}.`, D: { rows: [row(d, W, [['o', 1]], { tk: Object.assign({ 1: o.dec ? decT(1, d) : `1/${d}` }, q) })] } },
        { say: `Count the parts from 0 to the ${L.length > 1 ? 'first ' : ''}${o.miss ? 'missing number' : 'arrow'}: ${O(cntW(L[0], d))}.${L[0] > d ? ` That is ${wh(Math.floor(L[0] / d))}${L[0] % d ? ` and ${cntW(L[0] % d, d)}` : ''}.` : ''}`, D: { rows: [row(d, W, [['o', L[0]]], { tk: q, pt: d * W <= 24 ? nums(L[0]) : null })] } },
        { say: `${o.miss ? `The missing number${L.length > 1 ? 's are' : ' is'}` : `The arrow${L.length > 1 ? 's point' : ' points'} to`} ${two && !o.dec ? An(T(L[0], d)) + ', or ' : ''}${listAnd(L.map(c => An(t(c))))}.` + end(`The space from 0 to 1 has ${d} equal parts. Count each part.`, `${Bo(cntW(L[0], d))} from 0 is ${Bo(t(L[0]))}.`), D: { rows: [row(d, W, [['o', max]], { tk, tkc: col })] } }],
        eq: f => EQt(o.miss ? (L.length > 1 || two ? 'Missing' : 'Missing number') : L.length > 1 ? 'Arrows' : 'Arrow') + EQo('=') + (two && !o.dec ? EQa(T(L[0], d), f) + EQo('=') : '') + L.map(c => EQa(t(c), f)).join(''), tr: [{ d, W, q: true, n: 0, a: L[0] }], line: true };
    }
    /* cut a whole into equal parts */
    function pCut(d) {
      if (d < 2 || d > 12) return null;
      return { kind: 'cut', ans: null, st: [
        { say: `This is ${Bo('1 whole')}. We need ${Bo(d)} equal parts.`, D: { rows: [row(1, 1, [], {})] } },
        { say: `Cut it into ${Bo(d)} parts. Every part is the same size.`, D: { rows: [row(d, 1, [], { pt: nums(d) })] } },
        { say: `Now there are ${An(d + ' equal parts')}. Each part is ${An(`1/${d}`)}: 1 ${U(d, 1)}.` + end('Equal parts are all the same size.', `${Bo(d)} equal parts: each is ${Bo('1 ' + U(d, 1))}.`), D: { rows: [row(d, 1, [['o', 1]], { pt: Array(d).fill(`1/${d}`), val: `1/${d}` })] } }],
        eq: f => EQt(`${d} equal parts, each is`) + EQa(`1/${d}`, f), tr: [{ d, W: 1, n: 0 }] };
    }
    /* c hundredths as tenths and hundredths */
    function pSplit(c, A) {
      if (c <= 10 || c > 200 || c % 10 === 0) return null; const t = Math.floor(c / 10), h = c % 10, W = Math.ceil(c / 100);
      return { kind: 'split', ans: [t, h], st: [
        { say: `Show ${O(cntW(c, 100))}: ${O(decT(c, 100))}. The whole has 100 equal parts.`, D: { rows: [row(100, W, [['o', c]], { lab: decT(c, 100), lc: 'o' })] } },
        { say: `Each full column is 1 tenth. There ${t === 1 ? 'is' : 'are'} ${O(pl(t, 'full column'))}: ${O(cntW(t, 10))}.`, D: { rows: [row(100, W, [['o', t * 10]], { lab: decT(c, 100), lc: 'k' })] } },
        { say: `The rest is ${Gr(cntW(h, 100))}. ${decT(c, 100)} is ${An(cntW(t, 10))} and ${An(cntW(h, 100))}.` + end('10 hundredths make 1 tenth.', `${Bo(cntW(c, 100))} is ${Bo(cntW(t, 10))} and ${Bo(cntW(h, 100))}.`), D: { rows: [row(100, W, [['o', t * 10], ['g', h]], { lab: `${decT(c, 100)} =`, lc: 'k', val: `${decT(t, 10)} + ${decT(h, 100)}` })] } }],
        eq: f => EQg(decT(c, 100)) + EQo('=') + EQa(decT(t, 10), f) + EQo('+') + EQa(decT(h, 100), f), tr: [{ d: 100, W, n: 0, name: decT(c, 100) }] };
    }

    /* 243 thousandths: tenths, hundredths and thousandths (f: written as fractions) */
    function pSplit3(c, f) {
      const a = Math.floor(c / 100), b = Math.floor(c / 10) % 10, e = c % 10; if (c >= 1000 || !a || !b || !e) return null; const nm = f ? `${c}/1000` : decT(c, 1000), pt = f ? [`${a}/10`, `${b}/100`, `${e}/1000`] : [decT(a, 10), decT(b, 100), decT(e, 1000)], R = (L, m) => ({ rows: [row(1000, 1, L, Object.assign({ lab: nm, lc: 'k' }, m))] });
      return { kind: 'split', ans: [a, b, e], st: [
        { say: `Show ${O(nm)}: ${cntW(c, 1000)}. The whole has 1000 equal parts.`, D: R([['o', c]], { lc: 'o' }) },
        { say: `Each full column is 1 tenth. There ${a === 1 ? 'is' : 'are'} ${O(pl(a, 'full column'))}: ${O(cntW(a, 10))}.`, D: R([['o', a * 100]]) },
        { say: `Each full small square is 1 hundredth. There ${b === 1 ? 'is' : 'are'} ${Gr(pl(b, 'more square'))}: ${Gr(cntW(b, 100))}.`, D: R([['o', a * 100], ['g', b * 10]]) },
        { say: `The rest is ${O(cntW(e, 1000))}. ${nm} = ${pt.map(An).join(' + ')}.` + end('10 thousandths make 1 hundredth. 10 hundredths make 1 tenth.', `${Bo(cntW(a, 10))}, ${Bo(cntW(b, 100))}, ${Bo(cntW(e, 1000))}.`), D: R([['o', a * 100], ['g', b * 10], ['o', e]], { lab: nm + ' =', val: pt.join(' + ') }) }],
        eq: x => EQg(nm) + EQo('=') + pt.map(t => EQa(t, x)).join(EQo('+')), tr: [{ d: 1000, W: 1, n: 0, name: nm }] };
    }
    /* which number is the top, which the bottom */
    function pTopBot(n, d, bot) {
      if (d < 2 || d > 20 || n > d) return null; const f = T(n, d), w = bot ? 'denominator' : 'numerator', R = o => ({ rows: [row(d, 1, [['o', n]], Object.assign({ lab: f }, o || {}))] });
      return { kind: 'top-bottom', ans: [bot ? d : n], st: [
        { say: `Show ${Bo(f)}: ${d} equal parts, ${O(n)} shaded.`, D: R() },
        { say: bot ? `The bottom number counts all the equal parts: 1 to ${d}.` : `The top number counts the shaded parts: 1 to ${n}.`, D: R({ pt: nums(bot ? d : n) }) },
        { say: `The ${bot ? 'bottom' : 'top'} number is the ${w}: ${An(bot ? d : n)}.` + end(bot ? 'Denominator: how many equal parts are in the whole.' : 'Numerator: how many parts are shaded.', `${bot ? 'Bottom' : 'Top'} number: ${Bo(w)}.`), D: R({ pt: nums(bot ? d : n), val: String(bot ? d : n) }) }],
        eq: x => EQt(cap1(w) + ' of') + EQg(f) + EQo('=') + EQa(String(bot ? d : n), x), tr: [{ d, W: 1, n: 0, name: f }] };
    }
    function pUnit(L, non) {
      const hit = L.filter(x => (x.c === 1) !== non); if (!hit.length || L.length < 2) return null; const nm = non ? 'non-unit fraction' : 'unit fraction';
      return { kind: 'unit', ans: hit.map(x => x.v), st: [
        { say: `Show each fraction. All the wholes are the same size.`, D: { rows: L.map(x => row(x.d, 1, [['o', x.c]], { lab: x.t })) } },
        { say: non ? 'Look at the top number. A non-unit fraction has more than 1 part shaded.' : 'Look at the top number. A unit fraction has 1 part shaded.', D: { rows: L.map(x => row(x.d, 1, [['o', x.c]], { lab: x.t, pt: nums(x.c) })) } },
        { say: `${hit.map(x => An(x.t)).join(', ')}: ${hit.length === 1 ? `this is the ${nm}` : `these are ${nm}s`}.` + end(non ? 'The top number is more than 1.' : 'The top number is 1: one equal part.', non ? `Top number more than 1: ${Bo('non-unit')}.` : `Top number 1: ${Bo('unit fraction')}.`), D: { rows: L.map(x => row(x.d, 1, [['o', x.c]], { lab: x.t, lc: hit.includes(x) ? 'a' : 'k', ring: hit.includes(x), pt: nums(x.c) })) } }],
        eq: f => EQt(cap1(nm) + 's:') + EQa(hit.map(x => x.t).join(' , '), f), tr: L.map(x => ({ d: x.d, W: 1, n: x.c, name: x.t })) };
    }
    function pMixParts(w, n, d) {
      const c = w * d + n, W = w + 1; if (!w || !n || W > 10 || W * d > 100) return null; const t = `${w} ${n}/${d}`;
      return { kind: 'mixed-parts', ans: [w, n / d], st: [
        { say: `Show ${O(t)} on bars of 1 whole.`, D: { rows: [row(d, W, [['o', c]])] } },
        { say: `Count the full wholes: ${O(wh(w))}.`, D: { rows: [row(d, W, [['o', w * d], ['g', n]], { over: { a: 0, b: w * d, t: wh(w), c: 'o' } })] } },
        { say: `The rest is ${Gr(cntW(n, d))}: ${T(n, d)}. So ${t} = ${An(w)} + ${An(T(n, d))}.` + end('A mixed number is a whole number and a fraction.', `${Bo(wh(w))} and ${Bo(cntW(n, d))}.`), D: { rows: [row(d, W, [['o', w * d], ['g', n]], { over: { a: 0, b: w * d, t: wh(w), c: 'o' }, val: `${w} + ${n}/${d}` })] } }],
        eq: f => EQg(t) + EQo('=') + EQa(String(w), f) + EQo('+') + EQa(T(n, d), f), tr: [{ d, W, n: 0, name: t }] };
    }
    function pDecomp(t, L, d) {
      const S = L.reduce((a, b) => a + b, 0), W = Math.max(1, Math.ceil(S / d)); if (L.length < 2 || L.length > 12 || W > 4 || W * d > 60) return null; const R = L.map((n, i) => [i % 2 ? 'g' : 'o', n]), sum = L.map(n => T(n, d));
      return { kind: 'decompose', ans: [S / d], words: 1, st: [
        { say: `Show ${O(t)}: ${cntW(S, d)}.`, D: { rows: [row(d, W, [['o', S]], { pt: W * d <= 24 ? nums(S) : null })] } },
        { say: `Break it into ${L.length} pieces: ${L.join(', ')}. All the parts are ${U(d, 2)}.`, D: { rows: [row(d, W, R)] } },
        { say: `Write each piece: ${t} = ${sum.map(An).join(' + ')}.` + end(`${L.join(' + ')} = ${S}. The bottom number stays ${d}.`, `${L.map(Bo).join(' plus ')} is ${Bo(cntW(S, d))}.`), D: { rows: [row(d, W, R, { pt: L.every(n => n === 1) ? Array(S).fill(`1/${d}`) : null })], note: `${t} = ${sum.join(' + ')}`, nc: 'a' } }],
        eq: f => EQg(t) + EQo('=') + (L.length > 5 ? EQa(sum.slice(0, 2).join(' + ') + ' + ...', f) : sum.map(x => EQa(x, f)).join(EQo('+'))), tr: [{ d, W, n: S, name: t }] };
    }
    /* is n/d shaded? (c of k parts are) */
    function pIs(n, d, c, k, cfg) {
      if (k < 2 || k > 24 || c > k || cfg.unequal) return null; const yes = near(n / d, c / k), f = T(n, d), g = T(c, k), P = pName(c, k); if (!P) return null;
      P.st[2].say = P.st[2].say.replace(/<span class="dm-whyl">/, ` ${yes ? `Yes, ${An(f)} is shaded.` : `No. This is ${An('not')} ${f}.`}<span class="dm-whyl">`); P.kind = 'is-shaded'; P.yn = yes; return P;
    }
    /* 1 whole broken into parts: 2 1/6 = 1 7/6 */
    function pRegroup(w, n, d) {
      const W = Math.ceil((w * d + n) / d); if (w < 1 || W > 8 || W * d > 100) return null; const a = n ? `${w} ${n}/${d}` : String(w), b = `${w - 1 || ''} ${n + d}/${d}`.trim();
      return { kind: 'regroup', ans: [n + d], full: [T(n + d, d)], st: [
        { say: `Show ${O(a)}: ${wh(w)}${n ? ` and ${Gr(cntW(n, d))}` : ''}.`, D: { rows: [row(d, W, [['o', w * d], ['g', n]], { over: { a: 0, b: w * d, t: wh(w), c: 'o' } })] } },
        { say: `Break 1 whole into ${Bo(cntW(d, d))}. ${w > 1 ? `${wh(w - 1)} ${w - 1 === 1 ? 'stays' : 'stay'}.` : ''}`, D: { rows: [row(d, W, [['o', (w - 1) * d], ['g', n + d]], { over: w > 1 ? { a: 0, b: (w - 1) * d, t: wh(w - 1), c: 'o' } : null })] } },
        { say: `Count the ${U(d, 2)}: ${d} + ${n} = ${Gr(n + d)}. So ${a} = ${An(b)}.` + end(`1 whole is ${cntW(d, d)}. The amount does not change.`, `${Bo('1 whole')} is ${Bo(cntW(d, d))}.`), D: { rows: [row(d, W, [['o', (w - 1) * d], ['g', n + d]], { over: w > 1 ? { a: 0, b: (w - 1) * d, t: wh(w - 1), c: 'o' } : null, pt: d * W <= 24 ? Array((w - 1) * d).fill('').concat(nums(n + d)) : null, val: b })] } }],
        eq: f => EQg(a) + EQo('=') + EQa(b, f), tr: [{ d, W, n: w * d + n, name: a }] };
    }
    function pUnit1(n, d) {
      const P = pTopBot(n, d, false); if (!P) return null; const y = n === 1; P.kind = 'unit'; P.ans = null; P.yn = y;
      P.st[2].say = `The top number is ${O(n)}. ${y ? `${T(n, d)} ${An('is')} a unit fraction.` : `${T(n, d)} is ${An('not')} a unit fraction.`}` + end('A unit fraction has 1 on top: one equal part.', `Top number 1: ${Bo('unit fraction')}.`); P.st[2].D.rows[0].val = null;
      P.eq = f => EQg(T(n, d)) + EQa(y ? 'is' : 'is not', f) + EQt('a unit fraction'); return P;
    }
    function pLines(d) {
      if (d < 2 || d > 12) return null; const m = {}; for (let i = 1; i < d; i++) m[i] = String(i);
      return { kind: 'lines', ans: d - 1, line: true, st: [
        { say: `We need ${Bo(d)} equal parts from 0 to 1.`, D: { rows: [row(1, 1, [])] } },
        { say: `Draw the lines inside. Every part is the same size. Count the parts: ${Bo(d)}.`, D: { rows: [row(d, 1, [], { pt: nums(d) })] } },
        { say: `Count the lines inside 0 and 1: ${An(d - 1)}.` + end(`The ends are already there, so ${d} parts need ${d - 1} lines.`, `${Bo(d)} equal parts: ${Bo(d - 1)} lines inside.`), D: { rows: [row(d, 1, [], { up: m })], note: `${d - 1} ${d === 2 ? 'line' : 'lines'} inside`, nc: 'a' } }],
        eq: f => EQt(`${d} equal parts`) + EQo('=') + EQa(d - 1, f) + EQt(d === 2 ? 'line inside' : 'lines inside'), tr: [{ d, W: 1, n: 0 }] };
    }
    function pMark(L, d, W) {
      if (d < 2 || d > 12 || W > 8 || W * d > 60) return null; const tk = {}, col = {}; L.forEach(x => { tk[x.c] = x.t; col[x.c] = 'a'; }); const a = L[0], w = Math.floor(a.c / d), r = a.c % d, dc = !!a.dec;
      return { kind: 'mark', ans: null, line: true, st: [
        { say: `Count the equal parts from 0 to 1: ${Bo(d)}. Each part is ${Bo(dc ? decT(1, d) : `1/${d}`)}.`, D: { rows: [row(d, W, [['o', 1]], { tk: { 1: dc ? decT(1, d) : `1/${d}` } })] } },
        { say: `Find ${O(a.t)}: ${w ? `go to ${w}${r ? `, then count ${cntW(r, d)} more` : ''}` : `count ${cntW(r, d)} from 0`}.`, D: { rows: [row(d, W, [['o', a.c]], { pt: d * W <= 24 ? Array(w * d).fill('').concat(nums(r)) : null })] } },
        { say: `Mark ${L.map(x => An(x.t)).join(' and ')} on the line.` + end(`Each space is 1 ${U(d, 1)}.`, `${Bo(a.t)} is ${w ? `${Bo(wh(w))}${r ? ` and ${Bo(cntW(r, d))}` : ''}` : Bo(cntW(r, d))} from 0.`), D: { rows: [row(d, W, [['o', Math.max(...L.map(x => x.c))]], { tk, tkc: col })] } }],
        eq: f => EQt('Mark') + L.map(x => EQg(x.t)).join(EQt('and')) + (f ? EQt('✓') : ''), tr: [{ d, W, n: 0, name: a.t }] };
    }
    function pEach(d) {
      if (d < 2 || d > 20) return null; const P = pParts(d); P.kind = 'each-part'; P.ans = 1 / d; P.st[2] = { say: `There are ${Bo(d + ' equal parts')}. Each part is ${An(`1/${d}`)}.` + end('The bottom number is how many equal parts make 1 whole.', `${Bo(d)} equal parts: each is ${Bo('1 ' + U(d, 1))}.`), D: { rows: [row(d, 1, [['o', 1]], { pt: d <= 12 ? Array(d).fill(`1/${d}`) : null, val: `1/${d}`, over: { a: 0, b: d, t: '1 whole', c: 'k' } })] } };
      P.eq = f => EQt('Each part') + EQo('=') + EQa(`1/${d}`, f); return P;
    }

    /* ---------------- from the problem to its plan */
    const itemOf = x => {
      if (!x || x.k !== 'n' || x.v == null) return null;
      if (x.f) { const f = x.f; if (!f.d) return null; const c = f.w * f.d + f.n; return item((f.mix && f.w ? f.w + ' ' : '') + (f.mix && f.w ? f.n : f.n) + '/' + f.d, f.d, c, { mix: !!(f.mix && f.w), box: x.box }); }
      if (x.pct) return item(fmtN(x.v * 100) + '%', 100, Math.round(x.v * 100 * 1000) / 1000, { dec: true, pct: true, box: x.box });
      const s = String(x.t || x.box || ''), p = (s.split('.')[1] || '').length;
      if (p > 3) return null;
      return item(s, Math.pow(10, p), Math.round(x.v * Math.pow(10, p)), p ? { dec: true, box: x.box } : { int: true, box: x.box });
    };
    const CMPC = /^[○◯◦□]$/;
    // the runs of numbers and signs in a text: [{ n: [tokens], op: [signs between] }]
    function runs(s) {
      const K = tokens(s), out = []; let cur = null; const cut = () => { if (cur && cur.n.length > 1) { cur.n.length = cur.op.length + 1 > cur.n.length ? cur.n.length : cur.n.length; out.push(cur); } cur = null; };
      for (let i = 0; i < K.length; i++) {
        const x = K[i], nx = K[i + 1];
        const isOp = x.k === 'op' && !(x.box != null) || (x.k === 'w' && (CMPC.test(x.t) || (x.t === 'of' && cur && cur.n.length === cur.op.length + 1 && cur.n[cur.n.length - 1].f && nx && nx.k === 'n') || (/^x$/i.test(x.t) && cur && nx && nx.k === 'n')));
        const cmpBox = x.box != null && cur && cur.n.length === cur.op.length + 1 && nx && nx.k === 'n' && nx.box == null && (x.k === 'op' || (x.at === 'v' && cur.n[cur.n.length - 1].box == null && !(cur.op[cur.op.length - 1])));
        if (x.k === 'n' && x.f && x.f.mix && /w/.test(x.at || '') && !/[nd]/.test(x.at) && cur && cur.n.length === cur.op.length + 1 && cur.n[cur.n.length - 1].box == null && !cur.op.length) { cur.op.push('?'); (cur.cb = cur.cb || []).push(x.box); const f = { w: 0, n: x.f.n, d: x.f.d, mix: false }; cur.n.push({ k: 'n', f, v: f.n / f.d, box: null }); continue; }
        if (isOp || cmpBox) { if (cur && cur.n.length === cur.op.length + 1) cur.op.push(cmpBox || (x.k === 'w' && CMPC.test(x.t)) ? '?' : /^x$/i.test(x.t) ? '×' : x.t); else cut(); if (cmpBox && cur) (cur.cb = cur.cb || []).push(x.box); }
        else if (x.k === 'n') { if (cur && cur.n.length === cur.op.length) cur.n.push(x); else { cut(); cur = { n: [x], op: [] }; } }
        else if (x.k === 'w' && x.t === '{' && cur) cut(); else cut();
      }
      cut(); return out.map(r => { if (r.op.length >= r.n.length) r.open = r.op.pop(); return r; }).filter(r => r.n.length > 1 || r.open);
    }
    // a run cut at its = < > ? signs
    function sides(r) { const S = [{ n: [r.n[0]], op: [] }], rel = []; r.op.forEach((o, i) => { if (/[=<>?]/.test(o)) { rel.push(o); S.push({ n: [r.n[i + 1]], op: [] }); } else { const q = S[S.length - 1]; q.op.push(o); q.n.push(r.n[i + 1]); } }); return { S, rel }; }
    const full = sd => sd.n.every(x => x.v != null && x.box == null);
    const DEC = L => L.some(x => x.dec);
    // one side worked out: a + b, a - b, f x n, N / f ...
    function calc(sd, o) {
      const L = sd.n.map(itemOf), op = sd.op; if (L.some(x => !x) || !op.length) return null; const dec = DEC(L), mixed = L.some(x => x.mix), opt = Object.assign({ dec, mixed }, o || {});
      if (L.every(x => x.int) && !(op.length === 1 && op[0] === '÷')) return null;
      if (dec && L.some(x => !x.dec && !x.int)) return null;
      if (op.every(x => x === '+')) return pAdd(L, opt);
      if (op.length === 1 && op[0] === '-') return pSub(L[0], L[1], opt);
      if (op.length === 2 && op.every(x => x === '-') && L.every(x => x.d === L[0].d || x.d === 1)) { const b = L[1].d === L[2].d ? item(T(L[1].c + L[2].c, L[1].d), L[1].d, L[1].c + L[2].c) : null; return b ? pSub(L[0], b, opt) : null; }
      if (dec && op.length === 1 && op[0] === '÷') return pDecDiv(L[0], L[1]);
      if (op.length !== 1 || dec) return null; const [a, b] = L;
      if (op[0] === '×') { if (a.int && !b.int) return pMul(b, a.c, Object.assign({ first: 'n' }, opt)); if (b.int && !a.int) return pMul(a, b.c, Object.assign({ first: 'f' }, opt)); return !a.int && !b.int && !a.mix ? pTimes(a, b, opt) : null; }
      if (op[0] === '÷') { if (a.int && b.int && [10, 100].includes(b.c)) return pDec(a.c, b.c, 'x', 'd', { at: `${a.c} ÷ ${b.c}` }); if (a.int && b.int) return pShare(a.c, b.c); if (a.int && !b.int) return pDivW(a.c, b); if (b.int && !a.int) return pDivF(a, b.c); return null; }
      if (op[0] === 'of' && !a.int && b.int) return pOf(a.c, a.d, b.c, '');
      return null;
    }
    const sideItem = sd => { if (sd.n.length === 1) return itemOf(sd.n[0]); if (sd.n.length === 2 && sd.op[0] === '÷' && sd.n[1].int && [10, 100].includes(sd.n[1].v) && sd.n[0].int) return item(`${sd.n[0].t} ÷ ${sd.n[1].t}`, sd.n[1].v, sd.n[0].v, { dec: true }); return null; };
    const same1 = (a, b) => { if (a.d === 1 && b.d !== 1) return item(a.t, b.d, a.c * b.d, { dec: b.dec }); return a; };
    // a number written another way: x = y, some of y (or x) is the box
    function pSame(x, y, Q) {
      const a = itemOf(x); if (!a) return null; let f = y.f; if (f && y.at) { f = Object.assign({}, f); for (const k of y.at) f[k] = null; }
      if (f) {
        if (f.d && f.n == null && !(f.w == null) && (f.w === 0 || f.mix)) { // []/D or w []/D
          if (a.dec) return a.d === f.d ? pDec(a.c, a.d, a.pct ? 'p' : 'd', 'f', { at: a.t }) : a.c * f.d % a.d === 0 && [10, 100].includes(f.d) ? pDec(a.c * f.d / a.d, f.d, 'd', 'f', { at: a.t }) : null;
          if (a.int) return pToImproper(a.c, 0, f.d);
          if (!a.mix && !f.mix && a.d === f.d) return a.c > a.d ? pToMixed(a.c, a.d) : null;
          if (a.mix && !f.mix) return a.d === f.d ? pToImproper(Math.floor(a.c / a.d), a.c % a.d, a.d) : null;
          if (!a.mix && f.mix && a.d === f.d && a.c > a.d) return pToMixed(a.c, a.d);
          return a.d === f.d ? null : pEquiv([{ c: a.c, d: a.d, D: f.d, form: a.mix ? 'mix' : '', ask: 'n' }]);
        }
        if (f.d && (f.w == null) && !a.int && !a.dec && !a.mix && a.d === f.d && a.c > a.d) return pToMixed(a.c, a.d);
        if (f.n && f.d == null && !f.mix && !a.int && !a.dec && !a.mix) { const D = a.d * f.n / a.c; return Number.isInteger(D) ? pEquiv([{ c: a.c, d: a.d, D, ask: 'd' }]) : null; }
        if (f.n == null && f.d == null && !a.dec && y.box !== '') return null;
        if (f.n == null && f.d == null && a.dec && !a.pct) return pDec(a.c, a.d, 'd', 'f', { at: a.t });
        return null;
      }
      if (y.at === 'v') {
        if (y.pct) return a.dec || a.int ? (a.int ? null : pDec(a.c, a.d, 'd', 'p', { at: a.t })) : [10, 100].includes(a.d) ? pDec(a.c, a.d, 'f', 'p') : pConv(a.c, a.d, 'p');
        if (a.dec && a.pct) return pDec(a.c, 100, 'p', 'd'); if (a.mix) return pToImproper(Math.floor(a.c / a.d), a.c % a.d, a.d);
        if (!a.dec && !a.int) { const nx = String(y.box || ''); if (/^\d+$/.test(nx) && !a.mix) return a.c % a.d === 0 ? pToMixed(a.c, a.d) : null; if ([10, 100, 1000].includes(a.d)) return pDec(a.c, a.d, 'f', 'd', { at: a.t }); if (/\./.test(nx)) return pConv(a.c, a.d, 'd'); if (a.c >= a.d) return pToMixed(a.c, a.d); }
      }
      return null;
    }
    const F2o = q => tokens(q).filter(x => x.k === 'n' && x.f && x.v != null);
    const cl = (p, k) => { if (p) p.src = k; return p; };
    const YES = /^\W*(yes|true|agree|i agree|correct|is)\b(?! not)/i, NO = /^\W*(no|false|disagree|i do not|i don.t|is not|not)\b/i;
    // does the plan land on the problem's answer? A: the lesson's answer; bx: the boxes' answers. ' ' = the page has none
    function lands(p, Q, bx) {
      const A = Q.A || '', V = values(units(A)).concat(bx.map(num1).filter(Number.isFinite), tokens(units(Q.q)).filter(x => x.k === 'n' && x.box != null && x.v != null).map(x => x.v)), has = V.length || /[<>=]/.test(A) || YES.test(A) || NO.test(A);
      if (p.yn != null) { if (YES.test(A) || NO.test(A)) return p.yn === YES.test(A); return !A.trim(); }
      if (p.signs) { const m = A.replace(/\d+\s*÷\s*\d+/g, '').match(/[<>=]/g) || bx.filter(b => /^[<>=]$/.test(b)); if (m.length) return p.signs.every((s, i) => i >= m.length || m[i] === s) || (m.length > 1 && m.some(s => s === p.signs[0])); return !V.length || true; }
      if (p.words) return true;
      if (p.ans == null) return true;
      if (!has) return true;
      const L = [].concat(p.ans), one = v => V.some(x => near(x, v));
      if (p.full) { const N = units(A + ' ; ' + Q.q), dn = p.full.map(f => f.split('/')); if (p.full.some(f => N.includes(f) || A.replace(/[^\d ]/g, ' ').split(' ').includes(f.replace('/', '')) || N.includes('[' + f.split('/')[0] + ']/' + f.split('/')[1]))) return true; if (L.some(v => bx.includes(String(v)))) return true; return !A.trim() && !bx.length || !dn.some(([, d]) => new RegExp('/' + d + '\\b').test(N.replace(/\[\]\/\d+/g, ''))) && !V.length; }
      if (L.every(one)) { if (p.seq) { const F = V.filter(x => L.some(v => near(v, x))).filter((x, i, a) => !i || !near(x, a[i - 1])).slice(-L.length); return F.length < L.length || F.every((x, i) => near(x, L[i])); } return true; }
      if (/^(add|sub)/.test(p.kind) && bx.length === 1 && !/\d\/\d/.test(Q.q) && /ths?\b|thirds?|hal(f|ves)|quarters?/i.test(Q.q)) { const e = p.st[p.st.length - 1].D.rows[0]; if (near(+bx[0] / e.d, L[0])) return true; }
      const dg = (p.st[p.st.length - 1].say.match(/dm-a">([^<]*)</g) || []).map(x => x.slice(6, -1).replace(/[^\d]/g, ''));
      return dg.some(t => t.length > 1 && new RegExp('(^|\\D)' + t + '(\\D|$)').test(A));
    }
    // numbers in the picture: a stacked fraction is n/d, a whole in front of it makes a mixed number; a number alone after "="
    // is one half of a fraction to fill in: the bottom number ("1/3 = ?/9"), or with alt the top one ("1/4 = 6/?")
    const UW = 'halves|thirds|fourths|quarters|fifths|sixths|sevenths|eighths|ninths|tenths|hundredths';
    const isI = t => /^\d+$/.test(t || ''), isOp = t => /^[+\-×÷=<>]$/.test(t || '');
    function picText(pic, pf, o) {
      o = o || {}; const F = (String(pf || '').match(/\d+\/\d+/g) || []).slice(), P = []; const times = pic.some(t => /^×\s*\d+$/.test(t.trim()));
      for (const t0 of pic) { const t = t0.replace(/[−–]/g, '-').trim(); if (/^[a-d]\)$/.test(t) || (/^(True|Yes|a\) .*)$/.test(t) && P.length)) break; if (/^×\s*\d+$/.test(t) && times) continue; if (/^[\d\s.+\-×÷=<>]+$/.test(t) && /[^\d]/.test(t)) P.push(...t.split(/\s+/)); else P.push(t); }
      const out = [], put = (x, sep) => out.push([x, sep]); let i = 0;
      while (i < P.length) {
        if (!isI(P[i])) { put(/^(\?|_+|□|◯|○)$/.test(P[i]) ? '[]' : P[i]); i++; continue; }
        let k = i; while (isI(P[k])) k++; let L = P.slice(i, k); const after = P[i - 1] === '=', b4 = P[k] === '='; i = k;
        const pw = o.pw && L[0] === '1' && L.length % 2 && L.length > 1; if (pw) { put('1'); L = L.slice(1); }
        const word = new RegExp('^(' + UW + '|wholes?|half)', 'i').test(P[k] || '');
        while (L.length) {
          const f2 = F.indexOf(L[0] + '/' + L[1]), f3 = L.length > 2 ? F.indexOf(L[1] + '/' + L[2]) : -1;
          if (L.length > 1 && f2 >= 0) { F.splice(f2, 1); put(L[0] + '/' + L[1]); L = L.slice(2); }
          else if (f3 >= 0 && !(after && L.length > 3 && L.length % 2)) { F.splice(f3, 1); put(L[0] + ' ' + L[1] + '/' + L[2]); L = L.slice(3); }
          else if (L.length === 1) { put(after && !word && o.fr ? (o.alt ? L[0] + '/[]' : '[]/' + L[0]) : L[0]); L = []; }
          else if (after && L.length % 2 && !word && !b4 && o.fr) { put(o.alt ? L[0] + '/[]' : '[]/' + L[0]); L = L.slice(1); }
          else if (after && L.length > 1 && !word && o.fr) { put(o.alt ? L[0] + '/[]' : '[]/' + L[0]); L = L.slice(1); }
          else if (F.length && L.length > 1) { put(L[0]); L = L.slice(1); }
          else if (L.length === 3) { put(L[0] + ' ' + L[1] + '/' + L[2]); L = []; }
          else if (L.length % 2 === 0) { put(L[0] + '/' + L[1]); L = L.slice(2); }
          else { put(L[0]); L = L.slice(1); }
        }
      }
      let s = ''; out.forEach(([t], j) => { const pv = out[j - 1] && out[j - 1][0]; s += (j && !isOp(t) && !isOp(pv) && !new RegExp('^(' + UW + '|wholes?)', 'i').test(t) ? ' ; ' : ' ') + t + (t === '=' && (j === out.length - 1) ? ' []' : ''); });
      s = units(s.trim()).replace(/= wholes?\b/g, '= []').replace(/([+\-×÷=<>]) (?=[+\-×÷=<>](?: |$))/g, '$1 [] ').replace(/([+\-×÷=]) ?(?=$|;)/g, '$1 [] ').replace(/(^|; )(?=[+\-×÷=] )/g, '$1[] ');
      if (o.alt) { const D = (s.match(/\/\d+/g) || []).map(x => x.slice(1)); s = s.replace(/(^|[;+\-=] )(\d+)(?= [+\-=])|([+\-] )(\d+)(?=$| )(?! \d+\/)/g, (m, a, n, b, k) => D.includes(n || k) ? (a || b || '') + '[]/' + (n || k) : m); }
      return s;
    }
    // "5 tenths" -> 5/10, "= [10] hundredths" -> [10]/100, "3 wholes =" -> 3 =
    function units(s) {
      s = wordFr(s).replace(new RegExp('(\\[\\d*\\]|\\?)\\s*(' + UW + ')\\b(?: \\((?:quarters|fourths)\\))?', 'gi'), (m, a, b) => ' ' + a + '/' + WD[b.toLowerCase()] + ' ').replace(new RegExp('=\\s*(' + UW + ')\\b', 'gi'), (m, b) => '= []/' + WD[b.toLowerCase()] + ' ');
      return s.replace(/(\d+) and (\d+\/\d+)/g, '$1 $2').replace(/\b(a|one) whole\b/gi, '1 whole').replace(/\b(\d+) wholes?(?= *(?:=|-|\+))/g, '$1').replace(/([+\-×÷=]) \?(?=\s|$)/g, '$1 []').replace(/(^|\s)\?(?= [+\-×÷=])/g, '$1[]').replace(/\s+/g, ' ');
    }
    const TURN = /\b(turn|turns|turned|o.clock|half past|quarter past|quarter to|clock|minute hand|hour hand|what time|the time|symmetr|perimeter|angle|degrees?)\b/i;
    const bigNm = 'farther|farthest|heavier|heaviest|greatest|largest|biggest|most|greater|larger|bigger|more|longer|longest', smlNm = 'smallest|least|less|smaller|shorter|shortest|fewest|fewer';
    const DEC10 = d => [1, 10, 100, 1000].includes(d); let gridKey = false;   // the tool draws grids: thousandths can be compared
    /* the plan for a problem, or null. key: the tool; cfg: its set-up (used for a picture problem: "What fraction is shaded?") */
    function plan(Q, cfg, key) {
      QT = Q.q;
      if (!Q || !Q.q) return null; cfg = cfg || {}; gridKey = ['decimalgrid', 'percentgrid', 'thousandgrid'].includes(key);
      const raw = Q.q.replace(/★+/g, ' ').replace(/_{2,}/g, ' [] ').replace(/([a-z)\]?!<>=}%])\.(?=\d)/gi, '$1. ').replace(/(\d)\.(?=\d*\.\d)/g, '$1. ').replace(/([÷×] \d+)\.(?=\d+(?: \d+\/\d+)? [÷×] )/g, '$1. ').replace(/\{(\d+)\} (\d+)(?= ?(?:[{;]|$))/g, '{$1/$2}').replace(/\s+/g, ' ').trim();
      if (TURN.test(raw) || Q.pic.join('|').includes('10|11|12') && /1\|2\|3\|4\|5\|6\|7/.test(Q.pic.join('|')) || (/\b[NESW]\b\|/.test(Q.pic.join('|')) && Q.pic.includes('N'))) return null;
      if (/\bround(s|ed|ing)?\b|dotted line|squares? cover|centimeter|to the nearest|area model|\bbase.ten\b/i.test(raw)) return null;
      const isDec0 = ['decimalgrid', 'percentgrid', 'thousandgrid'].includes(key), q = units(raw).replace(/(\d+\/10{1,3}) and (\d+\/10{1,3})\b/g, (m, a, b) => isDec0 && !/as tenths/i.test(raw) ? a + ' + ' + b + (/\[\d*\.\d+\]/.test(raw) || !Q.A || /\d\.\d/.test(Q.A) ? ' = [0.0]' : '') : m), pw0 = /part-?whole|\bbond\b/i.test(raw), fr0 = /\d\/\d/.test(String(Q.pf)) || !Q.pic.some(t => /\d\.\d/.test(t)) , pt = picText(Q.pic, Q.pf, { pw: pw0, fr: fr0 }), pt2 = picText(Q.pic, Q.pf, { pw: pw0, fr: fr0, alt: true });
      const bx = (raw.match(/\[([^\]]*)\]/g) || []).map(x => x.slice(1, -1).trim()).filter(Boolean), low = q.toLowerCase();
      const all = tokens(q.replace(/[{}]/g, ' ; ')).filter(x => x.k === 'n'), I = all.map(itemOf).filter(Boolean), Iq = I.filter(x => x.box == null), Ip = tokens(pt).filter(x => x.k === 'n').map(itemOf).filter(Boolean);
      const ch = (q.match(/\{([^}]*)\}/g) || []).map(x => x.slice(1, -1).replace(/^\s*[a-e]\)\s*/i, '').trim()), chI = ch.map(c => { const t = tokens(c).filter(x => x.k === 'n'); return t.length === 1 ? itemOf(t[0]) : null; });
      const A = units(Q.A || ''), AI = tokens(A).filter(x => x.k === 'n').map(itemOf).filter(Boolean);
      // a picture-only plan that does not answer what is asked (how many more, which one is right, not shaded ...)
      const UNW = { halves: 2, thirds: 3, fourths: 4, quarters: 4, fifths: 5, sixths: 6, eighths: 8 }, bad = p => {
        if (p.kind === 'shade' && /how (many|much)|this bar has|same amount/i.test(raw)) return true;
        if (p.kind === 'find-shape' && /not shaded|arrow|\bsays\b|odd one|paint|equal to|how many|same amount|\bline\b/i.test(raw)) return true;
        if (p.kind === 'cut' && /how many|different shapes|\bor\b/i.test(raw) && p.src === 'cut') return true;
        if (p.kind === 'most' && /\ball\b.*\bthan\b|\bthen\b|how far|orders? the/i.test(raw)) return true;
        if (/^cmp2?$/.test(p.src) && (/missing denominator|\btimes\b|\bthen \w+ \w+s\b.*\bmore\b|more than 1 whole|shade \d+%/i.test(raw) || (p.tr && p.tr.length === 2 && p.tr[0].d === p.tr[1].d && p.tr[0].n === p.tr[1].n))) return true;
        if (p.kind === 'equiv' && (/missing mixed|in all|altogether/i.test(raw) || (/[<>]/.test(raw) && /[<>]/.test(Q.A || '')))) return true;
        if (p.kind === 'parts' && /convert|count the marks/i.test(raw)) return true;
        if (p.kind === 'find-whole' && /\buses?\b/i.test(raw)) return true;
        if (p.kind === 'make-whole' && /in the full|\d ml\b/i.test(raw)) return true;
        if (p.kind === 'sub-whole' && /\beach of\b/i.test(raw)) return true;
        if (/\bthe rest (are|come|is)\b|shared equally by|then \w+ adds\b/i.test(raw)) { const V = values(units((Q.A || '').replace(/\([^)]*\)/g, ' '))); if (/%|percent/i.test(raw) || (V.length && !near(V[V.length - 1], p.ans))) return true; }
        if (p.kind === 'each-part' && /percent|decimal|%/i.test(raw)) return true;
        if (p.kind === 'name' && p.src === 'pic' && /\b(left|remains?|not shaded)\b/i.test(raw)) return true;
        if (p.kind === 'multiply' && /split each/i.test(raw)) return true;
        if (p.kind === 'find-whole' && /how many equal parts/i.test(raw)) return true;
        if (/line plot|the data\b/i.test(raw)) return true;
        if (p.kind === 'name' && (/true or false|same amount|dashed lines/i.test(raw) || / - |÷/.test(Q.A || ''))) return true;
        if (p.src === 'story-of' && /same amount|first circle/i.test(raw)) return true;
        if (p.kind === 'to-improper' && p.src === 'p-same' && Q.A && !(Q.A + raw).replace(/\s/g, '').includes((p.eq(true).match(/<span>(\d+)<\/span><span>(\d+)<\/span>/g) || []).map(t => t.replace(/<\/span><span>/, '/').replace(/<[^>]+>/g, '')).pop() || (p.eq(true).replace(/<[^>]+>/g, '').match(/\d+\/\d+/g) || ['?']).pop())) return true;
        if (p.src === 'w-pct' && /-.*=/.test(Q.A || '')) return true;
        if (p.src === 'w-p-dec' && /missing part/i.test(raw)) return true;
        if (p.src === 'w-conv' && /so I know/i.test(raw)) return true;
        if (p.kind === 'decompose' && /jump|\bfind\b.*\d ?-/i.test(raw)) return true;
        if (p.kind === 'equiv' && /ascending|descending|in order/i.test(raw)) return true;
        if (p.kind === 'arrow' && /\badd\b|subtract/i.test(raw)) return true;
        if (p.kind === 'count' && (/each jump/i.test(raw) || (raw.match(/\bin (\d+)\/\d+/i) || [0, '1'])[1] !== '1')) return true;
        if (p.kind === 'make-whole' && /longest|longer/i.test(raw)) return true;
        if (p.kind === 'to-mixed' && /< (or|,)/.test(raw)) return true;
        if (p.src === 'cut' && /^\W*no\b/i.test(Q.A || '')) return true;
        if (p.src === 'shade-dec' && /^\W*no\b/i.test(Q.A || '')) return true;
        return false;
      };
      const ok = p => (p && lands(p, Q, bx) ? p : null), tries = []; const add = (f, src) => { let p = null; try { p = f(); } catch (e) { p = null; } if (!p) return null; p.src = src; return bad(p) ? null : ok(p); };
      const dn = Array.isArray(cfg.dens) ? cfg.dens.filter(d => +d > 1).map(Number) : [], sD = cfg.shade && typeof cfg.shade === 'object' ? dn.find(d => cfg.shade[d]) : 0;
      const cden = +cfg.den || +cfg.parts || sD || dn[0] || (key === 'percentgrid' ? 100 : +cfg.grid || 0), csh = cfg.shaded === '?' ? +cfg.answer : cfg.shaded != null ? +cfg.shaded : sD ? +cfg.shade[sD] : +cfg.shade; let p;
      const yn = /\{(yes|true|right|correct|i agree|is)\}|\bis \w+ (right|correct)\b|true or false|do you agree|agree\?|\byes or no\b/i.test(q);
      // the fraction a picture problem is about: the lesson's answer first, then the set-up
      const AF = AI.filter(x => !x.int), picFr = () => { const a = AF[0]; if (a) return a; if (/\b1 whole\b/.test(A) && cden && csh === cden) return item(T(csh, cden), cden, csh); if (!A.trim() || !AI.length) { const b = bx.length === 2 && /\[\d+\]\/\[\d+\]/.test(q) ? item(T(+bx[0], +bx[1]), +bx[1], +bx[0]) : null; if (b) return b; const t = I.find(x => x.box != null && !x.int); if (t) return t; if (cden && csh >= 0) return item(T(csh, cden), cden, csh); } return null; };
      const mg0 = /\b(greater|greatest|less|least|smaller|smallest|bigger|biggest|larger|largest|longer|longest|more than|who is right)\b/i.test(q);
      const isDec = ['decimalgrid', 'percentgrid', 'thousandgrid'].includes(key), cmpCue = /write (?:<|>|=|one of)|[<>],? ?(?:or|and) ?[=<>]|\bcompare/i.test(q);
      const pairUp = L => { const o = []; for (let i = 0; i + 1 < L.length && o.length < 2; i += 2) o.push([same1(L[i], L[i + 1]), same1(L[i + 1], L[i])]); return o; };
      const cmpWhy = isDec ? { dec: true, why: (a, b) => { if (a.d === b.d || near(a.v, b.v)) return near(a.v, b.v) ? 'The same amount is shaded.' : `${a.c} ${U(a.d, a.c)} and ${b.c} ${U(b.d, b.c)}: compare the shaded amounts.`; const D = Math.max(a.d, b.d); return `${a.t} is ${cntW(a.c * D / a.d, D)}. ${b.t} is ${cntW(b.c * D / b.d, D)}.`; } } : {};
      const cmp = (L, o) => { const P2 = pairUp(L); return P2.length ? pCmp(P2, Object.assign({ dec: L.some(x => x.dec) }, cmpWhy, o || {})) || pCmp(P2.slice(0, 1), Object.assign({ dec: L.some(x => x.dec) }, cmpWhy, o || {})) : null; };
      const RQ = runs(q), RP = runs(pt).concat(pt2 !== pt ? runs(pt2) : []), RR = RQ.concat(RP);
      if (/parts are not \[|not equal|because it has \d parts/i.test(raw) && /\b(equal|not equal)\b/i.test(A) && /says|wrong|right/i.test(q) && !/^\W*yes/i.test(A) && cden > 1 && cden <= 8 && (p = add(() => { const P = pEqual(cden, false); P.ans = null; return P; }, 'unequal0'))) return p;
      // arrows over a pair of fractions ("× | × | 1 | 4 | 12 | =", "÷ | ÷ | 8 | 12 | 2 | 3 | = | Yes | No")
      if (/^[×÷]$/.test(Q.pic[0] || '') && /^[×÷]$/.test(Q.pic[1] || '')) { const g = []; for (const t of Q.pic.slice(2)) { if (/^\d+$/.test(t)) g.push(+t); else break; }
        if (g.length === 4 && /equivalent|equal/i.test(q)) { const a = item(T(g[0], g[1]), g[1], g[0]), b = item(T(g[2], g[3]), g[3], g[2]), e = near(a.v, b.v); if ((p = add(() => { const P = cmp([a, b], { tail: () => `They are ${An(e ? 'equivalent' : 'not equivalent')}.` }); if (P) { P.yn = e; P.kind = 'claim'; delete P.signs; } return P; }, 'arrows-yn'))) return p; }
        if (g.length === 3 && !F2o(q).length && (p = add(() => pEquiv([{ c: g[0], d: g[1], D: g[2], ask: 'n' }]), 'arrows'))) return p; }
      /* 1 order */
      if (/\border\b/i.test(q) && !/order of/i.test(q)) {
        const up = /(smallest|least|shortest|lowest)( number)? (first|to)|ascending|from (the )?(smallest|least)|smallest\s*→/i.test(q + ' ' + pt) ? true : /(greatest|largest|biggest|longest)( number)? (first|to)|descending|from (the )?(greatest|largest)|greatest\s*→/i.test(q + ' ' + pt) ? false : null;
        let L = (chI.filter(Boolean).length > 2 ? chI.filter(Boolean) : Iq.length > 2 ? Iq : Ip.length > 2 ? Ip : I.length > 2 && I.every(x => x.box != null) ? I : []); const u = []; L.forEach(x => { if (!u.some(y => y.t === x.t)) u.push(x); }); L = u.slice(0, 6);
        if (/:/.test(A)) { const Z = tokens(A.split(':').pop()).filter(x => x.k === 'n').map(itemOf).filter(Boolean); if (Z.length > 2 && Z.every(z => !z.int)) L = Z.slice().sort((a, b) => a.d - b.d || a.c - b.c); }
        if (L.length < 3 && AF.length > 2) L = [...new Map(AF.map(x => [x.v.toFixed(6), x])).values()].reverse().slice(0, 6).reverse();
        if (L.some(x => !x.int)) { const D0 = L.find(x => !x.int); L = L.map(x => x.int ? same1(x, D0) : x); if (up != null && (p = add(() => pOrder(L, up), 'order'))) return p; }
        if (L.length) return null;
      }
      /* 2 compare signs */
      const cr = RR.filter(r => r.op.includes('?'));
      if (cr.length) { const L = []; cr.slice(0, 3).forEach(r => { const S = sides(r); if (S.S.length === 2) { const a = sideItem(S.S[0]), b = sideItem(S.S[1]); if (a && b && !(a.int && b.int)) L.push(a, b); } }); if (L.length && (p = add(() => cmp(L), 'cmp-box'))) return p; }
      // a story with 2 fractions: the lesson's last number says if they go together or one is taken away
      { const S2 = Iq.filter(x => !x.int), V = values(units((Q.A || '').replace(/\([^)]*\)/g, ' '))), v = V[V.length - 1]; if (S2.length === 2 && !ch.length && !yn && V.length && /\b(then|in all|altogether|more|left)\b/i.test(q)) { const o = { dec: DEC(S2), mixed: S2.some(x => x.mix) }; if (near(S2[0].v + S2[1].v, v) && (p = add(() => pAdd(S2, o), 'story2'))) return p; if (near(S2[0].v - S2[1].v, v) && !/count on/i.test(q) && (p = add(() => pSub(S2[0], S2[1], o), 'story2'))) return p; } }
      if (cmpCue || mg0) { const cA = t => runs(t).map(sides).find(s => s.S.length === 2 && /[<>]/.test(s.rel[0]) && s.S.every(k => k.n.length === 1)), r = cA(A.split(/\bso\b/)[1] || '') || cA(A); if (r) { const a = itemOf(r.S[0].n[0]), b = itemOf(r.S[1].n[0]), inQ = x => Iq.concat(Ip).find(y => near(y.v, x.v)); if (a && b && inQ(a) && inQ(b) && !(a.int && b.int)) { const L = [inQ(a), inQ(b)], o = Iq.concat(Ip); if (o.indexOf(L[0]) > o.indexOf(L[1])) L.reverse(); if ((p = add(() => { const P = cmp(L); if (P) { P.words = 1; delete P.signs; P.ans = null; } return P; }, 'cmp-A'))) return p; } } }
      if (cmpCue && !/\bsum\b/.test(low)) { for (const L of [chI.filter(Boolean).length ? [] : Iq.filter(x => !x.int), Ip.filter(x => !x.int)]) if (L.length >= 2 && !RQ.some(r => r.op.some(o => /[+×÷]/.test(o)))) { const M = L.length > 3 && near(L[0].v, L[2].v) && near(L[1].v, L[3].v) ? L.slice(0, 2) : L; const eqv = RQ.concat(RP).some(r => r.op.includes('=') && r.n.some(n => n.box != null)); if ((p = add(() => cmp(eqv ? M.slice(0, 2) : M), 'cmp'))) return p; } }
      /* 3 greater / less than a number, the greatest of the choices, true / false claims */
      const C2 = chI.filter(Boolean).length ? chI.filter(Boolean) : /\bcircle\b/i.test(q) && Iq.length === 1 && Ip.length > 1 ? Ip.filter(x => !x.int) : [];
      const mr = q.match(/\b(greater|more|bigger|larger|less|smaller|equal|equivalent|same)\b(?: \w+)?(?: than| to| as)? (\d+ \d+\/\d+|\d+\/\d+|\d*\.\d+|\d+%|1 whole|1\b)/i);
      if (mr && C2.length >= 2 && !yn) { const ref = itemOf(tokens(mr[2].replace(' whole', ''))[0]), rel = /equal|equiv|same/i.test(mr[1]) ? '=' : /less|smaller/i.test(mr[1]) ? '<' : '>'; const R0 = ref && (ref.int ? same1(ref, C2.find(x => !x.int) || C2[0]) : ref); if (R0 && C2.some(x => !x.int) && (p = add(() => pPick(R0, C2.length <= 6 ? C2.map(x => same1(x, R0)) : [], rel), 'pick'))) return p; }
      const mg = q.match(new RegExp('\\b(' + bigNm + '|' + smlNm + ')\\b', 'i')), big = mg && new RegExp('^(' + bigNm + ')$', 'i').test(mg[1]);
      if (mg && !yn && !RQ.some(r => r.op.some(o => /[+×÷]/.test(o)))) { const L = (C2.length >= 2 && C2.some(x => !x.int) ? C2 : ch.length ? (Iq.length >= 2 ? Iq.filter(x => !x.int) : Ip.filter(x => !x.int)) : Iq.filter(x => !x.int).length >= 2 ? Iq.filter(x => !x.int) : Ip.filter(x => !x.int)).slice(0, 5); const f = L.find(x => !x.int); if (L.length >= 2 && f && !/how (many|much)|difference/i.test(q)) { const M = L.map(x => x.int ? same1(x, f) : x); if ((p = add(() => pMost(M, big), 'most'))) return p; if (L.length === 2 && (p = add(() => cmp(M), 'cmp2'))) return p; } }
      // a claim: "0.22 + 0.88 = 1", "2/5 is equivalent to 2/4", "3/8 > 1/4"
      const qc = q.replace(/= \d+ and \[[^;]*/g, '= []').replace(/ (?:is|are) (?:equal|equivalent) to | is the same (?:amount )?as /gi, ' = ').replace(/ is (?:greater|more|bigger) than /gi, ' > ').replace(/ is (?:less|smaller) than /gi, ' < ').replace(/(\d\/\d+) (?:is|make|are) 1 whole/gi, '$1 = 1 ').replace(/\bIs (\S+) = /, '$1 = ').replace(/ equivalent to /, ' = ').replace(/\bIs (?=\d)/g, ''), RC = yn ? runs(qc).concat(/= \d+ and \[/.test(q) ? RP : RR) : RR;
      const claims = RC.map(r => ({ r, S: sides(r) })).filter(c => c.S.rel.length === 1 && c.S.S.every(full) && /[=<>]/.test(c.S.rel[0]));
      if (yn || /\{(true|false)\}/i.test(q)) {
        for (const c of claims.slice(0, 1)) {
          const [a, b] = c.S.S, rel = c.S.rel[0], sum = a.n.length > 1 ? a : b.n.length > 1 ? b : null, one = sum === a ? b : a;
          if (!sum) { const x = itemOf(a.n[0]), y = itemOf(b.n[0]); if (!x || !y || (x.int && y.int)) continue; const real = near(x.v, y.v) ? '=' : x.v < y.v ? '<' : '>', tr = real === rel; if ((p = add(() => { const P = cmp([x, y], { tail: () => tr ? `This is ${An('true')}.` : `${x.t} ${rel} ${y.t} is ${An('false')}.` }); if (P) { P.yn = tr; delete P.signs; P.kind = 'claim'; } return P; }, 'claim'))) return p; }
          else if (one.n.length === 1) { const y = itemOf(one.n[0]); if (y && (p = add(() => { const P = calc(sum); if (!P || Array.isArray(P.ans)) return null; const v = P.ans, real = near(v, y.v) ? '=' : v < y.v ? '<' : '>', tr = sum === a ? real === rel : (real === '=' ? '=' : real === '<' ? '>' : '<') === rel; P.yn = tr; P.claim = tr; const S = P.st[P.st.length - 1]; S.say = S.say.replace('<span class="dm-whyl">', ` The number sentence is ${An(tr ? 'true' : 'false')}.<span class="dm-whyl">`); return P; }, 'claim-sum'))) return p; }
        }
        const F2 = Iq.filter(x => !x.int); if (F2.length === 2 && /equivalent|equal to|same (amount|as|length|size)|same\b/i.test(q) && !RQ.some(r => r.op.some(o => /[+×÷-]/.test(o)))) { const e = near(F2[0].v, F2[1].v); if ((p = add(() => { const P = cmp(F2, { tail: () => `They are ${An(e ? 'equal' : 'not equal')}.` }); if (P) { P.yn = e; delete P.signs; } return P; }, 'same?'))) return p; }
        if (F2.length >= 2 && mg) { if ((p = add(() => { const P = cmp(F2.slice(0, 2)); if (P) { P.words = 1; delete P.signs; P.ans = null; } return P; }, 'who'))) return p; }
        if (F2.length < 2) { const G2 = Ip.filter(x => !x.int && !x.pct); if (G2.length >= 2 && !/count/i.test(q) && !RP.some(r => r.op.some(o => /[+×÷-]/.test(o))) && !claims.length && (p = add(() => { const P = cmp(G2.slice(0, 2)); if (P) { P.words = 1; delete P.signs; P.ans = null; } return P && G2.slice(0, 2).every(x => (q + ' ' + (Q.A || '')).replace(/\s/g, '').includes(x.t.replace(/\s/g, ''))) ? P : null; }, 'who-pic'))) return p; }
      }
      /* 4 sums */
      const tryRuns = (R, src) => {
        for (const r of R) { if (r.op.includes('?')) continue; const { S } = sides(r), known = S.filter(s => s.n.length > 1 && full(s)); let P;
          if (S.length === 1 || known.length) { const k = known[0] || (full(S[0]) && S[0].n.length > 1 ? S[0] : null); const dq = S.some(z => z.n.length === 1 && z.n[0].box != null && (z.n[0].dec || /\./.test(z.n[0].box))) && k && k.n.every(x => !x.dec); const oth = S.find(z => z !== k && z.n.length === 1 && full(z)), ov = oth && itemOf(oth.n[0]); if (k && (P = add(() => { const c = calc(k, dq ? { dout: true } : null); return c && ov && !Array.isArray(c.ans) && !near(c.ans, ov.v) && !yn ? null : c; }, src + 'calc'))) return P; }
          for (let si = 0; si + 1 < S.length; si++) { const a = S[si], b = S[si + 1];
            // f of [] = part
            for (const [s1, s2] of [[a, b], [b, a]]) {
              if (s2.n.length !== 1 || !full(s2) || s1.n.length < 2) continue; const t = itemOf(s2.n[0]); if (!t) continue; const bi = s1.n.findIndex(x => x.box != null), nb = s1.n.filter(x => x.box != null).length; if (nb !== 1) continue; const kn = s1.n.filter((_, i) => i !== bi).map(itemOf); if (kn.some(x => !x)) continue;
              if (s1.op[0] === 'of' && bi === 1 && t.int) { if ((P = add(() => pFindW(kn[0].c, kn[0].d, t.c), src + 'findw'))) return P; continue; }
              const D = kn.reduce((x, y) => lcm(x, y.d), 1), dec = DEC(kn.concat([t])), KS = kn.length === 1 ? kn[0] : item(dec ? kn.map(x => x.t).join(' + ') : kn.map(x => x.t).join(' + '), D, kn.reduce((x, y) => x + y.c * D / y.d, 0), { dec });
              const fr = kn.concat([t]).some(x => !x.int); if (!fr) continue;
              if (s1.op.every(o => o === '+')) { if ((P = add(() => pMiss(KS, t, { dec, rev: bi === 0 }), src + 'miss'))) return P; }
              else if (s1.op.length === 1 && s1.op[0] === '-') { if (bi === 1) { if ((P = add(() => pTook(kn[0], t), src + 'took'))) return P; } else if ((P = add(() => pAdd([t, kn[0]], { dec, mixed: t.mix || kn[0].mix }), src + 'start'))) return P; }
              else if (s1.op.length === 1 && s1.op[0] === '×' && !t.int) { const k = kn[0]; if (!k.int && k.d === t.d && (P = add(() => pGroups(t.c, t.d, k.c), src + 'groups'))) return P; if (k.int && t.c % k.c === 0 && (P = add(() => pGroups(t.c, t.d, t.c / k.c), src + 'groups2'))) return P; }
            }
            if (a.n.length === 1 && b.n.length === 1) { const x = a.n[0], y = b.n[0];
              if (S.length > 2 && x.box == null && S.every(s => s.n.length === 1 && s.n[0].f && s.n[0].f.d)) { const L = S.slice(1).filter(s => s.n[0].f.n == null).map(s => ({ c: itemOf(x).c, d: x.f.d, D: s.n[0].f.d, ask: 'n' })); if (L.length > 1 && x.v != null && !x.f.mix && (P = add(() => pEquiv(L), src + 'chain'))) return P; }
              if (x.box == null && y.box != null && (P = add(() => pSame(x, y, Q), src + 'same'))) return P; if (y.box == null && x.box != null && (P = add(() => pSame(y, x, Q), src + 'same'))) return P; }
          }
          if (S.length === 1 && r.open === '=' && r.n.length > 1) { if ((P = add(() => calc({ n: r.n, op: r.op }), src + 'calc'))) return P; }
        } return null;
      };
      // several "x = []" of one kind: the first two together
      const eqs = RR.map(r => sides(r)).filter(s => s.S.length === 2 && s.S.every(k => k.n.length === 1) && s.S[0].n[0].f && s.S[0].n[0].box == null && s.S[0].n[0].v != null && s.S[1].n[0].f && s.S[1].n[0].f.d && s.S[1].n[0].f.n == null);
      if (eqs.length >= 2 && eqs.length <= 3 && new Set(eqs.map(s => JSON.stringify(s.S.map(y => y.n[0] && y.n[0].f && [y.n[0].f.n, y.n[0].f.d])))).size > 1) { const L = eqs.slice(0, 2).map(s => { const x = itemOf(s.S[0].n[0]); return { c: x.c, d: x.d, D: s.S[1].n[0].f.d, form: x.mix ? 'mix' : '', ask: 'n', m2: s.S[1].n[0].f.mix }; }); if (L.every(e => e.D !== e.d && (e.form === 'mix') === !!e.m2) && L[0].d === L[1].d && L[0].D === L[1].D && (p = add(() => pEquiv(L), 'eq2'))) return p; }
      if (/same (?:size|amount)/i.test(q) && !Iq.some(x => !x.int)) { const r = runs(A).map(sides).find(k => k.S.length === 2 && /[=<>]/.test(k.rel[0]) && k.S.every(z => z.n.length === 1)), a = r && itemOf(r.S[0].n[0]), b = r && itemOf(r.S[1].n[0]); if (a && b && !a.int && !b.int && (p = add(() => { const P = cmp([a, b]); if (P) { P.words = 1; delete P.signs; P.ans = null; } return P; }, 'same-A'))) return p; }
      const F = Iq.filter(x => !x.int), one = F[0] || Ip.find(x => !x.int), N = Iq.filter(x => x.int);
      if (F.length === 2 && !RQ.length && !ch.length && F[0].v > F[1].v && /\b(left|remains?|remaining)\b/i.test(q) && (p = add(() => pSub(F[0], F[1], { dec: DEC(F), mixed: F.some(x => x.mix) }), 'left'))) return p;
      { const m = runs(A + ' ').map(sides).find(k => k.S.length >= 1 && k.S.some(z => z.n.length > 1 && z.op.every(o => o === '+') && full(z))), z = m && m.S.find(z => z.n.length > 1), L = z ? z.n.map(itemOf) : null, src = Iq.concat(Ip).filter(x => !x.int); if (L && L.every(x => x && !x.int && !x.dec && !x.mix && x.d === L[0].d) && src.length && /decompos|(?:partition|break (?:it |them )?apart)|sum|complete|ways|colou?rs|break|split/i.test(q)) { const S = L.reduce((a, x) => a + x.c, 0), t = src.concat(Iq.filter(x => x.v === 1)).find(x => near(x.v, S / L[0].d)); if (t && !RQ.some(r => r.op[0] === '+') && (p = add(() => pDecomp(t.t, L.map(x => x.c), L[0].d), 'decompose'))) return p; } }
      if ((p = tryRuns(RQ, 'q-'))) return p; if ((p = tryRuns(RP, 'p-'))) return p;
      { const m = q.match(/if (\d+)\/(\d+) is (\d+), the whole is (\d+)/i); if (m && (p = add(() => { const P = pFindW(+m[1], +m[2], +m[3]); if (!P) return null; P.yn = P.ans === +m[4]; P.st[2].say = P.st[2].say.replace('<span class="dm-whyl">', ` The sentence is ${An(P.yn ? 'true' : 'false')}.<span class="dm-whyl">`); return P; }, 'if-whole'))) return p; }
      if (/simplif|simplest form|lowest terms/i.test(q) && one && !one.int && !one.dec) { const g = gcd(one.c, one.d); if (g > 1 && one.d / g > 1 && (p = add(() => pEquiv([{ c: one.c, d: one.d, D: one.d / g, form: one.mix ? 'mix' : '', ask: 'n' }]), 'simplify'))) return p; }
      if (F.length === 2 && /same (?:length|size|amount)/i.test(q) && /wrong|why|right|are the/i.test(q) && (p = add(() => { const P = cmp(F); if (P) { P.words = 1; delete P.signs; P.ans = null; } return P; }, 'same-why'))) return p;
      { const m = q.match(/\[\d*\]\/(\d+) (?:make|makes|=|in|is) ?1 whole/i); if (m && (p = add(() => pWhole(+m[1]), 'make-1w'))) return p; }
      if (/how many (?:full |whole )?(?:wholes|cakes|pizzas)|how many whole/i.test(q)) { const x = Iq.concat(Ip).find(y => !y.int && !y.dec && !y.mix && y.c >= y.d); if (x && (p = add(() => { const P = pToMixed(x.c, x.d); if (P && !lands(P, Q, bx)) P.ans = Math.floor(x.c / x.d); return P; }, 'wholes-in'))) return p; }
      { const m = raw.match(/(\d+) (?:of 100 |small )?squares[^.]*shaded[^]*?percent/i); if (m && isDec && (p = add(() => { const P = pDec(+m[1], 100, 'pic', 'p'); if (P) P.ans = +m[1]; return P; }, 'sq-pct'))) return p; }
      if (yn && /unit fraction/i.test(q) && one && !one.int && (p = add(() => pUnit1(one.c, one.d), 'unit1'))) return p;
      if (/how many (?:lines|marks)/i.test(q) && /equal/i.test(q)) { const m = raw.match(/(\d+) equal/); if (m && (p = add(() => pLines(+m[1]), 'lines'))) return p; }
      if (/\b(?:draw (?:an )?arrows?|mark|label)\b/i.test(q) && !/how many/i.test(q)) { const L = (Iq.filter(x => !x.int).length ? Iq : Ip).filter(x => !x.int).slice(0, 3); if (L.length && L.every(x => x.d === L[0].d)) { const d = L[0].d, W = Math.ceil(Math.max(...L.map(x => x.v)) - 1e-9); if ((p = add(() => pMark(L, d, Math.max(1, W)), 'mark'))) return p; } }
      { const m = q.match(/((?:0?\.\d, ){2,})(\[\d*\.?\d*\])/); if (m && /count|next/i.test(q)) { const L = m[1].match(/\.\d/g).map(x => +x.slice(1)), n = L[L.length - 1] * 2 - L[L.length - 2]; if (n <= 10 && (p = add(() => pArrow([n], 10, 1, 0, { dec: true, miss: true }), 'count-dec'))) return p; } }
      /* 5a words about the numbers themselves */
      { const m = q.match(/\b(denominator|numerator|bottom number|top number)\b[^?.]*?\b(?:of|in) (\d+)\/(\d+)|(?:in|of) (\d+)\/(\d+)[^?.]*\b(denominator|numerator|bottom number|top number)\b/i); if (m && /\bwhich|\bwhat|\bwrite|\bcircle/i.test(q) && !/mistake|wrong|same/i.test(q)) { const w = (m[1] || m[6]).toLowerCase(), n = +(m[2] || m[4]), d = +(m[3] || m[5]); if ((p = add(() => pTopBot(n, d, /denom|bottom/.test(w)), 'top-bottom'))) return p; } }
      if (/\b(denominator|numerator)\b/i.test(q) && !/missing/i.test(q) && !F.length && cden > 1 && (!csh || csh <= cden) && !/mistake|same|different/i.test(q)) { const w = q.match(/\b(denominator|numerator)\b/i)[1].toLowerCase(), P0 = [].concat(bx.map(Number), AI.map(x => x.c)); if (P0.includes(w === 'denominator' ? cden : csh || 1) && (p = add(() => pTopBot(csh || 1, cden, w === 'denominator'), 'tb-cfg'))) return p; }
      if (/which letter shows/i.test(q) && F.length === 1 && !one.dec && (p = add(() => { const P = pMark([one], one.d, Math.max(1, Math.ceil(one.v))); if (P) P.st[2].say = P.st[2].say.replace(/^Mark ([^]*?) on the line\./, `$1 is here. Look for the letter at this mark.`); return P; }, 'letter'))) return p;
      if (/unit fraction/i.test(q) && !/write a|multipl/i.test(q)) { const non = /non-unit/i.test(q), L = (C2.length ? C2 : Iq.filter(x => !x.int).length ? Iq.filter(x => !x.int) : Ip).filter(x => x && !x.int && !x.dec && x.c <= x.d); if (L.length && (p = add(() => pUnit(L.slice(0, 6), non), 'unit-frac'))) return p; }
      if (/multiply each part/i.test(q)) { const M = A.match(/^\W*(\d+) × (\d+) = \d+\b[^\d]*(\d+)\/(\d+) × (\d+)\b/), x = M && M[2] === M[5] && item(`${M[1]} ${M[3]}/${M[4]}`, +M[4], M[1] * M[4] + +M[3]), n = x && +M[2], w = x && Math.floor(x.c / x.d), r = x && x.c % x.d; if (x) x.mix = true;      // 2 2/5 × 3: the wholes, then the parts
        if (n && (p = add(() => { const P = pMul(x, n, { mixed: 1 }); if (P) P.st[2].say = P.st[2].say.replace(/^Count [^]*? So /, `Wholes: ${w} × ${n} = ${Bo(w * n)}. Parts: ${T(r, x.d)} × ${n} = ${Bo(r * n > x.d ? mx(r * n, x.d) : T(r * n, x.d))}. So `); return P; }, 'times-parts'))) return p; return null; }
      if (/((?:partition|break (?:it |them )?apart)|split|break).*(whole number and a fraction|wholes? and|mixed number)/i.test(q)) { const x = Iq.concat(Ip).find(y => y.mix); if (x && (p = add(() => pMixParts(Math.floor(x.c / x.d), x.c % x.d, x.d), 'mix-parts'))) return p; }
      { const m = raw.match(/(\d+) wholes? of (\d+) parts/i); if (m && (p = add(() => { const P = pToImproper(+m[1], 0, +m[2]); if (P) { P.ans = [m[1] * m[2]]; } return P; }, 'wholes-parts'))) return p; }
      { const m = q.match(/(\d+)\/100 = \[?\d*\]?\/10 \+ \[?\d*\]?\/100/); if (m && (p = add(() => pSplit(+m[1]), 'split-f'))) return p; }
      { const m = q.match(/how many (hundredths|tenths|\w+ths)[^?]*?(?:in|make|equal|is) (1\/\d+)/i) , a = m && itemOf(tokens(m[2])[0]), D = m && WD[m[1].toLowerCase()]; if (a && D && D !== a.d && (p = add(() => pEquiv([{ c: 1, d: a.d, D, ask: 'n' }]), 'how-many-in'))) return p; }
      { const fr = Iq.filter(x => !x.int && !x.dec); if (fr.length === 1 || (!fr.length && Ip.length)) { const x = fr[0] || Ip.find(y => !y.int && !y.dec), r = x && runs(A).map(sides).find(k => k.S.length >= 2 && k.rel[0] === '=' && k.S[0].n.length === 1 && k.S[1].n.length === 1 && near((itemOf(k.S[0].n[0]) || {}).v, x.v)), y = r && itemOf(r.S[1].n[0]); if (y && near(y.v, x.v) && !y.int && !y.dec && y.d !== x.d && !/add|subtract|total|altogether|\+/i.test(q) && (p = add(() => pEquiv([{ c: x.c, d: x.d, D: y.d, form: x.mix ? 'mix' : '', ask: 'n' }]), 'equiv-A'))) return p; } }
      if (/\bis (?:1|one|a|\d+)\/\d+ (?:shaded|colou?red)|(?:does|do) (?:this|it|the \w+) show/i.test(q) && one && cden && csh > 0 && (p = add(() => pIs(one.c, one.d, csh, cden, cfg), 'is-shaded'))) return p;
      { const m = q.match(/(\d+)\/(\d+) is [^.;]*?groups? of (\d+)\/(\d+)/i) || q.match(/(\d+)\/(\d+) = \[?\d*\]? ?(?:groups of|×|lots of) (\d+)\/(\d+)/i); if (m && m[2] === m[4] && (p = add(() => pGroups(+m[1], +m[2], +m[3]), 'groups-w'))) return p; }
      { const m = q.match(/how many (tenths|hundredths|thousandths) (?:are )?(?:there )?in (\d*\.\d+|\d+\/\d+)/i) || q.match(/number of (tenths|hundredths|thousandths) in (\d*\.\d+)/i) || (() => { const k = q.match(/(\d+\/10|\d*\.\d+) (?:as|in|is how many|= how many) (tenths|hundredths|thousandths)/i); return k && [0, k[2], k[1]]; })(); if (m) { const a = itemOf(tokens(m[2])[0]), D = WD[m[1].toLowerCase()]; if (a && a.d === D && (p = add(() => { const P = pDec(a.c, D, 'd', 'w', { at: a.t }); if (P) P.ans = a.c; return P; }, 'how-many-dec'))) return p; if (a && D > a.d && a.d >= 10 && (p = add(() => pEquiv([{ c: a.c, d: a.d, D, ask: 'n' }]), 'how-many-dec2'))) return p; } }
      { const m = q.match(/\bafter 0\.(\d)\b/i); if (m && (p = add(() => { const P = pAdd([item('0.' + m[1], 10, +m[1], { dec: true }), item('0.1', 10, 1, { dec: true })], { dec: true }); if (P && +m[1] === 9) { P.words = 1; } return P; }, 'after'))) return p; }
      { const m = raw.match(/QR (\d+) and (\d+) (?:dh|dirhams?)\b/i); if (m && +m[1] < 3 && +m[2] < 100 && !ch.length && (p = add(() => pDec(+m[1] * 100 + +m[2], 100, 'w', 'd', { at: `QR ${m[1]} and ${m[2]} dh`, bt: 'QR ' + decT(+m[1] * 100 + +m[2], 100) }), 'money'))) return p; }
      { const m = raw.match(/(\d+) out of 10 parts are shaded/i); if (m && /%/.test(raw) && (p = add(() => { const P = pDec(+m[1], 10, 'pic', 'p'); if (P) P.ans = +m[1] * 10; return P; }, 'of10-pct'))) return p; }
      if (/small square is 1 (?:dirham|dh)/i.test(raw) && cden === 100 && csh > 0 && csh <= 100) { if (/how many (?:dirhams|dh)/i.test(raw) ? (p = add(() => { const P = pDec(csh, 100, 'pic', 'w', { bt: pl(csh, 'dirham') }); if (P) P.ans = csh; return P; }, 'dirhams')) : (p = add(() => pDec(csh, 100, 'pic', 'd', { bt: 'QR ' + decT(csh, 100) }), 'dirhams-d'))) return p; }
      { const x = RR.map(sides).find(k => k.S.length === 2 && k.S.every(z => z.n.length === 1) && k.S[0].n[0].box == null && k.S[0].n[0].f && k.S[0].n[0].f.mix && k.S[1].n[0].f && k.S[1].n[0].f.mix && k.S[1].n[0].f.d === k.S[0].n[0].f.d && k.S[1].n[0].f.w === k.S[0].n[0].f.w - 1); if (x) { const f = x.S[0].n[0].f; if ((p = add(() => pRegroup(f.w, f.n, f.d), 'regroup'))) return p; } }
      if (/draw the whole|find the whole shape|the whole (?:shape|bar)/i.test(q) && one && one.c === 1 && (p = add(() => { const P = pWhole(one.d); P.ans = null; return P; }, 'draw-whole'))) return p;
      if (/circle|which|find|(?:tick|check(?: off)?)/i.test(q) && !/^\W*(colou?r|shade)/i.test(q) && /\b(shapes?|circles?|bars?|pictures?|ones?)\b/i.test(q) && /^[A-H]\b/.test((Q.pic[0] || 'A')) && !yn) {
        if (one && !one.mix && !one.dec && one.c <= one.d && !ch.some(c => /\d/.test(c)) && (p = add(() => { const P = pShade(one.c, one.d, { tail: `Look for a shape with ${An(`${one.c} of ${one.d}`)} equal parts shaded.` }); if (P) { P.kind = 'find-shape'; P.ans = null; } return P; }, 'find-shape'))) return p;
        { const m = raw.match(/(\d+) of (\d+) equal parts/i); if (m && (p = add(() => { const P = pShade(+m[1], +m[2], { tail: `Look for a shape with ${An(`${m[1]} of ${m[2]}`)} equal parts shaded.` }); if (P) { P.kind = 'find-shape'; P.ans = null; } return P; }, 'find-n-of-d'))) return p; }
        if (/equal parts/i.test(q) && !/how many|\bdraw\b/i.test(q) && (cden > 1) && (p = add(() => { const m = raw.match(/(\d+) equal/), P = pEqual(m ? +m[1] : cden, true); if (P) { P.kind = 'find-shape'; P.ans = null; const S = P.st[2]; S.say = S.say.replace('<span class="dm-whyl">', ' Look for shapes like this.<span class="dm-whyl">'); } return P; }, 'find-equal'))) return p; }
      if (/(?:says|this is|shows?).*\d\/\d/i.test(q) && /shaded|this is|mistake|show/i.test(q) && one && cden && csh > 0 && !one.dec && !F[1] && (p = add(() => pIs(one.c, one.d, csh, cden, cfg), 'says-shaded'))) return p;
      if (/make 1\b|equal to 1\b|total of 1\b/i.test(q) && ch.length > 1) { const c = ch.map(x => runs(units(x))[0]).filter(Boolean).find(r => { const L = r.n.map(itemOf); return r.op.every(o => o === '+') && L.every(Boolean) && near(L.reduce((a, x) => a + x.v, 0), 1); }); if (c && (p = add(() => { const P = calc({ n: c.n, op: c.op }); if (P) { P.words = 1; const S = P.st[P.st.length - 1]; S.say = S.say.replace('<span class="dm-whyl">', ' Check each pair the same way.<span class="dm-whyl">'); } return P; }, 'pairs-1'))) return p; }
      if (/(each|1) (?:interval|part|space|gap)|interval worth/i.test(q) && (AF[0] ? AF[0].c === 1 && !AF[0].mix && !AF[0].dec : csh === 1 && cden > 1) && (p = add(() => pEach(AF[0] ? AF[0].d : cden), 'each'))) return p;
      /* 5 words */
      // conversions
      if (/mixed number/i.test(q) && one && !one.dec && !one.mix && one.c > one.d && (p = add(() => pToMixed(one.c, one.d), 'w-mixed'))) return p;
      if (/improper/i.test(q) && one && one.mix && (p = add(() => pToImproper(Math.floor(one.c / one.d), one.c % one.d, one.d), 'w-impr'))) return p;
      if (/\bpercent|%/i.test(q) && one && !one.pct && (p = add(() => [10, 100].includes(one.d) ? pDec(one.c, one.d, one.dec ? 'd' : 'f', 'p', { at: one.t }) : pConv(one.c, one.d, 'p'), 'w-pct'))) return p;
      if (/\bdecimal|\bas a (number|sum)/i.test(q) && one) {
        if (one.dec && !one.pct && !/as a (percent|decimal)/i.test(q) && (p = add(() => pDec(one.c, one.d, 'd', 'f', { at: one.t }), 'w-dec-f'))) return p;
        if (!one.dec && [10, 100, 1000].includes(one.d)) { const wd = /tenths?|hundredths?/i.test(raw) && !/\d\s*\/\s*\d/.test(raw); if ((p = add(() => pDec(one.c, one.d, wd ? 'w' : 'f', 'd', wd ? {} : { at: one.t }), 'w-f-dec'))) return p; }
        if (one.pct && (p = add(() => pDec(one.c, 100, 'p', 'd'), 'w-p-dec'))) return p;
        if (!one.dec && ![10, 100, 1000].includes(one.d) && (p = add(() => pConv(one.c, one.d, 'd'), 'w-conv'))) return p;
      }
      if (/as a fraction|write .*fraction/i.test(q) && one) { if (one.dec && (p = add(() => pDec(one.c, one.d, one.pct ? 'p' : 'd', 'f', { at: one.t }), 'w-frac'))) return p; if (!one.dec && !/\d\s*\/\s*\d/.test(raw) && !/shaded|how much|part/i.test(q)) { if ([10, 100].includes(one.d) && isDec) { if ((p = add(() => pDec(one.c, one.d, 'w', 'f'), 'w-wf'))) return p; } else if ((p = add(() => pShade(one.c, one.d), 'w-shade'))) return p; } }
      // hundredths and tenths in words
      { const m = raw.match(/(\d+) hundredths? as tenths|(\d+\.\d\d) (?:as|=) ?\[?\d*\]? tenths? and/i); if (m) { const c = m[1] ? +m[1] : Math.round(+m[2] * 100); if ((p = add(() => pSplit(c), 'split'))) return p; } }
      { const m = raw.match(/(\d*\.\d+) (?:=|is) (?:how many|\[?\d*\]?) ?(tenths|hundredths)/i); if (m) { const a = itemOf(tokens(m[1])[0]), D = /tenth/i.test(m[2]) && !/hund/i.test(m[2]) ? 10 : 100; if (a && a.d === D && (p = add(() => { const P = pDec(a.c, a.d, 'd', 'w', { at: a.t }); if (P) P.ans = [a.c]; return P; }, 'd-w'))) return p; if (a && a.d === 10 && D === 100 && (p = add(() => { const P = pEquiv([{ c: a.c, d: 10, D: 100, ask: 'n' }]); return P; }, 'd-w2'))) return p; } }
      { const m = q.match(/how many (halves|thirds|fourths|quarters|fifths|sixths|sevenths|eighths|ninths|tenths|hundredths)[^.?]*?(?:in|make|equal|are in|is) (?:1|one|the|a|each) ?(whole|one|bar|circle|shape)?|(?:\[\d*\]) (halves|thirds|fourths|quarters|fifths|sixths|sevenths|eighths|ninths|tenths|hundredths) ?(?:\([a-z]+\) )?(?:make|=|in|is) ?1 ?whole|1 (?:whole|one) = \[?\d*\]? ?(halves|thirds|fourths|quarters|fifths|sixths|sevenths|eighths|ninths|tenths|hundredths)/i) || raw.match(/how many (halves|thirds|fourths|quarters|fifths|sixths|sevenths|eighths|ninths|tenths|hundredths)[^.?]*?(?:in|make|equal) (?:1|one|the|a) (whole|one\b)/i); if (m) { const w = (m[1] || m[3] || m[4] || '').toLowerCase(); if (WD[w] && !/1 tenth|1\/10/.test(q) && (p = add(() => pWhole(WD[w]), 'whole'))) return p; } }
      { const m = q.match(/(\d+)\/(\d+) = \[?1?\]? ?(?:1 )?whole/i); if (m && +m[1] === +m[2] && (p = add(() => { const P = pWhole(+m[2]); if (P) P.ans = null; return P; }, 'whole2'))) return p; }
      { const m = q.match(/how many (halves|thirds|fourths|quarters|fifths|sixths|sevenths|eighths|ninths|tenths)[^?]* in (\d+)|(halves|thirds|fourths|quarters|fifths|sixths|sevenths|eighths|ninths|tenths) in (\d+) wholes/i); if (m) { const d = WD[(m[1] || m[3]).toLowerCase()], n = +(m[2] || m[4]); if ((p = add(() => n === 1 ? pWhole(d) : pDivW(n, item('1/' + d, d, 1)), 'in-n'))) return p; } }
      // a fraction of an amount in a story
      { const f = F.find(x => !x.dec && x.c <= x.d) || (Ip.find(x => !x.int && x.c <= x.d)), n = N.filter(x => x.c >= 2).concat(tokens(raw.replace(/\d+\/\d+/g, ' ')).filter(x => x.int).map(itemOf)).concat(Ip.filter(x => x.int && x.c > 1)); if (f && /\bof\b|\bfind\b|how many|how much|how far|how long/i.test(q) && !/shaded/i.test(q)) for (const t of n) { if (AI.length || bx.length) { if ((p = add(() => t.c > f.c && t.c * f.c % f.d === 0 && /\bof\b|how many|how much|how long|how far/i.test(q) ? pOf(f.c, f.d, t.c, '') : null, 'story-of'))) return p; if ((p = add(() => /whole|in all|altogether|total|start|full|\bis \d/i.test(q) && t.c % f.c === 0 ? pFindW(f.c, f.d, t.c) : null, 'story-w'))) return p; } } }
      // a picture: what is not shaded; what is shaded
      const pf0 = picFr();
      if (/how much more|not shaded|unshaded|left over|complement|the rest|is left|more (?:to )?(?:make|fill)|make (?:1 )?whole/i.test(q) && !/true/i.test(q)) {
        const Fq = ch.length ? tokens(units(raw.replace(/\{[^}]*\}/g, ' '))).filter(x => x.k === 'n' && x.box == null).map(itemOf).filter(x => x && !x.int) : F, g = Fq.find(x => x.v < 1) || (ch.length && cden && csh > 0 && csh < cden ? item(T(csh, cden), cden, csh) : null) || (Ip.find(x => !x.int && x.v < 1)); const a = g || (AF.length > 1 ? AF[0] : null) || (cden && csh > 0 && csh < cden ? item(isDec ? decT(csh, cden) : T(csh, cden), cden, csh, { dec: isDec }) : null);
        if (a && (p = add(() => { const dc = !!a.dec, P = pMiss(a, item('1', 1, 1), { dec: dc }); if (P && AI.length && AI.every(x => x.int)) P.ans = Math.round(P.ans * a.d); return P; }, 'rest'))) return p;
      }
      if (/\bpart-?whole\b|bond\b/i.test(q) && Ip.length) { const w = Ip[0], ps = Ip.slice(1); if (ps.length >= 1 && ps.length < 5 && w && (!w.int || !ps[0].int) && (p = add(() => ps[0].v < w.v ? pMiss(ps[0], w, { dec: DEC([w, ps[0]]) }) : null, 'bond'))) return p; }
      { const m = q.match(/(\d+) (?:out )?of (?:the )?(\d+) (?:equal )?parts?/i) || (() => { const a = q.match(/(\d+) (?:equal )?parts?/i), b = q.match(/(\d+) (?:parts? )?(?:is|are) (?:shaded|colou?red)/i); return a && b && +a[1] >= +b[1] && a.index < b.index ? [0, b[1], a[1]] : null; })(); if (m && /what fraction|write|fraction/i.test(q) && (p = add(() => pName(+m[1], +m[2]), 'n-of-d'))) return p; }
      { const m = String(Q.A || '').match(/(\d+) (?:of|out of) (?:the )?(\d+) parts/i); if (m && one && !one.int && !one.dec && /\bshade|\bcolou?r\b/i.test(q) && +m[2] > one.d && near(m[1] / m[2], one.v) && (p = add(() => { const P = pEquiv([{ c: one.c, d: one.d, D: +m[2], ask: 'n' }]); if (P) P.ans = null; return P; }, 'shade-eq'))) return p; }
      if (/\bshade|\bcolou?r\b/i.test(q) && one && !one.dec && !/is shaded|are shaded|shaded\b/i.test(q) && (p = add(() => { const P = one.mix || one.c > one.d ? pShade(one.c, one.d) : pShade(one.c, one.d); if (P) P.ans = null; return P; }, 'shade'))) return p;
      if (/\bshade|\bcolou?r\b/i.test(q) && one && one.dec && !/shaded\b/i.test(q) && (p = add(() => { const P = pDec(one.c, one.d, 'd', 'w', { at: one.t }); if (P) P.ans = null; return P; }, 'shade-dec'))) return p;
      if (/arrows?\b|on (?:the|a) (?:number )?line|number line/i.test(q) && !/\bdraw\b|\bmarks?\b/i.test(q)) { const L = (AF.length ? AF : I.filter(x => x.box != null && !x.int)); if (L.length && L.length < 6 && L.every(x => x.d === L[0].d) && !/interval|jump/i.test(q)) { const d = L[0].d, W = Math.max(1, Math.ceil(Math.max(...L.map(x => x.v)) - 1e-9)); if ((p = add(() => pArrow(L.map(x => x.c), d, W, 0, { imp: L.every(x => /^\d+\s*\/\s*\d+$/.test(String(x.t).trim())), dec: L[0].dec, miss: !/arrow/i.test(q) }), 'arrow'))) return p; } }
      if (/count (?:on |up |back )?in\b|missing fractions?\b.*|next \d (?:numbers|fractions)|what comes next|next (?:number|fraction)|complete the (?:number )?line|missing (?:numbers|fractions) on/i.test(q)) { const L = AF.length ? AF : I.filter(x => x.box != null), G = Iq.concat(Ip).filter(x => !x.int && !x.dec); if (L.length && L.length <= 5) { const d = (L.find(x => !x.int) || G[0] || {}).d, c = L.map(x => x.int ? x.c * d : x.c); if (d && L.every(x => x.int || x.d === d) && (p = add(() => pCount(d, 0, c, Math.max(1, Math.ceil(Math.max(...c, ...G.filter(x => x.d === d).map(x => x.c)) / d)), G.concat(L).some(x => x.mix), /back/i.test(q), L.some(x => !x.int && x.c === x.d), L.some(x => x.dec)), 'count'))) return p; } else if (!L.length && G.length > 1 && G.every(x => x.d === G[0].d)) { const st = G[1].c - G[0].c, l = G[G.length - 1].c + st; if (st === 1 && (p = add(() => pCount(G[0].d, 0, [l], Math.ceil(l / G[0].d), G.some(x => x.mix)), 'count2'))) return p; } }
      if (/equal parts|equally|parts/i.test(q) && /\{(yes|equal|unequal|not equal)\}|are the .*equal|is (?:it|the|each|this)|equal or/i.test(q) || (/\bdoes this show|is (?:one|1|a|1\/\d|half)/i.test(q) && /yes|no/i.test(q + A))) {
        const d = (one && one.d > 1 && one.d <= 8 && one.d) || (cden > 1 && cden <= 8 ? cden : 0), noEq = /not equal|unequal/i.test(A) || cfg.unequal || (/^\W*no\b/i.test(A) && /equal/i.test(q) && !/\d parts/.test(A)), yesA = /^\W*(yes|equal)\b/i.test(A.replace(/^each[^.]*\. */i, ''));
        if (d && noEq && (p = add(() => { const P = pEqual(d, false); P.ans = null; return P; }, 'unequal'))) return p;
        if (d && yesA && !noEq) { if (/shaded|show/i.test(q) && one) { if ((p = add(() => { const P = pName(one.c, one.d); if (P) P.ans = null; return P; }, 'is-frac'))) return p; } if ((p = add(() => { const P = pEqual(d, true); P.ans = null; return P; }, 'equal'))) return p; }
        if (/equal parts/i.test(q) && cfg.unequal && !A.trim() && cden && (p = add(() => { const P = pEqual(cden, false); P.ans = null; return P; }, 'unequal2'))) return p;
      }
      { const m = String(Q.A || '').match(/(\d+) ÷ (\d+) = (\d+) r (\d+)/); if (m && /divid|mixed/i.test(q) && +m[2] <= 12 && +m[2] * +m[3] + +m[4] === +m[1] && (p = add(() => pToMixed(+m[1], +m[2]), 'divide-mixed'))) return p; }
      if (/how many (?:equal )?(?:parts|intervals)|count the (?:equal )?(?:parts|intervals)/i.test(q)) { const d = +bx[0] || (AI[0] && AI[0].int ? AI[0].c : 0) || cden; const d2 = AI.find(x => x.int) ? AI.find(x => x.int).c : d; if (/shaded|colou?red/i.test(q)) { const k2 = AI.length || bx.length ? d2 : csh; if (cden && k2 <= cden && (p = add(() => { const P = pName(k2, cden); if (P) P.ans = [k2]; return P; }, 'n-shaded'))) return p; } else if ((p = add(() => pParts(d2, { n: 0 }), 'parts'))) return p; else if (cden && (p = add(() => pParts(cden, { n: 0 }), 'parts2'))) return p; }
      if (/(?:split|cut|divided) (?:into|in) .*\bor\b/i.test(q) && !/^\W*(the|[A-H])\b/.test(A)) { const m = String(A).toLowerCase().match(/halves|thirds|fourths|quarters|fifths|sixths|eighths/); if (m && (p = add(() => { const P = pParts(UNW[m[0]], { n: 0 }); if (P) P.ans = null; return P; }, 'cut-name'))) return p; }
      if (/\bsplit into|cut into/i.test(q) && /^\W*no\b.*not equal/i.test(A) && cden > 1 && cden <= 8 && (p = add(() => { const P = pEqual(cden, false); P.ans = null; return P; }, 'unequal3'))) return p;
      if (/\{same amount\}/i.test(q) && (p = add(() => { const G = [...new Map(F.concat(AF).filter(x => !x.mix && !x.dec).map(x => [x.t, x])).values()]; if (G.length !== 2) return null; const P = cmp(G); if (P) { P.words = 1; delete P.signs; P.ans = null; } return P; }, 'same-amount'))) return p;
      if (/draw (?:\d+|one|two|three) lines?|draw marks|split|cut|divide|(?:partition|break (?:it |them )?apart)/i.test(q) && /equal (?:parts|intervals)|halves|thirds|fourths|quarters|fifths|sixths|eighths|half\b/i.test(raw) && !F.length && !Ip.some(x => !x.int)) { const m = raw.match(/(\d+|two|three|four|five|six|eight) (?:more )?equal|\b(halves|thirds|fourths|quarters|fifths|sixths|eighths|half)\b/i); const d = m ? (m[1] ? WN[m[1].toLowerCase()] || +m[1] : WD[m[2].toLowerCase()]) : 0; if (d && !(/\bor\b/i.test(q) && (cden || 0) > 1 && cden !== d) && (p = add(() => pCut(d), 'cut'))) return p; }
      if (/shaded|colou?red|how long is the|what fraction|which fraction|how much|write the (?:fraction|decimal|number|percent|improper|mixed)|fraction (?:for|of|shown)|name the|show[ns]?\b/i.test(q) && pf0 && !/circle all|\btwo ways\b|cross/i.test(q) && !(F.length && !ch.length && !F.some(x => pf0 && (near(x.v, pf0.v) || x.pct)))) {
        const a = pf0.pct && cden === 10 && near(csh / 10, pf0.v) ? item(pf0.t, 10, csh, { dec: true, pct: true }) : pf0, dec = a.dec || (isDec && [10, 100, 1000].includes(a.d));
        const notS = /not shaded/i.test(q); if (!notS && a.v <= 4) {
          if (dec && [10, 100, 1000].includes(a.d)) { const to = /percent|%/i.test(q + A) && !/decimal|fraction/i.test(q) ? 'p' : a.dec && !a.pct ? 'd' : a.pct ? 'p' : 'f'; if ((p = add(() => pDec(a.c, a.d, 'pic', to), 'pic-dec'))) return p; }
          else if (!a.dec && (p = add(() => a.v > 1 ? (a.mix ? pToMixedPic(a.c, a.d, true) : pToMixedPic(a.c, a.d, false)) : pName(a.c, a.d), 'pic'))) return p; }
      }
      /* 6 a story: the sum that gives the lesson's own answer */
      const Fp = Ip.filter(x => !x.int), F0 = F.length ? F : Fp.length < 5 ? Fp : [];
      if (F0.length && (AF.length || bx.length) && !ch.length) {
        const X = F0.slice(0, 4), dec = DEC(X), mixed = X.some(x => x.mix), o = { dec, mixed, on: /\bcount on\b/i.test(raw) }, C = [], sumOf = L => { const D = L.reduce((a, x) => lcm(a, x.d), 1); return Object.assign(item(L.map(x => x.t).join(' + '), D, L.reduce((a, x) => a + x.c * D / x.d, 0), { dec, mix: false }), L.length > 1 ? { L: L.map(x => x.t) } : {}); };
        const less = /\b(left|remains?|remaining|than|difference|gives?|gave|eats?|ate|uses?|used|cuts?|spills?|takes?|pours?|loses?|further|farther|rest|still|other part|subtract|take away|count back|away|how (?:many|much) more)\b/i.test(q), more = /\b(total|altogether|in all|sum|add|adds|then|and|count on|start|how far|how long|how tall|grows|how much|part-whole|join|both|together)\b/i.test(q) || RP.some(r => r.op.includes('+')), times = /\b(each|every|times|per|needs?|altogether|for 1|packs?|groups?|same)\b/i.test(q) || RP.some(r => r.op.includes('×'));
        if (X.length >= 2) { const s = () => pAdd(X, o), t = () => X.length > 2 ? pSub(X[0], sumOf(X.slice(1)), o) : X[0].v >= X[1].v ? pSub(X[0], X[1], o) : pSub(X[1], X[0], o); C.push(...(less ? (more ? [t, s] : [t]) : more ? [s] : [])); if (less) C.push(() => pMiss(sumOf(X), item('1', 1, 1), o)); }
        if (X.length < 3) N.filter(x => x.c > 1 && x.c <= 12).slice(0, 2).forEach(n => { C.push(...(less ? [() => pSub(n, X[0], o)] : []), ...(more && X.length === 1 ? [() => pAdd([X[0], n], o)] : []), () => (dec || !times ? null : pMul(X[0], n.c, { first: 'n', mixed })), () => (dec || X[0].mix || !/share|equal|each|split|divid/i.test(q) ? null : pDivF(X[0], n.c)), () => (dec || !/each|how many/i.test(q) ? null : pDivW(n.c, X[0]))); });
        if (X[0].v < 1 && X.length === 1 && (less || /whole|complement|make 1/i.test(q)) && !/(is|are) shaded/i.test(q)) C.push(() => pMiss(X[0], item('1', 1, 1), o));
        const vA = values(Q.A).concat(bx.map(num1).filter(Number.isFinite)); if (X.length === 1 || !X.some((x, i) => i && near(x.v, X[0].v) && x.d !== X[0].d)) for (const f of C) { if ((p = add(() => { const P = f(); return P && !Array.isArray(P.ans) && vA.some(v => near(v, P.ans)) ? P : null; }, 'story'))) return p; }
      }
      /* 7 the rest: the lesson's own answer says what the picture shows */
      const inA = v => AI.concat(I.filter(x => x.box != null)).some(x => near(x.v, v)), solo = f => { const P = f(); if (P) P.ans = null; return P; };
      { // a number on its own beside a sign is a bottom number: "10 | − | 4 | 10 | = | 5 | 10" is []/10 − 4/10 = 5/10
        const G = [[]], ops = []; for (const t0 of Q.pic) { const t = t0.replace(/[−–]/g, '-').trim(); if (/^[+\-=]$/.test(t)) { ops.push(t); G.push([]); } else if (/^\d+$/.test(t)) G[G.length - 1].push(+t); else break; }
        const D = (G.find(g => g.length === 2) || [])[1]; if (D && ops.length > 1 && /missing|complete/i.test(q) && AI.length === 1) { const S = G.map((g, i) => g.length === 2 ? T(g[0], g[1]) : g.length === 3 ? `${g[0]} ${g[1]}/${g[2]}` : g.length === 1 && g[0] === D ? `[]/${D}` : g.length === 1 ? String(g[0]) : '[]'); let L = null; const R = runs(S.map((x, i) => (i ? ops[i - 1] + ' ' : '') + x).join(' ')).map(r => { const Z = sides(r); return Z; })[0];
          if (R && S.filter(x => /\[/.test(x)).length === 1) { for (let i = 0; i + 1 < R.S.length; i++) for (const [x, y] of [[R.S[i], R.S[i + 1]], [R.S[i + 1], R.S[i]]]) { const bi = x.n.findIndex(z => z.box != null); if (bi < 0 || x.n.length !== 2 || y.n.some(z => z.box != null)) continue; const o = x.op[0], k = itemOf(x.n[1 - bi]), tot = y.n.length === 1 ? itemOf(y.n[0]) : y.op.every(z => z === '+') ? item(T(y.n.reduce((a, z) => a + z.f.n, 0), D), D, y.n.reduce((a, z) => a + z.f.n, 0)) : null; if (!k || !tot) continue;
            const f = o === '+' ? () => pMiss(k, tot, { rev: bi === 0 }) : bi === 1 ? () => pTook(k, tot) : () => pAdd([tot, k], {}); if ((p = add(() => { const P = f(); return P && (near(P.ans * D, AI[0].v) || near(P.ans, AI[0].v)) ? solo(() => P) : null; }, 'miss-num'))) return p; } } } }
      if (cden > 1 && cden <= 24 && csh > 0 && csh <= cden && !cfg.unequal && /shaded|\bred\b|circled|colou?red|which fraction|the fraction/i.test(q) && !/not (?:shaded|a )|1 whole|mistake|wrong|\bright\b|says|clock|minute|left/i.test(raw)) {
        const nb = bx.filter(b => /^\d+$/.test(b)).map(Number), ai = AI.map(x => x.int ? x.c : null), ok2 = (nb.length === 2 && nb[0] === csh && nb[1] === cden) || (nb.length === 1 && nb[0] === csh) || (!nb.length && ai.length && ai[0] != null && (String(ai[0]) === `${csh}${cden}` || (/how many/i.test(q) && ai[0] === csh)));
        if (ok2 && (p = add(() => solo(() => pName(csh, cden)), 'boxes'))) return p; }
      if (/numerator and the denominator are the same|why (\d+)\/\1 is 1 whole|(\d+)\/\2 is less than 1 whole|which fraction is 1 whole|count the \w+ in 1 whole/i.test(raw)) { const m = raw.match(/(\d+)\/\1(?!\d)/), d = m ? +m[1] : cden; if (d > 1 && (p = add(() => solo(() => pWhole(d)), 'whole-why'))) return p; }
      if (!F.length && !Ip.some(x => !x.int)) { const m = runs(A).map(sides).find(k => k.S.length === 2 && k.rel[0] === '=' && k.S.every(z => z.n.length === 1)), a = m && itemOf(m.S[0].n[0]), b = m && itemOf(m.S[1].n[0]); if (a && b && near(a.v, b.v) && !a.int && !a.mix && a.c > a.d && b.mix && a.d === cden && a.c === csh && (p = add(() => pToMixed(a.c, a.d), 'two-ways'))) return p; }
      { const m = A.match(/(\d+) × (1\/\d+) = (\d+\/\d+)/); if (m && /multiplication/i.test(q) && (p = add(() => pMul(itemOf(tokens(m[2])[0]), +m[1], { first: 'n' }), 'mult-A'))) return p; }
      if (/^\W*\d+\W*$/.test(A) && RP.some(r => r.op.includes('×'))) { const u = Ip.filter(x => x.c === 1 && !x.int), n = +A.match(/\d+/)[0]; if (u.length === n + 1 && u.every(x => x.d === u[0].d) && (p = add(() => solo(() => pMul(u[0], n, { first: 'n' })), 'mult-n'))) return p; }
      // the same amount: two fractions of the answer, or a fraction and its choices
      if (/same amount/i.test(q)) { const G = [...new Map(AF.filter(x => !x.mix && !x.dec).map(x => [x.t, x])).values()], o = tokens(units(raw.replace(/\{[^}]*\}/g, ' '))).filter(x => x.k === 'n' && x.f && x.v != null).map(itemOf);
        if (yn && G.length === 2 && (p = add(() => { const e = near(G[0].v, G[1].v), P = cmp(G, { tail: () => `They are ${An(e ? 'the same amount' : 'not the same amount')}.` }); if (P) { P.yn = e; delete P.signs; } return P; }, 'same-yn'))) return p;
        if (o.length === 1 && chI.filter(Boolean).length >= 2 && (p = add(() => pPick(o[0], chI.filter(Boolean), '='), 'same-pick'))) return p; }
      { const m = q.match(/(\d+)\/(\d+) (?:in|as|into) (halves|thirds|fourths|quarters|fifths|sixths|sevenths|eighths|ninths|tenths|twelfths|twentieths|hundredths)\b/i) || (() => { const k = q.match(/find the (thirds|fourths|quarters|fifths|sixths|sevenths|eighths|ninths|tenths|twelfths) in line with (\d+)\/(\d+)/i); return k && [0, k[2], k[3], k[1]]; })(), D = m && WD[m[3].toLowerCase()]; if (m && D !== +m[2] && (p = add(() => pEquiv([{ c: +m[1], d: +m[2], D, ask: 'n' }]), 'in-units'))) return p; }
      if (/equivalent|complete|fraction wall/i.test(q)) { const R = runs(A).map(sides).find(k => k.rel.length && k.rel.every(x => x === '=') && k.S.every(z => z.n.length === 1 && z.n[0].f)), L0 = R ? R.S.map(z => itemOf(z.n[0])) : /write (?:two|three|\d) fractions? equivalent/i.test(q) && one ? [one].concat(AF.filter(x => x.d <= 36).slice(0, 2)) : null;
        if (L0 && L0.length > 1 && L0.every(x => x && !x.mix && near(x.v, L0[0].v)) && Iq.concat(Ip).some(x => x.d === L0[0].d) && (p = add(() => pEquiv(L0.slice(1, 3).map(x => ({ c: L0[0].c, d: L0[0].d, D: x.d, ask: 'n' }))), 'chain-A'))) return p; }
      if (/says|why/i.test(q) && F.length >= 2 && mg && !RQ.some(r => r.op.some(o => /[+×÷-]/.test(o))) && (p = add(() => { const P = cmp(F.slice(0, 2)); if (P) { P.words = 1; delete P.signs; P.ans = null; } return P; }, 'who-why'))) return p;
      // decimals
      if (isDec) {
        const da = AI.find(x => x.dec) || I.find(x => x.box != null && x.dec), m = raw.match(/(\d+) (tenths|hundredths|thousandths)/i);
        if (m && da && !/[+×÷]| - |hundreds\b/.test(raw) && near(+m[1] / WD[m[2].toLowerCase()], da.v) && !da.pct && (p = add(() => pDec(+m[1], WD[m[2].toLowerCase()], 'w', 'd'), 'words-dec'))) return p;
        if (/^\W*\d+\W*$/.test(A) && one && one.dec && !one.pct && A.replace(/\D/g, '') === `${one.c}${one.d}` && (p = add(() => solo(() => pDec(one.c, one.d, 'd', 'f', { at: one.t })), 'dec-frac'))) return p;
        const sp = raw.match(/(?:partition|break (?:it |them )?apart) (0\.\d\d) into tenths and hundredths/i); if (sp && (p = add(() => solo(() => pSplit(Math.round(+sp[1] * 100))), 'split-w'))) return p;
        if (/part-?whole model/i.test(q) && Ip.length >= 2 && AI.length === 1 && AI[0].dec && near(Ip[0].v + Ip[1].v, AI[0].v) && (p = add(() => pAdd([Ip[0], Ip[1]], { dec: true }), 'pw-add'))) return p;
        if (yn) { const c = RR.map(sides).find(k => k.S.length > 2 && k.rel.every(x => x === '=') && k.S.every(z => z.n.length === 1 && full(z))), a = c && itemOf(c.S[0].n[0]), b = c && itemOf(c.S[c.S.length - 1].n[0]); if (a && b && c.S.every(z => near(z.n[0].v, a.v)) && (p = add(() => { const P = cmp([a, b], { tail: () => `This is ${An('true')}.` }); if (P) { P.yn = true; P.kind = 'claim'; delete P.signs; } return P; }, 'claim-chain'))) return p; }
      }
      /* 8 last: plain forms the rules above leave */
      { const m = raw.match(/^(?:partition|break (?:it |them )?apart)\D*(?:(\d{3})\/1000|0\.(\d{3}))\b/i); if (gridKey && m && !/ways/i.test(raw) && (p = add(() => { const P = pSplit3(+(m[1] || m[2]), !!m[1]); if (P) P.ans = null; return P; }, 'split3'))) return p; }
      { const AT = (Q.A || '').replace(/\([^)]*\)/g, ' '), frs = t => tokens(units(t)).filter(x => x.k === 'n').map(itemOf).filter(Boolean), cl2 = AT.split(/\bso\b/).pop(); let m;
        // "10/15 < 12/15, so 2/3 < 4/5"
        if (/[<>]/.test(q) && (m = cl2.match(/([\d\/ .]+?) *([<>=]) *([\d\/ .]+)/))) { const a = frs(m[1]).pop(), b = frs(m[3])[0]; if (a && b && !(a.int && b.int) && (near(a.v, b.v) ? '=' : a.v < b.v ? '<' : '>') === m[2] && (p = add(() => cmp([a, b]), 'end-cmp'))) return p; }
        // "same amount?" with 2 fractions in the question
        if (/same amount/i.test(q) && Iq.length === 2 && Iq.every(x => !x.int) && (p = add(() => { const P = cmp(Iq); if (P) P.ans = null; return P; }, 'end-same'))) return p;
        // "Circle the fraction equal to 1/2 : 2/4 , 1/3 , 3/4"
        if ((m = q.match(/equal to (\d+\/\d+) *: *(.+)$/i)) && (p = add(() => { const P = pPick(frs(m[1])[0], frs(m[2]), '='); if (P) P.ans = null; return P; }, 'end-pick'))) return p;
        if ((m = raw.match(/^1 (?:one|whole) = \[?(\d+)?\]? (tenths|hundredths)/i)) && (p = add(() => pWhole(WD[m[2].toLowerCase()]), 'end-whole'))) return p;
        if ((m = raw.match(/count the (thirds|fourths|quarters|fifths|sixths|eighths|tenths)\b.* in 1 whole/i)) && (p = add(() => pWhole(WD[m[1].toLowerCase()]), 'end-whole'))) return p;
        if ((m = raw.match(/^(\d+)0 hundredths = \[?\d*\]? tenths?/i)) && (p = add(() => { const P = pEquiv([{ c: +m[1] * 10, d: 100, C: +m[1], D: 10 }]); if (P) P.ans = null; return P; }, 'end-eq'))) return p;
        if ((m = raw.match(/from 0 to 1 has (\d+) equal (?:intervals|parts)\. what is each/i)) && (p = add(() => pEach(+m[1]), 'end-each'))) return p;
        if ((m = raw.match(/^(\d+) (\d+)\/(\d+) = \[\] \+ \[\]$/)) && (p = add(() => { const P = pMixParts(+m[1], +m[2], +m[3]); if (P) P.ans = null; return P; }, 'end-mix'))) return p;
        // "Write the answer 2 ways": 7/2 = 3 1/2; "How many fifths are there?": 4 3/5 = 23/5
        if (/answer 2 ways/i.test(q) && (m = AT.trim().match(/^(\d+)\/(\d+) = (\d+) (\d+)\/\2$/)) && +m[3] * +m[2] + +m[4] === +m[1] && (p = add(() => pToMixed(+m[1], +m[2]), 'end-2ways'))) return p;
        if (/how many \w+ are there/i.test(q) && (m = AT.match(/(\d+) (\d+)\/(\d+) = (\d+)\/\3/)) && +m[1] * +m[3] + +m[2] === +m[4] && (p = add(() => pToImproper(+m[1], +m[2], +m[3]), 'end-imp'))) return p;
      }
      return null;
    }
    // a picture of more than 1 whole: the parts, then the wholes
    function pToMixedPic(c, d, mix) { const P = pToMixed(c, d); if (!P || mix) return P; const l = P.st[2]; P.kind = 'name-more'; P.st[0].say = `Each whole has ${d} equal parts. Count the shaded parts: ${O(c)}.`; l.say = l.say.replace(/So .*? = <span class="dm-a">(.*?)<\/span>\./, (m, t) => `The shaded amount is ${An(T(c, d))}, or ${An(t)}.`); P.eq = f => EQt('Shaded') + EQo('=') + EQa(T(c, d), f) + EQo('=') + EQa(mx(c, d), f); P.st.forEach(s => { s.D.rows[0].val = s === l ? `${T(c, d)} = ${mx(c, d)}` : null; }); return P; }
    /* ---------------- turns on fraction circles (22 Dec): a full turn is 4 quarter turns. The words give the turn, or the
       two shapes in the picture do (how far each one is rotated); the class sees the start, the quarters, where it ends */
    const UP4 = ['up', 'right', 'down', 'left'], TNM = ['', 'quarter turn', 'half turn', 'three-quarter turn', 'full turn'], TQ = { quarter: 1, half: 2, 'three-quarter': 3, 'three quarter': 3, full: 4 };
    function pTurn(o) {
      const L = o.lab || [null, null, null, null], nm = h => { h = ((h % 4) + 4) % 4; return o.words ? o.words[h] : UP4[h]; }, way = cw => cw ? 'clockwise' : 'counterclockwise', dir = o.cw ? 1 : -1, end1 = o.st + dir * o.q, th = o.th || 'arrow', Th = 'The ' + th, sub = o.name || Th, big = o.q === 4, side = o.way !== false && !(big && !o.sayWay);
      const t = (q, x) => Object.assign({ st: o.st, q, cw: o.cw, lab: L }, x || {}), D = (T, note) => ({ rows: [], turns: [].concat(T), note: note || null, nc: 'a' });
      const cnt = Array.from({ length: o.q }, (_, i) => i + 1).join(', '), tn = TNM[o.q], full = `${tn}${side ? ' ' + way(o.cw) : ''}`, AnF = An(tn) + (side ? ' ' + An(way(o.cw)) : '');
      const s1 = `${o.see || (o.words ? `${sub} starts at ${Bo(nm(o.st))}.` : `${sub} starts pointing ${Bo(nm(o.st))}.`)} All the way around is 4 quarter turns.`, s2 = `${side ? `Turn ${way(o.cw)}: ${o.cw ? 'the way clock hands go' : 'the other way from clock hands'}. ` : ''}Count the quarter turns: ${O(cnt)}.`, echo = o.q === 1 ? `4 ${Bo('quarter turns')} make a ${Bo('full turn')}.` : `${Bo(o.q + ' quarter turns')} make a ${Bo(tn)}.`;
      let s3;
      if (o.next) { s3 = `It makes a ${o.ask === 'next' ? Bo(full) : AnF} each time. Do it again: the next one points ${An(nm(end1 + dir * o.q * (o.next - 1)))}.`; }
      else if (o.ask === 'face') { s3 = `${o.q === 1 ? '1 quarter turn' : `${o.q} quarter turns: a ${tn}`}. Now ${sub.replace(/^The /, 'the ')} ${o.verb || 'points'} ${An(nm(end1))}.${big ? ' It is back at the start.' : ''}`; }
      else s3 = `${o.q === 1 ? 'This' : o.q + ' quarter turns: this'} is a ${AnF}.${o.tail ? ' ' + o.tail : ''}`;
      const D3 = o.next ? D(Object.assign(t(o.q, { fin: 1 }), { st: o.st + dir * o.q * (o.next - 1) })) : D(t(o.q, { fin: 1 }));
      return { kind: 'turn', ans: null, st: [{ say: s1, D: D(t(0)) }, { say: s2, D: D(t(o.q)) }, { say: s3 + end(big ? 'A full turn goes all the way around, back to the start.' : o.q === 2 ? 'A half turn goes halfway around. It ends on the opposite side.' : o.q === 1 ? 'A quarter turn is 1 of 4 equal parts.' : 'A three-quarter turn is 3 of 4 equal parts.', echo), D: D3 }],
        eq: f => o.next ? EQt('Next one:') + EQa(nm(end1 + dir * o.q * (o.next - 1)), f) : o.ask === 'face' ? EQg(full) + EQo('=') + EQa(nm(end1), f) : f ? EQa(full, f) : EQt('The turn:') + EQa(full, f), tr: null };
    }
    // the same end place by turning the other way: a quarter turn clockwise = a three-quarter turn counterclockwise
    function pTurnSame(q, cw, st, tail, th) {
      const w = c => c ? 'clockwise' : 'counterclockwise', r = 4 - q, L = [null, null, w(cw), null], L2 = [null, null, w(!cw), null], e = ((st + (cw ? q : -q)) % 4 + 4) % 4, a = { st, q, cw, lab: L, fin: 1 }, b = { st, q: r, cw: !cw, lab: L2, c: 'g' }, D = (x, y, n) => ({ rows: [], turns: [x, y], note: n || null, nc: 'a' }), cn = n => Array.from({ length: n }, (_, i) => i + 1).join(', ');
      return { kind: 'turn-same', ans: null, st: [
        { say: `Do a ${O(TNM[q])} ${w(cw)}. Count the quarter turns: ${cn(q)}. It ends pointing ${Bo(UP4[e])}.`, D: D(a, Object.assign({}, b, { q: 0 })) },
        { say: `Start at the same place. Turn the other way, ${Gr(w(!cw))}, until it points ${Bo(UP4[e])} too. Count: ${cn(r)}.`, D: D(a, Object.assign({}, b, { fin: 1 })) },
        { say: `${r === 1 ? '1 quarter turn' : r + ' quarter turns'}: a ${An(TNM[r])} ${An(w(!cw))} ends at the same place.${tail ? ' ' + tail : ''}` + end(`${q} and ${r} make 4 quarter turns. That is all the way around.`, q === 2 ? `A ${Bo('half turn')} ends the same both ways.` : `${Bo(q)} and ${Bo(r)} make ${Bo(4)} quarter turns.`), D: D(a, Object.assign({}, b, { fin: 1 })) }],
        eq: f => f ? EQa(`${TNM[r]} ${w(!cw)}`, f) : EQt('Same end:') + EQa('', f), tr: null };
    }
    // "ends the same as" for two turns that do not: a quarter turn clockwise, a quarter turn counterclockwise
    function pTurnNot(q, cw, q2, cw2, st) {
      const w = c => c ? 'clockwise' : 'counterclockwise', at = (n, c) => ((st + (c ? n : -n)) % 4 + 4) % 4, e = at(q, cw), e2 = at(q2, cw2), a = { st, q, cw, lab: [null, null, w(cw), null], fin: 1 }, b = { st, q: q2, cw: cw2, lab: [null, null, w(cw2), null], c: 'g', fin: 1 }, D = (x, y) => ({ rows: [], turns: [x, y], note: null, nc: 'a' });
      return { kind: 'turn-not-same', ans: null, yn: false, st: [
        { say: `Do a ${O(TNM[q])} ${w(cw)}. It ends pointing ${Bo(UP4[e])}.`, D: D(a, Object.assign({}, b, { q: 0, fin: 0 })) },
        { say: `Start at the same place. Do a ${Gr(TNM[q2])} ${w(cw2)}. It ends pointing ${Bo(UP4[e2])}.`, D: D(a, b) },
        { say: `One ends ${An(UP4[e])} and one ends ${An(UP4[e2])}. The sentence is ${An('false')}.` + end('The 2 turns go opposite ways.', `One ends ${Bo(UP4[e])}. One ends ${Bo(UP4[e2])}.`), D: D(a, b) }],
        eq: f => EQt('Same end?') + EQa(f ? 'False' : '', f), tr: null };
    }
    // half past on a clock face: the minute hand goes halfway around
    function pHalfPast(h, mins) {
      const lab = ['12', '3', '6', '9'], D = (q, x, n) => ({ rows: [], turns: [Object.assign({ st: 0, q, cw: true, lab }, x || {})], note: n || null, nc: 'a' }), a = mins ? '30 minutes' : `half past ${h}`;
      return { kind: 'half-past', ans: null, st: [
        { say: `The minute hand starts at ${Bo(12)}: ${h} o’clock.`, D: D(0) },
        { say: `It goes ${O('halfway around')} the clock: from 12 to ${Bo(6)}. Count: 2 quarter turns.`, D: D(2) },
        { say: (mins ? `All the way around is 60 minutes. Half of 60 is ${An('30 minutes')}.` : `Halfway around is half past. The hour hand is past ${h}. The time is ${An(a)}.`) + end('The minute hand goes all the way around in 1 hour. At 6 it is half way.', mins ? `Half an hour is ${Bo('30 minutes')}.` : `Minute hand at ${Bo(6)}: ${Bo('half past')}.`), D: D(2, { fin: 1 }) }],
        eq: f => EQt(mins ? 'Half an hour =' : 'The time:') + EQa(a, f), tr: null };
    }
    function turnOf(Q, cfg, el) {
      const T = Q.q.replace(/★+/g, ' ').replace(/\s+/g, ' ').trim(), stem = T.replace(/\{[^}]*\}/g, ' ').replace(/ ; .*?(?=$)/, m => /each time|I know/.test(m) ? m : ' '), A = Q.A || '', X = '(three[- ]quarter|quarter|half|full)', one = t => { const m = t.match(new RegExp(X + ' turn', 'i')); return m ? TQ[m[1].toLowerCase()] : 0; }, wy = t => /counterclockwise|anticlockwise/i.test(t) ? false : /clockwise/i.test(t) ? true : null;
      const clk = Q.pic.includes('12') && Q.pic.includes('6');
      if (/half past|from \d+:00 to \d+:30/i.test(T + ' ' + A) && !/minute hand|quarter past/i.test(T) && (clk || /minutes|is \d+:/i.test(T))) { const m = T.match(/half past (\d+) is \d+:/i) || T.match(/from (\d+):00 to \1:30/i), h = m ? null : (A.match(/half past (\d+)/i) || T.match(/half past \[(\d+)\]/i)); return m ? pHalfPast(m[1], true) : h && !/\{[^}]*quarter/i.test(T) ? pHalfPast(h[1]) : null; }
      if (!/\bturn|next (?:\d )?shapes?\b/i.test(T) || /\bsays\b.*\bsays\b/i.test(T) && !/\bboth\b/i.test(A)) return null;
      const rot = [...el.querySelectorAll('svg [transform*="rotate("]')].map(e => { const m = e.getAttribute('transform').match(/rotate\((-?[\d.]+)/); return m ? ((Math.round(m[1] / 90) % 4) + 4) % 4 : 0; }), th = (T.match(/\b(arrow|pencil|lollipop|car|triangle|flag|shape|minute hand)\b/i) || [0, 'arrow'])[1].toLowerCase(), per = (T.match(/\b([A-Z][a-z]+) (?:faces|makes|turns)\b/) || [])[1], name = per && !/^(The|It|She|He|Each)$/.test(per) ? per : null;
      const NE = /\b(from|faces?|facing) [NESW]\b/.test(T), nesw = ['N', 'E', 'S', 'W'], q0 = one(stem), cfgQ = cfg.den === 4 && cfg.shaded > 0 ? cfg.shaded : cfg.den === 2 && cfg.shaded === 1 ? 2 : 0;
      // the same end place the other way round
      if (/same (?:way|as|place)|ends the same/i.test(T) && q0 && q0 < 4 && wy(stem.split(/same/i)[0] + ' ' + (stem.match(/same as (.*)/) || ['', ''])[1]) != null) { const src = /same as a \S+ turn/i.test(stem) && !/ends the same/i.test(stem) ? stem.match(/same as (.*)/i)[1] : stem.split(/same|\. Find|ends in/i)[0], q = one(src), w = wy(src); if (!q || w == null) return null; const b2 = stem.match(new RegExp('same as (?:a |an )?' + X + ' turn (clockwise|counterclockwise)', 'i')); if (b2 && /ends the same/i.test(stem)) { const q2 = TQ[b2[1].toLowerCase()], w2 = /^clock/i.test(b2[2]); if (((w ? q : -q) - (w2 ? q2 : -q2)) % 4) return pTurnNot(q, w, q2, w2, 0); }
        const tf = /\{true\}|\{yes\}/i.test(T); return pTurnSame(q, w, 0, tf ? `The sentence is ${An('true')}.` : ''); }
      if (/\bsays\b/i.test(T)) { const m = T.match(new RegExp(X + ' turn (clockwise|counterclockwise) each time', 'i')); return m && /both/i.test(A) ? pTurnSame(TQ[m[1].toLowerCase()], /^clock/i.test(m[2]), 0, `${An('Both')} are right.`) : null; }
      // a clock's minute hand, or a compass: from 12 to 3, from N to E
      { const m = T.match(/from (12|3|6|9) to (12|3|6|9)\b/) || T.match(/from ([NESW]) to ([NESW])\b/); if (m) { const l = /\d/.test(m[1]) ? ['12', '3', '6', '9'] : nesw, a = l.indexOf(m[1]), b = l.indexOf(m[2]), w = wy(A || T.match(/\{[^}]*\}/) + ''), q = ((w === false ? a - b : b - a) + 4) % 4 || 4; return w == null || (one(A) && one(A) !== q) ? null : pTurn({ st: a, q, cw: w, lab: l, words: l, th, sayWay: 1 }); } }
      const fh = (T.match(/faces? ([NESW])\b/) || T.match(/points? (up|right|down|left)\b/i) || [])[1], st = fh ? (nesw.includes(fh) ? nesw.indexOf(fh) : UP4.indexOf(fh.toLowerCase())) : null, lab = NE ? nesw : UP4, words = NE ? nesw : null;
      if (new RegExp(X + ' turn.*then.*' + X + ' turn', 'i').test(stem)) { // two turns, one after the other
        const m = stem.match(new RegExp(X + ' turn ?(clockwise|counterclockwise)?.*then.*?' + X + ' turn ?(clockwise|counterclockwise)?', 'i')); if (st == null || !m) return null; const q1 = TQ[m[1].toLowerCase()], w1 = !/^counter/i.test(m[2] || ''), q2 = TQ[m[3].toLowerCase()], w2 = m[4] ? !/^counter/i.test(m[4]) : true, mid = ((st + (w1 ? q1 : -q1)) % 4 + 4) % 4, e = ((mid + (w2 ? q2 : -q2)) % 4 + 4) % 4, nm = h => lab[h], D = (t, n) => ({ rows: [], turns: [Object.assign({ lab }, t)], note: n || null, nc: 'a' });
        return { kind: 'turn-2', ans: null, st: [{ say: `${name || 'The ' + th} starts at ${Bo(nm(st))}. All the way around is 4 quarter turns.`, D: D({ st, q: 0, cw: w1 }) }, { say: `First, a ${O(TNM[q1])} ${w1 ? 'clockwise' : 'counterclockwise'}: from ${nm(st)} to ${Bo(nm(mid))}.`, D: D({ st, q: q1, cw: w1, fin: 1 }) }, { say: `Then a ${Gr(TNM[q2])}: from ${nm(mid)} to ${An(nm(e))}.` + end(`Start the second turn where the first turn ends: at ${nm(mid)}.`, `First ${Bo(nm(mid))}, then ${Bo(nm(e))}.`), D: D({ st: mid, q: q2, cw: w2, fin: 1, c: 'g' }) }], eq: f => EQg(nm(st)) + EQt('→') + EQa(nm(mid), f) + EQt('→') + EQa(nm(e), f), tr: null }; }
      const seq = /next|each time/i.test(T) || /circle the turn/i.test(T) && rot.length > 2, opt = Q.pic.filter(x => /^[A-D]$/.test(x)).length;
      if (seq) {
        const R = opt && rot.length > opt + 1 ? rot.slice(0, -opt) : rot; if (R.length < 2 || el.querySelectorAll('svg [transform*="rotate("]').length !== rot.length) return null;
        const step = (R[1] - R[0] + 4) % 4; if (!step || !R.every((x, i) => !i || (x - R[i - 1] + 4) % 4 === step)) return null;
        const w0 = wy(stem) != null ? wy(stem) : wy(A) != null ? wy(A.split('(')[0]) : step === 3 ? false : true, q = w0 ? step : (4 - step) % 4, qa = one(A + ' turn') || one(A.split(';')[0].split(',')[0] + ' turn'); if (qa && qa !== q && !/next|\{[A-C]\}/i.test(A) && /quarter|half/.test(A)) return null;
        const nx = /next/i.test(T), lastH = R[R.length - 1], e = (lastH + (w0 ? q : -q) + 8) % 4, m = A.match(/point\w* (up|right|down|left)/i); if (nx && m && UP4.indexOf(m[1].toLowerCase()) !== e) return null;
        const P = pTurn({ st: R[0], q, cw: w0, lab: UP4, th, see: `Look at the first ${th} and the next one.`, next: nx ? R.length : 0, ask: nx && !/complete|circle the turn/i.test(T) ? 'next' : 'turn', way: q === 2 ? false : true }); return P; }
      if (/full turn ends where it started/i.test(T)) return pTurn({ st: 0, q: 4, cw: true, lab: UP4, th, way: false, tail: `It ends where it started. The sentence is ${An('true')}.` });
      const both = rot.length === 2 && /after/i.test(Q.pic.join(' ')), asksName = !q0 && /circle the (?:size of the )?turn|which way|complete the sentence|the way it turns|is it a/i.test(T);
      if (q0 && /\b(where|draw|circle where|arrow after)\b/i.test(T) || q0 && NE) {
        const s0 = st != null ? st : rot.length && !opt ? rot[0] : 0, w = wy(stem) != null ? wy(stem) : wy(A), cw = w == null ? (q0 % 2 ? null : true) : w; if (cw == null) return null;
        const e = ((s0 + (cw ? q0 : -q0)) % 4 + 4) % 4, m = A.match(/\b(up|right|down|left)\b/i) || (NE && A.match(/\b([NESW])\b(?!.*\b[NESW]\b)/)); if (m && (NE ? nesw.indexOf(m[1]) : UP4.indexOf(m[1].toLowerCase())) !== e) return null;
        return pTurn({ st: s0, q: q0, cw, lab, words, th, name, ask: 'face', verb: NE ? 'faces' : 'points', way: w == null ? false : true }); }
      if (asksName) {
        const w = wy(A), n = one(A) || one(A + ' turn'), s0 = rot.length ? rot[0] : 0, d = both ? (rot[1] - rot[0] + 4) % 4 : 0; let cw = w, q = n;
        if (NE || opt) return null;
        if (!q && both) { q = d || 4; cw = true; } if (!q && !A && /circle the turn|is it a/i.test(T)) q = cfgQ; if (!q) return null;
        if (cw == null) { if (q % 2 && /which way|clockwise/i.test(T)) return null; cw = true; }
        if (both && ((s0 + (cw ? q : -q)) % 4 + 4) % 4 !== rot[1]) return null;
        return pTurn({ st: s0, q, cw, lab: UP4, th, way: w == null ? false : true }); }
      return null;
    }
    /* ---- mixed numbers taken apart in other ways: 4 3/4 = 3 + 1 3/4. kn: the part the problem gives (null: it asks for ways) */
    const amh = (c, d) => d === 4 && c % 4 === 2 ? mx(c / 2, 2) : amt(c, d);
    const amt = (c, d) => c % d === 0 ? String(c / d) : mx(c, d), amtW = (c, d) => { const w = Math.floor(c / d), r = c % d; return w && r ? `${wh(w)} and ${cntW(r, d)}` : w ? wh(w) : cntW(r, d); };
    function pBreak(c, d, kn, tail) {
      const W = Math.ceil(c / d), ms = c - kn; if (W > 8 || W * d > 100 || kn <= 0 || ms <= 0 || c % d === 0) return null; const t = mx(c, d), kw = kn % d === 0, wFirst = kw || ms % d !== 0, ka = kw ? kn : ms, big = ms > d && ms % d;
      const L = kw ? [['o', kn], ['g', ms]] : [['w', 0], ['o', ms], ['g', kn]], Lk = kw ? [['o', kn], ['n', ms]] : [['n', ms], ['g', kn]], lb = L.filter(x => x[1]);
      if (!kw && ms % d) return null;
      return { kind: 'break', ans: ms / d, st: [
        { say: `Show ${Bo(t)}: ${amtW(c, d)}.`, D: { rows: [row(d, W, [['n', c]])] } },
        { say: kw ? `One part is ${O(kn / d)}. Color ${O(wh(kn / d))}.` : `One part is ${Gr(amt(kn, d))}. Color ${Gr(amtW(kn, d))}.`, D: { rows: [row(d, W, Lk, kw ? { over: { a: 0, b: kn, t: amt(kn, d), c: 'o' } } : { over: { a: ms, b: c, t: amt(kn, d), c: 'g' } })] } },
        { say: (kw ? `Count what is left: ${amtW(ms, d)}. The other part is ${An(amt(ms, d))}.` : `Count what is left: ${An(wh(ms / d))}.`) + (tail ? ' ' + tail : '') + end('The two parts together make the whole number and the fraction again.', kw ? `${Bo(kn / d)} and ${Bo(big ? amt(ms, d) : cntW(ms, d))} make ${Bo(t)}.` : `${Bo(wh(ms / d))} and ${Bo(cntW(kn, d))}.`), D: { rows: [row(d, W, lb, { over: kw ? { a: kn, b: c, t: amt(ms, d), c: 'a' } : { a: 0, b: ms, t: amt(ms, d), c: 'a' } })], note: kw ? `${t} = ${amt(kn, d)} + ${amt(ms, d)}` : `${t} = ${amt(ms, d)} + ${amt(kn, d)}`, nc: 'a' } }],
        eq: f => EQg(t) + EQo('=') + (kw ? EQg(amt(kn, d)) + EQo('+') + EQa(amt(ms, d), f) : EQa(amt(ms, d), f) + EQo('+') + EQg(amt(kn, d))), tr: [{ d, W, n: 0, name: t }] };
    }
    function pWays(c, d, ways, tail) {
      const W = Math.ceil(c / d), t = mx(c, d); if (ways.length < 2 || ways.length > 3 || W > 7 || W * d > 60) return null; const R = (n, f) => ways.map((w, i) => row(d, W, i < n ? [['o', w[0]], ['g', w[1]]] : [['n', c]], i < n ? { val: `${amt(w[0], d)} + ${amt(w[1], d)}` } : {}));
      return { kind: 'ways', ans: null, st: [{ say: `Show ${Bo(t)} ${ways.length === 2 ? 'two' : 'three'} times: ${amtW(c, d)}.`, D: { rows: R(0) } }].concat(ways.map((w, i) => ({ say: `Way ${i + 1}: ${O(amtW(w[0], d))}. The rest is ${Gr(amtW(w[1], d))}. ${t} = ${amt(w[0], d)} + ${amt(w[1], d)}.${i === ways.length - 1 ? (tail ? ' ' + tail : '') + end('We only move the cut. The whole amount stays the same.', `Different parts, the same whole: ${Bo(t)}.`) : ''}`, D: { rows: R(i + 1) } }))),
        eq: f => EQg(t) + EQo('=') + ways.slice(0, 2).map(w => EQa(`${amt(w[0], d)} + ${amt(w[1], d)}`, f)).join(EQo('=')), tr: [{ d, W, n: 0, name: t }] };
    }
    /* which fractions are a whole number? */
    function pWholes(L) {
      if (L.length < 2 || L.length > 5) return null; const W = Math.max(...L.map(x => Math.ceil(x.c / x.d))), hit = L.filter(x => x.c % x.d === 0); if (W > 5 || L.some(x => x.d > 12 || x.c < x.d) || !hit.length) return null; const e = hit[0];
      const col = x => { const w = Math.floor(x.c / x.d), a = []; for (let i = 0; i < w; i++) a.push([i % 2 ? 'g' : 'o', x.d]); a.push(['n', x.c % x.d]); return a; };
      return { kind: 'wholes', ans: null, st: [
        { say: `Show each fraction on wholes of the same size.`, D: { rows: L.map(x => row(x.d, W, [['n', x.c]], { lab: x.t })) } },
        { say: `Color the full wholes. ${e.t}: ${e.c} ÷ ${e.d} = ${e.c / e.d}, so there are ${O(wh(e.c / e.d))}.`, D: { rows: L.map(x => row(x.d, W, col(x), { lab: x.t })) } },
        { say: `Which ones have no parts left? ${hit.map(x => An(x.t)).join(' and ')} ${hit.length > 1 ? 'are whole numbers' : 'is a whole number'}.` + end('If the top number divides with nothing left, the fraction is a whole number.', `${Bo(cntW(e.c, e.d))} is ${Bo(wh(e.c / e.d))}. Nothing is left.`), D: { rows: L.map(x => row(x.d, W, col(x), { lab: x.t, lc: hit.includes(x) ? 'a' : 'k', val: hit.includes(x) ? `= ${x.c / x.d}` : mx(x.c, x.d), vc: hit.includes(x) ? 'a' : 'k' })) } }],
        eq: f => EQt('Whole numbers:') + (f ? hit.map(x => EQa(x.t, f)).join(' ') : EQa('', f)), tr: L.map(x => ({ d: x.d, W, n: x.c, name: x.t })) };
    }
    /* which ones are 1 whole? the words are read as counts: 3 thirds */
    function pOnes(L) {
      if (L.length < 2 || L.length > 5 || L.some(x => x.d < 2 || x.d > 12 || x.c > x.d)) return null; const hit = L.filter(x => x.c === x.d), e = hit[0]; if (!e) return null; const t = x => cntW(x.c, x.d);
      return { kind: 'ones', ans: null, st: [
        { say: `Each bar is 1 whole. Cut each bar into its parts: ${U(L[0].d, 2)} are ${L[0].d} equal parts.`, D: { rows: L.map(x => row(x.d, 1, [], { lab: t(x) })) } },
        { say: `Shade the parts. ${t(L[0])}: shade ${O(L[0].c)}.`, D: { rows: L.map(x => row(x.d, 1, [['o', x.c]], { lab: t(x) })) } },
        { say: `Which bars are full? ${hit.map(x => An(t(x))).join(' and ')} ${hit.length > 1 ? 'are' : 'is'} 1 whole.` + end('A whole is full when every equal part is shaded.', `${Bo(t(e))} make ${Bo('1 whole')}.`), D: { rows: L.map(x => row(x.d, 1, [['o', x.c]], { lab: t(x), lc: hit.includes(x) ? 'a' : 'k', val: hit.includes(x) ? '1 whole' : null })) } }],
        eq: f => (f ? '' : EQt('1 whole:')) + (f ? hit.map(x => EQa(t(x), f)).join(' ') : EQa('', f)), tr: L.map(x => ({ d: x.d, W: 1, n: x.c, name: t(x) })) };
    }
    /* a scale, a ruler: where does each thing end? L: [{ n: name, c }] in 1/d of a unit */
    function pMeasure(L, d, W, unit, o) {
      if (!L.length || L.length > 3 || d < 2 || d > 8 || W > 5) return null; const at = L[L.length - 1], sc = o && o.scale, col = i => i % 2 ? 'g' : 'o', sp = i => i % 2 ? Gr : O, u1 = unit === 'in' ? 'inch' : unit, R = (n, f) => L.map((x, i) => row(d, W, i < n ? [[col(i), x.c]] : [], { lab: L.length > 1 ? x.n : null, val: i < n ? `${amh(x.c, d)} ${unit}` : null, vc: n < L.length ? 'k' : 'a', tk: i || L.length > 1 ? null : n ? { [x.c]: amt(x.c, d) } : { [x.c]: '?' }, tkc: { [x.c]: n >= L.length ? 'a' : 'k' } })), hf = c => d === 4 && c % 4 === 2 && unit === 'in' ? ` 2 fourths is 1 half.` : '';
      const how = (x, f) => { const w = Math.floor(x.c / d), r = x.c % d; return w && r ? `${f(`${w} full ${unit === 'in' ? (w > 1 ? 'inches' : 'inch') : unit}`)}, then ${f(cntW(r, d))}` : w ? f(`${w} full ${unit === 'in' ? (w > 1 ? 'inches' : 'inch') : unit}`) : f(cntW(r, d)); };
      const st = [{ say: `From 0 to 1 there are ${Bo(d)} equal parts. Each part is ${Bo(`1/${d}`)} ${u1}.`, D: { rows: L.map((x, i) => row(d, W, [['n', 1]], { lab: L.length > 1 ? x.n : null, tk: i ? null : { 1: `1/${d}` } })) } }];
      if (L.length === 1) st.push({ say: `Start at 0. Count to the ${sc ? 'arrow' : 'end'}: ${how(at, O)}.`, D: { rows: [row(d, W, [['o', at.c]], { tk: { [at.c]: '?' }, pt: W * d <= 24 ? Array(Math.floor(at.c / d) * d).fill('').concat(nums(at.c % d)) : null })] } });
      else L.slice(0, -1).forEach((x, i) => st.push({ say: `${x.n}: start at 0. Count ${how(x, sp(i))}.${hf(x.c)} ${x.n} is ${Bo(`${amh(x.c, d)} ${unit}`)}.`, D: { rows: R(i + 1) } }));
      st.push({ say: `${L.length > 1 ? `${at.n}: count ${how(at, sp(L.length - 1))}.${hf(at.c)} ${at.n}` : o && o.sub || 'It'} is ${An(`${amh(at.c, d)} ${unit}`)}.` + end(`Each space is 1 ${U(d, 1)} of ${unit === 'in' || /^a/.test(unit) ? 'an inch' : 'a ' + (unit === 'kg' ? 'kilogram' : unit)}. Start at 0 and count the spaces.`, `${Bo(amtW(at.c, d).replace(/wholes?/, unit === 'in' ? (at.c >= 2 * d ? 'inches' : 'inch') : unit))}${at.c < d ? ` of 1 ${unit === 'in' ? 'inch' : unit}` : ''}.`), D: { rows: L.length > 1 ? R(L.length) : [row(d, W, [['o', at.c]], { tk: { [at.c]: amh(at.c, d) }, tkc: { [at.c]: 'a' } })] } });
      return { kind: 'measure', ans: L.length === 1 ? at.c / d : null, line: true, st, eq: f => (L.length > 1 ? L.map(x => EQt(x.n) + EQa(`${amh(x.c, d)}`, f)).join(' ') : EQt(sc ? 'Mass' : 'Length') + EQo('=') + EQa(`${amh(at.c, d)} ${unit}`, f)), tr: null };
    }
    /* counting up or down? */
    function pUpDown(L, d) {
      if (L.length < 3 || L.length > 5 || d < 2 || d > 12 || L.some(c => c > d)) return null; const s = L[1] - L[0]; if (!s || L.some((c, i) => i && c - L[i - 1] !== s)) return null; const wd = s > 0 ? 'up' : 'down', R = n => L.map((c, i) => row(d, 1, i < n ? [['o', c]] : [], { lab: `${c}/${d}` }));
      return { kind: 'up-down', ans: wd, st: [
        { say: `Shade the first fraction: ${O(cntW(L[0], d))}.`, D: { rows: R(1) } }, { say: `Shade the next ones. Read the top numbers: ${O(L.join(', '))}.`, D: { rows: R(L.length) } },
        { say: `The top number gets ${s > 0 ? 'bigger' : 'smaller'} by ${Math.abs(s)}. The pattern counts ${An(wd)}.` + end(`Each time there is ${Math.abs(s) === 1 ? '1 part' : pl(Math.abs(s), 'part')} ${s > 0 ? 'more' : 'less'}.`, s > 0 ? `More parts: count ${Bo('up')}.` : `Fewer parts: count ${Bo('down')}.`), D: { rows: R(L.length), note: `${L.join(', ')}: ${wd}`, nc: 'a' } }],
        eq: f => EQt('Counting') + EQa(wd, f), tr: null };
    }
    /* 2 parts make 1: halves (or thirds ...) into whole things */
    function pMakeWholes(c, d, noun) {
      const w = c / d; if (c % d || w < 2 || w > 6 || d > 6) return null; const L = []; for (let i = 0; i < w; i++) L.push([i % 2 ? 'g' : 'o', d]); const one = noun.replace(/s$/, '');
      return { kind: 'make-wholes', ans: w, st: [
        { say: `Count the ${U(d, 2)}: ${O(c)}. There are ${cntW(c, d)}.`, D: { rows: [row(d, w, [['n', c]], { pt: nums(c) })] } },
        { say: `${cap1(cntW(d, d))} make 1 whole ${one}. Color each whole ${one}.`, D: { rows: [row(d, w, L)] } },
        { say: `Count the wholes: ${nums(w).join(', ')}. That is ${An(`${w} whole ${noun}`)}.` + end(`Every ${cntW(d, d)} make 1 whole.`, `${Bo(cntW(c, d))} make ${Bo(wh(w))}.`), D: { rows: [row(d, w, L, { over: { a: 0, b: c, t: `${w} whole ${noun}`, c: 'a' } })] } }],
        eq: f => EQg(cntW(c, d)) + EQo('=') + EQa(String(w), f) + EQt(`whole ${noun}`), tr: [{ d, W: w, n: c, name: cntW(c, d) }] };
    }
    /* one line, every choice on it: greater is to the right */
    function pLinePick(ref, L, rel) {
      const d = ref.d, all = [ref].concat(L); if (L.length < 2 || L.length > 5 || all.some(x => x.d !== d || !x.c)) return null; const W = Math.ceil(Math.max(...all.map(x => x.v)) - 1e-9), hit = L.filter(x => rel === '>' ? x.v > ref.v : x.v < ref.v).sort((a, b) => a.v - b.v); if (W > 6 || W * d > 40 || !hit.length) return null; const r0 = row(d, W, [['o', ref.c]], { lab: ref.t, lc: 'o', end: true });
      return { kind: 'line-pick', ans: hit.map(x => x.v), set: true, line: true, st: [
        { say: `Mark ${O(ref.t)}: go to ${Math.floor(ref.v)}${ref.c % d ? `, then count ${cntW(ref.c % d, d)}` : ''}. The dashed line shows it on every line.`, D: { rows: [r0].concat(L.map(x => row(d, W, [], { lab: x.t }))) } },
        { say: `Mark each choice. Look at the whole number first, then the ${U(d, 2)}.`, D: { rows: [r0].concat(L.map(x => row(d, W, [['g', x.c]], { lab: x.t }))) } },
        { say: `Which go ${rel === '>' ? 'past' : 'not as far as'} the dashed line? ${hit.map(x => An(x.t)).join(' and ')}.` + end('On a number line, numbers get greater as you go right.', `${Bo(hit[0].t)} is ${rel === '>' ? 'greater' : 'less'} than ${Bo(ref.t)}.`), D: { rows: [r0].concat(L.map(x => row(d, W, [['g', x.c]], { lab: x.t, lc: hit.includes(x) ? 'a' : 'k', ring: hit.includes(x) }))) } }],
        eq: f => (f ? hit.map(x => EQa(x.t, f)).join(EQt('and')) : EQa('', f)) + EQo(rel) + EQg(ref.t), tr: null };
    }
    /* many amounts, not all the same size: 1/4 + 1/4 + 1/2 + 1 */
    function pSumMany(L, plot) {
      const D = L.reduce((a, x) => lcm(a, x.d), 1), C = L.map(x => x.c * D / x.d), S = C.reduce((a, b) => a + b, 0), W = Math.ceil(S / D); if (L.length > 8 || D > 12 || W > 4) return null; const cd = i => i % 2 ? 'g' : 'o', R = C.map((n, i) => [cd(i), n]), rt = S % D ? mx(S, D) : String(S / D);
      return { kind: 'sum-many', ans: S / D, st: [
        { say: `${plot ? 'Read each X on the line plot' : 'Read the numbers'}: ${Bo(L.map(x => x.t).join(', '))}.`, D: { rows: [row(D, W, R.slice(0, 1))] } },
        { say: `Change each one to ${U(D, 2)}: ${L.map((x, i) => (i % 2 ? Gr : O)(C[i])).join(' + ')} ${U(D, 2)}. Put them end to end.`, D: { rows: [row(D, W, R)] } },
        { say: `Count the ${U(D, 2)}: ${S}. ${T(S, D)} = ${An(rt)}.` + end(`${cap1(cntW(D, D))} make 1 whole.`, `${Bo(cntW(S, D))} ${S % D ? 'is' : 'make'} ${Bo(amtW(S, D))}.`), D: { rows: [row(D, W, R, { pt: W * D <= 24 ? nums(S) : null, val: rt })] } }],
        eq: f => EQt('Total') + EQo('=') + EQa(rt, f), tr: [{ d: D, W, n: 0, name: 'the total' }] };
    }
    function pClock(h, m) {
      const q = m / 15, lab = ['12', '3', '6', '9'], D = (k, x) => ({ rows: [], turns: [Object.assign({ st: 0, q: k, cw: true, lab }, x || {})] }), t = `${h}:${m}`;
      return { kind: 'clock', ans: null, st: [
        { say: `The hour hand is past ${Bo(h)}. The minute hand starts at ${Bo(12)}.`, D: D(0) },
        { say: `It goes to ${Bo(lab[q])}: ${pl(q, 'quarter turn')}. Each quarter turn is 15 minutes.`, D: D(q) },
        { say: `Count by 15: ${O([15, 30, 45].slice(0, q).join(', '))}. The time is ${An(t)}.` + end('1 quarter turn is 15 minutes.', `Minute hand at ${Bo(lab[q])}: ${Bo(m + ' minutes')}.`), D: D(q, { fin: 1 }) }],
        eq: f => EQt('The time:') + EQa(t, f), tr: null };
    }
    // the other fraction kinds, from the words, the print and the lesson's answer
    function moreFr(Q, cfg, key) {
      const q = Q.q.replace(/★+/g, ' ').replace(/\s+/g, ' ').trim(), A = (Q.A || '').trim(), P = Q.pic.join('|').replace(/[−–]/g, '-'), PF = Q.pf || '', opts = [...q.matchAll(/\{([^}]*)\}/g)].map(m => m[1].trim()), low = q.toLowerCase(), AF = wordFr(A);
      const fr = s => { const m = String(s).trim().match(/^(?:(\d+) (?:and )?)?(\d+)\/(\d+)$|^(\d+)$/); if (!m) return null; return m[4] ? { w: +m[4], n: 0, d: 1 } : { w: +(m[1] || 0), n: +m[2], d: +m[3] }; }, it = s => { const f = fr(s); return f && f.d ? item(String(s).trim(), f.d, f.w * f.d + f.n) : null; };
      let m;
      // a clock: quarter hours only
      if (/what time|circle the time|half past \[/i.test(q)) { m = (A + ' ' + q).match(/half past \[?(\d+)\]?/i); const right = A.match(/half past (\d+)/i) || q.match(/half past \[(\d+)\]/i); if (right) return pHalfPast(+right[1]);
        m = (A || q).match(/\[?(\d{1,2}):(\d\d)\]?/); if (m && (A || /\[\d+:\d\d\]/.test(q)) && ['15', '30', '45'].includes(m[2])) return +m[2] === 30 ? null : pClock(+m[1], +m[2]); return null; }
      if (/^how many halves\b|cuts? .* in half/i.test(low) && (m = A.match(/^(\d+) (halves|thirds|fourths|quarters)\. (\d+) whole (\w+)/))) { const d = { halves: 2, thirds: 3, fourths: 4, quarters: 4 }[m[2]]; return +m[1] === d * m[3] ? pMakeWholes(+m[1], d, m[4]) : null; }
      if (/counting up or down/i.test(q)) { const L = (PF.match(/\d+\/\d+/g) || []).map(s => s.split('/').map(Number)); if (L.length && L.every(x => x[1] === L[0][1])) { const p = pUpDown(L.map(x => x[0]), L[0][1]); return p && (!A || p.ans === A) ? p : null; } return null; }
      if (/ones that are 1 whole/i.test(q) && opts.length > 1) { const L = opts.map(o => { const f = fr(wordFr(o).trim()); return f && f.d > 1 ? { c: f.w * f.d + f.n, d: f.d } : null; }); return L.every(Boolean) ? pOnes(L) : null; }
      if (/equal to a whole number/i.test(q)) { const L = (PF.match(/\d+\/\d+/g) || []).map(it); return L.length > 1 && L.every(Boolean) ? pWholes(L) : null; }
      // a scale from 0 to 1, a ruler
      if (/how heavy/i.test(q) && /^0\|1 (kg)$/.test(P) && !opts.length) { const f = A ? fr(A.replace(/ ?kg$/, '')) : cfg.den && cfg.shaded > 0 && cfg.shaded < cfg.den ? { w: 0, n: +cfg.shaded, d: +cfg.den } : null; if (!f || f.d < 2) return null; const th = (q.match(/how heavy is the (\w+)/i) || [])[1]; return pMeasure([{ n: 'A', c: f.w * f.d + f.n }], f.d, 1, 'kg', { scale: 1, sub: th ? 'The ' + th : 'It' }); }
      if (/nearest (half|quarter) inch/i.test(q) && A) { const d = /nearest half/i.test(q) ? 2 : 4, W = Math.max(...Q.pic.filter(t => /^\d+$/.test(t)).map(Number)), ps = [...A.matchAll(/(?:([A-C]): )?(\d+(?: \d+\/\d+)?|\d+\/\d+) in(?:ches|ch)?\b/g)].map(x => { const f = fr(x[2]); return f && d % f.d === 0 ? { n: x[1] || 'A', c: f.w * d + f.n * d / f.d } : null; }); const th = (q.match(/measure the (\w+)/i) || [])[1];
        return ps.length && ps.every(Boolean) && W >= 1 && ps.every(x => x.c <= W * d) ? pMeasure(ps, d, W, 'in', { sub: th ? 'The ' + th : 'It' }) : null; }
      // the missing numbers on a line, the next one in a count
      if ((m = low.match(/complete the number line(?: from (\d) to (\d))? in (halves|thirds|fourths|quarters|fifths|sixths|eighths|tenths)/))) { const d = WD[m[3]], a = +(m[1] || 0), b = +(m[2] || 1), giv = (PF.match(/(?:\d+ )?\d+\/\d+/g) || []).map(fr); if (!d) return null;
        const has = giv.map(f => (f.d === d ? f.w * d + f.n + (a && !f.w && f.n < d ? a * d : 0) : null)); if (has.includes(null)) return null; const mis = []; for (let i = a * d + 1; i < b * d; i++) if (i % d && !has.includes(i)) mis.push(i); return mis.length && b <= 3 ? pCount(d, a * d, mis, b, true) : null; }
      if ((m = q.match(/^Count on in (\w+): ([^[]*), \[\]$/i))) { const d = WD[m[1].toLowerCase()], L = m[2].split(',').map(x => fr(x.trim())); if (!d || L.length < 2 || L.some(x => !x || (x.d !== d && x.d !== 1))) return null; const C = L.map(f => f.w * d + f.n * d / f.d), n = C[C.length - 1] + 1; return C.every((c, i) => !i || c - C[i - 1] === 1) && n % d ? pCount(d, C[C.length - 1], [n], Math.ceil(n / d), true) : null; }
      // mixed numbers with the same whole: only the fractions change
      const eqv = [...q.matchAll(/(\d+) (\d+)\/(\d+) = (\d+) \[\d*\]\/(\d+)/g)].map(x => x.slice(1).map(Number));
      if (eqv.length && eqv.length < 3 && eqv.every(x => x[0] === x[3])) { const p = pEquiv(eqv.map(x => ({ c: x[1], d: x[2], D: x[4], ask: 'n' }))); if (!p) return null; const E = eqv.map(x => [`${x[0]} ${x[1]}/${x[2]}`, `${x[0]} ${x[1] * x[4] / x[2]}/${x[4]}`]), l = p.st[p.st.length - 1];
        if (A && !E.every(e => A.includes(e[1]))) return null; if (p.st.length > 5) { const x = p.st.splice(3, 1)[0]; p.st[3].say = x.say + ' ' + p.st[3].say; } p.st[0].say = `The wholes stay the same. Look at the fractions. ` + p.st[0].say; l.say = l.say.replace('<span class="dm-why', ` Then ${E.map(e => `${e[0]} = ${An(e[1])}`).join(' and ')}.<span class="dm-why`); p.kind = 'equiv-mixed'; p.ans = null; p.eq = f => E.map(e => EQg(e[0]) + EQo('=') + EQa(e[1], f)).join(EQt(' ')); return p; }
      if ((m = q.match(/\b(\d+)\/(\d+) = \[\d*\]\/(\d+)$/)) && /equal to/i.test(q)) return pEquiv([{ c: +m[1], d: +m[2], D: +m[3], ask: 'n' }]);
      if (/^true or false/i.test(q) && (m = P.match(/^(\d+)\|(\d+)\|(\d+)\|([<>=])\|(\d+)\|(\d+)\|(\d+)$/)) && m[1] === m[5] && m[3] === m[7]) { const a = item(`${m[2]}/${m[3]}`, +m[3], +m[2]), b = item(`${m[6]}/${m[7]}`, +m[7], +m[6]), s = a.c === b.c ? '=' : a.c < b.c ? '<' : '>', yes = s === m[4], x = `${m[1]} ${a.t}`, y = `${m[5]} ${b.t}`; if (A && !new RegExp('^' + yes, 'i').test(A)) return null;
        const p = pCmp([[a, b]]); if (!p) return null; const l = p.st[p.st.length - 1]; p.st[0].say = `The wholes are the same: ${Bo(m[1])}. Compare the fractions. ` + p.st[0].say; l.say = l.say.replace('<span class="dm-why', ` Then ${x} ${An(s)} ${y}: ${An(yes ? 'true' : 'false')}.<span class="dm-why`); p.ans = null; p.kind = 'compare-same-whole'; p.eq = f => EQg(x) + EQa(s, f) + EQg(y); return p; }
      if ((m = q.match(/circle all the numbers (greater|less|smaller) than (\d+(?: \d+\/\d+)?|\d+\/\d+)/i)) && opts.length > 1) { const r = it(m[2]), L = opts.map(it); return r && L.every(Boolean) ? pLinePick(r, L, /greater/i.test(m[1]) ? '>' : '<') : null; }
      if ((m = P.match(/^(\d+)\|(\d+)\|\+\|(\d+)\|(\d+)\|=\|\?/)) && m[2] === m[4] && /total|add/i.test(q)) { const L = [item(`${m[1]}/${m[2]}`, +m[2], +m[1]), item(`${m[3]}/${m[4]}`, +m[4], +m[3])], v = values(A.replace(/\([^)]*\)/g, ' ')); return !v.length || near(v[v.length - 1], L[0].v + L[1].v) ? pAdd(L) : null; }
      // the counters or shaded parts are an improper fraction: full wholes and the rest
      if (/groups of/i.test(q) && (m = A.match(/^(\d+) groups?, (\d+) (\w+) (?:remaining|left)/)) && WD[m[3].toLowerCase()]) { const d = WD[m[3].toLowerCase()]; return pToMixed(m[1] * d + +m[2], d); }
      if (/converts\. Is \w+ (?:right|finished)/i.test(q) && (m = P.match(/\|(\d+)\|(\d+)\|=\|/)) && /^(No|Yes)/.test(A)) { const p = pToMixed(+m[1], +m[2]), nm = (q.match(/Is (\w+) (?:right|finished)/) || [])[1], fin = /finished\?/.test(q) ? 'finished' : 'right', l = p && p.st[2]; if (!p || !new RegExp(`${Math.floor(m[1] / m[2])} and ${m[1] % m[2]}`).test(A)) return null; l.say = l.say.replace('<span class="dm-why', ` ${nm} is ${An(/^No/.test(A) ? 'not ' + fin : fin)}.<span class="dm-why`); return p; }
      if (/point on the number line/i.test(q) && /mixed number/i.test(q) && cfg.num > cfg.den && (m = AF.match(/^(\d+) (?:and )? ?(\d+)\/(\d+)/)) && +cfg.num === m[1] * m[3] + +m[2]) { const p = pToMixed(+cfg.num, +cfg.den); if (p) p.line = true; return p; }
      if (/^What mixed number is shown/i.test(q) && cfg.line && (m = fr(cfg.line)) && m.w && m.n) return pArrow([m.w * m.d + m.n], m.d, m.w + 1);
      // a mixed number in two parts
      if (/(?:partition|break (?:it |them )?apart)|^complete\.?$/i.test(q)) {
        const M = cfg.whole && cfg.num && cfg.den ? [cfg.whole * cfg.den + +cfg.num, +cfg.den] : cfg.shaded > cfg.den && cfg.shaded % cfg.den ? [+cfg.shaded, +cfg.den] : null; if (!M) return null; const [c, d] = M, t = mx(c, d), w = Math.floor(c / d), rx = new RegExp('(^|\\|)' + t.replace(/[ /]/g, '\\|') + '(\\||$)'); if (!rx.test(P) && !q.includes(t)) return null;
        const V = s => { const f = fr(s); return f && d % f.d === 0 ? f.w * d + f.n * d / f.d : null; }, ways = [...A.matchAll(/(\d+\/\d+|\d+(?: \d+\/\d+)?) \+ (\d+\/\d+|\d+(?: \d+\/\d+)?)/g)].map(x => [V(x[1]), V(x[2])]).filter(x => x[0] && x[1] && x[0] + x[1] === c);
        if (ways.length > 1) { const L = ways.slice(0, 3), n = (q.match(/^(\w+) and (\w+) (?:partition|break (?:it |them )?apart).*who is right/i)); return pWays(c, d, L, n ? (/^Both/.test(A) ? `${An('Both')} are right.` : '') : ''); }
        if (/into a whole number and a fraction/i.test(q)) return pMixParts(w, c % d, d);
        const vs = (A.match(/\d+ \d+\/\d+|\d+\/\d+|\d+/g) || []).map(V).filter(v => v && v < c), v = vs.find(x => x % d === c % d && new RegExp('(^|\\|)=?\\|?' + (c - x) / d + '\\|').test(P)) || vs.find(x => x % d === 0 && c - x === c % d);
        if (v) return v % d === 0 && c - v === c % d ? pBreak(c, d, c - v) : v === c % d ? pMixParts(w, v, d) : pBreak(c, d, c - v);
        return null;
      }
      if (/is each part \d+\/\d+ of the area/i.test(q) && /^No/.test(A) && (m = q.match(/(\d+)\/(\d+)/))) return pEqual(+m[2], false);
      if (/shaded parts are the same amount/i.test(q) && /^True/.test(A) && (m = AF.match(/shows\s*(\d+)\/(\d+)/))) { const a = item(`${m[1]}/${m[2]}`, +m[2], +m[1]); return pCmp([[a, Object.assign({}, a)]], { tail: () => `The sentence is ${An('true')}.` }); }
      if (/^both (?:jug|pitcher)s hold 1 liter/i.test(q) && (m = A.match(/both (?:have )?(\d+)\/(\d+) liter/i))) { const a = item(`${m[1]}/${m[2]}`, +m[2], +m[1]); return pCmp([[a, Object.assign({}, a)]], { tail: () => `The pitchers have ${An('the same')} amount.` }); }
      if (/circle the words/i.test(q) && opts.length > 1 && (m = AF.trim().match(/^(\d+)\/(\d+)$/)) && +m[1] === +(cfg.shaded || cfg.shade) && +m[2] === +(cfg.den || cfg.parts || 0)) return pName(+m[1], +m[2], { tail: `We say ${An(A)}.` });
      if ((m = q.match(/^share (\d+) (\w+) between (\d+)\. how many \2 each/i)) && WD[m[2].toLowerCase()] && m[1] % m[3] === 0) return pDivF(item(`${m[1]}/${WD[m[2].toLowerCase()]}`, WD[m[2].toLowerCase()], +m[1]), +m[3]);
      if ((m = wordFr(q).match(/share (\d+)\/(\d+) between (\d+)/i)) && m[1] % m[3] === 0) return pDivF(item(`${m[1]}/${m[2]}`, +m[2], +m[1]), +m[3]);
      // the lesson's working is one sum of fractions, or two take aways
      if (/^(★ ?)*(find|how much|how many|what is)|\. find|how much (is|was) left/i.test(q) && !/how many more/i.test(q)) {
        const E = A.split(/ ?; ?/).map(e => e.match(/^([\d\/ +×-]+) = (\d+ \d+\/\d+|\d+\/\d+|\d+) ?([a-z]*)$/i)).filter(Boolean), pt = e => e[1].split(/ [+×-] /).map(x => it(x) || (/^\d+$/.test(x.trim()) ? item(x.trim(), 1, +x) : null)), op = e => (e[1].match(/ ([+×-]) /) || [])[1]; if (!E.length || E.length !== A.split(/ ?; ?/).filter(Boolean).length) return null;
        const V = E.map(e => { const f = fr(e[2]); return f.w + f.n / f.d; }), L = pt(E[0]); if (L.some(x => !x) || !E.some(e => /\//.test(e[1]))) return null; const plot = /X\|X/.test(P), first = (p, t) => { if (p && plot) p.st[0].say = t + ' ' + p.st[0].say; return p; };
        if (E.length === 1) { const o = op(E[0]), many = L.length > 1 && L.every(x => x.t === L[0].t);
          if (o === '×' && L.length === 2 && L[0].d === 1 && near(L[0].v * L[1].v, V[0])) return first(pMul(L[1], L[0].c, { first: 'n' }), `The line plot has ${pl(L[0].c, 'X').replace('Xs', 'X’s')} at ${L[1].t}.`);
          if (o === '-' && L.length === 2 && near(L[0].v - L[1].v, V[0])) return first(pSub(L[0], L[1], { mixed: true }), `Read the line plot: the greatest is ${L[0].t} and the least is ${L[1].t}.`);
          if (o === '+' && near(L.reduce((a, x) => a + x.v, 0), V[0])) return L.length > 4 ? pSumMany(L, plot) : first(pAdd(L, { mixed: true }), 'Read each X on the line plot.'); return null; }
        if (E.length === 2 && op(E[0]) === '-' && op(E[1]) === '-') { const M = pt(E[1]); if (M.length !== 2 || L.length !== 2 || M.some(x => !x) || !near(L[0].v - L[1].v, V[0]) || !near(M[0].v, V[0]) || !near(V[0] - M[1].v, V[1])) return null; const D = L[0].d; if ([L[1], M[1]].some(x => D % x.d)) return null; const b = item('b', D, L[1].c * D / L[1].d + M[1].c * D / M[1].d, { L: [L[1].t, M[1].t] }); return pSub(L[0], b, { mixed: true }); }
      }
      return null;
    }
    // words added to the last step before Why, or before the first step
    const tailOn = (p, t) => { if (p && t) { const l = p.st[p.st.length - 1], i = l.say.indexOf('<span class="dm-whyl"'); l.say = i < 0 ? l.say + ' ' + t : l.say.slice(0, i) + ' ' + t + l.say.slice(i); } return p; }, leadOn = (p, t) => { if (p && t) p.st[0].say = t + ' ' + p.st[0].say; return p; };
    const gcd2 = (a, b) => b ? gcd2(b, a % b) : a;
    /* parts of a whole that is 100%: n of d parts */
    function pPct(n, d, tail) {
      if (100 % d || d > 20 || n < 1 || n > d) return null; const e = 100 / d, P = k => Array(k).fill(e + '%');
      return { kind: 'percent', ans: null, st: [
        { say: `The whole bar is ${Bo('100%')}. It has ${Bo(d)} equal parts.`, D: { rows: [row(d, 1, [], { over: { a: 0, b: d, t: '100%', c: 'k' } })] } },
        { say: `Find 1 part: 100 ÷ ${d} = ${e}. Each part is ${Bo(e + '%')}.`, D: { rows: [row(d, 1, [], { over: { a: 0, b: d, t: '100%', c: 'k' }, pt: P(d) })] } },
        { say: `Shade ${O(n)}: ${n} × ${e} = ${n * e}. ${T(n, d)} is ${An(n * e + '%')}.${tail ? ' ' + tail : ''}` + end(`Each of the ${d} parts is ${e}%, not 1%.`, `${Bo(cntW(n, d))} is ${Bo(n * e + '%')}.`), D: { rows: [row(d, 1, [['o', n]], { over: { a: 0, b: d, t: '100%', c: 'k' }, pt: P(d), val: n * e + '%' })] } }],
        eq: f => EQg(T(n, d)) + EQo('=') + EQa(n * e + '%', f), tr: [{ d, W: 1, n: 0, name: T(n, d) }] };
    }
    /* 100% is the whole: two parts are known, the last one is what is left */
    function pPctLeft(L, name) {
      const g = L.reduce((a, b) => gcd2(a, b), 100), d = 100 / g, s = L.reduce((a, b) => a + b, 0), x = 100 - s; if (d > 20 || x <= 0 || L.length !== 2) return null; const C = L.map(p => p / g), P = Array(d).fill(g + '%'), ov = { a: 0, b: d, t: '100%', c: 'k' };
      return { kind: 'percent-left', ans: null, st: [
        { say: `The whole is ${Bo('100%')}. Show ${O(L[0] + '%')}.`, D: { rows: [row(d, 1, [['o', C[0]]], { over: ov })] } }, { say: `Show ${Gr(L[1] + '%')}. ${L[0]} + ${L[1]} = ${Bo(s + '%')}.`, D: { rows: [row(d, 1, [['o', C[0]], ['g', C[1]]], { over: ov, pt: P })] } },
        { say: `What is left? 100 − ${s} = ${An(x + '%')}.${name ? ` ${name} is ${An(x + '%')}.` : ''}` + end('All the parts together make 100%.', `${Bo(s + '%')} and ${Bo(x + '%')} make ${Bo('100%')}.`), D: { rows: [row(d, 1, [['o', C[0]], ['g', C[1]]], { over: ov, pt: P, under: { a: C[0] + C[1], b: d, t: x + '%', c: 'a' } })] } }],
        eq: f => EQt('100% −') + EQg(s + '%') + EQo('=') + EQa(x + '%', f), tr: null };
    }
    /* which fraction is in its simplest form? the parts of the others can be joined */
    function pSimplest(L) {
      if (L.length < 2 || L.length > 5 || L.some(x => x.d > 24 || x.c >= x.d)) return null; const G = L.map(x => gcd2(x.c, x.d)), hit = L.filter((x, i) => G[i] === 1); if (hit.length !== 1) return null; const h = hit[0], R = f => L.map((x, i) => row(x.d, 1, [[f && x === h ? 'g' : 'o', x.c]], Object.assign({ lab: x.t }, f ? { val: x === h ? 'simplest' : `= ${T(x.c / G[i], x.d / G[i])}`, vc: x === h ? 'a' : 'k', lc: x === h ? 'a' : 'k' } : {})));
      const o = L.filter(x => x !== h), J = L.map((x, i) => G[i] === 1 ? row(x.d, 1, [['o', x.c]], { lab: x.t }) : row(x.d / G[i], 1, [['o', x.c / G[i]]], { lab: x.t }));
      return { kind: 'simplest', ans: null, st: [{ say: `Show each fraction: ${L.map(x => Bo(x.t)).join(', ')}.`, D: { rows: R(0) } }, { say: `Can we join the parts into bigger equal parts? ${o.map(x => `${x.t}: yes, in ${gcd2(x.c, x.d)}s`).join('. ')}.`, D: { rows: J } }, { say: `${h.t}: no. No number but 1 divides both ${h.c} and ${h.d}. ${An(h.t)} is in its simplest form.` + end('Simplest form: only 1 divides the top and the bottom number.', `No bigger parts: ${Bo('simplest form')}.`), D: { rows: J.map((r, i) => L[i] === h ? Object.assign({}, r, { val: 'simplest', vc: 'a', lc: 'a' }) : Object.assign({}, r, { val: T(L[i].c / G[i], L[i].d / G[i]), vc: 'k' })) } }],
        eq: f => EQt('Simplest form:') + EQa(h.t, f), tr: null };
    }
    /* can this one be simplified? no: the parts do not join into equal groups */
    function pNoJoin(n, d) {
      if (gcd2(n, d) !== 1 || d > 24 || n < 2 || n >= d) return null; const F = []; for (let i = 2; i < d; i++) if (d % i === 0) F.push(i); if (!F.length) return null; const S = F.slice(0, 2), gp = k => { const a = []; for (let i = 0; i < Math.floor(n / k); i++) a.push([i % 2 ? 'g' : 'o', k]); a.push(['n', n % k]); return a; };
      return { kind: 'no-join', ans: null, st: [{ say: `Show ${O(T(n, d))}: ${n} of ${d} equal parts.`, D: { rows: [row(d, 1, [['o', n]], { pt: nums(n) })] } }].concat(S.map((k, i) => ({ say: `${i ? 'Now join' : 'Join'} the parts in ${k}s. ${d} parts can be joined. ${n} shaded parts: ${n % k} left over.`, D: { rows: [row(d, 1, gp(k))] } })), [{ say: `Only 1 divides both ${n} and ${d}. ${An('No')}, ${T(n, d)} is in its simplest form.` + end('To simplify, the same number must divide the top and the bottom.'.replace('must divide', 'divides'), `Only ${Bo(1)} divides both: ${Bo('simplest')}.`), D: { rows: [row(d, 1, [['o', n]], { val: T(n, d) })] } }]),
        eq: f => EQt('Simplify') + EQg(T(n, d)) + EQt('?') + EQa('No', f), tr: null };
    }
    // the kinds of the last lessons (22 Dec): mixed numbers added in the print, simplest form, percents of a circle, quarter to
    function lateFr(Q, cfg, key) {
      const q = Q.q.replace(/★+/g, ' ').replace(/[−–]/g, '-').replace(/\s+/g, ' ').trim(), A = (Q.A || '').replace(/[−–]/g, '-').trim(), pic = Q.pic.map(x => String(x).trim()), P = pic.join('|'), opts = [...q.matchAll(/\{([^}]*)\}/g)].map(m => m[1].trim()); let m; void key;
      const frs = L => L.length === 3 ? { c: L[0] * L[2] + L[1], d: L[2] } : L.length === 2 ? { c: L[0], d: L[1] } : L.length === 1 ? { c: L[0], d: 1 } : null, itm = (c, d) => item(d === 1 ? String(c) : mx(c, d), d, c);
      /* 1 1/5 + 3/5 in the print, the answer in the lesson's line */
      if (/find the total|is (\w+) right|answer is not finished|in all/i.test(q) && A && /(\d+) and (\d+) \w+/.test(A) && !/line plot/i.test(q)) {
        const NN = (AF => { const o = []; AF.replace(/(\d+) and (\d+) (\w+)/g, (w, a, n, u) => { const d = WD[u.toLowerCase()]; if (d) o.push([+a * d + +n, d]); }); return o; })(A); if (!NN.length) return null; let G = null; const T0 = pic.map(t => /^\d+$/.test(t) ? +t : t);
        const e0 = T0.indexOf('='), st0 = T0.findIndex(t => typeof t === 'number');
        if (T0.includes('+') && e0 > 0) { G = [[]]; for (let i = st0; i < e0; i++) { if (T0[i] === '+') G.push([]); else if (typeof T0[i] === 'number') G[G.length - 1].push(T0[i]); else return null; } }
        else if (/in all/i.test(q)) { G = []; let on = null; for (const t of T0) { if (/^in all/i.test(t)) break; if (/:$/.test(String(t))) { on = []; G.push(on); } else if (typeof t === 'number' && on) on.push(t); } }
        if (!G || G.length < 2 || G.length > 3) return null; const F = G.map(frs); if (F.some(f => !f || !f.d) || G.every(g => g.length < 2)) return null; const D = Math.max(...F.map(f => f.d)); if (F.some(f => f.d !== D && f.d !== 1)) return null; const S = F.reduce((a, f) => a + f.c * D / f.d, 0); if (!NN.some(x => x[1] === D && x[0] === S)) return null;
        const L = F.map(f => itm(f.c, f.d)), p = pAdd(L, { mixed: true }); if (!p) return null; const lt = (A.match(/^([a-d])\) /) || [])[1], who = (q.match(/is (\w+) right/i) || [])[1];
        return tailOn(p, lt ? `The answer is ${An(lt)}.` : who && /^No/.test(A) ? `${An('No')}, ${who} is not right. The whole number is wholes, not parts.` : /not finished/i.test(q) ? `${D} ${U(D, D)} make 1 whole, so do not leave ${T(F.reduce((a, f) => a + f.c % f.d, 0), D)}.` : '');
      }
      /* simplest form */
      if ((m = q.match(/^simplify (?:(\d+) )?(\d+)\/(\d+)/i))) { const g = gcd2(+m[2], +m[3]), D = m[3] / g, C = m[2] / g; if (g < 2 || D < 2 || (A && !A.startsWith(`${m[1] ? m[1] + ' ' : ''}${C}/${D}`))) return null; const p = pEquiv([{ c: +m[2], d: +m[3], D, form: '', ask: 'n' }]); if (!p) return null; if (m[1]) { leadOn(p, `Keep the ${wh(+m[1])}. Simplify the fraction.`); tailOn(p, `So ${m[1]} ${m[2]}/${m[3]} = ${An(`${m[1]} ${C}/${D}`)}.`); const e0 = `${m[1]} ${m[2]}/${m[3]}`, e1 = `${m[1]} ${C}/${D}`; p.eq = f => EQg(e0) + EQo('=') + EQa(e1, f); } p.ans = null; return p; }
      if ((m = q.match(/^can (\d+)\/(\d+) be simplified/i))) { const g = gcd2(+m[1], +m[2]); if (g === 1) return /^Yes/.test(A) ? null : pNoJoin(+m[1], +m[2]); return /^No/.test(A) ? null : tailOn(pEquiv([{ c: +m[1], d: +m[2], D: m[2] / g, form: '', ask: 'n' }]), `${An('Yes')}, it can be simplified.`); }
      if (/circle the fraction in its simplest form/i.test(q) && opts.length > 1) { const L = opts.map(o => { const f = o.match(/^(\d+)\/(\d+)$/); return f && item(o, +f[2], +f[1]); }); if (L.some(x => !x)) return null; const h = L.find(x => gcd2(x.c, x.d) === 1); return h && (!A || A.startsWith(h.t)) ? pSimplest(L) : null; }
      if ((m = q.match(/write 2 fractions that simplify to (\d+)\/(\d+)/i))) { const L = [...A.matchAll(/(\d+)\/(\d+)/g)].slice(0, 2).map(x => ({ c: +m[1], d: +m[2], D: +x[2], C0: +x[1], form: '', ask: 'n' })); if (L.length !== 2 || L.some(e => e.D % e.d || e.c * e.D / e.d !== e.C0)) return null; const p = pEquiv(L); if (p) p.ans = null; return p; }
      /* tenths and hundredths of the same bar */
      if (/5 equal intervals|(\d) equal intervals/i.test(q) && (m = A.match(/^1\/(\d+) and (0\.\d+)$/)) && near(1 / m[1], +m[2]) && 10 % m[1] === 0) return tailOn(pEquiv([{ c: 1, d: +m[1], D: 10, form: '', ask: 'n' }]), `${T(10 / m[1], 10)} is ${An(m[2])}.`);
      if (/explain the mistake/i.test(q) && (m = q.match(/(\d)\/(\d+) = (0\.\d+)/)) && !near(m[1] / m[2], +m[3]) && 100 % m[2] === 0 && A.includes(String(m[1] / m[2]))) { const p = pEquiv([{ c: +m[1], d: +m[2], D: 100, form: '', ask: 'n' }]); if (p) p.ans = null; return tailOn(p, `${T(m[1] * 100 / m[2], 100)} is ${An(String(m[1] / m[2]))}, not ${m[3]}.`); }
      /* percents */
      if ((m = q.match(/shades (\d+) parts of a (\d+)-part bar.*?that is (\d+)%/i)) && /^No/.test(A) && +m[3] === +m[1] && A.includes(`${m[1] * 100 / m[2]}%`)) return pPct(+m[1], +m[2], `${An('No')}, it is not ${m[3]}%.`);
      if ((m = q.match(/(\d+) tenths of a bar is (\d+)%\. \{True\} \{False\}/i)) && +m[1] === +m[2] && (A.match(/\b(?:True|False)\b/g) || []).length === 3 && A.includes(`${m[1]} tenths = ${m[1] * 10}%`)) return tailOn(pPct(+m[1], 10), `${m[1]} tenths is not ${m[2]}%. In order: ${A.match(/\b(?:True|False)\b/g).map(An).join(' ')}.`);
      if ((m = q.match(/^(\d+)% of (\d+) = \[(\d+)\]/)) && near(m[1] * m[2] / 100, +m[3])) { const g = gcd2(+m[1], 100), p = pOf(m[1] / g, 100 / g, +m[2]); return p && leadOn(p, `${m[1]}% is ${T(m[1] / g, 100 / g)}.`); }
      if ((m = q.match(/(\d+)% part is worth (\d+)\. find the total.*?\[(\d+)\]/i)) && 100 % m[1] === 0 && near(m[2] * 100 / m[1], +m[3])) return leadOn(pFindW(1, 100 / m[1], +m[2]), `100 ÷ ${m[1]} = ${100 / m[1]}, so ${m[1]}% is 1 of ${100 / m[1]} equal parts.`);
      const pc = pic.filter(t => /^\d+%$/.test(t)).map(t => parseInt(t, 10));
      if (/find the missing percent/i.test(q) && pc.length === 2 && pic.includes('?')) { const x = 100 - pc[0] - pc[1]; return String(x) === (A.match(/\d+/) || [])[0] ? pPctLeft(pc, (q.match(/\b([A-Z]) = \[/) || [])[1]) : null; }
      if ((m = q.match(/^(\d+) (\w+) chose an? (\w+)\. find how many chose (?:each )?(\w+)/i)) && pc.length > 1 && pc.reduce((a, b) => a + b, 0) === 100) {
        const nm = pic.filter(t => /^[A-Z][a-z]+$/.test(t)), tot = +m[1]; if (nm.length !== pc.length) return null; const one = nm.findIndex(x => x.toLowerCase() === m[4].toLowerCase()), g = pc.reduce((a, b) => gcd2(a, b), 100), k = one >= 0 ? one : 0, gk = one >= 0 ? gcd2(pc[k], 100) : g, v = i => pc[i] * tot / 100; if (one < 0 && !/each/i.test(q)) return null; if (!A.startsWith(String(v(k)))) return null;
        const p = pOf(pc[k] / gk, 100 / gk, tot); if (!p) return null; leadOn(p, `${nm[k]} is ${pc[k]}%, ${T(pc[k] / gk, 100 / gk)}.`); if (one < 0) { if (!pc.every((x, i) => i === 0 || A.includes(String(v(i))))) return null; tailOn(p, nm.slice(1).map((x, i) => `${x}: ${pl(pc[i + 1] / gk, 'part')}, ${An(v(i + 1))}.`).join(' ')); } return p; }
      /* a clock at quarter past, quarter to, half past */
      if (/clock|hands?\b|time|minute hand|quarter (?:to|past)/i.test(q)) { const t = (A.match(/quarter (past|to) (\d+)/i) || q.replace(/[\[\]]/g, '').match(/quarter (past|to) (\d+)(?!\})/i)); if (/show half past (\d+)/i.test(q)) return pHalfPast(+q.match(/show half past (\d+)/i)[1]); if (!t || (opts.length && !/quarter/.test(A)) || (!A && !/\[\d+\]/.test(q))) return null; const h = +t[2], to = /to/i.test(t[1]), p = pClock(to ? (h + 10) % 12 + 1 : h, to ? 45 : 15); return tailOn(p, `That is ${An(`quarter ${to ? 'to' : 'past'} ${h}`)}.${to && /draw|show/i.test(q) ? ` The hour hand is just before ${h}.` : ''}`); }
      return null;
    }
    // the kinds the first planner leaves
    function more(Q, cfg, key, el) {
      if (!Q || !Q.q) return null;
      if (key === 'fractioncircles') { const p = turnOf(Q, cfg, el); if (p) return p; }
      return moreFr(Q, cfg, key) || lateFr(Q, cfg, key);
    }
    /* ---------------- the plan as def.demo gives it, its picture and its motion */
    const LAY = (st, ln) => { const all = st.map(x => x.D), byN = {}; if (ln || all.some(D => D.rows.some(r => r.tk))) all.forEach(D => { D.line = true; }); all.forEach(D => { const n = D.rows.length, L = byN[n] = byN[n] || { labs: [], vals: [], ov: {}, un: {}, note: null }; D.rows.forEach((r, i) => { if (r.lab) L.labs.push(r.lab); if (r.val) L.vals.push(r.val); if (r.over) L.ov[i] = r.over.t; if (r.under) L.un[i] = r.under.t; }); if (D.note) L.note = D.note; }); all.forEach(D => { D.L = byN[D.rows.length]; }); };
    const HINT = { name: 'Count all the parts. Then count the shaded parts.', shade: 'Tap the parts to shade them.', parts: 'Tap each part and count.', whole: 'Tap every part to fill the whole.', equiv: 'Shade the second one to match the first.', compare: 'Tap the parts to shade each number. Which is more?', add: 'Shade the first number. Then shade the second number.', 'add-unlike': 'Cut the parts to the same size. Then add.', sub: 'Tap the parts you take away.', 'sub-unlike': 'Cut the parts to the same size. Then take away.', 'sub-whole': 'Tap the parts you take away.', 'make-whole': 'Tap the empty parts to fill the whole.', missing: 'Tap the empty parts to add more.', multiply: 'Shade one group at a time.', 'of-amount': 'Tap the parts you take.', decimal: 'Tap or drag to shade the amount.' };
    let memo = null;
    const src = (cfg, key) => (cfg && cfg._c0) || cfg || {};
    // the name the set-up uses (a percent grid or a thousandths grid is the decimal grid, fraction circles are mixed numbers)
    const keyOf = (cfg, key) => { const k = src(cfg).k; return ['percentgrid', 'thousandgrid', 'fractioncircles'].includes(k) ? k : key; };
    // the plan for the problem on screen
    function now(cfg, key) {
      let el = null; try { el = TK.probEl(); } catch (e) { /* */ } if (!el) return null;
      const c0 = src(cfg), sig = key + '|' + JSON.stringify(c0) + '|' + el.textContent.length + '|' + el.textContent.slice(0, 200); if (memo && memo.el === el && memo.sig === sig) return memo.p;
      const Q = read(el); try { Q.pf = TK.FJ.svgText(el); } catch (e) { Q.pf = ''; }
      let p = null; try { p = plan(Q, c0, key) || more(Q, c0, key, el); } catch (e) { p = null; }
      if (p) LAY(p.st, p.line); memo = { el, sig, p, Q }; return p;
    }
    const dfl = ctx => (keyOf(ctx.loaded, ctx.key) === 'fractioncircles' ? 'circle' : 'bar');
    // how a tool draws a picture: a line, a tenths / hundredths grid, or the shape picked
    function repOf(ctx, D) {
      const key = ctx.def.key, c = src(ctx.loaded), max = Math.max(...D.rows.map(r => r.d));
      if (D.turns) return 'circle';
      if (key === 'fractionlines' || D.line) return 'line';
      if (max > 60 && D.rows.every(r => DEC10(r.d))) return 'grid';
      if (key === 'decimalgrid') return D.rows.every(r => DEC10(r.d)) ? 'grid' : 'bar';
      const k = ctx.def.fracShape ? ctx.def.fracShape(ctx) : FS.cur(ctx, c.shape, dfl(ctx)); return max > 50 && k !== 'bar' ? 'bar' : k;
    }
    if (!document.getElementById('tk-css-fracshow')) { const st = document.createElement('style'); st.id = 'tk-css-fracshow'; st.textContent = '.wyt .wy-eqn .eq-g .fr, .wyt .wy-eqn .eq-a .fr { font-size: .62em; } .wyt .fh-svg { display: block; } .fh-halo { fill: rgba(24, 87, 184, .14); stroke: var(--dm-blue, #1857b8); stroke-width: 3; stroke-dasharray: 8 6; vector-effect: non-scaling-stroke; pointer-events: none; } .fh-halo.on { fill: none; stroke-width: 4; } /* a box inside a stacked fraction: big enough for a finger */ .wyt .tr-card .fr:has(.tr-s) { font-size: 1em; vertical-align: middle; margin: 0 .15em; } .wyt .tr-card .fr:has(.tr-s) > span { padding: 3px 4px; } .wyt .tr-card:has(.fr .tr-s) .tr-s { min-width: 48px; min-height: 40px; font-size: 1em; margin: 0; } .wyt.narrow .tr-card:has(.fr .tr-s) .tr-s { min-height: 34px; } .fh-tap { cursor: pointer; touch-action: none; }'; document.head.appendChild(st); }
    // words that name a dashed line or a place under the picture fit bars and lines; the other pictures say it their way
    const PLAIN = [[' The dashed line marks its end.', ''], ['Which ends at the line?', 'Which has the same amount shaded?'], ['Which goes past the line?', 'Which has more shaded?'], ['Which stops before the line?', 'Which has less shaded?'], ['we compare where the shading ends', 'we compare the shaded amounts'], ['Look where the shading ends.', 'Look at how much is shaded.'], ['Under it, the same size whole.', 'Next, the same size whole.'], ['The shaded amounts end at the same place', 'The shaded amounts are the same'], ['is longer', 'is bigger'], ['on bars of 1 whole', 'with wholes']];
    const fitWords = (t, rep) => (rep === 'bar' || rep === 'line' ? t : PLAIN.reduce((a, [x, y]) => a.split(x).join(y), t));
    /* ---------------- Try it, one step at a time (Tim, 23 Dec): the student shades, crosses out or fills the parts of a
       step with taps. One shared move for all the fraction tools. A step that only adds shading (or crosses out) to the
       picture before it is a move: s.dm holds the picture before it, s.dm.tap what to do on it:
         tap = { rows: [{ c0 (the parts at the start), c1 (the step's own parts), n (how many to do) }], x (cross out), fill
                 (small parts or a number line: a tap or a drag goes "up to here"), cnt (the parts show their count) }
       The other steps keep a box, with a question of their own where the step's words tell the answer (askOf). */
    // a plan's kind by its first words (a plan made from another one keeps that one's steps)
    const kd = p => { const t = String(p.st[0].say).replace(/<[^>]+>/g, ''); return /^Count all the equal parts/.test(t) ? 'name' : /^Look at .*bottom number is/.test(t) ? 'shade' : /^Count the parts: \d+\.$/.test(t.trim()) && p.st[0].D.rows.length === 1 ? 'equal' : /^Count the parts: 1 to \d/.test(String((p.st[1] || {}).say).replace(/<[^>]+>/g, '')) ? 'parts' : p.kind; };
    // "Color 2 of the 3 parts. Write the fraction.": the student colors before counting
    const colorOf = p => { const Q = memo && memo.p === p && memo.Q, r = p.st[0].D.rows[0]; return kd(p) === 'name' && !!r && !!Q && /^\W*(?:colou?r|shade)\b/i.test(Q.q) && nOn(r) > 0; };
    const plainT = h => String(h).split('<span class="dm-whyl"')[0].split('<span class="dm-echo"')[0].trim();
    const sameRows = (a, b) => !!a && a.rows.length === b.rows.length && a.rows.length > 0 && a.rows.every((r, i) => r.d === b.rows[i].d && (r.W || 1) === (b.rows[i].W || 1) && !r.uq === !b.rows[i].uq);
    const chg = (c0, c1) => [...c1].map((x, i) => (x !== c0[i] ? i : -1)).filter(i => i >= 0);
    // the picture with nothing worked out yet: no counts, no answer at the side
    const bare = D => { const E = JSON.parse(JSON.stringify(D)); delete E.note; E.rows.forEach(r => { ['pt', 'val', 'under', 'end', 'ring', 'took'].forEach(k => delete r[k]); if (r.over && r.over.c === 'a') delete r.over; }); if (E.turns) E.turns.forEach(t => { t.fin = 0; }); return E; };
    // the picture a move starts from, or null when the step is not a move
    function moveOf(p, i) {
      if (i === 0 && colorOf(p)) { const S = bare(p.st[0].D), r = S.rows[0], c1 = r.c; delete r.lab; r.c = 'w'.repeat(c1.length); S.L = p.st[0].D.L; S.tap = { rows: [{ c0: r.c, c1, n: nOn({ c: c1 }) }] }; return S; }
      if (kd(p) === 'cut' && i === 1) { const S = JSON.parse(JSON.stringify(p.st[0].D)); S.tap = { cut: p.st[1].D.rows[0].d }; return S; }
      const x = p.st[i], D = x.D, pv = i ? p.st[i - 1].D : null, t = plainT(x.say);
      if (D.turns) { const T1 = D.turns, T0 = pv && pv.turns, k = T0 && T0.length === T1.length ? T1.findIndex((t1, j) => t1.q && !T0[j].q) : -1; if (k < 0 || i === p.st.length - 1) return null; const S = JSON.parse(JSON.stringify(D)); S.turns[k].q = 0; S.turns[k].fin = 0; S.tap = { turn: k, n: T1[k].q }; return S; }
      if (!/^(Show|Shade|Add|Take away|Put them|Color|Fill|Cross)\b|top number is .*(shade|take)|Fill the empty|whole is full|^Count the parts: 1 to|Show 1 group|Cross out|Next, show|Color each|^Find \d[^.]*: count /i.test(t.replace(/<[^>]+>/g, '')) || !D.rows.length || D.rows.some(r => r.uq || r.d > 40) || /two level/.test(t)) return null;
      const L = D.rows, tot = L.reduce((a, r) => a + r.d * (r.W || 1), 0); if (tot > 130) return null;
      let base, S; const cnt = kd(p) === 'parts' || kd(p) === 'whole';
      if (sameRows(pv, D)) { S = JSON.parse(JSON.stringify(pv)); if (cnt) S.rows.forEach(r => delete r.pt); base = kd(p) === 'parts' ? L.map(r => 'w'.repeat(r.c.length)) : pv.rows.map(r => r.c); }
      else { S = bare(D); const hasX = L.some(r => /x/.test(r.c)), two = L.length === 1 && /^o+g+w*$/.test(L[0].c) && pv; base = L.map(r => (hasX ? r.c.replace(/x/g, 'o') : two ? r.c.replace(/g/g, 'w') : 'w'.repeat(r.c.length))); }
      const goal = kd(p) === 'parts' ? L.map(r => 'o'.repeat(r.c.length)) : L.map(r => r.c), rows = L.map((r, j) => ({ c0: base[j], c1: goal[j], n: chg(base[j], goal[j]).length })), xs = goal.some((c, j) => chg(base[j], c).some(k => c[k] === 'x'));
      if (!rows.some(r => r.n) || rows.some((r, j) => chg(base[j], goal[j]).some(k => (xs ? c0Bad(r, k, 'x', 'ogn') : !/[og]/.test(r.c1[k]) || !/[wn]/.test(r.c0[k])))) || (rows.length > 3 && rows.filter(r => r.n).length > 3)) return null;
      S.rows.forEach((r, j) => { r.c = base[j]; }); S.L = D.L; if (D.line) S.line = true; S.tap = { rows, x: xs, cnt }; return S;
    }
    const c0Bad = (r, k, to, from) => r.c1[k] !== to || !from.includes(r.c0[k]);
    // are the parts too small (or too many) to tap one by one?
    function fillMode(ctx, S) {
      const rep = repOf(ctx, S); if (rep === 'line') return true; const n = S.tap.rows.reduce((a, r) => a + r.n, 0); if (n > 12) return true;
      let w = 700, h = 340; try { const rm = ctx.room(); w = rm.w; h = rm.h; } catch (e) { /* not drawn yet */ } const W = Math.max(...S.rows.map(r => r.W || 1)), R = S.rows.length;
      return S.rows.some(r => (rep === 'bar' ? w * 0.78 / (r.d * (R === 1 && W > 3 ? Math.ceil(W / 2) : W)) : Math.min(h * 0.75, w * 0.85 / (W * R)) * 1.9 / r.d) < 44);
    }
    const NB = x => (Number.isInteger(x) ? String(x) : '');
    function tryOf(ctx, p, i) {
      const mv = p.st.map((x, k) => moveOf(p, k)), on = mv.map((m, k) => (m ? k : -1)).filter(k => k >= 0), M = on.slice(-2).includes(i) ? mv[i] : null, a = askOf(ctx, p, i);
      const say = plainT(p.st[i].say), fw = (t, D) => H(fitWords(t, repOf(ctx, D || p.st[i].D)));
      if (!M) return a === false ? false : a ? { ask: fw(a), hint: /[÷×]|same size|\|/.test(a) ? undefined : /Count/.test(a) ? 'Count again.' : 'Look at the picture.' } : null;
      const T0 = M.tap;
      if (T0.turn != null) return { move: true, ask: fw(say.replace(/\s*Count(?: the quarter turns)?:.*$/, '')) + ' Tap each quarter it turns through.', start: S => { S.dm = JSON.parse(JSON.stringify(M)); }, check: S => { const q = S.dm.turns[T0.turn].q; return q === T0.n ? true : !q ? 'Tap the first quarter.' : `You have ${q === 1 ? '1 quarter turn' : q + ' quarter turns'}. ${q < T0.n ? 'Keep going.' : 'That is too far.'}`; } };
      if (T0.cut) return { move: true, ask: `Cut it into ${Bo(T0.cut)} equal parts. Tap the shape to cut it.`, start: S => { S.dm = JSON.parse(JSON.stringify(M)); }, check: S => { const d = S.dm.rows[0].d; return d === T0.cut ? true : d === 1 ? 'Tap the shape.' : `It has ${d} parts. ${d < T0.cut ? 'Tap again.' : 'That is too many. Keep tapping to start again.'}`; } };
      const fill = fillMode(ctx, M), rep = repOf(ctx, M); T0.fill = fill;
      let q = a || say; const mixed = p.st[i].D.rows.some(r => (r.W || 1) > 1);
      if (mixed && !a) q = q.replace(/^((?:Show|Add|Take away) .*?): (?:cross out )?\d+ [a-z-]+?(?: more)?(,? on the same wholes?)?\.$/, (m, x, y) => x + (y ? y.replace(',', '') : '') + '.');
      const cnt = T0.cnt, act = rep === 'line' ? (T0.x ? 'Drag the dot back.' : T0.rows.filter(z => z.n).length > 1 ? 'Drag each dot.' : 'Drag the dot.') : cnt ? 'Tap each part.' : T0.x ? (fill ? 'Tap or drag to cross out.' : 'Tap the parts to cross out.') : fill ? 'Tap or drag to shade.' : 'Tap the parts.';
      if (kd(p) === 'parts') q = 'Count each part one time.'; if (i === 0 && colorOf(p)) q = `Color ${Bo(T0.rows[0].n)} of the ${Bo(M.rows[0].d)} parts.`;
      if (T0.rows.length === 1 && /Put them together/.test(say)) { const g = say.match(/<span class="dm-g">.*?<\/span>/); if (g) q = `Put them together. Add ${g[0]}.`; }
      const told = n => new RegExp('(^|[^\\d/.])' + n + '(?![\\d/.])').test(q.replace(/<[^>]+>/g, '').replace(/\d+ \d+\/\d+|\[\[.*?\]\]/g, ' ')), D1 = p.st[i].D;
      return { move: true, ask: /\u0005/.test(q) ? fw(q.trim()).replace('\u0005', act) : fw(q.trim()) + ' ' + act,
        start: S => { const D = JSON.parse(JSON.stringify(M)); D.tap.fill = fillMode(ctx, D); if (D.tap.cnt) counts(D); S.dm = D; },
        check: S => { const t = S.dm.tap; for (let j = 0; j < t.rows.length; j++) { const r = t.rows[j], c = S.dm.rows[j].c, n = chg(r.c0, c).length; if (n === r.n) continue;
          const l = D1.rows[j].lab, many = t.rows.filter(z => z.n).length > 1 && l && !/\?/.test(l) ? `Look at ${H(l)}. ` : '', d = D1.rows[j].d;
          if (rep === 'line') return many + (!n ? 'Drag the dot along the line.' : n < r.n ? 'Go more to the right.'.replace('right', t.x ? 'left' : 'right') : 'That is too far.');
          if (!n) return many + (t.x ? 'Tap a part to cross it out.' : 'Tap a part to shade it.');
          if (kd(p) === 'equiv' && i) return n < r.n ? 'You need more.' : 'That is too much.';
          if (r.n === chg(r.c0, 'z'.repeat(c.length)).length && !t.x) return 'Some parts are still empty.';
          const you = `You ${t.x ? 'crossed out' : 'shaded'} ${mixed && n > d ? H(mx(n, d)) : pl(n, 'part')}.`; return many + you + (told(r.n) ? ` We need ${r.n}.` : n < r.n ? ' We need more.' : ' That is too many.'); } return true; } };
    }
    // a question of its own for a step whose words tell the answer, or name no number to work out
    const YN = (o, a, k) => `[[${o.map(x => x + '\u200b'.repeat(k || 0)).join('|')}:${a}${'\u200b'.repeat(k || 0)}]]`;
    function askOf(ctx, p, i) {
      const x = p.st[i], last = i === p.st.length - 1, say = plainT(x.say), t = say.replace(/<[^>]+>/g, ''), D = x.D, r0 = D.rows[0]; let m;
      if (x.s && x.a && x.b) {      // compare two amounts: the student picks the sign
        const tl = say.split(/<span class="dm-a">[<>=]<\/span>/)[1] || '', tf = (tl.match(/<span class="dm-a">(true|false|yes|no|agree|disagree)<\/span>/i) || [])[1], cap = tf && cap1(tf.toLowerCase());
        return `${p.st.length > 3 ? '' : 'Look at the shaded amounts. '}${x.a.t} ${YN(['<', '=', '>'], x.s)} ${x.b.t}.` + (cap ? /true|false/i.test(cap) ? ` Is the sentence true? ${YN(['True', 'False'], cap)}` : /yes|no/i.test(cap) ? ` Yes or no? ${YN(['Yes', 'No'], cap)}` : ` ${YN(['Agree', 'Disagree'], cap)}` : '');
      }
      if (kd(p) === 'name') { if (i === 0) return `Count all the equal parts: ${`[[${r0.d}]]`}.`; if (i === 1) return `Count the shaded parts: [[${nOn(r0)}]].`; if (last && (m = t.match(/(Yes, |No\. This is not )(\d+\/\d+)/))) return `${nOn(r0)} of the ${r0.d} equal parts ${nOn(r0) === 1 ? 'is' : 'are'} shaded. Is this ${m[2]}? ${YN(['Yes', 'No'], /^Y/.test(m[1]) ? 'Yes' : 'No')}`; return null; }
      if (kd(p) === 'shade' && i === 0) return `Look at ${Bo(r0.lab)}. The bottom number is how many equal parts to cut. Cut ${(r0.W || 1) > 1 ? 'each' : 'the'} whole into [[${r0.d}]] parts.`;
      if (kd(p) === 'equiv') {
        if ((m = t.match(/Cut each ([a-z-]+) into (\d+): now there are (\d+) equal parts/))) return say.replace(/Cut each .*$/, '') + (i && /^Under/.test(t) ? '' : '') + `We need ${Bo(m[3])} equal parts. Cut each ${m[1]} into [[${m[2]}]].`;
        if ((m = t.match(/Join the parts in groups of (\d+): now there are (\d+) equal parts/))) return say.replace(/Join the .*$/, '') + `We need ${Bo(m[2])} equal parts. Join the parts in groups of [[${m[1]}]].`;
        if ((m = say.match(/^(Now .*?\. )?Shade the same amount: .*?So ([^=]*) = <span class="dm-a">(?:(\d+) )?(\d+)\/(\d+)<\/span>/))) return `${m[1] || ''}Shade the same amount. \u0005 <span style="white-space:nowrap">${m[2]} = ${m[3] ? m[3] + ' ' : ''}\u0001${m[4]}/${m[5]}\u0002</span>`;
        return null;
      }
      if (kd(p) === 'of-amount') {
        if (i === 0 && (m = say.match(/^(.*?The whole is .*?\. The bottom number is ).*cut it into/))) return `${m[1].replace('The bottom number is ', '')}Find ${p.frac || T(nOn(p.st[2].D.rows[0]), r0.d)} of it. Cut it into [[${r0.d}]] equal parts.`;
        if (last && (m = say.match(/^(The top number is .*?: take .*?\. )(\d+ × [\d.,]+ = )?/))) { const a = String(p.ans); if (/^[\d.]+$/.test(a)) return `${m[1]}\u0005 ${m[2] || `1 part is `}[[${a}]].`; }
        return null;
      }
      if (kd(p) === 'percent' && last && (m = say.match(/^Shade (.*?): (\d+ × \d+) = (\d+)\./))) return `Shade ${m[1]}. \u0005 ${m[2]} = [[${m[3]}]].`;
      if (kd(p) === 'equal') { if (i === 0) return `Count the parts: [[${r0.d}]].`; if (i === 1) return `Are part ${O(1)} and part ${Gr(2)} the same size? ${YN(['Yes', 'No'], p.eqv ? 'Yes' : 'No')}`; return `Look at all the parts. They are ${YN(['equal', 'not equal'], p.eqv ? 'equal' : 'not equal')}.`; }
      if (kd(p) === 'up-down' && last) return `The top numbers are ${D.rows.map(r => nOn(r)).join(', ')}. The pattern counts ${YN(['up', 'down'], p.ans)}.`;
      const labs = D.rows.map(r => r.lab).filter(Boolean), A = [...say.matchAll(/<span class="dm-a">([^<]*)<\/span>/g)].map(z => z[1]);
      if (kd(p) === 'order' && labs.length > 2) { const up = /smallest first/.test(p.st[p.st.length - 1].say); if (i === 1 && (m = t.match(/The (smallest|greatest) is (.*?)\.$/))) return `Which is the ${m[1]}? ${YN(labs, m[2])}`; if (last && A.length <= 6) return `Put them in order, ${up ? 'smallest' : 'greatest'} first: ${A.map(z => YN(labs, z)).join(' ')}`; return null; }
      if (kd(p) === 'most' && last && A.length && labs.includes(A[0])) return `Which is ${/ is (the greatest|the smallest|greater|less)/.exec(t) ? / is (the greatest|the smallest|greater|less)/.exec(t.slice(t.lastIndexOf(A[0] + ' is')) || t)[1] : 'greater'}? ${YN(labs, A[0])}`;
      if ((kd(p) === 'pick' || kd(p) === 'line-pick') && last && labs.length > 1) { const rf = labs[0], wd = (t.match(/ (?:is|are) (equal to|greater than|less than) /) || [])[1], L = labs.slice(1); if (kd(p) === 'pick' && wd && L.length <= 6) return `Is it ${wd} ${rf}? ${L.map((z, k) => `<span style="white-space:nowrap">${z}: ${YN(['Yes', 'No'], A.includes(z) ? 'Yes' : 'No', k + 1)}</span>`).join(' ')}`; }
      if (/^(Show .*Cut |Make the parts the same size)/.test(t) && / = /.test(t)) { let n = 0; const u = {}; const q = say.replace(/<span class="dm-o">(\d+\/\d+)<\/span>/g, '$1').replace(/ = (\d+ )?(\d+)\/(\d+)/g, (z, w, a, d) => { n++; const v = u[a] ? '0'.repeat(u[a]) + a : a; u[a] = (u[a] || 0) + 1; return ` = ${w || ''}\u0001${v}/${d}\u0002`; }).replace(/(\d+ )?\d+\/\d+ = (\d+ )?\u0001[^\u0002]*\u0002\.?/g, '<span style="white-space:nowrap">$&</span>'); return n ? q : null; }
      if (kd(p) === 'half-past' && last && (m = t.match(/The time is half past (\d+)/))) return `The hour hand is past ${Bo(m[1])}. It is half past [[${m[1]}]].`;
      if (kd(p) === 'whole' && last && r0.d < 25) return `Count: how many ${U(r0.d, 2)} make 1 whole? [[${r0.d}]]`;
      if (kd(p) === 'cut' && last) return `Now there are ${Bo(r0.d)} equal parts. Each part is \u00031/${r0.d}\u0004.`;
      if (last && (m = t.match(/: this is (the [^.]*)\.$/)) && labs.length > 1 && A.length) return `Which is ${m[1]}? ${YN(labs, A[0])}`;
      if (last && kd(p) === 'mark') return false;
      if (i === 0 && (m = t.match(/^100 ÷ (\d+) = (\d+), so .*?of the whole is ([\d.,]+)/))) return `${m[1]}% of the whole is ${Bo(m[3])}. How many ${m[1]}% parts make 100%? [[${m[2]}]]`;
      if ((m = say.match(/^(.*Count the full wholes: )(.*)$/))) return m[1] + m[2].replace(/<[^>]+>/g, '').replace(/^(\d+) (wholes?)/, (z, a, b) => `[[${a}]] ${b}`).replace(/Then (\d+) ([a-z-]+) left/, (z, a, b) => `Then [[0${a}]] ${b} left`);
      if (!last && (m = say.match(/^(.*(?:Count the (?:shaded )?parts|Count the parts from 0 to the (?:first )?missing number): )(.*)$/)) && /^\D*\d+/.test(m[2].replace(/<[^>]+>/g, '')) && !/[≈×+]/.test(m[2])) return m[1] + m[2].replace(/<[^>]+>/g, '').replace(/^(\d+)( [a-z-]+)?.*$/, (z, a, b) => `[[${a}]]${b || ''}.`);
      // "12 ÷ 4 = 3. So 12/4 = 3.": the first sentence keeps its sum, without the answer
      if (last && /So .*=|The shaded amount is/.test(t) && / = \d+(?: with \d+ left)?\. /.test(t)) { const z = tidy(say.replace(/ = \d+(?: with \d+ left)?\. /, '. ')); if (z) return z; }
      // the last count: the sum with its answer as boxes; the words before it say the count, so they go
      if (last && (m = say.match(/^Count (all the [a-z-]+|what is left|the green parts|the crossed out parts|the [a-z-]+): .*?\. ((?:So )?[^.]*? = )?(.*)$/))) { const R = (m[2] || '') + m[3], k = R.indexOf('<span class="dm-a">'); if (k >= 0 && /=/.test(R)) { const z = tidy(R); if (z) return `Count ${m[1]}. ${z.replace(/^([^.]*? = [\u0001\u0003\[][^.]*\.?)/, '<span style="white-space:nowrap">$1</span>')}`; } }
      return null;
    }
    // the answers in the last words as boxes: a plain fraction has both numbers as boxes, "7/5 = 1 2/5" only its top and whole
    // numbers; true / false and yes / no are a choice. null: an answer in words
    function tidy(R) {
      let bad = false; const u = {}, uq = a => { const v = '0'.repeat(u[a] || 0) + a; u[a] = (u[a] || 0) + 1; return v; };
      const out = R.replace(/<span class="dm-a">(.*?)<\/span>/g, (z, x) => {
        const y = x.trim(); if (/^(true|false)$/i.test(y)) return YN(['true', 'false'], y.toLowerCase()); if (/^(yes|no)$/i.test(y)) return YN(['Yes', 'No'], cap1(y.toLowerCase()));
        if (!/^[\d\s/=.,%]+$/.test(y)) { bad = true; return z; } const one = /^\d+\/\d+$/.test(y);
        return y.replace(/(\d+)\/(\d+)|\d[\d,]*(?:\.\d+)?/g, (w, n, d) => (n ? (one ? `\u0003${uq(n)}/${uq(d)}\u0004` : `\u0001${uq(n)}/${d}\u0002`) : (u[w] = u[w] || 1, `[[${w}]]`))); });
      return bad ? null : out;
    }
    // the box inside a stacked fraction: \u0001n/d\u0002 is n (the box) over d
    const boxFr = h => h.replace(/\u0003<span class="fr"><span>(\d+)<\/span><span>(\d+)<\/span><\/span>\u0004/g, (m, n, d) => fracHTML('[[' + n + ']]', '[[' + d + ']]')).replace(/\u0001<span class="fr"><span>(\d+)<\/span><span>(\d+)<\/span><\/span>\u0002/g, (m, n, d) => fracHTML('[[' + n + ']]', d)).replace(/[\u0001-\u0005]/g, '');
    // each shaded part shows its count
    const counts = D => { D.rows.forEach(r => { let n = 0; r.pt = [...r.c].map(x => (x === 'w' ? '' : String(++n))); }); };
    // a tap (or a drag) on part i of row j: that part, or up to that part
    function tapPart(ctx, j, i, o) {
      const D = ctx.s.dm, t = D && D.tap; if (!t) return false;
      if (t.turn != null) { const T1 = D.turns[t.turn]; if (j !== t.turn) return false; const q = !o.drag && T1.q === i + 1 ? i : i + 1; if (q === T1.q) return false; T1.q = q; return true; }
      if (t.cut) { if (o.drag) return false; const w = D.rows[0]; w.d = w.d >= Math.max(6, t.cut + 2) ? 1 : w.d + 1; w.c = 'w'.repeat(w.d); return true; }
      const r = D.rows[j], R = t.rows[j]; if (!r || !R.n) return false; const ok = k => (t.x ? /[ogn]/.test(R.c0[k]) : R.c0[k] === 'w' || (/n/.test(R.c0) && R.c0[k] === 'n')), let0 = R.c1[chg(R.c0, R.c1).pop()], to = k => (t.x ? 'x' : /[og]/.test(R.c1[k]) && R.c1[k] !== R.c0[k] ? R.c1[k] : let0), was = r.c, c = [...was];
      if (t.fill) { let e = i; if (!o.drag && !o.tick) { const now2 = chg(R.c0, was); if (now2.length && (t.x ? now2[0] : now2[now2.length - 1]) === i) e = t.x ? i + 1 : i - 1; } c.forEach((x, k) => { if (ok(k)) c[k] = (t.x ? k >= e : k <= e) ? to(k) : R.c0[k]; }); }
      else { if (!ok(i)) return false; const on = c[i] !== R.c0[i]; if (o.drag && on === o.set) return false; c[i] = on ? R.c0[i] : to(i); }
      r.c = c.join(''); if (t.cnt) counts(D); return r.c !== was;
    }
    // what to touch while the step waits: the next part has the blue dashed halo; every part takes a tap
    function tapLayer(ctx, svg, rep) {
      const D = ctx.s.dm, t = D.tap, mk = (n, a) => { const e = document.createElementNS(NS, n); Object.keys(a).forEach(k => e.setAttribute(k, a[k])); return e; }; if (!svg) return;
      const halo = el => { if (!el) return; const q = el.querySelector('path'); if (!q) return; const b = q.getBBox(), k = 0.84, x = b.x + b.width / 2, y = b.y + b.height / 2, h = mk('path', { d: q.getAttribute('d'), class: t.x ? 'fh-halo on' : 'fh-halo', transform: `translate(${f1(x)} ${f1(y)}) scale(${k}) translate(${f1(-x)} ${f1(-y)})` }); el.parentNode.insertBefore(h, el.nextSibling); };
      const btn = (e, lab, on) => { e.setAttribute('tabindex', '0'); e.setAttribute('role', 'button'); e.setAttribute('aria-pressed', String(!!on)); e.setAttribute('aria-label', lab); e.classList.add('fh-tap'); };
      if (t.turn != null) { const q = D.turns[t.turn].q; for (let i = 0; i < 4; i++) { const e = svg.querySelector(`[data-id="p${t.turn}_${i}"]`); if (e) btn(e, 'Quarter ' + (i + 1), i < q); } return halo(svg.querySelector(`[data-id="p${t.turn}_${q}"]`)); }
      if (t.cut) { const e = [...svg.querySelectorAll('[data-id^="p0_"]')]; e.forEach((x, k) => btn(x, 'Cut: ' + e.length + (e.length === 1 ? ' part' : ' parts'))); return halo(e[0]); }
      t.rows.forEach((R, j) => {
        if (!R.n) return; const r = D.rows[j], got = chg(R.c0, r.c), free = [...R.c0].map((x, k) => ((t.x ? /[ogn]/.test(x) : /n/.test(R.c0) ? x === 'n' : x === 'w') ? k : -1)).filter(k => k >= 0), left = free.filter(k => !got.includes(k)), nx = t.x ? left[left.length - 1] : left[0];
        if (rep === 'line') {
          const tick = k => { const e = svg.querySelector(`[data-id="c${j}_${k}"],[data-id="c${j}_${k}n"]`), m = e && e.getAttribute('d').match(/^M([\d.-]+) ([\d.-]+)V([\d.-]+)/); return m ? [+m[1], (+m[2] + +m[3]) / 2] : null; }, n = r.c.length, a = tick(0), z = tick(n); if (!a || !z) return; const st = (z[0] - a[0]) / n, hh = Math.min(110, ctx._fh.H / D.rows.length * 0.8);
          for (let k = t.x ? 0 : free[0]; k <= n; k++) { const h = mk('rect', { x: f1(a[0] + (k - 0.5) * st), y: f1(a[1] - hh / 2), width: f1(st), height: f1(hh), fill: 'transparent', 'data-tick': k, 'data-row': j }); btn(h, 'Mark ' + k, false); svg.appendChild(h); }
          const e = t.x ? (got.length ? got[0] : endOf(r)) : endOf(r), x = a[0] + e * st, g = mk('g', { class: 'nl-dot', 'pointer-events': 'none' }); g.innerHTML = `<circle cx="${f1(x)}" cy="${f1(a[1])}" r="26" class="halo"/><circle cx="${f1(x)}" cy="${f1(a[1])}" r="14"/>`; svg.appendChild(g); return;
        }
        free.forEach(k => { const e = svg.querySelector(`[data-id="p${j}_${k}"]`); if (e) btn(e, 'Part ' + (k + 1), got.includes(k)); });
        if (nx != null) halo(svg.querySelector(`[data-id="p${j}_${nx}"]`));
      });
    }
    // the move's own touch: it takes the press before the tool's own gestures
    const WIRED = new WeakSet(), moving = ctx => !!(ctx.tr && ctx.tr.move && !ctx.tr.done && ctx.s.dm && ctx.s.dm.tap);
    function wire(ctx) {
      const box = ctx.v.box; if (WIRED.has(box)) return; WIRED.add(box); let g = null; const stop = e => { e.stopImmediatePropagation(); e.preventDefault(); };
      const at = el => { const e = el && el.closest && el.closest('[data-tick], [data-id]'); if (!e || !box.contains(e)) return null; if (e.dataset.tick != null) return { j: +e.dataset.row, i: +e.dataset.tick, tick: true }; const m = e.dataset.id.match(/^p(\d+)_(\d+)$/); return m ? { j: +m[1], i: +m[2] } : null; };
      const go = (p, o) => { const D = ctx.s.dm, x = D.tap.x; return ctx.act(() => tapPart(ctx, p.j, p.tick ? (x ? p.i : p.i - 1) : p.i, Object.assign({ tick: p.tick }, o))); };
      box.addEventListener('pointerdown', e => { if (!moving(ctx) || e.button) return; stop(e); const p = at(document.elementFromPoint(e.clientX, e.clientY)) || at(e.target); if (!p) return; const D = ctx.s.dm, R = D.tap.rows && D.tap.rows[p.j], was = D.rows[p.j]; g = { j: p.j, last: p.i, tick: p.tick, set: !!(R && was && was.c[p.i] === R.c0[p.i]) }; try { box.setPointerCapture(e.pointerId); } catch (x) { /* */ } go(p, {}); }, true);
      box.addEventListener('pointermove', e => { if (!moving(ctx)) return; e.stopImmediatePropagation(); if (!g) return; let p = at(document.elementFromPoint(e.clientX, e.clientY)); if (g.tick && !(p && p.j === g.j)) { let bd = 1e9; box.querySelectorAll(`[data-tick][data-row="${g.j}"]`).forEach(t => { const q = t.getBoundingClientRect(), d = Math.abs(q.left + q.width / 2 - e.clientX); if (d < bd) { bd = d; p = { j: g.j, i: +t.dataset.tick, tick: true }; } }); } if (!p || p.j !== g.j || p.i === g.last) return; g.last = p.i; go(p, { drag: true, set: g.set }); }, true);
      ['pointerup', 'pointercancel', 'click', 'dblclick'].forEach(k => box.addEventListener(k, e => { if (k[0] === 'p') g = null; if (moving(ctx)) stop(e); }, true));
      box.addEventListener('keydown', e => { if (!moving(ctx) || (e.key !== 'Enter' && e.key !== ' ')) return; const p = at(document.activeElement); if (!p) return; stop(e); const q = p.tick ? `[data-tick="${p.i}"][data-row="${p.j}"]` : `[data-id="p${p.j}_${p.i}"]`; go(p, {}); const n = box.querySelector(q); if (n) n.focus({ preventScroll: true }); }, true);
    }
    function demo(ctx) {
      const p = now(ctx.loaded, keyOf(ctx.loaded, ctx.key || ctx.def.key)); if (!p) return null;
      return { kind: p.kind, ans: p.ans, hint: HINT[p.kind] || 'Tap the parts to work it out.', eq: p.eq,
        open: bare(p.st[0].D.rows.length && p.st[0].D.rows.some(r => r.uq) ? p.st[0].D : opening(p)),
        steps: p.st.map((x, i) => { const j = JSON.stringify(x.D), prev = i ? p.st[i - 1].D : null; return { try: ctx.def.key === 'decimalgrid' ? undefined : () => { const t = tryOf(ctx, p, i); if (t && t.ask) t.ask = boxFr(t.ask); return t; }, get say() { return H(fitWords(x.say, repOf(ctx, x.D))); }, run: S => { S.dm = JSON.parse(j); }, anim: c => anim(c, prev, x.D) }; }) };
    }
    // Try it, before the first step is done: the problem's own picture, with nothing worked out
    const opening = p => { const D = JSON.parse(JSON.stringify(p.st[0].D)); if (kd(p) === 'name') D.rows.forEach(r => { delete r.lab; }); if (['shade', 'of-amount'].includes(kd(p))) D.rows.forEach(r => { r.c = 'w'.repeat(r.W || 1); r.d = 1; }); return D; };
    const live = ctx => { const s = ctx.s; if (ctx.tr && !ctx.tr.done && !ctx.tr.read && !s.dm && ctx.stp && ctx.stp.demo && !ctx.stp.i && ctx.dplan && ctx.dplan.open && ctx.def.key !== 'decimalgrid') s.dm = JSON.parse(JSON.stringify(ctx.dplan.open)); if (s.dm && !(ctx.stp && ctx.stp.demo)) delete s.dm; return s.dm && Array.isArray(s.dm.rows) ? s.dm : null; };
    // draws the step's picture; o.kinds: the shapes of the tool's pill row
    function draw(ctx, o) {
      const D = live(ctx); if (!D) return false; const v = ctx.v, rep = repOf(ctx, D);
      if (o && o.kinds) FS.head(ctx, { kinds: o.kinds, shape: FS.cur(ctx, src(ctx.loaded).shape, dfl(ctx)), view: null, hide: v.host.clientHeight < 380 || rep === 'line' || rep === 'grid' || !!D.turns || !!ctx.tr });
      const rm = ctx.room(), W = Math.max(320, Math.round(rm.w) - 4), HT = Math.max(150, Math.round(rm.h) - 4), z = ctx.z || 1;
      v.box.innerHTML = `<svg class="fh-svg" viewBox="0 0 ${W} ${HT}" xmlns="${NS}" role="img" aria-label="The fraction picture">${render(D, rep, W, HT, z)}</svg>`;
      ctx._fh = { W, H: HT, z, rep }; ctx.minFs = 0; size(ctx, W, HT); if (moving(ctx)) { wire(ctx); tapLayer(ctx, ctx.svg(), rep); } return true;
    }
    // from the picture before to this one: what changed comes in, in the order it is said
    function anim(ctx, prev, D) {
      const svg = ctx.svg(), G = ctx._fh; if (!svg || !G || !window.AwsajMotion) return null;
      const was = {}; if (prev) { const t = document.createElementNS(NS, 'svg'); t.innerHTML = render(prev, G.rep, G.W, G.H, G.z); t.querySelectorAll('[data-id]').forEach(e => { was[e.dataset.id] = e; }); }
      const q = AwsajMotion.seq(svg), E = [...svg.querySelectorAll('[data-id]')], id = e => e.dataset.id, fresh = e => !was[id(e)], diff = e => was[id(e)] && was[id(e)].outerHTML !== e.outerHTML;
      const frame = E.filter(e => /^[ea]\d/.test(id(e))), moved = frame.some(diff) || !prev, late = /^(l|v|d|r|bo|ot|bu|ut|o)\d|^note/;
      const base = moved ? E.filter(e => !late.test(id(e)) && !(/^p/.test(id(e)) && e.dataset.on !== 'w') && !/^t/.test(id(e)) && !/n$/.test(id(e))) : E.filter(e => /^[eac]\d/.test(id(e)) && fresh(e) && !/n$/.test(id(e)));
      if (base.length) q.fade(base, { ms: 300 });
      const cuts = E.filter(e => /^c.*n$/.test(id(e)) && fresh(e)); if (cuts.length) q.draw(cuts, { gap: Math.min(90, 700 / cuts.length), ms: 350 });
      const parts = E.filter(e => /^p/.test(id(e)) && e.dataset.on !== 'w' && (moved || fresh(e) || was[id(e)].dataset.on !== e.dataset.on)), gone = moved ? [] : E.filter(e => /^p/.test(id(e)) && e.dataset.on === 'w' && was[id(e)] && was[id(e)].dataset.on !== 'w');
      if (gone.length) q.fade(gone, { ms: 400 });
      const xs = parts.filter(e => e.dataset.on === 'x').map(e => e.querySelector('.fh-x')).filter(Boolean), cl = parts.filter(e => e.dataset.on !== 'x');
      if (cl.length) q.fade(cl, { gap: Math.min(160, 1400 / cl.length), ms: 260 }); if (xs.length) q.draw(xs, { gap: Math.min(200, 1300 / xs.length), ms: 300 });
      const ts = E.filter(e => /^[tk]\d/.test(id(e)) && (moved || fresh(e) || diff(e))); if (ts.length) q.fade(ts, { gap: Math.min(170, 1400 / ts.length), ms: 220 });
      const br = E.filter(e => /^(bo|bu|d|r)\d/.test(id(e)) && (fresh(e) || diff(e))); if (br.length) q.fade(br, { ms: 350 });
      const lb = E.filter(e => /^(l|ot|ut|o)\d/.test(id(e)) && (fresh(e) || diff(e))); if (lb.length) q.fade(lb, { ms: 300 });
      const an = E.filter(e => /^(v\d|note)/.test(id(e)) && (fresh(e) || diff(e))); if (an.length) q.appear(an, { gap: 120, ms: 350 });
      return q.play();
    }
    function judge(cfg, key, v) {
      now(cfg, key); const Q = memo && memo.Q; if (!Q) return null; let V = values(units((Q.A || '').replace(/\([^)]*\)/g, ' ')));
      if (!V.length) V = tokens(units(Q.q)).filter(x => x.k === 'n' && x.box != null && x.v != null).map(x => x.v); return V.length ? near(V[V.length - 1], v) : null;
    }
    // the numbers the problem gives: those in the sum before its answer is shown
    const says = p => (p.eq(false).replace(/<\/span><span>/g, '/').replace(/<[^>]+>/g, ' ').match(/\d+(?:\.\d+)?(?:\/\d+)?%?/g) || []).map(x => (/%/.test(x) ? parseFloat(x) / 100 : /\//.test(x) ? x.split('/')[0] / x.split('/')[1] : +x));
    // does a picture of the amount v show the answer before its step?
    const tells = (p, v) => !says(p).some(x => near(x, v)) && (Array.isArray(p.ans) ? p.ans : [p.ans]).some(a => typeof a === 'number' && near(a, v));
    // the bars that open for the problem: its own numbers, the answer a "?"; null: the set-up already does it
    function fit(cfg, key, dflt) {
      const p = now(cfg, keyOf(cfg, key)); if (!p || !p.tr || !p.tr.length || p.tr.length > 6) return null;
      const M = p.tr.map(t => t.q ? { den: t.d, shaded: '?', answer: t.a, bars: t.W } : Object.assign({ den: t.d, shaded: t.n || 0, bars: t.W }, t.name != null ? { name: String(t.name) } : { ask: true }));
      const same = (x, m) => x.d === m.den && (m.shaded === '?' ? x.tgt != null : x.tgt == null && x.on === m.shaded), given = M.filter(m => m.shaded !== '?');
      if (!M.some(m => m.ask) && given.every(m => dflt.some(x => same(x, m))) && dflt.filter(x => x.tgt == null).length <= given.length && dflt.every(x => x.tgt != null || M.some(m => same(x, m)))) return null;
      return M;
    }
    return { judge, read, plan, keyOf, near, says, tells, now, demo, draw, live, tryOf, boxFr, src, fit, render, H, picText, units, tokens };
  })();
  TK.FracShow = SH;
})();
