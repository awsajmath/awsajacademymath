// All steps in a tool's Show me, and every step before it (Tim, 26 Dec: the picture lay over the steps and the buttons fell off the
// bottom): the picture never lies over the words, every button is in sight, and only the words may scroll. Beside the slide (Slides,
// PDF, Both) and in the large window. Also the Steps window of a problem that Focus zooms in on.
//   NODE_PATH=$(npm root -g) node all_steps_test.js [port]
require('./teacher_view.js');
require('./tools_ready.js');
const { chromium } = require('playwright');
const PORT = process.argv[2] || 8000, SIZES = [[1238, 800], [1366, 768], [1024, 700], [1920, 1080]];
// lesson, problem, tool, view
const CASES = [
  ['g3-one-step-multiplication-and-division-word-problems', 'ido-0', 'barmodel', 'pdf'], ['g3-interpret-charts', 'warm-0', 'multchart', 'both'],
  ['g3-interpret-charts', 'warm-1', 'datatable', 'both'], ['g3-interpret-charts', 'warm-0', 'array', 'slides'], ['g3-interpret-charts', 'warm-3', 'column', 'slides'],
  ['g3-interpret-charts', 'warm-3', 'pvchart', 'pdf']];
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL', m); } };

// in the page: what is wrong with the tool as it stands
function faults() {
  const r = window.AwsajTK.live().pop().root, q = s => r.querySelector(s), R = e => e.getBoundingClientRect(), out = [];
  const P = R(q('.wy-pic')), D = R(q('.wy-dm')), M = R(q('.wy-main'));
  if (Math.min(P.right, D.right) - Math.max(P.left, D.left) > 4 && Math.min(P.bottom, M.bottom, D.bottom) - Math.max(P.top, D.top) > 4) out.push('the picture lies over the words');
  if (P.width < 100 || P.height < 50) out.push(`a tiny picture (${Math.round(P.width)} x ${Math.round(P.height)})`);
  for (const b of r.querySelectorAll('.wy-dm > button, .dm-nav button, .wy-mrow button')) {
    if (!b.offsetWidth) continue;
    const a = R(b); let l = 0, t = 0, x = innerWidth, y = innerHeight;
    for (let e = b.parentElement; e; e = e.parentElement) { const o = getComputedStyle(e); if (o.overflowX !== 'visible' || o.overflowY !== 'visible') { const g = R(e); l = Math.max(l, g.left); t = Math.max(t, g.top); x = Math.min(x, g.right); y = Math.min(y, g.bottom); } }
    if (l - a.left > 3 || t - a.top > 3 || a.right - x > 3 || a.bottom - y > 3) out.push('cut off: ' + b.textContent.trim());
  }
  const sc = [...r.querySelectorAll('.dm-all, .dm-card')].filter(e => e.scrollHeight > e.clientHeight + 2).length;
  for (let e = q('.wy-main'); e && e.id !== 'apdeck'; e = e.parentElement) if (/auto|scroll/.test(getComputedStyle(e).overflowY) && e.scrollHeight > e.clientHeight + 2) out.push('scrolls: ' + e.className);
  if (sc > 1) out.push('two scroll bars');
  return out;
}

