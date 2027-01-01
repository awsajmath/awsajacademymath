// The Family page buttons (Tim, 26 Dec; home/pacing.js, lessons/intervention/pathway.js, lessons/_kit/family/build.js).
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/family_test.js PORT
// 1 every unit of every grade shows its own Family page button, the last unit of a domain (or the domain itself) also the domain's;
// 2 every step of every Intervention strand shows its own, on the strand page and in the home app (Geometry);
// 3 every page in lessons/family/index.json is reached and its PDF is there; 4 every button beside it shows a black tip;
// 5 on a phone nothing is cut.
require('./teacher_view.js');
const { chromium } = require('playwright'), PORT = process.argv[2] || 8123, U = `http://localhost:${PORT}/`;
let bad = 0; const ok = (c, m) => { if (!c) bad++; console.log((c ? 'ok   ' : 'FAIL ') + m); };
(async () => {
  const b = await chromium.launch(), errs = [], idx = await (await fetch(U + 'lessons/family/index.json')).json(), seen = new Set();
  const page = async (g, w) => { const p = await b.newPage({ viewport: { width: w, height: 900 } }); p.on('pageerror', e => errs.push(g + ': ' + e.message));
    await p.addInitScript(() => { window.AWSAJ_TODAY = '2027-02-22'; }); await p.goto(U + 'index.html'); await p.evaluate(g => localStorage.setItem('awsaj_route', JSON.stringify({ g })), g); await p.reload(); await p.waitForSelector('.un .pc-cell', { timeout: 30000 }); await p.waitForTimeout(800); return p; };
  // the tip a button shows on hover: gold title and words under it
  const tips = async (p, sel, name) => { const L = p.locator(sel), n = await L.count(), out = []; let shown = 0;
    for (let i = 0; i < n; i++) { const e = L.nth(i); if (!await e.isVisible()) continue; shown++; await e.scrollIntoViewIfNeeded(); await p.waitForTimeout(400); await p.mouse.move(2, 2); await e.hover(); const t = await p.waitForFunction(() => { const t = document.getElementById('awTip'); return t && !t.hidden && t.innerText.trim().length > 25; }, null, { timeout: 4000 }).catch(() => null); if (!t) out.push((await e.innerText()).slice(0, 30)); }
    ok(shown && !out.length, `${name}: ${shown} buttons with a pop-up explanation ${out}`); };
  const grade = async g => { const p = await page(g, 1366), r = await p.evaluate(async () => {
      const W = ms => new Promise(r => setTimeout(r, ms)), out = [], ids = [], q = s => [...document.querySelectorAll(s)];
      for (let i = 0; i < q('.do .pc-cell').length; i++) { q('.do .pc-cell')[i].click(); await W(60);
        for (let j = 0; j < q('.un .pc-cell[data-gp-unit]').length; j++) { q('.un .pc-cell[data-gp-unit]')[j].click(); await W(40);
          const L = document.querySelector('[data-unit-lessons]'), id = L ? L.dataset.unitLessons : '', F = q('.pc-uh [data-family]'), I = F.map(e => e.dataset.family), d = I.filter(x => x.split('.').length === 2);
          if (id && (I[0] !== id || I.length - d.length !== 1)) out.push(id + ': ' + I);
          if (d.length > 1) out.push(id + ': ' + d);
          F.forEach(e => { if (!/^Family page: /.test(e.title) || e.target !== '_blank') out.push(e.dataset.family + ': no words'); ids.push([e.dataset.family, e.getAttribute('href')]); }); } }
      return { out, ids }; });
    r.ids.forEach(([i, h]) => { if (!idx[i] || h !== 'lessons/tests/view.html?paper=lessons/family/' + idx[i][0]) r.out.push(i + ' ' + h); seen.add(i); });
    ok(!r.out.length && r.ids.length > 5, `${g}: ${new Set(r.ids.map(x => x[0])).size} family pages ${r.out.slice(0, 5)}`);
    if (g === 'G3') { await p.locator('.do .pc-cell').nth(1).click(); await p.locator('.un [data-gp-unit]:not([data-gp-unit=other])').last().click(); await p.waitForTimeout(500); await tips(p, '.pc-uh a, .pc-uh button', 'G3 unit heading'); }
    await p.close(); };
  const strand = async (s, home) => { const p = await b.newPage({ viewport: { width: 1366, height: 900 } }); p.on('pageerror', e => errs.push(s + ': ' + e.message));
    if (home) { await p.goto(U + 'index.html'); await p.evaluate(() => localStorage.setItem('awsaj_route', '{"g":"G3"}')); await p.reload(); await p.waitForSelector('.un .pc-cell', { timeout: 30000 });   // Intervention, then the strand's button in the top bar
      await p.getByText('Intervention', { exact: true }).first().click(); await p.waitForTimeout(600); await p.getByText('Shapes', { exact: true }).first().click(); await p.waitForTimeout(1500); }
    else await p.goto(U + `lessons/intervention/${s}/`); await p.waitForSelector('.pc-uh .pc-fam', { state: 'attached', timeout: 30000 }); await p.waitForTimeout(500);
    const L = await p.evaluate(() => { const H = [...document.querySelectorAll('.pc-uh[data-u]')]; return { none: H.filter(h => h.querySelectorAll('.pc-fam').length !== 1).length, a: [...document.querySelectorAll('.pc-fam')].map(e => [e.dataset.family, e.href, e.title]) }; });
    const wrong = L.a.filter(([i, h, t]) => !idx[i] || h !== U + 'lessons/tests/view.html?paper=lessons/family/' + idx[i][0] || !/^Family page: /.test(t)); L.a.forEach(x => seen.add(x[0]));
    ok(!L.none && !wrong.length, `${s}${home ? ' in the home app' : ''}: ${new Set(L.a.map(x => x[0])).size} steps ${wrong.slice(0, 2)}`);
    if (s === 'geometry') { await p.waitForFunction(() => window.AwsajTips && window.AwsajHowto); await p.waitForTimeout(400); await tips(p, '.pc-uh a, .pc-uh button', 'strand page heading'); } await p.close(); };
  const phone = async () => { const p = await page('G4', 390); await p.locator('.un [data-gp-unit]:not([data-gp-unit=other])').last().click(); await p.waitForTimeout(400);
    const o = await p.evaluate(() => [...document.querySelectorAll('.pc-uh a,.pc-uh button')].filter(e => { const r = e.getBoundingClientRect(); return r.right > innerWidth + 1 || r.left < 0 || r.height < 32 || e.scrollWidth > e.clientWidth + 1; }).length); ok(!o, 'phone: the buttons fit'); await p.close(); };
  const S = [...new Set(Object.keys(idx).filter(i => i.includes('/')).map(i => i.split('/')[0]))];
  const files = async () => { const F = Object.values(idx).map(t => t[0]), miss = []; await Promise.all([0, 1, 2, 3].map(async () => { while (F.length) { const f = F.shift(), r = await fetch(U + 'lessons/family/' + f, { method: 'HEAD' }); if (!r.ok || +r.headers.get('content-length') < 9000) miss.push(f); } })); ok(!miss.length, 'every PDF is there ' + miss.slice(0, 4)); };
  const J = [...'PK,K,G1,G2,G3,G4,G5'.split(',').map(g => () => grade(g)), ...S.map(s => () => strand(s)), () => strand('geometry', true), phone, files]; await Promise.all([0, 1, 2].map(async () => { while (J.length) await J.shift()(); }));
  const lost = Object.keys(idx).filter(i => !seen.has(i)); ok(!lost.length && Object.keys(idx).length === 170, `${seen.size} of ${Object.keys(idx).length} pages have a button ${lost}`);
  ok(!errs.length, 'no page errors ' + errs.slice(0, 3)); await b.close(); console.log(bad ? bad + ' failed' : 'all passed'); process.exit(bad ? 1 : 0);
})();
