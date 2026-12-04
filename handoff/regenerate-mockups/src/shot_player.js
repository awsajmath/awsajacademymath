// node shot2.js <url> <out.png> <slides-right> [inject.js] [arg]
const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await (await b.newContext({viewport:{width:1366,height:768}})).newPage();
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(process.argv[2],{waitUntil:'networkidle'});await p.waitForTimeout(1200);
for (let i=0;i<+(process.argv[4]||0);i++){await p.keyboard.press('ArrowRight');await p.waitForTimeout(350);}
await p.evaluate(()=>document.fonts.ready);
if(process.argv[5]){ const code=fs.readFileSync(process.argv[5],'utf8'); await p.evaluate(([c,a])=>{window.MOCK_ARG=a; (0,eval)(c);},[code,process.argv[6]||'']); await p.waitForTimeout(800);}
await p.screenshot({path:process.argv[3]});await b.close();})();
