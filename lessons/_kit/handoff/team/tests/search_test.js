/* The search box in the top bar (home/search.js, lessons/_kit/build_search.py; Tim, 25 Dec).
     python3 -m http.server 8741        (from the repo root)
     node lessons/_kit/handoff/team/tests/search_test.js 8741             everything
     node lessons/_kit/handoff/team/tests/search_test.js --find           the search alone, no browser
     node lessons/_kit/handoff/team/tests/search_test.js 8741 --tools     writes lessons/_kit/search_tools.json from the player
   The last browser part compares the player's tools with search_tools.json: when it fails, run --tools, then build_search.py. */
require('./teacher_view.js');
require('./tools_ready.js');
const fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '../../../../..'), S = require(path.join(ROOT, 'home/search.js'));
const D = JSON.parse(fs.readFileSync(path.join(ROOT, 'home/search_index.json'), 'utf8'));
const args = process.argv.slice(2), PORT = args.find(a => /^\d+$/.test(a)), WRITE = args.includes('--tools'), ONLY = args.includes('--find');
let ok = 0; const bad = [];
const t = (name, v, got) => { if (v) ok++; else { bad.push(name); console.log('FAIL', name, got === undefined ? '' : JSON.stringify(got)); } };

/* ---- the search alone */
function finds() {
  const find = (q, o) => S.find(D, q, o), title = r => r.lessons.map(x => D.L[x.i][1]), top = (r, n) => title(r).slice(0, n || 5).join(' | ');
  const T = [['perimeter', /perimeter/i], ['take away', /subtract|take away|taking/i], ['times tables', /times.table|multipl/i], ['كسر', /fraction/i], ['المحيط', /perimeter/i], ['perimiter', /perimeter/i], ['multiplcation', /multipl/i],
    ['long division', /long division/i], ['telling time', /time|clock/i], ['tarh', /subtract/i], ['shapes', /shape/i], ['place valu', /place value|tens and ones|hundreds/i]];
  T.forEach(([q, re]) => { const r = find(q); t('"' + q + '" gives the right lessons', r.lessons.length && title(r).slice(0, 5).some(x => re.test(x)) && title(r).slice(0, 1).every(x => re.test(x)), top(r)); });
  const g3 = find('grade 3 fractions'); t('"grade 3 fractions" keeps to Grade 3', g3.lessons.length > 5 && g3.lessons.every(x => D.L[x.i][3].some(w => w[0] === 'G3') || D.L[x.i][2] === 'G3'), top(g3));
  for (const q of ['3.MD.D.8', '3md8', '3.md.8', 'md.d.8']) { const r = find(q); t(q + ' finds the standard and its lessons', r.standards.some(x => D.C[x.i][0] === '3.MD.D.8') && r.lessons.length > 2, r.standards.map(x => D.C[x.i][0])); }
  t('ee 3.md.4 finds the Essential Element', find('ee 3.md.4').standards.some(x => D.C[x.i][0] === 'M.EE.3.MD.4'));
  t('a Grade 6 standard shows its lessons, no standard row', find('6.RP.A.3').lessons.length > 0 && !find('6.RP.A.3').standards.length);
  t('week 22 gives that week', find('week 22').lessons.every(x => D.L[x.i][3].some(w => w[1] === 22)));
  t('nonsense finds nothing', (r => !r.lessons.length && !r.tools.length)(find('zzqqxv')));
  const names = {}; D.L.forEach(l => { names[l[1]] = 1; });
  const miss = Object.keys(names).filter(n => !title(find(n)).slice(0, 3).some(x => x.toLowerCase().replace(/3-d/g, '3d').replace(/s\b/g, '') === n.toLowerCase().replace(/3-d/g, '3d').replace(/s\b/g, ''))); t('every lesson is found by its own name (top 3)', !miss.length, miss.slice(0, 6));
  const tm = D.T.filter((x, i) => !find(x[1]).tools.some(y => y.i === i)).map(x => x[1]); t('every tool is found by its name', !tm.length, tm);
  const fm = D.F.filter((x, i) => !find(x[1], {}).fluency.some(y => y.i === i)).map(x => x[1]); t('every fluency skill is found by its name', !fm.length, fm.slice(0, 5));
  const cm = D.C.filter(c => c[2] && !find(c[0]).standards.some(x => D.C[x.i][0] === c[0])).map(c => c[0]); t('every standard is found by its code', !cm.length, cm.slice(0, 5));
  const gone = D.L.filter(l => !fs.existsSync(path.join(ROOT, 'lessons', l[0], 'index.html'))); t('every lesson in the list exists', !gone.length, gone.length);
}

