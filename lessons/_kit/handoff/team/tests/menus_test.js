// Menus, option A "One tidy sheet" (lessons/_kit/handoff/fable/mockups/menus/a.html), on the site (root index.html):
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/menus_test.js PORT [--no-shots]
// At 1366x768 and 1920x1080:
//  - top bar: readable (no text under 14 px, no caps pills), My Teaching first after the logo, 7 grade chips >= 44 px, one
//    "Whole school" menu with the 5 pages, A- / A+ >= 44 px
//  - home, Grade level pathway: 7 big grade tiles; a lesson is 2 taps away (tile -> Open, the Open button on screen)
//  - home, Intervention pathway: the switch ("Grade level pathway" | "Intervention pathway"), the pre-test banner, the 7 final
//    strands (names and slugs), a strand's ladder (rungs PK -> G5, core steps then optional, built from the prerequisite chains), each lesson link a real
//    lesson folder; the pathway and the strand are remembered after a reload
//  - the static pages /lessons/intervention/ (7 strands) and /lessons/intervention/<slug>/ (one ladder)
//  - My Teaching with a mocked signed-in account (Tim, lead, Grade 5, admin): Opens on my week, Sign out, Whole-school view
//    and the Feedback inbox only inside "My settings"; ONE link to lessons/feedback.html on the site and only there;
//    catch-up chips >= 44 px; "Open lesson" buttons
//  - every page: no console errors, nothing past the right edge of the screen, no sideways scroll
//  - Streams Phase 5: the unit view's "Intervention stream for this unit" panel and intervention_units.json; the group
//    planner (1 to 4 groups, only level / stream / taught by, no text field, the copy lines); the Group view (Lesson menu,
//    lesson list, one printed page, every lesson has one); the PD page (a guide per topic, one-page lesson flow); Essential
//    pacing labels on the pacing guide (no "Intervention", no "TA")
// Screenshots -> lessons/_kit/handoff/team/qa/menus_a/ (site, plus the A+ player's Settings sheet and Lesson menu) and
// lessons/_kit/handoff/team/qa/streams_p5/ (Phase 5).
'use strict';
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path'), fs = require('fs');
const argv = process.argv.slice(2);
const PORT = +(argv.find(a => /^\d+$/.test(a)) || 8841);
const BASE = `http://127.0.0.1:${PORT}/`;
const ROOT = path.resolve(__dirname, '../../../../..');
const SHOTS = argv.includes('--no-shots') ? null : path.resolve(__dirname, '../qa/menus_a');
if (SHOTS) fs.mkdirSync(SHOTS, { recursive: true });
let passes = 0, fails = 0; const failList = [];
const ok = (c, m) => { if (c) passes++; else { fails++; failList.push(m); console.log('  FAIL', m); } };
const ME = { id: 't1', name: 'Tim', grade: 'G5', role: 'lead', isAdmin: true };
const STRANDS = [['counting-place-value', 'Counting and Place Value'], ['addition-subtraction', 'Addition and Subtraction'], ['multiplication-division-operations', 'Multiplication, Division, Operations'],
  ['fractions-decimals-percentages', 'Fractions, Decimals and Percentages'], ['measurement', 'Measurement'], ['geometry', 'Geometry'], ['statistics-data', 'Statistics and Data']];

async function open(b, W, H, o = {}) {
  const ctx = await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1, colorScheme: o.theme || 'light' });
  await ctx.addInitScript(([me, signed, clear]) => {
    try { if (clear && !sessionStorage.getItem('menusInit')) { localStorage.clear(); sessionStorage.setItem('menusInit', '1'); }
      if (signed) localStorage.setItem('awsaj_trk', JSON.stringify({ token: 'tok', teacher: me })); } catch (e) { }
  }, [ME, !!o.signed, true]);
  const p = await ctx.newPage();
  p.errs = [];
  p.on('console', m => { if (m.type() === 'error') p.errs.push(m.text()); });
  p.on('pageerror', e => p.errs.push(String(e)));
  // nothing leaves the test (registered first: the later routes win) ... 
  await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  // ... except the tracker (Cloudflare worker): a mock account
  await p.route(/workers\.dev/, r => {
    const u = new URL(r.request().url()), cors = { 'access-control-allow-origin': '*', 'access-control-allow-headers': 'content-type,authorization' };
    if (r.request().method() === 'OPTIONS') return r.fulfill({ status: 204, headers: cors });
    const J = x => r.fulfill({ status: 200, headers: cors, contentType: 'application/json', body: JSON.stringify(x) });
    if (u.pathname === '/api/marks') return J({ marks: [] });
    if (u.pathname === '/api/admin/summary') return J({ totals: { marks: 0, teachers: 0, lessons: 0, weeks: 0 }, parts: {}, byTeacher: [], byWeek: [], byGrade: [], recent: [] });
    if (u.pathname.startsWith('/api/feedback')) return J({ items: [] });
    return J({});
  });
  return { ctx, p };
}
async function home(p) { await p.goto(BASE + 'index.html'); await p.waitForSelector('#maTop', { timeout: 15000 }); await p.waitForTimeout(400); }
async function shot(p, name) { if (!SHOTS) return; await p.waitForTimeout(200); await p.screenshot({ path: path.join(SHOTS, name + '.jpg'), type: 'jpeg', quality: 72 }); }
// nothing past the right edge, no sideways scroll, no console errors
async function inv(p, label) {
  const r = await p.evaluate(() => {
    const out = [], d = document.documentElement.scrollWidth - innerWidth;
    if (d > 1 || scrollX) out.push('sideways scroll ' + d);
    const over = [...document.querySelectorAll('#maTop *, #maLessons *, #maUnits *, #maMySettings *, #root *')].filter(e => {
      const r = e.getBoundingClientRect(); if (!r.width || !r.height) return false;
      for (let x = e.parentElement; x && x !== document.body; x = x.parentElement) { const o = getComputedStyle(x).overflowX; if (o === 'auto' || o === 'scroll' || o === 'hidden') { const b = x.getBoundingClientRect(); if (b.right <= innerWidth + 1) return false; } }
      return r.right > innerWidth + 1;
    }).slice(0, 4).map(e => (e.id || e.getAttribute('data-nav') || e.tagName + '.' + (e.textContent || '').trim().slice(0, 20)));
    if (over.length) out.push('past the right edge: ' + over.join(' | '));
    return out;
  });
  r.forEach(x => ok(false, `${label}: ${x}`));
  ok(!p.errs.length, `${label}: console errors ${p.errs.join(' | ').slice(0, 300)}`); p.errs.length = 0;
}
const rect = (p, sel) => p.evaluate(s => { const e = document.querySelector(s); if (!e) return null; const r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height, b: r.bottom, r: r.right }; }, sel);

