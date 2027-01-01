// 12 x 12 Check it options (02b). Same Steps frame look as 02.
const { AB, svg } = require('./base.js');
const S = require('./samples.js');
const { check12A, check12B } = S.__ck;
const b = t => `<b>${t}</b>`, ba = t => `<b class="a">${t}</b>`;
const base = [['mk', `Make ${b(12)} rows of ${b(12)} counters.`], ['mk', `Lay a ruler under row ${b(10)}.`], ['se', `Draw the grid. Split it after row ${b(10)}.`],
  ['wr', `${b('10 × 12 = 120')}.`], ['wr', `${b('2 × 12 = 24')}.`], ['wr', `Add ${b('120 + 24')} = ${ba(144)}. So ${b('12 × 12')} = ${ba(144)}.`]];
const q = a => `Split <b>12</b> rows of <b>12</b> into <b>10</b> rows and <b>2</b> rows. <span class="nw">Find <b>12</b> × <b>12</b> = ${AB(a)}</span>`;
const goal = 'Goal: find 12 × 12';
const A = { goal, q, ckStep: 7, steps: [...base, ['ck', `Count up in ${b('12')}s.`]], pic: n => check12A(n) };
// B: n = -1 empty, 0 block of 10, 1 row 11, 2 row 12
const B = { goal, q, ckStep: 7, steps: [...base, ['ck', `Count up in ${b('12')}s from ${b(120)}.`]], pic: n => n < 0 ? svg('') : check12B(n) };
module.exports = { A, B };
