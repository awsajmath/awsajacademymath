// Checker for the Multiplication and Division strand (lessons/regen/strands/multdiv.js).
//   node lessons/regen/strands/multdiv_test.js [runs]
// Every answer is worked out here on its own, from the student-facing text and by counting
// the objects drawn in the picture, never from the engine's values. The solvers, the sweep
// (PARAMS) and checkProblem are exported so the shared strand runner can call them.
'use strict';
const R = require('../regen.js');
require('./multdiv.js');

let pass = 0, fail = 0;
const fails = {};
function ok(cond, what) {
  if (cond) { pass++; return true; }
  fail++; fails[what] = (fails[what] || 0) + 1;
  if (fails[what] <= 3) console.log('FAIL', what);
  return false;
}

// ---------------------------------------------------------- independent helpers
const num = (s) => Number(String(s).replace(/,/g, ''));
const digits = (n) => String(Math.floor(Math.abs(n))).length;
function fmt(n) { return Number(n).toLocaleString('en-US', { maximumFractionDigits: 6 }); }
function count(svg, re) { return (String(svg).match(re) || []).length; }
function texts(svg, attr) {
  const re = new RegExp('<text[^>]*' + attr + '[^>]*>([^<]*)</text>', 'g');
  return [...String(svg).matchAll(re)].map((m) => m[1]);
}
// counters by color (circles with a dark outline), plates and boxes
const BLUE = '#2f86d6', RED = '#e04a3a', YEL = '#f2c300', DOT = '#2f6fd1', PLATE = '#fff8e1';
const counters = (svg, col) => count(svg, new RegExp('<circle[^>]*fill="' + col + '"', 'g'));
const plates = (svg) => count(svg, new RegExp('<(circle|rect)[^>]*fill="' + PLATE + '"', 'g'));
function circlesAt(svg, col) {
  return [...String(svg).matchAll(new RegExp('<circle cx="([\\d.]+)" cy="([\\d.]+)"[^>]*fill="' + col + '"', 'g'))].map((m) => [+m[1], +m[2]]);
}
// the i-th <g data-part="NAME"> group of an SVG
function partOf(svg, name, i) {
  const s = String(svg); let at = -1;
  for (let k = 0; k <= i; k++) { at = s.indexOf('<g data-part="' + name + '"', at + 1); if (at < 0) return ''; }
  return s.slice(at, s.indexOf('</g>', at) + 4);
}
const factorsOf = (n) => { const f = []; for (let i = 1; i <= n; i++) if (n % i === 0) f.push(i); return f; };
const aClass = (a) => (a <= 5 ? 0 : a <= 10 ? 1 : 2);
// evaluate an expression with × ÷ + − and ( ) [ ] by a small recursive parser (no eval)
function evaluate(expr) {
  const tk = expr.replace(/[[{]/g, '(').replace(/[\]}]/g, ')').match(/\d+|[()+−×÷]/g);
  let i = 0;
  function factor() { const t = tk[i++]; if (t === '(') { const v = sum(); i++; return v; } return Number(t); }
  function prod() { let v = factor(); while (tk[i] === '×' || tk[i] === '÷') { const o = tk[i++], w = factor(); v = o === '×' ? v * w : v / w; } return v; }
  function sum() { let v = prod(); while (tk[i] === '+' || tk[i] === '−') { const o = tk[i++], w = prod(); v = o === '+' ? v + w : v - w; } return v; }
  return sum();
}
function shortDivExchanges(n, d) {
  const s = String(n); let rem = 0;
  for (let i = 0; i < s.length; i++) { const x = rem * 10 + Number(s[i]); if (i === 0 && x < d) return true; rem = x % d; if (rem && i < s.length - 1) return true; }
  return false;
}

