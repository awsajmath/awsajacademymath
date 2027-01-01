// node shots.js PORT OUTDIR (site served from the repo root)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');const PORT=process.argv[2],OUT=process.argv[3],B=`http://localhost:${PORT}/lessons/intervention/`;
(async()=>{const b=await chromium.launch();const D=await (await fetch(B+'catchup.json')).json();
const open=async(id,dsf)=>{const p=await b.newPage({viewport:{width:1366,height:900},deviceScaleFactor:dsf});p.on('pageerror',e=>console.log(id,'ERR',e.message));await p.addInitScript(()=>{window.AWSAJ_TODAY='2026-12-30'});await p.goto(B+id+'/');await p.waitForSelector('.pw-views [data-view=catch]');await p.waitForTimeout(1500);await p.evaluate(()=>document.querySelectorAll('body *').forEach(e=>{const q=getComputedStyle(e).position;if(q==='fixed')e.style.setProperty('visibility','hidden','important');if(q==='sticky')e.style.setProperty('position','static','important')}));await p.addScriptTag({path:path.join(__dirname,'mock.js')});return p};
await Promise.all(Object.keys(D.strands).map(async id=>{const main=id==='multiplication-division-operations',p=await open(id,main?2:1);
 if(main){await p.click('.pw-views [data-view=catch]');await p.waitForTimeout(400);await p.screenshot({path:OUT+'/before.png',fullPage:true});}
 console.log(id,JSON.stringify(await p.evaluate(d=>cuMock(d),D)));
 const gs=await p.$$eval('[data-pw-step]',x=>x.map(e=>e.dataset.pwStep));
 for(const g of gs){await p.click(`[data-pw-step=${g}]`);const r=await p.evaluate(()=>{const c=document.querySelector('.pw-rung.cur');return{vis:[...c.querySelectorAll('[data-m-slug]')].filter(x=>x.getClientRects().length).length,of:Math.max(document.documentElement.scrollWidth-innerWidth,0)}});if(!r.vis||r.of)console.log('PROBLEM',id,g,r);}
 if(main){await p.click('[data-pw-step=K]');await p.waitForTimeout(300);await p.screenshot({path:OUT+'/after.png',fullPage:true});
  const top=q=>p.evaluate(q=>{const r=document.querySelector(q).getBoundingClientRect();return[r.top+scrollY,r.bottom+scrollY]},q),pos={k0:(await top('.pc-bar'))[0]-12,k1:(await top('.pw-rung.cur'))[1]+16};await p.click('.pw-rung.cur [data-m-pass]');await p.waitForTimeout(400);await p.screenshot({path:OUT+'/moved.png',fullPage:true});pos.g0=(await top('.pc-bar'))[0]-12;pos.g1=(await top('.pw-rung.cur'))[1]+16;fs.writeFileSync(OUT+'/pos.json',JSON.stringify(pos));
  await p.click('.m-msg button');console.log('back to',await p.evaluate(()=>document.querySelector('.pw-rung.cur').dataset.grade));await p.click('.pw-rung.cur .m-next');console.log('move to',await p.evaluate(()=>document.querySelector('.pw-rung.cur').dataset.grade));
  await p.click('[data-pw-step=G3]');await p.waitForTimeout(300);await p.screenshot({path:OUT+'/g3.png',fullPage:true});}
}));await b.close()})()
