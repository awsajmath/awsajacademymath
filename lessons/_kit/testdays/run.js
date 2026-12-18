// node lessons/_kit/testdays/run.js <site url> <out.json>: runs plan.js in the site page, writes the result
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => { const [url, outF] = process.argv.slice(2); const b = await chromium.launch(); const pg = await b.newPage();
  pg.on('pageerror', e => console.log('ERR', e.message));
  await pg.goto(url); await pg.waitForFunction(() => window.PACING && window.maGradePlan && window.AwsajAssess, null, { timeout: 30000 });
  await pg.addScriptTag({ content: fs.readFileSync(path.join(__dirname, 'plan.js'), 'utf8') });
  const r = await pg.evaluate(() => testDaysPlan());
  fs.writeFileSync(outF, JSON.stringify(r)); console.log(r.log.slice(0, 40).join('\n'));
  for (const [g, x] of Object.entries(r.out)) console.log(g, 'lessons', x.lessons, 'tests', x.tests, 'std ends', x.std_end, 'dropped', x.dropped, JSON.stringify(x.ranges));
  await b.close(); })();
