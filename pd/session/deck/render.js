/* The backup copy of the slides: deck/slides.pdf, one slide a page. Run after build.py, with the site served:
   SITE=http://127.0.0.1:8124/ node pd/session/deck/render.js */
const { chromium } = require('playwright'), path = require('path');
(async () => { const b = await chromium.launch(), p = await b.newPage(); await p.goto((process.env.SITE || 'http://127.0.0.1:8123/') + 'pd/session/deck/index.html'); await p.waitForTimeout(1500); await p.pdf({ path: path.join(__dirname, 'slides.pdf'), preferCSSPageSize: true, printBackground: true }); await b.close(); })();
