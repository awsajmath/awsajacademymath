// Steps on the problem (probsteps part 1; lessons/player/probsteps.js, handoff/player-requests/PROBSTEPS_SPEC.md):
// - every problem with steps data has a Steps button (at least 44 x 44 px on screen);
// - every step of every problem has a visual (a picture with its parts, never text only); the last step marks the answer;
// - Next / Back / Start over / arrow keys move the steps; Esc closes; the 'probsteps:step' event fires on every change;
// - the three play modes: fits (in place on the problem), small (the pop-up; Close returns to the same slide and button),
//   too tall (the steps scroll and the current step's note is in view after each Next);
// - coordinates (Tim, 5 Dec): the plane, start at 0, unit hops across (blue x, labeled), then up / down (red y, labeled),
//   the point lights, then the pair is written (x blue, y red); never plain number boxes;
// - the card's own picture (Tim, 5 Dec): "Count each plate" numbers the plates 1, 2, 3 under each, "Circle the square" rings
//   it (green on the last step), colour words ring the objects of that colour; no problem with a picture uses plain boxes;
// - the Steps rules (job 1c, Tim's three examples): a sequence starts at its first number and hops the rule one per Next
//   (35, + 5, + 5, then "What comes next?" and the answer); "4 hundreds" counts one flat per Next (100, 200, 300, 400);
//   "Count the candies" counts on the card's own picture; no step shows the answer before the step that finds it; the
//   problem line shows the slide's own answer box (never a □), filled in green on the step that finds it; every step changes
//   the picture; number lines have no unlabelled ticks and given numbers are blue;
// - both layouts (aplus, classic); a G2 and a G3 lesson with Regenerate matches, a lesson with paper steps; multi-part tabs.
//   node lessons/_kit/handoff/team/tests/probsteps_test.js PORT [screenshot dir]
// Serve the repo root first: python3 -m http.server PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require('./long_steps');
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
  const sc = box.querySelector('.ps-scroll'), big = box.querySelector('.ps-big'), note = big && big.offsetParent ? big : box.querySelector('.ps-note.ps-now');   // the new look (Tim, 11 Dec): the step shows big beside the picture
  const sr = sc.getBoundingClientRect(), nr = note ? note.getBoundingClientRect() : null;
  return { drawn, html, green: /#0D47A1/i.test(box.querySelector('.ps-parts').innerHTML) || [...box.querySelectorAll('.jd .kd')].some(e => e.textContent.trim()),      // the answer in the picture, or in its box at the top
    note: note ? note.textContent : '',
    inView: !!nr && nr.top >= sr.top - 2 && nr.bottom <= sr.bottom + 2, tall: sc.scrollHeight > sc.clientHeight + 4, fits: box.classList.contains('ps-new') && sc.scrollHeight <= sc.clientHeight + 4,
    tabs: box.querySelectorAll('.ps-tab').length, tabOn: box.querySelectorAll('.ps-tab.ps-on').length, st: window.AwsajSteps.state() };
};

