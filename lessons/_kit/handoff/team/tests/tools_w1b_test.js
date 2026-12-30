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
   ONLY=A,K,C picks parts.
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
const ONLY = (process.env.ONLY || 'A,K,C').split(',');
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
/* Part B (one lesson per tool, by hand: the tool's own header with its keypad, steppers and bubbles) is taken out, 30 Dec 2026: the tools have
   the touch frame now, with no keypad and no bubble. tools_touch_test.js, tool_window_test.js and the tryit_*_test.js files use them by hand. */
/* ================================================================ C. the old tools, mount(), coach marks, before / after */
const CASE = { multchart: ['g3-7-times-table-and-division-facts', { k: 'multchart', hit: [7, 8] }], array: ['g1-multiplication-sentences', { k: 'array', rows: 5, cols: 7, split: 5, showTotal: true }],
  equalgroups: ['g1-add-equal-groups', { k: 'equalgroups', groups: 3, each: 4, total: 14, remainder: 2, item: 'apples' }],
  shapes2d: ['g2-draw-polygons', { k: 'shapes2d', shapes: ['square', 'isosceles triangle', 'kite', 'hexagon', 'right triangle', 'trapezoid'], show: ['sides', 'vertices'] }] };
// the tips show only when asked for (the ? help's "Show the tips"; Tim, 6 Dec: no tips pop up by themselves)
const askTips = async (pg, L) => { ok(await pg.evaluate(() => !document.querySelector('.wy-coach')), `${L}: no tip pops up by itself`); await pg.evaluate(() => window.AwsajTK.live().filter(c => c.root.isConnected).pop().coach(true)); await pg.waitForTimeout(150); };
async function partC(b) {
  for (const [W, H, theme] of [[1920, 1080, 'light'], [1366, 768, 'dark']]) {
    const L = `C ${W} ${theme}`;
    const pg = await page(b, W, H, theme, { tips: true });
    // coach marks: 3 tips, the first time each tool opens
    await go(pg, 'g1-multiplication-sentences', 1);
    for (const k of KEYS) {
      await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, CASE[k][1]]); await pg.waitForTimeout(900);
      await askTips(pg, `${L} ${k}`);
      ok(await pg.isVisible('.wy-coach'), `${L} ${k}: first-time tip shows`);
      ok(/Tip 1 of [23]/.test(await pg.textContent('.wy-coach').catch(() => '')), `${L} ${k}: tip 1 of 3`);
      const ring = await pg.evaluate(() => { const r = document.querySelector('.wy-ring').getBoundingClientRect(), c = document.querySelector('.wy-coach').getBoundingClientRect();
        return Math.max(0, Math.min(r.right, c.right) - Math.max(r.left, c.left)) * Math.max(0, Math.min(r.bottom, c.bottom) - Math.max(r.top, c.top)); }).catch(() => -1);
      ok(ring === 0, `${L} ${k}: the tip does not cover what it points at (${ring})`);
      await pg.click('.wy-coach [data-c="ok"]'); ok(/Tip 2 of/.test(await pg.textContent('.wy-coach').catch(() => '')), `${L} ${k}: tip 2`);
      if (k === 'array') await shot(pg, `C-coach-${W}-${theme}-${k}`);
      await pg.click('.wy-coach [data-c="skip"]'); ok(await pg.isHidden('.wy-coach'), `${L} ${k}: skip tips`);
      await pg.evaluate(k => document.querySelector(`.panel.wyp[data-tk="${k}"] .ph .x`).click(), k);
    }
    // mount(container) for the A+ layout
    // (measured after two frames: the picture re-fits to its box once the header is laid out)
    const m = await pg.evaluate(async KEYS => {
      const out = {}, frame = () => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
      for (const k of KEYS) {
        const box = document.createElement('div'); box.style.cssText = 'position:fixed;left:10px;top:70px;width:560px;height:520px;z-index:999;display:flex;flex-direction:column'; document.body.appendChild(box);
        const ctx = window.AwsajTK.mount(k, box, { k }, { chrome: true }); await frame();
        const r = box.querySelector('.wy-svg svg').getBoundingClientRect(), part = [...box.querySelectorAll(ctx.def.parts)].find(e => ctx.partAt(e));
        out[k] = { svg: r.width > 50 && r.right <= 571 && r.bottom <= 591, bar: !!box.querySelector('.wyhelp, .wy-gear'), place: window.AwsajTK.place(k), parts: !!part };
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
  if (ONLY.includes('C')) await partC(b);
  await b.close();
  console.log(`tools_w1b: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
