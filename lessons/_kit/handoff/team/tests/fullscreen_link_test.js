// Full-screen link (Tim, 5 Dec; lessons/player/fullscreen-link.js): the link opens the exact current page in a new tab,
// and that URL restores it: the same lesson and slide, the same view (Slides or the PDF / student sheet) and PDF page,
// the same layout and toolbar; the new tab asks for one tap to go full screen. Also the paper player (a deck in the
// player) and the corner icon on pages without the toolbar's Full screen button.
//   node lessons/_kit/handoff/team/tests/fullscreen_link_test.js PORT
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv[2] || 8977), B = `http://localhost:${PORT}`;
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const ready = p => p.waitForFunction(() => window.AwsajPlayer && window.AwsajPlayer.nav && window.AwsajFullLink, null, { timeout: 20000 });
const state = p => p.evaluate(() => ({ cur: AwsajPlayer.nav.cur(), mode: AwsajPlayer.nav.mode(), layout: document.documentElement.classList.contains('aplus') ? 'aplus' : 'classic', sb: document.documentElement.classList.contains('sb') }));

(async () => {
  const b = await chromium.launch();
  for (const [lay, bar] of [['aplus', 'simple'], ['classic', 'simple'], ['classic', 'full']]) {
    const tag = `${lay} bar=${bar}`;
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    await p.goto(`${B}/lessons/g3-add-and-subtract-1s-10s-100s-and-1000s/index.html?layout=${lay}&bar=${bar}#slide=1`); await ready(p); await p.waitForTimeout(1500);
    await p.evaluate(() => AwsajPlayer.nav.go(10)); await p.waitForTimeout(500);
    const s0 = await state(p);
    // the link: on the toolbar (simple bar) or the corner icon (old bar)
    if (bar === 'simple') {
      ok(!(await p.$('#awFullLink')), `${tag}: no corner icon (the toolbar's Full screen is the link)`);
      await p.evaluate(() => { window.__o = []; window.open = (u, t) => { window.__o.push([u, t]); return null; }; });
      await p.click('#sbar [data-sb=fs]');
    } else {
      const ic = await p.evaluate(() => { const e = document.getElementById('awFullLink'); if (!e) return null; const r = e.getBoundingClientRect(); return { w: r.width, h: r.height, r: r.right, b: r.bottom, t: e.title }; });
      ok(ic && ic.w >= 44 && ic.h >= 44 && ic.r <= 1366 && ic.b <= 768 && /full screen/i.test(ic.t), `${tag}: the corner icon, 44 px, with a tooltip ${JSON.stringify(ic)}`);
      const under = await p.evaluate(() => { const e = document.getElementById('awFullLink').getBoundingClientRect(), bar = document.getElementById('bar'); return bar ? e.bottom <= bar.getBoundingClientRect().top + 1 : true; });
      ok(under, `${tag}: the icon sits above the toolbar`);
      await p.evaluate(() => { window.__o = []; window.open = (u, t) => { window.__o.push([u, t]); return null; }; });
      await p.click('#awFullLink');
    }
    const op = await p.evaluate(() => window.__o);
    ok(op.length === 1 && op[0][1] === '_blank' && /[?&]fs=1/.test(op[0][0]), `${tag}: opens a new tab with ?fs=1 (${op[0] && op[0][0].split('/').pop()})`);
    // the URL reopens the same slide, view, layout and toolbar
    const n = await ctx.newPage(); await n.goto(op[0][0]); await ready(n); await n.waitForTimeout(1200);
    const s1 = await state(n);
    ok(s1.cur === s0.cur && s1.mode === 'slides' && s1.layout === s0.layout && s1.sb === s0.sb, `${tag}: the new tab is on the same slide and view (${JSON.stringify(s0)} -> ${JSON.stringify(s1)})`);
    ok(await n.evaluate(() => !!document.getElementById('sbFsGo') || !!document.getElementById('awFsGo')), `${tag}: the new tab asks for one tap to go full screen`);
    await n.close();
    // the PDF view, page 3: the URL reopens the PDF view on page 3
    await p.evaluate(() => AwsajPlayer.setMode('sheet')); await p.waitForFunction(() => AwsajPlayer.sheetPages().length >= 3, null, { timeout: 20000 });
    await p.evaluate(() => { const m = (AwsajPlayer.sheetMap || []).find(x => x && x.p === 2); if (m) AwsajPlayer.nav.sheet(m); else AwsajPlayer.sheetPages()[2].el.scrollIntoView({ block: 'start' }); }); await p.waitForTimeout(1200);
    const u2 = await p.evaluate(() => AwsajFullLink.url());
    ok(/[#&]sheet(&|$)/.test(u2) && /page=3/.test(u2), `${tag}: the URL carries the PDF view and page 3 (${u2.split('#')[1]})`);
    const n2 = await ctx.newPage(); await n2.goto(u2); await ready(n2);
    await n2.waitForFunction(() => AwsajPlayer.sheetPages().length >= 3, null, { timeout: 20000 }); await n2.waitForTimeout(1500);
    const pg = await n2.evaluate(() => { const box = document.getElementById('sheet').getBoundingClientRect(); const mid = box.top + box.height / 3;
      return { mode: AwsajPlayer.nav.mode(), page: AwsajPlayer.sheetPages().findIndex(x => { const r = x.el.getBoundingClientRect(); return r.top <= mid && r.bottom >= mid; }) + 1 }; });
    ok(pg.mode === 'sheet' && pg.page === 3, `${tag}: the new tab shows the PDF view on page 3 (${JSON.stringify(pg)})`);
    await n2.close();
    ok(!errs.length, `${tag}: no page errors (${errs.slice(0, 2).join(' | ')})`);
    await ctx.close();
    console.log(`${tag}: ${passes} pass, ${fails} fail so far`);
  }
  // the paper player (a deck in the player): the same slide
  const deck = 'lessons/paper/?src=' + encodeURIComponent('lessons/papers/g1-compare-numbers/homework-core.json') + '&back=' + encodeURIComponent('lessons/g1-compare-numbers/');
  const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); const p = await ctx.newPage();
  await p.goto(`${B}/${deck}`); await ready(p); await p.waitForTimeout(1500);
  const tot = await p.evaluate(() => AwsajPlayer.slides.length);
  if (tot > 3) {
    await p.evaluate(() => AwsajPlayer.nav.go(3)); await p.waitForTimeout(400);
    const u = await p.evaluate(() => AwsajFullLink.url());
    const n = await ctx.newPage(); await n.goto(u); await ready(n); await n.waitForTimeout(1200);
    ok(await n.evaluate(() => AwsajPlayer.nav.cur()) === 3 && /src=/.test(u), `paper player: the URL reopens the same deck and slide (${u.split('?')[1].slice(0, 80)})`);
  } else ok(false, `paper player: a deck with slides (${tot})`);
  await ctx.close();
  await b.close();
  console.log(`fullscreen_link: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
