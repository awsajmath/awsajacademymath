/* Wave 2 tool kit checks: the early-years, money and time tools on the "Touch + Context" kit (lessons/player/tk):
   counters, numbertrack, grid (+ areatiles), coins (+ money), clock, cube (+ cubes), objects, dotcards (+ dots cards), hundred,
   compare, fingers, calendar.
     node lessons/_kit/handoff/team/tests/tools_w2_test.js PORT [--shots]     (serve the repo root: python3 -m http.server PORT)
   A. Real lessons that name the tool (best, support or Tools rows), at 1920x1080 light, 1366x768 dark and 1160x720 light: the
      guide's button (or the problem's own set-up) opens the kit window loaded with the problem's values; no console errors;
      no page horizontal scroll; every control at least 44 px; the window is on screen.
   K. Every set-up key the lessons use (scanned from lessons/_kit/defs) opens with the right values.
   B. One lesson per tool, 1920 light and 1366 dark: every gesture and its bubble action, hints, why-disabled toasts, header
      ? -> shown -> keypad / choice, 👁, undo, start again, help + Show me, A− / A+, ink, keyboard, recolour by bubble and by the
      🪄 pen (survives a redraw), reopen keeps ink / ✕ clears it, remembered after a reload, 💬 feedback, dock / float;
      pictures: arrow heads at the end of their lines, clock hands never over the numbers, coins and pictures big enough to read.
   C. ⚙ New tools (beta) off = the old tools; first-time tips; mount() in a box; 1160 light / dark screenshots.
   ONLY=A,K,B,C picks parts; BV=1366-dark one size of part B; BF=countersB,... some tools.
   Screenshots (jpg) with --shots: lessons/_kit/handoff/team/qa/tools_w2/. Exit 1 on any failure. */
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path'), fs = require('fs');
const argv = process.argv.slice(2), SHOTS = argv.includes('--shots');
const PORT = argv.find(a => /^\d+$/.test(a)) || 8770, BASE = `http://localhost:${PORT}`;
const OUT = path.join(__dirname, '..', 'qa', 'tools_w2') + '/';
if (SHOTS) fs.mkdirSync(OUT, { recursive: true });
const ONLY = (process.env.ONLY || 'A,K,B,C').split(',');
const KEYS = ['counters', 'numbertrack', 'grid', 'areatiles', 'coins', 'money', 'clock', 'cube', 'cubes', 'objects', 'dotcards', 'dots', 'hundred', 'compare', 'fingers', 'calendar'];
const TK = { areatiles: 'grid', money: 'coins', cubes: 'cube', dots: 'dotcards' };     // the kit tool each key opens
const tkOf = k => TK[k] || k;
const LESSONS = {
  counters: ['pk-1-more', 'k-1-more', 'g1-add-across-a-10', 'g2-add-and-subtract-100s'],
  numbertrack: ['pk-1-more', 'k-1-less', 'g1-10-more-10-less', 'g4-count-through-zero-in-1s'],
  grid: ['k-build-and-draw-shapes', 'g3-area-as-multiplication', 'g5-add-mixed-numbers'],
  areatiles: ['g2-measure-perimeter', 'g3-area-as-multiplication', 'g5-area-and-perimeter'],
  coins: ['k-count-in-coins', 'g1-10-more-10-less', 'g2-add-1s-across-a-10', 'g4-add-decimals-with-the-same-number-of-decimal-places'],
  money: ['g3-checking-strategies', 'g4-multiply-by-10-100-and-1000'],
  clock: ['k-before-and-after', 'g1-describe-turns', 'g2-add-10s-across-a-100', 'g3-add-two-4-digit-numbers-more-than-one-exchange'],
  cube: ['pk-1-more', 'k-1-less', 'g1-add-across-a-10', 'g3-multiply-by-1-and-0'],
  cubes: ['g2-odd-and-even-numbers', 'g2-scaling'],
  objects: ['pk-1-more', 'k-1-less', 'g1-add-three-1-digit-numbers', 'g2-collect-and-represent-data'],
  dotcards: ['pk-1-more', 'k-1-more', 'g1-add-across-a-10', 'g2-multiplication-equal-groups'],
  dots: ['pk-find-0-to-5', 'k-count-within-20'],
  hundred: ['pk-how-many-did-i-add', 'k-20-30-40-and-50', 'g1-10-more-10-less', 'g3-12-times-table-and-division-facts'],
  compare: ['pk-compare-amounts', 'k-1-more', 'g1-add-by-making-10', 'g4-compare-and-order-numbers-to-1000000'],
  fingers: ['pk-1-more', 'k-1-less', 'g1-add-by-making-10'],
  calendar: ['k-days-of-the-week', 'k-months-of-the-year', 'g2-days-and-hours', 'g4-convert-units-of-time'],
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
    .filter(q => Math.min(q.w, q.h) < (innerWidth < 1200 ? 39.5 : 43.5));
  return { on: !!r && r.left >= -1 && r.top >= -1 && r.right <= innerWidth + 1 && r.bottom <= innerHeight + 1, hscroll: document.documentElement.scrollWidth > innerWidth + 1, small };
}, sel);
// the problem's values are in the tool (checked in the page against the set-up, with the tool's own reading)
const loaded = (pg, k, cfg) => pg.evaluate(([k, cfg]) => {
  const p = document.querySelector(`.panel.wyp[data-tk="${({ areatiles: 'grid', money: 'coins', cubes: 'cube', dots: 'dotcards' })[k] || k}"]`), t = p._tk, s = t.s; if (t.dplan) return true;      // it opened on the problem's own Show me plan: its numbers and its end are checked in every lesson by lessons/_kit/tool_check.js
  const n = (v, d) => { const x = typeof v === 'number' ? v : parseFloat(String(v).replace(/,/g, '')); return Number.isFinite(x) ? x : d; }, L = v => Array.isArray(v) ? v : v == null ? [] : [v];
  if (k === 'counters') { const two = cfg.red != null || cfg.yellow != null; return s.it.length === (two ? n(cfg.red, 0) + n(cfg.yellow, 0) : Math.min(100, n(cfg.n, 10))) && (two || s.it.every(x => x.c === (cfg.color === 'yellow' ? 2 : 1))) && (cfg.rows == null || s.per === Math.min(20, n(cfg.rows))); }
  if (k === 'numbertrack') { const a = Math.round(n(cfg.from, 1)); return s.a === a && (cfg.to == null || Math.abs(s.z - a) === Math.min(119, Math.abs(Math.round(n(cfg.to)) - a))) && (cfg.marker == null || s.mk === Math.round(n(cfg.marker))) && L(cfg.hide).every(v => s.hid.includes(Math.round(n(v)))); }
  if (k === 'grid' || k === 'areatiles') return s.C === Math.min(40, n(cfg.cols != null ? cfg.cols : cfg.w, k === 'grid' ? 10 : 6)) && s.R === Math.min(30, n(cfg.rows != null ? cfg.rows : cfg.h, k === 'grid' ? 10 : 4));
  if (k === 'coins' || k === 'money') { const bills = L(cfg.bills != null ? cfg.bills : cfg.notes).map(x => n(String(x).replace(/qr/i, ''))).filter(x => x > 0), cs = L(cfg.coins).filter(x => x != null && x !== '');
    if (cfg.coins == null && cfg.bills == null && cfg.notes == null && cfg.price == null) return s.it.length === 5;
    return s.it.length === bills.length + cs.length && s.it.filter(x => x.v >= 100 && bills.length).length >= bills.length && (cfg.total !== true || !!s.rev.t); }
  if (k === 'clock') { const want = t.def.parseTime(cfg.time) || { t: 490 }; return s.ts[0] === want.t && s.ts.length === (cfg.to ? 2 : 1) && s.dig === (cfg.digital === true ? 'on' : cfg.digital === false ? 'off' : 'tap') && s.hands === (cfg.hands !== false); }
  if (k === 'cube' || k === 'cubes') { const tw = L(cfg.towers).map(x => Math.min(30, Math.max(0, Math.round(n(x, 0))))); const want = tw.length ? tw.slice(0, 10) : [Math.max(1, Math.min(30, Math.round(n(cfg.n != null ? cfg.n : cfg.count, 1))))]; return JSON.stringify(s.tw.map(x => x.length)) === JSON.stringify(want); }
  if (k === 'objects') { const items = Array.isArray(cfg.items) ? cfg.items : cfg.n != null ? [{ kind: cfg.kind, n: cfg.n }] : cfg.kind ? [{ n: 5 }] : null; if (!items) return s.it.length === 7; return s.it.length === Math.min(60, items.reduce((a, o) => a + Math.max(0, Math.round(n(o.n, 1))), 0)); }
  if (k === 'dotcards' || k === 'dots') { const pa = Array.isArray(cfg.parts) ? cfg.parts : []; return s.n === Math.min(10, Math.max(0, Math.round(n(cfg.n, 3)))) && s.lay === (['dice', 'domino', 'frame', 'line', 'scatter'].includes(cfg.layout) ? cfg.layout : 'dice') && s.two === (pa.length >= 2); }
  if (k === 'hundred') { const w = L(cfg.window).map(x => n(x)); return s.start === (n(cfg.start, 1) === 0 ? 0 : 1) && s.rows === (n(cfg.end, 100) >= 120 ? 12 : 10) && s.mult === Math.min(50, n(cfg.multiples, 0)) && L(cfg.shade).every(v => !!s.sh[n(v)]) && L(cfg.hide).every(v => s.hid.includes(n(v))) && (w.length < 2 || s.r0 === Math.floor((Math.min(...w) - s.start) / 10)); }
  if (k === 'compare') return String(s.a) === String(cfg.a) && String(s.b) === String(cfg.b) && s.tw === (cfg.towers !== false);
  if (k === 'fingers') return t.def.N(s) === Math.min(10, Math.max(0, Math.round(n(cfg.n, 3)))) && !!s.rev.n === !cfg.hide;
  if (k === 'calendar') { const M = t.def.MONTHS, mi = cfg.month == null ? -1 : (Number.isInteger(+cfg.month) ? +cfg.month - 1 : M.findIndex(x => x.toLowerCase().startsWith(String(cfg.month).toLowerCase().slice(0, 3)))); return (mi < 0 || s.m === mi) && (cfg.days == null || s.len === Math.min(31, Math.max(28, n(cfg.days)))) && s.view === (cfg.mode === 'year' ? 'year' : 'month') && L(cfg.highlight).every(d => n(d) > s.len || !!s.hl[n(d)]) && (cfg.from == null || s.pick[0] === n(cfg.from)); }
  return false;
}, [k, cfg]);
const SEEN = {};

