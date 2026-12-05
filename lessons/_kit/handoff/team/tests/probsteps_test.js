// Steps on the problem (probsteps part 1; lessons/player/probsteps.js, handoff/player-requests/PROBSTEPS_SPEC.md):
// - every problem with steps data has a Steps button (at least 44 x 44 px on screen);
// - every step of every problem has a visual (a picture with its parts, never text only); the last step marks the answer;
// - Next / Back / Start over / arrow keys move the steps; Esc closes; the 'probsteps:step' event fires on every change;
// - the three play modes: fits (in place on the problem), small (the pop-up; Close returns to the same slide and button),
//   too tall (the steps scroll and the current step's note is in view after each Next);
// - both layouts (aplus, classic); a G2 and a G3 lesson with Regenerate matches, a lesson with paper steps; multi-part tabs.
//   node lessons/_kit/handoff/team/tests/probsteps_test.js PORT [screenshot dir]
// Serve the repo root first: python3 -m http.server PORT
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path');
const PORT = +(process.argv[2] || 8977), SHOTS = process.argv[3] || '';
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const wait = ms => new Promise(r => setTimeout(r, ms));
const CASES = [['g2-compare-numbers-to-1000', 'g2'], ['g3-add-two-4-digit-numbers-one-exchange', 'g3'], ['g1-add-two-2-digit-numbers-across-a-10', 'g1'], ['g2-add-and-subtract-10s', 'g2-multi']];

// in the page: the view of the step shown now
const VIEW = () => {
  const box = document.querySelector('.ps-layer'); if (!box) return null;
  const cur = box.querySelector('.ps-part.ps-cur') || box.querySelector('.ps-part:last-child');
  const svg = cur && cur.querySelector('.ps-vis svg');
  const drawn = svg ? svg.querySelectorAll('line, path, rect, circle, ellipse, text').length : 0;
  const html = svg ? svg.outerHTML : '';
  const sc = box.querySelector('.ps-scroll'), note = box.querySelector('.ps-note.ps-now');
  const sr = sc.getBoundingClientRect(), nr = note ? note.getBoundingClientRect() : null;
  return { drawn, html, green: /#2E7D32/i.test(box.querySelector('.ps-parts').innerHTML), note: note ? note.textContent : '',
    inView: !!nr && nr.top >= sr.top - 2 && nr.bottom <= sr.bottom + 2, tall: sc.scrollHeight > sc.clientHeight + 4,
    tabs: box.querySelectorAll('.ps-tab').length, tabOn: box.querySelectorAll('.ps-tab.ps-on').length, st: window.AwsajSteps.state() };
};

