/* Planned tools, batch C, on the "Touch + Context" kit (lessons/player/tk): geoboard, paperfold, partition, matchline.
     node lessons/_kit/handoff/team/tests/tools_planned_c_test.js PORT [--shots]     (serve the repo root: python3 -m http.server PORT)
   A. Real lessons that name the tool (best, support or Tools rows; 9 lessons per tool across grades), at 1920x1080 light,
      1366x768 dark and 1160x720 light: the guide's button (a best-tools row button is a real tool, not "coming soon") or the
      problem's own set-up opens the kit window loaded with the problem's values; no console errors; no page horizontal scroll;
      every control at least 44 px; the window is on screen; nothing in the picture is clipped.
   K. Every set-up shape the lessons use (tabulated from lessons/_kit/defs) opens with the right values; equal parts are equal
      (within 1%); fractions are stacked (no "/" in anything students see); the picture fits its view box.
   B. Each tool, 1920 light and 1366 dark: every gesture and its bubble action, hints, why-disabled toasts, header ? -> shown ->
      keypad, 👁, undo, start again, help + Show me, A− / A+, ink, keyboard, recolour by bubble and by the 🪄 pen (survives a
      redraw), reopen keeps ink / ✕ clears it, remembered after a reload, 💬 feedback, dock / float; arrow heads at line ends.
   C. ⚙ New tools (beta) off still opens these (no old tool); first-time tips; mount() in a box; 1160 light / dark screenshots.
   P. The A+ layout (localStorage awsajPlayer:layout = aplus) at 1920 light and 1366 dark: each tool opens at its place, fitted.
   ONLY=A,K,B,C,P picks parts; BV=1366-dark one size of part B; BF=geoboardB,... some tools.
   Screenshots (jpg) with --shots: lessons/_kit/handoff/team/qa/planned_c/. Exit 1 on any failure. */
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path'), fs = require('fs');
const argv = process.argv.slice(2), SHOTS = argv.includes('--shots');
const PORT = argv.find(a => /^\d+$/.test(a)) || 8770, BASE = `http://localhost:${PORT}`;
const OUT = path.join(__dirname, '..', 'qa', 'planned_c') + '/';
if (SHOTS) fs.mkdirSync(OUT, { recursive: true });
const ONLY = (process.env.ONLY || 'A,K,B,C,P').split(',');
const KEYS = ['geoboard', 'paperfold', 'partition', 'matchline'];
const LESSONS = {
  geoboard: ['g1-count-sides-on-2d-shapes', 'g2-add-and-subtract-100s', 'g3-calculate-the-perimeter-of-rectilinear-shapes', 'g4-3d-shapes', 'g5-area-of-a-triangle-counting-squares', 'k-1-less', 'pk-combine-shapes-with-4-sides', 'g1-compare-volume-and-capacity', 'g2-measure-in-millimetres'],
  paperfold: ['g3-fractions-on-a-number-line', 'g1-add-three-1-digit-numbers', 'g2-add-10s-across-a-100', 'g4-3d-shapes', 'g5-add-mixed-numbers', 'k-find-a-half-of-an-object-or-a-shape', 'pk-combine-shapes-with-4-sides', 'g1-find-a-quarter', 'g2-solve-two-step-word-problems-identifying-both-operations'],
  partition: ['g1-find-a-quarter', 'g1-add-three-1-digit-numbers', 'g2-add-10s-across-a-100', 'g3-fractions-on-a-number-line', 'k-compose-shapes-from-smaller-shapes', 'pk-combine-shapes-with-4-sides', 'g2-recognise-and-describe-2d-shapes', 'g3-understand-the-whole', 'k-describe-turns'],
  matchline: ['pk-1-less', 'g1-compare-objects', 'k-20-30-40-and-50', 'k-compare-groups-by-matching', 'pk-compare-amounts', 'k-compose-shapes-from-smaller-shapes', 'pk-compare-numbers-to-10', 'k-describe-turns', 'pk-copy-and-continue-simple-patterns'],
};
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const eq = (a, b, m) => ok(JSON.stringify(a) === JSON.stringify(b), `${m}: got ${JSON.stringify(a)}, want ${JSON.stringify(b)}`);
const shot = async (pg, name) => { if (SHOTS) await pg.screenshot({ path: OUT + name + '.jpg', type: 'jpeg', quality: 80, animations: 'disabled' }); };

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
const findSlide = (pg, k) => pg.evaluate(k => (window.LESSON.guideSlides || []).findIndex(h => (h || '').includes(`&quot;k&quot;: &quot;${k}&quot;`)), k);
// the guide's best button, an old Tools button, or the problem's own set-up (as its button would)
async function openFromGuide(pg, k) {
  return pg.evaluate(k => {
    const b = document.querySelector(`#guide .gbb[data-k="${k}"]`);
    if (b) { b.click(); return 'best'; }
    const h = window.LESSON.guideSlides[window.AwsajPlayer.nav.cur()] || '', m = h.match(new RegExp('\\{&quot;k&quot;: &quot;' + k + '&quot;.*?\\}(?=[^\\]}]*?(&quot;|$|<|,\\s*\\{))'));
    let cfg = null;
    if (m) { const t = document.createElement('textarea'); t.innerHTML = m[0]; try { cfg = JSON.parse(t.value); } catch (e) { cfg = null; } }
    if (!cfg) { const r = h.match(new RegExp('\\{&quot;k&quot;: &quot;' + k + '&quot;[^}]*\\}')); if (r) { const t = document.createElement('textarea'); t.innerHTML = r[0]; try { cfg = JSON.parse(t.value); } catch (e) { cfg = null; } } }
    if (cfg) { window.AwsajPlayer.TOOLS[k][1](cfg); return 'cfg'; }
    return '';
  }, k);
}
const S = (pg, k) => pg.evaluate(k => { const p = document.querySelector(`.panel.wyp[data-tk="${k}"]`); return p && p._tk ? JSON.parse(JSON.stringify(p._tk.s)) : null; }, k);
const SUM = (pg, k) => pg.evaluate(k => { const p = document.querySelector(`.panel.wyp[data-tk="${k}"]`); return p && p._tk ? JSON.parse(JSON.stringify(p._tk.summary())) : null; }, k);
const layout = (pg, sel) => pg.evaluate(sel => {
  const p = document.querySelector(sel), r = p ? p.getBoundingClientRect() : null;
  const small = [...document.querySelectorAll(sel + ' button, .wy-pop button, .wy-coach button')].filter(b => b.offsetParent && b.getClientRects().length)
    .map(b => { const q = b.getBoundingClientRect(); return { t: (b.title || b.textContent || b.className).trim().slice(0, 24), w: Math.round(q.width), h: Math.round(q.height) }; })
    .filter(q => q.w < 43.5 || q.h < 43.5);
  return { on: !!r && r.left >= -1 && r.top >= -1 && r.right <= innerWidth + 1 && r.bottom <= innerHeight + 1, hscroll: document.documentElement.scrollWidth > innerWidth + 1, small };
}, sel);
/* ================================================================ B helpers */
const P_ = k => `.panel.wyp[data-tk="${k}"]`;
const call = (pg, k, fn, ...a) => pg.evaluate(([k, fn, a]) => { const t = document.querySelector(`.panel.wyp[data-tk="${k}"]`)._tk; return t.def[fn](t, ...a); }, [k, fn, a]);
const scr = (pg, k, x, y) => pg.evaluate(([k, x, y]) => document.querySelector(`.panel.wyp[data-tk="${k}"]`)._tk.toScreen(x, y), [k, x, y]);
const elc = (pg, sel) => pg.evaluate(sel => { const e = document.querySelector(sel); if (!e) return null; const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }, sel);
async function drag(pg, a, b2, steps = 10) { await pg.mouse.move(a[0], a[1]); await pg.mouse.down(); await pg.mouse.move(b2[0], b2[1], { steps }); await pg.mouse.up(); await pg.waitForTimeout(140); }
async function dragPath(pg, pts) { await pg.mouse.move(pts[0][0], pts[0][1]); await pg.mouse.down(); for (const p of pts.slice(1)) await pg.mouse.move(p[0], p[1], { steps: 6 }); await pg.mouse.up(); await pg.waitForTimeout(140); }
async function click(pg, p) { await pg.mouse.click(p[0], p[1]); await pg.waitForTimeout(140); }
async function kp(pg, keys) { for (const d of keys) await pg.click(`.wy-kp [data-k="${d}"]`); await pg.click('.wy-kp [data-k="ok"]'); await pg.waitForTimeout(140); }
const bubTitle = pg => pg.evaluate(() => { const b = document.querySelector('.wy-bub .wy-bt'); return b ? b.textContent : null; });
const toast = (pg, k) => pg.textContent(`${P_(k)} .wy-toast`).catch(() => '');
const act = async (pg, id, force) => { await pg.click(`.wy-bub [data-a="${id}"]`, force ? { force: true } : undefined); await pg.waitForTimeout(120); };
const esc = async pg => { await pg.keyboard.press('Escape'); await pg.waitForTimeout(80); };
async function bub(pg, L, p, re) {
  await click(pg, p); const t = await bubTitle(pg);
  ok(t && re.test(t), `${L}: the bubble "${t}" (${re})`);
  const n = await pg.locator('.wy-bub .wy-act').count(); ok(n >= 2 && n <= 4, `${L}: 2-4 actions (${n})`);
  eq(await pg.locator('.wy-bub .wy-act small').count(), n, `${L}: every action has a hint`);
  return t;
}
async function swatch(pg, c) { await pg.click(`.wy-sw [data-c="${c}"]`); await pg.waitForTimeout(100); }
const noToast = pg => pg.evaluate(() => { const t = document.getElementById('toast'); if (t) t.style.display = 'none'; });     // the player's own toast can sit over the tool's bottom row
async function magic(pg, c, p) { await pg.evaluate(c => { window.AwsajMagic.setColor(c); if (window.AwsajMagic.mode() !== 'color') window.AwsajMagic.set('color'); }, c); await pg.waitForTimeout(150); await noToast(pg); await click(pg, p); await pg.evaluate(() => window.AwsajMagic.off()); await pg.waitForTimeout(450); }
const hdr = (pg, k) => pg.evaluate(P => Object.fromEntries([...document.querySelectorAll(P + ' .wy-f button')].map(b => [b.dataset.k, b.textContent.trim()])), P_(k));
async function openOn(pg, slug, k, cfg) {
  await pg.goto(`${BASE}/lessons/${slug}/index.html`); await pg.waitForTimeout(300);
  const i = await findSlide(pg, k); await go(pg, slug, Math.max(0, i));
  await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, cfg]); await pg.waitForTimeout(450);
}
// arrows: every head's tip is the end point of its line and points along the line's last direction; the line ends inside the head
async function arrowCheck(pg, k, L, min = 1) {
  const a = await pg.evaluate(P => [...document.querySelectorAll(P + ' .w2-arrow')].map(g => {
    const ln = g.querySelector('.w2-al').getAttribute('d').match(/-?\d+(\.\d+)?/g).map(Number), hd = g.querySelector('.w2-ah').getAttribute('d').match(/-?\d+(\.\d+)?/g).map(Number);
    const tip = [hd[4], hd[5]], base = [(hd[0] + hd[2]) / 2, (hd[1] + hd[3]) / 2], end = ln.slice(-2), from = ln.length > 4 ? ln.slice(-4, -2) : ln.slice(0, 2);
    const x2 = +g.dataset.x2, y2 = +g.dataset.y2, d1 = [tip[0] - base[0], tip[1] - base[1]], d2 = [end[0] - from[0], end[1] - from[1]];
    const cos = (d1[0] * d2[0] + d1[1] * d2[1]) / (Math.hypot(...d1) * Math.hypot(...d2) || 1), bb = g.querySelector('.w2-ah').getBBox();
    return { tip: Math.abs(tip[0] - x2) < 0.02 && Math.abs(tip[1] - y2) < 0.02, along: cos > 0.95, inHead: end[0] >= bb.x - 0.5 && end[0] <= bb.x + bb.width + 0.5 && end[1] >= bb.y - 0.5 && end[1] <= bb.y + bb.height + 0.5 };
  }), P_(k));
  ok(a.length >= min, `${L}: ${a.length} arrows drawn (>= ${min})`);
  const bad = a.filter(x => !(x.tip && x.along && x.inHead)); eq(bad, [], `${L}: every arrow head is at the end of its line, pointing along it`);
}
async function common(pg, k, L) {
  const P = P_(k);
  const q0 = await pg.locator(`${P} .wy-f .q`).count();
  if (await pg.evaluate(P => { const e = document.querySelector(P + ' .wy-eye'); return !e || e.hidden; }, P)) ok(q0 === 0, `${L}: nothing hidden, so no Show answer button`);
  else {
    await pg.click(`${P} .wy-eye`); ok(await pg.locator(`${P} .wy-f .q`).count() === 0, `${L}: 👁 shows every value`);
    await pg.click(`${P} .wy-eye`); eq(await pg.locator(`${P} .wy-f .q`).count(), q0, `${L}: 👁 hide goes back`);
  }
  const s0 = await S(pg, k);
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
  await esc(pg); ok(await pg.isHidden('.wy-help'), `${L}: Escape closes the help`);
  const bad = await pg.evaluate(k => { const t = document.querySelector(`.panel.wyp[data-tk="${k}"]`)._tk; return t.def.help.map((st, i) => { const r = st.show(t); return r && r.pts.length && r.pts.every(Boolean) ? -1 : i; }).filter(i => i >= 0); }, k);
  eq(bad, [], `${L}: every help step has a Show me target`);
  const fz = () => pg.evaluate(P => parseFloat(getComputedStyle(document.querySelector(P + ' .wy-eye')).fontSize), P);
  const z0 = await fz(); await pg.click(`${P} .ph .zp`); const z1 = await fz();
  ok(z1 > z0, `${L}: A+ makes the writing bigger (${z0} -> ${z1})`);
  await pg.click(`${P} .ph .zm`); await pg.click(`${P} .ph .zm`); ok(await fz() < z0, `${L}: A- makes it smaller`); await pg.click(`${P} .ph .zp`);
  ok(await pg.evaluate(P => !document.querySelector(P).style.transform && !document.querySelector(P + ' .pb2').style.zoom, P), `${L}: drawn 1:1 (no transform, no zoom)`);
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
  const w0 = await pg.evaluate(P => document.querySelector(P).offsetWidth, P), h0 = await pg.evaluate(P => document.querySelector(P).offsetHeight, P);
  await pg.evaluate(([P, w, h]) => { const p = document.querySelector(P); p.style.width = Math.round(w * 0.75) + 'px'; p.style.height = Math.round(h * 0.75) + 'px'; }, [P, w0, h0]); await pg.waitForTimeout(250);
  const ib1 = await inkBox(); ok(ib1 && ib0 && ib1[0] < ib0[0], `${L}: the ink scales with the tool (${ib0} -> ${ib1})`);
  await pg.evaluate(([P, w, h]) => { const p = document.querySelector(P); p.style.width = w + 'px'; p.style.height = h + 'px'; }, [P, w0, h0]); await pg.waitForTimeout(150);
  await pg.evaluate(P => document.querySelector(P + ' .wy-svg [tabindex="0"]').focus(), P); await pg.keyboard.press('Enter'); await pg.waitForTimeout(100);
  ok(await pg.isVisible('.wy-bub') || (await S(pg, k)) !== null, `${L}: Enter on a focused part acts or opens its bubble`);
  await esc(pg); ok(await pg.isHidden('.wy-bub'), `${L}: Escape closes the bubble`);
}
async function reopenInk(pg, key, k, cfg, L) {
  const P = P_(k);
  await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [key, cfg]); await pg.waitForTimeout(300);
  eq((await S(pg, k)).ink.length, 1, `${L}: the ink is kept when the tool opens again on this problem`);
  const keep = await S(pg, k);
  await pg.click(`${P} .ph .x`); await pg.waitForTimeout(150);
  await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [key, cfg]); await pg.waitForTimeout(300);
  const s = await S(pg, k); eq(s.ink.length, 0, `${L}: ✕ clears the tool's ink`);
  delete s.ink; delete keep.ink; eq(s, keep, `${L}: ✕ keeps the values for this problem`);
}
async function feedbackCheck(pg, k, L) {
  await pg.click(`${P_(k)} .ph .pfb`); await pg.waitForTimeout(200);
  const fb = await pg.evaluate(() => ({ open: document.getElementById('fbm').classList.contains('open'), tool: document.getElementById('fbOnTool').textContent }));
  ok(fb.open && (/Tool:/.test(fb.tool) || (fb.label || '').trim().length > 0), `${L}: 💬 opens the tool feedback ${JSON.stringify(fb)}`);
  await pg.fill('#fbText', 'kit pc note'); await pg.click('#fbSend'); await pg.waitForTimeout(400);
  const post = pg.posts.filter(x => x.text === 'kit pc note').pop();
  ok(post && post.type === 'tool' && post.toolState && (typeof post.toolState === 'object' || /^\{/.test(post.toolState)), `${L}: feedback payload has the tool's state`);
  pg.posts.length = 0;
}
async function dockCheck(pg, k, L) {
  const P = P_(k);
  await pg.evaluate(() => window.AwsajDock.dock()); await pg.waitForTimeout(400);
  const d = await pg.evaluate(P => { const p = document.querySelector(P), x = p.querySelector('.ph .x').getBoundingClientRect(), t = document.elementFromPoint(x.left + x.width / 2, x.top + x.height / 2);
    return { docked: p.dataset.docked, tf: p.style.transform, hit: !!t && !!t.closest('.x'), hs: document.documentElement.scrollWidth > innerWidth + 1 }; }, P);
  ok(d.docked === '1' && !d.tf && d.hit && !d.hs, `${L}: docked in the column, drawn 1:1, ✕ reachable ${JSON.stringify(d)}`);
  await shot(pg, `B-docked-${L.replace(/ /g, '-')}`);
  await pg.evaluate(() => window.AwsajDock.float()); await pg.waitForTimeout(300);
  ok(await pg.evaluate(P => !document.querySelector(P).dataset.docked, P), `${L}: floats again`);
}
async function finish(pg, key, k, cfg, L, remember) {
  const lay = await layout(pg, P_(k)); ok(lay.on && !lay.hscroll && !lay.small.length, `${L}: layout ${JSON.stringify(lay)}`);
  await common(pg, k, L);
  await reopenInk(pg, key, k, cfg, L);
  await remember(); await pg.waitForTimeout(300);
  const before = JSON.stringify(await SUM(pg, k));
  await pg.reload(); await pg.waitForTimeout(800); await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [key, cfg]); await pg.waitForTimeout(350);
  eq(JSON.stringify(await SUM(pg, k)), before, `${L}: the class's moves are remembered for this problem after a reload`);
  await feedbackCheck(pg, k, L);
  await dockCheck(pg, k, L);
  await pg.click(`${P_(k)} .ph .x`);
}
// a header field's keypad (a ? field is shown by the first tap)
async function field(pg, k, key) { await pg.click(`${P_(k)} .wy-f [data-k="${key}"]`); await pg.waitForTimeout(80); if (!(await pg.isVisible('.wy-kp'))) await pg.click(`${P_(k)} .wy-f [data-k="${key}"]`); await pg.waitForTimeout(80); }
const matC = (pg, k) => pg.evaluate(P => { const t = document.querySelector(P)._tk, vb = t.svg().viewBox.baseVal; return t.toScreen(vb.width - 30, vb.height - 30); }, P_(k));
const undo = pg => pg.click(`.panel.wyp .wy-tb[data-t="undo"]`);
const reset = async (pg, k) => { await pg.click(`${P_(k)} .wy-tb[data-t="reset"]`); await pg.waitForTimeout(100); };

