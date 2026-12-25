// Solvers for the Multiplication and Division round 6 types (Dec 18, night): two-step word problems
// (lessons/regen/strands/multdiv.js, section ROUND 6). Run by the shared runner: node lessons/regen/strands_test.js 60 multdiv
// Each solver works the answer out from the student text only (the story, the prompt and the frame).
'use strict';

const N = (s) => Number(String(s).replace(/,/g, ''));
const NUM = /\d[\d,]*/g;
const nums = (s) => (String(s).match(NUM) || []).map(N);
// the size class of a problem: 0 small facts, 1 times-table facts, 2 one 2-digit number, 3 two or a 3-digit, 4 bigger
const cls = (xs) => { const m = Math.max(...xs), big = xs.filter((x) => x >= 10).length; return m <= 5 ? 0 : m <= 12 && big <= 1 ? 1 : m >= 1000 ? 4 : big <= 1 && m < 100 ? 2 : 3; };

const solve = {
  multdiv_multistep(p, H) {
    const st = String(p.story), pr = String(p.prompt), f = String(p.frame || '');
    let m, ans, sc;
    // ---- a × b, then × c
    if ((m = /^A pack has (\d+) [a-z ]+\. A box holds (\d+) packs\. A shop orders (\d+) boxes\.$/.exec(st))
      || (m = /^[A-Z][a-z]+ come in boxes of (\d+) rows of (\d+)\.$/.exec(st))
      || (m = /^The [a-z]+ has (\d+) [a-z]+\. Each [a-z]+ has (\d+) [a-z]+\. Each [a-z]+ has (\d+) [a-z]+\.$/.exec(st))
      || (m = /^A [a-z]+ has (\d+) rows of (\d+) [a-z]+\. Each [a-z]+ costs QR (\d+)\.$/.exec(st))) {
      const a = +m[1], b = +m[2], c = m[3] ? +m[3] : +/in (\d+) boxes\.$/.exec(pr)[1], ab = a * b, abc = ab * c;
      if (/= n, n = \[\]/.test(f)) { H.ok(new RegExp('^' + a + ' × ' + b + ' = n, n = \\[\\]\\nn × ' + c + ' = \\[\\]$').test(f), 'multistep: the n frame'); ans = [ab, abc]; }
      else if (/^\d+ × \d+ × \d+ = \[\]/.test(f)) ans = [abc];
      else if (/^\d+ × \d+ = \[\]/.test(f)) ans = [ab, ab, abc];
      else ans = [abc];
      sc = c <= 5 && Math.max(a, b) <= 5 ? 0 : Math.max(a, b, c) <= 9 ? 1 : Math.max(a, b) <= 9 ? 2 : a <= 30 ? 3 : 4;
    } else if ((m = /^(\d+) packs of (\d+) [a-z]+ are shared between (\d+) people\.$/.exec(st))
      || (m = /^(\d+) machines make [a-z]+\. Each machine makes ([\d,]+) [a-z]+\. The [a-z]+ are packed into (\d+) boxes equally\.$/.exec(st))) {
      // ---- a × b, then shared into d
      const a = +m[1], b = N(m[2]), d = +m[3], ab = a * b;
      H.ok(ab % d === 0, 'multistep: the share is exact');
      ans = /n = \[\]/.test(f) ? [ab, ab / d] : [ab / d];
      sc = a >= 10 ? 4 : b >= 100 ? 3 : b >= 10 ? 2 : Math.max(a, b, d) <= 5 ? 0 : 1;
    } else if ((m = /^1 [a-z]+ costs QR ([\d,]+)\. [A-Z][a-z]+ buys (\d+) [a-z]+\. [A-Z][a-z]+ pays with QR ([\d,]+)\.$/.exec(st))
      || (m = /^A school buys (\d+) [a-z]+ at QR ([\d,]+) each\. It pays with QR ([\d,]+)\.$/.exec(st))) {
      // ---- the change
      const school = /^A school/.test(st), price = N(school ? m[2] : m[1]), k = N(school ? m[1] : m[2]), paid = N(m[3]);
      H.ok(paid > k * price, 'multistep: the money paid is more than the cost');
      ans = [paid - k * price];
      sc = price <= 5 ? 0 : price <= 12 ? 1 : price <= 99 ? 2 : price <= 999 ? 3 : 4;
    } else if ((m = /^(\d+) [a-z]+ (?:raise|collect) QR (\d+) each\. (\d+) [a-z]+ (?:raise|collect) QR (\d+) each\.$/.exec(st))
      || (m = /^A class buys (\d+) [a-z]+ at QR (\d+) each\. Then it buys (\d+) [a-z]+ at QR (\d+) each\.$/.exec(st))) {
      // ---- two products, added
      const [a, pp, b, q] = m.slice(1, 5).map(Number);
      ans = [a * pp + b * q];
      sc = pp <= 9 ? 1 : Math.max(a, b) <= 9 ? 2 : Math.max(a, b) <= 20 ? 3 : 4;
    } else if ((m = /^A school pays QR ([\d,]+) for (\d+) [a-z]+\.(?: Each [a-z]+ costs the same\.| It buys (\d+) more [a-z]+ at the same price\.)$/.exec(st))) {
      // ---- the price of 1, then of k
      const T = N(m[1]), n = +m[2], k = m[3] ? +m[3] : +/the cost of (\d+) [a-z]+\.$/.exec(pr)[1], u = T / n;
      H.ok(Number.isInteger(u), 'multistep: the price of 1 is whole');
      ans = /^1 [a-z]+: QR \[\]/.test(f) ? [u, u * k] : [u, u, u * k];
      sc = n >= 10 ? 4 : u >= 100 ? 3 : u >= 13 ? 2 : 1;
    } else if ((m = /^A (?:parking lot|movie theater) has (\d+) rows of (\d+) [a-z]+\. ([\d,]+) [a-z ]+\.$/.exec(st))) {
      // ---- rows × seats, then the empty ones
      const a = +m[1], b = +m[2], t = a * b, full = N(m[3]);
      H.ok(full < t, 'multistep: fewer full than all');
      ans = [t, t - full];
      sc = a >= 100 ? 4 : b >= 10 ? 3 : 2;
    } else if ((m = /^([A-Z][a-z]+) has (\d+) [a-z]+ of (\d+) [a-z]+\. ([A-Z][a-z]+) has (\d+) [a-z]+ of (\d+) [a-z]+\.$/.exec(st))
      || (m = /^([A-Z][a-z]+): (\d+) [a-z]+, (\d+) [a-z]+\. ([A-Z][a-z]+): (\d+) [a-z]+, (\d+) [a-z]+\.$/.exec(st))) {
      // ---- who has more: circle the name
      const x = +m[2] * +m[3], y = +m[5] * +m[6], who = x > y ? m[1] : m[4];
      H.ok(x !== y && m[1] !== m[4], 'multistep: two names, not equal');
      const right = p.choices.items.indexOf(who);
      H.ok(right >= 0 && p.choices.items.length === 2, 'multistep: both names to circle');
      const xs = [m[2], m[3], m[5], m[6]].map(Number);
      return { answer: [who], right, score: [Math.max(...xs) <= 5 || xs.every((z) => [2, 3, 4, 5, 10].includes(z)) ? 0 : Math.max(...xs) <= 9 ? 1 : Math.min(+m[2], +m[5]) >= 10 ? 3 : 2] };
    } else if ((m = /^Pencils come in sets of (\d+)\. There are (\d+) children\. The teacher has (\d+) sets\.$/.exec(st))
      || (m = /^A bottle holds (\d+) liters of juice\. [A-Z][a-z]+ needs (\d+) liters\. [A-Z][a-z]+ has (\d+) bottles\.$/.exec(st))) {
      // ---- is it enough: Yes or No
      const k = +m[1], need = +m[2], n = +m[3], ok = n * k >= need, right = ok ? 0 : 1;
      H.ok(p.choices.items[right] === (ok ? 'Yes' : 'No'), 'multistep: Yes and No in order');
      return { answer: [ok ? 'Yes' : 'No'], right, score: [n >= 10 ? 2 : [2, 5, 10].includes(k) ? 0 : 1] };
    } else if ((m = /^A box of (\d+) cakes costs QR (\d+)\. [A-Z][a-z]+ needs ([\d,]+) cakes\.$/.exec(st))
      || (m = /^Balloons come in packs of (\d+)\. 1 pack costs QR (\d+)\. [A-Z][a-z]+ needs ([\d,]+) balloons\.$/.exec(st))) {
      // ---- packs for all (round up), then the cost
      const k = +m[1], price = +m[2], need = N(m[3]), q = Math.floor(need / k), r = need % k;
      H.ok(r > 0, 'multistep: some are left over');
      ans = / r \[\]/.test(f) ? [q, r, q + 1, (q + 1) * price] : [(q + 1) * price];
      sc = k >= 10 ? (need >= 1000 ? 4 : 3) : need <= 60 ? 1 : 2;
    }
    H.ok(ans, 'multistep: a story the solver knows: ' + st);
    void cls; void nums;
    return { answer: ans.map(H.fmt), score: [sc] };
  }
};

