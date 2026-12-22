// Renders teaching-in-groups.html to teaching-in-groups.pdf (4 pages, A4). Run: node render-teaching-in-groups.js
// PNG=1 also writes /tmp/v3/gi-N.png for the visual check.
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 900, height: 1200 } });
  await p.goto('file://' + path.join(__dirname, 'teaching-in-groups.html'), { waitUntil: 'load' });
  await p.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.complete ? 1 : new Promise(r => { i.onload = i.onerror = r; }))); });
  const over = await p.evaluate(() => [...document.querySelectorAll('.page')].map((pg, i) => { const lim = pg.querySelector('.foot').getBoundingClientRect().top; let w = 0; pg.querySelectorAll('*').forEach(e => { if (e.closest('.foot') || e.closest('.hero')) return; const r = e.getBoundingClientRect(); if (r.height && r.bottom > lim) w = Math.max(w, r.bottom - lim); }); return (i + 1) + ':' + Math.round(w); }));
  console.log('overflow', over.join(' '));
  await p.pdf({ path: path.join(__dirname, 'teaching-in-groups.pdf'), preferCSSPageSize: true, printBackground: true });
  if (process.env.PNG) { await p.emulateMedia({ media: 'print' }); const els = await p.$$('.page'); for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: '/tmp/v3/gi-' + (i + 1) + '.png' }); }
  await b.close();
})();
