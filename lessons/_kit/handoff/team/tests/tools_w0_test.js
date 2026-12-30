/* Wave 0 tool kit checks (lessons/player/tk, TOOL_DESIGN.md "Touch + Context"), ported from the WY checks in
   lessons/_kit/handoff/fable/tool-looks/test_tool_looks.js to the real player on real lessons.
     node lessons/_kit/handoff/team/tests/tools_w0_test.js PORT [--shots]     (serve the repo root: python3 -m http.server PORT)
   A. 15 lessons (PK-G5) that name numberline / bundles / decimalgrid in their best, support or Tools rows, at 1920x1080 (light)
      and 1366x768 (dark): the guide's button opens the kit window loaded with the problem's values; no console errors; no
      page horizontal scroll; the problem keeps its place and size (opening a tool never moves, shrinks or clips the lesson)
      and is not covered when there is room; every control in the window is at least 44 px; the window is on screen.
   B. One lesson per tool, both sizes, light and dark: gestures (drag, ring, paint, from-to), bubbles (2-4 actions, hints,
      why-disabled toast), header ? -> shown -> keypad / digit picker / choice, 👁 show / hide, undo (30), start again,
      help steps + teacher tips + Show me (ghost finger, no change), coach marks (one at a time, remembered, reset in ⚙),
      recolour by bubble and by the 🪄 magic pen (survives a redraw, follows the material), ink on the tool (state unchanged,
      moves with A+, kept on re-open, cleared by ✕), A− / A+, dock / float, keyboard, remembering after a reload,
      💬 feedback payload (mocked /api/feedback), mount(container) for the A+ layout, ⚙ New tools (beta) off = old tools.
   Screenshots (jpg, deviceScaleFactor 1) with --shots: lessons/_kit/handoff/team/qa/tools-w0/. Exit 1 on any failure. */
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path'), fs = require('fs');
const argv = process.argv.slice(2), SHOTS = argv.includes('--shots');
const PORT = argv.find(a => /^\d+$/.test(a)) || 8770, BASE = `http://localhost:${PORT}`;
const OUT = path.join(__dirname, '..', 'qa', 'tools-w0') + '/';
if (SHOTS) fs.mkdirSync(OUT, { recursive: true });
const ONLY = (process.env.ONLY || 'A,B,C').split(',');
const LESSONS = [
  'pk-continue-patterns-beyond-10-10-13', 'k-1-more', 'k-20-30-40-and-50', 'g1-10-more-10-less', 'g1-10s-on-the-number-line-to-100',
  'g2-add-10s-across-a-100', 'g3-fractions-on-a-number-line', 'g3-compare-decimals', 'g3-hundredths-as-decimals',
  'g4-add-and-subtract-decimals-across-1', 'g4-10-100-1000-10000-100000-more-or-less', 'g4-convert-improper-fractions-to-mixed-numbers',
  'g5-multiply-fractions-by-fractions', 'g5-add-and-subtract-decimals', 'g5-2-step-function-machines'];
const KEYS = ['numberline', 'bundles', 'decimalgrid'];
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const eq = (a, b, m) => ok(JSON.stringify(a) === JSON.stringify(b), `${m}: got ${JSON.stringify(a)}, want ${JSON.stringify(b)}`);
const shot = async (pg, name) => { if (SHOTS) await pg.screenshot({ path: OUT + name + '.jpg', type: 'jpeg', quality: 82, animations: 'disabled' }); };

