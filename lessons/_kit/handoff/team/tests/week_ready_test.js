/* "Get this week ready" (home/weekready.js, home/weekpack.js): the button on Home, the window, both sets, the saved lessons.
   node week_ready_test.js [PORT]   (a web server at the site root on that port, default 8123)
   PK4 to Grade 5 weeks change with the calendar, so the day is fixed: Sunday 17 January 2027, week 17. */
require('./teacher_view.js');
const { chromium } = require('playwright');
const B = 'http://127.0.0.1:' + (process.argv[2] || 8123) + '/';
let bad = 0; const ok = (n, v, x) => { if (!v) bad++; console.log((v ? 'ok   ' : 'FAIL ') + n + (v || x === undefined ? '' : '  got: ' + JSON.stringify(x))); };
const G = (id, o) => Object.assign({ id, name: id, marks: {}, given: {}, moved: {}, keep: {}, stop: {}, ok: {} }, o);
const T3 = G('Tigers', { path: 'grade', grade: 'G3', pace: 'Standard', color: '#E86A5C' }), FAL = G('Falcons', { path: 'iv', strand: 'multiplication-division-operations', start: 'G1', follow: 'G3', color: '#8B7FC0' });
let br;
async function home(groups, sw) {
  const c = await br.newContext({ viewport: { width: 1366, height: 900 }, serviceWorkers: sw ? 'allow' : 'block' });
  await c.addInitScript(s => { window.AWSAJ_TODAY = '2027-01-17'; window.print = () => {}; if (top === window && !localStorage.__t) { localStorage.__t = 1; localStorage.setItem('awsaj_my_teaching_v1', s); } }, JSON.stringify({ v: 1, name: 'T', grades: ['G3'], groups }));
  const p = await c.newPage(); p.errs = []; p.on('pageerror', e => p.errs.push(e.message)); await p.goto(B); await p.waitForSelector('[data-act=weekready]', { timeout: 20000 });
  if (sw) { await p.evaluate(() => navigator.serviceWorker.ready.then(() => 1)); await p.reload(); await p.waitForSelector('[data-act=weekready]'); }
  await p.click('[data-act=weekready]'); await p.waitForSelector('.wkr-g'); return { c, p };
}
const only = (p, list, n) => p.evaluate(([l, n]) => { [...document.querySelectorAll('.wkr [data-p]')].map(e => e.dataset.p).forEach(k => { const e = document.querySelector(`.wkr [data-p=${k}]`); if (!e.disabled && (e.getAttribute('aria-checked') === 'true') !== l.includes(k)) e.click(); });
  [...document.querySelectorAll('.wkr [data-l]')].map(e => e.dataset.l).slice(n).forEach(k => document.querySelector(`.wkr [data-l="${CSS.escape(k)}"]`).click()); }, [list, n]);
