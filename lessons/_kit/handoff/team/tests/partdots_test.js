// The lesson part bar's dots (one per slide, top bar) follow the PDF (sheet) view too (Tim, 6 Dec):
// - the focused sheet problem's slide dot has the "current" ring and every dot before it is filled (done); the focused
//   problem's own dot is not filled just for being focused (as on the slides);
// - writing on a problem (pen) fills its dot and every dot before it;
// - a tap on a dot focuses that problem on the sheet and zooms in to it; on the slides a tap goes to that slide.
//   node partdots_test.js PORT     (serve the repo root first: python3 -m http.server PORT)
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv[2] || 8977), BASE = `http://127.0.0.1:${PORT}/`;
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const LESSONS = ['g3-understand-the-whole', 'g2-measure-in-metres-and-centimetres'];
const dots = p => p.evaluate(() => [...document.querySelectorAll('#partbar .pb-dot')].map(b => ({ i: +b.dataset.go, f: b.classList.contains('f'), c: b.classList.contains('c') })));
const cam = p => p.evaluate(() => { const c = document.querySelector('#sheet .ap-cam') || document.querySelector('#sheet > div'), m = c && getComputedStyle(c).transform.match(/matrix\(([^,]+)/); return m ? +m[1] : 1; });
(async () => {
  const b = await chromium.launch();
  for (const layout of ['aplus', 'classic']) for (const slug of LESSONS) {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }), p = await ctx.newPage(), errs = [];
    p.on('pageerror', e => errs.push(String(e)));
    const tag = `${slug} (${layout})`;
    await p.goto(`${BASE}lessons/${slug}/index.html?bar=simple${layout === 'aplus' ? '&layout=aplus' : '&layout=classic'}`);
    const has = await p.waitForFunction(() => document.querySelector('#partbar .pb-dot') && window.AwsajNav && window.AwsajNav.toc, null, { timeout: 20000 }).then(() => true, () => false);
    ok(has, `${tag}: the part bar shows its dots`); if (!has) { await ctx.close(); continue; }
    await p.waitForTimeout(1200);
    // slides: a tap on a dot goes to that slide; the dots before it fill, it gets the ring
    const all = await dots(p), k = all[Math.min(4, all.length - 1)].i;
    await p.click(`#partbar .pb-dot[data-go="${k}"]`); await p.waitForTimeout(600);
    let d = await dots(p); const c0 = await p.evaluate(() => window.AwsajPlayer.nav.cur());
    ok(c0 === k && d.find(x => x.i === k).c && !d.find(x => x.i === k).f && d.filter(x => x.i < k).every(x => x.f) && d.filter(x => x.i > k).every(x => !x.f), `${tag} slides: a tap on dot ${k} goes there, the ring on it, the dots before it filled`);
    // the sheet problems that map to a slide with a dot
    const plan = await p.evaluate(() => { const items = [].concat(...window.AwsajNav.toc.map(pt => pt.items || [])), ds = new Set([...document.querySelectorAll('#partbar .pb-dot')].map(b => +b.dataset.go));
      const seen = new Set(); return items.filter(x => x.sheet && ds.has(x.slide) && !seen.has(x.slide) && seen.add(x.slide)).map(x => ({ slide: x.slide, q: x.sheet.q })); });
    ok(plan.length >= 2, `${tag}: at least 2 sheet problems map to slide dots (${plan.length})`); if (plan.length < 2) { await ctx.close(); continue; }
    await p.evaluate(() => window.AwsajPlayer.setMode('sheet')); await p.waitForTimeout(3000);
    // tap a dot in the PDF view: its problem is focused and zoomed in
    const t = plan[Math.min(2, plan.length - 1)];
    const s0 = await cam(p);
    await p.click(`#partbar .pb-dot[data-go="${t.slide}"]`); await p.waitForTimeout(1300);
    const f = await p.evaluate(() => (document.querySelector('.sfocus') || { dataset: {} }).dataset.q || null), s1 = await cam(p);
    ok(f === t.q, `${tag} PDF view: a tap on dot ${t.slide} focuses its problem (${f}, want ${t.q})`);
    if (layout === 'aplus') ok(s1 > s0 * 1.2 || s1 > 1, `${tag} PDF view: and zooms in to it (${s0.toFixed(2)} -> ${s1.toFixed(2)})`);
    d = await dots(p);
    ok(d.find(x => x.i === t.slide).c && !d.find(x => x.i === t.slide).f && d.filter(x => x.i < t.slide).every(x => x.f) && d.filter(x => x.i > t.slide).every(x => !x.f),
      `${tag} PDF view: the focused problem's dot has the ring, the dots before it are filled, it and the rest not ${JSON.stringify(d.filter(x => x.f || x.c).map(x => x.i))}`);
    // focusing an earlier problem moves the ring back
    const e0 = plan[0]; await p.click(`#partbar .pb-dot[data-go="${e0.slide}"]`); await p.waitForTimeout(1000); d = await dots(p);
    ok(d.find(x => x.i === e0.slide).c && d.filter(x => x.i > e0.slide).every(x => !x.f), `${tag} PDF view: the ring follows the focus back to dot ${e0.slide}`);
    // writing on a later problem fills its dot and every dot before it
    const w = plan[plan.length - 1];
    await p.evaluate(q => { const m = window.AwsajPlayer.sheetMap.find(x => x.q === q); window.AwsajPlayer.nav.sheet(m); }, w.q); await p.waitForTimeout(1500);
    const pt = await p.evaluate(q => { const f = document.querySelector('.sfocus'); const r = f && f.getBoundingClientRect(); return r ? { x: r.left + r.width * 0.5, y: r.top + r.height * 0.5 } : null; }, w.q);
    await p.evaluate(() => window.AwsajPlayer.setTool('pen')); await p.waitForTimeout(200);
    if (pt) { await p.mouse.move(pt.x, pt.y); await p.mouse.down(); await p.mouse.move(pt.x + 30, pt.y + 10, { steps: 5 }); await p.mouse.up(); }
    await p.waitForTimeout(400);
    await p.evaluate(() => window.AwsajPlayer.setTool('point'));
    await p.click(`#partbar .pb-dot[data-go="${e0.slide}"]`); await p.waitForTimeout(900); d = await dots(p);
    ok(d.filter(x => x.i <= w.slide).every(x => x.f || x.i === e0.slide) && d.find(x => x.i === w.slide).f, `${tag} PDF view: writing on the problem of dot ${w.slide} fills it and every dot before it ${JSON.stringify(d.filter(x => x.f).map(x => x.i))}`);
    ok(!errs.length, `${tag}: no page errors (${errs.slice(0, 2).join(' | ')})`);
    await ctx.close();
  }
  await b.close();
  console.log(`partdots: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
