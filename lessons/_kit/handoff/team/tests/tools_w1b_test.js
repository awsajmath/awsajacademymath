/* Wave 1 part B tool kit checks: multchart, array, equalgroups, shapes2d on the "Touch + Context" kit (lessons/player/tk).
     node lessons/_kit/handoff/team/tests/tools_w1b_test.js PORT [--shots]     (serve the repo root: python3 -m http.server PORT)
   A. Real lessons (at least 3 per tool, PK-G5) that name the tool in their best, support or Tools rows, at 1920x1080 (light)
      and 1366x768 (dark): the guide's button opens the kit window loaded with the problem's values; no console errors; no page
      horizontal scroll; the problem keeps its place and size; every control is at least 44 px; the window is on screen.
   K. Every set-up key the lessons use (scanned from lessons/_kit/defs and the rendered lessons) opens with the right values.
   B. One lesson per tool, 1920 light and 1366 dark: every gesture and its bubble action (same state), hints, why-disabled
      toasts, header ? -> shown -> keypad / choice, 👁, undo, start again, help + Show me, A− / A+, ink, keyboard, recolour by
      bubble and by the 🪄 pen (survives a redraw), reopen keeps ink / ✕ clears it, remembered after a reload, 💬 feedback,
      dock / float; the "read down" arrow of the chart: tip at the end of its line, pointing down, at several sizes and zooms.
   C. ⚙ New tools (beta) off = the old tools; mount() in a box; before / after screenshots (old tool, kit tool).
   ONLY=A,K,B,C picks parts; BV=1366-dark one size of part B; BF=multB one tool.
   Screenshots (jpg) with --shots: lessons/_kit/handoff/team/qa/tools-w1/. Exit 1 on any failure. */
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path'), fs = require('fs');
const argv = process.argv.slice(2), SHOTS = argv.includes('--shots');
const PORT = argv.find(a => /^\d+$/.test(a)) || 8770, BASE = `http://localhost:${PORT}`;
const OUT = path.join(__dirname, '..', 'qa', 'tools-w1') + '/';
if (SHOTS) fs.mkdirSync(OUT, { recursive: true });
const ONLY = (process.env.ONLY || 'A,K,B,C').split(',');
const LESSONS = [
  'pk-explore-sharing', 'pk-compare-circles-and-triangles', 'k-make-arrays', 'k-make-equal-groups-sharing', 'k-make-equal-groups-grouping',
  'g1-the-5-times-table', 'g1-multiplication-sentences', 'g1-add-equal-groups', 'g2-draw-polygons', 'g3-7-times-table-and-division-facts',
  'g3-6-times-table-and-division-facts', 'g3-12-times-table-and-division-facts', 'g4-calculate-a-fraction-of-a-quantity', 'g5-classify-two-dimensional-figures-in-a-hierarchy'];
const KEYS = ['multchart', 'array', 'equalgroups', 'shapes2d'];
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


// loaded values: the state matches the problem's set-up (checked in the page, with the tool's own name reading)
const loaded = (pg, k, cfg) => pg.evaluate(([k, cfg]) => {
  const t0 = document.querySelector(`.panel.wyp[data-tk="${k}"]`);
  if (t0 && t0._tk && t0._tk.dplan) return true;      // it opened on the problem's own Show me plan: its numbers and its end are checked in every lesson by lessons/_kit/tool_check.js
  const p = t0, t = p._tk, s = t.s, d = t.def;
  const n = v => typeof v === 'number' ? v : parseFloat(String(v).replace(/,/g, '')), q = v => typeof v === 'string' && v.trim() === '?';
  if (k === 'multchart') {
    const N = cfg.upTo != null ? Math.min(20, Math.max(1, Math.round(n(cfg.upTo)))) : 12, hit = cfg.hit != null ? [].concat(cfg.hit).map(n) : [];
    if (s.N !== N) return false;
    if (hit.length >= 2) return !!s.hit && s.hit[0] === hit[0] && s.hit[1] === hit[1];
    if (cfg.col && cfg.row) return !!s.hit && s.hit[0] === n(cfg.row) && s.hit[1] === n(cfg.col);
    return (!cfg.col || s.hc === n(cfg.col)) && (!cfg.row || s.hr === n(cfg.row));
  }
  if (k === 'array') {
    const r = q(cfg.rows) ? n(cfg.total) / n(cfg.cols) : n(cfg.rows), c = q(cfg.cols) ? n(cfg.total) / n(cfg.rows) : n(cfg.cols), sp = n(cfg.split || 0);
    return s.r === Math.min(30, Math.round(r)) && s.c === Math.min(30, Math.round(c)) && s.split === (sp > 0 && sp < s.c ? sp : 0) && !!s.rev.r === !q(cfg.rows) && !!s.rev.c === !q(cfg.cols);
  }
  if (k === 'equalgroups') {
    const items = s.items.length, G = n(cfg.groups), E = n(cfg.each), T = n(cfg.total), R = cfg.remainder != null ? n(cfg.remainder) : 0;
    if (q(cfg.groups)) return s.mode === 'group' && items === T;
    if (q(cfg.each)) return s.mode === 'share' && s.G === G && items === T;
    return s.mode === 'show' && s.G === G && d.counts(s).every(x => x === E) && items === (Number.isFinite(T) ? Math.max(T, G * E) : G * E + R);
  }
  if (k === 'shapes2d') {
    const list = cfg.shapes != null ? [].concat(cfg.shapes) : cfg.shape != null ? [cfg.shape] : [];
    const keys = list.map(x => d.keyOf(x && typeof x === 'object' ? (x.name || x.shape) : x)).filter(Boolean).slice(0, 8);
    const show = (cfg.show || []).map(x => String(x).toLowerCase());
    return s.shapes.length === keys.length && s.shapes.every((sh, i) => sh.n === keys[i]) && (!show.includes('sides') || s.shapes.every(sh => sh.sm.length === d.geom(sh.n, sh.reg).sides.length)) && s.hideNames === !!cfg.hideNames;
  }
  return false;
}, [k, cfg]);
const brief = (pg, k) => pg.evaluate(k => { const s = document.querySelector(`.panel.wyp[data-tk="${k}"]`)._tk.s;
  return k === 'multchart' ? { N: s.N, hit: s.hit, hc: s.hc, hr: s.hr } : k === 'array' ? { r: s.r, c: s.c, split: s.split } : k === 'equalgroups' ? { G: s.G, n: s.items.length, mode: s.mode } : { shapes: s.shapes.map(x => x.n) }; }, k);
