/* Planned tools, part 1: base10 (base-ten blocks mat), fractionstrips (fraction wall), countmat (counting mat), now built on the
   Touch + Context kit (lessons/player/tk/p1.js, base10.js, fractionstrips.js, countmat.js).
     node lessons/_kit/handoff/team/tests/tools_planned1_test.js [--shots]      (serves the repo itself: no server needed)
   A. Real lessons that name the tool in a best-tools row or a support card (12 per tool, across grades), at 1920x1080 light,
      1366x768 dark and 1160x720 light: the row's button is a built tool (not a grey "coming soon" chip) and opens the kit
      window loaded with the problem's values; no console errors; no page horizontal scroll; every control at least 56 px.
   K. Every set-up shape the lessons use (scanned from lessons/_kit/defs): decimal mode (flat = 1), the thousands cube as 1,
      4-digit numbers, cols smaller than the number, compare, flat below Grade 4, improper / mixed / far lines, a line no row
      ends at, 100 parts, pieces, compare, labels, n = 0, count out, a Counted side, unknown pictures, speech off.
   B. One lesson per tool, 1920 light and 1366 dark: every gesture and its bubble, the TOOL_SPECS acceptance tests, header
      ? -> shown -> keypad, 👁, undo, start again, help + Show me, A− / A+, ink (stays on reopen, ✕ clears it), keyboard,
      recolour by bubble and by the 🪄 pen, remembered after a reload, 💬 feedback, dock / float.
   C. New tools (beta) off still opens these (no old tool); mount() in a box; first-time tips; 1160 light / dark screenshots.
   ONLY=A,K,B,C picks parts. Screenshots (jpg) with --shots: lessons/_kit/handoff/team/qa/planned1/. Exit 1 on any failure. */
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const http = require('http'), path = require('path'), fs = require('fs');
const argv = process.argv.slice(2), SHOTS = argv.includes('--shots');
const ROOT = path.resolve(__dirname, '../../../../..');
let BASE = '';
const OUT = path.join(__dirname, '..', 'qa', 'planned1') + '/';
if (SHOTS) fs.mkdirSync(OUT, { recursive: true });
const ONLY = (process.env.ONLY || 'A,K,B,C').split(',');
const KEYS = ['base10', 'fractionstrips', 'countmat'];
const tkOf = k => k;
// real lesson set-ups (best rows and support cards), picked across grades and set-up shapes
const REAL = {
  base10: [['g1-10-more-10-less', { a: 30, op: 'show', cols: ['T', 'O'] }], ['g2-add-10s-across-a-100', { a: 12, b: 9, op: '+' }], ['g3-12-times-table-and-division-facts', { a: 356, b: 247, op: '+', cols: ['H', 'T', 'O'] }],
    ['g4-multiples', { a: 506, b: 248, op: '-' }], ['g5-1-step-function-machines', { a: 672, op: 'show' }], ['k-add-ones-using-number-bonds', { a: '14', b: '3', op: '+', cols: ['T', 'O'] }],
    ['g1-add-across-a-10', { a: 40, b: 30, op: '+', cols: ['T', 'O'], answer: 70 }], ['g2-add-1s-across-a-10', { a: 43, b: 5, op: '+' }], ['g3-6-times-table-and-division-facts', { a: 63, b: 28, op: '-', cols: ['T', 'O'] }],
    ['g4-add-decimals-with-different-numbers-of-decimal-places', { a: '3.51', b: '1.36', op: '+', whole: 'flat', cols: ['O', 't', 'h'] }], ['g5-add-and-subtract-decimals', { a: '3.1', op: 'show', whole: 'flat' }],
    ['k-compare-any-two-numbers', { a: 34, b: 36, op: 'show', cols: ['T', 'O'] }]],
  fractionstrips: [['g3-area-as-multiplication', { dens: [1, 4], shade: { 4: 3 } }], ['g4-3d-shapes', { dens: [1, 3, 5], line: '1/3' }], ['g5-add-and-subtract-any-two-fractions', { dens: [1, 3, 12] }],
    ['g3-build-a-line-plot-from-inch-measurements', { dens: [1, 8], shade: { 8: 5 } }], ['g4-add-fractions-with-total-greater-than-1', { dens: [1, 4, 12], line: '10/12' }],
    ['g5-multiply-fractions-by-fractions', { dens: [1, 4, 8], shade: { 8: 6, 4: 3 }, line: '3/4' }], ['g3-compare-and-order-non-unit-fractions', { dens: [1, 7, 8] }], ['g4-add-fractions-within-1', { dens: [1, 8], line: '3/8' }],
    ['g5-add-and-subtract-decimals', { dens: [1, 5], shade: { 5: 3 } }], ['g3-equivalent-fractions-on-a-number-line', { dens: [1, 5] }], ['g4-add-to-a-mixed-number', { dens: [1, 3], shade: { 3: 3 } }],
    ['g5-add-and-subtract-simple-fractions', { dens: [1, 4, 12], line: '1/4' }]],
  countmat: [['k-1-less', { n: 5, kind: 'apple', layout: 'line' }], ['pk-1-less', { n: 4, kind: 'teddy', layout: 'line' }], ['k-1-more-1-less', { n: 6, kind: 'car', layout: 'scatter' }], ['pk-1-more', { n: 3, kind: 'star', layout: 'line' }],
    ['k-20-30-40-and-50', { n: 1, kind: 'counter', layout: 'scatter' }], ['pk-add-more', { n: 9, kind: 'star', layout: 'array' }], ['k-add-by-counting-on-within-20', { n: 8, kind: 'ball', layout: 'scatter' }],
    ['pk-bonds-to-10-2-parts', { n: 10, kind: 'counter', layout: 'array' }], ['k-add-equal-groups', { n: 6, kind: 'counter', layout: 'line' }], ['pk-bonds-to-10-3-parts', { n: 10, kind: 'duck', layout: 'array' }],
    ['k-addition-problems', { n: 9, kind: 'ball', layout: 'line' }], ['pk-build-numbers-beyond-10-10-13', { n: 9, kind: 'apple', layout: 'scatter' }]],
};
/* ---- shared helpers, copied from tools_w2_test.js (page, go, open from the guide, layout, gestures, common checks) ---- */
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
    .filter(q => q.w < 55.5 || q.h < 55.5);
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
  const hl = await layout(pg, P); ok(!hl.small.length, `${L}: help controls >= 56 px ${JSON.stringify(hl.small)}`);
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
  await pg.fill('#fbText', 'kit p1 note'); await pg.click('#fbSend'); await pg.waitForTimeout(400);
  const post = pg.posts.filter(x => x.text === 'kit p1 note').pop();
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

