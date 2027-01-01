// The Magic pen and the pens on every surface students see (Tim 23 Dec). Run with a static server at the repo root:
//   node lessons/_kit/handoff/team/tests/pens_everywhere_test.js PORT [part,part]      parts: digits, both, tools, bar, fluency
// digits   a Magic tap colors ONE digit space of an answer box, on a slide, in the big view and on the sheet
// both     Both view: Magic, pen, eraser, Clear and Undo work on the slide and on the sheet beside it
// bar      Tim's own case: the Bar model in "Try it" on the You Do of g5-percentage-of-an-amount-multi-step
// tools    a Magic tap colors a part and the same tap clears it; the tool does not act on the tap; a drag still moves
//          the piece and its color goes with it; pen, eraser, Undo and Clear; the step buttons work and each step keeps its own ink
// fluency  Number Fluency rounds: the pen rail, Magic on a number, pen, eraser, Undo, Clear; the buttons under the pen work
require('./teacher_view.js');
// a round starts with 4 problems on today's skill (27 Dec): play them, then the time is asked
const pastToday = async p => {
  const q = s => p.locator('#nfRoot ' + s), ask = q('[data-act=asksec]').first();
  for (let i = 0; i < 8 && !await ask.isVisible(); i++) {
    const b = q('[data-act=cardgo]:visible, [data-act=next]:visible, [data-act=fnext]:visible').first(); if (!await b.count()) { await p.waitForTimeout(500); continue; }
    await b.click(); await p.waitForTimeout(400);
  }
};
require('./tools_ready.js');
const { chromium } = require('playwright');
const PORT = process.argv[2] || '8000', BASE = `http://127.0.0.1:${PORT}/`, ONLY = (process.argv[3] || '').split(',').filter(Boolean);
let passes = 0; const bad = [];
const ok = (c, m) => { if (c) { passes++; console.log('ok   ' + m); } else { bad.push(m); console.log('FAIL ' + m); } };
const wait = ms => new Promise(r => setTimeout(r, ms));
async function open(b, lesson) {
  const p = await (await b.newContext({ viewport: { width: 1600, height: 900 }, serviceWorkers: 'block' })).newPage(); p.errs = [];
  p.on('pageerror', e => p.errs.push(String(e)));
  await p.goto(`${BASE}lessons/${lesson}/index.html?layout=aplus&bar=simple`);
  await p.waitForFunction(() => window.AwsajPlayer && window.AwsajMagic && window.AwsajAplus && window.AwsajAplus.openTool); await wait(1200);
  return p;
}
const magic = p => p.evaluate(() => { AwsajMagic.off(); AwsajMagic.set('color'); AwsajMagic.setColor('#1E88E5'); });
const pen = (p, t) => p.evaluate(t => { AwsajMagic.off(); AwsajPlayer.setTool(t); }, t);
const press = (p, id) => p.evaluate(id => document.getElementById(id).click(), id);
async function drag(p, x, y, dx, dy) { await p.mouse.move(x, y); await p.mouse.down(); await p.mouse.move(x + dx, y + dy, { steps: 10 }); await p.mouse.up(); await wait(120); }

