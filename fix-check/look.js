// Check only: opens the changed things in a real browser. SITE = folder of the site, OUT = where pictures go.
const PW='playwright',{chromium}=require(PW),fs=require('fs'),path=require('path');
const PORT=+process.argv[2],OUT=process.argv[3]; fs.mkdirSync(OUT,{recursive:true}); const wait=ms=>new Promise(r=>setTimeout(r,ms));
const OLD=JSON.parse(fs.readFileSync(path.join(__dirname,'old.json'))), CH=JSON.parse(fs.readFileSync(path.join(__dirname,'ch.json')));
const S={rg:{n:0,answer:0,back:0,label:0,guide:0,cut:0,err:[]},ch:{n:0,q:0,over:0,err:[]}};
(async()=>{ const b=await chromium.launch();
 const open=async(slug)=>{const ctx=await b.newContext({viewport:{width:1366,height:768}}),p=await ctx.newPage();p.errs=[];p.on('pageerror',e=>p.errs.push(e.message)); await ctx.addInitScript(()=>{try{sessionStorage.setItem('awsajSeen','1')}catch(e){}}); await p.goto(`http://localhost:${PORT}/lessons/${slug}/index.html?layout=aplus&bar=simple`); return [ctx,p]};
 for(const [slug,q] of OLD){ let ctx,p; try{ [ctx,p]=await open(slug); await p.waitForFunction(()=>window.AwsajRegen&&window.AwsajRegen.ready,null,{timeout:20000}); await wait(1200);
   await p.evaluate(q=>{const c=document.querySelector(`#stage .pm[data-q="${q}"]`);if(c)window.AwsajPlayer.nav.go(window.AwsajPlayer.slides.indexOf(c.closest('section')))},q); await wait(900);
   await p.evaluate(q=>window.AwsajRegen.act(q,'same'),q); await wait(1600);
   const T=()=>p.evaluate(()=>{const c=document.querySelector('#ydpop .rgv');const l=[...document.querySelectorAll('button')].filter(x=>x.offsetWidth&&/(Show|Hide) answer/i.test(x.textContent)).map(x=>x.textContent.trim().slice(0,20));const B=c&&c.querySelector('.rg-body');return {h:B?B.innerText+B.querySelectorAll('*').length:null,l,a:window.AwsajPlayer.answer.shown(),cut:c?c.scrollHeight-c.clientHeight:0}});
   const t0=await T(); if(t0.h==null){S.rg.err.push(slug+' '+q+': no big view');await ctx.close();continue} S.rg.n++;
   await p.evaluate(()=>window.AwsajPlayer.answer.toggle()); await wait(900); const t1=await T(); if(t1.h!==t0.h) S.rg.answer++; if(t1.l.some(x=>/Hide/.test(x))) S.rg.label++; if(t1.cut>4) {S.rg.cut++;S.rg.err.push(slug+' '+q+' taller by '+t1.cut)}
   if(S.rg.n<=6) await p.screenshot({path:path.join(OUT,`window-${slug}-${q}.png`)});
   // another new problem: its answer is hidden and the button says Show answer
   await p.evaluate(()=>{const x=document.querySelector('[data-rg="same"]');x&&x.click()}); await wait(1300); const t2=await T(); if(!t2.a&&!t2.l.some(x=>/Hide/.test(x))) S.rg.back++;
   if(p.errs.length) S.rg.err.push(slug+' '+q+' '+p.errs[0].slice(0,120)); }catch(e){S.rg.err.push(slug+' '+q+' '+e.message.slice(0,140))} if(ctx) await ctx.close(); }
 for(const [slug,q] of CH){ let ctx,p; try{ [ctx,p]=await open(slug); await p.waitForFunction(()=>window.AwsajSteps&&window.AwsajSteps.ready,null,{timeout:30000}); await wait(800);
   await p.evaluate(q=>{const c=document.querySelector(`#stage .pm[data-q="${q}"]`);if(c)window.AwsajPlayer.nav.go(window.AwsajPlayer.slides.indexOf(c.closest('section')))},q); await wait(700);
   await p.evaluate(async q=>{await window.AwsajSteps.open(q)},q); await wait(900); for(let i=0;i<9;i++){ await p.evaluate(()=>{const A=window.AwsajSteps;try{(A.next||A.step||(()=>{}))()}catch(e){}; const x=[...document.querySelectorAll('button')].filter(z=>z.offsetWidth&&/^(Next step|Next|All steps|Show all)$/i.test((z.textContent||z.title||'').trim())&&z.closest('#cpa,.cpa,.ps,#steps,.steps,[class*=step]'))[0]; if(x)x.click()}); await wait(250);} 
   await wait(500); S.ch.n++; await p.screenshot({path:path.join(OUT,`steps-${slug}-${q}.png`)}); if(p.errs.length) S.ch.err.push(slug+' '+p.errs[0].slice(0,120)); }catch(e){S.ch.err.push(slug+' '+q+' '+e.message.slice(0,140))} if(ctx) await ctx.close(); }
 await b.close(); console.log(JSON.stringify(S,null,1)); fs.writeFileSync(path.join(OUT,'look.json'),JSON.stringify(S,null,1)); })();
