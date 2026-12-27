// Menus, option A "One tidy sheet" (lessons/_kit/handoff/fable/mockups/menus/a.html), on the site (root index.html):
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/menus_test.js PORT [--no-shots]
// At 1366x768 and 1920x1080:
//  - top bar: readable (no text under 14 px, no caps pills), My Teaching first after the logo, 7 grade chips >= 44 px, one
//    "Whole school" menu with the 5 pages, A- / A+ >= 44 px
//  - home, Grade level pathway: 7 big grade tiles; a lesson is 2 taps away (tile -> Slides on the grade page; since the week by week
//    lesson list (Tim, 4 Dec, option 2b) the first Slides button sits below the domain header and the at-a-glance strip)
//  - home, Intervention pathway: the switch ("Grade level pathway" | "Intervention pathway"), the strand assessment banner, the 7 final
//    strands (names and slugs), a strand's ladder (rungs PK -> G5, core steps then optional, draft note), each lesson link a real
//    lesson folder; the pathway and the strand are remembered after a reload
//  - the static pages /lessons/intervention/ (8 strands) and /lessons/intervention/<slug>/ (one ladder)
//  - My Teaching with a mocked signed-in account (Tim, lead, Grade 5, admin): Opens on my week, Sign out, Whole-school view
//    and the Feedback inbox only inside "My settings"; ONE link to lessons/feedback.html on the site and only there;
//    catch-up chips >= 44 px; "Open lesson" buttons
//  - every page: no console errors, nothing past the right edge of the screen, no sideways scroll
// Screenshots -> lessons/_kit/handoff/team/qa/menus_a/ (site, plus the A+ player's Settings sheet and Lesson menu).
'use strict';
require('./teacher_view.js');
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
const STRANDS = [['counting-place-value', 'Counting and Place Value'], ['addition-subtraction', 'Addition and Subtraction'], ['multiplication-division-operations', 'Multiplication and Division'],
  ['fractions-decimals-percentages', 'Fractions, Decimals and Percentages'], ['measurement', 'Measurement'], ['geometry', 'Geometry'], ['statistics-data', 'Statistics and Data'],
  ['operations-algebra', 'Operations and Algebra']];   // 8th strand (Tim, 4 Dec)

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
  ok(await p.evaluate(() => [...document.querySelectorAll('[role=menu] [data-page]')].map(x => x.dataset.page).join() === 'assess,howto,extra'), `${L}: Whole school menu has Assessments, How we teach and Extra files`);
  await shot(p, `site-school-menu-${W}`);
  await p.keyboard.press('Escape');
  ok(await p.evaluate(() => !!document.querySelector('[data-top-pathway=grade][aria-pressed=true]')), `${L}: Grade level pathway is the default (top bar switch)`);
  const tiles = await p.evaluate(() => [...document.querySelectorAll('#maTiles [data-tile]')].map(e => { const r = e.getBoundingClientRect(); return { h: r.height, w: r.width, b: r.bottom }; }));
  ok(tiles.length === 7 && tiles.every(t => t.h >= 120 && t.w >= 140), `${L}: 7 big grade tiles ${JSON.stringify(tiles.map(t => [Math.round(t.w), Math.round(t.h)]))}`);
  ok(tiles.every(t => t.b <= H), `${L}: the grade tiles are on the first screen`);
  ok(await p.evaluate(() => { const a = [...document.querySelectorAll('a[href*="feedback.html"]')]; return a.length === 1 && /Tim only/.test(a[0].textContent); }), `${L}: one small Feedback inbox link on the home page, "Tim only" (Tim, 18 Dec)`);
  await inv(p, `${L} home`);
  await shot(p, `site-home-${W}`);
  // 2 taps: the Grade 5 tile, then Open on a lesson (on screen, no scrolling)
  await p.click('#maTiles [data-tile=G5]'); await p.waitForSelector('#maUnits'); await p.waitForTimeout(300);
  const open1 = await p.evaluate(() => { const a = document.querySelector('#maLessonList a[data-open-lesson]'); if (!a) return null; const r = a.getBoundingClientRect(); return { href: a.getAttribute('href'), b: r.bottom, h: r.height, w: r.width }; });
  ok(!!open1 && open1.h >= 44, `${L}: tap 2 is a Slides button on the grade page ${JSON.stringify(open1)}`);
  if (open1) ok(fs.existsSync(path.join(ROOT, open1.href.split('#')[0], 'index.html')), `${L}: Open goes to a real lesson (${open1.href})`);
  // week by week (option 2b): the domain buttons sit in a row above the lesson list
  const panes = await p.evaluate(() => { const u = document.querySelector('.pc-rw.do').getBoundingClientRect(), l = document.querySelector('#maLessonList').getBoundingClientRect(); return { above: u.bottom <= l.top + 1, units: document.querySelectorAll('#maUnits [data-unit]').length }; });
  ok(panes.above && panes.units >= 3, `${L}: domain buttons above the lesson list ${JSON.stringify(panes)}`);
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
  // Home wave 2 (20 Dec, mockup 03 v4): both pathways at once in two panels; no switch inside Home (the top bar switch stays)
  const labels = await p.evaluate(() => [...document.querySelectorAll('[data-hm2-panel] .hm2-ph>b')].map(b => b.textContent).concat(document.querySelector('[data-pathway]') ? ['a switch inside Home'] : []));
  ok(labels.join('|') === 'Grade level pathway|Intervention pathway', `${L}: two panels "Grade level pathway" and "Intervention pathway", no switch inside Home ${JSON.stringify(labels)}`);
  await p.click('[data-top-pathway=intervention]'); await p.waitForSelector('#maStrands [data-strand]');
  ok(await p.evaluate(() => /Required: the strand assessment before a strand is first taught \(often day 1 of a domain\), and the domain assessment at the end of each domain\. Intervention groups also take the strand retest \(Form B\) at the end of the domain\. The rest are suggested\./.test((document.querySelector('#maBanner') || {}).textContent || '') && !/to be confirmed|pre-test/i.test(document.body.innerText)), `${L}: the strand assessment banner, no "to be confirmed", no "pre-test"`);
  const names = await p.evaluate(() => [...document.querySelectorAll('#maStrands [data-strand]')].map(b => b.dataset.strand + '=' + b.querySelector('b').textContent));
  ok(names.join('|') === STRANDS.map(([id, n]) => id + '=' + n).join('|'), `${L}: the ${STRANDS.length} strands, names and slugs ${JSON.stringify(names)}`);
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
  ok(sv.rungs.every(r => r.steps.length && r.steps.every(([n, k], i) => n > 0 && /^(core|optional)$/.test(k) && (!i || n > r.steps[i - 1][0]))), `${L}: each rung: steps in chain order, each core or optional`);
  ok(!sv.draft && sv.page === 'lessons/intervention/fractions-decimals-percentages/', `${L}: no draft note, and the ladder's own page (${sv.page})`);
  const missing = sv.links.filter(h => !fs.existsSync(path.join(ROOT, h.split('#')[0], 'index.html')));
  ok(sv.links.length > 10 && !missing.length, `${L}: every strand lesson link is a real lesson (${sv.links.length}, missing ${missing.slice(0, 3).join(', ')})`);
  // the data: 7 final strands, rungs PK..G5, real lessons of the rung's grade, core first
  const pw = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/intervention/pathways.json'), 'utf8'));
  const ix = {}; JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/index.json'), 'utf8')).lessons.forEach(l => { ix[l.id] = l; });
  ok(!pw.draft && pw.strands.map(s => s.id + '=' + s.name).join('|') === STRANDS.map(([id, n]) => id + '=' + n).join('|'), `${L}: pathways.json: final (not draft), the ${STRANDS.length} strands`);
  const bad = [];
  pw.strands.forEach(s => s.rungs.forEach((r, ri) => {
    if (ri && GO.indexOf(r.grade) <= GO.indexOf(s.rungs[ri - 1].grade)) bad.push(s.id + ' rung order ' + r.grade);
    r.steps.forEach((st, i) => {
      if (st.level !== i + 1) bad.push(s.id + ' level ' + st.level);
      if (!/^(core|optional)$/.test(st.kind)) bad.push(s.id + ' kind ' + st.kind);
      st.lessons.forEach(id => { if (!ix[id]) bad.push('no lesson ' + id); else if (GO.indexOf(ix[id].grade) > GO.indexOf(r.grade) && !String(st.ccss).includes(r.grade.slice(-1) + '.')) bad.push('higher grade ' + id); });
    });
  }));
  ok(!bad.length, `${L}: pathways.json rungs in order with real lessons of their grade (${bad.slice(0, 4).join(', ')})`);
  ok(await p.evaluate(() => { const t = document.querySelector('#maLessons').innerText; return !/\u2014/.test(t) && !/\bTA\b|teaching assistant/i.test(t); }), `${L}: wording in the lesson navigation: no em dashes, no "TA"`);
  await inv(p, `${L} strand`);
  await shot(p, `site-strand-fractions-${W}`);
  // remembered on this device
  await p.reload(); await p.waitForSelector('#maTop'); await p.waitForTimeout(600);
  ok(await p.evaluate(() => !!document.querySelector('[data-top-pathway=intervention][aria-pressed=true]') && !!document.querySelector('#maStrand[data-strand-view=fractions-decimals-percentages]')), `${L}: pathway and strand remembered after a reload`);
  await p.click('[data-top-pathway=grade]'); await p.waitForTimeout(200);
  await p.reload(); await p.waitForSelector('#maTop'); await p.waitForTimeout(500);
  ok(await p.evaluate(() => !!document.querySelector('[data-top-pathway=grade][aria-pressed=true]') && !!document.querySelector('#maTiles')), `${L}: back to the Grade level pathway, remembered`);
  await inv(p, `${L} reload`);
  // ---- the static pages
  await p.goto(BASE + 'lessons/intervention/'); await p.waitForSelector('.pw-tile', { timeout: 10000 });
  ok(await p.evaluate(n => document.querySelectorAll('.pw-tile').length === n.split('|').length && [...document.querySelectorAll('.pw-tile b')].map(b => b.textContent).join('|') === n && /Give the strand assessment/.test(document.body.innerText), STRANDS.map(x => x[1]).join('|')), `${L}: /lessons/intervention/ lists the ${STRANDS.length} strands with the banner`);
  await inv(p, `${L} intervention page`);
  await shot(p, `page-intervention-${W}`);
  await p.click('.pw-tile[data-strand=measurement]'); await p.waitForSelector('.pw-rung', { timeout: 10000 });
  const lad = await p.evaluate(() => ({ url: location.pathname, rungs: [...document.querySelectorAll('.pw-rung')].map(r => r.dataset.grade), links: [...document.querySelectorAll('.pw-ls a')].map(a => new URL(a.href).pathname) }));
  ok(/\/lessons\/intervention\/measurement\/$/.test(lad.url) && lad.rungs[0] === 'PK' && lad.rungs[lad.rungs.length - 1] === 'G5' && lad.links.length > 10, `${L}: /lessons/intervention/measurement/ is the ladder ${JSON.stringify(lad.rungs)}`);
  const miss2 = lad.links.filter(h => { const f = path.join(ROOT, decodeURIComponent(h)); return !fs.existsSync(/\.(html|pdf)$/.test(f) ? f : path.join(f, 'index.html')); });
  ok(!miss2.length, `${L}: ladder page links are real lessons (${miss2.slice(0, 2).join(', ')})`);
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
    for (const t of ['light', 'dark']) try { await player(b, W, H, t); } catch (e) { ok(false, `player ${W} ${t}: crashed: ${e.message.split('\n')[0]}`); }
  }
  await b.close();
  console.log(`${passes} passed, ${fails} failed (${Math.round((Date.now() - t0) / 1000)} s)`);
  process.exit(fails ? 1 : 0);
})();
