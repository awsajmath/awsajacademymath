// The next step card's three rules (Audit 3, 27 Dec): choose the start grade and the path, the step check a group 3 or more grades
// behind has to pass, and the end of the lessons at the group's own grade (move or join; the retest and the domain assessment stay).
//   node lessons/_kit/handoff/team/tests/next_step_paths_test.js        (no browser and no server: a small stand-in window)
// It walks groups through home/nextstep.js twice: on a page with no home app (the strand page), and with My Teaching's own store.
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm'), R = path.join(__dirname, '../../../../../');
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
const eq = (a, b, m) => ok(a === b, `${m}: "${a}", want "${b}"`);
const KEY = 'awsaj_my_teaching_v1', FR = 'fractions-decimals-percentages', DAY = '2026-12-27';

async function world(teaching, groups, day, ls) {
  const store = Object.assign({ [KEY]: JSON.stringify({ v: 1, name: 'T', grades: ['G4'], groups }) }, ls || {}), L = {};
  const w = { console, setTimeout, clearTimeout, Promise, JSON, Math, Date, Object, Array, String, Number, RegExp, Error, isNaN, parseInt, parseFloat, encodeURIComponent, decodeURIComponent, escape, unescape, URL,
    btoa: s => Buffer.from(s, 'binary').toString('base64'), atob: s => Buffer.from(s, 'base64').toString('binary'), Event: function (t) { this.type = t; }, CustomEvent: function (t) { this.type = t; },
    localStorage: { getItem: k => (k in store ? store[k] : null), setItem: (k, v) => { store[k] = String(v); }, removeItem: k => { delete store[k]; } },
    addEventListener: (t, f) => (L[t] = L[t] || []).push(f), removeEventListener() {}, dispatchEvent: e => (L[e.type] || []).forEach(f => f(e)), location: { hash: '', origin: 'http://x', pathname: '/', search: '', href: 'http://x/' }, history: { replaceState() {} },
    fetch: async u => { const f = R + String(u).split('?')[0]; return fs.existsSync(f) ? { ok: true, json: async () => JSON.parse(fs.readFileSync(f, 'utf8')), text: async () => fs.readFileSync(f, 'utf8') } : { ok: false, json: async () => ({}), text: async () => '' }; },
    document: { currentScript: { src: 'http://x/lessons/tests/assess.js' }, scripts: [], readyState: 'complete', body: null, head: { appendChild() {} }, getElementById: () => ({}), querySelector: () => null, querySelectorAll: () => [], addEventListener() {}, documentElement: { classList: { contains: () => false } }, createElement: () => ({ dataset: {}, style: {}, setAttribute() {}, appendChild() {} }) } };
  w.window = w; w.self = w; w.AWSAJ_TODAY = day || DAY; vm.createContext(w);
  for (const f of ['home/when.js', 'home/calendar.js', 'lessons/tests/assess.js', 'lessons/player/catchstore.js', 'home/nextstep.js'].concat(teaching ? ['home/teaching.js'] : [])) vm.runInContext(fs.readFileSync(R + f, 'utf8'), w, { filename: f });
  if (teaching) { w.PACING = { weekDates: w.AWSAJ_CAL.weekDates }; w.React = { createElement() {} }; ok(!!w.AwsajTeaching && !!w.AwsajTeaching.store, 'My Teaching is loaded'); }
  const N = w.AwsajNext, X = await N.load(''), G = id => N.groupNow(id || 'g1');
  return { w, N, X, G, store, saved: () => JSON.parse(store[KEY]).groups.find(g => g.id === 'g1'), step: id => N.now(G(id), X), html: (pk, id) => N.cardHtml(G(id), N.now(G(id), X), X, {}, pk), act: (k, v, id) => N.act(G(id), N.now(G(id), X), k, v), note: id => N.noteHtml(G(id), X, { flat: true }),
    // teach (or pass) lessons until the step is something else; the titles
    teach: (stop) => { const T = []; for (let i = 0; i < 400; i++) { const r = N.now(G(), X); if (r.kind !== 'lesson' || (stop && stop(r))) return T; T.push(r); N.act(G(), r, N.wayOf(G()) === 'catch' && !r.extra ? 'pass' : 'taught'); } return T; } };
}
const g0 = o => Object.assign({ id: 'g1', name: 'Lions', color: '#E86A5C', path: 'iv', grade: '', pace: 'Standard', strand: FR, start: 'G1', follow: 'G4', since: DAY, dom: '', marks: {}, given: {}, moved: {}, keep: {}, stop: {}, ok: {}, was: [] }, o);
const tigers = { id: 'g2', name: 'Tigers', color: '#1F4E8C', path: 'grade', grade: 'G4', pace: 'Priority', strand: '', start: '', follow: '', since: '2026-09-06', dom: '', marks: {}, given: {}, moved: {}, keep: {}, stop: {}, ok: {} };
const plain = h => h.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ');