// the problem's values are in the tool (checked in the page against the set-up)
const loaded = (pg, k, cfg) => pg.evaluate(([k, cfg]) => {
  const p = document.querySelector(`.panel.wyp[data-tk="${k}"]`); if (!p) return false; const t = p._tk, s = t.s;
  const n = (v, d) => { const x = typeof v === 'number' ? v : parseFloat(String(v)); return Number.isFinite(x) ? Math.round(x) : d; }, cl = (v, a, b) => Math.max(a, Math.min(b, v));
  if (k === 'geoboard') {
    const sh = Array.isArray(cfg.shapes) ? cfg.shapes : [], far = sh.reduce((m, q) => Math.max(m, ...q.map(r => Math.max(r[0], r[1]) + 1)), 0);
    const want = cl(Math.max(n(cfg.size, 5), far), 3, 11), bands = cfg.copy ? s.model : s.bands;
    return s.n === want && bands.length === sh.length && JSON.stringify(bands.map(b => b.pts)) === JSON.stringify(sh) && (!cfg.show || JSON.stringify(s.show) === JSON.stringify(cfg.show.filter(x => ['sides', 'vertices', 'area', 'perimeter', 'angles'].includes(x))));
  }
  if (k === 'paperfold') {
    const sum = t.summary();
    if (cfg.shape === 'square') { if (cfg.folds) return s.c * s.r === 1; if (cfg.cols != null) return s.c === cfg.cols && s.r === cfg.rows && [...s.on].filter(x => +x & 1).length === cfg.shadeCols * cfg.rows && [...s.on].filter(x => +x & 2).length === cfg.shadeRows * cfg.cols;
      return s.c * s.r === n(cfg.parts, 4) && [...s.on].filter(x => x !== '0').length === n(cfg.shade, 0); }
    return sum.parts === (cfg.folds ? 1 : cl(n(cfg.parts, 2), 1, 30)) && sum.shaded === n(cfg.shade, 0) && sum.line === (cfg.line === true) && sum.folded === 1;
  }
  if (k === 'partition') {
    const sum = t.summary(), bare = cfg.shape == null && cfg.parts == null && cfg.ways == null, nw = Math.max(1, n(cfg.ways, 1)), nu = cfg.unequal === true || bare ? 1 : 0;
    const sh = { rectangle: 'rectangle', square: 'square', circle: 'circle', triangle: 'triangle', hexagon: 'hexagon', pentagon: 'pentagon' }[cfg.shape || 'rectangle'];
    return sum.shape === sh && sum.n === cl(n(cfg.parts, 2), 2, 12) && sum.pieces.length === Math.min(3, nw + nu) && sum.pieces.filter(x => x.unequal).length === nu &&
      sum.pieces.every(x => x.unequal ? !x.equal : x.equal) && sum.pieces.every(x => [...x.on].filter(c => c === '1').length === n(cfg.shade, 0));
  }
  if (k === 'matchline') { const sum = t.summary(); return sum.a === n(cfg.a, 5) && sum.b === (cfg.b === '?' ? 0 : n(cfg.b, 3)) && sum.mode === (cfg.mode || 'objects') && sum.tricky === (cfg.spread === 'tricky') && sum.links === 0; }
  return false;
}, [k, cfg]);
// nothing clipped: the drawing's box sits inside the view box; stacked fractions only (no "/" in the picture or the header)
const picOK = (pg, k) => pg.evaluate(k => {
  const p = document.querySelector(`.panel.wyp[data-tk="${k}"]`), svg = p.querySelector('.wy-svg svg'), vb = svg.viewBox.baseVal, bb = svg.getBBox();
  const texts = [...svg.querySelectorAll('text')].map(x => x.textContent).join(' ') + ' ' + [...p.querySelectorAll('.wy-vals .wy-f button, .wy-note')].map(x => x.textContent).join(' ');
  return { fits: bb.x >= vb.x - 2 && bb.y >= vb.y - 2 && bb.x + bb.width <= vb.x + vb.width + 2 && bb.y + bb.height <= vb.y + vb.height + 2, slash: /\d\s*\/\s*\d/.test(texts), bb: [bb.x, bb.y, bb.width, bb.height].map(Math.round), vb: [vb.width, vb.height] };
}, k);
const SEEN = {};

