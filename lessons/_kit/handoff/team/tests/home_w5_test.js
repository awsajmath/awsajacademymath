// Home re-audit fixes (20 Dec): R04 "I will give it later" is not done (open gold ring + "To do" + "Strand assessment not given
// yet · Paper ›" on each group card and My Teaching band, cleared by Mark given or "I have given it"), R05 one 6-step Your path on
// Home and My Teaching (home/path.js), R07 Lessons cards with real counts (grade page year strip, strand page Short / Full path) and
// strand page kickers from the ladder rungs, R08 "Your class (no groups yet)" card before any group is saved.
// The day is pretended to be Sun 3 Jan 2027 (window.AWSAJ_TODAY).
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/home_w5_test.js PORT
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8841), BASE = `http://127.0.0.1:${PORT}/`;
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const DAY = '2027-01-03';
const G = (id, o) => Object.assign({ id, color: '#E86A5C', since: '2026-12-20', dom: '', marks: {}, given: {}, moved: {}, keep: {}, stop: {}, ok: {}, strand: '', start: '', follow: '' }, o);
const GROUPS = [G('gT', { name: 'Tigers', path: 'grade', grade: 'G3', pace: 'Standard' }),
  G('gF', { name: 'Falcons', color: '#1F4E8C', path: 'iv', grade: 'G3', pace: 'Standard', strand: 'multiplication-division-operations', start: 'G2', follow: 'G3' })];
const CLASS = { name: 'Test', grades: ['G3'], grade: 'G3', pace: 'Standard', iv: { strand: '', rung: '', pace: 'Standard', start: '' }, assess: { strand: true, unit: true, intervention: true, quiz: true, ccss: true }, groups: [], taught: { grade: null, iv: null }, teach: 'grade', ivg: {} };

async function ctxWith(b, groups, setup) {
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  await ctx.addInitScript(([day, st, cl, su]) => { window.AWSAJ_TODAY = day; try { if (!sessionStorage.getItem('w5Init')) { localStorage.clear(); sessionStorage.setItem('w5Init', '1'); sessionStorage.setItem('awsajSeen', '1');
    localStorage.setItem('awsaj_my_teaching_v1', JSON.stringify(st)); localStorage.setItem('awsaj_class', JSON.stringify(cl)); localStorage.setItem('awsaj_setup_v2', JSON.stringify(su));
    localStorage.setItem('awsajAssess:pace', 'Standard'); } } catch (e) { } }, [DAY, { v: 1, name: 'Test', grades: ['G3'], groups }, CLASS, setup]);
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  return ctx;
}

