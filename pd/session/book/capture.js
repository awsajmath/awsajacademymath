// Takes the pictures of the site that the PD book uses, into ../img/book-*.jpg (1600 x 900 page, 2x).
// Run: node capture.js [name ...]. DAY = the day the site thinks it is.
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs');
const ROOT = path.join(__dirname, '../../..'), OUT = path.join(__dirname, '../img'), DAY = process.env.DAY || '2027-01-03';
const TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json', png: 'image/png', jpg: 'image/jpeg', svg: 'image/svg+xml', woff2: 'font/woff2', webp: 'image/webp', pdf: 'application/pdf' };
const H = 'http://site.test/', LES = H + 'lessons/g3-find-the-rule-in-an-input-output-table/?layout=aplus&bar=simple';
const LEN = LES.replace('g3-find-the-rule-in-an-input-output-table', 'k-measure-length-using-objects');
const GROUPS = { name: 'Ms Sara', grades: ['G3'], groups: [{ id: 'g1', name: 'Tigers', path: 'grade', grade: 'G3', pace: 'Standard' }, { id: 'g2', name: 'Falcons', path: 'grade', grade: 'G3', pace: 'Priority' }, { id: 'g3', name: 'Lions', path: 'iv', strand: 'fractions-decimals-percentages', start: 'G1', follow: 'G3' }] };
// a button by its first words (the k-th that shows)
const tap = (q, t, k = 0) => q.evaluate(([t, k]) => { const a = [...document.querySelectorAll('button,a,[role=tab]')].filter(e => e.offsetParent && e.innerText.trim().replace(/\s+/g, ' ').startsWith(t)); if (!a[k]) throw Error('no button ' + t); a[k].click(); }, [t, k]);
const lab = (q, t) => q.evaluate(t => { const a = [...document.querySelectorAll('button')].filter(e => e.getClientRects().length && e.getBoundingClientRect().top > 0 && e.getBoundingClientRect().left > 0 && (e.getAttribute('aria-label') || e.title || '').startsWith(t)); if (!a[0]) throw Error('no label ' + t); a[0].click(); }, t);
const exact = (q, t) => q.evaluate(t => { const a = [...document.querySelectorAll('button,a,[role=tab]')].filter(e => e.getClientRects().length && e.innerText.trim().replace(/\s+/g, ' ') === t); if (!a[0]) throw Error('no exact ' + t); a[0].click(); }, t);
const w = (q, ms) => q.waitForTimeout(ms);
const setup = async (q, n) => { await tap(q, 'Start'); await w(q, 700); await q.fill('input[placeholder*="Noor"]', 'Ms Sara');
  await q.evaluate(() => { const a = [...document.querySelectorAll('button')].filter(e => e.offsetParent && e.innerText.trim() === '3'); a[a.length - 1].click(); }); await w(q, 400);
  for (let i = 1; i < n; i++) { await tap(q, 'Next'); await w(q, 700); } };
