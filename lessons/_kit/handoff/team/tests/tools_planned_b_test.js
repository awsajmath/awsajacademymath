/* Planned tools, batch B, on the "Touch + Context" kit (lessons/player/tk/pb*.js): arrowcards (Place value arrow cards),
   countingstick (Counting stick), sharemat (Share and group), partmat (Part-whole mat with counters).
     node lessons/_kit/handoff/team/tests/tools_planned_b_test.js PORT [--shots]   (serve the repo root: python3 -m http.server PORT)
   A. 8 real lessons per tool (PK-G5), at 1920x1080 light, 1366x768 dark and 1160x720 light: the best-tools row shows the tool
      as built (not "coming soon") and its button opens the kit window loaded with the problem's values; no console errors,
      no page horizontal scroll, every control at least 44 px, the window on screen.
   K. Every set-up shape the lessons use (scanned from lessons/_kit/defs) and the spec's extra keys open with the right values.
   B. One lesson per tool, 1920 light and 1366 dark: every gesture and its bubble action, hints, why-disabled toasts, header
      ? -> shown -> keypad, 👁, undo, start again, help + Show me, A− / A+, ink, keyboard, recolour by bubble and by the 🪄 pen
      (survives a redraw and a value change), reopen keeps ink / ✕ clears it, remembered after a reload, 💬 feedback, dock /
      float; pictures: arrow heads at the end of their lines, stacked fractions (no slash in the picture), numbers big enough.
   P. The A+ layout (awsajPlayer:layout = aplus) at 1366 dark and 1920 light: the problem's tool row opens each real tool.
   ONLY=A,K,B,P picks parts; BV=1366-dark one size of part B; BF=arrowB,... some tools.
   Screenshots (jpg) with --shots: lessons/_kit/handoff/team/qa/planned_b/. Exit 1 on any failure. */
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path'), fs = require('fs');
const argv = process.argv.slice(2), SHOTS = argv.includes('--shots');
const PORT = argv.find(a => /^\d+$/.test(a)) || 8770, BASE = `http://localhost:${PORT}`;
const OUT = path.join(__dirname, '..', 'qa', 'planned_b') + '/';
if (SHOTS) fs.mkdirSync(OUT, { recursive: true });
const ONLY = (process.env.ONLY || 'A,K,B,P').split(',');
const KEYS = ['arrowcards', 'countingstick', 'sharemat', 'partmat'];
const LESSONS = {
  arrowcards: ['k-understand-20', 'k-partition-into-tens-and-ones', 'g1-partition-numbers-to-100', 'g1-write-numbers-to-100-in-words', 'g2-add-and-subtract-1s', 'g3-12-times-table-and-division-facts', 'g4-common-factors', 'g5-convert-metric-measures'],
  countingstick: ['pk-verbal-counting-beyond-20', 'k-count-in-5s', 'k-count-in-10s', 'g1-count-in-3s', 'g2-count-in-50s', 'g3-6-times-table-and-division-facts', 'g4-add-fractions-within-1', 'g5-generate-two-sequences-using-two-different-rules'],
  sharemat: ['pk-even-and-odd-sharing', 'k-make-equal-groups-sharing', 'k-make-equal-groups-grouping', 'g1-find-the-whole', 'g2-odd-and-even-numbers', 'g3-12-times-table-and-division-facts', 'g4-common-factors', 'g5-2-step-function-machines'],
  partmat: ['pk-bonds-to-10-2-parts', 'k-addition-add-together', 'k-add-or-subtract-1-or-2', 'k-partition-into-tens-and-ones', 'g1-bonds-to-10', 'g1-add-by-making-10', 'g2-partition-numbers-to-100', 'g2-inverse-operations'],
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
  await pg.fill('#fbText', 'planned b note'); await pg.click('#fbSend'); await pg.waitForTimeout(400);
  const post = pg.posts.filter(x => x.text === 'planned b note').pop();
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
  const t = document.querySelector(`.panel.wyp[data-tk="${k}"]`)._tk, s = t.s, sm = t.summary();
  const n = (v, d) => { const x = typeof v === 'number' ? v : parseFloat(String(v).replace(/,/g, '')); return Number.isFinite(x) ? x : d; };
  if (k === 'arrowcards') {
    if (cfg.target != null) return sm.target === t.def.numStr(Object.assign({ col: {} }, t.def.parse(cfg.target))) && sm.n === '0';
    const v = String(cfg.n).trim() === '?' ? cfg.answer : cfg.n, P = t.def.parse(v);
    if (!P || P.big) return sm.n === '347';
    const want = t.def.numStr(Object.assign({ col: {} }, P));
    return sm.n === want && (cfg.split ? sm.stacked.length === 0 && sm.out.length === sm.digits.filter(Boolean).length : sm.out.length === 0);
  }
  if (k === 'countingstick') {
    const ask = (Array.isArray(cfg.ask) ? cfg.ask : cfg.ask != null ? [cfg.ask] : []).map(Number);
    const st = t.def.rat(cfg.step != null ? cfg.step : 1), f0 = n(cfg.from, 0);
    return JSON.stringify(sm.ask) === JSON.stringify([...new Set(ask)].sort((a, b) => a - b)) && sm.N === Math.min(12, Math.max(10, ...ask)) && sm.vals[0] === t.def.valText(s, 0) &&
      (typeof cfg.step === 'string' || Math.abs(n(sm.vals[1]) - (f0 + st.a / st.b)) < 1e-9) && (cfg.hide !== true || sm.shown.length === 1);
  }
  if (k === 'sharemat') {
    const mode = cfg.mode === 'groups' ? 'group' : cfg.mode || 'share', q = String(cfg.total).trim() === '?';
    if (q) return sm.mode === 'build' && sm.total === 0 && sm.G === Math.min(40, n(cfg.groups, 2));
    if (mode === 'fair') return sm.mode === 'fair' && sm.total === (cfg.start ? cfg.start.reduce((a, b) => a + b, 0) : n(cfg.total)) && (!cfg.start || JSON.stringify(sm.plates) === JSON.stringify(cfg.start));
    return sm.mode === mode && sm.total === n(cfg.total != null ? cfg.total : cfg.n) && sm.pile === sm.total && (mode === 'group' ? sm.E === n(cfg.each != null ? cfg.each : cfg.size) : sm.G === Math.min(40, n(cfg.groups, 2)));
  }
  if (k === 'partmat') {
    const parts = cfg.parts.map(x => x === '?' ? null : n(x)), w = cfg.whole === '?' ? parts[0] + parts[1] : n(cfg.whole);
    const a = parts[0] != null ? parts[0] : w - parts[1], b = parts[1] != null ? parts[1] : w - parts[0];
    const parted = cfg.start === 'parts';
    return sm.whole === w && sm.a === (parted ? a : 0) && sm.b === (parted ? b : 0) && sm.inWhole === (parted ? 0 : w) && sm.cup === (cfg.hide === 'part' ? 2 : null) && (sm.kind === 'ten') === (cfg.kind === 'ten' || w > 30);
  }
  return false;
}, [k, cfg]);
const SEEN = {};

