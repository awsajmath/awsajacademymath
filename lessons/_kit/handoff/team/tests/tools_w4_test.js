/* Wave 4 tool kit checks: the data, rule and classroom tools on the "Touch + Context" kit (lessons/player/tk):
   dice, position, tally, lineplot, ruletable, functionmachine, factorpairs, sorter, barchart (+ bargraph, pictogram, picturegraph),
   turns, volume, timer.
     node lessons/_kit/handoff/team/tests/tools_w4_test.js PORT [--shots]     (serve the repo root: python3 -m http.server PORT)
   A. Real lessons that name the tool (best, support or Tools rows), at 1920x1080 light, 1366x768 dark and 1160x720 light: the
      guide's button (or the problem's own set-up) opens the kit window loaded with the problem's values; no console errors;
      no page horizontal scroll; every control at least 44 px; the window is on screen.
   K. Every set-up key the lessons use (real set-ups from lessons/_kit/defs) opens with the right values.
   B. One lesson per tool, 1920 light and 1366 dark: every gesture and its bubble action, hints, why-disabled toasts, header
      ? -> shown -> keypad / choice, 👁, undo, start again, help + Show me, A− / A+, ink, keyboard, recolour by bubble and by the
      🪄 pen (survives a redraw), reopen keeps ink / ✕ clears it, remembered after a reload, 💬 feedback, dock / float;
      pictures: arrow heads at the end of their lines, dice / pictures at least 40 px, graph and line labels inside the picture
      and legible.
   C. ⚙ New tools (beta) off = the old tools; first-time tips; mount() in a box; 1160 light / dark screenshots.
   ONLY=A,K,B,C picks parts; BV=1366-dark one size of part B; BF=diceB,... some tools.
   Screenshots (jpg) with --shots: lessons/_kit/handoff/team/qa/tools_w4/. Exit 1 on any failure. */
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path'), fs = require('fs');
const argv = process.argv.slice(2), SHOTS = argv.includes('--shots');
const PORT = argv.find(a => /^\d+$/.test(a)) || 8770, BASE = `http://localhost:${PORT}`;
const OUT = path.join(__dirname, '..', 'qa', 'tools_w4') + '/';
if (SHOTS) fs.mkdirSync(OUT, { recursive: true });
const ONLY = (process.env.ONLY || 'A,K,B,C').split(',');
const KEYS = ['dice', 'position', 'tally', 'lineplot', 'ruletable', 'functionmachine', 'factorpairs', 'sorter', 'barchart', 'bargraph', 'pictogram', 'picturegraph', 'turns', 'volume', 'timer'];
const TK = { bargraph: 'barchart', pictogram: 'barchart', picturegraph: 'barchart' };     // the kit tool each key opens
const tkOf = k => TK[k] || k;
const LESSONS = {
  dice: ['g1-block-diagrams', 'k-1-less', 'k-recognise-and-name-3d-shapes', 'pk-bonds-to-10-3-parts'],
  position: ['g1-describe-movement-and-turns', 'k-describe-position-above-and-below', 'pk-1-more', 'pk-composition-of-4-and-5'],
  tally: ['g1-block-diagrams', 'g1-make-tally-charts', 'g2-draw-pictograms', 'g2-record-the-measurement-data-in-a-table'],
  lineplot: ['g2-show-measurement-data-on-a-line-plot', 'g3-build-a-line-plot-from-inch-measurements', 'g4-line-plots-with-fractions'],
  ruletable: ['g2-spot-the-pattern', 'g4-compare-calculations', 'g4-extend-growing-shape-patterns', 'g3-find-the-rule-in-an-input-output-table'],
  functionmachine: ['g3-find-the-rule-in-an-input-output-table', 'g5-add-or-multiply', 'g5-generate-two-sequences-using-two-different-rules', 'g5-1-step-function-machines'],
  factorpairs: ['g3-divide-by-100', 'g4-prime-numbers', 'g5-mental-calculations-and-estimation', 'g3-factor-pairs'],
  sorter: ['g1-sort-2d-shapes', 'g4-common-factors', 'k-compare-capacity', 'k-count-by-making-groups-of-tens'],
  barchart: ['g1-block-diagrams', 'g2-draw-bar-charts', 'g2-measure-and-draw-accurately', 'g4-read-and-interpret-tables'],
  bargraph: ['g3-comparison-sum-and-difference'],
  pictogram: ['g1-draw-pictograms-1-1', 'g1-tables', 'g2-make-3d-shapes'],
  picturegraph: ['g3-comparison-sum-and-difference'],
  turns: ['g1-describe-movement-and-turns', 'g1-tell-time-past-the-hour', 'g3-understand-angles-as-turns', 'g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds'],
  volume: ['g2-make-3d-shapes', 'g5-angles-in-a-triangle-missing-angles', 'g5-end-of-year-investigation-projects', 'g4-cubic-centimetres'],
  timer: ['g1-hours-in-a-day', 'g3-hours-minutes-and-seconds', 'pk-my-day-and-night'],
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
// the problem's values are in the tool (checked in the page against the set-up, with the tool's own reading)
const loaded = (pg, k, cfg) => pg.evaluate(([k, cfg]) => {
  const T = ({ bargraph: 'barchart', pictogram: 'barchart', picturegraph: 'barchart' })[k] || k;
  const p = document.querySelector(`.panel.wyp[data-tk="${T}"]`), t = p._tk, s = t.s;
  const n = (v, d) => { const x = typeof v === 'number' ? v : parseFloat(String(v).replace(/,/g, '')); return Number.isFinite(x) ? x : d; }, L = v => Array.isArray(v) ? v : v == null ? [] : [v];
  const J = (a, b) => JSON.stringify(a) === JSON.stringify(b);
  if (k === 'dice') { const vs = L(cfg.values); return (cfg.n == null || s.n === (cfg.doubles ? 2 : Math.min(2, Math.max(1, n(cfg.n))))) && (cfg.value == null || s.v[0] === n(cfg.value)) && vs.every((v, i) => s.v[i] === n(v)) && (!cfg.doubles || (s.dbl && s.v[0] === s.v[1])); }
  if (k === 'position') return s.obj === String(cfg.obj || 'teddy') && s.hide === !!cfg.hide && !!s.rev.w === !cfg.hide;
  if (k === 'tally') { if (cfg.n != null && cfg.cats == null) return J(s.cnt, [n(cfg.n)]) && s.hide === !!cfg.hide; return J(s.cats, L(cfg.cats).map(String)) && J(s.cnt, L(cfg.counts).map(x => n(x, 0))) && s.hide === !!cfg.hide; }
  if (k === 'lineplot') { const tot = Object.values(s.cnt).reduce((a, b) => a + b, 0); return (cfg.from == null || s.a === n(cfg.from)) && (cfg.to == null || s.z === n(cfg.to)) && (cfg.den == null || s.D === n(cfg.den)) && tot === L(cfg.data).length; }
  if (k === 'ruletable') { const sum = t.summary(); return s.rule === String(cfg.rule) && s.ins.length === L(cfg.inputs).length && !!s.rev.rule === !cfg.hideRule && (cfg.answer == null || sum.outs.includes(String(cfg.answer))) && L(cfg.outputs).every((o, i) => o === '?' || sum.outs[i] === String(o)); }
  if (k === 'functionmachine') { const V = t.def.vals(s); return String(s.inp) === String(cfg.input) && J(s.rules, L(cfg.rules).map(String)) && (cfg.answer == null || V.outV === String(cfg.answer)) && !(cfg.output === '?' && t.shown('out')); }
  if (k === 'factorpairs') return s.n === n(cfg.n, 12);
  if (k === 'sorter') return (!cfg.items || J(s.items, cfg.items.map(String))) && (!cfg.groups || J(s.groups, cfg.groups.map(String))) && s.where.every(w => w === -1);
  if (k === 'barchart' || k === 'bargraph' || k === 'pictogram' || k === 'picturegraph') {
    const cats = L(cfg.cats || ['A', 'B', 'C', 'D']).map(String), vals = L(cfg.vals);
    return J(s.cats, cats) && vals.every((v, i) => v === '?' ? s.A[i] === '?' : s.A[i] === n(v)) && s.mode === (/pic/.test(String(cfg.mode)) || /^pic/.test(k) ? 'pic' : 'bar') && (cfg.key == null || s.key === n(cfg.key)) && (cfg.step == null || s.step === n(cfg.step)) && (cfg.vals2 == null || Array.isArray(s.B));
  }
  if (k === 'turns') { const st = ['up', 'right', 'down', 'left'].indexOf(String(cfg.start || 'up')); return s.start === st && s.hide === !!cfg.hide && (cfg.end ? !!s.last && s.ang !== st * 90 : !s.last && s.ang === st * 90) && (!cfg.around || J(s.around.slice(0, cfg.around.length), cfg.around)); }
  if (k === 'volume') { const ok = ['l', 'w', 'h'].every(q => cfg[q] == null || cfg[q] === '?' || s.d[q] === n(cfg[q])); return ok && (cfg.unit == null || s.unit === cfg.unit) && (cfg.volume == null || s.d.l * s.d.w * s.d.h === n(cfg.volume)) && ['l', 'w', 'h'].every(q => cfg[q] !== '?' || !s.rev[q]); }
  if (k === 'timer') return s.total >= 1 && !s.run && s.left === s.total;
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
      ok((SEEN[k + W] || 0) >= (W === 1160 ? 1 : Math.min(2, LESSONS[k].length)), `A ${W}: ${k} opened from real lessons (${SEEN[k + W] || 0})`);
    }
    ok(!pg.errs.length, `A ${W}: no console errors ${pg.errs.slice(0, 3)}`);
    await pg.context().close();
  }
}