/* ---- in the browser */
async function pages() {
  const { chromium } = require('playwright'), B = 'http://127.0.0.1:' + PORT + '/', b = await chromium.launch();
  const page = async (u, o = {}) => {
    const c = await b.newContext({ viewport: { width: o.w || 1366, height: o.h || 768 } }); await c.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
    await c.addInitScript(s => { if (sessionStorage.t) return; sessionStorage.t = 1; sessionStorage.awsajSeen = 1; for (const k in s) localStorage.setItem(k, s[k]); }, o.ls || {});
    const p = await c.newPage(); p.err = []; p.on('pageerror', e => p.err.push(e.message)); await p.goto(B + u); if (!o.no) await p.waitForSelector('.ss input', { state: 'attached', timeout: 20000 }); return p; };
  const type = async (p, q) => { await p.click('.ss-b'); await p.fill('.ss input', q); await p.waitForSelector('.ss-p .ss-r', { timeout: 15000 }); await p.waitForTimeout(150); };
  const inside = p => p.evaluate(() => { const r = document.querySelector('.ss-p').getBoundingClientRect(), i = document.querySelector('.ss-b').getBoundingClientRect(); return r.left >= 0 && r.right <= innerWidth + 1 && r.bottom <= innerHeight + 1 && i.left >= 0 && i.right <= innerWidth + 1 && r.width > 280; });
  const jobs = [];
  // every page has the box, on one row at laptop and board sizes, and the list stays on the screen
  const P = [['Home', 'index.html', {}], ['grade page', 'index.html', { awsaj_route: '{"g":"G3"}' }], ['Assessments', 'index.html', { awsaj_route: '{"p":"assess"}' }], ['My Teaching', 'index.html', { awsaj_route: '{"p":"track"}' }], ['Extra files', 'index.html', { awsaj_route: '{"p":"extra"}' }],
    ['Home, Intervention', 'index.html', { awsaj_pathway: 'intervention' }], ['strand page', 'lessons/intervention/geometry/', {}], ['Intervention pathway', 'lessons/intervention/', {}], ['Number Fluency', 'number-fluency.html', {}], ['Guides', 'guides.html', {}]];
  P.forEach(([n, u, ls]) => jobs.push(async () => {
    const p = await page(u, { ls }); await p.waitForTimeout(600);
    for (const w of [1920, 1366, 1280]) { await p.setViewportSize({ width: w, height: 768 }); await p.waitForTimeout(80); const h = await p.evaluate(() => document.querySelector('#maTop,#nfTop,#gTop').getBoundingClientRect().height); t(n + ' ' + w + ': the bar is one row', h < 80, h); }
    await type(p, 'perimeter');
    for (const w of [1920, 1280, 1024, 390]) { await p.setViewportSize({ width: w, height: 768 }); await p.waitForTimeout(120); t(n + ' ' + w + ': the list is on the screen', await inside(p)); }
    await p.setViewportSize({ width: 1366, height: 768 });
    const r = await p.evaluate(() => { const a = document.querySelector('.ss-p .ss-a a.k'); return [a.pathname, a.hash, a.nextElementSibling.hash]; });
    t(n + ': Slides and Print go to the lesson', /^\/lessons\/[^/]+\/$/.test(r[0]) && r[1] === '#slides' && r[2] === '#print', r);
    await p.keyboard.press('ArrowDown'); t(n + ': the arrow goes into the list', await p.evaluate(() => !!document.activeElement.closest('.ss-p'))); await p.keyboard.press('ArrowUp');
    await p.keyboard.press('Escape'); t(n + ': Escape closes', await p.isHidden('.ss-p')); await p.evaluate(() => document.activeElement.blur()); await p.keyboard.press('/'); t(n + ': / goes to the box', await p.evaluate(() => document.activeElement.matches('.ss input')));
    t(n + ': no script errors', !p.err.length, p.err); await p.context().close(); }));
  // larger text
  jobs.push(async () => { const p = await page('index.html', { ls: { awsaj_textzoom: '1.3' } }); await type(p, 'fractions'); t('text at 130%: the list is on the screen', await inside(p)); await p.context().close(); });
  // each kind of result opens
  jobs.push(async () => { const p = await page('index.html'); await type(p, 'perimeter'); await p.keyboard.press('Enter'); await p.waitForURL(/\/lessons\/[^/]+\/.*#/, { timeout: 15000 }); t('Enter opens the first lesson', true); await p.waitForTimeout(2500); t('the lesson opens without script errors', !p.err.length, p.err); await p.context().close(); });
  jobs.push(async () => { const p = await page('index.html'); await type(p, 'perimeter'); await p.click('.ss-p .ss-a a:nth-child(2)'); const f = await p.waitForSelector('.prp iframe', { timeout: 15000 }).catch(() => null); t('Print opens the print menu over the page', !!f && /index\.html/.test(p.url()), p.url()); await p.context().close(); });
  jobs.push(async () => { const p = await page('index.html'); await type(p, '3.MD.D.8'); await p.click('.ss-p [data-ss-std]'); await p.waitForTimeout(4000); t('a standard opens the Standards page', await p.evaluate(() => /3\.MD\.D\.8/.test(document.body.innerText)) && !p.err.length, p.err); await p.context().close(); });
  jobs.push(async () => { const p = await page('index.html'); await type(p, 'g3 multiply'); const u = await p.evaluate(() => (document.querySelector('.ss-p a[href*="skill="]') || {}).href || ''); t('a fluency skill is in the list', !!u); if (u) { await p.goto(u); const on = p.locator('.row.on'); await on.first().waitFor({ timeout: 15000 }).catch(() => null); await p.waitForTimeout(600);   // the panel is in a shadow root
    const bx = (await on.count()) === 1 && await on.boundingBox(); t('the fluency skill opens picked, alone, on the screen', !!bx && bx.y > 0 && bx.y + bx.height <= 768, bx); t('fluency link: no script errors', !p.err.length, p.err); } await p.context().close(); });
  // the tools: names as in the player, and a link opens the tool
  jobs.push(async () => { const p = await page('lessons/' + D.L[0][0] + '/?layout=aplus&bar=simple#slides', { no: 1 }); await p.waitForFunction(() => window.AwsajPlayer && window.AwsajPlayer.TOOLS && window.AwsajAplus && window.AwsajAplus.toolName, null, { timeout: 20000 });
    const f = path.join(ROOT, 'lessons/_kit/search_tools.json'), now = JSON.parse(fs.readFileSync(f, 'utf8'));
    const got = await p.evaluate(() => { const o = {}; Object.keys(window.AwsajPlayer.TOOLS).forEach(k => { o[k] = window.AwsajAplus.toolName(k); }); return o; });
    if (WRITE) { now.tools = got; fs.writeFileSync(f, JSON.stringify(now, null, 1) + '\n'); console.log('wrote ' + f); }
    const diff = Object.keys(Object.assign({}, got, now.tools)).filter(k => got[k] !== now.tools[k]); t('search_tools.json has the player\'s tools', !diff.length, diff.map(k => [k, now.tools[k], got[k]])); await p.context().close(); });
  D.T.filter((x, i) => i % 12 === 0).forEach(x => jobs.push(async () => { const g = Object.keys(x[3])[0]; if (!g) return; const v = x[3][g];
    const p = await page('lessons/' + D.L[v[0]][0] + '/?layout=aplus&bar=simple#slide=' + v[1] + '&slides&tool=' + x[0], { no: 1 }); const on = await p.waitForFunction(k => window.AwsajAplus && window.AwsajAplus.W && Object.values(window.AwsajAplus.W).some(w => w.k === k && w.el.isConnected), x[0], { timeout: 25000 }).catch(() => null);
    t('tool ' + x[1] + ' opens in ' + D.L[v[0]][0], !!on && !p.err.length, p.err); await p.context().close(); }));
  const run = async () => { while (jobs.length) { const j = jobs.shift(), no = j.toString().slice(12, 110); try { await j(); } catch (e) { t('ran to the end: ' + String(e.message).split('\n')[0], false, no); } } };
  await Promise.all([run(), run(), run(), run()]); await b.close();
}
(async () => { finds(); if (!ONLY) { if (!PORT) { console.log('give the port of a local server (or --find)'); process.exit(2); } await pages(); }
  console.log(ok + ' passed, ' + bad.length + ' failed'); process.exit(bad.length ? 1 : 0); })();
