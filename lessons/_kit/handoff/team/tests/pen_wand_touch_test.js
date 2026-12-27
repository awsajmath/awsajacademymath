/* Pen lag and Magic wand on a touch board (Tim, 14 Dec feedback items 5 and 6; lessons/player/player.js bindInk,
   drawInkFill, inkMaskOf; magic.js taps; magic.css touch-action).
   - Magic wand, light finger taps (touch events through CDP): a tap that drifts 0, 12 or 24 px while it touches colours
     the shape (before: a drift of about 20 px made the browser cancel the touch as a scroll, so nothing happened);
     a 60 px drag colours nothing
   - Magic wand, a finger tap that just misses a shape (12 px outside its edge) colours it (touch); a mouse click there
     does not
   - Pen: one light tap leaves a dot; a stroke draws
   - Pen shapes filled with Magic color stay filled while the highlighter draws and after it; a stroke far from a fill
     does not make it work its area out again; rubbing out the shape's line hides its fill and Undo brings both back
   - Speed: 8 filled pen shapes, then a highlighter stroke: no long tasks (over 50 ms) while it draws (before: one on
     every frame)
     python3 -m http.server PORT (repo root)   then   node lessons/_kit/handoff/team/tests/pen_wand_touch_test.js PORT */
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8773);
const BASE = `http://127.0.0.1:${PORT}/`;
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) { passes++; console.log('ok  ', m); } else { fails++; console.log('  FAIL', m); } };
const wait = ms => new Promise(r => setTimeout(r, ms));
const LESSON = 'g3-understand-improper-fractions';

async function open(b) {
  const ctx = await b.newContext({ viewport: { width: 1600, height: 900 }, hasTouch: true });
  const p = await ctx.newPage(); p.errs = [];
  p.on('pageerror', e => p.errs.push(String(e)));
  await p.goto(`${BASE}lessons/${LESSON}/index.html?layout=aplus&bar=simple`, { waitUntil: 'load' });
  await p.waitForFunction(() => window.AwsajPlayer && window.AwsajMagic, null, { timeout: 20000 }).catch(() => { });
  await wait(1200);
  p.cdp = await ctx.newCDPSession(p);
  p.T = (type, x, y) => p.cdp.send('Input.dispatchTouchEvent', { type, touchPoints: type === 'touchEnd' ? [] : [{ x, y, radiusX: 6, radiusY: 6 }] });
  return p;
}
// a light finger tap that drifts (dx, dy) while it touches
async function lightTap(p, x, y, dx, dy) {
  await p.T('touchStart', x, y);
  for (let k = 1; k <= 4; k++) { await wait(20); await p.T('touchMove', x + dx * k / 4, y + dy * k / 4); }
  await wait(20); await p.T('touchEnd'); await wait(500);
}
async function stroke(p, pts) {
  await p.T('touchStart', pts[0][0], pts[0][1]);
  for (const q of pts.slice(1)) await p.T('touchMove', q[0], q[1]);
  await p.T('touchEnd'); await wait(60);
}
const circle = (cx, cy, r) => Array.from({ length: 41 }, (_, k) => [cx + r * Math.cos(k / 40 * 6.4), cy + r * Math.sin(k / 40 * 6.4)]);
// the ink canvas's colour under a screen point
const inkAt = (p, x, y) => p.evaluate(([x, y]) => { const cv = document.getElementById('ink'), r = cv.getBoundingClientRect();
  const d = cv.getContext('2d').getImageData(Math.round((x - r.left) * cv.width / r.width), Math.round((y - r.top) * cv.height / r.height), 1, 1).data; return [...d]; }, [x, y]);
const marks = p => p.evaluate(() => document.querySelectorAll('#stage section.on [data-mg-c]').length);

