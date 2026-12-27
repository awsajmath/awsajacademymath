// Intervention assessments and the calendar (second audit, 27 Dec: #10, #11, #15, #24, #26).
//   python3 -m http.server PORT   (repo root)   then   node lessons/_kit/handoff/team/tests/intervention_calendar_test.js PORT
// #10 a new strand asks for its strand assessment (Form A), never its retest; the strand before asks for its retest once.
// #11 a required assessment has its day to itself on every plan. #15 the grade page opens on this week, also in Enrichment weeks.
// #24 Grade 4 Geometry: the strand assessment is before the first lesson; the Intervention pathway's own dates.
// #26 the title slide shows the grade of the class's calendar, and no grade when the lesson was opened from search.
'use strict';
require('./teacher_view.js');
const { chromium } = require('playwright');
const B = `http://127.0.0.1:${process.argv[2] || 8741}/`;
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
const G = o => Object.assign({ id: 'g1', name: 'Tigers', color: '#E86A5C', path: 'iv', grade: '', pace: 'Standard', strand: 'fractions-decimals-percentages', start: 'G2', follow: 'G4', since: '2026-11-22', dom: '', marks: {}, given: {}, moved: {}, keep: {}, stop: {}, ok: {} }, o);
let br;
async function open(day, groups, ls) {
  const c = await br.newContext({ viewport: { width: 1366, height: 768 } });
  await c.addInitScript(({ d, g, ls }) => { window.AWSAJ_TODAY = localStorage.getItem('__t') || d; if (!localStorage.getItem('__i')) { localStorage.setItem('__i', 1); if (g) localStorage.setItem('awsaj_my_teaching_v1', JSON.stringify({ v: 1, name: 'T', grades: ['G4'], groups: g })); for (const k in ls) localStorage.setItem(k, ls[k]); } }, { d: day, g: groups, ls: ls || {} });
  const p = await c.newPage(); p.errs = []; p.on('pageerror', e => p.errs.push(e.message)); await p.clock.setFixedTime(new Date(day + 'T09:00:00'));
  await p.goto(B + 'index.html'); await p.waitForFunction(() => window.AwsajProgressPage && window.AwsajTeaching && window.AwsajHome); return p;
}
const done = async (p, n) => { ok(!p.errs.length, n + ': page errors ' + p.errs); await p.context().close(); };
const view = p => p.evaluate(async () => { const D = await AwsajProgressPage.loadAll(), T = AwsajTeaching; return T.store.get().groups.map(g => { const v = T.view(g, D), A = T.assess(v, D), P = T.plan(v);
  return { C: v.C.name, a: v.C.a, z: v.C.z, all: A.all.filter(x => x.req).map(x => ({ d: x.date, n: x.name, s: x.state, prev: !!x.prev })), on: Object.keys(P.on).map(d => [d, P.on[d].date]), first: (v.seq.find(q => !q.pre) || {}).date }; }); });
