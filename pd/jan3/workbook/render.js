// Renders workbook.html to workbook.pdf (A4, color) and each guide sheet alone to guides/<id>.pdf.
// Old guides/*.pdf not in GUIDES are removed.
// PNG=1 also writes every page to png/NN.png for the visual check. Run: node render.js (after python3 build.py).
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs');
const HERE = __dirname, F = 'file://' + path.join(HERE, 'workbook.html');
// v2: guide-assessments, guide-groups and guide-units are the site's onboarding guides (poster, landscape, then checklist)
const GUIDES = ['guide-assessments', 'guide-groups', 'guide-units', 'guide-lesson', 'guide-player', 'guide-tools', 'guide-run', 'guide-teach', 'guide-start'];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 900, height: 1200 } });
  const go = async u => {
    await p.goto(u, { waitUntil: 'load' });
    await p.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.complete ? 1 : new Promise(r => { i.onload = i.onerror = r; }))); });
  };
  await go(F);
  // anything that runs into the footer (or off the page)
  const over = await p.evaluate(() => [...document.querySelectorAll('.page')].map(pg => {
    const foot = pg.querySelector('.foot'); const lim = (foot ? foot.getBoundingClientRect().top : pg.getBoundingClientRect().bottom) - 1;
    let worst = 0; pg.querySelectorAll('*').forEach(e => { if (e.closest('.foot') || e.closest('.shot') || e.closest('.obpage')) return; const r = e.getBoundingClientRect(); if (r.height && r.bottom > lim) worst = Math.max(worst, r.bottom - lim); });
    return pg.dataset.n + ':' + pg.id + ':' + Math.round(worst);
  }).filter(x => !x.endsWith(':0')));
  console.log('overflow', over.join(' ') || 'none');
  await p.pdf({ path: path.join(HERE, 'workbook.pdf'), preferCSSPageSize: true, printBackground: true });
  fs.mkdirSync(path.join(HERE, 'guides'), { recursive: true });
  for (const f of fs.readdirSync(path.join(HERE, 'guides'))) if (!GUIDES.includes(f.replace(/\.pdf$/, ''))) fs.unlinkSync(path.join(HERE, 'guides', f));
  for (const g of GUIDES) { await go(F + '?solo=' + g); await p.pdf({ path: path.join(HERE, 'guides', g + '.pdf'), preferCSSPageSize: true, printBackground: true }); }
  if (process.env.PNG) {
    fs.mkdirSync(path.join(HERE, 'png'), { recursive: true }); for (const f of fs.readdirSync(path.join(HERE, 'png'))) fs.unlinkSync(path.join(HERE, 'png', f)); await go(F); await p.emulateMedia({ media: 'print' });
    const els = await p.$$('.page');
    for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: path.join(HERE, 'png', String(i + 1).padStart(2, '0') + '.png') });
  }
  await b.close();
})();
