// A tap on a die acts at once: it rolls, and no pop-up opens over the tool (dice.js; before, a tap opened a bubble, Tim, 29 Nov).
//   node lessons/_kit/handoff/team/tests/bubble_close_test.js PORT
require('./teacher_view.js');
require('./tools_ready.js');
const { chromium } = require('playwright');
const PORT = process.argv[2] || 8977;
let pass = 0, fail = 0;
const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
(async () => {
  const b = await chromium.launch();
  for (const [W, H, theme] of [[1366, 768, 'light'], [1920, 1080, 'dark']]) {
    const ctx = await b.newContext({ viewport: { width: W, height: H } });
    await ctx.addInitScript(t => { try { localStorage.setItem('awsajPlayer:toolTips', '0'); localStorage.setItem('awsajPlayer:toolTheme', JSON.stringify(t)); localStorage.removeItem('awsajTK:bubbleStay'); } catch (e) { } }, theme);
    const pg = await ctx.newPage(); const errs = []; pg.on('pageerror', e => errs.push(String(e)));
    const L = `${W} ${theme}`, P = '.panel.wyp[data-tk="dice"]';
    await pg.goto(`http://localhost:${PORT}/lessons/g2-add-fractions/index.html`); await pg.waitForTimeout(1500);   // a page with no dice of its own, so the tool opens free
    await pg.evaluate(() => window.AwsajPlayer.TOOLS.dice[1]({ k: 'dice', n: 2, values: [3, 4] })); await pg.waitForTimeout(500);
    const die = i => pg.evaluate(i => { const t = document.querySelector('.panel.wyp[data-tk="dice"]')._tk; return t.def.dieC(t, i); }, i);
    const st = () => pg.evaluate(() => document.querySelector('.panel.wyp[data-tk="dice"]')._tk.s);
    const open = () => pg.evaluate(() => !!document.querySelector('.wy-bub'));
    const tap = async p => { await pg.mouse.click(p[0], p[1]); await pg.waitForTimeout(250); };
    const st0 = await st(); ok(st0.rolls === 0 && st0.v.join() === '3,4', `${L}: the dice start as 3 and 4 (${st0.v})`);
    await tap(await die(0)); await pg.waitForTimeout(700); const s1 = await st();
    ok(s1.v[0] >= 1 && s1.v[0] <= 6 && s1.v[1] === 4, `${L}: a tap rolls that die and leaves the other one (${s1.v})`); ok(s1.rolls === 1, `${L}: the roll is counted (${s1.rolls})`);
    ok(!(await open()), `${L}: no pop-up over the tool`);
    await tap(await die(1)); await pg.waitForTimeout(700); const s2 = await st(); ok(s2.v[0] === s1.v[0] && s2.rolls === 2 && !(await open()), `${L}: the second die too (${s2.v})`);
    ok(!errs.length, `${L}: no page errors ${errs.slice(0, 2)}`);
    await ctx.close();
  }
  await b.close();
  console.log(`bubble_close: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
