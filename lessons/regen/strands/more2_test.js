// Checker for more2.js.   node lessons/regen/strands/more2_test.js [runs]
'use strict';
const L = 'ABCD', right = (p, i) => ({ answer: [p.choices.style === 'list' ? L[i] : p.choices.items[i]], right: i }), F = { week: [7, 'days'], year: [12, 'months'], day: [24, 'hours'], hour: [60, 'minutes'], minute: [60, 'seconds'] };
const tm = (s) => [...s.matchAll(/(\d+):(\d\d) ([ap])\.m/g)].map((m) => (m[1] % 12 + (m[3] === 'p' ? 12 : 0)) * 60 + +m[2]);
const solve = {
  ms_size(p, H) { const v = [...p.picture.matchAll(/data-s="(\d+)"/g)].map((m) => +m[1]), s = v.slice().sort((a, b) => a - b), g = Math.min(...s.slice(1).map((x, i) => x - s[i])); H.ok(g >= 30, 'ms_size: the sizes look different'); return Object.assign(right(p, v.indexOf(/big/.test(p.prompt) ? s[s.length - 1] : s[0])), { score: [v.length === 3 ? 0 : -g] }); },
  ms_ampm(p, H) {
    if (p.story) { const v = tm(p.story), o = v.slice().sort((a, b) => a - b).join(), h = p.choices.items.map((x) => tm(x).join() === o); H.ok(h.filter(Boolean).length === 1, 'ms_ampm: 1 order fits'); return Object.assign(right(p, h.indexOf(true)), { score: [v.some((x) => x % 720 < 60) ? 2 : v.every((x) => x < 720) || v.every((x) => x >= 720) ? 0 : 1] }); }
    const v = p.choices.items.map((x) => tm(x)[0]); return Object.assign(right(p, v.indexOf(/late/.test(p.prompt) ? Math.max(...v) : Math.min(...v))), { score: [v.length] });
  },
  ms_tfact(p) { const m = /(?:are )?(\d+)? ?(days|months|hours|minutes|seconds) (?:are )?in (\d) (week|year|day|hour|minute)/.exec(p.prompt), A = F[m[4]][0] * m[3], sc = { score: [m[3] > 1 ? 2 : p.choices && p.choices.items.length === 2 && !m[1] ? 0 : 1] }; if (m[2] !== F[m[4]][1]) throw new Error('ms_tfact: units'); if (m[1]) return Object.assign(right(p, +m[1] === A ? 0 : 1), sc); return p.choices ? Object.assign(right(p, p.choices.items.indexOf(String(A))), sc) : Object.assign({ answer: [String(A)] }, sc); },
  ms_change(p) { const d = /costs (\d+) dh/.exec(p.prompt); if (d) return { answer: [String(100 - d[1])], score: [d[1] % 10 === 0 ? 0 : d[1] % 5 === 0 ? 1 : 2] }; const m = /costs QR (\d+)\..*QR (\d+) note/.exec(p.prompt); return { answer: [String(m[2] - m[1])], score: [+m[2]] }; },
  ms_notes(p) { const m = /(\d+) notes of QR (\d+) and (\d+) coins of (\d+) dh/.exec(p.prompt).slice(1).map(Number); return { answer: [String(m[0] * m[1]), String(m[2] * m[3])], score: [m[1] > 1 ? 2 : m[3] === 10 ? 0 : 1] }; }
};
const params = { ms_size: [{}, { small: 1 }], ms_ampm: [{}, { ask: 'latest' }, { ask: 'order' }], ms_tfact: [{}, { ask: 'pick' }, { ask: 'tf' }], ms_change: [{}, { dh: 1 }], ms_notes: [{}] };
module.exports = { strand: 'more2', strandId: 'measurement', solve, params, storyNoName: true };
if (require.main === module) process.exit(require('child_process').spawnSync('node', [require('path').join(__dirname, '..', 'strands_test.js'), process.argv[2] || '60', 'more2'], { stdio: 'inherit' }).status);
