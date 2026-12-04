const {chromium}=require('/opt/node-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({args:['--no-sandbox']});
const base='/home/claude/awsajacademymath/lessons/';const out=process.argv[2];
for(const d of process.argv.slice(3)){
 const pg=await b.newPage({viewport:{width:900,height:1200}});const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('file://'+base+d+'/sheet-draft.html');await pg.waitForTimeout(800);
 await pg.screenshot({path:`${out}/${d}-sheet.png`,fullPage:true});
 const p2=await b.newPage({viewport:{width:1600,height:960}});p2.on('pageerror',e=>errs.push(e.message));
 await p2.goto('file://'+base+d+'/index.html');await p2.waitForTimeout(1200);
 const n=await p2.evaluate(()=>document.querySelectorAll('section[data-sec]').length);
 console.log(d,'slides',n,'errors',JSON.stringify(errs));await pg.close();await p2.close();}
await b.close();})();