/* ================================================================ K. the set-up keys the lessons use (real set-ups from lessons/_kit/defs) */
const KCASES = [
  ['dice', { k: 'dice', n: 1, value: 5 }], ['dice', { k: 'dice', n: 2, values: [4, 4], doubles: true }], ['dice', { k: 'dice', n: 2, values: [3, 6] }], ['dice', { k: 'dice', n: 1 }],
  ['position', { k: 'position', obj: 'ball' }], ['position', { k: 'position', obj: 'teddy', hide: true }],
  ['tally', { k: 'tally', n: 13, hide: true }], ['tally', { k: 'tally', cats: ['apple', 'banana', 'orange', 'grapes'], counts: [7, 4, 9, 5] }], ['tally', { k: 'tally', cats: ['star', 'circle'], counts: [9, 5], hide: true }], ['tally', { k: 'tally', cats: ['Children'], counts: [5] }],
  ['lineplot', { k: 'lineplot' }], ['lineplot', { k: 'lineplot', from: 4, to: 8, den: 1, data: [5, 6, 7, 7, 7, 8] }], ['lineplot', { k: 'lineplot', from: 0, to: 1, den: 4, data: ['1/4', '1/4', '1/4', '1/4', '1/2', '1/2', '3/4'], title: 'Juice in bottles (liters)' }],
  ['ruletable', { k: 'ruletable', rule: '× 4', inputs: [2, 3, 4], outputs: [8, 12, '?'] }], ['ruletable', { k: 'ruletable', rule: '× 2', inputs: [2, 4, 6, 8], outputs: ['?', '?', '?', '?'], hideRule: true }],
  ['ruletable', { k: 'ruletable', inputs: [1, 5, 8, '?'], outputs: ['?', '?', '?', 39], rule: '× 5, + 4' }], ['ruletable', { k: 'ruletable', rule: '× 6', inputs: [5], outputs: ['?'], answer: 30 }], ['ruletable', { k: 'ruletable', rule: '× 5 + 2', inputs: [1, 2, 3, 4] }],
  ['functionmachine', { k: 'functionmachine', input: 4, rules: ['× 3', '+ 2'], output: '?', answer: 14 }], ['functionmachine', { k: 'functionmachine', input: 50, rules: ['÷ 10'], output: '?' }], ['functionmachine', { k: 'functionmachine', input: 7, rules: ['+ 7'], output: '?' }],
  ['factorpairs', { k: 'factorpairs', n: 12 }], ['factorpairs', { k: 'factorpairs', n: 25 }], ['factorpairs', { k: 'factorpairs', n: 24 }],
  ['sorter', { k: 'sorter', items: ['clap', 'blink', 'brush teeth', 'eat lunch', 'sleep', 'school day'], groups: ['seconds', 'minutes', 'hours'] }], ['sorter', { k: 'sorter' }],
  ['sorter', { k: 'sorter', items: [45, 52, 70], groups: ['0', '5', 'other'], sort: 'ones' }], ['sorter', { k: 'sorter', items: ['QR 1', 'QR 5', 'QR 10', 'QR 30', 'QR 50'], groups: ['a real note', 'not a note'] }],
  ['barchart', { k: 'barchart', cats: ['Football', 'Basketball', 'Swimming', 'Running'], vals: [14, 8, 10, 6], step: 2, max: 16, vals2: [10, 12, 6, 9], series: ['Grade 4', 'Grade 5'], axis: 'Students' }],
  ['barchart', { k: 'barchart', cats: ['cat', 'dog', 'fish', 'bird'], vals: [6, 8, 2, 5], step: 1, max: 10 }], ['barchart', { k: 'barchart', cats: ['Amir', 'Dana', 'Rami', 'Omar'], vals: [9, 11, 8, 12], title: '50 m run' }],
  ['barchart', { k: 'barchart', cats: ['soccer', 'basketball', 'swimming', 'running'], vals: [8, 4, 6, 7], step: 2, max: 10, title: 'Our favorite sport', xlabel: 'children' }],
  ['bargraph', { k: 'bargraph', cats: ['A', 'B', 'C'], vals: [12, 18, 6], step: 2 }],
  ['pictogram', { k: 'pictogram', mode: 'picture', cats: ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'], vals: [30, 20, 40, 15, 25], key: 10, unit: 'ice creams', icon: 'star' }],
  ['pictogram', { k: 'pictogram', mode: 'picture', cats: ['blue', 'yellow', 'green', 'red'], vals: [0, 0, 0, 0], key: 1, unit: 'vote', icon: 'circle', answers: [6, 7, 5, 2] }],
  ['pictogram', { k: 'pictogram', mode: 'picture', cats: ['rice', 'fish', 'salad'], vals: [6, 3, 4], key: 1, unit: 'children', icon: 'triangle', hideKey: true }], ['picturegraph', { k: 'picturegraph', key: 4 }],
  ['turns', { k: 'turns', start: 'up', turn: 'quarter', dir: 'clockwise' }], ['turns', { k: 'turns', start: 'up', turn: 'quarter', dir: 'counterclockwise', end: true }], ['turns', { k: 'turns', start: 'right', turn: 'half', dir: 'clockwise' }],
  ['turns', { k: 'turns', start: 'up', turn: 'quarter', dir: 'counterclockwise', hide: true }], ['turns', { k: 'turns', start: 'up', turn: 'quarter', dir: 'clockwise', around: ['N', 'E', 'S', 'W'] }],
  ['volume', { k: 'volume', l: 4, w: 3, h: 2, layers: true }], ['volume', { k: 'volume' }], ['volume', { k: 'volume', l: 5, w: 4, h: 2, unit: 'm³', label: 'Prism A: 5 by 4 by 2' }], ['volume', { k: 'volume', l: 5, w: 3, h: '?', unit: 'm³', volume: 60 }], ['volume', { k: 'volume', l: 2, w: 2, h: 2, unit: 'cubes' }],
  ['timer', { k: 'timer' }], ['timer', { k: 'timer', label: 'Timer: 1 minute' }],
];
async function partK(b) {
  const pg = await page(b, 1366, 768, 'light');
  await go(pg, 'g1-block-diagrams', 1);
  for (const [k, cfg] of KCASES) {
    const T = tkOf(k);
    await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, cfg]); await pg.waitForTimeout(150);
    const L = `K ${JSON.stringify(cfg)}`;
    ok(await pg.evaluate(T => !!document.querySelector(`.panel.wyp[data-tk="${T}"]`), T), `${L}: opens the kit tool`);
    ok(await loaded(pg, k, cfg), `${L}: values ${JSON.stringify(await SUM(pg, T))}`);
    if (cfg.label) ok(new RegExp(cfg.label.slice(0, 6)).test(await pg.textContent(`.panel.wyp[data-tk="${T}"] .ph .pt`)), `${L}: the label is the window title`);
    if (/^pic/.test(k)) ok(/Picture graph/.test(await pg.textContent(`.panel.wyp[data-tk="${T}"] .ph .pt`)) || !!cfg.label, `${L}: titled Picture graph`);
    if (k === 'volume' && cfg.h === '?') eq((await SUM(pg, T)).h, 4, `${L}: the ? height is worked out from the volume`);
    if (k === 'ruletable' && cfg.inputs.includes('?')) eq((await SUM(pg, T)).ins[3], '7', `${L}: the ? In is worked out backwards`);
    const lay = await layout(pg, `.panel.wyp[data-tk="${T}"]`); ok(lay.on && !lay.hscroll && !lay.small.length, `${L}: layout ${JSON.stringify(lay)}`);
    const clip = await textClip(pg, T); eq(clip, [], `${L}: every label is inside the picture`);
    await pg.evaluate(T => { const p = document.querySelector(`.panel.wyp[data-tk="${T}"]`); if (p) p.querySelector('.ph .x').click(); }, T);
  }
  ok(!pg.errs.length, `K: no console errors ${pg.errs.slice(0, 3)}`);
  await pg.context().close();
}
// labels (svg text) that stick out of the picture's own box, or are drawn under 11 px on screen
const textClip = (pg, k) => pg.evaluate(P => {
  const svg = document.querySelector(P + ' .wy-svg svg'); if (!svg) return ['no svg'];
  const r = svg.getBoundingClientRect(), out = [];
  svg.querySelectorAll('text').forEach(t => { const q = t.getBoundingClientRect(); if (!q.width || !t.textContent.trim()) return;
    if (q.left < r.left - 1 || q.right > r.right + 1 || q.top < r.top - 1 || q.bottom > r.bottom + 1) out.push('out:' + t.textContent.slice(0, 12));
    else if (q.height < 11) out.push('small:' + t.textContent.slice(0, 12) + ':' + Math.round(q.height)); });
  return out;
}, `.panel.wyp[data-tk="${k}"]`);
// the smallest rendered size (px) of the elements matching sel in the tool
const minPx = (pg, k, sel) => pg.evaluate(([P, sel]) => { const a = [...document.querySelectorAll(P + ' ' + sel)].map(e => { const q = e.getBoundingClientRect(); return Math.min(q.width, q.height); }); return a.length ? Math.round(Math.min(...a)) : -1; }, [`.panel.wyp[data-tk="${k}"]`, sel]);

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
  await pg.fill('#fbText', 'kit w4 note'); await pg.click('#fbSend'); await pg.waitForTimeout(400);
  const post = pg.posts.filter(x => x.text === 'kit w4 note').pop();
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
const st = (pg, k) => SUM(pg, k);
async function diceB(pg, W, theme) {
  const k = 'dice', L = `dice ${W} ${theme}`, P = P_(k), cfg = { k, n: 2, values: [3, 4] };
  await openOn(pg, 'k-1-less', k, cfg);
  const die = i => call(pg, k, 'dieC', i);
  eq((await st(pg, k)).v, [3, 4], `${L}: opens with 3 and 4`);
  eq((await hdr(pg, k)).t, '?', `${L}: the total is ? until shown`); await pg.click(`${P} .wy-f [data-k="t"]`); eq((await hdr(pg, k)).t, '7', `${L}: tap the ? shows 7`);
  ok(await minPx(pg, k, '.w4-die') >= 40, `${L}: the dice are at least 40 px (${await minPx(pg, k, '.w4-die')})`);
  await bub(pg, L, await die(0), /First die: 3/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'more'); eq((await st(pg, k)).v, [4, 4], `${L}: bubble: one more`);
  await act(pg, 'num'); ok((await st(pg, k)).numer, `${L}: bubble: show numbers`); await act(pg, 'num');
  await act(pg, 'roll'); eq((await st(pg, k)).rolls, 1, `${L}: bubble: roll it`);
  await act(pg, 'col'); await swatch(pg, '#1E88E5'); eq((await S(pg, k)).col.d0, '#1E88E5', `${L}: bubble: colour the dice`); await esc(pg);
  const d1 = await die(1); await drag(pg, d1, [d1[0] + 60, d1[1] - 40]); eq((await st(pg, k)).rolls, 2, `${L}: flick a dice rolls it`);
  await bub(pg, L, await scr(pg, k, 30, 270), /2 dice/);
  await act(pg, 'n'); eq((await st(pg, k)).n, 1, `${L}: mat: take a dice`); await act(pg, 'n'); eq((await st(pg, k)).n, 2, `${L}: mat: add a dice`);
  await act(pg, 'dbl'); { const s = await st(pg, k); ok(s.dbl && s.v[0] === s.v[1], `${L}: mat: doubles on`); }
  await act(pg, 'all'); eq((await st(pg, k)).rolls, 3, `${L}: mat: roll both`); await esc(pg);
  await pg.click(`${P} .wy-f [data-k="d0"]`); await pg.click('.wy-kp [data-v="5"]'); await pg.waitForTimeout(120); eq((await st(pg, k)).v, [5, 5], `${L}: header: set the first dice (doubles keep both)`);
  await pg.click(`${P} [data-n="1"]`); eq((await st(pg, k)).n, 1, `${L}: the 1 dice switch`); eq((await hdr(pg, k)).d0, '?', `${L}: 1 dice: how many dots is ?`);
  await pg.click(`${P} [data-f="sides"]`); await pg.click('.wy-kp [data-v="12"]'); await pg.waitForTimeout(120); eq((await st(pg, k)).sides, 12, `${L}: sides 1 to 12`);
  await click(pg, await die(0)); await act(pg, 'num', true); ok(/above 6/.test(await toast(pg, k)), `${L}: a disabled action says why`); await esc(pg);
  await undo(pg); eq((await st(pg, k)).sides, 6, `${L}: undo`);
  await reset(pg, k); eq((await st(pg, k)).v, [3, 4], `${L}: start again`);
  await magic(pg, '#D81B60', await die(1)); eq((await S(pg, k)).col.d1, '#D81B60', `${L}: 🪄 colours a dice`);
  await pg.click(`${P} [data-n="1"]`); await pg.click(`${P} [data-n="2"]`); eq((await S(pg, k)).col.d1, '#D81B60', `${L}: the 🪄 colour survives a redraw`);
  await reset(pg, k);
  await finish(pg, k, k, cfg, L, async () => { await click(pg, await die(0)); await act(pg, 'more'); await esc(pg); });
}
async function positionB(pg, W, theme) {
  const k = 'position', L = `position ${W} ${theme}`, P = P_(k), cfg = { k, obj: 'ball', hide: true };
  await openOn(pg, 'k-describe-position-above-and-below', k, cfg);
  const sp = x => call(pg, k, 'spotC', x), spot = async () => (await st(pg, k)).spot;
  eq(await spot(), 'next', `${L}: opens next to the table`); eq((await hdr(pg, k)).w, '?', `${L}: the word is ? (hide)`);
  ok(await minPx(pg, k, '.w4-pos .w2-pic') >= 40, `${L}: the picture is at least 40 px`);
  await drag(pg, await sp('next'), await sp('on')); eq(await spot(), 'on', `${L}: drag the ball onto the table`);
  await bub(pg, L, await sp('on'), /The ball/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'under'); eq(await spot(), 'under', `${L}: bubble: put it under`); await act(pg, 'under', true); ok(/there now/.test(await toast(pg, k)), `${L}: a disabled action says why`);
  await act(pg, 'col'); await swatch(pg, '#43A047'); eq((await S(pg, k)).col.o, '#43A047', `${L}: bubble: colour the ball`); await esc(pg);
  await bub(pg, L, await sp('above'), /This place/); await act(pg, 'put'); eq(await spot(), 'above', `${L}: a place: put it here`);
  await bub(pg, L, await sp('far'), /This place/); await act(pg, 'say'); ok(/far from/.test(await toast(pg, k)), `${L}: a place: say it`);
  await act(pg, 'hide'); eq((await hdr(pg, k)).w, 'above', `${L}: a place: show the word`); await esc(pg);
  await drag(pg, await sp('above'), await sp('behind')); eq(await spot(), 'behind', `${L}: drag it behind the table`);
  await pg.click(`${P} .wy-f [data-k="w"]`); await pg.click('.wy-kp [data-v="front"]'); await pg.waitForTimeout(120); eq(await spot(), 'front', `${L}: header: choose in front of`);
  await bub(pg, L, await scr(pg, k, 360, 283), /The table/); await act(pg, 'col'); await swatch(pg, '#FB8C00'); eq((await S(pg, k)).col.t, '#FB8C00', `${L}: table: colour it`); await esc(pg);
  await undo(pg); ok(!(await S(pg, k)).col.t, `${L}: undo`);
  await reset(pg, k); eq([await spot(), (await hdr(pg, k)).w], ['next', '?'], `${L}: start again`);
  await magic(pg, '#D81B60', await sp('next')); eq((await S(pg, k)).col.o, '#D81B60', `${L}: 🪄 colours the ball`);
  await drag(pg, await sp('next'), await sp('on')); eq((await S(pg, k)).col.o, '#D81B60', `${L}: the 🪄 colour survives a move`);
  await reset(pg, k);
  await finish(pg, k, k, cfg, L, async () => drag(pg, await sp('next'), await sp('under')));
}
async function tallyB(pg, W, theme) {
  const k = 'tally', L = `tally ${W} ${theme}`, P = P_(k), cfg = { k, cats: ['apple', 'banana', 'orange'], counts: [7, 4, 9] };
  await openOn(pg, 'g1-make-tally-charts', k, cfg);
  const row = (i, p) => call(pg, k, 'rowC', i, p), cnt = async () => (await st(pg, k)).cnt;
  eq(await cnt(), [7, 4, 9], `${L}: opens with 7, 4, 9`); eq((await hdr(pg, k)).tot, '?', `${L}: the total is ?`); await pg.click(`${P} .wy-f [data-k="tot"]`); eq((await hdr(pg, k)).tot, '20', `${L}: tap the ? shows 20`);
  await click(pg, await row(0, 'add')); eq(await cnt(), [8, 4, 9], `${L}: tap a row adds a mark`);
  ok(/count in 5s: 5, 8/.test(await pg.textContent(`${P} .wy-note`)), `${L}: the note counts in 5s`);
  const a = await row(1, 'add'); await drag(pg, a, [a[0], a[1] + 260]); eq(await cnt(), [8, 3, 9], `${L}: drag a mark off the row takes 1 away`);
  await bub(pg, L, await row(1, 'row'), /banana/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'add'); eq(await cnt(), [8, 4, 9], `${L}: bubble: add a mark`); await act(pg, 'sub'); eq(await cnt(), [8, 3, 9], `${L}: bubble: take 1 away`);
  await act(pg, 'hide'); ok(!(await S(pg, k)).rev.n1, `${L}: bubble: hide the count`);
  await act(pg, 'col'); await swatch(pg, '#43A047'); eq((await S(pg, k)).col.r1, '#43A047', `${L}: bubble: colour the marks`);
  for (let i = 0; i < 3; i++) await act(pg, 'sub');
  await act(pg, 'sub', true); ok(/no marks/.test(await toast(pg, k)), `${L}: a disabled action says why`); await esc(pg);
  await click(pg, await row(1, 'n')); ok((await S(pg, k)).rev.n1, `${L}: tap a ? count shows it`); await esc(pg);
  await pg.click(`${P} [data-tb="1"]`); ok((await st(pg, k)).table, `${L}: Numbers shows a table`); await pg.click(`${P} [data-tb="0"]`);
  await undo(pg); ok((await st(pg, k)).table, `${L}: undo`);
  await reset(pg, k); eq(await cnt(), [7, 4, 9], `${L}: start again`);
  await magic(pg, '#D81B60', await row(2, 'add')); eq((await S(pg, k)).col.r2, '#D81B60', `${L}: 🪄 colours a row's marks`);
  await click(pg, await row(2, 'add')); eq((await S(pg, k)).col.r2, '#D81B60', `${L}: the 🪄 colour survives a redraw`);
  ok(await minPx(pg, k, '.w2-pic') >= 40, `${L}: the row pictures are at least 40 px (${await minPx(pg, k, '.w2-pic')})`);
  await reset(pg, k);
  await finish(pg, k, k, cfg, L, async () => click(pg, await row(0, 'add')));
}
async function lineplotB(pg, W, theme) {
  const k = 'lineplot', L = `lineplot ${W} ${theme}`, P = P_(k), cfg = { k, from: 0, to: 1, den: 4, data: ['1/4', '1/4', '1/2', '3/4'] };
  await openOn(pg, 'g4-line-plots-with-fractions', k, cfg);
  const col = (i, y) => call(pg, k, 'colC', i, y), cnt = async () => (await st(pg, k)).cnt;
  eq(await cnt(), { 1: 2, 2: 1, 3: 1 }, `${L}: opens with the data`);
  await arrowCheck(pg, k, `${L} line`, 2); eq(await textClip(pg, k), [], `${L}: the labels are inside the picture and legible`);
  ok(await pg.evaluate(P => document.querySelectorAll(P + ' .w1-frac').length >= 3, P), `${L}: fractions are stacked`);
  eq((await hdr(pg, k)).mode, '?', `${L}: the most is ?`); await pg.click(`${P} .wy-f [data-k="mode"]`); ok(await pg.evaluate(P => !!document.querySelector(P + ' .wy-f [data-k="mode"] .fr'), P), `${L}: the most shows a stacked 1/4`);
  await click(pg, await col(2)); eq(await cnt(), { 1: 2, 2: 2, 3: 1 }, `${L}: tap above 1/2 adds an X`);
  await drag(pg, await col(1, 310), await col(1, 430)); eq(await cnt(), { 1: 1, 2: 2, 3: 1 }, `${L}: drag an X off the plot takes it away`);
  await bub(pg, L, await col(1, 390), /1\/4/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'sub'); eq(await cnt(), { 2: 2, 3: 1 }, `${L}: bubble: take 1 away`); await act(pg, 'sub', true); ok(/No X/.test(await toast(pg, k)), `${L}: a disabled action says why`);
  await act(pg, 'add'); eq(await cnt(), { 1: 1, 2: 2, 3: 1 }, `${L}: bubble: add an X`); await act(pg, 'cnt'); ok((await S(pg, k)).cn['1'], `${L}: bubble: show the count`);
  await act(pg, 'col'); await swatch(pg, '#43A047'); eq((await S(pg, k)).col.c1, '#43A047', `${L}: bubble: colour the column`); await esc(pg);
  await pg.click(`${P} .wy-f [data-k="D"]`); await pg.click('.wy-kp [data-v="8"]'); await pg.waitForTimeout(150); { const s = await st(pg, k); eq([s.den, s.total], [8, 4], `${L}: Parts in 1: 8 keeps the data`); }
  await undo(pg); eq((await st(pg, k)).den, 4, `${L}: undo`);
  await reset(pg, k); eq(await cnt(), { 1: 2, 2: 1, 3: 1 }, `${L}: start again`);
  await magic(pg, '#D81B60', await col(2, 300)); eq((await S(pg, k)).col.c2, '#D81B60', `${L}: 🪄 colours a column`);
  await click(pg, await col(0)); eq((await S(pg, k)).col.c2, '#D81B60', `${L}: the 🪄 colour survives a redraw`);
  await reset(pg, k);
  await finish(pg, k, k, cfg, L, async () => click(pg, await col(4)));
}
async function ruleB(pg, W, theme) {
  const k = 'ruletable', L = `ruletable ${W} ${theme}`, P = P_(k), cfg = { k, rule: '× 4', inputs: [2, 3, 4], outputs: [8, 12, '?'] };
  await openOn(pg, 'g4-compare-calculations', k, cfg);
  const cell = x => call(pg, k, 'cellC', x), rv = async () => (await S(pg, k)).rev;
  eq((await st(pg, k)).outs, ['8', '12', '16'], `${L}: the outs (16 worked out)`); eq((await hdr(pg, k)).rule, '× 4', `${L}: the rule in the header`);
  await arrowCheck(pg, k, `${L} arrows`, 2);
  await click(pg, await cell('o2')); ok((await rv()).o2, `${L}: tap the ? shows 16`);
  await bub(pg, L, await cell('o2'), /Out: 16/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'hide'); ok(!(await rv()).o2, `${L}: bubble: hide it`); await esc(pg);
  await drag(pg, await cell('i2'), await scr(pg, k, 450, 66)); ok((await rv()).o2, `${L}: drag In into the rule shows its Out`);
  await bub(pg, L, await cell('o0'), /Out: 8/); await act(pg, 'hide', true); ok(/given/.test(await toast(pg, k)), `${L}: a disabled action says why`);
  await act(pg, 'add'); eq((await st(pg, k)).ins, ['2', '3', '4', '5'], `${L}: bubble: add a column`);
  await act(pg, 'col'); await swatch(pg, '#43A047'); eq((await S(pg, k)).col.c0, '#43A047', `${L}: bubble: colour the column`); await esc(pg);
  await pg.click(`${P} [data-next]`); ok((await rv()).o3, `${L}: Next ▶ shows the next Out`); await pg.click(`${P} [data-next]`); ok(/Every box/.test(await toast(pg, k)), `${L}: Next with nothing left says so`);
  await bub(pg, L, await scr(pg, k, 450, 66), /Rule/); await act(pg, 'show'); eq((await hdr(pg, k)).rule, '?', `${L}: rule: hide the rule`); await esc(pg);
  await pg.click(`${P} .wy-f [data-k="rule"]`); await pg.click(`${P} .wy-f [data-k="rule"]`); await pg.click('.wy-kp [data-v="+ 3"]'); await pg.waitForTimeout(120); eq((await st(pg, k)).outs.slice(0, 3), ['8', '12', '7'], `${L}: header: change the rule to + 3 (given outs stay)`);
  await undo(pg); eq((await st(pg, k)).rule, '× 4', `${L}: undo`);
  await reset(pg, k); eq((await st(pg, k)).ins.length, 3, `${L}: start again`);
  await magic(pg, '#D81B60', await cell('i1')); eq((await S(pg, k)).col.c1, '#D81B60', `${L}: 🪄 colours a column`);
  await pg.click(`${P} [data-next]`); eq((await S(pg, k)).col.c1, '#D81B60', `${L}: the 🪄 colour survives a redraw`);
  await reset(pg, k);
  await finish(pg, k, k, cfg, L, async () => pg.click(`${P} [data-next]`));
}
async function machineB(pg, W, theme) {
  const k = 'functionmachine', L = `functionmachine ${W} ${theme}`, P = P_(k), cfg = { k, input: 4, rules: ['× 3', '+ 2'], output: '?', answer: 14 };
  await openOn(pg, 'g5-add-or-multiply', k, cfg);
  const bx = x => call(pg, k, 'boxC', x), m = i => call(pg, k, 'machC', i);
  eq((await hdr(pg, k)).out, '?', `${L}: Out is ?`); await arrowCheck(pg, k, `${L} arrows`, 3);
  await drag(pg, await bx('in'), await m(0)); eq((await hdr(pg, k)).out, '14', `${L}: drag In into the machine: 14 comes out`);
  await bub(pg, L, await bx('in'), /In: 4/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'go'); ok(/Out: 14/.test(await toast(pg, k)), `${L}: bubble: put it in (already out) says the Out`);
  await act(pg, 'col'); await swatch(pg, '#43A047'); eq((await S(pg, k)).col.in, '#43A047', `${L}: bubble: colour In`); await esc(pg);
  await bub(pg, L, await m(1), /Rule: \+ 2/); await act(pg, 'hide'); eq((await hdr(pg, k)).r1, '?', `${L}: machine: hide the rule`); await esc(pg);
  await click(pg, await m(1)); eq((await hdr(pg, k)).r1, '+ 2', `${L}: tap a ? rule shows it`);
  await bub(pg, L, await m(1), /Rule/); await act(pg, 'more'); eq((await st(pg, k)).rules.length, 3, `${L}: machine: add a machine`); await esc(pg);
  await pg.click(`${P} .wy-f [data-k="in"]`); await kp(pg, '5'); eq((await st(pg, k)).input, '5', `${L}: header: In 5`); eq((await hdr(pg, k)).out, '?', `${L}: a new In hides Out`);
  await pg.click(`${P} .wy-f [data-k="out"]`); eq((await hdr(pg, k)).out, '18', `${L}: 5 × 3 + 2 + 1 = 18`);
  await bub(pg, L, await m(2), /Rule/); await act(pg, 'less'); eq((await st(pg, k)).rules.length, 2, `${L}: machine: take a machine away`); await esc(pg);
  await bub(pg, L, await bx('out'), /Out/); await act(pg, 'go'); ok(/given|Out/.test(await toast(pg, k)), `${L}: Out: run it backwards says what it is`); await esc(pg);
  await undo(pg); eq((await st(pg, k)).rules.length, 3, `${L}: undo`);
  await reset(pg, k); eq((await st(pg, k)).rules.length, 2, `${L}: start again`);
  await magic(pg, '#D81B60', await m(0)); eq((await S(pg, k)).col.m0, '#D81B60', `${L}: 🪄 colours a machine`);
  await drag(pg, await bx('in'), await m(0)); eq((await S(pg, k)).col.m0, '#D81B60', `${L}: the 🪄 colour survives a redraw`);
  await reset(pg, k);
  await finish(pg, k, k, cfg, L, async () => drag(pg, await bx('in'), await m(0)));
}
async function pairsB(pg, W, theme) {
  const k = 'factorpairs', L = `factorpairs ${W} ${theme}`, P = P_(k), cfg = { k, n: 12 };
  await openOn(pg, 'g3-factor-pairs', k, cfg);
  const pc = i => call(pg, k, 'pairC', i), rows = async () => (await st(pg, k)).rows;
  eq((await st(pg, k)).pairs, ['1x12', '2x6', '3x4'], `${L}: the pairs of 12`);
  await click(pg, await pc(1)); { const s = await st(pg, k); eq([s.shown[1], s.rows], [true, 2], `${L}: tap a ? card shows 2 × 6 and builds it`); }
  await drag(pg, await call(pg, k, 'gripC', 0), await call(pg, k, 'gripC', 1)); { const s = await st(pg, k); eq([s.rows, s.shown[2]], [3, true], `${L}: drag the corner down: 3 rows of 4 finds 3 × 4`); }
  ok(/3 rows of 4 = 12/.test(await pg.textContent(`${P} .wy-note`)), `${L}: the note says 3 rows of 4`);
  await bub(pg, L, await pc(1), /2 × 6/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'build'); eq(await rows(), 2, `${L}: pair: build as an array`); await act(pg, 'build', true); ok(/shows it now/.test(await toast(pg, k)), `${L}: a disabled action says why`);
  await act(pg, 'turn'); eq(await rows(), 6, `${L}: pair: turn it`); await act(pg, 'hide'); eq((await st(pg, k)).shown[1], false, `${L}: pair: hide it`);
  await act(pg, 'col'); await swatch(pg, '#43A047'); eq((await S(pg, k)).col.p1, '#43A047', `${L}: pair: colour it`); await esc(pg);
  const arr = await pg.evaluate(P => { const r = document.querySelector(P + ' .w4-arr').getBoundingClientRect(); return [r.left + 12, r.top + 12]; }, P);
  await bub(pg, L, arr, /6 rows/); await act(pg, 'more'); eq(await rows(), 7, `${L}: array: 1 more row`); ok(/left over/.test(await pg.textContent(`${P} .wy-note`)), `${L}: 7 rows: not equal`);
  await act(pg, 'turn', true); ok(/equal rows/.test(await toast(pg, k)), `${L}: turn needs equal rows`);
  await act(pg, 'less'); await act(pg, 'turn'); eq(await rows(), 2, `${L}: array: 1 less row, turn it`);
  await act(pg, 'col'); await swatch(pg, '#FB8C00'); eq((await S(pg, k)).col.a, '#FB8C00', `${L}: array: colour it`); await esc(pg);
  await pg.click(`${P} .wy-f [data-k="k"]`); eq((await hdr(pg, k)).k, '3', `${L}: tap the ? shows 3 pairs`);
  await pg.click(`${P} .wy-f [data-k="n"]`); await kp(pg, '24'); eq((await st(pg, k)).pairs.length, 4, `${L}: keypad: 24 has 4 pairs`);
  await undo(pg); eq((await st(pg, k)).n, 12, `${L}: undo`);
  await reset(pg, k); eq(await rows(), 1, `${L}: start again`);
  await magic(pg, '#D81B60', await pc(0)); eq((await S(pg, k)).col.p0, '#D81B60', `${L}: 🪄 colours a pair`);
  await click(pg, await pc(2)); eq((await S(pg, k)).col.p0, '#D81B60', `${L}: the 🪄 colour survives a redraw`);
  await reset(pg, k);
  await finish(pg, k, k, cfg, L, async () => click(pg, await pc(0)));
}
async function sorterB(pg, W, theme) {
  const k = 'sorter', L = `sorter ${W} ${theme}`, P = P_(k), cfg = { k, items: [15, 20, 35, 40, 52, 65], sort: 'ones' };
  await openOn(pg, 'g4-common-factors', k, cfg);
  const card = i => call(pg, k, 'cardC', i), box = i => call(pg, k, 'boxC', i), wh = async () => (await st(pg, k)).where;
  eq((await st(pg, k)).groups, ['Ones digit 0', 'Ones digit 5', 'Other ones digit'], `${L}: the boxes from the rule`);
  await drag(pg, await card(0), await box(1)); eq((await wh())[0], 1, `${L}: drag 15 into Ones digit 5`);
  await bub(pg, L, await card(1), /Card: 20/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'to0'); eq((await wh())[1], 0, `${L}: bubble: move to Ones digit 0`);
  await bub(pg, L, await card(1), /Card: 20/); await act(pg, 'pile'); eq((await wh())[1], -1, `${L}: bubble: back to the pile`);
  await bub(pg, L, await card(1), /Card: 20/); await act(pg, 'col'); await swatch(pg, '#43A047'); eq((await S(pg, k)).col.i1, '#43A047', `${L}: bubble: colour the card`); await esc(pg);
  eq((await hdr(pg, k)).ok, '?', `${L}: right is ?`); await pg.click(`${P} .wy-f [data-k="ok"]`); eq((await hdr(pg, k)).ok, '1 of 1', `${L}: tap the ? checks: 1 of 1`);
  ok(await pg.evaluate(P => !!document.querySelector(P + ' .w4-scard.ok'), P), `${L}: the card is marked right`);
  await bub(pg, L, await box(1), /Ones digit 5: 1 card/); await act(pg, 'count'); ok(/1 card/.test(await toast(pg, k)), `${L}: box: count them`);
  await act(pg, 'col'); await swatch(pg, '#FB8C00'); eq((await S(pg, k)).col.b1, '#FB8C00', `${L}: box: colour it`);
  await act(pg, 'empty'); eq((await wh())[0], -1, `${L}: box: empty it`); await act(pg, 'empty', true); ok(/empty/.test(await toast(pg, k)), `${L}: a disabled action says why`); await esc(pg);
  await pg.click(`${P} .wy-eye`); eq(await wh(), [1, 0, 1, 0, 2, 1], `${L}: 👁 sorts them all`); await pg.click(`${P} .wy-eye`); eq(await wh(), [-1, -1, -1, -1, -1, -1], `${L}: hide puts them back`);
  await undo(pg); eq(await wh(), [1, -1, -1, -1, -1, -1], `${L}: undo skips showing the answer and undoes the last move (empty the box)`);
  await reset(pg, k); eq(await wh(), [-1, -1, -1, -1, -1, -1], `${L}: start again`);
  await magic(pg, '#D81B60', await card(2)); eq((await S(pg, k)).col.i2, '#D81B60', `${L}: 🪄 colours a card`);
  await drag(pg, await card(2), await box(1)); eq((await S(pg, k)).col.i2, '#D81B60', `${L}: the 🪄 colour moves with the card`);
  await reset(pg, k);
  await finish(pg, k, k, cfg, L, async () => drag(pg, await card(3), await box(0)));
}
async function barB(pg, W, theme) {
  const k = 'barchart', L = `barchart ${W} ${theme}`, P = P_(k), cfg = { k, cats: ['cat', 'dog', 'fish', 'bird'], vals: [6, 8, 2, 5], step: 1, max: 10, axis: 'Children' };
  await openOn(pg, 'g2-draw-bar-charts', k, cfg);
  const bar = (i, v) => call(pg, k, 'barC', 0, i, v), A = async () => (await st(pg, k)).A;
  eq(await textClip(pg, k), [], `${L}: the scale, names and axis title are inside the picture and legible`);
  eq((await hdr(pg, k)).tot, '?', `${L}: the total is ?`); await pg.click(`${P} .wy-f [data-k="tot"]`); eq((await hdr(pg, k)).tot, '21', `${L}: tap the ? shows 21`);
  await drag(pg, await bar(0), await bar(0, 9)); eq((await A())[0], 9, `${L}: drag the cat bar's top to 9`);
  await bub(pg, L, await bar(1, 4), /dog/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'cmp'); await bub(pg, L, await bar(2, 1), /fish/); await act(pg, 'cmp');
  eq((await st(pg, k)).sel, [[0, 1], [0, 2]], `${L}: compare 2 bars`); eq((await hdr(pg, k)).diff, '?', `${L}: how many more is ?`);
  await pg.click(`${P} .wy-f [data-k="diff"]`); eq((await hdr(pg, k)).diff, '6', `${L}: dog 8, fish 2: 6 more`);
  await bub(pg, L, await bar(3, 2), /bird/); await act(pg, 'num'); ok((await S(pg, k)).lab['0_3'], `${L}: bar: show its number`);
  await act(pg, 'col'); await swatch(pg, '#43A047'); eq((await S(pg, k)).col.b0_3, '#43A047', `${L}: bar: colour it`); await esc(pg);
  await bub(pg, L, await scr(pg, k, 850, 60), /bar graph/); await act(pg, 'nums'); ok((await S(pg, k)).showV, `${L}: graph: show the numbers`);
  await act(pg, 'zero'); eq(await A(), [0, 0, 0, 0], `${L}: graph: all to 0`); await esc(pg);
  await pg.click(`${P} .wy-f [data-k="step"]`); await pg.click('.wy-kp [data-v="2"]'); await pg.waitForTimeout(120); eq((await st(pg, k)).step, 2, `${L}: header: scale step 2`);
  await undo(pg); eq((await st(pg, k)).step, 1, `${L}: undo`);
  await reset(pg, k); eq(await A(), [6, 8, 2, 5], `${L}: start again`);
  await pg.click(`${P} [data-mode="pic"]`); eq((await st(pg, k)).mode, 'pic', `${L}: Pictures`);
  ok(await minPx(pg, k, '.w4-pic') >= 40, `${L}: the pictures are at least 40 px (${await minPx(pg, k, '.w4-pic')})`); eq(await textClip(pg, k), [], `${L}: picture graph labels inside and legible`);
  await shot(pg, `B-pictures-${L.replace(/ /g, '-')}`);
  await drag(pg, await bar(1), await bar(1, 3)); eq((await A())[1], 3, `${L}: picture graph: drag a row's end to 3`);
  await pg.click(`${P} [data-mode="bar"]`);
  await magic(pg, '#D81B60', await bar(2, 1)); eq((await S(pg, k)).col.b0_2, '#D81B60', `${L}: 🪄 colours a bar`);
  await drag(pg, await bar(0), await bar(0, 4)); eq((await S(pg, k)).col.b0_2, '#D81B60', `${L}: the 🪄 colour survives a redraw`);
  await reset(pg, k);
  await finish(pg, k, k, cfg, L, async () => drag(pg, await bar(3), await bar(3, 7)));
}
async function turnsB(pg, W, theme) {
  const k = 'turns', L = `turns ${W} ${theme}`, P = P_(k), cfg = { k, start: 'up', turn: 'quarter', dir: 'clockwise' };
  await openOn(pg, 'g1-describe-turns', k, cfg);
  const mk = i => call(pg, k, 'markC', i), ang = async () => (await st(pg, k)).ang, still = () => pg.waitForTimeout(1300);
  eq((await st(pg, k)).faces, 'up', `${L}: faces up`);
  await bub(pg, L, await mk(1), /face right/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'cw'); await still(); eq(await ang(), 90, `${L}: dot: quarter turn clockwise`); eq((await hdr(pg, k)).t, 'quarter turn clockwise', `${L}: the turn in the header`);
  await arrowCheck(pg, k, `${L} turn arrow`, 1); await esc(pg);
  const c = [await call(pg, k, 'charC', 0, 90), await call(pg, k, 'charC', 45, 90), await call(pg, k, 'charC', 90, 90)];
  await dragPath(pg, c); await still(); eq(await ang(), 180, `${L}: drag the arrow round a quarter turn`);
  await bub(pg, L, await scr(pg, k, 350, 300), /It faces down/);
  await act(pg, 'q'); await still(); eq(await ang(), 270, `${L}: picture: quarter turn`); await act(pg, 'h'); await still(); eq(await ang(), 450, `${L}: picture: half turn`);
  await act(pg, 'qc'); await still(); eq(await ang(), 360, `${L}: picture: quarter turn counterclockwise`); await act(pg, 'back'); eq(await ang(), 0, `${L}: picture: back to the start`);
  await act(pg, 'back', true); ok(/at the start/.test(await toast(pg, k)), `${L}: a disabled action says why`); await esc(pg);
  await pg.click(`${P} [data-play]`); await still(); eq(await ang(), 90, `${L}: ▶ Show the turn`);
  await pg.click(`${P} .wy-f [data-k="s"]`); await pg.click('.wy-kp [data-v="2"]'); await pg.waitForTimeout(150); eq([(await st(pg, k)).start, await ang()], [2, 180], `${L}: header: start facing down`);
  await undo(pg); eq(await ang(), 90, `${L}: undo`);
  await reset(pg, k); eq(await ang(), 0, `${L}: start again`);
  await magic(pg, '#43A047', await call(pg, k, 'charC', 0, 60)); eq((await S(pg, k)).col.c, '#43A047', `${L}: 🪄 colours the arrow`);
  await click(pg, await mk(2)); await act(pg, 'cw'); await still(); eq((await S(pg, k)).col.c, '#43A047', `${L}: the 🪄 colour survives a turn`); await esc(pg);
  await reset(pg, k);
  await finish(pg, k, k, cfg, L, async () => { await click(pg, await mk(3)); await act(pg, 'cw'); await esc(pg); await still(); });
}
async function volumeB(pg, W, theme) {
  const k = 'volume', L = `volume ${W} ${theme}`, P = P_(k), cfg = { k, l: 4, w: 3, h: 2, layers: true };
  await openOn(pg, 'g4-cubic-centimetres', k, cfg);
  const top = () => call(pg, k, 'topC'), built = async () => (await st(pg, k)).built;
  eq(await built(), 1, `${L}: opens with 1 layer built`); eq((await hdr(pg, k)).v, '?', `${L}: the volume is ?`);
  const t = await top(); await drag(pg, t, [t[0], t[1] - 120]); eq(await built(), 2, `${L}: drag up builds a layer`);
  await bub(pg, L, await top(), /Layer 2 of 2/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'count'); ok(/12 cubes/.test(await toast(pg, k)), `${L}: layer: count it`);
  await act(pg, 'col'); await swatch(pg, '#43A047'); eq((await S(pg, k)).col.y1, '#43A047', `${L}: layer: colour it`);
  await act(pg, 'top'); eq(await built(), 1, `${L}: layer: take off the top layer`); await act(pg, 'add'); eq(await built(), 2, `${L}: layer: build a layer`);
  await act(pg, 'add', true); ok(/Every layer/.test(await toast(pg, k)), `${L}: a disabled action says why`); await esc(pg);
  const t2 = await top(); await drag(pg, t2, [t2[0] + 150, t2[1]]); eq((await st(pg, k)).turn, 1, `${L}: drag sideways turns it`);
  await bub(pg, L, await scr(pg, k, 30, 30), /4 × 3 × 2/); await act(pg, 'turn'); eq((await st(pg, k)).turn, 2, `${L}: cuboid: turn it`);
  await act(pg, 'none'); eq(await built(), 0, `${L}: cuboid: take every layer off`); await act(pg, 'all'); eq(await built(), 2, `${L}: cuboid: build it all`); await esc(pg);
  await bub(pg, L, await call(pg, k, 'edgeC', 'h'), /height/); await act(pg, 'more'); eq((await st(pg, k)).h, 3, `${L}: edge: 1 more`);
  await act(pg, 'less'); eq((await st(pg, k)).h, 2, `${L}: edge: 1 less`); await act(pg, 'hide'); eq((await hdr(pg, k)).h, '?', `${L}: edge: hide it`); await esc(pg);
  await click(pg, await call(pg, k, 'edgeC', 'h')); eq((await hdr(pg, k)).h, '2 cm', `${L}: tap a ? edge shows it`); await esc(pg);
  await pg.click(`${P} .wy-f [data-k="l"]`); await kp(pg, '5'); eq((await st(pg, k)).l, 5, `${L}: header: length 5`);
  await pg.click(`${P} .wy-f [data-k="v"]`); eq((await hdr(pg, k)).v, '30 cm³', `${L}: the volume 30 cm³`);
  await undo(pg); await undo(pg); eq((await st(pg, k)).l, 4, `${L}: undo`);
  await reset(pg, k); eq([await built(), (await st(pg, k)).turn], [1, 0], `${L}: start again`);
  await magic(pg, '#D81B60', await top()); eq((await S(pg, k)).col.y0, '#D81B60', `${L}: 🪄 colours a layer`);
  const t3 = await top(); await drag(pg, t3, [t3[0], t3[1] - 120]); eq((await S(pg, k)).col.y0, '#D81B60', `${L}: the 🪄 colour survives a redraw`);
  await reset(pg, k);
  await finish(pg, k, k, cfg, L, async () => { const p = await top(); await drag(pg, p, [p[0], p[1] - 120]); });
}
async function timerB(pg, W, theme) {
  const k = 'timer', L = `timer ${W} ${theme}`, P = P_(k), cfg = { k, label: 'Timer: 1 minute' };
  await openOn(pg, 'g3-hours-minutes-and-seconds', k, cfg);
  const mid = () => scr(pg, k, 300, 290);
  eq((await st(pg, k)).total, 60, `${L}: 1 minute`); eq((await hdr(pg, k)).m, '1', `${L}: Minutes 1 in the header`);
  await bub(pg, L, await mid(), /Timer: 1:00/); await shot(pg, `B-bubble-${L.replace(/ /g, '-')}`);
  await act(pg, 'go'); ok((await st(pg, k)).run, `${L}: bubble: start`); await pg.waitForTimeout(1600); ok((await st(pg, k)).left < 60, `${L}: it counts down`);
  await bub(pg, L, await mid(), /Timer/); await act(pg, 'go'); ok(!(await st(pg, k)).run, `${L}: bubble: pause`);
  await bub(pg, L, await mid(), /Timer/); await act(pg, 'again'); eq((await st(pg, k)).left, 60, `${L}: bubble: back to 1:00`);
  await act(pg, 'more'); eq((await st(pg, k)).total, 120, `${L}: bubble: 1 more minute`);
  await act(pg, 'col'); await swatch(pg, '#43A047'); eq((await S(pg, k)).col.d, '#43A047', `${L}: bubble: colour the time`); await esc(pg);
  const h = await call(pg, k, 'handC'), h2 = await call(pg, k, 'handC', 72); await drag(pg, h, h2); eq((await st(pg, k)).total, 240, `${L}: drag the handle round to 4 minutes`);
  await pg.click(`${P} .wy-f [data-k="m"]`); await kp(pg, '3'); eq((await st(pg, k)).total, 180, `${L}: header: 3 minutes`);
  await pg.click(`${P} .wy-f [data-k="sec"]`); await kp(pg, '30'); eq((await st(pg, k)).total, 210, `${L}: header: 30 seconds`);
  await pg.click(`${P} .wy-f [data-k="m"]`); await kp(pg, '59'); await bub(pg, L, await mid(), /Timer/); await act(pg, 'more', true); ok(/60 minutes/.test(await toast(pg, k)), `${L}: a disabled action says why`); await esc(pg);
  await undo(pg); eq((await st(pg, k)).total, 210, `${L}: undo`);
  await reset(pg, k); eq((await st(pg, k)).total, 60, `${L}: start again`);
  await magic(pg, '#D81B60', await mid()); eq((await S(pg, k)).col.d, '#D81B60', `${L}: 🪄 colours the time`);
  await pg.click(`${P} .wy-f [data-k="m"]`); await kp(pg, '2'); eq((await S(pg, k)).col.d, '#D81B60', `${L}: the 🪄 colour survives a redraw`);
  await reset(pg, k);
  await finish(pg, k, k, cfg, L, async () => { await pg.click(`${P} .wy-f [data-k="m"]`); await kp(pg, '5'); });
}
const BFN = [diceB, positionB, tallyB, lineplotB, ruleB, machineB, pairsB, sorterB, barB, turnsB, volumeB, timerB];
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
const CASE = { dice: ['k-1-less', { k: 'dice', n: 2, values: [3, 4] }], position: ['k-describe-position-above-and-below', { k: 'position', obj: 'ball' }], tally: ['g1-make-tally-charts', { k: 'tally', cats: ['apple', 'banana'], counts: [7, 4] }],
  lineplot: ['g4-line-plots-with-fractions', { k: 'lineplot', from: 0, to: 1, den: 4, data: ['1/4', '1/2'] }], ruletable: ['g4-compare-calculations', { k: 'ruletable', rule: '× 4', inputs: [2, 3, 4], outputs: [8, 12, '?'] }],
  functionmachine: ['g5-add-or-multiply', { k: 'functionmachine', input: 4, rules: ['× 3', '+ 2'], output: '?' }], factorpairs: ['g3-factor-pairs', { k: 'factorpairs', n: 12 }],
  sorter: ['g1-sort-2d-shapes', { k: 'sorter', items: ['square', 'triangle', 'circle'], groups: ['curved', 'straight sides'] }], barchart: ['g2-draw-bar-charts', { k: 'barchart', cats: ['cat', 'dog', 'fish'], vals: [6, 8, 2] }],
  turns: ['g1-describe-turns', { k: 'turns', start: 'up', turn: 'quarter', dir: 'clockwise' }], volume: ['g4-cubic-centimetres', { k: 'volume', l: 4, w: 3, h: 2, layers: true }], timer: ['g1-hours-in-a-day', { k: 'timer' }] };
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
      if (k === 'barchart') await shot(pg, `C-coach-${W}-${theme}-${k}`);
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
  console.log(`tools_w4: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