async function page(b, W, H, theme, opts = {}) {
  const ctx = await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  await ctx.addInitScript(([theme, tips]) => {
    try { if (sessionStorage.getItem('tkInit')) return; sessionStorage.setItem('tkInit', '1'); } catch (e) { return; }
    localStorage.setItem('awsajPlayer:toolTheme', JSON.stringify(theme)); localStorage.setItem('awsajTK:bubbleStay', '1');  // these suites test each action; bubble_close_test.js tests closing
    if (!tips) localStorage.setItem('awsajPlayer:toolTips', '0');
  }, [theme, !!opts.tips]);
  const pg = await ctx.newPage();
  pg.errs = []; pg.posts = [];
  pg.on('pageerror', e => pg.errs.push(String(e)));
  pg.on('console', m => { if (m.type() === 'error' && !/favicon|Failed to load resource/.test(m.text())) pg.errs.push(m.text()); });
  await pg.route(/workers\.dev|\/api\//, async r => {
    const q = r.request(), u = new URL(q.url());
    if (q.method() === 'OPTIONS') return r.fulfill({ status: 204, headers: { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*' } });
    if (q.method() === 'POST' && u.pathname === '/api/feedback') { pg.posts.push(JSON.parse(q.postData())); return r.fulfill({ status: 200, headers: { 'access-control-allow-origin': '*' }, contentType: 'application/json', body: '{"ok":true}' }); }
    return r.fulfill({ status: 200, headers: { 'access-control-allow-origin': '*' }, contentType: 'application/json', body: '{}' });
  });
  return pg;
}
async function go(pg, slug, i) {
  await pg.goto('about:blank'); await pg.goto(`${BASE}/lessons/${slug}/index.html#slide=${i + 1}`); await pg.waitForTimeout(700);
  await pg.evaluate(() => { if (!document.getElementById('guide').classList.contains('open')) window.AwsajPlayer.guide(true); });
  await pg.waitForTimeout(250);
}
// the first slide whose guide notes name the tool (best, support or Tools row), and that problem's set-up
const findSlide = (pg, k) => pg.evaluate(k => (window.LESSON.guideSlides || []).findIndex(h => (h || '').includes(`&quot;k&quot;: &quot;${k}&quot;`)), k);
async function openFromGuide(pg, k) {
  return pg.evaluate(k => {
    const b = document.querySelector(`#guide .gbb[data-k="${k}"]`);
    if (b) { b.click(); return 'best'; }
    for (const box of document.querySelectorAll('#guideBody .gtools')) {
      const P = window.AwsajPlayer, bs = [...box.querySelectorAll('.gtb')];
      const labs = bs.map(x => x.textContent), want = P.TOOLS[k][0];
      const i = labs.indexOf(want); if (i >= 0) { bs[i].click(); return 'tools'; }
    }
    // the problem's set-up is on another problem of the slide: open it as its button would
    const h = window.LESSON.guideSlides[window.AwsajPlayer.nav.cur()] || '', m = h.match(new RegExp('\\{&quot;k&quot;: &quot;' + k + '&quot;[^}]*\\}'));
    if (m) { const t = document.createElement('textarea'); t.innerHTML = m[0]; window.AwsajPlayer.TOOLS[k][1](JSON.parse(t.value)); return 'cfg'; }
    return '';
  }, k);
}
const tkState = pg => pg.evaluate(() => { const t = window.AwsajTK.last; return t ? JSON.parse(JSON.stringify(t.s)) : null; });
const S = (pg, k) => pg.evaluate(k => { const p = document.querySelector(`.panel.wyp[data-tk="${k}"]`); return p && p._tk ? JSON.parse(JSON.stringify(p._tk.s)) : null; }, k);
// loaded values: the state matches the problem's set-up
function loaded(k, s, cfg) {      // on a problem's own Show me plan its numbers and its end are checked in every lesson by lessons/_kit/tool_check.js
  const n = v => typeof v === 'number' ? v : parseFloat(String(v).replace(/,/g, ''));
  if (k === 'bundles') return s.t === Math.min(30, Math.round(n(cfg.tens) || 0)) && s.o === Math.min(40, Math.round(n(cfg.ones) || 0));
  if (k === 'decimalgrid') {
    const t = s.c.split('').filter(x => x !== '0').length, want = (n(cfg.shaded) || 0) + (n(cfg.shaded2) || 0);
    return cfg.grid != null ? t === want || s.n !== +cfg.grid : Math.abs(t * 100 / s.n - want) < 1e-6 || t === Math.min(want, 3 * s.n);
  }
  if (k === 'numberline') {
    const js = (cfg.jumps || []).filter(j => Array.isArray(j)).length, ms = (cfg.marks != null ? [].concat(cfg.marks) : cfg.mark != null ? [cfg.mark] : []).length;
    return (cfg.from == null || Math.abs(s.a - n(cfg.from)) < 1e-9 || n(cfg.from) > n(cfg.to)) && (cfg.to == null || Math.abs(s.z - n(cfg.to)) < 1e-9 || n(cfg.from) > n(cfg.to)) && s.jumps.length === js && s.marks.length <= ms;
  }
  return false;
}
// layout: on screen, no page horizontal scroll, every visible control in the window / popover at least 44 px
const layout = (pg, sel) => pg.evaluate(sel => {
  const p = document.querySelector(sel), r = p ? p.getBoundingClientRect() : null;
  const small = [...document.querySelectorAll(sel + ' button, .wy-pop button, .wy-coach button')].filter(b => b.offsetParent && b.getClientRects().length)
    .map(b => { const q = b.getBoundingClientRect(); return { t: (b.title || b.textContent || b.className).trim().slice(0, 24), w: Math.round(q.width), h: Math.round(q.height) }; })
    .filter(q => Math.min(q.w, q.h) < (innerWidth < 1200 ? 39.5 : 43.5));
  return { on: !!r && r.left >= -1 && r.top >= -1 && r.right <= innerWidth + 1 && r.bottom <= innerHeight + 1, hscroll: document.documentElement.scrollWidth > innerWidth + 1, small };
}, sel);
const probRect = pg => pg.evaluate(() => { const el = document.querySelector('#stage section.on .picked') || document.querySelector('#stage section.on .wcell, #stage section.on .acell, #stage section.on .ccell, #stage section.on .ylist > li, #stage section.on .ecell') || document.querySelector('#stage section.on');
  const r = el.getBoundingClientRect(); return { l: Math.round(r.left), t: Math.round(r.top), r: Math.round(r.right), b: Math.round(r.bottom), picked: el.classList.contains('picked') }; });

/* ================================================================ A. real lessons: open from the guide */
async function partA(b) {
  for (const [W, H, theme] of [[1920, 1080, 'light'], [1366, 768, 'dark']]) {
    const pg = await page(b, W, H, theme);
    for (const slug of LESSONS) {
      for (const k of KEYS) {
        await pg.goto(`${BASE}/lessons/${slug}/index.html`); await pg.waitForTimeout(300);
        const i = await findSlide(pg, k); if (i < 0) continue;
        await go(pg, slug, i);
        const r0 = await probRect(pg);
        const how = await openFromGuide(pg, k);
        await pg.waitForTimeout(450);
        const L = `${slug} ${W} ${k}`;
        const info = await pg.evaluate(k => { const p = document.querySelector(`.panel[data-tool="${k}"], .panel.wyp[data-tk="${k}"]`); return p ? { wy: p.classList.contains('wyp'), cfg: p._tool && p._tool.cfg, tk: p.dataset.tk, plan: !!(p._tk && p._tk.dplan) } : null; }, k);
        ok(info && info.wy && info.tk === k, `${L}: opened the kit window (${how}) ${JSON.stringify(info)}`);
        if (!info || !info.wy) continue;
        const s = await S(pg, k);
        ok(info.plan || loaded(k, s, info.cfg || {}), `${L}: values loaded from the problem ${JSON.stringify(info.cfg)} -> ${JSON.stringify(k === 'decimalgrid' ? { n: s.n, c: s.c.replace(/0/g, '').length } : k === 'bundles' ? { t: s.t, o: s.o } : { a: s.a, z: s.z, j: s.jumps.length, m: s.marks.length })}`);
        const lay = await layout(pg, `.panel.wyp[data-tk="${k}"]`);
        ok(lay.on, `${L}: window on screen`); ok(!lay.hscroll, `${L}: no page horizontal scroll`); ok(!lay.small.length, `${L}: controls >= 44 px ${JSON.stringify(lay.small)}`);
        const r1 = await probRect(pg);
        const inA = await pg.evaluate(() => document.documentElement.classList.contains('aplus'));      // A+: the slide gets smaller and the tool sits beside it
        const tr = inA && await pg.evaluate(k => { const q = document.querySelector(`.panel.wyp[data-tk="${k}"]`).getBoundingClientRect(); return { l: q.left, t: q.top, r: q.right, b: q.bottom }; }, k);
        if (inA) ok(r1.r <= tr.l + 1 || tr.r <= r1.l + 1 || r1.b <= tr.t + 1 || tr.b <= r1.t + 1, `${L}: the tool covers the problem ${JSON.stringify([r1, tr])}`);
        else ok(r1.l === r0.l && r1.t === r0.t && r1.r === r0.r && r1.b === r0.b, `${L}: the problem kept its place and size ${JSON.stringify([r0, r1])}`);
        ok(r1.l >= 0 && r1.t >= 0 && r1.r <= W && r1.b <= H, `${L}: the problem is on screen`);
        // the picked problem is not covered when the free space beside / under it can hold the tool
        const cov = await pg.evaluate(([k, pr]) => { const q = document.querySelector(`.panel.wyp[data-tk="${k}"]`).getBoundingClientRect();
          const ov = Math.max(0, Math.min(q.right, pr.r) - Math.max(q.left, pr.l)) * Math.max(0, Math.min(q.bottom, pr.b) - Math.max(q.top, pr.t));
          const room = Math.max(innerWidth - 4 - pr.r, pr.l - 4) >= 430 || Math.max(innerHeight - 68 - pr.b, pr.t - 60) >= 400; return { ov, room }; }, [k, r1]);
        ok(!r1.picked || !cov.room || cov.ov === 0, `${L}: the picked problem stays fully visible ${JSON.stringify(cov)}`);
        if (SHOTS && ((W === 1920 && /^(k-20|g4-add-and|g2-add-10s)/.test(slug)) || (W === 1366 && /^(g3-fractions|g5-add-and|g1-10-more)/.test(slug)))) await shot(pg, `A-${W}-${theme}-${slug}-${k}`);
        await pg.evaluate(() => document.querySelectorAll('.panel').forEach(p => { const x = p.querySelector('.ph .x'); if (x) x.click(); else p.remove(); }));
      }
    }
    ok(!pg.errs.length, `A ${W}: no console errors ${pg.errs.slice(0, 3)}`);
    await pg.context().close();
  }
}

/* ================================================================ B. one lesson per tool: the whole design system */
const scr = (pg, k, x, y) => pg.evaluate(([k, x, y]) => document.querySelector(`.panel.wyp[data-tk="${k}"]`)._tk.toScreen(x, y), [k, x, y]);
async function drag(pg, a, b2, steps = 10) { await pg.mouse.move(a[0], a[1]); await pg.mouse.down(); await pg.mouse.move(b2[0], b2[1], { steps }); await pg.mouse.up(); await pg.waitForTimeout(120); }
async function click(pg, p) { await pg.mouse.click(p[0], p[1]); await pg.waitForTimeout(120); }
async function kp(pg, digits) { for (const d of digits) await pg.click(`.wy-kp [data-k="${d}"]`); await pg.click('.wy-kp [data-k="ok"]'); await pg.waitForTimeout(120); }
const bubTitle = pg => pg.evaluate(() => { const b = document.querySelector('.wy-bub .wy-bt'); return b ? b.textContent : null; });
async function common(pg, k, L) {
  const P = `.panel.wyp[data-tk="${k}"]`;
  // 👁 show / hide goes back exactly
  const q0 = await pg.locator(`${P} .wy-f .q`).count();
  if (await pg.evaluate(P => { const e = document.querySelector(P + ' .wy-eye'); return !e || e.hidden; }, P)) ok(q0 === 0, `${L}: nothing hidden, so no Show answer button`);
  else {
    await pg.click(`${P} .wy-eye`); ok(await pg.locator(`${P} .wy-f .q`).count() === 0, `${L}: 👁 shows every value`);
    await pg.click(`${P} .wy-eye`); eq(await pg.locator(`${P} .wy-f .q`).count(), q0, `${L}: 👁 hide goes back`);
  }
  // undo / start again
  const s0 = await S(pg, k);
  // help: steps, back / next, teacher tips, Show me plays a ghost finger and changes nothing
  await pg.click(`${P} .wyhelp`); ok(await pg.isVisible('.wy-help'), `${L}: ? opens the help`);
  const step = () => pg.evaluate(() => (document.querySelector('.wy-help') || {}).dataset.step);
  eq(await step(), '0', `${L}: help starts at step 1`);
  const nSteps = await pg.evaluate(k => document.querySelector(`.panel.wyp[data-tk="${k}"]`)._tk.def.help.length, k);
  ok(nSteps >= 3 && nSteps <= 7, `${L}: 3 to 7 help steps (${nSteps})`);
  ok((await pg.textContent('.wy-say')).length > 20, `${L}: help step has words`); ok(await pg.isVisible('.wy-demo svg'), `${L}: help step has a demo`);
  const hl = await layout(pg, P); ok(!hl.small.length, `${L}: help controls >= 44 px ${JSON.stringify(hl.small)}`);
  await pg.click('.wy-help [data-h="next"]'); eq(await step(), '1', `${L}: help next`); await pg.click('.wy-help [data-h="back"]'); eq(await step(), '0', `${L}: help back`);
  await pg.click('.wy-help [data-ht="teach"]'); ok(await pg.locator('.wy-tips li').count() >= 3, `${L}: teacher tips`); await pg.click('.wy-help [data-ht="use"]');
  await pg.click('.wy-help [data-h="next"]'); await pg.click('.wy-help [data-h="next"]'); eq(await step(), '2', `${L}: help step 3`);
  await shot(pg, `B-help-${L.replace(/ /g, '-')}`);
  await pg.click('.wy-help [data-h="show"]'); await pg.waitForSelector('.wy-hand', { timeout: 1500 }).catch(() => { });
  ok(await pg.isVisible('.wy-hand'), `${L}: Show me plays a ghost finger`);
  eq(await S(pg, k), s0, `${L}: Show me does not change the tool`);
  await pg.waitForSelector('.wy-hand', { state: 'detached', timeout: 6000 }).catch(() => { }); await pg.waitForSelector('.wy-help', { timeout: 2000 }).catch(() => { });
  eq(await step(), '2', `${L}: help comes back at the same step`);
  await pg.keyboard.press('Escape'); ok(await pg.isHidden('.wy-help'), `${L}: Escape closes the help`);
  const bad = await pg.evaluate(k => { const t = document.querySelector(`.panel.wyp[data-tk="${k}"]`)._tk; return t.def.help.map((st, i) => { const r = st.show(t); return r && r.pts.length && r.pts.every(Boolean) ? -1 : i; }).filter(i => i >= 0); }, k);
  eq(bad, [], `${L}: every help step has a Show me target`);
  // A- / A+ zoom the type (the picture re-fits; never transform-scaled)
  const fz = () => pg.evaluate(P => parseFloat(getComputedStyle(document.querySelector(P + ' .wy-eye')).fontSize), P);
  const z0 = await fz(); await pg.click(`${P} .ph .zp`); const z1 = await fz();
  ok(z1 > z0, `${L}: A+ makes the writing bigger (${z0} -> ${z1})`);
  await pg.click(`${P} .ph .zm`); await pg.click(`${P} .ph .zm`); ok(await fz() < z0, `${L}: A- makes it smaller`); await pg.click(`${P} .ph .zp`);
  ok(await pg.evaluate(P => !document.querySelector(P).style.transform && !document.querySelector(P + ' .pb2').style.zoom, P), `${L}: drawn 1:1 (no transform, no zoom)`);
  // ink on the tool: draws without changing the state, scales with A+, kept on re-open, cleared by ✕
  await pg.click(`${P} .wyink`); ok(await pg.isVisible(`${P} .wy-inkbar`), `${L}: ✎ shows the ink bar`);
  ok(await pg.isHidden(`${P} .wy-vals`), `${L}: the ink bar replaces the header`);
  const pr = await pg.evaluate(P => { const r = document.querySelector(P + ' .wy-svg svg').getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; }, P);
  const sBefore = await S(pg, k);
  await drag(pg, [pr[0] + pr[2] * 0.3, pr[1] + pr[3] * 0.4], [pr[0] + pr[2] * 0.6, pr[1] + pr[3] * 0.6]);
  const sAfter = await S(pg, k); eq(sAfter.ink.length, 1, `${L}: a pen stroke is stored on the tool`);
  delete sAfter.ink; delete sBefore.ink; eq(sAfter, sBefore, `${L}: drawing does not change the tool`);
  const inkBox = () => pg.evaluate(P => { const e = document.querySelector(P + ' .wy-ink path'); if (!e) return null; const r = e.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)]; }, P);
  const ib0 = await inkBox(); ok(!!ib0, `${L}: the stroke is drawn on the tool`);
  await shot(pg, `B-ink-${L.replace(/ /g, '-')}`);
  await pg.click(`${P} .wy-inkbar [data-ink="done"]`); ok(await pg.isVisible(`${P} .wy-vals`), `${L}: Done goes back to the tool`);
  const w0 = await pg.evaluate(P => document.querySelector(P).offsetWidth, P);
  const h0 = await pg.evaluate(P => document.querySelector(P).offsetHeight, P);
  await pg.evaluate(([P, w, h]) => { const p = document.querySelector(P); p.style.width = Math.round(w * 0.75) + 'px'; p.style.height = Math.round(h * 0.75) + 'px'; }, [P, w0, h0]); await pg.waitForTimeout(250);
  const ib1 = await inkBox(); ok(ib1 && ib0 && ib1[0] < ib0[0], `${L}: the ink scales with the tool (${ib0} -> ${ib1})`);
  await pg.evaluate(([P, w, h]) => { const p = document.querySelector(P); p.style.width = w + 'px'; p.style.height = h + 'px'; }, [P, w0, h0]); await pg.waitForTimeout(150);
  // keyboard: Tab reaches a part, Enter opens its bubble, Escape closes it
  await pg.evaluate(P => document.querySelector(P + ' .wy-svg [tabindex="0"]').focus(), P); await pg.keyboard.press('Enter');
  ok(await pg.isVisible('.wy-bub'), `${L}: Enter on a focused part opens its bubble`);
  await pg.keyboard.press('Escape'); ok(await pg.isHidden('.wy-bub'), `${L}: Escape closes the bubble`);
}
async function reopenInk(pg, k, cfg, L) {
  const P = `.panel.wyp[data-tk="${k}"]`;
  await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, cfg]); await pg.waitForTimeout(300);
  eq((await S(pg, k)).ink.length, 1, `${L}: the ink is kept when the tool opens again on this problem`);
  const keep = await S(pg, k);
  await pg.click(`${P} .ph .x`); await pg.waitForTimeout(150);
  await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, cfg]); await pg.waitForTimeout(300);
  const s = await S(pg, k); eq(s.ink.length, 0, `${L}: ✕ clears the tool's ink`);
  delete s.ink; delete keep.ink; delete s.seen; delete keep.seen; eq(s, keep, `${L}: ✕ keeps the values for this problem`);
}
async function feedbackCheck(pg, k, L) {
  const P = `.panel.wyp[data-tk="${k}"]`;
  await pg.click(`${P} .ph .pfb`); await pg.waitForTimeout(200);
  const fb = await pg.evaluate(() => ({ open: document.getElementById('fbm').classList.contains('open'), tool: document.getElementById('fbOnTool').textContent, label: document.getElementById('fbOnLabel').textContent, on: [...document.querySelectorAll('#fbScope .on')].map(x => x.dataset.s) }));
  ok(fb.open && (/Tool:/.test(fb.tool) || (fb.label || '').trim().length > 0) && fb.on.includes('tool'), `${L}: 💬 opens the tool feedback ${JSON.stringify(fb)}`);
  await pg.fill('#fbText', 'kit test note'); await pg.click('#fbSend'); await pg.waitForTimeout(400);
  const post = pg.posts.filter(x => x.text === 'kit test note').pop();
  ok(post && post.type === 'tool' && post.tool === k && post.toolState && (typeof post.toolState === 'object' || /^\{/.test(post.toolState)), `${L}: feedback payload names the tool and its state ${JSON.stringify(post && { type: post.type, tool: post.tool, state: post.toolState })}`);
}
async function dockCheck(pg, k, L) {
  const P = `.panel.wyp[data-tk="${k}"]`;
  await pg.evaluate(() => window.AwsajDock.dock()); await pg.waitForTimeout(400);
  const d = await pg.evaluate(P => { const p = document.querySelector(P), x = p.querySelector('.ph .x').getBoundingClientRect(), t = document.elementFromPoint(x.left + x.width / 2, x.top + x.height / 2);
    return { docked: p.dataset.docked, tf: p.style.transform, w: p.offsetWidth, hit: !!t && !!t.closest('.x'), right: Math.round(p.getBoundingClientRect().right), hs: document.documentElement.scrollWidth > innerWidth + 1 }; }, P);
  ok(d.docked === '1' && !d.tf && d.hit && !d.hs, `${L}: docked in the column, drawn 1:1, ✕ reachable ${JSON.stringify(d)}`);
  await shot(pg, `B-docked-${L.replace(/ /g, '-')}`);
  await pg.evaluate(() => window.AwsajDock.float()); await pg.waitForTimeout(300);
  const f = await pg.evaluate(P => ({ docked: document.querySelector(P).dataset.docked || '', tf: document.querySelector(P).style.transform }), P);
  ok(!f.docked && !f.tf, `${L}: floats again ${JSON.stringify(f)}`);
}

async function bundlesB(pg, W, theme) {
  const L = `bundles ${W} ${theme}`, k = 'bundles', P = `.panel.wyp[data-tk="${k}"]`, slug = 'k-20-30-40-and-50';
  await pg.goto(`${BASE}/lessons/${slug}/index.html`); await pg.waitForTimeout(300);
  const i = await findSlide(pg, k); await go(pg, slug, i);
  const cfg = { k, tens: 3, ones: 12 };
  await pg.evaluate(c => window.AwsajPlayer.TOOLS.bundles[1](c), cfg); await pg.waitForTimeout(400);
  const bun = async () => { const s = await S(pg, k); return [s.h, s.t, s.o]; };
  eq(await bun(), [0, 3, 12], `${L}: opens with the problem's 3 tens 12 ones`);
  const box = (c, n) => pg.evaluate(([c, n]) => { const t = document.querySelector('.panel.wyp[data-tk="bundles"]')._tk, b = t.def.box(t.s, c, n); return t.toScreen(b[0] + b[2] / 2, b[1] + b[3] / 2); }, [c, n]);
  const cols = () => pg.evaluate(() => { const t = document.querySelector('.panel.wyp[data-tk="bundles"]')._tk; return t.def.cols(t.s); });
  // steppers on the headings
  await pg.click(`${P} .wy-step[data-c="o"][data-d="1"]`); eq(await bun(), [0, 3, 13], `${L}: + one`);
  await pg.click(`${P} .wy-step[data-c="o"][data-d="-1"]`); eq(await bun(), [0, 3, 12], `${L}: − one`);
  // tap a ten: a bubble with hints; break (bubble stays open, repeats)
  await click(pg, await box('t', 0)); ok(await pg.isVisible('.wy-bub'), `${L}: tap a ten opens its bubble`);
  const n = await pg.locator('.wy-bub .wy-act').count(); ok(n >= 2 && n <= 4, `${L}: 2-4 actions (${n})`);
  eq(await pg.locator('.wy-bub .wy-act small').count(), n, `${L}: every action has a 1-line hint`);
  await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  // disabled "Make 1 hundred" says why
  await pg.click('.wy-bub [data-a="make"]', { force: true }); await pg.waitForTimeout(80);
  ok(/10 tens/.test(await pg.textContent(`${P} .wy-toast`).catch(() => '')), `${L}: a disabled action says why`);
  await pg.click('.wy-bub [data-a="brk"]'); eq(await bun(), [0, 2, 22], `${L}: bubble: break`);
  await pg.click('.wy-bub [data-a="brk"]'); eq(await bun(), [0, 1, 32], `${L}: bubble stays open: break again`);
  await pg.click('.wy-bub [data-a="brk"]', { force: true }); eq(await bun(), [0, 1, 32], `${L}: a disabled break does nothing`);
  ok(/break/i.test(await pg.textContent(`${P} .wy-toast`)), `${L}: a disabled break explains (too many ones)`);
  await pg.keyboard.press('Escape');
  await pg.click(`${P} .wy-tb[data-t="undo"]`); eq(await bun(), [0, 2, 22], `${L}: undo`);
  // gesture parity: drag a ten to the Ones = break
  const C = await cols();
  await drag(pg, await box('t', 0), await scr(pg, k, C.o[0] + C.o[1] / 2, 120)); eq(await bun(), [0, 1, 32], `${L}: drag a ten to the Ones breaks it`);
  // ring 10 ones = make 1 ten
  await drag(pg, await scr(pg, k, C.o[0] + 6, 8), await scr(pg, k, C.o[0] + C.o[1] - 6, 150), 12); eq(await bun(), [0, 2, 22], `${L}: ring 10 ones makes a ten`);
  // ring 4 ones: the group bubble; colour the group
  await drag(pg, await scr(pg, k, C.o[0] + 6, 8), await scr(pg, k, C.o[0] + 112, 150), 12);
  ok(/^4 ones/.test(await bubTitle(pg) || ''), `${L}: circle 4 ones: group bubble (${await bubTitle(pg)})`);
  await pg.click('.wy-bub [data-a="col"]'); await pg.click('.wy-sw [data-c="#1E88E5"]');
  eq((await S(pg, k)).col.o.slice(0, 5), ['#1E88E5', '#1E88E5', '#1E88E5', '#1E88E5', null], `${L}: colour the circled group`);
  await pg.keyboard.press('Escape');
  // recolour a ten red by its bubble; a red ten breaks into 10 red ones (colour follows the material)
  await click(pg, await box('t', 0)); await pg.click('.wy-bub [data-a="col"]');
  ok(await pg.isVisible('.wy-sw'), `${L}: Colour shows the swatches`); eq(await pg.locator('.wy-sw button').count(), 7, `${L}: 6 colours + no colour`);
  await pg.click('.wy-sw [data-c="#E53935"]'); eq((await S(pg, k)).col.t[0], '#E53935', `${L}: colour a ten red`);
  const fill = await pg.evaluate(() => document.querySelector('.panel.wyp[data-tk="bundles"] .it[data-it="t"][data-k="0"] .st-stick').style.fill);
  ok(/229, 57, 53|e53935/i.test(fill), `${L}: the red ten is drawn red (${fill})`);
  await pg.click(`${P} .wy-step[data-c="t"][data-d="1"]`).catch(() => { }); await pg.keyboard.press('Escape');
  eq((await S(pg, k)).col.t[0], '#E53935', `${L}: the colour survives a redraw and a value change`);
  await click(pg, await box('t', 0)); await pg.click('.wy-bub [data-a="brk"]'); await pg.keyboard.press('Escape');
  { const s = await S(pg, k); ok(s.col.o.slice(-10).every(x => x === '#E53935'), `${L}: a red ten breaks into 10 red ones`); }
  // 🪄 the player's magic pen colours the tool's part (by id, so it survives the redraw)
  await pg.evaluate(() => { window.AwsajMagic.setColor('#43A047'); if (window.AwsajMagic.mode() !== 'color') window.AwsajMagic.set('color'); });
  await click(pg, await box('t', 1));
  eq((await S(pg, k)).col.t[1], '#43A047', `${L}: 🪄 colours a ten`);
  await pg.evaluate(() => window.AwsajMagic.off());
  await pg.click(`${P} .wy-step[data-c="o"][data-d="1"]`); eq((await S(pg, k)).col.t[1], '#43A047', `${L}: the 🪄 colour survives a redraw`);
  // the 🪄 in the ink bar
  await pg.click(`${P} .wyink`); await pg.click(`${P} [data-ink="magic"]`); await click(pg, await box('t', 0));
  ok((await S(pg, k)).col.t[0] === '#E53935', `${L}: ink bar 🪄 colours a part (ink colour black -> red)`);
  await pg.click(`${P} [data-ink="pen"]`); await pg.click(`${P} [data-ink="done"]`);
  // header fields: ? -> shown -> keypad (tens), digit picker (hundreds), number keypad
  await pg.click(`${P} .wy-f [data-k="t"]`); ok(await pg.evaluate(P => document.querySelector(P + ' .wy-f [data-k="t"]').classList.contains('on'), P), `${L}: tap a ? shows the value`);
  await pg.click(`${P} .wy-f [data-k="t"]`); ok(await pg.isVisible('.wy-kp'), `${L}: tap a shown value opens the keypad`);
  ok(/0 to 30/.test(await pg.textContent('.wy-kp .kp-title')), `${L}: the keypad title gives the limit`);
  await kp(pg, '12'); eq((await S(pg, k)).t, 12, `${L}: tens keypad 12`);
  await pg.click(`${P} .wy-f [data-k="t"]`); await kp(pg, '99'); eq((await S(pg, k)).t, 12, `${L}: a number that does not fit is refused`);
  await pg.click(`${P} .wy-f [data-k="n"]`); await pg.click(`${P} .wy-f [data-k="n"]`); await kp(pg, '264'); eq(await bun(), [2, 6, 4], `${L}: number keypad 264 (the bucket appears)`);
  await pg.click(`${P} .wy-f [data-k="h"]`); await pg.click(`${P} .wy-f [data-k="h"]`); ok(await pg.isVisible('.wy-kp.digits'), `${L}: hundreds: digit picker`);
  await pg.click('.wy-kp [data-d="4"]'); eq((await S(pg, k)).h, 4, `${L}: hundreds digit picker 4`);
  await shot(pg, `B-bucket-${L.replace(/ /g, '-')}`);
  // drag a ten into the bucket needs 10 tens: set 12 tens, drag
  await pg.click(`${P} .wy-f [data-k="t"]`); await kp(pg, '12');
  const C2 = await cols();
  await drag(pg, await box('t', 0), await scr(pg, k, 190, 300)); eq(await bun(), [5, 2, 4], `${L}: drag a ten into the bucket makes a hundred`);
  await drag(pg, await box('h', 0), await scr(pg, k, C2.t[0] + 200, 200)); eq(await bun(), [4, 12, 4], `${L}: drag a hundred to the Tens breaks it`);
  // undo holds 30 moves
  for (let j = 0; j < 34; j++) await pg.evaluate(() => document.querySelector('.panel.wyp[data-tk="bundles"] .wy-step[data-c="o"][data-d="1"]').click());
  eq(await pg.evaluate(() => document.querySelector('.panel.wyp[data-tk="bundles"]')._tk.hist.length), 30, `${L}: undo keeps the last 30 moves`);
  // start again: back to the problem, colours cleared
  await pg.click(`${P} .wy-tb[data-t="reset"]`); { const s = await S(pg, k); eq([s.h, s.t, s.o], [0, 3, 12], `${L}: start again`); ok(!s.col.t.some(Boolean) && !s.ink.length, `${L}: start again clears colours and ink`); }
  await pg.click(`${P} .wy-tb[data-t="undo"]`); eq((await bun())[0], 4, `${L}: start again can be undone`);
  await pg.click(`${P} .wy-tb[data-t="reset"]`);
  const lay = await layout(pg, P); ok(lay.on && !lay.hscroll && !lay.small.length, `${L}: layout ${JSON.stringify(lay)}`);
  await common(pg, k, L);
  await reopenInk(pg, k, cfg, L);
  // remembered after a reload (this lesson + problem)
  await pg.click(`${P} .wy-step[data-c="t"][data-d="1"]`); await pg.waitForTimeout(300);
  const before = await bun();
  await pg.reload(); await pg.waitForTimeout(800); await pg.evaluate(c => window.AwsajPlayer.TOOLS.bundles[1](c), cfg); await pg.waitForTimeout(300);
  eq(await bun(), before, `${L}: the class's moves are remembered for this problem after a reload`);
  await feedbackCheck(pg, k, L);
  await dockCheck(pg, k, L);
  await pg.click(`${P} .ph .x`);
}

async function gridB(pg, W, theme) {
  const L = `decimalgrid ${W} ${theme}`, k = 'decimalgrid', P = `.panel.wyp[data-tk="${k}"]`, slug = 'g4-add-and-subtract-decimals-across-1';
  await pg.goto(`${BASE}/lessons/${slug}/index.html`); await pg.waitForTimeout(300);
  await go(pg, slug, await findSlide(pg, k));
  const cfg = { k, grid: 10, shaded: 3, shaded2: 4 };
  await pg.evaluate(c => window.AwsajPlayer.TOOLS.decimalgrid[1](c), cfg); await pg.waitForTimeout(400);
  const st = async () => { const s = await S(pg, k); return { n: s.n, a: s.c.split('').filter(x => x === '1').length, b: s.c.split('').filter(x => x === '2').length }; };
  eq(await st(), { n: 10, a: 3, b: 4 }, `${L}: opens with 3 tenths blue + 4 tenths orange`);
  const hdr = () => pg.evaluate(P => [...document.querySelectorAll(P + ' .wy-f button')].map(b => b.textContent.replace(/\s+/g, ' ').trim()), P);
  const h0 = await hdr(); ok(h0.includes('0.7') && h0.some(x => /0\.3 \+ 0\.4/.test(x)), `${L}: the reading (0.7, 0.3 + 0.4) ${h0}`);
  const lessonCol = await pg.evaluate(() => document.querySelector('.panel.wyp[data-tk="decimalgrid"] [data-u="0"]').style.fill);
  ok(/158, 203, 232|9ecbe8/i.test(lessonCol), `${L}: shaded in the lessons' blue (${lessonCol})`);
  const cell = i => pg.evaluate(i => { const t = document.querySelector('.panel.wyp[data-tk="decimalgrid"]')._tk, r = document.querySelector(`.panel.wyp[data-tk="decimalgrid"] [data-u="${i}"]`).getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }, i);
  // switch to hundredths keeps the shading (0.7 = 0.70)
  await pg.click(`${P} [data-mode="100"]`); eq(await st(), { n: 100, a: 30, b: 40 }, `${L}: tenths -> hundredths keeps the shading`);
  await pg.click(`${P} [data-mode="10"]`); eq(await st(), { n: 10, a: 3, b: 4 }, `${L}: and back`);
  // tap a tenth: bubble; shade up to here; unshade
  await click(pg, await cell(8)); ok(await pg.isVisible('.wy-bub'), `${L}: tap a tenth opens its bubble`);
  eq(await pg.locator('.wy-bub .wy-act small').count(), await pg.locator('.wy-bub .wy-act').count(), `${L}: every action has a hint`);
  await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await pg.click('.wy-bub [data-a="to"]'); eq(await st(), { n: 10, a: 5, b: 4 }, `${L}: shade up to here`);
  await pg.click('.wy-bub [data-a="off"]'); eq(await st(), { n: 10, a: 4, b: 4 }, `${L}: unshade this tenth`);
  // colour by the bubble (6 + the lessons' 2 shades)
  await pg.click('.wy-bub [data-a="col"]'); await pg.click('.wy-sw [data-c="#E53935"]');
  eq((await S(pg, k)).col['8'], '#E53935', `${L}: colour a tenth red (it is shaded too)`);
  await pg.keyboard.press('Escape');
  // cut into hundredths: the red tenth gives 10 red hundredths
  await pg.click(`${P} [data-mode="100"]`); { const s = await S(pg, k); ok([80, 85, 89].every(i => s.col[i] === '#E53935'), `${L}: a red tenth cut into 10 red hundredths`); }
  await pg.click(`${P} [data-mode="10"]`); eq((await S(pg, k)).col['8'], '#E53935', `${L}: joined back: the tenth is red`);
  // paint: drag across
  await pg.click(`${P} .wy-tb[data-t="reset"]`);
  await drag(pg, await cell(7), await cell(9)); eq(await st(), { n: 10, a: 6, b: 4 }, `${L}: paint across (8th to 10th tenth)`);
  ok(await pg.evaluate(() => !!document.querySelector('.panel.wyp[data-tk="decimalgrid"] .g-whole')), `${L}: a full grid is ringed "1 whole"`);
  await drag(pg, await cell(9), await cell(8)); eq(await st(), { n: 10, a: 4, b: 4 }, `${L}: paint from a shaded part unshades`);
  // 🪄
  await pg.evaluate(() => { window.AwsajMagic.setColor('#1E88E5'); if (window.AwsajMagic.mode() !== 'color') window.AwsajMagic.set('color'); });
  await click(pg, await cell(2)); eq((await S(pg, k)).col['2'], '#1E88E5', `${L}: 🪄 colours a tenth`);
  await click(pg, await cell(2)); eq((await S(pg, k)).col['2'] || null, null, `${L}: 🪄 the same colour again clears it`);
  await pg.evaluate(() => window.AwsajMagic.off());
  // decimal keypad with "."
  await pg.click(`${P} .wy-f [data-k="d"]`); ok(await pg.isVisible('.wy-kp [data-k="."]'), `${L}: the decimal keypad has "."`);
  await kp(pg, '.6'); eq((await st()).a + (await st()).b, 6, `${L}: type 0.6`);
  await pg.click(`${P} .wy-f [data-k="d"]`); await kp(pg, '1.5'); { const s = await S(pg, k); eq([s.G, s.c.replace(/0/g, '').length], [2, 15], `${L}: 1.5 draws 2 wholes`); }
  await pg.click(`${P} .wy-tb[data-t="reset"]`);
  // thousandths in G4
  ok(await pg.isVisible(`${P} [data-mode="1000"]`), `${L}: G4 has thousandths`);
  const lay = await layout(pg, P); ok(lay.on && !lay.hscroll && !lay.small.length, `${L}: layout ${JSON.stringify(lay)}`);
  await common(pg, k, L);
  await reopenInk(pg, k, cfg, L);
  await feedbackCheck(pg, k, L);
  await dockCheck(pg, k, L);
  await pg.click(`${P} .ph .x`);
  // inference from the problem: no grid in the set-up, 30 hundredths in a tenths problem -> 3 tenths
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.decimalgrid[1]({ k: 'decimalgrid', shaded: 30, label: 'Shade 0.3' })); await pg.waitForTimeout(300);
  eq(await st(), { n: 10, a: 3, b: 0 }, `${L}: no grid: reads 0.3 (tenths) from the problem`);
  await pg.click(`${P} .ph .x`);
}

