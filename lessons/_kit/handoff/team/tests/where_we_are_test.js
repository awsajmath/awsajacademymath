// "Where we are" on the grade level pathway follows the teacher's own pacing, and the Unit timeline opens our own domain
// assessments (Audit 4.0, 1 Jan 2027: home/when.js around(), lessons/player/seqbar.js, home/build_sequence.js).
//   python3 -m http.server PORT   (repo root)   then   NODE_PATH=$(npm root -g) node lessons/_kit/handoff/team/tests/where_we_are_test.js PORT
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../../../..'), B = `http://localhost:${process.argv[2] || 8977}`;
let pass = 0, fails = 0; const ok = (c, m) => { if (c) pass++; else { fails++; console.log('  FAIL', m); } };

// ---- the timeline: every domain assessment mark opens a PDF of this site
const S = JSON.parse(fs.readFileSync(path.join(ROOT, 'home/sequence.json'), 'utf8'));
const X = Object.values(S.paces).flatMap(p => p.items.filter(x => x.k === 'x'));
ok(X.length >= 80 && X.every(x => /^lessons\/tests\/domain-[a-z0-9]+-[a-z]+\/post\.pdf$/.test(x.h) && fs.existsSync(path.join(ROOT, x.h))), 'each domain assessment mark has our own PDF');
ok(X.every(x => x.h.includes('/domain-' + x.g.toLowerCase() + '-')), 'each domain assessment mark is of its own grade');

(async () => {
  const b = await chromium.launch();
  const flat = s => String(s).toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
  const see = async (grade, pace, slug) => {
    const c = await b.newContext({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block' });
    await c.addInitScript(([grade, pace]) => localStorage.setItem('awsaj_class', JSON.stringify({ grade, pace })), [grade, pace]);
    const p = await c.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.goto(`${B}/lessons/${slug}/?layout=aplus&bar=simple&pw=grade`);
    await p.waitForFunction(() => window.AwsajSeq && window.AwsajSeq.ready && window.AwsajWhen && window.AWSAJ_CAL, null, { timeout: 30000 });
    await p.waitForTimeout(2500);
    const r = await p.evaluate(([grade, pace, slug]) => {
      const n = AwsajWhen.around(slug, grade, pace, ''), t = s => (s ? (AwsajSeq._L.find(l => l[0] === 'lessons/' + s + '/') || [])[1] : '');
      const c = k => { const e = document.querySelector(`section[data-sec="Where we are"] .wwa-card.${k} .wwa-ttl`); return e ? e.textContent : ''; };
      return { want: n && [t(n.last), t(n.next)], got: [c('last'), c('next')] };
    }, [grade, pace, slug]);
    await c.close(); ok(!errs.length, `${slug}: no page errors ${errs[0] || ''}`);
    ok(r.want && r.want.map(flat).join('|') === r.got.map(flat).join('|'), `${grade} ${pace} ${slug}: the slide says ${r.got.join(' / ')}, the calendar ${r.want && r.want.join(' / ')}`);
  };
  // some lessons of each grade and pacing: its first, its last and one in the middle
  global.window = {}; require(path.join(ROOT, 'home/calendar.js')); const C = global.window.AWSAJ_CAL, J = [];
  Object.keys(C.grades).forEach((k, i) => { const [g, pace] = k.split('|'), L = [...new Set(C.grades[k].filter(x => x.kind === 'domain').flatMap(x => x.l.map(r => C.lk[g][r[0]])))];
    [0, Math.floor(L.length * (.3 + .1 * (i % 5))), L.length - 1].forEach(n => { if (fs.readFileSync(path.join(ROOT, 'lessons', L[n], 'index.html'), 'utf8').includes('wwa-card')) J.push([g, pace, L[n]]); }); });
  await Promise.all([1, 2, 3, 4].map(async () => { while (J.length) await see(...J.shift()); }));
  await b.close(); console.log(`where_we_are_test: ${pass} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})();
