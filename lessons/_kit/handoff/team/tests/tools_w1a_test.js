/* Wave 1 (part A) tool kit checks: pvchart (+ pv100 / pv10 / pv1), tenframe, fractionbar, partwhole (+ factfamily),
   barmodel (+ bar), column on the Touch + Context kit (lessons/player/tk). Same pattern as tools_w0_test.js.
     node lessons/_kit/handoff/team/tests/tools_w1a_test.js PORT [--shots]     (serve the repo root: python3 -m http.server PORT)
   A. 3-4 real lessons per tool (PK-G5; best, support or Tools rows) at 1920x1080 light and 1366x768 dark: the guide opens the
      kit window with the problem's values; no console errors; no page horizontal scroll; the problem keeps its place and size;
      the picked problem is not covered when there is room; every control is at least 44 px; the window is on screen.
   B. One lesson per tool, both sizes, light and dark: every gesture and its bubble action, hints, why-disabled toasts, header
      ? -> shown -> keypad / digit picker / choice, 👁 show / hide, undo, start again, recolour by bubble and by 🪄 (survives a
      redraw), help + Show me, A− / A+, ink (kept on re-open, cleared by ✕), keyboard, remembering, 💬 feedback, dock / float.
   C. Arrowheads (number line ends and jumps, column bring-down arrows): tip within 1 px of the line's end, along its end
      tangent (10°), inside the viewBox, at 1920 / 1366 and A+ / A−; coach marks; mount() in a box; New tools off = old tools;
      before / after screenshots of every tool (with --shots) in lessons/_kit/handoff/team/qa/tools-w1/.
   ONLY=A,B,C picks parts; BV=1366-dark one size and theme of part B; BF=pvB,tfB one tool. Exit 1 on any failure. */
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path'), fs = require('fs');
const argv = process.argv.slice(2), SHOTS = argv.includes('--shots');
const PORT = argv.find(a => /^\d+$/.test(a)) || 8770, BASE = `http://localhost:${PORT}`;
const OUT = path.join(__dirname, '..', 'qa', 'tools-w1') + '/';
if (SHOTS) fs.mkdirSync(OUT, { recursive: true });
const ONLY = (process.env.ONLY || 'A,B,C').split(',');
const LESSONS = {
  pvchart: ['k-compare-any-two-numbers', 'g2-add-10s-across-a-100', 'g3-compare-decimals', 'g4-10-100-1000-10000-100000-more-or-less'],
  tenframe: ['pk-1-more', 'k-1-more-1-less', 'g1-10-more-10-less', 'g1-fact-families-addition-and-subtraction-bonds-within-20'],
  fractionbar: ['k-describe-turns', 'g3-understand-improper-fractions', 'g4-add-fractions-with-total-greater-than-1', 'g5-add-and-subtract-any-two-fractions'],
  partwhole: ['k-number-bonds-within-10', 'g1-count-money-pounds-and-pence', 'g1-introduction-to-parts-and-whole', 'g2-add-1s-across-a-10'],
  factfamily: ['k-fact-families-the-eight-facts', 'g1-subtract-two-2-digit-numbers-across-a-10', 'g3-7-times-table-and-division-facts'],
  barmodel: ['g1-block-diagrams', 'g1-divide-by-10', 'g2-add-and-subtract-mass', 'g4-add-and-subtract-fractions-with-the-same-denominator'],
  bar: ['g1-hours-in-a-day', 'g1-minutes-in-an-hour'],
  column: ['g2-multiply-a-2-digit-number-by-a-1-digit-number-no-exchange', 'g3-divide-a-2-digit-number-by-a-1-digit-number-2', 'g5-add-and-subtract-decimals', 'g1-add-two-2-digit-numbers-across-a-10'],
};
const TKEY = { factfamily: 'partwhole', bar: 'barmodel' };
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
const findSlide = async (pg, k) => { await pg.waitForFunction(() => window.LESSON && window.AwsajPlayer, null, { timeout: 8000 }).catch(async e => console.log("  no LESSON at", pg.url(), pg.errs.slice(-2))); return pg.evaluate(k => (window.LESSON.guideSlides || []).findIndex(h => (h || '').includes(`&quot;k&quot;: &quot;${k}&quot;`)), k); };
async function openFromGuide(pg, k) {
  return pg.evaluate(k => {
    const b = document.querySelector(`#guide .gbb[data-k="${k}"]`);
    if (b) { b.click(); return 'best'; }
    for (const box of document.querySelectorAll('#guideBody .gtools')) {
      const P = window.AwsajPlayer, bs = [...box.querySelectorAll('.gtb')], i = bs.map(x => x.textContent).indexOf(P.TOOLS[k][0]);
      if (i >= 0) { bs[i].click(); return 'tools'; }
    }
    const h = window.LESSON.guideSlides[window.AwsajPlayer.nav.cur()] || '', m = h.match(new RegExp('\\{&quot;k&quot;: &quot;' + k + '&quot;[^}]*\\}'));
    if (m) { const t = document.createElement('textarea'); t.innerHTML = m[0]; window.AwsajPlayer.TOOLS[k][1](JSON.parse(t.value)); return 'cfg'; }
    return '';
  }, k);
}
const S = (pg, k) => pg.evaluate(k => { const p = document.querySelector(`.panel.wyp[data-tk="${k}"]`); return p && p._tk ? JSON.parse(JSON.stringify(p._tk.s)) : null; }, k);
const lastCfg = pg => pg.evaluate(() => { const t = window.AwsajTK.last; return t ? t.cfg : null; });
function digitsOf(v) { const s = String(v).replace(/[,\s]/g, ''), m = s.match(/^(\d*)(?:\.(\d*))?$/); if (!m) return null; const I = m[1].replace(/^0+(?=\d)/, ''), F = (m[2] || '').slice(0, 3), o = {}; for (let k = 0; k < I.length; k++) o[I.length - 1 - k] = +I[k]; for (let k = 0; k < F.length; k++) o[-(k + 1)] = +F[k]; return o; }
const num = v => typeof v === 'number' ? v : parseFloat(String(v).replace(/,/g, ''));
function loaded(k, s, c) {      // on a problem's own Show me plan its numbers and its end are checked in every lesson by lessons/_kit/tool_check.js
  if (k === 'pvchart') { const d = digitsOf(c.digits != null ? c.digits : c.n != null ? c.n : c.value); return !!d && Object.keys(d).every(p => (s.n[p] || 0) === d[p]) && (c.show !== 'hidden' || s.show === 'hidden'); }
  if (k === 'tenframe') { const t = s.f.filter(Boolean).length, want = Math.min(100, (num(c.count != null ? c.count : c.n) || 0) + (num(c.count2) || 0)); return t === want || (c.count2 != null && num(c.count) <= 10 && t === num(c.count) + Math.min(10, num(c.count2))); }
  if (k === 'fractionbar' && s.m) s = s.m[0];      // several bars now: the first is the problem's
  if (k === 'fractionbar') return s.d === Math.min(100, Math.round(num(c.den)) || 4) && s.on.split('').filter(x => x === '1').length === (c.shaded === '?' ? 0 : Math.round(num(c.shaded)) || 0);
  if ((k === 'partwhole' || k === 'factfamily') && !c.parts) return s.parts.length >= 2 && (k !== 'factfamily' || s.facts >= 4);
  if (k === 'partwhole' || k === 'factfamily') return JSON.stringify(s.whole) === JSON.stringify(c.whole != null ? c.whole : 10) && JSON.stringify(s.parts) === JSON.stringify((c.parts || []).slice(0, 4)) && (k !== 'factfamily' || s.facts >= 4);
  if (k === 'barmodel' || k === 'bar') { const mode = c.mode || 'partwhole'; if (s.mode !== mode) return false; if (mode === 'partwhole') return JSON.stringify(s.m.parts) === JSON.stringify(c.parts); if (mode === 'compare') return !c.bars || s.m.bars.length === c.bars.length; return String(s.m.total) === String(c.total); }
  if (k === 'column') return s.a === String(c.a) && s.b === String(c.b);
  return false;
}
const layout = (pg, sel) => pg.evaluate(sel => {
  const p = document.querySelector(sel), r = p ? p.getBoundingClientRect() : null;
  const small = [...document.querySelectorAll(sel + ' button, .wy-pop button, .wy-coach button')].filter(b => b.offsetParent && b.getClientRects().length)
    .map(b => { const q = b.getBoundingClientRect(); return { t: (b.title || b.textContent || b.className).trim().slice(0, 24), w: Math.round(q.width), h: Math.round(q.height) }; })
    .filter(q => Math.min(q.w, q.h) < (innerWidth < 1200 ? 39.5 : 43.5));
  return { on: !!r && r.left >= -1 && r.top >= -1 && r.right <= innerWidth + 1 && r.bottom <= innerHeight + 1, hscroll: document.documentElement.scrollWidth > innerWidth + 1, small };
}, sel);
const probRect = pg => pg.evaluate(() => { const el = document.querySelector('#stage section.on .picked') || document.querySelector('#stage section.on .wcell, #stage section.on .acell, #stage section.on .ccell, #stage section.on .ylist > li, #stage section.on .ecell') || document.querySelector('#stage section.on');
  const r = el.getBoundingClientRect(); return { l: Math.round(r.left), t: Math.round(r.top), r: Math.round(r.right), b: Math.round(r.bottom), picked: el.classList.contains('picked') }; });
const closeAll = pg => pg.evaluate(() => document.querySelectorAll('.panel').forEach(p => { const x = p.querySelector('.ph .x'); if (x) x.click(); else p.remove(); }));

