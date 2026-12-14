// usage: node shot.js out.png lessonslug slideNumber [w h]
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = '/home/user/awsajacademymath';
const types = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff': 'font/woff', '.woff2': 'font/woff2', '.pdf': 'application/pdf', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => {
  let p = decodeURIComponent(q.url.split('?')[0].split('#')[0]); if (p.endsWith('/')) p += 'index.html';
  const f = path.join(ROOT, p);
  fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); });
}).listen(0, async () => {
  const port = srv.address().port;
  const jobs = JSON.parse(process.argv[2]);   // [[out, slug, slide, w, h]]
  const b = await chromium.launch();
  for (const [out, slug, slide, w, h] of jobs) {
    const pg = await b.newPage({ viewport: { width: w || 1366, height: h || 768 }, deviceScaleFactor: 1 });
    await pg.goto(`http://localhost:${port}/lessons/${slug}/#slide=${slide}`);
    await pg.waitForTimeout(1800);
    await pg.screenshot({ path: out });
    await pg.close();
  }
  await b.close(); srv.close();
});
