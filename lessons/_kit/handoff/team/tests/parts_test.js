// node parts_test.js [port] : problems with several parts, and problems read again as small sums (tk/probparts.js).
// Real lessons, real clicks, four screen sizes (SIZE=1366x768: one of them): one blue number for each part, each part's plan opens on step 1 with its answer hidden,
// every sum said is right, the closing line is there, the step card is not cut, the last step's button goes to the next part,
// and Try it opens for each part. No page errors.
'use strict';
require('./teacher_view.js');
require('./tools_ready.js');
const { chromium } = require(process.env.PW || '/opt/node-tools/node_modules/playwright');
const PORT = process.argv[2] || 8000;
// [lesson, problem, tool, parts, what the last part's last step says]
const C = [
  ['g2-flexible-partitioning-of-numbers-to-1000', 'exit-1', 'base10', 2, 'Both are the same. True.'],
  ['g3-subtract-from-mixed-numbers', 'youdo-3', 'mixedfrac', 2, '4 4/9'],
  ['g5-fractions-as-division', 'wedo-0', 'fractionbar', 3, '3/5'],
  ['g5-add-mixed-numbers', 'youdo-4', 'mixedfrac', 1, 'All: 7 + 17/15 = 8 2/15.'],
  ['g5-add-and-subtract-simple-fractions', 'youdo-6', 'fractionstrips', 2, '= 1/16'],
  ['g4-compare-and-order-numbers-to-100000', 'youdo-5', 'pvchart', 4, 'Yes. Circle 51,000.'],
  ['g3-subtract-two-fractions', 'youdo-6', 'fractionbar', 2, '3/12'],
  ['g4-order-fractions-less-than-1', 'youdo-6', 'fractionstrips', 2, 'is one answer.'],
  ['k-compare-numbers', 'exit-1', 'numberline', 3, '8 and 8 are the same. Not 8.'],
  ['g5-problem-solving-across-strands', 'youdo-4', 'array', 1, '8 + 6 + 8 + 6 = 28 cm.'],
  ['g2-apply-number-bonds-within-10', 'youdo-6', 'base10', 3, 'One more way.'],
  ['g1-recognise-tens-and-ones', 'youdo-8', 'bundles', 1, '28 more candles.'],
  ['g5-equivalent-fractions-on-a-number-line', 'wedo-0', 'numberline', 2, 'It is the same point. So 3/4 = 6/8.'],
  ['g5-equivalent-fractions-on-a-number-line', 'exit-0', 'numberline', 2, 'So 6/9 = 2/3.'],
  ['g4-multiply-a-unit-fraction-by-an-integer', 'youdo-3', 'numberline', 2, 'So 6/4 = 1 2/4.'],
  ['g4-count-through-zero-in-multiples', 'wedo-2', 'numberline', 4, 'Every jump is +3. True.'],
  ['g2-subtract-1s-across-a-10', 'wedo-2', 'tenframe', 4, 'It crosses a 10.'],
  ['k-make-doubles', 'youdo-3', 'dotcards', 3, '6 + 6 is Double 6.'],
  ['g4-recognise-equivalent-fractions', 'youdo-5', 'fractionstrips', 5, '5/40 is equal to 1/8.'],
];
let ok = 0, bad = 0; const T = (c, w) => { if (c) ok++; else { bad++; console.log('FAIL', w); } };
const num = t => t.replace(/,/g, '').trim().split(' ').reduce((a, x) => { const [n, d] = x.split('/'); return a + (d ? n / d : +n); }, 0);
(async () => {
  const b = await chromium.launch();
  await Promise.all((process.env.SIZE ? [process.env.SIZE.split('x').map(Number)] : [[1366, 768], [1024, 700], [1280, 620], [1920, 1080]]).map(async ([w, h]) => {
    for (const [L, q, k, n, last] of C) {
      const id = `${w} ${L} ${q} ${k}`, p = await b.newPage({ viewport: { width: w, height: h } }); await p.addInitScript(() => { window.AWSAJ_ASK_OFF = true; }); p.on('pageerror', e => T(false, id + ': page error ' + e.message)); p.on('console', m => { if (m.type() === 'error' && !/Failed to load/.test(m.text())) T(false, id + ': ' + m.text().slice(0, 160)); });
      await p.addInitScript(() => { localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); });
      await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
      await p.goto(`http://127.0.0.1:${PORT}/lessons/${L}/index.html?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready && window.AwsajTK && Object.keys(AwsajTK.defs).length > 60, null, { timeout: 60000 }); await p.waitForTimeout(400);
      const got = await p.evaluate(([q, k]) => { const P = AwsajPlayer, t = typeof AwsajNav.toc === 'function' ? AwsajNav.toc() : AwsajNav.toc, it = t.flatMap(x => x.items).find(x => x.key === q); P.nav.go(it.slide, it.pick != null ? it.pick : -1); return new Promise(r => setTimeout(() => { const c = P.bestParse(document.querySelector('.gbest-top[data-best]')).list.find(x => x.k === k); if (c) AwsajAplus.openTool(JSON.parse(JSON.stringify(c))); r(!!c); }, 80)); }, [q, k]);
      T(got, id + ': the tool is not in the row'); if (!got) { await p.close(); continue; }
      await p.waitForTimeout(600);
      const S = f => p.evaluate(`(()=>{const c=AwsajTK.live().filter(x=>x.root.isConnected).pop();return (${f})(c)})()`);
      const words = e => `(()=>{const d=document.createElement('div');d.innerHTML=(${e});d.querySelectorAll('.fr,.sfrac,.frac').forEach(f=>{const c=[...f.children].map(x=>x.textContent.trim()).filter(Boolean);if(c.length>1)f.textContent=' '+c[0]+'/'+c[c.length-1]+' '});return d.textContent.replace(/\\s+/g,' ').replace(/ ([.,])/g,'$1').trim()})()`;
      const info = await S('c=>({parts:c.parts?c.parts.length:0,chips:c.root.querySelectorAll(".wy-parts button").length,mode:c.mode})');
      T(info.parts === n, `${id}: ${info.parts} parts, not ${n}`); T(info.chips === (n > 1 ? n : 0), `${id}: ${info.chips} blue numbers`); if (info.parts !== n) { await p.close(); continue; }
      await S('c=>{if(c.mode!=="show")c.root.querySelector(\'[data-mode="show"]\').click()}'); await p.waitForTimeout(150);
      for (let i = 0; i < n; i++) {
        const z = await S(`c=>({i:c.parts.indexOf(c.part),a:c.part.a,n:c.dplan.steps.length,eq:c.dplan.eq?${words('c.dplan.eq(false)')}:''})`);
        T(z.i === i, `${id}: part ${z.i + 1} is open, not ${i + 1}`); T(!z.eq.endsWith('= ' + z.a), `${id} part ${i + 1}: the answer shows at the start`);
        let say = '';
        for (let s = 0; s < z.n; s++) {
          const x = await S(`c=>{const r=c.root.getBoundingClientRect(),d=c.root.querySelector('.dm-t').getBoundingClientRect(),e=c.root.querySelector('.dm-t');return {t:${words('e.innerHTML')},cut:d.bottom>r.bottom+1||d.right>r.right+1||e.scrollHeight>e.clientHeight+3,top:(()=>{const B=[...c.root.querySelectorAll('.wy-parts button,.wy-eqn .eq-g,.wy-eqn .eq-a,.wy-mode,.wy-mrow .wy-mi')].map(q=>q.getBoundingClientRect()).filter(q=>q.width);return B.some(q=>q.right>r.right+1||q.left<r.left-1)||B.some((q,i)=>B.some((z,j)=>j>i&&q.left<z.right-2&&z.left<q.right-2&&q.top<z.bottom-2&&z.top<q.bottom-2))})()}}`); say = x.t;
          T(!x.top, `${id} part ${i + 1} step ${s + 1}: the line at the top is cut or covered`);
          T(!x.cut, `${id} part ${i + 1} step ${s + 1}: the card is cut`);
          const over = await S(`c=>{const a=c.v.pic.getBoundingClientRect(),d=c.v.dm.getBoundingClientRect(),r=c.root.getBoundingClientRect(),n=c.root.querySelector('.dm-next').getBoundingClientRect();return a.bottom>d.top+2&&a.right>d.left+2&&d.right>a.left+2||n.bottom>r.bottom+2}`); T(!over, `${id} part ${i + 1} step ${s + 1}: the picture is over the words, or the buttons are cut`);
          for (const m of x.t.matchAll(/(?<![\d/.,+−×÷] ?)(\d+\/\d+|\d[\d,.]*\d|\d) ([+−×]) (\d+\/\d+|\d[\d,.]*\d|\d) = (\d+ \d+\/\d+|\d+\/\d+|\d[\d,.]*\d|\d)(?! ?[+−×÷/])/g)) { const [A, B] = [num(m[1]), num(m[3])], v = m[2] === '+' ? A + B : m[2] === '−' ? A - B : A * B; T(Math.abs(v - num(m[4])) < 1e-6, `${id}: ${m[0]}`); }
          if (s < z.n - 1) { await S('c=>{c.root.querySelector(\'[data-dm="next"]\').click()}'); await p.waitForTimeout(80); }
        }
        const nx = await S('c=>{const e=c.root.querySelector(\'.dm-next\');return e?e.textContent.trim():""}'); T(i < n - 1 ? nx === `Next: ${i + 2}` : !/^Next/.test(nx), `${id} part ${i + 1}: the button says ${nx}`);
        if (i === n - 1) T(say.includes(last), `${id}: the last step says ${say}`); else { await S('c=>{c.root.querySelector(\'.dm-next\').click()}'); await p.waitForTimeout(150); }
      }
      for (let i = 0; i < n; i++) {
        if (n > 1) { await S(`c=>{c.root.querySelector('.wy-parts button[data-i="${i}"]').click()}`); await p.waitForTimeout(80); }
        await S('c=>{c.root.querySelector(\'[data-mode="try"]\').click()}'); await p.waitForTimeout(150);
        const t = await S('c=>({m:c.tr?"try":c.mode,i:c.parts.indexOf(c.part),ask:!!c.root.querySelector(".tr-check,.dm-t,.cm-pad")})'); T(t.m === 'try' && t.i === i && t.ask, `${id} part ${i + 1}: Try it does not open ${JSON.stringify(t)}`);
      }
      await p.close();
    }
  }));
  await b.close(); console.log(`parts_test: ${ok} passed, ${bad} failed`); process.exit(bad ? 1 : 0);
})();