/* ================================================================ A. real lessons: open from the guide */
async function partA(b) {
  for (const [W, H, theme] of [[1920, 1080, 'light'], [1366, 768, 'dark']]) {
    const pg = await page(b, W, H, theme);
    for (const k of Object.keys(LESSONS)) {
      for (const slug of LESSONS[k]) {
        await pg.goto(`${BASE}/lessons/${slug}/index.html`); await pg.waitForTimeout(300);
        const i = await findSlide(pg, k); ok(i >= 0, `${slug} names ${k}`); if (i < 0) continue;
        await go(pg, slug, i);
        const r0 = await probRect(pg), how = await openFromGuide(pg, k);
        await pg.waitForTimeout(450);
        const tk = TKEY[k] || k, L = `${slug} ${W} ${k}`;
        const info = await pg.evaluate(tk => { const p = document.querySelector(`.panel.wyp[data-tk="${tk}"]`); return p ? { wy: true, plan: !!p._tk.dplan, cfg: p._tk.cfg, title: p.querySelector('.ph .pt').textContent } : null; }, tk);
        ok(info && info.wy, `${L}: opened the kit window (${how})`);
        if (!info) continue;
        const s = await S(pg, tk);
        ok(info.plan || loaded(k, s, info.cfg || {}), `${L}: values loaded from the problem ${JSON.stringify(info.cfg)} -> ${JSON.stringify(s).slice(0, 220)}`);
        const lay = await layout(pg, `.panel.wyp[data-tk="${tk}"]`);
        ok(lay.on, `${L}: window on screen`); ok(!lay.hscroll, `${L}: no page horizontal scroll`); ok(!lay.small.length, `${L}: controls >= 44 px ${JSON.stringify(lay.small)}`);
        const r1 = await probRect(pg);
        const inA = await pg.evaluate(() => document.documentElement.classList.contains('aplus'));      // A+: the slide gets smaller and the tool sits beside it
        const tr = inA && await pg.evaluate(k => { const q = document.querySelector(`.panel.wyp[data-tk="${k}"]`).getBoundingClientRect(); return { l: q.left, t: q.top, r: q.right, b: q.bottom }; }, tk);
        if (inA) ok(r1.r <= tr.l + 1 || tr.r <= r1.l + 1 || r1.b <= tr.t + 1 || tr.b <= r1.t + 1, `${L}: the tool covers the problem ${JSON.stringify([r1, tr])}`);
        else ok(r1.l === r0.l && r1.t === r0.t && r1.r === r0.r && r1.b === r0.b, `${L}: the problem kept its place and size ${JSON.stringify([r0, r1])}`);
        const cov = await pg.evaluate(([tk, pr]) => { const q = document.querySelector(`.panel.wyp[data-tk="${tk}"]`).getBoundingClientRect();
          const ov = Math.max(0, Math.min(q.right, pr.r) - Math.max(q.left, pr.l)) * Math.max(0, Math.min(q.bottom, pr.b) - Math.max(q.top, pr.t));
          const room = Math.max(innerWidth - 4 - pr.r, pr.l - 4) >= 430 || Math.max(innerHeight - 68 - pr.b, pr.t - 60) >= 400; return { ov, room }; }, [tk, r1]);
        ok(!r1.picked || !cov.room || cov.ov === 0, `${L}: the picked problem stays fully visible ${JSON.stringify(cov)}`);
        // the picture fits its window (nothing clipped)
        const fit = await pg.evaluate(tk => { const p = document.querySelector(`.panel.wyp[data-tk="${tk}"]`), s = p.querySelector('.wy-svg svg').getBoundingClientRect(), q = p.getBoundingClientRect(); return s.width > 50 && s.left >= q.left - 1 && s.right <= q.right + 1; }, tk);
        ok(fit, `${L}: the picture fits the window`);
        if (SHOTS && LESSONS[k].indexOf(slug) === (W === 1920 ? 0 : 1)) await shot(pg, `A-${W}-${theme}-${k}-${slug}`);
        await closeAll(pg);
      }
    }
    ok(!pg.errs.length, `A ${W}: no console errors ${pg.errs.slice(0, 3)}`);
    await pg.context().close();
  }
}

/* ================================================================ B helpers (as tools_w0_test.js) */
async function drag(pg, a, b2, steps = 10) { await pg.mouse.move(a[0], a[1]); await pg.mouse.down(); await pg.mouse.move(b2[0], b2[1], { steps }); await pg.mouse.up(); await pg.waitForTimeout(140); }
async function click(pg, p) { await pg.mouse.click(p[0], p[1]); await pg.waitForTimeout(130); }
async function kp(pg, digits) { for (const d of digits) await pg.click(`.wy-kp [data-k="${d}"]`); await pg.click('.wy-kp [data-k="ok"]'); await pg.waitForTimeout(130); }
const bubTitle = pg => pg.evaluate(() => { const b = document.querySelector('.wy-bub .wy-bt'); return b ? b.textContent : null; });
const cen = (pg, sel) => pg.evaluate(sel => { const e = document.querySelector(sel); if (!e) return null; const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }, sel);
const scr = (pg, k, x, y) => pg.evaluate(([k, x, y]) => document.querySelector(`.panel.wyp[data-tk="${k}"]`)._tk.toScreen(x, y), [k, x, y]);
const toast = (pg, P) => pg.textContent(`${P} .wy-toast`).catch(() => '');
async function bubbleOK(pg, L) {
  ok(await pg.isVisible('.wy-bub'), `${L}: the bubble opens`);
  const n = await pg.locator('.wy-bub .wy-act').count(); ok(n >= 2 && n <= 4, `${L}: 2-4 actions (${n})`);
  eq(await pg.locator('.wy-bub .wy-act small').count(), n, `${L}: every action has a 1-line hint`);
}
async function magic(pg, color, p) { await pg.evaluate(c => { window.AwsajMagic.setColor(c); if (window.AwsajMagic.mode() !== 'color') window.AwsajMagic.set('color'); }, color); await click(pg, p); await pg.evaluate(() => window.AwsajMagic.off()); }
async function common(pg, k, L) {
  const P = `.panel.wyp[data-tk="${k}"]`;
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
  const nSteps = await pg.evaluate(P => document.querySelector(P)._tk.def.help.length, P);
  ok(nSteps >= 3 && nSteps <= 7, `${L}: 3 to 7 help steps (${nSteps})`);
  ok((await pg.textContent('.wy-say')).length > 20, `${L}: help step has words`); ok(await pg.isVisible('.wy-demo svg'), `${L}: help step has a demo`);
  const hl = await layout(pg, P); ok(!hl.small.length, `${L}: help controls >= 44 px ${JSON.stringify(hl.small)}`);
  await pg.click('.wy-help [data-h="next"]'); eq(await step(), '1', `${L}: help next`); await pg.click('.wy-help [data-h="back"]'); eq(await step(), '0', `${L}: help back`);
  await pg.click('.wy-help [data-ht="teach"]'); ok(await pg.locator('.wy-tips li').count() >= 3, `${L}: teacher tips`); await pg.click('.wy-help [data-ht="use"]');
  await pg.click('.wy-help [data-h="next"]'); await pg.click('.wy-help [data-h="next"]'); eq(await step(), '2', `${L}: help step 3`);
  await pg.click('.wy-help [data-h="show"]'); await pg.waitForSelector('.wy-hand', { timeout: 1500 }).catch(() => { });
  ok(await pg.isVisible('.wy-hand'), `${L}: Show me plays a ghost finger`);
  eq(await S(pg, k), s0, `${L}: Show me does not change the tool`);
  await pg.waitForSelector('.wy-hand', { state: 'detached', timeout: 6000 }).catch(() => { }); await pg.waitForSelector('.wy-help', { timeout: 2000 }).catch(() => { });
  eq(await step(), '2', `${L}: help comes back at the same step`);
  await pg.keyboard.press('Escape'); ok(await pg.isHidden('.wy-help'), `${L}: Escape closes the help`);
  const bad = await pg.evaluate(P => { const t = document.querySelector(P)._tk; return t.def.help.map((st, i) => { const r = st.show(t); return r && r.pts.length && r.pts.every(Boolean) ? -1 : i; }).filter(i => i >= 0); }, P);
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
  await pg.evaluate(P => document.querySelector(P + ' .wy-svg [tabindex="0"]').focus(), P); await pg.keyboard.press('Enter');
  ok(await pg.isVisible('.wy-bub'), `${L}: Enter on a focused part opens its bubble`);
  await pg.keyboard.press('Escape'); ok(await pg.isHidden('.wy-bub'), `${L}: Escape closes the bubble`);
}
async function reopenInk(pg, k, key, cfg, L) {
  const P = `.panel.wyp[data-tk="${k}"]`;
  await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [key, cfg]); await pg.waitForTimeout(300);
  eq((await S(pg, k)).ink.length, 1, `${L}: the ink is kept when the tool opens again on this problem`);
  const keep = await S(pg, k);
  await pg.click(`${P} .ph .x`); await pg.waitForTimeout(150);
  await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [key, cfg]); await pg.waitForTimeout(300);
  const s = await S(pg, k); eq(s.ink.length, 0, `${L}: ✕ clears the tool's ink`);
  delete s.ink; delete keep.ink; eq(s, keep, `${L}: ✕ keeps the values for this problem`);
}
async function remembered(pg, k, key, cfg, L, move) {
  await move(); await pg.waitForTimeout(300);
  const before = await S(pg, k); delete before.ink;
  await pg.reload(); await pg.waitForTimeout(800); await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [key, cfg]); await pg.waitForTimeout(300);
  const after = await S(pg, k); delete after.ink;
  eq(after, before, `${L}: the class's moves are remembered for this problem after a reload`);
}
async function feedbackCheck(pg, k, L) {
  const P = `.panel.wyp[data-tk="${k}"]`;
  await pg.click(`${P} .ph .pfb`); await pg.waitForTimeout(200);
  const fb = await pg.evaluate(() => ({ open: document.getElementById('fbm').classList.contains('open'), tool: document.getElementById('fbOnTool').textContent, label: document.getElementById('fbOnLabel').textContent, on: [...document.querySelectorAll('#fbScope .on')].map(x => x.dataset.s) }));
  ok(fb.open && (/Tool:/.test(fb.tool) || (fb.label || '').trim().length > 0) && fb.on.includes('tool'), `${L}: 💬 opens the tool feedback ${JSON.stringify(fb)}`);
  await pg.fill('#fbText', 'kit test note ' + k); await pg.click('#fbSend'); await pg.waitForTimeout(400);
  const post = pg.posts.filter(x => x.text === 'kit test note ' + k).pop();
  ok(post && post.type === 'tool' && post.toolState && (typeof post.toolState === 'object' || /^\{/.test(post.toolState)), `${L}: feedback payload names the tool and its state ${JSON.stringify(post && { type: post.type, tool: post.tool, state: post.toolState }).slice(0, 200)}`);
}
async function dockCheck(pg, k, L) {
  const P = `.panel.wyp[data-tk="${k}"]`;
  await pg.evaluate(() => window.AwsajDock.dock()); await pg.waitForTimeout(400);
  const d = await pg.evaluate(P => { const p = document.querySelector(P), x = p.querySelector('.ph .x').getBoundingClientRect(), t = document.elementFromPoint(x.left + x.width / 2, x.top + x.height / 2);
    return { docked: p.dataset.docked, tf: p.style.transform, hit: !!t && !!t.closest('.x'), hs: document.documentElement.scrollWidth > innerWidth + 1 }; }, P);
  ok(d.docked === '1' && !d.tf && d.hit && !d.hs, `${L}: docked in the column, drawn 1:1, ✕ reachable ${JSON.stringify(d)}`);
  await shot(pg, `B-docked-${L.replace(/ /g, '-')}`);
  await pg.evaluate(() => window.AwsajDock.float()); await pg.waitForTimeout(300);
  const f = await pg.evaluate(P => ({ docked: document.querySelector(P).dataset.docked || '', tf: document.querySelector(P).style.transform }), P);
  ok(!f.docked && !f.tf, `${L}: floats again ${JSON.stringify(f)}`);
}
async function openTool(pg, slug, key, cfg) {
  await pg.goto(`${BASE}/lessons/${slug}/index.html`); await pg.waitForTimeout(300);
  const i = await findSlide(pg, key); await go(pg, slug, Math.max(0, i));
  await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [key, cfg]); await pg.waitForTimeout(400);
}
async function finish(pg, k, key, cfg, L, move) {
  const P = `.panel.wyp[data-tk="${k}"]`;
  await pg.keyboard.press('Escape');
  const lay = await layout(pg, P); ok(lay.on && !lay.hscroll && !lay.small.length, `${L}: layout ${JSON.stringify(lay)}`);
  await common(pg, k, L);
  await reopenInk(pg, k, key, cfg, L);
  await remembered(pg, k, key, cfg, L, move);
  await feedbackCheck(pg, k, L);
  await dockCheck(pg, k, L);
  await pg.click(`${P} .ph .x`);
}

