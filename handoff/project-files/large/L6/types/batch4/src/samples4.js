// L6 batch 4 samples (types 25-32 of CATALOG.md, sheets 26-33). Same look as batches 1v2, 2, 3 (base.js).
const { AB, T, C, L, R, svg, pt, INK, BLUE, GREY } = require('./base.js');
const OR = { dot: '#F28C28', dk: '#B45309', lt: '#FDE7CF' }, GR = { dot: '#4CAF50', dk: '#2E7D32', lt: '#DCF1DD' },
  RD = { dot: '#E05252', dk: '#B91C1C', lt: '#FBDADA' }, YE = { dot: '#F2C14E', dk: '#92400E', lt: '#FEF3C7' }, PU = { dk: '#6D28D9', lt: '#EDE4FB' };
const S = {};
const b = t => `<b>${t}</b>`, ba = t => `<b class="a">${t}</b>`;
const arrowPath = (d, c = INK, w = 3.5, m = 'aI', extra = '') => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" marker-end="url(#${m})" ${extra}/>`;
const FR = (x, y, n, d, fs = 26, c = INK) => T(x, y - 4, n, fs, 700, c) + L(x - fs * 0.6, y + 4, x + fs * 0.6, y + 4, c, 2.5) + T(x, y + fs + 6, d, fs, 700, c);
const BL = t => `<tspan fill="${BLUE}">${t}</tspan>`;
const frq = (n, d) => `<span class="fq">${n}<i></i>${d}</span>`;
const fqi = (n, d) => `<span class="fq" style="color:${BLUE}">${n}<i></i>${d}</span>`; // given fraction in the problem line
const dash = s => s.replace('/>', ' stroke-dasharray="7 6"/>');
// standard-angle point (0 = right, counterclockwise)
const pa = (cx, cy, r, deg) => [cx + r * Math.cos(deg * Math.PI / 180), cy - r * Math.sin(deg * Math.PI / 180)];

/* house clock (the owner 12 Dec: one clock everywhere, blue hour hand, red minute hand) */
function hclock(cx, cy, Rr, hDeg, mDeg, o = {}) {
  let s = `<circle cx="${cx}" cy="${cy}" r="${Rr}" fill="#fff" stroke="${INK}" stroke-width="${Rr / 21}"/>`;
  for (let m = 0; m < 60; m++) { const [x1, y1] = pt(cx, cy, Rr - Rr * 0.04, m * 6), [x2, y2] = pt(cx, cy, Rr - (m % 5 ? Rr * 0.1 : Rr * 0.16), m * 6); s += L(x1, y1, x2, y2, INK, m % 5 ? 1.4 : 3.5); }
  if (o.shade) s += o.shade;
  for (let n = 1; n <= 12; n++) { const [x, y] = pt(cx, cy, Rr * 0.7, n * 30); s += T(x, y + Rr * 0.075, n, Rr * 0.2, 700, INK).replace('<text ', '<text stroke="#fff" stroke-width="6" paint-order="stroke" '); }
  if (hDeg != null) { const [hx, hy] = pt(cx, cy, Rr * 0.5, hDeg); s += L(cx, cy, hx, hy, '#1E5BB8', Rr * 0.08, 'stroke-linecap="round"'); }
  if (mDeg != null) { const [mx, my] = pt(cx, cy, Rr * 0.8, mDeg); s += L(cx, cy, mx, my, '#D62828', Rr * 0.047, 'stroke-linecap="round"'); }
  return s + C(cx, cy, Rr * 0.06, INK, INK, 1);
}

/* 26 decimal place value: G4 write the number (3.102, empty hundredths column) */
{
  const DPC = { '1': ['#d62828', '1', 0.85], '0.1': ['#EC4899', '0.1', 0.7], '0.01': ['#F59E0B', '0.01', 0.56], '0.001': ['#0D9488', '0.001', 0.46] };
  const dc = (x, y, v, r = 22) => { const [c, l, k] = DPC[v]; return C(x, y, r, c, INK, 1.5) + T(x, y + r * k * 0.36, l, r * k, 700, '#fff'); };
  const HD = ['Ones', 'Tenths', 'Hundredths', 'Thousandths'], VAL = ['1', '0.1', '0.01', '0.001'], CNT = [3, 1, 0, 2];
  const steps = [['kn', `A ${b('thousandth')} is ${b('0.001')}: 1 of 1,000 parts.`],
    ['mk', 'Put the counters on a place value mat.'], ['mk', `Count: ${b(3)} ones, ${b(1)} tenth.`], ['mk', `Count: ${b(0)} hundredths, ${b(2)} thousandths.`],
    ['se', 'Draw a chart. Write a digit in each column.'],
    ['wr', `No hundredths: write ${ba(0)} to hold the place.`], ['wr', `Put the point after the ones: ${ba('3.102')}.`]];
  const q = a => `Write the number. Look at the empty column. <span class="nw">The number is ${AB(a)}</span>`;
  function know() {
    let s = ''; const xs = [80, 223, 366, 509];
    VAL.forEach((v, i) => { s += dc(xs[i], 140, v, 40); });
    for (let i = 0; i < 3; i++) s += arrowPath(`M${xs[i] + 48},140 L${xs[i + 1] - 50},140`, GREY, 3, 'aY') + T((xs[i] + xs[i + 1]) / 2, 120, '÷ 10', 17, 700, GREY);
    ['1 one', '1 tenth', '1 hundredth', '1 thousandth'].forEach((t, i) => s += T(xs[i], 212, t, 19, 700, '#334155'));
    s += R(95, 262, 400, 60, '#F7F8FA', '#9CA3AF', 2, 12) + T(295, 300, '1,000 thousandths make 1 whole', 22, 700, INK);
    return svg(s);
  }
  function make() {
    let s = ''; const x0 = 18, ws = [118, 118, 152, 166], hh = 44, H = 190, y = 40; let x = x0;
    HD.forEach((h, i) => {
      s += R(x, y, ws[i], hh, '#F3F4F6', INK, 2) + T(x + ws[i] / 2, y + 29, h, i > 1 ? 17 : 20, 700, INK) + R(x, y + hh, ws[i], H, '#fff', INK, 2);
      for (let k = 0; k < CNT[i]; k++) s += dc(x + ws[i] / 2, y + hh + 36 + k * 59, VAL[i], 28);
      s += T(x + ws[i] / 2, y + hh + H + 50, CNT[i], 34, 700, GREY);
      x += ws[i];
    });
    s += C(x0 + ws[0], y + hh + H, 7, INK, INK, 1);
    s += T(295, 376, 'count each column', 20, 400, GREY);
    return svg(s);
  }
  function see(fin) {
    let s = ''; const x0 = 40, ws = [116, 116, 146, 160], cx = []; let x = x0;
    HD.forEach((h, i) => { s += R(x, 50, ws[i], 46, '#F3F4F6', INK, 2) + T(x + ws[i] / 2, 80, h, i > 1 ? 17 : 20, 700, INK) + R(x, 96, ws[i], 100, '#fff', INK, 2); cx.push(x + ws[i] / 2); x += ws[i]; });
    CNT.forEach((v, i) => {
      if (i === 2 && !fin) s += dash(R(cx[i] - 28, 114, 56, 66, 'none', '#9CA3AF', 2.5, 6));
      else s += T(cx[i], 168, v, 60, 700, (fin && i === 2) ? BLUE : INK);
    });
    s += C(x0 + ws[0], 178, 8, INK, INK, 1);
    s += T(cx[0], 232, 'point', 18, 400, GREY).replace(`x="${cx[0].toFixed(1)}"`, `x="${(x0 + ws[0]).toFixed(1)}"`);
    if (fin) s += T(295, 300, '3 + 0.1 + 0 + 0.002', 28, 700, INK) + T(295, 358, `The number is ${BL('3.102')}.`, 32, 700, INK);
    else s += T(295, 320, 'hundredths: nothing there', 22, 400, GREY);
    return svg(s);
  }
  S.dpv = {
    file: '26-decimal-place-value-G4-thousandths-3-102.png', title: '26 Decimal place value, G4: write the number (3.102, an empty hundredths column)', today: 'dpv', ans: '3.102',
    note: 'G4 Thousandths on a place value chart, slide 8, I Do 2, step 1 of 2', goal: 'Goal: write the number', q, steps, sub: 'Know it, Make it, See it, Write it',
    frames: [[1, know(), 'Know it, step 1 of 7: what a thousandth is, with a picture (1, 0.1, 0.01, 0.001: each is ÷ 10)'], [4, make(), 'Make it, step 4 of 7: decimal place value counters on an Ones . Tenths Hundredths Thousandths mat'],
      [5, see(false), 'See it, step 5 of 7: its own picture, a chart with the point and a digit in each column'], [8, see(true), 'Last step: all the steps']]
  };
}

/* 27 tell time: G1 draw the hands, quarter to 3 */
{
  const H245 = (2 + 45 / 60) * 30, M45 = 270;
  const steps = [['kn', `${b('Quarter to')}: 15 minutes before the hour.`],
    ['mk', `Set the clock to ${b("3 o'clock")}.`], ['mk', `Turn the long hand back a quarter, to ${b(9)}.`], ['mk', `The short hand moved back: just before ${b(3)}.`],
    ['se', 'Draw the clock face. Draw the 2 hands.'],
    ['wr', `Long red minute hand: point it to ${ba(9)}.`], ['wr', `Short blue hour hand: ${ba('just before 3')}.`], ['wr', `The clock shows ${ba('quarter to 3')}.`]];
  const q = () => `Draw the hands. Show <b>quarter to 3</b>.`;
  function know() {
    const cx = 220, cy = 195, Rr = 150;
    const [x9, y9] = pt(cx, cy, Rr - 8, 270), [x12, y12] = pt(cx, cy, Rr - 8, 0);
    const shade = `<path d="M${cx},${cy} L${x9.toFixed(1)},${y9.toFixed(1)} A${Rr - 8},${Rr - 8} 0 0 1 ${x12.toFixed(1)},${y12.toFixed(1)} z" fill="#FDE7CF" stroke="none"/>`;
    let s = hclock(cx, cy, Rr, null, null, { shade });
    s += `<path d="M${(cx - Rr - 20)},${cy} A${Rr + 20},${Rr + 20} 0 0 1 ${cx},${cy - Rr - 20}" fill="none" stroke="${OR.dk}" stroke-width="4" marker-end="url(#aI)"/>`.replace('url(#aI)', 'url(#aI)');
    s += T(470, 150, 'a quarter', 24, 700, OR.dk) + T(470, 182, 'of the clock', 24, 700, OR.dk);
    s += T(470, 240, '15 minutes', 24, 700, INK) + T(470, 272, 'before the hour', 22, 400, '#334155');
    return svg(s);
  }
  function geared(hDeg, mDeg, turn) {
    const cx = 255, cy = 185, Rr = 140; let s = '';
    s += R(cx - Rr - 26, cy - Rr - 26, 2 * Rr + 52, 2 * Rr + 52, '#FCD34D', '#B45309', 3, 26);
    s += R(cx - 60, cy + Rr + 26, 120, 22, '#F59E0B', '#B45309', 3, 6);
    s += hclock(cx, cy, Rr, hDeg, mDeg);
    s += C(cx + Rr + 8, cy + Rr + 8, 13, '#9CA3AF', INK, 2);
    if (turn) {
      const [x1, y1] = pt(cx, cy, Rr + 38, 352), [x2, y2] = pt(cx, cy, Rr + 38, 276);
      s += `<path d="M${x1.toFixed(1)},${y1.toFixed(1)} A${Rr + 38},${Rr + 38} 0 0 0 ${x2.toFixed(1)},${y2.toFixed(1)}" fill="none" stroke="${BLUE}" stroke-width="4.5" marker-end="url(#aB)"/>`;
      s += T(500, 70, 'turn back', 22, 700, BLUE) + T(500, 98, 'a quarter', 22, 700, BLUE);
      s += T(505, 280, 'geared clock:', 18, 400, GREY) + T(505, 304, 'both hands', 18, 400, GREY) + T(505, 328, 'move together', 18, 400, GREY);
    }
    return svg(s);
  }
  function see(fin) {
    const cx = fin ? 220 : 295, cy = 190, Rr = 160; let s = '';
    s += hclock(cx, cy, Rr, fin ? H245 : null, fin ? M45 : null);
    if (fin) {
      s += T(470, 140, 'minute hand', 21, 700, '#D62828') + T(470, 166, 'on 9', 21, 700, '#D62828');
      s += T(470, 230, 'hour hand', 21, 700, '#1E5BB8') + T(470, 256, 'just before 3', 21, 700, '#1E5BB8');
      s += T(470, 330, BL('quarter to 3'), 24, 700, INK);
    }
    return svg(s);
  }
  S.time = {
    file: '27-tell-time-G1-quarter-to-3.png', title: '27 Tell the time, G1: draw the hands, show quarter to 3', today: 'time', ans: 'x',
    note: 'G1 Tell time to the hour, slide 9, I Do 3, step 1 of 2', goal: 'Goal: show quarter to 3', q, steps, sub: 'Know it, Make it, See it, Write it',
    frames: [[1, know(), 'Know it, step 1 of 8: what quarter to means, with a picture (a quarter of the clock, no hands)'], [3, geared(H245, M45, true), 'Make it, step 3 of 8: a geared clock, the long hand turned back a quarter from 3 o\'clock'],
      [5, see(false), 'See it, step 5 of 8: its own picture, the house clock face, hands still to draw'], [9, see(true), 'Last step: all the steps (house clock: blue hour hand, red minute hand)']]
  };
}

/* 28 money calculation: G1 change from a QR 10 note (cap costs QR 6) */
{
  const NC = { 10: ['#D9F0DA', '#2E7D32'], 5: ['#FDE7CF', '#B45309'], 1: ['#EDE4FB', '#6D28D9'] };
  const note = (x, y, v, w = 96, h = 58, rot = 0) => {
    const [f, c] = NC[v];
    return `<g transform="rotate(${rot} ${x + w / 2} ${y + h / 2})">` + R(x, y, w, h, f, c, 2.5, 6) + R(x + 5, y + 5, w - 10, h - 10, 'none', c, 1, 4) +
      T(x + w / 2, y + h * 0.52, v, h * 0.45, 700, c) + T(x + w / 2, y + h * 0.85, v === 1 ? 'riyal' : 'riyals', h * 0.2, 700, c) + '</g>';
  };
  const tag = (x, y, t) => `<path d="M${x},${y} h70 l18,20 l-18,20 h-70 z" fill="#FEF3C7" stroke="${YE.dk}" stroke-width="2.5"/>` + C(x + 76, y + 20, 4, '#fff', YE.dk, 2) + T(x + 34, y + 28, t, 20, 700, YE.dk);
  const cap = (x, y) => `<path d="M${x - 50},${y} Q${x - 50},${y - 62} ${x},${y - 62} Q${x + 50},${y - 62} ${x + 50},${y} z" fill="#60A5FA" stroke="#1E3A8A" stroke-width="3"/>` +
    `<path d="M${x - 50},${y} L${x + 92},${y} Q${x + 98},${y + 12} ${x + 80},${y + 14} L${x - 50},${y + 8} z" fill="#3B82F6" stroke="#1E3A8A" stroke-width="3"/>` + C(x, y - 62, 6, '#1E3A8A', '#1E3A8A', 1);
  const steps = [['kn', `${b('Change')} is the money you get back.`],
    ['mk', `Rami pays a ${b('QR&nbsp;10')} note. The cap is ${b('QR&nbsp;6')}.`], ['mk', `Count up from ${b(6)} in QR&nbsp;1 notes: 7, 8, 9, 10.`],
    ['se', `Draw a bar: ${b('QR&nbsp;10')} = ${b('QR&nbsp;6')} + change.`],
    ['wr', `From ${b(6)} up to ${b(10)} is ${ba(4)}.`], ['wr', `QR&nbsp;10 − QR&nbsp;6 = QR&nbsp;${ba(4)}. The change is ${ba('QR&nbsp;4')}.`]];
  const q = a => `A cap costs <b>QR 6</b>. Rami pays with a <b>QR 10</b> note. How much change? <span class="nw">QR <b>10</b> − QR <b>6</b> = QR ${AB(a)}</span>`;
  function know() {
    let s = '';
    s += T(105, 46, 'you pay', 22, 700, '#334155') + note(40, 62, 5, 130, 80);
    s += arrowPath('M186,102 L262,102', INK, 3.5, 'aI');
    s += R(278, 52, 150, 100, '#F7F8FA', '#9CA3AF', 2, 12) + T(353, 92, 'it costs', 20, 400, GREY) + T(353, 132, 'QR 3', 34, 700, INK);
    s += `<path d="M353,166 Q353,262 262,266" fill="none" stroke="${OR.dk}" stroke-width="3.5" marker-end="url(#aI)"/>`;
    s += note(36, 236, 1, 100, 62) + note(148, 236, 1, 100, 62);
    s += T(142, 330, 'you get back QR 2', 22, 700, OR.dk);
    s += R(400, 222, 170, 84, '#FEF3C7', '#E9D28A', 2, 12) + T(485, 260, 'change', 30, 700, OR.dk) + T(485, 292, 'money back', 18, 400, GREY);
    return svg(s);
  }
  function make() {
    let s = '';
    s += T(110, 40, 'Rami pays', 20, 700, '#334155') + note(40, 56, 10, 140, 84);
    s += cap(380, 130) + tag(450, 40, 'QR 6');
    s += L(30, 196, 560, 196, '#E5E7EB', 2);
    s += T(30, 228, 'count up from 6', 20, 700, INK, 'start');
    [7, 8, 9, 10].forEach((n, i) => { s += note(40 + i * 130, 250, 1, 106, 62); s += T(93 + i * 130, 346, n, 30, 700, PU.dk); });
    return svg(s);
  }
  function see(fin) {
    let s = ''; const x0 = 45, u = 50, y = 130, h = 74;
    s += R(x0, y, 6 * u, h, '#DBEAFE', INK, 3) + T(x0 + 3 * u, y + 47, 'QR 6', 30, 700, '#1E3A8A');
    s += R(x0 + 6 * u, y, 4 * u, h, fin ? '#EDE4FB' : '#fff', INK, 3) + T(x0 + 8 * u, y + 47, fin ? 'QR 4' : '?', 30, 700, fin ? BLUE : INK);
    s += `<path d="M${x0},${y - 14} v-12 h${10 * u} v12" fill="none" stroke="${INK}" stroke-width="2.5"/>` + T(x0 + 5 * u, y - 38, 'QR 10 (Rami pays)', 26, 700, INK);
    s += `<path d="M${x0 + 6 * u},${y + h + 14} v12 h${4 * u} v-12" fill="none" stroke="${PU.dk}" stroke-width="2.5"/>` + T(x0 + 8 * u, y + h + 56, 'change', 24, 700, PU.dk);
    s += T(x0 + 3 * u, y + h + 56, 'the cap', 22, 400, GREY);
    if (fin) s += T(295, 360, `QR 10 − QR 6 = QR ${BL('4')}`, 32, 700, INK);
    return svg(s);
  }
  S.money = {
    file: '28-money-calculation-G1-change-from-QR-10.png', title: '28 Money: add, subtract, give change, G1: change from a QR 10 note (cap costs QR 6)', today: 'money', ans: '4',
    note: 'G1 Find change, slide 11, We Do 2, step 1 of 7', goal: 'Goal: find the change', q, steps, sub: 'Know it, Make it, See it, Write it',
    frames: [[1, know(), 'Know it, step 1 of 6: what change means, with a picture (pay QR 5 for QR 3, get QR 2 back)'], [3, make(), 'Make it, step 3 of 6: a play QR 10 note, then QR 1 notes counted up from 6 to 10'],
      [4, see(false), 'See it, step 4 of 6: its own picture, a bar model (QR 10 = QR 6 + change)'], [7, see(true), 'Last step: all the steps']]
  };
}

/* 29 coordinates: G5 translate triangle A 4 squares right and 3 squares down */
{
  const A = [[-4, 4], [-4, 1], [-2, 1]], B = A.map(([x, y]) => [x + 4, y - 3]);
  const steps = [['kn', `${b('Translate')}: slide a shape. It does not turn.`],
    ['mk', 'Put a counter on each corner of triangle A.'], ['mk', `Slide each counter ${b(4)} squares right.`], ['mk', `Then slide each counter ${b(3)} squares down.`],
    ['se', 'Draw the new triangle. Join the 3 points.'],
    ['wr', `Right ${b(4)}: add 4 to x. Down ${b(3)}: take 3 from y.`],
    ['wr', `(−4, 4) moves to ${ba('(0, 1)')}.`], ['wr', `(−4, 1) moves to ${ba('(0, −2)')}.`], ['wr', `(−2, 1) moves to ${ba('(2, −2)')}.`]];
  const q = () => `Translate the triangle <b>4</b> squares right and <b>3</b> squares down.`;
  function know() {
    let s = ''; const tri = (x, y, f, st, o = '') => `<path d="M${x},${y} L${x},${y + 120} L${x + 80},${y + 120} z" fill="${f}" stroke="${st}" stroke-width="3.5" ${o}/>`;
    s += tri(80, 90, '#BFDBFE', '#1E40AF') + tri(330, 90, '#BFDBFE', '#1E40AF');
    s += arrowPath('M190,170 L310,170', OR.dk, 4.5, 'aI', 'stroke-dasharray="10 7"') + T(250, 150, 'slide', 24, 700, OR.dk);
    s += T(110, 250, 'before', 22, 700, GREY) + T(360, 250, 'after', 22, 700, GREY);
    s += T(295, 320, 'same shape, same size, same way up', 22, 700, '#334155');
    return svg(s);
  }
  // counters on a big paper grid (no axis numbers needed to slide)
  function make() {
    let s = ''; const c = 34, gx = 295 - 5 * c, gy = 195 - 5 * c, X = x => gx + (x + 5) * c, Y = y => gy + (5 - y) * c;
    s += R(gx - 12, gy - 12, 10 * c + 24, 10 * c + 24, '#FFFBEB', '#E9D28A', 2, 10);
    for (let i = 0; i <= 10; i++) s += L(gx + i * c, gy, gx + i * c, gy + 10 * c, '#CBD5E1', 1.2) + L(gx, gy + i * c, gx + 10 * c, gy + i * c, '#CBD5E1', 1.2);
    s += L(X(0), gy, X(0), gy + 10 * c, '#64748B', 2.5) + L(gx, Y(0), gx + 10 * c, Y(0), '#64748B', 2.5);
    s += `<path d="M${A.map(([x, y]) => X(x) + ',' + Y(y)).join(' L')} z" fill="#DBEAFE" stroke="#1E40AF" stroke-width="2.5" opacity="0.8"/>` + T(X(-3.6), Y(2) + 8, 'A', 22, 700, '#1E40AF');
    const CC = [['#E05252', '#B91C1C', 0], ['#F28C28', '#B45309', -9], ['#8B5CF6', '#5B21B6', 9]];
    A.forEach(([x, y], i) => { const [f, st, dy] = CC[i]; s += `<g opacity="0.35">` + C(X(x), Y(y), 12, f, st, 2) + `</g>`; s += arrowPath(`M${X(x) + 14},${Y(y) + dy} L${X(x + 4) - 17},${Y(y) + dy}`, st, 3, 'aI'); });
    A.forEach(([x, y], i) => { const [f, st] = CC[i]; s += C(X(x + 4), Y(y), 13, f, st, 2.5); });
    s += T(X(-2), Y(4) - 14, '4 right', 18, 700, INK);
    s += T(gx + 10 * c + 6, Y(-0.4), '', 1);
    return svg(s);
  }
  function grid(fin) {
    let s = ''; const c = 32, gx = 120, gy = 22, X = x => gx + (x + 5) * c, Y = y => gy + (5 - y) * c;
    for (let i = 0; i <= 10; i++) s += L(gx + i * c, gy, gx + i * c, gy + 10 * c, '#DCE3EC', 1.2) + L(gx, gy + i * c, gx + 10 * c, gy + i * c, '#DCE3EC', 1.2);
    s += arrowPath(`M${gx - 6},${Y(0)} L${gx + 10 * c + 18},${Y(0)}`, INK, 2.5, 'aI') + arrowPath(`M${X(0)},${gy + 10 * c + 6} L${X(0)},${gy - 14}`, INK, 2.5, 'aI');
    s += T(gx + 10 * c + 26, Y(0) + 7, 'x', 20, 700, BLUE) + T(X(0) + 14, gy - 2, 'y', 20, 700, '#B91C1C', 'start');
    let lab = ''; const halo = t => t.replace('<text ', '<text stroke="#fff" stroke-width="4" paint-order="stroke" ');
    for (let n = -5; n <= 5; n++) if (n) { lab += halo(T(X(n), Y(0) + 20, n < 0 ? '−' + (-n) : n, 13, 700, BLUE)) + halo(T(X(0) - 6, Y(n) + 5, n < 0 ? '−' + (-n) : n, 13, 700, '#B91C1C', 'end')); }
    s += `<path d="M${A.map(([x, y]) => X(x) + ',' + Y(y)).join(' L')} z" fill="#BFDBFE" stroke="#1E40AF" stroke-width="3"/>` + T(X(-3.55), Y(2) + 8, 'A', 20, 700, '#1E40AF');
    s += `<path d="M${X(-4)},${Y(4)} H${X(0)} V${Y(1) - 8}" fill="none" stroke="${OR.dk}" stroke-width="3" stroke-dasharray="7 5" marker-end="url(#aI)"/>` + T(X(-2), Y(4) - 8, '4 right', 15, 700, OR.dk) + T(X(0) + 8, Y(2.6), '3 down', 15, 700, OR.dk, 'start');
    s += `<path d="M${B.map(([x, y]) => X(x) + ',' + Y(y)).join(' L')} z" fill="${fin ? '#C8E6C9' : '#E8F5E9'}" stroke="${GR.dk}" stroke-width="3.5"/>`;
    s += lab;
    B.forEach(([x, y]) => s += C(X(x), Y(y), 6, GR.dk, GR.dk, 1));
    if (fin) {
      s += T(X(0) + 10, Y(1) - 6, '(0, 1)', 17, 700, BLUE, 'start') + T(X(0) - 30, Y(-2) + 26, '(0, −2)', 17, 700, BLUE, 'end') + T(X(2) + 8, Y(-2) + 22, '(2, −2)', 17, 700, BLUE, 'start');
    }
    return svg(s);
  }
  S.coord = {
    file: '29-coordinates-G5-translate-triangle-4-right-3-down.png', title: '29 Coordinates, G5: translate triangle A 4 squares right and 3 squares down', today: 'coord', ans: 'x',
    note: 'G5 Translations, slide 8, I Do 2, step 1 of 4 (the triangle is missing from today\'s Steps picture)', goal: 'Goal: translate the triangle', q, steps, sub: 'Know it, Make it, See it, Write it',
    tight: true,
    frames: [[1, know(), 'Know it, step 1 of 9: what translate means, with a picture (a shape slid, not turned)'], [3, make(), 'Make it, step 3 of 9: counters on a paper grid, each corner counter slid 4 squares right (down comes next)'],
      [5, grid(false), 'See it, step 5 of 9: its own picture, the coordinate grid with each move drawn and the new triangle'], [10, grid(true), 'Last step: all the steps']]
  };
}

/* 30 add fractions: G4 1/4 + 3/8 (swap for a common size first) */
{
  const steps = [['kn', `${b('Denominator')}: the number of equal parts.`],
    ['mk', `Take a ${b('1/4')} strip and three ${b('1/8')} strips.`], ['mk', `Not the same size. Swap ${b('1/4')} for ${b('2/8')}.`], ['mk', `Now all are eighths: ${b('2 + 3')} = ${b(5)} eighths.`],
    ['se', 'Draw a bar in 8 parts. Shade 2, then 3 more.'],
    ['wr', `${b('1/4')} = ${ba('2/8')}.`], ['wr', `${b('2/8 + 3/8')} = ${ba('5/8')}. The 8 stays the same.`], ['wr', `So ${b('1/4 + 3/8')} = ${ba('5/8')}.`]];
  const q = a => `<span class="nw">Find ${fqi(1, 4)} + ${fqi(3, 8)} = ${a ? `<span class="ab f fr2">${frq(5, 8)}</span>` : '<span class="ab fr2"></span>'}</span>`;
  const strip = (x, y, w, h, f, st, lab, fs = 20) => R(x, y, w, h, f, st, 2.5, 4) + (lab ? FR(x + w / 2, y + h / 2 - 4, lab[0], lab[1], fs, st) : '');
  function know() {
    let s = ''; const x0 = 70, w = 450, y = 90, h = 70;
    for (let i = 0; i < 5; i++) s += R(x0 + i * w / 5, y, w / 5, h, i === 0 ? '#FDE7CF' : '#fff', INK, 2.5);
    s += `<path d="M${x0},${y - 12} v-10 h${w} v10" fill="none" stroke="${INK}" stroke-width="2.5"/>` + T(x0 + w / 2, y - 32, '1 whole', 22, 700, INK);
    s += T(x0 + w / 2, y + h + 34, '5 equal parts', 22, 700, '#334155');
    s += FR(200, 268, '1', '5', 36) + arrowPath('M300,306 L232,306', GREY, 3, 'aY') + T(310, 313, 'denominator: 5 parts', 22, 700, '#334155', 'start');
    return svg(s);
  }
  function make() {
    let s = ''; const W = 480, x0 = 55, u = W / 8, h = 56;
    s += strip(x0, 22, W, h, '#E5E7EB', '#6B7280', ['1', '']).replace(/<text[^>]*>[^<]*<\/text><line[^>]*\/><text[^>]*><\/text>/, '') + T(x0 + W / 2, 58, '1 whole', 22, 700, '#374151');
    s += T(x0 - 10, 132, 'was', 16, 400, GREY, 'end');
    s += `<g opacity="0.45">` + strip(x0, 98, 2 * u, h, '#FCD34D', '#92400E', ['1', '4'], 18) + `</g>`;
    s += arrowPath(`M${x0 + u},${98 + h + 4} L${x0 + u},${98 + h + 26}`, BLUE, 3, 'aB') + T(x0 + 2 * u + 14, 98 + h + 22, 'swap', 18, 700, BLUE, 'start');
    for (let i = 0; i < 2; i++) s += strip(x0 + i * u, 190, u, h, '#FCD34D', '#92400E', ['1', '8'], 18);
    for (let i = 0; i < 3; i++) s += strip(x0 + (2 + i) * u, 190, u, h, '#86EFAC', '#166534', ['1', '8'], 18);
    s += `<path d="M${x0},${190 + h + 12} v10 h${5 * u} v-10" fill="none" stroke="${INK}" stroke-width="2.5"/>` + T(x0 + 2.5 * u, 190 + h + 48, '5 eighths', 24, 700, INK);
    s += T(x0 + u, 360, '1/4 = 2 eighths', 18, 700, '#92400E') + T(x0 + 3.5 * u, 360, '+ 3 eighths', 18, 700, '#166534');
    return svg(s);
  }
  function see(fin) {
    let s = ''; const x0 = 55, W = 480, u = W / 8, y = 90, h = 80;
    for (let i = 0; i < 8; i++) s += R(x0 + i * u, y, u, h, i < 2 ? '#FCD34D' : i < 5 ? '#86EFAC' : '#fff', INK, 2.5);
    s += `<path d="M${x0},${y - 12} v-10 h${2 * u} v10" fill="none" stroke="#92400E" stroke-width="2.5"/>` + T(x0 + u, y - 32, '1/4 = 2/8', 20, 700, '#92400E');
    s += `<path d="M${x0 + 2 * u},${y - 12} v-10 h${3 * u} v10" fill="none" stroke="#166534" stroke-width="2.5"/>` + T(x0 + 3.5 * u, y - 32, '3/8', 20, 700, '#166534');
    for (let i = 0; i < 8; i++) s += T(x0 + (i + 0.5) * u, y + h + 30, i + 1, 18, 700, GREY);
    if (fin) s += T(295, 300, '2/8 + 3/8', 30, 700, INK) + T(295, 352, `1/4 + 3/8 = ${BL('5/8')}`, 34, 700, INK);
    else s += T(295, 320, 'count the shaded eighths', 22, 400, GREY);
    return svg(s);
  }
  S.frac = {
    file: '30-add-sub-fractions-G4-one-fourth-plus-three-eighths.png', title: '30 Add and subtract fractions, G4: find 1/4 + 3/8 (swap for eighths first)', today: 'frac', ans: 'x',
    note: 'G4 Add fractions within 1, slide 11, We Do 1, step 1 of 3', goal: 'Goal: find 1/4 + 3/8', q, steps, sub: 'Know it, Make it, See it, Write it',
    frames: [[1, know(), 'Know it, step 1 of 8: what a denominator is, with a picture (1 whole in 5 equal parts)'], [4, make(), 'Make it, step 4 of 8: fraction strips, the 1/4 strip swapped for 2 eighth strips, then 3 more eighths'],
      [5, see(false), 'See it, step 5 of 8: its own picture, a bar in 8 equal parts, 2 then 3 shaded'], [9, see(true), 'Last step: all the steps']]
  };
}

/* 31 read scales: G2 write the mass (2 kg 100 g) */
{
  const MASS = 2.1; // kg, dial 0-4 kg, 10 marks per kg (100 g each), as in the lesson picture
  function dial(cx, cy, Rr, needle = true) {
    let s = C(cx, cy, Rr + 10, '#E5E7EB', INK, 3) + C(cx, cy, Rr, '#fff', '#9CA3AF', 2);
    for (let k = 0; k < 40; k++) { const big = k % 10 === 0; const [x1, y1] = pt(cx, cy, Rr - 2, k * 9), [x2, y2] = pt(cx, cy, Rr - (big ? Rr * 0.17 : Rr * 0.09), k * 9); s += L(x1, y1, x2, y2, INK, big ? 3.5 : 1.6); }
    s += T(cx, cy - Rr * 0.3, 'kg', Rr * 0.14, 700, GREY);
    if (needle) { const [nx, ny] = pt(cx, cy, Rr * 0.86, MASS * 90); s += L(cx, cy, nx, ny, '#D62828', Rr * 0.035, 'stroke-linecap="round"'); }
    for (let n = 0; n < 4; n++) { const [x, y] = pt(cx, cy, Rr * 0.66, n * 90); s += T(x, y + Rr * 0.08, n, Rr * 0.22, 700, INK).replace('<text ', '<text stroke="#fff" stroke-width="6" paint-order="stroke" '); }
    return s + C(cx, cy, Rr * 0.05, INK, INK, 1);
  }
  const steps = [['kn', `${b('1 kg')} is the same as ${b('1,000 g')}.`],
    ['mk', 'Put the bag on the kitchen scale.'], ['mk', `The needle stops just past ${b('2 kg')}.`],
    ['se', `Draw ${b('2 kg')} to ${b('3 kg')}. Mark the 10 small steps.`],
    ['wr', `10 steps make 1,000 g. Each step is ${b('100 g')}.`], ['wr', `The needle is 1 step past 2 kg: ${ba('100 g')}.`], ['wr', `The mass is ${ba('2 kg 100 g')}.`]];
  const q = a => `Write the mass. <span class="nw">${AB(a ? '2' : '')} kg ${AB(a ? '100' : '')} g</span>`;
  function know() {
    let s = '';
    s += R(40, 120, 150, 130, '#FEF3C7', YE.dk, 3, 18) + T(115, 195, '1 kg', 36, 700, YE.dk) + T(115, 105, 'a 1 kg bag', 20, 700, '#334155');
    s += T(235, 200, '=', 44, 700, INK);
    for (let i = 0; i < 10; i++) { const x = 285 + (i % 5) * 58, y = 120 + Math.floor(i / 5) * 72; s += R(x, y, 50, 58, '#E0E7FF', '#3730A3', 2.5, 8) + T(x + 25, y + 36, '100 g', 13, 700, '#3730A3'); }
    s += T(428, 105, '10 weights of 100 g', 20, 700, '#334155');
    s += T(295, 320, '10 × 100 g = 1,000 g', 26, 700, INK);
    return svg(s);
  }
  function make() {
    let s = ''; const cx = 225, cy = 235, Rr = 135;
    s += R(cx - 170, cy - 165, 340, 320, '#F8FAFC', '#94A3B8', 3, 36);
    s += R(cx - 130, 40, 260, 16, '#CBD5E1', INK, 2.5, 6) + R(cx - 12, 56, 24, 14, '#94A3B8', INK, 2);
    s += `<path d="M${cx - 70},40 Q${cx - 78},4 ${cx - 40},-2 L${cx + 40},-2 Q${cx + 78},4 ${cx + 70},40 z" fill="#FDE68A" stroke="${YE.dk}" stroke-width="2.5"/>` + T(cx, 28, 'rice', 18, 700, YE.dk);
    s += dial(cx, cy, Rr);
    s += T(500, 300, 'needle', 20, 700, '#D62828') + T(500, 326, 'just past 2', 20, 700, '#D62828');
    const [tx, ty] = pt(cx, cy, Rr * 0.8, MASS * 90);
    s += arrowPath(`M440,318 Q330,${ty + 40} ${tx + 10},${ty + 6}`, '#9CA3AF', 2.5, 'aY');
    return svg(s, '0 -10 590 400');
  }
  function see(fin) {
    let s = ''; const x0 = 55, W = 480, u = W / 10, y = 160;
    s += L(x0 - 10, y, x0 + W + 10, y, INK, 3);
    for (let k = 0; k <= 10; k++) s += L(x0 + k * u, y - (k % 10 ? 14 : 24), x0 + k * u, y + (k % 10 ? 14 : 24), INK, k % 10 ? 2 : 3.5);
    for (let k = 0; k < 10; k++) s += T(x0 + (k + 0.5) * u, y + 32, k + 1, 15, 700, '#9CA3AF');
    s += T(x0, y + 66, '2 kg', 24, 700, INK) + T(x0 + W, y + 66, '3 kg', 24, 700, INK);
    s += T(x0 + W / 2, y - 80, fin ? '10 steps = 1,000 g, so 1 step = 100 g' : '10 small steps from 2 kg to 3 kg', 20, 700, fin ? '#334155' : GREY);
    s += arrowPath(`M${x0 + u},${y + 118} L${x0 + u},${y + 22}`, '#D62828', 5, 'aI') + T(x0 + u + 10, y + 120, 'needle', 18, 700, '#D62828', 'start');
    if (fin) s += `<path d="M${x0 + 3},${y - 16} Q${x0 + u / 2},${y - 62} ${x0 + u - 3},${y - 16}" fill="none" stroke="#C98A00" stroke-width="3" marker-end="url(#aG)"/>` + T(x0 + u + 8, y - 40, '+100 g', 20, 700, '#92400E', 'start') + T(295, 370, `The mass is ${BL('2 kg 100 g')}.`, 30, 700, INK);
    return svg(s);
  }
  S.scale = {
    file: '31-read-scales-G2-mass-2kg-100g.png', title: '31 Read a scale, G2: write the mass (2 kg 100 g on a dial)', today: 'scale', ans: 'x',
    note: 'G2 Measure mass in kilograms and grams, slide 9, I Do 3, step 1 of 3', goal: 'Goal: write the mass', q, steps, sub: 'Know it, Make it, See it, Write it',
    frames: [[1, know(), 'Know it, step 1 of 7: 1 kg is 1,000 g, with a picture (a 1 kg bag and 10 weights of 100 g)'], [3, make(), 'Make it, step 3 of 7: a bag of rice on a kitchen scale (dial 0 to 4 kg, as in the lesson), needle just past 2'],
      [4, see(false), 'See it, step 4 of 7: its own picture, 2 kg to 3 kg drawn straight with its 10 small steps'], [8, see(true), 'Last step: all the steps']]
  };
}

/* 32 bar model word problem: G2 two steps (28 on a bus, 15 get on, 9 get off) */
{
  const steps = [['mk', `${b('Read')}: read the story 2 times.`], ['mk', `${b('Circle')}: 28, 15, 9 and "how many now".`],
    ['mk', `Count out ${b(28)} counters: the children.`], ['mk', `${b(15)} get on: add 15 counters.`], ['mk', `${b(9)} get off: take away 9 counters.`],
    ['se', `${b('Draw')}: bar 1. ${b(28)} and ${b(15)} make the whole.`], ['se', `${b('Draw')}: bar 2. Take ${b(9)} from the whole.`],
    ['wr', `${b('Write')}: Step 1 is 28 + 15. Step 2 is − 9.`],
    ['wr', `${b('Solve')}: 28 + 15 = ${ba(43)}.`], ['wr', `${b('Solve')}: 43 − 9 = ${ba(34)}.`], ['wr', `${ba(34)} children are on the bus now.`]];
  const q = a => `<b>28</b> children are on a bus. <b>15</b> get on. Then <b>9</b> get off. How many are on the bus now?<br><span class="nw">Step 1: <b>28</b> + <b>15</b> = ${AB(a ? '43' : '')}</span> &nbsp;<span class="nw">Step 2: ${AB(a ? '43' : '')} − <b>9</b> = ${AB(a ? '34' : '')}</span>`;
  const SX9 = 331;
  function read() {
    let s = ''; const ring = (x, y, w) => `<ellipse cx="${x}" cy="${y}" rx="${w}" ry="24" fill="none" stroke="${BLUE}" stroke-width="3"/>`;
    s += R(25, 40, 540, 250, '#F8FAFC', '#CBD5E1', 2, 14);
    const N = (x, y, t) => T(x, y, t, 30, 700, INK);
    s += N(78, 96, '28') + T(116, 96, 'children are on a bus.', 30, 700, INK, 'start') + ring(78, 86, 30);
    s += N(78, 151, '15') + T(116, 151, 'get on. Then', 30, 700, INK, 'start') + N(SX9, 151, '9') + T(SX9 + 30, 151, 'get off.', 30, 700, INK, 'start') + ring(78, 141, 30) + ring(SX9, 141, 21);
    s += T(295, 206, 'How many are on the bus now?', 30, 700, INK) + `<rect x="40" y="174" width="510" height="44" rx="22" fill="none" stroke="${BLUE}" stroke-width="3"/>`;
    s += T(295, 260, 'read it 2 times', 20, 400, GREY);
    s += T(295, 340, 'circle the numbers and the question', 22, 700, BLUE);
    return svg(s);
  }
  function make() {
    let s = ''; const d = 44, x0 = 60, y0 = 40;
    for (let i = 0; i < 43; i++) {
      const r = Math.floor(i / 10), c = i % 10, x = x0 + c * d + (c >= 5 ? 14 : 0), y = y0 + r * 52;
      const yel = i >= 28, off = i >= 34;
      s += C(x, y, 17, yel ? YE.dot : RD.dot, yel ? YE.dk : RD.dk, 2);
      if (off) s += L(x - 13, y - 13, x + 13, y + 13, INK, 3) + L(x - 13, y + 13, x + 13, y - 13, INK, 3);
    }
    s += C(60, 320, 12, RD.dot, RD.dk, 2) + T(80, 327, '28 children', 19, 700, RD.dk, 'start');
    s += C(232, 320, 12, YE.dot, YE.dk, 2) + T(252, 327, '15 get on', 19, 700, YE.dk, 'start');
    s += C(392, 320, 12, '#fff', INK, 2) + L(384, 312, 400, 328, INK, 2.5) + L(384, 328, 400, 312, INK, 2.5) + T(412, 327, '9 get off', 19, 700, INK, 'start');
    s += T(295, 370, 'rows of 10', 18, 400, GREY);
    return svg(s);
  }
  function see(fin, two = true) {
    let s = ''; const x0 = 60, W = 470, u = W / 43;
    // bar 1: 28 + 15
    let y = 62; s += T(x0 - 8, y + 34, '1', 22, 700, GREY, 'end');
    s += R(x0, y, 28 * u, 52, RD.lt, INK, 2.5) + T(x0 + 14 * u, y + 34, '28', 26, 700, RD.dk) + R(x0 + 28 * u, y, 15 * u, 52, YE.lt, INK, 2.5) + T(x0 + 35.5 * u, y + 34, '15', 26, 700, YE.dk);
    s += `<path d="M${x0},${y - 10} v-10 h${W} v10" fill="none" stroke="${INK}" stroke-width="2.5"/>` + T(x0 + W / 2, y - 28, fin ? BL('43') : '?', 26, 700, INK);
    if (two) {
      y = 200; s += T(x0 - 8, y + 34, '2', 22, 700, GREY, 'end');
      s += `<path d="M${x0},${y - 10} v-10 h${W} v10" fill="none" stroke="${INK}" stroke-width="2.5"/>` + T(x0 + W / 2, y - 28, fin ? '43' : '?', 26, 700, INK);
      s += R(x0, y, 34 * u, 52, '#E8F0FB', INK, 2.5) + T(x0 + 17 * u, y + 34, fin ? BL('34') : '?', 26, 700, INK) + R(x0 + 34 * u, y, 9 * u, 52, '#E5E7EB', INK, 2.5) + T(x0 + 38.5 * u, y + 34, '9', 26, 700, '#374151');
      s += T(x0 + 38.5 * u, y + 80, 'get off', 18, 700, GREY) + T(x0 + 17 * u, y + 80, 'on the bus now', 18, 700, GREY);
    }
    if (fin) s += T(295, 370, `${BL('34')} children are on the bus now.`, 26, 700, INK);
    return svg(s);
  }
  S.word = {
    file: '32-bar-model-word-problem-G2-bus-28-15-9.png', title: '32 Word problems with a bar model, G2: 28 on a bus, 15 get on, 9 get off (two steps)', today: 'word', ans: 'x',
    note: 'G2 Two-step word problems, slide 7, I Do 1, part 1 step 1 of 7', goal: 'Goal: find how many are on the bus now', q, steps, sub: 'Make it (Read, Circle, counters), See it (Draw), Write it (Write, Solve)', tight: true,
    frames: [[2, read(), 'Make it, step 2 of 11: Read and Circle rows, the story with the numbers and the question circled'], [5, make(), 'Make it, step 5 of 11: counters plus the story (28 red, 15 yellow get on, 9 crossed out get off)'],
      [7, see(false), 'See it, step 7 of 11: Draw row, its own picture, 2 bar models (28 + 15, then take 9)'], [12, see(true), 'Last step: all the steps (Read, Circle, Draw, Write, Solve rows all inside the stages)']]
  };
}

/* 33 missing angles: G5 angles on a straight line (98° and a) */
{
  const RAY = 98; // the ray makes 98° with the right side of the line (as in the lesson)
  const steps = [['kn', `Angles on a ${b('straight line')} add to ${b('180°')}.`],
    ['mk', `Tear off the 2 paper angles: ${b('98°')} and ${b('a')}.`], ['mk', 'Put the corners together on a straight line.'], ['mk', `They fill a half turn: ${b('180°')}.`],
    ['se', `Draw the line. Label ${b('98°')} and ${b('a')}.`],
    ['wr', `${b('a + 98° = 180°')}.`], ['wr', `${b('180 − 98')} = ${ba(82)}.`], ['wr', `So ${b('a')} = ${ba('82°')}.`]];
  const q = a => `Find <i>a</i>. <span class="nw"><i>a</i> = ${AB(a)} °</span>`;
  const wedge = (cx, cy, r, a1, a2, f, st, torn) => {
    const [x1, y1] = pa(cx, cy, r, a1), [x2, y2] = pa(cx, cy, r, a2);
    let arc = '';
    if (torn) { const n = 14; for (let i = 1; i <= n; i++) { const a = a1 + (a2 - a1) * i / n, rr = r + (i % 2 ? 7 : -3); const [x, y] = pa(cx, cy, rr, a); arc += ` L${x.toFixed(1)},${y.toFixed(1)}`; } }
    else arc = ` A${r},${r} 0 0 0 ${x2.toFixed(1)},${y2.toFixed(1)}`;
    return `<path d="M${cx},${cy} L${x1.toFixed(1)},${y1.toFixed(1)}${arc} z" fill="${f}" stroke="${st}" stroke-width="2.5" stroke-linejoin="round"/>`;
  };
  function know() {
    let s = ''; const cx = 295, cy = 250;
    s += L(50, cy, 540, cy, INK, 4);
    const [rx, ry] = pa(cx, cy, 190, 50); s += L(cx, cy, rx, ry, INK, 4);
    s += wedge(cx, cy, 70, 0, 50, '#DBEAFE', '#1E40AF') + wedge(cx, cy, 55, 50, 180, '#FDE7CF', OR.dk);
    s += T(cx + 100, cy - 30, '50°', 26, 700, '#1E40AF') + T(cx - 80, cy - 70, '130°', 26, 700, OR.dk);
    s += T(295, 320, '130° + 50° = 180°', 28, 700, INK) + T(295, 356, 'a straight line is a half turn', 20, 400, GREY);
    return svg(s);
  }
  function make(join) {
    let s = ''; const cy = 250;
    s += L(40, cy + 2, 550, cy + 2, '#94A3B8', 3);
    if (join) {
      const cx = 295;
      s += wedge(cx, cy, 160, 0, RAY, '#BFDBFE', '#1E40AF', true) + wedge(cx, cy, 160, RAY, 180, '#FED7AA', OR.dk, true);
      s += T(cx + 70, cy - 50, '98°', 30, 700, '#1E40AF') + T(cx - 72, cy - 50, 'a', 34, 700, OR.dk).replace('<text ', '<text font-style="italic" ');
      s += C(cx, cy, 6, INK, INK, 1);
      s += `<path d="M${cx - 200},${cy + 40} Q${cx},${cy + 110} ${cx + 200},${cy + 40}" fill="none" stroke="${GREY}" stroke-width="0"/>`;
      s += T(295, cy + 60, 'corners together, on the line', 20, 700, '#334155') + T(295, cy + 92, 'no gap, no overlap', 18, 400, GREY);
    }
    return svg(s);
  }
  function see(fin) {
    let s = ''; const cx = 295, cy = 260;
    s += L(60, cy, 530, cy, INK, 4) + C(60, cy, 0.1, INK);
    const [rx, ry] = pa(cx, cy, 220, RAY); s += L(cx, cy, rx, ry, INK, 4);
    const arc = (r, a1, a2, c) => { const [x1, y1] = pa(cx, cy, r, a1), [x2, y2] = pa(cx, cy, r, a2); return `<path d="M${x1.toFixed(1)},${y1.toFixed(1)} A${r},${r} 0 0 0 ${x2.toFixed(1)},${y2.toFixed(1)}" fill="none" stroke="${c}" stroke-width="3.5"/>`; };
    s += arc(62, 0, RAY, '#1E40AF') + arc(46, RAY, 180, OR.dk);
    s += T(cx + 92, cy - 48, '98°', 30, 700, '#1E40AF') + T(cx - 78, cy - 34, fin ? BL('82°') : 'a', 30, 700, OR.dk).replace('<text ', '<text font-style="italic" ');
    s += T(295, cy + 52, '180° on a straight line', 20, 400, GREY);
    if (fin) s += T(295, cy + 100, `a = 180° − 98° = ${BL('82°')}`, 28, 700, INK);
    return svg(s);
  }
  S.ang = {
    file: '33-missing-angles-G5-straight-line-98.png', title: '33 Missing angles, G5: find a on a straight line (98° and a)', today: 'ang', ans: '82',
    note: 'G5 Calculate angles, slide 8, I Do 2, step 1 of 3', goal: 'Goal: find angle a', q, steps, sub: 'Know it, Make it, See it, Write it',
    frames: [[1, know(), 'Know it, step 1 of 8: angles on a straight line, with a picture (130° and 50°)'], [3, make(true), 'Make it, step 3 of 8: the 2 torn paper angles put corner to corner on a straight line'],
      [5, see(false), 'See it, step 5 of 8: its own picture, the line with 98° and a marked'], [9, see(true), 'Last step: all the steps']]
  };
}
module.exports = S;
