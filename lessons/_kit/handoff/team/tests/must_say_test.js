// The Guide's short view (Tim, 25 Dec; lessons/player/guide3.js "Must say | Full guide"). Checks, on a lesson from every grade:
//   - a new teacher starts on Must say: Say, Ask, Look for and one common mistake; about 60 words at most, no scrolling
//   - on top: Show me, Class echo and Best tools (26 Dec); each does what the real button does; the tools are equal buttons, none
//     alone in its row; Show me is not also on the slide while the Guide shows it, and is back behind the + on another tab
//   - the Class echo words always show, with the answer, right after Look for (26 Dec)
//   - Teach it is out of sight there, and back in Full guide (nothing taken out)
//   - Materials is in the Support tab only, right above Concrete/visual (Tim, 27 Dec)
//   - the choice is remembered after a reload; the Support tab's count is the same in both views
//   - with the steps open, the short view follows the step on screen
//   node lessons/_kit/handoff/team/tests/must_say_test.js [PORT]   (a server on the repo root; 8841)
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), PORT = process.argv[2] || 8841;
const CASES = [['pk-compare-mass', 9], ['k-part-whole-model', 8], ['g1-find-a-half', 8], ['g2-tell-the-time-to-the-minute', 8], ['g3-perimeter-of-a-rectangle', 8], ['g4-subtract-fractions', 9], ['g5-decimal-and-fraction-equivalents', 9]];
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL', m); } };
const ST = () => { const vis = e => !!e && e.getBoundingClientRect().height > 0, q = s => document.querySelector(s), g = q('#guideBody'), m = q('#guide .g3must');
  return { view: window.AwsajGuide3.view(), must: vis(m), words: m ? +m.dataset.words : 0, say: vis(q('.g3m-say')), ask: vis(q('.g3m-ask')), look: vis(q('.g3m-ok')), scroll: g.scrollHeight - g.clientHeight,
    best: vis(q('#guide .gbest-top')), teach: vis(q('#guide .g3teach')), mats: document.querySelectorAll('#guide .g3mat, #guide .g3mmat').length, supMat: document.querySelectorAll('#apSupport .g3mat').length, matOver: !q('#apSupport .g3mat') || !q('#apSupport .g3sec-cv') || q('#apSupport .g3mat').nextElementSibling === q('#apSupport .g3sec-cv'), hasBest: !!q('#guide .gbest-top'),
    on: (q('#guide .g3view [aria-pressed=true]') || {}).textContent, sup: (q('.ap-tab[data-id="support"] .tbadge') || {}).textContent, label: (q('#guide .g3must .g3stepl') || {}).textContent || '', sayT: (q('.g3m-say p') || {}).textContent }; };
const TOP = () => { const v = e => !!e && e.getBoundingClientRect().height > 0, q = s => document.querySelector(s), B = [...document.querySelectorAll('#guide .g3mtb')], R = B.map(e => e.getBoundingClientRect()), rows = {};
  R.forEach(r => (rows[Math.round(r.top)] = rows[Math.round(r.top)] || []).push(r.width));
  const real = q('#guide .gbest-top .gbecho'), st = document.querySelector(`.pm[data-q="${AwsajSteps.current()}"] > .pm-g > .pm-steps`);
  return { order: [...document.querySelectorAll('#guide .g3must .g3l')].filter(v).map(e => /g3m-(\w+)/.exec(e.className)[1]).join(), words: !!q('#guide .g3m-echo p'), blanks: document.querySelectorAll('#guide .g3m-echo .st-blank').length, show: v(q('#guide .g3show')), echo: v(q('#guide .g3echob')), echoOn: q('#guide .g3echob').getAttribute('aria-pressed') + ' ' + real.getAttribute('aria-pressed'), tools: B.length, real: document.querySelectorAll('#guide .gbest-top .gbb:not(.gbecho):not(.planned)').length,
    alone: B.length > 1 ? Object.values(rows).filter(r => r.length === 1).length : 0, wide: Math.max(...Object.values(rows).map(r => Math.max(...r) - Math.min(...r))),
    slide: !!st && getComputedStyle(st).display !== 'none', open: document.querySelectorAll('.ap-tab[data-id^="tool"], #apdeck .tk, #apdeck [data-tool]').length }; };
