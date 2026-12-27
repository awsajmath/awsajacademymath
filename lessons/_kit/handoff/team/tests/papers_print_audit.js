// python3 -m http.server PORT (repo root)   then   node lessons/_kit/handoff/team/tests/papers_print_audit.js PORT   (about 10 min)
// every landed paper's print view (student paper): a drawing past its card (over other content) or a drawing shown
// smaller than 8 mm (missing); pages (warm-ups and homework: ONE page, Tim 4 Dec), blank space at the top of a page or
// between its blocks (over 8 mm), and a page other than the last more than 15% empty (at minimum sizes) when a paper needs more than one
require('./teacher_view.js');
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../../../..'), dir = ROOT + '/lessons/papers';
const files = fs.readdirSync(dir).filter(s => s !== 'fluency').flatMap(s => fs.readdirSync(path.join(dir, s)).filter(f => /\.json$/.test(f) && f !== 'parts.json').map(f => `lessons/papers/${s}/${f}`));
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8982);
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 900, height: 1200 } });
  const bad = { over: [], missing: [], pages: [], blank: [], thin: [] }; let n = 0;
  for (const f of files) {
    await p.goto(`http://127.0.0.1:${PORT}/lessons/paper/?src=${f}&print=sheet.html`);
    await p.waitForFunction(() => window.__report, null, { timeout: 10000 }).catch(() => { });
    const r = await p.evaluate(() => { const MM = 96 / 25.4, out = { over: [], missing: [] };
      document.querySelectorAll('.page .pp-card').forEach(c => { const cb = c.getBoundingClientRect(), q = c.querySelector('.pp-n').textContent;
        c.querySelectorAll('svg').forEach(sv => { if (sv.parentElement.closest('svg')) return; const r = sv.getBoundingClientRect();
          if (r.width && (r.right > cb.right + 2 || r.left < cb.left - 2 || r.bottom > cb.bottom + 2)) out.over.push(q); });
        c.querySelectorAll('.pp-fig').forEach(fg => { if (fg.getBoundingClientRect().height < 8 * MM) out.missing.push(q); }); });
      out.over = [...new Set(out.over)]; out.missing = [...new Set(out.missing)];
      const pgs = [...document.querySelectorAll('.page')]; out.pages = pgs.length; out.blank = []; out.thin = [];
      pgs.forEach((pg, i) => { const pb = pg.querySelector('.pbody'), r = pb.getBoundingClientRect(), kids = [...pb.children].filter(k => !k.matches('.pans')).map(k => k.getBoundingClientRect());   // the homework answer strip sits at the bottom on purpose
        if (kids.length && kids[0].top - r.top > 8 * MM) out.blank.push('p' + (i + 1) + ' top');
        kids.forEach((k, j) => { if (j && k.top - kids[j - 1].bottom > 8 * MM) out.blank.push('p' + (i + 1) + ' gap'); });
        // every page but the last: no more than 15% of it left empty below the questions (as printed)
        const bottom = kids.length ? kids[kids.length - 1].bottom : r.top;
        if (i < pgs.length - 1 && r.bottom - bottom > 0.15 * r.height) out.thin.push('p' + (i + 1) + ' ' + Math.round(100 * (r.bottom - bottom) / r.height) + '% empty');
        // and at the questions' minimum sizes (before the drawings grow into the room): reported, not a fail
        const f = (window.__fit || [])[i]; if (f && i < pgs.length - 1 && f.need_mm < 0.85 * f.room_mm) out.minThin = (out.minThin || 0) + 1; });
      out.fit = window.__fit; return out; });
    n++; if (r.minThin) bad.minThin = (bad.minThin || 0) + 1; if (r.pages > 1) bad.pages.push(f + ' ' + r.pages + ' pages ' + JSON.stringify(r.fit)); if (r.blank.length) bad.blank.push(f + ' ' + r.blank.join(',')); if (r.thin.length) bad.thin.push(f + ' ' + r.thin.join(','));
    if (r.over.length) bad.over.push(f + ' Q' + r.over.join(',')); if (r.missing.length) bad.missing.push(f + ' Q' + r.missing.join(','));
  }
  console.log('papers_print_audit: ' + JSON.stringify({ papers: n, over: bad.over.length, missing: bad.missing.length, overOnePage: bad.pages.length, blank: bad.blank.length, pageOver15Empty: bad.thin.length, under85AtMinimumSizes: bad.minThin || 0, overList: bad.over.slice(0, 8), missingList: bad.missing.slice(0, 8), blankList: bad.blank.slice(0, 8), thinList: bad.thin.slice(0, 8) }, null, 1));
  if (process.argv.includes('--list')) console.log(bad.pages.join('\n'));
  await b.close(); process.exit(bad.over.length || bad.missing.length || bad.blank.length || bad.thin.length ? 1 : 0); })();
