// The B2 "at a glance" progress bars (Tim, 13 Dec; mockups: handoff L8 glance3 and domainglance).
//   python3 -m http.server PORT   (repo root)   then   node lessons/_kit/handoff/team/tests/glance_b2_test.js PORT
// "This strand at a glance" (lessons/intervention/pathway.js, the Fractions strand page) and "This domain at a glance"
// (index.html, MaGradeLessons: Grade 3 Domain 1 and Grade 4 Domain 3):
//  - one bar per grade / unit: Pre first, one numbered block per lesson, Post right after the last block; a long Full chain
//    bar wraps every 20 lessons; the domain's lesson numbers run 1..N through the block; week labels over the lessons
//  - gold dots: strand panel in the Full chain view only (one per critical lesson), none in the Critical path view; domain
//    panel on power standard lessons; "Critical: a power standard" in the pop-up only where the block has a dot
//  - no "connection" anywhere in the panel, its labels, its pop-ups or the view switch ("51 lessons · 45 critical")
//  - a block opens its pop-up (tap, or Enter from the keyboard): Mark as taught and Open lesson; every button has a label
//  - the taught marks come from window.AwsajProgress (contract: lessons/player/progress_api.js). With a fake store (this page
//    only): Mark as taught asks "Taught for which class?", Save turns the block solid (the strand's / domain's colour) and
//    the count goes up; a mark made in the store shows after 'awsaj-progress-change'. With no store: nothing is taught,
//    Mark as taught says "Set up a class on the Progress page", and nothing is written to localStorage
//  - 390 px (phone): no sideways scroll
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8841), B = `http://127.0.0.1:${PORT}/`;
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
// the fake class Progress store (test page only)
const FAKE = () => { const T = window.__taught = {}, C = [{ id: 'c1', name: '3B Grade level group' }, { id: 'c2', name: '3B Pathway group' }];
  window.AwsajProgress = { classes: () => C, current: () => 'c1', isTaught: (c, k) => !!T[c + '|' + k],
    mark: (c, k, on) => { if (on) T[c + '|' + k] = 1; else delete T[c + '|' + k]; return Promise.resolve(true).then(() => { window.dispatchEvent(new Event('awsaj-progress-change')); }); },
    isGiven: (c, k) => !!T['g|' + c + '|' + k],
    give: (c, k, on) => { if (on) T['g|' + c + '|' + k] = 1; else delete T['g|' + c + '|' + k]; return Promise.resolve(true).then(() => { window.dispatchEvent(new Event('awsaj-progress-change')); }); } }; };
const rgbOf = hex => 'rgb(' + [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16)).join(', ') + ')';
// one panel's bars: per row, its ends, blocks (number, top, done, dot, colour) and what follows the last block
// (13 Dec, v4: a strand bar also has weekly quiz boxes (.gb-qz) between the lessons, and After B (k-postb) after After A (k-post))
const BARS = sel => [...document.querySelectorAll(sel + ' [data-glance-row]')].map(r => { const ls = r.querySelector('.gb-ls'), line = r.querySelector('.gb-line'), bl = [...r.querySelectorAll('.gb-c:not(.gb-qz)')];
  const skipQ = e => { while (e && e.matches('.gb-qz')) e = e.nextElementSibling; return e; };
  const last = bl[bl.length - 1], after = last ? skipQ(last.nextElementSibling) : null, end = ls ? ls.querySelector(':scope > .gb-as.k-post') || ls.lastElementChild : null;
  return { id: r.dataset.glanceRow, pre: !!(line && line.firstElementChild && line.firstElementChild.matches('.gb-as.k-pre')), post: !!(end && end.matches('.gb-as.k-post')),
    postAfterLast: !!(last && end && end.matches('.k-post') && (after === end || (last.parentElement.parentElement.nextElementSibling === end && !last.nextElementSibling))),
    postTop: end ? Math.round(end.getBoundingClientRect().top) : 0, weeks: [...r.querySelectorAll('.gb-wk > span')].map(e => e.textContent), count: (r.querySelector('[data-gb-count]') || {}).textContent || '',
    goes: (r.querySelector('.gb-go') || {}).textContent || '', none: !!r.querySelector('.pwg-none'),
    b: bl.map(e => ({ cell: [...r.querySelectorAll('.gb-c')].indexOf(e), n: +e.firstChild.textContent, top: Math.round(e.getBoundingClientRect().top), done: e.classList.contains('done'), dot: !!e.querySelector('.gb-dot'), bg: getComputedStyle(e).backgroundColor, lk: e.dataset.lk, al: e.getAttribute('aria-label') || '' })) }; });
