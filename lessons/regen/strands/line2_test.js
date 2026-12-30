// Checker for line2.js: the Xs and the table are read from the picture.   node lessons/regen/strands/line2_test.js [runs]
'use strict';
const L = 'ABCDE', right = (p, i) => ({ answer: [p.choices.style === 'list' ? L[i] : p.choices.items[i]], right: i }), num = (s) => { const m = /^(\d+ )?(\d+)\/(\d+)|^(\d+)/.exec(s.trim()); return m[4] ? +m[4] : +(m[1] || 0) + m[2] / m[3]; }, eq = (a, b) => Math.abs(a - b) < 1e-9;
const solve = {
  ms_plot(p, H) {
    const d = +/data-d="(\d)"/.exec(p.picture)[1], xs = [...p.picture.matchAll(/data-x="(\d+)"/g)].map((m) => m[1] / d), sc = { score: [xs.length] }, q = p.prompt, amt = [...q.matchAll(/(?:are|than|above|s of) (\d+ \d+\/\d+|\d+\/\d+|\d+)/g)].map((m) => num(m[1])), n = (v) => xs.filter((x) => eq(x, v)).length; let A;
    if (/^Count all/.test(q)) A = xs.length; else if (/^Count the/.test(q)) A = n(amt[0]); else if (/longer than/.test(q)) A = xs.filter((x) => x > amt[0] + 1e-9).length; else if (/how many more/.test(q)) A = n(amt[0]) - n(amt[1]);
    else if (/most common/.test(q)) { const u = [...new Set(xs)].sort((a, b) => n(b) - n(a)); H.ok(n(u[0]) > n(u[1]), 'ms_plot: one most common'); A = u[0]; } else if (/difference/.test(q)) A = Math.max(...xs) - Math.min(...xs); else A = n(amt[0]) * amt[0];
    if (p.choices) { const h = p.choices.items.map((x) => eq(num(x), A)); H.ok(h.filter(Boolean).length === 1, 'ms_plot: 1 choice fits'); return Object.assign(right(p, h.indexOf(true)), sc); } return Object.assign({ answer: [String(A)] }, sc);
  },
  ms_ltab(p) {
    const t = (a) => [...p.picture.matchAll(new RegExp('data-' + a + '="1"[^>]*>([^<]+)<', 'g'))].map((m) => m[1]), nm = t('n'), v = t('v').map(Number), q = p.prompt, sc = { score: [nm.length] };
    if (/^Count/.test(q)) return Object.assign({ answer: [String(v.filter((x) => x === +/are (\d+)/.exec(q)[1]).length)] }, sc); if (/how much/.test(q)) { const o = nm.map((x, i) => [q.search(new RegExp('\\b' + x + '\\b')), v[i]]).filter((x) => x[0] >= 0).sort((a, b) => a[0] - b[0]); return Object.assign({ answer: [String(o[0][1] - o[1][1])] }, sc); }
    const k = nm[v.indexOf(/longest/.test(q) ? Math.max(...v) : Math.min(...v))]; return Object.assign(right(p, p.choices.items.indexOf(k)), sc);
  }
};
const params = { ms_plot: [].concat(...['count', 'all', 'longer', 'more', 'most', 'diff', 'total'].map((ask) => [1, 2, 4, 8].map((d) => ({ ask, d })))).concat([{ ask: 'diff', d: 4, u: 'kg', th: 'bag', long: 'heaviest' }, { ask: 'total', d: 4, u: 'liter', th: 'bottle' }]), ms_ltab: [{}, { ask: 'shortest', who: 1 }, { ask: 'count' }, { ask: 'diff' }, { ask: 'diff', who: 1, th: 'ribbon' }, { u: 'cm' }] };
const strip = (p) => p.picture.replace(/<text[^>]*data-scale="1"[^>]*>[^<]*<\/text>/g, ''), leak = { ms_plot(p) { const t = (p.prompt + ' ' + p.frame + ' ' + strip(p).replace(/<[^>]*>/g, ' ')).match(/\d+/g) || []; return t.includes(p.answer); } }; leak.ms_ltab = leak.ms_plot;
module.exports = { leak, strand: 'line2', strandId: 'measurement', solve, params, storyNoName: true };
if (require.main === module) process.exit(require('child_process').spawnSync('node', [require('path').join(__dirname, '..', 'strands_test.js'), process.argv[2] || '60', 'line2'], { stdio: 'inherit' }).status);
