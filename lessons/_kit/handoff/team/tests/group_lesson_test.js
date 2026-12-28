// The Group lesson (Tim, 25 Dec): Whole class, 2 groups and 3 groups in the lesson parts row (lessons/player/partbar.js, short.js),
// the pop-up on every Group button (home/grouppop.js), and the standard on slides (lessons/player/standard.js).
//  - #slides&group=2: at most 9 slides, 20 minutes; #slides&group=3: at most 7 slides, 13 minutes, the You Do and the exit ticket
//    outside the plan; Next walks the plan in order and nothing else
//  - every part of the lesson stays in the row, gray (class out) when it is outside the plan; a tap opens it; Next walks it and
//    then goes back to the slide the teacher left, still in the group plan
//  - Whole class: every slide again; #slides opens the full lesson even after a Group lesson in the same tab
//  - the row never runs off its place; the opening slide and the title bars show the standard
// usage: node group_lesson_test.js PORT [slug,slug,...]      (no slugs: three lessons of every grade, about 1 minute)
require('./teacher_view.js');
const { chromium } = require('playwright');
const PORT = process.argv[2] || 8000, BASE = `http://localhost:${PORT}/`;
const DEF = ['pk-create-simple-patterns', 'pk-3-d-shapes-in-the-environment', 'k-sort-3d-shapes', 'k-order-objects-and-numbers', 'k-the-number-line', 'g1-subtract-from-a-10', 'g1-add-by-making-10', 'g1-10-more-10-less',
  'g2-inverse-operations', 'g2-order-numbers-to-1000', 'g2-roman-numerals-to-12', 'g3-perimeter-of-a-rectangle', 'g3-one-step-multiplication-and-division-word-problems', 'g3-interpret-charts',
  'g4-add-fractions-within-1', 'g4-multiply-a-2-digit-number-by-a-2-digit-number', 'g4-count-through-zero-in-1s', 'g5-draw-pie-charts', 'g5-multiply-decimals-by-integers', 'g5-solve-multi-step-problems'];
