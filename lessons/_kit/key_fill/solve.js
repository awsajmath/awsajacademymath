// node solve.js OUT.json files... (or @list): runs page.js on each page (paths from the repo root). See README.md
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), http = require('http');
const ROOT = path.join(__dirname, '../../..'), out = process.argv[2]; let files = process.argv.slice(3);
if (files[0] && files[0][0] === '@') files = fs.readFileSync(files[0].slice(1), 'utf8').trim().split('\n');
const SRC = [ROOT + '/lessons/player/magic.js', ROOT + '/lessons/player/sheetkey.js', __dirname + '/page.js', __dirname + '/draw.js'].map(f => fs.readFileSync(f, 'utf8'));
const FIX = fs.existsSync(__dirname + '/fixes.json') ? JSON.parse(fs.readFileSync(__dirname + '/fixes.json', 'utf8')) : {};
const DRAW = JSON.parse(fs.readFileSync(__dirname + '/draws.json', 'utf8'));
const TYPE = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.svg': 'image/svg+xml' };
const srv = http.createServer((q, r) => { const p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); fs.readFile(p, (e, d) => { r.writeHead(e ? 404 : 200, { 'Content-Type': TYPE[path.extname(p)] || 'application/octet-stream' }); r.end(d || ''); }); });
(async () => {
  await new Promise(r => srv.listen(0, r)); const port = srv.address().port, b = await chromium.launch(), R = {}; let n = 0, bad = 0;
  await Promise.all([0, 1, 2, 3].map(async () => {
    const p = await (await b.newContext({ viewport: { width: 900, height: 1200 } })).newPage(); await p.route(/\.js(\?|$)/, r => r.abort());
    for (let f; (f = files[n++]);) try {
      await p.goto(`http://127.0.0.1:${port}/${f}`, { waitUntil: 'load' });
      await p.evaluate(() => { window.LESSON = {}; window.AwsajPlayer = { nav: { mode: () => 'sheet', cur: () => 0, toast() { } }, hist: { push() { } }, answer: { sync() { } }, tool: () => 'point', setTool() { } }; });
      await p.evaluate(x => { window.KEY_FIXES = x; }, FIX); for (const s of SRC) await p.evaluate(s);
      R[f] = await p.evaluate(([D, f0]) => window.keyFill().map(r => { const c = document.querySelector(`[data-q="${r.q}"]`); if (!r.ans || !c || c.querySelector('[data-kf]')) return r;
        let f = D[f0 + '#' + r.q] || D[r.sig]; const w = typeof f === 'string' && /(^|;)\s*w /.test(f); if (w && (r.c.length || (r.m || []).length)) f = f.split(';').filter(p => !/^\s*w /.test(p)).join(';'); else if (w) r.open = [];      // the boxes in the picture: once
        const { d, bad } = keyDraw(c, r.pt, r.ans, f); if (d.length) r.d = d; if (bad && bad.length) r.dbad = bad.join(' '); return r; }), [DRAW, f.replace(/^lessons\/|\.html$/g, '')]);
      for (const r of R[f]) if (r.dbad) { console.error(f, r.q, r.sig, 'the drawing does not fit the picture:', r.dbad); delete r.dbad; }      // the picture changed since draws.json was written: look at it, write it again
    } catch (e) { bad++; console.error(f, String(e).slice(0, 300)); }
  }));
  fs.writeFileSync(out, JSON.stringify(R)); await b.close(); srv.close(); process.exit(bad ? 1 : 0);
})();
