// Short lesson (Tim, 12-13 Dec; lessons/player/short.js, shortprint.js; /mnt/project-files/short-homework/PLAN.md).
// On the G2 lesson "Add 10s across a 100" (A+ layout, 1366x768):
//  - the Lesson menu has "Short lesson" (no Group view); it opens the Short panel; option A and 2 groups are the default
//  - Start: the board shows 9 teaching slides in order (Title, Learn, I Do 1-2, We Do 1-3, You Do 1, Exit), Next steps
//    through exactly those, the count reads "n / 9", the chip shows the part and its minutes (6, 7, 4, 3)
//  - A's review: the warm-up (4 boxes) and yesterday's practice (the previous lesson's 3 You Do problems)
//  - B, C and D change the review set; D with 2 groups: teach first (with the warm-up), then You Do 2-3, Extra Practice, Exit
//  - Groups: 3 groups = 3 parts of 13 minutes (Review, Teach 7 + 6, Practice = You Do 1, exit ticket, Extra Practice); the Stations
//    timer follows; D with 3 groups is the Review / Teach / Practice rotation
//  - the homework box names the problems not reached by label (You Do 2, 3) + the homework paper, and the I can line
//  - My setup: the tick grid with pictures; teaching rows have no Home tick; a named setup is saved and comes back; the
//    labels follow the grid; the after-class "What did we reach?" ticks shape tomorrow's Review only
//  - the setting is saved: after a reload the option and the short board come back; Show all brings the full lesson
//  - Print: the student packet = the lesson's sheet pages 1-5 once, in order, each problem labeled (A: warm review, pre not
//    today, learn / I Do / We Do 1-3 / You Do 1 / Exit teach, You Do 2-3 homework; D: You Do 2-3 and Exit practice, warm
//    teach); every label has a picture and a word, is 5 mm inside the page and touches no number, page number, text,
//    picture or answer box; the adult set: the teaching slides (2 a page), the folded pages (Review: 2 pages; Teach: 3
//    pages with several problems each, the page strip, numbers 1, 2, 3, the answer, Show / Ask / Class echo), the keys
//  - the full lesson print (Show all) has no labels and sheet.html on disk is unchanged
//  - a sweep: the labels on about 30 lessons, PK to G5, never overlap (skip with --quick)
//  - group.html opens the lesson's Short lesson
//   node lessons/_kit/handoff/team/tests/short_view_test.js PORT [--quick]     (SHOT=<folder> saves screenshots)
'use strict';
require('./teacher_view.js');
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8977), B = `http://localhost:${PORT}`, QUICK = process.argv.includes('--quick');
const SHOT = process.env.SHOT || '';
const ROOT = path.resolve(__dirname, '../../../../..');
const SLUG = 'g2-add-10s-across-a-100';
const LESSON = `/lessons/${SLUG}/index.html?layout=aplus`;
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const md5 = f => crypto.createHash('md5').update(fs.readFileSync(f)).digest('hex');

// in a print window: every label against what it must never touch (run inside the page)
function overlapCheck() {
  const MM = 96 / 25.4, out = { n: 0, bad: [], noPic: 0, edge: 0, forced: 0 };
  const hit = (a, b, p) => a.left < b.right - p && a.right > b.left + p && a.top < b.bottom - p && a.bottom > b.top + p;
  document.querySelectorAll('.stp').forEach(s => {
    if (s.closest('.ft')) return;                                       // the fluency page's footer label is in the flow
    out.n++;
    const pg = s.closest('.page, .imgpage, .flupg'); if (!pg) return;
    const r = s.getBoundingClientRect(), pr = pg.getBoundingClientRect();
    if (s.dataset.part !== 'skip' && !(s.querySelector('svg') && /\w/.test(s.textContent))) out.noPic++;
    if (s.dataset.forced) out.forced++;
    if (r.left < pr.left + 5 * MM - 0.5 || r.top < pr.top + 5 * MM - 0.5 || r.right > pr.right - 5 * MM + 0.5 || r.bottom > pr.bottom - 5 * MM + 0.5) out.edge++;
    // a picture: its drawn shapes (the empty part of an svg frame is not the picture); very many shapes: the whole frame
    const shapes = [...pg.querySelectorAll('svg')].filter(v => !v.closest('.stp, .stl') && !v.parentElement.closest('svg')).flatMap(v => { const sh = [...v.querySelectorAll('rect, path, line, polyline, polygon, circle, ellipse, text, image, use')]; return !sh.length || sh.length > 600 ? [v] : sh; });
    // answer boxes, frames, chart cells: any element with a border or a fill (not the problem box or page structure)
    // (the squared working space of a calculation box, .cgrid or .gridpad, is empty space to write in, not a drawing)
    const drawn = [...pg.querySelectorAll('*')].filter(e => !e.closest('.stp, .stl, svg, .cgrid, .gridpad') && !e.matches('[data-q], .page, .pbody, .blk, .row, .grid, .cell, .pp-card, .phead, .bar, .sbar, .pages, .cgrid, .gridpad, .cut') && (() => {
      const cs = getComputedStyle(e), bg = cs.backgroundColor;
      return (parseFloat(cs.borderTopWidth) >= 1 && cs.borderTopStyle !== 'none') || (parseFloat(cs.borderLeftWidth) >= 1 && cs.borderLeftStyle !== 'none') || (bg && bg !== 'transparent' && !/rgba\([^)]*,\s*0\)/.test(bg) && bg !== 'rgb(255, 255, 255)'); })());
    const obs = [...pg.querySelectorAll('.num, .pn, .dtag, img, .pp-n')].filter(e => !e.closest('.stp, .stl')).concat(shapes, drawn);
    obs.forEach(e => { const q = e.getBoundingClientRect(); if ((q.width || q.height) && hit(r, q, 0.5)) out.bad.push((e.className && e.className.baseVal !== undefined ? 'svg' : e.className) + ' vs ' + s.textContent); });
    const tw = document.createTreeWalker(pg, NodeFilter.SHOW_TEXT); let t;
    while ((t = tw.nextNode())) { if (!t.nodeValue.trim() || !t.parentElement || t.parentElement.closest('.stp, .stl')) continue;
      const rg = document.createRange(); rg.selectNodeContents(t); for (const q of rg.getClientRects()) if (q.width && hit(r, q, 0.5)) { out.bad.push('text "' + t.nodeValue.trim().slice(0, 20) + '" vs ' + s.textContent); break; } }
  });
  return out;
}

