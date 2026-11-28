// Screenshots of the menu mockups: node shoot.js [a b c index] (serve the repo root on PORT, default 8833).
// Writes shots/<option>-<scene>-<width>-<theme>.jpg and fails on console errors or on anything wider than the screen.
const { chromium } = require(process.env.PW || 'playwright');
const PORT = process.env.PORT || 8833;
const BASE = `http://localhost:${PORT}/lessons/_kit/handoff/fable/mockups/menus/`;
const OUT = __dirname + '/shots/';
const SCENES = ['settings', 'toolbar', 'lessons', 'teaching'];
const which = process.argv.slice(2).length ? process.argv.slice(2) : ['a', 'b', 'c', 'index'];
(async () => {
  const b = await chromium.launch(); let bad = 0;
  for (const [w, h] of [[1366, 768], [1920, 1080]]) for (const theme of ['light', 'dark']) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    p.on('console', m => { if (m.type() === 'error') { bad++; console.log('console', m.text()); } });
    p.on('pageerror', e => { bad++; console.log('pageerror', e.message); });
    for (const o of which) {
      const scenes = o === 'index' ? ['a', 'b', 'c', 'now'] : SCENES;
      for (const s of scenes) {
        const url = o === 'index' ? `${BASE}index.html?theme=${theme}#${s}` : `${BASE}${o}.html?theme=${theme}&scene=${s}`;
        await p.goto(url, { waitUntil: 'networkidle' }); await p.waitForTimeout(o === 'index' ? 900 : 250);
        // anything spilling past the right edge of the screen, or a scene that scrolls sideways
        const over = await p.evaluate(() => [...document.querySelectorAll('.scene.on *')].filter(e => { const r = e.getBoundingClientRect(); return r.width && r.right > innerWidth + 1; }).slice(0, 3).map(e => e.className || e.tagName));
        if (over.length) { bad++; console.log('overflow', o, s, w, theme, over.join(', ')); }
        await p.screenshot({ path: `${OUT}${o}-${s}-${w}-${theme}.jpg`, quality: 72 });
      }
    }
    await p.close();
  }
  await b.close(); console.log(bad ? bad + ' problem(s)' : 'ok'); process.exit(bad ? 1 : 0);
})();
