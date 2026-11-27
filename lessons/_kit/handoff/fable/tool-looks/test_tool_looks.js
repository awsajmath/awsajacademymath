/* Playwright check + screenshots for the tool looks W, X, Y, Z and the index.
   Serve the repo root first:  python3 -m http.server 8793 --bind 127.0.0.1
   then:  node lessons/_kit/handoff/fable/tool-looks/test_tool_looks.js [port]     (SHOTS=0 to skip screenshots)
   Checks, for every option at 1920x1080 and 1366x768, light and dark: every interaction of the three tools
   changes the state it should; window chrome (feedback, A-/A+, dock, close/reopen, theme); no console errors;
   no horizontal page scroll; every visible tool button is at least 56 px and inside the window. */
const path = require('path');
let pw; try { pw = require(process.env.PLAYWRIGHT || 'playwright'); } catch (e) { pw = require('/opt/node-tools/node_modules/playwright'); }
const PORT = process.argv[2] || 8793, BASE = `http://127.0.0.1:${PORT}/lessons/_kit/handoff/fable/tool-looks/`;
const SHOTS = path.join(__dirname, 'screens'), WANT_SHOTS = process.env.SHOTS !== '0';
const SIZES = [[1920, 1080], [1366, 768]], THEMES = ['light', 'dark'];
let fails = 0, checks = 0;
const ok = (c, msg) => { checks++; if (!c) { fails++; console.log('  FAIL', msg); } };
const eq = (a, b, msg) => ok(JSON.stringify(a) === JSON.stringify(b), `${msg}: got ${JSON.stringify(a)}, want ${JSON.stringify(b)}`);

// state of a tool, without the bookkeeping
const st = (p, k) => p.evaluate(k => { const s = TL.states[k]; return JSON.parse(JSON.stringify(s, (key, v) => key === 'start' || key === 'seen' ? undefined : v)); }, k);
const bun = async p => { const s = await st(p, 'bundles'); return [s.h, s.t, s.o]; };
// click / drag at drawing coordinates of the picture
const scr = (p, x, y) => p.evaluate(([x, y]) => { const svg = document.querySelector('.pic-svg svg'), pt = svg.createSVGPoint(); pt.x = x; pt.y = y; const q = pt.matrixTransform(svg.getScreenCTM()); return [q.x, q.y]; }, [x, y]);
const dclick = async (p, x, y) => { const [a, b] = await scr(p, x, y); await p.mouse.click(a, b); await p.waitForTimeout(60); };
const ddrag = async (p, from, to) => {
  const [a, b] = await scr(p, ...from), [c, d] = await scr(p, ...to);
  await p.mouse.move(a, b); await p.mouse.down(); for (let i = 1; i <= 10; i++) await p.mouse.move(a + (c - a) * i / 10, b + (d - b) * i / 10); await p.mouse.up(); await p.waitForTimeout(60);
};
const kp = async (p, str) => { for (const ch of str) await p.click(`.kp [data-k="${ch}"]`); await p.click('.kp [data-k="ok"]'); await p.waitForTimeout(60); };
const tab = async (p, k) => { await p.click(`.pg-tabs [data-tool="${k}"]`); await p.waitForTimeout(120); };

async function layout(p, label) {
  const r = await p.evaluate(() => {
    const out = { scroll: document.documentElement.scrollWidth > innerWidth + 1, small: [], outside: [] };
    const win = document.querySelector('.win:not([hidden])'); if (!win) return out;
    const wr = win.getBoundingClientRect();
    document.querySelectorAll('.win button, .bub button, .kp button').forEach(b => {
      const cs = getComputedStyle(b), r = b.getBoundingClientRect(); if (cs.display === 'none' || cs.visibility === 'hidden' || !r.width) return;
      const name = (b.textContent || b.title || b.className).trim().slice(0, 24);
      if (r.width < 55.5 || r.height < 55.5) out.small.push(`${name} ${Math.round(r.width)}x${Math.round(r.height)}`);
      if (win.contains(b) && (r.left < wr.left - 1 || r.right > wr.right + 1 || r.top < wr.top - 1 || r.bottom > wr.bottom + 1)) out.outside.push(name);
    });
    // the picture must be fully inside the window too
    const pic = win.querySelector('.pic'); if (pic) { const r = pic.getBoundingClientRect(); if (r.bottom > wr.bottom + 1 || r.right > wr.right + 1 || r.height < 120) out.outside.push('picture ' + Math.round(r.height)); }
    return out;
  });
  ok(!r.scroll, `${label}: page scrolls sideways`);
  ok(!r.small.length, `${label}: small buttons ${r.small.join(', ')}`);
  ok(!r.outside.length, `${label}: outside the window ${r.outside.join(', ')}`);
}

