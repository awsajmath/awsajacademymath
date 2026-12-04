// usage: node shoot.js url out.png [width] [clipHeight] [selector]
const { chromium } = require('playwright');
(async () => {
  const [url, out, w = '900', h = '0', sel = ''] = process.argv.slice(2);
  let b;
  try { b = await chromium.launch(); } catch (e) { b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' }); }
  const p = await b.newPage({ viewport: { width: +w, height: 1200 }, deviceScaleFactor: 1.5 });
  await p.goto(url, { waitUntil: 'load' });
  await p.waitForTimeout(800);
  if (sel) { await (await p.$(sel)).screenshot({ path: out }); }
  else if (+h) await p.screenshot({ path: out, clip: { x: 0, y: 0, width: +w, height: +h } });
  else await p.screenshot({ path: out, fullPage: true });
  await b.close();
})();