/* ---------------- pvchart */
async function pvB(pg, W, theme) {
  const k = 'pvchart', L = `pvchart ${W} ${theme}`, P = `.panel.wyp[data-tk="${k}"]`, cfg = { k, cols: ['H', 'T', 'O'], digits: 245 };
  await openTool(pg, 'g2-add-10s-across-a-100', k, cfg);
  const n = async () => { const s = await S(pg, k); return s.cols.map(p => s.n[p] || 0); };
  eq(await n(), [2, 4, 5], `${L}: opens with 245 as counters`);
  ok(await pg.isVisible(`${P} .wy-f [data-k="n"].q`), `${L}: the number is ? until tapped`);
  const ctr = (p, i) => cen(pg, `${P} [data-ctr="${p}_${i}"] .pv-disc`);
  if (await pg.isVisible(`${P} .wy-step[data-c="0"][data-d="1"]`)) {
    await pg.click(`${P} .wy-step[data-c="0"][data-d="1"]`); eq(await n(), [2, 4, 6], `${L}: + on Ones`);
    await pg.click(`${P} .wy-step[data-c="0"][data-d="-1"]`); eq(await n(), [2, 4, 5], `${L}: − on Ones`);
  } else ok(true, `${L}: steppers hidden in a narrow window`);
  await click(pg, await ctr(1, 0)); await bubbleOK(pg, `${L}: tap a ten`);
  await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await pg.click('.wy-bub [data-a="up"]', { force: true }); ok(/10 tens/.test(await toast(pg, P)), `${L}: a disabled exchange says why`);
  await pg.click('.wy-bub [data-a="down"]'); eq(await n(), [2, 3, 15], `${L}: bubble: break 1 ten into 10 ones`);
  await pg.click('.wy-bub [data-a="down"]', { force: true }); eq(await n(), [2, 3, 15], `${L}: a disabled break does nothing (Ones too full)`);
  ok(/full/.test(await toast(pg, P)), `${L}: and says why`);
  await pg.keyboard.press('Escape');
  await pg.click(`${P} .wy-tb[data-t="undo"]`); eq(await n(), [2, 4, 5], `${L}: undo`);
  // drag a ten to the Ones = break (parity)
  const geoG = () => pg.evaluate(P => { const t = document.querySelector(P)._tk, g = t.def.geo(t.s); return { x0: g.X(0), cw: g.cw, by: g.by, bh: g.bodyH }; }, P);
  let G = await geoG();
  await drag(pg, await ctr(1, 0), await scr(pg, k, G.x0 + G.cw / 2, G.by + 60)); eq(await n(), [2, 3, 15], `${L}: drag a ten to the Ones breaks it`);
  G = await geoG();
  // ring 10 ones = exchange
  await drag(pg, await scr(pg, k, G.x0 + 6, G.by + 4), await scr(pg, k, G.x0 + G.cw - 6, G.by + G.bh - 4), 14); eq(await n(), [2, 4, 5], `${L}: ring 10 ones exchanges them for a ten`);
  // ring 3 ones: group bubble, colour them
  G = await geoG();
  await drag(pg, await scr(pg, k, G.x0 + 6, G.by + 4), await scr(pg, k, G.x0 + G.cw - 6, G.by + 56), 14);
  ok(/^3 ones/.test(await bubTitle(pg) || ''), `${L}: ring 3 ones: group bubble (${await bubTitle(pg)})`);
  await pg.click('.wy-bub [data-a="col"]'); await pg.click('.wy-sw [data-c="#1E88E5"]');
  eq((await S(pg, k)).col.c['0'].slice(0, 4), ['#1E88E5', '#1E88E5', '#1E88E5', null], `${L}: colour the ringed group`);
  await pg.keyboard.press('Escape');
  // colour a ten red; a red ten breaks into 10 red ones
  await click(pg, await ctr(1, 0)); await pg.click('.wy-bub [data-a="col"]'); eq(await pg.locator('.wy-sw button').count(), 7, `${L}: 6 colours + no colour`);
  await pg.click('.wy-sw [data-c="#E53935"]'); eq((await S(pg, k)).col.c['1'][0], '#E53935', `${L}: colour a ten red`);
  ok(/229, 57, 53|e53935/i.test(await pg.evaluate(P => document.querySelector(P + ' [data-ctr="1_0"] .pv-disc').style.fill, P)), `${L}: drawn red`);
  await pg.click('.wy-bub [data-a="take"]'); await pg.keyboard.press('Escape'); eq(await n(), [2, 3, 5], `${L}: take it away`);
  await pg.click(`${P} .wy-tb[data-t="undo"]`);
  await click(pg, await ctr(1, 0)); await pg.click('.wy-bub [data-a="down"]'); await pg.keyboard.press('Escape');
  ok((await S(pg, k)).col.c['0'].slice(-10).every(x => x === '#E53935'), `${L}: a red ten breaks into 10 red ones`);
  await magic(pg, '#43A047', await ctr(2, 1)); eq((await S(pg, k)).col.c['2'][1], '#43A047', `${L}: 🪄 colours a counter`);
  await click(pg, await ctr(2, 0)); await pg.click('.wy-bub [data-a="take"]'); await pg.keyboard.press('Escape');
  eq((await S(pg, k)).col.c['2'][0], '#43A047', `${L}: the 🪄 colour survives a redraw (and moves with its counter)`);
  // column bubble: show the digit
  await click(pg, await cen(pg, `${P} [data-dg="1"] rect`)); ok((await S(pg, k)).rev.d1, `${L}: tap a ? digit shows it`);
  await click(pg, await pg.evaluate(P => { const r = document.querySelector(P + ' [data-col="2"]').getBoundingClientRect(); return [r.left + r.width / 2, r.bottom - 8]; }, P)); await bubbleOK(pg, `${L}: tap a column`);
  await pg.click('.wy-bub [data-a="add"]'); await pg.keyboard.press('Escape');
  // header: the number keypad (columns grow), Columns choice, Digits mode with the digit picker
  await pg.click(`${P} .wy-f [data-k="n"]`); await pg.click(`${P} .wy-f [data-k="n"]`); ok(await pg.isVisible('.wy-kp'), `${L}: the number opens a keypad`);
  await kp(pg, '3045'); { const s = await S(pg, k); eq([s.cols, s.cols.map(p => s.n[p])], [[3, 2, 1, 0], [3, 0, 4, 5]], `${L}: type 3045: a Thousands column appears`); }
  await pg.click(`${P} [data-f="lo"]`); ok(await pg.isVisible('.wy-kp.choice'), `${L}: Columns: a choice list`); await pg.click('.wy-kp [data-v="-2"]');
  eq((await S(pg, k)).cols, [3, 2, 1, 0, -1, -2], `${L}: columns to hundredths`);
  await pg.click(`${P} [data-mode="digits"]`); ok(await pg.isVisible(`${P} [data-dg="1"] .pv-card`), `${L}: Digits mode shows digit cards`);
  await click(pg, await cen(pg, `${P} [data-dg="1"] .pv-card`)); await bubbleOK(pg, `${L}: tap a digit card`);
  await pg.click('.wy-bub [data-a="chg"]'); await pg.waitForSelector('.wy-kp.digits'); await pg.click('.wy-kp.digits [data-d="7"]'); await pg.waitForTimeout(150);
  eq((await S(pg, k)).n['1'], 7, `${L}: the digit picker sets 7 tens`);
  await shot(pg, `B-digits-${L.replace(/ /g, '-')}`);
  await pg.click(`${P} [data-mode="counters"]`);
  await pg.click(`${P} .wy-tb[data-t="reset"]`); eq(await n(), [2, 4, 5], `${L}: start again`);
  ok(!(await S(pg, k)).col.c['1'].some(Boolean), `${L}: start again clears colours`);
  for (let j = 0; j < 34; j++) await pg.evaluate(([P, j]) => { const t = document.querySelector(P)._tk; t.act(() => t.def.step(t, 0, j % 2 ? -1 : 1)); }, [P, j]);
  eq(await pg.evaluate(P => document.querySelector(P)._tk.hist.length, P), 30, `${L}: undo keeps the last 30 moves`);
  await pg.click(`${P} .wy-tb[data-t="reset"]`);
  // pv100 / pv10 / pv1 add one counter to the open chart
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.pv100[1]()); await pg.waitForTimeout(200); eq(await n(), [3, 4, 5], `${L}: pv100 adds 1 hundred counter`);
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.pv1[1]()); await pg.waitForTimeout(200); eq(await n(), [3, 4, 6], `${L}: pv1 adds 1 one`);
  await pg.click(`${P} .wy-tb[data-t="reset"]`);
  await finish(pg, k, k, cfg, L, () => pg.evaluate(P => { const t = document.querySelector(P)._tk; t.act(() => t.def.step(t, 2, 1)); }, P));
  // set-ups from the lessons: decimals, show hidden / number / digits, no cols
  for (const [c, want] of [[{ k, cols: ['O', 't', 'h'], digits: '6.51' }, [[0, -1, -2], [6, 5, 1], 'tap', 'counters']], [{ k, digits: 380, show: 'hidden' }, [[2, 1, 0], [3, 8, 0], 'hidden', 'counters']],
    [{ k, cols: ['Th', 'H', 'T', 'O'], digits: 2345, show: 'number' }, [[3, 2, 1, 0], [2, 3, 4, 5], 'number', 'counters']], [{ k, cols: ['H', 'T', 'O'], digits: 507, show: 'digits' }, [[2, 1, 0], [5, 0, 7], 'tap', 'digits']],
    [{ k, cols: ['T', 'O'], digits: 1234567 }, [[6, 5, 4, 3, 2, 1, 0], [1, 2, 3, 4, 5, 6, 7], 'tap', 'counters']]]) {
    await pg.evaluate(c => window.AwsajPlayer.TOOLS.pvchart[1](c), c); await pg.waitForTimeout(300);
    const s = await S(pg, k); eq([s.cols, s.cols.map(p => s.n[p]), s.show, s.mode], want, `${L}: set-up ${JSON.stringify(c)}`);
    if (c.show === 'hidden') eq(await pg.locator(`${P} .wy-f`).count(), 0, `${L}: show hidden: no number field`);
    if (c.show === 'number') ok(await pg.isVisible(`${P} .wy-f [data-k="n"].on`), `${L}: show number: the number shows at once`);
    const lay = await layout(pg, P); ok(lay.on && !lay.small.length && !lay.hscroll, `${L}: layout for ${JSON.stringify(c)} ${JSON.stringify(lay)}`);
  }
  await shot(pg, `B-7cols-${L.replace(/ /g, '-')}`);
  await pg.click(`${P} .ph .x`);
}

