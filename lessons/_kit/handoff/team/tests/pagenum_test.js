// Kid-friendly page numbers (Tim, 6 Dec, style B; lessons/_kit/page_numbers.py): on printed STUDENT pages the page number
// is the number alone (no "Page", no "of N") in a solid blue circle; assessments keep "Page n of N". S10 (Tim, 9 Dec): it
// moves from the bottom right to the top right (pages printed before S10 still have it at the bottom right; both pass).
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/pagenum_test.js PORT
// A sample from every grade (PK4 to G5) and every printed form:
//  - lesson sheets and Extra Practice (lessons/<slug>/sheet.html, extra.html, as printed to sheet.pdf / extra.pdf),
//  - the paper player's print view: warm-ups and homework (Core and Support, student and key), an exit ticket, a homework
//    with its optional extra page,
//  - unit assessments and keys, and intervention strand tests (must keep "Page n of N" and no circle).
// Each page: the number alone, a 11.5 to 12 mm blue (#2b6cb0) circle, inside the page, overlapping nothing in the header
// or the page body.
'use strict';
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const path = require('path'), fs = require('fs');
const PORT = process.argv[2] || 8000, BASE = `http://localhost:${PORT}/`;
const ROOT = path.resolve(__dirname, '../../../../..');
let pass = 0, fail = 0;
const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };

const GR = ['pk', 'k', 'g1', 'g2', 'g3', 'g4', 'g5'];
const lessons = fs.readdirSync(path.join(ROOT, 'lessons')).sort();
const pick = (g, f, n) => lessons.filter(d => d.startsWith(g + '-') && fs.existsSync(path.join(ROOT, 'lessons', d, f))).filter((d, i, a) => i % Math.max(1, Math.floor(a.length / n)) === 0).slice(0, n);
const papers = fs.readdirSync(path.join(ROOT, 'lessons', 'papers')).sort();
const pp = g => papers.filter(d => d.startsWith(g + '-') && fs.existsSync(path.join(ROOT, 'lessons', 'papers', d, 'homework-core.json')));

const kid = [], adult = [];
for (const g of GR) {
  pick(g, 'sheet.html', 2).forEach(d => kid.push(`lessons/${d}/sheet.html`));
  pick(g, 'extra.html', 1).forEach(d => kid.push(`lessons/${d}/extra.html`));
  const P = pp(g), s = P[Math.floor(P.length / 2)];
  if (s) for (const k of ['homework-core', 'homework-support', 'warmup-core', 'warmup-support'])
    kid.push(`lessons/paper/?src=lessons/papers/${s}/${k}.json&print=sheet.html`), k === 'homework-core' && kid.push(`lessons/paper/?src=lessons/papers/${s}/${k}.json&view=key&print=sheet.html`);
  const ex = P.find(d => fs.existsSync(path.join(ROOT, 'lessons', 'papers', d, 'exit.json')));
  if (ex) kid.push(`lessons/paper/?src=lessons/papers/${ex}/exit.json&print=sheet.html`);
}
kid.push('lessons/paper/?src=lessons/papers/k-part-whole-model/homework-core.json&print=sheet.html');      // has its extra page
const tests = fs.readdirSync(path.join(ROOT, 'lessons', 'tests')).filter(d => /^(pk|k|g[1-5])-/.test(d)).sort();
for (const g of GR) { const t = tests.find(d => d.startsWith(g + '-') && fs.existsSync(path.join(ROOT, 'lessons', 'tests', d, 'standard-pre-key.html')));
  if (t) adult.push(`lessons/tests/${t}/standard-pre.html`, `lessons/tests/${t}/standard-pre-key.html`); }
// intervention: its strand pre/post tests are assessments ("Page n of N"); its steps are the lessons' own sheets (above)
fs.readdirSync(path.join(ROOT, 'lessons', 'tests')).filter(d => d.startsWith('strand-')).sort().slice(0, 3)
  .forEach(d => adult.push(`lessons/tests/${d}/A.html`, `lessons/tests/${d}/B-key.html`));

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 900, height: 1200 } });
  const look = async u => {
    await p.goto(BASE + u);
    await p.waitForFunction(() => window.__done, null, { timeout: 30000 }).catch(() => {});
    await p.waitForTimeout(300);
    return p.evaluate(() => [...document.querySelectorAll('.page')].map(pg => {
      const mm = 96 / 25.4, P = pg.getBoundingClientRect(), pn = pg.querySelector('.pn'); if (!pn) return { t: null };
      const c = pn.getBoundingClientRect(), cs = getComputedStyle(pn);
      let hit = '';
      // S10 (Tim, 9 Dec): the number is now in the header (top right), so the header boxes that hold it are skipped, and a
      // full-width title counts only by its ink (its text rects)
      const ov = q => q.width && q.height && q.left < c.right - 0.5 && q.right > c.left + 0.5 && q.top < c.bottom - 0.5 && q.bottom > c.top + 0.5;
      pg.querySelectorAll('.pbody *, .phead *').forEach(e => { if (hit || e === pn || e.contains(pn) || pn.contains(e)) return;
        if (e.matches('.phead .title, .phead .ttl')) { const tw = document.createTreeWalker(e, NodeFilter.SHOW_TEXT), rg = document.createRange(), rs = []; while (tw.nextNode()) { rg.selectNodeContents(tw.currentNode); rs.push(...rg.getClientRects()); } if (rs.some(ov)) hit = 'text of ' + e.className; return; }
        if (e.closest('.phead .title, .phead .ttl')) return;
        if (ov(e.getBoundingClientRect())) hit = e.tagName + '.' + e.className; });
      const top = pg.querySelector('.pbody').getBoundingClientRect().top;
      if (pn.closest('.phead') && c.bottom > top) hit = hit || 'below the top of the page body';
      return { t: pn.textContent, d: +(c.width / mm).toFixed(1), bg: cs.backgroundColor, in: c.bottom <= P.bottom && c.right <= P.right, hit };
    }));
  };
  const counts = {};
  for (const u of kid) {
    const r = await look(u), kind = /paper\//.test(u) ? (u.match(/(homework|warmup|exit)/) || [])[1] + (/view=key/.test(u) ? ' key' : '') : u.endsWith('extra.html') ? 'extra' : 'sheet';
    counts[kind] = (counts[kind] || 0) + r.length;
    ok(r.length > 0, `${u}: has pages`);
    r.forEach((x, i) => ok(x.t === String(i + 1) && x.d >= 11.4 && x.d <= 12.1 && x.bg === 'rgb(43, 108, 176)' && x.in && !x.hit,
      `${u} page ${i + 1}: the number alone in the blue circle, inside the page, over nothing (${JSON.stringify(x)})`));
  }
  for (const u of adult) {
    const r = await look(u);
    counts['assessment'] = (counts['assessment'] || 0) + r.length;
    r.forEach((x, i) => ok(x.t === `Page ${i + 1} of ${r.length}` && x.bg !== 'rgb(43, 108, 176)', `${u} page ${i + 1}: an assessment keeps "Page n of N" (${JSON.stringify(x)})`));
  }
  console.log('pages checked by form:', JSON.stringify(counts));
  await b.close();
  console.log(`${pass} passed, ${fail} failed`);
  process.exit(fail ? 1 : 0);
})();
