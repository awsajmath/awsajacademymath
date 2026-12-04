// The teacher screen, layout A "Coach panel" (Tim, 4 Dec; lessons/player/coach.js): top bar Back, title, Print; the part
// bar row under it; slide left, Guide panel right (resizable: drag its edge, the slide refits; folds to a rail); the
// 7-button toolbar folds to a handle; no Contents / breadcrumb / toolbar counter; the pacing timer (part and lesson, Plan
// per grade, fold); states remembered. With --shots DIR it saves the screenshots (1366x768 and 1920x1080, PK4 and G3).
//   node lessons/_kit/handoff/team/tests/simplify_coach_test.js PORT [--shots DIR]
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const argv = process.argv.slice(2), si = argv.indexOf('--shots'), SHOTS = si >= 0 ? argv.splice(si, 2)[1] : '';
const PORT = +(argv[0] || 8977);
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const L = [['pk4', 'pk-compare-mass', 9], ['g3', 'g3-add-and-subtract-1s-10s-100s-and-1000s', 11]];
const box = (p, s) => p.evaluate(s => { const e = document.querySelector(s); if (!e || !e.getClientRects().length || getComputedStyle(e).display === 'none' || getComputedStyle(e).visibility === 'hidden') return null; const r = e.getBoundingClientRect(); return { l: r.left, t: r.top, r: r.right, b: r.bottom, w: r.width, h: r.height }; }, s);