(async () => {
  const b = await chromium.launch();

  /* ---------- 1. Magic wand: light taps ---------- */
  {
    const p = await open(b);
    // a slide with a picture: a big shape in it
    const n = await p.evaluate(() => AwsajPlayer.slides.length);
    let t = null;
    for (let i = 0; i < n && !t; i++) {
      await p.evaluate(i => AwsajPlayer.show(i), i); await wait(200);
      t = await p.evaluate(() => { const s = document.querySelector('#stage section.on'); if (!s) return null;
        const r = [...s.querySelectorAll('svg rect, svg path, svg circle, svg polygon')].map(e => e.getBoundingClientRect()).filter(q => q.width > 40 && q.height > 40 && q.width < 400 && q.top > 120 && q.bottom < 860);
        return r.length ? { x: r[0].left + r[0].width / 2, y: r[0].top + r[0].height / 2, l: r[0].left, w: r[0].width } : null; });
    }
    ok(!!t, 'found a slide with a picture to colour');
    await p.keyboard.press('m'); await wait(200);
    for (const drift of [0, 12, 24]) {
      const m0 = await marks(p); await lightTap(p, t.x, t.y, drift, drift / 3); const m1 = await marks(p);
      ok(m1 !== m0, `wand: a light tap that drifts ${drift} px colours the shape (${m0} -> ${m1})`);
      if (m1 > m0) { await lightTap(p, t.x, t.y, 0, 0); }      // the same colour again clears it
    }
    { const m0 = await marks(p); await lightTap(p, t.x, t.y, 60, 0); ok(await marks(p) === m0, 'wand: a 60 px drag colours nothing'); }
    ok(await p.evaluate(() => getComputedStyle(document.getElementById('wrap')).touchAction) === 'none', 'wand on: the slide area does not let the browser scroll (touch-action none)');
    // just outside the shape's left edge (12 px): a finger colours it, a mouse does not
    const sx = t.l - 12, sy = t.y;
    const outside = await p.evaluate(([x, y]) => { const e = document.elementFromPoint(x, y); return !e || !e.closest('svg') || e.tagName === 'svg'; }, [sx, sy]);
    if (outside) {
      const m0 = await marks(p); await p.mouse.click(sx, sy); await wait(500);
      ok(await marks(p) === m0, 'wand: a mouse click 12 px outside the shape colours nothing');
      await lightTap(p, sx, sy, 0, 0);
      ok(await marks(p) !== m0, 'wand: a finger tap 12 px outside the shape colours it (near miss)');
    } else console.log('  (skip near-miss: no empty space beside the shape)');
    await p.keyboard.press('Escape'); await wait(100);
    ok(await p.evaluate(() => getComputedStyle(document.getElementById('wrap')).touchAction) !== 'none' || document.body.classList.contains('inking'), 'wand off: touch-action back as it was');
    ok(!p.errs.length, `wand: no page errors ${p.errs.slice(0, 2).join(' | ')}`);
    await p.context().close();
  }

  /* ---------- 2. Pen, fills and highlighter ---------- */
  {
    const p = await open(b);
    await p.evaluate(() => AwsajPlayer.show(0)); await wait(300);
    await p.keyboard.press('p'); await wait(100);
    // a single light tap is a dot
    const dot = await p.evaluate(() => { const r = document.getElementById('ink').getBoundingClientRect(); return [Math.round(r.right - 60), Math.round(r.top + 80)]; });
    await p.T('touchStart', dot[0], dot[1]); await p.T('touchEnd'); await wait(80);
    ok((await inkAt(p, dot[0], dot[1]))[3] > 0, `pen: one tap leaves a dot (at ${dot})`);
    const C = [[300, 300], [450, 300], [600, 300], [750, 300], [300, 450], [450, 450], [600, 450], [750, 450]];
    for (const [x, y] of C) await stroke(p, circle(x, y, 50));
    await p.keyboard.press('m'); await wait(150);
    for (const [x, y] of C) { await p.T('touchStart', x, y); await p.T('touchEnd'); await wait(120); }
    await p.keyboard.press('Escape'); await wait(100);
    const filled = async () => { let n = 0; for (const [x, y] of C) if ((await inkAt(p, x, y))[3] > 0) n++; return n; };
    ok(await filled() === 8, `8 pen circles filled with Magic color (${await filled()})`);
    // a highlighter stroke across the bottom, timed
    await p.keyboard.press('h'); await wait(100);
    await p.evaluate(() => { window._lt = []; new PerformanceObserver(l => l.getEntries().forEach(e => _lt.push(Math.round(e.duration)))).observe({ entryTypes: ['longtask'] });
      const o = CanvasRenderingContext2D.prototype.putImageData; window._pid = 0; CanvasRenderingContext2D.prototype.putImageData = function () { _pid++; return o.apply(this, arguments); }; });
    await p.T('touchStart', 300, 700);
    let midOk = true;
    for (let k = 1; k <= 60; k++) { await p.T('touchMove', 300 + k * 15, 700 + Math.sin(k / 5) * 20); if (k === 30) midOk = await filled() === 8; }
    await p.T('touchEnd'); await wait(200);
    ok(midOk, 'highlighter: the fills stay on screen while it draws');
    ok(await filled() === 8, 'highlighter: the fills are still there after it');
    ok((await inkAt(p, 300 + 30 * 15, 700 + Math.sin(6) * 20))[3] > 0, 'highlighter: its stroke is drawn');
    const lt = await p.evaluate(() => _lt), pid = await p.evaluate(() => _pid);
    ok(!lt.length, `highlighter with 8 fills: no long tasks while drawing (${JSON.stringify(lt)})`);
    ok(pid === 0, `a stroke far from the fills does not rebuild them (${pid} rebuilt)`);
    // rub out one circle's line: its fill hides; Undo brings them back
    await p.keyboard.press('e'); await wait(100);
    await stroke(p, circle(300, 300, 50).filter((q, i) => i % 2 === 0));
    ok((await inkAt(p, 300, 300))[3] === 0, 'eraser: rubbing out the circle hides its fill');
    await p.evaluate(() => AwsajPlayer.hist.undo()); await wait(150);
    ok((await inkAt(p, 300, 300))[3] > 0, 'Undo: the circle and its fill come back');
    // a pen line through a filled circle changes its area: the fill is worked out again (one side only)
    await p.keyboard.press('p'); await wait(100);
    await stroke(p, Array.from({ length: 21 }, (_, k) => [768, 230 + k * 7]));
    const L = (await inkAt(p, 725, 300))[3], R = (await inkAt(p, 788, 300))[3];
    ok((L > 0) !== (R > 0), `a pen line cutting a filled circle: the fill keeps to one side (left ${L}, right ${R})`);
    ok(!p.errs.length, `pen: no page errors ${p.errs.slice(0, 2).join(' | ')}`);
    await p.context().close();
  }

  await b.close();
  console.log(`pen_wand_touch_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