async function walk(teaching) {
  const at = teaching ? 'My Teaching: ' : 'strand page: ', W = await world(teaching, [g0(), tigers]), S = W.w.AwsajWhen;
  // find a day in a Grade 4 domain with a retest still to come: today is in the school break
  let r = W.step(); eq(r.kind, 'start', at + 'first the strand assessment'); ok(S.isSchool(r.date) && r.date > DAY, at + 'Form A is on a school day after the break: ' + r.date); ok(!r.late, at + 'and it is not late');
  W.act('given'); r = W.step(); eq(r.kind, 'place', at + 'after the first Form A the start grade is asked'); eq(r.set, false, at + 'and My Teaching knows it is not chosen');
  let h = W.html(); ok(/Choose the start grade/.test(h) && !/data-ns-do="place"/.test(h) && !/aria-pressed="true"/.test(h), at + 'no grade is marked before a tap'); ok(!/>Grade 5</.test(h), at + 'no grade above its own');
  h = W.html({ g: 'G1' }); ok(plain(h).includes('Grade 1 is 3 grades behind Grade 4. The Short path fits best. You can change it.'), at + '3 grades behind: Short path'); ok(/data-ns-val="G1 short"/.test(h) && h.includes('Start: Grade 1, Short path'), at + 'the start button');
  ok(/Short path<\/b><em>Suggested/.test(h) && (h.match(/Suggested/g) || []).length === 1, at + 'one Suggested tag'); ok(['Short version of each lesson, about 15 minutes. For 1 or 2 grades behind.', 'Whole lessons, key ones only. For 3 or more grades behind.', 'Every lesson. After a step check that is not passed yet.'].every(t => h.includes(t)), at + 'the three paths in words');
  ok(plain(W.html({ g: 'G2' })).includes('Grade 2 is 2 grades behind Grade 4. The Catch-up path fits best.') && plain(W.html({ g: 'G3' })).includes('Grade 3 is 1 grade behind Grade 4. The Catch-up'), at + '1 or 2 grades behind: Catch-up path'); ok(plain(W.html({ g: 'G4' })).includes('Grade 4 is the group\u2019s own grade . The Catch-up path') || plain(W.html({ g: 'G4' })).includes('own grade. The Catch-up path'), at + 'its own grade: Catch-up path');
  ok(W.html({ g: 'G1', way: 'catch' }).includes('Start: Grade 1, Catch-up path'), at + 'the teacher can change the path');
  W.act('place', 'G1 short'); eq(W.saved().way + ' ' + W.saved().start, 'short G1', at + 'saved'); r = W.step(); eq(r.kind, 'lesson', at + 'then the lessons'); ok(/^Short path · Grade 1, lesson 1 of \d+$/.test(r.why), at + r.why);

  // the end of Grade 1: the check has to be passed
  W.teach(); r = W.step(); eq(r.kind + r.grade + r.req, 'checkG1true', at + 'the required step check'); eq(r.why, 'This group started 3 grades behind. It passes the check before it moves up to Grade 2.', at + 'its words'); h = W.html();
  ok(/data-ns-do="ckpass"/.test(h) && /data-ns-do="cknot"/.test(h) && !/data-ns-do="skip"/.test(h) && /REQUIRED|Required/.test(h), at + 'Passed and Not yet, no Skip'); ok(/after-a|post(?!-b|_B|-form-b)/i.test(h), at + 'the paper is Form A'); const formA = (h.match(/class="p" href="([^"]+)"/) || [])[1];
  if (teaching) ok(!W.N.rowsOf(W.G(), W.step()).some(x => x.L.grade === 'G2'), at + 'no Grade 2 lessons in the week before the check is passed');
  const full = W.X.pw.strands.find(s => s.id === FR).rungs.find(x => x.grade === 'G1').steps, n = full.length - full.filter(x => x.short).length;
  W.act('cknot'); r = W.step(); ok(r.extra && r.why === `Full path for Grade 1. These are the ${n} lessons the group has not had. Then give the step check again (Form B). When it is passed, the group goes back to the Short path.`, at + r.why); ok(/data-ns-way/.test(W.html()), at + 'the path menu is still there');
  eq(W.saved().way, 'short', at + 'the path stays the Short path'); eq(W.teach().length, n, at + 'the lessons it has not had'); r = W.step(); eq(r.title, 'Give the step check again: Grade 1 (Form B)', at + 'the check again'); const formB = (W.html().match(/class="p" href="([^"]+)"/) || [])[1]; ok(formA && formB && formA !== formB, at + 'another paper: ' + formA + ' ' + formB);
  W.act('cknot'); r = W.step(); eq(r.kind, 'reteach', at + 'no lessons left: teach again'); W.act('ready'); eq(W.step().kind + W.step().form, 'checkA', at + 'then the check, Form A'); W.act('ckpass'); r = W.step();
  ok(/^Grade 1 is passed\. Short path · Grade 2, lesson 1 of \d+$/.test(r.why), at + r.why); if (teaching) { const c = W.w.AwsajTeaching.store; c.replace(JSON.parse(JSON.stringify(c.get()))); eq(W.step().key, r.key, at + 'the same after it is saved and read again'); eq(W.saved().chk['post:' + FR + ':G1'][0], 2, at + 'the count is kept'); }
  // a skipped lesson comes back after Not yet; a change of path in the middle works
  W.act('skipped'); const sk = r.key; W.act('way', 'full'); ok(/Full path · Grade 2/.test(W.step().why), at + 'the path menu works: ' + W.step().why); W.act('way', 'short'); W.teach(); eq(W.step().title, 'Give the step check: Grade 2', at + 'the next check'); W.act('cknot'); const back = W.teach(); ok(back.some(x => x.key === sk), at + 'the skipped lesson comes back'); W.act('ckpass');
  W.teach(); eq(W.step().why, 'This group started 3 grades behind. It passes the check before it moves up to Grade 4.', at + 'Grade 3'); W.act('ckpass'); const L4 = W.teach(); ok(L4.length && L4.every(x => x.lesson.grade === 'G4'), at + 'then Grade 4'); eq(W.step().why, 'This group started 3 grades behind. It passes the check before it moves to the grade level lessons.', at + 'its own grade'); W.act('ckpass');

  // its own grade is the end
  r = W.step(); eq(r.kind, 'move', at + 'the end'); eq(r.title, 'Grade 4 is done. Move to the grade level lessons', at + 'title'); ok(r.why.startsWith('Lions finished their own grade in Fractions') && r.why.endsWith('They can join the Grade 4 group now.'), at + r.why); h = W.html(); ok(h.includes('Move to the Grade 4 pathway') && h.includes('Join my group: Tigers') && h.includes('Not now'), at + 'the three buttons');
  eq(r.order.map(o => o.state).join(' '), 'done done later later', at + 'the order list'); const rd = r.order[2].date, dd = r.order[3].date; ok(S.isSchool(rd) && rd < dd && h.includes(S.nice(rd)) && h.includes(S.nice(dd)), at + 'both tests with their days ' + rd + ' ' + dd);
  W.act('stay'); r = W.step(); eq(r.kind, 'practice', at + 'Not now: practice until the retest'); W.act('unstay'); eq(W.step().kind, 'move', at + 'and the choices again'); const before = JSON.parse(W.store[KEY]);

  // the retest day: the retest comes first, even with the move on the card
  W.w.AWSAJ_TODAY = rd; eq(W.step().kind, 'retest', at + 'on its day the retest is the step'); W.w.AWSAJ_TODAY = DAY;
  W.act('move'); let g = W.saved(); eq(g.path + g.grade, 'gradeG4', at + 'moved'); ok(Object.keys(g.marks).length > 10 && g.given['post:' + FR + ':G1'] === 'g', at + 'its marks stay'); ok(!W.N.on(W.G()) && W.N.note(W.G()), at + 'the tests stay on its card');
  let t = plain(W.note()); ok(t.includes(`Strand retest (Form B) · ${S.nice(rd)}`) && t.includes(`Grade 4 domain assessment · ${S.nice(dd)}`) && (t.match(/required/gi) || []).length >= 2, at + 'Still to give: ' + t);
  ok((W.note().match(/>Paper</g) || []).length === 2, at + 'both have their paper');
  const keys = [...W.note().matchAll(/data-ns-still="([^"]+)"/g)].map(m => m[1]); W.act_ = k => W.N.act(W.G(), { kind: 'note' }, 'owed', k); W.act_(keys[0]); t = plain(W.note()); ok(!t.includes('retest') && t.includes('domain assessment'), at + 'one given: the other stays'); W.act_(keys[1]); ok(!W.N.note(W.G()), at + 'both given: nothing left');

  // join
  W.store[KEY] = JSON.stringify(before); if (teaching) W.w.AwsajTeaching.store.replace(before); W.act('join', 'g2'); g = W.saved(); eq(g.path + g.grade + g.pace + g.join, 'gradeG4Priorityg2', at + 'joined'); t = plain(W.note()); ok(t.includes('Lions joined Tigers.') && t.includes('Strand retest (Form B)') && t.includes('Grade 4 domain assessment'), at + 'the card says what happened'); ok(!plain(W.N.cardHtml ? W.note('g2') : '').includes('Still'), at + 'Tigers owes nothing');
  if (teaching) { const st = W.w.AwsajTeaching.store; ok((W.saved().was || []).length === 0 || W.saved().was[0].path === 'iv', at + 'its earlier settings'); st.setUp('T', ['G4'], [Object.assign({}, st.get().groups[0], { path: 'iv' }), st.get().groups[1]]); ok(!W.saved().still && !W.saved().join && W.N.on(W.G()), at + 'put back on Intervention in My groups: the step card again');
    st.setUp('T', ['G4'], [Object.assign({}, st.get().groups[0], { path: 'grade', grade: 'G4' }), st.get().groups[1]]); ok(W.N.stillOf(W.G()).length > 0, at + 'moved in My groups: the tests stay too'); }
}

