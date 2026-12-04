const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2,viewport:{width:900,height:900}});
for (const n of [1,2,3,4,5]){const d='/home/user/awsajacademymath/handoff/mockups/stacking/';
await p.goto('file://'+d+'option-'+n+'.html');await p.waitForTimeout(800);
const el=await p.$('.mock');const bb=await el.boundingBox();
await p.screenshot({fullPage:true,path:d+'option-'+n+'.png',clip:{x:bb.x-12,y:bb.y-12,width:bb.width+24,height:bb.height+24}});}
await b.close();})();