const we = async q => { await tap(q, 'We Do'); await w(q, 1300); };
// name: [groups set?, address, what to do, page height]
const SHOTS = {
  'home-start': [0, H], 'setup1': [0, H, q => setup(q, 1)], 'setup3': [0, H, q => setup(q, 3)],
  'setup4': [0, H, async q => { await setup(q, 3); await tap(q, 'Make my groups now'); await w(q, 700); await tap(q, '+ Add a group'); await w(q, 700); await tap(q, '+ Add a group'); }],
  'home': [1, H], 'myteaching': [1, H, q => tap(q, 'My Teaching'), 2000], 'delgroups': [1, H, async q => { await tap(q, 'My Teaching'); await w(q, 900); await tap(q, 'My groups'); await w(q, 700); await q.locator('[data-act=delgroups]').click(); }], 'week': [1, H, q => tap(q, 'Get this week ready')],
  'lesson': [1, H, q => tap(q, 'Lesson')], 'show': [1, H, async q => { await tap(q, 'Lesson'); await w(q, 600); await exact(q, 'Extra'); }],
  'grouppop': [1, H, async q => { await tap(q, 'Lesson'); await w(q, 600); await tap(q, 'Group'); }],
  'grade': [1, H, q => q.evaluate(() => [...document.querySelectorAll('button')].filter(e => e.offsetParent && e.innerText.trim() === '3')[0].click())],
  'strand': [1, H + 'lessons/intervention/fractions-decimals-percentages/'],
  'assessments': [1, H, q => tap(q, 'Assessments')], 'help': [1, H, q => tap(q, '? Help').catch(() => tap(q, 'Help')).catch(() => q.click('text=Help'))],
  'feedback': [1, H, q => q.evaluate(() => { const a = [...document.querySelectorAll('button,a,div')].filter(e => e.innerText && e.innerText.trim() === 'Feedback'); a[a.length - 1].click(); })],
  'paper': [1, H, async q => { await q.evaluate(() => { const a = [...document.querySelectorAll('button,a')].filter(e => e.offsetParent && e.innerText.trim() === 'Paper'); a[a.length - 1].click(); }); await w(q, 2500); }],
  'player': [1, LES, we], 'showme': [1, LES, async q => { await we(q); await tap(q, 'Show me'); await w(q, 2500); }],
  'support': [1, LES, async q => { await we(q); await q.click('.ap-tab[data-id=support]'); await q.mouse.move(700, 800); await w(q, 700); }],
  'plus': [1, LES.replace('g3-find-the-rule-in-an-input-output-table', 'g4-subtract-two-mixed-numbers'), async q => { await we(q); await tap(q, 'Next'); await w(q, 1200); await lab(q, 'More for this problem: '); }],
  'tool': [1, LES.replace('g3-find-the-rule-in-an-input-output-table', 'g4-subtract-two-mixed-numbers'), async q => { await we(q); await q.click('.ap-tab[data-id=tools]'); await w(q, 900); await tap(q, '1 '); await w(q, 2500); await q.mouse.move(700, 800); }],
  'npstrip': [1, LEN, async q => { await we(q); await q.click('.ap-tab[data-id=support]'); await w(q, 900); await q.evaluate(() => { const a = [...document.querySelectorAll('button')].filter(e => e.getClientRects().length && /On the board/.test(e.innerText)); a[0].scrollIntoView({ block: 'center' }); }); await q.mouse.move(700, 800); await w(q, 700); }],
  'npboard': [1, LEN, async q => { await we(q); await q.keyboard.press('w'); await w(q, 900); }],
  'groups3': [1, LES, async q => { await tap(q, '3 groups'); await w(q, 1200); }], 'who': [1, LES, async q => { await tap(q, '3 groups'); await w(q, 1200); await tap(q, 'Who does what'); }],
  'print': [1, LES, async q => { await tap(q, 'Print'); await w(q, 9000); }],
  'nf': [1, H + 'number-fluency.html'], 'nfgoal': [1, H + 'number-fluency.html', async q => { await q.evaluate(() => { localStorage['awsajNF:set'] = '{"cgoal":true}'; }); await q.reload(); await w(q, 2500);
    await q.evaluate(() => { const a = [...document.querySelectorAll('button,a')].filter(e => e.getClientRects().length && /Start today/i.test(e.innerText)); a[0].click(); }); await w(q, 3500);
    await q.click('text=50 s in all'); await w(q, 1500); await q.click('text=Start the round'); await w(q, 1000); for (let i = 0; i < 16; i++) { await q.clock.runFor(5000); } await w(q, 1500); await q.mouse.click(800, 806); await w(q, 1200); }],
};
(async () => {
  const want = process.argv.slice(2), names = Object.keys(SHOTS).filter(n => !want.length || want.includes(n));
  fs.mkdirSync(OUT, { recursive: true }); const b = await chromium.launch(); let i = 0;
  const work = async () => { while (i < names.length) { const n = names[i++], [g, u, f, h] = SHOTS[n];
    const c = await b.newContext({ viewport: { width: 1600, height: h || 900 }, deviceScaleFactor: 2, timezoneId: 'Asia/Qatar' });
    await c.clock.install({ time: new Date(DAY + 'T08:00:00+03:00') });
    if (g) await c.addInitScript(s => { try { if (!localStorage.awsaj_my_teaching_v1) localStorage.awsaj_my_teaching_v1 = s; } catch (e) { } }, JSON.stringify(GROUPS));
    await c.route('**/*', r => { const x = new URL(r.request().url()); if (x.host !== 'site.test') return r.abort(); let p = path.join(ROOT, decodeURIComponent(x.pathname)); if (p.endsWith('/')) p += 'index.html';
      if (!fs.existsSync(p)) return r.fulfill({ status: 404, body: '' }); r.fulfill({ body: fs.readFileSync(p), contentType: TYPE[p.split('.').pop()] || 'application/octet-stream' }); });
    const q = await c.newPage(); let ok = 'ok';
    try { await q.goto(u); await w(q, 3200); if (f) { await f(q); await w(q, 1400); } } catch (e) { ok = 'FAILED ' + e.message.split('\n')[0]; }
    await q.screenshot({ path: path.join(OUT, 'book-' + n + '.jpg'), type: 'jpeg', quality: 86 }); console.log(n, ok); await c.close(); } };
  await Promise.all([1, 2, 3, 4, 5].map(work)); await b.close();
})();
