// node listq.js PORT slug [filter] : every Steps problem in a lesson, with the start of its text
const { chromium } = require('playwright');
const [PORT, slug, filt] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1366, height: 768 } });
  await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html`);
  await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 60000 });
  const L = await p.evaluate(() => window.AwsajSteps.list().map(x => [x.q, (document.querySelector(`[data-q="${x.q}"]`) || {}).textContent || '']));
  L.filter(([, t]) => !filt || t.includes(filt)).forEach(([q, t]) => console.log(q, '|', t.replace(/\s+/g, ' ').trim().slice(0, 100)));
  await b.close();
})();
