// python3 -m http.server PORT (repo root)   then   node lessons/_kit/handoff/team/tests/papers_print_audit.js PORT   (about 10 min)
// every landed paper's print view (student paper): a drawing past its card (over other content) or a drawing shown
// smaller than 8 mm (missing)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../../../..'), dir = ROOT + '/lessons/papers';
const files = fs.readdirSync(dir).flatMap(s => fs.readdirSync(path.join(dir, s)).filter(f => /\.json$/.test(f) && f !== 'parts.json').map(f => `lessons/papers/${s}/${f}`));
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8982);
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 900, height: 1200 } });
  const bad = { over: [], missing: [] }; let n = 0;
  for (const f of files) {
    await p.goto(`http://127.0.0.1:${PORT}/lessons/paper/?src=${f}&print=sheet.html`);
    await p.waitForFunction(() => window.__report, null, { timeout: 10000 }).catch(() => { });
    const r = await p.evaluate(() => { const MM = 96 / 25.4, out = { over: [], missing: [] };
      document.querySelectorAll('.page .pp-card').forEach(c => { const cb = c.getBoundingClientRect(), q = c.querySelector('.pp-n').textContent;
        c.querySelectorAll('svg').forEach(sv => { if (sv.parentElement.closest('svg')) return; const r = sv.getBoundingClientRect();
          if (r.width && (r.right > cb.right + 2 || r.left < cb.left - 2 || r.bottom > cb.bottom + 2)) out.over.push(q); });
        c.querySelectorAll('.pp-fig').forEach(fg => { if (fg.getBoundingClientRect().height < 8 * MM) out.missing.push(q); }); });
      out.over = [...new Set(out.over)]; out.missing = [...new Set(out.missing)]; return out; });
    n++; if (r.over.length) bad.over.push(f + ' Q' + r.over.join(',')); if (r.missing.length) bad.missing.push(f + ' Q' + r.missing.join(','));
  }
  console.log('papers_print_audit: ' + JSON.stringify({ papers: n, over: bad.over.length, missing: bad.missing.length, overList: bad.over.slice(0, 8), missingList: bad.missing.slice(0, 8) }, null, 1));
  await b.close(); process.exit(bad.over.length || bad.missing.length ? 1 : 0); })();
