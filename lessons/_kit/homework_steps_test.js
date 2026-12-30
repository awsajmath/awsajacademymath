// Homework Steps windows, opened as a teacher opens them (Dec 2026): at its end every window says the answer, a real reason and a Class echo,
// and nothing on screen says "Point to".
//   node lessons/_kit/homework_steps_test.js [--n 25] [--seed 1] [--port 8977] [slug:hw-3 ...]      a server at the root of the site first: python3 -m http.server 8977
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const A = process.argv.slice(2), opt = (k, d) => { const i = A.indexOf('--' + k); return i < 0 ? d : +A.splice(i, 2)[1]; };
const N = opt('n', 25), PORT = opt('port', 8977), R = path.join(__dirname, '..', 'papers'); let seed = opt('seed', 1);
const rnd = () => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; };
const L = fs.readdirSync(R).filter(d => fs.existsSync(path.join(R, d, 'homework-core.json')) && fs.existsSync(path.join(R, '..', d, 'index.html'))).sort();
const Q = A.length ? A.slice() : Array.from({ length: N }, () => { const s = L[Math.floor(rnd() * L.length)], n = JSON.stringify(JSON.parse(fs.readFileSync(path.join(R, s, 'homework-core.json')))).split('"steps_detail"').length - 1; return s + ':hw-' + (1 + Math.floor(rnd() * Math.max(1, n))); });
const total = Q.length, bad = [];
(async () => {
  const b = await chromium.launch();
  await Promise.all([0, 1, 2].map(async () => {
    const p = await (await b.newContext({ viewport: { width: 1366, height: 768 } })).newPage();
    while (Q.length) {
      const id = Q.shift(), [slug, q] = id.split(':');
      try {
        await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=aplus&bar=simple`);
        await p.waitForFunction(() => window.AwsajSteps && AwsajSteps.ready, null, { timeout: 45000 });
        await p.evaluate(async q => { const S = AwsajSteps, it = S._item(q); if (!it) throw new Error('no such question'); const P = AwsajPlayer, i = P.slides.indexOf(it.el.closest('section')); if (i >= 0) P.nav.go(i); await new Promise(r => setTimeout(r, 300)); await S.open(q); }, q);
        await p.waitForTimeout(500); let point = '', r;
        for (let k = 0; k < 20; k++) {
          r = await p.evaluate(q => {
            const l = document.querySelector('.ps-layer'); if (!l) return null; const g = document.querySelector('#guide, .g3, .guide'), vis = e => !!e && e.getClientRects().length > 0 && getComputedStyle(e).visibility !== 'hidden';
            const flat = e => { const c = e.cloneNode(true); c.querySelectorAll('.ps-fd, .fd').forEach(x => x.prepend('/')); c.querySelectorAll('.st-sl').forEach(x => x.remove()); return c.textContent.replace(/\s+/g, ''); };
            const S = l.classList.contains('ps-short'), box = l.querySelector(S ? '.ps-know' : '.ps-say'), why = box && box.querySelector('.cpa-why'), ec = box && (S ? box.querySelector('.cpa-echo') : box), cards = l.querySelector(S ? '.ps-cards' : '.ps-steps, .ps-notes, ol') || l, G = LESSON.guideProblems[q];
            return { end: !S && !!box && vis(box) || /done/i.test((l.querySelector('.ps-stepnav .ps-nt') || {}).textContent || ''), txt: document.body.innerText, why: vis(why) && why.textContent, echo: vis(ec) && ec.textContent, all: flat(cards) + ' ' + (box ? flat(box) : ''), cards: flat(cards), ans: String(G.pans || '').replace(/^[a-d]\) |\s/g, ''), low: l.className, clip: (c => !!c && c.getBoundingClientRect().bottom > cards.getBoundingClientRect().bottom + 3)(cards.querySelector('.ps-cnow')) };
          }, q);
          if (!r) break; const m = /.{0,30}Point to (?!\S+ on the Rounding mountain).{0,40}/i.exec(r.txt); if (m && !point) point = m[0]; if (r.end) break;
          await p.keyboard.press('ArrowRight'); await p.waitForTimeout(350);
        }
        const F = [];
        if (!r || !r.end) F.push('its Steps never came to the end');
        else {
          if (!r.why) F.push('no reason'); if (!r.echo) F.push('no Class echo'); else if (/[\[\]*]/.test(r.echo)) F.push('a bracket in the Class echo'); if (point) F.push('"' + point.replace(/\s+/g, ' ') + '"'); if (r.clip) F.push('the last step is cut off');
          const has = s => s.toLowerCase().includes(r.ans.toLowerCase());
          if (r.ans && /\d/.test(r.ans) && !/\d(st|nd|rd|th)$/.test(r.ans) && r.ans.length < 14 && !has(r.all)) F.push('the answer ' + r.ans + ' is not in its words');
        }
        if (F.length) { bad.push(id); console.log('FAIL ' + id + ': ' + F.join('; ')); }
      } catch (e) { bad.push(id); console.log('FAIL ' + id + ': ' + e.message.split('\n')[0].slice(0, 160)); }
    }
  }));
  await b.close(); console.log(`homework Steps: ${total - bad.length} of ${total} windows are right`); process.exit(bad.length ? 1 : 0);
})();