/* ================================================================ A. real lessons: open from the guide */
async function partA(b) {
  for (const [W, H, theme] of [[1920, 1080, 'light'], [1366, 768, 'dark'], [1160, 720, 'light']]) {
    const pg = await page(b, W, H, theme);
    for (const k of KEYS) {
      let best = 0;
      for (const slug of LESSONS[k].slice(0, W === 1160 ? 2 : 9)) {
        await pg.goto(`${BASE}/lessons/${slug}/index.html`); await pg.waitForTimeout(250);
        const i = await findSlide(pg, k); if (i < 0) { ok(false, `${slug}: names ${k}`); continue; }
        await go(pg, slug, i);
        const row = await pg.evaluate(k => { const b = document.querySelector(`#guide .gbb[data-k="${k}"]`); return b ? { planned: b.classList.contains('planned'), soon: /coming soon/.test(b.textContent) } : null; }, k);
        if (row) ok(!row.planned && !row.soon, `A ${slug} ${W} ${k}: the best-tools button is the real tool, not "coming soon" ${JSON.stringify(row)}`);
        const how = await openFromGuide(pg, k); await pg.waitForTimeout(450); if (how === 'best') best++;
        const L = `A ${slug} ${W} ${k}`;
        const on = await pg.evaluate(k => !!document.querySelector(`.panel.wyp[data-tk="${k}"]`), k);
        ok(on, `${L}: opened the kit window (${how})`);
        if (!on) continue;
        SEEN[k + W] = (SEEN[k + W] || 0) + 1;
        const cfg = await pg.evaluate(k => document.querySelector(`.panel.wyp[data-tk="${k}"]`)._tk.cfg, k);
        ok(await loaded(pg, k, cfg), `${L}: values loaded from the problem ${JSON.stringify(cfg)} -> ${JSON.stringify(await SUM(pg, k)).slice(0, 300)}`);
        const lay = await layout(pg, `.panel.wyp[data-tk="${k}"]`);
        ok(lay.on, `${L}: window on screen`); ok(!lay.hscroll, `${L}: no page horizontal scroll`); ok(!lay.small.length, `${L}: controls >= 44 px ${JSON.stringify(lay.small)}`);
        const pic = await picOK(pg, k); ok(pic.fits && !pic.slash, `${L}: picture not clipped, fractions stacked ${JSON.stringify(pic)}`);
        if (SHOTS && W !== 1366 && slug === LESSONS[k][0]) await shot(pg, `A-${W}-${theme}-${k}-${slug}`);
        await pg.evaluate(() => document.querySelectorAll('.panel').forEach(p => { const x = p.querySelector('.ph .x'); if (x) x.click(); else p.remove(); }));
      }
      ok((SEEN[k + W] || 0) >= (W === 1160 ? 2 : 8), `A ${W}: ${k} opened from real lessons (${SEEN[k + W] || 0})`);
      if (W === 1920) ok(best >= 1, `A ${W}: ${k} opened from a best-tools row button (${best})`);
    }
    ok(!pg.errs.length, `A ${W}: no console errors ${pg.errs.slice(0, 3)}`);
    await pg.context().close();
  }
}

