// The Challenge button of every unit (Tim, 25 Dec; home/challenge.js, home/pacing.js, lessons/challenge/).
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/challenge_test.js PORT
// 1 every unit of every grade shows one button, whose pop-up names that unit and links 3 files that are there;
// 2 the pop-up closes (x, Escape, a tap outside, the button again); 3 on a phone nothing is cut;
// 5 the last unit of every domain with a domain assessment also has the domain's explain pages, Version A and B, and no test row has them;
// 4 On the board: one slide that fills the board, its picture loads, and no answer is in the page.
require('./teacher_view.js');
const { chromium } = require('playwright'), PORT = process.argv[2] || 8123, U = `http://localhost:${PORT}/`;
let bad = 0; const ok = (c, m) => { if (!c) bad++; console.log((c ? 'ok   ' : 'FAIL ') + m); };
(async () => {
  const b = await chromium.launch(), errs = [];
  const page = async (g, w) => { const p = await b.newPage({ viewport: { width: w, height: 900 } }); p.on('pageerror', e => errs.push(g + ': ' + e.message));
    await p.addInitScript(() => { window.AWSAJ_TODAY = '2027-02-22'; }); await p.goto(U + 'index.html'); await p.evaluate(g => localStorage.setItem('awsaj_route', JSON.stringify({ g })), g); await p.reload(); await p.waitForSelector('.un .pc-cell', { timeout: 30000 }); await p.waitForTimeout(800); return p; };
  const idx = await (await fetch(U + 'lessons/challenge/index.json')).json(), seen = new Set(), exs = new Set();
  const one = async g => {
    const p = await page(g, 1366), r = await p.evaluate(async idx => {
      const W = ms => new Promise(r => setTimeout(r, ms)), out = [], ids = [], xs = [], q = s => [...document.querySelectorAll(s)];
      for (let i = 0; i < q('.do .pc-cell').length; i++) { q('.do .pc-cell')[i].click(); await W(60);
        for (let j = 0; j < q('.un .pc-cell').length; j++) { q('.un .pc-cell')[j].click(); await W(40);
          const L = document.querySelector('[data-unit-lessons]'), id = L ? L.dataset.unitLessons : '', B = q('[data-challenge]'), more = !L || id === 'other';
          if (!more && (B.length !== 1 || B[0].dataset.challenge !== id)) out.push(id + ': ' + B.length + ' buttons');
          for (const b of B) {   // More lessons: one button for each unit that is too small for its own heading
          b.scrollIntoView({ block: 'center', behavior: 'instant' }); await W(60); b.click(); for (let k = 0; k < 40 && !document.querySelector('#chPop .ch-r'); k++) await W(25);
          const P = document.querySelector('#chPop'); if (!P || !P.querySelector('.ch-r')) { out.push(id + ': no pop-up'); continue; }
          const x = [...P.querySelectorAll('.ch-e a')].map(x => x.getAttribute('href')), last = document.querySelector('[data-block-stop]'); if (x.length !== (last ? 4 : 0) || x.some(h => !/domain-.*\/explain-(pre|post)(-key)?\.pdf$/.test(h))) out.push(id + ': explain pages ' + x.length); xs.push(...x);
          if (/^explain:/.test(b.dataset.challenge)) { P.querySelector('.ch-x').click(); continue; }
          const a = [...P.querySelectorAll('.ch-r:not(.ch-v) a')].map(x => x.getAttribute('href')), u = b.dataset.challenge, t = idx[u];
          if (!t || a.length !== 3 || a.some(h => !h.includes(t[0])) || !P.innerText.includes(more ? b.innerText.split(': ')[1] : document.querySelector('.pc-uh>b').innerText)) out.push(u + ': wrong pop-up');
          ids.push(u); P.querySelector('.ch-x').click(); if (document.querySelector('#chPop')) out.push(id + ': did not close'); } } }
      if (document.querySelector('.ab3-in a[href*="explain-"]')) out.push('explain page on a test row'); return { out, ids, xs };
    }, idx);
    r.ids.forEach(i => seen.add(i)); r.xs.forEach(h => exs.add(h)); ok(!r.out.length && r.ids.length > 5, `${g}: ${new Set(r.ids).size} units with the right pop-up ${r.out.slice(0, 5)}`); await p.close();
  };
  const phone = async () => {
    const p = await page('G4', 390), B = p.locator('[data-challenge]');
    await B.click(); await p.waitForSelector('#chPop .ch-r');
    const o = await p.evaluate(() => { const r = document.querySelector('#chPop').getBoundingClientRect(); return { in: r.left >= 0 && r.right <= innerWidth + 1, cut: [...document.querySelectorAll('#chPop a,[data-challenge]')].filter(e => e.scrollWidth > e.clientWidth + 1 || e.getBoundingClientRect().right > innerWidth + 1 || e.getBoundingClientRect().height < 32).length }; });
    ok(o.in && !o.cut, 'phone: the button and the pop-up fit');
    await p.keyboard.press('Escape'); ok(!await p.locator('#chPop').count(), 'Escape closes it');
    await B.click(); await p.mouse.click(5, 5); ok(!await p.locator('#chPop').count(), 'a tap outside closes it');
    await B.click(); await B.click(); ok(!await p.locator('#chPop').count(), 'the button again closes it'); await p.close();
  };
  const board = async () => {
    for (const t of ['g4/fractions-b', 'pk/numbers-0-to-5']) { const p = await b.newPage({ viewport: { width: 1366, height: 768 } }); p.on('pageerror', e => errs.push(t + ': ' + e.message));
      await p.goto(U + 'lessons/paper/?src=lessons/challenge/' + t + '.json'); await p.waitForSelector('#stage .pp-full img', { state: 'attached', timeout: 30000 }); await p.waitForTimeout(2500);
      const o = await p.evaluate(() => { const S = document.querySelectorAll('#stage>section'), i = document.querySelector('.pp-full img'), a = i.getBoundingClientRect(), s = S[0].getBoundingClientRect(); return { n: S.length, w: i.naturalWidth, fill: Math.abs(a.width - s.width) < 3 && Math.abs(a.height - s.height) < 3, bar: getComputedStyle(document.querySelector('.pp-full>.bar')).display }; });
      ok(o.n === 1 && o.w === 1920 && o.fill && o.bar === 'none', `${t} on the board: one slide that fills it ${JSON.stringify(o)}`); await p.close(); }
  };
  const files = async () => { const miss = [], F = Object.values(idx).flatMap(t => ['.pdf', '-key.pdf', '.webp', '.json'].map(e => t[0] + e));   // 4 at a time: the small server drops more
    await Promise.all([0, 1, 2, 3].map(async () => { while (F.length) { const f = F.shift(); if (!(await fetch(U + 'lessons/challenge/' + f, { method: 'HEAD' })).ok) miss.push(f); } })); ok(!miss.length, 'every file is there ' + miss.slice(0, 4)); };
  const explain = async () => { const miss = []; for (const h of exs) if (!(await fetch(new URL(h, U), { method: 'HEAD' })).ok) miss.push(h); ok(exs.size === 112 && !miss.length, `${exs.size} of 112 explain pages and keys reached ${miss.slice(0, 3)}`); };
  const J = [...'PK,K,G1,G2,G3,G4,G5'.split(',').map(g => () => one(g)), phone, board, files]; await Promise.all([0, 1, 2].map(async () => { while (J.length) await J.shift()(); }));
  await explain();
  ok(Object.keys(idx).every(i => seen.has(i)), `${seen.size} units on the Standard calendar; every task is reached ${Object.keys(idx).filter(i => !seen.has(i))}`);
  ok(!errs.length, 'no page errors ' + errs.slice(0, 3)); await b.close(); console.log(bad ? bad + ' failed' : 'all passed'); process.exit(bad ? 1 : 0);
})();
