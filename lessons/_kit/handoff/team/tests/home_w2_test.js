// home_w2_test.js: Home wave 2 (UX redesign, 20 Dec; home/home.js + home.css): Your path (three moments), Current groups
// (up to three group areas from My Teaching's groups), both pathway panels, the footer links and the step by step set-up.
// Usage: serve the repo root (python3 -m http.server 8741), then: node home_w2_test.js 8741
require('./teacher_view.js');
const { chromium } = require('playwright');
const PORT = process.argv[2] || '8741', BASE = `http://localhost:${PORT}/`;
let pass = 0, fail = 0;
const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
const MT = { v: 1, name: 'Ms Noor', grades: ['G3'], groups: [
  { id: 't1', name: 'Tigers', path: 'grade', grade: 'G3', pace: 'Standard', since: '2026-12-01' },
  { id: 'f1', name: 'Falcons', path: 'iv', strand: 'counting-place-value', start: 'G1', follow: 'G3', since: '2026-12-01' },
  { id: 'l1', name: 'Lions', path: 'grade', grade: 'G3', pace: 'Priority', since: '2026-12-01' }] };

async function open(b, ls, today) {
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  await ctx.addInitScript(([ls, today]) => { if (today) window.AWSAJ_TODAY = today; if (!sessionStorage.getItem('w2i')) { localStorage.clear(); for (const k in ls) localStorage.setItem(k, JSON.stringify(ls[k])); sessionStorage.setItem('w2i', '1'); } }, [ls || {}, today || '']);
  const p = await ctx.newPage(); p.errs = [];
  p.on('pageerror', e => p.errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/favicon|Failed to load resource/.test(m.text())) p.errs.push(m.text()); });
  await p.goto(BASE + 'index.html'); await p.waitForSelector('#maClass', { timeout: 15000 }); await p.waitForTimeout(1500);
  return { ctx, p };
}
const noErr = (p, L) => { ok(!p.errs.length, `${L}: console errors ${p.errs.join(' | ').slice(0, 300)}`); p.errs.length = 0; };

