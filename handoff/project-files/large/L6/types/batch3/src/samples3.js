// L6 batch 3 samples (types 17-24 of CATALOG.md). Same look as batch 1 v2 and batch 2 (base.js).
const { AB, T, C, L, R, svg, pt, INK, BLUE, GREY } = require('./base.js');
const OR = { dot: '#F28C28', dk: '#B45309', lt: '#FDE7CF' }, GR = { dot: '#4CAF50', dk: '#2E7D32', lt: '#DCF1DD' },
  RD = { dot: '#E05252', dk: '#B91C1C', lt: '#FBDADA' }, YE = { dot: '#F2C14E', dk: '#92400E', lt: '#FEF3C7' }, PU = { dk: '#6D28D9', lt: '#EDE4FB' };
const PVC = { 1000: ['#2f6fd1', '1,000', 10], 100: ['#2e7d32', '100', 13], 10: ['#D4A017', '10', 15], 1: ['#d62828', '1', 17] };
const pv = (x, y, v, r = 20) => { const [c, l, f] = PVC[v]; const fs = f * r / 20; return C(x, y, r, c, INK, 1.5) + T(x, y + fs * 0.36, l, fs, 700, '#fff'); };
const S = {};
const b = t => `<b>${t}</b>`, ba = t => `<b class="a">${t}</b>`;
const arrowPath = (d, c = INK, w = 3.5, m = 'aI', extra = '') => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" marker-end="url(#${m})" ${extra}/>`;
const FR = (x, y, n, d, fs = 26, c = INK) => T(x, y - 4, n, fs, 700, c) + L(x - fs * 0.85, y + 4, x + fs * 0.85, y + 4, c, 2.5) + T(x, y + fs + 6, d, fs, 700, c);
const BL = t => `<tspan fill="${BLUE}">${t}</tspan>`;
// base ten pieces (wood look)
const WOOD = '#F6D27A', WDK = '#9A6B12';
const cube = (x, y, s = 16) => R(x, y, s, s, WOOD, WDK, 1.5, 1);
const rod = (x, y, s = 16, vert = true) => { let o = vert ? R(x, y, s, s * 10, WOOD, WDK, 2, 1) : R(x, y, s * 10, s, WOOD, WDK, 2, 1); for (let i = 1; i < 10; i++) o += vert ? L(x, y + i * s, x + s, y + i * s, WDK, 1) : L(x + i * s, y, x + i * s, y + s, WDK, 1); return o; };

/* 18 compare measures: K circle the heavier one (apple, sweet) */
{
  const apple = (x, y, r = 34) => `<path d="M${x},${y - r * 0.75} C${x - r * 1.3},${y - r * 1.25} ${x - r * 1.35},${y + r * 0.95} ${x},${y + r * 0.9} C${x + r * 1.35},${y + r * 0.95} ${x + r * 1.3},${y - r * 1.25} ${x},${y - r * 0.75} z" fill="#E53935" stroke="#7F1D1D" stroke-width="2.5"/>` +
    L(x, y - r * 0.75, x + 4, y - r * 1.15, '#5D4037', 4) + `<ellipse cx="${x + 15}" cy="${y - r * 1.05}" rx="11" ry="5" fill="#43A047" stroke="#1B5E20" stroke-width="1.5" transform="rotate(-25 ${x + 15} ${y - r * 1.05})"/>`;
  const sweet = (x, y) => `<path d="M${x - 20},${y} L${x - 38},${y - 13} L${x - 38},${y + 13} z" fill="#EC4899" stroke="#9D174D" stroke-width="2"/><path d="M${x + 20},${y} L${x + 38},${y - 13} L${x + 38},${y + 13} z" fill="#EC4899" stroke="#9D174D" stroke-width="2"/>` +
    `<ellipse cx="${x}" cy="${y}" rx="22" ry="15" fill="#F472B6" stroke="#9D174D" stroke-width="2"/>`;
  // pan balance. ang > 0: left side down
  function balance(ang, left, right, opt = {}) {
    const cx = 295, cy = 150, Lb = 165, a = ang * Math.PI / 180;
    const lx = cx - Lb * Math.cos(a), ly = cy + Lb * Math.sin(a), rx = cx + Lb * Math.cos(a), ry = cy - Lb * Math.sin(a);
    let s = `<path d="M${cx},${cy} L${cx - 48},${cy + 175} L${cx + 48},${cy + 175} z" fill="#9CA3AF" stroke="${INK}" stroke-width="2.5"/>`;
    s += R(cx - 90, cy + 175, 180, 14, '#6B7280', INK, 2, 4);
    const pan = (x, y) => L(x, y, x - 60, y + 62, '#6B7280', 2) + L(x, y, x + 60, y + 62, '#6B7280', 2) + `<path d="M${x - 72},${y + 62} Q${x},${y + 92} ${x + 72},${y + 62} z" fill="#D1D5DB" stroke="${INK}" stroke-width="2.5"/>`;
    s += pan(lx, ly) + pan(rx, ry);
    s += L(lx, ly, rx, ry, INK, 7) + C(cx, cy, 9, '#374151', INK, 2) + C(lx, ly, 5, INK, INK, 1) + C(rx, ry, 5, INK, INK, 1);
    s += left(lx, ly + 62) + right(rx, ry + 62);
    return { s, lx, ly, rx, ry };
  }
  const steps = [['kn', 'The heavier side of a balance goes down.'],
    ['mk', `Hold the ${b('apple')} in 1 hand and the ${b('sweet')} in the other.`], ['mk', 'Put them on a balance. Which side goes down?'],
    ['se', 'Draw the balance. Mark the side that is down.'],
    ['wr', `The ${b('apple')} side is down.`], ['wr', `The ${ba('apple')} is heavier. Circle the ${ba('apple')}.`]];
  const q = a => `Circle the heavier one. <span class="nw">${a ? `<span style="border:2.5px solid ${BLUE};border-radius:50%;padding:0 7px;color:${BLUE};font-weight:700">apple</span>` : '<b>apple</b>'} &nbsp;<b>sweet</b></span>`;
  function know() {
    const k = balance(14, (x, y) => { let o = ''; for (let i = 0; i < 4; i++) o += R(x - 20, y - 4 - (i + 1) * 36, 40, 36, '#60A5FA', '#1E40AF', 2, 3); return o; },
      (x, y) => R(x - 20, y - 40, 40, 36, '#60A5FA', '#1E40AF', 2, 3));
    let s = k.s;
    s += arrowPath(`M${k.lx - 98},${k.ly - 30} L${k.lx - 98},${k.ly + 60}`, INK, 4, 'aI') + T(k.lx - 98, k.ly - 42, 'down', 21, 700, INK);
    s += T(k.lx, k.ly + 128, 'heavier', 26, 700, '#334155') + T(k.rx, k.ry + 128, 'lighter', 26, 700, '#334155');
    return svg(s);
  }
  function make() {
    const k = balance(13, (x, y) => apple(x, y - 30), (x, y) => sweet(x, y - 14));
    let s = k.s + T(k.lx, k.ly + 126, 'apple', 22, 700, GREY) + T(k.rx, k.ry + 126, 'sweet', 22, 700, GREY);
    return svg(s);
  }
  function see(fin) {
    const cx = 295, cy = 170, Lb = 160, a = 13 * Math.PI / 180;
    const lx = cx - Lb * Math.cos(a), ly = cy + Lb * Math.sin(a), rx = cx + Lb * Math.cos(a), ry = cy - Lb * Math.sin(a);
    let s = `<path d="M${cx},${cy} L${cx - 40},${cy + 120} L${cx + 40},${cy + 120} z" fill="none" stroke="${INK}" stroke-width="3"/>` + L(lx, ly, rx, ry, INK, 4);
    s += R(lx - 50, ly - 72, 100, 66, '#FDECEC', RD.dk, 3, 10) + T(lx, ly - 30, 'apple', 26, 700, RD.dk);
    s += R(rx - 50, ry - 72, 100, 66, '#FCE7F3', '#9D174D', 3, 10) + T(rx, ry - 30, 'sweet', 26, 700, '#9D174D');
    s += arrowPath(`M${lx - 80},${ly - 80} L${lx - 80},${ly + 20}`, BLUE, 4.5, 'aB') + T(lx - 80, ly + 50, 'down', 22, 700, BLUE);
    s += arrowPath(`M${rx + 80},${ry + 10} L${rx + 80},${ry - 80}`, GREY, 4, 'aY') + T(rx + 80, ry + 40, 'up', 22, 700, GREY);
    if (fin) s += T(295, 372, `The ${BL('apple')} is heavier.`, 30, 700, INK);
    return svg(s);
  }
  S.meas = {
    file: '18-compare-measures-K-heavier-apple-or-sweet.png', title: '18 Compare measures, K: circle the heavier one (apple or sweet)', today: 'meas', ans: 'x',
    note: 'K Heavier and lighter, slide 7, I Do 1, step 1 of 3', goal: 'Goal: find the heavier one', q, steps, sub: 'Know it, Make it, See it, Write it',
    frames: [[1, know(), 'Know it, step 1 of 6: what heavier means, with a picture (4 cubes and 1 cube on a balance)'], [3, make(), 'Make it, step 3 of 6: the real apple and sweet on a pan balance'],
      [4, see(false), 'See it, step 4 of 6: its own picture, a drawn balance with an arrow on the side that is down'], [7, see(true), 'Last step: all the steps']]
  };
}

/* 19 tens and ones: G1 fifty-eight as a numeral */
{
  const steps = [['kn', 'A numeral is a number in digits, like 31.'],
    ['mk', `${b('Fifty')}: take 5 tens rods. Count 10, 20, 30, 40, 50.`], ['mk', `${b('Eight')}: take 8 ones cubes.`],
    ['se', `Draw a part-whole model. The parts are ${b(50)} and ${b(8)}.`],
    ['wr', `${b(5)} tens and ${b(8)} ones make ${ba(58)}.`], ['wr', `So ${b('fifty-eight')} = ${ba(58)}.`]];
  const q = a => `Write <b>fifty-eight</b> as a numeral. <span class="nw"><b>fifty-eight</b> = ${AB(a)}</span>`;
  function know() {
    let s = '';
    s += R(50, 130, 230, 90, '#F7F8FA', '#9CA3AF', 2.5, 12) + T(165, 186, 'thirty-one', 34, 700, INK);
    s += arrowPath('M298,175 L362,175', INK, 4, 'aI');
    s += R(380, 130, 160, 90, '#F7F8FA', '#9CA3AF', 2.5, 12) + T(460, 194, '31', 54, 700, INK);
    s += T(165, 262, 'words', 24, 700, GREY) + T(460, 262, 'numeral', 24, 700, GREY);
    return svg(s);
  }
  function make() {
    let s = ''; const y0 = 60, x0 = 70;
    s += R(x0, y0 - 44, 230, 44, '#F3F4F6', INK, 2) + T(x0 + 115, y0 - 13, 'tens', 24, 700, INK) + R(x0, y0, 230, 230, '#fff', INK, 2);
    s += R(x0 + 230, y0 - 44, 220, 44, '#F3F4F6', INK, 2) + T(x0 + 345, y0 - 13, 'ones', 24, 700, INK) + R(x0 + 230, y0, 220, 230, '#fff', INK, 2);
    for (let i = 0; i < 5; i++) s += rod(x0 + 30 + i * 36, y0 + 30, 17);
    for (let i = 0; i < 8; i++) s += cube(x0 + 262 + (i % 4) * 42, y0 + 70 + Math.floor(i / 4) * 46, 30);
    s += T(x0 + 115, y0 + 280, '5 tens', 24, 700, GREY) + T(x0 + 345, y0 + 280, '8 ones', 24, 700, GREY);
    return svg(s);
  }
  function see(fin) {
    let s = ''; const W = [295, 100], P1 = [175, 255], P2 = [415, 255];
    s += L(W[0], W[1], P1[0], P1[1], INK, 3) + L(W[0], W[1], P2[0], P2[1], INK, 3);
    s += C(W[0], W[1], 64, '#E8F0FB', INK, 3.5) + T(W[0], W[1] + 18, fin ? '58' : '?', 52, 700, fin ? BLUE : INK);
    s += C(P1[0], P1[1], 58, YE.lt, INK, 3.5) + T(P1[0], P1[1] + 17, '50', 48, 700, YE.dk);
    s += C(P2[0], P2[1], 58, RD.lt, INK, 3.5) + T(P2[0], P2[1] + 17, '8', 48, 700, RD.dk);
    s += T(P1[0], P1[1] + 90, '5 tens', 21, 700, GREY) + T(P2[0], P2[1] + 90, '8 ones', 21, 700, GREY);
    if (fin) s = s.replace(/<text[^>]*>5 tens<\/text>|<text[^>]*>8 ones<\/text>/g, '') + T(295, 375, `50 + 8 = ${BL('58')}`, 32, 700, INK);
    return svg(s);
  }
  S.tens = {
    file: '19-tens-ones-G1-fifty-eight-as-a-numeral.png', title: '19 Tens and ones, G1: write fifty-eight as a numeral', today: 'tens', ans: '58',
    note: 'G1 Write numbers to 100 in words, slide 9, I Do 3, step 1 of 3', goal: 'Goal: write fifty-eight in digits', q, steps, sub: 'Know it, Make it, See it, Write it',
    frames: [[1, know(), 'Know it, step 1 of 6: what a numeral is, with a picture (thirty-one is 31)'], [3, make(), 'Make it, step 3 of 6: 5 tens rods and 8 ones cubes on a tens and ones mat'],
      [4, see(false), 'See it, step 4 of 6: its own picture, a part-whole model'], [7, see(true), 'Last step: all the steps']]
  };
}

/* 20 fraction, decimal, percent: G4 16 hundredths */
{
  const frq = (n, d) => `<span class="fq">${n}<i></i>${d}</span>`;
  const steps = [['kn', `1 square out of 100 is 1 ${b('hundredth')}.`],
    ['mk', 'Put down a hundred flat. It is 1 whole, 100 small squares.'], ['mk', `Cover the shaded part: ${b(1)} ten rod and ${b(6)} cubes.`],
    ['se', `Draw the square. Mark the ${b(10)} and the ${b(6)}.`],
    ['wr', `${b(16)} out of ${b(100)} squares: ${ba('16/100')}.`], ['wr', `As a decimal: ${ba('0.16')}.`], ['wr', `Out of 100 is a percent: ${ba('16%')}.`]];
  const q = a => a ? `Write the shaded part as a fraction, a decimal and a percentage. <span class="nw"><span class="ab f fr2">${frq(16, 100)}</span> = <span class="ab f">0.16</span> = <span class="ab f">16</span> %</span>`
    : `Write the shaded part as a fraction, a decimal and a percentage. <span class="nw"><span class="ab fr2"></span> = ${AB('')} = ${AB('')} %</span>`;
  const grid = (x0, y0, c, fill, stroke = '#9CA3AF') => { let s = ''; for (let i = 0; i < 10; i++) for (let j = 0; j < 10; j++) s += R(x0 + i * c, y0 + j * c, c, c, fill(i, j), stroke, 1); return s + R(x0, y0, 10 * c, 10 * c, 'none', INK, 3); };
  function know() {
    let s = grid(40, 70, 26, (i, j) => (i === 0 && j === 0) ? '#1E88E5' : '#fff');
    s += arrowPath('M70,40 L50,64', INK, 3, 'aI') + T(76, 46, '1 small square', 22, 700, '#334155', 'start');
    s += FR(400, 160, '1', '100', 30) + T(452, 180, '=', 30, 700, INK) + T(515, 182, '0.01', 30, 700, INK);
    s += T(400, 268, '=', 30, 700, INK) + T(458, 272, '1%', 32, 700, INK);
    s += T(430, 340, '1 out of 100', 22, 400, GREY);
    return svg(s);
  }
  function make() {
    let s = ''; const x0 = 60, y0 = 30, c = 28;
    s += R(x0 - 4, y0 - 4, 10 * c + 8, 10 * c + 8, WOOD, WDK, 2.5, 3) + grid(x0, y0, c, () => WOOD, '#C9A24A').replace(/stroke="#1d2433" stroke-width="3"/, `stroke="${WDK}" stroke-width="2"`);
    // ten rod on column 0, 6 cubes in column 1
    s += `<g transform="translate(5,-5)">` + R(x0, y0, c, 10 * c, '#E9A23B', '#7C4A03', 2.5, 2);
    for (let j = 1; j < 10; j++) s += L(x0, y0 + j * c, x0 + c, y0 + j * c, '#7C4A03', 1.2);
    for (let j = 0; j < 6; j++) s += R(x0 + c, y0 + j * c, c, c, '#E9A23B', '#7C4A03', 2, 2);
    s += '</g>';
    s += T(x0 + 10 * c + 26, y0 + 40, 'flat: 1 whole', 21, 700, '#334155', 'start');
    s += T(x0 + 10 * c + 26, y0 + 130, '1 ten rod', 21, 700, '#7C4A03', 'start');
    s += T(x0 + 10 * c + 26, y0 + 165, '6 cubes', 21, 700, '#7C4A03', 'start');
    s += T(x0 + 10 * c + 26, y0 + 250, '100 small', 19, 400, GREY, 'start') + T(x0 + 10 * c + 26, y0 + 274, 'squares', 19, 400, GREY, 'start');
    return svg(s);
  }
  function see(fin) {
    const x0 = 175, y0 = 50, c = 26;
    let s = grid(x0, y0, c, (i, j) => i === 0 ? '#90CAF9' : (i === 1 && j < 6) ? '#A5D6A7' : '#fff');
    s += `<path d="M${x0 - 10},${y0} h-10 v${10 * c} h10" fill="none" stroke="#1565C0" stroke-width="2.5"/>` + T(x0 - 28, y0 + 5 * c + 10, '10', 28, 700, '#1565C0', 'end');
    s += `<path d="M${x0 + c + 2},${y0 - 8} v-8 h${c - 4} v8" fill="none" stroke="${GR.dk}" stroke-width="2.5"/>` + T(x0 + 1.5 * c, y0 - 22, '6', 26, 700, GR.dk);
    s += fin ? T(295, 342, `${BL('16')} out of 100`, 28, 700, INK) + T(295, 382, `${BL('16/100')} = ${BL('0.16')} = ${BL('16%')}`, 28, 700, INK)
      : T(295, 350, '? out of 100', 26, 700, GREY);
    if (fin) s = s.replace(`viewBox`, 'viewBox');
    return svg(s, fin ? '0 0 590 395' : '0 0 590 390');
  }
  S.fdp = {
    file: '20-fraction-decimal-percent-G4-16-hundredths.png', title: '20 Fractions, decimals and percentages, G4: the shaded part 3 ways (16 of 100)', today: 'fdp', ans: 'x',
    note: 'G4 Equivalent fractions, decimals and percentages, slide 7, I Do 1, step 1 of 2', goal: 'Goal: write the shaded part 3 ways', q, steps, sub: 'Know it, Make it, See it, Write it',
    frames: [[1, know(), 'Know it, step 1 of 7: what a hundredth is, with a picture (1 square of 100)'], [3, make(), 'Make it, step 3 of 7: a hundred flat, 1 ten rod and 6 cubes laid on it'],
      [4, see(false), 'See it, step 4 of 7: its own picture, a hundred square with the 10 and the 6 marked'], [8, see(true), 'Last step: all the steps']]
  };
}

/* 21 compare multi-digit: G2 476 ? 467 */
{
  const steps = [['kn', `${b('&gt;')} means greater than: ${b('9 &gt; 4')}.`],
    ['mk', `Make ${b(476)} and ${b(467)} with place value counters.`], ['mk', `Look at the hundreds: ${b(4)} and ${b(4)}. They are the same.`], ['mk', `Look at the tens: ${b(7)} and ${b(6)}. ${b(7)} tens is more.`],
    ['se', 'Draw 2 charts. Circle the first different column.'],
    ['wr', `${b(476)} is greater than ${b(467)}.`], ['wr', `Write ${ba('&gt;')}. ${b(476)} ${ba('&gt;')} ${b(467)}.`]];
  const q = a => `Write &lt;, &gt; or =. <span class="nw"><b>476</b> ${AB(a)} <b>467</b></span>`;
  function know() {
    let s = ''; const d = 46;
    for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) s += C(90 + c * d, 110 + r * d, 18, OR.dot, OR.dk, 2);
    for (let r = 0; r < 2; r++) for (let c = 0; c < 2; c++) s += C(430 + c * d, 133 + r * d, 18, OR.dot, OR.dk, 2);
    s += T(295, 196, '&gt;', 110, 700, BLUE);
    s += T(136, 290, '9', 40, 700, INK) + T(453, 290, '4', 40, 700, INK);
    s += T(295, 360, '9 is greater than 4', 28, 700, '#334155');
    return svg(s);
  }
  function mat(y, num, cnt, hi) {
    const x0 = 120, cw = 150, hh = 32, H = 116; let s = '';
    ['H', 'T', 'O'].forEach((h, i) => {
      s += R(x0 + i * cw, y, cw, hh, '#F3F4F6', INK, 2) + T(x0 + i * cw + cw / 2, y + 23, h, 19, 700, INK) + R(x0 + i * cw, y + hh, cw, H, (hi && i === 1) ? '#FFF7E0' : '#fff', INK, 2);
      const v = [100, 10, 1][i];
      for (let k = 0; k < cnt[i]; k++) s += pv(x0 + i * cw + 32 + (k % 3) * 43, y + hh + 22 + Math.floor(k / 3) * 36, v, 16);
    });
    s += T(x0 - 18, y + hh + H / 2 + 11, num, 30, 700, INK, 'end');
    return s;
  }
  const make = () => svg(mat(16, '476', [4, 7, 6], true) + mat(200, '467', [4, 6, 7], true) + R(270, 16, 150, 332, 'none', '#C98A00', 3.5, 4) + T(345, 380, 'tens: 7 and 6', 22, 700, YE.dk));
  function see(fin) {
    let s = ''; const x0 = 150, cw = 96, cx = i => x0 + i * cw + cw / 2;
    ['H', 'T', 'O'].forEach((h, i) => {
      s += R(x0 + i * cw, 40, cw, 44, '#F3F4F6', INK, 2) + T(cx(i), 71, h, 24, 700, INK);
      s += R(x0 + i * cw, 84, cw, 80, '#fff', INK, 2) + R(x0 + i * cw, 164, cw, 80, '#fff', INK, 2);
    });
    [4, 7, 6].forEach((v, i) => s += T(cx(i), 142, v, 50, 700, INK));
    [4, 6, 7].forEach((v, i) => s += T(cx(i), 222, v, 50, 700, INK));
    s += `<ellipse cx="${cx(1)}" cy="164" rx="40" ry="88" fill="none" stroke="#C98A00" stroke-width="4"/>`;
    s += T(cx(0), 278, 'same', 20, 700, GREY);
    s += fin ? T(295, 352, `476 ${BL('&gt;')} 467`, 40, 700, INK) : '';
    return svg(s);
  }
  S.cmp = {
    file: '21-compare-multi-digit-G2-476-and-467.png', title: '21 Compare numbers, G2: write <, > or = (476 and 467)', today: 'cmp', ans: '&gt;',
    note: 'G2 Compare numbers to 1,000, slide 10, We Do 2, step 1 of 3', goal: 'Goal: compare 476 and 467', q, steps, sub: 'Know it, Make it, See it, Write it',
    frames: [[1, know(), 'Know it, step 1 of 7: what > means, with a picture (9 > 4)'], [4, make(), 'Make it, step 4 of 7: both numbers in place value counters, the tens compared'],
      [5, see(false), 'See it, step 5 of 7: its own picture, 2 charts lined up, the first different column circled'], [8, see(true), 'Last step: all the steps']]
  };
}

