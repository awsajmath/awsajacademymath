// Home's glowing groups row (Tim, 22 Dec, mockup B): both pathways and the row on the first screen with no scrolling, "Lesson" opens a
// pop-up with the lesson's full row and a link to its place in Lessons, "Open all groups" and back.
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/home_row_test.js PORT
'use strict';
require('./teacher_view.js');
const { chromium } = require('playwright');
const PORT = process.argv[2] || '8741', BASE = `http://127.0.0.1:${PORT}/`;
let pass = 0, fail = 0;
const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
const G = o => Object.assign({ since: '2026-12-20', pace: 'Standard' }, o);
const MT = { v: 1, name: 'Ms Noor', grades: ['G2', 'G3'], groups: [G({ id: 'gT', name: 'Tigers', path: 'grade', grade: 'G3' }), G({ id: 'gE', name: 'Eagles', path: 'grade', grade: 'G2' }),
  G({ id: 'gF', name: 'Falcons', path: 'iv', strand: 'multiplication-division-operations', start: 'G2', follow: 'G3', way: 'short', ok: { 'd:1': 1 }, given: { 'strand:multiplication-division-operations:d:1': 'g' } })] };   // Form A is given and its start grade is chosen (ok), so the next step is a lesson (audit #42)
async function open(b, w, h, ls, day) {
  const ctx = await b.newContext({ viewport: { width: w, height: h } });
  await ctx.addInitScript(([ls, day]) => { window.AWSAJ_TODAY = day; if (!sessionStorage.getItem('ri')) { localStorage.clear(); for (const k in ls) localStorage.setItem(k, JSON.stringify(ls[k])); sessionStorage.setItem('ri', '1'); } }, [ls, day || '2027-01-05']);
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  const p = await ctx.newPage(); p.errs = []; p.on('pageerror', e => p.errs.push(e.message));
  await p.goto(BASE + 'index.html'); await p.waitForSelector('#hm2Row:not(.wait)', { timeout: 30000 }); await p.waitForSelector('#maStrands [data-strand]'); await p.waitForTimeout(400);
  return p;
}
(async () => {
  const b = await chromium.launch();
  const states = [['groups', { awsaj_my_teaching_v1: MT }], ['class only', { awsaj_class: { grade: 'G3', pace: 'Standard', name: 'Ms Old' } }], ['new teacher', {}]];
  await Promise.all([[1440, 760], [1366, 650], [1280, 640], [1920, 950]].map(async ([w, h]) => { for (const [n, ls] of states) {
    const p = await open(b, w, h, ls);
    const r = await p.evaluate(() => { const q = s => document.querySelector(s).getBoundingClientRect(); return { row: q('#hm2Row').top, iv: q('#hm2Iv').bottom, vh: innerHeight, y: scrollY, wide: document.documentElement.scrollWidth > innerWidth }; });
    ok(r.row > 0 && r.iv <= r.vh && !r.y && !r.wide, `${n} ${w}x${h}: the row and both pathways fit the first screen ${JSON.stringify(r)}`);
    ok(!p.errs.length, `${n} ${w}x${h}: errors ${p.errs}`); await p.context().close();
  } }));
  const p = await open(b, 1440, 760, { awsaj_my_teaching_v1: MT });
  // S06 A + S07 A (23 Dec): one name "Your groups"; each row's next assessment; an Intervention group's strand + start grade on its colour
  const RW = await p.evaluate(() => { const r = document.querySelector('#hm2Row'), f = r.querySelector('[data-hm2-rc=gF] .hm2-rn');
    return { head: r.querySelector('.hm2-rh>b').textContent, btn: r.querySelector('[data-act=opengroups]').textContent, nx: [...r.querySelectorAll('[data-hm2-rnx]')].map(e => e.textContent),
      str: (f.querySelector('[data-hm2-rstr]') || {}).textContent, tip: f.title, bg: getComputedStyle(f).backgroundColor }; });
  ok(RW.head === 'Your groups' && /^Open Your groups/.test(RW.btn), 'S06: the strip and its button say "Your groups": ' + RW.head + ' / ' + RW.btn);
  ok(RW.nx.length === 2 && RW.nx.every(t => /^Next assessment:(Required|Suggested).+·\w{3} \d{1,2} \w{3}/.test(t)), 'S06: each row on a lesson day has "Next assessment: TAG name · day": ' + RW.nx.join(' | '));
  ok(RW.str === '\u00d7 \u00f7 from Grade 2' && /Falcons · Intervention · Multiplication and Division, from Grade 2/.test(RW.tip) && RW.bg === 'rgb(139, 127, 192)', 'S07: Falcons shows "× ÷ from Grade 2" on the strand colour, the full name in the tip: ' + JSON.stringify(RW));
  ok(await p.evaluate(() => { const e = document.querySelector('#maBanner .aw-rule span'); return /Required: the strand assessment/.test(e.innerText) && getComputedStyle(e).color === 'rgb(246, 238, 220)' && getComputedStyle(document.querySelector('#maBanner')).backgroundColor === 'rgba(0, 0, 0, 0)'; }), 'the rule reads light on the black heading');
  // audit #11: Tue 5 Jan is Falcons' strand retest: its name once, Required, the paper on the button, then the next lesson
  const AD = await p.evaluate(() => { const c = document.querySelector('[data-hm2-rc=gF]'); return { t: c.querySelector('.hm2-rl').innerText.replace(/\s+/g, ' '), pap: !!c.querySelector('a[data-hm2-paper][href$=".pdf"]'), les: !!c.querySelector('[data-hm2-lessonbtn]') }; });
  ok(/^Give the strand retest \(Form B\): Multiplication and Division Required · Tue 5 Jan \(today\) Next: .+ · \w{3} \d{1,2} Jan$/.test(AD.t) && (AD.t.match(/retest/g) || []).length === 1 && AD.pap && !AD.les, 'an assessment day: its name once, Required, Paper, next lesson: ' + JSON.stringify(AD));
  await p.click('[data-hm2-lessonbtn=gT]'); await p.waitForSelector('.hm2-lpop');
  const title = await p.textContent('.hm2-lpop .pwl-ph b');
  ok(await p.evaluate(() => { const e = document.querySelector('.hm2-lpop'), r = e.getBoundingClientRect(); return ['[data-sheet-lesson]', '[data-open-lesson]', '[data-more-res]', '[data-mt-do=t]', '[data-hm2-golesson]'].every(s => e.querySelector(s)) && r.left >= 0 && r.right <= innerWidth && r.bottom <= innerHeight; }), 'Lesson: the pop-up has the full row, Taught | Skip and the link, on the screen');
  await p.click('.hm2-lpop [data-mt-do=t]'); await p.waitForTimeout(300);
  ok(await p.evaluate(() => { const s = JSON.parse(localStorage.getItem('awsaj_my_teaching_v1')).groups[0].marks; return Object.keys(s).length === 1 && !!document.querySelector('.hm2-lpop [data-mt-state=t]'); }), 'Taught in the pop-up is saved for the group and shows');
  await p.click('.hm2-lpop [data-mt-state=t]'); await p.keyboard.press('Escape'); await p.waitForTimeout(200);
  ok(!(await p.$('.hm2-lpop')) && await p.evaluate(() => document.activeElement.dataset.hm2Lessonbtn === 'gT'), 'Escape closes it and focus goes back to the button');
  await p.click('[data-hm2-lessonbtn=gT]'); await p.click('[data-hm2-golesson]'); await p.waitForSelector('#maLessonList .sp-flash', { timeout: 10000 });
  ok(await p.evaluate(t => { const e = document.querySelector('#maLessonList .sp-flash'), r = e.getBoundingClientRect(); return e.innerText.includes(t) && r.top >= 0 && r.top < innerHeight; }, title), 'See it in the Lessons list: the grade page at that lesson\'s row');
  await p.click('[data-nav=home]'); await p.click('[data-act=opengroups]'); await p.waitForSelector('[data-hm2-group=gT]');
  ok(!(await p.$('#hm2Grade')) && (await p.$$('[data-hm2-group]')).length === 3, 'Open Your groups: the three group cards');
  ok(await p.evaluate(() => document.querySelector('#hm2Groups h2').textContent === 'Your groups' && document.querySelector('[data-hm2-open=gT]').textContent === 'Tigers in My Teaching \u203a'), 'S06: the full view is "Your groups"; each card links "Tigers in My Teaching ›"');
  await p.goBack(); await p.waitForSelector('#hm2Row'); ok(!!(await p.$('#hm2Grade')), 'the browser Back returns to the tiles');
  await p.click('[data-act=opengroups]'); await p.click('[data-act=homeback]'); await p.waitForSelector('#hm2Row'); ok(!!(await p.$('#hm2Grade')), 'Back to all grades and strands');
  await p.click('[data-act=opengroups]'); await p.click('[data-nav=home]'); await p.click('[data-act=opengroups]'); await p.click('[data-act=homeback]'); await p.waitForTimeout(300); ok(!!(await p.$('#hm2Grade')), 'Back after Home was pressed in the groups view still lands on the tiles');
  await p.click('[data-act=opengroups]'); await p.waitForSelector('[data-hm2-group]'); await p.reload(); await p.waitForSelector('#hm2Row', { timeout: 20000 }); ok(!!(await p.$('#hm2Grade')), 'a new visit always opens on the tiles');
  await p.click('[data-act=opengroups]'); await p.click('[data-hm2-group=gT] [data-open-lesson]'); await p.click('#gpPop .gp-s'); await p.waitForURL(/lessons\//); await p.evaluate(() => sessionStorage.setItem('awsajBack', '1')); await p.goto(BASE + 'index.html');
  await p.waitForSelector('[data-hm2-group]', { timeout: 20000 }); ok(true, 'Back from a lesson opened there returns to the groups');
  await p.context().close(); const q = await open(b, 1440, 760, { awsaj_my_teaching_v1: MT }, '2027-01-04');   // the day before: a lesson day
  await q.click('[data-hm2-lessonbtn=gF]'); await q.click('[data-hm2-golesson]'); await q.waitForURL(/intervention\/multiplication-division-operations\/#step-/); ok(true, 'an Intervention lesson opens its step on the strand page');
  ok(!p.errs.length && !q.errs.length, 'errors ' + p.errs + q.errs); await b.close();
  console.log(`home_row_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})().catch(e => { console.log('CRASH', e.message); process.exit(2); });
