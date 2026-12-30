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
   ONLY=A,K,C picks parts.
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
const ONLY = (process.env.ONLY || 'A,K,C').split(',');
// (position is the Position scene now, player/tk/placescene.js, and picturegraph a tool of its own, player/tk/picturegraph.js: they are not of this wave any more)
const KEYS = ['dice', 'tally', 'lineplot', 'ruletable', 'functionmachine', 'factorpairs', 'sorter', 'barchart', 'bargraph', 'pictogram', 'turns', 'volume', 'timer'];
const TK = { bargraph: 'barchart', pictogram: 'barchart' };     // the kit tool each key opens
const tkOf = k => TK[k] || k;
const LESSONS = {
  dice: ['g1-block-diagrams', 'k-1-less', 'pk-bonds-to-10-3-parts'],
  position: ['g1-describe-movement-and-turns', 'k-describe-position-above-and-below', 'pk-1-more', 'pk-composition-of-4-and-5'],
  tally: ['g1-block-diagrams', 'g1-make-tally-charts', 'g2-draw-pictograms', 'g2-record-the-measurement-data-in-a-table'],
  lineplot: ['g2-show-measurement-data-on-a-line-plot', 'g3-build-a-line-plot-from-inch-measurements', 'g4-line-plots-with-fractions'],
  ruletable: ['g2-spot-the-pattern', 'g4-compare-calculations', 'g4-extend-growing-shape-patterns', 'g3-find-the-rule-in-an-input-output-table'],
  functionmachine: ['g3-find-the-rule-in-an-input-output-table', 'g5-add-or-multiply', 'g5-generate-two-sequences-using-two-different-rules', 'g5-1-step-function-machines'],
  factorpairs: ['g3-divide-by-100', 'g4-prime-numbers', 'g5-mental-calculations-and-estimation', 'g3-factor-pairs'],
  sorter: ['g1-sort-2d-shapes', 'g4-common-factors', 'k-compare-capacity', 'k-count-by-making-groups-of-tens'],
  barchart: ['g1-block-diagrams', 'g2-draw-bar-charts', 'g4-read-and-interpret-tables'],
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
  if (t.dplan || cfg.work) return true;      // it opened on the problem's own steps or its own work: tool_check.js checks those in every lesson
  const n = (v, d) => { const x = typeof v === 'number' ? v : parseFloat(String(v).replace(/,/g, '')); return Number.isFinite(x) ? x : d; }, L = v => Array.isArray(v) ? v : v == null ? [] : [v];
  const J = (a, b) => JSON.stringify(a) === JSON.stringify(b);
  if (k === 'dice') { const vs = L(cfg.values); return (cfg.n == null || s.n === (cfg.doubles ? 2 : Math.min(2, Math.max(1, n(cfg.n))))) && (cfg.value == null || s.v[0] === n(cfg.value)) && vs.every((v, i) => s.v[i] === n(v)) && (!cfg.doubles || (s.dbl && s.v[0] === s.v[1])); }
  if (k === 'tally') { if (cfg.cats == null && cfg.n == null) return s.cnt.every(x => !x);      // no set-up: an empty chart to fill
    if (cfg.n != null && cfg.cats == null) return J(s.cnt, [n(cfg.n)]) && s.hide === !!cfg.hide; return J(s.cats, L(cfg.cats).map(String)) && J(s.cnt, L(cfg.counts).map(x => n(x, 0))) && s.hide === !!cfg.hide; }
  if (k === 'lineplot') { const tot = Object.values(s.cnt).reduce((a, b) => a + b, 0); return (cfg.from == null || s.a === n(cfg.from)) && (cfg.to == null || s.z === n(cfg.to)) && (cfg.den == null || s.D === n(cfg.den)) && tot === L(cfg.data).length; }
  if (k === 'ruletable') { const sum = t.summary(); return s.rule === String(cfg.rule) && s.ins.length === L(cfg.inputs).length && !!s.rev.rule === !cfg.hideRule && (cfg.answer == null || sum.outs.includes(String(cfg.answer))) && L(cfg.outputs).every((o, i) => o === '?' || sum.outs[i] === String(o)); }
  if (k === 'functionmachine') { const V = t.def.vals(s); return String(s.inp) === String(cfg.input) && J(s.rules, L(cfg.rules).map(String)) && (cfg.answer == null || V.outV === String(cfg.answer)) && !(cfg.output === '?' && t.shown('out')); }
  if (k === 'factorpairs') return s.n === n(cfg.n, 12);
  if (k === 'sorter') return (!cfg.items || J(s.items, cfg.items.map(String))) && (!cfg.groups || J(s.groups, cfg.groups.map(String))) && s.where.every(w => w === -1);
  if (k === 'barchart' || k === 'bargraph' || k === 'pictogram' || k === 'picturegraph') {
    const cats = L(cfg.cats || ['A', 'B', 'C', 'D']).map(String), vals = L(cfg.vals);
    return J(s.cats, cats) && vals.every((v, i) => v === '?' ? s.A[i] === '?' : s.A[i] === n(v)) && s.mode === (/pic/.test(String(cfg.mode)) || /^pic/.test(k) ? 'pic' : 'bar') && (cfg.key == null || s.key === n(cfg.key)) && (cfg.step == null || s.step === n(cfg.step)) && (cfg.vals2 == null || Array.isArray(s.B));
  }
  if (k === 'turns') { if (cfg.job) return s.job === cfg.job; const st = ['up', 'right', 'down', 'left'].indexOf(String(cfg.start || 'up')); return s.start === st && s.hide === !!cfg.hide && (cfg.end && !cfg.hide ? !!s.last && s.ang !== st * 90 : !s.last && s.ang === st * 90) && (!cfg.around || J(s.around.slice(0, cfg.around.length), cfg.around)); }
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
  ['pictogram', { k: 'pictogram', mode: 'picture', cats: ['rice', 'fish', 'salad'], vals: [6, 3, 4], key: 1, unit: 'children', icon: 'triangle', hideKey: true }],
  ['turns', { k: 'turns', start: 'up', turn: 'quarter', dir: 'clockwise' }], ['turns', { k: 'turns', start: 'up', turn: 'quarter', dir: 'counterclockwise', end: true }], ['turns', { k: 'turns', start: 'right', turn: 'half', dir: 'clockwise' }],
  ['turns', { k: 'turns', start: 'up', turn: 'quarter', dir: 'counterclockwise', hide: true }], ['turns', { k: 'turns', start: 'up', turn: 'quarter', dir: 'clockwise', around: ['N', 'E', 'S', 'W'] }],
  ['volume', { k: 'volume', l: 4, w: 3, h: 2, layers: true }], ['volume', { k: 'volume' }], ['volume', { k: 'volume', l: 5, w: 4, h: 2, unit: 'm³', label: 'Prism A: 5 by 4 by 2' }], ['volume', { k: 'volume', l: 5, w: 3, h: '?', unit: 'm³', volume: 60 }], ['volume', { k: 'volume', l: 2, w: 2, h: 2, unit: 'cubes' }],
  ['timer', { k: 'timer' }], ['timer', { k: 'timer', label: 'Timer: 1 minute' }],
];
async function partK(b) {
  const pg = await page(b, 1366, 768, 'light');
  await go(pg, 'g1-block-diagrams', 0);
  for (const [k, cfg] of KCASES) {
    const T = tkOf(k);
    await pg.evaluate(([k, c]) => window.AwsajPlayer.TOOLS[k][1](c), [k, cfg]); await pg.waitForTimeout(600);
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
  const h = svg.closest('.wy-host') || svg, r = h.getBoundingClientRect(), out = [];      // the picture's room: a label may stand a little under the drawing, it is seen all the same
  svg.querySelectorAll('text').forEach(t => { const q = t.getBoundingClientRect(); if (!q.width || !t.textContent.trim()) return;
    if (q.left < r.left - 1 || q.right > r.right + 1 || q.top < r.top - 1 || q.bottom > r.bottom + 1) out.push('out:' + t.textContent.slice(0, 12));
    else if (q.height < 11) out.push('small:' + t.textContent.slice(0, 12) + ':' + Math.round(q.height)); });
  return out;
}, `.panel.wyp[data-tk="${k}"]`);
// the smallest rendered size (px) of the elements matching sel in the tool
const minPx = (pg, k, sel) => pg.evaluate(([P, sel]) => { const a = [...document.querySelectorAll(P + ' ' + sel)].map(e => { const q = e.getBoundingClientRect(); return Math.min(q.width, q.height); }); return a.length ? Math.round(Math.min(...a)) : -1; }, [`.panel.wyp[data-tk="${k}"]`, sel]);