const SEEN = {};
/* ================================================================ A. real lessons: open from the guide */
const ALIAS = { array: ['grid'] };      // the dots of an array open in the Area model grid when the problem splits it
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
        const info = await pg.evaluate(k => { const p = document.querySelector(`.panel[data-tool="${k}"], .panel.wyp[data-tk="${k}"]`); return p ? { wy: p.classList.contains('wyp'), cfg: p._tool && p._tool.cfg, tk: p.dataset.tk } : null; }, k);
        ok(info && info.wy && (info.tk === k || !!ALIAS[k] && ALIAS[k].includes(info.tk)), `${L}: opened the kit window (${how}) ${JSON.stringify(info)}`);
        if (!info || !info.wy || info.tk !== k) continue;
        SEEN[k + W] = (SEEN[k + W] || 0) + 1;
        const cfg = await pg.evaluate(k => document.querySelector(`.panel.wyp[data-tk="${k}"]`)._tk.cfg, k);
        ok(await loaded(pg, k, cfg), `${L}: values loaded from the problem ${JSON.stringify(cfg)} -> ${JSON.stringify(await brief(pg, k))}`);
        const lay = await layout(pg, `.panel.wyp[data-tk="${k}"]`);
        ok(lay.on, `${L}: window on screen`); ok(!lay.hscroll, `${L}: no page horizontal scroll`); ok(!lay.small.length, `${L}: controls >= 44 px ${JSON.stringify(lay.small)}`);
        const r1 = await probRect(pg);
        const inA = await pg.evaluate(() => document.documentElement.classList.contains('aplus'));      // A+: the slide gets smaller and the tool sits beside it
        const tr = inA && await pg.evaluate(k => { const q = document.querySelector(`.panel.wyp[data-tk="${k}"]`).getBoundingClientRect(); return { l: q.left, t: q.top, r: q.right, b: q.bottom }; }, k);
        if (inA) ok(r1.r <= tr.l + 1 || tr.r <= r1.l + 1 || r1.b <= tr.t + 1 || tr.b <= r1.t + 1, `${L}: the tool covers the problem ${JSON.stringify([r1, tr])}`);
        else ok(r1.l === r0.l && r1.t === r0.t && r1.r === r0.r && r1.b === r0.b, `${L}: the problem kept its place and size ${JSON.stringify([r0, r1])}`);
        ok(r1.l >= 0 && r1.t >= 0 && r1.r <= W && r1.b <= H, `${L}: the problem is on screen`);
        const cov = await pg.evaluate(([k, pr]) => { const q = document.querySelector(`.panel.wyp[data-tk="${k}"]`).getBoundingClientRect();
          const ov = Math.max(0, Math.min(q.right, pr.r) - Math.max(q.left, pr.l)) * Math.max(0, Math.min(q.bottom, pr.b) - Math.max(q.top, pr.t));
          const room = Math.max(innerWidth - 4 - pr.r, pr.l - 4) >= 430 || Math.max(innerHeight - 68 - pr.b, pr.t - 60) >= 400; return { ov, room }; }, [k, r1]);
        ok(!r1.picked || !cov.room || cov.ov === 0, `${L}: the picked problem stays fully visible ${JSON.stringify(cov)}`);
        if (SHOTS && ((W === 1920 && /^(g3-7|g1-multiplication|g1-add-equal|g2-draw)/.test(slug)) || (W === 1366 && /^(g3-12|k-make-arrays|pk-explore-sharing|g5-classify)/.test(slug)))) await shot(pg, `A-${W}-${theme}-${slug}-${k}`);
        await pg.evaluate(() => document.querySelectorAll('.panel').forEach(p => { const x = p.querySelector('.ph .x'); if (x) x.click(); else p.remove(); }));
      }
    }
    KEYS.forEach(k => ok((SEEN[k + W] || 0) >= 3, `A ${W}: ${k} opened from at least 3 real lessons (${SEEN[k + W] || 0})`));
    ok(!pg.errs.length, `A ${W}: no console errors ${pg.errs.slice(0, 3)}`);
    await pg.context().close();
  }
}

/* ================================================================ K. every set-up key the lessons use */
const KCASES = [
  ['multchart', { k: 'multchart', col: 6 }], ['multchart', { k: 'multchart', hit: [7, 8] }], ['multchart', { k: 'multchart', row: 4 }],
  ['multchart', { k: 'multchart', col: 3, row: 5 }], ['multchart', { k: 'multchart', upTo: 10, col: 4 }], ['multchart', { k: 'multchart', upTo: 12, hit: [12, 12] }],
  ['multchart', { k: 'multchart', upTo: 20, hit: ['9', '6'] }],
  ['array', { k: 'array', rows: 3, cols: 4, showTotal: true }], ['array', { k: 'array', rows: 6, cols: 7, split: 5, showTotal: true }],
  ['array', { k: 'array', rows: '?', cols: 4, total: 12 }], ['array', { k: 'array', rows: 2, cols: '?', total: 10 }], ['array', { k: 'array', rows: 4, cols: 10, split: 10 }],
  ['array', { k: 'array', rows: 7, cols: 10, label: 'Array: 7 rows of 10, take 1 from each', showTotal: false }],
  ['equalgroups', { k: 'equalgroups', groups: 4, each: 2, total: 8, item: 'counters' }], ['equalgroups', { k: 'equalgroups', groups: 3, each: 5 }],
  ['equalgroups', { k: 'equalgroups', groups: 2, each: 5, total: '?', answer: 10 }], ['equalgroups', { k: 'equalgroups', groups: '?', each: 3, total: 12, item: 'apples' }],
  ['equalgroups', { k: 'equalgroups', groups: 4, each: '?', total: 14, remainder: 2, item: 'sweets' }], ['equalgroups', { k: 'equalgroups', groups: 3, each: 4, total: 14, remainder: 2 }],
  ['equalgroups', { k: 'equalgroups', groups: 7, each: 3, label: 'Mo: 7 packets of 3' }],
  ['shapes2d', { k: 'shapes2d', shapes: ['circle', 'triangle', 'square'] }], ['shapes2d', { k: 'shapes2d', shape: 'hexagon', show: ['sides', 'vertices'] }],
  ['shapes2d', { k: 'shapes2d', shapes: ['square', 'rectangle'], show: ['symmetry'] }], ['shapes2d', { k: 'shapes2d', shapes: ['right triangle', 'kite', 'trapezoid', 'rhombus'], show: ['sides', 'angles'] }],
  ['shapes2d', { k: 'shapes2d', shapes: [{ name: 'square', rotate: 45 }, { name: 'triangle', rotate: 180 }], hideNames: true }],
  ['shapes2d', { k: 'shapes2d', shapes: [{ name: 'hexagon', regular: false }, { name: 'pentagon', regular: true, rotate: 30 }], show: ['vertices'] }],
  ['shapes2d', { k: 'shapes2d', shapes: ['isosceles triangle', 'equilateral triangle', 'scalene triangle', 'equilateral', 'regular octagon', 'parallelogram', 'oval', 'semicircle'] }],
  ['shapes2d', { k: 'shapes2d', shapes: ['star', 'quadrilateral', 'house', 'regular hexagon', 'regular pentagon'], show: ['sides'] }],
  ['shapes2d', { k: 'shapes2d', shapes: ['triangle'], rotate: 45 }],
];
async function partK(b) {
  const pg = await page(b, 1366, 768, 'light');
  await go(pg, 'g2-draw-polygons', 1);
  for (const [k, cfg] of KCASES) {
    await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, cfg]); await pg.waitForTimeout(150);
    const L = `K ${JSON.stringify(cfg)}`;
    ok(await pg.evaluate(k => !!document.querySelector(`.panel.wyp[data-tk="${k}"]`), k), `${L}: opens the kit tool`);
    ok(await loaded(pg, k, cfg), `${L}: values ${JSON.stringify(await brief(pg, k))}`);
    if (cfg.label) ok(new RegExp(cfg.label.slice(0, 8)).test(await pg.textContent(`.panel.wyp[data-tk="${k}"] .ph .pt`)), `${L}: the label is the window title`);
    if (cfg.showTotal === false) ok(await pg.evaluate(() => !document.querySelector('.panel.wyp[data-tk="array"] .wy-f [data-k="t"]')), `${L}: showTotal false leaves out the total`);
    if (cfg.rotate || (cfg.shapes && cfg.shapes[0] && cfg.shapes[0].rotate)) ok(await pg.evaluate(() => document.querySelector('.panel.wyp[data-tk="shapes2d"]')._tk.s.shapes[0].rot > 0), `${L}: rotate turns the shape`);
    if (cfg.hideNames) ok(await pg.evaluate(() => document.querySelectorAll('.panel.wyp[data-tk="shapes2d"] [data-q]').length === 2), `${L}: hideNames shows ? names`);
    if (k === 'shapes2d' && /star/.test(JSON.stringify(cfg))) ok(await pg.evaluate(() => { const t = document.querySelector('.panel.wyp[data-tk="shapes2d"]')._tk; return t.s.shapes.length === 5 && t.def.geom('star').info.sides === '10' && t.def.geom('scalene triangle').info.sym === '0' && t.def.geom('isosceles triangle').info.sym === '1' && t.def.geom('kite').info.sym === '1'; }), `${L}: star, quadrilateral, house; correct counts`);
    if (k === 'equalgroups' && cfg.answer != null) { await pg.click('.panel.wyp[data-tk="equalgroups"] .wy-f [data-k="t"]'); ok((await pg.textContent('.panel.wyp[data-tk="equalgroups"] .wy-f [data-k="t"]')).trim() === String(cfg.answer), `${L}: total ? shows the answer`); }
    if (k === 'equalgroups' && cfg.remainder != null) { await pg.click('.panel.wyp[data-tk="equalgroups"] .wy-f [data-k="r"]'); ok((await pg.textContent('.panel.wyp[data-tk="equalgroups"] .wy-f [data-k="r"]')).trim() === String(cfg.remainder), `${L}: left over ? shows the remainder`); }
    const lay = await layout(pg, `.panel.wyp[data-tk="${k}"]`); ok(lay.on && !lay.hscroll && !lay.small.length, `${L}: layout ${JSON.stringify(lay)}`);
    if (SHOTS && /star|hideNames|"split":5|remainder":2,"item|upTo":20/.test(JSON.stringify(cfg))) await shot(pg, `K-${k}-${KCASES.findIndex(x => x[1] === cfg)}`);
    await pg.evaluate(k => { const p = document.querySelector(`.panel.wyp[data-tk="${k}"]`); if (p) p.querySelector('.ph .x').click(); }, k);
  }
  ok(!pg.errs.length, `K: no console errors ${pg.errs.slice(0, 3)}`);
  await pg.context().close();
}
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


