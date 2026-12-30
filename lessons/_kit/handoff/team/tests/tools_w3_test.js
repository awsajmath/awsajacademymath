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
   ONLY=A,K,B,C picks parts; BV=1366-dark one size of part B; BF=jugB,... some tools.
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
const ONLY = (process.env.ONLY || 'A,K,B,C').split(',');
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
  if (k === 'datatable') return m.cols.length === Math.min(8, L(cfg.cols).length || 2) && m.rows.length === Math.min(12, L(cfg.rows).length || 2) && (cfg.totals == null || m.totals !== 'none');
  if (k === 'scale' || k === 'balance') { const bal = k === 'balance' || cfg.mode === 'balance'; return (m.mode === 'balance') === bal && (!bal || (cfg.left == null && cfg.right == null) || (JSON.stringify(m.left) === JSON.stringify(L(cfg.left).slice(0, 6)) && JSON.stringify(m.right) === JSON.stringify(L(cfg.right).slice(0, 6)))) && (bal || cfg.value == null || m.value === n(cfg.value)) && (bal || cfg.max == null || m.max === n(cfg.max)); }
  if (k === 'gridmap') { const st = Array.isArray(cfg.start) ? cfg.start : [0, 0]; return m.at[0] === Math.min(st[0], m.coords ? m.cols : m.cols - 1) && m.at[1] === Math.min(st[1], m.coords ? m.rows : m.rows - 1) && (cfg.coords == null || m.coords === !!cfg.coords) && (cfg.cols == null || m.cols === Math.min(15, n(cfg.cols))); }
  if (k === 'coordgrid') return m.coords && m.cols === Math.min(15, n(cfg.xmax, 10)) && m.rows === Math.min(15, n(cfg.ymax, 10)) && (cfg.plot ? m.hidden === L(cfg.points).length && m.items === 0 : m.items === L(cfg.points).length);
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
  await go(pg, 'g3-area-as-multiplication', 1);
  const cases = defsCases(), per = {};
  ok(cases.length >= 60, `K: ${cases.length} set-ups read from lessons/_kit/defs`);
  for (const [k, cfg] of cases) {
    const T = tkOf(k);
    await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, cfg]); await pg.waitForTimeout(120);
    const L = `K ${JSON.stringify(cfg).slice(0, 160)}`;
    const open = await pg.evaluate(T => !!document.querySelector(`.panel.wyp[data-tk="${T}"]`), T);
    ok(open, `${L}: opens the kit tool`); if (!open) continue;
    per[k] = (per[k] || 0) + 1;
    ok(await loaded(pg, k, cfg), `${L}: values ${JSON.stringify(await SUM(pg, T)).slice(0, 300)}`);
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
  await pg.fill('#fbText', 'kit w3 note'); await pg.click('#fbSend'); await pg.waitForTimeout(400);
  const post = pg.posts.filter(x => x.text === 'kit w3 note').pop();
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

/* ================================================================ B. one lesson per tool (a spec each, one shared runner)
   tap: the part whose bubble is checked ([def helper, ...args] -> screen point); title: its bubble title;
   act: the bubble's main action and what it changes (a summary key); drag: [from, to] helpers and the summary key a drag changes
   (the gesture and the action give the same kind of change: parity); colId: a part id the bubble's Colour ▸ colours;
   remember: a header click / change that is remembered after a reload. */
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
const pt3 = (pg, k, h) => h[0] === 'matC' ? matC(pg, k).then(p => [p[0] - 200, p[1] - 160]) : h[0] === 'rowC' ? elc(pg, `${P_(k)} [data-row="${h[1]}"]`) : h[0] === 'itC' && k === 'patternmaker' ? elc(pg, `${P_(k)} [data-it="${h[1]}"]`)
  : (h[0] === 'endC' && typeof h[1] === 'number' && k === 'ruler') ? call(pg, k, 'endC').then(p => [p[0] + h[1], p[1]]) : call(pg, k, ...h);
