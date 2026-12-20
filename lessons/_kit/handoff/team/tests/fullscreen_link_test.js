// Full-screen link (Tim, 5 Dec; lessons/player/fullscreen-link.js): the link opens the exact current page in a new tab,
// and that URL restores it: the same lesson and slide, the same view (Slides or the PDF / student sheet) and PDF page,
// the same layout and toolbar; the new tab asks for one tap to go full screen. Also the paper player (a deck in the
// player) and the corner icon on pages without the toolbar's Full screen button.
// Job 2 (fullscreen-link-2): the other pages: the home app (a grade's units and pacing, My Teaching, the Parts and Stations
// pop-ups), the Intervention pathway, a PD guide, the feedback page, a lesson's Group page, a tool page (the Regenerate
// demo) and PD mode; and the player's open tool. Each new tab opens in a fresh browser context, so only the URL carries it.
//   node lessons/_kit/handoff/team/tests/fullscreen_link_test.js PORT      (SHOT=<folder> also saves screenshots)
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv[2] || 8977), B = `http://localhost:${PORT}`;
let fails = 0, passes = 0;
const SHOT = process.env.SHOT || '';
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const ready = p => p.waitForFunction(() => window.AwsajPlayer && window.AwsajPlayer.nav && window.AwsajFullLink, null, { timeout: 20000 });
const state = p => p.evaluate(() => ({ cur: AwsajPlayer.nav.cur(), mode: AwsajPlayer.nav.mode(), layout: document.documentElement.classList.contains('aplus') ? 'aplus' : 'classic', sb: document.documentElement.classList.contains('sb') }));

