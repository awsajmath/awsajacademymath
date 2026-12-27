// The room each row of a paper needs, in px: its words, boxes and lines as they are, and its pictures at 70% of their size (not under 150 px).
//   node lessons/_kit/measure_rows.js <paper.html> ...      one line of JSON for each paper: {"f": paper, "need": [row, row, ...]}
// extra_order.py puts the rows on pages with it; balance_rows.js then makes them fit.
const http = require('http'), fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '..', '..'), TYPE = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.ttf': 'font/ttf' };
(async () => {
  const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'Content-Type': TYPE[path.extname(f)] || 'application/octet-stream' }); r.end(e ? '' : d); }); });
  await new Promise(r => srv.listen(0, '127.0.0.1', r));
  const b = await chromium.launch({ args: ['--no-sandbox'] }), p = await b.newPage({ viewport: { width: 794, height: 1123 } });
  for (const f of process.argv.slice(2)) {
    await p.goto(`http://127.0.0.1:${srv.address().port}/${path.relative(ROOT, path.resolve(f))}`); await p.evaluate(() => document.fonts.ready);
    const need = await p.evaluate(() => [...document.querySelectorAll('.pbody > .blk')].map(b => {
      const bar = b.querySelector('.bar'); if (bar) bar.style.display = 'none';
      b.style.height = 'auto'; b.style.flex = 'none'; b.querySelectorAll('.row, .cell').forEach(e => { e.style.height = 'auto'; e.style.minHeight = '0'; e.style.flex = 'none'; });
      return Math.max(...[...b.querySelectorAll('.cell')].map(c => {
        const sv = [...c.querySelectorAll('.vis svg, svg[data-wp]')].filter((s, i, a) => !s.parentElement.closest('svg') && a.indexOf(s) === i).map(s => s.getBoundingClientRect());
        const pic = sv.length ? Math.max(...sv.map(r => r.bottom)) - Math.min(...sv.map(r => r.top)) : 0, H = Math.max(c.scrollHeight, c.getBoundingClientRect().height);
        const pk = c.classList.contains('full') ? 0 : c.querySelectorAll('.pick').length;      // the PDF printer puts boxes to circle under each other in half a row
        return Math.max(170, pk * 44 + H - Math.max(0, Math.min(pic * .3, pic - 150)) + 14);
      }));
    }));
    console.log(JSON.stringify({ f, need: need.map(n => Math.round(n)) }));
  }
  await b.close(); srv.close();
})();