/* ================================================================ B. one lesson per tool: the whole design system */
const T = (pg, k) => `.panel.wyp[data-tk="${k}"]`;
const call = (pg, k, fn, ...a) => pg.evaluate(([k, fn, a]) => { const t = document.querySelector(`.panel.wyp[data-tk="${k}"]`)._tk; return t.def[fn](t, ...a); }, [k, fn, a]);
const toast = (pg, k) => pg.textContent(`${T(pg, k)} .wy-toast`).catch(() => '');
const bubN = async (pg, L) => { const n = await pg.locator('.wy-bub .wy-act').count(); ok(n >= 2 && n <= 4, `${L}: 2-4 actions (${n})`); eq(await pg.locator('.wy-bub .wy-act small').count(), n, `${L}: every action has a hint`); };
const magic = async (pg, c, p) => { await pg.evaluate(c => { window.AwsajMagic.setColor(c); if (window.AwsajMagic.mode() !== 'color') window.AwsajMagic.set('color'); }, c); await pg.waitForTimeout(150); await click(pg, typeof p === 'function' ? await p() : p); await pg.evaluate(() => window.AwsajMagic.off()); };
async function openOn(pg, slug, k, cfg) {
  await pg.goto(`${BASE}/lessons/${slug}/index.html`); await pg.waitForTimeout(300);
  const i = await findSlide(pg, k); await go(pg, slug, Math.max(0, i));
  await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, cfg]); await pg.waitForTimeout(400);
}
async function finish(pg, k, cfg, L, remember) {
  const P = T(pg, k);
  const lay = await layout(pg, P); ok(lay.on && !lay.hscroll && !lay.small.length, `${L}: layout ${JSON.stringify(lay)}`);
  await common(pg, k, L);
  await reopenInk(pg, k, cfg, L);
  // remembered after a reload (this lesson + problem)
  await remember(); await pg.waitForTimeout(300);
  const before = JSON.stringify(await brief(pg, k));
  await pg.reload(); await pg.waitForTimeout(800); await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, cfg]); await pg.waitForTimeout(300);
  eq(JSON.stringify(await brief(pg, k)), before, `${L}: the class's moves are remembered for this problem after a reload`);
  await feedbackCheck(pg, k, L);
  await dockCheck(pg, k, L);
  await pg.click(`${P} .ph .x`);
}
// the frames: the read-down frame goes round column c from its header to the row, the read-across frame round row r; both on view
async function arrowCheck(pg, L) {
  const a = await pg.evaluate(() => {
    const q = s => document.querySelector('.panel.wyp[data-tk="multchart"] ' + s), g = q('.mc-line[data-id^="lc"]'); if (!g) return null;
    const c = g.dataset.id.slice(2), lr = q('.mc-line[data-id^="lr"]'), r = lr ? lr.dataset.id.slice(2) : 12, R = e => e.getBoundingClientRect(), near = (x, y) => Math.abs(x - y) <= 4;
    const f = R(g), hd = R(q(`[data-id="h0_${c}"] rect`)), end = R(q(`[data-id="c${r}_${c}"] rect`)), sr = R(g.ownerSVGElement), host = R(g.closest('.wy-host'));
    return { column: near(f.left, hd.left) && near(f.right, hd.right), top: near(f.top, hd.top), end: near(f.bottom, end.bottom), inView: f.bottom <= Math.min(sr.bottom, host.bottom) + 1 && f.top >= sr.top - 1 };
  });
  ok(a && a.column && a.top && a.end && a.inView, `${L}: the read-down frame goes from the column's header to the row, on view ${JSON.stringify(a)}`);
}