solve.multdiv_repadd = function (p, H) {
  const f = String(p.frame), pr = String(p.prompt), first = f.split('\n')[0];
  const m = /^((?:\d+ \+ )+\d+) = /.exec(first);
  H.ok(m, 'repadd: an addition of equal numbers');
  const parts = m[1].split(' + ').map(Number), k = parts[0], n = parts.length, t = n * k;
  H.ok(parts.every((x) => x === k), 'repadd: the numbers added are all the same');
  if (/\[PIC\]|data-part="row"/.test(p.picture || '')) H.ok((String(p.picture).match(/data-part="row"/g) || []).length === n, 'repadd: the array has a row for each number added');
  let ans;
  if (/^Write as a multiplication\.$/.test(pr)) ans = [n];
  else if (/\n\[\] × \d+ = \[\]$/.test(f)) ans = [t, n, t];
  else if (/\n(\d+) × (\d+) = \[\]$/.test(f)) { const q = /\n(\d+) × (\d+) = \[\]$/.exec(f); H.ok(+q[1] === n && +q[2] === k, 'repadd: the rows and the number in each'); ans = [t, t]; }
  else ans = [t];
  return { answer: ans.map(String), score: [[2, 5, 10].includes(k) ? (n <= 2 ? -1 : 0) : k <= 4 ? 1 : 2] };
};
solve.multdiv_placediv = function (p, H) {
  const pr = String(p.prompt), f = String(p.frame);
  const m = /^Find ([\d,]+) ÷ (\d)[.,]/.exec(pr);
  H.ok(m, 'placediv: a division');
  const a = N(m[1]), b = +m[2], q = a / b, s = String(a);
  H.ok(Number.isInteger(q), 'placediv: it divides exactly');
  if (/one place at a time/.test(pr)) {
    H.ok(s.split('').every((d) => d % b === 0), 'placediv: every place divides with none left over');
    return { answer: s.split('').map((d) => String(d / b)).concat([H.fmt(q)]), score: [s.length - 3, b] };
  }
  const at = /hundreds/.test(pr) ? 2 : 1, dig = Math.floor(q / Math.pow(10, at)) % 10;
  H.ok(f.indexOf('In the ' + (at === 2 ? 'hundreds' : 'tens') + ' place I write []') === 0, 'placediv: the place asked');
  return { answer: [String(dig), H.fmt(q)], score: [s.length - 3, b] };
};

