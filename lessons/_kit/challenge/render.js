// one grade: node render.js g4 -> lessons/challenge/g4/<unit>.pdf (student page), <unit>-key.pdf (teacher page), <unit>.png (the slide)
// Fails when words or drawings run out of their page. Run by build.py.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const g = process.argv[2], B = path.join(__dirname, 'build'), O = path.join(__dirname, '../../challenge', g);
  fs.mkdirSync(O, { recursive: true });
  const b = await chromium.launch(), bad = [];
  const over = pg => pg.evaluate(() => [...document.querySelectorAll('section')].flatMap(s => {
    const R = s.getBoundingClientRect(), foot = s.querySelector('.foot,.pf').getBoundingClientRect(), o = [];
    s.querySelectorAll('.in *,.work *,.fur *,.gr *,.ans *,.say').forEach(e => { const r = e.getBoundingClientRect(); if (r.right > R.right - 20 || (r.bottom > foot.top + 1 && !e.closest('.foot'))) o.push(e.tagName); });
    const w = s.classList.contains('page') && s.querySelector('.work');
    if (w) { const q = w.getBoundingClientRect(), k = [...w.children].map(c => c.getBoundingClientRect()); if (k[0].top < q.top - 1 || k[k.length - 1].bottom > q.bottom + 1) o.push('work'); }
    return o.length ? [s.id + ' runs out of its page: ' + [...new Set(o)].slice(0, 4)] : [];
  }));
  const open = async (f, w, h) => { const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1.5 }); await p.goto('file://' + path.join(B, `${g}-${f}.html`)); await p.waitForSelector('body[data-ready]', { state: 'attached' }); bad.push(...await over(p)); return p; };
  const name = id => id.replace(/^[spt]-/, '').replace(new RegExp('^' + g + '-'), '');
  const s = await open('slides', 1280, 720);
  for (const x of await s.$$('section')) await x.screenshot({ path: path.join(O, name(await x.getAttribute('id')) + '.png') });
  const p = await open('papers', 794, 1122), ids = await p.$$eval('section', a => a.map(e => e.id));
  for (const id of ids) {
    await p.evaluate(id => document.querySelectorAll('section').forEach(e => { e.style.display = e.id === id ? '' : 'none'; e.style.pageBreakAfter = 'auto'; }), id);
    await p.pdf({ path: path.join(O, name(id) + (id[0] === 't' ? '-key' : '') + '.pdf'), format: 'A4', printBackground: true, pageRanges: '1' });
  }
  await b.close();
  if (bad.length) { console.error(bad.join('\n')); process.exit(1); }
  console.log(g, ids.length / 2, 'tasks');
})();