async function specB(pg, W, theme, sp) {
  const k = sp.tk || sp.k, L = `${sp.k} ${W} ${theme}`, P = P_(k);
  await openOn(pg, sp.slug, sp.k, sp.cfg);
  ok(await pg.evaluate(P => !!document.querySelector(P), P), `${L}: opens`);
  ok(await loaded(pg, sp.k, sp.cfg), `${L}: values loaded ${JSON.stringify(await SUM(pg, k)).slice(0, 200)}`);
  const s0 = await SUM(pg, k), get = async key => JSON.stringify((await SUM(pg, k))[key]);
  // the part's bubble: 2-4 actions with hints, the main action changes the tool
  await bub(pg, L, await pt3(pg, k, sp.tap), sp.title); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  const before = await get(sp.act[1]); await act(pg, sp.act[0]);
  ok(await get(sp.act[1]) !== before, `${L}: bubble: ${sp.act[0]} changes ${sp.act[1]} (${before} -> ${await get(sp.act[1])})`);
  const dis = await pg.evaluate(() => { const b = document.querySelector('.wy-bub .wy-act[aria-disabled="true"]'); return b ? b.dataset.a : null; });
  if (dis) { await act(pg, dis, true); ok((await toast(pg, k)).length > 3, `${L}: a disabled action says why (${dis}: ${await toast(pg, k)})`); }
  await esc(pg);
  await undo(pg); await pg.waitForTimeout(100); eq(await get(sp.act[1]), before, `${L}: undo`);
  // the gesture (parity with a bubble action)
  if (sp.drag) {
    const g0 = await get(sp.drag[2]), a = await pt3(pg, k, sp.drag[0]), z = await pt3(pg, k, sp.drag[1]);
    await drag(pg, a, z, 14);
    ok(await get(sp.drag[2]) !== g0, `${L}: drag changes ${sp.drag[2]} (${g0} -> ${await get(sp.drag[2])})`);
    await undo(pg); await pg.waitForTimeout(100); eq(await get(sp.drag[2]), g0, `${L}: one undo takes the whole drag back`);
  }
  if (sp.tap2) { const t0 = await get('levels'); await bub(pg, L, await pt3(pg, k, sp.tap2), /jug/i); await act(pg, 'empty'); ok(await get('levels') !== t0, `${L}: jug bubble: empty`); await esc(pg); }
  // the header: a ? is shown by a tap, then a tap changes it (keypad / choice) where it can be changed
  const h0 = await hdr(pg, k);
  if (h0[sp.field] === '?') { await pg.click(`${P} .wy-f [data-k="${sp.field}"]`); await pg.waitForTimeout(100); ok((await hdr(pg, k))[sp.field] !== '?', `${L}: tap the ? shows ${sp.field} (${(await hdr(pg, k))[sp.field]})`); }
  else ok(h0[sp.field] != null, `${L}: header shows ${sp.field} (${h0[sp.field]})`);
  await pg.click(`${P} .wy-f [data-k="${sp.field}"]`); await pg.waitForTimeout(120);
  const ed = await pg.evaluate(() => !!document.querySelector('.wy-kp'));
  if (ed) { ok(/\(|units|Which|Deal/.test(await pg.textContent('.wy-kp').catch(() => '')), `${L}: the change box says what to type`); await esc(pg); }
  // recolour by the bubble, by the 🪄 pen; the colour stays after a redraw
  const cp = await pt3(pg, k, sp.tapcol || sp.tap);
  await click(pg, cp); await act(pg, (await pg.$('.wy-bub [data-a="col"]')) ? 'col' : 'rowcol'); await swatch(pg, '#1E88E5');
  ok(Object.values((await S(pg, k)).col).includes('#1E88E5'), `${L}: bubble: colour ${JSON.stringify((await S(pg, k)).col)}`); await esc(pg);
  await reset(pg, k); eq(await SUM(pg, k), s0, `${L}: start again`);
  await magic(pg, '#D81B60', await pt3(pg, k, sp.tapcol || sp.tap));
  ok(Object.values((await S(pg, k)).col).includes('#D81B60'), `${L}: 🪄 colours a part ${JSON.stringify((await S(pg, k)).col)}`);
  await pg.evaluate(P => document.querySelector(P)._tk.draw(), P);
  ok(Object.values((await S(pg, k)).col).includes('#D81B60'), `${L}: the 🪄 colour survives a redraw`);
  // pictures: arrows end at their lines' ends; no number text is cut off by the picture's edge
  if (await pg.$(`${P} .w2-arrow`)) await arrowCheck(pg, k, L, 1);
  const clip = await pg.evaluate(P => { const svg = document.querySelector(P + ' .wy-svg svg'), r = svg.getBoundingClientRect(); return [...svg.querySelectorAll('text')].filter(t => t.textContent.trim() && t.getClientRects().length).map(t => t.getBoundingClientRect()).filter(q => q.left < r.left - 2 || q.right > r.right + 2 || q.top < r.top - 2 || q.bottom > r.bottom + 2).length; }, P);
  eq(clip, 0, `${L}: no writing cut off at the picture's edge`);
  const tiny = await pg.evaluate(P => [...document.querySelectorAll(P + ' .wy-svg svg text')].filter(t => t.textContent.trim() && t.getClientRects().length && t.getBoundingClientRect().height < 9).length, P);
  eq(tiny, 0, `${L}: writing on the picture is big enough to read`);
  await reset(pg, k);
  await finish(pg, sp.k, k, sp.cfg, L, async () => { await click(pg, await pt3(pg, k, sp.tap)); await act(pg, sp.act[0]); await esc(pg); });
}
// tool-specific checks: the protractor's marks, the ruler's marks, fraction pieces exact, rekenrek bead tap
async function extrasB(pg, W, theme) {
  const L = `extras ${W} ${theme}`;
  await openOn(pg, 'g4-lengths-and-angles-in-shapes', 'protractor', { k: 'protractor', deg: 35, protractor: true });
  const pr = await pg.evaluate(() => { const P = '.panel.wyp[data-tk="angle"]'; return { ticks: document.querySelectorAll(P + ' .an-tick').length, out: [...document.querySelectorAll(P + ' .an-out')].map(t => t.textContent), inn: document.querySelectorAll(P + ' .an-in').length,
    overlap: (() => { const r = [...document.querySelectorAll(P + ' .an-out, ' + P + ' .an-in')].map(t => t.getBoundingClientRect()); let n = 0; r.forEach((a, i) => r.slice(i + 1).forEach(b => { if (a.left < b.right - 1 && b.left < a.right - 1 && a.top < b.bottom - 1 && b.top < a.bottom - 1) n++; })); return n; })() }; });
  ok(pr.ticks === 181 && pr.out.length === 19 && pr.inn === 19 && pr.out[0] === '0' && pr.out[18] === '180', `${L}: protractor: a tick every degree, both scales 0 to 180 ${JSON.stringify(pr).slice(0, 120)}`);
  eq(pr.overlap, 0, `${L}: protractor numbers never overlap`);
  await pg.click('.panel.wyp[data-tk="angle"] .ph .x');
  await openOn(pg, 'g2-measure-in-millimetres', 'ruler', { k: 'ruler', unit: 'cm', mm: true, length: 10 });
  const ru = await pg.evaluate(() => { const P = '.panel.wyp[data-tk="ruler"]', t = [...document.querySelectorAll(P + ' .ru-tick')].map(l => +l.getAttribute('x1')), d = t.slice(1).map((x, i) => x - t[i]); return { n: t.length, even: Math.max(...d) - Math.min(...d) < 0.01, nums: [...document.querySelectorAll(P + ' .ru-num')].map(x => x.textContent).join(',') }; });
  ok(ru.n === 101 && ru.even && ru.nums === '0,1,2,3,4,5,6,7,8,9,10', `${L}: ruler: 101 mm marks, evenly spaced, numbered 0 to 10 ${JSON.stringify(ru)}`);
  await pg.click('.panel.wyp[data-tk="ruler"] .ph .x');
  for (const shape of ['circle', 'square']) {
    await openOn(pg, 'g3-compare-and-order-mixed-numbers', 'mixedfrac', { k: 'mixedfrac', num: 7, den: 6, shape });
    const ar = await pg.evaluate(() => [...document.querySelectorAll('.panel.wyp[data-tk="mixedfrac"] .mf-p')].slice(0, 6).map(e => { const b = e.getBBox(); return e.tagName === 'path' ? (() => { const d = e.getAttribute('d').match(/-?\d+(\.\d+)?/g).map(Number); return Math.round(Math.atan2(d[3] - d[1], d[2] - d[0]) * 1000); })() : Math.round(b.width * b.height); }));
    const diffs = ar.map((x, i) => i ? x - ar[i - 1] : 0);
    ok(shape === 'circle' ? new Set(diffs.slice(1).map(x => Math.round(((x % 6283) + 6283) % 6283 / 10))).size === 1 : new Set(ar).size === 1, `${L}: ${shape}: every part of a whole is the same size ${JSON.stringify(ar)}`);
    await pg.click('.panel.wyp[data-tk="mixedfrac"] .ph .x');
  }
  await openOn(pg, 'k-related-facts', 'rekenrek', { k: 'rekenrek', beads: 20, show: 0 });
  const b4 = await call(pg, 'rekenrek', 'beadC', 0, 4); await click(pg, b4);
  eq((await SUM(pg, 'rekenrek')).total, 5, `${L}: rekenrek: tap the 5th bead slides 5`);
  await click(pg, await call(pg, 'rekenrek', 'beadC', 0, 2)); eq((await SUM(pg, 'rekenrek')).total, 2, `${L}: rekenrek: tap a bead on the left slides it and the beads after it back`);
  await pg.click('.panel.wyp[data-tk="rekenrek"] .ph .x');
  await openOn(pg, 'g1-compare-mass', 'balance', { k: 'balance', left: ['teddy'], right: ['leaf'] });
  const tilt = await pg.evaluate(() => { const l = document.querySelector('.panel.wyp[data-tk="scale"] .sc-beam'); return +l.getAttribute('y1') > +l.getAttribute('y2'); });
  ok(tilt, `${L}: balance: the heavier side (teddy) goes down`);
  await pg.click('.panel.wyp[data-tk="scale"] .ph .x');
}
const BFN = SPECS.map(sp => Object.defineProperty((pg, W, theme) => specB(pg, W, theme, sp), 'name', { value: sp.k + 'B' })).concat([extrasB]);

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
const CASE = Object.fromEntries(SPECS.filter(sp => !sp.tk).map(sp => [sp.k, [sp.slug, sp.cfg]]));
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
      if (k === 'jug') await shot(pg, `C-coach-${W}-${theme}-${k}`);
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
  console.log(`tools_w3: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