/* 22 place value 3-4 digit: G3 what number is shown (2,064) */
{
  const steps = [['mk', 'Put the place value counters on a mat.'],
    ['mk', `Count the thousands: ${b(2)}. Count the hundreds: ${b(0)}.`], ['mk', `Count the tens: ${b(6)}. Count the ones: ${b(4)}.`],
    ['se', 'Draw a chart. Write a digit in each column.'],
    ['wr', `There are no hundreds. Write ${ba(0)} to hold the place.`], ['wr', `Read it: ${ba('2,064')}. The number is ${ba('2,064')}.`]];
  const q = a => `What number is shown? <span class="nw">The number is ${AB(a)}</span>`;
  const HD = ['Th', 'H', 'T', 'O'], VAL = [1000, 100, 10, 1], CNT = [2, 0, 6, 4];
  function make() {
    let s = ''; const x0 = 25, cw = 135, hh = 40, H = 190, y = 40;
    HD.forEach((h, i) => {
      s += R(x0 + i * cw, y, cw, hh, '#F3F4F6', INK, 2) + T(x0 + i * cw + cw / 2, y + 28, h, 22, 700, INK) + R(x0 + i * cw, y + hh, cw, H, '#fff', INK, 2);
      for (let k = 0; k < CNT[i]; k++) s += pv(x0 + i * cw + 40 + (k % 2) * 54, y + hh + 38 + Math.floor(k / 2) * 54, VAL[i], 23);
      s += T(x0 + i * cw + cw / 2, y + hh + H + 50, CNT[i], 34, 700, GREY);
    });
    s += T(295, 375, 'count each column', 20, 400, GREY);
    return svg(s);
  }
  function see(fin) {
    let s = ''; const x0 = 75, cw = 110, cx = i => x0 + i * cw + cw / 2;
    HD.forEach((h, i) => { s += R(x0 + i * cw, 50, cw, 46, '#F3F4F6', INK, 2) + T(cx(i), 82, h, 24, 700, INK) + R(x0 + i * cw, 96, cw, 100, '#fff', INK, 2); });
    [2, 0, 6, 4].forEach((v, i) => {
      if (i === 1 && !fin) s += R(cx(i) - 28, 114, 56, 66, 'none', '#9CA3AF', 2.5, 6).replace('/>', ' stroke-dasharray="6 5"/>');
      else s += T(cx(i), 168, v, 60, 700, i === 1 ? BLUE : INK);
    });
    if (fin) s += T(295, 270, '2,000 + 0 + 60 + 4', 30, 700, INK) + T(295, 345, `The number is ${BL('2,064')}.`, 32, 700, INK);
    return svg(s);
  }
  S.pv = {
    file: '22-place-value-3-4-digit-G3-what-number-2064.png', title: '22 Place value (3- and 4-digit), G3: what number is shown? (2,064)', today: 'pv', ans: '2,064',
    note: 'G3 Represent numbers to 10,000, slide 8, I Do 2, step 1 of 4', goal: 'Goal: find the number shown', q, steps,
    frames: [[3, make(), 'Make it, step 3 of 6: place value counters on a Th H T O mat, each column counted'],
      [4, see(false), 'See it, step 4 of 6: its own picture, a place value chart with a digit in each column'], [7, see(true), 'Last step: all the steps']]
  };
}