async function multB(pg, W, theme) {
  const k = 'multchart', L = `multchart ${W} ${theme}`, P = T(pg, k), slug = 'g3-7-times-table-and-division-facts', cfg = { k, hit: [7, 8] };
  await openOn(pg, slug, k, cfg);
  const st = () => brief(pg, k), cell = (r, c) => call(pg, k, 'cellC', r, c);
  eq(await st(), { N: 12, hit: [7, 8], hc: 0, hr: 0 }, `${L}: opens with the problem's fact 7 × 8`);
  const hdr = () => pg.evaluate(P => [...document.querySelectorAll(P + ' .wy-f button')].map(b => b.textContent.trim()), P);
  eq(await hdr(), ['7', '8', '?'], `${L}: header row 7, column 8, the product ?`);
  await arrowCheck(pg, `${L} start`);
  // tap a number: bubble; show the fact (parity with the drag from ×); disabled again says why
  await click(pg, await cell(3, 4)); eq(await bubTitle(pg), '3 × 4', `${L}: tap 3 × 4 opens its bubble`); await bubN(pg, L);
  await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await pg.click('.wy-bub [data-a="fact"]'); eq((await st()).hit, [3, 4], `${L}: bubble: show the fact 3 × 4`);
  await pg.click('.wy-bub [data-a="fact"]', { force: true }); ok(/already/.test(await toast(pg, k)), `${L}: a disabled action says why`);
  await pg.click('.wy-bub [data-a="colm"]'); eq(await st(), { N: 12, hit: null, hc: 4, hr: 0 }, `${L}: bubble: show its column`);
  await pg.click('.wy-bub [data-a="hide"]'); ok((await S(pg, k)).hid['3_4'], `${L}: bubble: hide this number`);
  await pg.click('.wy-bub [data-a="col"]'); await pg.click('.wy-sw [data-c="#FB8C00"]'); eq((await S(pg, k)).col['3_4'], '#FB8C00', `${L}: bubble: colour a number`);
  await pg.keyboard.press('Escape');
  await click(pg, await cell(3, 4)); ok(!(await S(pg, k)).hid['3_4'] && /12/.test(await toast(pg, k)), `${L}: tap a hidden ? shows it`);
  await pg.keyboard.press('Escape');
  // gestures: drag down a column, along a row, from × to a number
  await drag(pg, await cell(0, 6), await cell(9, 6)); eq(await st(), { N: 12, hit: null, hc: 6, hr: 0 }, `${L}: drag down column 6 lights it`);
  ok(/6, 12, 18/.test(await pg.textContent(`${P} .wy-note`)), `${L}: the note reads down the column`);
  await arrowCheck(pg, `${L} column`);
  await drag(pg, await cell(5, 0), await cell(5, 9)); eq(await st(), { N: 12, hit: null, hc: 0, hr: 5 }, `${L}: drag along row 5 lights it`);
  await drag(pg, await cell(0, 0), await cell(6, 7)); eq((await st()).hit, [6, 7], `${L}: drag from × to 6 × 7 shows the fact`);
  // headings: column bubble (highlight, hide, colour the column)
  await click(pg, await cell(0, 5)); eq(await bubTitle(pg), 'Column 5', `${L}: tap a top number: column bubble`); await bubN(pg, L);
  await pg.click('.wy-bub [data-a="hl"]'); eq((await st()).hc, 5, `${L}: highlight this column`);
  await pg.click('.wy-bub [data-a="hide"]'); eq(Object.keys((await S(pg, k)).hid).length, 12, `${L}: hide the column`);
  await pg.click('.wy-bub [data-a="hide"]'); eq(Object.keys((await S(pg, k)).hid).length, 0, `${L}: show the column`);
  await pg.click('.wy-bub [data-a="col"]'); await pg.click('.wy-sw [data-c="#43A047"]');
  ok((await S(pg, k)).col['12_5'] === '#43A047' && (await S(pg, k)).col['1_5'] === '#43A047', `${L}: colour the whole column (the multiples)`);
  await pg.keyboard.press('Escape');
  await click(pg, await cell(4, 0)); eq(await bubTitle(pg), 'Row 4', `${L}: tap a row number: row bubble`); await pg.click('.wy-bub [data-a="hl"]'); eq((await st()).hr, 4, `${L}: highlight this row`); await pg.keyboard.press('Escape');
  // 🪄 the magic pen colours a number; survives a redraw
  await magic(pg, '#D81B60', () => cell(2, 2)); eq((await S(pg, k)).col['2_2'], '#D81B60', `${L}: 🪄 colours a number`);
  await click(pg, await cell(1, 1)); await pg.click('.wy-bub [data-a="fact"]'); await pg.keyboard.press('Escape'); eq((await S(pg, k)).col['2_2'], '#D81B60', `${L}: the 🪄 colour survives a redraw`);
  const fill = await pg.evaluate(() => document.querySelector('.panel.wyp[data-tk="multchart"] [data-r="2"][data-c="2"]').style.fill); ok(/216, 27, 96|d81b60/i.test(fill), `${L}: drawn pink (${fill})`);
  // header: the product keypad finds a number in the column; row keypad; up to 10
  await pg.click(`${P} .wy-tb[data-t="reset"]`);
  await pg.click(`${P} .wy-f [data-k="p"]`); eq((await hdr())[2], '56', `${L}: tap the ? shows 56`);
  await pg.click(`${P} .wy-f [data-k="p"]`); ok(await pg.isVisible('.wy-kp'), `${L}: tap the product: keypad`); await kp(pg, '48'); eq((await st()).hit, [6, 8], `${L}: 48 in the 8 column is 6 × 8`);
  await pg.click(`${P} .wy-f [data-k="p"]`); await kp(pg, '50'); eq((await st()).hit, [6, 8], `${L}: 50 is not in the 8 column: refused`);
  await pg.click(`${P} .wy-f [data-k="r"]`); ok(/1 to 12/.test(await pg.textContent('.wy-kp .kp-title')), `${L}: the keypad title gives the limit`); await kp(pg, '9'); eq((await st()).hit, [9, 8], `${L}: row keypad 9`);
  await pg.click(`${P} [data-up="10"]`); eq((await st()).N, 10, `${L}: up to 10`); eq((await st()).hit, [9, 8], `${L}: the fact stays`);
  await pg.click(`${P} .wy-tb[data-t="undo"]`); eq((await st()).N, 12, `${L}: undo`);
  await pg.click(`${P} .wy-tb[data-t="reset"]`); { const s = await S(pg, k); eq([s.hit, Object.keys(s.col).length], [[7, 8], 0], `${L}: start again`); }
  // 👁 shows the product; hide goes back
  await pg.click(`${P} .wy-eye`); eq((await hdr())[2], '56', `${L}: 👁 shows the product`); await pg.click(`${P} .wy-eye`); eq((await hdr())[2], '?', `${L}: 👁 hide`);
  // the arrow at other sizes and zooms
  await pg.click(`${P} .ph .zp`); await pg.click(`${P} .ph .zp`); await pg.waitForTimeout(150); await arrowCheck(pg, `${L} A+ A+`);
  const w0 = await pg.evaluate(P => document.querySelector(P).offsetWidth, P);
  await pg.evaluate(([P, w]) => { document.querySelector(P).style.width = Math.round(w * 0.7) + 'px'; }, [P, w0]); await pg.waitForTimeout(250); await arrowCheck(pg, `${L} narrow`);
  await pg.evaluate(([P, w]) => { document.querySelector(P).style.width = w + 'px'; }, [P, w0]); await pg.click(`${P} .ph .zm`); await pg.click(`${P} .ph .zm`); await pg.click(`${P} .ph .zm`); await pg.waitForTimeout(150); await arrowCheck(pg, `${L} A−`);
  await pg.click(`${P} .ph .zp`);
  await finish(pg, k, cfg, L, async () => { await drag(pg, await cell(0, 3), await cell(8, 3)); });
}

