const { chromium } = require('playwright');const [PORT,slug,q,out,fnF]=process.argv.slice(2);
(async()=>{const b=await chromium.launch();const p=await (await b.newContext({viewport:{width:1366,height:768},deviceScaleFactor:2})).newPage();
await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=aplus&bar=simple`);await p.waitForFunction(()=>window.AwsajSteps&&window.AwsajSteps.ready);
await p.evaluate(async q=>{const it=AwsajSteps._item(q),P=AwsajPlayer,s=it.el.closest('section'),i=P.slides.indexOf(s);P.nav.go(i);await new Promise(r=>setTimeout(r,300));await AwsajSteps.open(q)},q);await p.waitForTimeout(+process.env.W||900);
const n=await p.evaluate(()=>AwsajSteps.state());console.log(JSON.stringify(n).slice(0,1500));
for(let k=1;k<=9;k++){await p.screenshot({path:`${out}-${k}.png`});const t=await p.evaluate(()=>{const b=document.querySelector('.ps-layer');return [b.className,(b.querySelector('.ps-head')||{}).innerText,[...b.querySelectorAll('svg')].map(s=>s.getAttribute('class')).filter(Boolean).join()]});console.log(k,JSON.stringify(t));const e=await p.evaluate(()=>{const s=AwsajSteps.state();AwsajSteps.next();return s});await p.waitForTimeout(+process.env.W||500);if(await p.evaluate(()=>!document.querySelector('.ps-layer')))break;}
await b.close()})()
