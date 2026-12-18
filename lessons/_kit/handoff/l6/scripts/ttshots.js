const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const errs = [];
 const runs = JSON.parse(process.argv[2]);
 for (const [slug, si, tag] of runs) { const p = await b.newPage({ viewport: { width: 1366, height: 768 } }); p.on('pageerror', e => errs.push(e.message));
  await p.goto(`http://localhost:8977/lessons/${slug}/index.html`); await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.list().length && window.AwsajCPATypes, null, { timeout: 15000 }); await p.waitForTimeout(600);
  await p.evaluate(i => window.AwsajPlayer.nav.go(i), si); await p.waitForTimeout(700);
  const q = await p.evaluate(i => { const S = window.AwsajSteps, sec = window.AwsajPlayer.slides[i]; const f = S.list().find(x => sec.contains(S._item(x.q).el)); return f && f.q; }, si);
  if (!q) { console.log(slug, si, 'no steps'); continue; }
  await p.evaluate(q => window.AwsajSteps.open(q), q); await p.waitForTimeout(1200);
  const st = await p.evaluate(() => window.AwsajSteps.state()); const n = st.preTotal;
  console.log(slug, q, n, st.source, await p.evaluate(() => (window.AwsajCPA.pre(window.AwsajSteps._item(window.AwsajSteps.state().problem).el) || {}).type));
  for (let k = 0; k < n; k++) { await (await p.$('.ps-layer')).screenshot({ path: `shots/${tag}-${k + 1}.png` }); await p.evaluate(() => window.AwsajSteps.next()); await p.waitForTimeout(500); }
  await p.close(); }
 console.log(errs); await b.close(); })();
