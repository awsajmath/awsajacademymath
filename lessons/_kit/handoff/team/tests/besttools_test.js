// The ★ Best tools row in the Guide (handoff/team/BESTTOOLS.md; written again on 30 Dec for Guide D, which holds the row in Must say).
//   node lessons/_kit/handoff/team/tests/besttools_test.js [PORT] [slug ...]          (the site served from its top folder)
// In a few lessons, on a slide of each part (a Warm-up box, I Do, We Do, You Do, Exit) and in the PDF view, at 1920x1080 and
// 1366x768: one Guide, one row on the screen, above Say, with its heading; the buttons are this problem's tools in their order,
// numbered from 1 with no gap, easy to touch, none cut off; a press opens that tool with its picture; the Support tab has its
// card; the teacher print names the tools as text, with no buttons; no page errors.
// (That a tool opens with the problem's numbers and ends on its answer: tool_check.js before each publish, and the showme tests.)
'use strict';
require('./teacher_view.js');
require('./tools_ready.js');
const { chromium } = require('playwright');
const A = process.argv.slice(2), PORT = +(A.find(a => /^\d+$/.test(a)) || 8991), SL = A.filter(a => !/^\d+$/.test(a));
const LESSONS = SL.length ? SL : ['k-part-whole-model', 'g3-fractions-on-a-number-line', 'g5-multiply-fractions-by-fractions', 'g1-add-equal-groups', 'g2-understand-the-denominators-of-unit-fractions'];
let passes = 0, fails = 0; const ok = (c, m) => { if (c) passes++; else { fails++; console.log('  FAIL', m); } };
// the row a teacher sees (.g3mtb in Must say); the problem's list itself is in the hidden .gbest-top
const row = p => p.evaluate(() => {
  const R = [...document.querySelectorAll('.g3must .g3mt')].filter(e => e.offsetWidth), r = R[0]; if (!r) return { rows: 0 };
  const g = document.getElementById('guide').getBoundingClientRect(), B = [...r.querySelectorAll('.g3mtb')].filter(b => b.offsetWidth), q = B.map(b => b.getBoundingClientRect()), say = document.querySelector('.g3must .g3m-say'), h = r.querySelector('.g3mth2');
  return { rows: R.length, head: !!h && /Best tools/.test(h.textContent), n: B.length, names: B.map(b => b.lastElementChild.textContent), want: AwsajPlayer.bestParse(document.querySelector('.gbest-top[data-best]')).list.map(c => c.k), nums: B.map(b => +b.querySelector('.g3mtn').textContent),
    low: Math.min(...q.map(x => x.height)), out: q.filter(x => x.left < g.left - 1 || x.right > g.right + 1 || x.top < g.top || x.bottom > innerHeight).length, cut: B.filter(b => b.scrollWidth > b.clientWidth + 2).length, above: !say || q.every(x => x.bottom <= say.getBoundingClientRect().top + 2),
    guides: [...document.querySelectorAll('#guide')].filter(x => x.offsetWidth > 50).length };
});
(async () => {
  const b = await chromium.launch();
  for (const [w, h] of [[1920, 1080], [1366, 768]]) for (const slug of LESSONS) {
    const p = await b.newPage({ viewport: { width: w, height: h } }), errs = [], at = `${slug} ${w}`; p.on('pageerror', e => errs.push(String(e).slice(0, 160)));
    await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
    try {
      await p.goto(`http://127.0.0.1:${PORT}/lessons/${slug}/index.html?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready && window.AwsajTK, null, { timeout: 40000 }); await p.waitForTimeout(500);
      await p.evaluate(() => AwsajPlayer.guide(true)); await p.waitForTimeout(500);
      const items = await p.evaluate(() => { const T = typeof AwsajNav.toc === 'function' ? AwsajNav.toc() : AwsajNav.toc, all = T.flatMap(t => t.items).filter(i => i.slide != null); return ['warm-', 'ido-', 'wedo-', 'youdo-', 'exit-'].map(k => all.find(i => String(i.key).startsWith(k))).filter(Boolean).map(i => ({ key: i.key, slide: i.slide, pick: i.pick != null ? i.pick : -1 })); });
      ok(items.length >= 4, `${at}: a problem in each part (${items.map(i => i.key)})`);
      for (const it of items) {
        await p.evaluate(i => AwsajPlayer.nav.go(i.slide, i.pick), it); await p.waitForTimeout(450); const r = await row(p), t = `${at} ${it.key}`;
        if (!r.rows) { ok(false, `${t}: no Best tools row`); continue; }
        ok(r.rows === 1 && r.guides === 1, `${t}: one Guide with one row (${r.rows}, ${r.guides})`); ok(r.head, `${t}: the heading Best tools`); ok(r.above, `${t}: the row stands above Say`);
        ok(r.n >= r.want.length && r.want.length >= 1, `${t}: a button for each of the problem's tools, then the extra ones (${r.names} / ${r.want})`);
        ok(r.nums.every((n, i) => n === i + 1) && r.nums.length === r.n, `${t}: numbered from 1 with no gap (${r.nums})`);
        ok(r.low >= 32 && !r.out && !r.cut, `${t}: easy to touch and none cut off (${Math.round(r.low)} px high, ${r.out} out, ${r.cut} cut)`);
        if (it !== items[1] && it !== items[3]) continue;
        for (let j = 0; j < r.n; j++) {
          await p.evaluate(() => { window.__pre = new Set(AwsajTK.live()); }); await p.locator('.g3must .g3mtb').nth(j).click();
          const o = await p.waitForFunction(() => AwsajTK.live().find(c => !window.__pre.has(c) && c.root && c.root.isConnected && c.root.getBoundingClientRect().height > 200), null, { timeout: 9000 }).then(() => p.evaluate(() => { const c = AwsajTK.live().find(c => !window.__pre.has(c) && c.root.isConnected), v = c.v.box.getBoundingClientRect(); return { key: c.key, w: v.width, h: v.height }; })).catch(() => null);
          ok(o && (j >= r.want.length || o.key === r.want[j]) && o.w > 90 && o.h > 90 && o.w * o.h > 25000, `${t}: button ${j + 1}, ${r.names[j]}, opens ${r.want[j] || 'its tool'} with its picture (${JSON.stringify(o)})`);
          await p.evaluate(() => AwsajAplus.activate('guide')); await p.waitForTimeout(350);
        }
      }
      await p.evaluate(() => AwsajAplus.activate('support')); await p.waitForTimeout(400);
const sup = await p.evaluate(() => [...document.querySelectorAll('#apSupport .g3supsec')].filter(x => x.offsetWidth).length); ok(sup >= 1, `${at}: the Support tab has its card (${sup} parts)`);
      await p.evaluate(() => AwsajAplus.activate('guide'));
      const doc = await p.evaluate(() => AwsajNav.teacherDoc('lesson', 'cards')); ok(/Best tools:<\/b> 1\. /.test(doc) && !/class="gbb/.test(doc), `${at}: the teacher print lists the Best tools as text`);
      await p.evaluate(() => AwsajAplus.setView('pdf')); await p.waitForFunction(() => AwsajPlayer.sheetPages().length, null, { timeout: 20000 }); await p.waitForTimeout(900);
      await p.evaluate(() => AwsajPlayer.nav.sheet(AwsajPlayer.sheetMap.find(m => /^youdo-/.test(m.q)))); await p.waitForTimeout(900); const s = await row(p); ok(s.rows === 1 && s.n >= 1 && !s.out, `${at}: the PDF view has the problem's row too (${JSON.stringify(s)})`);
    } catch (e) { ok(false, `${at}: ${String(e).slice(0, 200)}`); }
    ok(!errs.length, `${at}: no page errors (${errs.slice(0, 2)})`); await p.close();
  }
  await b.close(); console.log(`besttools_test: ${passes} passed, ${fails} failed`); process.exit(fails ? 1 : 0);
})();