(async () => {
  const b = await chromium.launch();
  let multiShot = false, popShot = false;
  for (const [slug, g] of CASES) for (const lay of ['aplus', 'classic']) {
    const tag = `${slug} ${lay}`;
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=${lay}&bar=simple`);
    await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 25000 }); await wait(800);
    await p.evaluate(() => { window.__ev = []; window.addEventListener('probsteps:step', e => window.__ev.push(e.detail)); });
    const list = await p.evaluate(() => window.AwsajSteps.list());
    ok(list.length > 0, `${tag}: problems with steps (${list.length})`);
    const nb = await p.evaluate(() => document.querySelectorAll('#stage .ps-btn').length);
    ok(nb === list.length, `${tag}: one Steps button per problem with steps (${nb} of ${list.length})`);
    if (g === 'g1') ok(list.some(x => x.sources.includes('paper')), `${tag}: a problem with paper steps (${list.filter(x => x.sources.includes('paper')).map(x => x.q)})`);
    else if (g !== 'g2-multi') ok(list.some(x => x.sources.includes('engine')), `${tag}: problems with Regenerate matches (${list.filter(x => x.sources.includes('engine')).length})`);

    // every problem, every step: a visual; the last step marks the answer; Next / Back / Start over; the event
    let textOnly = [], noAns = [], noChange = [], badNav = [], evBad = [], modes = {}, sources = {}, multi = null, tall = null;
    for (const it of list) {
      await p.evaluate(() => { window.__ev = []; });
      const opened = await p.evaluate(q => window.AwsajSteps.open(q), it.q); await wait(250);
      if (!opened) { textOnly.push(it.q + ' (did not open)'); continue; }
      let v = await p.evaluate(VIEW), M = v.st.total, prev = null, changes = 0;
      modes[v.st.mode] = (modes[v.st.mode] || 0) + 1; sources[v.st.source] = (sources[v.st.source] || 0) + 1;
      for (let k = 1; k <= M; k++) {
        if (v.drawn < 3) textOnly.push(`${it.q} step ${k}`);
        if (prev != null && v.html !== prev) changes++;
        prev = v.html;
        if (k === M && !v.green) noAns.push(it.q);
        if (v.st.step !== k) badNav.push(`${it.q} next ${k}: ${v.st.step}`);
        if (v.tall && !tall && v.st.mode === 'inplace') tall = it.q;
        if (v.tabs && !multi) multi = it.q;
        if (k < M) { await p.evaluate(() => window.AwsajSteps.next()); await wait(60); v = await p.evaluate(VIEW); }
      }
      if (M > 1 && !changes) noChange.push(it.q);
      const ev = await p.evaluate(() => window.__ev);
      if (ev.length !== M || !ev.every((e, i) => e.problem === it.q && e.step === i + 1 && e.total === M && e.part >= 1)) evBad.push(`${it.q} ${ev.length}/${M}`);
      if (M > 1) {
        let s = await p.evaluate(() => window.AwsajSteps.back()); if (s.step !== M - 1) badNav.push(it.q + ' back');
        s = await p.evaluate(() => window.AwsajSteps.startOver()); if (s.step !== 1) badNav.push(it.q + ' start over');
        s = await p.evaluate(() => window.AwsajSteps.back()); if (s.step !== 1) badNav.push(it.q + ' back at 1');
      }
      await p.evaluate(() => window.AwsajSteps.close());
    }
    ok(!textOnly.length, `${tag}: every step has a visual (text only: ${textOnly.join(', ')})`);
    ok(!noAns.length, `${tag}: the last step marks the answer in the picture (${noAns.join(', ')})`);
    ok(!noChange.length, `${tag}: the picture changes as the steps go (no change: ${noChange.join(', ')})`);
    ok(!badNav.length, `${tag}: Next, Back and Start over (${badNav.join(', ')})`);
    ok(!evBad.length, `${tag}: probsteps:step fires on every step with {problem, part, step, total} (${evBad.join(', ')})`);
    console.log(`  ${tag}: ${list.length} problems, modes ${JSON.stringify(modes)}, sources ${JSON.stringify(sources)}${multi ? ', multi-part ' + multi : ''}`);

    // fits: in place, opened by a tap on the button, on its slide; buttons 46 px
    const inq = await p.evaluate(() => (window.AwsajSteps.list().find(x => x.kind === 'slide') || {}).q);
    if (inq) {
      await p.evaluate(q => { const S = window.AwsajPlayer.slides, h = [...document.querySelectorAll('#stage .ps-btn')].find(b => (b.closest('[data-q]') || {}).dataset && b.closest('[data-q]').dataset.q === q); window.AwsajPlayer.nav.go(S.indexOf(h.closest('section'))); }, inq); await wait(1400);
      const sz = await p.evaluate(q => { const b = [...document.querySelectorAll('#stage section.on .ps-btn')].find(x => x.closest('[data-q]').dataset.q === q); const r = b.getBoundingClientRect(); return Math.min(r.width, r.height); }, inq);
      ok(sz >= 44, `${tag}: the Steps button is at least 44 px on screen (${sz.toFixed(1)})`);
      await p.evaluate(q => [...document.querySelectorAll('#stage section.on .ps-btn')].find(x => x.closest('[data-q]').dataset.q === q).click(), inq); await wait(900);
      let v = await p.evaluate(VIEW);
      ok(v && v.st.mode === 'inplace' && v.st.problem === inq, `${tag}: a big problem plays in place (${inq}: ${v && v.st.mode})`);
      const inside = await p.evaluate(() => { const l = document.querySelector('.ps-layer'); return !!l.closest('#stage section.on'); });
      ok(inside, `${tag}: the in-place steps are on the problem's own slide`);
      const ctl = await p.evaluate(() => [...document.querySelectorAll('.ps-layer .ps-ctl button')].map(b => { const r = b.getBoundingClientRect(); return Math.min(r.width, r.height); }));
      ok(ctl.length >= 4 && ctl.every(x => x >= 44), `${tag}: Back, Next, Start over, Close at least 44 px (${ctl.map(x => x.toFixed(0))})`);
      await p.click('.ps-layer .ps-next'); await wait(300);
      v = await p.evaluate(VIEW); ok(v.st.step === 2, `${tag}: a tap on Next shows step 2 (${v.st.step})`);
      await p.keyboard.press('ArrowLeft'); await wait(200);
      v = await p.evaluate(VIEW); ok(v.st.step === 1, `${tag}: the left arrow key goes back a step (${v.st.step})`);
      await p.keyboard.press('ArrowRight'); await wait(200);
      if (SHOTS && lay === 'aplus' && (g === 'g2' || g === 'g3')) {
        await p.evaluate(() => window.AwsajSteps.startOver()); await wait(900);
        for (let k = 1; k <= Math.min(3, v.st.total); k++) { await wait(700); await p.screenshot({ path: path.join(SHOTS, `8-steps-${g}-step${k}.png`) }); await p.evaluate(() => window.AwsajSteps.next()); }
      }
      await p.keyboard.press('Escape'); await wait(300);
      const closed = await p.evaluate(() => !document.querySelector('.ps-layer') && !window.AwsajSteps.state().open);
      ok(closed, `${tag}: Esc closes the steps`);
    }

    // small: the pop-up; Close returns to the same slide, the button has the focus
    const smq = await p.evaluate(() => { const S = window.AwsajPlayer.slides; for (const it of window.AwsajSteps.list()) { if (it.kind === 'row') return it.q; } return (window.AwsajSteps.list().find(x => x.q.startsWith('warm-')) || {}).q; });
    if (smq) {
      const si = await p.evaluate(q => { const b = [...document.querySelectorAll('#stage .ps-btn')].find(x => x.closest('[data-q]').dataset.q === q); const S = window.AwsajPlayer.slides, i = S.indexOf(b.closest('section')); window.AwsajPlayer.nav.go(i); return i; }, smq); await wait(1400);
      const r = await p.evaluate(q => { const b = [...document.querySelectorAll('#stage section.on .ps-btn')].find(x => x.closest('[data-q]').dataset.q === q); const h = b.closest('[data-q]').parentElement; const r = h.getBoundingClientRect(); b.click(); return [Math.round(r.width), Math.round(r.height)]; }, smq); await wait(900);
      let v = await p.evaluate(VIEW);
      const small = r[0] < 400 || r[1] < 300;
      ok(small && v && v.st.mode === 'popup' && await p.evaluate(() => !!document.querySelector('#pspop .ps-layer')), `${tag}: a small problem (${r.join(' x ')} px) plays in the pop-up (${smq}: ${v && v.st.mode})`);
      const big = await p.evaluate(() => { const r = document.querySelector('#pspop .ps-layer').getBoundingClientRect(); return r.width > innerWidth * 0.8 && r.height > innerHeight * 0.8; });
      ok(big, `${tag}: the pop-up fills the screen`);
      await p.click('#pspop .ps-next'); await wait(250);
      if (SHOTS && !popShot && lay === 'aplus') { popShot = true; await wait(600); await p.screenshot({ path: path.join(SHOTS, '8-steps-popup-small.png') }); }
      await p.click('#pspop .ps-x'); await wait(400);
      const back = await p.evaluate(q => ({ gone: !document.getElementById('pspop'), cur: window.AwsajPlayer.nav.cur(), focus: document.activeElement && document.activeElement.classList.contains('ps-btn') && document.activeElement.closest('[data-q]').dataset.q === q }), smq);
      ok(back.gone && back.cur === si && back.focus, `${tag}: Close returns to the same slide and the Steps button (${JSON.stringify(back)} slide ${si})`);
    }

    // too tall: a short screen; the steps scroll and each Next brings the current step's note into view
    if (inq) {
      await p.setViewportSize({ width: 1366, height: 470 }); await wait(1200);
      await p.evaluate(q => window.AwsajSteps.open(q, { mode: 'inplace' }), list.reduce((a, x) => x.kind === 'slide' ? x : a, list[0]).q); await wait(900);
      let v = await p.evaluate(VIEW), seen = [], scrolled = false;
      for (let k = 1; k <= v.st.total; k++) {
        if (v.tall) scrolled = true;
        seen.push(v.inView);
        if (k < v.st.total) { await p.click('.ps-layer .ps-next'); await wait(900); v = await p.evaluate(VIEW); }
      }
      ok(scrolled, `${tag}: on a short screen the steps are taller than the room and scroll`);
      ok(seen.every(Boolean), `${tag}: the current step's note is in view after each Next (${seen})`);
      await p.evaluate(() => window.AwsajSteps.close());
      await p.setViewportSize({ width: 1366, height: 768 }); await wait(800);
    }
    if (g === 'g2-multi') ok(!!multi, `${tag}: a multi-part problem is found (${multi})`);
    // multi-part: tabs, the current part filled
    if (multi) {
      await p.evaluate(q => window.AwsajSteps.open(q), multi); await wait(700);
      const M = (await p.evaluate(VIEW)).st.total;
      for (let k = 1; k < M; k++) await p.evaluate(() => window.AwsajSteps.next());
      await wait(800);
      const v = await p.evaluate(VIEW);
      ok(v.tabs >= 2 && v.tabOn === 1 && v.st.parts >= 2, `${tag}: a multi-part problem has part tabs, the current one marked (${multi}: ${v.tabs} tabs)`);
      if (SHOTS && !multiShot && lay === 'classic' && g === 'g2-multi') { multiShot = true; await p.screenshot({ path: path.join(SHOTS, '8-steps-multipart.png') }); }
      await p.evaluate(() => window.AwsajSteps.close());
    }
    ok(!errs.length, `${tag}: no page errors (${errs.slice(0, 3).join(' | ')})`);
    await ctx.close();
  }
  await b.close();
  console.log(`probsteps: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
