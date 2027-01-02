const { AB, T, C, L, R, svg, pt, INK, BLUE, GREY } = require('./base.js');
const OR = { dot: '#F28C28', dk: '#B45309', lt: '#FDE7CF' }, GR = { dot: '#4CAF50', dk: '#2E7D32', lt: '#DCF1DD' },
  RD = { dot: '#E05252', dk: '#B91C1C', lt: '#FBDADA' }, YE = { dot: '#F2C14E', dk: '#92400E', lt: '#FEF3C7' }, PU = { dk: '#6D28D9' };
const S = {};
const b = t => `<b>${t}</b>`, ba = t => `<b class="a">${t}</b>`;

/* Check it: counter strips of 6 + partial 6s chart, rows shown = n (0..7).
   The running count under the picture grows one number per row; the last number is bold blue only on row 7. */
function check6(n, mode) {
  // mode 'mul': last row product blue; 'div': last row multiplier circled blue
  const p = 40, y0 = 22, d = 32, r = 13, sx = 46, cx0 = 282, cw = 236; let s = '';
  for (let i = 0; i < n; i++) {
    const y = y0 + i * p, last = i === 6;
    s += R(sx - 21, y - 17, 5 * d + 42, 34, '#F7F7F8', '#C9CED6', 1.5, 17);
    for (let c = 0; c < 6; c++) s += C(sx + c * d, y, r, RD.dot, RD.dk, 1.5);
    s += R(cx0, y - 17, cw, 34, last ? '#EEF4FC' : '#fff', last ? BLUE : '#C9CED6', last ? 2.5 : 1.5, 6);
    const k = i + 1, v = 6 * k, ty = y + 8;
    if (!last) s += T(cx0 + cw / 2, ty, `${k} × 6 = ${v}`, 23, 400, INK);
    else if (mode === 'mul') s += T(cx0 + cw / 2, ty, `7 × 6 = <tspan fill="${BLUE}" font-weight="700" font-size="26">42</tspan>`, 23, 700, INK);
    else s += C(cx0 + 60, y, 16, 'none', BLUE, 3) + T(cx0 + 60, ty + 1, '7', 26, 700, BLUE) + T(cx0 + 88, ty, '× 6 = 42', 23, 700, INK, 'start');
  }
  if (n > 0) {
    const nums = []; for (let k = 1; k <= n; k++) nums.push(k === 7 ? `<tspan fill="${BLUE}" font-weight="700" font-size="28">42</tspan>` : `${6 * k}`);
    s += T(295, 330, nums.join(', '), 24, 400, INK);
  }
  if (n === 7) s += mode === 'mul'
    ? T(295, 376, `Both ways give <tspan fill="${BLUE}" font-size="28">42</tspan>.`, 24, 700, INK)
    : T(295, 376, `7 sixes make 42. So 42 ÷ 6 = <tspan fill="${BLUE}" font-size="28">7</tspan>.`, 24, 700, INK);
  return svg(s);
}

/* Check it for 12 x 12. Strips of 12 counters grouped 5 | 5 | 2.
   check12A(n): n of 12 strips + 12s chart rows. check12B(n): n = 0 block of 10 only, 1 adds row 11, 2 adds row 12. */
function strip12(sx, y, d, r, gap, pill) {
  let s = '';
  const w = 11 * d + 2 * gap;
  if (pill) s += R(sx - r - 6, y - r - 4, w + 2 * r + 12, 2 * r + 8, '#F7F7F8', '#C9CED6', 1.5, r + 4);
  for (let c = 0; c < 12; c++) s += C(sx + c * d + (c >= 5 ? gap : 0) + (c >= 10 ? gap : 0), y, r, RD.dot, RD.dk, 1.3);
  return s;
}
function check12A(n) {
  const p = 25, y0 = 18, d = 19, r = 7.5, gap = 9, sx = 24, cx0 = 312, cw = 250; let s = '';
  for (let i = 0; i < n; i++) {
    const y = y0 + i * p, last = i === 11, k = i + 1;
    s += strip12(sx, y, d, r, gap, true);
    s += R(cx0, y - 11, cw, 22, last ? '#EEF4FC' : '#fff', last ? BLUE : '#C9CED6', last ? 2.5 : 1.2, 5);
    s += last ? T(cx0 + cw / 2, y + 6.5, `12 × 12 = <tspan fill="${BLUE}" font-size="20">144</tspan>`, 18, 700, INK)
      : T(cx0 + cw / 2, y + 6.5, `${k} × 12 = ${12 * k}`, 18, 400, INK);
  }
  if (n > 0) {
    const nums = []; for (let k = 1; k <= n; k++) nums.push(k === 12 ? `<tspan fill="${BLUE}" font-weight="700" font-size="21">144</tspan>` : `${12 * k}`);
    s += T(295, 338, nums.join(', '), 18, 400, INK);
  }
  if (n === 12) s += T(295, 378, `Both ways give <tspan fill="${BLUE}" font-size="26">144</tspan>.`, 23, 700, INK);
  return svg(s);
}
function check12B(n) {
  const d = 21, r = 8, gap = 9, sx = 30, cx0 = 330, cw = 236; let s = '';
  // block of 10 strips, small and stacked
  const by0 = 22, bp = 17, rb = 7.5;
  s += R(sx - rb - 8, by0 - rb - 7, 11 * d + 2 * gap + 2 * rb + 16, 9 * bp + 2 * rb + 14, '#F7F7F8', '#9CA3AF', 2, 10);
  for (let i = 0; i < 10; i++) s += strip12(sx, by0 + i * bp, d, rb, gap, false);
  const bt = by0 - rb - 7, bh = 9 * bp + 2 * rb + 14;
  s += R(cx0, bt, cw, bh, '#fff', '#9CA3AF', 2, 8);
  s += T(cx0 + cw / 2, bt + bh / 2 - 2, '10 × 12 = 120', 25, 700, INK);
  s += T(cx0 + cw / 2, bt + bh / 2 + 28, '10 strips of 12', 18, 400, GREY);
  const ys = [234, 278];
  for (let i = 0; i < n; i++) {
    const y = ys[i], last = i === 1;
    s += strip12(sx, y, d, r, gap, true);
    s += R(cx0, y - 17, cw, 34, last ? '#EEF4FC' : '#fff', last ? BLUE : '#C9CED6', last ? 2.5 : 1.5, 6);
    s += last ? T(cx0 + cw / 2, y + 8, `12 × 12 = <tspan fill="${BLUE}" font-size="26">144</tspan>`, 23, 700, INK)
      : T(cx0 + cw / 2, y + 8, '11 × 12 = 132', 23, 400, INK);
  }
  const nums = ['120', '132', `<tspan fill="${BLUE}" font-weight="700" font-size="28">144</tspan>`].slice(0, n + 1);
  s += T(295, 334, nums.join(', '), 24, 400, INK);
  if (n === 2) s += T(295, 378, `Both ways give <tspan fill="${BLUE}" font-size="28">144</tspan>.`, 24, 700, INK);
  return svg(s);
}