async function arrayB(pg, W, theme) {
  const k = 'array', L = `array ${W} ${theme}`, P = T(pg, k), slug = 'g1-multiplication-sentences', cfg = { k, rows: 5, cols: 7, split: 5, showTotal: true };
  await openOn(pg, slug, k, cfg);
  const st = () => brief(pg, k), dot = (i, j) => call(pg, k, 'dotC', i, j), grip = () => call(pg, k, 'gripC');
  const D = await pg.evaluate(() => { const d = document.querySelector('.panel.wyp[data-tk="array"]')._tk.def; return { SP: d.SP, OX: d.OX, OY: d.OY }; });
  eq(await st(), { r: 5, c: 7, split: 5 }, `${L}: opens with 5 rows of 7, split after 5`);
  ok(/5 × 7 = 5 × 5 \+ 5 × 2/.test(await pg.textContent(`${P} .wy-note`)), `${L}: the split fact`);
  // + / − by the headings
  await pg.click(`${P} .wy-step[data-a="r"][data-d="1"]`); eq((await st()).r, 6, `${L}: + row`);
  await pg.click(`${P} .wy-step[data-a="r"][data-d="-1"]`); eq((await st()).r, 5, `${L}: − row`);
  await pg.click(`${P} .wy-step[data-a="c"][data-d="1"]`); eq((await st()).c, 8, `${L}: + column`); await pg.click(`${P} .wy-tb[data-t="undo"]`); eq((await st()).c, 7, `${L}: undo`);
  // tap a dot: split here (parity with the handle), join; disabled on the last column
  await click(pg, await dot(1, 2)); eq(await bubTitle(pg), 'Row 2, column 3', `${L}: tap a dot opens its bubble`); await bubN(pg, L);
  await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await pg.click('.wy-bub [data-a="split"]'); eq((await st()).split, 3, `${L}: bubble: split after column 3`);
  await pg.click('.wy-bub [data-a="split"]'); eq((await st()).split, 0, `${L}: bubble: join the parts`);
  await pg.keyboard.press('Escape');
  await click(pg, await dot(0, 6)); await pg.click('.wy-bub [data-a="split"]', { force: true }); ok(/column on each side/.test(await toast(pg, k)), `${L}: a disabled split says why`); await pg.keyboard.press('Escape');
  // drag the split handle
  await drag(pg, await grip(), await scr(pg, k, D.OX + 4 * D.SP + 10, D.OY - 88)); eq((await st()).split, 4, `${L}: drag the handle: split after 4`);
  // paint rows: drag down across rows
  await drag(pg, await dot(0, 1), await dot(2, 1)); { const s = await S(pg, k); ok(['0_0', '1_6', '2_3'].every(id => s.col[id] === '#1E88E5') && !s.col['3_0'], `${L}: drag down across 3 rows colours them`); }
  await drag(pg, await dot(0, 1), await dot(2, 1)); ok(!Object.keys((await S(pg, k)).col).length, `${L}: drag again unpaints`);
  // bubble colours: this row, this part; show its fact
  await click(pg, await dot(4, 0)); await pg.click('.wy-bub [data-a="row"]'); await pg.click('.wy-sw [data-c="#FB8C00"]');
  { const s = await S(pg, k); ok(s.col['4_0'] === '#FB8C00' && s.col['4_6'] === '#FB8C00' && !s.col['3_0'], `${L}: colour this row`); }
  await pg.click('.wy-bub [data-a="part"]'); await pg.click('.wy-sw [data-c="#43A047"]'); { const s = await S(pg, k); ok(s.col['0_0'] === '#43A047' && s.col['4_3'] === '#43A047' && s.col['4_4'] === '#FB8C00', `${L}: colour this part`); }
  await pg.click('.wy-bub [data-a="fact"]'); ok((await S(pg, k)).rev.s1, `${L}: show its fact (under the array)`);
  ok(await pg.evaluate(() => [...document.querySelectorAll('.panel.wyp[data-tk="array"] [data-q="s1"] text')].some(t => t.textContent === '20')), `${L}: 5 × 4 = 20 shows`);
  await pg.keyboard.press('Escape');
  await click(pg, await scr(pg, k, D.OX + 7 * D.SP + 14, D.OY + 20)); eq(await bubTitle(pg), '5 rows of 7', `${L}: tap beside the array: the array bubble`);
  await pg.click('.wy-bub [data-a="r+"]'); eq((await st()).r, 6, `${L}: bubble: add a row`); await pg.click('.wy-bub [data-a="c-"]'); eq((await st()).c, 6, `${L}: bubble: take a column`); await pg.keyboard.press('Escape');
  // 🪄 on a dot
  await magic(pg, '#D81B60', () => dot(5, 5)); eq((await S(pg, k)).col['5_5'], '#D81B60', `${L}: 🪄 colours a dot`);
  await pg.click(`${P} .wy-step[data-a="c"][data-d="1"]`); eq((await S(pg, k)).col['5_5'], '#D81B60', `${L}: the 🪄 colour survives a redraw`);
  // turn around keeps the colours on their dots
  await pg.click(`${P} [data-turn]`); { const s = await S(pg, k); eq([s.r, s.c, s.col['5_5']], [7, 6, '#D81B60'], `${L}: turn around swaps rows and columns`); }
  // header: total ? -> 35 -> keypad (makes full rows); the split setting
  await pg.click(`${P} .wy-tb[data-t="reset"]`);
  await pg.click(`${P} .wy-f [data-k="t"]`); ok((await pg.textContent(`${P} .wy-f [data-k="t"]`)).trim() === '35', `${L}: tap the ? shows 35`);
  await pg.click(`${P} .wy-f [data-k="t"]`); await kp(pg, '42'); eq((await st()).r, 6, `${L}: total 42 with 7 columns makes 6 rows`);
  await pg.click(`${P} .wy-f [data-k="t"]`); await kp(pg, '41'); eq((await st()).r, 6, `${L}: 41 is refused`);
  await pg.click(`${P} [data-f="split"]`); ok(await pg.isVisible('.wy-kp'), `${L}: the split field: keypad`); await kp(pg, '2'); eq((await st()).split, 2, `${L}: split after 2`);
  await pg.click(`${P} .wy-tb[data-t="reset"]`); eq(await st(), { r: 5, c: 7, split: 5 }, `${L}: start again`);
  await finish(pg, k, cfg, L, () => pg.click(`${P} .wy-step[data-a="r"][data-d="1"]`));
  // rows "?" from the total: hidden until tapped
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.array[1]({ k: 'array', rows: '?', cols: 4, total: 12 })); await pg.waitForTimeout(300);
  eq(await st(), { r: 3, c: 4, split: 0 }, `${L}: rows ? = total ÷ columns`);
  eq((await pg.textContent(`${P} .wy-f [data-k="r"]`)).trim(), '?', `${L}: the rows are ? until tapped`);
  await click(pg, await pg.evaluate(() => { const r = document.querySelector('.panel.wyp[data-tk="array"] [data-q="r"] rect').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }));
  ok((await S(pg, k)).rev.r, `${L}: tap the ? on the picture shows the rows`);
  await pg.click(`${P} .ph .x`);
}