/* 23 divide by 1 digit: G4 78 / 3 (exchange) */
{
  const steps = [['kn', `${b('Exchange')}: swap 1 ten for 10 ones.`],
    ['mk', `Make ${b(78)}. Share the ${b(7)} tens into ${b(3)} rows.`], ['mk', `Exchange the 1 left over ten: now ${b(18)} ones.`], ['mk', `Share the ${b(18)} ones: ${b(6)} in each row.`],
    ['se', `Draw a bar for ${b(78)} in ${b(3)} equal parts.`],
    ['wr', `Divide: ${b('7 ÷ 3 = 2')}. Write 2 above the 7.`], ['wr', `Multiply: ${b('2 × 3 = 6')}. Write 6 under the 7.`],
    ['wr', `Subtract: ${b('7 − 6 = 1')}.`], ['wr', `Bring down the 8. Now we have ${b(18)}.`],
    ['wr', `Divide: ${b('18 ÷ 3 = 6')}. Write 6 above the 8.`], ['wr', `Multiply: ${b('6 × 3 = 18')}.`],
    ['wr', `Subtract: ${b('18 − 18 = 0')}. Nothing to bring down.`], ['wr', `So ${b('78 ÷ 3')} = ${ba(26)}.`],
    ['ck', `Check: count up in ${b(26)}s.`, `Check: count up in ${b(26)}s: 26, 52, ${b(78)}.`]];
  const q = a => `<b>78</b> ÷ <b>3</b>. Use the counters to help. <span class="nw"><b>78</b> ÷ <b>3</b> = ${AB(a)}</span>`;
  function know() {
    let s = '';
    s += pv(130, 170, 10, 42);
    s += arrowPath('M200,170 L272,170', INK, 4, 'aI') + T(236, 146, 'swap', 20, 700, GREY);
    for (let i = 0; i < 10; i++) s += pv(318 + (i % 5) * 50, 145 + Math.floor(i / 5) * 52, 1, 21);
    s += T(130, 262, '1 ten', 26, 700, '#334155') + T(418, 262, '10 ones', 26, 700, '#334155');
    s += T(295, 340, 'same value', 26, 700, GREY);
    return svg(s);
  }
  function make() {
    let s = ''; const ys = [70, 150, 230];
    s += T(150, 30, '3 rows', 22, 700, INK);
    ys.forEach(y => { s += R(40, y - 30, 220, 60, '#F7F7F8', '#C9CED6', 1.5, 30); s += pv(80, y, 10, 22) + pv(130, y, 10, 22); });
    // left over ten exchanged
    s += R(300, 40, 262, 290, '#FFFBEB', '#E9D28A', 2, 14) + T(431, 72, 'left over', 20, 700, YE.dk);
    s += `<g opacity="0.45">` + pv(352, 130, 10, 24) + `</g>` + T(352, 176, '1 ten', 18, 700, GREY);
    s += arrowPath('M386,130 L414,130', INK, 3.5, 'aI');
    for (let i = 0; i < 10; i++) s += pv(436 + (i % 5) * 25, 116 + Math.floor(i / 5) * 28, 1, 11);
    s += T(486, 176, '10 ones', 18, 700, INK);
    s += T(431, 212, '+ 8 ones', 21, 700, INK);
    for (let i = 0; i < 8; i++) s += pv(367 + (i % 4) * 42, 238 + Math.floor(i / 4) * 34, 1, 14);
    s += T(431, 318, 'now 18 ones', 21, 700, RD.dk);
    s += T(150, 330, '2 tens in each row', 20, 400, GREY);
    return svg(s);
  }
  function see(fin) {
    let s = ''; const x0 = 70, w = 450, y = 70, h = 70;
    for (let i = 0; i < 3; i++) s += R(x0 + i * w / 3, y, w / 3, h, GR.lt, INK, 3) + T(x0 + (i + 0.5) * w / 3, y + 47, fin ? '26' : '?', 34, 700, fin ? BLUE : INK);
    s += `<path d="M${x0},${y - 14} v-12 h${w} v12" fill="none" stroke="${INK}" stroke-width="2.5"/>` + T(x0 + w / 2, y - 36, '78', 30, 700, INK);
    // short division layout
    const lx = 230, ly = 270;
    s += T(lx - 30, ly, '3', 44, 700, INK);
    s += `<path d="M${lx - 8},${ly + 14} C${lx + 4},${ly - 10} ${lx + 4},${ly - 30} ${lx - 8},${ly - 50} L${lx + 130},${ly - 50}" fill="none" stroke="${INK}" stroke-width="3.5"/>`;
    s += T(lx + 35, ly, '7', 44, 700, INK) + T(lx + 95, ly, '8', 44, 700, INK);
    if (fin) s += T(lx + 35, ly - 64, '2', 44, 700, BLUE) + T(lx + 95, ly - 64, '6', 44, 700, BLUE) + T(lx + 72, ly - 22, '1', 22, 700, '#C2410C');
    if (fin) s += T(295, 360, `78 ÷ 3 = ${BL('26')}`, 32, 700, INK);
    return svg(s);
  }
  // Write it: D M S B strip (L5 q4 look + family word) above a long division layout, one move per step
  const MOVES = [['D', 'Daddy', 'Divide', '÷'], ['M', 'Mama', 'Multiply', '×'], ['S', 'Sister', 'Subtract', '−'], ['B', 'Brother', 'Bring down', '↓']];
  const LIT = [0, 1, 2, 3, 0, 1, 2, -1]; // lit cell for write steps 1..8 (last: none)
  function strip(on) {
    let s = ''; const w = 134, g = 10, x0 = (590 - (4 * w + 3 * g)) / 2, y = 6, h = 66;
    MOVES.forEach(([l, fam, m, sg], i) => {
      const x = x0 + i * (w + g), lit = i === on;
      s += R(x, y, w, h, lit ? '#DCE9FA' : '#F7F8FA', lit ? BLUE : '#D6DCE4', lit ? 3 : 1.5, 10);
      s += T(x + 22, y + 38, l, 32, 700, lit ? BLUE : '#A3ABB8') + T(x + 22, y + 60, sg, 22, 700, lit ? BLUE : '#A3ABB8');
      s += T(x + 44, y + 28, fam, 17, 700, lit ? INK : '#A3ABB8', 'start');
      s += T(x + 44, y + 51, m, 15, lit ? 700 : 400, lit ? BLUE : '#A3ABB8', 'start');
    });
    return s;
  }
  function write(k) { // k = write step 1..8
    let s = strip(LIT[k - 1]);
    const fs = 38, c1 = 290, c2 = 336, dv = 222, yq = 132, yd = 186, dy = 44, mi = 246;
    const col = (on) => on ? BLUE : INK;
    // divisor and bracket
    s += T(dv, yd, '3', fs, 700, INK);
    s += `<path d="M${dv + 20},${yd + 12} C${dv + 32},${yd - 8} ${dv + 32},${yd - 26} ${dv + 20},${yd - 42} L${c2 + 32},${yd - 42}" fill="none" stroke="${INK}" stroke-width="3.5"/>`;
    // digits being divided: soft box
    if (k === 1) s += R(c1 - 22, yd - 36, 44, 48, 'none', BLUE, 2.5, 8);
    if (k === 5) s += R(c1 - 22, yd + 2 * dy - 36, 90, 48, 'none', BLUE, 2.5, 8);
    s += T(c1, yd, '7', fs, 700, INK) + T(c2, yd, '8', fs, 700, INK);
    // quotient (only once written)
    if (k >= 1) s += T(c1, yq, '2', fs, 700, BLUE);
    if (k >= 5) s += T(c2, yq, '6', fs, 700, BLUE);
    // round 1
    if (k >= 2) s += T(c1, yd + dy, '6', fs, 700, col(k === 2));
    if (k >= 3) s += T(mi, yd + dy, '−', fs, 700, col(k === 3)) + L(c1 - 34, yd + dy + 12, c1 + 22, yd + dy + 12, k === 3 ? BLUE : INK, 3); // minus sign and line come with Subtract
    if (k >= 3) s += T(c1, yd + 2 * dy, '1', fs, 700, col(k === 3));
    if (k === 3 || k === 4) s += T(c1 - 56, yd + 2 * dy - 7, 'the 1 left over ten', 16, 400, GREY, 'end') + arrowPath(`M${c1 - 52},${yd + 2 * dy - 12} L${c1 - 22},${yd + 2 * dy - 12}`, '#9CA3AF', 2, 'aY');
    if (k >= 4) { s += T(c2, yd + 2 * dy, '8', fs, 700, col(k === 4));
      if (k === 4) s += arrowPath(`M${c2},${yd + 10} L${c2},${yd + 2 * dy - 34}`, BLUE, 3, 'aB'); }
    // round 2
    if (k >= 6) s += T(c1, yd + 3 * dy, '1', fs, 700, col(k === 6)) + T(c2, yd + 3 * dy, '8', fs, 700, col(k === 6));
    if (k >= 7) s += T(mi, yd + 3 * dy, '−', fs, 700, col(k === 7)) + L(c1 - 34, yd + 3 * dy + 12, c2 + 22, yd + 3 * dy + 12, k === 7 ? BLUE : INK, 3);
    if (k >= 7) s += T(c2, yd + 4 * dy, '0', fs, 700, col(k === 7));
    if (k === 8) s += T(470, yd + 4 * dy - 4, `78 ÷ 3 = ${BL('26')}`, 26, 700, INK);
    return svg(s);
  }
  function check(n) {
    let s = ''; const ys = [50, 120, 190], sx = 30, cx0 = 330, cw = 230;
    for (let i = 0; i < n; i++) {
      const y = ys[i], last = i === 2;
      s += R(sx - 6, y - 24, 286, 48, '#F7F7F8', '#C9CED6', 1.5, 24);
      s += pv(sx + 22, y, 10, 18) + pv(sx + 62, y, 10, 18);
      for (let k = 0; k < 6; k++) s += pv(sx + 104 + k * 30, y, 1, 13);
      s += R(cx0, y - 22, cw, 44, last ? '#EEF4FC' : '#fff', last ? BLUE : '#C9CED6', last ? 2.5 : 1.5, 6);
      s += last ? T(cx0 + cw / 2, y + 9, `3 × 26 = ${BL('78')}`, 25, 700, INK) : T(cx0 + cw / 2, y + 9, `${i + 1} × 26 = ${26 * (i + 1)}`, 25, 400, INK);
    }
    const nums = [26, 52, `<tspan fill="${BLUE}" font-weight="700">78</tspan>`].slice(0, n);
    if (n) s += T(295, 282, nums.join(', '), 28, 400, INK);
    if (n === 3) s += T(295, 345, `3 rows of 26 make 78. So 78 ÷ 3 = ${BL('26')}.`, 24, 700, INK);
    return svg(s);
  }
  S.div = {
    file: '23-divide-by-1-digit-G4-78div3.png', title: '23 Divide by a 1-digit number, G4: 78 ÷ 3 (share into 3 rows, exchange a ten)', today: 'div', ans: '26',
    note: 'G4 Short division, slide 15, You Do 2, step 1 of 3', goal: 'Goal: find 78 ÷ 3', q, steps, sub: 'Know it, Make it, See it, Write it, Check it',
    check, ckStep: 14, write, wr0: 6, fold: ['kn', 'mk', 'se'], tight: true,
    gif: '23-dmsb-78div3.gif',
    frames: [[1, know(), 'Know it, step 1 of 14: what exchange means, with a picture (1 ten is 10 ones)'], [3, make(), 'Make it, step 3 of 14: 2 tens in each of 3 rows, the left over ten exchanged for 10 ones'],
      [9, write(4), 'Write it, step 9 of 14: the D M S B strip lit on B (Brother, Bring down); the long division builds one move per step'],
      [14, check(3), 'Check it, step 14 of 14: strips of 26 appear one at a time with the 26s chart; shown after the last row'], [15, write(8), 'Last step: all the steps (See it, step 5, keeps its bar picture)']]
  };
}

