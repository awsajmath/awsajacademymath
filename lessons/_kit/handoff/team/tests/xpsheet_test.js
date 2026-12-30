// The Extra practice sheet (Tim, 13 Dec; lessons/player/xpsheet.js, xpsheet_preview.html; /mnt/project-files/short-homework/).
// 1. A lesson set (46 lessons, PK to G5, every strand), Core and Support: built in xpsheet_preview.html, then checked:
//    - 4 to 12 problems (8 unless the lesson's types have fewer different problems), numbered 1, 2, 3 ... in order on the
//      pages, stars 1, 2, 3 never going down; the same pages and boxes in the key
//    - every page: Name / Date, the title bar "Extra practice (for homework or independent work)" (key: "...: answer key"),
//      the lesson title; every problem in a box with its big blue number
//    - no problem taller than its box or drawn outside it, no page overflowing, the smallest text at least 12 px (9 pt)
//      (14 px for the question), no picture both small (under 30 mm) and shrunk (under 60 % of its drawn size)
//    - the key matches: each key box holds the problem's answer (digits in the answer boxes, the circled or lettered
//      answer), the student page's boxes are empty; the same problem in the same place
//    - the same lesson and level always give the same sheet (so the key in the adult set fits the students' sheet)
// 2. The Short lesson (g2-add-10s-across-a-100): the Extra practice sheet row is on (not "not on this site"), the student
//    packet has the sheet's pages, each with ONE green Homework label (picture and word, inside the page, touching
//    nothing), and the adult set has its key pages; Support prints the Support sheet.
// 3. The lesson's skill (lessons/regen/skillfit.js; signatures in lessons/player/xpsheet_skills.json, built by
//    lessons/regen/build_xpskills.js): EVERY lesson with taught types, Core and Support, planned in node: a lesson whose
//    sheet is shown has 6 or more problems and 0 problems off its skill (wrong operation, key feature missing, wrong size
//    or units); a lesson with no sheet really has fewer than 6 (the stored counts are not stale). In the browser: the
//    lesson set's sheets are the same problems as in node (the page uses the skill fit), a lesson with no sheet gives
//    available() false, and g2-add-10s-across-a-100 adds 10s across a 100 on every problem.
// 4. --all OUT.json: every lesson with taught types, Core and Support, the layout numbers per problem type (the audit table).
//   node lessons/_kit/handoff/team/tests/xpsheet_test.js PORT [--quick] [--all OUT.json]   (SHOT=<folder> saves screenshots)
// Serve the repo root first: python3 -m http.server PORT
'use strict';
require('./teacher_view.js');
const fs = require('fs'), path = require('path');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const args = process.argv.slice(2);
const PORT = +(args.find(a => /^\d+$/.test(a)) || 8977), B = `http://localhost:${PORT}`, QUICK = args.includes('--quick');
const ALL = args.includes('--all') ? args[args.indexOf('--all') + 1] : '';
const SHOT = process.env.SHOT || '';
const ROOT = path.resolve(__dirname, '../../../../..');
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const SET = ['pk-composition-of-1-5', 'pk-add-more', 'pk-continue-patterns-beyond-10-10-13',
  'k-number-bonds-to-10', 'k-estimate-on-a-number-line-to-20', 'k-less-than-greater-than-equal-to', 'k-partition-into-tens-and-ones', 'k-add-and-subtract-within-5-written-vertically-column-form',
  'g1-o-clock-and-half-past', 'g1-recognise-a-half', 'g1-interpret-pictograms-1-1', 'g1-add-by-making-10', 'g1-compare-lengths-and-heights', 'g1-10s-and-1s-on-the-number-line-to-100', 'g1-make-tally-charts',
  'g2-add-10s-across-a-100', 'g2-add-money-us-dollars-cents', 'g2-draw-bar-charts', 'g2-measure-and-estimate-in-inches-and-feet', 'g2-tell-the-time-to-5-minutes', 'g2-multiplication-equal-groups', 'g2-understand-the-whole', 'g2-compare-numbers-to-1000',
  'g3-convert-from-the-24-hour-clock', 'g3-compare-decimals', 'g3-perimeter-of-polygons', 'g3-7-times-table-and-division-facts', 'g3-calculate-with-money-us-dollars-cents', 'g3-interpret-charts', 'g3-fractions-on-a-number-line', 'g3-round-to-the-nearest-10', 'g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l',
  'g4-multiply-a-2-digit-number-by-a-2-digit-number', 'g4-short-division', 'g4-add-two-mixed-numbers', 'g4-convert-units-of-time', 'g4-prime-numbers', 'g4-partition-numbers-to-1000000', 'g4-subtract-whole-numbers-with-more-than-four-digits',
  'g5-fraction-of-an-amount', 'g5-the-mean', 'g5-round-any-integer', 'g5-multiply-fractions-by-fractions', 'g5-convert-customary-units-of-length-inches-feet-yards-miles', 'g5-solve-problems-with-division', 'g5-number-line-to-10000000'];