async function more() {
  // Catch-up path, 3 behind: the check at the end of each grade; 2 behind: none
  let W = await world(false, [g0({ way: 'catch', ok: {}, given: {} })]); W.act('given'); W.act('place', 'G1 catch'); W.teach(); let r = W.step(); eq(r.kind + r.must, 'check1', 'Catch-up, 3 behind: the required check');
  const C = W.w.AwsajCatchStore, D = W.X.cu; ok(!C.now(D, FR) && /Grade 1 step check/.test(C.after(D, FR)), 'the Catch-up list says the check too: ' + C.after(D, FR));
  W.act('cknot'); r = W.step(); ok(/Grade 1 step check is not passed yet/.test(C.after(D, FR)), 'the Catch-up list after Not yet: ' + C.after(D, FR)); ok(r.extra && /^Full path for Grade 1/.test(r.why) && /back to the Catch-up path/.test(r.why), 'Catch-up, Not yet: ' + r.why); ok(/data-ns-do="taught"/.test(W.html()) && !/15 minute lesson/.test(W.html()), 'with the whole lessons'); W.teach(); W.act('ckpass'); eq(W.step().lesson.grade, 'G2', 'then Grade 2'); eq(C.now(D, FR).slug, W.step().key, 'the list is on the same lesson');
  W = await world(false, [g0()]); W.act('given'); W.act('place', 'G2 catch'); W.teach(); r = W.step(); eq(r.kind, 'move', 'Catch-up, 2 behind: no check, and it stops at Grade 4'); ok(/up to Grade 4/.test(W.w.AwsajCatchStore.after(W.X.cu, FR)), 'the list stops there too: ' + W.w.AwsajCatchStore.after(W.X.cu, FR));
  W = await world(false, [g0()]); W.act('given'); W.act('place', 'G3 short'); W.teach(); r = W.step(); eq(r.kind + !!r.must + r.req, 'checkfalsefalse', 'Short, 1 behind: the suggested check'); ok(/data-ns-do="skip"/.test(W.html()) && /data-ns-do="given"/.test(W.html()), 'with Mark given and Skip'); W.act('skip'); eq(W.step().lesson.grade, 'G4', 'it goes on');
  // Full path, 3 behind: nothing else to teach
  W = await world(false, [g0()]); W.act('given'); W.act('place', 'G1 full'); W.teach(); W.act('cknot'); r = W.step(); eq(r.kind, 'reteach', 'Full path: teach again'); W.act('ready'); eq(W.step().form, 'B', 'then Form B');
  // a strand that stops before the own grade
  W = await world(false, [g0({ strand: 'addition-subtraction', follow: 'G5', start: 'G4', way: 'catch', marks: { x: ['t', DAY] } })]); r = W.step(); if (r.kind === 'start') { W.act('given'); if (W.step().kind === 'place') W.act('place', 'G4 catch'); W.teach(); r = W.step(); eq(r.title, 'This strand is done. Move to the grade level lessons', 'the strand stops at Grade 4'); }

  // an older saved group, none of the new fields, no path chosen, in the middle of its lessons
  const pw = JSON.parse(fs.readFileSync(R + 'lessons/intervention/pathways.json', 'utf8')), ix = {}; JSON.parse(fs.readFileSync(R + 'lessons/index.json', 'utf8')).lessons.forEach(l => { ix[l.id] = l; });
  const st = pw.strands.find(s => s.id === FR).rungs.find(x => x.grade === 'G1').steps.filter(x => x.short), slug = x => ix[x.lessons[0]].path.replace(/\/+$/, '').split('/').pop(), old = g0({ since: '2026-12-13', marks: { [slug(st[0])]: ['t', '2026-12-14'] } }); delete old.was; delete old.keep; delete old.stop;
  for (const te of [false, true]) { W = await world(te, [old]); r = W.step(); eq(r.kind + ' ' + r.key, 'lesson ' + slug(st[1]), 'an older group goes on with its next lesson'); ok(r.set, 'and is not asked for a start grade again'); W.teach(); eq(W.step().kind, 'check', 'its check comes'); W.act('ckpass'); eq(W.step().lesson.grade, 'G2', 'and it goes on'); }
  const past = JSON.parse(JSON.stringify(W.saved())); past.given['post:' + FR + ':G1'] = 'x'; delete past.chk; W = await world(false, [past]); eq(W.step().lesson.grade, 'G2', 'an older group that skipped the check goes on');
  // the Intervention pathway's own dates: no grade to follow, today's end (Grade 5), no required check
  W = await world(false, [g0({ strand: 'counting-place-value', start: 'G1', since: '2026-09-06', way: 'short' })], '2026-09-07', { awsaj_setup_v2: JSON.stringify({ sched: 'pathway' }) }); W.act('given'); ok(/Choose the path/.test(W.html({ g: 'G1' })), 'own dates: no suggested path'); W.act('place', 'G1 short'); W.teach(); eq(W.step().kind + !!W.step().must, 'checkfalse', 'own dates: the suggested check'); ok(W.N.lessons(W.G(), Object.assign({ own: true }, W.X)).some(q => q.grade === 'G5'), 'own dates: to Grade 5');
  W = await world(false, [g0()]); for (const k of Object.keys(W.w.AWSAJ_CAL.grades)) for (const b of W.w.AWSAJ_CAL.grades[k]) if (b.end) ok(/class="p"/.test(W.N.cardHtml(g0({ follow: k.split('|')[0] }), { kind: 'domain', key: b.end, dom: b.end.split(':')[2], req: true, title: '', why: '', order: [] }, W.X, {})), k + ' ' + b.name + ': the domain assessment has its paper');
  // every start assessment day of every grade is a school day, whatever day the group is made
  W = await world(false, [g0()]); let bad = []; const S = W.w.AwsajWhen; for (const f of ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']) for (let d = new Date(2026, 8, 6); d < new Date(2027, 5, 20); d.setDate(d.getDate() + 1)) {
    const t = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; W.w.AWSAJ_TODAY = t; const q = W.N.plan(g0({ follow: f, start: 'PK', since: t }), Object.assign({ own: false }, W.X, { t })); if (q && q.date && q.kind !== 'wait' && t < '2027-06-10' && !S.isSchool(q.date)) bad.push(f + ' ' + t + ' ' + q.kind + ' ' + q.date); }
  ok(!bad.length, 'steps on a day with no school: ' + bad.length + ' ' + bad.slice(0, 4));
}
(async () => { await walk(false); await walk(true); await more(); console.log(`next_step_paths_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0); })().catch(e => { console.log(e); process.exit(1); });