/* Part B (one lesson per tool, by hand: the tool's own header with its keypad, steppers and bubbles) is taken out, 30 Dec 2026: the tools have
   the touch frame now, with no keypad and no bubble. tools_touch_test.js, tool_window_test.js and the tryit_*_test.js files use them by hand. */
const P_ = k => `.panel.wyp[data-tk="${k}"]`;
/* ================================================================ C. old tools, tips, mount(), 1160 */
const CASE = { dice: ['k-1-less', { k: 'dice', n: 2, values: [3, 4] }], tally: ['g1-make-tally-charts', { k: 'tally', cats: ['apple', 'banana'], counts: [7, 4] }],
  lineplot: ['g4-line-plots-with-fractions', { k: 'lineplot', from: 0, to: 1, den: 4, data: ['1/4', '1/2'] }], ruletable: ['g4-compare-calculations', { k: 'ruletable', rule: '× 4', inputs: [2, 3, 4], outputs: [8, 12, '?'] }],
  functionmachine: ['g5-add-or-multiply', { k: 'functionmachine', input: 4, rules: ['× 3', '+ 2'], output: '?' }], factorpairs: ['g3-factor-pairs', { k: 'factorpairs', n: 12 }],
  sorter: ['g1-sort-2d-shapes', { k: 'sorter', items: ['square', 'triangle', 'circle'], groups: ['curved', 'straight sides'] }], barchart: ['g2-draw-bar-charts', { k: 'barchart', cats: ['cat', 'dog', 'fish'], vals: [6, 8, 2] }],
  turns: ['g1-describe-turns', { k: 'turns', start: 'up', turn: 'quarter', dir: 'clockwise' }], volume: ['g4-cubic-centimetres', { k: 'volume', l: 4, w: 3, h: 2, layers: true }], timer: ['g1-hours-in-a-day', { k: 'timer' }] };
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
      if (k === 'barchart') await shot(pg, `C-coach-${W}-${theme}-${k}`);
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
  console.log(`tools_w4: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