const TITLE = 'Extra practice (for homework or independent work)';

// 3. the lesson's skill, every lesson (node): returns the node sheets of the lesson set, to compare with the browser's
const NODE = {};
function skillFit() {
  const RD = path.join(ROOT, 'lessons/regen');
  require(path.join(RD, 'regen_test.js')); const R = require(path.join(RD, 'regen.js')); require(path.join(RD, 'strands_test.js')); require(path.join(RD, 'ladder.js'));
  const S = require(path.join(RD, 'skillfit.js')), XP = require(path.join(ROOT, 'lessons/player/xpsheet.js'));
  const d = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/player/regen_matches.json'), 'utf8'));
  const K = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/player/xpsheet_skills.json'), 'utf8'));
  let lessons = 0, shown = 0, none = 0, probs = 0, off = 0;
  for (const [id, ms] of Object.entries(d.lessons)) {
    if (/_Mixed_review_\d+$/.test(id) || !XP.taught(ms, 3).length) continue;      // a mixed review day has many skills and no Extra Practice
    lessons++;
    const rec = K.lessons[id];
    if (!rec) { ok(false, `${id}: no skill record in xpsheet_skills.json (run lessons/regen/build_xpskills.js)`); continue; }
    const fit = (p) => S.check(rec.sig, p); fit.adjust = (t, P) => S.adjust(rec.sig, t, P); if (rec.extra) fit.extra = rec.extra;
    const n = {};
    for (const level of ['core', 'support']) {
      const pl = XP.plan(R, ms, d.specs, { id, level, fit });
      n[level] = pl.problems.length;
      if (SET.includes(rec.slug)) NODE[rec.slug + '|' + level] = pl.problems.map((p) => String(p.answer));
      if (!rec.show) continue;
      probs += pl.problems.length;
      pl.problems.forEach((p) => { const c = S.check(rec.sig, p); if (!c.ok) { off++; ok(false, `${rec.slug} ${level} ${p.number} (${p.type}): off the lesson's skill: ${c.why}: ${S.problemText(p).slice(0, 90)}`); } });
    }
    ok(n.core === rec.n.core && n.support === rec.n.support, `${rec.slug}: ${n.core} / ${n.support} problems, xpsheet_skills.json says ${rec.n.core} / ${rec.n.support} (stale: run build_xpskills.js)`);
    if (rec.show) { shown++; ok(n.core >= XP.MIN && n.support >= XP.MIN, `${rec.slug}: shown with ${n.core} / ${n.support} problems (fewer than ${XP.MIN})`); }
    else { none++; ok(Math.min(n.core, n.support) < XP.MIN && rec.why, `${rec.slug}: no sheet, but ${n.core} / ${n.support} problems on the skill (or no reason)`); }
  }
  console.log(`  skill fit: ${lessons} lessons, sheet shown ${shown}, no sheet ${none}; ${probs} problems on shown sheets, ${off} off the lesson's skill`);
  ok(lessons >= 400 && off === 0, `skill fit: ${off} problems off the lesson's skill on shown sheets`);
}

