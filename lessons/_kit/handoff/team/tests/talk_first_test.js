/* Talk first (Tim, 25 Dec): We Do 1 of every lesson asks "Who is right? Why?" about two students' answers (lessons/_kit/talk_first.py).
   In every page: one question, on the first We Do slide, two different names and answers, one of them right, and the same
   words on the printed sheet. In the browser (one lesson in N): the words fit the slide, the box covers nothing of the problem (with the "I can" line on, as teachers have it: ?stems=auto), and Show answer
   rings only the right student.
     python3 -m http.server PORT (repo root)   then   node lessons/_kit/handoff/team/tests/talk_first_test.js PORT [every=N] */
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), fs = require('fs'), path = require('path');
const A = process.argv.slice(2), PORT = +(A.find(a => /^\d+$/.test(a)) || 8773), every = +((A.find(a => a.startsWith('every=')) || '').split('=')[1] || 40);
const LES = path.join(__dirname, '../../../..'), slugs = fs.readdirSync(LES).filter(s => /^(pk|k|g[1-5])-/.test(s) && !/-mixed-review-\d+$/.test(s) && fs.existsSync(path.join(LES, s, 'index.html')));      // a mixed review day (28 Dec) repeats problems of earlier lessons and was made without a Talk first
let passes = 0, fails = 0; const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
for (const s of slugs) {
  const h = fs.readFileSync(path.join(LES, s, 'index.html'), 'utf8'), n = h.split('<div class="talkf">').length - 1;
  ok(n === 1, `${s}: ${n} Talk first questions`); if (n !== 1) continue;
  const at = h.indexOf('<div class="talkf">'), cards = [...h.slice(at, h.indexOf('</section>', at)).matchAll(/<div class="tfc( ok)?"><i>([^<]+)<\/i><p[^>]*>(.*?)<\/p>/g)];
  ok(cards.length === 2 && cards.filter(c => c[1]).length === 1 && cards[0][2] !== cards[1][2] && cards[0][3] !== cards[1][3], `${s}: not two students, one right`);
  const sheet = path.join(LES, s, 'sheet.html'); if (fs.existsSync(sheet) && fs.readFileSync(sheet, 'utf8').includes('data-q="wedo-0"')) { const p = fs.readFileSync(sheet, 'utf8'); ok(p.includes('Talk first. Who is right? Why?') && cards.every(c => p.includes(c[2])), `${s}: the printed sheet has no Talk first question, or other names`); }
}
(async () => {
  const b = await chromium.launch(), L = slugs.filter((x, i) => i % every === 0); let n = 0;
  await Promise.all([0, 1].map(async () => {
    const cx = await b.newContext({ viewport: { width: 1440, height: 900 }, serviceWorkers: 'block' });
    for (let s; (s = L[n++]);) {
      const p = await cx.newPage();
      try {
        await p.goto(`http://127.0.0.1:${PORT}/lessons/${s}/?layout=aplus&bar=simple&stems=auto`, { timeout: 60000 });
        await p.waitForFunction(() => window.AwsajPlayer && AwsajPlayer.slides && AwsajPlayer.nav && window.AwsajMagic, null, { timeout: 20000 });
        const r = await p.evaluate(async () => {
          const S = [...AwsajPlayer.slides], i = S.findIndex(x => x.querySelector('.talkf')), wait = ms => new Promise(f => setTimeout(f, ms)); if (i < 0) return { i };
          AwsajPlayer.nav.go(i); await wait(900); const x = S[i], sr = x.getBoundingClientRect(), T = x.querySelector('.talkf'), I = T.shadowRoot || T, c = [...I.querySelectorAll('.tfc')], look = e => { const q = getComputedStyle(e); return q.borderColor + q.boxShadow + q.outline; };
          const out = [T, ...I.querySelectorAll('.tfc, .tfs')].filter(e => { const q = e.getBoundingClientRect(); return !q.height || q.bottom > sr.bottom + 1 || q.right > sr.right + 1 || e.scrollWidth > e.clientWidth + 1; }).length, was = c.map(look);
          const top = T.getBoundingClientRect().top, low = [...x.querySelectorAll('.fillin svg, .fillin table, .fillin .prompt, .fillin .jbox, .fillin p, .fillin .choice')].map(e => e.getBoundingClientRect()).filter(q => q.width > 4 && q.height > 4).filter(q => q.bottom > top + 3).length;
          AwsajMagic.ans.toggle(); await wait(900); const now = c.map(look); return { i, words: T.textContent, first: S.findIndex(y => /we do/i.test(y.dataset.sec || '')), out, low, rung: c.map((e, j) => was[j] !== now[j]), good: c.map(e => e.classList.contains('ok')) };
        });
        ok(r.i >= 0, `${s}: no Talk first slide`); if (r.i >= 0) { ok(r.first < 0 || r.i === r.first, `${s}: Talk first is on slide ${r.i + 1}, not the first We Do`); ok(!r.words, `${s}: Steps and the tools read the Talk first words as the problem`); ok(!r.out, `${s}: ${r.out} parts do not fit the slide`); ok(!r.low, `${s}: the Talk first box covers ${r.low} parts of the problem`); ok(String(r.rung) === String(r.good), `${s}: Show answer rings ${r.rung}, right is ${r.good}`); }
      } catch (e) { ok(false, `${s}: ${String(e).slice(0, 120)}`); }
      await p.close();
    }
  }));
  await b.close(); console.log(`talk_first_test: ${slugs.length} lessons read, ${L.length} opened, ${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})();
