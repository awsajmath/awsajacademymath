/* Kit tool: mixedfrac (Mixed numbers; key fractioncircles = the same tool, circles first). Set-up keys as before:
   { k: 'mixedfrac', whole, num, den (up to 12 parts in a whole; num may be "?"), shape: 'square' | 'circle', show: 'mixed'
   (the mixed number is given, the improper fraction is the question) | 'improper' (the other way) | 'both' } and
   { k: 'fractioncircles', den, shaded } (circles; the shaded fraction is the reading; more than one whole: both readings).
   Rebuild (tools audit 18 Dec, Tim: "Build all of it as shown", 23-mixedfrac-rebuild-before-after.png A-F and
   24-fraction-shapes-before-after.png G-I, mockups/mixedfrac_mock.html).
   A set-up carries ONE number, so the plan comes from the problem (P = probInfo: its text, its answers):
     A  mixed -> improper   ("Convert 2 1/3", a mixed number given): the wholes ringed and counted on in parts (3, 6, 7)
     B  improper -> mixed   ("Write 13/4 as a mixed number"): the parts fill wholes, each whole ringed "1 whole", the rest
     C  add                 ("2 3/4 + 1 2/4", also a whole or a fraction): the two numbers orange and green, the wholes and
                            the parts added; too many parts: a part glides across to fill a new whole
     D  subtract            ("3 1/4 − 1 3/4"): not enough parts: 1 whole is broken into parts (dashed ring), then what is
                            taken away is crossed out
     E  multiply            ("3/5 × 2", "3 × 1 3/8"): equal groups, group 1 orange, group 2 green, packed into wholes
   A plan is offered only when it lands on the problem: its result is one of the problem's answers (when it has any) and the
   set-up's number is in the plan (the result, a number of the sum, or the parts' sum / product). Different denominators
   (1 2/3 + 2 7/9) are put in the set-up's parts first (2/3 = 6/9). Anything else: a mixed number or an improper fraction
   past 1 whole shows the plain plan A or B (the problem names it, or its answers are that number; a problem with + − × ÷
   in it only when its answers are that number); else no Show me.
   Show me (def.demo, the shared frame): 3 steps on the plan's own picture (s.dm), each gliding in from the one before (Web
   Animations; nothing moves with reduced motion); the equation strip: the given numbers yellow, the answer box blue at the
   end, fractions stacked; the last step has a Why line and a plain Class echo (TK.EQ.end).
   Try it (mockup F), 3 steps on a step card in the picture: 1 shade the first number (tap a part, or drag across parts);
   2 add the second number in green / cross out what is taken away / shade the other groups / ring each whole; 3 pick the
   answer under the picture (it goes blue in the box). A problem with no plan: the free tool (tap or drag to shade, the
   mixed number and the improper fraction under it, Parts in a whole and Wholes − / +).
   The shape kit (TK.FS): Bars, Circles, Squares, Triangles, Hexagons in the pill row over the picture (and behind the gear);
   the set-up's shape is the first pick, a teacher's pick is kept and carried to the other fraction tools. Mixed | Improper |
   Both (panel H): Improper numbers every part 1, 2, 3 ...; Mixed labels each full whole "1 whole", then the part; Both shows
   both, with the two sentences. The maths and the steps are the same in every shape. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1; if (!TK || !W1) return;
  const { clamp, num, NS, P2S, HELPBTN, elC, size, fracHTML, parseNum, esc } = TK.util;
  const FS = TK.FS, FJ = TK.FJ, EQ0 = TK.EQ;
  // the equation strip's parts with stacked fractions (HTML): a given number yellow, the answer box (blue when filled)
  const EQ = { g: h => `<span class="eq-g">${h}</span>`, a: (h, on) => on ? `<span class="eq-a">${h}</span>` : EQ0.a('', false), op: EQ0.op };
  const RMQ = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  // Tim's colours: the two numbers orange and green, the answer only blue, crossed-out parts pale with a brown cross
  const C = { o: '#F6B26B', oe: '#C77A1E', g: '#93C47D', ge: '#4E8A35', bl: '#1565C0', bk: '#0D47A1', x: '#FBE3C9', xe: '#E2B98A', xs: '#B4530A', w: '#fff', we: '#C9C2B4', mut: '#6B6158', ink: '#1A1614', hl: '#E3EEFF', q: '#B4530A' };
  const FILL = { o: [C.o, C.oe], g: [C.g, C.ge], x: [C.x, C.xe], w: [C.w, C.we], b: ['#BBD3F5', C.bl] };
  if (!document.getElementById('tk-css-mixedfrac')) {
    const st = document.createElement('style'); st.id = 'tk-css-mixedfrac';
    st.textContent = `.wyt .mf-mat { fill: var(--paper, #F6F3EC); stroke: var(--line, #E5DED1); stroke-width: 2; }
.wyt .mf-t { pointer-events: none; }
.wyt [data-part] { cursor: pointer; }
.wyt .mf-card { fill: #EEF4FF; } .wyt .mf-cardbar { fill: ${C.bl}; }
.wyt[data-tool="mixedfrac"] [data-ck="pick"] .wy-seg button { font-size: calc(28px * var(--z)); font-weight: 700; min-width: 96px; justify-content: center; color: var(--ink); }
.wyt[data-tool="mixedfrac"] [data-ck="pick"] .wy-seg button[aria-pressed="true"] { color: ${C.bl}; }
.wyt.narrow.dmstack.wy-hasdm:not(.wy-dmon)[data-tool="mixedfrac"] .wy-mrow { flex-wrap: wrap; }
.wyt.narrow.dmstack.wy-hasdm:not(.wy-dmon)[data-tool="mixedfrac"] .wy-eqn { flex-basis: auto; min-width: 0; }
.wyt[data-tool="mixedfrac"] .wy-eqn .fr { font-size: .62em; }
`;
    document.head.appendChild(st);
  }

  /* ---------------- numbers. A number N: { w, n, d } (w wholes and n of d parts); c(N, D) its parts in D-ths */
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  const gcd = (a, b) => b ? gcd(b, a % b) : Math.abs(a);
  const U = (d, n) => FJ.unit(d, n);
  const pl = (n, w) => n + ' ' + w + (n === 1 ? '' : 's');
  const wh = n => n === 1 ? '1 whole' : n + ' wholes';
  const cOf = (N, D) => (N.w * N.d + N.n) * (D / N.d);
  const val = N => N.w + N.n / N.d;
  // c parts of D as the class writes it: 2 1/3, 7/3 (improper), 3, 1/3
  const mxT = (c, d) => { const w = Math.floor(c / d), r = c % d; return r ? (w ? w + ' ' : '') + r + '/' + d : String(w); };
  const imT = (c, d) => d === 1 ? String(c) : c + '/' + d;
  const mxH = (c, d) => { const w = Math.floor(c / d), r = c % d; return r ? (w ? w + '&#8202;' : '') + fracHTML(r, d) : String(w); };
  const imH = (c, d) => c % d === 0 && c ? fracHTML(c, d) : fracHTML(c, d);
  const nT = N => N.form === 'int' ? String(N.w) : N.form === 'frac' ? N.n + N.w * N.d + '/' + N.d : (N.w ? N.w + ' ' : '') + N.n + '/' + N.d;
  const nH = N => N.form === 'int' ? String(N.w) : N.form === 'frac' ? fracHTML(N.n + N.w * N.d, N.d) : (N.w ? N.w + '&#8202;' : '') + fracHTML(N.n, N.d);
  const near = (a, b) => Math.abs(a - b) < 1e-6;
  // an operand as written: "2 3/4", "13/4", "2"
  function readN(t) {
    t = String(t).trim();
    let m = t.match(/^(\d{1,2})\s+(\d{1,2})\/(\d{1,2})$/); if (m && +m[3] >= 1 && +m[2] < +m[3]) return { w: +m[1], n: +m[2], d: +m[3], form: 'mixed' };
    m = t.match(/^(\d{1,3})\/(\d{1,2})$/); if (m && +m[2] >= 1) return { w: Math.floor(+m[1] / +m[2]), n: +m[1] % +m[2], d: +m[2], form: 'frac' };
    m = t.match(/^(\d{1,2})$/); if (m) return { w: +m[1], n: 0, d: 1, form: 'int' };
    return null;
  }
  const OPND = '(\\d{1,2}\\s+\\d{1,2}\\s*\\/\\s*\\d{1,2}|\\d{1,3}\\s*\\/\\s*\\d{1,2}|\\d{1,2})';
  // the problem's sum: the first "a op b" with a fraction or mixed number in it ("Find 2 1/5 + 3 3/5", "3 × 1 3/8")
  function readOp(text) {
    const t = String(text || '').replace(/[−–]/g, '-').replace(/\s*\/\s*/g, '/');
    const re = new RegExp('(?<![\\d/,]|\\d\\.)' + OPND + '\\s*([+\\-×x])\\s*' + OPND + '(?![\\d/]|[.,]\\d)', 'g');
    let m;
    while ((m = re.exec(t))) {
      const a = readN(m[1].replace(/\s+/g, ' ')), b = readN(m[3].replace(/\s+/g, ' ')), op = m[2] === 'x' ? '×' : m[2];
      re.lastIndex = m.index + 1;
      if (!a || !b || (a.form === 'int' && b.form === 'int')) continue;
      if (op === '×' && a.form !== 'int' && b.form !== 'int') continue;
      return { a, b, op: op === '-' ? '−' : op };
    }
    return null;
  }
  // a story with 2 amounts and no sum written in it ("A jug has 2 1/5 L. Ali drinks 4/5 L."): the answer tells if they are added or taken away
  function readStory(text, ans) {
    const t = String(text || '').replace(/\s*\/\s*/g, '/'); if (!ans.length || /[=<>×÷+−–]| - /.test(t)) return null;
    const N = [...t.matchAll(new RegExp('(?<![\\d/,.])' + OPND + '(?![\\d/]|[.,]\\d)', 'g'))].map(m => readN(m[1].replace(/\s+/g, ' '))).filter(Boolean);
    if (N.length !== 2 || N.every(x => x.form === 'int')) return null;
    const [a, b] = N, is = v => ans.some(x => near(x, v)), add = is(val(a) + val(b)), sub = is(val(a) - val(b));
    return add === sub ? null : { a, b, op: add ? '+' : '−' };
  }
  // "Convert 2 1/3", "Write 13/4 as a mixed number", "2 3/8 to an improper fraction": the number to convert
  function readConv(text) {
    const t = String(text || '').replace(/\s*\/\s*/g, '/');
    const m = t.match(new RegExp('\\b(?:convert|write|change)\\s+' + OPND + '(?![\\d/])', 'i'));
    if (!m) return null;
    // "Write 9 fourths (quarters) as a mixed number": a whole number then a part word is that many parts
    const w = t.slice(m.index + m[0].length).match(/^\s+(halves|thirds|fourths|quarters|fifths|sixths|sevenths|eighths|ninths|tenths|elevenths|twelfths)\b/i);
    if (w && /^\d+$/.test(m[1].trim())) return readN(m[1].trim() + '/' + (['halves', 'thirds', 'fourths', 'fifths', 'sixths', 'sevenths', 'eighths', 'ninths', 'tenths', 'elevenths', 'twelfths'].indexOf(w[1].toLowerCase().replace('quarters', 'fourths')) + 2));
    return readN(m[1].replace(/\s+/g, ' '));
  }
  const lcm = (a, b) => a / gcd(a, b) * b;

  /* ---------------- the pictures. A picture V: { groups: [{ lab, lc, wh: [{ c: 'ooow' (a code a part), ring: 1 (blue) |
     2 (blue dashed), lab, lc, left, nums: [..], ids: { i: id } }] }], d, notes: [{ t, c }], legend: [[code, text]], arrow:
     [fromId, toId] }. Codes: o orange, g green, x crossed out, w white, b blue. Every part has a data-id (the glide). */
  let DW = 1000;
  const setDW = rm => { DW = rm && rm.w > 40 ? clamp(Math.round(rm.w * 1.55), 660, 1000) : 1000; };
  const T = (id, x, y, t, fs, fill, o = {}) => `<text${id ? ` data-id="${id}"` : ''} class="mf-t" x="${(+x).toFixed(1)}" y="${(+y).toFixed(1)}" text-anchor="${o.a || 'middle'}" dominant-baseline="middle" font-size="${Math.round(fs)}" font-weight="${o.w || 700}" fill="${fill}">${esc(t)}</text>`;
  const colr = c => c === 'b' ? C.bl : c === 'm' ? C.mut : c === 'o' ? C.oe : c === 'g' ? C.ge : c === 'q' ? C.q : C.ink;
  // a fraction label "1/3" stacked, else plain text
  function labT(id, x, y, t, fs, fill, a = 'middle') {
    const m = String(t).match(/^(\d+ )?(\d+)\/(\d+)$/);
    if (!m) return T(id, x, y, t, fs, fill, { a });
    const f = fs * 0.78, fw = Math.max(m[2].length, m[3].length) * f * 0.62 + 6, ww = m[1] ? m[1].trim().length * fs * 0.62 + 6 : 0, tot = ww + fw;
    const x0 = a === 'start' ? x : a === 'end' ? x - tot : x - tot / 2, fx = x0 + ww + fw / 2;
    return `<g${id ? ` data-id="${id}"` : ''} pointer-events="none">${m[1] ? T('', x0, y, m[1].trim(), fs, fill, { a: 'start' }) : ''}${T('', fx, y - f * 0.6, m[2], f, fill)}<line x1="${(fx - fw / 2 + 2).toFixed(1)}" x2="${(fx + fw / 2 - 2).toFixed(1)}" y1="${y.toFixed(1)}" y2="${y.toFixed(1)}" stroke="${fill}" stroke-width="${Math.max(2.5, f * 0.09).toFixed(1)}" stroke-linecap="round"/>${T('', fx, y + f * 0.64, m[3], f, fill)}</g>`;
  }
  function noteT(notes, cx, y0, maxW, fs0) {
    let g = '', y = y0; const L = (notes || []).filter(n => n && n.t);
    L.forEach(n => { let fs = fs0; while (fs > 18 && n.t.length * fs * 0.53 > maxW) fs -= 1; g += T('note' + (y - y0), cx, y, n.t, fs, colr(n.c), { w: n.c === 'b' || n.c === 'k' ? 700 : 500 }); y += fs * 1.35; });
    return g;
  }
  const noteH = (notes, fs) => (notes || []).filter(n => n && n.t).length * fs * 1.35;
  /* lay out the groups in the box: bars one whole a row (a second column past 5), the other shapes in rows of shapes.
     -> { cells: [{ g, k, x, y, w, h }], glab: [{ g, x, y }] } */
  function layout(V, shape, bx) {
    const G = V.groups.length, nw = V.groups.map(g => g.wh.length), gl = V.groups.some(g => g.lab) ? 40 : 0;
    const anyL = V.groups.some(g => g.wh.some(w => w.left)), anyR = V.groups.some(g => g.wh.some(w => w.lab));
    const out = { cells: [], glab: [] }, by = bx.y + gl, bh = bx.h - gl, gap = G > 1 ? 56 : 0;
    if (shape === 'bar') {
      const LL = anyL ? 76 : 0, RL = anyR ? Math.max(70, Math.min(190, Math.max(...V.groups.flatMap(g => g.wh.map(w => String(w.lab || '').length))) * 15 + 34)) : 0;
      const gw = (bx.w - (G - 1) * gap) / G, cg = 18;
      // columns of bars: as many as make the bars biggest in this room (a short, wide room puts the wholes side by side)
      const fitC = c => { const cols = nw.map(n => Math.max(1, Math.min(n, c))), rows = Math.max(...nw.map((n, i) => Math.ceil(n / cols[i])), 1);
        const bhh = Math.min(84, bh / (rows + (rows - 1) * 0.32)), bw = Math.min(560, ...cols.map(k => (gw - LL - RL - (k - 1) * (cg + RL + LL)) / k));
        return { cols, rows, bhh, sc: Math.min(bhh * 5, bw) + (c === 1 ? 4 : 0) - (bw < 150 ? 999 : 0) }; };
      let fc = fitC(1); for (let c = 2; c <= 3; c++) { const t = fitC(c); if (t.sc > fc.sc + 8) fc = t; }
      const { cols, rows } = fc, bhh = fc.bhh, rg = bhh * 0.32;
      const blockH = rows * bhh + (rows - 1) * rg, y0 = by + Math.max(0, (bh - blockH) / 2);
      V.groups.forEach((gr, gi) => {
        const x0 = bx.x + gi * (gw + gap), bw = Math.min(560, (gw - LL - RL - (cols[gi] - 1) * (cg + RL + LL)) / cols[gi]), used = cols[gi] * (LL + bw + RL) + (cols[gi] - 1) * cg, xs = x0 + (gw - used) / 2;
        out.glab.push({ g: gi, x: xs + LL + bw / 2, y: bx.y + gl / 2 + 2 });
        gr.wh.forEach((w, k) => { const col = k % cols[gi], row = Math.floor(k / cols[gi]);
          out.cells.push({ g: gi, k, x: xs + col * (LL + bw + RL + cg) + LL, y: y0 + row * (bhh + rg), w: bw, h: bhh, bar: true }); });
      });
      return out;
    }
    // shapes: per[g] shapes a row in each group, the biggest cell that fits
    const lab = anyL || anyR ? 40 : 6, cg = 16;
    let best = null;
    const tryPer = per => {
      const rows = Math.max(...per.map((p, i) => Math.ceil(nw[i] / p)), 1), tc = per.reduce((a, b) => a + b, 0);
      const cs = Math.min((bx.w - (G - 1) * gap - (tc - G) * cg) / tc, (bh - rows * lab - (rows - 1) * cg) / rows, 230);
      if (!best || cs > best.cs + 0.5) best = { cs, per: per.slice(), rows };
    };
    if (G === 1) for (let p = 1; p <= nw[0]; p++) tryPer([p]);
    else if (G === 2) for (let p = 1; p <= nw[0]; p++) for (let q = 1; q <= nw[1]; q++) tryPer([p, q]);
    else tryPer(nw.map(n => n));
    const { cs, per, rows } = best, gws = per.map(p => p * cs + (p - 1) * cg), tot = gws.reduce((a, b) => a + b, 0) + (G - 1) * gap;
    const blockH = rows * (cs + lab) + (rows - 1) * cg, y0 = by + Math.max(0, (bh - blockH) / 2);
    let x = bx.x + (bx.w - tot) / 2;
    V.groups.forEach((gr, gi) => {
      out.glab.push({ g: gi, x: x + gws[gi] / 2, y: bx.y + gl / 2 + 2 });
      gr.wh.forEach((w, k) => out.cells.push({ g: gi, k, x: x + (k % per[gi]) * (cs + cg), y: y0 + Math.floor(k / per[gi]) * (cs + lab + cg), w: cs, h: cs, lab }));
      x += gws[gi] + gap;
    });
    return out;
  }
  // a cross on a part (a crossed-out part)
  function crossOn(P, p, bar) {
    if (bar) { const xs = p.poly.map(q => q[0]), ys = p.poly.map(q => q[1]), x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys), m = Math.min(10, (x1 - x0) * 0.18);
      return `<path d="M${x0 + m} ${y0 + m}L${x1 - m} ${y1 - m}M${x1 - m} ${y0 + m}L${x0 + m} ${y1 - m}" stroke="${C.xs}" stroke-width="4" stroke-linecap="round" pointer-events="none"/>`; }
    const r = Math.max(6, Math.min(22, Math.sqrt(FS.area(p.poly)) * 0.32)), [cx, cy] = p.c;
    return `<path d="M${cx - r} ${cy - r}L${cx + r} ${cy + r}M${cx + r} ${cy - r}L${cx - r} ${cy + r}" stroke="${C.xs}" stroke-width="4" stroke-linecap="round" pointer-events="none"/>`;
  }
  /* the view (Mixed | Improper | Both) on a picture: Improper numbers every counted part (orange or green), Mixed labels each
     full whole "1 whole" and the part left; Both: both, with the two sentences */
  function withView(V, view) {
    if (!view) return V;
    const X = JSON.parse(JSON.stringify(V)), d = X.d;
    let tot = 0;
    X.groups.forEach(gr => {
      let k = 0;
      gr.wh.forEach(w => {
        const on = [...w.c].map(ch => ch === 'o' || ch === 'g' || ch === 'b');
        if (view !== 'mixed') w.nums = on.map(x => (x ? ++k : null));
        else w.nums = null;
        const n = on.filter(Boolean).length;
        if (view !== 'improper') { w.lab = n === d ? '1 whole' : n ? n + '/' + d : ''; w.lc = 'b'; w.left = ''; }
        else { w.lab = ''; w.left = ''; }
        tot += n;
      });
    });
    if (view === 'both' && X.groups.length === 1) { const W0 = FS.words(tot, d); X.notes = [{ t: W0.mixed, c: 'b' }, { t: W0.improper, c: 'k' }]; X.both = 1; }
    else if (view !== 'both') X.notes = (X.notes || []).slice(0, 1);
    return X;
  }
  // the picture as svg in a box of DW x H (y0: the room's top; cardH: the step card's room at the bottom); pos: each part's centre
  function render(V, H, shape, o = {}) {
    const nt = V.notes && (H >= 340 || (V.both && H >= 220)) && !o.noNotes ? V.notes : null, nfs = DW < 800 ? 26 : 28, bot = (nt ? noteH(nt, nfs) + 18 : 10) + (o.cardH || 0);
    const leg = V.legend && V.legend.length ? 44 : 0;
    const bx = { x: 26, y: 14 + leg, w: DW - 52, h: H - 14 - leg - bot - 6 }, L = layout(V, shape, bx), pos = {};
    let g = '';
    if (leg) { const n = V.legend.length, step = Math.min(300, (DW - 80) / n); V.legend.forEach(([cd, t], i) => { const x = DW / 2 - (n * step) / 2 + i * step + 20, f = FILL[cd] || FILL.o;
      g += `<rect data-id="lg${i}" x="${x}" y="${14}" width="26" height="26" rx="6" fill="${f[0]}" stroke="${f[1]}" stroke-width="3" pointer-events="none"/>` + T('lgt' + i, x + 36, 28, t, 24, cd === 'g' ? C.ge : C.oe, { a: 'start' }); }); }
    L.glab.forEach(q => { const gr = V.groups[q.g]; if (gr.lab) g += labT('gl' + q.g, q.x, q.y, gr.lab, 28, colr(gr.lc || (q.g ? 'g' : 'o'))); });
    L.cells.forEach(cl => {
      const gr = V.groups[cl.g], w = gr.wh[cl.k], d = V.d;
      const pad = cl.bar ? 0 : 6, P = FS.parts(shape, d, cl.x + pad, cl.y + pad, cl.w - 2 * pad, cl.h - 2 * pad);
      const sw = d > 16 ? 2 : 3;
      P.parts.forEach((p, i) => {
        const ch = w.c[i] || 'w', f = FILL[ch] || FILL.w, id = (w.ids && w.ids[i]) || `p${cl.g}_${cl.k}_${i}`;
        const hit = o.hit ? ` data-part="${o.hit(cl.g, cl.k, i)}"` : '';
        g += `<g data-id="${id}"${hit}><path d="${p.path}" fill="${(w.fill && w.fill[i]) || f[0]}" stroke="${f[1]}" stroke-width="${sw}" stroke-linejoin="round"/>${ch === 'x' ? crossOn(P, p, cl.bar) : ''}</g>`;
        pos[id] = p.c;
        if (w.nums && w.nums[i] != null) { const fs = clamp(Math.sqrt(FS.area(p.poly)) * 0.42, 15, 34); g += T(`n${cl.g}_${cl.k}_${i}`, p.c[0], p.c[1] + 1, String(w.nums[i]), fs, C.ink); }
      });
      g += `<path d="${P.edge}" fill="none" stroke="${C.ink}" stroke-width="${cl.bar ? 3.5 : 3.5}" stroke-linejoin="round" pointer-events="none"/>`;
      if (w.ring) { const bb = P.bb, m = cl.bar ? clamp(bb.h * 0.15, 2.5, 7) : 7;   // a thin bar's ring keeps off the next bar's
        g += `<rect data-id="r${cl.g}_${cl.k}" x="${(bb.x - m).toFixed(1)}" y="${(bb.y - m).toFixed(1)}" width="${(bb.w + 2 * m).toFixed(1)}" height="${(bb.h + 2 * m).toFixed(1)}" rx="${cl.bar ? 10 : 18}" fill="none" stroke="${C.bl}" stroke-width="${(w.ring === 2 ? 3.5 : 5) * (cl.bar ? clamp(bb.h / 40, 0.55, 1) : 1)}"${w.ring === 2 ? ' stroke-dasharray="10 7"' : ''} pointer-events="none"/>`; }
      if (o.whole) g += `<rect data-whole="${cl.k}" x="${cl.x}" y="${cl.y}" width="${cl.w}" height="${cl.h}" fill="transparent" pointer-events="none"/>`;
      const fsL = cl.bar ? clamp(cl.h * 0.42, 22, 32) : 26;
      if (cl.bar) {
        if (w.left) g += labT(`lf${cl.g}_${cl.k}`, cl.x - 16, cl.y + cl.h / 2, w.left, fsL * 0.9, C.mut, 'end');
        if (w.lab) g += labT(`lb${cl.g}_${cl.k}`, cl.x + cl.w + 18, cl.y + cl.h / 2, w.lab, fsL, colr(w.lc || 'b'), 'start');
      } else {
        const t = w.lab || w.left; if (t) g += labT(`lb${cl.g}_${cl.k}`, cl.x + cl.w / 2, cl.y + cl.h + cl.lab / 2 + 2, t, fsL, w.lab ? colr(w.lc || 'b') : C.mut);
      }
    });
    if (V.arrow && pos[V.arrow[0]] && pos[V.arrow[1]]) {
      const [a, b] = [pos[V.arrow[0]], pos[V.arrow[1]]], mx = (a[0] + b[0]) / 2, my = Math.max(a[1], b[1]) + 46;
      g += `<path data-id="arw" d="M${a[0].toFixed(1)} ${(a[1] + 14).toFixed(1)} Q ${mx.toFixed(1)} ${my.toFixed(1)} ${b[0].toFixed(1)} ${(b[1] + 16).toFixed(1)}" fill="none" stroke="${C.bl}" stroke-width="3.5" stroke-dasharray="8 6" marker-end="url(#mfar)" pointer-events="none"/>`;
    }
    const defs = `<defs><marker id="mfar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="${C.bl}"/></marker></defs>`;
    if (nt) g += noteT(nt, DW / 2, H - (o.cardH || 0) - 8 - noteH(nt, nfs) + nfs * 0.62, DW - 80, nfs);
    return { g: defs + g, pos };
  }
  const svgOf = (g, H, lab) => `<svg viewBox="0 0 ${DW} ${H}" xmlns="${NS}" role="img" aria-label="${esc(lab || 'Fraction pieces')}"><rect class="mf-mat" x="6" y="4" width="${DW - 12}" height="${H - 8}" rx="18"/>${g}</svg>`;
  // one step to the next: a new part fades in, a part that changed fades in again, a part that moved glides across
  function morph(ctx, V0, V1, again) {
    const svg = ctx.svg(), H = ctx._dmH, shape = ctx._dmShape; if (!svg || !H || !Element.prototype.animate || RMQ()) return null;
    if (!again) ctx._dmRe = { until: performance.now() + 1200, key: JSON.stringify(V1) + shape, A: V0, B: V1 };
    const view = ctx._fsView || null, R0 = render(withView(V0, view), H, shape), R1 = render(withView(V1, view), H, shape);
    const sig = {}; const tmp = document.createElement('div'); tmp.innerHTML = svgOf(R0.g, H);
    tmp.querySelectorAll('[data-id]').forEach(el => { sig[el.dataset.id] = el.outerHTML; });
    const an = [], go = (el, kf, o) => { try { an.push(el.animate(kf, Object.assign({ duration: 450, easing: 'cubic-bezier(.3,.7,.25,1)', fill: 'backwards' }, o))); } catch (e) { /* no animation */ } };
    const late = /^(r\d|note|lb|lf|arw|n\d)/;
    let k = 0;
    svg.querySelectorAll('[data-id]').forEach(el => {
      const id = el.dataset.id, a = R0.pos[id], b = R1.pos[id];
      if (a && b && Math.hypot(a[0] - b[0], a[1] - b[1]) > 3) { go(el, [{ transform: `translate(${a[0] - b[0]}px,${a[1] - b[1]}px)` }, { transform: 'none' }], { delay: 350, duration: 900 }); return; }
      if (sig[id] === el.outerHTML || late.test(id)) return;
      const was = sig[id] != null;
      go(el, [{ opacity: was ? 0.35 : 0 }, { opacity: 1 }], { delay: 100 + Math.min(14, k++) * 45, duration: 380 });
    });
    const after = 100 + Math.min(14, k) * 45 + 400;
    svg.querySelectorAll('[data-id]').forEach(el => {
      const id = el.dataset.id; if (sig[id] === el.outerHTML || !late.test(id)) return;
      go(el, [{ opacity: 0 }, { opacity: 1 }], { delay: Math.max(after, id === 'arw' ? 1200 : 0) + (/^note/.test(id) ? 250 : 0), duration: 450 });
    });
    return { stop: () => an.forEach(x => { try { x.finish(); } catch (e) { /* */ } }) };
  }
  const frameSteps = list => list.map((x, i) => {
    const j = JSON.stringify(x.D), prev = i ? list[i - 1].D : null;
    // a mixed number never breaks over two lines (2 5/4): a no-break space between its whole and its fraction
    return { say: x.say.replace(/(\d) (\d+\/\d+)/g, '$1\u00A0$2'), run: S => { S.dm = JSON.parse(j); }, anim: prev ? ctx => morph(ctx, prev, x.D) : null };
  });

  /* ---------------- the plans */
  const Oo = x => `<span class="dm-o">${esc(x)}</span>`, Gg = x => `<span class="dm-g">${esc(x)}</span>`, Aa = x => `<span class="dm-a">${esc(x)}</span>`, B = x => `<b>${esc(x)}</b>`;
  // c parts of d as wholes, from part `from` (the first whole's parts before it are empty): codes per whole
  function packed(list, d, nW) {
    // list: [[code, count], ...] laid end to end from the first part
    const out = Array.from({ length: nW }, () => Array(d).fill('w')); let at = 0;
    list.forEach(([cd, n]) => { for (let i = 0; i < n; i++, at++) { const k = Math.floor(at / d); if (k < nW) out[k][at % d] = cd; } });
    return out.map(a => a.join(''));
  }
  const whOf = codes => codes.map(c => ({ c }));
  function planA(N, D) {     // mixed -> improper: count on in parts
    const c = cOf(N, D), w = Math.floor(c / D), r = c % D, nW = Math.max(1, Math.ceil(c / D));
    const code = packed([['o', w * D], ['g', r]], D, nW), runs = [];
    for (let k = 1; k <= w; k++) runs.push(k * D);
    const base = { d: D, groups: [{ wh: code.map((cd, k) => ({ c: cd, left: k < w ? '1' : r + '/' + D })) }] };
    const V1 = Object.assign({}, base, { notes: [{ t: `${wh(w)}${r ? ` and ${r} ${U(D, r)}` : ''}.`, c: 'm' }] });
    const st = [{ say: `Make ${Oo(mxT(c, D))}: ${wh(w)}${r ? ` and ${Gg(r + ' ' + U(D, r))}` : ''}.`, D: V1 }];
    const V2 = JSON.parse(JSON.stringify(base)); V2.groups[0].wh.forEach((x, k) => { if (k < w) { x.ring = 1; x.lab = String(runs[k]); x.lc = 'b'; } });
    V2.notes = [{ t: `Each whole is ${D} ${U(D, D)}. Count on: ${runs.join(', ')}.`, c: 'm' }];
    st.push({ say: `Each whole is ${D} ${U(D, D)}. Count on in ${U(D, 2)}: ${runs.join(', ')}.`, D: V2 });
    const V3 = JSON.parse(JSON.stringify(V2)); if (r) { const x = V3.groups[0].wh[w]; x.lab = String(c); x.lc = 'b'; }
    V3.notes = [{ t: r ? `Each whole is ${D} ${U(D, D)}. Count on: ${runs.join(', ')}, then ${r} more.` : `${wh(w)} is ${c} ${U(D, c)}.`, c: 'm' }];
    const seq = runs.concat(r ? [c] : []).join(', ');
    st.push({ say: `${seq}. So ${mxT(c, D)} = ${Aa(c + ' ' + U(D, c))} = ${Aa(imT(c, D))}.` + TK.EQ.end(`Each whole is ${D} ${U(D, D)}: count on ${D} at a time${r ? `, then the ${U(D, 2)} left` : ''}.`, `${B(w)} ${w === 1 ? 'whole is' : 'wholes are'} ${B(w * D)} ${U(D, w * D)}${r ? `, plus ${B(r)} ${U(D, r)} is ${B(c)} ${U(D, c)}` : ''}.`), D: V3 });
    return { kind: 'A', st, eq: done => [EQ.g(mxH(c, D)), EQ.op('='), EQ.a(imH(c, D), done)], ans: { c, d: D, form: 'improper' }, tr: { kind: 'A', d: D, nW, a: c } };
  }
  function planB(N, D) {     // improper -> mixed: ring each whole
    const c = cOf(N, D), w = Math.floor(c / D), r = c % D, nW = Math.max(1, Math.ceil(c / D));
    const V1 = { d: D, groups: [{ wh: whOf(packed([['o', c]], D, nW)) }], notes: [{ t: `${c} ${U(D, c)}.`, c: 'm' }] };
    const st = [{ say: `Make ${Oo(imT(c, D))}: ${c} ${U(D, c)}.`, D: V1 }];
    const V2 = { d: D, groups: [{ wh: packed([['o', w * D], ['g', r]], D, nW).map((cd, k) => k < w ? { c: cd, ring: 1, lab: '1 whole', lc: 'b' } : { c: cd, lab: r + '/' + D, lc: 'g' }) }],
      notes: [{ t: `Ring ${D} ${U(D, D)} for each whole. ${wh(w)}${r ? `, ${r} ${U(D, r)} left` : ''}.`, c: 'm' }] };
    st.push({ say: `${D} ${U(D, D)} make 1 whole. Ring each whole: ${wh(w)}${r ? `, ${Gg(r + ' ' + U(D, r))} left` : ''}.`, D: V2 });
    const V3 = Object.assign({}, V2, { notes: [{ t: `${wh(w)}${r ? ` and ${r} ${U(D, r)}` : ''}: ${mxT(c, D)}.`, c: 'b' }] });
    st.push({ say: `${c} ÷ ${D} = ${w}${r ? `, ${r} left over` : ''}. So ${imT(c, D)} = ${Aa(mxT(c, D))}.` + TK.EQ.end(`${D} ${U(D, D)} make 1 whole: ${wh(w)} ${w === 1 ? 'uses' : 'use'} ${w * D} ${U(D, w * D)}${r ? `, and ${r} ${U(D, r)} ${r === 1 ? 'is' : 'are'} left` : ''}.`, `${B(c)} ${U(D, c)} ${c === 1 ? 'is' : 'is'} ${B(w)} ${w === 1 ? 'whole' : 'wholes'}${r ? ` and ${B(r)} ${U(D, r)}` : ''}.`), D: V3 });
    return { kind: 'B', st, eq: done => [EQ.g(imH(c, D)), EQ.op('='), EQ.a(mxH(c, D), done)], ans: { c, d: D, form: 'mixed' }, tr: { kind: 'B', d: D, nW, a: c } };
  }
  // the words for converting a fraction into the plan's parts ("2/3 = 6/9")
  const convSay = (L, D) => { const x = L.filter(N => N.d !== D && N.n).map(N => `${N.n}/${N.d} = ${N.n * D / N.d}/${D}`); return x.length ? ` In ${U(D, 2)}: ${x.join(', ')}.` : ''; };
  function planC(a, b, D, ex) {   // add
    const ca = cOf(a, D), cb = cOf(b, D), c = ca + cb, wa = Math.floor(ca / D), ra = ca % D, wb = Math.floor(cb / D), rb = cb % D;
    const nA = Math.max(1, Math.ceil(ca / D)), nB = Math.max(1, Math.ceil(cb / D)), carry = ra + rb >= D && ra > 0 && rb > 0, wAll = Math.floor(c / D), rAll = c % D;
    const gA = packed([['o', ca]], D, nA), gB = packed([['g', cb]], D, nB);
    const base = { d: D, groups: [{ lab: mxT(ca, D), lc: 'o', wh: whOf(gA) }, { lab: mxT(cb, D), lc: 'g', wh: whOf(gB) }] };
    const st = [{ say: `Make ${Oo(nT(a))} and ${Gg(nT(b))}.${convSay([a, b], D)}`, D: Object.assign({}, base, { notes: [{ t: 'Add the wholes, then the parts.', c: 'm' }] }) }];
    const pS = `${ra}/${D} + ${rb}/${D} = ${ra + rb}/${D}`, pS2 = ra + rb > D ? `${pS} = ${mxT(ra + rb, D)}` : pS;
    const V2 = JSON.parse(JSON.stringify(base));
    V2.notes = [{ t: `Wholes: ${wa} + ${wb} = ${wa + wb}.   Parts: ${ra && rb ? pS2 : ra ? ra + '/' + D : rb ? rb + '/' + D : '0'}.`, c: 'k' }];
    const s2 = rb || ra ? (ra && rb ? `Add the wholes: ${wa} + ${wb} = ${wa + wb}. Add the parts: ${pS}.` : `Add the wholes: ${wa} + ${wb} = ${wa + wb}. The parts stay ${(ra || rb)}/${D}.`) : `Add the wholes: ${wa} + ${wb} = ${wa + wb}.`;
    st.push({ say: s2, D: V2 });
    // the last step: green parts move into the orange whole that is not full (a new whole when there are too many)
    const V3 = JSON.parse(JSON.stringify(V2)), mv = ra > 0 && rb > 0 ? Math.min(rb, D - ra) : 0;
    if (mv) {
      const A = V3.groups[0].wh[nA - 1], Bw = V3.groups[1].wh[nB - 1], ids = {}, idsB = {};
      for (let i = 0; i < mv; i++) { const ia = ra + i, ib = rb - mv + i; ids[ia] = 'mv' + i; idsB[ib] = '';
        A.c = A.c.slice(0, ia) + 'g' + A.c.slice(ia + 1); Bw.c = Bw.c.slice(0, ib) + 'w' + Bw.c.slice(ib + 1); }
      A.ids = ids;
      // the same parts were in the green whole the step before: their ids move with them (the glide)
      const prevB = V2.groups[1].wh[nB - 1]; prevB.ids = {}; for (let i = 0; i < mv; i++) prevB.ids[rb - mv + i] = 'mv' + i;
      if (carry) A.ring = 1;
      V3.groups[1].wh.forEach((x, k) => { if (x.c.split('').every(q => q === 'g')) x.ring = 1; });
      V3.arrow = [`p1_${nB - 1}_${rb - mv}`, 'mv0'];
    }
    V3.groups[0].wh.forEach(x => { if (x.c.split('').every(q => q !== 'w')) x.ring = 1; });
    V3.groups[1].wh.forEach(x => { if (x.c.split('').every(q => q === 'g')) x.ring = 1; });
    const res = mxT(c, D);
    V3.notes = [V2.notes[0], { t: carry ? `${mv} ${U(D, mv)} ${mv === 1 ? 'moves' : 'move'} across to fill a new whole.` : mv ? `The ${U(D, 2)} go together: ${res}.` : `${res}.`, c: 'm' }];
    const why = `Add the wholes, then the parts.${carry ? ` ${ra + rb} ${U(D, ra + rb)} make 1 whole and ${rAll} ${U(D, rAll)}.` : ''}`;
    const say3 = carry ? `${ra + rb} ${U(D, ra + rb)} make 1 whole${rAll ? ` and ${rAll} ${U(D, rAll)}` : ''}. ${wa + wb} + 1 = ${wAll}, so the answer is ${Aa(res)}.`
      : `${wa + wb ? `${wh(wa + wb)}` : ''}${wa + wb && rAll ? ' and ' : ''}${rAll ? `${rAll} ${U(D, rAll)}` : ''}: the answer is ${Aa(res)}.`;
    st.push({ say: say3 + TK.EQ.end(why, carry ? `Too many parts? ${B(D)} ${U(D, D)} make a new whole.` : `${B(nT(a))} plus ${B(nT(b))} is ${B(res)}.`), D: V3 });
    return { kind: 'C', st, eq: done => [EQ.g(nH(a)), EQ.op('+'), EQ.g(nH(b)), EQ.op('='), EQ.a(mxH(c, D), done)], ans: { c, d: D, form: ex.imp ? 'improper' : 'mixed' }, tr: { kind: 'C', d: D, nW: Math.ceil(c / D) + (c % D === 0 ? 0 : 0), a: ca, b: cb } };
  }
  function planD(a, b, D, ex) {   // subtract (break a whole when the parts run out)
    const ca = cOf(a, D), cb = cOf(b, D), c = ca - cb; if (c < 0) return null;
    const wa = Math.floor(ca / D), ra = ca % D, wb = Math.floor(cb / D), rb = cb % D, nA = Math.max(1, Math.ceil(ca / D)), brk = rb > ra;
    if (brk && wa - 1 < wb) return null;
    const code = packed([['o', ca]], D, nA), base = { d: D, groups: [{ wh: whOf(code) }] }, st = [];
    st.push({ say: `Make ${Oo(nT(a))}.${convSay([a, b], D)}`, D: Object.assign({}, base, { notes: [{ t: `${mxT(ca, D)}: ${wa ? wh(wa) : ''}${wa && ra ? ' and ' : ''}${ra ? ra + ' ' + U(D, ra) : ''}.`, c: 'm' }] }) });
    const res = mxT(c, D), out = JSON.parse(JSON.stringify(base)), W0 = out.groups[0].wh;
    // cross out b's wholes (from the first) and its parts (from the end of the parts, the broken whole's parts after)
    let bw = -1;
    if (brk) { bw = wa - 1; W0[bw].ring = 2; W0[bw].lab = `1 = ${D}/${D}`; W0[bw].lc = 'b'; }
    if (brk) {
      const V2 = JSON.parse(JSON.stringify(out)); V2.notes = [{ t: `Not enough ${U(D, 2)}: break 1 whole into ${D} ${U(D, D)}. ${mxT(ca, D)} = ${wa - 1 ? wa - 1 + ' ' : ''}${ra + D}/${D}.`, c: 'm' }];
      st.push({ say: `${ra ? `Only ${ra} ${U(D, ra)}` : `No ${U(D, 2)}`}: not enough to take away ${rb} ${U(D, rb)}. Break 1 whole into ${D} ${U(D, D)}: ${mxT(ca, D)} = ${wa - 1 ? wa - 1 + ' ' : ''}${ra + D}/${D}.`, D: V2 });
    }
    for (let k = 0; k < wb; k++) { W0[k].c = 'x'.repeat(D); if (k === 0) { W0[k].lab = wb === 1 ? 'take 1 whole' : `take ${wb} wholes`; W0[k].lc = 'q'; } }
    let left = rb;
    if (brk) { for (let i = 0; i < Math.min(D, left - ra); i++) W0[bw].c = W0[bw].c.slice(0, i) + 'x' + W0[bw].c.slice(i + 1); const used = Math.min(D, rb - ra); left -= used;
      if (ra && left) { const k = nA - 1; for (let i = ra - left; i < ra; i++) W0[k].c = W0[k].c.slice(0, i) + 'x' + W0[k].c.slice(i + 1); left = 0; } }
    else if (rb) { const k = nA - 1; for (let i = ra - rb; i < ra; i++) W0[k].c = W0[k].c.slice(0, i) + 'x' + W0[k].c.slice(i + 1); }
    if (brk && ra) { const k = nA - 1; W0[k].lab = ra + '/' + D; W0[k].lc = 'o'; }
    const wc = Math.floor(c / D), rc = c % D;
    out.notes = [{ t: `Cross out ${wb ? wh(wb) : ''}${wb && rb ? ' and ' : ''}${rb ? rb + ' ' + U(D, rb) : ''}. Left: ${wc ? wh(wc) : ''}${wc && rc ? ' and ' : ''}${rc ? rc + ' ' + U(D, rc) : ''}${!wc && !rc ? 'nothing' : ''}.`, c: 'm' }];
    const takeS = `${wb ? wh(wb) : ''}${wb && rb ? ' and ' : ''}${rb ? rb + ' ' + U(D, rb) : ''}`;
    if (!brk) st.push({ say: `Take away ${Gg(nT(b))}: cross out ${takeS}.`, D: Object.assign({}, out, { notes: [out.notes[0]] }) });
    st.push({ say: `${brk ? `${mxT(ca, D)} = ${wa - 1 ? wa - 1 + ' ' : ''}${ra + D}/${D}. Take away ${takeS}. ` : ''}${Aa(res)} is left.` + TK.EQ.end(brk ? `There were not enough ${U(D, 2)}, so 1 whole was broken into ${D} ${U(D, D)}.` : `Take away the wholes, then the parts.`, brk ? `Break a whole when the parts run out.` : `${B(nT(a))} take away ${B(nT(b))} is ${B(res)}.`), D: out });
    return { kind: 'D', st, nb: nT(b), eq: done => [EQ.g(nH(a)), EQ.op('-'), EQ.g(nH(b)), EQ.op('='), EQ.a(mxH(c, D), done)], ans: { c, d: D, form: ex.imp ? 'improper' : 'mixed' }, tr: { kind: 'D', d: D, nW: nA, a: ca, b: cb } };
  }
  function planE(f, n, D, ex) {   // multiply: equal groups
    const cf = cOf(f, D), c = cf * n, wf = f.w, rf = cf - wf * D, nW = Math.max(1, Math.ceil(c / D));
    if (n < 2 || n > 6) return null;
    // the groups' wholes first (group 1 orange, group 2 green, ...), then the parts packed end to end
    const cols = k => (k % 2 ? 'g' : 'o'), runs = [];
    for (let k = 0; k < n; k++) runs.push([cols(k), wf * D]);
    for (let k = 0; k < n; k++) runs.push([cols(k), rf]);
    const upTo = m => { const r = []; for (let k = 0; k < n; k++) r.push([k < m ? cols(k) : 'w', wf * D]); for (let k = 0; k < n; k++) r.push([k < m ? cols(k) : 'w', rf]); return packed(r, D, nW); };
    const fT = nT(f), a1 = ex.op1 === 'n' ? `${n} × ${fT}` : `${fT} × ${n}`, legend = [['o', `group 1: ${fT}`], ['g', `group 2: ${fT}`]];
    const V1 = { d: D, legend: [legend[0]], groups: [{ wh: whOf(upTo(1)) }], notes: [{ t: `${n} groups of ${fT}. Group 1 is orange.`, c: 'm' }] };
    const st = [{ say: `${a1} means ${n} groups of ${fT}. Make group 1: ${Oo(fT)}.`, D: V1 }];
    const V2 = { d: D, legend, groups: [{ wh: whOf(upTo(n)) }], notes: [{ t: wf ? `Wholes: ${wf} × ${n} = ${wf * n}. Parts: ${rf}/${D} × ${n} = ${rf * n}/${D}.` : `${rf} ${U(D, rf)}, ${n} times: ${c} ${U(D, c)}.`, c: 'm' }] };
    st.push({ say: n === 2 ? `Make group 2 in green: ${Gg(fT)} again.` : n === 3 ? `Make groups 2 and 3: ${fT} each (group 2 green, group 3 orange).` : `Make groups 2 to ${n}: ${fT} each (orange, green, orange ...).`, D: V2 });
    const V3 = JSON.parse(JSON.stringify(V2)), w = Math.floor(c / D), r = c % D;
    V3.groups[0].wh.forEach((x, k) => { if (k < w) { x.ring = 1; x.lab = '1'; x.lc = 'b'; } else if (r) { x.lab = r + '/' + D; x.lc = 'g'; } });
    V3.notes = [{ t: wf ? `${rf * n}/${D} = ${mxT(rf * n, D)}. ${wf * n} + ${mxT(rf * n, D)} = ${mxT(c, D)}.` : `${rf} ${U(D, rf)}, ${n} times: ${c} ${U(D, c)}. ${D} ${U(D, D)} fill 1 whole.`, c: 'm' }];
    const res = c % D === 0 || c > D ? (r ? `${imT(c, D)} = ${mxT(c, D)}` : `${imT(c, D)} = ${w}`) : imT(c, D);
    const eqA = ex.imp ? imH(c, D) : mxH(c, D), sayA = ex.imp ? imT(c, D) : mxT(c, D);
    st.push({ say: (wf ? `Wholes: ${wf} × ${n} = ${wf * n}. Parts: ${rf * n < D ? `${rf}/${D} × ${n} = ${rf * n}/${D}` : `${rf * n}/${D} = ${mxT(rf * n, D)}`}. So ${a1} = ${Aa(sayA)}.` : `${a1} = ${res.replace(new RegExp(sayA.replace(/[/]/g, '\\/') + '$'), '')}${Aa(sayA)}.`) + TK.EQ.end(`${a1} means ${n} groups of ${fT}.${c >= D ? ` ${D} ${U(D, D)} fill 1 whole.` : ''}`, wf ? `${B(n)} groups of ${B(fT)} is ${B(sayA)}.` : `${B(rf)} ${U(D, rf)}, ${B(n)} times, is ${B(c)} ${U(D, c)}.`), D: V3 });
    const eq = done => ex.op1 === 'n' ? [EQ.g(String(n)), EQ.op('*'), EQ.g(nH(f)), EQ.op('='), EQ.a(eqA, done)] : [EQ.g(nH(f)), EQ.op('*'), EQ.g(String(n)), EQ.op('='), EQ.a(eqA, done)];
    return { kind: 'E', st, eq, ans: { c, d: D, form: ex.imp ? 'improper' : 'mixed' }, tr: { kind: 'E', d: D, nW, a: cf, n } };
  }
  // the set-up's number (its parts c in d) and form
  function setupOf(S0) { const d = S0.d, c = (S0.on || []).filter(Boolean).length; return { c, d, whole: !!S0.wg }; }
  /* the plan for the problem, when it lands on it */
  function readProb(S0, P) {
    if (!S0 || S0.reading || S0.fj) return null;
    const su = setupOf(S0), D0 = su.d, vS = su.c / D0, text = String((P && P.text) || ''), ans = ((P && P.ans) || []).map(Number).filter(Number.isFinite);
    const okAns = v => !ans.length || ans.some(a => near(a, v));
    if (D0 < 2 || D0 > 12) return null;
    const imp = /improper/i.test(text) && !/mixed number/i.test(text.replace(/improper fractions? (to|into) (a )?mixed numbers?/i, ''));
    const ex = readOp(text) || readStory(text, ans);
    if (ex && !/[<>]|\b(greater|less|compare|order)\b/i.test(text)) {
      const { a, b, op } = ex;
      if (op === '×') {
        const f = a.form === 'int' ? b : a, n = a.form === 'int' ? a.w : b.w, D = f.d === D0 || D0 % f.d === 0 ? D0 : f.d <= 12 ? f.d : 0; if (!D || f.d > 12) return null;
        const res = val(f) * n, cf = cOf(f, D), rf = cf - f.w * D;
        if (!okAns(res) || !(near(vS, res) || near(vS, val(f)) || near(vS, rf * n / D) || near(vS, n))) return null;
        if (cf * n / D > 8 || cf === 0) return null;
        return planE(f, n, D, { imp: imp && /improper|top/i.test(text), op1: a.form === 'int' ? 'n' : 'f' });
      }
      const L = [a, b].filter(N => N.form !== 'int'), D = L.every(N => D0 % N.d === 0) ? D0 : (() => { const l = L.reduce((x, N) => lcm(x, N.d), 1); return l <= 12 && l % D0 === 0 ? l : 0; })();
      if (!D) return null;
      const res = op === '+' ? val(a) + val(b) : val(a) - val(b);
      if (res < -1e-9 || !okAns(res)) return null;
      const ra = cOf(a, D) % D, rb = cOf(b, D) % D, parts = op === '+' ? (ra + rb) / D : Math.abs(ra - rb) / D;
      if (!(near(vS, res) || near(vS, val(a)) || near(vS, val(b)) || near(vS, parts))) return null;
      const big = Math.max(cOf(a, D), cOf(b, D), op === '+' ? cOf(a, D) + cOf(b, D) : 0) / D;
      if ((op === '+' ? Math.ceil(cOf(a, D) / D) + Math.ceil(cOf(b, D) / D) : Math.ceil(big)) > 9) return null;
      return op === '+' ? planC(a, b, D, { imp }) : planD(a, b, D, { imp });
    }
    if (ex) return null;
    // a number to convert: the problem names it, or it is the set-up's own number (mixed given -> A, improper -> B)
    if (/[<>]|\b(greater|greatest|less|least|smaller|larger|compare|order)\b/i.test(text)) return null;
    const cv = readConv(text);
    if (su.c <= D0 || su.c > 8 * D0) return null;
    let N = { w: Math.floor(su.c / D0), n: su.c % D0, d: D0, form: su.whole ? 'mixed' : 'frac' };
    if (cv) { if (cv.d !== D0 || !near(val(cv), vS)) return null; N = cv; }
    // a problem that adds, takes away, multiplies or divides (its operation not read as a plan): the set-up's number is
    // converted only when it is the problem's answer (11/6 − 5/6 = 6/6 with a set-up of 11/6 gets no plan)
    else if (/\d\s*[+−–×÷]\s*\d|\d - \d/.test(text) ? !ans.some(a => near(a, vS)) : !okAns(vS) && !ans.some(a => near(a, su.c))) return null;
    if (ans.length && !ans.some(a => near(a, vS) || near(a, su.c) || near(a, Math.floor(su.c / D0)))) return null;
    const toImp = cv ? cv.form === 'mixed' || (cv.form === 'int' && /improper/i.test(text)) : N.form === 'mixed';
    return toImp ? planA(N, D0) : planB(N, D0);
  }
  function demo(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start);
    try { ctx._P = P; } catch (e) { /* the problem as read (tests) */ }
    let pl0 = null; try { pl0 = readProb(S0, P); } catch (e) { pl0 = null; }
    if (!pl0 || !pl0.st || pl0.st.length < 2 || pl0.st.length > 4 || pl0.st.some(x => /NaN|undefined|Infinity/.test(x.say))) return null;
    const tr = pl0.tr;
    tr.ans = pl0.ans; tr.choices = choicesOf(pl0.ans, tr);
    return {
      kind: pl0.kind, steps: frameSteps(pl0.st).map((x, i) => Object.assign(x, { try: () => tryOwn(pl0, i, P) })), tr, openM: bareV(pl0.st[0].D, true),
      eq: done => {
        const s = ctx.s || S0, fin = done || (ctx.mode === 'try' && s.tr && (s.tr.done || s.all));
        const parts = pl0.eq(fin);
        if (ctx.mode === 'try' && !ctx.tr && !fin) parts[parts.length - 1] = `<span class="eq-a" style="border-style:dashed;border-color:${C.q};color:${C.q}">?</span>`;
        return parts.join('');
      },
    };
  }
  /* ---------------- Try it, one step at a time (Tim, 23 Dec). The student makes the number (tap or drag: shaded up to there),
     rings each full whole, and crosses out what goes. s.dm holds the picture; s.dm.mv the move on it:
     { t: 'shade' | 'x', c0, c1 (the codes of each group, one letter a part: at the start, and the step's own) } or { t: 'ring', n } */
  const flat = V => V.groups.map(g => g.wh.map(w => w.c).join(''));
  const putC = (V, C) => { V.groups.forEach((g, j) => g.wh.forEach((w, k) => { w.c = C[j].slice(k * V.d, k * V.d + V.d); })); return V; };
  const bareV = (V, keep) => { const X = JSON.parse(JSON.stringify(V)); delete X.notes; delete X.legend; delete X.arrow; X.groups.forEach(g => { g.wh.forEach(w => { const c = w.c; Object.keys(w).forEach(k => delete w[k]); w.c = keep ? c.replace(/g/g, 'o') : 'w'.repeat(c.length); }); }); return X; };
  const offs = (a, b) => [...b].map((x, i) => (x !== a[i] ? i : -1)).filter(i => i >= 0);
  function tryOwn(p, i, P) {
    const X = TK.FracShow, tr = p.tr, d = tr.d, k = p.kind, st = p.st, V = st[i].D, last = i === st.length - 1, t = st[i].say.replace(/<span class="dm-(whyl|echo)".*$/, ''), txt = String((P && P.text) || '');
    const A = p.ans, fb = (c, imp) => { const w = Math.floor(c / d), n = c % d; return imp ? `\u0001${c}/${d}\u0002` : `${w || !n ? `[[${w}]]` : ''}${w && n ? ' ' : ''}${n ? `\u0001${n === w ? '0' + n : n}/${d}\u0002` : ''}`; };
    const fin = z => (z && z.ask ? Object.assign(z, { ask: X.boxFr(X.H(z.ask)) }) : z), NW = x => `<span style="white-space:nowrap">${x}</span>`;
    // the sum in the words of the equation strip: "2 1/3 + 5/9"
    const sum = { C: () => `${mxT0(st[0], 0)} + ${mxT0(st[0], 1)}`, D: () => `${mxT0(st[0], 0)} − ${p.nb}`, E: () => t.split(' = ')[0].replace(/^.*So /, '') }[k];
    const conv = x => x.replace(/(\d+)\/(\d+) = (\d+)\/(\d+)/g, (m, a, b, c, e) => `${a}/${b} = \u0001${c}/${e}\u0002`);
    // make the number: every part of it is shaded by hand
    const shade = (V0, ask, box) => fin({ move: true, ask: `${ask} ${box ? '' : ''}Tap or drag to shade.`, start: S => { S.dm = V0(); },
      check: S => { const m = S.dm.mv, C = flat(S.dm); for (let j = 0; j < C.length; j++) { const n = offs(m.c0[j], C[j]).length, w = offs(m.c0[j], m.c1[j]).length; if (n === w) continue; const l = m.lab && m.lab[j] && C.length > 1 ? `Look at ${X.H(m.lab[j])}. ` : ''; return l + (!n ? 'Tap a part to shade it.' : `You ${m.t === 'x' ? 'crossed out' : 'shaded'} ${X.H(mxT(n, d))}. ${n < w ? 'We need more.' : 'That is too many.'}`); } return true; } });
    const from = (V0, V1, x, lab) => () => { const S = JSON.parse(JSON.stringify(V0)); S.mv = { t: x || 'shade', c0: flat(V0), c1: flat(V1), lab }; return S; };
    const labs = [mxT0(st[0], 0), k === 'C' ? mxT0(st[0], 1) : ''];
    if (i === 0) {
      if ((k === 'A' || k === 'B') && /\b(shown|shaded|shows?|picture)\b/i.test(txt)) return fin({ ask: `Count the shaded parts: [[${tr.a}]]. Each part is 1/${d}.`, hint: 'Count again.' });
      const V0 = bareV(V); if (k === 'C') V0.groups.forEach((g, j) => { g.lab = labs[j]; }); const w = k === 'E' ? t.replace(/ Make group 1: /, ' Show 1 group: ') : conv(t);
      return shade(from(V0, V, 'shade', labs), w);
    }
    if (k === 'A') { const w = Math.floor(tr.a / d), r = tr.a % d, R = Array.from({ length: w }, (_, z) => (z + 1) * d);
      return last ? fin({ ask: `${r ? `Count on ${r} more.` : `Count all the ${U(d, 2)}.`} ${NW(`${mxT(tr.a, d)} = ${fb(tr.a, true)}`)}`, hint: 'Count again.' }) : fin({ ask: w === 1 ? `Count the ${U(d, 2)} in 1 whole: [[${d}]].` : `Each whole is ${d} ${U(d, d)}. Count on in ${U(d, 2)}: ${R.slice(0, -1).join(', ')}, [[${R[w - 1]}]].`, hint: `Add ${d} more.` }); }
    if (k === 'B') { const w = Math.floor(tr.a / d);
      if (!last) return w ? { move: true, ask: X.H(`${d} ${U(d, d)} make 1 whole. Tap each full whole to ring it.`), start: S => { S.dm = JSON.parse(JSON.stringify(st[0].D)); delete S.dm.notes; S.dm.mv = { t: 'ring', n: w }; }, check: S => { const n = S.dm.groups[0].wh.filter(z => z.ring).length; return n === w ? true : !n ? 'Tap a full whole.' : `You have ${n === 1 ? '1 ring' : n + ' rings'}. Look for more full wholes.`; } } : null;
      return fin({ ask: `Count the wholes${tr.a % d ? ' and the parts left' : ''}. ${NW(`${imT(tr.a, d)} = ${fb(tr.a)}`)}`, hint: 'Count again.' }); }
    if (k === 'C') { if (last) { const over = (tr.a % d) + (tr.b % d), cy = over >= d && tr.a % d && tr.b % d; return fin({ ask: `${cy ? `${over} ${U(d, over)}: make 1 more whole.` : 'Put the wholes and the parts together.'} ${NW(`${sum()} = ${fb(A.c, A.form === 'improper')}`)}`, hint: 'Look at the wholes. Then the parts.' }); }
      const wa = Math.floor(tr.a / d), wb = Math.floor(tr.b / d); let n = 0; return fin({ ask: t.replace(/(\d+ \+ \d+) = (\d+)\./, (m, a, b) => `${a} = [[${b}]].`).replace(/(\/\d+) = (\d+)\/(\d+)\./, (m, a, b, c) => `${a} = \u0001${+b === wa + wb ? '0' + b : b}/${c}\u0002${n++ ? '' : '.'}`), hint: 'Add again.' }); }
    if (k === 'D') { const brk = /not enough/.test(st[1].say), V1 = st[i - 1].D;
      if (brk && !last) return fin({ ask: t.replace(/= ((?:\d+ )?)(\d+)\/(\d+)\.$/, (m, w, a, b) => `= ${w}\u0001${a}/${b}\u0002.`), hint: `1 whole is ${d} ${U(d, d)}. Add them.` });
      if (!last || brk) { const c1 = flat(V1).map(c => { const e = c.length - [...c].reverse().findIndex(z => z !== 'w'), n = tr.b; return [...c].map((z, q) => (q >= e - n && q < e ? 'x' : z)).join(''); }), V0 = JSON.parse(JSON.stringify(V1)); delete V0.notes; const V9 = putC(JSON.parse(JSON.stringify(V0)), c1);
        const a = `Take away ${mxT(tr.b, d)}.`; return Object.assign(shade(from(V0, V9, 'x'), ''), { ask: X.boxFr(X.H(`${a} Tap or drag to cross out.${brk ? ` ${NW(`${sum()} = ${fb(A.c, A.form === 'improper')}`)}` : ''}`)) }); }
      return fin({ ask: `Count what is left. ${NW(`${sum()} = ${fb(A.c, A.form === 'improper')}`)}`, hint: 'Count again.' }); }
    if (k === 'E') { if (!last) return shade(from((() => { const Z = JSON.parse(JSON.stringify(st[0].D)); delete Z.notes; Z.legend = V.legend; return Z; })(), V), t.replace(/ \(.*?\)\.$/, '.').replace(/^Make/, 'Show'));
      return fin({ ask: `Count all the parts. ${NW(`${sum()} = ${fb(A.c, A.form === 'improper')}`)}`, hint: 'Count again.' }); }
    return null;
  }
  // the numbers as step 1 says them: "Make 2 1/3 and 5/9."
  const mxT0 = (x, j) => (x.say.match(/<span class="dm-[og]">([^<]*)<\/span>/g) || []).map(z => z.replace(/<[^>]+>/g, ''))[j] || '';
  // Try it's touch: a press or a drag on a part (before the tool's own gestures)
  const movingM = ctx => !!(ctx.tr && ctx.tr.move && !ctx.tr.done && ctx.s.dm && ctx.s.dm.mv), WIREM = new WeakSet();
  function hitM(ctx, q, tap) {
    const V = ctx.s.dm, m = V.mv, d = V.d, [g, k, i] = q.split('_').map(Number);
    if (m.t === 'ring') { const w = V.groups[g].wh[k]; if (!tap || /w/.test(w.c)) return false; if (w.ring) delete w.ring; else w.ring = 1; return true; }
    const C = flat(V), c0 = m.c0[g], c1 = m.c1[g], n = k * d + i, x = m.t === 'x', ok = z => (x ? /[og]/.test(c0[z]) : c0[z] === 'w'), done = offs(c0, C[g]), lt = [...c1].reverse().find(z => /[og]/.test(z)) || 'o';
    let e = n; if (tap && done.length && (x ? done[0] : done[done.length - 1]) === n) e = x ? n + 1 : n - 1;
    const c = [...c0].map((z, q2) => (!ok(q2) ? z : (x ? q2 >= e : q2 <= e) ? (x ? 'x' : /[og]/.test(c1[q2]) && c1[q2] !== z ? c1[q2] : lt) : z)).join(''); if (c === C[g]) return false; C[g] = c; putC(V, C); return true;
  }
  function wireM(ctx) {
    const box = ctx.v.box; if (WIREM.has(box)) return; WIREM.add(box); let at = null; const stop = e => { e.stopImmediatePropagation(); e.preventDefault(); }, of = el => { const h = el && el.closest && el.closest('[data-part]'); return h && box.contains(h) ? h.dataset.part : null; };
    box.addEventListener('pointerdown', e => { if (!movingM(ctx) || e.button) return; stop(e); const p = of(e.target); if (!p) return; at = p; try { box.setPointerCapture(e.pointerId); } catch (x) { /* */ } ctx.act(() => hitM(ctx, p, true)); }, true);
    box.addEventListener('pointermove', e => { if (!movingM(ctx)) return; e.stopImmediatePropagation(); if (at == null) return; const p = of(document.elementFromPoint(e.clientX, e.clientY)); if (!p || p === at) return; at = p; ctx.act(() => hitM(ctx, p, false)); }, true);
    ['pointerup', 'pointercancel', 'click', 'dblclick'].forEach(k => box.addEventListener(k, e => { if (k[0] === 'p') at = null; if (movingM(ctx)) stop(e); }, true));
    box.addEventListener('keydown', e => { if (!movingM(ctx) || (e.key !== 'Enter' && e.key !== ' ')) return; const p = of(document.activeElement); if (!p) return; stop(e); ctx.act(() => hitM(ctx, p, true)); const n = box.querySelector(`[data-part="${p}"]`); if (n) n.focus({ preventScroll: true }); }, true);
  }
  // the next part to touch has the blue dashed halo
  function haloM(ctx) {
    const V = ctx.s.dm, m = V.mv, svg = ctx.svg(); if (!svg) return; const C = flat(V);
    const put = (el, k) => { const b = el.getBBox(), x = b.x + b.width / 2, y = b.y + b.height / 2, h = document.createElementNS(NS, 'path'); h.setAttribute('d', el.getAttribute('d')); h.setAttribute('class', m.t === 'x' ? 'fh-halo on' : 'fh-halo'); h.setAttribute('transform', `translate(${x} ${y}) scale(${k}) translate(${-x} ${-y})`); el.parentNode.parentNode.appendChild(h); };
    const part = (g, n) => svg.querySelector(`[data-part="${g}_${Math.floor(n / V.d)}_${n % V.d}"] path`);
    if (m.t === 'ring') { const k = V.groups[0].wh.findIndex(w => !w.ring && !/w/.test(w.c)); if (k >= 0) { const h = document.createElementNS(NS, 'rect'), R = [0, V.d - 1].map(i => part(0, k * V.d + i)).concat(Array.from({ length: V.d }, (_, i) => part(0, k * V.d + i))).map(p => p.getBBox()), x0 = Math.min(...R.map(b => b.x)), y0 = Math.min(...R.map(b => b.y)), x1 = Math.max(...R.map(b => b.x + b.width)), y1 = Math.max(...R.map(b => b.y + b.height)); Object.entries({ x: x0 - 6, y: y0 - 6, width: x1 - x0 + 12, height: y1 - y0 + 12, rx: 12, class: 'fh-halo on' }).forEach(([a, b]) => h.setAttribute(a, b)); svg.appendChild(h); } return; }
    C.forEach((c, g) => { if (m.c0[g] === m.c1[g]) return; const free = [...c].map((z, i) => ((m.t === 'x' ? /[og]/.test(z) : z === 'w') ? i : -1)).filter(i => i >= 0), n = m.t === 'x' ? free[free.length - 1] : free[0], el = n == null ? null : part(g, n); if (el) put(el, 0.8); });
  }
  /* ---------------- Try it (mockup F): 1 shade the first number; 2 add / take away / the other groups / ring the wholes;
     3 pick the answer. s.tr: { st, done, tc (a code a part: '' o g x), rg (the wholes ringed) } */
  const ansT = A => A.form === 'improper' ? imT(A.c, A.d) : mxT(A.c, A.d);
  const ansH = A => A.form === 'improper' ? imH(A.c, A.d) : mxH(A.c, A.d);
  function choicesOf(A, tr) {
    const d = A.d, cand = [A.c + d, A.c - d, A.c + 1, A.c - 1, A.c + 2].filter(x => x > 0 && x !== A.c);
    // the slip that adds the tops and the wholes but forgets the new whole (add), or forgets to break one (subtract)
    if (tr.kind === 'C') cand.unshift(A.c - d); if (tr.kind === 'D') cand.unshift(A.c + d);
    const out = [A.c]; cand.forEach(x => { if (out.length < 3 && !out.includes(x)) out.push(x); });
    return out.sort((x, y) => x - y).map(c => ({ c, t: ansT({ c, d, form: A.form }), h: ansH({ c, d, form: A.form }), ok: c === A.c }));
  }
  const freshTr = () => ({ st: 1, done: false, tc: null, rg: [] });
  function tryGoal(tr, st) {    // what each step wants: [orange, green, crossed] counts
    const k = tr.kind;
    if (st === 1) return k === 'E' ? { o: tr.a } : { o: tr.a };
    if (k === 'C') return { g: tr.b }; if (k === 'D') return { x: tr.b }; if (k === 'E') return { g: tr.a * (tr.n - 1) };
    return { ring: Math.floor(tr.a / tr.d) };
  }
  function tryWords(s, tr) {
    const T0 = s.tr, d = tr.d, aT = tr.kind === 'B' ? imT(tr.a, d) : mxT(tr.a, d), w = Math.floor(tr.a / d), r = tr.a % d;
    const how = tr.kind === 'B' ? `${tr.a} ${U(d, tr.a)}` : `${w ? wh(w).replace('wholes', 'full wholes').replace('1 whole', '1 full whole') : ''}${w && r ? ' and ' : ''}${r ? r + ' ' + U(d, r) : ''}`;
    if (T0.done || s.all) return ['Yes!', `The answer is ${ansT(tr.ans)}.`];
    if (T0.st === 1) return [`Step 1 of 3: shade ${tr.kind === 'E' ? `group 1, ${aT}` : aT} in orange.`, `${how}. Tap or drag across parts.`];
    if (T0.st === 2) {
      if (tr.kind === 'C') return ['Step 2 of 3: add the second number in green.', `Shade ${mxT(tr.b, d)} more: ${tr.b} ${U(d, tr.b)}.`];
      if (tr.kind === 'D') return ['Step 2 of 3: take it away.', `Tap ${tr.b} shaded ${U(d, tr.b)} to cross them out${tr.b % d > tr.a % d ? ' (break a whole)' : ''}.`];
      if (tr.kind === 'E') return [`Step 2 of 3: shade ${tr.n === 2 ? 'group 2' : tr.n === 3 ? 'groups 2 and 3' : `groups 2 to ${tr.n}`} in green.`, `${tr.n - 1} more ${tr.n === 2 ? 'group' : 'groups'} of ${tr.a} ${U(d, tr.a)}.`];
      return ['Step 2 of 3: tap each full whole to ring it.', tr.kind === 'A' ? 'Count on: each whole is ' + d + ' ' + U(d, d) + '.' : `${d} ${U(d, d)} make 1 whole.`];
    }
    return ['Step 3 of 3: pick the answer under the picture.', tr.kind === 'A' ? 'How many parts in all?' : tr.kind === 'B' ? 'How many wholes, and what is left?' : 'Count the wholes, then the parts.'];
  }
  function trySetup(s, tr) {
    if (!s.tr || typeof s.tr !== 'object') s.tr = freshTr();
    const nW = clamp(Math.max(tr.nW, Math.ceil((tr.kind === 'C' ? tr.a + tr.b : tr.kind === 'E' ? tr.a * tr.n : tr.a) / tr.d)), 1, 10);
    if (!Array.isArray(s.tr.tc) || s.tr.tc.length !== nW * tr.d) s.tr.tc = Array(nW * tr.d).fill('');
    return nW;
  }
  const cnt0 = (tc, ch) => tc.filter(x => x === ch).length;
  function tryAdvance(ctx, tr) {
    const s = ctx.s, T0 = s.tr, want = tryGoal(tr, T0.st), tc = T0.tc;
    if (T0.st === 1 && cnt0(tc, 'o') === want.o && !cnt0(tc, 'g') && !cnt0(tc, 'x')) { T0.st = 2;
      if ((tr.kind === 'A' || tr.kind === 'B') && Math.floor(tr.a / tr.d) === 0) T0.st = 3;
      ctx.toast(T0.st === 3 ? 'Yes! Now pick the answer.' : 'Yes! Now step 2.'); return; }
    if (T0.st === 2) {
      const ok = want.g != null ? cnt0(tc, 'g') === want.g && cnt0(tc, 'o') === tr.a : want.x != null ? cnt0(tc, 'x') === want.x : (T0.rg || []).length === want.ring;
      if (ok) { T0.st = 3; ctx.toast('Yes! Now pick the answer.'); }
    }
  }
  function tryTap(ctx, i, paint) {
    const s = ctx.s, tr = ctx.dplan.tr, T0 = s.tr, tc = T0.tc; if (T0.done || s.all || i == null || i >= tc.length) return false;
    if (T0.st === 1) { const to = paint != null ? paint : tc[i] === 'o' ? '' : 'o'; if (tc[i] && tc[i] !== 'o') return false; tc[i] = to; return true; }
    if (T0.st === 2) {
      if (tr.kind === 'C' || tr.kind === 'E') { if (tc[i] === 'o') { if (paint == null) ctx.toast('That part is the first number. Shade an empty part.'); return false; } tc[i] = paint != null ? paint : tc[i] === 'g' ? '' : 'g'; return true; }
      if (tr.kind === 'D') { if (!tc[i]) { if (paint == null) ctx.toast('Cross out a shaded part.'); return false; } tc[i] = paint != null ? paint : tc[i] === 'x' ? 'o' : 'x'; return true; }
      // A / B: a tap rings the whole the part is in, when it is full
      const k = Math.floor(i / tr.d), full = tc.slice(k * tr.d, k * tr.d + tr.d).every(x => x === 'o'); T0.rg = T0.rg || [];
      if (!full) { ctx.toast('That whole is not full. Ring a full whole.'); return false; }
      if (T0.rg.includes(k)) T0.rg = T0.rg.filter(x => x !== k); else T0.rg.push(k); return true;
    }
    if (paint == null) ctx.toast('Pick the answer under the picture.');
    return false;
  }
  function tryPic(s, tr, nW) {
    const d = tr.d, T0 = s.tr, fin = T0.done || s.all;
    let tc = T0.tc.slice();
    if (fin) {     // the answer: the plan's last picture's counts, packed
      if (tr.kind === 'C' || tr.kind === 'E') tc = packed(tr.kind === 'C' ? [['o', tr.a], ['g', tr.b]] : [['o', tr.a], ['g', tr.a * (tr.n - 1)]], d, nW).join('').split('').map(x => x === 'w' ? '' : x);
      else if (tr.kind === 'D') tc = packed([['o', tr.a - tr.b], ['x', tr.b]], d, nW).join('').split('').map(x => x === 'w' ? '' : x);
      else tc = packed([['o', tr.a]], d, nW).join('').split('').map(x => x === 'w' ? '' : x);
    }
    const rg = fin ? Array.from({ length: Math.floor((tr.kind === 'D' ? tr.a - tr.b : tr.kind === 'C' ? tr.a + tr.b : tr.kind === 'E' ? tr.a * tr.n : tr.a) / d) }, (_, k) => k) : (T0.rg || []);
    let run = 0;
    const W = Array.from({ length: nW }, (_, k) => {
      const c = tc.slice(k * d, k * d + d).map(x => x || 'w').join(''), w = { c };
      if ((tr.kind === 'A' || tr.kind === 'B' || fin) && rg.includes(k)) { w.ring = 1; run += d; w.lab = tr.kind === 'A' && !fin ? String(run) : '1 whole'; w.lc = 'b'; }
      return w;
    });
    return { d, groups: [{ wh: W }] };
  }
  // the step card at the bottom of the picture (compare's card): a hand, the step's words and a hint
  function cardSVG(card, H, done) {
    if (!card || !(card[0] || card[1])) return { g: '', h: 0 };
    const x = 26, w = DW - 52, l1 = card[0] || '', l2 = card[1] || '', nr = DW < 800, f1 = nr ? 28 : 30, f2 = nr ? 24 : 26, tx = x + (nr ? 84 : 96);
    const wrap = (t, fs, max) => { const ws = t.split(' '), out = []; let cur = ''; ws.forEach(wd => { if ((cur + ' ' + wd).trim().length * fs * 0.52 > max && cur) { out.push(cur); cur = wd; } else cur = (cur + ' ' + wd).trim(); }); if (cur) out.push(cur); return out; };
    const L1 = l1 ? wrap(l1, f1, x + w - tx - 16) : [], L2 = l2 ? wrap(l2, f2, x + w - tx - 16) : [], h = 24 + L1.length * f1 * 1.28 + L2.length * f2 * 1.3, y = H - h - 12;
    let g = `<rect class="mf-card" x="${x}" y="${y}" width="${w}" height="${h}" rx="14" pointer-events="none"/><rect class="mf-cardbar" x="${x}" y="${y}" width="8" height="${h}" rx="4" pointer-events="none"/>`;
    const cr = nr ? 22 : 26, cx = x + 18 + cr + (nr ? 2 : 8);
    g += `<circle cx="${cx}" cy="${y + h / 2}" r="${cr}" fill="${done ? C.bl : '#1F4E8C'}" pointer-events="none"/>` + T('', cx, y + h / 2 + 2, done ? '✓' : '✋', done ? cr * 1.15 : cr, '#fff');
    let yy = y + 12;
    L1.forEach(t => { g += T('', tx, yy + f1 * 0.64, t, f1, done ? C.bl : C.ink, { a: 'start' }); yy += f1 * 1.28; });
    L2.forEach(t => { g += T('', tx, yy + f2 * 0.65, t, f2, done ? C.bk : C.bl, { a: 'start', w: done ? 700 : 600 }); yy += f2 * 1.3; });
    return { g, h: h + 20 };
  }

  /* ---------------- the free tool (no plan): s.on, the shading; s.pc a part's own colour (the fraction-join steps); s.col a
     whole's colour (the magic pen) */
  const cnt = s => s.on.filter(Boolean).length;
  const SHAPES = ['bar', 'circle', 'square', 'triangle', 'hexagon'];
  const shapeOf = ctx => FS.cur(ctx, ctx.s && ctx.s.shp0, 'bar');
  const viewOf = ctx => ctx._fsView || null;
  const guided = ctx => !!(ctx.dplan && ctx.dplan.tr && ctx.mode === 'try');
  const freePic = s => {
    const d = s.d, W = [];
    for (let k = 0; k < s.nW; k++) {
      const c = s.on.slice(k * d, k * d + d).map(x => x ? 'o' : 'w').join(''), w = { c, fill: {} };
      for (let i = 0; i < d; i++) { const j = k * d + i; if (s.on[j] && ((s.pc || {})[j] || s.col['w' + k])) w.fill[i] = (s.pc || {})[j] || s.col['w' + k]; }
      W.push(w);
    }
    return { d, groups: [{ wh: W }] };
  };

  const def = {
    key: 'mixedfrac', aliases: ['fractioncircles'], title: 'Mixed numbers', titleFor: k => k === 'fractioncircles' ? 'Fraction circles' : 'Mixed numbers', icon: '◔', place: 'tab', kit: 'Cells', headH: 0, winId: 'p-mixedfrac', fluid: 'both', fsTool: true,
    // its own steps first (mixed numbers and improper fractions), then the shared fraction steps (TK.FracShow, tk/fracplan.js)
    demo(ctx, P) {
      const own = demo(ctx, P), X = TK.FracShow; if (!X || !ctx.def) return own; const p = X.demo(ctx), v = own && own.tr.ans.c / own.tr.ans.d;
      // the shared steps win when the two do not agree; on its own, this tool's plan has to land on the lesson's answer
      const same = { A: /^(to-improper|parts|count|claim)$/, B: /^(to-mixed|name-more|claim)$/, C: /^add/, D: /^sub/, E: /^(multiply|groups)$/ };
      if (own && p) return typeof p.ans === 'number' && X.near(p.ans, v) && same[own.tr.kind].test(p.kind) ? own : p;
      return own && X.judge(ctx.loaded, X.keyOf(ctx.loaded, 'mixedfrac'), v) !== false ? own : p;
    },
    // fraction circles without the problem's numbers, or with its answer shaded, open with the problem's first fraction
    fromProb(cfg) {
      const X = TK.FracShow; if (!X) return null; const c0 = X.src(cfg), mf = cfg.k !== 'fractioncircles', p = X.now(cfg, X.keyOf(cfg, 'mixedfrac')), t = p && p.tr && p.tr[0]; if (!t || t.q || t.d > 12) return null;
      if (p.kind === 'shade') { const c = Object.assign({}, c0, { den: t.d, num: 0, _c0: c0 }); delete c.whole; delete c.shaded; return c; }   // the children shade it
      if (mf) return null;
      const n = num(c0.shaded != null ? c0.shaded : c0.num), d = num(c0.den) || 4, v = n / d, g = X.says(p);
      if (p.kind === 'name' || (d === t.d && n === t.n) || (Number.isFinite(v) && !X.tells(p, v) && g.some(x => X.near(x, v)))) return null;
      const c = Object.assign({}, c0, { den: t.d, num: t.n || 0, _c0: c0 }); delete c.shaded; delete c.whole; return c;
    },
    winW: (ctx, AW) => Math.min(AW * 0.6, 900),
    init(cfg, ctx) {
      const fc = (ctx && ctx.key === 'fractioncircles') || cfg.k === 'fractioncircles';
      if (fc) { const has = Object.keys(cfg).filter(k => k !== 'k').length > 0; cfg = has ? Object.assign({ shape: 'circle', den: 4, num: cfg.shaded != null ? cfg.shaded : 1 }, cfg) : { shape: 'circle', den: 4, num: 1 }; }
      const d = clamp(Math.round(num(cfg.den)) || 4, 1, 12), wn = num(cfg.whole), nn = num(cfg.num);
      let c = cfg.whole != null && Number.isFinite(wn) && Number.isFinite(nn) ? wn * d + nn : Number.isFinite(nn) ? nn : NaN;
      if (!Number.isFinite(c)) { const a = parseNum(Array.isArray(cfg.answers) ? cfg.answers[0] : cfg.answer); c = Number.isFinite(a) ? a * d : (cfg.num == null && cfg.whole == null ? 11 : 0); }
      c = clamp(Math.round(c) || 0, 0, 8 * d);
      const nW = clamp(Math.ceil(c / d), 1, 8), reading = fc && c <= d ? 'fraction' : null;
      const wholeGiven = cfg.whole != null && !isQ(cfg.whole);
      const mixedQ = cfg.show === 'improper' || isQ(cfg.whole) || (isQ(cfg.num) && wholeGiven), impQ = cfg.show === 'mixed' || (isQ(cfg.num) && !wholeGiven && !isQ(cfg.whole));
      const fj = !!cfg.fj;   // loaded from the problem's own fractions (FJ): both readings are the "?" until the join step
      // the set-up's shape is the first pick (a set-up without one: the teacher's pick, else bars); Both on a set-up that asks for both
      if (ctx && cfg.show === 'both' && ctx._fsView == null) ctx._fsView = 'both';
      return { d, nW, on: Array.from({ length: nW * d }, (_, i) => i < c), pc: {}, shp0: FS.norm(cfg.shape) || null, wg: wholeGiven, fj, reading: fj ? null : reading,
        rev: fj ? { mx: false, im: false, fr: false } : { mx: !mixedQ, im: !impQ, fr: !fc }, tr: freshTr() };
    },
    fix(ctx) { const s = ctx.s; if (!s.tr || typeof s.tr !== 'object') s.tr = freshTr(); if (!s.pc) s.pc = {}; if (!s.col) s.col = {}; },
    // the readings are the numbers the problem is about: a "?" until shown (the picture shows only the shading)
    read(ctx) {
      const s = ctx.s, c = cnt(s);
      if (guided(ctx)) return [];
      if (s.reading) return [{ k: 'fr', label: 'Shaded', val: c + '/' + s.d, html: fracHTML(c, s.d), big: true }];
      return [{ k: 'mx', label: 'Mixed number', val: mxT(c, s.d), html: mxH(c, s.d) }, { k: 'im', label: 'Improper fraction', val: c + '/' + s.d, html: fracHTML(c, s.d), big: true }];
    },
    hasAnswer: ctx => guided(ctx) || !!(ctx.s && ctx.s.dm),
    controls(ctx) {
      const s = ctx.s, c = cnt(s), G = guided(ctx), tr = G ? ctx.dplan.tr : null, F = G || !!ctx.dplan;   // F: with a problem on, the steppers wait behind the gear
      const pick = G && (s.tr.st >= 3 || s.tr.done || s.all) ? { t: 'seg', k: 'pick', label: 'Answer', val: s.tr.done || s.all ? tr.ans.c : '', opts: tr.choices.map(x => [x.c, x.h]), pick: v => def.choose(ctx, +v) } : null;
      return [
        pick,
        { t: 'step', k: 'd', label: 'Parts in a whole', val: s.d, min: 1, max: 12, opt: F, inc: () => def.reshape(s, s.d + 1, s.nW), dec: () => def.reshape(s, s.d - 1, s.nW) },
        { t: 'step', k: 'w', label: 'Wholes', val: s.nW, min: 1, max: 8, opt: F, inc: () => def.reshape(s, s.d, s.nW + 1), dec: () => def.reshape(s, s.d, s.nW - 1) },
        { t: 'seg', k: 'sh', label: 'Shape', val: shapeOf(ctx), opt: true, opts: FS.KINDS.filter(k => SHAPES.includes(k[0])), pick: v => { def.fsPick(ctx, v, true); } },
        { t: 'seg', k: 'vw', label: 'Count as', val: viewOf(ctx) || 'none', opt: true, opts: [['none', 'Off']].concat(FS.VIEWS), pick: v => { ctx._fsView = v === 'none' ? null : v; } },
        G ? { t: 'btn', k: 'clr', label: 'Clear: start Try it again', ic: 'trash', opt: true, dis: s.tr.st === 1 && !s.tr.done && !(s.tr.tc || []).some(Boolean), why: 'Nothing to clear yet', run: () => { s.tr = freshTr(); } } : null,
        G ? null : { t: 'btn', k: 'fill', label: 'Fill every whole', ic: 'fill', opt: true, dis: c === s.on.length, why: 'Every whole is full', run: () => { s.on = s.on.map(() => true); s.pc = {}; } },
        G ? null : { t: 'btn', k: 'clear', label: 'Clear', ic: 'trash', opt: true, dis: !c, why: 'Nothing is shaded', run: () => { s.on = s.on.map(() => false); s.col = {}; s.pc = {}; } },
      ];
    },
    // the pill row and the gear: a shape for this window (and the teacher's pick for the other fraction tools)
    fsPick(ctx, v, inAct) { const k = FS.norm(v); if (!k) return; ctx._fsShp = k; FS.setPick(k, ctx); if (!inAct) ctx.draw(); },
    fsView(ctx, v) { ctx._fsView = ctx._fsView === v ? null : v; ctx.draw(); },
    choose(ctx, v) {
      const s = ctx.s, tr = ctx.dplan && ctx.dplan.tr; if (!tr || s.tr.done) return false;
      if (s.tr.st < 3 && !s.all) { ctx.toast('Do the steps on the picture first.'); return false; }
      if (v === tr.ans.c) { s.tr.done = true; s.tr.st = 3; ctx.toast(`Yes: ${ansT(tr.ans)}`); return; }
      ctx.toast(tr.kind === 'A' ? 'Look again: count every part.' : 'Look again: count the wholes, then the parts.');
      return false;
    },
    // what the model shows (tools_touch_test): the readings on show, the parts in a whole and the wholes; Try it: the numbers
    // of the problem, and the answer once it is found
    shows(ctx) {
      const s = ctx.s;
      if (guided(ctx)) { const tr = ctx.dplan.tr, out = [String(tr.d), String(s.nW)]; if (s.tr.done || s.all) out.push(ansT(tr.ans)); out.push(tr.kind === 'B' ? imT(tr.a, tr.d) : mxT(tr.a, tr.d)); if (tr.b != null) out.push(mxT(tr.b, tr.d)); if (tr.n) out.push(String(tr.n)); return out; }
      const out = [String(s.d), String(s.nW)];
      def.read(ctx).forEach(r => { if (ctx.shown(r.k)) out.push(r.val); });
      return out;
    },
    // the problem's answer is the mixed number or the improper fraction (or its top number): that reading becomes the "?"
    hideAnswer(cfg, A) {
      if (cfg.show || isQ(cfg.whole) || isQ(cfg.num) || cfg.k === 'fractioncircles') return cfg;
      const d = num(cfg.den), w = cfg.whole != null ? num(cfg.whole) : 0, n = num(cfg.num);
      if (![d, w, n].every(Number.isFinite) || !d) return cfg;
      const c = w * d + n;
      if (A.hit(c / d) || A.hit(c)) cfg.show = cfg.whole != null ? 'mixed' : 'improper';
      else if (cfg.whole == null && n > d && A.hit(Math.floor(n / d))) cfg.show = 'improper';
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one whole lit a step with the parts (or wholes) so far ("4 + 4 = 8 parts"), then the parts left
    // over, with the answer. Circles with one reading: each shaded part lit in turn (1/4, 2/4, 3/4). A Try it with a plan: its
    // steps are Show me's
    steps(ctx) {
      if (guided(ctx)) return [];
      const J0 = TK.FJ && !ctx.s.reading ? TK.FJ.parse() : null, js = J0 && this.joinSteps(ctx, J0); if (js) return js;
      const s = ctx.s, c = cnt(s), d = s.d, w = Math.floor(c / d), r = c % d;
      const parts = (a, b) => { const l = []; for (let i = a; i < b; i++) l.push(`[data-part="${i}"] > *`); return l; };
      if (s.reading) {
        const on = s.on.map((x, i) => x ? i : -1).filter(i => i >= 0), k = Math.max(1, Math.ceil(on.length / 9)), out = [];
        for (let i = 0; i < on.length; i += k) { const n = Math.min(on.length, i + k), last = n === on.length;
          out.push({ say: `${n - i === 1 ? '1 part' : `${n - i} parts`}: ${n}/${d}${last ? `. ${c} of ${d} parts are shaded` : ''}`, run: S => { if (last) S.rev.fr = true; }, hi: on.slice(i, n).map(j => `[data-part="${j}"] > *`) }); }
        return out.length ? out : [{ say: `0 of ${d} parts are shaded: 0/${d}`, run: S => { S.rev.fr = true; } }];
      }
      const toMx = !ctx.shown('mx') && ctx.shown('im'), fin = toMx ? `${c}/${d} = ${mxT(c, d)}` : `${mxT(c, d)} = ${c}/${d}`, out = [];
      const rev = S => { S.rev.mx = true; S.rev.im = true; };
      for (let k = 0; k < w; k++) {
        const last = k === w - 1 && !r;
        out.push({ say: `Whole ${k + 1}: ${pl(d, 'part')}${toMx ? `. ${pl(k + 1, 'whole')}` : k ? `. ${k * d} + ${d} = ${(k + 1) * d} parts` : ''}${last ? `. ${fin}` : ''}`,
          run: S => { if (last) rev(S); }, hi: parts(k * d, k * d + d) });
      }
      if (r) out.push({ say: `${pl(r, 'part')} left over. ${toMx ? `${pl(w, 'whole')} and ${r}/${d}` : w ? `${w * d} + ${r} = ${c} parts` : pl(r, 'part')}. ${fin}`, run: rev, hi: parts(w * d, c) });
      return out.length ? out : [{ say: fin, run: rev }];
    },
    // 3/8 + 4/8 (Tim 14 Dec): each part shaded in its own color (part 1 blue, part 2 orange), then put together with the
    // total; take away: the whole amount, the part to take away marked, then only what is left
    joinSteps(ctx, J) {
      const s = ctx.s, c = cnt(s), F = TK.FJ.fill, big = Math.max(J.total, J.n[0]);
      if (s.reading || J.d !== s.d || big > s.on.length || (c !== J.total && !(J.op === '-' && c === J.n[0]))) return null;
      const ids = (a, b) => { const l = []; for (let i = a; i < b; i++) l.push(`[data-part="${i}"] > *`); return l; };
      const set = (S, n, cols) => { S.on = S.on.map((_, i) => i < n); S.pc = {}; cols.forEach(([a, b, f]) => { for (let i = a; i < b; i++) S.pc[i] = f; }); };
      const rev = S => { S.rev.mx = true; S.rev.im = true; }, out = [];
      if (J.op === '+') {
        let at = 0; const rg = J.n.map((n, i) => { const r = [at, at + n, F[i % 4]]; at += n; return r; });
        rg.forEach((r, k) => out.push({ say: TK.FJ.say(J, k), html: true, hi: ids(r[0], r[1]), run: S => set(S, r[1], rg.slice(0, k + 1)) }));
        out.push({ say: TK.FJ.say(J, J.n.length), html: true, hi: ids(0, J.total), run: S => { set(S, J.total, rg); rev(S); } });
      } else {
        const a = J.n[0], b = J.n[1];
        out.push({ say: TK.FJ.say(J, 0), html: true, hi: ids(0, a), run: S => set(S, a, [[0, a, F[0]]]) });
        out.push({ say: TK.FJ.say(J, 1), html: true, hi: ids(a - b, a), run: S => set(S, a, [[0, a - b, F[0]], [a - b, a, F[1]]]) });
        out.push({ say: TK.FJ.say(J, 2), html: true, hi: ids(0, J.total), run: S => { set(S, J.total, [[0, J.total, F[0]]]); rev(S); } });
      }
      return out;
    },
    joinFirst: true,
    fromFJ: J => J.d <= 12 ? { den: J.d, num: J.op === '-' ? J.n[0] : J.total, fj: true } : null,
    reshape(s, d, nW) { const c = Math.min(cnt(s), nW * d); s.d = d; s.nW = nW; s.on = Array.from({ length: nW * d }, (_, i) => i < c); s.col = {}; s.pc = {}; },
    summary: ctx => { const s = ctx.s, c = cnt(s); return { den: s.d, wholes: s.nW, shaded: c, whole: Math.floor(c / s.d), num: c % s.d, shape: shapeOf(ctx), view: viewOf(ctx), reading: s.reading, on: s.on.map(x => x ? 1 : 0).join(''), coloured: Object.keys(s.col).length, ink: s.ink.length,
      demo: !!s.dm, kind: ctx.dplan ? ctx.dplan.kind : null, st: s.tr ? s.tr.st : null, done: s.tr ? !!s.tr.done : false, tc: s.tr && s.tr.tc ? s.tr.tc.map(x => x || '-').join('') : '' }; },
    draw(ctx) {
      const s = ctx.s, shape = shapeOf(ctx), view = viewOf(ctx);
      // a tap in Show me leaves the steps: Try it starts at step 1
      if (s.dm && !(ctx.stp && ctx.stp.demo)) delete s.dm;
      // the pill row; in Show me in a short room (a Guide-panel tab) it waits behind the gear, so the picture keeps its room
      FS.head(ctx, { kinds: SHAPES, shape, view: view || '', hide: !!ctx.tr || (!!s.dm && ctx.v.host.clientHeight < 380) });
      if (ctx.tr && !ctx.tr.done && !ctx.tr.read && !s.dm && ctx.stp && !ctx.stp.i && ctx.dplan && ctx.dplan.openM) s.dm = JSON.parse(JSON.stringify(ctx.dplan.openM));
      if (s.dm && Array.isArray(s.dm.rows) && TK.FracShow && TK.FracShow.draw(ctx, { kinds: SHAPES })) { ctx._dmSvg = null; return; }
      const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }; setDW(rm);
      const Hof = (lo, k) => clamp(Math.round(DW * (rm.w > 40 && rm.h > 40 ? rm.h / rm.w : k)), lo, 1100);
      if (s.dm) {
        const H = Hof(120, 0.56); ctx._dmH = H; ctx._dmShape = shape;
        const mv = movingM(ctx), ask = ctx.tr && !ctx.tr.done && !ctx.tr.read, R = render(ctx.tr ? (ask ? Object.assign({}, s.dm, { notes: null }) : s.dm) : withView(s.dm, view), H, shape, mv ? { hit: (g, k, i) => `${g}_${k}_${i}` } : {}), svg = svgOf(R.g, H, 'Mixed numbers: the steps');
        if (ctx._dmSvg !== svg || !ctx.svg()) {
          ctx.v.box.innerHTML = svg; ctx._dmSvg = svg;
          if (mv) { wireM(ctx); haloM(ctx); }
          const re = ctx._dmRe;
          if (re && !ctx._anim && !RMQ() && performance.now() < re.until && re.key === JSON.stringify(s.dm) + shape) ctx._anim = () => { ctx.hop = morph(ctx, re.A, re.B, true); };
        }
        ctx.minFs = 16; size(ctx, DW, H); return;
      }
      ctx._dmSvg = null;
      if (guided(ctx)) {
        const tr = ctx.dplan.tr, nW = trySetup(s, tr), fin = s.tr.done || s.all, H = Hof(380, 0.66);
        const card = cardSVG(tryWords(s, tr), H, fin), V = withView(tryPic(s, tr, nW), view);
        const R = render(V, H, shape, { cardH: card.h, hit: (g, k, i) => k * tr.d + i, noNotes: !view });
        ctx.v.box.innerHTML = svgOf(R.g + card.g, H, `Mixed numbers, Try it step ${s.tr.st}`);
        ctx.minFs = 22; size(ctx, DW, H); return;
      }
      // the free tool: the wholes as big as the room allows
      const H = Hof(260, 0.62), V = withView(freePic(s), view);
      const R = render(V, H, shape, { hit: (g, k, i) => k * s.d + i, whole: true });
      ctx.v.box.innerHTML = svgOf(R.g, H, `Fraction pieces, ${cnt(s)} parts shaded`);
      ctx.minFs = 22; size(ctx, DW, H);
    },
    parts: '[data-part]',
    partLabel: (ctx, el) => { const i = +el.dataset.part, d = guided(ctx) ? ctx.dplan.tr.d : ctx.s.d; return `Whole ${Math.floor(i / d) + 1}, part ${i % d + 1}`; },
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-part]'); if (!g || guided(ctx)) return null; return 'w' + Math.floor(+g.dataset.part / ctx.s.d); },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^w\d$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): the part is shaded, or unshaded (Try it: the step's own move)
    tap(ctx, el) {
      TK.closePops();
      const g = el.closest && el.closest('[data-part]'); if (!g) return;
      const i = +g.dataset.part; ctx.sel = null;
      if (guided(ctx)) { const s = ctx.s; if (s.dm) return; const tr = ctx.dplan.tr; trySetup(s, tr); return ctx.act(() => { const r = tryTap(ctx, i); if (r === false) return false; tryAdvance(ctx, tr); }); }
      ctx.act(() => { ctx.s.on[i] = !ctx.s.on[i]; });
    },
    mount(ctx) {
      W1.gestures(ctx, {
        paint: (g, el) => {
          const u = el.closest && el.closest('[data-part]'); if (!u) return; const i = +u.dataset.part, s = ctx.s;
          if (guided(ctx)) {
            const tr = ctx.dplan.tr; trySetup(s, tr); const tc = s.tr.tc;
            if (!g.seen) { TK.closePops(); ctx.save(); g.seen = new Set(); const st = s.tr.st, k = tr.kind; g.val = st === 1 ? (tc[i] === 'o' ? '' : 'o') : st === 2 && (k === 'C' || k === 'E') ? (tc[i] === 'g' ? '' : 'g') : st === 2 && k === 'D' ? (tc[i] === 'x' ? 'o' : 'x') : null; }
            if (g.seen.has(i) || g.val == null) return; g.seen.add(i);
            if (tryTap(ctx, i, g.val) !== false) { tryAdvance(ctx, tr); ctx.draw(); }
            return;
          }
          if (!g.seen) { TK.closePops(); ctx.save(); g.seen = new Set(); g.val = !s.on[i]; }
          if (g.seen.has(i)) return; g.seen.add(i); s.on[i] = g.val; ctx.draw();
        },
        noRing: () => true,
      });
    },
    // where a part is on the screen (help, tests): its label point
    partC(ctx, i) { const el = ctx.v.box.querySelector(`[data-part="${i}"]`); if (!el) return null; const r = el.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; },
    help: [
      { demo: 'tap', say: 'Tap a part to shade it. Tap it again to unshade it.', show: ctx => ({ tap: true, pts: [def.partC(ctx, 0) || elC(ctx, '.wy-svg svg')] }) },
      { demo: 'paint', say: 'Drag across the parts to shade them.', show: ctx => ({ pts: [def.partC(ctx, 0) || elC(ctx, '.wy-svg svg'), def.partC(ctx, 2) || elC(ctx, '.wy-svg svg')] }) },
      { demo: 'tap', say: 'Pick a shape over the picture: bars, circles, squares, triangles or hexagons. The parts are always exactly equal.', show: ctx => ({ tap: true, pts: [elC(ctx, '.fs-pill') || elC(ctx, '.wy-svg svg')] }) },
      { demo: 'tap', say: 'Mixed, Improper or Both: see how the amount is counted.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-fsv]') || elC(ctx, '.wy-svg svg')] }) },
      { demo: 'field', say: 'Show me plays the steps. Try it: shade, then add or take away, then pick the answer.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-mode="show"]') || elC(ctx, '.wy-svg svg')] }) },
    ],
    tips: ['Count the wholes first, then the parts left over: that is the mixed number.',
      'Count all the shaded parts for the improper fraction: the bottom number is the parts in one whole.',
      'Mixed | Improper | Both over the picture shows how each is counted. Both names the same amount: 11/4 = 2 3/4.',
      'Pick a shape once: the other fraction tools open in it too. The maths and the steps stay the same.'],
    coach: [{ at: ctx => { const p = def.partC(ctx, 0); return p && { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Tap or drag across the parts to shade them.', side: 'right' }, HELPBTN],
    cnt, readOp, readProb, mxT, imT, render, layout,
  };
  void P2S;
  TK.define(def);
})();
