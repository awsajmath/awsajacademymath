// Bar model Show me, equal groups (tool audit redesign 2, Tim 11 Dec): the answer step ends with a Class echo line
// ("4 equal parts of 12 make 48"), and no part shows the answer before the last step.
//   python3 -m http.server PORT (repo root), then: node lessons/_kit/handoff/team/tests/barmodel_echo_test.js PORT
'use strict';
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8991);
const CASES = [
  ['48 ÷ 4 = ', 12, { mode: 'share', total: 48, groups: 4, each: '?' }, '4 equal parts of 12 make 48.'],
  ['36 ÷ 6 = ', 6, { mode: 'share', total: 36, groups: 6, each: '?' }, '6 equal parts of 6 make 36.'],
  ['40 ÷ 2 = ', 20, { mode: 'share', total: 40, groups: 2, each: '?' }, '2 equal parts of 20 make 40.'],
  ['500 ÷ 4 = ', 125, { mode: 'share', total: 500, groups: 4, each: '?' }, '4 equal parts of 125 make 500.'],
  ['48 ÷ 12 = ', 4, { mode: 'group', total: 48, each: 12, groups: '?' }, 'There are 4 groups of 12 in 48.'],
  // round 2 (REDESIGN_SPEC_12DEC section 3, equal groups): "3 groups of 12 make 36"
  ['3 × 5 = ', 15, { mode: 'equal', groups: 3, each: 5, total: '?' }, '3 groups of 5 make 15.'],
];
(async () => {
  const b = await chromium.launch(), p = await b.newPage(); let pass = 0, fail = 0;
  const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL ' + m); } };
  await p.goto(`http://127.0.0.1:${PORT}/lessons/g3-6-times-table-and-division-facts/index.html`);
  await p.waitForFunction(() => window.AwsajTK && window.AwsajTK.defs && window.AwsajTK.defs.barmodel, null, { timeout: 25000 });
  for (const [text, ans, cfg, echo] of CASES) {
    const r = await p.evaluate(([text, ans, cfg]) => {
      const d = window.AwsajTK.defs.barmodel, S0 = d.init(Object.assign({ k: 'barmodel' }, cfg), {}); S0.rev = {}; S0.col = {};
      const plan = d.demo({ start: JSON.stringify(S0), loaded: Object.assign({ k: 'barmodel' }, cfg) }, { text, ans: [ans] });
      if (!plan) return null;
      const says = plan.steps.map(s => s.say.replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim());
      return { n: says.length, last: says[says.length - 1], early: says.slice(0, -1).join(' | ') };
    }, [text, ans, cfg]);
    ok(r, `${text}: Show me has a plan`); if (!r) continue;
    ok(r.last.includes('Class echo') && r.last.includes(echo), `${text}: echo "${echo}" in "${r.last}"`);
    ok(new RegExp(`= ${ans}\\b`).test(r.last), `${text}: the last step lands on ${ans}`);
    ok(!/Class echo/.test(r.early), `${text}: the echo is only on the answer step`);
  }
  console.log(`${pass} passed, ${fail} failed`); await b.close(); process.exit(fail ? 1 : 0);
})();
