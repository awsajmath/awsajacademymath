/* Playwright check + screenshots for the tool looks W, X, Y, Z, WY (the chosen "Touch + Context") and the index.
   Serve the repo root first:  python3 -m http.server 8793 --bind 127.0.0.1
   then:  node lessons/_kit/handoff/fable/tool-looks/test_tool_looks.js [port]     (SHOTS=0 to skip screenshots;
          OPTS=wy,index to run only some options, e.g. OPTS=wy SHOTS=1 for the WY checks and the wy-*.jpg shots)
   WY also checks: gestures + bubbles (with hints), recolour (bubble and 🪄), header keypad / digit picker, 👁, undo,
   keyboard, the ? help (steps, teacher tips, Show me), ink on the tool, and the first-time coach marks.
   Checks, for every option at 1920x1080 and 1366x768, light and dark: every interaction of the three tools
   changes the state it should; window chrome (feedback, A-/A+, dock, close/reopen, theme); no console errors;
   no horizontal page scroll; every visible tool button is at least 56 px and inside the window. */
const path = require('path');
let pw; try { pw = require(process.env.PLAYWRIGHT || 'playwright'); } catch (e) { pw = require('/opt/node-tools/node_modules/playwright'); }
const PORT = process.argv[2] || 8793, BASE = `http://127.0.0.1:${PORT}/lessons/_kit/handoff/fable/tool-looks/`;
const SHOTS = path.join(__dirname, 'screens'), WANT_SHOTS = process.env.SHOTS !== '0';
const SIZES = [[1920, 1080], [1366, 768]], THEMES = ['light', 'dark'];
const OPTS = (process.env.OPTS || 'w,x,y,z,wy,index').split(',');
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
  async wy(p, L) {
    const S = k => st(p, k), col = async () => (await S('bundles')).col;
    eq(await bun(p), [2, 6, 10], L + ' start');
    await p.click('.wy-step[data-c="o"][data-d="1"]'); eq(await bun(p), [2, 6, 11], L + ' + one');
    await p.click('[data-t="undo"]'); eq(await bun(p), [2, 6, 10], L + ' undo');
    await dclick(p, 476, 76); ok(await p.isVisible('.wy-bub'), L + ' tap a ten opens the bubble');
    ok(await p.locator('.wy-bub .wy-act small').count() >= 3, L + ' every bubble action has a 1-line hint');
    await layout(p, L + ' bubble');
    await p.click('.wy-bub [data-a="brk"]'); eq(await bun(p), [2, 5, 20], L + ' bubble: break');
    await p.click('.wy-bub [data-a="brk"]'); eq(await bun(p), [2, 4, 30], L + ' bubble stays open: break again');
    await p.keyboard.press('Escape'); ok(await p.isHidden('.wy-bub'), L + ' Escape closes the bubble');
    await ddrag(p, [946, 10], [1228, 140]); eq(await bun(p), [2, 5, 20], L + ' gesture: circle 10 ones makes a ten');
    await ddrag(p, [476, 76], [1085, 300]); eq(await bun(p), [2, 4, 30], L + ' gesture: drag a ten to the ones breaks it');
    await p.click('[data-t="undo"]'); eq(await bun(p), [2, 5, 20], L + ' undo the drag');
    // recolour: bubble Colour, the colour follows the part when it breaks
    await dclick(p, 476, 76); await p.click('.wy-bub [data-a="col"]'); ok(await p.isVisible('.wy-sw'), L + ' colour swatches');
    await layout(p, L + ' swatches');
    await p.click('.wy-sw [data-c="#E53935"]'); eq((await col()).t[0], '#E53935', L + ' colour a ten red');
    ok(await p.evaluate(() => document.querySelector('.it[data-it="t"][data-k="0"] .st-stick').style.fill !== ''), L + ' the ten is drawn in red');
    await p.click('.wy-bub [data-a="brk"]'); { const c = await col(); ok(c.o.slice(-10).every(x => x === '#E53935') && c.t[0] !== '#E53935', L + ' a red ten breaks into 10 red ones'); }
    await p.keyboard.press('Escape');
    await ddrag(p, [950, 10], [1050, 140]); ok((await p.textContent('.wy-bub .wy-bt')).startsWith('4 ones'), L + ' circle 4 ones: group bubble');
    await p.click('.wy-bub [data-a="col"]'); await p.click('.wy-sw [data-c="#1E88E5"]'); eq((await col()).o.slice(0, 5), ['#1E88E5', '#1E88E5', '#1E88E5', '#1E88E5', null], L + ' colour the circled group');
    await p.keyboard.press('Escape');
    // header fields: ? until shown, then the keypad / digit picker
    await p.click('.wy-f [data-k="t"]'); await p.click('.wy-f [data-k="t"]'); await kp(p, '12'); eq((await S('bundles')).t, 12, L + ' tens keypad 12');
    await ddrag(p, [476, 76], [190, 330]); eq(await bun(p), [3, 2, 30], L + ' gesture: drag a ten into the bucket');
    await p.click('.wy-f [data-k="h"]'); await p.click('.wy-f [data-k="h"]'); await p.click('.kp [data-d="4"]'); eq((await S('bundles')).h, 4, L + ' hundreds digit picker');
    await p.click('.wy-f [data-k="n"]'); await p.click('.wy-f [data-k="n"]'); await kp(p, '264'); eq(await bun(p), [2, 6, 4], L + ' number keypad 264');
    const q0 = await p.locator('.wy-f .q').count();
    await p.click('[data-t="eye"]'); eq(await p.locator('.wy-f .q').count(), 0, L + ' 👁 shows every answer');
    await p.click('[data-t="eye"]'); eq(await p.locator('.wy-f .q').count(), q0, L + ' 👁 hides them again (back to where the class was)');
    await p.click('[data-t="reset"]'); eq(await bun(p), [2, 6, 10], L + ' start again'); ok((await col()).t.every(x => !x), L + ' start again clears colours');
    await p.focus('.it[data-it="t"][data-k="1"]'); await p.keyboard.press('Enter'); ok(await p.isVisible('.wy-bub'), L + ' keyboard: Enter on a part opens its bubble');
    await p.keyboard.press('Escape');
    await layout(p, L + ' bundles');
    await tab(p, 'grid');
    await ddrag(p, [35, 260], [285, 260]); eq((await S('grid')).s, 60, L + ' grid: drag paints');
    await dclick(p, 185, 260); ok(await p.isVisible('.wy-bub'), L + ' grid: tap opens the bubble');
    await p.click('.wy-bub [data-a="to"]'); eq((await S('grid')).s, 40, L + ' grid: shade up to here');
    await p.click('.wy-bub [data-a="col"]'); await p.click('.wy-sw [data-c="#E53935"]');
    { const c = (await S('grid')).col; eq([Object.keys(c).length, c[30], c[39]], [10, '#E53935', '#E53935'], L + ' grid: colour a tenth red'); }
    await p.keyboard.press('Escape');
    await dclick(p, 335, 260); await p.click('.wy-bub [data-a="col"]'); await p.click('.wy-sw [data-c="#1E88E5"]'); eq((await S('grid')).col[65], '#1E88E5', L + ' grid: second colour');
    await p.keyboard.press('Escape');
    await p.click('[data-mode="hundredths"]'); eq((await S('grid')).mode, 'hundredths', L + ' grid: hundredths');
    eq(await p.locator('.wy-cf').count(), 20, L + ' grid: colours survive the switch to hundredths');
    await p.click('[data-t="undo"]'); eq((await S('grid')).mode, 'tenths', L + ' grid: undo the switch');
    await p.click('.wy-f [data-k="d"]'); await p.click('.wy-f [data-k="d"]'); await kp(p, '.45'); { const s = await S('grid'); eq([s.s, s.mode], [45, 'hundredths'], L + ' grid: keypad 0.45'); }
    await layout(p, L + ' grid');
    await tab(p, 'line');
    await ddrag(p, [550, 230], [844, 230]); { const s = await S('line'); eq([s.shown, s.jumps[1].b], [2, 800], L + ' line: drag a jump'); }
    await dclick(p, 942, 260); await p.click('.wy-bub [data-a="jump"]'); eq((await S('line')).jumps.slice(-1)[0], { a: 800, b: 900 }, L + ' line: bubble jump here');
    await p.keyboard.press('Escape');
    await p.click('.nl-jump[data-jump="0"] .hit'); await p.click('.wy-bub [data-a="col"]'); await p.click('.wy-sw [data-c="#43A047"]');
    eq((await S('line')).col.j0, '#43A047', L + ' line: colour a jump');
    await p.keyboard.press('Escape');
    await p.click('.nl-jump[data-jump="1"] .hit'); await p.click('.wy-bub [data-a="hide"]'); ok(await p.isVisible('.qbox[data-q="j1"]'), L + ' line: hide a jump size');
    await p.keyboard.press('Escape');
    await p.click('.qbox[data-q="j1"]'); ok(await p.isHidden('.qbox[data-q="j1"]'), L + ' line: tap ? shows it');
    await dclick(p, 158, 260); await p.click('.wy-bub [data-a="hide"]'); ok((await S('line')).hide[100], L + ' line: hide 100');
    await p.keyboard.press('Escape');
    await p.click('[data-f="step"]'); await kp(p, '200'); eq((await S('line')).step, 200, L + ' line: count by 200');
    await layout(p, L + ' line');
    await wyHelpInk(p, L);
  },
};

