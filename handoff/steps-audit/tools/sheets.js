// node sheets.js PORT LIST.txt OUTDIR : each line "grade vis slug q"; every step's screen as PNG in OUTDIR/raw/
const { chromium } = require('playwright');
const fs = require('fs');
const [PORT, LIST, OUT] = process.argv.slice(2);
const rows = fs.readFileSync(LIST, 'utf8').split('\n').filter(Boolean).map(l => l.split(' '));
fs.mkdirSync(OUT + '/raw', { recursive: true });
(async () => {
  const b = await chromium.launch();
  const man = [];
  for (const [g, vis, slug, q] of rows) {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 }, deviceScaleFactor: 1 });
    const p = await ctx.newPage();
    try {
      await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html`);
      await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 60000 }); await p.waitForTimeout(600);
      await p.evaluate(q => { const e = document.querySelector(`[data-q="${q}"]`), s = e && e.closest('section'), i = window.AwsajPlayer.slides.indexOf(s); if (i >= 0) window.AwsajPlayer.nav.go(i); }, q);
      await p.waitForTimeout(400);
      const ok = await p.evaluate(q => window.AwsajSteps.open(q), q); await p.waitForTimeout(700);
      if (!ok) { console.log('no', slug, q); await ctx.close(); continue; }
      const st = await p.evaluate(() => window.AwsajSteps.state());
      const files = [];
      for (let k = 1; k <= st.total; k++) {
        const f = `${OUT}/raw/${g}-${vis}-${slug}-${q}-${k}.png`; await p.screenshot({ path: f }); files.push(f);
        if (k < st.total) { await p.evaluate(() => window.AwsajSteps.next()); await p.waitForTimeout(350); }
      }
      man.push({ g, vis, slug, q, files, steps: st.steps, prompt: await p.evaluate(() => (document.querySelector('.ps-q') || {}).textContent || '') });
      console.log('ok', g, vis, slug, q, st.total);
    } catch (e) { console.log('err', slug, q, e.message.slice(0, 100)); }
    await ctx.close();
  }
  fs.writeFileSync(OUT + '/raw/manifest.json', JSON.stringify(man, null, 1));
  await b.close();
})();