async function eqB(pg, W, theme) {
  const k = 'equalgroups', L = `equalgroups ${W} ${theme}`, P = T(pg, k), slug = 'g1-add-equal-groups', cfg = { k, groups: 4, each: '?', total: 14, item: 'apples', remainder: 2 };
  await openOn(pg, slug, k, cfg);
  const st = async () => { const s = await S(pg, k); return { G: s.G, g: Array.from({ length: s.G }, (_, i) => s.items.filter(x => x.g === i).length), pile: s.items.filter(x => x.g < 0).length }; };
  const item = id => call(pg, k, 'itemC', id), plate = i => call(pg, k, 'plateC', i), pile0 = async () => (await S(pg, k)).items.filter(x => x.g < 0)[0].id;
  eq(await st(), { G: 4, g: [0, 0, 0, 0], pile: 14 }, `${L}: opens with 14 apples to share on 4 plates`);
  // drag a counter onto a plate (share)
  await drag(pg, await item(await pile0()), await plate(0)); eq(await st(), { G: 4, g: [1, 0, 0, 0], pile: 13 }, `${L}: drag a counter onto plate 1`);
  await pg.click(`${P} .wy-tb[data-t="undo"]`); eq(await st(), { G: 4, g: [0, 0, 0, 0], pile: 14 }, `${L}: undo the share`);
  // tap the counters: share 1 to each (parity), do it all, disabled says why
  await click(pg, await item(await pile0())); ok(/to share/.test(await bubTitle(pg)), `${L}: tap the counters: share bubble`); await bubN(pg, L);
  await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await pg.click('.wy-bub [data-a="share"]'); eq(await st(), { G: 4, g: [1, 1, 1, 1], pile: 10 }, `${L}: bubble: share 1 to each group`);
  await pg.click('.wy-bub [data-a="all"]'); eq(await st(), { G: 4, g: [3, 3, 3, 3], pile: 2 }, `${L}: bubble: do it all (2 left over)`);
  await pg.click('.wy-bub [data-a="share"]', { force: true }); ok(/not enough/.test(await toast(pg, k)), `${L}: a disabled share says why`);
  await pg.keyboard.press('Escape');
  const hdr = () => pg.evaluate(P => Object.fromEntries([...document.querySelectorAll(P + ' .wy-f button')].map(b => [b.dataset.k, b.textContent.trim()])), P);
  await pg.click(`${P} .wy-f [data-k="e"]`); await pg.click(`${P} .wy-f [data-k="r"]`); { const h = await hdr(); eq([h.g, h.e, h.t, h.r], ['4', '3', '14', '2'], `${L}: header 4 groups of 3 = 14, 2 left over`); }
  // a plate: add / take 1 from every group, colour, take this group away
  await click(pg, await plate(1)); ok(/Group 2/.test(await bubTitle(pg)), `${L}: tap a plate: group bubble`); await bubN(pg, L);
  await pg.click('.wy-bub [data-a="add"]'); eq((await st()).g, [4, 4, 4, 4], `${L}: add 1 to every group`);
  await pg.click('.wy-bub [data-a="sub"]'); eq((await st()).g, [3, 3, 3, 3], `${L}: take 1 from every group`);
  await pg.click('.wy-bub [data-a="col"]'); await pg.click('.wy-sw [data-c="#1E88E5"]'); eq((await S(pg, k)).col.g1, '#1E88E5', `${L}: colour a plate`);
  await pg.click('.wy-bub [data-a="take"]'); eq((await st()).G, 3, `${L}: take this group away`); ok(!(await S(pg, k)).col.g1, `${L}: the plate colours move with the plates`);
  await pg.click(`${P} .wy-tb[data-t="undo"]`); eq((await st()).G, 4, `${L}: undo`);
  // a counter in a group: colour it, move it (the colour goes with it), put it back
  const s1 = await S(pg, k), id = s1.items.find(x => x.g === 0).id;
  await click(pg, await item(id)); ok(/group 1/.test(await bubTitle(pg)), `${L}: tap a counter in a group`); await bubN(pg, L);
  await pg.click('.wy-bub [data-a="col"]'); await pg.click('.wy-sw [data-c="#FDD835"]');
  await pg.click('.wy-bub [data-a="move"]'); { const s = await S(pg, k); eq([s.items.find(x => x.id === id).g, s.col['i' + id]], [1, '#FDD835'], `${L}: move to group 2 (keeps its colour)`); }
  await pg.click('.wy-bub [data-a="back"]'); eq((await S(pg, k)).items.find(x => x.id === id).g, -1, `${L}: put it back to share`);
  // drag it to plate 4 (parity with Move to)
  await drag(pg, await item(id), await plate(3)); eq((await S(pg, k)).items.find(x => x.id === id).g, 3, `${L}: drag a counter to plate 4`);
  // + / − by the headings
  await pg.click(`${P} .wy-step[data-a="g"][data-d="1"]`); eq((await st()).G, 5, `${L}: + group`);
  await pg.click(`${P} .wy-step[data-a="g"][data-d="-1"]`); eq((await st()).G, 4, `${L}: − group`);
  await pg.click(`${P} .wy-step[data-a="e"][data-d="1"]`); eq((await st()).g, [3, 4, 4, 5], `${L}: + in each`);
  // 🪄 on a counter; survives a redraw
  // (the counter highest on screen: the player's 🪄 colour bar sits at the bottom of a 768 px screen)
  const id2 = await pg.evaluate(() => { const t = document.querySelector('.panel.wyp[data-tk="equalgroups"]')._tk, P = t.def.posOf(t.s, t.def.lay(t.s)); return t.s.items.slice().sort((a, b) => P[a.id][1] - P[b.id][1])[0].id; });
  await magic(pg, '#43A047', () => item(id2)); eq((await S(pg, k)).col['i' + id2], '#43A047', `${L}: 🪄 colours a counter`);
  await pg.click(`${P} .wy-step[data-a="e"][data-d="1"]`); eq((await S(pg, k)).col['i' + id2], '#43A047', `${L}: the 🪄 colour survives a redraw`);
  await pg.click(`${P} .wy-tb[data-t="reset"]`); eq(await st(), { G: 4, g: [0, 0, 0, 0], pile: 14 }, `${L}: start again`);
  // 👁 plays the sharing to the end; hide goes back
  await pg.click(`${P} .wy-eye`); eq(await st(), { G: 4, g: [3, 3, 3, 3], pile: 2 }, `${L}: 👁 shares to the end`);
  await pg.click(`${P} .wy-eye`); eq(await st(), { G: 4, g: [0, 0, 0, 0], pile: 14 }, `${L}: 👁 hide goes back`);
  await finish(pg, k, cfg, L, () => pg.click(`${P} .wy-step[data-a="g"][data-d="1"]`));
  // groups "?": ring 3 counters = make a group of 3 (parity: Make a group of 3)
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.equalgroups[1]({ k: 'equalgroups', groups: '?', each: 3, total: 12 })); await pg.waitForTimeout(300);
  eq(await st(), { G: 0, g: [], pile: 12 }, `${L}: groups ?: 12 counters, no groups yet`);
  const p0 = await pg.evaluate(() => { const t = document.querySelector('.panel.wyp[data-tk="equalgroups"]')._tk, P = t.def.posOf(t.s, t.def.lay(t.s)); return [P[0], P[2]]; });
  await drag(pg, await scr(pg, k, p0[0][0] - 22, p0[0][1] - 24), await scr(pg, k, p0[1][0] + 20, p0[1][1] + 24), 12); eq(await st(), { G: 1, g: [3], pile: 9 }, `${L}: ring 3 counters: a group of 3`);
  await click(pg, await item(await pile0())); await pg.click('.wy-bub [data-a="make"]'); eq(await st(), { G: 2, g: [3, 3], pile: 6 }, `${L}: bubble: make a group of 3`);
  await pg.keyboard.press('Escape');
  await pg.click(`${P} .wy-f [data-k="g"]`); eq((await pg.textContent(`${P} .wy-f [data-k="g"]`)).trim(), '4', `${L}: groups ? shows the answer 4`);
  await pg.click(`${P} .ph .x`);
}

