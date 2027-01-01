// Help on every area (Tim, 26 Dec; home/help.js, help.css, help-words.js):
//  - every page has one Help button (the gold pill beside Feedback; #lyHow in a lesson; a "?" in each window's head), and no
//    "How this works" button is left
//  - Help names the area the teacher is on; Show me this page lights up its parts, with the light and the card on the screen
//  - every How do I job lights up its first button; a job is done on the real page (press the lit button, it goes on)
//  - while the light is on, a press outside it does nothing; Esc closes Help
//  - the lit button does its own job in every How do I of a lesson (Next, Show answer, Guide, Tools...), and Set up my groups
//    opens My groups when there are groups (presses)
//  - how the curriculum works: six steps, the map, every box says something
//   python3 -m http.server PORT   (repo root)   then   node lessons/_kit/handoff/team/tests/help_test.js PORT [only]
//   SHOTS=folder saves a picture of each area; LIST=1 lists every part that is not on the screen (it shows in the middle).
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv[2] || 8762), B = `http://127.0.0.1:${PORT}/`, ONLY = process.argv[3] || '', SHOTS = process.env.SHOTS || '', LIST = !!process.env.LIST;
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const MT = { v: 1, name: 'Ms Noor', grades: ['G3'], groups: [
  { id: 't1', name: 'Tigers', path: 'grade', grade: 'G3', pace: 'Standard', since: '2026-12-01' },
  { id: 'f1', name: 'Falcons', path: 'iv', strand: 'counting-place-value', start: 'G1', follow: 'G3', since: '2026-12-01' }] };