async function make(p, set) {
  await p.click(`.wkr [data-go=${set}]`); await p.waitForFunction(() => !document.querySelector('.wkr [data-stop]'), null, { timeout: 100000 });
  const t = await p.innerText('.wkr-s'); return { pages: +((t.match(/(\d+) pages?/) || [])[1] || 0), t, miss: await p.locator('.wkr-s li').allTextContents() };
}
const jobs = {
  async window() {
    const { c, p } = await home([T3, FAL]); const on = () => p.$$eval('.wkr [data-p][aria-checked=true]', a => a.map(x => x.dataset.p).join());
    ok('two tabs, the first open', await p.locator('.wkr [role=tab]').count() === 2 && await p.getAttribute('.wkr [data-i="0"]', 'aria-selected') === 'true');
    ok('week and dates', /Week 17 · Sun 17 to Thu 21 Jan/.test(await p.innerText('.wkr-h')), await p.innerText('.wkr-h'));
    ok('4 lessons ticked (Mon 18 Jan has none on the calendar)', await p.locator('.wkr [data-l][aria-checked=true]').count() === 4);
    ok('starting ticks', await on() === 'warmup,sheet,exit,homework,fluency,wording,group,keys,materials', await on());
    ok('the name Tim asked for', await p.locator('.wkr >> text=Small group instruction pages').count() === 1);
    await p.click('.wkr [data-p=extra]'); await p.selectOption('.wkr [data-m=nf]', '3'); await p.click('.wkr [data-i="1"]');
    ok('the other group keeps its own ticks', !/extra/.test(await on()) && await p.inputValue('.wkr [data-m=nf]') === '5');
    await p.click('.wkr [data-x]'); ok('close goes back to the button', await p.evaluate(() => !document.querySelector('.wkr') && document.activeElement.dataset.act === 'weekready'));
    await p.reload(); await p.waitForSelector('[data-act=weekready]'); await p.click('[data-act=weekready]'); await p.waitForSelector('.wkr-g');
    ok('ticks are remembered', /extra/.test(await on()) && await p.inputValue('.wkr [data-m=nf]') === '3');
    const a = await p.$$eval('.wkr [data-l]', x => x.map(e => e.dataset.l)); await p.click('.wkr [data-w="1"]'); const b = await p.$$eval('.wkr [data-l]', x => x.map(e => e.dataset.l));
    ok('next week = other lessons', /Week 18/.test(await p.innerText('.wkr-h')) && b.length > 0 && !b.some(k => a.includes(k)), b);
    await p.focus('.wkr [data-both]'); await p.keyboard.press('Tab'); ok('Tab stays in the window', await p.evaluate(() => !!document.activeElement.closest('.wkr')));
    const small = await p.evaluate(() => [...document.querySelectorAll('.wkr button,.wkr select')].filter(e => e.offsetHeight < 32).length + [...document.querySelectorAll('.wkr *')].filter(e => e.children.length === 0 && e.textContent.trim() && parseFloat(getComputedStyle(e).fontSize) < 12).length);
    ok('no button under 32 px, no words under 12 px', small === 0, small);
    await p.keyboard.press('Escape'); ok('Escape closes', !(await p.locator('.wkr').count())); ok('no script errors', !p.errs.length, p.errs); await c.close();
  },
  async student() {
    const { c, p } = await home([T3]); await only(p, ['fluency', 'warmup', 'sheet', 'exit', 'extra', 'mastery', 'homework', 'quiz', 'cards'], 1); const before = await p.evaluate(() => localStorage.length);
    const r = await make(p, 'student'); ok('student set, every part', r.pages > 15 && !r.miss.length, r); console.log('     ', r.pages, 'pages'); ok('no script errors', !p.errs.length, p.errs); await c.close();
  },
  async teacher() {
    const { c, p } = await home([FAL]); await only(p, ['fluency', 'warmup', 'sheet', 'exit', 'extra', 'mastery', 'homework', 'quiz', 'wording', 'group', 'slides', 'keys', 'materials'], 1);
    const S = () => p.evaluate(() => JSON.stringify(Object.keys(localStorage).filter(k => /^(lesson:|awsajPlayer:)/.test(k)).sort())); const a = await S(); const r = await make(p, 'teacher');
    ok('teacher set, every part (Intervention)', r.pages > 30 && !r.miss.length, r); console.log('     ', r.pages, 'pages'); ok('no lesson is marked as opened', a === await S()); ok('no script errors', !p.errs.length, p.errs); await c.close();
  },
  async words() {   // the teacher wording: no screen marks, no button names, fractions with their line
    const c = await br.newContext(), p = await c.newPage(); await p.goto(B + 'lessons/g2-understand-the-numerators-of-non-unit-fractions/?weekpack=1'); await p.waitForFunction(() => window.AwsajNav && window.AwsajNav.teacherParts); await p.waitForTimeout(2500);
    const t = await p.evaluate(() => { const T = AwsajNav.teacherParts('lesson', 'cards', {}); const d = document.createElement('div'); d.innerHTML = typeof T === 'string' ? T : Object.values(T).filter(x => typeof x === 'string').join(' '); d.querySelectorAll('style').forEach(x => x.remove()); return d.textContent; });
    ok('wording has words', t.length > 2000, t.length); ok('fractions keep their line', /Shade 3\/8 of the bar/.test(t)); ok('no Feedback or More from the buttons', !/Feedback/.test(t)); ok('no *stars* or | marks', !/\*[a-z][^*]*\*| \| /i.test(t), (t.match(/.{20}(\*[a-z][^*]*\*| \| ).{20}/i) || [])[0]); await c.close();
  },
  async save() {
    const { c, p } = await home([T3], 1); await only(p, ['sheet'], 1); await p.click('.wkr [data-go=save]'); await p.waitForFunction(() => !document.querySelector('.wkr [data-stop]'), null, { timeout: 100000 });
    await p.waitForSelector('.wkr [data-go=save].ok', { timeout: 5000 }).catch(() => {}); ok('says saved', /Lessons saved on this board/.test(await p.innerText('.wkr-f')), await p.innerText('.wkr-f'));
    const n = await p.evaluate(async () => { const c = await caches.open('awsajweek-v1'), l = await (await c.match(new URL('awsajweek-list.json', document.baseURI))).json(), k = Object.keys(l), all = l[k[0]].files; await c.delete(all.find(u => /player\/player\.js/.test(u))); return [k.length, all.length]; });
    ok('one lesson, all its files', n[0] === 1 && n[1] > 150, n); await p.click('.wkr [data-p=extra]'); await p.waitForTimeout(600); ok('a missing file = not saved', !/Lessons saved/.test(await p.innerText('.wkr-f'))); await c.close();
  }
};
(async () => { br = await chromium.launch(); await Promise.all([jobs.window(), jobs.words(), jobs.save()]); await Promise.all([jobs.student(), jobs.teacher()]); await br.close(); console.log(bad ? bad + ' FAILED' : 'all passed'); process.exit(bad ? 1 : 0); })().catch(e => { console.log('FAIL', e.message); process.exit(1); });
