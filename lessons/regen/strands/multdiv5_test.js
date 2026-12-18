// Solvers for the Multiplication and Division round 5 types (Dec 18, evening): circle the number sentence or the
// operation, remainder word problems, groups of 10 (lessons/regen/strands/multdiv.js, section ROUND 5). Run by the
// shared runner: node lessons/regen/strands_test.js 60 multdiv
// Each solver works the answer out from the student text and the picture only.
'use strict';

const N = (s) => Number(String(s).replace(/,/g, ''));
const band = (x, cuts) => { let i = 0; while (i < cuts.length && x > cuts[i]) i++; return i; };
const woCls = (a, b) => (Math.max(a, b) <= 5 ? 0 : Math.min(a, b) >= 6 ? 2 : 1);
const LET = 'ABCD';

const solve = {
  multdiv_whichop(p, H) {
    const pr = String(p.prompt), st = String(p.story || ''), items = p.choices.items;
    let m, right, a, b;
    if ((m = /Share ([\d,]+) into (\d+) equal groups/.exec(pr))) {
      const n = N(m[1]); b = +m[2]; a = n / b;
      right = items.indexOf(H.fmt(n) + ' ÷ ' + b);
      H.ok(Number.isInteger(a), 'multdiv_whichop: the share is exact');
    } else if ((m = /^Circle what (\d+) × (\d+) means\.$/.exec(pr))) {
      a = +m[1]; b = +m[2]; right = items.indexOf(a + ' groups of ' + b);
    } else if ((m = /(\d+) groups of (\d+)\.$/.exec(pr))) {
      a = +m[1]; b = +m[2]; right = items.indexOf(a + ' × ' + b);
    } else if ((m = /^([\d,]+) is (\d+) times as many as (\d+)\. Circle the equation\.$/.exec(pr))) {
      a = +m[2]; b = +m[3]; H.ok(N(m[1]) === a * b, 'multdiv_whichop: times as many is a product');
      // the right equation: the total alone on one side, a × b on the other
      right = items.findIndex((it) => { const q = /^([\d,]+) = (\d+) × (\d+)$/.exec(it); return q && N(q[1]) === +q[2] * +q[3]; });
    } else if (/^Circle × or ÷\.$/.test(pr)) {
      if ((m = /^([\d,]+) [a-z]+ go into (\d+) [a-z]+\. Each [a-z]+ gets the same\./.exec(st))) { a = +m[2]; b = N(m[1]) / a; right = items.indexOf('÷'); }
      else if ((m = /^(\d+) [a-z]+\. (\d+) [a-z]+ in each [a-z]+\./.exec(st))) { a = +m[1]; b = +m[2]; right = items.indexOf('×'); }
    }
    H.ok(right >= 0 && a > 0 && b > 0, 'multdiv_whichop: a question the solver knows, and its right choice is there');
    // exactly one choice is right: no other choice reads the same
    H.ok(items.filter((x) => x === items[right]).length === 1 && new Set(items).size === items.length, 'multdiv_whichop: exactly one right choice');
    const ans = p.choices.style === 'circle' ? items[right] : LET[right];
    return { answer: [ans], right, score: [woCls(a, b)] };
  },
  multdiv_remstory(p, H) {
    const st = String(p.story), pr = String(p.prompt), f = String(p.frame || '');
    // ("1 box holds 18 cookies": the 1 names one box, it is not a number of the problem)
    const nums = (st.replace(/\b1 (?=box|pack|table|ride)/g, '').match(/\d[\d,]*/g) || []).map(N);
    H.ok(nums.length === 2, 'multdiv_remstory: the story gives the things and the size of one group');
    // the things are the bigger number; one group holds the smaller
    const n = Math.max(...nums), k = Math.min(...nums), q = Math.floor(n / k), r = n % k;
    H.ok(r > 0 && q >= 2, 'multdiv_remstory: there is a left over');
    let ans;
    if (/empty seats/.test(pr)) ans = [q, r, q + 1, k - r];
    else if (/needed for all/.test(pr)) {
      if (p.choices) { const i = p.choices.items.indexOf(H.fmt(q + 1)); H.ok(i >= 0 && p.choices.items.length === 3, 'multdiv_remstory: q + 1 is a choice'); return { answer: [LET[i]], right: i, score: score(n, k) }; }
      ans = (/ r \[\]/.test(f) ? [q, r] : []).concat([q + 1]);
    } else if (/can be filled/.test(pr)) ans = [q, r, q];
    else if (/Full [a-z]+: \[\]/.test(f)) ans = [q, r, q, r];
    else ans = [q, r];
    return { answer: ans.map(H.fmt), score: score(n, k) };
  },
  multdiv_tenframes(p, H) {
    const pic = String(p.picture), k = (pic.match(/data-part="ten"/g) || []).length, objs = (pic.match(/data-obj="/g) || []).length;
    H.ok((H.part(pic, 'ten').match(/data-obj="/g) || []).length === 10, 'multdiv_tenframes: the first group has 10');
    H.ok(k >= 1 && objs === 10 * k, 'multdiv_tenframes: each group in the picture has 10');
    return { answer: [String(k), String(10 * k)], score: [band(k, [1, 4, 7])] };
  }
};
function score(n, k) { return [k >= 12 ? (n >= 1000 ? 5 : 4) : n >= 1000 ? 3 : n >= 100 ? 2 : n >= 51 ? 1 : 0]; }

const params = {
  multdiv_whichop: [{}, { kind: 'groups', ops: '+×' , lead: 'Circle {a} groups of {b}.' }, { kind: 'share' }, { kind: 'means' }, { kind: 'op' }, { kind: 'times' }],
  multdiv_remstory: [{}, { kind: 'left', form: 'lab', ctx: 'pencils' }, { kind: 'left', form: 'words', ctx: 'bottles' }, { kind: 'left', form: 'fill', ctx: 'eggs' }, { kind: 'left', ctx: 'sticks' },
    { kind: 'up', ctx: 'cookies' }, { kind: 'up', ctx: 'visitors' }, { kind: 'up', form: 'eq', ctx: 'cookies' }, { kind: 'upc', ctx: 'cupcakes' }, { kind: 'seats', ctx: 'people' }],
  multdiv_tenframes: [{}, { form: 'trays' }, { form: 'groups' }]
};

const pages = [
  [[{ type: 'multdiv_whichop', params: { grade: 'G3', kind: 'groups', ops: '+×−' } }], { count: 8, level: 'mixed' }],
  [[{ type: 'multdiv_remstory', params: { grade: 'G4', kind: 'left', form: 'lab', ctx: 'pencils' } }], { count: 8, level: 'mixed' }],
  [[{ type: 'multdiv_tenframes', params: { grade: 'K', form: 'trays' } }], { count: 6, level: 'mixed' }]
];

module.exports = { strand: 'multdiv5', solve, params, pages };
