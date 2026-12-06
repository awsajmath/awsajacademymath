// node iv.js PORT slug q : the last step's note, the notes list, the scroll box and the Why line (rects), side mode or not
const { chromium } = require('playwright');
const [PORT, slug, q] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1366, height: 768 } });
  await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html`);
  await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 60000 });
  await p.evaluate(q => { const e = document.querySelector(`[data-q="${q}"]`), s = e && e.closest('section'), i = window.AwsajPlayer.slides.indexOf(s); if (i >= 0) window.AwsajPlayer.nav.go(i); }, q);
  await p.waitForTimeout(400); await p.evaluate(q => window.AwsajSteps.open(q), q); await p.waitForTimeout(500);
  const M = (await p.evaluate(() => window.AwsajSteps.state())).total;
  for (let k = 1; k < M; k++) { await p.evaluate(() => window.AwsajSteps.next()); await p.waitForTimeout(150); }
  await p.waitForTimeout(900);
  console.log(JSON.stringify(await p.evaluate(() => { const box = document.querySelector('.ps-layer'), R = e => { if (!e) return null; const r = e.getBoundingClientRect(); return [Math.round(r.top), Math.round(r.bottom)]; };
    const sc = box.querySelector('.ps-scroll'), nl = box.querySelector('.ps-notes'), n = box.querySelector('.ps-note.ps-now'), w = box.querySelector('.ps-why');
    return { side: box.classList.contains('ps-side'), sc: R(sc), scs: [sc.scrollTop, sc.scrollHeight, sc.clientHeight], nl: R(nl), nls: [nl.scrollTop, nl.scrollHeight, nl.clientHeight], note: R(n), why: R(w), whyoff: w && w.classList.contains('ps-whyoff'), tight: nl.classList.contains('ps-tight') }; })));
  await b.close();
})();
