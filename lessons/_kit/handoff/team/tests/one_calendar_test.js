// One calendar (re-audit 20 Dec, R01 + R02 + R03, home/when.js): the same week, lesson numbers and countdown on Home, My Teaching,
// the grade page, the strand page, the lesson player and the End of lesson card for one lesson; at most one assessment a day for a
// Grade 3 group in January; REQUIRED / SUGGESTED tags and the one rule line on every page.
// State: two groups saved in the browser (Tigers: Grade 3 Standard; Falcons: Intervention, Multiplication and Division from Grade 2,
// following the Grade 3 calendar). The day is pretended to be Sun 3 Jan 2027, the day before school starts (window.AWSAJ_TODAY).
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/one_calendar_test.js PORT
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8841), BASE = `http://127.0.0.1:${PORT}/`;
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const DAY = '2027-01-03';
const G = (id, o) => Object.assign({ id, color: '#E86A5C', since: '2026-12-20', dom: '', marks: {}, given: {}, moved: {}, keep: {}, stop: {}, ok: {}, strand: '', start: '', follow: '' }, o);
const STORE = { v: 1, name: 'Test', grades: ['G3'], groups: [G('gT', { name: 'Tigers', path: 'grade', grade: 'G3', pace: 'Standard' }),
  G('gF', { name: 'Falcons', color: '#1F4E8C', path: 'iv', grade: 'G3', pace: 'Standard', strand: 'multiplication-division-operations', start: 'G2', follow: 'G3' })] };