async function chrome(p, label) {
  const z = () => p.evaluate(() => getComputedStyle(document.querySelector('.win')).getPropertyValue('--z').trim());
  await p.click('[data-w="zi"]'); eq(await z(), '1.15', label + ' A+');
  await p.click('[data-w="zo"]'); eq(await z(), '1', label + ' A-');
  await p.click('[data-w="dock"]'); ok(await p.evaluate(() => document.querySelector('.stage').classList.contains('docked')), label + ' dock');
  await p.waitForTimeout(150); await layout(p, label + ' docked');
  await p.click('[data-w="dock"]'); ok(!(await p.evaluate(() => document.querySelector('.stage').classList.contains('docked'))), label + ' undock');
  await p.click('[data-w="fb"]'); ok(await p.isVisible('.bub textarea'), label + ' feedback opens');
  await p.fill('.bub textarea', 'Bigger sticks please'); await p.click('.bub .send'); ok(await p.isVisible('.toast'), label + ' feedback thanks');
  await p.click('[data-w="x"]'); ok(await p.isHidden('.win'), label + ' close'); await p.click('.reopen'); ok(await p.isVisible('.win'), label + ' reopen');
  const th = () => p.evaluate(() => document.documentElement.dataset.theme);
  const t0 = await th(); await p.click('.pg [data-theme-btn]'); ok(await th() !== t0, label + ' theme toggles'); await p.click('.pg [data-theme-btn]'); eq(await th(), t0, label + ' theme back');
}

