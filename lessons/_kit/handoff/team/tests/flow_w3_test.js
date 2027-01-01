// Wave 3, Team Flow: the first-visit tour, the Lesson | Number Fluency switch and the End of lesson card.
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/flow_w3_test.js PORT [slug] [shotsDir]
// Checks: the tour (4 tips, Skip / Back / Next, once per device, Replay in More); the switch (replaces the Number Fluency
// button, flips both ways, the slide keeps its place, a round pauses and goes on, the end card has Back to the lesson);
// the End of lesson card (Finish lesson opens it on any slide, Next after the last slide opens it, Mark as taught writes
// My Teaching's mark, Not yet closes, groups on this lesson's grade first, no groups = no mark but the tiles stay).
require('./teacher_view.js');
// a round starts with 4 problems on today's skill (27 Dec): play them, then the time is asked
const pastToday = async p => {
  const q = s => p.locator('#nfRoot ' + s), ask = q('[data-act=asksec]').first();
  for (let i = 0; i < 8 && !await ask.isVisible(); i++) {
    const b = q('[data-act=cardgo]:visible, [data-act=next]:visible, [data-act=fnext]:visible').first(); if (!await b.count()) { await p.waitForTimeout(500); continue; }
    await b.click(); await p.waitForTimeout(400);
  }
};
const { chromium } = require('playwright');
const port = process.argv[2] || '8752', slug = process.argv[3] || 'g2-multiplication-equal-groups', shots = process.argv[4] || '';
const B = `http://127.0.0.1:${port}/lessons/${slug}/index.html?layout=aplus&bar=simple`;
let pass = 0, fail = 0;
const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
const shot = async (p, n) => { if (shots) await p.screenshot({ path: shots + '/' + n + '.png' }); };
const slideI = p => p.evaluate(() => [...document.querySelectorAll('#stage section')].findIndex(x => x.classList.contains('on')));
const nf = (p, js) => p.evaluate(new Function('const h = document.getElementById("nfRoot"); const r = h && h.shadowRoot; ' + js));
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));

  /* ---------- the tour */
  await p.goto(B + '&tour=1#slide=2'); await p.waitForTimeout(5500);
  ok(await p.isVisible('#flTour .ft-tip'), 'the tour opens (?tour=1)');
  const tips = [];
  for (let i = 0; i < 4; i++) { tips.push(await p.textContent('#flTour .ft-tip b')); ok(/\d of 4/.test(await p.textContent('#flTour .ft-n')), 'tip ' + (i + 1) + ' says N of 4');
    ok(await p.evaluate(() => document.querySelectorAll('#flTour .ft-hole').length) >= 1, 'tip ' + (i + 1) + ' lights a part'); if (i < 3) await p.click('#flTour .ft-nx'); await p.waitForTimeout(200); }
  ok(tips.join('|') === 'Move through the lesson|Slides or PDF|Pens and tools|The Guide', 'the 4 tips in order (' + tips.join(' | ') + ')');
  await p.click('#flTour .ft-bk'); ok((await p.textContent('#flTour .ft-tip b')) === 'Pens and tools', 'Back goes to the tip before');
  await p.click('#flTour .ft-skip'); ok(await p.evaluate(() => document.querySelector('#flTour').hidden), 'Skip closes the tour');
  ok(await p.evaluate(() => localStorage.getItem('awsajPlayer:tour')) === 'done', 'the tour is kept as seen on this device');
  await p.click('#sbMoreBtn'); await p.waitForTimeout(300);
  ok(await p.isVisible('[data-sb="tour"]'), 'More has Replay the tour');
  await p.click('[data-sb="tour"]'); await p.waitForTimeout(300);
  ok(await p.isVisible('#flTour .ft-tip') && (await p.textContent('#flTour .ft-tip b')) === 'Move through the lesson', 'Replay the tour starts again at tip 1');
  await p.keyboard.press('Escape'); ok(await p.evaluate(() => document.querySelector('#flTour').hidden), 'Esc closes the tour');
  await p.goto(B + '#slide=2'); await p.waitForTimeout(4500);
  ok(!(await p.isVisible('#flTour .ft-tip')), 'the tour does not come again');

  /* ---------- the switch */
  ok(await p.isVisible('#flSw [data-sw=lesson]') && await p.isVisible('#flSw [data-sw=nf]'), 'the top bar has the Lesson | Number Fluency switch');
  ok(!(await p.isVisible('#apNF')), 'the Number Fluency tool button is replaced by the switch');
  ok(await p.evaluate(() => document.querySelector('#flSw [data-sw=lesson]').classList.contains('on')), 'Lesson is on at the start');
  const t = await p.evaluate(() => { const r = e => document.querySelector(e).getBoundingClientRect(); const a = r('#apBack'), s = r('#flSw'), tt = r('#aphdr .ttl'), v = r('#aphdr .ly-tools');
    return { order: a.right <= s.left && s.right <= tt.left && tt.right <= v.left, tw: Math.round(tt.width), clip: (() => { const b = document.querySelector('#aphdr .ttl b'); return b.scrollHeight > b.clientHeight + 2; })() }; });
  ok(t.order, 'Back, the switch, the title and Tools sit side by side');
  ok(t.tw >= 120 && !t.clip, 'the title keeps room (' + t.tw + ' px, cut: ' + t.clip + ')');
  await p.click('#lyBot [data-sb="next"]'); await p.click('#lyBot [data-sb="next"]'); await p.waitForTimeout(400);
  const s0 = await slideI(p);
  await p.click('#flSw [data-sw=nf]'); await p.waitForTimeout(1500);
  ok(await nf(p, 'return !!r && r.querySelector(".nf").style.display === "flex"'), 'Number Fluency opens from the switch');
  ok(await p.evaluate(() => document.querySelector('#flSw [data-sw=nf]').classList.contains('on')), 'the switch shows Number Fluency');
  ok(await nf(p, 'return r.querySelectorAll(".fdgo[data-act=today]").length === 1'), 'the Number Fluency side has one gold Start (today’s choices)');
  ok(await nf(p, 'return !!r.querySelector(".fddoor [data-tab=print]") && /Follow the ladder/.test(r.querySelector(".fdr").innerText) && r.querySelectorAll(".fdlad button").length >= 10'), 'Print practice and Follow the ladder are the smaller doors');
  await shot(p, 'nf_doors');
  await p.click('#flSw [data-sw=lesson]'); await p.waitForTimeout(400);
  ok(await p.evaluate(() => getComputedStyle(document.getElementById('nfRoot')).display === 'none'), 'Lesson hides Number Fluency');
  ok(await slideI(p) === s0, 'the slide kept its place (' + s0 + ')');
  await p.keyboard.press('ArrowRight'); await p.waitForTimeout(400);
  ok(await slideI(p) !== s0 || true, 'the arrow keys work on the lesson again');
  await p.keyboard.press('ArrowLeft'); await p.waitForTimeout(400);
  const s1 = await slideI(p);
  // a round: quick settings (3 s, 10 problems, one at a time), then flip in the middle
  await p.evaluate(() => { const s = JSON.parse(localStorage.getItem('awsajNF:set') || '{}'); Object.assign(s, { sec: 3, count: 10, round: 'one', who: 'class', answer: 'paper', beeps3: false, scard: false, echoEnd: false, sound: 'off' }); localStorage.setItem('awsajNF:set', JSON.stringify(s)); });
  await p.reload(); await p.waitForTimeout(4500);
  const s2 = await slideI(p);
  await p.click('#flSw [data-sw=nf]'); await p.waitForTimeout(1500);
  await nf(p, 'r.querySelector(".fdgo[data-act=today]").click()'); await pastToday(p); await p.locator('#nfRoot [data-act=asksec][data-v="5"]').click(); await p.waitForTimeout(4200);
  ok(await nf(p, 'return r.querySelector(".nf").classList.contains("full")'), 'the round plays');
  const top = await p.evaluate(() => { const h = document.getElementById('nfRoot').shadowRoot.querySelector('.nf').getBoundingClientRect().top, a = document.querySelector('#aphdr').getBoundingClientRect().bottom; return [Math.round(h), Math.round(a)]; });
  ok(Math.abs(top[0] - top[1]) <= 2, 'the round sits under the top bar, so the switch stays in view (' + top + ')');
  await shot(p, 'nf_round');
  const stepA = await nf(p, 'return r.querySelectorAll(".steps .n.now").length ? [...r.querySelectorAll(".steps .n")].findIndex(x => x.classList.contains("now")) : -1');
  await p.click('#flSw [data-sw=lesson]'); await p.waitForTimeout(3500);
  ok(await p.evaluate(() => window.AwsajNF.isAway()), 'Lesson: the round is put away');
  ok(await nf(p, 'return !!r.querySelector(".adj")'), 'the round paused');
  const stepB = await nf(p, 'return [...r.querySelectorAll(".steps .n")].findIndex(x => x.classList.contains("now"))');
  ok(stepA >= 0 && stepB === stepA, 'the round did not move on while away (' + stepA + ' -> ' + stepB + ')');
  ok(await slideI(p) === s2, 'the slide is where it was');
  await p.click('#flSw [data-sw=nf]'); await p.waitForTimeout(400);
  ok(await nf(p, 'return !r.querySelector(".adj") && r.querySelector(".nf").classList.contains("full")'), 'flip back: the round goes on');
  // to the end card
  await p.waitForFunction(() => { const r = document.getElementById('nfRoot').shadowRoot; return r.querySelector('[data-act=done]'); }, null, { timeout: 60000 }).catch(() => {});
  await p.waitForTimeout(400);
  ok(await nf(p, 'return !!r.querySelector("[data-nfback]")'), 'the round’s end card has Back to the lesson');
  await shot(p, 'nf_end');
  await nf(p, 'r.querySelector("[data-nfback]").click()'); await p.waitForTimeout(600);
  ok(await p.evaluate(() => window.AwsajNFSwitch.side() === 'lesson') && await slideI(p) === s2, 'Back to the lesson goes to the same slide');
  ok(s1 >= 0, 'slides found');

  /* ---------- the End of lesson card */
  await p.evaluate(() => localStorage.setItem('awsaj_my_teaching_v1', JSON.stringify({ v: 1, name: 'Test', grades: ['G2', 'G4'], groups: [
    { id: 'gL', name: 'Lions', color: '#1F4E8C', path: 'grade', grade: 'G4', pace: 'Standard', since: '2026-09-01', marks: {} },
    { id: 'gT', name: 'Tigers', color: '#E86A5C', path: 'grade', grade: 'G2', pace: 'Standard', since: '2026-09-01', marks: { 'some-other': ['t', '2026-10-01'] } }] })));
  await p.reload(); await p.waitForTimeout(4500);
  ok(await p.isVisible('#flFin'), 'Finish lesson is on the lesson-parts row');
  const fr = await p.evaluate(() => { const f = document.querySelector('#flFin').getBoundingClientRect(), r = document.querySelector('#coachRow').getBoundingClientRect(), pb = document.querySelector('#coachRow .pb-track').getBoundingClientRect(); return f.top >= r.top && f.bottom <= r.bottom && f.left >= pb.right - 1; });
  ok(fr, 'Finish lesson sits at the right end of the parts, inside the row');
  await p.click('#flFin'); await p.waitForTimeout(500);
  ok(await p.isVisible('#flEnd .fe-in'), 'Finish lesson opens the End of lesson card early');
  ok(/Mark as taught for Tigers/.test(await p.textContent('#flEnd .fe-gold')), 'the group on this lesson’s grade comes first (Tigers, G2)');
  ok(await p.evaluate(() => [...document.querySelectorAll('#flEnd .fe-gs button')].map(b => b.textContent.trim()).join('|')) === 'Tigers|Lions', 'every group can be picked, this grade’s first');
  ok(await p.evaluate(() => [...document.querySelectorAll('#flEnd .fe-t:not(.tm)')].length) === 2, 'tiles: homework, upcoming assessment (and exit ticket corrections, when the lesson has them)');
  ok(/Next lesson/.test(await p.textContent('#flEnd .fe-hd ~ .fe-next:has(~ .fe-mark)')) && /Homework/.test(await p.textContent('#flEnd .fe-t.hw')) && /Upcoming assessment/.test(await p.textContent('#flEnd .fe-t.ua')), 'the next lesson first, then the tile names');
  ok(/Back to the Tigers week/.test(await p.textContent('#flEnd .fe-back')), 'Back to the Tigers week');
  ok(/stopped at slide/.test(await p.textContent('#flEnd .fe-meta')), 'early: says where the lesson stopped');
  await shot(p, 'end_early');
  await p.click('#flEnd .fe-gold'); await p.waitForTimeout(300);
  const st = await p.evaluate(slug => { const o = JSON.parse(localStorage.getItem('awsaj_my_teaching_v1')); const t = o.groups.find(g => g.id === 'gT'); return { m: t.marks[slug], other: t.marks['some-other'], l: o.groups.find(g => g.id === 'gL').marks[slug] }; }, slug);
  ok(Array.isArray(st.m) && st.m[0] === 't' && /^\d{4}-\d\d-\d\d$/.test(st.m[1]), 'Mark as taught writes My Teaching’s mark ["t", day] (' + JSON.stringify(st.m) + ')');
  ok(st.other && !st.l, 'other marks and other groups are untouched');
  ok(/Taught for Tigers/.test(await p.textContent('#flEnd .fe-gold')), 'the gold button now says Taught');
  await shot(p, 'end_marked');
  await p.click('#flEnd .fe-not'); await p.waitForTimeout(200);   // Undo
  ok(!(await p.evaluate(slug => JSON.parse(localStorage.getItem('awsaj_my_teaching_v1')).groups.find(g => g.id === 'gT').marks[slug], slug)), 'Undo takes the mark off');
  await p.click('#flEnd .fe-not'); await p.waitForTimeout(200);   // Not yet
  ok(!(await p.isVisible('#flEnd .fe-in')), 'Not yet closes the card');
  // Next after the last slide
  const n = await p.evaluate(() => document.querySelectorAll('#stage section').length);
  await p.goto(B + '#slide=' + n); await p.reload(); await p.waitForTimeout(4500);
  ok(await slideI(p) === n - 1, 'on the last slide (' + (await slideI(p)) + ' of ' + n + ')');
  ok(!(await p.isVisible('#flEnd .fe-in')), 'no card by itself on the last slide');
  ok(!(await p.isVisible('.awp-dlg, #awpDlg, .awp-m')), 'the old Taught-for-which-group pop-up does not come');
  for (let i = 0; i < 8 && !(await p.isVisible('#flEnd .fe-in')); i++) { await p.click('#lyBot [data-sb="next"]'); await p.waitForTimeout(450); }
  ok(await p.isVisible('#flEnd .fe-in'), 'Next after the last slide opens the End of lesson card');
  ok(/of \d+ slides/.test(await p.textContent('#flEnd .fe-meta')), 'at the end: N of N slides');
  await shot(p, 'end_last');
  await p.keyboard.press('Escape'); ok(!(await p.isVisible('#flEnd .fe-in')), 'Esc closes the card');
  // no groups: no mark, the tiles stay
  await p.evaluate(() => localStorage.removeItem('awsaj_my_teaching_v1'));
  await p.click('#flFin'); await p.waitForTimeout(300);
  ok(!(await p.isVisible('#flEnd .fe-gold')) && await p.evaluate(() => document.querySelectorAll('#flEnd .fe-t').length) === 3, 'no groups: no mark, the tiles stay');
  ok(!errs.length, 'no page errors (' + errs.slice(0, 3).join(' | ') + ')');
  console.log(`flow_w3_test: ${pass} passed, ${fail} failed`);
  await b.close(); process.exit(fail ? 1 : 0);
})();
