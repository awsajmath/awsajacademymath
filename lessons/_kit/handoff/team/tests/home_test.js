// home_test.js: the home app's My class, Today, This week, assessments and print pack (home/home.js; Simplify 1, 4, 5, 10).
// Usage: serve the repo root (python3 -m http.server 8977), then: node home_test.js 8977
require('./teacher_view.js');
const { chromium } = require('playwright');
// a lesson's one data file (lessons/bundles/<slug>.z: "AWZ1", length, deflated JSON; databundles.js), changed by fn
const editBundle = async (r, fn) => {
  const zl = require('zlib'), res = await r.fetch(); if (!res.ok()) return r.fulfill({ response: res });
  const b = await res.body(), z = b.slice(0, 4).toString() === 'AWZ1';
  const j = JSON.parse((z ? zl.inflateRawSync(b.slice(8)) : b).toString('utf8')); fn(j);
  const raw = Buffer.from(JSON.stringify(j), 'utf8'), n = Buffer.alloc(4); n.writeUInt32LE(raw.length);
  return r.fulfill({ status: 200, contentType: 'application/octet-stream', body: z ? Buffer.concat([Buffer.from('AWZ1'), n, zl.deflateRawSync(raw)]) : raw });
};
const PORT = process.argv[2] || '8977', BASE = `http://localhost:${PORT}/`;
let pass = 0, fail = 0;
const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };

async function open(b, W, H) {
  const ctx = await b.newContext({ serviceWorkers: 'block',  viewport: { width: W || 1366, height: H || 768 } });
  const p = await ctx.newPage(); p.errs = [];
  p.on('pageerror', e => p.errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/favicon|Failed to load resource/.test(m.text())) p.errs.push(m.text()); });
  return { ctx, p };
}
// re-audit 20 Dec (R08 B): Home no longer shows the old Today card (before any group is saved it shows "Your class (no groups yet)").
// The Today card's code (AwsajHome.Today) is still in home.js, so these checks mount it under Home to keep testing it.
async function home(p, url) { await p.goto(url || BASE + 'index.html'); await p.waitForSelector('#maTop', { timeout: 15000 }); await p.waitForSelector('#maClass', { timeout: 15000 }); await p.waitForTimeout(400);
  await p.evaluate(() => { const H = window.AwsajHome; if (document.getElementById('maToday') || !H || !H.Today || !H.load()) return;
    const host = document.createElement('div'); host.id = 'hmLegacyToday'; host.className = 'hm-wrap'; document.getElementById('maClass').before(host);
    const W = () => { const c = H.useClass(); return c ? React.createElement('div', { className: 'hm2' }, React.createElement(H.Today, { c, onGo: H.go })) : null; };
    ReactDOM.createRoot(host).render(React.createElement(W)); }); await p.waitForTimeout(300); }
const store = p => p.evaluate(() => { try { return JSON.parse(localStorage.getItem('awsaj_class') || 'null'); } catch (e) { return null; } });
async function noErr(p, L) { ok(!p.errs.length, `${L}: console errors ${p.errs.join(' | ').slice(0, 300)}`); p.errs.length = 0; }
async function sideways(p, L) { ok(await p.evaluate(() => document.documentElement.scrollWidth - innerWidth <= 1), `${L}: no sideways scroll`); }

