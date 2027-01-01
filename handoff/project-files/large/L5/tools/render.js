const { chromium } = require('playwright'); const fs = require('fs');
const { frame, page } = require('./base.js'); const S = require('./samples.js');
const only = process.argv.slice(2);
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 2250, height: 1000 }, deviceScaleFactor: 2 });
  for (const [k, s] of Object.entries(S)) { if (only.length && !only.includes(k)) continue;
    const frames = s.frames.map(([cur, pic], i) => { const st = (s.stepsByFrame || [])[i] || s.steps; return frame({ goal: s.goal, q: s.q(cur > st.length ? (s.ans || '') : ''), steps: st, cur, pic }); });
    const html = page(s.title, `file:///tmp/l5/mock/today-${s.today}.png`, 'the real Steps view: ' + s.note, s.frames.map(f => f[2]), frames, s.sub);
    fs.writeFileSync(`/tmp/l5/mock/m-${k}.html`, html);
    await p.goto(`file:///tmp/l5/mock/m-${k}.html`); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
    await p.screenshot({ path: `/tmp/l5/mock/out-${s.file}`, fullPage: true }); console.log('wrote', s.file); }
  await b.close(); })();
