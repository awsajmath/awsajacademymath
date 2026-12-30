// The Catch-up path (Tim, 25 Dec 2026): the strand page's third view (lessons/intervention/catchup.js), the 15 minute lesson
// (lessons/player/catchup.js) and its paper (lessons/intervention/catchup-paper.js). Run lessons/_kit/check_catchup.py for the data.
//  - the strand page opens on the Short path as before; Catch-up path is the same chart with only its lessons; #catch=<grade> opens that grade
//  - Passed and Not yet are kept for the group, by lesson, and show at once; another group has its own marks
//  - the step check: Passed opens the next grade; Back and Move work at any time
//  - the lesson: Make it and See it with its Steps open, then exactly the plan's slides in order, then "Did the group pass?"
//  - #slides without catch= is the full lesson, with nothing of this on it
//  - a check that asks 2 skills: 2 examples, each opens its Steps, then 3 problems (check_catchup.py says which)
//  - the paper has the 3 or 4 problems and the check, numbered from 1; the key has an answer for each
// usage: node catchup_test.js PORT [slug,slug,...]
require('./teacher_view.js');
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), ROOT = path.resolve(__dirname, '../../../../..');
const PORT = process.argv[2] || 8000, BASE = `http://localhost:${PORT}/`, D = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/intervention/catchup.json'), 'utf8'));
const LIST = process.argv[3] ? process.argv[3].split(',') : ['pk-find-4-and-5', 'k-part-whole-model', 'g1-subtract-across-10', 'g2-use-arrays', 'g3-fractions-on-a-number-line', 'g4-factors', 'g5-the-first-quadrant'];
const strandOf = s => Object.keys(D.strands).find(k => Object.values(D.strands[k]).some(L => L.includes(s)));
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
const MD = 'multiplication-division-operations';
const seed = `try{if(!localStorage.awsaj_my_teaching_v1)localStorage.awsaj_my_teaching_v1=JSON.stringify({groups:[{id:'a',name:'Blue',path:'iv',strand:'${MD}',start:'G3',follow:'G5',marks:{}},{id:'b',name:'Green',path:'iv',strand:'${MD}',start:'G4',follow:'G5',marks:{}}]})}catch(e){}`;