/* ================================================================ K. every set-up shape the lessons use */
const SQ3 = [[0, 0], [3, 0], [3, 3], [0, 3]], TRI = [[0, 0], [4, 0], [2, 3]], HEX = [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]];
const PLUS = [[1, 0], [2, 0], [2, 1], [3, 1], [3, 2], [2, 2], [2, 3], [1, 3], [1, 2], [0, 2], [0, 1], [1, 1]];
const STAR = [[3, 0], [4, 2], [6, 3], [4, 4], [3, 6], [2, 4], [0, 3], [2, 2]];
const KCASES = [
  ['geoboard', { k: 'geoboard' }, { sides: [] }], ['geoboard', { k: 'geoboard', size: 5 }, {}], ['geoboard', { k: 'geoboard', size: 6 }, {}], ['geoboard', { k: 'geoboard', size: 4, shapes: [[[0, 0], [3, 0], [3, 3]]] }, { sides: [3] }],
  ['geoboard', { k: 'geoboard', size: 5, shapes: [SQ3], show: ['sides', 'vertices'] }, { sides: [4], area: [9], perimeter: [12], angles: [4] }],
  ['geoboard', { k: 'geoboard', size: 5, shapes: [TRI], show: ['sides'] }, { sides: [3] }],
  ['geoboard', { k: 'geoboard', size: 5, shapes: [HEX], show: ['sides'] }, { sides: [6], area: [12] }],
  ['geoboard', { k: 'geoboard', size: 5, shapes: [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], show: ['vertices'] }, { sides: [5] }],
  ['geoboard', { k: 'geoboard', size: 6, shapes: [[[1, 0], [3, 0], [4, 1], [4, 3], [3, 4], [1, 4], [0, 3], [0, 1]]], show: ['sides', 'angles'] }, { sides: [8] }],
  ['geoboard', { k: 'geoboard', size: 6, shapes: [[[0, 0], [5, 0], [4, 2], [1, 2]]], show: ['sides', 'angles'] }, { sides: [4], angles: [0] }],
  ['geoboard', { k: 'geoboard', size: 7, shapes: [[[0, 0], [6, 0], [6, 4], [0, 4]]], show: ['area', 'perimeter'] }, { area: [24], perimeter: [20] }],
  ['geoboard', { k: 'geoboard', size: 9, shapes: [[[2, 0], [4, 2], [2, 4], [0, 2]], [[5, 0], [8, 0], [8, 3], [5, 3]]], show: ['sides', 'angles'] }, { sides: [4, 4], angles: [4, 4], area: [8, 9] }],
  ['geoboard', { k: 'geoboard', size: 5, shapes: [SQ3, [[0, 4], [4, 4], [2, 0]], [[0, 0], [4, 0], [4, 2], [0, 2]]], show: ['sides'] }, { sides: [4, 3, 4] }],
  ['geoboard', { k: 'geoboard', size: 11, shapes: [[[0, 0], [10, 0], [10, 10], [0, 10]]], show: ['area'] }, { area: [100] }],
  ['geoboard', { k: 'geoboard', size: 5, shapes: [PLUS], show: ['sides'] }, { sides: [12], area: [5] }],
  ['geoboard', { k: 'geoboard', size: 7, shapes: [STAR], show: ['sides', 'vertices'] }, { sides: [8] }],
  ['geoboard', { k: 'geoboard', size: 5, shapes: [[[0, 0], [3, 0], [0, 1]]], show: ['area'] }, { area: [1.5] }],
  ['geoboard', { k: 'geoboard', size: 5, shapes: [[[0, 0], [2, 2], [2, 0], [0, 2]]] }, { cross: [true] }],
  ['geoboard', { k: 'geoboard', size: 5, shapes: [SQ3], copy: true }, {}],
  ['geoboard', { k: 'geoboard', size: 3, shapes: [[[0, 0], [6, 0], [6, 2]]] }, { sides: [3] }],
  ['paperfold', { k: 'paperfold', shape: 'strip', parts: 2, shade: 1 }], ['paperfold', { k: 'paperfold', shape: 'strip', parts: 4 }], ['paperfold', { k: 'paperfold', shape: 'strip', parts: 3, shade: 2 }],
  ['paperfold', { k: 'paperfold', shape: 'strip', parts: 10, shade: 7 }], ['paperfold', { k: 'paperfold', shape: 'strip', parts: 12, shade: 0 }], ['paperfold', { k: 'paperfold', shape: 'strip', parts: 28, shade: 16 }],
  ['paperfold', { k: 'paperfold', shape: 'strip', parts: 4, shade: 1, line: true }], ['paperfold', { k: 'paperfold', shape: 'strip', parts: 8, shade: 5, line: true }], ['paperfold', { k: 'paperfold', shape: 'strip', parts: 3, shade: 3, line: true }],
  ['paperfold', { k: 'paperfold', shape: 'strip', folds: ['half', 'half'], line: true }], ['paperfold', { k: 'paperfold', shape: 'strip', folds: ['half'], shade: 0, refold: true }],
  ['paperfold', { k: 'paperfold', shape: 'square', parts: 4, shade: 1 }], ['paperfold', { k: 'paperfold', shape: 'square', folds: ['half'] }], ['paperfold', { k: 'paperfold', shape: 'square', parts: 2, shade: 1 }],
  ['paperfold', { k: 'paperfold', shape: 'square', cols: 4, shadeCols: 3, rows: 5, shadeRows: 2 }], ['paperfold', { k: 'paperfold', shape: 'square', cols: 5, shadeCols: 4, rows: 3, shadeRows: 2 }],
  ['partition', { k: 'partition', shape: 'rectangle', parts: 2, shade: 1 }], ['partition', { k: 'partition', shape: 'rectangle', parts: 4, shade: 3 }], ['partition', { k: 'partition', shape: 'rectangle', parts: 4, unequal: true }],
  ['partition', { k: 'partition', shape: 'rectangle', parts: 5, unequal: true }], ['partition', { k: 'partition', shape: 'rectangle', parts: 2, ways: 2 }], ['partition', { k: 'partition', shape: 'rectangle', parts: 4, ways: 3 }],
  ['partition', { k: 'partition', shape: 'rectangle', parts: 12, shade: 1 }], ['partition', { k: 'partition', shape: 'circle', parts: 2, ways: 1 }], ['partition', { k: 'partition', shape: 'circle', parts: 4, shade: 1 }],
  ['partition', { k: 'partition', shape: 'circle', parts: 8, ways: 2 }], ['partition', { k: 'partition', shape: 'square', parts: 2 }], ['partition', { k: 'partition', shape: 'square', parts: 4, shade: 1, ways: 3 }],
  ['partition', { k: 'partition', shape: 'square', parts: 2, cut: 'triangle' }], ['partition', { k: 'partition', shape: 'square', parts: 2, cut: 'line' }], ['partition', { k: 'partition', shape: 'triangle', parts: 4, shade: 1 }],
  ['partition', { k: 'partition', shape: 'triangle', parts: 2 }], ['partition', { k: 'partition', shape: 'hexagon', parts: 6, shade: 1 }], ['partition', { k: 'partition', shape: 'hexagon', parts: 2 }],
  ['partition', { k: 'partition', shape: 'pentagon', parts: 2 }], ['partition', { k: 'partition', label: 'Equal or not equal parts' }], ['partition', { k: 'partition', shape: 'rectangle', parts: 3, shade: 0 }],
  ['matchline', { k: 'matchline', a: 5, b: 4, kind_a: 'bun', kind_b: 'bun', spread: 'tricky' }], ['matchline', { k: 'matchline', a: 4, b: 4, kind_a: 'apple', kind_b: 'apple', mode: 'objects' }],
  ['matchline', { k: 'matchline', a: 5, b: 9, kind_a: 'apple', kind_b: 'apple', mode: 'lengths' }], ['matchline', { k: 'matchline', a: 6, b: 3, kind_a: 'cube', kind_b: 'cube', mode: 'towers' }],
  ['matchline', { k: 'matchline', a: 3, b: 3, kind_a: 'counter', kind_b: 'counter', spread: 'even' }], ['matchline', { k: 'matchline', a: 3, b: '?', kind_a: 'cube', kind_b: 'cube', mode: 'objects' }],
  ['matchline', { k: 'matchline', a: 0, b: 2, kind_a: 'teddy', kind_b: 'ball' }], ['matchline', { k: 'matchline', a: 20, b: 18, kind_a: 'star', kind_b: 'car' }], ['matchline', { k: 'matchline', a: 19, b: 20, kind_a: 'cookie', kind_b: 'cup', mode: 'lengths' }],
  ['matchline', { k: 'matchline', a: 4, b: 6, kind_a: 'balloon', kind_b: 'sweet' }], ['matchline', { k: 'matchline', a: 2, b: 5, kind_a: 'fish', kind_b: 'banana', spread: 'tricky' }], ['matchline', { k: 'matchline', a: 7, b: 9, kind_a: 'cup', kind_b: 'saucer', mode: 'towers', spread: 'tricky' }],
];
async function partK(b) {
  const pg = await page(b, 1366, 768, 'light');
  await go(pg, 'k-1-more', 1);
  for (const [k, cfg, want] of KCASES) {
    await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, cfg]); await pg.waitForTimeout(150);
    const L = `K ${JSON.stringify(cfg)}`;
    ok(await pg.evaluate(k => !!document.querySelector(`.panel.wyp[data-tk="${k}"]`), k), `${L}: opens the kit tool`);
    ok(await loaded(pg, k, cfg), `${L}: values ${JSON.stringify(await SUM(pg, k)).slice(0, 400)}`);
    if (cfg.label) ok(new RegExp(cfg.label.slice(0, 6)).test(await pg.textContent(`.panel.wyp[data-tk="${k}"] .ph .pt`)), `${L}: the label is the window title`);
    if (k === 'geoboard') { const sm = await SUM(pg, k); for (const f of Object.keys(want || {})) eq(sm.bands.map(x => x[f]), want[f], `${L}: ${f}`);
      if (cfg.copy) ok(sm.bands.length === 0 && await pg.evaluate(() => /Copy this/.test(document.querySelector('.panel.wyp[data-tk="geoboard"] .wy-svg svg').textContent)), `${L}: the shape is beside an empty board`); }
    if (k === 'partition') { const sm = await SUM(pg, k); ok(sm.pieces.filter(x => !x.unequal).every(x => { const m = x.areas.reduce((a, c) => a + c, 0) / x.areas.length; return x.areas.every(a => Math.abs(a - m) / m < 0.01); }), `${L}: equal parts are equal within 1% ${JSON.stringify(sm.pieces.map(x => x.areas))}`);
      if (cfg.unequal) ok(sm.pieces.some(x => x.unequal && !x.equal), `${L}: a non-example is not equal`); if (cfg.cut === 'triangle') eq(sm.pieces[0].way, 'fd', `${L}: corner to corner first`); }
    if (k === 'paperfold') ok(await pg.evaluate(() => { const r = [...document.querySelectorAll('.panel.wyp[data-tk="paperfold"] .pf-part')].map(e => Math.round(+e.getAttribute('width') * 1000)); return r.every(w => w === r[0]); }), `${L}: the folded parts are equal`);
    if (k === 'matchline') ok(await pg.evaluate(() => [...document.querySelectorAll('.panel.wyp[data-tk="matchline"] .ml-it .w2-hit, .panel.wyp[data-tk="matchline"] .ml-cube')].every(e => e.getBoundingClientRect().width >= 30)), `${L}: pictures at least 30 px`);
    const pic = await picOK(pg, k); ok(pic.fits && !pic.slash, `${L}: not clipped, stacked fractions ${JSON.stringify(pic)}`);
    const lay = await layout(pg, `.panel.wyp[data-tk="${k}"]`); ok(lay.on && !lay.hscroll && !lay.small.length, `${L}: layout ${JSON.stringify(lay)}`);
    await pg.evaluate(k => { const p = document.querySelector(`.panel.wyp[data-tk="${k}"]`); if (p) p.querySelector('.ph .x').click(); }, k);
  }
  ok(!pg.errs.length, `K: no console errors ${pg.errs.slice(0, 3)}`);
  await pg.context().close();
}

