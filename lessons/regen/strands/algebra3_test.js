// Checker for algebra3.js.   node lessons/regen/strands/algebra3_test.js [runs]
// Each solver reads only the student's words and picture and works the answer out on its own.
'use strict';
const ns = (s) => (String(s).match(/\d+/g) || []).map(Number), word = (n) => (n % 2 ? 'odd' : 'even'), I = (p, x) => p.choices.items.indexOf(x);
const DO = { add: (x, k) => x + k, subtract: (x, k) => x - k, 'multiply by': (x, k) => x * k, 'divide by': (x, k) => x / k }, FN = { '+': DO.add, '−': DO.subtract, '×': DO['multiply by'], '÷': DO['divide by'] };
const use = (rule, x) => { const m = /^(add|subtract|multiply by|divide by) (\d+)$/.exec(rule); return DO[m[1]](x, +m[2]); };
// the table in the picture: cells left to right; an empty cell has no number
function grid(svg) {
  const c = [...svg.matchAll(/<rect x="([\d.]+)" y="([\d.]+)"[^>]*\/>(?:<text[^>]*>(?!Rule)([^<]*)<\/text>)?/g)].map((m) => ({ x: +m[1], y: +m[2], t: m[3] == null ? null : m[3] }));
  const ys = [...new Set(c.map((q) => q.y))].sort((a, b) => a - b); return ys.map((y) => c.filter((q) => q.y === y).sort((a, b) => a.x - b.x).map((q) => q.t));
}
const solve = {
  multdiv_rule(p, H) {
    const g = grid(p.picture), In = g[0].slice(1).map((x) => x == null ? null : +x), Out = g[1].slice(1).map((x) => x == null ? null : +x), full = In.map((x, i) => i).filter((i) => In[i] != null && Out[i] != null);
    H.ok(g[0][0] === 'In' && g[1][0] === 'Out' && full.length >= 2, 'multdiv_rule: 2 full pairs at least');
    const big = Math.max(...In, ...Out), m = /The rule is ((?:add|subtract|multiply by|divide by) \d+)\. Write/.exec(p.prompt);
    if (m) {
      H.ok(full.every((i) => use(m[1], In[i]) === Out[i]), 'multdiv_rule: the rule fits the table');
      const back = /inputs/.test(p.prompt), miss = In.map((x, i) => i).filter((i) => full.indexOf(i) < 0), ans = miss.map((i) => { if (!back) return use(m[1], In[i]); for (let x = 0; x < 999; x++) if (use(m[1], x) === Out[i]) return x; });
      const L = p.frame.split('\n'); H.ok(L.length === miss.length && L.every((l, j) => { const q = /^(\S+) (\S) (\d+) = (\S+)$/.exec(l); const a = back ? ans[j] : +q[1], b = back ? +q[4] : ans[j]; return FN[q[2]](a, +q[3]) === b && (back || a === In[miss[j]]); }), 'multdiv_rule: the lines fit the table');
      return { answer: ans.map(String), ...sc(m[1]) };
    }
    const say = /The rule is (add \d+)\.”/.exec(p.prompt);
    if (say) {
      const fits = full.every((i) => use(say[1], In[i]) === Out[i]), k = Out[0] / In[0]; H.ok(!fits && use(say[1], In[0]) === Out[0] && full.every((i) => In[i] * k === Out[i]) && p.steps[2].say === 'The rule is multiply by ' + k + '.', 'multdiv_rule: the named rule fits the first pair only');
      const q = ns(p.frame); H.ok(q[0] === In[1], 'multdiv_rule: it checks the next pair'); return { answer: [String(q[0] + q[1])], right: I(p, fits ? 'Yes' : 'No'), ...sc('multiply by ' + k) };
    }
    const good = p.choices.items.map((r) => full.every((i) => use(r, In[i]) === Out[i])); H.ok(good.filter(Boolean).length === 1, 'multdiv_rule: 1 rule fits every pair');
    const r = good.indexOf(true), last = In.length - 1; H.ok(Out[last] == null && full.length === 3 && ns(p.frame)[0] === In[last] && p.key.answer.startsWith(p.choices.items[r]), 'multdiv_rule: the last output is missing'); return { answer: [String(use(p.choices.items[r], In[last]))], right: r, ...sc(p.choices.items[r]) };
  },
  multdiv_col(p, H) {
    const g = grid(p.picture), cols = g[0].slice(1).map(Number), c = ns(p.prompt)[0], ans = [], fr = ns(p.frame);
    g.slice(1).forEach((r) => r.slice(1).forEach((x, i) => { const v = r[0] * cols[i]; if (x == null) { H.ok(cols[i] === c, 'multdiv_col: only that column has gaps'); H.ok(fr[2 * ans.length] === +r[0] && fr[2 * ans.length + 1] === c, 'multdiv_col: the line names the row'); ans.push(String(v)); } else H.ok(+x === v, 'multdiv_col: every shown product is right'); }));
    H.ok(ans.length >= 2, 'multdiv_col: 2 gaps'); return { answer: ans, score: [[2, 5, 10].includes(c) ? 0 : c < 5 ? 1 : c < 10 ? 2 : 3] };
  },
  multdiv_coldouble(p, H) { const [b, a] = ns(p.prompt), [h, q, pr, b2] = ns(p.frame); H.ok(h === a && b2 === b && pr === h * q, 'multdiv_coldouble: the facts are right'); return { answer: [String(b * q)], right: I(p, b === 2 * a ? 'Yes' : 'No'), score: [a > 5 ? 2 : a > 2 ? 1 : 0] }; },
  multdiv_eo(p) { const f = (p.choices.rows ? p.choices.rows.map((x) => x.text) : [p.story]).map((x) => { const q = ns(x); return q[0] * q[1]; }), m = Math.max(...(p.choices.rows ? p.choices.rows.map((x) => ns(x.text)[0]) : [ns(p.story)[0]])); return { answer: f.map(word), right: p.choices.rows ? undefined : I(p, word(f[0])), score: [m > 10 ? 2 : 0, Math.max(...f) > 20 ? 1 : 0, 0] }; },
  multdiv_prop(p, H) {
    const s = [Math.max(...ns(p.prompt + ' ' + p.frame + ' ' + (p.story || '')).slice(0, 2).concat(0))];
    if (/property/.test(p.prompt)) { const e = p.story, n = ns(e), t = /\(/.test(e) ? 2 : n.length === 3 && n[1] === 1 ? 1 : 0; H.ok(t === 2 ? n[0] === n[2] + n[4] && n[1] === n[3] && n[3] === n[5] && n[2] > 0 && n[4] > 0 : t === 1 ? n[0] === n[2] : n[0] === n[3] && n[1] === n[2], 'multdiv_prop: the fact is true'); return { answer: [p.choices.items[t]], right: t, score: [Math.max(...n) > 10 ? 2 : Math.max(...n) > 5 ? 1 : 0] }; }
    if (/Do not multiply/.test(p.prompt)) { const n = ns(p.prompt); H.ok(n[3] === n[0] * (n[1] + n[2]), 'multdiv_prop: the total is right'); return { answer: [String(n[3])], score: [n[1] + n[2]] }; }
    const a = p.frame.split('\n').map((l) => { const [L, R] = l.split(' = '); return String(/\[\]/.test(L) ? +R / ns(L.replace('[]', ''))[0] : ns(L)[0] * ns(L)[1]); });
    const g = /^(\d+) × (\d+) = (\d+)\. Complete/.exec(p.prompt); if (g) H.ok(g[1] * g[2] === +g[3] && a[0] === g[3], 'multdiv_prop: the fact is right');
    if (/× 1 = /.test(p.frame.split('\n')[0])) return { answer: a, score: [+a[0]] }; return { answer: a, score: [Math.max(...ns(p.frame).slice(0, 2))] };
  },
  multdiv_two(p, H) {
    const n = ns(p.story), t = p.story, whole = (x) => { H.ok(Number.isInteger(x) && x > 0, 'multdiv_two: a whole answer'); return x; }; let r, a, k;
    if (/QR/.test(t)) { a = n[1] * n[2]; r = [a, a, whole(n[0] - a)]; k = n[2]; return fr(p, H, r, { score: [n[1] * (n[2] % 5 ? 2 : 1) * n[2] > 0 ? tierMoney(n) : 0] }); }
    if (/equally/.test(t)) { a = whole(n[0] / n[1]); return fr(p, H, [a, a, a + n[2]], { score: [lev(n[1])] }); }
    if (/says/.test(t)) { a = n[0] * n[1]; const ok = n[3] === a - n[2]; H.ok(ok || n[3] > a, 'multdiv_two: the claim is right or too big'); return fr(p, H, [a], { right: I(p, ok ? 'makes sense' : 'does not make sense'), score: [[2, 5, 10].includes(n[1]) ? 0 : n[1] < 10 ? 1 : 2] }); }
    a = n[0] + n[1]; return fr(p, H, [a, a, whole(a / n[2])], { score: [lev(n[2])] });
  }
};
function sc(rule) { const k = ns(rule)[0]; return { score: [/multiply|divide/.test(rule) ? lev(k) : k > 10 ? 2 : k > 5 ? 1 : 0] }; }
function lev(k) { return [2, 5, 10].includes(k) ? 0 : k < 7 && k !== 6 || k === 6 ? (k === 6 ? 1.5 : 1) : 2; }
function tierMoney(n) { return [2, 5, 10].includes(n[2]) ? 0 : [6, 7, 8, 9, 15, 25].includes(n[2]) ? 1 : 2; }
// the lines the student fills are true when the answers are put in
function fr(p, H, ans, more) { let i = 0; const t = p.frame.replace(/\[\]/g, () => ans[i++]); H.ok(i === ans.length && t.split('\n').every((l) => { const m = /^(\d+) (\S) (\d+) = (\d+)$/.exec(l); return m && FN[m[2]](+m[1], +m[3]) === +m[4]; }), 'multdiv_two: the lines are true'); return Object.assign({ answer: ans.map(String) }, more); }
const params = {
  multdiv_rule: [...['add', 'sub', 'mul', 'div'].flatMap((op) => [{ op }, { op, ask: 'out' }, { op, ask: 'in' }]), { ask: 'say' }],
  multdiv_col: [{}, { n: 3 }], multdiv_coldouble: [{}], multdiv_eo: [{}, { form: 'rows' }],
  multdiv_prop: [{}, { one: 1 }, { kind: 'both' }, { kind: 'one' }, { kind: 'one', side: 'b' }, { kind: 'dist' }, { kind: 'name' }],
  multdiv_two: [{}, { kind: 'money' }, { kind: 'shareadd' }, { kind: 'sense' }]
};
// "3 × 8 = 24. Complete. 8 × 3 = []": the number to copy is on the page on purpose (the lesson's own problem)
const leak = { multdiv_prop: (p) => /both products/.test(p.prompt) && p.frame.indexOf(p.answerParts[0]) >= 0 };
module.exports = { strand: 'algebra3', strandId: 'multiplication-division-operations', solve, params, leak, storyNoName: true };
if (require.main === module) process.exit(require('child_process').spawnSync('node', [require('path').join(__dirname, '..', 'strands_test.js'), process.argv[2] || '60', 'algebra3'], { stdio: 'inherit' }).status);
