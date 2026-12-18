const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const c = await b.newContext({ viewport: { width: 1366, height: 768 } }); await c.addInitScript(() => { window.AWSAJ_CPA_OFF = true; });
 for (const [slug, si, tag] of JSON.parse(process.argv[2])) { const p = await c.newPage(); await p.goto(`http://localhost:8977/lessons/${slug}/index.html`); await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.list().length); await p.waitForTimeout(600);
 await p.evaluate(i => window.AwsajPlayer.nav.go(i), si); await p.waitForTimeout(700);
 const q = await p.evaluate(i => { const S = window.AwsajSteps, sec = window.AwsajPlayer.slides[i]; return S.list().find(x => sec.contains(S._item(x.q).el)).q; }, si);
 await p.evaluate(q => window.AwsajSteps.open(q), q); await p.waitForTimeout(1000); await (await p.$('.ps-layer')).screenshot({ path: `shots/before-${tag}.png` }); await p.close(); }
 await b.close(); })();
