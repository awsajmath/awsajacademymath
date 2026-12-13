// Short lesson (Tim, 12 Dec; lessons/player/short.js). On the G2 lesson "Add 10s across a 100" (A+ layout, 1366x768):
//  - the Lesson menu has "Short lesson" (no Group view); it opens the Short panel; option A is the default
//  - Start: the board shows 9 teaching slides in order (Title, Learn, I Do 1-2, We Do 1-3, You Do 1, Exit), Next steps
//    through exactly those, the count reads "n / 9", the chip shows the part and its minutes (6, 7, 4, 3)
//  - A's review: the warm-up (4 boxes) and yesterday's practice (the previous lesson's 3 You Do problems)
//  - B, C and D change the review set (B: Check + 2 Get ready problems; C: warm-up, yesterday, 1 Get ready; D: teach
//    first with the warm-up, then You Do 2-3, Extra Practice, Exit)
//  - the setting is saved: after a reload the option and the short board come back; Show all brings the full lesson
//  - Print: the short set is offered first; its document has the teaching slides (2 a page), the folded assistant pages
//    (big blue number, Say / Then, answer; the adult half fits) and the student sheets (today's and yesterday's pages)
//  - group.html opens the lesson's Short lesson
//   node lessons/_kit/handoff/team/tests/short_view_test.js PORT      (SHOT=<folder> saves screenshots)
'use strict';
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv[2] || 8977), B = `http://localhost:${PORT}`;
const SHOT = process.env.SHOT || '';
const LESSON = '/lessons/g2-add-10s-across-a-100/index.html?layout=aplus';
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } });
  const p = await ctx.newPage();
  const errs = [];
  p.on('pageerror', e => errs.push(String(e)));
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.route(/^https?:\/\/(?!localhost|127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  const ready = () => p.waitForFunction(() => window.AwsajShort && document.querySelector('#apNav') && document.querySelector('#apLesson'), null, { timeout: 30000 });
  await p.goto(B + LESSON); await ready();
  await p.evaluate(() => { localStorage.removeItem('awsajShort'); localStorage.setItem('awsajAssess:pace', 'Standard'); localStorage.removeItem('awsaj_pathway'); });
  await p.reload(); await ready(); await p.waitForTimeout(800);

  // the Lesson menu
  await p.click('#apLesson'); await p.waitForTimeout(200);
  const menu = await p.evaluate(() => [...document.querySelectorAll('#apLessonMenu [data-cmd]')].map(b => b.dataset.cmd + ':' + b.textContent.trim()));
  ok(menu.some(x => /^short:Short lesson/.test(x)), 'Lesson menu has Short lesson');
  ok(!menu.some(x => /^group:/.test(x) || /Group view/.test(x)), 'Lesson menu has no Group view');
  await p.click('#apLessonMenu [data-cmd=short]');
  await p.waitForSelector('#shBox.open [data-part=review] .shit', { timeout: 30000 });
  ok(await p.evaluate(() => AwsajShort.opt() === 'A' && document.querySelector('#shBox .sho.on').dataset.opt === 'A'), 'option A is the default');
  const revA = await p.evaluate(() => [...document.querySelectorAll('#shPlan [data-part=review] .shit')].map(x => x.innerText.replace(/\s+/g, ' ')));
  ok(revA.length === 4 && /Warm-up/.test(revA[0]) && /4 boxes/.test(revA[0]) && revA.slice(1).every(x => /Yesterday's practice/.test(x)), `A review: warm-up + 3 of yesterday's You Do (${revA.join(' | ')})`);
  ok(/Add 1s across a 10/.test(await p.evaluate(() => document.querySelector('#shPlan [data-part=review]').innerText)), 'yesterday = the previous lesson on Standard pacing (Add 1s across a 10)');
  const teachN = await p.evaluate(() => document.querySelectorAll('#shPlan [data-part=teach] .shit').length);
  ok(teachN === 9, 'Teach part lists 9 slides (' + teachN + ')');
  if (SHOT) await p.screenshot({ path: SHOT + '/short-panel-A.png' });

  // Start: 9 slides in order
  await p.click('#shBox [data-start]'); await p.waitForTimeout(600);
  const st = await p.evaluate(() => ({ keep: AwsajShort.keep(), secs: AwsajShort.keep().map(i => AwsajPlayer.slides[i].dataset.sec), cur: AwsajPlayer.nav.cur(), count: document.getElementById('count').textContent,
    chip: (document.querySelector('#shChip') || {}).innerText || '', vis: !!(document.querySelector('#shChip') && document.querySelector('#shChip').offsetWidth), segs: AwsajShort.segs().map(s => s.min) }));
  ok(st.secs.join(',') === 'Title,Learn,I Do,I Do,We Do,We Do,We Do,You Do,Exit', 'teaching slides in order: ' + st.secs.join(','));
  ok(st.cur === st.keep[0] && st.count === '1 / 9', `starts on slide 1 of 9 (${st.count})`);
  ok(st.vis && /6 min/.test(st.chip) && /Learn \+ I Do/.test(st.chip), 'the chip shows the part and its minutes: ' + st.chip.replace(/\s+/g, ' '));
  ok(st.segs.join(',') === '6,7,4,3', 'part times 6, 7, 4, 3');
  const fit = await p.evaluate(() => [...document.querySelectorAll('#apbar .ap-cl')].map(c => [c.id, Math.round(c.getBoundingClientRect().right)]).filter(x => x[1] > innerWidth + 1));
  ok(!fit.length, 'the tool bar still fits with the chip: ' + JSON.stringify(fit));
  const seen = [st.cur];
  for (let k = 0; k < 10; k++) { await p.evaluate(() => document.getElementById('next').click()); await p.waitForTimeout(60); seen.push(await p.evaluate(() => AwsajPlayer.nav.cur())); }
  const uniq = [...new Set(seen)];
  ok(JSON.stringify(uniq) === JSON.stringify(st.keep), 'Next steps through exactly the 9 short slides: ' + uniq.join(','));
  ok(await p.evaluate(() => document.getElementById('count').textContent) === '9 / 9', 'the last is 9 / 9');
  if (SHOT) { await p.evaluate(() => AwsajPlayer.nav.go(AwsajShort.keep()[3])); await p.waitForTimeout(500); await p.screenshot({ path: SHOT + '/short-board-A.png' }); }

  // B, C, D change the review set
  await p.evaluate(() => AwsajShort.open()); await p.waitForTimeout(300);
  const reviewOf = async k => {
    await p.click(`#shBox [data-opt=${k}]`);
    await p.waitForFunction(() => document.querySelector('#shPlan .shpart'), null, { timeout: 30000 }); await p.waitForTimeout(300);
    return p.evaluate(() => { const r = document.querySelector('#shPlan [data-part=review], #shPlan [data-part=practice]');
      return { kind: r.dataset.part, first: document.querySelector('#shPlan .shpart').dataset.part, blocks: [...r.querySelectorAll('.shblk')].map(x => x.innerText.split(' · ')[0]), items: r.querySelectorAll('.shit').length }; });
  };
  const rB = await reviewOf('B');
  ok(rB.blocks.join(',') === 'Warm-up,Check slides,Get ready,Homework' && rB.items === 4, 'B: warm-up, Check, 2 Get ready problems: ' + JSON.stringify(rB));
  if (SHOT) await p.screenshot({ path: SHOT + '/short-panel-B.png' });
  const rC = await reviewOf('C');
  ok(rC.blocks.join(',') === 'Warm-up,Yesterday\'s practice,Get ready,Homework' && rC.items === 5, 'C: warm-up, yesterday, 1 Get ready: ' + JSON.stringify(rC));
  const rD = await reviewOf('D');
  ok(rD.first === 'teach' && rD.kind === 'practice' && rD.blocks.join(',') === 'You Do 2-4,Extra Practice,Exit ticket', 'D: teach first, then practice: ' + JSON.stringify(rD));
  ok(await p.evaluate(() => /Best one after the other/.test(document.querySelector('#shBox [data-opt=D]').innerText)), 'D says: best one after the other, not as a swap');
  const dKeep = await p.evaluate(() => AwsajShort.keep().map(i => AwsajPlayer.slides[i].dataset.sec));
  ok(dKeep[1] === 'Warm-up' && !dKeep.includes('Exit') && dKeep.length === 9, 'D teaching: the warm-up first, no exit ticket: ' + dKeep.join(','));
  // a resource switched off is saved too
  await p.click('#shBox input[data-res=xp]'); await p.waitForTimeout(500);
  ok(await p.evaluate(() => JSON.parse(localStorage.getItem('awsajShort')).res.D.xp === false), 'switching a part off is saved');
  await p.click('#shBox input[data-res=xp]'); await p.waitForTimeout(300);

  // saved: reload
  await p.click('#shBox [data-opt=A]'); await p.waitForTimeout(300);
  await p.reload(); await ready(); await p.waitForTimeout(1200);
  const after = await p.evaluate(() => ({ opt: AwsajShort.opt(), on: AwsajShort.on(), n: AwsajShort.keep().length, chip: !!(document.querySelector('#shChip') && document.querySelector('#shChip').offsetWidth) }));
  ok(after.opt === 'A' && after.on && after.n === 9 && after.chip, 'after a reload: option A and the short board are back ' + JSON.stringify(after));

  // print: the short set
  await p.evaluate(() => AwsajNav.openPrint()); await p.waitForTimeout(400);
  const pm = await p.evaluate(() => { const b = document.getElementById('navPrintBox'); return { go: !!b.querySelector('[data-shortgo]'), rows: [...b.querySelectorAll('input[data-shortk]')].map(i => i.dataset.shortk + ':' + i.checked), first: (b.querySelector('.npb > *') || {}).innerText || '' }; });
  ok(pm.go && pm.rows.join(',') === 'slides:true,fold:true,sheets:true' && /Short lesson · A/.test(pm.first), 'Print offers the short set first: ' + JSON.stringify(pm));
  if (SHOT) await p.screenshot({ path: SHOT + '/short-print-menu.png' });
  const [pop] = await Promise.all([ctx.waitForEvent('page'), p.click('#navPrintBox [data-shortgo]')]);
  await pop.waitForFunction(() => document.getElementById('ppbar'), null, { timeout: 60000 }); await pop.waitForTimeout(1500);
  const doc = await pop.evaluate(() => ({
    t: document.querySelectorAll('.tpage').length, ts: document.querySelectorAll('.tpage .ts').length, f: document.querySelectorAll('.fold').length,
    fb: [...document.querySelectorAll('.fold')].map(f => f.querySelectorAll('.it .bn').length + ':' + f.querySelectorAll('.tg').length + ':' + !!f.querySelector('.ia') + ':' + !!f.querySelector('.top .shs section')),
    rot: getComputedStyle(document.querySelector('.fold .top')).transform, ks: document.querySelectorAll('.fold .ks').length,
    fit: [...document.querySelectorAll('.fold .its')].every(x => x.scrollHeight <= x.clientHeight + 2),
    q: [...document.querySelectorAll('.shsh .page')].map(pg => [...pg.querySelectorAll('[data-q]')].map(x => x.dataset.q).join(',')),
    sheetTitles: [...document.querySelectorAll('.shsh .page .title')].map(x => x.textContent.trim()) }));
  ok(doc.t === 5 && doc.ts === 9, `teaching slides, 2 on a page (${doc.t} pages, ${doc.ts} slides)`);
  ok(doc.f === 4 && doc.fb[0] === '4:8:true:true' && doc.fb.slice(1).every(x => x === '1:2:true:true'), 'folded pages: warm-up (4 boxes) + 3 of yesterday, each with number, Say / Then, answer and the slide: ' + doc.fb.join(' '));
  ok(/matrix\(-1, .*0, -1/.test(doc.rot), 'the students\' half prints upside down (' + doc.rot + ')');
  ok(doc.ks === 0, 'no key skill line without its data file');
  ok(doc.fit, 'the adult half fits on every folded page');
  ok(doc.q[0] && doc.q[0].includes('warm-0') && doc.q.some((x, i) => doc.sheetTitles[i] && /Add 1s across a 10/.test(doc.sheetTitles[i]) && x.includes('youdo-0')) && doc.q.some(x => x.includes('ido-0')), 'student sheets: today\'s warm-up page, yesterday\'s You Do page, today\'s lesson pages');
  if (SHOT) { const f = await pop.$('.fold'); await f.screenshot({ path: SHOT + '/short-fold.png' }); }
  await pop.close();

  // Show all
  await p.evaluate(() => AwsajShort.setOn(false)); await p.waitForTimeout(300);
  await p.evaluate(() => { AwsajPlayer.nav.go(0); document.getElementById('next').click(); });
  ok(await p.evaluate(() => AwsajPlayer.nav.cur() === 1 && !AwsajShort.on() && /\/ 25$/.test(document.getElementById('count').textContent)), 'Show all: the full lesson again (25 slides, Next goes to slide 2)');

  // group.html
  await p.goto(B + '/lessons/g2-add-10s-across-a-100/group.html');
  await p.waitForFunction(() => window.AwsajShort && document.querySelector('#shBox.open'), null, { timeout: 30000 }).catch(() => { });
  ok(await p.evaluate(() => /index\.html#short$/.test(location.href) && !!document.querySelector('#shBox.open')), 'group.html opens the Short lesson');

  ok(!errs.length, 'no console errors: ' + errs.slice(0, 3).join(' | '));
  await b.close();
  console.log(`short_view_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
