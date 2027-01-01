// L5 question mockups, drawn in the owner's clean Steps look (base.js from L6 batch 2, look2/your-look-*.png)
const { AB, T, C, L, R, svg, INK, BLUE, GREY } = require('./base.js');
const RED = '#C62828', OR = { dot: '#F28C28', dk: '#B45309', lt: '#FDE7CF' }, GR = { dk: '#2E7D32', lt: '#DCF1DD' };
const b = t => `<b>${t}</b>`, ba = t => `<b class="a">${t}</b>`;
const S = {};

// a number line with numbered count jumps (the look2 count-on look)
function nline({ min, max, step, x0 = 30, x1 = 560, y = 230, jumps = [], lab = step, ring = [], cross = [], fs = 17, jlabel = 'n', muted = 0 }) {
  let s = ''; const X = v => x0 + (v - min) / (max - min) * (x1 - x0);
  s += L(x0 - 10, y, x1 + 10, y, INK, 2.5);
  for (let v = min; v <= max; v += step) { s += L(X(v), y - 9, X(v), y + 9, INK, 2); if ((v - min) % lab === 0) s += T(X(v), y + 34, v, fs, ring.includes(v) ? 700 : 400, ring.includes(v) ? BLUE : INK); }
  ring.forEach(v => s += R(X(v) - 19, y + 13, 38, 30, 'none', BLUE, 2.5, 7));
  jumps.forEach(([a, c], i) => { const xa = X(a), xc = X(c), h = Math.min(60, Math.abs(xc - xa) * 0.75), col = i < muted ? '#9CA3AF' : BLUE;
    s += `<path d="M${xa.toFixed(1)},${y - 4} Q${((xa + xc) / 2).toFixed(1)},${(y - 4 - h * 1.3).toFixed(1)} ${xc.toFixed(1)},${y - 4}" fill="none" stroke="${col}" stroke-width="2.6" marker-end="url(#${i < muted ? 'aY' : 'aB'})"/>`;
    s += T((xa + xc) / 2, y - h - 12, jlabel === 'n' ? i + 1 : jlabel, 17, 700, col); });
  cross.forEach(v => { s += L(X(v), y + 78, X(v), y + 14, RED, 3) + `<path d="M${X(v) - 7},${y + 24} L${X(v)},${y + 12} L${X(v) + 7},${y + 24} z" fill="${RED}"/>` + T(X(v), y + 98, v + ' is not on it', 17, 700, RED); });
  return { s, X };
}
const verdict = (rows, y0) => rows.map(([eq, v, st], i) => { const y = y0 + i * 44; let s = T(150, y, eq, 23, 700, INK, 'end');
  ['True', 'False'].forEach((w, j) => { const x = 210 + j * 110; s += T(x, y, w, 21, 400, st && v === w ? BLUE : GREY);
    if (st && v === w) s += R(x - 44, y - 25, 88, 34, 'none', BLUE, 2.5, 17); }); return s; }).join('');

/* Q1: the last line on problems with more than one answer (G2 Divide by 4, You Do 6) */
{
  const steps = [['wr', `Check ${b('24 ÷ 4')}. Count in 4s to 24: 6 jumps.`], ['wr', `${b('24 ÷ 4 = 6')} is ${b('True')}.`],
    ['wr', `Check ${b('18 ÷ 4')}. 18 is not a 4s number.`], ['wr', `${b('18 ÷ 4 = 4')} is ${b('False')}: 4 × 4 = 16.`],
    ['wr', `Check ${b('48 ÷ 4')}: 12 jumps. ${b('True')}.`], ['wr', `So: 24 ÷ 4 = 6 ${ba('True')}, 18 ÷ 4 = 4 ${ba('False')}, 48 ÷ 4 = 12 ${ba('True')}.`]];
  const pic = k => { let s = '';
    if (k < 5) { const J = []; for (let i = 0; i < 6; i++) J.push([i * 4, i * 4 + 4]); const n = nline({ min: 0, max: 24, step: 2, lab: 4, x0: 40, x1: 550, y: 130, jumps: J, ring: [24], cross: k >= 3 ? [18] : [], muted: k >= 3 ? 6 : 0 }); s += n.s; }
    else { const J = []; for (let i = 0; i < 12; i++) J.push([i * 4, i * 4 + 4]); const n = nline({ min: 0, max: 48, step: 4, lab: 8, x0: 30, x1: 560, y: 130, jumps: J, ring: [24, 48], cross: [18], fs: 16 }); s += n.s; }
    s += verdict([['24 ÷ 4 = 6', 'True', k >= 2], ['18 ÷ 4 = 4', 'False', k >= 4], ['48 ÷ 4 = 12', 'True', k >= 5]], 290);
    return svg(s); };
  const q = a => `Circle True or False for each one. <span class="nw"><b>24</b> ÷ <b>4</b> = <b>6</b> True False</span> <span class="nw"><b>18</b> ÷ <b>4</b> = <b>4</b> True False</span> <span class="nw"><b>48</b> ÷ <b>4</b> = <b>12</b> True False</span>`;
  S.q1 = { file: 'q1-last-line-several-answers.png', title: 'Q1 The last line when a problem has more than one answer (G2 Divide by 4, You Do 6)', today: 'q1', sub: 'option A: one check and one verdict per item, the So line lists them all',
    note: 'main, last step: "So it is true:" for all three, but 18 ÷ 4 = 4 is false (PR 31 now says "True. False. True." but still works out only 24)',
    goal: 'Goal: decide True or False for each one', q, steps, frames: [[4, pic(4), 'Step 4 of 6: each item gets its own check and verdict; 18 is not on the 4s line'], [7, pic(5), 'Last step: all three ringed, one So line with each verdict next to its sentence']] };
}

