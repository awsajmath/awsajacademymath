// The lesson part bar's dots (one per slide, top bar) follow the PDF (sheet) view too (Tim, 6 Dec):
// - the focused sheet problem's slide dot has the "current" ring and every dot before it is filled (done); the focused
//   problem's own dot is not filled just for being focused (as on the slides);
// - writing on a problem (pen) fills its dot and every dot before it;
// - a tap on a dot focuses that problem on the sheet and zooms in to it; on the slides a tap goes to that slide;
// - a click on a part's space or name goes to its first slide or problem; pointer cursor and hover highlight (see the end).
//   node partdots_test.js PORT     (serve the repo root first: python3 -m http.server PORT)
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv[2] || 8977), BASE = `http://127.0.0.1:${PORT}/`;
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const LESSONS = ['g3-understand-the-whole', 'g2-measure-in-metres-and-centimetres'];
// the dots of a part show when the part is open (Tim, 25 Dec): opened by code here
const dot = (p, sel) => p.evaluate(s => document.querySelector(s).click(), sel);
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
    await dot(p, `#partbar .pb-dot[data-go="${k}"]`); await p.waitForTimeout(600);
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
    await dot(p, `#partbar .pb-dot[data-go="${t.slide}"]`); await p.waitForTimeout(1300);
    const f = await p.evaluate(() => (document.querySelector('.sfocus') || { dataset: {} }).dataset.q || null), s1 = await cam(p);
    ok(f === t.q, `${tag} PDF view: a tap on dot ${t.slide} focuses its problem (${f}, want ${t.q})`);
    if (layout === 'aplus') ok(s1 > s0 * 1.2 || s1 > 1, `${tag} PDF view: and zooms in to it (${s0.toFixed(2)} -> ${s1.toFixed(2)})`);
    d = await dots(p);
    ok(d.find(x => x.i === t.slide).c && !d.find(x => x.i === t.slide).f && d.filter(x => x.i < t.slide).every(x => x.f) && d.filter(x => x.i > t.slide).every(x => !x.f),
      `${tag} PDF view: the focused problem's dot has the ring, the dots before it are filled, it and the rest not ${JSON.stringify(d.filter(x => x.f || x.c).map(x => x.i))}`);
    // focusing an earlier problem moves the ring back
    const e0 = plan[0]; await dot(p, `#partbar .pb-dot[data-go="${e0.slide}"]`); await p.waitForTimeout(1000); d = await dots(p);
    ok(d.find(x => x.i === e0.slide).c && d.filter(x => x.i > e0.slide).every(x => !x.f), `${tag} PDF view: the ring follows the focus back to dot ${e0.slide}`);
    // writing on a later problem fills its dot and every dot before it
    const w = plan[plan.length - 1];
    await p.evaluate(q => { const m = window.AwsajPlayer.sheetMap.find(x => x.q === q); window.AwsajPlayer.nav.sheet(m); }, w.q); await p.waitForTimeout(1500);
    const pt = await p.evaluate(q => { const f = document.querySelector('.sfocus'); const r = f && f.getBoundingClientRect(); return r ? { x: r.left + r.width * 0.5, y: r.top + r.height * 0.5 } : null; }, w.q);
    await p.evaluate(() => window.AwsajPlayer.setTool('pen')); await p.waitForTimeout(200);
    if (pt) { await p.mouse.move(pt.x, pt.y); await p.mouse.down(); await p.mouse.move(pt.x + 30, pt.y + 10, { steps: 5 }); await p.mouse.up(); }
    await p.waitForTimeout(400);
    await p.evaluate(() => window.AwsajPlayer.setTool('point'));
    await dot(p, `#partbar .pb-dot[data-go="${e0.slide}"]`); await p.waitForTimeout(900); d = await dots(p);
    ok(d.filter(x => x.i <= w.slide).every(x => x.f || x.i === e0.slide) && d.find(x => x.i === w.slide).f, `${tag} PDF view: writing on the problem of dot ${w.slide} fills it and every dot before it ${JSON.stringify(d.filter(x => x.f).map(x => x.i))}`);
    ok(!errs.length, `${tag}: no page errors (${errs.slice(0, 2).join(' | ')})`);
    await ctx.close();
  }
  // Clicks on the part bar (Tim, 6 Dec), spot check: 2 lessons per grade PK4 to G5 plus 2 opened from the intervention pathway,
  // on the slides and in the PDF view:
  // - a click on a part's empty space (not its name, not a dot) goes to the part's first slide; in the PDF view, to the
  //   part's first problem on the sheet; a click on its name does the same;
  // - a click on a dot goes to that slide; in the PDF view it focuses that problem;
  // - a pointer cursor on the part and its dots, and a hover highlight on both.
  {
    const fs = require('fs'), path = require('path'), R = path.resolve(__dirname, '../../../../..');
    const pick = [];
    ['pk', 'k', 'g1', 'g2', 'g3', 'g4', 'g5'].forEach(g => { const ls = fs.readdirSync(path.join(R, 'lessons')).filter(x => x.startsWith(g + '-') && fs.existsSync(path.join(R, 'lessons', x, 'index.html'))).sort();
      [Math.floor(ls.length / 4), Math.floor(ls.length * 3 / 4)].forEach(i => ls[i] && pick.push([g, ls[i], ''])); });
    const by = {}; JSON.parse(fs.readFileSync(path.join(R, 'lessons/index.json'))).lessons.forEach(l => { by[l.id] = l; });
    JSON.parse(fs.readFileSync(path.join(R, 'lessons/intervention/pathways.json'))).strands.filter(st => /addition|fractions/.test(st.id)).forEach(st => {
      const ids = [].concat(...st.rungs.map(r => [].concat(...r.steps.map(x => x.lessons || [])))).filter(id => by[id]);
      const id = ids[Math.floor(ids.length / 2)]; if (id) pick.push(['intervention', by[id].path.replace(/^lessons\/|\/$/g, ''), '#slides&pw=' + st.id]); });
    const spaceOf = (p, k) => p.evaluate(k => { const pt = document.querySelectorAll('#partbar .pb-part')[k], r = pt.getBoundingClientRect();
      for (let y = r.top + 2; y < r.bottom - 1; y += 3) for (let x = r.right - 3; x > r.left + 1; x -= 3) { const e = document.elementFromPoint(x, y);
        if (e && pt.contains(e) && !e.closest('button, a')) return { x, y }; } return null; }, k);
    for (const [g, slug, hash] of pick) {
      const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }), p = await ctx.newPage(), errs = [];
      p.on('pageerror', e => errs.push(String(e)));
      const tag = `${g} ${slug}${hash ? ' (pathway)' : ''}`;
      await p.goto(`${BASE}lessons/${slug}/index.html?bar=simple&layout=aplus${hash}`);
      const has = await p.waitForFunction(() => document.querySelector('#partbar .pb-dot') && window.AwsajNav && window.AwsajNav.toc, null, { timeout: 20000 }).then(() => true, () => false);
      ok(has, `${tag}: the part bar shows`); if (!has) { await ctx.close(); continue; }
      await p.waitForTimeout(1000);
      const parts = await p.evaluate(() => window.AwsajParts.plan().map(x => x.idx));
      // the cursor and the hover highlight
      const look = await p.evaluate(() => { const pt = document.querySelector('#partbar .pb-part:not(.here)') || document.querySelector('#partbar .pb-part'), d = document.querySelector('#partbar .pb-part.here .pb-dot:not(.c)') || pt.querySelector('.pb-dot');
        return { pc: getComputedStyle(pt).cursor, dc: getComputedStyle(d).cursor, bg: getComputedStyle(pt).backgroundColor, dt: getComputedStyle(d).transform, k: [...document.querySelectorAll('#partbar .pb-part')].indexOf(pt) }; });
      ok(look.pc === 'pointer' && look.dc === 'pointer', `${tag}: pointer cursor on a part and its dots (${look.pc}, ${look.dc})`);
      const sp = await spaceOf(p, look.k); if (sp) { await p.mouse.move(sp.x, sp.y); await p.waitForTimeout(250); }
      const bg2 = await p.evaluate(k => getComputedStyle(document.querySelectorAll('#partbar .pb-part')[k]).backgroundColor, look.k);
      ok(sp && bg2 !== look.bg, `${tag}: a part lights up under the mouse (${look.bg} -> ${bg2})`);
      await p.evaluate(i => AwsajPlayer.nav.go(i), parts[0][0]); await p.waitForTimeout(300); const hd = '#partbar .pb-part.here .pb-dot:not(.c)', db = await p.locator(hd).first().boundingBox(); await p.mouse.move(db.x + db.width / 2, db.y + db.height / 2); await p.waitForTimeout(250);
      const dt2 = await p.evaluate(s => getComputedStyle(document.querySelector(s)).transform, hd);
      ok(dt2 !== look.dt, `${tag}: a dot lights up under the mouse`);
      // slides: the last part's empty space, then the first part's name, then a dot in the middle
      for (const [k, how] of [[parts.length - 1, 'space'], [0, 'name'], [Math.floor(parts.length / 2), 'space']]) {
        if (how === 'space') { const q = await spaceOf(p, k); if (!q) { ok(false, `${tag}: part ${k} has empty space to click`); continue; } await p.mouse.click(q.x, q.y); }
        else await p.locator('#partbar .pb-part').nth(k).locator('.pb-name').click();
        await p.waitForTimeout(500);
        const c = await p.evaluate(() => window.AwsajPlayer.nav.cur());
        ok(c === parts[k][0], `${tag} slides: a click on part ${k}'s ${how} goes to its first slide (${c}, want ${parts[k][0]})`);
      }
      const all = (await dots(p)).map(d => d.i), dk = all[Math.floor(all.length * 0.6)];
      await dot(p, `#partbar .pb-dot[data-go="${dk}"]`); await p.waitForTimeout(500);
      ok(await p.evaluate(() => window.AwsajPlayer.nav.cur()) === dk, `${tag} slides: a click on dot ${dk} goes to that slide`);
      // the PDF view (when the lesson has a sheet with problems on the dots)
      const sheetOf = await p.evaluate(() => { const items = [].concat(...window.AwsajNav.toc.map(pt => pt.items || [])), o = {};
        items.forEach(x => { if (x.sheet && x.slide != null && !(x.slide in o)) o[x.slide] = x.sheet.q; }); return o; });
      const withP = parts.map(ix => ix.find(i => sheetOf[i] != null)).map((i, k) => [k, i]).filter(([k, i]) => i != null);
      if (withP.length) {
        await p.evaluate(() => window.AwsajPlayer.setMode('sheet')); await p.waitForTimeout(2500);
        for (const [k, i] of [withP[withP.length - 1], withP[0]]) {
          const q = await spaceOf(p, k); if (!q) { ok(false, `${tag} PDF: part ${k} has empty space to click`); continue; }
          await p.mouse.click(q.x, q.y); await p.waitForTimeout(900);
          const f = await p.evaluate(() => (document.querySelector('.sfocus') || { dataset: {} }).dataset.q || null);
          ok(f === sheetOf[i] && await p.evaluate(() => window.AwsajPlayer.nav.mode()) === 'sheet', `${tag} PDF: a click on part ${k}'s space focuses its first problem (${f}, want ${sheetOf[i]})`);
        }
        const dd = Object.keys(sheetOf).map(Number).filter(i => all.includes(i)), di = dd[Math.floor(dd.length / 2)];
        if (di != null) { await dot(p, `#partbar .pb-dot[data-go="${di}"]`); await p.waitForTimeout(900);
          const f = await p.evaluate(() => (document.querySelector('.sfocus') || { dataset: {} }).dataset.q || null);
          ok(f === sheetOf[di], `${tag} PDF: a click on dot ${di} focuses its problem (${f}, want ${sheetOf[di]})`); }
      }
      ok(!errs.length, `${tag}: no page errors (${errs.slice(0, 2).join(' | ')})`);
      await ctx.close();
    }
  }
  await b.close();
  console.log(`partdots: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
