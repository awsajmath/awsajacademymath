// Number Fluency sheet codes from before 27 Dec (ladders by the old weeks, repeated facts side by side) still make the
// sheet that was printed, so Mark with the class shows the right key. nf_oldcodes.json holds the codes and their problems as
// the site made them before the change. New codes (v3) read today's facts, and come back as the sheet they were made from.
//   node lessons/_kit/handoff/team/tests/nf_oldcodes_test.js PORT
//   ... PORT --write     writes nf_oldcodes.json (only from a site that still makes the older codes)
require('./teacher_view.js');
const { chromium } = require(['/opt/node22/lib/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } }));
const fs = require('fs'), path = require('path'), FILE = path.join(__dirname, 'nf_oldcodes.json');
const PORT = +(process.argv[2] || 8977), WRITE = process.argv.includes('--write');
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL', m); } };
// every grade and page type, one level and one mix of skills, 1 set and 3 sets, with and without the 23 and 24 Dec bits
const make = async () => {
  const NF = window.AwsajNF, out = [], one = f => f.t + '=' + f.a + (f.d || '') + (f.p ? '#' + f.p.length : ''), h = t => { let x = 7; for (const c of t) x = (x * 31 + c.charCodeAt(0)) % 4294967291; return x; };
  await new Promise(r => { if (window.AwsajNFPrint && window.AwsajNFPrint.TYPES.length > 10) return r(); let n = 3; ['nfprint.js', 'nfpages-a.js', 'nfpages-b.js'].reduce((p, f) => p.then(() => new Promise(d => { const s = document.createElement('script'); s.src = '../player/' + f; s.onload = d; document.head.appendChild(s); })), Promise.resolve()).then(r); });
  const NP = window.AwsajNFPrint; let i = 0;
  for (const g of ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']) {
    const D = await NF.loadV(g);
    for (const T of NP.TYPES) for (const L of [4, 10]) for (const [sets, fresh] of [[1, true], [3, true], [3, false]]) {
      if (!NP.fitFor(T.id, g).ok) continue; const lv = D.levels[L - 1], seed = 1000 + (i++ * 37) % 8900, small = g === 'PK' || g === 'K';
      const ps = T.id === 'sections' || i % 3 === 0 ? lv.skills.slice(0, 3).map(id => ({ g, k: 'S', id })) : [{ g, k: 'L', id: L }];
      const P = ps.map(p => p.k === 'L' ? { name: 'Level ' + p.id, level: p.id, grade: g, facts: lv.facts } : (s => ({ name: s.name, level: 0, grade: g, facts: s.facts }))(D.skills.find(s => s.id === p.id)));
      const o = { small, fresh, mix: fresh, even: !window.nfOld, count: 'fit', timer: 0, key: true, sets }, d = NP.doc(T.id, P, Object.assign({ code: seed }, o)); if (!d) continue;
      const code = NF.code(T.id, ps, o, seed);
      d.items.forEach((it, k) => out.push([sets > 1 ? code + '-' + (k + 1) : code, it.list.length, h(it.list.map(one).join('|'))]));
    }
  }
  return out;
};
(async () => {
  const b = await chromium.launch(), p = await b.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(`http://localhost:${PORT}/lessons/g1-bonds-to-10/?layout=aplus&bar=simple&nf=1`, { waitUntil: 'load' });
  await p.waitForFunction(() => window.AwsajNF && window.AwsajNF.isOpen());
  if (WRITE) { await p.evaluate(() => { window.nfOld = 1; }); const L = await p.evaluate(make); fs.writeFileSync(FILE, '[\n' + L.map(x => JSON.stringify(x)).join(',\n') + '\n]\n'); console.log(L.length + ' sheets written'); await b.close(); return; }
  const back = L => p.evaluate(async L => { const one = f => f.t + '=' + f.a + (f.d || '') + (f.p ? '#' + f.p.length : ''), h = t => { let x = 7; for (const c of t) x = (x * 31 + c.charCodeAt(0)) % 4294967291; return x; }, bad = [];
    for (const [c, n, k] of L) { const F = await window.AwsajNF.sheet(c); if (!F || F.list.length !== n || h(F.list.map(one).join('|')) !== k) bad.push(c + ' ' + (F ? F.info + ': ' + F.list.slice(0, 3).map(one).join(', ') : 'no sheet')); } return bad; }, L);
  const old = JSON.parse(fs.readFileSync(FILE, 'utf8')), b1 = await back(old);
  ok(old.length > 300 && !b1.length, `${b1.length} of ${old.length} older sheets changed: ` + b1.slice(0, 5).join(' / '));
  const now = await p.evaluate(make), b2 = await back(now);
  ok(now.length > 300 && !b2.length, `${b2.length} of ${now.length} new sheets do not come back from their code: ` + b2.slice(0, 5).join(' / '));
  ok(!now.some(x => old.some(y => y[0] === x[0])), 'a new code is never the same as an older one');
  ok(!errs.length, 'no page errors: ' + errs.slice(0, 3).join(' | '));
  await b.close(); console.log(`nf_oldcodes: ${pass} passed, ${fail} failed (${old.length} older sheets, ${now.length} new)`); process.exit(fail ? 1 : 0);
})();
