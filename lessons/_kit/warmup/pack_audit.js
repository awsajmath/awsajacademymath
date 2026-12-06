// node pack_audit.js <port> <list file of paper paths> [out.json]   (NODE_PATH=$(npm root -g); a server at the repo root)
// The print view of each paper (lessons/paper/?src=..&print=sheet.html, the real layout), 6 at a time. For each paper:
//   pages    the number of pages
//   blank    the share of the page body (all pages) that no card, section bar or answer strip covers (0 to 1)
//   holes    rows of a grid that end short of the grid's right edge by more than one card gap (an empty cell
//            beside a short item), counted over all grids and pages
//   over     mm over the one-page room (window.__one)
//   extra    1 when the paper has its optional extra page ("Page 2: extra", sections marked "extra": true); that page
//            is not counted in pages or blank (one or two questions on it), its rows are in holes
// Prints a summary and writes the map to out.json (Tim, 5 Dec, night: "every homework and warm-up paper fits on one
// page; no large blank cells").
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const fs = require('fs');
(async () => {
  const [port, list, outf] = process.argv.slice(2);
  const files = fs.readFileSync(list, 'utf8').split('\n').filter(Boolean);
  const b = await chromium.launch();
  const out = {};
  const work = async () => {
    const p = await b.newPage({ viewport: { width: 900, height: 1200 } });
    while (files.length) {
      const f = files.shift();
      try {
        await p.goto(`http://127.0.0.1:${port}/lessons/paper/?src=${f}&print=sheet.html`);
        await p.waitForFunction(() => window.__done, null, { timeout: 20000 });
        out[f] = await p.evaluate(() => {
          const PX = 96 / 25.4, all = [...document.querySelectorAll('.page')], pages = all.filter(pg => !pg.matches('.pextra'));
          let area = 0, used = 0, holes = 0;
          all.forEach(pg => {
            const main = !pg.matches('.pextra'), pb = pg.querySelector('.pbody'), r = pb.getBoundingClientRect(); if (main) area += r.width * r.height;
            [...pb.children].forEach(x => {
              if (x.matches('.grid')) {
                const g = x.getBoundingClientRect(), rows = {};
                [...x.children].forEach(c => { const cr = c.getBoundingClientRect(); if (main) used += cr.width * cr.height; const t = Math.round(cr.top); (rows[t] = rows[t] || []).push(cr); });
                Object.values(rows).forEach(rw => { const right = Math.max(...rw.map(c => c.right)); if (g.right - right > 4 * PX) holes++; });
              } else if (main) { const xr = x.getBoundingClientRect(); used += xr.width * xr.height; }
            });
          });
          const one = window.__one || {};
          return { pages: pages.length, extra: all.length - pages.length, blank: +(1 - used / area).toFixed(3), holes, over: (one.need_mm || 0) - (one.room_mm || 0) };
        });
      } catch (e) { out[f] = { pages: 0, blank: 0, holes: 0, err: String(e).slice(0, 80) }; }
    }
    await p.close();
  };
  await Promise.all(Array.from({ length: 6 }, work));
  await b.close();
  const v = Object.values(out);
  const multi = Object.keys(out).filter(k => out[k].pages > 1), blank = Object.keys(out).filter(k => out[k].blank > 0.15), holes = Object.keys(out).filter(k => out[k].holes > 0);
  console.log(`${v.length} papers: over one page ${multi.length}; blank over 15% ${blank.length}; with a short row (empty cell) ${holes.length}; failed ${v.filter(x => !x.pages).length}; with an optional extra page ${v.filter(x => x.extra).length}`);
  if (outf) fs.writeFileSync(outf, JSON.stringify(out, null, 0));
})();