/* 24 perimeter: G3 regular triangle 5 + 5 + 5 */
{
  const steps = [['kn', `${b('Perimeter')} is the distance all the way around.`], ['kn', `A ${b('regular')} shape has all sides the same length.`],
    ['mk', `Lay a ruler along 1 side. It is ${b('5 cm')}.`], ['mk', `Measure the other 2 sides. Each is ${b('5 cm')} too.`],
    ['se', `Draw the triangle. Write ${b('5 cm')} on each side.`],
    ['wr', `Add the 3 sides: ${b('5 + 5 + 5')} = ${ba(15)}.`], ['wr', `The perimeter is ${ba('15 cm')}.`]];
  const q = a => `Find the perimeter. The triangle is regular. <span class="nw"><b>5</b> + <b>5</b> + <b>5</b> = ${AB(a)} cm</span>`;
  function know() {
    let s = ''; const x0 = 110, y0 = 90, w = 370, h = 200;
    s += R(x0, y0, w, h, '#F1F5F9', '#475569', 3, 2);
    s += `<path d="M${x0 + 30},${y0 - 26} H${x0 + w + 26} V${y0 + h + 26} H${x0 - 26} V${y0 + 10}" fill="none" stroke="${OR.dk}" stroke-width="4" stroke-dasharray="12 8" marker-end="url(#aI)"/>`;
    s += C(x0 + 30, y0 - 26, 8, OR.dot, OR.dk, 2) + T(x0 + 44, y0 - 44, 'start', 20, 700, OR.dk, 'start');
    s += T(x0 + w / 2, y0 + h / 2 + 10, 'all the way around', 26, 700, '#334155');
    return svg(s);
  }
  const P = [[170, 300], [420, 300], [295, 300 - 250 * Math.sqrt(3) / 2]];
  function make() {
    let s = `<path d="M${P[0]} L${P[1]} L${P[2]} z" fill="#DBEAFE" stroke="#1E40AF" stroke-width="3"/>`.replace(/(\d+\.\d+),(\d+\.\d+)/g, '$1,$2');
    // ruler along the bottom side, 0 at the left corner, 50 px per cm
    const rx = 170, ry = 304;
    s += R(rx - 20, ry, 340, 52, '#FDE68A', '#8a6400', 2, 4);
    for (let t = 0; t <= 60; t++) { const x = rx + t * 5; if (x > rx + 315) break; s += L(x, ry, x, ry + (t % 10 === 0 ? 20 : t % 5 === 0 ? 14 : 8), '#8a6400', t % 10 === 0 ? 2 : 1.2); if (t % 10 === 0) s += T(x, ry + 42, t / 10, 17, 700, '#5b4300'); }
    s += T(rx - 4, ry + 74, 'cm', 18, 700, GREY, 'start');
    s += arrowPath(`M${rx + 250},${ry + 110} L${rx + 250},${ry + 64}`, BLUE, 3.5, 'aB').replace(`M${rx + 250},${ry + 110}`, `M${rx + 250},${ry + 96}`);
    return svg(s, '0 0 590 410');
  }
  function see(fin) {
    let s = `<path d="M${P[0][0]},${P[0][1] - 20} L${P[1][0]},${P[1][1] - 20} L${P[2][0]},${P[2][1] - 20} z" fill="#fff" stroke="${OR.dk}" stroke-width="6" stroke-linejoin="round"/>`;
    const mid = (a, c) => [(a[0] + c[0]) / 2, (a[1] + c[1]) / 2 - 20];
    const m0 = mid(P[0], P[1]), m1 = mid(P[1], P[2]), m2 = mid(P[2], P[0]);
    s += T(m0[0], m0[1] + 40, '5 cm', 26, 700, INK) + T(m1[0] + 52, m1[1] + 4, '5 cm', 26, 700, INK, 'start') + T(m2[0] - 52, m2[1] + 4, '5 cm', 26, 700, INK, 'end');
    // equal side marks
    s += L(m0[0], m0[1] - 12, m0[0], m0[1] + 12, INK, 3);
    [[m1, -30], [m2, 30]].forEach(([m, d]) => { const a = d * Math.PI / 180; s += L(m[0] - 13 * Math.cos(a), m[1] - 13 * Math.sin(a), m[0] + 13 * Math.cos(a), m[1] + 13 * Math.sin(a), INK, 3); });
    if (fin) s += T(295, 372, `5 + 5 + 5 = ${BL('15')} cm`, 32, 700, INK);
    return svg(s);
  }
  S.per = {
    file: '24-perimeter-G3-regular-triangle-5cm.png', title: '24 Perimeter, G3: perimeter of a regular triangle (5 + 5 + 5)', today: 'per', ans: '15',
    note: 'G3 Perimeter of regular polygons, slide 7, I Do 1, step 1 of 3', goal: 'Goal: find the perimeter', q, steps, sub: 'Know it, Make it, See it, Write it',
    frames: [[1, know(), 'Know it, step 1 of 7: what perimeter is, with a picture (a path all the way around)'], [3, make(), 'Make it, step 3 of 7: a paper triangle with a ruler along 1 side'],
      [5, see(false), 'See it, step 5 of 7: its own picture, every side traced in one color and labeled'], [8, see(true), 'Last step: all the steps']]
  };
}