(async () => {
  const b = await chromium.launch(), t0 = Date.now();
  // 1. a new teacher: the big Your path strip in place of Welcome; both panels; the footer keeps the old tiles' links
  let { ctx, p } = await open(b);
  ok(await p.evaluate(() => /Set up my groups/.test((document.querySelector('#hm2Row[data-hm2-start]') || {}).innerText || '') && !document.querySelector('[data-hm2-path]')), 'new teacher: the glowing row says "Set up my groups"');
  ok(await p.evaluate(() => !/Welcome/.test(document.querySelector('#maClass').innerText)), 'new teacher: no Welcome block');
  ok(await p.evaluate(() => [...document.querySelectorAll('[data-hm2-panel] .hm2-ph>b')].map(x => x.textContent).join('|') === 'Grade level pathway|Intervention pathway'), 'both pathway panels');
  ok(await p.evaluate(() => document.querySelectorAll('#maTiles [data-tile]').length === 7 && document.querySelectorAll('#maStrands [data-strand]').length === 8), '7 grade cards and 8 strand cards');
  ok(await p.evaluate(() => { const ps = [...document.querySelectorAll('[data-hm2-panel]')].map(e => getComputedStyle(e).backgroundColor); return ps.length === 2 && ps[0] === ps[1] && ps[0] === 'rgb(246, 238, 220)'; }), 'both panels the same cream #F6EEDC');
  ok(await p.evaluate(() => !document.querySelector('[data-pathway]') && !/across the whole curriculum/i.test(document.body.innerText)), 'no switch inside Home, no "Across the whole curriculum" tiles');
  ok(await p.evaluate(() => ['howto', 'extra', 'assess', 'track'].every(k => document.querySelector(`[data-hm2-page=${k}]`)) && !!document.querySelector('a[data-hm2-about][href="about.html"]')), 'footer: the four page links and About this site');
  ok(await p.evaluate(() => { const s = [...document.querySelectorAll('#root > * > section, #root section')].find(x => /Pick a grade to/.test(x.innerText || '')); return !s || getComputedStyle(s).display === 'none' || s.offsetParent === null; }), 'the old poster is hidden');
  // the set-up, step by step
  await p.click('[data-act=setup2]'); await p.waitForSelector('[data-hm2-setup="1"]'); await p.fill('[data-hm2-setup] [data-hm2-f=name]', 'Ms Noor'); await p.click('[data-hm2-setup] [data-hm2-grade=G3]'); await p.click('[data-hm2-next]');
  await p.waitForSelector('[data-hm2-setup="2"]');
  ok(await p.evaluate(() => { const s = JSON.parse(localStorage.getItem('awsaj_my_teaching_v1')), c = JSON.parse(localStorage.getItem('awsaj_class')); return s.name === 'Ms Noor' && s.grades.join() === 'G3' && c.grade === 'G3' && c.name === 'Ms Noor'; }), 'step 1 saves the name and grade (My Teaching store and awsaj_class)');
  await p.waitForSelector('[data-hm2-year=G3] .hm2-yb', { timeout: 15000 });
  ok(await p.evaluate(() => document.querySelectorAll('[data-hm2-year=G3] .hm2-yb.now').length === 1 && !!document.querySelector('[data-hm2-exam]') && document.querySelectorAll('[data-hm2-sched]').length === 3), 'step 2: the year strip with "You are here", the domain assessment day, Schedule by');
  ok(await p.evaluate(() => /Highly recommended/i.test(document.querySelector('[data-hm2-sched=grade]').innerText)), 'Schedule by: grade level pathway highly recommended');
  // S04 A (23 Dec): one counter: no "step n of 4" in the header; Your path has the set-up bracket over 1 to 4, 5 and 6 after set-up
  ok(await p.evaluate(() => { const k = document.querySelector('[data-hm2-kicker]').textContent, b = document.querySelector('[data-hm2-setup] .hm2-pathbar');
    return !/step/i.test(k) && /^Set-up/.test(k) && /Step 2 of 6/.test(b.querySelector('.hm2-pbk').textContent) && /Set-up: steps 1 to 4/.test(b.querySelector('[data-hm2-bracket=setup]').textContent) && /After set-up/.test(b.querySelector('[data-hm2-bracket=after]').textContent) && b.querySelectorAll('li.after').length === 2; }), 'S04: one counter (Your path step 2 of 6, the set-up bracket over 1 to 4, 5 and 6 after set-up)');
  await p.click('[data-hm2-next]'); await p.waitForSelector('[data-hm2-setup="3"]');
  ok(await p.evaluate(() => !!document.querySelector('[data-hm2-given]') && !!document.querySelector('[data-hm2-later]') && !/\bskip\b/i.test(document.querySelector('[data-hm2-setup]').innerText) && !!document.querySelector('[data-hm2-strand] .ab3')), 'step 3: "I have given it" / "I will give it later", the three-part button, no skip');
  // S05 A (23 Dec): "How to read the results" in 3 steps, the teacher-judgement note, no second "rule"
  ok(await p.evaluate(() => { const r = document.querySelector('[data-hm2-read]'), t = document.querySelector('[data-hm2-setup]').innerText, j = document.querySelector('[data-hm2-judge="3"]');
    return r && /How to read the results/.test(r.innerText) && r.querySelectorAll('li').length === 3 && /Give it/.test(r.innerText) && /Mark it/.test(r.innerText) && /2 missed grades in a row: you can stop/.test(r.innerText)
      && j && /Stopping after 2 missed grades in a row is a guide\. Use your judgment\. A student can miss one grade and then pass the next, so always try the next grade\. Ask: can they access grade level work\? Think about class dynamics and resources too\./.test(j.textContent) && !/The rule:/.test(t) && !/\bmust\b/i.test(t); }), 'S05: How to read the results (3 steps) and the judgement note');
  await p.click('[data-hm2-later]'); await p.waitForSelector('[data-hm2-setup="4"]');
  ok(await p.evaluate(() => /Stopping after 2 missed grades in a row is a guide\. Use your judgment\./.test((document.querySelector('[data-hm2-guide] [data-hm2-judge="4"]') || {}).textContent || '')), 'S05: the same judgement note in step 4\'s grouping guidance');
  ok(await p.evaluate(() => /Recommended: give the strand assessment first, then make 1 to 3 groups\. Already know your groups\? You can make them now\. You can change the number of groups and their pathways at any time\./.test(document.querySelector('[data-hm2-rec]').innerText.replace(/\u2713\s*/, ''))), 'step 4: open, with the recommended line');
  await p.click('[data-hm2-add]'); await p.fill('[data-hm2-group-row="0"] [data-hm2-f=gname]', 'Tigers');
  await p.click('[data-hm2-add]'); await p.fill('[data-hm2-group-row="1"] [data-hm2-f=gname]', 'Falcons');
  await p.click('[data-hm2-group-row="1"] [data-hm2-seg=iv]'); await p.selectOption('[data-hm2-group-row="1"] [data-hm2-f=strand]', 'counting-place-value'); await p.selectOption('[data-hm2-group-row="1"] [data-hm2-f=start]', 'G1');
  ok(await p.evaluate(() => document.querySelectorAll('[data-hm2-add]').length === 1), 'up to 3 groups: Add stays for a third');
  await p.click('[data-hm2-save]'); await p.waitForTimeout(1500);
  const st = await p.evaluate(() => ({ s: JSON.parse(localStorage.getItem('awsaj_my_teaching_v1')), c: JSON.parse(localStorage.getItem('awsaj_class')) }));
  ok(st.s.groups.length === 2 && st.s.groups[0].name === 'Tigers' && st.s.groups[0].path === 'grade' && st.s.groups[1].path === 'iv' && st.s.groups[1].follow === 'G3', 'the set-up writes the groups into awsaj_my_teaching_v1 ' + JSON.stringify(st.s.groups.map(g => [g.name, g.path, g.grade, g.strand, g.start, g.follow])));
  ok(st.c.grade === 'G3' && st.c.iv.strand === 'counting-place-value' && st.c.iv.rung === 'G1', 'and keeps awsaj_class in sync ' + JSON.stringify([st.c.grade, st.c.iv]));
  ok(await p.evaluate(() => document.querySelectorAll('[data-hm2-rc]').length === 2 && /Your groups/.test(document.querySelector('#hm2Row').innerText) && !document.querySelector('#maToday')), 'Home: the groups row shows both groups');
  noErr(p, 'new teacher'); await ctx.close();

  // 2. while teaching: three group areas, the slim path line, a click opens My Teaching at that group
  ({ ctx, p } = await open(b, { awsaj_my_teaching_v1: MT }));
  await p.click('[data-act=opengroups]'); await p.waitForSelector('[data-hm2-group]', { timeout: 15000 });
  const A = await p.evaluate(() => [...document.querySelectorAll('[data-hm2-group]')].map(e => ({ id: e.dataset.hm2Group, dots: e.querySelectorAll('.hm2-dots i').length, now: e.querySelectorAll('.hm2-dots i.now').length, step: (e.querySelector('.hm2-asn') || {}).textContent, next: /Next:/.test(e.innerText), lesson: !!e.querySelector('[data-hm2-lesson]'), pdf: !!e.querySelector('[data-sheet-lesson]'), slides: !!e.querySelector('[data-open-lesson]'), up: !!e.querySelector('[data-hm2-up]'), w: e.getBoundingClientRect().width, top: e.getBoundingClientRect().top })));
  ok(await p.locator('[data-hm2-group=f1] .ns:not([hidden]) [data-ns-title]').count() === 1, 'the Intervention group shows its one next step (audit #42)');
  ok(A.length === 3 && A.filter(a => a.id !== 'f1').every(a => a.dots === 6 && a.now === 1 && a.step && a.next && a.up), 'three group areas, each grade level one with Your path (6 dots, the step in bold, Next:) and the upcoming assessment ' + JSON.stringify(A.map(a => [a.id, a.step])));
  ok(A.every(a => Math.abs(a.top - A[0].top) < 2), 'the three areas side by side');
  ok(A.filter(a => a.lesson).every(a => a.pdf && a.slides), "today's lesson with PDF and Slides");
  ok(await p.evaluate(() => document.querySelector('[data-hm2-path]').dataset.hm2Path === 'slim'), 'while teaching: the slim path line');
  await p.click('[data-act=showsteps]');
  await p.click('[data-hm2-step="4"]'); await p.waitForSelector('[data-hm2-help="4"]');
  ok(await p.evaluate(() => { const t = document.querySelector('[data-hm2-help="4"]').innerText; return /more than 2 years behind AND cannot access/.test(t) && /1 to 3 groups/.test(t) && !/\bmust\b/i.test(t); }), 'a step opens its guidance (step 4: grouping guidance, no "must")');
  await p.keyboard.press('Escape');
  ok(await p.evaluate(() => document.querySelector('[data-hm2-path]').dataset.hm2Path === 'open'), 'Show steps opens the strip');
  await p.click('[data-hm2-open=f1]'); await p.waitForSelector('[data-mt-group=f1]', { timeout: 15000 }); await p.waitForTimeout(1200);
  ok(await p.evaluate(() => { const r = document.querySelector('[data-mt-group=f1]').getBoundingClientRect(); return r.top >= -5 && r.top < 300 && !!document.querySelector('[data-mt-group=f1][data-mt-open-band]'); }), '"Open the Falcons week" opens My Teaching scrolled to Falcons, open');
  noErr(p, 'teaching'); await ctx.close();

  // 3. a unit ends (the calendar passes the domain's last day): the strip opens again with "Check my groups"
  ({ ctx, p } = await open(b, { awsaj_my_teaching_v1: MT }, '2027-01-08'));
  ok(await p.evaluate(() => /Unit finished: check my groups/.test(document.querySelector('#hm2Row').innerText)), 'a unit ends: the row says so');
  await p.click('[data-act=opengroups]'); await p.waitForSelector('[data-hm2-path]', { timeout: 15000 }); await p.waitForTimeout(800);
  ok(await p.evaluate(() => document.querySelector('[data-hm2-path]').dataset.hm2Path === 'ended' && /Check my groups/.test(document.querySelector('[data-hm2-path]').innerText)), 'a unit ends: the strip opens with step 1 "Check my groups"');
  noErr(p, 'unit ends'); await ctx.close();

  // 4. existing saved data: an old awsaj_class only still loads with the slim path line; re-audit 20 Dec (R08 B): the class shows as
  // "Your class (no groups yet)" under Current groups (the old Today card is gone from Home)
  ({ ctx, p } = await open(b, { awsaj_class: { grade: 'G3', pace: 'Standard', name: 'Ms Old' } }));
  await p.click('[data-act=opengroups]'); await p.waitForSelector('[data-hm2-class]', { timeout: 15000 });
  ok(await p.evaluate(() => document.querySelector('#maClass').dataset.class === 'G3' && document.querySelector('[data-hm2-path]').dataset.hm2Path === 'slim' && document.querySelector('[data-hm2-class]').dataset.hm2Class === 'G3'), 'old awsaj_class only: the class card shows (Grade 3), with the slim path line');
  noErr(p, 'old data'); await ctx.close();
  await b.close();
  console.log(`home_w2_test: ${pass} passed, ${fail} failed (${Math.round((Date.now() - t0) / 1000)} s)`);
  process.exit(fail ? 1 : 0);
})();
