/* Clear on the main bar (Tim, 10 Dec, handoff/PLAN.md S12; lessons/player/simplebar.js CORE "clear"):
   - the simple bar has one Clear button: an icon and the word "Clear", no tooltip (no title, S7), the same height as its
     neighbors, between Magic answer and Show answer (classic bar) / between Next and Show answer (A+ deck row); the bar is
     not cut off at 1366 px; More has no second Clear
   - on a slide: pen ink, highlighter ink, a Magic color fill and a Magic answer, then one tap on Clear: all gone, no
     pop-up; one Undo brings them all back
   - on a PDF view page: pen ink and a Magic color fill, then Clear: both gone
     node lessons/_kit/handoff/team/tests/clear_main_bar_test.js PORT */
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8773);
const BASE = `http://127.0.0.1:${PORT}/`;
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const wait = ms => new Promise(r => setTimeout(r, ms));
const LES = 'lessons/g3-convert-improper-fractions-to-mixed-numbers/index.html';
const SHEET = 'lessons/g2-compare-numbers-to-1000/index.html';

async function open(b, url, layout) {
  const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } });
  const p = await ctx.newPage(); p.errs = []; p.dialogs = 0;
  p.on('dialog', d => { p.dialogs++; d.accept().catch(() => { }); });
  p.on('pageerror', e => p.errs.push(String(e)));
  const [u, h] = url.split('#');
  await p.goto(`${BASE}${u}?layout=${layout || 'aplus'}&bar=simple${h ? '#' + h : ''}`, { waitUntil: 'load' });
  await p.waitForFunction(() => window.AwsajPlayer && window.AwsajMagic && window.AwsajBar && window.AwsajBar.ready && document.querySelector('#sbar [data-sb=clear]'), null, { timeout: 20000 }).catch(() => { });
  await wait(1500);
  return p;
}
const mid = (p, sel) => p.evaluate(s => { const e = [...document.querySelectorAll(s)].find(x => x.getBoundingClientRect().width); if (!e) return null; const r = e.getBoundingClientRect(); return r.width ? [r.left + r.width / 2, r.top + r.height / 2] : null; }, sel);
const tap = async (p, pt) => { await p.mouse.click(pt[0], pt[1]); await wait(300); };
// press a bar button where the bar has it, else the same pen's own button on the A+ rail (layout C)
// Clear: at the foot of the screen in the lesson screen teachers see
const clear = p => p.evaluate(() => [...document.querySelectorAll('[data-sb=clear]')].find(e => e.getBoundingClientRect().width).click());
const sbPress = id => { const b = document.querySelector(`#sbar [data-sb="${id}"]`); if (b && b.offsetWidth) return b.click();
  const k = { pen: 'pen', eraser: 'eraser', mgcolor: 'color', mganswer: 'answer', hl: 'hl' }[id]; const e = document.querySelector(`#apTeach [data-ink="${k}"]`) || document.querySelector(`#bar [data-tool="${k}"]`); if (e) e.click(); };
const tool = p => p.evaluate(() => window.AwsajPlayer.tool());
const inkPx = p => p.evaluate(() => { let n = 0; document.querySelectorAll('canvas').forEach(cv => { if (cv.closest('[hidden]')) return; try { const d = cv.getContext('2d').getImageData(0, 0, cv.width, cv.height).data; for (let k = 3; k < d.length; k += 4) if (d[k]) n++; } catch (e) { } }); return n; });
// every Magic mark in the page and in the sheet's page frames: color fills (boxes, words, picture parts) and answers
const magic = p => p.evaluate(() => {
  const docs = [document].concat([...document.querySelectorAll('#sheet iframe.hframe')].map(f => f.contentDocument).filter(Boolean));
  const n = sel => docs.reduce((s, d) => s + d.querySelectorAll(sel).length, 0);
  return { fill: n('[data-mg-bg], .mg-tx, [data-mg-fill], [data-mg="cell"]'), ans: n('[data-mg-on], .mg-circ, [data-mg=note]') };
});
const scribble = async (p, pt, dy) => { const [x, y] = [pt[0], pt[1] + (dy || 0)];
  await p.mouse.move(x - 80, y); await p.mouse.down(); for (let k = 0; k <= 10; k++) await p.mouse.move(x - 80 + k * 16, y + (k % 2) * 20); await p.mouse.up(); await wait(300); };