async function site(b, W, H) {
  const L = `${W}x${H}`;
  // ---- home: top bar and the Grade level pathway
  let { ctx, p } = await open(b, W, H);
  await home(p);
  const top = await p.evaluate(() => {
    const t = document.querySelector('#maTop'), kids = [...t.querySelectorAll('button, a')];
    const small = [...t.querySelectorAll('*')].filter(e => [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) && parseFloat(getComputedStyle(e).fontSize) * (parseFloat(getComputedStyle(document.documentElement).zoom) || 1) < 13).map(e => e.textContent.trim().slice(0, 12));
    const caps = [...t.querySelectorAll('button')].filter(e => getComputedStyle(e).textTransform === 'uppercase' || /^[A-Z !]{6,}$/.test(e.textContent.trim())).map(e => e.textContent.trim());
    const tiny = kids.filter(e => { const r = e.getBoundingClientRect(); return r.width && (r.height < 44 - 0.5 || r.width < 44 - 0.5); }).map(e => e.textContent.trim().slice(0, 12));
    const order = kids.map(e => e.getAttribute('data-nav') || e.getAttribute('data-grade') || e.textContent.trim().slice(0, 6));
    return { small, caps, tiny, order, grades: t.querySelectorAll('[data-grade]').length, aa: [...t.querySelectorAll('button')].filter(e => /^A[−+]$/.test(e.textContent.trim())).map(e => { const r = e.getBoundingClientRect(); return [r.width, r.height]; }) };
  });
  ok(!top.small.length, `${L}: top bar text >= 13 px on screen (the site is zoomed 90%) (${top.small.join(', ')})`);
  ok(!top.caps.length, `${L}: no capital-letter pills in the top bar (${top.caps.join(', ')})`);
  ok(!top.tiny.length, `${L}: top bar targets >= 44 px (${top.tiny.join(', ')})`);
  ok(top.order[0] === 'home' && top.order[1] === 'track', `${L}: My Teaching comes first after the logo (${top.order.slice(0, 3).join(', ')})`);
  ok(top.grades === 7, `${L}: 7 grade chips in the top bar (${top.grades})`);
  ok(top.aa.length === 2 && top.aa.every(([w, h]) => w >= 44 && h >= 44), `${L}: A- / A+ >= 44 px ${JSON.stringify(top.aa)}`);
  await p.click('[data-nav=school]');
  ok(await p.evaluate(() => document.querySelectorAll('[role=menu] [data-page]').length === 5), `${L}: Whole school menu has the 5 pages`);
  await shot(p, `site-school-menu-${W}`);
  await p.keyboard.press('Escape');
  ok(await p.evaluate(() => !document.querySelector('[data-pathway=grade][aria-pressed=true]') === false), `${L}: Grade level pathway is the default`);
  const tiles = await p.evaluate(() => [...document.querySelectorAll('#maTiles [data-tile]')].map(e => { const r = e.getBoundingClientRect(); return { h: r.height, w: r.width, b: r.bottom }; }));
  ok(tiles.length === 7 && tiles.every(t => t.h >= 120 && t.w >= 140), `${L}: 7 big grade tiles ${JSON.stringify(tiles.map(t => [Math.round(t.w), Math.round(t.h)]))}`);
  ok(tiles.every(t => t.b <= H), `${L}: the grade tiles are on the first screen`);
  ok(await p.evaluate(() => !document.querySelector('a[href*="feedback.html"]')), `${L}: no Feedback inbox link on the home page`);
  await inv(p, `${L} home`);
  await shot(p, `site-home-${W}`);
  // 2 taps: the Grade 5 tile, then Open on a lesson (on screen, no scrolling)
  await p.click('#maTiles [data-tile=G5]'); await p.waitForSelector('#maUnits'); await p.waitForTimeout(300);
  const open1 = await p.evaluate(() => { const a = document.querySelector('#maLessonList a[data-open-lesson]'); if (!a) return null; const r = a.getBoundingClientRect(); return { href: a.getAttribute('href'), b: r.bottom, h: r.height, w: r.width }; });
  ok(!!open1 && open1.b <= innerHeightOf(H) && open1.h >= 44, `${L}: tap 2 is an Open button on screen ${JSON.stringify(open1)}`);
  if (open1) ok(fs.existsSync(path.join(ROOT, open1.href.split('#')[0], 'index.html')), `${L}: Open goes to a real lesson (${open1.href})`);
  const panes = await p.evaluate(() => { const u = document.querySelector('#maUnits > div:first-child').getBoundingClientRect(), l = document.querySelector('#maLessonList').getBoundingClientRect(); return { side: u.right <= l.left + 1 && Math.abs(u.top - l.top) < 40, units: document.querySelectorAll('#maUnits [data-unit]').length }; });
  ok(panes.side && panes.units >= 3, `${L}: units and lessons side by side ${JSON.stringify(panes)}`);
  await inv(p, `${L} grade 5`);
  await shot(p, `site-grade5-lessons-${W}`);
  // another unit: its lessons follow; remembered
  const u2 = await p.evaluate(() => [...document.querySelectorAll('#maUnits [data-unit]')].find(e => e.getAttribute('aria-pressed') !== 'true').dataset.unit);
  await p.click(`#maUnits [data-unit="${u2}"]`); await p.waitForTimeout(250);
  ok(await p.evaluate(u => document.querySelector(`#maUnits [data-unit="${u}"]`).getAttribute('aria-pressed') === 'true' && document.querySelectorAll('#maLessonList [data-lesson-row]').length > 0, u2), `${L}: another unit shows its lessons`);
  await inv(p, `${L} grade 5 unit 2`);
  // the grade chips in the top bar open a grade on its Lessons too
  await p.click('#maTop [data-grade=G2]'); await p.waitForSelector('#maUnits'); await p.waitForTimeout(250);
  ok(await p.evaluate(() => !!document.querySelector('#maLessonList a[data-open-lesson]')), `${L}: the G2 chip opens Grade 2 on its lessons`);
  await inv(p, `${L} grade 2`);
  // ---- the Intervention pathway
  await p.click('[data-nav=home]'); await p.waitForTimeout(300);
  const labels = await p.evaluate(() => [...document.querySelectorAll('[data-pathway]')].map(b => b.textContent));
  ok(/^Grade level pathway/.test(labels[0]) && /^Intervention pathway/.test(labels[1]), `${L}: "Grade level pathway" | "Intervention pathway" ${JSON.stringify(labels)}`);
  await p.click('[data-pathway=intervention]'); await p.waitForSelector('#maStrands [data-strand]');
  ok(await p.evaluate(() => /Give the strand test at the start of each unit\. The result tells you where to start each student\./.test((document.querySelector('#maBanner') || {}).textContent || '') && !/to be confirmed/i.test(document.body.innerText)), `${L}: the strand test banner, no "to be confirmed"`);
  const names = await p.evaluate(() => [...document.querySelectorAll('#maStrands [data-strand]')].map(b => b.dataset.strand + '=' + b.querySelector('b').textContent));
  ok(names.join('|') === STRANDS.map(([id, n]) => id + '=' + n).join('|'), `${L}: the 7 strands, names and slugs ${JSON.stringify(names)}`);
  await inv(p, `${L} intervention`);
  await shot(p, `site-intervention-${W}`);
  await p.click('#maStrands [data-strand=fractions-decimals-percentages]'); await p.waitForSelector('#maStrand');
  const sv = await p.evaluate(() => {
    const rungs = [...document.querySelectorAll('#maStrand [data-rung]')].map(r => ({ g: r.dataset.rung, steps: [...r.querySelectorAll('[data-step]')].map(li => [+li.dataset.step, li.dataset.kind]) }));
    const links = [...document.querySelectorAll('#maStrand a[data-lesson]')].map(a => a.getAttribute('href'));
    return { rungs, links: links.slice(0, 400), draft: !!document.querySelector('#maDraft'), page: (document.querySelector('#maStrand [data-act=strandpage]') || {}).getAttribute ? document.querySelector('#maStrand [data-act=strandpage]').getAttribute('href') : null };
  });
  const GO = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'];
  ok(sv.rungs.length >= 4 && sv.rungs.every((r, i) => !i || GO.indexOf(r.g) > GO.indexOf(sv.rungs[i - 1].g)), `${L}: rungs by grade, low to high (${sv.rungs.map(r => r.g).join(' ')})`);
  // steps are in prerequisite order on purpose (a step follows the steps it requires; critical first is NOT required): pathways.json is checked below
  ok(sv.rungs.every(r => r.steps.every(([n], i) => !i || n > r.steps[i - 1][0])), `${L}: each rung: steps in order (the Critical path view shows a subset of 1..n)`);
  ok(!sv.draft && sv.page === 'lessons/intervention/fractions-decimals-percentages/', `${L}: built from the chains (no draft note) and the ladder's own page (${sv.page})`);
  const missing = sv.links.filter(h => !fs.existsSync(path.join(ROOT, h.split('#')[0], 'index.html')));
  ok(sv.links.length > 10 && !missing.length, `${L}: every strand lesson link is a real lesson (${sv.links.length}, missing ${missing.slice(0, 3).join(', ')})`);
  // the data: 7 final strands, rungs PK..G5, real lessons of the rung's grade, core first
  const pw = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/intervention/pathways.json'), 'utf8'));
  const ix = {}; JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/index.json'), 'utf8')).lessons.forEach(l => { ix[l.id] = l; });
  ok(pw.draft === false && !pw.draft_note && pw.strands.map(s => s.id + '=' + s.name).join('|') === STRANDS.map(([id, n]) => id + '=' + n).join('|'), `${L}: pathways.json: built from the chains, the 7 final strands`);
  const bad = [];
  pw.strands.forEach(s => s.rungs.forEach((r, ri) => {
    if (ri && GO.indexOf(r.grade) <= GO.indexOf(s.rungs[ri - 1].grade)) bad.push(s.id + ' rung order ' + r.grade);
    const at = {}; r.steps.forEach((st, i) => { at[st.step] = i; });
    r.steps.forEach((st, i) => {
      if (st.level !== i + 1) bad.push(s.id + ' level ' + st.level);
      // prerequisite order (build_pathways.py, on purpose): every step it requires on this rung comes before it
      (st.requires || []).forEach(q => { if (q in at && at[q] > i) bad.push(s.id + ' ' + st.step + ' before its prerequisite ' + q); });
      st.lessons.forEach(id => { if (!ix[id]) { if (st.built !== false) bad.push('no lesson ' + id); } else if (ix[id].grade !== r.grade) bad.push('other grade ' + id); });
    });
  }));
  ok(!bad.length, `${L}: pathways.json rungs in order, steps in prerequisite order, real lessons of their grade (${bad.slice(0, 4).join(', ')})`);
  ok(await p.evaluate(() => { const t = document.querySelector('#maLessons').innerText; return !/\u2014/.test(t) && !/\bTA\b|teaching assistant/i.test(t); }), `${L}: wording in the lesson navigation: no em dashes, no "TA"`);
  await inv(p, `${L} strand`);
  await shot(p, `site-strand-fractions-${W}`);
  // remembered on this device
  await p.reload(); await p.waitForSelector('#maTop'); await p.waitForTimeout(600);
  ok(await p.evaluate(() => !!document.querySelector('[data-pathway=intervention][aria-pressed=true]') && !!document.querySelector('#maStrand[data-strand-view=fractions-decimals-percentages]')), `${L}: pathway and strand remembered after a reload`);
  await p.click('[data-pathway=grade]'); await p.waitForTimeout(200);
  await p.reload(); await p.waitForSelector('#maTop'); await p.waitForTimeout(500);
  ok(await p.evaluate(() => !!document.querySelector('[data-pathway=grade][aria-pressed=true]') && !!document.querySelector('#maTiles')), `${L}: back to the Grade level pathway, remembered`);
  await inv(p, `${L} reload`);
  // ---- the static pages
  await p.goto(BASE + 'lessons/intervention/'); await p.waitForSelector('.pw-tile', { timeout: 10000 });
  ok(await p.evaluate(n => document.querySelectorAll('.pw-tile').length === 7 && [...document.querySelectorAll('.pw-tile b')].map(b => b.textContent).join('|') === n && /Give the strand test/.test(document.body.innerText), STRANDS.map(x => x[1]).join('|')), `${L}: /lessons/intervention/ lists the 7 strands with the banner`);
  await inv(p, `${L} intervention page`);
  await shot(p, `page-intervention-${W}`);
  await p.click('.pw-tile[data-strand=measurement]'); await p.waitForSelector('.pw-rung', { timeout: 10000 });
  const lad = await p.evaluate(() => ({ url: location.pathname, rungs: [...document.querySelectorAll('.pw-rung')].map(r => r.dataset.grade), links: [...document.querySelectorAll('.pw-ls a')].map(a => new URL(a.href).pathname.replace(/group\.html$/, '')), rows: [...document.querySelectorAll('.pw-lr')].map(r => [...r.querySelectorAll('a')].map(a => a.textContent).join('|')) }));
  ok(/\/lessons\/intervention\/measurement\/$/.test(lad.url) && lad.rungs[0] === 'PK' && lad.rungs[lad.rungs.length - 1] === 'G5' && lad.links.length > 10, `${L}: /lessons/intervention/measurement/ is the ladder ${JSON.stringify(lad.rungs)}`);
  ok(lad.rows.length > 10 && lad.rows.every(x => /^(Sheet\|)?Slides\|Print\|Group$/.test(x)), `${L}: every ladder lesson has the grade level buttons: Sheet, Slides, Print, Group (${lad.rows[0]})`);
  const miss2 = lad.links.filter(h => !fs.existsSync(path.join(ROOT, decodeURIComponent(h), 'index.html')));
  ok(!miss2.length, `${L}: ladder page links are real lessons (${miss2.slice(0, 2).join(', ')})`);
  // strand tests (Phase 3): "When to give the assessments", Form A / B and keys, each a real file; a test row on every rung
  await p.waitForSelector('#pw-when', { timeout: 10000 });
  const stl = await p.evaluate(() => ({ t: [...document.querySelectorAll('#pw-stest a.pw-btn, #pw-when a.pw-btn')].map(a => a.textContent + '=' + new URL(a.href).pathname), rungs: document.querySelectorAll('.pw-rung [data-rung-tests]').length }));
  ok(stl.t.length === 4 && stl.t.every(x => /^Form [AB]( key)?=\/lessons\/tests\/strand-measurement\/[AB](-key)?\.pdf$/.test(x) && fs.existsSync(path.join(ROOT, x.split('=')[1]))) && stl.rungs === 7, `${L}: ladder page strand test links and rung test rows ${JSON.stringify(stl)}`);
  await inv(p, `${L} ladder page`);
  await shot(p, `page-ladder-measurement-${W}`);
  await ctx.close();

  // ---- My Teaching, signed in (mock: Tim, lead, Grade 5, admin)
  ({ ctx, p } = await open(b, W, H, { signed: true }));
  await home(p);
  await p.click('[data-nav=track]'); await p.waitForSelector('[data-nav=mysettings]'); await p.waitForTimeout(600);
  const mt = await p.evaluate(() => {
    const txt = document.body.innerText;
    return { signout: !!document.querySelector('[data-act=signout]') || /SIGN OUT/.test(txt), school: /WHOLE-SCHOOL VIEW|Whole-school view/.test(txt), landing: /OPENS ON MY WEEK|Open on my week/.test(txt),
      fb: document.querySelectorAll('a[href*="feedback.html"]').length, settings: document.querySelectorAll('[data-nav=mysettings]').length,
      chips: [...document.querySelectorAll('[data-catchup]')].map(e => e.getBoundingClientRect().height), chipFont: [...document.querySelectorAll('[data-catchup]')].map(e => parseFloat(getComputedStyle(e).fontSize)),
      opens: [...document.querySelectorAll('a[data-open-lesson]')].map(e => { const r = e.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)]; }) };
  });
  ok(mt.settings === 1 && !mt.signout && !mt.school && !mt.landing && mt.fb === 0, `${L}: My Teaching: rare actions are inside My settings ${JSON.stringify(mt)}`);
  ok(mt.chips.length > 0 && mt.chips.every(h => h >= 44) && mt.chipFont.every(f => f * 0.9 >= 13), `${L}: catch-up chips >= 44 px ${JSON.stringify(mt.chips)}`);
  ok(mt.opens.length > 0 && mt.opens.every(([w, h]) => h >= 44 && w >= 100), `${L}: "Open lesson" buttons ${JSON.stringify(mt.opens)}`);
  await inv(p, `${L} my teaching`);
  await shot(p, `site-myteaching-${W}`);
  await p.click('[data-nav=mysettings]'); await p.waitForSelector('#maMySettings');
  const ms = await p.evaluate(() => {
    const s = document.querySelector('#maMySettings'), t = s.innerText;
    return { groups: ['Start page', 'Whole school', 'Account'].filter(g => t.includes(g)).length, landing: !!s.querySelector('[data-set=landing][role=switch]'), school: !!s.querySelector('[data-act=school]'),
      inbox: (s.querySelector('[data-act=inbox]') || {}).getAttribute ? s.querySelector('[data-act=inbox]').getAttribute('href') : null, signout: !!s.querySelector('[data-act=signout]'),
      fbAll: document.querySelectorAll('a[href*="feedback.html"]').length, lead: /lead/.test(t),
      small: [...s.querySelectorAll('button, a')].filter(e => { const r = e.getBoundingClientRect(); return r.height < 44 - 0.5; }).length };
  });
  ok(ms.groups === 3 && ms.landing && ms.school && ms.signout && ms.lead, `${L}: My settings: Start page, Whole school (lead), Account ${JSON.stringify(ms)}`);
  ok(ms.inbox === 'lessons/feedback.html' && ms.fbAll === 1, `${L}: ONE Feedback inbox link, in My settings (${ms.inbox}, ${ms.fbAll})`);
  ok(!ms.small, `${L}: My settings targets >= 44 px`);
  await inv(p, `${L} my settings`);
  await shot(p, `site-mysettings-${W}`);
  // the landing switch is remembered; the whole-school view opens and goes back
  const was = await p.evaluate(() => document.querySelector('[data-set=landing]').getAttribute('aria-checked'));
  await p.click('[data-set=landing]'); await p.waitForTimeout(150);
  ok(await p.evaluate(w => document.querySelector('[data-set=landing]').getAttribute('aria-checked') !== w, was), `${L}: Open on my week switches`);
  await p.click('[data-set=landing]'); await p.waitForTimeout(150);
  await p.click('[data-act=school]'); await p.waitForTimeout(600);
  ok(await p.evaluate(() => !document.querySelector('#maMySettings') && !!document.querySelector('[data-act=myweek]')), `${L}: Whole-school view opens (My week goes back)`);
  await p.click('[data-act=myweek]'); await p.waitForTimeout(300);
  await inv(p, `${L} whole school`);
  // sign out from My settings: signed out, the sign-in page
  await p.click('[data-nav=mysettings]'); await p.click('[data-act=signout]'); await p.waitForTimeout(300);
  ok(await p.evaluate(() => { try { return !localStorage.getItem('awsaj_trk') && /SIGN IN/i.test(document.body.innerText); } catch (e) { return false; } }), `${L}: Sign out works`);
  await inv(p, `${L} signed out`);
  await ctx.close();
}
const innerHeightOf = H => H;

