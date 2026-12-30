// Checker for money2.js: the values are read from the drawn coins and notes.   node lessons/regen/strands/money2_test.js [runs]
'use strict';
const L = 'ABCDE', parts = (p, n) => p.split('<g data-part="' + n + '"').slice(1);
const cash = (s) => [...s.matchAll(/<g data-money="(\w+)">.*?>(?:QR )?(\d+)(?: dh)?<\/text>/g)].map((m) => (m[1] === 'note' ? 100 : 1) * +m[2]), sum = (v) => v.reduce((a, b) => a + b, 0);
const right = (p, i) => ({ answer: [p.choices.style === 'list' ? L[i] : p.choices.items[i]], right: i });
const RX = /QR (\d[\d,]*)(?:\.(\d\d))?(?: and (\d+) dh)?|(\d[\d,]*) dh/g, vals = (s) => [...s.matchAll(RX)].map((m) => m[4] ? +m[4].replace(/,/g, '') : 100 * +m[1].replace(/,/g, '') + +(m[2] || 0) + +(m[3] || 0));
const one = (p, H, w, f) => { const h = p.choices.items.map(f); H.ok(h.filter(Boolean).length === 1, w + ': 1 choice fits'); return right(p, h.indexOf(true)); }, qd = (x) => [String(Math.floor(x / 100)), String(x % 100)], sg = (a, b) => a < b ? '<' : a > b ? '>' : '=';
const solve = {
  ms_coin(p) {
    const q = p.prompt, v = cash(p.picture), a = +(/(\d+) dh/.exec(q) || [])[1]; if (/notes/.test(q)) return { answer: [String(v.filter((x) => x < 100).length), String(v.filter((x) => x >= 100).length)], score: [v.length] };
    if (/How many/.test(q)) return { answer: [String(v.filter((x) => x === a).length)], score: [v.length] }; const i = v.indexOf(/greatest/.test(q) ? Math.max(...v) : /smallest/.test(q) ? Math.min(...v) : a); return Object.assign(right(p, p.choices.items.indexOf(L[i])), { score: [v.length] });
  },
  ms_same(p) { const m = /costs (\d+) dirhams.*many (\d+) dh/.exec(p.prompt); if (m) return { answer: [String(m[1] / m[2])], score: [m[1] / m[2]] }; const v = cash(p.picture); return { answer: [String(sum(v))], score: [v.length] }; },
  ms_cash(p, H) { const g = parts(p.picture, 'cash').map(cash), [a, b] = g.map(sum), sc = { score: [Math.max(g[0].length, g[1].length)] }; if (p.choices) { H.ok(a !== b, 'ms_cash: not the same'); return Object.assign(right(p, a > b ? 0 : 1), sc); } return Object.assign({ answer: /QR/.test(p.frame) ? [...qd(a), ...qd(b), sg(a, b)] : [String(a), String(b), sg(a, b)] }, sc); },
  ms_mord(p, H) { const v = p.story ? vals(p.story) : p.choices.items.map((x) => vals(x)[0]), sc = { score: [v.length - new Set(v.map((x) => Math.floor(x / 100))).size] }; if (!p.story) return Object.assign(right(p, v.indexOf(Math.max(...v))), sc); const o = v.map((x, i) => i).sort((a, b) => (/greatest/.test(p.prompt) ? -1 : 1) * (v[a] - v[b])).map((i) => L[i]).join(', '); return Object.assign(one(p, H, 'ms_mord', (x) => x === o), sc); },
  ms_mround(p, H) {
    const q = p.prompt; if (/nearest 10/.test(q)) { const x = +/(\d+) dh/.exec(q)[1]; return { answer: [String(Math.floor((x + 5) / 10) * 10)], score: [x < 100 ? 0 : x % 100 >= 95 ? 2 : 1] }; }
    let v = vals(q); const lv = (x) => { const d = x % 100; return [10, 20, 80, 90].includes(d) ? 0 : d % 5 === 0 && d !== 55 ? 1 : 2; }, r = (x) => Math.floor((x + 50) / 100);
    if (/enough/.test(q)) { const h = v[0]; v = v.slice(1, 3); H.ok((r(v[0]) + r(v[1]) <= h / 100) === (v[0] + v[1] <= h), 'ms_mround: the estimate tells the truth'); return Object.assign(right(p, v[0] + v[1] <= h ? 0 : 1), { score: [Math.max(...v.map(lv))] }); }
    const sc = { score: [Math.max(...v.map(lv))] }; if (v.length === 1) return Object.assign({ answer: [String(r(v[0]))] }, sc); const t = r(v[0]) + r(v[1]); if (p.choices) return Object.assign(one(p, H, 'ms_mround', (x) => vals(x)[0] === 100 * t), sc); return Object.assign({ answer: /about/.test(p.frame) ? [String(t)] : [r(v[0]), r(v[1]), t].map(String) }, sc);
  },
  ms_mdec(p, H) { const x = vals(p.prompt)[0], d = x % 100, sc = { score: [d < 10 ? 2 : d % 10 ? 0 : 1] }; if (p.choices) return Object.assign(one(p, H, 'ms_mdec', (y) => vals(y)[0] === x), sc); return Object.assign({ answer: [(x / 100).toFixed(2)] }, sc); },
  ms_mbig(p, H) {
    const src = p.picture ? [...p.picture.matchAll(/>([^<]*(?:QR|dh)[^<]*)</g)].map((m) => m[1]).join(' ; ') : p.prompt, v = vals(src), q = p.prompt; let A, n = 0; const times = /buys? (\d+) |cost of (\d+)|(\d+) (?:drinks|pens|pencils) /.exec(q);
    if (p.picture) A = /total/.test(q) ? v[0] + v[1] : v[0] - v[1]; else if (times) { n = +(times[1] || times[2] || times[3]); A = n * v[0] + (v[1] || 0); }
    else if (/ \+ |[Aa]dd|altogether|total|in all|more than the/.test(q)) A = v[0] + v[1]; else A = Math.abs(v[0] - v[1]);
    const lv = n ? (v[0] % 100 >= 60 ? 2 : [25, 35, 45, 50].includes(v[0] % 100) ? 1 : 0) : 0, w = v.slice(0, 2), whole = w.some((x) => x % 100 === 0), add = /total|\+|[Aa]dd|altogether|in all|more than the/.test(q), hi = Math.max(...w), lo = Math.min(...w), ca = add ? w[0] % 100 + w[1] % 100 >= 100 : hi % 100 < lo % 100;
    const s = n ? lv * 1e6 : whole ? (lo % 100 === 50 ? 0 : lo % 10 === 0 ? 1e6 : 2e6) : (ca ? 1e6 : 0) + hi;
    if (/^True or false/.test(q)) return Object.assign(right(p, A === undefined ? 1 : (/ \+ /.test(q) ? v[0] + v[1] : v[0] - v[1]) === v[2] ? 0 : 1), { score: [s] });
    if (p.choices) return Object.assign(one(p, H, 'ms_mbig', (x) => vals(x)[0] === A), { score: [s] }); return { answer: qd(A), score: [s] };
  },
  ms_msame(p, H) { const x = vals(p.prompt)[0], d = x % 100; return Object.assign(one(p, H, 'ms_msame', (y) => vals(y)[0] === x), { score: [d === 50 ? 0 : d >= 10 ? 1 : 2] }); }
};
const S = [{}, { ask: 'pick' }, { ask: 'tf' }, { bar: 1 }], params = {
  ms_coin: [{}, { ask: 'most' }, { ask: 'least' }, { ask: 'count' }, { ask: 'kinds' }], ms_same: [{ d: 1 }, { d: 5 }, { d: 10 }, { d: 10, dh: 1 }, { ask: 'need', d: 10 }], ms_cash: [{}, { lv: 1 }, { lv: 2 }, { lv: 1, ask: 'sign' }, { lv: 2, ask: 'sign' }], ms_mord: [{}, { n: 4 }, { n: 4, down: 1, big: 1 }, { ask: 'most', n: 4, big: 1 }],
  ms_mround: [{}, { to: 10 }, { ask: 'sum' }, { ask: 'sum', one: 1 }, { ask: 'sum', abc: 1 }, { ask: 'enough' }], ms_mdec: [{}, { ask: 'pick' }], ms_msame: [{}, { back: 1 }],
  ms_mbig: [].concat(...['x+y', 'x-y'].map((e) => [].concat(...[0, 1].map((easy) => S.map((s) => Object.assign({ e, easy }, s)))))).concat([{ e: 'w-y' }, { e: 'w-y', ask: 'pick' }, { e: 'w-y', q: 'Omar has {x}. He spends {y}. How much is left?' }, { e: '2x+y', q: 'Reem buys 2 drinks for {x} each and a sandwich for {y}. How much does she spend?' }, { e: 'nx', q: 'Pencils cost {x} each. Find the cost of {n} pencils.' }])
};
module.exports = { strand: 'money2', strandId: 'measurement', solve, params, storyNoName: true };
if (require.main === module) process.exit(require('child_process').spawnSync('node', [require('path').join(__dirname, '..', 'strands_test.js'), process.argv[2] || '60', 'money2'], { stdio: 'inherit' }).status);