/* 01 quick fact 8 x 7 */
{
  const d = 36, r = 13.5, x0 = 105, y0 = 70;
  const cx = c => x0 + c * d + (c >= 5 ? 30 : 0), cy = i => y0 + i * d;
  const xl = (cx(0) + cx(4)) / 2, xr = (cx(5) + cx(6)) / 2, xs = (cx(4) + cx(5)) / 2;
  const arr = () => {
    let s = '';
    for (let i = 0; i < 8; i++) for (let c = 0; c < 7; c++) s += C(cx(c), cy(i), r, c < 5 ? OR.dot : GR.dot, c < 5 ? OR.dk : GR.dk, 1.5);
    s += L(xs, cy(0) - 24, xs, cy(7) + 24, '#6B7280', 3, 'stroke-dasharray="8 6"');
    s += T(xl, 44, '5', 28, 700, OR.dk) + T(xr, 44, '2', 28, 700, GR.dk);
    s += T(50, 200, '8', 30, 700, INK) + T(50, 226, 'rows', 18, 400, GREY);
    return s;
  };
  const see = svg(arr() + T(xl, 368, '8 × 5', 24, 700, OR.dk) + T(xr, 368, '8 × 2', 24, 700, GR.dk));
  const w2 = svg(arr() + T(xl, 368, '8 × 5 = 40', 24, 700, OR.dk) + T(xr, 368, '8 × 2', 24, 700, GR.dk));
  const fin = svg(arr() + T(xl, 368, '40', 26, 700, OR.dk) + T(xr, 368, '16', 26, 700, GR.dk) +
    T(530, 150, '40', 42, 700, OR.dk, 'end') + T(530, 205, '16', 42, 700, GR.dk, 'end') + T(440, 205, '+', 42, 700, INK, 'middle') +
    L(425, 222, 540, 222, INK, 3) + T(530, 276, '56', 46, 700, BLUE, 'end'));
  const steps = [['se', `${b(8)} rows of ${b(7)}. Split after ${b(5)} columns.`], ['wr', `Think ${b('8 × 5 = 40')}.`], ['wr', `${b('8 × 2 = 16')}.`], ['wr', `${b('40 + 16')} = ${ba(56)}. So ${b('8 × 7')} = ${ba(56)}.`]];
  const q = a => `<b>8</b> × <b>7</b> = ${AB(a)}`;
  S.quick = {
    file: '01-quick-fact-G5-8x7.png', title: '01 Quick fact, G5: 8 × 7 (See it + Write it only)', today: 'quick',
    note: 'G5 Division using factors, slide 2, Warm-up 1, step 1 of 3', goal: 'Goal: find 8 × 7', q, steps,
    frames: [[1, see, 'See it, step 1 of 4: the 8 by 7 array split after 5 columns'], [2, w2, 'Write it, step 2 of 4'], [5, fin, 'Last step: all the steps']]
  };
}

/* 02 times-table array 7 x 6 */
{
  const steps = [['mk', `Make ${b(7)} rows of ${b(6)} counters.`], ['mk', `Lay a ruler under row ${b(5)}.`], ['se', `Draw the grid. Split it after row ${b(5)}.`],
    ['wr', `${b('5 × 6 = 30')}.`], ['wr', `${b('2 × 6 = 12')}.`], ['wr', `Add ${b('30 + 12')} = ${ba(42)}. So ${b('7 × 6')} = ${ba(42)}.`],
    ['ck', `Count up in ${b('6')}s.`, `Count up in ${b('6')}s: 6, 12, 18, 24, 30, 36, ${ba(42)}.`]];
  const q = a => `Split <b>7</b> rows of <b>6</b> into <b>5</b> rows and <b>2</b> rows. <span class="nw">Find <b>7</b> × <b>6</b> = ${AB(a)}</span>`;
  function make() {
    const d = 42, r = 16, x0 = 200, y0 = 64; let s = '';
    const yy = i => y0 + i * d + (i >= 5 ? 26 : 0);
    for (let i = 0; i < 7; i++) for (let c = 0; c < 6; c++) s += C(x0 + c * d, yy(i), r, i < 5 ? RD.dot : YE.dot, i < 5 ? RD.dk : YE.dk, 1.5);
    const ry = (yy(4) + yy(5)) / 2 - 8, rx0 = x0 - 30, rw = 5 * d + 60;
    s += R(rx0, ry, rw, 16, '#E9D3A8', '#8a6400', 1.5, 2);
    for (let k = 0; k <= 26; k++) s += L(rx0 + 6 + k * 10, ry, rx0 + 6 + k * 10, ry + (k % 5 ? 5 : 9), '#8a6400', 1.2);
    s += T(rx0 + rw + 12, ry + 14, 'ruler', 20, 400, GREY, 'start');
    s += T(x0 + 2.5 * d, 34, '6', 28, 700, INK);
    s += T(x0 - 36, (yy(0) + yy(4)) / 2 + 9, '5 rows', 24, 700, RD.dk, 'end');
    s += T(x0 - 36, (yy(5) + yy(6)) / 2 + 9, '2 rows', 24, 700, YE.dk, 'end');
    return svg(s);
  }
  function grid(fin) {
    const c = 40, x0 = 150, y0 = 52; let s = '';
    for (let i = 0; i < 7; i++) for (let k = 0; k < 6; k++) s += R(x0 + k * c, y0 + i * c, c, c, i < 5 ? RD.lt : YE.lt, '#9CA3AF', 1.2);
    s += R(x0, y0, 6 * c, 7 * c, 'none', INK, 3);
    s += L(x0 - 12, y0 + 5 * c, x0 + 6 * c + 12, y0 + 5 * c, INK, 5);
    s += T(x0 + 3 * c, y0 - 14, '6', 26, 700, INK);
    const yt = y0 + 2.5 * c + 9, yb = y0 + 6 * c + 9, xr = x0 + 6 * c + 30;
    if (!fin) {
      s += T(xr, yt, '5 rows of 6', 24, 700, RD.dk, 'start') + T(xr, yb, '2 rows of 6', 24, 700, YE.dk, 'start');
    } else {
      s += T(xr, yt, '5 × 6 = 30', 26, 700, RD.dk, 'start') + T(xr, yb, '2 × 6 = 12', 26, 700, YE.dk, 'start');
      s += T(x0 + 3 * c, y0 + 7 * c + 48, `30 + 12 = <tspan fill="${BLUE}" font-size="36">42</tspan>`, 32, 700, INK, 'middle');
    }
    return svg(s);
  }
  S.times = {
    file: '02-times-table-array-G3-7x6.png', title: '02 Times table array, G3: 7 × 6 split into 5 rows and 2 rows', today: 'times',
    note: 'G3 Properties of multiplication, slide 9, I Do 3, step 1 of 4', goal: 'Goal: find 7 × 6', q, steps,
    sub: 'Make it, See it, Write it, Check it', check: check6, ckStep: 7, ckMode: 'mul', gif: '02-check-it-7x6.gif',
    frames: [[2, make(), 'Make it, step 2 of 7: counters with a ruler under row 5'], [3, grid(false), 'See it, step 3 of 7: its own picture, a grid split after row 5'],
      [7, check6(7, 'mul'), 'Check it, step 7 of 7: rows appear one at a time and the count grows; shown after the last row'], [8, grid(true), 'Last step: all the steps']]
  };
}