// in the preview page: one lesson's sheet and key drawn, and checked there (the page has only the sheet's own CSS)
function drawAndCheck(B, title) {
  const MM = 96 / 25.4;
  document.getElementById('xpcss').textContent = B.css;
  const sh = document.getElementById('sheet'), ky = document.getElementById('key');
  sh.innerHTML = B.pages.join(''); ky.innerHTML = B.keyPages.join('');
  const out = { pages: B.pages.length, keyPages: B.keyPages.length, n: B.problems.length, bad: [] };
  const bad = m => out.bad.push(m);
  const cellsOf = root => [...root.querySelectorAll('.xps-q')];
  const S = cellsOf(sh), K = cellsOf(ky);
  if (S.length !== B.problems.length || K.length !== S.length) bad(`boxes: sheet ${S.length}, key ${K.length}, problems ${B.problems.length}`);
  S.forEach((c, i) => { if (+c.dataset.xq !== i + 1) bad(`box ${i + 1} is numbered ${c.dataset.xq}`); });
  const nums = S.map(c => (c.querySelector('.xps-n, .rg-wp-n') || {}).textContent);
  if (nums.some((t, i) => t !== String(i + 1))) bad('the blue numbers read ' + nums.join(','));
  const st = S.map(c => +c.dataset.stars);
  if (st.some((s, i) => i && s < st[i - 1])) bad('stars go down: ' + st.join(''));
  // every page: Name / Date, the title bar, the lesson title
  [...sh.querySelectorAll('.xps-page'), ...ky.querySelectorAll('.xps-page')].forEach((pg, i) => {
    const key = pg.classList.contains('xps-key'), t = (pg.querySelector('.xps-bar') || {}).textContent || '';
    if (t !== (key ? title + ': answer key' : title)) bad(`page ${i + 1}: title "${t}"`);
    if (!/Name/.test((pg.querySelector('.xps-top') || {}).textContent || '') || !/Date/.test(pg.querySelector('.xps-top').textContent)) bad(`page ${i + 1}: no Name / Date`);
    if ((pg.querySelector('.xps-sub b') || {}).textContent !== window.LESSON.title) bad(`page ${i + 1}: no lesson title`);
    const pr = pg.getBoundingClientRect(), last = [...pg.querySelectorAll('.xps-row')].pop();
    if (last && last.getBoundingClientRect().bottom > pr.bottom - 8 * MM) bad(`page ${i + 1}: the problems run into the foot`);
    if (Math.abs(pr.width - 210 * MM) > 2 || Math.abs(pr.height - 297 * MM) > 2) bad(`page ${i + 1}: not A4 (${pr.width} x ${pr.height})`);
  });
  // each box: inside, text big enough, a picture big enough
  const rep = B.report.sheet.cells.concat(B.report.key.cells);
  rep.forEach(c => {
    if (c.bad.length) bad(`${c.key ? 'key' : 'sheet'} ${c.n} ${c.type}: ${c.bad.join('; ')}`);
    if (c.minText < (c.key ? 9 : 12)) bad(`${c.key ? 'key' : 'sheet'} ${c.n} ${c.type}: text ${c.minText} px`);
    if (c.pic && c.pic[2] < 0.6 && Math.max(c.pic[0], c.pic[1]) < 30) bad(`${c.key ? 'key' : 'sheet'} ${c.n} ${c.type}: picture ${c.pic[0]} x ${c.pic[1]} mm, at ${Math.round(c.pic[2] * 100)} % of its size`);
  });
  S.forEach(c => { const q = c.querySelector('.rg-prompt'); if (q) { const fs = parseFloat(getComputedStyle(q).fontSize) * ([...function* () { for (let a = q; a && a !== c; a = a.parentElement) yield +a.style.zoom || 1; }()].reduce((x, y) => x * y, 1)); if (fs < 14) bad(`sheet ${c.dataset.xq}: question text ${fs.toFixed(1)} px`); } });
  // the key: the same problem in the same place, its answer filled in; the sheet: empty boxes
  S.forEach((c, i) => {
    const k = K[i], p = B.problems[i]; if (!k) return;
    if (k.dataset.answer !== c.dataset.answer || c.dataset.answer !== String(p.answer)) bad(`key ${i + 1}: answer ${k.dataset.answer} vs ${c.dataset.answer} vs ${p.answer}`);
    if (k.dataset.type !== c.dataset.type) bad(`key ${i + 1}: another type`);
    const filled = r => [...r.querySelectorAll('.rg-dc')].map(d => [...d.childNodes].filter(n => n.nodeType === 3).map(n => n.nodeValue).join('').trim()).join('');
    if (filled(c)) bad(`sheet ${i + 1}: an answer box is filled (${filled(c)})`);
    const kt = filled(k) + [...k.querySelectorAll('.rg-ci.key, .rg-ch.right, .rg-wp-key, .rg-line-key, .rg-key')].map(e => e.textContent).join(' ');
    const want = String(p.answer).replace(/ \(circled\)$/, '').replace(/[^0-9A-Za-z]/g, '');
    const have = (kt + ' ' + k.textContent).replace(/[^0-9A-Za-z]/g, '');
    // True or False on each line: the circled one on each line, in order
    if (k.querySelector('.rg-tf')) { const got = [...k.querySelectorAll('.rg-tf .rg-ci.key')].map((e, j) => (j + 1) + ' ' + e.textContent.trim()).join(', ');
      if (got !== String(p.answer)) bad(`key ${i + 1} (${p.type}): circled ${got}, the answer is ${p.answer}`); return; }
    const drawn = /Teacher check: /.test(k.textContent) && !!k.querySelector('svg');   // a Draw problem: the key is the drawing
    if (!drawn && want && have.indexOf(want.slice(0, 12)) < 0 && filled(k).replace(/[^0-9A-Za-z<>=]/g, '') === '') bad(`key ${i + 1} (${p.type}): the answer ${p.answer} is not shown`);
    if (k.querySelectorAll('.rg-dc').length && !filled(k)) bad(`key ${i + 1} (${p.type}): the answer boxes are empty`);
  });
  return out;
}

