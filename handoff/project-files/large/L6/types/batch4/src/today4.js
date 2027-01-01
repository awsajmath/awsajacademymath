const { chromium } = require('playwright');
const S=[['dpv','g4-thousandths-on-a-place-value-chart',8,'ido-1'],['time','g1-tell-time-to-the-hour',9,'ido-2'],['money','g1-find-change-us-dollars-cents',10,'wedo-1'],['coord','g5-translations',8,'ido-1'],['frac','g4-add-fractions-within-1',10,'wedo-0'],['scale','g2-measure-mass-in-kilograms-and-grams',9,'ido-2'],['word','g2-solve-two-step-word-problems-identifying-both-operations',7,'ido-0'],['ang','g5-calculate-angles',8,'ido-1']];
const only=process.argv.slice(2);
(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1366,height:768},deviceScaleFactor:2});
for(const [k,slug,sl,q] of S){ if(only.length&&!only.includes(k))continue;
  await p.goto(`http://127.0.0.1:9091/lessons/${slug}/index.html#slide=${sl}`);await p.waitForTimeout(2500);await p.evaluate(()=>{const x=document.querySelector('#guideX');if(x&&x.offsetParent)x.click();});await p.waitForTimeout(800);
  await p.screenshot({path:`/tmp/l6b4/s-${k}.png`});
  const ok=await p.evaluate((q)=>{const bs=[...document.querySelectorAll('.ps-btn')];const b=bs.find(b=>(b.parentElement.closest('[data-q]')?.dataset.q||b.dataset.q)===q);if(!b)return 'NO: '+bs.map(b=>(b.parentElement.closest('[data-q]')?.dataset.q||b.dataset.q)).join(',');b.click();return 'ok'},q);
  await p.waitForTimeout(2500);
  const info=await p.evaluate(()=>{const t=document.querySelector('.topbar, header')?.innerText||'';const l=document.querySelector('.ps-layer');return (l?l.innerText:'NO LAYER').replace(/\s+/g,' ').slice(0,500)});
  console.log(k,ok,'|',info); if(ok!=='ok')continue;
  await p.screenshot({path:`/tmp/l6b4/t-${k}.png`});
  const r=await p.evaluate(()=>{const l=document.querySelector('.ps-layer');const r=l.getBoundingClientRect();return {x:r.left,y:r.top,width:r.width,height:r.height}});console.log(k,JSON.stringify(r));
  await p.screenshot({path:`/tmp/l6b4/today-${k}.png`,clip:{x:r.x-3,y:r.y+1,width:r.width+6,height:Math.min(r.height+3,767-r.y)}});
}
await b.close()})();
