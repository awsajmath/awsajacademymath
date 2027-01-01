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
   ONLY=A,C picks parts.. Exit 1 on any failure. */
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path'), fs = require('fs');
const argv = process.argv.slice(2), SHOTS = argv.includes('--shots');
const PORT = argv.find(a => /^\d+$/.test(a)) || 8770, BASE = `http://localhost:${PORT}`;
const OUT = path.join(__dirname, '..', 'qa', 'tools-w1') + '/';
if (SHOTS) fs.mkdirSync(OUT, { recursive: true });
const ONLY = (process.env.ONLY || 'A,C').split(',');
const LESSONS = {
  pvchart: ['k-compare-any-two-numbers', 'g2-add-10s-across-a-100', 'g3-compare-decimals', 'g4-10-100-1000-10000-100000-more-or-less'],
  tenframe: ['pk-1-more', 'k-1-more-1-less', 'g1-10-more-10-less', 'g1-fact-families-addition-and-subtraction-bonds-within-20'],
  fractionbar: ['k-describe-turns', 'g3-understand-improper-fractions', 'g4-add-fractions-with-total-greater-than-1', 'g5-add-and-subtract-any-two-fractions'],
  partwhole: ['k-number-bonds-within-10', 'g1-count-money-pounds-and-pence', 'g1-introduction-to-parts-and-whole', 'g2-add-1s-across-a-10'],
  factfamily: ['k-fact-families-the-eight-facts', 'g2-inverse-operations', 'g3-7-times-table-and-division-facts'],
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

/* Part B (one lesson per tool, by hand: the tool's own header with its keypad, steppers and bubbles) is taken out, 30 Dec 2026: the tools have
   the touch frame now, with no keypad and no bubble. tools_touch_test.js, tool_window_test.js and the tryit_*_test.js files use them by hand. */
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
/* ================================================================ C. arrows, coach marks, mount(), the old tools, before / after */
const OLDSEL = { pvchart: '.panel[data-tool="pvchart"] .tk-btns', tenframe: '#manip .tf, .piece.tf, [class*="tf"]', fractionbar: '.panel[data-tool="fractionbar"] .tk-btns', partwhole: '.panel[data-tool="partwhole"] .tk-btns', barmodel: '.panel[data-tool="barmodel"] .tk-set', column: '.panel[data-tool="column"] .tc-btns' };
const SAMPLE = { pvchart: { k: 'pvchart', cols: ['Th', 'H', 'T', 'O'], digits: 3045 }, tenframe: { k: 'tenframe', count: 8, count2: 7 }, fractionbar: { k: 'fractionbar', den: 5, shaded: 3, bars: 2 },
  partwhole: { k: 'partwhole', whole: 10, parts: [6, '?'] }, factfamily: { k: 'factfamily', whole: 8, parts: [5, 3] }, barmodel: { k: 'barmodel', mode: 'compare', bars: [{ label: 'Khalid', value: 25 }, { label: 'Mariam', value: 12 }], diff: '?' },
  column: { k: 'column', op: '÷', a: 72, b: 3, mode: 'steps' } };
// the tips show only when asked for (the ? help's "Show the tips"; Tim, 6 Dec: no tips pop up by themselves)
const askTips = async (pg, L) => { ok(await pg.evaluate(() => !document.querySelector('.wy-coach')), `${L}: no tip pops up by itself`); await pg.evaluate(() => window.AwsajTK.live().filter(c => c.root.isConnected).pop().coach(true)); await pg.waitForTimeout(150); };
// a button of the tool that this layout keeps out of sight (its place is taken by the top bar) is pressed all the same
const press = (pg, sel) => pg.evaluate(s => document.querySelector(s).click(), sel);
async function partC(b) {
  for (const [W, H, theme] of [[1920, 1080, 'light'], [1366, 768, 'dark']]) {
    const L = `C ${W} ${theme}`;
    const pg = await page(b, W, H, theme, { tips: true });
    await go(pg, 'g2-add-10s-across-a-100', 2);
    // the number line's arrowheads (wave 0, fixed here): line ends and jumps, at A+ and A−
    await pg.evaluate(() => window.AwsajPlayer.TOOLS.numberline[1]({ k: 'numberline', from: 0, to: 100, step: 10, jumps: [[20, 50, '+30'], [50, 40, '−10'], [40, 90, '+50']] })); await pg.waitForTimeout(800);
    await press(pg, '.panel.wyp .wy-eye');
    const NP = '.panel.wyp[data-tk="numberline"]';
    await arrowsOK(pg, NP, `${L} number line`);
    await press(pg, `${NP} .ph .zp`); await press(pg, `${NP} .ph .zp`); await arrowsOK(pg, NP, `${L} number line A+`);
    await press(pg, `${NP} .ph .zm`); await press(pg, `${NP} .ph .zm`); await press(pg, `${NP} .ph .zm`); await arrowsOK(pg, NP, `${L} number line A−`);
    await pg.evaluate(NP => { const p = document.querySelector(NP); p.style.width = '520px'; }, NP); await pg.waitForTimeout(250); await arrowsOK(pg, NP, `${L} number line narrow`);
    if (SHOTS) await pg.locator(NP).screenshot({ path: OUT + `C-arrows-numberline-${W}-${theme}.jpg`, type: 'jpeg', quality: 80 });
    await closeAll(pg);
    // coach marks: 3 tips, one at a time, the first on the tool's main part
    await pg.evaluate(() => window.AwsajPlayer.TOOLS.tenframe[1]({ k: 'tenframe', count: 4 })); await pg.waitForTimeout(900); await askTips(pg, `${L}: tenframe`);
    ok(await pg.isVisible('.wy-coach'), `${L}: tenframe: first-time tip shows`); ok(/Tip 1 of 3/.test(await pg.textContent('.wy-coach').catch(() => '')), `${L}: tip 1 of 3`);
    const ring = await pg.evaluate(() => { const r = document.querySelector('.wy-ring').getBoundingClientRect(), c = document.querySelector('.wy-coach').getBoundingClientRect(); return Math.max(0, Math.min(r.right, c.right) - Math.max(r.left, c.left)) * Math.max(0, Math.min(r.bottom, c.bottom) - Math.max(r.top, c.top)); });
    ok(ring === 0, `${L}: the tip never covers what it points at (${ring})`);
    await shot(pg, `C-coach-tenframe-${W}-${theme}`);
    await pg.click('.wy-coach [data-c="ok"]'); ok(/Tip 2 of 3/.test(await pg.textContent('.wy-coach').catch(() => '')), `${L}: tip 2`);
    for (let i = 0; i < 2 && await pg.isVisible('.wy-coach'); i++) await pg.click('.wy-coach [data-c="ok"]');      // the third tip points at the ? button: it is left out where the tool's bar has no room for that button
    ok(await pg.isHidden('.wy-coach'), `${L}: Got it closes the tips`);
    await closeAll(pg);
    for (const k of ['pvchart', 'fractionbar', 'partwhole', 'barmodel', 'column']) {
      await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, SAMPLE[k]]); await pg.waitForTimeout(900); await askTips(pg, `${L}: ${k}`);
      const n = await pg.evaluate(() => { const c = document.querySelector('.wy-coach'); return c ? c.textContent : ''; });
      ok(!n || /Tip [12] of [23]/.test(n), `${L}: ${k}: the first tip that has a place to point at`);      // no tip: what they point at is not on the screen
      for (let i = 0; i < 3 && await pg.isVisible('.wy-coach'); i++) await pg.click('.wy-coach [data-c="ok"]').catch(() => { });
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
        out[k] = { r: [r.left, r.top, r.right, r.bottom].map(Math.round), svg: r.width > 50 && r.right <= 571 && r.bottom <= 591, bar: !!box.querySelector('.wyhelp, .wy-gear'), place: window.AwsajTK.place(k), parts: !!ctx.partAt(box.querySelector(ctx.def.parts.split(',')[0])) || k === 'tenframe' || k === 'column' };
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
  if (ONLY.includes('C')) await partC(b);
  await b.close();
  console.log(`tools_w1a: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
