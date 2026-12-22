/* Kit tool: paperfold (Paper folding: strips and squares). New key (planned in tools_catalog.py, built here).
   Set-up keys: { k: 'paperfold', shape: "strip"|"square", parts, folds: ["half", "third", ...], shade, line, refold, label,
   cols, rows, shadeCols, shadeRows }.
   strip: opens creased into `parts` equal parts with the first `shade` parts shaded (the problem's numbers); `folds` opens flat
   paper and Show answer / Show steps play the folds (["half","half"] -> 4 parts); line: true lays the opened strip on a 0 to 1
   number line (the creases are the marks). square: `folds` opens flat and plays them, one way then the other; cols / rows /
   shadeCols / shadeRows shade columns one way and rows the other, so the overlap is a fraction of a fraction; a square with
   `parts` is folded both ways when it can be (2 = 2 × 1, 4 = 2 × 2, 6 = 3 × 2, 8 = 4 × 2, 9 = 3 × 3, 16 = 4 × 4; otherwise
   `parts` columns). Folding is exact: parts are always equal.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap the grip (the round handle at the paper's edge) = fold in
   half that way (or drag it over to the other edge); tap the folded paper = open it; tap a part = shade it (tap again: rub
   it out; a square shades its column, or its row / one part as the gear says); drag across parts to shade them. Under the
   picture: Equal parts − / + (a square: Columns − / + and Rows − / +) and Fold in half / Open it. Behind the gear: Fold in 3
   (a square: also Fold in half the other way, and A tap shades A column | A row | One part), On the line and Fractions on
   the parts (a strip), Clear the shading, Flat paper. Show steps: each fold, open it, then how much is shaded. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, PC = window.AwsajPC; if (!TK || !W1 || !W2 || !PC) return;
  const { clamp, int, NS, P2S, R2S, elC, HELPBTN, size, fracHTML, COLORS } = TK.util;
  // drawing units: the strip (X0, SY, L × SH), its number line (LY), the square (QX, QY, SQ); the grips sit GP past an edge
  const X0 = 24, L = 1000, SY = 20, SQ = 500, QX = 16, QY = 16, GP = 44, MAXP = 30, MAXC = 12;
  const SW_A = '#f6c17a', SW_B = '#9ecbe8';
  const RM = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  const SQP = { 2: [2, 1], 4: [2, 2], 6: [3, 2], 8: [4, 2], 9: [3, 3], 12: [4, 3], 16: [4, 4] };
  const FOLDM = f => { const t = String(f).toLowerCase(); return /half|^2$/.test(t) ? 2 : /third|^3$/.test(t) ? 3 : /quarter|^4$/.test(t) ? 4 : /fifth|^5$/.test(t) ? 5 : int(t, 2); };
  // the strip's height grows to its room's shape (Tim, 4 Dec: the picture fills the tool area): kept on the state out of
  // its JSON (s._sh, not enumerable), 340 until the room is known; the number line sits LY under the strip
  const SHf = s => s._sh || 340, LYf = s => SY + SHf(s) + 130;
  let sqNow = false;      // the drawn paper is a square: no room fit (the frame may put the controls beside it)
  const gcd = (a, b) => b ? gcd(b, a % b) : a;
  const cnt = s => [...s.on].filter(x => x !== '0').length;
  const FW = m => m === 2 ? 'half' : m === 3 ? '3' : String(m);
  // a number of parts as folds (2s, 3s, 5s), or null
  const factor = n => { const out = []; for (const m of [2, 3, 5]) while (n > 1 && n % m === 0) { out.push(m); n /= m; } return n === 1 && out.length ? out : null; };
  /* ---------------- Show me (Tim, 22 Dec): window.AwsajPaperShow { planFor(I, shape, meta) } makes the steps for equal parts and
     fractions on a bar, square, circle or triangle; Know your shapes asks it too. The step picture is Know your shapes' engine
     (AwsajShapeShow). A paper is { all, p: [parts], kind }: cut(kind, n, uneven) */
  const SS = window.AwsajShapeShow, SM = window.AwsajSM;
  const AP = SS && SM ? (() => {
    const { plan, EQt, an, pl, cap1, upto, cen, arcPts, yn, ynWord, lettersOf, nLet, lastHow, RC, sect, okA, cntSay, flapMo, auto, namesIn, and, INK, PC: C3 } = SS;
    const { y, o, g, a, end } = SM, LET = 'ABCDEFGH', sum = v => v.reduce((p, q) => p + q, 0), f1 = v => (+v).toFixed(1);
    const DW = { 2: 'half', 3: 'third', 4: 'fourth', 5: 'fifth', 6: 'sixth', 7: 'seventh', 8: 'eighth', 9: 'ninth', 10: 'tenth', 11: 'eleventh', 12: 'twelfth', 100: 'hundredth' }, NW = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten'];
    const dws = (n, k) => k === 1 ? DW[n] : n === 2 ? 'halves' : DW[n] + 's', fw = (k, n) => DW[n] ? `${k} ${dws(n, k)}` : `${k}/${n}`;
    const DRE = 'halves|half|thirds?|fourths?|quarters?|fifths?|sixths?|sevenths?|eighths?|ninths?|tenths?|twelfths?|hundredths?', dOf = w => w ? +Object.keys(DW).find(k => new RegExp('^' + (k === '2' ? 'hal' : DW[k])).test(w)) || (/^quarter/.test(w) ? 4 : 0) : 0;
    const FR = (k, n, c) => `<span class="dm-${c}" style="display:inline-block;padding:.18em .22em;line-height:1">${fracHTML(k, n)}</span>`;
    // does the slide's answer say this fraction: 3/4, 3 fourths, three fourths (its step list writes 3/4 as "34")
    const okF = (I, k, n) => { const t = SM.lower([I.answer].concat(I.exact ? [] : I.how).join(' ; ')); if (new RegExp(`(^|\\D)${k}(/| (out )?of )${n}(?!\\d)`).test(t)) return true; if (DW[n] && new RegExp(`\\b(${k}|${NW[k] || k})( more)? (${dws(n, k)}|${n === 4 ? (k === 1 ? 'quarter' : 'quarters') : dws(n, 1)})\\b`).test(t)) return true; if (n === 2 && k === 1 && /\bhalf\b/.test(t) || k === n && /(1|one) whole/.test(t)) return true; return !I.exact && (new RegExp(`\\b${k}${n}\\b|write ${k} (on top|over)`).test(t) || !/\d/.test(t)); };
    /* ---- the paper and its parts ---- */
    const X = 320, Y = 160, TRI = [[320, 40], [470, 280], [170, 280]];
    function cut(kind, n, un, B) {
      B = B || {}; const cx = B.cx || X, cy = B.cy || Y, k = B.k || 1;
      if (kind === 'circle') { const r = 125 * k, all = arcPts(cx, cy, r, r, -90, 270, 72); if (un && n === 2) { const c = 0.38, t = Math.acos(c) / (Math.PI / 180), L1 = arcPts(cx, cy, r, r, t, 360 - t, 50), R1 = arcPts(cx, cy, r, r, -t, t, 30); return { kind, all, p: [L1, R1], fx: cx + r * c }; } const W = un ? upto(n).map(i => i % 2 ? 1 : 2.1) : Array(n).fill(1), S = sum(W); let at = -90; return { kind, all, c: [cx, cy], r, W, p: W.map(w => { const q = sect(cx, cy, r, at, at + w / S * 360); at += w / S * 360; return n === 1 ? all : q; }), fx: cx }; }
      if (kind === 'hexagon' && n === 6 && !un) { const r = 130 * k, v = i => [cx + r * Math.cos(i * Math.PI / 3), cy + r * Math.sin(i * Math.PI / 3)], ix = [4, 5, 0, 1, 2, 3]; return { kind, all: ix.map(v), c: [cx, cy], r, W: Array(6).fill(1), p: ix.map(i => [[cx, cy], v(i), v(i + 1)]) }; }
      if (kind === 'triangle' && n === 2 && un) { const T = TRI.map(p => [cx + (p[0] - 320) * k, cy + (p[1] - 160) * k]), [t, r, l] = T, fx = cx - 55 * k, m = [fx, t[1] + (t[0] - fx) / (t[0] - l[0]) * (l[1] - t[1])], b = [fx, l[1]]; return { kind, all: T, p: [[m, b, l], [t, r, b, m]], fx }; }
      if (kind === 'triangle' && (n === 2 || n === 4) && !un) { const T = TRI.map(p => [cx + (p[0] - 320) * k, cy + (p[1] - 160) * k]), m = (p, q) => [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2], [t, r, l] = T; if (n === 2) return { kind, all: T, p: [[t, m(r, l), l], [t, r, m(r, l)]], fx: cx }; const tr = m(t, r), tl = m(t, l), b = m(r, l); return { kind, all: T, p: [[t, tr, tl], [tl, b, l], [tl, tr, b], [tr, r, b]] }; }
      if ((kind === 'pentagon' || kind === 'heart') && n === 2) { let R1; if (kind === 'pentagon') { const v = i => [cx + 135 * k * Math.sin(i * 0.4 * Math.PI), cy + 10 - 135 * k * Math.cos(i * 0.4 * Math.PI)], b = v(2); R1 = [v(0), v(1), b, [cx, b[1]]]; } else R1 = upto(41).map(i => { const t = (i - 1) / 40 * Math.PI; return [cx + 8.4 * k * 16 * Math.sin(t) ** 3, cy - 14 - 8.4 * k * (13 * Math.cos(t) - 5 * Math.cos(2 * t) - 2 * Math.cos(3 * t) - Math.cos(4 * t))]; }); const L1 = R1.map(p => [2 * cx - p[0], p[1]]); return { kind, all: R1.concat(L1.slice(1, -1).reverse()), p: [L1, R1], fx: cx, ft: R1[0][1], fb: R1[R1.length - 1][1] }; }
      const sq = kind === 'square', w = (sq ? 250 : n > 6 ? 580 : 480) * k, h = (sq ? 250 : 150) * k, x0 = cx - w / 2, y0 = cy - h / 2, all = RC(x0, y0, w, h);
      if (sq && n === 4) { const v = un ? 0.64 : 0.5, xs = [0, v * w, w], ys = [0, v * h, h]; return { kind, all, grid: 1, p: [[0, 0], [1, 0], [0, 1], [1, 1]].map(([i, j]) => RC(x0 + xs[i], y0 + ys[j], xs[i + 1] - xs[i], ys[j + 1] - ys[j])), fx: cx }; }
      if (B.diag && n === 2) return { kind, all, p: [[[x0, y0], [x0 + w, y0], [x0, y0 + h]], [[x0 + w, y0], [x0 + w, y0 + h], [x0, y0 + h]]], fx: null };
      const W = un ? upto(n).map(i => i === n ? 2.1 : i % 2 ? 1 : 1.35) : Array(n).fill(1), S = sum(W); let at = x0; return { kind, all, W, p: W.map(z => { const q = RC(at, y0, z / S * w, h); at += z / S * w; return q; }), fx: x0 + W[0] / S * w };
    }
    // the drawing: color the first k parts (or the listed ones), numbers or fractions on them
    const ac = p => { let A = 0, u = 0, v = 0; p.forEach((q, i) => { const r = p[(i + 1) % p.length], c = q[0] * r[1] - r[0] * q[1]; A += c; u += (q[0] + r[0]) * c; v += (q[1] + r[1]) * c; }); return [u / (3 * A), v / (3 * A)]; };
    const pic = (P, x) => { x = x || {}; const on = i => Array.isArray(x.on) ? x.on.includes(i) : i < (x.on || 0), ln = x.nl; return { poly: (ln ? [] : P.p.map((p, i) => ({ id: (x.pre || '') + i, pts: p, c: on(i) ? x.c || 'o' : x.cc ? x.cc(i) : 'w', sw: 5, lb: x.lb ? x.lb(i) : null, lp: x.lp, lc: P.kind === 'circle' ? ac(p) : null, fs: x.fs || (P.p.length > 8 ? 24 : 32) }))).concat([{ id: (x.pre || '') + 'all', pts: P.all, nf: true, c: 'b', sw: 7, ...(ln ? { nf: false } : {}) }]), txt: x.t ? [].concat(x.t).map((z, i) => typeof z === 'string' ? { id: 't' + i, x: 320, y: 316, t: z, c: x.tc || 'a' } : { id: 't' + i, ...z }) : null }; };
    const D2 = (D, E) => ({ poly: (D.poly || []).concat(E.poly || []), seg: (D.seg || []).concat(E.seg || []), txt: (D.txt || []).concat(E.txt || []), sh: (D.sh || []).concat(E.sh || []) });
    // every other part, laid on the first part (2 parts: the second folds over)
    function lay(P, un) { return (q, svg) => { const n = P.p.length, mk = pts => { const e = document.createElementNS(NS, 'polygon'); e.setAttribute('points', pts.map(p => p.map(f1).join(',')).join(' ')); e.setAttribute('fill', '#f6a85e'); e.setAttribute('stroke', '#c2600f'); e.setAttribute('stroke-width', 5); e.setAttribute('class', 'mo-x'); e.setAttribute('opacity', '0'); svg.appendChild(e); return e; };
      if (n === 2 && P.fx != null) flapMo(q, svg, P.p[1], [P.fx, 160], 90, true); else if (P.fx != null || P.kind !== 'triangle') { const m = Math.min(n - 1, 5), T = i => { if (P.W && P.c) { const S = sum(P.W), d = sum(P.W.slice(0, i)) / S * 360; return { transform: `rotate(${f1(-d)}deg)`, transformOrigin: `${P.c[0]}px ${P.c[1]}px`, transformBox: 'view-box' }; } const b = pts => [Math.min(...pts.map(p => p[0])), Math.min(...pts.map(p => p[1]))], u = b(P.p[0]), v = b(P.p[i]); return { transform: `translate(${f1(u[0] - v[0])}px,${f1(u[1] - v[1])}px)` }; };
        upto(m).forEach(i => { const t = T(i), z = t.transformOrigin ? { transform: 'rotate(0deg)', transformOrigin: t.transformOrigin, transformBox: 'view-box' } : { transform: 'translate(0px,0px)' }; q.to(mk(P.p[i]), [{ opacity: 0, ...z }, { opacity: 0.95, offset: 0.05, ...z }, { opacity: 0.95, offset: 0.55, ...t }, { opacity: 0.95, offset: 0.95, ...t }, { opacity: 0, ...t }], { ms: m > 3 ? 900 : 1300 }); }); }
      q.appear(svg.querySelectorAll('[data-m^="plb"]'), { gap: 160, ms: 200 }); q.appear(svg.querySelectorAll('[data-o^="t"]'), { ms: 220 }); void un; return q; }; }
    // the parts are counted, one at a time
    const counting = P => (q, svg) => { P.p.forEach((_, i) => { const e = svg.querySelector(`[data-o="p${i}"] [data-m^="plb"]`); if (e) q.appear(e, { ms: P.p.length > 6 ? 230 : 380 }); }); q.appear(svg.querySelectorAll('[data-o^="t"]'), { ms: 220 }); };
    const coloring = (P, f, t) => (q, svg) => { for (let i = f; i < t; i++) { const e = svg.querySelector(`[data-o="p${i}"] path`); if (e) q.to(e, [{ fill: '#ffffff' }, { fill: e.getAttribute('fill') }], { ms: t - f > 6 ? 260 : 450 }); } q.appear(svg.querySelectorAll('[data-o^="t"],[data-m^="plb"]'), { ms: 220 }); };
    const cutting = (q, svg) => { q.draw(svg.querySelectorAll('[data-l]'), { ms: 800, gap: 850 }); q.appear(svg.querySelectorAll('[data-o^="t"]'), { ms: 220 }); };
    const kindOf = (Q, sh, M) => { if (sh && sh.n === 'hexagon') return 'hexagon'; const t = Q.replace(/circle (yes|no|equal|true|it|2 answers|one|the word|all|the|who|a or b|which|left|or)\b/g, ' $1').replace(/\bcircle\b(?=[.:])/g, ''); if (/\b(circle|orange|pizza|cake|ball|cookie|pie)\b/.test(t)) return 'circle'; if (/triangle/.test(t) && !/triangles/.test(t)) return 'triangle'; if (/square|sandwich/.test(t)) return 'square'; if (/\b(bar|rectangle|chocolate|book|bread|strip)\b/.test(t)) return 'bar'; if (M && M.sq) return 'square'; const n = sh && sh.n; return ['circle', 'square', 'triangle'].includes(n) ? n : 'bar'; };
    const NOTEQ = /not (all )?(equal|the same size)|un ?equal|different sizes?|is bigger|not the same/;
    /* ---- equal parts ---- */
    // the claim: how many parts, are they equal, how much is shaded
    function claim(I, sh, M) {
      const Q = I.low, A = SM.lower(I.exact ? I.answer : I.answer + ' ; ' + I.how.join(' ; ') + ' ; ' + I.tp), eqQ = /are (the|all the) (2 |4 |3 )?parts|equal or (not equal|unequal)|equal ?not ?equal|equal unequal/.test(Q), frQ = Q.match(new RegExp(`(?:is|does|this is|shows?|shades?|shaded|colou?r(?:s|ed)?|split|cut (?:in|into)|it).{0,40}?\\b(?:(1|one|2|two|3|three|a|the bigger) )?(${DRE})\\b`));
      if (!eqQ && !/yes ?no|true ?false|^(is|does|are)\b|right\?/.test(Q) || !eqQ && !frQ || /unit fraction|circle (the|all)|how (much|many)|less than|greater|1 whole|same amount|arrow|number line|÷|interval/.test(Q)) return null;
      const w0 = yn(I), eqA = /^\W*equal\b/.test(A) || !I.exact && /circle equal/.test(A), unA = NOTEQ.test(A), truth = w0 != null ? w0 : eqA ? true : unA ? false : null; if (truth == null) return null;
      let n = M ? M.n : 0; const nA = +(A.match(/(\d) (?:equal )?(?:parts|triangles|squares|pieces)/) || [])[1] || 0, d = frQ ? dOf(frQ[2]) : 0, up = frQ ? { two: 2, three: 3 }[frQ[1]] || +frQ[1] || 1 : 1; const nQ = +(Q.match(/(\d) parts/) || [])[1] || 0; if (nA && !/not \d|needs/.test(A.slice(0, A.indexOf(nA)))) n = nA; if (!n || n < 2) n = nQ || nA || d || 2; if (nQ && nQ > 1) n = nQ; if (n > 8) return null;
      let k = M && M.on != null ? M.on : 0; const kA = +(A.match(/(\d) of (?:the )?\d|(\d) parts? (?:is|are) (?:shaded|colou?red)/) || []).slice(1).find(Boolean) || 0; if (kA) k = kA; if (/all \d parts/.test(Q)) k = n; const split = /split|cut (in|into)/.test(Q) && !/shaded|colou?red/.test(Q);
      const un = !truth && unA && (!d || n === d || /bigger|always/.test(Q)), K = kindOf(Q, sh, M), P = K === 'triangle' && !(n === 2 || n === 4 && !un) ? null : cut(K, n, un, { cy: 150 }), sq = SM.lower(I.text), res = eqQ && !/yes|true/.test(sq + A.slice(0, 6)) ? (truth ? 'equal' : /unequal/.test(sq) ? 'unequal' : 'not equal') : ynWord(I, truth), res2 = /circle 2 answers|then circle equal|circle equal or not equal/.test(Q) && !eqA && w0 != null && /equal ?not ?equal/.test(Q) ? (un ? 'not equal' : 'equal') : null;
      if (!P) return null; if (eqQ && !d && truth === un) return null; const big = P.p.length - 1, first = un ? (P.kind === 'circle' && n === 2 || P.grid ? 0 : P.kind === 'circle' ? 0 : big) : 0, last = un ? (P.kind === 'circle' && n === 2 ? 1 : P.grid ? 3 : P.kind === 'circle' ? 1 : 0) : 1;
      const num = i => String(i + 1), S = [{ say: `Count the parts: ${o(cntSay(n))}.`, D: pic(P, { lb: num }), mo: counting(P) }], bs = i => i === first ? 'big' : i === last ? 'small' : null, sm = { t: un ? 'not the same size' : 'the same size', tc: un ? 'o' : 'g' };
      S.push(un ? { say: `Put one part on the other. One is ${o('bigger')}.`, D: pic(P, { cc: i => i === first ? 'o' : i === last ? 'g' : 'w', lb: bs, fs: 24, ...sm }), mo: lay(P, 1) } : { say: `Put ${n > 2 ? 'the parts' : 'one part'} on the ${n > 2 ? 'first part' : 'other'}. They are ${g('the same')} size.`, D: pic(P, { ...sm }), mo: lay(P) });
      if (!d || eqQ && w0 == null) { S.push({ say: `The parts are ${a(un ? (/unequal/.test(sq) ? 'unequal' : 'not equal') : 'equal')}.${/^(equal|unequal|not equal)$/.test(res) ? '' : ` ${a(res)}.`}` + end(un ? 'Equal parts are all the same size.' : n === 2 ? 'Both parts are the same size.' : `All ${n} parts are the same size.`, un ? 'The parts are <b>not</b> equal.' : `<b>${n}</b> equal parts.`), D: pic(P, un ? { cc: i => i === first ? 'o' : i === last ? 'g' : 'w', t: 'not equal' } : { cc: () => 'b', t: `${n} equal parts` }) }); return plan('equal parts', EQt('The parts', un ? (/unequal/.test(sq) ? 'unequal' : 'not equal') : 'equal'), S); }
      const one1 = `1 ${DW[d]}`, need = up > 1 ? fw(up, d) : one1, ok = un ? false : split || !k ? n === d : k * d === up * n; if (ok !== truth) return null; if (!un && !split && !k) return null;
      if (un) S.push({ say: `${cap1(dws(d, 2))} must be ${dws(d, 2) === 'halves' ? '2' : d} equal parts. ${/right/.test(Q) && I.claim ? `${I.claim.who} is wrong: ` : 'So: '}${a(res)}.${res2 ? ` ${a(res2)}.` : ''}`.replace('So: ', '') + end('The parts are not the same size.', `Not equal: not ${dws(d, 2)}.`), D: pic(P, { cc: i => i === first ? 'o' : i === last ? 'g' : 'w', t: 'not equal' }) });
      else if (split || n !== d && !ok && k <= 1) S.push({ say: `${n} equal parts ${n === d ? 'are' : 'are not'} ${dws(d, 2)}${n === d ? '' : `. ${cap1(dws(d, 2))} are ${d} equal parts`}. ${a(res)}.${res2 ? ` ${a(res2)}.` : ''}` + end(`${cap1(dws(d, 2))} are ${d} equal parts.`, `<b>${n}</b> equal parts: ${DW[n] ? dws(n, 2) : n + ' parts'}.`), D: pic(P, { cc: () => 'b', on: split ? 0 : k, t: `${n} equal parts` }) });
      else { const e = k * d === up * n && n !== d; S.push({ say: `Count the parts with color: ${o(k)} of ${y(n)}.`, D: pic(P, { on: k, t: `${k} of ${n}`, tc: 'o' }), mo: coloring(P, 0, k) }, { say: `${k} of ${n} equal parts is ${k === n ? '1 whole' : e ? `the same as ${need}` : fw(k, n)}${ok ? '' : `, not ${need}`}. ${a(res)}.${res2 ? ` ${a(res2)}.` : ''}` + end(e ? `${k} parts have color and ${n - k} do not. It is the same.` : `${cap1(need)} is ${up} of ${d} equal parts.`, `<b>${k}</b> of <b>${n}</b> parts.`), D: pic(P, { on: k, t: k === n ? '1 whole' : fw(k, n) }) }); }
      return plan(split ? 'cut in equal parts?' : 'fraction yes or no', EQt(up > 1 || !split ? cap1(need) + '?' : cap1(dws(d, 2)) + '?', res), S);
    }
    function countP(I, sh, M) {
      const Q = I.low; if (/count the pieces in the square/.test(Q) && okA(I, 2) && M && M.sq) { const P = cut('square', 2, 0, { diag: 1 }), num = i => String(i + 1); return plan('count parts', EQt('Pieces', '2'), [{ say: 'Look at the square. A line goes from corner to corner.', D: pic(P) }, { say: `Touch and count each piece: ${o('1, 2')}.`, D: pic(P, { lb: num }), mo: counting(P) }, { say: `There are ${a('2 pieces')}.` + end('The last number tells how many.', '<b>2</b> pieces make the square.'), D: pic(P, { lb: num, cc: i => i ? 'g' : 'o' }) }]); } if (!/how many (equal )?parts|how many equal|count the (equal )?(parts|fourths|thirds|halves)|how many (fourths|thirds|halves) are shaded|count the shaded/.test(Q) || /make 1 whole|write each part|circle equal/.test(Q)) return null; const shd = /shaded/.test(Q); let n = M && M.n > 1 ? M.n : 0; if (!n || !shd && !okA(I, n)) { const t = I.ans[0] || SS.okA && +((lastHow(I).match(/\d/) || [])[0]); n = t || n; } const k = M ? M.on : 0; if (!n || n < 2 || n > 12 || shd && (!k || !okA(I, k)) || !shd && !okA(I, n)) return null;
      const P = cut(kindOf(Q, sh, M), n), num = i => String(i + 1), fr = /fourths|thirds|halves/.test(Q);
      if (shd) return plan('count shaded', EQt('Shaded', fr ? fw(k, n) : String(k)), [{ say: `Count all the equal parts: ${y(cntSay(n))}. They are ${dws(n, 2)}.`, D: pic(P, { on: k, lb: num }), mo: counting(P) }, { say: `Now count the parts with color: ${o(cntSay(k))}.`, D: pic(P, { on: k, lb: i => i < k ? num(i) : null }), mo: counting(P) }, { say: `${a(fw(k, n))} ${k === 1 ? 'is' : 'are'} shaded.` + end('We count only the parts with color.', `<b>${fw(k, n)}</b>.`), D: pic(P, { on: k, t: fw(k, n) }) }]);
      return plan('count parts', EQt('Parts', String(n)), [{ say: `Look at the whole. The lines make parts.`, D: pic(P) }, { say: `${n === 2 ? 'Put one part on the other' : 'Put the parts on the first part'}. They are ${g('the same')} size.`, D: pic(P, { t: 'equal parts', tc: 'g' }), mo: lay(P) }, { say: `Touch and count: ${o(cntSay(n))}.`, D: pic(P, { lb: num }), mo: counting(P) }, { say: `There are ${a(`${n} equal parts`)}.` + end(`The last number tells how many.`, `<b>${n}</b> equal parts.`), D: pic(P, { lb: num, cc: () => 'b', t: `${n} equal parts` }) }]);
    }
    /* ---- fractions: name it, color it, cut it, make 1 whole ---- */
    function nameF(I, sh, M) {
      const Q = I.low; if (!/(write|what|which|complete).{0,24}fraction|how much is shaded|what part is shaded|equal parts.{0,24}shaded|out of|each part|of the area|half or a third|halves, thirds or fourths|groups of|has.* shaded|circle the words/.test(Q) || /color|unit fraction\?|unit fractions|number line|arrow|interval|not shaded|1 whole|÷|circle (all|the shapes)|which (shape|circle)|who is|write each/.test(Q)) return null;
      const tq = Q.match(/(\d+) equal parts\W.*?(\d+) (?:parts? (?:is|are) )?shaded|(\d+) of (\d+) equal/); let n = tq && tq[1] ? +tq[1] : tq && tq[4] ? +tq[4] : M ? M.n : 0, k = tq && tq[2] ? +tq[2] : tq && tq[3] ? +tq[3] : M ? M.on : 0; const each = /each part/.test(Q), circ = /circled/.test(Q);
      if (!M && !tq) { const m = SM.lower(I.answer + ' ' + I.how.join(' ')).match(new RegExp(`(\\d) equal parts.{0,40}?(\\d) parts?|(\\d)/(\\d+)|\\b(1|one|2|two|3|three) (${DRE})`)); if (!m) return null; n = +m[1] || +m[4] || dOf(m[6]); k = +m[2] || +m[3] || { one: 1, two: 2, three: 3 }[m[5]] || +m[5] || 0; }
      const ex = I.exact && SM.lower(I.answer).match(new RegExp(`(\\d)/(\\d+)`)); if (ex && M && !okF(I, k, n)) return null; if (each) k = 1; const word = /halves, thirds|half or a third/.test(Q); if (!n || n < 2 || n > 12 || !k && !word) return null; if (word ? !new RegExp(`\\b${dws(n, 2)}\\b|\\b${DW[n]}\\b`).test(SM.lower(I.answer + ' ' + lastHow(I))) : !okF(I, k, n) && !(/groups of 1\//.test(Q) && okA(I, k))) return null;
      const P = cut(kindOf(Q, sh, M), n), num = i => String(i + 1), wd = circ ? 'circled' : 'shaded', whole = k === n, shp = /pentagon|each shape/.test(Q); if (shp) return null;
      if (word) return plan('name the parts', EQt('The parts', dws(n, 2)), [{ say: `Count the parts: ${o(cntSay(n))}.`, D: pic(P, { lb: num, on: k }), mo: counting(P) }, { say: `${n === 2 ? 'Put one part on the other' : 'Put the parts on the first part'}. They are ${g('the same')} size.`, D: pic(P, { on: k, t: 'equal parts', tc: 'g' }), mo: lay(P) }, { say: `${n} equal parts are ${a(dws(n, 2))}.` + end(`2 parts: halves. 3 parts: thirds. 4 parts: fourths.`, `<b>${n}</b> equal parts: ${dws(n, 2)}.`), D: pic(P, { on: k, t: dws(n, 2) }) }]);
      const grp = /groups of/.test(Q), asW = !/\d\/\d|write/.test(SM.lower(I.answer) + Q), val = whole && asW ? '1 whole' : asW && DW[n] ? fw(k, n) : `${k}/${n}`;
      return plan('name the fraction', EQt(grp ? `Groups of 1 ${DW[n]}` : cap1(each ? 'each part' : wd), grp ? String(k) : val), [{ say: `Count all the equal parts: ${y(cntSay(n))}. The bottom number is ${y(n)}.`, D: pic(P, { on: each ? 0 : k, lb: num }), mo: counting(P) }, { say: each ? `Look at 1 part. The top number is ${o(1)}.` : grp ? `Each part is 1 ${DW[n]}. Count them: ${o(cntSay(k))}.` : `Count the ${wd} parts: ${o(cntSay(k))}. The top number is ${o(k)}.`, D: pic(P, { on: k, lb: i => i < k ? (grp ? `1/${n}` : num(i)) : null }), mo: each ? coloring(P, 0, 1) : counting(P) }, { say: grp ? `${FR(k, n, 'y')} is ${a(k)} groups of ${FR(1, n, 'o')}.` + end('The top number counts the parts.', `<b>${k}</b> groups of 1 ${DW[n]}.`) : `${each ? 'Each part is' : `${k} of ${n} is`} ${asW && DW[n] ? a(whole ? '1 whole' : fw(k, n)) : FR(k, n, 'a')}.${whole && !asW ? ' It is 1 whole.' : ''}` + end(`${n} equal parts in all. ${each ? 'We look at 1.' : `${k} ${k === 1 ? 'is' : 'are'} ${wd}.`}`, whole ? `All <b>${n}</b> parts: 1 whole.` : DW[n] ? `<b>${k}</b> out of ${n}: ${fw(k, n)}.` : `<b>${k}</b> out of ${n}.`), D: pic(P, { on: k, t: [{ x: 320, y: P.kind === 'triangle' ? 318 : 306, t: grp ? `${k}/${n}` : val, c: 'a', fs: 27 }] }) }]);
    }
    // cut into n equal parts by folding, then color k
    function makeF(I, sh, M) {
      const Q = I.low, cutQ = /draw .*lines?|split|show a (half|fourth)|cut the square 2/.test(Q), colQ = /\b(color|shade)\b/.test(Q); if (!cutQ && !colQ || /÷|number line|not equal|unequal|says|more parts|1 whole|who|other half|yes|equal shares?|line of symmetry|(?<!shade \d\/\d of )each shape|half circle|dashed|share|how many|fraction of the area|blue|triangles?\.|^circle|^is /.test(Q)) return null;
      const m = Q.match(new RegExp(`(?:(1|one|a|an|2|two|3|three) )?(${DRE})\\b`)), fq = Q.match(/(\d)\/(\d+)/), nq = Q.match(/into (\d) equal|make (\d) equal/); let n = nq ? +(nq[1] || nq[2]) : fq ? +fq[2] : m ? dOf(m[2]) : 0, k = colQ ? fq ? +fq[1] : /shade 1 part/.test(Q) ? 1 : m ? { two: 2, three: 3 }[m[1]] || +m[1] || 1 : 0 : 0; if (!n || n < 2 || n > 12) return null; if (M && M.n > 1 && M.n !== n && !cutQ) return null;
      const L = SM.lower(I.answer + (I.exact ? '' : ' ' + I.how.join(' '))); if (NOTEQ.test(L)) return null; let K = kindOf(Q, sh, M); if (K === 'triangle' && ![2, 4].includes(n)) return null; if (cutQ && n === 2 && /top dip/.test(L)) K = 'heart'; else if (cutQ && n === 2 && sh && sh.n === 'pentagon' && /top corner/.test(L)) K = 'pentagon'; const P = cut(K, n, 0, { diag: K === 'bar' && /2 triangles/.test(L) }), wr = /write the fraction/.test(Q), ways = (Q.match(/(\d) different ways/) || [])[1];
      if (ways) { const sq = (cx, f) => { const s = 150, x = cx - s / 2, yy = 75; return f(x, yy, s); }, W2 = { 2: [[(x, y0, s) => [RC(x, y0, s / 2, s), RC(x + s / 2, y0, s / 2, s)], 'Up and down'], [(x, y0, s) => [RC(x, y0, s, s / 2), RC(x, y0 + s / 2, s, s / 2)], 'Across'], [(x, y0, s) => [[[x, y0], [x + s, y0], [x, y0 + s]], [[x + s, y0], [x + s, y0 + s], [x, y0 + s]]], 'Corner to corner']], 4: [[(x, y0, s) => [RC(x, y0, s / 2, s / 2), RC(x + s / 2, y0, s / 2, s / 2), RC(x, y0 + s / 2, s / 2, s / 2), RC(x + s / 2, y0 + s / 2, s / 2, s / 2)], '4 squares'], [(x, y0, s) => { const c = [x + s / 2, y0 + s / 2], q = [[x, y0], [x + s, y0], [x + s, y0 + s], [x, y0 + s]]; return q.map((p, i) => [p, q[(i + 1) % 4], c]); }, '4 triangles']] }[n]; if (!W2 || +ways > W2.length) return null; const U = W2.slice(0, +ways), cx = i => 320 + (i - (U.length - 1) / 2) * 205, Dw = (t, c) => ({ poly: U.slice(0, t).flatMap((u, i) => sq(cx(i), u[0]).map((p, j) => ({ id: i + 'x' + j, pts: p, c: j ? 'w' : 'o', sw: 6 }))), txt: U.slice(0, t).map((u, i) => ({ id: i, x: cx(i), y: 262, t: c ? `1 ${DW[n]}` : u[1], c: c ? 'a' : 'w', fs: 22 })) });
        return plan('different ways', EQt(`1 ${DW[n]}`, `${ways} ways`), U.map((u, i) => ({ say: `Way ${i + 1}: ${(i % 2 ? g : o)(u[1].toLowerCase())}. ${n} equal parts. Color 1.`, D: Dw(i + 1) })).concat([{ say: `${a(`${ways} ways`)}. Each one shows 1 ${DW[n]}.` + end(`Each square has ${n} equal parts and 1 has color.`, `1 of <b>${n}</b> equal parts each time.`), D: Dw(9, 1) }])); }
      const sg = []; const c = [320, 160], b = P.all, vx = K === 'triangle' ? 280 : null, add = (id, p, q) => sg.push({ id, a: p, b: q, s: '#c02626', w: 7 }), B4 = Math.min(...b.map(p => p[1])), B5 = Math.max(...b.map(p => p[1])), xs = Math.min(...b.map(p => p[0])), xe = Math.max(...b.map(p => p[0]));
      if (K === 'triangle' && n === 4) { const q = P.p[2]; add(0, q[0], q[1]); add(1, q[1], q[2]); add(2, q[2], q[0]); } else if (K === 'circle' && n !== 2 && n !== 4) P.p.forEach((p, i) => add(i, c, p[1])); else if (n === 2 || (n === 4 && K !== 'bar')) { add(0, [320, P.ft || B4], [320, P.fb || vx || B5]); if (n === 4) add(1, [xs, 160], [xe, 160]); } else upto(n - 1).forEach(i => { const x = P.p[i][0][0]; add(i, [x, B4], [x, B5]); });
      const lines = sg.length, whl = { poly: [{ id: 'all', pts: b, c: 'b', sw: 7 }] }, th = K === 'bar' ? 'bar' : K, half2 = n === 2 || n === 4 && K !== 'triangle', st = [];
      if (cutQ) { st.push({ say: `We want ${y(`${n} equal parts`)}: ${dws(n, 2)}.`, D: whl }); if (half2) { st.push({ say: `Fold it in half. The 2 sides match. Draw a line on the fold.`, D: { ...whl, seg: [n === 4 && K === 'bar' ? sg[1] : sg[0]] }, mo: (q, svg) => { const H = cut(K, 2); flapMo(q, svg, H.p[1], [320, 160], 90, true); cutting(q, svg); } }); if (n === 4) st.push({ say: `Fold in half again. ${K === 'bar' ? 'Draw 2 more lines' : 'Draw a line across'}. Now there are ${o('4 parts')}.`, D: { ...whl, seg: sg }, mo: (q, svg) => q.draw(svg.querySelectorAll(K === 'bar' ? '[data-o="l1"],[data-o="l3"]' : '[data-o="l1"]'), { ms: 800, gap: 850 }) }); } else st.push({ say: `Draw ${o(pl(lines, 'line'))}. Leave the same space each time.`, D: { ...whl, seg: sg }, mo: cutting }); }
      else st.push({ say: `Count the equal parts: ${y(cntSay(n))}. They are ${dws(n, 2)}.`, D: pic(P, { lb: i => String(i + 1) }), mo: counting(P) });
      if (!k) { if (st.length < 3) st.push({ say: `${n === 2 ? 'Put one part on the other' : 'Put the parts on the first part'}. They are ${g('the same')} size.`, D: pic(P, { t: 'the same size', tc: 'g' }), mo: lay(P) }); st.push({ say: `${a(`${n} equal parts`)}: ${dws(n, 2)}.` + end('All the parts are the same size.', `<b>${n}</b> equal parts: ${dws(n, 2)}.`), D: pic(P, { cc: () => 'b', lb: () => DW[n] ? `1/${n}` : null, t: dws(n, 2) }) }); return plan('cut in equal parts', EQt('Cut it', dws(n, 2)), st); }
      st.push({ say: `Color ${o(pl(k, 'part'))}. ${k === 1 ? 'It can be any 1 part.' : 'They can be any parts.'}`, D: pic(P, { on: k }), mo: coloring(P, 0, k) }, { say: `${k} of ${n} equal parts has color: ${wr || fq ? FR(k, n, 'a') : a(fw(k, n))}.`.replace('has color', k === 1 ? 'has color' : 'have color') + end(`${cap1(dws(n, 2))} are ${n} equal parts of the whole.`, `<b>${k}</b> of <b>${n}</b> equal parts.`), D: pic(P, { on: k, t: [{ x: 320, y: P.kind === 'triangle' ? 318 : 306, t: wr || fq ? `${k}/${n}` : fw(k, n), c: 'a', fs: 27 }] }) });
      void th; return plan('color a fraction', EQt('Color', fw(k, n)), st);
    }
    // 1 whole: all the parts; how many more; how much is left
    function wholeF(I, sh, M) {
      const Q = I.low; if (!/1 whole|not shaded|left\?|have no|\+ = 1\b/.test(Q) || /÷|circle all|share|complete to make/.test(Q)) return null; const n = M && M.n > 1 ? M.n : dOf((Q.match(new RegExp(DRE)) || [])[0]), k = M && M.on || 0; if (!n || n > 12) return null; const P = cut(kindOf(Q, sh, M), n), num = i => String(i + 1), F = v => /\d\/\d/.test(Q + I.answer) ? [FR(v, n, 'a'), `${v}/${n}`] : [a(fw(v, n)), fw(v, n)];
      if (/more|not shaded|left|have no|\+ = 1/.test(Q)) { let s = k; const m = Q.match(/(\d+)\/(\d+) (?:\+|is)|(\d) (?:half|thirds?|fourths?)/); if (m) s = +(m[1] || m[3]); if (!s || s >= n) return null; const r = n - s; if (!okA(I, r) && !okF(I, r, n)) return null; const more = /more|\+ = 1/.test(Q);
        return plan('make 1 whole', EQt(more ? 'More' : 'Left', F(r)[1]), [{ say: `Count all the equal parts: ${y(cntSay(n))}. 1 whole is ${n} of ${n}.`, D: pic(P, { on: s, lb: num }), mo: counting(P) }, { say: `${o(fw(s, n))} ${s === 1 ? 'has' : 'have'} color.`, D: pic(P, { on: s, lb: i => i < s ? num(i) : null }), mo: counting(P) }, { say: `Count the ${more ? 'parts we still need' : 'other parts'}: ${g(cntSay(r))}.`, D: pic(P, { on: s, cc: () => more ? 'g' : 'w', lb: i => i >= s ? String(i - s + 1) : null }), mo: (q, svg) => { if (more) coloring(P, s, n)(q, svg); else counting(P)(q, svg); } }, { say: `${more ? `Shade ${F(r)[0]} more.` : `${F(r)[0]} ${r === 1 ? 'is' : 'are'} ${/left/.test(Q) ? 'left' : /have no/.test(Q) ? 'with no color' : 'not shaded'}.`}` + end(`${s} + ${r} = ${n}. ${n} of ${n} is 1 whole.`, `${fw(s, n)} and <b>${r}</b> more: 1 whole.`), D: pic(P, { on: s, cc: () => more ? 'g' : 'w', t: `${s} + ${r} = ${n}` }) }]); }
      const w = yn(I); if (/less than/.test(Q)) { if (w !== false && !/explain why/.test(Q)) return null; return plan('all the parts', EQt(`${n}/${n}`, '1 whole'), [{ say: `The whole has ${y(`${n} equal parts`)}.`, D: pic(P, { lb: num }), mo: counting(P) }, { say: `Color ${o(fw(n, n))}. Every part has color.`, D: pic(P, { on: n }), mo: coloring(P, 0, n) }, { say: `${cap1(fw(n, n))} is ${a('1 whole')}. It is not less.${w === false ? ` ${a('No')}.` : ''}` + end('No part is left over.', `<b>${n}</b> of <b>${n}</b> is 1 whole.`), D: pic(P, { on: n, t: `${fw(n, n)} = 1 whole` }) }]); }
      if (!okA(I, n) && !okF(I, n, n)) return null; const each = /write each part/.test(Q), fr = /\d\/\d/.test(I.answer) && !each; return plan('all the parts', EQt('1 whole', fr ? `${n}/${n}` : each ? `${n} parts` : fw(n, n)), [{ say: 'Here is 1 whole.', D: { poly: [{ id: 'all', pts: P.all, c: 'b', sw: 7 }] } }, { say: `It has equal parts. Count them: ${o(cntSay(n))}.`, D: pic(P, { on: n, lb: num }), mo: (q, svg) => { q.fade(svg.querySelectorAll('[data-o^="p"]'), { gap: 0 }); counting(P)(q, svg); } }, { say: `${fr ? FR(n, n, 'a') : a(each ? `${n} equal parts` : fw(n, n))} = 1 whole.${each ? ` Each part is ${FR(1, n, 'a')}.` : ''}` + end(`All ${n} parts make the whole.`, `<b>${n}</b> ${DW[n] ? dws(n, n) : 'parts'} make 1 whole.`), D: pic(P, { on: n, lb: () => `1/${n}`, fs: n > 8 ? 20 : 28, t: `${fw(n, n)} = 1 whole` }) }]);
    }
    // cards with fractions: circle the unit fractions, circle the ones that are 1 whole
    function cards(I) {
      const Q = I.low; if (!/circle (the|all the) (non-)?unit fraction|circle all the ones that are 1 whole|which is a unit fraction|is it a unit fraction|is a unit fraction\b/.test(Q)) return null; const wh = /1 whole/.test(Q), non = /non-unit/.test(Q), A = SM.lower(I.answer); let T = [];
      const W1 = new RegExp(`(\\d) ?(${DRE})`, 'g'); [...Q.matchAll(W1)].forEach(m => T.push([+m[1], dOf(m[2]), `${m[1]} ${m[2]}`])); if (!T.length) [...Q.matchAll(/(\d+)\/(\d+)/g)].forEach(m => T.push([+m[1], +m[2], `${m[1]}/${m[2]}`])); if (!T.length) { const z = (Q.match(/\. ?(\d{4,14})\b/) || [])[1]; const af = [...A.matchAll(/(\d+)\/(\d+)/g)].map(m => [+m[1], +m[2]]); if (!z) return null; let i = 0; while (i < z.length) { const hit = af.find(([p, q]) => z.startsWith(`${p}${q}`, i)), s = hit ? `${hit[0]}${hit[1]}`.length : z.length - i >= 3 && z.slice(i + 1, i + 3) === '10' ? 3 : 2; const p = z[i], q = z.slice(i + 1, i + s); if (!q || +p > +q) return null; T.push([+p, +q, `${+p}/${+q}`]); i += s; } }
      const w = yn(I), one1 = /is it a unit|is a unit fraction\b/.test(Q) && w != null && !/^circle/.test(Q) && !/which is/.test(Q); T = T.slice(0, 6); if (one1) T = T.slice(0, 1); if (!T.length || T.some(t => !t[1])) return null; const ok = t => wh ? t[0] === t[1] : non ? t[0] > 1 : t[0] === 1, hit = T.filter(ok);
      if (!one1) { if (!hit.length || T.length < 2) return null; const af = [...A.matchAll(/(\d+)\/(\d+)/g)].map(m => `${m[1]}/${m[2]}`); if (af.length && (af.length !== hit.length || !hit.every(t => af.includes(`${t[0]}/${t[1]}`)))) return null; if (!af.length && I.exact && !hit.every(t => A.includes(t[2]))) return null; } else if (ok(T[0]) !== w) return null;
      const k = T.length, per = k > 3 ? Math.ceil(k / 2) : k, wd = 580 / per, at = i => { const r = Math.floor(i / per), inR = r ? k - per : per; return [320 + (i % per - (inR - 1) / 2) * wd, k > 3 ? 85 + r * 150 : 150]; }, bw = Math.min(wd - 16, 180), bar = (t, i, s) => { const [x, yy] = at(i); return upto(t[1]).map(j => ({ id: `${i}b${j}`, pts: RC(x - bw / 2 + (j - 1) * bw / t[1], yy - 44, bw / t[1], 40), c: s && j <= t[0] ? 'o' : 'w', sw: 3 })); }, lab = c => T.map((t, i) => ({ id: 'c' + i, x: at(i)[0], y: at(i)[1] + 34, t: /hal|third|fourth|quarter/.test(t[2]) ? t[2] : `${t[0]}/${t[1]}`, c: c(t), fs: 26 }));
      const ring = T.map((t, i) => ok(t) ? { id: 'r' + i, pts: RC(at(i)[0] - bw / 2 - 10, at(i)[1] - 58, bw + 20, 128), nf: true, c: 'w', s: C3.a[1], sw: 7, dr: 1 } : null).filter(Boolean), Ds = (s, c, r) => ({ poly: T.flatMap((t, i) => bar(t, i, s)).concat(r ? ring : []), txt: lab(c) }), nm = hit.map(t => t[2]).join(', ');
      const rule = wh ? `1 whole: the top and bottom numbers are ${y('the same')}.` : `A unit fraction has ${y('1')} on top. It is 1 equal part.`;
      return plan('fraction cards', EQt(one1 ? 'Unit fraction?' : 'Circle', one1 ? ynWord(I, w) : nm), [{ say: rule.replace('1 whole: the top and bottom numbers are', '1 whole is all the parts. The two numbers are'), D: Ds(0, () => 'w') }, { say: `Color the bars. ${wh ? 'Is the bar full?' : 'How many parts have color?'}`, D: Ds(1, () => 'w'), mo: (q, svg) => q.appear(svg.querySelectorAll('path[fill="' + C3.o[0] + '"]'), { gap: 140, ms: 250 }) }, { say: one1 ? `${pl(T[0][0], 'part')} ${T[0][0] === 1 ? 'has' : 'have'} color. ${w ? '1 is on top' : `${T[0][0]} is on top, not 1`}. ${a(ynWord(I, w))}.` + end('Unit means 1 part.', 'A unit fraction has <b>1</b> on top.') : `Circle ${hit.map(t => /\//.test(t[2]) ? FR(t[0], t[1], 'a') : a(t[2])).join(' ')}.` + end(wh ? 'These bars are full.' : non ? 'They have more than 1 part.' : 'They have only 1 part.', wh ? 'All the parts make <b>1 whole</b>.' : non ? 'A non-unit fraction: <b>more than 1</b> part.' : 'A unit fraction has <b>1</b> on top.'), D: Ds(1, t => ok(t) ? 'a' : 'w', !one1 || w) }]);
    }
    // the shapes with equal parts: each one is checked (the slide's other shapes have parts that are not equal)
    function pickEq(I, sh, M) {
      const Q = I.low; if (!/(circle|which).{0,40}(with|have|has) (\d )?equal parts|shows? a half|cut in half|cut into halves/.test(Q) || !/^circle|^which|circle the/.test(Q)) return null; if (/how many|\d shapes have/.test(Q)) return null; if (/half|halves/.test(Q) && !/equal|same size/.test(SM.lower(I.answer + ' ' + I.how.join(' ')))) return null; const W = lettersOf(I) || (I.exact && /\b[A-D]\b/.test(I.answer) ? [...new Set([...I.answer.matchAll(/\b[A-D]\b/g)].map(z => LET.indexOf(z[0])))].sort() : null) || (() => { const m = lastHow(I).match(/\b([A-D])\b/); return m ? [LET.indexOf(m[1])] : null; })(); let k = nLet(I); if (!W || !W.length || k < 2 || k > 4 || W.some(i => i >= k) || W.length === k) return null;
      const n = +(Q.match(/(\d) equal/) || [])[1] || (/hal/.test(Q) ? 2 : M && M.n > 1 ? M.n : 2), K = kindOf(Q, sh, M), KS = K === 'bar' ? 'square' : K, cw = 620 / k, Ps = upto(k).map(i => cut(KS, n, !W.includes(i - 1), { cx: 320 + (i - 1 - (k - 1) / 2) * cw, cy: 150, k: k > 3 ? 0.55 : k > 2 ? 0.72 : 0.9 })), Dk = f => ({ poly: Ps.flatMap((P, i) => pic(P, { pre: i + 'x', cc: f.cc && (j => f.cc(i, j)) }).poly).concat((f.r || []).map(i => { const xs = Ps[i].all.map(p => p[0]), ys = Ps[i].all.map(p => p[1]); return { id: 'r' + i, pts: RC(Math.min(...xs) - 12, Math.min(...ys) - 12, Math.max(...xs) - Math.min(...xs) + 24, Math.max(...ys) - Math.min(...ys) + 24), nf: true, c: 'w', s: C3.a[1], sw: 8, dr: 1 }; })), txt: Ps.map((P, i) => ({ id: 'L' + i, x: cen(P.all)[0], y: Math.min(...P.all.map(p => p[1])) - 36, t: LET[i], bare: true, fs: 34 })).concat(f.t ? Ps.map((P, i) => ({ id: 'e' + i, x: cen(P.all)[0], y: 300, t: W.includes(i) ? 'equal' : 'not equal', c: W.includes(i) ? 'g' : 'o', fs: 24 })) : []) });
      const nm = and(W.map(i => LET[i]));
      return plan('which has equal parts', EQt('Circle', nm), [{ say: `Equal parts are ${y('the same')} size. Check each shape.`, D: Dk({}) }, { say: 'Put one part on the other in each shape. Do they match?', D: Dk({ t: 1, cc: (i, j) => W.includes(i) ? 'w' : j === 0 ? 'o' : 'w' }), mo: (q, svg) => { Ps.forEach((P, i) => { if (n === 2 && P.fx != null) flapMo(q, svg, P.p[1], [P.fx, 150], 90, true); else lay(P)({ to: (...z) => q.to(...z), appear: () => q }, svg); q.appear(svg.querySelector(`[data-o="te${i}"]`), { ms: 240 }); }); } }, { say: `Circle ${a(nm)}.` + end(`${W.length > 1 ? 'Their parts are' : 'Its parts are'} all the same size.`, `<b>${nm}</b>: equal parts.`), D: Dk({ t: 1, r: W, cc: (i, j) => W.includes(i) ? 'b' : j === 0 ? 'o' : 'w' }) }]);
    }
    /* ---- the number line under the bar ---- */
    const LX = 50, LW = 540, at = (k, n) => LX + LW * k / n;
    const nline = (n, x) => { x = x || {}; const ly = x.y || 235, id = x.id || 'n', big = x.lab || (() => null), s = [{ id: id + 'b', a: [LX, ly], b: [LX + LW, ly], s: INK, w: 6 }], t = []; for (let i = 0; i <= n; i++) { s.push({ id: id + 'k' + i, a: [at(i, n), ly - 15], b: [at(i, n), ly + 15], s: i % n ? '#5b6876' : INK, w: i % n ? 5 : 7 }); const l = i === 0 ? (x.lo != null ? x.lo : '0') : i === n ? (x.hi != null ? x.hi : '1') : big(i); if (l != null) t.push({ id: id + 't' + i, x: at(i, n), y: ly + 48, t: String(l), c: x.lc ? x.lc(i) : 'w', bare: !(x.lc && x.lc(i) !== 'w'), fs: n > 9 ? 24 : 28 }); } return { seg: s, txt: t }; };
    const arcs = (n, k, f, ly, c) => upto(k).filter(i => i > (f || 0)).map(i => { const p = at(i - 1, n), q = at(i, n), h = Math.min(56, (q - p) * 0.6); return { id: 'arc' + i, pts: upto(21).map(j => { const u = (j - 1) / 20; return [p + (q - p) * u, (ly || 235) - 14 - 4 * h * u * (1 - u)]; }), line: true, nf: true, c: 'w', s: C3[c || 'o'][1], sw: 6, dr: 1 }; });
    const arrowAt = (k, n, ly) => ({ poly: [{ id: 'arw', pts: [[at(k, n), ly - 22], [at(k, n) - 13, ly - 50], [at(k, n) + 13, ly - 50]], c: 'o' }], seg: [{ id: 'arl', a: [at(k, n), ly - 105], b: [at(k, n), ly - 48], s: C3.o[1], w: 8 }] });
    function lineF(I, M) {
      const Q = I.low, A = SM.lower(I.answer), n0 = M ? M.n : 0;
      // the middle (or the end) of a whole number line
      let m = Q.match(/midpoint|half ?way/) && /midpoint|end point/.test(Q) || /end point/.test(Q) && / \+ .* =/.test(Q) ? [...I.text.replace(/(\d),(?=\d{3})/g, '$1').matchAll(/\d+/g)].map(z => +z[0]) : null;
      if (m) { const ea = /end point/.test(Q), v = ea ? Math.max(...m) : Math.max(...m.filter(z => z)), r = ea ? v * 2 : v / 2, N = z => z.toLocaleString('en-US'); let vv = v; if (!okA(I, ea ? v * 2 : v / 2)) { const s = String(v); vv = 0; if (!ea) { /* "01,000,halfway": 0 and 1,000 run together */ const t = I.text.match(/0(\d{1,3}(?:,\d{3})*),?half/); if (t) vv = +t[1].replace(/,/g, ''); } if (!vv) return null; void s; } const V = vv, R = ea ? V * 2 : V / 2; if (!okA(I, R)) return null; void r; const mid = ea ? V : R, hi = ea ? R : V, BR = RC(LX, 110, LW, 70), half = RC(320, 110, LW / 2, 70), Dm = (x, e) => D2({ poly: [{ id: 'all', pts: BR, c: 'b' }].concat(e || []) }, nline(2, { lab: () => ea ? N(mid) : x ? N(mid) : '?', hi: ea ? (x ? N(hi) : '?') : N(hi), lc: i => i === 1 ? (ea ? 'y' : x ? 'a' : 'w') : i === 2 && ea ? (x ? 'a' : 'w') : 'w' }));
        return plan(ea ? 'end point' : 'midpoint', EQt(ea ? 'End point' : 'Midpoint', N(R)), [{ say: ea ? `The midpoint is ${y(N(V))}. It is half of the way.` : `The line goes from ${y(0)} to ${y(N(V))}. The midpoint is in the middle.`, D: Dm(0) }, { say: ea ? 'Fold a paper as long as the line. The 2 halves are equal.' : 'Fold a paper as long as the line in half. The fold is the midpoint.', D: Dm(0, [{ id: 'h1', pts: RC(LX, 110, LW / 2, 70), c: 'o', lb: ea ? N(V) : 'half' }, { id: 'h2', pts: half, c: 'g', lb: ea ? '?' : 'half' }]), mo: (q, svg) => { flapMo(q, svg, half, [320, 145], 90, true); q.fade(svg.querySelectorAll('[data-o="ph1"],[data-o="ph2"]')); } }, { say: ea ? `Each half is the same: ${o(N(V))} + ${g(N(V))} = ${a(N(R))}.` + end('The midpoint is half of the way to the end.', `Double <b>${N(V)}</b> is <b>${N(R)}</b>.`) : `Share by 2: ${N(V)} ÷ 2 = ${a(N(R))}.` + end('The 2 halves are the same length.', `Half of ${N(V)} is <b>${N(R)}</b>.`), D: Dm(1, [{ id: 'h1', pts: RC(LX, 110, LW / 2, 70), c: 'o', lb: N(mid) }, { id: 'h2', pts: half, c: 'g', lb: N(mid) }]) }]); }
      if (!M || !(M.line || /arrow|interval|equal parts\. 01/.test(Q)) || n0 < 2 || n0 > 12) return null; let n = n0;
      // two lines: a fraction in line with another
      const EQ = Q.match(/find the (\w+) in line with (\d+)\/(\d+)/) || (Q.match(/is (\d+)\/(\d+) equivalent to (\d+)\/(\d+)/) || null), wq = EQ && /^is/.test(EQ[0]);
      if (EQ) { let p, q, r, s; if (wq) [p, q, r, s] = EQ.slice(1, 5).map(Number); else { p = +EQ[2]; q = +EQ[3]; s = dOf(EQ[1]); r = p * s / q; } if (!s || s > 12 || q > 12 || Math.abs(r - Math.round(r)) > 1e-9) return null; if (wq ? (p * s === r * q) !== yn(I) || p * s !== r * q : !okF(I, r, s)) return null; const T = (x, z) => { const u = nline(q, { id: 'u', y: 90, lab: i => i === p ? `${p}/${q}` : null, lc: i => i === p ? 'y' : 'w' }), v = nline(s, { id: 'v', y: 235, lab: i => x && i === r ? `${r}/${s}` : null, lc: i => x && i === r ? 'a' : 'w' }); const uu = { seg: u.seg, txt: u.txt.map(t => ({ ...t, y: t.y - 96 })) }; return D2(D2(uu, v), { seg: z ? [{ id: 'dn', a: [at(p, q), 92], b: [at(p, q), 232], s: '#c02626', dash: true, w: 6 }] : [], poly: x === 1 ? arcs(s, r, 0, 235, 'g') : [] }); };
        return plan('equal fractions', EQt(wq ? 'Equivalent?' : `${p}/${q}`, wq ? 'Yes' : `${r}/${s}`), [{ say: `Find ${FR(p, q, 'y')} on the top line. The top line has ${q} equal parts.`, D: T(0) }, { say: `Go straight down to the line with ${s} equal parts.`, D: T(0, 1) }, { say: `Count the parts from 0: ${g(cntSay(r))}.`, D: T(1, 1), mo: (q2, svg) => { q2.draw(svg.querySelectorAll('[data-o^="parc"] path'), { gap: 420, ms: 380 }); q2.appear(svg.querySelectorAll(`[data-o="tvt${r}"]`)); } }, { say: `${FR(p, q, 'y')} = ${FR(r, s, 'a')}.${wq ? ` ${a('Yes')}.` : ''}` + end('They are at the same place on the line.', `Same place: <b>equal</b> fractions.`), D: T(2, 1) }]); }
      const lo = (Q.match(/goes from (\d+) to (\d+)|between (\d+) and (\d+)/) || []).slice(1).filter(Boolean), L0 = lo[0] != null ? { lo: lo[0], hi: lo[1] } : {}, Bar = (on, c, lb) => ({ poly: cut('bar', n, 0, { cy: 110 }).p.map((_, i) => ({ id: i, pts: RC(at(i, n), 80, LW / n, 62), c: i < on ? c || 'o' : 'w', lb: lb ? lb(i) : null, fs: n > 8 ? 20 : 26 })) }), num = i => String(i + 1);
      if (/right\?/.test(Q) && yn(I) === false && /marks|interval/.test(Q)) { if (!okA(I, n)) return null; return plan('count the parts', EQt('Right?', 'No'), [{ say: 'Do not count the marks. Count the spaces between them.', D: nline(n, L0) }, { say: `Count each space: ${o(cntSay(n))}.`, D: D2(nline(n, L0), { poly: arcs(n, n), txt: upto(n).map(i => ({ id: 'z' + i, x: (at(i - 1, n) + at(i, n)) / 2, y: 135, t: String(i), c: 'o', fs: 24 })) }) }, { say: `There are ${y(n)} equal spaces. Each one is ${FR(1, n, 'g')}. ${a('No')}.` + end(`${n} spaces: ${dws(n, 2)}.`, `<b>${n}</b> equal spaces: ${dws(n, 2)}.`), D: D2(nline(n, L0), Bar(n, 'g', () => `1/${n}`)) }]); }
      if (/what (fraction )?is each interval|each interval worth|what fraction is each|over each interval/.test(Q)) { if (!okF(I, 1, n)) return null; return plan('each interval', EQt('Each interval', `1/${n}`), [{ say: `An interval is the space from one mark to the next.`, D: nline(n, L0) }, { say: `Count the equal intervals: ${o(cntSay(n))}. The bottom number is ${o(n)}.`, D: D2(nline(n, L0), { poly: arcs(n, n), txt: upto(n).map(i => ({ id: 'z' + i, x: (at(i - 1, n) + at(i, n)) / 2, y: 135, t: String(i), c: 'o', fs: 24 })) }), mo: (q, svg) => upto(n).forEach(i => { q.draw(svg.querySelector(`[data-o="parc${i}"] path`), { ms: 330 }); q.appear(svg.querySelector(`[data-o="tz${i}"]`), { ms: 160 }); }) }, { say: `Each interval is ${FR(1, n, 'a')}.` + end(`${n} equal parts make 1 whole.`, `<b>${n}</b> equal parts: each is 1 ${DW[n]}.`), D: D2(nline(n, L0), Bar(n, 'b', () => `1/${n}`)) }]); }
      if (/(\d) equal parts\. how many lines go inside|draw lines to split/.test(Q)) { if (!okA(I, n - 1)) return null; const m0 = nline(1, {}), ms = upto(n - 1).map(i => ({ id: 'm' + i, a: [at(i, n), 212], b: [at(i, n), 258], s: '#c02626', w: 7 })); return plan('split the line', EQt('Lines', String(n - 1)), [{ say: `We want ${y(`${n} equal parts`)} from 0 to 1.`, D: m0 }, { say: `Draw lines with the same space each time: ${o(cntSay(n - 1))}.`, D: D2(m0, { seg: ms }) }, { say: `Count the parts: ${g(cntSay(n))}.`, D: D2(D2(m0, { seg: ms }), { poly: arcs(n, n, 0, 235, 'g') }) }, { say: `${a(pl(n - 1, 'line'))} make ${n} equal parts.` + end('There is 1 more part than lines inside.', `<b>${n - 1}</b> lines: <b>${n}</b> parts.`), D: D2(D2(m0, { seg: ms }), Bar(n, 'b', () => `1/${n}`)) }]); }
      const miss = /complete the number line|missing fractions|counts in/.test(Q), side = Q.match(/where (\d+)\/(\d+) is/) || Q.match(/^is (\d+)\/(\d+) (?:less|greater) than 1\/2/), let1 = /which letter shows/.test(Q), mk = Q.match(/arrow at (\d) (\w+)|mark (\d)\/(\d)/);
      if (miss) { const af = [...I.answer.matchAll(/(\d+)\/(\d+)/g)].filter(z => +z[2] === n).map(z => +z[1]), has = i => !af.length || !I.exact || af.includes(i); if (!okF(I, 1, n) && !okF(I, n - 1, n) || I.exact && af.length && !has(n - 1)) return null; const T = z => D2(nline(n, { lab: i => i <= z || !has(i) ? `${i}/${n}` : '?', lc: i => i && i < n && has(i) && i <= z ? 'a' : 'w' }), { poly: arcs(n, Math.min(n, z || n)) }); return plan('count in fractions', EQt('Missing', upto(n - 1).filter(has).map(i => `${i}/${n}`).join(', ')), [{ say: `Count the parts from 0 to 1: ${o(cntSay(n))}. Each part is ${FR(1, n, 'o')}.`, D: T(0) }, { say: `Start at 0. 1 part along is ${FR(1, n, has(1) ? 'a' : 'y')}.`, D: { ...T(1) } }, { say: `Count on: ${upto(n - 1).map(i => FR(i, n, has(i) ? 'a' : 'y')).join(', ')}. Then 1 whole.` + end(`The bottom number stays ${n}. The top number counts.`, `Count in ${dws(n, 2)} to <b>1</b>.`), D: T(n - 1) }]); }
      let k = M.on || 0; if (side) { k = +side[1]; n = +side[2]; } else if (mk) { k = +(mk[1] || mk[3]); } else if (let1) k = +(Q.match(/shows (\d)\//) || [])[1] || 0; else { const f = A.match(/(\d+)\/(\d+)/) || (A.match(/(\d) (\w+)/) && [0, A.match(/(\d) (\w+)/)[1], dOf(A.match(/(\d) (\w+)/)[2])]); if (!f || +f[2] !== n) return null; k = +f[1]; } if (!k || k > n) return null;
      if (side) { const L1 = 2 * k < n, r = L1 ? 'left' : 'right'; if (/^is/.test(side[0])) { if (2 * k === n || n % 2 || !okA(I, n / 2)) return null; const tr = /less/.test(side[0]) === L1, w0 = yn(I); if (w0 != null && w0 !== tr) return null; const w = L1 ? 'less' : 'greater', Dl = z => D2(D2(nline(n, { lab: i => i === k ? `${k}/${n}` : null, lc: i => i === k ? 'y' : 'w' }), { poly: arcs(n, k) }), { seg: z ? [{ id: 'hf', a: [320, 150], b: [320, 270], s: '#c02626', dash: true, w: 6 }] : [], txt: z ? [{ id: 'hw', x: 320, y: 124, t: `1/2 = ${n / 2}/${n}`, c: 'g', fs: 26 }] : [] }); return plan('less than one half', EQt(`Less than 1/2?`.replace('Less', /less/.test(side[0]) ? 'Less' : 'Greater'), tr ? 'Yes' : 'No'), [{ say: `The line has ${n} equal parts. Count ${o(k)} from 0. This is ${FR(k, n, 'y')}.`, D: Dl(0) }, { say: `Half of ${n} is ${n / 2}. So ${FR(1, 2, 'g')} = ${FR(n / 2, n, 'g')}.`, D: Dl(1) }, { say: `${k} is ${w} than ${n / 2}, so ${FR(k, n, 'y')} is ${w} than ${FR(1, 2, 'g')}. ${a(tr ? 'Yes' : 'No')}.` + end('The parts are the same size, so we compare the top numbers.', `${fw(k, n)}: <b>${w}</b> than half.`), D: Dl(1) }]); } if (!new RegExp(r).test(SM.lower(I.answer + ' ' + lastHow(I)))) return null; const Dl = (z, h) => D2(D2(nline(n, { lab: i => i === k ? `${k}/${n}` : null, lc: i => i === k ? (z > 1 ? 'a' : 'y') : 'w' }), { poly: arcs(n, k) }), { seg: h ? [{ id: 'hf', a: [320, 150], b: [320, 270], s: '#c02626', dash: true, w: 6 }] : [], txt: h ? [{ id: 'hw', x: 320, y: 128, t: 'halfway', c: 'w', fs: 26 }] : [] }); return plan('left or right of halfway', EQt(`${k}/${n}`, r), [{ say: `The line has ${y(n)} equal parts. Count ${o(k)} from 0.`, D: Dl(1) }, { say: `Halfway is the middle: ${n % 2 ? 'between two marks' : `${n / 2} of ${n} parts`}.`, D: Dl(1, 1) }, { say: `${FR(k, n, 'y')} is on the ${a(r)} of halfway.` + end(`${k} is ${L1 ? 'less' : 'more'} than half of ${n}.`, `${cap1(fw(k, n))}: ${L1 ? 'less' : 'more'} than <b>half</b>.`), D: Dl(2, 1) }]); }
      if (!/arrow|which letter|mark|what number/.test(Q) || /\b\d+ \d+\/\d+/.test(Q) || L0.lo && L0.lo !== '0') return null; const lt = let1 ? (lettersOf(I) || [])[0] : null; if (let1 && lt == null) return null; const arrowQ = !let1 && !mk, AR = arrowAt(k, n, 235), Da = z => D2(D2(nline(n, { ...L0, lab: i => i === k && z > 1 ? `${k}/${n}` : null, lc: i => i === k ? 'a' : 'w' }), { poly: z ? arcs(n, z === 1 && !arrowQ ? k : z === 1 ? n : k) : [] }), arrowQ || mk && z > 1 ? AR : {});
      return plan('a point on the line', EQt(let1 ? `${k}/${n}` : arrowQ ? 'The arrow' : `${k}/${n}`, let1 ? LET[lt] : arrowQ ? `${k}/${n}` : `mark ${k}`), [{ say: `Count the equal parts from 0 to 1: ${y(cntSay(n))}. The bottom number is ${y(n)}.`, D: D2(D2(nline(n, L0), { poly: arcs(n, n, 0, 235, 'y') }), arrowQ ? AR : {}) }, { say: `Start at 0. Count the parts ${arrowQ ? 'to the arrow' : `up to ${k}`}: ${o(cntSay(k))}.`, D: D2(D2(nline(n, L0), { poly: arcs(n, k).map(z => ({ ...z, id: 'b' + z.id })) }), arrowQ ? AR : {}) }, { say: `${arrowQ ? 'The arrow points to' : let1 ? `${FR(k, n, 'y')} is ${a(LET[lt])}:` : 'Put it at'} ${arrowQ ? FR(k, n, 'a') : `mark ${k} after 0`}.` + end(`We go ${k} of the ${n} equal parts.`, `<b>${k}</b> of <b>${n}</b> parts from 0.`), D: D2(D2(nline(n, { ...L0, lab: i => i === k ? `${k}/${n}` : null, lc: i => i === k ? 'a' : 'w' }), { poly: arcs(n, k).map(z => ({ ...z, id: 'b' + z.id })) }), arrowQ || mk ? AR : {}) }]);
    }
    /* ---- sums on the bar ---- */
    function ops(I, sh, M) {
      const Q = I.low, T = I.text.replace(/(\d),(?=\d{3})/g, '$1'), N = z => (+z).toLocaleString('en-US', { maximumFractionDigits: 3 }), many = /true or false for each|1\/9.*1\/5|1\/5 ÷ 2.*1\/9/.test(Q); if (many) return null; let m;
      const bar = (n, x) => cut('bar', n, 0, x), num = i => String(i + 1);
      // a fraction shared by a whole number: share the shaded parts, or cut every part first
      if ((m = T.match(/(\d+)\/(\d+) ÷ (\d+)(?!\/)/)) || (m = /(\d+)\/(\d+).*shared equally by (\d+)/.exec(T)) || (m = /share (\d+) (\w+) between (\d+)/i.exec(T)) && (m = [0, m[1], dOf(m[2].toLowerCase()), m[3]])) {
        const [k, n, d] = [m[1], m[2], m[3]].map(Number), cutM = k % d !== 0; if (!n || n > 12 || d > 6 || k > n || n * d > 60) return null; const wd = 540, w = wd / n, x0 = 50, hh = 170, y0 = 60, cell = (i, j, c, lb) => ({ id: `${i}x${j}`, pts: RC(x0 + i * w, y0 + j * hh / d, w, hh / d), c, sw: 4, lb, fs: 24 });
        if (!cutM) { const e = k / d; if (!okF(I, e, n)) return null; const P = bar(n, { cy: 145 }), col = i => i < k ? 'ogpy'[Math.floor(i / e) % 4] : 'w'; return plan('share the parts', EQt(`${k}/${n} ÷ ${d}`, `${e}/${n}`), [{ say: `The bar has ${n} equal parts. ${o(`${k} parts`)} have color: ${FR(k, n, 'o')}.`, D: pic(P, { on: k, lb: i => i < k ? num(i) : null }), mo: counting(P) }, { say: `Share the ${k} parts into ${g(`${d} equal groups`)}.`, D: pic(P, { cc: col, lb: i => i < k ? String(Math.floor(i / e) + 1) : null }), mo: (q, svg) => { for (let z = 0; z < d; z++) q.light(upto(e).map(i => svg.querySelector(`[data-o="p${z * e + i - 1}"] path`)), { ms: 600 }); } }, { say: `Each group has ${o(pl(e, 'part'))}: ${FR(e, n, 'a')}.` + end(`${k} ÷ ${d} = ${e}. The parts are still ${DW[n] ? dws(n, 2) : 'the same size'}.`, `Each group gets <b>${fw(e, n)}</b>.`), D: pic(P, { on: e, cc: i => i < k ? 'n' : 'w', c: 'o', lb: i => i < e ? num(i) : null, t: [{ x: 320, y: 290, t: `${e}/${n}`, c: 'a', fs: 30 }] }) }]); }
        const tot = n * d; let [a1, b1] = [k, tot]; const G = gcd(a1, b1); if (!okF(I, a1, b1)) { if (G > 1 && okF(I, a1 / G, b1 / G)) { a1 /= G; b1 /= G; } else return null; } const all = f => upto(n).flatMap(i => upto(d).map(j => { const z = f(i - 1, j - 1); return cell(i - 1, j - 1, z[0], z[1]); })), Pn = upto(n).map(i => ({ id: 'w' + i, pts: RC(x0 + (i - 1) * w, y0, w, hh), c: i <= k ? 'o' : 'w', sw: 6 }));
        return plan('cut every part', EQt(`${k}/${n} ÷ ${d}`, `${a1}/${b1}`), [{ say: `The bar has ${n} equal parts. ${o(pl(k, 'part'))} ${k === 1 ? 'has' : 'have'} color.`, D: { poly: Pn } }, { say: `${k} will not share into ${d}. Cut every part into ${g(d)}.`, D: { poly: all(i => [i < k ? 'o' : 'w']) }, mo: (q, svg) => q.appear(svg.querySelectorAll('[data-o*="x"]'), { gap: Math.min(60, 1600 / tot), ms: 220 }) }, { say: `Count all the small parts: ${n} × ${d} = ${y(tot)}. The bottom number is ${y(tot)}.`, D: { poly: all((i, j) => [i < k ? 'o' : 'w', tot <= 40 ? String(i * d + j + 1) : null]) } }, { say: `Take 1 row of the color: ${o(pl(k, 'small part'))}. The answer is ${FR(a1, b1, 'a')}.` + end(`${d} equal rows. 1 row is ${k} of ${tot}${b1 !== tot ? `, the same as ${a1}/${b1}` : ''}.`, `<b>${k}</b> of <b>${tot}</b> small parts.`), D: { poly: all((i, j) => [i < k ? (j ? 'n' : 'g') : 'w', i < k && !j ? String(i + 1) : null]), txt: [{ id: 'a', x: 320, y: 290, t: `${a1}/${b1}`, c: 'a', fs: 30 }] } }]);
      }
      // how many halves are in 3 wholes
      if ((m = T.match(/(\d+) ÷ 1\/(\d+)/)) || (m = /there are (\d+) .* gets 1\/(\d)/i.exec(T))) { const w = +m[1], d = +m[2], v = w * d; if (!okA(I, v) || w > 6 || d > 12) return null; const rw = w > 3 ? 3 : w, rows = Math.ceil(w / 3), bw = Math.min(280, 580 / rw - 14), bh = rows > 1 ? 74 : 110, O = i => [320 + (i % rw - ((i >= rw && rows > 1 ? w - rw : rw) - 1) / 2) * (bw + 14) - bw / 2, rows > 1 ? 40 + Math.floor(i / rw) * 120 : 95], Dw = (c, lb) => ({ poly: upto(w).flatMap(i => c ? upto(d).map(j => ({ id: `${i}x${j}`, pts: RC(O(i - 1)[0] + (j - 1) * bw / d, O(i - 1)[1], bw / d, bh), c: 'ogp'[(i - 1) % 3], sw: 4, lb: lb ? String((i - 1) * d + j) : null, fs: v > 20 ? 18 : 24 })) : [{ id: 'w' + i, pts: RC(...O(i - 1), bw, bh), c: 'b', lb: '1', sw: 6 }]), txt: lb === 2 ? [{ id: 'v', x: 320, y: 305, t: `${w} × ${d} = ${v}`, c: 'a', fs: 28 }] : [] });
        return plan('how many in the wholes', EQt(`${w} ÷ 1/${d}`, String(v)), [{ say: `Start with ${y(pl(w, 'whole'))}. How many ${dws(d, 2)} are there?`, D: Dw(0) }, { say: `Cut each whole into ${dws(d, 2)}: ${o(`${d} parts`)} in 1 whole.`, D: Dw(1) }, { say: `Count all the ${dws(d, 2)}: ${v <= 8 ? g(cntSay(v)) : `${w} groups of ${d}`}.`, D: Dw(1, 1), mo: (q, svg) => q.appear(svg.querySelectorAll('[data-m^="plb"]'), { gap: Math.min(300, 2600 / v), ms: 200 }) }, { say: `${w} × ${d} = ${a(v)}.` + end(`Each whole has ${d} ${dws(d, 2)}.`, `<b>${v}</b> ${dws(d, 2)} in ${pl(w, 'whole')}.`), D: Dw(1, 2) }]); }
      // tenths in groups
      if ((m = T.match(/(\d+(?:\.\d+)?) ÷ (0\.\d)(?!\d)/))) { const t = Math.round(+m[1] * 10), d = Math.round(+m[2] * 10), v = t / d; if (!Number.isInteger(v) || t > 30 || !okA(I, v)) return null; const P = bar(t), col = i => 'ogpyb'[Math.floor(i / d) % 5], says = /correct|right/.test(Q) ? yn(I) : null; if (says) return null; const lb = i => t <= 12 ? '0.1' : null;
        return plan('groups of tenths', EQt(`${m[1]} ÷ ${m[2]}`, String(v)), [{ say: `${y(m[1])} is ${y(`${t} tenths`)}. Each part is 0.1.`, D: pic(P, { lb, fs: 20 }) }, { say: `${o(m[2])} is ${o(`${d} tenths`)}. Make groups of ${d}.`, D: pic(P, { cc: col, lb, fs: 20 }), mo: coloring(P, 0, t) }, { say: `Count the groups: ${g(cntSay(v))}. ${t} ÷ ${d} = ${v}.`, D: pic(P, { cc: col, t: upto(v).map(i => ({ x: cen(P.p[(i - 1) * d].concat(P.p[i * d - 1]))[0], y: 268, t: String(i), c: 'g', fs: 26 })) }), mo: counting({ p: [] }) }, { say: `${m[1]} ÷ ${m[2]} = ${a(v)}.${says === false ? ` ${a('No')}.` : ''}` + end(`${v} groups of ${m[2]} make ${m[1]}.`, `<b>${v}</b> groups of ${m[2]}.`), D: pic(P, { cc: col, t: [{ x: 320, y: 290, t: `${v} groups`, c: 'a', fs: 28 }] }) }]); }
      // a fraction of a fraction on a square (area too)
      if (M && M.sq && M.c && ((m = T.match(/(\d)\/(\d+) ?× ?(\d)\/(\d+)/)) || (m = T.match(/(\d)(\d)×(\d)(\d)=/)) || /area of the rectangle/.test(Q) && (m = I.answer.match(/(\d)\/(\d) × (\d)\/(\d)/)))) { const [p, q1, r, s] = m.slice(1).map(Number), t = q1 * s, v = p * r, G = gcd(v, t), fin = okF(I, v, t) ? [v, t] : okF(I, v / G, t / G) ? [v / G, t / G] : !I.exact ? [v, t] : null; if (!fin || q1 > 10 || s > 10 || p > q1 || r > s) return null; const W0 = 330, H0 = 230, x0 = 155, y0 = 45, ar = /area/.test(Q), Dq = z => ({ poly: upto(q1).flatMap(i => upto(s).map(j => { const A1 = i <= p, B1 = j <= r; return { id: `${i}x${j}`, pts: RC(x0 + (i - 1) * W0 / q1, y0 + (j - 1) * H0 / s, W0 / q1, H0 / s), sw: z > 1 ? 4 : 1.5, s: z > 1 ? null : A1 ? C3.o[1] : '#7b8896', c: z > 1 && A1 && B1 ? 'g' : A1 ? 'o' : z > 1 && B1 ? 'y' : 'w', lb: z > 2 && A1 && B1 ? String((j - 1) * p + i) : null, fs: 24 }; })), seg: z < 2 ? upto(q1 + 1).map(i => ({ id: 'c' + i, a: [x0 + (i - 1) * W0 / q1, y0], b: [x0 + (i - 1) * W0 / q1, y0 + H0], s: INK, w: 4 })).concat([{ id: 't', a: [x0, y0], b: [x0 + W0, y0], s: INK, w: 4 }, { id: 'u', a: [x0, y0 + H0], b: [x0 + W0, y0 + H0], s: INK, w: 4 }]) : [], txt: [{ id: 'p', x: x0 + W0 * p / q1 / 2, y: 308, t: `${p}/${q1}`, c: 'o', fs: 24 }].concat(z > 1 ? [{ id: 'r', x: 105, y: y0 + H0 * r / s / 2, t: `${r}/${s}`, c: 'y', fs: 24 }] : []) });
        return plan('fraction of a fraction', EQt(`${p}/${q1} × ${r}/${s}`, `${fin[0]}/${fin[1]}`), [{ say: `Cut the ${ar ? 'square meter' : 'square'} into ${q1} columns. Color ${FR(p, q1, 'o')}.`.replace('square meter', 'whole'), D: Dq(1) }, { say: `Cut it into ${s} rows. Take ${FR(r, s, 'y')} of the rows.`, D: Dq(2) }, { say: `Count where the colors ${g('overlap')}: ${p} × ${r} = ${g(pl(v, 'part'))}.`, D: Dq(3) }, { say: `${q1} × ${s} = ${t} parts in all. ${FR(p, q1, 'o')} × ${FR(r, s, 'y')} = ${FR(fin[0], fin[1], 'a')}.` + end(`${v} of ${t} equal parts ${v === 1 ? 'overlaps' : 'overlap'}.`, `<b>${v}</b> of <b>${t}</b> parts.`), D: { ...Dq(3), txt: Dq(3).txt.concat([{ id: 'v', x: 555, y: 160, t: `${fin[0]}/${fin[1]}`, c: 'a', fs: 32 }]) } }]); }
      // add fractions with the same bottom number
      if ((m = [...T.matchAll(/(\d)\/(\d+) ?\+ ?(\d)\/(\d+)(?: ?\+ ?(\d)\/(\d+))?/g)][0]) && !/line plot/.test(Q)) { const v = [m[1], m[3], m[5]].filter(Boolean).map(Number), n = +m[2]; if (+m[4] !== n || m[6] && +m[6] !== n) return null; const t = sum(v); if (t > n || n > 12 || !okF(I, t, n)) return null; const P = bar(n), ci = i => { let c = 0; for (let z = 0; z < v.length; z++) { c += v[z]; if (i < c) return 'ogp'[z]; } return 'w'; }; let c = 0; return plan('add the parts', EQt(v.map(x => `${x}/${n}`).join(' + '), `${t}/${n}`), v.map((x, z) => { const f = c; c += x; const to = c; return { say: `${z ? 'Color' : `The bar has ${n} equal parts. Color`} ${FR(x, n, 'og'[z % 2])}${z ? ' more' : ''}.`, D: pic(P, { cc: i => i < to ? ci(i) : 'w' }), mo: coloring(P, f, to) }; }).concat([{ say: `Count the parts with color: ${cntSay(t)}.`, D: pic(P, { cc: ci, lb: i => i < t ? num(i) : null }), mo: counting(P) }, { say: `${v.join(' + ')} = ${t}: ${FR(t, n, 'a')}.` + end(`The parts are all ${DW[n] ? dws(n, 2) : 'the same size'}. The bottom number stays ${n}.`, `<b>${fw(t, n)}</b>.`), D: pic(P, { cc: ci, t: [{ x: 320, y: 300, t: `${t}/${n}`, c: 'a', fs: 28 }] }) }])); }
      // a number shared into equal parts of the bar
      if ((m = T.match(/(\d{2,}) ÷ (\d+) =/)) || (m = /1 (?:L|kg) = (1000) (?:mL|g).*1\/2 (?:L|kg)/.exec(T) && [0, 1000, 2]) || (m = /half of (\d{2,}) ?=/i.exec(T)) && (m = [0, m[1], 2])) { const t = +m[1], d = +m[2], v = t / d; if (!Number.isInteger(v) || d > 10 || d < 2 || /number the steps|−/.test(Q) || !okA(I, v) && !okA(I, N(v))) return null; const P = bar(d, { cy: 150 }), tf = /true or false/.test(Q) ? yn(I) : null, whl = { poly: [{ id: 'all', pts: P.all, c: 'b', sw: 7 }], txt: [{ id: 'T', x: 320, y: 45, t: N(t), c: 'y', fs: 30 }] }; return plan('share a number', EQt(`${N(t)} ÷ ${d}`, N(v)), [{ say: `The whole bar is ${y(N(t))}.`, D: whl }, { say: `Fold it into ${o(`${d} equal parts`)}.`, D: { ...pic(P, { lb: () => '?' }), txt: whl.txt }, mo: (q, svg) => q.appear(svg.querySelectorAll('[data-m^="plb"]'), { gap: 160 }) }, { say: `Share ${N(t)} into ${d}. Each part is ${a(N(v))}.${tf != null ? ` ${a(ynWord(I, tf))}.` : ''}` + end(`${d} × ${N(v)} = ${N(t)}.`, `${N(t)} shared by ${d} is <b>${N(v)}</b>.`), D: { ...pic(P, { cc: i => i ? 'b' : 'o', lb: () => N(v), fs: d > 6 ? 13 : d > 3 ? 20 : 30 }), txt: whl.txt } }]); }
      return null;
    }
    // a square made of small shapes: 2 folds (or cuts) make 4 small squares; 2 rectangles join
    function small(I) {
      const Q = I.low, A = SM.lower(I.answer); if (/4 small squares/.test(A) && /square/.test(Q)) { const P = cut('square', 4), w = /cut/.test(Q) ? 'Cut' : /draw/.test(Q) ? 'Draw a line' : 'Fold', c = 320, l1 = { id: 0, a: [c, 35], b: [c, 285], s: '#c02626', w: 7 }, l2 = { id: 1, a: [195, 160], b: [445, 160], s: '#c02626', w: 7 }, all = { poly: [{ id: 'all', pts: P.all, c: 'b', sw: 7 }] }; return plan('4 small squares', EQt('Small squares', '4'), [{ say: `${w} down the middle. Now there are ${o('2 parts')}.`, D: { ...all, seg: [l1] }, mo: (q, svg) => { if (w === 'Fold') flapMo(q, svg, cut('square', 2).p[1], [320, 160], 90, true); q.draw(svg.querySelectorAll('[data-l]'), { ms: 800 }); } }, { say: `${w} across the middle too. The lines cross.`, D: { ...all, seg: [l1, l2] }, mo: (q, svg) => { if (w === 'Fold') flapMo(q, svg, RC(195, 160, 250, 125), [320, 160], 0, true); q.draw(svg.querySelector('[data-o="l1"]'), { ms: 800 }); } }, { say: `Count the small shapes: ${g('1, 2, 3, 4')}.`, D: pic(P, { lb: i => String(i + 1) }), mo: counting(P) }, { say: `There are ${a('4 small squares')}.` + end('Each small shape has 4 equal sides.', '<b>4</b> small squares in 1 big square.'), D: pic(P, { lb: i => String(i + 1), cc: i => 'oygb'[i] }) }]); }
      if (/join 2 rectangles|circle the shape they make/.test(Q) && /\bsquare\b/.test(A) && !/small|triangle/.test(A + Q)) { const H = [RC(195, 35, 125, 250), RC(320, 35, 125, 250)], D0 = d => ({ poly: H.map((p, i) => ({ id: i, pts: p.map(z => [z[0] + (i ? d : -d), z[1]]), c: i ? 'g' : 'o', sw: 6 })) }); return plan('join', EQt('2 rectangles', 'a square'), [{ say: `Here are 2 rectangles: ${o('1')} and ${g('1 more')}.`, D: D0(80) }, { say: 'Slide them together. The long sides touch. No gaps.', D: D0(0), mo: (q, svg) => [0, 1].forEach(i => q.to(svg.querySelector(`[data-o="p${i}"]`), [{ transform: `translate(${i ? 80 : -80}px,0px)` }, { transform: 'translate(0px,0px)' }], { ms: 1100, with: !!i })) }, { say: `Look at the new shape. Count the sides: ${y('1, 2, 3, 4')}. They are the same length.`, D: { ...D0(0), txt: [[320, 14], [482, 160], [320, 308], [158, 160]].map((p, i) => ({ id: i, x: p[0], y: p[1], t: String(i + 1), c: 'y', fs: 26 })) } }, { say: `The 2 rectangles make ${a('a square')}.` + end('The new shape has 4 equal sides.', '2 rectangles make a <b>square</b>.'), D: { poly: [{ id: 'all', pts: RC(195, 35, 250, 250), c: 'b', sw: 7 }], txt: [{ id: 'n', x: 320, y: 160, t: 'square', c: 'a', fs: 30 }] } }]); }
      return null;
    }
    function planFor(I, sh, M) { if (!I || !I.text) return null; for (const f of [() => small(I), () => cards(I), () => ops(I, sh, M), () => lineF(I, M), () => wholeF(I, sh, M), () => pickEq(I, sh, M), () => claim(I, sh, M), () => makeF(I, sh, M), () => nameF(I, sh, M), () => countP(I, sh, M)]) { const p = f(); if (p) return p; } return null; }
    const AP0 = I => small(I);
    function demo(ctx, P) {
      const I = SS.infoOf(P), s = JSON.parse(ctx.start || JSON.stringify(ctx.s)), pn = (s.plan || []).reduce((x, z) => x * z, 1), M = s.sq ? { sq: true, c: s.c, r: s.r, n: Math.max(s.c * s.r, pn), on: [...s.on].filter(z => z !== '0').length } : { n: Math.max(s.p, pn), on: [...s.on].filter(z => z !== '0').length, line: s.line };
      if (s.sq && pn > 1 && s.c * s.r === 1) M.on = 0; let p = null; p = AP0(I); if (!p && /\bcut\b|^fold|triangles/.test(I.low) && !/parts|half|halves|fourths/.test(I.low)) p = SS.planFor([{ n: 'square', reg: true, rot: 0 }], I); p = p || planFor(I, null, M); return p ? SM.demo(ctx, p) : null;
    }
    return window.AwsajPaperShow = { planFor, demo, cut, pic };
  })() : null;

  const def = {
    key: 'paperfold', title: 'Paper folding', icon: '📄', place: 'tab', kit: 'Fractions', headH: 0, winId: 'p-paperfold',
    // a strip is a wide model: the controls go under it and it is laid out for its room; a square keeps a square fit
    ctrlAt: ctx => ctx.s.sq ? undefined : 'under',
    get fluid() { return sqNow ? undefined : 'both'; },
    // the strip as tall as the room's shape allows (the picture keeps L wide)
    fitRoom(ctx) {
      const s = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
      const set = v => Object.defineProperty(s, '_sh', { value: v, writable: true, configurable: true, enumerable: false });
      if (s.sq || !(rm.w > 40 && rm.h > 40)) return set(340);
      const W = X0 + L + GP + 40, extra = s.line && !this.folded(s) ? SY + 130 + 112 : SY + 34;
      set(Math.round(clamp(W * rm.h / rm.w - extra, 200, 760)));
    },
    swatches: [[SW_A, 'Orange pencil'], [SW_B, 'Blue pencil']].concat(COLORS),
    winW: (ctx, AW) => Math.min(AW * 0.62, ctx.s.sq ? 720 : 1000),
    init(cfg) {
      const sq = /square|rect/i.test(String(cfg.shape || '')) || cfg.cols != null || cfg.rows != null;
      let plan = Array.isArray(cfg.folds) ? cfg.folds.map(FOLDM).filter(m => m >= 2 && m <= 5) : [];
      if (sq) {
        let c, r;
        // folds and shading together: the paper opens with its creases, so 1 part can be shaded
        if (plan.length && int(cfg.shade, 0) && cfg.cols == null && cfg.rows == null && cfg.parts == null) { c = r = 1; plan.forEach((m, i) => { if (i % 2) r *= m; else c *= m; }); c = clamp(c, 1, MAXC); r = clamp(r, 1, MAXC); plan = []; }
        else if (cfg.cols != null || cfg.rows != null) { c = clamp(int(cfg.cols, 1), 1, MAXC); r = clamp(int(cfg.rows, 1), 1, MAXC); }
        else { const n = clamp(int(cfg.parts, plan.length ? 1 : 4), 1, MAXC * MAXC); [c, r] = SQP[n] || (n <= MAXC ? [n, 1] : [MAXC, clamp(Math.ceil(n / MAXC), 1, MAXC)]); }
        const a = new Array(c * r).fill(0), sc = clamp(int(cfg.shadeCols, 0), 0, c), sr = clamp(int(cfg.shadeRows, 0), 0, r), sh = clamp(int(cfg.shade, 0), 0, c * r);
        for (let y = 0; y < r; y++) for (let x = 0; x < c; x++) a[y * c + x] = (x < sc ? 1 : 0) | (y < sr ? 2 : 0);
        for (let i = 0; i < sh; i++) a[i] |= 1;
        return { sq: true, c, r, fc: 1, fr: 1, on: a.join(''), lab: false, plan, tap: 'c', rev: {} };
      }
      if (plan.length && int(cfg.shade, 0) && cfg.parts == null) { cfg = Object.assign({}, cfg, { parts: plan.reduce((a, m) => a * m, 1) }); plan = []; }
      const p = plan.length ? 1 : clamp(int(cfg.parts, cfg.den != null ? int(cfg.den, 2) : 2), 1, MAXP), sh = clamp(int(cfg.shade, 0), 0, p);
      return { sq: false, p, f: 1, on: '1'.repeat(sh) + '0'.repeat(p - sh), line: cfg.line === true, lab: true, plan, rev: {} };
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; const n = s.sq ? s.c * s.r : s.p; if (typeof s.on !== 'string' || s.on.length !== n) s.on = '0'.repeat(n); },
    folded: s => s.sq ? s.fc * s.fr > 1 : s.f > 1,
    // the parts' count is a stepper under the picture: the readings are how much is shaded (a "?" until shown)
    read(ctx) {
      const s = ctx.s;
      if (s.sq) {
        const n = s.c * s.r, a = [...s.on].map(Number), A = a.filter(x => x & 1).length, B = a.filter(x => x & 2).length, Bo = a.filter(x => x === 3).length;
        const fr = (k, d) => { const g = gcd(k, d) || 1; return [k / g, d / g]; };
        const [an, ad] = fr(A, n), out = [{ k: 'a', label: B ? 'One way' : 'Shaded', val: `${an} out of ${ad}`, html: fracHTML(an, ad), big: !B }];
        if (B) { const [bn, bd] = fr(B, n); out.push({ k: 'b', label: 'Other way', val: `${bn} out of ${bd}`, html: fracHTML(bn, bd) }); out.push({ k: 'both', label: 'Both', val: `${Bo} out of ${n}`, html: fracHTML(Bo, n) }); }
        return out;
      }
      const c = cnt(s);
      return [{ k: 'f', label: 'Shaded', val: PC.fracWords(c, s.p), html: fracHTML(c, s.p), big: true }];
    },
    controls(ctx) {
      const s = ctx.s, fd = this.folded(s), out = [];
      if (s.sq) out.push(
        { t: 'step', k: 'c', label: 'Columns', val: s.c, min: 1, max: MAXC, inc: () => this.setGrid(ctx, s.c + 1, s.r), dec: () => this.setGrid(ctx, s.c - 1, s.r) },
        { t: 'step', k: 'r', label: 'Rows', val: s.r, min: 1, max: MAXC, inc: () => this.setGrid(ctx, s.c, s.r + 1), dec: () => this.setGrid(ctx, s.c, s.r - 1) });
      else out.push({ t: 'step', k: 'p', label: 'Equal parts', val: s.p, min: 1, max: MAXP, inc: () => this.setParts(ctx, s.p + 1), dec: () => this.setParts(ctx, s.p - 1) });
      const n = s.sq ? s.c : s.p, max = s.sq ? MAXC : MAXP;
      out.push(fd ? { t: 'btn', k: 'fold', label: 'Open it', ic: 'eye', pri: true, run: () => this.open(ctx) }
        : { t: 'btn', k: 'fold', label: 'Fold in half', ic: 'split', pri: true, dis: n * 2 > max, why: `Up to ${max} parts`, run: () => this.fold(ctx, 2, 'c') });
      if (s.sq) out.push(
        { t: 'btn', k: 'half2', label: 'Fold in half the other way', ic: 'split', opt: true, dis: s.r * 2 > MAXC, why: `Up to ${MAXC} parts`, run: () => this.fold(ctx, 2, 'r') },
        { t: 'btn', k: 'third', label: 'Fold in 3', ic: 'split', opt: true, dis: s.c * 3 > MAXC, why: `Up to ${MAXC} parts`, run: () => this.fold(ctx, 3, 'c') },
        { t: 'btn', k: 'third2', label: 'Fold in 3 the other way', ic: 'split', opt: true, dis: s.r * 3 > MAXC, why: `Up to ${MAXC} parts`, run: () => this.fold(ctx, 3, 'r') },
        { t: 'seg', k: 'tap', label: 'A tap shades', val: s.tap || 'c', opt: true, opts: [['c', 'A column'], ['r', 'A row'], ['p', 'One part']], pick: v => { s.tap = v; } });
      else out.push(
        { t: 'btn', k: 'third', label: 'Fold in 3', ic: 'split', opt: true, dis: s.p * 3 > MAXP, why: `Up to ${MAXP} parts`, run: () => this.fold(ctx, 3, 'c') },
        { t: 'btn', k: 'line', label: 'On the line', ic: 'jump', opt: true, on: !!s.line, run: () => { s.line = !s.line; if (s.line && s.f > 1) s.f = 1; } },
        { t: 'btn', k: 'lab', label: 'Fractions on the parts', ic: 'pencil', opt: true, on: !!s.lab, run: () => { s.lab = !s.lab; } });
      out.push(
        { t: 'btn', k: 'clear', label: 'Clear the shading', ic: 'trash', opt: true, dis: !/[1-3]/.test(s.on), why: 'Nothing is shaded', run: () => { s.on = '0'.repeat(s.on.length); s.col = {}; } },
        { t: 'btn', k: 'flat', label: 'Flat paper', ic: 'reset', opt: true, dis: (s.sq ? s.c * s.r : s.p) === 1, why: 'The paper is already flat', run: () => this.flat(ctx) });
      return out;
    },
    // what the model shows (tools_touch_test): the parts' count (steppers), the fractions written on it, the layers, a revealed "?"
    shows(ctx) {
      const s = ctx.s, out = [], fd = this.folded(s);
      if (s.sq) {
        out.push(String(s.c), String(s.r)); if (fd) out.push(String(s.fc * s.fr));
        this.read(ctx).forEach(it => { if (ctx.shown(it.k)) out.push(it.val.replace(' out of ', '/')); });
        return out;
      }
      out.push(String(s.p)); if (fd) out.push(String(s.f));
      if (!fd && s.lab && s.p > 1 && L / s.p >= 56) out.push(`1/${s.p}`);
      if (!fd && s.line) { out.push('0', '1'); if (s.p <= 16) for (let i = 1; i < s.p; i++) out.push(`${i}/${s.p}`); }
      if (ctx.shown('f')) out.push(`${cnt(s)}/${s.p}`);
      return out;
    },
    // a number of parts that is the problem's answer: the paper opens flat and its folds play on Show answer / Show steps
    hideAnswer(cfg, A) {
      const n = int(cfg.parts, NaN), f = Number.isFinite(n) && !Array.isArray(cfg.folds) && !int(cfg.shade, 0) && A.hit(n) ? factor(n) : null;
      if (f) { cfg.folds = f.map(m => m === 2 ? 'half' : m === 3 ? 'third' : 'fifth'); delete cfg.parts; }
      return cfg;
    },
    // Show steps: the folds (a set-up with folds), open it, then the shaded parts one at a time (a strip), each lit, with
    // the fraction so far; a square: its parts, then each way's shading
    steps(ctx) {
      const s = ctx.s, out = [], all = '[data-part]', on = bit => [...s.on].map((x, i) => (+x & bit) === bit ? `[data-part="${i}"]` : null).filter(Boolean);
      const plan = s.plan && s.plan.length && (s.sq ? s.c * s.r === 1 : s.p === 1) ? s.plan : null;
      if (plan) {
        plan.forEach((m, i) => out.push({ say: s.sq ? `Fold it in ${FW(m)}${i % 2 ? ' the other way' : ''}` : `Fold it in ${FW(m)}${i ? ' again' : ''}`, hi: '[data-folded]', run: S => {
          if (S.sq) { if (i % 2) { S.r = Math.min(MAXC, S.r * m); S.fr *= m; } else { S.c = Math.min(MAXC, S.c * m); S.fc *= m; } S.on = '0'.repeat(S.c * S.r); }
          else { S.p = Math.min(MAXP, S.p * m); S.f *= m; S.on = '0'.repeat(S.p); } } }));
        const n = plan.reduce((a, m) => a * m, 1);
        out.push({ say: `Open it: ${n} equal parts${s.sq ? '' : `, ${n - 1} creases`}`, hi: all, run: S => { S.f = 1; S.fc = S.fr = 1; } });
        return out;
      }
      if (s.sq) {
        const n = s.c * s.r, a = [...s.on].map(Number), A = a.filter(x => x & 1).length, B = a.filter(x => x & 2).length, Bo = a.filter(x => x === 3).length;
        out.push({ say: `${this.folded(s) ? 'Open it' : 'Count the parts'}: ${s.c} × ${s.r} = ${n} equal parts`, hi: all, run: S => { S.fc = S.fr = 1; } });
        out.push({ say: `${A} of the ${n} parts are shaded${B ? ' one way' : ''}: ${A}/${n}`, hi: on(1), run: S => { S.rev.a = true; } });
        if (B) out.push({ say: `${B} of the ${n} parts are shaded the other way: ${B}/${n}`, hi: on(2), run: S => { S.rev.b = true; } }, { say: `${Bo} of the ${n} parts are shaded both ways: ${Bo}/${n}`, hi: on(3), run: S => { S.rev.both = true; } });
        return out;
      }
      const c = cnt(s), p = s.p, ids = [...s.on].map((x, i) => x !== '0' ? i : -1).filter(i => i >= 0);
      if (this.folded(s) || !c) out.push({ say: `${this.folded(s) ? 'Open it' : 'Count the parts'}: ${p} equal parts, ${p - 1} crease${p === 2 ? '' : 's'}`, hi: all, run: S => { S.f = 1; } });
      const per = Math.max(1, Math.ceil(c / 10));
      for (let k = 0; k < c; k += per) {
        const e = Math.min(c, k + per), m = e - k, last = e === c;
        const nm = m === 1 ? `Part ${ids[k] + 1}` : `Parts ${ids[k] + 1} to ${ids[e - 1] + 1}`;
        let say = k ? `${nm}: ${m}/${p}. ${k}/${p} + ${m}/${p} = ${e}/${p}` : `${nm}: ${m}/${p}`;
        if (last) say += `. ${c} of the ${p} parts are shaded: ${PC.fracWords(c, p)}`;
        out.push({ say, hi: ids.slice(k, e).map(i => `[data-part="${i}"]`), run: last ? S => { S.f = 1; S.rev.f = true; } : S => { S.f = 1; } });
      }
      if (!c) out.push({ say: `0 of the ${p} parts are shaded`, run: S => { S.rev.f = true; } });
      return out;
    },
    note(ctx) {
      const s = ctx.s; if (s.dm && ctx.mode === 'show') return '';
      if (this.folded(s)) return `Folded: ${s.sq ? s.fc * s.fr : s.f} layers. Tap the paper to open it.`;
      if (!s.sq && s.p === 1) return 'Flat paper. Tap the grip to fold it in half.';
      return '';
    },
    answer(ctx, on) {
      const s = ctx.s;
      if (on) { s.pre = { p: s.p, f: s.f, on: s.on, line: s.line, c: s.c, r: s.r, fc: s.fc, fr: s.fr };
        if (s.sq && s.plan && s.plan.length && s.c * s.r === 1) { s.plan.forEach((m, i) => { if (i % 2) s.r = Math.min(MAXC, s.r * m); else s.c = Math.min(MAXC, s.c * m); }); s.fc = s.fr = 1; s.on = '0'.repeat(s.c * s.r); return; } if (!s.sq && s.plan && s.plan.length && s.p === 1) { const p = clamp(s.plan.reduce((a, m) => a * m, 1), 1, MAXP); s.p = p; s.f = 1; s.on = '0'.repeat(p); } else if (s.sq) { s.fc = s.fr = 1; } else s.f = 1; }
      else if (s.pre) { Object.assign(s, s.pre); delete s.pre; }
    },
    summary(ctx) { const s = ctx.s; return s.sq ? { shape: 'square', cols: s.c, rows: s.r, folded: s.fc * s.fr, on: s.on, coloured: Object.keys(s.col).length, ink: s.ink.length } : { shape: 'strip', parts: s.p, folded: s.f, shaded: cnt(s), on: s.on, line: !!s.line, lab: !!s.lab, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    // ------------------------------------------------------------- the model's moves (all inside act)
    fold(ctx, m, dir) {
      const s = ctx.s;
      if (s.sq) {
        const c2 = dir === 'r' ? s.c : s.c * m, r2 = dir === 'r' ? s.r * m : s.r; if (c2 > MAXC || r2 > MAXC) { ctx.toast(`Up to ${MAXC} parts each way`); return false; }
        const a = [...s.on].map(Number), b = [], col = {};
        for (let y = 0; y < r2; y++) for (let x = 0; x < c2; x++) { const ox = dir === 'r' ? x : Math.floor(x / m), oy = dir === 'r' ? Math.floor(y / m) : y, i = oy * s.c + ox; b.push(a[i]); if (s.col['p' + i]) col['p' + (y * c2 + x)] = s.col['p' + i]; }
        ctx._anim = { m, dir, w: L, fc: s.fc, fr: s.fr };
        s.c = c2; s.r = r2; s.on = b.join(''); s.col = col; if (dir === 'r') s.fr *= m; else s.fc *= m; return;
      }
      if (s.p * m > MAXP) { ctx.toast(`Up to ${MAXP} parts`); return false; }
      const col = {}, on = [...s.on].map(x => x.repeat(m)).join('');
      Object.keys(s.col).forEach(id => { const i = +id.slice(1); for (let j = 0; j < m; j++) col['p' + (i * m + j)] = s.col[id]; });
      ctx._anim = { m, f: s.f };
      s.p *= m; s.f *= m; s.on = on; s.col = col;
    },
    open(ctx) {
      const s = ctx.s; if (!this.folded(s)) return false;
      if (s.sq) { s.fc = s.fr = 1; ctx.toast(`${s.c * s.r} equal parts`); return; }
      s.f = 1; ctx.toast(`${s.p} equal parts. Count the creases: ${s.p - 1}.`);
    },
    flat(ctx) { const s = ctx.s; s.col = {}; if (s.sq) { s.c = s.r = 1; s.fc = s.fr = 1; s.on = '0'; } else { s.p = 1; s.f = 1; s.on = '0'; } },
    setParts(ctx, v) {
      if (v < 1 || v > MAXP) { ctx.toast(v < 1 ? 'The paper is already flat' : `Up to ${MAXP} parts`); return false; }
      const s = ctx.s, c = cnt(s), old = s.p, a = [...s.on];
      s.on = v % old === 0 ? a.map(x => x.repeat(v / old)).join('') : '1'.repeat(Math.min(c, v)) + '0'.repeat(v - Math.min(c, v));
      s.col = {}; s.p = v; s.f = 1; ctx._anim = { fade: true };
    },
    setShade(ctx, v) { const s = ctx.s, a = [...s.on]; let n = cnt(s); for (let i = a.length - 1; i >= 0 && n > v; i--) if (a[i] !== '0') { a[i] = '0'; n--; } for (let i = 0; i < a.length && n < v; i++) if (a[i] === '0') { a[i] = '1'; n++; } s.on = a.join(''); },
    // more or fewer columns / rows: the parts that stay keep their shading and colour
    setGrid(ctx, c, r) {
      if (c < 1 || r < 1 || c > MAXC || r > MAXC) { ctx.toast(c < 1 || r < 1 ? 'At least 1 each way' : `Up to ${MAXC} parts each way`); return false; }
      const s = ctx.s, a = [...s.on], b = [], col = {};
      for (let y = 0; y < r; y++) for (let x = 0; x < c; x++) { const i = y * s.c + x, k = y * c + x; b.push(x < s.c && y < s.r ? a[i] : '0'); if (x < s.c && y < s.r && s.col['p' + i]) col['p' + k] = s.col['p' + i]; }
      s.c = c; s.r = r; s.fc = s.fr = 1; s.on = b.join(''); s.col = col; ctx._anim = { fade: true };
    },
    toggle(ctx, i, bit) { const s = ctx.s, a = [...s.on].map(Number); if (s.sq) a[i] ^= (bit || 1); else a[i] = a[i] ? 0 : 1; if (!a[i]) delete s.col['p' + i]; s.on = a.join(''); },
    line(ctx, i, dir) { const s = ctx.s, a = [...s.on].map(Number), x0 = i % s.c, y0 = Math.floor(i / s.c), bit = dir === 'r' ? 2 : 1, ids = [];
      for (let y = 0; y < s.r; y++) for (let x = 0; x < s.c; x++) if (dir === 'r' ? y === y0 : x === x0) ids.push(y * s.c + x);
      const on = !ids.every(j => a[j] & bit); ids.forEach(j => { a[j] = on ? a[j] | bit : a[j] & ~bit; }); s.on = a.join(''); },
    // ------------------------------------------------------------- picture
    rects(s) {               // the parts as rectangles in drawing units (open paper)
      if (s.sq) { const w = SQ / s.c, h = SQ / s.r, out = []; for (let y = 0; y < s.r; y++) for (let x = 0; x < s.c; x++) out.push([QX + x * w, QY + y * h, w, h]); return out; }
      const w = L / s.p; return Array.from({ length: s.p }, (_, i) => [X0 + i * w, SY, w, SHf(s)]);
    },
    // tight around the paper (and its grips): the picture fills the tool
    geo(s) { return s.sq ? { W: QX + SQ + GP + 40, H: QY + SQ + GP + 40 } : { W: X0 + L + GP + 40, H: s.line && !this.folded(s) ? LYf(s) + 112 : SY + SHf(s) + 34 }; },
    fillOf(ctx, i, v) { const s = ctx.s; if (s.col['p' + i]) return s.col['p' + i]; return v & 1 ? SW_A : SW_B; },
    demo(ctx, P) { return AP ? AP.demo(ctx, P) : null; },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return SS.draw(ctx, ctx.s.dm);
      sqNow = !!ctx.s.sq; this.fitRoom(ctx);
      const { s, v } = ctx, { W, H } = this.geo(s), an = RM() ? null : ctx._anim; ctx._anim = null;
      let g = '';
      if (this.folded(s)) {
        const fw = s.sq ? SQ / s.fc : L / s.f, fh = s.sq ? SQ / s.fr : SHf(s), x = s.sq ? QX : X0, y = s.sq ? QY : SY, n = Math.min(6, s.sq ? s.fc * s.fr : s.f);
        g += `<g data-folded="1" class="pf-fold${ctx.sel && ctx.sel.folded ? ' sel' : ''}">`;
        for (let k = n - 1; k >= 0; k--) g += `<rect class="pf-paper${k ? ' under' : ''}" x="${x + k * 5}" y="${y + k * 5}" width="${fw}" height="${fh}" rx="4"/>`;
        g += `<rect class="w2-hit" x="${x - 8}" y="${y - 8}" width="${Math.max(fw + 40, 120)}" height="${fh + 40}" rx="12"/>` +
          `<text class="pc-tm" x="${x + fw / 2}" y="${y + fh / 2}" font-size="${clamp(Math.min(fw / 4.6, fh / 3), 18, 48)}" text-anchor="middle" dominant-baseline="middle" pointer-events="none">${s.sq ? s.fc * s.fr : s.f} layers</text></g>`;
        if (an && an.m === 2 && !an.fade) {          // the half that comes over: it flips about the fold line
          const pw = s.sq ? (an.dir === 'r' ? fw : fw * 2) : fw * 2, ph = s.sq && an.dir === 'r' ? fh * 2 : fh, r = an.dir === 'r';
          const ox = r ? x : x + pw / 2, oy = r ? y + ph / 2 : y, w2 = r ? pw : pw / 2, h2 = r ? ph / 2 : ph;
          g += `<g class="pf-flap ${r ? 'v' : 'h'}" style="transform-origin:${r ? x + pw / 2 : x + pw / 2}px ${r ? y + ph / 2 : y + ph / 2}px"><rect class="pf-paper" x="${ox}" y="${oy}" width="${w2}" height="${h2}" rx="4"/></g>`;
        }
      } else {
        const R = this.rects(s), a = [...s.on].map(Number);
        if (s.sq) g += `<rect class="pf-paper" x="${QX}" y="${QY}" width="${SQ}" height="${SQ}" rx="4"/>`;
        else g += `<rect class="pf-paper" x="${X0}" y="${SY}" width="${L}" height="${SHf(s)}" rx="4"/>`;
        R.forEach(([x, y, w, h], i) => {
          const on = a[i], sel = ctx.sel && ctx.sel.part === i;
          g += `<g data-part="${i}"${sel ? ' class="sel"' : ''}><rect class="pf-part" x="${x}" y="${y}" width="${w}" height="${h}"/>`;
          if (on & 1 || (on && !s.sq)) g += `<rect class="pf-sh" x="${x + 2}" y="${y + 2}" width="${w - 4}" height="${h - 4}" style="fill:${s.sq ? (s.col['p' + i] || SW_A) : this.fillOf(ctx, i, 1)}"/>`;
          if (s.sq && on & 2) g += `<rect class="pf-sh b" x="${x + 2}" y="${y + 2}" width="${w - 4}" height="${h - 4}" style="fill:${SW_B}"/>`;
          if (sel) g += `<rect class="pf-selr" x="${x + 3}" y="${y + 3}" width="${w - 6}" height="${h - 6}"/>`;
          if (!s.sq && s.lab && s.p > 1 && w >= 56) g += `<g class="pc-onsh">${PC.fracSVG(x + w / 2, y + h / 2, 1, s.p, Math.min(Math.max(48, h * 0.15), w * 0.42, 80))}</g>`;
          g += '</g>';
        });
        if (s.sq) { for (let i = 1; i < s.c; i++) g += `<line class="pf-crease" x1="${QX + i * SQ / s.c}" x2="${QX + i * SQ / s.c}" y1="${QY}" y2="${QY + SQ}"/>`; for (let i = 1; i < s.r; i++) g += `<line class="pf-crease" y1="${QY + i * SQ / s.r}" y2="${QY + i * SQ / s.r}" x1="${QX}" x2="${QX + SQ}"/>`; }
        else for (let i = 1; i < s.p; i++) g += `<line class="pf-crease" x1="${X0 + i * L / s.p}" x2="${X0 + i * L / s.p}" y1="${SY}" y2="${SY + SHf(s)}"/>`;
        if (!s.sq && s.line) {
          const LY = LYf(s);
          g += `<g data-line="1"><rect class="w2-hit" x="${X0 - 30}" y="${LY - 40}" width="${L + 60}" height="110" rx="14"/><line class="pf-nl" x1="${X0}" x2="${X0 + L}" y1="${LY}" y2="${LY}"/>`;
          for (let i = 0; i <= s.p; i++) { const x = X0 + i * L / s.p;
            g += `<line class="pf-guide" x1="${x}" x2="${x}" y1="${SY + SHf(s)}" y2="${LY}"/><line class="pf-tick" x1="${x}" x2="${x}" y1="${LY - 16}" y2="${LY + 16}"/>`;
            if (i === 0 || i === s.p) g += `<text class="pc-t" x="${x}" y="${LY + 48}" font-size="40" text-anchor="middle" dominant-baseline="middle">${i ? 1 : 0}</text>`;
            else if (s.p <= 16) g += PC.fracSVG(x, LY + 60, i, s.p, s.p > 10 ? 24 : 32); }
          g += '</g>';
        }
        if (an && an.fade) g = `<g class="pf-fade">${g}</g>`;
      }
      // the grips: drag one over to fold (strip: the right edge; square: the right edge and the bottom edge)
      const gp = this.grips(s);
      gp.forEach(([x, y, d]) => { g += `<g data-grip="${d}" class="pf-grip${ctx.sel && ctx.sel.grip === d ? ' sel' : ''}"><circle class="w2-hit" cx="${x}" cy="${y}" r="${GP + 4}"/><circle class="pf-gc" cx="${x}" cy="${y}" r="32"/>` +
        `${d === 'r' ? W2.arrow(x - 4, y + 12, x - 4, y - 13, { bend: -12, head: 13, w: 4, cls: 'pf-garr' }) : W2.arrow(x + 12, y + 4, x - 13, y + 4, { bend: 12, head: 13, w: 4, cls: 'pf-garr' })}</g>`; });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="${s.sq ? 'Paper square' : 'Paper strip'}">${g}</svg>`;
      size(ctx, W, H);
    },
    grips(s) {
      const fd = this.folded(s), fw = s.sq ? SQ / s.fc : L / s.f, fh = s.sq ? SQ / s.fr : SHf(s);
      if (s.sq) return [[QX + (fd ? fw : SQ) + GP, QY + (fd ? fh : SQ) / 2, 'c'], [QX + (fd ? fw : SQ) / 2, QY + (fd ? fh : SQ) + GP, 'r']];
      return [[X0 + (fd ? fw : L) + GP, SY + SHf(s) / 2, 'c']];
    },
    // ------------------------------------------------------------- parts
    parts: '[data-part], [data-grip], [data-folded], [data-line]',
    partLabel(ctx, el) { const s = ctx.s; if (el.dataset.grip) return el.dataset.grip === 'r' ? 'The bottom edge: fold the other way' : 'The edge: fold the paper'; if (el.dataset.folded) return 'The folded paper'; if (el.dataset.line) return 'The number line';
      const i = +el.dataset.part; return s.sq ? `Part ${i + 1} of ${s.c * s.r}` : `Part ${i + 1}: 1 ${PC.denWord(s.p)}`; },
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-part]'); return c ? 'p' + c.dataset.part : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { const s = ctx.s, i = +id.slice(1); if (!/^p\d+$/.test(id) || i >= s.on.length) return; const a = [...s.on].map(Number);
      if (c) { s.col[id] = c; if (!a[i]) { a[i] = 1; s.on = a.join(''); } } else { delete s.col[id]; a[i] = 0; s.on = a.join(''); } },
    // a tap acts at once (no pop-up): the grip folds the paper in half that way, the folded paper opens, a part is shaded
    // (tap again: rubbed out; a square shades the part's column, its row or the one part, as the gear says)
    tap(ctx, el) {
      TK.closePops(); ctx.sel = null; const s = ctx.s;
      const pt_ = el.closest && el.closest('[data-part]'), gr = el.closest && el.closest('[data-grip]'), fo = el.closest && el.closest('[data-folded]');
      if (gr) { const d = gr.dataset.grip === 'r' ? 'r' : 'c'; return ctx.act(() => this.fold(ctx, 2, d)); }
      if (fo) return ctx.act(() => this.open(ctx));
      if (pt_ && !this.folded(s)) {
        const i = +pt_.dataset.part; if (i >= s.on.length) return;
        if (!s.sq) return ctx.act(() => this.toggle(ctx, i));
        const t = s.tap || 'c';
        return ctx.act(() => t === 'p' ? this.toggle(ctx, i, 1) : this.line(ctx, i, t));
      }
    },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const g = el.closest && el.closest('[data-grip]'); return g ? { grip: g.dataset.grip } : null; },
        over: (ref, p) => { const s = ctx.s, gp = this.grips(s).find(x => x[2] === ref.grip); const far = ref.grip === 'r' ? gp[1] - p[1] : gp[0] - p[0], span = ref.grip === 'r' ? (s.sq ? SQ / s.fr : SHf(s)) : (s.sq ? SQ / s.fc : L / s.f);
          return far > span * 0.4 ? { text: 'Let go to fold it in half', go: true } : { text: 'Drag it over to the other edge' }; },
        drop: (ref, p) => { const s = ctx.s, gp = this.grips(s).find(x => x[2] === ref.grip); const far = ref.grip === 'r' ? gp[1] - p[1] : gp[0] - p[0], span = ref.grip === 'r' ? (s.sq ? SQ / s.fr : SHf(s)) : (s.sq ? SQ / s.fc : L / s.f);
          if (far > span * 0.4) return ctx.act(() => this.fold(ctx, 2, ref.grip === 'r' ? 'r' : 'c')); ctx.draw(); },
        paint: (g, el, first) => { const pp = el.closest && el.closest('[data-part]'); if (!pp || this.folded(ctx.s)) return; const i = +pp.dataset.part, a = [...ctx.s.on].map(Number);
          if (first) { ctx.save(); g.to = a[i] ? 0 : 1; g.seen = {}; } if (g.seen[i]) return; g.seen[i] = 1;
          if (ctx.s.sq) a[i] = g.to ? a[i] | 1 : 0; else a[i] = g.to; if (!a[i]) delete ctx.s.col['p' + i]; ctx.s.on = a.join(''); ctx.draw(); },
        paintEnd: () => ctx.draw(),
      });
    },
    gripC(ctx, d) { const g = this.grips(ctx.s).find(x => x[2] === (d || 'c')); return P2S(ctx, g[0], g[1]); },
    partC(ctx, i) { const r = this.rects(ctx.s)[clamp(i, 0, (ctx.s.sq ? ctx.s.c * ctx.s.r : ctx.s.p) - 1)]; return P2S(ctx, r[0] + r[2] / 2, r[1] + r[3] / 2); },
    help: [
      { demo: 'tap', say: 'Tap the round grip to fold the paper in half. Or drag it over to the other edge.', show: ctx => ({ tap: true, pts: [def.gripC(ctx)] }) },
      { demo: 'tap', say: 'Tap the folded paper to open it. Count the equal parts.', show: ctx => ({ tap: true, pts: [P2S(ctx, ctx.s.sq ? QX + 60 : X0 + 60, ctx.s.sq ? QY + 60 : SY + SHf(ctx.s) / 2)] }) },
      { demo: 'tap', say: 'Tap a part to shade it. Tap it again to rub it out.', show: ctx => ({ tap: true, pts: [def.partC(ctx, 0)] }) },
      { demo: 'paint', say: 'Drag across parts to shade them.', show: ctx => ({ pts: [def.partC(ctx, 0), def.partC(ctx, 2)] }) },
      { demo: 'step', say: 'Use − and + under the picture to fold into more or fewer equal parts.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="p"][data-cd="1"]') || elC(ctx, '[data-cc="c"][data-cd="1"]')] }) },
      { demo: 'field', say: 'Tap the ? to see how much is shaded.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Fold in half, then in half again, then open: "How many equal parts? Count the creases." 3 creases make 4 parts.',
      'Fold the quarters in half: 3 quarters becomes 6 eighths. It is the same amount of paper.',
      'On the line (in the gear): the creases become the marks on a 0 to 1 number line.',
      'Square: shade columns one way and rows the other (A tap shades, in the gear). The overlap is the product (2 thirds of 4 fifths is 8 fifteenths).',
      'Equal parts − / + folds the strip straight into that many parts.'],
    coach: [
      { at: ctx => { const p = def.gripC(ctx); return p && { left: p[0] - 34, top: p[1] - 34, right: p[0] + 34, bottom: p[1] + 34, width: 68, height: 68 }; }, say: 'Tap the grip to fold the paper in half.', side: 'below' },
      { at: ctx => { const r = def.rects(ctx.s)[0]; return R2S(ctx, r[0], r[1], r[2], r[3]); }, say: 'Tap a part to shade it.', side: 'below' },
      HELPBTN],
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    paperfold: ['📄 Paper folding', c => TK.open('paperfold', c)],
  });
})();