(async () => {
  const b = await chromium.launch({ ignoreDefaultArgs: ['--hide-scrollbars'] }), jobs = CASES.slice();
  const open = async (L, w, h) => {
    const c = await b.newContext({ viewport: { width: w, height: h }, serviceWorkers: 'block', reducedMotion: 'reduce' }), p = await c.newPage(), er = []; p.on('pageerror', e => er.push(String(e).slice(0, 120)));
    await p.goto(`http://127.0.0.1:${PORT}/lessons/${L}/index.html?layout=aplus&bar=simple`, { waitUntil: 'domcontentloaded' });
    await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready && window.AwsajSteps && AwsajSteps.ready && window.AwsajTK, null, { timeout: 60000 }); await p.waitForTimeout(600);
    return { c, p, er };
  };
  const go = (p, q) => p.evaluate(k => { const N = AwsajNav.toc, t = typeof N === 'function' ? N() : N, it = t.flatMap(x => x.items).find(x => x.key === k); AwsajPlayer.nav.go(it.slide, it.pick != null ? it.pick : 0); }, q);
  await Promise.all([1, 2, 3].map(async () => {
    while (jobs.length) {
      const [L, key, k, view] = jobs.shift(), { c, p, er } = await open(L, 1366, 768);
      await go(p, key); await p.waitForTimeout(300); await p.evaluate(v => { const e = document.querySelector(`[data-lv=${v}]`); if (e) e.click(); }, view);
      const found = await p.evaluate(async k => {
        for (let i = 0; i < 20; i++) { await new Promise(r => setTimeout(r, 700)); const row = document.querySelector('.gbest-top[data-best]'); if (!row || !AwsajTK.probEl() || !AwsajTK.probEl().textContent.trim()) continue;      // the sheet is still opening
          const j = AwsajPlayer.bestParse(row, true).list.findIndex(x => x.k === k), g = row.querySelectorAll('.gbb')[j]; if (g) { g.click(); return true; } } return false;
      }, k); ok(found, `${L} ${key}: ${k} is a Best tool`); await p.waitForTimeout(700);
      for (const wide of [false, true]) {
        if (wide) {
          await p.setViewportSize({ width: 1366, height: 768 }); await p.waitForTimeout(400);
          const big = await p.evaluate(() => { const x = [...document.querySelectorAll('.tpl')].find(e => !e.hidden && e.getBoundingClientRect().width); if (x) x.click(); return !!x; });
          if (!big) { ok(view === 'both', `${k} ${view}: the tool has its large window button`); break; }      // Both has no room for the tool tabs
          await p.waitForTimeout(500);
        }
        for (const [w, h] of SIZES) {
          const T = `${k} (${L} ${key}) ${view} ${wide ? 'large window ' : ''}${w}x${h}: `;
          await p.setViewportSize({ width: w, height: h }); await p.waitForTimeout(350); await p.evaluate(() => AwsajTK.live().pop().root.querySelector('[data-mode=show]').click()); await p.waitForTimeout(150);
          let end = false; const bad = new Set();
          for (let i = 0; i < 40 && !end; i++) {
            (await p.evaluate(faults)).forEach(x => bad.add(x));
            end = await p.evaluate(() => { const r = AwsajTK.live().pop().root, a = r.querySelector('[data-dm=all]'), n = r.querySelector('[data-dm=next]'); (a || n).click(); return !!a; }); await p.waitForTimeout(end ? 250 : 60);
          }
          ok(!bad.size, T + 'one step at a time: ' + [...bad].join('; '));
          const s = await p.evaluate(() => { const r = AwsajTK.live().pop().root; return { n: r.querySelectorAll('.dm-all li').length, t: AwsajTK.live().pop().stp.list.length }; });
          ok(end && s.n === s.t, T + 'All steps lists every step'); const all = await p.evaluate(faults); ok(!all.length, T + 'all steps: ' + all.join('; '));
          // One step goes back to the last step, with its own card
          await p.evaluate(() => AwsajTK.live().pop().root.querySelector('[data-dm=allx]').click()); await p.waitForTimeout(150);
          ok(await p.evaluate(() => { const r = AwsajTK.live().pop().root; return !!r.querySelector('.dm-card') && !r.classList.contains('wy-all') && !r.classList.contains('wy-allside'); }), T + 'One step brings the step card back');
        }
      }
      ok(!er.length, `${L}: no page error ${er[0]}`); await c.close();
    }
  }));
  // Focus zooms the slide past its room: the Steps window stays between the pens, the Guide and the bars
  await Promise.all([[1366, 768], [1024, 700], [1920, 1080]].map(async ([w, h]) => {
    const { c, p } = await open('g3-fractions-on-a-number-line', w, h);
    for (const key of ['warm-0', 'warm-1', 'warm-3']) {
      await go(p, key); await p.waitForTimeout(800); await p.evaluate(() => document.querySelector('.g3show').click()); await p.waitForTimeout(700);
      const s = await p.evaluate(() => { const R = e => e && e.getBoundingClientRect(), x = R(document.querySelector('#pspop .ps-layer')), w = R(document.getElementById('wrap')), pen = R(document.getElementById('apPen')), deck = R(document.getElementById('apdeck')), n = R(document.querySelector('#pspop .ps-next'));
        return x && { in: x.left >= pen.right && x.right <= deck.left && x.top >= w.top && x.bottom <= w.bottom, next: n && n.width > 0 && n.bottom <= x.bottom && n.left >= x.left && n.right <= x.right }; });
      ok(s && s.in, `Steps window ${key} ${w}x${h}: inside the slide's room`); ok(s && s.next, `Steps window ${key} ${w}x${h}: Next step is in sight`);
      await p.evaluate(() => { const x = document.querySelector('#pspop .ps-x'); if (x) x.click(); }); await p.waitForTimeout(200);
    }
    await c.close();
  }));
  await b.close(); console.log(`all_steps_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
