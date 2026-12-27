// The "Starting at" chip on the Intervention strand panel (Tim, 13 Dec, option A; mockups: handoff L8 startgrade).
//   python3 -m http.server PORT   (repo root)   then   node lessons/_kit/handoff/team/tests/startgrade_test.js PORT
// lessons/intervention/pathway.js reads the start from window.AwsajProgress.startGrade(classId, strandId) and saves it with
// setStartGrade (contract: lessons/player/progress_api.js). With a fake store (this page only), on the Fractions strand
// (rungs K, G1 ... G5; no PK4 rung) and on the same ladder in the home app:
//  - no start: the chip reads "Starting at: all grades", every grade shows, no fold line
//  - start Grade 2: the chip reads "Starting at Grade 2"; the K and G1 bars and grade cards are hidden; one fold line in the
//    panel and one above the grade cards: "Kindergarten and Grade 1 hidden (starting at Grade 2)" with Show
//  - Show brings them back faded (Hide folds them again); nothing is saved (the store's start is unchanged, no localStorage)
//  - the picker: "Where does this group start?", the class, "this strand only", All grades, PK4 ... Grade 5; PK4 is greyed
//    ("no lessons in this strand"); a tap saves through setStartGrade and the page follows; All grades clears it
//  - a "Builds on" link to a step in a hidden grade opens the fold
//  - no class: the picker says to set up a class on the Progress page; a store with no startGrade function = no start
//  - 390 px (phone): no sideways scroll
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8841), B = `http://127.0.0.1:${PORT}/`;
const SLUG = 'fractions-decimals-percentages';
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
// the fake class Progress store (test page only). o: {start, noClass, old (a store from before startGrade)}
const FAKE = o => { const T = window.__taught = {}, S = window.__start = {}, C = o.noClass ? [] : [{ id: 'c2', name: '3B Pathway group' }, { id: 'c1', name: '3B Grade level group' }];
  window.__calls = [];
  if (o.start) S['c2|fractions-decimals-percentages'] = o.start;
  const fire = v => { window.dispatchEvent(new Event('awsaj-progress-change')); return v; };
  window.AwsajProgress = { classes: () => C, current: () => (C[0] || {}).id || null, isTaught: (c, k) => !!T[c + '|' + k],
    mark: (c, k, on) => { if (on) T[c + '|' + k] = 1; else delete T[c + '|' + k]; return Promise.resolve(true).then(fire); } };
  if (!o.old) { window.AwsajProgress.startGrade = (c, s) => S[c + '|' + s] || null;
    window.AwsajProgress.setStartGrade = (c, s, g) => { window.__calls.push([c, s, g]); if (g) S[c + '|' + s] = g; else delete S[c + '|' + s]; return Promise.resolve(true).then(fire); }; } };
// what the page shows. Rows and cards: shown = takes room on the page; faded = opacity below 1
const STATE = () => { const vis = e => !!(e.offsetWidth || e.offsetHeight), view = document.querySelector('.pwl').dataset.view;
  const rows = [...document.querySelectorAll('.pwg-' + view + ' [data-glance-row]')], cards = [...document.querySelectorAll('.pw-ladder .pw-rung')];
  const sh = (L, k) => L.filter(vis).map(e => e.dataset[k]).join(' '), fd = (L, k) => L.filter(e => vis(e) && +getComputedStyle(e).opacity < 1).map(e => e.dataset[k]).join(' ');
  const folds = [...document.querySelectorAll('[data-sg-fold]')].filter(vis), chip = document.querySelector('[data-sg-chip]');
  return { chip: chip ? chip.innerText.trim() : null, chipOpen: chip ? chip.getAttribute('aria-expanded') : '', cls: (document.querySelector('.gb-cc:not([hidden])') || {}).textContent || '',
    rows: sh(rows, 'glanceRow'), cards: sh(cards, 'grade'), fadedRows: fd(rows, 'glanceRow'), fadedCards: fd(cards, 'grade'),
    folds: folds.map(f => ({ text: f.querySelector('[data-sg-text]').innerText.trim(), btn: f.querySelector('button').textContent, inPanel: !!f.closest('[data-pw-glance]'),
      afterStart: !!(f.previousElementSibling && f.previousElementSibling.matches('.pwg-start, [data-strand-test]')), beforeCards: !!(f.closest('[data-before]') && f.closest('[data-before]').nextElementSibling.matches('.pw-rung')),
      h: Math.round(f.querySelector('button').getBoundingClientRect().height / (parseFloat(getComputedStyle(document.documentElement).zoom) || 1)) })),
    counts: rows.filter(vis).map(r => r.dataset.glanceRow + ':' + r.querySelector('[data-gb-count]').textContent).join(' | '),
    kicker: (document.querySelector('.pw-rung[data-grade="G2"] .k span') || {}).textContent || '',
    ls: Object.keys(localStorage).join(), start: (window.__start || {})['c2|fractions-decimals-percentages'] || null, calls: JSON.stringify(window.__calls || []) }; };
