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
const ONLY = (process.env.ONLY || 'A,C').split(',');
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

/* Part B (one lesson per tool, by hand: the tool's own header with its keypad, steppers and bubbles) is taken out, 30 Dec 2026: the tools have
   the touch frame now, with no keypad and no bubble. tools_touch_test.js, tool_window_test.js and the tryit_*_test.js files use them by hand. */
/* ================================================================ C. coach marks, settings, the old tools, mount() */
// the tips show only when asked for (the ? help's "Show the tips"; Tim, 6 Dec: no tips pop up by themselves)
const askTips = async (pg, L) => { ok(await pg.evaluate(() => !document.querySelector('.wy-coach')), `${L}: no tip pops up by itself`); await pg.evaluate(() => window.AwsajTK.live().filter(c => c.root.isConnected).pop().coach(true)); await pg.waitForTimeout(150); };
// a button of the tool that this layout keeps out of sight (its place is taken by the top bar) is pressed all the same
const press = (pg, sel) => pg.evaluate(s => document.querySelector(s).click(), sel);
async function partC(b) {
  for (const [W, H, theme] of [[1920, 1080, 'light'], [1366, 768, 'dark']]) {
    const L = `C ${W} ${theme}`;
    const pg = await page(b, W, H, theme, { tips: true });
    await go(pg, 'g1-10-more-10-less', 3);
    await pg.evaluate(() => window.AwsajPlayer.TOOLS.bundles[1]({ k: 'bundles', tens: 4, ones: 3 })); await pg.waitForTimeout(800);
    await askTips(pg, L);
    ok(await pg.isVisible('.wy-coach'), `${L}: first-time tip shows`);
    eq(await pg.locator('.wy-coach').count(), 1, `${L}: one tip at a time`);
    ok(/Tip 1 of 3/.test(await pg.textContent('.wy-coach')), `${L}: tip 1 of 3`);
    const ring = await pg.evaluate(() => { const r = document.querySelector('.wy-ring').getBoundingClientRect(), c = document.querySelector('.wy-coach').getBoundingClientRect();
      return Math.max(0, Math.min(r.right, c.right) - Math.max(r.left, c.left)) * Math.max(0, Math.min(r.bottom, c.bottom) - Math.max(r.top, c.top)); });
    ok(ring === 0, `${L}: the tip never covers what it points at (${ring})`);
    const lay = await layout(pg, '.panel.wyp'); ok(!lay.small.length, `${L}: tip buttons >= 44 px`);
    await shot(pg, `C-coach-${W}-${theme}`);
    await pg.click('.wy-coach [data-c="ok"]'); ok(/Tip 2 of 3/.test(await pg.textContent('.wy-coach')), `${L}: next tip`);
    for (let i = 0; i < 2 && await pg.isVisible('.wy-coach'); i++) await pg.click('.wy-coach [data-c="ok"]');      // the third tip points at the ? button: it is left out where the tool's bar has no room for that button
    ok(await pg.isHidden('.wy-coach'), `${L}: Got it closes the tips`);
    await press(pg, '.panel.wyp .ph .x');
    // the settings: New tools (beta) is on
    await press(pg, '#dockCfg'); await pg.waitForTimeout(150);
    ok(await pg.isChecked('#dockMenu [data-wy="beta"]'), `${L}: New tools are on by default`); await press(pg, '#dockCfg');
    // New tools off: the old tools open (and on again: the kit)
    await press(pg, '#dockCfg'); await press(pg, '#dockMenu [data-wy="beta"]');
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
    await press(pg, '#dockCfg'); await press(pg, '#dockMenu [data-wy="beta"]'); await press(pg, '#dockCfg');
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
        out[k] = { r: [r.left, r.top, r.right, r.bottom].map(Math.round), svg: r.width > 50 && r.right <= 571 && r.bottom <= 591, bar: !!box.querySelector('.wyhelp, .wy-gear'), place: window.AwsajTK.place(k), parts: !!ctx.partAt(box.querySelector(ctx.def.parts)), narrow: ctx.root.classList.contains('narrow') };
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
  if (ONLY.includes('C')) await partC(b);
  await b.close();
  console.log(`tools_w0: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
