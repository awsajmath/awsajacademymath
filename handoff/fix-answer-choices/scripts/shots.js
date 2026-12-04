const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const L=JSON.parse(fs.readFileSync(process.argv[2],'utf8')),OUT=process.argv[3],PORT=process.argv[4];
(async()=>{const b=await chromium.launch(),pg=await(await b.newContext({viewport:{width:1000,height:1400},deviceScaleFactor:1.5})).newPage();let ok=0,bad=[];
for(const x of L){for(const kind of ['','-key']){
 await pg.goto(`http://localhost:${PORT}/lessons/tests/${x.t}/${x.file}${kind}.html`,{waitUntil:'networkidle'});await pg.evaluate(()=>document.fonts&&document.fonts.ready);
 const h=await pg.evaluateHandle(n=>{for(const num of document.querySelectorAll('.num')){if(num.textContent.trim()===String(n)){let el=num.closest('[data-q], .cell');if(!el||el.querySelectorAll('.num').length!==1)el=(num.closest('.qh, .cband')||num).parentElement;return el;}}return null;},x.n);
 const el=h.asElement(); if(!el){bad.push(x.id+kind);continue;}
 await el.screenshot({path:path.join(OUT,`${x.id}${kind?'-key':'-paper'}.png`)});ok++;}}
await b.close();console.log(JSON.stringify({ok,bad}));})();
