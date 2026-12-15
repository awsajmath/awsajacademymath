// Paper cut-outs for the Google Forms (Tim, 29 Nov: "each assessment needs a cut out of the actual paper problem attached to its problem").
// For every test in lessons/tests/*/items.json, opens the student paper page (never the key), finds each question by its printed
// number, and saves a picture of exactly that question as it is on paper: number, words, picture and answer space.
// Writes lessons/tests/<test>/paper/<item id>.png and a map of them; paper_cutouts.py runs this and puts each path on its item.
// Run after the tests are rendered:  python3 lessons/_kit/paper_cutouts.py 8977 [folder ...]  (needs a server on that port;
// with port 'disk' the files are served from disk through Playwright, no server)
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '..', 'tests'), PORT = process.argv[2] || '8977';
const only = process.argv.slice(3);

function groups(d) {            // [{file, items}] : which paper page each list of items is printed on
  const out = [];
  if (d.forms && !d.versions) for (const [f, F] of Object.entries(d.forms)) out.push({ file: `${f}.html`, items: (F.sections || []).flatMap(s => s.items || []).concat(F.items || []) });
  for (const [v, V] of Object.entries(d.versions || {})) for (const [pp, P] of Object.entries(V.forms || {})) out.push({ file: `${v}-${pp}.html`,
    items: (pp === 'pre' && d.part1 && P.part1_items ? d.part1.items : []).concat(P.items || []) });   // unit PRE forms: Part 1 first
  return out;
}

(async () => {
  const b = await chromium.launch(), pg = await (await b.newContext({ viewport: { width: 1000, height: 1400 }, deviceScaleFactor: 2 })).newPage();
  if (PORT === 'disk') {          // no local server: serve the repo's files from disk (paper_cutouts.py disk [folder ...])
    const REPO = path.resolve(ROOT, '..', '..');
    await pg.route('**/*', r => {
      const u = new URL(r.request().url());
      if (u.hostname !== 'localhost') return r.fulfill({ status: 204, body: '' });
      let f = path.join(REPO, decodeURIComponent(u.pathname)); if (f.endsWith('/')) f += 'index.html';
      return fs.existsSync(f) ? r.fulfill({ path: f }) : r.fulfill({ status: 404, body: '' });
    });
  }
  const errs = []; const cut = {}; let nIt = 0, nOk = 0, nTests = 0;
  const dirs = fs.readdirSync(ROOT).filter(x => fs.existsSync(path.join(ROOT, x, 'items.json')) && (!only.length || only.includes(x))).sort();
  for (const t of dirs) {
    const jf = path.join(ROOT, t, 'items.json'), d = JSON.parse(fs.readFileSync(jf, 'utf8'));
    const od = path.join(ROOT, t, 'paper'); fs.rmSync(od, { recursive: true, force: true }); fs.mkdirSync(od, { recursive: true });
    for (const g of groups(d)) {
      if (!g.items.length) continue;
      if (!fs.existsSync(path.join(ROOT, t, g.file))) { errs.push(`${t}: no paper page ${g.file}`); continue; }
      nTests++;
      await pg.goto(`http://localhost${PORT === 'disk' ? '' : ':' + PORT}/lessons/tests/${t}/${g.file}`, { waitUntil: 'networkidle' });
      await pg.evaluate(() => document.fonts && document.fonts.ready);
      // mark each question's own box: its cell when the cell holds only this question, else the question's parent
      const nums = await pg.evaluate(() => {
        const r = [];
        document.querySelectorAll('.num').forEach(num => {      // every printed question number (.qh heads and the calculation-grid .cband)
          const n = num.textContent, qh = num.closest('.qh, .cband') || num;
          let el = num.closest('[data-q], .cell');
          if (!el || el.querySelectorAll('.num').length !== 1) el = qh.parentElement;
          el.setAttribute('data-cut', String(n).trim()); r.push(String(n).trim());
        });
        return r;
      });
      // strand assessments number each grade section from 1, but the paper numbers straight through: use the place on paper
      const seq = nums.length === g.items.length;
      for (const [i, it] of g.items.entries()) {
        nIt++;
        const n = seq ? nums[i] : String(it.n), el = await pg.$(`[data-cut="${n}"]`);
        if (!el || nums.filter(x => x === n).length !== 1) { errs.push(`${t}/${g.file}: question ${n} (${it.id}) not found once on paper`); continue; }
        const f = path.join(od, `${it.id}.png`);
        await el.screenshot({ path: f });
        (cut[t] = cut[t] || {})[it.id] = `/lessons/tests/${t}/paper/${it.id}.png`; nOk++;
      }
    }
  }
  await b.close();
  fs.writeFileSync(process.env.CUT_MAP || path.join(ROOT, '..', '_kit', '.paper_cut_map.json'), JSON.stringify(cut));
  console.log(JSON.stringify({ folders: dirs.length, pages: nTests, items: nIt, cut: nOk, problems: errs.length }));
  errs.slice(0, 40).forEach(e => console.log('PROBLEM', e));
  process.exit(errs.length ? 1 : 0);
})();
