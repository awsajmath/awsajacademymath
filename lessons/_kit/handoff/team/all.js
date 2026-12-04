const {chromium}=require('/opt/node-tools/node_modules/playwright');const O=process.argv[3];
(async()=>{const b=await chromium.launch({args:['--no-sandbox']});const pg=await b.newPage({viewport:{width:1600,height:960}});
const errs=[];pg.on('pageerror',e=>errs.push(e.message));
await pg.goto(process.argv[2]);await pg.waitForTimeout(1500);
const n=await pg.evaluate(()=>document.querySelectorAll('section[data-sec]').length);
for(let i=0;i<n;i++){await pg.screenshot({path:`${O}/s${String(i+1).padStart(2,'0')}.png`});const c0=await pg.textContent('#count');for(let k=0;k<20;k++){await pg.keyboard.press('ArrowRight');await pg.waitForTimeout(60);if(await pg.textContent('#count')!==c0)break;}await pg.waitForTimeout(80);}
// tools: place value chart + counters on last slide
for(const t of ['▥ Place value chart','🟢 100','🟡 10','🔴 1','🟩 Hundred flat']){const btn=await pg.$(`button:text-is("${t}")`);if(btn&&await btn.isVisible())await btn.click({timeout:2000}).catch(()=>{});await pg.waitForTimeout(100);}
await pg.screenshot({path:`${O}/tools.png`});
console.log('slides',n,'errors',JSON.stringify(errs));await b.close();})();
