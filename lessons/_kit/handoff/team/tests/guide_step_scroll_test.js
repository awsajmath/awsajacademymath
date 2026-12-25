// The Guide's step arrows keep the panel where it is (Tim, 24 Dec: "when I press the arrow it jumps back to the top of the guide"):
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/guide_step_scroll_test.js PORT
// The panel is scrolled to the Steps box; every tap on next, back and a dot leaves the arrows at the same height on screen.
// A new problem still starts at the top.
'use strict';
const { chromium } = require(['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } }));
const PORT = process.argv[2] || 8841, SHOT = process.argv[3];
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
async function run(b, slug, view, W, H, open) {
  const p = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: SHOT ? 2 : 1 }), L = `${slug} ${view} ${W}x${H}${open ? ' steps open' : ''}`; p.setDefaultTimeout(15000); await p.addInitScript(() => { try { localStorage.setItem('awsajPlayer:guideView', 'full'); } catch (e) { } });
  p.on('pageerror', e => ok(false, `${L}: page error ${e.message}`)); await p.route(/workers\.dev/, r => r.abort());
  await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=aplus&bar=simple${view}`);
  await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready); await p.waitForTimeout(2500);
  for (let i = 0; i < 14 && !await p.locator('#guide .g3snext:not([disabled])').count(); i++) { await p.keyboard.press('ArrowRight'); await p.waitForTimeout(700); }
  if (!await p.locator('#guide .g3snext').count()) { ok(false, `${L}: no steps found`); return p.close(); }
  if (open) { await p.evaluate(() => { const q = AwsajGuide3.steps().q; AwsajSteps.open(q); }); await p.waitForTimeout(1200); }
  const at = () => p.evaluate(() => { const gb = document.getElementById('guideBody'), s = document.querySelector('#guide .g3steps'); return { top: gb.scrollTop, y: s ? s.getBoundingClientRect().top : null, step: (document.querySelector('#guide .g3sof') || {}).textContent }; });
  await p.evaluate(() => { const gb = document.getElementById('guideBody'), s = document.querySelector('#guide .g3steps'); gb.scrollTop += s.getBoundingClientRect().top - gb.getBoundingClientRect().top - 60; });
  const a = await at(); ok(a.top > 20, `${L}: the panel is scrolled ${a.top}`);
  if (SHOT) await p.screenshot({ path: `${SHOT}-0.png` });
  let n = 0;
  for (const s of ['.g3snext', '.g3snext', '.g3sprev', '.g3dot']) {
    const el = p.locator(`#guide ${s}:not([disabled])`).first(); if (!await el.count()) continue;
    const was = await at(); await el.evaluate(e => e.click()); await p.waitForTimeout(700); const c = await at(); n++;
    ok(c.y !== null && Math.abs(c.y - was.y) <= 3, `${L}: ${s} moved the arrows ${was.y} to ${c.y} (scroll ${was.top} to ${c.top}, ${was.step} to ${c.step})`);
    if (SHOT && n === 1) await p.screenshot({ path: `${SHOT}-1.png` });
  }
  if (!open) { const w = await p.evaluate(() => AwsajGuide3.steps().q); await p.locator('#guide').evaluate(() => document.activeElement && document.activeElement.blur()); await p.keyboard.press('ArrowRight'); await p.waitForTimeout(900);
    const c = await at(), w2 = await p.evaluate(() => AwsajGuide3.steps().q); ok(c.top < 3, `${L}: a new problem (${w} to ${w2}) starts at the top, ${c.top}`); }
  await p.close();
}
(async () => {
  const b = await chromium.launch(), F = 'g4-multiply-a-unit-fraction-by-an-integer';
  const sets = SHOT ? [[F, '#sheet', 1920, 940]] : [[F, '#sheet', 1920, 940], [F, '', 1366, 700], [F, '#sheet', 1366, 700, true], ['g3-area-as-multiplication', '', 1600, 800], ['g3-area-as-multiplication', '#sheet', 1280, 720]];
  await Promise.all(sets.map(s => run(b, ...s).catch(e => ok(false, `${s}: crashed ${e.message.slice(0, 200)}`))));
  await b.close(); console.log(`guide_step_scroll_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