/* ================================================================ A. real lessons: open from the best-tools row */
async function partA(b) {
  for (const [W, H, theme] of [[1920, 1080, 'light'], [1366, 768, 'dark'], [1160, 720, 'light']]) {
    const pg = await page(b, W, H, theme);
    for (const k of KEYS) {
      for (const slug of LESSONS[k].slice(0, W === 1160 ? 2 : 8)) {
        await pg.goto(`${BASE}/lessons/${slug}/index.html`); await pg.waitForTimeout(250);
        const i = await findSlide(pg, k); if (i < 0) { ok(false, `${slug}: names ${k}`); continue; }
        await go(pg, slug, i);
        const L = `A ${slug} ${W} ${k}`;
        const row = await pg.evaluate(k => { const b = document.querySelector(`#guide .gbb[data-k="${k}"]`); return b ? { planned: b.classList.contains('planned'), soon: !!b.querySelector('.gbs') } : null; }, k);
        if (row) ok(!row.planned && !row.soon, `${L}: the best-tools row shows the tool as built ${JSON.stringify(row)}`);
        const how = await openFromGuide(pg, k); await pg.waitForTimeout(450);
        const info = await pg.evaluate(k => { const p = document.querySelector(`.panel.wyp[data-tk="${k}"]`); return p ? { tk: p.dataset.tk } : null; }, k);
        // a plain share / group of counters opens the merged Share and group tool (equalgroups, tool audit merge 11 Dec)
        if (!info && k === 'sharemat' && await pg.evaluate(() => !!document.querySelector('.panel.wyp[data-tk="equalgroups"]'))) {
          ok(true, `${L}: opened the merged Share and group tool (${how})`);
          SEEN[k + W] = (SEEN[k + W] || 0) + 1; if (how === 'best') SEEN['row' + k + W] = (SEEN['row' + k + W] || 0) + 1;
          const lay = await layout(pg, '.panel.wyp[data-tk="equalgroups"]');
          ok(lay.on, `${L}: window on screen`); ok(!lay.hscroll, `${L}: no page horizontal scroll`);
          await pg.evaluate(() => document.querySelectorAll('.panel').forEach(p => { const x = p.querySelector('.ph .x'); if (x) x.click(); else p.remove(); }));
          continue;
        }
        ok(info && info.tk === k, `${L}: opened the kit window (${how}) ${JSON.stringify(info)}`);
        if (!info) continue;
        SEEN[k + W] = (SEEN[k + W] || 0) + 1; if (how === 'best') SEEN['row' + k + W] = (SEEN['row' + k + W] || 0) + 1;
        const cfg = await pg.evaluate(k => document.querySelector(`.panel.wyp[data-tk="${k}"]`)._tk.cfg, k);
        ok(await loaded(pg, k, cfg), `${L}: values loaded from the problem ${JSON.stringify(cfg)} -> ${JSON.stringify(await SUM(pg, k))}`);
        const lay = await layout(pg, `.panel.wyp[data-tk="${k}"]`);
        ok(lay.on, `${L}: window on screen`); ok(!lay.hscroll, `${L}: no page horizontal scroll`); ok(!lay.small.length, `${L}: controls >= 44 px ${JSON.stringify(lay.small)}`);
        ok(!(await pg.evaluate(k => /\d\/\d/.test(document.querySelector(`.panel.wyp[data-tk="${k}"] .wy-svg svg`).textContent + document.querySelector(`.panel.wyp[data-tk="${k}"] .wy-vals`).textContent), k)), `${L}: no slash fractions in the tool`);
        if (SHOTS && (W !== 1366 || slug === LESSONS[k][5]) && LESSONS[k].indexOf(slug) % 3 === 1) await shot(pg, `A-${W}-${theme}-${k}-${slug}`);
        await pg.evaluate(() => document.querySelectorAll('.panel').forEach(p => { const x = p.querySelector('.ph .x'); if (x) x.click(); else p.remove(); }));
      }
      ok((SEEN[k + W] || 0) >= (W === 1160 ? 2 : 8), `A ${W}: ${k} opened from real lessons (${SEEN[k + W] || 0})`);
      ok((SEEN['row' + k + W] || 0) >= 1, `A ${W}: ${k} opened from a best-tools row button (${SEEN['row' + k + W] || 0})`);
    }
    ok(!pg.errs.length, `A ${W}: no console errors ${pg.errs.slice(0, 3)}`);
    await pg.context().close();
  }
}

