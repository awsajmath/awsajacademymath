// S18 (Tim, 11 Dec): a number sentence on a printed sheet that wraps onto 2 or more lines gets clear space between its
// lines (line-height 2.1), where the problem has room. Used by wrap_space.py; prints one JSON line per page:
//   {"file": f, "units": [i, ...]}   i = index of the <span class="u ..."> among all span.u of the page (document order)
//   node wrap_space.js PORT files...    (a static server at the repo root)
'use strict';
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
(async () => {
  const [port, ...files] = process.argv.slice(2);
  const b = await chromium.launch(); const pg = await b.newPage();
  for (const f of files) {
    await pg.goto(`http://localhost:${port}/${f}`, { waitUntil: 'load' }); await pg.waitForTimeout(250);
    const units = await pg.evaluate(() => {
      const lines = el => {                     // text lines of a unit (a stacked fraction or an answer box is part of its line)
        const fs = parseFloat(getComputedStyle(el).fontSize), ys = [];
        const add = r => { const y = r.top + r.height / 2; if (!ys.some(z => Math.abs(z - y) < fs * 0.9)) ys.push(y); };
        const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let n;
        while ((n = w.nextNode())) { if (!n.textContent.trim() || n.parentElement.closest('.sfrac,.box,.dstrip,svg')) continue;
          const rg = document.createRange(); rg.selectNodeContents(n); [...rg.getClientRects()].filter(r => r.width > 1).forEach(add); }
        el.querySelectorAll('.box,.dstrip,.sfrac').forEach(x => { if (!x.parentElement.closest('.box,.dstrip,.sfrac')) add(x.getBoundingClientRect()); });
        return ys.length;
      };
      const over = el => { let c = el; while (c && !c.classList.contains('pbody')) { if (c.scrollHeight > c.clientHeight + 1 && getComputedStyle(c).overflow !== 'visible') return true; c = c.parentElement; }
        if (c && c.scrollHeight > c.clientHeight + 1) return true; const cell = el.closest('.cell'); if (!cell) return false;
        const r = cell.getBoundingClientRect(); return [...cell.querySelectorAll('*')].some(x => { const q = x.getBoundingClientRect(); return q.height > 0 && q.bottom > r.bottom + 1; }); };
      const all = [...document.querySelectorAll('span.u')], out = [];
      all.forEach((u, i) => {
        if (!u.closest('p.ans') || !/\d/.test(u.textContent) || lines(u) < 2) return;
        u.style.lineHeight = '2.1';
        // room: nothing leaves its cell, the cell stays inside its planned block and the block inside the page body
        const cell = u.closest('.cell'), blk = u.closest('.blk'), body = u.closest('.pbody');
        const inside = (a, z) => !a || !z || a.getBoundingClientRect().bottom <= z.getBoundingClientRect().bottom + 1;
        const blkOk = !blk || [...blk.querySelectorAll('.cell')].every(c => inside(c, blk));
        if (over(u) || !blkOk || !inside(blk, body) || (body && body.scrollHeight > body.clientHeight + 1)) { u.style.lineHeight = ''; return; }   // no room: leave it
        out.push(i);
      });
      return out;
    });
    console.log(JSON.stringify({ file: f, units }));
  }
  await b.close();
})();