const pcls = (w) => (w <= 20 ? 0 : w <= 40 ? 1 : w <= 72 ? 2 : 3);
const cls = (a) => (a <= 5 ? 0 : a <= 10 ? 1 : 2);
// an array's facts, rows first: rows x columns, columns x rows (then whole / rows, whole / columns)
function arrayFactsSolve(p, four) {
  const pts = circlesAt(p.picture, RED), rows = new Set(pts.map((q) => q[1])).size, cols = new Set(pts.map((q) => q[0])).size, w = pts.length;
  check(rows * cols === w && rows !== cols, 'multdiv_twofacts: a full array, not a square');
  // round 5: one × fact and one ÷ fact (params.mix): rows x columns, then whole / rows
  if (p.frame === '[] × [] = []\n[] ÷ [] = []') return { answer: [rows, cols, w, w, rows, cols].map(String), score: [pcls(w)] };
  check(p.frame === '[] × [] = []\n[] × [] = []' + (four ? '\n[] ÷ [] = []\n[] ÷ [] = []' : ''), 'multdiv_twofacts: one blank fact per line');
  const a = [rows, cols, w, cols, rows, w].concat(four ? [w, rows, w / rows, w, cols, w / cols] : []);
  return { answer: a.map(String), score: [pcls(w)] };
}
// ---------------------------------------------------------- independent solvers
// Each returns { answer: [display strings], score: [difficulty tuple] }
const raw = {
  multdiv_groups(p) {
    const n = plates(p.picture), tot = counters(p.picture, BLUE);
    const m = /^(\d+) groups of (\d+) = \[\]$/.exec(p.frame);
    check(m && +m[1] === n && +m[2] * n === tot, 'multdiv_groups: the picture shows the groups in the frame');
    check(tot % n === 0, 'multdiv_groups: the groups are equal');
    return { answer: [String(tot)], score: [tot] };
  },
  multdiv_array(p) {
    const pts = circlesAt(p.picture, RED), rows = new Set(pts.map((q) => q[1])).size, cols = new Set(pts.map((q) => q[0])).size;
    check(rows * cols === pts.length, 'multdiv_array: the array is full (equal rows)');
    return { answer: [String(rows), String(cols), String(pts.length)], score: [pts.length] };
  },
  multdiv_share(p) {
    const tot = counters(p.picture, RED);
    let m = /^Share (\d+) counters onto (\d+) plates\. How many on each plate\?$/.exec(p.prompt);
    if (m) {
      check(+m[1] === tot && +m[2] === plates(p.picture), 'multdiv_share: the picture shows the counters and the plates');
      check(tot % +m[2] === 0, 'multdiv_share: shares equally');
      return { answer: [String(tot / +m[2])], score: [tot] };
    }
    m = /^Put (\d+) counters in groups of (\d+)\. How many groups\?$/.exec(p.prompt);
    check(+m[1] === tot && tot % +m[2] === 0, 'multdiv_share: the picture shows the counters, groups are equal');
    return { answer: [String(tot / +m[2])], score: [tot] };
  },
  multdiv_double(p) {
    let n, m;
    const cls = (x) => (x <= 5 ? 0 : x <= 10 ? 1 : x <= 19 ? 2 : x % 10 === 0 ? 3 : 4);
    if ((m = /^Double (\d+)\.$/.exec(p.prompt))) {
      n = +m[1];
      if (p.picture) check(counters(p.picture, RED) === n && counters(p.picture, YEL) === n, 'multdiv_double: the picture shows n and n more');
      check(n < 20 || n % 10 <= 4, 'multdiv_double: no regrouping in a 2-digit double');
      return { answer: [String(2 * n)], score: [cls(n)] };
    }
    m = /^Find half of (\d+)\.$/.exec(p.prompt);
    const w = +m[1];
    check(w % 2 === 0, 'multdiv_double: the whole is even');
    if (p.picture) check(counters(p.picture, RED) === w, 'multdiv_double: the picture shows the whole');
    return { answer: [String(w / 2)], score: [cls(w / 2)] };
  },
  multdiv_story(p) {
    // the two numbers in the story, the question says what to do with them (never the engine's values)
    const text = p.story + ' ' + p.prompt, ns = (p.story.match(/\d[\d,]*/g) || []).map(num);
    check(ns.length === 2 && !/\d/.test(p.prompt), 'multdiv_story: two numbers in the story, none in the question');
    check(NAMES.test(p.story) || / (Omar|Noor|Mariam|Ali|Fatima|Hamad|Aisha|Yousef|Sara|Khalid|Maha|Saad) /.test(p.story), 'multdiv_story: a checked Qatar name');
    const [x, y] = ns;
    let ans, q, b;
    if (/in all\?$/.test(p.prompt)) { ans = x * y; q = x; b = y; }
    else if (/are (?:in|on) each \w+\?$/.test(p.prompt) || /does \w+ fill\?$|How many \w+ are there\?$/.test(p.prompt)) {
      check(x % y === 0, 'multdiv_story: equal groups, no remainder'); ans = x / y; q = ans; b = y;
    } else if (/needed for all|need for all/.test(p.prompt)) {
      check(x % y !== 0, 'multdiv_story: a remainder, so one more is needed'); q = Math.floor(x / y); ans = q + 1; b = y;
    } else {
      check(/How many full \w+ can|are full\?$/.test(p.prompt), 'multdiv_story: the question is one of the kinds (' + p.prompt + ')');
      check(x % y !== 0, 'multdiv_story: a remainder'); q = Math.floor(x / y); ans = q; b = y;
    }
    check(p.frame.indexOf('[] ') === 0 && text.indexOf(p.frame.slice(3)) >= 0, 'multdiv_story: the answer box carries the unit from the story');
    const k = [2, 5, 10].includes(b) && q <= 10 ? 0 : q <= 12 && b <= 12 ? 1 : b <= 9 && q <= 99 ? 2 : b <= 9 ? 3 : 4;
    return { answer: [fmt(ans)], score: [k] };
  },
  multdiv_fact(p) {
    let m = /^Find (\d+) (×|÷) (\d+)\.$/.exec(p.prompt), a = +m[1], b = +m[3];
    const ans = m[2] === '×' ? a * b : a / b, other = m[2] === '×' ? a : ans;
    check(Number.isInteger(ans), 'multdiv_fact: division is exact');
    if (p.picture) check(counters(p.picture, DOT) === (m[2] === '×' ? a * b : a), 'multdiv_fact: the array shows the numbers');
    return { answer: [String(ans)], score: [aClass(other), p.picture ? 0 : 1] };
  },
  multdiv_missing(p) {
    let m;
    if ((m = /^\[\] × (\d+) = (\d+)$/.exec(p.frame))) { const a = +m[2] / +m[1]; check(Number.isInteger(a), 'multdiv_missing: exact'); return { answer: [String(a)], score: [aClass(a), 0] }; }
    if ((m = /^(\d+) ÷ \[\] = (\d+)$/.exec(p.frame))) { const t = +m[1] / +m[2]; check(Number.isInteger(t), 'multdiv_missing: exact'); return { answer: [String(t)], score: [aClass(+m[2]), 1] }; }
    m = /^\[\] ÷ (\d+) = (\d+)$/.exec(p.frame);
    return { answer: [String(+m[1] * +m[2])], score: [aClass(+m[2]), 1] };
  },
  multdiv_compare(p) {
    const m = /^(\d+) (×|÷) (\d+) \[\] (\d+) (×|÷) (\d+)$/.exec(p.frame);
    const f = (x, o, y) => (o === '×' ? x * y : x / y);
    const L = f(+m[1], m[2], +m[3]), Rv = f(+m[4], m[5], +m[6]);
    check(Number.isInteger(L) && Number.isInteger(Rv), 'multdiv_compare: whole-number answers');
    let kind = 3;
    if (m[2] === '×' && m[5] === '×' && Math.abs(m[1] - m[6]) <= 1 && m[3] === m[4]) kind = 0;
    else if (m[2] === '×' && m[5] === '×' && [m[1], m[3]].some((x) => x === m[4] || x === m[6])) kind = 1;
    else if (m[2] === '÷' && m[5] === '÷' && m[1] === m[4]) kind = 2;
    return { answer: [L > Rv ? '>' : L < Rv ? '<' : '='], score: [kind] };
  },
  multdiv_tens(p) {
    const m = /^Find ([\d,]+) (×|÷) ([\d,]+)\.$/.exec(p.prompt), x = num(m[1]), y = num(m[3]);
    const z = /0+$/.exec(String(y))[0].length;
    const a = m[2] === '×' ? x : x / y;
    check(Number.isInteger(a) && a % 10 !== 0, 'multdiv_tens: the other factor is not a multiple of 10');
    return { answer: [fmt(m[2] === '×' ? x * y : a)], score: [digits(a), z] };
  },
  multdiv_column(p) {
    const m = /^Find ([\d,]+) × (\d+)\.$/.exec(p.prompt), a = num(m[1]), b = +m[2];
    check(texts(p.picture, 'data-row="a"').join('') === String(a) && texts(p.picture, 'data-row="b"').join('') === String(b), 'multdiv_column: the columns show the numbers');
    // the key picture: the finished column method, digits in their place-value columns; the partial
    // products (2-digit multiplier) and the total in red, the given numbers in the normal color
    const kp = p.meta && p.meta.keyPicture;
    check(!!kp, 'multdiv_column: the key has a picture');
    if (kp) {
      const xO = +/<text x="([\d.]+)"[^>]*>O<\/text>/.exec(kp)[1], xT = +(/<text x="([\d.]+)"[^>]*>T<\/text>/.exec(kp) || [0, xO - 52])[1], cw = xO - xT;
      const rowOf = (tag) => [...kp.matchAll(new RegExp('<text x="([\\d.]+)"[^>]*data-row="' + tag + '"([^>]*)>([^<]*)</text>', 'g'))].map((m) => ({ x: +m[1], attrs: m[0], d: m[3] }));
      const readRow = (tag) => {
        const cells = rowOf(tag);
        check(cells.every((c, i) => Math.abs(c.x - (xO - (cells.length - 1 - i) * cw)) < 0.01), 'multdiv_column: key digits sit in their place-value columns');
        return { n: Number(cells.map((c) => c.d).join('')), red: cells.length > 0 && cells.every((c) => /fill="#d62828"/.test(c.attrs)), len: cells.length };
      };
      const ga = readRow('a'), gb = readRow('b'), t = readRow('t');
      check(ga.n === a && gb.n === b && !/fill="#d62828"/.test(rowOf('a').concat(rowOf('b')).map((c) => c.attrs).join('')), 'multdiv_column: the key shows the given numbers in the normal color');
      check(t.n === a * b && t.red, 'multdiv_column: the key total is right and red');
      if (b >= 10) {
        const p1 = readRow('p1'), p2 = readRow('p2');
        check(p1.n === a * (b % 10) && p2.n === a * (b - b % 10) && p1.red && p2.red && p1.n + p2.n === t.n, 'multdiv_column: the key shows both partial products in red, and they add to the total');
      } else check(!rowOf('p1').length && !rowOf('p2').length, 'multdiv_column: no partial-product rows for a 1-digit multiplier');
    }
    const carry = b < 10 && String(a).split('').some((d) => +d * b >= 10) ? 1 : 0;
    return { answer: [fmt(a * b)], score: [digits(b), digits(a), carry] };
  },
  multdiv_area(p) {
    const dv = /^Find ([\d,]+) ÷ (\d+)\. Use the area model\.$/.exec(p.prompt);
    if (dv) { // division: the areas make the whole, each area divides by the side, and the key's top parts make the answer
      const n = num(dv[1]), d = +dv[2], as = texts(p.picture, 'data-area="').map(num), side = texts(p.picture, 'data-h="r"').map(num);
      check(side.length === 1 && side[0] === d && as.reduce((x, y) => x + y, 0) === n && as.every((x) => x % d === 0), 'multdiv_area ÷: the areas make the whole and share the side');
      check(!/data-top=/.test(p.picture), 'multdiv_area ÷: the top is empty for the student');
      const top = texts((p.meta && p.meta.keyPicture) || '', 'data-top="').map(num);
      check(top.length === as.length && top.every((x, i) => x * d === as[i]), 'multdiv_area ÷: the key fills the top in red');
      return { answer: [fmt(as.reduce((x, y) => x + y / d, 0))], score: [digits(d), digits(n)] };
    }
    const m = /^Find (\d+) × (\d+)\. Use the area model\.$/.exec(p.prompt), a = +m[1], b = +m[2];
    const cs = texts(p.picture, 'data-h="c"').map(num), rs = texts(p.picture, 'data-h="r"').map(num);
    check(cs.reduce((x, y) => x + y, 0) === a && rs.reduce((x, y) => x + y, 0) === b, 'multdiv_area: the grid splits the two numbers');
    check(cs.length === 2 && cs[0] % 10 === 0 && cs[1] < 10 && cs[1] > 0, 'multdiv_area: the columns are tens and ones');
    let total = 0; rs.forEach((u) => cs.forEach((c) => { total += u * c; }));
    // the key picture fills every cell with row × column, in red
    const kp = p.meta && p.meta.keyPicture;
    if (kp) rs.forEach((u, j) => cs.forEach((c, i) => {
      const m2 = new RegExp('<text[^>]*fill="#d62828" data-cell="' + j + '-' + i + '"[^>]*>([^<]*)</text>').exec(kp);
      check(!!m2 && num(m2[1]) === u * c, 'multdiv_area: the key cell is the row times the column, in red');
    }));
    check(!!kp, 'multdiv_area: the key has a picture');
    // 4 parts: the column beside the model adds the parts to the total, one digit in each box, and is empty for the student
    if (rs.length === 2) {
      const rows = [0, 1, 2, 3, 4].map((j) => num(texts(kp, 'data-add="' + j + '"').join(''))), ps = []; rs.forEach((u) => cs.forEach((c) => ps.push(u * c)));
      check(/Add the parts/.test(p.picture) && !/data-add=/.test(p.picture), 'multdiv_area: Add the parts stands beside the model, empty');
      check(ps.every((x, i) => rows[i] === x) && rows[4] === total, 'multdiv_area: the key adds the 4 parts to the total');
    }
    const cls = rs.length === 1 ? (a >= 20 ? 1 : 0) : (a % 10 <= 3 && b % 10 <= 3 ? 0 : 1);
    return { answer: [fmt(total)], score: [rs.length, cls] };
  },
  multdiv_divide(p) {
    const m = /^Find ([\d,]+) ÷ (\d+)\.$/.exec(p.prompt), n = num(m[1]), d = +m[2];
    check(texts(p.picture, 'data-dvd').join('') === String(n) && texts(p.picture, 'data-dvs').join('') === String(d), 'multdiv_divide: the bus stop shows the numbers');
    check(n % d === 0, 'multdiv_divide: no remainder');
    // the key picture: the answer digits in red over the last digits of the dividend
    const kp = p.meta && p.meta.keyPicture, xs = (re) => [...String(kp).matchAll(re)].map((m) => [+m[1], m[2]]);
    check(!!kp, 'multdiv_divide: the key has a picture');
    if (kp) {
      const q = xs(/<text x="([\d.]+)"[^>]*fill="#d62828" data-q="1"[^>]*>([^<]*)<\/text>/g), dv = xs(/<text x="([\d.]+)"[^>]*data-dvd="1"[^>]*>([^<]*)<\/text>/g);
      const tail = dv.slice(dv.length - q.length);
      check(Number(q.map((c) => c[1]).join('')) === n / d && q.every((c, i) => Math.abs(c[0] - tail[i][0]) < 0.01), 'multdiv_divide: the key answer digits sit over their places, in red');
    }
    return { answer: [fmt(n / d)], score: [digits(d), digits(n), d < 10 && shortDivExchanges(n, d) ? 1 : 0] };
  },
  multdiv_remainder(p) {
    const m = /^Find ([\d,]+) ÷ (\d+)\.$/.exec(p.prompt), n = num(m[1]), d = +m[2];
    check(p.frame === m[1] + ' ÷ ' + d + ' = [] r []', 'multdiv_remainder: frame has a box for the remainder');
    if (p.picture) check(counters(p.picture, RED) === n, 'multdiv_remainder: the picture shows the counters');
    const q = Math.floor(n / d), r = n - q * d;
    check(r > 0 && r < d, 'multdiv_remainder: a real remainder, less than the divisor');
    return { answer: [fmt(q), String(r)], score: [digits(d), digits(n), p.picture ? 0 : 1] };
  },
  multdiv_factors(p) {
    const cls = (n) => (n <= 20 ? 0 : n <= 50 ? 1 : 2);
    const m = /^Find all the factor pairs of (\d+)\. Some rows may be empty\.$/.exec(p.prompt);
    if (m) { // G5: one row of 2 boxes per pair; the row count is what the student sees
      const n = +m[1], rows = p.boxes.length / 2, f = factorsOf(n), pr = f.filter((x) => x * x <= n).map((x) => [x, n / x]);
      check(p.grade === 'G5' && Number.isInteger(rows) && rows >= pr.length, 'multdiv_factors: G5 has a row for every factor pair');
      const ans = [];
      for (let i = 0; i < rows; i++) ans.push(i < pr.length ? String(pr[i][0]) : ' ', i < pr.length ? String(pr[i][1]) : ' ');
      check(pr.every((q) => q[0] * q[1] === n && q[0] <= q[1]) && new Set(pr.map((q) => q[0])).size === pr.length, 'multdiv_factors: the pairs are exactly the factor pairs');
      return { answer: ans, score: [rows, cls(n)] };
    }
    const n = +/^Find all the factors of (\d+)\.$/.exec(p.prompt)[1];
    check(p.grade !== 'G5', 'multdiv_factors: G5 asks for factor pairs');
    return { answer: factorsOf(n).map(String), score: [cls(n)] };
  },
  multdiv_three(p) {
    const m = /^(\d+) × (\d+) × (\d+) = \[\]$/.exec(p.frame), f = [+m[1], +m[2], +m[3]];
    check(p.prompt.indexOf('Find ' + f.join(' × ')) === 0, 'multdiv_three: the prompt shows the numbers');
    if (p.picture) { // f[2] groups, each an f[0] × f[1] array
      const gs = []; let i = 0, g;
      while ((g = partOf(p.picture, 'arr', i++))) gs.push(g);
      check(gs.length === f[2] && gs.every((x) => { const pts = circlesAt(x, DOT); return new Set(pts.map((q) => q[1])).size === f[0] && new Set(pts.map((q) => q[0])).size === f[1] && pts.length === f[0] * f[1]; }), 'multdiv_three: the picture shows the groups of arrays');
    }
    const cls = f.indexOf(10) >= 0 ? 3 : f.indexOf(2) >= 0 && f.indexOf(5) >= 0 ? 0 : f[0] * f[1] * f[2] <= 60 ? 1 : 2;
    return { answer: [String(f[0] * f[1] * f[2])], score: [cls] };
  },
  multdiv_primefactors(p) {
    const m = /^Write (\d+) as a product of prime numbers\. Smallest first\.$/.exec(p.prompt), n = +m[1];
    const isPrime = (x) => x > 1 && factorsOf(x).length === 2, out = [];
    let x = n;
    for (let d = 2; x > 1; d++) while (x % d === 0) { out.push(d); x /= d; }
    check(out.every(isPrime) && out.reduce((a, b) => a * b, 1) === n, 'multdiv_primefactors: the primes multiply to the number');
    check(p.frame === n + ' = ' + out.map(() => '[]').join(' × '), 'multdiv_primefactors: one box per prime');
    return { answer: out.map(String), score: [out.length] };
  },
  multdiv_orderops(p) {
    const e = /^(.*) = \[\]$/.exec(p.frame)[1], v = evaluate(e);
    check(Number.isInteger(v) && v > 0, 'multdiv_orderops: a whole-number answer');
    const depth = /\{/.test(e) ? 3 : /\[/.test(e) ? 2 : /\(/.test(e) ? 1 : 0, ops = (e.match(/[+−×÷]/g) || []).length;
    return { answer: [fmt(v)], score: [depth, ops] };
  },
  // ---- round 2 types (Dec 11): each reads the numbers in the prompt and frame, checks they fit together, works it out
  multdiv_family(p) {
    const L = p.frame.split('\n'), m = L.map((x) => /^(\d+) (×|÷) (\d+) = \[\]$/.exec(x));
    check(m.every(Boolean) && m[0][2] === '×' && m[1][2] === '×' && m[2][2] === '÷' && m[3][2] === '÷', 'multdiv_family: 4 facts, 2 × then 2 ÷');
    const a = +m[0][1], b = +m[0][3], w = +m[2][1];
    check(+m[1][1] === b && +m[1][3] === a && a * b === w && +m[3][1] === w && +m[2][3] === a && +m[3][3] === b, 'multdiv_family: one family (the same 3 numbers)');
    if (p.picture) { const pts = circlesAt(p.picture, RED); check(new Set(pts.map((q) => q[1])).size === a && new Set(pts.map((q) => q[0])).size === b && pts.length === w, 'multdiv_family: the array shows the facts'); }
    return { answer: [String(a * b), String(b * a), String(w / a), String(w / b)], score: [pcls(a * b)] };
  },
  multdiv_divfacts(p) {
    const g = /^(\d+) × (\d+) = (\d+)\. Write the 2 division facts\.$/.exec(p.prompt), L = p.frame.split('\n').map((x) => /^(\d+) ÷ (\d+) = \[\]$/.exec(x));
    check(g && +g[1] * +g[2] === +g[3], 'multdiv_divfacts: the given fact is right');
    check(L.length === 2 && L.every((x) => x && +x[1] === +g[3]) && +L[0][2] === +g[1] && +L[1][2] === +g[2], 'multdiv_divfacts: the divisions use the given whole and factors');
    return { answer: [String(+L[0][1] / +L[0][2]), String(+L[1][1] / +L[1][2])], score: [pcls(+g[3])] };
  },
  multdiv_twofacts(p) { return arrayFactsSolve(p, false); },
  multdiv_fourfacts(p) { return arrayFactsSolve(p, true); },
  multdiv_doublefact(p) {
    const L = p.frame.split('\n');
    const x = /^(\d+) × (\d+) = \[\]$/.exec(L[0]), y = /^Double it: (\d+) × (\d+) = \[\]$/.exec(L[1]);
    check(x && y && +y[2] === 2 * +x[2] && x[1] === y[1], 'multdiv_doublefact: the same number times h, then times double h');
    const a = +x[1], h = +x[2];
    // the type's own prompt, or the lesson's own words (params.lead) with this problem's numbers
    const ok1 = p.prompt === 'Use the ' + h + 's to find the ' + 2 * h + 's.' || p.prompt === 'Use doubling.' || p.prompt === 'Double the ' + h + 's fact.' ||
      p.prompt === 'Use doubling to find ' + a + ' × ' + 2 * h + '.' || p.prompt === 'Find ' + a + ' × ' + h + '. Double it to find ' + a + ' × ' + 2 * h + '.' ||
      p.prompt === 'Find ' + a + ' × ' + 2 * h + '. Use a ' + h + 's fact.' || (h === 2 && p.prompt === 'Double, then double again: ' + a + ' × 4.');
    check(ok1, 'multdiv_doublefact: the prompt fits the frame');
    return { answer: [String(a * h), String(a * 2 * h)], score: [cls(a)] };
  },
  multdiv_adjust(p) {
    const q = /^Find ([\d,]+) × ([\d,]+)\. Use ([\d,]+) × ([\d,]+), then (add|take away) ([\d,]+)\.$/.exec(p.prompt), L = p.frame.split('\n');
    check(!!q, 'multdiv_adjust: the prompt reads as expected');
    const a = num(q[1]), m = num(q[2]), n = num(q[4]), up = q[5] === 'add';
    check(num(q[3]) === a && num(q[6]) === a && [10, 100, 1000].includes(n) && m === (up ? n + 1 : n - 1), 'multdiv_adjust: near 10, 100 or 1,000, one group more or less');
    const x = /^([\d,]+) × ([\d,]+) = \[\]$/.exec(L[0]), y = new RegExp('^' + q[1] + ' × ' + q[2] + ' = \\[\\] ' + (up ? '\\+' : '−') + ' ' + q[1] + ' = \\[\\]$').exec(L[1]);
    check(x && num(x[1]) === a && num(x[2]) === n && !!y, 'multdiv_adjust: the frame uses the same numbers');
    return { answer: [fmt(a * n), fmt(a * n), fmt(a * m)], score: [digits(a), a <= 5 ? 0 : a <= 10 ? 1 : a <= 12 ? 2 : a <= 30 ? 3 : 4] };
  },
  multdiv_split(p) {
    const q = /^Split (\d+) into (\d+) \+ (\d+)\.$/.exec(p.prompt), L = p.frame.split('\n').map((x) => /^(\d+) × (\d+) = \[\]$/.exec(x));
    check(q && +q[2] + +q[3] === +q[1], 'multdiv_split: the parts make the number');
    check(L.length === 3 && L.every(Boolean) && +L[0][1] === +q[2] && +L[1][1] === +q[3] && +L[2][1] === +q[1] && L[0][2] === L[1][2] && L[1][2] === L[2][2], 'multdiv_split: each part, then the whole, times the same number');
    const b = +L[0][2];
    return { answer: L.map((x) => String(+x[1] * b)), score: [cls(b)] };
  },
  multdiv_related(p) {
    let q = /^I know (\d+) × (\d+) = ([\d,]+)\. Complete\.$/.exec(p.prompt), mul = true;
    if (!q) { q = /^I know ([\d,]+) ÷ (\d+) = (\d+)\. Complete\.$/.exec(p.prompt); mul = false; }
    check(!!q, 'multdiv_related: the prompt reads as expected');
    const A = num(q[1]), B = num(q[2]), C = num(q[3]);
    check(mul ? A * B === C : B * C === A, 'multdiv_related: the known fact is right');
    let lines = p.frame.split('\n'), first = [];
    // the lesson's first line in tens (params.tens): "4 × 6 tens = [] tens", "4 tens × 6 = [] tens", "21 tens ÷ 7 = [] tens"
    const t0 = /^([\d,]+)( tens)? (×|÷) (\d+)( tens)? = \[\] tens$/.exec(lines[0]);
    if (t0) {
      check(!!t0[2] !== !!t0[5] && t0[3] === (mul ? '×' : '÷') && (mul ? (num(t0[1]) === A && +t0[4] === B) || (num(t0[1]) === B && +t0[4] === A) : num(t0[1]) === A && +t0[4] === B && !!t0[2]), 'multdiv_related: the tens line uses the known fact');
      first = [fmt(mul ? A * B : A / B)]; lines = lines.slice(1);
    }
    // the tens and hundreds go on the first number (40 × 6, the type's way) or on the second (4 × 60, the lesson's way: × only)
    const L = lines.map((x) => /^([\d,]+) (×|÷) ([\d,]+) = \[\]$/.exec(x));
    const onA = L.length === 2 && L.every(Boolean) && num(L[0][1]) === 10 * A && num(L[1][1]) === 100 * A && num(L[0][3]) === B && num(L[1][3]) === B;
    const onB = mul && L.length === 2 && L.every(Boolean) && num(L[0][1]) === A && num(L[1][1]) === A && num(L[0][3]) === 10 * B && num(L[1][3]) === 100 * B;
    check(L.every((x) => x && x[2] === (mul ? '×' : '÷')) && (onA || onB), 'multdiv_related: tens, then hundreds of the same fact');
    const ans = first.map(num).concat(L.map((x) => (mul ? num(x[1]) * num(x[3]) : num(x[1]) / num(x[3]))));
    const big = mul ? Math.max(A, B) : Math.max(B, C);
    return { answer: ans.map(fmt), score: [big <= 5 ? 0 : big <= 9 ? 1 : big <= 12 ? 2 : 3] };
  },
  multdiv_timesas(p) {
    // round 5 forms (params.form): the sentence lines, a division line, an equation line; the numbers from the frame and the words
    if (!/Write two sentences\.$/.test(p.prompt)) {
      const ans = [], wh = String(p.story || '') + ' ' + p.prompt;
      let w = 0, k = 0, m;
      const s1 = /(\d+) is (\d+) times as many as (\d+)\./.exec(p.prompt), st = /has (\d+) [a-z]+\. \w+ has (\d+) times as many/.exec(wh);
      for (const line of p.frame.split('\n')) {
        if ((m = /^(\d+) is \[\] times as many as (\d+)\.$/.exec(line))) { check(+m[1] % +m[2] === 0, 'multdiv_timesas: a whole number of times'); w = +m[1]; ans.push(String(+m[1] / +m[2])); k = +m[2]; }
        else if ((m = /^(\d+) ÷ (\d+) = \[\]$/.exec(line))) { w = +m[1]; ans.push(String(+m[1] / +m[2])); }
        else if (line === '[] = [] × []') { check(!!s1, 'multdiv_timesas: the sentence is in the words'); w = +s1[1]; check(+s1[2] * +s1[3] === w, 'multdiv_timesas: the sentence is right'); ans.push(s1[1], s1[2], s1[3]); }
        else if ((m = /^(\d+) = \[\] × \[\]$/.exec(line))) {
          w = +m[1]; const b = st ? +st[1] : k || +(/times as many as (\d+)/.exec(p.frame) || [])[1];
          check(b > 0 && w % b === 0 && (!st || +st[2] * +st[1] === w), 'multdiv_timesas: the equation can be filled');
          ans.push(String(w / b), String(b));
        } else check(false, 'multdiv_timesas: a line the solver knows: ' + line);
      }
      return { answer: ans, score: [w <= 25 ? 0 : w <= 60 ? 1 : 2] };
    }
    const q = /^(\d+) = (\d+) × (\d+)\. Write two sentences\.$/.exec(p.prompt), L = p.frame.split('\n').map((x) => /^(\d+) is \[\] times as many as (\d+)\.$/.exec(x));
    check(q && +q[2] * +q[3] === +q[1], 'multdiv_timesas: the equation is right');
    check(L.length === 2 && L.every((x) => x && +x[1] === +q[1]) && +L[0][2] === +q[3] && +L[1][2] === +q[2], 'multdiv_timesas: one sentence for each factor');
    const w = +q[1];
    return { answer: L.map((x) => String(w / +x[2])), score: [w <= 25 ? 0 : w <= 60 ? 1 : 2] };
  },
  multdiv_nextfact(p) {
    const q = /^Use ([\d,]+) × ([\d,]+) = ([\d,]+) to find ([\d,]+) × ([\d,]+)\.$/.exec(p.prompt);
    check(!!q, 'multdiv_nextfact: the prompt reads as expected');
    const [x1, y1, P, x2, y2] = q.slice(1).map(num);
    check(x1 * y1 === P, 'multdiv_nextfact: the known fact is right');
    // one factor is the same (the group), the other changes by 1 or 2 (the number of groups)
    const gFirst = x1 === x2, g = gFirst ? x1 : y1, k = gFirst ? y1 : x1, k2 = gFirst ? y2 : x2, d = k2 - k;
    check((x1 === x2) !== (y1 === y2) && Math.abs(d) >= 1 && Math.abs(d) <= 2, 'multdiv_nextfact: one or two groups more or less');
    const f = new RegExp('^' + q[4] + ' × ' + q[5] + ' = ' + q[3] + ' ' + (d > 0 ? '\\+' : '−') + ' \\[\\] = \\[\\]$').exec(p.frame);
    check(!!f, 'multdiv_nextfact: the frame starts from the known answer');
    const dg = Math.abs(d) * g;
    const c = g <= 10 && k <= 10 && Math.abs(d) === 1 && [2, 5, 10].includes(g) ? 0 : g <= 10 && k <= 10 && Math.abs(d) === 1 ? 1 : g <= 12 ? 2 : k <= 9 ? 3 : 4;
    return { answer: [fmt(dg), fmt(x2 * y2)], score: [c] };
  },
  multdiv_divfactors(p) {
    const q = /^Find ([\d,]+) ÷ (\d+)\. Use (\d+) = (\d+) × (\d+)\.$/.exec(p.prompt), L = p.frame.split('\n');
    check(q && +q[2] === +q[3] && +q[4] * +q[5] === +q[2] && num(q[1]) % +q[2] === 0, 'multdiv_divfactors: the factors make the divisor, no remainder');
    const n = num(q[1]), x = +q[4], y = +q[5];
    check(L[0] === q[1] + ' ÷ ' + x + ' = []' && L[1] === '[] ÷ ' + y + ' = []', 'multdiv_divfactors: divide by one factor, then the other');
    return { answer: [fmt(n / x), fmt(n / x), fmt(n / x / y)], score: [+q[2] > 9 ? 1 : 0, digits(n)] };
  },
  multdiv_machine(p) {
    const inp = texts(p.picture, 'data-m="in"')[0], out = texts(p.picture, 'data-m="out"')[0];
    const rules = texts(p.picture, 'data-m="rule"').map((s) => { const m = /^(×|\+|−) (\d+)$/.exec(s); return [m[1], +m[2]]; });
    let ans;
    if (out === '?') {
      check(/^Find the output\.$/.test(p.prompt), 'multdiv_machine: asks for the output');
      ans = rules.reduce((x, r) => (r[0] === '×' ? x * r[1] : r[0] === '+' ? x + r[1] : x - r[1]), num(inp));
    } else {
      check(inp === '?' && /^Find the input\.$/.test(p.prompt), 'multdiv_machine: asks for the input');
      ans = rules.slice().reverse().reduce((x, r) => (r[0] === '×' ? x / r[1] : r[0] === '+' ? x - r[1] : x + r[1]), num(out));
    }
    check(Number.isInteger(ans) && ans > 0, 'multdiv_machine: a whole-number answer');
    return { answer: [fmt(ans)], score: [out === '?' ? 0 : 1, rules.length] };
  }  ,
  multdiv_combos(p) {
    const c4 = (x) => (x <= 3 ? 0 : x <= 5 ? 1 : x <= 8 ? 2 : 3);
    const back = /^There are (\d+) ([a-z ]+)\. There are (\d+) ([a-z ]+)\. How many ([a-z ]+)\?$/.exec(p.prompt);
    if (back) {
      const P = +back[1], a = +back[3];
      check(p.frame === a + ' × [] = ' + P && P % a === 0, 'multdiv_combos: the missing number of choices');
      return { answer: [String(P / a)], score: [c4(Math.max(a, P / a))] };
    }
    const q = /^(?:A (menu|cafe) has )?(.*)\. How many ([a-z ]+)\?$/.exec(p.prompt);
    check(!!q, 'multdiv_combos: the prompt reads as expected');
    const f = [...q[2].matchAll(/(\d+) [a-z]/g)].map((m) => +m[1]), prod = f.reduce((a, b) => a * b, 1);
    check(f.length === 2 || f.length === 3, 'multdiv_combos: 2 or 3 kinds of things');
    const fr = p.frame.replace(/ [a-z ]+$/, '');
    if (fr.startsWith('[]')) {
      check(fr === f.map(() => '[]').join(' × ') + ' = []', 'multdiv_combos: the student writes the multiplication');
      return { answer: f.map(String).concat([fmt(prod)]), score: [c4(Math.max(...f))] };
    }
    check(fr === f.join(' × ') + ' = []', 'multdiv_combos: the frame multiplies the choices');
    return { answer: [fmt(prod)], score: [c4(Math.max(...f))] };
  },
  multdiv_timesword(p) {
    const cB = (b) => (b <= 25 ? 0 : b <= 90 ? 1 : b <= 225 ? 2 : 3), L = p.frame.split('\n'), ns = (p.prompt.match(/\d[\d,]*/g) || []).map(num);
    let m;
    if ((m = /^([\d,]+) = n × ([\d,]+)$/.exec(L[0]))) {
      const B = num(m[1]), A = num(m[2]);
      check(L[1] === 'n = []' && /How many times as/.test(p.prompt) && ns.length === 2 && ns.includes(A) && ns.includes(B) && B % A === 0, 'multdiv_timesword: times: b = n × a');
      return { answer: [String(B / A)], score: [cB(B)] };
    }
    if ((m = /^([\d,]+) = (\d+) × ([a-z])$/.exec(L[0]))) {
      const B = num(m[1]), M = +m[2];
      check(new RegExp('^' + m[3] + ' = ' + m[1] + ' ÷ ' + m[2] + ' = (QR \\[\\]|\\[\\]( [a-z]+)?)$').test(L[1]) && new RegExp('\\b' + M + ' times as').test(p.prompt) && ns[0] === B && B % M === 0, 'multdiv_timesword: smaller: b ÷ t');
      return { answer: [fmt(B / M)], score: [cB(B)] };
    }
    if ((m = /^More: (?:QR )?([\d,]+) − (?:QR )?([\d,]+) = (?:QR )?\[\]$/.exec(L[0]))) {
      const B = num(m[1]), A = num(m[2]);
      check(L[1] === 'Times: ' + m[1] + ' ÷ ' + m[2] + ' = []' && ns[0] === B && ns[1] === A && B % A === 0, 'multdiv_timesword: more and times');
      return { answer: [fmt(B - A), String(B / A)], score: [cB(B)] };
    }
    m = /^([a-z]) = \[\] × \[\]$/.exec(L[0]);
    const t = /\b(\d+) times as (?:many|much|long|tall)\b/.exec(p.prompt);
    check(m && t && ns.length === 2 && /\[\]/.test(L[1]), 'multdiv_timesword: bigger: t × a');
    if (!t) return { answer: [], score: [0] };
    const M = +t[1], A = ns[0] === M ? ns[1] : ns[0];
    return { answer: [String(M), fmt(A), fmt(M * A)], score: [cB(M * A)] };
  },
  multdiv_twostep(p) {
    const L = p.frame.split('\n'), x = /^(\d+) × (\d+) = \[\]$/.exec(L[0]), y = /^\[\] − (\d+) = \[\]( [a-z]+)?$/.exec(L[1]);
    const ns = (p.story.match(/\d+/g) || []).map(Number);
    check(x && y && ns.length === 3 && ns[0] === +x[1] && ns[1] === +x[2] && ns[2] === +y[1], 'multdiv_twostep: the story numbers in the frame, in order');
    check(/gives away|uses|gives \d+ [a-z]+ to/.test(p.story) && /now\?$|left\?$/.test(p.prompt), 'multdiv_twostep: some go, how many now');
    const P = +x[1] * +x[2], k = +x[2];
    check(P - +y[1] > 0, 'multdiv_twostep: some are left');
    return { answer: [fmt(P), fmt(P), fmt(P - +y[1])], score: [[2, 5, 10].includes(k) ? 0 : k <= 9 ? 1 : k <= 12 ? 2 : k <= 30 ? 3 : 4] };
  },
  multdiv_pkshare(p) {
    const q = /^Share (\d+) ([a-z]+) between (\d+) teddies\. Find (how many each|the left over)\.$/.exec(p.prompt);
    check(!!q, 'multdiv_pkshare: the prompt reads as expected');
    const tot = +q[1], g = +q[3], left = q[4] !== 'how many each';
    const DRAWN = { shells: 'shell', buttons: 'button', dates: 'date', strawberries: 'strawberry', cookies: 'cookie', apples: 'apple' };
    check(count(p.picture, new RegExp('data-obj="' + DRAWN[q[2]] + '"', 'g')) === tot && count(p.picture, /data-teddy="1"/g) === g, 'multdiv_pkshare: the picture shows the things and the teddies');
    check(p.frame === (left ? '[] left over' : '[] each') && (left ? tot % g > 0 : tot % g === 0), 'multdiv_pkshare: fair share, or some left over');
    return { answer: [String(left ? tot % g : tot / g)], score: [tot <= 5 ? 0 : tot <= 7 ? 1 : tot <= 10 ? 2 : 3] };
  },
  multdiv_x5(p) {
    const q = /^(?:Find|Work out) ([\d,]+) × 5\. Multiply by 10, then halve\.$/.exec(p.prompt), L = p.frame.split('\n');
    check(q && L[0] === q[1] + ' × 10 = []' && (L[1] === '[] ÷ 2 = []' || L[1] === 'Half of [] = []'), 'multdiv_x5: times 10, then half');
    const a = num(q[1]);
    return { answer: [fmt(a * 10), fmt(a * 10), fmt(a * 10 / 2)], score: [a <= 9 ? 0 : a <= 30 ? 1 : a <= 99 ? 2 : a <= 999 ? 3 : 4] };
  },
  multdiv_onezero(p) {
    const cZ = (x) => (x <= 5 ? 0 : x <= 10 ? 1 : x <= 20 ? 2 : x <= 99 ? 3 : 4);
    const v = /^There are (\d+) [a-z]+\. There (are 0|is 1) [a-z]+ (?:in|on) each [a-z]+\. Write a multiplication\.$/.exec(p.prompt);
    if (v) {
      const n = +v[1], k = v[2] === 'is 1' ? 1 : 0;
      check(p.frame === '[] × [] = []', 'multdiv_onezero: the student writes the multiplication');
      return { answer: [String(n), String(k), String(n * k)], score: [cZ(n)] };
    }
    let big = 0;
    const ans = p.frame.split('\n').map((x) => {
      const q = /^(\d+|\[\]) (×|÷) (\d+|\[\]) = (\d+|\[\])$/.exec(x);
      check(!!q && (x.match(/\[\]/g) || []).length === 1, 'multdiv_onezero: one blank in each line');
      const [a, op, b, c] = [q[1], q[2], q[3], q[4]];
      [a, b, c].forEach((s) => { if (s !== '[]') big = Math.max(big, +s); });
      check([a, b].includes('1') || [a, b].includes('0') || c === '0' || c === '1' || (op === '÷' && a === b), 'multdiv_onezero: each line uses 1 or 0');
      let r;
      if (c === '[]') r = op === '×' ? +a * +b : +a / +b;
      else if (a === '[]') r = op === '×' ? +c / +b : +c * +b;
      else r = op === '×' ? (+c === 0 ? 0 : +c / +a) : +a / +c;
      check(Number.isInteger(r), 'multdiv_onezero: a whole-number answer');
      big = Math.max(big, r);
      return String(r);
    });
    check(p.prompt === 'Complete.' || /^Find the missing numbers?\.$/.test(p.prompt), 'multdiv_onezero: the prompt');
    return { answer: ans, score: [cZ(big)] };
  }
};

// the shared runner passes its helpers H; the solvers then count their checks with H.ok
let check = ok;
const solve = {};
Object.keys(raw).forEach((k) => {
  solve[k] = function (p, H) {
    const prev = check; check = (H && H.ok) || ok;
    try { return raw[k](p, H); } finally { check = prev; }
  };
});

// ---------------------------------------------------------- what to sweep
const tables = (op) => [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12].map((t) => (op ? { table: t, op } : { table: t }));
const PARAMS = {
  multdiv_groups: [{}], multdiv_array: [{}], multdiv_share: [{ kind: 'share' }, { kind: 'group' }], multdiv_double: [{ op: 'double' }, { op: 'half' }],
  multdiv_fact: tables('×').concat(tables('÷')), multdiv_missing: tables(), multdiv_compare: [{}], multdiv_tens: [{ op: '×' }, { op: '÷' }],
  multdiv_column: [{}], multdiv_area: [{}, { op: '÷' }], multdiv_divide: [{}], multdiv_remainder: [{}], multdiv_factors: [{}], multdiv_orderops: [{}], multdiv_machine: [{}], multdiv_three: [{}], multdiv_primefactors: [{}],
  multdiv_story: [{ kind: 'mul' }, { kind: 'share' }, { kind: 'group' }, { kind: 'needed' }, { kind: 'full' }],
  multdiv_family: [{}], multdiv_divfacts: [{}], multdiv_twofacts: [{}, { mix: 1 }, { mix: 2 }], multdiv_fourfacts: [{}],
  multdiv_doublefact: [{}, { h: 2 }, { h: 3 }, { h: 4 }, { h: 2, lead: 'Double, then double again: {a} × 4.' }, { h: 3, lead: 'Find {a} × {h}. Double it to find {a} × {h2}.' }, { h: 3, lead: 'Find {a} × {h2}. Use a {h}s fact.' }], multdiv_split: [{}, { factor: 7, parts: [5, 2] }, { factor: 11, parts: [10, 1] }, { factor: 12, parts: [10, 2] }, { factor: 9, parts: [6, 3] }, { factor: 6, parts: [5, 1] }],
  multdiv_adjust: [{}, { m: 9 }, { m: 11 }, { m: 99 }, { m: 101 }, { m: 999 }], multdiv_related: [{ op: '×' }, { op: '÷' }, { op: '×', tens: 1, side: 'b' }, { op: '×', side: 'b' }, { op: '×', tens: 1 }, { op: '÷', tens: 1 }], multdiv_timesas: [{}, { form: 'fill' }, { form: 'one' }, { form: 'div' }, { form: 'eq' }, { form: 'sent' }, { form: 'story' }],
  multdiv_nextfact: [{ dir: '+' }, { dir: '−' }], multdiv_divfactors: [{}],
  multdiv_combos: [{}, { unit: 1 }, { blank: 1 }, { blank: 1, style: 'menu' }, { kind: 'three' }, { kind: 'three', style: 'cafe' }, { kind: 'back' }],
  multdiv_timesword: ['bigger', 'times', 'smaller', 'moretimes'].flatMap((kind) => ['count', 'money', 'length', 'height', 'weight'].map((ctx) => ({ kind, ctx }))),
  multdiv_twostep: [{}, { unit: 1 }], multdiv_pkshare: [{}, { kind: 'left' }], multdiv_x5: [{}, { half: 'sign', verb: 'Find' }],
  multdiv_onezero: [{}, { forms: ['a×1', 'a×0'] }, { forms: ['a×1', '1×a', '0×a'] }, { forms: ['a÷1', 'a÷a'] }, { forms: ['1×?', 'a×?0'] }, { forms: ['?÷1', 'a÷?1'] }, { kind: 'vase' }, { kind: 'vase', k: 1 }]
};
// practice pages to check (also run by the shared runner)
const pages = [
  [[{ type: 'multdiv_fact', params: { grade: 'G3', table: 6, op: '×' } }], { count: 8, level: 'mixed' }],
  [[{ type: 'multdiv_groups', params: { grade: 'G2' } }, { type: 'multdiv_array', params: { grade: 'G2' } }, { type: 'multdiv_share', params: { grade: 'G2' } }], { count: 9, layout: 'sections' }],
  [[{ type: 'multdiv_column', params: { grade: 'G4' } }, { type: 'multdiv_divide', params: { grade: 'G4' } }, { type: 'multdiv_remainder', params: { grade: 'G4' } }], { count: 12, layout: 'mixed' }],
  [[{ type: 'multdiv_double', params: { grade: 'G1', op: 'half' } }], { count: 4, level: 'easier' }],
  [[{ type: 'multdiv_orderops', params: { grade: 'G5' } }, { type: 'multdiv_machine', params: { grade: 'G5' } }], { count: 10, level: 'harder' }],
  // round 3 (Dec 18): a page of 8 at the lesson's own lowest levels (the fewest different problems)
  [[{ type: 'multdiv_combos', params: { grade: 'G3', kind: 'three', style: 'cafe', tier: 0 } }], { count: 8, level: 'same' }],
  [[{ type: 'multdiv_combos', params: { grade: 'G3', kind: 'back', tier: 0 } }], { count: 8, level: 'same' }],
  [[{ type: 'multdiv_timesword', params: { grade: 'G4', kind: 'moretimes', ctx: 'money', tier: 0 } }], { count: 8, level: 'same' }],
  [[{ type: 'multdiv_timesword', params: { grade: 'G4', kind: 'times', ctx: 'height', tier: 1 } }], { count: 8, level: 'mixed' }],
  [[{ type: 'multdiv_onezero', params: { grade: 'G3', forms: ['a÷1', 'a÷a'], tier: 0 } }], { count: 8, level: 'same' }],
  [[{ type: 'multdiv_onezero', params: { grade: 'G3', kind: 'vase', tier: 0 } }], { count: 8, level: 'same' }],
  [[{ type: 'multdiv_twostep', params: { grade: 'G3', tier: 0, unit: 1 } }], { count: 8, level: 'mixed' }],
  [[{ type: 'multdiv_pkshare', params: { grade: 'PK', kind: 'left', tier: 0 } }], { count: 8, level: 'same' }],
  [[{ type: 'multdiv_pkshare', params: { grade: 'PK', tier: 1 } }], { count: 8, level: 'same' }]
];
const BOX_CM = { PK: 2.0, K: 2.0, G1: 1.5, G2: 1.5, G3: 1.2, G4: 1.2, G5: 1.2 };
const BANNED = /\btest\b|\bTA\b|—|colour|favourite|centre|metre|litre|grey|behaviour|neighbour/i;
const NAMES = /^(Omar|Noor|Mariam|Ali|Fatima|Hamad|Aisha|Yousef|Sara|Khalid|Maha|Saad) /;
const PICTURE = { multdiv_groups: 'always', multdiv_array: 'always', multdiv_share: 'always', multdiv_column: 'always', multdiv_area: 'always', multdiv_divide: 'always', multdiv_machine: 'always', multdiv_tens: 'never', multdiv_story: 'never', multdiv_missing: 'never', multdiv_compare: 'never', multdiv_factors: 'never', multdiv_orderops: 'never', multdiv_primefactors: 'never', multdiv_twofacts: 'always', multdiv_fourfacts: 'always', multdiv_divfacts: 'never', multdiv_doublefact: 'never', multdiv_adjust: 'never', multdiv_split: 'never', multdiv_related: 'never', multdiv_timesas: 'never', multdiv_nextfact: 'never', multdiv_divfactors: 'never', multdiv_combos: 'never', multdiv_timesword: 'never', multdiv_onezero: 'never', multdiv_twostep: 'never', multdiv_pkshare: 'always', multdiv_x5: 'never' };

function lt(a, b) { for (let i = 0; i < Math.max(a.length, b.length); i++) { if ((a[i] || 0) < (b[i] || 0)) return true; if ((a[i] || 0) > (b[i] || 0)) return false; } return false; }

function checkProblem(p, what) {
  const s = solve[p.type](p);
  // the answer: every part, digit for digit
  ok(s.answer.length === p.answerParts.length && s.answer.every((a, i) => a.replace(/,/g, '') === p.answerParts[i]), what + ': answer is correct');
  // joined boxes: one space per digit, commas between spaces, no decimal circles
  p.answerParts.forEach((part, i) => {
    const shown = s.answer[i] || '', b = p.boxes[i];
    if (b.symbol) { ok(b.n === 1 && /^[<>=]$/.test(part), what + ': symbol box'); return; }
    ok(b.n === shown.replace(/,/g, '').length, what + ': box has one space per digit');
    ok((shown.match(/,/g) || []).length === b.commas.length, what + ': commas sit between the spaces');
    ok(!b.point, what + ': no decimal circles for whole numbers');
  });
  ok(p.boxSize === BOX_CM[p.grade], what + ': box size for the grade');
  // pictures where the type always or never has one
  if (PICTURE[p.type] === 'always') ok(/^<svg/.test(p.picture), what + ': picture shown');
  if (PICTURE[p.type] === 'never') ok(!p.picture, what + ': no picture');
  // the answer is not on the student page
  const text = R.studentText(p), toks = (text.match(/\d[\d,.]*\d|\d/g) || []).map((x) => x.replace(/,/g, ''));
  if (p.type === 'multdiv_compare') ok(!/[<>=]/.test(p.frame), what + ': answer not on the student page');
  else if (p.type === 'multdiv_factors' || p.leak === 'joined') ok(text.replace(/\s+/g, ' ').indexOf(p.answer) < 0, what + ': answer not on the student page');
  else ok(!s.answer.some((a) => toks.includes(a.replace(/,/g, ''))), what + ': answer not on the student page');
  // steps: 2 to 6, short, teacher words, the last one gives the answer
  ok(p.steps.length >= 2 && p.steps.length <= 6, what + ': 2 to 6 steps');
  ok(p.steps.every((st) => st.text && st.text.split(' ').length <= 12 && st.say && st.change), what + ': each step is short, with teacher words');
  ok(p.steps[p.steps.length - 1].change.indexOf(s.answer[s.answer.length - 1]) >= 0, what + ': the last step fills the answer');
  // wording and names
  const visible = [p.prompt, p.story, p.frame, p.key.mistake, ...p.steps.map((x) => x.text + ' ' + x.say + ' ' + x.change)].join(' ');
  ok(!BANNED.test(visible), what + ': US spelling, no em dashes, no banned words');
  ok(!/<svg|<[a-z]/i.test(p.prompt + p.frame + p.story), what + ': text has no markup');
  if (p.story) ok(NAMES.test(p.story), what + ': story uses a name from the checked list');
  ok(p.key.mistake && p.key.mistake.length > 5, what + ': the key names a mistake');
  // pictures: arrow ends meet their heads (function machine), nothing outside the view box
  if (p.picture) {
    const w = +/viewBox="0 0 ([\d.]+) ([\d.]+)"/.exec(p.picture)[1], h = +/viewBox="0 0 ([\d.]+) ([\d.]+)"/.exec(p.picture)[2];
    const xs = [...p.picture.matchAll(/c?x="([\d.-]+)"/g)].map((m) => +m[1]), ys = [...p.picture.matchAll(/c?y="([\d.-]+)"/g)].map((m) => +m[1]);
    ok(xs.every((x) => x >= 0 && x <= w) && ys.every((y) => y >= 0 && y <= h), what + ': picture fits its frame');
    for (const m of p.picture.matchAll(/<line x1="[\d.]+" y1="([\d.]+)" x2="([\d.]+)" y2="[\d.]+" stroke="#555" stroke-width="3"\/><polygon points="([\d.]+),/g)) ok(Math.abs(+m[2] - +m[3]) < 0.01, what + ': arrow end meets its head');
    for (const m of p.picture.matchAll(/<line x1="([\d.]+)" y1="[\d.]+" x2="([\d.]+)" y2="([\d.]+)" stroke="#555" stroke-width="3" data-down="1"\/><polygon points="([\d.]+),([\d.]+) ([\d.]+),([\d.]+) /g)) {
      ok(+m[1] === +m[2] && Math.abs(+m[3] - +m[5]) < 0.01 && Math.abs(+m[6] - +m[2]) < 0.01 && +m[7] > +m[3], what + ': down arrow end meets its head');
    }
  }
  return s;
}

// G5 factor pairs: the row count is the same for every number in a tier (it does not tell how many pairs),
// and it is never less than the most pairs a number in that tier has.
function extraChecks(okf, RUNS) {
  const tiers = R.tiers('multdiv_factors', { grade: 'G5' });
  tiers.forEach((t, i) => {
    const rows = new Set(); let most = 0;
    for (let seed = 1; seed <= Math.max(200, RUNS * 4); seed++) {
      const p = R.generate('multdiv_factors', { grade: 'G5', tier: i }, 'same', seed), n = +/pairs of (\d+)/.exec(p.prompt)[1];
      rows.add(p.boxes.length / 2); most = Math.max(most, factorsOf(n).filter((x) => x * x <= n).length);
    }
    okf(rows.size === 1, 'multdiv_factors G5 tier ' + i + ': the same number of rows for every number');
    okf([...rows][0] >= most, 'multdiv_factors G5 tier ' + i + ': enough rows for the most pairs');
  });
}

// run every type, grade and parameter set
function run(RUNS) {
  RUNS = RUNS || 60;
  let problems = 0;
  for (const type of Object.keys(PARAMS)) {
    for (const grade of R.TYPES[type].grades) {
      for (const params of PARAMS[type]) {
        const P = Object.assign({ grade }, params), what = type + ' ' + grade + ' ' + JSON.stringify(params);
        for (let seed = 1; seed <= RUNS; seed++) {
          const e = R.generate(type, P, 'easier', seed), s = R.generate(type, P, 'same', seed), h = R.generate(type, P, 'harder', seed);
          problems += 3;
          const se = checkProblem(e, what), ss = checkProblem(s, what), sh = checkProblem(h, what);
          if (seed <= 5) ok(JSON.stringify(R.generate(type, P, 'same', 'v' + seed)) === JSON.stringify(s), what + ': same code, same problem');
          ok(lt(se.score, ss.score), what + ': easier is easier than same');
          ok(lt(ss.score, sh.score), what + ': harder is harder than same');
        }
        const sigs = new Set(); for (let seed = 1; seed <= 20; seed++) sigs.add(R.signature(R.generate(type, P, 'same', seed)));
        ok(sigs.size >= 3, what + ': codes give new problems');
        const ex = R.example(type, P, 7);
        ok(ex.example && ex.steps.length >= 2 && ex.type === type, what + ': example twin');
        checkProblem(ex, what + ' example');
        // the lesson's own problem rebuilds from its values (Original)
        const s1 = R.generate(type, P, 'same', 1), o = R.build(type, P, s1.values);
        ok(o.answer === s1.answer && o.prompt === s1.prompt && o.picture === s1.picture, what + ': original rebuilds');
        checkProblem(o, what + ' original');
      }
    }
  }
  // the lessons' own problems (def.demo) rebuild and solve
  for (const type of Object.keys(PARAMS)) (R.TYPES[type].demo || []).forEach((d, i) => { problems++; checkProblem(R.build(type, d.params, d.values), type + ' original ' + i); });
  // practice pages
  for (const [items, opts] of pages) for (let seed = 1; seed <= Math.max(5, RUNS / 4); seed++) {
    const pg = R.practicePage(items, opts, seed), what = 'practice ' + items.map((i) => i.type).join('+');
    ok(pg.problems.length === opts.count && pg.key.length === opts.count, what + ': count');
    const sigs = pg.problems.map((p) => R.signature(p));
    ok(new Set(sigs).size === sigs.length, what + ': no duplicate problems');
    ok(pg.problems.every((p, i) => pg.key[i].answer === p.answer), what + ': key matches page');
    pg.problems.forEach((p) => { problems++; checkProblem(p, what); });
    ok(JSON.stringify(R.practicePage(items, opts, 'v' + seed)) === JSON.stringify(pg), what + ': same code, same page');
  }
  extraChecks(ok, RUNS);
  // speed
  const t1 = Date.now(); for (let i = 0; i < 200; i++) R.generate('multdiv_column', { grade: 'G5' }, 'harder', i);
  ok((Date.now() - t1) / 200 < 50, 'speed: under 50 ms a problem');
  return problems;
}

module.exports = { strand: 'multdiv', strandId: 'multiplication-division-operations', solve, params: PARAMS, pages, checkProblem, run, extra: (H, RUNS) => extraChecks(H.ok, RUNS), stats: () => ({ pass, fail, fails }) };

if (require.main === module) {
  const t0 = Date.now(), problems = run(+(process.argv[2] || 60));
  console.log(`multdiv: ${problems} problems, ${pass} checks passed, ${fail} failed (${((Date.now() - t0) / 1000).toFixed(1)} s)`);
  for (const k in fails) console.log('  ' + fails[k] + ' x ' + k);
  process.exit(fail ? 1 : 0);
}