/* ================================================================ K. the set-up shapes the lessons use (+ the spec's keys) */
const KCASES = [
  { k: 'arrowcards', n: 347 }, { k: 'arrowcards', n: 3000, split: true }, { k: 'arrowcards', n: '5462' }, { k: 'arrowcards', n: '1000000', split: true }, { k: 'arrowcards', n: 9080800, split: true },
  { k: 'arrowcards', n: 307, split: true }, { k: 'arrowcards', n: 42, split: true, blocks: true }, { k: 'arrowcards', target: 526, cols: ['H', 'T', 'O'], blocks: true }, { k: 'arrowcards', n: '3.45', words: true },
  { k: 'arrowcards', n: '?', answer: 84, split: true }, { k: 'arrowcards', n: 12345678 }, { k: 'arrowcards', n: 347, ask: 'T', label: 'Arrow cards: 347' },
  { k: 'countingstick', step: 6 }, { k: 'countingstick', step: 7, ask: [8] }, { k: 'countingstick', step: 50, from: 0 }, { k: 'countingstick', step: 4, from: 0, ask: 4 },
  { k: 'countingstick', step: 7, hide: true, ask: [4, 5, 8, 9] }, { k: 'countingstick', step: 0 }, { k: 'countingstick', step: 4, ask: [12] }, { k: 'countingstick', step: 100000, from: 400000 },
  { k: 'countingstick', step: '1/4' }, { k: 'countingstick', step: 0.1, from: 2 }, { k: 'countingstick', step: 16, from: 0, ask: 3 }, { k: 'countingstick', step: 10, from: 455 },
  { k: 'sharemat', total: 12, groups: 4, mode: 'share' }, { k: 'sharemat', total: 48, groups: 4, mode: 'share', answer: 12 }, { k: 'sharemat', total: 18, groups: 2, mode: 'share', pairs: true },
  { k: 'sharemat', total: 24, each: 12, mode: 'group', answer: 2 }, { k: 'sharemat', total: 7, mode: 'fair', pairs: true }, { k: 'sharemat', mode: 'fair', start: [4, 1, 3], total: 8, groups: 3, item: 'apple' },
  { k: 'sharemat', mode: 'share', total: 8, groups: 2, item: 'counter', answer: 4 }, { k: 'sharemat', mode: 'share', total: 6, groups: 3, item: 'sweet', plate: 'child', answer: 2 },
  { k: 'sharemat', mode: 'group', total: 10, each: 2, item: 'ball', plate: 'hoop', answer: 5 }, { k: 'sharemat', total: '?', groups: 4, mode: 'share' }, { k: 'sharemat', total: 0, groups: 37, mode: 'share', answer: 0 },
  { k: 'sharemat', total: 4, groups: 1, mode: 'share' }, { k: 'sharemat', total: 33, groups: 11, mode: 'share', answer: 3 }, { k: 'sharemat', n: 10, size: 5, mode: 'groups' },
  { k: 'partmat', whole: 5, parts: [3, 2], start: 'parts' }, { k: 'partmat', whole: 6, parts: [4, 2], start: 'whole', hide: 'part' }, { k: 'partmat', whole: 20, parts: [5, 15], hide: 'part' },
  { k: 'partmat', whole: 14, parts: [10, 4], kind: 'ten', start: 'whole' }, { k: 'partmat', whole: 46, parts: [30, '?'], kind: 'ten', answer: 16, start: 'parts' }, { k: 'partmat', whole: '?', parts: [2, 3], start: 'parts', side: 'left' },
  { k: 'partmat', whole: 28, parts: [14, 14], start: 'whole', side: 'bottom', facts: true }, { k: 'partmat', whole: 10, parts: [6, 4], kind: 'strawberry', start: 'whole', side: 'right' },
];
async function partK(b) {
  const pg = await page(b, 1366, 768, 'light');
  await go(pg, 'k-understand-20', 1);
  for (const cfg of KCASES) {
    const k = cfg.k, L = `K ${JSON.stringify(cfg)}`;
    await pg.evaluate(c => window.AwsajPlayer.TOOLS[c.k][1](c), cfg); await pg.waitForTimeout(150);
    ok(await pg.evaluate(k => !!document.querySelector(`.panel.wyp[data-tk="${k}"]`), k), `${L}: opens the kit tool`);
    ok(await loaded(pg, k, cfg), `${L}: values ${JSON.stringify(await SUM(pg, k))}`);
    if (cfg.label) ok(new RegExp(cfg.label.slice(0, 6)).test(await pg.textContent(`.panel.wyp[data-tk="${k}"] .ph .pt`)), `${L}: the label is the window title`);
    ok(!(await pg.evaluate(k => /\d\/\d/.test(document.querySelector(`.panel.wyp[data-tk="${k}"] .wy-svg svg`).textContent + document.querySelector(`.panel.wyp[data-tk="${k}"] .wy-vals`).textContent), k)), `${L}: fractions are stacked (no slash)`);
    if (k === 'arrowcards' && cfg.n === 12345678) ok(/Too big/.test(await pg.textContent(`.panel.wyp[data-tk="${k}"] .wy-note`)), `${L}: too big -> a note, 347`);
    if (k === 'arrowcards' && cfg.n === 307) ok(await pg.evaluate(() => !!document.querySelector('.panel.wyp[data-tk="arrowcards"] [data-slot="1"]')), `${L}: the empty tens slot shows`);
    if (k === 'arrowcards' && cfg.ask) ok(await pg.evaluate(() => /\?/.test(document.querySelector('.panel.wyp[data-tk="arrowcards"] [data-card="1"]').textContent)), `${L}: the asked card shows ?`);
    if (k === 'arrowcards' && cfg.words) ok(await pg.evaluate(() => !!document.querySelector('.panel.wyp[data-tk="arrowcards"] .w2-q[data-q="w"]')), `${L}: the words line`);
    if (k === 'countingstick' && cfg.step === '1/4') eq((await SUM(pg, k)).vals.slice(4, 6), ['1', '1 1/4'], `${L}: quarters, mixed numbers past 1`);
    if (k === 'countingstick' && cfg.step === 0) ok((await SUM(pg, k)).vals.every(v => v === '0'), `${L}: step 0: every mark is 0`);
    if (k === 'countingstick' && cfg.step === 0.1) eq((await SUM(pg, k)).vals[3], '2.3', `${L}: decimal steps`);
    if (k === 'partmat' && cfg.hide === 'part') eq((await hdr(pg, k)).b, '?', `${L}: the hidden part is ? in the header`);
    if (k === 'partmat' && cfg.facts) eq(await pg.locator('.panel.wyp[data-tk="partmat"] [data-fact]').count(), 4, `${L}: four facts`);
    if (k === 'sharemat' && cfg.groups === 37) eq(await pg.locator('.panel.wyp[data-tk="sharemat"] .pb-plate').count(), 37, `${L}: 37 plates drawn`);
    const lay = await layout(pg, `.panel.wyp[data-tk="${k}"]`); ok(lay.on && !lay.hscroll && !lay.small.length, `${L}: layout ${JSON.stringify(lay)}`);
    await pg.evaluate(k => { const p = document.querySelector(`.panel.wyp[data-tk="${k}"]`); if (p) p.querySelector('.ph .x').click(); }, k);
  }
  // no set-up (the Tools menu): each opens in free mode
  for (const k of KEYS) {
    await pg.evaluate(k => window.AwsajPlayer.TOOLS[k][1](), k); await pg.waitForTimeout(150);
    ok(await pg.evaluate(k => !!document.querySelector(`.panel.wyp[data-tk="${k}"]`), k), `K ${k} (no set-up): opens in free mode`);
    await pg.evaluate(k => { const p = document.querySelector(`.panel.wyp[data-tk="${k}"]`); if (p) p.querySelector('.ph .x').click(); }, k);
  }
  ok(!pg.errs.length, `K: no console errors ${pg.errs.slice(0, 3)}`);
  await pg.context().close();
}