/* 03 count in 5s (K) */
{
  const steps = [['mk', `Make ${b(3)} cube sticks of ${b(5)}.`], ['mk', `Touch each stick. Count in ${b('5')}s.`], ['se', `Point to ${b('5, 10, 15')} on the track.`],
    ['wr', `Top row of frame 1: ${b(5)}.`], ['wr', `Bottom row: ${b(10)}.`], ['wr', `Next row: ${ba(15)}.`]];
  const q = a => `Count the counters in <b>5</b>s. <span class="nw">${AB(a)} in all</span>`;
  function make() {
    const c = 80, x0 = 95; let s = '';
    for (let k = 0; k < 3; k++) {
      const y = 40 + k * 120;
      for (let i = 0; i < 5; i++) {
        s += R(x0 + i * c + 26, y - 12, 28, 13, RD.dot, RD.dk, 2, 3);
        s += R(x0 + i * c, y, c, c, RD.dot, RD.dk, 2.5, 5);
      }
    }
    return svg(s);
  }
  function track() {
    const w = 34, x0 = 22, y0 = 220, h = 46; let s = '';
    const cxn = n => x0 + (n - 1) * w + w / 2;
    for (let n = 1; n <= 16; n++) {
      const hit = n === 5 || n === 10 || n === 15;
      s += R(x0 + (n - 1) * w, y0, w, h, hit ? RD.lt : '#fff', INK, 1.6);
      s += T(cxn(n), y0 + 31, n, n >= 10 ? 19 : 21, hit ? 700 : 400, hit ? RD.dk : INK);
    }
    const pts = [x0, cxn(5), cxn(10), cxn(15)];
    for (let k = 0; k < 3; k++) {
      const a = pts[k], e = pts[k + 1], m = (a + e) / 2;
      s += `<path d="M${a},${y0 - 3} Q${m},${y0 - 150} ${e},${y0 - 3}" fill="none" stroke="#C98A00" stroke-width="4" marker-end="url(#aG)"/>`;
      s += T(m, y0 - 88, '+5', 26, 700, '#92400E');
    }
    s += T(x0, y0 + h + 30, '0', 18, 400, GREY);
    s += L(x0, y0 - 6, x0, y0 + h + 10, GREY, 1.5);
    return svg(s);
  }
  function frames() {
    const c = 64, x0 = 130; let s = '';
    const fr = (y, n) => { for (let r = 0; r < 2; r++) for (let i = 0; i < 5; i++) { s += R(x0 + i * c, y + r * c, c, c, '#fff', INK, 2.5); if (r * 5 + i < n) s += C(x0 + i * c + c / 2, y + r * c + c / 2, 24, RD.dot, RD.dk, 2); } };
    fr(30, 10); fr(215, 5);
    const xl = x0 + 5 * c + 30;
    s += T(xl, 30 + c / 2 + 11, '5', 32, 700, RD.dk, 'start') + T(xl, 30 + 1.5 * c + 11, '10', 32, 700, RD.dk, 'start') + T(xl, 215 + c / 2 + 12, '15', 36, 700, BLUE, 'start');
    s += T(x0 - 18, 30 + c + 7, 'frame 1', 19, 400, GREY, 'end') + T(x0 - 18, 215 + c + 7, 'frame 2', 19, 400, GREY, 'end');
    return svg(s);
  }
  S.count = {
    file: '03-count-sequence-K-count-in-5s.png', title: '03 Count sequence, K: count 15 counters in 5s', today: 'count',
    note: 'K Count in 5s, slide 8, We Do 1, step 1 of 3', goal: 'Goal: count the counters in 5s', q, steps,
    frames: [[1, make(), 'Make it, step 1 of 6: 3 cube sticks of 5'], [3, track(), 'See it, step 3 of 6: its own picture, a number track the class points to'], [7, frames(), 'Last step: all the steps']]
  };
}

