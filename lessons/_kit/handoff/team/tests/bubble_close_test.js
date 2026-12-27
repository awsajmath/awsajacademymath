// The tap bubble closes after an action (Tim, 29 Nov; tool audit A2); a repeat step (1 more, roll, add one) keeps it open.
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
    await pg.goto(`http://localhost:${PORT}/lessons/k-1-less/index.html`); await pg.waitForTimeout(1500);
    await pg.evaluate(() => window.AwsajPlayer.TOOLS.dice[1]({ k: 'dice', n: 2, values: [3, 4] })); await pg.waitForTimeout(500);
    const die = i => pg.evaluate(i => { const t = document.querySelector('.panel.wyp[data-tk="dice"]')._tk; return t.def.dieC(t, i); }, i);
    const st = () => pg.evaluate(() => document.querySelector('.panel.wyp[data-tk="dice"]')._tk.s);
    const open = () => pg.evaluate(() => !!document.querySelector('.wy-bub'));
    const tap = async p => { await pg.mouse.click(p[0], p[1]); await pg.waitForTimeout(250); };
    await tap(await die(0)); ok(await open(), `${L}: tapping a die opens its bubble`);
    await pg.click('.wy-bub [data-a="more"]'); await pg.waitForTimeout(200);
    ok((await st()).v[0] === 4, `${L}: 1 more works`); ok(await open(), `${L}: a repeat step (1 more) keeps the bubble open`);
    await pg.click('.wy-bub [data-a="roll"]'); await pg.waitForTimeout(200); ok(await open(), `${L}: roll keeps the bubble open`);
    await pg.click('.wy-bub [data-a="num"]'); await pg.waitForTimeout(200);
    ok((await st()).numer, `${L}: show numbers works`); ok(!(await open()), `${L}: any other action closes the bubble`);
    await tap(await die(1)); await pg.click('.wy-bub [data-a="col"]'); await pg.waitForTimeout(150);
    await pg.click('.wy-bub [data-c="#1E88E5"]'); await pg.waitForTimeout(200);
    ok((await st()).col.d1 === '#1E88E5', `${L}: picking a color colors the die`); ok(!(await open()), `${L}: picking a color closes the bubble`);
    ok(!errs.length, `${L}: no page errors ${errs.slice(0, 2)}`);
    await ctx.close();
  }
  await b.close();
  console.log(`bubble_close: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