(async () => {
  const b = await chromium.launch();
  for (const [g, slug, n] of L) for (const vp of [[1366, 768], [1920, 1080]]) {
    const tag = `${g} ${vp[0]}`;
    const ctx = await b.newContext({ viewport: { width: vp[0], height: vp[1] } }); const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    const sample = { format: 'awsaj-parts/1', lesson: slug, parts: [{ key: 'homework', name: 'Homework', slides: 3, levels: { core: `lessons/papers/${slug}/homework-core.json` } }, { key: 'assessment', name: 'Assessment', today: true, slides: 5, levels: { core: `lessons/papers/${slug}/assessment-core.json` } }] };
    await p.route('**/lessons/papers/*/parts.json', r => r.fulfill({ contentType: 'application/json', body: JSON.stringify(sample) }));
    const url = `http://localhost:${PORT}/lessons/${slug}/index.html?layout=aplus&bar=simple&stems=1#slide=${n}`;
    await p.goto(url); await p.waitForFunction(() => window.AwsajCoach && window.AwsajCoach.ready, null, { timeout: 20000 }); await p.waitForTimeout(1500);
    const shot = async name => { if (SHOTS) await p.screenshot({ path: `${SHOTS}/10-coach-${g}-${vp[0]}-${name}.png` }); };
    await shot('open');
    // the frame
    const hdr = await p.evaluate(() => [...document.querySelectorAll('#aphdr button')].filter(x => x.offsetParent && getComputedStyle(x).display !== 'none').map(x => x.id));
    ok(hdr.join() === 'apBack,apHdrPrint', `${tag}: top bar Back, title, Print (${hdr})`);
    const H = await box(p, '#aphdr'), R = await box(p, '#coachRow'), PB = await box(p, '#coachRow #partbar'), D = await box(p, '#apdeck'), S = await box(p, '#stage'), B = await box(p, '#sbar');
    ok(H && H.h <= 66 && R && Math.abs(R.t - H.b) < 2 && PB, `${tag}: the part bar row under the top bar`);
    ok(D && D.t >= R.b - 1 && D.r >= vp[0] - 1, `${tag}: the Guide panel on the right, under the row`);
    ok(S && S.t >= R.b - 1 && S.r <= D.l + 1 && S.b <= B.t + 1, `${tag}: the slide left, between the row and the toolbar`);
    ok(S.w >= (vp[0] - D.w) * 0.85, `${tag}: the slide is large (${Math.round(S.w)} of ${Math.round(vp[0] - D.w)})`);
    ok(!(await box(p, '#sbCount')) && !(await box(p, '#navToc')) && !(await p.evaluate(() => [...document.querySelectorAll('#apTabs .ap-tab')].some(t => /Contents/.test(t.textContent) && t.offsetParent))), `${tag}: no counter, no Contents`);
    ok((await p.$$eval('#sbar .sb-in > .sb-b', x => x.length)) === 7, `${tag}: 7 buttons`);
    // resize: drag the edge, the slide refits
    const e0 = await box(p, '#apEdge');
    if (e0) {
      await p.mouse.move(e0.l + e0.w / 2, e0.t + e0.h / 2); await p.mouse.down(); await p.mouse.move(e0.l - 120, e0.t + e0.h / 2, { steps: 8 }); await p.mouse.up(); await p.waitForTimeout(600);
      const D2 = await box(p, '#apdeck'), S2 = await box(p, '#stage');
      ok(D2.w > D.w + 60, `${tag}: drag the edge -> the panel is wider (${Math.round(D.w)} -> ${Math.round(D2.w)})`);
      ok(S2.r <= D2.l + 1 && S2.w < S.w, `${tag}: the slide refits beside it`);
      await shot('wider');
    } else ok(false, `${tag}: the panel edge is there`);
    // fold the Guide panel to a rail, one tap back
    await p.click('#apCollapse'); await p.waitForTimeout(500);
    const D3 = await box(p, '#apdeck'), S3 = await box(p, '#stage');
    ok(D3.w < 100 && S3.w > S.w, `${tag}: Guide folds to a rail (${Math.round(D3.w)}), the slide grows`);
    // fold the toolbar to a handle
    await p.click('#coachBarF'); await p.waitForTimeout(500);
    const hb = await box(p, '#coachBarH'), sb = await box(p, '#sbar'), S4 = await box(p, '#stage');
    ok(hb && !sb && S4.h >= S3.h - 1, `${tag}: the toolbar folds to a handle`);
    await shot('folded');
    // remembered over a reload
    await p.reload(); await p.waitForFunction(() => window.AwsajCoach && window.AwsajCoach.ready); await p.waitForTimeout(1500);
    ok(await box(p, '#coachBarH') && (await box(p, '#apdeck')).w < 100, `${tag}: both folds remembered`);
    await p.click('#coachBarH'); await p.waitForTimeout(400);
    ok(await box(p, '#sbar') && !(await box(p, '#coachBarH')), `${tag}: one tap brings the buttons back`);
    await p.click('#apCollapse').catch(() => {}); await p.waitForTimeout(500);
    if ((await box(p, '#apdeck')).w < 100) { const t = await p.$('#apTabs .ap-tab'); if (t) await t.click(); await p.waitForTimeout(500); }
    ok((await box(p, '#apdeck')).w > 200, `${tag}: one tap brings the Guide back`);
    // the timer: runs on a lesson part, Plan per grade, fold
    const t1 = await p.$eval('#coachTimer', e => e.textContent);
    ok(/timer/i.test(t1) && /of \d+ min/.test(t1) && /Lesson/.test(t1), `${tag}: timer shows the part and the lesson (${t1.replace(/\s+/g, ' ').slice(0, 80)})`);
    await p.waitForTimeout(2200);
    const c1 = await p.evaluate(() => window.AwsajCoach.clock().all);
    ok(c1 >= 1500, `${tag}: the clock runs (${c1} ms)`);
    await p.click('#coachTimer [data-ct=plan]'); await p.waitForTimeout(200);
    ok(await p.$$eval('#coachPlan .cp-r', x => x.length) === 5, `${tag}: Plan lists the 5 parts`);
    const tot0 = await p.$eval('#coachPlan .cp-tot b', e => parseInt(e.textContent));
    ok(g === 'pk4' ? tot0 < 40 : tot0 >= 40, `${tag}: grade default (${tot0} min)`);
    await p.click('#coachPlan .cp-r[data-p="We Do"] .cp-pm[data-d="1"]'); await p.click('#coachPlan .cp-r[data-p="Exit"] input[data-k=on]');
    const tot1 = await p.$eval('#coachPlan .cp-tot b', e => parseInt(e.textContent));
    const exitMin = await p.evaluate(() => window.AwsajCoach.plan().find(x => x.name === 'Exit').min);
    ok(tot1 === tot0 + 1 - exitMin, `${tag}: + a minute and Exit off (${tot0} -> ${tot1})`);
    await shot('plan');
    await p.click('#coachPlan [data-cp=done]');
    ok(new RegExp(`of ${tot1} min`).test(await p.$eval('#coachTimer', e => e.textContent)), `${tag}: the lesson total follows the plan`);
    await p.click('#coachTimer [data-ct=fold]'); await p.waitForTimeout(200);
    ok((await box(p, '#coachTimer')).h <= 50, `${tag}: the timer folds to one line`);
    await p.reload(); await p.waitForFunction(() => window.AwsajCoach && window.AwsajCoach.ready); await p.waitForTimeout(1200);
    ok((await box(p, '#coachTimer')).h <= 50 && (await p.evaluate(() => window.AwsajCoach.plan().find(x => x.name === 'Exit').on)) === false, `${tag}: timer fold and plan remembered`);
    await p.click('#coachTimer [data-ct=fold]'); await p.click('#coachTimer [data-ct=plan]'); await p.click('#coachPlan [data-cp=reset]'); await p.click('#coachPlan [data-cp=done]');
    // nothing cut off: the part bar and the toolbar inside the screen
    const pr = await p.evaluate(() => Math.max(...[...document.querySelectorAll('#partbar .pb-part, #partbar .pb-pill, #sbar .sb-b')].map(x => x.getBoundingClientRect().right)));
    ok(pr <= vp[0], `${tag}: nothing cut off (${Math.round(pr)})`);
    ok(!errs.length, `${tag}: no page errors (${errs.slice(0, 2).join(' | ')})`);
    await ctx.close();
    console.log(`${tag}: ${passes} pass, ${fails} fail so far`);
  }
  // classic layout: no coach frame
  const p = await b.newPage(); await p.goto(`http://localhost:${PORT}/lessons/pk-compare-mass/index.html?layout=classic&bar=simple`); await p.waitForTimeout(2500);
  ok(!(await p.evaluate(() => document.documentElement.classList.contains('coach'))), 'classic layout: no coach frame');
  await b.close();
  console.log(`simplify_coach: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