/* ---------------- tenframe */
async function tfB(pg, W, theme) {
  const k = 'tenframe', L = `tenframe ${W} ${theme}`, P = `.panel.wyp[data-tk="${k}"]`, cfg = { k, count: 8, count2: 7 };
  await openTool(pg, 'g1-10-more-10-less', k, cfg);
  const f = async () => (await S(pg, k)).f.join('');
  eq(await f(), '11111111002222222000', `${L}: 8 red in frame 1, 7 yellow in frame 2`);
  const box = i => cen(pg, `${P} [data-box="${i}"]`);
  await click(pg, await box(8)); eq(await f(), '11111111102222222000', `${L}: tap an empty box puts a counter in it`);
  await click(pg, await box(0)); await bubbleOK(pg, `${L}: tap a counter`);
  await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await pg.click('.wy-bub [data-a="flip"]'); eq((await f())[0], '2', `${L}: flip to yellow`);
  await pg.click('.wy-bub [data-a="col"]'); await pg.click('.wy-sw [data-c="#1E88E5"]'); eq((await S(pg, k)).col['0'], '#1E88E5', `${L}: colour a counter blue`);
  await pg.click('.wy-bub [data-a="take"]'); eq((await f())[0], '0', `${L}: take it away`);
  await pg.click(`${P} .wy-tb[data-t="undo"]`); eq((await f())[0], '2', `${L}: undo`);
  // drag a counter to an empty box (moves with its colour), out of the frames (take away)
  await drag(pg, await box(0), await box(9)); { const s = await S(pg, k); eq([s.f[0], s.f[9], s.col['9']], [0, 2, '#1E88E5'], `${L}: drag a counter to another box (its colour moves too)`); }
  await drag(pg, await box(1), await pg.evaluate(P => { const r = document.querySelector(P + ' .wy-svg svg').getBoundingClientRect(); return [r.right + 30, r.top + 20]; }, P));
  eq((await f())[1], '0', `${L}: drag a counter out takes it away`);
  // ring 3 counters: group bubble, flip them
  const b2 = await pg.evaluate(P => { const r = document.querySelector(P + ' [data-box="2"]').getBoundingClientRect(), q = document.querySelector(P + ' [data-box="4"]').getBoundingClientRect(); return [[r.left + 3, r.top + 3], [q.right - 3, q.bottom - 3]]; }, P);
  await drag(pg, b2[0], b2[1], 14); ok(/^3 counters/.test(await bubTitle(pg) || ''), `${L}: ring 3 counters: group bubble (${await bubTitle(pg)})`);
  await pg.click('.wy-bub [data-a="flip"]'); eq((await f()).slice(2, 5), '222', `${L}: flip them`);
  await pg.keyboard.press('Escape');
  // frame bubble: fill, disabled fill says why, add a frame, five frame
  await click(pg, await cen(pg, `${P} [data-frame="0"] text`)); await bubbleOK(pg, `${L}: tap a frame label`);
  await pg.click('.wy-bub [data-a="fill"]'); ok(!(await f()).slice(0, 10).includes('0'), `${L}: fill it`);
  await pg.click('.wy-bub [data-a="fill"]', { force: true }); ok(/full/.test(await toast(pg, P)), `${L}: a full frame says why`);
  await pg.click('.wy-bub [data-a="addf"]'); eq((await S(pg, k)).nf, 3, `${L}: add a frame`);
  await pg.click('.wy-bub [data-a="empty"]'); eq((await f()).slice(0, 10), '0000000000', `${L}: empty it`);
  await pg.keyboard.press('Escape');
  // + / − at the top
  const t0 = (await f()).replace(/0/g, '').length;
  await pg.click(`${P} .wy-step[data-d="1"]`); eq((await f()).replace(/0/g, '').length, t0 + 1, `${L}: + adds a counter`);
  await pg.click(`${P} .wy-step[data-d="-1"]`); eq((await f()).replace(/0/g, '').length, t0, `${L}: − takes one away`);
  // header: how many (keypad), more to make 10, red / yellow
  await pg.click(`${P} .wy-tb[data-t="reset"]`);
  await pg.click(`${P} .wy-f [data-k="m"]`); ok(/^5$/.test((await pg.textContent(`${P} .wy-f [data-k="m"]`)).trim()), `${L}: more to make 20: 5`);
  await pg.click(`${P} .wy-f [data-k="n"]`); await pg.click(`${P} .wy-f [data-k="n"]`); ok(/0 to 100/.test(await pg.textContent('.wy-kp .kp-title')), `${L}: the keypad gives the limit`);
  await kp(pg, '12'); eq((await f()).replace(/0/g, '').length, 12, `${L}: type 12 counters`);
  await pg.click(`${P} .wy-f [data-k="y"]`); await pg.click(`${P} .wy-f [data-k="y"]`); await kp(pg, '2'); eq((await S(pg, k)).f.filter(x => x === 2).length, 2, `${L}: type 2 yellow`);
  await pg.click(`${P} [data-f="fr"]`); await kp(pg, '1'); eq((await S(pg, k)).nf, 2, `${L}: frames 1 refused while frame 2 has counters`);
  // five frame
  await pg.click(`${P} [data-five="1"]`); { const s = await S(pg, k); ok(s.five && s.f.length === s.nf * 5, `${L}: five frame keeps the counters (${s.nf} frames)`); }
  await pg.click(`${P} [data-five="0"]`);
  // 🪄
  await magic(pg, '#D81B60', await box(0)); eq((await S(pg, k)).col['0'], '#D81B60', `${L}: 🪄 colours a counter`);
  await pg.click(`${P} .wy-step[data-d="1"]`); eq((await S(pg, k)).col['0'], '#D81B60', `${L}: the 🪄 colour survives a redraw`);
  await pg.click(`${P} .wy-tb[data-t="reset"]`);
  await finish(pg, k, k, cfg, L, () => pg.click(`${P} .wy-step[data-d="1"]`));
  for (const [c, want] of [[{ k, count: 3, count2: 2, five: true }, '11122'], [{ k, count: 7, count2: 3, frames: 1 }, '1111111222'], [{ k, count: 13, count2: 7 }, '11111111111112222222'],
    [{ k, count: 28, frames: 3 }, '1'.repeat(28) + '00'], [{ k, n: 6 }, '1111110000'], [{ k, count: 16, frames: 2 }, '1'.repeat(16) + '0000']]) {
    await pg.evaluate(c => window.AwsajPlayer.TOOLS.tenframe[1](c), c); await pg.waitForTimeout(250);
    eq(await f(), want, `${L}: set-up ${JSON.stringify(c)}`);
  }
  await shot(pg, `B-3frames-${L.replace(/ /g, '-')}`);
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.tenframe[1]({ k: 'tenframe', count: 55, frames: 6 })); await pg.waitForTimeout(250);
  { const lay = await layout(pg, P); ok(lay.on && !lay.hscroll && !lay.small.length, `${L}: 6 frames fit ${JSON.stringify(lay)}`); }
  await pg.click(`${P} .ph .x`);
}

