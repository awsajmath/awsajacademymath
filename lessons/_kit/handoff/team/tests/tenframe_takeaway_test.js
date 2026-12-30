// Ten frame Show me take-away (tool audit redesign 1, Tim 11 Dec): subtraction takes counters away (crossed rings stay),
// through 10 when it crosses the ten (split the number, number bond), and the last step lands on the answer.
//   python3 -m http.server PORT (repo root), then: node lessons/_kit/handoff/team/tests/tenframe_takeaway_test.js PORT
'use strict';
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8991);
const CASES = [
  // [text, answer, sum, set-up, expected left, gone, steps, bond]
  ['12 − 5 = ', 7, { a: 12, op: '-', b: 5 }, { count: 10, count2: 2 }, 7, 5, 5, [5, 2, 3]],
  ['8 − 3 = ', 5, { a: 8, op: '-', b: 3 }, { count: 8 }, 5, 3, 3, null],
  ['15 − 3 = ', 12, { a: 15, op: '-', b: 3 }, { count: 10, count2: 5 }, 12, 3, 3, null],
  ['14 − 9 = ', 5, { a: 14, op: '-', b: 9 }, { count: 10, count2: 4 }, 5, 9, 5, [9, 4, 5]],
  ['9 − ? = 4', 5, { a: 9, op: '-', miss: 'b', r: 4 }, { count: 9 }, 4, 5, 3, null],
];
(async () => {
  const b = await chromium.launch(), p = await b.newPage(); let pass = 0, fail = 0;
  const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL ' + m); } };
  await p.goto(`http://127.0.0.1:${PORT}/lessons/g1-subtraction-crossing-10/index.html`).catch(() => {});
  if (!(await p.evaluate(() => !!(window.AwsajTK && window.AwsajTK.defs)).catch(() => false))) await p.goto(`http://127.0.0.1:${PORT}/lessons/g3-6-times-table-and-division-facts/index.html`);
  await p.waitForFunction(() => window.AwsajTK && window.AwsajTK.defs && window.AwsajTK.defs.tenframe, null, { timeout: 25000 });
  for (const [text, ans, ex, cfg, left, gone, n, bond] of CASES) {
    const r = await p.evaluate(([text, ans, ex, cfg]) => {
      const d = window.AwsajTK.defs.tenframe, S0 = d.init(Object.assign({ k: 'tenframe' }, cfg)); S0.col = {};
      const plan = d.demo({ start: JSON.stringify(S0), s: S0, def: d, key: d.key, loaded: Object.assign({ k: 'tenframe' }, cfg) }, { text, ans: [ans], ex });
      if (!plan) return null;
      const S = JSON.parse(JSON.stringify(S0)); plan.steps.forEach(st => st.run(S));
      return { n: plan.steps.length, left: S.f.filter(Boolean).length, gone: Object.keys(S.gone || {}).length, last: plan.steps[plan.steps.length - 1].say.replace(/<[^>]+>/g, ' '),
        bond: S.bond ? [S.bond.w, S.bond.a, S.bond.b] : null, tags: JSON.stringify(S.tag || {}) };
    }, [text, ans, ex, cfg]);
    ok(r, `${text}: Show me has a plan`); if (!r) continue;
    ok(r.n === n, `${text}: ${r.n} steps (want ${n})`);
    ok(r.left === left, `${text}: ${r.left} counters left (want ${left})`);
    ok(r.gone === gone, `${text}: ${r.gone} crossed rings (want ${gone})`);
    ok(new RegExp(`\\b${ans}\\b`).test(r.last), `${text}: the last step says the answer ${ans} ("${r.last}")`);
    ok(JSON.stringify(r.bond) === JSON.stringify(bond), `${text}: number bond ${JSON.stringify(r.bond)}`);
    ok(r.tags.includes(`${left > 10 ? left - 10 : left} left`), `${text}: the "left" label (${r.tags})`);
  }
  console.log(`${pass} passed, ${fail} failed`); await b.close(); process.exit(fail ? 1 : 0);
})();