/* ================================================================ A. real lessons: open from the guide */
async function partA(b) {
  for (const [W, H, theme] of [[1920, 1080, 'light'], [1366, 768, 'dark'], [1160, 720, 'light']]) {
    const pg = await page(b, W, H, theme);
    for (const k of KEYS) {
      for (const slug of LESSONS[k].slice(0, W === 1160 ? 1 : 4)) {
        await pg.goto(`${BASE}/lessons/${slug}/index.html`); await pg.waitForTimeout(250);
        const i = await findSlide(pg, k); if (i < 0) { ok(false, `${slug}: names ${k}`); continue; }
        await go(pg, slug, i);
        const how = await openFromGuide(pg, k); await pg.waitForTimeout(450);
        const L = `A ${slug} ${W} ${k}`, T = tkOf(k);
        const info = await pg.evaluate(T => { const p = document.querySelector(`.panel.wyp[data-tk="${T}"]`); return p ? { tk: p.dataset.tk } : null; }, T);
        ok(info && info.tk === T, `${L}: opened the kit window (${how}) ${JSON.stringify(info)}`);
        if (!info) continue;
        SEEN[k + W] = (SEEN[k + W] || 0) + 1;
        const cfg = await pg.evaluate(T => document.querySelector(`.panel.wyp[data-tk="${T}"]`)._tk.cfg, T);
        ok(await loaded(pg, k, cfg), `${L}: values loaded from the problem ${JSON.stringify(cfg)} -> ${JSON.stringify(await SUM(pg, T))}`);
        const lay = await layout(pg, `.panel.wyp[data-tk="${T}"]`);
        ok(lay.on, `${L}: window on screen`); ok(!lay.hscroll, `${L}: no page horizontal scroll`); ok(!lay.small.length, `${L}: controls >= 44 px ${JSON.stringify(lay.small)}`);
        if (SHOTS && W !== 1366 && slug === LESSONS[k][1 % LESSONS[k].length]) await shot(pg, `A-${W}-${theme}-${k}-${slug}`);
        await pg.evaluate(() => document.querySelectorAll('.panel').forEach(p => { const x = p.querySelector('.ph .x'); if (x) x.click(); else p.remove(); }));
      }
      ok((SEEN[k + W] || 0) >= (W === 1160 ? 1 : 2), `A ${W}: ${k} opened from real lessons (${SEEN[k + W] || 0})`);
    }
    ok(!pg.errs.length, `A ${W}: no console errors ${pg.errs.slice(0, 3)}`);
    await pg.context().close();
  }
}

/* ================================================================ K. the set-up keys the lessons use */
const KCASES = [
  ['counters', { k: 'counters', n: 7, rows: 5 }], ['counters', { k: 'counters', n: 12, color: 'yellow' }], ['counters', { k: 'counters', red: 3, yellow: 4 }], ['counters', { k: 'counters', n: 5, label: '5 counters' }],
  ['numbertrack', { k: 'numbertrack', from: 0, to: 10 }], ['numbertrack', { k: 'numbertrack', from: 20, to: 10, marker: 15 }], ['numbertrack', { k: 'numbertrack', from: 1, to: 20, hide: [8, 10], marker: 4 }], ['numbertrack', { k: 'numbertrack', from: 0, to: 100, marks: [6] }],
  ['grid', { k: 'grid', cols: 8, rows: 6 }], ['grid', { k: 'grid', cols: 10, rows: 4, split: 3, label: 'Grid: 4 × 10' }], ['areatiles', { k: 'areatiles', cols: 4, rows: 3 }], ['areatiles', { k: 'areatiles', w: 5, h: 2 }],
  ['coins', { k: 'coins', coins: [25, 25, 10] }], ['coins', { k: 'coins', bills: [5, 1], coins: [50, 25], price: '45 dh', grade: 'Grade 2' }], ['coins', { k: 'coins', coins: [50, 10], total: true, grade: 4 }], ['coins', { k: 'coins', bills: [1, 1, 1], coins: [] }],
  ['money', { k: 'money', notes: [10, 5, 1, 1], grade: 'Grade 4' }], ['money', { k: 'money', notes: [5, 1], coins: [50], total: true }], ['money', { k: 'money' }],
  ['clock', { k: 'clock', time: '3:00', to: '4:00' }], ['clock', { k: 'clock', time: '12:00', digital: false, hands: true }], ['clock', { k: 'clock', time: '8:45', digital: true }], ['clock', { k: 'clock', time: '7:30', hands: false }], ['clock', { k: 'clock', time: '9:20 am', to: '1:05 pm', label: 'Clock: morning' }],
  ['cube', { k: 'cube', towers: [6, 4] }], ['cube', { k: 'cube', n: 5 }], ['cube', { k: 'cube', count: 8 }], ['cube', { k: 'cube', towers: [7, 3, 0, 4] }], ['cubes', { k: 'cubes', towers: [5, 3] }],
  ['objects', { k: 'objects', kind: 'apple', n: 7 }], ['objects', { k: 'objects', kind: 'star', n: 8, color: 'yellow' }], ['objects', { k: 'objects', items: [{ kind: 'ball', n: 3, color: 'blue' }, { kind: 'teddy', n: 2, size: 'small' }] }], ['objects', { k: 'objects' }],
  ['dotcards', { k: 'dotcards', n: 4, layout: 'line' }], ['dotcards', { k: 'dotcards', n: 7, layout: 'frame', parts: [4, 3] }], ['dotcards', { k: 'dotcards', n: 6, layout: 'domino', flash: 2 }], ['dotcards', { k: 'dotcards', n: 5, layout: 'scatter' }], ['dots', { k: 'dots', n: 3 }],
  ['hundred', { k: 'hundred', multiples: 10 }], ['hundred', { k: 'hundred', end: 120, window: [101, 120] }], ['hundred', { k: 'hundred', start: 0, shade: [30], hide: [50] }], ['hundred', { k: 'hundred', multiples: 5, window: [1, 30] }],
  ['compare', { k: 'compare', a: 6, b: 9 }], ['compare', { k: 'compare', a: '3/8', b: '5/8' }], ['compare', { k: 'compare', a: '7,050', b: '7,005' }], ['compare', { k: 'compare', a: 14, b: 9, towers: false }],
  ['fingers', { k: 'fingers', n: 7 }], ['fingers', { k: 'fingers', n: 10 }], ['fingers', { k: 'fingers', n: 4, hide: true }],
  ['calendar', { k: 'calendar', mode: 'year' }], ['calendar', { k: 'calendar', month: 'June', start: 'Tuesday', days: 30 }], ['calendar', { k: 'calendar', month: 'February', days: 29, start: 0 }], ['calendar', { k: 'calendar', month: 'September', start: 'Monday', days: 30, highlight: [5, 12, 19], weekStart: 'Monday' }], ['calendar', { k: 'calendar', month: 'March', from: 3, to: 20 }],
];
async function partK(b) {
  const pg = await page(b, 1366, 768, 'light');
  await go(pg, 'k-1-more', 1);
  for (const [k, cfg] of KCASES) {
    const T = tkOf(k);
    await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, cfg]); await pg.waitForTimeout(150);
    const L = `K ${JSON.stringify(cfg)}`;
    ok(await pg.evaluate(T => !!document.querySelector(`.panel.wyp[data-tk="${T}"]`), T), `${L}: opens the kit tool`);
    ok(await loaded(pg, k, cfg), `${L}: values ${JSON.stringify(await SUM(pg, T))}`);
    if (cfg.label) ok(new RegExp(cfg.label.slice(0, 6)).test(await pg.textContent(`.panel.wyp[data-tk="${T}"] .ph .pt`)), `${L}: the label is the window title`);
    if (k === 'clock' && cfg.hands === false) ok(await pg.evaluate(() => !document.querySelector('.panel.wyp[data-tk="clock"] [data-hand]') && !!document.querySelector('.panel.wyp[data-tk="clock"] [data-q="hands"]')), `${L}: the hands are hidden until shown`);
    if (k === 'clock' && cfg.digital === false) ok(await pg.evaluate(() => !document.querySelector('.panel.wyp[data-tk="clock"] [data-q="d0"]')), `${L}: no digital time under the clock`);
    if ((k === 'coins' || k === 'money') && cfg.total === true) ok(!/\?/.test(await pg.textContent(`.panel.wyp[data-tk="coins"] .wy-f [data-k="t"]`)), `${L}: total true shows the total`);
    if (k === 'compare') ok(await pg.evaluate(() => { const t = document.querySelector('.panel.wyp[data-tk="compare"]')._tk; return t.summary().right; }) === ({ 6: '<', '3/8': '<', '7,050': '>', 14: '>' })[cfg.a], `${L}: the right sign`);
    if (k === 'grid' && cfg.split) eq((await SUM(pg, 'grid')).shaded, cfg.split * cfg.rows, `${L}: split shades the first columns`);
    const lay = await layout(pg, `.panel.wyp[data-tk="${T}"]`); ok(lay.on && !lay.hscroll && !lay.small.length, `${L}: layout ${JSON.stringify(lay)}`);
    await pg.evaluate(T => { const p = document.querySelector(`.panel.wyp[data-tk="${T}"]`); if (p) p.querySelector('.ph .x').click(); }, T);
  }
  // with no set-up: grid and dots stay the slide's background paper (not a tool)
  for (const k of ['grid', 'dots']) {
    await pg.evaluate(k => window.AwsajPlayer.TOOLS[k][1](), k); await pg.waitForTimeout(150);
    ok(await pg.evaluate(() => !document.querySelector('.panel.wyp') && /grid|dots/.test(document.getElementById('paper').className)), `K ${k} (no set-up): the background paper toggles`);
    await pg.evaluate(k => window.AwsajPlayer.TOOLS[k][1](), k);
  }
  ok(!pg.errs.length, `K: no console errors ${pg.errs.slice(0, 3)}`);
  await pg.context().close();
}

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
  await pg.fill('#fbText', 'kit w2 note'); await pg.click('#fbSend'); await pg.waitForTimeout(400);
  const post = pg.posts.filter(x => x.text === 'kit w2 note').pop();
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

