/* Hear it: every key word on every "Let's learn" slide has its Arabic and English letters and both sounds, every sound file is used, and the
   buttons play in the player. Run: node lessons/_kit/handoff/team/tests/hearit_test.js */
require('./teacher_view.js');
const fs = require('fs'), path = require('path'), http = require('http');
const ROOT = path.resolve(__dirname, '../../../../..'), W = path.join(ROOT, 'lessons/player/wordcards');
let bad = 0; const ok = (c, m) => { if (!c) bad++; if (!c || !/^\s/.test(m)) console.log((c ? 'ok   ' : 'FAIL ') + m.trim()); };
const un = s => s.replace(/<[^>]+>/g, '').replace(/&#x27;|&#39;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
const D = JSON.parse(fs.readFileSync(path.join(W, 'audio.json'), 'utf8'));
const files = new Set(fs.readdirSync(path.join(W, 'audio')).map(f => f.replace(/\.mp3$/, ''))), used = new Set([...Object.values(D.en), ...Object.values(D.ar)]);
ok([...used].every(f => files.has(f)), 'every word in audio.json has its file');
ok([...files].every(f => used.has(f)), 'every sound file belongs to a word');
let n = 0; const miss = new Set(), noAr = new Set();
for (const d of fs.readdirSync(path.join(ROOT, 'lessons'))) {
  const f = path.join(ROOT, 'lessons', d, 'index.html'); if (!/^(pk|k|g\d)-/.test(d) || !fs.existsSync(f)) continue;
  for (const c of fs.readFileSync(f, 'utf8').split('<div class="chip">').slice(1)) {
    const w = /^\s*<b>(.*?)<\/b>/.exec(c), ar = /^(?:(?!<\/div>).)*?<div class="arw"><span lang="ar" dir="rtl">(.*?)<\/span> <i>\(.+?\)<\/i>/s.exec(c); if (!w) continue;
    n++; if (!D.en[un(w[1])]) miss.add(d + ' ' + un(w[1])); if (!ar) noAr.add(un(w[1])); else if (!D.ar[un(ar[1])]) miss.add(d + ' ' + un(ar[1])); }
}
ok(!noAr.size, `every key word has its Arabic and English letters` + (noAr.size ? ": none for " + [...noAr].slice(0, 8).join("; ") : ""));
ok(n > 2000 && !miss.size, `${n} key words on the slides all have their sounds` + (miss.size ? ': missing ' + [...miss].slice(0, 8).join('; ') : ''));
(async () => {
  const { chromium } = require('playwright');
  const type = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.mp3': 'audio/mpeg' };
  const srv = http.createServer((q, r) => { let f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html';
    fs.readFile(f, (e, b) => { r.writeHead(e ? 404 : 200, { 'Content-Type': type[path.extname(f)] || 'application/octet-stream' }); r.end(e ? '' : b); }); }).listen(0);
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1500, height: 860 } }), got = [];
  p.on('request', q => { if (/\.mp3$/.test(q.url())) got.push(q.url().split('/').pop()); });
  await p.goto(`http://localhost:${srv.address().port}/lessons/g1-count-sides-on-2d-shapes/?layout=aplus&bar=simple#slide=7`); await p.waitForTimeout(3000);
  const B = p.locator('section.on .chip .hear-b'); ok(await B.count() === 6, '3 key words, 6 sound buttons');
  const words = await p.evaluate(() => document.querySelector('section.on .chip').textContent.replace(/\s+/g, ' ').trim()); ok(words === "side = a straight line on the edge of a shapeضلع (dil')", 'the slide\'s own words are the same');
  await B.nth(0).click(); await p.waitForTimeout(150); await B.nth(1).click(); await p.waitForTimeout(150);
  ok(got.join() === `${D.en.side}.mp3,${D.ar['ضلع']}.mp3`, 'the first tap plays English, the second plays Arabic');
  ok(await p.locator('.hear-b.on').count() <= 1, 'one sound at a time');
  ok(await p.evaluate(() => document.querySelector('section.on').dataset.sec) === 'Learn', 'a tap does not move the slide');
  // the PDF view: a pair on every key word line of the Learn box, clear of the words, and the box as tall as before
  for (const s of ['g3-one-step-multiplication-and-division-word-problems', 'k-compare-mass', 'k-recognise-notes-us-dollars-cents']) {
    await p.goto(`http://localhost:${srv.address().port}/lessons/${s}/index.html?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajHear && window.AwsajPlayer);
    await p.evaluate(() => AwsajPlayer.setMode('sheet')); await p.waitForSelector('.hear-pg .hear-p', { timeout: 20000, state: 'attached' });
    const r = await p.evaluate(() => {
      const y = document.querySelector('.hear-pg'), f = y.parentElement.querySelector('iframe'), d = f.contentDocument, w = d.querySelector('[data-q="learn"] .words'), fr = f.getBoundingClientRect(), k = fr.width / f.offsetWidth;
      const ps = [...y.querySelectorAll('.hear-p:not(.hear-ln)')].map(x => x.getBoundingClientRect()), tw = d.createTreeWalker(w, 4); let hit = 0;
      for (let n = tw.nextNode(); n; n = tw.nextNode()) { const g = d.createRange(); g.selectNodeContents(n); for (const c of n.data.trim() ? g.getClientRects() : [])
        if (ps.some(q => fr.left + c.right * k > q.left && fr.left + c.left * k < q.right && fr.top + c.bottom * k > q.top && fr.top + c.top * k < q.bottom)) hit++; }
      const tall = w.offsetHeight; d.querySelectorAll('.hk').forEach(c => c.classList.remove('hk')); return { lines: w.querySelectorAll('.chip').length, pairs: ps.length, both: y.querySelectorAll('.hear-b[data-hear]').length, hit, more: tall - w.offsetHeight }; });
    ok(r.pairs === r.lines && r.both === 2 * r.lines && !r.hit && r.more <= 0, `PDF view, ${s}: ${JSON.stringify(r)}`);
  }
  await b.close(); srv.close(); console.log(bad ? bad + ' failed' : 'all passed'); process.exit(bad ? 1 : 0);
})();