/* Q2: multiplication facts 0-12 (G4 Short division, Warm-up 1: 7 x 8) */
{
  const steps = [['wr', `We count in ${b('8')}s, ${b('7')} times.`], ['wr', `${b('8, 16, 24, 32, 40')}. That is 5 jumps.`], ['wr', `${b('48, 56')}. That is 7 jumps.`], ['wr', `So ${b('7 × 8')} = ${ba('56')}.`]];
  const pic = k => { const J = []; for (let i = 0; i < (k >= 3 ? 7 : 5); i++) J.push([i * 8, i * 8 + 8]); const n = nline({ min: 0, max: 64, step: 8, lab: 8, x0: 40, x1: 550, y: 230, jumps: J, ring: k >= 3 ? [56] : [], muted: k >= 3 ? 5 : 0, fs: 18 });
    let s = n.s; s += T(295, 330, k >= 3 ? '7 jumps of 8 land on 56' : '5 jumps of 8 land on 40', 21, 400, GREY); return svg(s); };
  const arr = () => { let s = ''; const x0 = 120, y0 = 40, d = 34;
    for (let r = 0; r < 7; r++) for (let c = 0; c < 8; c++) s += C(x0 + c * d, y0 + r * d + (r >= 5 ? 16 : 0), 12, r < 5 ? '#90CAF9' : '#FFCC80', r < 5 ? '#1565C0' : '#B45309', 1.5);
    s += L(x0 - 30, y0 + 5 * d - 9, x0 + 8 * d, y0 + 5 * d - 9, RED, 3, 'stroke-dasharray="8 6"');
    s += T(x0 + 8 * d + 10, y0 + 2 * d + 6, '5 × 8 = 40', 22, 700, '#1565C0', 'start') + T(x0 + 8 * d + 10, y0 + 5.5 * d + 22, '2 × 8 = 16', 22, 700, '#B45309', 'start');
    s += T(295, 345, `40 + 16 = <tspan fill="${BLUE}">56</tspan>`, 30, 700, INK); return svg(s); };
  const stepsB = [['wr', `Make ${b('7')} rows of ${b('8')}.`], ['wr', `Split after 5 rows.`], ['wr', `${b('5 × 8 = 40')}.`], ['wr', `${b('2 × 8 = 16')}.`], ['wr', `${b('40 + 16 = 56')}.`], ['wr', `So ${b('7 × 8')} = ${ba('56')}.`]];
  const q = a => `<b>7</b> × <b>8</b> = ${AB(a)}`;
  S.q2 = { ans: '56', file: 'q2-times-table-facts.png', title: 'Q2 Times table facts 0 to 12 (G4 Short division, Warm-up 1: 7 × 8)', today: 'q2b', sub: 'A: skip count on a number line; B: split the array into facts we know',
    note: 'main, step 2: 7 groups of 8 dots, the 7th group falls under the row with no ring; the step says "Say the 8s or use a fact you know"',
    goal: 'Goal: find 7 × 8', q, steps, frames: [[3, pic(3), 'Option A (recommended for Warm-up and Check facts): count in 8s on a number line, one numbered jump per 8'], [7, arr(), 'Option B (for times table lessons that teach it): the array split into 5 × 8 and 2 × 8']], stepsByFrame: [steps, stepsB] };
}

