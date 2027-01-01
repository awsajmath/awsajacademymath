// node print.js FOLDER OUT names...: checks that every question fits its box, then prints each page set as a PDF (no OUT: only the check)
const { chromium } = require('playwright'), [dir, out, ...names] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch(), todo = names.slice();
  await Promise.all([1, 2, 3].map(async () => {
    const p = await b.newPage({ viewport: { width: 900, height: 1200 } });
    for (let n; (n = todo.shift());) {
      await p.goto(`file://${dir}/${n}.html`); await p.evaluate(() => document.fonts.ready);
      const bad = await p.evaluate(() => {
        const o = [], R = e => e.getBoundingClientRect(), at = e => { const q = e.closest('.q'); return '#' + (q ? q.querySelector('.num').textContent : e.className); };
        document.querySelectorAll('.bx').forEach(x => { const r = R(x); x.querySelectorAll('.t, .t *:not(svg *), .wk, .wk *, .bh *').forEach(e => { const y = R(e); if (y.right > r.right - 2 || y.bottom > r.bottom - 1 || y.left < r.left) o.push(at(e) + ' past its box'); });
          const w = x.querySelector('.wk'), q = [...x.querySelectorAll('.t')].pop(); if (w && q && R(q).bottom > R(w).top - 2) o.push(at(q) + ' on its answer line'); });
        document.querySelectorAll('.qs').forEach(g => { const q = [...g.children]; q.forEach((a, i) => q.slice(i + 1).forEach(c => { const y = R(c); if ([a.lastChild, ...a.lastChild.querySelectorAll('*:not(svg *)')].map(R).some(x => x.width && x.right > y.left + 1 && x.left < y.right && x.bottom > y.top + 1 && x.top < y.bottom - 1)) o.push(at(a.lastChild) + ' on ' + at(c.lastChild)); })); });
        document.querySelectorAll('.page').forEach((g, i) => { if (g.scrollHeight > g.clientHeight + 1) o.push('page ' + (i + 1) + ' is too long'); });
        return [...new Set(o)]; });
      bad.forEach(x => console.log(n + ': ' + x));
      if (out) await p.pdf({ path: `${out}/${n}.pdf`, preferCSSPageSize: true, printBackground: true });
    }
  })); await b.close();
})();
