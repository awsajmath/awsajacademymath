// Renders sample.html to sample.png. Run from anywhere: node handoff/mockup-kit/shot.js
const {chromium}=require('playwright'),path=require('path');
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:2300,height:900},deviceScaleFactor:1.5});
await pg.goto('file://'+path.join(__dirname,'sample.html'));await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(300);
await (await pg.$('#page')).screenshot({path:path.join(__dirname,'sample.png')});await b.close()})();