const point = async p => { for (let k = 0; k < 3 && (await tool(p)) !== 'point'; k++) { await p.keyboard.press('Escape'); await wait(200); } if (await p.evaluate(() => window.AwsajMagic.mode && window.AwsajMagic.mode())) { await p.keyboard.press('Escape'); await wait(200); } };

(async () => {
  const b = await chromium.launch();

  /* ---------------- 1. the button: where it sits, how it looks (both layouts, 1366 px) */
  for (const lay of ['aplus', 'classic']) {
    const T = `Clear button (${lay})`;
    const p = await open(b, LES, lay);
    const g = await p.evaluate(() => {
      const bar = document.querySelector('#sbar'), btn = bar.querySelector('[data-sb=clear]');
      const ids = [...bar.querySelectorAll('.sb-in > .sb-b')].map(x => x.dataset.sb || x.id);
      const r = btn.getBoundingClientRect(), nb = bar.querySelector('[data-sb=answer]').getBoundingClientRect();
      const w = btn.querySelector('.sb-w');
      return { ids, h: r.height, nh: nb.height, l: r.left, r: r.right, word: w && getComputedStyle(w).display !== 'none' ? w.textContent : '', svg: !!btn.querySelector('svg'),
        title: btn.hasAttribute('title'), aria: btn.getAttribute('aria-label'), cut: bar.querySelector('.sb-in').scrollWidth > bar.clientWidth,
        dup: document.querySelectorAll('#sbMore [data-sb=clear]').length };
    });
    const at = g.ids.indexOf('clear');
    ok(at > 0 && g.ids[at + 1] === 'answer', `${T}: Clear sits just before Show answer (${g.ids.join(',')})`);
    if (lay === 'classic') ok(g.ids[at - 1] === 'mganswer', `${T}: Clear sits just after Magic answer`);
    ok(g.svg && g.word === 'Clear', `${T}: an icon and the word Clear (${g.word})`);
    ok(!g.title && g.aria === 'Clear', `${T}: no tooltip (no title), a name for screen readers (${g.aria})`);
    ok(Math.abs(g.h - g.nh) < 1 && g.h >= 42, `${T}: the same height as Show answer (${g.h} / ${g.nh})`);
    ok(g.l >= 0 && g.r <= 1366 && !g.cut, `${T}: inside 1366 px, nothing cut off`);
    ok(g.dup === 0, `${T}: More has no second Clear`);
    ok(!p.errs.length, `${T}: no page errors ${p.errs.join(' | ')}`);
    await p.context().close();
  }

  /* ---------------- 2. a slide: pen, highlighter, Magic color, Magic answer; Clear; one Undo (A+, then classic) */
  for (const lay of ['aplus', 'classic']) {
    const T = `Clear on a slide (${lay})`;
    const p = await open(b, 'lessons/g2-add-10s-across-a-100/index.html', lay);
    // a problem slide with an answer box that shows (problems move when a lesson is changed)
    await p.evaluate(async () => { for (let i = 0; i < AwsajPlayer.slides.length; i++) { const x = AwsajPlayer.slides[i]; if (x.dataset.sec === 'Learn' || !x.querySelector('.sbox')) continue; AwsajPlayer.nav.go(i, -1); await new Promise(r => setTimeout(r, 600)); if ([...x.querySelectorAll('.sbox')].some(e => e.getBoundingClientRect().width)) return; } }); await wait(700);
    const S = '#stage section.on';
    const box = await mid(p, S + ' .sbox');
    ok(!!box, `${T}: an answer box on the slide`);
    // pen and highlighter ink
    await p.evaluate(sbPress, 'pen'); await wait(300);
    ok(await tool(p) === 'pen', `${T}: Pen on`);
    await scribble(p, await mid(p, S), -120);
    await p.keyboard.press('h'); await wait(300);
    const hl = await tool(p) === 'hl';
    if (hl) await scribble(p, await mid(p, S), -40);
    ok(hl, `${T}: Highlighter on`);
    const ink0 = await inkPx(p);
    ok(ink0 > 400, `${T}: pen and highlighter ink drawn (${ink0} px)`);
    await point(p);
    // Magic color: fill the answer box; Magic answer: reveal another one
    await p.evaluate(sbPress, 'mgcolor'); await wait(300);
    if (box) await tap(p, box);
    await p.evaluate(sbPress, 'mgcolor'); await wait(300);
    const boxes = await p.evaluate(s => [...document.querySelectorAll(s + ' .sbox')].map(e => { const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }), S);
    await p.evaluate(sbPress, 'mganswer'); await wait(300);
    await tap(p, boxes[boxes.length > 1 ? 1 : 0]);
    await p.evaluate(sbPress, 'mganswer'); await wait(300);
    const m0 = await magic(p);
    ok(m0.fill >= 1, `${T}: a Magic color fill (${JSON.stringify(m0)})`);
    ok(m0.ans >= 1, `${T}: a Magic answer shown (${JSON.stringify(m0)})`);
    // Clear on the bar
    await clear(p); await wait(500);
    const ink1 = await inkPx(p), m1 = await magic(p);
    ok(ink1 === 0, `${T}: Clear: no ink left (${ink1} px)`);
    ok(m1.fill === 0 && m1.ans === 0, `${T}: Clear: no Magic marks left (${JSON.stringify(m1)})`);
    ok(!p.dialogs, `${T}: Clear asks nothing (${p.dialogs} pop-ups)`);
    // one Undo: all back
    await p.evaluate(() => document.getElementById('undo').click()); await wait(500);
    const ink2 = await inkPx(p), m2 = await magic(p);
    ok(ink2 > 400 && m2.fill >= 1 && m2.ans >= 1, `${T}: one Undo brings the ink and the Magic marks back (${ink2} px, ${JSON.stringify(m2)})`);
    ok(!p.errs.length, `${T}: no page errors ${p.errs.join(' | ')}`);
    await p.context().close();
  }

  /* ---------------- 3. a PDF view page: pen ink and a Magic color fill; Clear */
  {
    const T = 'Clear on a PDF page';
    const p = await open(b, SHEET);
    await p.evaluate(() => [...document.querySelectorAll('[data-v=pdf], #aphdr button.pdf')].find(e => e.getBoundingClientRect().width).click()); await wait(3500);
    ok(await p.evaluate(() => window.AwsajPlayer.nav.mode() === 'sheet'), `${T}: the PDF view is open`);
    // the first answer box on a sheet page, on screen
    const pt = await p.evaluate(() => {
      for (const pg of document.querySelectorAll('#sheet .spage')) {
        const fr = pg.querySelector('iframe.hframe'); if (!fr || !fr.contentDocument) continue;
        const e = [...fr.contentDocument.querySelectorAll('.box')].find(x => x.getBoundingClientRect().width); if (!e) continue;
        e.scrollIntoView({ block: 'center' }); return true;
      }
      return false;
    });
    await wait(600);
    const bx = pt && await p.evaluate(() => { for (const pg of document.querySelectorAll('#sheet .spage')) { const fr = pg.querySelector('iframe.hframe'); const e = fr && fr.contentDocument && [...fr.contentDocument.querySelectorAll('.box')].find(x => x.getBoundingClientRect().width); if (!e) continue; const r = e.getBoundingClientRect(), f = fr.getBoundingClientRect(), k = f.width / fr.offsetWidth; const y = f.top + (r.top + r.height / 2) * k; if (y > 0 && y < innerHeight - 100) return [f.left + (r.left + r.width / 2) * k, y]; } return null; });
    ok(!!bx, `${T}: an answer box on the page`);
    if (bx) {
      await p.evaluate(sbPress, 'pen'); await wait(300);
      await scribble(p, bx, -70);
      const ink0 = await inkPx(p);
      ok(ink0 > 200, `${T}: pen ink on the page (${ink0} px)`);
      await point(p);
      await p.evaluate(sbPress, 'mgcolor'); await wait(300);
      await tap(p, bx);
      await p.evaluate(sbPress, 'mgcolor'); await wait(300);
      const m0 = await magic(p);
      ok(m0.fill >= 1, `${T}: a Magic color fill on the page (${JSON.stringify(m0)})`);
      await clear(p); await wait(500);
      const ink1 = await inkPx(p), m1 = await magic(p);
      ok(ink1 === 0 && m1.fill === 0 && m1.ans === 0 && !p.dialogs, `${T}: Clear: nothing left, no pop-up (${ink1} px, ${JSON.stringify(m1)})`);
    }
    ok(!p.errs.length, `${T}: no page errors ${p.errs.join(' | ')}`);
    await p.context().close();
  }

  await b.close();
  console.log(`clear_main_bar_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