(async () => {
  const b = await chromium.launch();
  // the home's Today panels are empty on the school weekend (Friday, Saturday) and outside the pacing weeks, so every
  // context sees a fixed school day (Tuesday 8 Dec 2026, 9:00); timers still run
  const nc = b.newContext.bind(b);
  b.newContext = async (...o) => { const c = await nc(...o); await c.clock.setSystemTime(new Date('2026-12-08T09:00:00')); return c; };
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
      await p.click('#sbar [data-sb=fs], [data-pa="fs"]');   // layout C: Full screen at the foot of the pen rail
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
  // ---- the player: an open tool and its set-up values come back in the new tab
  {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    await p.goto(`${B}/lessons/g3-add-and-subtract-1s-10s-100s-and-1000s/index.html?layout=classic&bar=simple#slide=1`); await ready(p); await p.waitForTimeout(1500);
    await p.evaluate(() => AwsajPlayer.nav.go(4)); await p.waitForTimeout(300);
    const k = await p.evaluate(() => ['numberline', 'pvchart', 'barmodel', 'base10', 'tenframe'].find(x => AwsajPlayer.TOOLS[x]));
    await p.evaluate(k => AwsajPlayer.TOOLS[k][1]({ k, from: 400, to: 500 }), k); await p.waitForTimeout(800);
    const u = await p.evaluate(() => AwsajFullLink.url());
    ok(new RegExp('[#&]tool=' + k + '(&|$)').test(u) && /[#&]tcfg=[0-9a-f]+/.test(u), `player tool: the URL carries the open tool ${k} and its set-up values (${u.split('#')[1].slice(0, 60)})`);
    const c2 = await b.newContext({ viewport: { width: 1366, height: 768 } }); const n = await c2.newPage(); await n.goto(u); await ready(n);
    await n.waitForSelector(`.panel[data-tool="${k}"]`, { timeout: 15000 }).catch(() => null); await n.waitForTimeout(600);
    const t = await n.evaluate(k => { const e = document.querySelector(`.panel[data-tool="${k}"]`); return e && e._tool ? { k: e._tool.k, cfg: e._tool.cfg, cur: AwsajPlayer.nav.cur() } : null; }, k);
    ok(t && t.k === k && t.cfg && +t.cfg.from === 400 && +t.cfg.to === 500 && t.cur === 4, `player tool: the new tab opens ${k} again with its values, on the same slide (${JSON.stringify(t)})`);
    ok(!errs.length, `player tool: no page errors (${errs.slice(0, 2).join(' | ')})`);
    await c2.close(); await ctx.close();
  }

  // ---- other pages (Tim, 5 Dec, job 2): the corner icon (44 px, tooltip, on screen, clear of the Feedback pill), and the
  // link's URL opens the same page and view in a NEW browser context (nothing kept on the device: only the URL carries it)
  const TIP = 'Open full screen in a new tab';
  async function icon(p, tag) {
    const ic = await p.evaluate(() => { const e = document.getElementById('awFullLink'); if (!e) return null; const r = e.getBoundingClientRect(), cs = getComputedStyle(e);
      const f = document.getElementById('sfbBtn'), fr = f && f.getBoundingClientRect();
      const lum = c => { const m = c.match(/[\d.]+/g).map(Number); const l = m.slice(0, 3).map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }); return 0.2126 * l[0] + 0.7152 * l[1] + 0.0722 * l[2]; };
      const cr = (lum('rgb(255,255,255)') + 0.05) / (lum(cs.color) + 0.05);
      return { w: r.width, h: r.height, l: r.left, t: r.top, r: r.right, b: r.bottom, vw: innerWidth, vh: innerHeight, title: e.title, aria: e.getAttribute('aria-label'), cr,
        clear: !fr || !fr.width || r.bottom <= fr.top || r.right <= fr.left || r.left >= fr.right || r.top >= fr.bottom, bodyPad: parseFloat(getComputedStyle(document.body).paddingBottom) }; });
    ok(ic && ic.w >= 44 && ic.h >= 44 && ic.r <= ic.vw && ic.b <= ic.vh && ic.l >= 0 && ic.l < 80 && ic.b > ic.vh - 140, `${tag}: the icon in the bottom-left corner (Tim, 6 Dec), at least 44 px ${JSON.stringify(ic && { w: ic.w, l: ic.l, b: ic.b })}`);
    ok(ic && ic.title === TIP && ic.aria === TIP, `${tag}: tooltip and label "${TIP}"`);
    ok(ic && ic.clear && ic.cr >= 4.5, `${tag}: clear of the Feedback pill, AA contrast (${ic && ic.cr.toFixed(1)}:1)`);
    ok(ic && ic.bodyPad >= 70, `${tag}: room at the bottom, so the page's end scrolls clear of the icon (${ic && ic.bodyPad})`);
    return ic;
  }
  async function clickLink(p, sel) {
    await p.evaluate(() => { window.__o = []; window.open = (u, t) => { window.__o.push([u, t]); return null; }; });
    await p.click(sel || '#awFullLink');
    const op = await p.evaluate(() => window.__o);
    return op.length === 1 && op[0][1] === '_blank' && /[?&]fs=1/.test(op[0][0]) ? op[0][0] : null;
  }
  async function fresh(u, pre) {
    const c = await b.newContext({ viewport: { width: 1366, height: 768 } }); const n = await c.newPage(); n.errs = [];
    n.on('pageerror', e => n.errs.push(e.message)); if (pre) await pre(n);
    await n.goto(u); return { c, n };
  }
  const homeReady = p => p.waitForSelector('#maTop', { timeout: 30000 }).then(() => p.waitForTimeout(800));
  const route = p => p.evaluate(() => ({ route: localStorage.getItem('awsaj_route'), cur: (document.querySelector('#maTop [aria-current=page]') || {}).textContent || '' }));

  // home: a grade's units (the domain / pacing view): the unit, the pacing tab and the scroll place
  {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    await p.goto(`${B}/index.html`); await homeReady(p);
    await p.click('#maTop [data-grade="G2"]'); await p.waitForSelector('#maUnits [data-unit="1"]'); await p.waitForTimeout(500);
    await p.click('#maUnits [data-unit="1"]'); await p.click('#maUnits [data-pace-btn=Priority]'); await p.waitForTimeout(500);
    await p.evaluate(() => window.scrollTo(0, 400)); await p.waitForTimeout(300);
    const y0 = await p.evaluate(() => Math.round(scrollY));
    await icon(p, 'home');
    if (SHOT) await p.screenshot({ path: SHOT + '/home.png' });
    const u = await clickLink(p);
    ok(!!u && /[?&]st=/.test(u), `home: the icon opens a new tab with the view in the URL (${u && u.length} chars)`);
    ok(!!u && !/awsaj_trk|token/i.test(Buffer.from((new URL(u).searchParams.get('st') || '').replace(/-/g, '+').replace(/_/g, '/'), 'base64').toString()), 'home: no sign-in or token in the URL');
    const { c, n } = await fresh(u); await n.waitForSelector('#maUnits [data-unit="1"]', { timeout: 30000 }); await n.waitForTimeout(1200);
    const s = await n.evaluate(() => ({ g: (document.querySelector('#maTop [aria-current=page]') || {}).dataset.grade, unit: (document.querySelector('#maUnits [aria-pressed=true]') || {}).dataset.unit,
      pace: (document.querySelector('#maUnits [data-pace]') || {}).dataset.pace, y: Math.round(scrollY), fs: !!document.getElementById('awFsGo'), url: location.search }));
    ok(s.g === 'G2' && s.unit === '1' && s.pace === 'Priority', `home: the new tab is on G2, unit 1, Priority pacing (${JSON.stringify(s)})`);
    ok(Math.abs(s.y - y0) < 30, `home: the new tab is at the same scroll place (${y0} -> ${s.y})`);
    ok(s.fs && !/st=|fsy=/.test(s.url), `home: the new tab asks for a tap to go full screen, and drops the state from its address (${s.url})`);
    ok(!errs.length && !n.errs.length, `home: no page errors (${errs.concat(n.errs).slice(0, 2).join(' | ')})`);
    await c.close();
    // My Teaching (the tracker view)
    await p.click('#maTop [data-nav=track]'); await p.waitForTimeout(800);
    const u2 = await clickLink(p);
    const f2 = await fresh(u2); await homeReady(f2.n);
    const r2 = await f2.n.evaluate(() => ({ route: localStorage.getItem('awsaj_route'), on: !!document.querySelector('#maTop [data-nav=track][aria-current=page]') }));
    ok(/"p":"track"/.test(r2.route) && r2.on, `home: My Teaching opens on My Teaching (${JSON.stringify(r2)})`);
    await f2.c.close(); await ctx.close();
  }
  // home: Today's Parts and Stations pop-ups (a class set up on this device)
  {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    await p.goto(`${B}/index.html`); await p.evaluate(() => localStorage.setItem('awsaj_class', JSON.stringify({ grade: 'G3', pace: 'Standard' })));
    await p.goto(`${B}/index.html`); await homeReady(p);
    await p.waitForSelector('#maToday [data-today=grade] .hm-tp [data-parts]', { timeout: 30000 }); await p.waitForTimeout(500);
    const path = await p.evaluate(() => document.querySelector('#maToday [data-today=grade] .hm-tp [data-parts]').dataset.parts);
    await p.click('#maToday [data-today=grade] .hm-tp [data-parts]'); await p.waitForSelector('#maParts [data-part-row]'); await p.waitForTimeout(400);
    const title = await p.evaluate(() => document.querySelector('#maParts').getAttribute('aria-label'));
    const u = await p.evaluate(() => AwsajFullLink.url());
    ok(u.includes('#parts=' + path), `home Parts: the URL names the open pop-up (${u.split('#')[1]})`);
    const f = await fresh(u); await homeReady(f.n); await f.n.waitForSelector('#maParts', { timeout: 20000 }).catch(() => null);
    const t2 = await f.n.evaluate(() => { const e = document.getElementById('maParts'); return e && e.getAttribute('aria-label'); });
    ok(t2 === title, `home Parts: the new tab opens Parts for the same lesson (${title} -> ${t2})`);
    const cl = await f.n.evaluate(() => JSON.parse(localStorage.getItem('awsaj_class') || 'null'));
    ok(cl && cl.grade === 'G3', 'home Parts: a device with no class gets the class setup from the link');
    await f.c.close();
    await p.keyboard.press('Escape'); await p.waitForTimeout(300);
    if (await p.$('#maToday [data-today=grade] [data-act=stations]')) {
      await p.click('#maToday [data-today=grade] [data-act=stations]'); await p.waitForSelector('[data-sx-clock]', { timeout: 20000 }); await p.waitForTimeout(400);
      await p.click('[data-sx-groups="2"]'); await p.waitForTimeout(200);
      const us = await p.evaluate(() => AwsajFullLink.url());
      ok(us.includes('#stations=' + path), `home Stations: the URL names the open pop-up (${us.split('#')[1]})`);
      const g = await fresh(us); await homeReady(g.n); await g.n.waitForSelector('[data-sx-clock]', { timeout: 20000 }).catch(() => null); await g.n.waitForTimeout(400);
      const sx = await g.n.evaluate(() => ({ open: document.documentElement.classList.contains('sx-open'), groups: (document.querySelector('[data-sx-groups][aria-pressed=true]') || {}).textContent }));
      ok(sx.open && sx.groups === '2', `home Stations: the new tab opens Stations with 2 groups (${JSON.stringify(sx)})`);
      await g.c.close();
    } else ok(false, 'home Stations: a Stations button on Today');
    ok(!errs.length, `home pop-ups: no page errors (${errs.slice(0, 2).join(' | ')})`);
    await ctx.close();
  }
  // the Intervention pathway (a strand page): Full chain view and the open rung
  {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); const p = await ctx.newPage();
    await p.goto(`${B}/lessons/intervention/counting-place-value/`); await p.waitForSelector('.pw-rung', { timeout: 20000 }); await p.waitForTimeout(500);
    await p.click('[data-view=full]'); const g = await p.evaluate(() => document.querySelectorAll('.pw-rung')[1].dataset.grade);
    await p.click(`[data-pw-step="${g}"]`); await p.waitForTimeout(300); await p.click(`.pw-rung[data-grade="${g}"] .pw-rh`); /* wave 2: the grade step shows that grade, then open its lessons */ await p.waitForTimeout(300);
    await icon(p, 'pathway');
    if (SHOT) await p.screenshot({ path: SHOT + '/pathway.png' });
    const u = await clickLink(p);
    const f = await fresh(u); await f.n.waitForSelector('.pw-rung', { timeout: 20000 }); await f.n.waitForTimeout(500);
    const s = await f.n.evaluate(g => ({ view: document.getElementById('pw').dataset.view, open: (document.querySelector(`.pw-rung[data-grade="${g}"]`) || {}).dataset.open }), g);
    ok(s.view === 'full' && s.open === '1', `pathway: the new tab shows the full chain with rung ${g} open (${JSON.stringify(s)})`);
    await f.c.close(); await ctx.close();
  }
  // a PD guide, the lesson flow and the feedback page: the same page and scroll place / filters
  {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); const p = await ctx.newPage();
    await p.goto(`${B}/lessons/pd/assessments.html`); await p.waitForTimeout(800);
    await icon(p, 'PD guide');
    await p.evaluate(() => window.scrollTo(0, 200)); const y0 = await p.evaluate(() => Math.round(scrollY));
    const u = await clickLink(p);
    const f = await fresh(u); await f.n.waitForTimeout(1200);
    const s = await f.n.evaluate(() => ({ path: location.pathname, y: Math.round(scrollY) }));
    ok(/\/lessons\/pd\/assessments\.html$/.test(s.path) && (y0 < 5 || Math.abs(s.y - y0) < 30), `PD guide: the new tab is the same guide at the same place (${y0} -> ${JSON.stringify(s)})`);
    await f.c.close();
    await p.goto(`${B}/lessons/pd/lesson-flow.html`); await p.waitForTimeout(500); await icon(p, 'PD lesson flow');
    // printing: no icon on paper
    await p.emulateMedia({ media: 'print' });
    ok(await p.evaluate(() => getComputedStyle(document.getElementById('awFullLink')).display === 'none'), 'print: the icon is not on paper');
    await p.emulateMedia({ media: 'screen' });
    await p.goto(`${B}/lessons/feedback.html`); await p.waitForTimeout(800);
    await icon(p, 'feedback');
    await p.selectOption('#fType', 'tool'); await p.selectOption('#fStatus', 'all'); await p.fill('#fText', 'ruler'); await p.waitForTimeout(200);
    const u3 = await clickLink(p);
    const f3 = await fresh(u3); await f3.n.waitForTimeout(800);
    const s3 = await f3.n.evaluate(() => ({ t: document.getElementById('fType').value, st: document.getElementById('fStatus').value, q: document.getElementById('fText').value }));
    ok(s3.t === 'tool' && s3.st === 'all' && s3.q === 'ruler', `feedback: the new tab keeps the filters (${JSON.stringify(s3)})`);
    await f3.c.close(); await ctx.close();
  }
  // a lesson's Group page: retired (Tim, 12 Dec), group.html opens the lesson's Short lesson (index.html#short)
  {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); const p = await ctx.newPage();
    await p.goto(`${B}/lessons/g3-add-and-subtract-1s-10s-100s-and-1000s/group.html`);
    await p.waitForFunction(() => /index\.html#short$/.test(location.href) && window.AwsajShort && document.querySelector('#shBox.open'), null, { timeout: 20000 }).catch(() => { });
    ok(await p.evaluate(() => /index\.html#short$/.test(location.href) && !!document.querySelector('#shBox.open')), 'group page: it opens the lesson with the Short lesson panel open');
    await ctx.close();
  }
  // a tool page (the Regenerate demo): the type, example, version code and view
  {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    await p.goto(`${B}/lessons/regen/demo.html`); await p.waitForSelector('#type option', { state: 'attached', timeout: 20000 }); await p.waitForTimeout(600);
    const tv = await p.evaluate(() => [...document.querySelectorAll('#type option')].map(o => o.value)[2]);
    await p.selectOption('#type', tv); await p.waitForTimeout(300);
    const ov = await p.evaluate(() => [...document.querySelectorAll('#opt option')].map(o => o.value).slice(-1)[0]);
    await p.selectOption('#opt', ov); await p.waitForTimeout(300);
    await icon(p, 'tool page');
    if (SHOT) await p.screenshot({ path: SHOT + '/tool.png' });
    const u = await clickLink(p);
    const f = await fresh(u); await f.n.waitForSelector('#type option', { state: 'attached', timeout: 20000 }); await f.n.waitForTimeout(600);
    const s = await f.n.evaluate(() => ({ t: document.getElementById('type').value, o: document.getElementById('opt').value }));
    ok(s.t === tv && s.o === ov, `tool page: the new tab is on the same type and example (${tv}/${ov} -> ${JSON.stringify(s)})`);
    ok(!errs.length && !f.n.errs.length, `tool page: no page errors (${errs.concat(f.n.errs).slice(0, 2).join(' | ')})`);
    await f.c.close(); await ctx.close();
  }
  // PD mode: the link is the toolbar's icon; the new tab shows the same view with the site frame on the same page and view
  {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); const p = await ctx.newPage();
    await p.route(/docs\.google\.com/, r => r.fulfill({ status: 200, contentType: 'text/html', body: '<p>deck</p>' }));
    await p.goto(`${B}/pd-mode.html?show=site`); await p.waitForTimeout(500);
    const fr = p.frame({ url: /index\.html/ }) || p.frames()[1];
    await fr.waitForSelector('#maTop', { timeout: 30000 }); await fr.click('#maTop [data-grade="G4"]'); await fr.waitForTimeout(800);
    const bt = await p.evaluate(() => { const e = document.querySelector('[data-fulllink]'); const r = e && e.getBoundingClientRect(); return e && { w: r.width, h: r.height, t: e.title, corner: !!document.getElementById('awFullLink') }; });
    ok(bt && bt.w >= 44 && bt.h >= 44 && bt.t === TIP && !bt.corner, `PD mode: the toolbar's icon is the link, no corner icon over the frames (${JSON.stringify(bt)})`);
    ok(!(await fr.$('#awFullLink')), 'PD mode: no icon inside the site frame');
    if (SHOT) await p.screenshot({ path: SHOT + '/pd-mode.png' });
    const u = await clickLink(p, '[data-fulllink]');
    const f = await fresh(u, n => n.route(/docs\.google\.com/, r => r.fulfill({ status: 200, contentType: 'text/html', body: '<p>deck</p>' })));
    await f.n.waitForTimeout(500);
    const ff = f.n.frames().find(x => /index\.html/.test(x.url()));
    if (ff) await ff.waitForSelector('#maTop', { timeout: 30000 }).catch(() => null);
    await f.n.waitForTimeout(800);
    const s = await f.n.evaluate(() => ({ site: !document.getElementById('fSite').hidden, pressed: document.getElementById('bSite').getAttribute('aria-pressed') }));
    const g = ff ? await ff.evaluate(() => { try { return JSON.parse(localStorage.getItem('awsaj_route')).g; } catch (e) { return null; } }) : null;
    ok(s.site && s.pressed === 'true' && g === 'G4', `PD mode: the new tab shows the site, on G4 (${JSON.stringify(s)} ${g})`);
    await f.c.close(); await ctx.close();
  }
  await b.close();
  console.log(`fullscreen_link: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
