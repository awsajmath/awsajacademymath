// Area tiles Show me (tool audit redesign 5, Tim 11 Dec): the problem's own rectangle from its words, counted row by row,
// the area only at the last step, a Why line and a plain Class echo; a stored answer that does not fit the rectangle is never
// said. Round 2 (REDESIGN_SPEC_12DEC section 5): "rows of" words say no "squares" unless the problem does ("3 rows of 5
// is 15."), and a perimeter problem on a rectangle has the walk-the-edge plan (never an area plan).
//   python3 -m http.server PORT (repo root), then: node lessons/_kit/handoff/team/tests/areatiles_demo_test.js PORT
'use strict';
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8991);
// [text, answers, expected { C, R, unit, per } or null (no plan), echo]
const CASES = [
  ['Area of a 5 cm by 3 cm rectangle = square cm', [15], { C: 5, R: 3, unit: 'cm' }, '3 rows of 5 is 15 square cm.'],
  ['3 rows of 5 is', [15], { C: 5, R: 3, unit: '' }, '3 rows of 5 is 15.'],
  ['Find the area. 9 × 3 =', [27], { C: 9, R: 3, unit: '' }, '3 rows of 9 is 27 squares.'],
  ['Area of a 4 m by 2 m rug', [8], { C: 4, R: 2, unit: 'm' }, '2 rows of 4 is 8 square m.'],
  ['Find the perimeter of a 5 cm by 3 cm rectangle.', [16], { C: 5, R: 3, unit: 'cm', per: '5 + 3 + 5 + 3 = 16. The perimeter is 16 cm.' }, 'The way around is 16 cm.'],
  // the stored answer does not fit the sides: the steps say the true area, never 24
  ['Area of a 5 cm by 3 cm rectangle = square cm', [24], { not: '24', says: '5 × 3 = 15.' }, ''],
];
(async () => {
  const b = await chromium.launch(), p = await b.newPage(); let pass = 0, fail = 0;
  const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL ' + m); } };
  await p.goto(`http://127.0.0.1:${PORT}/lessons/g4-area-of-rectangles/index.html`);
  await p.waitForFunction(() => window.AwsajTK && window.AwsajTK.defs && window.AwsajTK.defs.grid, null, { timeout: 25000 });
  for (const [text, ans, want, echo] of CASES) {
    const r = await p.evaluate(([text, ans]) => {
      const TK = window.AwsajTK, d = TK.defs.grid, P = { text, ex: TK.probExpr(text), ans };
      const cfg = d.fromProb({ k: 'areatiles' }, P); if (!cfg) return { cfg: null };
      const S0 = d.init(cfg, {}); S0.col = {};
      const plan = d.demo({ start: JSON.stringify(S0), s: S0, def: d, key: d.key, loaded: cfg }, P);
      if (!plan) return { cfg, S0, plan: null };
      const S = JSON.parse(JSON.stringify(S0)), seen = [];
      plan.steps.forEach((s, i) => { s.run && s.run(S); seen.push({ a: !!S.rev.a, lit: S.lit, p: !!S.rev.p, walk: S.walk || 0 }); });
      const says = plan.steps.map(s => s.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim());
      return { cfg, S0, plan: true, n: says.length, last: says[says.length - 1], seen, eq0: plan.eq(false), eq1: plan.eq(true) };
    }, [text, ans]);
    if (want && want.not) { ok(!r.plan || r.last.replace(/ ([.,])/g, '$1').includes(want.says) && !r.last.includes(want.not), `${text} (${ans}): never says ${want.not} ("${r.last}")`); continue; }
    if (!want) { ok(!r.plan, `${text} (${ans}): no Show me plan`); continue; }
    ok(r.cfg && r.S0.C === want.C && r.S0.R === want.R && r.S0.unit === want.unit, `${text}: rectangle ${want.C} by ${want.R} ${want.unit} (got ${r.S0 && [r.S0.C, r.S0.R, r.S0.unit]})`);
    ok(r.plan, `${text}: Show me has a plan`); if (!r.plan) continue;
    ok(r.n >= 2 && r.n <= 6, `${text}: 2 to 6 steps (${r.n})`);
    if (want.per) {
      // walk the edge: the perimeter hidden until the last step, all 4 sides walked, never the area
      ok(r.seen.slice(0, -1).every(x => !x.p) && r.seen[r.n - 1].p && r.seen[r.n - 1].walk === 4, `${text}: the perimeter shows only at the last step, all 4 sides walked`);
      ok(r.seen.every(x => !x.a), `${text}: no area on a perimeter problem`);
      ok(r.last.replace(/ \./g, '.').includes(want.per), `${text}: the last step says "${want.per}" ("${r.last}")`);
    } else {
      ok(r.seen.slice(0, -1).every(x => !x.a), `${text}: the area stays hidden until the last step`);
      ok(r.seen[r.n - 1].a && r.seen[r.n - 1].lit === want.R, `${text}: the last step lights every row and shows the area`);
    }
    ok(/Why\?/.test(r.last) && /Class echo/.test(r.last) && r.last.replace(/ ([.,])/g, '$1').includes(echo), `${text}: Why + echo "${echo}" in "${r.last}"`);
    ok(!/eq-a/.test(r.eq0) && /eq-a/.test(r.eq1), `${text}: equation answer box empty, then filled`);
  }
  console.log(`areatiles_demo_test: ${pass} passed, ${fail} failed`); await b.close(); process.exit(fail ? 1 : 0);
})();