const PANEL = sel => { const m = document.querySelector(sel); return { text: m.innerText, labels: [...m.querySelectorAll('[aria-label]')].map(e => e.getAttribute('aria-label')).join(' | '),
  unlabeled: [...m.querySelectorAll('button')].filter(e => !(e.getAttribute('aria-label') || e.textContent.trim())).length, noFocus: [...m.querySelectorAll('button')].filter(e => e.tabIndex < 0).length,
  chip: (m.querySelector('.gb-cc:not([hidden])') || {}).textContent || '' }; };
const POP = () => { const q = document.querySelector('.gl-pop'); return q ? { text: q.innerText, kicker: (q.querySelector('.pwl-ph small') || {}).textContent || '', mark: (q.querySelector('button[data-mark]') || {}).textContent || '',
  open: (q.querySelector('a.gb-open') || { getAttribute: () => '' }).getAttribute('href'), crit: !!q.querySelector('[data-critical-line]'), boxes: [...q.querySelectorAll('.gb-cl input')].map(i => i.checked), step: (q.querySelector('[data-mark-box]') || { dataset: {} }).dataset.markStep } : null; };
const noScroll = p => p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);

async function strand(b, fake) {
  const L = fake ? 'strand' : 'strand, no store';
  const ctx = await b.newContext({ viewport: { width: 1366, height: 900 } });
  if (fake) await ctx.addInitScript(FAKE);
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  const p = await ctx.newPage(), errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto(B + 'lessons/intervention/fractions-decimals-percentages/'); await p.waitForSelector('[data-pw-glance]', { timeout: 20000 });
  await p.waitForSelector('.pw-rung [data-clip]', { state: 'attached', timeout: 20000 });
  const keys0 = await p.evaluate(() => Object.keys(localStorage).sort().join());
  const tap = async sel => { if (await p.$('.gl-pop')) { await p.keyboard.press('Escape'); await p.waitForTimeout(60); } await p.evaluate(s => document.querySelector(s).scrollIntoView({ block: 'center' }), sel); await p.click(sel); await p.waitForTimeout(150); };
  const sw = await p.evaluate(() => [...document.querySelectorAll('.pw-views button span')].map(e => e.textContent));
  ok(/^\d+ lessons · \d+ critical$/.test(sw[0]) && /^all \d+ lessons · \d+ critical$/.test(sw[1]) && !/connection/i.test(sw.join()), `${L}: the view switch reads "N lessons · N critical" (${sw.join(' | ')})`);
  for (const view of ['crit', 'full']) {
    await p.click(`.pw-views [data-view=${view}]`); await p.waitForTimeout(120);
    const sel = `.pwg-${view}`, R = await p.evaluate(BARS, sel), P = await p.evaluate(PANEL, '[data-pw-glance]');
    const ladder = await p.evaluate(v => [...document.querySelectorAll('.pw-rung')].map(r => [...r.querySelectorAll('.pw-step')].filter(x => v === 'full' || x.classList.contains('crit')).reduce((a, x) => a + x.querySelectorAll('.ll-ls').length, 0)), view);
    const critRows = await p.evaluate(() => document.querySelectorAll('.pw-step[data-critical="1"] .ll-ls').length);
    ok(R.length === ladder.length && R.every((r, i) => r.b.length === ladder[i]), `${L} ${view}: one bar per grade, one block per lesson (${R.map(r => r.b.length)} / ${ladder})`);
    ok(R.every(r => r.pre && r.post && (r.b.length ? r.postAfterLast && r.postTop === r.b[r.b.length - 1].top : r.none)), `${L} ${view}: Pre starts each bar, Post comes right after the last lesson`);
    ok(R.every(r => r.b.every((x, i) => x.n === i + 1)), `${L} ${view}: the blocks are numbered 1..N in each grade`);
    const long = R.filter(r => r.b.length > 24);
    // (13 Dec, v4: the weekly quiz boxes count as cells too: a long bar wraps every 20 boxes, lessons and quizzes)
    if (view === 'full') ok(long.length > 0 && long.every(r => r.b.every((x, i) => !i || (Math.floor(x.cell / 20) > Math.floor(r.b[i - 1].cell / 20) ? x.top > r.b[i - 1].top : x.top === r.b[i - 1].top))), `${L} full: a long bar wraps every 20 boxes (${long.map(r => r.id)})`);
    const dots = R.reduce((a, r) => a + r.b.filter(x => x.dot).length, 0);
    ok(view === 'crit' ? dots === 0 : dots === critRows && dots > 0, `${L} ${view}: gold dots ${view === 'crit' ? 'are not shown' : 'mark the critical lessons only'} (${dots} dots, ${critRows} critical lessons)`);
    ok(!/connection/i.test(P.text) && !/connection/i.test(P.labels), `${L} ${view}: no "connection" in the panel or its labels`);
    ok(!P.unlabeled && !P.noFocus, `${L} ${view}: every button has a label and takes keyboard focus`);
    if (!fake || view === 'crit') ok(R.every(r => r.b.every(x => !x.done && (x.bg === 'rgb(255, 255, 255)' || !x.lk))) && R.every(r => !r.b.length || new RegExp('^0 of ' + r.b.length + ' taught$').test(r.count)), `${L} ${view}: nothing is taught to begin with ("0 of N taught")`);
    // the pop-up of a block (from the keyboard), of a critical block and of another one
    const g = R.find(r => r.b.length > 1), bsel = n => `${sel} [data-glance-row="${g.id}"] [data-glance-n="${n}"]`;
    await p.evaluate(s => { const e = document.querySelector(s); e.scrollIntoView({ block: 'center' }); e.focus(); }, bsel(0)); await p.keyboard.press('Enter'); await p.waitForTimeout(150);
    let Q = await p.evaluate(POP);
    ok(Q && new RegExp('Lesson 1 of ' + g.b.length).test(Q.kicker) && /Mark as taught|Taught ✓/.test(Q.mark) && /#slides/.test(Q.open) && !/connection/i.test(Q.text), `${L} ${view}: Enter on a block opens its pop-up: Mark as taught, Open lesson`);
    await p.keyboard.press('Escape'); await p.waitForTimeout(60);
    ok(!(await p.$('.gl-pop')), `${L} ${view}: Escape closes the pop-up`);
    if (view === 'full') { const all = R.flatMap(r => r.b.map((x, n) => ({ r: r.id, n, dot: x.dot, lk: x.lk }))), c = all.find(x => x.dot && x.lk), o = all.find(x => !x.dot && x.lk);
      await tap(`${sel} [data-glance-row="${c.r}"] [data-glance-n="${c.n}"]`); Q = await p.evaluate(POP); ok(Q && Q.crit && /Critical: a power standard/.test(Q.text), `${L} full: a critical lesson's pop-up says "Critical: a power standard"`);
      await tap(`${sel} [data-glance-row="${o.r}"] [data-glance-n="${o.n}"]`); Q = await p.evaluate(POP); ok(Q && !Q.crit && !/Critical/.test(Q.text), `${L} full: another lesson's pop-up has no Critical line`);
    } else { await tap(bsel(0)); Q = await p.evaluate(POP); ok(Q && !Q.crit && !/Critical/.test(Q.text), `${L} crit: no Critical line in the Critical path view`); }
    // Mark as taught
    await tap(bsel(1)); await p.click('.gl-pop [data-mark]'); await p.waitForTimeout(120); Q = await p.evaluate(POP);
    if (!fake) { ok(Q && /Set up a class on the Progress page to mark lessons taught/.test(Q.text) && !Q.boxes.length, `${L} ${view}: Mark as taught says to set up a class on the Progress page`);
      await p.click('.gl-pop [data-mark-back]'); await p.waitForTimeout(80); Q = await p.evaluate(POP); ok(Q && /Mark as taught/.test(Q.mark), `${L} ${view}: OK goes back to the lesson`);
      const R2 = await p.evaluate(BARS, sel); ok(R2.every(r => r.b.every(x => !x.done)), `${L} ${view}: nothing shows as taught`);
    } else if (view === 'crit') {
      ok(Q && /Taught for which class\?/.test(Q.text) && Q.boxes.length === 2 && Q.boxes[0] && !Q.boxes[1], `${L}: Mark as taught asks "Taught for which class?" (the open class is ticked)`);
      await p.click('.gl-pop [data-mark-save]'); await p.waitForTimeout(200); Q = await p.evaluate(POP);
      const R2 = await p.evaluate(BARS, sel), x = R2.find(r => r.id === g.id);
      ok(Q && /Taught ✓/.test(Q.mark) && x.b[1].done && x.b[1].bg === rgbOf('#F6C96A') && !x.b[0].done, `${L}: Save turns the block solid, in the strand's colour (${x.b[1].bg})`);
      ok(new RegExp('^1 of ' + x.b.length + ' taught$').test(x.count) && /, taught$/.test(x.b[1].al), `${L}: the grade reads "1 of N taught" (${x.count})`);
      // a mark made in the store (the Progress page) shows after the event
      await p.evaluate(k => { window.__taught['c1|' + k] = 1; window.dispatchEvent(new Event('awsaj-progress-change')); }, x.b[0].lk); await p.waitForTimeout(100);
      const R3 = await p.evaluate(BARS, sel), y = R3.find(r => r.id === g.id);
      ok(y.b[0].done && new RegExp('^2 of ').test(y.count), `${L}: a mark from the store shows as a solid block (${y.count})`);
      ok((await p.evaluate(PANEL, '[data-pw-glance]')).chip.trim() === '3B Grade level group', `${L}: the class chip names the class whose marks show`);
    } else { await p.click('.gl-pop [data-mark-back]'); const R2 = await p.evaluate(BARS, sel); ok(R2.some(r => r.b.some(x => x.done)), `${L} full: the marks show in the Full chain view too`); }
    await p.keyboard.press('Escape'); await p.waitForTimeout(60);
  }
  const keys1 = await p.evaluate(() => Object.keys(localStorage).filter(k => k !== 'awsajPathway:view').sort().join());
  ok(keys1 === keys0.split(',').filter(k => k !== 'awsajPathway:view').join(), `${L}: no taught marks are written to localStorage (${keys1})`);
  await p.setViewportSize({ width: 390, height: 844 }); await p.waitForTimeout(300);
  ok(await noScroll(p) <= 1, `${L}: no sideways scroll at 390 px (${await noScroll(p)})`);
  ok(!errs.length, `${L}: no page errors (${errs.slice(0, 2).join(' | ').slice(0, 300)})`);
  await ctx.close();
}

async function domain(b, g, di, fill, fake) {
  const ctx = await b.newContext({ viewport: { width: 1366, height: 900 } });
  await ctx.addInitScript(() => { try { if (!sessionStorage.getItem('gbInit')) { localStorage.clear(); sessionStorage.setItem('gbInit', '1'); } } catch (e) { } });
  if (fake) await ctx.addInitScript(FAKE);
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  const p = await ctx.newPage(), errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto(B + 'index.html'); await p.waitForSelector('#maTop', { timeout: 30000 });
  await p.click(`#maTiles [data-tile=${g}]`); await p.waitForSelector('#maUnits [data-unit]');
  const blk = (await p.evaluate(() => [...document.querySelectorAll('#maUnits [data-unit]')].map(e => e.dataset.unit)))[di];
  await p.click(`#maUnits [data-unit="${blk}"]`); await p.waitForSelector('#maLessonList [data-glance]', { timeout: 20000 });
  await p.click('#maUnits [data-pace-btn="Standard"]'); await p.waitForTimeout(200);
  const L = `${g} D${blk}${fake ? '' : ', no store'}`, sel = '#maLessonList [data-glance]';
  const tap = async s => { if (await p.$('.gl-pop')) { await p.keyboard.press('Escape'); await p.waitForTimeout(60); } await p.evaluate(s => document.querySelector(s).scrollIntoView({ block: 'center' }), s); await p.click(s); await p.waitForTimeout(150); };
  const R = await p.evaluate(BARS, sel), P = await p.evaluate(PANEL, sel);
  const S = await p.evaluate(() => ({ rows: document.querySelectorAll('#maLessonList [data-lesson-row]').length, units: [...document.querySelectorAll('#maLessonList [data-glance-unit]')].map(e => e.dataset.glanceUnit),
    stops: [...document.querySelectorAll('#maLessonList [data-unit-stop]')].map(e => e.dataset.unitStop), starts: [...document.querySelectorAll('#maLessonList [data-unit-card][data-unit-start="1"]')].map(e => e.dataset.unitCard),
    goesOn: [...document.querySelectorAll('#maLessonList [data-unit-goes-on]')].map(e => e.dataset.unitGoesOn), exam: !!document.querySelector('#maLessonList [data-block-stop] a.as-b'),
    end: (document.querySelector('[data-glance-end]') || { dataset: {} }).dataset.glanceEnd || '', endText: (document.querySelector('[data-glance-end]') || {}).innerText || '', strandBtn: document.querySelectorAll('[data-glance] .gb-as.k-strand').length }));
  const nums = R.flatMap(r => r.b.map(x => x.n)).sort((a, c) => a - c);
  ok(nums.length === S.rows && nums.every((n, i) => n === i + 1), `${L}: one block per lesson, numbered 1..${S.rows} through the block (${nums.length})`);
  ok(S.units.length > 0 && S.units.every(u => R.some(r => r.id === u)), `${L}: one bar per unit (${S.units.join(',')})`);
  ok(R.filter(r => S.starts.includes(r.id)).every(r => r.pre) && R.filter(r => S.stops.includes(r.id)).every(r => r.post && r.postAfterLast), `${L}: Pre starts a unit that begins here; Post comes right after the last lesson of a unit that ends here`);
  ok(R.filter(r => S.goesOn.includes(r.id)).every(r => !r.post && /goes on in .* Post on its last day there, W\d\d/.test(r.goes)), `${L}: a unit that goes on has no Post here and says where it goes on (${S.goesOn.join(',')})`);
  ok(R.every(r => r.weeks.length > 0 && r.weeks.every(w => /^W\d\d$/.test(w))), `${L}: a week label over each week's lessons (${R.map(r => r.weeks.join('/')).join(' ; ')})`);
  ok(S.exam ? S.end === 'here' && /Domain exam · CCSS/.test(S.endText) : S.end !== 'here', `${L}: the End row has the domain exam when it is in this block (${S.end})`);
  if (g === 'G3' && di === 0) ok(S.end === 'later' && /W30/.test(S.endText) && /Not in this block/.test(S.endText), `${L}: the moved OA exam shows its W30 note (${S.endText.replace(/\s+/g, ' ')})`);
  ok(S.strandBtn >= 1, `${L}: the Start row has the strand assessment`);
  const dotted = R.flatMap(r => r.b).filter(x => x.dot), plain = R.flatMap(r => r.b).filter(x => !x.dot);
  ok(dotted.length > 0 && dotted.every(x => /power standard/.test(x.al)) && plain.every(x => !/power standard/.test(x.al)), `${L}: gold dots on the power standard lessons (${dotted.length} of ${nums.length})`);
  ok(!/connection/i.test(P.text) && !/connection/i.test(P.labels), `${L}: no "connection" in the panel or its labels`);
  ok(!P.unlabeled && !P.noFocus, `${L}: every button has a label and takes keyboard focus`);
  ok(R.every(r => r.b.every(x => !x.done)) && R.every(r => new RegExp('^0 of ' + r.b.length + ' taught$').test(r.count)), `${L}: nothing is taught to begin with`);
  // pop-ups: a dotted block and a plain one
  const d = dotted.find(x => x.lk), pl = plain.find(x => x.lk);
  await tap(`${sel} [data-glance-lesson="${d.n - 1}"]`); let Q = await p.evaluate(POP);
  ok(Q && new RegExp('Lesson ' + d.n + ' of ' + S.rows + ' · W\\d\\d').test(Q.kicker) && Q.crit && /Mark as taught/.test(Q.mark) && /#slides$/.test(Q.open), `${L}: a power standard block's pop-up: Critical, Mark as taught, Open lesson (${Q && Q.kicker})`);
  if (pl) { await tap(`${sel} [data-glance-lesson="${pl.n - 1}"]`); Q = await p.evaluate(POP); ok(Q && !Q.crit && /Mark as taught/.test(Q.mark), `${L}: another block's pop-up has no Critical line`); }
  // the other taps still open
  for (const s of [`[data-glance-unit="${S.units[0]}"]`, '.gb-as.k-strand', '.gb-as.k-pre', S.stops.length ? '.gb-as.k-post' : null, S.exam ? 'button.gb-as.k-ccss' : null].filter(Boolean)) {
    await tap(`${sel} ${s}`); const n = await p.evaluate(() => document.querySelectorAll('.gl-pop').length); ok(n === 1, `${L}: ${s} opens its pop-up`); }
  // Mark as taught
  await tap(`${sel} [data-glance-lesson="${d.n - 1}"]`); await p.click('.gl-pop [data-mark]'); await p.waitForTimeout(150); Q = await p.evaluate(POP);
  if (!fake) ok(Q && /Set up a class on the Progress page to mark lessons taught/.test(Q.text), `${L}: Mark as taught says to set up a class on the Progress page (the pop-up stays)`);
  else {
    ok(Q && /Taught for which class\?/.test(Q.text) && Q.boxes.length === 2 && Q.boxes[0], `${L}: Mark as taught asks "Taught for which class?"`);
    await p.click('.gl-pop [data-mark-save]'); await p.waitForTimeout(250); Q = await p.evaluate(POP);
    const R2 = await p.evaluate(BARS, sel), x = R2.flatMap(r => r.b).find(x => x.n === d.n), row = R2.find(r => r.b.some(x => x.n === d.n));
    ok(Q && /Taught ✓/.test(Q.mark) && x.done && x.bg === rgbOf(fill), `${L}: Save turns the block solid, in the domain's colour (${x.bg} / ${rgbOf(fill)})`);
    ok(/^1 of \d+ taught$/.test(row.count) && R2.flatMap(r => r.b).filter(x => x.done).length === 1, `${L}: the unit reads "1 of N taught" (${row.count})`);
    ok(P.chip.trim() === '3B Grade level group', `${L}: the class chip names the open class (${P.chip})`);
    await p.click('.gl-pop [data-mark]'); await p.waitForTimeout(100); await p.click('.gl-pop .gb-cl input'); await p.click('.gl-pop [data-mark-save]'); await p.waitForTimeout(250);
    ok((await p.evaluate(BARS, sel)).every(r => r.b.every(x => !x.done)), `${L}: unticking the class and Save takes the mark off`);
    // a test ticked "given" (Progress page keys: upre:<unit>, strand:<strand slug>)
    const gk = () => p.evaluate(s => [...document.querySelectorAll(s + ' .gb-as[data-give-key]')].map(e => ({ k: e.dataset.giveKey, on: e.classList.contains('given'), t: e.textContent, al: e.getAttribute('aria-label') })), sel);
    let G0 = await gk();
    ok(G0.length >= 2 && G0.every(x => !x.on) && G0.some(x => /^upre:/.test(x.k)) && G0.some(x => /^strand:[a-z-]+$/.test(x.k)), `${L}: the tests carry Progress page keys, none given yet (${G0.map(x => x.k).join(', ')})`);
    // (13 Dec, v4: "Mark as given" works like "Mark as taught": it asks "Given for which instructional group?", then Save)
    await tap(`${sel} .gb-as.k-pre`); await p.click('.gl-pop [data-give]'); await p.waitForTimeout(100);
    ok(/Given for which instructional group\?/.test(await p.evaluate(() => document.querySelector('.gl-pop').innerText)), `${L}: Mark as given asks "Given for which instructional group?"`);
    await p.click('.gl-pop [data-give-save]'); await p.waitForTimeout(250);
    const G1 = await gk(), pre = G1.find(x => x.k === G0.find(y => /^upre:/.test(y.k)).k);
    ok(pre && pre.on && /^✓ Pre$/.test(pre.t) && /, given$/.test(pre.al) && G1.filter(x => x.on).length === 1, `${L}: Mark as given ticks the Pre button (${pre && pre.t})`);
    ok(/Given ✓/.test(await p.evaluate(() => (document.querySelector('.gl-pop [data-give]') || {}).textContent || '')), `${L}: the pop-up says Given ✓`);
    await p.click('.gl-pop [data-give]'); await p.waitForTimeout(100); await p.click('.gl-pop .gb-cl input:checked'); await p.click('.gl-pop [data-give-save]'); await p.waitForTimeout(250);
    ok((await gk()).every(x => !x.on), `${L}: unticking the group and Save takes the tick off`);
  }
  await p.keyboard.press('Escape');
  ok(!/taught|progress/i.test(await p.evaluate(() => Object.keys(localStorage).join())), `${L}: no taught marks are written to localStorage`);
  await p.setViewportSize({ width: 390, height: 844 }); await p.waitForTimeout(400);
  ok(await noScroll(p) <= 1, `${L}: no sideways scroll at 390 px (${await noScroll(p)})`);
  ok(!errs.length, `${L}: no page errors (${errs.slice(0, 2).join(' | ').slice(0, 300)})`);
  await ctx.close();
}

(async () => {
  const b = await chromium.launch();
  try {
    await strand(b, true); await strand(b, false);
    await domain(b, 'G3', 0, '#F2A99F', true); await domain(b, 'G4', 2, '#DDB9D6', true); await domain(b, 'G3', 0, '#F2A99F', false);
  } catch (e) { fails++; console.log('  FAIL crashed:', String(e && e.stack || e).slice(0, 600)); }
  await b.close();
  console.log(`glance_b2_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