/* 04 octagon vertices (G1) */
{
  const steps = [['mk', 'Copy the octagon with straws.'], ['mk', `Put a counter where ${b(2)} straws meet.`], ['se', `Find where ${b(2)} sides meet.`], ['se', 'Circle it. That is a vertex.'],
    ['wr', 'Circle and count each vertex: 1, 2, 3 ...'], ['wr', `Say “An octagon has ${ba(8)} vertices.”`]];
  const q = a => `Circle each vertex. Count. <span class="nw">An octagon has ${AB(a)} vertices.</span>`;
  const cx = 280, cy = 195, Rr = 150;
  const V = [...Array(8)].map((_, k) => { const a = (22.5 + 45 * k) * Math.PI / 180; return [cx + Rr * Math.cos(a), cy + Rr * Math.sin(a)]; });
  const poly = f => `<polygon points="${V.map(p => p.map(v => v.toFixed(1)).join(',')).join(' ')}" fill="${f}" stroke="${INK}" stroke-width="4" stroke-linejoin="round"/>`;
  function make() {
    let s = '';
    for (let k = 0; k < 8; k++) {
      const [x1, y1] = V[k], [x2, y2] = V[(k + 1) % 8];
      const f = 0.09, sx = x1 + (x2 - x1) * f, sy = y1 + (y2 - y1) * f, ex = x2 - (x2 - x1) * f, ey = y2 - (y2 - y1) * f;
      s += L(sx, sy, ex, ey, '#4A90D9', 13, 'stroke-linecap="round"') + L(sx, sy, ex, ey, '#BFDBFE', 3, 'stroke-linecap="round"');
    }
    for (const [x, y] of V) s += C(x, y, 14, YE.dot, YE.dk, 2.5);
    const [x6, y6] = V[6], [x3, y3] = V[3], [x4, y4] = V[4];
    s += T(x6 + 28, y6 - 4, 'counter', 22, 700, YE.dk, 'start');
    s += T((x3 + x4) / 2 - 22, (y3 + y4) / 2 + 8, 'straw', 22, 700, '#1E5BB8', 'end');
    return svg(s);
  }
  function see() {
    let s = poly('#DCEAF8');
    const [x, y] = V[6], [ax, ay] = V[5], [bx, by] = V[7];
    s += L(ax, ay, x, y, OR.dot, 8, 'stroke-linecap="round"') + L(bx, by, x, y, OR.dot, 8, 'stroke-linecap="round"');
    s += C(x, y, 20, 'none', RD.dk, 4);
    s += T(x + 30, y - 6, 'vertex', 24, 700, RD.dk, 'start');
    s += T(bx + 22, (y + by) / 2 + 20, '2 sides', 22, 700, OR.dk, 'start');
    return svg(s);
  }
  function fin() {
    let s = poly('#DCEAF8');
    [6, 7, 0, 1, 2, 3, 4, 5].forEach((k, i) => {
      const [x, y] = V[k]; s += C(x, y, 18, 'none', RD.dk, 4);
      const ox = cx + (x - cx) * 1.24, oy = cy + (y - cy) * 1.24;
      s += T(ox, oy + 9, i + 1, 26, 700, RD.dk);
    });
    s += T(cx, cy + 14, '8', 44, 700, BLUE);
    return svg(s);
  }
  S.shapes = {
    file: '04-shapes-2d-G1-octagon-vertices.png', title: '04 2D shapes, G1: count the vertices of an octagon', today: 'shapes',
    note: 'G1 Count vertices on 2D shapes, slide 7, I Do 1, step 1 of 4', goal: 'Goal: circle each vertex', q, steps,
    frames: [[2, make(), 'Make it, step 2 of 6: straws for the sides, a counter at each join'], [4, see(), 'See it, step 4 of 6: its own picture, one vertex where 2 sides meet'], [7, fin(), 'Last step: all the steps']]
  };
}

/* 05 fraction two thirds (G2) */
{
  const SH = '#9DCBEA', SHD = '#0E6BA8';
  const steps = [['mk', `Cut a paper circle into ${b(3)} equal parts.`], ['mk', `Color ${b(2)} parts.`], ['se', `Draw a bar in ${b(3)} equal parts. Shade ${b(2)}.`],
    ['wr', `Count all the parts: ${b(3)}. Write ${ba(3)} on the bottom.`], ['wr', `Count the shaded parts: ${b(2)}. Write ${ba(2)} on top.`], ['wr', 'Say “two thirds”.']];
  const fa = (n, d) => `<span class="ab fr2 ${n ? 'f' : ''}">${n ? `<span class="fq">${n}<i></i>${d}</span>` : ''}</span>`;
  const q = a => `Write the fraction that is shaded. ${a ? fa(2, 3) : fa()}`;
  const sector = (cx, cy, R, a1, a2, fill, sw = 4) => { const [x1, y1] = pt(cx, cy, R, a1), [x2, y2] = pt(cx, cy, R, a2); return `<path d="M${cx},${cy} L${x1.toFixed(1)},${y1.toFixed(1)} A${R},${R} 0 0 1 ${x2.toFixed(1)},${y2.toFixed(1)} Z" fill="${fill}" stroke="${INK}" stroke-width="${sw}" stroke-linejoin="round"/>`; };
  function make() {
    let s = ''; const cx = 295, cy = 195, R = 158;
    for (const [a1, a2, sh] of [[0, 120, 1], [120, 240, 1], [240, 360, 0]]) {
      const [dx, dy] = pt(0, 0, 14, (a1 + a2) / 2);
      s += `<g transform="translate(${dx.toFixed(1)},${dy.toFixed(1)})">${sector(cx, cy, R, a1, a2, sh ? SH : '#fff', 3)}</g>`;
    }
    return svg(s);
  }
  function see() {
    const x0 = 80, y0 = 140, W = 430, H = 100, w = W / 3; let s = '';
    for (let i = 0; i < 3; i++) s += R(x0 + i * w, y0, w, H, i < 2 ? SH : '#fff', INK, 4);
    s += `<path d="M${x0},${y0 - 22} v-14 h${W} v14" fill="none" stroke="${INK}" stroke-width="2.5"/>` + T(x0 + W / 2, y0 - 50, '3 equal parts', 24, 700, INK);
    s += `<path d="M${x0},${y0 + H + 22} v14 h${2 * w} v-14" fill="none" stroke="${SHD}" stroke-width="2.5"/>` + T(x0 + w, y0 + H + 68, '2 shaded', 24, 700, SHD);
    return svg(s);
  }
  function fin() {
    const cx = 175, cy = 195, R = 150; let s = '';
    s += sector(cx, cy, R, 0, 120, SH) + sector(cx, cy, R, 120, 240, SH) + sector(cx, cy, R, 240, 360, '#fff');
    s += `<circle cx="${cx}" cy="${cy}" r="${R}" fill="none" stroke="${INK}" stroke-width="5"/>`;
    const fx = 405;
    s += T(fx, 160, '2', 64, 700, BLUE) + L(fx - 40, 186, fx + 40, 186, BLUE, 5) + T(fx, 256, '3', 64, 700, BLUE);
    s += T(fx + 52, 146, 'shaded', 20, 700, SHD, 'start') + T(fx + 52, 168, 'parts', 20, 700, SHD, 'start');
    s += T(fx + 52, 232, 'all the', 20, 700, INK, 'start') + T(fx + 52, 254, 'parts', 20, 700, INK, 'start');
    s += T(fx + 30, 330, 'two thirds', 24, 700, INK);
    return svg(s);
  }
  S.frac = {
    file: '05-fraction-of-shape-G2-two-thirds.png', title: '05 Fraction of a shape, G2: two thirds', today: 'frac',
    note: 'G2 Understand the numerators of non-unit fractions, slide 7, I Do 1, step 1 of 3', goal: 'Goal: write the fraction that is shaded', q, steps,
    frames: [[2, make(), 'Make it, step 2 of 6: a paper circle cut into 3 equal parts, 2 colored'], [3, see(), 'See it, step 3 of 6: its own picture, a bar in 3 equal parts'], [7, fin(), 'Last step: all the steps']]
  };
}