/* ================================================================ B. one lesson per tool */
const redraw = (pg, k) => pg.evaluate(k => document.querySelector(`.panel.wyp[data-tk="${k}"]`)._tk.draw(), k);
const topCard = (pg, x, y) => pg.evaluate(([x, y]) => { const e = document.elementFromPoint(x, y), c = e && e.closest('[data-card]'); return c ? +c.dataset.card : null; }, [x, y]);
async function arrowB(pg, W, theme) {
  const k = 'arrowcards', L = `arrowcards ${W} ${theme}`, P = P_(k), cfg = { k, n: 347 };
  await openOn(pg, 'g2-add-and-subtract-1s', k, cfg);
  const st = () => SUM(pg, k), card = p => call(pg, k, 'cardC', p);
  let s = await st(); eq([s.n, s.stacked, s.out], ['347', [2, 1, 0], []], `${L}: 347 opens stacked`);
  for (const p of [2, 1, 0]) { const c = await card(p); eq(await topCard(pg, c[0], c[1]), p, `${L}: stacked, the ${['ones', 'tens', 'hundreds'][p]} digit shows the ${p} card`); }
  const fs = await pg.evaluate(P => Math.min(...[...document.querySelectorAll(P + ' .pb-card text')].map(e => e.getBoundingClientRect().height)), P);
  ok(fs >= 24, `${L}: card digits are big enough to read on a board (${Math.round(fs)} px)`);
  const h = await hdr(pg, k); eq([h.n, h.x], ['347', '?'], `${L}: header: the number, the expanded form is ?`);
  await pg.click(`${P} .wy-f [data-k="x"]`); eq((await hdr(pg, k)).x, '300 + 40 + 7', `${L}: tap ? shows the expanded form`);
  await bub(pg, L + ' card 40', await card(1), /40/); await act(pg, 'pull'); await pg.waitForTimeout(60);
  ok(/worth 40/.test(await toast(pg, k)), `${L}: pull out the 4: "worth 40" toast`); eq((await st()).out, [1], `${L}: bubble Pull it out`);
  await esc(pg); await shot(pg, `B-${W}-${theme}-arrowcards-one-out`);
  await drag(pg, await card(2), await call(pg, k, 'apartC')); eq((await st()).out.sort(), [1, 2], `${L}: drag the 300 card out of the stack`);
  await drag(pg, await card(1), await call(pg, k, 'stackC')); eq((await st()).out, [2], `${L}: drag the 40 card onto the stack`);
  await bub(pg, L + ' card 300 out', await card(2), /300/); await act(pg, 'push'); eq((await st()).out, [], `${L}: bubble Push it in`); await esc(pg);
  await bub(pg, L + ' stack', await call(pg, k, 'stackC'), /347/); await act(pg, 'apart'); eq((await st()).out, [2, 1, 0], `${L}: Pull apart`);
  await act(pg, 'apart', true); ok(/apart/.test(await toast(pg, k)), `${L}: Pull apart again is disabled with a reason`);
  await act(pg, 'together'); eq((await st()).stacked, [2, 1, 0], `${L}: Push together`);
  await act(pg, 'words'); ok(await pg.isVisible(`${P} .w2-q[data-q="w"]`), `${L}: words line`); await act(pg, 'blocks'); await esc(pg);
  await pg.click(`${P} .w2-q[data-q="w"]`); ok(/three hundred forty-seven/.test(await pg.textContent(`${P} .w2-q[data-q="w"]`)), `${L}: tap ? shows the words`);
  await bub(pg, L + ' stack', await call(pg, k, 'stackC'), /347/); await act(pg, 'apart'); await esc(pg);
  ok(await pg.locator(`${P} .pb-blk`).count() === 14, `${L}: base-ten blocks over the cards (3 + 4 + 7)`);
  await bub(pg, L + ' ones', await card(0), /7/); await act(pg, 'more'); eq((await st()).n, '348', `${L}: One more one`); await act(pg, 'less'); eq((await st()).n, '347', `${L}: One less one`); await esc(pg);
  await field(pg, k, 'n'); await kp(pg, ['3', '0', '9']); s = await st(); eq([s.n, s.out], ['309', [2, 0]], `${L}: keypad: a new number keeps the cards apart`);
  ok(await pg.isVisible(`${P} [data-slot="1"]`), `${L}: 309: the empty tens slot`);
  await bub(pg, L + ' ones 9', await card(0), /9/); await act(pg, 'more', true); ok(/9 at most/.test(await toast(pg, k)), `${L}: one more than 9 is disabled with a reason`); await esc(pg);
  await bub(pg, L + ' slot', await call(pg, k, 'slotC', 1), /0 tens/); await act(pg, 'put'); eq((await st()).n, '319', `${L}: Put in 1 ten`);
  await bub(pg, L + ' card 300 colour', await card(2), /300/); await act(pg, 'col'); await swatch(pg, '#43A047'); await esc(pg);
  ok(await pg.evaluate(P => /43a047|67, 160, 71/i.test(document.querySelector(P + ' [data-card="2"] .pb-cardb').style.fill), P), `${L}: recolour a card by its bubble`);
  await magic(pg, '#1E88E5', await card(1)); eq(Object.keys((await S(pg, k)).col).sort(), ['c1', 'c2'], `${L}: the 🪄 pen colours a card`);
  await redraw(pg, k); await bub(pg, L + ' 300', await card(2), /300/); await act(pg, 'more'); await esc(pg);
  eq(Object.keys((await S(pg, k)).col).sort(), ['c1', 'c2'], `${L}: colours survive a redraw and a value change`);
  await undo(pg); eq((await st()).n, '319', `${L}: Undo`);
  await reset(pg, k); s = await st(); eq([s.n, s.stacked, s.coloured], ['347', [2, 1, 0], 0], `${L}: Start again`);
  await shot(pg, `B-${W}-${theme}-arrowcards`);
  await finish(pg, k, k, cfg, L, async () => { await bub(pg, L, await call(pg, k, 'stackC'), /347/); await act(pg, 'apart'); await esc(pg); });
}
async function stickB(pg, W, theme) {
  const k = 'countingstick', L = `countingstick ${W} ${theme}`, P = P_(k), cfg = { k, step: 7, ask: [4, 5, 8, 9] };
  await openOn(pg, 'g3-6-times-table-and-division-facts', k, cfg);
  const st = () => SUM(pg, k), mk = i => call(pg, k, 'mkC', i);
  let s = await st(); eq([s.N, s.vals[10], s.ask, s.cnt], [10, '70', [4, 5, 8, 9], 0], `${L}: 11 marks, 0 to 70, four ?`);
  eq(await hdr(pg, k), { j: '0', st: '7', fr: '0', v: '?' }, `${L}: header: jumps, count in, start, number ?`);
  const fs = await pg.evaluate(P => Math.min(...[...document.querySelectorAll(P + ' .cs-mk text')].map(e => e.getBoundingClientRect().height)), P);
  ok(fs >= 16, `${L}: the numbers are big enough (${Math.round(fs)} px)`);
  await click(pg, await mk(4)); ok(!(await st()).ask.includes(4) && (await st()).shown.includes(4), `${L}: tap a ? shows it (28)`);
  await bub(pg, L + ' mark 6', await mk(6), /42/); await act(pg, 'to'); eq((await st()).cnt, 6, `${L}: Count to here (6 jumps)`); await esc(pg);
  await arrowCheck(pg, k, L, 6);
  await pg.click(`${P} .wy-f [data-k="v"]`); eq((await hdr(pg, k)).v, '42', `${L}: the number reached: 42`);
  await bub(pg, L + ' mark 3', await mk(3), /21/); await act(pg, 'hide'); ok(!(await st()).shown.includes(3), `${L}: Hide this number`);
  await act(pg, 'show'); ok((await st()).shown.includes(3), `${L}: Show this number`); await act(pg, 'ask'); ok((await st()).ask.includes(3), `${L}: Put a ? here`);
  await act(pg, 'ask', true); ok(/already/.test(await toast(pg, k)), `${L}: ? twice is disabled with a reason`); await esc(pg);
  await drag(pg, await mk(0), await mk(9)); eq((await st()).cnt, 9, `${L}: drag along the stick counts 9 jumps`);
  const bg = await call(pg, k, 'bgC');
  await bub(pg, L + ' stick', bg, /Count in 7/); await act(pg, 'on'); eq((await st()).cnt, 10, `${L}: Count on one jump`);
  await act(pg, 'on', true); ok(/end of the stick/.test(await toast(pg, k)), `${L}: count on at the end is disabled with a reason`);
  await act(pg, 'back'); eq((await st()).cnt, 9, `${L}: Count back one jump`);
  await act(pg, 'mid'); ok((await st()).mid && await pg.locator(`${P} .cs-ring`).count() === 2, `${L}: the middle and the end`);
  ok(/5 × 7 = 35/.test(await pg.textContent(`${P} .wy-svg svg`)), `${L}: "5 × 7 = 35" written`);
  await act(pg, 'hideall'); eq((await st()).shown, [0], `${L}: Hide all the numbers`); await act(pg, 'hideall'); ok((await st()).shown.length >= 9, `${L}: Show all the numbers`); await esc(pg);
  await bub(pg, L + ' section 3', await call(pg, k, 'secC', 2), /Section 3/); await act(pg, 'to'); eq((await st()).cnt, 3, `${L}: section: Count to its end`);
  await act(pg, 'col'); await swatch(pg, '#FB8C00'); await esc(pg);
  await magic(pg, '#1E88E5', await call(pg, k, 'secC', 6)); eq(Object.keys((await S(pg, k)).col).sort(), ['s2', 's6'], `${L}: recolour sections by bubble and 🪄 pen`);
  await field(pg, k, 'st'); await kp(pg, ['6']); s = await st(); eq([s.step, s.vals[10]], ['6', '60'], `${L}: keypad: count in 6`);
  eq(Object.keys((await S(pg, k)).col).sort(), ['s2', 's6'], `${L}: colours survive a value change`);
  await undo(pg); eq((await st()).step, '7', `${L}: Undo`);
  await shot(pg, `B-${W}-${theme}-countingstick`);
  await reset(pg, k); s = await st(); eq([s.cnt, s.ask, s.coloured], [0, [4, 5, 8, 9], 0], `${L}: Start again`);
  await finish(pg, k, k, cfg, L, async () => { await drag(pg, await mk(0), await mk(5)); });
}
async function partmatB(pg, W, theme) {
  const k = 'partmat', L = `partmat ${W} ${theme}`, P = P_(k), cfg = { k, whole: 6, parts: [5, 1], start: 'whole' };
  await openOn(pg, 'k-addition-add-together', k, cfg);
  const st = () => SUM(pg, k), pc = c => call(pg, k, 'pcC', c), cc = (c, dy) => call(pg, k, 'cC', c, dy || 0);
  let s = await st(); eq([s.whole, s.inWhole, s.a, s.b], [6, 6, 0, 0], `${L}: 6 counters start in the whole`);
  const pics = await pg.evaluate(P => [...document.querySelectorAll(P + ' .pb-it .pb-ctr')].map(e => e.getBoundingClientRect().width), P);
  ok(pics.length === 6 && Math.min(...pics) >= 22, `${L}: counters big enough (${pics.map(Math.round)})`);
  await drag(pg, await pc(0), await cc(1, -60)); eq([(await st()).a, (await st()).inWhole], [1, 5], `${L}: drag a counter into a part`);
  const off = await call(pg, k, 'cC', 0); await drag(pg, await pc(0), [off[0] + 5, off[1] + 300 > 1000 ? off[1] - 5 : off[1]]); // inside the whole: no change for a whole counter
  const bx = await pg.evaluate(P => { const r = document.querySelector(P + ' .wy-svg svg').getBoundingClientRect(); return [r.right - 8, r.top + 8]; }, P);
  await drag(pg, await pc(1), bx); ok(/circle/.test(await toast(pg, k)) && (await st()).a === 1, `${L}: a drop outside the circles puts it back`);
  await bub(pg, L + ' counter', await pc(0), /counter/i); await act(pg, 'to2'); eq((await st()).b, 1, `${L}: bubble Move it to the right part`); await esc(pg);
  await bub(pg, L + ' counter in part', await pc(2), /counter/i); await act(pg, 'to0'); eq((await st()).b, 0, `${L}: bubble Move it back to the whole`); await esc(pg);
  await bub(pg, L + ' part', await cc(2), /right part/); await act(pg, 'one'); eq((await st()).b, 1, `${L}: Move one here`);
  await act(pg, 'five', true); ok(/fewer than 5/.test(await toast(pg, k)), `${L}: Move 5 with 4 left is disabled with a reason`);
  await act(pg, 'back'); eq((await st()).b, 0, `${L}: Move them back`); await esc(pg);
  await bub(pg, L + ' whole', await cc(0), /whole/i); await act(pg, 'make'); s = await st(); eq([s.a, s.b, s.inWhole], [5, 1, 0], `${L}: Make the parts 5 and 1`);
  ok(/5 is a part\. 1 is a part\. The whole is 6\./.test(await pg.textContent(`${P} .wy-note`)), `${L}: the sentence frame fills in`);
  await act(pg, 'slide'); eq((await st()).inWhole, 6, `${L}: Slide back: the whole is still 6`); await esc(pg);
  const c0 = await cc(0, 0), r0 = await pg.evaluate(([P]) => { const t = document.querySelector(P)._tk, [cx, cy, R] = [500, 225, 200]; return [t.toScreen(cx - R * 0.75, cy - R * 0.6), t.toScreen(cx + R * 0.75, cy + R * 0.7)]; }, [P]); void c0;
  await dragPath(pg, [r0[0], [r0[1][0], r0[0][1]], r0[1]]);
  ok(/circled/.test(await bubTitle(pg) || ''), `${L}: ring counters -> group bubble`); await act(pg, 'to2'); ok((await st()).b >= 2, `${L}: ring + Move them to the right part (${(await st()).b})`); await esc(pg);
  await bub(pg, L + ' part cup', await cc(2), /right part/); await act(pg, 'cup'); eq([(await st()).cup, (await hdr(pg, k)).b], [2, '?'], `${L}: hide a part under a cup`);
  await click(pg, await cc(2, -80)); eq((await st()).cup, null, `${L}: tap the cup to lift it`);
  await pg.click(`${P} [data-facts]`); eq(await pg.locator(`${P} [data-fact]`).count(), 4, `${L}: Facts: four facts`);
  await click(pg, await elc(pg, `${P} [data-fact="2"]`)); ok(await pg.locator(`${P} .pm-c.sel`).count() === 3, `${L}: tap a fact lights its circles`);
  await bub(pg, L + ' counter colour', await pc(0), /counter/i); await act(pg, 'col'); await swatch(pg, '#FDD835'); await esc(pg);
  await magic(pg, '#43A047', await cc(1, -20)); const cols = Object.keys((await S(pg, k)).col); ok(cols.length === 2 && cols.includes('c1'), `${L}: recolour a counter (bubble) and a circle (🪄 pen) ${cols}`);
  await redraw(pg, k); eq(Object.keys((await S(pg, k)).col).length, 2, `${L}: colours survive a redraw`);
  await undo(pg); eq(Object.keys((await S(pg, k)).col).length, 1, `${L}: Undo`);
  await shot(pg, `B-${W}-${theme}-partmat`);
  await reset(pg, k); s = await st(); eq([s.inWhole, s.cup, s.facts, s.coloured], [6, null, false, 0], `${L}: Start again`);
  await finish(pg, k, k, cfg, L, async () => { await drag(pg, await pc(0), await cc(1, -60)); });
}
async function shareB(pg, W, theme) {
  const k = 'sharemat', L = `sharemat ${W} ${theme}`, P = P_(k), cfg = { k, total: 12, groups: 4, mode: 'share' };
  await openOn(pg, 'g3-12-times-table-and-division-facts', k, cfg);
  const st = () => SUM(pg, k), pile = () => call(pg, k, 'pileC'), plate = c => call(pg, k, 'plateC', c), it = loc => call(pg, k, 'itC', loc);
  let s = await st(); eq([s.pile, s.plates], [12, [0, 0, 0, 0]], `${L}: 12 in the pile, 4 plates`);
  eq(await hdr(pg, k), { T: '12', G: '4', e: '?' }, `${L}: header: total, plates, each ?`);
  await bub(pg, L + ' pile', await pile(), /Pile: 12/); await act(pg, 'one'); eq((await st()).plates, [1, 0, 0, 0], `${L}: Deal one`);
  await act(pg, 'round'); eq((await st()).plates, [1, 1, 1, 1], `${L}: One to each (finishes the round)`);
  await act(pg, 'fair'); ok(/fair: 1 each/.test(await toast(pg, k)), `${L}: Is it fair?`);
  await act(pg, 'all'); s = await st(); eq([s.plates, s.pile], [[3, 3, 3, 3], 0], `${L}: Deal them all`); await esc(pg);
  ok(/12 shared between 4 is \? each\./.test(await pg.textContent(`${P} .wy-note`)), `${L}: the words keep the answer hidden: "12 shared between 4 is ? each."`);
  await pg.click(`${P} .wy-f [data-k="e"]`); eq((await hdr(pg, k)).e, '3', `${L}: tap ? shows each: 3`);
  ok(/12 shared between 4 is 3 each\./.test(await pg.textContent(`${P} .wy-note`)), `${L}: "12 shared between 4 is 3 each."`);
  ok(/12 ÷ 4 = 3/.test(await pg.textContent(`${P} .wy-note`)), `${L}: G3: 12 ÷ 4 = 3`);
  await field(pg, k, 'T'); await kp(pg, ['1', '4']); s = await st(); eq([s.total, s.pile], [14, 14], `${L}: keypad: 14 in all`);
  await bub(pg, L + ' pile 14', await pile(), /Pile: 14/); await act(pg, 'all'); eq((await st()).plates, [3, 3, 3, 3], `${L}: deal 14: 3 each`);
  await act(pg, 'one', true); ok(/2 left over/.test(await toast(pg, k)), `${L}: the remainder: "Not enough for one each: 2 left over"`); await esc(pg);
  ok(/2<\/b> left over/.test(await pg.innerHTML(`${P} .wy-note`)), `${L}: the words flag 2 left over`);
  await drag(pg, await it(0), await pile()); eq((await st()).plates, [2, 3, 3, 3], `${L}: drag one back to the pile`);
  await drag(pg, await it(-1), await plate(0)); eq((await st()).plates, [3, 3, 3, 3], `${L}: drag one from the pile to a plate`);
  await bub(pg, L + ' plate', await plate(1), /Plate 2/); await act(pg, 'back'); eq((await st()).plates, [3, 2, 3, 3], `${L}: plate: Take one back`);
  await act(pg, 'one'); eq((await st()).plates, [3, 3, 3, 3], `${L}: plate: Put one here`); await act(pg, 'give'); eq((await st()).plates.reduce((a, b) => a + b), 12, `${L}: plate: Give one away`);
  await act(pg, 'col'); await swatch(pg, '#1E88E5'); await esc(pg);
  await bub(pg, L + ' item', await it(3), /counter/i); await act(pg, 'back'); eq((await st()).pile, 3, `${L}: object: Put it back in the pile`);
  await bub(pg, L + ' item', await it(0), /counter/i); await act(pg, 'next'); await esc(pg);
  const pr = await pg.evaluate(P => { const t = document.querySelector(P)._tk; return [t.toScreen(14, 44), t.toScreen(400, 130)]; }, P);
  await dragPath(pg, [pr[0], [pr[1][0], pr[0][1]], pr[1]]); ok(/circled/.test(await bubTitle(pg) || ''), `${L}: ring objects -> bubble`); await act(pg, 'col'); await swatch(pg, '#E53935'); await esc(pg);
  await magic(pg, '#43A047', await plate(2)); const cols = Object.keys((await S(pg, k)).col); ok(cols.includes('g1') && cols.includes('g2') && cols.some(c => c[0] === 'o'), `${L}: recolour plates (bubble, 🪄) and objects (ring) ${cols}`);
  await redraw(pg, k); eq(Object.keys((await S(pg, k)).col).sort(), cols.sort(), `${L}: colours survive a redraw`);
  await undo(pg); ok(Object.keys((await S(pg, k)).col).length < cols.length, `${L}: Undo`);
  await shot(pg, `B-${W}-${theme}-sharemat`);
  await reset(pg, k); s = await st(); eq([s.pile, s.plates, s.coloured], [12, [0, 0, 0, 0], 0], `${L}: Start again`);
  // group, fair and find-the-whole
  await pg.evaluate(c => window.AwsajPlayer.TOOLS.sharemat[1](c), { k, total: 24, each: 12, mode: 'group', answer: 2 }); await pg.waitForTimeout(300);
  await bub(pg, L + ' group pile', await pile(), /Pile: 24/); await act(pg, 'group'); eq((await st()).hoops, 1, `${L}: group: Make a group of 12`);
  await act(pg, 'all'); s = await st(); eq([s.hoops, s.pile, s.plates], [2, 0, [12, 12]], `${L}: group: Make all the groups`);
  await act(pg, 'group', true); ok(/empty/.test(await toast(pg, k)), `${L}: group: no more groups, with a reason`); await esc(pg);
  await pg.click(`${P} .wy-f [data-k="n"]`); ok(/24 makes 2 groups of 12/.test(await pg.textContent(`${P} .wy-note`)), `${L}: group words`);
  await shot(pg, `B-${W}-${theme}-sharemat-group`);
  await pg.evaluate(c => window.AwsajPlayer.TOOLS.sharemat[1](c), { k, total: 7, mode: 'fair', pairs: true }); await pg.waitForTimeout(300);
  eq((await st()).plates, [5, 2], `${L}: fair: 5 and 2`); ok(/Not fair yet/.test(await pg.textContent(`${P} .wy-note`)), `${L}: fair: not fair yet`);
  await drag(pg, await it(0), await plate(1)); eq((await st()).plates, [4, 3], `${L}: fair: drag one across`);
  await bub(pg, L + ' fair pile', await pile(), /fair/i); await act(pg, 'even'); await esc(pg); eq((await st()).plates, [3, 3], `${L}: fair: Even them out`);
  await pg.click(`${P} .wy-f [data-k="e"]`); ok(/Fair: 3 each, 1 left over/.test(await pg.textContent(`${P} .wy-note`)), `${L}: fair words with a remainder`);
  await shot(pg, `B-${W}-${theme}-sharemat-fair`);
  await pg.evaluate(c => window.AwsajPlayer.TOOLS.sharemat[1](c), { k, total: '?', groups: 4, mode: 'share' }); await pg.waitForTimeout(300);
  await bub(pg, L + ' bag', await pile(), /bag/i); await act(pg, 'round'); await act(pg, 'round'); await esc(pg);
  eq((await st()).plates, [2, 2, 2, 2], `${L}: find the whole: deal from the bag`); await pg.click(`${P} .wy-f [data-k="T"]`); eq((await hdr(pg, k)).T, '8', `${L}: find the whole: the total is 8`);
  await pg.evaluate(c => window.AwsajPlayer.TOOLS.sharemat[1](c), cfg); await pg.waitForTimeout(300);
  await finish(pg, k, k, cfg, L, async () => { await bub(pg, L, await pile(), /Pile/); await act(pg, 'round'); await esc(pg); });
}
const BFN = [arrowB, stickB, partmatB, shareB];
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

