// node check_pages.js <papers dir> [slug ...]   (NODE_PATH=$(npm root -g))
// Every warmup.html and homework.html: on every page
//   OVERFLOW  a card, the family strip or a teacher table below the footer or the page, or wider than its box;
//   SMALL     on the student and key pages, a card's picture that fills less than 60% of the free space in its card
//             (the larger of width share and height share, with the words and the answer boxes taken out);
//   CUT       a drawing whose content runs past its own box (getBBox wider than the viewBox).
// Prints each problem and the counts: "checked N papers; overflow X; small Y; cut Z". Exit 1 when overflow or cut > 0.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
(async () => {
  const [dir, ...only] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 900, height: 1300 } });
  let n = 0, over = 0, small = 0, cut = 0;
  const slugs = only.length ? only : fs.readdirSync(dir).sort();
  for (const slug of slugs) {
    for (const f of ['warmup.html', 'homework.html']) {
      const file = path.resolve(dir, slug, f);
      if (!fs.existsSync(file)) continue;
      await p.goto('file://' + file, { waitUntil: 'load' });
      const r = await p.evaluate(() => {
        const out = { over: [], small: [], cut: [] };
        document.querySelectorAll('.page').forEach((pg, i) => {
          const pr = pg.getBoundingClientRect();
          const foot = pg.querySelector('.foot');
          const fr = foot ? foot.getBoundingClientRect() : null;
          pg.querySelectorAll('.card, .fam, .tw table').forEach((c, j) => {
            const r = c.getBoundingClientRect();
            if ((fr && r.bottom > fr.top + 1) || r.bottom > pr.bottom - 8) out.over.push(`p${i + 1} ${c.className.split(' ')[0]}${j} runs into the footer or off the page`);
            if (c.scrollWidth > c.clientWidth + 1) out.over.push(`p${i + 1} ${c.className.split(' ')[0]}${j} too wide`);
          });
          if (i > 3) return;                                   // pages 1 to 4: Core, Support and their keys
          pg.querySelectorAll('.grid .card').forEach((c) => {
            const num = (c.querySelector('.n') || {}).textContent;
            const pics = [...c.querySelectorAll(':scope > .vis > svg, :scope > .comp > svg, :scope > .work > .vis > svg')];
            if (!pics.length) return;
            const cr = c.getBoundingClientRect();
            let used = 0;
            c.querySelectorAll(':scope > .q, :scope > .ans, :scope > .ch, :scope > .work > p, :scope > .work > .anote').forEach((x) => { used += x.getBoundingClientRect().height; });
            const fw = cr.width - 20, fh = cr.height - used - 16;
            let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
            pics.forEach((s) => { const q = s.getBoundingClientRect(); x0 = Math.min(x0, q.left); y0 = Math.min(y0, q.top); x1 = Math.max(x1, q.right); y1 = Math.max(y1, q.bottom); });
            const fill = Math.max((x1 - x0) / fw, (y1 - y0) / fh);
            if (fill < 0.6) out.small.push(`p${i + 1} card ${num}: picture fills ${Math.round(fill * 100)}%`);
            pics.forEach((s) => {
              const vb = s.viewBox && s.viewBox.baseVal;
              if (!vb || !vb.width) return;
              let bb; try { bb = s.getBBox(); } catch (e) { return; }
              const tol = Math.max(3, Math.max(vb.width, vb.height) * 0.05);
              if (bb.x < vb.x - tol || bb.y < vb.y - tol || bb.x + bb.width > vb.x + vb.width + tol || bb.y + bb.height > vb.y + vb.height + tol)
                out.cut.push(`p${i + 1} card ${num}: drawing runs past its box`);
            });
          });
        });
        return out;
      });
      n++;
      const k = (a) => a.length;
      if (r.over.length || r.cut.length || r.small.length) console.log(slug, f, [...r.over.map((x) => 'OVERFLOW ' + x), ...r.cut.map((x) => 'CUT ' + x), ...r.small.map((x) => 'SMALL ' + x)].join('; '));
      over += k(r.over) ? 1 : 0; small += k(r.small); cut += k(r.cut);
    }
  }
  console.log(`checked ${n} papers; overflow ${over}; small ${small}; cut ${cut}`);
  await b.close();
  process.exit(over || cut ? 1 : 0);
})();