/* 06 add 2,000 to 6,347 (G3) */
{
  const PV = [['Th', '#2f6fd1', '1,000', 10], ['H', '#2e7d32', '100', 13], ['T', '#D4A017', '10', 15], ['O', '#d62828', '1', 17]];
  function mat(cnt, extraTh, opts = {}) {
    const x0 = 30, cw = 132, hh = 40, y0 = 30, H = opts.H || 300, r = 23; let s = '';
    PV.forEach(([h], i) => { s += R(x0 + i * cw, y0, cw, hh, '#F3F4F6', INK, 2) + T(x0 + i * cw + cw / 2, y0 + 28, h, 22, 700, INK) + R(x0 + i * cw, y0 + hh, cw, H, '#fff', INK, 2); });
    const pos = (i, k) => [x0 + i * cw + 38 + (k % 2) * 56, y0 + hh + 34 + Math.floor(k / 2) * 52];
    const ctr = (i, k) => { const [x, y] = pos(i, k); return C(x, y, r, PV[i][1], INK, 1.5) + T(x, y + PV[i][3] * 0.36, PV[i][2], PV[i][3], 700, '#fff'); };
    cnt.forEach((n, i) => { for (let k = 0; k < n; k++) s += ctr(i, k); });
    if (extraTh) {
      for (let k = 0; k < 2; k++) { const x = x0 + 38 + k * 56, y = y0 + hh + 34 + 3 * 52 + 22; s += C(x, y, r, PV[0][1], INK, 1.5) + T(x, y + 3.6, '1,000', 10, 700, '#fff'); }
      s += L(x0 + 10, y0 + hh + 34 + 2 * 52 + 37, x0 + cw - 10, y0 + hh + 34 + 2 * 52 + 37, '#6B7280', 2, 'stroke-dasharray="6 5"');
      s += T(x0 + cw / 2, y0 + hh + 34 + 3 * 52 + 70, '2 more', 20, 700, GR.dk);
    }
    return s;
  }
  const steps = [['mk', `Make ${b('6,347')} with place value counters.`], ['mk', `Add ${b(2)} more thousand counters.`], ['se', `Draw ${b(2)} jumps of ${b('1,000')} from ${b('6,347')}.`],
    ['wr', `Point to the thousands: ${b(6)}.`], ['wr', `Add ${b(2)} thousands: ${b(8)}.`], ['wr', 'The other digits stay the same.'], ['wr', `Read ${ba('8,347')}. So ${b('6,347 + 2,000')} = ${ba('8,347')}.`]];
  const q = a => `This is <b>6,347</b>. Add <b>2</b> thousands. <span class="nw"><b>6,347</b> + <b>2,000</b> = ${AB(a)}</span>`;
  const make = () => svg(mat([6, 3, 4, 7], true));
  function line() {
    const X = v => 50 + (v - 6000) / 3000 * 490, y = 215; let s = '';
    s += L(X(6000) - 18, y, X(9000) + 18, y, INK, 3);
    for (let v = 6000; v <= 9000; v += 100) { const big = v % 1000 === 0; s += L(X(v), y - (big ? 14 : 6), X(v), y + (big ? 14 : 6), INK, big ? 3 : 1.3); if (big) s += T(X(v), y + 42, v.toLocaleString('en-US'), 19, 400, GREY); }
    const P = [6347, 7347, 8347];
    for (let k = 0; k < 2; k++) { const a = X(P[k]), e = X(P[k + 1]), m = (a + e) / 2; s += `<path d="M${a.toFixed(1)},${y - 9} Q${m.toFixed(1)},${y - 150} ${e.toFixed(1)},${y - 9}" fill="none" stroke="${GR.dk}" stroke-width="3.5" marker-end="url(#aI)"/>` + T(m, y - 90, '+1,000', 22, 700, GR.dk); }
    s += C(X(6347), y, 8, OR.dot, OR.dk, 2) + T(X(6347), y + 86, '6,347', 22, 700, OR.dk);
    s += C(X(7347), y, 7, '#fff', INK, 2) + T(X(7347), y + 86, '7,347', 22, 700, INK);
    s += C(X(8347), y, 8, BLUE, INK, 2) + T(X(8347), y + 86, '8,347', 22, 700, INK);
    return svg(s);
  }
  function col() {
    const cx = i => 220 + i * 74; let s = '';
    ['Th', 'H', 'T', 'O'].forEach((h, i) => s += T(cx(i), 52, h, 22, 700, GREY));
    ['6', '3', '4', '7'].forEach((d, i) => s += T(cx(i), 130, d, 58, 700, OR.dk));
    ['2', '0', '0', '0'].forEach((d, i) => s += T(cx(i), 210, d, 58, 700, GR.dk)); s += T(cx(0) - 80, 210, '+', 52, 700, INK);
    s += L(cx(0) - 110, 236, cx(3) + 40, 236, INK, 4);
    ['8', '3', '4', '7'].forEach((d, i) => s += T(cx(i), 310, d, 60, 700, BLUE));
    return svg(s);
  }
  S.place = {
    file: '06-add-sub-one-place-G3-6347-plus-2000.png', title: '06 Add or subtract in one place, G3: 6,347 + 2,000', today: 'place',
    note: 'G3 Add and subtract 1s, 10s, 100s and 1,000s, slide 7, I Do 1, step 1 of 4', goal: 'Goal: find 6,347 + 2,000', q, steps,
    frames: [[2, make(), 'Make it, step 2 of 7: 6,347 in place value counters, 2 more thousands'], [3, line(), 'See it, step 3 of 7: its own picture, 2 jumps of 1,000'], [8, col(), 'Last step: all the steps']]
  };
}