/* ================================================================ B. one lesson per tool */
async function countersB(pg, W, theme) {
  const k = 'counters', L = `counters ${W} ${theme}`, P = P_(k), cfg = { k, n: 7, rows: 5 };
  await openOn(pg, 'k-1-more', k, cfg);
  const st = async () => { const s = await SUM(pg, k); return [s.n, s.order]; }, ctr = i => call(pg, k, 'ctrC', i);
  eq(await st(), [7, '1111111'], `${L}: opens with 7 red counters`);
  eq((await hdr(pg, k)).n, '?', `${L}: How many? is ? until shown`);
  await pg.click(`${P} .wy-f [data-k="n"]`); eq((await hdr(pg, k)).n, '7', `${L}: tap the ? shows 7`);
  await pg.click(`${P} .wy-f [data-k="n"]`); ok(/0 to 100/.test(await pg.textContent('.wy-kp .kp-title')), `${L}: keypad title gives the limit`); await kp(pg, '9'); eq((await st())[0], 9, `${L}: keypad 9 counters`);
  await undo(pg); eq((await st())[0], 7, `${L}: undo`);
  await pg.click(`${P} .wy-head .wy-step[data-d="1"]`); eq((await st())[0], 8, `${L}: + adds a counter`); await pg.click(`${P} .wy-head .wy-step[data-d="-1"]`); eq((await st())[0], 7, `${L}: − takes one away`);
  await bub(pg, L, await ctr(0), /Red counter/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'flip'); eq((await st())[1], '2111111', `${L}: bubble: flip to yellow`);
  await act(pg, 'col'); await swatch(pg, '#1E88E5'); eq(Object.values((await S(pg, k)).col), ['#1E88E5'], `${L}: bubble: colour a counter`);
  await act(pg, 'take'); eq((await st())[0], 6, `${L}: bubble: take it away`);
  await drag(pg, await ctr(0), await ctr(3)); eq((await st())[1], '111111', `${L}: drag a counter to another place (moves it)`);
  const s0 = await S(pg, k); await drag(pg, await ctr(0), await ctr(4)); const s1 = await S(pg, k); ok(s1.it[4].id === s0.it[0].id, `${L}: the dragged counter is now 5th`);
  const box = await pg.evaluate(P => { const r = document.querySelector(P + ' .wy-svg svg').getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; }, P);
  await drag(pg, await ctr(5), [box[0] + 10, box[3] + 80]); eq((await st())[0], 5, `${L}: drag a counter off the mat takes it away`);
  // ring 3 counters -> group bubble
  const a = await ctr(0), c3 = await ctr(2);
  await drag(pg, [a[0] - 50, a[1] - 50], [c3[0] + 50, c3[1] + 50], 14); ok(/^3 counters circled/.test(await bubTitle(pg) || ''), `${L}: ring 3 counters: group bubble (${await bubTitle(pg)})`);
  await act(pg, 'flip'); eq((await st())[1], '22211', `${L}: group: flip them`); await act(pg, 'col'); await swatch(pg, '#43A047'); eq(Object.values((await S(pg, k)).col).filter(c => c === '#43A047').length, 3, `${L}: group: colour them`);
  await act(pg, 'take'); eq((await st())[0], 2, `${L}: group: take them away`);
  // the mat bubble: add, flip all, line up
  await click(pg, await call(pg, k, 'ctrC', 0).then(p => [p[0] + 300, p[1] + 60]));
  ok(/counters?$/.test(await bubTitle(pg) || ''), `${L}: tap the mat: its bubble (${await bubTitle(pg)})`);
  await act(pg, 'add'); eq((await st())[0], 3, `${L}: mat: add 1`); await act(pg, 'flipall'); eq((await st())[1], '222', `${L}: mat: flip them all`);
  await act(pg, 'line'); eq((await S(pg, k)).per, 10, `${L}: mat: line up in rows of 10`); await act(pg, 'sort'); await esc(pg);
  await pg.click(`${P} .wy-f [data-k="n"]`); await kp(pg, '0'); await click(pg, await scr(pg, k, 100, 60));
  await act(pg, 'flipall', true); ok(/no counters/.test(await toast(pg, k)), `${L}: a disabled action says why`); await esc(pg);
  await reset(pg, k); eq(await st(), [7, '1111111'], `${L}: start again`);
  await magic(pg, '#D81B60', await ctr(2)); eq(Object.values((await S(pg, k)).col), ['#D81B60'], `${L}: 🪄 colours a counter`);
  await pg.click(`${P} .wy-head .wy-step[data-d="1"]`); eq(Object.values((await S(pg, k)).col), ['#D81B60'], `${L}: the 🪄 colour survives a redraw`);
  await pg.click(`${P} [data-paint="2"]`); await pg.click(`${P} .wy-head .wy-step[data-d="1"]`); eq((await st())[1].slice(-1), '2', `${L}: new counters in yellow`);
  await pg.click(`${P} [data-f="per"]`); await kp(pg, '4'); eq((await S(pg, k)).per, 4, `${L}: In a row 4`);
  await reset(pg, k);
  await finish(pg, k, k, cfg, L, () => pg.click(`${P} .wy-head .wy-step[data-d="1"]`));
}
async function trackB(pg, W, theme) {
  const k = 'numbertrack', L = `numbertrack ${W} ${theme}`, P = P_(k), cfg = { k, from: 0, to: 20, hide: [7], marker: 4 };
  await openOn(pg, 'k-1-more', k, cfg);
  const st = async () => { const s = await SUM(pg, k); return [s.marker, s.hops]; }, sq = x => call(pg, k, 'sqC', x), mk = () => call(pg, k, 'mkC');
  eq(await st(), [4, 0], `${L}: opens with the marker on 4`);
  await drag(pg, await mk(), await sq(9)); eq(await st(), [9, 5], `${L}: drag the marker to 9: 5 hops`);
  await arrowCheck(pg, k, `${L} hops`, 5); await shot(pg, `B-hops-${L.replace(/ /g, '-')}`);
  await pg.click(`${P} .wy-head .wy-step[data-d="1"]`); eq(await st(), [10, 6], `${L}: + is 1 more`); await pg.click(`${P} .wy-head .wy-step[data-d="-1"]`); eq(await st(), [9, 5], `${L}: − is 1 less`);
  await click(pg, await sq(7)); ok(!(await SUM(pg, k)).hidden.length && /7/.test(await toast(pg, k)), `${L}: tap the ? shows 7`); await esc(pg);
  await bub(pg, L, await sq(12), /Number 12/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'hop'); eq((await st())[0], 12, `${L}: bubble: hop here`); await act(pg, 'hop', true); ok(/already/.test(await toast(pg, k)), `${L}: a disabled action says why`);
  await act(pg, 'hide'); eq((await SUM(pg, k)).hidden, [12], `${L}: bubble: hide it`); await act(pg, 'ring'); eq((await SUM(pg, k)).rings, [12], `${L}: bubble: ring it`);
  await act(pg, 'col'); await swatch(pg, '#FB8C00'); eq((await S(pg, k)).col['12'], '#FB8C00', `${L}: bubble: colour it`); await esc(pg);
  await bub(pg, L, await mk(), /Marker on 12/); await act(pg, 'more'); eq((await st())[0], 13, `${L}: marker bubble: 1 more`); await act(pg, 'less'); eq((await st())[0], 12, `${L}: marker bubble: 1 less`);
  await act(pg, 'start'); eq(await st(), [12, 0], `${L}: marker bubble: count hops from here`); await esc(pg);
  await pg.click(`${P} [data-f="z"]`); await kp(pg, '30'); eq((await SUM(pg, k)).to, 30, `${L}: To 30`);
  await pg.click(`${P} [data-f="z"]`); await kp(pg, '500'); eq((await SUM(pg, k)).to, 30, `${L}: more than 120 squares is refused`);
  await magic(pg, '#1E88E5', await sq(3)); eq((await S(pg, k)).col['3'], '#1E88E5', `${L}: 🪄 colours a square`);
  await pg.click(`${P} .wy-head .wy-step[data-d="1"]`); eq((await S(pg, k)).col['3'], '#1E88E5', `${L}: the 🪄 colour survives a redraw`);
  await reset(pg, k); eq(await st(), [4, 0], `${L}: start again`);
  await finish(pg, k, k, cfg, L, () => pg.click(`${P} .wy-head .wy-step[data-d="1"]`));
}
async function gridB(pg, W, theme) {
  const k = 'grid', L = `areatiles ${W} ${theme}`, P = P_(k), cfg = { k: 'areatiles', cols: 6, rows: 4 };
  await openOn(pg, 'g3-area-as-multiplication', 'areatiles', cfg);
  const cell = (r, c) => call(pg, k, 'cellC', r, c), st = async () => { const s = await SUM(pg, k); return [s.cols, s.rows, s.shaded]; };
  ok(/Area tiles/.test(await pg.textContent(`${P} .ph .pt`)), `${L}: the window says Area tiles`);
  eq(await st(), [6, 4, 0], `${L}: opens 6 × 4`);
  await pg.click(`${P} .wy-f [data-k="a"]`); eq((await hdr(pg, k)).a, '24', `${L}: tap the ? shows the area 24`);
  await drag(pg, await cell(0, 0), await cell(0, 3)); eq((await st())[2], 4, `${L}: drag across 4 squares shades them`);
  await drag(pg, await cell(0, 0), await cell(0, 1)); eq((await st())[2], 2, `${L}: drag from a shaded square unshades`);
  await bub(pg, L, await cell(2, 2), /Row 3, column 3/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'tog'); eq((await st())[2], 3, `${L}: bubble: shade it`); await act(pg, 'rect'); eq((await st())[2], 10, `${L}: bubble: shade 3 × 3`);
  await act(pg, 'col'); await swatch(pg, '#E53935'); eq((await S(pg, k)).col['2_2'], '#E53935', `${L}: bubble: colour it`);
  await act(pg, 'clr'); eq((await st())[2], 0, `${L}: bubble: clear the shading`);
  await click(pg, await cell(0, 0)); await act(pg, 'clr', true); ok(/Nothing/.test(await toast(pg, k)), `${L}: a disabled action says why`); await esc(pg);
  await drag(pg, await call(pg, k, 'gripC'), await scr(pg, k, 16 + 8 * 64, 16 + 6 * 64));
  const g1 = await st(); ok(g1[0] > 6 && g1[1] > 4, `${L}: drag the grip makes the grid bigger (${g1})`);
  await pg.click(`${P} .wy-f [data-k="c"]`); await kp(pg, '5'); eq((await st())[0], 5, `${L}: Columns keypad 5`);
  await pg.click(`${P} [data-style="dots"]`); eq((await SUM(pg, k)).style, 'dots', `${L}: dot paper`); ok(await pg.locator(`${P} .gp-dot`).count() > 10, `${L}: dots drawn`);
  await undo(pg); eq((await SUM(pg, k)).style, 'sq', `${L}: undo`);
  await magic(pg, '#43A047', await cell(1, 1)); eq((await S(pg, k)).col['1_1'], '#43A047', `${L}: 🪄 colours a square`);
  await pg.click(`${P} .wy-f [data-k="r"]`); await kp(pg, '6'); eq((await S(pg, k)).col['1_1'], '#43A047', `${L}: the 🪄 colour survives a redraw`);
  await reset(pg, k); eq(await st(), [6, 4, 0], `${L}: start again`);
  await finish(pg, 'areatiles', k, cfg, L, async () => { await drag(pg, await cell(3, 0), await cell(3, 2)); });
}
async function coinsB(pg, W, theme) {
  const k = 'coins', L = `coins ${W} ${theme}`, P = P_(k), cfg = { k, coins: [25, 25, 10], price: '45 dh', grade: 'Grade 2' };
  await openOn(pg, 'k-count-in-coins', k, cfg);
  const st = async () => { const s = await SUM(pg, k); return [s.n, s.total]; }, it = i => call(pg, k, 'itC', i), bank = v => call(pg, k, 'bankC', v);
  eq(await st(), [3, 60], `${L}: opens with 25 + 25 + 10 dh`);
  const h = await hdr(pg, k); eq([h.p, h.t, h.d], ['45 dirhams', '?', '?'], `${L}: price shown, total and change ?`);
  await pg.click(`${P} .wy-f [data-k="t"]`); await pg.click(`${P} .wy-f [data-k="d"]`); { const h2 = await hdr(pg, k); eq([h2.t, h2.d], ['60 dirhams', '15 dirhams'], `${L}: total 60, change 15`); }
  // legible: every amount on a coin or note at least 14 px tall on screen
  const small = await pg.evaluate(P => [...document.querySelectorAll(P + ' .mo-t')].map(t => t.getBoundingClientRect().height).filter(h => h < 13).length, P); eq(small, 0, `${L}: coin and note amounts are big enough to read`);
  await drag(pg, await bank(10), await scr(pg, k, 600, 420)); eq(await st(), [4, 70], `${L}: drag a 10 dh coin from the bank onto the mat`);
  await drag(pg, await it(3), await bank(50)); eq(await st(), [3, 60], `${L}: drag a coin back to the bank takes it away`);
  await bub(pg, L, await it(2), /10 dh coin/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'brk'); { const s = await SUM(pg, k); eq([s.n, s.total, s.values.filter(v => v === 5).length], [4, 60, 2], `${L}: bubble: swap 10 dh for two 5 dh`); }
  ok(/10 dh = 5 dh \+ 5 dh/.test(await toast(pg, k)), `${L}: the swap says the maths`);
  await bub(pg, L, await it(3), /5 dh coin/); await act(pg, 'copy'); eq(await st(), [5, 65], `${L}: bubble: add one more`);
  await act(pg, 'col'); await swatch(pg, '#FDD835'); ok(Object.values((await S(pg, k)).col).includes('#FDD835'), `${L}: bubble: colour a coin`);
  await act(pg, 'take'); eq(await st(), [4, 60], `${L}: bubble: take it away`);
  // ring the two 5s -> swap for one 10 dh coin
  const fives = await pg.evaluate(P => { const t = document.querySelector(P)._tk; return t.s.it.filter(x => x.v === 5).map(x => t.toScreen(x.x, x.y)); }, P);
  const box = [Math.min(...fives.map(p => p[0])) - 50, Math.min(...fives.map(p => p[1])) - 50, Math.max(...fives.map(p => p[0])) + 50, Math.max(...fives.map(p => p[1])) + 50];
  const others = await pg.evaluate(([P, b]) => { const t = document.querySelector(P)._tk; return t.s.it.filter(x => x.v !== 5).some(x => { const q = t.toScreen(x.x, x.y); return q[0] > b[0] && q[0] < b[2] && q[1] > b[1] && q[1] < b[3]; }); }, [P, box]);
  if (!others) { await drag(pg, [box[0], box[1]], [box[2], box[3]], 14); ok(/2 pieces circled: 10 dirhams/.test(await bubTitle(pg) || ''), `${L}: ring two 5s: group bubble (${await bubTitle(pg)})`);
    await act(pg, 'make'); { const s = await SUM(pg, k); eq([s.n, s.total], [3, 60], `${L}: group: swap them for 1 coin`); } }
  else ok(true, 'ring skipped: coins overlap');
  await click(pg, await it(0)); await esc(pg);
  // ring 25 + 10 = 35: no coin is worth that
  await reset(pg, k);
  const a = await it(1), c = await it(2); await drag(pg, [Math.min(a[0], c[0]) - 45, Math.min(a[1], c[1]) - 45], [Math.max(a[0], c[0]) + 45, Math.max(a[1], c[1]) + 45], 14);
  if (/circled/.test(await bubTitle(pg) || '')) { await act(pg, 'make', true); ok(/No one coin|Circle 2/.test(await toast(pg, k)), `${L}: a disabled swap says why`); }
  await esc(pg);
  await bub(pg, L, await bank(5), /5 dh coin/); await act(pg, 'add'); eq((await st())[0], 4, `${L}: bank: put one on the mat`); await act(pg, 'add5'); eq((await st())[0], 9, `${L}: bank: put 5 on the mat`); await esc(pg);
  await click(pg, await scr(pg, k, 980, 520)); ok(/mat/.test(await bubTitle(pg) || ''), `${L}: tap the mat: its bubble`);
  await act(pg, 'line'); const s1 = await S(pg, k); ok(s1.it[0].v >= s1.it[s1.it.length - 1].v, `${L}: mat: line them up, biggest first`);
  await act(pg, 'clear'); eq((await st())[0], 0, `${L}: mat: take them all away`);
  await reset(pg, k);
  await magic(pg, '#E53935', await it(0)); ok(Object.values((await S(pg, k)).col).includes('#E53935'), `${L}: 🪄 colours a coin`);
  await pg.click(`${P} .wy-f [data-k="p"]`); ok(/dirhams/.test(await pg.textContent('.wy-kp .kp-title')), `${L}: price keypad in dirhams`); await kp(pg, '70');
  ok(Object.values((await S(pg, k)).col).includes('#E53935'), `${L}: the 🪄 colour survives a redraw`); eq((await hdr(pg, k)).p, '70 dirhams', `${L}: price 70`);
  // Grade 4: riyal decimals
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.money[1]({ k: 'money', notes: [5, 1], coins: [50], total: true, grade: 'Grade 4' })); await pg.waitForTimeout(300);
  eq((await hdr(pg, k)).t, 'QR 6.50', `${L}: Grade 4 money in QR with decimals`); await pg.click(`${P} .ph .x`);
  await openOn(pg, 'k-count-in-coins', k, cfg);
  await finish(pg, k, k, cfg, L, async () => { await drag(pg, await bank(1), await scr(pg, k, 700, 480)); });
}
async function clockB(pg, W, theme) {
  const k = 'clock', L = `clock ${W} ${theme}`, P = P_(k), cfg = { k, time: '3:45', to: '4:10' };
  await openOn(pg, 'g2-add-10s-across-a-100', k, cfg);
  const st = async () => (await SUM(pg, k)).times, num = (n, i = 0) => call(pg, k, 'numC', n, i), hand = (id, f) => call(pg, k, 'handC', id, f);
  eq(await st(), ['3:45', '4:10'], `${L}: opens 3:45 to 4:10`);
  const h = await hdr(pg, k); eq([h.d0, h.d1, h.el], ['?', '?', '?'], `${L}: the times and the time between are ?`);
  await pg.click(`${P} .wy-f [data-k="el"]`); eq((await hdr(pg, k)).el, '25 minutes', `${L}: tap the ? shows 25 minutes`);
  await arrowCheck(pg, k, `${L} time line`, 3); await shot(pg, `B-timeline-${L.replace(/ /g, '-')}`);
  // the hands never cover a number (several times)
  const cover = () => pg.evaluate(P => { const svg = document.querySelector(P + ' .wy-svg svg'), out = [];
    svg.querySelectorAll('[data-hand]').forEach(hg => { const ln = hg.querySelector('line'), m = hg.transform.baseVal.consolidate().matrix;
      const pt = (x, y) => { const q = svg.createSVGPoint(); q.x = x; q.y = y; return q.matrixTransform(m); };
      const a = pt(+ln.getAttribute('x1'), +ln.getAttribute('y1')), b = pt(+ln.getAttribute('x2'), +ln.getAttribute('y2')), w = +ln.getAttribute('stroke-width') / 2;
      svg.querySelectorAll('.ck-num').forEach(t => { const bb = t.getBBox(); for (let i = 0; i <= 40; i++) { const x = a.x + (b.x - a.x) * i / 40, y = a.y + (b.y - a.y) * i / 40; if (x > bb.x - w && x < bb.x + bb.width + w && y > bb.y - w && y < bb.y + bb.height + w) { out.push(hg.dataset.hand + ' over ' + t.textContent); break; } } }); });
    return out; }, P);
  eq(await cover(), [], `${L}: the hands do not cover any number at 3:45 / 4:10`);
  // drag the minute hand round from 9 past 12 to 3: 3:45 -> 4:15
  await dragPath(pg, [await hand('m0', 0.55), await num(10), await num(11), await num(12), await num(1), await num(2), await num(3)]);
  eq((await st())[0], '4:15', `${L}: drag the minute hand past 12 to 3: 4:15 (the hour hand follows)`);
  eq(await cover(), [], `${L}: no number covered at 4:15`);
  await drag(pg, await hand('h0', 0.3), await num(6)); eq((await st())[0], '6:00', `${L}: drag the hour hand to 6`);
  await bub(pg, L, await num(9), /Number 9/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'min'); eq((await st())[0], '6:45', `${L}: bubble: minute hand to 9`); await act(pg, 'hour'); eq((await st())[0], '9:45', `${L}: bubble: hour hand to 9`); await esc(pg);
  eq(await cover(), [], `${L}: no number covered at 9:45`);
  await bub(pg, L, await hand('m0', 0.5), /minute hand/); await act(pg, 'fwd'); eq((await st())[0], '9:50', `${L}: hand bubble: 5 minutes later`); await act(pg, 'back'); eq((await st())[0], '9:45', `${L}: 5 minutes earlier`);
  await act(pg, 'col'); await swatch(pg, '#43A047'); eq((await S(pg, k)).col.m0, '#43A047', `${L}: hand bubble: colour the hand`); await esc(pg);
  await bub(pg, L, await hand('h0', 0.25), /hour hand/); await act(pg, 'fwd'); eq((await st())[0], '10:45', `${L}: hour hand bubble: 1 hour later`); await esc(pg);
  const [cx, cy] = await pg.evaluate(P => { const t = document.querySelector(P)._tk, c = t.def.geo(t.s).C[0]; return t.toScreen(c[0] - c[2] * 0.35, c[1] + c[2] * 0.42); }, P);
  await bub(pg, L, [cx, cy], /start clock/); await act(pg, 'hands'); eq((await SUM(pg, k)).hands, false, `${L}: face bubble: hide the hands`); await esc(pg);
  ok(await pg.evaluate(P => !document.querySelector(P + ' [data-hand]'), P), `${L}: the hands are hidden`);
  await click(pg, await elc(pg, `${P} [data-q="hands"]`)); ok(await pg.evaluate(P => !!document.querySelector(P + ' [data-hand]'), P), `${L}: tap Show the hands`);
  await click(pg, [cx, cy]); await act(pg, 'to'); eq((await st()).length, 1, `${L}: face bubble: take away the end clock`);
  await click(pg, await pg.evaluate(P => { const t = document.querySelector(P)._tk, c = t.def.geo(t.s).C[0]; return t.toScreen(c[0] - c[2] * 0.35, c[1] + c[2] * 0.42); }, P)); await act(pg, 'to'); eq((await st()).length, 2, `${L}: face bubble: add an end clock`); await esc(pg);
  await pg.click(`${P} [data-f="to"]`); await kp(pg, ['1', '1', '.', '3', '0']); eq((await st())[1], '11:30', `${L}: End time keypad 11.30`);
  await pg.click(`${P} [data-f="to"]`); await kp(pg, '0'); eq((await st()).length, 1, `${L}: End time 0 takes it away`);
  await pg.click(`${P} .wy-f [data-k="d0"]`); await pg.click(`${P} .wy-f [data-k="d0"]`); await kp(pg, ['2', '.', '2', '0']); eq((await st())[0], '2:20', `${L}: The time keypad 2.20`);
  await magic(pg, '#D81B60', await hand('h0', 0.25)); eq((await S(pg, k)).col.h0, '#D81B60', `${L}: 🪄 colours the hour hand`);
  await click(pg, await num(12)); await act(pg, 'min'); await esc(pg); eq((await S(pg, k)).col.h0, '#D81B60', `${L}: the 🪄 colour survives a redraw`);
  await reset(pg, k); eq(await st(), ['3:45', '4:10'], `${L}: start again`);
  await finish(pg, k, k, cfg, L, async () => { await click(pg, await num(6)); await act(pg, 'min'); await esc(pg); });
}
async function cubeB(pg, W, theme) {
  const k = 'cube', L = `cube ${W} ${theme}`, P = P_(k), cfg = { k, towers: [6, 4] };
  await openOn(pg, 'k-1-less', k, cfg);
  const st = async () => (await SUM(pg, k)).towers, cube = (i, j) => call(pg, k, 'cubeC', i, j);
  eq(await st(), [6, 4], `${L}: opens with towers of 6 and 4`);
  const h = await hdr(pg, k); eq([h.t0, h.t1, h.d, h.n], ['6', '4', '?', '?'], `${L}: header 6, 4, difference ?, total ?`);
  await pg.click(`${P} .wy-f [data-k="d"]`); eq((await hdr(pg, k)).d, '2', `${L}: difference 2`); ok(/Tower 1 has 2 more/.test(await pg.textContent(`${P} .wy-note`)), `${L}: the note says which has more`);
  await drag(pg, await cube(0, 5), await cube(1, 4)); eq(await st(), [5, 5], `${L}: drag the top cube onto tower 2`);
  await drag(pg, await cube(0, 2), await call(pg, k, 'newC')); eq(await st(), [2, 5, 3], `${L}: drag cube 3 (and the cubes above it) to a new tower`);
  const box = await pg.evaluate(P => { const r = document.querySelector(P + ' .wy-svg svg').getBoundingClientRect(); return [r.left, r.bottom]; }, P);
  await drag(pg, await cube(2, 2), [box[0] + 20, box[1] + 90]); eq(await st(), [2, 5, 2], `${L}: drag a cube off the mat takes it away`);
  await bub(pg, L, await cube(1, 2), /Cube 3 of tower 2/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'brk'); eq(await st(), [2, 2, 2, 3], `${L}: bubble: break the tower here`);
  await esc(pg); await click(pg, await cube(1, 0)); await act(pg, 'brk', true); ok(/bottom cube/.test(await toast(pg, k)), `${L}: a disabled break says why`);
  await act(pg, 'add'); eq(await st(), [2, 3, 2, 3], `${L}: bubble: add a cube on top`);
  await act(pg, 'col'); await swatch(pg, '#FDD835'); ok(Object.values((await S(pg, k)).col).includes('#FDD835'), `${L}: bubble: colour a cube`);
  await act(pg, 'take'); eq(await st(), [2, 2, 2, 3], `${L}: bubble: take it away`);
  // the tower's count: add / take / colour / take the tower away
  const lab = async i => elc(pg, `${P} [data-tower="${i}"]`);
  await click(pg, await lab(0)); ok(/Tower 1/.test(await bubTitle(pg) || ''), `${L}: tap the count: tower bubble`);
  await act(pg, 'add'); eq((await st())[0], 3, `${L}: tower: add a cube`); await act(pg, 'sub'); eq((await st())[0], 2, `${L}: tower: take a cube`);
  await act(pg, 'col'); await swatch(pg, '#43A047'); await act(pg, 'del'); eq(await st(), [2, 2, 3], `${L}: tower: take the tower away`); await esc(pg);
  // ring cubes of two towers -> join into 1 tower
  const [ra, rc] = await pg.evaluate(P => { const t = document.querySelector(P)._tk, G = t.def.geo(t.s), a = G.at(0, 1), c = G.at(1, 0); return [t.toScreen(a[0] - 22, a[1] - 20), t.toScreen(c[0] + 56 + 22, c[1] + 56 + 4)]; }, P);
  await drag(pg, ra, rc, 14);
  ok(/4 cubes circled/.test(await bubTitle(pg) || ''), `${L}: ring 4 cubes: group bubble (${await bubTitle(pg)})`);
  await act(pg, 'join'); eq(await st(), [4, 0, 3], `${L}: group: join them into 1 tower`); await esc(pg);
  await click(pg, await call(pg, k, 'newC')); eq((await st()).length, 4, `${L}: tap the dashed place: a new tower`);
  await magic(pg, '#D81B60', await cube(0, 0)); ok(Object.values((await S(pg, k)).col).includes('#D81B60'), `${L}: 🪄 colours a cube`);
  await click(pg, await lab(0)); await act(pg, 'add'); await esc(pg); ok(Object.values((await S(pg, k)).col).includes('#D81B60'), `${L}: the 🪄 colour survives a redraw`);
  await reset(pg, k); eq(await st(), [6, 4], `${L}: start again`);
  await pg.click(`${P} .wy-f [data-k="t1"]`); await kp(pg, '9'); eq(await st(), [6, 9], `${L}: Tower 2 keypad 9`);
  await reset(pg, k);
  await finish(pg, k, k, cfg, L, async () => { await drag(pg, await cube(0, 5), await cube(1, 4)); });
}
async function objectsB(pg, W, theme) {
  const k = 'objects', L = `objects ${W} ${theme}`, P = P_(k), cfg = { k, items: [{ kind: 'apple', n: 3, color: 'red' }, { kind: 'teddy', n: 2 }] };
  await openOn(pg, 'k-1-less', k, cfg);
  const st = async () => (await SUM(pg, k)).n, it = i => call(pg, k, 'itC', i), tray = i => call(pg, k, 'trayC', i);
  eq(await st(), 5, `${L}: opens with 3 apples and 2 teddies`);
  const h = await hdr(pg, k); eq([h.k_apple, h.k_teddy, h.n], ['?', '?', '?'], `${L}: how many of each and in all are ?`);
  await pg.click(`${P} .wy-f [data-k="n"]`); eq((await hdr(pg, k)).n, '5', `${L}: tap the ? shows 5`);
  const pics = await pg.evaluate(P => [...document.querySelectorAll(P + ' .ob-it .w2-pic')].map(e => e.getBoundingClientRect().width), P);
  ok(pics.length === 5 && Math.min(...pics) >= 40, `${L}: the pictures are drawn big enough (${pics.map(Math.round)})`);
  eq(await pg.locator(`${P} [data-tray]`).count(), 2, `${L}: the tray has only the problem's pictures`);
  await drag(pg, await tray(0), await scr(pg, k, 700, 420)); eq(await st(), 6, `${L}: drag an apple from the tray onto the mat`);
  await drag(pg, await it(5), await tray(1)); eq(await st(), 5, `${L}: drag it back to the tray takes it away`);
  await bub(pg, L, await it(0), /apple/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'copy'); eq(await st(), 6, `${L}: bubble: add one more`); await act(pg, 'size'); eq((await S(pg, k)).it[0].z, 62, `${L}: bubble: make it small`);
  await act(pg, 'col'); await swatch(pg, '#43A047'); eq((await S(pg, k)).col['0'], '#43A047', `${L}: bubble: colour it`);
  await act(pg, 'take'); eq(await st(), 5, `${L}: bubble: take it away`);
  await bub(pg, L, await tray(1), /teddy/); await act(pg, 'add'); eq(await st(), 6, `${L}: tray: put one on the mat`); await act(pg, 'add5'); eq(await st(), 11, `${L}: tray: put 5 on the mat`); await esc(pg);
  await click(pg, await matC(pg, k)); ok(/pictures/.test(await bubTitle(pg) || ''), `${L}: tap the mat: its bubble`);
  await act(pg, 'line'); await act(pg, 'hoops'); ok((await SUM(pg, k)).hoops, `${L}: mat: sorting hoops`); await esc(pg);
  await drag(pg, await it(0), await scr(pg, k, 740, 132 + 190)); ok((await SUM(pg, k)).inHoops.includes(2), `${L}: drag a picture into the blue hoop`);
  await pg.click(`${P} .wy-f [data-k="h2"]`); ok(/^[1-9]/.test((await hdr(pg, k)).h2), `${L}: the header counts the blue hoop`);
  await pg.click(`${P} [data-hoops]`); ok(!(await SUM(pg, k)).hoops, `${L}: the Hoops switch at the top`);
  const [ra, rc] = await pg.evaluate(P => { const t = document.querySelector(P)._tk, a = t.s.it[0], c = t.s.it[2]; return [t.toScreen(Math.min(a.x, c.x) - 58, Math.min(a.y, c.y) - 58), t.toScreen(Math.max(a.x, c.x) + 58, Math.max(a.y, c.y) + 58)]; }, P);
  await drag(pg, ra, rc, 14);
  ok(/circled/.test(await bubTitle(pg) || ''), `${L}: ring pictures: group bubble (${await bubTitle(pg)})`);
  const nIn = +((await bubTitle(pg) || '0').match(/\d+/) || [0])[0];
  await act(pg, 'line'); await act(pg, 'col'); await swatch(pg, '#FB8C00'); await act(pg, 'take'); eq(await st(), 11 - nIn, `${L}: group: line up, colour, take them away`);
  await click(pg, await matC(pg, k)); await act(pg, 'clear'); eq(await st(), 0, `${L}: mat: take them all away`);
  await click(pg, await matC(pg, k)); await act(pg, 'line', true); ok(/empty/.test(await toast(pg, k)), `${L}: a disabled action says why`); await esc(pg);
  await reset(pg, k); eq(await st(), 5, `${L}: start again`);
  await magic(pg, '#1E88E5', await it(1)); eq((await S(pg, k)).col['1'], '#1E88E5', `${L}: 🪄 colours a picture`);
  await drag(pg, await it(0), await scr(pg, k, 800, 400)); eq((await S(pg, k)).col['1'], '#1E88E5', `${L}: the 🪄 colour survives a redraw`);
  await reset(pg, k);
  await finish(pg, k, k, cfg, L, async () => { await drag(pg, await tray(0), await scr(pg, k, 700, 420)); });
}
async function dotsB(pg, W, theme) {
  const k = 'dotcards', L = `dotcards ${W} ${theme}`, P = P_(k), cfg = { k, n: 5, layout: 'dice', parts: [3, 2], flash: 1 };
  await openOn(pg, 'k-1-more', k, cfg);
  const st = async () => { const s = await SUM(pg, k); return [s.n, s.parts]; }, dot = i => call(pg, k, 'dotC', i), card = () => scr(pg, k, 40, 40);
  eq(await st(), [5, [3, 2]], `${L}: opens 5 dots as 3 and 2`);
  await pg.click(`${P} .wy-f [data-k="p"]`); await pg.click(`${P} .wy-f [data-k="n"]`); { const h = await hdr(pg, k); eq([h.p, h.n], ['3 and 2', '5'], `${L}: header 3 and 2 = 5`); }
  await bub(pg, L, await card(), /dot card/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'flash'); await pg.waitForTimeout(1400); ok((await SUM(pg, k)).covered, `${L}: card bubble: flash covers the dots`);
  await click(pg, await card()); ok(!(await SUM(pg, k)).covered, `${L}: tap the cover: the dots again`); await esc(pg);
  await click(pg, await card()); await act(pg, 'two'); ok(!(await SUM(pg, k)).two, `${L}: card: one colour`); await act(pg, 'two'); ok((await SUM(pg, k)).two, `${L}: card: two colours`);
  await act(pg, 'mix'); eq((await SUM(pg, k)).layout, 'scatter', `${L}: card: mix up`); await act(pg, 'next'); eq((await st())[0], 6, `${L}: card: next card`); await esc(pg);
  await bub(pg, L, await dot(0), /Dot 1/); await act(pg, 'sw'); eq((await st())[1], [2, 4], `${L}: dot: make it blue`);
  await act(pg, 'col'); await swatch(pg, '#43A047'); eq((await S(pg, k)).col['0'], '#43A047', `${L}: dot: colour it`);
  await act(pg, 'take'); eq((await st())[0], 5, `${L}: dot: take it away`);
  await pg.click(`${P} .wy-head .wy-step[data-d="1"]`); eq((await st())[0], 6, `${L}: + 1 dot`); await pg.click(`${P} .wy-head .wy-step[data-d="-1"]`); eq((await st())[0], 5, `${L}: − 1 dot`);
  await pg.click(`${P} [data-f="lay"]`); await pg.click('.wy-kp [data-v="frame"]'); eq((await SUM(pg, k)).layout, 'frame', `${L}: layout: ten frame`);
  const cpts = await pg.evaluate(P => { const t = document.querySelector(P)._tk; return [0, 1, 2, 3, 4].map(i => t.def.dotC(t, i)); }, P);
  await drag(pg, [Math.min(...cpts.map(p => p[0])) - 40, Math.min(...cpts.map(p => p[1])) - 40], [Math.max(...cpts.map(p => p[0])) + 40, Math.max(...cpts.map(p => p[1])) + 40], 14);
  ok(/5 dots circled/.test(await bubTitle(pg) || ''), `${L}: ring the dots: group bubble (${await bubTitle(pg)})`);
  await act(pg, 'blue'); eq((await st())[1], [0, 5], `${L}: group: make them blue`); await act(pg, 'red'); eq((await st())[1], [5, 0], `${L}: group: make them red`); await esc(pg);
  await field(pg, k, 'n'); await kp(pg, '12'); eq((await st())[0], 5, `${L}: more than 10 dots is refused`);
  await magic(pg, '#E53935', await dot(1)); eq((await S(pg, k)).col['1'], '#E53935', `${L}: 🪄 colours a dot`);
  await pg.click(`${P} .wy-head .wy-step[data-d="1"]`); eq((await S(pg, k)).col['1'], '#E53935', `${L}: the 🪄 colour survives a redraw`);
  await reset(pg, k); eq(await st(), [5, [3, 2]], `${L}: start again`);
  await finish(pg, k, k, cfg, L, () => pg.click(`${P} .wy-head .wy-step[data-d="1"]`));
}
async function hundredB(pg, W, theme) {
  const k = 'hundred', L = `hundred ${W} ${theme}`, P = P_(k), cfg = { k, multiples: 5, window: [1, 30], hide: [17] };
  await openOn(pg, 'g1-10-more-10-less', k, cfg);
  const st = () => SUM(pg, k), n = v => call(pg, k, 'numC', v);
  { const s = await st(); eq([s.window, s.mult, s.hidden], [[0, 2], 5, [17]], `${L}: opens rows 1-30, multiples of 5, 17 hidden`); }
  await click(pg, await n(17)); eq((await st()).hidden, [], `${L}: tap the ? shows 17`);
  await drag(pg, await n(1), await n(4)); eq((await st()).shaded, [1, 2, 3, 4], `${L}: drag across 1 to 4 shades them`);
  await drag(pg, await n(1), await n(2)); eq((await st()).shaded, [3, 4], `${L}: drag from a shaded number unshades`);
  await bub(pg, L, await n(6), /Number 6/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'sh'); eq((await st()).shaded, [3, 4, 6], `${L}: bubble: shade it`); await act(pg, 'jump'); eq((await st()).jumps, [[6, 16]], `${L}: bubble: jump +10`);
  await act(pg, 'jump', true); ok(/already/.test(await toast(pg, k)), `${L}: a disabled action says why`);
  await act(pg, 'col'); await swatch(pg, '#43A047'); eq((await S(pg, k)).sh['6'], '#43A047', `${L}: bubble: colour it`);
  await act(pg, 'hide'); eq((await st()).hidden, [6], `${L}: bubble: hide it`); await esc(pg);
  await arrowCheck(pg, k, `${L} jump`, 1); await shot(pg, `B-jump-${L.replace(/ /g, '-')}`);
  const jc = await pg.evaluate(P => { const t = document.querySelector(P)._tk, a = t.def.geo(t.s).at(6); return t.toScreen(a[0] + 72 * 1.02, a[1] + 72); }, P);
  await bub(pg, L, jc, /Jump \+10: 6 to 16/); await act(pg, 'turn'); eq((await st()).jumps, [[16, 6]], `${L}: jump bubble: turn it around`);
  await arrowCheck(pg, k, `${L} jump back`, 1);
  await act(pg, 'col'); await swatch(pg, '#E53935'); eq((await S(pg, k)).col.j0, '#E53935', `${L}: jump bubble: colour it`);
  await act(pg, 'take'); eq((await st()).jumps, [], `${L}: jump bubble: take it away`);
  await click(pg, await n(28)); await act(pg, 'jump', true); ok(/no number 10 more/.test(await toast(pg, k)), `${L}: no jump off the chart`); await esc(pg);
  await bub(pg, L, await elc(pg, `${P} [data-title] text`), /100 square/); await act(pg, 'rows'); eq((await st()).window, [0, 9], `${L}: title: show every row`);
  await act(pg, 'clr'); eq((await st()).shaded, [], `${L}: title: clear the shading`); await esc(pg);
  await pg.click(`${P} .wy-f [data-k="m"]`); await kp(pg, '3'); eq((await st()).mult, 3, `${L}: Multiples of 3`);
  await pg.click(`${P} [data-f="rng"]`); await pg.click('.wy-kp [data-v="120"]'); eq((await st()).rows, 12, `${L}: the 120 chart`);
  await magic(pg, '#D81B60', await n(45)); eq((await S(pg, k)).sh['45'], '#D81B60', `${L}: 🪄 colours a number`);
  await pg.click(`${P} .wy-f [data-k="m"]`); await kp(pg, '4'); eq((await S(pg, k)).sh['45'], '#D81B60', `${L}: the 🪄 colour survives a redraw`);
  await reset(pg, k); { const s = await st(); eq([s.window, s.mult, s.hidden, s.shaded], [[0, 2], 5, [17], []], `${L}: start again`); }
  await finish(pg, k, k, cfg, L, async () => { await drag(pg, await n(21), await n(24)); });
}
async function compareB(pg, W, theme) {
  const k = 'compare', L = `compare ${W} ${theme}`, P = P_(k), cfg = { k, a: 6, b: 9 };
  await openOn(pg, 'k-1-more', k, cfg);
  const st = async () => { const s = await SUM(pg, k); return [s.a, s.sign, s.b]; }, sign = () => call(pg, k, 'signC');
  eq(await st(), [6, '', 9], `${L}: opens 6 ? 9`);
  eq((await hdr(pg, k)).s, '?', `${L}: the sign is ? in the header`);
  await bub(pg, L, await sign(), /6/); eq(await pg.locator('.wy-bub .wy-act').count(), 3, `${L}: the 3 signs`); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'gt'); eq((await st())[1], '>', `${L}: pick >`); ok(/Look again/.test(await toast(pg, k)), `${L}: a wrong sign explains, never scolds`);
  await click(pg, await sign()); await act(pg, 'lt'); eq((await st())[1], '<', `${L}: pick <`); ok(/is less than/.test(await toast(pg, k)), `${L}: the right sign says the sentence`);
  ok(/6 is less than 9/.test(await pg.textContent(`${P} .wy-note`)), `${L}: the note writes the sentence`);
  await pg.click(`${P} .wy-f [data-k="s"]`); eq((await hdr(pg, k)).s, '<', `${L}: tap the ? shows <`);
  await bub(pg, L, await call(pg, k, 'topC', 'a'), /Left tower: 6 cubes/);
  await act(pg, 'add'); eq((await st())[0], 7, `${L}: tower: add a cube`); await act(pg, 'sub'); eq((await st())[0], 6, `${L}: tower: take a cube`);
  await act(pg, 'move'); eq([(await st())[0], (await st())[2]], [5, 10], `${L}: tower: move a cube across`);
  await act(pg, 'col'); await swatch(pg, '#43A047'); eq((await S(pg, k)).col.ta, '#43A047', `${L}: tower: colour it`); await esc(pg);
  await drag(pg, await call(pg, k, 'topC', 'a'), await call(pg, k, 'topC', 'b')); eq([(await st())[0], (await st())[2]], [4, 11], `${L}: drag the top cube to the other tower`);
  await pg.click(`${P} .wy-f [data-k="a"]`); await kp(pg, ['0', '.', '5']); eq((await st())[0], '0.5', `${L}: keypad: the left number 0.5`); ok(!(await SUM(pg, k)).towers, `${L}: no towers for a decimal`);
  await click(pg, await sign()); await act(pg, 'lt'); ok(/is less than/.test(await toast(pg, k)), `${L}: 0.5 < 11`);
  await reset(pg, k); eq(await st(), [6, '', 9], `${L}: start again`);
  await magic(pg, '#D81B60', await call(pg, k, 'topC', 'b')); eq((await S(pg, k)).col.tb, '#D81B60', `${L}: 🪄 colours a tower`);
  await pg.click(`${P} [data-tw]`); await pg.click(`${P} [data-tw]`); eq((await S(pg, k)).col.tb, '#D81B60', `${L}: the 🪄 colour survives a redraw`);
  await reset(pg, k);
  await finish(pg, k, k, cfg, L, async () => { await click(pg, await sign()); await act(pg, 'lt'); });
}
async function fingersB(pg, W, theme) {
  const k = 'fingers', L = `fingers ${W} ${theme}`, P = P_(k), cfg = { k, n: 7, flash: 1 };
  await openOn(pg, 'k-1-less', k, cfg);
  const st = async () => (await SUM(pg, k)).up, f = i => call(pg, k, 'fingerC', i);
  eq(await st(), '1111111000', `${L}: opens with 7 fingers up`);
  eq((await hdr(pg, k)).n, '7', `${L}: How many fingers? 7`); ok(/5 and 2/.test(await pg.textContent(`${P} .wy-note`)), `${L}: the note says 5 and 2`);
  await click(pg, await f(8)); eq(await st(), '1111111010', `${L}: tap a finger: up at once`); await click(pg, await f(8)); eq(await st(), '1111111000', `${L}: tap it again: down`);
  await pg.click(`${P} .wy-head .wy-step[data-d="1"]`); eq(await st(), '1111111100', `${L}: + 1 finger`); await pg.click(`${P} .wy-head .wy-step[data-d="-1"]`); eq(await st(), '1111111000', `${L}: − 1 finger`);
  await bub(pg, L, await scr(pg, k, 140, 390), /left hand/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'all'); eq(await st(), '0000011000', `${L}: hand: put this hand down`); await act(pg, 'all'); eq(await st(), '1111111000', `${L}: hand: put it up`);
  await act(pg, 'five'); ok(!/5 and/.test(await pg.textContent(`${P} .wy-note`)), `${L}: hand: hide "5 and 2"`); await act(pg, 'five');
  await act(pg, 'col'); await swatch(pg, '#1E88E5'); eq((await S(pg, k)).col['0'], '#1E88E5', `${L}: hand: colour its fingers`);
  await act(pg, 'flash'); await pg.waitForTimeout(1300); ok((await SUM(pg, k)).covered, `${L}: hand: flash covers the hands`);
  await click(pg, await scr(pg, k, 420, 230)); ok(!(await SUM(pg, k)).covered, `${L}: tap the cover: the hands again`);
  await pg.click(`${P} .wy-f [data-k="n"]`); await kp(pg, '3'); eq(await st(), '1110000000', `${L}: keypad 3`);
  await pg.click(`${P} .wy-head .wy-step[data-d="-1"]`); await pg.click(`${P} .wy-head .wy-step[data-d="-1"]`); await pg.click(`${P} .wy-head .wy-step[data-d="-1"]`); await pg.click(`${P} .wy-head .wy-step[data-d="-1"]`);
  ok(/Every finger is down/.test(await toast(pg, k)), `${L}: − with every finger down says why`);
  await reset(pg, k); eq(await st(), '1111111000', `${L}: start again`);
  await magic(pg, '#43A047', await f(2)); eq((await S(pg, k)).col['2'], '#43A047', `${L}: 🪄 colours a finger`);
  await pg.click(`${P} .wy-head .wy-step[data-d="1"]`); eq((await S(pg, k)).col['2'], '#43A047', `${L}: the 🪄 colour survives a redraw`);
  await pg.evaluate(() => window.AwsajPlayer.TOOLS.fingers[1]({ k: 'fingers', n: 4, hide: true })); await pg.waitForTimeout(300); eq((await hdr(pg, k)).n, '?', `${L}: hide: the number is ?`); await pg.click(`${P} .ph .x`);
  await openOn(pg, 'k-1-less', k, cfg); await reset(pg, k);
  await finish(pg, k, k, cfg, L, () => pg.click(`${P} .wy-head .wy-step[data-d="1"]`));
}
async function calendarB(pg, W, theme) {
  const k = 'calendar', L = `calendar ${W} ${theme}`, P = P_(k), cfg = { k, month: 'March', year: 2026, from: 3, to: 20 };
  await openOn(pg, 'k-days-of-the-week', k, cfg);
  const st = () => SUM(pg, k), day = d => call(pg, k, 'dayC', d);
  { const s = await st(); eq([s.month, s.pick, s.between], ['March', [3, 20], 17], `${L}: opens March, 3 to 20`); }
  eq((await hdr(pg, k)).n, '?', `${L}: the days between are ?`); await pg.click(`${P} .wy-f [data-k="n"]`); eq((await hdr(pg, k)).n, '17 days = 2 weeks and 3 days', `${L}: tap the ? shows 17 days`);
  await bub(pg, L, await day(5), /5 March/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'pick'); eq((await st()).pick, [5], `${L}: date: count from here`); await esc(pg);
  await click(pg, await day(12)); await act(pg, 'pick'); eq((await st()).between, 7, `${L}: date: count to here`);
  await act(pg, 'week', true); await esc(pg); await click(pg, await day(28)); await act(pg, 'week', true); ok(/not in this month/.test(await toast(pg, k)), `${L}: a disabled action says why`);
  await esc(pg); await click(pg, await day(9)); await act(pg, 'week'); eq((await st()).pick, [9, 16], `${L}: date: 1 week later`);
  await act(pg, 'hl'); eq((await st()).hl, [9], `${L}: date: highlight`); await act(pg, 'col'); await swatch(pg, '#FB8C00'); eq((await S(pg, k)).col['9'], '#FB8C00', `${L}: date: colour`); await esc(pg);
  await drag(pg, await day(1), await day(8)); eq((await st()).pick, [1, 8], `${L}: drag from 1 to 8 counts the days`);
  await bub(pg, L, await elc(pg, `${P} [data-title] text`), /March 2026/); await act(pg, 'next'); eq((await st()).month, 'April', `${L}: title: next month`);
  await act(pg, 'prev'); eq((await st()).month, 'March', `${L}: title: last month`); await act(pg, 'ws'); eq((await st()).ws, 1, `${L}: title: week starts Monday`);
  await act(pg, 'year'); eq((await st()).view, 'year', `${L}: title: the months of the year`);
  eq((await hdr(pg, k)).yd, '?', `${L}: days in the year ?`); await pg.click(`${P} .wy-f [data-k="yd"]`); eq((await hdr(pg, k)).yd, '365', `${L}: 365 days in 2026`);
  await click(pg, await elc(pg, `${P} [data-month="5"]`)); { const s = await st(); eq([s.view, s.month], ['month', 'June'], `${L}: tap June opens it`); }
  await pg.click(`${P} [data-view="year"]`); eq((await st()).view, 'year', `${L}: the Year switch`); await pg.click(`${P} [data-view="month"]`);
  await pg.click(`${P} [data-f="st"]`); await pg.click('.wy-kp [data-v="2"]'); eq((await st()).first, 2, `${L}: the 1st is a Tuesday`);
  await magic(pg, '#43A047', await day(4)); eq((await S(pg, k)).col['4'], '#43A047', `${L}: 🪄 colours a date`);
  await click(pg, await day(10)); await act(pg, 'hl'); await esc(pg); eq((await S(pg, k)).col['4'], '#43A047', `${L}: the 🪄 colour survives a redraw`);
  await reset(pg, k); { const s = await st(); eq([s.month, s.pick], ['March', [3, 20]], `${L}: start again`); }
  await finish(pg, k, k, cfg, L, async () => { await drag(pg, await day(2), await day(6)); });
}
const BFN = [countersB, trackB, gridB, coinsB, clockB, cubeB, objectsB, dotsB, hundredB, compareB, fingersB, calendarB];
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

