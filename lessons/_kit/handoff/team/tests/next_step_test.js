// One next step for each Intervention group (second audit, #42): Home, My Teaching and the strand page show the same step.
//   python3 -m http.server PORT   (repo root)   then   node lessons/_kit/handoff/team/tests/next_step_test.js PORT [clicks|year]
// clicks: one Grade 4 group goes from Base Ten to Fractions to Geometry. Every school day the step's own buttons are pressed, on a
//         different page each time, and the three pages are compared.
//         (the start grade, the required step check and the end at the group's own grade: next_step_paths_test.js, no browser)
// year:   every grade, pacing and path (and the Intervention pathway's own dates), every school day of the year: the step, My
//         Teaching's week, its next assessment and its dates agree, and no lesson comes before a required assessment.
'use strict';
require('./teacher_view.js');
const { chromium } = require('playwright');
const B = `http://127.0.0.1:${process.argv[2] || 8741}/`, only = process.argv[3] || '';
let pass = 0, fail = 0; const bad = {}; const ok = (c, m, k) => { if (c) pass++; else { fail++; k = k || m; bad[k] = (bad[k] || 0) + 1; if (bad[k] <= 3) console.log('  FAIL ' + m); } };
const KEY = 'awsaj_my_teaching_v1', MD = 'multiplication-division-operations';
const G = o => Object.assign({ id: 'g1', name: 'Lions', color: '#E86A5C', path: 'iv', grade: '', pace: 'Standard', strand: MD, start: 'G2', follow: 'G4', since: '2026-11-08', dom: '', marks: {}, given: {}, moved: {}, keep: {}, stop: {}, ok: {} }, o);
let br;
async function ctx(day, groups, ls) {
  const c = await br.newContext({ viewport: { width: 1366, height: 768 } });
  await c.addInitScript(({ d, g, ls, K }) => { if (!/^http/.test(location.href)) return; window.AWSAJ_TODAY = localStorage.getItem('__t') || d; if (!localStorage.getItem('__i')) { localStorage.setItem('__i', 1); localStorage.setItem(K, JSON.stringify({ v: 1, name: 'T', grades: ['G4'], groups: g })); for (const k in ls) localStorage.setItem(k, ls[k]); } }, { d: day, g: groups, ls: ls || {}, K: KEY });
  c.errs = []; c.on('page', p => p.on('pageerror', e => c.errs.push(e.message))); return c;
}
const home = async (c, route) => { const p = await c.newPage(); await p.goto(B + 'index.html'); await p.waitForFunction(() => window.AwsajTeaching && window.AwsajNext && window.AwsajHome && window.AwsajProgressPage); if (route) await p.evaluate(r => AwsajHome.go(r), route); return p; };