/* 07 rounding 6,143 to the nearest 100 (G4) */
{
  const PV = [['Th', '#2f6fd1', '1,000', 10, 6], ['H', '#2e7d32', '100', 13, 1], ['T', '#D4A017', '10', 15, 4], ['O', '#d62828', '1', 17, 3]];
  function make() {
    const x0 = 30, cw = 132, hh = 40, y0 = 40, H = 230, r = 22; let s = '';
    PV.forEach(([h, c, l, f, n], i) => {
      s += R(x0 + i * cw, y0, cw, hh, '#F3F4F6', INK, 2) + T(x0 + i * cw + cw / 2, y0 + 28, h, 22, 700, INK) + R(x0 + i * cw, y0 + hh, cw, H, '#fff', INK, 2);
      for (let k = 0; k < n; k++) { const x = x0 + i * cw + 38 + (k % 2) * 56, y = y0 + hh + 34 + Math.floor(k / 2) * 52; s += C(x, y, r, c, INK, 1.5) + T(x, y + f * 0.36, l, f, 700, '#fff'); }
      s += T(x0 + i * cw + cw / 2, y0 + hh + H + 46, n, 34, 700, OR.dk);
    });
    return svg(s);
  }
  const X = v => 55 + (v - 6100) / 100 * 470;
  function see() {
    const y = 220; let s = '';
    s += L(X(6100) - 18, y, X(6200) + 18, y, INK, 3);
    for (let v = 6100; v <= 6200; v += 10) s += L(X(v), y - (v % 100 ? 9 : 16), X(v), y + (v % 100 ? 9 : 16), INK, v % 100 ? 1.6 : 3.5);
    s += L(X(6150), y - 60, X(6150), y + 22, '#6B7280', 2.5, 'stroke-dasharray="6 5"') + T(X(6150), y - 70, 'halfway 6,150', 19, 400, GREY);
    s += T(X(6100), y + 50, '6,100', 24, 700, INK) + T(X(6200), y + 50, '6,200', 24, 700, INK);
    s += C(X(6143), y, 9, OR.dot, OR.dk, 2) + T(X(6143), y + 50, '6,143', 24, 700, OR.dk);
    s += `<path d="M${X(6143) - 4},${y + 82} L${X(6100) + 2},${y + 82}" stroke="${INK}" stroke-width="3.5" marker-end="url(#aI)"/>` + T((X(6143) + X(6100)) / 2, y + 116, '43 back', 22, 700, INK);
    s += `<path d="M${X(6143) + 4},${y + 82} L${X(6200) - 2},${y + 82}" stroke="#9CA3AF" stroke-width="3" marker-end="url(#aY)"/>` + T((X(6143) + X(6200)) / 2 + 20, y + 116, '57 on', 22, 400, GREY);
    return svg(s);
  }
  function fin() {
    let s = ''; const dx = { '6': 150, ',': 192, '1': 250, '4': 350, '3': 440 };
    for (const [d, x] of Object.entries(dx)) s += T(x, 115, d, 84, 700, d === '3' ? '#9CA3AF' : INK);
    s += C(dx['1'], 86, 46, 'none', BLUE, 4) + T(dx['1'], 168, 'hundreds', 19, 700, BLUE);
    s += L(dx['4'] - 28, 136, dx['4'] + 28, 136, OR.dot, 6) + T(dx['4'], 168, 'decider', 19, 700, OR.dk);
    s += `<path d="M300,192 L300,240" stroke="${INK}" stroke-width="3.5" marker-end="url(#aI)"/>` + T(322, 226, '4 or less: Rest', 20, 400, GREY, 'start');
    s += T(300, 318, '6,100', 66, 700, BLUE);
    return svg(s);
  }
  function mountain() {
    const x0 = 60, x1 = 530, xc = (x0 + x1) / 2, hw = (x1 - x0) / 2, base = 292, h = 182;
    const cy = x => base - h * (1 - ((x - xc) / hw) ** 2);
    const pts = (a, z) => { let q = []; for (let k = 0; k <= 40; k++) { const x = a + (z - a) * k / 40; q.push(`${x.toFixed(1)},${cy(x).toFixed(1)}`); } return q; };
    let s = '';
    s += `<polygon points="${pts(x0, xc).join(' ')} ${xc},${base}" fill="#E8F0FB"/>`;
    s += `<polygon points="${pts(xc, x1).join(' ')} ${xc},${base}" fill="${OR.lt}"/>`;
    s += `<polyline points="${pts(x0, x1).join(' ')}" fill="none" stroke="${INK}" stroke-width="4" stroke-linejoin="round"/>`;
    s += L(x0 - 14, base, x1 + 14, base, INK, 3);
    s += L(xc, cy(xc) + 4, xc, base, '#6B7280', 2.5, 'stroke-dasharray="6 5"');
    for (let i = 0; i < 10; i++) {
      const x = x0 + hw * 2 * (i + 0.5) / 10, y = cy(x), u = (x - xc) / hw;
      const nx = 2 * h * u / hw, ny = 1, m = Math.hypot(nx, ny), off = 30;
      const tx = x + (nx / m) * off, ty = y - (1 / m) * off;
      const c = i < 5 ? BLUE : OR.dk;
      if (i === 4) s += C(tx, ty, 21, '#fff', OR.dot, 4);
      s += T(tx, ty + 9, i, 26, 700, c);
    }
    const x4 = x0 + hw * 2 * 0.45, u4 = (x4 - xc) / hw, n4 = Math.hypot(2 * h * u4 / hw, 1), t4x = x4 + (2 * h * u4 / hw) / n4 * 30, t4y = cy(x4) - 30 / n4;
    s += T(t4x, t4y - 30, 'decider', 19, 700, OR.dk);
    s += T(14, 26, 'Rounding mountain', 20, 700, GREY, 'start');
    s += T((x0 + xc) / 2, base + 40, '0 to 4: rest', 22, 700, BLUE);
    s += T((xc + x1) / 2, base + 40, '5 to 9: roll over (up)', 22, 700, OR.dk);
    s += T((x0 + xc) / 2, base + 72, 'the 1 stays', 19, 400, GREY);
    return svg(s.replace('url(#aO)', 'url(#aI)'));
  }
  const steps = [['mk', `Make ${b('6,143')} with place value counters.`], ['mk', `Put a counter on ${b('6,143')} on a ${b('6,100')} to ${b('6,200')} strip.`], ['se', `${b('6,143')} is before halfway. It is nearer ${b('6,100')}.`],
    ['se', `The decider ${b(4)} sits on the rest side.`],
    ['wr', `Circle the hundreds digit: ${b(1)}.`], ['wr', `Underline the decider next to it: ${b(4)}.`], ['wr', `${b(4)} is 4 or less: Rest. The ${b(1)} stays.`], ['wr', `Every digit after it turns to 0: ${ba('6,100')}.`]];
  const q = a => `Round <b>6,143</b> to the nearest <b>100</b>. ${AB(a)}`;
  S.round = {
    file: '07-rounding-G4-6143-nearest-100.png', title: '07 Rounding, G4: round 6,143 to the nearest 100 (number line + rounding mountain + digit rule)', today: 'round',
    note: 'G4 Round to the nearest 10, 100 or 1,000, slide 11, We Do 2, step 1 of 5', goal: 'Goal: find 6,143 to the nearest 100', q, steps,
    frames: [[1, make(), 'Make it, step 1 of 8: 6,143 in place value counters'], [4, mountain(), 'See it, step 4 of 8: the rounding mountain, the decider 4 is on the rest side'], [9, fin(), 'Last step: all the steps (number line, mountain, digit rule)']]
  };
}

