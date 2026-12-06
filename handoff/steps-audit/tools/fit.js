// node fit.js PORT slug:q ... : with the Guide panel open at 1366x768, the goal line and the current step fully visible on every step (DEV=dir routes probsteps)
const { chromium } = require('playwright'), path = require('path');
const [PORT, ...items] = process.argv.slice(2);
const FIT = () => { const box = document.querySelector('.ps-layer'); if (!box) return null; const nl = box.querySelector('.ps-notes'), g = nl && nl.querySelector('.ps-goal'), n = nl && nl.querySelector('.ps-note.ps-now');
  if (!nl || !n) return { why: 'no notes' }; const a = nl.getBoundingClientRect(), sc = box.querySelector('.ps-scroll').getBoundingClientRect(), gr = g ? g.getBoundingClientRect() : null, r = n.getBoundingClientRect();
  const inside = x => x.top >= Math.max(a.top, sc.top) - 1 && x.bottom <= Math.min(a.bottom, sc.bottom) + 1;
  const cut = [...nl.querySelectorAll('.ps-note')].filter(x => { const q = x.getBoundingClientRect(); return gr && q.top < gr.bottom - 1 && q.bottom > gr.bottom + 1; }).length;
  const out = [...nl.querySelectorAll('.ps-note')].filter(x => { const q = x.getBoundingClientRect(); return q.bottom <= (gr ? gr.bottom : a.top) + 1 || q.top >= a.bottom - 1; }).length;
  return { cut, gap: gr ? Math.round(gr.top - a.top) : 0, st: Math.round(nl.scrollTop), out, side: box.classList.contains('ps-side'), tight: nl.classList.contains('ps-tight'), goal: !g || inside(gr), note: inside(r) && (!gr || r.top >= gr.bottom - 1) }; };
(async () => {
  const b = await chromium.launch(); let bad = 0;
  for (const it of items) { const [slug, q] = it.split(':');
    const p = await b.newPage({ viewport: { width: 1366, height: 768 } });
    if (process.env.DEV) for (const f of ['probsteps.js', 'probsteps.css']) await p.route('**/player/' + f + '*', r => r.fulfill({ path: path.join(process.env.DEV, f), contentType: f.endsWith('js') ? 'text/javascript' : 'text/css' }));
    await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html`);
    await p.waitForFunction(() => window.AwsajSteps && window.AwsajSteps.ready, null, { timeout: 60000 });
    await p.evaluate(() => { const g = document.getElementById('guide'); if (g && !g.classList.contains('open')) window.AwsajPlayer.guide(true); });
    await p.evaluate(q => { const e = document.querySelector(`[data-q="${q}"]`), s = e && e.closest('section'), i = window.AwsajPlayer.slides.indexOf(s); if (i >= 0) window.AwsajPlayer.nav.go(i); }, q);
    await p.waitForTimeout(500); await p.evaluate(q => window.AwsajSteps.open(q), q); await p.waitForTimeout(600);
    const M = (await p.evaluate(() => window.AwsajSteps.state())).total, res = [];
    for (let k = 0; k < M; k++) { await p.waitForTimeout(500); const f = await p.evaluate(FIT); res.push(f); if (!f || !f.goal || !f.note || (f.st > 0 && f.gap > 1) || f.cut) bad++; if (k < M - 1) await p.evaluate(() => window.AwsajSteps.next()); }
    console.log(slug, q, res.map((f, i) => `${i + 1}:${f && f.side ? 'S' : 's'}g${f && f.gap}s${f && f.st}o${f && f.out}${f && f.cut ? 'C!' : ''}${f && f.tight ? 'T' : ''}${f && f.goal ? '' : 'g!'}${f && f.note ? '' : 'n!'}`).join(' '));
    if (process.env.SHOT) await p.screenshot({ path: process.env.SHOT + '-' + slug + '_' + q + '.png' });
    await p.close(); }
  console.log('bad', bad); await b.close();
})();
