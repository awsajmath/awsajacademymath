// Steps on the problem, part 2 (lessons/player/probsteps.js; handoff/player-requests/PROBSTEPS_SPEC.md "Where it plays"
// sheet bullet and "Pen on the steps"):
// - the PDF (sheet) view: a Steps button on each sheet problem with steps (at least 44 px on screen); it opens the
//   matching slide problem in the pop-up (it never draws on the sheet); Next / Back (also the toolbar's) step it; Close
//   returns to the sheet at the same page and scroll, with the sheet's pen marks still there;
// - pen on the steps (pop-up and in place): ink drawn on step 2 is still there after Next then Back; each step keeps its
//   own ink; Clear wipes the current step only; the marks survive closing and opening the pop-up again; Magic color on
//   the step's picture is kept per step too; the toolbar stays reachable under the pop-up; the pen menu moves neither
//   the stage nor the steps view; in place, the slide's own ink comes back when the steps close;
// - both layouts (aplus, classic).
//   node lessons/_kit/handoff/team/tests/probsteps2_test.js PORT [screenshot dir]
// Serve the repo root first: python3 -m http.server PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require('./long_steps');
const path = require('path');
// layout C (Tim, 6 Dec): in A+ the pens left the bottom bar for the pen rail; this presses the bar's button where it has one,
// else the same pen's own button (it toggles the same way)
const sbPress = id => { const b = document.querySelector(`#sbar [data-sb="${id}"]`); if (b && b.offsetWidth) return b.click();
  const k = { pen: 'pen', eraser: 'eraser', mgcolor: 'color', mganswer: 'answer' }[id]; document.querySelector(`#apTeach [data-ink="${k}"]`).click(); };
const PORT = +(process.argv[2] || 8977), SHOTS = process.argv[3] || '';
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const wait = ms => new Promise(r => setTimeout(r, ms));
const SLUG = 'g2-compare-numbers-to-1000';

// ink pixels on a canvas (alpha > 0)
const INKPX = sel => { const c = typeof sel === 'string' ? document.querySelector(sel) : sel; if (!c || !c.width) return -1;
  const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 3; i < d.length; i += 4) if (d[i]) n++; return n; };
const rectOf = (p, s) => p.evaluate(s => { const e = document.querySelector(s); if (!e) return ''; const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height].map(v => Math.round(v * 10) / 10).join(','); }, s);

// a stroke across the middle of the steps view's ink (drawn with the mouse, as a finger would)
async function stroke(p, dy) {
  const r = await p.evaluate(() => { const sc = document.querySelector('.ps-layer .ps-scroll').getBoundingClientRect(); return { x: sc.left, y: sc.top, w: sc.width, h: sc.height }; });
  const y = r.y + Math.min(r.h - 20, 120 + (dy || 0)), x0 = r.x + r.w * 0.25;
  await p.mouse.move(x0, y); await p.mouse.down();
  for (let i = 1; i <= 12; i++) await p.mouse.move(x0 + i * r.w * 0.04, y + Math.sin(i / 2) * 20);
  await p.mouse.up(); await wait(150);
}
const stepInk = p => p.evaluate(() => { const c = document.querySelector('.ps-layer canvas.ps-ink'); if (!c || !c.width) return -1;
  const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 3; i < d.length; i += 4) if (d[i]) n++; return n; });
const st = p => p.evaluate(() => window.AwsajSteps.state());
// Steps on the sheet: in the problem's corner button (probmenu.js): a touch opens the group, then Steps
// (with the Guide open, Show me stands in the Guide and leaves the group: probmenu.js, g3-showme)
async function sheetSteps(p, q) { await p.evaluate(() => document.documentElement.classList.remove('g3-showme')); await p.click(`#sheet .pm[data-q="${q}"] > .pm-b`); await wait(250); await p.evaluate(() => document.documentElement.classList.remove('g3-showme')); await p.dispatchEvent(`#sheet .pm[data-q="${q}"] .ps-sbtn`, 'click'); }
const clearBtn = lay => lay === 'aplus' ? '#apPen [data-clear]' : '#penpal [data-p="clear"]';   // A+ (layout C): Clear is in the Pen's flyout

