// home_test.js: the home app's My class, Today, This week, assessments and print pack (home/home.js; Simplify 1, 4, 5, 10).
// Usage: serve the repo root (python3 -m http.server 8977), then: node home_test.js 8977
const { chromium } = require('playwright');
const PORT = process.argv[2] || '8977', BASE = `http://localhost:${PORT}/`;
let pass = 0, fail = 0;
const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };

async function open(b, W, H) {
  const ctx = await b.newContext({ viewport: { width: W || 1366, height: H || 768 } });
  const p = await ctx.newPage(); p.errs = [];
  p.on('pageerror', e => p.errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/favicon|Failed to load resource/.test(m.text())) p.errs.push(m.text()); });
  return { ctx, p };
}
async function home(p, url) { await p.goto(url || BASE + 'index.html'); await p.waitForSelector('#maTop', { timeout: 15000 }); await p.waitForSelector('#maClass', { timeout: 15000 }); await p.waitForTimeout(400); }
const store = p => p.evaluate(() => { try { return JSON.parse(localStorage.getItem('awsaj_class') || 'null'); } catch (e) { return null; } });
async function noErr(p, L) { ok(!p.errs.length, `${L}: console errors ${p.errs.join(' | ').slice(0, 300)}`); p.errs.length = 0; }
async function sideways(p, L) { ok(await p.evaluate(() => document.documentElement.scrollWidth - innerWidth <= 1), `${L}: no sideways scroll`); }

