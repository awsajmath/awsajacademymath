/* Show answer puts the sign (<, > or =), never a number, between two values; an answer with its unit goes in its box;
   the boxes of a Check slide fill in. Usage: node show_answer_signs_test.js PORT */
require('./teacher_view.js');
const { chromium } = require('playwright');
const PORT = process.argv[2] || 8000;
const SLIDES = [   // lesson, slide (from 0), problem on the slide (from 0), what its spaces show
  ['g2-compare-and-order-unit-fractions', 4, 1, '>'], ['g2-compare-and-order-unit-fractions', 4, 2, '6'], ['g2-compare-and-order-non-unit-fractions', 4, 2, '>'],
  ['k-compare-any-two-numbers', 4, 2, '>'], ['g2-compare-lengths', 1, 2, '<'], ['g2-collect-and-represent-data', 1, 2, '75 dh'], ['g4-round-to-the-nearest-10-100-or-1000', 1, 2, '>']];
const PDF = [['g1-compare-numbers', 'youdo-2', '<|>|='], ['g2-compare-mass', 'youdo-1', '>'], ['g4-compare-and-order-negative-numbers', 'wedo-0', '<|>']];
(async () => {
  const b = await chromium.launch(); let good = 0, bad = 0;
  const ok = (c, m) => { c ? good++ : bad++; if (!c) console.log('  FAIL ' + m); };
  const open = async s => { const p = await b.newPage({ viewport: { width: 1440, height: 900 } }); await p.goto(`http://127.0.0.1:${PORT}/lessons/${s}/?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajWarmAns && window.AwsajMagic && window.AwsajPlayer && AwsajPlayer.nav); await p.waitForTimeout(1500); return p; };
  for (const [s, i, k, want] of SLIDES) {
    const p = await open(s); await p.evaluate(i => AwsajPlayer.nav.go(i), i); await p.waitForTimeout(400);
    const see = () => p.evaluate(([i, k]) => [...AwsajPlayer.slides[i].querySelectorAll('.ccell, .wcell')][k].querySelectorAll('.mg-a, [data-mg="txt"], .kd.ans').length && [...[...AwsajPlayer.slides[i].querySelectorAll('.ccell, .wcell')][k].querySelectorAll('.mg-a, [data-mg="txt"], .kd.ans')].filter(e => getComputedStyle(e).visibility !== 'hidden').map(e => e.textContent).join('|') || '', [i, k]);
    await p.evaluate(() => document.getElementById('ansBtn').click()); await p.waitForTimeout(300); const on = await see(); ok(on === want, `${s} slide ${i + 1}: shows "${on}", not "${want}"`);
    await p.evaluate(() => document.getElementById('ansBtn').click()); await p.waitForTimeout(300); const off = await see(); ok(off === '', `${s} slide ${i + 1}: "${off}" stays after Hide`);
    await p.close();
  }
  for (const [s, q, want] of PDF) {
    const p = await open(s); await p.evaluate(() => AwsajPlayer.setMode('sheet'));
    const find = q => [...document.querySelectorAll('#sheet iframe.hframe')].map(f => f.contentDocument && f.contentDocument.querySelector(`[data-q="${q}"]`)).find(Boolean);
    await p.waitForFunction(find, q); await p.waitForTimeout(500);
    const got = await p.evaluate(([f, q]) => { const e = eval(f)(q), M = AwsajMagic.ans, r = (AwsajMagic.solve || M.solve)(e, (AwsajMagic.sheetAns || M.sheetAns)(e), true); return [...r.boxes, ...r.cells].map(x => r.vals.get(x) || '').join('|'); }, [find.toString(), q]);
    ok(got === want, `${s} PDF view ${q}: "${got}", not "${want}"`); await p.close();
  }
  console.log(`show_answer_signs_test: ${good} passed, ${bad} failed`); await b.close(); process.exit(bad ? 1 : 0);
})();