const T = {
  async w(p, L) {
    eq(await bun(p), [2, 6, 10], L + ' start');
    await p.click('.w-step[data-c="o"][data-d="1"]'); eq(await bun(p), [2, 6, 11], L + ' + one');
    await p.click('.w-step[data-c="o"][data-d="-1"]'); eq(await bun(p), [2, 6, 10], L + ' - one');
    await dclick(p, 476, 76); eq(await bun(p), [2, 5, 20], L + ' tap a ten breaks it');
    await ddrag(p, [946, 10], [1228, 140]); eq(await bun(p), [2, 6, 10], L + ' circle 10 ones makes a ten');
    for (let i = 0; i < 4; i++) await p.click('.w-step[data-c="t"][data-d="1"]');
    await ddrag(p, [476, 76], [190, 330]); eq(await bun(p), [3, 0, 10], L + ' drag a ten into the bucket');
    await dclick(p, 123, 160); eq(await bun(p), [2, 10, 10], L + ' tap a hundred breaks it');
    await p.click('.w-val[data-k="n"]'); ok(await p.isHidden('.w-val.q[data-k="n"]'), L + ' reveal number');
    await p.click('.w-val[data-k="n"]'); await kp(p, '264'); eq(await bun(p), [2, 6, 4], L + ' keypad 264');
    await p.click('[data-all]'); eq(await p.locator('.w-val.q').count(), 0, L + ' eye shows all');
    await p.click('[data-all]'); eq(await p.locator('.w-val.q').count(), 4, L + ' eye hides all');
    await p.click('[data-reset]'); eq(await bun(p), [2, 6, 10], L + ' start again');
    await layout(p, L + ' bundles');
    await tab(p, 'grid');
    await dclick(p, 135, 260); eq((await st(p, 'grid')).s, 30, L + ' grid tap strip 3');
    await ddrag(p, [35, 260], [285, 260]); eq((await st(p, 'grid')).s, 60, L + ' grid drag paints');
    await p.click('[data-mode="hundredths"]'); eq((await st(p, 'grid')).mode, 'hundredths', L + ' grid hundredths');
    await p.click('[data-gd="1"]'); eq((await st(p, 'grid')).s, 61, L + ' grid +');
    await p.click('.w-val[data-k="d"]'); await p.click('.w-val[data-k="d"]'); await kp(p, '.45'); eq((await st(p, 'grid')).s, 45, L + ' grid keypad 0.45');
    await layout(p, L + ' grid');
    await tab(p, 'line');
    await p.click('.qbox[data-q="v700"]'); ok((await st(p, 'line')).rev.v700, L + ' line reveal 700');
    await ddrag(p, [550, 230], [844, 230]); { const s = await st(p, 'line'); eq([s.shown, s.jumps[1].b], [2, 800], L + ' line drag a jump'); }
    await p.click('[data-reset]'); await p.click('[data-nj]'); eq((await st(p, 'line')).shown, 2, L + ' line next jump');
    await p.click('.nl-jump[data-jump="1"] .hit'); eq((await st(p, 'line')).jumps.length, 1, L + ' line tap jump removes');
    await dclick(p, 354, 260); eq((await st(p, 'line')).marker, 300, L + ' line marker');
    await p.click('[data-r="step"]'); await kp(p, '200'); eq((await st(p, 'line')).step, 200, L + ' line step 200');
    await layout(p, L + ' line');
  },
  async x(p, L) {
    eq(await bun(p), [2, 6, 10], L + ' start');
    await p.click('[data-a="place"][data-v="h"]'); await p.click('[data-a="brk"]'); eq(await bun(p), [1, 16, 10], L + ' break a hundred');
    await p.click('[data-a="make"]'); eq(await bun(p), [2, 6, 10], L + ' make a hundred');
    await p.click('[data-a="place"][data-v="o"]'); await p.click('[data-a="add"]'); eq(await bun(p), [2, 6, 11], L + ' add a one');
    await p.click('[data-a="sub"]'); eq(await bun(p), [2, 6, 10], L + ' take a one');
    await p.click('[data-a="place"][data-v="t"]'); await p.click('[data-a="make"]'); eq(await bun(p), [2, 7, 0], L + ' make a ten');
    await p.click('[data-a="eye"]'); eq(await p.locator('.x-read .q').count(), 0, L + ' show answer');
    await p.click('[data-a="eye"]'); eq(await p.locator('.x-read .q').count(), 4, L + ' hide answer');
    await p.click('.x-read [data-k="t"]'); eq(await p.locator('.x-read .q').count(), 3, L + ' tap one ?');
    await p.click('.x-chip[data-f="h"]'); await kp(p, '3'); eq(await bun(p), [3, 6, 10], L + ' strip: start with 3 hundreds');
    await dclick(p, 476, 76 + 58); eq(await bun(p), [3, 5, 20], L + ' tap a ten breaks it');
    await p.click('[data-reset]'); eq(await bun(p), [3, 6, 10], L + ' start again');
    await layout(p, L + ' bundles');
    await tab(p, 'grid');
    await p.click('[data-a="mode"][data-v="hundredths"]'); eq((await st(p, 'grid')).mode, 'hundredths', L + ' grid 0.01');
    await p.click('[data-a="add"]'); eq((await st(p, 'grid')).s, 71, L + ' grid shade');
    await p.click('[data-a="sub"]'); eq((await st(p, 'grid')).s, 70, L + ' grid unshade');
    await p.click('[data-a="clr"]'); eq((await st(p, 'grid')).s, 0, L + ' grid clear');
    await dclick(p, 35, 35); eq((await st(p, 'grid')).s, 1, L + ' grid tap a hundredth');
    await p.click('.x-chip[data-f="v"]'); await kp(p, '.3'); { const s = await st(p, 'grid'); eq([s.s, s.mode], [30, 'tenths'], L + ' grid strip start 0.3'); }
    await p.click('[data-a="eye"]'); eq(await p.locator('.x-read .q').count(), 0, L + ' grid show answer');
    await layout(p, L + ' grid');
    await tab(p, 'line');
    await p.click('[data-a="fw"]'); eq((await st(p, 'line')).jumps.slice(-1)[0], { a: 500, b: 600 }, L + ' line jump +100');
    await p.click('[data-a="bk"]'); eq((await st(p, 'line')).jumps.slice(-1)[0], { a: 600, b: 500 }, L + ' line jump -100');
    await p.click('[data-a="undo"]'); eq((await st(p, 'line')).jumps.length, 2, L + ' line undo');
    await p.click('[data-reset]'); await p.click('[data-a="next"]'); eq((await st(p, 'line')).shown, 2, L + ' line next jump');
    await p.click('.x-chip[data-f="jsize"]'); await kp(p, '200'); await p.click('[data-a="fw"]'); eq((await st(p, 'line')).jumps.slice(-1)[0], { a: 700, b: 900 }, L + ' line jump by 200');
    await dclick(p, 158, 260); { const s = await st(p, 'line'); eq([s.marker, s.jumps.length], [100, 0], L + ' line tap 100 starts there'); }
    await p.click('.x-chip[data-f="step"]'); await kp(p, '50'); eq((await st(p, 'line')).step, 50, L + ' line count by 50');
    await layout(p, L + ' line');
  },
  async y(p, L) {
    eq(await bun(p), [2, 6, 10], L + ' start');
    await dclick(p, 476, 76 + 58); ok(await p.isVisible('.y-bub'), L + ' tap a ten opens the bubble');
    await layout(p, L + ' bubble');
    await p.click('.y-bub [data-a="brk"]'); eq(await bun(p), [2, 5, 20], L + ' bubble: break');
    await p.click('.y-bub [data-a="add"]'); eq(await bun(p), [2, 6, 20], L + ' bubble stays: add a ten');
    await p.click('.win-title'); ok(await p.isHidden('.y-bub'), L + ' bubble closes');
    await dclick(p, 1085, 58 + 400); await p.click('.y-bub [data-a="make"]'); eq(await bun(p), [2, 7, 10], L + ' ones bubble: make a ten');
    await p.keyboard.press('Escape');
    await p.click('.y-f [data-k="n"]'); await p.click('.y-f [data-k="n"]'); await kp(p, '135'); eq(await bun(p), [1, 3, 5], L + ' header keypad 135');
    await p.click('.y-eye'); eq(await p.locator('.y-f .q').count(), 0, L + ' eye shows');
    await p.click('.y-eye'); eq(await p.locator('.y-f .q').count(), 4, L + ' eye hides');
    await p.click('.y-reset'); eq(await bun(p), [2, 6, 10], L + ' start again');
    await layout(p, L + ' bundles');
    await tab(p, 'grid');
    await dclick(p, 185, 260); await p.click('.y-bub [data-a="to"]'); eq((await st(p, 'grid')).s, 40, L + ' grid shade up to here');
    await p.click('.y-bub [data-a="cut"]'); eq((await st(p, 'grid')).mode, 'hundredths', L + ' grid cut');
    await p.click('.y-bub [data-a="from"]'); eq((await st(p, 'grid')).s, 39, L + ' grid unshade from here');
    await p.keyboard.press('Escape');
    await p.click('.y-f [data-k="d"]'); await p.click('.y-f [data-k="d"]'); await kp(p, '.5'); eq((await st(p, 'grid')).s, 50, L + ' grid keypad 0.5');
    await layout(p, L + ' grid');
    await tab(p, 'line');
    await dclick(p, 942, 260); await p.click('.y-bub [data-a="jump"]'); eq((await st(p, 'line')).jumps.slice(-1)[0], { a: 500, b: 900 }, L + ' line jump here');
    await p.keyboard.press('Escape');
    await p.click('.nl-jump[data-jump="1"] .hit'); await p.click('.y-bub [data-a="hide"]'); ok(await p.isVisible('.qbox[data-q="j1"]'), L + ' line hide jump size');
    await p.keyboard.press('Escape');
    await p.click('.qbox[data-q="j1"]'); ok(await p.isHidden('.qbox[data-q="j1"]'), L + ' line reveal jump size');
    await dclick(p, 158, 260); await p.click('.y-bub [data-a="hide"]'); ok((await st(p, 'line')).hide[100], L + ' line hide 100');
    await p.keyboard.press('Escape');
    await p.click('.y-set [data-f="step"]'); await kp(p, '200'); eq((await st(p, 'line')).step, 200, L + ' line count by 200');
    await layout(p, L + ' line');
  },
  async z(p, L) {
    eq(await bun(p), [2, 6, 10], L + ' start');
    await dclick(p, 800, 58 + 400); eq(await bun(p), [2, 7, 10], L + ' explore: tap tens adds one');
    await dclick(p, 476, 76 + 58); eq(await bun(p), [2, 6, 10], L + ' explore: tap a ten takes it');
    await p.click('[data-m="make"]'); await p.click('.z-pri'); eq(await bun(p), [2, 7, 0], L + ' make a ten');
    await p.click('[data-m="brk"]'); await dclick(p, 476, 76 + 58); eq(await bun(p), [2, 6, 10], L + ' break mode: tap a ten');
    await p.click('.z-pri'); eq(await bun(p), [2, 5, 20], L + ' break a ten button');
    await p.click('.z-d[data-k="h"]'); await p.click('.z-d[data-k="h"]'); await p.click('.kp [data-d="4"]'); eq(await bun(p), [4, 5, 20], L + ' chart digit picker');
    await p.click('[data-m="explore"]'); await p.click('.z-pri'); eq(await p.locator('.z-d.q').count(), 0, L + ' show the answer');
    await p.click('.z-pri'); eq(await p.locator('.z-d.q').count(), 4, L + ' hide the answer');
    await p.click('.z-again'); eq(await bun(p), [2, 6, 10], L + ' start again');
    await layout(p, L + ' bundles');
    await tab(p, 'grid');
    await p.click('.z-pri'); eq((await st(p, 'grid')).s, 80, L + ' grid shade one more');
    await dclick(p, 35, 260); eq((await st(p, 'grid')).s, 10, L + ' grid tap');
    await ddrag(p, [35, 260], [235, 260]); eq((await st(p, 'grid')).s, 50, L + ' grid drag');
    await p.click('[data-m="split"]'); await p.click('.z-pri'); eq((await st(p, 'grid')).mode, 'hundredths', L + ' grid split');
    await p.click('.z-d[data-k="d2"]'); await p.click('.z-d[data-k="d2"]'); await p.click('.kp [data-d="5"]'); eq((await st(p, 'grid')).s, 55, L + ' grid hundredths digit');
    await p.click('[data-m="explore"]'); await p.click('.z-pri'); eq(await p.locator('.z-d.q').count(), 0, L + ' grid show answer');
    await layout(p, L + ' grid');
    await tab(p, 'line');
    await p.click('.z-pri'); eq((await st(p, 'line')).shown, 2, L + ' line next jump');
    await p.click('.z-pri'); ok((await st(p, 'line')).all, L + ' line show answer');
    await p.click('[data-m="jump"]'); await dclick(p, 942, 260); eq((await st(p, 'line')).jumps.slice(-1)[0], { a: 700, b: 900 }, L + ' line jump to 900');
    await p.click('.z-pri'); eq((await st(p, 'line')).jumps.length, 2, L + ' line undo');
    await p.click('[data-m="hide"]'); await dclick(p, 354, 260); ok((await st(p, 'line')).hide[300], L + ' line hide 300');
    await p.click('.z-pri'); eq((await st(p, 'line')).hide, {}, L + ' line show every number');
    await p.click('.z-d[data-k="j0"]'); if (!(await p.isVisible('.kp'))) await p.click('.z-d[data-k="j0"]'); await kp(p, '400'); eq((await st(p, 'line')).jumps, [{ a: 200, b: 600 }, { a: 600, b: 800 }], L + ' line chart: jump 1 is 400');
    await layout(p, L + ' line');
  },
};

