// node gq.js PORT slug... : each problem's goal line and last step (checks the main-idea wording)
const { chromium } = require('playwright'), path = require('path');
const [PORT, ...slugs] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  for (const slug of slugs) {
    const p = await b.newPage({ viewport: { width: 1366, height: 768 } }); p.on('pageerror', e => console.log('ERR', e.message));
    if (process.env.DEV) for (const f of ['probsteps.js', 'probsteps.css']) await p.route('**/player/' + f + '*', r => r.fulfill({ path: path.join(process.env.DEV, f), contentType: f.endsWith('js') ? 'text/javascript' : 'text/css' }));
    await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html`);
    await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 60000 });
    const qs = await p.evaluate(() => window.AwsajSteps.list().map(x => x.q));
    for (const q of qs) {
      const r = await p.evaluate(async q => { const e = document.querySelector(`[data-q="${q}"]`), s = e && e.closest('section'), i = window.AwsajPlayer.slides.indexOf(s); if (i >= 0) window.AwsajPlayer.nav.go(i);
        await new Promise(r => setTimeout(r, 150)); if (!(await window.AwsajSteps.open(q))) return null; const st = window.AwsajSteps.state(); window.AwsajSteps.close(); return st; }, q);
      if (r) console.log(slug, q, '| GOAL:', r.goal, '| LAST:', r.steps[r.steps.length - 1], '| WHY:', r.why);
    }
    await p.close();
  }
  await b.close();
})();
