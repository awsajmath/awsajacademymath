/* Show answer fills the answer row of a sum in columns (24 Dec): one digit of the total in each drawn box, in red, and a second
   press takes them away. An empty box in front of the total stays empty ("36 + 27" in H T O).
     python3 -m http.server PORT (repo root)   then   node lessons/_kit/handoff/team/tests/show_answer_columns_test.js PORT */
'use strict';
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), PORT = +(process.argv[2] || 8773);
// lesson: [first words or numbers of the picture, the total]
const WANT = {
  'g4-add-whole-numbers-with-more-than-four-digits': [['4 3 2 1 5 + 2 5 4 3 2', '68647'], ['3 6 7 4 8 + 2 5 1 6 7', '61915']],
  'g1-count-money-notes-and-coins-us-dollars-cents': [['3 6 2 7 +', '63']],
  'g3-subtract-two-4-digit-numbers-more-than-one-exchange': [['5 0 0 1 7 4 \u2212', '326']],
  'g4-subtract-decimals-with-different-numbers-of-decimal-places': [['1 0 0 0 5 5 5 \u2212', '445']],
};
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL', m); } };
(async () => {
  const b = await chromium.launch();
  for (const s in WANT) {
    const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
    const w = p.waitForResponse(/show_answers\.json/, { timeout: 30000 }).catch(() => 0);
    await p.goto(`http://127.0.0.1:${PORT}/lessons/${s}/?layout=aplus&bar=simple`); await w;
    await p.waitForFunction(() => window.AwsajPlayer && AwsajPlayer.slides && AwsajPlayer.nav && window.AwsajMagic, null, { timeout: 30000 });
    for (const [words, total] of WANT[s]) {
      const r = await p.evaluate(async words => {
        const has = x => x.querySelector('.answer') && [...x.querySelectorAll('svg')].some(v => [...v.querySelectorAll('text')].map(t => t.textContent.trim()).join(' ').replace(/ \. /g, ' ').includes(words));
        const i = [...AwsajPlayer.slides].findIndex(has); if (i < 0) return null; const x = AwsajPlayer.slides[i];
        AwsajPlayer.nav.go(i); await new Promise(r => setTimeout(r, 60)); AwsajMagic.ans.toggle();
        const on = [...x.querySelectorAll('svg .mg-a, svg [data-mg="txt"]')].map(e => e.textContent).join(''), n = x.querySelectorAll('rect[data-mg-rev]').length; AwsajMagic.ans.toggle();
        return { on, n, off: x.querySelectorAll('[data-mg-rev]').length };
      }, words);
      ok(r, `${s}: no picture "${words}"`); if (!r) continue;
      ok(r.on === total && r.n === total.length, `${s} "${words}": ${r.on} in ${r.n} boxes, wanted ${total}`); ok(!r.off, `${s} "${words}": hidden again`);
    }
    await p.close();
  }
  await b.close(); console.log(`show_answer_columns_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
