// The picture of each weekly quiz question for its Google Form (Tim, 24 Dec): the question as it is on the paper, without its number and words.
// quiz_form_pictures.py runs this: node quiz_form_pictures.js PORT OUTDIR SHARD SHARDS
const fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const [PORT, OUT, I, N] = [process.argv[2], process.argv[3], +process.argv[4], +process.argv[5]], ROOT = path.resolve(__dirname, '..', 'tests');
const pages = {}, walk = o => { if (!o || typeof o !== 'object') return; if (o.prompt && o.id) { if (o.picture || /\(Teacher: check/.test(o.form_prompt)) { const h = o.id.replace(/-(w\d+)-\d+$/, '/$1.html'); (pages[h] = pages[h] || []).push(o); } return; } Object.values(o).forEach(walk); };
fs.readdirSync(ROOT).filter(d => d.startsWith('quiz-') && fs.existsSync(path.join(ROOT, d, 'items.json'))).forEach(d => walk(JSON.parse(fs.readFileSync(path.join(ROOT, d, 'items.json')))));
(async () => {
  const b = await chromium.launch(), p = await (await b.newContext({ viewport: { width: 1000, height: 1400 }, deviceScaleFactor: 3 })).newPage(); let bad = 0;
  await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
  for (const f of Object.keys(pages).sort().filter((_, k) => k % N === I)) {
    await p.goto(`http://127.0.0.1:${PORT}/lessons/tests/${f}`); await p.evaluate(() => document.fonts && document.fonts.ready);
    await p.addStyleTag({ content: '.pfoot,.phead{visibility:hidden!important}.cut .qh,.cut .gapfill{display:none!important}.cut{border:0!important;box-shadow:none!important;background:#fff!important;border-radius:0!important;overflow:visible!important}.cut.pick .choices{display:none!important}' });
    for (const it of pages[f]) {
      const el = (await p.evaluateHandle(n => [...document.querySelectorAll('.num')].filter(x => x.textContent.trim() === n).map(x => x.closest('[data-q]'))[0] || null, String(it.n))).asElement(); if (!el) { console.log('PROBLEM no question', f, it.id); bad++; continue; }
      await el.evaluate((e, pick) => { e.classList.add('cut'); if (pick) e.classList.add('pick'); }, (it.choices || []).length > 0); await el.screenshot({ path: path.join(OUT, it.id + '.png') });
      await el.evaluate(e => e.classList.remove('cut', 'pick'));
    }
  }
  await b.close(); process.exit(bad ? 1 : 0);
})();
