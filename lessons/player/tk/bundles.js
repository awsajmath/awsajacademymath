/* Kit tool: bundles (Hundreds, tens and ones). Key and setup keys as before: { k: 'bundles', tens, ones, hundreds? }
   (+ number with tens / ones / hundreds "?": that count is worked out from the number and hidden until shown).
   Sticks in bundles of 10 and a bucket of 100. The Hundreds bucket shows when hundreds is set (even 0), when there are
   hundreds, or once a hundred is made (as the old tool). Each column has its name over it in the picture.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a ten = break it into 10 ones; tap a hundred = break it
   into 10 tens; tap a one = make 1 ten (with 10 ones or more); tap an empty part of a column (or the bucket) = add 1 there.
   Drags as before: a ten to the Ones (break), a ten into the bucket (make 100), a hundred to the Tens (break), a ring
   around 10 ones (make 10) or 10 tens (make 100). Under the picture: Hundreds (with the bucket; behind the gear in a narrow
   tab), Tens and Ones − / +, and the Number "?". Behind the gear: Make 1 ten, Break 1 ten, Make 1 hundred, Break 1 hundred, the Hundreds bucket on / off,
   Clear. Show steps: count the hundreds, the tens, then the ones, then the number. Colours follow the material (a red
   ten breaks into 10 red ones).
   Show me (tools audit 18 Dec, Tim: "Build it as shown", 11-bundles-rebuild-before-after.png): def.demo reads the problem
   (count, make, add / take away with or without an exchange, 10 more / 10 less, compare) and plays it on its own picture
   (s.dm): the two numbers in two rows, a ring and a tie, an untie, crossed-out take-aways, the answer blue at the end with a
   Why line and a Class echo. Try it: a dashed ring around 10 ones (tap: tie 10 ones), hints under the columns, and a tied
   ten (or untied ones) glides from where it came from. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { clamp, fmt, int, num, T, NS, P2S, R2S, elC, ellipse, HELPBTN, svgPt, pt, size, esc } = TK.util;
  const RMQ = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  // a narrow tab (the A+ deck): the Tens and Ones − / + and the Number fit in one row (a slimmer number between the buttons)
  if (!document.getElementById('tk-css-bundles')) {
    const st = document.createElement('style'); st.id = 'tk-css-bundles';
    st.textContent = `.wyt.narrow[data-tool="bundles"] .wy-sg { gap: 4px; }
.wyt.narrow[data-tool="bundles"] .wy-cv { min-width: 44px; padding: 0 2px; }
.wyt[data-tool="bundles"] .wy-vals.wy-stack, .wyt[data-tool="bundles"] .wy-vals.wy-stack > * { align-items: flex-start; }`;
    document.head.appendChild(st);
  }
  const LIM = { h: 9, t: 30, o: 40 };
  const PLN = { h: 'hundred', t: 'ten', o: 'one' }, LAB = { h: 'Hundreds', t: 'Tens', o: 'Ones' }, LOW = { h: 't', t: 'o' }, UP = { o: 't', t: 'h' };
  const value = s => s.h * 100 + s.t * 10 + s.o;
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  const TOP = 64;      // the column names over the picture (drawing units)
  // columns in drawing units: [x, width]; the bucket column only when it shows
  const cols = s => s.showH ? { h: [0, 380], t: [400, 520], o: [940, 290], W: 1230 } : { t: [0, 520], o: [540, 290], W: 830 };
  const rows = s => Math.max(s.showH ? 3 : 1, Math.ceil(s.t / 4), Math.ceil(s.o / 10));
  // the sticks grow longer to fill a taller room (fluid: s._sh, the stick length draw picks for the room's shape)
  const SL = s => s._sh || 112, RS = s => SL(s) + 23;
  const FOOT = 58;      // the Try it hints under the sticks (tap a ten: untie it; tap 10 ones: tie a ten)
  const Hh = s => TOP + 24 + rows(s) * RS(s) + FOOT;
  const BY = TOP + 175;
  function box(s, c, k) {
    const C = cols(s);
    if (c === 't') return [C.t[0] + 22 + (k % 4) * 124, TOP + 20 + Math.floor(k / 4) * RS(s), 108, SL(s)];
    if (c === 'o') return [C.o[0] + 18 + (k % 10) * 26, TOP + 20 + Math.floor(k / 10) * RS(s), 14, SL(s)];
    const bw = 300, bx = 40, row = Math.floor(k / 2), col = k % 2;
    return [bx + 28 + col * (bw - 56 - 110) + (row % 2) * 10, BY - 40 - row * 13, 110, 60];
  }
  const why = (s, op, c) => {
    if (op === 'make') return c === 't' ? (s.o < 10 ? 'You need 10 ones to make a ten' : 'The tens are full') : (s.t < 10 ? 'You need 10 tens to make a hundred' : 'The bucket is full');
    if (op === 'brk') return c === 't' ? (s.t ? 'Too many ones to break another ten' : 'There are no tens to break') : (s.h ? 'Too many tens to break another hundred' : 'There are no hundreds to break');
    return op === 'add' ? 'That column is full' : 'That column is empty';
  };
  // a count that is the problem's "?" shows as "?" until it is shown (Show answer, Show steps, or a tap on its "?")
  const hid = (ctx, c) => !!(ctx.s.hq && ctx.s.hq[c]) && !ctx.shown('q' + c);
  const stick = (x, y, w = 10, h = 112) => `<rect class="st-stick" x="${x}" y="${y}" width="${w}" height="${h}" rx="3"/>`;
  function ten(x, y, h = 112) { let g = ''; for (let j = 0; j < 10; j++) g += stick(x + j * 10.6, y, 10, h); return g + `<rect class="st-b10" x="${x - 4}" y="${y + h / 2 - 6}" width="114" height="15" rx="4"/>`; }
  // a stick or a bundle of 10 for the equal groups picture (u: a tenth of a stick's length)
  function groupStick(p, x, y, u, [w, h]) {
    if (!p) return stick(x, y, w * u, h * u);
    let g = ''; for (let j = 0; j < 10; j++) g += stick(x + j * w * u / 10, y, w * u / 10.6, h * u); return g + `<rect class="st-b10" x="${x - 3}" y="${y + h * u / 2 - 5}" width="${w * u + 6}" height="${Math.max(9, u * 1.1)}" rx="4"/>`;
  }
  function hundred() {
    let g = '';
    for (let k = 0; k < 10; k++) { const bx = k * 21; for (let j = 0; j < 4; j++) g += `<rect class="st-stick" x="${bx + j * 4.5}" y="0" width="4" height="120" rx="1.5"/>`; g += `<rect class="st-b10" x="${bx - 1}" y="30" width="20" height="8" rx="2"/>`; }
    return g + `<rect class="st-b100" x="-6" y="52" width="220" height="18" rx="5"/>`;
  }
  function render(s, o) {
    const C = cols(s), W = C.W, H = Hh(s), sel = o.sel || new Set(), hi = o.hi || '';
    const isNew = (c, k) => k >= (s.seen[c] || 0) ? ' new' : '';
    let g = '';
    ['h', 't', 'o'].forEach(c => {
      if (!C[c]) return; const [x, w] = C[c];
      g += `<rect class="colbg ${c}${hi === c ? ' hi' : ''}" data-col="${c}" x="${x + 2}" y="4" width="${w - 4}" height="${H - 8}" rx="20"/>`;
      g += `<g pointer-events="none">${T(x + w / 2, 40, LAB[c], 40, 't-ink')}</g>`;
    });
    if (C.h) {
      const bx = 40, bw = 300, by = BY, bh = H - by - 30, cx = bx + bw / 2, inset = 36;
      g += `<defs><linearGradient id="wyPail" x1="0" x2="1"><stop offset="0" stop-color="var(--pail1)"/><stop offset=".4" stop-color="var(--pail2)"/><stop offset="1" stop-color="var(--pail3)"/></linearGradient></defs>`;
      g += `<path d="M${bx + 8} ${by + 4} C ${bx + 8} ${by - 74}, ${bx + bw - 8} ${by - 74}, ${bx + bw - 8} ${by + 4}" fill="none" stroke="var(--pail-edge)" stroke-width="6" stroke-linecap="round" pointer-events="none"/>`;
      g += `<path class="pail-body" data-col="h" d="M${bx} ${by} L${bx + bw} ${by} L${bx + bw - inset} ${by + bh} Q ${cx} ${by + bh + 16} ${bx + inset} ${by + bh} Z" fill="url(#wyPail)"/>`;
      g += `<ellipse cx="${cx}" cy="${by}" rx="${bw / 2}" ry="16" fill="var(--pail-in)" data-col="h"/>`;
      for (let k = 0; k < s.h; k++) {
        const [x, y] = box(s, 'h', k);
        g += `<g class="it hund${sel.has('h' + k) ? ' sel' : ''}${isNew('h', k)}" data-it="h" data-k="${k}"><g transform="translate(${x} ${y}) scale(.5)">${hundred()}</g><rect class="hit" x="${x - 6}" y="${y - 6}" width="122" height="56" rx="8"/></g>`;
      }
      g += `<path d="M${bx + 1} ${by + 2} A ${bw / 2} 16 0 0 0 ${bx + bw - 1} ${by + 2} L${bx + bw - 3} ${by + 40} L${bx + 3} ${by + 40} Z" fill="url(#wyPail)" pointer-events="none"/>` +
        `<path class="pail-rim" d="M${bx} ${by} A ${bw / 2} 16 0 0 0 ${bx + bw} ${by}" pointer-events="none"/>`;
      const ly = by + Math.min(bh * 0.48, 150), val = o.hideH ? '?' : fmt(s.h * 100);
      g += `<rect class="pail-plate" x="${cx - 88}" y="${ly - 46}" width="176" height="88" rx="14" pointer-events="none"/><g pointer-events="none">` + T(cx, ly, val, 58, 't-acc') +
        (o.hideH ? '' : T(cx, ly + 76, `${s.h} hundred${s.h === 1 ? '' : 's'}`, 24, 't-ink')) + '</g>';
    }
    for (let k = 0; k < s.t; k++) { const [x, y] = box(s, 't', k); g += `<g class="it ten${sel.has('t' + k) ? ' sel' : ''}${isNew('t', k)}" data-it="t" data-k="${k}">${ten(x, y, SL(s))}<rect class="hit" x="${x - 8}" y="${y - 6}" width="124" height="${SL(s) + 12}" rx="10"/></g>`; }
    for (let k = 0; k < s.o; k++) { const [x, y] = box(s, 'o', k); g += `<g class="it one${sel.has('o' + k) ? ' sel' : ''}${isNew('o', k)}" data-it="o" data-k="${k}">${stick(x, y, 12, SL(s))}<rect class="hit" x="${x - 6}" y="${y - 6}" width="24" height="${SL(s) + 12}" rx="6"/></g>`; }
    // Try it (mockup panel E): a dashed ring round 10 ones when a ten can be tied, and a short hint under each column
    if (s.o >= 10 && !o.bare) { const b0 = box(s, 'o', 0), b9 = box(s, 'o', 9); g += `<rect class="b-ring" x="${b0[0] - 11}" y="${b0[1] - 11}" width="${b9[0] + b9[2] - b0[0] + 22}" height="${b0[3] + 22}" rx="16" fill="none" stroke="var(--dm-blue, #1857b8)" stroke-width="4" stroke-dasharray="12 8" pointer-events="none"/>`; }
    if (!o.bare) g += `<g pointer-events="none">${T(C.t[0] + C.t[1] / 2, H - 36, s.t ? 'tap a ten: untie it' : 'tap here: add a ten', 27, 't-acc')}${T(C.o[0] + C.o[1] / 2, H - 36, s.o >= 10 ? 'tap: tie 10 ones' : 'tap here: add a one', 27, 't-acc')}</g>`;
    s.seen = { h: s.h, t: s.t, o: s.o };
    return { svg: `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Hundreds, tens and ones">${g}</svg>`, W, H };
  }
  /* ---------------- Show me (tools audit 18 Dec, Tim picked "Build it as shown": 11-bundles-rebuild-before-after.png).
     The set-up is only { tens, ones } (often the problem's answer or one addend), so the plan reads the problem itself:
       count   "2 tens 6 ones = ?", "Write the number": count the tens 10, 20, count on the ones 21 … 26, the number last
       make    "56 = __ tens __ ones": the same count, the tens and ones are the answer
       add     "63 + 29": the two numbers in two rows; add the ones; 10 ones or more: a ring, tie 10 ones into 1 ten (the new
               bundle glides to the tens); add the tens; the answer
       take    "63 − 27": make 63; not enough ones: untie 1 ten into 10 ones; take away (cross out) the ones, then the tens
       shift   "43 + 10", "10 more / less than 43", "1 more than 42": one ten (one) slides in or out; only that place changes
       both    "10 less and 10 more than 32"
       compare two numbers in two rows: more tens is greater; the same tens: more ones
     Anything else: count the set-up's number (the number hidden until the last step), when the problem's answer is that
     number (or the problem has no answer). Never a plan that does not land on the problem's answer. Tens and ones only:
     no plan with hundreds on the mat, over 199, or not whole. The picture in Show me is the plan's own (s.dm), drawn to
     fill the room; each step glides the bundles from the step before (morph). */
  const DW = 1010, DTW = 592, DOX = 610, DOW = 400, PT = 5, PO = 10, PIT = 113, PIO = 37, OSW = 16, LABH = 42, NOTEH = 54;
  const DMG = '#1e8a4c', DMR = '#c0392b', DMB = 'var(--dm-blue, #1857b8)';
  const Y = x => `<span class="dm-y">${x}</span>`, A = x => `<span class="dm-a">${x}</span>`, Bb = x => `<b>${x}</b>`;
  const pl = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`, tw = n => pl(n, 'ten'), ow = n => pl(n, 'one');
  const cl = o => JSON.parse(JSON.stringify(o));
  // the plan's picture: tens T and ones O ({ id, r: row, s: '' | new | ghost | dim | x, l: label }), two rows (a dashed line
  // between), the ones together (oAll), a ring around ones [i, j], an arrow (tie / untie), notes under the columns
  function bag() {
    let n = 0;
    const mk = c => (k, r, s) => Array.from({ length: Math.max(0, k) }, () => ({ id: c + (n++), r: r || 0, s: s || '' }));
    return { T: mk('t'), O: mk('o'), D: two => ({ two: !!two, T: [], O: [], oAll: false, ring: null, arrow: null, nt: null, no: null, lit: null, from: null }) };
  }
  const live = it => it.s !== 'x' && it.s !== 'ghost' && it.s !== 'dim';
  // where everything goes for a room H high (the picture is DW wide): the stick length fits the fullest row
  function lay(D0, H) {
    let D = D0; const PD = D.pad ? 78 : 0;      // Try it: room under each row for the + box, and the sticks laid out for the whole number
    if (D.pad) { D = Object.assign({}, D, { T: D.T.slice(), O: D.O.slice() }); Object.keys(D.pad).forEach(k => { const L = k[2] === '1' ? D.T : D.O, r = +k[0]; for (let i = L.filter(x => !D.two || x.r === r).length; i < D.pad[k]; i++) L.push({ id: 'z' + k + i, r, s: '' }); }); }
    const top = TOP + 10, bot = H - 14 - (!PD && (D.nt || D.no) ? NOTEH : 0), mid = (top + bot) / 2;
    const zr = D.two ? [[top, mid - PD], [mid, bot - PD]] : [[top, bot - PD]];
    const lab = { t: D.T.some(x => x.l), o: D.O.some(x => x.l) };
    const tG = zr.map((z, r) => D.T.filter(x => !D.two || x.r === r));
    const oAll = D.oAll || !D.two, oZ = oAll ? [[top, bot - PD]] : zr, oG = oZ.map((z, r) => D.O.filter(x => oAll || x.r === r));
    const lines = (n, P) => Math.max(1, Math.ceil(n / P)), gap = 26;
    const per = (z, n, P, lb) => (z[1] - z[0] - 16) / lines(n, P) - (lb ? LABH : 0) - gap;
    // two rows: each row's tens on one line (a long row gets narrower bundles), so the sticks keep their length
    const tp = D.two ? Math.max(PT, ...tG.map(g => g.length)) : PT, tpit = Math.min(PIT, (DTW - 34) / tp), tbw = Math.min(93, tpit - 14);
    let L = 230;
    tG.forEach((g, r) => { L = Math.min(L, per(zr[r], g.length, tp, lab.t)); });
    oG.forEach((g, r) => { L = Math.min(L, per(oZ[r], g.length, PO, lab.o)); });
    L = Math.max(48, Math.floor(L));
    const lh = lb => (lb ? LABH : 0) + L + gap, bh = (n, P, lb) => lines(n, P) * lh(lb) - gap;
    const pos = {};
    const place = (g, P, x0, pit, w, lb, ys) => g.forEach((it, j) => { pos[it.id] = [x0 + (j % P) * pit, ys + Math.floor(j / P) * lh(lb) + (lb ? LABH : 0), w, L]; });
    zr.forEach((z, r) => {
      const hT = bh(tG[r].length, tp, lab.t), hO = D.two && !oAll ? bh(oG[r].length, PO, lab.o) : !D.two ? bh(oG[0].length, PO, lab.o) : 0;
      const ys = z[0] + (z[1] - z[0] - Math.max(hT, hO)) / 2;
      place(tG[r], tp, 26, tpit, tbw, lab.t, ys);
      if (!D.two) place(oG[0], PO, DOX + 22, PIO, OSW, lab.o, ys);
      else if (!oAll) place(oG[r], PO, DOX + 22, PIO, OSW, lab.o, ys);
    });
    if (D.two && oAll) { const z = oZ[0], hO = bh(oG[0].length, PO, lab.o); place(oG[0], PO, DOX + 22, PIO, OSW, lab.o, z[0] + (z[1] - z[0] - hO) / 2); }
    return { pos, L, mid: D.two ? mid : null, oAll, H, zr };
  }
  const bbox = (G, ids) => {
    const P = ids.map(id => G.pos[id]).filter(Boolean); if (!P.length) return null;
    const x0 = Math.min(...P.map(p => p[0])), y0 = Math.min(...P.map(p => p[1])), x1 = Math.max(...P.map(p => p[0] + p[2])), y1 = Math.max(...P.map(p => p[1] + p[3]));
    return [x0, y0, x1 - x0, y1 - y0];
  };
  const ringBox = (D, G) => { if (!D.ring) return null; const b = bbox(G, D.O.slice(D.ring[0], D.ring[1] + 1).map(x => x.id)); return b && [b[0] - 13, b[1] - 13, b[2] + 26, b[3] + 26]; };
  const arrowPath = (x0, y0, x1, y1, c, id) => {
    const a = Math.atan2(y1 - y0, x1 - x0), h = 22, w = 14, bx = x1 - h * Math.cos(a), by = y1 - h * Math.sin(a);
    return `<g data-id="${id}" pointer-events="none"><path d="M${x0} ${y0}L${bx} ${by}" stroke="${c}" stroke-width="7" stroke-linecap="round" fill="none"/>` +
      `<path d="M${x1} ${y1}L${bx - w * Math.sin(a)} ${by + w * Math.cos(a)}L${bx + w * Math.sin(a)} ${by - w * Math.cos(a)}Z" fill="${c}"/></g>`;
  };
  // a bundle in Show me: a little narrower than Try it's, so a row of 5 keeps a gap between the bands
  function tenD(x, y, h, w) { const p = w / 9.9; let g = ''; for (let j = 0; j < 10; j++) g += stick(x + j * p, y, p - 1, h); return g + `<rect class="st-b10" x="${x - 4}" y="${y + h / 2 - 7}" width="${w + 8}" height="15" rx="4"/>`; }
  function renderDemo(D, H) {
    const G = lay(D, H), W = DW, L = G.L; let g = '';
    [['t', 0, DTW, 'Tens'], ['o', DOX, DOW, 'Ones']].forEach(([c, x, w, t]) => {
      g += `<rect class="colbg ${c}" x="${x + 2}" y="4" width="${w - 4}" height="${H - 8}" rx="20" style="cursor:default"/>`;
      g += `<g pointer-events="none">${T(x + w / 2, 40, t, 40, 't-ink')}</g>`;
    });
    // the place being looked at (compare): a soft band behind each row's tens (or ones)
    if (D.lit) {
      const A0 = D.lit === 't' ? D.T : D.O, rows = D.two && !(D.lit === 'o' && G.oAll) ? [0, 1] : [null];
      rows.forEach(r => { const b = bbox(G, A0.filter(x => r == null || x.r === r).map(x => x.id)); if (b) g += `<rect data-id="lit${r}" x="${b[0] - 14}" y="${b[1] - 14}" width="${b[2] + 28}" height="${b[3] + 28}" rx="16" fill="${DMB}" fill-opacity=".12" stroke="${DMB}" stroke-width="4" pointer-events="none"/>`; });
    }
    if (G.mid) g += `<path d="M18 ${G.mid}H${G.oAll ? DTW - 14 : W - 18}" stroke="#9A8F80" stroke-width="3" stroke-dasharray="12 10" pointer-events="none"/>`;
    const lab = (x, y, t, fs) => `<text data-id="${t[0]}" x="${x}" y="${y}" text-anchor="middle" font-size="${fs}" font-weight="700" fill="${DMB}" pointer-events="none">${t[1]}</text>`;
    const cross = (it, x, y, w, h) => it.s === 'x' ? `<g data-id="${it.id}x" pointer-events="none" stroke="${DMR}" stroke-width="7" stroke-linecap="round"><path d="M${x - 6} ${y + 8}L${x + w + 6} ${y + h - 8}"/>${w > 40 ? `<path d="M${x + w + 6} ${y + 8}L${x - 6} ${y + h - 8}"/>` : ''}</g>` : '';
    D.T.forEach(it => {
      const p = G.pos[it.id]; if (!p) return; const [x, y, w, h] = p, op = it.s === 'ghost' || it.s === 'soft' ? 0.28 : it.s === 'x' ? 0.35 : 1;
      g += `<g class="dm-it" data-id="${it.id}" opacity="${op}">${tenD(x, y, h, w)}` +
        (it.s === 'new' ? `<rect x="${x - 12}" y="${y - 10}" width="${w + 24}" height="${h + 20}" rx="12" fill="none" stroke="${DMG}" stroke-width="4" stroke-dasharray="12 8"/>` : '') + '</g>';
      if (it.s === 'ghost') g += `<rect data-id="${it.id}g" x="${x - 12}" y="${y - 10}" width="${w + 24}" height="${h + 20}" rx="12" fill="none" stroke="${DMR}" stroke-width="4" stroke-dasharray="12 8" pointer-events="none"/>`;
      g += cross(it, x, y, w, h);
      if (it.l) g += lab(x + w / 2, y - 12, ['L' + it.id, it.l], 32);
    });
    D.O.forEach(it => {
      const p = G.pos[it.id]; if (!p) return; const [x, y, w, h] = p, op = it.s === 'dim' ? 0.3 : it.s === 'x' ? 0.35 : 1;
      g += `<g class="dm-it" data-id="${it.id}" opacity="${op}">${stick(x, y, w, h).replace('/>', it.s === 'new' ? ' style="fill:#f6d9a0"/>' : '/>')}</g>` + cross(it, x, y, w, h);
      if (it.l) g += lab(x + w / 2, y - 12, ['L' + it.id, it.l], it.l.length > 2 ? 19 : 24);
    });
    const rb = ringBox(D, G), tb = D.tring && bbox(G, D.T.slice(0, 10).map(x => x.id));
    if (tb) g += `<rect data-id="ring" x="${tb[0] - 9}" y="${tb[1] - 9}" width="${tb[2] + 18}" height="${tb[3] + 18}" rx="18" fill="none" stroke="${DMB}" stroke-width="5" pathLength="100" stroke-dasharray="100 0" pointer-events="none"/>`;
    if (rb) g += `<rect data-id="ring" x="${rb[0]}" y="${rb[1]}" width="${rb[2]}" height="${rb[3]}" rx="18" fill="none" stroke="${DMB}" stroke-width="5" pathLength="100" stroke-dasharray="100 0" pointer-events="none"/>`;
    if (D.arrow === 'tie' && rb) {
      const nw = D.T.find(x => x.s === 'new'), p = nw && G.pos[nw.id];
      if (p) g += arrowPath(rb[0] - 6, rb[1] + rb[3] / 2, p[0] + p[2] + 20, p[1] + p[3] / 2, DMG, 'arrow');
    }
    if (D.arrow === 'untie') {
      const gh = D.T.find(x => x.s === 'ghost'), p = gh && G.pos[gh.id], nb = bbox(G, D.O.filter(x => x.s === 'new').map(x => x.id));
      if (p && nb) g += arrowPath(p[0] + p[2] + 16, p[1] + p[3] / 2, Math.max(p[0] + p[2] + 60, nb[0] - 14), Math.min(Math.max(p[1] + p[3] / 2, nb[1] + 20), nb[1] + nb[3] - 20), DMR, 'arrow');
    }
    const note = (n, x) => n ? `<text data-id="n${x}" x="${x}" y="${H - 30}" text-anchor="middle" font-size="34" font-weight="700" fill="${n.c === 'g' ? DMG : n.c === 'r' ? DMR : 'var(--ink)'}" pointer-events="none">${esc(n.t)}</text>` : '';
    g += note(D.nt, DTW / 2) + note(D.no, DOX + DOW / 2);
    return { svg: `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Tens and ones">${g}</svg>`, W, H, L };
  }
  // one move of the Show me, on the shared motion kit (tk/motion.js): it waits `delay`, then plays
  const mover = (q, base) => (el, kf, o) => { o = Object.assign({ delay: 0 }, base, o); const T = o.delay + o.duration, n = kf.length - 1;
    q.to(el, [Object.assign({}, kf[0], { offset: 0 })].concat(kf.map((k, i) => Object.assign({ easing: o.easing }, k, { offset: (o.delay + o.duration * (k.offset != null ? k.offset : i / n)) / T }))), { ms: T, with: true }); };
  // one step to the next: what moved glides from where it was (a new ten from the ring, untied ones from their ten, a
  // ten that slides in from the right), what is new fades in (labels one after another), a ring draws first
  function morph(ctx, D0, D1) {
    const svg = ctx.svg(), H = ctx._dmH; if (!svg || !H || !Element.prototype.animate) return null;
    const G0 = lay(D0, H), G1 = lay(D1, H), ring = (D1.ring && !D0.ring) || (D1.tring && !D0.tring) ? 480 : 0;
    const had = new Set((renderDemo(D0, H).svg.match(/data-id="[^"]+"/g) || []).map(x => x.slice(9, -1)));
    const st0 = {}; D0.T.concat(D0.O).forEach(it => { st0[it.id] = it.s; });
    const mq = window.AwsajMotion.seq(svg), go0 = mover(mq, { duration: 550, easing: 'cubic-bezier(.3,.7,.25,1)' });
    let k = 0, kl = 0, moves = 0; const go = (...x) => { moves++; go0(...x); };
    svg.querySelectorAll('[data-id]').forEach(el => {
      const id = el.dataset.id, op = +(el.getAttribute('opacity') || 1);
      if (id === 'ring') { if (ring) go(el, [{ strokeDasharray: '0 100' }, { strokeDasharray: '100 0' }], { duration: ring - 40, easing: 'ease-out' }); return; }
      const b = G1.pos[id];
      if (el.classList.contains('dm-it') && b) {
        let a = G0.pos[id]; const f = D1.from && D1.from[id];
        if (f) {
          const src = f === '@ring' ? ringBox(D1, G1) : f === '@right' ? [b[0] + 260, b[1], b[2], b[3]] : G0.pos[f] || G1.pos[f];
          if (src) a = [src[0] + src[2] / 2 - b[2] / 2, src[1] + src[3] / 2 - b[3] / 2];
        }
        const d = a ? [a[0] - b[0], a[1] - b[1]] : null;
        if (d && (Math.abs(d[0]) > 0.5 || Math.abs(d[1]) > 0.5)) go(el, [{ transform: `translate(${d[0]}px,${d[1]}px)`, opacity: f ? 0.4 : op }, { transform: 'translate(0px,0px)', opacity: op }], { delay: f ? ring + (k++) * 30 : 0, duration: f ? 800 : 600 });
        else if (!a) go(el, [{ opacity: 0, transform: 'translate(0px,-30px)' }, { opacity: op, transform: 'translate(0px,0px)' }], { delay: ring + (k++) * 40, duration: 420 });
        else if (st0[id] !== undefined && op !== 1) go(el, [{ opacity: 1 }, { opacity: op }], { delay: ring + (k++) * 45, duration: 450 });
        return;
      }
      if (had.has(id)) return;
      if (id[0] === 'L') go(el, [{ opacity: 0, transform: 'translate(0px,12px)' }, { opacity: 1, transform: 'translate(0px,0px)' }], { delay: (kl++) * 170, duration: 300 });
      else go(el, [{ opacity: 0 }, { opacity: 1 }], { delay: ring + 350 + (/x$/.test(id) ? (k++) * 45 : 0), duration: 380 });
    });
    // nothing new in the picture (the answer step): what is there lights up one after another, read tens first
    if (!moves) svg.querySelectorAll('.dm-it').forEach((el, i) => { const op = +(el.getAttribute('opacity') || 1); go(el, [{ opacity: op }, { opacity: op * 0.25, offset: 0.4 }, { opacity: op }], { delay: Math.min(i, 24) * 70, duration: 420 }); });
    return mq.play();
  }
  // the plan's steps for the frame: each sets the picture (s.dm); going forward it glides from the step before
  const frameSteps = list => list.map((x, i) => {
    const j = JSON.stringify(x.D), prev = i ? list[i - 1].D : null;
    return { say: x.say, run: S => { S.dm = JSON.parse(j); }, anim: prev ? ctx => morph(ctx, prev, x.D) : null };
  });
  const list = (a, b) => { const L = []; for (let v = a; v <= b; v++) L.push(v); return L; };
  const runOn = (a, b) => b - a < 5 ? list(a, b).join(', ') : `${a}, ${a + 1} … ${b}`;
  const tensOf = n => Math.floor(n / 10), onesOf = n => n % 10;

  // count tens and ones (the number hidden until the last step); make: "56 = __ tens __ ones" (the counts are the answer)
  function countPlan(t, o, make) {
    const K = bag(), st = []; let D = K.D(false); D.T = K.T(t); D.O = K.O(o);
    const n = t * 10 + o;
    if (o >= 10) {         // 14 ones: tie a ten first
      let D1 = cl(D); D1.ring = [0, 9]; st.push({ say: `${t ? tw(t) + ' and ' : ''}${ow(o)}. 10 ones can make 1 ten.`, D: D1 });
      const D2 = cl(D1); D2.O.slice(0, 10).forEach(x => { x.s = 'dim'; }); const nw = K.T(1, 0, 'new'); D2.T = D2.T.concat(nw); D2.arrow = 'tie'; D2.nt = { t: '+1 ten', c: 'g' }; D2.from = { [nw[0].id]: '@ring' };
      st.push({ say: `Tie 10 ones into 1 ten. Now ${tw(t + 1)} and ${ow(o - 10)}.`, D: D2 });
      D = cl(D2); D.O = D.O.slice(10); D.T.forEach(x => { x.s = ''; }); D.ring = null; D.arrow = null; D.nt = null; D.from = null;
      t += 1; o -= 10;
    }
    if (!st.length && !(t && o)) st.push({ say: t ? 'Each bundle is 1 ten. It has 10 sticks.' : 'Each stick is 1 one.', D });
    if (t) { D = cl(D); D.T.forEach((x, i) => { x.l = String((i + 1) * 10); }); st.push({ say: `Count the tens: ${Bb(list(1, t).map(v => v * 10).join(', '))}.${make ? ` That is ${Bb(tw(t))}.` : ''}`, D }); }
    if (o) { D = cl(D); D.O.forEach((x, i) => { x.l = String(t * 10 + i + 1); }); st.push({ say: `${t ? 'Count on the ones' : 'Count the ones'}: ${Bb(runOn(t * 10 + 1, n))}.${make ? ` That is ${Bb(ow(o))}.` : ''}`, D }); }
    const echo = t && o ? `${Bb(tw(t))} is ${Bb(t * 10)}. ${Bb(o)} more is ${Bb(n)}.` : t ? `${Bb(tw(t))} is ${Bb(n)}.` : `${Bb(ow(o))} is ${Bb(n)}.`;
    const why = t ? 'A bundle is 10, so count the tens first.' : 'Each stick is 1.';
    const say = make ? `${n} is ${A(t)} ten${t === 1 ? '' : 's'} and ${A(o)} one${o === 1 ? '' : 's'}.` : `${t ? tw(t) + (o ? ' and ' : '') : ''}${o || !t ? ow(o) : ''} is ${A(n)}.`;
    st.push({ say: say + TK.EQ.end(why, echo), D: cl(D) });
    return st;
  }
  // add: the two numbers in two rows, the ones, a ten tied when there are 10 ones or more, the tens, the answer
  function addPlan(a, b, tensOnly, lead) {
    const K = bag(), st = [], ta = tensOf(a), oa = onesOf(a), tb = tensOf(b), ob = onesOf(b), os = oa + ob, x = os >= 10, R = a + b;
    let D = K.D(true); D.T = K.T(ta, 0).concat(K.T(tb, 1)); D.O = K.O(oa, 0).concat(K.O(ob, 1));
    st.push({ say: tensOnly ? `Make ${Y(ta)} tens and ${Y(tb)} tens.` : `Make ${Y(a)} and ${Y(b)}.`, D });
    if (os) { D = cl(D); D.oAll = true; D.no = { t: ow(os), c: 'k' }; st.push({ say: `Add the ones: ${oa} + ${ob} = ${Bb(os)}.`, D }); }
    if (x) {
      D = cl(D); D.ring = [0, 9]; D.O.slice(0, 10).forEach(i => { i.s = 'dim'; }); const nw = K.T(1, 1, 'new'); D.T = D.T.concat(nw);
      D.arrow = 'tie'; D.nt = { t: '+1 ten', c: 'g' }; D.no = null; D.from = { [nw[0].id]: '@ring' };
      st.push({ say: `${os} ones is too many. Tie 10 ones into ${Bb('1 ten')}.`, D });
      D = cl(D); D.O = D.O.slice(10); D.T.forEach(i => { i.s = ''; }); D.ring = null; D.arrow = null; D.nt = null; D.from = null;
    }
    const tt = ta + tb + (x ? 1 : 0), oo = os % 10;
    D = cl(D); D.lit = 't'; D.nt = { t: tw(tt), c: 'k' }; D.no = oo ? { t: ow(oo), c: 'k' } : null;
    st.push({ say: tb || x ? `Add the tens: ${ta}${tb ? ' + ' + tb : ''}${x ? ' + 1' : ''} = ${Bb(tt)}.` : `The tens stay ${Bb(ta)}.`, D });
    D = cl(D); D.lit = null;
    // 10 tens or more: they make 1 hundred, said and ringed before the answer
    if (tt >= 10) { D = cl(D); D.tring = 1; st.push({ say: `Ring 10 tens. 10 tens make ${Bb('1 hundred')}.` + (tt > 10 ? `<br>${tw(tt - 10)} more.` : ''), D }); D = cl(D); }
    if (tensOnly) st.push({ say: `${ta} tens + ${tb} tens = ${A(tt)} tens. That is ${R}.` + TK.EQ.end(`${ta} + ${tb} = ${tt}, so ${tt} tens.`, `${Bb(ta)} tens and ${Bb(tb)} tens is ${Bb(tt)} tens.`), D });
    else st.push({ say: `${lead ? lead(A(R)) : `${a} + ${b} = ${A(R)}`}.` + TK.EQ.end(TK.EQ.placeWhy('+', [a, b]) || `${tw(tt)}${oo ? ' and ' + ow(oo) : ''} is ${R}.`, x ? `Ones first. Tie a ten. ${Bb(R)}.` : !os ? `Add the tens. ${Bb(R)}.` : `Ones first, then tens. ${Bb(R)}.`), D });
    return st;
  }
  // take away: make the number, untie a ten when there are not enough ones, cross out the ones, then the tens
  function subPlan(a, b, lead) {
    const K = bag(), st = [], ta = tensOf(a), oa = onesOf(a), tb = tensOf(b), ob = onesOf(b), x = oa < ob, R = a - b;
    let D = K.D(false); D.T = K.T(ta); D.O = K.O(oa);
    st.push({ say: `Make ${Y(a)}: ${tw(ta)} and ${ow(oa)}.`, D });
    if (x) {
      D = cl(D); const gh = D.T[D.T.length - 1]; gh.s = 'ghost'; const nw = K.O(10, 0, 'new'); D.O = D.O.concat(nw); D.arrow = 'untie';
      D.from = {}; nw.forEach(i => { D.from[i.id] = gh.id; });
      st.push({ say: `${oa} − ${ob}? Not enough ones. Untie ${Bb('1 ten')} into 10 ones: ${tw(ta - 1)} and ${Bb(oa + 10)} ones.`, D });
      D = cl(D); D.T = D.T.filter(i => i.s !== 'ghost'); D.O.forEach(i => { i.s = ''; }); D.arrow = null; D.from = null;
    }
    const oh = x ? oa + 10 : oa, th = x ? ta - 1 : ta;
    if (ob) { D = cl(D); D.O.slice(oh - ob).forEach(i => { i.s = 'x'; }); D.no = { t: `${oh - ob} left`, c: 'k' }; st.push({ say: `Take away ${ow(ob)}: ${oh} − ${ob} = ${Bb(oh - ob)}.`, D }); }
    if (tb) { D = cl(D); D.T.slice(th - tb).forEach(i => { i.s = 'x'; }); D.nt = { t: `${th - tb} left`, c: 'k' }; st.push({ say: `Take away ${tw(tb)}: ${th} − ${tb} = ${Bb(th - tb)}.`, D }); }
    else if (ob) { D = cl(D); D.nt = { t: `${th} left`, c: 'k' }; }
    st.push({ say: `${lead ? lead(A(R)) : `${a} − ${b} = ${A(R)}`}.` + TK.EQ.end(TK.EQ.placeWhy('-', [a, b]) || `Check: ${R} + ${b} = ${a}.`, x ? `Untie a ten. Take away. ${Bb(R)}.` : !ob ? `Take away the tens. ${Bb(R)}.` : `Ones first, then tens. ${Bb(R)}.`), D: cl(D) });
    return st;
  }
  // 10 more / 10 less (1 more / 1 less, not across a ten): one ten (one) slides in or out, only that place changes
  function shiftPlan(N, k, more, lead) {
    const K = bag(), st = [], t = tensOf(N), o = onesOf(N), R = more ? N + k : N - k, ten = k === 10, w = ten ? 'ten' : 'one';
    let D = K.D(false); D.T = K.T(t); D.O = K.O(o);
    st.push({ say: `Make ${Y(N)}: ${tw(t)} and ${ow(o)}.`, D });
    D = cl(D);
    const P = ten ? 'T' : 'O', has = ten ? t : o, now = more ? has + 1 : has - 1;
    if (more) { const nw = K[P](1, 0, 'new'); D[P] = D[P].concat(nw); D.from = { [nw[0].id]: '@right' }; }
    else D[P][D[P].length - 1].s = 'ghost';
    D[ten ? 'nt' : 'no'] = { t: `${more ? '+' : '−'}1 ${w}`, c: more ? 'g' : 'r' };
    const stay = ten ? `The ones stay ${o}.` : `The tens stay ${t}.`;
    st.push({ say: `${more ? 'Add' : 'Take away'} ${Bb('1 ' + w)}. ${Bb(pl(has, w) + ' → ' + pl(now, w))}.`, D });
    D = cl(D); D.from = null; D[P].forEach(x => { if (x.s === 'new') x.s = ''; }); D[P] = D[P].filter(x => x.s !== 'ghost');
    D.nt = { t: pl(ten ? now : t, 'ten'), c: ten ? 'g' : 'k' }; D.no = { t: pl(ten ? o : now, 'one'), c: ten ? 'k' : 'g' };
    st.push({ say: `Read it: ${pl(ten ? now : t, 'ten')} and ${pl(ten ? o : now, 'one')}. ${lead(A(R))}.` +
      TK.EQ.end(`${k} ${more ? 'more' : 'less'} is 1 ${more ? 'more' : 'less'} ${w}. ${stay}`, `${k} ${more ? 'more' : 'less'}. One ${more ? 'more' : 'less'} ${w}. ${Bb(R)}.`), D });
    return st;
  }
  // round to the nearest 10: the two tens it is between, then the ones decide (5 or more: 1 more ten; 4 or less: the tens stay)
  function roundPlan(N) {
    const K = bag(), st = [], t = tensOf(N), o = onesOf(N), up = o >= 5, R = (t + (up ? 1 : 0)) * 10;
    let D = K.D(false); D.T = K.T(t); D.O = K.O(o);
    st.push({ say: `Make ${Y(N)}: ${tw(t)} and ${ow(o)}.`, D });
    D = cl(D); D.lit = 't'; D.nt = { t: `${t * 10} or ${t * 10 + 10}?`, c: 'k' };
    st.push({ say: `Look at the tens. ${N} is between ${Bb(t * 10)} and ${Bb(t * 10 + 10)}.`, D });
    D = cl(D); D.lit = 'o'; D.no = { t: up ? '5 or more' : '4 or less', c: up ? 'g' : 'r' };
    st.push({ say: `Look at the ones: ${Bb(o)}. That is ${up ? '5 or more, so round up' : '4 or less, so round down'}.`, D });
    D = cl(D); D.lit = null; D.no = null; D.O.forEach(x => { x.s = 'dim'; });
    if (up) { const nw = K.T(1, 0, 'new'); D.T = D.T.concat(nw); D.from = { [nw[0].id]: '@right' }; }
    D.nt = { t: tw(R / 10), c: 'k' };
    const far = o === 5 ? `5 is in the middle. We round 5 up.` : `${N} is ${up ? 10 - o : o} away from ${R}, but ${up ? o : 10 - o} away from ${up ? t * 10 : t * 10 + 10}.`;
    st.push({ say: `${N} rounds to ${A(R)}.` + TK.EQ.end(far, `${Bb(N)} to the nearest 10 is ${Bb(R)}.`), D });
    return st;
  }
  function bothPlan(N) {
    const K = bag(), st = [], t = tensOf(N), o = onesOf(N);
    const D = K.D(false); D.T = K.T(t); D.O = K.O(o);
    st.push({ say: `Make ${Y(N)}: ${tw(t)} and ${ow(o)}.`, D });
    const D1 = cl(D), nw = K.T(1, 0, 'new'); D1.T = D1.T.concat(nw); D1.from = { [nw[0].id]: '@right' }; D1.nt = { t: '+1 ten', c: 'g' };
    st.push({ say: `10 more: 1 more ten. ${tw(t + 1)} and ${ow(o)} is ${A(N + 10)}.`, D: D1 });
    const D2 = cl(D); D2.T[t - 1].s = 'ghost'; D2.nt = { t: '−1 ten', c: 'r' };
    st.push({ say: `10 less: 1 less ten. ${tw(t - 1)} and ${ow(o)} is ${A(N - 10)}.` + TK.EQ.end(`Only the tens change. The ones stay ${o}.`, `10 more is ${Bb(N + 10)}. 10 less is ${Bb(N - 10)}.`), D: D2 });
    return st;
  }
  function both1Plan(N) {
    const K = bag(), st = [], t = tensOf(N), o = onesOf(N), T = v => `${t ? tw(t) + ' and ' : ''}${ow(v)}`;
    const D = K.D(false); D.T = K.T(t); D.O = K.O(o);
    st.push({ say: `Make ${Y(N)}: ${T(o)}.`, D });
    const D1 = cl(D), nw = K.O(1, 0, 'new'); D1.O = D1.O.concat(nw); D1.from = { [nw[0].id]: '@right' }; D1.no = { t: '+1 one', c: 'g' };
    st.push({ say: `1 more: 1 more one. ${T(o + 1)} is ${A(N + 1)}.`, D: D1 });
    const D2 = cl(D); D2.O[o - 1].s = 'x'; D2.no = { t: '−1 one', c: 'r' };
    st.push({ say: `1 less: 1 less one. ${T(o - 1)} is ${A(N - 1)}.` + TK.EQ.end(t ? `Only the ones change. The tens stay ${t}.` : 'Only the ones change.', `1 more is ${Bb(N + 1)}. 1 less is ${Bb(N - 1)}.`), D: D2 });
    return st;
  }
  // 1 ten = 10 ones: the tens untie into ones
  function untiePlan(t) {
    const K = bag(), st = [];
    const D = K.D(false); D.T = K.T(t);
    st.push({ say: `Make ${Y(tw(t))}.`, D });
    const D1 = cl(D); D1.T.forEach(x => { x.s = 'ghost'; }); D1.from = {}; D1.arrow = 'untie';
    D1.T.forEach(x => { K.O(10, 0, 'new').forEach(o => { D1.O.push(o); D1.from[o.id] = x.id; }); });
    st.push({ say: `Untie ${t === 1 ? 'the ten' : 'each ten'}. ${t === 1 ? 'It makes' : 'Each makes'} 10 ones.`, D: D1 });
    const D2 = cl(D1); D2.T = []; D2.O.forEach((x, i) => { x.s = ''; if ((i + 1) % 10 === 0) x.l = String(i + 1); }); D2.arrow = null; D2.from = null;
    st.push({ say: `${tw(t)} is ${A(t * 10)} ones.` + TK.EQ.end('A bundle is 10 ones tied together.', `${Bb(tw(t))} is ${Bb(t * 10)} ones.`), D: D2 });
    return st;
  }
  // compare: both numbers in two rows; the tens first, the same tens: the ones
  function cmpPlan(a, b, ask) {
    const K = bag(), st = [], ta = tensOf(a), oa = onesOf(a), tb = tensOf(b), ob = onesOf(b), big = Math.max(a, b), sm = Math.min(a, b), c = a > b ? '>' : '<';
    const D = K.D(true); D.T = K.T(ta, 0).concat(K.T(tb, 1)); D.O = K.O(oa, 0).concat(K.O(ob, 1));
    st.push({ say: `Make ${Y(a)} and ${Y(b)}.`, D });
    const D1 = cl(D); D1.lit = 't';
    let why, echo;
    if (ta !== tb) {
      st.push({ say: `Look at the tens: ${tw(ta)} and ${tw(tb)}. ${Bb(tw(Math.max(ta, tb)))} is more.`, D: D1 });
      why = 'More tens makes a greater number.'; echo = `${Bb(tw(Math.max(ta, tb)))} is more. ${Bb(big)} is greater.`;
    } else {
      st.push({ say: `Look at the tens: both have ${tw(ta)}. The same.`, D: D1 });
      const D2 = cl(D); D2.lit = 'o';
      st.push({ say: `Look at the ones: ${ow(oa)} and ${ow(ob)}. ${Bb(ow(Math.max(oa, ob)))} is more.`, D: D2 });
      why = 'The tens are the same, so the ones decide.'; echo = `Same tens. More ones. ${Bb(big)} is greater.`;
    }
    const so = ask === 'small' ? `So ${a} ${A(esc(c))} ${b}. ${A(sm)} is smaller.` : `So ${a} ${A(esc(c))} ${b}. ${A(big)} is greater.`;
    st.push({ say: so + TK.EQ.end(why, echo), D: cl(D) });
    return st;
  }

  // read the problem: which plan, with which numbers (null: no plan)
  function readProb(P, S0) {
    const text = String(P.text || '').replace(/Feedback[\s\S]*$/, '').replace(/([a-z★])\.(?=\d)/gi, '$1. ').replace(/(\d),(?=\d{3}(?!\d))/g, '$1')
      .replace(/(\d) (cm|mm|km|m|kg|g|ml|AED|dirhams?|fils|cents?|¢)(?= [+−–=-] )/g, '$1').replace(/([+−–-] \d+) (?:cm|mm|km|m|kg|g|ml|AED|dirhams?|fils|cents?|¢)(?= =)/g, '$1');      // 36 cm + 20 cm = 36 + 20
    const ans = (P.ans || []).map(Number).filter(Number.isFinite), has = v => ans.some(x => Math.abs(x - v) < 1e-9);
    const t0 = S0.t, o0 = S0.o, n0 = t0 * 10 + o0, ok = n => Number.isInteger(n) && n >= 0 && n <= 99;
    const lands = (...v) => !ans.length || v.every(has);
    const inText = v => new RegExp(`(?<![\\d.])${v}(?![\\d]|\\.\\d)`).test(text);
    let m;
    // 10 more / 10 less (1 more / 1 less)
    const both = N => ok(N) && N >= 10 && [N, N + 10, N - 10].includes(n0) && lands(N + 10, N - 10) ? { kind: 'both', N } : null;
    if ((m = text.match(/\b10 (?:less|more) and 10 (?:more|less) than (\d+)(?!\d)/i))) return both(+m[1]);
    if ((m = text.match(/\b1 (?:less|more) and 1 (?:more|less) than (\d+)(?!\d)/i)) && ok(+m[1]) && onesOf(+m[1]) % 9 && [+m[1] - 1, +m[1], +m[1] + 1].includes(n0)) return lands(+m[1] + 1, +m[1] - 1) ? { kind: 'both', N: +m[1], k: 1 } : null;
    const mm = text.match(/\b10 more than (\d+)(?!\d)/i), ml = text.match(/\b10 less than (\d+)(?!\d)/i);
    if (mm && ml && mm[1] === ml[1]) return both(+mm[1]);
    if (/10 less\s*\d*\s*Number\s*\d*\s*10 more/i.test(text) && text.includes(String(n0))) return both(n0);
    const shift = (N, k, more, kind) => {
      const R = more ? N + k : N - k;
      if (!ok(N) || R < 0 || R > 199 || ![N, R].includes(n0) || !lands(R)) return null;
      const cross = k === 1 && (more ? onesOf(N) === 9 : onesOf(N) === 0);
      if (k === 10 || (k === 1 && !cross)) return { kind: 'shift', N, k, more, R, words: kind };
      return k < 100 ? { kind: more ? 'add' : 'sub', a: N, b: k, R, words: kind } : null;
    };
    if ((m = text.match(/(?<![\d.])(\d+) (more|less) than (\d+)(?!\d)/i))) return shift(+m[3], +m[1], /more/i.test(m[2]), m[2].toLowerCase());
    if ((m = text.match(/comes (after|before) (\d+)(?!\d)/i))) return shift(+m[2], 1, /after/i.test(m[1]), m[1].toLowerCase());
    // a sum: the frame's (a glued question number trimmed), else each sum in the words, the first that fits the set-up
    const cand = [];
    const ex = P.ex;
    if (ex && (ex.op === '+' || ex.op === '-') && !ex.miss && Number.isInteger(ex.a) && Number.isInteger(ex.b)) {
      const s = String(ex.a); for (let k = 0; k < s.length; k++) if (k === 0 || s[k] !== '0') cand.push({ a: +s.slice(k), op: ex.op, b: ex.b, r: ex.r });
    }
    const re = /(?<![\d.])(\d{1,3})\s*([+−–-])\s*(\d{1,3})(?!\d|\.\d|\s*[×÷])(?:\s*=\s*(\d{1,3})(?!\d|\.\d))?/g;
    // overlapping sums too ("8 + 9 = 28 + 19 =": the 28 starts the next one)
    while ((m = re.exec(text))) { cand.push({ a: +m[1], op: m[2] === '+' ? '+' : '-', b: +m[3], r: m[4] != null ? +m[4] : null }); re.lastIndex = m.index + m[1].length; }
    const tre = /(?<![\d.])(\d\d?) tens? ([+−–-]) (\d) tens?/g;
    while ((m = tre.exec(text))) cand.push({ a: 10 * m[1], op: m[2] === '+' ? '+' : '-', b: 10 * m[3], r: null, tensOnly: true });
    for (const c of (/[<>]|compare/i.test(text) ? [] : cand)) {
      const R = c.op === '+' ? c.a + c.b : c.a - c.b;
      const big10 = c.op === '-' && c.a >= 100 && c.a < 200 && c.a % 10 === 0 && c.b % 10 === 0;      // 100 − 30: 10 tens take away 3 tens
      if (!(ok(c.a) || big10) || !ok(c.b) || c.b < 1 || R < 0 || R > 199 || (c.r != null && c.r !== R)) continue;
      if (![c.a, c.b, R].includes(n0) && !(c.tensOnly && [c.a, c.b, R].includes(t0 * 10))) continue;
      if (c.tensOnly ? !(lands(R) || lands(R / 10)) : !lands(R)) return null;
      // 43 + 10, 43 − 10, 42 + 1: the shift (one ten / one slides in or out)
      const k = c.op === '+' && (c.a === 10 || c.a === 1) && c.b > 1 && !c.tensOnly ? c.a : c.b, N = k === c.b ? c.a : c.b;
      if (!c.tensOnly && (k === 10 || k === 1)) { const sh = shift(N, k, c.op === '+', null); if (sh && sh.kind === 'shift') return Object.assign(sh, { sum: c }); }
      return { kind: c.op === '+' ? 'add' : 'sub', a: c.a, b: c.b, R, tensOnly: !!c.tensOnly, sum: c };
    }
    if (/\d\s*[+−–]\s*\d/.test(text)) return null;      // a sum that does not fit the set-up
    if ((m = text.match(/\bdouble (\d{2})(?!\d|\.\d)/i))) { const N = +m[1]; return [N, 2 * N].includes(n0) && lands(2 * N) ? { kind: 'add', a: N, b: N, R: 2 * N, sum: { a: N, op: '+', b: N } } : null; }
    // 40 × 2: two rows of 4 tens; 130 ÷ 10: the tens in 130
    if ((m = text.match(/(?<![\d.])(\d{2}) × 2\s*=/)) || (m = text.match(/(?<![\d.])2 × (\d{2})\s*=/))) { const N = +m[1]; return [N, 2 * N].includes(n0) && lands(2 * N) ? { kind: 'add', a: N, b: N, R: 2 * N, sum: { a: N, op: '+', b: N }, twice: m[0].replace(/\s*=$/, '') } : null; }
    if ((m = text.match(/(?<![\d.])(\d{2,3}) ÷ 10\s*=/)) && +m[1] === n0 && o0 === 0) return lands(t0) ? { kind: 'tens', t: t0 } : null;
    // round 36 to the nearest 10
    if ((m = text.match(/\bround (\d{2})(?!\d|\.\d)[^.?]*\bnearest (?:10|ten)(?!\d|s?ths?)/i)) || (m = text.match(/(?<![\d.])(\d{2}) (?:to|rounded to) the nearest (?:10|ten)(?!\d|s?ths?)/i))) {
      const N = +m[1], R = Math.floor((N + 5) / 10) * 10; return N === n0 && N % 10 && lands(R) ? { kind: 'round', N, R } : null;
    }
    // "Count forwards: 27, 28, 29, __", "Count in 10s: 20, 30, 40, __": the next number
    if ((m = text.match(/(?<![\d.])(\d{1,2}),\s*(\d{1,2}),\s*(\d{1,2})(?:,|\s*\.\.\.|\s*$|\s*_)/)) && (/count|next|sequence|pattern|missing|continue|complete/i.test(text) || /^\s*\d+, \d+, \d+,/.test(text))) {
      const [a, b, c] = [+m[1], +m[2], +m[3]], d = b - a, k = Math.abs(d);
      if (c - b === d && [1, 2, 5, 10].includes(k)) { const sh = shift(c, k, d > 0, d > 0 ? 'more' : 'less'); if (sh) return sh; return null; }
    }
    // compare two numbers
    // two numbers and a sign to write ("45 ○ 54", the printed answer is <)
    const sign = /^\s*(?:\d+\s*)?[<>=]\s*(?:\d+)?\s*$/.test(P.work || '');
    if (sign || /greater|smaller|bigger|larger|fewer|compare|[<>]|more than|less than/i.test(text)) {
      const sA = String(n0), C = new Set();
      (text.match(/\d+/g) || []).forEach(tk => {
        if (tk.length <= 2) C.add(+tk);
        else if (tk.length <= sA.length + 2) { if (tk.startsWith(sA)) C.add(+tk.slice(sA.length)); if (tk.endsWith(sA)) C.add(+tk.slice(0, tk.length - sA.length)); }
      });
      const L = [...C].filter(v => v !== n0 && ok(v) && (n0 < 10 || v >= 10)), byA = L.filter(has), B = byA.length === 1 ? byA[0] : L.length === 1 ? L[0] : null;
      if (B != null && text.includes(sA)) {
        const small = /smaller|smallest|fewer|least|less\b/i.test(text) && !/greater|bigger|larger|more|most/i.test(text);
        const okv = [n0, B, tensOf(n0), onesOf(n0), tensOf(B), onesOf(B)], two = ans.filter(v => v === n0 || v === B);
        if (ans.length && (!ans.every(v => okv.includes(v)) || !two.length)) return null;
        if (new Set(two).size === 1 && two[0] !== (small ? Math.min(n0, B) : Math.max(n0, B))) return null;
        return { kind: 'cmp', a: n0, b: B, ask: small ? 'small' : 'big' };
      }
    }
    // untie: "1 ten = __ ones" (each ten unties into 10 ones)
    if (o0 === 0 && t0 >= 1 && t0 <= 3 && (new RegExp(`(?<![\\d.])${t0} tens? (?:=|is|makes?) (?:\\d+ )?ones`, 'i').test(text) || new RegExp(`\\bones in ${t0} tens?\\b`, 'i').test(text) || new RegExp(`how many ones (?:make|are in|in) ${t0} tens?\\b`, 'i').test(text))) return lands(n0) ? { kind: 'untie', t: t0 } : null;
    // make: "56 = __ tens __ ones", "Make 34", "How many tens are in 67?"
    if (new RegExp(`how many (?:tens|ones)(?: are)? in ${n0}(?![\\d.])`, 'i').test(text) || new RegExp(`(?<![\\d.])${n0}\\s*(?:=|is)\\s*(?:\\d+\\s*)?tens?\\b`, 'i').test(text) || new RegExp(`(?<![\\d.])${n0}\\s*=\\s*${t0 * 10}\\s*\\+`).test(text) || new RegExp(`how many tens (?:make|are in|in) ${n0}(?![\\d.])`, 'i').test(text) || new RegExp(`\\b(?:make|build|show|partition|break (?:it |them )?apart)\\s+${n0}(?!\\d|\\.\\d)`, 'i').test(text)) {
      return !ans.length || ans.every(v => [t0, o0, n0, t0 * 10].includes(v)) ? { kind: 'make', t: t0, o: o0 } : null;
    }
    // count: "2 tens 6 ones", "Write the number", or nothing else to read (14 ones: the answer can be the 1 ten 4 ones)
    const said = new RegExp(`(?<![\\d.])${t0} tens?,? (?:and )?${o0} ones?\\b`, 'i').test(text);
    if (!said && /\d+\s*,\s*\d+\s*,\s*\d+/.test(text)) return null;      // "10, 20, 30, __": a count in tens, not this number
    if (ans.length && !has(n0) && !(o0 >= 10 && ans.every(v => [n0, t0 + tensOf(o0), onesOf(o0)].includes(v)))) return null;
    // "Count in tens. How many cubes?": this many, the steps count the rods in tens
    const tens = /\bcount in (?:tens|10s)\b[^\d]*\bhow many\b/i.test(text) && o0 === 0;
    if (!tens && /\b(after|before|count in|in 10s|odd|even|round|nearest|between|order|pattern|skip)\b/i.test(text)) return null;
    if (n0 === 0) return null;
    // only a problem that asks for this number: said in tens and ones, "Write the number", "How many", 7 × 10. Any other
    // words (34 × 10, 23 ÷ 5, "in Roman numerals") would get a count that does not answer them: no plan
    const x10 = (m = text.match(/(?<![\d.])(\d+) × (\d+)\s*=/)) && (+m[1] === 10 || +m[2] === 10) && m[1] * m[2] === n0 && n0 <= 100 && o0 === 0;
    if (!x10 && /[×÷]|roman|arrow|convert|solve|explain|compare|total|altogether|\bleft\b/i.test(text)) return null;
    if (!(said || x10 || (o0 === 0 && new RegExp(`(?<![\\d.])${t0} tens?\\b`, 'i').test(text)) || (t0 === 0 && new RegExp(`(?<![\\d.])${o0} ones?\\b`, 'i').test(text)) ||
      /write the number|what (?:number|is the number)|how many|count the|tens and ones|there are|ten tens/i.test(text))) return null;
    return { kind: 'count', t: t0, o: o0 };
  }
  /* more kinds (22 Dec): 18 × 10 as 18 tens (10 tens make 100), the number an arrow points to between two tens, and the one
     number questions of the place value chart (54 in words, a multiple of 10, tens and ones: PV.placeRead, PV.placeMore) */
  function timesTen(t, eqn, ask) {
    const K = bag(), st = []; let D = K.D(false); D.T = K.T(t); const h = Math.floor(t / 10), r = t % 10, n = t * 10, parts = Array(h).fill(100).concat(r ? [r * 10] : []);
    st.push({ say: `${Y(eqn)} is ${Bb(tw(t))}.`, D });
    if (h) { const mk = (a, b, nt) => { const X = cl(D); X.T.forEach((x, i) => { x.s = i >= a && i < b ? '' : 'soft'; }); X.nt = { t: nt, c: 'k' }; return X; };
      st.push({ say: `10 tens make ${Bb('100')}.${h > 1 ? `<br>${h * 10} tens make ${Bb(h * 100)}.` : ''}`, D: mk(0, h * 10, `${h * 10} tens = ${h * 100}`) });
      if (r) st.push({ say: `${tw(r)} more: that is ${Bb(r * 10)}.`, D: mk(h * 10, t, `${r} tens = ${r * 10}`) }); }
    else { const X = cl(D); X.T.forEach((x, i) => { x.l = String((i + 1) * 10); }); st.push({ say: `Count in tens: ${Bb(list(1, t).map(v => v * 10).join(', '))}.`, D: X }); }
    st.push({ say: `${parts.length > 1 ? `${h * 100} + ${r * 10} = ${n}.<br>` : ''}${ask ? ask : `So ${eqn} = ${A(n)}`}.` + TK.EQ.end(`${tw(t)} is ${n}.`, `${Bb(tw(t))} is ${Bb(n)}.`), D: cl(D) });
    return st;
  }
  function moreDemo(P, t, o) {
    const PV = TK.defs.pvchart, n = t * 10 + o; if (!PV || !P) return null;
    const x = PV.probWords(P).replace(/(\d),(?=\d{3})/g, '$1'), E = TK.EQ, op = '<span class="eq-op">=</span>', ans = (P.ans || []).filter(Number.isFinite), has = v => !ans.length || ans.includes(v); let m;
    if (!o && t >= 2 && t <= 30 && ((m = x.match(/(?<![\d.])(\d+) × 10(?!\d)/)) || (m = x.match(/(?<![\d.])10 × (\d+)(?!\d)/))) && +m[1] === t && has(n)) return { eq: done => `${E.g(t)}${E.op('*')}${E.g(10)}${op}${E.a(n, done)}`, steps: frameSteps(timesTen(t, m[0])) };
    if (!o && t >= 2 && t <= 30 && (m = x.match(/× 10 = (\d+)|10 × \D{0,4}= (\d+)/)) && +(m[1] || m[2]) === n && has(t)) return { eq: done => `${E.a(t, done)}${E.op('*')}${E.g(10)}${op}${E.g(n)}`, steps: frameSteps(timesTen(t, `${n}`, `${n} is ${tw(t)}, so ${A(t)} × 10 = ${n}`)) };
    if (o < 10 && /arrows? (?:points?|is|are) (?:to|on|at)|arrows? show/i.test(x) && has(n) && n > 0 && n < 100) {
      const st = countPlan(t, o, false), z = st[st.length - 1]; if (o) st[0].say = `The arrow is between ${Bb(t * 10)} and ${Bb(t * 10 + 10)}.<br>So there ${t === 1 ? 'is' : 'are'} ${tw(t)}.`;
      z.say = z.say.replace(/^.*?(?=<span class="dm-whyl">)/, `${t ? tw(t) : ''}${o ? ` and ${ow(o)}` : ''}. The arrow points to ${A(n)}.`); return { eq: () => '', steps: frameSteps(st) };
    }
    if (o > 9 || t > 19) return null;
    const K = PV.placeRead(P, n) || PV.placeMore(P, n); if (!K || !['words', 'name', 'places', 'parts', 'ones', 'unit', 'value', 'where'].includes(K.kind) || K.steps.some(d => d.v && +d.v !== n) || +K.v !== n) return null;
    const G = bag(), D0 = G.D(false); D0.T = G.T(t); D0.O = G.O(o);
    return { eq: K.eq || (() => ''), steps: frameSteps(K.steps.map(d => { const D = cl(D0), L = d.lit || []; if (L.length === 1) { D.lit = L[0] === 1 ? 't' : 'o'; if (L[0] === 1) D.nt = { t: tw(t), c: 'k' }; else D.no = { t: ow(o), c: 'k' }; } return { say: d.say, D }; })) };
  }
  /* the moves in Try it (TK.hand in pvchart.js) on the plan's picture s.dm: BA0 by row (the first step: make the numbers),
     BA the tens and ones together (tie, untie, take away) */
  const liv = (S, k, rows) => (k[2] === '1' ? S.dm.T : S.dm.O).filter(x => live(x) && (!rows || !S.dm.two || x.r === +k[0]));
  const setB = rows => (S, k, v) => { const c = k[2] === '1' ? 'T' : 'O', L = liv(S, k, rows), D = S.dm; if (L.length > v) { const go = new Set(L.slice(v).map(x => x.id)); D[c] = D[c].filter(x => !go.has(x.id)); } else for (let i = L.length; i < v; i++) { S.tm.id = (S.tm.id || 0) + 1; D[c].push({ id: 'm' + S.tm.id, r: D.two && !rows ? 1 : +k[0], s: '' }); } };
  const BA0 = { keys: S => S.dm ? (S.dm.two ? ['0:1', '0:0', '1:1', '1:0'] : ['0:1', '0:0']) : null, n: (S, k) => liv(S, k, 1).length, set: setB(1), row: k => +k[0], p: k => +k[2], key: (r, p) => r + ':' + p };
  const BA = Object.assign({}, BA0, { keys: S => S.dm ? ['0:1', '0:0'] : null, n: (S, k) => liv(S, k).length, set: setB(0) });
  function demo(ctx, P) {
    const pl = demo0(ctx, P), H = TK.hand; if (!pl || !H) return pl;
    const S0 = JSON.parse(ctx.start), PV = TK.defs.pvchart, q = pl.q, n = pl.n != null ? pl.n : S0.t * 10 + S0.o;
    H.counts(pl.steps, S0, BA, { A0: BA0, ones: 'sticks', two: q === 'add' || q === 'cmp' ? 'cmp' : null, given: q && !['count', 'make', 'tens'].includes(q) ? undefined : PV.givenOf(P || {}, n) });
    pl.steps.forEach(x => { const m = x.try && x.try.move && x.try.start; if (m) x.try.start = S => { m(S); const D = S.dm; if (!D) return; D.nt = D.no = D.lit = D.arrow = D.ring = null; [D.T, D.O].forEach(L => L.forEach(i => { i.s = ''; delete i.l; })); if (S.tm.t === 'add') D.pad = S.tm.fit; else if (S.tm.t === 'take') D.pad = {}; }; });
    return pl;
  }
  function demo0(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start);
    try { ctx._P = P; } catch (e) { /* the problem as read (tests) */ }
    if (S0.h || !Number.isInteger(S0.t) || !Number.isInteger(S0.o) || S0.t * 10 + S0.o > 199) return null;
    const Q = readProb(P, S0);
    // equal groups (48 ÷ 4, 23 × 3): the bundles shared first, a left over ten untied (sharePlan in pvchart.js)
    if (!Q) { const PV = TK.defs.pvchart, z = PV && PV.shareOf(P, S0.t * 10 + S0.o), zp = z && Number.isInteger(z.a) && Number.isInteger(z.q) ? PV.sharePlan(z, 'sticks', 40) : null; return zp || moreDemo(P, S0.t, S0.o); }
    const E = TK.EQ, W = x => `<span class="eq-w">${x}</span>`, eqOp = '<span class="eq-op">=</span>';
    let st = null, eq = null;
    if (Q.kind === 'count') {
      st = countPlan(Q.t, Q.o, false); const n = Q.t * 10 + Q.o;
      // 14 ones: the tie is the point, so the answer is 1 ten 4 ones
      if (Q.o >= 10) { const t1 = Q.t + tensOf(Q.o), o1 = onesOf(Q.o); eq = done => `${Q.t ? `${E.g(Q.t)}${W(Q.t === 1 ? 'ten' : 'tens')}` : ''}${E.g(Q.o)}${W('ones')}${eqOp}${E.a(t1, done)}${W(t1 === 1 ? 'ten' : 'tens')}${E.a(o1, done)}${W(o1 === 1 ? 'one' : 'ones')}`; }
      else eq = done => `${Q.t ? `${E.g(Q.t)}${W(Q.t === 1 ? 'ten' : 'tens')}` : ''}${Q.o || !Q.t ? `${E.g(Q.o)}${W(Q.o === 1 ? 'one' : 'ones')}` : ''}${eqOp}${E.a(n, done)}`;
    } else if (Q.kind === 'make') {
      if (Q.o >= 10) return null;
      st = countPlan(Q.t, Q.o, true); const n = Q.t * 10 + Q.o;
      eq = done => `${E.g(n)}${eqOp}${E.a(Q.t, done)}${W(Q.t === 1 ? 'ten' : 'tens')}${E.a(Q.o, done)}${W(Q.o === 1 ? 'one' : 'ones')}`;
    } else if (Q.kind === 'add' || Q.kind === 'sub') {
      if (Q.kind === 'sub' && Q.b > Q.a) return null;
      const wl = Q.words ? r => `${Q.b} ${Q.words === 'after' ? 'more' : Q.words === 'before' ? 'less' : Q.words} than ${Q.a} is ${r}` : null;
      st = Q.kind === 'add' ? addPlan(Q.a, Q.b, Q.tensOnly, wl) : subPlan(Q.a, Q.b, wl);
      if (Q.twice) { const f = Q.twice.split(' × '); st[st.length - 1].say = st[st.length - 1].say.replace(`${Q.a} + ${Q.b} =`, `${Q.twice} =`); eq = done => `${E.g(+f[0])}${E.op('×')}${E.g(+f[1])}${eqOp}${E.a(Q.R, done)}`; }
      else if (Q.tensOnly) eq = done => `${E.g(Q.a / 10)}${W('tens')}${E.op(Q.kind === 'add' ? '+' : '-')}${E.g(Q.b / 10)}${W('tens')}${eqOp}${E.a(Q.R / 10, done)}${W('tens')}`;
      else if (Q.words) eq = done => `${W(`${Q.b} ${Q.words === 'after' ? 'more' : Q.words === 'before' ? 'less' : Q.words} than`)}${E.g(Q.a)}${W('is')}${E.a(Q.R, done)}`;
      else eq = done => `${E.g(Q.a)}${E.op(Q.kind === 'add' ? '+' : '-')}${E.g(Q.b)}${eqOp}${E.a(Q.R, done)}`;
    } else if (Q.kind === 'shift') {
      const word = Q.more ? 'more' : 'less', c = Q.sum;
      const lead = c ? r => `${c.a} ${c.op === '+' ? '+' : '−'} ${c.b} = ${r}` : r => `${Q.k} ${word} than ${Q.N} is ${r}`;
      st = shiftPlan(Q.N, Q.k, Q.more, lead);
      eq = c ? done => `${E.g(c.a)}${E.op(c.op)}${E.g(c.b)}${eqOp}${E.a(Q.R, done)}` : done => `${W(`${Q.k} ${word} than`)}${E.g(Q.N)}${W('is')}${E.a(Q.R, done)}`;
    } else if (Q.kind === 'tens') {
      st = countPlan(Q.t, 0, false); const n = Q.t * 10, z = st[st.length - 1];
      z.say = `There are ${Q.t} tens. ${n} ÷ 10 = ${A(Q.t)}.` + TK.EQ.end('÷ 10 asks: how many tens?', `${Bb(n)} is ${Bb(tw(Q.t))}.`);
      eq = done => `${E.g(n)}${E.op('÷')}${E.g(10)}${eqOp}${E.a(Q.t, done)}`;
    } else if (Q.kind === 'round') {
      st = roundPlan(Q.N);
      eq = done => `${E.g(Q.N)}${W('to the nearest 10')}${eqOp}${E.a(Q.R, done)}`;
    } else if (Q.kind === 'both') {
      const k = Q.k || 10; st = k === 1 ? both1Plan(Q.N) : bothPlan(Q.N);
      eq = done => `${E.g(Q.N)}${E.op('+')}${E.g(k)}${eqOp}${E.a(Q.N + k, done)}<span style="flex-basis:100%;height:0"></span>${E.g(Q.N)}${E.op('-')}${E.g(k)}${eqOp}${E.a(Q.N - k, done)}`;
    } else if (Q.kind === 'untie') {
      st = untiePlan(Q.t);
      eq = done => `${E.g(Q.t)}${W(Q.t === 1 ? 'ten' : 'tens')}${eqOp}${E.a(Q.t * 10, done)}${W('ones')}`;
    } else if (Q.kind === 'cmp') {
      st = cmpPlan(Q.a, Q.b, Q.ask);
      eq = done => `${E.g(Q.a)}${E.a(Q.a > Q.b ? '>' : '<', done)}${E.g(Q.b)}`;
    }
    if (!st || st.length < 2 || st.length > 6) return null;
    // Try it's hints are in the picture (tap a ten: untie it; tap: tie 10 ones): a hint line in the switch row was cut off in a narrow tab
    return { eq, steps: frameSteps(st), q: Q.kind, n: Q.kind === 'count' || Q.kind === 'make' ? Q.t * 10 + Q.o : null };
  }

  // Try it: a part that came from a tie or an untie glides from where it came from (no motion with reduce motion)
  function glide(ctx, sel, from) {
    const svg = ctx.svg(); if (!svg || !from || RMQ() || !Element.prototype.animate) return;
    svg.querySelectorAll(sel).forEach((el, i) => {
      const b = box(ctx.s, el.dataset.it, +el.dataset.k), dx = from[0] + from[2] / 2 - (b[0] + b[2] / 2), dy = from[1] + from[3] / 2 - (b[1] + b[3] / 2);
      try { el.animate([{ transform: `translate(${dx}px,${dy}px)`, opacity: 0.5 }, { transform: 'translate(0px,0px)', opacity: 1 }], { duration: 650, delay: i * 25, easing: 'cubic-bezier(.3,.7,.25,1)', fill: 'backwards' }); } catch (e) { /* no animation */ }
    });
  }
  // a count a stepper shows ("?" while it is the hidden answer)
  const stepHtml = (ctx, c) => hid(ctx, c) ? '?' : String(ctx.s[c]);

  const def = {
    key: 'bundles', title: 'Hundreds, tens and ones', icon: '🥢', place: 'tab', kit: 'Counting', headH: 0, fluid: 'both',
    demo,
    winW: (ctx, AW) => Math.min(ctx.s.showH ? 1000 : 820, AW * 0.62),
    // 48 ÷ 4 with only its answer (or a part) loaded: the number to share
    fromProb(c, P) {
      const PV = TK.defs.pvchart; if (!c || !P || !PV || c.hundreds || c.number != null || isQ(c.tens) || isQ(c.ones)) return null;
      const t = int(c.tens, 0), o = int(c.ones, 0), v = t * 10 + o; if (readProb(P, { h: 0, t, o })) return null;
      const z = PV.shareOf(P, v); return z && z.a !== v && Number.isInteger(z.a) && z.a < 100 && PV.sharePlan(z, 'sticks', 40) ? Object.assign({}, c, { tens: Math.floor(z.a / 10), ones: z.a % 10 }) : null;
    },
    init(cfg) {
      const c = Object.keys(cfg).length ? cfg : { tens: 2, ones: 4 };
      const n = num(c.number, NaN), from = { h: Math.floor(n / 100), t: Math.floor(n / 10) % 10, o: n % 10 };
      const hq = {}, get = (key, k, lim) => { if (isQ(c[key])) { hq[k] = true; return Number.isFinite(n) ? clamp(from[k], 0, lim) : 0; } return clamp(int(c[key], 0), 0, lim); };
      const s = { h: get('hundreds', 'h', 9), t: get('tens', 't', 30), o: get('ones', 'o', 40), showH: c.hundreds != null && c.hundreds !== '' };
      // hideAnswer: the counts that are the problem's answer (their values kept)
      String(c.hide || '').split('').forEach(k => { if (LIM[k] != null) hq[k] = true; });
      if (s.h) s.showH = true;
      s.hq = hq; s.seen = { h: s.h, t: s.t, o: s.o };
      return s;
    },
    col0: () => ({ h: [], t: [], o: [] }),
    fix(ctx) { const s = ctx.s; s.hq = s.hq || {}; s.seen = s.seen || { h: s.h, t: s.t, o: s.o }; ['h', 't', 'o'].forEach(c => { if (!Array.isArray(s.col[c])) s.col[c] = []; }); },
    // the counts are the steppers under the picture: the readings are the Number, and a count that is a "?" (tap to show)
    read(ctx) {
      const s = ctx.s, out = [];
      ['h', 't', 'o'].forEach(c => { if (s.hq[c] && (c !== 'h' || s.showH) && hid(ctx, c)) out.push({ k: 'q' + c, label: LAB[c], val: String(s[c]), small: true }); });
      out.push({ k: 'n', label: 'Number', val: fmt(value(s)), big: true });
      return out;
    },
    controls(ctx) {
      const s = ctx.s, out = [], narrow = !!(ctx.root && ctx.root.classList.contains('narrow'));
      // in a narrow tab Hundreds − / + goes behind the gear (the bucket shows how many hundreds; tap it to add one)
      ['h', 't', 'o'].forEach(c => {
        if (c === 'h' && !s.showH) return;
        out.push({ t: 'step', k: c, label: LAB[c], val: s[c], html: stepHtml(ctx, c), min: 0, max: LIM[c], opt: c === 'h' && narrow, inc: () => this.step(ctx, c, 1), dec: () => this.step(ctx, c, -1) });
      });
      out.push(
        { t: 'btn', k: 'mkt', label: 'Make 1 ten from 10 ones', ic: 'make', opt: true, dis: s.o < 10 || s.t >= LIM.t, why: why(s, 'make', 't'), run: () => this.make(ctx, 'o') },
        { t: 'btn', k: 'bkt', label: 'Break 1 ten into 10 ones', ic: 'brk', opt: true, dis: !s.t || s.o > 30, why: why(s, 'brk', 't'), run: () => this.brk(ctx, 't') },
        { t: 'btn', k: 'mkh', label: 'Make 1 hundred from 10 tens', ic: 'make', opt: true, dis: s.t < 10 || s.h >= LIM.h, why: why(s, 'make', 'h'), run: () => this.make(ctx, 't') },
        { t: 'btn', k: 'bkh', label: 'Break 1 hundred into 10 tens', ic: 'brk', opt: true, dis: !s.h || s.t > 20, why: why(s, 'brk', 'h'), run: () => this.brk(ctx, 'h') },
        { t: 'btn', k: 'pail', label: 'Hundreds bucket', ic: 'fill', opt: true, on: !!s.showH, dis: s.showH && s.h > 0, why: 'Take the hundreds out of the bucket first', run: () => { s.showH = !s.showH; } },
        { t: 'btn', k: 'clear', label: 'Clear', ic: 'trash', opt: true, dis: !value(s), why: 'There is nothing to clear', run: () => { s.h = 0; s.t = 0; s.o = 0; s.col = { h: [], t: [], o: [] }; } });
      return out;
    },
    // what the model shows (tools_touch_test): each count not hidden, the bucket's number, the Number once shown
    shows(ctx) {
      const s = ctx.s, out = [];
      if (s.showH && !hid(ctx, 'h')) out.push(String(s.h), String(s.h * 100));
      if (!hid(ctx, 't')) out.push(String(s.t)); if (!hid(ctx, 'o')) out.push(String(s.o));
      if (ctx.shown('n')) out.push(String(value(s)));
      return out;
    },
    // a count (hundreds, tens or ones) that is the problem's answer becomes a "?"; the Number is a "?" already
    hideAnswer(cfg, A) {
      const keys = [['hundreds', 'h'], ['tens', 't'], ['ones', 'o']];
      const k = keys.find(([key]) => Number.isFinite(num(cfg[key], NaN)) && A.hit(num(cfg[key], NaN)));
      if (k) cfg.hide = String(cfg.hide || '') + k[1];
      return cfg;
    },
    // Show steps: count the hundreds, then on in tens, then on in ones, one part (or a few) a step, each lit, with the
    // count so far; the last step is the number
    steps(ctx) {
      const s = ctx.s, out = [], V = { h: 100, t: 10, o: 1 }, n = s.h + s.t + s.o, per = Math.max(1, Math.ceil(n / 10));
      let at = 0;
      ['h', 't', 'o'].forEach(c => {
        for (let k = 0; k < s[c]; k += per) {
          const e = Math.min(s[c], k + per), m = e - k, add = m * V[c], hi = [], last = e === s[c];
          for (let i = k; i < e; i++) hi.push(`.it[data-it="${c}"][data-k="${i}"]`);
          const what = `${m} ${PLN[c]}${m === 1 ? '' : 's'}`;
          const say = at ? `${what}: ${fmt(at)} + ${fmt(add)} = ${fmt(at + add)}` : `${what}: ${fmt(add)}`;
          at += add;
          out.push({ say, hi, run: last ? S => { S.rev['q' + c] = true; } : null });
        }
      });
      const parts = ['h', 't', 'o'].filter(c => s[c]).map(c => `${s[c]} ${PLN[c]}${s[c] === 1 ? '' : 's'}`);
      if (!out.length) return [{ say: 'There is nothing here: the number is 0', run: S => { S.rev.n = true; } }];
      const L = out[out.length - 1], r0 = L.run;
      L.say += `. ${parts.join(' and ')} make ${fmt(value(s))}`;
      L.run = S => { if (r0) r0(S); S.rev.qh = S.rev.qt = S.rev.qo = true; S.rev.n = true; };
      return out;
    },
    summary: ctx => ({ hundreds: ctx.s.h, tens: ctx.s.t, ones: ctx.s.o, number: value(ctx.s), coloured: ['h', 't', 'o'].reduce((a, c) => a + ctx.s.col[c].filter(Boolean).length, 0), ink: ctx.s.ink.length }),
    sync(s) { ['h', 't', 'o'].forEach(c => { const a = s.col[c]; if (a.length > s[c]) a.length = s[c]; while (a.length < s[c]) a.push(null); }); },
    // moves keep colours with their parts: a broken part passes its colour on, 10 parts of one colour make a part of that colour
    brk(ctx, c, k) {
      const { s } = ctx; if (!LOW[c]) return false;
      const ok = c === 't' ? (s.t > 0 && s.o <= 30) : (s.h > 0 && s.t <= 20);
      if (!ok) { ctx.toast(why(s, 'brk', c)); return false; }
      const from = c === 't' ? box(s, 't', clamp(k == null ? s.t - 1 : k, 0, s.t - 1)) : null;
      if (c === 't') { s.t--; s.o += 10; } else { s.h--; s.t += 10; }
      if (from) { const o0 = s.o - 10; ctx._anim = () => glide(ctx, Array.from({ length: 10 }, (_, i) => `.it[data-it="o"][data-k="${o0 + i}"]`).join(','), from); }
      const a = s.col[c], [col] = a.splice(clamp(k == null ? a.length - 1 : k, 0, Math.max(0, a.length - 1)), 1);
      for (let i = 0; i < 10; i++) s.col[LOW[c]].push(col || null);
      ctx.toast(c === 't' ? '1 ten makes 10 ones' : '1 hundred makes 10 tens'); return true;
    },
    make(ctx, lo, want) {
      const { s } = ctx, up = UP[lo]; if (!up) return false;
      const ok = up === 't' ? (s.o >= 10 && s.t < 30) : (s.t >= 10 && s.h < 9);
      if (!ok) { ctx.toast(why(s, 'make', up)); return false; }
      const a = s.col[lo], ids = (want || []).filter(i => i < a.length).slice(0, 10);
      for (let i = a.length - 1; ids.length < 10 && i >= 0; i--) if (!ids.includes(i)) ids.push(i);
      // the new ten glides in from the ones it was tied from (the ring), as in Show me
      const fb = up === 't' ? ids.map(i => box(s, 'o', i)) : null;
      if (up === 't') { s.o -= 10; s.t++; } else { s.t -= 10; s.h++; s.showH = true; }
      if (fb && fb.length) { const x0 = Math.min(...fb.map(b => b[0])), y0 = Math.min(...fb.map(b => b[1])), x1 = Math.max(...fb.map(b => b[0] + b[2])), y1 = Math.max(...fb.map(b => b[1] + b[3])), k = s.t - 1;
        ctx._anim = () => glide(ctx, `.it[data-it="t"][data-k="${k}"]`, [x0, y0, x1 - x0, y1 - y0]); }
      const cs = ids.map(i => a[i]), same = cs.every(x => x && x === cs[0]) ? cs[0] : null;
      ids.sort((x, y) => y - x).forEach(i => a.splice(i, 1)); s.col[up].push(same);
      ctx.toast(lo === 'o' ? '10 ones make 1 ten' : '10 tens make 1 hundred'); return true;
    },
    step(ctx, c, d) {
      const { s } = ctx, v = s[c] + d;
      if (v < 0 || v > LIM[c]) { ctx.toast(why(s, d > 0 ? 'add' : 'sub', c)); return false; }
      s[c] = v; if (c === 'h') s.showH = true; if (d > 0) s.col[c].push(null); else s.col[c].pop();
    },
    draw(ctx) {
      if (ctx.s.pm && TK.defs.pvchart.shareDraw(ctx, groupStick)) return;
      const { s, v } = ctx, rm = ctx.room(); this.sync(s);
      // a tap in Show me leaves the steps keeping what shows: Try it goes on from the plan's picture
      if (s.dm && !(ctx.stp && ctx.stp.demo)) { s.t = clamp(s.dm.T.filter(live).length, 0, LIM.t); s.o = clamp(s.dm.O.filter(live).length, 0, LIM.o); delete s.dm; this.sync(s); }
      // Show me: the plan's own picture, shaped to fill the room
      const dm0 = !s.dm && ctx.tr && !ctx.tr.done && !ctx.tr.k && ctx.dplan && ctx.dplan.steps[0].run;      // Try it, step 1 not worked yet: the plan's picture with nothing counted
      if (dm0) { dm0(s); const D = s.dm; if (D) { D.nt = D.no = D.lit = null; D.T.concat(D.O).forEach(x => { delete x.l; }); } }
      if (s.dm) {
        const H = clamp(Math.round(DW * (rm.w > 40 && rm.h > 40 ? rm.h / rm.w : 0.6)), 420, 1300);
        ctx._dmH = H; const out = renderDemo(s.dm, H);
        // the same picture is not drawn again (a glide in flight keeps going); a new shape (the room changed under a
        // glide, e.g. the step card grew) starts the glide again on the new picture
        if (ctx._dmSvg !== out.svg || !ctx.svg()) {
          v.box.innerHTML = out.svg; ctx._dmSvg = out.svg;
        }
        size(ctx, out.W, out.H);
        if (TK.hand && TK.hand.on(ctx)) {
          v.box.innerHTML = out.svg; ctx._dmSvg = null; const G = lay(s.dm, H), rows = s.tm.t === 'add' && !Object.keys(s.tm.to).every(k => k[0] === '0' && !s.dm.two), A = s.dm.two && rows ? BA0 : BA;
          const col = k => k[2] === '1' ? [0, DTW] : [DOX, DOW], bot = k => (G.zr[s.dm.two ? +k[0] : 0] || G.zr[0])[1];
          TK.hand.paint(ctx, A, { plus: k => { const c = col(k); return [c[0] + 16, bot(k) + 8, c[1] - 32, 64]; }, back: k => { const c = col(k); return [c[0] + c[1] / 2 - 70, bot(k) + 8, 140, 60]; }, piece: (k, i) => { const x = liv(s, k, A === BA0)[i]; return G.pos[x.id]; } });
        }
        return;
      }
      ctx._dmSvg = null;
      Object.defineProperty(s, '_sh', { value: 0, writable: true, configurable: true, enumerable: false });
      if (rm.w > 40 && rm.h > 40) s._sh = clamp(Math.floor((cols(s).W * rm.h / rm.w - TOP - 24 - FOOT) / rows(s) - 23), 112, 260);
      const sel = new Set(ctx.sel && ctx.sel.ids ? ctx.sel.ids.map(k => ctx.sel.c + k) : []);
      const out = render(s, { sel, hi: '', hideH: hid(ctx, 'h') }); v.box.innerHTML = out.svg;
      size(ctx, out.W, out.H);
      ['h', 't', 'o'].forEach(c => s.col[c].forEach((col, k) => {
        if (!col) return; const g = v.box.querySelector(`.it[data-it="${c}"][data-k="${k}"]`);
        if (g) g.querySelectorAll('.st-stick').forEach(r => { r.style.fill = col; });
      }));
    },
    parts: '.it', partLabel: (ctx, el) => `1 ${PLN[el.dataset.it]}`,
    part: (ctx, el) => { const it = el.closest && el.closest('.wyt .it'); return it && it.dataset.it ? it.dataset.it + it.dataset.k : null; },
    getCol: (ctx, id) => (ctx.s.col[id[0]] || [])[+id.slice(1)] || null,
    setCol: (ctx, id, c) => { const a = ctx.s.col[id[0]]; if (a && +id.slice(1) < ctx.s[id[0]]) a[+id.slice(1)] = c; },
    // a tap acts at once (no pop-up): a ten or a hundred breaks, a one makes a ten (with 10 ones), an empty place adds 1
    tap(ctx, el) {
      if (ctx.s.dm) return;          // the Show me picture is the plan's: Next / Back move it
      TK.closePops(); ctx.sel = null;
      const it = el.closest && el.closest('.it'), col = el.closest && el.closest('[data-col]');
      if (it) {
        const c = it.dataset.it, k = +it.dataset.k;
        if (c === 'o') return ctx.act(() => this.make(ctx, 'o', [k]));
        return ctx.act(() => this.brk(ctx, c, k));
      }
      if (col) return ctx.act(() => this.step(ctx, col.dataset.col, 1));
    },
    mount(ctx) {
      const { v } = ctx;
      let g = null, ghost = null, lasso = null;
      const colAt = x => { const C = cols(ctx.s); return C.h && x < C.t[0] - 10 ? 'h' : x < C.o[0] - 10 ? 't' : 'o'; };
      const ORDER = { o: 0, t: 1, h: 2 };
      const selEl = (c, k, on) => { const el = v.box.querySelector(`.it[data-it="${c}"][data-k="${k}"]`); if (el) el.classList.toggle('sel', on); };
      v.box.addEventListener('pointerdown', e => {
        if (e.button || !ctx.svg() || ctx.s.dm) return;
        const it = e.target.closest('.it');
        g = { x: e.clientX, y: e.clientY, p: svgPt(ctx.svg(), e), it: it ? [it.dataset.it, +it.dataset.k] : null, el: e.target, mode: null, ids: [] };
        v.box.setPointerCapture(e.pointerId);
      });
      v.box.addEventListener('pointermove', e => {
        if (!g) return; const s = ctx.s;
        if (!g.mode && Math.hypot(e.clientX - g.x, e.clientY - g.y) > 12) {
          TK.closePops(); g.mode = g.it ? 'drag' : 'lasso';
          if (g.mode === 'drag') { ghost = document.createElement('div'); ghost.className = 'wy wy-ghost'; document.body.appendChild(ghost); selEl(g.it[0], g.it[1], true); }
          else { g.c = colAt(g.p[0]); lasso = document.createElementNS(NS, 'rect'); lasso.setAttribute('class', 'wy-lasso'); lasso.setAttribute('rx', 16); ctx.svg().appendChild(lasso); }
        }
        if (!g.mode) return;
        const p = svgPt(ctx.svg(), e);
        if (g.mode === 'drag') {
          let tc = colAt(p[0]); const c = g.it[0];
          // a ten dragged left of the Tens with no bucket yet: the bucket is where a hundred is made
          if (!cols(s).h && c === 't' && p[0] < 0) tc = 'h';
          const d = ORDER[tc] - ORDER[c];
          ghost.style.left = e.clientX + 'px'; ghost.style.top = e.clientY + 'px';
          ghost.textContent = d === 1 ? `Make 1 ${PLN[tc]}` : d === -1 ? `Break into 10 ${PLN[tc]}s` : `1 ${PLN[c]}`;
          ghost.classList.toggle('go', Math.abs(d) === 1); g.tc = tc;
          v.box.querySelectorAll('.colbg').forEach(r => r.classList.toggle('hi', Math.abs(d) === 1 && r.dataset.col === tc));
        } else {
          const x = Math.min(p[0], g.p[0]), y = Math.min(p[1], g.p[1]), w = Math.abs(p[0] - g.p[0]), h = Math.abs(p[1] - g.p[1]);
          Object.entries({ x, y, width: w, height: h }).forEach(([a, b]) => lasso.setAttribute(a, b));
          g.ids = [];
          for (let k = 0; k < (s[g.c] || 0); k++) {
            const [bx, by, bw, bh] = box(s, g.c, k), cx = bx + bw / 2, cy = by + bh / 2, inn = cx > x && cx < x + w && cy > y && cy < y + h;
            selEl(g.c, k, inn); if (inn) g.ids.push(k);
          }
          lasso.classList.toggle('ten', g.ids.length >= 10 && g.c !== 'h');
        }
      });
      const end = e => {
        if (!g) return; const G0 = g; g = null;
        if (ghost) { ghost.remove(); ghost = null; } if (lasso) { lasso.remove(); lasso = null; }
        if (!G0.mode) return e.type === 'pointerup' && this.tap(ctx, G0.el, pt(e));
        if (G0.mode === 'drag') {
          const [c, k] = G0.it, tc = G0.tc, d = ORDER[tc] - ORDER[c];
          if (d === -1) return ctx.act(() => this.brk(ctx, c, k));
          if (d === 1) return ctx.act(() => this.make(ctx, c, [k]));
          return ctx.draw();
        }
        // a ring: 10 ones make a ten, 10 tens make a hundred; fewer says how many it needs
        if (G0.ids.length >= 10 && UP[G0.c]) return ctx.act(() => this.make(ctx, G0.c, G0.ids));
        if (G0.ids.length && UP[G0.c]) ctx.toast(`${G0.ids.length} ${PLN[G0.c]}${G0.ids.length === 1 ? '' : 's'}: ring 10 ${PLN[G0.c]}s to make 1 ${PLN[UP[G0.c]]}`);
        ctx.draw();
      };
      v.box.addEventListener('pointerup', end); v.box.addEventListener('pointercancel', end);
    },
    help: [
      { demo: 'tap', say: 'Tap a ten to break it into 10 ones.', show: ctx => { const s = ctx.s, c = s.t ? 't' : 'o', [x, y, w, h] = box(s, c, 0); return { tap: true, pts: [P2S(ctx, x + w / 2, y + h / 2)] }; } },
      { demo: 'circle', say: 'Draw a ring around 10 ones. They make 1 ten. Or tap a one when there are 10 or more.', show: ctx => { const C = cols(ctx.s); return { pts: ellipse(ctx, C.o[0] + C.o[1] / 2, TOP + 76, 150, 82) }; } },
      { demo: 'drag', say: 'Drag a ten to the Ones. It breaks into 10 ones.', show: ctx => { const s = ctx.s, C = cols(s), [x, y, w, h] = box(s, 't', 0); return { pts: [P2S(ctx, x + w / 2, y + h / 2), P2S(ctx, C.o[0] - 30, y + h / 2), P2S(ctx, C.o[0] + C.o[1] / 2, TOP + 300)] }; } },
      { demo: 'drag', say: 'Drag a ten into the bucket to make 1 hundred. You need 10 tens.', show: ctx => { const s = ctx.s, C = cols(s), [x, y, w, h] = box(s, 't', 0); return { pts: [P2S(ctx, x + w / 2, y + h / 2), P2S(ctx, C.h ? 300 : C.t[0] + 30, TOP + 200), P2S(ctx, C.h ? 190 : C.t[0] + 10, TOP + 320)] }; } },
      { demo: 'step', say: 'Use Tens and Ones − and + under the picture to add or take away 1.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="t"][data-cd="1"]')] }) },
      { demo: 'field', say: 'Tap the ? to see the number.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]')] }) },
    ],
    tips: ['Ask "How many ones are in 1 ten?" before you break a ten, then tap it to check.',
      'Circling 10 ones (a ring) is the same move as bundling real sticks with a rubber band.',
      'Color 3 of the tens red with the pen, then ask: how much is red? (30)',
      'Keep the Number "?" hidden and let students count the bundles first.',
      'The gear has Make 1 ten, Break 1 ten, the Hundreds bucket and Clear.'],
    coach: [
      { at: ctx => { const s = ctx.s, c = s.t ? 't' : 'o', [x, y, w, h] = box(s, c, 0); return R2S(ctx, x, y, w, h); }, say: 'Tap a ten to break it into 10 ones.', side: 'right' },
      { at: ctx => { const C = cols(ctx.s); return R2S(ctx, C.o[0] + 6, TOP + 10, C.o[1] - 10, 130); }, say: 'Draw a ring around 10 ones to make a ten.', side: 'below' },
      HELPBTN],
    box, cols, value,
  };
  (TK.again || (d => { (TK.againQ = TK.againQ || []).push(d); }))(def);      // a problem no plan reads, read once more as the sum it asks for (pvchart.js)
  TK.define(def);
})();