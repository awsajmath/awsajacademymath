const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
p.on('console',m=>console.log(m.text()));p.on('requestfailed',r=>console.log('FAIL',r.url(),r.failure().errorText));
await p.goto('file:///tmp/l6v3/m-quick.html');await p.waitForTimeout(800);
console.log(await p.evaluate(async()=>{await document.fonts.ready;return [...document.fonts].map(f=>f.family+f.weight+f.status).join(' ')}));
await b.close()})();
