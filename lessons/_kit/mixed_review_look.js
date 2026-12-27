/* Pictures of mixed review days to look at by eye, 8 problems on one sheet:
     node lessons/_kit/mixed_review_look.js g2 1,2,3 /tmp/look
   makes <out>/<day>-slide.png (the slides), <day>-answer.png (Show answer) and <day>-steps.png (the end of Show me), and prints
   page errors, missing files, and every Best tool that does not work through its problem. About 15 seconds a day. */
'use strict';
const need = n => require(['/opt/node22/lib/node_modules/' + n, '/opt/node-tools/node_modules/' + n, n].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } }));
const { chromium } = need('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../..'), [g, days, out = '/tmp/look'] = process.argv.slice(2), slugs = days.split(',').map(d => `${g}-mixed-review-${d}`);
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml' };
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const srv = http.createServer((q, r) => { let f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html';
    fs.readFile(f, (e, b) => { r.writeHead(e ? 404 : 200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); r.end(b); }); });
  await new Promise(k => srv.listen(0, k)); const b = await chromium.launch(), Q = slugs.slice();
  const one = async () => { while (Q.length) { const s = Q.shift(), p = await b.newPage({ viewport: { width: 1366, height: 768 } }), shots = { slide: [], answer: [], steps: [] };
    p.on('pageerror', e => console.log(s, 'page error', e.message)); p.on('console', m => /cpa keep/i.test(m.text()) && console.log(s, m.text().slice(0, 200)));
    p.on('response', r => { if (r.status() >= 400 && !/favicon/.test(r.url())) console.log(s, r.status(), r.url().replace(/^.*?:\d+/, '')); });
    await p.goto(`http://localhost:${srv.address().port}/lessons/${s}/index.html?layout=aplus&bar=simple&stems=auto`);
    await p.waitForFunction(() => window.AwsajPlayer && AwsajPlayer.nav); await p.waitForTimeout(2500);
    const snap = async (k, clip) => shots[k].push((await p.screenshot({ clip, type: 'jpeg', quality: 85 })).toString('base64'));
    const slide = { x: 75, y: 170, width: 837, height: 480 }, ans = () => p.evaluate(() => document.querySelector('.sb-b.ans').click());
    for (let i = 1; i <= 8; i++) {
      await p.evaluate(i => AwsajPlayer.nav.go(i), i); await p.waitForTimeout(350); await snap('slide', slide);
      await ans(); await p.waitForTimeout(350); await snap('answer', slide); await ans();
      await p.evaluate(() => [...document.querySelectorAll('button')].find(b => b.offsetParent && /^Show me/.test(b.textContent.trim())).click()); await p.waitForTimeout(700);
      // to the last written step, with its answer shown (the step after it is the Class echo)
      for (let k = 0; k < 14; k++) { const end = await p.evaluate(() => { const st = AwsajSteps.state(), B = [...document.querySelectorAll('button')].filter(b => b.offsetParent && /^(next step|see the answer|done)/i.test(b.textContent.trim())), n = B[0];
          const t = document.body.innerText.match(/Step (\d+) of (\d+)/); if (!n || /done/i.test(n.textContent) || (/next/i.test(n.textContent) && t && +t[1] >= +t[2] - 1 && document.querySelector('.ps-short, body').innerText.match(/More steps/))) return true; n.click(); return false; }); await p.waitForTimeout(450); if (end) break; }
      await p.waitForTimeout(600); await snap('steps', { x: 75, y: 105, width: 837, height: 605 }); await p.evaluate(() => AwsajSteps.close()); await p.waitForTimeout(200); }
    for (const k in shots) { const q = await b.newPage({ viewport: { width: 2000, height: k === 'steps' ? 730 : 580 } });
      await q.setContent(`<body style="margin:0;display:grid;grid-template-columns:repeat(4,1fr);gap:4px;background:#333">${shots[k].map(x => `<img style="width:100%;display:block" src="data:image/jpeg;base64,${x}">`).join('')}`); await q.screenshot({ path: `${out}/${s.split('-').pop()}-${k}.png` }); await q.close(); }
    await p.close(); } };
  await Promise.all([one(), one()]); await b.close(); srv.close();
  // the Best tools, played to their end with the problem's own numbers
  const { openLessons } = require('./tool_open.js'), { judgeRow } = require('./tool_judge.js'); let n = 0, bad = 0;
  await openLessons(slugs, (slug, r) => { if (r.fail) { bad++; return console.log(slug, r.fail); }
    for (const p of r.problems) { if (!p) continue; if (p.norow || !p.tools.length) { bad++; console.log(slug, p.label, 'no Best tools'); continue; }
      const J = judgeRow(p); p.tools.forEach((t, i) => { n++; const j = J[i] || {}; if (j.is !== 'fits') { bad++; console.log(slug, p.label, t.k, JSON.stringify(j).slice(0, 260), t.none || t.err || ''); } }); } });
  console.log(`${slugs.length} days: ${n} Best tools played, ${bad} to look at`);
})();
