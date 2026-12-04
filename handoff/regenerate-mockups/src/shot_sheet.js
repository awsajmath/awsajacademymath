const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await (await b.newContext({viewport:{width:1366,height:768}})).newPage();
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(process.argv[2],{waitUntil:'networkidle'});await p.waitForTimeout(1200);
await p.mouse.click(327,728);await p.waitForTimeout(2500);for(let i=0;i<+(process.env.PGD||0);i++){await p.mouse.click(40,555);await p.waitForTimeout(700);}for(let i=0;i<+(process.env.ZIN||0);i++){await p.mouse.click(40,185);await p.waitForTimeout(700);}await p.waitForTimeout(1500);if(process.env.CLICK){const [x,y]=process.env.CLICK.split(',').map(Number);await p.mouse.click(x,y);await p.waitForTimeout(1500);}
const info=await p.evaluate(()=>{const f=[...document.querySelectorAll('iframe')].map(x=>x.src+' '+JSON.stringify(x.getBoundingClientRect()));return f.join('\n')+'\n'+[...document.querySelectorAll('canvas')].map(c=>c.className+' '+c.width).join(',');});
console.log(info);
if(process.argv[4]){const code=fs.readFileSync(process.argv[4],'utf8');await p.evaluate(([c,x,y])=>{window.MOCK_X=x;window.MOCK_Y=y;(0,eval)(c);},[code,process.env.MX,process.env.MY]);await p.waitForTimeout(800);}
await p.screenshot({path:process.argv[3]});await b.close();})();
