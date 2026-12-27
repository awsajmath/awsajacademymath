// Bar model set-ups corrected in best_fixes_bar.json (22 Dec): each one opens with steps, its sums are true, the picture has
// no NaN, only the last step has the Why line and Class echo, and the words that say what comes next are on it.
//   python3 -m http.server PORT (repo root), then: node lessons/_kit/handoff/team/tests/barmodel_fits_test.js PORT
'use strict';
require('./teacher_view.js');
require('./tools_ready.js');
const fs = require('fs'), path = require('path');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8991);
const DATA = JSON.parse(fs.readFileSync(path.join(__dirname, '../../../best_fixes_bar.json'), 'utf8'));
const CASES = Object.entries(DATA).flatMap(([s, l]) => l.filter(f => f.new).map(f => [s, f.new]));
(async () => {
  const b = await chromium.launch(), p = await b.newPage(); let pass = 0, fail = 0;
  const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL ' + m); } };
  await p.goto(`http://127.0.0.1:${PORT}/lessons/g3-6-times-table-and-division-facts/index.html`);
  await p.waitForFunction(() => window.AwsajTK && window.AwsajTK.defs && window.AwsajTK.defs.barmodel, null, { timeout: 25000 });
  for (const [slug, cfg] of CASES) {
    const name = `${slug} (${cfg.fits})`;
    const r = await p.evaluate(cfg => {
      const d = window.AwsajTK.defs.barmodel, S = d.init(cfg, {}); S.rev = S.rev || {}; S.col = {};
      const plan = d.demo({ start: JSON.stringify(S), loaded: cfg }, { text: 'words the tool can not read', ans: [987654], ex: null });
      if (!plan) return null;
      const x = document.createElement('div');
      return { says: plan.steps.map(s => { x.innerHTML = s.say.replace(/<br\s*\/?>/g, ' ; '); return x.textContent; }), pics: plan.pics.map(f => f(440) + f(700)).join(''), eq: (x.innerHTML = plan.eq(true), x.textContent) };
    }, cfg);
    ok(r, `${name}: has steps`); if (!r) continue;
    ok(r.says.length >= 2 && r.says.length <= (cfg.pct ? 10 : 9), `${name}: 2 to 9 steps`);   // two easy percents take one more
    ok(!/NaN|undefined|Infinity/.test(r.pics + r.says.join()), `${name}: no NaN`);
    // a percent is never money (it said "QR 50% of QR 500"), and never a number to work with ("500 ÷ 50 = 10")
    ok(!/QR\s*\d+(?:\.\d+)?\s*%/.test(r.pics + r.eq + r.says.join()), `${name}: no QR on a percent`);
    if (cfg.pct) ok(r.says.some(s => s.includes(`${Math.abs(cfg.pct[1])}%`)) && !new RegExp(`÷ ${cfg.pct[0]}(?!\\d)`).test(r.says[0]), `${name}: finds the two easy percents`);
    const last = r.says[r.says.length - 1];
    ok(/Why\?/.test(last) && /Class echo/.test(last) && !r.says.slice(0, -1).some(s => /Why\?|Class echo/.test(s)), `${name}: Why and echo on the last step only`);
    ok(!cfg.then || last.includes(cfg.then), `${name}: says what comes next`);
    r.says.join(' ; ').replace(/QR |,(?=\d{3})| dh/g, '').replace(/(?<![\d.]|[+−×÷] )(\d+(?:\.\d+)?) ([+−×÷]) (\d+(?:\.\d+)?) = (\d+(?:\.\d+)?)(?! ?[r+−×÷/\d])/g, (m, a, o, c, z) => {
      const v = { '+': +a + +c, '−': a - c, '×': a * c, '÷': a / c }[o]; ok(Math.abs(v - z) < 1e-6 * Math.max(1, Math.abs(v)), `${name}: ${m} is true`); return m; });
  }
  console.log(`${CASES.length} set-ups: ${pass} passed, ${fail} failed`); await b.close(); process.exit(fail ? 1 : 0);
})();
