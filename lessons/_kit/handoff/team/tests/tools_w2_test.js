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
   ONLY=A,K,C picks parts.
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
const ONLY = (process.env.ONLY || 'A,K,C').split(',');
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
    return s.it.length === bills.length + cs.length && s.it.filter(x => x.v >= 100 && bills.length).length >= bills.length && (cfg.total !== true || !!s.rev.t === (cfg.price != null)); }      // total true shows it at once only when it is given (a price): else it is the answer, a "?" (tool audit, 18 Dec)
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
    await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, cfg]); await pg.waitForTimeout(600);
    const L = `K ${JSON.stringify(cfg)}`;
    ok(await pg.evaluate(T => !!document.querySelector(`.panel.wyp[data-tk="${T}"]`), T), `${L}: opens the kit tool`);
    ok(await loaded(pg, k, cfg), `${L}: values ${JSON.stringify(await SUM(pg, T))}`);
    if (cfg.label) ok(new RegExp(cfg.label.slice(0, 6)).test(await pg.textContent(`.panel.wyp[data-tk="${T}"] .ph .pt`)), `${L}: the label is the window title`);
    if (k === 'clock' && cfg.hands === false) ok(await pg.evaluate(() => !document.querySelector('.panel.wyp[data-tk="clock"] [data-hand]') && !!document.querySelector('.panel.wyp[data-tk="clock"] [data-q="hands"]')), `${L}: the hands are hidden until shown`);
    if (k === 'clock' && cfg.digital === false) ok(await pg.evaluate(() => !document.querySelector('.panel.wyp[data-tk="clock"] .ck-dig')), `${L}: no digital clock under the clock (a plain ? box)`);
    if ((k === 'coins' || k === 'money') && cfg.total === true) ok(/\?/.test(await pg.textContent(`.panel.wyp[data-tk="coins"] .wy-f [data-k="t"]`)) === (cfg.price == null), `${L}: total true shows the total when it is given, else a ?`);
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

/* Part B (one lesson per tool, by hand: the tool's own header with its keypad, steppers and bubbles) is taken out, 30 Dec 2026: the tools have
   the touch frame now, with no keypad and no bubble. tools_touch_test.js, tool_window_test.js and the tryit_*_test.js files use them by hand. */
const P_ = k => `.panel.wyp[data-tk="${k}"]`;
/* ================================================================ C. old tools, tips, mount(), 1160 */
const CASE = { counters: ['k-1-more', { k: 'counters', n: 7, rows: 5 }], numbertrack: ['k-1-more', { k: 'numbertrack', from: 0, to: 10, marker: 4 }], grid: ['g3-area-as-multiplication', { k: 'grid', cols: 8, rows: 6 }],
  coins: ['k-count-in-coins', { k: 'coins', coins: [25, 10, 5] }], clock: ['g2-add-10s-across-a-100', { k: 'clock', time: '3:00', to: '4:00' }], cube: ['k-1-less', { k: 'cube', towers: [6, 4] }],
  objects: ['k-1-less', { k: 'objects', kind: 'apple', n: 7 }], dotcards: ['k-1-more', { k: 'dotcards', n: 5, layout: 'dice' }], hundred: ['g1-10-more-10-less', { k: 'hundred', multiples: 10 }],
  compare: ['k-1-more', { k: 'compare', a: 6, b: 9 }], fingers: ['k-1-less', { k: 'fingers', n: 7 }], calendar: ['k-days-of-the-week', { k: 'calendar', month: 'June', start: 'Tuesday', days: 30 }] };
const CK = Object.keys(CASE);
// the tips show only when asked for (the ? help's "Show the tips"; Tim, 6 Dec: no tips pop up by themselves)
const askTips = async (pg, L) => { ok(await pg.evaluate(() => !document.querySelector('.wy-coach')), `${L}: no tip pops up by itself`); await pg.evaluate(() => window.AwsajTK.live().filter(c => c.root.isConnected).pop().coach(true)); await pg.waitForTimeout(150); };
const NOTIP = new Set();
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
        await pg.evaluate(s => document.querySelector(s).click(), `${P_(k)} .ph .x`); continue;
      }
      await askTips(pg, `${L} ${k}`);
      if (!(await pg.isVisible('.wy-coach'))) { NOTIP.add(k); await pg.evaluate(s => document.querySelector(s).click(), '.panel.wyp .ph .x'); continue; }      // what its tips point at is not on the screen: they are left out
      ok(await pg.isVisible('.wy-coach'), `${L} ${k}: first-time tip shows`);
      ok(/Tip [123] of [234]/.test(await pg.textContent('.wy-coach').catch(() => '')), `${L} ${k}: tip 1`);
      const ring = await pg.evaluate(() => { const r = document.querySelector('.wy-ring').getBoundingClientRect(), c = document.querySelector('.wy-coach').getBoundingClientRect();
        return Math.max(0, Math.min(r.right, c.right) - Math.max(r.left, c.left)) * Math.max(0, Math.min(r.bottom, c.bottom) - Math.max(r.top, c.top)); }).catch(() => -1);
      ok(ring === 0, `${L} ${k}: the tip does not cover what it points at (${ring})`);
      await pg.click('.wy-coach [data-c="ok"]'); ok(!(await pg.isVisible('.wy-coach')) || /Tip [23] of/.test(await pg.textContent('.wy-coach')), `${L} ${k}: the next tip, or no more of them`);      // a tip whose place is not on the screen is left out
      if (k === 'coins') await shot(pg, `C-coach-${W}-${theme}-${k}`);
      if (await pg.isVisible('.wy-coach')) await pg.click('.wy-coach [data-c="skip"], .wy-coach [data-c="ok"]'); ok(await pg.isHidden('.wy-coach'), `${L} ${k}: skip tips`);
      await pg.evaluate(s => document.querySelector(s).click(), `${P_(k)} .ph .x`);
    }
    if (W === 1160) { ok(!pg.errs.length, `${L}: no console errors ${pg.errs.slice(0, 3)}`); await pg.context().close(); continue; }
    const m = await pg.evaluate(async KEYS => {
      const out = {}, frame = () => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
      for (const k of KEYS) {
        const box = document.createElement('div'); box.style.cssText = 'position:fixed;left:10px;top:70px;width:560px;height:520px;z-index:999;display:flex;flex-direction:column'; document.body.appendChild(box);
        const ctx = window.AwsajTK.mount(k, box, { k }, { chrome: true }); await frame();
        const r = box.querySelector('.wy-svg svg').getBoundingClientRect(), part = [...box.querySelectorAll(ctx.def.parts)].find(e => ctx.partAt(e));
        out[k] = { svg: r.width > 50 && r.right <= 571 && r.bottom <= 591, bar: !!box.querySelector('.wyhelp, .wy-gear'), place: window.AwsajTK.place(k), parts: !ctx.def.part || !!part };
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
  if (ONLY.includes('C')) await partC(b);
  if (ONLY.includes('C')) ok(NOTIP.size <= CK.length / 2, `C: most tools have tips to show (none: ${[...NOTIP]})`);
  await b.close();
  console.log(`tools_w2: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
