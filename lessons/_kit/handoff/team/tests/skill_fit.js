// Mastery skill pages: does every problem fit its place on the page (and on the answer key), with pictures big enough to read?
//   python3 -m http.server PORT  (at the repo root), then  node lessons/_kit/handoff/team/tests/skill_fit.js PORT [slug start]
require('./teacher_view.js');
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const PORT = process.argv[2] || 8123, ONLY = process.argv[3] || '', DIR = path.join(__dirname, '../../../..');
const Q = fs.readdirSync(DIR).filter(d => d.startsWith(ONLY) && fs.existsSync(path.join(DIR, d, 'mastery.js')) && /"skill":\[/.test(fs.readFileSync(path.join(DIR, d, 'mastery.js'), 'utf8')));
const all = Q.length; let bad = 0, small = 0;
const look = () => { const o = [], pg = document.querySelector('.msk'), mm = document.querySelector('.msk').getBoundingClientRect().width / 210, F = pg.querySelector('.ms-ft').getBoundingClientRect();
  if (F.bottom > pg.getBoundingClientRect().bottom - 2) o.push('the page is too long');
  pg.querySelectorAll('.msk-c').forEach(c => { const R = c.getBoundingClientRect(), n = +c.querySelector('.ms-n').textContent, pr = c.querySelector('.pr'), rg = document.createRange(); rg.selectNodeContents(pr); const p = rg.getBoundingClientRect(), a = c.querySelector('.ms-art svg'), k = c.querySelector('.ms-key');
    if (p.right > R.right + 1) o.push(`${n} words ${((p.right - R.right) / mm).toFixed(0)} mm too wide`);
    const low = Math.max(p.bottom, k ? k.getBoundingClientRect().bottom : 0); if (low > R.bottom + 1.5 * mm) o.push(`${n} words ${((low - R.bottom) / mm).toFixed(0)} mm too tall`);
    if (a) { const v = a.viewBox.baseVal, q = a.getBoundingClientRect(), z = Math.min(q.width / v.width, q.height / v.height) / mm; if (q.bottom > R.bottom + 2 * mm) o.push(`${n} picture past its place`); if (z < (pg.matches('.iskey') ? .09 : .15)) o.push(`${n} picture small: ${z.toFixed(2)}`); }
    else if (!k) { const room = (R.bottom - p.bottom) / mm; if (room < 4) o.push(`${n} room to work ${room.toFixed(0)} mm`); } });
  return o; };
(async () => { const b = await chromium.launch(), rep = {}; await Promise.all([0, 1, 2, 3, 4, 5].map(async () => { const p = await b.newPage({ viewport: { width: 1000, height: 1200 } });
  while (Q.length) { const l = Q.shift(); for (const k of ['print', 'key']) { await p.goto(`http://127.0.0.1:${PORT}/lessons/mastery/?l=${l}&${k}&skill`); await p.waitForFunction(() => window.__report); const o = await p.evaluate(look); if (o.length) { bad++; rep[l + ' ' + k] = o; } } } }));
  await b.close(); Object.keys(rep).sort().forEach(k => console.log(k + ': ' + rep[k].join('; '))); console.log(`${all} lessons, ${bad} pages with a fault`); process.exit(bad ? 1 : 0); })();