const fs = require('fs'), path = require('path'), ROOT = path.resolve(__dirname, '../../../../..');
const LIST = (process.argv[3] ? process.argv[3].split(',') : DEF).filter(s => fs.existsSync(path.join(ROOT, 'lessons', s, 'index.html')) || console.log('  (no lesson ' + s + ')'));
let pass = 0, fail = 0;
const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
async function lesson(b, s) {
  const p = await b.newPage({ viewport: { width: [1366, 1440, 1536][LIST.indexOf(s) % 3], height: 860 } }), errs = [];
  p.on('pageerror', e => errs.push(e.message));
  const open = async h => { await p.goto('about:blank'); await p.goto(BASE + 'lessons/' + s + '/?layout=aplus&bar=simple' + h);
    await p.waitForFunction(() => window.AwsajShort && document.querySelector('#coachRow #partbar .pb-gb') && window.AwsajAplus && window.AwsajAplus.ready && window.AwsajStandard, null, { timeout: 30000 }); await p.waitForTimeout(900); };
  const st = () => p.evaluate(() => ({ n: +(document.querySelector('.pb-gb.on') || { dataset: {} }).dataset.groups, keep: AwsajShort.keep(), min: AwsajShort.segs().reduce((a, x) => a + x.min, 0), cur: AwsajPlayer.nav.cur(),
    parts: [...document.querySelectorAll('#partbar .pb-part')].map(x => [x.dataset.name, !!x.closest('.pb-grp.out')]), chip: (document.querySelector('.g-core .pb-chip') || {}).innerText,
    over: (t => t.scrollWidth - t.clientWidth)(document.querySelector('.pb-track')), all: AwsajPlayer.slides.length, sec: AwsajShort.keep().map(i => AwsajPlayer.slides[i].dataset.sec).join() }));
  // Next until the slide changes (Next first shows the rest of an answer)
  const next = () => p.evaluate(() => { const c = AwsajPlayer.nav.cur(); for (let i = 0; i < 80 && AwsajPlayer.nav.cur() === c; i++) document.getElementById('next').click(); return AwsajPlayer.nav.cur(); });
  const tap = async sel => { await p.click(sel); await p.waitForTimeout(250); const s = await p.$('#gpPop .gp-s'); if (s) { await s.click(); await p.waitForTimeout(250); } };   // Show or Print: Show
  await open('#slides&group=2');
  let x = await st(); const names = x.parts.map(y => y[0]).join();
  ok(x.n === 2 && x.keep.length >= 7 && x.keep.length <= 9 && x.min === 20 && /20 MIN/i.test(x.chip), `${s}: 2 groups = up to 9 slides, 20 minutes (${x.keep.length}, ${x.min}, ${x.chip})`);
  ok(/^Title,Learn,.*You Do,Exit$/.test(x.sec), `${s}: 2 groups slides ${x.sec}`);
  ok(x.cur === 0 && x.over <= 1, `${s}: opens on the first slide, the row fits (${x.over})`);
  const outs = x.parts.filter(y => y[1]).map(y => y[0]); ok(outs.includes('Warm-up') && outs.includes('Extra Practice') && !outs.includes('We Do'), `${s}: parts outside the plan are gray (${outs})`);
  await tap('[data-groups="3"]'); x = await st();
  ok(x.n === 3 && x.keep.length >= 5 && x.keep.length <= 7 && x.min === 13 && /13 MIN/i.test(x.chip) && !/You Do|Exit/.test(x.sec), `${s}: 3 groups = up to 7 slides, 13 minutes (${x.keep.length}, ${x.min}, ${x.sec})`);
  ok(x.parts.map(y => y[0]).join() === names && x.parts.filter(y => y[1]).map(y => y[0]).join().includes('You Do') && x.over <= 1, `${s}: 3 groups keeps every part, You Do is gray (${x.over})`);
  const seq = [x.cur]; for (let i = 1; i < 4; i++) seq.push(await next());
  ok(seq.join() === x.keep.slice(0, 4).join(), `${s}: Next walks the plan (${seq} of ${x.keep})`);
  // extra time: the warm-up, then back to the plan
  await tap('.pb-part[data-name="Warm-up"]'); let c = await p.evaluate(() => AwsajPlayer.nav.cur()); const w = await p.evaluate(() => AwsajParts.plan().find(q => q.name === 'Warm-up').idx);
  ok(c === w[0], `${s}: a gray part opens (${c})`); for (let i = 1; i < w.length; i++) c = await next();
  ok(c === w[w.length - 1], `${s}: Next walks the gray part (${c} of ${w})`); c = await next(); ok(c === seq[3], `${s}: then back to the slide the teacher left (${c}, ${seq[3]})`);
  c = await next(); ok(c === x.keep[4], `${s}: and on with the plan (${c})`); ok((await st()).n === 3, `${s}: still 3 groups`);
  if (x.parts.some(y => y[0] === 'Homework')) { await tap('.pb-part[data-name="Homework"] .pb-name'); ok(await p.evaluate(() => AwsajPlayer.slides[AwsajPlayer.nav.cur()].dataset.sec) === 'Homework', `${s}: Homework opens`); await tap('.pb-part[data-name="We Do"] .pb-name'); }
  await tap('[data-who]'); ok(await p.evaluate(() => { const w = document.getElementById('shWho'); return !!w && /3 groups/.test(w.innerText) && w.querySelectorAll('.w-you').length === 3; }), `${s}: Who does what, 3 groups`); await p.keyboard.press('Escape');
  await tap('[data-groups="1"]'); x = await st(); ok(x.n === 1 && x.parts.every(y => !y[1]) && x.over <= 1, `${s}: Whole class, nothing gray (${x.over})`);
  await p.evaluate(() => AwsajPlayer.nav.go(0)); ok(await next() === 1, `${s}: Whole class: Next goes to slide 2`);
  // the end of a group's turn (second audit, 26 Dec): a card, the next group from slide 1, the clock at 0; a Group link opens on slide 1
  const card = () => p.evaluate(() => { const e = document.querySelector('#flEnd:not([hidden]) .fe-in'); return e ? e.innerText.replace(/\s+/g, ' ') : ''; }), toEnd = async () => { for (let i = 0; i < 90 && !(await card()); i++) { await p.click('#lyBot [data-sb=next]'); await p.waitForTimeout(i < 25 ? 120 : 330); } return card(); };
  for (const [g, a, z] of [[2, 'Group 1', 'Group 2'], [3, 'Group A', 'Group B']]) {
    await open('#slides&group=' + g); await p.evaluate(() => AwsajPlayer.nav.go(AwsajShort.keep().slice(-1)[0])); let t = await toEnd();
    ok(t.includes(a + ' is done.') && t.includes('Start ' + z + ' at slide 1'), `${s}: ${g} groups, Next at the end opens the card (${t.slice(0, 80)})`);
    ok(await p.evaluate(() => { const r = document.querySelector('#flEnd .fe-in').getBoundingClientRect(); return r.top >= 0 && r.bottom <= innerHeight && document.querySelector('#flEnd .fe-in').scrollHeight <= r.height + 8; }), `${s}: ${g} groups, the card is whole on the screen`);
    await open('#slides&group=' + g); x = await st(); ok(x.cur === 0, `${s}: ${g} groups, opened again: slide 1 (${x.cur})`);
    await p.evaluate(() => AwsajPlayer.nav.go(AwsajShort.keep().slice(-1)[0])); t = await toEnd(); ok(t.includes(z + ' is done.'), `${s}: ${g} groups, the second turn is ${z} (${t.slice(0, 80)})`);
    await p.click('[data-fe=' + (g === 3 ? 'gnext' : 'gagain') + ']'); await p.waitForTimeout(250); x = await st(); ok(x.cur === 0 && !(await card()) && await p.evaluate(() => AwsajCoach.clock().all < 2000), `${s}: ${g} groups, the button goes to slide 1 with the clock at 0 (${x.cur})`);
  }
  await p.evaluate(() => { AwsajShort.setOn(false); AwsajPlayer.nav.go(AwsajPlayer.slides.findIndex(q => q.dataset.sec === 'Exit')); }); await tap('[data-groups="2"]'); await p.waitForTimeout(100); await tap('[data-groups="3"]'); c = await next(); ok((await st()).keep.includes(c), `${s}: 3 groups picked on the exit ticket: Next is not dead (${c})`);
  await tap('[data-groups="2"]'); await open('#slides'); x = await st(); ok(x.n === 1, `${s}: Slides opens the whole lesson after a Group lesson`);
  const sd = await p.evaluate(() => { const S = AwsajPlayer.slides, t = getComputedStyle(S[0].querySelector('.ican'), '::after').content, bars = S.map(q => q.querySelector('.bar')).filter(Boolean); return { t, bad: bars.filter(q => !/\.[A-Z]/.test(getComputedStyle(q, '::after').content)).length, n: bars.length, dup: / · (K|\d)\.[A-Z]+\./.test((S[0].querySelector('.meta') || {}).textContent || '') }; });
  ok(/tandards?: (K|\d)\.[A-Z]+/.test(sd.t) && !sd.dup && sd.n > 9 && !sd.bad, `${s}: the standard is on every slide (${JSON.stringify(sd)})`);
  ok(!errs.length, `${s}: no errors ${errs.slice(0, 2)}`); await p.close();
}
(async () => {
  const b = await chromium.launch(); const q = LIST.slice();
  await Promise.all([0, 1, 2].map(async () => { while (q.length) { const s = q.shift(); try { await lesson(b, s); } catch (e) { ok(false, s + ': ' + e.message.split('\n')[0]); } } }));
  // the pop-up on a Group button
  if (!process.argv[3]) {
    const cx = await b.newContext({ viewport: { width: 1440, height: 900 } }), p = await cx.newPage();
    await p.goto(BASE + 'index.html'); await p.evaluate(() => { localStorage.setItem('awsaj_route', JSON.stringify({ g: 'G3' })); }); await p.reload(); const sel = 'a[href*="#slides&group"]:visible'; await p.waitForSelector(sel, { timeout: 20000 }); await p.waitForTimeout(800);
    const a = p.locator(sel).first(), href = await a.getAttribute('href'); await a.click();
    ok(await p.locator('#gpPop [data-gp]').count() === 2, 'a Group button opens the pop-up: 2 groups, 3 groups'); await p.keyboard.press('Escape'); ok(!(await p.$('#gpPop')), 'Escape closes it'); await a.click();
    const pop = cx.waitForEvent('page', { timeout: 4000 }).catch(() => null); await p.click('#gpPop [data-gp="3"]'); const t = await pop || p; await t.waitForURL(/group=3/, { timeout: 15000 }).catch(() => { });
    ok(/#slides&group=3/.test(t.url()), '3 groups opens the lesson with 3 groups: ' + t.url());
    await t.waitForFunction(() => window.AwsajShort && AwsajShort.on(), null, { timeout: 30000 }).catch(() => { }); ok(await t.evaluate(() => !!window.AwsajShort && AwsajShort.on() && AwsajShort.groups() === 3 && AwsajShort.keep().length <= 7), 'the lesson is in 3 groups');
    if (t !== p) ok(await a.getAttribute('href') === href, 'the button keeps its own link');
  }
  await b.close(); console.log(`group_lesson_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
