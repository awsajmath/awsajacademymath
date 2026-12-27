// "Say the tens first" box for Arabic speakers in the Support tab (Tim, 25 Dec; lessons/player/tensfirst.js).
//   node lessons/_kit/handoff/team/tests/tens_first_test.js PORT     (python3 -m http.server PORT from the repo root)
require('./teacher_view.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), PORT = process.argv[2] || 8123;
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL', m); } };
async function open(b, slug, q = '', init) {
  const p = await b.newPage({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block' });
  p.on('pageerror', e => ok(false, `${slug} page error ${e.message}`)); if (init) await p.addInitScript(init);
  await p.goto(`http://localhost:${PORT}/lessons/${slug}/?layout=aplus&bar=simple${q}`);
  await p.waitForFunction(() => window.AwsajPlayer && AwsajPlayer.nav && window.AwsajGuide3 && window.AwsajTensFirst && window.AwsajStems && AwsajStems.ansShown);
  await p.waitForTimeout(700); await p.click('.ap-tab[data-id="support"]'); return p;
}
// every slide: the box is there exactly when the problem has a number and an ELL part; it says the right words and fits
async function walk(b, slug, q, want, init) {
  const p = await open(b, slug, q, init), n = await p.evaluate(() => AwsajPlayer.slides.length); let seen = 0;
  for (let i = 0; i < n; i++) {
    await p.evaluate(i => AwsajPlayer.show(i), i); await p.waitForTimeout(90);
    const r = await p.evaluate(() => { const T = AwsajTensFirst, all = [...document.querySelectorAll('.tf1')], e = all[0];
      return { n: T.here() ? T.number() : '', ell: !!document.querySelector('#apSupport .g3sec-ell'), count: all.length, shown: e ? e.dataset.n : '', text: e ? e.innerText : '', wide: !!e && e.scrollWidth > e.clientWidth + 1,
        inEll: !e || !!e.closest('#apSupport .g3sec-ell') }; });
    ok(r.shown === (r.ell ? r.n : '') && r.count <= 1 && r.inEll && !r.wide, `${slug} slide ${i + 1}: ${JSON.stringify(r)}`);
    if (r.shown) { seen++; ok(r.text.includes(`says ${r.shown[1]} and ${r.shown[0]}0`) && r.text.includes(`writes ${r.shown[1]}${r.shown[0]}`), `${slug} slide ${i + 1} words: ${r.text}`); }
  }
  ok(want ? seen > 0 : !seen, `${slug}${q}: ${seen} boxes, expected ${want ? 'some' : 'none'}`); await p.close();
}
(async () => {
  const b = await chromium.launch(), p = await open(b, 'k-count-from-50-to-100');
  const CASES = { '45': '45', 'Read 38.': '38', '145': '', '4.5': '', '3:45': '', '3/45': '', '45%': '', '1,045': '', '40': '', '33': '', '14': '', '40, 14, 72': '72', '45 000': '', '45, 46': '45' };
  for (const [t, want] of Object.entries(CASES)) { const got = await p.evaluate(t => AwsajTensFirst.good(t), t); ok(got === want, `"${t}" gave "${got}", expected "${want}"`); }
  const all = await p.evaluate(() => { const r = []; for (let t = 2; t < 10; t++) for (let o = 1; o < 10; o++) r.push(AwsajTensFirst.box('' + t + o).innerText); return r; });
  ok(all.length === 72 && all.every(t => !/undefined/.test(t)), 'every number has its words'); await p.close();
  await Promise.all([
    walk(b, 'k-count-from-50-to-100', '', true), walk(b, 'g1-10s-and-1s-on-the-number-line-to-100', '', true), walk(b, 'g2-count-in-fractions-on-a-number-line', '', true),
    walk(b, 'g3-round-to-the-nearest-10', '&pw=grade', false).catch(e => ok(false, e.message)), walk(b, 'g3-round-to-the-nearest-10', '&pw=counting-place-value', true).catch(e => ok(false, e.message))]);
  const s = await open(b, 'g3-round-to-the-nearest-10', '', () => localStorage.setItem('awsaj_pathway', 'intervention')); ok(await s.evaluate(() => AwsajTensFirst.here()), 'Intervention saved as the pathway'); await s.close();
  await b.close(); console.log(`tens_first: ${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})();
