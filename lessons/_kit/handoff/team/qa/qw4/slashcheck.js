// usage: node slashcheck.js LESSON_FOLDER
// Lists a/b slash fractions (and $, cents...) a viewer sees: slides, 📘 whole guide, 🖨 teacher wording cards, sheet/extra html.
// Same text checks as qa/crawler/lessons.js.
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const BAD=[[/\$\s?\d|\$/,'dollar sign'],[/¢/,'cent sign'],[/\bcents?\b/i,'"cents"'],[/\bdollars?\b/i,'"dollars"'],[/\bundefined\b/,'"undefined"'],[/\bNaN\b/,'"NaN"'],[/&(?:lt|gt|amp|quot|nbsp|#\d+);/,'literal HTML entity'],[/(?<![\d/:.])\b\d{1,3}\s?\/\s?\d{1,3}\b(?![\d/:])/,'a/b slash fraction']];
let N=0;function scan(where,txt){for(const [re,name] of BAD){const g=new RegExp(re.source,re.flags+'g');let m;while((m=g.exec(txt))){N++;console.log(`${where}: ${name}: "${m[0]}"  …${txt.slice(Math.max(0,m.index-60),m.index+40).replace(/\s+/g,' ')}…`);}}}
(async()=>{const d=path.resolve(process.argv[2]);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1400,height:900}});
 for(const f of ['sheet.html','extra.html']){const fp=path.join(d,f);if(!fs.existsSync(fp))continue;await p.goto('file://'+fp);await p.waitForTimeout(300);scan(f,await p.evaluate(()=>document.body.innerText));}
 await p.goto('file://'+path.join(d,'index.html'),{waitUntil:'load'});await p.waitForSelector('#count',{timeout:10000});await p.waitForTimeout(400);
 scan('slides',await p.evaluate(()=>[...document.querySelectorAll('#stage > section')].map((s,i)=>'[slide '+(i+1)+'] '+s.innerText).join('\n')));
 try{if(!(await p.isVisible('#guideBody')))await p.click('#guideBtn');await p.waitForTimeout(150);
  const w=await p.$('#gWhole');if(w&&/Whole/.test(await w.innerText())){await w.click();await p.waitForTimeout(250);}
  const all=await p.$('#guideBody .tws-all');if(all&&/Expand/.test(await all.innerText())){await all.click();await p.waitForTimeout(150);}
  scan('guide',await p.evaluate(()=>document.getElementById('guideBody').innerText));await p.click('#gWhole').catch(()=>{});await p.click('#guideBtn').catch(()=>{});}catch(x){console.log('guide: could not open: '+x.message.split('\n')[0]);}
 try{for(const a of ['tw-lesson','tw-xp']){await p.click('#navPrint');await p.waitForTimeout(150);await p.click('#navPrintBox [data-l="cards"]').catch(()=>{});await p.waitForTimeout(80);
  if(!(await p.$(`#navPrintBox [data-a="${a}"]`))){await p.keyboard.press('Escape');continue;}
  await p.click(`#navPrintBox [data-a="${a}"]`);let t='';for(let i=0;i<30&&!t;i++){await p.waitForTimeout(120);t=await p.evaluate(()=>{const f=document.getElementById('navPrintFrame');return f&&f.contentDocument&&f.contentDocument.body?f.contentDocument.body.innerText.trim():'';});}
  scan('teacher wording '+a,t);await p.evaluate(()=>{const f=document.getElementById('navPrintFrame');if(f)f.remove();});await p.keyboard.press('Escape');}}catch(x){console.log('print: '+x.message.split('\n')[0]);}
 console.log('TOTAL visible problems: '+N);await b.close();})();