async function sheetSet(b) {
  const p = await b.newPage({ viewport: { width: 1000, height: 1300 }, deviceScaleFactor: SHOT ? 2 : 1 });
  const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto(`${B}/lessons/player/xpsheet_preview.html?lesson=${SET[0]}&level=core`);
  await p.waitForFunction(() => window.__xpReady, null, { timeout: 90000 });
  const list = QUICK ? SET.filter((x, i) => i % 4 === 0 || x === 'g2-add-10s-across-a-100') : SET;
  const types = new Set();
  for (const slug of list) for (const level of ['core', 'support']) {
    const r = await p.evaluate(async ([s, l, T, F]) => { try {
      const B = await window.__xpBuild(s, l); if (B.none) return { none: true };
      const B2 = await window.__xpBuild(s, l);   // the same lesson and level: the same sheet
      const fn = new Function('return ' + F)();
      return Object.assign(fn(B, T), { same: B2.pages.join('') === B.pages.join('') && B2.keyPages.join('') === B.keyPages.join(''), types: B.types.map(t => t.type), problems: B.problems.length,
        answers: B.problems.map(q => String(q.answer)), full: B.problems.filter(q => q.kind === 'full').length, sums: B.problems.map(q => [q.story, q.prompt, q.frame].join(' ').replace(/\[\]/g, '?')) });
    } catch (e) { return { error: String(e.stack || e) }; } }, [slug, level, TITLE, drawAndCheck.toString()]);
    if (r.error) { ok(false, `${slug} ${level}: threw ${r.error}`); continue; }
    if (r.none) { ok(false, `${slug}: no sheet (available() is false)`); continue; }
    r.types.forEach(t => types.add(t));
    ok(r.n >= 4 && r.n <= 12, `${slug} ${level}: ${r.n} problems`);
    // (at most 4 pages; a problem with long working, 62 x 59 in columns, takes a page of its own: 3 of them, 5 pages)
    ok(r.pages >= 1 && r.pages <= (r.full >= 3 ? 5 : 4) && r.keyPages === r.pages, `${slug} ${level}: ${r.pages} pages, ${r.keyPages} key pages (${r.full} full-page problems)`);
    ok(!r.bad.length, `${slug} ${level}: ${r.bad.slice(0, 6).join(' | ')}`);
    ok(r.same, `${slug} ${level}: built twice, the sheets differ`);
    const nd = NODE[slug + '|' + level];
    ok(nd && JSON.stringify(nd.slice().sort()) === JSON.stringify(r.answers.slice().sort()), `${slug} ${level}: the browser's problems are not the node plan's (skill fit not used?): ${JSON.stringify(r.answers)} vs ${JSON.stringify(nd)}`);
    // the lesson the skill fit was made for: every problem adds or takes 10s across a 100 (2- and 3-digit numbers)
    if (slug === 'g2-add-10s-across-a-100') r.sums.forEach((t) => {
      const two = /(\d+) \+ (\d+) = \?[\s\S]*\? \+ (\d+) = \?/.exec(t);   // a two-step story: both steps add 10s, and the total is past a 100
      if (two) { ok(+two[2] % 10 === 0 && +two[3] % 10 === 0 && Math.floor(+two[1] / 100) !== Math.floor((+two[1] + +two[2] + +two[3]) / 100), `g2-add-10s-across-a-100 ${level}: "${t}" does not add 10s across a 100`); return; }
      const m = /(\d+) ([+−]) (\d+)/.exec(t);
      ok(m && +m[3] % 10 === 0 && +m[3] < 100 && Math.floor(+m[1] / 100) !== Math.floor((m[2] === '+' ? +m[1] + +m[3] : +m[1] - +m[3]) / 100), `g2-add-10s-across-a-100 ${level}: "${t}" does not add 10s across a 100`); });
  }
  console.log(`  lesson set: ${list.length} lessons x 2 levels, ${types.size} problem types`);
  ok(!errs.length, 'preview page errors: ' + errs.slice(0, 3).join(' | '));
  // a lesson with no taught types: no sheet (available() is false)
  const none = await p.evaluate(async () => { window.LESSON = { id: 'No_such_lesson', title: 'x' }; return AwsajXpSheet.available(); });
  ok(none === false, 'a lesson with no taught types: available() is false');
  // a lesson whose taught types make too few problems on its skill (no engine type divides by 1 or by itself): no sheet
  const few = await p.evaluate(async () => { window.LESSON = { id: 'G1_Hours_in_a_day', title: 'x' }; return AwsajXpSheet.available(); });
  ok(few === false, 'a lesson with fewer than 6 problems on its skill: available() is false');
  await p.close();
}

