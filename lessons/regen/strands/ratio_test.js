// Independent solvers for the percent and ratio types (lessons/regen/strands/ratio.js), run by the shared runner
// (node lessons/regen/strands_test.js 60 ratio). Every answer is worked out from the student text and the picture, never from p.values.
'use strict';
const N = (s) => Number(String(s).replace(/[QR ,]/g, ''));
const S = (x) => Number(x).toLocaleString('en-US', { maximumFractionDigits: 6 });
const money = (x) => { const c = Math.round(x * 100); return c % 100 ? S(Math.floor(c / 100)) + '.' + String(c % 100).padStart(2, '0') : S(c / 100); };
const near = (a, b) => Math.abs(a - b) < 1e-9;
function gcd(a, b) { while (b) [a, b] = [b, a % b]; return a; }
// an amount as a share of 1: "3/5", "0.35", "35%"
function amount(s) { s = String(s).trim(); if (s.endsWith('%')) return +s.slice(0, -1) / 100; if (s.includes('/')) { const [a, b] = s.split('/'); return +a / +b; } return +s; }
const hard = (pc) => [[50, 10], [20, 25, 30, 40, 60], [70, 80, 90, 75, 5], [15, 35, 45, 55, 65], [1, 99]].findIndex((a) => a.includes(pc));
const den = (d) => +d === 10 ? 0 : [2, 4, 5].includes(+d) ? 1 : 2;
const pcs = (pc) => pc % 10 === 0 ? 0 : pc < 10 ? 2 : 1;                // p2d: tens, two digits, ones
const big = (...a) => { const m = Math.max(...a); return m <= 3 ? 0 : m <= 6 ? 1 : 2; };
const cells = (svg) => { const a = [...svg.matchAll(/data-cell="([01])"/g)].map((m) => +m[1]); return [a.filter(Boolean).length, a.length]; };
const count = (svg, c, H) => (H.part(svg, c).match(/<circle/g) || []).length;
const rows = (p, f) => p.choices.rows.map((r) => (f(r.text) ? 'True' : 'False'));
const pickOne = (p, f) => { const ok = p.choices.items.map((x, i) => (f(x) ? i : -1)).filter((i) => i >= 0); return { right: ok.length === 1 ? ok[0] : -1, answer: ['ABCD'[ok[0]]] }; };

