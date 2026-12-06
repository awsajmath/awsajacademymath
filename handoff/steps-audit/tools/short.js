// node short.js PORT slug q : a short screen (1366 x 470), in place; each step's note rect against the scroll area
const { chromium } = require('playwright');
const [PORT, slug, q] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1366, height: process.env.RESIZE ? 768 : 470 } });
  await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html${process.env.QS || ""}`);
  await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 60000 });
  if (process.env.RESIZE) { await p.setViewportSize({ width: 1366, height: 470 }); await p.waitForTimeout(1200); }
  const Q = q === 'auto' ? await p.evaluate(() => { const l = window.AwsajSteps.list(); return l.reduce((a, x) => x.kind === 'slide' ? x : a, l[0]).q; }) : q; console.log('q', Q);
  await p.evaluate(q => { const e = document.querySelector(`[data-q="${q}"]`), s = e && e.closest('section'), i = window.AwsajPlayer.slides.indexOf(s); if (i >= 0) window.AwsajPlayer.nav.go(i); }, Q);
  await p.waitForTimeout(500);
  await p.evaluate(q => window.AwsajSteps.open(q, { mode: 'inplace' }), Q); await p.waitForTimeout(900);
  const M = await p.evaluate(() => window.AwsajSteps.state().total);
  for (let k = 1; k <= M; k++) {
    const r = await p.evaluate(() => { const sc = document.querySelector('.ps-layer .ps-scroll'), n = document.querySelector('.ps-layer .ps-note.ps-now'), a = sc.getBoundingClientRect(), c = n.getBoundingClientRect();
      return { side: document.querySelector('.ps-layer').classList.contains('ps-side'), sc: [Math.round(a.top), Math.round(a.bottom)], note: [Math.round(c.top), Math.round(c.bottom)], text: n.textContent.slice(0, 80) }; });
    console.log(k, JSON.stringify(r));
    await p.screenshot({ path: `/tmp/claude-0/s/162707212862/scratchpad/1c/g22/short-${k}.png` });
    if (k < M) { await p.click('.ps-layer .ps-next'); await p.waitForTimeout(900); }
  }
  await b.close();
})();
