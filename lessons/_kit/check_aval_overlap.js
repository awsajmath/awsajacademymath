// Flags warm-up answer text (.aval) that covers a picture in its own cell.
// For every lessons/*/index.html: open each "Warm-up answers" slide in the player (slides view), reveal every answer,
// and report any .aval whose box intersects an svg/img in the same .acell.
// Usage (from repo root):  python3 -m http.server 8765 &   node lessons/_kit/check_aval_overlap.js [PORT] [ids...]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const PORT = process.argv[2] || '8765';
const root = path.resolve(__dirname, '..');
let ids = process.argv.slice(3);
if (!ids.length) ids = fs.readdirSync(root).filter(d => !d.startsWith('_') && d !== 'player' && fs.existsSync(path.join(root, d, 'index.html'))).sort();

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1600, height: 1000 } });
  let slidesChecked = 0, cellsChecked = 0; const bad = [];
  for (const id of ids) {
    await page.goto(`http://localhost:${PORT}/lessons/${id}/index.html`, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts && document.fonts.ready);
    const idx = await page.evaluate(() => [...document.querySelectorAll('#stage > section')]
      .map((s, i) => [i, s.querySelector('.bar span')?.textContent.trim()]).filter(x => x[1] === 'Warm-up answers').map(x => x[0]));
    for (const i of idx) {
      const res = await page.evaluate(async i => {
        // go to the slide through the player's own count/next machinery: press Home, then → until we reach it
        const secs = [...document.querySelectorAll('#stage > section')];
        const cnt = () => parseInt((document.getElementById('count')?.textContent || '1').split('/')[0]) - 1;
        let guard = 0;
        while (cnt() !== i && guard++ < 400) {
          document.dispatchEvent(new KeyboardEvent('keydown', { key: cnt() < i ? 'PageDown' : 'PageUp', bubbles: true }));
          await new Promise(r => setTimeout(r, 0));
        }
        const s = secs[i];
        if (!s.classList.contains('on')) return { err: 'could not show slide ' + i };
        s.querySelectorAll('.stephide').forEach(x => x.classList.remove('stephide'));   // all answers revealed
        await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
        const hit = (a, b) => a.left < b.right - 1 && b.left < a.right - 1 && a.top < b.bottom - 1 && b.top < a.bottom - 1;
        const out = []; let n = 0;
        s.querySelectorAll('.acell').forEach((c, k) => {
          const v = c.querySelector('.aval'); if (!v) return; n++;
          const r = v.getBoundingClientRect();
          const pics = [...c.querySelectorAll('svg, img')].filter(p => !p.parentElement.closest('svg'));   // outermost only
          const cr = c.getBoundingClientRect();
          const outside = r.bottom > cr.bottom + 1 || r.right > cr.right + 1 || r.left < cr.left - 1;
          if (pics.some(p => hit(r, p.getBoundingClientRect())) || outside)
            out.push({ cell: k + 1, text: v.textContent.trim(), why: outside ? 'outside cell' : 'covers picture' });
        });
        return { n, out };
      }, i);
      if (res.err) { console.error(id, res.err); continue; }
      slidesChecked++; cellsChecked += res.n;
      res.out.forEach(o => bad.push({ id, slide: i + 1, ...o }));
    }
  }
  await browser.close();
  bad.forEach(b => console.log(`${b.id}  slide ${b.slide}  box ${b.cell}  [${b.why}]  ${b.text}`));
  console.log(`\nlessons: ${ids.length}  warm-up answer slides: ${slidesChecked}  answer cells: ${cellsChecked}  flagged: ${bad.length}  (lessons affected: ${new Set(bad.map(b => b.id)).size})`);
  process.exitCode = bad.length ? 1 : 0;
})();
