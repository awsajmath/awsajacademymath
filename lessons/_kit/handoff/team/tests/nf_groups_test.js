// Number Fluency by group and by grade (Tim 20 Dec; mockup ux-audit/reaudit-20dec/mockups/R10b-fluency-by-group.png, option A).
// number-fluency.html with two saved groups (Tigers: Grade 3 grade level; Falcons: Intervention from K):
//   - a chip for each group plus Whole class at the top of the black block; a chip sets Grade and Level
//   - a grade-level group starts at the calendar's level (week w of n school weeks: Level ceil(w x 18 / n)), an Intervention
//     group at Level 1 of its rung grade; "Suggested for Tigers, week N"; the ladder marks "Tigers are about here"
//   - the last level used is kept per group id (grade and level only, no names); a group whose grade changed shows
//     "Last used ... · Suggested now ..." and keeps the teacher's pick
//   - Print for a K group hides the timed and crowded pages ("Not for PK4/K"), shows them for Grade 3; NOD Level 5 is within 1,000
//   node lessons/_kit/handoff/team/tests/nf_groups_test.js PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv[2] || 8977), B = `http://localhost:${PORT}`;
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const MT = grade => JSON.stringify({ v: 1, name: 'Test', grades: ['G3'], groups: [{ id: 'gT', name: 'Tigers', path: 'grade', grade, pace: 'Standard' }, { id: 'gF', name: 'Falcons', path: 'iv', strand: 'nbt', start: 'K', follow: 'G3' }] });

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(`${B}/number-fluency.html`);
  await p.evaluate(mt => { localStorage.clear(); localStorage.setItem('awsaj_my_teaching_v1', mt); }, MT('G3'));
  await p.reload(); await p.waitForSelector('.gch', { timeout: 20000 });
  const val = () => p.evaluate(() => [document.querySelector('.gp.on').dataset.g, +document.querySelector('#lvSel').value]);
  const chips = await p.$$eval('.gch', a => a.map(x => x.innerText));
  ok(chips.length === 3 && /Tigers/.test(chips[0]) && /Falcons/.test(chips[1]) && /Whole class/.test(chips[2]), 'three chips: ' + chips.join(' | '));
  const wk = await p.evaluate(() => { const W = window.AwsajWhen, C = window.AWSAJ_CAL.weekDates, n = Object.keys(C).filter(k => C[k].start && !C[k].extra).length; const w = Math.min(n, W.wn(W.weekOf(W.today()))); return { w, n, l: Math.max(1, Math.min(18, Math.ceil(w * 18 / n))) }; });
  // re-audit 23 Dec (S10 A): no group used before: the first group (Tigers) starts picked, the picker on its level
  let first = await p.evaluate(() => [[...document.querySelectorAll('.gch.on')].map(x => x.dataset.grp).join(','), +document.querySelector('#lvSel').value, JSON.parse(localStorage.getItem('awsajNF:group') || 'null')]);
  ok(first[0] === 'gT' && first[1] === wk.l && first[2] === 'gT', `first visit: Tigers picked at Level ${wk.l}; got ${first}`);
  ok(/Suggested for Tigers, week /.test(await p.innerText('#app')), 'first visit: the Suggested for Tigers tag shows');
  await p.click('[data-grp=gT]'); await p.waitForTimeout(600);
  let v = await val();
  ok(v[0] === 'G3' && v[1] === wk.l, `Tigers: Grade 3 Level ${wk.l} (week ${wk.w} of ${wk.n}); got ${v}`);
  let body = await p.innerText('#app');
  ok(body.includes('Suggested for Tigers, week ' + wk.w), 'suggested tag for Tigers');
  ok(/Tigers are about here/.test(body), 'the ladder marks Tigers');
  ok(/Falcons use the Kindergarten ladder/.test(body), 'Falcons are pointed to the K ladder');
  await p.selectOption('#lvSel', '5'); await p.waitForTimeout(300);
  await p.click('[data-grp=gF]'); await p.waitForTimeout(600);
  v = await val(); ok(v[0] === 'K' && v[1] === 1, 'Falcons (Intervention, K rung): K Level 1; got ' + v);
  await p.click('[data-grp=gT]'); await p.waitForTimeout(600);
  v = await val(); ok(v[0] === 'G3' && v[1] === 5, 'Tigers come back at their last level 5; got ' + v);
  const store = await p.evaluate(() => localStorage.getItem('awsajNF:groups'));
  ok(/"gT":\{"g":"G3","l":5\}/.test(store) && !/Tigers|Falcons/.test(store), 'kept per group id, no names: ' + store);
  // the group moves on to Grade 4: keep the pick, show both
  await p.evaluate(mt => localStorage.setItem('awsaj_my_teaching_v1', mt), MT('G4'));
  await p.reload(); await p.waitForSelector('.gch'); await p.click('[data-grp=gF]'); await p.waitForTimeout(400); await p.click('[data-grp=gT]'); await p.waitForTimeout(600);
  v = await val(); body = await p.innerText('#app');
  ok(v[0] === 'G3' && v[1] === 5 && /Last used: Grade 3 Level 5 · Suggested now: Grade 4 Level \d+/.test(body), 'grade changed: keeps Grade 3 Level 5 and says what is suggested; got ' + v);
  await p.click('.gnote button'); await p.waitForTimeout(600);
  v = await val(); ok(v[0] === 'G4' && v[1] === wk.l, 'Use the suggestion: Grade 4 Level ' + wk.l + '; got ' + v);
  // print: K hides the timed and crowded pages
  const S = (fn, a) => p.evaluate(([f, a]) => new Function('r', 'a', f)(document.querySelector('#nfRoot').shadowRoot, a), [fn, a]);
  await p.click('[data-grp=gF]'); await p.waitForTimeout(500);
  await p.click('.door [data-do=sheets]'); await p.waitForTimeout(2500);
  let ids = await S('return [...r.querySelectorAll(".onth[data-v]")].map(x => x.dataset.v)');
  ok(ids.length > 1 && !['sprint', 'stacked', 'runs', 'ladder20', 'fourwork', 'chains'].some(x => ids.includes(x)) && ids.includes('across') && ids.includes('pics'), 'K pages: ' + ids.join(','));
  let t = await S('return r.querySelector(".nf").innerText');
  ok(/Why not the others\?/.test(t) && !(await S('return !!r.querySelector(".onth:disabled, .onth.off")')), 'K: no page is gray, and one tap says why the others are not here');
  await S('r.querySelector("[data-act=why]").click()'); t = await S('return r.querySelector(".onwhy").innerText'); ok(/Stacked/.test(t) && !/undefined|null/.test(t), 'K: the reasons ' + t.slice(0, 120)); await S('r.querySelector("[data-act=whyx]").click()');
  await S('r.querySelector("[data-act=more]").click()');
  ok(!(await S('return !!r.querySelector("[data-set=ptimer]")')), 'K print has no timer');
  await S('const c = r.querySelector("[data-act=close]") || r.querySelector(".x"); if (c) c.click();');
  await p.keyboard.press('Escape'); await p.waitForTimeout(400);
  await p.evaluate(() => window.AwsajNF.home('G3', 5)); await p.evaluate(() => window.AwsajNF.open('pick')); await p.waitForTimeout(1500);
  ids = await S('return [...r.querySelectorAll(".onth[data-v]")].map(x => x.dataset.v)');
  ok(['stacked', 'chains', 'eight'].every(x => ids.includes(x)), 'Grade 3 pages include stacked, chains, room to work: ' + ids.join(','));
  await S('r.querySelector("[data-act=more]").click()'); ok(await S('return !!r.querySelector("[data-set=ptimer]")'), 'Grade 3 has a timer in More choices'); await S('r.querySelector("[data-act=poptsx]").click()');
  // NOD Level 5 within 1,000, pills
  const nod = await p.evaluate(() => new Promise(res => { const go = () => { const D = window.AwsajNFDay.make(5, { code: 1234, key: true }); res([D.number, /NOD Level 5/.test(D.html)]); };
    if (window.AwsajNFDay) return go(); const s = document.createElement('script'); s.src = 'lessons/player/nfday.js'; s.onload = go; document.body.appendChild(s); }));
  ok(nod[0] >= 100 && nod[0] <= 899 && nod[1], 'NOD Level 5: ' + nod[0] + ', pill NOD Level 5');
  const pill = await p.evaluate(() => { const NP = window.AwsajNFPrint; const D = NP.doc('across', [{ name: 'Level 5', level: 5, grade: 'G3', facts: [{ t: '6 × 7', a: '42' }, { t: '4400 ÷ 100', a: '44' }] }], { code: 5 }); return [/Grade 3 · Level 5/.test(D.html), /4,400 ÷ 100/.test(D.html), D.n]; });
  ok(pill[0] && pill[1] && pill[2] <= 4, 'ladder pill "Grade 3 · Level 5", thousands comma, each fact at most twice: ' + pill);
  ok(!errs.length, 'no page errors: ' + errs.slice(0, 3).join(' | '));
  await b.close();
  console.log(`nf_groups: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
