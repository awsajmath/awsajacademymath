/* Printable materials library (top 15, Ana's order, 11 Dec).
   One A4 page per call, drawn as plain SVG in millimetres, so it prints true to size at 100% ("Actual size").
   Rules (Ana / Tim): A4; straight dashed cut lines that run edge to edge (one pass on a paper cutter);
   round pieces sit inside square cells; enough for 10 students + 1 teacher set (the kit works out the copies).

   AwsajPrintables.ITEMS                 -> { id: { name, perSheet, unit, pages(v) } }
   AwsajPrintables.pages(id, variant)     -> [svg, ...]  (one or more A4 pages: e.g. counters = red page + yellow page)
   AwsajPrintables.variantFor(id, lesson) -> the variant that fits the lesson (grade, title, example text)
   AwsajPrintables.sheetsFor(id, classTotal, variant) -> how many copies of the page set the class needs
   AwsajPrintables.mapId(materialsId)     -> which printable a materials-list id prints as (null = real object only)

   Works in the browser (window.AwsajPrintables) and in Node (module.exports) for the PDF renderer. */
(function (root) {
  'use strict';
  const C = {
    ink: '#1b1b1b', cut: '#8a8a8a', red: '#d8453a', yel: '#f5c518', blue: '#2f6fc4', grn: '#2f9a55',
    pale: '#eef4fc', b10: '#9cc3ee', b10e: '#2f6fc4', head: '#1F4E8C'
  };
  const F = "Andika, Lexend, Arial, sans-serif";
  const r1 = n => Math.round(n * 100) / 100;

  /* ---------- page + drawing helpers ---------- */
  function page(body, o) {
    const land = o.land, W = land ? 297 : 210, H = land ? 210 : 297;
    const how = o.how ? `<text x="${W - 10}" y="15" text-anchor="end" font-size="4" fill="#555" font-family="${F}">${o.how}</text>` : '';
    return `<svg xmlns="http://www.w3.org/2000/svg" class="pr-page${land ? ' pr-land' : ''}" viewBox="0 0 ${W} ${H}" width="${W}mm" height="${H}mm">` +
      `<text x="10" y="15" font-size="7" font-weight="700" fill="${C.head}" font-family="${F}">${o.title}</text>${how}` +
      `<text x="10" y="${H - 6}" font-size="3" fill="#888" font-family="${F}">Awsaj Math · ${o.foot || 'print at 100% (Actual size)'}</text>` +
      body + '</svg>';
  }
  const rect = (x, y, w, h, o = {}) => `<rect x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" fill="${o.f || 'none'}" stroke="${o.s || C.ink}" stroke-width="${o.sw == null ? 0.5 : o.sw}"${o.rx ? ` rx="${o.rx}"` : ''}/>`;
  const circ = (x, y, r, o = {}) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(r)}" fill="${o.f || 'none'}" stroke="${o.s || C.ink}" stroke-width="${o.sw == null ? 0.5 : o.sw}"/>`;
  const ln = (x1, y1, x2, y2, o = {}) => `<line x1="${r1(x1)}" y1="${r1(y1)}" x2="${r1(x2)}" y2="${r1(y2)}" stroke="${o.s || C.ink}" stroke-width="${o.sw || 0.5}"${o.dash ? ` stroke-dasharray="${o.dash}"` : ''}/>`;
  const tx = (x, y, t, s, o = {}) => `<text x="${r1(x)}" y="${r1(y)}" font-size="${s}" text-anchor="${o.a || 'middle'}" font-weight="${o.b ? 700 : 400}" fill="${o.f || C.ink}" font-family="${F}">${t}</text>`;
  // straight dashed cut lines, edge to edge across the whole cut area: xs (vertical) and ys (horizontal)
  function cuts(xs, ys, x0, y0, x1, y1) {
    let b = '';
    xs.forEach(x => { b += ln(x, y0 - 4, x, y1 + 4, { s: C.cut, sw: 0.35, dash: '2.2 1.6' }); });
    ys.forEach(y => { b += ln(x0 - 4, y, x1 + 4, y, { s: C.cut, sw: 0.35, dash: '2.2 1.6' }); });
    return b;
  }
  // a grid of cut cells: cols x rows of size w x h starting at (x, y), each cell drawn by fn(cx, cy, i, c, r)
  function cells(x, y, cols, rows, w, h, fn) {
    let b = '';
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) b += fn(x + c * w, y + r * h, r * cols + c, c, r);
    const xs = [], ys = [];
    for (let c = 0; c <= cols; c++) xs.push(x + c * w);
    for (let r = 0; r <= rows; r++) ys.push(y + r * h);
    return b + cuts(xs, ys, x, y, x + cols * w, y + rows * h);
  }
  // a stacked fraction a/b centred at (x, y)
  const frac = (x, y, a, b, s) => tx(x, y - s * 0.12, a, s, { b: 1 }) + ln(x - s * 0.42, y + s * 0.08, x + s * 0.42, y + s * 0.08, { sw: s * 0.06 }) + tx(x, y + s * 0.95, b, s, { b: 1 });
  const CUT = 'Cut on the dashed lines';

  /* ---------- the 15 items ---------- */
  // 1. Two-color counters: a red page and a yellow page (glue back to back for two-sided counters)
  const COUNTER = { cols: 9, rows: 12, cell: 21 };
  function counters() {
    const { cols, rows, cell } = COUNTER, x0 = (210 - cols * cell) / 2;
    return [['red', C.red], ['yellow', C.yel]].map(([nm, col]) => page(
      cells(x0, 22, cols, rows, cell, cell, (x, y) => circ(x + cell / 2, y + cell / 2, 8.2, { f: col, sw: 0.6 })),
      { title: `Two-color counters: ${nm}`, how: 'Glue the red and yellow pages back to back, then cut' }));
  }
  // 2. Linking cubes as squares, 2 colors (a blue page and a green page)
  function cubes() {
    const cols = 9, rows = 12, cell = 21, x0 = (210 - cols * cell) / 2;
    return [['blue', C.blue], ['green', C.grn]].map(([nm, col]) => page(
      cells(x0, 22, cols, rows, cell, cell, (x, y) => rect(x + 2, y + 2, cell - 4, cell - 4, { f: col, sw: 0.6, rx: 1 }) +
        rect(x + 5, y + 5, cell - 10, cell - 10, { f: 'none', s: '#ffffff', sw: 0.5, rx: 0.6 })),
      { title: `Linking cubes: ${nm}`, how: CUT }));
  }
  // 3. Base 10, true to size with each other: unit 1 cm, rod 1 x 10 cm, flat 10 x 10 cm
  const b10grid = (x, y, w, h) => { let b = rect(x, y, w, h, { f: C.b10, s: C.b10e, sw: 0.5 });
    for (let i = 1; i < w / 10; i++) b += ln(x + i * 10, y, x + i * 10, y + h, { s: C.b10e, sw: 0.2 });
    for (let i = 1; i < h / 10; i++) b += ln(x, y + i * 10, x + w, y + i * 10, { s: C.b10e, sw: 0.2 });
    return b; };
  function base10Rods() {   // 2 rows of 16 rods (10 cm x 1 cm), with 2 mm cutting room around each
    const cols = 16, w = 12, h = 104, x0 = (210 - cols * w) / 2, rows = 2;
    return [page(cells(x0, 24, cols, rows, w, h, (x, y) => b10grid(x + 1, y + 2, 10, 100)) +
      tx(105, 24 + rows * h + 14, '1 rod = 10 ones. Each rod is 10 cm long, the same as 10 unit squares in a row.', 4.2),
      { title: 'Base 10 rods (tens)', how: CUT })];
  }
  function base10Units() {  // 1 cm squares with cutting room: 1.4 cm cells
    const cols = 13, rows = 18, s = 14, x0 = (210 - cols * s) / 2;
    return [page(cells(x0, 24, cols, rows, s, s, (x, y) => b10grid(x + 2, y + 2, 10, 10)),
      { title: 'Base 10 units (ones)', how: CUT })];
  }
  function base10Flats() {  // 2 flats (10 cm x 10 cm) per page
    const w = 112, h = 120, x0 = (210 - w) / 2;
    return [page(cells(x0, 26, 1, 2, w, h, (x, y) => b10grid(x + 6, y + 10, 100, 100)) +
      tx(105, 284, '1 flat = 10 rods = 100 ones', 4.2), { title: 'Base 10 flats (hundreds)', how: CUT })];
  }
  // 4. Ten frames (cells big enough for a counter): 4 per page
  function tenFrames() {
    const s = 26, fw = 5 * s, fh = 2 * s, cw = 160, ch = 64, x0 = (210 - cw) / 2;
    return [page(cells(x0, 24, 1, 4, cw, ch, (x, y) => { let b = '';
      const fx = x + (cw - fw) / 2, fy = y + (ch - fh) / 2;
      for (let r = 0; r < 2; r++) for (let c = 0; c < 5; c++) b += rect(fx + c * s, fy + r * s, s, s, { sw: 0.9 });
      return b + rect(fx, fy, fw, fh, { sw: 1.6 }); }), { title: 'Ten frames', how: CUT })];
  }
  // 5. Number line strips: v = "0-10", "0-20", "0-100" (by 10s), "0-100x" (by 1s, 2 strips of 50), "blank"
  function numberLines(v) {
    v = v || '0-20';
    const n = 8, h = 32, x0 = 12, x1 = 198, len = x1 - x0 - 12;
    const spec = { '0-10': [10, 1, 1], '0-20': [20, 1, 1], '0-100': [10, 10, 1], 'blank': [10, 0, 1] }[v] || [20, 1, 1];
    const [steps, by] = spec;
    return [page(cells(x0, 24, 1, n, x1 - x0, h, (x, y) => { const ly = y + 13; let b = ln(x + 6, ly, x + 6 + len, ly, { sw: 0.9 });
      b += `<path d="M${r1(x + 6 + len + 4)} ${ly} l-4 -2.2 v4.4z" fill="${C.ink}"/><path d="M${r1(x + 2)} ${ly} l4 -2.2 v4.4z" fill="${C.ink}"/>`;
      for (let i = 0; i <= steps; i++) { const px = x + 6 + i * len / steps, big = by === 1 ? (i % 5 === 0) : true;
        b += ln(px, ly - (big ? 3.5 : 2.4), px, ly + (big ? 3.5 : 2.4), { sw: big ? 0.8 : 0.5 });
        if (by) b += tx(px, ly + 10, i * by, steps > 10 ? 4.4 : 5.2, { b: big }); }
      return b; }), { title: v === 'blank' ? 'Number lines (blank)' : `Number lines ${v.replace('-', ' to ')}`, how: CUT })];
  }
  // 6. Number tracks: v = "1-10" (6 strips), "1-20" (2 rows of 10 each, 4 strips)
  function numberTracks(v) {
    v = v || '1-20';
    const s = 18, cols = 10, x0 = (210 - cols * s) / 2;
    if (v === '1-10') return [page(cells(x0 - 4, 24, 1, 6, cols * s + 8, 40, (x, y) => { let b = '';
      for (let i = 0; i < 10; i++) b += rect(x + 4 + i * s, y + 11, s, s, { sw: 0.8 }) + tx(x + 4 + i * s + s / 2, y + 11 + s * 0.7, i + 1, 7, { b: 1 });
      return b; }), { title: 'Number tracks 1 to 10', how: CUT })];
    return [page(cells(x0 - 4, 24, 1, 5, cols * s + 8, 52, (x, y) => { let b = '';
      for (let i = 0; i < 20; i++) { const cx = x + 4 + (i % 10) * s, cy = y + 8 + Math.floor(i / 10) * s;
        b += rect(cx, cy, s, s, { sw: 0.8, f: i >= 10 ? '#fff6d6' : 'none' }) + tx(cx + s / 2, cy + s * 0.7, i + 1, 6.6, { b: 1 }); }
      return b; }), { title: 'Number tracks 1 to 20', how: CUT })];
  }
  // 7. Hundred chart (1-100) or 120 chart (1-120): 1 per page
  function hundredChart(v) {
    const last = v === '120' ? 120 : 100, rows = last / 10, s = Math.min(18, 250 / rows), x0 = (210 - 10 * s) / 2;
    let b = '';
    for (let i = 0; i < last; i++) { const x = x0 + (i % 10) * s, y = 24 + Math.floor(i / 10) * s;
      b += rect(x, y, s, s, { sw: 0.5, f: (i + 1) % 10 === 0 ? '#e6f0fb' : 'none' }) + tx(x + s / 2, y + s * 0.66, i + 1, s * 0.36, { b: (i + 1) % 10 === 0 }); }
    b += rect(x0, 24, 10 * s, rows * s, { sw: 1.2 });
    return [page(b, { title: last === 120 ? '120 chart' : 'Hundred chart' })];
  }
  // 8. Place value mats: v = "TO", "HTO", "ThHTO" (one mat a page, landscape, columns colored like the slides)
  const PV = { Th: ['Thousands', '#e3f1e3', C.grn], H: ['Hundreds', '#e2edf9', C.blue], T: ['Tens', '#fbe3e0', C.red], O: ['Ones', '#fdf3cf', '#b8860b'] };
  function pvMat(v) {
    const cols = v === 'ThHTO' ? ['Th', 'H', 'T', 'O'] : v === 'HTO' ? ['H', 'T', 'O'] : ['T', 'O'];
    const x0 = 12, w = (297 - 24) / cols.length; let b = '';
    cols.forEach((c, i) => { const [nm, bg, fg] = PV[c], x = x0 + i * w;
      b += rect(x, 24, w, 20, { f: fg, sw: 0.8 }) + tx(x + w / 2, 38, nm, 9, { b: 1, f: '#fff' }) + rect(x, 44, w, 150, { f: bg, sw: 0.8 }); });
    return [page(b + rect(x0, 24, 297 - 24, 170, { sw: 1.4 }), { land: 1, title: 'Place value mat: ' + cols.map(c => PV[c][0]).join(', ') })];
  }
  // 9. Part-whole mat: whole on top, two parts below (one a page, circles big enough for 20 counters)
  function partWhole() {
    const b = ln(105, 126, 58, 174, { sw: 1.4 }) + ln(105, 126, 152, 174, { sw: 1.4 }) +
      circ(105, 84, 46, { f: '#e2edf9', sw: 1.4 }) + circ(56, 216, 46, { f: '#fdf3cf', sw: 1.4 }) + circ(154, 216, 46, { f: '#fdf3cf', sw: 1.4 }) +
      tx(105, 32, 'whole', 8, { b: 1, f: C.head }) + tx(56, 276, 'part', 8, { b: 1, f: '#8a6400' }) + tx(154, 276, 'part', 8, { b: 1, f: '#8a6400' });
    return [page(b, { title: 'Part-whole mat' })];
  }
  // 10. Digit cards 0-9 and sign cards (+, −, ×, ÷, =, <, >): one set a page
  function digitCards() {
    const items = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '+', '−', '×', '÷', '=', '&lt;', '&gt;', ' '];
    const cols = 4, w = 46, h = 51, x0 = (210 - cols * w) / 2;
    return [page(cells(x0, 22, cols, 5, w, h, (x, y, i) => { const t = items[i] || '';
      const sign = i >= 10, col = sign ? C.red : C.ink;
      return rect(x + 3, y + 3, w - 6, h - 6, { rx: 3, sw: 0.6, f: sign ? '#fdecea' : '#fff' }) + (t.trim() ? tx(x + w / 2, y + h / 2 + 10.5, t, 30, { b: 1, f: col }) : '') +
        (['6', '9'].includes(t) ? ln(x + w / 2 - 8, y + h - 9, x + w / 2 + 8, y + h - 9, { sw: 1.4 }) : ''); }),
      { title: 'Digit cards and sign cards', how: CUT })];
  }
  // 11. Qatar coins (dirhams) and notes (riyals): coins page + notes page. Plain value cards, not copies of real money.
  function money() {
    const coins = [1, 5, 10, 25, 50], cs = 30, x0 = (210 - 6 * cs) / 2;
    const cp = page(cells(x0, 22, 6, 8, cs, cs, (x, y, i, c, r) => { const v = coins[r % 5], rad = 9 + coins.indexOf(v) * 1.3;
      return circ(x + cs / 2, y + cs / 2, rad, { f: v >= 25 ? '#e9e3d0' : '#f0c98a', sw: 0.7 }) + circ(x + cs / 2, y + cs / 2, rad - 1.6, { sw: 0.3 }) +
        tx(x + cs / 2, y + cs / 2 + 0.6, v, 6.4, { b: 1 }) + tx(x + cs / 2, y + cs / 2 + 5.4, 'dirham' + (v > 1 ? 's' : ''), 2.6); }) +
      tx(105, 272, '100 dirhams = 1 riyal (QR 1)', 5, { b: 1 }), { title: 'Qatar coins (dirhams)', how: CUT });
    const notes = [1, 5, 10, 50, 100], nc = ['#f2e1a8', '#d9c4e8', '#c9e5c5', '#f5c8b8', '#bcd8ef'], nw = 90, nh = 42, nx = (210 - 2 * nw) / 2;
    const np = page(cells(nx, 22, 2, 6, nw, nh, (x, y, i, c, r) => { const k = r % 5, v = notes[k];
      return rect(x + 3, y + 3, nw - 6, nh - 6, { f: nc[k], sw: 0.7, rx: 2 }) + rect(x + 6, y + 6, nw - 12, nh - 12, { sw: 0.3, rx: 1.5 }) +
        tx(x + nw / 2, y + nh / 2 + 4, 'QR ' + v, 13, { b: 1 }) + tx(x + 14, y + 13, v, 5, { b: 1 }) + tx(x + nw - 14, y + nh - 9, v, 5, { b: 1 }) +
        tx(x + nw / 2, y + nh - 8, v === 1 ? '1 riyal' : v + ' riyals', 3.6); }),
      { title: 'Qatar notes (riyals)', how: CUT });
    return [cp, np];
  }
  // 12. Paper clock: face + hour and minute hands to cut out and join with a split pin
  function clock() {
    const cx = 105, cy = 118, R = 82; let b = circ(cx, cy, R, { f: '#fff', sw: 1.6 });
    for (let i = 0; i < 60; i++) { const a = i * Math.PI / 30, five = i % 5 === 0, ri = five ? R - 7 : R - 4;
      b += ln(cx + Math.sin(a) * ri, cy - Math.cos(a) * ri, cx + Math.sin(a) * R, cy - Math.cos(a) * R, { sw: five ? 1 : 0.4 }); }
    for (let h = 1; h <= 12; h++) { const a = h * Math.PI / 6; b += tx(cx + Math.sin(a) * (R - 17), cy - Math.cos(a) * (R - 17) + 4, h, 12, { b: 1 }); }
    b += circ(cx, cy, 1.6, { f: C.ink });
    // hands: hour (short, red) and minute (long, blue), in their own cut boxes
    b += cells(20, 216, 2, 1, 85, 40, (x, y, i) => i === 0
      ? `<path d="M${x + 12} ${y + 20} l10 -6 h38 l8 6 l-8 6 h-38 z" fill="${C.red}" stroke="${C.ink}" stroke-width=".5"/>` + circ(x + 17, y + 20, 1.3, { f: '#fff' }) + tx(x + 44, y + 36, 'hour hand (short)', 3.8)
      : `<path d="M${x + 6} ${y + 20} l8 -5 h56 l8 5 l-8 5 h-56 z" fill="${C.blue}" stroke="${C.ink}" stroke-width=".5"/>` + circ(x + 11, y + 20, 1.3, { f: '#fff' }) + tx(x + 44, y + 36, 'minute hand (long)', 3.8));
    b += tx(105, 274, 'Cut out the face and the hands. Push a split pin through the dots.', 4.2);
    return [page(b, { title: 'Paper clock', how: CUT })];
  }
  // 13. Fraction strips: 1 whole, halves, thirds, fourths, fifths, sixths, eighths, tenths, twelfths (strips 18 cm long)
  function fractionStrips() {
    const ds = [1, 2, 3, 4, 5, 6, 8, 10, 12], cols = ['#f7d6d2', '#fbe5c8', '#fdf3cf', '#e0f0d9', '#d6ebf5', '#e2dcf2', '#f6d9ea', '#e8e8e8', '#d9efe9'];
    const L = 180, h = 26, x0 = 15;
    return [page(cells(x0, 24, 1, ds.length, L, h, (x, y, k) => { const d = ds[k], w = L / d; let b = '';
      for (let i = 0; i < d; i++) b += rect(x + i * w, y + 3, w, h - 6, { f: cols[k], sw: 0.7 }) + (d === 1 ? tx(x + L / 2, y + h / 2 + 2.5, '1 whole', 7, { b: 1 }) : frac(x + i * w + w / 2, y + h / 2 - 1.6, 1, d, d > 8 ? 4.2 : 5));
      return b; }), { title: 'Fraction strips', how: 'Cut on the dashed lines. Keep each strip whole.' })];
  }
  // 14. 25 cm ruler strips (landscape page, true size): cm numbers, half-cm and mm marks
  function ruler() {
    const L = 250, x0 = (297 - L) / 2 - 3, h = 28; let b = '';
    b += cells(x0 - 3, 22, 1, 5, L + 12, h, (x, y) => { let s = rect(x + 3, y + 3, L + 6, h - 6, { f: '#fff9dc', sw: 0.5 });
      const zx = x + 6;
      for (let mm = 0; mm <= L; mm++) { const px = zx + mm, cm = mm % 10 === 0, half = mm % 5 === 0;
        s += ln(px, y + 3, px, y + 3 + (cm ? 8 : half ? 5.5 : 3.2), { sw: cm ? 0.45 : 0.22 });
        if (cm) s += tx(px, y + 17.5, mm / 10, 4.2, { b: 1 }); }
      return s + tx(zx + L + 1.5, y + 22, 'cm', 3, { a: 'end' }); });
    b += ln(x0 + 3, 182, x0 + 103, 182, { sw: 1.2 }) + ln(x0 + 3, 179, x0 + 3, 185, { sw: 1 }) + ln(x0 + 103, 179, x0 + 103, 185, { sw: 1 }) +
      tx(x0 + 110, 184, 'Check: this line is 10 cm. If not, print again at 100% (Actual size).', 4.2, { a: 'start' });
    return [page(b, { land: 1, title: '25 cm ruler strips', how: CUT })];
  }
  // 15. Square tiles (2 cm, to cut) and grid paper (1 cm squares)
  function squareTiles() {
    const cols = 8, rows = 11, s = 22, x0 = (210 - cols * s) / 2;
    return [page(cells(x0, 24, cols, rows, s, s, (x, y, i, c, r) => rect(x + 1, y + 1, 20, 20, { f: r % 2 ? '#f5c518' : '#2f9a55', sw: 0.5 })),
      { title: 'Square tiles (2 cm)', how: CUT })];
  }
  function gridPaper() {
    let b = ''; const x0 = 15, y0 = 24, w = 180, h = 260;
    for (let x = 0; x <= w; x += 10) b += ln(x0 + x, y0, x0 + x, y0 + h, { s: '#7aa7dd', sw: x % 50 ? 0.25 : 0.5 });
    for (let y = 0; y <= h; y += 10) b += ln(x0, y0 + y, x0 + w, y0 + y, { s: '#7aa7dd', sw: y % 50 ? 0.25 : 0.5 });
    return [page(b, { title: 'Grid paper (1 cm squares)' })];
  }

  /* ---------- catalogue ---------- */
  // perSheet: how many pieces one copy of the page set gives (null = 1 copy per student, the page itself is the item)
  const ITEMS = {
    counters:     { name: 'Two-color counters', pages: counters, perSheet: COUNTER.cols * COUNTER.rows, unit: 'counters', note: 'red page + yellow page, glued back to back' },
    cubes:        { name: 'Linking cubes (squares, 2 colors)', pages: cubes, perSheet: 108 * 2, unit: 'cubes', note: 'blue page + green page' },
    base10_rods:  { name: 'Base 10 rods (tens)', pages: base10Rods, perSheet: 32, unit: 'rods' },
    base10_units: { name: 'Base 10 units (ones)', pages: base10Units, perSheet: 13 * 18, unit: 'units' },
    base10_flats: { name: 'Base 10 flats (hundreds)', pages: base10Flats, perSheet: 2, unit: 'flats' },
    ten_frames:   { name: 'Ten frames', pages: tenFrames, perSheet: 4, unit: 'frames' },
    number_line:  { name: 'Number line strips', pages: numberLines, perSheet: 8, unit: 'lines', variants: ['0-10', '0-20', '0-100', 'blank'] },
    number_track: { name: 'Number tracks', pages: numberTracks, perSheet: v => v === '1-10' ? 6 : 5, unit: 'tracks', variants: ['1-10', '1-20'] },
    hundred_chart:{ name: 'Hundred chart / 120 chart', pages: hundredChart, perSheet: 1, unit: 'charts', variants: ['100', '120'] },
    pv_chart:     { name: 'Place value mat', pages: pvMat, perSheet: 1, unit: 'mats', variants: ['TO', 'HTO', 'ThHTO'] },
    part_whole_mat:{ name: 'Part-whole mat', pages: partWhole, perSheet: 1, unit: 'mats' },
    digit_cards:  { name: 'Digit cards and sign cards', pages: digitCards, perSheet: 1, unit: 'sets' },
    coins_notes:  { name: 'Qatar coins and notes', pages: money, perSheet: 60, unit: 'coins and notes', note: 'coins page + notes page' },
    clock:        { name: 'Paper clock', pages: clock, perSheet: 1, unit: 'clocks' },
    fraction_pieces:{ name: 'Fraction strips', pages: fractionStrips, perSheet: 1, unit: 'sets' },
    ruler:        { name: '25 cm ruler strips', pages: ruler, perSheet: 5, unit: 'rulers' },
    tiles:        { name: 'Square tiles (2 cm)', pages: squareTiles, perSheet: 88, unit: 'tiles' },
    grid_paper:   { name: 'Grid paper (1 cm)', pages: gridPaper, perSheet: 1, unit: 'sheets' }
  };
  // materials-list ids (materials_build.py ITEMS) that print as one of the pages above
  const MAP = { meter_stick: 'ruler', sign_cards: 'digit_cards', nonstandard_units: null, cm_cubes: 'base10_units', straws: 'base10_rods' };
  const mapId = id => (id in MAP) ? MAP[id] : (ITEMS[id] ? id : null);

  const gnum = g => g === 'PK' ? -1 : g === 'K' ? 0 : +String(g).replace(/\D/g, '') || 0;
  function variantFor(id, L) {
    const g = gnum(L && L.grade), t = ((L && L.title) || '') + ' ' + ((L && L.text) || '');
    if (id === 'number_line') { const m = t.match(/\b0 to (\d+)\b/);
      if (m) return +m[1] <= 10 ? '0-10' : +m[1] <= 20 ? '0-20' : '0-100';
      return g <= 0 ? '0-10' : g === 1 ? '0-20' : '0-100'; }
    if (id === 'number_track') return g <= 0 && !/\b(1[1-9]|20)\b/.test(t) ? '1-10' : '1-20';
    if (id === 'hundred_chart') return g === 1 ? '120' : '100';
    if (id === 'pv_chart') return /thousand|10,?000|\b\d{4}\b/i.test(t) || g >= 4 ? 'ThHTO' : /hundred|\b\d{3}\b/i.test(t) || g >= 2 ? 'HTO' : 'TO';
    return ITEMS[id] && ITEMS[id].variants ? ITEMS[id].variants[0] : '';
  }
  function sheetsFor(id, classTotal, v) {
    const it = ITEMS[id]; if (!it) return 0;
    const per = typeof it.perSheet === 'function' ? it.perSheet(v) : it.perSheet;
    return Math.max(1, Math.ceil((classTotal || 11) / per));
  }
  const api = { ITEMS, mapId, variantFor, sheetsFor, pages: (id, v) => ITEMS[id] ? ITEMS[id].pages(v) : [], ORDER: Object.keys(ITEMS) };
  if (typeof module === 'object' && module.exports) module.exports = api; else root.AwsajPrintables = api;
})(typeof window !== 'undefined' ? window : this);
