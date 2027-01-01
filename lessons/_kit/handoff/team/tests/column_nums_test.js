// node column_nums_test.js [port] : Column method with 3 to 6 numbers ({ k: 'column', op: '+', nums: [47, 38, 26] }), as an MW4K sheet opens it.
// Checked at two screen sizes: the plan opens with the answer hidden; every sum said in a step is right; the digits under the line
// at the last step are the total; the step card and the equation are not cut; Try it takes the right digits and marks a wrong one;
// a word problem with the 3 numbers works, and a problem with other numbers gets no steps.
require('./teacher_view.js');
require('./tools_ready.js');
const { chromium } = require(process.env.PW || '/opt/node-tools/node_modules/playwright');
const PORT = process.argv[2] || 8000, L = 'g3-add-two-4-digit-numbers-more-than-one-exchange';
const C = [['47 38 26'], ['3.4 12.75 0.6'], ['125 340 78 467'], ['1234 5678 910 1112 1314'], ['40 50 30'], ['9 8 7'], ['99 99 99 99 99 99'], ['1.25 0.75 2.5'], ['12 5 301'], ['0.125 0.5 2.25 10'], ['4.50 2.25 1.25'],
  ['24 18 35', 'Noor has 24 red pens, 18 blue pens and 35 black pens. How many pens in all?'], ['24 18 35', 'What is 60 − 12?', 1]].map(([n, t, none]) => ({ n: n.split(' '), t, none }));
