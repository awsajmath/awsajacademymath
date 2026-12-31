// book.html -> book.pdf (A4, color). Says which pages run into the footer or off the side. PNG=<folder> also writes every page as a picture.
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 900, height: 1200 } });
  await p.goto('file://' + path.join(__dirname, 'book.html')); await p.emulateMedia({ media: 'print' }); await p.evaluate(() => document.fonts.ready);
  const bad = await p.evaluate(() => [...document.querySelectorAll('.page')].map(g => { const f = g.querySelector('.foot'), R = g.getBoundingClientRect(), lim = (f ? f.getBoundingClientRect().top : R.bottom) - 1; let y = 0, x = 0, last = 0;
    g.querySelectorAll('*').forEach(e => { if (e.closest('.foot,.shot,.gband,.art')) return; const r = e.getBoundingClientRect(); if (!r.height) return; y = Math.max(y, r.bottom - lim); x = Math.max(x, r.right - R.right + 40); });
    return g.dataset.n + ':' + g.id + (y > 0 ? ' too long ' + Math.round(y) : '') + (x > 0 ? ' too wide ' + Math.round(x) : ''); }).filter(x => x.includes('too')));
  const img = await p.evaluate(() => [...document.images].filter(i => !i.naturalWidth).map(i => i.src));
  console.log('pages that do not fit:', bad.join(' | ') || 'none', '· missing pictures:', img.join(' ') || 'none');
  await p.pdf({ path: path.join(__dirname, 'book.pdf'), preferCSSPageSize: true, printBackground: true });
  if (process.env.PNG) for (const e of await p.$$('.page')) await e.screenshot({ path: path.join(process.env.PNG, String(await e.getAttribute('data-n')).padStart(2, '0') + '.png') });
  await b.close();
  process.stdout.write(require('child_process').execFileSync('python3', [path.join(__dirname, 'small.py')]));   // book-small.pdf always matches book.pdf
})();
