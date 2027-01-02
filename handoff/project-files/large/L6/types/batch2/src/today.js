const { chromium } = require('playwright');
const S=[['bonds','k-find-a-part',10,'wedo-1'],['fset','g5-percentages-missing-values',7,'ido-0'],['money','g1-count-money-pounds-notes-and-coins-us-dollars-cents',11,'wedo-2'],
['pow','g3-multiply-by-10',11,'wedo-1'],['nline','g3-number-line-to-10000',8,'ido-1'],['cobj','k-count-within-20',7,'ido-0'],['conv','g2-equivalent-lengths-metres-and-centimetres',7,'ido-0'],['fact','g4-prime-numbers',8,'ido-1']];
const only=process.argv.slice(2);
(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1366,height:768},deviceScaleFactor:2});
for(const [k,slug,sl,q] of S){ if(only.length&&!only.includes(k))continue;
  await p.goto(`http://127.0.0.1:9091/lessons/${slug}/index.html#slide=${sl}`);await p.waitForTimeout(2500);await p.evaluate(()=>{const x=document.querySelector('#guideX');if(x&&x.offsetParent)x.click();});await p.waitForTimeout(800);
  await p.screenshot({path:`/tmp/l6b2/s-${k}.png`});
  const ok=await p.evaluate((q)=>{const bs=[...document.querySelectorAll('.ps-btn')];const b=bs.find(b=>(b.parentElement.closest('[data-q]')?.dataset.q||b.dataset.q)===q);if(!b)return 'NO: '+bs.map(b=>(b.parentElement.closest('[data-q]')?.dataset.q||b.dataset.q)).join(',');b.click();return 'ok'},q);
  await p.waitForTimeout(2500);
  const info=await p.evaluate(()=>{const t=document.querySelector('.topbar, header')?.innerText||'';const l=document.querySelector('.ps-layer');return (l?l.innerText:'NO LAYER').replace(/\s+/g,' ').slice(0,500)});
  console.log(k,ok,'|',info);
  await p.screenshot({path:`/tmp/l6b2/t-${k}.png`});
  const r=await p.evaluate(()=>{const l=document.querySelector('.ps-layer');const r=l.getBoundingClientRect();return {x:r.left,y:r.top,width:r.width,height:r.height}});console.log(k,JSON.stringify(r));
  await p.screenshot({path:`/tmp/l6b2/today-${k}.png`,clip:{x:r.x-3,y:r.y+1,width:r.width+6,height:Math.min(r.height+3,767-r.y)}});
}
await b.close()})();
