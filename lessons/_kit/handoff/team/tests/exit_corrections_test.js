// "Exit ticket corrections" (Tim, 26 Dec; lessons/player/exitcorrections.js, words in lessons/_kit/exit_corrections/build.py). Checks:
//   - build.py --check: every number sentence is true, the answers are the exit slide's own, the json is up to date
//   - every lesson with a page: the gold row on the Finish card opens it; every wrong answer shows 3 steps, nothing scrolls or is cut
//   - the printed page is one landscape page (Letter and A4); a lesson with no page has no gold row
//   - keys: arrows change the wrong answer, Escape closes only this page, the slide behind does not move
//   node lessons/_kit/handoff/team/tests/exit_corrections_test.js [PORT] [shotsDir]   (a server on the repo root; 8841)
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), fs = require('fs'), path = require('path'), { spawnSync } = require('child_process');
const PORT = process.argv[2] || 8841, SHOTS = process.argv[3], ROOT = path.join(__dirname, '../../../../..'), DIR = path.join(ROOT, 'lessons/exit-corrections');
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL', m); } };
const S = fs.readdirSync(DIR).filter(f => f.endsWith('.json')).flatMap(f => Object.keys(JSON.parse(fs.readFileSync(path.join(DIR, f), 'utf8'))));
const url = s => `http://localhost:${PORT}/lessons/${s}/index.html?layout=aplus&bar=simple#slide=5`;
const FIT = () => { const o = [], q = s => document.querySelectorAll('#tmPage ' + s);
  q('.tm-m,.tm-l').forEach(e => { if (e.scrollHeight > e.clientHeight + 1) o.push(e.className + ' scrolls ' + (e.scrollHeight - e.clientHeight)); });
  q('.tm-p,.tm-t,.tm-mean,.tm-ck,.tm-h').forEach(e => { if (e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 1) o.push(e.className + ' cut: ' + e.textContent.slice(0, 40)); });
  q('.tm-p svg').forEach(v => { const b = v.getBBox(), V = v.viewBox.baseVal; if (b.x < -3 || b.y < -3 || b.x + b.width > V.width + 3 || b.y + b.height > V.height + 3) o.push('picture cut'); });
  return o; };
const pages = pdf => (pdf.toString('latin1').match(/\/Type\s*\/Page[^s]/g) || []).length;
(async () => {
  const r = spawnSync('python3', [path.join(ROOT, 'lessons/_kit/exit_corrections/build.py'), '--check'], { encoding: 'utf8' }); ok(r.status === 0, 'build.py --check: ' + r.stdout);
  const b = await chromium.launch(); let i = 0;
  const open = async (p, s) => { await p.goto(url(s)); await p.waitForFunction(() => window.AwsajEndLesson && window.AwsajExitFix, null, { timeout: 30000 }); await p.waitForTimeout(700); await p.evaluate(() => window.AwsajEndLesson.open()); };
  await Promise.all([0, 1, 2].map(async () => { const c = await b.newContext({ viewport: { width: 1366, height: 768 } }); while (i < S.length) {
    const s = S[i++], p = await c.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message));
    try {
      await open(p, s); await p.click('.fe-tm'); const n = await p.locator('#tmPage [data-tm-i]').count(); ok(n >= 4, `${s}: ${n} choices`);
      for (let k = 0; k < n; k++) { await p.click(`#tmPage [data-tm-i="${k}"]`); const f = await p.evaluate(FIT); ok(!f.length, `${s} ${k}: ${f.join(' | ')}`);
        if (k !== n - 2) ok(await p.locator('#tmPage .tm-s > div').count() === 3, `${s} ${k}: 3 steps`); if (SHOTS && k < n - 2) await p.screenshot({ path: `${SHOTS}/${s}-${k}.jpg`, type: 'jpeg', quality: 70 }); }
      const html = await p.evaluate(() => window.AwsajExitFix.paper()), q = await c.newPage(); await q.goto(`http://localhost:${PORT}/about.html`); await q.setContent(html); await q.waitForFunction(() => document.documentElement.dataset.fit);
      ok(+(await q.evaluate(() => document.documentElement.dataset.fit)) > 12, `${s}: printed pictures too small`);
      for (const format of ['Letter', 'A4']) { const pdf = await q.pdf({ format, landscape: true, printBackground: true, margin: { top: '9mm', bottom: '9mm', left: '9mm', right: '9mm' } }); ok(pages(pdf) === 1, `${s}: ${pages(pdf)} ${format} pages`); if (SHOTS && format === 'A4') fs.writeFileSync(`${SHOTS}/${s}.pdf`, pdf); }
      await q.close(); ok(!errs.length, `${s}: ${errs[0]}`);
    } catch (e) { ok(false, `${s}: ${e.message.split('\n')[0]}`); }
    await p.close(); } await c.close(); }));
  const p = await b.newPage({ viewport: { width: 1366, height: 768 } }), at = () => p.evaluate(() => [...document.querySelectorAll('#stage section')].findIndex(x => x.classList.contains('on')));
  await open(p, 'g2-subtract-two-numbers-across-a-10'); await p.click('.fe-tm'); const a = await at();
  await p.keyboard.press('ArrowDown'); ok(await p.evaluate(() => /54/.test(document.querySelector('#tmPage .tm-mean > b').textContent)), 'arrow down: the next wrong answer');
  await p.keyboard.press('ArrowRight'); await p.keyboard.press('PageDown'); await p.waitForTimeout(400); ok(await at() === a, 'the slide behind does not move');
  await p.keyboard.press('Escape'); ok(await p.evaluate(() => !window.AwsajExitFix.isOpen() && window.AwsajEndLesson.isOpen()), 'Escape closes this page, the Finish card stays');
  await open(p, 'g3-perimeter-of-a-rectangle'); await p.waitForTimeout(900); ok(!(await p.locator('.fe-tm').count()), 'a lesson with no page has no gold row');
  await b.close(); console.log(`exit_corrections_test: ${S.length} lessons, ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