async function clicks(way) {
  const c = await ctx('2026-11-08', [G({ way })]), H = await home(c), M = await home(c, { p: 'track' }), S = await c.newPage(); let on = '', turn = 0; const seen = [];
  await M.waitForSelector('[data-mt-group] .ns'); const days = await H.evaluate(() => AwsajWhen.schoolDays().filter(d => d >= '2026-11-08' && d <= '2027-02-23'));
  const T = p => p.evaluate(() => { const e = [...document.querySelectorAll('[data-ns="g1"]')].find(x => !x.hidden); return e ? { t: e.querySelector('[data-ns-title]').textContent, k: e.dataset.nsKind, key: e.dataset.nsKey } : null; });
  const settle = async () => { for (let i = 0; i < 40; i++) { await H.waitForTimeout(50); const a = await T(M), h = await H.$eval('[data-ns-row] [data-ns-title]', e => e.textContent), s = on && await T(S); if (a && h === a.t && (!s || s.t === a.t || !on)) return; } };   // the pages tell each other: give them up to 2 s
  const same = async day => {
    await settle(); const m = await T(M); if (!m) { ok(false, day + ' no card on My Teaching'); return null; }
    const sl = await M.evaluate(() => AwsajNext.stepOf(AwsajNext.groupNow('g1')).strand);
    if (sl !== on) { on = sl; await S.goto(B + 'lessons/intervention/' + sl + '/'); await S.waitForSelector('.ns:not([hidden])'); }
    const h = await H.$eval('[data-ns-row] [data-ns-title]', e => e.textContent), s = await T(S), w = await M.evaluate(() => { const e = document.querySelector('[data-mt-today]'), t = e && e.querySelector('.mt-tt'); return { t: t ? t.textContent : '', taught: !!e.querySelector('.mt-tag'), all: e.innerText.replace(/\s+/g, ' ') }; });
    ok(h === m.t && s && s.t === m.t, `${way} ${day}: Home "${h}", My Teaching "${m.t}", strand page "${s && s.t}"`, way + " pages");
    // the tile: this lesson, the one already taught today, or (review day) this one as the next lesson
    if (/lesson|full/.test(m.k)) ok(w.taught || w.all.includes(m.t.split(': ').slice(1).join(': ')), `${way} ${day}: the card says "${m.t}", the week's tile "${w.all}"`, way + ' tile'); else if (/place|start/.test(m.k)) ok(!/Lesson \d/.test(w.all), `${way} ${day}: a lesson in the tile while the card says "${m.t}": ${w.all}`, way + ' early');
    return m;
  };
  for (const day of days) {
    for (const p of on ? [H, M, S] : [H, M]) await p.evaluate(d => { localStorage.setItem('__t', d); window.AWSAJ_TODAY = d; window.dispatchEvent(new Event('awsaj-teaching-change')); }, day);
    let taught = false;
    for (let i = 0; i < 9; i++) {
      const m = await same(day); if (!m) break; if (seen[seen.length - 1] !== m.k) seen.push(m.k);
      if (/wait|practice|end/.test(m.k) || (taught && /lesson|full/.test(m.k))) break;
      if (/retest|domain/.test(m.k) && (await M.evaluate(() => AwsajNext.stepOf(AwsajNext.groupNow('g1')).date)) > day) break;
      const P = [M, S][turn++ % 2], b = P.locator('[data-ns="g1"] [data-ns-do]:visible'); 
      if (m.k === 'place') { await P.click('[data-ns="g1"] [data-ns-do="grade"][data-ns-val="G2"]'); await P.click(`[data-ns="g1"] [data-ns-do="pway"][data-ns-val="${way}"]`); await P.click('[data-ns="g1"] [data-ns-do="place"]'); }   // audit 3: the grade, the path, then Start
      else if (m.k === 'move') { await P.click('[data-ns="g1"] [data-ns-do="stay"]'); continue; } else if (way === 'catch' && m.k === 'lesson' && turn % 5 === 0) { await P.click('[data-ns="g1"] [data-ns-do="not"]'); continue; } else await b.first().click();
      if (/lesson|full/.test(m.k)) taught = true; if (m.k === 'full') taught = false;
    }
  }
  const order = seen.filter(k => /start|place|retest|domain|wait/.test(k)).join(' ');
  ok(order === 'start place retest domain wait start place retest domain wait start place', way + ': the order was ' + order);
  const g = await M.evaluate(() => AwsajNext.groupNow('g1')); ok(g.strand === 'geometry' && (g.was || []).length === 2, way + ': the group is on Geometry, with 2 earlier settings: ' + g.strand + ' ' + JSON.stringify(g.was));
  await M.reload(); await M.waitForFunction(() => window.AwsajHome); await M.evaluate(() => AwsajHome.go({ p: 'track' })); await M.waitForSelector('[data-mt-group] .ns:not([hidden])'); await same('after a reload');
  ok(!c.errs.length, way + ': page errors ' + c.errs.slice(0, 3)); await c.close();
}