async function setup(b) {
  let { ctx, p } = await open(b);
  await home(p);
  // no setup yet: a short setup card first
  ok(await p.evaluate(() => document.querySelector('#maClass').dataset.class === 'none' && /Set up my class/.test(document.querySelector('#maClass').innerText)), 'no setup: the setup card shows');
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
  let c = await store(p);
  ok(c && c.grade === 'G3' && c.pace === 'Priority' && c.iv.strand === 'counting-place-value' && c.iv.rung === 'G1' && c.iv.pace === 'Essential' && /^W\d\d$/.test(c.iv.start) && c.assess.ccss === false && c.assess.quiz === true, 'saved on the device as it changes ' + JSON.stringify(c));
  ok(await p.evaluate(() => localStorage.getItem('awsajAssess:pace') === 'Priority'), 'the lesson list pacing key follows the class');
  await p.click('#maSetup [data-act=copysetup]'); await p.waitForSelector('#maSetup .hm-link');
  const link = await p.evaluate(() => document.querySelector('#maSetup .hm-link').value);
  ok(/#setup&grade=G3&pace=Priority&strand=counting-place-value&rung=G1&ivpace=Essential&start=W\d\d&assess=strand,unit,intervention,quiz$/.test(link), 'setup link ' + link);
  ok(!/SAMPLE|name=|student/i.test(link), 'the setup link holds no student data');
  await p.click('#maSetup [data-act=setupdone]'); await p.waitForTimeout(300);
  ok(!(await p.$('#maSetup')), 'Done closes My class');
  ok(await p.evaluate(() => document.querySelector('#maClass').dataset.class === 'G3'), 'home shows the class after setup');
  await noErr(p, 'setup'); await sideways(p, 'setup');
  // the lesson list: the class's pacing on a chip, no pacing tabs
  await p.click('#maTiles [data-tile=G3]'); await p.waitForSelector('#maUnits'); await p.waitForTimeout(600);
  const chip = await p.evaluate(() => { const e = document.querySelector('#maLessonList .hm-pacechip'); return e ? { pace: e.dataset.pace, text: e.innerText, rows: document.querySelectorAll('#maLessonList [data-lesson-row]').length } : null; });
  ok(chip && chip.pace === 'Priority' && /pacing: Priority/.test(chip.text) && /change/.test(chip.text), 'lesson list: pacing chip ' + JSON.stringify(chip));
  ok(!(await p.$('#maLessonList [data-pace-btn], #maLessonList [role=tablist]')), 'lesson list: the pacing tabs are gone');
  await p.click('#maLessonList [data-pace-change]'); await p.waitForSelector('#maSetup');
  await p.click('#maSetup [data-gl-pace=Essential]'); await p.click('#maSetup [data-close]'); await p.waitForTimeout(300);
  ok(await p.evaluate(() => document.querySelector('#maLessonList .hm-pacechip').dataset.pace === 'Essential'), 'chip "change" changes the pacing at once');
  c = await store(p); ok(c && c.pace === 'Essential', 'and saves it in My class');
  await noErr(p, 'lesson list');
  await ctx.close();
  // another device: the link restores the setup
  ({ ctx, p } = await open(b));
  await home(p, link);
  c = await store(p);
  ok(c && c.grade === 'G3' && c.pace === 'Priority' && c.iv.rung === 'G1' && c.assess.ccss === false, 'link restores the setup on a new device');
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
  await noErr(p, 'link'); await ctx.close();
}

const CLASS = { grade: 'G3', pace: 'Standard', iv: { strand: 'counting-place-value', rung: 'G1', pace: 'Standard', start: 'W12' }, assess: { strand: true, unit: true, intervention: true, quiz: true, ccss: true } };
async function withClass(b, cls, when) {
  const r = await open(b);
  if (when) await r.p.clock.setFixedTime(new Date(when));
  await r.ctx.addInitScript(c => { try { if (!sessionStorage.getItem('hmInit')) { localStorage.clear(); localStorage.setItem('awsaj_class', JSON.stringify(c)); sessionStorage.setItem('hmInit', '1'); } } catch (e) { } }, cls);
  return r;
}
async function today(b) {
  // Tuesday 8 December 2026: Week 13, the third school day (Sunday is day 1)
  let { ctx, p } = await withClass(b, CLASS, '2026-12-08T08:00:00');
  await home(p); await p.waitForSelector('#maToday [data-today=intervention]', { timeout: 15000 }); await p.waitForTimeout(300);
  const T = await p.evaluate(() => {
    const card = id => { const e = document.querySelector(`#maToday [data-today=${id}]`); if (!e) return null; const t = e.querySelector('[data-act=teach]');
      return { wk: e.dataset.week, title: (e.querySelector('[data-today-title]') || {}).textContent, teach: t ? { href: t.getAttribute('href'), h: t.getBoundingClientRect().height, w: t.getBoundingClientRect().width, b: t.getBoundingClientRect().bottom } : null,
        week: [...e.querySelectorAll('[data-week-lesson]')].map(x => ({ t: x.title, on: x.getAttribute('aria-pressed') === 'true', today: /today/.test(x.textContent) })), text: e.innerText }; };
    const w = AwsajHome.when(), as = null;
    return { head: document.querySelector('#maToday .hm-head').innerText, w, grade: card('grade'), iv: card('intervention'), teachN: document.querySelectorAll('#maToday [data-act=teach]').length };
  });
  ok(T.w.wk === 'W13' && T.w.inWeek && T.w.day === 2, 'Tue 8 Dec is W13, day 3 ' + JSON.stringify(T.w));
  ok(/Today · Tuesday 8 December · Week 13/.test(T.head) && /Grade 3/.test(T.head) && /Standard pacing/.test(T.head), 'Today heading: date, week, class ' + T.head.replace(/\n/g, ' '));
  const exp = await p.evaluate(() => { const W = AwsajHome.when(); return new Promise(r => AwsajAssess.load('').then(as => { const l = AwsajHome.gradeWeek(AwsajHome.load(), W, as); r({ titles: l.map(x => x.title), i: AwsajHome.dayLesson(l.length, W) }); })); });
  ok(T.grade && T.grade.wk === 'W13' && T.grade.week.map(x => x.t).join('|') === exp.titles.join('|'), 'This week (grade): the W13 lessons on Standard, in order ' + exp.titles.join(', '));
  ok(exp.titles.length >= 3 && T.grade.title === exp.titles[exp.i] && T.grade.week[exp.i].on && T.grade.week[exp.i].today, `Today (grade): lesson ${exp.i + 1} of ${exp.titles.length} (${T.grade.title})`);
  ok(T.grade.teach && T.grade.teach.h >= 60 && T.grade.teach.w >= 180 && /^lessons\/[^/]+\/#slides$/.test(T.grade.teach.href), 'one big Teach button to the slides ' + JSON.stringify(T.grade.teach));
  ok(T.grade.teach.b <= 768, 'Teach is on the first screen');
  ok(T.grade.teach && require('fs').existsSync(require('path').join(__dirname, '../../../../..', T.grade.teach.href.split('#')[0], 'index.html')), 'Teach opens a real lesson');
  ok(/Choose another lesson/.test(T.grade.text), '"Choose another lesson" is there');
  ok(T.iv && T.iv.week.length === 2 && /Rung week 2 of/.test(T.iv.text) && /Grade 1 rung/.test(T.iv.text), 'Intervention: rung week 2 (started W12), 2 lessons ' + JSON.stringify(T.iv && T.iv.week.map(x => x.t)));
  ok(T.iv && T.iv.teach && /^lessons\/g1-/.test(T.iv.teach.href), 'Intervention Teach opens a Grade 1 rung lesson ' + (T.iv.teach || {}).href);
  ok(!/\btest\b|\u2014/i.test(T.grade.text + T.iv.text), 'Today wording: no "test", no em dashes');
  // a lesson picked from This week stays on the card
  await p.click('#maToday [data-today=grade] [data-week-lesson="0"]'); await p.waitForTimeout(150);
  ok(await p.evaluate(t => document.querySelector('#maToday [data-today=grade] [data-today-title]').textContent === t, exp.titles[0]), 'picking a This week lesson puts it on the Today card');
  await p.reload(); await p.waitForSelector('#maToday [data-today=grade] [data-today-title]'); await p.waitForTimeout(300);
  ok(await p.evaluate(t => document.querySelector('#maToday [data-today=grade] [data-today-title]').textContent === t, exp.titles[0]), 'and stays there after a reload');
  // Choose another lesson: the class's grade, on its lessons
  await p.click('#maToday [data-today=grade] [data-act=choose]'); await p.waitForSelector('#maUnits'); await p.waitForTimeout(300);
  ok(await p.evaluate(() => document.querySelector('[data-grade-lessons]').dataset.gradeLessons === 'G3'), '"Choose another lesson" opens Grade 3 lessons');
  await noErr(p, 'today'); await sideways(p, 'today'); await ctx.close();
  // a weekend: the week ahead, its first lesson
  ({ ctx, p } = await withClass(b, Object.assign({}, CLASS, { iv: { strand: '' } }), '2026-12-04T08:00:00'));
  await home(p); await p.waitForSelector('#maToday [data-today=grade] [data-today-title]', { timeout: 15000 });
  ok(await p.evaluate(() => /This week starts Sunday 6 December · Week 13/.test(document.querySelector('#maToday').innerText) && !document.querySelector('#maToday [data-today=intervention]')), 'Friday: "This week starts Sunday 6 December"; no intervention card without a strand');
  ok(await p.evaluate(() => document.querySelector('#maToday [data-week-lesson="0"]').getAttribute('aria-pressed') === 'true'), 'Friday: the first lesson of the week');
  await noErr(p, 'weekend'); await ctx.close();
  // narrow screen
  ({ ctx, p } = await withClass(b, CLASS, '2026-12-08T08:00:00')); await p.setViewportSize({ width: 390, height: 844 });
  await home(p); await p.waitForSelector('#maToday [data-today=intervention]', { timeout: 15000 });
  await sideways(p, 'today 390'); await noErr(p, 'today 390'); await ctx.close();
}

(async () => {
  const b = await chromium.launch(); const t0 = Date.now();
  try { await setup(b); } catch (e) { ok(false, 'crashed: ' + e.message); }
  try { await today(b); } catch (e) { ok(false, 'today crashed: ' + e.message); }
  await b.close();
  console.log(`\nhome_test: ${pass} passed, ${fail} failed (${Math.round((Date.now() - t0) / 1000)} s)`);
  process.exit(fail ? 1 : 0);
})();