const jobs = [
  // second check, 27 Dec: the strand page counts to the same days as My Teaching, and shows only the assessments that group takes
  async () => { for (const [own, st, day, title, dom] of [[1, 'fractions-decimals-percentages', 'Wed 3 Mar', 'End of the strand: strand retest', false], [1, 'counting-place-value', 'Sun 17 Jan', 'End of the strand: strand retest', false], [0, 'fractions-decimals-percentages', 'Tue 16 Feb', 'End of the domain, test 1: strand retest', true]]) {
    const p = await open('2027-01-11', [G({ strand: st })], { awsaj_setup_v2: JSON.stringify({ s1: 1, s2: 1, s4: 1, sched: own ? 'pathway' : 'grade' }) });
    await p.goto(B + 'lessons/intervention/' + st + '/'); await p.waitForSelector('.pwp-line'); await p.waitForFunction(d => (document.querySelector('[data-end-day="1"]') || {}).textContent === d, day, { timeout: 8000 }).catch(() => {});
    const r = await p.evaluate(() => ({ d: document.querySelector('[data-end-day="1"]').textContent, t: document.querySelector('[data-end-title]').textContent, dom: !!document.querySelector('[data-domain-test]').offsetHeight, line: document.querySelector('.pwp-line').innerText }));
    ok(r.d === day && r.t === title && r.dom === dom && r.line.includes(day), 'strand page ' + st + (own ? ' own weeks' : ' grade') + ': ' + JSON.stringify(r)); await done(p, 'strand page'); } },
  async () => { // #10: the group moved from Fractions to Geometry on 18 Feb
    const p = await open('2027-02-21', [G({ strand: 'geometry', ok: { 'd:4': 1 }, was: [{ u: '2027-02-18', path: 'iv', grade: '', pace: 'Standard', strand: 'fractions-decimals-percentages', start: 'G2', follow: 'G4' }] })]);
    const [v] = await view(p), n = v.all.map(x => x.n).join(' | ');
    ok(v.all.some(x => /^Strand assessment · Geometry/.test(x.n) && x.d <= v.on[0][0]), '#10 the new strand has Form A before its first lesson: ' + n);
    ok(v.all.some(x => /retest.*Fractions/i.test(x.n) && x.prev) && !v.all.some(x => /retest.*Geometry/i.test(x.n) && x.prev), '#10 the old block asks for the Fractions retest, never a Geometry one: ' + n); await done(p, '#10');
  },
  async () => { // #10: a retest already given does not come back
    const p = await open('2027-02-21', [G({ strand: 'geometry', ok: { 'd:4': 1 }, given: { 'strand:fractions-decimals-percentages:d:3': 'g' } })]);
    const k = await p.evaluate(async () => { const D = await AwsajProgressPage.loadAll(), T = AwsajTeaching, g = T.store.get().groups[0], A = T.assess(T.view(g, D), D); const x = A.all.find(x => /retest/i.test(x.name) && /Fractions/.test(x.name)); if (x) T.store.patch(g.id, { given: { [x.key]: 'g' } }); const h = T.store.get().groups[0], B = T.assess(T.view(h, D), D); return { k: x && x.key, up: B.up && B.up.name, todo: B.all.filter(y => !y.state && /retest.*Fractions/i.test(y.name)).length }; });
    ok(k.k && !k.todo && !/retest.*Fractions/i.test(k.up || ''), '#10 a retest marked given stays given: ' + JSON.stringify(k)); await done(p, '#10 given');
  },
  async () => { // #11 (Bears must first give the new strand's Form A, audit #42: no lessons yet): no lesson is planned on a required assessment's day; no lesson before its own calendar day
    for (const day of ['2027-01-03', '2027-02-14']) { const p = await open(day, [G({}), G({ id: 'g2', name: 'Lions', path: 'grade', grade: 'G4', strand: '', start: '', follow: '' }), G({ id: 'g3', name: 'Bears', strand: 'multiplication-division-operations', start: 'G1', follow: 'G3' })]);
      const V = await view(p); V.forEach((v, i) => { const T = v.all.filter(x => !x.s && x.d >= day).map(x => x.d); ok((v.on.length > 0 || i === 2) && !v.on.some(([d]) => T.includes(d)), `#11 ${day} group ${i + 1}: a lesson on an assessment day ${JSON.stringify(v.on.filter(([d]) => T.includes(d)))}`); ok(!v.on.some(([d, q]) => q && q > d), `#11 ${day} group ${i + 1}: a lesson before its day`); });
      await done(p, '#11 ' + day); }
  },
  async () => { // #24: Grade 4 Geometry, all three pacings
    const p = await open('2027-02-14', ['Standard', 'Priority', 'Essential'].map((x, i) => G({ id: 'g' + i, name: x, path: 'grade', grade: 'G4', pace: x, strand: '', start: '', follow: '', dom: '' })));
    const r = await p.evaluate(async () => { const D = await AwsajProgressPage.loadAll(), T = AwsajTeaching; return T.store.get().groups.map(g => { const L = T.view(g, D).lists.find(l => /Geometry/.test(l.name)); T.store.patch(g.id, { dom: L.id }); const v = T.view(T.store.get().groups.find(y => y.id === g.id), D); return { g: g.name, t: (v.tests.find(x => x.kind === 'strand') || {}).date, l: v.seq.map(q => q.date).sort()[0] }; }); });
    r.forEach(x => ok(x.t && x.t < x.l, `#24 ${x.g}: Geometry strand assessment ${x.t} before the first lesson ${x.l}`)); await done(p, '#24');
  },
  async () => { // #24: the Intervention pathway itself
    const p = await open('2027-02-16', [G({}), G({ id: 'g2', name: 'Lions', strand: 'geometry' })], { awsaj_setup_v2: JSON.stringify({ s1: 1, s2: 1, s4: 1, sched: 'pathway' }) }), V = await view(p);
    V.forEach((v, i) => { const S = v.all.filter(x => /^Strand assessment/.test(x.n) && !x.prev), R = v.all.filter(x => /retest/i.test(x.n) && !x.prev); ok(S.length === 1 && S[0].d <= v.a && R.length === 1 && R[0].d === v.z && !v.all.some(x => /Domain assessment/.test(x.n)), `#24 own pathway ${i + 1}: start assessment first, strand retest on the last day, no domain assessment: ` + JSON.stringify(v.all) + v.a + v.z); });
    await done(p, '#24 own');
  },
  ...['2027-02-18', '2027-03-23', '2027-04-06', '2027-05-20', '2027-06-21'].map(day => async () => { // #15: every grade and pacing opens on this week
    const p = await open(day), wk = await p.evaluate(() => trkCurrentWeek());
    for (const g of ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']) for (const P of ['Standard', 'Priority', 'Essential']) {
      await p.evaluate(([g, P]) => { localStorage.setItem('awsajAssess:pace', P); localStorage.setItem('awsaj_route', JSON.stringify({ p: 'grade', g })); localStorage.removeItem('awsaj_unit_' + g); }, [g, P]); await p.reload(); await p.waitForSelector(`#maUnits [data-block-summary], [data-block-summary]`); await p.waitForTimeout(250); await p.evaluate(g => maOpenGrade(AwsajHome.go, g), g); await p.waitForSelector('[data-grade-lessons="' + g + '"]'); await p.waitForTimeout(200);
      const r = await p.evaluate(() => ({ now: document.querySelectorAll('.pc-row.now').length, none: !!document.querySelector('[data-no-new]'), week: (document.querySelector('[data-block-summary]') || {}).innerText || '' }));
      ok(r.week.includes(wk) && (r.now > 0 || r.none), `#15 ${day} ${g} ${P}: opens on ${wk} ` + JSON.stringify(r)); }
    await done(p, '#15 ' + day);
  }),
  async () => { // #26: the title slide
    const p = await open('2027-02-21'), S = 'g4-3d-shapes', T = async q => { await p.goto(B + 'lessons/' + S + '/?layout=aplus&bar=simple' + q + '#slides'); await p.waitForSelector('.meta', { state: 'attached' }); await p.waitForTimeout(1200); return p.evaluate(() => ({ m: document.querySelector('.meta').innerText, e: [...document.querySelectorAll('.enrbadge')].some(x => x.offsetWidth) })); };
    const a = await T('&cg=G5'); ok(/Grade 5/i.test(await p.evaluate(() => (document.querySelector('#aphdr .ly-k') || {}).textContent || '')), '#26 the top bar shows the same grade'); const n = await T(''), o = await T('&cg=G4'); 
    ok(/Grade 5/.test(a.m) && !/Grade 4/.test(a.m), '#26 opened from Grade 5: ' + JSON.stringify(a)); ok(!/Grade \d/.test(n.m) && !n.e, '#26 opened from search: no grade: ' + JSON.stringify(n)); ok(/Grade 4/.test(o.m), '#26 opened from Grade 4: ' + JSON.stringify(o)); await done(p, '#26');
  }
];
(async () => { br = await chromium.launch(); const q = jobs.slice(); await Promise.all([1, 2, 3, 4].map(async () => { while (q.length) { const j = q.shift(); try { await j(); } catch (e) { fail++; console.log('  FAIL crash ' + e.message.split('\n')[0]); } } }));
  await br.close(); console.log(`intervention_calendar_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0); })();
