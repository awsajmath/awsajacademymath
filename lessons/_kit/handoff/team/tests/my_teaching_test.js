// My Teaching, browser only (Tim, 16 Dec; home/teaching.js). Design: 10 questions + mockups, progress-page/simple/.
//   python3 -m http.server PORT   (repo root)   then   node lessons/_kit/handoff/team/tests/my_teaching_test.js PORT [shots-dir]
// UX redesign 19 Dec (mockups 36 B / 37 / 38 / 10c): bands that fold and pin, the Upcoming assessment strip, This week
// (big today tile), Lessons to the end (milestones), pop-ups, the grouping guidance; the calendar moved (G3 OA now ends
// Wed 6 Jan 2027, W15 has 4 days), so the stop / test-day / new-domain days follow it. 21 Dec: assessments on their own pacing days (OA domain assessment Sun 10 Jan).
// Checks: the My Teaching button opens the page; no sign-in and nothing sent to the tracker; the set-up (name, grades I
// teach, groups, the calendar grade of an intervention group, the note on top); Taught | Skip on day blocks and on the
// shared lesson rows (yellow / red, tap again to undo); days behind; test days from the calendar (move one, put it back);
// the stop pop-up (stop with the grade is suggested / keep going); the test days take over the card (domain test a must,
// strand test again optional); ONE pop-up for all groups at a new domain; the link for another computer; a phone width.
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const args = process.argv.slice(2), PORT = +(args.find(a => /^\d+$/.test(a)) || 8841), B = `http://127.0.0.1:${PORT}/`, SHOTS = args.find(a => !/^\d+$/.test(a));
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
(async () => {
  const b = await chromium.launch(), ctx = await b.newContext({ viewport: { width: 1366, height: 950 }, deviceScaleFactor: SHOTS ? 2 : 1 });
  await ctx.addInitScript(() => { try { window.AWSAJ_TODAY = localStorage.getItem('__today') || '2026-11-17'; } catch (e) { } });
  const p = await ctx.newPage(), errs = [], tracker = [];
  p.on('pageerror', e => errs.push(String(e))); p.on('request', r => { if (/workers\.dev|\/api\//.test(r.url())) tracker.push(r.url()); });
  const shot = async n => { if (SHOTS) await p.screenshot({ path: SHOTS + '/' + n + '.png' }); };
  const day = async d => { await p.evaluate(d => localStorage.setItem('__today', d), d); await p.reload(); await p.waitForSelector('[data-mt-page]'); await p.waitForTimeout(900); };
  const st = () => p.evaluate(() => JSON.parse(localStorage.getItem('awsaj_my_teaching_v1') || 'null'));
  await p.goto(B + 'index.html'); await p.waitForSelector('#maTop [data-nav="track"]');
  ok(await p.locator('#maTop .pg-top').count() === 0, 'the old Progress button is off the top bar');
  await p.click('#maTop [data-nav="track"]'); await p.waitForSelector('[data-mt-page]'); await p.waitForSelector('[data-mt-start]');
  const txt0 = await p.locator('[data-mt-page]').innerText();
  ok(/Set up your groups/.test(txt0) && /Saved on this computer only/i.test(txt0), 'empty page: set up + saved on this computer only');
  ok(!/sign in/i.test(await p.locator('body').innerText()), 'no sign-in anywhere on the page');
  // ----- the set-up
  await p.click('[data-mt-start]'); await p.waitForSelector('[data-mt-dialog="setup"]');
  ok(/every new unit, strand or domain/.test(await p.locator('[data-mt-note]').innerText()) && /change them at any time/.test(await p.locator('[data-mt-note]').innerText()), 'set-up note: check at every unit/strand/domain, change any time');
  ok(await p.locator('[data-mt-save]').isDisabled(), 'Save waits for a group name');
  await p.fill('[data-mt-f="name"]', 'Mr Tim · 5T'); await p.click('[data-mt-grade="G3"]');
  await p.fill('[data-mt-setup-group="0"] [data-mt-f="gname"]', 'Tigers');
  ok(await p.locator('[data-mt-setup-group="0"] [data-mt-f="grade"]').inputValue() === 'G3', 'one grade ticked: the group gets that grade');
  await p.selectOption('[data-mt-setup-group="0"] [data-mt-f="pace"]', 'Priority');
  await p.click('[data-mt-add]'); await p.fill('[data-mt-setup-group="1"] [data-mt-f="gname"]', 'Falcons');
  await p.selectOption('[data-mt-setup-group="1"] [data-mt-f="path"]', 'iv');
  ok(await p.locator('[data-mt-save]').isDisabled(), 'Save waits for the strand and starting place');
  await p.selectOption('[data-mt-setup-group="1"] [data-mt-f="strand"]', 'multiplication-division-operations');
  await p.selectOption('[data-mt-setup-group="1"] [data-mt-f="start"]', 'G1');
  ok(await p.locator('[data-mt-setup-group="1"] [data-mt-f="follow"]').inputValue() === 'G3', 'one grade: "Follows the calendar of" fills in');
  await p.click('[data-mt-grade="G4"]');   // now two grades
  await p.click('[data-mt-add]'); await p.fill('[data-mt-setup-group="2"] [data-mt-f="gname"]', 'Lions');
  await p.selectOption('[data-mt-setup-group="2"] [data-mt-f="path"]', 'iv'); await p.selectOption('[data-mt-setup-group="2"] [data-mt-f="strand"]', 'fractions-decimals-percentages'); await p.selectOption('[data-mt-setup-group="2"] [data-mt-f="start"]', 'G2');
  ok(await p.locator('[data-mt-setup-group="2"] [data-mt-f="follow"]').inputValue() === '' && await p.locator('[data-mt-save]').isDisabled(), 'several grades: the calendar grade must be chosen (Save waits)');
  await shot('1-set-up');
  await p.click('[data-mt-setup-group="2"] .mt-x'); await p.click('[data-mt-save]'); await p.waitForSelector('[data-mt-group]');
  let S = await st();
  ok(S.name === 'Mr Tim · 5T' && S.grades.join() === 'G3,G4' && S.groups.length === 2 && S.groups[1].follow === 'G3' && S.groups[1].path === 'iv', 'saved: name, grades, two groups');
  ok(!/"(student|students|pin|password|token)"/i.test(JSON.stringify(S)), 'the saved data has no student, PIN or sign-in fields');
  const [A, F] = S.groups.map(g => g.id);
  // ----- a normal teaching day (Tue 17 Nov, inside Grade 3 Operations & Algebraic Thinking; Thu 19 Nov is a unit assessment's own day, so lessons go on Tue and Wed)
  await p.evaluate(([A, F]) => { AwsajTeaching.store.patch(A, { since: '2026-11-08' }); AwsajTeaching.store.patch(F, { since: '2026-11-08' }); }, [A, F]); await p.waitForTimeout(300);
  const card = `[data-mt-group="${A}"]`;
  ok(/days? behind/.test(await p.locator(card + ' [data-mt-status]').innerText()), 'a group with unmarked past lessons is "N days behind the calendar"');
  const todayB = card + ' [data-mt-today]';
  ok(await p.locator(todayB + ' .ll-pdf').count() >= 1 && await p.locator(todayB + ' .ll-b.pri').count() >= 1 && await p.locator(todayB + ' .mt-ts').count() >= 1 && await p.locator(card + ' .mt-day2 .mt-ts').count() === 0, "big today tile: PDF, Slides and Taught | Skip; the other day tiles have no Taught | Skip");
  ok(await p.locator(card + ' .mt-day2').count() >= 3, 'This week: the other school days as smaller tiles');
  ok(/THU\s*19\s*SUGGESTED\s*UNIT\s*End of unit assessment/i.test(await p.locator(card + ' .mt-week').innerText()), 'the unit assessment has its own day this week (audit #11)');
  const firstSec = await p.locator(card + ' .mt-bbody > *').first().getAttribute('data-mt-up');
  ok(firstSec === '1', 'the Upcoming assessment strip comes first in the band');
  const rows = card + ' [data-mt-week-rows] .ll-ls';
  ok(await p.locator(rows).count() >= 2, "this week's lesson rows are open right below the day blocks");
  ok((await p.locator(rows + ' .mt-ts.two').first().innerText()).replace(/\s+/g, ' ').trim() === '✓ Taught Skip', 'the button shows both words: Taught | Skip');
  const k0 = await p.locator(todayB + ' .mt-tt').first().textContent();
  const r0 = p.locator(rows).filter({ hasText: k0 }).first();
  await r0.locator('[data-mt-do="t"]').click(); await p.waitForSelector(rows + ' .mt-ts.taught');
  ok(await p.locator(todayB + ' .mt-tag.taught').count() === 1, "the day block shows the lesson as taught");
  const bg = await p.locator(rows + ' .mt-ts.taught').first().evaluate(e => getComputedStyle(e).backgroundColor + '|' + getComputedStyle(e).boxShadow);
  ok(/255, 210, 63/.test(bg) && bg.split('|')[1] !== 'none', 'Taught is sunny yellow with a glow');
  ok(/Taught 1 of/.test(await p.locator(card + ' .mt-week .mt-sech .mt-sr').innerText()), 'This week counts one taught lesson');
    ok(await p.locator(rows).count() >= 2 && await p.locator(rows + ' .mt-ts').count() === await p.locator(rows).count(), "this week's rows: each has Taught | Skip in front");
  ok(await p.locator(rows + ' .ll-pdf').count() >= 1 && /More resources/.test(await p.locator(rows).first().innerText()), 'the rows are the site\'s shared lesson rows (PDF, Slides, More resources)');
  await p.locator(rows).filter({ has: p.locator('.mt-ts.two') }).first().locator('[data-mt-do="s"]').click(); await p.waitForSelector(rows + ' .mt-ts.skipped');
  const red = await p.locator(rows + ' .mt-ts.skipped').first().evaluate(e => getComputedStyle(e).backgroundColor + '|' + getComputedStyle(e).boxShadow);
  ok(/229, 72, 58/.test(red) && red.split('|')[1] !== 'none', 'Skipped is red with a glow');
  ok(/come back to \(1\)/.test(await p.locator(card).innerText()), 'a skipped lesson is on the list to come back to');
  await shot('2-group-cards');
  await p.click(rows + ' .mt-ts.skipped'); await p.waitForTimeout(200);
  ok(await p.locator(card + ' .mt-ts.skipped').count() === 0, 'tap Skipped again: undone');
  // test days come from the calendar; one can be moved for a group and put back
  // the milestones: hover a lesson shows its pop-up (the shared row with Taught | Skip); a click keeps one open
  const ms1 = p.locator(card + ' .mt-m.lesson button.mt-mb, ' + card + ' .mt-m.today button.mt-mb').first(); await ms1.hover(); await p.waitForTimeout(150);
  ok(await p.locator(card + ' [data-mt-popkind="lesson"] .ll-ls .mt-ts').count() === 1, 'hover a lesson on the line: its pop-up has the shared row with Taught | Skip');
  await p.mouse.move(2, 2); await p.waitForTimeout(450);
  ok(await p.locator(card + ' [data-mt-pop]').count() === 0, 'moving away closes a hover pop-up');
  const dom = card + ' [data-mt-popat^="a:exam:"]', pop = card + ' [data-mt-pop]';
  await p.click(dom); await p.mouse.move(2, 2); await p.waitForTimeout(450);
  ok(await p.locator(pop).count() === 1 && /Wed 6 Jan/i.test(await p.locator(pop).innerText()), 'click the domain assessment: the pop-up stays open; its day comes from the calendar (Wed 6 Jan)');
  ok(await p.locator(pop + ' .mt-3b .mt-3p').count() === 3 && await p.locator(pop + ' [data-mt-give]').count() === 1, 'assessment pop-up: Paper | On the board | Key and Mark given');
  await p.click(pop + ' .mt-link'); await p.fill(pop + ' input[type=date]', '2027-01-05'); await p.waitForSelector(pop + ' .mt-moved');
  ok(/You moved this\. Calendar says Wed 6 Jan/i.test(await p.locator(pop).innerText()), 'a moved assessment day says so');
  await p.click(pop + ' .mt-moved .mt-link'); await p.waitForTimeout(200);
  ok(await p.locator(pop + ' .mt-moved').count() === 0, 'Put it back');
  await p.keyboard.press('Escape'); await p.waitForTimeout(150);
  ok(await p.locator(pop).count() === 0 && await p.locator('[data-mt-page]').count() === 1, 'Escape closes the pop-up and stays on the page');
  await p.click(card + ' [data-mt-popat^="a:strand2:"]');
  ok(/Suggested/i.test(await p.locator(pop).innerText()), 'the strand assessment again is suggested (re-audit 20 Dec: was "Optional")');
  await p.keyboard.press('Escape');
  ok(await p.locator(card + ' .mt-up .mt-3b .mt-3p').count() === 3 && /Coming up/i.test(await p.locator(card + ' .mt-up').innerText()), 'the Upcoming assessment strip: the three-part button and Coming up');
  ok(/Weekly quiz/.test(await p.locator(card + ' .mt-coming').innerText()), 'Coming up includes the weekly quizzes');
  // fold, open, pin: saved on this device
  await p.click('[data-mt-fold-all]'); await p.waitForTimeout(200);
  ok(await p.locator('[data-mt-folded]').count() === 2, 'Fold all folds every group');
  const fh = await p.locator(card).evaluate(e => e.getBoundingClientRect().height);
  ok(fh <= 140, 'a folded group is about 124 px (' + Math.round(fh) + ')');
  await p.click(`[data-mt-pin="${A}"]`); await p.click('[data-mt-fold-all]'); await p.waitForTimeout(200);
  ok(await p.locator(card + '[data-mt-open-band]').count() === 1, 'a pinned group stays open on Fold all');
  await p.reload(); await p.waitForSelector('[data-mt-group]'); await p.waitForTimeout(600);
  ok(await p.locator(card + '[data-mt-open-band]').count() === 1 && await p.locator(`[data-mt-group="${F}"][data-mt-folded]`).count() === 1, 'fold and pin are saved on this device');
  await p.click('[data-mt-open-all]'); await p.waitForTimeout(200);
  // How grouping works: the grouping guidance
  await p.click(card + ' [data-mt-how]'); await p.waitForSelector('[data-mt-dialog="guide"]');
  ok(/Make 1 to 3 groups/.test(await p.locator('[data-mt-dialog="guide"]').innerText()) && /generally best/i.test(await p.locator('[data-mt-dialog="guide"]').innerText()), 'How grouping works opens the grouping guidance');
  await p.keyboard.press('Escape'); await p.waitForTimeout(150);
  ok(await p.locator('[data-mt-dialog]').count() === 0 && await p.locator('[data-mt-page]').count() === 1, 'Escape closes the guidance and stays on the page');
  // the intervention group follows the Grade 3 calendar; its first step is Form A (audit #42), then the lessons
  ok(/Give the strand assessment \(Form A\)/.test(await p.locator(`[data-mt-group="${F}"]`).innerText()), 'the one next step: Form A before the first lesson');
  await p.evaluate(F => { const g = AwsajTeaching.store.get().groups.find(x => x.id === F); AwsajTeaching.store.give(F, 'strand:' + g.strand + ':d:1', 'g'); }, F); await p.waitForTimeout(300);
  // audit 3: after Form A the card asks for the start grade and the path, then the lessons start
  ok(/Choose the start grade/.test(await p.locator(`[data-mt-group="${F}"]`).innerText()), 'after Form A: the start grade is asked'); await p.locator(`[data-mt-group="${F}"] [data-ns-do="grade"]`).last().click(); await p.locator(`[data-mt-group="${F}"] [data-ns-do="place"]`).click(); await p.waitForTimeout(300);
  ok(/follows the Grade 3 calendar/i.test(await p.locator(`[data-mt-group="${F}"]`).innerText()) && await p.locator(`[data-mt-group="${F}"] [data-mt-today] .ll-pdf`).count() === 1, 'the intervention group follows its calendar grade and has a lesson today');
  // both tests at the end of a domain are required for an Intervention group (Tim, 25 Dec): the strand retest (Form B) on the
  // school day before, then the grade level domain assessment; no lesson on those two days
  const both = await p.evaluate(async F => { const T = AwsajTeaching, g = T.store.get().groups.find(x => x.id === F), D = await AwsajProgressPage.loadAll(), v = T.view(g, D), A = T.assess(v, D);
    const e = A.all.filter(x => !x.prev && (x.kind === 'strand2' || x.kind === 'domain')); return { e: e.map(x => x.date + ' ' + x.kind + ' ' + (x.req ? 'req' : 'sug')), form: (e[0].files || {}).paper || '', on: v.seq.filter(q => e.some(x => x.date === q.date)).length }; }, F);
  ok(both.e.join() === '2027-01-05 strand2 req,2027-01-06 domain req' && /\/B\.pdf$/.test(both.form) && both.on === 0, 'Intervention group: strand retest Tue 5 Jan and domain assessment Wed 6 Jan, both required, no lesson on them ' + JSON.stringify(both));
  // ----- the assessment day (Sun 10 Jan: Grade 3 Operations & Algebraic Thinking's domain assessment on its own day in the
  // pacing, the school day after its last lessons). Its lessons ended on Wed 6, so the stop pop-up opens too: Keep going for now
  await day('2027-01-06');   // S01 B (23 Dec): the domain assessment is on the last school day of its domain
  if (await p.locator('[data-mt-dialog="stop"]').count()) { await p.click('[data-mt-keep]'); await p.waitForTimeout(300); }
  if (await p.locator('[data-mt-dialog="next"]').count()) { await p.keyboard.press('Escape'); await p.waitForTimeout(300); }   // a new domain starts too: Ask me later
  ok(await p.locator(card + ' [data-mt-due]').count() === 1, 'assessment day: the Upcoming assessment strip says it is due');
  await p.click(card + ' [data-mt-today] [data-mt-popat^="a:exam:"]'); await p.waitForSelector(card + ' [data-mt-pop]');
  await p.click(card + ' [data-mt-pop] [data-mt-give]'); await p.waitForTimeout(200);
  ok((await st()).groups[0].given['exam:G3:1'] === 'g', 'Mark given (from the day tile pop-up) is saved');
  await shot('4-test-days');
  // ----- the lessons ended (Sun 10 Jan) and the group has lessons left: the stop pop-up
  await p.evaluate(() => { const g = AwsajTeaching.store.get().groups[0]; AwsajTeaching.store.patch(g.id, { keep: {} }); });
  await day('2027-01-10'); await p.waitForSelector('[data-mt-dialog="stop"]');
  const stopT = await p.locator('[data-mt-dialog="stop"]').innerText();
  ok(/Tigers has \d+ lessons left/.test(stopT) && /SUGGESTED\s*Stop with the grade/i.test(stopT) && /Keep going until finished/.test(stopT), 'stop pop-up: stop with the grade is suggested, keep going is offered');
  await shot('3-stop-pop-up');
  await p.click('[data-mt-keep]'); await p.waitForTimeout(300);
  ok(/still teaching/.test(await p.locator(card + ' [data-mt-status]').innerText()), 'Keep going: the group stays on its domain');
  await p.evaluate(A => { const g = AwsajTeaching.store.get().groups.find(g => g.id === A); AwsajTeaching.store.patch(A, { keep: {} }); }, A); await p.waitForSelector('[data-mt-dialog="stop"]');
  await p.click('[data-mt-stop]'); await p.waitForTimeout(300);
  ok(await p.locator('[data-mt-dialog="stop"]').count() === 0 && (await st()).groups[0].stop['d:1'] === 1, 'Stop with the grade is saved');
  ok(/FRACTIONS/i.test(await p.locator(card).innerText()) && +((await p.locator(card).innerText()).match(/come back to \((\d+)\)/i) || [])[1] >= 10, 'stopped on the new domain\'s first day: the group is on the new domain, the lessons left are on the list to come back to');
  // ----- a new domain (Sun 17 Jan: Grade 3 Priority starts Fractions in W17): ONE pop-up for all grade level groups;
  // an Intervention group has its one next step instead (audit #42)
  await day('2027-01-17'); await p.waitForSelector('[data-mt-dialog="next"]');
  ok(await p.locator('[data-mt-next-group]').count() === 1, 'the pop-up lists the grade level group');
  { const n = await p.evaluate(F => AwsajNext.stepOf(AwsajNext.groupNow(F)), F); ok(n.sl === 'fractions-decimals-percentages', 'the intervention group\'s next step is in the new domain\'s strand: ' + n.title); }
  ok(/Continue grade level/.test(await p.locator(`[data-mt-next-group="${A}"] .mt-seg .on`).innerText()) , 'each group is filled in: continue its pathway');
  await shot('5-all-groups-pop-up');
  await p.click('[data-mt-confirm]'); await p.waitForTimeout(400); S = await st();
  ok(await p.locator('[data-mt-dialog="next"]').count() === 0 && S.groups[0].ok['d:2'] === 1, 'Confirm saves every group');
  ok(/Fractions/i.test(await p.locator(card + ' .mt-what').innerText()), 'the grade level group is on the new domain');
  await p.reload(); await p.waitForSelector('[data-mt-group]'); await p.waitForTimeout(600);
  ok(await p.locator('[data-mt-dialog]').count() === 0, 'no pop-up again after Confirm');
  await shot('6-new-domain');
  // ----- another computer: the link carries everything
  await p.click('[data-mt-open-share]'); const link = await p.locator('[data-mt-link]').inputValue();
  ok(/#my=[A-Za-z0-9_-]+$/.test(link), 'Use on another computer gives a link');
  await shot('7-another-computer');
  const ctx2 = await b.newContext({ viewport: { width: 390, height: 800 } }); const q = await ctx2.newPage();
  await q.goto(link); await q.waitForSelector('[data-mt-group]');
  const S2 = await q.evaluate(() => JSON.parse(localStorage.getItem('awsaj_my_teaching_v1')));
  ok(S2.groups.length === 2 && S2.name === 'Mr Tim · 5T' && Object.keys(S2.groups[0].marks).length === Object.keys(S.groups[0].marks).length, 'the link opens the same groups and marks on another computer');
  ok(!/#my=/.test(q.url()), 'the link is cleared from the address bar');
  ok(await q.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), '390 px: no sideways scroll');
  await q.goto('about:blank'); await q.goto(link); await q.waitForSelector('[data-mt-incoming]');
  ok(/already has groups/.test(await q.locator('[data-mt-incoming]').innerText()), 'a computer that already has groups is asked first');
  ok(tracker.length === 0, 'nothing is sent to the tracker or any API: ' + tracker.slice(0, 2).join(' '));
  ok(errs.length === 0, 'no page errors: ' + errs.slice(0, 2).join(' | '));
  await b.close();
  console.log(`my_teaching_test: ${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})().catch(e => { console.log('CRASH', e.message.split('\n').slice(0, 6).join('\n')); process.exit(2); });