/* ================================================================ B. one lesson per tool */
const pegC = (pg, q) => call(pg, 'geoboard', 'pegC', q);
async function geoboardB(pg, W, theme) {
  const k = 'geoboard', L = `geoboard ${W} ${theme}`, P = P_(k), cfg = { k, size: 5, shapes: [[[0, 0], [3, 0], [3, 3], [0, 3]]], show: ['sides', 'vertices'] };
  await openOn(pg, 'g1-count-sides-on-2d-shapes', k, cfg);
  const B = async () => (await SUM(pg, k)).bands;
  eq((await B()).map(x => [x.sides, x.vertices, x.area, x.perimeter]), [[4, 4, 9, 12]], `${L}: opens with the problem's square`);
  eq(await hdr(pg, k), { sides: '?', vertices: '?' }, `${L}: the counts are ? in the header`);
  await pg.click(`${P} .wy-f [data-k="sides"]`); eq((await hdr(pg, k)).sides, '4', `${L}: tap the ? shows 4 sides`);
  await shot(pg, `B-open-${L.replace(/ /g, '-')}`);
  // board bubble: take the bands off, then a 3 × 3 square from 4 taps + a tap on the first peg
  await bub(pg, L, await scr(pg, k, 508, 508), /Board: 5 × 5/); await act(pg, 'clear'); eq((await B()).length, 0, `${L}: board: take all the bands off`);
  for (const q of [[1, 1], [4, 1], [4, 4], [1, 4]]) await click(pg, await pegC(pg, q));
  eq((await SUM(pg, k)).draft, [[1, 1], [4, 1], [4, 4], [1, 4]], `${L}: tapping pegs stretches a band`);
  ok(/first peg/.test(await pg.textContent(`${P} .wy-note`)), `${L}: the note says tap the first peg`);
  await click(pg, await pegC(pg, [1, 1]));
  eq((await B()).map(x => [x.sides, x.vertices, x.area, x.perimeter, x.angles]), [[4, 4, 9, 12, 4]], `${L}: a 3 × 3 square from 4 taps: sides 4, vertices 4, area 9, perimeter 12`);
  ok(/4 sides/.test(await toast(pg, k)), `${L}: closing says how many sides`);
  // drag a corner: the counts follow
  await drag(pg, await pegC(pg, [4, 4]), await pegC(pg, [4, 3]));
  eq((await B())[0].pts, [[1, 1], [4, 1], [4, 3], [1, 4]], `${L}: drag a corner to another peg`);
  ok((await B())[0].area === 7.5 && (await hdr(pg, k)).sides === '4', `${L}: dragging a vertex updates the counts (area ${(await B())[0].area})`);
  await undo(pg); await pg.waitForTimeout(100); eq((await B())[0].area, 9, `${L}: undo`);
  // band bubble
  await bub(pg, L, await call(pg, k, 'sideC'), /band: 4 sides/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'count'); ok((await S(pg, k)).lab[(await S(pg, k)).cur] && (await hdr(pg, k)).vertices === '4', `${L}: band: count the sides numbers them and shows the counts`);
  eq(await pg.locator(`${P} .gb-lab`).count(), 4, `${L}: 4 side numbers`);
  await act(pg, 'area'); const hh = await hdr(pg, k); ok('area' in hh && 'perimeter' in hh, `${L}: band: area and perimeter adds them to the header ${JSON.stringify(hh)}`);
  ok(await pg.locator(`${P} .gb-cells rect`).count() > 0, `${L}: the squares inside are drawn`);
  await act(pg, 'col'); await swatch(pg, '#43A047'); const id0 = (await S(pg, k)).bands[0].id; eq((await S(pg, k)).col['b' + id0], '#43A047', `${L}: band: colour it`); await esc(pg);
  // corner bubble: take a corner out, move a corner
  await bub(pg, L, await pegC(pg, [4, 4]), /A corner of the/); await act(pg, 'takec'); eq((await B())[0].sides, 3, `${L}: corner: take this corner out`); await esc(pg);
  await bub(pg, L, await pegC(pg, [4, 1]), /A corner of the/); await act(pg, 'takec', true); ok(/at least 3 corners/.test(await toast(pg, k)), `${L}: a disabled action says why`); await esc(pg);
  await bub(pg, L, await pegC(pg, [1, 4]), /A corner/); await act(pg, 'move'); ok(/Tap a peg/.test(await pg.textContent(`${P} .wy-note`)), `${L}: move this corner: tap a peg`);
  await click(pg, await pegC(pg, [0, 4])); eq((await B())[0].pts, [[1, 1], [4, 1], [0, 4]], `${L}: corner moved by a tap`);
  // a new band by dragging peg to peg; the draft bubble
  await drag(pg, await pegC(pg, [0, 0]), await pegC(pg, [2, 0])); eq((await SUM(pg, k)).draft, [[0, 0], [2, 0]], `${L}: drag from a peg to a peg stretches a band`);
  await bub(pg, L, await pegC(pg, [2, 0]), /A new band: 2 pegs/); await act(pg, 'close', true); ok(/at least 3 pegs/.test(await toast(pg, k)), `${L}: close needs 3 pegs (says why)`);
  await act(pg, 'back'); eq((await SUM(pg, k)).draft, [[0, 0]], `${L}: draft: take back the last peg`);
  await click(pg, await pegC(pg, [0, 1])); await click(pg, await pegC(pg, [1, 0])); await click(pg, await pegC(pg, [0, 0]));
  eq((await B()).length, 2, `${L}: a second band, its own colour`); ok((await B())[1].sides === 3 && (await S(pg, k)).bands[1].c !== (await S(pg, k)).bands[0].c, `${L}: the new band has another colour`);
  ok(/Counting the/.test(await pg.textContent(`${P} .wy-note`)), `${L}: the note says which band the header counts`);
  // board size by the keypad
  await pg.click(`${P} [data-f="size"]`); await kp(pg, ['7']); eq((await SUM(pg, k)).n, 7, `${L}: keypad: board 7 × 7`);
  await pg.click(`${P} [data-f="size"]`); await kp(pg, ['3']); eq((await SUM(pg, k)).n, 7, `${L}: a board too small for the bands is refused`);
  // start again, 🪄
  await reset(pg, k); eq((await B()).map(x => x.area), [9], `${L}: start again`);
  await magic(pg, '#D81B60', await call(pg, k, 'sideC')); eq((await S(pg, k)).col.b0, '#D81B60', `${L}: 🪄 colours a band`);
  await pg.click(`${P} .wy-f [data-k="vertices"]`); eq((await S(pg, k)).col.b0, '#D81B60', `${L}: the 🪄 colour survives a redraw`);
  const sz = await pg.evaluate(P => { const a = document.querySelectorAll(P + ' .gb-phit'), r0 = a[0].getBoundingClientRect(), r1 = a[1].getBoundingClientRect(); return [Math.round(r0.width), Math.round(Math.abs(r1.top - r0.top) + Math.abs(r1.left - r0.left))]; }, P);
  ok(sz[0] >= 56 && sz[1] >= 64, `${L}: pegs are big targets, far apart (${sz})`);
  await reset(pg, k);
  await finish(pg, k, k, cfg, L, async () => { await click(pg, await pegC(pg, [4, 4])); });
}
async function paperfoldB(pg, W, theme) {
  const k = 'paperfold', L = `paperfold ${W} ${theme}`, P = P_(k), cfg = { k, shape: 'strip', parts: 4, shade: 1 };
  await openOn(pg, 'g3-fractions-on-a-number-line', k, cfg);
  const st = async () => { const s = await SUM(pg, k); return [s.parts, s.folded, s.on]; };
  eq(await st(), [4, 1, '1000'], `${L}: opens as 4 equal parts, 1 shaded`);
  eq((await hdr(pg, k)).f, '?', `${L}: shaded is ? in the header`);
  await pg.click(`${P} .wy-f [data-k="f"]`); ok(await pg.evaluate(P => !!document.querySelector(P + ' .wy-f [data-k="f"] .fr'), P), `${L}: the fraction is stacked in the header`);
  await bub(pg, L, await call(pg, k, 'partC', 1), /1 quarter of the strip/); await act(pg, 'shade'); eq((await st())[2], '1100', `${L}: part: shade it`);
  await act(pg, 'col'); await swatch(pg, '#9ecbe8'); eq((await S(pg, k)).col.p1, '#9ecbe8', `${L}: part: shade it in a colour`); await esc(pg);
  await dragPath(pg, [await call(pg, k, 'partC', 2), await call(pg, k, 'partC', 3)]); eq((await st())[2], '1111', `${L}: drag across parts shades them`);
  await undo(pg); await pg.waitForTimeout(100); eq((await st())[2], '1100', `${L}: undo`);
  await bub(pg, L, await call(pg, k, 'gripC'), /edge of the strip/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'half'); eq(await st(), [8, 2, '11110000'], `${L}: grip: fold in half (2 layers, the shading folds with it)`);
  await esc(pg); await pg.waitForTimeout(700);
  ok(/Folded: 2 layers/.test(await pg.textContent(`${P} .wy-note`)), `${L}: the note says it is folded`);
  await bub(pg, L, await scr(pg, k, 120, 130), /Folded: 2 layers/); await act(pg, 'open'); eq(await st(), [8, 1, '11110000'], `${L}: open it: 8 equal parts`);
  ok(/Count the creases: 7/.test(await toast(pg, k)), `${L}: "Count the creases: 7"`);
  eq(await pg.locator(`${P} .pf-crease`).count(), 7, `${L}: 7 crease lines`);
  await drag(pg, await call(pg, k, 'gripC'), await scr(pg, k, 80, 135), 14); eq((await st()).slice(0, 2), [16, 2], `${L}: drag the grip over: folds in half`);
  await bub(pg, L, await scr(pg, k, 100, 130), /Folded/); await act(pg, 'third', true); ok(/as small as it folds/.test(await toast(pg, k)), `${L}: fold in 3 refused at 48 parts (says why)`); await act(pg, 'open');
  await pg.click(`${P} .wy-f [data-k="p"]`); await pg.click(`${P} .wy-f [data-k="p"]`); await kp(pg, ['4']); eq((await st())[0], 4, `${L}: keypad: fold into 4 parts`);
  await pg.click(`${P} .wy-vals [data-line]`); eq((await SUM(pg, k)).line, true, `${L}: on the line`);
  eq(await pg.locator(`${P} .pf-tick`).count(), 5, `${L}: the creases become 5 marks 0 to 1`);
  ok(await pg.evaluate(P => [...document.querySelectorAll(P + ' svg text')].every(t => !t.textContent.includes('/')) && document.querySelectorAll(P + ' svg .w1-frac').length >= 3, P), `${L}: the marks are stacked fractions`);
  await shot(pg, `B-line-${L.replace(/ /g, '-')}`);
  await bub(pg, L, await scr(pg, k, 540, 360), /number line from 0 to 1/); await act(pg, 'lab'); eq((await SUM(pg, k)).lab, false, `${L}: line: hide the fractions`); await act(pg, 'off'); eq((await SUM(pg, k)).line, false, `${L}: line: take the strip off`);
  await bub(pg, L, await call(pg, k, 'gripC'), /edge/); await act(pg, 'flat'); eq((await st())[0], 1, `${L}: flat paper again`);
  await arrowCheck(pg, k, L, 1);
  await reset(pg, k); eq(await st(), [4, 1, '1000'], `${L}: start again`);
  await magic(pg, '#D81B60', await call(pg, k, 'partC', 2)); eq((await S(pg, k)).col.p2, '#D81B60', `${L}: 🪄 colours a part`);
  await pg.click(`${P} .wy-vals [data-line]`); eq((await S(pg, k)).col.p2, '#D81B60', `${L}: the 🪄 colour survives a redraw`);
  // square: a fraction of a fraction; folds both ways
  const sq = { k, shape: 'square', cols: 4, shadeCols: 3, rows: 5, shadeRows: 2 };
  await pg.evaluate(c => window.AwsajPlayer.TOOLS.paperfold[1](c), sq); await pg.waitForTimeout(300);
  await pg.click(`${P} .wy-eye`); const hq = await pg.evaluate(P => Object.fromEntries([...document.querySelectorAll(P + ' .wy-f button')].map(b => [b.dataset.k, [...b.querySelectorAll('.fr span')].map(x => x.textContent).join('|')])), P);
  eq([hq.a, hq.b, hq.both], ['3|4', '2|5', '6|20'], `${L}: square: 3 quarters one way, 2 fifths the other, 6 twentieths both (stacked)`); await pg.click(`${P} .wy-eye`);
  await bub(pg, L, await call(pg, k, 'partC', 19), /Part 20 of 20/); await act(pg, 'colsh'); ok([...(await SUM(pg, k)).on].filter(x => +x & 1).length === 20, `${L}: square: shade this column`);
  await act(pg, 'rowsh'); ok([...(await SUM(pg, k)).on].filter(x => +x & 2).length === 12, `${L}: square: shade this row`); await esc(pg);
  await bub(pg, L, await call(pg, k, 'gripC', 'r'), /Fold the other way/); await act(pg, 'half'); const q2 = await SUM(pg, k); eq([q2.cols, q2.rows, q2.folded], [4, 10, 2], `${L}: square: fold in half the other way`); await esc(pg);
  // folds: flat paper, 👁 plays the folds
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.paperfold[1]({ k: 'paperfold', shape: 'strip', folds: ['half', 'half'], line: true })); await pg.waitForTimeout(300);
  eq((await st())[0], 1, `${L}: folds: starts flat`); await pg.click(`${P} .wy-eye`); eq((await st()).slice(0, 2), [4, 1], `${L}: 👁 plays the folds: 4 parts`); await pg.click(`${P} .wy-eye`); eq((await st())[0], 1, `${L}: 👁 hide goes back to flat`);
  await pg.evaluate(c => window.AwsajPlayer.TOOLS.paperfold[1](c), cfg); await pg.waitForTimeout(300); await reset(pg, k);
  await finish(pg, k, k, cfg, L, async () => { await click(pg, await call(pg, k, 'partC', 3)); await act(pg, 'shade'); await esc(pg); });
}
async function partitionB(pg, W, theme) {
  const k = 'partition', L = `partition ${W} ${theme}`, P = P_(k), cfg = { k, shape: 'rectangle', parts: 4, unequal: true, shade: 1 };
  await openOn(pg, 'g1-find-a-quarter', k, cfg);
  const pcs = async () => (await SUM(pg, k)).pieces;
  eq((await pcs()).map(x => [x.unequal, x.equal, x.on]), [[true, false, '1000'], [false, true, '1000']], `${L}: opens with a non-example beside equal quarters`);
  ok(/Which shape has equal parts/.test(await pg.textContent(`${P} .wy-note`)), `${L}: the note asks which has equal parts`);
  await click(pg, await scr(pg, k, 250, 410)); ok(/Not equal/.test(await pg.textContent(`${P} .wy-svg svg`)), `${L}: Equal? under the first shape: not equal`);
  ok(/not quarters/.test(await pg.textContent(`${P} .wy-note`)), `${L}: "These parts are not equal: they are not quarters."`);
  eq(await pg.locator(`${P} .pt-bar`).count(), 4, `${L}: the part sizes show as a bar`);
  await click(pg, await scr(pg, k, 710, 410)); ok(/Equal parts ✓/.test(await pg.textContent(`${P} .wy-svg svg`)), `${L}: Equal? under the second shape: equal`);
  await shot(pg, `B-check-${L.replace(/ /g, '-')}`);
  await bub(pg, L, await call(pg, k, 'partC', 0, 1), /Part 2 of 4/); await act(pg, 'equal'); ok((await pcs())[0].equal, `${L}: part: make the parts equal`);
  await act(pg, 'equal', true); ok(/already equal/.test(await toast(pg, k)), `${L}: a disabled action says why`);
  await act(pg, 'shade'); eq((await pcs())[0].on, '1100', `${L}: part: shade it`);
  await act(pg, 'col'); await swatch(pg, '#43A047'); eq((await S(pg, k)).col.p0_1, '#43A047', `${L}: part: colour it`); await esc(pg);
  await undo(pg); await undo(pg); await undo(pg); await pg.waitForTimeout(100); eq((await pcs())[0].equal, false, `${L}: undo`);
  // drag a cut: equal -> not equal -> back (it snaps)
  const c0 = await call(pg, k, 'cutC', 1, 0);
  await drag(pg, c0, [c0[0] + 50, c0[1]]); ok(!(await pcs())[1].equal, `${L}: drag a cut line: not equal`);
  await drag(pg, [c0[0] + 50, c0[1]], [c0[0] + 4, c0[1]]); ok((await pcs())[1].equal, `${L}: drag it back near: it snaps to equal`);
  await pg.click(`${P} [data-free]`); eq((await SUM(pg, k)).free, true, `${L}: free cut on`);
  await dragPath(pg, [c0, [c0[0] + 40, c0[1]], [c0[0] + 5, c0[1]]]); ok(!(await pcs())[1].equal, `${L}: free cut: no snapping`);
  await bub(pg, L, await call(pg, k, 'cutC', 1, 0), /A cut line/); await act(pg, 'free'); eq((await SUM(pg, k)).free, false, `${L}: cut: snap to equal parts`);
  await act(pg, 'equal'); ok((await pcs())[1].equal, `${L}: cut: make the parts equal`);
  await act(pg, 'more'); eq((await SUM(pg, k)).n, 5, `${L}: cut: one more part (every shape)`);
  await pg.click(`${P} .wy-f [data-k="n"]`); await pg.click(`${P} .wy-f [data-k="n"]`); await kp(pg, ['3']); eq((await pcs()).map(x => x.parts), [3, 3], `${L}: keypad: thirds`);
  await bub(pg, L, await call(pg, k, 'partC', 1, 0), /1 third/); const w0 = (await pcs())[1].way; await act(pg, 'way'); ok((await pcs())[1].way !== w0 && (await pcs())[1].equal, `${L}: cut it another way: still equal (${w0} -> ${(await pcs())[1].way})`); await esc(pg);
  await dragPath(pg, [await call(pg, k, 'partC', 1, 0), await call(pg, k, 'partC', 1, 2)]); ok([...(await pcs())[1].on].filter(x => x === '1').length >= 2, `${L}: drag across parts shades them`);
  await reset(pg, k); eq((await pcs()).map(x => x.on), ['1000', '1000'], `${L}: start again`);
  await magic(pg, '#D81B60', await call(pg, k, 'partC', 1, 2)); eq((await S(pg, k)).col.p1_2, '#D81B60', `${L}: 🪄 colours a part`);
  await pg.click(`${P} [data-free]`); eq((await S(pg, k)).col.p1_2, '#D81B60', `${L}: the 🪄 colour survives a redraw`);
  await reset(pg, k);
  await finish(pg, k, k, cfg, L, async () => { await click(pg, await call(pg, k, 'partC', 0, 2)); await act(pg, 'shade'); await esc(pg); });
}
async function matchlineB(pg, W, theme) {
  const k = 'matchline', L = `matchline ${W} ${theme}`, P = P_(k), cfg = { k, a: 5, b: 4, kind_a: 'bun', kind_b: 'bun', spread: 'tricky' };
  await openOn(pg, 'pk-1-less', k, cfg);
  const S2 = () => S(pg, k), it = (r, i) => call(pg, k, 'itC', r, i);
  eq([(await SUM(pg, k)).a, (await SUM(pg, k)).b], [5, 4], `${L}: opens 5 and 4`);
  ok(await pg.evaluate(P => { const xs = r => [...document.querySelectorAll(P + ` [data-it^="${r}"]`)].map(e => e.getBoundingClientRect()); const a = xs('a'), b = xs('b'); return b[b.length - 1].right - b[0].left > a[a.length - 1].right - a[0].left; }, P), `${L}: tricky: the smaller row looks longer`);
  await drag(pg, await it('A', 0), await it('B', 0)); eq((await S2()).links, [[0, 5]], `${L}: drag a line from a bun to a bun`);
  await drag(pg, await it('A', 0), await it('B', 1)); eq((await S2()).links, [[0, 6]], `${L}: a second line from the same bun replaces the first`);
  await drag(pg, await it('B', 1), await it('A', 1)); eq((await S2()).links, [[1, 6]], `${L}: one to one: the other end lets go too`);
  await bub(pg, L, await it('A', 2), /A bun/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'match'); eq((await S2()).links.length, 2, `${L}: picture: match it`);
  await act(pg, 'unlink'); eq((await S2()).links.length, 1, `${L}: picture: take the line off`);
  await act(pg, 'unlink', true); ok(/no line/.test(await toast(pg, k)), `${L}: a disabled action says why`);
  await act(pg, 'col'); await swatch(pg, '#43A047'); eq((await S2()).col.a2, '#43A047', `${L}: picture: colour it`); await esc(pg);
  await bub(pg, L, await scr(pg, k, 1060, 220), /Which has more/); await act(pg, 'all'); eq((await S2()).links.length, 4, `${L}: match them all`);
  eq(await pg.locator(`${P} .ml-glow`).count(), 1, `${L}: the one left over glows`);
  ok(/1 more bun in the top row/.test(await pg.textContent(`${P} .wy-note`)), `${L}: "1 more bun in the top row"`);
  await pg.click(`${P} .wy-f [data-k="m"]`); eq((await hdr(pg, k)).m, 'Top: 1 more', `${L}: tap the ? shows which has more`);
  await shot(pg, `B-matched-${L.replace(/ /g, '-')}`);
  await bub(pg, L, await scr(pg, k, 1060, 220), /Which has more/); await act(pg, 'clear'); eq((await S2()).links.length, 0, `${L}: take the lines off`); await act(pg, 'spread'); eq((await S2()).tricky, false, `${L}: line them up`); await esc(pg);
  await bub(pg, L, await scr(pg, k, 1080, 330), /Bottom row: 4 buns/); await act(pg, 'add'); eq((await SUM(pg, k)).b, 5, `${L}: row: add one`);
  await act(pg, 'sub'); eq((await SUM(pg, k)).b, 4, `${L}: row: take one away`); await esc(pg);
  await pg.click(`${P} .wy-f [data-k="a"]`); await pg.click(`${P} .wy-f [data-k="a"]`); await kp(pg, ['7']); eq((await SUM(pg, k)).a, 7, `${L}: keypad: 7 on top`);
  await bub(pg, L, await it('A', 6), /A bun/); await act(pg, 'take'); eq((await SUM(pg, k)).a, 6, `${L}: picture: take it away`);
  await reset(pg, k); eq([(await SUM(pg, k)).a, (await SUM(pg, k)).links], [5, 0], `${L}: start again`);
  await magic(pg, '#D81B60', await it('B', 0)); eq((await S2()).col.b5, '#D81B60', `${L}: 🪄 colours a picture`);
  await drag(pg, await it('A', 0), await it('B', 0)); eq((await S2()).col.b5, '#D81B60', `${L}: the 🪄 colour survives a redraw`);
  // towers: on a step; line up the bottoms, match the cubes; drag a tower
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.matchline[1]({ k: 'matchline', a: 5, b: 7, kind_a: 'cube', kind_b: 'cube', mode: 'towers', spread: 'tricky' })); await pg.waitForTimeout(300);
  eq((await SUM(pg, k)).offB, 3, `${L}: towers: tricky stands one tower on a step`);
  await bub(pg, L, await scr(pg, k, 1060, 60), /Which is taller/); await act(pg, 'line'); eq((await SUM(pg, k)).offB, 0, `${L}: towers: line up the bottoms`);
  await act(pg, 'all'); eq((await SUM(pg, k)).match, true, `${L}: towers: match the cubes`); eq(await pg.locator(`${P} .ml-cube.left`).count(), 2, `${L}: the 2 cubes left over glow`); await esc(pg);
  ok(/taller, by 2 cubes/.test(await pg.textContent(`${P} .wy-note`)), `${L}: "The right tower is taller, by 2 cubes."`);
  await drag(pg, await it('B', 0), [(await it('B', 0))[0], (await it('B', 0))[1] - 90], 12); ok((await SUM(pg, k)).offB > 0, `${L}: towers: drag a tower up`);
  await bub(pg, L, await it('A', 2), /Left tower: 5 cubes/); await act(pg, 'add'); eq((await SUM(pg, k)).a, 6, `${L}: tower: add a cube`); await esc(pg);
  // b "?": build the bottom row
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.matchline[1]({ k: 'matchline', a: 3, b: '?', kind_a: 'cube', kind_b: 'cube', mode: 'objects' })); await pg.waitForTimeout(300);
  ok(/Make the bottom row/.test(await pg.textContent(`${P} .wy-note`)), `${L}: b "?": make the bottom row`);
  await click(pg, await scr(pg, k, 560, 330)); eq((await SUM(pg, k)).b, 1, `${L}: tap the empty row adds one`);
  await pg.evaluate(c => window.AwsajPlayer.TOOLS.matchline[1](c), cfg); await pg.waitForTimeout(300); await reset(pg, k);
  await finish(pg, k, k, cfg, L, async () => { await drag(pg, await it('A', 0), await it('B', 0)); });
}
const BFN = [geoboardB, paperfoldB, partitionB, matchlineB];
async function partB(b) {
  for (const [W, H, theme] of [[1920, 1080, 'light'], [1366, 768, 'dark']]) {
    if (process.env.BV && process.env.BV !== W + '-' + theme) continue;
    const pg = await page(b, W, H, theme);
    for (const f of BFN.filter(f => !process.env.BF || process.env.BF.split(',').includes(f.name))) {
      try { await f(pg, W, theme); } catch (e) { ok(false, `${f.name} ${W} ${theme}: ${String(e).slice(0, 1500)}`); if (process.env.DBG) await pg.screenshot({ path: process.env.DBG + '/' + f.name + '.png' }); }
      await pg.evaluate(() => { document.querySelectorAll('.wy-pop').forEach(p => p.remove()); document.querySelectorAll('.panel').forEach(p => { const x = p.querySelector('.ph .x'); if (x) x.click(); }); }).catch(() => { });
    }
    ok(!pg.errs.length, `B ${W} ${theme}: no console errors ${pg.errs.slice(0, 3)}`);
    await pg.context().close();
  }
}

