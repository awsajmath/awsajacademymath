// The step pictures of a lesson's I Do and We Do problems, for the curriculum hub backup (hub_steps.py makes the PDF).
//   python3 -m http.server PORT (repo root)   then   node lessons/_kit/hub_steps.js PORT OUTDIR slug [slug ...]
// OUTDIR/<slug>/steps/<problem>-NN.png: one picture for each step, the answer shown (no "ask first" click).
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [port, out, ...slugs] = process.argv.slice(2);
const HIDE = '.ps-layer button,.ps-layer [class*="fb"],.ps-layer .ps-nav{visibility:hidden!important}.ps-layer{border-color:transparent!important;outline:0!important;box-shadow:none!important}.ps-layer *{animation:none!important;transition:none!important}';
(async () => {
  const b = await chromium.launch(); let bad = 0;
  for (const s of slugs) {
    const dir = path.join(out, s, 'steps'); fs.mkdirSync(dir, { recursive: true });
    const p = await b.newPage({ viewport: { width: 1366, height: 860 }, deviceScaleFactor: 1.6, reducedMotion: 'reduce' });
    try {
      await p.addInitScript(() => { window.AWSAJ_ASK_OFF = true; });
      await p.goto(`http://127.0.0.1:${port}/lessons/${s}/?layout=aplus&bar=simple#slides`);
      await p.waitForFunction(() => window.AwsajSteps && AwsajSteps.ready && window.AwsajCPATypes, null, { timeout: 60000 });
      await p.addStyleTag({ content: HIDE });
      const qs = (await p.evaluate(() => AwsajSteps.list().map(x => x.q))).filter(q => /^(ido|wedo)-/.test(q)); let n = 0;
      for (const q of qs) {
        await p.evaluate(q => AwsajSteps.open(q), q); await p.waitForTimeout(500);
        for (let i = 0; i < 40; i++) {
          const L = p.locator('.ps-layer').first(); if (!await L.count()) break;
          await L.screenshot({ path: `${dir}/${q}-${String(i).padStart(2, '0')}.png` }); n++;
          if (await L.evaluate(e => e.classList.contains('ps-all') || e.classList.contains('cpa-know'))) break;
          await p.evaluate(() => AwsajSteps.next()); await p.waitForTimeout(150);
        }
        await p.evaluate(() => AwsajSteps.close());
      }
      console.log('ok  ', s, qs.length, 'problems', n, 'steps');
    } catch (e) { bad++; console.log('FAIL', s, e.message.split('\n')[0]); }
    await p.close();
  }
  await b.close(); process.exit(bad ? 1 : 0);
})();
