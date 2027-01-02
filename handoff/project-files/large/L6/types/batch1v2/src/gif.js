const { chromium } = require('playwright');
const fs = require('fs'); const { execSync } = require('child_process');
const { frame, css } = require('./base.js');
const S = require('./samples.js');
const X = require('./x12.js');
// Check it GIFs: frame 0 shows the short card and an empty picture; each later frame adds one strip, one chart row and one number.
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 700 }, deviceScaleFactor: 2 });
  const jobs = [
    ...['times', 'div'].map(k => ({ k, s: S[k], N: 7, pic: n => S[k].check(n, S[k].ckMode), gif: S[k].gif })),
    { k: 'x12', s: X.B, N: 2, pic: n => X.B.pic(n), gif: '02b-check-it-12x12.gif' }];
  for (const { k, s, N, pic, gif } of jobs) {
    const dir = `/tmp/l6v3/gif-${k}`; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir);
    const n0 = k === 'x12' ? -1 : 0; // x12: -1 = empty, 0 = block of 10
    const files = [];
    for (let n = n0; n <= N; n++) {
      const html = `<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body style="padding:10px">${frame({ goal: s.goal, q: s.q(''), steps: s.steps, cur: s.ckStep, pic: pic(n) })}</body></html>`;
      fs.writeFileSync(`${dir}/f.html`, html);
      await p.goto(`file://${dir}/f.html`); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
      const f = `${dir}/f${n - n0}.png`; await (await p.$('.fr')).screenshot({ path: f }); files.push(f);
    }
    const last = files.pop(), first = files.shift();
    const out = `/tmp/l6v3/out/${gif}`;
    const mid = k === 'x12' ? 120 : 70;
    execSync(`convert -loop 0 -delay 120 ${first} -delay ${mid} ${files.join(' ')} -delay 250 ${last} -layers Optimize ${out}`);
    console.log('wrote', out, fs.statSync(out).size);
  }
  await b.close();
})();