async function year(grades) {
  const c = await ctx('2026-09-06', [G({})]), p = await home(c); await p.evaluate(() => AwsajProgressPage.loadAll()); await p.evaluate(() => AwsajNext.load(''));
  for (const [gr, own] of grades) { const r = await p.evaluate(async ([gr, own]) => {
    const D = await AwsajProgressPage.loadAll(), N = AwsajNext, T = AwsajTeaching, W = AwsajWhen, S = W.schoolDays(), out = { n: 0, moves: 0, f: [] };
    localStorage.setItem('awsaj_setup_v2', JSON.stringify({ s1: 1, s2: 1, s4: 1, sched: own ? 'pathway' : 'grade' }));
    const F = (k, m) => out.f.push([k, m]), O = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'], low = O[Math.max(0, O.indexOf(gr) - 2)];
    for (const pace of own ? ['Standard'] : ['Standard', 'Priority', 'Essential']) for (const way of ['short', 'catch', 'full']) {
      const first = own ? D.pw.strands[0].id : (AWSAJ_CAL.grades[gr + '|' + pace].find(b => b.kind !== 'enrich' && b.s.length) || {}).s[0];
      localStorage.removeItem('awsajCatchup:v1'); T.store.replace({ v: 1, name: 'T', grades: [gr], groups: [{ id: 'g1', name: 'Lions', path: 'iv', pace, strand: first, start: low, follow: gr, since: S[0], way, was: [] }] }); let cur = '';
      for (const t of S) { window.AWSAJ_TODAY = t; let taught = 0;
        for (let i = 0; i < 12; i++) {
          const g = N.groupNow('g1'), r = N.stepOf(g), id = `${gr} ${pace} ${way} ${t}${own ? ' own' : ''}`; if (!r) { F('no step', id); break; } out.n++; if (r.cur !== cur) { cur = r.cur; out.moves++; }
          const v = T.view(g, D), A = T.assess(v, D), wk = T.week(v), b = wk.blocks.find(x => x.d >= t), q = b && b.items.find(x => !v.g.marks[x.key]);
          if (v.C.id !== r.cur) F('block', `${id}: the card is in ${r.cur}, My Teaching in ${v.C.id}`);
          if (/lesson|full/.test(r.kind) && !taught && !(b && b.test) && (q || (T.nextLesson(v, b ? b.d : t) || {}).q || {}).key !== r.key) F('lesson', `${id}: card ${r.key}, week ${q && q.key} on ${b && b.d}`);
          if (!/lesson|full|practice|check|reteach|move|wait|end/.test(r.kind) && b && b.d === t && q) F('lesson too early', `${id}: "${r.title}", but the week shows ${q.key}`);
          if (/start|retest|domain/.test(r.kind)) { const x = A.all.find(y => y.key === r.key); if (!x) F('no assessment', `${id}: ${r.key} is not on My Teaching`); else { if (x.date !== r.date) F('date', `${id}: ${r.key} card ${r.date}, My Teaching ${x.date}`); if (!A.up || A.up.key !== r.key) F('upcoming', `${id}: card ${r.key}, soonest ${A.up && A.up.key}`); } if (r.date < t) F('late', `${id}: ${r.key} ${r.date}`); }
          if (/lesson|practice/.test(r.kind)) { const x = A.up; if (x && x.key === 'strand2:' + r.sl + ':' + r.cur && x.date !== r.order[2].date) F('date', `${id}: retest card ${r.order[2].date}, My Teaching ${x.date}`); }
          const ov = r.kind === 'lesson' || r.kind === 'full';
          if (/start|retest|domain|check/.test(r.kind)) { if (r.date > t) break; T.store.give('g1', r.key, 'g'); if (r.kind !== 'check') taught = 1; }
          else if (r.kind === 'place') { T.store.patch('g1', { strand: r.strand, start: low, dom: '', ok: Object.assign({}, g.ok, { [r.block_id]: 1 }) }); }
          else if (ov && !taught) { if (way === 'catch') N.setPass(g, r.key, 'p'); else T.store.mark('g1', r.key, 't'); taught = 1; } else break;
        } } }
    return out; }, [gr, own]);
    console.log(`  ${own ? 'own dates' : gr}: ${r.n} steps, ${r.moves} domains`); pass += Math.max(0, r.n - r.f.length); r.f.forEach(([k, m]) => ok(false, m, gr + (own ? ' own ' : ' ') + k)); }
  ok(!c.errs.length, 'year: page errors ' + c.errs.slice(0, 3)); await c.close();
}
const jobs = [];
if (only !== 'year') jobs.push(() => clicks('short'), () => clicks('catch'));
if (only !== 'clicks') jobs.push(() => year([['PK'], ['K'], ['G1'], ['G2']]), () => year([['G3'], ['G4'], ['G5'], ['G4', 1]]));
(async () => { br = await chromium.launch(); await Promise.all(jobs.map(j => j().catch(e => { fail++; console.log('  FAIL crash ' + e.message.split('\n').slice(0, 3).join(' ')); })));
  await br.close(); Object.keys(bad).filter(k => bad[k] > 3).forEach(k => console.log(`  ${bad[k]} times: ${k}`)); console.log(`next_step_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0); })();
