// "Exit ticket corrections" (Tim, 26 Dec; lessons/player/exitcorrections.js, words in lessons/_kit/exit_corrections/words/). Checks:
//   - build.py --check: every number sentence is true, the answers are the exit slide's own, the json is up to date
//   - every lesson with a page: every wrong answer shows 3 steps, nothing scrolls, is cut or is an empty picture; the printed page is one landscape page (Letter and A4)
//   - 1 of every 25 lessons is opened for real: the gold row on the Finish card opens the page; a lesson with no page has no corrections tile
//   - keys: arrows change the wrong answer, Escape closes only this page, the slide behind does not move
//   node lessons/_kit/handoff/team/tests/exit_corrections_test.js [PORT] [shotsDir] [dataDir]   (a server on the repo root; 8841)
//   dataDir = the folder build.py wrote for a few word files: checks only those lessons. shotsDir gets one picture of every page (.jpg) and the printed pages (.pdf).
//   PART=2/4 does the second quarter of the lessons, so that 4 runs can share the work.
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), fs = require('fs'), path = require('path'), { spawnSync } = require('child_process');
const PORT = process.argv[2] || 8841, SHOTS = process.argv[3], ROOT = path.join(__dirname, '../../../../..'), SOME = process.argv[4], DIR = SOME || path.join(ROOT, 'lessons/exit-corrections'), [PN, PT] = (process.env.PART || '1/1').split('/').map(Number);
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL', m); } };
const DATA = Object.assign({}, ...fs.readdirSync(DIR).filter(f => f.endsWith('.json')).map(f => JSON.parse(fs.readFileSync(path.join(DIR, f), 'utf8'))));
const S = Object.keys(DATA).filter((_, i) => i % PT === PN - 1), REAL = SOME ? [] : S.filter((_, i) => i % 25 === 0), NONE = (process.env.NONE || fs.readdirSync(path.join(ROOT, 'lessons')).find(d => /^(k|g\d)-/.test(d) && !DATA[d] && fs.existsSync(path.join(ROOT, 'lessons', d, 'index.html'))));
const exit = s => (fs.readFileSync(path.join(ROOT, 'lessons', s, 'index.html'), 'utf8').match(/<section data-sec="Exit"[^]*?<\/section>/g) || []).map(x => x.replace(/^<section[^>]*>|<\/section>$|<style[^]*?<\/style>/g, '')).join('');
const url = s => `http://localhost:${PORT}/lessons/${s}/index.html?layout=aplus&bar=simple#slide=5`;
const FIT = () => { const o = [], q = s => document.querySelectorAll('#tmPage ' + s);
  q('.tm-m,.tm-l').forEach(e => { if (e.scrollHeight > e.clientHeight + 1) o.push(e.className + ' scrolls ' + (e.scrollHeight - e.clientHeight)); });
  q('.tm-p,.tm-t,.tm-mean,.tm-ck,.tm-h').forEach(e => { if (e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 1) o.push(e.className + ' cut: ' + e.textContent.slice(0, 40)); });
  q('.tm-t').forEach(e => { const [a, b] = e.children, w = document.createRange(); w.selectNodeContents(a); if (w.getBoundingClientRect().right > b.getBoundingClientRect().left - 2) o.push('button words touch: ' + a.textContent); });
  q('.tm-p').forEach(e => { const t = e.querySelector('.tm-e'); if (!e.firstElementChild || (t && t.scrollWidth > e.clientWidth + 1)) o.push('picture empty or too wide: ' + e.textContent.slice(0, 30)); });
  q('.tm-p > svg').forEach(v => { const b = v.getBBox(), V = v.viewBox.baseVal; if (b.x < -4 || b.y < -9 || b.x + b.width > V.width + 4 || b.y + b.height > V.height + 9) o.push(`picture outside its box ${[b.x, b.y, b.x + b.width - V.width, b.y + b.height - V.height].map(Math.round)}`); });
  return o; };