const LES = 'lessons/g3-fractions-on-a-number-line/index.html?layout=aplus&bar=simple';
const CATCH = 'lessons/g4-factors/index.html?layout=aplus&bar=simple#slides&pw=multiplication-division-operations&catch=multiplication-division-operations';
const shut = async p => { await p.waitForSelector('#partbar .g-cu'); await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.state().open, null, { timeout: 8000 }).catch(() => { }); await wait(p, 500); await p.evaluate(() => window.AwsajSteps && window.AwsajSteps.close()); await wait(p, 300); };
const wait = (p, n) => p.waitForTimeout(n);
const route = r => p => p.addInitScript(r => { if (!sessionStorage.getItem('hr')) { sessionStorage.setItem('hr', 1); localStorage.setItem('awsaj_route', JSON.stringify(r)); } }, r);
const keep = p => p.addInitScript(() => Object.defineProperty(window, 'AwsajHelp', { get: () => window.__help, set: v => { window.__help = v; }, configurable: true }));   // the PD pages take the name away, so the pages inside them get their own Help: kept here for the test
const nx = n => async p => { for (let i = 0; i < n; i++) { await p.click('#lyBot [data-sb=next]'); await wait(p, 350); } };
// [area id, address, before the page loads, what to press to get there, parts that may be missing (0 = none)]
const A = [
  ['home', 'index.html'], ['settings', 'index.html', p => p.addInitScript(() => localStorage.removeItem('awsaj_my_teaching_v1')), p => p.click('[data-act=setup]')],
  ['setup', 'index.html', p => p.addInitScript(() => localStorage.removeItem('awsaj_my_teaching_v1')), p => p.click('[data-act=setup2]')],
  ['grade', 'index.html', route({ g: 'G3' })], ['print', 'index.html', route({ g: 'G3' }), async p => { await p.locator('.ll-pdf:visible').first().click(); await p.click('#gpPop .gp-p'); }],
  ['assign', 'index.html', route({ g: 'G3' }), p => p.evaluate(() => document.querySelector('.ll-asg').click())],
  ['teaching', 'index.html', route({ p: 'track' })], ['teaching-start', 'index.html', p => p.addInitScript(() => { localStorage.removeItem('awsaj_my_teaching_v1'); localStorage.setItem('awsaj_route', '{"p":"track"}'); })], ['mybook', 'pd/session/my-book.html', keep, p => p.evaluate(() => { const b = [...document.querySelectorAll('button')].find(x => /Open my book/.test(x.textContent)); b.click(); })], ['nf-time', 'number-fluency.html', 0, async p => { await p.click('[data-do=today]'); await p.waitForSelector('.tqb'); }], ['assess', 'index.html', route({ p: 'assess' })],
  ['assess-grade', 'index.html', route({ p: 'assess' }), p => p.click('[data-al-grade=G3]')], ['assess-strand', 'index.html', route({ p: 'assess' }), p => p.click('[data-al-strand=geometry]')],
  ['extrafiles', 'index.html', route({ p: 'extra' })],
  ['howteach', 'index.html', route({ p: 'howto' })], ['progress', 'index.html', route({ p: 'progress' })],
  ['family', 'lessons/tests/view.html?paper=lessons/family/g3/domain-nf.pdf&mode=paper'], ['challengepaper', 'lessons/tests/view.html?paper=lessons/challenge/g1/addition-subtraction-key.pdf&mode=paper'], ['strands', 'lessons/intervention/index.html'], ['strand', 'lessons/intervention/geometry/index.html'],
  ['nf', 'number-fluency.html'], ['guides', 'guides.html'], ['about', 'about.html'], ['pd', 'lessons/pd/index.html'], ['pdmode', 'pd-mode.html', keep], ['feedback', 'lessons/feedback.html'],
  ['view', 'lessons/tests/view.html?paper=lessons/tests/g3-fractions/standard-pre.pdf&mode=paper&b=1&kb=1'], ['paper', 'lessons/paper/index.html?pdf=lessons/tests/g3-fractions/standard-pre.pdf'],
  ['paper', 'lessons/paper/index.html?pdf=lessons/tests/g3-fractions/standard-pre.pdf&layout=aplus&bar=simple'],
  ['testlists', 'lessons/tests/unit-tests.html'], ['key', 'lessons/tests/quiz-g2-standard/w03-key.html'], ['studentsheet', 'lessons/sheet/index.html'], ['wordcards', 'lessons/player/wordwall.html'], ['materials', 'lessons/materials/print.html?lesson=g3-fractions-on-a-number-line'],
  // the Catch-up path has other parts than the full lesson and the Short path: its own Help (audit, 26 Dec)
  ['catchlist', 'lessons/intervention/multiplication-division-operations/index.html', 0, p => p.click('.pw-views [data-view=catch]')], ['catchlesson', CATCH, 0, shut], ['catchend', CATCH, 0, async p => { await shut(p); await p.click('#flFin'); }],
  ['lesson', LES, 0, nx(2)],
  ['support', LES, 0, async p => { await nx(2)(p); await p.click('.ap-tab[data-id=support]'); }], ['tools', LES, 0, async p => { await nx(2)(p); await p.click('.ap-tab[data-id=tools]'); }],
  ['tool', LES, 0, async p => { await nx(3)(p); await p.locator('.g3mtb:visible').first().click(); await wait(p, 1500); }],
  ['pdf', LES, 0, p => p.click('[data-lv=pdf]')], ['resources', LES, 0, p => p.click('#apRes')], ['corrections', LES, 0, async p => { await p.click('#flFin'); await wait(p, 500); await p.click('.fe-t.tm button'); }], ['print-lesson', LES, 0, p => p.click('#apHdrPrint')],
  ['stations', LES, 0, p => p.click('#stChip')], ['finish', LES, 0, p => p.click('#flFin')], ['more', LES, 0, p => p.click('#sbMoreBtn')], ['clock', LES, 0, p => p.click('#coachChip')],
  ['steps', LES, 0, async p => { await nx(3)(p); await p.locator('.g3show:visible').first().click(); await wait(p, 900); }],
  ['nf-lesson', LES, 0, async p => { await p.click('#aphdr [data-sw=nf]'); await wait(p, 1200); }]
];
const state = p => p.evaluate(() => { const b = document.querySelector('.ah-run'); if (!b) return null; const c = b.querySelector('.ah-card').getBoundingClientRect(), h = b.querySelector('.ah-hole').getBoundingClientRect(), on = r => r.top >= -1 && r.left >= -1 && r.bottom <= innerHeight + 1 && r.right <= innerWidth + 1;
  return { found: b.dataset.found === '1', card: on(c), hole: b.dataset.found !== '1' || on(h), cover: b.dataset.found === '1' ? Math.max(0, Math.min(c.right, h.right) - Math.max(c.left, h.left)) * Math.max(0, Math.min(c.bottom, h.bottom) - Math.max(c.top, h.top)) / (h.width * h.height) : 0, t: b.querySelector('.ah-t b').textContent }; });
