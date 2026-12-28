// A tool opened from the PDF view works the same problem, with the same steps, as from the slide (28 Dec: 4 bags of 5 opened as 3 groups of 4), and
// back on the slides the tools leave the last problem of the PDF.
//   node pdf_view_tools_test.js [lesson ...]        (starts its own small server; under a minute)
require('./teacher_view.js');
const http = require('http'), fs = require('fs'), path = require('path'), { chromium } = require('playwright'), ROOT = path.resolve(__dirname, '..', '..', '..', '..', '..');
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.pdf': 'application/pdf', '.woff2': 'font/woff2' };
let ok = 0, bad = 0; const is = (c, w, x) => { if (c) ok++; else { bad++; console.log('FAIL', w, x === undefined ? '' : JSON.stringify(x)); } };
const slugs = process.argv.slice(2).length ? process.argv.slice(2) : ['g3-one-step-multiplication-and-division-word-problems', 'k-count-in-10s'];
const srv = http.createServer((q, r) => fs.readFile(path.join(ROOT, decodeURIComponent(q.url.split('?')[0])), (e, b) => { r.writeHead(e ? 404 : 200, { 'Content-Type': TYPES[path.extname(q.url.split('?')[0])] || 'application/octet-stream' }); r.end(b); }));

// in the page: the first three tools of a problem, opened, as { button: its set-up and steps }
const play = () => {
  const row = document.querySelector('#guideBody > .gbest-top[data-best], #guide > .gbest-top[data-best]'), out = {}; if (!row) return out;
  AwsajPlayer.bestParse(row).list.slice(0, 3).filter(c => AwsajTK.defs[c.k]).forEach(cfg => {
    const h = document.createElement('div'); h.style.cssText = 'width:660px;height:560px;position:fixed;left:-9999px;top:0'; document.body.appendChild(h);
    const t = AwsajTK.mount(cfg.k, h, JSON.parse(JSON.stringify(cfg)), {}), c = AwsajTK.live().find(x => h.contains(x.root)) || t;
    out[JSON.stringify(cfg)] = JSON.stringify([c.cfg, c.dplan ? c.dplan.steps.map(s => String(s.say).replace(/<[^>]+>/g, '')) : null]);
    AwsajTK.live().forEach(x => { if (h.contains(x.root)) x.destroy(); }); h.remove();
  });
  return out;
};
const words = () => AwsajTK.textOf(AwsajTK.slideEl(), false, true);

srv.listen(0, '127.0.0.1', async () => {
  const b = await chromium.launch();
  await Promise.all(slugs.map(async slug => {
    const x = await b.newContext({ viewport: { width: 1550, height: 870 }, serviceWorkers: 'block' }), p = await x.newPage(); p.setDefaultTimeout(60000);
    await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
    await p.goto(`http://127.0.0.1:${srv.address().port}/lessons/${slug}/index.html?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready);
    await p.evaluate(async () => { try { AwsajPlayer.guide(true); } catch (e) { /* open already */ } const g = document.querySelector('.gbest-top .gbb'); if (g) g.click(); if (window.AwsajToolsLoad) await window.AwsajToolsLoad(); });
    const go = q => p.evaluate(k => { const i = AwsajNav.toc.flatMap(t => t.items).find(z => z.key === k && z.slide != null); AwsajPlayer.nav.go(i.slide, i.pick != null ? i.pick : -1); }, q);
    const at = q => p.waitForFunction(k => (AwsajPlayer.currentProblem() || {}).key === k, q).then(() => p.waitForTimeout(300));
    const Q = await p.evaluate(() => { const S = new Set((LESSON.sheetMap || []).map(m => m.q)); return [...new Set(AwsajNav.toc.flatMap(t => t.items).filter(i => i.slide != null && S.has(i.key) && /^(ido|wedo|exit)-/.test(i.key)).map(i => i.key))].slice(0, 5); });
    let n = 0; is(Q.length > 1, slug + ' has problems on its sheet', Q); const slide = {}, said = {};
    for (const q of Q) { await go(q); await at(q); slide[q] = await p.evaluate(play); said[q] = await p.evaluate(words); }
    await p.evaluate(() => AwsajPlayer.nav.sheet()); await p.waitForFunction(() => AwsajPlayer.sheetPages().length > 0);
    for (const q of Q) {
      await p.evaluate(k => AwsajPlayer.nav.sheet(LESSON.sheetMap.find(m => m.q === k)), q); await at(q); const got = await p.evaluate(play);
      is(Object.keys(slide[q]).length > 0, `${slug} ${q} has tools`);
      // (a few problems have an older list of buttons in the PDF view: only the buttons in both lists are compared)
      const both = Object.keys(slide[q]).filter(k => k in got); n += both.length;
      for (const k of both) is(got[k] === slide[q][k], `${slug} ${q} ${k}: the PDF view works it as the slide does`, [slide[q][k].slice(0, 200), String(got[k]).slice(0, 200)]);
    }
    is(n > 2, slug + ' has buttons to compare', n);
    await go(Q[0]); await at(Q[0]); const back = await p.evaluate(words); is(back === said[Q[0]], `${slug}: back on the slides, a tool reads the slide's problem`, back);
    await x.close();
  }));
  await b.close(); srv.close(); console.log(`${ok} passed, ${bad} failed`); process.exit(bad ? 1 : 0);
});
