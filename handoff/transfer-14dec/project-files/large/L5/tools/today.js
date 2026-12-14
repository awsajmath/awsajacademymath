// capture the real Steps view on main: node today.js PORT name slug q step [name slug q step ...]
const { chromium } = require('playwright');
const [PORT, ...rest] = process.argv.slice(2);
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1366, height: 768 }, deviceScaleFactor: 2 });
  for (let i = 0; i < rest.length; i += 4) { const [name, slug, q, step] = rest.slice(i, i + 4);
    await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html`); await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 60000 });
    await p.waitForTimeout(1500); await p.evaluate(() => { const x = document.querySelector('#guideX'); if (x && x.offsetParent) x.click(); });
    await p.evaluate(q => { const P = window.AwsajPlayer, el = [...document.querySelectorAll('[data-q]')].find(e => e.dataset.q === q); const sec = el && el.closest('section'); const k = sec ? P.slides.indexOf(sec) : -1; if (k >= 0) P.nav.go(k); }, q);
    await p.waitForTimeout(1200);
    await p.screenshot({ path: `/tmp/l5/mock/slide-${name}.png` });
    const ok = await p.evaluate(q => window.AwsajSteps.open(q), q); await p.waitForTimeout(1200);
    if (+step > 1) { await p.evaluate(n => window.AwsajSteps.go(n), +step); await p.waitForTimeout(800); }
    const st = await p.evaluate(() => window.AwsajSteps.state());
    console.log(name, ok, JSON.stringify(st).slice(0, 600));
    const r = await p.evaluate(() => { const l = document.querySelector('.ps-layer'); if (!l) return null; const r = l.getBoundingClientRect(); return { x: r.left, y: r.top, width: r.width, height: r.height }; });
    if (r) await p.screenshot({ path: `/tmp/l5/mock/today-${name}.png`, clip: { x: Math.max(0, r.x - 3), y: Math.max(0, r.y), width: Math.min(r.width + 6, 1366 - Math.max(0, r.x - 3)), height: Math.min(r.height + 3, 767 - r.y) } });
    try { await p.evaluate(() => window.AwsajSteps.close()); } catch (e) { }
  }
  await b.close(); })();