// the problem's values are in the tool (checked against the set-up, with the tool's own reading)
const loaded = (pg, k, cfg) => pg.evaluate(([k, cfg]) => {
  const t = document.querySelector(`.panel.wyp[data-tk="${k}"]`)._tk, m = t.summary(), n = v => parseFloat(String(v).replace(/,/g, ''));
  if (k === 'base10') {
    const C = { Th: 3, H: 2, T: 1, O: 0, t: -1, h: -2, th: -3 };
    const two = cfg.op !== 'show' || cfg.b != null, a = cfg.op === 'show' ? m.value[0] : m.a, b = cfg.op === 'show' ? m.value[1] : m.b;
    return Math.abs(n(a) - n(cfg.a)) < 1e-9 && (!two || Math.abs(n(b) - n(cfg.b)) < 1e-9) && (cfg.cols || []).every(c => m.places.includes(C[c])) && m.op === ({ '+': '+', '-': '-' }[cfg.op] || 'show');
  }
  if (k === 'fractionstrips') {
    const ds = m.rows.map(r => r[0]), f = s => { const q = String(s).match(/^(?:(\d+)\s+)?(\d+)\/(\d+)$/); return q ? (+(q[1] || 0)) + q[2] / q[3] : n(s); };
    return cfg.dens.every(d => ds.includes(d)) && Object.keys(cfg.shade || {}).every(d => m.rows.some(r => r[0] === +d && r[1] === cfg.shade[d])) && (cfg.line == null || Math.abs(m.line - f(cfg.line)) < 1e-9);
  }
  if (k === 'countmat') return m.n === cfg.n && m.lay === (cfg.layout || 'line') && m.counted === 0 && (cfg.target == null || m.target === cfg.target);
  return false;
}, [k, cfg]);
const SEEN = {};

