// extra_files_test.js: Extra files and How we teach (home/extra.js; Tim, 26 Dec, second audit #34): every file link of the old
// Fluency Up!, Power Up! and Common Core coverage pages is on Extra files, and the old addresses open it.
// Usage: serve the repo root (python3 -m http.server 8741), then: node extra_files_test.js 8741
require('./teacher_view.js');
const { chromium } = require('playwright');
const BASE = `http://127.0.0.1:${process.argv[2] || 8741}/`;
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
(async () => {
  const b = await chromium.launch(), errs = [];
  const open = async route => { const c = await b.newContext({ viewport: { width: 1366, height: 768 } }), p = await c.newPage(); p.on('pageerror', e => errs.push(e.message));
    await p.route(u => !u.href.startsWith(BASE), r => r.abort());
    await p.addInitScript(r => { if (!sessionStorage.awsajSeen) { sessionStorage.awsajSeen = '1'; localStorage.awsaj_route = JSON.stringify(r); } }, route);
    await p.goto(BASE + 'index.html'); await p.waitForSelector('.xf, .hm2-foot', { timeout: 60000 }); await p.waitForTimeout(600); return p; };
  const hrefs = p => p.$$eval('#root .xf a[href]', a => a.map(x => x.href));
  await Promise.all([
    (async () => { const p = await open({ p: 'extra' }), L = new Set();
      for (const g of ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']) { await p.click(`[data-xf-g=${g}]`); (await hrefs(p)).forEach(h => L.add(h)); }
      const want = await p.evaluate(() => { const f = [], d = []; FLUENCY.years.forEach(y => { d.push(y.id); y.blocks.forEach(b => { if (!/supporting/i.test(b.n)) d.push(b.id); b.files.forEach(x => f.push(x.id)); }); });
        FLUENCY.trackers.files.forEach(x => f.push(x.id)); Object.values(FLUBOOST).flat().forEach(x => f.push(x.id)); Object.values(BOOST).flat().forEach(r => [...r.fb4, ...r.reason, ...r.stretch].forEach(x => f.push(x.id)));
        return f.map(x => 'https://drive.google.com/file/d/' + x + '/view').concat(d.map(x => 'https://drive.google.com/drive/folders/' + x)); });
      const miss = want.filter(h => !L.has(h)); ok(want.length > 1600 && !miss.length, `every Drive file is linked (${want.length}, missing ${miss.length})`);
      const docs = [...L].filter(h => h.startsWith(BASE + 'preview/')); ok(docs.length === 7, 'six lesson lists and the workbook'); for (const h of docs) ok((await p.request.head(h)).ok(), 'opens: ' + h);
      ok([...L].filter(h => /spreadsheets/.test(h)).length === 3, 'three mapping sheets');
      ok(!/\bYear \d|\bstill to be built/.test(await p.innerText('#xfPage')), 'US grades only');
      await p.click('[data-xf-std=G3]'); await p.waitForSelector('text=Tap a domain, then a standard'); ok(true, 'a grade opens its Standards tab'); })(),
    ...['fluency', 'boost', 'flashback', 'ccss'].map(async o => { const p = await open({ p: o }); ok(await p.isVisible('#xfPage') && /Extra files/.test(await p.innerText('.ma-crumbs')), 'the old address ' + o + ' opens Extra files');
      if (o === 'ccss') ok(await p.evaluate(() => document.getElementById('xf-cc').getBoundingClientRect().top < innerHeight / 2), 'ccss opens at the Common Core files'); }),
    (async () => { const p = await open({ p: 'howto' }); const t = await p.innerText('#xfHow'); ok(/Three pacings/.test(t) && !/Three strands|Fluency Bee|Flashback|\bYear \d/.test(t), 'How we teach: today’s words'); ok((await hrefs(p)).length > 200, 'its files and videos'); ok(await p.isVisible('[data-xf-companion]'), 'the guide companion'); })(),
    (async () => { const n = JSON.parse(await (await (await b.newContext()).request.get(BASE + 'lessons/index.json')).text()).lessons.length, t = await (await (await b.newContext()).request.get(BASE + 'about.html')).text(), f = x => '<b>' + x.toLocaleString('en-US') + '</b>';
      ok(t.includes(f(n) + '<span>lessons') && t.includes(f(n * 2) + '<span>student sheets'), `the About page has today’s count: ${n} lessons, ${n * 2} sheets`); })(),
    (async () => { const p = await open(null); await p.click('.hm2-foot [data-hm2-page=extra]'); await p.waitForSelector('#xfPage'); ok(true, 'the Home link opens it'); })()]);
  ok(!errs.length, 'no page errors: ' + errs.slice(0, 3)); console.log(`extra_files_test: ${pass} passed, ${fail} failed`); await b.close(); process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
