// Number Fluency facts on the board (audit 22 Dec, group n1): for every fact of the 7 grades
//   - the Class echo ends at the answer and has no chunk over 7 words; no echo reads a dirham answer as riyals
//   - no strategy is empty ("Start with the biggest note: .") and a half past clock is not "just past the hour"
// and for every page type: the sheet code brings back the same problems, and "Mark a sheet, The sheet (PDF)" has one box for each
// problem, whose key box holds that problem's answer (it had none for cards, ladder, half pages and chains, and the wrong pages for
// the 2-page practice).
//   node lessons/_kit/handoff/team/tests/nf_facts_test.js PORT
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../../../..'), B = `http://localhost:${+(process.argv[2] || 8977)}`;
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1366, height: 800 } }), errs = []; p.on('pageerror', e => errs.push(e.message));
  // the tool's own functions, for this test only
  await p.route('**/player/numfluency.js*', r => r.fulfill({ contentType: 'text/javascript', body: fs.readFileSync(path.join(ROOT, 'lessons/player/numfluency.js'), 'utf8')
    .replace('window.AwsajNF = { open,', 'window.__nf={support,echoOf,encCode,findSheet,NPload,pool,loadV,PP,pOpt,pgCells,SET,get MK(){return MK},set picks(v){picks=v}};window.AwsajNF = { open,') }));
  await p.goto(`${B}/lessons/g3-multiply-by-10/index.html?layout=aplus&bar=simple`); await p.waitForFunction(() => window.__nf, null, { timeout: 30000 });
  await p.evaluate(() => window.AwsajNF.open('pick')); await p.waitForTimeout(400);
  for (const g of ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']) {
    const r = await p.evaluate(async g => {
      const X = window.__nf, D = await X.loadV(g), out = { n: 0, echo: [], words: [], money: [], strat: [], sheets: 0, code: [], look: [] }, nm = x => String(x).replace(/<[^>]+>/g, '').replace(/[\s,.]/g, '');
      const seen = new Set();
      for (const f of D.skills.flatMap(s => s.facts).concat(D.levels.flatMap(l => l.facts))) {
        const k = JSON.stringify([f.t, f.a, f.p, f.d, f.g, f.f, f.x]); if (seen.has(k)) continue; seen.add(k); out.n++;
        const e = X.echoOf(f).replace(/<[^>]+>/g, ''), s = X.support(f), st = s && s.strat || '', sx = String(st).replace(/<[^>]+>/g, '');
        const whole = /1 whole = |make 1 (whole|half)|make □ half|has □ equal/.test(f.t);
        const sign = { '<': 'less than', '>': 'greater than', '=': 'equal' }[f.a];
        if (sign ? !e.includes(sign) : !whole && !nm(e).includes(nm(f.a)) && !(f.t.includes('□/') && nm(e).includes(nm(f.a)))) out.echo.push([f.t, f.a, e]);
        if (e.split('/ ').some(c => c.trim().split(/\s+/).length > 7)) out.words.push(e);
        if (f.g && f.g.k === 'money' && /dirham/i.test(f.t) && /QR/.test(e)) out.money.push([f.t, f.a, e]);
        if (/: \.|: ,|undefined|NaN/.test(sx) || (f.g && /:30$/.test(f.a) && /just past/.test(sx))) out.strat.push([f.t, f.a, sx]);
      }
      await new Promise(r => X.NPload(r));
      for (const T of window.AwsajNFPrint.TYPES) for (const ps of [2, 9, 16].map(l => [{ g, k: 'L', id: l }])) {
        X.picks = ps; Object.assign(X.SET, { pcount: 20, ptimer: 0, psets: 2, pkeys: 'each', psec: 'skill', ptype: T.id });
        const o = X.pOpt(), code = X.encCode(T.id, ps, o, 4321); o.code = 4321; o.codeStr = code;
        const doc = window.AwsajNFPrint.doc(T.id, X.PP(T.id), o); if (!doc) continue;
        for (const s of [1, 2]) {
          out.sheets++; const it = doc.items[s - 1]; await X.findSheet(it.code); const F = X.MK.found, j = l => JSON.stringify(l.map(f => [f.t, f.a, f.p, f.d]));
          if (!F || j(F.list) !== j(it.list)) { out.code.push(it.code); continue; }
          if (!F.page.ok) { if (T.id !== 'steppr') out.look.push([T.id, it.code]); continue; }
          const q = h => X.pgCells(new DOMParser().parseFromString(h, 'text/html'), F.list.length) || [], c = q(F.page.sheet), kc = q(F.page.key);
          if (!c.length || c.length !== kc.length || kc.some((e, i) => { const f = F.list[i % F.list.length], t = nm(e.textContent); return !t.includes(nm(f.a)) && !t.includes(nm(f.a).replace(/[/:]/g, '')); })) out.look.push([T.id, it.code, c.length, kc.length]);
        }
      }
      return out;
    }, g);
    for (const [k, m] of [['echo', 'the Class echo has the answer'], ['words', 'echo chunks of 7 words or fewer'], ['money', 'dirhams are not read as riyals'], ['strat', 'every strategy is whole and true'], ['code', 'a code brings back the same problems'], ['look', 'the sheet on the board has a box and a key for each problem']])
      ok(!r[k].length, `${g}: ${m}; ${r[k].length} not, such as ${JSON.stringify(r[k].slice(0, 2))}`);
    ok(r.n > 200 && r.sheets > 20, `${g}: ${r.n} facts and ${r.sheets} sheets looked at`);
  }
  ok(!errs.length, 'no page errors ' + errs.slice(0, 2));
  await b.close(); console.log(`nf_facts: ${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})();