// the Short lesson's print: the sheet in the student packet (Homework label), its key in the adult set
async function shortPrint(b) {
  const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } });
  const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(String(e)));
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.route(/^https?:\/\/(?!localhost|127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  const ready = () => p.waitForFunction(() => window.AwsajShort && document.querySelector('#apNav'), null, { timeout: 30000 });
  await p.goto(`${B}/lessons/g2-add-10s-across-a-100/index.html?layout=aplus&bar=simple`); await ready();
  await p.evaluate(() => { localStorage.removeItem('awsajShort'); localStorage.setItem('awsajAssess:pace', 'Standard'); });
  await p.reload(); await ready(); await p.waitForTimeout(600);
  await p.evaluate(() => AwsajShort.open());
  await p.waitForFunction(() => document.querySelector('#shPlan .shpart'), null, { timeout: 30000 });
  await p.evaluate(() => AwsajShort.xpsheet()); await p.waitForTimeout(400);
  const panel = await p.evaluate(() => { const t = document.getElementById('shBox').innerText; return { not: /not on this site/.test(t), box: !!document.querySelector('#shBox input[data-xps]'), checked: !!(document.querySelector('#shBox input[data-xps]') || {}).checked }; });
  ok(!panel.not && panel.box && panel.checked, 'Short panel: "Extra practice sheet goes home" is there and on; no "not on this site yet": ' + JSON.stringify(panel));
  const printDoc = async which => {
    const [pop] = await Promise.all([ctx.waitForEvent('page'), p.evaluate(w => AwsajShort.print(w), which)]);
    pop.on('pageerror', e => errs.push('print: ' + e));
    await pop.waitForFunction(() => window.__shortReady, null, { timeout: 120000 }); await pop.waitForTimeout(300);
    return pop;
  };
  const stu = await printDoc('stu');
  const s = await stu.evaluate(() => {
    const MM = 96 / 25.4, w = document.querySelector('.pk-xps'), pages = w ? [...w.querySelectorAll('.page')] : [];
    const hit = (a, b) => a.left < b.right - 0.5 && a.right > b.left + 0.5 && a.top < b.bottom - 0.5 && a.bottom > b.top + 0.5;
    return { pages: pages.length, all: w && w.dataset.all, title: pages.map(pg => (pg.querySelector('.xps-bar') || {}).textContent),
      labels: pages.map(pg => { const ls = [...pg.querySelectorAll('.stp')]; return ls.map(l => { const r = l.getBoundingClientRect(), pr = pg.getBoundingClientRect();
        const touch = [...pg.querySelectorAll('.xps-q, .xps-top span, .xps-sub, .xps-foot')].some(e => hit(r, e.getBoundingClientRect()));
        const tw = document.createTreeWalker(pg.querySelector('.xps-bar'), NodeFilter.SHOW_TEXT); let tt, onText = false; while ((tt = tw.nextNode())) { const rg = document.createRange(); rg.selectNodeContents(tt); for (const q of rg.getClientRects()) if (hit(r, q)) onText = true; }
        return { part: l.dataset.part, word: l.textContent.trim(), pic: !!l.querySelector('svg'), forced: !!l.dataset.forced, inside: r.left >= pr.left + 5 * MM - 0.5 && r.right <= pr.right - 5 * MM + 0.5 && r.top >= pr.top + 5 * MM - 0.5, touch, onText }; }); }),
      cells: pages.reduce((a, pg) => a + pg.querySelectorAll('.xps-q').length, 0),
      over: pages.filter(pg => { const r = pg.getBoundingClientRect(); return Math.abs(r.height - 297 * MM) > 2 || [...pg.querySelectorAll('.xps-q')].some(c => c.getBoundingClientRect().bottom > r.bottom - 5 * MM); }).length,
      order: [...document.querySelectorAll('[data-paper-name]')].map(x => x.dataset.paperName) };
  });
  ok(s.pages >= 1 && s.cells >= 6, `student packet: the Extra practice sheet is there (${s.pages} pages, ${s.cells} problems)`);
  ok(s.all === 'home', 'the sheet is labeled Homework (data-all=home): ' + s.all);
  ok(s.title.every(t => t === TITLE), 'every sheet page has its title: ' + s.title.join(' | '));
  ok(s.labels.every(ls => ls.length === 1 && ls[0].part === 'home' && ls[0].word === 'Homework' && ls[0].pic && !ls[0].forced && ls[0].inside && !ls[0].touch && !ls[0].onText),
    'each sheet page: one green Homework label with its picture, inside the page, touching nothing: ' + JSON.stringify(s.labels));
  ok(!s.over, 'no sheet page overflows in the print document');
  ok(s.order.indexOf('xps') > s.order.indexOf('homework') && s.order.indexOf('homework') >= 0, 'the sheet comes after the homework paper: ' + s.order.join(','));
  if (SHOT) { const el = await stu.$('.pk-xps .page'); if (el) await el.screenshot({ path: path.join(SHOT, 'short-packet-xps.png') }); }
  await stu.close();
  const ad = await printDoc('adult');
  const a = await ad.evaluate(() => { const w = document.querySelector('[data-paper-name=xps-key]'), pages = w ? [...w.querySelectorAll('.page')] : [];
    return { pages: pages.length, key: pages.every(pg => pg.classList.contains('xps-key') && /: answer key$/.test(pg.querySelector('.xps-bar').textContent)), labels: w ? w.querySelectorAll('.stp').length : -1,
      cells: pages.reduce((x, pg) => x + pg.querySelectorAll('.xps-q').length, 0), filled: pages.some(pg => [...pg.querySelectorAll('.rg-dc')].some(d => d.textContent.trim())) }; });
  ok(a.pages === s.pages && a.cells === s.cells && a.key && a.filled && a.labels === 0, 'adult set: the Extra practice key, same pages and problems, answers filled, no label: ' + JSON.stringify(a));
  await ad.close();
  // Support: the Support sheet
  const sup = await p.evaluate(async () => { const B = await AwsajXpSheet.build({ level: 'support' }), C = await AwsajXpSheet.build({ level: 'core' });
    const avg = X => X.problems.reduce((s, q) => s + q.levelIndex, 0) / X.problems.length; return { s: avg(B), c: avg(C), lv: B.level }; });
  ok(sup.lv === 'support' && sup.s < sup.c, 'Support: easier levels than Core (average level ' + sup.s.toFixed(2) + ' < ' + sup.c.toFixed(2) + ')');
  ok(!errs.length, 'Short lesson page errors: ' + errs.slice(0, 3).join(' | '));
  await ctx.close();
}

// every lesson with taught types: the layout numbers per problem type
async function sweep(b, out) {
  const d = JSON.parse(fs.readFileSync(path.join(ROOT, 'lessons/player/regen_matches.json'), 'utf8'));
  const slugs = [];
  for (const dir of fs.readdirSync(path.join(ROOT, 'lessons'))) {
    const f = path.join(ROOT, 'lessons', dir, 'index.html'); if (!fs.existsSync(f)) continue;
    const m = /window\.LESSON = \{"id": "([^"]+)"/.exec(fs.readFileSync(f, 'utf8')); if (!m) continue;
    const ms = d.lessons[m[1]] || []; if (ms.some(x => ['ido', 'wedo', 'youdo', 'exit'].includes(x[0]))) slugs.push(dir);
  }
  const p = await b.newPage({ viewport: { width: 1000, height: 1300 } });
  await p.goto(`${B}/lessons/player/xpsheet_preview.html?lesson=${slugs[0]}&level=core`);
  await p.waitForFunction(() => window.__xpReady, null, { timeout: 90000 });
  const rows = [], T = {};
  for (const slug of slugs) for (const level of ['core', 'support']) {
    const r = await p.evaluate(async ([s, l, T, F]) => { try { const B = await window.__xpBuild(s, l); if (B.none) return { none: true };
      const fn = new Function('return ' + F)(); const c = fn(B, T); return { bad: c.bad, pages: B.pages.length, cells: B.report.sheet.cells.concat(B.report.key.cells), grade: window.LESSON.grade };
    } catch (e) { return { error: String(e.message || e) }; } }, [slug, level, TITLE, drawAndCheck.toString()]);
    rows.push(Object.assign({ slug, level }, r));
    (r.cells || []).forEach(c => { const t = T[c.type] || (T[c.type] = { type: c.type, cells: 0, lessons: new Set(), grades: new Set(), bad: 0, small: 0, zoomed: 0, minText: 99, minPic: 999, ex: [] });
      t.cells++; t.lessons.add(slug); t.grades.add(r.grade); if (c.bad.length) { t.bad++; if (t.ex.length < 3) t.ex.push(slug + ' ' + level + ' ' + c.n + ': ' + c.bad.join('; ')); }
      if (c.minText < 12) { t.small++; if (t.ex.length < 3) t.ex.push(slug + ' ' + level + ' ' + c.n + ': text ' + c.minText); }
      if (c.zoom < 0.8) t.zoomed++; t.minText = Math.min(t.minText, c.minText); if (c.pic) t.minPic = Math.min(t.minPic, c.pic[0]); });
    const bad = (r.bad || []).length || r.error;
    if (bad) console.log('  ' + slug + ' ' + level + ': ' + (r.error || r.bad.slice(0, 3).join(' | ')));
  }
  const types = Object.values(T).map(t => Object.assign({}, t, { lessons: t.lessons.size, grades: [...t.grades].sort() }));
  fs.writeFileSync(out, JSON.stringify({ lessons: slugs.length, sheets: rows.length, failed: rows.filter(r => (r.bad || []).length || r.error).map(r => ({ slug: r.slug, level: r.level, bad: r.bad, error: r.error })), types }, null, 1));
  console.log(`  sweep: ${slugs.length} lessons, ${rows.length} sheets, ${rows.filter(r => (r.bad || []).length || r.error).length} with a problem -> ${out}`);
  await p.close();
}

(async () => {
  const b = await chromium.launch();
  try {
    if (ALL) await sweep(b, ALL);
    else { skillFit(); await sheetSet(b); await shortPrint(b); }
  } catch (e) { fails++; console.log('  FAIL (threw)', e.stack || e); }
  await b.close();
  console.log(`xpsheet_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
