// Mastery Practice on paper (player/mastery.js pages, mastery.css): on every page of every lesson, sheet and answer key, no word
// or number runs out of its box at the right or the foot, or over the next box (26 Dec audit: "6,051,542 + 2,161,37", the 5 cut off).
//   node lessons/_kit/handoff/team/tests/mastery_paper_test.js PORT [part of a slug, or 1/4 for a quarter] [--list]
require('./teacher_view.js');
const { chromium } = require(['/opt/node22/lib/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } }));
const fs = require('fs'), path = require('path');
const PORT = process.argv[2] || 8123, ONLY = process.argv[3] || '', LIST = process.argv.includes('--list'), DIR = path.join(__dirname, '../../../..');
const part = /^(\d+)\/(\d+)$/.exec(ONLY);
const SL = fs.readdirSync(DIR).filter(d => /^(pk|k|g\d)-/.test(d) && fs.existsSync(path.join(DIR, d, 'mastery.js'))).filter((d, i) => part ? i % +part[2] === +part[1] - 1 : d.includes(ONLY));
(async () => {
  const b = await chromium.launch(), bad = []; let pages = 0;
  await Promise.all([0, 1, 2, 3].map(async w => {
    const p = await b.newPage({ viewport: { width: 1000, height: 1300 } });
    await p.goto(`http://127.0.0.1:${PORT}/lessons/player/mastery.css`); await p.setContent(`<!doctype html><base href="http://127.0.0.1:${PORT}/lessons/x/"><link rel="stylesheet" href="../player/mastery.css"><body class="msview">`, { waitUntil: 'networkidle' });
    const eng = fs.readFileSync(path.join(DIR, 'player/mastery.js'), 'utf8');
    for (const l of SL.filter((x, i) => i % 4 === w)) {
      const r = await p.evaluate(async ([data, eng]) => {
        delete window.AwsajMastery; (0, eval)(data); (0, eval)(eng); const A = window.AwsajMastery, out = []; let n = 0;
        for (const key of [false, true]) {
          document.body.innerHTML = A.pages(key).join(''); await document.fonts.ready; if (A.fit) A.fit(document.body);
          document.querySelectorAll('.page').forEach((pg, pi) => { n++;
            pg.querySelectorAll('.ms-c').forEach(c => { const box = c.getBoundingClientRect(), rg = document.createRange(), tw = document.createTreeWalker(c, NodeFilter.SHOW_TEXT); let x = 0, y = 0, at = '';
              for (let t; (t = tw.nextNode());) { if (!t.data.trim() || t.parentElement.closest('svg')) continue; rg.selectNodeContents(t); for (const q of rg.getClientRects()) { if (q.right - box.right > x) { x = q.right - box.right; at = t.data; } if (q.bottom - box.bottom > y) { y = q.bottom - box.bottom; at = at || t.data; } } }
              if (x > .5 || y > 3) out.push(`${key ? 'key' : 'sheet'} page ${pi + 1}, problem ${(c.querySelector('.ms-n') || {}).textContent || ''}: ${x > .5 ? Math.round(x) + ' px past the side' : ''} ${y > 3 ? Math.round(y) + ' px past the foot' : ''} "${at.trim().slice(0, 40)}"`); }); });
        }
        return { out, n };
      }, [fs.readFileSync(path.join(DIR, l, 'mastery.js'), 'utf8'), eng]);
      pages += r.n; r.out.forEach(x => bad.push(l + ' ' + x));
    }
  }));
  await b.close(); (LIST ? bad : bad.slice(0, 30)).sort().forEach(x => console.log('  FAIL', x));
  console.log(`mastery_paper: ${SL.length} lessons, ${pages} pages, ${bad.length} problems run out of their box`); process.exit(bad.length ? 1 : 0);
})();
