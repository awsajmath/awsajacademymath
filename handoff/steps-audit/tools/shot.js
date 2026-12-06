// node shot.js PORT slug q outprefix [w h] : deviceScaleFactor 2, a PNG of every step; DEV=<dir> serves probsteps.js/css from there
const { chromium } = require('playwright');
const path = require('path');
const [PORT, slug, q, out, W, H] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: +(W || 1366), height: +(H || 768) }, deviceScaleFactor: 2 });
  const p = await ctx.newPage(); p.on('pageerror', e => console.log('ERR', e.message));
  if (process.env.DEV) for (const f of ['probsteps.js', 'probsteps.css']) await p.route('**/player/' + f + '*', r => r.fulfill({ path: path.join(process.env.DEV, f), contentType: f.endsWith('js') ? 'text/javascript' : 'text/css' }));
  await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html`);
  await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 60000 }); await p.waitForTimeout(800);
  await p.evaluate(q => { const e = document.querySelector(`[data-q="${q}"]`), s = e && e.closest('section'), i = window.AwsajPlayer.slides.indexOf(s); if (i >= 0) window.AwsajPlayer.nav.go(i); }, q);
  await p.waitForTimeout(400);
  const ok = await p.evaluate(q => window.AwsajSteps.open(q), q); await p.waitForTimeout(700);
  if (!ok) { console.log('did not open'); process.exit(1); }
  const st = await p.evaluate(() => window.AwsajSteps.state());
  console.log(JSON.stringify({ mode: st.mode, source: st.source, visual: st.visual, total: st.total }));
  for (let k = 1; k <= st.total; k++) {
    if (out && out !== '-') await p.screenshot({ path: `${out}-step${k}.png` });
    console.log(k, st.steps[k - 1]);
    if (k < st.total) { await p.evaluate(() => window.AwsajSteps.next()); await p.waitForTimeout(400); }
  }
  await b.close();
})();