/* 08 time 10:20 to 10:55 (G2) */
{
  const A = OR.dk, Bc = GR.dk;
  function clock() {
    const cx = 290, cy = 195, Rr = 150; let s = '';
    s += `<circle cx="${cx}" cy="${cy}" r="${Rr}" fill="#fff" stroke="${INK}" stroke-width="7"/>`;
    for (let m = 0; m < 60; m++) { const [x1, y1] = pt(cx, cy, Rr - 6, m * 6), [x2, y2] = pt(cx, cy, Rr - (m % 5 ? 15 : 24), m * 6); s += L(x1, y1, x2, y2, INK, m % 5 ? 1.4 : 3.5); }
    const arc = (m1, m2, rr, col) => { const [x1, y1] = pt(cx, cy, rr, m1 * 6), [x2, y2] = pt(cx, cy, rr, m2 * 6); return `<path d="M${x1.toFixed(1)},${y1.toFixed(1)} A${rr},${rr} 0 0 1 ${x2.toFixed(1)},${y2.toFixed(1)}" fill="none" stroke="${col}" stroke-width="5" marker-end="url(#aG)"/>`; };
    s += arc(20.4, 29.6, Rr + 16, '#C98A00') + arc(30.4, 54.6, Rr + 16, '#C98A00');
    const [sx, sy] = pt(cx, cy, Rr - 30, 120); s += L(cx, cy, sx, sy, '#B8BEC8', 6, 'stroke-linecap="round" stroke-dasharray="9 7"');
    const [lx, ly] = pt(cx, cy, Rr + 40, 120); s += T(lx + 6, ly + 14, '10:20', 22, 700, A, 'start');
    const [hx, hy] = pt(cx, cy, Rr * 0.5, 327.5), [mx, my] = pt(cx, cy, Rr - 28, 330);
    s += L(cx, cy, hx, hy, '#1E5BB8', 12, 'stroke-linecap="round"') + L(cx, cy, mx, my, '#D62828', 7, 'stroke-linecap="round"') + C(cx, cy, 9, INK);
    for (let n = 1; n <= 12; n++) { const [x, y] = pt(cx, cy, Rr - 46, n * 30); s += T(x, y + 11, n, 30, 700, INK).replace('<text ', '<text stroke="#fff" stroke-width="7" paint-order="stroke" '); }
    s += C(cx, cy, 9, INK);
    const [ex, ey] = pt(cx, cy, Rr + 36, 330); s += T(ex - 6, ey - 2, '10:55', 22, 700, Bc, 'end');
    return svg(s);
  }
  const X = m => 60 + (m - 20) / 35 * 470;
  function tl(fin) {
    const y = fin ? 200 : 220; let s = '';
    s += L(X(20) - 18, y, X(55) + 18, y, INK, 3);
    for (let m = 20; m <= 55; m += 5) { s += L(X(m), y - 11, X(m), y + 11, INK, [20, 30, 55].includes(m) ? 3.5 : 1.8); }
    const hop = (a, e, t) => { const m = (X(a) + X(e)) / 2; return `<path d="M${X(a)},${y - 9} Q${m},${y - 130} ${X(e)},${y - 9}" fill="none" stroke="#C98A00" stroke-width="3.5" marker-end="url(#aG)"/>` + (t ? T(m, y - 78, t, 24, 700, '#92400E') : ''); };
    s += hop(20, 30, fin ? '+10' : '') + hop(30, 55, fin ? '+25' : '');
    s += T(X(20), y + 44, '10:20', 22, 700, A) + T(X(30), y + 44, '10:30', 22, 700, INK) + T(X(55), y + 44, '10:55', 22, 700, Bc);
    if (fin) s += T(X(37.5), y + 130, `10 + 25 = <tspan fill="${BLUE}" font-size="38">35</tspan>`, 34, 700, INK);
    return svg(s);
  }
  const steps = [['mk', `Set a clock to ${b('10:20')}.`], ['mk', `Turn the long hand to ${b('10:30')}, then on to ${b('10:55')}.`], ['se', `Draw a time line: ${b('10:20')}, ${b('10:30')}, ${b('10:55')}.`],
    ['wr', `Start at ${b('10:20')}.`], ['wr', `${b('+10')} to ${b('10:30')}.`], ['wr', `${b('+25')} to ${b('10:55')}.`], ['wr', `${b('10 + 25')} = ${ba(35)} minutes.`]];
  const q = a => `The PE lesson starts at <b>10:20</b> a.m. It ends at <b>10:55</b> a.m.<br>Find how long it lasts. <span class="nw">${AB(a)} minutes</span>`;
  S.time = {
    file: '08-time-durations-G2-1020-to-1055.png', title: '08 Time durations, G2: 10:20 to 10:55', today: 'time',
    note: 'G2 Solve problems with time, slide 11, We Do 2, step 1 of 6', goal: 'Goal: find how long it lasts', q, steps,
    frames: [[2, clock(), 'Make it, step 2 of 7: a geared clock turned from 10:20 to 10:30 to 10:55'], [3, tl(false), 'See it, step 3 of 7: its own picture, a time line'], [8, tl(true), 'Last step: all the steps']]
  };
}