// screenshots: [option, w, h, theme, tool, setup]
const SHOT = [
  ['w', 1920, 'light', 'bundles', async p => { await p.click('.w-val[data-k="t"]'); }],
  ['w', 1366, 'dark', 'line', async p => { await p.click('[data-nj]'); }],
  ['x', 1920, 'light', 'bundles', async p => { await p.click('[data-a="place"][data-v="o"]'); }],
  ['x', 1366, 'dark', 'grid', async p => { await p.click('[data-a="mode"][data-v="hundredths"]'); }],
  ['y', 1920, 'light', 'bundles', async p => { await dclick(p, 476, 76 + 58); }],
  ['y', 1366, 'dark', 'line', async p => { await dclick(p, 942, 260); }],
  ['z', 1920, 'light', 'bundles', async p => { await p.click('[data-m="make"]'); await p.click('.z-d[data-k="n"]'); }],
  ['z', 1366, 'dark', 'grid', async p => { await p.click('[data-m="split"]'); await p.click('.z-pri'); }],
  ['w', 1920, 'dark', 'grid', async p => { await p.click('.w-val[data-k="d"]'); await p.click('.w-val[data-k="d"]'); }],
  ['z', 1366, 'light', 'line', async p => { await p.click('.z-pri'); }],
];

(async () => {
  const b = await pw.chromium.launch();
  for (const [W, H] of SIZES) for (const theme of THEMES) for (const o of ['w', 'x', 'y', 'z']) {
    const L = `${o.toUpperCase()} ${W}x${H} ${theme}`;
    const p = await b.newPage({ viewport: { width: W, height: H } });
    const errs = []; p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('pageerror', e => errs.push(e.message));
    await p.goto(`${BASE}${o}.html?theme=${theme}`); await p.waitForFunction(() => document.body.classList.contains('ready')); await p.waitForTimeout(200);
    eq(await p.evaluate(() => document.documentElement.dataset.theme), theme, L + ' theme from the address');
    await layout(p, L + ' first view');
    await chrome(p, L);
    await T[o](p, L);
    ok(!errs.length, `${L}: console errors ${errs.join(' | ')}`);
    await p.close();
    console.log(`${L}: done`);
  }
  // index: switcher, theme reaches the option, "today" picture
  for (const [W, H] of SIZES) {
    const p = await b.newPage({ viewport: { width: W, height: H } });
    const errs = []; p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('pageerror', e => errs.push(e.message));
    await p.goto(`${BASE}index.html?theme=light`); await p.waitForTimeout(400);
    for (const o of ['x', 'y', 'z', 'w']) {
      await p.click(`[data-o="${o}"]`); await p.waitForTimeout(500);
      const f = p.frame({ url: new RegExp(`/${o}\\.html`) }); ok(!!f, `index ${W}: option ${o} loads`);
      if (f) { await f.waitForFunction(() => document.body.classList.contains('ready')); ok(await f.isVisible('.win'), `index ${W}: option ${o} shows a window`); }
      ok((await p.textContent('#info h2')).startsWith(o.toUpperCase()), `index ${W}: info for ${o}`);
    }
    await p.click('.top [data-theme-btn]'); await p.waitForTimeout(200);
    const f = p.frame({ url: /\/w\.html/ }); eq(await f.evaluate(() => document.documentElement.dataset.theme), 'dark', `index ${W}: theme reaches the option`);
    await p.click('[data-o="now"]'); await p.waitForTimeout(300);
    ok(await p.evaluate(() => { const i = document.querySelector('.now img'); return i && i.complete && i.naturalWidth > 100; }), `index ${W}: today picture`);
    ok(!(await p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1)), `index ${W}: no sideways scroll`);
    ok(!errs.length, `index ${W}: console errors ${errs.join(' | ')}`);
    if (WANT_SHOTS) { await p.click(`[data-o="${W === 1920 ? 'y' : 'z'}"]`); await p.waitForTimeout(700); await p.screenshot({ path: path.join(SHOTS, `index-${W}-${W === 1920 ? 'dark' : 'dark'}.jpg`), type: 'jpeg', quality: 70 }); }
    await p.close();
  }
  if (WANT_SHOTS) for (const [o, W, theme, tool, setup] of SHOT) {
    const H = W === 1920 ? 1080 : 768;
    const p = await b.newPage({ viewport: { width: W, height: H } });
    await p.goto(`${BASE}${o}.html?theme=${theme}&tool=${tool}`); await p.waitForFunction(() => document.body.classList.contains('ready')); await p.waitForTimeout(250);
    await setup(p); await p.waitForTimeout(500);
    await p.screenshot({ path: path.join(SHOTS, `${o.toUpperCase()}-${W}-${tool}-${theme}.jpg`), type: 'jpeg', quality: 70 });
    await p.close();
  }
  await b.close();
  console.log(`\n${checks - fails}/${checks} checks passed${fails ? `, ${fails} FAILED` : ''}`);
  process.exit(fails ? 1 : 0);
})();