(async () => {
  const b = await chromium.launch(), errs = [];
  // ================= two groups, set-up step 3 answered "I will give it later"
  const ctx = await ctxWith(b, GROUPS, { s1: 1, s2: 1, sched: 'grade', a: 'later', s4: 1, chk: { 'gT|d:1|d:1': 1, 'gF|d:1|d:1': 1 } });
  const p = await ctx.newPage(); p.on('pageerror', e => errs.push(String(e)));
  await p.goto(BASE + 'index.html'); await p.waitForSelector('[data-act=opengroups]', { timeout: 30000 }); await p.click('[data-act=opengroups]'); await p.waitForSelector('[data-hm2-group="gT"]', { timeout: 30000 }); await p.waitForTimeout(800);
  const home = () => p.evaluate(() => { const one = id => { const c = document.querySelector('[data-hm2-group="' + id + '"]'); if (!c) return null; const a = c.querySelector('[data-hm2-today] a, [data-hm2-today] button');
      return { todoDot: !!c.querySelector('.hm2-dots i.todo'), tag: !!c.querySelector('[data-aw-todo-tag]'), line: (c.querySelector('[data-aw-todo-line]') || {}).textContent || '',
        paper: (c.querySelector('[data-aw-todo-paper]') || {}).href || '', ns: (c.querySelector('[data-ns-title]') || {}).textContent || '', nsPaper: (c.querySelector('.ns-3 a.p') || {}).href || '', step: (c.querySelector('.hm2-apk .gold') || {}).textContent, name: (c.querySelector('.hm2-asn') || { childNodes: [{}] }).childNodes[0].textContent,
        next: (c.querySelector('.hm2-apb small') || {}).textContent, dots: c.querySelectorAll('.hm2-dots i').length, ticks: [...c.querySelectorAll('.hm2-dots i')].map(i => i.className).join(',') }; };
    return { T: one('gT'), F: one('gF'), strip: !!document.querySelector('[data-hm2-path] .hm2-dots i.todo'), stray: /No switch to flip first/.test(document.body.innerText) }; });
  let H = await home();
  ok(H.T && H.T.todoDot && H.T.tag && H.F, 'R04 Home: step 3 is an open gold ring with "To do" on the grade level card: ' + JSON.stringify([H.T && H.T.ticks, H.F && H.F.ticks]));
  ok(H.strip, 'R04 Home: the top Your path strip shows step 3 as to do');
  ok(/Strand assessment not given yet/.test(H.T.line) && /Paper/.test(H.T.line) && /\.pdf$/i.test(H.T.paper), 'R04 Home: Tigers card line "Strand assessment not given yet · Paper ›" opens a PDF: ' + H.T.line + ' ' + H.T.paper);
  ok(/^Give the strand assessment \(Form A\)/.test(H.F.ns) && /\.pdf$/i.test(H.F.nsPaper), 'audit #42: the Intervention card says the one next step, Form A, with its Paper: ' + H.F.ns + ' ' + H.F.nsPaper);
  ok(H.T.dots === 6 && H.T.step === 'Step 5 of 6', 'R05 Home: 6 dots, Step 5 of 6: ' + H.T.dots + ' ' + H.T.step);
  ok(!H.stray, 'R07: the stray line "Pick a grade or a strand. No switch to flip first." is gone');

  // the set-up's path bar at step 4: step 3 is "Later · To do", not a tick
  await p.click('[data-act=mygroups]'); await p.waitForSelector('[data-hm2-setup="4"]', { timeout: 10000 });
  const SU = await p.evaluate(() => { const li = document.querySelectorAll('.hm2-pathbar li')[2]; return { cls: li.className, t: li.textContent }; });
  ok(SU.cls === 'todo' && /Later · To do/.test(SU.t) && !/✓/.test(SU.t), 'R04 set-up: step 3 is an open ring "Later · To do": ' + JSON.stringify(SU));
  await p.click('[data-hm2-close]'); await p.waitForTimeout(300);

  // My Teaching: the same path (R05) and the same line (R04)
  await p.click('[data-nav=track]'); await p.waitForSelector('[data-mt-group="gT"] [data-mt-path]', { timeout: 20000 }); await p.waitForTimeout(600);
  const mt = () => p.evaluate(() => { const c = document.querySelector('[data-mt-group="gT"]'); const pa = c && c.querySelector('[data-mt-path]');
    return pa ? { step: pa.querySelector('.hm2-apk .gold').textContent, dots: pa.querySelectorAll('.hm2-dots i').length, name: pa.querySelector('.hm2-asn').childNodes[0].textContent, next: (pa.querySelector('.hm2-apb small') || {}).textContent,
      todo: !!pa.querySelector('.hm2-dots i.todo'), line: (c.querySelector('[data-mt-todo]') || {}).textContent || '', paper: (c.querySelector('[data-mt-todo] a') || {}).href || '', old: !!c.querySelector('.mt-dots') } : null; });
  let M = await mt();
  ok(M && M.step === H.T.step && M.dots === 6 && M.name === H.T.name && M.next === H.T.next && !M.old, 'R05 My Teaching: the same 6-step path as Home (' + JSON.stringify(M) + ' vs ' + JSON.stringify([H.T.step, H.T.name, H.T.next]) + ')');
  ok(M && M.todo && /Strand assessment not given yet/.test(M.line) && M.paper === H.T.paper, 'R04 My Teaching: step 3 to do + the same line and Paper: ' + (M && M.line));
  // Mark given (Tigers' strand assessment) clears Tigers only
  const key = await p.evaluate(async () => { const D = await AwsajProgressPage.loadAll(), T = AwsajTeaching, g = T.store.get().groups.find(x => x.id === 'gT'), A = T.assess(T.view(g, D), D);
    const x = A.all.find(y => y.kind === 'strand' && !y.nb); T.store.give('gT', x.key, 'g'); return x.key; });
  await p.waitForTimeout(600); M = await mt();
  ok(M && !M.todo && !M.line, 'R04: Mark given on ' + key + ' clears the Tigers band');
  await p.click('[data-nav=home]'); await p.click('[data-act=opengroups]'); await p.waitForSelector('[data-hm2-group="gT"]', { timeout: 20000 }); await p.waitForTimeout(600);
  H = await home();
  ok(!H.T.todoDot && !H.T.line && /Form A/.test(H.F.ns), 'R04 Home: Tigers cleared, Falcons still to do');
  // "I have given it" clears every group
  await p.evaluate(() => { const s = JSON.parse(localStorage.getItem('awsaj_setup_v2')); s.a = 'given'; localStorage.setItem('awsaj_setup_v2', JSON.stringify(s)); window.dispatchEvent(new Event('awsaj-setup2')); });
  await p.waitForTimeout(500); H = await home();
  ok(!/Form A/.test(H.F.ns) && !H.strip, 'R04: "I have given it" clears every group card and the strip');
  ok(H.T.ticks.split(',')[2] === 'done', 'R04: step 3 is a black tick once given: ' + H.T.ticks);

  // ================= R07 counts
  await p.click('[data-act=homeback]'); await p.waitForSelector('#maStrands [data-strand]');
  const R7 = await p.evaluate(() => ({ tiles: [...document.querySelectorAll('[data-tile]')].map(e => [e.dataset.tile, e.textContent, getComputedStyle(e).color, +(e.querySelector('[data-tile-count]') || {}).dataset?.tileCount]),
    strands: [...document.querySelectorAll('[data-strand]')].map(e => [e.dataset.strand, (e.querySelector('[data-strand-count]') || {}).textContent || '', getComputedStyle(e).color]) }));
  ok(R7.tiles.length === 7 && R7.tiles.every(t => !/WR /.test(t[1]) && /\d+ lessons( this year)? · \d+ (domain|block)s?/.test(t[1])), 'R07 grade cards say "N lessons · N domains", no "WR Year": ' + R7.tiles.map(t => t[1]).join(' | '));
  ok(R7.tiles.every(t => t[2] === 'rgb(26, 22, 20)') && R7.strands.every(s => s[2] === 'rgb(26, 22, 20)'), 'R07 dark text on every card');
  // the strand cards and the strand pages must say the same (the numbers move when a lesson is added, so none is written here)
  const want = Object.fromEntries(R7.strands.map(s => { const m = /^Short path (\d+) · Full path (\d+)$/.exec(s[1]); return [s[0], m ? [+m[1], +m[2]] : [0, 0]]; }));
  ok(R7.strands.length === 8 && R7.strands.every(s => want[s[0]][0] > 10 && want[s[0]][1] >= want[s[0]][0]), 'R07 strand cards "Short path N · Full path N": ' + R7.strands.map(s => s[1]).join(' | '));
  // the G3 card's count = the grade page's year strip total
  const g3 = R7.tiles.find(t => t[0] === 'G3')[3];
  await p.click('[data-tile=G3]'); await p.waitForSelector('.pc-rw.do [data-unit] small', { timeout: 20000 }); await p.waitForTimeout(500);
  const strip = await p.evaluate(() => [...document.querySelectorAll('.pc-rw.do [data-unit] small')].reduce((a, e) => a + (+(/(\d+) lessons?/.exec(e.textContent) || [0, 0])[1]), 0));
  ok(g3 === strip && g3 > 0, 'R07 the Grade 3 card count = the grade page year strip total: ' + g3 + ' vs ' + strip);
  // strand pages: Short / Full counts and the kicker from the rungs
  const sp = await b.newPage();
  for (const [sl, span] of [['multiplication-division-operations', 'PK4 to Grade 5'], ['addition-subtraction', 'PK4 to Grade 4'], ['fractions-decimals-percentages', 'PK4 to Grade 5'], ['statistics-data', 'PK4 to Grade 5']]) {
    await sp.goto(BASE + 'lessons/intervention/' + sl + '/'); await sp.waitForSelector('[data-pw-span]', { timeout: 20000 });
    const S = await sp.evaluate(() => ({ k: document.querySelector('[data-pw-span]').textContent, v: [...document.querySelectorAll('.pw-views button span')].map(e => +(/\d+/.exec(e.textContent) || [0])[0]) }));
    ok(S.k === 'Intervention pathway · ' + span, 'R07 strand page kicker ' + sl + ': ' + S.k);
    ok(S.v.slice(-2)[0] === want[sl][0] && S.v.slice(-2)[1] === want[sl][1], 'R07 strand page Short / Full = the Home card for ' + sl + ': ' + S.v.join('/'));
  }
  await sp.close(); await ctx.close();

  // ================= R08: no groups yet
  const c2 = await ctxWith(b, [], { s1: 1, s2: 1, sched: 'grade', a: 'later' });
  const q = await c2.newPage(); q.on('pageerror', e => errs.push(String(e)));
  await q.goto(BASE + 'index.html'); await q.waitForSelector('[data-act=opengroups]', { timeout: 30000 }); await q.click('[data-act=opengroups]'); await q.waitForSelector('[data-hm2-class]', { timeout: 30000 }); await q.waitForTimeout(800);
  const C = await q.evaluate(() => { const c = document.querySelector('[data-hm2-class]');
    return { head: (document.querySelector('#hm2Groups h2') || {}).textContent, name: c.querySelector('.hm2-ah b').textContent, today: !!document.getElementById('maToday'),
      step: c.querySelector('.hm2-apk .gold').textContent, todo: !!c.querySelector('.hm2-dots i.todo'), lesson: (c.querySelector('[data-hm2-lesson]') || {}).textContent || '',
      btns: [...c.querySelectorAll('[data-hm2-today] a, [data-hm2-today] button')].map(e => e.textContent.trim()), req: c.querySelectorAll('[data-hm2-up] [data-aw-req]').length, req1: (c.querySelector('[data-hm2-up] [data-aw-req]') || {}).dataset, sug: c.querySelectorAll('[data-hm2-up] [data-aw-sug] [data-aw-req="0"]').length,
      pack: !!c.querySelector('[data-hm2-pack] summary'), mk: !!c.querySelector('[data-act=makegroups]'), slot: !!document.querySelector('[data-hm2-slot]') }; });
  ok(C.head === 'Your class' && C.name === 'Your class (no groups yet)' && !C.today, 'R08 + S06: "Your class" with "Your class (no groups yet)", no old Today card: ' + JSON.stringify([C.head, C.name, C.today]));
  ok(C.step === 'Step 4 of 6' && C.todo, 'R08: the class card has Your path (step 4 of 6, step 3 to do)');
  ok(C.lesson && C.btns.some(t => /PDF/.test(t)) && C.btns.some(t => /Slides/.test(t)), 'R08: next lesson with PDF and Slides: ' + C.lesson + ' ' + C.btns.join(','));
  ok(C.req >= 1 && C.req === 1 + C.sug && C.req1 && C.req1.awReq === '1', 'R08 + S02: Upcoming assessment with its tag, the REQUIRED one on top (and at most the suggested line under it): ' + C.req + '/' + C.sug);
  ok(C.pack && C.mk && C.slot, 'R08: Print today\'s pack (folded), Make groups button and the empty slot');
  await q.click('[data-hm2-pack] summary'); await q.waitForTimeout(300);
  ok(await q.evaluate(() => !!document.querySelector('[data-hm2-pack] [data-act=printpack]')), 'R08: Print today\'s pack opens on the card');
  await q.click('[data-act=makegroups]'); await q.waitForSelector('[data-hm2-setup="4"]', { timeout: 10000 });
  ok(true, 'R08: Make groups opens set-up step 4');
  await c2.close();

  ok(!errs.length, 'no page errors: ' + errs.join(' | ').slice(0, 300));
  console.log(`home_w5: ${passes} passed, ${fails} failed`);
  await b.close(); process.exit(fails ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