// ---- Streams Phase 5: unit panel, group planner, Group view, PD page, Essential pacing labels
const SHOTS5 = argv.includes('--no-shots') ? null : path.resolve(__dirname, '../qa/streams_p5');
if (SHOTS5) fs.mkdirSync(SHOTS5, { recursive: true });
async function shot5(p, name, sel) { if (!SHOTS5) return; await p.waitForTimeout(200); const o = { path: path.join(SHOTS5, name + '.jpg'), type: 'jpeg', quality: 70 }; if (sel) await p.locator(sel).first().screenshot(o); else await p.screenshot(o); }
async function streams(b, W, H) {
  const L = `p5 ${W}x${H}`;
  let { ctx, p } = await open(b, W, H);
  await home(p);
  await p.click('#maTop [data-grade=G5]'); await p.waitForSelector('#maUnits'); await p.waitForTimeout(300);
  // the unit panel
  await p.waitForSelector('#maIvPanel [data-iv-unit]', { timeout: 10000 });
  const iu = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/intervention/intervention_units.json'), 'utf8'));
  const pv = await p.evaluate(() => { const e = document.querySelector('#maIvPanel'); return { h: (e.querySelector('h3') || {}).textContent, units: e.dataset.units.split(' '),
    strand: !!e.querySelector('[data-strand-link]'), tests: [...e.querySelector('[data-iv-unit]').querySelectorAll('[data-test]')].map(x => x.dataset.test + ':' + x.textContent),
    rungs: [...e.querySelectorAll('[data-iv-unit] [data-iv-rung]')].map(x => x.dataset.ivRung) }; });
  ok(/Intervention stream for this unit/.test(pv.h) && pv.units.length >= 1 && pv.units.every(u => iu.units[u] && iu.units[u].grade === 'G5'), `${L}: unit panel for G5 Sheet units ${pv.units.join(',')}`);
  ok(pv.strand && pv.tests.filter(t => /^Paper/.test(t)).length === 2 && pv.tests.filter(t => /^Key/.test(t)).length === 2 && pv.tests.filter(t => /^Form:.*from the school Drive/.test(t)).length === 2, `${L}: strand link, pre/post paper + key, Form from the school Drive ${JSON.stringify(pv.tests)}`);
  ok(pv.rungs.length > 0 && pv.rungs.every(g => ['PK', 'K', 'G1', 'G2', 'G3', 'G4'].includes(g)), `${L}: only lower grade rungs (${pv.rungs.length})`);
  // intervention units: same length, core first, 2 days a step
  const badU = [];
  Object.entries(iu.units).forEach(([id, u]) => u.rungs.forEach(r => {
    if (r.days > u.days) badU.push(id + ' ' + r.grade + ' longer than the unit');
    if (r.steps.some(st => st.days !== 2)) badU.push(id + ' ' + r.grade + ' not 2 days a step');
    r.steps.forEach((st, i) => { if (i && st.kind === 'core' && r.steps[i - 1].kind === 'optional') badU.push(id + ' ' + r.grade + ' core after optional'); });
    if (r.steps.some(x => x.kind === 'optional') && r.next_unit.some(x => x.kind === 'core')) badU.push(id + ' ' + r.grade + ' optional taught before core');
  }));
  ok(Object.keys(iu.units).length >= 90 && !badU.length, `${L}: intervention_units.json: same length, core first, 2 days a step (${badU.slice(0, 3).join('; ')})`);
  await p.click('#maIvPanel [data-iv-rung] summary'); await shot5(p, `unit-panel-${W}`, '#maIvPanel');
  await inv(p, `${L} unit panel`);
  // the group planner: levels, stream and taught by only; 1 to 4 groups; no name field
  await p.click('#maPlanner summary'); await p.waitForTimeout(150);
  const plan = async n => { await p.click(`[data-ngroups="${n}"]`); await p.waitForTimeout(80); return p.evaluate(() => ({ lines: document.querySelector('#maPlanLines').textContent.split('\n'), flow: document.querySelector('#maPlanFlow').textContent,
    inputs: document.querySelectorAll('#maPlanner input, #maPlanner textarea, #maPlanner [contenteditable]').length, sel: [...document.querySelectorAll('#maPlanner select')].map(x => x.dataset.f) })); };
  for (const n of [1, 2, 3, 4]) {
    const r = await plan(n);
    ok(r.lines.length === n && r.inputs === 0 && r.sel.length === 3 * n && r.sel.every(f => ['stream', 'level', 'by'].includes(f)), `${L}: planner ${n} group(s): ${n} lines, only stream/level/taught-by selects, no text field (${r.inputs})`);
    ok(new RegExp(n === 1 ? '36 min whole class' : `${n} rotations`).test(r.flow), `${L}: planner ${n}: flow "${r.flow}"`);
  }
  await plan(3);
  await p.selectOption('[data-group="1"] [data-f=level]', 'G2'); await p.selectOption('[data-group="2"] [data-f=by]', 'ia');
  const lines = await p.evaluate(() => document.querySelector('#maPlanLines').textContent);
  ok(/^Grade level stream: G5, Teacher\nIntervention group A: G2, Instructional assistant\nIntervention group B: G5, Instructional assistant$/.test(lines), `${L}: planner lines ${JSON.stringify(lines)}`);
  ok(await p.evaluate(() => /three groups is one option/i.test(document.querySelector('#maPlanner').textContent)), `${L}: planner says three groups is one option`);
  await shot5(p, `planner-${W}`, '#maPlanner');
  await plan(1);
  // Group view: the lesson list's Group button, and every built lesson has one
  const gv = await p.evaluate(() => [...document.querySelectorAll('#maLessonList a[data-group-view]')].map(a => a.getAttribute('href')));
  ok(gv.length > 3 && gv.every(h => fs.existsSync(path.join(ROOT, h))), `${L}: lesson list Group buttons (${gv.length})`);
  await inv(p, `${L} planner`);
  // Essential pacing labels on the pacing guide
  await p.evaluate(() => { localStorage.setItem('awsaj_route', JSON.stringify({ g: 'G5' })); localStorage.setItem('awsaj_grade_sub_G5', JSON.stringify('weekly')); });
  await p.reload(); await p.waitForTimeout(2000);
  // (the "When to give the assessments" panels name both pathways on purpose: the curriculum lead, 28 Nov; the pacing labels must not)
  const pg = await p.evaluate(() => { const c = document.body.cloneNode(true); c.querySelectorAll('[data-assess-when]').forEach(x => x.remove()); document.body.appendChild(c); c.style.position = 'absolute'; const t = c.innerText; c.remove(); return t; });
  ok(await p.evaluate(() => document.querySelectorAll('[data-assess-when]').length > 0), `${L}: pacing guide: "When to give the assessments" under each unit`);
  ok(/ESSENTIAL/.test(pg) && /ESSENTIAL \d+ · PICK ONE/.test(pg) && !/intervention/i.test(pg) && !/\bTA\b/.test(pg), `${L}: pacing guide: Essential labels, no "Intervention", no "TA"`);
  await shot5(p, `pacing-essential-${W}`);
  await p.evaluate(() => { localStorage.setItem('awsaj_grade_sub_G5', JSON.stringify('overview')); localStorage.removeItem('awsaj_route'); });
  await ctx.close();
  // the Group view page, from the player's Lesson menu
  ({ ctx, p } = await open(b, W, H));
  await ctx.addInitScript(() => { try { localStorage.setItem('awsajPlayer:layout', 'aplus'); } catch (e) { } });
  await p.goto(BASE + 'lessons/g5-multiply-fractions-by-fractions/index.html#slide=3');
  await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready, null, { timeout: 15000 }); await p.waitForTimeout(600);
  await p.click('#apLesson'); await p.waitForTimeout(200);
  ok(await p.evaluate(() => !!document.querySelector('#apLessonMenu [data-cmd=group]')), `${L}: Lesson menu has "Group view"`);
  const [gp] = await Promise.all([ctx.waitForEvent('page'), p.click('#apLessonMenu [data-cmd=group]')]);
  await gp.waitForLoadState(); await gp.waitForTimeout(300);
  const g = await gp.evaluate(() => ({ url: location.pathname, h2: [...document.querySelectorAll('h2')].map(x => x.textContent), lv: (document.querySelector('.lv') || {}).textContent, t: document.body.innerText }));
  ok(/g5-multiply-fractions-by-fractions\/group\.html$/.test(g.url) && g.lv === 'Level G5' && ['Short script', 'The model', 'Key questions (do together)', 'Exit ticket'].every(x => g.h2.includes(x)) && /instructional assistant/.test(g.t) && /12-minute rotation/.test(g.t),
    `${L}: Group view: level, script, model, key questions, exit ticket ${JSON.stringify(g.h2)}`);
  ok(!/—/.test(g.t), `${L}: Group view has no em dash`);
  if (W === 1920) await shot5(gp, 'group-view-promethean-1920');
  await gp.emulateMedia({ media: 'print' });
  const pdf = await gp.pdf({ format: 'A4', preferCSSPageSize: true }); const pages = (pdf.toString('latin1').match(/\/Type\s*\/Page[^s]/g) || []).length;
  ok(pages === 1, `${L}: Group view prints on one page (${pages})`);
  if (W === 1366) { await gp.setViewportSize({ width: 794, height: 1123 }); await shot5(gp, 'group-view-print'); }
  const nGroup = fs.readdirSync(path.join(ROOT, 'lessons')).filter(d => fs.existsSync(path.join(ROOT, 'lessons', d, 'index.html')) && /^(pk|k|g\d)-/.test(d));
  const missing = nGroup.filter(d => !fs.existsSync(path.join(ROOT, 'lessons', d, 'group.html')));
  ok(nGroup.length > 500 && !missing.length, `${L}: every lesson has a group.html (${nGroup.length}, missing ${missing.slice(0, 3).join(', ')})`);
  await ctx.close();
  // the PD page
  ({ ctx, p } = await open(b, W, H));
  await home(p);
  await p.click('[data-nav=school]'); await p.waitForTimeout(150);
  ok(await p.evaluate(() => (document.querySelector('[role=menu] a[data-act=pd]') || {}).getAttribute && document.querySelector('[role=menu] a[data-act=pd]').getAttribute('href') === 'lessons/pd/'), `${L}: Whole school menu links the PD guides`);
  await p.goto(BASE + 'lessons/pd/'); await p.waitForSelector('.tiles');
  const pd = await p.evaluate(() => [...document.querySelectorAll('.tile')].map(a => a.dataset.guide + '|' + a.getAttribute('href')));
  const want = ['streams', 'pacings', 'lessons', 'assessments', 'record', 'promethean', 'lesson-flow'];
  ok(want.every(w => pd.some(x => x.startsWith(w + '|'))) && pd.every(x => fs.existsSync(path.join(ROOT, 'lessons/pd', x.split('|')[1]))), `${L}: PD page links a guide per topic and the lesson flow ${JSON.stringify(pd)}`);
  await shot5(p, `pd-${W}`);
  for (const w of want) {
    await p.goto(BASE + `lessons/pd/${w}.html`); await p.waitForTimeout(100);
    const t = await p.evaluate(() => document.body.innerText);
    ok(!/—/.test(t) && !/\bTA\b|teaching assistant|curriculum coordinator|reteach/i.test(t) && (w === 'lesson-flow' || /instructional assistants/.test(t)), `${L}: PD ${w}: wording`);
  }
  ok(/three groups is one option/i.test(fs.readFileSync(path.join(ROOT, 'lessons/pd/lessons.html'), 'utf8')) && /Essential pacing/.test(fs.readFileSync(path.join(ROOT, 'lessons/pd/pacings.html'), 'utf8')), `${L}: PD: "three groups is one option", "Essential pacing"`);
  ok(/Docs will replace|Google Docs/.test(fs.readFileSync(path.join(ROOT, 'lessons/pd/index.html'), 'utf8')), `${L}: PD source notes the Docs will replace the text`);
  await p.goto(BASE + 'lessons/pd/lesson-flow.html'); await p.emulateMedia({ media: 'print' });
  const fp = (await p.pdf({ format: 'A4', preferCSSPageSize: true })).toString('latin1').match(/\/Type\s*\/Page[^s]/g).length;
  ok(fp === 1, `${L}: lesson flow prints on one page (${fp})`);
  await ctx.close();
}
// the A+ player: the Settings sheet and the Lesson menu (light + dark), for the screenshots Tim sees
async function player(b, W, H, theme) {
  if (!SHOTS) return;
  const ctx = await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1, colorScheme: theme });
  await ctx.addInitScript(() => { try { localStorage.setItem('awsajPlayer:layout', 'aplus'); } catch (e) { } });
  const p = await ctx.newPage(); p.errs = [];
  p.on('pageerror', e => p.errs.push(String(e)));
  await p.route(/workers\.dev/, r => r.abort());
  await p.goto(BASE + 'lessons/g5-multiply-fractions-by-fractions/index.html#slide=3');
  await p.waitForFunction(() => window.AwsajAplus && window.AwsajAplus.ready, null, { timeout: 15000 }); await p.waitForTimeout(900);
  await shot(p, `player-bar-${W}-${theme}`);
  await p.click('#apLesson'); await p.waitForTimeout(300); await shot(p, `player-lesson-menu-${W}-${theme}`); await p.keyboard.press('Escape');
  await p.click('#apSetB'); await p.waitForTimeout(300); await shot(p, `player-settings-${W}-${theme}`);
  ok(!p.errs.length, `player ${W} ${theme}: no page errors ${p.errs.join(' | ').slice(0, 200)}`);
  await ctx.close();
}

(async () => {
  const b = await chromium.launch(); const t0 = Date.now();
  for (const [W, H] of [[1366, 768], [1920, 1080]]) {
    console.log(`site ${W}x${H}`);
    try { await site(b, W, H); } catch (e) { ok(false, `${W}x${H}: crashed: ${e.message.split('\n').slice(0, 3).join(' ')}`); }
    try { await streams(b, W, H); } catch (e) { ok(false, `p5 ${W}x${H}: crashed: ${e.message.split('\n').slice(0, 3).join(' ')}`); }
    for (const t of ['light', 'dark']) try { await player(b, W, H, t); } catch (e) { ok(false, `player ${W} ${t}: crashed: ${e.message.split('\n')[0]}`); }
  }
  await b.close();
  console.log(`${passes} passed, ${fails} failed (${Math.round((Date.now() - t0) / 1000)} s)`);
  process.exit(fails ? 1 : 0);
})();