(async () => {
  const b = await chromium.launch();
  let multiShot = false, popShot = false;
  for (const [slug, g] of CASES) for (const lay of ['aplus', 'classic']) {
    const tag = `${slug} ${lay}`;
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }).then(async c => (await c.addInitScript(() => { window.AWSAJ_CPA_OFF = true; window.AWSAJ_ASK_OFF = true; }), c))   /* Write it steps only: Make it / See it have their own test (cpa_test.js) */; const p = await ctx.newPage(); const errs = [];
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
      // steps in words beside the card's own picture (Tim, 11 Dec: split; the quality check's number line rule): no drawing
      if (await p.evaluate(q => !!window.AwsajSteps.words()[q], it.q)) { await p.evaluate(() => window.AwsajSteps.close()); continue; }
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
      // Steps is in the problem's corner button (probmenu.js): a touch opens the group, Steps is first
      const pm = `#stage section.on .pm[data-q="${inq}"]`;
      await p.evaluate(() => document.documentElement.classList.remove('g3-showme'));      // with the Guide open, Show me stands in the Guide and leaves the group
      await p.click(pm + ' > .pm-b'); await wait(300);
      const sz = await p.evaluate(s => { const b = document.querySelector(s + ' .ps-btn'), f = document.querySelector(s + ' .pm-g > [data-pm]'); const r = b.getBoundingClientRect(); return { min: Math.min(r.width, r.height), first: f === b }; }, pm);
      ok(sz.min >= 44 && sz.first, `${tag}: the corner button opens its group, Steps first, at least 44 px on screen (${JSON.stringify(sz)})`);
      await p.click(pm + ' .ps-btn'); await wait(900);
      let v = await p.evaluate(VIEW);
      ok(v && v.st.mode === 'inplace' && v.st.problem === inq, `${tag}: a big problem plays in place (${inq}: ${v && v.st.mode})`);
      const inside = await p.evaluate(() => { const l = document.querySelector('.ps-layer'); return !!l.closest('#stage section.on'); });
      ok(inside, `${tag}: the in-place steps are on the problem's own slide`);
      const ctl = await p.evaluate(() => [...document.querySelectorAll('.ps-layer .ps-ctl button, .ps-layer .ps-stepnav button')].filter(b => b.offsetParent && !b.matches('.pfb2')).map(b => { const r = b.getBoundingClientRect(); return Math.min(r.width, r.height); }));      // (Feedback is a small pill on purpose)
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
      const small = r[0] < 640 || r[1] < 420;
      ok(small && v && v.st.mode === 'popup' && await p.evaluate(() => !!document.querySelector('#pspop .ps-layer')), `${tag}: a small problem (${r.join(' x ')} px) plays in the pop-up (${smq}: ${v && v.st.mode})`);
      // the screen less the bars the pop-up leaves free at the bottom (tool bar, sequence timeline) and top
      const big = await p.evaluate(() => { const r = document.querySelector('#pspop .ps-layer').getBoundingClientRect(), f = document.getElementById('pspop').getBoundingClientRect(); return r.width > innerWidth * 0.8 && r.height > f.height * 0.9 && f.height > innerHeight * 0.6; });
      ok(big, `${tag}: the pop-up fills the screen`);
      await p.click('#pspop .ps-next'); await wait(250);
      if (SHOTS && !popShot && lay === 'aplus') { popShot = true; await wait(600); await p.screenshot({ path: path.join(SHOTS, '8-steps-popup-small.png') }); }
      await p.click('#pspop .ps-x'); await wait(400);
      const back = await p.evaluate(q => ({ gone: !document.getElementById('pspop'), cur: window.AwsajPlayer.nav.cur(), focus: !!document.activeElement && document.activeElement.classList.contains('pm-b') && document.activeElement.closest('.pm').dataset.q === q }), smq);
      ok(back.gone && back.cur === si && back.focus, `${tag}: Close returns to the same slide and the problem's corner button (${JSON.stringify(back)} slide ${si})`);
    }

    // too tall: a short screen; the steps scroll and each Next brings the current step's note into view
    if (inq) {
      await p.setViewportSize({ width: 1366, height: 600 }); await wait(1200);
      await p.evaluate(q => window.AwsajSteps.open(q, { mode: 'inplace' }), list.reduce((a, x) => x.kind === 'slide' ? x : a, list[0]).q); await wait(900);
      let v = await p.evaluate(VIEW), seen = [], scrolled = false, fit = true;
      for (let k = 1; k <= v.st.total; k++) {
        if (v.tall) scrolled = true; if (!v.fits) fit = false;
        seen.push(v.inView);
        if (k < v.st.total) { await p.click('.ps-layer .ps-next'); await wait(900); v = await p.evaluate(VIEW); }
      }
      ok(scrolled || fit, `${tag}: on a short screen the steps are taller than the room and scroll (or, one step at a time, fit it)`);
      ok(seen.every(Boolean), `${tag}: the current step's note is in view after each Next (${seen})`);
      await p.evaluate(() => window.AwsajSteps.close());
      await p.setViewportSize({ width: 1366, height: 768 }); await wait(800);
    }
    // (since every lesson has its own written steps, a problem in parts is rare: when a lesson here has one, its tabs are checked)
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
  // coordinates: the plane, start at 0, hop across (blue), hop up (red), the point lights, then the pair
  const PLANE = () => { const box = document.querySelector('.ps-layer'), svg = box && box.querySelector('.ps-part.ps-cur .ps-vis svg, .ps-part:last-child .ps-vis svg');
    if (!svg) return null; const q = c => [...svg.querySelectorAll(c)];
    return { plane: svg.classList.contains('ps-plane'), startNow: q('.ps-start.ps-now').length, hx: q('.ps-hop-x').length, hy: q('.ps-hop-y').length,
      hxNow: q('.ps-hop-x.ps-now').length, hyNow: q('.ps-hop-y.ps-now').length, hxCol: [...new Set(q('.ps-hop-x').map(e => e.getAttribute('stroke')))], hyCol: [...new Set(q('.ps-hop-y').map(e => e.getAttribute('stroke')))],
      lit: q('.ps-pt-lit').length, pair: (q('.ps-pair').length ? (svg.querySelector('.ps-pair').nextElementSibling || {}).textContent : '') || '',
      txt: q('text').map(e => e.textContent).join('|'), chips: !!svg.closest('.ps-layer').querySelector('.ps-chips'), st: window.AwsajSteps.state() }; };
  for (const [slug, q, X, Y, pairTxt, lay] of [['g5-equivalent-fractions-and-simplifying', 'warm-1', 3, 2, '(3, 2)', 'aplus'], ['g5-equivalent-fractions-and-simplifying', 'warm-1', 3, 2, '(3, 2)', 'classic'], ['g5-read-and-plot-points-in-four-quadrants', 'ido-2', -2, -3, '(−2, −3)', 'aplus']]) {
    const tag = `coordinates ${slug} ${q} ${lay}`;
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }).then(async c => (await c.addInitScript(() => { window.AWSAJ_CPA_OFF = true; window.AWSAJ_ASK_OFF = true; }), c))   /* Write it steps only: Make it / See it have their own test (cpa_test.js) */; const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=${lay}&bar=simple`);
    await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 25000 }); await wait(600);
    ok(await p.evaluate(q => window.AwsajSteps.open(q), q), `${tag}: the steps open`); await wait(400);
    const views = []; let v = await p.evaluate(PLANE); const M = v ? v.st.total : 0;
    for (let k = 1; k <= M; k++) { views.push(v); if (k < M) { await p.evaluate(() => window.AwsajSteps.next()); await wait(80); v = await p.evaluate(PLANE); } }
    ok(M >= 3 && views.every(x => x && x.plane && x.st.visual === 'plane' && !x.chips), `${tag}: every step draws the plane, never plain boxes (${views.map(x => x && x.st.visual)})`);
    const first = views[0] || {}, fin = views[views.length - 1] || {};
    // step 1 starts at 0; when its words name the start ("Start at 0.") nothing has moved yet, else it is also the first move
    const named = /start|origin|\b0\b/i.test((first.st || { steps: [''] }).steps[0]);
    ok(first.startNow === 1 && first.hy === 0 && first.lit === 0 && (!named || first.hx === 0), `${tag}: step 1 starts at 0 (${JSON.stringify([first.startNow, first.hx, first.hy, named])})`);
    const ax = views.findIndex(x => x.hxNow > 0), up = views.findIndex(x => x.hyNow > 0);
    ok(ax >= 0 && views[ax].hx === Math.abs(X) && views[ax].hy === 0, `${tag}: a step hops across, one hop per unit (${ax >= 0 ? views[ax].hx : 'none'} of ${Math.abs(X)})`);
    ok(ax >= 0 && views[ax].hxCol.length === 1 && /#1565C0/i.test(views[ax].hxCol[0]) && new RegExp((X < 0 ? 'left ' : 'across ') + Math.abs(X)).test(views[ax].txt), `${tag}: the across hops are blue and labeled (${ax >= 0 ? views[ax].hxCol : ''})`);
    ok(up > ax && views[up].hy === Math.abs(Y) && views[up].hx === Math.abs(X), `${tag}: the next move hops ${Y < 0 ? 'down' : 'up'}, after across (${up}, ${up >= 0 ? views[up].hy : 'none'} of ${Math.abs(Y)})`);
    ok(up >= 0 && views[up].hyCol.length === 1 && /#D32F2F/i.test(views[up].hyCol[0]) && new RegExp((Y < 0 ? 'down ' : 'up ') + Math.abs(Y)).test(views[up].txt), `${tag}: the up / down hops are red and labeled (${up >= 0 ? views[up].hyCol : ''})`);
    ok(views.slice(0, up + 1).every(x => !x.pair), `${tag}: the pair is not written before the point is reached`);
    ok(fin.lit === 1 && fin.pair.includes(pairTxt), `${tag}: the last step lights the point and writes the pair (${fin.lit} lit, "${fin.pair}")`);
    const pc = await p.evaluate(() => { const t = document.querySelector('.ps-layer .ps-pair + text'); return t ? [...t.querySelectorAll('tspan')].map(x => x.getAttribute('fill')) : []; });
    ok(pc.length === 2 && /#1565C0/i.test(pc[0]) && /#D32F2F/i.test(pc[1]), `${tag}: in the pair, x is blue and y is red (${pc})`);
    if (SHOTS && lay === 'aplus') { await p.evaluate(() => window.AwsajSteps.startOver()); for (let k = 1; k <= M; k++) { await wait(650); await p.screenshot({ path: path.join(SHOTS, `8-steps-coordinates-${q}-step${k}.png`) }); await p.evaluate(() => window.AwsajSteps.next()); } }
    await p.evaluate(() => window.AwsajSteps.close());
    // the model on its own: a plot problem, a pair from the steps' moves, a problem with no pair stays off the plane
    if (lay === 'aplus' && q === 'warm-1') {
      const m = await p.evaluate(() => { const A = window.AwsajSteps; const st = t => t.map(x => ({ text: x, change: '' }));
        return [A._model({ prompt: 'Plot (−4, 2).', answer: '(−4, 2)', steps: st(['Start at 0.', 'Left 4.', 'Up 2.', 'Mark it.']) }),
          A._model({ prompt: 'Go across 7 and up 2. Which letter?', answer: 'B', steps: st(['Go across 7.', 'Go up 2.', 'Write the letter.']) }),
          A._model({ prompt: '36 + 47 =', answer: '83', steps: st(['36 + 40 = 76.', '76 + 7 = 83.']) })]; });
      ok(m[0].kind === 'plane' && m[0].x === -4 && m[0].y === 2 && m[0].xr[0] < -4, `coordinates: a plot problem in another quadrant is a plane (${JSON.stringify(m[0])})`);
      ok(m[1].kind === 'plane' && m[1].x === 7 && m[1].y === 2, `coordinates: the steps' moves give the point when no pair is written (${JSON.stringify(m[1])})`);
      ok(m[2].kind !== 'plane', `coordinates: an addition problem is not a plane (${m[2].kind})`);
    }
    ok(!errs.length, `${tag}: no page errors (${errs.slice(0, 3).join(' | ')})`);
    await ctx.close();
  }
  // the card's own picture (Tim, 5 Dec): a problem about its picture ("Count each plate", "Circle the square", "Find a red
  // button") plays its steps on a copy of the card's picture: counted objects numbered 1, 2, 3 under each, the object named
  // ringed (gold now, green on the last step), never plain number boxes when the card has a picture
  const PIC = () => { const box = document.querySelector('.ps-layer'), svg = box && box.querySelector('.ps-part.ps-cur .ps-vis svg, .ps-part:last-child .ps-vis svg');
    if (!svg) return null; const q = c => [...svg.querySelectorAll(c)];
    return { pic: svg.classList.contains('ps-pic'), cnt: q('.ps-cnt').map(e => e.textContent), rings: q('.ps-ring').map(e => e.getAttribute('stroke')),
      chips: !!box.querySelector('.ps-chips, .ps-eq'), st: window.AwsajSteps.state() }; };
  const RES = '#0D47A1', NOW = '#C98A00';
  for (const [slug, q, check] of [
    ['k-add-equal-groups', 'wedo-3', v => [v[0].cnt.join(',') === '1,2,3,4' && v[0].rings.length === 4, v[1].rings.filter(c => c === NOW).length === 1 && v[1].st.pic.acts[1] === 'ring 1']],
    ['k-1-less', 'warm-1', v => [v[2].rings.filter(c => c === NOW).length === 1, v[3].rings.filter(c => c === RES).length === 1 && v[3].st.pic.acts[3] === 'ring 1']],
    ['k-1-less', 'warm-3', v => [v[0].rings.length === 3, v[2].rings.filter(c => c === RES).length === 1 && v[2].st.pic.acts[2] === 'ring 1']],
    ['pk-identify-a-set', 'wedo-3', v => [v[0].rings.filter(c => c === NOW).length >= 1]]]) {
    const tag = `card picture ${slug} ${q}`;
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }).then(async c => (await c.addInitScript(() => { window.AWSAJ_CPA_OFF = true; window.AWSAJ_ASK_OFF = true; }), c))   /* Write it steps only: Make it / See it have their own test (cpa_test.js) */; const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    await p.goto(`http://127.0.0.1:${PORT}/lessons/${slug}/index.html`, { waitUntil: 'load' });
    await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 30000 });
    await p.evaluate(q => { const e = document.querySelector(`[data-q="${q}"]`), s = e && e.closest('section'), i = window.AwsajPlayer.slides.indexOf(s); if (i >= 0) window.AwsajPlayer.nav.go(i); }, q);
    await wait(500);
    const opened = await p.evaluate(q => window.AwsajSteps.open(q), q); await wait(500);
    ok(opened === true, `${tag}: Steps opens (${opened})`);
    const M = (await p.evaluate(PIC) || { st: { total: 0 } }).st.total, views = [];
    for (let k = 0; k < M; k++) { views.push(await p.evaluate(PIC)); await p.evaluate(() => window.AwsajSteps.next()); await wait(150); }
    ok(M >= 2 && views.every(x => x && x.pic && x.st.visual === 'pic' && !x.chips), `${tag}: every step draws the card's picture, never plain boxes (${views.map(x => x && x.st.visual)})`);
    if (M >= 2 && views.every(Boolean)) check(views).forEach((c, i) => ok(c, `${tag}: check ${i + 1} (${JSON.stringify(views.map(x => [x.cnt, x.rings, x.st.pic && x.st.pic.acts]))})`));
    // every problem in the lesson whose card has a picture: no step falls back to plain boxes
    if (q === 'warm-1' || slug === 'pk-identify-a-set') {
      const bad = await p.evaluate(async () => { const out = [];
        for (const it of window.AwsajSteps.list()) { const e = document.querySelector(`[data-q="${it.q}"]`), c = e && e.closest('.wcell, .ccell, .ecell, section');
          if (!c || !c.querySelector('.wvis svg, .pvis svg, .cvis svg, .evis svg')) continue;
          if (await window.AwsajSteps.open(it.q) !== true) continue; const s = window.AwsajSteps.state(), vs = [];
          for (let k = 0; k < s.total; k++) { vs.push(window.AwsajSteps.state().visual); window.AwsajSteps.next(); }
          window.AwsajSteps.close(); if (vs.some(v => v === 'chips' || v === 'eq')) out.push(it.q + ':' + vs.join('/')); }
        return out; });
      ok(!bad.length, `card picture ${slug}: no problem with a picture falls back to plain boxes (${bad.join(' ')})`);
    }
    if (SHOTS) { await p.evaluate(() => window.AwsajSteps.startOver()); for (let k = 1; k <= M; k++) { await wait(500); await p.screenshot({ path: path.join(SHOTS, `8-steps-picture-${slug}-${q}-step${k}.png`) }); await p.evaluate(() => window.AwsajSteps.next()); } }
    await p.evaluate(() => window.AwsajSteps.close());
    ok(!errs.length, `${tag}: no page errors (${errs.slice(0, 3).join(' | ')})`);
    await ctx.close();
  }
  // the Steps rules (job 1c): Tim's three examples in G3 Represent numbers to 1,000, then every problem in that lesson
  const RULE = () => { const box = document.querySelector('.ps-layer'); if (!box) return null;
    const svg = box.querySelector('.ps-part.ps-cur .ps-vis svg, .ps-part:last-child .ps-vis svg'), q = box.querySelector('.ps-q');
    const texts = svg ? [...svg.querySelectorAll('text')].map(t => t.textContent.trim()) : [];
    const hs = svg && svg.classList.contains('ps-hops') ? svg : null;
    return { st: window.AwsajSteps.state(), html: svg ? svg.outerHTML.replace(/ class="[^"]*ps-now[^"]*"/g, '') : '', texts,
      flats: svg ? svg.querySelectorAll('[fill="#b5df7c"]').length : 0, given: hs ? [...hs.querySelectorAll('text')].filter(t => t.getAttribute('fill') === '#1565C0').map(t => t.textContent.trim()) : [],
      ticks: hs ? hs.querySelectorAll('line').length - 1 : 0, labels: hs ? [...hs.querySelectorAll('text')].filter(t => /^[\d,?]+$/.test(t.textContent.trim())).length : 0,
      glyph: q ? /[□☐▢]/.test(q.textContent) : true, abox: q ? q.querySelectorAll('.ps-abox').length : 0,
      filled: q ? [...q.querySelectorAll('.ps-abox.ps-filled')].map(b => b.textContent.replace(/\s/g, '')) : [] }; };
  {
    const slug = 'g3-represent-numbers-to-1000', tag = `rules ${slug}`;
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }).then(async c => (await c.addInitScript(() => { window.AWSAJ_CPA_OFF = true; window.AWSAJ_ASK_OFF = true; }), c))   /* Write it steps only: Make it / See it have their own test (cpa_test.js) */; const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    await p.goto(`http://127.0.0.1:${PORT}/lessons/${slug}/index.html`, { waitUntil: 'load' });
    await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 30000 });
    const run = async q => { await p.evaluate(q => { const e = document.querySelector(`[data-q="${q}"]`), s = e && e.closest('section'), i = window.AwsajPlayer.slides.indexOf(s); if (i >= 0) window.AwsajPlayer.nav.go(i); }, q); await wait(400);
      if (await p.evaluate(q => window.AwsajSteps.open(q), q) !== true) return null; await wait(300);
      const M = (await p.evaluate(RULE)).st.total, v = [];
      for (let k = 0; k < M; k++) { v.push(await p.evaluate(RULE)); await p.evaluate(() => window.AwsajSteps.next()); await wait(60); }
      await p.evaluate(() => window.AwsajSteps.close()); await wait(100); return v; };
    // "Count in 5s. 35, 40, 45, □": start at 35, + 5 per Next, then what comes next, then 50
    let v = await run('warm-1');
    ok(v && v[0].st.visual === 'seq' && /^Start at 35/.test(v[0].st.steps[0]) && v[0].texts.includes('35') && !v[0].texts.includes('40'), `${tag} warm-1: step 1 starts at 35 alone (${v && v[0].st.steps[0]})`);
    ok(v && v.length >= 5 && v[1].texts.includes('40') && !v[1].texts.includes('45') && v[2].texts.includes('45'), `${tag} warm-1: one + 5 hop per Next (${v && v.map(x => x.texts.join(' ')).join(' | ')})`);
    ok(v && v.slice(0, -1).every(x => !x.texts.includes('50') && !x.filled.length), `${tag} warm-1: 50 is not shown before the last step`);
    ok(v && v[v.length - 1].filled.join() === '50', `${tag} warm-1: the last step writes 50 in the answer box (${v && v[v.length - 1].filled})`);
    // "4 hundreds = □": one flat per Next, the running total, 400 only at the end
    v = await run('pre-1');
    ok(v && v[0].st.visual === 'b10' && [0, 1, 2, 3].every(k => v[k] && v[k].flats === k + 1), `${tag} pre-1: one flat per Next (${v && v.map(x => x.flats)})`);
    ok(v && ['100', '200', '300'].every((n, k) => v[k].st.steps[k].includes(n)), `${tag} pre-1: the steps count 100, 200, 300, 400 (${v && v[0].st.steps.join(' / ')})`);
    ok(v && v.slice(0, 3).every(x => !x.texts.includes('400') && !x.filled.length) && v[v.length - 1].filled.join() === '400', `${tag} pre-1: 400 only when the 4th flat is counted, written at the end`);
    // "Count the candies": on the card's own picture, the answer not shown before the step that finds it
    v = await run('ido-0');
    ok(v && v.every(x => x.st.visual !== 'chips' && x.st.visual !== 'count'), `${tag} ido-0: the steps use the card's own picture (${v && v.map(x => x.st.visual)})`);
    ok(v && v.slice(0, -1).every(x => !x.filled.length), `${tag} ido-0: the answer box fills only on the last step`);
    // every problem in the lesson: the slide's own answer box (no □), each step changes the picture, filled at the end,
    // number lines: every tick labelled
    const all = await p.evaluate(() => window.AwsajSteps.list().map(x => x.q)), bad = { glyph: [], same: [], fill: [], ticks: [] };
    for (const q of all) {
      const w = await run(q); if (!w || !w.length) continue;
      if (w.some(x => x.glyph)) bad.glyph.push(q);
      if (w[0].st.visual !== 'words' && w.some((x, i) => i && x.html === w[i - 1].html)) bad.same.push(q);
      if (w[0].abox && !w[w.length - 1].filled.length) bad.fill.push(q);
      if (w.some(x => x.ticks > (x.ticks > 12 ? x.labels * 5 : x.labels))) bad.ticks.push(q);
    }
    ok(!bad.glyph.length, `${tag}: no □ in the problem line, the slide's own answer box instead (${bad.glyph})`);
    ok(!bad.same.length, `${tag}: every step changes the picture (${bad.same})`);
    ok(!bad.fill.length, `${tag}: the last step fills the answer box (${bad.fill})`);
    ok(!bad.ticks.length, `${tag}: every tick on a number line is labelled, on a long line every fifth (${bad.ticks})`);
    ok(!errs.length, `${tag}: no page errors (${errs.slice(0, 3).join(' | ')})`);
    await ctx.close();
  }
  // the Steps rules, batch 2 (job 1c, Tim 5 Dec): arrows, equal groups on one line, "same size?" on the shape, the picture fills the area
  const ART = () => { const box = document.querySelector('.ps-layer'); if (!box) return null;
    const svg = box.querySelector('.ps-part.ps-cur .ps-vis svg, .ps-part:last-child .ps-vis svg'), vis = svg ? svg.closest('.ps-vis') : null;
    const hs = svg && svg.classList.contains('ps-hops') ? svg : null, ticks = hs ? [...hs.querySelectorAll('line')].filter(l => l.getAttribute('x1') === l.getAttribute('x2')).map(l => +l.getAttribute('x1')) : [];
    const ends = hs ? [...hs.querySelectorAll('path.ps-hop')].map(e => { const m = [...(e.getAttribute('d') || '').matchAll(/(-?[\d.]+),(-?[\d.]+)/g)]; return m.length ? +m[m.length - 1][1] : NaN; }) : [];
    let fill = 0; if (svg && vis) { const a = vis.getBoundingClientRect(), rs = [...svg.children].map(e => e.getBoundingClientRect()).filter(r => r.width > 1);
      if (rs.length) fill = Math.max((Math.max(...rs.map(r => r.right)) - Math.min(...rs.map(r => r.left))) / a.width, (Math.max(...rs.map(r => r.bottom)) - Math.min(...rs.map(r => r.top))) / a.height); }
    return { st: window.AwsajSteps.state(), why: (box.querySelector('.ps-why') || {}).textContent || '', texts: svg ? [...svg.querySelectorAll('text')].filter(t => !t.classList.contains('ps-ctxl')).map(t => t.textContent.trim()) : [], ctx: svg ? [...svg.querySelectorAll('text.ps-ctxl')].map(t => t.textContent.trim()) : [],
      hops: ends.length, heads: hs ? hs.querySelectorAll('.ps-ah').length : 0, endOff: ends.length ? Math.max(...ends.map(x => Math.min(...ticks.map(t => Math.abs(t - x))))) : 0,
      parts: box.querySelectorAll('.ps-part').length, carry: !!box.querySelector('.ps-carry'), thumb: !!box.querySelector('.ps-qpic'),
      verdict: [...box.querySelectorAll('.ps-verdict')].map(t => t.textContent.trim()), fill,
      filled: [...box.querySelectorAll('.ps-q .ps-abox.ps-filled')].map(b => b.textContent.replace(/\s/g, '')) }; };
  const runIn = async (slug, q) => {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }).then(async c => (await c.addInitScript(() => { window.AWSAJ_CPA_OFF = true; window.AWSAJ_ASK_OFF = true; }), c))   /* Write it steps only: Make it / See it have their own test (cpa_test.js) */; const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    await p.goto(`http://127.0.0.1:${PORT}/lessons/${slug}/index.html`, { waitUntil: 'load' });
    await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 30000 });
    await p.evaluate(q => { const e = document.querySelector(`[data-q="${q}"]`), s = e && e.closest('section'), i = window.AwsajPlayer.slides.indexOf(s); if (i >= 0) window.AwsajPlayer.nav.go(i); }, q); await wait(400);
    const v = [];
    if (await p.evaluate(q => window.AwsajSteps.open(q), q) === true) {
      await wait(400); const M = (await p.evaluate(ART)).st.total;
      for (let k = 0; k < M; k++) { v.push(await p.evaluate(ART)); await p.evaluate(() => window.AwsajSteps.next()); await wait(120); }
    }
    await ctx.close(); return { v, errs };
  };
  {
    // arrows: a filled head on every hop, each arrow ends on its tick
    let { v, errs } = await runIn('g3-represent-numbers-to-1000', 'warm-1'), L = v[v.length - 1];
    ok(L && L.hops >= 3 && L.heads >= L.hops, `arrows: every hop has a filled arrowhead (${L && L.heads} heads, ${L && L.hops} hops)`);
    ok(L && L.endOff <= 2, `arrows: every arrow ends on its tick (${L && L.endOff})`);
    ok(!errs.length, `arrows: no page errors (${errs.slice(0, 3).join(' | ')})`);
    // house style for a generated run (no Write it data in g3-represent-numbers-to-1000): a goal line and a "Point to" Why pill on the last step
    ok(L && L.st.goal && /^Why\? \S/.test(L.why), `house style: a goal line and a Why pill on the last step (${L && L.st.goal} / ${L && L.why})`);
    // "4 + 4 + 4 =": one number line from 0, one + 4 hop per group, no parts and no "carry down", 12 at the end
    ({ v, errs } = await runIn('g2-partition-a-rectangle-into-rows-and-columns-of-squares', 'pre-1')); L = v[v.length - 1];
    ok(L && v.every(x => x.parts <= 1 && !x.carry), `4 + 4 + 4: one number line, no Part 2 and no "carry down" (${v.map(x => x.parts)})`);
    ok(L && L.texts.filter(t => /^\+\s?4$/.test(t)).length === 3 && ['0', '4', '8', '12'].every(n => L.texts.includes(n)) && !L.texts.includes('10'), `4 + 4 + 4: three + 4 hops landing on 4, 8, 12, no bridge through 10 (${L && L.texts.join(' ')})`);
    ok(L && L.filled.join() === '12', `4 + 4 + 4: the last step writes 12 (${L && L.filled})`);
    ok(!errs.length, `4 + 4 + 4: no page errors (${errs.slice(0, 3).join(' | ')})`);
    // "Are the parts the same size?": the shape itself, big; the thin part, the wide part, side by side with ≠, then No
    ({ v, errs } = await runIn('g2-partition-a-rectangle-into-rows-and-columns-of-squares', 'pre-2')); L = v[v.length - 1];
    ok(v.length >= 4 && v.every(x => x.st.visual === 'split' && !x.thumb), `same size?: the shape in the middle, no thumbnail (${v.map(x => x.st.visual)})`);
    ok(v.length >= 4 && v[1].texts.includes('thin') && v[2].texts.includes('wide'), `same size?: the thin part, then the wide part, each in its own step`);
    ok(v.some(x => x.verdict.includes('≠')) && L.texts.includes('No') && /\bNo\b/.test(L.st.steps[L.st.steps.length - 1]), `same size?: side by side with a big ≠, then No`);
    ok(v.length && Math.max(...v.map(x => x.fill)) >= 0.8, `same size?: the drawing fills the Steps area (${v.map(x => x.fill.toFixed(2))})`);
    ok(!errs.length, `same size?: no page errors (${errs.slice(0, 3).join(' | ')})`);
    ({ v, errs } = await runIn('g1-recognise-a-quarter', 'ido-2')); L = v[v.length - 1];
    ok(L && L.st.steps.some(t => /4 .*the same size/.test(t)) && L.st.steps.some(t => /Circle Yes/.test(t)), `a quarter?: 4 parts the same size, then Yes (${L && L.st.steps.join(' / ')})`);
    ({ v, errs } = await runIn('g1-recognise-a-quarter', 'wedo-1')); L = v[v.length - 1];
    ok(L && L.st.visual === 'split' && v.some(x => x.verdict.some(t => /≠/.test(t))) && L.texts.includes('No'), `a quarter?: 5 parts ≠ 4 parts, then No`);
    // tally marks: the card's own marks, a gate of 5, then each single mark, a big running number, 7 at the end
    ({ v, errs } = await runIn('g2-partition-a-rectangle-into-rows-and-columns-of-squares', 'warm-1')); L = v[v.length - 1];
    ok(v.length >= 3 && v.every(x => x.st.visual === 'tally'), `tally: drawn on the card's own tally marks (${v.map(x => x.st.visual)})`);
    ok(v.length >= 3 && v[0].texts.includes('= 5') && v[1].texts.includes('= 6') && L.texts.includes('= 7') && L.filled.join() === '7', `tally: the big number goes 5, 6, 7 and 7 is written (${v.map(x => x.texts.filter(t => /^=/.test(t)).join()).join(' / ')})`);
    ok(!errs.length, `tally: no page errors (${errs.slice(0, 3).join(' | ')})`);
    // rows and columns: each line drawn one per Next on the card's rectangle, the rows counted, every square numbered
    ({ v, errs } = await runIn('g2-partition-a-rectangle-into-rows-and-columns-of-squares', 'wedo-3')); L = v[v.length - 1];
    ok(v.length >= 5 && v.every(x => x.st.visual === 'rcgrid') && /^Draw line 1/.test(v[0].st.steps[0]), `rows and columns: one line per Next on the card's rectangle (${v.length && v[0].st.steps.slice(0, 3).join(' / ')})`);
    ok(L && ['1', '2', '3', '4', '5', '6', '7', '8'].every(n => L.texts.includes(n)) && L.filled.join() === '8', `rows and columns: every square numbered, 8 written`);
    // compare two amounts: two bars to scale, one unit, a big sign
    ({ v, errs } = await runIn('g2-compare-mass', 'exit-0')); L = v[v.length - 1];
    ok(L && L.st.visual === 'cmp' && v.some(x => x.texts.some(t => /1,000 g/.test(t))) && L.verdict.join() === '>' && L.filled.join() === '>', `compare: 1 kg and 600 g in grams, a big > written (${L && L.verdict})`);
    // a choice problem with no picture: the choices big, a wrong one crossed out, the right one ringed (Write it data since the time-durations pass)
    ({ v, errs } = await runIn('g1-hours-in-a-day', 'wedo-0')); L = v[v.length - 1];
    ok(L && L.st.visual === 'choice' && L.texts.includes('b) midnight') && L.st.steps[L.st.steps.length - 1] === 'So circle b) midnight.', `choice: the choices drawn, b) midnight circled (the Write it So line, ${L && L.st.visual})`);
    // the same amount: the same pieces fill both shaded parts exactly, = and True
    ({ v, errs } = await runIn('g2-understand-the-whole', 'wedo-2')); L = v[v.length - 1];
    ok(L && v.every(x => x.st.visual === 'amount' && !x.thumb) && L.verdict.join() === '=' && L.texts.includes('True'), `same amount: both wholes big, the same pieces fit both, = and True (${v.map(x => x.st.visual)})`);
    ok(!errs.length, `same amount: no page errors (${errs.slice(0, 3).join(' | ')})`);
    // the main idea (C22): the run names what we decide, and the last step answers in the problem's own words
    ok(L && /^We decide: are the shaded parts the same amount/.test(L.st.goal || '') && /^So circle True: .*the same amount\.$/.test(L.st.steps[L.st.steps.length - 1]), `main idea: the goal, then "So circle True: ..." (${L && L.st.goal} / ${L && L.st.steps[L.st.steps.length - 1]})`);
    ({ v, errs } = await runIn('g2-partition-a-rectangle-into-rows-and-columns-of-squares', 'pre-1')); L = v[v.length - 1];
    ok(L && L.st.goal === 'We find: 4 + 4 + 4 = ?' && /So 4 \+ 4 \+ 4 = 12\.$/.test(L.st.steps[L.st.steps.length - 1]), `main idea: "We find: 4 + 4 + 4 = ?", then "So 4 + 4 + 4 = 12." (${L && L.st.goal} / ${L && L.st.steps[L.st.steps.length - 1]})`);
    // column addition as atoms (batch 3): one move per step, the exchange in its own step, "exchange" not "carry"
    ({ v, errs } = await runIn('g2-collect-and-represent-data', 'warm-3')); L = v[v.length - 1];
    ok(L && L.st.visual === 'column' && L.st.steps.length >= 5 && L.st.steps.some(t => /^Exchange 10 ones for 1 ten\. Write 3\./.test(t)) && L.st.steps.some(t => /^Write a small 1 under the tens\./.test(t)) && !L.st.steps.some(t => /carry|borrow/i.test(t)) && L.filled.join() === '73', `column atoms: 46 + 27 in 5 moves, the exchange its own step, 73 written (${L && L.st.steps.join(' / ')})`);
    ok(!errs.length, `column atoms: no page errors (${errs.slice(0, 3).join(' | ')})`);
    ok(L && /^Why\? 10 in one column make 1 in the next column/.test(L.st.why), `why: the column run ends with a Why prompt (${L && L.st.why})`);
    // count on from the larger number (Tim, 6 Dec): 7 + 9 starts at 9
    ({ v, errs } = await runIn('g2-add-10s-across-a-100', 'warm-0')); L = v[v.length - 1];
    ok(L && /^Start at 9\b/.test(L.st.steps[0]) && v[0].texts.includes('9') && !v[0].texts.includes('7'), `larger first: 7 + 9 starts at 9 (${L && L.st.steps[0]})`);
    ok(L && (L.st.source === 'write' ? /^Why\? We made 10 first\./.test(L.st.why) : /^Why\? Point to the (10 we made|larger number)\.$/.test(L.st.why)) && L.why, `why: 7 + 9 ends with a pointing Why (the 10 we made where the steps make 10, else the larger number) shown on the last step (${L && L.st.why})`);
    // the number line over a context range (Tim, 6 Dec): 1 less than 7 on 0 to 10, every tick labelled
    ({ v, errs } = await runIn('k-1-less', 'ido-0')); L = v[v.length - 1];
    ok(L && L.st.visual === 'hops' && ['0', '1', '5', '10'].every(n => L.ctx.includes(n)), `context range: 1 less than 7 on a 0 to 10 line (${L && L.ctx.join(' ')})`);
    ok(L && L.st.source === 'write' && L.st.goal === 'We find: 1 less than 7.' && L.why === 'Why? 1 less is 1 jump back: 7 jump back 1 is 6.', `house style: k-1-less ido-0 (L5 Write it data) shows its written goal and Why pill on the last step (${L && L.st.goal} / ${L && L.why})`);
    // stacked fractions: "Write 1 over 4." in a fraction lesson is written 1/4, stacked
    { const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }).then(async c => (await c.addInitScript(() => { window.AWSAJ_CPA_OFF = true; window.AWSAJ_ASK_OFF = true; }), c))   /* Write it steps only: Make it / See it have their own test (cpa_test.js) */; const p = await ctx.newPage();
      await p.goto(`http://127.0.0.1:${PORT}/lessons/g1-recognise-a-quarter/index.html`, { waitUntil: 'load' });
      await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 30000 });
      await p.evaluate(() => { const e = document.querySelector('[data-q="ido-0"]'), s = e && e.closest('section'), i = window.AwsajPlayer.slides.indexOf(s); if (i >= 0) window.AwsajPlayer.nav.go(i); }); await wait(400);
      await p.evaluate(() => window.AwsajSteps.open('ido-0')); await wait(400);
      for (let k = 0; k < 6; k++) { await p.evaluate(() => window.AwsajSteps.next()); await wait(100); }
      const fr = await p.evaluate(() => [...document.querySelectorAll('.ps-layer .ps-notes .ps-fr')].map(e => e.textContent));
      ok(fr.includes('14'), `stacked fractions: 1/4 drawn stacked in the step (${fr.join(',')})`);
      await ctx.close(); }
    // the goal line and the current step stay in view with the Guide panel open (1366x768); nothing cut under the goal
    { const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }).then(async c => (await c.addInitScript(() => { window.AWSAJ_CPA_OFF = true; window.AWSAJ_ASK_OFF = true; }), c))   /* Write it steps only: Make it / See it have their own test (cpa_test.js) */; const p = await ctx.newPage();
      await p.goto(`http://127.0.0.1:${PORT}/lessons/g2-understand-the-whole/index.html`, { waitUntil: 'load' });
      await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 30000 });
      await p.evaluate(() => { const g = document.getElementById('guide'); if (g && !g.classList.contains('open')) window.AwsajPlayer.guide(true); });
      await p.evaluate(q => { const e = document.querySelector(`[data-q="${q}"]`), s = e && e.closest('section'), i = window.AwsajPlayer.slides.indexOf(s); if (i >= 0) window.AwsajPlayer.nav.go(i); }, 'wedo-2'); await wait(400);
      await p.evaluate(() => window.AwsajSteps.open('wedo-2')); await wait(500);
      const M = (await p.evaluate(() => window.AwsajSteps.state())).total, badK = [];
      for (let k = 0; k < M; k++) { await wait(450);
        const f = await p.evaluate(() => { const nl = document.querySelector('.ps-layer .ps-notes'), g = nl && nl.querySelector('.ps-goal'), n = nl && nl.querySelector('.ps-note.ps-now'); if (!nl || !n) return false;
          const a = nl.getBoundingClientRect(), gr = g ? g.getBoundingClientRect() : { top: a.top, bottom: a.top }, r = n.getBoundingClientRect(), inn = x => x.top >= a.top - 1 && x.bottom <= a.bottom + 1;
          const cut = [...nl.querySelectorAll('.ps-note')].some(x => { const q = x.getBoundingClientRect(); return q.height > 0 && q.top < gr.bottom - 1 && q.bottom > gr.bottom + 1; });
          return inn(gr) && inn(r) && r.top >= gr.bottom - 1 && !cut; });
        if (!f) badK.push(k + 1); if (k < M - 1) await p.evaluate(() => window.AwsajSteps.next()); }
      ok(M >= 5 && !badK.length, `step column: with the Guide open, the goal line and the current step fully in view on every step (${M} steps; not on ${badK.join(',') || 'none'})`);
      await ctx.close(); }
    // the picture fills the drawing area (at least 80% of its width or height) on Tim's three examples
    for (const q of ['warm-1', 'pre-1', 'ido-0']) { ({ v } = await runIn('g3-represent-numbers-to-1000', q)); L = v[v.length - 1];
      ok(L && L.fill >= 0.8, `picture fill: g3 ${q} uses ${L && L.fill.toFixed(2)} of the drawing area (at least 0.8)`); }
  }
  await b.close();
  console.log(`probsteps: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
