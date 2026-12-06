// Independent solvers for the Grade 6 enrichment types (lessons/regen/strands/grade6.js), run by the shared runner
// (node lessons/regen/strands_test.js 60 grade6). Every answer is worked out from the student text, never from p.values.
'use strict';
function gcd(a, b) { while (b) [a, b] = [b, a % b]; return a; }
const n = (s) => Number(String(s).replace(/,/g, ''));
const fmt = (x) => Number(x).toLocaleString('en-US', { maximumFractionDigits: 6 });
// exact decimals: '23.45' -> [2345, 2]
function dp(s) { const p = String(s).split('.'); return [Number(p[0].replace(/,/g, '') + (p[1] || '')), (p[1] || '').length]; }
function dstr(u, d) { let s = String(u); while (s.length <= d) s = '0' + s; let o = d ? s.slice(0, s.length - d) + '.' + s.slice(s.length - d) : s; if (o.includes('.')) o = o.replace(/0+$/, '').replace(/\.$/, ''); return o; }
const SUP = { '²': 2, '³': 3, '⁴': 4, '⁵': 5, '⁶': 6, '⁷': 7 };

const solve = {
  g6_fracdiv(p) {
    const m = /^(\d+)\/(\d+) ÷ (\d+)\/(\d+) = \[\]$/.exec(p.frame), a = +m[1], b = +m[2], c = +m[3], d = +m[4];
    let x = a * d, y = b * c; const g = gcd(x, y); x /= g; y /= g;
    return { answer: y === 1 ? [String(x)] : [String(x), String(y)], score: [y !== 1 ? 2 : a === 1 && c === 1 ? 0 : 1] };
  },
  g6_longdiv(p) {
    const m = /^([\d,]+) ÷ (\d+) = \[\]$/.exec(p.frame), N = n(m[1]), d = +m[2];
    return { answer: [fmt(N / d)], score: [String(N).length] };
  },
  g6_decimal(p) {
    const m = /^([\d.]+) (\+|−|×) ([\d.]+) = \[\]$/.exec(p.frame), A = dp(m[1]), B = dp(m[3]), op = m[2];
    let r;
    if (op === '×') r = dstr(A[0] * B[0], A[1] + B[1]);
    else { const D = Math.max(A[1], B[1]), a = A[0] * 10 ** (D - A[1]), b = B[0] * 10 ** (D - B[1]); r = dstr(op === '+' ? a + b : a - b, D); }
    return { answer: [r], score: [['+', '−', '×'].indexOf(op)] };
  },
  g6_gcf(p) {
    const m = /(greatest common factor|least common multiple) of (\d+) and (\d+)/.exec(p.prompt), a = +m[2], b = +m[3], g = gcd(a, b);
    const lcm = m[1][0] === 'l';
    return { answer: [String(lcm ? a / g * b : g)], score: [lcm ? 2 : Math.max(a, b) > 30 ? 1 : 0] };
  },
  g6_ratio(p) {
    let m = /^(\d+) : (\d+) = (\d+) : \[\]$/.exec(p.frame);
    if (m) { const a = +m[1], b = +m[2], c = +m[3]; return { answer: [String(b * c / a)], score: [c % a === 0 ? 0 : 2] }; }
    m = /^(\d+) : (\d+) = \[\] : (\d+)$/.exec(p.frame);
    const a = +m[1], b = +m[2], d = +m[3];
    return { answer: [String(a * d / b)], score: [1] };
  },
  g6_percent(p) {
    let m = /^Find (\d+)% of ([\d,]+)\.$/.exec(p.prompt);
    if (m) { const pc = +m[1], w = n(m[2]); return { answer: [fmt(pc * w / 100)], score: [[10, 25, 50].includes(pc) ? 0 : 1] }; }
    m = /^(\d+)% of a number is ([\d,]+)\./.exec(p.prompt);
    return { answer: [fmt(n(m[2]) * 100 / +m[1])], score: [2] };
  },
  g6_exponent(p) {
    const m = /^Find (\d+)([²³⁴⁵⁶⁷])\.$/.exec(p.prompt), b = +m[1], e = SUP[m[2]];
    return { answer: [fmt(b ** e)], score: [b === 10 ? 0 : e <= 3 ? 1 : 2] };
  },
  g6_expression(p) {
    const x = +/when x = (\d+)\./.exec(p.prompt)[1];
    let m = /^Find (\d+)x \+ (\d+) when/.exec(p.prompt);
    if (m) return { answer: [String(+m[1] * x + +m[2])], score: [0] };
    m = /^Find (\d+)\(x \+ (\d+)\) when/.exec(p.prompt);
    if (m) return { answer: [String(+m[1] * (x + +m[2]))], score: [1] };
    m = /^Find x² \+ (\d+)x when/.exec(p.prompt);
    return { answer: [String(x * x + +m[1] * x)], score: [2] };
  },
  g6_equation(p) {
    let m = /^Solve x \+ (\d+) = (\d+)\.$/.exec(p.prompt);
    if (m) return { answer: [String(+m[2] - +m[1])], score: [0] };
    m = /^Solve (\d+)x = (\d+)\.$/.exec(p.prompt);
    if (m) return { answer: [String(+m[2] / +m[1])], score: [1] };
    m = /^Solve x ÷ (\d+) = (\d+)\.$/.exec(p.prompt);
    return { answer: [String(+m[2] * +m[1])], score: [2] };
  },
  g6_triangle(p, H) {
    const m = /base (\d+) cm and height (\d+) cm/.exec(p.prompt), b = +m[1], h = +m[2];
    const t = H.svgTexts(p.picture);
    H.ok(t.includes(b + ' cm') && t.includes(h + ' cm'), 'g6_triangle: the picture labels the base and the height');
    const kind = /stroke-dasharray="4 4"/.test(p.picture) ? 2 : /stroke-dasharray/.test(p.picture) ? 1 : 0;
    return { answer: [fmt(b * h / 2)], score: [kind] };
  },
  g6_mean(p) {
    const xs = /^Find the mean of ([\d, ]+)\.$/.exec(p.prompt)[1].split(', ').map(Number);
    return { answer: [String(xs.reduce((a, b) => a + b, 0) / xs.length)], score: [xs.length] };
  }
};
// fraction answers: the whole fraction as written must not be on the page
const leak = {
  g6_fracdiv(p, text) { const a = solve.g6_fracdiv(p).answer, s = a.join('/'); return new RegExp('(^|[^\\d/])' + s.replace(/\//g, '\\/') + '($|[^\\d/])').test(text.replace(/\s+/g, ' ')); }
};
const params = {};
Object.keys(solve).forEach((t) => { params[t] = [{}]; });
const pages = [
  [[{ type: 'g6_percent', params: { grade: 'G5' } }], { count: 8, level: 'mixed' }],
  [[{ type: 'g6_fracdiv', params: { grade: 'G5' } }, { type: 'g6_equation', params: { grade: 'G5' } }], { count: 8, layout: 'sections' }]
];
module.exports = { strand: 'grade6', solve, leak, params, pages, storyNoName: true };