async function one(b, [id, url, pre, act], n) {
  const L = id + ' (' + url.replace(/\?.*/, '').slice(0, 44) + ')', ctx = await b.newContext({ viewport: { width: 1366, height: 768 }, ...(SHOTS ? { deviceScaleFactor: 1 } : {}) });
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  await ctx.addInitScript(mt => { window.AWSAJ_TODAY = '2027-01-04'; if (sessionStorage.getItem('hw')) return; sessionStorage.setItem('hw', '1'); sessionStorage.setItem('awsajSeen', '1'); localStorage.setItem('awsaj_my_teaching_v1', JSON.stringify(mt)); }, MT);
  const p = await ctx.newPage(), errs = []; p.setDefaultTimeout(8000); p.on('pageerror', e => errs.push(String(e).slice(0, 160)));
  try {
    if (pre) await pre(p);
    await p.goto(B + url, { timeout: 30000, waitUntil: 'domcontentloaded' }); await p.waitForSelector('#awHelpBtn, #lyHow', { timeout: 20000, state: 'attached' }); await wait(p, id === 'paper' ? 5000 : 1800);
    if (act) { await act(p); await wait(p, 1000); }
    ok(!(await p.evaluate(() => [...document.querySelectorAll('button')].some(e => e.offsetWidth && /^\W*How this works/.test(e.innerText)))), L + ': no How this works button is left');
    const over = await p.evaluate(() => { const a = document.getElementById('awHelpBtn'), f = document.getElementById('sfbBtn'); if (!a || !f) return false; const x = a.getBoundingClientRect(), y = f.getBoundingClientRect(); return x.right > y.left && x.left < y.right; }); ok(!over, L + ': the Help and Feedback buttons do not touch');
    // the button a teacher would press: the one on top
    const q = await p.evaluate(() => { const t = [...document.querySelectorAll('.ah-qb, #lyHow, #awHelpBtn')].filter(e => { const r = e.getBoundingClientRect(); if (!r.width) return false; const h = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2); return h && e.contains(h); }); { const n = document.getElementById('nfRoot'), h = !t.length && n && n.shadowRoot && n.shadowRoot.querySelector('[data-act=help]'); if (h && h.offsetWidth) t.push(h); } if (!t.length) return ''; t[0].click(); return t[0].id || t[0].className; });
    ok(!!q, L + ': a Help button can be pressed'); if (!q) await p.evaluate(() => (window.AwsajHelp || window.__help).open());
    await p.waitForSelector('.ah-panel', { timeout: 5000 }); const at = await p.getAttribute('.ah-panel', 'data-area');
    ok(at === id, `${L}: Help knows the area (it said ${at})`);
    if (SHOTS) await p.screenshot({ path: `${SHOTS}/${n}-${id}-panel.jpg`, type: 'jpeg' });
    const N = await p.evaluate(id => { const a = window.AwsajHelpWords.AREAS.find(x => x.id === id); return [a.see.length, (a.jobs || []).length, a.jobs]; }, id);
    if (at !== id) await p.evaluate(id => (window.AwsajHelp || window.__help).open(id), id);
    await p.click('[data-ah=show]'); await p.waitForSelector('.ah-run');
    let miss = [];
    for (let i = 0; i < N[0]; i++) { await wait(p, 200); const s = await state(p); if (!s) { ok(false, `${L}: Show me stopped at part ${i + 1}`); break; }
      ok(s.card && s.hole, `${L}: part ${i + 1}, light and card on the screen ${JSON.stringify(s)}`); if (!s.found) miss.push(s.t); else if (s.cover > .5 && LIST) console.log('  covers', L, s.t, s.cover.toFixed(2));
      if (SHOTS && i < 2) await p.screenshot({ path: `${SHOTS}/${n}-${id}-see${i + 1}.jpg`, type: 'jpeg' });
      await p.click('[data-ah=next]'); }
    ok(!(await p.$('.ah')), L + ': Done closes it'); if (LIST && miss.length) console.log('  not on the screen:', L, miss.join(' | ')); ok(miss.length < N[0] && miss.length <= Math.ceil(N[0] / 4), `${L}: lights up its parts (missing ${miss.join(', ')})`);
    let bad = [];
    for (let j = 0; j < N[1]; j++) { await p.evaluate(([id, j]) => (window.AwsajHelp || window.__help).job(id, j), [id, j]); await wait(p, 200); const s = await state(p); if (!s || !s.found) bad.push(N[2][j][0]); else ok(s.card && s.hole, `${L}: job ${j + 1}, light and card on the screen`); await p.keyboard.press('Escape'); await wait(p, 60); }
    if (LIST && bad.length) console.log('  jobs with no button now:', L, bad.join(' | ')); ok(!N[1] || bad.length <= N[1] / 2, `${L}: jobs find their button (missing ${bad.join(', ')})`);
    ok(!(await p.$('.ah')), L + ': Esc closes it'); ok(!errs.length, L + ': no page errors ' + errs.slice(0, 2).join(' | '));
  } catch (e) { ok(false, L + ': ' + String(e.message).split('\n')[0]); }
  await ctx.close();
}
// audit 4, 1 Jan 2027: the light is on the part that the words name: [area, part, the words on it]
const LIT = [['setup', 'Go on', /^(Next|Tap a grade first)/], ['assess-strand', 'Step checks', /step check/i], ['assess-strand', 'At the end', /strand retest[\s\S]*domain assessment/i], ['assess-grade', 'Unit assessments', /unit: /i], ['strand', 'When to stop', /^\W*required[\s\S]*retest/i],
  ['teaching-start', 'Set up my groups', /^Set up my groups$/], ['studentsheet', 'Go back', /back/i], ['finish', 'Mark as taught', /mark as taught|taught/i], ['nf-time', 'Pick a time', /No timer/]];