/* ---------------- fractionbar */
async function fbB(pg, W, theme) {
  const k = 'fractionbar', L = `fractionbar ${W} ${theme}`, P = `.panel.wyp[data-tk="${k}"]`, cfg = { k, den: 5, shaded: 2, bars: 1 };
  await openTool(pg, 'g4-add-fractions-with-total-greater-than-1', k, cfg);
  const st = async () => { const s = await S(pg, k); return [s.d, s.nb, s.on]; };
  eq(await st(), [5, 1, '11000'], `${L}: 2 of 5 shaded`);
  const part = i => cen(pg, `${P} [data-i="${i}"]`);
  await drag(pg, await part(2), await part(4)); eq(await st(), [5, 1, '11111'], `${L}: paint across`);
  ok(await pg.isVisible(`${P} .g-whole`), `${L}: a full bar is ringed 1 whole`);
  await drag(pg, await part(4), await part(3)); eq(await st(), [5, 1, '11100'], `${L}: paint from a shaded part unshades`);
  await click(pg, await part(3)); await bubbleOK(pg, `${L}: tap a part`);
  await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await pg.click('.wy-bub [data-a="to"]'); eq(await st(), [5, 1, '11110'], `${L}: shade up to here`);
  await pg.click('.wy-bub [data-a="off"]'); eq(await st(), [5, 1, '11100'], `${L}: unshade this part`);
  await pg.click('.wy-bub [data-a="col"]'); await pg.click('.wy-sw [data-c="#E53935"]'); { const s = await S(pg, k); eq([s.col['3'], s.on[3]], ['#E53935', '1'], `${L}: colour a part (it is shaded too)`); }
  await pg.click('.wy-bub [data-a="cut"]'); { const s = await S(pg, k); eq([s.d, s.on, s.col['6'], s.col['7']], [10, '1111111100', '#E53935', '#E53935'], `${L}: cut each part in 2: 4/5 = 8/10, colours follow`); }
  await pg.keyboard.press('Escape');
  await pg.click(`${P} .wy-tb[data-t="undo"]`); eq((await S(pg, k)).d, 5, `${L}: undo`);
  // the bar's "1": add / take a bar
  await click(pg, await cen(pg, `${P} [data-bar="0"] text`)); await bubbleOK(pg, `${L}: tap the bar's 1`);
  await pg.click('.wy-bub [data-a="rmb"]', { force: true }); ok(/only one/.test(await toast(pg, P)), `${L}: a disabled take-away says why`);
  await pg.click('.wy-bub [data-a="addb"]'); eq((await S(pg, k)).nb, 2, `${L}: add a bar`);
  await pg.keyboard.press('Escape');
  // header
  await pg.click(`${P} .wy-f [data-k="f"]`); ok(await pg.evaluate(P => document.querySelector(P + ' .wy-f [data-k="f"] .fr') !== null, P), `${L}: the fraction is stacked`);
  await pg.click(`${P} .wy-f [data-k="f"]`); await kp(pg, '7'); eq((await S(pg, k)).on, '1111111000', `${L}: type 7 fifths (2 bars)`);
  ok(/= 1/.test(await pg.textContent(`${P} .wy-f [data-k="f"]`)), `${L}: more than 1: also as a mixed number`);
  await pg.click(`${P} [data-f="d"]`); await kp(pg, '10'); eq((await S(pg, k)).on.split('').filter(x => x === '1').length, 14, `${L}: parts 5 -> 10 keeps the amount (14 tenths)`);
  await pg.click(`${P} [data-lab]`); ok(await pg.evaluate(P => document.querySelectorAll(P + ' .wy-svg .w1-frac').length >= 10, P), `${L}: write 1/10 on each part (stacked)`);
  await magic(pg, '#43A047', await part(1)); eq((await S(pg, k)).col['1'], '#43A047', `${L}: 🪄 colours a part`);
  await pg.click(`${P} [data-lab]`); eq((await S(pg, k)).col['1'], '#43A047', `${L}: the 🪄 colour survives a redraw`);
  await pg.click(`${P} .wy-tb[data-t="reset"]`); eq(await st(), [5, 1, '11000'], `${L}: start again`);
  await finish(pg, k, k, cfg, L, async () => { await drag(pg, await part(2), await part(3)); });
  // shaded "?" with an answer: empty, 👁 shades the answer
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.fractionbar[1]({ k: 'fractionbar', den: 3, shaded: '?', bars: 2, answer: 5, label: '5/3' })); await pg.waitForTimeout(300);
  eq(await st(), [3, 2, '000000'], `${L}: shaded ? opens empty`);
  ok(await pg.evaluate(P => !!document.querySelector(P + ' .ph .pt .fr'), P), `${L}: the 5/3 label is stacked in the title`);
  await pg.click(`${P} .wy-eye`); eq((await st())[2], '111110', `${L}: 👁 shades the answer 5/3`);
  await pg.click(`${P} .wy-eye`); eq((await st())[2], '000000', `${L}: hide goes back`);
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.fractionbar[1]({ k: 'fractionbar', den: 100, shaded: 27 })); await pg.waitForTimeout(300);
  { const s = await S(pg, k); eq([s.d, s.on.split('').filter(x => x === '1').length], [100, 27], `${L}: 27 hundredths`); }
  await pg.click(`${P} .ph .x`);
}

/* ---------------- partwhole + factfamily */
async function pwB(pg, W, theme) {
  const k = 'partwhole', L = `partwhole ${W} ${theme}`, P = `.panel.wyp[data-tk="${k}"]`, cfg = { k, whole: 10, parts: [6, '?'] };
  await openTool(pg, 'k-number-bonds-within-10', k, cfg);
  const hdr = () => pg.evaluate(P => [...document.querySelectorAll(P + ' .wy-f button')].map(b => b.textContent.trim()), P);
  eq(await hdr(), ['10', '6', '?'], `${L}: whole 10, part 6, part ?`);
  const c = key => cen(pg, `${P} [data-c="${key}"] circle`);
  await click(pg, await c('p1')); await bubbleOK(pg, `${L}: tap the ? part`);
  await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await pg.click('.wy-bub [data-a="show"]'); eq(await hdr(), ['10', '6', '4'], `${L}: show the part: 4`);
  await pg.click('.wy-bub [data-a="hide"]'); eq((await hdr())[2], '?', `${L}: hide it again`);
  await pg.keyboard.press('Escape');
  await click(pg, await c('p0')); await pg.click('.wy-bub [data-a="chg"]'); await pg.waitForSelector('.wy-kp'); await kp(pg, '7');
  eq((await S(pg, k)).parts, [7, '?'], `${L}: change the part to 7 (keypad)`);
  await pg.click(`${P} .wy-f [data-k="p1"]`); eq((await hdr())[2], '3', `${L}: the ? part is now 3`);
  // counters: show, then drag one into the other part (the whole stays)
  await click(pg, await c('p0')); await pg.click('.wy-bub [data-a="ctr"]'); await pg.keyboard.press('Escape');
  ok(await pg.locator(`${P} .pw-dot`).count() >= 17, `${L}: counters in the circles`);
  await drag(pg, await cen(pg, `${P} [data-dot="p0"]`), await c('p1')); eq((await S(pg, k)).parts, [6, 4], `${L}: drag a counter into the other part: 6 + 4`);
  await click(pg, await c('p0')); await pg.click('.wy-bub [data-a="move"]'); eq((await S(pg, k)).parts, [7, 3], `${L}: bubble: move 1 counter here`);
  await pg.click('.wy-bub [data-a="col"]'); await pg.click('.wy-sw [data-c="#FB8C00"]'); eq((await S(pg, k)).col.p0, '#FB8C00', `${L}: colour a part`);
  await pg.keyboard.press('Escape');
  await magic(pg, '#1E88E5', await c('w')); eq((await S(pg, k)).col.w, '#1E88E5', `${L}: 🪄 colours the whole`);
  // fact family
  await pg.click(`${P} [data-facts="4"]`); eq(await pg.locator(`${P} [data-fact]`).count(), 4, `${L}: 4 facts`);
  await click(pg, await cen(pg, `${P} [data-fact="0"] rect`)); ok(/7 \+ 3 = 10/.test(await pg.textContent(`${P} [data-fact="0"]`)), `${L}: tap a ? fact shows it`);
  await pg.click(`${P} [data-facts="8"]`); eq(await pg.locator(`${P} [data-fact]`).count(), 8, `${L}: 8 facts`);
  eq((await S(pg, k)).col.w, '#1E88E5', `${L}: the colour survives a redraw`);
  await shot(pg, `B-facts-${L.replace(/ /g, '-')}`);
  await pg.click(`${P} .wy-tb[data-t="undo"]`); eq((await S(pg, k)).facts, 4, `${L}: undo`);
  await pg.click(`${P} .wy-tb[data-t="reset"]`); { const s = await S(pg, k); eq([s.parts, s.facts, s.ctr], [[6, '?'], 0, false], `${L}: start again`); }
  await finish(pg, k, k, cfg, L, () => pg.click(`${P} [data-facts="4"]`));
  // factfamily: facts on, its own title; words; money; answers for two ?
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.factfamily[1]({ k: 'factfamily', whole: 8, parts: [5, 3], facts: 8 })); await pg.waitForTimeout(300);
  { const s = await S(pg, k); eq([s.facts, await pg.textContent(`${P} .ph .pt`).then(t => /Fact family/.test(t))], [8, true], `${L}: factfamily: 8 facts, titled Fact family`); }
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.partwhole[1]({ k: 'partwhole', whole: 'house', parts: ['door', 'window', 'roof'] })); await pg.waitForTimeout(300);
  eq(await hdr(), ['house', 'door', 'window', 'roof'], `${L}: words`);
  await click(pg, await c('p0')); await pg.click('.wy-bub [data-a="chg"]', { force: true }); ok(/word/.test(await toast(pg, P)), `${L}: a word cannot be typed as a number (says why)`);
  await pg.keyboard.press('Escape');
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.partwhole[1]({ k: 'partwhole', whole: 'QR 6 and 21 dh', parts: ['QR 6', '21 dh'] })); await pg.waitForTimeout(300);
  eq(await hdr(), ['QR 6 and 21 dh', 'QR 6', '21 dh'], `${L}: money as written (QR and dh)`);
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.partwhole[1]({ k: 'partwhole', whole: 8, parts: ['?', '?'], answers: [4, 4] })); await pg.waitForTimeout(300);
  await pg.click(`${P} .wy-eye`); eq(await hdr(), ['8', '4', '4'], `${L}: two ? from answers [4, 4]`);
  await pg.click(`${P} .ph .x`);
}