(async () => {
  const sheetMd5 = md5(path.join(ROOT, 'lessons', SLUG, 'sheet.html'));
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } });
  const p = await ctx.newPage();
  const errs = [];
  p.on('pageerror', e => errs.push(String(e)));
  // (lessons/player/xpsheet.js, the Extra practice sheet, is on the site now: no 404 is expected for it)
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.route(/^https?:\/\/(?!localhost|127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  const ready = () => p.waitForFunction(() => window.AwsajShort && document.querySelector('#apNav') && document.querySelector('#apLesson'), null, { timeout: 30000 });
  await p.goto(B + LESSON); await ready();
  await p.evaluate(() => { localStorage.removeItem('awsajShort'); localStorage.setItem('awsajAssess:pace', 'Standard'); localStorage.removeItem('awsaj_pathway'); localStorage.removeItem('awsaj_stations'); localStorage.removeItem('awsaj_stations_timer'); });
  await p.reload(); await ready(); await p.waitForTimeout(800);
  const planReady = () => p.waitForFunction(() => document.querySelector('#shPlan .shpart'), null, { timeout: 30000 }).then(() => p.waitForTimeout(300));
  // a print window: opened by AwsajShort.print(which), ready when its labels and folded pages are done
  const printDoc = async which => {
    const [pop] = await Promise.all([ctx.waitForEvent('page'), p.evaluate(w => AwsajShort.print(w), which)]);
    pop.on('pageerror', e => errs.push('print: ' + e));
    await pop.waitForFunction(() => window.__shortReady, null, { timeout: 90000 }); await pop.waitForTimeout(300);
    return pop;
  };
  const partsOf = pop => pop.evaluate(() => { const o = {}; document.querySelectorAll('.pk-sheet [data-q]').forEach(x => { o[x.dataset.q] = x.dataset.part || ''; }); return o; });

  // the Lesson menu
  await p.click('#sbMoreBtn'); await p.click('#sbMore [data-mi=lesson] .sb-mb');      // in the one bar: More, Lesson menu
  await p.waitForTimeout(200);
  const menu = await p.evaluate(() => [...document.querySelectorAll('#apLessonMenu [data-cmd]')].map(b => b.dataset.cmd + ':' + b.textContent.trim()));
  ok(menu.some(x => /^short:Group lesson set-up/.test(x)), 'Lesson menu has Group lesson set-up');
  ok(!menu.some(x => /^group:/.test(x) || /Group view/.test(x)), 'Lesson menu has no Group view');
  await p.click('#apLessonMenu [data-cmd=short]');
  await p.waitForSelector('#shBox.open [data-part=review] .shit', { timeout: 30000 });
  ok(await p.evaluate(() => AwsajShort.opt() === 'A' && document.querySelector('#shBox .sho.on').dataset.opt === 'A' && AwsajShort.groups() === 2), 'option A and 2 groups are the default');
  const revA = await p.evaluate(() => [...document.querySelectorAll('#shPlan [data-part=review] .shit')].map(x => x.innerText.replace(/\s+/g, ' ')));
  ok(revA.length === 4 && /Warm-up/.test(revA[0]) && /4 boxes/.test(revA[0]) && revA.slice(1).every(x => /Yesterday's practice/.test(x)), `A review: warm-up + 3 of yesterday's You Do (${revA.join(' | ')})`);
  ok(/Add 1s across a 10/.test(await p.evaluate(() => document.querySelector('#shPlan [data-part=review]').innerText)), 'yesterday = the previous lesson on Standard pacing (Add 1s across a 10)');
  const teachN = await p.evaluate(() => document.querySelectorAll('#shPlan [data-part=teach] .shit').length);
  ok(teachN === 9, 'Teach part lists 9 slides (' + teachN + ')');
  // the homework box (A, 2 groups): You Do 2, 3 not reached; homework = the homework paper + You Do 2, 3; the I can line
  const hw = await p.evaluate(() => { const g = k => (document.querySelector(`#shBox [data-hw=${k}]`) || {}).innerText || ''; return { nr: g('notreached'), hw: g('homework'), say: g('say'), ican: g('ican'),
    circles: [...document.querySelectorAll('#shBox [data-hw=homework] .sh-cn')].map(x => x.textContent).join(','), rule: /Only what was taught goes home/.test(document.querySelector('#shBox [data-home]').innerText) }; });
  ok(hw.nr === 'You Do 2, 3' && /You Do 2, 3/.test(hw.hw) && /homework paper \(Core\)/.test(hw.hw) && hw.circles === '2,3' && !/youdo-/.test(hw.nr + hw.hw), 'homework box: You Do 2, 3 (big circled 2, 3) + the homework paper: ' + JSON.stringify(hw));
  ok(/I can add 10s across a 100/.test(hw.ican) && /homework paper/.test(hw.say) && /Bring it back/.test(hw.say) && hw.rule, 'homework box: practise the I can line; say it out loud; only what was taught goes home');
  if (SHOT) await p.screenshot({ path: SHOT + '/short-panel-A.png' });

  // Start: 9 slides in order
  await p.click('#shBox [data-start]'); await p.waitForTimeout(600);
  const st = await p.evaluate(() => ({ keep: AwsajShort.keep(), secs: AwsajShort.keep().map(i => AwsajPlayer.slides[i].dataset.sec), cur: AwsajPlayer.nav.cur(), count: document.getElementById('count').textContent,
    chip: (document.querySelector('#shChip') || {}).innerText || '', vis: !!(document.querySelector('#shChip') && document.querySelector('#shChip').offsetWidth), segs: AwsajShort.segs().map(s => s.min) }));
  ok(st.secs.join(',') === 'Title,Learn,I Do,I Do,We Do,We Do,We Do,You Do,Exit', 'teaching slides in order: ' + st.secs.join(','));
  ok(st.cur === st.keep[0] && st.count === '1 / 9', `starts on slide 1 of 9 (${st.count})`);
  // the parts and their minutes: on the row of lesson parts (coach.js, 25 Dec); the old chip shows only where that row does not
  const row = await p.evaluate(() => ((document.querySelector('#coachRow') || {}).innerText || '').replace(/\s+/g, ' '));
  ok(/CORE 20 MIN I Do 6 min We Do 7 min You Do 4 min Exit 3 min/i.test(row) || (/6 min/.test(st.chip) && /Learn \+ I Do/.test(st.chip)), 'the row shows each part and its minutes: ' + (row || st.chip));
  ok(st.segs.join(',') === '6,7,4,3', 'part times 6, 7, 4, 3');
  const fit = await p.evaluate(() => [...document.querySelectorAll('#apbar .ap-cl')].map(c => [c.id, Math.round(c.getBoundingClientRect().right)]).filter(x => x[1] > innerWidth + 1));
  ok(!fit.length, 'the tool bar still fits with the chip: ' + JSON.stringify(fit));
  const seen = [st.cur];
  for (let k = 0; k < 10; k++) { await p.evaluate(() => document.getElementById('next').click()); await p.waitForTimeout(60); seen.push(await p.evaluate(() => AwsajPlayer.nav.cur())); }
  const uniq = [...new Set(seen)];
  ok(JSON.stringify(uniq) === JSON.stringify(st.keep), 'Next steps through exactly the 9 short slides: ' + uniq.join(','));
  ok(await p.evaluate(() => document.getElementById('count').textContent) === '9 / 9', 'the last is 9 / 9');

  // B, C, D change the review set
  await p.evaluate(() => AwsajShort.open()); await p.waitForTimeout(300);
  const reviewOf = async k => {
    await p.click(`#shBox [data-opt=${k}]`); await planReady();
    return p.evaluate(() => { const r = document.querySelector('#shPlan [data-part=review], #shPlan [data-part=practice]');
      return { kind: r.dataset.part, first: document.querySelector('#shPlan .shpart').dataset.part, parts: [...document.querySelectorAll('#shPlan .shpart')].map(x => x.dataset.part).join(','), blocks: [...r.querySelectorAll('.shblk')].map(x => x.innerText.split(' · ')[0]), items: r.querySelectorAll('.shit').length }; });
  };
  const rB = await reviewOf('B');
  ok(rB.blocks.join(',') === 'Warm-up,Check slides,Get ready' && rB.items === 4, 'B: warm-up, Check, 2 Get ready problems: ' + JSON.stringify(rB));
  const rC = await reviewOf('C');
  ok(rC.blocks.join(',') === 'Warm-up,Yesterday\'s practice,Get ready' && rC.items === 5, 'C: warm-up, yesterday, 1 Get ready: ' + JSON.stringify(rC));
  const rD = await reviewOf('D');
  ok(rD.first === 'teach' && rD.kind === 'practice' && rD.blocks.join(',') === 'You Do 2-3,Extra Practice,Exit ticket', 'D (2 groups): teach first, then practice: ' + JSON.stringify(rD));
  ok(await p.evaluate(() => /Best one after the other/.test(document.querySelector('#shBox [data-opt=D]').innerText)), 'D says: best one after the other, not as a swap');
  const dKeep = await p.evaluate(() => AwsajShort.keep().map(i => AwsajPlayer.slides[i].dataset.sec));
  ok(dKeep[1] === 'Warm-up' && !dKeep.includes('Exit') && dKeep.length === 9, 'D teaching: the warm-up first, no exit ticket: ' + dKeep.join(','));
  // D print labels (2 groups): You Do 2-3 and the exit ticket practice; the warm-up teach
  {
    const pop = await printDoc('stu'); const q = await partsOf(pop);
    ok(q['youdo-3'] === 'practice' && q['youdo-6'] === 'practice' && q['exit-0'] === 'practice' && ['warm-0', 'warm-1', 'warm-2', 'warm-3'].every(k => q[k] === 'teach') && q['youdo-0'] === 'teach', 'D labels: You Do 2, 3 and Exit practice, warm-up teach: ' + JSON.stringify(q));
    await pop.close();
  }
  // a resource switched off is saved too
  await p.click('#shBox input[data-res=xp]'); await p.waitForTimeout(500);
  ok(await p.evaluate(() => JSON.parse(localStorage.getItem('awsajShort')).res.D.xp === false), 'switching a part off is saved');
  await p.click('#shBox input[data-res=xp]'); await p.waitForTimeout(300);
  // D with 3 groups: the Review / Teach / Practice rotation, Practice = You Do 1, the exit ticket, Extra Practice (Tim, 25 Dec)
  await p.click('#shBox [data-groups="3"]'); await planReady();
  const d3 = await p.evaluate(() => ({ parts: [...document.querySelectorAll('#shPlan .shpart')].map(x => x.dataset.part + ':' + x.querySelector('b').textContent).join(' | '),
    prac: [...document.querySelectorAll('#shPlan [data-part=practice] .shblk')].map(x => x.innerText.split(' · ')[0]).join(','), card: document.querySelector('#shBox [data-opt=D]').innerText }));
  ok(/^review:Review · 13 min \| teach:Teach · 13 min \| practice:Practice · 13 min$/.test(d3.parts) && d3.prac === 'You Do 1,Exit ticket,Extra Practice' && /Review \/ Teach \/ Practice rotation/.test(d3.card), 'D with 3 groups: the rotation, Practice = You Do 1, the exit ticket, Extra Practice: ' + JSON.stringify(d3));

  // 3 groups, A: 3 parts of 13 minutes; Teach 7 + 6; the Stations timer follows
  await p.click('#shBox [data-opt=A]'); await planReady();
  const g3 = await p.evaluate(() => ({ parts: [...document.querySelectorAll('#shPlan .shpart')].map(x => x.dataset.part + ':' + x.querySelector('b').textContent), segs: AwsajShort.segs().map(s => s.min).join(','),
    rev: [...document.querySelectorAll('#shPlan [data-part=review] .shblk')].map(x => x.innerText.replace(/\s+/g, ' ')).join(' | '), thumbs: document.querySelectorAll('#shPlan .shit .sh-th').length,
    timer: window.AwsajStationTimer ? AwsajStationTimer.opts() : null, head: document.querySelector('#shBox .shh').innerText }));
  ok(g3.parts.join(' | ') === 'review:Review · 13 min | teach:Teach · 13 min | practice:Practice · 13 min' && g3.segs === '7,6' && /Warm-up · 5 min/.test(g3.rev) && /Yesterday's practice · 8 min/.test(g3.rev), '3 groups: 3 parts of 13 minutes, Teach 7, 6, Review 5 + 8: ' + JSON.stringify(g3));
  ok(g3.thumbs >= 15, '3 groups: Today\'s plan keeps the pictures (' + g3.thumbs + ')');
  ok(g3.timer && g3.timer.groups === 3 && g3.timer.min === 13 && /3 groups, 13 minutes each/.test(g3.head), 'the Stations timer follows: 3 groups x 13 ' + JSON.stringify(g3.timer));
  if (SHOT) await p.screenshot({ path: SHOT + '/short-panel-A3.png' });
  {
    // 3 groups packet: the lesson sheet (You Do 1 and the exit ticket are Practice), the homework paper, the Extra Practice pages (Practice)
    const pop = await printDoc('stu');
    const pk = await pop.evaluate(() => ({ order: [...document.querySelectorAll('[data-paper-name]')].map(x => x.dataset.paperName), warm: [...document.querySelectorAll('.pk-warmup .stp')].map(s => s.dataset.part).join(','),
      flu: [...document.querySelectorAll('.pk-fluency .stp')].map(s => s.dataset.part).join(','), home: [...document.querySelectorAll('.pk-homework .page:first-child .stp')].map(s => s.dataset.part).join(','),
      xp: [...new Set([...document.querySelectorAll('.pk-xp .stp')].map(s => s.dataset.part))].join(',') }));
    ok(pk.order.join(',') === 'sheet,yday,homework,xps,xp', '3 groups packet order: sheet, yesterday, homework, Extra practice sheet, Extra Practice pages: ' + pk.order.join(','));
    ok(pk.xp === 'practice' && pk.home === 'home', '3 groups: the Extra Practice pages labeled Practice, the homework paper Homework ' + JSON.stringify(pk));
    if (SHOT) { const e = await pop.$('.pk-warmup .page'); if (e) await e.screenshot({ path: SHOT + '/short-practice-front.png' }); const f = await pop.$('.pk-fluency'); if (f) await f.screenshot({ path: SHOT + '/short-practice-back.png' }); }
    await pop.close();
    const ad = await printDoc('adult');
    const A = await ad.evaluate(() => ({ keys: [...document.querySelectorAll('.pk-key')].map(x => x.dataset.paperName).join(','), card: !!document.querySelector('[data-fold=practice-card]'),
      cardText: (document.querySelector('[data-fold=practice-card] .bot') || {}).innerText || '' }));
    ok(/homework-key/.test(A.keys), 'adult set (3 groups): homework key: ' + A.keys);
    ok(A.card && /Get it/.test(A.cardText) && /Stuck/.test(A.cardText) && /partner/.test(A.cardText), 'adult set (3 groups): the folded Practice table card');
    await ad.close();
  }

  // My setup: the tick grid
  await p.click('#shBox [data-opt=M]'); await p.waitForSelector('#shBox [data-grid]', { timeout: 30000 }); await p.waitForTimeout(400);
  const grid = await p.evaluate(() => { const rows = [...document.querySelectorAll('#shBox [data-grid] tbody tr')];
    return { rows: rows.map(r => r.dataset.row), cols: [...document.querySelectorAll('#shBox [data-grid] thead th')].map(t => t.textContent.trim()).join(','),
      pics: rows.filter(r => r.querySelector('.sh-th')).length, ticks: rows.map(r => r.dataset.row + ':' + ([...r.querySelectorAll('input:checked')].map(i => i.dataset.cell.split(':').pop()).join('') || '-')).join(' '),
      homeOnTeach: rows.filter(r => ['check', 'learn', 'ido12', 'wedo13', 'wedo4', 'exit'].includes(r.dataset.row) && r.querySelector('input[data-cell$=":home"]')).map(r => r.dataset.row),
      dots: [...document.querySelectorAll('#shBox [data-grid] td.no')].length }; });
  ok(grid.cols === 'Lesson part,Review,Teach,Practice,Home,Min' && grid.pics === grid.rows.length && grid.rows.length >= 12, 'My setup grid (3 groups): Review / Teach / Practice / Home columns, a picture on every row: ' + JSON.stringify(grid.rows));
  ok(/warm:review/.test(grid.ticks) && /yday:review/.test(grid.ticks) && /learn:teach/.test(grid.ticks) && /youdo:2:home/.test(grid.ticks) && /youdo:1:practice/.test(grid.ticks) && /xp:practice/.test(grid.ticks), 'My setup starts from option A: ' + grid.ticks);
  ok(!grid.homeOnTeach.length && grid.dots >= 5, 'teaching parts (Check, Learn, I Do, We Do, Exit) have no Home tick: ' + JSON.stringify(grid.homeOnTeach));
  ok(await p.evaluate(() => AwsajShort.setCell('learn', 'home') === false && AwsajShort.setCell('exit', 'home') === false), 'setCell refuses a teaching part at Home');
  // move You Do 2 to Practice, You Do 3 to Teach; over 13 minutes the Teach total turns red
  await p.click('#shBox input[data-cell="youdo:2:practice"]'); await planReady();
  await p.click('#shBox input[data-cell="youdo:3:teach"]'); await planReady();
  await p.click('#shBox input[data-cell="check:teach"]'); await planReady();
  const red = await p.evaluate(() => ({ teach: document.querySelector('#shBox [data-sum=teach]').textContent, over: document.querySelector('#shBox [data-sum=teach]').classList.contains('over') }));
  ok(red.over && +red.teach > 13, 'a group over its 13 minutes turns red: ' + JSON.stringify(red));
  await p.click('#shBox input[data-cell="check:teach"]'); await planReady();
  await p.fill('#shName', 'Thursday groups'); await p.click('#shBox [data-savesetup]'); await p.waitForTimeout(400);
  if (SHOT) { await p.evaluate(() => document.querySelector('#shBox [data-grid]').scrollIntoView()); await p.screenshot({ path: SHOT + '/short-mysetup.png' }); }
  await p.reload(); await ready(); await p.waitForTimeout(800);
  await p.evaluate(() => AwsajShort.open()); await p.waitForSelector('#shBox [data-grid]', { timeout: 30000 }); await p.waitForTimeout(400);
  const back = await p.evaluate(() => ({ opt: AwsajShort.opt(), list: AwsajShort.setups(), name: document.getElementById('shName').value, y2: document.querySelector('#shBox input[data-cell="youdo:2:practice"]').checked, y3: document.querySelector('#shBox input[data-cell="youdo:3:teach"]').checked, sel: document.getElementById('shSetups').value, head: document.querySelector('#shBox .shh').innerText }));
  ok(back.opt === 'M' && back.list.includes('Thursday groups') && back.name === 'Thursday groups' && back.y2 && back.y3 && back.sel === 'Thursday groups' && /Thursday groups/.test(back.head), 'a saved setup comes back after a reload: ' + JSON.stringify(back));
  {
    const pop = await printDoc('stu'); const q = await partsOf(pop);
    ok(q['youdo-3'] === 'practice' && q['youdo-6'] === 'teach' && q['learn'] === 'teach' && q['warm-0'] === 'review' && q['pre-0'] === 'skip', 'the labels follow the grid: ' + JSON.stringify(q));
    await pop.close();
  }
  const keepSlides = await p.evaluate(() => AwsajShort.keep().map(i => AwsajPlayer.slides[i].dataset.sec).join(','));
  ok(/We Do,You Do$/.test(keepSlides), 'My setup: You Do 3 ticked Teach is on the board: ' + keepSlides);
  // after class: "What did we reach?" changes only tomorrow's Review
  await p.click('#shBox input[data-reach="wedo13"]'); await p.waitForTimeout(300);
  ok(await p.evaluate(() => JSON.stringify(JSON.parse(localStorage.getItem('awsajShort')).reached['g2-add-10s-across-a-100']) === '["wedo-0","wedo-1","wedo-2"]'), 'What did we reach: an unticked part is saved for this lesson');
  await p.click('#shBox input[data-reach="wedo13"]'); await p.waitForTimeout(300);
  ok(await p.evaluate(() => !JSON.parse(localStorage.getItem('awsajShort')).reached['g2-add-10s-across-a-100']), 'What did we reach: ticked again, nothing is kept');
  // yesterday's lesson did not reach its We Do 1: today's Review adds it first (and today's sheet labels do not change)
  await p.evaluate(() => { const s = JSON.parse(localStorage.getItem('awsajShort')); s.reached = { 'g2-add-1s-across-a-10': ['wedo-0'] }; s.opt = 'A'; s.groups = 2; localStorage.setItem('awsajShort', JSON.stringify(s)); });
  await p.reload(); await ready(); await p.waitForTimeout(800);
  await p.evaluate(() => AwsajShort.open()); await planReady();
  const yd = await p.evaluate(() => document.querySelector('#shPlan [data-part=review]').innerText.replace(/\s+/g, ' '));
  ok(/Not reached yesterday, added first: We Do 1/.test(yd), 'tomorrow\'s Review adds what was not reached yesterday: ' + yd.slice(0, 160));
  await p.evaluate(() => { const s = JSON.parse(localStorage.getItem('awsajShort')); s.reached = {}; localStorage.setItem('awsajShort', JSON.stringify(s)); });
  await p.reload(); await ready(); await p.waitForTimeout(1000);

  // saved: reload
  const after = await p.evaluate(() => ({ opt: AwsajShort.opt(), on: AwsajShort.on(), n: AwsajShort.keep().length, chip: !!(document.querySelector('#shChip') && document.querySelector('#shChip').offsetWidth) }));
  ok(after.opt === 'A' && after.on && after.n === 9 && after.chip, 'after a reload: option A and the short board are back ' + JSON.stringify(after));

  // print: the student packet and the adult set
  await p.evaluate(() => AwsajNav.openPrint({ only: 'g2' })); await p.waitForTimeout(400); await p.click('[data-pick=g2adult]');
  const pm = await p.evaluate(() => { const b = document.getElementById('navPrintBox'); return { stu: !!b.querySelector('[data-pick=g2stu].on'), adult: !!b.querySelector('[data-pick=g2adult]'), rows: [...b.querySelectorAll('input[data-short]')].map(i => i.dataset.short + ':' + i.checked) }; });
  ok(pm.stu && pm.adult && /slides:true/.test(pm.rows.join()) && /foldT:true/.test(pm.rows.join()) && /dbl:false/.test(pm.rows.join()), 'Print offers the student packet and the teacher set: ' + JSON.stringify(pm));
  if (SHOT) await p.screenshot({ path: SHOT + '/short-print-menu.png' });
  await p.keyboard.press('Escape');
  {
    const pop = await printDoc('stu');
    const doc = await pop.evaluate(() => ({ sheetPages: [...document.querySelectorAll('.pk-sheet .page')].map(pg => (pg.querySelector('.pn') || {}).textContent), order: [...document.querySelectorAll('[data-paper-name]')].map(x => x.dataset.paperName).join(','),
      yday: [...document.querySelectorAll('.pk-yday .page .title')].map(x => x.textContent.trim()).join('|'), stamps: window.__stamps }));
    ok(doc.sheetPages.join(',') === '1,2,3,4,5', 'student packet: the lesson sheet pages 1 to 5, once, in order: ' + doc.sheetPages.join(','));
    ok(doc.order === 'sheet,yday,homework,xps' && /Add 1s across a 10/.test(doc.yday), 'student packet (A, 2 groups): sheet, yesterday\'s practice page, homework paper, Extra practice sheet: ' + doc.order);
    const q = await partsOf(pop);
    const want = { 'warm-0': 'review', 'warm-3': 'review', 'pre-0': 'skip', 'pre-2': 'skip', learn: 'teach', 'ido-0': 'teach', 'ido-1': 'teach', 'wedo-0': 'teach', 'wedo-2': 'teach', 'youdo-0': 'teach', 'exit-0': 'teach', 'youdo-3': 'home', 'youdo-6': 'home' };
    const wrong = Object.keys(want).filter(k => q[k] !== want[k]);
    ok(!wrong.length, 'A labels by key: ' + (wrong.length ? wrong.map(k => k + '=' + q[k]).join(' ') : 'all right'));
    const ov = await pop.evaluate(overlapCheck);
    ok(ov.n >= 10 && !ov.bad.length && !ov.edge && !ov.forced, `no label touches a number, page number, text, picture or answer box, all 5 mm inside (${ov.n} labels): ` + ov.bad.slice(0, 4).join(' | '));
    ok(!ov.noPic, 'every label has a picture and a word (' + ov.noPic + ' without)');
    const p4 = await pop.evaluate(() => { const pg = document.querySelectorAll('.pk-sheet .page')[3]; return [...pg.querySelectorAll('.stp')].map(s => s.dataset.part + (s.dataset.on ? '@bar' : '')).join(','); });
    ok(p4 === 'teach,teach,home', 'sheet page 4: We Do 3 Teach, You Do 1 Teach, You Do 2 Homework, each on its box (the You Do bar is mixed): ' + p4);
    if (SHOT) { await pop.addStyleTag({ content: '#ppbar{display:none!important}' }); const e = (await pop.$$('.pk-sheet .page'))[3]; await e.screenshot({ path: SHOT + '/short-sheet-page4.png' }); }
    await pop.close();
    const ad = await printDoc('adult');
    const A = await ad.evaluate(() => ({ t: document.querySelectorAll('.tpage').length, ts: document.querySelectorAll('.tpage .ts').length,
      folds: [...document.querySelectorAll('.fold[data-fold]')].map(f => ({ part: f.dataset.fold, page: f.dataset.page, of: f.dataset.of, keys: f.dataset.keys, n: f.querySelectorAll('.its .it').length,
        nums: [...f.querySelectorAll('.its .it > .bn')].map(x => x.textContent).join(','), top: f.querySelectorAll('.top .fm').length, strip: (f.querySelector('[data-strip]') || {}).innerText || '',
        ans: f.querySelectorAll('.its .ia').length, show: f.querySelectorAll('.its .tg').length, fit: (f.querySelector('.its') || { dataset: {} }).dataset.fit, models: f.querySelectorAll('.top .fm [data-q], .top .fm .shw').length })),
      rot: getComputedStyle(document.querySelector('.fold .top')).transform, note: (document.querySelector('[data-note=home]') || {}).innerText || '', stamps: document.querySelectorAll('.stp').length }));
    ok(A.t === 5 && A.ts === 9, `adult set: teaching slides, 2 on a page (${A.t} pages, ${A.ts} slides)`);
    const T = A.folds.filter(f => f.part === 'teach'), R = A.folds.filter(f => f.part === 'review');
    ok(T.length === 3 && T.map(f => f.keys).join(' | ') === 'learn,ido-0,ido-1 | wedo-0,wedo-1,wedo-2 | youdo-0,exit-0', 'folded Teach pages: 3 pages, Learn + I Do, We Do 1-3, You Do 1 + Exit: ' + T.map(f => f.keys).join(' | '));
    ok(T.every(f => f.n >= 2 && f.top === f.n && f.models === f.n && f.nums === Array.from({ length: f.n }, (_, i) => i + 1).join(',')), 'several problems per page, the models on the students\' side, numbers 1, 2, 3 in order: ' + JSON.stringify(T.map(f => [f.n, f.top, f.models, f.nums])));
    ok(T.every((f, i) => /Page 1: Learn, I Do/.test(f.strip) && /Page 2: We Do/.test(f.strip) && /Page 3: You Do 1, Exit/.test(f.strip)) && /✓ Page 1/.test(T[1].strip) && /7 min/.test(T[1].strip), 'the page strip on every Teach page (✓ done, now with its minutes, next): ' + T[1].strip);
    ok(T.every(f => f.ans >= f.n - 1 && f.show >= f.n * 2 && f.fit === '1'), 'each problem: the answer, Show / Ask / Class echo lines; the adult half fits: ' + JSON.stringify(T.map(f => [f.ans, f.show, f.fit])));
    ok(R.length === 2 && R[0].keys === 'warm-0,warm-1,warm-2,warm-3' && R[1].keys === 'youdo-0,youdo-3,youdo-6' && R.every(f => f.fit === '1'), 'folded Review pages: the 4 warm-up boxes on one page, yesterday\'s You Do 1-3 on one page: ' + JSON.stringify(R.map(f => f.keys)));
    ok(/matrix\(-1, .*0, -1/.test(A.rot), 'the students\' half prints upside down (' + A.rot + ')');
    ok(/You Do 2, 3/.test(A.note) && /homework paper/.test(A.note) && /Comes back/.test(A.note) && !A.stamps, 'the homework note: what goes home, what to say, what comes back; no labels in the adult set');
    const wd1 = await ad.evaluate(() => { const it = document.querySelector('.fold[data-fold=teach][data-page="2"] .it'); return it ? it.innerText.replace(/\s+/g, ' ') : ''; });
    ok(/380 \+ 50/.test(wd1) && /430/.test(wd1) && /13 tens/.test(wd1), 'We Do 1: the printed problem, its answer and the guide\'s steps agree (380 + 50 = 430): ' + wd1.slice(0, 140));
    if (SHOT) { await ad.addStyleTag({ content: '#ppbar{display:none!important}' }); const e = await ad.$('.fold[data-fold=teach][data-page="2"]'); await e.screenshot({ path: SHOT + '/short-fold-teach2.png' }); const r = await ad.$('.fold[data-fold=review]'); await r.screenshot({ path: SHOT + '/short-fold-review.png' }); }
    await ad.close();
  }
  // double-sided: each paper starts on a new sheet
  await p.evaluate(() => AwsajShort.setPrint('dbl', true));
  {
    const pop = await printDoc('stu');
    const d = await pop.evaluate(() => { const seq = []; document.querySelectorAll('[data-paper-name], .pk-blank').forEach(x => seq.push(x.classList.contains('pk-blank') ? 'blank' : x.dataset.paperName + ':' + x.querySelectorAll('.page').length)); return seq.join(','); });
    ok(/^sheet:5,blank,yday:\d,(blank,)?homework:\d,(blank,)?xps:\d(,blank)?$/.test(d), 'double-sided: a blank side after an odd paper: ' + d);
    await pop.close();
  }
  await p.evaluate(() => AwsajShort.setPrint('dbl', false));

  // Show all: the full lesson; its print has no labels and sheet.html is unchanged
  await p.evaluate(() => AwsajShort.setOn(false)); await p.waitForTimeout(300);
  await p.evaluate(() => { AwsajPlayer.nav.go(0); document.getElementById('next').click(); });
  ok(await p.evaluate(() => AwsajPlayer.nav.cur() === 1 && !AwsajShort.on() && document.getElementById('count').textContent.endsWith('/ ' + AwsajPlayer.slides.length)), 'Show all: the full lesson again (every slide, Next goes to slide 2)');
  {
    await p.evaluate(() => AwsajNav.openPrint({ only: 'sheet' })); await p.waitForFunction(() => /\d page/.test((document.querySelector('.pz-print small') || {}).textContent || ''), null, { timeout: 60000 });
    ok(await p.evaluate(() => { const d = document.querySelector('.pz-doc').contentDocument; return d.querySelectorAll('.page').length >= 5 && !d.querySelector('.stp, .stl, [data-part]'); }), 'the full lesson print (Show all) has no labels');
    await p.keyboard.press('Escape');
  }
  ok(md5(path.join(ROOT, 'lessons', SLUG, 'sheet.html')) === sheetMd5, 'sheet.html on disk is unchanged');

  // group.html
  await p.goto(B + '/lessons/g2-add-10s-across-a-100/group.html');
  await p.waitForFunction(() => window.AwsajShort && AwsajShort.on(), null, { timeout: 30000 }).catch(() => { });
  ok(await p.evaluate(() => /index\.html#short$/.test(location.href) && AwsajShort.on() && !document.querySelector('#shBox.open')), 'group.html opens the Group lesson, with no set-up page over it');
  ok(!errs.length, 'no console errors: ' + errs.slice(0, 3).join(' | '));

  // the sweep: labels on about 30 lessons, PK to G5 (option A, 2 groups and 3 groups), never touching anything
  if (!QUICK) {
    const all = fs.readdirSync(path.join(ROOT, 'lessons')).filter(d => /^(pk|k|g[1-5])-/.test(d) && fs.existsSync(path.join(ROOT, 'lessons', d, 'sheet.html'))).sort();
    const pick = [];
    ['pk', 'k', 'g1', 'g2', 'g3', 'g4', 'g5'].forEach(g => { const l = all.filter(d => d.startsWith(g + '-')); for (let i = 0; i < 4 && l.length; i++) pick.push(l[Math.floor((i + 0.5) * l.length / 4)]); });
    pick.push('g5-area-model-division', 'g3-add-and-subtract-1s-10s-100s-and-1000s');
    let n = 0, labels = 0; const bad = [];
    for (const slug of [...new Set(pick)].filter(s => all.includes(s))) {
      const sp = await ctx.newPage(); sp.on('pageerror', e => bad.push(slug + ': ' + e));
      await sp.route(/^https?:\/\/(?!localhost|127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
      try {
        await sp.goto(`${B}/lessons/${slug}/index.html?layout=aplus`); await sp.waitForFunction(() => window.AwsajShort, null, { timeout: 30000 });
        await sp.evaluate(g => { localStorage.setItem('awsajShort', JSON.stringify({ on: true, opt: 'A', groups: g })); }, n % 2 ? 3 : 2);
        await sp.reload(); await sp.waitForFunction(() => window.AwsajShort, null, { timeout: 30000 }); await sp.waitForTimeout(500);
        const [pop] = await Promise.all([ctx.waitForEvent('page'), sp.evaluate(() => AwsajShort.print('stu'))]);
        await pop.waitForFunction(() => window.__shortReady, null, { timeout: 90000 }); await pop.waitForTimeout(200);
        const ov = await pop.evaluate(overlapCheck);
        labels += ov.n;
        if (ov.bad.length || ov.edge || ov.forced || ov.noPic) bad.push(`${slug}: ${ov.bad.length} overlaps, ${ov.edge} near the edge, ${ov.forced} forced, ${ov.noPic} without a picture ${ov.bad.slice(0, 2).join(' | ')}`);
        await pop.close(); n++;
      } catch (e) { bad.push(slug + ': ' + e.message.split('\n')[0]); }
      await sp.close();
    }
    ok(n >= 28 && !bad.length, `the sweep: ${n} lessons PK-G5, ${labels} labels, none touches anything: ` + bad.slice(0, 6).join(' || '));
  }
  await b.close();
  console.log(`short_view_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
