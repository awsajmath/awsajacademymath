// Preload for the page tests when no local web server may run: every Playwright context serves http://127.0.0.1:<port>/
// and http://localhost:<port>/ from the repo on disk. The tests themselves are not changed.
//   node -r ./handoff/ops-algebra-strand/disk_server.js lessons/_kit/handoff/team/tests/menus_test.js 8851
'use strict';
const fs = require('fs'), path = require('path');
const REPO = path.resolve(__dirname, '..', '..');
const TYPES = { '.html': 'text/html', '.js': 'application/javascript', '.css': 'text/css', '.json': 'application/json',
  '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.pdf': 'application/pdf', '.woff2': 'font/woff2', '.csv': 'text/csv' };
async function serve(route) {
  const u = new URL(route.request().url());
  let f = path.join(REPO, decodeURIComponent(u.pathname));
  if (!f.startsWith(REPO)) return route.fulfill({ status: 403, body: '' });
  if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
  if (!fs.existsSync(f)) return route.fulfill({ status: 404, body: 'not found' });
  return route.fulfill({ status: 200, body: fs.readFileSync(f), contentType: TYPES[path.extname(f)] || 'application/octet-stream' });
}
const LOCAL = /^https?:\/\/(127\.0\.0\.1|localhost)(:\d+)?\//;
for (const p of ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright']) {
  let pw; try { pw = require(p); } catch (e) { continue; }
  if (pw.__diskServer) continue; pw.__diskServer = true;
  for (const bt of [pw.chromium, pw.firefox, pw.webkit]) {
    const launch = bt.launch.bind(bt);
    bt.launch = async (...a) => {
      const b = await launch(...a);
      const nc = b.newContext.bind(b);
      b.newContext = async (...c) => { const ctx = await nc(...c); await ctx.route(LOCAL, serve); return ctx; };
      const np = b.newPage.bind(b);
      b.newPage = async (...c) => { const pg = await np(...c); await pg.context().route(LOCAL, serve); return pg; };
      return b;
    };
  }
}