async function lineB(pg, W, theme) {
  const L = `numberline ${W} ${theme}`, k = 'numberline', P = `.panel.wyp[data-tk="${k}"]`, slug = 'g2-add-10s-across-a-100';
  await pg.goto(`${BASE}/lessons/${slug}/index.html`); await pg.waitForTimeout(300);
  await go(pg, slug, await findSlide(pg, k));
  const cfg = { k, from: 0, to: 1000, step: 100, jumps: [[200, 500, '?'], [500, 700, '+200']], marks: [{ at: 900, show: '?', answer: '900' }] };
  await pg.evaluate(c => window.AwsajPlayer.TOOLS.numberline[1](c), cfg); await pg.waitForTimeout(400);
  let s = await S(pg, k); eq([s.a, s.z, s.step, s.jumps.length, s.shown, s.marks.length], [0, 1000, 100, 2, 0, 1], `${L}: opens with the problem's line, 2 jumps hidden, 1 mark`);
  const tick = v => pg.evaluate(v => { const t = document.querySelector('.panel.wyp[data-tk="numberline"]')._tk; return t.toScreen(t.G.X(v), t.G.lineY); }, v);
  const hdr = () => pg.evaluate(P => [...document.querySelectorAll(P + ' .wy-f button')].map(b => b.textContent.replace(/\s+/g, ' ').trim()), P);
  await pg.click(`${P} .wy-f [data-k="L"]`); ok((await hdr()).includes('700'), `${L}: Land on: 700 (the problem's answer) ${await hdr()}`);
  // tap the faint next jump (the next step), then the "?" of its size
  await pg.click(`${P} .nl-next[data-nj] path`, { force: true }).catch(async () => { await pg.click(`${P} .nl-next[data-nj]`, { force: true }); });
  eq((await S(pg, k)).shown, 1, `${L}: tap the faint jump shows it`);
  await pg.click(`${P} [data-q="j0"] rect`); ok((await S(pg, k)).rev.j0, `${L}: tap the jump's ? shows its size`);
  await pg.click(`${P} [data-nextj]`); eq((await S(pg, k)).shown, 2, `${L}: Next jump in the header`);
  // drag from 700 to 800: a new jump (+100)
  await pg.waitForTimeout(150);
  if (process.env.DBG) console.log(await pg.evaluate(async () => { const t = document.querySelector(".panel.wyp")._tk, p = t.toScreen(t.G.X(700), t.G.lineY), el = document.elementFromPoint(p[0], p[1]); return JSON.stringify({ p, el: el && el.outerHTML.slice(0, 150), pops: [...document.querySelectorAll(".wy-pop, .wy-coach")].map(x => x.className) }); }));
  await drag(pg, await tick(700), await tick(800)); s = await S(pg, k);
  eq([s.jumps.length, s.jumps[2] && s.jumps[2].a, s.jumps[2] && s.jumps[2].b], [3, 700, 800], `${L}: drag from 700 to 800 makes a jump`);
  // tap a number: bubble (jump here, start here, hide, colour)
  await click(pg, await tick(400)); ok(/400/.test(await bubTitle(pg) || ''), `${L}: tap 400 opens its bubble`);
  const n = await pg.locator('.wy-bub .wy-act').count(); ok(n >= 2 && n <= 4, `${L}: 2-4 actions (${n})`);
  eq(await pg.locator('.wy-bub .wy-act small').count(), n, `${L}: every action has a hint`);
  await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await pg.click('.wy-bub [data-a="jump"]'); s = await S(pg, k); eq([s.jumps.length, s.jumps[3].a, s.jumps[3].b], [4, 800, 400], `${L}: bubble: jump here from 800 (parity with the drag)`);
  await pg.click('.wy-bub [data-a="jump"]', { force: true }); ok(/already/.test(await pg.textContent(`${P} .wy-toast`).catch(() => '')), `${L}: disabled: you are already there`);
  await pg.click('.wy-bub [data-a="hide"]'); s = await S(pg, k); ok(s.hide[String(400e6)], `${L}: hide this number`);
  await pg.click('.wy-bub [data-a="col"]'); await pg.click('.wy-sw [data-c="#FB8C00"]'); eq((await S(pg, k)).col['v' + 400e6], '#FB8C00', `${L}: colour a number`);
  await pg.keyboard.press('Escape');
  // tap a jump: hide its size, colour it, take it away
  const jmid = await pg.evaluate(() => { const r = document.querySelector('.panel.wyp[data-tk="numberline"] .nl-jump[data-jump="1"] .nl-arc').getBoundingClientRect(); return [r.left + r.width / 2, r.top + 4]; });
  await click(pg, jmid); ok(/Jump/.test(await bubTitle(pg) || ''), `${L}: tap a jump opens its bubble`);
  await pg.click('.wy-bub [data-a="col"]'); await pg.click('.wy-sw [data-c="#43A047"]'); eq((await S(pg, k)).col.j1, '#43A047', `${L}: colour a jump`);
  const arc = await pg.evaluate(() => document.querySelector('.panel.wyp[data-tk="numberline"] .nl-jump[data-jump="1"] .nl-arc').style.stroke);
  ok(/67, 160, 71|43a047/i.test(arc), `${L}: the jump is drawn green (${arc})`);
  await pg.keyboard.press('Escape');
  // 🪄 on a jump
  await pg.evaluate(() => { window.AwsajMagic.setColor('#D81B60'); if (window.AwsajMagic.mode() !== 'color') window.AwsajMagic.set('color'); });
  await click(pg, jmid); eq((await S(pg, k)).col.j1, '#D81B60', `${L}: 🪄 colours a jump`);
  await pg.evaluate(() => window.AwsajMagic.off());
  // header: the answer field, range fields (keypad) and the numbers choice
  await pg.click(`${P} [data-f="z"]`); ok(await pg.isVisible('.wy-kp'), `${L}: tap the line's end: keypad`); await kp(pg, '2000');
  eq((await S(pg, k)).z, 2000, `${L}: the line now goes to 2,000`);
  await pg.click(`${P} [data-f="st"]`); await kp(pg, '1'); eq((await S(pg, k)).step, 100, `${L}: a step that makes too many parts is refused`);
  await pg.click(`${P} [data-f="lab"]`); ok(await pg.isVisible('.wy-kp.choice'), `${L}: numbers: a choice list`); await pg.click('.wy-kp [data-v="ends"]');
  eq((await S(pg, k)).lmode, 'ends', `${L}: just the ends`);
  await pg.click(`${P} .wy-tb[data-t="undo"]`); eq((await S(pg, k)).lmode, 'all', `${L}: undo`);
  await pg.click(`${P} .wy-tb[data-t="reset"]`); s = await S(pg, k); eq([s.z, s.jumps.length, s.shown, Object.keys(s.col).length], [1000, 2, 0, 0], `${L}: start again`);
  // 👁 plays every jump and shows every ?; hide goes back
  await pg.click(`${P} .wy-eye`); s = await S(pg, k); eq(s.shown, 2, `${L}: 👁 shows every jump`);
  ok(await pg.evaluate(() => !document.querySelector('.panel.wyp[data-tk="numberline"] .qbox')), `${L}: 👁 opens every ? on the picture`);
  await pg.click(`${P} .wy-eye`); eq((await S(pg, k)).shown, 0, `${L}: hide goes back to no jumps shown`);
  const lay = await layout(pg, P); ok(lay.on && !lay.hscroll && !lay.small.length, `${L}: layout ${JSON.stringify(lay)}`);
  await common(pg, k, L);
  await reopenInk(pg, k, cfg, L);
  await feedbackCheck(pg, k, L);
  await dockCheck(pg, k, L);
  await pg.click(`${P} .ph .x`);
  // fractions and decimals set-ups draw (stacked fraction labels; fixed places)
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.numberline[1]({ k: 'numberline', from: 0, to: 2, step: '1/4', labels: 'all', mark: '3/4' })); await pg.waitForTimeout(300);
  s = await S(pg, k); eq([s.D, s.marks.length, s.marks[0].v], [4, 1, 0.75], `${L}: step 1/4 = fraction ticks, mark 3/4`);
  ok(await pg.evaluate(() => document.querySelectorAll('.panel.wyp[data-tk="numberline"] .nl-lab line').length > 3), `${L}: fraction labels are stacked`);
  await shot(pg, `B-fractions-${L.replace(/ /g, '-')}`);
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.numberline[1]({ k: 'numberline', from: 2, to: 3, step: 0.1, decimals: 2, open: false, hide: [2.5] })); await pg.waitForTimeout(300);
  const labs = await pg.evaluate(() => [...document.querySelectorAll('.panel.wyp[data-tk="numberline"] .nl-lab text')].map(t => t.textContent));
  ok(labs.includes('2.10') && !labs.includes('2.50'), `${L}: decimals: 2 places, hide [2.5] shows a ? (${labs.slice(0, 4)})`);
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.numberline[1]({ k: 'numberline', open: true, from: 30, to: 60, jumps: [[34, 40, '+6'], [40, 52, '?', '+12']], answer: 52 })); await pg.waitForTimeout(300);
  s = await S(pg, k); eq([s.open, s.jumps.length, s.jumps[1].ans], [true, 2, '+12'], `${L}: open number line with a "?" jump and its answer`);
  await pg.click(`${P} .ph .x`);
}