/* Q3: division facts, grouping (G2 Divide by 4, We Do 2) */
{
  const steps = [['wr', `${b('20')} muffins. ${b('4')} fit in 1 box.`], ['wr', `Ring ${b('4')} muffins. That is 1 box.`], ['wr', `Keep ringing 4s. Count the boxes: ${b('5')}.`], ['wr', `Check: count in 4s to 20. 5 jumps.`], ['wr', `So ${b('20 ÷ 4')} = ${ba('5')}. We need ${ba('5')} boxes.`]];
  const pic = (rings, line) => { let s = ''; const gx = i => 30 + i * 110;
    for (let g = 0; g < 5; g++) { for (let j = 0; j < 4; j++) s += C(gx(g) + 30 + (j % 2) * 36, 70 + Math.floor(j / 2) * 36, 15, OR.dot, OR.dk, 2);
      if (g < rings) { s += R(gx(g) + 4, 40, 88, 98, 'none', g === rings - 1 && !line ? BLUE : '#6B7280', 3, 20); s += T(gx(g) + 48, 168, `box ${g + 1}`, 18, 700, g === rings - 1 && !line ? BLUE : GREY); } }
    if (line) { const J = []; for (let i = 0; i < 5; i++) J.push([i * 4, i * 4 + 4]); s += nline({ min: 0, max: 20, step: 2, lab: 4, x0: 50, x1: 540, y: 300, jumps: J, ring: [20] }).s; }
    return svg(s); };
  const q = a => `<b>20</b> muffins. <b>4</b> muffins fit in <b>1</b> box. Find how many boxes. ${AB(a)} boxes <span class="nw"><b>20</b> ÷ <b>4</b> = ${AB(a)}</span>`;
  S.q3 = { ans: '5', file: 'q3-division-facts-share-or-group.png', title: 'Q3 Division facts: sharing or grouping (G2 Divide by 4, We Do 2)', today: 'q3', sub: 'option A: follow the story (here "4 fit in 1 box" = groups of 4)',
    note: 'main, step 2: a jump of 4 from 20, the 4 under the line boxed in gold for no reason; nothing counts the boxes',
    goal: 'Goal: find how many boxes', q, steps, frames: [[2, pic(1, false), 'Step 2 of 5: the muffins themselves, one ring per box'], [6, pic(5, true), 'Last step: 5 rings, 5 boxes, then the check on a number line in 4s']] };
}

/* Q4: long division with DMSB (G5 Introduction to long division, I Do 2: 589 / 19) */
{
  const steps = [['wr', `${b('D')}ivide: 58 ÷ 19 is 3. Write 3.`], ['wr', `${b('M')}ultiply: 19 × 3 = 57.`], ['wr', `${b('S')}ubtract: 58 − 57 = 1.`], ['wr', `${b('B')}ring down the 9: 19.`],
    ['wr', `${b('D')}ivide: 19 ÷ 19 is 1. Write 1.`], ['wr', `${b('M')}ultiply and ${b('S')}ubtract: 19 − 19 = 0.`], ['wr', `So ${b('589 ÷ 19')} = ${ba('31')}.`]];
  const DM = [['D', 'Divide', '÷'], ['M', 'Multiply', '×'], ['S', 'Subtract', '−'], ['B', 'Bring down', '↓']];
  const pic = k => { let s = ''; const on = k > 7 ? -1 : [0, 1, 2, 3, 0, 2][k - 1];
    DM.forEach(([l, w, ic], i) => { const x = 20 + i * 140, lit = i === on; s += R(x, 14, 128, 58, lit ? '#E8F0FB' : '#fff', lit ? BLUE : '#D6DFEC', lit ? 3 : 2, 12);
      s += T(x + 26, 54, l, 30, 700, lit ? BLUE : GREY) + T(x + 82, 40, ic, 22, 700, lit ? BLUE : GREY) + T(x + 82, 62, w, 14, 700, lit ? BLUE : GREY); });
    const cx = n => 300 + n * 46, row = r => 150 + r * 50, D = (c, r, t, col = INK) => T(cx(c), row(r), t, 34, 700, col);
    // divisor and bracket
    s += T(250, row(1), '19', 34, 700, INK, 'end') + L(262, row(1) - 36, 262, row(1) + 10, INK, 3) + L(262, row(1) - 36, cx(2) + 26, row(1) - 36, INK, 3);
    D(0, 1); s += D(0, 1, '5') + D(1, 1, '8') + D(2, 1, '9');
    if (k >= 1) s += D(1, 0, '3', BLUE);
    if (k >= 2) s += D(0, 2, '5', k === 2 ? BLUE : INK) + D(1, 2, '7', k === 2 ? BLUE : INK) + T(cx(0) - 34, row(2), '−', 30, 700, INK);
    if (k >= 3) s += L(cx(0) - 22, row(2) + 14, cx(1) + 22, row(2) + 14, INK, 2.5) + D(1, 3, '1', k === 3 ? BLUE : INK);
    if (k >= 4) s += D(2, 3, '9', k === 4 ? BLUE : INK) + `<path d="M${cx(2)},${row(1) + 12} L${cx(2)},${row(3) - 36}" stroke="${BLUE}" stroke-width="2.5" marker-end="url(#aB)"/>`;
    if (k >= 5) s += D(2, 0, '1', BLUE);
    if (k >= 6) s += D(1, 4, '1') + D(2, 4, '9') + T(cx(1) - 34, row(4), '−', 30, 700, INK) + L(cx(1) - 22, row(4) + 14, cx(2) + 22, row(4) + 14, INK, 2.5) + D(2, 5, '0', BLUE);
    // multiples of 19 (given on the card)
    s += T(500, 120, 'multiples of 19', 15, 700, GREY); ['19', '38', '57', '76'].forEach((m, i) => { const lit = m === '57' && k >= 1 && k <= 2; s += T(500, 150 + i * 30, `${i + 1} × 19 = ${m}`, 18, lit ? 700 : 400, lit ? BLUE : GREY); });
    return svg(s, '0 0 590 440'); };
  const q = a => `Find <b>589</b> ÷ <b>19</b>. Use the multiples of <b>19</b>.${a ? ' 589 ÷ 19 = ' + AB(a) : ''}`;
  S.q4 = { ans: '31', file: 'q4-long-division-dmsb.png', title: 'Q4 Long division with D M S B (G5 Introduction to long division, I Do 2: 589 ÷ 19)', today: 'q4', sub: 'option A: a D M S B strip (letter, word, sign) above the written method, one move per step',
    note: 'main, step 3: the whole worked answer (31, the 0) shows before the steps get there; the 1 of 19 is ringed, not the 1 left over; letters with no words',
    goal: 'Goal: find 589 ÷ 19', q, steps, frames: [[3, pic(3), 'Step 3 of 7: S is lit; the method is written as the steps go, nothing early'], [8, pic(8), 'Last step: the full method, 31 in blue, all 7 steps listed']] };
}

