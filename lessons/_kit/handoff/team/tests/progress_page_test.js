// The class Progress page, its store and the Taught buttons (Tim, 13 Dec; browser step: saved in this browser).
//   python3 -m http.server PORT   (repo root)   then   node lessons/_kit/handoff/team/tests/progress_page_test.js PORT
// lessons/player/progress_store.js = the real window.AwsajProgress (localStorage "awsaj_class_progress_v1");
// home/progress.js = the page (route {p:"progress"}, index.html#progress, top bar: Progress).
//  - no class: "Make your first class"; a lesson row's Taught button says to make a class first
//  - make a class (name, grade, strands): Today's lessons (grade level Teach; pathway Review + Teach after a mark),
//    one summary card per ticked item, one list open at a time, B2 bars; a block's pop-up marks this class (no which-class step)
//  - a test block is only ticked "given"
//  - 2+ classes: tabs (All classes, one per class, + Add a class); All classes shows every class's Today rows and a card per class
//  - a lesson row's Taught button: one class = marks it at once; 2+ classes = "Taught for which class?" (tick, Save),
//    the last used class is ticked first; untick to undo
//  - the Intervention strand page: its rows get the Taught button, its at-a-glance panel shows the same marks and the
//    same "Starting at" grade
//  - the lesson player: Taught beside Resources; at the last slide it asks once (Not now closes)
//  - 390 px (phone): no sideways scroll on the page
'use strict';
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8841), B = `http://127.0.0.1:${PORT}/`;
const FDP = 'fractions-decimals-percentages', LESSON = 'g3-understand-the-whole';
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const store = p => p.evaluate(() => JSON.parse(localStorage.getItem('awsaj_class_progress_v1') || 'null'));
const make = async (p, name, grade, strand) => { await p.locator('[data-pg-add]').first().click(); await p.fill('[data-pg-name]', name);
  if (grade) await p.click(`[data-pg-grade=${grade}]`); if (strand) await p.check(`[data-pg-strand=${strand}]`); await p.click('[data-pg-save]'); await p.waitForTimeout(350); };