async function strandPage(b) {
  const c = await b.newContext({ viewport: { width: 1366, height: 768 } }), p = await c.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message)); await p.addInitScript(seed);
  const U = BASE + 'lessons/intervention/' + MD + '/', G3 = D.strands[MD].G3;
  await p.goto(U); await p.waitForSelector('.pw-views [data-view=catch]');
  const see = s => p.evaluate(q => { return [...document.querySelectorAll(q)].some(e => e.getClientRects().length > 0); }, s), grade = () => p.evaluate(() => (document.querySelector('.pw-rung.cur') || { dataset: {} }).dataset.grade);
  const rows = () => p.evaluate(() => [...document.querySelectorAll('.pw-rung.cur .pc-iv')].filter(x => x.getClientRects().length).map(x => (x.querySelector('[data-cu-ask]') || { dataset: {} }).dataset.cuAsk || '?'));
  const all = async () => { const u = await p.$('.pw-rung.cur [data-pw-unit=all]'); if (u && await u.isVisible()) await u.click(); };
  const state = s => p.evaluate(([t, x]) => window.AwsajCatchStore.state(t, x), [MD, s]), same = (a, b) => JSON.stringify([...a].sort()) === JSON.stringify([...b].sort());
  ok(await see('.pw-ladder > .pc-bar') && !await see('.cu-ask') && !await see('.cu-nav'), 'the page opens on the Short path, with nothing of Catch-up on it');
  const pdf = () => p.getAttribute(`.pc-iv:has([data-cu-ask="${G3[0]}"]) [data-sheet-lesson]`, 'href'), sl = () => p.getAttribute(`.pc-iv:has([data-cu-ask="${G3[0]}"]) [data-open-lesson]`, 'href'), full = [await pdf(), await sl()];
  await p.click('.pw-views [data-view=catch]');
  ok(await see('.pw-ladder > .pc-bar') && await see('.pw-start') && await see('.pw-end') && await see('[data-pw-step]') && await see('.pw-rung.cur .pc-uh') && await see('.cu-ask'), 'Catch-up path: the same chart as the other paths');
  ok(await grade() === 'G3', 'opens at the group\'s starting grade');
  ok(/catchup-paper\.html\?l=/.test(await pdf()) && /&catch=/.test(await sl()), 'PDF and Slides open the 15 minute lesson');
  for (const g of Object.keys(D.strands[MD])) { await p.click(`[data-pw-step=${g}]`); await all(); const r = await rows(); ok(same(r, D.strands[MD][g]), `${g}: its Catch-up lessons and no others: ${r}`);
    ok(await p.evaluate(x => document.querySelector(`[data-pw-step="${x}"] b`).innerText.trim(), g) === r.length + (r.length === 1 ? ' lesson' : ' lessons'), g + ': the count on the grade'); ok(await see('.pw-rung.cur [data-cu-step]') && !await see('.pw-rung.cur [data-review-quiz]'), g + ': the step check, no weekly quiz');
    const n = await p.evaluate(() => [...document.querySelectorAll('.pw-rung.cur .pc-iv')].filter(x => x.getClientRects().length).map(x => x.querySelector('.pc-w').innerText.trim()).join()); ok(n === r.map((x, i) => i + 1).join(), g + ': numbered from 1: ' + n);
    for (const u of await p.$$('.pw-rung.cur [data-pw-unit]:not([data-pw-unit=all])')) if (await u.isVisible()) { await u.click(); ok((await rows()).length > 0, g + ': a unit with no lesson'); } }
  await p.click('[data-pw-step=G3]'); await all();
  await p.click(`[data-cu-ask="${G3[0]}"] [data-cu-mark=p]`); ok(await state(G3[0]) === 'p' && /Passed/.test(await p.innerText(`[data-cu-ask="${G3[0]}"]`)) && /^1 of/.test(await p.innerText('[data-cu-done]')), 'Passed: kept and counted');
  await p.click(`[data-cu-ask="${G3[1]}"] [data-cu-mark=n]`); ok(await state(G3[1]) === 'n' && await see(`[data-cu-ask="${G3[1]}"] [data-cu-full]`), 'Not yet: the full lesson');
  await p.selectOption('[data-cu-group]', 'b'); ok(await grade() === 'G4' && await state(G3[0]) === '', 'the other group has its own marks and start');
  await p.selectOption('[data-cu-group]', 'a'); ok(await grade() === 'G3', 'back to the first group'); await p.reload(); await p.waitForSelector('.pw-rung.cur .cu-ask >> visible=true'); await p.waitForTimeout(1500); ok(await state(G3[0]) === 'p' && /Passed/.test(await p.innerText(`[data-cu-ask="${G3[0]}"]`)), 'kept after a reload');
  const store = await p.evaluate(() => localStorage['awsajCatchup:v1']); ok(!/Blue|Green/.test(store), 'no names in what is saved');
  // the step check: Passed opens the next grade, and the group's next step card knows; Back and Move at any time; Undo
  const given = () => p.evaluate(k => ((JSON.parse(localStorage.awsaj_my_teaching_v1).groups.find(g => g.id === 'a') || {}).given || {})[k] || '', 'post:' + MD + ':G3');
  await all(); await p.click('.pw-rung.cur [data-cu-check=n]'); ok(await grade() === 'G3' && /Not yet/.test(await p.innerText('.pw-rung.cur [data-cu-step]')), 'step check Not yet: stays');
  await p.click('.pw-rung.cur [data-cu-check=p]'); ok(await grade() === 'G4' && await see('[data-cu-tick=G3]') && /Grade 3 step check passed.*now on Grade 4/s.test(await p.innerText('[data-cu-msg]')), 'step check Passed: on to Grade 4, with a tick on Grade 3');
  ok(await given() === 'g', 'the next step card has it too');
  await p.click('[data-cu-msg] [data-cu-go]'); ok(await grade() === 'G3' && !await see('[data-cu-msg]'), 'Back to Grade 3'); await all();
  ok(/Move to Grade 4 intervention lessons/.test(await p.innerText('.pw-rung.cur .cu-next')), 'the button to the next grade'); await p.click('.pw-rung.cur .cu-next'); ok(await grade() === 'G4', 'it opens Grade 4');
  await all(); await p.click('.pw-rung.cur .cu-nav .cu-t'); ok(await grade() === 'G3', 'and back'); await all(); await p.click('.pw-rung.cur [data-cu-check=""]'); ok(!await see('[data-cu-tick=G3]') && await given() === '', 'Undo takes the tick off, on the card too');
  await p.goto('about:blank'); await p.goto(U + '#catch=G5'); await p.waitForSelector('.pw-rung.cur .cu-ask >> visible=true'); await p.waitForTimeout(800); ok(await grade() === 'G5', '#catch=G5 opens Grade 5'); await all(); ok(!await see('.pw-rung.cur .cu-next'), 'no next grade after the last');
  await p.click('.pw-views [data-view=crit]'); ok(await pdf() === full[0] && await sl() === full[1] && !await see('.cu-ask'), 'the Short path has the full lesson again'); await p.evaluate(() => { location.hash = '#catch=G4'; }); await p.waitForTimeout(300); ok(await grade() === 'G4' && await see('.cu-ask'), 'the same link on the open page works too');
  ok(!errs.length, 'strand page errors: ' + errs[0]); await c.close();
}
async function lesson(b, s) {
  const c = await b.newContext({ viewport: { width: 1366, height: 768 } }), p = await c.newPage(), errs = [], st = strandOf(s); p.on('pageerror', e => errs.push(e.message));
  const U = BASE + 'lessons/' + s + '/?layout=aplus&bar=simple#slides&pw=' + st, rdy = () => p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready && document.querySelector('#coachRow #partbar .pb-part'), null, { timeout: 45000 });
  await p.goto(U + '&catch=' + st); await rdy(); await p.waitForSelector('#partbar .g-cu'); await p.waitForTimeout(800);
  const plan = await p.evaluate(() => AwsajCatch.steps.map(x => x.i));
  const L = D.lessons[s], S = L.s || [['I1', 'ido-0']];
  ok(plan.length === S.length + L.p.length + L.c.length && S.length + L.p.length === 5, s + ': Make it and See it, the problems, the check');
  ok(await p.evaluate(() => [...document.querySelectorAll('#partbar .g-cu .pb-name')].map(x => x.textContent).join('|')) === `Make it and See it|${L.p.length} problems|2 question check`, s + ': the parts row');
  await p.waitForFunction(() => (AwsajSteps.state() || {}).open === true, null, { timeout: 15000 }).catch(() => 0);      // the Steps open a moment after the parts row
  ok(await p.evaluate(() => (AwsajSteps.state() || {}).open === true && AwsajPlayer.nav.cur() === AwsajCatch.steps[0].i), s + ': opens with the Steps of Make it and See it');
  await p.evaluate(() => AwsajSteps.close()); const seq = [plan[0]];
  if (S.length > 1) { await p.evaluate(() => AwsajPlayer.nav.go(AwsajCatch.steps[0].i)); for (let i = 0; i < 40 && await p.evaluate(() => AwsajPlayer.nav.cur() === AwsajCatch.steps[0].i); i++) { await p.evaluate(() => AwsajPlayer.step(1)); await p.waitForTimeout(80); }
    await p.waitForTimeout(500); ok(await p.evaluate(() => (AwsajSteps.state() || {}).open === true && AwsajPlayer.nav.cur() === AwsajCatch.steps[1].i), s + ': the second example opens its Steps'); await p.evaluate(() => AwsajSteps.close()); await p.evaluate(() => AwsajPlayer.nav.go(AwsajCatch.steps[0].i)); }
  for (let i = 0; i < 60 && !await p.evaluate(() => AwsajCatch.isOpen()); i++) { await p.evaluate(() => AwsajPlayer.step(1)); await p.waitForTimeout(50); const x = await p.evaluate(() => AwsajPlayer.nav.cur()); if (x !== seq[seq.length - 1]) seq.push(x); }
  ok(JSON.stringify(seq) === JSON.stringify(plan), s + ': Next walks the plan: ' + seq + ' not ' + plan);
  ok(await p.evaluate(() => AwsajCatch.isOpen()), s + ': Did the group pass?');
  await p.click('#cuEnd [data-cu=n]'); ok(/full=1#slides&pw=[a-z-]+$/.test(await p.getAttribute('#cuEnd .cu-big', 'href')), s + ': Not yet opens the full lesson');
  await p.click('#cuEnd [data-cu=p]'); ok(await p.evaluate(([x, t]) => window.AwsajCatchStore.state(t, x), [s, st]) === 'p', s + ': Passed is saved');
  ok(await p.evaluate(() => { const t = document.querySelector('.pb-track'); return t.scrollWidth - t.clientWidth; }) <= 1, s + ': the parts row fits');
  await p.goto('about:blank'); await p.goto(U); await rdy(); ok(await p.evaluate(() => !window.AwsajCatch && !document.querySelector('.g-cu,.cu-s')), s + ': the full lesson has nothing of this');
  for (const k of ['', '&key']) { await p.goto(BASE + 'lessons/intervention/catchup-paper.html?l=' + s + k); await p.waitForFunction(() => window.__done, null, { timeout: 45000 });
    const r = await p.evaluate(() => ({ f: window.__fail, i: window.__info, n: [...document.querySelectorAll('.it')].map(x => x.dataset.n).join(''), a: document.querySelectorAll('.ak').length })), ck = '12';
    const want = L.p.map((x, i) => String(i + 1)).join(''), nb = (r.i || {}).board || 0; ok(!r.f && r.n.endsWith(ck) && r.n.length === want.length - nb + 2 && [...r.n.slice(0, -2)].every(x => want.includes(x)), s + ': the paper ' + k + ' ' + JSON.stringify(r)); if (k) ok(r.a === r.n.length && !r.i.noAns.length, s + ': an answer for each problem'); }
  ok(!errs.length, s + ' errors: ' + errs[0]); await c.close();
}
(async () => { const b = await chromium.launch(); let i = 0; await strandPage(b); await Promise.all([1, 2].map(async () => { while (i < LIST.length) { const s = LIST[i++]; try { await lesson(b, s); } catch (e) { ok(false, s + ': ' + e.message.slice(0, 200)); } } }));
  await b.close(); console.log(`catchup_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0); })();
