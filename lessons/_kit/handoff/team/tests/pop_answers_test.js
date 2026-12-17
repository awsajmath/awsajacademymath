// Answers after the big view (Tim 16 Dec): on an answer slide, a tap on a problem opens the big view and shows its answer;
// after Close the slide's answers are back as they were before the tap (only those the class reached with Next).
//   python3 -m http.server PORT (repo root)   then   node lessons/_kit/handoff/team/tests/pop_answers_test.js PORT
const { chromium } = require('playwright');
const PORT = process.argv[2] || '8000', BASE = `http://127.0.0.1:${PORT}/`;
let passes = 0, fails = 0; const failList = [];
const ok = (c, m) => { if (c) { passes++; console.log('ok   ' + m); } else { fails++; failList.push(m); console.log('FAIL ' + m); } };
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1366, height: 768 } }), errs = [];
  p.on('pageerror', e => errs.push(String(e)));
  try {
    await p.goto(BASE + 'lessons/g1-introduction-to-parts-and-whole/index.html?layout=aplus&bar=simple#slide=2'); await p.waitForTimeout(3000);
    const i = await p.evaluate(() => window.AwsajPlayer.slides.findIndex(s => s.querySelector('.ylist.ans .a')));
    await p.evaluate(i => window.AwsajPlayer.nav.go(i), i); await p.waitForTimeout(1200);
    const st = () => p.evaluate(() => [...document.querySelector('#stage section.on').querySelectorAll('.ylist.ans .a')].map(x => x.classList.contains('stephide') ? 0 : 1).join(''));
    ok(await st() === '0000', 'You Do answers: every answer starts hidden');
    await p.evaluate(() => document.getElementById('next').click()); await p.waitForTimeout(500);
    ok(await st() === '1000', 'Next shows answer 1');
    const r = await p.evaluate(() => { const q = document.querySelectorAll('#stage section.on .ylist li')[2].getBoundingClientRect(); return { x: q.x + q.width * 0.3, y: q.y + q.height / 2 }; });
    await p.mouse.click(r.x, r.y); await p.waitForTimeout(1000);
    ok(await p.evaluate(() => document.body.classList.contains('popopen')), 'a tap on problem 3 opens the big view');
    ok(await st() === '1010', 'the tap shows answer 3 while the big view is open');
    await p.evaluate(() => document.querySelector('.ypf').click()); await p.waitForTimeout(600);
    await p.evaluate(() => document.querySelector('.ypx').click()); await p.waitForTimeout(800);
    ok(await st() === '1000', `after Close only answer 1 shows again (${await st()})`);
    await p.evaluate(() => document.getElementById('next').click()); await p.waitForTimeout(500);
    ok(await st() === '1100', 'Next then shows answer 2, in order');
    ok(!errs.length, 'no page errors ' + errs.join(' | ').slice(0, 200));
  } finally { await b.close(); }
  console.log(`\npop_answers_test: ${passes} passed, ${fails} failed`);
  if (fails) { console.log(failList.map(x => ' - ' + x).join('\n')); process.exit(1); }
})();