async function partB(b) {
  for (const [W, H] of [[1920, 1080], [1366, 768]]) {
    for (const theme of ['light', 'dark']) { if (process.env.BV && process.env.BV !== W + '-' + theme) continue;
      const pg = await page(b, W, H, theme);
      for (const f of [bundlesB, gridB, lineB].filter(f => !process.env.BF || process.env.BF.split(',').includes(f.name))) {
        try { await f(pg, W, theme); } catch (e) { ok(false, `${f.name} ${W} ${theme}: ${String(e).slice(0, 300)}`); }
      }
      ok(!pg.errs.length, `B ${W} ${theme}: no console errors ${pg.errs.slice(0, 3)}`);
      await pg.context().close();
    }
  }
}

/* ================================================================ C. coach marks, settings, the old tools, mount() */
async function partC(b) {
  for (const [W, H, theme] of [[1920, 1080, 'light'], [1366, 768, 'dark']]) {
    const L = `C ${W} ${theme}`;
    const pg = await page(b, W, H, theme, { tips: true });
    await go(pg, 'g1-10-more-10-less', 3);
    await pg.evaluate(() => window.AwsajPlayer.TOOLS.bundles[1]({ k: 'bundles', tens: 4, ones: 3 })); await pg.waitForTimeout(800);
    ok(await pg.isVisible('.wy-coach'), `${L}: first-time tip shows`);
    eq(await pg.locator('.wy-coach').count(), 1, `${L}: one tip at a time`);
    ok(/Tip 1 of 3/.test(await pg.textContent('.wy-coach')), `${L}: tip 1 of 3`);
    const ring = await pg.evaluate(() => { const r = document.querySelector('.wy-ring').getBoundingClientRect(), c = document.querySelector('.wy-coach').getBoundingClientRect();
      return Math.max(0, Math.min(r.right, c.right) - Math.max(r.left, c.left)) * Math.max(0, Math.min(r.bottom, c.bottom) - Math.max(r.top, c.top)); });
    ok(ring === 0, `${L}: the tip never covers what it points at (${ring})`);
    const lay = await layout(pg, '.panel.wyp'); ok(!lay.small.length, `${L}: tip buttons >= 44 px`);
    await shot(pg, `C-coach-${W}-${theme}`);
    await pg.click('.wy-coach [data-c="ok"]'); ok(/Tip 2 of 3/.test(await pg.textContent('.wy-coach')), `${L}: next tip`);
    await pg.click('.wy-coach [data-c="ok"]'); ok(/Tip 3 of 3/.test(await pg.textContent('.wy-coach')), `${L}: tip 3 (the ? button)`);
    await pg.click('.wy-coach [data-c="ok"]'); ok(await pg.isHidden('.wy-coach'), `${L}: Got it closes the tips`);
    await pg.click('.panel.wyp .ph .x');
    await pg.evaluate(() => window.AwsajPlayer.TOOLS.bundles[1]({ k: 'bundles', tens: 4, ones: 3 })); await pg.waitForTimeout(800);
    ok(await pg.isHidden('.wy-coach'), `${L}: the tips are remembered on this device`);
    await pg.click('.panel.wyp .ph .x');
    // ⚙ settings: show the tool tips again, New tools (beta), tool colours
    await pg.click('#dockCfg'); await pg.waitForTimeout(150);
    ok(await pg.isVisible('#dockMenu [data-wy="beta"]'), `${L}: ⚙ has "New tools (beta)"`);
    ok(await pg.isChecked('#dockMenu [data-wy="beta"]'), `${L}: New tools are on by default`);
    await pg.click('#dockMenu [data-wy="again"]');
    await pg.click('body', { position: { x: 5, y: 300 } }).catch(() => { });
    await pg.evaluate(() => window.AwsajPlayer.TOOLS.decimalgrid[1]({ k: 'decimalgrid', grid: 10, shaded: 3 })); await pg.waitForTimeout(800);
    ok(await pg.isVisible('.wy-coach'), `${L}: ⚙ "Show the tool tips again" brings them back`);
    await pg.click('.wy-coach [data-c="skip"]'); ok(await pg.isHidden('.wy-coach'), `${L}: Skip tips`);
    // the help's teacher tab resets this tool's tips
    await pg.click('.panel.wyp .wyhelp'); await pg.click('.wy-help [data-ht="teach"]'); await pg.click('.wy-help [data-h="again"]'); await pg.waitForTimeout(200);
    ok(await pg.isVisible('.wy-coach'), `${L}: "Show the first-time tips again" in the help`);
    await pg.click('.wy-coach [data-c="skip"]'); await pg.click('.panel.wyp .ph .x');
    // New tools off: the old tools open (and on again: the kit)
    await pg.click('#dockCfg'); await pg.click('#dockMenu [data-wy="beta"]');
    eq(await pg.evaluate(() => localStorage.getItem('awsajPlayer:newTools')), '0', `${L}: the switch is remembered on this device`);
    for (const [k, c] of [['bundles', { k: 'bundles', tens: 2, ones: 5 }], ['decimalgrid', { k: 'decimalgrid', grid: 10, shaded: 3 }], ['numberline', { k: 'numberline', from: 0, to: 10 }]]) {
      await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, c]); await pg.waitForTimeout(300);
      const o = await pg.evaluate(k => { const p = document.querySelector(`.panel[data-tool="${k}"]`); return p ? { wy: p.classList.contains('wyp'), old: !!p.querySelector('.tk-btns, .nlctl') } : null; }, k);
      ok(o && !o.wy && o.old, `${L}: New tools off: the old ${k} opens ${JSON.stringify(o)}`);
      await pg.evaluate(() => document.querySelectorAll('.panel').forEach(p => p.remove()));
    }
    await pg.reload(); await pg.waitForTimeout(700);
    await pg.evaluate(() => window.AwsajPlayer.TOOLS.bundles[1]({ k: 'bundles', tens: 2, ones: 5 })); await pg.waitForTimeout(300);
    ok(await pg.evaluate(() => !document.querySelector('.panel.wyp')), `${L}: still off after a reload`);
    await pg.evaluate(() => document.querySelectorAll('.panel').forEach(p => p.remove()));
    await pg.click('#dockCfg'); await pg.click('#dockMenu [data-wy="beta"]'); await pg.click('#dockCfg');
    await pg.evaluate(() => window.AwsajPlayer.TOOLS.bundles[1]({ k: 'bundles', tens: 2, ones: 5 })); await pg.waitForTimeout(300);
    ok(await pg.evaluate(() => !!document.querySelector('.panel.wyp[data-tk="bundles"]')), `${L}: on again: the kit opens`);
    await pg.evaluate(() => { const c = window.AwsajTK.last; if (c) { const p = c.win; c.close(); p.remove(); } });
    // the Tools menu (no set-up) opens a free tool; a second press closes it
    await pg.evaluate(() => window.AwsajPlayer.TOOLS.numberline[1]()); await pg.waitForTimeout(300);
    ok(await pg.evaluate(() => !!document.querySelector('.panel.wyp[data-tk="numberline"]')), `${L}: from the Tools menu the number line opens (free)`);
    await pg.evaluate(() => window.AwsajPlayer.TOOLS.numberline[1]()); await pg.waitForTimeout(200);
    ok(await pg.evaluate(() => !document.querySelector('.panel.wyp[data-tk="numberline"]')), `${L}: a second press closes it`);
    // mount(container): the A+ layout puts a tool in a tab / band / split
    const m = await pg.evaluate(() => {
      const out = {};
      ['bundles', 'decimalgrid', 'numberline'].forEach(k => {
        const box = document.createElement('div'); box.style.cssText = 'position:fixed;left:10px;top:70px;width:560px;height:520px;z-index:999;display:flex;flex-direction:column'; document.body.appendChild(box);
        const ctx = window.AwsajTK.mount(k, box, k === 'bundles' ? { tens: 2, ones: 3 } : k === 'decimalgrid' ? { grid: 10, shaded: 4 } : { from: 0, to: 20, step: 2 }, { chrome: true });
        const r = box.querySelector('.wy-svg svg').getBoundingClientRect();
        out[k] = { r: [r.left, r.top, r.right, r.bottom].map(Math.round), svg: r.width > 50 && r.right <= 571 && r.bottom <= 591, bar: !!box.querySelector('.wy-mbar .wyhelp'), place: window.AwsajTK.place(k), parts: !!ctx.partAt(box.querySelector(ctx.def.parts)), narrow: ctx.root.classList.contains('narrow') };
        ctx.destroy(); box.remove();
      });
      return out;
    });
    ok(m.bundles.svg && m.bundles.bar && m.bundles.place === 'tab' && m.bundles.parts, `${L}: mount bundles in a tab ${JSON.stringify(m.bundles)}`);
    ok(m.decimalgrid.svg && m.decimalgrid.place === 'tab' && m.decimalgrid.parts, `${L}: mount decimalgrid ${JSON.stringify(m.decimalgrid)}`);
    ok(m.numberline.svg && m.numberline.place === 'band' && m.numberline.parts, `${L}: mount numberline (band) ${JSON.stringify(m.numberline)}`);
    ok(m.bundles.narrow, `${L}: a 560 px box is "narrow" (heading words and labels hide)`);
    ok(!pg.errs.length, `${L}: no console errors ${pg.errs.slice(0, 3)}`);
    await pg.context().close();
  }
}

(async () => {
  const b = await chromium.launch();
  if (ONLY.includes('A')) await partA(b);
  if (ONLY.includes('B')) await partB(b);
  if (ONLY.includes('C')) await partC(b);
  await b.close();
  console.log(`tools_w0: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