/* ================================================================ C. beta off, tips, mount(), 1160 */
const CASE = { geoboard: ['g1-count-sides-on-2d-shapes', { k: 'geoboard', size: 5, shapes: [PLUS], show: ['sides'] }], paperfold: ['g3-fractions-on-a-number-line', { k: 'paperfold', shape: 'strip', parts: 4, shade: 3, line: true }],
  partition: ['g1-find-a-quarter', { k: 'partition', shape: 'circle', parts: 4, ways: 2 }], matchline: ['pk-1-less', { k: 'matchline', a: 5, b: 4, kind_a: 'bun', kind_b: 'bun', spread: 'tricky' }] };
async function partC(b) {
  for (const [W, H, theme] of [[1920, 1080, 'light'], [1366, 768, 'dark'], [1160, 720, 'light'], [1160, 720, 'dark']]) {
    const L = `C ${W} ${theme}`;
    const pg = await page(b, W, H, theme, { tips: true });
    await go(pg, 'k-1-more', 1);
    for (const k of KEYS) {
      await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, CASE[k][1]]); await pg.waitForTimeout(900);
      if (W === 1160) {
        await pg.evaluate(() => { const c = document.querySelector('.wy-coach [data-c="skip"]'); if (c) c.click(); });
        const lay = await layout(pg, P_(k)); ok(lay.on && !lay.hscroll && !lay.small.length, `${L} ${k}: layout ${JSON.stringify(lay)}`);
        const fit = await pg.evaluate(P => { const s = document.querySelector(P + ' .wy-svg svg').getBoundingClientRect(), h = document.querySelector(P + ' .wy-host').getBoundingClientRect(); return s.width > 120 && s.right <= h.right + 1 && s.left >= h.left - 1; }, P_(k));
        ok(fit, `${L} ${k}: the picture fits its window`);
        const pic = await picOK(pg, k); ok(pic.fits && !pic.slash, `${L} ${k}: not clipped ${JSON.stringify(pic)}`);
        await shot(pg, `C-1160-${theme}-${k}`);
        await pg.click(`${P_(k)} .ph .x`); continue;
      }
      ok(await pg.isVisible('.wy-coach'), `${L} ${k}: first-time tip shows`);
      ok(/Tip 1 of [23]/.test(await pg.textContent('.wy-coach').catch(() => '')), `${L} ${k}: tip 1`);
      const ring = await pg.evaluate(() => { const r = document.querySelector('.wy-ring').getBoundingClientRect(), c = document.querySelector('.wy-coach').getBoundingClientRect();
        return Math.max(0, Math.min(r.right, c.right) - Math.max(r.left, c.left)) * Math.max(0, Math.min(r.bottom, c.bottom) - Math.max(r.top, c.top)); }).catch(() => -1);
      ok(ring === 0, `${L} ${k}: the tip does not cover what it points at (${ring})`);
      await pg.click('.wy-coach [data-c="ok"]'); ok(/Tip 2 of/.test(await pg.textContent('.wy-coach').catch(() => '')), `${L} ${k}: tip 2`);
      await pg.click('.wy-coach [data-c="skip"]'); ok(await pg.isHidden('.wy-coach'), `${L} ${k}: skip tips`);
      await shot(pg, `C-${W}-${theme}-${k}`);
      await pg.click(`${P_(k)} .ph .x`);
    }
    if (W === 1160) { ok(!pg.errs.length, `${L}: no console errors ${pg.errs.slice(0, 3)}`); await pg.context().close(); continue; }
    const m = await pg.evaluate(async KEYS => {
      const out = {}, frame = () => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
      for (const k of KEYS) {
        const box = document.createElement('div'); box.style.cssText = 'position:fixed;left:10px;top:70px;width:560px;height:520px;z-index:999;display:flex;flex-direction:column'; document.body.appendChild(box);
        const ctx = window.AwsajTK.mount(k, box, { k }, { chrome: true }); await frame();
        const r = box.querySelector('.wy-svg svg').getBoundingClientRect(), part = [...box.querySelectorAll(ctx.def.parts)].find(e => ctx.partAt(e));
        out[k] = { svg: r.width > 50 && r.right <= 571 && r.bottom <= 591, bar: !!box.querySelector('.wy-mbar .wyhelp'), place: window.AwsajTK.place(k), parts: k === 'geoboard' && !ctx.s.bands.length ? true : !!part };
        ctx.destroy(); box.remove();
      }
      return out;
    }, KEYS);
    for (const k of KEYS) ok(m[k].svg && m[k].bar && m[k].parts && !!m[k].place, `${L}: mount ${k} ${JSON.stringify(m[k])}`);
    for (const k of KEYS) {     // ⚙ New tools (beta) off: these keys have no old tool, so the kit tool still opens
      const [slug, cfg] = CASE[k];
      await pg.goto(`${BASE}/lessons/${slug}/index.html`); await pg.waitForTimeout(450);
      await pg.evaluate(() => localStorage.setItem('awsajPlayer:newTools', '0'));
      await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, cfg]); await pg.waitForTimeout(500);
      await pg.evaluate(() => { const c = document.querySelector('.wy-coach [data-c="skip"]'); if (c) c.click(); });
      ok(await pg.evaluate(k => !!document.querySelector(`.panel.wyp[data-tk="${k}"]`), k), `${L}: New tools off: ${k} still opens (no old tool)`);
      await pg.evaluate(() => localStorage.setItem('awsajPlayer:newTools', '1'));
      await pg.evaluate(k => document.querySelector(`.panel.wyp[data-tk="${k}"] .ph .x`).click(), k);
    }
    ok(!pg.errs.length, `${L}: no console errors ${pg.errs.slice(0, 3)}`);
    await pg.context().close();
  }
}