const PICK = () => { const q = document.querySelector('.sg-pop'); return q ? { text: q.innerText, h: (q.querySelector('h3') || {}).textContent || '', who: (q.querySelector('.sg-for') || {}).textContent || '',
  opts: [...q.querySelectorAll('[role=radio]')].map(b => ({ t: b.querySelector('span').textContent, note: (b.querySelector('small') || {}).textContent || '', on: b.getAttribute('aria-checked') === 'true', off: b.disabled })),
  focus: document.activeElement && q.contains(document.activeElement) ? document.activeElement.textContent : '', inView: (r => r.left >= 0 && r.right <= innerWidth + 1)(q.getBoundingClientRect()) } : null; };
const noScroll = p => p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
const ALL = 'K G1 G2 G3 G4 G5', FOLD = 'Kindergarten and Grade 1 hidden (starting at Grade 2)';
async function open(b, o, home) {
  const ctx = await b.newContext({ viewport: { width: 1366, height: 900 } });
  await ctx.addInitScript(FAKE, o); await ctx.addInitScript(() => { try { localStorage.setItem('awsajPathway:view', 'crit'); } catch (e) { } });
  if (o.noStore) await ctx.addInitScript(() => { delete window.AwsajProgress; });
  const p = await ctx.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message));
  if (home) { await p.goto(B + 'index.html'); await p.waitForSelector('#maTop', { timeout: 30000 });
    await p.click('[data-pathway=intervention]'); await p.waitForSelector('#maStrands [data-strand]'); await p.click(`#maStrands [data-strand="${SLUG}"]`); }
  else await p.goto(B + 'lessons/intervention/' + SLUG + '/' + (o.hash || ''));
  await p.waitForSelector('[data-pw-glance] [data-sg-chip]', { timeout: 20000 }); await p.waitForTimeout(900);
  return { ctx, p, errs };
}
async function page(b, home) {
  const L = home ? 'home app' : 'strand page';
  // ---- a class, start Grade 2
  let { ctx, p, errs } = await open(b, { start: 'G2' }, home), s = await p.evaluate(STATE);
  ok(s.chip === 'Starting at Grade 2', `${L}: the chip reads "Starting at Grade 2" (${s.chip})`);
  ok(s.cls.trim() === '3B Pathway group', `${L}: the class chip is next to it (${s.cls})`);
  ok(await p.evaluate(() => { const c = document.querySelector('[data-sg-chip]'), k = document.querySelector('.gb-cc'), a = c.getBoundingClientRect(), z = k.getBoundingClientRect(); return a.right <= z.left && Math.abs((a.top + a.bottom) - (z.top + z.bottom)) < 8; }), `${L}: the chip sits left of the class chip, on its line`);
  ok(s.rows === 'G2 G3 G4 G5', `${L}: the panel shows the bars from Grade 2 up only (${s.rows})`);
  ok(s.cards === 'G2 G3 G4 G5', `${L}: the grade cards from Grade 2 up only (${s.cards})`);
  ok(s.folds.length === 2 && s.folds.every(f => f.text === FOLD && f.btn === 'Show'), `${L}: two fold lines read "${FOLD}" with Show (${JSON.stringify(s.folds.map(f => f.text + ' · ' + f.btn))})`);
  ok(s.folds.length === 2 && s.folds[0].inPanel && s.folds[0].afterStart && !s.folds[1].inPanel && s.folds[1].afterStart && s.folds[1].beforeCards, `${L}: one line under the panel's Start row, one above the grade cards`);
  ok(s.folds.every(f => f.h >= 44) && await p.evaluate(() => document.querySelector('[data-sg-chip]').getBoundingClientRect().height / (parseFloat(getComputedStyle(document.documentElement).zoom) || 1) >= 43.5), `${L}: the chip and Show are 44 px tall or more`);
  ok(/^Grade rung 3 of 6/.test(s.kicker), `${L}: the Grade 2 card keeps "Grade rung 3 of 6" (${s.kicker})`);
  ok(/^G2:0 of \d+ taught/.test(s.counts), `${L}: the per-grade counts are unchanged (${s.counts})`);
  // Show: back, faded; Hide folds again. A view state: nothing saved
  await p.click('[data-pw-glance] [data-sg-fold] button'); await p.waitForTimeout(150); s = await p.evaluate(STATE);
  ok(s.rows === ALL && s.cards === ALL, `${L}: Show brings the lower grades back (${s.rows} / ${s.cards})`);
  ok(s.fadedRows === 'K G1' && s.fadedCards === 'K G1', `${L}: they are faded, the others are not (${s.fadedRows} / ${s.fadedCards})`);
  ok(s.folds.length === 2 && s.folds.every(f => /^Kindergarten and Grade 1 shown faded: below this group's start \(Grade 2\)$/.test(f.text) && f.btn === 'Hide'), `${L}: both lines say they are shown faded, with Hide (${s.folds.map(f => f.text + ' · ' + f.btn).join(' | ')})`);
  ok(s.start === 'G2' && s.calls === '[]' && s.chip === 'Starting at Grade 2', `${L}: Show does not change the start (${s.start}, ${s.calls})`);
  ok(!/start|peek|sg/i.test(s.ls), `${L}: Show writes nothing to localStorage (${s.ls})`);
  await p.click('.pw-ladder [data-sg-fold] button'); await p.waitForTimeout(150); s = await p.evaluate(STATE);
  ok(s.rows === 'G2 G3 G4 G5' && s.cards === 'G2 G3 G4 G5' && s.folds.every(f => f.btn === 'Show'), `${L}: Hide (on the line above the cards) folds them again (${s.rows})`);
  // a mark made while folded keeps the fold; a "Builds on" link to a hidden grade opens it
  await p.evaluate(() => { window.__taught['c2|x'] = 1; window.dispatchEvent(new Event('awsaj-progress-change')); }); s = await p.evaluate(STATE);
  ok(s.rows === 'G2 G3 G4 G5', `${L}: a progress change keeps the fold (${s.rows})`);
  const link = await p.evaluate(() => { const hid = new Set([...document.querySelectorAll('.pw-rung.sg-off .pw-step')].map(e => e.id));
    const a = [...document.querySelectorAll('.pw-rung:not(.sg-off) .pwl-bo a')].find(a => hid.has(decodeURIComponent((a.getAttribute('href') || '').replace(/^.*#/, '')))); if (!a) return null;
    const li = a.closest('.pw-rung'); if (li.dataset.open !== '1') li.querySelector('.pw-rh').click(); if (!a.offsetParent) document.querySelector('.pw-views [data-view=full]').click(); a.setAttribute('data-test-link', ''); return a.getAttribute('href'); });
  ok(!!link, `${L}: there is a "Builds on" link from a shown grade to a hidden one`);
  if (link) { await p.click('[data-test-link]'); await p.waitForTimeout(400); s = await p.evaluate(STATE);
    ok(s.cards === ALL && s.fadedCards === 'K G1' && s.folds.every(f => f.btn === 'Hide'), `${L}: the link to a hidden grade opens the fold (${s.cards}; ${link})`);
    ok(await p.evaluate(h => { const e = document.getElementById(decodeURIComponent(h.replace(/^.*#/, ''))); return !!(e && e.closest('.pw-rung').offsetHeight); }, link), `${L}: its step's grade is on the page`);
    await p.evaluate(() => { document.querySelector('.pw-views [data-view=crit]').click(); document.querySelector('[data-pw-glance] [data-sg-fold] button').click(); }); await p.waitForTimeout(150); }
  // ---- the picker
  await p.evaluate(() => scrollTo(0, 0)); await p.click('[data-sg-chip]'); await p.waitForTimeout(200); let k = await p.evaluate(PICK);
  ok(!!k && k.h === 'Where does this group start?' && k.who === '3B Pathway group · this strand only', `${L}: the picker names the question, the class and "this strand only" (${k && k.h} / ${k && k.who})`);
  ok(!!k && k.opts.map(o => o.t).join('|') === 'All grades|PK4|Kindergarten|Grade 1|Grade 2|Grade 3|Grade 4|Grade 5', `${L}: All grades, then PK4 to Grade 5 (${k && k.opts.map(o => o.t).join('|')})`);
  ok(!!k && k.opts.filter(o => o.on).map(o => o.t + ':' + o.note).join() === 'Grade 2:start here', `${L}: Grade 2 is the one ticked, "start here"`);
  ok(!!k && k.opts[1].off && k.opts[1].note === 'no lessons in this strand' && k.opts.filter(o => o.off).length === 1, `${L}: PK4 (no rung in Fractions) is greyed, the only one`);
  ok(await p.evaluate(() => [...document.querySelectorAll('.sg-pop [role=radio]')].every(b => b.getBoundingClientRect().height / (parseFloat(getComputedStyle(document.documentElement).zoom) || 1) >= 43.5)), `${L}: every picker row is 44 px tall or more`);
  ok(!!k && k.opts[0].note === 'nothing hidden', `${L}: All grades says "nothing hidden"`);
  ok(!!k && /Use the strand assessment to choose\. Grades below the start are folded away, never deleted\. Change it any time\./.test(k.text.replace(/\s+/g, ' ')), `${L}: the hint is there`);
  ok(!!k && k.focus.startsWith('Grade 2') && k.inView && (await p.evaluate(STATE)).chipOpen === 'true', `${L}: the picker opens with the start in focus, inside the page`);
  await p.keyboard.press('ArrowDown'); ok(((await p.evaluate(PICK)) || {}).focus === 'Grade 3', `${L}: the arrow keys move through the grades`);
  await p.keyboard.press('Escape'); await p.waitForTimeout(100);
  ok(!(await p.evaluate(PICK)) && await p.evaluate(() => document.activeElement === document.querySelector('[data-sg-chip]')) && !!(await p.$('[data-pw-glance]')), `${L}: Escape closes the picker only, focus back on the chip`);
  await p.click('[data-sg-chip]'); await p.waitForTimeout(150); await p.click('.sg-pop [data-sg-pick="G4"]'); await p.waitForTimeout(250); s = await p.evaluate(STATE);
  ok(s.calls === `[["c2","${SLUG}","G4"]]`, `${L}: a tap saves through setStartGrade(class, strand slug, grade) (${s.calls})`);
  ok(s.chip === 'Starting at Grade 4' && s.rows === 'G4 G5' && s.cards === 'G4 G5' && !(await p.evaluate(PICK)), `${L}: the page follows: Grade 4 up, picker closed (${s.chip}; ${s.rows})`);
  ok(s.folds.length === 2 && s.folds[0].text === 'Kindergarten, Grade 1, Grade 2 and Grade 3 hidden (starting at Grade 4)', `${L}: the line lists every hidden grade (${(s.folds[0] || {}).text})`);
  await p.click('[data-sg-chip]'); await p.waitForTimeout(150); await p.click('.sg-pop [data-sg-pick=""]'); await p.waitForTimeout(250); s = await p.evaluate(STATE);
  ok(s.calls.endsWith(`["c2","${SLUG}",null]]`) && s.start === null, `${L}: All grades clears it (setStartGrade(..., null)) (${s.calls})`);
  ok(s.chip === 'Starting at: all grades' && s.rows === ALL && s.cards === ALL && !s.folds.length && !s.fadedRows, `${L}: then the chip reads "Starting at: all grades", every grade shows, no fold line (${s.chip}; ${s.rows}; ${s.folds.length})`);
  // a start set in the store elsewhere (the Progress page) shows after the event; a start below every rung hides nothing
  await p.evaluate(() => { window.__start['c2|fractions-decimals-percentages'] = 'K'; window.dispatchEvent(new Event('awsaj-progress-change')); }); s = await p.evaluate(STATE);
  ok(s.chip === 'Starting at Kindergarten' && s.rows === ALL && !s.folds.length, `${L}: a start at the first rung hides nothing, no line (${s.chip}; ${s.rows})`);
  await p.evaluate(() => { window.__start['c2|fractions-decimals-percentages'] = 'G1'; window.dispatchEvent(new Event('awsaj-progress-change')); }); s = await p.evaluate(STATE);
  ok(s.chip === 'Starting at Grade 1' && s.rows === 'G1 G2 G3 G4 G5' && s.folds.length === 2 && s.folds[0].text === 'Kindergarten hidden (starting at Grade 1)', `${L}: a start made in the store shows after the event (${s.rows}; ${(s.folds[0] || {}).text})`);
  ok(!/start|sg/i.test(s.ls), `${L}: no start is written to localStorage (${s.ls})`);
  await p.setViewportSize({ width: 390, height: 844 }); await p.waitForTimeout(400);
  ok(await noScroll(p) <= 1, `${L}: no sideways scroll at 390 px (${await noScroll(p)})`);
  await p.click('[data-sg-chip]'); await p.waitForTimeout(200); k = await p.evaluate(PICK);
  ok(!!k && k.inView && await noScroll(p) <= 1, `${L}: the picker fits a 390 px phone`);
  ok(!errs.length, `${L}: no page errors (${errs.slice(0, 2).join(' | ').slice(0, 300)})`);
  await ctx.close();
  // ---- a class with no start set
  ({ ctx, p, errs } = await open(b, {}, home)); s = await p.evaluate(STATE);
  ok(s.chip === 'Starting at: all grades' && s.rows === ALL && s.cards === ALL && !s.folds.length, `${L}, no start: "Starting at: all grades", every grade, no fold line (${s.chip}; ${s.rows})`);
  await p.click('[data-sg-chip]'); await p.waitForTimeout(200); k = await p.evaluate(PICK);
  ok(!!k && k.opts.filter(o => o.on).map(o => o.t).join() === 'All grades', `${L}, no start: All grades is the one ticked`);
  await ctx.close();
  // ---- no class set up (a store with no classes; and no store at all: the default in progress_api.js)
  for (const o of [{ noClass: true }, { noClass: true, noStore: true }]) {
    const N = L + (o.noStore ? ', no store' : ', no class');
    ({ ctx, p, errs } = await open(b, o, home)); s = await p.evaluate(STATE);
    ok(s.chip === 'Starting at: all grades' && !s.cls && s.rows === ALL && s.cards === ALL && !s.folds.length, `${N}: the chip still shows, no class chip, every grade (${s.chip}; ${s.rows})`);
    await p.click('[data-sg-chip]'); await p.waitForTimeout(200); k = await p.evaluate(PICK);
    ok(!!k && k.h === 'Where does this group start?' && /Set up a class on the Progress page to choose a starting grade\. Until then every grade shows\./.test(k.text.replace(/\s+/g, ' ')) && !k.opts.length, `${N}: the picker says to set up a class on the Progress page (${k && k.text.replace(/\s+/g, ' ')})`);
    if (o.noStore) ok(await p.evaluate(() => window.AwsajProgress.startGrade('a', 'b') === null && window.AwsajProgress.setStartGrade('a', 'b', 'G2') instanceof Promise), `${N}: the default store has startGrade (null) and setStartGrade (a Promise)`);
    ok(!errs.length, `${N}: no page errors (${errs.slice(0, 2).join(' | ').slice(0, 300)})`);
    await ctx.close();
  }
  // ---- a store from before startGrade: read as no start
  ({ ctx, p, errs } = await open(b, { start: 'G2', old: true }, home)); s = await p.evaluate(STATE);
  ok(s.chip === 'Starting at: all grades' && s.rows === ALL && !s.folds.length && !errs.length, `${L}, older store (no startGrade): no start, every grade, no errors (${s.chip}; ${errs.join()})`);
  await ctx.close();
}
(async () => {
  const b = await chromium.launch();
  try {
    await page(b, false); await page(b, true);
    // a #step- address in a hidden grade: the page opens with the fold open
    const a = await open(b, { start: 'G2' }, false), id = await a.p.evaluate(() => (document.querySelector('.pw-rung.sg-off .pw-step.crit') || {}).id || ''); await a.ctx.close();
    ok(!!id, 'there is a critical step in a hidden grade');
    const d = await open(b, { start: 'G2', hash: '#' + id }, false), s = await d.p.evaluate(STATE);
    ok(s.cards === ALL && s.fadedCards === 'K G1', `a #step- address in a hidden grade opens the fold (${s.cards}; #${id})`); await d.ctx.close();
  } catch (e) { fails++; console.log('  FAIL crashed:', String(e && e.stack || e).slice(0, 700)); }
  await b.close();
  console.log(`startgrade_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
