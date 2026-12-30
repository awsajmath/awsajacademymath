/* The repeated medium faults of Audit 3.0 (29 Dec 2026):
     Back        the browser's Back button goes from a grade page to the page before it, then Home, and never off the site
     PDF view    opened from an Extra Practice slide it shows that problem, and Slides goes back to that very slide
     sound       "Omar says ... Is Omar right?" has an English button that reads the slide's words
     tools       two of the same tool in a row say which is which; a second one that only looks different is not shown
     Show answer the "?" of a picture becomes the answer, the reason line gets its words, and Hide answer puts the slide back
   node lessons/_kit/handoff/team/tests/audit3_medium_test.js [port]       (needs a server at the repo root) */
const { chromium } = require('playwright'), B = `http://127.0.0.1:${+process.argv[2] || 8123}/`;
let bad = 0, good = 0; const ok = (c, m) => { if (c) good++; else { bad++; console.log('FAIL ' + m); } };
const open = async (b, slug, init) => { const p = await b.newPage({ viewport: { width: 1366, height: 768 } }); p.on('pageerror', e => ok(false, slug + ': ' + e)); if (init) await p.addInitScript(init);
  await p.goto(`${B}lessons/${slug}/?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajPlayer && AwsajPlayer.nav && window.AwsajMagic && window.AwsajShowPic); await p.evaluate(() => AwsajShowPic.ready); await p.waitForTimeout(900); return p; };
const go = async (p, n) => { await p.evaluate(n => AwsajPlayer.nav.go(n - 1), n); await p.waitForTimeout(500); };
const T = {
  back: async b => { const p = await b.newPage({ viewport: { width: 1366, height: 768 } }); await p.goto(B + 'README.md'); await p.goto(B + 'index.html'); await p.waitForFunction(() => window.__goto && document.getElementById('maTop')); await p.waitForTimeout(500);
    const at = () => p.evaluate(() => location.pathname + ' ' + localStorage.awsaj_route); for (const g of ['1', '4', 'PK']) { await p.evaluate(g => window.__goto({ g }), g); await p.waitForTimeout(400); }
    for (const w of ['{"g":"4"}', '{"g":"1"}', 'null']) { await p.goBack(); await p.waitForTimeout(400); const a = await at(); ok(a === '/index.html ' + w, `Back: ${a}, not ${w}`); }
    await p.goForward(); await p.waitForTimeout(400); ok(/"1"/.test(await at()), 'Forward: grade 1 again'); },
  pdf: async b => { const p = await open(b, 'g2-scaling'); await go(p, 21); const tab = n => p.locator('button:visible', { hasText: new RegExp(`^\\s*${n}\\s*$`) }).first().click();
    await tab('PDF'); await p.waitForFunction(() => document.querySelector('.sfocus'), null, { timeout: 20000 }); await p.waitForTimeout(800); const q = await p.evaluate(() => { const m = AwsajPlayer.nav.sheetQ(); return m && !!m.xp; }); ok(q, 'PDF view: an Extra Practice problem is picked');
    await tab('Slides'); await p.waitForTimeout(700); const n = await p.evaluate(() => AwsajPlayer.nav.cur() + 1); ok(n === 21, 'Slides goes back to slide 21, not ' + n); },
  sound: async b => { const p = await open(b, 'g3-compare-and-order-mixed-numbers', () => { window.said = []; window.SpeechSynthesisUtterance = function (t) { this.text = t; }; Object.defineProperty(window, 'speechSynthesis', { value: { getVoices: () => [{ name: 'Test', lang: 'en-US' }], cancel() { }, addEventListener() { }, speak(u) { said.push(u.text); setTimeout(() => u.onend(), 20); } } }); });
    await p.evaluate(() => AwsajWordProblem.ready); await go(p, 14); const on = await p.evaluate(() => [...document.querySelectorAll('section.on .wp-b')].filter(x => !x.hidden).map(x => x.dataset.wp).join()); ok(on === 'en', 'claim: English button alone, got ' + on);
    await p.locator('section.on .wp-b[data-wp=en]').click(); await p.waitForTimeout(300); const s = await p.evaluate(() => said.join(' ')); ok(s === 'Amna says 3 and 1 tenth is less than 2 and 9 tenths. Do you agree?', 'claim is read: ' + s);
    ok(!(await p.evaluate(() => AwsajPlayer.slides[10].querySelector('.wp-b'))), 'no button on "Write < or >"'); },
  tools: async b => { const row = p => p.evaluate(() => [...document.querySelectorAll('.gbest-top .gbb:not(.gbecho) .gbt')].map(x => [x.childNodes[0].textContent, (x.querySelector('.gbtell') || {}).textContent || ''])); let two = 0;
    for (const s of ['g1-non-unit-fractions', 'g1-mixed-review-16', 'g2-add-and-subtract-1s']) { const p = await open(b, s), n = await p.evaluate(() => Math.min(26, AwsajPlayer.slides.length));
      for (let i = 1; i <= n; i++) { await p.evaluate(n => AwsajPlayer.nav.go(n - 1), i); await p.waitForTimeout(90); const r = (await row(p)).map(x => x.join(' | ')); two += /\| \S/.test(r.join()); ok(new Set(r).size === r.length, `${s} ${i}: the same tool twice: ${r}`); } await p.close(); }
    ok(two > 2, 'two of one tool are told apart: ' + two); },
  answer: async b => { const p = await open(b, 'g1-solve-one-step-word-problems-within-20-using-bar-models'), T = () => p.evaluate(() => [...document.querySelectorAll('section.on svg text')].filter(t => getComputedStyle(t).visibility !== 'hidden').map(t => t.textContent).join(' ')), tog = () => p.evaluate(() => AwsajPlayer.answer.toggle());
    await go(p, 8); const was = await T(); await tog(); await p.waitForTimeout(500); const now = await T(); await tog(); await p.waitForTimeout(400); ok(/\?/.test(was) && !/\?/.test(now) && /13/.test(now), `"?" becomes 13: ${was} > ${now}`); ok(await T() === was, 'Hide answer puts the "?" back');
    const q = await open(b, 'g3-subtract-two-fractions'); await go(q, 17); await q.evaluate(() => AwsajPlayer.answer.toggle()); await q.waitForTimeout(500); ok(/still ninths/.test(await q.evaluate(() => (document.querySelector('section.on .wline') || {}).textContent)), 'the reason line has its words'); },
};
(async () => { const b = await chromium.launch(); await Promise.all(Object.keys(T).map(k => T[k](b).catch(e => ok(false, k + ': ' + e)))); await b.close(); console.log(`audit3_medium_test: ${good} passed, ${bad} failed`); process.exit(bad ? 1 : 0); })();