// WY: help popover (steps, teacher tips, Show me), every Show me target exists, ink on the tool, 🪄 colour parts
async function wyHelpInk(p, L) {
  await tab(p, 'bundles');
  const s0 = await bun(p), step = () => p.evaluate(() => (document.querySelector('.wy-help') || {}).dataset.step);
  await p.click('[data-w="help"]'); ok(await p.isVisible('.wy-help'), L + ' ? opens the help'); eq(await step(), '0', L + ' help starts at step 1');
  ok((await p.textContent('.wy-say')).length > 20, L + ' help step has words'); ok(await p.isVisible('.wy-demo svg'), L + ' help step has a demo');
  await layout(p, L + ' help');
  await p.click('[data-h="next"]'); eq(await step(), '1', L + ' help next'); await p.click('[data-h="back"]'); eq(await step(), '0', L + ' help back');
  await p.click('[data-ht="teach"]'); ok(await p.locator('.wy-tips li').count() >= 3, L + ' teacher tips'); await p.click('[data-ht="use"]');
  await p.click('[data-h="next"]'); await p.click('[data-h="next"]'); eq(await step(), '2', L + ' help step 3');
  await p.click('[data-h="show"]'); await p.waitForSelector('.wy-hand', { timeout: 1500 }); ok(await p.isVisible('.wy-trail'), L + ' Show me plays a ghost finger');
  eq(await bun(p), s0, L + ' Show me does not change the tool');
  await p.waitForSelector('.wy-hand', { state: 'detached', timeout: 6000 }); await p.waitForSelector('.wy-help', { timeout: 2000 });
  eq(await step(), '2', L + ' help comes back at the same step');
  await p.keyboard.press('Escape');
  for (const k of ['bundles', 'grid', 'line']) {
    await tab(p, k);
    const bad = await p.evaluate(() => TL.wyDefs[TL.wy.k].help.map((st, i) => { const r = st.show(TL.wy); return r && r.pts.length && r.pts.every(Boolean) ? -1 : i; }).filter(i => i >= 0));
    eq(bad, [], `${L} ${k}: every help step has a Show me target`);
  }
  await tab(p, 'bundles');
  // ink: ✎ swaps the header for the ink bar; strokes are in the drawing's units and do not move the tool
  await p.click('[data-w="ink"]'); ok(await p.isVisible('.wy-inkbar') && await p.isHidden('.wy-vals'), L + ' ✎ shows the ink bar');
  await layout(p, L + ' ink bar');
  await ddrag(p, [600, 400], [800, 450]); eq((await st(p, 'bundles')).ink.length, 1, L + ' pen draws on the tool'); eq(await bun(p), s0, L + ' drawing does not move the bundles');
  const box = () => p.evaluate(() => { const a = document.querySelector('.wy-ink path').getBoundingClientRect(), s = document.querySelector('.wy-svg svg').getBoundingClientRect(); return [(a.left - s.left) / s.width, (a.top - s.top) / s.height].map(n => Math.round(n * 100)); });
  const b1 = await box(); await p.click('[data-w="zi"]'); await p.waitForTimeout(150); eq(await box(), b1, L + ' ink scales with the tool (A+)'); await p.click('[data-w="zo"]');
  await p.click('[data-ink="magic"]'); await dclick(p, 600, 76); eq((await st(p, 'bundles')).col.t[1], '#E53935', L + ' 🪄 colours a tool part');
  await p.click('[data-ink="eraser"]'); await ddrag(p, [600, 400], [800, 450]); eq((await st(p, 'bundles')).ink.length, 0, L + ' eraser');
  await p.click('[data-ink="hi"]'); await ddrag(p, [600, 420], [800, 420]); eq((await st(p, 'bundles')).ink[0].t, 'hi', L + ' highlighter');
  await p.click('[data-ink="done"]'); ok(await p.isHidden('.wy-inkbar') && await p.isVisible('.wy-vals'), L + ' Done returns to the tool');
  await dclick(p, 476, 76); ok(await p.isVisible('.wy-bub'), L + ' pointer mode: taps reach the tool again'); await p.keyboard.press('Escape');
  await tab(p, 'grid'); await tab(p, 'bundles'); eq(await p.locator('.wy-ink path').count(), 1, L + ' ink is kept when the tool comes back');
  await p.click('[data-w="x"]'); await p.click('.reopen'); eq((await st(p, 'bundles')).ink.length, 0, L + ' ✕ clears the tool\'s ink');
  await tab(p, 'grid'); await p.click('[data-t="reset"]');
  await p.click('[data-w="ink"]'); await p.click('[data-ink="magic"]'); await ddrag(p, [35, 260], [135, 260]);
  eq(Object.keys((await st(p, 'grid')).col).length, 30, L + ' 🪄 drag colours 3 tenths');
  await p.click('[data-ink="done"]');
}