/* ---------------- barmodel + bar */
async function bmB(pg, W, theme) {
  const k = 'barmodel', L = `barmodel ${W} ${theme}`, P = `.panel.wyp[data-tk="${k}"]`, cfg = { k, mode: 'compare', bars: [{ label: 'Khalid', value: 25 }, { label: 'Mariam', value: 12 }], diff: '?' };
  await openTool(pg, 'g1-block-diagrams', k, cfg);
  const hdr = () => pg.evaluate(P => [...document.querySelectorAll(P + ' .wy-f button')].map(b => b.textContent.trim()), P);
  eq(await hdr(), ['25', '12', '?'], `${L}: Khalid 25, Mariam 12, difference ?`);
  await click(pg, await cen(pg, `${P} [data-p="d"] rect`)); eq((await hdr())[2], '13', `${L}: tap the ? difference shows 13`);
  await click(pg, await cen(pg, `${P} [data-p="b1"] rect`)); await bubbleOK(pg, `${L}: tap a bar`);
  await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await pg.click('.wy-bub [data-a="hide"]'); eq((await hdr())[1], '?', `${L}: hide a value`);
  await click(pg, await cen(pg, `${P} [data-p="b1"] rect`)); await pg.click('.wy-bub [data-a="show"]'); eq((await hdr())[1], '12', `${L}: show it again`);
  await pg.click('.wy-bub [data-a="col"]'); await pg.click('.wy-sw [data-c="#43A047"]'); eq((await S(pg, k)).col.b1, '#43A047', `${L}: colour a bar`);
  await pg.click('.wy-bub [data-a="chg"]'); await pg.waitForSelector('.wy-kp'); await kp(pg, '15'); eq((await hdr()).slice(1), ['15', '10'], `${L}: change Mariam to 15: the difference is 10`);
  // drag the right end of a bar: whole numbers (parity with Change the number)
  const end = await pg.evaluate(P => { const r = document.querySelector(P + ' [data-end="b1"]').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }, P);
  const per = await pg.evaluate(P => { const t = document.querySelector(P)._tk, L = t.def.layout(t.s), a = t.toScreen(0, 0), b = t.toScreen(L.R.b1[2] / 15, 0); return b[0] - a[0]; }, P);
  await drag(pg, end, [end[0] + per * 5, end[1]], 12); eq((await hdr()).slice(1), ['20', '5'], `${L}: drag Mariam's end 5 units: 20 (difference 5)`);
  await pg.click(`${P} .wy-tb[data-t="undo"]`); eq((await hdr())[1], '15', `${L}: undo the drag`);
  await magic(pg, '#D81B60', await cen(pg, `${P} [data-p="b0"] rect`)); eq((await S(pg, k)).col.b0, '#D81B60', `${L}: 🪄 colours a bar`);
  await click(pg, await cen(pg, `${P} [data-p="b0"] rect`)); await pg.keyboard.press('Escape'); eq((await S(pg, k)).col.b0, '#D81B60', `${L}: the colour survives a redraw`);
  // the model choice: part-whole, split a part
  await pg.click(`${P} [data-f="mode"]`); ok(await pg.isVisible('.wy-kp.choice'), `${L}: Model: a choice list`); await pg.click('.wy-kp [data-v="partwhole"]');
  eq(await hdr(), ['10', '6', '?'], `${L}: part-whole 10 = 6 + ?`);
  await click(pg, await cen(pg, `${P} [data-p="p0"] rect`)); await pg.click('.wy-bub [data-a="split"]'); await pg.waitForSelector('.wy-kp.digits'); await pg.click('.wy-kp.digits [data-d="3"]'); await pg.waitForTimeout(150);
  eq((await S(pg, k)).m.parts, [2, 2, 2, '?'], `${L}: split 6 into 3 equal parts`);
  await pg.click(`${P} .wy-tb[data-t="undo"]`); await pg.click(`${P} .wy-tb[data-t="undo"]`); eq((await S(pg, k)).mode, 'compare', `${L}: undo back to compare`);
  await pg.click(`${P} .wy-tb[data-t="reset"]`); eq(await hdr(), ['25', '12', '?'], `${L}: start again`);
  await finish(pg, k, k, cfg, L, async () => { await click(pg, await cen(pg, `${P} [data-p="d"] rect`)); });
  // the other set-ups: share with each ?, group with groups ?, equal, part-whole with units / money, bar
  const sets = [[{ k, mode: 'share', total: 30, groups: 10, each: '?' }, ['30', '10', '?'], ['30', '10', '3']], [{ k, mode: 'group', total: 40, each: 10, groups: '?' }, ['40', '?', '10'], ['40', '4', '10']],
    [{ k, mode: 'equal', groups: 3, each: 4, total: '?' }, ['?', '3', '4'], ['12', '3', '4']], [{ k, mode: 'partwhole', whole: '?', parts: [6, 8, 5], answer: 19 }, ['?', '6', '8', '5'], ['19', '6', '8', '5']],
    [{ k, mode: 'partwhole', whole: 15, parts: [10, '?'], unit: 'QR', answer: 5 }, ['QR 15', 'QR 10', '?'], ['QR 15', 'QR 10', 'QR 5']], [{ k, mode: 'partwhole', whole: '2 kg 900 g', parts: ['1 kg 300 g', '?'], unit: 'kg' }, ['2 kg 900 g', '1 kg 300 g', '?'], null],
    [{ k, mode: 'compare', a: 14, b: 9 }, ['14', '9', '?'], ['14', '9', '5']], [{ k, whole: 18, parts: [12, 6] }, ['18', '12', '6'], ['18', '12', '6']]];
  for (const [c, want, ans] of sets) {
    await pg.evaluate(c => window.AwsajPlayer.TOOLS.barmodel[1](c), c); await pg.waitForTimeout(250);
    eq(await hdr(), want, `${L}: set-up ${JSON.stringify(c)}`);
    if (ans && JSON.stringify(ans) === JSON.stringify(want)) ok(await pg.evaluate(P => document.querySelector(P + ' .wy-eye').hidden, P), `${L}: nothing hidden, so no Show answer button ${JSON.stringify(c)}`);
    else if (ans) { await pg.click(`${P} .wy-eye`); eq(await hdr(), ans, `${L}: 👁 ${JSON.stringify(c)}`); await pg.click(`${P} .wy-eye`); }
  }
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.barmodel[1]({ k: 'barmodel', mode: 'group', total: 40, each: 10, groups: '?' })); await pg.waitForTimeout(250);
  await click(pg, await cen(pg, `${P} [data-p="g"] rect`)); eq(await pg.locator(`${P} [data-p^="e"]`).count(), 4, `${L}: tap the ? groups: 4 equal parts drawn`);
  await shot(pg, `B-group-${L.replace(/ /g, '-')}`);
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.bar[1]({ k: 'bar', parts: [60, 20] })); await pg.waitForTimeout(250);
  eq(await hdr(), ['80', '60', '20'], `${L}: bar: the whole is the parts' total`);
  await pg.click(`${P} .ph .x`);
}

