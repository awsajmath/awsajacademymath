/* Printable materials library (top 15, Ana's order, 11 Dec; items 16 and up from TODO.md added after).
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
    const how = o.how ? `<text x="${W - 10}" y="15" text-anchor="end" font-size="${Math.min(4, (W - 24 - o.title.length * 3.9) / (o.how.length * .52)).toFixed(2)}" fill="#555" font-family="${F}">${o.how}</text>` : '';
    return `<svg xmlns="http://www.w3.org/2000/svg" class="pr-page${land ? ' pr-land' : ''}" viewBox="0 0 ${W} ${H}" width="${W}mm" height="${H}mm">` +
      `<text x="10" y="15" font-size="7" font-weight="700" fill="${C.head}" font-family="${F}">${o.title}</text>${how}` +
      `<text x="10" y="${H - 6}" font-size="3" fill="#888" font-family="${F}">© 2027 Cultivating the Digital · ${o.foot || 'print at 100% (Actual size)'}</text>` +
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
  // a riyal note (Ana 13 Dec, "improved riyal notes"): value color, light inner frame, big "QR 5", the word, corner numbers.
  // Plain value cards, not copies of real notes. The lesson pictures (lessons.py _note) use the same design and colors.
  const NOTE_C = { 1: '#e3d3b0', 5: '#f3bf98', 10: '#b5dcaa', 50: '#f4b3ac', 100: '#cfbfea', 200: '#acdcd5', 500: '#f2da82' };
  function noteCard(x, y, v, w, h) {
    const k = h / 40, big = String(v).length > 2 ? 12.5 : 15;
    return rect(x, y, w, h, { f: NOTE_C[v] || '#e6e6e6', sw: 0.7 * k, rx: 2.5 * k }) +
      `<rect x="${r1(x + 3 * k)}" y="${r1(y + 3 * k)}" width="${r1(w - 6 * k)}" height="${r1(h - 6 * k)}" rx="${r1(1.6 * k)}" fill="#ffffff" fill-opacity=".55" stroke="${C.ink}" stroke-width="${r1(0.3 * k)}"/>` +
      tx(x + w / 2, y + h * 0.6, 'QR ' + v, big * k, { b: 1 }) + tx(x + w / 2, y + h * 0.83, v === 1 ? '1 riyal' : v + ' riyals', 4.8 * k) +
      tx(x + 9 * k, y + 10.5 * k, v, 5 * k, { b: 1 }) + tx(x + w - 9 * k, y + h - 6 * k, v, 5 * k, { b: 1 });
  }
  // 11. Qatar coins (dirhams) and notes (riyals): coins page + notes page. Plain value cards, not copies of real money.
  function money() {
    const coins = [1, 5, 10, 25, 50], cs = 30, x0 = (210 - 6 * cs) / 2;
    const cp = page(cells(x0, 22, 6, 8, cs, cs, (x, y, i, c, r) => { const v = coins[r % 5], rad = 9 + coins.indexOf(v) * 1.3;
      const cx = x + cs / 2, cy = y + cs / 2;   // same coin as the lessons (lessons.py _coin): copper 1, 5, 10; silver 25, 50
      return circ(cx, cy, rad, { f: v >= 25 ? '#dfe3e8' : '#eab98a', sw: 0.8 }) +
        `<circle cx="${r1(cx)}" cy="${r1(cy)}" r="${r1(rad * 0.82)}" fill="#ffffff" fill-opacity=".45" stroke="${C.ink}" stroke-width=".3"/>` +
        tx(cx, cy + rad * 0.2, v, rad * (v < 10 ? 0.78 : 0.66), { b: 1 }) + tx(cx, cy + rad * 0.58, 'dh', rad * 0.36); }) +
      tx(105, 272, 'dh = dirhams.   100 dirhams = 1 riyal (QR 1)', 5, { b: 1 }), { title: 'Qatar coins (dirhams)', how: CUT });
    const notes = [1, 5, 10, 50, 100], nw = 90, nh = 42, nx = (210 - 2 * nw) / 2;
    const np = page(cells(nx, 22, 2, 6, nw, nh, (x, y, i, c, r) => noteCard(x + 3, y + 1, r < 5 ? notes[r] : (c ? 500 : 200), nw - 6, nh - 2)),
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

  /* ---------- items 16 and up (materials TODO list, 11 Dec) ---------- */
  const FOLD = '#2f6fc4';
  const foldLn = (x1, y1, x2, y2) => ln(x1, y1, x2, y2, { s: FOLD, sw: 0.5, dash: '4 1.4 0.8 1.4' });
  const poly = (pts, o = {}) => `<polygon points="${pts.map(p => r1(p[0]) + ',' + r1(p[1])).join(' ')}" fill="${o.f || 'none'}" stroke="${o.s || C.ink}" stroke-width="${o.sw == null ? 0.5 : o.sw}"${o.dash ? ` stroke-dasharray="${o.dash}"` : ''}/>`;
  const sector = (cx, cy, r, a0, a1, o = {}) => { // angles in degrees, 0 = up, clockwise
    const p = a => [cx + Math.sin(a * Math.PI / 180) * r, cy - Math.cos(a * Math.PI / 180) * r], [x0, y0] = p(a0), [x1, y1] = p(a1);
    return `<path d="M${r1(cx)} ${r1(cy)} L${r1(x0)} ${r1(y0)} A${r1(r)} ${r1(r)} 0 ${a1 - a0 > 180 ? 1 : 0} 1 ${r1(x1)} ${r1(y1)} Z" fill="${o.f || 'none'}" stroke="${o.s || C.ink}" stroke-width="${o.sw == null ? 0.5 : o.sw}"/>`; };
  const at = (cx, cy, r, a) => [cx + Math.sin(a * Math.PI / 180) * r, cy - Math.cos(a * Math.PI / 180) * r];
  const ccut = (x, y, r) => circ(x, y, r, { s: C.cut, sw: 0.35 }).replace('/>', ' stroke-dasharray="2.2 1.6"/>');
  const FOLDCUT = 'Cut on the gray dashed lines. Fold on the blue lines.';

  // 16. Place value counters: v = "whole" (1,000s, 100s, 10s, 1s) or "decimal" (1s, tenths, hundredths, thousandths)
  const PVC = { '1,000': [C.grn, '#fff'], '100': [C.blue, '#fff'], '10': [C.red, '#fff'], '1': [C.yel, C.ink],
    '0.1': ['#8e5bb5', '#fff'], '0.01': ['#1f9aa0', '#fff'], '0.001': ['#6b7280', '#fff'] };
  function pvCounters(v) {
    const vals = v === 'decimal' ? ['1', '0.1', '0.01', '0.001'] : ['1,000', '100', '10', '1'];
    const { cols, rows, cell } = COUNTER, x0 = (210 - cols * cell) / 2;
    return [page(cells(x0, 22, cols, rows, cell, cell, (x, y, i, c, r) => { const t = vals[Math.floor(r / 3)], [f, ink] = PVC[t];
      return circ(x + cell / 2, y + cell / 2, 8.2, { f, sw: 0.6 }) + tx(x + cell / 2, y + cell / 2 + 1.8, t, t.length > 3 ? 4.4 : 5.6, { b: 1, f: ink }); }),
      { title: v === 'decimal' ? 'Place value counters: 1, 0.1, 0.01, 0.001' : 'Place value counters: 1,000s, 100s, 10s, 1s', how: CUT })];
  }
  // 17. Fraction circles in square cells: whole, halves, thirds, fourths, sixths, eighths (same colors as the fraction strips)
  function fractionCircles() {
    const ds = [1, 2, 3, 4, 6, 8], col = { 1: '#f7d6d2', 2: '#fbe5c8', 3: '#fdf3cf', 4: '#e0f0d9', 6: '#e2dcf2', 8: '#f6d9ea' };
    const w = 92, h = 86, x0 = (210 - 2 * w) / 2;
    return [page(cells(x0, 24, 2, 3, w, h, (x, y, i) => { const d = ds[i], cx = x + w / 2, cy = y + h / 2, R = 38; let b = '';
      if (d === 1) return circ(cx, cy, R, { f: col[1], sw: 0.8 }) + tx(cx, cy + 2.5, '1 whole', 7, { b: 1 });
      for (let k = 0; k < d; k++) { b += sector(cx, cy, R, k * 360 / d, (k + 1) * 360 / d, { f: col[d], sw: 0.8 });
        const [lx, ly] = at(cx, cy, R * 0.6, (k + 0.5) * 360 / d); b += frac(lx, ly - 1.6, 1, d, d > 4 ? 4.2 : 5.2); }
      return b; }), { title: 'Fraction circles', how: 'Cut out each square, then cut on the lines of the circle' })];
  }
  // 18. 2D shape cards, cut on straight lines (name on every card)
  const SHAPES = [
    ['circle', '#f5c8b8', null], ['square', '#bcd8ef', [[-20, -20], [20, -20], [20, 20], [-20, 20]]],
    ['rectangle', '#c9e5c5', [[-26, -14], [26, -14], [26, 14], [-26, 14]]], ['triangle', '#f2e1a8', [[0, -22], [23, 18], [-23, 18]]],
    ['right triangle', '#d9c4e8', [[-18, -20], [-18, 18], [22, 18]]], ['pentagon', '#f6d9ea', [0, 1, 2, 3, 4].map(k => at(0, 0, 22, k * 72))],
    ['hexagon', '#e0f0d9', [0, 1, 2, 3, 4, 5].map(k => at(0, 0, 22, 30 + k * 60))], ['octagon', '#fbe5c8', [0, 1, 2, 3, 4, 5, 6, 7].map(k => at(0, 0, 22, 22.5 + k * 45))],
    ['rhombus', '#d6ebf5', [[0, -22], [16, 0], [0, 22], [-16, 0]]], ['parallelogram', '#f7d6d2', [[-16, -14], [28, -14], [16, 14], [-28, 14]]],
    ['trapezoid', '#e2dcf2', [[-14, -14], [14, -14], [26, 14], [-26, 14]]], ['kite', '#d9efe9', [[0, -22], [14, -8], [0, 22], [-14, -8]]]];
  function shapeCards() {
    const w = 62, h = 64, x0 = (210 - 3 * w) / 2;
    return [page(cells(x0, 24, 3, 4, w, h, (x, y, i) => { const [nm, f, pts] = SHAPES[i], cx = x + w / 2, cy = y + 28;
      return (pts ? poly(pts.map(p => [cx + p[0], cy + p[1]]), { f, sw: 0.9 }) : circ(cx, cy, 21, { f, sw: 0.9 })) + tx(cx, y + h - 6, nm, 5, { b: 1 }); }),
      { title: '2D shape cards', how: CUT })];
  }
  // 19. 3D shape nets (one landscape page each). Edges used once are cut lines (gray dashes), edges shared by two faces are folds (blue).
  function net(faces, title, extra) {
    const key = (a, b) => [a, b].map(p => r1(p[0]) + ',' + r1(p[1])).sort().join('|'), n = {}, ends = {};
    faces.forEach(f => f.pts.forEach((p, k) => { const q = f.pts[(k + 1) % f.pts.length], kk = key(p, q); n[kk] = (n[kk] || 0) + 1; ends[kk] = [p, q]; }));
    let b = faces.map(f => poly(f.pts, { f: f.tab ? '#eeeeee' : f.f || '#e2edf9', s: 'none', sw: 0 }) + (f.tab ? tx(f.pts.reduce((s, p) => s + p[0], 0) / f.pts.length, f.pts.reduce((s, p) => s + p[1], 0) / f.pts.length + 1, 'glue', 2.8, { f: '#777' }) : '')).join('');
    Object.keys(n).forEach(k => { const [p, q] = ends[k]; b += n[k] > 1 ? foldLn(p[0], p[1], q[0], q[1]) : ln(p[0], p[1], q[0], q[1], { s: C.cut, sw: 0.45, dash: '2.2 1.6' }); });
    return page(b + (extra || ''), { land: 1, title, how: FOLDCUT });
  }
  const R = (x, y, w, h, f) => ({ pts: [[x, y], [x + w, y], [x + w, y + h], [x, y + h]], f });
  const tab = (p, q, away, d = 7) => { // a glue tab on edge p-q, on the side away from the point "away" (the face's middle)
    const dx = q[0] - p[0], dy = q[1] - p[1], L = Math.hypot(dx, dy), k = Math.min(0.25, d / L);
    let nx = dy / L * d, ny = -dx / L * d; const mx = (p[0] + q[0]) / 2, my = (p[1] + q[1]) / 2;
    if ((away[0] - mx) * nx + (away[1] - my) * ny > 0) { nx = -nx; ny = -ny; }
    return { tab: 1, pts: [p, q, [q[0] - dx * k + nx, q[1] - dy * k + ny], [p[0] + dx * k + nx, p[1] + dy * k + ny]] }; };
  const mid = f => [f.pts.reduce((s, p) => s + p[0], 0) / f.pts.length, f.pts.reduce((s, p) => s + p[1], 0) / f.pts.length];
  // box net: a row of 4 side faces (widths w0, w1, w0, w1, height c) with the top and bottom on the 2nd face; 7 glue tabs
  function boxNet(x, y, w0, w1, c, title) {
    const F1 = '#e2edf9', F2 = '#fdf3cf', y1 = y + w0, y2 = y1 + c, xs = [x, x + w0, x + w0 + w1, x + 2 * w0 + w1, x + 2 * w0 + 2 * w1];
    const f = [R(xs[0], y1, w0, c, F2), R(xs[1], y1, w1, c, F1), R(xs[2], y1, w0, c, F2), R(xs[3], y1, w1, c, F1), R(xs[1], y, w1, w0, F2), R(xs[1], y2, w1, w0, F2)];
    const t = (i, p, q) => tab(p, q, mid(f[i]));
    f.push(t(3, [xs[4], y1], [xs[4], y2]), t(0, [xs[0], y1], [xs[1], y1]), t(0, [xs[0], y2], [xs[1], y2]), t(2, [xs[2], y1], [xs[3], y1]),
      t(2, [xs[2], y2], [xs[3], y2]), t(3, [xs[3], y1], [xs[4], y1]), t(3, [xs[3], y2], [xs[4], y2]));
    return net(f, title);
  }
  function nets() {
    const out = [], F1 = '#e2edf9', F2 = '#fdf3cf';
    out.push(boxNet(60, 34, 44, 44, 44, 'Net of a cube (4.4 cm)'));
    out.push(boxNet(40, 34, 36, 70, 46, 'Net of a rectangular prism (7 cm by 3.6 cm by 4.6 cm)'));
    { const s = 50, L = 110, th = s * Math.sqrt(3) / 2, x = (297 - L) / 2, y = 30; // triangular prism: 3 rectangles stacked, a triangle left and right of the middle one
      const f = [R(x, y, L, s, F1), R(x, y + s, L, s, F2), R(x, y + 2 * s, L, s, F1),
        { pts: [[x, y + s], [x, y + 2 * s], [x - th, y + 1.5 * s]], f: F2 }, { pts: [[x + L, y + s], [x + L, y + 2 * s], [x + L + th, y + 1.5 * s]], f: F2 }];
      const a = mid(f[0]), c = mid(f[2]);
      f.push(tab([x, y + 3 * s], [x + L, y + 3 * s], c), tab([x, y], [x, y + s], a), tab([x + L, y], [x + L, y + s], a), tab([x, y + 2 * s], [x, y + 3 * s], c), tab([x + L, y + 2 * s], [x + L, y + 3 * s], c));
      out.push(net(f, 'Net of a triangular prism')); }
    { const s = 60, hgt = 56, cx = 148.5, cy = 114, h2 = s / 2; // square-based pyramid
      const A = [cx - h2, cy - h2], B = [cx + h2, cy - h2], Cc = [cx + h2, cy + h2], D = [cx - h2, cy + h2];
      const T = [[A, B, [cx, cy - h2 - hgt]], [B, Cc, [cx + h2 + hgt, cy]], [Cc, D, [cx, cy + h2 + hgt]], [D, A, [cx - h2 - hgt, cy]]].map(p => ({ pts: p, f: F1 }));
      const f = [{ pts: [A, B, Cc, D], f: F2 }].concat(T);
      T.forEach(t => f.push(tab(t.pts[1], t.pts[2], mid(t), 6)));
      out.push(net(f, 'Net of a square-based pyramid')); }
    { const r = 20, Cf = 2 * Math.PI * r, hh = 70, x = (297 - Cf) / 2 - 4, y = 26 + 2 * r + 2; // cylinder: curved face + 2 circles
      const rc = R(x, y, Cf, hh, F1), f = [rc, tab([x + Cf, y], [x + Cf, y + hh], mid(rc))];
      const ex = circ(x + Cf / 2, y - r, r, { f: F2, s: 'none' }) + circ(x + Cf / 2, y + hh + r, r, { f: F2, s: 'none' }) + ccut(x + Cf / 2, y - r, r) + ccut(x + Cf / 2, y + hh + r, r) +
        tx(148.5, 196, 'Roll the rectangle into a tube and glue the tab. Tape a circle on each end.', 4.2);
      out.push(net(f, 'Net of a cylinder', ex)); }
    { const l = 80, rb = 26, ang = 360 * rb / l, cx = 110, cy = 40; // cone: a sector (120°) + the circle base
      const [x0, y0] = at(cx, cy, l, 180 + ang / 2), [x1, y1] = at(cx, cy, l, 180 - ang / 2);
      let ex = `<path d="M${r1(cx)} ${r1(cy)} L${r1(x0)} ${r1(y0)} A${l} ${l} 0 0 0 ${r1(x1)} ${r1(y1)} Z" fill="${F1}" stroke="${C.cut}" stroke-width="0.45" stroke-dasharray="2.2 1.6"/>`;
      ex += circ(225, 110, rb, { f: F2, s: 'none' }) + ccut(225, 110, rb) + tx(148.5, 196, 'Roll the curved piece into a cone and tape it. Tape the circle on the bottom.', 4.2);
      out.push(page(ex, { land: 1, title: 'Net of a cone', how: 'Cut on the gray dashed lines' })); }
    return out;
  }
  // 20. Geoboard dot paper: 6 boards of 5 by 5 dots (1.5 cm apart)
  function geoboardDots() {
    const w = 92, h = 86, x0 = (210 - 2 * w) / 2, g = 15;
    return [page(cells(x0, 24, 2, 3, w, h, (x, y) => { let b = ''; const ox = x + (w - 4 * g) / 2, oy = y + (h - 4 * g) / 2;
      for (let r = 0; r < 5; r++) for (let c = 0; c < 5; c++) b += circ(ox + c * g, oy + r * g, 1.1, { f: C.ink, sw: 0 });
      return b; }), { title: 'Geoboard dot paper', how: 'Draw with a ruler from dot to dot' })];
  }
  // 21. Right-angle checkers (square corner cards) or paper protractors: v = "checker" | "protractor"
  function angleTools(v) {
    if (v === 'protractor') {
      const w = 180, h = 124, x0 = 15;
      return [page(cells(x0, 24, 1, 2, w, h, (x, y) => { const cx = x + w / 2, cy = y + h - 22, R = 80; let b = sector(cx, cy, R, -90, 90, { f: '#fff9dc', sw: 0.7 });
        for (let d = 0; d <= 180; d++) { const a = d - 90, long = d % 10 === 0, mid = d % 5 === 0, L = long ? 7 : mid ? 5 : 3;
          const [p, q] = [at(cx, cy, R, a), at(cx, cy, R - L, a)]; b += ln(p[0], p[1], q[0], q[1], { sw: long ? 0.45 : 0.22 });
          if (long) { const [ox, oy] = at(cx, cy, R - 11, a), [ix, iy] = at(cx, cy, R - 18, a);
            b += tx(ox, oy + 1.2, d, 3.4, { b: 1 }) + tx(ix, iy + 1.2, 180 - d, 3, { f: C.red }); } }
        return b + ln(cx - R, cy, cx + R, cy, { sw: 0.6 }) + ln(cx, cy, cx, cy - 6, { sw: 0.6 }) + circ(cx, cy, 1.2, { f: C.ink }) + tx(cx, cy + 8, 'Put this dot on the corner of the angle', 3.6); }),
        { title: 'Paper protractors (0° to 180°)', how: CUT })];
    }
    const s = 44, x0 = (210 - 4 * s) / 2;
    return [page(cells(x0, 24, 4, 5, s, s, (x, y) => rect(x + 3, y + 3, 14, 14, { f: '#fdf3cf', sw: 0 }) + rect(x + 3, y + 3, 8, 8, { sw: 0.7 }) +
        ln(x + 3, y + 3, x + s - 3, y + 3, { sw: 1.4, s: C.red }) + ln(x + 3, y + 3, x + 3, y + s - 3, { sw: 1.4, s: C.red }) + tx(x + s / 2 + 5, y + s / 2 + 6, 'right angle', 3.4)),
      { title: 'Right-angle checkers', how: 'Cut on the dashed lines. Use the red corner.' })];
  }
  // 22. Paper thermometer (−20 °C to 50 °C) with a red and white sliding strip
  function thermometer() {
    const lo = -20, hi = 50, mm = 3, X = 96, top = 34, bot = top + (hi - lo) * mm, w = 10;
    let b = rect(X - w / 2, top - 8, w, bot - top + 14, { f: '#fff', sw: 0.8, rx: 5 }) + circ(X, bot + 14, 10, { f: C.red, sw: 0.8 });
    for (let t = lo; t <= hi; t++) { const y = bot - (t - lo) * mm, ten = t % 10 === 0, five = t % 5 === 0;
      b += ln(X + w / 2, y, X + w / 2 + (ten ? 8 : five ? 5.5 : 3), y, { sw: ten ? 0.5 : 0.25 });
      if (ten) b += tx(X + w / 2 + 10, y + 1.6, (t < 0 ? '−' + (-t) : t) + ' °C', 4.4, { a: 'start', b: 1 }); }
    b += ln(X - 6, top - 6, X + 6, top - 6, { s: C.red, sw: 0.7 }) + ln(X - 6, bot + 3, X + 6, bot + 3, { s: C.red, sw: 0.7 }) +
      tx(X - 10, top - 5, 'cut slit', 3.2, { a: 'end', f: C.red }) + tx(X - 10, bot + 4, 'cut slit', 3.2, { a: 'end', f: C.red });
    const L = bot - top + 6, sx = 150; // two strips: red half and white half, glue end to end
    b += cells(sx, 30, 2, 1, 14, L, (x, y, i) => rect(x + 3, y + 2, 8, L - 4, { f: i ? '#fff' : C.red, sw: 0.4 }) + tx(x + 7, y + L / 2, i ? 'white' : 'red', 3, { f: i ? C.ink : '#fff' }).replace('<text', `<text transform="rotate(-90 ${r1(x + 7)} ${r1(y + L / 2)})"`));
    b += tx(105, 286 - 12, 'Cut the 2 slits. Glue the red strip to the white strip, end to end.', 3.8) + tx(105, 286 - 6, 'Push the strip through the slits. Slide it to show the temperature.', 3.8);
    return [page(b, { title: 'Paper thermometer', how: 'Cut on the dashed lines' })];
  }
  // 23. Calendar: a month of 31 days that starts on Sunday, and a blank month to fill in (week starts on Sunday)
  const DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  function calendar() {
    const mk = filled => { const w = 39, h = 28, x0 = (297 - 7 * w) / 2, y0 = 40; let b = tx(x0, 33, 'Month: ______________   Year: ________', 6, { a: 'start', b: 1 });
      DAYS.forEach((d, i) => { b += rect(x0 + i * w, y0, w, 10, { f: i === 5 || i === 6 ? '#fbe3e0' : '#e2edf9', sw: 0.6 }) + tx(x0 + i * w + w / 2, y0 + 7, d, 4.4, { b: 1 }); });
      for (let r = 0; r < 5; r++) for (let c = 0; c < 7; c++) { const n = r * 7 + c + 1;
        b += rect(x0 + c * w, y0 + 10 + r * h, w, h, { sw: 0.5 }) + (filled && n <= 31 ? tx(x0 + c * w + 4, y0 + 10 + r * h + 7, n, 5.5, { a: 'start', b: 1 }) : ''); }
      return page(b + rect(x0, y0, 7 * w, 10 + 5 * h, { sw: 1.2 }), { land: 1, title: filled ? 'Calendar: a month with 31 days' : 'Calendar: blank month' }); };
    return [mk(1), mk(0)];
  }
  // 24. Word cards: v = "days-months" (7 days + 12 months), "shapes" (shape name cards), "blank" (write-on cards)
  function wordCards(v) {
    const w = 62, h = 40, x0 = (210 - 3 * w) / 2;
    const deck = (words, title) => page(cells(x0, 24, 3, 6, w, h, (x, y, i) => rect(x + 3, y + 3, w - 6, h - 6, { rx: 2, sw: 0.5, f: '#fff' }) +
      (words[i] ? tx(x + w / 2, y + h / 2 + 2.5, words[i], words[i].length > 10 ? 6 : 7.5, { b: 1 }) : ln(x + 10, y + h / 2 + 6, x + w - 10, y + h / 2 + 6, { s: '#bbb', sw: 0.4 }))),
      { title, how: CUT });
    if (v === 'shapes') return shapeCards();
    if (v === 'blank') return [deck([], 'Word cards (blank, write a word on each)')];
    return [deck(DAYS.concat(['yesterday', 'today', 'tomorrow', 'week', 'weekend']), 'Word cards: days'), deck(MONTHS, 'Word cards: months')];
  }
  // 25. Spinner (stands in for dice): 1 to 6, with a pencil and a paper clip
  function spinners() {
    const w = 92, h = 128, x0 = (210 - 2 * w) / 2, cols = ['#f7d6d2', '#fbe5c8', '#fdf3cf', '#e0f0d9', '#d6ebf5', '#e2dcf2'];
    return [page(cells(x0, 24, 2, 2, w, h, (x, y) => { const cx = x + w / 2, cy = y + 58, R = 38; let b = '';
      for (let k = 0; k < 6; k++) { b += sector(cx, cy, R, k * 60, (k + 1) * 60, { f: cols[k], sw: 0.8 }); const [lx, ly] = at(cx, cy, R * 0.66, k * 60 + 30); b += tx(lx, ly + 3.5, k + 1, 10, { b: 1 }); }
      return b + circ(cx, cy, 1.4, { f: C.ink }) + tx(cx, y + h - 14, 'Put a pencil on the dot through', 3.8) + tx(cx, y + h - 8, 'a paper clip. Flick the clip.', 3.8); }),
      { title: 'Spinners 1 to 6 (instead of dice)', how: CUT })];
  }
  // 26. Paper to fold: 3 strips, 2 squares, 2 circles in square cells
  function paperToFold() {
    let b = cells(15, 24, 1, 3, 180, 24, (x, y) => rect(x + 3, y + 3, 174, 18, { f: '#fff9dc', sw: 0.4 }));
    b += cells(20, 102, 2, 1, 85, 85, (x, y) => rect(x + 3, y + 3, 79, 79, { f: '#e2edf9', sw: 0.4 }));
    b += cells(20, 194, 2, 1, 85, 85, (x, y) => circ(x + 42.5, y + 42.5, 39, { f: '#e0f0d9', sw: 0.6 }));
    return [page(b, { title: 'Paper strips, squares and circles to fold', how: CUT })];
  }
  // 27. Group mats (for plates, cups or hoops): 6 plates on a sheet, no cutting
  function groupMats() {
    const w = 92, h = 84, x0 = (210 - 2 * w) / 2; let b = '';
    for (let r = 0; r < 3; r++) for (let c = 0; c < 2; c++) { const x = x0 + c * w, y = 26 + r * h;
      b += rect(x + 2, y + 2, w - 4, h - 4, { sw: 0.8, rx: 3 }) + circ(x + w / 2, y + h / 2, 36, { f: '#f4f7fb', s: '#9cc3ee', sw: 1.2 }); }
    return [page(b, { title: 'Group mats (6 plates)', how: 'One plate for each group. Print more for more groups.' })];
  }
  // 28. Multiplication chart 12 by 12
  function multChart() {
    const n = 12, s = 14, x0 = (210 - (n + 1) * s) / 2, y0 = 30; let b = '';
    for (let r = 0; r <= n; r++) for (let c = 0; c <= n; c++) { const x = x0 + c * s, y = y0 + r * s, head = !r || !c, sq = r && r === c;
      b += rect(x, y, s, s, { sw: 0.4, f: head ? '#1F4E8C' : sq ? '#fdf3cf' : 'none' }) +
        (r || c ? tx(x + s / 2, y + s * 0.68, !r ? (c ? c : '') : !c ? r : r * c, head ? 5.4 : 4.8, { b: head, f: head ? '#fff' : C.ink }) : tx(x + s / 2, y + s * 0.68, '×', 6, { b: 1, f: '#fff' })); }
    return [page(b + rect(x0, y0, (n + 1) * s, (n + 1) * s, { sw: 1.2 }), { title: 'Multiplication chart' })];
  }
  // 29. Picture counters (small objects to count and sort): 4 shapes x 3 colors
  const ICON = {
    star: (x, y, f) => poly([0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map(k => at(x, y, k % 2 ? 3.6 : 8, k * 36)), { f, sw: 0.5 }),
    heart: (x, y, f) => `<path d="M${r1(x)} ${r1(y + 7)} C${r1(x - 11)} ${r1(y - 1)} ${r1(x - 6)} ${r1(y - 9)} ${r1(x)} ${r1(y - 3.5)} C${r1(x + 6)} ${r1(y - 9)} ${r1(x + 11)} ${r1(y - 1)} ${r1(x)} ${r1(y + 7)} Z" fill="${f}" stroke="${C.ink}" stroke-width=".5"/>`,
    fish: (x, y, f) => `<path d="M${r1(x - 7)} ${r1(y)} Q${r1(x)} ${r1(y - 7)} ${r1(x + 5)} ${r1(y)} Q${r1(x)} ${r1(y + 7)} ${r1(x - 7)} ${r1(y)} Z M${r1(x + 4)} ${r1(y)} l5 -4 v8 z" fill="${f}" stroke="${C.ink}" stroke-width=".5"/>` + circ(x - 3.5, y - 1, 0.8, { f: C.ink, sw: 0 }),
    flower: (x, y, f) => [0, 1, 2, 3, 4].map(k => { const [px, py] = at(x, y, 4.4, k * 72); return circ(px, py, 3.4, { f, sw: 0.5 }); }).join('') + circ(x, y, 2.4, { f: C.yel, sw: 0.5 })
  };
  function pictureCounters() {
    const { cols, rows, cell } = COUNTER, x0 = (210 - cols * cell) / 2, kinds = ['star', 'heart', 'fish', 'flower'], fills = [C.red, C.blue, C.grn];
    return [page(cells(x0, 22, cols, rows, cell, cell, (x, y, i, c, r) => ICON[kinds[r % 4]](x + cell / 2, y + cell / 2, fills[Math.floor(r / 4)])),
      { title: 'Picture counters to count and sort', how: CUT })];
  }
  // 30. Jug scale picture cards (0 to 1,000 ml): color in the water
  function jugCards() {
    const w = 92, h = 128, x0 = (210 - 2 * w) / 2;
    return [page(cells(x0, 24, 2, 2, w, h, (x, y) => { const jx = x + 22, jy = y + 18, jw = 42, jh = 92; let b = '';
      b += `<path d="M${jx} ${jy} h${jw} v${jh} q0 4 -4 4 h${-jw + 8} q-4 0 -4 -4 z" fill="#fff" stroke="${C.ink}" stroke-width=".8"/>` +
        `<path d="M${jx + jw} ${jy + 12} q16 0 16 22 q0 22 -16 22" fill="none" stroke="${C.ink}" stroke-width="2.4"/>`;
      for (let ml = 0; ml <= 1000; ml += 50) { const ty = jy + jh - ml / 1000 * (jh - 6), big = ml % 100 === 0;
        b += ln(jx, ty, jx + (big ? 8 : 5), ty, { sw: big ? 0.5 : 0.3 }); if (big) b += tx(jx + 10, ty + 1.3, ml === 1000 ? '1,000 ml' : ml, 3.2, { a: 'start' }); }
      return b + tx(x + w / 2, y + h - 6, 'Color the water up to the line.', 3.6); }), { title: 'Pitcher picture cards (0 to 1,000 ml)', how: CUT })];
  }
  // 31. Balance scale picture cards (no real weighing): a pan balance and a kitchen scale (0 to 1 kg)
  function balanceCards() {
    const w = 92, h = 128, x0 = (210 - 2 * w) / 2;
    return [page(cells(x0, 24, 2, 2, w, h, (x, y, i, c) => { const cx = x + w / 2; let b = '';
      if (c === 0) { b += poly([[cx - 14, y + 104], [cx + 14, y + 104], [cx + 3, y + 96], [cx - 3, y + 96]], { f: '#bbb' }) + rect(cx - 1.5, y + 40, 3, 56, { f: '#bbb' }) +
          ln(cx - 38, y + 40, cx + 38, y + 40, { sw: 1.6 }) + circ(cx, y + 40, 2, { f: C.ink });
        [-1, 1].forEach(sd => { const px = cx + sd * 30; b += ln(px - 13, y + 76, px, y + 40, { sw: 0.4 }) + ln(px + 13, y + 76, px, y + 40, { sw: 0.4 }) +
          `<path d="M${px - 17} ${y + 76} h34 q-4 9 -17 9 q-13 0 -17 -9 z" fill="#e2edf9" stroke="${C.ink}" stroke-width=".6"/>`; });
        b += tx(cx, y + h - 8, 'balance scale', 4.4, { b: 1 }); }
      else { const cy = y + 56, R = 32; b += rect(cx - 38, y + 18, 76, 80, { f: '#f4f4f4', rx: 5, sw: 0.7 }) + circ(cx, cy, R, { f: '#fff', sw: 0.7 });
        for (let g = 0; g <= 1000; g += 50) { const a = -150 + g / 1000 * 300, big = g % 100 === 0, [p, q] = [at(cx, cy, R, a), at(cx, cy, R - (big ? 5 : 3), a)];
          b += ln(p[0], p[1], q[0], q[1], { sw: big ? 0.5 : 0.3 }); if (g % 200 === 0) { const [lx, ly] = at(cx, cy, R - 10, a); b += tx(lx, ly + 1.2, g === 1000 ? '1 kg' : g, 3.2); } }
        b += tx(cx, cy + 14, 'g', 3.4) + circ(cx, cy, 1.4, { f: C.ink }) + tx(cx, y + h - 8, 'kitchen scale: draw the pointer', 4, { b: 1 }); }
      return b; }), { title: 'Scale picture cards', how: CUT })];
  }
  // 32. Blank write-on card (laminate it for a mini whiteboard): 2 per page
  function blankCards() {
    return [page(cells(12, 24, 1, 2, 186, 128, (x, y) => rect(x + 5, y + 5, 176, 118, { rx: 4, sw: 0.8 })),
      { title: 'Write-on cards', how: 'Laminate to use as a mini whiteboard. ' + CUT })];
  }
  // 33. Bead strips: v = "20" (8 strips of 2 tens, 5 red then 5 white) or "100" (a rekenrek of 10 rows of 10)
  function beadStrips(v) {
    const bead = (x, y, k, r) => circ(x, y, r, { f: Math.floor(k / 5) % 2 ? '#fff' : C.red, sw: 0.5 });
    if (v === '100') { const s = 15, x0 = (210 - 10 * s) / 2 - 6; let b = rect(x0 - 6, 30, 10 * s + 24, 10 * s + 10, { sw: 1.2, rx: 3 });
      for (let r = 0; r < 10; r++) { const y = 40 + r * s; b += ln(x0 - 6, y, x0 + 10 * s + 18, y, { sw: 0.6 }); for (let k = 0; k < 10; k++) b += bead(x0 + k * s + s / 2, y, k + (r >= 5 ? 5 : 0), 6.2); }
      return [page(b + tx(105, 210, 'Push beads to the left with a finger or a paper clip.', 4.4), { title: 'Bead frame (rekenrek) to 100' })]; }
    const n = 20, s = 9, w = n * s + 16, x0 = (210 - w) / 2;
    return [page(cells(x0, 24, 1, 8, w, 30, (x, y) => { let b = ln(x + 4, y + 15, x + w - 4, y + 15, { sw: 0.6 });
      for (let k = 0; k < n; k++) b += bead(x + 8 + k * s + s / 2, y + 15, k, 4.2); return b + tx(x + 8, y + 27, 'Slide a paper clip along to mark a number.', 3, { a: 'start', f: '#555' }); }),
      { title: 'Bead strips to 20', how: CUT })];
  }
  // 34. Paper clip strips (non-standard units): 90 paper clips to cut and lay end to end
  function clipCards() {
    const w = 36, h = 14, cols = 5, rows = 18, x0 = (210 - cols * w) / 2;
    const clip = (x, y) => `<path d="M${x + 4} ${y + 5} h22 a3 3 0 0 1 0 6 h-19 a2 2 0 0 1 0 -4 h17" fill="none" stroke="#5a6b7a" stroke-width=".9"/>`;
    return [page(cells(x0, 24, cols, rows, w, h, (x, y) => clip(x + 2, y - 1)), { title: 'Paper clips to measure with', how: CUT })];
  }
  // 35. Sorting mats: v = "2" or "3" boxes, with a label line on each (landscape, no cutting)
  function sortMats(v) {
    const n = v === '3' ? 3 : 2, gap = 6, w = (297 - 24 - gap * (n - 1)) / n; let b = '';
    for (let i = 0; i < n; i++) { const x = 12 + i * (w + gap); b += rect(x, 24, w, 172, { sw: 1, rx: 3 }) + ln(x + 10, 40, x + w - 10, 40, { s: '#999', sw: 0.4 }) + tx(x + 10, 38, 'label:', 4.4, { a: 'start', f: '#777' }); }
    return [page(b, { land: 1, title: `Sorting mat (${n} boxes)` })];
  }
  // 36. Dot cards (1 to 10, two of each) and paper dominoes (with 2 blank ones)
  const DOT5 = { 1: [[0, 0]], 2: [[-1, -1], [1, 1]], 3: [[-1, -1], [0, 0], [1, 1]], 4: [[-1, -1], [1, -1], [-1, 1], [1, 1]], 5: [[-1, -1], [1, -1], [0, 0], [-1, 1], [1, 1]], 6: [[-1, -1], [1, -1], [-1, 0], [1, 0], [-1, 1], [1, 1]] };
  const pips = (cx, cy, n, g, r, f) => (DOT5[n] || []).map(p => circ(cx + p[0] * g, cy + p[1] * g, r, { f, sw: 0 })).join('');
  function dotCards() {
    const w = 46, h = 51, x0 = (210 - 4 * w) / 2;
    const p1 = page(cells(x0, 22, 4, 5, w, h, (x, y, i) => { const n = (i % 10) + 1, cx = x + w / 2, cy = y + h / 2; let b = rect(x + 3, y + 3, w - 6, h - 6, { rx: 3, sw: 0.6, f: '#fff' });
      if (n <= 6) return b + pips(cx, cy, n, 10, 3.6, C.blue);
      for (let k = 0; k < n; k++) b += circ(cx - 16 + (k % 5) * 8, cy + (k < 5 ? -6 : 6), 3, { f: k < 5 ? C.blue : C.red, sw: 0 }); // 7 to 10: 5 blue on top, the rest red below
      return b; }), { title: 'Dot cards 1 to 10', how: CUT });
    const pairs = [[1, 2], [2, 2], [3, 1], [3, 3], [4, 2], [4, 5], [5, 1], [5, 5], [6, 2], [6, 4], [0, 3], [6, 6], [0, 0], [0, 0]], w2 = 88, h2 = 36, x2 = (210 - 2 * w2) / 2;
    const p2 = page(cells(x2, 24, 2, 7, w2, h2, (x, y, i) => { const [a, bq] = pairs[i], mx = x + w2 / 2, cy = y + h2 / 2;
      return rect(x + 4, y + 3, w2 - 8, h2 - 6, { rx: 3, sw: 0.7, f: '#fff' }) + ln(mx, y + 6, mx, y + h2 - 6, { sw: 0.7 }) + pips(x + w2 / 4 + 2, cy, a, 7.5, 2.6, C.ink) + pips(x + 3 * w2 / 4 - 2, cy, bq, 7.5, 2.6, C.ink); }),
      { title: 'Paper dominoes (2 blank ones to fill in)', how: CUT });
    return [p1, p2];
  }
  // 37. Mirror stand-in: half shapes on a fold line. Fold on the blue line, cut out the half shape, open it.
  function foldHalves() {
    const w = 92, h = 128, x0 = (210 - 2 * w) / 2, halves = [
      [[0, -40], [-30, -8], [-20, -8], [-20, 40], [0, 40]], // house
      [[0, -44], [-14, -20], [-7, -20], [-26, 6], [-14, 6], [-34, 34], [-5, 34], [-5, 46], [0, 46]], // tree
      [[0, -30], [-12, -42], [-32, -34], [-34, -8], [-14, 0], [-30, 16], [-22, 38], [-6, 26], [0, 34]], // butterfly
      [[0, -44], [-10, -14], [-40, -12], [-16, 8], [-26, 40], [0, 22]]]; // star
    return [page(cells(x0, 24, 2, 2, w, h, (x, y, i) => { const cx = x + w / 2 + 8, cy = y + h / 2;
      return poly(halves[i].map(p => [cx + p[0], cy + p[1]]), { f: '#e2edf9', sw: 0.9 }) + foldLn(cx, y + 6, cx, y + h - 6) + tx(cx + 4, y + h - 8, 'fold', 3.4, { a: 'start', f: FOLD }); }),
      { title: 'Fold and cut halves', how: 'Fold on the blue line. Cut out the half shape. Open it.' })];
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
    grid_paper:   { name: 'Grid paper (1 cm)', pages: gridPaper, perSheet: 1, unit: 'sheets' },
    // items 16 and up
    pv_counters:  { name: 'Place value counters', pages: pvCounters, perSheet: 108, unit: 'counters', variants: ['whole', 'decimal'] },
    fraction_circles: { name: 'Fraction circles', pages: fractionCircles, perSheet: 1, unit: 'sets' },
    shapes_2d:    { name: '2D shape cards', pages: shapeCards, perSheet: 12, unit: 'shapes' },
    shapes_3d:    { name: '3D shape nets', pages: nets, perSheet: 6, unit: 'shapes', note: '6 nets: cube, rectangular prism, prism, pyramid, cylinder, cone. Print on card.' },
    geoboard:     { name: 'Geoboard dot paper', pages: geoboardDots, perSheet: 6, unit: 'boards' },
    angle_tools:  { name: 'Right-angle checkers / paper protractors', pages: angleTools, perSheet: v => v === 'protractor' ? 2 : 20, unit: 'tools', variants: ['checker', 'protractor'] },
    thermometer:  { name: 'Paper thermometer', pages: thermometer, perSheet: 1, unit: 'thermometers' },
    calendar:     { name: 'Calendar', pages: calendar, perSheet: 1, unit: 'calendars', note: 'a filled 31-day month + a blank month' },
    word_cards:   { name: 'Word cards', pages: wordCards, perSheet: 1, unit: 'sets', variants: ['days-months', 'shapes', 'blank'] },
    dice:         { name: 'Spinners 1 to 6 (instead of dice)', pages: spinners, perSheet: 4, unit: 'spinners' },
    paper_to_fold:{ name: 'Paper strips, squares and circles to fold', pages: paperToFold, perSheet: 7, unit: 'pieces' },
    plates:       { name: 'Group mats (6 plates)', pages: groupMats, perSheet: 6, unit: 'plates' },
    mult_chart:   { name: 'Multiplication chart', pages: multChart, perSheet: 1, unit: 'charts' },
    objects:      { name: 'Picture counters to count and sort', pages: pictureCounters, perSheet: 108, unit: 'objects' },
    containers:   { name: 'Pitcher picture cards', pages: jugCards, perSheet: 4, unit: 'cards' },
    balance:      { name: 'Scale picture cards', pages: balanceCards, perSheet: 2, unit: 'scales', note: '2 balance scales + 2 kitchen scales a page' },
    whiteboard:   { name: 'Write-on cards (laminate)', pages: blankCards, perSheet: 2, unit: 'cards' },
    bead_string:  { name: 'Bead strips / bead frame', pages: beadStrips, perSheet: v => v === '100' ? 1 : 8, unit: 'strings', variants: ['20', '100'] },
    nonstandard_units: { name: 'Paper clips to measure with', pages: clipCards, perSheet: 90, unit: 'clips' },
    bags_boxes:   { name: 'Sorting mat', pages: sortMats, perSheet: 1, unit: 'mats', variants: ['2', '3'] },
    dot_cards:    { name: 'Dot cards and paper dominoes', pages: dotCards, perSheet: 1, unit: 'sets', note: 'dot cards page + dominoes page' },
    mirror:       { name: 'Fold and cut halves (instead of a mirror)', pages: foldHalves, perSheet: 4, unit: 'shapes' }
  };
  // materials-list ids (materials_build.py ITEMS) that print as one of the pages above
  // string, stickers, weights and timer have no stand-in: they stay on the list only
  const MAP = { meter_stick: 'ruler', sign_cards: 'digit_cards', cm_cubes: 'base10_units', straws: 'base10_rods' };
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
    if (id === 'pv_counters') return /tenth|hundredth|thousandth|decimal|\b0\.\d/i.test(t) ? 'decimal' : 'whole';
    if (id === 'angle_tools') return /protractor|degree|°/i.test(t) ? 'protractor' : 'checker';
    if (id === 'word_cards') return /\bdays?\b|month|week|sunday|monday|calendar/i.test(t) ? 'days-months' : /shape/i.test(t) ? 'shapes' : 'blank';
    if (id === 'bead_string') return /\b100\b|\b[3-9]\d\b/.test(t) || g >= 2 ? '100' : '20';
    if (id === 'bags_boxes') return /\b3\b|three/i.test(t) ? '3' : '2';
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