/* 25 area: G5 every rectangle with area 12 cm2 */
{
  const steps = [['kn', `${b('Area')} is the number of squares inside a shape.`],
    ['mk', `Take ${b(12)} square tiles. Make ${b(1)} row with all ${b(12)}.`], ['mk', `Make ${b(2)} equal rows with the ${b(12)} tiles.`], ['mk', `Make ${b(3)} equal rows with the ${b(12)} tiles.`],
    ['se', 'Draw each on cm grid paper. Label the rows.'],
    ['wr', `${b(1)} row of ${b(12)}: ${ba('1 × 12')}.`], ['wr', `${b(2)} rows of ${b(6)}: ${ba('2 × 6')}.`], ['wr', `${b(3)} rows of ${b(4)}: ${ba('3 × 4')}. Each is ${b('12 cm²')}.`]];
  const q = a => `Use the factor pairs of <b>12</b>. Write every rectangle with area <b>12</b> cm². <span class="nw"><b>1</b> × ${AB(a ? '12' : '')} &nbsp;<b>2</b> × ${AB(a ? '6' : '')} &nbsp;<b>3</b> × ${AB(a ? '4' : '')}</span>`;
  function know() {
    let s = ''; const c = 60, x0 = 145, y0 = 110;
    for (let r = 0; r < 2; r++) for (let i = 0; i < 5; i++) s += R(x0 + i * c, y0 + r * c, c, c, (r === 0 && i === 0) ? '#BFDBFE' : '#EFF6FF', '#1E40AF', 2);
    s += T(x0 + 2.5 * c, y0 - 22, '10 squares inside', 24, 700, '#334155');
    s += arrowPath(`M${x0 + 5 * c + 84},${y0 - 10} Q${x0 + 5 * c + 30},${y0 - 30} ${x0 + c / 2 + 14},${y0 + 4}`, GREY, 2.5, 'aY').replace(/Q[^ ]+ /, m => m);
    s += T(x0 + c / 2, y0 + c / 2 + 6, '1 cm²', 16, 700, '#1E40AF');
    s += T(295, 320, 'area = 10 cm²', 30, 700, INK);
    return svg(s.replace(/<path d="M[^"]*Q[^"]*"[^>]*\/>/, ''));
  }
  function make() {
    let s = ''; const t = 38;
    const tile = (x, y) => R(x + 1.5, y + 1.5, t - 3, t - 3, '#60A5FA', '#1E40AF', 2, 4);
    for (let i = 0; i < 12; i++) s += tile(68 + i * t, 30);
    for (let r = 0; r < 2; r++) for (let i = 0; i < 6; i++) s += tile(40 + i * t, 150 + r * t);
    for (let r = 0; r < 3; r++) for (let i = 0; i < 4; i++) s += tile(380 + i * t, 150 + r * t);
    s += T(295, 108, '1 row', 22, 700, GREY) + T(154, 260, '2 rows', 22, 700, GREY) + T(456, 298, '3 rows', 22, 700, GREY);
    s += T(295, 360, '12 tiles each time', 20, 400, GREY);
    return svg(s);
  }
  function see(fin) {
    let s = ''; const c = 26, gx = 22, gy = 14, W = 21, H = 11;
    for (let i = 0; i <= W; i++) s += L(gx + i * c, gy, gx + i * c, gy + H * c, '#DCE3EC', 1);
    for (let j = 0; j <= H; j++) s += L(gx, gy + j * c, gx + W * c, gy + j * c, '#DCE3EC', 1);
    const rect = (ci, cj, w, h, fill, st, lab, top) => R(gx + ci * c, gy + cj * c, w * c, h * c, fill, st, 3) +
      T(gx + ci * c - 9, gy + (cj + h / 2) * c + 9, lab, 24, 700, INK, 'end') + T(gx + (ci + w / 2) * c, gy + cj * c - 9, fin ? top : '?', 24, 700, fin ? BLUE : GREY);
    s += rect(4, 2, 12, 1, '#DBEAFE', '#1E40AF', '1', '12');
    s += rect(3, 6, 6, 2, '#DCF1DD', GR.dk, '2', '6');
    s += rect(13, 6, 4, 3, '#FDE7CF', OR.dk, '3', '4');
    if (fin) s += T(295, 340, `${BL('1 × 12')}, ${BL('2 × 6')}, ${BL('3 × 4')}`, 30, 700, INK) + T(295, 378, 'Each is 12 cm².', 24, 700, INK);
    else s += T(295, 350, 'Each square is 1 cm².', 22, 400, GREY);
    return svg(s);
  }
  S.area = {
    file: '25-area-rectangles-G5-every-rectangle-area-12.png', title: '25 Area, G5: every rectangle with area 12 cm² (factor pairs of 12)', today: 'area', ans: 'x',
    note: 'G5 Shapes: same area, slide 9, I Do 3, step 1 of 3', goal: 'Goal: find every rectangle with area 12 cm²', q, steps, sub: 'Know it, Make it, See it, Write it',
    frames: [[1, know(), 'Know it, step 1 of 8: what area is, with a picture (10 squares inside)'], [4, make(), 'Make it, step 4 of 8: 12 square tiles made into 1 row, 2 rows, then 3 rows'],
      [5, see(false), 'See it, step 5 of 8: its own picture, the 3 rectangles on cm grid paper'], [9, see(true), 'Last step: all the steps']]
  };
}
module.exports = S;
