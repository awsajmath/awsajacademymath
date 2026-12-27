// No tool tips pop up by themselves (Tim, 6 Dec: "nothing about tools should pop up unasked"; lessons/player/tk/tk.js coach):
// on a fresh device (no remembered tips), open a lesson, open a best tool, move on (the next problem's tool opens), and
// count the tip bubbles (.wy-coach, .wy-ring) that appeared. The tool's ? help still shows its tips when asked.
// Spot-check: 2 lessons per grade (PK4-G5) + intervention lessons, on slides and the sheet (PDF) view.
//   node lessons/_kit/handoff/team/tests/no_tool_tips_test.js PORT
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../../../..');
const PORT = +(process.argv[2] || 8977), B = `http://localhost:${PORT}`;
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const Q = '?layout=aplus&bar=simple';
const tips = p => p.evaluate(() => [...document.querySelectorAll('.wy-coach, .wy-ring')].filter(e => e.isConnected && e.getClientRects().length).length);

(async () => {
  const b = await chromium.launch();
  const errs = [];
  const open = async u => { const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); const p = await ctx.newPage(); await p.addInitScript(() => { try { localStorage.setItem('awsajPlayer:guideView', 'full'); } catch (e) { } }); p.on('pageerror', e => errs.push(u + ': ' + e.message)); await p.goto(B + '/' + u); await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready && window.AwsajTK, null, { timeout: 30000 }); await p.waitForTimeout(1500); return p; };
  const IX = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/index.json'), 'utf8')).lessons;
  const byId = {}; IX.forEach(l => { byId[l.id] = l; });
  const sample = [];
  for (const g of ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']) {
    const L = IX.filter(l => l.grade === g && !l.enrichment && fs.existsSync(path.join(ROOT, l.path, 'index.html')));
    [Math.floor(L.length / 3), Math.floor(L.length * 2 / 3)].forEach(i => L[i] && sample.push({ g, u: L[i].path }));
  }
  const PWJ = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/intervention/pathways.json'), 'utf8'));
  PWJ.strands.filter((x, i) => i % 3 === 1).forEach(st => {
    const r = st.rungs[Math.floor(st.rungs.length / 2)], step = r && r.steps.find(x => x.lessons && x.lessons.length && byId[x.lessons[0]]);
    if (step) sample.push({ g: 'INT', u: byId[step.lessons[0]].path, pw: '&pw=intervention' });
  });
  let runs = 0, opened = 0, withTips = 0, total = 0;
  for (const sm of (process.env.HELP_ONLY ? [] : sample)) for (const view of ['slides', 'sheet']) {
    runs++; let p;
    try {
      p = await open(`${sm.u}index.html${Q}${sm.pw || ''}`);
      if (view === 'sheet') { await p.keyboard.press('s'); await p.waitForTimeout(1500); }
      let n = await tips(p);
      for (let i = 0; i < 16; i++) { if (await p.locator('#guideBody .gbest-top .gbb:not(.planned)').count()) break; await p.keyboard.press('ArrowRight'); await p.waitForTimeout(400); }
      const bb = p.locator('#guideBody .gbest-top .gbb:not(.planned)').first();
      if (await bb.count()) { await bb.evaluate(e => e.click()); opened++; await p.waitForTimeout(1200); n += await tips(p); }
      for (let i = 0; i < 2; i++) { await p.keyboard.press('ArrowRight'); await p.waitForTimeout(1200); n += await tips(p); }
      total += n; if (n) withTips++;
      ok(!n, `${sm.u} ${view}: no tool tip popped up (${n})`);
    } catch (e) { ok(false, `${sm.u} ${view}: crashed ${String(e.message).split('\n')[0]}`); }
    if (p) await p.context().close();
  }
  console.log(`spot-check: ${sample.length} lessons (PK4-G5 + ${sample.filter(x => x.g === 'INT').length} intervention) x slides/sheet = ${runs} runs, a tool opened in ${opened}; runs with an automatic tool tip: ${withTips} (${total} tip bubbles)`);

  // asked: the tool's ? help still shows its tips
  const p = await open(`lessons/g2-add-1s-across-a-10/index.html${Q}`);
  await p.evaluate(() => window.AwsajAplus.openTool('tenframe')); await p.waitForTimeout(1200);
  ok(!(await tips(p)), 'a tool opened from the toolbox: no tips');
  await p.evaluate(() => { const g = document.querySelector('#p-tenframe [data-t="gear"]'); if (g) g.click(); }); await p.waitForTimeout(400);
  const help = p.locator('#p-tenframe .wyhelp').first();
  if (await help.count()) {
    await help.evaluate(e => e.click()); await p.waitForTimeout(400);
    await p.evaluate(() => { const t = document.querySelector('.wy-help [data-ht="teach"]'); if (t) t.click(); }); await p.waitForTimeout(400);
    const again = p.locator('.wy-again').first();
    if (await again.count()) { await again.evaluate(e => e.click()); await p.waitForTimeout(600); ok((await tips(p)) > 0, 'the ? help: "Show the tips" shows them when asked'); }
    else ok(false, 'the ? help has "Show the tips"');
  } else ok(false, 'the tool has a ? help button');
  ok(!(await p.evaluate(() => /first-time tips/i.test(document.body.innerText))), 'no "first-time tips" setting is offered');
  await p.context().close();
  ok(!errs.length, 'no page errors ' + errs.slice(0, 3).join(' | '));
  await b.close();
  console.log(`no_tool_tips_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
