/* node lessons/_kit/build_sheet_files.js [port 8811] : lessons/sheet/files.js, the player's own files that an MW4K sheet page needs.
   sheet.js asks for them all at once while the sheet comes from Drive, so nothing waits in a line (the player's scripts load
   one another). It opens the sheet page in a browser and writes down what it loads. An old list does no harm: a file that is
   not in it loads as before. Needs a local server of the repo (python3 -m http.server 8811). --check: every file in the list is there. */
const fs = require('fs'), path = require('path'), ROOT = path.join(__dirname, '../..'), OUT = path.join(ROOT, 'lessons/sheet/files.js');
if (process.argv.includes('--check')) {
  const L = JSON.parse(/\[.*\]/s.exec(fs.readFileSync(OUT, 'utf8'))[0]), gone = L.filter(f => !fs.existsSync(path.join(ROOT, f)));
  console.log(`${L.length} files, ${gone.length} not there ${gone.join(' ')}`); process.exit(gone.length ? 1 : 0);
}
(async () => {
  const { chromium } = require('playwright'), port = process.argv[2] || 8811, b = await chromium.launch(), p = await (await b.newContext({ viewport: { width: 1300, height: 760 }, serviceWorkers: 'block' })).newPage(), got = [];
  const pdf = '%PDF-1.4\n1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj 2 0 obj<</Type/Pages/Kids[3 0 R]/Count 1>>endobj 3 0 obj<</Type/Page/Parent 2 0 R/MediaBox[0 0 612 792]>>endobj trailer<</Root 1 0 R>>';
  await p.route('**/www.googleapis.com/**', r => r.fulfill({ body: pdf, contentType: 'application/pdf', headers: { 'access-control-allow-origin': '*' } }));
  await p.route('**/lessons/sheet/files.js', r => r.fulfill({ body: '', contentType: 'text/javascript' }));   // without the old list, or a file no longer needed would stay in it
  p.on('response', r => { const u = new URL(r.url()); if (u.port === String(port) && r.status() === 200 && /\.(js|css)$/.test(u.pathname) && !/\/sheet\/(files|sheet)\.(js|css)$|pdf\.worker/.test(u.pathname)) got.push(u.pathname.slice(1)); });
  await p.goto(`http://localhost:${port}/lessons/sheet/?id=x&t=x&g=G4&layout=aplus&bar=simple`); await p.waitForSelector('#mwBar', { timeout: 60000 }); await p.waitForTimeout(4000); await b.close();
  const L = [...new Set(got)]; fs.writeFileSync(OUT, '/* made by lessons/_kit/build_sheet_files.js: the files an MW4K sheet page needs, asked for together (sheet.js) */\nwindow.AwsajSheetFiles = ' + JSON.stringify(L).replace(/","/g, '",\n"') + ';\n');
  console.log(L.length, 'files');
})();
