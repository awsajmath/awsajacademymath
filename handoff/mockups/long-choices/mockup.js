const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch(); const out='/home/user/awsajacademymath/handoff/mockups/long-choices/';
require('fs').mkdirSync(out,{recursive:true});
const variants={
 'B-wrap-085-smaller-pie':`.lch.bot{font-size:calc(20pt*var(--fs)*var(--k)*.85)!important;grid-template-columns:minmax(0,1fr)!important}.lch .lc{white-space:normal;align-items:flex-start}.lch .v{line-height:1.2} .cell.youdo .vis svg{transform:scale(.8);transform-origin:top center}`,
 'C-no-dup-letters-one-line':`.lch.bot{font-size:calc(20pt*var(--fs)*var(--k)*.82)!important}`,
 'A-today':''};
for(const [n,css] of Object.entries(variants)){const p=await b.newPage({viewport:{width:900,height:1200},deviceScaleFactor:2});
await p.goto('http://localhost:8811/lessons/g5-read-and-interpret-pie-charts/extra.html'); await p.emulateMedia({media:'print'});
if(css) await p.addStyleTag({content:css}); if(n!=='A-today') await p.evaluate(()=>document.querySelectorAll('.lch .v').forEach(v=>{v.firstChild&&v.firstChild.nodeType===3&&(v.firstChild.textContent=v.firstChild.textContent.replace(/^[a-d]\)\s*/,''))}));
await p.waitForTimeout(500); const el=await p.$('[data-q] >> nth=0'); const c=await p.$('.cell.youdo'); await (c||el).screenshot({path:out+n+'.png'}); await p.close();}
await b.close();})();
