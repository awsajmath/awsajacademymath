// The teacher screen, layout A "Coach panel" (Tim, 4 Dec; lessons/player/coach.js): top bar Back, title, Print; the part
// bar row under it; slide left, Guide panel right (resizable: drag its edge, the slide refits; folds to a rail); the
// 7-button toolbar folds to a handle; the top folds to a thin strip; no Contents / breadcrumb / toolbar counter; the pacing
// timer chip (top right; popover with lesson total, Pause, Plan per grade); states remembered. With --shots DIR it saves the screenshots (1366x768 and 1920x1080, PK4 and G3).
// The one-top-bar layout ("ly44", design 44a, Tim 19 Dec) keeps every one of these, in its new places (W3 Fixes, 20 Dec): the top
// bar is Back + title, VIEW (Slides | PDF | Both), TOOLS (Number Fluency, Resources, Print, How this works, More); the timer
// chip sits at the right end of the lesson-parts row; the toolbar is the bottom bar (Back, the count, Next, Clear, Show
// answer) with the pens on the left rail; the bottom bar folds to a "Buttons" handle.
//   node lessons/_kit/handoff/team/tests/simplify_coach_test.js PORT [--shots DIR]
require('./teacher_view.js');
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
    const ly = await p.evaluate(() => document.documentElement.classList.contains('ly44'));
    ok(ly, `${tag}: the one-top-bar layout (ly44)`);
    const hdr = await p.evaluate(() => [...document.querySelectorAll('#aphdr button')].filter(x => x.offsetParent && getComputedStyle(x).display !== 'none').map(x => x.id || x.dataset.lv || x.dataset.sw));
    if (!ly) ok(hdr.join() === 'apBack,coachChip,apHdrPrint', `${tag}: top bar Back, title, the timer chip, Print (${hdr})`);
    else {
      const T = await p.evaluate(() => ({ title: !![...document.querySelectorAll('#aphdr b')].find(b => b.offsetWidth && b.textContent.trim().length > 3 && !b.closest('button')), chip: !!document.querySelector('#coachRow #coachChip') }));
      ok(hdr.join() === 'apBack,lesson,nf,slides,pdf,both,apRes,apHdrPrint,apHl,lyHow,sbMoreBtn' && T.title && T.chip, `${tag}: top bar Back, title, VIEW, TOOLS with Print and the highlight button; the timer chip in the lesson-parts row (${hdr}; title ${T.title}, chip in the row ${T.chip})`);
    }
    const BAR = ly ? '#lyBot' : '#sbar';   // the toolbar: ly44's bottom bar (its #sbar is display: contents)
    const H = await box(p, '#aphdr'), R = await box(p, '#coachRow'), PB = await box(p, '#coachRow #partbar'), D = await box(p, '#apdeck'), S = await box(p, '#stage'), B = await box(p, BAR), RL = ly ? await box(p, '#apPen') : null;
    ok(H && H.h <= 66 && R && Math.abs(R.t - H.b) < 2 && PB, `${tag}: the part bar row under the top bar`);
    ok(D && D.t >= R.b - 1 && D.r >= vp[0] - 1, `${tag}: the Guide panel on the right, under the row`);
    ok(S && B && S.t >= R.b - 1 && S.r <= D.l + 1 && S.b <= B.t + 1 && (!RL || S.l >= RL.r - 1), `${tag}: the slide left${ly ? ' (right of the pen rail)' : ''}, between the row and the toolbar`);
    ok(S.w >= (vp[0] - D.w) * 0.85, `${tag}: the slide is large (${Math.round(S.w)} of ${Math.round(vp[0] - D.w)})`);
    const noToc = !(await box(p, '#navToc')) && !(await p.evaluate(() => [...document.querySelectorAll('#apTabs .ap-tab')].some(t => /Contents/.test(t.textContent) && t.offsetParent)));
    if (!ly) ok(!(await box(p, '#sbCount')) && noToc, `${tag}: no counter, no Contents`);
    else {   // ly44 (44a): the slide count is part of the bottom bar, between Back and Next; no counter anywhere else
      const C = await p.evaluate(() => { const c = document.querySelector('#sbCount'), bk = document.querySelector('#lyBot [data-sb=back]'), nx = document.querySelector('#lyBot [data-sb=next]'); if (!c || !bk || !nx) return null;
        const r = c.getBoundingClientRect(); return { inBar: !!c.closest('#lyBot'), between: r.left >= bk.getBoundingClientRect().right - 1 && r.right <= nx.getBoundingClientRect().left + 1, n: document.querySelectorAll('[id$=Count]:not(#sbCount)').length }; });
      ok(C && C.inBar && C.between && noToc, `${tag}: the count only between Back and Next in the bottom bar; no Contents (${JSON.stringify(C)})`);
    }
    if (!ly) ok((await p.$$eval('#sbar .sb-in > .sb-b', x => x.length)) === 9, `${tag}: 9 buttons (7 + Full screen + Magic color) and the Slides | PDF switch`);
    else {
      const N = await p.evaluate(() => ({ bar: [...document.querySelectorAll('#lyBot .sb-in > .sb-b')].filter(x => x.offsetWidth).map(x => x.dataset.sb), rail: [...document.querySelectorAll('#apPen > button')].filter(x => x.offsetWidth).map(x => x.dataset.rk || x.dataset.pa),
        view: [...document.querySelectorAll('#aphdr [data-lv]')].map(x => x.dataset.lv) }));
      ok(N.bar.join() === 'back,next,clear,answer' && N.rail.join() === 'point,pen,hl,color,board,zin,zout,focus,undo,redo,fs' && N.view.join() === 'slides,pdf,both',
        `${tag}: the buttons: bottom bar Back, Next, Clear, Show answer; rail Pointer, Pen, Highlight, Magic color, Board, zoom, Undo, Redo, Full screen; Slides | PDF | Both in the top bar (${N.bar} / ${N.rail} / ${N.view})`);
    }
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
    const hb = await box(p, '#coachBarH'), sb = await box(p, BAR), S4 = await box(p, '#stage');
    ok(hb && !sb && S4.h >= S3.h - 1, `${tag}: the toolbar folds to a handle`);
    if (ly) { const RL4 = await box(p, '#apPen'); ok(hb.b <= vp[1] && hb.l >= RL4.r - 1 && (await p.evaluate(() => document.getElementById('coachBarH').textContent.trim())) === 'Buttons', `${tag}: the handle reads Buttons, right of the pen rail`); }
    await shot('folded');
    // remembered over a reload
    await p.reload(); await p.waitForFunction(() => window.AwsajCoach && window.AwsajCoach.ready); await p.waitForTimeout(1500);
    ok(await box(p, '#coachBarH') && (await box(p, '#apdeck')).w < 100, `${tag}: both folds remembered`);
    await p.click('#coachBarH'); await p.waitForTimeout(400);
    ok(await box(p, BAR) && !(await box(p, '#coachBarH')), `${tag}: one tap brings the buttons back`);
    await p.click('#apCollapse').catch(() => {}); await p.waitForTimeout(500);
    if ((await box(p, '#apdeck')).w < 100) { const t = await p.$('#apTabs .ap-tab'); if (t) await t.click(); await p.waitForTimeout(500); }
    ok((await box(p, '#apdeck')).w > 200, `${tag}: one tap brings the Guide back`);
    // the timer chip: top right, left of Print; a tap opens the popover (lesson total, Pause, Plan)
    const ch = await box(p, '#coachChip'), pr0 = await box(p, '#apHdrPrint');
    if (!ly) ok(ch && Math.abs(ch.t - pr0.t) < 12 && ch.r <= pr0.l && ch.l > vp[0] / 2, `${tag}: the timer chip is top right, left of Print`);
    else { const R0 = await box(p, '#coachRow'), tr0 = await box(p, '#coachRow .pb-track'), tt0 = await box(p, '#coachTopT');   // 44a: at the right end of the lesson-parts row, before its fold button
      ok(ch && tr0 && tt0 && ch.t >= R0.t - 1 && ch.b <= R0.b + 1 && ch.l >= tr0.r - 1 && ch.r <= tt0.l + 1 && ch.l > vp[0] / 2, `${tag}: the timer chip is at the right end of the lesson-parts row, before its fold button`); }
    ok(/\d+:\d\d \/ \d+/.test(await p.$eval('#coachChip', e => e.textContent)), `${tag}: the chip reads "<part> m:ss / min" (${await p.$eval('#coachChip', e => e.textContent)})`);
    ok(!(await p.$('#coachTimer')), `${tag}: no timer block in the Guide panel`);
    await p.waitForTimeout(2200);
    const c1 = await p.evaluate(() => window.AwsajCoach.clock().all);
    ok(c1 >= 1500, `${tag}: the clock runs (${c1} ms)`);
    await p.click('#coachChip'); await p.waitForTimeout(200);
    const pt = await p.$eval('#coachPop', e => e.hidden ? '' : e.textContent);
    ok(/Lesson/.test(pt) && /of \d+ min/.test(pt) && /Pause/.test(pt) && /Plan/.test(pt), `${tag}: the popover: lesson total, Pause, Plan (${pt.slice(0, 60)})`);
    await p.click('#coachPop [data-ct=pause]'); ok(await p.evaluate(() => window.AwsajCoach.clock().paused), `${tag}: Pause`);
    await p.click('#coachPop [data-ct=pause]');
    await p.click('#coachPop [data-ct=plan]'); await p.waitForTimeout(200);
    ok(await p.$$eval('#coachPlan .cp-r', x => x.length) === 5, `${tag}: Plan lists the 5 parts`);
    const tot0 = await p.$eval('#coachPlan .cp-tot b', e => parseInt(e.textContent));

    ok(await p.evaluate(() => { const m = window.AwsajParts.minutes(); return window.AwsajCoach.plan().every(q => q.min === m[q.name]); }) && tot0 > 10, `${tag}: the clock has the minutes of the bar (${tot0} min)`);
    await p.click('#coachPlan .cp-r[data-p="We Do"] .cp-pm[data-d="1"]'); await p.click('#coachPlan .cp-r[data-p="Exit"] input[data-k=on]');
    const tot1 = await p.$eval('#coachPlan .cp-tot b', e => parseInt(e.textContent));
    const exitMin = await p.evaluate(() => window.AwsajCoach.plan().find(x => x.name === 'Exit').min);
    ok(tot1 === tot0 + 1 - exitMin, `${tag}: + a minute and Exit off (${tot0} -> ${tot1})`);
    await shot('plan');
    await p.click('#coachPlan [data-cp=done]');
    await p.click('#coachChip'); await p.waitForTimeout(200);
    ok(new RegExp(`of ${tot1} min`).test(await p.$eval('#coachPop', e => e.textContent)), `${tag}: the lesson total follows the plan`);
    await p.keyboard.press('Escape'); await p.waitForTimeout(100);
    ok(await p.$eval('#coachPop', e => e.hidden), `${tag}: Esc closes the popover`);
    // the thin top: Back, the part track and the chip in one strip; one tap expands; remembered
    await p.click('#coachTopT'); await p.waitForTimeout(500);
    const R5 = await box(p, '#coachRow'), S5 = await box(p, '#stage'), chT = await box(p, '#coachChip'), bk = await box(p, '#coachBack'), tr = await box(p, '#coachRow .pb-track');
    ok(!(await box(p, '#aphdr')) && R5.t <= 1 && R5.h <= 48, `${tag}: thin strip (${Math.round(R5.h)} px)`);
    ok(bk && tr && chT && chT.t >= R5.t && chT.b <= R5.b + 1 && !(await box(p, '#coachRow .pb-pills')), `${tag}: Back, the track and the chip stay in the strip`);
    await shot('thin');
    await p.reload(); await p.waitForFunction(() => window.AwsajCoach && window.AwsajCoach.ready); await p.waitForTimeout(1200);
    ok(!(await box(p, '#aphdr')) && (await p.evaluate(() => window.AwsajCoach.plan().find(x => x.name === 'Exit').on)) === false, `${tag}: thin top and plan remembered`);
    await p.click('#coachTopT'); await p.waitForTimeout(500);
    ok(await box(p, '#aphdr') && (await box(p, '#coachRow')).t >= 60, `${tag}: one tap expands the top`);
    await p.click('#coachChip'); await p.click('#coachPop [data-ct=plan]'); await p.click('#coachPlan [data-cp=reset]'); await p.click('#coachPlan [data-cp=done]');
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
