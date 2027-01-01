// ELL box in the Support tab (Tim, 22 Dec; guide3.js echoLine): on every problem the box shows the Class echo with its answers
// filled in (Tim, 22 Dec), never the raw script, before and after Show answer.
//   node lessons/_kit/handoff/team/tests/ell_box_test.js PORT [slug ...]     (python3 -m http.server PORT from the repo root)
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const [PORT = 8977, ...A] = process.argv.slice(2);
const SLUGS = A.length ? A : ['pk-1-less', 'k-compare-groups-by-matching', 'g1-the-5-and-10-times-tables', 'g2-add-10s-across-a-100', 'g3-convert-to-the-24-hour-clock', 'g4-round-to-the-nearest-whole-number', 'g5-volume-of-a-cuboid', 'g5-formulae'];
let pass = 0, fail = 0, tips = 0, echoes = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL', m); } };
async function one(b, slug) {
  const p = await b.newPage({ viewport: { width: 1500, height: 900 }, serviceWorkers: 'block' });
  p.on('pageerror', e => ok(false, `${slug} page error ${e.message}`));
  await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=aplus&bar=simple`);
  await p.waitForFunction(() => window.AwsajPlayer && AwsajPlayer.answer && window.AwsajGuide3 && window.AwsajStems && AwsajStems.ansShown);
  await p.waitForTimeout(700); await p.click('.ap-tab[data-id="support"]');
  const n = await p.evaluate(() => AwsajPlayer.slides.length);
  const box = () => p.evaluate(() => { const e = document.querySelector('#apSupport .g3sec-ell'), c = e && e.querySelector('.g3echo');
    return e && { text: e.innerText, echo: !!c, blanks: e.querySelectorAll('.st-blank').length, ans: e.querySelectorAll('.st-ans').length, has: AwsajPlayer.answer.has(),
      // the note's own line stays in the box, hidden: with no script it is a teacher tip and has no Class echo; a script marks its answers [ ]
      script: /(?:Students say|Frame):\s*[“"]/.test(e.textContent), marks: /(?:Students say|Frame):\s*[“"][^”"]*\[/.test(e.textContent) }; });
  for (let i = 0; i < n; i++) {
    await p.evaluate(i => AwsajPlayer.show(i), i); await p.waitForTimeout(90);
    const a = await box(); if (!a) continue;
    if (!a.script) { tips++; ok(!a.echo && a.text.replace(/ELL ACCESS/i, '').trim().length > 8, `${slug} slide ${i + 1}: a teacher tip: ${JSON.stringify(a)}`); continue; }
    echoes++; ok(a.echo && !a.blanks && (a.ans > 0 || !a.marks) && !/[[\]*|]/.test(a.text), `${slug} slide ${i + 1} before Show answer: ${JSON.stringify(a)}`);
    if (!a.has) continue;
    await p.click('button.ans:visible'); await p.waitForTimeout(200); const s = await box();
    ok(s && s.ans === a.ans && !s.blanks && !/[[\]*|]/.test(s.text), `${slug} slide ${i + 1} after Show answer: ${JSON.stringify(s)}`);
    await p.click('button.ans:visible'); await p.waitForTimeout(200); const h = await box();
    ok(h && h.ans === a.ans && !h.blanks, `${slug} slide ${i + 1} answer hidden again: ${JSON.stringify(h)}`);
  }
  await p.close();
}
(async () => { const b = await chromium.launch(); const q = SLUGS.slice();
  await Promise.all([0, 1, 2].map(async () => { while (q.length) await one(b, q.shift()); }));
  await b.close(); ok(echoes > tips, `most boxes have a Class echo (${echoes}, tips ${tips})`); console.log(`ell_box: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0); })();