async function shapesB(pg, W, theme) {
  const k = 'shapes2d', L = `shapes2d ${W} ${theme}`, P = T(pg, k), slug = 'g2-draw-polygons', cfg = { k, shapes: ['square', 'isosceles triangle', 'kite', 'hexagon'], show: ['sides'] };
  await openOn(pg, slug, k, cfg);
  const c = i => call(pg, k, 'centre', i).then(p => scr(pg, k, p[0], p[1])), side = (i, j) => call(pg, k, 'sideMid', i, j).then(p => scr(pg, k, p[0], p[1]));
  const vx = (i, j) => call(pg, k, 'vert', i, j).then(p => scr(pg, k, p[0], p[1])), hnd = i => call(pg, k, 'handle', i).then(p => scr(pg, k, p[0], p[1]));
  const sh = async i => (await S(pg, k)).shapes[i];
  eq((await brief(pg, k)).shapes, ['square', 'isosceles triangle', 'kite', 'hexagon'], `${L}: opens with the problem's 4 shapes`);
  eq((await sh(0)).sm, [0, 1, 2, 3], `${L}: show: sides counts every side`);
  // tap a shape: count, symmetry, turn (parity with the handle), colour
  await click(pg, await c(1)); eq(await bubTitle(pg), 'isosceles triangle', `${L}: tap a shape opens its bubble`); await bubN(pg, L);
  await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  eq((await S(pg, k)).cur, 1, `${L}: the tapped shape is the one read in the header`);
  await pg.click('.wy-bub [data-a="count"]'); { const s = await sh(1); eq([s.sm.length, s.vm.length], [3, 3], `${L}: count sides and corners`); }
  await pg.click('.wy-bub [data-a="sym"]'); ok((await sh(1)).sym, `${L}: show lines of symmetry`);
  eq(await pg.evaluate(() => document.querySelectorAll('.panel.wyp[data-tk="shapes2d"] [data-s="1"] .sh-sym').length), 1, `${L}: an isosceles triangle has 1 line of symmetry`);
  await pg.click('.wy-bub [data-a="turn"]'); eq((await sh(1)).rot, 45, `${L}: turn 45°`);
  await pg.click('.wy-bub [data-a="col"]'); await pg.click('.wy-sw [data-c="#FB8C00"]'); eq((await S(pg, k)).col.f1, '#FB8C00', `${L}: colour the shape`);
  await pg.keyboard.press('Escape');
  // the turn handle (current shape)
  const h = await hnd(1), cc = await c(1); await drag(pg, h, [cc[0] + (h[1] < cc[1] ? cc[1] - h[1] : 80), cc[1]], 14); eq((await sh(1)).rot, 90, `${L}: drag the handle a quarter turn: 90°`);
  // a side: count it, mark equal sides, colour it
  await click(pg, await side(0, 0)); eq(await bubTitle(pg), 'Side 1', `${L}: tap a side`); await bubN(pg, L);
  await pg.click('.wy-bub [data-a="count"]'); eq((await sh(0)).sm, [1, 2, 3], `${L}: uncount this side`);
  await pg.click('.wy-bub [data-a="eq"]'); ok(/4 sides/.test(await toast(pg, k)), `${L}: mark equal sides: 4 sides are the same`);
  eq(await pg.evaluate(() => document.querySelectorAll('.panel.wyp[data-tk="shapes2d"] [data-s="0"] .sh-tick').length), 4, `${L}: a tick on each equal side`);
  await pg.click('.wy-bub [data-a="col"]'); await pg.click('.wy-sw [data-c="#E53935"]'); eq((await S(pg, k)).col.s0_0, '#E53935', `${L}: colour a side`);
  await pg.keyboard.press('Escape');
  // a corner: count it, show the angle (right angle?), colour
  await click(pg, await vx(0, 1)); eq(await bubTitle(pg), 'Corner 2', `${L}: tap a corner`); await bubN(pg, L);
  await pg.click('.wy-bub [data-a="count"]'); eq((await sh(0)).vm, [1], `${L}: count this corner`);
  await pg.click('.wy-bub [data-a="ang"]'); ok(/right angle/.test(await toast(pg, k)), `${L}: show the angle: a right angle`);
  ok(await pg.evaluate(() => !!document.querySelector('.panel.wyp[data-tk="shapes2d"] [data-s="0"] .sh-rt')), `${L}: the right angle is drawn as a square`);
  await pg.keyboard.press('Escape');
  // drag a shape to move it
  const x0 = (await sh(2)).x; await drag(pg, await c(2), (await c(2)).map((v, i) => v + (i ? 10 : 60))); ok((await sh(2)).x > x0 + 20, `${L}: drag a shape moves it`);
  // ring two shapes: the group bubble
  const L0 = await pg.evaluate(() => { const t = document.querySelector('.panel.wyp[data-tk="shapes2d"]')._tk, s = t.s; return [s.shapes[0].x, s.shapes[0].y, s.shapes[1].x, s.R]; });
  await drag(pg, await scr(pg, k, L0[0] - L0[3] * 0.6, L0[1] - L0[3] * 1.7), await scr(pg, k, L0[2] + L0[3] * 0.4, L0[1] + L0[3] * 1.5), 14);
  ok(/2 shapes circled/.test(await bubTitle(pg) || ''), `${L}: ring 2 shapes: group bubble (${await bubTitle(pg)})`); await bubN(pg, L);
  await pg.click('.wy-bub [data-a="col"]'); await pg.click('.wy-sw [data-c="#43A047"]'); { const s = await S(pg, k); eq([s.col.f0, s.col.f1], ['#43A047', '#43A047'], `${L}: colour them`); }
  await pg.click('.wy-bub [data-a="back"]').catch(() => { }); await pg.click('.wy-bub [data-a="turn"]').catch(() => { }); eq((await sh(0)).rot, 45, `${L}: turn them 45°`);
  await pg.keyboard.press('Escape');
  // the space round the shapes: line them up again, clear the marks
  await click(pg, await scr(pg, k, 6, 6)); eq(await bubTitle(pg), 'The shapes', `${L}: tap the space: background bubble`);
  await pg.click('.wy-bub [data-a="line"]'); ok((await sh(2)).x === x0 && (await sh(0)).rot === 0, `${L}: line them up again`);
  await pg.click('.wy-bub [data-a="clear"]'); eq([(await sh(0)).sm.length, (await sh(1)).sym], [0, false], `${L}: clear the marks`);
  await pg.keyboard.press('Escape');
  // 🪄 on a corner and a side
  await magic(pg, '#1E88E5', () => vx(2, 0)); eq((await S(pg, k)).col.v2_0, '#1E88E5', `${L}: 🪄 colours a corner`);
  await magic(pg, '#D81B60', () => side(3, 2)); eq((await S(pg, k)).col.s3_2, '#D81B60', `${L}: 🪄 colours a side`);
  await click(pg, await c(3)); await pg.click('.wy-bub [data-a="turn"]'); await pg.keyboard.press('Escape'); eq((await S(pg, k)).col.s3_2, '#D81B60', `${L}: the 🪄 colour survives a turn`);
  // header: ? -> shown; the name is a choice list; regular on / off
  const hdr = () => pg.evaluate(P => Object.fromEntries([...document.querySelectorAll(P + ' .wy-f button')].map(b => [b.dataset.k, b.textContent.trim()])), P);
  await pg.click(`${P} .wy-f [data-k="s3"]`); await pg.click(`${P} .wy-f [data-k="v3"]`); { const hh = await hdr(); eq([hh.s3, hh.v3, hh.n3], ['6', '6', 'hexagon'], `${L}: header: hexagon, 6 sides, 6 corners`); }
  await pg.click(`${P} .wy-f [data-k="n3"]`); ok(await pg.isVisible('.wy-kp.choice'), `${L}: the name: a choice list`); await pg.click('.wy-kp [data-v="pentagon"]');
  eq((await sh(3)).n, 'pentagon', `${L}: change the shape to a pentagon`); eq((await hdr()).s3, '5', `${L}: 5 sides`);
  await pg.click(`${P} [data-reg="0"]`); eq((await sh(3)).reg, false, `${L}: not regular`); await pg.click(`${P} [data-reg="1"]`); eq((await sh(3)).reg, true, `${L}: regular`);
  await pg.click(`${P} .wy-tb[data-t="undo"]`); eq((await sh(3)).reg, false, `${L}: undo`);
  await pg.click(`${P} .wy-tb[data-t="reset"]`); { const s = await S(pg, k); eq([s.shapes[3].n, s.shapes[0].sm.length, Object.keys(s.col).length], ['hexagon', 4, 0], `${L}: start again`); }
  await finish(pg, k, cfg, L, async () => { await click(pg, await c(0)); await pg.click('.wy-bub [data-a="turn"]'); await pg.keyboard.press('Escape'); });
  // hideNames: a ? under each shape, tapped to show
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.shapes2d[1]({ k: 'shapes2d', shapes: ['rectangle', { name: 'square', rotate: 45 }, 'kite'], hideNames: true, show: ['symmetry'] })); await pg.waitForTimeout(300);
  eq(await pg.locator(`${P} [data-q]`).count(), 3, `${L}: hideNames: 3 names hidden`);
  await click(pg, await pg.evaluate(() => { const r = document.querySelector('.panel.wyp[data-tk="shapes2d"] [data-q="n1"] rect').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }));
  ok((await S(pg, k)).rev.n1, `${L}: tap the ? shows the name`);
  ok(await pg.evaluate(() => [...document.querySelectorAll('.panel.wyp[data-tk="shapes2d"] [data-s="1"] text')].some(t => t.textContent === 'square')), `${L}: a turned square is still a square`);
  await shot(pg, `B-hidenames-${L.replace(/ /g, '-')}`);
  await pg.click(`${P} .ph .x`);
}