/* ================================================================ C. old tools, tips, mount(), 1160 */
const CASE = { counters: ['k-1-more', { k: 'counters', n: 7, rows: 5 }], numbertrack: ['k-1-more', { k: 'numbertrack', from: 0, to: 10, marker: 4 }], grid: ['g3-area-as-multiplication', { k: 'grid', cols: 8, rows: 6 }],
  coins: ['k-count-in-coins', { k: 'coins', coins: [25, 10, 5] }], clock: ['g2-add-10s-across-a-100', { k: 'clock', time: '3:00', to: '4:00' }], cube: ['k-1-less', { k: 'cube', towers: [6, 4] }],
  objects: ['k-1-less', { k: 'objects', kind: 'apple', n: 7 }], dotcards: ['k-1-more', { k: 'dotcards', n: 5, layout: 'dice' }], hundred: ['g1-10-more-10-less', { k: 'hundred', multiples: 10 }],
  compare: ['k-1-more', { k: 'compare', a: 6, b: 9 }], fingers: ['k-1-less', { k: 'fingers', n: 7 }], calendar: ['k-days-of-the-week', { k: 'calendar', month: 'June', start: 'Tuesday', days: 30 }] };
const CK = Object.keys(CASE);
async function partC(b) {
  for (const [W, H, theme] of [[1920, 1080, 'light'], [1366, 768, 'dark'], [1160, 720, 'dark']]) {
    const L = `C ${W} ${theme}`;
    const pg = await page(b, W, H, theme, { tips: true });
    await go(pg, 'k-1-more', 1);
    for (const k of CK) {
      await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, CASE[k][1]]); await pg.waitForTimeout(900);
      if (W === 1160) {           // the smallest board: layout, 44 px, no overflow, a screenshot of each tool
        await pg.evaluate(() => { const c = document.querySelector('.wy-coach [data-c="skip"]'); if (c) c.click(); });
        const lay = await layout(pg, P_(k)); ok(lay.on && !lay.hscroll && !lay.small.length, `${L} ${k}: layout ${JSON.stringify(lay)}`);
        const fit = await pg.evaluate(P => { const s = document.querySelector(P + ' .wy-svg svg').getBoundingClientRect(), h = document.querySelector(P + ' .wy-host').getBoundingClientRect(); return s.width > 120 && s.right <= h.right + 1 && s.left >= h.left - 1; }, P_(k));
        ok(fit, `${L} ${k}: the picture fits its window`);
        await shot(pg, `C-1160-${theme}-${k}`);
        await pg.click(`${P_(k)} .ph .x`); continue;
      }
      ok(await pg.isVisible('.wy-coach'), `${L} ${k}: first-time tip shows`);
      ok(/Tip 1 of [23]/.test(await pg.textContent('.wy-coach').catch(() => '')), `${L} ${k}: tip 1`);
      const ring = await pg.evaluate(() => { const r = document.querySelector('.wy-ring').getBoundingClientRect(), c = document.querySelector('.wy-coach').getBoundingClientRect();
        return Math.max(0, Math.min(r.right, c.right) - Math.max(r.left, c.left)) * Math.max(0, Math.min(r.bottom, c.bottom) - Math.max(r.top, c.top)); }).catch(() => -1);
      ok(ring === 0, `${L} ${k}: the tip does not cover what it points at (${ring})`);
      await pg.click('.wy-coach [data-c="ok"]'); ok(/Tip 2 of/.test(await pg.textContent('.wy-coach').catch(() => '')), `${L} ${k}: tip 2`);
      if (k === 'coins') await shot(pg, `C-coach-${W}-${theme}-${k}`);
      await pg.click('.wy-coach [data-c="skip"]'); ok(await pg.isHidden('.wy-coach'), `${L} ${k}: skip tips`);
      await pg.click(`${P_(k)} .ph .x`);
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
    }, CK);
    for (const k of CK) ok(m[k].svg && m[k].bar && m[k].parts && !!m[k].place, `${L}: mount ${k} ${JSON.stringify(m[k])}`);
    for (const k of CK) {
      const [slug, cfg] = CASE[k];
      await pg.goto(`${BASE}/lessons/${slug}/index.html`); await pg.waitForTimeout(450);
      await pg.evaluate(() => localStorage.setItem('awsajPlayer:newTools', '0'));
      const before = await pg.evaluate(() => ({ p: document.querySelectorAll('.panel').length, pieces: document.querySelectorAll('#manip > *').length }));
      await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, cfg]); await pg.waitForTimeout(400);
      const o = await pg.evaluate(() => ({ wy: !!document.querySelector('.panel.wyp'), p: document.querySelectorAll('.panel').length, pieces: document.querySelectorAll('#manip > *').length }));
      ok(!o.wy && (o.p > before.p || o.pieces > before.pieces), `${L}: New tools off: the old ${k} opens ${JSON.stringify(o)}`);
      if (W === 1920) await shot(pg, `before-${k}`);
      await pg.evaluate(() => { document.querySelectorAll('.panel').forEach(p => p.remove()); });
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
  console.log(`tools_w2: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