// first-time coach marks: one at a time, remembered per tool, reset from the help
async function coachTest(b, W, H) {
  const L = `WY ${W}x${H} coach`;
  const p = await b.newPage({ viewport: { width: W, height: H } });
  const errs = []; p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('pageerror', e => errs.push(e.message));
  await p.goto(`${BASE}wy.html?theme=light`); await p.waitForFunction(() => document.body.classList.contains('ready'));
  await p.waitForSelector('.wy-coach', { timeout: 3000 }); ok((await p.textContent('.wy-coach')).includes('Tip 1 of 3'), L + ' first tip');
  ok(await p.isVisible('.wy-ring'), L + ' the tip rings its target');
  const cb = await p.evaluate(() => [...document.querySelectorAll('.wy-coach button')].every(b => b.offsetHeight >= 56 && b.offsetWidth >= 56));
  ok(cb, L + ' tip buttons are 56 px');
  await p.click('.wy-coach [data-c="ok"]'); ok((await p.textContent('.wy-coach')).includes('Tip 2 of 3'), L + ' one tip at a time');
  await p.click('.wy-coach [data-c="ok"]'); await p.click('.wy-coach [data-c="ok"]'); eq(await p.locator('.wy-coach').count(), 0, L + ' tips done');
  eq(await p.evaluate(() => localStorage.getItem('wy:coach:bundles')), '1', L + ' remembered');
  await p.reload(); await p.waitForFunction(() => document.body.classList.contains('ready')); await p.waitForTimeout(700);
  eq(await p.locator('.wy-coach').count(), 0, L + ' not shown again');
  await tab(p, 'grid'); await p.waitForSelector('.wy-coach', { timeout: 3000 }); ok(true, L + ' each tool has its own tips');
  await p.click('.wy-coach [data-c="skip"]'); eq(await p.locator('.wy-coach').count(), 0, L + ' skip tips');
  await tab(p, 'bundles'); await p.waitForTimeout(600); eq(await p.locator('.wy-coach').count(), 0, L + ' bundles tips stay done');
  await p.click('[data-w="help"]'); await p.click('[data-ht="teach"]'); await p.click('[data-h="again"]');
  await p.waitForSelector('.wy-coach', { timeout: 2000 }); ok((await p.textContent('.wy-coach')).includes('Tip 1 of 3'), L + ' tips can be reset');
  ok(!errs.length, `${L}: console errors ${errs.join(' | ')}`);
  await p.close(); console.log(`${L}: done`);
}