/* Q5: K-3 order: L5 Write it steps built together with L6 Make it / See it (G2 Divide by 4, I Do 1) */
{
  const steps = [['mk', `Count out ${b('12')} counters. They are the cakes.`], ['mk', `Put out ${b('4')} plates. Deal 1 to each plate, round and round.`], ['se', `Draw a bar for ${b('12')}. Split it into ${b('4')} equal parts.`],
    ['wr', `Each part is ${b('3')}. ${b('12 ÷ 4 = 3')}.`], ['wr', `So each plate has ${ba('3')} cakes.`]];
  const plates = () => { let s = ''; for (let p = 0; p < 4; p++) { const cx = 85 + p * 140; s += `<ellipse cx="${cx}" cy="190" rx="62" ry="44" fill="#F3F4F6" stroke="#9CA3AF" stroke-width="2.5"/>`;
      for (let j = 0; j < 3; j++) s += C(cx - 26 + j * 26, 190, 11, '#E05252', '#B91C1C', 1.5); s += T(cx, 262, `plate ${p + 1}`, 17, 700, GREY); }
    s += T(295, 330, 'dealt round and round: 3 on each plate', 20, 400, GREY); return svg(s); };
  const bar = () => { let s = ''; const x0 = 60, w = 470, y = 130; s += R(x0, y - 60, w, 50, '#ECEFF3', INK, 2.5) + T(x0 + w / 2, y - 26, '12', 28, 700, INK);
    for (let i = 0; i < 4; i++) s += R(x0 + i * w / 4, y, w / 4, 70, '#E8F0FB', INK, 2.5) + T(x0 + i * w / 4 + w / 8, y + 46, '3', 32, 700, BLUE);
    s += T(295, 290, `12 ÷ 4 = <tspan fill="${BLUE}">3</tspan>`, 32, 700, INK); return svg(s); };
  const q = a => `Share <b>12</b> cakes onto <b>4</b> plates. Each plate has ${AB(a)} cakes. <span class="nw"><b>12</b> ÷ <b>4</b> = ${AB(a)}</span>`;
  S.q5 = { ans: '3', file: 'q5-k3-one-pass-with-L6.png', title: 'Q5 K to G3: rebuild each problem once, Make it and See it (L6) with the L5 Write it (G2 Divide by 4, I Do 1)', today: 'q5', sub: 'option A: one pass per L6 type; L5 writes the Write it steps in the same pass',
    note: 'main, step 2: the card\'s 4 plates with all 12 cakes already on them; the step says deal round and round but nothing moves; no answer line',
    goal: 'Goal: find how many cakes on each plate', q, steps, frames: [[2, plates(), 'Make it, step 2 of 5: counters dealt onto 4 plates (teacher-led)'], [6, bar(), 'Last step: Make it, See it, Write it in one list; the Write it lines are the L5 rewrite']] };
}
module.exports = S;
