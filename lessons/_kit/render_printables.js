#!/usr/bin/env node
/* Renders every page set of printables.js to a vector PDF: lessons/materials/print/<id>[_<variant>].pdf
   The lesson kit (print.html, "Print kit") copies these pages into one PDF.
   Run from the repo root:  node lessons/_kit/render_printables.js   (needs Playwright) */
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..', '..'), OUT = path.join(ROOT, 'lessons', 'materials', 'print');
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const P = require(path.join(ROOT, 'lessons', 'materials', 'printables.js'));
  const b = await chromium.launch(), pg = await b.newPage();
  await pg.route('http://local/**', r => { const f = path.join(ROOT, decodeURIComponent(new URL(r.request().url()).pathname));
    fs.existsSync(f) ? r.fulfill({ path: f }) : r.fulfill({ status: 404, body: '' }); });
  let n = 0;
  for (const id of P.ORDER) for (const v of (P.ITEMS[id].variants || [''])) {
    const pages = P.pages(id, v), land = /pr-land/.test(pages[0]);
    const html = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Andika;src:url(/lessons/player/fonts/andika-400.woff)}@font-face{font-family:Andika;font-weight:700;src:url(/lessons/player/fonts/andika-700.woff)}
@page{size:A4 ${land ? 'landscape' : 'portrait'};margin:0}html,body{margin:0}svg{display:block;break-after:page}</style></head><body>${pages.join('')}</body></html>`;
    await pg.route('http://local/_p.html', r => r.fulfill({ contentType: 'text/html; charset=utf-8', body: html }));
    await pg.goto('http://local/_p.html'); await pg.evaluate(() => document.fonts.ready);
    await pg.pdf({ path: path.join(OUT, id + (v ? '_' + v : '') + '.pdf'), preferCSSPageSize: true, printBackground: true });
    await pg.unroute('http://local/_p.html'); n++;
  }
  await b.close(); console.log(n, 'PDFs in', OUT);
})();
