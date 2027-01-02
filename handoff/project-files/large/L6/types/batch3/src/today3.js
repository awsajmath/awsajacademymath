const { chromium } = require('playwright');
const S=[['meas','k-heavier-and-lighter',7,'ido-0'],['tens','g1-write-numbers-to-100-in-words',9,'ido-2'],['fdp','g4-equivalent-fractions-decimals-and-percentages',7,'ido-0'],
['cmp','g2-compare-numbers-to-1000',10,'wedo-1'],['pv','g3-represent-numbers-to-10000',8,'ido-1'],['div','g4-short-division',15,'youdo-1'],['per','g3-perimeter-of-regular-polygons',7,'ido-0'],['area','g5-shapes-same-area',9,'ido-2']];
const only=process.argv.slice(2);
(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1366,height:768},deviceScaleFactor:2});
for(const [k,slug,sl,q] of S){ if(only.length&&!only.includes(k))continue;
  await p.goto(`http://127.0.0.1:9091/lessons/${slug}/index.html#slide=${sl}`);await p.waitForTimeout(2500);await p.evaluate(()=>{const x=document.querySelector('#guideX');if(x&&x.offsetParent)x.click();});await p.waitForTimeout(800);
  await p.screenshot({path:`/tmp/l6b3/s-${k}.png`});
  const ok=await p.evaluate((q)=>{const bs=[...document.querySelectorAll('.ps-btn')];const b=bs.find(b=>(b.parentElement.closest('[data-q]')?.dataset.q||b.dataset.q)===q);if(!b)return 'NO: '+bs.map(b=>(b.parentElement.closest('[data-q]')?.dataset.q||b.dataset.q)).join(',');b.click();return 'ok'},q);
  await p.waitForTimeout(2500);
  const info=await p.evaluate(()=>{const t=document.querySelector('.topbar, header')?.innerText||'';const l=document.querySelector('.ps-layer');return (l?l.innerText:'NO LAYER').replace(/\s+/g,' ').slice(0,500)});
  console.log(k,ok,'|',info); if(ok!=='ok')continue;
  await p.screenshot({path:`/tmp/l6b3/t-${k}.png`});
  const r=await p.evaluate(()=>{const l=document.querySelector('.ps-layer');const r=l.getBoundingClientRect();return {x:r.left,y:r.top,width:r.width,height:r.height}});console.log(k,JSON.stringify(r));
  await p.screenshot({path:`/tmp/l6b3/today-${k}.png`,clip:{x:r.x-3,y:r.y+1,width:r.width+6,height:Math.min(r.height+3,767-r.y)}});
}
await b.close()})();