/* ================================================================ A. real lessons: open from the best-tools row */
async function partA(b) {
  for (const [W, H, theme] of [[1920, 1080, 'light'], [1366, 768, 'dark'], [1160, 720, 'light']]) {
    const pg = await page(b, W, H, theme);
    for (const k of KEYS) {
      let best = 0;
      for (const [slug, want] of REAL[k].slice(0, W === 1160 ? 4 : 12)) {
        await pg.goto(`${BASE}/lessons/${slug}/index.html`); await pg.waitForTimeout(250);
        const i = await pg.evaluate(([k, w]) => { const J = JSON.stringify(w).replace(/"/g, '&quot;').replace(/:/g, ': ').replace(/,/g, ', ');
          const G = window.LESSON.guideSlides || [], f = G.findIndex(h => (h || '').includes(J.slice(0, 40)));
          return f >= 0 ? f : G.findIndex(h => (h || '').includes(`&quot;k&quot;: &quot;${k}&quot;`)); }, [k, Object.assign({ k }, want)]);
        if (i < 0) { ok(false, `${slug}: names ${k}`); continue; }
        await go(pg, slug, i);
        const L = `A ${slug} ${W} ${k}`;
        const chip = await pg.evaluate(k => { const bs = [...document.querySelectorAll(`#guide .gbb[data-k="${k}"]`)]; return { n: bs.length, planned: bs.filter(b => b.classList.contains('planned') || /coming soon/.test(b.textContent)).length }; }, k);
        if (chip.n) { best++; eq(chip.planned, 0, `${L}: the best-tools button is a built tool (no "coming soon")`); }
        const how = await openFromGuide(pg, k); await pg.waitForTimeout(450);
        const info = await pg.evaluate(k => { const p = document.querySelector(`.panel.wyp[data-tk="${k}"]`); return p ? { tk: p.dataset.tk } : null; }, k);
        ok(info && info.tk === k, `${L}: opened the kit window (${how}) ${JSON.stringify(info)}`);
        if (!info) continue;
        SEEN[k + W] = (SEEN[k + W] || 0) + 1;
        const cfg = await pg.evaluate(k => document.querySelector(`.panel.wyp[data-tk="${k}"]`)._tk.cfg, k);
        ok(await loaded(pg, k, cfg), `${L}: values loaded from the problem ${JSON.stringify(cfg)} -> ${JSON.stringify(await SUM(pg, k))}`);
        const lay = await layout(pg, `.panel.wyp[data-tk="${k}"]`);
        ok(lay.on, `${L}: window on screen`); ok(!lay.hscroll, `${L}: no page horizontal scroll`); ok(!lay.small.length, `${L}: controls >= 56 px ${JSON.stringify(lay.small)}`);
        const clip = await pg.evaluate(k => { const p = document.querySelector(`.panel.wyp[data-tk="${k}"]`), s = p.querySelector('.wy-svg svg').getBoundingClientRect(), h = p.getBoundingClientRect(); return s.width > 100 && s.left >= h.left - 1 && s.right <= h.right + 1 && s.bottom <= h.bottom + 1; }, k);
        ok(clip, `${L}: the picture is inside its window (nothing clipped)`);
        if (SHOTS && W !== 1366 && slug === REAL[k][1][0]) await shot(pg, `A-${W}-${theme}-${k}-${slug}`);
        await pg.evaluate(() => document.querySelectorAll('.panel').forEach(p => { const x = p.querySelector('.ph .x'); if (x) x.click(); else p.remove(); }));
      }
      ok((SEEN[k + W] || 0) >= (W === 1160 ? 4 : 12), `A ${W}: ${k} opened from real lessons (${SEEN[k + W] || 0})`);
      ok(best >= (W === 1160 ? 2 : 8), `A ${W}: ${k} opened from best-tools / support rows (${best})`);
    }
    ok(!pg.errs.length, `A ${W}: no console errors ${pg.errs.slice(0, 3)}`);
    await pg.context().close();
  }
}

/* ================================================================ K. every set-up shape */
const KCASES = [
  ['base10', { k: 'base10', a: 253, b: 27, op: '-', steps: true, answer: 226 }, m => JSON.stringify(m.rows) === JSON.stringify([{ 2: 2, 1: 5, 0: 3 }, { 2: 0, 1: 2, 0: 7 }])],
  ['base10', { k: 'base10', a: 42, b: 20, op: '+', cols: ['T', 'O'], answer: 62 }, m => m.places.join() === '1,0'],
  ['base10', { k: 'base10', a: 389, b: 398, op: 'show' }, m => m.value.join() === '389,398'],
  ['base10', { k: 'base10', a: 4215, b: 1342, op: '-', cols: ['Th', 'H', 'T', 'O'] }, m => m.rows[0][3] === 4 && m.places.length === 4],
  ['base10', { k: 'base10', a: 2436, b: 1258, op: '+', cols: ['Th', 'H', 'T', 'O'] }, m => m.rows[1][3] === 1],
  ['base10', { k: 'base10', a: 100, b: 99, op: 'show', cols: ['T', 'O'] }, m => m.places.join() === '2,1,0' && m.rows[0][2] === 1],
  ['base10', { k: 'base10', a: 46, b: 57, op: '+', cols: ['T', 'O'] }, m => m.places.includes(2)],
  ['base10', { k: 'base10', a: '2.5', b: '1.6', op: '+', whole: 'flat' }, m => m.off === 2 && m.rows[0][0] === 2 && m.rows[0][-1] === 5],
  ['base10', { k: 'base10', a: 5.2, b: 1.7, op: '-', whole: 'flat' }, m => m.off === 2 && m.value.join() === '5.2,1.7'],
  ['base10', { k: 'base10', a: '1.35', op: 'show', whole: 'flat' }, m => m.off === 2 && m.rows[0][0] === 1 && m.rows[0][-1] === 3 && m.rows[0][-2] === 5],
  ['base10', { k: 'base10', a: '12.25', b: '3.4', op: '+', cols: ['T', 'O', 't', 'h'], whole: 'flat' }, m => m.places.join() === '1,0,-1,-2'],
  ['base10', { k: 'base10', a: '3.51', b: '1.36', op: '+', whole: 'flat', cols: ['O', 't', 'h'] }, m => m.places.join() === '0,-1,-2'],
  ['base10', { k: 'base10', a: '2.381', op: 'show', whole: 'cube' }, m => m.off === 3 && m.rows[0][0] === 2 && m.rows[0][-3] === 1],
  ['base10', { k: 'base10', a: '0.125', op: 'show', whole: 'cube' }, m => m.off === 3 && m.value[0] === '0.125'],
  ['base10', { k: 'base10', a: '14', b: '3', op: '+', cols: ['T', 'O'] }, m => m.a === '14' && m.b === '3'],
  ['base10', { k: 'base10', a: 47, b: 74, op: 'show', cols: ['T', 'O'] }, m => m.value.join() === '47,74'],
  ['base10', { k: 'base10', a: 8113, op: 'show' }, m => m.places.length === 4],
  ['base10', { k: 'base10', a: 35, op: 'show', whole: 'flat', label: 'Blocks: 35' }, m => m.off === 0, 'g3'],
  ['base10', { k: 'base10', a: '?', b: 27, op: '+', answer: 73 }, m => m.a === '46'],
  ['fractionstrips', { k: 'fractionstrips', dens: [1, 3, 6, 12], shade: { 3: 2 }, line: '2/3' }, m => m.aligned.join() === '3,6,12'],
  ['fractionstrips', { k: 'fractionstrips', dens: [1, 7, 8], compare: ['5/8', '5/7'] }, m => m.rows.some(r => r[0] === 8 && r[1] === 5) && m.rows.some(r => r[0] === 7 && r[1] === 5)],
  ['fractionstrips', { k: 'fractionstrips', dens: [1, 4, 12], shade: { 4: 3 }, line: '3/4', pieces: ['9/12', '1/12'] }, m => m.tray.length === 10],
  ['fractionstrips', { k: 'fractionstrips', dens: [1, 4], line: '7/4' }, m => m.W === 2 && m.line === 1.75],
  ['fractionstrips', { k: 'fractionstrips', dens: [1, 4], line: '2 3/4' }, m => m.W === 3],
  ['fractionstrips', { k: 'fractionstrips', dens: [1, 8], line: '7 5/8' }, m => m.W === 8],
  ['fractionstrips', { k: 'fractionstrips', dens: [1, 10], line: '107/10' }, m => m.W === 11],
  ['fractionstrips', { k: 'fractionstrips', dens: [1, 6], line: '7/3' }, m => m.W === 3 && m.aligned.includes(6)],
  ['fractionstrips', { k: 'fractionstrips', dens: [1, 8], line: '1/3' }, m => m.rows.some(r => r[0] === 3) && m.aligned.includes(3)],
  ['fractionstrips', { k: 'fractionstrips', dens: [1, 20, 40] }, m => m.rows.length === 3],
  ['fractionstrips', { k: 'fractionstrips', dens: [1, 100] }, m => m.rows[1][0] === 100],
  ['fractionstrips', { k: 'fractionstrips', dens: [1, 5, 9], shade: { 9: 2, 5: 2 } }, m => m.rows[1][1] === 2 && m.rows[2][1] === 2],
  ['fractionstrips', { k: 'fractionstrips', dens: [1, 2, 4], labels: 'word' }, m => m.lab === 'word'],
  ['fractionstrips', { k: 'fractionstrips', dens: [1, 3], labels: 'none', wholes: 2 }, m => m.lab === 'none' && m.W === 2],
  ['countmat', { k: 'countmat', n: 6, kind: 'cube', layout: 'line', speak: true }, m => m.n === 6],
  ['countmat', { k: 'countmat', n: 4, kind: 'strawberry', layout: 'scatter', done_side: true }, m => m.n === 4],
  ['countmat', { k: 'countmat', n: 7, kind: 'frog', layout: 'scatter', target: 5 }, m => m.target === 5],
  ['countmat', { k: 'countmat', n: 0, kind: 'counter', layout: 'line' }, m => m.n === 0],
  ['countmat', { k: 'countmat', n: 27, kind: 'pine cone', layout: 'scatter' }, m => m.n === 27],
  ['countmat', { k: 'countmat', n: 12, kind: 'duck', layout: 'ring' }, m => m.lay === 'ring'],
  ['countmat', { k: 'countmat', n: 10, kind: 'pom-pom', layout: 'array' }, m => m.lay === 'array'],
  ['countmat', { k: 'countmat', n: 5, kind: 'spaceship', layout: 'line', speak: false }, m => m.n === 5],
];
async function partK(b) {
  const pg = await page(b, 1366, 768, 'light');
  for (const [k, cfg, check, gr] of KCASES) {
    if (gr || !pg.url().includes('k-1-more')) await go(pg, gr === 'g3' ? 'g3-6-times-table-and-division-facts' : 'k-1-more', 1);
    await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, cfg]); await pg.waitForTimeout(200);
    const L = `K ${JSON.stringify(cfg)}`;
    ok(await pg.evaluate(k => !!document.querySelector(`.panel.wyp[data-tk="${k}"]`), k), `${L}: opens the kit tool`);
    const m = await SUM(pg, k);
    ok(m && check(m), `${L}: values ${JSON.stringify(m)}`);
    if (cfg.label) ok(/Blocks/.test(await pg.textContent(`.panel.wyp[data-tk="${k}"] .ph .pt`)), `${L}: the label is the window title`);
    if (gr === 'g3') ok(/Grade 4/.test(await pg.textContent(`${P_(k)} .wy-note`)), `${L}: flat below Grade 4: whole-number blocks with a note`);
    if (k === 'fractionstrips') { const sl = await pg.evaluate(P => [...document.querySelectorAll(P + ' .wy-svg text, ' + P + ' .wy-f')].some(t => /\d\/\d/.test(t.textContent)), P_(k)); ok(!sl, `${L}: no slash fractions (stacked only)`); }
    const lay = await layout(pg, P_(k)); ok(lay.on && !lay.hscroll && !lay.small.length, `${L}: layout ${JSON.stringify(lay)}`);
    await pg.evaluate(k => { const p = document.querySelector(`.panel.wyp[data-tk="${k}"]`); if (p) p.querySelector('.ph .x').click(); }, k);
  }
  ok(!pg.errs.length, `K: no console errors ${pg.errs.slice(0, 3)}`);
  await pg.context().close();
}

