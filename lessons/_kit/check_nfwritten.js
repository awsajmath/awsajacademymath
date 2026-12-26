// Written methods (lessons/player/nfwritten.js): every week, grade and pace. Run: node lessons/_kit/check_nfwritten.js
// Checks each answer, the number of exchanges, that the worked grid ends on the answer, that no method comes before its lesson.
const path = require('path'), R = path.join(__dirname, '..', '..');
global.window = global; const store = {};
global.localStorage = { getItem: k => k in store ? store[k] : null, setItem: (k, v) => { store[k] = v; } };
const el = () => ({ style: {}, appendChild() { }, setAttribute() { } });
global.document = { currentScript: null, readyState: 'complete', getElementById: () => el(), querySelector: () => null, querySelectorAll: () => [], addEventListener() { }, createElement: el, head: el(), body: el(), documentElement: el() };
global.addEventListener = () => { };
['home/calendar.js', 'home/when.js', 'lessons/player/toolscol.js', 'lessons/player/nfwritten.js'].forEach(f => require(path.join(R, f)));
const T = window.AwsajNFWritten._t, W = window.AwsajWhen; let n = 0, bad = 0;
const ok = (c, m) => { n++; if (!c) { bad++; if (bad < 25) console.log('  FAIL', m); } };
const seen = {}, all = {};
for (const g of ['G3', 'G4', 'G5']) for (const pace of ['Standard', 'Priority', 'Essential']) {
  store.awsaj_class = JSON.stringify({ grade: g, pace }); let start = {};
  for (const k of T.weeks()) {
    const w = W.wn(k), first = window.AWSAJ_CAL.weekDates[k].start, S = T.state(g, k), on = S.filter(x => x.on).map(x => x.m), L = T.problems(g, w, on);
    S.forEach(x => { if (x.on) { if (!start[x.m.id]) start[x.m.id] = w; const at = W.lessonAt(x.h.slug, g, pace); ok(at && at.pace === pace && at.date < first, `${g} ${pace} W${w} ${x.m.id} before its lesson`); } });
    ok(L.length === (on.length ? 3 : 0), `${g} ${pace} W${w}: ${L.length} problems`);
    L.forEach((p, i) => {
      const id = `${g} W${w} ${p.a} ${p.op} ${p.b}`, real = p.op === '+' ? p.a + p.b : p.op === '-' ? p.a - p.b : p.a * p.b, top = { G3: 1000, G4: 1000000, G5: 1e7 }[g];
      ok(on.some(m => m.id === p.id), id + ' not taught yet'); ok(p.ans === real && real > 0, id + ' answer'); ok(p.a <= top && p.b <= top && real <= top, id + ' too big');
      if (g === 'G3') ok((p.op === '+' ? T.carries : T.borrows)(p.a, p.b) === (/1/.test(p.id) ? 1 : 2), id + ' exchanges');
      const m = T.model(p), rows = {}; m.items.filter(x => x.k !== 'sign' && !x.pre).forEach(x => { (rows[x.r] = rows[x.r] || {})[x.c] = x.t; });
      const num = r => +Object.keys(rows[r] || {}).map(Number).sort((a, b) => a - b).map(c => rows[r][c]).join('');
      ok(num(m.steps[m.steps.length - 1].hr) === real, id + ' grid ends on ' + num(m.steps[m.steps.length - 1].hr)); ok(m.answer.replace(/,/g, '') === String(real), id + ' tool answer');
      if (pace === 'Standard') { const key = g + p.a + p.op + p.b; ok(!seen[key], id + ' is a repeat'); seen[key] = 1; (all[g] = all[g] || []).push(`${p.a}${p.op}${p.b}`); }
    });
  }
  console.log(g, pace.padEnd(9), 'starts:', Object.entries(start).map(([a, b]) => a + ' W' + b).join(', '));
}
// My Teaching marks: Skip keeps a method out, an open lesson of a group that marks keeps it out, an early Taught brings it in
global.AWSAJ_TODAY = '2026-12-28'; const s2 = 'g3-subtract-two-4-digit-numbers-more-than-one-exchange', a1 = 'g3-add-two-4-digit-numbers-one-exchange', G = o => { store.awsaj_my_teaching_v1 = JSON.stringify({ groups: [Object.assign({ id: 'q', name: 'A', path: 'grade', grade: 'G3', pace: 'Standard', since: '2026-09-06', marks: {} }, o)] }); };
const on = (id, k) => T.state('G3', k || 'W15').find(x => x.m.id === id).on;
G({}); ok(on('s2'), 'no marks: the calendar decides'); G({ marks: { [s2]: ['s', '2026-09-24'] } }); ok(!on('s2'), 'Skip'); G({ marks: { [a1]: ['t', '2026-09-15'] } }); ok(on('a1') && !on('s2'), 'open lesson');
G({ since: '2026-12-01', marks: { x: ['t', '2026-12-10'] } }); ok(on('s2'), 'before the group was set up'); G({ marks: { [s2]: ['t', '2026-09-08'] } }); ok(on('s2', 'W02') && !on('s2', 'W01'), 'taught early');
G({ path: 'iv', start: 'G3' }); store['awsajNF:group'] = '"q"'; ok(!on('a1'), 'Intervention: nothing marked'); G({ path: 'iv', start: 'G3', marks: { [a1]: ['t', '2026-12-01'] } }); ok(on('a1') && !on('a2'), 'Intervention: marked');
if (process.argv.includes('--list')) for (const g in all) console.log(g, all[g].join('  '));
console.log(`${n - bad} passed, ${bad} failed`); process.exit(bad ? 1 : 0);