const params = {
  multdiv_multistep: [{ form: 'mulmul', ctx: 'packbox', fr: 'n' }, { form: 'mulmul', ctx: 'rows', fr: 'two' }, { form: 'mulmul', ctx: 'shelves', fr: 'three' }, { form: 'mulmul', ctx: 'tiles', fr: 'cost' },
    { form: 'muldiv', ctx: 'share', fr: 'n' }, { form: 'muldiv', ctx: 'machines' }, { form: 'change', ctx: 'buy' }, { form: 'change', ctx: 'school' },
    { form: 'sum', ctx: 'raise' }, { form: 'sum', ctx: 'buy2' }, { form: 'divmul', ctx: 'balls' }, { form: 'divmul', ctx: 'laptops' }, { form: 'empty', ctx: 'car' }, { form: 'empty', ctx: 'cinema' },
    { form: 'compare', ctx: 'packets' }, { form: 'compare', ctx: 'combos' }, { form: 'enough', ctx: 'pencils' }, { form: 'enough', ctx: 'juice' }, { form: 'upcost', ctx: 'cakes' }, { form: 'upcost', ctx: 'balloons' }],
  multdiv_repadd: [{ form: 'total' }, { form: 'add' }, { form: 'asmul' }, { form: 'both' }, { form: 'read' }, { form: 'groups' }],
  multdiv_placediv: [{ form: 'place' }, { form: 'digit', at: 'hundreds' }, { form: 'digit', at: 'tens' }]
};

const pages = [
  [[{ type: 'multdiv_multistep', params: { grade: 'G4', form: 'mulmul', ctx: 'packbox', fr: 'n' } }], { count: 8, level: 'mixed' }],
  [[{ type: 'multdiv_multistep', params: { grade: 'G2', form: 'compare', ctx: 'packets' } }], { count: 6, level: 'mixed' }]
];

// the school and shop stories have no person in them (A school buys ..., A pack has ...)
module.exports = { strand: 'multdiv6', solve, params, pages, storyNoName: true };