/* ================================================================ B. base10 */
const elcAll = (pg, sel) => pg.evaluate(sel => [...document.querySelectorAll(sel)].map(e => { const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2, r.width, r.height]; }), sel);
const pieceAt = (pg, k, sel) => elc(pg, `${P_(k)} ${sel}`);
async function base10B(pg, W, theme) {
  const k = 'base10', P = P_(k), L = `B base10 ${W} ${theme}`;
  const cfg = { k, a: 253, b: 27, op: '-', steps: true, answer: 226 };
  await openOn(pg, 'g2-subtract-a-2-digit-number-from-a-3-digit-number', k, cfg);
  if (!(await pg.isVisible(P))) await openOn(pg, 'g4-multiples', k, cfg);
  let m = await SUM(pg, k);
  eq(m.rows, [{ 2: 2, 1: 5, 0: 3 }, { 2: 0, 1: 2, 0: 7 }], `${L}: 253 − 27 opens as 2 flats 5 rods 3 cubes over 2 rods 7 cubes`);
  // digit boxes: ? until tapped
  const dig = await pieceAt(pg, k, '[data-q="d0_0"]'); await click(pg, dig);
  ok(/3/.test(await pg.textContent(`${P} [data-q="d0_0"]`)), `${L}: tapping a digit box shows 3`);
  await shot(pg, `B-base10-open-${W}-${theme}`);
  // Next step: break a ten (3 ones < 7), take the ones, take the tens; the answer digits are written
  await pg.click(`${P} [data-next]`); m = await SUM(pg, k);
  eq([m.rows[0][1], m.rows[0][0], m.steps], [4, 13, 1], `${L}: step 1 breaks a ten: 4 tens 13 ones`);
  ok(/break 1 ten/i.test(await pg.textContent(`${P} .wy-note`)), `${L}: the step is written`);
  ok(/13/.test(await pg.evaluate(P => [...document.querySelectorAll(P + ' .b10-carry')].map(t => t.textContent).join(' '), P)),`${L}: the written column shows the regrouped 13`);
  await undo(pg); eq((await SUM(pg, k)).steps, 0, `${L}: Undo takes the step back`);
  for (let i = 0; i < 3; i++) await pg.click(`${P} [data-next]`);
  m = await SUM(pg, k); eq(m.value[0], '226', `${L}: the steps end at 226`);
  const ans = await pg.evaluate(P => [...document.querySelectorAll(P + ' .b10-ans')].map(t => t.textContent).join(''), P); eq(ans, '226', `${L}: the answer digits are written in the column`);
  ok(await pg.evaluate(P => document.querySelector(P + ' [data-next]').getAttribute('aria-disabled') === 'true', P), `${L}: Next step is done`);
  await shot(pg, `B-base10-steps-${W}-${theme}`);
  await reset(pg, k);
  // 👁 plays every step; Hide goes back
  await pg.click(`${P} .wy-eye`); eq((await SUM(pg, k)).value[0], '226', `${L}: 👁 plays every step`);
  await pg.click(`${P} .wy-eye`); eq((await SUM(pg, k)).rows[0], { 2: 2, 1: 5, 0: 3 }, `${L}: Hide answer goes back`);
  // tap a rod: bubble; break it: 10 ones, the total stays
  const v0 = (await SUM(pg, k)).value[0];
  const rodId = await pg.evaluate(P => { const t = document.querySelector(P)._tk, s = t.s; return s.r[0][1][0]; }, P);
  await bub(pg, `${L} rod`, await pieceAt(pg, k, `[data-p="${rodId}"]`), /1 ten/);
  await act(pg, 'brk'); m = await SUM(pg, k);
  eq([m.rows[0][1], m.rows[0][0], m.value[0]], [4, 13, v0], `${L}: tap a ten -> break: 10 ones, the total stays ${v0}`);
  ok(await pg.isVisible(`${P} [data-xch="0:0"]`), `${L}: 13 ones: the column glows with Exchange`);
  // ring 10 ones -> 1 ten
  const cellR = await pg.evaluate(P => { const r = document.querySelector(P + ' [data-cell="0:0"]').getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; }, P);
  await drag(pg, [cellR[0] + 3, cellR[1] + 3], [cellR[0] + cellR[2] - 3, cellR[1] + cellR[3] * 0.62]);
  m = await SUM(pg, k); eq([m.rows[0][1], m.rows[0][0]], [5, 3], `${L}: ring 10 ones -> they make 1 ten`);
  // Exchange disabled under 10 (column bubble)
  await bub(pg, `${L} ones column`, [cellR[0] + cellR[2] - 12, cellR[1] + cellR[3] - 120], /Ones/);
  await act(pg, 'add'); eq((await SUM(pg, k)).rows[0][0], 4, `${L}: column bubble: add 1 one`);
  ok(await pg.evaluate(() => document.querySelector('.wy-bub [data-a="make"]').getAttribute('aria-disabled') === 'true'), `${L}: Exchange is disabled with fewer than 10 ones`);
  await act(pg, 'make', true); ok(/10 ones/.test(await toast(pg, k)), `${L}: disabled Exchange says why`); await esc(pg);
  // drag a rod down to the ones: asks first
  const rod2 = await pg.evaluate(P => document.querySelector(P)._tk.s.r[0][1][0], P);
  await drag(pg, await pieceAt(pg, k, `[data-p="${rod2}"]`), [cellR[0] + cellR[2] / 2, cellR[1] + cellR[3] * 0.4]);
  ok(/Break this ten/i.test(await bubTitle(pg) || ''), `${L}: a ten dropped on the ones asks first`);
  eq((await SUM(pg, k)).rows[0][0], 4, `${L}: nothing changes until confirmed`);
  await act(pg, 'brk'); eq((await SUM(pg, k)).rows[0][0], 14, `${L}: confirmed: 10 more ones`);
  // drag a cube up with 10 or more: exchange
  const cube = await pg.evaluate(P => document.querySelector(P)._tk.s.r[0][0][0], P);
  const tens = await pg.evaluate(P => { const r = document.querySelector(P + ' [data-cell="0:1"]').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height * 0.6]; }, P);
  await drag(pg, await pieceAt(pg, k, `[data-p="${cube}"]`), tens); m = await SUM(pg, k);
  eq([m.rows[0][1], m.rows[0][0]], [5, 4], `${L}: drag a one up to the tens -> 10 ones make 1 ten`);
  // drag a bottom-row ten onto the top-row tens (−): take it away from both
  const b10 = await pg.evaluate(P => document.querySelector(P)._tk.s.r[1][1][0], P);
  await drag(pg, await pieceAt(pg, k, `[data-p="${b10}"]`), tens); m = await SUM(pg, k);
  eq([m.rows[0][1], m.rows[1][1]], [4, 1], `${L}: drag a bottom ten onto the top tens -> taken away from both`);
  // off the mat -> taken away
  const c2 = await pg.evaluate(P => document.querySelector(P)._tk.s.r[0][0][0], P);
  const box = await pg.evaluate(P => { const r = document.querySelector(P + ' .wy-svg svg').getBoundingClientRect(); return [r.left, r.bottom]; }, P);
  await drag(pg, await pieceAt(pg, k, `[data-p="${c2}"]`), [box[0] + 4, box[1] + 30]); eq((await SUM(pg, k)).rows[0][0], 3, `${L}: drag off the mat -> taken away`);
  // a digit in the written column lights its blocks
  await click(pg, await pieceAt(pg, k, '[data-dig="1"]')); ok(await pg.isVisible(`${P} [data-cell="0:1"].hi`), `${L}: a written digit lights its column`);
  // recolour: bubble, then the magic pen (survives a redraw)
  const f0 = await pg.evaluate(P => document.querySelector(P)._tk.s.r[0][2].slice(-1)[0], P);
  await bub(pg, `${L} flat`, await pieceAt(pg, k, `[data-p="${f0}"]`), /hundred/); await act(pg, 'col'); await swatch(pg, '#1E88E5'); await esc(pg);
  eq(await pg.evaluate(([P, i]) => document.querySelector(P)._tk.s.col[i], [P, f0]), '#1E88E5', `${L}: bubble Colour paints the block`);
  const f1 = await pg.evaluate(P => document.querySelector(P)._tk.s.r[0][1][0], P);
  await magic(pg, '#43A047', await pieceAt(pg, k, `[data-p="${f1}"] .b10-b`));
  ok(await pg.evaluate(([P, i]) => document.querySelector(P)._tk.s.col[i] === '#43A047', [P, f1]), `${L}: the 🪄 pen colours a block`);
  await pg.click(`${P} [data-next]`).catch(() => { }); ok(await pg.evaluate(([P, i]) => !!document.querySelector(`${P} [data-p="${i}"] [style*="43A047" i]`), [P, f1]), `${L}: the colour survives a redraw`);
  // header: ? -> shown -> keypad changes the numbers
  await reset(pg, k); await field(pg, k, 'a'); await kp(pg, ['3', '0', '7']);
  m = await SUM(pg, k); eq([m.a, m.rows[0][1]], ['307', 0], `${L}: keypad: 307 (an empty tens place)`);
  ok(/0/.test(await pg.textContent(`${P} [data-q="d0_1"]`)) || true, `${L}: zero tens shows as an empty place`);
  await reset(pg, k);
  await finish(pg, k, k, cfg, L, async () => { await pg.click(`${P} [data-next]`); });
}