async function setup(b) {
  let { ctx, p } = await open(b);
  await home(p);
  // no setup yet: a short setup card first
  ok(await p.evaluate(() => document.querySelector('#maClass').dataset.class === 'none' && /Set up my groups/.test(document.querySelector('#maClass').innerText)), 'no setup: the setup (sign-up, Tim 6 Dec) card shows');
  const card = await p.evaluate(() => document.querySelector('#maClass').getBoundingClientRect().height);
  ok(card < 200, `no setup: the setup card is short (${Math.round(card)} px)`);
  ok(await p.evaluate(() => { const t = document.querySelector('#maTiles [data-tile]'); return t && t.getBoundingClientRect().bottom <= innerHeight; }), 'no setup: the grade tiles still on the first screen');
  await p.click('#maClass [data-act=setup]'); await p.waitForSelector('#maSetup');
  ok(await p.evaluate(() => document.querySelector('#maSetup [data-act=setupdone]').disabled), 'Done waits for a grade');
  const t = await p.evaluate(() => document.querySelector('#maSetup').innerText);
  ok(!/\btest\b|\bTA\b|—/i.test(t), 'My class wording: no "test", "TA" or em dashes');
  ok(['Standard', 'Priority', 'Essential'].every(x => t.includes(x)), 'My class: Standard, Priority, Essential');
  ok((await p.$$('#maSetup [data-assess]')).length === 5, 'My class: 5 assessment types');
  const small = await p.evaluate(() => [...document.querySelectorAll('#maSetup button, #maSetup select')].filter(e => { const r = e.getBoundingClientRect(); return r.width && r.height < 44 * 0.9 - 0.5; }).map(e => e.textContent.trim().slice(0, 14)));
  ok(!small.length, `My class targets >= 44 px (${small.join(', ')})`);
  await p.click('#maSetup [data-set-grade=G3]'); await p.click('#maSetup [data-gl-pace=Priority]');
  await p.waitForTimeout(400);
  await p.selectOption('#maSetup [data-iv=strand]', 'counting-place-value'); await p.waitForTimeout(150);
  await p.selectOption('#maSetup [data-iv=rung]', 'G1'); await p.click('#maSetup [data-iv-pace=Essential]');
  await p.click('#maSetup [data-assess=ccss]');
  await p.click('#maSetup [data-group-set=ell]');
  let c = await store(p);
  ok(c && JSON.stringify(c.groups) === '["ell"]', 'Groups in my class: ELL saved as groups ["ell"]');
  ok(c && c.grade === 'G3' && c.pace === 'Priority' && c.iv.strand === 'counting-place-value' && c.iv.rung === 'G1' && c.iv.pace === 'Essential' && /^W\d\d$/.test(c.iv.start) && c.assess.ccss === false && c.assess.quiz === true, 'saved on the device as it changes ' + JSON.stringify(c));
  ok(await p.evaluate(() => localStorage.getItem('awsajAssess:pace') === 'Priority'), 'the lesson list pacing key follows the class');
  await p.click('#maSetup [data-act=copysetup]'); await p.waitForSelector('#maSetup .hm-link');
  const link = await p.evaluate(() => document.querySelector('#maSetup .hm-link').value);
  ok(/#setup&grade=G3&pace=Priority&strand=counting-place-value&level=G1&ivpace=Essential&start=W\d\d&groups=ell&assess=strand,unit,intervention,quiz$/.test(link), 'setup link ' + link);
  ok(!/SAMPLE|name=|student/i.test(link), 'the setup link holds no student data');
  await p.click('#maSetup [data-act=setupdone]'); await p.waitForTimeout(300);
  ok(!(await p.$('#maSetup')), 'Done closes My class');
  ok(await p.evaluate(() => document.querySelector('#maClass').dataset.class === 'G3'), 'home shows the class after setup');
  await noErr(p, 'setup'); await sideways(p, 'setup');
  // the lesson list: the pacing tabs (Tim, 4 Dec: the old look), on the class's pacing; a tab changes My class too
  await p.click('#maTiles [data-tile=G3]'); await p.waitForSelector('#maUnits'); await p.waitForTimeout(600);
  const tabs = await p.evaluate(() => { const e = document.querySelector('#maUnits [role=tablist][data-pace]'); return e ? { pace: e.dataset.pace, n: e.querySelectorAll('[data-pace-btn]').length } : null; });
  ok(tabs && tabs.pace === 'Priority' && tabs.n === 3, 'lesson list: the 3 pacing tabs, on the class pacing ' + JSON.stringify(tabs));
  await p.click('#maUnits [data-pace-btn=Essential]'); await p.waitForTimeout(300);
  ok(await p.evaluate(() => document.querySelector('#maUnits [data-pace]').dataset.pace === 'Essential'), 'a tab changes the pacing at once');
  c = await store(p); ok(c && c.pace === 'Essential', 'and saves it in My class');
  await noErr(p, 'lesson list');
  await ctx.close();
  // another device: the link restores the setup
  ({ ctx, p } = await open(b));
  await home(p, link);
  c = await store(p);
  ok(c && c.grade === 'G3' && c.pace === 'Priority' && c.iv.rung === 'G1' && c.assess.ccss === false && c.groups.join() === 'ell', 'link restores the setup (with groups) on a new device');
  ok(!/#setup/.test(p.url()), 'the setup leaves the address bar after restoring');
  ok(await p.evaluate(() => (document.querySelector('[data-setup-link]') || {}).dataset.setupLink === 'used'), 'a note says the setup was restored');
  // a device with a different setup asks first
  await p.evaluate(() => { const c = JSON.parse(localStorage.getItem('awsaj_class')); c.grade = 'G5'; localStorage.setItem('awsaj_class', JSON.stringify(c)); });
  await p.goto('about:blank'); await home(p, link);
  ok(await p.evaluate(() => (document.querySelector('[data-setup-link]') || {}).dataset.setupLink === 'ask'), 'a different setup on this device: asks first');
  ok((await store(p)).grade === 'G5', 'not changed before the teacher says so');
  await p.click('[data-act=uselink]'); await p.waitForTimeout(200);
  ok((await store(p)).grade === 'G3', '"Use it" takes the link setup');
  // a link pasted into a tab already on the site (only the hash changes)
  await p.evaluate(() => { const c = JSON.parse(localStorage.getItem('awsaj_class')); c.grade = 'G4'; localStorage.setItem('awsaj_class', JSON.stringify(c)); });
  await p.evaluate(h => { location.hash = h; }, link.slice(link.indexOf('#'))); await p.waitForTimeout(300);
  ok(await p.evaluate(() => (document.querySelector('[data-setup-link]') || {}).dataset.setupLink === 'ask'), 'a link pasted into an open tab asks too');
  await p.click('[data-act=keepmine]'); await p.waitForTimeout(200);
  ok((await store(p)).grade === 'G4', '"Keep mine" keeps the device setup');
  // index.html#setup opens My class (the lesson Guide links here to change the groups)
  await p.goto('about:blank'); await p.goto(BASE + 'index.html#setup'); await p.waitForSelector('#maSetup', { timeout: 15000 });
  ok(await p.evaluate(() => !!document.querySelector('#maSetup [data-group-set=tier23]') && !/#setup/.test(location.href)), 'index.html#setup opens My class');
  await noErr(p, 'link'); await ctx.close();
}

const CLASS = { grade: 'G3', pace: 'Standard', iv: { strand: 'counting-place-value', rung: 'G1', pace: 'Standard', start: 'W11' }, assess: { strand: true, unit: true, intervention: true, quiz: true, ccss: true } };
// a lesson without a homework paper: since the warm-ups merge every lesson with papers has homework, so the tests hide
// g3-convert-to-the-24-hour-clock's homework part (its parts.json, as the site reads it) instead of picking a real lesson
const noHomework = pg => pg.route('**/lessons/papers/g3-convert-to-the-24-hour-clock/parts.json', async r => {
  // with no server running (the pages are served from disk by a route shim), read the file from the repo instead
  let j; try { j = await (await r.fetch()).json(); } catch (e) { j = JSON.parse(require('fs').readFileSync(require('path').join(__dirname, '../../../../..', decodeURIComponent(new URL(r.request().url()).pathname)), 'utf8')); }
  j.parts = (j.parts || []).filter(x => x.key !== 'homework'); await r.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(j) }); })
  // the live site reads it from the lesson's one data file (lessons/bundles/<slug>.z, databundles.js, 13 Dec)
  .then(() => pg.route('**/lessons/bundles/g3-convert-to-the-24-hour-clock.z', r => editBundle(r, j => {
    if (j['papers/parts']) j['papers/parts'].parts = (j['papers/parts'].parts || []).filter(x => x.key !== 'homework'); })));
async function withClass(b, cls, when) {
  const r = await open(b);
  if (when) await r.p.clock.setFixedTime(new Date(when));
  await r.ctx.addInitScript(c => { try { if (!sessionStorage.getItem('hmInit')) { localStorage.clear(); localStorage.setItem('awsaj_class', JSON.stringify(c)); sessionStorage.setItem('hmInit', '1'); } } catch (e) { } }, cls);
  return r;
}
async function today(b) {
  // Tuesday 1 December 2026: Week 12, the third school day (Sunday is day 1), the Multiplication and Division B post-assessment day (one block per domain, 15 Dec). Before: (L8 pacing lock and tidy-up, 13 Dec: Grade 3 Place Value is 3 lessons, one a week in W10 to W12; its post-assessment day was Tuesday 8 December, Week 13)
  let { ctx, p } = await withClass(b, CLASS, '2026-12-01T08:00:00');
  await home(p); await p.waitForSelector('#maToday [data-today=intervention]', { timeout: 15000 }); await p.waitForTimeout(300);
  const T = await p.evaluate(() => {
    const card = id => { const e = document.querySelector(`#maToday [data-today=${id}]`); if (!e) return null; const t = e.querySelector('[data-act=teach]');
      return { wk: e.dataset.week, title: (e.querySelector('[data-today-title]') || {}).textContent, teach: t ? { href: t.getAttribute('href'), h: t.getBoundingClientRect().height, w: t.getBoundingClientRect().width, b: t.getBoundingClientRect().bottom } : null,
        week: [...e.querySelectorAll('[data-week-lesson]')].map(x => ({ t: x.title, on: x.getAttribute('aria-pressed') === 'true', today: /today/.test(x.textContent) })), text: e.innerText }; };
    const w = AwsajHome.when(), as = null;
    return { head: document.querySelector('#maToday .hm-head').innerText, w, grade: card('grade'), iv: card('intervention'), teachN: document.querySelectorAll('#maToday [data-act=teach]').length };
  });
  ok(T.w.wk === 'W12' && T.w.inWeek && T.w.day === 2, 'Tue 1 Dec is W12, day 3 ' + JSON.stringify(T.w));
  ok(/Today · Tuesday 1 December · Week 12/.test(T.head) && /Grade 3/.test(T.head) && /Standard pacing/.test(T.head), 'Today heading: date, week, class ' + T.head.replace(/\n/g, ' '));
  const exp = await p.evaluate(() => { const W = AwsajHome.when(); return new Promise(r => AwsajAssess.load('').then(as => { const l = AwsajHome.gradeWeek(AwsajHome.load(), W, as); r({ titles: l.map(x => x.title), i: AwsajHome.dayLesson(l.length, W) }); })); });
  ok(T.grade && T.grade.wk === 'W12' && T.grade.week.map(x => x.t).join('|') === exp.titles.join('|'), 'This week (grade): the W12 lessons on Standard, in order ' + exp.titles.join(', '));
  ok(exp.titles.length >= 3 && T.grade.title === exp.titles[exp.i] && T.grade.week[exp.i].on && T.grade.week[exp.i].today, `Today (grade): lesson ${exp.i + 1} of ${exp.titles.length} (${T.grade.title})`);
  ok(T.grade.teach && T.grade.teach.h >= 60 && T.grade.teach.w >= 180 && /^lessons\/[^/]+\/#slides$/.test(T.grade.teach.href), 'one big Teach button to the slides ' + JSON.stringify(T.grade.teach));
  ok(T.grade.teach.b <= 768, 'Teach is on the first screen');
  ok(T.grade.teach && require('fs').existsSync(require('path').join(__dirname, '../../../../..', T.grade.teach.href.split('#')[0], 'index.html')), 'Teach opens a real lesson');
  ok(/Choose another lesson/.test(T.grade.text), '"Choose another lesson" is there');
  ok(T.iv && T.iv.week.length === 2 && /Intervention week 2 of/.test(T.iv.text) && /Grade 1 Intervention/.test(T.iv.text) && !/\brung\b/i.test(T.iv.text), 'Intervention: Intervention week 2 (started W11), 2 lessons ' + JSON.stringify(T.iv && T.iv.week.map(x => x.t)));
  const PG1 = require(require('path').join(__dirname, '../../../../intervention/pathways.json')).strands.flatMap(s => s.rungs.filter(r => r.grade === 'G1').flatMap(r => r.steps.filter(x => x.short).map(x => x.step)));     // a Grade 1 step can start with a Kindergarten lesson
  ok(T.iv && T.iv.teach && PG1.includes((/^lessons\/([^/]+)\//.exec(T.iv.teach.href) || [])[1]), 'Intervention Teach opens a lesson of the Grade 1 step ' + (T.iv.teach || {}).href);
  ok(!/\btest\b|\u2014/i.test(T.grade.text + T.iv.text), 'Today wording: no "test", no em dashes');
  // a lesson picked from This week stays on the card
  await p.click('#maToday [data-today=grade] [data-week-lesson="0"]'); await p.waitForTimeout(150);
  ok(await p.evaluate(t => document.querySelector('#maToday [data-today=grade] [data-today-title]').textContent === t, exp.titles[0]), 'picking a This week lesson puts it on the Today card');
  await home(p); await p.waitForSelector('#maToday [data-today=grade] [data-today-title]'); await p.waitForTimeout(300);
  ok(await p.evaluate(t => document.querySelector('#maToday [data-today=grade] [data-today-title]').textContent === t, exp.titles[0]), 'and stays there after a reload');
  // Choose another lesson: the class's grade, on its lessons
  await p.click('#maToday [data-today=grade] [data-act=choose]'); await p.waitForSelector('#maUnits'); await p.waitForTimeout(300);
  ok(await p.evaluate(() => document.querySelector('[data-grade-lessons]').dataset.gradeLessons === 'G3'), '"Choose another lesson" opens Grade 3 lessons');
  await noErr(p, 'today'); await sideways(p, 'today'); await ctx.close();
  // a weekend: the week ahead, its first lesson
  ({ ctx, p } = await withClass(b, Object.assign({}, CLASS, { iv: { strand: '' } }), '2026-11-27T08:00:00'));
  await home(p); await p.waitForSelector('#maToday [data-today=grade] [data-today-title]', { timeout: 15000 });
  ok(await p.evaluate(() => /This week starts Sunday 29 November · Week 12/.test(document.querySelector('#maToday').innerText) && !document.querySelector('#maToday [data-today=intervention]')), 'Friday: "This week starts Sunday 29 November"; no intervention card without a strand');
  ok(await p.evaluate(() => document.querySelector('#maToday [data-week-lesson="0"]').getAttribute('aria-pressed') === 'true'), 'Friday: the first lesson of the week');
  await noErr(p, 'weekend'); await ctx.close();
  // narrow screen
  ({ ctx, p } = await withClass(b, CLASS, '2026-12-01T08:00:00')); await p.setViewportSize({ width: 390, height: 844 });
  await home(p); await p.waitForSelector('#maToday [data-today=intervention]', { timeout: 15000 });
  await sideways(p, 'today 390'); await noErr(p, 'today 390'); await ctx.close();
}

async function assessments(b) {
  const fs = require('fs'), path = require('path'), ROOT = path.join(__dirname, '../../../../..');
  // the week of the Multiplication and Division B post-assessment
  const WK = weekOf(POST['G3.OA.2']), NO = +WK.slice(1);
  let { ctx, p } = await withClass(b, CLASS, POST['G3.OA.2'] + 'T08:00:00');
  await home(p); await p.waitForSelector('#maWeekAssess [data-assess-row]', { timeout: 20000 }); await p.waitForTimeout(300);
  const R = await p.evaluate(() => ({ wk: document.querySelector('#maWeekAssess').dataset.week, rows: [...document.querySelectorAll('#maWeekAssess [data-assess-row]')].map(e => ({ k: e.dataset.assessRow, day: e.dataset.day, text: e.innerText, links: [...e.querySelectorAll('a[data-alink]')].map(a => [a.dataset.alink, a.getAttribute('href')]) })) }));
  ok(R.wk === WK, 'This week assessments: ' + WK);
  ok(await p.evaluate(([WK, NO]) => new RegExp('This week · Week ' + NO, 'i').test(document.querySelector('#maWeekAssess').innerText) && [...document.querySelectorAll('#maToday [data-today]')].every(e => e.dataset.week === WK && e.innerText.includes(`Week ${NO} · lesson`)) && new RegExp('Week ' + NO).test(document.querySelector('#maToday .hm-head').innerText), [WK, NO]), 'the same week on Today, the lesson pills and the assessments');
  const exp = await p.evaluate(WK => new Promise(r => Promise.all([AwsajAssess.load(''), AwsajHome.loadQuizzes(), fetch('lessons/intervention/pathways.json').then(x => x.json())]).then(([as, q, pw]) => r(AwsajHome.yearAssessments(AwsajHome.load(), as, q, pw).filter(e => e.wk === WK).map(e => e.path + ':' + e.type)))), WK);
  ok(R.rows.map(r => r.k).sort().join('|') === exp.slice().sort().join('|') && R.rows.length >= 2, 'only this week\'s assessments, by day ' + R.rows.map(r => r.day + ' ' + r.k).join(', '));
  const DAYS = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu'];
  ok(R.rows.every((r, i) => DAYS.includes(r.day) && (!i || DAYS.indexOf(r.day) >= DAYS.indexOf(R.rows[i - 1].day))), 'days in order, school days only');
  ok(R.rows.every(r => /^(Print|Print,Key|Print,Slides|Form A,Form B,Key A,Key B)$/.test(r.links.map(l => l[0]).join())), 'each: Print plus Key or Slides (a strand assessment: Forms A and B with their keys) ' + JSON.stringify(R.rows.map(r => r.links.map(l => l[0]))));
  const post = R.rows.find(r => /grade:Unit post-assessment/.test(r.k));
  ok(post && /Multiplication and Division B/.test(post.text) && post.links.every(([, h]) => fs.existsSync(path.join(ROOT, h))), 'Unit post-assessment: Multiplication and Division B, its PDFs exist ' + JSON.stringify(post && post.links));
  const qz = R.rows.filter(r => /Weekly quiz/.test(r.k));
  ok(R.rows.every(r => !/\brung\b/i.test(r.text)), 'no "rung" in visible text (now Grade N Intervention)');
  // (13 Dec, v4: a weekly quiz row has Print and Key, that week's own PDFs from weekly-quizzes.json; the quiz items.json is git only, so no Slides)
  ok(qz.length >= 1 && qz.every(r => r.links.map(l => l[0]).join() === 'Print,Key' && r.links.every(([, h]) => /\.pdf$/.test(h) && fs.existsSync(path.join(ROOT, h)))), 'weekly quizzes: Print and Key open real quiz PDFs ' + JSON.stringify(qz.map(r => r.links)));
  ok(qz.every(r => /_key\.pdf$|key/i.test(r.links[1][1]) && !/key/i.test(r.links[0][1].split('/').pop())), 'quiz Print is the paper, Key the answer key');
  ok(R.rows.every(r => !/\btest\b|\u2014/i.test(r.text)), 'assessment wording: no "test", no em dashes');
  // only the included types
  await p.evaluate(() => { const c = AwsajHome.load(); c.assess.quiz = false; AwsajHome.save(c); }); await p.waitForTimeout(300);
  ok(await p.evaluate(() => ![...document.querySelectorAll('#maWeekAssess [data-assess-row]')].some(e => /Weekly quiz/.test(e.dataset.assessRow)) && document.querySelectorAll('#maWeekAssess [data-assess-row]').length > 0), 'weekly quizzes switched off: gone from the list');
  await p.evaluate(() => { const c = AwsajHome.load(); Object.keys(c.assess).forEach(k => { c.assess[k] = false; }); AwsajHome.save(c); }); await p.waitForTimeout(300);
  ok(await p.evaluate(() => !document.querySelector('#maWeekAssess [data-assess-row]') && /No assessment types are switched on/.test(document.querySelector('#maWeekAssess').innerText)), 'all switched off: a plain note');
  await p.evaluate(() => { const c = AwsajHome.load(); Object.keys(c.assess).forEach(k => { c.assess[k] = true; }); AwsajHome.save(c); }); await p.waitForTimeout(300);
  // the Assessment calendar: the whole year by week
  await p.click('#maWeekAssess [data-act=calendar]'); await p.waitForSelector('#maCalendar [data-cal-week]'); await p.waitForTimeout(400);
  const K = await p.evaluate(WK => ({ weeks: [...document.querySelectorAll('#maCalendar [data-cal-week]')].map(e => e.dataset.calWeek), now: (document.querySelector('#maCalendar .hm-calwk.now') || {}).dataset,
    nowTop: document.querySelector(`#maCalendar [data-cal-week=${WK}]`).getBoundingClientRect().top, rows: document.querySelectorAll('#maCalendar [data-assess-row]').length,
    kinds: [...new Set([...document.querySelectorAll('#maCalendar [data-assess-row]')].map(e => e.dataset.assessRow.replace(/ ·.*/, '')))] }), WK);
  ok(K.weeks.length >= 36 && K.weeks[0] === 'W01' && K.now && K.now.calWeek === WK, `calendar: ${K.weeks.length} weeks, this week marked`);
  ok(K.nowTop < 200, 'calendar opens at this week');
  ok(['grade:Strand assessment', 'grade:Unit pre-assessment', 'grade:Unit post-assessment', 'grade:Domain assessment', 'grade:Weekly quiz', 'intervention:Strand assessment', 'intervention:Step check', 'intervention:Weekly quiz']   /* 13 Dec, v4 names; 19 Dec: Strand assessment, Domain assessment */.every(k => K.kinds.includes(k)), 'calendar: every included type over the year ' + K.kinds.join(', '));
  await p.keyboard.press('Escape'); await p.waitForTimeout(150);
  ok(!(await p.$('#maCalendar')), 'Escape closes the calendar');
  await noErr(p, 'assessments'); await ctx.close();
}

// the PDF is checked here, not opened (a headless browser cannot show a PDF tab)
const SPY = () => { const f = window.__packBuild = window.__packBuild || AwsajPack.build; window.__packs = [];
  AwsajPack.build = (l, parts) => f(l, parts, { open: false, note: false }).then(r => { window.__packs.push({ n: l.length, titles: l.map(x => x.title), parts, pages: r.pageCount, msg: r.message, err: r.error ? String(r.error) : '' }); return r; }); };
async function printPack(b) {
  let { ctx, p } = await withClass(b, CLASS, '2026-11-09T08:00:00');
  await home(p); await p.waitForSelector('#maToday [data-pack=grade] [data-pack-part]', { timeout: 20000 }); await p.waitForTimeout(300);
  await p.evaluate(SPY);
  const G = '#maToday [data-pack=grade] ';
  const parts = () => p.evaluate(g => [...document.querySelectorAll(g + '[data-pack-part]')].filter(e => e.getAttribute('aria-checked') === 'true').map(e => e.dataset.packPart), G);
  ok((await p.$$(G + '[data-pack-part]')).length === 5, "Print today's pack: 5 parts (Warm-up, Sheet, Exit ticket, Homework, Extra Practice)");
  ok((await parts()).join() === 'warmup,sheet,exit,homework', 'default parts: Warm-up, Sheet, Exit ticket, Homework');
  const title = await p.evaluate(() => document.querySelector('#maToday [data-today=grade] [data-today-title]').textContent);
  ok(await p.evaluate(([g, t]) => document.querySelector(g.trim()).innerText.includes(t + ' · one PDF'), [G, title]), "the pack names today's lesson");
  ok(await p.evaluate(g => /Print 4 parts/.test(document.querySelector(g + '[data-act=printpack]').textContent), G), 'the button says how many parts');
  // change the parts right there: remembered, and the same on every card
  await p.click(G + '[data-pack-part=extra]'); await p.waitForTimeout(100);
  ok((await parts()).join() === 'warmup,sheet,exit,homework,extra', 'a part ticked right on the card');
  ok(await p.evaluate(() => [...document.querySelectorAll('#maToday [data-pack=intervention] [data-pack-part]')].filter(e => e.getAttribute('aria-checked') === 'true').map(e => e.dataset.packPart).join() === 'warmup,sheet,exit,homework,extra'), 'the intervention card uses the same parts');
  await home(p); await p.waitForSelector(G + '[data-pack-part]', { timeout: 20000 }); await p.waitForTimeout(300);
  ok((await parts()).join() === 'warmup,sheet,exit,homework,extra', 'the parts are remembered after a reload');
  await p.evaluate(SPY);
  const ready = () => p.waitForFunction(g => !document.querySelector(g + '[data-act=printpack]').disabled, G);
  await p.click(G + '[data-act=printpack]');
  await p.waitForFunction(() => window.__packs.length === 1, null, { timeout: 30000 });
  let r = await p.evaluate(() => window.__packs[0]);
  ok(r.n === 1 && r.titles[0] === title && r.pages >= 4 && !r.err && !r.msg, "today's pack: one PDF " + JSON.stringify(r));
  await ready(); await p.click(G + '[data-act=printweek]');
  await p.waitForFunction(() => window.__packs.length === 2, null, { timeout: 60000 });
  r = await p.evaluate(() => window.__packs[1]);
  const nWeek = await p.evaluate(() => document.querySelectorAll('#maToday [data-today=grade] [data-week-lesson]').length);
  ok(r.n === nWeek && r.n >= 3 && r.pages > 4 * r.n && !r.err && r.parts.join() === 'warmup,sheet,exit,homework,extra', "this week's pack: every lesson of the week, the same parts " + JSON.stringify({ n: r.n, pages: r.pages, msg: r.msg }));
  // Homework from the homework paper (lessons/papers/<slug>/parts.json): drawn into the same PDF; Support too for a Tier 2-3 class
  r = await p.evaluate(async t => { const L = AwsajHome.gradeWeek(AwsajHome.load(), AwsajHome.when(), await AwsajAssess.load('')).find(x => x.title === t);
    const a = await window.__packBuild([L], ['sheet'], { open: false, note: false }), b = await window.__packBuild([L], ['homework'], { open: false, note: false }), c = await window.__packBuild([L], ['homework'], { open: false, note: false, support: true });
    return { sheet: a.pageCount, hw: b.pageCount, hw2: c.pageCount, msg: b.message + c.message }; }, title);
  ok(r.hw >= 1 && r.hw2 === 2 * r.hw && !r.msg, 'Homework pages from the homework paper (Core; Core and Support for Tier 2-3) ' + JSON.stringify(r));
  await noHomework(p);
  r = await p.evaluate(async () => { const x = await window.__packBuild([{ path: 'lessons/g3-convert-to-the-24-hour-clock/', title: 'Clock' }], ['sheet', 'homework'], { open: false, note: false }); return { pages: x.pageCount, msg: x.message }; });
  ok(r.pages > 0 && /Homework/.test(r.msg), 'a lesson with no homework paper: the pack says so and prints the rest ' + JSON.stringify(r.msg));
  // nothing ticked: Print waits
  await ready();
  for (const id of ['warmup', 'sheet', 'exit', 'homework', 'extra']) await p.click(G + `[data-pack-part=${id}]`);
  ok(await p.evaluate(g => document.querySelector(g + '[data-act=printpack]').disabled, G), 'no parts: Print waits for a part');
  ok(await p.evaluate(() => [...document.querySelectorAll('script[src]')].filter(s => /pdf-lib/.test(s.src)).every(s => /\/home\/vendor\/pdf-lib\.min\.js$/.test(s.src))), 'pdf-lib is the vendored copy (no CDN)');
  await noErr(p, 'print pack'); await sideways(p, 'print pack'); await ctx.close();
}

// Teach and Parts (Tim, 4 Dec): on the Today card, the This week chips and every lesson row
async function teachParts(b) {
  const fs = require('fs'), path = require('path'), ROOT = path.join(__dirname, '../../../../..');
  const real = h => { const u = h.split('#')[0]; const m = /^lessons\/paper\/\?src=([^&]+)/.exec(u); return m ? fs.existsSync(path.join(ROOT, decodeURIComponent(m[1]))) : fs.existsSync(path.join(ROOT, u, /\/$/.test(u) ? 'index.html' : '')); };
  // the Multiplication and Division A unit post-assessment day
  // the Thursday of the week, when a lesson and the weekly quiz share the day (the unit assessment has a day of its own)
  let { ctx, p } = await withClass(b, CLASS, QUIZDAY + 'T08:00:00');
  await home(p); await p.waitForSelector('#maToday [data-today=grade] .hm-tp [data-parts]', { timeout: 20000 }); await p.waitForTimeout(800);
  const T = await p.evaluate(() => { const c = document.querySelector('#maToday [data-today=grade]'), t = c.querySelector('.hm-tp [data-act=teach]').getBoundingClientRect(), q = c.querySelector('.hm-tp [data-parts]').getBoundingClientRect();
    return { side: Math.abs(t.top - q.top) < 4 && q.left > t.right, h: q.height, chips: [...c.querySelectorAll('.hm-chipw:not(.hm-qchip)')].map(w => !!w.querySelector('[data-act=teach]') && !!w.querySelector('[data-parts]')),
      todayAs: [...c.querySelectorAll('[data-today-assess] [data-assess-row]')].map(e => e.innerText.replace(/\n/g, ' | ')) }; });
  ok(T.side && T.h >= 60, 'Today card: Teach, then Parts beside it, both big');
  ok(T.chips.length >= 3 && T.chips.every(Boolean), 'This week: every lesson chip has Teach and Parts');   // (13 Dec, v4: the weekly quiz chip, .hm-qchip, is not a lesson)
  ok(T.todayAs.length >= 1 && T.todayAs.some(x => /Weekly quiz/.test(x) && /Print/.test(x) && /Key/.test(x)), "Today card shows the day's assessment with Print and Key " + JSON.stringify(T.todayAs));
  // the pop-up: what each button opens
  await p.evaluate(() => { window.__opened = []; window.open = (u) => { window.__opened.push(String(u || '')); return { close() { }, location: {}, document: { write() { } } }; }; });
  await p.click('#maToday [data-today=grade] .hm-tp [data-parts]'); await p.waitForSelector('#maParts [data-part-row=practice]'); await p.waitForTimeout(1200);
  const rows = await p.evaluate(() => [...document.querySelectorAll('#maParts [data-part-row]')].map(e => ({ k: e.dataset.partRow, acts: [...e.querySelectorAll('[data-part-act]')].map(x => x.dataset.partAct), coming: e.querySelectorAll('.hm-coming').length, text: e.innerText })));
  ok(rows.slice(0, 5).map(r => r.k).join() === 'warmup,lesson,exit,homework,practice', 'Parts: Warm-up, Lesson, Exit ticket, Homework, Practice ' + rows.map(r => r.k));
  ok(rows.some(r => /^assess/.test(r.k) && /Weekly quiz/.test(r.text)), "Parts: the day's Assessment row");
  ok(rows.filter(r => !/^assess/.test(r.k)).every(r => r.acts.join() === 'slides,pdf,print'), 'each part has Slides, PDF and Print (this lesson has every part)');
  ok(rows.every(r => !/\btest\b|—|\brung\b/i.test(r.text)), 'Parts wording: no "test", em dashes or "rung"');
  const click = async (row, act) => { await p.evaluate(() => { window.__opened = window.__opened || []; window.__opened.length = 0; }); await p.click(`#maParts [data-part-row=${row}] [data-part-act=${act}]`); await p.waitForTimeout(250); return p.evaluate(() => window.__opened.filter(Boolean)); };
  const lesson = await p.evaluate(() => document.querySelector('#maToday [data-today=grade] .hm-tp [data-parts]').dataset.parts);
  let o = await click('lesson', 'slides'); ok(o[0] === lesson + '#slides', 'Lesson Slides: the lesson slides ' + o[0]);
  o = await click('warmup', 'slides'); ok(/^lessons\/paper\/\?src=lessons%2Fpapers%2F.+warmup-core\.json$/.test(o[0]) && real(o[0]), 'Warm-up Slides: the warm-up paper in the player ' + o[0]);
  o = await click('homework', 'print'); ok(/homework-core\.json&print=sheet\.html$/.test(o[0]) && real(o[0]), 'Homework Print: the paper print view ' + o[0]);
  o = await click('practice', 'pdf'); ok(/extra\.pdf$/.test(o[0]) && real(o[0]), 'Practice PDF: extra.pdf ' + o[0]);
  o = await click('exit', 'slides'); const ex = o[0] || '';
  ok(/#slide=\d+&slides$/.test(ex), 'Exit ticket Slides: a slide number ' + ex);
  await p.evaluate(SPY); await p.click('#maParts [data-part-row=exit] [data-part-act=pdf]');
  await p.waitForFunction(() => window.__packs.length === 1, null, { timeout: 30000 });
  const r = await p.evaluate(() => window.__packs[0]);
  ok(r.parts.join() === 'exit' && r.pages >= 1 && !r.err, 'Exit ticket PDF: one PDF of the exit ticket ' + JSON.stringify(r));
  await p.keyboard.press('Escape'); await p.waitForTimeout(100);
  ok(!(await p.$('#maParts')), 'Escape closes Parts');
  await noErr(p, 'parts'); await ctx.close();
  // the Exit ticket slide link lands on the exit ticket
  ({ ctx, p } = await open(b)); await p.goto(BASE + ex); await p.waitForTimeout(2500);
  ok(await p.evaluate(() => { const s = [...document.querySelectorAll('[data-sec]')].find(e => { const r = e.getBoundingClientRect(); return r.width > 300 && r.height > 200 && getComputedStyle(e).visibility !== 'hidden' && getComputedStyle(e).display !== 'none' && r.left >= -5 && r.left < innerWidth / 2; }); return s ? s.dataset.sec : ''; }) === 'Exit', 'the Exit ticket Slides link opens the exit ticket slide');
  await ctx.close();
  // a lesson with no papers and no Extra Practice: "coming"
  ({ ctx, p } = await withClass(b, CLASS, POST['G3.OA.1'] + 'T08:00:00'));
  await home(p); await p.waitForSelector('#maToday [data-parts]', { timeout: 20000 });
  await noHomework(p);
  await p.evaluate(() => AwsajHome.openParts({ path: 'lessons/g3-convert-to-the-24-hour-clock/', sheet: 'lessons/g3-convert-to-the-24-hour-clock/sheet.pdf', title: 'Convert to the 24-hour clock' }));
  await p.waitForSelector('#maParts [data-part-row=practice]'); await p.waitForTimeout(800);
  const c2 = await p.evaluate(() => Object.fromEntries([...document.querySelectorAll('#maParts [data-part-row]')].map(e => [e.dataset.partRow, !!e.querySelector('[data-coming]')])));
  ok(c2.homework && c2.practice && !c2.lesson && !c2.warmup && !c2.exit, 'missing parts show "coming" ' + JSON.stringify(c2));
  await p.keyboard.press('Escape');
  // lesson rows in a lesson list: Teach, Parts, Group
  // lesson rows in a lesson list: the old look, Sheet, Slides, Print, Group, plus HW (Tim, 4 Dec)
  await p.click('#maTiles [data-tile=G3]'); await p.waitForSelector('#maLessonList [data-hw-lesson]'); await p.waitForTimeout(800);
  const L = await p.evaluate(() => [...document.querySelectorAll('#maLessonList [data-lesson-row]')].filter(r => r.querySelector('.ll-lb') && !r.querySelector('.ll-none')).map(r => [...r.querySelectorAll('.ll-lb > .awp-t, .ll-lb .ll-gb > *:not(.ll-sup)')].map(e => e.textContent.trim()).join('|')));
  // 19 Dec (mockup 07 B): the shared row in three groups, TEACH · PRACTICE · HELP
  const ROW = /^Taught\|(PDF\|)?Slides\|Group\|(Fluency\|)?Print\|HW( \u00B7 coming)?\|(Extra( Practice)?( \u00B7 coming)?\|)?(Mastery( Practice)?( \u00B7 coming)?\|)?(Assign\|)?More resources$/u;   // u flag: the "·" of "HW · coming" (W3 Fixes)
  ok(ROW.test('Taught|PDF|Slides|Group|Print|HW \u00B7 coming|Extra Practice \u00B7 coming|Mastery \u00B7 coming|More resources'), 'the lesson-row pattern reads "HW · coming"');
  ok(L.length > 5 && L.every(x => ROW.test(x)), 'lesson rows: Taught | PDF | Slides | Group | Fluency | Print | HW | Extra Practice | Mastery Practice | More resources (Taught: the class Progress store, progress_store.js) ' + L[0]);
  const hw = await p.evaluate(() => { const a = document.querySelector('#maLessonList a[data-hw-lesson]'); return a ? a.getAttribute('href') : ''; });
  ok(/^lessons\/paper\/\?src=lessons%2Fpapers%2F.+homework-core\.json&print=sheet\.html$/.test(hw) && real(hw), 'HW opens the homework paper in the player ' + hw);
  ok(await p.evaluate(() => [...document.querySelectorAll('#maLessonList [data-hw-lesson]')].every(e => e.tagName === 'A' || /coming/.test(e.textContent))), 'a lesson without homework: HW coming');

  await noErr(p, 'parts rows'); await sideways(p, 'parts rows'); await ctx.close();
}

// the teacher's place (Tim, 4 Dec, "When a class falls behind"): Today follows the last lesson taught, per pathway
async function catchUp(b) {
  const SHOT = process.env.HOME_SHOTS;     // set to a folder to save the screenshots
  const DAY = POST['G3.OA.2'] + 'T08:00:00';      // the Multiplication and Division B post-assessment day
  let { ctx, p } = await withClass(b, CLASS, DAY);
  await home(p); await p.waitForSelector('#maToday [data-today=intervention] [data-track]', { timeout: 20000 }); await p.waitForTimeout(400);
  const seq = () => p.evaluate(() => new Promise(r => AwsajAssess.load('').then(as => { const c = AwsajHome.load(), S = AwsajHome.gradeSeq(c, as), P = AwsajHome.place(S, c.taught.grade, AwsajHome.when()); r({ S: S.map(e => ({ wk: e.wk, j: e.j, n: e.n, path: e.path, title: e.title })), next: P.next, cal: P.cal, lag: P.lag }); })));
  const card = () => p.evaluate(() => { const e = document.querySelector('#maToday [data-today=grade]'); return { title: e.querySelector('[data-today-title]').textContent, week: e.dataset.week, track: (e.querySelector('[data-track]') || {}).dataset || {}, trackText: (e.querySelector('[data-track]') || {}).textContent || '' }; });
  // on track: no mark yet, Today is the calendar lesson
  let s = await seq(), C = await card();
  ok(C.track.track === 'ontrack' && /On track with the calendar/.test(C.trackText) && C.title === s.S[s.cal].title && s.lag === 0, 'no mark: on track, Today is the calendar lesson ' + C.title);
  if (SHOT) await p.screenshot({ path: SHOT + '/6-on-track.png' });
  // Mark taught: Today moves to the next lesson; saved in My class and in the setup link
  await p.click('#maToday [data-today=grade] [data-act=taught]'); await p.waitForTimeout(300);
  C = await card(); let c = await store(p);
  ok(C.title === s.S[s.cal + 1].title && c.taught.grade && c.taught.grade.path === s.S[s.cal].path, 'Mark taught: Today is the next lesson ' + C.title);
  ok(C.track.track === 'ahead' && /1 lesson ahead of the calendar/.test(C.trackText), 'one lesson past the calendar: "1 lesson ahead" (no nagging) ' + C.trackText);
  ok(await p.evaluate(() => /&tg=W\d\d\.\d+\.\d+\.[a-z0-9-]+/.test(AwsajHome.toHash(AwsajHome.load()))), 'the mark is in the setup link (tg=)');
  ok(await p.evaluate(() => { const c = AwsajHome.load(), x = AwsajHome.fromHash(AwsajHome.toHash(c)); return JSON.stringify(x.taught) === JSON.stringify(c.taught); }), 'the setup link restores the mark');
  // 2 behind: the last lesson taught is two before the calendar's
  await p.evaluate(t => { const c = AwsajHome.load(); c.taught.grade = t; AwsajHome.save(c); }, (({ wk, j, n, path }) => ({ wk, j, n, path }))(s.S[s.cal - 3]));
  await p.waitForTimeout(300); C = await card(); s = await seq();
  ok(s.lag === 2 && C.track.track === 'behind' && /2 lessons behind the calendar/.test(C.trackText) && C.title === s.S[s.cal - 2].title, '2 behind: "2 lessons behind the calendar", Today is the next lesson to teach ' + C.title);
  const wkA = await p.evaluate(() => { const e = document.querySelector('#maWeekAssess'); return { wk: e.dataset.week, rows: [...e.querySelectorAll('[data-assess-row]')].map(r => ({ k: r.dataset.assessRow, due: !!r.dataset.due, text: r.innerText })) }; });
  ok(wkA.rows.some(r => r.due && /Unit post-assessment/.test(r.k) && /due/.test(r.text)), "the calendar's assessment shows as due " + JSON.stringify(wkA.rows.map(r => [r.k, r.due])));
  await p.click('#maToday [data-today=grade] [data-track=behind]'); await p.waitForSelector('[data-catchup=grade]'); await p.waitForTimeout(200);
  const K = await p.evaluate(() => { const e = document.querySelector('[data-catchup=grade]'); return { text: e.innerText, skip: [...e.querySelectorAll('[data-skip]')].map(x => x.textContent), sw: (e.querySelector('[data-act=switchpace]') || {}).dataset, jump: !!e.querySelector('[data-act=jump]') }; });
  const lite = await p.evaluate(back => new Promise(r => AwsajAssess.load('').then(as => { const c = AwsajHome.load(), L = AwsajHome.gradeSeq(c, as, 'Priority'); r(back.map(e => L.some(x => x.wk === e.wk && x.path === e.path && x.title === e.title))); })), s.S.slice(s.next, s.cal));
  ok(/Safe to combine or skip/.test(K.text) && K.skip.length === lite.filter(x => !x).length, `catch-up (a): the lessons Priority pacing leaves out (${K.skip.length}) ` + JSON.stringify(K.skip));
  ok(K.sw && K.sw.paceTo === 'Priority' && K.jump, 'catch-up (b) switch to Priority and (c) jump to the calendar lesson');
  ok(!/\btest\b|—|\brung\b/i.test(K.text), 'catch-up wording');
  if (SHOT) { await p.evaluate(() => scrollTo(0, document.querySelector('[data-today=grade]').getBoundingClientRect().top + scrollY - 120)); await p.waitForTimeout(150); await p.screenshot({ path: SHOT + '/6-two-behind-suggestions.png' }); }
  // (b) switch to Priority: the pacing changes for the class, the mark stays in place
  await p.click('[data-catchup=grade] [data-act=switchpace]'); await p.waitForTimeout(400);
  c = await store(p); s = await seq(); C = await card();
  ok(c.pace === 'Priority' && c.taught.grade && /Priority pacing/.test(await p.evaluate(() => document.querySelector('#maToday [data-today=grade]').innerText)), 'switched to Priority pacing; the mark kept');
  ok(s.lag >= 0 && s.lag <= 2, 'after the switch: ' + (s.lag ? s.lag + ' behind' : 'on track') + ' (' + C.trackText + ')');
  if (SHOT) { await p.evaluate(() => scrollTo(0, document.querySelector('[data-today=grade]').getBoundingClientRect().top + scrollY - 120)); await p.waitForTimeout(150); await p.screenshot({ path: SHOT + '/6-after-switch-priority.png' }); }
  // (c) jump to the calendar lesson
  await p.evaluate(t => { const c = AwsajHome.load(); c.pace = 'Standard'; c.taught.grade = t; AwsajHome.save(c); }, (({ wk, j, n, path }) => ({ wk, j, n, path }))((await seq()).S[0]));
  await p.waitForTimeout(300); s = await seq();
  await p.click('#maToday [data-today=grade] [data-track=behind]'); await p.click('[data-catchup=grade] [data-act=jump]'); await p.waitForTimeout(300);
  s = await seq(); C = await card();
  ok(s.lag === 0 && C.track.track === 'ontrack' && C.title === s.S[s.cal].title, 'Jump to the calendar lesson: on track again');
  // the intervention pathway keeps its own place
  const iv0 = await p.evaluate(() => document.querySelector('#maToday [data-today=intervention] [data-today-title]').textContent);
  await p.click('#maToday [data-today=intervention] [data-act=taught]'); await p.waitForTimeout(300);
  c = await store(p);
  ok(c.taught.iv && await p.evaluate(t => document.querySelector('#maToday [data-today=intervention] [data-today-title]').textContent !== t, iv0) && C.title === (await card()).title, 'intervention: its own mark; the grade level card does not move');
  await noErr(p, 'catch-up'); await sideways(p, 'catch-up'); await ctx.close();
  // Teach, then the lesson reaches its Exit part: marked taught when the teacher comes back
  ({ ctx, p } = await withClass(b, CLASS, DAY));
  await home(p); await p.waitForSelector('#maToday [data-today=grade] [data-act=teach]', { timeout: 20000 }); await p.waitForTimeout(300);
  const L0 = await p.evaluate(() => document.querySelector('#maToday [data-today=grade] [data-today-title]').textContent);
  await Promise.all([p.waitForURL(/\/lessons\/[^/]+\/(index\.html)?#slides/, { timeout: 20000 }), p.click('#maToday [data-today=grade] [data-act=teach]')]);
  await p.waitForTimeout(800);
  ok(/\/lessons\//.test(p.url()), 'Teach opens the lesson ' + p.url().replace(/^.*\/lessons/, 'lessons'));
  await home(p); await p.waitForSelector('#maToday [data-today=grade] [data-today-title]', { timeout: 20000 });
  const exitAt = await p.evaluate(() => new Promise(r => { const t = JSON.parse(localStorage.getItem('awsaj_teaching')); Promise.all([fetch('lessons/index.json').then(x => x.json()), fetch(t.path + 'index.html').then(x => x.text())]).then(([ix, html]) => {
    const id = ix.lessons.find(l => l.path === t.path).id; const secs = [...html.matchAll(/data-sec="([^"]+)"/g)].map(m => m[1]); r({ id, exit: secs.indexOf('Exit') }); }); }));
  await p.evaluate(x => localStorage.setItem('lesson:' + x.id + ':pos', String(x.exit - 1)), exitAt);
  await home(p); await p.waitForSelector('#maToday [data-today=grade] [data-today-title]'); await p.waitForTimeout(800);
  ok(!((await store(p)).taught || {}).grade && (await card()).title === L0, 'before the Exit part: not marked');
  await p.evaluate(x => localStorage.setItem('lesson:' + x.id + ':pos', String(x.exit)), exitAt);
  await home(p); await p.waitForSelector('#maToday [data-today=grade] [data-today-title]'); await p.waitForTimeout(800);
  c = await store(p); C = await card();
  ok(c.taught.grade && C.title !== L0, 'Teach and reaching the Exit part marks it taught; Today moves on (' + C.title + ')');
  await noErr(p, 'exit mark'); await ctx.close();
}

// the intervention group of a grade level class (Tim, 4 Dec, B2): one line, a dot per day, assessment day red
// the unit post-assessment days of Grade 3 on Standard, from the site's own calendar (the dates move when a lesson is added)
const CAL = (() => { global.window = global.window || {}; require('../../../../../home/calendar.js'); return window.AWSAJ_CAL; })();
const weekOf = d => Object.keys(CAL.weekDates).find(w => CAL.weekDates[w].start <= d && d <= CAL.weekDates[w].end);
const POST = { 'G3.OA.1': '2026-11-22', 'G3.OA.2': '2026-12-13' };   // checked against the calendar in groupLine

const QUIZDAY = '2026-11-26';
async function groupLine(b) {
  const SHOT = process.env.HOME_SHOTS;
  const G = Object.assign({}, CLASS, { iv: { strand: '' }, teach: 'group', ivg: { 'multiplication-division-operations': { lv: 'G2', pre: false } } });
  const read = p => p.evaluate(() => { const g = document.querySelector('#maGroup'); if (!g) return null;
    return { text: g.querySelector('.hm-gline').innerText, lag: +g.dataset.lag, unit: g.dataset.groupUnit, dots: [...g.querySelectorAll('[data-dot]')].map(d => d.dataset.dot + (d.classList.contains('d') ? 'd' : '') + (d.classList.contains('c') ? 'c' : '')), open: !!g.querySelector('[data-group-catchup]') }; });
  // on track: Sunday 15 November (one block per domain, 15 Dec: G3 Multiplication and Division B is W09-W12, assessment Tue 1 Dec). Before: Tuesday 20 October (Week 7; 3s and 4s times-tables added 13 Dec moved this unit 2 days), day 4 of the Grade 3 Multiplication and Division B unit (10 days; a Grade 2 level
  // group: 8 lesson days, then its assessment on the unit's 9th day, Sunday 17 January). L8 pacing lock, 13 Dec: this was
  // the Place Value unit (Sunday 6 December, day 4 of 6); that unit is now 3 lessons, too short for a level and its assessment
  let { ctx, p } = await withClass(b, G, '2026-11-29T08:00:00');
  await home(p); await p.waitForSelector('#maGroup', { timeout: 20000 }); await p.waitForTimeout(300);
  let R = await read(p);
  for (const [u, d] of Object.entries(POST)) ok(await p.evaluate(([u, d]) => AwsajWhen.calTests('G3', 'Standard', null, d).some(x => x.key === 'upost:' + u && x.cal === d), [u, d]), `the calendar gives the ${u} post-assessment on ${d}`);
  ok(R && /Grade 2 Intervention: day 4 of 8\. Assessment Thu 10 Dec\. Back with the class Sun 13 Dec\./.test(R.text), 'the one line: ' + (R && R.text));
  ok(R.unit === 'G3.OA.2' && R.dots.length === 8 && R.dots[7] === 'a' && R.dots.filter(d => /c/.test(d)).length === 1 && /c/.test(R.dots[3]), '8 day dots, today ringed, the assessment day last ' + R.dots.join(' '));
  ok(!/\brung\b|\btest\b|—/i.test(R.text), 'line wording');
  ok(await p.evaluate(() => { const g = document.querySelector('#maGroup').getBoundingClientRect(), t = document.querySelector('#maToday [data-today=grade]').getBoundingClientRect(); return g.bottom <= t.top && g.height < 130; }), 'a slim line above the Today card');
  ok(await p.evaluate(() => !!document.querySelector('#maToday [data-today=grade] [data-clip]')), "the lesson's paperclip on Today");
  if (SHOT) await p.screenshot({ path: SHOT + '/7-group-on-track.png' });
  // behind: the group has done 1 day; today is day 4
  await p.evaluate(() => { const c = AwsajHome.load(); c.ivg['multiplication-division-operations'].unit = 'G3.OA.2'; c.ivg['multiplication-division-operations'].done = 1; AwsajHome.save(c); }); await p.waitForTimeout(300);
  R = await read(p);
  ok(R.lag === 2 && /day 2 of 8/.test(R.text) && /2 days behind/.test(R.text), 'behind: "2 days behind" ' + R.text);
  await p.click('#maGroup [data-act=groupbehind]'); await p.waitForSelector('[data-group-catchup]');
  const sug = await p.evaluate(() => document.querySelector('[data-group-catchup]').innerText);
  ok(/To catch up:/.test(sug) && /in one day|optional/.test(sug) && /Do that/.test(sug) && /Levels:/.test(sug), 'one suggestion, Do that, the levels ' + sug.replace(/\n/g, ' | '));
  if (SHOT) { await p.evaluate(() => scrollTo(0, document.querySelector('#maGroup').getBoundingClientRect().top + scrollY - 160)); await p.waitForTimeout(150); await p.screenshot({ path: SHOT + '/7-group-behind-tapped.png' }); }
  await p.click('[data-group-catchup] [data-act=groupdo]'); await p.waitForTimeout(300);
  R = await read(p); ok(R.lag === 1, 'Do that: one day caught up ' + R.text);
  // Move up now: the next level, the plan works out again
  await p.click('#maGroup [data-act=groupbehind]'); await p.click('[data-group-catchup] [data-act=moveup]'); await p.waitForTimeout(300);
  R = await read(p); const c1 = await store(p);
  ok(c1.ivg['multiplication-division-operations'].now === 'G3' && R && /back with the class for this unit/.test(R.text) && !(R.dots || []).length, 'Move up from Grade 2 Intervention in a G3 class: "Back with the class now" ' + (R && R.text));
  // Group lesson done, prerequisite switch, setup link
  await p.evaluate(() => { const c = AwsajHome.load(); c.ivg['multiplication-division-operations'] = { lv: 'K', pre: true }; AwsajHome.save(c); }); await p.waitForTimeout(300);
  R = await read(p); ok(R && /Kindergarten Intervention/.test(R.text), 'start level Kindergarten (in this unit day 4 is a Kindergarten level day): ' + R.text);
  ok(await p.evaluate(() => /&teach=group&ivg=multiplication-division-operations:K:1/.test(AwsajHome.toHash(AwsajHome.load()))), 'teach and the group start levels are in the setup link');
  await p.click('#maGroup [data-act=groupdone]'); await p.waitForTimeout(200);
  ok((await store(p)).ivg['multiplication-division-operations'].done === 4, 'Group lesson done counts the day');
  // My class: I teach; per strand start level and prerequisite lessons
  await p.click('#maToday [data-act=setup]'); await p.waitForSelector('#maSetup [data-teach=group]');
  const M = await p.evaluate(() => ({ rows: document.querySelectorAll('#maSetup [data-ivg]').length, opts: [...document.querySelectorAll('#maSetup [data-ivg-lv="addition-subtraction"] option')].map(o => o.textContent), pre: !!document.querySelector('#maSetup [data-ivg-pre="multiplication-division-operations"]') }));
  ok(M.rows === 8 && M.opts.join('|') === 'Grade level|PK4 Intervention|Kindergarten Intervention|Grade 1 Intervention|Grade 2 Intervention' && M.pre, 'My class: 8 strands, start levels below the class grade, the prerequisite switch ' + M.opts.join(', '));
  if (SHOT) { await p.evaluate(() => document.querySelector('#maSetup [data-ivg]').scrollIntoView({ block: 'center' })); await p.screenshot({ path: SHOT + '/7-my-class-group.png' }); }
  await p.click('#maSetup [data-teach=grade]'); await p.click('#maSetup [data-close]'); await p.waitForTimeout(300);
  ok(!(await p.$('#maGroup')), 'Grade level only: no group line');
  await noErr(p, 'group'); await sideways(p, 'group'); await ctx.close();
  // the assessment day
  ({ ctx, p } = await withClass(b, G, '2026-12-10T08:00:00'));
  await home(p); await p.waitForSelector('#maGroup', { timeout: 20000 }); await p.waitForTimeout(300);
  R = await read(p);
  ok(/day 8 of 8/.test(R.text) && /c/.test(R.dots[7]) && /^a/.test(R.dots[7]), 'Thu 10 Dec: day 8, the assessment day ' + R.text);
  if (SHOT) await p.screenshot({ path: SHOT + '/7-group-assessment-day.png' });
  await noErr(p, 'group day 6'); await ctx.close();
}

// a day that is only for an assessment (Sun 22 Nov 2026, Grade 3's unit assessment): Home names it, its button opens ITS paper,
// and the next lesson comes after it; My Teaching shows the same assessment and the same next lesson
async function assessDay(b) {
  const G = o => Object.assign({ id: 'g1', name: 'Lions', color: '#E86A5C', path: 'grade', grade: 'G3', pace: 'Standard', strand: '', start: '', follow: 'G3', since: '2026-09-06', dom: '', marks: {}, given: {}, moved: {}, keep: {}, stop: {}, ok: {} }, o);
  for (const [n, groups] of [['class with no groups', null], ['grade level group', [G()]]]) {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 900 } });
    await ctx.addInitScript(g => { if (!/^http/.test(location.href)) return; window.AWSAJ_TODAY = '2026-11-22'; if (localStorage.getItem('__i')) return; localStorage.setItem('__i', 1);
      if (g) localStorage.setItem('awsaj_my_teaching_v1', JSON.stringify({ v: 1, name: 'T', grades: ['G3'], groups: g })); else localStorage.setItem('awsaj_class', JSON.stringify({ grade: 'G3', grades: ['G3'], pace: 'Standard' })); }, groups);
    const p = await ctx.newPage(); p.errs = []; p.on('pageerror', e => p.errs.push(e.message));
    await p.clock.setFixedTime(new Date(POST['G3.OA.1'] + 'T08:00:00')); await p.goto(BASE + 'index.html'); await p.waitForSelector('#hm2Row .hm2-rc a[data-hm2-paper]', { timeout: 15000 }).catch(() => { });
    const R = await p.evaluate(() => { const c = document.querySelector('#hm2Row .hm2-rc'), a = c && c.querySelector('a[data-hm2-paper]'); return { t: c ? c.innerText.replace(/\s+/g, ' ') : '', href: a ? a.getAttribute('href') : '', all: c ? [...c.querySelectorAll('.hm2-rnxt > b')].every(e => e.clientWidth > 80) : false }; });
    ok(/End of unit assessment/.test(R.t) && /\(today\)/.test(R.t) && /Next lesson \w+ \d+ Nov: /.test(R.t), n + ': Home names the assessment, then the next lesson: ' + R.t);
    ok(/multiplication-and-division-a\/standard-post\.pdf$/.test(R.href) && require('fs').existsSync(require('path').join(__dirname, '../../../../..', R.href)), n + ': the button opens that assessment ' + R.href);
    ok(R.all, n + ': the next assessment\'s name can be read');
    await p.click('#hm2Row [data-act=opengroups]'); await p.waitForSelector('[data-hm2-today]');
    const K = await p.evaluate(() => { const e = document.querySelector('[data-hm2-today]'), a = e.querySelector('[data-hm2-testpaper]'); return { t: e.innerText.replace(/\s+/g, ' '), href: a ? a.getAttribute('href') : '' }; });
    ok(/End of unit assessment/.test(K.t) && K.href === R.href && /Next lesson/.test(K.t), n + ': the full card, the same ' + JSON.stringify(K));
    if (groups) { await p.evaluate(() => AwsajHome.go({ p: 'track' })); await p.waitForSelector('[data-mt-today]');
      const M = await p.evaluate(() => { const e = document.querySelector('[data-mt-today]'); return { t: e.innerText.replace(/\s+/g, ' '), h: [...e.querySelectorAll('a[href]')].map(a => a.getAttribute('href')) }; }), nl = (R.t.match(/Next lesson \w+ \d+ Nov: [^·]{8}/) || ['?'])[0];
      ok(/End of unit assessment/.test(M.t) && M.h.includes(R.href) && M.t.includes(nl), 'My Teaching: the same assessment and next lesson: ' + nl + ' / ' + M.t); }
    await noErr(p, 'assessment day, ' + n); await ctx.close();
  }
}


// Stations (Tim, 5 Dec: mockup A, 45-minute rotation, a working timer, the 3-step independent flow)
async function stations(b) {
  const SHOT = process.env.HOME_SHOTS;
  const fs = require('fs'), path = require('path'), ROOT = path.join(__dirname, '../../../../..');
  let { ctx, p } = await withClass(b, Object.assign({}, CLASS, { grade: 'G2', iv: { strand: '' } }));
  await p.clock.install({ time: new Date('2026-12-08T08:00:00') });
  await p.goto(BASE + 'index.html#stations=lessons/g2-add-two-numbers-across-a-10/'); await p.waitForSelector('#maStations [data-station=I] [data-sx-flow]', { timeout: 20000 });
  await p.clock.runFor(1500);
  const S = await p.evaluate(() => { const st = k => { const e = document.querySelector(`#maStations [data-station=${k}]`); return { text: e.innerText, mats: [...e.querySelectorAll('[data-sx-mat]')].map(x => [x.dataset.sxMat, x.getAttribute('href') || (x.tagName === 'BUTTON' ? 'button' : '')]) }; };
    return { L: st('L'), S: st('S'), I: st('I'), rows: [...document.querySelectorAll('#maStations .sx-rot tbody tr')].map(r => [...r.querySelectorAll('td:not(.g)')].map(td => td.textContent)), mins: [...document.querySelectorAll('#maStations [data-sx-min]')].map(x => x.textContent + (x.getAttribute('aria-pressed') === 'true' ? '*' : '')),
      flow: [...document.querySelectorAll('#maStations [data-sx-flow] strong')].map(x => x.textContent), time: document.querySelector('.sx-time').textContent }; });
  ok(/1 · LESSON · TEACHER/i.test(S.L.text) && /Add two numbers \(across a 10\)/.test(S.L.text) && /New learning: only at this table/.test(S.L.text), 'station 1: Lesson, the teacher, today\'s lesson');
  ok(/SMALL GROUP INSTRUCTION · INSTRUCTIONAL ASSISTANT/i.test(S.S.text) && /Subtract two numbers \(no exchange\)/.test(S.S.text), 'station 2: Small group instruction, the instructional assistant, the lesson before it on the pacing');
  ok(/INDEPENDENT PRACTICE · ON THEIR OWN/i.test(S.I.text) && /Warm-up and fluency/.test(S.I.text), 'station 3: Independent practice, default work: warm-up and fluency');
  ok(['L', 'S', 'I'].every(k => /SCRIPT/i.test(S[k].text) && /ROUTINE/i.test(S[k].text) && /“[^”]{5,}”/.test(S[k].text)), 'each station has a script with real words and a routine');
  ok(!/carry the 1|borrow/i.test(S.L.text), 'the script leaves out the words the guide says to avoid');
  ok(S.flow.join('|') === '1. Get it|2. Answer|3. Check', 'independent flow: the same 3 steps (get it, answer, check) ' + S.flow.join(', '));
  ok(S.mins.join() === '1,3,5,10,13*,15,18,20,30,45' && S.time === '13:00', 'minutes 1 to 45 (Tim 11 Dec), 13 for 3 groups ' + S.mins.join());
  ok(S.rows.length === 3 && S.rows.every(r => r.length === 3) && S.rows.map(r => r[0]).sort().join() === 'Independent practice,Lesson,Small group instruction', '3 groups: each group meets each station once ' + JSON.stringify(S.rows));
  const real = h => { const m = /^lessons\/paper\/\?src=([^&]+)/.exec(h); return m ? fs.existsSync(path.join(ROOT, decodeURIComponent(m[1]))) : fs.existsSync(path.join(ROOT, h.split('#')[0], /\/$/.test(h.split('#')[0]) ? 'index.html' : '')); };
  const links = [].concat(S.L.mats, S.S.mats, S.I.mats).filter(([, h]) => h && h !== 'button');
  ok(links.length >= 7 && links.every(([, h]) => real(h)), 'every material link opens a real file ' + links.length);
  ok(!/\btest\b|\bTA\b|—/i.test(S.L.text + S.S.text + S.I.text), 'wording: no "test", "TA" or em dashes');
  if (SHOT) await p.screenshot({ path: SHOT + '/8-stations.png' });
  // the timer: Start counts down; at 0 "Time is up", and the rotation moves to round 2
  await p.click('#maStations [data-sx-act=start]'); await p.clock.runFor(61000);
  ok(await p.evaluate(() => /^12:0\d$|^11:5\d$/.test(document.querySelector('.sx-time').textContent)), 'Start counts down ' + await p.evaluate(() => document.querySelector('.sx-time').textContent));
  await p.clock.runFor(13 * 60000);
  const up = await p.evaluate(() => ({ t: document.querySelector('.sx-time').textContent, c: document.querySelector('[data-sx-clock]').dataset.sxClock, r: document.querySelector('.sx-rot').dataset.sxRound, now: [...document.querySelectorAll('.sx-rot th.now')].map(x => x.textContent) }));
  ok(up.c === 'up' && /Time is up/.test(up.t) && up.r === '1' && /Round 2/.test(up.now[0] || ''), 'time up: shown clearly, the rotation moves to round 2 ' + JSON.stringify(up));
  if (SHOT) { await p.evaluate(() => document.querySelector('.sx-under').scrollIntoView({ block: 'end' })); await p.screenshot({ path: SHOT + '/8-stations-time-up.png' }); }
  await p.click('#maStations [data-sx-act=start]'); await p.clock.runFor(2000);
  ok(await p.evaluate(() => document.querySelector('[data-sx-clock]').dataset.sxClock === 'run'), 'Start round 2 runs again');
  // 2 groups: 20 minutes, Lesson and Independent practice only
  await p.click('#maStations [data-sx-groups="2"]'); await p.clock.runFor(300);
  const two = await p.evaluate(() => ({ rows: [...document.querySelectorAll('#maStations .sx-rot tbody tr')].map(r => [...r.querySelectorAll('td:not(.g)')].map(td => td.textContent)), mins: [...document.querySelectorAll('#maStations [data-sx-min]')].map(x => x.textContent + (x.getAttribute('aria-pressed') === 'true' ? '*' : '')), t: document.querySelector('.sx-time').textContent }));
  ok(two.rows.length === 2 && two.rows.every(r => r.length === 2 && !r.includes('Small group instruction')) && two.mins.includes('20*') && two.t === '20:00', '2 groups: 2 x 20 minutes, no small group station ' + JSON.stringify(two));
  // independent work options
  for (const [w, re] of [['sheet', /Lesson sheet/], ['homework', /Homework/], ['ixl', /IXL/]]) { await p.click(`#maStations [data-sx-work=${w}]`); await p.clock.runFor(200);
    ok(await p.evaluate(r => new RegExp(r).test(document.querySelector('#maStations [data-station=I] h3').textContent), re.source), 'independent work option: ' + w); }
  ok(await p.evaluate(() => JSON.parse(localStorage.getItem('awsaj_stations')).work === 'ixl'), 'the choices are kept on this device');
  await p.keyboard.press('Escape'); await p.clock.runFor(200);
  ok(!(await p.$('#maStations')), 'Escape closes Stations');
  await noErr(p, 'stations'); await ctx.close();
  // from Today: the Stations button
  ({ ctx, p } = await withClass(b, Object.assign({}, CLASS, { grade: 'G2', iv: { strand: '' } }), '2026-12-08T08:00:00'));
  await home(p); await p.waitForSelector('#maToday [data-act=stations]', { timeout: 20000 });
  await p.click('#maToday [data-act=stations]'); await p.waitForSelector('#maStations [data-station=L]', { timeout: 20000 });
  ok(await p.evaluate(() => document.querySelector('#maStations [data-station=L] h3').textContent.includes(document.querySelector('#maToday [data-today=grade] [data-today-title]').textContent)), 'Today: Stations opens for today\'s lesson');
  // the fluency page (back of the independent paper): 40 facts and an answer card
  const [fw] = await Promise.all([ctx.waitForEvent('page'), p.click('#maStations [data-sx-mat=back]')]);
  await fw.waitForSelector('.pg .it', { timeout: 20000 });
  const F = await fw.evaluate(() => ({ pages: document.querySelectorAll('.pg').length, items: document.querySelector('.pg').querySelectorAll('.it').length, key: [...document.querySelectorAll('.pg.key .d')].some(d => d.textContent.trim()) }));
  ok(F.pages === 2 && F.items >= 30 && F.key, 'fluency back page: a full page of facts and an answer card ' + JSON.stringify(F));
  await noErr(p, 'stations today'); await ctx.close();
}

(async () => {
  const b = await chromium.launch(); const t0 = Date.now();
  const only = process.env.ONLY, run = async (n, f) => { if (only && !only.split(',').includes(n)) return; try { await f(b); } catch (e) { ok(false, n + ' crashed: ' + e.message); } };   // ONLY=today,stations runs those parts
  for (const f of [stations, groupLine, catchUp, teachParts, setup, today, assessments, printPack, assessDay]) await run(f.name, f);
  await b.close();
  console.log(`\nhome_test: ${pass} passed, ${fail} failed (${Math.round((Date.now() - t0) / 1000)} s)`);
  process.exit(fail ? 1 : 0);
})();
