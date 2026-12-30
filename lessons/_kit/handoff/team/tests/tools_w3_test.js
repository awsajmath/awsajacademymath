/* Wave 3 tool kit checks: the measures, shapes and fractions tools on the "Touch + Context" kit (lessons/player/tk):
   convert, fractionlines, shapes3d, ruler, mixedfrac (+ fractioncircles), angle (+ protractor), jug, numcards, unitmeasure,
   datatable, scale (+ balance), gridmap (+ coordgrid), patternblocks (+ tangram), rekenrek, patternmaker.
     node lessons/_kit/handoff/team/tests/tools_w3_test.js PORT [--shots]     (serve the repo root: python3 -m http.server PORT)
   A. Real lessons that name the tool (best, support or Tools rows), at 1920x1080 light, 1366x768 dark and 1160x720 light: the
      guide's button (or the problem's own set-up) opens the kit window loaded with the problem's values; no console errors;
      no page horizontal scroll; every control at least 44 px; the window is on screen.
   K. Every set-up shape the lessons use, read from lessons/_kit/defs at run time, opens with the right values, fits, and shows
      no slash fraction.
   B. One lesson per tool, 1920 light and 1366 dark (a spec each): the part's bubble (2-4 actions, hints, why-disabled), its main
      action, the gesture (drag) and one undo for it, header ? -> shown -> change box, recolour by bubble and by the 🪄 pen
      (survives a redraw), start again, arrows end at their lines, no writing cut off or too small, then help + Show me, A− / A+,
      ink, keyboard, reopen keeps ink / ✕ clears it, remembered after a reload, 💬 feedback, dock / float. Extras: protractor
      marks (every degree, both scales, no overlaps), ruler mm marks, fraction pieces exactly equal, rekenrek bead tap, balance tilt.
   C. ⚙ New tools (beta) off = the old tools; first-time tips; mount() in a box; 1160 light / dark screenshots.
   ONLY=A,K,C picks parts.
   Screenshots (jpg) with --shots: lessons/_kit/handoff/team/qa/tools_w3/. Exit 1 on any failure. */
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path'), fs = require('fs');
const argv = process.argv.slice(2), SHOTS = argv.includes('--shots');
const PORT = argv.find(a => /^\d+$/.test(a)) || 8770, BASE = `http://localhost:${PORT}`;
const OUT = path.join(__dirname, '..', 'qa', 'tools_w3') + '/';
if (SHOTS) fs.mkdirSync(OUT, { recursive: true });
const ONLY = (process.env.ONLY || 'A,K,C').split(',');
const KEYS = ['convert', 'fractionlines', 'shapes3d', 'ruler', 'mixedfrac', 'fractioncircles', 'angle', 'protractor', 'jug', 'numcards', 'unitmeasure', 'datatable', 'scale', 'balance', 'gridmap', 'coordgrid', 'patternblocks', 'tangram', 'rekenrek', 'patternmaker'];
const TK = { fractioncircles: 'mixedfrac', protractor: 'angle', balance: 'scale', coordgrid: 'gridmap', tangram: 'patternblocks' };     // the kit tool each key opens
const tkOf = k => TK[k] || k;
const LESSONS = {
  convert: ['g1-compare-lengths-and-heights', 'g4-customary-capacity-cups-pints-quarts-and-gallons', 'g5-draw-shapes-accurately'],
  fractionlines: ['g4-add-fractions-within-1', 'g4-multi-step-addition-and-subtraction-problems', 'g5-compare-digit-values-a-digit-is-worth-10-times-the-place-to-its-right-and-1-10-of-the-place-to-its-left'],
  shapes3d: ['k-sort-3d-shapes', 'g1-compose-and-recompose-shapes', 'pk-identify-and-name-circles-and-triangles'],
  ruler: ['g1-compare-lengths-and-heights', 'g2-measure-in-millimetres', 'g4-perimeter-of-rectangles'],
  mixedfrac: ['g3-compare-and-order-mixed-numbers', 'g4-add-fractions-with-total-greater-than-1', 'g5-divide-any-fraction-by-an-integer'],
  fractioncircles: ['g1-count-in-fractions-up-to-a-whole', 'g2-multiplication-equal-groups', 'g3-efficient-subtraction'],
  angle: ['g4-calculate-angles-on-a-straight-line', 'g1-lines-of-symmetry-on-shapes', 'g4-regular-and-irregular-polygons'],
  protractor: ['g4-lengths-and-angles-in-shapes', 'g4-3d-shapes', 'g5-compare-and-order-any-integers'],
  jug: ['g1-compare-volume-and-capacity', 'g4-use-fractions-as-operators', 'pk-double-to-8-find-a-double'],
  numcards: ['g1-numbers-to-20', 'k-understand-17-18-and-19', 'pk-explore-height'],
  unitmeasure: ['k-compare-groups-by-matching', 'g1-10-more-10-less', 'pk-conceptual-subitising-to-10'],
  datatable: ['g1-block-diagrams', 'g3-draw-line-graphs', 'g5-line-graphs'],
  scale: ['g1-compare-mass', 'g3-multiply-a-3-digit-number-by-a-1-digit-number', 'k-count-objects-from-a-larger-group'],
  balance: ['g1-compare-mass', 'k-compare-mass', 'pk-find-a-balance'],
  gridmap: ['g1-describe-movement-and-turns', 'g3-translate-on-a-grid', 'g5-form-ordered-pairs-from-corresponding-terms'],
  coordgrid: ['g3-describe-position-using-coordinates', 'g4-reflection-in-horizontal-and-vertical-lines', 'g4-draw-line-graphs'],
  patternblocks: ['pk-composition', 'k-number-bonds-to-10', 'g4-perimeter-of-polygons'],
  tangram: ['pk-manipulate-shapes', 'pk-compose-shapes', 'pk-decompose-shapes'],
  rekenrek: ['k-related-facts', 'k-count-backwards-within-10', 'g1-10s-and-1s-on-the-number-line-to-100'],
  patternmaker: ['g1-make-patterns-with-2d-and-3d-shapes', 'pk-compare-capacity-spring', 'pk-manipulate-shapes'],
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
  pg.on('console', m => { if (m.type() === 'error' && !/favicon|Failed to load resource/.test(m.text())) pg.errs.push((pg.at || '') + ' ' + m.text()); });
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
// the problem's values are in the tool (checked in the page against the set-up, with the tool's own summary)
const loaded = (pg, k, cfg, T) => pg.evaluate(([k, cfg, T]) => {
  const p = document.querySelector(`.panel.wyp[data-tk="${T}"]`), t = p._tk; if (t.dplan) return true;      // it opened on the problem's own Show me plan: its numbers and its end are checked in every lesson by lessons/_kit/tool_check.js
  const s = t.s, m = t.summary();
  const n = (v, d) => { const x = window.AwsajTK.util.parseNum(typeof v === 'string' ? v.replace(/,/g, '') : v); return Number.isFinite(x) ? x : d; }, L = v => Array.isArray(v) ? v : v == null ? [] : [v];
  const fr = v => v && typeof v === 'object' ? (v.at != null ? n(v.at, NaN) : n(v.num, NaN) / n(v.den, 1)) : n(v, NaN);
  if (k === 'convert') { const rows = Array.isArray(cfg.rows) ? cfg.rows.map(Number).filter(Number.isFinite).slice(0, 8) : [1, 2, 3, 4]; return JSON.stringify(m.rows) === JSON.stringify(rows.length ? rows : [1, 2, 3, 4]) && (cfg.factor == null || m.factor === n(cfg.factor)) && (!cfg.pair || cfg.from || m.pair === cfg.pair); }
  if (k === 'fractionlines') { const d = L(cfg.dens).map(x => Math.round(n(x, 2))).slice(0, 5); return JSON.stringify(m.dens) === JSON.stringify(d.length ? d : [2, 4, 8]) && m.values.length === L(cfg.marks).filter(x => fr(x) <= n(cfg.to, 1)).length && L(cfg.marks).slice(0, 1).every(x => Math.abs(m.values[0] - fr(x)) < 1e-4); }
  if (k === 'shapes3d') return m.shapes.length >= 1 && m.shapes.length <= 8 && (cfg.shape ? m.shapes[0] === cfg.shape : true) && (!L(cfg.show).includes('net') || m.ex === 'net') && (!L(cfg.show).includes('faces2d') || m.ex === 'faces2d');
  if (k === 'ruler') { const cm = /^c/i.test(cfg.unit || ''); return m.unit === (cm ? 'cm' : 'in') && m.len === Math.min(cm ? 30 : 12, Math.max(2, Math.round(n(cfg.length, cm ? 30 : 12)))) && (cfg.start == null || cfg.end == null || Math.abs(m.length - (n(cfg.end) - n(cfg.start))) < 1e-6) && (!cfg.mm || m.marks === 10); }
  if (k === 'mixedfrac') { const d = Math.round(n(cfg.den, 4)), w = n(cfg.whole, NaN), nu = n(cfg.num, NaN), c = Number.isFinite(w) && Number.isFinite(nu) ? w * d + nu : Number.isFinite(nu) ? nu : null; return m.den === d && (c == null || m.shaded === c) && m.shape === (cfg.shape === 'circle' ? 'circle' : cfg.shape === 'square' ? 'square' : 'bar'); }
  if (k === 'fractioncircles') return m.den === Math.round(n(cfg.den, 4)) && m.shaded === Math.round(n(cfg.shaded, 1)) && m.shape === 'circle';
  if (k === 'angle' || k === 'protractor') return m.deg === Math.round(n(cfg.deg, 60)) && (cfg.split == null || m.split === Math.round(n(cfg.split))) && m.pro === (cfg.protractor != null ? !!cfg.protractor : k === 'protractor') && !!s.rev.d === !cfg.hideDeg;
  if (k === 'jug') return cfg.scale === false ? m.plain && JSON.stringify(m.levels) === JSON.stringify(L(cfg.jugs).slice(0, 3).map(Number)) : (cfg.value == null || m.levels[0] === n(cfg.value)) && (cfg.max == null || m.max === n(cfg.max)) && (cfg.unit == null || m.unit === cfg.unit);
  if (k === 'numcards') { const a = Math.min(n(cfg.from), n(cfg.to)), z = Math.min(Math.max(n(cfg.from), n(cfg.to)), a + 20); return m.from === a && m.to === z && m.order.length === z - a + 1 && L(cfg.hide).every(v => n(v) < a || n(v) > z || m.down.includes(n(v))) && (cfg.order === 'shuffle' ? m.mix : !m.mix && m.inOrder); }
  if (k === 'unitmeasure') { const it = Array.isArray(cfg.items) ? cfg.items.slice(0, 4) : null; return (!it || JSON.stringify(m.lens) === JSON.stringify(it.map(x => Math.min(15, Math.max(1, n(x.len != null ? x.len : x.value, 4)))))) && m.mode === (cfg.mode === 'height' ? 'height' : m.mode) && (cfg.units == null || m.units === !!cfg.units); }
  if (k === 'datatable') return m.cols.length === Math.min(8, L(cfg.cols).length || 2) && m.rows.length === Math.min(12, L(cfg.rows).length || L(cfg.data).length || 2) && (cfg.totals == null || m.totals !== 'none');
  if (k === 'scale' || k === 'balance') { const bal = k === 'balance' || cfg.mode === 'balance'; return (m.mode === 'balance') === bal && (!bal || (cfg.left == null && cfg.right == null) || (JSON.stringify(m.left) === JSON.stringify(L(cfg.left).slice(0, 10)) && JSON.stringify(m.right) === JSON.stringify(L(cfg.right).slice(0, 10)))) && (bal || cfg.value == null || m.value === n(cfg.value)) && (bal || cfg.max == null || m.max === n(cfg.max)); }
  if (k === 'gridmap') { const st = Array.isArray(cfg.start) ? cfg.start : [0, 0]; return m.at[0] === Math.min(st[0], m.coords ? m.cols : m.cols - 1) && m.at[1] === Math.min(st[1], m.coords ? m.rows : m.rows - 1) && (cfg.coords == null || m.coords === !!cfg.coords) && (cfg.cols == null || m.cols === Math.min(15, n(cfg.cols))); }
  const up = y => { const by = y > 16 ? [2, 5, 10, 20, 50, 100].find(q => y / q <= 18) || 100 : 1; return Math.ceil(y / by); };      // a tall graph (0 to 35) counts up in steps
  if (k === 'coordgrid') return m.coords && m.cols === Math.min(15, n(cfg.xmax, 10)) && m.rows === up(n(cfg.ymax, 10)) && (cfg.plot ? m.hidden === L(cfg.points).length && m.items === 0 : m.items === L(cfg.points).length);
  if (T === 'tangram') return m.sc === 'set7';      // the Tangram tool: its 7 pieces
  if (k === 'patternblocks' || k === 'tangram') { const tg = cfg.set === 'tangram' || (k === 'tangram' && cfg.set !== 'blocks'); return m.set === (tg ? 'tangram' : 'blocks') && m.count === (Array.isArray(cfg.pieces) ? cfg.pieces.length : tg ? 7 : 0) && m.outline === (cfg.outline || ''); }
  if (k === 'rekenrek') return m.beads === (n(cfg.beads, 20) >= 100 ? 100 : 20) && m.total === Math.min(m.beads, Math.round(n(cfg.show, 0)));
  if (k === 'patternmaker') { const u = String(cfg.pattern || 'AB').replace(/[^A-Ea-e]/g, '').length || 2, r = Math.min(8, Math.max(1, Math.round(n(cfg.repeats, 3)))), b = Math.min(8, Math.max(0, Math.round(n(cfg.blanks, 2)))); return m.row.length === u * r && m.blanks.length === b && (cfg.mistake == null || m.mistake === Math.min(u * r, n(cfg.mistake)) - 1); }
  return false;
}, [k, cfg, T || tkOf(k)]);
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
        const L = `A ${slug} ${W} ${k}`, T = k === 'tangram' ? 'tangram' : tkOf(k);      // a problem's tangram has a tool of its own; without a problem it is the blocks tool
        pg.at = L; const info = await pg.evaluate(T => { const p = document.querySelector(`.panel.wyp[data-tk="${T}"]`); return p ? { tk: p.dataset.tk } : null; }, T);
        ok(info && info.tk === T, `${L}: opened the kit window (${how}) ${JSON.stringify(info)}`);
        if (!info) continue;
        SEEN[k + W] = (SEEN[k + W] || 0) + 1;
        const cfg = await pg.evaluate(T => document.querySelector(`.panel.wyp[data-tk="${T}"]`)._tk.cfg, T);
        ok(await loaded(pg, k, cfg, T), `${L}: values loaded from the problem ${JSON.stringify(cfg)} -> ${JSON.stringify(await SUM(pg, T))}`);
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

/* ================================================================ K. the set-up keys the lessons use (read from lessons/_kit/defs) */
function defsCases() {
  const D = path.join(__dirname, '..', '..', '..', 'defs'), by = {};
  for (const f of fs.readdirSync(D).filter(f => f.endsWith('.py'))) {
    const t = fs.readFileSync(path.join(D, f), 'utf8'), re = /\{\s*["']k["']\s*:\s*["'](\w+)["']/g; let m;
    while ((m = re.exec(t))) {
      if (!KEYS.includes(m[1])) continue;
      let d = 0, j = m.index; for (; j < Math.min(t.length, m.index + 3000); j++) { if (t[j] === '{') d++; else if (t[j] === '}' && !--d) break; }
      let o; try { o = JSON.parse(t.slice(m.index, j + 1).replace(/\bTrue\b/g, 'true').replace(/\bFalse\b/g, 'false').replace(/\bNone\b/g, 'null')); } catch (e) { continue; }
      const sig = Object.keys(o).sort().join(','), B = by[m[1]] = by[m[1]] || {};
      (B[sig] = B[sig] || []).push(o);
    }
  }
  // every set-up shape (the keys it uses) for each tool, up to 2 real examples each (the first and a middle one)
  const out = [];
  KEYS.forEach(k => Object.values(by[k] || {}).forEach(list => { out.push([k, list[0]]); if (list.length > 2) out.push([k, list[Math.floor(list.length / 2)]]); }));
  return out;
}
async function partK(b) {
  const pg = await page(b, 1366, 768, 'light');
  await go(pg, 'g3-area-as-multiplication', 0);
  const cases = defsCases(), per = {};
  ok(cases.length >= 60, `K: ${cases.length} set-ups read from lessons/_kit/defs`);
  for (const [k, cfg] of cases) {
    const T = k === 'tangram' ? 'tangram' : tkOf(k);
    await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, cfg]); await pg.waitForTimeout(600);
    const L = `K ${JSON.stringify(cfg).slice(0, 160)}`;
    const open = await pg.evaluate(T => !!document.querySelector(`.panel.wyp[data-tk="${T}"]`), T);
    ok(open, `${L}: opens the kit tool`); if (!open) continue;
    per[k] = (per[k] || 0) + 1;
    ok(await loaded(pg, k, cfg, T), `${L}: values ${JSON.stringify(await SUM(pg, T)).slice(0, 300)}`);
    if (cfg.label) ok(new RegExp(cfg.label.slice(0, 6).replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).test(await pg.textContent(`.panel.wyp[data-tk="${T}"] .ph .pt`)), `${L}: the label is the window title`);
    const lay = await layout(pg, `.panel.wyp[data-tk="${T}"]`); ok(lay.on && !lay.hscroll && !lay.small.length, `${L}: layout ${JSON.stringify(lay)}`);
    const slash = await pg.evaluate(T => [...document.querySelectorAll(`.panel.wyp[data-tk="${T}"] .wy-vals, .panel.wyp[data-tk="${T}"] .wy-svg text`)].some(e => /\d\s*\/\s*\d/.test(e.textContent)), T);
    ok(!slash, `${L}: no slash fractions (stacked only)`);
    await pg.evaluate(T => { const p = document.querySelector(`.panel.wyp[data-tk="${T}"]`); if (p) p.querySelector('.ph .x').click(); }, T);
  }
  KEYS.forEach(k => ok(per[k] >= 1, `K: ${k} has set-ups in the defs (${per[k] || 0})`));
  ok(!pg.errs.length, `K: no console errors ${pg.errs.slice(0, 3)}`);
  await pg.context().close();
}

/* Part B (one lesson per tool, by hand: the tool's own header with its keypad, steppers and bubbles) is taken out, 30 Dec 2026: the tools have
   the touch frame now, with no keypad and no bubble. tools_touch_test.js, tool_window_test.js and the tryit_*_test.js files use them by hand. */
const SPECS = [
  { k: 'convert', slug: 'g4-customary-capacity-cups-pints-quarts-and-gallons', cfg: { k: 'convert', pair: 'm-cm', rows: [1, 2, 3] }, tap: ['cellC', 'l1'], title: /^2 meters/, act: ['show', 'shown'], drag: [['cellC', 'l0'], ['cellC', 'r0'], 'shown'], col: 'l1', field: 'u' },
  { k: 'jug', slug: 'g1-compare-volume-and-capacity', cfg: { k: 'jug', value: 400, max: 1000, step: 100, unit: 'ml' }, tap: ['markC', 4], title: /mark/, act: ['to', 'levels'], drag: [['waterC', 0], ['waterC', 0, 0.85], 'levels'], tap2: ['waterC', 0, 0.2], col: 'w0', tapcol: ['waterC', 0, 0.2], field: 'v' },
  { k: 'angle', slug: 'g4-calculate-angles-on-a-straight-line', cfg: { k: 'angle', deg: 60, hideDeg: true }, tap: ['gripC', 'arm'], title: /arm/, act: ['more', 'deg'], drag: [['gripC', 'arm'], ['gripC', 'base'], 'deg'], col: 'rarm', field: 'd' },
  { k: 'protractor', tk: 'angle', slug: 'g4-lengths-and-angles-in-shapes', cfg: { k: 'protractor', deg: 125, split: 40, protractor: true }, tap: ['gripC', 'split'], title: /split/, act: ['more', 'split'], drag: [['gripC', 'split'], ['gripC', 'base'], 'split'], col: 'rsplit', field: 't' },
  { k: 'ruler', slug: 'g2-measure-in-millimetres', cfg: { k: 'ruler', unit: 'in', start: 1, end: 4.5, length: 8, marks: 4 }, tap: ['rulerC', 2], title: /^At 2/, act: ['pin', 'pins'], drag: [['endC'], ['endC', 60], 'length'], col: 'ruler', field: 'l' },
  { k: 'scale', slug: 'g3-multiply-a-3-digit-number-by-a-1-digit-number', cfg: { k: 'scale', mode: 'dial', value: 60, max: 100, step: 10, minor: 4, unit: 'g' }, tap: ['needleC'], title: /needle/, act: ['up', 'value'], drag: [['needleC'], ['markC', 12], 'value'], col: 'needle', field: 'v' },
  { k: 'balance', tk: 'scale', slug: 'g1-compare-mass', cfg: { k: 'balance', left: ['apple'], right: ['cube', 'cube', 'cube'] }, tap: ['panC', 1], title: /right pan/, act: ['add', 'right'], drag: [['trayC', 1], ['panC', 0], 'left'], col: 'pan1', field: 'r' },
  { k: 'unitmeasure', slug: 'k-compare-groups-by-matching', cfg: { k: 'unitmeasure', mode: 'length', items: [{ name: 'top', len: 5, color: 'red' }, { name: 'bottom', len: 8, color: 'blue' }], units: true }, tap: ['itC', 0], title: /top/, act: ['longer', 'lens'], drag: [['endC', 0], ['endC', 1], 'lens'], col: 'i0', field: 'u0' },
  { k: 'numcards', slug: 'g1-numbers-to-20', cfg: { k: 'numcards', from: 1, to: 6, hide: [4] }, tap: ['cardC', 0], title: /Card 1/, act: ['swap', 'order'], drag: [['cardC', 0], ['cardC', 3], 'order'], col: 'v1', field: 'ok' },
  { k: 'datatable', slug: 'g1-block-diagrams', cfg: { k: 'datatable', cols: ['Boys', 'Girls'], rows: ['Swim', 'Run'], data: [[5, 4], [3, 6]], totals: 'rows', hideTotals: true }, tap: ['cellC', 0, 0], title: /Boys, Swim/, act: ['hide', 'hidden'], col: 'c0_1', tapcol: ['cellC', 0, 1], field: 'all' },
  { k: 'rekenrek', slug: 'k-related-facts', cfg: { k: 'rekenrek', beads: 20, show: 7 }, tap: ['rowC', 1], title: /Row 2/, act: ['five', 'total'], drag: [['beadC', 1, 9], ['beadC', 1, 3], 'total'], col: 'r0', tapcol: ['rowC', 0], field: 'n' },
  { k: 'patternmaker', slug: 'g1-make-patterns-with-2d-and-3d-shapes', cfg: { k: 'patternmaker', pattern: 'AB', items: 'shapes', repeats: 3, blanks: 2 }, tap: ['blC', 0], title: /Box 1/, act: ['show', 'shown'], drag: [['trayC', 0], ['blC', 0], 'blanks'], col: 'p0', tapcol: ['itC', 0], field: 'u' },
  { k: 'mixedfrac', slug: 'g4-add-fractions-with-total-greater-than-1', cfg: { k: 'mixedfrac', whole: 1, num: 3, den: 4, show: 'mixed' }, tap: ['partC', 1], title: /Whole 1/, act: ['shade', 'shaded'], drag: [['partC', 4], ['partC', 7], 'shaded'], col: 'w0', field: 'im' },
  { k: 'fractioncircles', tk: 'mixedfrac', slug: 'g1-count-in-fractions-up-to-a-whole', cfg: { k: 'fractioncircles', den: 4, shaded: 1 }, tap: ['partC', 2], title: /Whole 1/, act: ['shade', 'shaded'], drag: [['partC', 1], ['partC', 3], 'shaded'], col: 'w0', field: 'fr' },
  { k: 'fractionlines', slug: 'g4-add-fractions-within-1', cfg: { k: 'fractionlines', dens: [3, 12], to: 1, marks: ['2/3', '4/12'] }, tap: ['tickC', 0, 1], title: /1 over 3/, act: ['line', 'guide'], drag: [['markC', 0], ['tickC', 0, 3], 'values'], col: 'm0', tapcol: ['markC', 0], field: 'm1' },
  { k: 'patternblocks', slug: 'pk-composition', cfg: { k: 'patternblocks', outline: 'hexagon', pieces: ['triangle', 'trapezoid'] }, tap: ['pcC', 0], title: /triangle/, act: ['turn', 'pieces'], drag: [['trayC', 'hexagon'], ['matC'], 'count'], col: 'b0', field: 'n' },
  { k: 'tangram', tk: 'patternblocks', slug: 'pk-compose-shapes', cfg: { k: 'tangram', set: 'tangram' }, tap: ['pcC', 5], title: /square/, act: ['turn', 'pieces'], drag: [['pcC', 0], ['matC'], 'pieces'], col: 'b5', field: 'n' },
  { k: 'gridmap', slug: 'g1-describe-movement-and-turns', cfg: { k: 'gridmap', cols: 6, rows: 4, start: [0, 2], goal: [3, 2], mode: 'arrows' }, tap: ['cellC', 3, 0], title: /square/, act: ['go', 'at'], drag: [['cellC', 0, 2], ['cellC', 1, 2], 'at'], col: 'c3_3', tapcol: ['cellC', 3, 3], field: 'm' },
  { k: 'coordgrid', tk: 'gridmap', slug: 'g3-describe-position-using-coordinates', cfg: { k: 'coordgrid', xmax: 6, ymax: 6, points: [[3, 4, 'A']], plot: true }, tap: ['cellC', 3, 4], title: /\(3, 4\)/, act: ['plot', 'plotted'], col: 'c3_4', field: 'pl' },
  { k: 'shapes3d', slug: 'k-sort-3d-shapes', cfg: { k: 'shapes3d', shapes: ['cube', 'cylinder'] }, tap: ['solC', 0], title: /cube/, act: ['count', 'marked'], drag: [['solC', 0, -60], ['solC', 0, 60], 'turned'], col: 's1', tapcol: ['solC', 1], field: 'f0' },
];
const P_ = k => `.panel.wyp[data-tk="${k}"]`;
/* ================================================================ C. old tools, tips, mount(), 1160 */
const CASE = Object.fromEntries(SPECS.filter(sp => !sp.tk).map(sp => [sp.k, [sp.slug, sp.cfg]]));
const CK = Object.keys(CASE);
// the tips show only when asked for (the ? help's "Show the tips"; Tim, 6 Dec: no tips pop up by themselves)
const askTips = async (pg, L) => { ok(await pg.evaluate(() => !document.querySelector('.wy-coach')), `${L}: no tip pops up by itself`); await pg.evaluate(() => window.AwsajTK.live().filter(c => c.root.isConnected).pop().coach(true)); await pg.waitForTimeout(150); };
// a button of the tool that this layout keeps out of sight (its place is taken by the top bar) is pressed all the same
const press = (pg, sel) => pg.evaluate(s => document.querySelector(s).click(), sel);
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
      if (k === 'jug') await shot(pg, `C-coach-${W}-${theme}-${k}`);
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
        out[k] = { svg: r.width > 50 && r.right <= 571 && r.bottom <= 591, bar: !!box.querySelector('.wyhelp, .wy-gear'), place: window.AwsajTK.place(k), parts: !!part };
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
  console.log(`tools_w3: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