/* ---------------- column */
async function arrowsOK(pg, sel, L) {
  const r = await pg.evaluate(sel => {
    const out = [];
    document.querySelectorAll(sel + ' [data-tip]').forEach(h => {
      const svg = h.ownerSVGElement, M = h.getScreenCTM(), vb = svg.viewBox.baseVal, P = (x, y) => { const p = svg.createSVGPoint(); p.x = x; p.y = y; const q = p.matrixTransform(M); return [q.x, q.y]; };
      const [tx, ty] = h.dataset.tip.split(',').map(Number), [dx, dy] = h.dataset.dir.split(',').map(Number), T = P(tx, ty);
      const head = h.tagName === 'polygon' ? h : h.querySelector('.cm-head, polygon');
      const pts = head.tagName === 'polygon' ? [...head.points].map(p => [p.x, p.y]) : head.getAttribute('d').match(/-?\d+(\.\d+)?/g).map(Number).reduce((a, v, i, A) => (i % 2 ? a : a.concat([[A[i], A[i + 1]]])), []);
      const far = pts.reduce((b, p) => (p[0] * dx + p[1] * dy > b[0] * dx + b[1] * dy ? p : b), pts[0]), F = P(far[0], far[1]);
      // the shaft: the path or line it ends (the jump arc before the head, the number line, the column arrow's solid line)
      let sh = h.tagName === 'polygon' ? h.previousElementSibling : h.querySelector('.cm-shaft');
      if (h.classList.contains('nl-end')) sh = svg.querySelector('.nl-line');
      let E, E0;
      if (sh.tagName === 'line') { const a = [+sh.getAttribute('x1'), +sh.getAttribute('y1')], b = [+sh.getAttribute('x2'), +sh.getAttribute('y2')]; const ab = (b[0] - a[0]) * dx + (b[1] - a[1]) * dy >= 0; E = ab ? b : a; E0 = ab ? a : b; }
      else { const n = sh.getTotalLength(), e = sh.getPointAtLength(n), e0 = sh.getPointAtLength(Math.max(0, n - 3)); E = [e.x, e.y]; E0 = [e0.x, e0.y]; }
      const td = [E[0] - E0[0], E[1] - E0[1]], tl = Math.hypot(td[0], td[1]) || 1, ang = Math.acos(Math.max(-1, Math.min(1, (td[0] * dx + td[1] * dy) / tl))) * 180 / Math.PI;
      const ahead = (tx - E[0]) * dx + (ty - E[1]) * dy, side = Math.abs((tx - E[0]) * -dy + (ty - E[1]) * dx);
      out.push({ tipErr: Math.hypot(F[0] - T[0], F[1] - T[1]), ang, ahead, side, inVB: tx >= vb.x && tx <= vb.x + vb.width && ty >= vb.y && ty <= vb.y + vb.height, cls: h.getAttribute('class') });
    });
    return out;
  }, sel);
  ok(r.length > 0, `${L}: arrowheads found (${r.length})`);
  const bad = r.filter(a => !(a.tipErr <= 1 && a.ang <= 10 && a.ahead >= 0 && a.ahead <= 20 && a.side <= 1.5 && a.inVB));
  eq(bad.slice(0, 3), [], `${L}: every arrowhead's tip is the line's end, along its tangent, inside the picture`);
}
async function cmB(pg, W, theme) {
  const k = 'column', L = `column ${W} ${theme}`, P = `.panel.wyp[data-tk="${k}"]`, cfg = { k, op: '+', a: 345, b: 278 };
  await openTool(pg, 'g2-add-2-digit-and-3-digit-numbers', k, cfg);
  ok(/345 \+ 278/.test(await pg.textContent(`${P} .ph .pt`)), `${L}: the title names the problem`);
  const s = () => S(pg, k), N = await pg.evaluate(P => document.querySelector(P)._tk._m.steps.length, P);
  eq((await s()).k, 0, `${L}: step 1`); ok(N >= 5, `${L}: ${N} steps`);
  await pg.click(`${P} [data-cm="next"]`); eq((await s()).k, 1, `${L}: Next step`);
  ok(/Ones/.test(await pg.textContent(`${P} .wy-note`)), `${L}: the caption says the step`);
  await pg.click(`${P} [data-cm="back"]`); eq((await s()).k, 0, `${L}: Back`);
  const pic = await pg.evaluate(P => { const r = document.querySelector(P + ' .wy-svg svg').getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; }, P);
  await drag(pg, [pic[0] + pic[2] * 0.85, pic[1] + pic[3] * 0.5], [pic[0] + pic[2] * 0.15, pic[1] + pic[3] * 0.5], 8); eq((await s()).k, 1, `${L}: swipe left = next step`);
  await drag(pg, [pic[0] + pic[2] * 0.15, pic[1] + pic[3] * 0.5], [pic[0] + pic[2] * 0.85, pic[1] + pic[3] * 0.5], 8); eq((await s()).k, 0, `${L}: swipe right = back`);
  await pg.click(`${P} [data-cm="back"]`, { force: true }); eq((await s()).k, 0, `${L}: Back on step 1 does nothing`);
  // tap a digit: bubble (step, hide, colour, next)
  await click(pg, await cen(pg, `${P} [data-it] .hit`)); await bubbleOK(pg, `${L}: tap a digit`);
  await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await pg.click('.wy-bub [data-a="step"]', { force: true }); ok(/this step/.test(await toast(pg, P)), `${L}: a disabled action says why`);
  await pg.click('.wy-bub [data-a="hide"]'); ok(await pg.isVisible(`${P} [data-it] .qbox`), `${L}: hide a digit (?)`);
  await pg.click('.wy-bub [data-a="col"]'); await pg.click('.wy-sw [data-c="#E53935"]'); ok(Object.values((await s()).col).includes('#E53935'), `${L}: colour a digit`);
  await pg.click('.wy-bub [data-a="next"]'); eq((await s()).k, 1, `${L}: next step from the bubble`);
  await pg.keyboard.press('Escape');
  // the place headings
  await click(pg, await cen(pg, `${P} [data-h="1"] rect`)); await bubbleOK(pg, `${L}: tap a heading`);
  await pg.click('.wy-bub [data-a="say"]'); ok(/means/.test(await pg.textContent(`${P} .wy-note`)), `${L}: the heading says what it means`);
  await pg.click('.wy-bub [data-a="col"]'); await pg.click('.wy-sw [data-c="#1E88E5"]'); eq((await s()).col.c1, '#1E88E5', `${L}: colour a place column`);
  await pg.keyboard.press('Escape');
  await magic(pg, '#43A047', await cen(pg, `${P} [data-h="0"] rect`)); eq((await s()).col.c0, '#43A047', `${L}: 🪄 colours a column`);
  await pg.click(`${P} [data-cm="next"]`); eq((await s()).col.c0, '#43A047', `${L}: the colour survives a redraw`);
  // keyboard arrows
  await pg.evaluate(P => document.querySelector(P + ' .wy-eye').focus(), P); await pg.keyboard.press('ArrowRight'); eq((await s()).k, 3, `${L}: → next step`);
  // answer field
  await pg.click(`${P} .wy-f [data-k="r"]`); eq((await pg.textContent(`${P} .wy-f [data-k="r"]`)).trim(), '623', `${L}: the answer field: 623`);
  // the numbers and the sign from the header
  await pg.click(`${P} .wy-f [data-k="a"]`); await kp(pg, '500'); { const t = await s(); eq([t.a, t.k], ['500', 0], `${L}: type a new first number (back to step 1)`); }
  await pg.click(`${P} .wy-f [data-k="o"]`); ok(await pg.isVisible('.wy-kp.choice'), `${L}: the sign: a choice list`); await pg.click('.wy-kp [data-v="-"]'); eq((await s()).op, '-', `${L}: subtract`);
  await pg.click(`${P} .wy-tb[data-t="undo"]`); await pg.click(`${P} .wy-tb[data-t="undo"]`); eq([(await s()).a, (await s()).op], ['345', '+'], `${L}: undo`);
  // manual mode: tap a square, type with the pad, check
  await pg.click(`${P} [data-mode="manual"]`); await pg.waitForTimeout(350); ok(await pg.isVisible(`${P} .cm-pad`), `${L}: Write it myself shows the digit pad`);
  const slot = await pg.evaluate(P => { const t = document.querySelector(P)._tk, m = t._m, sl = m.slots.filter(x => !x.small && m.exp[x.key]).sort((a, b) => b.c - a.c)[0]; return sl.key; }, P);
  await click(pg, await cen(pg, `${P} [data-slot="${slot}"]`)); eq((await s()).sel, slot, `${L}: tap a square selects it`);
  await pg.click(`${P} .cm-pad [data-pd="3"]`); eq((await s()).vals[slot], '3', `${L}: the pad types 3`);
  await pg.click(`${P} [data-cm="check"]`); ok(/right/.test(await toast(pg, P)), `${L}: Check marks the work`);
  await shot(pg, `B-manual-${L.replace(/ /g, '-')}`);
  await pg.click(`${P} .wy-eye`); ok((await s()).showAns, `${L}: 👁 shows the worked answer`); await pg.click(`${P} .wy-eye`);
  await pg.click(`${P} [data-mode="steps"]`);
  await pg.click(`${P} .wy-tb[data-t="reset"]`); { const t = await s(); eq([t.k, t.mode, Object.keys(t.col).length], [0, 'steps', 0], `${L}: start again`); }
  await finish(pg, k, k, cfg, L, () => pg.click(`${P} [data-cm="next"]`));
  // division: long (bring-down arrows) and short; × ; decimals; the "?9" problem says what to do
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.column[1]({ k: 'column', op: '÷', a: 72, b: 3, mode: 'steps' })); await pg.waitForTimeout(300);
  await pg.click(`${P} .wy-eye`); await arrowsOK(pg, P, `${L} 72 ÷ 3`);
  ok(/Divide/.test(await pg.textContent(`${P} .wy-note`)), `${L}: long division shows DMSB`);
  await shot(pg, `B-division-${L.replace(/ /g, '-')}`);
  await pg.click(`${P} .ph .zp`); await pg.click(`${P} .ph .zp`); await arrowsOK(pg, P, `${L} 72 ÷ 3 A+`); await pg.click(`${P} .ph .zm`); await pg.click(`${P} .ph .zm`);
  await pg.click(`${P} [data-lay="short"]`); eq((await s()).layout, 'short', `${L}: short division`);
  for (const c of [{ k, op: '×', a: '24', b: '2', mode: 'steps' }, { k, op: '−', a: 52, b: 27 }, { k, op: '+', a: '3.45', b: '1.7' }, { k, op: 'x', a: 123, b: 45, mode: 'manual' }]) {
    await pg.evaluate(c => window.AwsajPlayer.TOOLS.column[1](c), c); await pg.waitForTimeout(250);
    ok(await pg.evaluate(P => !!document.querySelector(P)._tk._m, P), `${L}: set-up ${JSON.stringify(c)} builds`);
  }
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.column[1]({ k: 'column', op: '+', a: '?9', b: '?3' })); await pg.waitForTimeout(250);
  ok(/missing digit/.test(await pg.textContent(`${P} .wy-note`)), `${L}: "?9": says to type the numbers`);
  await pg.click(`${P} .ph .x`);
}