const pages = pdf => (pdf.toString('latin1').match(/\/Type\s*\/Page[^s]/g) || []).length;
(async () => {
  if (!SOME && PN === 1) { const r = spawnSync('python3', [path.join(ROOT, 'lessons/_kit/exit_corrections/build.py'), '--check'], { encoding: 'utf8' }); ok(r.status === 0, 'build.py --check: ' + r.stdout); }
  const b = await chromium.launch(), size = { viewport: { width: 1366, height: 768 } };
  const open = async (p, s) => { await p.goto(url(s)); await p.waitForFunction(() => window.AwsajEndLesson && window.AwsajExitFix, null, { timeout: 30000 }); await p.waitForTimeout(900); await p.evaluate(() => window.AwsajEndLesson.open()); };
  // every lesson, fast: one open lesson shows the pages of all the others (their own exit slide is put in, for its picture)
  let i = 0; const errs = [];
  await Promise.all([0, 1, 2].map(async () => { const c = await b.newContext(size), p = await c.newPage(), q = await c.newPage(); p.on('pageerror', e => errs.push(e.message));
    await open(p, 'g2-subtract-two-numbers-across-a-10'); await p.waitForFunction(() => window.AwsajExitPics); await p.evaluate(() => { window.AwsajEndLesson.close && window.AwsajEndLesson.close(); const s = [...document.querySelectorAll('#stage section[data-sec="Exit"]')]; s.slice(1).forEach(e => e.remove()); }); await q.goto(`http://localhost:${PORT}/about.html`);
    while (i < S.length) { const s = S[i++]; try {
      const n = await p.evaluate(([h, d]) => { document.querySelector('#stage section[data-sec="Exit"]').innerHTML = h; window.AwsajExitFix.open({ data: d, next: 'The next lesson' }); return document.querySelectorAll('#tmPage [data-tm-i]').length; }, [exit(s), DATA[s]]); ok(n >= 3, `${s}: ${n} choices`);
      for (let k = 0; k < n; k++) { await p.evaluate(k => document.querySelector(`#tmPage [data-tm-i="${k}"]`).click(), k); const f = await p.evaluate(FIT); ok(!f.length, `${s} ${k}: ${f.join(' | ')}`);
        if (k !== n - 2) ok(await p.locator('#tmPage .tm-s > div').count() === 3, `${s} ${k}: 3 steps`); if (SHOTS && k < n - 2) await p.screenshot({ path: `${SHOTS}/${s}-${k}.jpg`, type: 'jpeg', quality: 70 }); }
      await q.setContent((await p.evaluate(() => window.AwsajExitFix.paper())).replace('</h1>', ` <small>${s}</small></h1>`)); await q.waitForFunction(() => document.documentElement.dataset.fit);
      ok(+(await q.evaluate(() => document.documentElement.dataset.fit)) > 12, `${s}: printed pictures too small`);
      const wide = await q.evaluate(() => [...document.querySelectorAll('.r > *, .p')].filter(e => e.scrollWidth > e.clientWidth + 2).map(e => e.textContent.trim().slice(0, 40))); ok(!wide.length, `${s}: printed too wide: ${wide.join(' | ')}`);
      for (const format of ['Letter', 'A4']) { const pdf = await q.pdf({ format, landscape: true, printBackground: true, margin: { top: '9mm', bottom: '9mm', left: '9mm', right: '9mm' } }); ok(pages(pdf) === 1, `${s}: ${pages(pdf)} ${format} pages`); if (SHOTS && format === 'A4') fs.writeFileSync(`${SHOTS}/${s}.pdf`, pdf); }
    } catch (e) { ok(false, `${s}: ${e.message.split('\n')[0]}`); } } await c.close(); }));
  ok(!errs.length, 'page errors: ' + [...new Set(errs)].join(' | '));
  // a few for real
  i = 0; await Promise.all([0, 1, 2].map(async () => { const p = await b.newPage(size); while (i < REAL.length) { const s = REAL[i++]; try { await open(p, s); await p.click('.fe-t.tm button'); const f = await p.evaluate(FIT); ok(!f.length && await p.locator('#tmPage .tm-s > div').count() === 3, `${s}, opened for real: ${f.join(' | ')}`); } catch (e) { ok(false, `${s}, opened for real: ${e.message.split('\n')[0]}`); } } await p.close(); }));
  if (!SOME && PN === 1) {
    const p = await b.newPage(size), at = () => p.evaluate(() => [...document.querySelectorAll('#stage section')].findIndex(x => x.classList.contains('on')));
    await open(p, 'g2-subtract-two-numbers-across-a-10'); await p.click('.fe-t.tm button'); const a = await at();
    await p.keyboard.press('ArrowDown'); ok(await p.evaluate(() => /54/.test(document.querySelector('#tmPage .tm-mean > b').textContent)), 'arrow down: the next wrong answer');
    await p.keyboard.press('ArrowRight'); await p.keyboard.press('PageDown'); await p.waitForTimeout(400); ok(await at() === a, 'the slide behind does not move');
    await p.keyboard.press('Escape'); ok(await p.evaluate(() => !window.AwsajExitFix.isOpen() && window.AwsajEndLesson.isOpen()), 'Escape closes this page, the Finish card stays');
    if (NONE) { await open(p, NONE); await p.waitForTimeout(900); ok(!(await p.locator('.fe-t.tm:not([hidden])').count()), `a lesson with no page has no corrections tile (${NONE})`); }
  }
  await b.close(); console.log(`exit_corrections_test: ${S.length} lessons, ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
