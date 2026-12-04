const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await (await b.newContext({viewport:{width:794,height:1123},deviceScaleFactor:1.5})).newPage();
await p.goto(process.argv[2],{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.locator('.page').screenshot({path:process.argv[3]});await b.close();})();