(async () => {
  const b = await chromium.launch(); let i = 0, mats = 0;
  await Promise.all([0, 1, 2].map(async () => { while (i < CASES.length) {
    const [slug, slide] = CASES[i++], c = await b.newContext({ viewport: { width: 1366, height: 768 } }), p = await c.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message));
    const load = async () => { await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=aplus&bar=simple#slide=${slide}`);
      await p.waitForFunction(() => window.AwsajGuide3 && AwsajGuide3.handReady() && document.querySelector('#guide .g3must'), null, { timeout: 20000 }); await p.waitForTimeout(1200); };
    try {
      await load(); const a = await p.evaluate(ST);
      ok(a.view === 'must' && a.must && a.on === 'Must say', `${slug}: starts on Must say`); ok(a.say && a.ask, `${slug}: Say and Ask show`);
      ok(a.words > 0 && a.words <= 60, `${slug}: ${a.words} words`); ok(a.scroll <= 1, `${slug}: scrolls ${a.scroll}px`);
      ok(!a.best && !a.teach, `${slug}: the rest waits in Full guide`);
      const T = await p.evaluate(TOP); ok(T.show && T.echo && T.tools > 0 && T.tools === T.real, `${slug}: Show me, Class echo and ${T.real} best tools on top (${T.tools})`);
      ok(/ok,echo(,no)?$/.test(T.order) && T.words && T.blanks === 0, `${slug}: Class echo words after Look for, no blanks (${T.order})`); ok(T.alone === 0 && T.wide <= 2, `${slug}: equal tool buttons, none alone`); ok(!T.slide, `${slug}: Show me is not on the slide too`);
      await p.click('#guide .g3echob'); await p.waitForTimeout(300); ok((await p.evaluate(TOP)).echoOn === 'true true', `${slug}: Class echo turns on`); await p.click('#guide .g3echob'); await p.waitForTimeout(300);
      await p.click('#guide .g3show'); await p.waitForTimeout(1500); ok(await p.evaluate(() => AwsajSteps.state().open), `${slug}: Show me opens the steps`);
      await p.click('#guide .g3show'); await p.waitForTimeout(500); ok(!(await p.evaluate(() => AwsajSteps.state().open)), `${slug}: Show me closes them`);
      await p.click('#guide .g3mtb'); await p.waitForTimeout(1200); await p.waitForFunction(TOPS => (0, eval)(TOPS)().slide, `(${TOP})`, { timeout: 8000 }).catch(() => { }); const t2 = await p.evaluate(TOP); ok(t2.open > 0, `${slug}: the first tool opens`); ok(t2.slide, `${slug}: Show me is behind the + on the Tools tab`);
      await p.click('.ap-tab[data-id="guide"]'); await p.waitForTimeout(700); ok(!(await p.evaluate(TOP)).slide, `${slug}: back on the Guide tab, Show me is in the Guide only`);
      if (await p.evaluate(() => !!(window.AwsajSteps && AwsajSteps.current && AwsajSteps.current()))) {
        await p.evaluate(() => AwsajSteps.open(AwsajSteps.current())); await p.waitForTimeout(1500); const s1 = await p.evaluate(ST);
        await p.evaluate(() => AwsajSteps.next()); await p.waitForTimeout(900); const s2 = await p.evaluate(ST);
        ok(/step 1 of/i.test(s1.label) && /step 2 of/i.test(s2.label), `${slug}: follows the steps ("${s1.label}" then "${s2.label}")`);
        await p.evaluate(() => AwsajSteps.close()); await p.waitForTimeout(700); ok((await p.evaluate(ST)).sayT === a.sayT, `${slug}: the slide's lines are back`);
      }
      await p.click('#guide .g3view [data-view=full]'); await p.waitForTimeout(500); const f = await p.evaluate(ST);
      ok(f.view === 'full' && !f.must && f.teach && (f.best || !f.hasBest), `${slug}: Full guide shows everything`); ok(f.sup === a.sup, `${slug}: Support count ${a.sup} / ${f.sup}`);
      ok(!a.mats && !f.mats && f.supMat <= 1 && f.matOver, `${slug}: Materials only in Support, right above Concrete/visual`); mats += f.supMat;
      await load(); ok((await p.evaluate(ST)).view === 'full', `${slug}: Full guide remembered`);
      await p.click('#guide .g3view [data-view=must]'); await p.waitForTimeout(400); const m = await p.evaluate(ST); ok(m.must && !m.teach, `${slug}: back to Must say`);
      ok(!errs.length, `${slug}: page errors ${errs[0]}`);
    } catch (e) { ok(false, `${slug}: ${e.message.split('\n')[0]}`); }
    await c.close(); } }));
  ok(mats > 3, `Materials shows in Support (${mats} lessons)`);
  await b.close(); console.log(`must_say_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
