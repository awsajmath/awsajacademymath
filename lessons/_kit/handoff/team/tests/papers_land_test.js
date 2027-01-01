// The warm-up and homework papers landed in lessons/papers/<lesson>/ (land_papers.py): every paper opens in the paper
// player with one slide per question, the key has Show steps, the printable paper fits its pages, parts.json matches,
// and the deck carries LESSON.partsNav for the part bar. No console errors.
//   python3 -m http.server PORT (repo root)   then   node lessons/_kit/handoff/team/tests/papers_land_test.js PORT [--all]
// Default: every parts.json and its counts, plus 30 papers opened (spread over the grades); --all opens all of them.
require('./teacher_view.js');
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8982), ALL = process.argv.includes('--all');
const BASE = `http://127.0.0.1:${PORT}/`, ROOT = path.resolve(__dirname, '../../../../..');
let passes = 0, fails = 0;
const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
const nItems = d => (d.sections || [{ items: d.items || [] }]).reduce((a, s) => a + (s.items || []).length, 0);
(async () => {
  const dir = path.join(ROOT, 'lessons/papers'), slugs = fs.readdirSync(dir).filter(x => x !== 'fluency' && !/-mixed-review-\d+$/.test(x) && fs.statSync(path.join(dir, x)).isDirectory()); // fluency/: the grade ladders (warmups-all), not a lesson; a mixed review day has no warm-up or homework paper
  const papers = [];
  for (const s of slugs) {
    // every lesson folder in lessons/papers has a parts.json (an Exit-only lesson too: land_papers.py --parts-only writes it)
    const pj = path.join(dir, s, 'parts.json'); if (!fs.existsSync(pj)) { ok(false, `${s}: has a parts.json (run land_papers.py --parts-only)`); continue; }
    const P = JSON.parse(fs.readFileSync(pj, 'utf8'));
    ok(P.format === 'awsaj-parts/1' && P.lesson === s && fs.existsSync(path.join(ROOT, 'lessons', s, 'index.html')), `${s}: parts.json names its lesson`);
    for (const pt of P.parts) for (const [lv, f] of Object.entries(pt.levels)) {
      const d = JSON.parse(fs.readFileSync(path.join(ROOT, f), 'utf8'));
      ok(d.format === 'awsaj-paper/1' && !d.paper.html && !d.paper.pdf, `${f}: awsaj-paper/1, no HTML or PDF named`);
      if (lv === Object.keys(pt.levels)[0]) ok(pt.slides === nItems(d) + 1, `${f}: parts.json slides ${pt.slides} = questions + 1 (${nItems(d) + 1})`);
      papers.push({ f, n: nItems(d), s });
    }
  }
  ok(slugs.length >= 100 && papers.length >= 400, `${slugs.length} lessons, ${papers.length} papers`);
  const pick = ALL ? papers : papers.filter((_, i) => i % Math.max(1, Math.floor(papers.length / 30)) === 0);
  const b = await chromium.launch();
  for (const [i, P] of pick.entries()) {
    const key = i % 2 === 1;
    const ctx = await b.newContext({ viewport: { width: 1366, height: 768 } }), p = await ctx.newPage(), errs = [];
    p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    p.on('response', r => { if (r.status() >= 400) errs.push(r.status() + ' ' + r.url()); });
    await p.goto(BASE + `lessons/paper/?src=${P.f}&back=lessons/${P.s}/${key ? '&view=key' : ''}&layout=aplus`);
    await p.waitForFunction(() => window.AwsajPaper && window.AwsajNav, null, { timeout: 15000 }).catch(() => { });
    const r = await p.evaluate(() => ({ q: document.querySelectorAll('#stage section[data-sec="Question"]').length, kp: document.querySelectorAll('#stage .pp-kp').length,
      nav: (window.LESSON.partsNav || []).map(x => x.key + (x.current ? '*' : '')).join(','), sheet: window.LESSON.sheetHtml || '' }));
    ok(r.q === P.n && (key ? r.kp === P.n : r.kp === 0), `${P.f} ${key ? 'key' : 'student'}: ${P.n} question slides ${JSON.stringify(r)}`);
    ok(/^lesson,/.test(r.nav) && /\*/.test(r.nav), `${P.f}: partsNav with the lesson and this part marked (${r.nav})`);
    ok(/print=sheet\.html$/.test(r.sheet), `${P.f}: Sheet view and Print are built here`);
    await p.goto(BASE + `lessons/paper/?src=${P.f}${key ? '&view=key' : ''}&print=sheet.html`);
    await p.waitForFunction(() => window.__report, null, { timeout: 10000 }).catch(() => { });
    const pr = await p.evaluate(() => ({ pages: document.querySelectorAll('.page').length, cards: document.querySelectorAll('.page .pp-card').length,
      over: [...document.querySelectorAll('.page .pbody')].some(b => b.scrollHeight > b.clientHeight + 2) }));
    ok(pr.cards === P.n && pr.pages <= 3 && !pr.over, `${P.f}: print view ${JSON.stringify(pr)}`);
    ok(!/\btests?\b/i.test(await p.evaluate(() => document.body.innerText)), `${P.f}: no "test" in the shown text`);
    ok(!errs.length, `${P.f}: no console errors ${JSON.stringify(errs.slice(0, 3))}`);
    await ctx.close();
  }
  await b.close();
  console.log(`papers_land_test: ${passes} passed, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})();