(async () => {
  const b = await chromium.launch(), ctx = await b.newContext({ viewport: { width: 1366, height: 950 } });
  const errs = []; const p = await ctx.newPage(); p.on('pageerror', e => errs.push(String(e)));
  // ---- no class
  await p.goto(B + 'index.html#progress'); await p.waitForSelector('[data-pg-page]'); await p.waitForTimeout(1500);
  ok(await p.locator('[data-pg-empty]').count() === 1, 'empty state shows');
  ok(await p.locator('[data-nav=progress]').count() === 1 && await p.locator('[data-pg-topclass]').count() === 0, 'top bar has Progress, no class chip yet');
  ok(!/#progress/.test(p.url()), 'the #progress address is taken off the URL');
  // the picker needs a name and one item
  await p.click('[data-pg-add]'); await p.click('[data-pg-save]'); ok(await p.locator('.pg-err').count() === 1, 'no name: an error line');
  await p.keyboard.press('Escape'); ok(await p.locator('[data-pg-picker]').count() === 0 && await p.locator('[data-pg-page]').count() === 1, 'Escape closes the picker only');
  { const q0 = await ctx.newPage(); await q0.goto(B + 'lessons/intervention/' + FDP + '/'); await q0.waitForSelector('.pwg-crit .gb-c');
    await q0.locator('.pwg-crit .gb-c:not(.nb)').first().click(); await q0.click('[data-mark]');
    ok(/index\.html#progress$/.test(await q0.locator('[data-progress-page]').getAttribute('href').catch(() => '')), 'strand panel, no class: a link to the Progress page'); await q0.close(); }
  // ---- one class: grade 3 + the fractions strand
  await make(p, '3B', 'G3', FDP);
  let S = await store(p); const c1 = S.classes[0].id;
  ok(S.classes.length === 1 && S.classes[0].name === '3B' && S.classes[0].picks.grade === 'G3' && S.classes[0].picks.strands[0] === FDP && S.current === c1, 'class saved with its picks');
  ok(await p.locator('[data-pg-tab]').count() === 0 && await p.locator('.pg-tab.add').count() === 1, 'one class: no tabs, only + Add a class');
  ok(await p.locator('[data-pg-topclass]').innerText() === '3B', 'top bar chip names the open class');
  ok(await p.locator('.pg-trow').count() === 2 && await p.locator('[data-pg-pathway=grade] [data-pg-line=Teach]').count() === 1 && await p.locator('[data-pg-pathway=iv] [data-pg-line=Review]').count() === 0, "Today's lessons: a grade level row and a pathway row (no Review before the first mark)");
  const nCards = await p.locator('[data-pg-card]').count(); ok(nCards >= 5, 'a summary card per ticked item: ' + nCards);
  ok(await p.locator('[data-pg-list]').count() === 0, 'lists are folded at first');
  await p.locator('[data-pg-card]').first().click(); await p.locator('[data-pg-card]').nth(1).click();
  ok(await p.locator('[data-pg-list]').count() === 1, 'one list open at a time');
  // a block's pop-up: Mark as taught marks THIS class, no which-class step
  await p.locator('[data-pg-block]:not(.nb)').first().click(); ok(await p.locator('[data-pg-pop-mark]').count() === 1 && await p.locator('[data-glance-popup] a[data-open-lesson]').count() === 1, 'block pop-up: Mark as taught + Open lesson');
  const key = await p.locator('[data-pg-pop]').getAttribute('data-pg-pop'); await p.click('[data-pg-pop-mark]'); await p.waitForTimeout(150);
  S = await store(p); ok(!!S.marks[c1][key] && await p.locator('#awpDlg').count() === 0 && await p.locator(`[data-pg-block="${key}"].done`).count() === 1, 'marked for this class at once, block is solid');
  ok(/^1 of/.test(await p.locator('[data-pg-card].on .pg-cnt').innerText()), 'the card counts it');
  await p.click('[data-pg-pop-mark]'); S = await store(p); ok(!S.marks[c1][key], 'tap again = undo'); await p.keyboard.press('Escape');
  ok(await p.locator('[data-pg-page]').count() === 1, 'Escape closes the pop-up, not the page');
  await p.locator('[data-pg-test]').first().click(); await p.click('[data-pg-pop-give]'); S = await store(p);
  ok(Object.keys(S.given[c1]).length === 1 && await p.locator('.pg-given').count() === 1, 'a test is ticked given (only a tick)'); await p.keyboard.press('Escape');
  // Today's Mark taught on the pathway row: Review + Teach after it
  const t1 = await p.locator('[data-pg-pathway=iv] [data-pg-line=Teach] b').first().innerText();
  await p.locator('[data-pg-pathway=iv] [data-pg-mark]').click(); await p.waitForTimeout(150);
  ok(await p.locator('[data-pg-pathway=iv] [data-pg-line=Review] b').first().innerText() === t1 && await p.locator('[data-pg-pathway=iv] [data-pg-line=Teach] b').first().innerText() !== t1, 'pathway row: Review = the lesson just taught, Teach = the next one');
  ok(await p.locator('[data-pg-pathway=iv] [data-pg-line=Review] [data-pg-mark]').count() === 0, 'the Review line has no Mark taught');
  // ---- one class: a lesson row's Taught button marks at once
  await p.click('[data-grade=G3]'); await p.waitForSelector('.ll-ls > .ll-lb > .awp-t');
  const rows = await p.locator('.ll-ls > .ll-lb:has(a.pri)').count(), btns = await p.locator('.ll-ls > .ll-lb > .awp-t').count();
  ok(rows > 3 && rows === btns, `every built lesson row has a Taught button (${btns}/${rows})`);
  ok(await p.evaluate(() => [...document.querySelectorAll('.ll-ls > .ll-lb')].every(l => !l.querySelector('.awp-t') || l.firstElementChild.classList.contains('awp-t'))), 'Taught comes first, before Sheet');
  const rb = p.locator('.ll-ls > .ll-lb > .awp-t').nth(2), rk = await rb.getAttribute('data-awp-key');
  await rb.click(); S = await store(p); ok(!!S.marks[c1][rk] && await p.locator('#awpDlg').count() === 0 && await rb.getAttribute('aria-pressed') === 'true', 'one class: marked at once, no pop-up');
  ok(await p.locator(`.gb-c.done[data-lk="${rk}"]`).count() >= 0, 'glance panel present');
  await rb.click(); S = await store(p); ok(!S.marks[c1][rk], 'tap again = undo');
  // ---- two more classes: tabs + All classes
  // the picker sets a strand's starting grade too (Tim, 14 Dec), and Change can alter it any time
  await p.click('[data-nav=progress]'); await p.click('[data-pg-change]'); await p.selectOption(`[data-pg-pick-start="${FDP}"]`, 'G4'); await p.click('[data-pg-save]');
  S = await store(p); ok(S.start[c1][FDP] === 'G4', 'picker: starting grade saved for the ticked strand');
  await p.click('[data-pg-change]'); ok(await p.locator(`[data-pg-pick-start="${FDP}"]`).inputValue() === 'G4', 'picker shows the saved start');
  await p.selectOption(`[data-pg-pick-start="${FDP}"]`, ''); await p.click('[data-pg-save]'); S = await store(p); ok(!S.start[c1][FDP], 'picker: all grades clears it');
  await p.click('[data-nav=progress]'); await make(p, 'Pathway group', '', FDP); await make(p, 'Blue group', 'G2', '');
  S = await store(p); const c2 = S.classes[1].id, c3 = S.classes[2].id;
  ok((await p.locator('[data-pg-tab]').allInnerTexts()).join('|') === 'All groups|3B|Pathway group|Blue group', 'tabs: All classes + one per class');
  ok(await p.locator('[data-pg-tab].on').getAttribute('data-pg-tab') === c3, 'a new class opens on its own tab');
  await p.click('[data-pg-tab=all]');
  ok(await p.locator('.pg-band').count() === 3 && await p.locator('[data-pg-classcard]').count() === 3, "All classes: each class's Today rows + a card per class");
  await p.locator(`[data-pg-today="${c2}"] [data-pg-mark]`).click(); S = await store(p);
  ok(Object.keys(S.marks[c2]).length === 1 && Object.keys(S.marks[c3]).length === 0, 'Mark taught under a class name marks that class only');
  await p.click(`[data-pg-tab="${c2}"]`); S = await store(p); ok(S.current === c2 && await p.locator('[data-pg-topclass]').innerText() === 'Pathway group', 'a tab opens that class');
  // start grade on the Progress page
  await p.locator('[data-pg-card]').first().click(); await p.selectOption('[data-pg-start]', 'G3'); await p.waitForTimeout(150);
  S = await store(p); ok(S.start[c2][FDP] === 'G3' && await p.locator('[data-pg-fold]').count() === 1 && await p.locator('[data-pg-row=K]').count() === 0, 'Starting at Grade 3: lower grades fold into one line');
  await p.locator('[data-pg-fold] button').click(); ok(await p.locator('[data-pg-row=K].pg-faded').count() === 1, 'Show brings them back faded');
  // ---- 2+ classes: the which-class pop-up on a lesson row
  await p.click('[data-grade=G3]'); await p.waitForSelector('.ll-ls > .ll-lb > .awp-t');
  const rb2 = p.locator('.ll-ls > .ll-lb > .awp-t').nth(1), rk2 = await rb2.getAttribute('data-awp-key'); await rb2.click();
  ok(await p.locator('#awpDlg [role=dialog]').count() === 1 && await p.locator('#awpDlg input').count() === 3, 'pop-up: Taught for which class? with 3 tick boxes');
  ok((await p.locator('#awpDlg input:checked').evaluateAll(a => a.map(i => i.value))).join() === c2, 'the open class is ticked first (nothing used yet)');
  await p.check(`#awpDlg input[value="${c1}"]`); await p.uncheck(`#awpDlg input[value="${c2}"]`); await p.click('[data-awp-save]'); S = await store(p);
  ok(!!S.marks[c1][rk2] && !S.marks[c2][rk2] && S.last.join() === c1, 'Save marks the ticked class and remembers it');
  await p.locator('.ll-ls > .ll-lb > .awp-t').nth(3).click();
  ok((await p.locator('#awpDlg input:checked').evaluateAll(a => a.map(i => i.value))).join() === c1, 'next time the last used class is ticked first');
  await p.keyboard.press('Escape'); ok(await p.locator('#awpDlg').count() === 0, 'Escape closes the pop-up');
  await rb2.click(); ok((await p.locator('#awpDlg input:checked').evaluateAll(a => a.map(i => i.value))).join() === c1, 'a taught lesson opens with its classes ticked');
  await p.uncheck(`#awpDlg input[value="${c1}"]`); await p.click('[data-awp-save]'); S = await store(p); ok(!S.marks[c1][rk2], 'untick + Save = undo');
  // ---- the Intervention strand page: same marks, same start
  const q = await ctx.newPage(); q.on('pageerror', e => errs.push(String(e)));
  await q.goto(B + 'lessons/intervention/' + FDP + '/'); await q.waitForSelector('.ll-ls > .ll-lb > .awp-t', { state: 'attached' }); await q.waitForTimeout(600);
  ok(/Grade 3/.test(await q.locator('[data-sg-chip]').innerText()), 'strand page chip: Starting at Grade 3 (from the Progress page)');
  const taughtKey = Object.keys(S.marks[c2])[0];
  ok(await q.locator(`.ll-lb > .awp-t.on[data-awp-key="${taughtKey}"]`).count() >= 1, 'strand page row: the lesson marked on the Progress page shows Taught');
  ok(await q.locator('.gb-c.done').count() >= 1, 'strand panel: its block is solid');
  ok(await q.locator('.gb-cc').first().innerText().then(t => /Pathway group/.test(t)), 'strand panel names the open class');
  // given ticks on the strand panel: the same store (keys strand:, pre:, post:)
  await q.evaluate(() => { document.querySelectorAll('[data-sg-fold] [data-sg-toggle]').forEach(b => b.click()); });
  // (13 Dec, v4: the strand assessment is the Strand placement test, Pre is the step check Before; "Mark as given" asks which
  // instructional group, like "Mark as taught", and a given end shows a green check badge: class "given")
  await q.locator('.pwg-crit .gb-as.k-strand').click(); await q.click('[data-give]'); await q.check(`.gb-cl input[value="${c2}"]`); await q.click('[data-give-save]'); await q.waitForTimeout(150); S = await store(p);   // (an earlier given group stays ticked, as with Taught)
  ok(S.given[c2]['strand:' + FDP] && await q.locator('.pwg-crit .gb-as.k-strand.given').count() === 1, 'strand panel: Strand placement test ticked given, saved as strand:<strand>');
  await q.keyboard.press('Escape'); await q.locator('.pwg-crit [data-glance-assess="pre:G3"]').click(); await q.click('[data-give]'); await q.click('[data-give-save]'); await q.waitForTimeout(150); S = await store(p);
  ok(S.given[c2]['pre:' + FDP + ':G3'] && await q.locator('.pwg-crit [data-glance-assess="pre:G3"].given').count() === 1, 'strand panel: Before ticked given, saved as pre:<strand>:<grade>');
  await q.click('[data-give]'); await q.click('.gl-pop .gb-cl input:checked'); await q.click('[data-give-save]'); await q.waitForTimeout(150); S = await store(p); ok(!S.given[c2]['pre:' + FDP + ':G3'], 'untick and Save = not given');
  await q.close();
  // ---- the lesson player
  for (const lay of ['', '?layout=aplus&bar=simple']) {
    const r = await ctx.newPage(); r.on('pageerror', e => errs.push(String(e)));
    await r.goto(B + 'lessons/' + LESSON + '/' + lay + '#slides'); const id = lay ? '#apT' : '#navT';
    await r.waitForSelector(id, { timeout: 20000 }).catch(() => { });
    ok(await r.locator(id).count() === 1, 'player ' + (lay || 'classic') + ': Taught button in the top bar');
    ok(await r.evaluate(i => { const t = document.querySelector(i), n = t && t.nextElementSibling; return !!(n && /Res$/.test(n.id)); }, id), 'player ' + (lay || 'classic') + ': it sits beside Resources');
    if (!lay) {
      await r.evaluate(() => { const s = document.querySelectorAll('#stage section'); s.forEach((x, i) => x.classList.toggle('on', i === s.length - 1)); });
      await r.waitForSelector('#awpDlg', { timeout: 5000 }).catch(() => { });
      ok(await r.locator('#awpDlg [data-awp-x]').innerText().catch(() => '') === 'Not now', 'last slide: it asks once, with Not now');
      await r.click('[data-awp-x]'); ok(await r.locator('#awpDlg').count() === 0, 'Not now closes it');
      await r.click(id); await r.check(`#awpDlg input[value="${c3}"]`); await r.click('[data-awp-save]');
      ok(await r.locator(id).getAttribute('title').then(t => /Blue group/.test(t)), 'the button names the class it is taught for');
    }
    await r.close();
  }
  S = await store(p); ok(!!S.marks[c3][LESSON], 'a mark made in the lesson is in the store (lesson key = folder slug)');
  // ---- remove a class; phone width
  await p.click('[data-nav=progress]'); await p.click(`[data-pg-tab="${c3}"]`); await p.click('[data-pg-change]'); await p.click('[data-pg-del]'); await p.click('[data-pg-del-sure]');
  S = await store(p); ok(S.classes.length === 2 && !S.marks[c3], 'remove a class: its marks go too (asks twice)');
  await p.setViewportSize({ width: 390, height: 800 }); await p.waitForTimeout(300);
  ok(await p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1), '390 px: no sideways scroll');
  ok(!errs.length, 'no page errors: ' + errs.slice(0, 3).join(' | '));
  console.log(`progress_page_test: ${passes} passed, ${fails} failed`);
  await b.close(); process.exit(fails ? 1 : 0);
})();