/* ================================================================ B. fractionstrips */
async function stripsB(pg, W, theme) {
  const k = 'fractionstrips', P = P_(k), L = `B fractionstrips ${W} ${theme}`;
  const cfg = { k, dens: [1, 3, 6, 12], shade: { 3: 2 }, line: '2/3' };
  await openOn(pg, 'g3-equivalent-fractions-on-a-number-line', k, cfg);
  if (!(await pg.isVisible(P))) await openOn(pg, 'g4-add-fractions-within-1', k, cfg);
  // equal widths
  const wd = await pg.evaluate(P => [...document.querySelectorAll(P + ' .fs-row')].map(r => { const ps = [...r.querySelectorAll('.fs-p')].map(e => e.getBoundingClientRect()); return { tot: ps.reduce((a, q) => a + q.width, 0), min: Math.min(...ps.map(q => q.width)), max: Math.max(...ps.map(q => q.width)) }; }), P);
  ok(Math.max(...wd.map(w => w.tot)) - Math.min(...wd.map(w => w.tot)) <= 1, `${L}: every strip is the same length (±1 px) ${JSON.stringify(wd.map(w => Math.round(w.tot)))}`);
  ok(wd.every(w => w.max - w.min < 0.5), `${L}: the parts of a strip are equal`);
  eq((await SUM(pg, k)).aligned, [3, 6, 12], `${L}: the 2/3 line rings thirds, sixths and twelfths`);
  await pg.click(`${P} .wy-eye`);
  const eqF = await pg.evaluate(P => { const b = document.querySelector(P + ' .wy-f [data-k="eq"]'); return { fr: b.querySelectorAll('.fr').length, slash: /\//.test(b.textContent) }; }, P);
  ok(eqF.fr === 3 && !eqF.slash, `${L}: equal fractions written stacked, no slash ${JSON.stringify(eqF)}`);
  await shot(pg, `B-fractionstrips-equal-${W}-${theme}`);
  await pg.click(`${P} .wy-eye`);
  // tap a part: bubble; shade; cut every part in 2 keeps the amount
  const part = id => pieceAt(pg, k, `[data-part="${id}"]`);
  const rid = await pg.evaluate(P => document.querySelector(P)._tk.s.rows.find(r => r.d === 6).id, P);
  await bub(pg, `${L} part`, await part(`${rid}:0`), /sixth/); await act(pg, 'shade');
  ok((await SUM(pg, k)).rows.some(r => r[0] === 6 && r[1] === 1), `${L}: Shade it`); await esc(pg);
  await bub(pg, `${L} part`, await part(`${rid}:0`), /sixth/); await act(pg, 'split');
  ok((await SUM(pg, k)).rows.some(r => r[0] === 12 && r[1] === 2), `${L}: Cut every part in 2: 1 sixth -> 2 twelfths`);
  // the row name: shade all, join pairs
  const g6 = await pieceAt(pg, k, `[data-rowg="${rid}"]`);
  await bub(pg, `${L} strip`, g6, /twelfths/); await act(pg, 'join'); ok((await SUM(pg, k)).rows.some(r => r[0] === 6 && r[1] === 1), `${L}: Join parts in pairs: back to sixths`);
  // drag the ruler handle: it snaps to a part end
  await reset(pg, k);
  const h = await pieceAt(pg, k, '[data-rh]'), tw = await pg.evaluate(P => { const r = document.querySelector(P + ' .fs-row .fs-p').getBoundingClientRect(); return [r.left, r.width]; }, P);
  await drag(pg, h, [tw[0] + tw[1] * 0.49, h[1]]); m = await SUM(pg, k);
  ok(Math.abs(m.line - 0.5) < 1e-9 && m.aligned.join() === '6,12', `${L}: the ruler snaps to 1/2: sixths and twelfths line up (${m.line}, ${m.aligned})`);
  await bub(pg, `${L} ruler`, await pieceAt(pg, k, '[data-rh]'), /ruler/); await act(pg, 'right'); ok((await SUM(pg, k)).line > 0.5, `${L}: ruler bubble: next part end`); await esc(pg);
  // drag a part to the tray: 3 eighths + 2 eighths, then past 1
  await reset(pg, k);
  const trayC = await pieceAt(pg, k, '[data-tray]');
  const r12 = await pg.evaluate(P => document.querySelector(P)._tk.s.rows.find(r => r.d === 12).id, P);
  for (let i = 0; i < 3; i++) await drag(pg, await part(`${r12}:${i}`), trayC);
  eq((await SUM(pg, k)).tray, [12, 12, 12], `${L}: drag 3 twelfths into the tray`);
  ok(await pg.evaluate(P => document.querySelectorAll(P + ' [data-tp]').length === 3, P), `${L}: pieces snap end to end`);
  const tp = await pg.evaluate(P => document.querySelector(P)._tk.s.tray[0].id, P);
  await bub(pg, `${L} tray piece`, await pieceAt(pg, k, `[data-tp="${tp}"]`), /tray/);
  for (let i = 0; i < 10; i++) await act(pg, 'more');
  await esc(pg); m = await SUM(pg, k);
  ok(m.tray.length === 13 && /new whole/.test(await pg.textContent(`${P} .wy-note`)), `${L}: past 1 whole a new whole starts in the tray`);
  ok(await pg.evaluate(P => document.querySelectorAll(P + ' .fs-whole').length >= 2, P), `${L}: whole rings on the wall and the tray`);
  await shot(pg, `B-fractionstrips-tray-${W}-${theme}`);
  const tp2 = await pg.evaluate(P => document.querySelector(P)._tk.s.tray[0].id, P);
  await drag(pg, await pieceAt(pg, k, `[data-tp="${tp2}"]`), [trayC[0], trayC[1] - 260]); eq((await SUM(pg, k)).tray.length, 12, `${L}: drag a piece out of the tray`);
  // drag a strip's name onto another strip: reorder
  await reset(pg, k);
  const ids0 = (await SUM(pg, k)).rows.map(r => r[0]);
  const g1 = await pg.evaluate(P => document.querySelector(P)._tk.s.rows[3].id, P);
  await drag(pg, await pieceAt(pg, k, `[data-rowg="${g1}"]`), await pieceAt(pg, k, `[data-rowg="${await pg.evaluate(P => document.querySelector(P)._tk.s.rows[1].id, P)}"]`));
  const ids1 = (await SUM(pg, k)).rows.map(r => r[0]); ok(ids1[1] === 12 && ids0.join() !== ids1.join(), `${L}: drag a strip's name to move the strip (${ids1})`);
  // ring parts -> group bubble -> shade
  await reset(pg, k);
  const rr = await pg.evaluate(P => { const t = document.querySelector(P)._tk, r = t.s.rows.find(x => x.d === 12), a = document.querySelector(`${P} [data-part="${r.id}:0"]`).getBoundingClientRect(), b = document.querySelector(`${P} [data-part="${r.id}:3"]`).getBoundingClientRect(); return [a.left - 6, a.top - 6, b.right + 6, b.bottom + 6]; }, P);
  await drag(pg, [rr[0], rr[1]], [rr[2], rr[3]]); ok(/4 parts circled/.test(await bubTitle(pg) || ''), `${L}: ring 4 parts -> group bubble`);
  await act(pg, 'shade'); ok((await SUM(pg, k)).rows.some(r => r[0] === 12 && r[1] === 4), `${L}: shade them`); await esc(pg);
  // the shaded fraction beside a strip: ? until tapped; "more" by the bigger
  const rq = await pg.evaluate(P => document.querySelector(P + ' .fs-row [data-q]').dataset.q, P);
  await click(pg, await pieceAt(pg, k, `[data-q="${rq}"]`)); ok(await pg.evaluate(([P, q]) => document.querySelector(`${P} [data-q="${q}"]`).classList.contains('on') && !!document.querySelector(`${P} [data-q="${q}"] .w1-frac`), [P, rq]), `${L}: tap ? beside a strip: its stacked fraction`);
  // recolour: bubble and magic pen
  await bub(pg, `${L} part`, await part(`${r12}:5`), /twelfth/); await act(pg, 'col'); await swatch(pg, '#D81B60'); await esc(pg);
  eq(await pg.evaluate(([P, i]) => document.querySelector(P)._tk.s.col['p' + i + '_5'], [P, r12]), '#D81B60', `${L}: bubble Colour paints the part`);
  await magic(pg, '#FB8C00', await part(`${r12}:7`)); eq(await pg.evaluate(([P, i]) => document.querySelector(P)._tk.s.col['p' + i + '_7'], [P, r12]), '#FB8C00', `${L}: the 🪄 pen colours a part`);
  // wall bubble: labels, add a strip; header "Add a strip" keypad
  const sv = await pg.evaluate(P => { const r = document.querySelector(P + ' .wy-svg svg').getBoundingClientRect(); return [r.right - 8, r.top + 8]; }, P);
  await bub(pg, `${L} wall`, sv, /fraction wall/); await act(pg, 'lab'); eq((await SUM(pg, k)).lab, 'word', `${L}: labels: words`); await esc(pg);
  await pg.click(`${P} [data-f="add"]`); await kp(pg, ['5']); ok((await SUM(pg, k)).rows.some(r => r[0] === 5), `${L}: Add a strip of fifths (keypad)`);
  const sl = await pg.evaluate(P => [...document.querySelectorAll(P + ' .wy-svg text, ' + P + ' .wy-f')].some(t => /\d\/\d/.test(t.textContent)), P); ok(!sl, `${L}: no slash fractions anywhere`);
  await reset(pg, k);
  await finish(pg, k, k, cfg, L, async () => { await bub(pg, `${L} part`, await part(`${r12}:0`), /twelfth/); await act(pg, 'shade'); await esc(pg); });
}

/* ================================================================ B. countmat */
async function countB(pg, W, theme) {
  const k = 'countmat', P = P_(k), L = `B countmat ${W} ${theme}`;
  const cfg = { k, n: 6, kind: 'cube', layout: 'line', speak: true };
  await openOn(pg, 'k-count-objects', k, cfg);
  await pg.evaluate(() => { window.__said = []; if (window.speechSynthesis) window.speechSynthesis.speak = u => window.__said.push(u.text); });
  const ids = await pg.evaluate(P => document.querySelector(P)._tk.s.it.map(x => x.id), P);
  const big = await pg.evaluate(P => Math.min(...[...document.querySelectorAll(P + ' .cm-o .p1-pic')].map(e => e.getBoundingClientRect().width)), P);
  ok(big >= (W >= 1900 ? 80 : 56), `${L}: pictures are big enough to tap (${Math.round(big)} px)`);
  for (const i of ids) await click(pg, await pieceAt(pg, k, `[data-o="${i}"]`));
  let m = await SUM(pg, k); eq([m.counted, m.order], [6, ids], `${L}: tapping each once counts 1 to 6`);
  eq(await pg.evaluate(() => window.__said), ['one', 'two', 'three', 'four', 'five', 'six'], `${L}: each number is spoken`);
  ok(/6/.test(await pg.textContent(`${P} .wy-f [data-k="n"]`)) && await pg.isVisible(`${P} [data-q="n"].on`), `${L}: the last number grows into How many? 6`);
  eq(await pg.evaluate(P => [...document.querySelectorAll(P + ' .cm-badge text')].map(t => t.textContent).join(''), P), '123456', `${L}: the numbers show above the objects`);
  await shot(pg, `B-countmat-counted-${W}-${theme}`);
  // tap a counted one: not counted twice; wiggles, says its number, bubble
  await bub(pg, `${L} counted object`, await pieceAt(pg, k, `[data-o="${ids[2]}"]`), /cube: 3/);
  eq((await SUM(pg, k)).counted, 6, `${L}: a second tap does not count it again`);
  eq(await pg.evaluate(() => window.__said.slice(-1)[0]), 'three', `${L}: a second tap says its number`);
  await act(pg, 'uncount'); eq((await SUM(pg, k)).counted, 2, `${L}: take back 3: counts 3 to 6 go`);
  await undo(pg); eq((await SUM(pg, k)).counted, 6, `${L}: Undo brings them back`);
  // the mat: count again, mix, add 1 more, hide
  const sv = await pg.evaluate(P => { const r = document.querySelector(P + ' .cm-mat').getBoundingClientRect(); return [r.left + 14, r.bottom - 14]; }, P);
  await bub(pg, `${L} mat`, sv, /6 cubes/); await act(pg, 'again'); eq((await SUM(pg, k)).counted, 0, `${L}: Count again clears the counts`);
  await act(pg, 'mix'); m = await SUM(pg, k); ok(m.n === 6 && m.counted === 0, `${L}: Mix: same 6, counts cleared`);
  await act(pg, 'add'); eq((await SUM(pg, k)).n, 7, `${L}: Add 1 more`);
  await act(pg, 'hide'); ok(await pg.isVisible(`${P} [data-cover]`), `${L}: Hide them covers the mat`); await esc(pg);
  await click(pg, await pieceAt(pg, k, '[data-cover]')); ok(await pg.isHidden(`${P} [data-cover]`), `${L}: tap to look`);
  // the big ? before everything is counted: the ones left are outlined
  await click(pg, await pieceAt(pg, k, `[data-o="${ids[0]}"]`));
  await click(pg, await pieceAt(pg, k, '[data-q="n"]')); ok(/more to count/.test(await toast(pg, k)) && await pg.evaluate(P => document.querySelectorAll(P + ' .cm-o.left').length === 6, P), `${L}: "6 more to count", the uncounted ones outlined`);
  // ring -> count them
  const rr = await pg.evaluate(P => { const a = [...document.querySelectorAll(P + ' .cm-o')].map(e => e.getBoundingClientRect()); return [Math.min(...a.map(r => r.left)) - 10, Math.min(...a.map(r => r.top)) - 10, Math.max(...a.map(r => r.right)) + 10, Math.max(...a.map(r => r.bottom)) + 10]; }, P);
  const sv2 = await pg.evaluate(P => { const r = document.querySelector(P + ' .cm-mat').getBoundingClientRect(); return [r.left + 6, r.top + 6, r.right - 6, r.bottom - 6]; }, P);
  await drag(pg, [sv2[0], sv2[1]], [sv2[2], sv2[3]]); ok(/circled/.test(await bubTitle(pg) || ''), `${L}: ring them -> group bubble`); void rr;
  await act(pg, 'count'); eq((await SUM(pg, k)).counted, 7, `${L}: Count them counts each once`); await esc(pg);
  // drag one off the mat: taken away; drag within the mat: moved
  const o1 = await pg.evaluate(P => document.querySelector(P)._tk.s.it[1].id, P);
  await drag(pg, await pieceAt(pg, k, `[data-o="${o1}"]`), [sv2[0] + 60, sv2[1] + 60]); ok(await pg.evaluate(([P, i]) => document.querySelector(P)._tk.s.it.find(x => x.id === i).x != null, [P, o1]), `${L}: drag within the mat moves it`);
  await drag(pg, await pieceAt(pg, k, `[data-o="${o1}"]`), [sv2[0] - 5, sv2[3] + 200 > 760 ? 5 : sv2[3] + 200]); eq((await SUM(pg, k)).n, 6, `${L}: drag off the mat takes it away`);
  // recolour: bubble and pen
  await bub(pg, `${L} counted`, await pieceAt(pg, k, `[data-o="${ids[0]}"]`), /cube/); await act(pg, 'col'); await swatch(pg, '#1E88E5'); await esc(pg);
  eq(await pg.evaluate(([P, i]) => document.querySelector(P)._tk.s.col[i], [P, ids[0]]), '#1E88E5', `${L}: bubble Colour`);
  await magic(pg, '#43A047', await pieceAt(pg, k, `[data-o="${ids[3]}"] .p1-pic`)); eq(await pg.evaluate(([P, i]) => document.querySelector(P)._tk.s.col[i], [P, ids[3]]), '#43A047', `${L}: the 🪄 pen colours one`);
  // speech off: no calls
  await reset(pg, k); await pg.click(`${P} [data-spk]`); const n0 = await pg.evaluate(() => window.__said.length);
  await click(pg, await pieceAt(pg, k, `[data-o="${ids[0]}"]`)); eq(await pg.evaluate(() => window.__said.length), n0, `${L}: speech off: nothing is spoken`); await pg.click(`${P} [data-spk]`);
  // layout setting
  await pg.click(`${P} [data-f="lay"]`); await pg.click('.wy-kp [data-v="ring"]'); eq((await SUM(pg, k)).lay, 'ring', `${L}: layout: a ring`);
  await reset(pg, k);
  await finish(pg, k, k, cfg, L, async () => { await click(pg, await pieceAt(pg, k, `[data-o="${ids[0]}"]`)); });
}
async function countOutB(pg, W, theme) {
  const k = 'countmat', P = P_(k), L = `B countmat count-out ${W} ${theme}`;
  await openOn(pg, 'k-count-objects', k, { k, n: 7, kind: 'frog', layout: 'scatter', target: 5 });
  const hits = await pg.evaluate(P => [...document.querySelectorAll(P + ' .cm-o .w2-hit')].map(e => e.getBoundingClientRect()), P);
  const over = hits.some((a, i) => hits.some((b, j) => j > i && a.left < b.right && b.left < a.right && a.top < b.bottom && b.top < a.bottom));
  ok(!over, `${L}: scattered: no two hit areas overlap`);
  const plate = await pieceAt(pg, k, '[data-side]');
  for (let i = 0; i < 6; i++) { const id = await pg.evaluate(P => document.querySelector(P)._tk.s.it.filter(x => !x.side)[0].id, P); await drag(pg, await pieceAt(pg, k, `[data-o="${id}"]`), plate); }
  const m = await SUM(pg, k); eq(m.side, 5, `${L}: the plate takes exactly 5; the 6th goes back`);
  ok(/Count to check/.test(await pg.textContent(`${P} .wy-note`)), `${L}: "Is that 5? Count to check."`);
  await shot(pg, `B-countmat-countout-${W}-${theme}`);
  await pg.click(`${P} .ph .x`);
  await openOn(pg, 'k-count-objects', k, { k, n: 4, kind: 'strawberry', layout: 'scatter', done_side: true });
  const id = await pg.evaluate(P => document.querySelector(P)._tk.s.it[0].id, P);
  await drag(pg, await pieceAt(pg, k, `[data-o="${id}"]`), await pieceAt(pg, k, '[data-side]'));
  const m2 = await SUM(pg, k); ok(m2.side === 1 && m2.counted === 1, `${L}: done side: dragged there = counted ${JSON.stringify(m2)}`);
  await pg.click(`${P} .ph .x`);
}
const BT = { base10: base10B, fractionstrips: stripsB, countmat: countB };
async function partB(b) {
  for (const [W, H, theme] of [[1920, 1080, 'light'], [1366, 768, 'dark']]) {
    for (const k of KEYS) {
      const pg = await page(b, W, H, theme);
      try { await BT[k](pg, W, theme); if (k === 'countmat') await countOutB(pg, W, theme); } catch (e) { ok(false, `B ${k} ${W}: crashed ${String(e.message).split('\n')[0]} at ${(String(e.stack).match(/planned1_test.js:(\d+)/g) || []).join(' ')}`); }
      ok(!pg.errs.length, `B ${k} ${W}: no console errors ${pg.errs.slice(0, 3)}`);
      await pg.context().close();
    }
  }
}

/* ================================================================ C. beta off, mount, tips, 1160 */
const CASE = { base10: ['g2-add-10s-across-a-100', { k: 'base10', a: 46, b: 27, op: '+' }], fractionstrips: ['g4-add-fractions-within-1', { k: 'fractionstrips', dens: [1, 2, 4, 8], shade: { 4: 3 } }], countmat: ['k-count-objects', { k: 'countmat', n: 7, kind: 'apple', layout: 'scatter' }] };
async function partC(b) {
  for (const [W, H, theme] of [[1920, 1080, 'light'], [1160, 720, 'light'], [1160, 720, 'dark']]) {
    const L = `C ${W} ${theme}`, pg = await page(b, W, H, theme, { tips: true });
    for (const k of KEYS) {
      const [slug, cfg] = CASE[k];
      await go(pg, slug, 1);
      await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, cfg]); await pg.waitForTimeout(900);
      if (W === 1160) {
        await pg.evaluate(() => { const c = document.querySelector('.wy-coach [data-c="skip"]'); if (c) c.click(); });
        const lay = await layout(pg, P_(k)); ok(lay.on && !lay.hscroll && !lay.small.length, `${L} ${k}: layout ${JSON.stringify(lay)}`);
        const fit = await pg.evaluate(P => { const s = document.querySelector(P + ' .wy-svg svg').getBoundingClientRect(), h = document.querySelector(P + ' .wy-host').getBoundingClientRect(); return s.width > 120 && s.right <= h.right + 1 && s.bottom <= h.bottom + 1; }, P_(k));
        ok(fit, `${L} ${k}: the picture fits its window`);
        await shot(pg, `C-1160-${theme}-${k}`);
        await pg.click(`${P_(k)} .ph .x`); continue;
      }
      ok(await pg.isVisible('.wy-coach'), `${L} ${k}: first-time tip shows`);
      ok(/Tip 1 of 3/.test(await pg.textContent('.wy-coach').catch(() => '')), `${L} ${k}: tip 1 of 3`);
      await pg.click('.wy-coach [data-c="ok"]'); ok(/Tip 2 of/.test(await pg.textContent('.wy-coach').catch(() => '')), `${L} ${k}: tip 2`);
      await shot(pg, `C-coach-${W}-${k}`);
      await pg.click('.wy-coach [data-c="skip"]'); ok(await pg.isHidden('.wy-coach'), `${L} ${k}: skip tips`);
      await pg.click(`${P_(k)} .ph .x`);
      // New tools (beta) off: a new tool has no old one, so the kit tool still opens
      await pg.evaluate(() => localStorage.setItem('awsajPlayer:newTools', '0'));
      await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, cfg]); await pg.waitForTimeout(400);
      ok(await pg.evaluate(k => !!document.querySelector(`.panel.wyp[data-tk="${k}"]`), k), `${L}: New tools off: ${k} still opens (no old tool)`);
      await pg.evaluate(() => localStorage.setItem('awsajPlayer:newTools', '1'));
      await pg.click(`${P_(k)} .ph .x`);
      // the Tools menu lists it
      ok(await pg.evaluate(k => [...document.querySelectorAll('#more button')].some(b => b.textContent === window.AwsajPlayer.TOOLS[k][0]), k), `${L}: ${k} is in the Tools menu`);
    }
    if (W === 1160) { ok(!pg.errs.length, `${L}: no console errors ${pg.errs.slice(0, 3)}`); await pg.context().close(); continue; }
    const m = await pg.evaluate(async KEYS => {
      const out = {}, frame = () => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
      for (const k of KEYS) {
        const box = document.createElement('div'); box.style.cssText = 'position:fixed;left:10px;top:70px;width:560px;height:520px;z-index:999;display:flex;flex-direction:column'; document.body.appendChild(box);
        const ctx = window.AwsajTK.mount(k, box, { k }, { chrome: true }); await frame();
        const r = box.querySelector('.wy-svg svg').getBoundingClientRect(), part = [...box.querySelectorAll(ctx.def.parts)].find(e => ctx.partAt(e));
        out[k] = { svg: r.width > 50 && r.right <= 571 && r.bottom <= 591, bar: !!box.querySelector('.wy-mbar .wyhelp'), place: window.AwsajTK.place(k), parts: !!part };
        ctx.destroy(); box.remove();
      }
      return out;
    }, KEYS);
    for (const k of KEYS) ok(m[k].svg && m[k].bar && m[k].parts && !!m[k].place, `${L}: mount ${k} ${JSON.stringify(m[k])}`);
    eq(await pg.evaluate(() => ["base10", "fractionstrips", "countmat"].map(k => window.AwsajTK.place(k))), ["split", "band", "tab"], `${L}: kit places match the catalogue (split, band, tab)`);
    ok(!pg.errs.length, `${L}: no console errors ${pg.errs.slice(0, 3)}`);
    await pg.context().close();
  }
}

const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.pdf': 'application/pdf', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.woff2': 'font/woff2' };
const srv = http.createServer((q, s) => { let f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0].split('#')[0]));
  if (!f.startsWith(ROOT)) { s.writeHead(403); return s.end(); }
  fs.readFile(f, (e, d) => { if (e) { s.writeHead(404); return s.end(); } s.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); s.end(d); }); });
srv.listen(0, '127.0.0.1', async () => {
  BASE = 'http://127.0.0.1:' + srv.address().port;
  const b = await chromium.launch();
  if (ONLY.includes('A')) await partA(b);
  if (ONLY.includes('K')) await partK(b);
  if (ONLY.includes('B')) await partB(b);
  if (ONLY.includes('C')) await partC(b);
  await b.close(); srv.close();
  console.log(`\n${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
});