async function partB(b) {
  for (const [W, H] of [[1920, 1080], [1366, 768]]) {
    for (const theme of ['light', 'dark']) { if (process.env.BV && process.env.BV !== W + '-' + theme) continue;
      const pg = await page(b, W, H, theme);
      for (const f of [pvB, tfB, fbB, pwB, bmB, cmB].filter(f => !process.env.BF || process.env.BF.split(',').includes(f.name))) {
        try { await f(pg, W, theme); } catch (e) { ok(false, `${f.name} ${W} ${theme}: ${String(e).slice(0, 300)}`); }
        await pg.keyboard.press('Escape').catch(() => { }); await closeAll(pg).catch(() => { });
      }
      ok(!pg.errs.length, `B ${W} ${theme}: no console errors ${pg.errs.slice(0, 3)}`);
      await pg.context().close();
    }
  }
}

/* ================================================================ C. arrows, coach marks, mount(), the old tools, before / after */
const OLDSEL = { pvchart: '.panel[data-tool="pvchart"] .tk-btns', tenframe: '#manip .tf, .piece.tf, [class*="tf"]', fractionbar: '.panel[data-tool="fractionbar"] .tk-btns', partwhole: '.panel[data-tool="partwhole"] .tk-btns', barmodel: '.panel[data-tool="barmodel"] .tk-set', column: '.panel[data-tool="column"] .tc-btns' };
const SAMPLE = { pvchart: { k: 'pvchart', cols: ['Th', 'H', 'T', 'O'], digits: 3045 }, tenframe: { k: 'tenframe', count: 8, count2: 7 }, fractionbar: { k: 'fractionbar', den: 5, shaded: 3, bars: 2 },
  partwhole: { k: 'partwhole', whole: 10, parts: [6, '?'] }, factfamily: { k: 'factfamily', whole: 8, parts: [5, 3] }, barmodel: { k: 'barmodel', mode: 'compare', bars: [{ label: 'Khalid', value: 25 }, { label: 'Mariam', value: 12 }], diff: '?' },
  column: { k: 'column', op: '÷', a: 72, b: 3, mode: 'steps' } };
async function partC(b) {
  for (const [W, H, theme] of [[1920, 1080, 'light'], [1366, 768, 'dark']]) {
    const L = `C ${W} ${theme}`;
    const pg = await page(b, W, H, theme, { tips: true });
    await go(pg, 'g2-add-10s-across-a-100', 2);
    // the number line's arrowheads (wave 0, fixed here): line ends and jumps, at A+ and A−
    await pg.evaluate(() => window.AwsajPlayer.TOOLS.numberline[1]({ k: 'numberline', from: 0, to: 100, step: 10, jumps: [[20, 50, '+30'], [50, 40, '−10'], [40, 90, '+50']] })); await pg.waitForTimeout(800);
    await pg.click('.wy-coach [data-c="skip"]').catch(() => { });
    await pg.click('.panel.wyp .wy-eye');
    const NP = '.panel.wyp[data-tk="numberline"]';
    await arrowsOK(pg, NP, `${L} number line`);
    await pg.click(`${NP} .ph .zp`); await pg.click(`${NP} .ph .zp`); await arrowsOK(pg, NP, `${L} number line A+`);
    await pg.click(`${NP} .ph .zm`); await pg.click(`${NP} .ph .zm`); await pg.click(`${NP} .ph .zm`); await arrowsOK(pg, NP, `${L} number line A−`);
    await pg.evaluate(NP => { const p = document.querySelector(NP); p.style.width = '520px'; }, NP); await pg.waitForTimeout(250); await arrowsOK(pg, NP, `${L} number line narrow`);
    if (SHOTS) await pg.locator(NP).screenshot({ path: OUT + `C-arrows-numberline-${W}-${theme}.jpg`, type: 'jpeg', quality: 80 });
    await closeAll(pg);
    // coach marks: 3 tips, one at a time, the first on the tool's main part
    await pg.evaluate(() => window.AwsajPlayer.TOOLS.tenframe[1]({ k: 'tenframe', count: 4 })); await pg.waitForTimeout(900);
    ok(await pg.isVisible('.wy-coach'), `${L}: tenframe: first-time tip shows`); ok(/Tip 1 of 3/.test(await pg.textContent('.wy-coach').catch(() => '')), `${L}: tip 1 of 3`);
    const ring = await pg.evaluate(() => { const r = document.querySelector('.wy-ring').getBoundingClientRect(), c = document.querySelector('.wy-coach').getBoundingClientRect(); return Math.max(0, Math.min(r.right, c.right) - Math.max(r.left, c.left)) * Math.max(0, Math.min(r.bottom, c.bottom) - Math.max(r.top, c.top)); });
    ok(ring === 0, `${L}: the tip never covers what it points at (${ring})`);
    await shot(pg, `C-coach-tenframe-${W}-${theme}`);
    await pg.click('.wy-coach [data-c="ok"]'); await pg.click('.wy-coach [data-c="ok"]'); ok(/Tip 3 of 3/.test(await pg.textContent('.wy-coach')), `${L}: tip 3 (the ? button)`);
    await pg.click('.wy-coach [data-c="ok"]'); ok(await pg.isHidden('.wy-coach'), `${L}: Got it closes the tips`);
    await closeAll(pg);
    for (const k of ['pvchart', 'fractionbar', 'partwhole', 'barmodel', 'column']) {
      await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, SAMPLE[k]]); await pg.waitForTimeout(900);
      const n = await pg.evaluate(() => { const c = document.querySelector('.wy-coach'); return c ? c.textContent : ''; });
      ok(/Tip 1 of 3/.test(n), `${L}: ${k}: first-time tip`);
      for (let i = 0; i < 3; i++) await pg.click('.wy-coach [data-c="ok"]').catch(() => { });
      ok(await pg.isHidden('.wy-coach'), `${L}: ${k}: tips done`);
      await closeAll(pg);
    }
    // mount(container): the A+ layout
    const m = await pg.evaluate(async S => {
      const out = {}, frame = () => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
      for (const k of ['pvchart', 'tenframe', 'fractionbar', 'partwhole', 'barmodel', 'column']) {
        const box = document.createElement('div'); box.style.cssText = 'position:fixed;left:10px;top:70px;width:560px;height:520px;z-index:999;display:flex;flex-direction:column'; document.body.appendChild(box);
        const ctx = window.AwsajTK.mount(k, box, S[k], { chrome: true }); await frame();
        const r = box.querySelector('.wy-svg svg').getBoundingClientRect();
        out[k] = { r: [r.left, r.top, r.right, r.bottom].map(Math.round), svg: r.width > 50 && r.right <= 571 && r.bottom <= 591, bar: !!box.querySelector('.wy-mbar .wyhelp'), place: window.AwsajTK.place(k), parts: !!ctx.partAt(box.querySelector(ctx.def.parts.split(',')[0])) || k === 'tenframe' || k === 'column' };
        ctx.destroy(); box.remove();
      }
      return out;
    }, SAMPLE);
    for (const k of Object.keys(m)) ok(m[k].svg && m[k].bar && m[k].place, `${L}: mount ${k} in a box ${JSON.stringify(m[k])}`);
    eq([m.pvchart.place, m.tenframe.place, m.fractionbar.place, m.partwhole.place, m.barmodel.place, m.column.place], ['tab', 'tab', 'band', 'tab', 'band', 'split'], `${L}: places from TOOL_AUDIT (a 4-column chart is a tab; 6+ columns a band)`);
    ok(!pg.errs.length, `${L}: no console errors ${pg.errs.slice(0, 3)}`);
    // New tools off: the old tools open (the before shots), then on again (the after shots)
    for (const on of [0, 1]) {
      await pg.evaluate(on => window.AwsajTK.setBeta(on), on);
      for (const k of Object.keys(SAMPLE)) {
        await closeAll(pg); await pg.evaluate(() => document.querySelectorAll('#manip > *').forEach(x => x.remove())).catch(() => { });
        await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, SAMPLE[k]]); await pg.waitForTimeout(450);
        const wy = await pg.evaluate(() => !!document.querySelector('.panel.wyp'));
        if (!on) ok(!wy, `${L}: New tools off: the old ${k} opens`); else ok(wy, `${L}: New tools on: the kit ${k} opens`);
        if (SHOTS && W === 1920) {
          const panel = pg.locator(on ? '.panel.wyp' : '.panel').first();
          if (await panel.count()) await panel.screenshot({ path: OUT + `${on ? 'after' : 'before'}-${k}.jpg`, type: 'jpeg', quality: 80 }).catch(() => { });
          else await shot(pg, `before-${k}`);
        }
      }
      await closeAll(pg);
    }
    await pg.context().close();
  }
}

(async () => {
  const b = await chromium.launch();
  if (ONLY.includes('A')) await partA(b);
  if (ONLY.includes('B')) await partB(b);
  if (ONLY.includes('C')) await partC(b);
  await b.close();
  console.log(`tools_w1a: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