const parts = {
  async digits(b) {
    const p = await open(b, 'g2-add-fractions');
    const first = (root, sel) => p.evaluate(([root, sel]) => { const e = document.querySelector(root).querySelector(sel), r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2, e.parentElement.querySelectorAll(sel).length]; }, [root, sel]);
    const marked = (root, sel) => p.evaluate(([root, sel]) => [...document.querySelector(root).querySelectorAll(sel)].filter(e => !/^rgba?\(0, 0, 0, 0\)$|^rgb\(255, 255, 255\)$/.test(getComputedStyle(e).backgroundColor)).length, [root, sel]);
    await p.evaluate(() => AwsajPlayer.show(1)); await magic(p);
    for (const [name, root] of [['slide', '#stage section.on'], ['big view', '#ydpop']]) {
      if (root === '#ydpop') { await p.evaluate(() => AwsajPlayer.openPop(0)); await wait(700); }
      const q = await first(root, '.jd'), n0 = await marked(root, '.jd');
      await p.mouse.click(q[0], q[1]); await wait(250);
      ok(q[2] > 1 && await marked(root, '.jd') === n0 + 1, `digits, ${name}: a tap colors 1 of the ${q[2]} digit spaces (${await marked(root, '.jd')} colored)`);
      await p.mouse.click(q[0], q[1]); await wait(250);
      ok(await marked(root, '.jd') === n0, `digits, ${name}: the same tap again clears it`);
    }
    await p.keyboard.press('Escape'); await p.click('[data-lv=pdf]'); await wait(3500); await magic(p);
    const s = await p.evaluate(() => { const f = document.querySelector('#sheet iframe.hframe'), R = f.getBoundingClientRect(), k = R.width / f.offsetWidth, e = f.contentDocument.querySelector('.dc'), r = e.getBoundingClientRect(); return [R.left + (r.left + r.width / 2) * k, R.top + (r.top + r.height / 2) * k]; });
    await p.mouse.click(s[0], s[1]); await wait(300);
    const n = await p.evaluate(() => document.querySelector('#sheet iframe.hframe').contentDocument.querySelectorAll('.dc[data-mg-bg]').length);
    ok(n === 1, `digits, sheet: a tap colors 1 digit space (${n} colored)`);
    ok(!p.errs.length, 'digits: no page errors ' + p.errs.join(' | ').slice(0, 200));
  },

  async both(b) {
    const p = await open(b, 'g5-percentage-of-an-amount-multi-step');
    await p.evaluate(() => AwsajPlayer.show(1)); await p.click('[data-lv=both]'); await wait(3500); await magic(p);
    const at = await p.evaluate(() => { const c = r => [r.left + r.width / 2, r.top + r.height / 2], e = document.querySelector('#stage section.on .jd').getBoundingClientRect(), f = document.querySelector('#sheet iframe.hframe'), R = f.getBoundingClientRect(), k = R.width / f.offsetWidth, d = f.contentDocument.querySelector('.dc').getBoundingClientRect(), q = c(d); return { slide: c(e), sheet: [R.left + q[0] * k, R.top + q[1] * k] }; });
    const Q = '[data-mg-fill], [data-mg-bg], .mg-tx';
    const marks = () => p.evaluate(Q => [document.querySelectorAll('#stage section.on :is(' + Q + ')').length, [...document.querySelectorAll('#sheet iframe.hframe')].reduce((n, f) => n + (f.contentDocument ? f.contentDocument.querySelectorAll(Q).length : 0), 0)].join(), Q);
    const ink = () => p.evaluate(() => ['#ink', '#sheet .spage canvas.sink'].map(s => { const c = document.querySelector(s), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; for (let i = 3; i < d.length; i += 4) if (d[i]) return 1; return 0; }).join());
    await p.mouse.click(...at.slide); await wait(150); ok(await marks() === '1,0', 'both: Magic colors on the slide side');
    await p.mouse.click(...at.sheet); await wait(150); ok(await marks() === '1,1', 'both: Magic colors on the sheet side');
    await pen(p, 'pen'); await drag(p, 200, 600, 60, 30); await drag(p, 900, 600, 60, 30); ok(await ink() === '1,1', 'both: the pen draws on both sides');
    await pen(p, 'eraser'); await drag(p, 900, 600, 60, 30); ok(await ink() === '1,0', 'both: the eraser rubs out on the sheet side');
    await press(p, 'undo'); await wait(100); ok(await ink() === '1,1', 'both: Undo brings the line back');
    await press(p, 'clear'); await wait(150); ok(await ink() === '0,0' && await marks() === '0,0', 'both: Clear clears both sides');
    await press(p, 'undo'); await wait(150); ok(await ink() === '1,1' && await marks() === '1,1', 'both: one Undo brings all of it back');
    ok(!p.errs.length, 'both: no page errors ' + p.errs.join(' | ').slice(0, 200));
  },

  async bar(b) {
    const p = await open(b, 'g5-percentage-of-an-amount-multi-step');
    const c = await p.evaluate(() => { const g = LESSON.guideSlides || []; for (let i = 12; i < g.length; i++) { const d = document.createElement('div'); d.innerHTML = g[i] || ''; for (const t of d.querySelectorAll('[data-tools]')) { try { const c = JSON.parse(t.dataset.tools).find(c => c.k === 'barmodel'); if (c) return { i, c }; } catch (e) { } } } });
    await p.evaluate(x => AwsajPlayer.show(x.i), c); await wait(400); await p.evaluate(x => AwsajAplus.openTool(AwsajPlayer.toolSwap(x.c)), c); await wait(1300);
    await p.evaluate(() => { const b = AwsajTK.last.v.mrow.querySelector('[data-mode=try]'); if (b) b.click(); }); await wait(800); await magic(p);
    const blue = () => p.evaluate(() => [...AwsajTK.last.svg().querySelectorAll('rect, path')].filter(e => getComputedStyle(e).fill === 'rgb(30, 136, 229)').length);
    const q = await p.evaluate(() => { const S = AwsajTK.last.svg(), e = [...S.querySelectorAll('rect')].filter(e => { const r = e.getBoundingClientRect(); return r.width > 30 && r.height > 20 && document.elementFromPoint(r.left + 8, r.top + 8) === e; })[0], r = e.getBoundingClientRect(); return [r.left + 8, r.top + 8]; });
    const n0 = await blue(); await p.mouse.click(...q); await wait(400);
    ok(await blue() > n0, 'bar model, Try it: a Magic tap colors the part');
    await p.mouse.click(...q); await wait(400); ok(await blue() === n0, 'bar model, Try it: the same tap again clears it');
    ok(!p.errs.length, 'bar model: no page errors ' + p.errs.join(' | ').slice(0, 200));
  },

  async tools(b) {
    const p = await open(b, 'g2-add-fractions');
    for (const k of ['counters', 'fractionbar', 'patternblocks', 'coins']) {
      await p.evaluate(k => AwsajAplus.openTool(k), k); await wait(1100);
      await p.evaluate(() => { const b = AwsajTK.last.v.mrow.querySelector('[data-mode=try]'); if (b) b.click(); }); await wait(500); await magic(p);
      const spot = await p.evaluate(() => { for (const e of [...AwsajTK.last.svg().querySelectorAll('.pb-b, .ct-c1, .fb-part, circle:not(.pbk-cnt)')].reverse()) { const r = e.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2; if (r.width > 16 && r.width < 200 && r.height > 16 && document.elementFromPoint(x, y) === e) return [x, y]; } });
      if (!spot) { ok(false, `tools, ${k}: a part to tap`); continue; }
      const pic = async () => (await p.screenshot({ clip: { x: spot[0] - 9, y: spot[1] - 9, width: 18, height: 18 } })).toString('base64');
      await p.mouse.move(5, 5); const a = await pic(); await p.mouse.click(...spot); await p.mouse.move(5, 5); await wait(350); const c = await pic();
      ok(a !== c, `tools, ${k}: a Magic tap colors the part`);
      await p.mouse.click(...spot); await p.mouse.move(5, 5); await wait(350); ok(await pic() === a, `tools, ${k}: the same tap again puts it back`);
      const n = () => p.evaluate(() => (AwsajTK.last.s.ink || []).length);
      await pen(p, 'pen'); await drag(p, spot[0], spot[1], 40, 20); ok(await n() === 1, `tools, ${k}: the pen draws on it`);
      await pen(p, 'eraser'); await drag(p, spot[0], spot[1], 40, 20); ok(await n() === 0, `tools, ${k}: the eraser rubs it out`);
      await press(p, 'undo'); ok(await n() === 1, `tools, ${k}: Undo brings it back`); await press(p, 'clear'); await wait(80); ok(await n() === 0, `tools, ${k}: Clear clears it`);
      if (k === 'patternblocks' || k === 'counters') {
        await magic(p); const st = () => p.evaluate(() => { const s = Object.assign({}, AwsajTK.last.s); delete s.col; delete s.ink; return JSON.stringify(s); });
        const s0 = await st(); await p.mouse.click(...spot); await wait(200); ok(await st() === s0, `tools, ${k}: a Magic tap does not move or change the pieces`);
        await drag(p, spot[0], spot[1], 70, 60); await wait(300); ok(await st() !== s0, `tools, ${k}: a drag still moves the piece with the Magic pen on`);
      }
    }
    // the steps of Show me: the buttons work with a pen on, and each step keeps its own ink
    const t = await p.evaluate(() => { const g = LESSON.guideSlides || []; for (let i = 0; i < g.length; i++) { const d = document.createElement('div'); d.innerHTML = g[i] || ''; for (const t of d.querySelectorAll('[data-tools]')) { try { const c = JSON.parse(t.dataset.tools).find(c => c.k === 'fractionbar' && Object.keys(c).length > 1); if (c) return { i, c }; } catch (e) { } } } });
    await p.evaluate(x => AwsajPlayer.show(x.i), t); await wait(400); await p.evaluate(x => AwsajAplus.openTool(AwsajPlayer.toolSwap(x.c)), t); await wait(1200);
    if (await p.evaluate(() => { const b = AwsajTK.last.v.mrow.querySelector('[data-mode=show]'); if (b) b.click(); return !!b; })) {
      await wait(1200); const i = () => p.evaluate(() => [AwsajTK.last.stp.i, (AwsajTK.last.s.ink || []).length].join());
      const go = async d => { const q = await p.evaluate(d => { const r = AwsajTK.last.v.dm.querySelector(`[data-dm=${d}]`).getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }, d); await p.mouse.click(...q); await wait(700); };
      const a = +(await i()).split(',')[0]; await pen(p, 'pen'); const r = await p.evaluate(() => { const r = AwsajTK.last.svg().getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
      await drag(p, r[0], r[1], 30, 10); await go('next'); ok(await i() === (a + 1) + ',0', 'tools, steps: Next step works with a pen on, and the new step is clean');
      await go('back'); ok(await i() === a + ',1', 'tools, steps: the ink is there again on its own step');
    }
    ok(!p.errs.length, 'tools: no page errors ' + p.errs.join(' | ').slice(0, 200));
  },

  async fluency(b) {
    const p = await open(b, 'g2-add-fractions'), R = f => p.evaluate(`(${f})(document.getElementById('nfRoot').shadowRoot)`), st = () => p.evaluate(() => AwsajNFPens.state()), rail = k => p.click(`#nfRoot .nfp [data-p=${k}]`);
    await p.evaluate(() => document.querySelector('[data-sw=nf]').click()); await wait(1800);
    ok(await R(r => r.querySelector('.nfp').hidden), 'fluency: no pen rail beside the Number Fluency menus');
    await R(r => [...r.querySelectorAll('[data-act=rddrill]')][1].click()); await wait(300); await R(r => r.querySelector('.fdgo').click()); await wait(700); await pastToday(p); await p.locator('#nfRoot [data-act=asksec][data-v="7"]').click(); await wait(900);
    await R(r => { const c = r.querySelector('[data-act=cardgo]'); if (c) c.click(); });
    await p.waitForFunction(() => document.getElementById('nfRoot').shadowRoot.querySelector('.nf.full .box .fact'), null, { timeout: 9000 }); await wait(300);
    ok(await R(r => !r.querySelector('.nfp').hidden), 'fluency: the pen rail stands beside a round');
    await rail('magic');
    const q = await R(r => { const w = document.createTreeWalker(r.querySelector('.box .fact'), 4); let t; while ((t = w.nextNode()) && !/\d/.test(t.data)); const g = document.createRange(), i = t.data.search(/\d/); g.setStart(t, i); g.setEnd(t, i + 1); const c = g.getBoundingClientRect(); return [c.left + c.width / 2, c.top + c.height / 2]; });
    await p.mouse.click(...q); await wait(150); let s = await st();
    ok(Object.keys(s.marks).length === 1 && await R(r => r.querySelectorAll('.nfw').length === 1 && !r.querySelector('.box.on')), 'fluency: a Magic tap colors one number and does not show the answer');
    await rail('pen'); await drag(p, 300, 800 - 90, 120, 10); ok((await st()).ink === 1, 'fluency: the pen draws');
    await R(r => r.querySelector('[data-act=fall]').getBoundingClientRect().left); const f = await R(r => { const c = r.querySelector('[data-act=fall]').getBoundingClientRect(); return [c.left + c.width / 2, c.top + c.height / 2]; });
    await p.mouse.click(...f); await wait(400); s = await st();
    ok(await R(r => r.querySelectorAll('.box.on').length === 4) && s.ink === 1 && Object.keys(s.marks).length === 1, 'fluency: Show all works with the pen on, and the ink and the color stay');
    await rail('eraser'); await drag(p, 360, 690, 0, 50); ok((await st()).ink === 0, 'fluency: the eraser rubs the line out');
    await rail('undo'); ok((await st()).ink === 1, 'fluency: Undo brings it back'); await rail('clear'); s = await st(); ok(!s.ink && !Object.keys(s.marks).length, 'fluency: Clear clears the ink and the colors');
    for (const t of ['pen', 'magic']) { await rail(t); const on = (await st()).tool; await rail(t); ok(on === t && (await st()).tool === 'point', `fluency: a second tap turns ${t} off`); }
    await R(r => r.querySelector('[data-act=fnext], [data-act=done]').click()); await wait(300); await R(r => { const c = r.querySelector('[data-act=stop]'); if (c) c.click(); }); await wait(300);
    ok(await R(r => r.querySelector('.nfp').hidden), 'fluency: the rail goes when the round stops');
    ok(!p.errs.length, 'fluency: no page errors ' + p.errs.join(' | ').slice(0, 200));
  }
};
(async () => {
  const b = await chromium.launch();
  try { await Promise.all(Object.keys(parts).filter(k => !ONLY.length || ONLY.includes(k)).map(k => parts[k](b).catch(e => ok(false, `${k}: stopped: ${String(e).slice(0, 300)}`)))); } finally { await b.close(); }
  console.log(`\npens_everywhere_test: ${passes} passed, ${bad.length} failed`);
  if (bad.length) { console.log(bad.map(x => ' - ' + x).join('\n')); process.exit(1); }
})();