/* 09 division fact 42 / 6 */
{
  const steps = [['mk', `Make ${b(42)} counters.`], ['mk', `Put them in rows of ${b(6)}.`], ['se', `Draw the grid. Count the rows.`],
    ['wr', `${b(7)} rows of ${b(6)} make ${b(42)}.`], ['wr', `So ${b('42 ÷ 6')} = ${ba(7)}, because ${b('7 × 6 = 42')}.`],
    ['ck', `Count up in ${b('6')}s to ${b(42)}.<br>How many 6s?`, `Count up in ${b('6')}s to ${b(42)}. ${ba(7)} sixes make 42.`]];
  const q = a => `Share <b>42</b> counters into rows of <b>6</b>. <span class="nw"><b>42</b> ÷ <b>6</b> = ${AB(a)}</span>`;
  function make() {
    const d = 40, r = 15, x0 = 80, y0 = 70; let s = '';
    for (let i = 0; i < 4; i++) for (let c = 0; c < 6; c++) s += C(x0 + c * d, y0 + i * d * 1.15, r, RD.dot, RD.dk, 1.5);
    s += T(x0 + 2.5 * d, 36, '6 in a row', 22, 700, INK);
    // loose pile of 18 left
    const pile = []; const jit = [[0, 3], [0, -3], [0, 2], [0, -4], [0, 0], [0, 4]];
    [4, 4, 4, 3, 3].forEach((m, rr) => { for (let c = 0; c < m; c++) { const [jx, jy] = jit[(rr * 4 + c) % 6]; pile.push([408 + c * 40 + (rr % 2) * 20 + jx, 118 + rr * 40 + jy]); } });
    pile.forEach(([x, y]) => s += C(x, y, r, RD.dot, RD.dk, 1.5));
    s += `<path d="M385,200 L315,200" stroke="${GREY}" stroke-width="3" fill="none" marker-end="url(#aY)"/>`;
    s += T(460, 318, '18 more to put in rows', 20, 400, GREY);
    s += T(x0 + 2.5 * d, 318, '4 rows so far', 20, 400, GREY);
    return svg(s);
  }
  function grid(fin) {
    const c = 40, x0 = 175, y0 = 52; let s = '';
    for (let i = 0; i < 7; i++) for (let k = 0; k < 6; k++) s += R(x0 + k * c, y0 + i * c, c, c, RD.lt, '#9CA3AF', 1.2);
    s += R(x0, y0, 6 * c, 7 * c, 'none', INK, 3);
    s += T(x0 + 3 * c, y0 - 14, '6', 26, 700, INK);
    for (let i = 0; i < 7; i++) s += T(x0 - 22, y0 + i * c + 28, i + 1, 22, 700, GREY, 'end');
    if (!fin) s += T(x0 + 6 * c + 24, y0 + 3.5 * c + 9, '7 rows', 26, 700, RD.dk, 'start');
    else {
      s += T(x0 + 6 * c + 24, y0 + 3.5 * c + 9, '7 rows', 26, 700, RD.dk, 'start');
      s += T(x0 + 3 * c, y0 + 7 * c + 48, `42 ÷ 6 = <tspan fill="${BLUE}" font-size="36">7</tspan>`, 32, 700, INK);
    }
    return svg(s);
  }
  S.div = {
    file: '09-division-fact-G3-42div6.png', title: '09 Division fact, G3: 42 ÷ 6 (share into rows of 6)', today: null,
    note: '', goal: 'Goal: find 42 ÷ 6', q, steps, sub: 'Make it, See it, Write it, Check it',
    check: check6, ckStep: 6, ckMode: 'div', gif: '09-check-it-42div6.gif',
    frames: [[2, make(), 'Make it, step 2 of 6: put the 42 counters in rows of 6'], [3, grid(false), 'See it, step 3 of 6: its own picture, a grid with the rows counted'],
      [6, check6(7, 'div'), 'Check it, step 6 of 6: rows appear one at a time and the count grows; shown after the last row'], [7, grid(true), 'Last step: all the steps']]
  };
}
module.exports = S;
Object.defineProperty(module.exports, '__ck', { value: { check6, check12A, check12B }, enumerable: false });