async function named(b, [id, part, re]) {
  const a = A.find(x => x[0] === id), ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  await ctx.addInitScript(mt => { window.AWSAJ_TODAY = '2027-01-04'; if (sessionStorage.getItem('hw')) return; sessionStorage.setItem('hw', '1'); sessionStorage.setItem('awsajSeen', '1'); localStorage.setItem('awsaj_my_teaching_v1', JSON.stringify(mt)); }, MT);
  const p = await ctx.newPage(); p.setDefaultTimeout(15000);
  try { if (a[2]) await a[2](p); await p.goto(B + a[1], { waitUntil: 'domcontentloaded' }); await p.waitForSelector('#awHelpBtn, #lyHow', { state: 'attached' }); await wait(p, 1800); if (a[3]) { await a[3](p); await wait(p, 800); }
    const t = await p.evaluate(([id, part]) => new Promise(r => window.AwsajHelp.words(() => { const x = window.AwsajHelpWords.AREAS.find(x => x.id === id).see.find(s => s[0] === part), e = window.AwsajHelp.find(x[2]); r(e ? (e.innerText || e.getAttribute('aria-label') || '').trim() : ''); })), [id, part]);
    ok(re.test(t), `${id}, "${part}": the light is on that part (it is on "${t.replace(/\s+/g, ' ').slice(0, 60)}")`);
  } catch (e) { ok(false, `${id}, ${part}: ` + String(e.message).split('\n')[0]); } await ctx.close();
}
async function flows(b) {
  const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' })); await ctx.addInitScript(mt => { sessionStorage.setItem('awsajSeen', '1'); if (!localStorage.getItem('awsaj_my_teaching_v1')) localStorage.setItem('awsaj_my_teaching_v1', JSON.stringify(mt)); }, MT);
  const p = await ctx.newPage(); p.setDefaultTimeout(8000);
  const lit = () => p.evaluate(() => { const h = document.querySelector('.ah-hole').getBoundingClientRect(); return [h.left + h.width / 2, h.top + h.height / 2]; }), press = async () => { const [x, y] = await lit(); await p.mouse.click(x, y); };
  const stepOf = () => p.evaluate(() => (document.querySelector('.ah-f span') || {}).textContent || '');
  try {
    // a job across two pages: Home, Assessments, the grade
    await p.goto(B + 'index.html'); await p.waitForSelector('#awHelpBtn'); await wait(p, 1800); await p.click('#awHelpBtn'); await p.click('.ah-job:has-text("Find an assessment")'); await wait(p, 300);
    await p.mouse.click(300, 700); await wait(p, 200); ok(/Step 1/.test(await stepOf()) && !!(await p.$('#hm2Row')), 'a press outside the light does nothing');
    await press(); await wait(p, 1200); ok(/Step 2/.test(await stepOf()) && !!(await p.$('[data-al-grade]')), 'pressing the lit button does it and goes to step 2');
    { const g = await p.locator('[data-al-grade=G4]').boundingBox(); await p.mouse.click(g.x + 20, g.y + 20); } await wait(p, 1200); ok(/Step 3/.test(await stepOf()) && !!(await p.$('.ab3')) && /Grade 4/.test(await p.textContent('.ma-crumbs')), 'any grade can be pressed, and it goes to step 3 on the page of that grade'); await p.click('[data-ah=next]'); ok(!(await p.$('.ah')), 'Done closes the job');
    // a job that opens a lesson goes on in the lesson
    await p.evaluate(() => localStorage.setItem('awsaj_route', '{"g":"G3"}')); await p.reload(); await p.waitForSelector('#awHelpBtn'); await wait(p, 1800); await p.click('#awHelpBtn'); await p.click('.ah-job:has-text("Open a lesson")'); await wait(p, 400);
    const pop = ctx.waitForEvent('page', { timeout: 3000 }).catch(() => null); await press(); await p.waitForSelector('.gp-s'); await wait(p, 400); ok(/Step 2/.test(await stepOf()), 'the lit Slides asks Show or Print'); await press(); const q = (await pop) || p; await q.waitForSelector('.ah-run', { timeout: 20000 }); ok(/lessons\/g3-/.test(q.url()) && /Step 3/.test(await q.evaluate(() => document.querySelector('.ah-f span').textContent)), 'Open a lesson goes on in the lesson');
    if (q !== p) await q.close(); else { await p.keyboard.press('Escape'); await p.goto(B + 'index.html'); await p.waitForSelector('#awHelpBtn'); await wait(p, 1500); }
    // the arrow keys move Help, not the lesson under it
    const L = await ctx.newPage(); await L.goto(B + LES); await L.waitForSelector('#lyHow', { timeout: 20000 }); await wait(L, 1500); const no = () => L.evaluate(() => document.querySelector('#lyBot').innerText), was = await no(); await L.click('#lyHow'); await L.click('[data-ah=show]'); await L.keyboard.press('ArrowRight'); await L.keyboard.press('ArrowRight'); await wait(L, 500); ok(/Step 3/.test(await L.textContent('.ah-f span')) && was === await no(), 'arrow keys move Help, not the lesson'); await L.close();
    // the curriculum
    if (!(await p.$('#awHelpBtn'))) { await p.goto(B + 'index.html'); await p.waitForSelector('#awHelpBtn'); await wait(p, 1500); } await p.keyboard.press('Escape');
    await p.click('#awHelpBtn'); await p.click('[data-ah=curr]'); const T = [];
    for (let i = 0; i < 6; i++) { T.push(await p.textContent('.ah-story h2')); const f = await p.evaluate(() => { const e = document.querySelector('.ah-page'); return e.scrollHeight <= e.clientHeight + 2; }); ok(f, `story step ${i + 1} fits with no scrolling`); if (SHOTS) await p.screenshot({ path: `${SHOTS}/curr-${i + 1}.jpg`, type: 'jpeg' }); await p.click('.ah-f .k'); }
    ok(new Set(T).size === 6, 'the story has six steps'); const cells = await p.$$eval('.ah-map button', e => e.map(x => x.dataset.id)); ok(cells.length >= 20 && new Set(cells).size === cells.length, 'the map has its boxes (' + cells.length + ')');
    let said = 0; for (const c of cells) { await p.click(`.ah-map [data-id="${c}"]`); if ((await p.textContent('.ah-say p')).length > 20) said++; } ok(said === cells.length, 'every box says what it is'); if (SHOTS) await p.screenshot({ path: `${SHOTS}/curr-map.jpg`, type: 'jpeg' });
    ok(await p.evaluate(() => { const e = document.querySelector('.ah-page'); return e.scrollHeight <= e.clientHeight + 2; }), 'the map fits with no scrolling');
    // the poster (Tim, 26 Dec): every box on every size, no words cut, its words in view, the chart gets smaller going down
    const vp = p.viewportSize(); for (const [w, h] of [[1920, 1080], [1280, 650], [1024, 768], [600, 900]]) { await p.setViewportSize({ width: w, height: h }); let bad = [];
      for (const c of cells) { await p.click(`.ah-map [data-id="${c}"]`); bad = bad.concat(await p.evaluate(([c, w]) => { const e = document.querySelector('.ah-page'), s = document.querySelector('.ah-say').getBoundingClientRect(), cut = [...document.querySelectorAll('.ah-map button,.ah-map b,.ah-map small,.ah-say *')].some(x => x.scrollWidth > x.clientWidth + 1 && x.clientWidth || x.scrollHeight > x.clientHeight + 3 && x.clientHeight); return cut || s.bottom > innerHeight + 1 || s.top < 0 || e.scrollWidth > e.clientWidth || (w > 900 && e.scrollHeight > e.clientHeight + 2) ? [c] : []; }, [c, w])); }
      ok(!bad.length, `the map at ${w} x ${h}: words cut, out of view or scrolling at ${bad.slice(0, 5)}`); }
    await p.setViewportSize(vp); const big = await p.evaluate(() => ['pw', 'do', 'le'].map(k => parseFloat(getComputedStyle(document.querySelector(`.ah-mr.${k} b`)).fontSize))); ok(big[0] > 1.8 * big[1] && big[1] >= big[2], 'Pathway is the biggest row (' + big + ')');
    await p.click('.ah-map [data-id=ido]'); await p.click('[data-ah=cellgo]'); await p.waitForSelector('.ah-run', { timeout: 20000 }); ok(/fractions-on-a-number-line/.test(p.url()), 'Show me in a lesson opens a lesson and lights it up');
    // the teacher chooses: every grade can be pressed, not only the first, and Open a lesson lights the lesson of today or the next one (31 Dec)
    for (const [g, j] of [['G3', 'Find a lesson'], ['G5', 'Find a lesson']]) { await p.evaluate(() => { localStorage.setItem('awsaj_route', 'null'); }); await p.goto(B + 'index.html'); await p.waitForSelector('#awHelpBtn'); await wait(p, 1500); await p.click('#awHelpBtn'); await p.click(`.ah-job:has-text("${j}")`); await wait(p, 300);
      const t = await p.locator(`#maTiles [data-tile=${g}]`).boundingBox(); await p.mouse.click(t.x + 20, t.y + 20); await wait(p, 1200); ok(/Step 2/.test(await stepOf()) && !!(await p.$(`[data-grade-lessons=${g}]`)), `${j}: ${g} can be pressed and opens`); }
    for (const g of ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']) { await p.evaluate(g => localStorage.setItem('awsaj_route', JSON.stringify({ g })), g); await p.reload(); await p.waitForSelector('#awHelpBtn'); await wait(p, 1200); await p.click('#awHelpBtn'); await p.click('.ah-job:has-text("Open a lesson")'); await wait(p, 300);
      const [x, y] = await lit(), d = await p.evaluate(([x, y]) => { const e = document.elementFromPoint(x, y), r = e && e.closest('.pc-row'), D = [...document.querySelectorAll('.pc-row[data-date]')].map(q => q.dataset.date).sort(), t = window.AwsajWhen.today(); return [r && r.dataset.date, D.find(q => q >= t) || D[D.length - 1]]; }, [x, y]); ok(d[0] && d[0] === d[1], `Open a lesson, ${g}: lights the lesson of today or the next one ${d}`); }
  } catch (e) { ok(false, 'flows: ' + String(e.message).split('\n')[0]); }
  await ctx.close();
}
// second audit, 26 Dec: the lit button must do its job. A real press on the light, in a lesson and on Home
async function presses(b) {
  const go = async (url, mt) => { const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
    await ctx.addInitScript(mt => { sessionStorage.setItem('awsajSeen', '1'); if (mt) localStorage.setItem('awsaj_my_teaching_v1', JSON.stringify(mt)); }, mt); const p = await ctx.newPage(); p.setDefaultTimeout(8000); await p.goto(B + url); await p.waitForSelector('#awHelpBtn, #lyHow', { timeout: 20000 }); await wait(p, 1800); return p; };
  const press = async p => { const q = await p.evaluate(() => { const h = document.querySelector('.ah-hole'); if (!h || h.hidden) return null; const r = h.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }); if (q) await p.mouse.click(q[0], q[1]); await wait(p, 900); return !!q; };
  const at = p => p.evaluate(() => (document.querySelector('.ah-f span') || {}).textContent || 'closed'), job = async (p, a, t) => { await p.evaluate(([a, t]) => new Promise(r => window.AwsajHelp.words(() => { window.AwsajHelp.job(a, window.AwsajHelpWords.AREAS.find(x => x.id === a).jobs.findIndex(j => j[0] === t)); r(); })), [a, t]); await wait(p, 500); };
  try {
    const p = await go(LES), bar = () => p.evaluate(() => document.querySelector('#lyBot').innerText.replace(/\s+/g, ' ')), tab = () => p.evaluate(() => document.querySelector('.ap-tab.on').dataset.id); await nx(3)(p);
    const was = await bar(); await job(p, 'lesson', 'Go to the next problem'); await press(p); ok(was !== await bar() && await at(p) === 'closed', 'the lit Next goes to the next problem');
    await job(p, 'lesson', 'Show the answer'); await press(p); ok(/Hide answer/.test(await bar()), 'the lit Show answer shows the answer'); await p.click('#lyBot [data-sb=answer]');
    await job(p, 'lesson', 'Open a tool'); await press(p); ok(await tab() === 'tools' && /2 of 2/.test(await at(p)), 'the lit Tools opens and Help goes on'); await p.keyboard.press('Escape');
    await job(p, 'lesson', 'Show the steps when students are stuck'); await press(p); ok(await tab() === 'guide' && /2 of 2/.test(await at(p)), 'the lit Guide opens and Help goes on');
    await press(p); ok(!!(await p.$('.ps-layer')) && await at(p) === 'closed', 'the lit Show me opens the steps'); await p.keyboard.press('Escape'); await wait(p, 400);
    await job(p, 'lesson', 'Teach in groups'); await press(p); await p.waitForSelector('.gp-s'); await wait(p, 400); await press(p); await wait(p, 200); ok(await p.evaluate(() => window.AwsajShort.on()), 'the lit 2 groups starts the group lesson');
    await job(p, 'lesson', 'Finish the lesson'); await press(p); ok(await p.evaluate(() => { const e = document.getElementById('flEnd'); return !!e && !e.hidden; }), 'the lit Finish opens the end card'); await p.context().close();
    const h = await go('index.html', MT); await job(h, 'home', 'Set up my groups'); await press(h); ok(/Step 2/.test(await at(h)) && !(await h.$('.wkr')), 'Set up my groups, with groups: opens Your groups, not Get this week ready');
    await press(h); ok(/Step 3/.test(await at(h)) && !!(await h.$('[data-hm2-setup]')), 'and Change my groups opens the groups'); await h.context().close();
    const n = await go('index.html'); await job(n, 'home', 'Set up my groups'); await press(n); ok(/Step 2/.test(await at(n)) && !!(await n.$('[data-hm2-setup]')), 'Set up my groups, first time: opens the 4 steps'); await n.context().close();
  } catch (e) { ok(false, 'presses: ' + String(e.message).split('\n')[0]); }
}
(async () => {
  const b = await chromium.launch(), list = A.map((a, i) => [a, i]).filter(([a]) => !ONLY || ONLY.split(',').includes(a[0])); let k = 0;
  const work = async () => { while (k < list.length) { const [a, i] = list[k++]; await one(b, a, i); } };
  await Promise.all([!ONLY || ONLY.split(',').includes('flows') ? flows(b) : 0, !ONLY || ONLY.split(',').includes('presses') ? presses(b) : 0, (async () => { for (const x of LIT) if (!ONLY || ONLY.split(',').includes('lit') || ONLY.split(',').includes(x[0])) await named(b, x); })(), work(), work(), work(), work()]);
  await b.close(); console.log(`help_test: ${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})();
