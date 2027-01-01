const { chromium } = require('playwright');
const fs = require('fs'); const { execSync } = require('child_process');
const { frame, css } = require('./base.js');
const S = require('./samples.js');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 700 }, deviceScaleFactor: 2 });
  for (const k of ['times', 'div']) {
    const s = S[k], dir = `/tmp/l6v3/gif-${k}`; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir);
    for (let n = 1; n <= 7; n++) {
      const html = `<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body style="padding:10px">${frame({ goal: s.goal, q: s.q(''), steps: s.steps, cur: s.ckStep, pic: s.check(n, s.ckMode) })}</body></html>`;
      fs.writeFileSync(`${dir}/f.html`, html);
      await p.goto(`file://${dir}/f.html`); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
      await (await p.$('.fr')).screenshot({ path: `${dir}/f${n}.png` });
    }
    const out = `/tmp/l6v3/out/${s.gif}`;
    execSync(`convert -loop 0 -delay 60 ${[1,2,3,4,5,6].map(n => `${dir}/f${n}.png`).join(' ')} -delay 200 ${dir}/f7.png -layers Optimize ${out}`);
    console.log('wrote', out, fs.statSync(out).size);
  }
  await b.close();
})();