/* ================================================================ P. the A+ layout */
async function partP(b) {
  for (const [W, H, theme] of [[1920, 1080, 'light'], [1366, 768, 'dark']]) {
    const L = `P ${W} ${theme}`;
    const ctx = await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
    await ctx.addInitScript(t => { try { if (sessionStorage.getItem('pcInit')) return; sessionStorage.setItem('pcInit', '1'); localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); localStorage.setItem('awsajPlayer:toolTheme', JSON.stringify(t)); } catch (e) { } }, theme);
    const pg = await ctx.newPage(); pg.errs = [];
    pg.on('pageerror', e => pg.errs.push(String(e))); pg.on('console', m => { if (m.type() === 'error' && !/favicon|Failed to load resource/.test(m.text())) pg.errs.push(m.text()); });
    await pg.route(/workers\.dev|\/api\//, r => r.fulfill({ status: 200, headers: { 'access-control-allow-origin': '*' }, contentType: 'application/json', body: '{}' }));
    for (const k of KEYS) {
      const [slug, cfg] = CASE[k];
      await pg.goto(`${BASE}/lessons/${slug}/index.html`); await pg.waitForTimeout(900);
      const i = await findSlide(pg, k); if (i >= 0) { await pg.goto(`${BASE}/lessons/${slug}/index.html#slide=${i + 1}`); await pg.waitForTimeout(700); }
      ok(await pg.evaluate(() => !!window.AwsajAplus), `${L} ${k}: the A+ layout is on`);
      const btn = await pg.evaluate(k => { const b = [...document.querySelectorAll('.ap-tb')].find(x => (x.dataset.tool || '').includes(`"k":"${k}"`)); return b ? { planned: b.classList.contains('planned'), dis: b.disabled } : null; }, k);
      if (btn) ok(!btn.planned && !btn.dis, `${L} ${k}: the A+ best-tools button is the real tool ${JSON.stringify(btn)}`);
      await pg.evaluate(c => window.AwsajAplus.openTool(c), cfg); await pg.waitForTimeout(700);
      const t = await pg.evaluate(id => { const el = document.getElementById(id); if (!el) return null; const host = el.parentElement.getBoundingClientRect(), r = el.getBoundingClientRect(), root = el.querySelector('.wyt'), pb = el.querySelector('.pb2'), svg = el.querySelector('.wy-svg svg');
        const sr = svg && svg.getBoundingClientRect();
        return { tk: !!(root && el._tk), zoom: pb ? pb.style.zoom || '' : '', inHost: r.left >= host.left - 2 && r.right <= host.right + 2 && r.top >= host.top - 2 && r.bottom <= host.bottom + 2, svgIn: !!sr && sr.width > 100 && sr.right <= r.right + 2 && sr.bottom <= r.bottom + 2, par: el.parentElement.className.slice(0, 40), hs: document.documentElement.scrollWidth > innerWidth + 1 }; }, 'p-' + k);
      ok(t && t.tk && t.inHost && t.svgIn && !t.zoom && !t.hs, `${L} ${k}: opens as the kit tool, fitted at its place ${JSON.stringify(t)}`);
      await shot(pg, `P-${W}-${theme}-${k}`);
    }
    ok(!pg.errs.length, `${L}: no console errors ${pg.errs.slice(0, 3)}`);
    await ctx.close();
  }
}

(async () => {
  const b = await chromium.launch();
  if (ONLY.includes('A')) await partA(b);
  if (ONLY.includes('K')) await partK(b);
  if (ONLY.includes('B')) await partB(b);
  if (ONLY.includes('C')) await partC(b);
  if (ONLY.includes('P')) await partP(b);
  await b.close();
  console.log(`tools_planned_c: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