let ok = 0, bad = 0; const T = (c, w) => { if (c) ok++; else { bad++; console.log('FAIL', w); } };
(async () => {
  const b = await chromium.launch();
  await Promise.all([[1366, 768], [1024, 700]].map(async ([w, h]) => {
    const p = await b.newPage({ viewport: { width: w, height: h } }); await p.addInitScript(() => { window.AWSAJ_ASK_OFF = true; }); p.on('pageerror', e => T(false, 'page error ' + e.message));
    await p.addInitScript(() => { localStorage.setItem('awsajPlayer:layout', 'aplus'); localStorage.setItem('awsajPlayer:toolTips', '0'); });
    await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.fulfill({ status: 204, body: '' }));
    await p.goto(`http://127.0.0.1:${PORT}/lessons/${L}/index.html?layout=aplus&bar=simple`); await p.waitForFunction(() => window.AwsajAplus && AwsajAplus.ready && window.AwsajTK && AwsajTK.defs.column, null, { timeout: 60000 }); await p.waitForTimeout(500);
    for (const { n, t, none } of C) {
      const tot = +n.reduce((a, x) => a + +x, 0).toFixed(6), id = `${w} ${n.join('+')}${t ? ' words' : ''}`;
      await p.evaluate(([n, t, tot]) => { const d = document.createElement('div'); d.innerHTML = (t || n.join(' + ') + ' = ?') + (tot == null ? '' : ` <div class="answer">${tot}</div>`); d.style.display = 'none'; document.body.appendChild(d); window.AwsajSheetProblem = d; AwsajAplus.openTool({ k: 'column', op: '+', nums: n }); }, [n, t, none ? 48 : tot]);
      await p.waitForTimeout(700);
      const S = f => p.evaluate(`(()=>{const c=AwsajTK.live().filter(x=>x.root.isConnected).pop();return (${f})(c)})()`);
      const got = await S('c=>({plan:c.dplan?c.dplan.steps.length:0,nums:[c.s.a,c.s.b,...c.s.more].join(" ")})');
      if (none) { T(!got.plan, id + ': steps for another problem'); continue; }
      T(got.plan > 1, id + ': no plan'); T(got.nums.split(' ').every((v, i) => +v === +n[i]), id + ': numbers ' + got.nums); if (!got.plan) continue;
      await S('c=>{if(c.mode!=="show")c.root.querySelector(\'[data-mode="show"]\').click()}'); await p.waitForTimeout(150);      // the tool reopens in the last mode used
      T(!(await S('c=>c.root.querySelector(".wy-eq, [class*=eq]")&&c.root.innerText.replace(/,/g,"")')).includes('= ' + tot), id + ': answer shown at the start');
      for (let k = 0; k < got.plan; k++) {
        const q = await S(`c=>{const r=c.root.getBoundingClientRect(),e=c.root.querySelector('.dm-t'),d=e.getBoundingClientRect(),sw=c.root.querySelector('[data-mode="show"]').getBoundingClientRect(),eq=[...c.root.querySelectorAll('.eq-g,.eq-a,.eq-w')].map(x=>x.getBoundingClientRect());return {say:e.innerText.replace(/,(?=\\d{3})/g,''),cut:d.bottom>Math.min(r.bottom,innerHeight)+2||d.right>r.right+2,eq:eq.some(x=>x.left<r.left-1||(x.right>sw.left+1&&x.bottom>sw.top&&x.top<sw.bottom&&x.left<sw.right)),ans:c._m.items.filter(it=>it.k==='ans'&&it.s<=c.s.k).sort((x,y)=>x.c-y.c).map(it=>it.t).join('')}}`);
        T(!q.cut, `${id} step ${k + 1}: card cut`); T(!q.eq, `${id} step ${k + 1}: the line at the top is cut`);
        for (const m of q.say.matchAll(/(\d+(?:\.\d+)?(?: \+ \d+(?:\.\d+)?)+) = (\d+(?:\.\d+)?)/g)) T(Math.abs(m[1].split(' + ').reduce((a, x) => a + +x, 0) - m[2]) < 1e-6, `${id}: ${m[0]}`);
        for (const m of q.say.replace(/\s+/g, ' ').matchAll(/: ([\d +]+), and the (\d) \w+ we made\. That is (\d+)/g)) T(m[1].split(' + ').reduce((a, x) => a + +x, 0) + +m[2] === +m[3], `${id}: ${m[0]}`);
        const ex = q.say.match(/Write (\d)\. Exchange (\d+) \w+(?: \w+)? for (\d)/); if (ex) T(+ex[2] === ex[3] * 10, id + ': ' + ex[0]);
        if (k === got.plan - 1) { const F = Math.max(...n.map(x => (x.split('.')[1] || '').length)); T(+q.ans === Math.round(tot * 10 ** F), `${id}: columns say ${q.ans}`); T(q.say.replace(/\s+/g, ' ').includes('= ' + tot), id + ': no total in the last step'); }
        else await S('c=>{c.root.querySelector(\'[data-dm="next"]\').click()}'); await p.waitForTimeout(60);
      }
      // Try it: the right digits pass, one wrong digit is marked
      await S('c=>{c.root.querySelector(\'[data-mode="try"]\').click()}'); await p.waitForTimeout(150);
      const r = await S('c=>{const D=AwsajTK.defs.column,m=c._m;m.slots.forEach(s=>{if(m.exp[s.key]&&!s.small)c.s.vals[s.key]=m.exp[s.key]});const a=D.check(c),k=m.slots.find(s=>m.exp[s.key]&&!s.small).key;c.s.vals[k]=String((+m.exp[k]+1)%10);const z=D.check(c);return {mode:c.s.mode,a,z}}');
      T(r.mode === 'manual' && !r.a.bad && r.a.ok > 0, id + ': Try it does not take the right digits ' + JSON.stringify(r)); T(r.z.bad === 1, id + ': wrong digit not marked');
      const o = await S(`c=>{const s=c.root.querySelector('[data-mode="try"]').getBoundingClientRect(),q=c.root.querySelector('.cm-pad').getBoundingClientRect();return q.top<s.bottom-1&&q.left<s.right&&q.right>s.left}`); T(!o, id + ': the number keys cover the switch');
    }
    await p.close();
  }));
  await b.close(); console.log(`column_nums_test: ${ok} passed, ${bad} failed`); process.exit(bad ? 1 : 0);
})();
