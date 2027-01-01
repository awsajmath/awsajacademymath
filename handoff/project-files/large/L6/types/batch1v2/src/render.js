const { chromium } = require('playwright');
const fs = require('fs');
const { frame, page } = require('./base.js');
const S = require('./samples.js');
const ANS = { quick: '56', times: '42', count: '15', shapes: '8', frac: '2/3', place: '8,347', round: '6,100', time: '35', div: '7' };
const only = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 2250, height: 1000 }, deviceScaleFactor: 2 });
  for (const [k, s] of Object.entries(S)) {
    if (only.length && !only.includes(k)) continue;
    const frames = s.frames.map(([cur, pic]) => frame({ goal: s.goal, q: s.q(cur > s.steps.length ? ANS[k] : ''), steps: s.steps, cur, pic }));
    const html = page(s.title, s.today ? `file:///tmp/l6v3/today-${s.today}.png` : '', 'the real Steps view: ' + s.note, s.frames.map(f => f[2]), frames, s.sub);
    fs.writeFileSync(`/tmp/l6v3/m-${k}.html`, html);
    await p.goto(`file:///tmp/l6v3/m-${k}.html`); await p.waitForTimeout(600);
    fs.mkdirSync('/tmp/l6v3/out', { recursive: true });
    if (s.today) await p.screenshot({ path: `/tmp/l6v3/out/${s.file}`, fullPage: true }); else await (await p.$('.page')).screenshot({ path: `/tmp/l6v3/out/${s.file}` });
    console.log('wrote', s.file);
  }
  await b.close();
})();
