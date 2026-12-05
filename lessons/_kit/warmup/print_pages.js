// node print_pages.js <port> <list file of paper paths>   (NODE_PATH=$(npm root -g); a server at the repo root)
// Opens each paper's print view in the paper player (lessons/paper/, the real print layout), 6 at a time, and prints, as
// the last line, a JSON map {path: [pages, mm over the room]} (the mm from the player's one-page layout, window.__one).
// Used by warmup/fitloop.py (warmups-fitloop-2's probe, with the mm over added).
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [port, list] = process.argv.slice(2);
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
        out[f] = await p.evaluate(() => [document.querySelectorAll('.page').length, ((window.__one || {}).need_mm || 0) - ((window.__one || {}).room_mm || 0)]);
      } catch (e) { out[f] = [0, 0]; }
    }
    await p.close();
  };
  await Promise.all(Array.from({ length: 6 }, work));
  await b.close();
  console.log(JSON.stringify(out));
})();
