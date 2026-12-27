// Text size of the right tabs panel (Tim, 6 Dec, mockup B): one "Aa" button in the panel's tab bar opens a small slider
// (70 to 150%); the Guide, Support and Contents tabs grow with it; the size is remembered site-wide (one key,
// awsajPlayer:aplus:textSize2; Tim 14 Dec: the label 100% is the old 80%, real zoom = label x 0.8), so another lesson opens at the same size; at 150% nothing runs past the panel's edge.
//   node textsize_test.js PORT [shotsDir]     (serve the repo root first: python3 -m http.server PORT)
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv[2] || 8977), BASE = `http://127.0.0.1:${PORT}/`, SHOTS = process.argv[3];
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const A = 'g2-measure-in-metres-and-centimetres', B = 'g4-add-whole-numbers-with-more-than-four-digits';
async function load(p, slug) {
  await p.goto(`${BASE}lessons/${slug}/index.html?layout=aplus`);
  await p.waitForFunction(() => window.AwsajPlayer && window.AwsajPlayer.nav && document.getElementById('apTsz'), null, { timeout: 20000 });
  await p.waitForTimeout(1500); await p.evaluate(() => window.AwsajPlayer.nav.go(1)); await p.waitForTimeout(900);
}
const state = p => p.evaluate(() => {
  const pane = [...document.querySelectorAll('#apBody .appane')].find(x => x.classList.contains('on') && !/^tool:/.test(x.dataset.id || ''));
  const pr = pane && pane.getBoundingClientRect();
  // anything visible in the pane past its right edge (the panel must not break at the largest size)
  const past = pane ? [...pane.querySelectorAll('*')].filter(e => { const r = e.getBoundingClientRect(); return r.width && r.height && getComputedStyle(e).visibility !== 'hidden' && r.right > pr.right + 2 && !e.closest('[hidden]'); }).length : -1;
  return { zoom: pane ? +getComputedStyle(pane).zoom : null, id: pane && pane.dataset.id, past, val: +document.querySelector('#apTszPop input').value,
    key: localStorage.getItem('awsajPlayer:aplus:textSize2'), open: !document.getElementById('apTszPop').hidden, on: document.getElementById('apTsz').classList.contains('on') };
});
const setTo = (p, v) => p.evaluate(v => { const r = document.querySelector('#apTszPop input'); r.value = v; r.dispatchEvent(new Event('input', { bubbles: true })); }, v);
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }), p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(String(e)));
  await load(p, A);
  let s = await state(p);
  ok(Math.abs(s.zoom - 0.8) < 0.01 && s.val === 100 && !s.open && !s.on, `${A}: opens at 100% with the slider closed ${JSON.stringify(s)}`);
  const bb = await (await p.$('#apTsz')).boundingBox();
  ok(bb && bb.width >= 40 && bb.height >= 40, `the "Aa" button is a touch size (${bb && Math.round(bb.width)} x ${bb && Math.round(bb.height)})`);
  await p.click('#apTsz'); await p.waitForTimeout(200); s = await state(p);
  ok(s.open, 'the "Aa" button opens the slider');
  const pr = await p.evaluate(() => { const r = document.getElementById('apTszPop').getBoundingClientRect(); return r.left >= 0 && r.right <= innerWidth && r.bottom <= innerHeight; });
  ok(pr, 'the slider is on screen');
  await setTo(p, 130); await p.waitForTimeout(300); s = await state(p);
  ok(Math.abs(s.zoom - 1.04) < 0.01 && s.key === '130' && s.on, `130%: the panel's text grows and the size is saved ${JSON.stringify(s)}`);
  await setTo(p, 150); await p.waitForTimeout(400); s = await state(p);
  ok(Math.abs(s.zoom - 1.2) < 0.01 && s.key === '150', `150%: the largest size ${JSON.stringify(s)}`);
  ok(s.past === 0, `150%: nothing in the ${s.id} tab runs past the panel's edge (${s.past})`);
  if (SHOTS) await p.screenshot({ path: `${SHOTS}/textsize-150-open.png` });
  await p.keyboard.press('Escape'); await p.waitForTimeout(150); s = await state(p);
  ok(!s.open, 'Escape closes the slider');
  for (const tab of ['contents', 'support']) {
    const t = await p.$(`[data-open="${tab}"]`); if (!t) continue;
    await t.click(); await p.waitForTimeout(500); s = await state(p);
    ok(Math.abs(s.zoom - 1.2) < 0.01 && s.past === 0, `150%: the ${tab} tab grows too and stays inside the panel ${JSON.stringify(s)}`);
  }
  const g = await p.$('[data-open="guide"]'); if (g) { await g.click(); await p.waitForTimeout(400); }
  // another lesson opens at the size last chosen (one site-wide key)
  await setTo(p, 145); await p.waitForTimeout(200);
  await load(p, B); s = await state(p);
  ok(Math.abs(s.zoom - 1.16) < 0.01 && s.val === 145 && s.on, `${B}: opens at the size chosen in ${A} (145%) ${JSON.stringify(s)}`);
  if (SHOTS) await p.screenshot({ path: `${SHOTS}/textsize-145-other-lesson.png` });
  // the paper player (A+) has the same panel and the same size
  await p.goto(`${BASE}lessons/paper/?src=lessons/papers/g3-understand-the-whole/homework-core.json&layout=aplus`);
  await p.waitForFunction(() => document.getElementById('apTsz'), null, { timeout: 20000 }).catch(() => null); await p.waitForTimeout(1500);
  const pp = await p.evaluate(() => document.getElementById('apTsz') ? +getComputedStyle(document.getElementById('apdeck')).getPropertyValue('--ap-tz') : null);
  ok(pp == null || Math.abs(pp - 1.16) < 0.01, `paper player: the same size (${pp})`);
  await load(p, A); await p.click('#apTsz'); await setTo(p, 100); await p.waitForTimeout(200); s = await state(p);
  ok(Math.abs(s.zoom - 0.8) < 0.01 && !s.on && s.key === '100', `back to 100% ${JSON.stringify(s)}`);
  ok(!errs.length, `no page errors (${errs.slice(0, 3).join(' | ')})`);
  await b.close();
  console.log(`textsize: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
