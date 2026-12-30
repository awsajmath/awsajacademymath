// The Magic pen on a problem's second picture (<aw-more>, player.js, 23 Dec): one tap writes the right number in each
// answer box, a color tap fills it, and Clear empties it. Run from the repo root: node .../more_pics_test.js [port]
require('./teacher_view.js');
const { chromium } = require('playwright');
const port = process.argv[2] || 8000;
const CASES = {                                // lesson: { prompt on the slide: the numbers, box by box }
  'g3-informal-written-methods-for-multiplication': { 'Find 31 × 7': '210,7,210,7,217' },
  'g5-multiply-fractions-by-integers': { 'Break apart the mixed number': '6,3,5,6,3,5' },
  'k-order-numbers-to-20': { '*2': '18,15,13,13,15,18' },
  'g3-fractions-on-a-number-line': { '*1': '1,4' },
  'g2-understand-the-numerators-of-non-unit-fractions': { 'A shape has 7 equal parts': '5,7' },
};
let bad = 0;
const ok = (t, m) => { if (!t) bad++; console.log((t ? 'ok   ' : 'FAIL ') + m); };
(async () => {
  const b = await chromium.launch(), c = await b.newContext({ viewport: { width: 1600, height: 900 }, serviceWorkers: 'block' });
  await Promise.all(Object.entries(CASES).map(async ([slug, want]) => {
    const p = await c.newPage(); p.on('pageerror', e => ok(false, slug + ': ' + e.message));
    await p.goto(`http://127.0.0.1:${port}/lessons/${slug}/?layout=aplus&bar=simple`);
    await p.waitForFunction(() => window.AwsajMagic && AwsajMagic.solve); await p.waitForTimeout(600);
    for (const [key, nums] of Object.entries(want)) {
      const to = await p.evaluate(k => { const S = [...document.querySelectorAll('#stage section')], M = S.filter(s => s.querySelector('aw-more')); return S.indexOf(k[0] === '*' ? M[+k.slice(1) - 1] : M.find(s => s.textContent.includes(k))); }, key);
      const cur = () => p.evaluate(() => [...document.querySelectorAll('#stage section')].findIndex(s => s.classList.contains('on')));
      for (let i = 0; i < 80 && await cur() < to; i++) { await p.keyboard.press('PageDown'); await p.waitForTimeout(20); }
      await p.waitForTimeout(400);
      const pts = await p.evaluate(() => {
        const s = document.querySelector('#stage section.on'); AwsajMagic.off(); AwsajMagic.set('answer');
        const R = AwsajMagic.solve(s, AwsajMagic.slideAns({ kind: 'slide' }, s), false);
        const at = R.cells.map(c => { const r = c.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }); return at;
      });
      for (const q of pts) { await p.mouse.click(...q); await p.waitForTimeout(30); }
      const read = sel => p.evaluate(q => { const s = document.querySelector('#stage section.on'); return [s, ...[...s.querySelectorAll('aw-more')].map(m => m.shadowRoot)].flatMap(r => [...r.querySelectorAll(q)]).map(t => t.textContent).join(','); }, sel);
      const got = await read('svg [data-mg="txt"]'); ok(got === nums, `${slug}: the pen writes ${nums}` + (got === nums ? '' : ` (got ${got})`));
      await p.evaluate(() => AwsajMagic.clear()); ok(await read('svg [data-mg="txt"]') === '', `${slug}: Clear empties the boxes`);
      await p.evaluate(() => { AwsajMagic.off(); AwsajMagic.set('color'); AwsajMagic.setColor('#1E88E5'); });
      await p.mouse.click(...pts[pts.length - 1]); await p.waitForTimeout(60);
      const n = () => p.evaluate(() => [...document.querySelectorAll('#stage section.on aw-more')].reduce((a, m) => a + m.shadowRoot.querySelectorAll('[data-mg-fill], [data-mgk]').length, 0));
      ok(await n() === 1, `${slug}: the color pen fills a box`); await p.evaluate(() => AwsajMagic.clear()); ok(await n() === 0, `${slug}: Clear takes the color off`);
    }
    await p.close();
  }));
  await b.close(); console.log(bad ? bad + ' FAILED' : 'all passed'); process.exit(bad ? 1 : 0);
})();
