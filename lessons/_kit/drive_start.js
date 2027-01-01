#!/usr/bin/env node
/* Makes "Start here.pdf" for the Drive copy from drive_start.html, in <papers>/_start, where drive_export.py --papers looks for it.
   node lessons/_kit/drive_start.js /tmp/papers */
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const dir = path.join(process.argv[2] || '.', '_start'); fs.mkdirSync(dir, { recursive: true });
  const b = await chromium.launch(), p = await b.newPage();
  await p.setContent(fs.readFileSync(path.join(__dirname, 'drive_start.html'), 'utf8'));
  await p.pdf({ path: path.join(dir, 'Start here.pdf'), preferCSSPageSize: true, printBackground: true });
  await b.close();
})();