const CLASS = { name: 'Test', grades: ['G3'], grade: 'G3', pace: 'Standard', iv: { strand: 'multiplication-division-operations', rung: 'G2', pace: 'Standard', start: 'W15' }, assess: { strand: true, unit: true, intervention: true, quiz: true, ccss: true }, groups: [], taught: { grade: null, iv: null }, teach: 'grade', ivg: {} };
const LESSON = 'g3-find-the-rule-in-an-input-output-table';
const LINE = 'Week 15 · lesson 38 of 40 · Operations and Algebra, lesson 2 of 4';

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  await ctx.addInitScript(([day, st, cl]) => { window.AWSAJ_TODAY = day; try { if (!sessionStorage.getItem('ocInit')) { localStorage.clear(); sessionStorage.setItem('ocInit', '1'); sessionStorage.setItem('awsajSeen', '1');
    localStorage.setItem('awsaj_my_teaching_v1', JSON.stringify(st)); localStorage.setItem('awsaj_class', JSON.stringify(cl)); localStorage.setItem('awsaj_setup_v2', JSON.stringify({ s1: 1, s2: 1, sched: 'grade', a: 'later', s4: 1, chk: { 'gT|d:1|d:1': 1, 'gF|d:1|d:1': 1 } }));
    localStorage.setItem('awsajAssess:pace', 'Standard'); } } catch (e) { } }, [DAY, STORE, CLASS]);
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  const p = await ctx.newPage(), errs = [];
  p.on('pageerror', e => errs.push(String(e)));

  // ---- the helper itself
  await p.goto(BASE + 'index.html'); await p.waitForSelector('#maTop', { timeout: 30000 });
  await p.waitForFunction(() => window.AwsajWhen && window.AwsajTeaching && window.AwsajProgressPage, null, { timeout: 30000 });
  const H = await p.evaluate(async () => {
    const W = AwsajWhen, D = await AwsajProgressPage.loadAll(), T = AwsajTeaching, g = T.store.get().groups[0], v = T.view(g, D), A = T.assess(v, D);
    const jan = A.all.filter(x => x.date >= '2027-01-01' && x.date <= '2027-01-31' && !x.wkSkip && x.state !== 'x');
    const per = {}; jan.forEach(x => { per[x.date] = (per[x.date] || 0) + 1; });
    return { d1: W.daysBefore('2026-12-20', '2027-01-07'), d2: W.daysBefore('2027-01-04', '2027-01-07'), per, jan: jan.map(x => x.date + ' ' + x.kind + (x.req ? ' REQ' : ' sug')),
      quizSkip: A.all.filter(x => x.kind === 'quiz' && x.wkSkip).length, req: A.all.filter(x => x.req).map(x => x.kind), sug: A.all.filter(x => !x.req).map(x => x.kind),
      up: A.up && [A.up.kind, A.up.date], rule: W.RULE, oa: (A.all.find(x => x.key === 'strand:operations-algebra:d:1') || {}).date };
  });
  ok(H.d1 === 3 && H.d2 === 3, 'school days before Thu 7 Jan from Sun 20 Dec and Mon 4 Jan are 3 and 3: ' + H.d1 + ', ' + H.d2);
  ok(Object.values(H.per).every(n => n <= 1), 'Tigers: at most one assessment a day in January: ' + JSON.stringify(H.per));
  // 21 Dec: every assessment on its own step in the pacing (Tim, 17 Dec: tests take their own day). G3 Standard W15 (Mon 4 to
  // Thu 7): 3 lessons, then the unit post-assessment on Thu 7; W16: OA domain exam Sun 10, Base Ten domain exam Mon 11 (after
  // the OA block, Tim 15 Dec), Fractions strand assessment Tue 12
  ok(H.jan.some(x => /2027-01-07 domain REQ/.test(x)) && H.jan.some(x => /2027-01-10 domain REQ/.test(x)) && !H.jan.some(x => / unit /.test(x)), 'S01 B (23 Dec): OA domain assessment Thu 7, the last day of its domain, in place of the unit assessment; Base Ten Sun 10 (required): ' + H.jan.join(', '));
  ok(H.jan.some(x => /2027-01-12 strand REQ/.test(x)) && H.jan.filter(x => / strand2 sug/.test(x)).length === 4, 'next strand assessment Tue 12 (required), strand again (OA and Base Ten strands) on the next free days: ' + H.jan.join(', '));
  ok(H.rule === 'Required: the strand assessment before a strand is first taught (often day 1 of a domain), and the domain assessment at the end of each domain. Intervention groups also take the strand retest (Form B) at the end of the domain. The rest are suggested.', 'the rule line (20 Dec): ' + H.rule);
  ok(H.oa === '2026-12-15', 'the Operations and Algebra strand assessment is on its own day in W14, Tue 15 Dec, before its first lesson, not the domain\'s day 1: ' + H.oa);
  ok(H.quizSkip >= 1, 'the weekly quiz in the assessment week is skipped there');
  ok(H.req.every(k => k === 'strand' || k === 'domain') && H.sug.every(k => k !== 'domain'), 'required = strand + domain only');

  // ---- Home: the Tigers card
  await p.click('[data-nav=home]').catch(() => { }); await p.waitForSelector('#maBanner [data-aw-rule]'); const homeRule = await p.textContent('#maBanner [data-aw-rule]'); await p.click('[data-act=opengroups]'); await p.waitForSelector('[data-hm2-group]', { timeout: 20000 }); await p.waitForTimeout(600);
  const HM = await p.evaluate(() => { const c = document.querySelector('[data-hm2-group="gT"]'), f = document.querySelector('[data-hm2-group="gF"]');
    return { k: c && c.querySelector('[data-hm2-today] .hm2-ak').textContent, l: c && (c.querySelector('[data-hm2-lline]') || {}).textContent, req: document.querySelectorAll('#hm2Groups [data-aw-req]').length,
      where: c && (c.querySelector('[data-hm2-up] [data-aw-where]') || {}).textContent, fwhere: f && (f.querySelector('[data-hm2-up] [data-aw-where]') || {}).textContent,
      old: /start of each unit/i.test(document.body.innerText) }; });
  ok(/Week 15/.test(HM.k || ''), 'Home: Tigers next lesson in Week 15: ' + HM.k);
  ok(HM.l === 'Lesson 38 of 40 in this domain · Operations and Algebra, lesson 2 of 4', 'Home: lesson 38 of 40 + unit lesson 2 of 4: ' + HM.l);
  ok(HM.req >= 2, 'Home: REQUIRED / SUGGESTED tags on the group cards: ' + HM.req);
  const HS = await p.evaluate(() => { const c = document.querySelector('[data-hm2-group="gT"] [data-hm2-up]'); return { top: (c.querySelector('[data-aw-req]') || {}).dataset, sug: !!c.querySelector('[data-aw-sug] [data-aw-sug-skip]') }; });
  ok(HS.top && HS.top.awReq === '1' && HS.sug, 'S02 Home: the REQUIRED assessment on top of Upcoming, the suggested one as a small line with Skip: ' + JSON.stringify(HS));
  ok(/Grade 3 · Operations & Algebraic Thinking/.test(HM.where || ''), 'Home: the unit and domain line under the upcoming assessment: ' + HM.where);
  ok(homeRule.indexOf(H.rule) >= 0 && !HM.old, 'Home: the rule chip replaces "at the start of each unit"');

  // ---- My Teaching
  await p.click('[data-nav=track]'); await p.waitForSelector('[data-mt-group="gT"]', { timeout: 20000 }); await p.waitForTimeout(800);
  await p.evaluate(async () => { window.__D = await AwsajProgressPage.loadAll(); });
  const MT = await p.evaluate(() => { const t = document.querySelector('[data-mt-group="gT"]'), f = document.querySelector('[data-mt-group="gF"]');
    return { l: t && (t.querySelector('[data-mt-today] [data-mt-lline]') || {}).textContent, fw: f && (() => { const x = AwsajTeaching.assess(AwsajTeaching.view(AwsajTeaching.store.get().groups.find(g => g.id === 'gF'), window.__D), window.__D).all.filter(y => y.kind === 'strand2')[0]; return x ? x.key + ' ' + x.date : ''; })(),
      req: t ? t.querySelectorAll('[data-aw-req="1"]').length : 0, sug: t ? t.querySelectorAll('[data-aw-req="0"]').length : 0, where: t ? t.querySelectorAll('[data-aw-where]').length : 0,
      skip: t ? t.querySelectorAll('[data-mt-skip]').length : 0, rule: !!document.querySelector('.mt-coming [data-aw-rule]') }; });
  ok((MT.l || '').indexOf(LINE) === 0, 'My Teaching: today tile says "' + LINE + '": ' + MT.l);
  ok(/strand2.*2027-01-06/.test(MT.fw || ''), 'My Teaching: Falcons strand retest on Wed 6 Jan (the soonest assessment on the poster), before the domain assessment on Thu 7 Jan (Tim, 25 Dec: both tests): ' + MT.fw);
  ok(MT.req >= 1 && MT.sug >= 1, 'My Teaching: REQUIRED and SUGGESTED tags: ' + MT.req + ' / ' + MT.sug);
  ok(MT.where >= 3, 'My Teaching: unit and domain lines: ' + MT.where);
  ok(MT.skip >= 1, 'My Teaching: Skip on a suggested one (S02: the small suggested line under the required Upcoming assessment)');
  ok(MT.rule, 'My Teaching: the rule chip near Coming up');
  // S02 A (23 Dec): the REQUIRED one is always Upcoming; the next suggested one waits under it as a small line with Paper and Skip.
  // Skip it: it stops showing there, the next suggested one takes its place, the required one stays on top
  const UPS = () => p.evaluate(() => { const u = document.querySelector('[data-mt-group="gT"] [data-mt-up]'), t = u && u.querySelector('[data-mt-test]'), s = u && u.querySelector('[data-aw-sug]');
    return { up: t && t.dataset.mtTest, req: !!(t && t.querySelector('.mt-upt [data-aw-req="1"]')), sug: s && s.dataset.awSug, skip: !!(s && s.querySelector('[data-mt-skip]')), paper: !!(s && s.querySelector('a.aw-sugp')) }; });
  const up0 = await UPS();
  ok(up0.req && up0.sug && up0.skip, 'S02: Upcoming = the REQUIRED domain assessment, with the next suggested one under it (Skip): ' + JSON.stringify(up0));
  await p.click('[data-mt-group="gT"] [data-mt-up] [data-aw-sug] [data-mt-skip]'); await p.waitForTimeout(400);
  const up1 = await UPS();
  ok(up1.up === up0.up && up1.req && up1.sug !== up0.sug, 'Skip: the suggested one stops showing under Upcoming; the required one stays on top: ' + up0.sug + ' -> ' + up1.sug);
  await p.click('[data-mt-group="gT"] [data-mt-past]').catch(() => { }); await p.waitForTimeout(200);
  await p.evaluate(() => { const b = document.querySelector('[data-mt-group="gT"] [data-mt-skip][aria-pressed="true"]'); if (b) b.click(); }); await p.waitForTimeout(300);

  // ---- the grade page
  await p.click('[data-nav=home]').catch(() => { }); await p.waitForTimeout(300); await p.click('#maTiles [data-tile=G3]'); await p.waitForSelector('#maUnits [data-gp-days]', { timeout: 20000 }); await p.waitForTimeout(1500);
  const GP = await p.evaluate(() => { const U = document.querySelector('#maUnits');
    return { days: U.querySelector('[data-gp-days]').textContent, meta: U.querySelector('[data-block-summary]').textContent, pace: (U.querySelector('[data-pace-count=Standard]') || {}).textContent,
      req: U.querySelectorAll('#maLessonList [data-aw-req="1"]').length, sug: U.querySelectorAll('#maLessonList [data-aw-req="0"]').length, txt: U.querySelector('[data-gp-countdown]').textContent }; });
  ok(GP.days === '3', 'grade page: 3 school days before the domain assessment (Thu 7 Jan, S01 B): ' + GP.days);
  ok(/school days before the domain assessment/.test(GP.txt), 'grade page: countdown wording: ' + GP.txt);
  ok(/^This week, W15/.test(GP.meta) && GP.pace === '40 lessons', 'grade page: the domain has 40 lessons, as Home and My Teaching: ' + GP.meta + ' / ' + GP.pace);
  ok(GP.req >= 1 && GP.sug >= 1, 'grade page: REQUIRED and SUGGESTED tags on the assessments: ' + GP.req + ' / ' + GP.sug);

  // ---- the Assessments page
  await p.click('[data-nav=assess]'); await p.waitForTimeout(1500);
  const AS = await p.evaluate(() => ({ rule: !!document.querySelector('.al-rule [data-aw-rule]') }));
  ok(AS.rule, 'Assessments page: the rule chip');
  await p.click('[data-al-grade=G3]').catch(() => { }); await p.waitForTimeout(1500);
  const AS3 = await p.evaluate(() => ({ req: document.querySelectorAll('.al-row [data-aw-req="1"]').length, sug: document.querySelectorAll('.al-row [data-aw-req="0"]').length }));
  ok(AS3.req >= 5 && AS3.sug >= 5, 'Assessments page Grade 3: REQUIRED and SUGGESTED tags on the rows: ' + AS3.req + ' / ' + AS3.sug);

  // ---- the strand page (Falcons follow the Grade 3 calendar)
  await p.goto(BASE + 'lessons/intervention/multiplication-division-operations/'); await p.waitForSelector('[data-pw-count] [data-pw-days]', { timeout: 30000 }); await p.waitForTimeout(500);
  const SP = await p.evaluate(() => ({ days: document.querySelector('[data-pw-days]').textContent, txt: document.querySelector('[data-pw-count] .pwp-big').textContent,
    req: document.querySelectorAll('[data-pw-count] [data-aw-req="1"]').length, where: document.querySelectorAll('[data-pw-count] [data-aw-where]').length,
    rule: !!document.querySelector('[data-strand-test] [data-aw-req="1"]'), stop: /Stop after 2 missed grades in a row \(0 or 1 right\)\. Start at the first of the two\./.test(document.body.innerText),
    old: /Give it once, before the first lesson of this strand/.test(document.body.innerText) }));
  ok(SP.days === '3' && /before the domain assessment/.test(SP.txt), 'strand page: 3 school days before the domain assessment: ' + SP.days + ' · ' + SP.txt);
  ok(SP.req >= 2 && SP.where >= 2, 'strand page: REQUIRED tags and unit and domain lines on the countdown: ' + SP.req + ' / ' + SP.where);
  ok(SP.rule && SP.stop && !SP.old, 'strand page: REQUIRED on the strand assessment, the stop rule kept, the old "Give it once" wording gone');

  // ---- the lesson player and the End of lesson card
  await p.goto(BASE + 'lessons/' + LESSON + '/?layout=aplus&bar=simple&pw=grade'); await p.waitForSelector('#aphdr .ly-k', { timeout: 30000 });
  await p.waitForFunction(() => window.AwsajSeq && window.AwsajSeq.ready, null, { timeout: 30000 }); await p.waitForTimeout(1200);
  const PL = await p.evaluate(() => ({ k: document.querySelector('#aphdr .ly-k').textContent, u: (document.querySelector('#lyUnit b') || {}).textContent }));
  ok(PL.k === 'Week 15 · lesson 38 of 40', 'player header: ' + PL.k);
  ok(PL.u === 'Operations and Algebra · lesson 2 of 4', 'player unit bar: ' + PL.u);
  await p.evaluate(() => window.AwsajEndLesson && AwsajEndLesson.open(true)); await p.waitForSelector('#flEnd .fe-meta', { timeout: 10000 });
  const EC = await p.evaluate(() => ({ meta: document.querySelector('#flEnd .fe-meta').textContent, nl: (document.querySelector('#flEnd .fe-next small') || {}).textContent,
    ua: (document.querySelector('#flEnd .fe-t.ua') || {}).textContent || '', req: document.querySelectorAll('#flEnd .fe-t.ua [data-aw-req]').length, where: !!document.querySelector('#flEnd .fe-t.ua [data-aw-where]') }));
  ok(EC.meta.indexOf('Grade 3 · ' + LINE) === 0, 'End card: "Grade 3 · ' + LINE + '": ' + EC.meta);
  ok(/Week 15 · lesson 39 of 40/.test(EC.nl || ''), 'End card next lesson: ' + EC.nl);
  ok(/Thu 7 Jan · Week 15/.test(EC.ua) && EC.req === 1 && EC.where, 'End card upcoming assessment: day, week, tag, domain line: ' + EC.ua.replace(/\s+/g, ' ').slice(0, 160));

  ok(!errs.length, 'no page errors: ' + errs.join(' | ').slice(0, 300));
  console.log(`one_calendar: ${passes} passed, ${fails} failed`);
  await b.close(); process.exit(fails ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
