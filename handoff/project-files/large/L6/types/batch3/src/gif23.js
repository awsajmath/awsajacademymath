// GIF of the Write it routine for sheet 23 (78 ÷ 3): one frame per D M S B step, 1.2 s each, last held 2.5 s.
const { chromium } = require('playwright');
const fs = require('fs'); const { execSync } = require('child_process');
const { frame, css } = require('./base.js');
const s = require('./samples3.js').div;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 700 }, deviceScaleFactor: 2 });
  const dir = '/tmp/l6v3/gif-dmsb'; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir);
  const files = [];
  for (let k = 1; k <= 8; k++) {
    const cur = s.wr0 + k - 1;
    const html = `<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body style="padding:10px">${frame({ goal: s.goal, q: s.q(''), steps: s.steps, cur, pic: s.write(k), fold: s.fold, tight: s.tight })}</body></html>`;
    fs.writeFileSync(`${dir}/f.html`, html);
    await p.goto(`file://${dir}/f.html`); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    const info = await p.evaluate(() => { const f = document.querySelector('.fr'), t = document.querySelector('.card .t'); return [f.scrollHeight, f.clientHeight, Math.round(t.offsetHeight / 33.8)]; });
    console.log('step', cur, 'h', info[0], info[1], 'card lines', info[2]);
    const f = `${dir}/f${k}.png`; await (await p.$('.fr')).screenshot({ path: f }); files.push(f);
  }
  const last = files.pop();
  const out = '/tmp/l6v3/out3/' + s.gif;
  execSync(`convert -loop 0 -delay 120 ${files.join(' ')} -delay 250 ${last} -layers Optimize ${out}`);
  console.log('wrote', out, fs.statSync(out).size);
  await b.close();
})();