/* ================================================================ P. the A+ layout: the problem's tool row opens the real tool */
const PCASE = { arrowcards: 'g1-partition-numbers-to-100', countingstick: 'g1-count-in-3s', sharemat: 'k-make-equal-groups-sharing', partmat: 'k-addition-add-together' };
async function partP(b) {
  for (const [W, H, theme] of [[1366, 768, 'dark'], [1920, 1080, 'light'], [1160, 720, 'light']]) {
    const ctx = await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
    await ctx.addInitScript(t => { try { if (sessionStorage.getItem('pbInit')) return; sessionStorage.setItem('pbInit', '1'); localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTheme', JSON.stringify(t)); localStorage.setItem('awsajPlayer:toolTips', '0'); } catch (e) { } }, theme);
    const pg = await ctx.newPage(); pg.errs = [];
    pg.on('pageerror', e => pg.errs.push(String(e))); pg.on('console', m => { if (m.type() === 'error' && !/favicon|Failed to load resource/.test(m.text())) pg.errs.push(m.text()); });
    await pg.route(/workers\.dev|\/api\//, r => r.fulfill({ status: 200, headers: { 'access-control-allow-origin': '*' }, contentType: 'application/json', body: '{}' }));
    for (const k of KEYS) {
      const slug = PCASE[k], L = `P ${W} ${theme} ${k} ${slug}`;
      await pg.goto(`${BASE}/lessons/${slug}/index.html`); await pg.waitForTimeout(300);
      const i = await findSlide(pg, k);
      await pg.goto('about:blank'); await pg.goto(`${BASE}/lessons/${slug}/index.html#slide=${i + 1}`);
      await pg.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready && !document.documentElement.classList.contains('aplus-boot'), null, { timeout: 15000 }).catch(() => { });
      await pg.waitForTimeout(900);
      const sel = `.ap-tb[data-tool*='"k":"${k}"']`;
      let btn = await pg.$(sel + ':visible');
      if (!btn && await pg.$('#apAll')) { await pg.click('#apAll'); await pg.waitForTimeout(400); btn = await pg.$(sel + ':visible'); }
      ok(!!btn, `${L}: the A+ tool row names the tool`); if (!btn) continue;
      ok(!(await btn.evaluate(e => e.classList.contains('planned') || e.disabled)), `${L}: the button is a built tool (not "coming soon")`);
      await btn.click(); await pg.waitForTimeout(900);
      const r = await pg.evaluate(k => { const w = Object.values(window.AwsajAplus.W || {}).find(x => x.k === k); const root = [...document.querySelectorAll('.wyt')].find(e => e._tk && e._tk.def.key === k);
        const sv = root && root.querySelector('.wy-svg svg'), rr = sv && sv.getBoundingClientRect();
        return { w: w ? w.where : null, kit: !!root, pic: rr ? [Math.round(rr.width), Math.round(rr.height)] : null, on: !!rr && rr.left >= -1 && rr.right <= innerWidth + 1 && rr.bottom <= innerHeight + 1, hs: document.documentElement.scrollWidth > innerWidth + 1 }; }, k);
      ok(r.kit && r.pic && r.pic[0] > 150 && r.on && !r.hs, `${L}: the kit tool opens in the A+ deck (${JSON.stringify(r)})`);
      await shot(pg, `P-${W}-${theme}-${k}`);
    }
    ok(!pg.errs.length, `P ${W} ${theme}: no console errors ${pg.errs.slice(0, 3)}`);
    await ctx.close();
  }
}

(async () => {
  const b = await chromium.launch();
  if (ONLY.includes('A')) await partA(b);
  if (ONLY.includes('K')) await partK(b);
  if (ONLY.includes('B')) await partB(b);
  if (ONLY.includes('P')) await partP(b);
  await b.close();
  console.log(`tools_planned_b: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
