// The right panel's switch, Guide | Support | Tools (Tim, 22 Dec; aplus.js render / renderToolsHome, coach.css):
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/panel_switch_test.js PORT
// Tools with no problem picked: the most used tools and the tool menu; with a problem: the same best tools as the Guide's row;
// open tools on the second row only while Tools is chosen, counted on the switch; Add; closing the last tool goes back to the
// page of tools; the folded deck opens again; nothing in the bar overlaps, in the three looks and at four sizes.
'use strict';
require('./teacher_view.js');
const { chromium } = require(['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } }));
const PORT = process.argv[2] || 8841, SLUG = 'g3-area-as-multiplication';
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
async function run(b, look, W, H) {
  const p = await b.newPage({ viewport: { width: W, height: H } }), L = `${look} ${W}x${H}`; p.setDefaultTimeout(15000);
  p.on('pageerror', e => ok(false, `${L}: page error ${e.message}`)); await p.route(/workers\.dev/, r => r.abort());
  const tap = async (s, ms = 450) => { await p.locator(s).first().click(); await p.waitForTimeout(ms); };
  const tabS = id => `#apTabs .ap-tab[data-id="${id}"]`;
  const bar = async n => { const bad = await p.evaluate(() => {
    const v = [...document.querySelectorAll('#apPins .ap-tab, #apTsz, #apCollapse')].concat(document.querySelector('#apdeck').classList.contains('tb-one') ? [...document.querySelectorAll('#apScroll .ap-tab')] : [])
      .map(e => [e.dataset.id || e.id, e.getBoundingClientRect()]).filter(x => x[1].width > 0), D = document.querySelector('#apTabbar').getBoundingClientRect(), o = [];
    v.forEach(([a, r], i) => { if (r.left < D.left - 1 || r.right > D.right + 1) o.push(a + ' outside'); if (r.height < 41) o.push(a + ' small'); v.slice(i + 1).forEach(([c, q]) => { if (r.left < q.right - 1 && q.left < r.right - 1 && r.top < q.bottom - 1 && q.top < r.bottom - 1) o.push(a + ' over ' + c); }); });
    document.querySelectorAll('#apPins .tn').forEach(e => { if (e.offsetWidth && e.scrollWidth > e.clientWidth + 1) o.push('cut ' + e.textContent); });
    return o; }); ok(!bad.length, `${L} ${n}: ${bad.join(', ')}`); };
  const st = () => p.evaluate(() => { const s = document.querySelector('#apScroll').getBoundingClientRect(); return { a: AwsajAplus.state().active, row: s.height > 0, n: (document.querySelector('.ap-tab[data-id=tools] .tbadge') || {}).textContent, home: [...document.querySelectorAll('#apToolsHome .th-b span')].map(e => e.textContent), menu: document.querySelectorAll('#apToolsHome .th-m').length }; });
  await p.goto(`http://localhost:${PORT}/lessons/${SLUG}/index.html?layout=aplus&bar=simple`);
  await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready); await p.waitForTimeout(2000);
  await p.evaluate(l => { document.documentElement.dataset.look = l; }, look); await bar('title');
  await tap(tabS('tools')); let s = await st();
  ok(s.a === 'tools' && !s.row && s.home.length === 5 && s.menu > 20, `${L}: no problem picked: most used tools and the menu ${JSON.stringify(s)}`);
  for (let i = 0; i < 12; i++) { await p.keyboard.press('ArrowRight'); await p.waitForTimeout(120); }
  await p.waitForTimeout(600); s = await st();
  const g = await p.evaluate(() => [...document.querySelectorAll('#guideBody .gbest-top .gbb:not(.gbecho):not(.planned)')].map(b => (b.querySelector('.gbt') || b).textContent.replace(/^[^A-Za-z]+/, '').trim()));
  ok(g.length > 1 && s.home.join() === g.concat('All tools').join() && !s.menu, `${L}: the problem's best tools ${s.home} vs ${g}`);
  await tap('#apToolsHome .th-b', 900); s = await st(); ok(/^tool:/.test(s.a) && s.row && s.n === '1', `${L}: the first tool opens ${JSON.stringify(s)}`); await bar('one tool');
  await tap(tabS('tools')); s = await st(); ok(s.a === 'tools' && !s.home.includes(g[0]), `${L}: pick another, the open one not offered ${s.home}`);
  await tap('#apToolsHome .th-b', 900); await tap('.ap-add'); await tap('#apToolsHome .th-b', 900); s = await st(); ok(s.n === '3', `${L}: three open ${s.n}`); await bar('three tools');
  await tap(tabS('guide')); s = await st(); ok(s.a === 'guide' && !s.row && s.n === '3', `${L}: Guide hides the row, keeps the count ${JSON.stringify(s)}`); await bar('guide, three open');
  await tap(tabS('support')); s = await st(); ok(s.a === 'support' && !s.row, `${L}: Support`);
  await tap(tabS('tools')); s = await st(); ok(/^tool:/.test(s.a) && s.row, `${L}: Tools comes back to the last tool`);
  await tap('#apCollapse', 600); await tap(tabS('tools'), 600); ok(await p.evaluate(() => !AwsajAplus.state().collapsed), `${L}: Tools opens the folded deck`);
  await tap(tabS('guide')); await tap(tabS('tools'));
  for (let i = 0; i < 3; i++) { if (!await p.locator('#apScroll .ap-tab.on .tx').count()) await tap('#apScroll .ap-tab:not(.closing)'); await tap('#apScroll .ap-tab.on .tx', 600); }
  s = await st(); ok(s.a === 'tools' && !s.row && !s.n, `${L}: the last tool closed, the page of tools ${JSON.stringify(s)}`);
  await p.close();
}
(async () => {
  const b = await chromium.launch();
  for (const set of [[['light', 1600, 900], ['dark', 1440, 900]], [['lavender', 1280, 720], ['light', 1920, 1080]]]) await Promise.all(set.map(a => run(b, ...a).catch(e => ok(false, `${a}: crashed ${e.message.slice(0, 200)}`))));
  await b.close(); console.log(`panel_switch_test: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
