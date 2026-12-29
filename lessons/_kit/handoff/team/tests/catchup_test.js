// The Catch-up path (Tim, 25 Dec 2026): the strand page's third view (lessons/intervention/catchup.js), the 15 minute lesson
// (lessons/player/catchup.js) and its paper (lessons/intervention/catchup-paper.js). Run lessons/_kit/check_catchup.py for the data.
//  - the strand page opens on the Short path as before; Catch-up path shows its lessons; #catch=<grade> opens it at that grade
//  - Passed and Not yet are kept for the group, by lesson, and show at once; another group has its own ticks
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
  const see = s => p.evaluate(q => { const e = document.querySelector(q); return !!e && e.getClientRects().length > 0; }, s), here = () => p.evaluate(() => (document.querySelector('.cu-c.here') || { dataset: {} }).dataset.cuSlug);
  ok(await see('.pw-ladder > .pc-bar') && !await see('.cu-c'), 'the page opens on the Short path');
  await p.click('.pw-views [data-view=catch]');
  ok(!await see('.pw-ladder > .pc-bar') && await see('.cu-c') && await see('.pw-start') && await see('.pw-end'), 'Catch-up path: its lessons and the assessments, not the chart');
  ok(await p.evaluate(() => document.querySelectorAll('.cu-c').length) === Object.values(D.strands[MD]).flat().length, 'every catch-up lesson is listed');
  ok(await here() === G3[0], 'starts at the group\'s starting grade');
  await p.click('[data-cu-mark=p]'); ok(await here() === G3[1], 'Passed: on to the next lesson');
  await p.click('[data-cu-mark=n]'); ok(await here() === G3[1] && await see('.cu-ny a'), 'Not yet: the same lesson, with the full lesson');
  await p.selectOption('[data-cu-group]', 'b'); ok(await here() === D.strands[MD].G4[0], 'the other group has its own ticks and start');
  await p.selectOption('[data-cu-group]', 'a'); await p.reload(); await p.waitForSelector('.cu-c.here'); ok(await here() === G3[1], 'kept after a reload');
  const store = await p.evaluate(() => localStorage['awsajCatchup:v1']); ok(!/Blue|Green/.test(store), 'no names in what is saved');
  await p.goto('about:blank'); await p.goto(U + '#catch=G5'); await p.waitForSelector('.cu-c.here'); ok(await here() === D.strands[MD].G5[0], '#catch=G5 starts at Grade 5');
  await p.click('.pw-views [data-view=crit]'); await p.evaluate(() => { location.hash = '#catch=G4'; }); await p.waitForTimeout(300); ok(await here() === D.strands[MD].G4[0] && await see('.cu-c'), 'the same link on the open page works too');
  await p.evaluate(() => { for (let i = 0; i < 90; i++) { const x = document.querySelector('.cu-c.here [data-cu-mark=p]'); if (!x) break; x.click(); } });
  ok(/^Every lesson up to Grade 5 is passed\./.test(await p.evaluate(() => (document.querySelector('.cu-all') || {}).textContent || '')) && await p.evaluate(() => { const m = document.querySelector('[data-cu-done]').textContent.split(' of '); return m[0] === m[1]; }), 'the end of the list, in words');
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