async function partB(b) {
  for (const [W, H] of [[1920, 1080], [1366, 768]]) {
    for (const theme of ['light', 'dark']) {
      if (process.env.BV ? process.env.BV !== W + '-' + theme : (W === 1920) !== (theme === 'light')) continue;
      const pg = await page(b, W, H, theme);
      for (const f of [multB, arrayB, eqB, shapesB].filter(f => !process.env.BF || process.env.BF.split(',').includes(f.name))) {
        try { await f(pg, W, theme); } catch (e) { ok(false, `${f.name} ${W} ${theme}: ${String(e).slice(0, 300)}`); }
        await pg.evaluate(() => document.querySelectorAll('.wy-pop').forEach(p => p.remove())).catch(() => { });
      }
      ok(!pg.errs.length, `B ${W} ${theme}: no console errors ${pg.errs.slice(0, 3)}`);
      await pg.context().close();
    }
  }
}

/* ================================================================ C. the old tools, mount(), coach marks, before / after */
const CASE = { multchart: ['g3-7-times-table-and-division-facts', { k: 'multchart', hit: [7, 8] }], array: ['g1-multiplication-sentences', { k: 'array', rows: 5, cols: 7, split: 5, showTotal: true }],
  equalgroups: ['g1-add-equal-groups', { k: 'equalgroups', groups: 3, each: 4, total: 14, remainder: 2, item: 'apples' }],
  shapes2d: ['g2-draw-polygons', { k: 'shapes2d', shapes: ['square', 'isosceles triangle', 'kite', 'hexagon', 'right triangle', 'trapezoid'], show: ['sides', 'vertices'] }] };
async function partC(b) {
  for (const [W, H, theme] of [[1920, 1080, 'light'], [1366, 768, 'dark']]) {
    const L = `C ${W} ${theme}`;
    const pg = await page(b, W, H, theme, { tips: true });
    // coach marks: 3 tips, the first time each tool opens
    await go(pg, 'g1-multiplication-sentences', 1);
    for (const k of KEYS) {
      await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, CASE[k][1]]); await pg.waitForTimeout(900);
      ok(await pg.isVisible('.wy-coach'), `${L} ${k}: first-time tip shows`);
      ok(/Tip 1 of 3/.test(await pg.textContent('.wy-coach').catch(() => '')), `${L} ${k}: tip 1 of 3`);
      const ring = await pg.evaluate(() => { const r = document.querySelector('.wy-ring').getBoundingClientRect(), c = document.querySelector('.wy-coach').getBoundingClientRect();
        return Math.max(0, Math.min(r.right, c.right) - Math.max(r.left, c.left)) * Math.max(0, Math.min(r.bottom, c.bottom) - Math.max(r.top, c.top)); }).catch(() => -1);
      ok(ring === 0, `${L} ${k}: the tip does not cover what it points at (${ring})`);
      await pg.click('.wy-coach [data-c="ok"]'); ok(/Tip 2 of 3/.test(await pg.textContent('.wy-coach').catch(() => '')), `${L} ${k}: tip 2`);
      if (k === 'array') await shot(pg, `C-coach-${W}-${theme}-${k}`);
      await pg.click('.wy-coach [data-c="skip"]'); ok(await pg.isHidden('.wy-coach'), `${L} ${k}: skip tips`);
      await pg.click(`.panel.wyp[data-tk="${k}"] .ph .x`);
    }
    // mount(container) for the A+ layout
    // (measured after two frames: the picture re-fits to its box once the header is laid out)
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
    for (const k of KEYS) ok(m[k].svg && m[k].bar && m[k].parts && m[k].place === (k === 'equalgroups' ? 'band' : 'tab'), `${L}: mount ${k} ${JSON.stringify(m[k])}`);
    // ⚙ New tools (beta) off: the old tools open; before / after shots of the same problem
    for (const k of KEYS) {
      const [slug, cfg] = CASE[k];
      await pg.goto(`${BASE}/lessons/${slug}/index.html`); await pg.waitForTimeout(500);
      await pg.evaluate(() => localStorage.setItem('awsajPlayer:newTools', '0'));
      await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, cfg]); await pg.waitForTimeout(400);
      const o = await pg.evaluate(k => { const p = [...document.querySelectorAll('.panel')].find(x => x.id); return p ? { wy: p.classList.contains('wyp'), id: p.id } : null; }, k);
      ok(o && !o.wy, `${L}: New tools off: the old ${k} opens ${JSON.stringify(o)}`);
      if (W === 1920) await shot(pg, `before-${k}`);
      await pg.evaluate(() => document.querySelectorAll('.panel').forEach(p => p.remove()));
      await pg.evaluate(() => localStorage.setItem('awsajPlayer:newTools', '1'));
      await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, cfg]); await pg.waitForTimeout(500);
      await pg.evaluate(() => { const c = document.querySelector('.wy-coach [data-c="skip"]'); if (c) c.click(); });
      ok(await pg.evaluate(k => !!document.querySelector(`.panel.wyp[data-tk="${k}"]`), k), `${L}: on again: the kit ${k} opens`);
      if (W === 1920) await shot(pg, `after-${k}`);
      await pg.evaluate(k => document.querySelector(`.panel.wyp[data-tk="${k}"] .ph .x`).click(), k);
    }
    ok(!pg.errs.length, `${L}: no console errors ${pg.errs.slice(0, 3)}`);
    await pg.context().close();
  }
}

(async () => {
  const b = await chromium.launch();
  if (ONLY.includes('A')) await partA(b);
  if (ONLY.includes('K')) await partK(b);
  if (ONLY.includes('B')) await partB(b);
  if (ONLY.includes('C')) await partC(b);
  await b.close();
  console.log(`tools_w1b: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
