// node print_pages.js <port> <paper.json path> ...   (NODE_PATH=$(npm root -g); a server at the repo root)
// Opens each paper's print view in the paper player (lessons/paper/, the real print layout) and prints, as the last
// line, a JSON map {path: number of pages}. Used by warmup/fitloop.py.
const { chromium } = require('playwright');
(async () => {
  const [port, ...files] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 900, height: 1200 } });
  const out = {};
  for (const f of files) {
    await p.goto(`http://127.0.0.1:${port}/lessons/paper/?src=${f}&print=sheet.html`);
    await p.waitForFunction(() => window.__report, null, { timeout: 10000 }).catch(() => { });
    out[f] = await p.evaluate(() => document.querySelectorAll('.page').length);
  }
  await b.close();
  console.log(JSON.stringify(out));
})();
