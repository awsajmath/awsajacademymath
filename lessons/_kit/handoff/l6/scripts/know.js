const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const errs = [];
 for (const [slug, si, tag] of JSON.parse(process.argv[2])) { const p = await b.newPage({ viewport: { width: 1366, height: 768 } }); p.on('pageerror', e => errs.push(e.message));
 await p.goto(`http://localhost:8977/lessons/${slug}/index.html`); await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.list().length && window.AwsajCPATypes); await p.waitForTimeout(600);
 await p.evaluate(i => window.AwsajPlayer.nav.go(i), si); await p.waitForTimeout(700);
 const q = await p.evaluate(i => { const S = window.AwsajSteps, sec = window.AwsajPlayer.slides[i]; return S.list().find(x => sec.contains(S._item(x.q).el)).q; }, si);
 await p.evaluate(q => window.AwsajSteps.open(q), q); await p.waitForTimeout(800);
 const seq = [];
 for (let k = 0; k < 30; k++) { const s = await p.evaluate(() => window.AwsajSteps.state()); seq.push(s.stage[0] + (s.view === 'all' ? '*' : '')); if (s.stage === 'know') { await p.waitForTimeout(400); await (await p.$('.ps-layer')).screenshot({ path: `shots/know-${tag}.png` }); }
  if (s.view === 'all') break; await p.evaluate(() => window.AwsajSteps.next()); await p.waitForTimeout(250); }
 await p.evaluate(() => window.AwsajSteps.back()); await p.waitForTimeout(200); const b1 = await p.evaluate(() => window.AwsajSteps.state().stage);
 await p.evaluate(() => window.AwsajSteps.back()); await p.waitForTimeout(200); const b2 = await p.evaluate(() => [window.AwsajSteps.state().stage, window.AwsajSteps.state().step]);
 console.log(slug, seq.join(''), 'back:', b1, b2.join(','));
 await p.close(); }
 console.log(errs); await b.close(); })();
