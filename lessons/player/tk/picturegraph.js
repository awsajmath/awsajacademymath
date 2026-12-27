/* Kit tool: picturegraph (read, compare, total and draw a picture graph with a key). The key used to open the Bar graph tool
   in its picture mode (tk/barchart.js, mode "picture"; pictogram still does); this file is the real tool. Tools audit 18 Dec
   (Tim approved the mockup "Build it as shown": mockups/picturegraph_mock.html #A #B #B2 #C #D #E #F,
   39-picturegraph-rebuild-before-after.png). The drawings are in tk/picturegraph_art.js. Set-ups:
     { k: 'picturegraph', cats: ['Team A', 'Team B', 'Team C', 'Team D'], vals: [6, 6, '?', 7], answers: [13], key: 4, unit: 'points' }
        cats     the rows (top to bottom)          vals  each row's number ('?': its number is in answers, in order)
        key      each picture stands for key        unit  what the numbers count (riyals, points, children, books ...)
        icon     coin | ball | kid | book | pear | apple | sticker | shell | dot (else from the unit and the rows' names)
        ask      read | compare | total | draw | complete | circles (else the problem's words choose)
        row      the row asked about (read, circles); rows: the 2 rows to compare      title  a heading over the graph
   The plan comes from the problem (P = probInfo: its words; its written answer, readProb); the set-up must agree with it:
     read      A B2  read the key, count along the row by the key (10, 20, 30; a part: "+1"): the row's number
     compare   C     read 2 rows (the others pale): the totals, a dashed line down from the shorter row's end, an orange bracket
                     "7 more", 6 < 13
     total     D     each row's number (orange, green), the partial sums, the total (blue)
     draw      F     the graph from a table: the other rows first, then the row the problem asks about (2, 4, 6, 8: 4 circles)
     complete  E     the row with "?" (Class B: 10, 20, 30, 40, 50: 5 circles; the new pictures glow)
     circles   B     how many circles for a number (QR 35: 3 circles make 30; 5 more is half a circle: 3 and a half)
   A plan is offered only when it lands on the problem's own answer (its written answer when it has one; the key in its
   words must be the set-up's key); otherwise no Show me (Try it is free: tap the spaces).
   Show me (def.demo, the shared frame): 2 or 3 steps; new pictures pop in one by one, the hops and their numbers come one
   after another (Web Animations); nothing moves with reduced motion. The last step has a Why line and a plain Class echo
   (TK.EQ.end). Answers blue, parts orange and green. The lessons call the pictures "circles": the line under the key box
   says it ("Each circle is 10 riyals.", "Half a circle is 5.").
   Try it (mockup F), 1 to 3 steps on a step card in the picture: build the problem's rows (tap a space to add a picture, tap
   it again to take it away, tap the right side of a space for a half; where the key needs quarters, tap a part again for
   a smaller part), a tick on each row that is right, gentle hints ("Running is 10. Count in 5s: 5, 10."); a read problem:
   tap each picture to count by the key, then pick the number; compare: tap the longer row, then pick > < =; total: tap
   each row, then pick the total. Behind the gear: Clear. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, A = window.AwsajPicArt; if (!TK || !W1 || !A) return;
  const { NS, HELPBTN, elC, size, esc, clamp } = TK.util;
  const { C, f2, RR, TX, wOf } = A;
  const RMQ = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  if (!document.getElementById('tk-css-picturegraph')) {
    const st = document.createElement('style'); st.id = 'tk-css-picturegraph';
    st.textContent = `.wyt .pg-mat { fill: var(--paper, #F6F3EC); stroke: var(--line, #E5DED1); stroke-width: 2; }
.wyt .pg-t { pointer-events: none; font-family: Lexend, Andika, var(--ui, sans-serif); }
.wyt [data-pg-pop] { transform-box: fill-box; transform-origin: center; }
.wyt [data-slot], .wyt [data-hit], .wyt [data-row] { cursor: pointer; }
.wyt .pg-card { fill: #EEF4FF; } .wyt .pg-cardbar { fill: ${C.bl}; }
.wyt[data-tool="picturegraph"] [data-ck="pick"] .wy-seg button { font-size: calc(22px * var(--z)); font-weight: 800; min-width: 64px; justify-content: center; color: var(--ink); }
.wyt[data-tool="picturegraph"] [data-ck="pick"] .wy-seg button[aria-pressed="true"] { color: ${C.bl}; }
.wyt.narrow.dmstack.wy-hasdm:not(.wy-dmon)[data-tool="picturegraph"] .wy-mrow { flex-wrap: wrap; }
.wyt.narrow.dmstack.wy-hasdm:not(.wy-dmon)[data-tool="picturegraph"] .wy-eqn { flex-basis: auto; min-width: 0; }
.wyt[data-tool="picturegraph"] .pg-eq { display: inline-flex; flex-wrap: wrap; justify-content: center; align-items: center; gap: 8px; font-size: calc(var(--k, 1) * 1em); }
.wyt.narrow[data-tool="picturegraph"] .pg-eq { font-size: calc(var(--kn, 1) * 1em); }
`;
    document.head.appendChild(st);
  }

  /* ---------------- the set-up */
  const fin = Number.isFinite;
  const numOf = v => { if (typeof v === 'number') return v; const m = String(v == null ? '' : v).replace(/,/g, '').match(/-?\d+(?:\.\d+)?/); return m ? +m[0] : NaN; };
  const list = v => Array.isArray(v) ? v : v == null || v === '' ? [] : String(v).split(',').map(x => x.trim());
  const ICONS = ['coin', 'ball', 'kid', 'book', 'pear', 'apple', 'sticker', 'shell', 'dot'];
  const ICON_OF = [[/riyal|\bqr\b|money|coin|dirham|dollar/i, 'coin'], [/point|goal|ball/i, 'ball'], [/child|kid|people|pupil|student|girl|boy|vote/i, 'kid'],
    [/book/i, 'book'], [/sticker|star/i, 'sticker'], [/shell/i, 'shell'], [/pear/i, 'pear'], [/apple/i, 'apple']];
  const iconFromWord = w => { const h = ICON_OF.find(x => x[0].test(String(w || ''))); return h ? h[1] : null; };
  const singular = u => String(u || '').replace(/ies$/, 'y').replace(/(ss|sh|ch)es$/, '$1').replace(/s$/, '');
  function fixState(cfg) {
    const s = { tr: freshTr(), col: {}, rev: {} };
    let cats = list(cfg.cats || cfg.categories || cfg.labels).slice(0, 8).map(String);
    const raw = list(cfg.vals != null ? cfg.vals : cfg.values), ans = list(cfg.answers);
    let k = 0;
    s.vals = cats.map((_, i) => { const v = raw[i]; if (v === '?' || v == null || v === '') { const a = numOf(ans[k++]); return fin(a) ? a : null; } const n = numOf(v); return fin(n) ? n : null; });
    s.q = cats.map((_, i) => raw[i] === '?');
    s.cats = cats;
    const key = numOf(cfg.key); s.key = fin(key) && key > 0 ? key : null;
    if (cfg.unit) s.unit = String(cfg.unit);
    if (ICONS.includes(String(cfg.icon || '').toLowerCase())) s.icon = String(cfg.icon).toLowerCase();
    if (['read', 'compare', 'total', 'draw', 'complete', 'circles'].includes(cfg.ask)) s.ask = cfg.ask;
    if (cfg.row) s.row = String(cfg.row);
    if (Array.isArray(cfg.rows)) s.rows2 = cfg.rows.map(String).slice(0, 2);
    if (cfg.title) s.title = String(cfg.title);
    return s;
  }

  /* ---------------- reading the problem */
  const norm = t => String(t || '').replace(/[’‘`]/g, "'").replace(/[“”]/g, '"').replace(/\s+/g, ' ').trim();
  // the answer as written: the cell's .answer, or the answer slide's own answer (.aval, .a)
  function answerText(P) {
    if (P && typeof P.answer === 'string') return norm(P.answer).replace(/^Answer:\s*/i, '');
    try {
      const el = TK.probEl && TK.probEl(); if (!el || !P || norm(TK.textOf(el)) !== norm(P.text)) return '';
      const sec = el.closest && el.closest('section'), one = sec && sec.querySelectorAll('.wcell, .acell, .ccell, .ecell, .ylist > li').length <= 1;
      const a = el.querySelector('.answer, .aval, .a') || (one ? sec.querySelector('.answer') : null);
      return a ? norm(a.textContent).replace(/^Answer:\s*/i, '') : '';
    } catch (e) { return ''; }
  }
  const PARTW = { 0.5: 'half', 0.25: 'quarter', 0.75: 'three quarters' };
  // a number of circles: whole and part (0, 1/4, 1/2, 3/4), or null when the key cannot draw it
  function circlesOf(v, key) {
    if (!fin(v) || !key) return null;
    const c = v / key, w = Math.floor(c + 1e-9), p = Math.round((c - w) * 4) / 4;
    if (Math.abs(c - w - p) > 1e-6) return null;
    if (p === 0.5 && key % 2) return null;
    if ((p === 0.25 || p === 0.75) && key % 4) return null;
    return { c, w, p };
  }
  const circWords = q => q.p ? `${q.w} and ${q.p === 0.75 ? 'three quarters' : 'a ' + PARTW[q.p]}` : String(q.w);
  // the circles a written answer gives: "4 circles (8 ÷ 2)", "3 and a half circles", "9 (45 ÷ 5)"
  function circlesIn(t) {
    const m = String(t).match(/(\d+)\s*(?:and\s+(a\s+half|a\s+quarter|three\s+quarters|1\/2|½|1\/4|3\/4))?/i); if (!m) return null;
    const p = !m[2] ? 0 : /half|1\/2|½/i.test(m[2]) ? 0.5 : /three|3\/4/i.test(m[2]) ? 0.75 : 0.25;
    return +m[1] + p;
  }
  const numsIn = t => (String(t).replace(/,/g, '').match(/\d+(?:\.\d+)?/g) || []).map(Number);
  const findRow = (cats, t) => { let best = -1, bl = 0; cats.forEach((c, i) => { const re = new RegExp('\\b' + c.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/s$/i, '') + 's?\\b', 'i'); if (re.test(t) && c.length > bl) { best = i; bl = c.length; } }); return best; };
  // the graph as the problem gives it: rows, key, unit, pictures
  function graphOf(s, P) {
    const t = norm(P && P.text);
    const km = t.match(/\b1 (?:circle|picture|symbol)\s*(?:=|stands for|is|means)\s*(\d+)\s*([A-Za-z]+)?/i);
    const key = s.key || (km ? +km[1] : null);
    let unit = s.unit || (km && km[2] && !/^(?:and|so|each)$/i.test(km[2]) ? km[2].toLowerCase() : '');
    if (/^qr$/i.test(unit)) unit = 'riyals';
    // the slide's graph has plain circles: so has the tool
    let plain = false; try { plain = !!(window.AwsajSlide && window.AwsajSlide.circles && window.AwsajSlide.circles()); } catch (e) { plain = false; } if (plain) return { t, key, kText: km ? +km[1] : null, unit, icon: 'dot', rows: s.cats.map((name, i) => ({ name, v: s.vals[i], q: s.q[i], icon: 'dot' })), title: s.title || '' };
    const base = s.icon || iconFromWord(unit) || iconFromWord(s.title) || 'dot';
    // fruit rows of a "children chose" graph: each row its own fruit (the key shows the asked row's)
    const fruit = name => { const f = iconFromWord(name); return f === 'pear' || f === 'apple' ? f : null; };
    const rows = s.cats.map((name, i) => ({ name, v: s.vals[i], q: s.q[i], icon: s.icon || (fruit(name) && (!unit || /child|kid|people|pupil|student/i.test(unit)) ? fruit(name) : base) }));
    return { t, key, kText: km ? +km[1] : null, unit, icon: base, rows, title: s.title || '' };
  }
  // the plan for this problem: { kind, ... } or null
  function readProb(s, P) {
    const G = graphOf(s, P), t = G.t.replace(/★/g, ' '), A2 = answerText(P) || '', key = G.key, rows = G.rows, n = rows.length;
    if (!n || !key || !t) return null;
    if (G.kText && G.kText !== key) return null;
    const ask = s.ask || '', agree = (...ok) => !ask || ok.includes(ask), tnum = numsIn(t);
    const known = rows.every(r => fin(r.v));
    const rowNamed = s.row ? s.cats.indexOf(s.row) : findRow(s.cats, t.replace(/^.*?(?=how many|compare|draw)/i, ''));
    // compare 2 rows
    if (/\bcompare\b/i.test(t)) {
      if (!agree('compare') || !known) return null;
      let ix = s.rows2 ? s.rows2.map(x => s.cats.indexOf(x)) : s.cats.map((c, i) => [i, t.search(new RegExp('\\b' + c.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '\\b', 'i'))]).filter(x => x[1] >= 0).sort((a, b) => a[1] - b[1]).map(x => x[0]);
      if (ix.length !== 2 || ix.some(i => i < 0)) return null;
      const [i, j] = ix, a = rows[i].v, b = rows[j].v, sign = a < b ? '<' : a > b ? '>' : '=';
      if (!circlesOf(a, key) || !circlesOf(b, key)) return null;
      const m = A2.match(/[<>=]/); if (A2 && (!m || m[0] !== sign)) return null;
      return { kind: 'compare', G, i, j, a, b, sign, ans: sign };
    }
    // the total
    if (/\bin all\b|\baltogether\b|\btotal\b|\ball together\b/i.test(t)) {
      if (!agree('total') || !known) return null;
      const sum = rows.reduce((x, r) => x + r.v, 0);
      if (rows.some(r => !circlesOf(r.v, key))) return null;
      const an = numsIn(A2); if (A2 && an.length && an[an.length - 1] !== sum) return null;
      if (!A2 && P && Array.isArray(P.ans) && P.ans.length && !P.ans.includes(sum)) return null;
      return { kind: 'total', G, sum, ans: sum };
    }
    // how many circles for a number (one row): QR 35, 20 books, 45 shells
    const circQ = /\bhow many circles\b|\bdraw the circles for\b|\bcircles does\b|\bcircles do\b/i.test(t);
    if (circQ && !/\bdraw the picture graph\b/i.test(t)) {
      if (!agree('circles')) return null;
      const r = n === 1 ? 0 : rowNamed; if (r < 0 || !fin(rows[r].v)) return null;
      const q = circlesOf(rows[r].v, key); if (!q || !tnum.includes(rows[r].v)) return null;
      if (A2) { const c = circlesIn(A2); if (c !== q.c) return null; }
      return { kind: 'circles', G, r, q, ans: q.c };
    }
    // draw the picture graph from the table (or complete the row with "?")
    if (/\bdraw the picture graph\b|\bcomplete the (?:picture )?graph\b/i.test(t)) {
      if (!known) return null;
      const qs = s.q.map((x, i) => x ? i : -1).filter(i => i >= 0);
      const complete = qs.length === 1 && n > 1 && s.q.filter(Boolean).length === 1 && rows.some((r, i) => !s.q[i]);
      if (complete ? !agree('complete', 'draw') : !agree('draw')) return null;
      if (rows.some(r => !circlesOf(r.v, key))) return null;
      // the table's numbers are in the words (an answer slide shows no table: its written answer must agree instead)
      if (rows.some(r => !tnum.includes(r.v)) && !A2) return null;
      // the other rows the answer names ("Omar 3 circles, Mariam 5 circles") must agree too
      if (A2 && rows.some(r => { const m = A2.match(new RegExp('\\b' + r.name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '\\s+(\\d+(?:\\s*and\\s+a\\s+half)?)\\s*circles?', 'i')); return m && circlesIn(m[1]) !== circlesOf(r.v, key).c; })) return null;
      // the row the problem asks about: the "?" row; else the row named in the line under the table ("Sara: 8 books = circles")
      let r = complete ? qs[0] : s.row ? s.cats.indexOf(s.row) : -1;
      if (r < 0) { const m = [...t.matchAll(/([A-Z][A-Za-z]*(?: [A-Z][A-Za-z]*)?)\s*:\s*(?:\d+\s*[a-z]+\s*=\s*)?circles?\b/g)].pop(); r = m ? s.cats.findIndex(c => m[1].endsWith(c)) : -1; }
      if (r < 0) r = 0;
      const q = circlesOf(rows[r].v, key);
      if (A2) { const c = circlesIn(A2); if (c !== q.c) return null; }
      return { kind: complete ? 'complete' : 'draw', G, r, q, ans: q.c };
    }
    // read a row: how many ...?
    if (/\bhow many\b/i.test(t)) {
      if (!agree('read')) return null;
      const qs = s.q.map((x, i) => x ? i : -1).filter(i => i >= 0);
      const r = rowNamed >= 0 ? rowNamed : qs.length === 1 ? qs[0] : n === 1 ? 0 : -1;
      if (r < 0 || !fin(rows[r].v) || !known) return null;
      const q = circlesOf(rows[r].v, key); if (!q) return null;
      // "Ali has 3 circles": the pictures the words give
      const hm = t.match(/\bhas (\d+) circles\b/i); if (hm && +hm[1] !== q.c) return null;
      const an = numsIn(A2); if (A2 && an.length && an[0] !== rows[r].v) return null;
      if (!A2 && P && Array.isArray(P.ans) && P.ans.length && !P.ans.includes(rows[r].v)) return null;
      return { kind: 'read', G, r, q, ans: rows[r].v };
    }
    return null;
  }

  /* ---------------- the picture: the key box, the graph card, the rows, the readout */
  const DW0 = 440;
  let W = DW0;
  const grp = (id, inner, o = {}) => inner ? `<g data-id="${id}"${o.pop ? ' data-pg-pop="1"' : ''}${o.seq != null ? ` data-seq="${o.seq}"` : ''} pointer-events="none">${inner}</g>` : '';
  const fullRow = q => { const a = Array(q.w).fill(1); if (q.p) a.push(q.p); return a; };
  const sumRow = fr => (fr || []).reduce((a, b) => a + (b || 0), 0);
  // the parts the graph needs (the key box shows the smallest)
  function partOf(G) { let p = 0; G.rows.forEach(r => { const q = circlesOf(r.v, G.key); if (q && q.p) p = q.p === 0.5 && p !== 0.25 ? 0.5 : 0.25; }); return p; }
  const capOf = (G, part) => part === 0.5 ? `Half a circle is ${G.key / 2}.` : part === 0.25 ? `A quarter circle is ${G.key / 4}${G.key / 4 === 1 && G.unit ? ' ' + singular(G.unit) : ''}.` : `Each circle is ${G.key}${G.unit ? ' ' + G.unit : ''}.`;
  // the place of everything: M = { y of each row, x of each space, r ... }. Two layouts: "top" (a tall room: the key box
  // over the graph, the readout under it, as the mockup) and "side" (a wide, low room: the graph on the left, the key box,
  // its line and the readout in a column on the right), so the graph always fills the stage
  let SIDE = false;
  const colWOf = () => clamp(Math.round(W * 0.29), 210, 310);
  function geo(G, V, H, bot) {
    const n = G.rows.length, part = partOf(G), side = SIDE, tp = V.hop0 && n > 1 ? 34 : 0;
    const botH = V.botH || 0, Hb = H - (bot || 0);
    let tY = null, kY, kH = 62, capY, y0, y1, pitch, gx0, gx1, colX0 = 0, colW = 0, botY;
    if (!side) {
      let y = 10;
      if (G.title) { tY = y + 12; y += 30; }
      kY = y; y += kH; capY = y + 18; y += 38;
      const yEnd = Hb - botH - 6;
      const maxP = n === 1 ? 190 : n === 2 ? 160 : 140;
      pitch = clamp((yEnd - y - 16 - tp) / n, 50, maxP);
      const cardH = pitch * n + 16 + tp, sh = Math.min(Math.max(0, yEnd - y - cardH) / 2, 40);
      y0 = y + sh; y1 = y0 + cardH; botY = y1 + 12; gx0 = 8; gx1 = W - 8;
    } else {
      colW = colWOf(); colX0 = W - 8 - colW; gx0 = 8; gx1 = colX0 - 10;
      const maxP = n === 1 ? 200 : n === 2 ? 170 : 150;
      pitch = clamp((Hb - 20 - 16 - tp) / n, 44, maxP);
      const cardH = pitch * n + 16 + tp; y0 = Math.max(10, (Hb - cardH) / 2); y1 = y0 + cardH;
      let y = 10; if (G.title) { tY = y + 12; y += 30; }
      kY = y;
    }
    const rowY = G.rows.map((_, i) => y0 + 8 + tp + pitch * (i + 0.5));
    // the label column
    const subs = G.rows.map((r, i) => (V.subs || [])[i] || ''), gw = gx1 - gx0;
    let labSz = 26;
    // a low row: the table's number goes after the name on the same line
    const inl = pitch < 66;
    const labWOf = z => Math.max(...G.rows.map((r, i) => inl ? wOf(r.name, z) * 1.06 + (subs[i] ? 14 + wOf(subs[i], Math.min(19, z)) : 0) : Math.max(wOf(r.name, z), subs[i] ? wOf(subs[i], Math.min(19, z)) : 0)));
    const labW0 = labWOf(labSz); if (labW0 > gw * 0.3) labSz = Math.max(18, Math.floor(labSz * gw * 0.3 / labW0));
    const labW = labWOf(labSz);
    const nS = Math.max(3, V.nS || 3), totW = V.totW || 0, slotMax = 118;
    const need = 16 + labW + 14 + 8 + nS * slotMax + 10 + totW;
    const cw = Math.min(gw, need), cx0 = side ? gx0 : gx0 + (gw - cw) / 2, cx1 = cx0 + cw;
    const axisX = cx0 + 16 + labW + 14;
    const slot = Math.min(slotMax, (cx1 - 10 - totW - axisX - 8) / nS);
    const r = Math.max(11, Math.min(slot * 0.44, pitch * (n === 1 ? 0.3 : 0.37), 48));
    const xs = i => axisX + 8 + slot * (i + 0.5);
    return { inl, n, part, side, tY, kY, kH, capY, y0, y1, rowY, pitch, labSz, labX: cx0 + 16, axisX, slot, r, xs, cx0, cx1, totX: cx1 - 8 - totW / 2, botY, botH, subs, colX0, colW, Hb };
  }
  // where a row's pictures end (a part: its slot's middle)
  const endX = (M, fr) => { const n = fr.length; if (!n) return M.axisX + 8; const last = fr[n - 1]; return last < 1 ? M.xs(n - 1) : M.xs(n - 1) + M.r; };
  function drawGraph(G, V, H, bot, tryM) {
    const M = geo(G, V, H, bot), W0 = W, mid = M.side ? M.colX0 + M.colW / 2 : W0 / 2;
    let g = '';
    if (G.title) g += TX(mid, M.tY, G.title, { sz: 20, c: C.mut, w: 800 });
    // the key box and the line under it ("Each circle is 10 riyals."): the lessons call the pictures circles
    const kt = G.rows[V.keyRow != null ? V.keyRow : 0] ? G.rows[V.keyRow != null ? V.keyRow : 0].icon : G.icon;
    const items = [{ f: 1, txt: `= ${G.key}${G.unit ? ' ' + G.unit : ''}` }];
    if (M.part) items.push({ f: M.part, txt: `= ${G.key * M.part}` });
    const kwMax = M.side ? M.colW : W0 - 24, cap = capOf(G, M.part);
    let ksz = 24; while (ksz > 16 && A.keyBoxW(items, { sz: ksz }) > kwMax) ksz -= 2;
    let yCol = M.kY;
    if (M.side && ksz < 22 && items.length > 1) {
      // 2 lines: the whole picture, then its part
      ksz = 22; while (ksz > 16 && A.keyBoxW([items[0]], { sz: ksz }) > kwMax) ksz -= 2;
      g += grp('key', A.keyBox(mid, yCol, kt, [items[0]], { h: 56, sz: ksz, glow: !!V.keyGlow }) + A.keyBox(mid, yCol + 62, kt, [items[1]], { h: 56, sz: ksz, label: false }));
      yCol += 118;
    } else { g += grp('key', A.keyBox(mid, yCol, kt, items, { h: M.side ? 56 : M.kH, sz: ksz, glow: !!V.keyGlow })); yCol += M.side ? 56 : M.kH; }
    let csz = 18; while (csz > 14 && wOf(cap, csz) > kwMax) csz -= 1;
    g += grp('cap', TX(mid, M.side ? yCol + 18 : M.capY, cap, { sz: csz, c: V.keyGlow ? C.ink : C.mut, w: 700 }));
    if (M.side) yCol += 40;
    const botX = mid, botY0 = M.side ? yCol : M.botY, botW = M.side ? M.colW : W0 - 24;
    // the card
    g += A.graphCard(M.cx0, M.y0, M.cx1, M.y1, M.axisX, M.rowY, M.pitch, { hi: V.hi != null ? V.hi : -1 });
    G.rows.forEach((row, i) => {
      const y = M.rowY[i], dim = V.dim && V.dim[i];
      if (M.inl && M.subs[i]) g += `<g${dim ? ' opacity=".35"' : ''}>` + TX(M.labX, y + 1, row.name, { sz: M.labSz, a: 'start' }) + TX(M.axisX - 10, y + 2, M.subs[i], { sz: Math.min(19, M.labSz), a: 'end', c: V.subHi === i ? C.ink : C.mut }) + '</g>';
      else g += A.rowLab(M.labX, y, row.name, { sz: M.labSz, dim, sub: M.subs[i] || null, subC: V.subHi === i ? C.ink : C.mut });
      // the empty spaces (Try it: the spaces to tap; Show me: the spaces a row will fill)
      const fr = (V.rows && V.rows[i]) || [], ne = (V.empties && V.empties[i]) || 0;
      let e = '';
      for (let k = 0; k < ne; k++) if (!(fr[k] > 0)) e += A.emptySlot(M.xs(k), y, M.r);
      if (e) g += `<g pointer-events="none"${dim ? ' opacity=".28"' : ''}>${e}</g>`;
      // the pictures (each its own group: Show me pops the new ones in)
      fr.forEach((f, k) => {
        if (!(f > 0)) return;
        const gl = V.glow && V.glow[i] != null && k >= V.glow[i] ? (f < 1 ? C.glow : C.glowB) : null;
        g += `<g data-id="ic-${i}-${k}" data-pg-pop="1" data-seq="${k}" pointer-events="none"${dim ? ' opacity=".28"' : ''}>${A.icon(row.icon, M.xs(k), y, M.r, f, { glow: gl })}</g>`;
      });
    });
    // hops along a row: an arc to each picture (a part: to its middle), a number over each landing
    (V.hops || []).forEach(h => {
      const y = M.rowY[h.r], fr = (V.rows && V.rows[h.r]) || [], xs = [];
      for (let k = 0; k < h.n && k < fr.length; k++) xs.push(fr[k] < 1 ? M.xs(k) - M.r * 0.45 : M.xs(k));
      const yb = y - M.r - 6, two = M.slot < 42 && xs.length > 4, sz = M.slot < 44 ? 15 : M.slot < 60 ? 17 : 19;
      let prev = M.axisX;
      xs.forEach((x, k) => {
        g += grp(`hp-${h.r}-${k}`, A.hopArcs([x], yb, { startX: prev }), { seq: k });
        prev = x;
      });
      xs.forEach((x, k) => {
        const last = k === xs.length - 1 && h.blue, cy = yb - 32 - (two && k % 2 ? 26 : 0);
        g += grp(`hc-${h.r}-${k}`, A.hopChip(x, cy, String(h.labels[k]), { c: last ? C.bl : '#3B322A', sz, last }), { pop: true, seq: k });
      });
      if (h.plus) { const x = xs[xs.length - 1]; g += grp(`pl-${h.r}`, A.chip(x, y + M.r + 20, h.plus, C.g, C.ge, { sz: 18, h: 30 }), { pop: true, seq: xs.length }); }
    });
    // the totals at the ends of the rows
    Object.keys(V.tots || {}).forEach(i => { const t = V.tots[i]; g += grp(`tt-${i}`, A.totBox(M.totX, M.rowY[i], String(t.t), t.k || 'a'), { pop: true, seq: t.seq != null ? t.seq : +i }); });
    // compare: a dashed line down from the shorter row's end, a bracket under the longer row
    if (V.drop) {
      const a = V.drop.a, b = V.drop.b, xa = endX(M, (V.rows[a] || [])), xb = endX(M, (V.rows[b] || [])), ya = M.rowY[a], yb2 = M.rowY[b];
      const lo = Math.min(xa, xb), hi = Math.max(xa, xb), yTop = Math.min(ya, yb2) - M.r - 6, yBot = Math.max(ya, yb2) + M.r + 10;
      const longer = V.drop.longer;
      g += grp('drop', `<line x1="${f2(lo)}" y1="${f2(yTop)}" x2="${f2(lo)}" y2="${f2(yBot)}" stroke="${C.oe}" stroke-width="3.5" stroke-dasharray="8 7"/>`, { seq: 0 });
      if (V.drop.t && hi - lo > 4) g += grp('brk', A.bracket(lo, hi, M.rowY[longer] + M.r + 12, V.drop.t, { sz: 19 }), { pop: true, seq: 1 });
    }
    // ticks (Try it: a row that is right)
    (V.ticks || []).forEach(i => { g += grp(`tk-${i}`, A.tick(M.cx1 - 26, M.rowY[i], 17), { pop: true }); });
    // the bottom (the column, side layout): equation lines, the readout
    let yb = botY0;
    const eqs = [];
    (V.eq || []).forEach(parts => { const ps = parts.p || parts; if (M.side && parts.p && ps.length > 1 && A.eqLineW(ps, 18) > botW) ps.forEach(x => eqs.push({ p: [x], sz: parts.sz })); else eqs.push(parts); });
    eqs.forEach((parts, k) => {
      let sz = parts.sz || 26; const ps = parts.p || parts; while (sz > 14 && A.eqLineW(ps, sz) > botW) sz -= 2;
      g += grp(`eq${k}`, A.eqLine(botX, yb + sz * 0.9, ps, { sz }), { pop: true, seq: k });
      yb += sz * 1.64 + 10;
    });
    if (V.ro) { let sz = 30; while (sz > 16 && wOf(V.ro, sz) + 40 > botW) sz -= 2; g += grp('ro', A.readout(botX, yb + 30, V.ro, { sz, h: Math.max(40, sz * 1.8) }), { pop: true, seq: 9 }); }
    if (V.hand) { const hx = M.xs(V.hand.k) + 10, hy = M.rowY[V.hand.r] + 8; g += `<circle cx="${f2(M.xs(V.hand.k))}" cy="${f2(M.rowY[V.hand.r])}" r="${f2(M.r + 7)}" fill="none" stroke="${C.bl}" stroke-width="4" opacity=".55" pointer-events="none"/><g pointer-events="none">${A.hand(hx, hy, Math.min(0.5, M.r / 54), -12)}</g>`; }
    // Try it: what takes a tap
    if (tryM) g += hitsG(G, V, M);
    return { g, M };
  }
  // the tap targets: each space of a row to build (its left and right side), each picture to count, each row
  function hitsG(G, V, M) {
    let o = '';
    (V.build || []).forEach(i => {
      const y = M.rowY[i], n = V.nS || 3, h = Math.min(M.pitch - 4, M.r * 2 + 30);
      for (let k = 0; k < n; k++) {
        const x = M.xs(k) - M.slot / 2;
        o += `<rect data-slot="${i}:${k}" data-side="l" x="${f2(x)}" y="${f2(y - h / 2)}" width="${f2(M.slot / 2)}" height="${f2(h)}" fill="transparent" aria-label="${esc(G.rows[i].name)}: space ${k + 1}, left side"/>`;
        o += `<rect data-slot="${i}:${k}" data-side="r" x="${f2(x + M.slot / 2)}" y="${f2(y - h / 2)}" width="${f2(M.slot / 2)}" height="${f2(h)}" fill="transparent" aria-label="${esc(G.rows[i].name)}: space ${k + 1}, right side"/>`;
      }
    });
    (V.countRow != null ? [V.countRow] : []).forEach(i => {
      const fr = V.rows[i] || [], y = M.rowY[i];
      fr.forEach((f, k) => { if (f > 0) o += `<rect data-hit="${i}:${k}" x="${f2(M.xs(k) - M.slot / 2)}" y="${f2(y - M.pitch / 2 + 2)}" width="${f2(M.slot)}" height="${f2(M.pitch - 4)}" fill="transparent" aria-label="${esc(G.rows[i].name)}: picture ${k + 1}"/>`; });
    });
    (V.rowHits || []).forEach(i => { o += `<rect data-row="${i}" x="${f2(M.cx0 + 3)}" y="${f2(M.rowY[i] - M.pitch / 2)}" width="${f2(M.cx1 - M.cx0 - 6)}" height="${f2(M.pitch)}" fill="transparent" aria-label="${esc(G.rows[i].name)}"/>`; });
    return o;
  }
  // the hint pill (Try it) above the card
  const wrapT = (t, fs, max) => { const ws = String(t).split(' '), out = []; let cur = ''; ws.forEach(wd => { if (wOf((cur + ' ' + wd).trim(), fs) > max && cur) { out.push(cur); cur = wd; } else cur = (cur + ' ' + wd).trim(); }); if (cur) out.push(cur); return out; };
  // side layout: the hint sits in the column over the step card, on as many lines as it needs
  function hintSide(t, H, cd) {
    if (!t) return '';
    const fs = 16, w = cd.w, L = wrapT(t, fs, w - 28), h = L.length * fs * 1.3 + 18, y = H - cd.h - 14 - h;
    let o = `<path d="${RR(cd.x, y, w, h, 16)}" fill="${C.hint}" stroke="${C.hinte}" stroke-width="3"/>`;
    L.forEach((ln, i) => { o += TX(cd.x + w / 2, y + 9 + fs * 0.65 + i * fs * 1.3, ln, { sz: fs, c: C.hintt, w: 700 }); });
    return grp('hint', o);
  }
  const hintG = (t, H, bot) => { if (!t) return ''; const fs = wOf(t, 17) > W - 40 ? 15 : 17, w = Math.min(W - 16, wOf(t, fs) + 40), y = H - (bot || 0) + 25; return grp('hint', A.pill(W / 2, y, w, t, fs)); };
  // the step card at the bottom of the picture (Try it): a hand, the step's words and a line under them
  function cardSVG(card, done, colX, colW) {
    if (!card || !(card[0] || card[1])) return { h: 0, g: () => '' };
    const side = colW > 0, f1 = side ? 18 : 20, f2s = side ? 16 : 17, CW = side ? colW : Math.min(W, 560) - 16, max = CW - 66 - (side ? 24 : 14);
    const wrap = (t, fs) => { const ws = String(t).split(' '), out = []; let cur = ''; ws.forEach(wd => { if (wOf((cur + ' ' + wd).trim(), fs) > max && cur) { out.push(cur); cur = wd; } else cur = (cur + ' ' + wd).trim(); }); if (cur) out.push(cur); return out; };
    const L1 = card[0] ? wrap(card[0], f1) : [], L2 = card[1] ? wrap(card[1], f2s) : [], h = 22 + L1.length * f1 * 1.3 + L2.length * f2s * 1.3;
    const x0 = side ? colX : (W - CW) / 2;
    return { h: h + 14, side, x: x0, w: CW, g: Hh => {
      const x = x0, w = CW, tx = x + 66, y = Hh - h - 8;
      let g = `<rect class="pg-card" x="${f2(x)}" y="${f2(y)}" width="${f2(w)}" height="${f2(h)}" rx="12" pointer-events="none"/><rect class="pg-cardbar" x="${f2(x)}" y="${f2(y)}" width="6" height="${f2(h)}" rx="3" pointer-events="none"/>`;
      const cr = 21, ccx = x + 14 + cr;
      g += `<circle cx="${f2(ccx)}" cy="${f2(y + h / 2)}" r="${cr}" fill="${C.bl}" pointer-events="none"/>`;
      g += done ? TX(ccx, y + h / 2 + 1, '✓', { sz: 24, c: '#fff' }) : `<g pointer-events="none">${A.hand(ccx - 4, y + h / 2 - 13, 0.21, 0, { skin: '#fff', skinD: '#D5E2F4', line: '#fff', cuff: '#FFD34D', shine: C.bl })}</g>`;
      let yy = y + 11;
      L1.forEach(t => { g += TX(tx, yy + f1 * 0.65, t, { sz: f1, a: 'start', w: 700, c: done ? C.bl : C.ink }); yy += f1 * 1.3; });
      L2.forEach(t => { g += TX(tx, yy + f2s * 0.65, t, { sz: f2s, a: 'start', w: done ? 800 : 700, c: done ? C.bk : C.bl }); yy += f2s * 1.3; });
      return g;
    } };
  }
  function svgOf(G, V, H, card, tryM) {
    A.ids('pg');
    const cd = card || { h: 0, g: () => '' };
    const { g } = drawGraph(G, V, H, cd.side ? 0 : cd.h, tryM);
    const aria = `A picture graph: ${G.rows.map(r => r.name).join(', ')}. Key: 1 circle is ${G.key}${G.unit ? ' ' + G.unit : ''}.`;
    return `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="${esc(aria)}"><rect class="pg-mat" x="4" y="3" width="${W - 8}" height="${H - 6}" rx="16"/>${g}${cd.side ? hintSide(V.hint, H, cd) : hintG(V.hint, H, cd.h)}${cd.g(H)}</svg>`;
  }
  // the room: 440 wide in a tall room (the top layout, taller then); a wide, low room gets the side layout, as wide as
  // the room's shape (so the graph is drawn big, never a small picture in the middle)
  function roomWH(ctx, extra, G, V, colNeed, side) {
    const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, ex = extra || 0, n = G ? G.rows.length : 3;
    const needTop = (G && G.title ? 30 : 0) + 110 + n * (n === 1 ? 150 : 70) + 16 + ((V && V.botH) || 0) + ex;
    SIDE = false;
    if (!(rm.w > 40 && rm.h > 40)) { W = DW0; return needTop + 20; }
    const ar = rm.h / rm.w, H0 = Math.round(DW0 * ar);
    if (!side && H0 >= needTop * 0.92) { W = DW0; return Math.max(needTop, Math.min(H0, 820 + ex)); }
    // the side layout: low and wide
    const needSide = Math.max(236, n * 54 + 26, colNeed || 0) + ex;
    SIDE = true;
    W = clamp(Math.round(needSide / ar), 620, 1200);
    return Math.max(needSide, Math.round(W * ar));
  }
  // the readable floor (text at least 17 px) only where the picture still fits the room's height: never a picture that
  // runs over the steps under it
  const minFsOf = (ctx, H) => { if (W > DW0) return 0; const rm = ctx && ctx.room ? ctx.room() : null; return rm && rm.w > 40 && H && rm.w * H / W > rm.h * 1.04 ? 0 : 17; };

  /* ---------------- animation: what is new pops or fades in, one after another (the pictures along a row, their hops) */
  const looks = h => h.replace(/\s(?:x|y|cx|cy|x1|x2|y1|y2|d|transform|width|height|r|rx|ry|font-size|points|stroke-width)="[^"]*"/g, '');
  const sigOf = html => { const d = document.createElement('div'); d.innerHTML = html; const o = {}; d.querySelectorAll('[data-id]').forEach(el => { o[el.dataset.id] = looks(el.outerHTML); }); return o; };
  function animate(ctx, G, prev, cur, H) {
    const svg = ctx.svg && ctx.svg(); if (!svg || RMQ() || !Element.prototype.animate) return null;
    const an = [], go = (el, kf, o) => { try { an.push(el.animate(kf, Object.assign({ duration: 420, easing: 'cubic-bezier(.3,.7,.25,1)', fill: 'backwards' }, o))); } catch (e) { /* no animation */ } };
    const sig = sigOf(svgOf(G, prev, H));
    const fresh = [...svg.querySelectorAll('[data-id]')].filter(el => { const w = sig[el.dataset.id]; return !(w && w === looks(el.outerHTML)); });
    // the order: new pictures (row by row, along the row), the hops with their numbers, totals, bracket, lines, the readout
    const rank = id => /^key|^cap/.test(id) ? 0 : /^ic-/.test(id) ? 1 : /^hp-|^hc-|^pl-/.test(id) ? 2 : /^tt-/.test(id) ? 3 : /^drop|^brk/.test(id) ? 4 : /^eq/.test(id) ? 5 : 6;
    const STAG = 260;
    let t = 0;
    [0, 1, 2, 3, 4, 5, 6].forEach(rk => {
      const els = fresh.filter(el => rank(el.dataset.id) === rk); if (!els.length) return;
      const seqs = [...new Set(els.map(el => (el.dataset.id.match(/^ic-(\d+)/) ? +RegExp.$1 * 20 : 0) + (+(el.dataset.seq || 0))))].sort((a, b) => a - b);
      els.forEach(el => {
        const sq = (el.dataset.id.match(/^ic-(\d+)/) ? +RegExp.$1 * 20 : 0) + (+(el.dataset.seq || 0)), k = seqs.indexOf(sq), delay = t + k * STAG + (/^hc-|^pl-/.test(el.dataset.id) ? 120 : 0);
        if (el.dataset.id === 'key') go(el, [{ opacity: 0.4 }, { opacity: 1 }], { delay, duration: 500 });
        else if (el.hasAttribute('data-pg-pop')) go(el, [{ opacity: 0, transform: 'scale(.5)' }, { opacity: 1, transform: 'scale(1.1)', offset: 0.65 }, { opacity: 1, transform: 'scale(1)' }], { delay, duration: 380 });
        else go(el, [{ opacity: sig[el.dataset.id] ? 0.3 : 0 }, { opacity: 1 }], { delay, duration: 420 });
      });
      t += seqs.length * STAG + 140;
    });
    return { stop: () => { an.forEach(x => { try { x.finish(); } catch (e) { /* */ } }); } };
  }

  /* ---------------- the plans (Show me) */
  const Aa = x => `<span class="dm-a">${esc(x)}</span>`, Oo = x => `<span class="dm-o">${esc(x)}</span>`, Gg = x => `<span class="dm-g">${esc(x)}</span>`, Bb = x => `<b>${esc(x)}</b>`;
  const cp = (V, o) => Object.assign(JSON.parse(JSON.stringify(V)), o || {});
  const seqTo = (key, w) => Array.from({ length: w }, (_, i) => key * (i + 1));
  const seqWords = (key, w, to) => w <= 6 ? seqTo(key, w).join(', ') : `${key}, ${key * 2}, ${key * 3}, … ${to}`;
  const unitOf = G => G.unit ? ' ' + G.unit : '';
  const partW = p => PARTW[p];
  const subOf = (G, v) => /riyal/i.test(G.unit) ? `QR ${v}` : String(v);
  const keyLine = (G, part) => `Read the key: 1 circle is ${G.key}${unitOf(G)}.` + (part === 0.5 ? ` Half a circle is ${G.key / 2}.` : part === 0.25 ? ` A quarter is ${G.key / 4}.` : '');
  // "Ali has 30 riyals", "Pears: 6 children", "6 children chose pears"
  function hasWords(G, r, v, t) {
    const nm = G.rows[r].name, a = `${v}${unitOf(G)}`;
    if (/\bchose\b/i.test(t)) return { pre: '', a, post: ` chose ${nm.toLowerCase()}` };
    if (/pear|apple|banana|orange|grape|football|swimming|running|sport/i.test(nm)) return { pre: `${nm}: `, a, post: '' };
    return { pre: `${nm} has `, a, post: '' };
  }
  const hasHtml = h => `${esc(h.pre)}${Aa(h.a)}${esc(h.post)}`;
  const allRows = G => G.rows.map(r => fullRow(circlesOf(r.v, G.key) || { w: 0, p: 0 }));
  const slotsFor = G => Math.max(3, ...G.rows.map(r => { const q = circlesOf(r.v, G.key); return q ? Math.ceil(q.c - 1e-9) : 0; }));
  function planRead(R) {
    const G = R.G, r = R.r, q = R.q, key = G.key, n = G.rows.length, rows = allRows(G), dim = G.rows.map((_, i) => n > 1 && i !== r);
    const V = { rows, dim, hi: n > 1 ? r : null, keyRow: r, nS: slotsFor(G), botH: 74, hop0: r === 0 }, st = [];
    const hw = hasWords(G, r, R.ans, G.t), hv = hw.a;
    const labsW = seqTo(key, q.w), chipsAll = q.p ? labsW.concat([R.ans]) : labsW;
    st.push({ say: keyLine(G, q.p) + (n > 1 ? ` Find the ${G.rows[r].name} row.` : ''), D: cp(V, { keyGlow: true }) });
    if (q.p) {
      st.push({ say: `Count the whole circles in ${key}s: ${labsW.join(', ')}.`, D: cp(V, { hops: [{ r, n: q.w, labels: labsW }] }) });
      const pv = key * q.p;
      st.push({ say: `A ${Gg(partW(q.p))} circle is ${pv} more. ${hasHtml(hw)}.` + TK.EQ.end(`A ${partW(q.p)} of ${key} is ${pv}.`, `${labsW.join(', ')}. ${labsW[labsW.length - 1]} and ${pv} is ${R.ans}.`),
        D: cp(V, { hops: [{ r, n: q.w + 1, labels: chipsAll, blue: true, plus: '+' + pv }], ro: hv }) });
    } else {
      st.push({ say: `Count in ${key}s: ${seqWords(key, q.w, R.ans)}. ${hasHtml(hw)}.` + TK.EQ.end(`1 circle is ${key}${unitOf(G)}, not 1.`, `1 circle is ${key}${unitOf(G)}. ` + (q.w <= 6 ? `${labsW.join(', ')}.` : `${q.w} circles is ${R.ans}.`)),
        D: cp(V, { hops: [{ r, n: q.w, labels: labsW, blue: true }], ro: hv }) });
    }
    const nm = G.rows[r].name;
    return { kind: 'read', steps: st, eq: on => `${esc(nm)}:${TK.EQ.a(String(R.ans), on)}${G.unit ? ' ' + esc(G.unit) : ''}`, tr: { mode: 'count' } };
  }
  function planCompare(R) {
    const G = R.G, { i, j, a, b, sign } = R, rows = allRows(G), dim = G.rows.map((_, k) => k !== i && k !== j), part = partOf(G);
    const V = { rows, dim, keyRow: i, nS: slotsFor(G), totW: 64, botH: 64 }, st = [];
    const na = G.rows[i].name, nb = G.rows[j].name, longer = a >= b ? i : j, shorter = longer === i ? j : i, d = Math.abs(a - b);
    st.push({ say: keyLine(G, part) + ` Look at ${na} and ${nb}.`, D: cp(V, { keyGlow: true }) });
    const tots = { [i]: { t: a, k: 'n', seq: 0 }, [j]: { t: b, k: 'n', seq: 1 } };
    st.push({ say: `${esc(na)}: ${Bb(a)}. ${esc(nb)}: ${Bb(b)}.`, D: cp(V, { tots }) });
    const sw = sign === '<' ? 'is less than' : sign === '>' ? 'is more than' : 'is the same as';
    const more = d ? `${esc(G.rows[longer].name)} has ${Oo(d + ' more')}. ` : 'They are the same. ';
    st.push({ say: `${more}${a} ${Aa(sign)} ${b}.` + TK.EQ.end(d ? `The shorter row is less. ${Math.max(a, b)} − ${Math.min(a, b)} = ${d}.` : 'The rows end at the same place.', `${na} has ${a}. ${a} ${sw} ${b}.`),
      D: cp(V, { tots, drop: { a: shorter, b: longer, longer, t: d ? d + ' more' : '' }, eq: [[{ t: String(a), k: '' }, { t: sign, k: 'a' }, { t: String(b), k: '' }]] }) });
    return { kind: 'compare', steps: st, eq: on => `${esc(na.replace(/^Team /, ''))} and ${esc(nb.replace(/^Team /, ''))}: ${a}${TK.EQ.a(sign, on)}${b}`, tr: { mode: 'compare' } };
  }
  function planTotal(R) {
    const G = R.G, rows = allRows(G), n = G.rows.length, part = partOf(G), vs = G.rows.map(r => r.v);
    const pairs = n === 4, K = G.rows.map((_, k) => pairs ? (k < 2 ? 'o' : 'g') : k % 2 ? 'g' : 'o');
    const V = { rows, nS: slotsFor(G), totW: 64, botH: pairs ? 118 : 64 }, st = [];
    const word = (/^(team|class|group)\b/i.exec(G.rows[0].name) || [])[1];
    st.push({ say: keyLine(G, part), D: cp(V, { keyGlow: true }) });
    const tots = {}; G.rows.forEach((r, k) => { tots[k] = { t: r.v, k: K[k], seq: k }; });
    st.push({ say: `Read each ${word ? word.toLowerCase() : 'row'}: ${vs.map((v, k) => K[k] === 'o' ? Oo(v) : Gg(v)).join(', ')}.`, D: cp(V, { tots }) });
    let say, eq;
    if (pairs) {
      const s1 = vs[0] + vs[1], s2 = vs[2] + vs[3];
      say = `${Oo(`${vs[0]} + ${vs[1]} = ${s1}`)}. ${Gg(`${vs[2]} + ${vs[3]} = ${s2}`)}. ${s1} + ${s2} = ${Aa(R.sum + unitOf(G))}.`;
      eq = [{ p: [{ t: `${vs[0]} + ${vs[1]} = ${s1}`, k: 'o' }, { t: `${vs[2]} + ${vs[3]} = ${s2}`, k: 'g' }], sz: 22 }, [{ t: String(s1), k: 'o' }, { t: '+', k: '' }, { t: String(s2), k: 'g' }, { t: '=', k: '' }, { t: R.sum + unitOf(G), k: 'a' }]];
    } else {
      say = `${vs.join(' + ')} = ${Aa(R.sum + unitOf(G))}.`;
      eq = [vs.map((v, k) => ({ t: String(v), k: K[k] })).reduce((a, x, k) => k ? a.concat([{ t: '+', k: '' }, x]) : [x], []).concat([{ t: '=', k: '' }, { t: R.sum + unitOf(G), k: 'a' }])];
    }
    const wd = word ? word.toLowerCase() : 'row';
    st.push({ say: say + TK.EQ.end(`Total means add every ${wd}.`, `Add every ${wd}. ${R.sum}${unitOf(G)} in all.`), D: cp(V, { tots, eq }) });
    const lead = word && n ? `All ${n} ${wd}s` : 'In all';
    return { kind: 'total', steps: st, eq: on => `${esc(lead)}:${TK.EQ.a(String(R.sum), on)}${G.unit ? ' ' + esc(G.unit) : ''}`, tr: { mode: 'total' } };
  }
  // draw (from a table) and complete (the "?" row)
  function planDraw(R) {
    const G = R.G, r = R.r, q = R.q, key = G.key, n = G.rows.length, full = allRows(G), complete = R.kind === 'complete';
    const subs = G.rows.map(x => subOf(G, x.v)), nS0 = slotsFor(G), nS = nS0 + (Math.ceil(q.c - 1e-9) >= nS0 ? 1 : 0);   // the same empty spaces in every row, never just the number needed: they do not give the count away
    const rows0 = full.map((fr, k) => complete && k !== r ? fr : []), empties = G.rows.map((_, k) => rows0[k].length ? 0 : nS);
    const V = { rows: rows0, subs, nS, keyRow: r, empties, botH: 74, hop0: r === 0 }, st = [];
    const nm = G.rows[r].name, v = G.rows[r].v, cw = circWords(q);
    st.push({ say: keyLine(G, q.p) + ` Count in ${key}s.`, D: cp(V, { keyGlow: true }) });
    let rowsNow = rows0.slice();
    if (!complete && n > 1) {
      const others = G.rows.map((_, k) => k).filter(k => k !== r), glow = {};
      rowsNow = rows0.map((fr, k) => k === r ? fr : full[k]); others.forEach(k => { glow[k] = 0; });
      const words = others.map((k, ix) => { const qq = circlesOf(G.rows[k].v, key), t = `${circWords(qq)} circle${qq.c === 1 ? '' : 's'}`; return `${esc(G.rows[k].name)} ${G.rows[k].v}: ${ix % 2 ? Gg(t) : Oo(t)}`; });
      st.push({ say: words.join('. ') + '.', D: cp(V, { rows: rowsNow, glow, empties: empties.map((e, k) => k === r ? e : 0) }) });
    }
    const done = rowsNow.map((fr, k) => k === r ? full[r] : fr), labs = seqTo(key, q.w).concat(q.p ? [v] : []);
    const tail = complete ? `${esc(nm)} needs ${Aa(cw + ' circles')}.` : `${esc(nm)} ${v}: ${Aa(cw + ' circles')}.`;
    const why = q.p ? `Half a circle is half the key: ${key * q.p}.` : `1 circle is ${key}. Draw ${q.w}, not ${v}.`;
    const echo = `1 circle is ${key}${unitOf(G)}. ${v} is ${cw} circles.`;
    st.push({ say: `Count in ${key}s: ${seqWords(key, q.w, q.w * key)}${q.p ? ` and ${key * q.p} more` : ''}. ${tail}` + TK.EQ.end(why, echo),
      D: cp(V, { rows: done, nS: nS0, dim: G.rows.map((_, k) => k !== r && k === r - 1), glow: { [r]: 0 }, empties: [], hops: [{ r, n: labs.length, labels: labs, blue: true, plus: q.p ? '+' + key * q.p : '' }], ro: cw + ' circles', subHi: r }) });
    const lead = complete ? `${nm}: ${subOf(G, v)} =` : `${nm}: ${v}${unitOf(G)} =`;
    return { kind: R.kind, steps: st, eq: on => `${esc(lead)}${TK.EQ.a(cw, on)} circles`, tr: { mode: 'build', rows: complete ? [r] : G.rows.map((_, k) => k).filter(k => k !== r).concat([r]).slice(-3) } };
  }
  function planCircles(R) {
    const G = R.G, r = R.r, q = R.q, key = G.key, v = G.rows[r].v, cw = circWords(q);
    const V = { rows: G.rows.map(() => []), subs: G.rows.map(x => subOf(G, x.v)), nS: Math.max(4, Math.ceil(q.c - 1e-9) + 1), keyRow: r, empties: G.rows.map((_, k) => k === r ? Math.max(4, Math.ceil(q.c - 1e-9) + 1) : 0), botH: 74, hop0: r === 0 }, st = [];
    const full = fullRow(q), labsW = seqTo(key, q.w);
    st.push({ say: keyLine(G, q.p), D: cp(V, { keyGlow: true }) });
    if (q.p) {
      const rw = G.rows.map((_, k) => k === r ? full.slice(0, q.w) : []);
      st.push({ say: `Count in ${key}s: ${seqWords(key, q.w, q.w * key)}. ${Oo(q.w + ' circles')} make ${q.w * key}.`, D: cp(V, { rows: rw, glow: { [r]: 0 }, hops: [{ r, n: q.w, labels: labsW }] }) });
      const pv = key * q.p, rw2 = G.rows.map((_, k) => k === r ? full : []);
      st.push({ say: `${q.w * key} and ${Gg(String(pv))} more: ${q.w} circles and ${Gg(partW(q.p))} a circle. ${Aa(cw)}.` + TK.EQ.end(`${q.p === 0.5 ? 'Half' : 'A ' + partW(q.p) + ' of'} a circle is ${pv}.`, `${q.w} circles make ${q.w * key}. ${q.p === 0.5 ? 'Half a circle' : 'A ' + partW(q.p)} is ${pv}.`),
        D: cp(V, { rows: rw2, glow: { [r]: q.w }, empties: [], hops: [{ r, n: q.w + 1, labels: labsW.concat([v]), blue: true, plus: '+' + pv }], ro: cw + ' circles' }) });
    } else {
      const rw = G.rows.map((_, k) => k === r ? full : []), nm = G.rows[r].name;
      const tail = /\bneed\b/i.test(G.t) ? `${esc(nm)} needs ${Aa(cw + ' circles')}.` : `${v}${esc(unitOf(G))} is ${Aa(cw + ' circles')}.`;
      st.push({ say: `Count in ${key}s: ${seqWords(key, q.w, v)}. ${tail}` + TK.EQ.end(`1 circle is ${key}. Draw ${q.w}, not ${v}.`, `1 circle is ${key}${unitOf(G)}. ${v} is ${cw} circles.`),
        D: cp(V, { rows: rw, glow: { [r]: 0 }, empties: [], hops: [{ r, n: q.w, labels: labsW, blue: true }], ro: cw + ' circles' }) });
    }
    const lead = /riyal/i.test(G.unit) ? `QR ${v}:` : `${v}${unitOf(G)} =`;
    return { kind: 'circles', steps: st, eq: on => `${esc(lead)}${TK.EQ.a(cw, on)} circles`, tr: { mode: 'build', rows: [r] } };
  }
  function planOf(s, P) {
    const R = readProb(s, P); if (!R) return null;
    const p = R.kind === 'read' ? planRead(R) : R.kind === 'compare' ? planCompare(R) : R.kind === 'total' ? planTotal(R) : R.kind === 'circles' ? planCircles(R) : planDraw(R);
    p.R = R; p.G = R.G; return p;
  }
  const frameSteps = (G, list) => list.map((x, i) => {
    const j = JSON.stringify(x.D), prev = i ? list[i - 1].D : null;
    return { say: x.say, run: S => { S.dm = JSON.parse(j); }, anim: prev ? ctx => { const f = c => animate(c, G, prev, x.D, c._dmH || 520); ctx._pgA = { t: performance.now(), f }; return f(ctx); } : null };
  });
  function demo(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start);
    try { ctx._P = P; } catch (e) { /* the problem as read (tests) */ }
    let p = null; try { p = planOf(S0, P); } catch (e) { p = null; }
    try { ctx._pg = p; ctx._pgG = graphOf(S0, P); } catch (e) { /* */ }
    if (!p || p.steps.length < 2 || p.steps.length > 4 || p.steps.some(x => /NaN|undefined|Infinity|null/.test(x.say))) { try { ctx._pg = null; } catch (e) { /* */ } return null; }
    return {
      kind: p.kind, steps: frameSteps(p.G, p.steps), tr: p.tr,
      eq: done => {
        const tryM = ctx.mode === 'try', s = ctx.s || S0, on = done || (tryM && (!!s.all || !!(s.tr && s.tr.done)));
        const h = p.eq(on), len = h.replace(/<[^>]+>/g, '').length + (on ? 0 : 3), k = len > 15 ? Math.max(0.6, 15 / len) : 1, kn = len > 15 ? Math.max(0.55, 15 / len) : 1;
        return `<span class="pg-eq" style="--k:${k.toFixed(2)};--kn:${kn.toFixed(2)}">${h}</span>`;
      },
    };
  }

  /* ---------------- Try it */
  const freshTr = () => ({ rows: {}, hops: 0, seen: [], longer: false, done: false, hint: '', picked: {}, last: null });
  // the graph Try it works on: the plan's, or the set-up as it is (free)
  function trG(ctx) {
    if (ctx._pg) return ctx._pg.G;
    const s = ctx.s; let G = null;
    try { G = ctx._pgG || graphOf(s, { text: '' }); } catch (e) { G = null; }
    if (!G || !G.rows.length) { G = { t: '', key: s.key || 2, unit: s.unit || '', icon: s.icon || 'dot', rows: [], title: s.title || '' }; }
    if (!G.rows.length) G.rows = ['A', 'B', 'C'].map(n => ({ name: n, v: null, q: true, icon: G.icon }));
    if (!G.key) G.key = 2;
    return G;
  }
  const partsOK = G => G.key % 4 === 0 ? [0.5, 0.25, 0.75] : G.key % 2 === 0 ? [0.5] : [];
  // what Try it draws now: { V, card, step, pick }
  function tryView(ctx) {
    const s = ctx.s, T = s.tr, p = ctx._pg, G = trG(ctx), fin2 = !!s.all || T.done;
    if (p && fin2) { const D = cp(p.steps[p.steps.length - 1].D); return { G, V: D, card: ['Yes!', yesLine(p)], step: 0 }; }
    const full = G.rows.map(r => { const q = circlesOf(r.v, G.key); return q ? fullRow(q) : []; });
    const mode = p ? p.tr.mode : 'free';
    if (mode === 'build' || mode === 'free') {
      const build = mode === 'free' ? G.rows.map((_, i) => i) : p.tr.rows;
      const rows = G.rows.map((_, i) => build.includes(i) ? (T.rows[i] || (mode === 'free' && !G.rows[i].q ? full[i] : [])) : full[i]);
      const nS = Math.max(4, ...G.rows.map((r, i) => build.includes(i) ? (full[i].length || 3) + 1 : full[i].length), ...build.map(i => (rows[i] || []).length + (mode === 'free' ? 1 : 0)));
      const okRow = i => JSON.stringify((T.rows[i] || []).filter((x, k, a) => k < a.length)) === JSON.stringify(full[i]) || sameRow(T.rows[i] || [], full[i]);
      const doneRows = mode === 'free' ? [] : build.filter(okRow);
      const subs = G.rows.map(r => fin(r.v) && (mode !== 'free' || !r.q) ? subOf(G, r.v) : '');
      const V = { rows, build: build.filter(i => mode === 'free' || !doneRows.includes(i)), nS, subs, keyRow: build[build.length - 1] || 0, ticks: doneRows, totW: 46, empties: G.rows.map((_, i) => build.includes(i) ? nS : 0), botH: 0 };
      if (T.hint) V.hint = T.hint;
      if (mode === 'free') return { G, V, card: ['Tap a space to add a picture. Tap it again to take it away.', partsOK(G).length ? 'Tap the right side of a space for a half.' : ''], free: true };
      const left = build.filter(i => !doneRows.includes(i)), nSteps = build.length;
      if (!left.length) return { G, V, card: ['Yes!', yesLine(p)], step: 0 };
      const cur = left[0], k = build.indexOf(cur) + 1, row = G.rows[cur];
      const what = /riyal/i.test(G.unit) ? `QR ${row.v}` : `${row.v}${unitOf(G)}`;
      if (!Object.keys(T.rows).length && !T.hint) V.hand = { r: cur, k: 0 };
      return { G, V, card: [`${nSteps > 1 ? `Row ${k} of ${nSteps}: ` : ''}${row.name} is ${what}. Tap a space to add a circle.`, partsOK(G).length && full[cur].some(x => x < 1) ? 'Tap the right side of a space for a half.' : `Count in ${G.key}s. Tap again to take one away.`], step: k, cur };
    }
    const rows = full, V = { rows, nS: slotsFor(G), keyRow: 0, botH: 64 };
    if (T.hint) V.hint = T.hint;
    const R = p.R;
    if (mode === 'count') {
      const r = R.r, q = R.q, n = rows[r].length, labs = seqTo(G.key, q.w).concat(q.p ? [R.ans] : []);
      Object.assign(V, { dim: G.rows.map((_, i) => G.rows.length > 1 && i !== r), hi: G.rows.length > 1 ? r : null, keyRow: r, botH: 0, hop0: r === 0 });
      if (T.hops) V.hops = [{ r, n: Math.min(T.hops, n), labels: labs, plus: q.p && T.hops >= n ? '+' + G.key * q.p : '' }];
      if (T.hops < n) { V.countRow = r; if (!T.hops && !T.hint) V.hand = { r, k: 0 }; return { G, V, card: [`Step 1 of 2: Tap each circle in the ${G.rows[r].name} row. Count in ${G.key}s.`, q.p ? `The ${partW(q.p)} circle is ${G.key * q.p}.` : ''], step: 1 }; }
      const ch = [...new Set([R.ans, n, R.ans + G.key].filter(x => x > 0))].sort((a, b) => a - b).map(String);
      return { G, V, card: [`Step 2 of 2: How many${unitOf(G)}?`, 'Pick under the picture.'], step: 2, pick: { k: 'n', label: G.rows[r].name, ans: String(R.ans), choices: ch, wrong: `Count in ${G.key}s: ${labs.join(', ')}.` } };
    }
    if (mode === 'compare') {
      const { i, j, a, b, sign } = R, longer = a >= b ? i : j, shorter = longer === i ? j : i;
      Object.assign(V, { dim: G.rows.map((_, k) => k !== i && k !== j), keyRow: i, totW: 64 });
      const ask = `${a} ○ ${b}: pick >, < or =.`;
      if (!T.longer && a !== b) { V.rowHits = [i, j]; return { G, V, card: [`Step 1 of 2: Tap the longer row: ${G.rows[i].name} or ${G.rows[j].name}?`, 'The longer row has more.'], step: 1 }; }
      V.tots = { [i]: { t: a, k: 'n' }, [j]: { t: b, k: 'n' } };
      if (a !== b) V.drop = { a: shorter, b: longer, longer, t: Math.abs(a - b) + ' more' };
      return { G, V, card: [`Step 2 of 2: ${ask}`, 'Pick under the picture.'], step: 2, pick: { k: 's', label: `${a} ○ ${b}`, ans: sign, choices: ['>', '<', '='], wrong: 'The shorter row is less.' } };
    }
    // total
    const n = G.rows.length, K = G.rows.map((_, k) => n === 4 ? (k < 2 ? 'o' : 'g') : k % 2 ? 'g' : 'o');
    Object.assign(V, { totW: 64 });
    const seen = T.seen || [];
    V.tots = {}; seen.forEach(k => { V.tots[k] = { t: G.rows[k].v, k: K[k] }; });
    if (seen.length < n) { V.rowHits = G.rows.map((_, k) => k).filter(k => !seen.includes(k)); return { G, V, card: [`Step 1 of 2: Tap each row to read it. ${seen.length} of ${n}.`, `1 circle is ${G.key}.`], step: 1 }; }
    const S = R.sum, pics = G.rows.reduce((x, r) => x + Math.ceil(r.v / G.key - 1e-9), 0);
    const ch = [...new Set([S, S - G.key, S + G.key, pics].filter(x => x > 0))].sort((a, b) => a - b).slice(0, 4).map(String);
    if (!ch.includes(String(S))) ch.push(String(S));
    return { G, V, card: [`Step 2 of 2: How many${unitOf(G)} in all?`, 'Pick under the picture.'], step: 2, pick: { k: 'n', label: 'In all', ans: String(S), choices: ch, wrong: `Add every row: ${G.rows.map(r => r.v).join(' + ')}.` } };
  }
  const sameRow = (a, b) => { const x = (a || []).slice(), y = (b || []).slice(); while (x.length && !(x[x.length - 1] > 0)) x.pop(); return x.length === y.length && x.every((v, k) => Math.abs(v - y[k]) < 1e-6); };
  function yesLine(p) {
    const R = p.R, G = p.G;
    if (R.kind === 'read') return `${G.rows[R.r].name}: ${R.ans}${unitOf(G)}.`;
    if (R.kind === 'compare') return `${R.a} ${R.sign} ${R.b}.`;
    if (R.kind === 'total') return `${R.sum}${unitOf(G)} in all.`;
    return `${G.rows[R.r].name}: ${circWords(R.q)} circles.`;
  }
  function drawTry(ctx) {
    const s = ctx.s, fin2 = !!s.all || s.tr.done;
    let Y = tryView(ctx), cd, H;
    const done = fin2 && !Y.free, keyH = partOf(Y.G) ? 118 : 56;
    // the step card under the picture (top layout), or in the column beside the graph (side layout); room for a hint above
    // it either way, so nothing moves when a hint comes
    const sideCard = () => { for (let k = 0; k < 2; k++) { cd = cardSVG(Y.card, done, W - 8 - colWOf(), colWOf()); H = roomWH(ctx, 0, Y.G, Y.V, keyH + 50 + 86 + cd.h + 16, true); } };
    roomWH(ctx, 0, Y.G, Y.V);
    if (SIDE) sideCard();
    else {
      cd = cardSVG(Y.card, done); cd.h += 50;
      H = roomWH(ctx, cd.h, Y.G, Y.V);
      if (SIDE) sideCard();
    }
    ctx._trBot = cd.side ? 0 : cd.h; ctx._tryH = H;
    Y = tryView(ctx);
    ctx.v.box.innerHTML = svgOf(Y.G, Y.V, H, cd, !fin2);
    ctx._tryY = Y;
    ctx.minFs = minFsOf(ctx, H); size(ctx, W, H);
  }
  // a tap on a space: left side a whole picture (or take it away), right side a part (where the key has parts)
  function tapSlot(ctx, r, k, side) {
    const s = ctx.s, T = s.tr, p = ctx._pg, G = trG(ctx), Y = ctx._tryY;
    if (!Y || !Y.V.build || !Y.V.build.includes(r)) return;
    const parts = partsOK(G);
    return ctx.act(() => {
      const base = T.rows[r] || (Y.free && !G.rows[r].q ? Y.V.rows[r].slice() : []);
      const fr = base.slice(); while (fr.length <= k) fr.push(0);
      const cur = fr[k] || 0;
      if (side === 'r' && parts.length) { if (cur === 1) fr[k] = 0; else if (!cur) fr[k] = parts[0]; else { const ix = parts.indexOf(cur); fr[k] = ix >= 0 && ix < parts.length - 1 ? parts[ix + 1] : 0; } }
      else fr[k] = cur === 1 ? 0 : 1;
      while (fr.length && !(fr[fr.length - 1] > 0)) fr.pop();
      T.rows[r] = fr; T.hint = ''; T.last = r;
      if (Y.free || !p) return;
      const q = circlesOf(G.rows[r].v, G.key), want = fullRow(q), have = sumRow(fr), name = G.rows[r].name;
      const seqs = seqTo(G.key, q.w).concat(q.p ? [G.rows[r].v] : []).join(', ');
      const what = /riyal/i.test(G.unit) ? `QR ${G.rows[r].v}` : `${G.rows[r].v}`;
      if (sameRow(fr, want)) {
        const rest = p.tr.rows.filter(i => !sameRow(T.rows[i] || [], fullRow(circlesOf(G.rows[i].v, G.key))));
        if (!rest.length) { T.done = true; ctx.toast(`Yes: ${name} is ${circWords(q)} circles`); } else ctx.toast(`Yes: ${name} is right`);
        return;
      }
      const gap = fr.some((x, i) => !(x > 0) && fr.slice(i + 1).some(y => y > 0)), midPart = fr.some((x, i) => x > 0 && x < 1 && i < fr.length - 1);
      if (gap) T.hint = 'Start at the line. Put the circles side by side.';
      else if (midPart) T.hint = `Put the ${partW(fr.find(x => x > 0 && x < 1)) || 'part'} circle last.`;
      else if (have * G.key > G.rows[r].v + 1e-6) T.hint = `${name} is ${what}. Count in ${G.key}s: ${seqs}.`;
      else if (fr.some(x => x > 0 && x < 1) && !q.p) T.hint = `${name} needs whole circles. Count in ${G.key}s: ${seqs}.`;
      else if (fr.some(x => x > 0 && x < 1) && q.p && fr.find(x => x > 0 && x < 1) !== q.p) T.hint = `${G.key * q.p} is ${q.p === 0.5 ? 'half' : 'a ' + partW(q.p)} of ${G.key}. Tap the part again.`;
    });
  }
  function tapPic(ctx, r) {
    const s = ctx.s, T = s.tr, p = ctx._pg; if (!p || p.tr.mode !== 'count') return;
    const R = p.R; if (r !== R.r) return ctx.act(() => { T.hint = `Count the ${p.G.rows[R.r].name} row.`; });
    const n = fullRow(R.q).length;
    return ctx.act(() => { T.hops = Math.min(n, (T.hops || 0) + 1); T.hint = ''; if (T.hops >= n) ctx.toast(`${T.jumps} circle${T.jumps === 1 ? '' : 's'}: now pick the number`); });
  }
  function tapRow(ctx, r) {
    const s = ctx.s, T = s.tr, p = ctx._pg; if (!p) return;
    const R = p.R;
    if (p.tr.mode === 'compare') {
      const longer = R.a >= R.b ? R.i : R.j;
      if (r !== R.i && r !== R.j) return;
      return ctx.act(() => { if (r === longer) { T.longer = true; T.hint = ''; ctx.toast(`Yes: ${p.G.rows[r].name} is longer`); } else T.hint = 'Look where each row ends. Which goes further?'; });
    }
    if (p.tr.mode === 'total') return ctx.act(() => { T.seen = T.seen || []; if (!T.seen.includes(r)) T.seen.push(r); T.hint = ''; });
  }

  const def = {
    key: 'picturegraph', title: 'Picture graph', icon: '🔵', place: 'split', kit: 'Table', headH: 0, winId: 'p-picturegraph', fluid: 'both', ctrlAt: 'under',
    demo,
    winW: (ctx, AW) => Math.min(AW * 0.5, 680),
    init(cfg) { return fixState(cfg || {}); },
    fix(ctx) { const s = ctx.s; if (!s.tr || typeof s.tr !== 'object') s.tr = freshTr(); const f = freshTr(); Object.keys(f).forEach(k => { if (s.tr[k] == null) s.tr[k] = f[k]; }); if (!s.col) s.col = {}; if (!s.rev) s.rev = {}; if (!Array.isArray(s.cats)) Object.assign(s, fixState({})); },
    read: () => [],
    hasAnswer: () => true,
    controls(ctx) {
      const s = ctx.s, Y = ctx._tryY, T = s.tr;
      const pk = Y && Y.pick;
      const pick = pk ? { t: 'seg', k: 'pick', label: pk.label, val: T.picked[pk.k] != null ? String(T.picked[pk.k]) : '', opts: pk.choices.map(v => [String(v), esc(String(v))]), pick: v => def.choose(ctx, v) } : null;
      const blank = !Object.keys(T.rows).length && !T.done && !T.hint && !T.hops && !T.longer && !(T.seen || []).length && !Object.keys(T.picked).length;
      return [pick, { t: 'btn', k: 'clr', label: 'Clear: start Try it again', ic: 'trash', opt: true, dis: blank, why: 'Nothing to clear yet', run: () => { s.tr = freshTr(); } }];
    },
    choose(ctx, v) {
      const s = ctx.s, p = ctx._pg, Y = ctx._tryY; if (!p || s.tr.done || !Y || !Y.pick) return false;
      const pk = Y.pick, ok = String(v) === String(pk.ans);
      if (!ok) { ctx.toast(`Look again. ${pk.wrong}`); return false; }
      return ctx.act(() => { s.tr.picked[pk.k] = v; s.tr.done = true; ctx.toast(`Yes: ${pk.ans}`); });
    },
    // what the model shows (tools_touch_test): the rows, the key, the numbers the graph gives; the answer once found or shown
    shows(ctx) {
      const s = ctx.s, p = ctx._pg, G = trG(ctx), out = [`key ${G.key}`];
      G.rows.forEach(r => { out.push(r.name); if (fin(r.v) && !r.q && !(p && p.R && p.R.r === G.rows.indexOf(r) && p.R.kind === 'read')) out.push(String(r.v)); });
      if (p && ((ctx.shown && ctx.shown('s')) || s.tr.done || s.all)) out.push(yesLine(p));
      return out;
    },
    steps: () => [],
    summary: ctx => { const s = ctx.s, p = ctx._pg, Y = ctx._tryY, T = s.tr, G = trG(ctx); return { kind: p ? p.kind : null, mode: p ? p.tr.mode : 'free', st: Y ? Y.step : null, done: T.done, hint: T.hint, rows: JSON.parse(JSON.stringify(T.rows)), hops: T.hops, seen: (T.seen || []).slice(), longer: T.longer, demo: !!s.dm, free: !!(Y && Y.free), pick: Y && Y.pick ? Y.pick.k : null, choices: Y && Y.pick ? Y.pick.choices.map(String) : [], key: G.key, unit: G.unit, icon: G.icon, cats: G.rows.map(r => r.name), W, H: ctx._tryH || ctx._dmH }; },
    draw(ctx) {
      const s = ctx.s;
      if (s.dm && !(ctx.stp && ctx.stp.demo)) delete s.dm;
      if (s.dm && ctx._pg) {
        const H = roomWH(ctx, 0, ctx._pg.G, s.dm); ctx._dmH = H;
        const svg = svgOf(ctx._pg.G, s.dm, H);
        const fresh = ctx._dmSvg !== svg || !ctx.svg();
        if (fresh) { ctx.v.box.innerHTML = svg; ctx._dmSvg = svg; }
        ctx.minFs = minFsOf(ctx, H); size(ctx, W, H);
        // the room changed just after a step began (its words take more room): the new picture plays the step again
        const A = ctx._pgA; if (fresh && A && ctx.hop && performance.now() - A.t < 700) { try { ctx.hop = A.f(ctx) || ctx.hop; } catch (e) { /* */ } }
        return;
      }
      ctx._dmSvg = null;
      drawTry(ctx);
    },
    parts: '[data-slot], [data-hit], [data-row]',
    partLabel: (ctx, el) => el.getAttribute('aria-label') || 'A space',
    getCol: (ctx, id) => (ctx.s.col || {})[id] || null,
    setCol: (ctx, id, c) => { ctx.s.col = ctx.s.col || {}; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s; if (s.dm || ctx.mode === 'show' || s.tr.done || s.all) return;
      const sl = el && el.closest && el.closest('[data-slot]'); if (sl) { const [r, k] = sl.dataset.slot.split(':').map(Number); return tapSlot(ctx, r, k, sl.dataset.side); }
      const ht = el && el.closest && el.closest('[data-hit]'); if (ht) return tapPic(ctx, +ht.dataset.hit.split(':')[0]);
      const rw = el && el.closest && el.closest('[data-row]'); if (rw) return tapRow(ctx, +rw.dataset.row);
    },
    // taps need the kit's gestures (a tool with def.tap and no mount gets no taps)
    mount(ctx) { W1.gestures(ctx, { noRing: () => true }); },
    // where the right tap is (tests and help): the element and why
    tryTarget(ctx) {
      const s = ctx.s, T = s.tr, p = ctx._pg, Y = ctx._tryY; if (!p || T.done || s.all || !Y) return null;
      const box = ctx.v.box, G = p.G;
      if (p.tr.mode === 'build') {
        const r = Y.cur; if (r == null) return null;
        const want = fullRow(circlesOf(G.rows[r].v, G.key)), have = T.rows[r] || [];
        const k = want.findIndex((x, i) => Math.abs((have[i] || 0) - x) > 1e-6); if (k < 0) return null;
        const side = want[k] < 1 ? 'r' : 'l';
        return { r, k, side, part: want[k], el: box.querySelector(`[data-slot="${r}:${k}"][data-side="${side}"]`) };
      }
      if (p.tr.mode === 'count') { if (Y.pick) return { pick: Y.pick.ans }; return { el: box.querySelector(`[data-hit="${p.R.r}:${T.jumps || 0}"]`) }; }
      if (p.tr.mode === 'compare') { if (Y.pick) return { pick: Y.pick.ans }; const longer = p.R.a >= p.R.b ? p.R.i : p.R.j; return { el: box.querySelector(`[data-row="${longer}"]`), r: longer }; }
      if (p.tr.mode === 'total') { if (Y.pick) return { pick: Y.pick.ans }; const k = G.rows.findIndex((_, i) => !(T.seen || []).includes(i)); return { el: box.querySelector(`[data-row="${k}"]`), r: k }; }
      return null;
    },
    help: [
      { demo: 'tap', say: 'Try it: tap a space to add a circle. Tap it again to take it away.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-slot]') || elC(ctx, '[data-hit]') || elC(ctx, '.wy-svg svg')] }) },
      { demo: 'field', say: 'Show me reads the key, then counts along a row by the key.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-mode="show"]') || elC(ctx, '.wy-svg svg')] }) },
    ],
    tips: ['Read the key first.', 'Count in the key: 10, 20, 30.', 'Half a circle is half the key.', 'The longer row has more.'],
    coach: [HELPBTN],
    readProb, planOf, graphOf, circlesOf,
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, {
    picturegraph: (window.LESSON_TOOLS_EXTRA && window.LESSON_TOOLS_EXTRA.picturegraph) || ['🔵 Picture graph', c => TK.open('picturegraph', c)],
  });
})();
