// Strand assessment day (Tim, 20 Dec): a strand assessment is REQUIRED BEFORE the strand is first taught: the first day of
// that strand's first lesson in the domain. Often day 1 of a domain, not always. Grade 3 Operations & Algebraic Thinking
// (W05-W15) teaches Multiplication and Division from W05 and Operations and Algebra from W14 (first lesson Wed 16 Dec), so
// the Operations and Algebra strand assessment is Wed 16 Dec, not Sun 4 Oct. Checked on: the calendar helper (home/when.js
// strandDay, home/calendar.js), My Teaching's own lists (home/teaching.js), Home's year (home.js yearAssessments), the
// grade page countdown, the End of lesson card's list (AwsajWhen.calTests) and a few other grades; the rule line; "strand
// assessment again" never on a day with a required assessment.
// The day is pretended to be Sun 6 Dec 2026 (W13), group Tigers: Grade 3 Standard.
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/strand_day_test.js PORT
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8841), BASE = `http://127.0.0.1:${PORT}/`;
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const DAY = '2026-12-06', OA = '2026-12-16';
const RULE = 'Required: the strand assessment before a strand is first taught (often day 1 of a domain), and the domain assessment at the end of each domain. Intervention groups also take the strand retest (Form B) at the end of the domain. The rest are suggested.';
const G = (id, o) => Object.assign({ id, color: '#E86A5C', since: '2026-12-01', dom: '', marks: {}, given: {}, moved: {}, keep: {}, stop: {}, ok: { 'd:1': 1 }, strand: '', start: '', follow: '' }, o);
const STORE = { v: 1, name: 'Test', grades: ['G3'], groups: [G('gT', { name: 'Tigers', path: 'grade', grade: 'G3', pace: 'Standard' })] };
const CLASS = { name: 'Test', grades: ['G3'], grade: 'G3', pace: 'Standard', iv: { strand: '', rung: 'G2', pace: 'Standard', start: 'W13' }, assess: { strand: true, unit: true, intervention: true, quiz: true, ccss: true }, groups: [], taught: { grade: null, iv: null }, teach: 'grade', ivg: {} };
// [grade, domain name, strand, first day it is taught] (home/calendar.js, Standard pace)
const MORE = [['G2', 'Measurement & Data', 'statistics-data', '2027-02-21'], ['G4', 'Operations & Algebraic Thinking', 'operations-algebra', '2027-06-06'],
  ['G5', 'Operations & Algebraic Thinking', 'operations-algebra', '2027-04-04'], ['G1', 'Number & Operations in Base Ten', 'addition-subtraction', '2026-10-11']];

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  await ctx.addInitScript(([day, st, cl]) => { window.AWSAJ_TODAY = day; try { if (!sessionStorage.getItem('sdInit')) { localStorage.clear(); sessionStorage.setItem('sdInit', '1'); sessionStorage.setItem('awsajSeen', '1');
    localStorage.setItem('awsaj_my_teaching_v1', JSON.stringify(st)); localStorage.setItem('awsaj_class', JSON.stringify(cl)); localStorage.setItem('awsaj_setup_v2', JSON.stringify({ s1: 1, s2: 1, sched: 'grade', a: 'given', s4: 1, chk: { 'gT|d:1|d:1': 1 } }));
    localStorage.setItem('awsajAssess:pace', 'Standard'); } } catch (e) { } }, [DAY, STORE, CLASS]);
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  const p = await ctx.newPage(), errs = [];
  p.on('pageerror', e => errs.push(String(e)));

  await p.goto(BASE + 'index.html'); await p.waitForSelector('#maTop', { timeout: 30000 });
  await p.waitForFunction(() => window.AwsajWhen && window.AwsajTeaching && window.AwsajProgressPage && window.AwsajHome && window.AWSAJ_CAL !== undefined, null, { timeout: 30000 }).catch(() => { });
  if (!(await p.evaluate(() => !!window.AWSAJ_CAL))) await p.addScriptTag({ url: BASE + 'home/calendar.js' });
  const H = await p.evaluate(async (more) => {
    const W = AwsajWhen, C = AWSAJ_CAL, D = await AwsajProgressPage.loadAll(), T = AwsajTeaching, g = T.store.get().groups[0], v = T.view(g, D), A = T.assess(v, D);
    const blk = (gr, name) => (C.grades[gr + '|Standard'] || []).find(x => x.name === name);
    const oa = blk('G3', 'Operations & Algebraic Thinking');
    const item = k => { const x = A.all.find(y => y.key === k); return x ? { date: x.date, req: !!x.req, sub: x.sub || '' } : null; };
    const ct = W.calTests('G3', 'Standard', null, '2026-12-06').filter(x => x.kind === 'strand').map(x => x.key + '@' + x.cal);
    const ya = AwsajHome.yearAssessments({ grade: 'G3', pace: 'Standard', assess: { strand: true }, iv: {} }, D.as, null, null).filter(e => e.kind === 'placement' && e.key === 'strand:operations-algebra');
    const yDay = ya.map(e => { const w = PACING.weekDates[e.wk], x = new Date(w.start + 'T00:00:00'); x.setDate(x.getDate() + e.day); return x.getFullYear() + '-' + String(x.getMonth() + 1).padStart(2, '0') + '-' + String(x.getDate()).padStart(2, '0'); });
    // the other grades: home/calendar.js and My Teaching's own lists agree
    const others = more.map(([gr, dom, sl, want]) => { const B = blk(gr, dom), L = (T.view(Object.assign({}, g, { grade: gr, id: 'x' + gr }), D).lists || []).find(x => x.name === dom);
      return [gr, sl, want, B ? W.strandDay(gr, B, sl) : '', L && T.strandDay ? T.strandDay(L, sl, D) : '', B ? B.a : '']; });
    // strand assessment again: after the domain assessment, one a day, never on a required day (G3, all domains, from My Teaching)
    const clash = []; let n2 = 0;
    (v.lists || []).forEach((L, i) => { if (L.kind === 'enrich') return; const gg = Object.assign({}, g, { dom: L.id, since: L.a, ok: {} }), vv = T.view(gg, D), AA = T.assess(vv, D);
      const req = {}; AA.all.filter(x => x.req).forEach(x => { req[x.date] = 1; });
      AA.all.filter(x => x.kind === 'strand2' && !x.prev).forEach(x => { n2++; if (req[x.date] || x.date <= L.z) clash.push(L.name + ':' + x.key + '@' + x.date); }); });
    return { rule: W.RULE, oaCal: oa ? W.strandDay('G3', oa, 'operations-algebra') : '', mdCal: oa ? W.strandDay('G3', oa, 'multiplication-division-operations') : '', a: oa && oa.a,
      oaMT: item('strand:operations-algebra:d:1'), mdMT: item('strand:multiplication-division-operations:d:1'), ct, yDay, others, clash, n2, up: A.up && A.up.key };
  }, MORE);
  ok(H.rule === RULE, 'the one rule line: ' + H.rule);
  ok(H.oaCal === OA && H.mdCal === H.a && H.a === '2026-10-04', 'calendar helper: G3 OA strand Operations and Algebra on Wed 16 Dec (W14), Multiplication and Division on day 1 (Sun 4 Oct): ' + H.oaCal + ' / ' + H.mdCal);
  ok(H.oaMT && H.oaMT.date === OA && H.oaMT.req && /Before the strand is first taught/.test(H.oaMT.sub), 'My Teaching: the Operations and Algebra strand assessment is Wed 16 Dec, required: ' + JSON.stringify(H.oaMT));
  ok(H.mdMT && H.mdMT.date === '2026-10-04', 'My Teaching: Multiplication and Division strand assessment on day 1: ' + JSON.stringify(H.mdMT));
  ok(H.ct.indexOf('strand:operations-algebra:d:1@' + OA) >= 0, 'End of lesson card list (calTests): ' + H.ct.join(', '));
  ok(H.yDay.indexOf(OA) >= 0, 'Home year (yearAssessments): Operations and Algebra strand assessment on ' + H.yDay.join(', '));
  H.others.forEach(([gr, sl, want, cal, mt, a]) => ok(cal === want && mt === want && want !== a, gr + ' ' + sl + ': first taught ' + want + ' (calendar ' + cal + ', My Teaching ' + mt + ', domain day 1 ' + a + ')'));
  ok(H.n2 >= 8 && !H.clash.length, H.n2 + ' strand assessments again: after the domain assessment, never on a required day: ' + H.clash.join(', '));

  // ---- My Teaching: Coming up shows it on Wed 16 Dec
  await p.click('[data-nav=track]'); await p.waitForSelector('[data-mt-group="gT"]', { timeout: 20000 }); await p.waitForTimeout(800);
  const MT = await p.evaluate(() => { const e = document.querySelector('[data-mt-group="gT"] [data-mt-test="strand:operations-algebra:d:1"]'); return e ? e.textContent : ''; });
  ok(/Operations and Algebra/.test(MT) && /16 Dec/.test(MT), 'My Teaching card: the Operations and Algebra strand assessment, Wed 16 Dec: ' + MT.replace(/\s+/g, ' ').slice(0, 160));

  // ---- the grade page countdown: a dot for it before the domain assessment
  await p.click('[data-nav=home]').catch(() => { }); await p.waitForTimeout(300); await p.click('#maTiles [data-tile=G3]'); await p.waitForSelector('#maUnits [data-gp-days]', { timeout: 20000 }); await p.waitForTimeout(1500);
  const GP = await p.evaluate(() => { const li = document.querySelector('#maUnits .gp-cd [data-gp-step-strand]'); return li ? { d: li.getAttribute('data-gp-step-strand'), t: li.textContent, req: !!li.querySelector('[data-aw-req="1"]') } : null; });
  ok(GP && GP.d === OA && /Operations and Algebra/.test(GP.t) && /Wed 16 Dec/.test(GP.t) && GP.req, 'grade page countdown: required strand assessment dot Wed 16 Dec: ' + JSON.stringify(GP));
  const NX = await p.evaluate(() => [...document.querySelectorAll('#maUnits .gp-cd .gp-steps li')].map(li => li.textContent).join(' | '));
  ok(/New strand assessment.*Sun 10 Jan · before the strand is first taught/.test(NX) && !/day 1 of/.test(NX), 'grade page countdown: the next domain\'s strand assessment: ' + NX);

  ok(!errs.length, 'no page errors: ' + errs.join(' | ').slice(0, 300));
  console.log(`strand_day: ${passes} passed, ${fails} failed`);
  await b.close(); process.exit(fails ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
