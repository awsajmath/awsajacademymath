// Checker for scales2.js: every answer is read from the picture.   node lessons/regen/strands/scales2_test.js [runs]
'use strict';
const C = (x) => Number(x).toLocaleString('en-US'), num = (s) => Number(String(s).replace(/,/g, ''));
const part = (p, n, i = 0) => { const m = [...p.matchAll(new RegExp('<g data-part="' + n + '"([^>]*)>([\\s\\S]*?)</g>', 'g'))][i]; return m ? { a: m[1], b: m[2] } : null; }, parts = (p, n) => [...p.matchAll(new RegExp('<g data-part="' + n + '"([^>]*)>([\\s\\S]*?)</g>', 'g'))].map((m) => ({ a: m[1], b: m[2] }));
const lines = (s) => [...s.matchAll(/<line x1="([\d.-]+)" y1="([\d.-]+)" x2="([\d.-]+)" y2="([\d.-]+)"/g)].map((m) => m.slice(1).map(Number)), rects = (s) => [...s.matchAll(/<rect x="([\d.-]+)" y="([\d.-]+)" width="([\d.]+)" height="([\d.]+)"/g)].map((m) => m.slice(1).map(Number));
const labs = (s) => [...s.matchAll(/<text x="([\d.-]+)" y="([\d.-]+)"[^>]*data-scale="1"[^>]*>([^<]+)</g)].map((m) => ({ x: +m[1], y: +m[2], t: m[3], n: num(m[3].replace(/ .*/, '')) })), dx = (o) => +/data-x="([\d.]+)"/.exec(o.a)[1];
const near = (a, b, e = 0.02) => Math.abs(a - b) < e;
const lin = (L, x) => { const a = L[0], b = L[L.length - 1]; return a.n + (b.n - a.n) * (x - a.x) / (b.x - a.x); };
const solve = {
  ms_scale(p, H) {
    const w = 'ms_scale', L = labs(p.picture), t = lines(part(p.picture, 'scale').b).filter((q) => q[0] === q[2]), n = t.length - 1, kg = /kg/.test(L[0].t), v = (kg ? 1000 : L[1].n - L[0].n) / n, sc = kg ? { 10: 0, 5: 1, 4: 2 }[n] : L[1].n > 200 || L[1].n === 120 ? 2 : L[1].n === 200 || (L[1].n === 100 && n > 3 && n < 6) ? 1 : 0, X = parts(p.picture, 'arrow').map(dx);
    t.forEach((q, i) => H.ok(near(q[0], t[0][0] + i * (t[n][0] - t[0][0]) / n, 0.2), w + ': equal intervals')); H.ok(Number.isInteger(v), w + ': whole intervals');
    const at = X.map((x) => Math.round((x - t[0][0]) / (t[1][0] - t[0][0]))); X.forEach((x, i) => H.ok(near(x, t[at[i]][0], 0.2), w + ': the arrow is on a mark'));
    let a; if (/worth/.test(p.prompt)) a = [v]; else if (kg) a = (/Each/.test(p.frame) ? [v] : []).concat([L[0].n, v * at[0]]); else if (/marks\.$/.test(p.prompt)) a = t.slice(1, -1).map((q, i) => v * (i + 1)); else a = (/Each/.test(p.frame) ? [v] : []).concat(at.map((i) => i * v));
    return { answer: a.map(C), score: [sc] };
  },
  ms_dial(p, H) {
    const w = 'ms_dial', L = labs(p.picture), l = lines(part(p.picture, 'pointer').b)[0], ang = (x, y) => (Math.atan2(y, x) * 180 / Math.PI + 90 + 360) % 360, a = ang(l[2] - 154, l[3] - 176), step = L[1].n - L[0].n, max = step * L.length; let v = a / 360 * max;
    L.forEach((q) => H.ok(Math.abs(((ang(q.x - 154, q.y - 9 - 176) - 360 * q.n / max + 540) % 360) - 180) < 2, w + ': the numbers sit in the right place'));
    if (/kg \[\]/.test(p.frame)) { v = Math.round(v * 10) / 10; const g = Math.round((v % 1) * 1000); return { answer: [String(Math.floor(v + 1e-9)), String(g)], score: [g === 100 || g === 500 ? 0 : g < 500 ? 1 : 2] }; }
    if (/kg/.test(p.frame)) return { answer: [String(Math.round(v))], score: [max] }; v = Math.round(v); return { answer: [String(v)], score: [v % 10 === 0 ? 0 : v % 10 < 5 ? 1 : 2] };
  },
  ms_pitcher(p, H) {
    const w = 'ms_pitcher', wr = rects(part(p.picture, 'water').b)[0], L = labs(p.picture).map((q) => ({ n: /mL/.test(q.t) || !/L/.test(q.t) ? q.n : q.n * 1000, y: q.y - 8 })), bot = wr[1] + wr[3], one = L[L.length - 1], per = one.n / (bot - one.y); if (!L.some((q) => q.n === 0)) L.push({ n: 0, y: bot });
    L.forEach((q) => H.ok(near((bot - q.y) * per, q.n, one.n / 100), w + ': the numbers are in the right place')); const raw = (bot - wr[1]) * per, m = lines(p.picture).filter((q) => q[0] === 120 && q[2] < 200).map((q) => Math.round((bot - q[1]) * per / 5) * 5), v = m.reduce((a, b) => (Math.abs(b - raw) < Math.abs(a - raw) ? b : a)); H.ok(Math.abs(raw - v) < one.n / 80, w + ': the water is on a mark');
    const g = m.sort((a, b) => a - b)[0], a = [v]; if (/L \[\] mL|\[\] L/.test(p.frame)) { a.pop(); a.push(Math.floor(v / 1000), v % 1000); } if (/Each/.test(p.frame)) a.unshift(g); return { answer: a.map(C), score: [one.n === 100 || L.length > 4 ? (v % 20 === 0 ? 0 : v % 10 === 0 ? 1 : 2) : /3 L</.test(p.picture) ? 4 : /2 L</.test(p.picture) ? (g > 200 ? 0 : 1) : /500 mL</.test(p.picture) ? { 500: 0, 250: 0, 100: 1, 50: 2 }[g] : g === 100 ? 2 : 1] };
  },
  ms_weights(p, H) { const g = parts(p.picture, 'weight').map((q) => +/>(\d+) g</.exec(q.b)[1]); if (/\+/.test(p.frame)) H.ok(p.frame.split(' = ')[0].split(' + ').map(Number).join() === g.join(), 'ms_weights: the weights fit the words'); return { answer: [String(g.reduce((a, b) => a + b, 0))], score: [g.length] }; },
  ms_therm(p, H) {
    const w = 'ms_therm', read = (s) => { const L = labs(s), q = rects(part(s, 'red').b)[0]; return lin(L, q[0] + q[2]); }, marks = lines(p.picture).filter((q) => q[0] === q[2]).map((q) => q[0]), L = labs(p.picture);
    if (p.choices) { const h = p.picture.split('data-part="B"'), a = read(h[0]), b = read(h[1]), up = /warmer/.test(p.prompt), i = (a > b) === up ? 0 : 1, d = Math.round(Math.abs(a - b)); return { answer: ['AB'[i]], right: i, score: [d >= 10 ? 0 : d > 2 ? 1 : 2] }; }
    const s = Math.round(lin(L, marks[1]) - lin(L, marks[0])), v = Math.round(read(p.picture)); return { answer: /1 mark/.test(p.frame) ? [String(s), String(v)] : [String(v)], score: [L.length > 3 ? 2 : s === 5 ? 0 : 1] };
  },
  ms_inch(p, H) {
    const w = 'ms_inch', L = labs(p.picture); if (/ mm/.test(p.frame)) { const a = parts(p.picture, 'arrow').map((q) => Math.round(lin(L, dx(q)))); return { answer: a.map(String), score: [L.length] }; }
    let x; const ar = part(p.picture, 'arrow'); if (ar) x = lin(L, dx(ar)); else { const t = part(p.picture, 'thing'), a = +/data-x0="([\d.]+)"/.exec(t.a)[1]; H.ok(near(lin(L, a), 0), w + ': starts at 0'); x = lin(L, +/data-x1="([\d.]+)"/.exec(t.a)[1]); }
    const d = /half/.test(p.prompt) ? 2 : 4, W = Math.floor(x + 1e-3), f = Math.round((x - W) * d); H.ok(near(x, W + f / d), w + ': ends on a mark'); return { answer: [String(W), String(f), String(d)], score: [L.length] };
  },
  ms_cubelen(p, H) {
    const w = 'ms_cubelen', u = rects(part(p.picture, 'units').b); let n;
    const t = part(p.picture, 'thing'); if (!t) n = u.length; else { const clips = / rx=/.test(part(p.picture, 'units').b), a = +/data-x0="([\d.]+)"/.exec(t.a)[1], b = +/data-x1="([\d.]+)"/.exec(t.a)[1], U = clips ? u.filter((q) => q[3] === 20).map((q) => [q[0] - 2, 0, q[2] + 4]) : u; n = U.filter((q) => q[0] >= a - 0.5 && q[0] + q[2] <= b + 0.5).length; H.ok(near(n * U[0][2], b - a, 0.5), w + ': the ends meet the cubes'); const s = /starts over (?:cube|paper clip) (\d+)/.exec(p.prompt); if (s) H.ok(near(U[s[1] - 1][0], a, 0.5), w + ': starts where the words say'); }
    if (p.choices) { const s = +/is (\d+) /.exec(p.prompt)[1], i = s === n ? 0 : 1; return { answer: [['Yes', 'No'][i]], right: i, score: [n] }; } return { answer: [String(n)], score: [n] };
  },
  ms_jumps(p, H) {
    const w = 'ms_jumps', j = [...p.picture.matchAll(/data-jump="([\d.]+),([\d.]+)"/g)].map((m) => [+m[1], +m[2]]), T = [...p.picture.matchAll(/[+−]10</g)].length, sg = j[0][1] > j[0][0] ? 1 : -1, one = Math.abs(j[0][1] - j[0][0]) / 10, a = +/<text[^>]*font-size="20"[^>]*>(\d+)</.exec(p.picture)[1], b = Math.round(j.reduce((s, q) => s + Math.abs(q[1] - q[0]), 0) / one); H.ok(b === T * 10 + j.length - T, w + ': jumps are the right size');
    const s = a + sg * b; if (/^\[\]/.test(p.frame)) { H.ok(new RegExp('>' + s + '<').test(p.picture), w + ': the end is shown'); return { answer: [a, b, s].map(String), score: [j.length] }; } const m = /^(\d+) ([+−]) (\d+)/.exec(p.frame); H.ok(+m[1] === a && +m[3] === b && (m[2] === '+') === (sg > 0), w + ': the jumps fit the sentence'); return { answer: [String(s)], score: [j.length] };
  }
};
const params = {
  ms_scale: ['worth', 'read', 'two', 'both', 'fill'].map((ask) => ({ ask })).concat(['read', 'both'].map((ask) => ({ ask, u: 'kg' }))), ms_dial: [{ kind: 'g' }, { kind: 'kg' }, { kind: 'kgg' }], ms_pitcher: [{}, { kind: 'L1' }, { kind: 'L1', both: 1 }, { kind: 'L1', half: 1 }, { kind: 'L2' }, { kind: 'L2', both: 1 }], ms_weights: [{}, { bare: 1 }],
  ms_therm: [{}, { bare: 1 }, { ask: 'warm' }, { ask: 'warm', cold: 1 }], ms_inch: [{ d: 2 }, { d: 4 }, { ask: 'mark', d: 4 }, { ask: 'mm' }, { ask: 'mm', one: 1 }], ms_cubelen: [{}, { unit: 'clips' }, { off: 1 }, { look: 'g1', off: 1 }, { look: 'g1' }, { tall: 1 }, { ask: 'claim' }, { ask: 'claim', off: 1 }], ms_jumps: [{}, { op: '−' }, { ask: 'write' }, { ask: 'write', op: '−' }, { tens: 1 }]
};
// the numbers of a scale are what the child reads (data-scale): the answer may be one of them, but nowhere else
const leakOf = (p, text, H) => {
  const t = H.R.studentText(Object.assign({}, p, { picture: p.picture.replace(/<text[^>]*data-scale="1"[^>]*>[^<]*<\/text>/g, '') }));
  if (p.leak === 'joined') return t.replace(/\s+/g, ' ').includes(p.answer);
  const toks = (t.match(/\d[\d,.]*\d|\d/g) || []).map((x) => x.replace(/,/g, '')); return p.answerParts.some((a) => toks.includes(String(a).replace(/,/g, '')));
};
const leak = { ms_dial: leakOf, ms_pitcher: leakOf, ms_scale: leakOf, ms_therm: leakOf, ms_inch: leakOf };
module.exports = { strand: 'scales2', strandId: 'measurement', solve, params, leak, storyNoName: true };
if (require.main === module) process.exit(require('child_process').spawnSync('node', [require('path').join(__dirname, '..', 'strands_test.js'), process.argv[2] || '60', 'scales2'], { stdio: 'inherit' }).status);
