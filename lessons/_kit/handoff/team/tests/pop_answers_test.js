// Answers and the big view: on an answer slide, a tap on a problem opens the big view with its answer still hidden (Tim 26
// Dec: only Show answer shows an answer); Show answer works there, and the slide behind it keeps its answers hidden.
//   python3 -m http.server PORT (repo root)   then   node lessons/_kit/handoff/team/tests/pop_answers_test.js PORT
require('./teacher_view.js');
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
    ok(/^0+$/.test(await st()), 'You Do answers: every answer starts hidden');
    const big = () => p.evaluate(() => { const a = document.querySelector('#ydpop .a'); return !!a && getComputedStyle(a).visibility === 'visible'; });
    const press = () => p.evaluate(() => window.AwsajPlayer.answer.toggle()).then(() => p.waitForTimeout(300));
    const r = await p.evaluate(() => { const q = document.querySelectorAll('#stage section.on .ylist li')[2].getBoundingClientRect(); return { x: q.x + q.width * 0.3, y: q.y + q.height / 2 }; });
    await p.mouse.click(r.x, r.y); await p.waitForTimeout(1000);
    ok(await p.evaluate(() => document.body.classList.contains('popopen')), 'a tap on problem 3 opens the big view');
    ok(/^0+$/.test(await st()) && !(await big()), 'the tap shows no answer');
    await press(); ok(await big(), 'Show answer shows it in the big view');
    await p.evaluate(() => document.querySelector('.ypf').click()); await p.waitForTimeout(600);
    ok(!(await big()) && !(await p.evaluate(() => window.AwsajPlayer.answer.shown())), 'the next problem in the big view starts hidden');
    await p.evaluate(() => document.querySelector('.ypx').click()); await p.waitForTimeout(800);
    ok(/^0+$/.test(await st()), `after Close the slide's answers are hidden (${await st()})`);
    ok(!errs.length, 'no page errors ' + errs.join(' | ').slice(0, 200));
  } finally { await b.close(); }
  console.log(`\npop_answers_test: ${passes} passed, ${fails} failed`);
  if (fails) { console.log(failList.map(x => ' - ' + x).join('\n')); process.exit(1); }
})();
