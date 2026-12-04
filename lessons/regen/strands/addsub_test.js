// Independent solvers for the Addition and Subtraction strand (run by lessons/regen/strands_test.js).
// Each one works the answer out from the prompt, the frame and the picture only, and counts the drawing.
'use strict';
const MINUS = '−';
const calc = (a, op, b) => (op === '+' ? a + b : a - b);
const n = (s) => Number(String(s).replace(/,/g, ''));
const nd = (x) => String(Math.abs(x)).length;
const texts = (svg) => [...String(svg).matchAll(/<text[^>]*>([^<]*)<\/text>/g)].map((m) => m[1]);
const countRe = (svg, re) => (String(svg).match(re) || []).length;
const RED = /<circle[^>]*fill="#e63946"/g, YEL = /<circle[^>]*fill="#ffd23f"/g, XS = /<g data-x="1">/g;
const NUM = '([\\d,]+)';

module.exports = {
  strand: 'addsub',
  solve: {
    addsub_objects(p, H) {
      const f = p.frame;
      let m = new RegExp('^' + NUM + ' (\\+|−) ' + NUM + ' = \\[\\]$').exec(f), a, b, op;
      if (m) { a = n(m[1]); op = m[2]; b = n(m[3]); }
      else if ((m = /^(\d+) and (\d+) more$/.exec(f))) { a = +m[1]; b = +m[2]; op = '+'; }
      else { m = /^(\d+), take away (\d+)$/.exec(f); a = +m[1]; b = +m[2]; op = MINUS; }
      const red = H.countFill(p.picture, RED), yel = H.countFill(p.picture, YEL), xs = H.countFill(p.picture, XS);
      if (op === '+') H.ok(red === a && yel === b && xs === 0, 'addsub_objects: picture shows both parts');
      else H.ok(red === a && yel === 0 && xs === b, 'addsub_objects: picture shows the whole and the ones taken away');
      H.ok(p.prompt === (op === '+' ? 'How many in all?' : 'How many are left?'), 'addsub_objects: the question verb matches');
      const ans = op === '+' ? red + yel : red - xs, whole = op === '+' ? a + b : a;
      const cross = op === '+' ? a < 10 && whole > 10 : a > 10 && ans < 10;
      return { answer: [String(ans)], score: [[3, 5, 10, 20].findIndex((x) => whole <= x), cross ? 1 : 0] };
    },
    addsub_bond(p, H) {
      const m = /^([\d,]+|\[\]) \+ ([\d,]+|\[\]) = ([\d,]+)$/.exec(p.frame), w = n(m[3]), known = m[1] === '[]' ? n(m[2]) : n(m[1]);
      const tx = (name) => texts(H.part(p.picture, name))[0];
      H.ok(tx('whole') === H.fmt(w), 'addsub_bond: the whole circle shows the whole');
      H.ok(tx('part1') === (m[1] === '[]' ? '?' : m[1]) && tx('part2') === (m[2] === '[]' ? '?' : m[2]), 'addsub_bond: the parts match the number sentence');
      const bucket = w <= 5 ? 0 : w <= 9 ? 1 : w === 10 ? 2 : w <= 20 ? 3 : w <= 100 ? 4 : 5;
      return { answer: [H.fmt(w - known)], score: [bucket, w === 100 && known % 10 ? 1 : 0] };
    },
    addsub_numberline(p, H) {
      const m = /^([\d,]+) (\+|−) (\d+) = \[\]$/.exec(p.frame), a = n(m[1]), op = m[2], b = +m[3];
      const svg = p.picture;
      const labels = [...svg.matchAll(/<text x="([\d.]+)"[^>]*>([\d,]+)<\/text>/g)].map((x) => ({ x: +x[1], v: n(x[2]) }));
      const l0 = labels[0], l1 = labels[labels.length - 1], val = (x) => l0.v + (x - l0.x) * (l1.v - l0.v) / (l1.x - l0.x);
      const unit = (l1.x - l0.x) / (l1.v - l0.v);
      const ticks = [...svg.matchAll(/<line x1="([\d.]+)" y1="[\d.]+" x2="\1" y2="[\d.]+" stroke="#222"/g)].length;
      H.ok(ticks === l1.v - l0.v + 1, 'addsub_numberline: one tick for each number');
      const sx = +/<g data-part="start"><circle cx="([\d.]+)"/.exec(svg)[1];
      H.ok(Math.abs(val(sx) - a) < 0.02, 'addsub_numberline: the dot is on the start number'); // positions are rounded to 0.01 px
      const hops = [...svg.matchAll(/<g data-part="hop"><path d="M([\d.]+) [\d.]+ Q[\d. ]+ ([\d.]+) [\d.]+"[^>]*\/><polygon points="[\d.,]+ [\d.,]+ ([\d.]+),/g)].map((x) => ({ a: +x[1], b: +x[2], tip: +x[3] }));
      H.ok(hops.length === b, 'addsub_numberline: one hop for each 1');
      const dir = op === '+' ? 1 : -1;
      let at = a, okHops = true;
      hops.forEach((h) => {
        if (Math.abs(val(h.a) - at) > 0.2 || Math.round(val(h.b)) !== at + dir || Math.abs(h.b - h.tip) > 1e-6) okHops = false;
        if (Math.abs(h.a - h.b) >= unit) okHops = false; // a visible gap between hops
        at += dir;
      });
      H.ok(okHops, 'addsub_numberline: hops of 1 from the start, arrow tips on the hop ends');
      H.ok(at === calc(a, op, b) && at >= l0.v && at <= l1.v, 'addsub_numberline: the landing is on the line');
      const lo = Math.min(a, at), hi = Math.max(a, at), cross = Math.floor(lo / 10) !== Math.floor(hi / 10) && hi % 10 !== 0;
      return { answer: [H.fmt(at)], score: [hi <= 10 ? 0 : hi <= 20 ? 1 : hi <= 99 ? 2 : hi <= 999 ? 3 : 4, cross ? 1 : 0] };
    },
    addsub_tens(p, H) {
      const m = new RegExp('^Find ' + NUM + ' (\\+|−) ' + NUM + '\\.$').exec(p.prompt), a = n(m[1]), op = m[2], b = n(m[3]);
      H.ok(/^[1-9]0*$/.test(String(b)), 'addsub_tens: a number of 1s, 10s or 100s');
      if (p.picture) H.ok(H.readBlocks(p.picture) === a, 'addsub_tens: the blocks show the start number');
      const k = String(b).length - 1, dm = +String(b)[0], d = Math.floor(a / Math.pow(10, k)) % 10;
      const cross = op === '+' ? d + dm >= 10 : d < dm;
      return { answer: [H.fmt(calc(a, op, b))], score: [cross ? 1 : 0, nd(a), dm > 3 ? 1 : 0] };
    },
    addsub_column(p, H) {
      const m = new RegExp('^Work out ' + NUM + ' (\\+|−) ' + NUM + '\\.$').exec(p.prompt), a = n(m[1]), op = m[2], b = n(m[3]);
      H.ok(texts(H.part(p.picture, 'top')).join('') === String(a) && texts(H.part(p.picture, 'bottom')).join('') === String(b), 'addsub_column: the columns show both numbers');
      H.ok(texts(H.part(p.picture, 'op'))[0] === op, 'addsub_column: the sign in the columns');
      let ex = 0, carry = 0;
      for (let k = 0; k < Math.max(nd(a), nd(b)); k++) {
        const x = Math.floor(a / 10 ** k) % 10, y = Math.floor(b / 10 ** k) % 10;
        carry = op === '+' ? (x + y + carry >= 10 ? 1 : 0) : (x - carry < y ? 1 : 0); ex += carry;
      }
      const ans = calc(a, op, b);
      H.ok(ans > 0, 'addsub_column: a positive answer');
      return { answer: [H.fmt(ans)], score: [nd(Math.max(a, b)), Math.min(ex, 2)] };
    },
    addsub_missing(p, H) {
      const f = p.frame.replace(/,/g, ''), w = (t) => (t === '[]' ? null : +t);
      const m = /^(\d+|\[\]) (\+|−) (\d+|\[\]) = (\d+)$/.exec(f), x = w(m[1]), op = m[2], y = w(m[3]), z = +m[4];
      let ans, whole, parts;
      if (op === '+') { ans = x == null ? z - y : z - x; whole = z; parts = [x == null ? ans : x, y == null ? ans : y]; }
      else if (x == null) { ans = y + z; whole = ans; parts = [y, z]; }
      else { ans = x - z; whole = x; parts = [ans, z]; }
      // the bar model: labels and widths match the numbers
      const bar = (name) => { const g = H.part(p.picture, name); return { w: +/width="([\d.]+)"/.exec(g)[1], t: texts(g)[0] }; };
      const W = bar('whole'), P1 = bar('p1'), P2 = bar('p2');
      H.ok(Math.abs(P1.w + P2.w - W.w) < 0.05, 'addsub_missing: the parts fill the whole bar');
      H.ok(Math.abs(P1.w / W.w - parts[0] / whole) < 0.002 && Math.abs(P2.w / W.w - parts[1] / whole) < 0.002, 'addsub_missing: bar lengths match the numbers');
      const shown = [W.t, P1.t, P2.t].filter((t) => t !== '?').map(n).sort((a, b) => a - b);
      const want = [whole, parts[0], parts[1]].filter((v) => v !== ans || [whole, parts[0], parts[1]].filter((u) => u === ans).length > 1).sort((a, b) => a - b);
      H.ok([W.t, P1.t, P2.t].filter((t) => t === '?').length === 1 && JSON.stringify(shown) === JSON.stringify(want.slice(0, 2)), 'addsub_missing: the bar shows the known numbers and one ?');
      const D = nd(whole), u = 10 ** (D - 1);
      const kind = D === 1 ? 0 : D === 2 && whole <= 20 ? 0 : whole % u === 0 && parts.every((v) => v % u === 0) ? 1 : 2;
      return { answer: [H.fmt(ans)], score: [D, kind] };
    },
    addsub_compare(p, H) {
      const m = new RegExp('^' + NUM + ' (\\+|−) ' + NUM + ' \\[\\] ' + NUM + ' (\\+|−) ' + NUM + '$').exec(p.frame);
      const L = [n(m[1]), m[2], n(m[3])], R = [n(m[4]), m[5], n(m[6])], lv = calc(...L), rv = calc(...R);
      if (p.picture) {
        const side = (name, s) => { const g = H.part(p.picture, name), red = H.countFill(g, /<rect[^>]*fill="#e63946"/g), yel = H.countFill(g, /<rect[^>]*fill="#ffd23f"/g), xs = H.countFill(g, XS);
          return s[1] === '+' ? red === s[0] && yel === s[2] && !xs : red === s[0] && xs === s[2] && !yel; };
        H.ok(side('left', L) && side('right', R), 'addsub_compare: the cube trains match both sides');
      }
      const big = Math.max(L[0], L[2], R[0], R[2]);
      const shared = L[1] === R[1] && L[0] === R[0] || L[1] === '+' && R[1] === '+' && [L[0], L[2]].some((v) => v === R[0] || v === R[2]);
      return { answer: [lv > rv ? '>' : lv < rv ? '<' : '='], score: [big <= 5 ? 0 : big <= 10 ? 1 : big <= 19 ? 2 : nd(big) + 1, shared ? 1 : 0] };
    },
    addsub_three(p) {
      const nums = p.frame.replace(' = []', '').split(' + ').map(Number);
      let bond = false;
      for (let i = 0; i < nums.length; i++) for (let j = i + 1; j < nums.length; j++) if ((nums[i] + nums[j]) % 10 === 0) bond = true;
      const d = Math.max(...nums.map(nd)), hard = d === 1 ? !bond : nums.some((x) => x % 10);
      return { answer: [String(nums.reduce((a, b) => a + b))], score: [d, nums.length, hard ? 1 : 0] };
    },
    addsub_double(p, H) {
      const m = /^(\d+) \+ (\d+) = \[\]$/.exec(p.frame), a = +m[1];
      H.ok(+m[2] === a, 'addsub_double: both numbers the same');
      if (p.picture) H.ok(H.countFill(H.part(p.picture, 'left'), RED) === a && H.countFill(H.part(p.picture, 'right'), YEL) === a, 'addsub_double: two equal groups drawn');
      return { answer: [String(2 * a)], score: [[3, 6, 10, 20, 99].findIndex((x) => a <= x)] };
    }
  },
  params: {
    addsub_objects: [{ op: '+' }, { op: '−' }],
    addsub_numberline: [{ op: '+' }, { op: '−' }, { op: '+', tier: 5, grades: ['G2'] }, { op: '−', tier: 5, grades: ['G2'] }],
    addsub_bond: [{}, { tier: 5, grades: ['G2'] }],
    addsub_missing: [{}, { tier: 9, grades: ['G4'] }],
    addsub_three: [{}, { tier: 4, grades: ['G2'] }],
    addsub_compare: [{}, { tier: 1, grades: ['G1'] }],
    addsub_tens: [{ op: '+', unit: 1 }, { op: '−', unit: 1 }, { op: '+', unit: 10 }, { op: '−', unit: 10 }, { op: '+', unit: 100, grades: ['G2'] }, { op: '−', unit: 100, grades: ['G2'] }],
    addsub_column: [{ op: '+' }, { op: '−' }, { op: '−', tier: 10, grades: ['G4'] }, { op: '+', tier: 3, grades: ['G3'] }]
  },
  pages: [
    [[{ type: 'addsub_objects', params: { grade: 'K', op: '+' } }, { type: 'addsub_bond', params: { grade: 'K' } }], { count: 8, level: 'mixed' }],
    [[{ type: 'addsub_column', params: { grade: 'G3', op: '−' } }], { count: 10, level: 'same' }],
    [[{ type: 'addsub_numberline', params: { grade: 'G1', op: '−' } }, { type: 'addsub_missing', params: { grade: 'G1' } }, { type: 'addsub_three', params: { grade: 'G1' } }], { count: 9, layout: 'sections' }]
  ]
};
