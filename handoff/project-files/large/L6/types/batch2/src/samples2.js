// L6 batch 2 samples (types 9-16 of CATALOG.md). Same look as batch 1 v2 (base.js).
const { AB, T, C, L, R, svg, pt, INK, BLUE, GREY } = require('./base.js');
const OR = { dot: '#F28C28', dk: '#B45309', lt: '#FDE7CF' }, GR = { dot: '#4CAF50', dk: '#2E7D32', lt: '#DCF1DD' },
  RD = { dot: '#E05252', dk: '#B91C1C', lt: '#FBDADA' }, YE = { dot: '#F2C14E', dk: '#92400E', lt: '#FEF3C7' };
const PVC = { 1000: ['#2f6fd1', '1,000', 10], 100: ['#2e7d32', '100', 13], 10: ['#D4A017', '10', 15], 1: ['#d62828', '1', 17] };
const pv = (x, y, v, r = 20) => { const [c, l, f] = PVC[v]; return C(x, y, r, c, INK, 1.5) + T(x, y + f * 0.36, l, f, 700, '#fff'); };
const S = {};
const b = t => `<b>${t}</b>`, ba = t => `<b class="a">${t}</b>`;
const arrowPath = (d, c = INK, w = 3.5, m = 'aI', extra = '') => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" marker-end="url(#${m})" ${extra}/>`;

/* 10 number bonds: K find a part (story) 2 + ? = 7 */
{
  const steps = [['mk', `Count out ${b(7)} counters. They are the ${b(7)} children.`], ['mk', `Turn ${b(2)} counters to red. They wear glasses.`],
    ['se', `Draw a part-whole model. Whole ${b(7)}, part ${b(2)}.`],
    ['wr', `Count on from ${b(2)}: 3, 4, 5, 6, 7.`], ['wr', `That is ${b(5)} more. ${b('2 + 5 = 7')}.`], ['wr', `${ba(5)} children do not wear glasses.`]];
  const q = a => `<b>7</b> children. <b>2</b> wear glasses. Find how many do not. <span class="nw"><b>2</b> + ${AB(a)} = <b>7</b></span>`;
  function make() {
    let s = ''; const y = 190, r = 26;
    s += R(40, 110, 150, 160, '#FBF3F3', '#E5B8B8', 2, 14);
    [[85, y], [145, y]].forEach(([x, yy]) => s += C(x, yy, r, RD.dot, RD.dk, 2));
    s += T(115, 96, 'wear glasses', 21, 700, RD.dk);
    s += R(220, 110, 330, 160, '#FFFBEB', '#E9D28A', 2, 14);
    for (let i = 0; i < 5; i++) s += C(260 + i * 63, y, r, YE.dot, YE.dk, 2);
    s += T(385, 96, 'do not', 21, 700, YE.dk);
    s += T(295, 340, '7 counters, 7 children', 21, 400, GREY);
    return svg(s);
  }
  function cherry(fin) {
    let s = ''; const W = [295, 78], P1 = [165, 232], P2 = [425, 232];
    s += L(W[0], W[1], P1[0], P1[1], INK, 3) + L(W[0], W[1], P2[0], P2[1], INK, 3);
    s += C(W[0], W[1], 62, '#E8F0FB', INK, 3.5) + T(W[0], W[1] + 18, '7', 52, 700, INK);
    s += C(P1[0], P1[1], 56, RD.lt, INK, 3.5) + T(P1[0], P1[1] + 17, '2', 50, 700, RD.dk);
    s += C(P2[0], P2[1], 56, YE.lt, INK, 3.5) + T(P2[0], P2[1] + 17, fin ? '5' : '?', 50, 700, fin ? BLUE : YE.dk);
    s += T(W[0] + 80, W[1] - 40, 'whole', 20, 400, GREY, 'start');
    s += T(P1[0], P1[1] + 86, 'glasses', 20, 400, GREY) + T(P2[0], P2[1] + 86, 'no glasses', 20, 400, GREY);
    if (fin) s += T(295, 380, `2 + <tspan fill="${BLUE}">5</tspan> = 7`, 30, 700, INK);
    return svg(s);
  }
  S.bonds = {
    file: '10-number-bonds-K-find-a-part-2-plus-what-is-7.png', title: '10 Number bonds, K: 7 children, 2 wear glasses (2 + ? = 7)', today: 'bonds', ans: '5',
    note: 'K Find a part, slide 10, We Do 2, step 1 of 4', goal: 'Goal: find how many do not', q, steps,
    frames: [[2, make(), 'Make it, step 2 of 6: 7 counters for the 7 children, 2 turned to red'], [3, cherry(false), 'See it, step 3 of 6: its own picture, a part-whole model'], [7, cherry(true), 'Last step: all the steps']]
  };
}

/* 11 fraction of a set: G5 50% of ? = 250 */
{
  const steps = [['mk', `Set out ${b(2)} plates. Each plate is ${b('50%')}.`], ['mk', `Make ${b(250)} on one plate with place value counters.`], ['mk', `Make ${b(250)} on the other plate too.`],
    ['se', `Draw a bar in ${b(2)} equal parts. Write ${b(250)} in each.`],
    ['wr', `${b('250 + 250')} = ${ba(500)}.`], ['wr', `So ${b('50%')} of ${ba(500)} is ${b(250)}.`]];
  const q = a => `<b>50%</b> of a number is <b>250</b>. Find the number. <span class="nw"><b>50%</b> of ${AB(a)} = <b>250</b></span>`;
  function make() {
    let s = '';
    for (const cx of [150, 440]) {
      s += `<ellipse cx="${cx}" cy="195" rx="128" ry="104" fill="#F3F4F6" stroke="#9CA3AF" stroke-width="3"/>`;
      s += `<ellipse cx="${cx}" cy="195" rx="104" ry="82" fill="none" stroke="#D1D5DB" stroke-width="2"/>`;
      s += pv(cx - 24, 145, 100, 21) + pv(cx + 24, 145, 100, 21);
      [-46, 0, 46].forEach(dx => s += pv(cx + dx, 194, 10, 21));
      [-23, 23].forEach(dx => s += pv(cx + dx, 243, 10, 21));
      s += T(cx, 70, '50%', 26, 700, INK) + T(cx, 340, '250', 28, 700, GR.dk);
    }
    return svg(s);
  }
  function bar(fin) {
    let s = ''; const x0 = 60, w = 470, y = 150, h = 80;
    s += R(x0, y, w / 2, h, GR.lt, INK, 3) + R(x0 + w / 2, y, w / 2, h, GR.lt, INK, 3);
    s += T(x0 + w / 4, y + 52, '250', 36, 700, INK) + T(x0 + 3 * w / 4, y + 52, '250', 36, 700, INK);
    s += T(x0 + w / 4, y + h + 36, '50%', 24, 700, GREY) + T(x0 + 3 * w / 4, y + h + 36, '50%', 24, 700, GREY);
    s += `<path d="M${x0},${y - 18} v-16 h${w} v16" fill="none" stroke="${INK}" stroke-width="2.5"/>`;
    s += fin ? T(x0 + w / 2, y - 50, '500', 40, 700, BLUE) : T(x0 + w / 2, y - 50, '? the number (100%)', 26, 700, INK);
    if (fin) s += T(x0 + w / 2, 360, `250 + 250 = <tspan fill="${BLUE}">500</tspan>`, 30, 700, INK);
    return svg(s);
  }
  S.fset = {
    file: '11-fraction-of-set-G5-50pc-of-what-is-250.png', title: '11 Fraction or percent of an amount, G5: 50% of a number is 250', today: 'fset', ans: '500',
    note: 'G5 Percentages: missing values, slide 7, I Do 1, step 1 of 3', goal: 'Goal: find the number', q, steps,
    frames: [[3, make(), 'Make it, step 3 of 6: 2 plates, 250 in place value counters on each'], [4, bar(false), 'See it, step 4 of 6: its own picture, a bar in 2 equal parts'], [7, bar(true), 'Last step: all the steps']]
  };
}

/* 12 count money: G1 riyal notes 50, 10, 5, 5, 1 */
{
  const NC = { 50: ['#CDE3F7', '#1E5BB8'], 10: ['#D9F0DA', '#2E7D32'], 5: ['#FDE7CF', '#B45309'], 1: ['#EDE4FB', '#6D28D9'] };
  const note = (x, y, v, w = 96, h = 58, rot = 0) => {
    const [f, c] = NC[v];
    return `<g transform="rotate(${rot} ${x + w / 2} ${y + h / 2})">` + R(x, y, w, h, f, c, 2.5, 6) + R(x + 5, y + 5, w - 10, h - 10, 'none', c, 1, 4) +
      T(x + w / 2, y + 30, v, 26, 700, c) + T(x + w / 2, y + 49, 'riyals', 12, 700, c) + '</g>';
  };
  const ORDER = [50, 10, 5, 5, 1];
  const steps = [['mk', 'Lay out the play notes. Put the biggest first.'], ['mk', `Touch each note. Count on from ${b(50)}.`],
    ['se', 'Draw the notes. Write the total under each.'],
    ['wr', `Start at ${b(50)}. Add ${b(10)}: ${b(60)}.`], ['wr', `Add ${b(5)}: ${b(65)}. Add ${b(5)}: ${b(70)}.`], ['wr', `Add ${b(1)}: ${ba(71)}. It is ${ba(71)} riyals.`]];
  const q = a => `How much money? <b>QR 50</b>, <b>QR 10</b>, <b>QR 5</b>, <b>QR 5</b>, <b>QR 1</b> <span class="nw">QR ${AB(a)}</span>`;
  function make() {
    let s = '';
    s += T(30, 40, 'mixed up', 20, 400, GREY, 'start');
    [[5, 30, 74, -8], [50, 140, 58, 6], [1, 250, 84, -5], [10, 360, 60, 7], [5, 468, 86, -6]].forEach(([v, x, y, r]) => s += note(x, y, v, 96, 58, r));
    s += arrowPath('M295,182 L295,222', GREY, 3, 'aY');
    s += T(30, 252, 'biggest first', 20, 700, INK, 'start');
    ORDER.forEach((v, i) => s += note(27 + i * 110, 270, v));
    return svg(s);
  }
  function row(fin) {
    let s = ''; const tot = [50, 60, 65, 70, 71], X = i => 27 + i * 110 + 48;
    ORDER.forEach((v, i) => s += note(27 + i * 110, 60, v));
    tot.forEach((t, i) => {
      const show = fin || i === 0;
      s += R(X(i) - 38, 225, 76, 52, '#fff', show && fin && i === 4 ? BLUE : '#9CA3AF', 2.5, 8);
      if (show) s += T(X(i), 262, t, 30, 700, i === 4 ? BLUE : INK);
    });
    for (let i = 0; i < 4; i++) {
      const a = X(i) + 10, e = X(i + 1) - 10, m = (a + e) / 2;
      s += `<path d="M${a},220 Q${m},168 ${e},220" fill="none" stroke="#C98A00" stroke-width="3" marker-end="url(#aG)"/>`;
      if (fin) s += T(m, 180, '+' + ORDER[i + 1], 20, 700, '#92400E');
    }
    s += T(30, 40, 'biggest first', 20, 400, GREY, 'start');
    s += T(30, 320, 'total so far', 20, 400, GREY, 'start');
    if (fin) s += T(295, 372, `It is <tspan fill="${BLUE}">71</tspan> riyals.`, 30, 700, INK);
    return svg(s);
  }
  S.money = {
    file: '12-count-money-G1-riyal-notes-71.png', title: '12 Count money, G1: notes of 50, 10, 5, 5 and 1 riyals', today: 'money', ans: '71',
    note: 'G1 Count money: riyals (notes and coins), slide 11, We Do 3, step 1 of 3', goal: 'Goal: find how much money', q, steps,
    frames: [[1, make(), 'Make it, step 1 of 6: play notes put in order, biggest first'], [3, row(false), 'See it, step 3 of 6: its own picture, the notes with a box for each running total'], [7, row(true), 'Last step: all the steps']]
  };
}

/* 13 powers of 10: G3 35 x 10 */
{
  const steps = [['mk', `Make ${b(35)}: ${b(3)} tens and ${b(5)} ones.`], ['mk', `Swap each ${b(1)} for a ${b(10)}. Swap each ${b(10)} for a ${b(100)}.`],
    ['se', 'Draw the chart. Each digit moves 1 place left.'],
    ['wr', `${b(3)} tens become ${b(3)} hundreds. ${b(5)} ones become ${b(5)} tens.`], ['wr', `Put ${b(0)} in the ones: ${ba(350)}. So ${b('35 × 10')} = ${ba(350)}.`]];
  const q = a => `Draw the counters after × <b>10</b>. Complete. <span class="nw"><b>35</b> × <b>10</b> = ${AB(a)}</span>`;
  function mat(y, cnt, lab) {
    const x0 = 120, cw = 140, hh = 34, H = 112; let s = '';
    ['H', 'T', 'O'].forEach((h, i) => {
      s += R(x0 + i * cw, y, cw, hh, '#F3F4F6', INK, 2) + T(x0 + i * cw + cw / 2, y + 25, h, 20, 700, INK) + R(x0 + i * cw, y + hh, cw, H, '#fff', INK, 2);
      const v = [100, 10, 1][i];
      for (let k = 0; k < cnt[i]; k++) s += pv(x0 + i * cw + 28 + (k % 3) * 42, y + hh + 30 + Math.floor(k / 3) * 50, v, 18);
    });
    s += T(x0 - 22, y + hh + H / 2 + 12, lab, 32, 700, INK, 'end');
    return s;
  }
  const make = () => svg(mat(8, [0, 3, 5], '35') + arrowPath('M330,160 L330,214', GR.dk, 4, 'aI') + T(350, 196, '× 10', 24, 700, GR.dk, 'start') + mat(232, [3, 5, 0], '350'));
  function chart(fin) {
    let s = ''; const x0 = 130, cw = 110, cx = i => x0 + i * cw + cw / 2;
    ['H', 'T', 'O'].forEach((h, i) => { s += R(x0 + i * cw, 30, cw, 44, '#F3F4F6', INK, 2) + T(cx(i), 61, h, 24, 700, INK); s += R(x0 + i * cw, 74, cw, 90, '#fff', INK, 2) + R(x0 + i * cw, 218, cw, 90, '#fff', INK, 2); });
    s += T(cx(1), 140, '3', 56, 700, INK) + T(cx(2), 140, '5', 56, 700, INK);
    s += T(x0 - 20, 132, '35', 28, 700, GREY, 'end') + T(x0 - 20, 276, fin ? '350' : '', 28, 700, BLUE, 'end');
    s += arrowPath(`M${cx(1) - 8},160 L${cx(0) + 14},222`, '#C98A00', 4, 'aG') + arrowPath(`M${cx(2) - 8},160 L${cx(1) + 14},222`, '#C98A00', 4, 'aG');
    s += T(x0 + 3 * cw + 18, 196, '× 10', 26, 700, '#92400E', 'start');
    s += T(cx(0), 284, '3', 56, 700, fin ? BLUE : INK) + T(cx(1), 284, '5', 56, 700, fin ? BLUE : INK);
    s += fin ? T(cx(2), 284, '0', 56, 700, BLUE) : R(cx(2) - 26, 232, 52, 62, 'none', '#9CA3AF', 2.5, 6) + T(cx(2), 278, '?', 40, 700, '#9CA3AF');
    if (fin) s += T(295, 360, `35 × 10 = <tspan fill="${BLUE}">350</tspan>`, 32, 700, INK);
    return svg(s);
  }
  S.pow = {
    file: '13-powers-of-10-G3-35x10.png', title: '13 Multiply and divide by 10, 100, 1,000, G3: 35 × 10', today: 'pow', ans: '350',
    note: 'G3 Multiply by 10, slide 11, We Do 2, step 1 of 3', goal: 'Goal: find 35 × 10', q, steps,
    frames: [[2, make(), 'Make it, step 2 of 5: 35 in place value counters, each counter swapped for the next column'], [3, chart(false), 'See it, step 3 of 5: its own picture, a place value chart with the digits moving'], [6, chart(true), 'Last step: all the steps']]
  };
}

/* 14 number line position: G3 halfway between 6,000 and 7,000 */
{
  const steps = [['mk', `Write ${b('6,000')} and ${b('7,000')} at the ends of a paper strip.`], ['mk', 'Fold it in half. Put a counter on the fold.'],
    ['se', `Draw ${b('6,000')} to ${b('7,000')}. Mark halfway.`],
    ['wr', `The gap is ${b('1,000')}. Half of ${b('1,000')} is ${b(500)}.`], ['wr', `${b('6,000 + 500')} = ${ba('6,500')}. It is ${ba('6,500')}.`]];
  const q = a => `What number is the arrow pointing to? It is halfway between <b>6,000</b> and <b>7,000</b>. <span class="nw">It is ${AB(a)}</span>`;
  function make() {
    let s = ''; const x0 = 50, w = 490, y = 150, h = 70, xm = x0 + w / 2;
    s += R(x0, y, w / 2, h, '#FFF7E0', '#B08900', 2.5) + R(xm, y, w / 2, h, '#FBEFC9', '#B08900', 2.5);
    s += L(xm, y - 18, xm, y + h + 18, '#6B7280', 2.5, 'stroke-dasharray="7 5"');
    s += T(x0 + 14, y + 44, '6,000', 24, 700, INK, 'start') + T(x0 + w - 14, y + 44, '7,000', 24, 700, INK, 'end');
    s += C(xm, y + h / 2, 20, OR.dot, OR.dk, 2.5);
    s += T(xm, y - 30, 'fold', 22, 700, GREY);
    s += T(xm, y + h + 60, 'Fold so the 2 ends meet.', 21, 400, GREY);
    return svg(s);
  }
  function line(fin) {
    let s = ''; const X = v => 60 + (v - 6000) / 1000 * 470, y = 215;
    s += L(X(6000) - 16, y, X(7000) + 16, y, INK, 3);
    s += L(X(6000), y - 16, X(6000), y + 16, INK, 3.5) + L(X(7000), y - 16, X(7000), y + 16, INK, 3.5);
    s += L(X(6500), y - 12, X(6500), y + 12, INK, 3);
    s += T(X(6000), y + 50, '6,000', 24, 700, INK) + T(X(7000), y + 50, '7,000', 24, 700, INK);
    s += arrowPath(`M${X(6500)},${y - 110} L${X(6500)},${y - 22}`, INK, 4, 'aI');
    s += T(X(6500), y + 50, fin ? '6,500' : 'halfway', fin ? 28 : 22, 700, fin ? BLUE : GREY);
    if (fin) {
      const a = X(6000), e = X(6500), m = (a + e) / 2;
      s += `<path d="M${a + 4},${y - 8} Q${m},${y - 100} ${e - 16},${y - 8}" fill="none" stroke="${GR.dk}" stroke-width="3.5" marker-end="url(#aI)"/>` + T(m, y - 76, '+500', 24, 700, GR.dk);
      s += T(295, 360, `6,000 + 500 = <tspan fill="${BLUE}">6,500</tspan>`, 30, 700, INK);
    } else {
      s += `<path d="M${X(6000)},${y + 78} v12 h${X(7000) - X(6000)} v-12" fill="none" stroke="${GREY}" stroke-width="2"/>` + T(X(6500), y + 120, '1,000', 22, 700, GREY);
    }
    return svg(s);
  }
  S.nline = {
    file: '14-number-line-position-G3-halfway-6000-7000.png', title: '14 Number line position, G3: halfway between 6,000 and 7,000', today: 'nline', ans: '6,500',
    note: 'G3 Number line to 10,000, slide 8, I Do 2, step 1 of 4', goal: 'Goal: find the number at the arrow', q, steps,
    frames: [[2, make(), 'Make it, step 2 of 5: a paper strip folded in half, a counter on the fold'], [3, line(false), 'See it, step 3 of 5: its own picture, 6,000 to 7,000 with halfway marked'], [6, line(true), 'Last step: all the steps']]
  };
}

/* 15 count objects: K 10 and 4 more */
{
  const steps = [['mk', `Fill a ten frame. Put in ${b(1)} counter at a time.`], ['mk', `Put ${b(4)} more on the next frame, ${b(1)} at a time.`],
    ['se', `Draw the dots. Ring the full ten: ${b(10)}.`],
    ['wr', `Say ${b(10)} for the full frame.`], ['wr', `Touch each dot. Count on: ${b('11, 12, 13, 14')}.`], ['wr', `${b(10)} and ${b(4)} more is ${ba(14)}.`]];
  const q = a => `Count the counters. Start at <b>10</b>. <span class="nw"><b>10</b> and <b>4</b> more is ${AB(a)}</span>`;
  function make() {
    const c = 58, x0 = 50; let s = '';
    const fr = (y, n) => { for (let r = 0; r < 2; r++) for (let i = 0; i < 5; i++) { s += R(x0 + i * c, y + r * c, c, c, '#fff', INK, 2.5); if (r * 5 + i < n) s += C(x0 + i * c + c / 2, y + r * c + c / 2, 21, RD.dot, RD.dk, 2); } };
    fr(24, 10); fr(196, 3);
    const tx = x0 + 3 * c + c / 2, ty = 196 + c / 2;
    s += R(x0 + 3 * c + 4, 196 + 4, c - 8, c - 8, 'none', '#C98A00', 2.5, 6).replace('/>', ' stroke-dasharray="5 4"/>');
    s += C(495, 330, 21, RD.dot, RD.dk, 2);
    s += `<path d="M472,322 Q${tx + 70},${ty + 110} ${tx + 16},${ty + 26}" fill="none" stroke="#C98A00" stroke-width="3.5" marker-end="url(#aG)"/>`;
    s += T(495, 372, '1 at a time', 19, 700, '#92400E');
    s += T(x0 + 5 * c + 20, 24 + c + 9, '10', 30, 700, RD.dk, 'start');
    return svg(s);
  }
  function dots(fin) {
    let s = ''; const d = 50, x0 = 60, y0 = 140;
    s += R(x0 - 32, y0 - 32, 4 * d + 64, d + 64, '#FBF3F3', RD.dk, 3, 34);
    for (let r = 0; r < 2; r++) for (let i = 0; i < 5; i++) s += C(x0 + i * d, y0 + r * d, 18, RD.dot, RD.dk, 2);
    s += T(x0 + 2 * d, y0 - 48, '10', 36, 700, RD.dk);
    const xs = [340, 395, 450, 505];
    xs.forEach((x, i) => { s += C(x, y0 + d / 2, 18, RD.dot, RD.dk, 2); if (fin) s += T(x, y0 + d / 2 + 64, 11 + i, 26, 700, i === 3 ? BLUE : INK); });
    if (fin) s += T(295, 345, `10 and 4 more is <tspan fill="${BLUE}">14</tspan>`, 30, 700, INK);
    else s += T(422, y0 + d / 2 + 64, '4 more', 22, 700, GREY);
    return svg(s);
  }
  S.cobj = {
    file: '15-count-objects-K-10-and-4-more.png', title: '15 Count objects, K: count on from 10 (10 and 4 more)', today: 'cobj', ans: '14',
    note: 'K Count within 20, slide 7, I Do 1, step 1 of 3', goal: 'Goal: count the counters', q, steps,
    frames: [[2, make(), 'Make it, step 2 of 6: a full ten frame, then 4 more counters, 1 at a time'], [3, dots(false), 'See it, step 3 of 6: its own picture, dots with the full ten ringed'], [7, dots(true), 'Last step: all the steps']]
  };
}

/* 16 factors and primes: G4 is 6 prime? */
{
  const steps = [['kn', `A prime number has only ${b(2)} factors: ${b(1)} and itself.`],
    ['mk', `Take ${b(6)} counters. Make ${b(1)} row of ${b(6)}.`], ['mk', `Make another rectangle: ${b(2)} rows of ${b(3)}.`],
    ['se', `Draw a factor rainbow. Join ${b(1)} and ${b(6)}, then ${b(2)} and ${b(3)}.`],
    ['wr', `The factors are ${ba('1, 2, 3')} and ${ba(6)}.`], ['wr', `A prime has only ${b(2)} factors. ${b(6)} has ${b(4)}.`], ['wr', `So ${b(6)} is not prime. Circle ${ba('No')}.`]];
  const q = a => a ? `Is <b>6</b> a prime number? Factors: <span class="ab f">1, 2, 3, 6</span> &nbsp;Yes &nbsp;<span style="border:2.5px solid ${BLUE};border-radius:50%;padding:0 6px;color:${BLUE};font-weight:700">No</span>`
    : `Is <b>6</b> a prime number? Factors: ${AB('')} &nbsp;Yes &nbsp;No`;
  function make() {
    let s = ''; const r = 22, d = 56;
    for (let i = 0; i < 6; i++) s += C(127 + i * d, 90, r, '#4A90D9', '#1E5BB8', 2);
    s += T(295, 150, '1 × 6', 28, 700, INK);
    for (let rr = 0; rr < 2; rr++) for (let i = 0; i < 3; i++) s += C(239 + i * d, 220 + rr * d, r, '#4A90D9', '#1E5BB8', 2);
    s += T(295, 352, '2 × 3', 28, 700, INK);
    return svg(s);
  }
  function know() {
    let s = ''; const r = 19, d = 50, cf = '#4A90D9', cs = '#1E5BB8';
    s += R(10, 18, 276, 354, '#F7F8FA', '#D1D5DB', 2, 16) + R(304, 18, 276, 354, '#F7F8FA', '#D1D5DB', 2, 16);
    s += T(148, 68, '5 is prime', 30, 700, '#334155');
    for (let i = 0; i < 5; i++) s += C(48 + i * d, 170, r, cf, cs, 2);
    s += T(148, 222, '1 × 5', 28, 700, INK);
    s += T(148, 320, 'only 1 × 5', 24, 700, GREY);
    s += T(442, 68, '4 is not prime', 30, 700, '#334155');
    for (let i = 0; i < 4; i++) s += C(367 + i * d, 122, r, cf, cs, 2);
    s += T(442, 172, '1 × 4', 28, 700, INK);
    for (let rr = 0; rr < 2; rr++) for (let i = 0; i < 2; i++) s += C(417 + i * d, 220 + rr * d, r, cf, cs, 2);
    s += T(442, 340, '2 × 2', 28, 700, INK);
    return svg(s);
  }
  function rainbow(fin) {
    let s = ''; const X = [100, 230, 360, 490], N = [1, 2, 3, 6], y = 260;
    const arc = (a, e, c) => `<path d="M${a},${y - 34} A${(e - a) / 2},${(e - a) / 2 * 0.95} 0 0 1 ${e},${y - 34}" fill="none" stroke="${c}" stroke-width="5"/>`;
    s += arc(X[0], X[3], '#E05252') + arc(X[1], X[2], '#2f6fd1');
    N.forEach((n, i) => s += C(X[i], y, 30, '#fff', INK, 2.5) + T(X[i], y + 13, n, 36, 700, fin ? BLUE : INK));
    s += T(295, 95, '1 × 6', 22, 700, '#B91C1C') + T(295, 212, '2 × 3', 22, 700, '#1E5BB8');
    if (fin) s += T(295, 352, '4 factors: not prime', 30, 700, INK);
    return svg(s);
  }
  S.fact = {
    file: '16-factors-multiples-primes-G4-is-6-prime.png', title: '16 Factors, multiples and primes, G4: is 6 a prime number?', today: 'fact', ans: 'x',
    note: 'G4 Prime numbers, slide 8, I Do 2, step 1 of 3', goal: 'Goal: decide if 6 is prime', q, steps,
    sub: 'Know it, Make it, See it, Write it',
    frames: [[1, know(), 'Know it, step 1 of 7: what a prime number is, with a picture (5 is prime, 4 is not)'], [3, make(), 'Make it, step 3 of 7: 6 counters made into every rectangle'], [4, rainbow(false), 'See it, step 4 of 7: its own picture, a factor rainbow'], [8, rainbow(true), 'Last step: all the steps']]
  };
}

/* 17 convert units: G2 3 m = ? cm */
{
  const steps = [['mk', `Lay ${b(3)} meter sticks end to end.`], ['mk', `Read the end of each stick: ${b('100 cm')}.`],
    ['se', 'Draw a double number line: m on top, cm below.'],
    ['wr', `${b('1 m')} is ${b('100 cm')}.`], ['wr', `Count in 100s: ${b('100, 200, 300')}.`], ['wr', `${b('3 m')} = ${ba(300)} cm.`]];
  const q = a => `Each bar is <b>1 m</b>. Find <b>3 m</b> in cm. <span class="nw"><b>3 m</b> = ${AB(a)} cm</span>`;
  function make() {
    let s = ''; const x0 = 40, w = 170, y = 150, h = 60;
    for (let k = 0; k < 3; k++) {
      const x = x0 + k * w;
      s += R(x, y, w, h, k % 2 ? '#FDE68A' : '#FCD34D', '#8a6400', 2);
      for (let t = 1; t < 100; t++) if (t % 5 === 0) s += L(x + t * w / 100, y, x + t * w / 100, y + (t % 10 ? 10 : 18), '#8a6400', 1.3);
      s += T(x + w / 2, y - 22, '1 m', 26, 700, INK);
      s += L(x + w, y + h, x + w, y + h + 30, '#C98A00', 2.5) + T(x + w - 4, y + h + 56, '100 cm', 21, 700, '#92400E', 'end');
    }
    s += T(x0, y + h + 56, '0', 21, 700, GREY, 'start');
    return svg(s);
  }
  function dnl(fin) {
    let s = ''; const X = i => 70 + i * 150, yt = 150, yb = 250;
    s += L(X(0) - 14, yt, X(3) + 14, yt, INK, 3) + L(X(0) - 14, yb, X(3) + 14, yb, INK, 3);
    for (let i = 0; i <= 3; i++) {
      s += L(X(i), yt - 12, X(i), yt + 12, INK, 3) + L(X(i), yb - 12, X(i), yb + 12, INK, 3);
      s += T(X(i), yt - 26, `${i} m`, 26, 700, INK);
      if (fin || i <= 1) s += T(X(i), yb + 44, i * 100, 26, 700, i === 3 ? BLUE : INK);
      else s += R(X(i) - 30, yb + 20, 60, 36, '#fff', '#9CA3AF', 2, 6);
    }
    s += T(X(3) + 30, yb + 9, 'cm', 22, 700, GREY, 'start');
    if (fin) s += T(295, 365, `3 m = <tspan fill="${BLUE}">300</tspan> cm`, 30, 700, INK);
    return svg(s);
  }
  S.conv = {
    file: '17-convert-units-G2-3m-in-cm.png', title: '17 Convert units, G2: 3 m in cm', today: 'conv', ans: '300',
    note: 'G2 Equivalent lengths (meters and centimeters), slide 7, I Do 1, step 1 of 3', goal: 'Goal: find 3 m in cm', q, steps,
    frames: [[2, make(), 'Make it, step 2 of 6: 3 meter sticks end to end, 100 cm each'], [3, dnl(false), 'See it, step 3 of 6: its own picture, a double number line'], [7, dnl(true), 'Last step: all the steps']]
  };
}
module.exports = S;
