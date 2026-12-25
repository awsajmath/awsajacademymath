// Number Fluency on paper for the curriculum hub backup: one PDF for each skill, 5 different practice pages, then their answer keys.
//   python3 -m http.server PORT (repo root)   then   node lessons/_kit/hub_fluency.js PORT OUTDIR [grade ...]
// OUTDIR/fluency/<skill id>.pdf
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [port, out, ...gr] = process.argv.slice(2), dir = path.join(out, 'fluency'), ROOT = path.resolve(__dirname, '../..');
const GRADES = gr.length ? gr : ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'];
(async () => {
  fs.mkdirSync(dir, { recursive: true });
  const b = await chromium.launch(); let bad = 0, made = 0;
  await Promise.all([0, 1, 2].map(async w => {
    const p = await b.newPage(), q = await b.newPage();
    // a page with the sheet maker and all its page types (nfpages-*.js), nothing else
    await p.goto(`http://127.0.0.1:${port}/lessons/index.json`);
    for (const f of ['nfprint', 'nfpages-a', 'nfpages-b', 'nfpages-c']) await p.addScriptTag({ path: path.join(ROOT, 'lessons/player', f + '.js') });
    for (const g of GRADES) {
      const D = JSON.parse(fs.readFileSync(path.join(ROOT, `lessons/player/fluency/${g}.json`), 'utf8')).skills;
      for (let i = w; i < D.length; i += 3) {
        const s = D[i], r = await p.evaluate(([s, g]) => {
          const pick = Object.assign({ grade: g }, s), d = AwsajNFPrint.doc('across', [pick], { key: true, keys: 'end', sets: 5, code: 1000, fresh: true, mix: true, small: g === 'PK' || g === 'K', fonts: new URL('/lessons/player/fonts/', location.href).href });
          return d && d.html;
        }, [s, g]);
        if (!r) { bad++; console.log('FAIL', g, s.id, 'no page'); continue; }
        await q.goto(`http://127.0.0.1:${port}/lessons/player/`).catch(() => { });
        await q.setContent(r, { waitUntil: 'load' }); await q.evaluate(() => document.fonts.ready);
        await q.pdf({ path: `${dir}/${s.id}.pdf`, preferCSSPageSize: true, printBackground: true }); made++;
      }
    }
  }));
  await b.close(); console.log(made, 'skills made,', bad, 'failed'); process.exit(bad ? 1 : 0);
})();
