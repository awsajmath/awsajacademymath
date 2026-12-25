// The Guide's short view (Tim, 25 Dec; lessons/player/guide3.js "Must say | Full guide"). Checks, on a lesson from every grade:
//   - a new teacher starts on Must say: Say, Ask, Look for and one common mistake; about 60 words at most, no scrolling
//   - Best tools, Materials and Teach it are out of sight there, and all back in Full guide (nothing taken out)
//   - the choice is remembered after a reload; the Support tab's count is the same in both views
//   - with the steps open, the short view follows the step on screen
//   node lessons/_kit/handoff/team/tests/must_say_test.js [PORT]   (a server on the repo root; 8841)
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), PORT = process.argv[2] || 8841;
const CASES = [['pk-compare-mass', 9], ['k-part-whole-model', 8], ['g1-find-a-half', 8], ['g2-tell-the-time-to-the-minute', 8], ['g3-perimeter-of-a-rectangle', 8], ['g4-subtract-fractions', 9], ['g5-decimal-and-fraction-equivalents', 9]];
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL', m); } };
const ST = () => { const vis = e => !!e && e.getBoundingClientRect().height > 0, q = s => document.querySelector(s), g = q('#guideBody'), m = q('#guide .g3must');
  return { view: window.AwsajGuide3.view(), must: vis(m), words: m ? +m.dataset.words : 0, say: vis(q('.g3m-say')), ask: vis(q('.g3m-ask')), look: vis(q('.g3m-ok')), scroll: g.scrollHeight - g.clientHeight,
    best: vis(q('#guide .gbest-top')), teach: vis(q('#guide .g3teach')), mats: vis(q('#guide .g3matw')) || !q('#guide .g3matw'), matsSeen: vis(q('#guide .g3matw')), hasBest: !!q('#guide .gbest-top'),
    on: (q('#guide .g3view [aria-pressed=true]') || {}).textContent, sup: (q('.ap-tab[data-id="support"] .tbadge') || {}).textContent, label: (q('#guide .g3must .g3stepl') || {}).textContent || '', sayT: (q('.g3m-say p') || {}).textContent }; };
(async () => {
  const b = await chromium.launch(); let i = 0;
  await Promise.all([0, 1, 2].map(async () => { while (i < CASES.length) {
    const [slug, slide] = CASES[i++], c = await b.newContext({ viewport: { width: 1366, height: 768 } }), p = await c.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message));
    const load = async () => { await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=aplus&bar=simple#slide=${slide}`);
      await p.waitForFunction(() => window.AwsajGuide3 && AwsajGuide3.handReady() && document.querySelector('#guide .g3must'), null, { timeout: 20000 }); await p.waitForTimeout(1200); };
    try {
      await load(); const a = await p.evaluate(ST);
      ok(a.view === 'must' && a.must && a.on === 'Must say', `${slug}: starts on Must say`); ok(a.say && a.ask, `${slug}: Say and Ask show`);
      ok(a.words > 0 && a.words <= 60, `${slug}: ${a.words} words`); ok(a.scroll <= 1, `${slug}: scrolls ${a.scroll}px`);
      ok(!a.best && !a.teach && !a.matsSeen, `${slug}: the rest waits in Full guide`);
      if (await p.evaluate(() => !!(window.AwsajSteps && AwsajSteps.current && AwsajSteps.current()))) {
        await p.evaluate(() => AwsajSteps.open(AwsajSteps.current())); await p.waitForTimeout(1500); const s1 = await p.evaluate(ST);
        await p.evaluate(() => AwsajSteps.next()); await p.waitForTimeout(900); const s2 = await p.evaluate(ST);
        ok(/step 1 of/i.test(s1.label) && /step 2 of/i.test(s2.label), `${slug}: follows the steps ("${s1.label}" then "${s2.label}")`);
        await p.evaluate(() => AwsajSteps.close()); await p.waitForTimeout(700); ok((await p.evaluate(ST)).sayT === a.sayT, `${slug}: the slide's lines are back`);
      }
      await p.click('#guide .g3view [data-view=full]'); await p.waitForTimeout(500); const f = await p.evaluate(ST);
      ok(f.view === 'full' && !f.must && f.teach && f.mats && (f.best || !f.hasBest), `${slug}: Full guide shows everything`); ok(f.sup === a.sup, `${slug}: Support count ${a.sup} / ${f.sup}`);
      await load(); ok((await p.evaluate(ST)).view === 'full', `${slug}: Full guide remembered`);
      await p.click('#guide .g3view [data-view=must]'); await p.waitForTimeout(400); const m = await p.evaluate(ST); ok(m.must && !m.teach, `${slug}: back to Must say`);
      ok(!errs.length, `${slug}: page errors ${errs[0]}`);
    } catch (e) { ok(false, `${slug}: ${e.message.split('\n')[0]}`); }
    await c.close(); } }));
  await b.close(); console.log(`must_say_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