// WY screenshots: [name, width, theme, tool, coach, setup]
const ell = async (p, cx, cy, rx, ry) => { const pts = []; for (let i = 0; i <= 28; i++) { const a = i / 28 * 2 * Math.PI; pts.push(await scr(p, cx + rx * Math.cos(a), cy + ry * Math.sin(a))); } await p.mouse.move(...pts[0]); await p.mouse.down(); for (const q of pts.slice(1)) await p.mouse.move(...q); await p.mouse.up(); };
const WYSHOT = [
  ['wy-1920-bundles-help', 1920, 'light', 'bundles', false, async p => { await p.click('[data-w="help"]'); await p.click('[data-h="next"]'); await p.click('[data-h="next"]'); }],
  ['wy-1920-grid-bubble', 1920, 'light', 'grid', false, async p => { await p.click('.wy-f [data-k="d"]'); await dclick(p, 185, 260); }],
  ['wy-1366-line-coach', 1366, 'light', 'line', true, async p => { await p.waitForSelector('.wy-coach'); }],
  ['wy-1366-dark-bundles', 1366, 'dark', 'bundles', false, async p => { await p.click('.wy-f [data-k="t"]'); await dclick(p, 476, 210); }],
  ['wy-1920-recolor', 1920, 'light', 'grid', false, async p => {
    await p.click('[data-w="ink"]'); await p.click('[data-ink="magic"]'); await ddrag(p, [35, 260], [135, 260]);
    await p.click('[data-ink="c"]'); await p.click('.wy-sw [data-c="#1E88E5"]'); await ddrag(p, [185, 260], [335, 260]); await p.click('[data-ink="done"]');
    await p.click('.wy-f [data-k="d"]'); await dclick(p, 385, 260); await p.click('.wy-bub [data-a="col"]');
  }],
  ['wy-1366-ink-on-tool', 1366, 'light', 'bundles', false, async p => {
    await p.click('[data-w="ink"]'); await p.click('[data-ink="c"]'); await p.click('.wy-sw [data-c="#E53935"]'); await ell(p, 1085, 78, 132, 74);
    await p.click('[data-ink="hi"]'); await p.click('[data-ink="c"]'); await p.click('.wy-sw [data-c="#FDD835"]'); await ddrag(p, [470, 300], [860, 300]);
    await p.click('[data-ink="pen"]'); await p.click('[data-ink="c"]'); await p.click('.wy-sw [data-c="ink"]'); await ddrag(p, [1085, 200], [1085, 420]);
  }],
];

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
  for (const [W, H] of SIZES) for (const theme of THEMES) for (const o of ['w', 'x', 'y', 'z', 'wy'].filter(o => OPTS.includes(o))) {
    const L = `${o.toUpperCase()} ${W}x${H} ${theme}`;
    const p = await b.newPage({ viewport: { width: W, height: H } });
    const errs = []; p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('pageerror', e => errs.push(e.message));
    await p.goto(`${BASE}${o}.html?theme=${theme}${o === 'wy' ? '&coach=0' : ''}`); await p.waitForFunction(() => document.body.classList.contains('ready')); await p.waitForTimeout(200);
    eq(await p.evaluate(() => document.documentElement.dataset.theme), theme, L + ' theme from the address');
    await layout(p, L + ' first view');
    await chrome(p, L);
    await T[o](p, L);
    ok(!errs.length, `${L}: console errors ${errs.join(' | ')}`);
    await p.close();
    console.log(`${L}: done`);
  }
  if (OPTS.includes('wy')) for (const [W, H] of SIZES) await coachTest(b, W, H);
  // index: switcher, theme reaches the option, "today" picture
  if (OPTS.includes('index')) for (const [W, H] of SIZES) {
    const p = await b.newPage({ viewport: { width: W, height: H } });
    const errs = []; p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('pageerror', e => errs.push(e.message));
    await p.goto(`${BASE}index.html?theme=light`); await p.waitForTimeout(400);
    for (const o of ['x', 'y', 'z', 'wy', 'w']) {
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
    if (WANT_SHOTS) { await p.click(`[data-o="${W === 1920 ? 'wy' : 'z'}"]`); await p.waitForTimeout(700); await p.screenshot({ path: path.join(SHOTS, `index-${W}-${W === 1920 ? 'dark' : 'dark'}.jpg`), type: 'jpeg', quality: 70 }); }
    await p.close();
  }
  if (WANT_SHOTS) for (const [o, W, theme, tool, setup] of SHOT.filter(x => OPTS.includes(x[0]))) {
    const H = W === 1920 ? 1080 : 768;
    const p = await b.newPage({ viewport: { width: W, height: H } });
    await p.goto(`${BASE}${o}.html?theme=${theme}&tool=${tool}`); await p.waitForFunction(() => document.body.classList.contains('ready')); await p.waitForTimeout(250);
    await setup(p); await p.waitForTimeout(500);
    await p.screenshot({ path: path.join(SHOTS, `${o.toUpperCase()}-${W}-${tool}-${theme}.jpg`), type: 'jpeg', quality: 70 });
    await p.close();
  }
  if (WANT_SHOTS && OPTS.includes('wy')) for (const [name, W, theme, tool, coach, setup] of WYSHOT) {
    const H = W === 1920 ? 1080 : 768;
    const p = await b.newPage({ viewport: { width: W, height: H } });
    await p.goto(`${BASE}wy.html?theme=${theme}&tool=${tool}${coach ? '' : '&coach=0'}`); await p.waitForFunction(() => document.body.classList.contains('ready')); await p.waitForTimeout(300);
    await setup(p); await p.waitForTimeout(900);
    await p.screenshot({ path: path.join(SHOTS, `${name}.jpg`), type: 'jpeg', quality: 70 });
    await p.close();
  }
  await b.close();
  console.log(`\n${checks - fails}/${checks} checks passed${fails ? `, ${fails} FAILED` : ''}`);
  process.exit(fails ? 1 : 0);
})();
