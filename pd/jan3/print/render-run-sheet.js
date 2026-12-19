// Renders run-sheet.html to run-sheet.pdf (A4). Run: node render-run-sheet.js
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + path.join(__dirname, 'run-sheet.html'), { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const over = await p.evaluate(() => [...document.querySelectorAll('.page')].map((pg, i) => { const lim = pg.querySelector('.foot').getBoundingClientRect().top; let w = 0; pg.querySelectorAll('*').forEach(e => { if (e.closest('.foot')) return; const r = e.getBoundingClientRect(); if (r.bottom > lim) w = Math.max(w, r.bottom - lim); }); return (i + 1) + ':' + Math.round(w); }));
  console.log('overflow', over.join(' '));
  await p.pdf({ path: path.join(__dirname, 'run-sheet.pdf'), preferCSSPageSize: true, printBackground: true });
  await p.emulateMedia({ media: 'print' }); const els = await p.$$('.page');
  for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: '/tmp/wb/rs' + (i + 1) + '.png' });
  await b.close();
})();
