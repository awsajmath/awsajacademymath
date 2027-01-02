const { chromium } = require('playwright');
const fs = require('fs');
const { frame, page } = require('./base.js');
const S = require('./samples4.js');
const only = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 2250, height: 1000 }, deviceScaleFactor: 2 });
  fs.mkdirSync('/tmp/l6v3/out4', { recursive: true });
  for (const [k, s] of Object.entries(S)) {
    if (only.length && !only.includes(k)) continue;
    const frames = s.frames.map(([cur, pic]) => frame({ goal: s.goal, q: s.q(cur > s.steps.length ? s.ans : ''), steps: s.steps, cur, pic, fold: s.fold, tight: s.tight }));
    const html = page(s.title, s.today ? `file:///tmp/l6b4/today-${s.today}.png` : '', 'the real Steps view: ' + s.note, s.frames.map(f => f[2]), frames, s.sub);
    fs.writeFileSync(`/tmp/l6v3/m4-${k}.html`, html);
    await p.goto(`file:///tmp/l6v3/m4-${k}.html`); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(600);
    await p.screenshot({ path: `/tmp/l6v3/out4/${s.file}`, fullPage: true });
    console.log('wrote', s.file);
  }
  await b.close();
})();