(async () => {
  const b = await chromium.launch();
  for (const lay of ['aplus', 'classic']) {
    const tag = `${SLUG} ${lay}`;
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }).then(async c => (await c.addInitScript(() => { window.AWSAJ_CPA_OFF = true; window.AWSAJ_ASK_OFF = true; }), c))   /* Write it steps only: Make it / See it have their own test (cpa_test.js) */; const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    await p.goto(`http://localhost:${PORT}/lessons/${SLUG}/index.html?layout=${lay}&bar=simple`);
    await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 25000 }); await wait(600);
    await p.addStyleTag({ content: '#wwnote,#wwbig{display:none!important}' });   // M15's "Where we are" note on the PDF sits over the page

    /* ---------------- the PDF (sheet) view */
    await p.evaluate(() => document.getElementById('modeSheet').click());
    await p.waitForFunction(() => window.AwsajPlayer.sheetPages().length && document.querySelectorAll('#sheet .ps-sbtn').length, null, { timeout: 20000 }); await wait(1500);
    const sl = await p.evaluate(() => window.AwsajSteps.sheet());
    ok(sl.with.length > 0 && !sl.waiting.length, `${tag}: sheet problems with steps (${sl.with.length} with, ${sl.without.length} without, ${sl.waiting.length} waiting)`);
    ok(sl.buttons === sl.with.length, `${tag}: one Steps button per sheet problem with steps (${sl.buttons} of ${sl.with.length})`);
    const small = await p.evaluate(() => [...document.querySelectorAll('#sheet .pm > .pm-b')].map(b => b.getBoundingClientRect()).filter(r => r.width && Math.min(r.width, r.height) < 6).length);
    ok(!small, `${tag}: the sheet's corner + buttons are drawn, sized with the page (${small} smaller than 6 px)`);
    const q = sl.slide.includes('youdo-1') ? 'youdo-1' : sl.slide[sl.slide.length - 1];
    // a pen mark on the sheet page of that problem (its own ink, which the steps must not touch)
    // the sheet goes to the problem (the player's own way: A+ moves its camera, classic scrolls)
    await p.evaluate(q => { const m = window.AwsajPlayer.sheetMap.find(x => x.q === q); window.AwsajPlayer.nav.sheet(m); }, q);
    const inView = await p.waitForFunction(q => { const r = document.querySelector(`#sheet .pm[data-q="${q}"] > .pm-b`).getBoundingClientRect(), s = document.getElementById('sheet').getBoundingClientRect(); return r.top >= s.top && r.bottom <= s.bottom; }, q, { timeout: 6000 }).then(() => true, () => false);
    await wait(1200);
    ok(inView, `${tag}: the sheet problem's corner button is in view`);
    const pg = await p.evaluate(q => { const pages = window.AwsajPlayer.sheetPages(); const e = window.AwsajPlayer.sheetMap.find(m => m.q === q); return e ? e.p : 0; }, q);
    await p.evaluate(sbPress, 'pen'); await wait(400);
    const pr = await p.evaluate(i => { const r = window.AwsajPlayer.sheetPages()[i].cv.getBoundingClientRect(), s = document.getElementById('sheet').getBoundingClientRect();
      const top = Math.max(r.top, s.top) + 30; return { x: r.left + r.width * 0.15, y: Math.min(top + 40, r.bottom - 20) }; }, pg);
    await p.mouse.move(pr.x, pr.y); await p.mouse.down(); for (let i = 1; i <= 8; i++) await p.mouse.move(pr.x + i * 8, pr.y + (i % 2) * 6); await p.mouse.up(); await wait(200);
    await p.evaluate(sbPress, 'pen'); await wait(300);
    const sheetNow = () => p.evaluate(i => { const s = document.getElementById('sheet'), pages = window.AwsajPlayer.sheetPages(), c = pages[i].cv;
      const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let n = 0; for (let k = 3; k < d.length; k += 4) if (d[k]) n++;
      return { top: s.scrollTop, left: s.scrollLeft, p0: Math.round(pages[0].el.getBoundingClientRect().top), page: (document.getElementById('count') || {}).textContent, ink: n, mode: window.AwsajPlayer.nav.mode() }; }, pg);
    const before = await sheetNow();
    ok(before.ink > 0, `${tag}: a pen mark on the sheet page (${before.ink} px)`);
    // Steps on the sheet: the pop-up with the matching slide problem
    await sheetSteps(p, q);
    await p.waitForFunction(() => window.AwsajSteps.state().open, null, { timeout: 9000 }); await wait(700);
    let s = await st(p);
    const pop = await p.evaluate(() => ({ pop: !!document.querySelector('#pspop .ps-layer'), sheetLayer: !!document.querySelector('#sheet .ps-layer'), svg: document.querySelectorAll('#pspop .ps-parts svg').length }));
    ok(s.open && s.problem === q && s.mode === 'popup' && pop.pop && !pop.sheetLayer && pop.svg > 0, `${tag}: Steps on the sheet opens the matching slide problem in the pop-up (${JSON.stringify(s.problem)} ${s.mode} ${JSON.stringify(pop)})`);
    const barFree = await p.evaluate(() => { const b = document.querySelector('#sbar [data-sb=next]').getBoundingClientRect(); const e = document.elementFromPoint(b.left + b.width / 2, b.top + b.height / 2); return !!e && !!e.closest('#sbar'); });
    ok(barFree, `${tag}: the toolbar stays reachable under the pop-up`);
    if (SHOTS) { await p.click('#pspop .ps-next'); await wait(900); await p.screenshot({ path: path.join(SHOTS, `9-steps-from-sheet-${lay}.png`) }); await p.click('#pspop .ps-back'); await wait(300); }
    // step through: the pop-up's Next, then the toolbar's Next and Back
    s = await st(p); const M = s.total; let seq = [s.step];
    for (let k = 1; k < M; k++) { await p.click('#pspop .ps-next'); await wait(200); seq.push((await st(p)).step); }
    ok(seq.join(',') === Array.from({ length: M }, (_, i) => i + 1).join(','), `${tag}: Next steps through the sheet problem's steps (${seq})`);
    await p.click('#sbar [data-sb=back]'); await wait(250);
    const sb = await st(p);
    await p.click('#sbar [data-sb=next]'); await wait(250);
    const sn = await st(p);
    ok(M < 2 || (sb.step === M - 1 && sn.step === M), `${tag}: the toolbar's Back / Next step the steps while they are open (${sb.step}, ${sn.step})`);
    const under = await sheetNow();
    ok(under.top === before.top && under.p0 === before.p0 && under.mode === 'sheet', `${tag}: the sheet under the pop-up has not moved (${JSON.stringify(before)} -> ${JSON.stringify(under)})`);
    await p.click('#pspop .ps-x'); await wait(500);
    const after = await sheetNow();
    const back = await p.evaluate(q => ({ gone: !document.getElementById('pspop'), focus: !!document.activeElement && document.activeElement.classList.contains('pm-b') && document.activeElement.closest('.pm').dataset.q === q }), q);
    ok(back.gone && after.mode === 'sheet' && after.top === before.top && after.left === before.left && after.p0 === before.p0 && after.page === before.page,
      `${tag}: Close returns to the sheet at the same page and scroll (${JSON.stringify(before)} -> ${JSON.stringify(after)})`);
    ok(after.ink === before.ink, `${tag}: the sheet's pen marks are still there (${before.ink} -> ${after.ink} px)`);
    ok(back.focus, `${tag}: the focus is back on the sheet problem's corner button`);
    // a sheet problem with no slide problem: built from its own data (when this lesson has one)
    if (sl.own.length) {
      const o = await p.evaluate(q => window.AwsajSteps.open(q), sl.own[0]); await wait(600);
      const os = await st(p);
      ok(o && os.open && os.problem === sl.own[0], `${tag}: a sheet problem with no slide problem opens from its own data (${sl.own[0]}: ${os.source})`);
      await p.evaluate(() => window.AwsajSteps.close()); await wait(300);
    }

    /* ---------------- pen on the steps: the pop-up (from the sheet) */
    await sheetSteps(p, q);
    await p.waitForFunction(() => window.AwsajSteps.state().open, null, { timeout: 9000 }); await wait(600);
    await p.click('#pspop .ps-next'); await wait(400);
    // the pen menu: neither the stage nor the steps view moves
    const r0 = await rectOf(p, '.ps-layer'), g0 = await rectOf(p, '#stage');
    await p.evaluate(sbPress, 'pen'); await wait(700);
    const r1 = await rectOf(p, '.ps-layer'), g1 = await rectOf(p, '#stage');
    // (draw-tools, Tim 5 Dec night: the menu never covers the step, so the pop-up's bottom may rise above it; its top,
    // left and width stay, and it ends above the menu)
    const same3 = (a, b) => { const x = a.split(','), y = b.split(','); return x[0] === y[0] && x[1] === y[1] && x[2] === y[2]; };
    const clearOfMenu = await p.evaluate(() => { const e = document.getElementById('apPen'), l = document.querySelector('.ps-layer'); return !e || !e.classList.contains('on') || l.getBoundingClientRect().left >= e.getBoundingClientRect().right - 1; });   // the pen rail (layout C) at the left: the step starts right of it
    ok(same3(r0, r1) && g0 === g1 && clearOfMenu, `${tag}: the pen menu moves neither the steps view nor the stage, and does not cover the step (${r0} -> ${r1}; ${g0} -> ${g1})`);
    if (lay === 'aplus') ok(await p.evaluate(() => { const e = document.getElementById('apPen'); return !!e && e.classList.contains('on'); }), `${tag}: the pen menu is open`);
    else ok(await p.evaluate(() => { const e = document.getElementById('penpal'); return !!e && e.classList.contains('show') && getComputedStyle(e).display !== 'none'; }), `${tag}: the pen palette is open`);
    await stroke(p);
    const i2 = await stepInk(p);
    ok(i2 > 0 && (await st(p)).step === 2, `${tag}: pen marks on step 2 (${i2} px)`);
    if (SHOTS && lay === 'aplus') { await wait(400); await p.screenshot({ path: path.join(SHOTS, '9-steps-pen-step2.png') }); }
    const layerTop = await p.evaluate(() => { const c = document.querySelector('.ps-layer canvas.ps-ink'), r = c.getBoundingClientRect(); const e = document.elementFromPoint(r.left + r.width / 2, r.top + 60); return !!e && e === c; });
    ok(layerTop, `${tag}: the ink is on a layer above the steps' picture and notes`);
    await p.click('#pspop .ps-next'); await wait(400);
    const i3 = await stepInk(p);
    ok(i3 === 0, `${tag}: Next: step 3 has its own ink (empty: ${i3} px)`);
    await stroke(p, 40); await stroke(p, 110);
    const i3b = await stepInk(p);
    await p.click('#pspop .ps-back'); await wait(400);
    const i2b = await stepInk(p);
    ok(i2b > 0 && Math.abs(i2b - i2) <= i2 * 0.05, `${tag}: Back: step 2's marks are there again (${i2} -> ${i2b} px)`);
    // Clear wipes the current step only
    if (lay === 'aplus') { await p.evaluate(() => window.AwsajAplus.fly('pen')); await wait(150); } await p.click(clearBtn(lay)); await wait(400);
    const i2c = await stepInk(p);
    await p.click('#pspop .ps-next'); await wait(400);
    const i3c = await stepInk(p);
    ok(i2c === 0 && i3c > 0 && Math.abs(i3c - i3b) <= i3b * 0.05, `${tag}: Clear wipes the current step only (step 2: ${i2c} px; step 3: ${i3b} -> ${i3c} px)`);
    const sheetInk = await sheetNow();
    ok(sheetInk.ink === before.ink, `${tag}: Clear in the steps leaves the sheet's marks (${before.ink} -> ${sheetInk.ink} px)`);
    // the eraser: rubs out a line on this step
    await p.evaluate(sbPress, 'eraser'); await wait(300);
    await stroke(p, 40); const i3e = await stepInk(p);
    ok(i3e < i3c && i3e > 0, `${tag}: the eraser rubs out ink on the step (${i3c} -> ${i3e} px)`);
    await p.evaluate(sbPress, 'eraser'); await wait(300);
    // closing and opening the pop-up again: the marks are kept for this problem
    await p.click('#pspop .ps-x'); await wait(400);
    await sheetSteps(p, q);
    await p.waitForFunction(() => window.AwsajSteps.state().open, null, { timeout: 9000 }); await wait(500);
    await p.click('#pspop .ps-next'); await wait(300); await p.click('#pspop .ps-next'); await wait(400);
    const i3r = await stepInk(p);
    ok(i3r > 0 && Math.abs(i3r - i3e) <= Math.max(10, i3e * 0.05), `${tag}: the marks survive closing and opening the pop-up again (step 3: ${i3e} -> ${i3r} px)`);
    // Magic color on the step's picture: kept per step, Clear wipes it
    await p.evaluate(sbPress, 'mgcolor'); await wait(400);
    const shape = await p.evaluate(() => { const ss = [...document.querySelectorAll('#pspop .ps-part.ps-cur svg rect, #pspop .ps-part.ps-cur svg circle')].map(x => [x, x.getBoundingClientRect()]).filter(([, r]) => r.width > 20 && r.height > 20);
      if (!ss.length) return null; ss.sort((a, b) => a[1].width * a[1].height - b[1].width * b[1].height); const r = ss[0][1]; return { x: r.left + 3, y: r.top + r.height / 2 }; });
    if (shape) {
      await p.mouse.click(shape.x, shape.y); await wait(900);
      const c1 = await p.evaluate(() => document.querySelectorAll('#pspop .ps-parts [data-mg-c], #pspop .ps-parts [data-mg="cell"]').length);
      await p.click('#pspop .ps-back'); await wait(300); await p.click('#pspop .ps-next'); await wait(400);
      const c2 = await p.evaluate(() => document.querySelectorAll('#pspop .ps-parts [data-mg-c], #pspop .ps-parts [data-mg="cell"]').length);
      ok(c1 > 0 && c2 === c1, `${tag}: Magic color on the step's picture is kept after Back then Next (${c1} -> ${c2})`);
      await p.evaluate(sbPress, 'mgcolor'); await wait(300);
      await p.evaluate(() => document.getElementById('clear').click()); await wait(300);
      const c3 = await p.evaluate(() => document.querySelectorAll('#pspop .ps-parts [data-mg-c], #pspop .ps-parts [data-mg="cell"]').length);
      ok(c3 === 0 && (await stepInk(p)) === 0, `${tag}: Clear wipes the step's colors and ink (${c3} colors left)`);
    } else ok(false, `${tag}: a shape to color in the step's picture`);
    await p.click('#pspop .ps-x'); await wait(400);

    /* ---------------- pen on the steps: in place (slides) */
    await p.evaluate(() => document.getElementById('modeSlides').click()); await wait(1200);
    const inq = await p.evaluate(() => (window.AwsajSteps.list().find(x => x.kind === 'slide') || {}).q);
    if (inq) {
      await p.evaluate(q => { const S = window.AwsajPlayer.slides, h = [...document.querySelectorAll('#stage .ps-btn')].find(b => b.closest('[data-q]').dataset.q === q); window.AwsajPlayer.nav.go(S.indexOf(h.closest('section'))); }, inq); await wait(1400);
      // the slide's own ink first
      await p.evaluate(sbPress, 'pen'); await wait(300);
      const sr = await p.evaluate(() => { const r = document.getElementById('ink').getBoundingClientRect(); return { x: r.left + r.width * 0.3, y: r.top + r.height * 0.6 }; });
      await p.mouse.move(sr.x, sr.y); await p.mouse.down(); for (let i = 1; i <= 8; i++) await p.mouse.move(sr.x + i * 10, sr.y + (i % 2) * 8); await p.mouse.up(); await wait(200);
      await p.evaluate(sbPress, 'pen'); await wait(300);
      const slideInk0 = await p.evaluate(INKPX, '#ink');
      await p.evaluate(q => [...document.querySelectorAll('#stage section.on .ps-btn')].find(x => x.closest('[data-q]').dataset.q === q).click(), inq);
      await p.waitForFunction(() => window.AwsajSteps.state().open, null, { timeout: 9000 }); await wait(700);
      s = await st(p);
      ok(s.mode === 'inplace', `${tag}: in place (${inq}: ${s.mode})`);
      const hid = await p.evaluate(() => getComputedStyle(document.getElementById('ink')).visibility);
      ok(hid === 'hidden', `${tag}: in place, the slide's own ink waits under the steps (${hid})`);
      if (s.total >= 2) {
        await p.click('.ps-layer .ps-next'); await wait(400);
        const q0 = await rectOf(p, '.ps-layer'), t0 = await rectOf(p, '#stage');
        await p.evaluate(sbPress, 'pen'); await wait(700);
        const q1 = await rectOf(p, '.ps-layer'), t1 = await rectOf(p, '#stage');
        ok(q0 === q1 && t0 === t1, `${tag}: in place, the pen menu moves neither the steps view nor the stage (${q0} -> ${q1}; ${t0} -> ${t1})`);
        await stroke(p);
        const a2 = await stepInk(p);
        await p.click('.ps-layer .ps-next'); await wait(300);
        const a3 = await stepInk(p);
        await p.click('.ps-layer .ps-back'); await wait(400);
        const a2b = await stepInk(p);
        ok(a2 > 0 && (s.total < 3 || a3 === 0) && a2b > 0 && Math.abs(a2b - a2) <= a2 * 0.05, `${tag}: in place, step 2's marks are there after Next then Back (${a2} -> ${a3} -> ${a2b} px)`);
        if (lay === 'aplus') { await p.evaluate(() => window.AwsajAplus.fly('pen')); await wait(150); } await p.click(clearBtn(lay)); await wait(300);
        ok((await stepInk(p)) === 0, `${tag}: in place, Clear wipes the current step`);
        await p.evaluate(sbPress, 'pen'); await wait(300);
      }
      await p.keyboard.press('Escape'); await wait(400);
      const back2 = await p.evaluate(() => ({ vis: getComputedStyle(document.getElementById('ink')).visibility, open: window.AwsajSteps.state().open }));
      const slideInk1 = await p.evaluate(INKPX, '#ink');
      ok(!back2.open && back2.vis !== 'hidden' && slideInk0 > 0 && slideInk1 === slideInk0, `${tag}: closing the steps brings back the slide's own ink (${slideInk0} -> ${slideInk1} px)`);
    } else ok(false, `${tag}: a problem that plays in place`);
    ok(!errs.length, `${tag}: no page errors (${errs.slice(0, 3).join(' | ')})`);
    await ctx.close();
  }
  // a sheet problem with no slide problem (G3 Plot coordinates, Check B): its own button, steps from its own data
  for (const lay of ['aplus', 'classic']) {
    const slug = 'g3-plot-coordinates', tag = `${slug} ${lay}`;
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }).then(async c => (await c.addInitScript(() => { window.AWSAJ_CPA_OFF = true; window.AWSAJ_ASK_OFF = true; }), c))   /* Write it steps only: Make it / See it have their own test (cpa_test.js) */; const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=${lay}&bar=simple`);
    await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 25000 });
    await p.evaluate(() => document.getElementById('modeSheet').click());
    await p.waitForFunction(() => window.AwsajPlayer.sheetPages().length && document.querySelectorAll('#sheet .ps-sbtn').length, null, { timeout: 20000 }); await wait(1500);
    const sl = await p.evaluate(() => window.AwsajSteps.sheet());
    // every sheet problem of this lesson now has a slide problem too (the Best tools / regen merges), so there may be none left to check
    const allSlide = sl.own.length === 0 && (sl.with || []).every(q => (sl.slide || []).includes(q));
    ok(sl.own.length > 0 || allSlide, `${tag}: a sheet problem with no slide problem has steps from its own data, or every sheet problem has a slide (${sl.own.length ? sl.own : 'all ' + (sl.with || []).length + ' on slides'})`);
    if (sl.own.length) {
      const q = sl.own[0];
      ok(await p.evaluate(q => !!document.querySelector(`#sheet .ps-sbtn[data-q="${q}"]`), q), `${tag}: it has a Steps button on the sheet`);
      await p.evaluate(q => document.querySelector(`#sheet .ps-sbtn[data-q="${q}"]`).click(), q);
      const opened = await p.waitForFunction(() => window.AwsajSteps.state().open, null, { timeout: 9000 }).then(() => true, () => false); await wait(500);
      const s = await st(p), svg = await p.evaluate(() => document.querySelectorAll('#pspop .ps-parts svg').length);
      ok(opened && s.problem === q && s.mode === 'popup' && s.total >= 1 && svg > 0, `${tag}: it opens in the pop-up with a picture (${q}: ${s.source}, ${s.total} steps)`);
      await p.keyboard.press('Escape'); await wait(300);
      ok(!(await st(p)).open && await p.evaluate(() => window.AwsajPlayer.nav.mode() === 'sheet'), `${tag}: Esc closes it, the sheet stays`);
    }
    ok(!errs.length, `${tag}: no page errors (${errs.slice(0, 3).join(' | ')})`);
    await ctx.close();
  }
  await b.close();
  console.log(`probsteps2: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
