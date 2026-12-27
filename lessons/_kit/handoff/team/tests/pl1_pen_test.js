/* pl1 pen checks (PLAYER.md 15): touch emulation at 1920x1080 and 3840x2160. node pl1_pen_test.js [port]
   The old layout's floating pen palette, so the address asks for it. The pens teachers have: pen_bar_test.js, pen_wand_touch_test.js. */
require('./teacher_view.js');
const { chromium } = require('playwright');
const path = require('path');
const PORT = process.argv[2] || 8770, OUT = path.join(__dirname, '..', 'qa', 'pl1') + '/';
let fails = 0; const ok = (c, m) => { if (!c) { fails++; console.log('FAIL', m); } else console.log('ok  ', m); };
(async () => {
  const b = await chromium.launch();
  for (const [W, H] of [[1920, 1080], [3840, 2160]]) {
    const ctx = await b.newContext({ viewport: { width: W, height: H }, hasTouch: true, isMobile: false });
    const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.goto(`http://localhost:${PORT}/lessons/g4-multiples/index.html?layout=classic&bar=full#slide=8`); await p.waitForTimeout(900);
    await p.evaluate(() => { localStorage.clear(); });
    const cdp = await ctx.newCDPSession(p);
    const touch = async (type, pts) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints: pts.map((q, i) => ({ x: q[0], y: q[1], id: q[2] == null ? i : q[2], radiusX: q[3] || 4, radiusY: q[3] || 4 })) });
    const st = () => p.evaluate(() => { const L = JSON.parse(localStorage.getItem('lesson:G4_Multiples:ink') || '{}'); const s = L[7] || []; return { n: s.length, pts: s.map(x => x.p.length), w: s.map(x => x.w) }; });
    const R = await p.evaluate(() => { const r = document.getElementById('ink').getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height, cw: document.getElementById('ink').width, dpr: devicePixelRatio, pal: getComputedStyle(document.getElementById('penpal')).display }; });
    ok(R.pal !== 'none', `${W}: pen palette shown on a touch screen`);
    // palette buttons >= 56 px
    await p.tap('#penpal button[data-p="pen"]'); await p.waitForTimeout(200);
    const sz = await p.evaluate(() => [...document.querySelectorAll('#penpal button')].filter(b => b.offsetWidth).map(b => Math.min(b.offsetWidth, b.offsetHeight)));
    ok(sz.length >= 12 && Math.min(...sz) >= 56, `${W}: ${sz.length} palette buttons, smallest ${Math.min(...sz)} px`);
    const R2 = await p.evaluate(() => { const c = document.getElementById('ink'), r = c.getBoundingClientRect(); return { cw: c.width, rw: r.width, ta: getComputedStyle(c).touchAction }; });
    ok(R2.cw >= Math.round(R2.rw) - 2, `${W}: ink canvas ${R2.cw} px backing for ${Math.round(R2.rw)} px on screen (sharp)`);
    ok(R2.ta === 'none', `${W}: canvas touch-action none while drawing`);
    const X = f => R.x + R.w * f, Y = f => R.y + R.h * f;
    // 1. a finger stroke
    await touch('touchStart', [[X(.2), Y(.3)]]); for (let i = 1; i <= 20; i++) await touch('touchMove', [[X(.2 + i * .01), Y(.3 + i * .005)]]); await touch('touchEnd', []);
    await p.waitForTimeout(100); let s = await st(); ok(s.n === 1 && s.pts[0] > 10, `${W}: finger draws a line (${JSON.stringify(s)})`);
    // 2. palm: a second finger while drawing does not draw
    await touch('touchStart', [[X(.2), Y(.6), 0]]); for (let i = 1; i <= 15; i++) await touch('touchMove', [[X(.2 + i * .01), Y(.6), 0]]);
    await touch('touchMove', [[X(.35), Y(.6), 0], [X(.6), Y(.8), 1, 30]]); for (let i = 1; i <= 10; i++) await touch('touchMove', [[X(.35 + i * .005), Y(.6), 0], [X(.6 + i * .01), Y(.8), 1, 30]]);
    await touch('touchEnd', []); await p.waitForTimeout(100);
    s = await st(); ok(s.n === 2, `${W}: second touch while drawing ignored (strokes ${s.n})`);
    // 3. a big contact patch (palm) is ignored
    await touch('touchStart', [[X(.5), Y(.5), 0, 45]]); for (let i = 1; i <= 8; i++) await touch('touchMove', [[X(.5 + i * .01), Y(.5), 0, 45]]); await touch('touchEnd', []);
    await p.waitForTimeout(100); s = await st(); ok(s.n === 2, `${W}: palm-sized contact ignored (strokes ${s.n})`);
    // 4. no page scroll or zoom while drawing
    const sc = await p.evaluate(() => [scrollX, scrollY, visualViewport ? visualViewport.scale : 1]); ok(sc[0] === 0 && sc[1] === 0 && sc[2] === 1, `${W}: page did not scroll or zoom ${sc}`);
    // 5. undo, eraser, clear from the palette
    await p.tap('#penpal button[data-p="undo"]'); await p.waitForTimeout(100); s = await st(); ok(s.n === 1, `${W}: undo (strokes ${s.n})`);
    await p.tap('#penpal button[data-p="eraser"]'); await touch('touchStart', [[X(.25), Y(.325)]]); await touch('touchMove', [[X(.26), Y(.33)]]); await touch('touchEnd', []);
    await p.waitForTimeout(100); s = await st(); ok(s.n === 0, `${W}: eraser removes the stroke (strokes ${s.n})`);
    // 6. mouse stroke, thick default
    await p.tap('#penpal button[data-p="pen"]');
    await p.mouse.move(X(.3), Y(.75)); await p.mouse.down(); for (let i = 1; i <= 10; i++) await p.mouse.move(X(.3 + i * .02), Y(.75 - i * .01)); await p.mouse.up();
    await touch('touchStart', [[X(.3), Y(.85)]]); for (let i = 1; i <= 20; i++) await touch('touchMove', [[X(.3 + i * .015), Y(.85 + Math.sin(i / 3) * .03)]]); await touch('touchEnd', []);
    await p.waitForTimeout(150); s = await st(); ok(s.n === 2 && s.w[0] >= 8, `${W}: mouse and finger strokes, default width ${s.w[0]}`);
    // 7. resize keeps the ink
    await p.setViewportSize({ width: Math.round(W * .7), height: Math.round(H * .7) }); await p.waitForTimeout(300);
    const px = await p.evaluate(() => { const c = document.getElementById('ink'), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 3; i < d.length; i += 4) if (d[i] > 0) n++; return { n, cw: c.width }; });
    s = await st(); ok(s.n === 2 && px.n > 500, `${W}: ink kept after resize (strokes ${s.n}, ${px.n} inked px on a ${px.cw} px canvas)`);
    await p.setViewportSize({ width: W, height: H }); await p.waitForTimeout(300);
    await p.screenshot({ path: OUT + `pen_touch_${W}.png`, scale: 'css' });
    ok(!errs.length, `${W}: no page errors ${errs}`);
    await ctx.close();
  }
  await b.close(); console.log(fails ? fails + ' FAIL' : 'all pass'); process.exit(fails ? 1 : 0);
})();