const solve = {
  rp_pctof(p, H) {
    const m = /Find (\d+)% of (?:QR )?([\d,]+)\./.exec(p.prompt), pc = +m[1], n = N(m[2]), a = pc * n / 100;
    if (p.picture) { const [k, d] = cells(p.picture); H.ok(near(k / d, pc / 100) && H.svgTexts(p.picture).includes(S(n)), 'rp_pctof: the bar shows the percent and the number'); }
    const two = /^10% of/.test(p.frame) && p.frame.includes('\n');
    return { answer: two ? [S(n / 10), S(a)] : [S(a)], score: [two ? [[20, 30], [40, 60, 70], [80, 90]].findIndex((x) => x.includes(pc)) : hard(pc)] };
  },
  rp_pctshow(p) {
    const [k, d] = cells(p.picture), pc = 100 * k / d;
    return { answer: /not shaded/.test(p.prompt) ? [S(pc), S(100 - pc)] : [S(pc)], score: [d === 10 ? 0 : d === 100 ? (k % 10 ? 2 : 1) : d <= 5 ? 3 : 4] };
  },
  rp_pctconv(p) {
    const x = p.frame.split(' = ')[0], a = Math.round(amount(x) * 100), f = x.includes('/');
    const dec = S(a / 100);
    return { answer: f ? (/decimal/.test(p.prompt) ? [String(a), dec, String(a)] : [String(a), String(a)]) : x.endsWith('%') ? [dec] : [String(a)], score: [f ? den(x.split('/')[1]) : pcs(a)] };
  },
  rp_pcttf(p) {
    let score = 0;
    const answer = rows(p, (t) => {
      let m;
      if ((m = /^(\d+)% of ([\d,]+) = ([\d,]+)$/.exec(t))) { score = hard(+m[1]); return near(+m[1] * N(m[2]) / 100, N(m[3])); }
      if ((m = /^(\S+) is (greater|less) than (\d+)%\.$/.exec(t))) { score = m[1].includes('/') ? den(m[1].split('/')[1]) : 0; const d = amount(m[1]) - +m[3] / 100; return m[2] === 'greater' ? d > 0 : d < 0; }
      if ((m = /^(\d+)% = (\d+)%? ([+−×]) (\d+)%$/.exec(t))) { const a = +m[2], b = +m[4]; score = Math.max(score, m[3] === '+' ? 0 : b % 10 ? 2 : 1); return +m[1] === (m[3] === '+' ? a + b : m[3] === '−' ? a - b : a * b); }
      m = /^(\S+) = (\d+)%$/.exec(t); score = m[1].includes('/') ? 1 + den(m[1].split('/')[1]) : 0; return near(amount(m[1]), +m[2] / 100);
    });
    return { answer, score: [score] };
  },
  rp_pctpick(p) {
    let m, o;
    if ((m = /percent is equal to (\d+)\/(\d+)/.exec(p.prompt))) { o = pickOne(p, (x) => near(amount(x), m[1] / m[2])); o.score = [den(m[2])]; }
    else if ((m = /decimal is equal to (\d+)%/.exec(p.prompt))) { o = pickOne(p, (x) => near(+x, m[1] / 100)); o.score = [[0, 2, 1][pcs(+m[1])]]; }
    else if ((m = /fraction is equal to (\d+)%/.exec(p.prompt))) { o = pickOne(p, (x) => near(amount(x), m[1] / 100)); o.score = [pcs(+m[1])]; }
    else if (/greatest/.test(p.prompt)) { const v = p.choices.items.map(amount), mx = Math.max(...v); o = pickOne(p, (x) => amount(x) === mx); o.score = [den(p.choices.items.find((x) => x.includes('/')).split('/')[1])]; }
    else if ((m = /finds (\d+)% of ([\d,]+)/.exec(p.prompt))) { const a = m[1] * N(m[2]) / 100; o = pickOne(p, (x) => { const [l, op, r] = x.split(' '); return near(op === '÷' ? N(l) / +r : op === '×' ? N(l) * +r : N(l) - +r, a); }); o.score = [[[50, 10], [25, 1], [20, 5]].findIndex((x) => x.includes(+m[1]))]; }
    else { m = /What is (\d+)% of ([\d,]+)/.exec(p.prompt); o = pickOne(p, (x) => near(N(x), m[1] * N(m[2]) / 100)); o.score = [hard(+m[1])]; }
    return o;
  },
  rp_pctclaim(p) {
    let m = /“(\d+)% of ([\d,]+) is ([\d,]+)\.”/.exec(p.story), a, ok, score;
    if (m) { a = m[1] * N(m[2]) / 100; ok = N(m[3]) === a; score = hard(+m[1]); }
    else { m = /“(\S+) is (\d+)%\.”/.exec(p.story); a = Math.round(amount(m[1]) * 100); ok = +m[2] === a; score = m[1].includes('/') ? den(m[1].split('/')[1]) : a % 10 ? 1 : 0; }
    return { answer: [S(a)], right: ok ? 0 : 1, score: [score] };
  },
  rp_ratio(p, H) {
    const cs = /ratio of (\w+) to (\w+)(?: to (\w+))?\./.exec(p.prompt).slice(1).filter(Boolean);
    const say = (c) => p.picture ? count(p.picture, c, H) : +new RegExp('(\\d+) ' + c).exec(p.story)[1], v = cs.map(say);
    return { answer: (/Then write/.test(p.prompt) ? v.concat([v[1], v[0]]) : v).map(String), score: [big(...v.slice(0, 2))] };
  },
  rp_forevery(p, H) {
    let m;
    if (p.picture) { m = /\[\] (\w+), there are \[\] (\w+)/.exec(p.frame); const v = [count(p.picture, m[1], H), count(p.picture, m[2], H)]; return { answer: v.map(String), score: [big(...v)] }; }
    if ((m = /There are (\d+) \w+ and (\d+) \w+\./.exec(p.prompt))) { const g = gcd(+m[1], +m[2]); return { answer: [String(m[1] / g), String(m[2] / g)], score: [g <= 3 ? 0 : g <= 5 ? 1 : 2] }; }
    m = /there are (\d+) .* There are (\d+) /.exec(p.prompt);
    return { answer: [String(m[2] / m[1])], score: [+m[1] <= 3 ? 0 : +m[1] <= 6 ? 1 : 2] };
  },
  rp_scale(p) {
    const m = / = (\d+) : (\d+)\. There are (\d+) (in all)?/.exec(p.prompt), a = +m[1], b = +m[2], n = +m[3];
    return { answer: [S(m[4] ? n / (a + b) * a : n / a * b)], score: [a === 1 ? 0 : a <= 3 ? 1 : 2] };
  },
  rp_ratiofrac(p) {
    let m = / = (\d+) : (\d+)\./.exec(p.prompt);
    if (m) { const a = +m[1], b = +m[2]; return { answer: /parts/.test(p.prompt) ? [String(a + b)] : [String(a), String(a + b)], score: [big(a, b)] }; }
    m = /^(\d+)\/(\d+) of/.exec(p.prompt); const a = +m[1], b = m[2] - m[1];
    return { answer: [String(a), String(b)], score: [big(a, b)] };
  },
  rp_ratiopick(p, H) {
    const same = (x, a, b) => { const [c, d] = x.split(' : ').map(Number); return c * b === d * a; }, lv = (a) => (a === 1 ? 0 : a <= 3 ? 1 : 2);
    let m = /same as (\d+) : (\d+)\?/.exec(p.prompt);
    if (m) { const o = pickOne(p, (x) => same(x, +m[1], +m[2])); o.score = [lv(+m[1])]; return o; }
    if (p.picture) {
      let v = [];
      const answer = rows(p, (t) => { let q = /^(\w+) : (\w+) = (\d+) : (\d+)$/.exec(t); if (q) { v = [count(p.picture, q[1], H), count(p.picture, q[2], H)]; return v[0] === +q[3] && v[1] === +q[4]; } q = /are (\d+) parts/.exec(t); return +q[1] === v[0] + v[1]; });
      return { answer, score: [big(...v)] };
    }
    let a;
    const answer = rows(p, (t) => { const q = /^(\d+ : \d+) is the same as (\d+) : (\d+)\.$/.exec(t); a = +q[2]; return same(q[1], a, +q[3]); });
    return { answer, score: [lv(a)] };
  },
  rp_rate(p) {
    const m = /^(\d+) .*? (?:holds?|costs?) (?:QR )?([\d,.]+?)(?:\.| )/.exec(p.prompt.replace(/(\d)\. Find/, '$1 . Find')), b = +/(?:cost of|in) (\d+) /.exec(p.prompt)[1], a = +m[1], t = N(m[2]), c = t / a * b, score = [t % 1 ? 3 : a === 1 ? 0 : b % a === 0 ? 1 : 2];
    if (p.choices) { const o = pickOne(p, (x) => near(N(x), c)); o.score = score; return o; }
    return { answer: [money(c)], score };
  },
  rp_addmul(p) {
    const lv = (a) => (a <= 3 ? 0 : a <= 6 ? 1 : 2);
    if (p.choices) { let a; const answer = rows(p, (t) => { let m = /^(\d+) is (\d+) more than (\d+)\.$/.exec(t); if (m) { a = +m[3]; return m[1] - m[3] === +m[2]; } m = /^(\d+) is (\d+) times the size of (\d+)\.$/.exec(t); a = +m[3]; return +m[1] === m[2] * m[3]; }); return { answer, score: [lv(a)] }; }
    let m = /^Link (\d+) and (\d+) by adding/.exec(p.prompt);
    if (m) return { answer: [String(m[2] - m[1]), String(m[2] / m[1])], score: [lv(+m[1])] };
    m = /^(\d+), (\d+), /.exec(p.prompt); const a = +m[1], b = +m[2];
    return { answer: [String(b + b - a), String(b * b / a)], score: [lv(a)] };
  },
  rp_times(p, H) {
    const w = (s) => (/^twice/i.test(s) ? 2 : +/\d+/.exec(s)[0]), lv = (a, m) => (m === 2 ? 0 : a <= 6 ? 1 : 2);
    let m;
    if (p.picture) { m = /as many (\w+) as (\w+)\./.exec(p.frame); const k = count(p.picture, m[1], H) / count(p.picture, m[2], H); return { answer: [String(k)], score: [k === 2 ? 0 : k === 3 ? 1 : 2] }; }
    if ((m = /number is (twice|\d+ times) as many as (\d+)/.exec(p.prompt))) { const o = pickOne(p, (x) => +x === w(m[1]) * m[2]); o.score = [lv(+m[2], w(m[1]))]; return o; }
    if ((m = /“(Twice|\d+ times) as many as (\d+) is (\d+)\.”/.exec(p.story))) { const a = w(m[1]) * m[2], ok = a === +m[3]; return { answer: [String(a)], right: ok ? 0 : 1, score: [lv(+m[2], w(m[1]))] }; }
    m = /has (\d+) \w+\. .* has (twice|\d+ times) as many/.exec(p.story);
    return { answer: [String(m[1] * w(m[2]))], score: [lv(+m[1], w(m[2]))] };
  }
};
const kinds = {
  rp_pctof: ['one', 'bar', 'money', 'two'],
  rp_pctshow: ['one', 'both'],
  rp_pctconv: ['f2p', 'all', 'p2d', 'd2p'],
  rp_pcttf: ['eq', 'of', 'way', 'cmp'],
  rp_pctpick: ['frac', 'pfrac', 'dec', 'great', 'calc', 'of'],
  rp_pctclaim: ['dec', 'frac', 'of'],
  rp_ratio: ['two', 'both', 'words', 'three'],
  rp_forevery: ['pic', 'simple', 'find'],
  rp_scale: ['one', 'all'],
  rp_ratiofrac: ['frac', 'parts', 'ratio'],
  rp_ratiopick: ['pick', 'tf', 'order'],
  rp_rate: ['cost', 'count', 'pick'],
  rp_addmul: ['link', 'next', 'tf'],
  rp_times: ['find', 'pic', 'pick', 'tf']
};
const params = {};
Object.keys(solve).forEach((t) => { params[t] = kinds[t].map((k) => ({ k })); });
const pages = [
  [[{ type: 'rp_pctof', params: { grade: 'G5', k: 'one' } }], { count: 8, level: 'mixed' }],
  [[{ type: 'rp_scale', params: { grade: 'G5', k: 'all' } }, { type: 'rp_pctconv', params: { grade: 'G5', k: 'f2p' } }], { count: 8, layout: 'sections' }]
];
module.exports = { strand: 'ratio', solve, params, pages, storyNoName: true };
