// node site.js PORT ROOT OUT.json SHOTDIR
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const [PORT,ROOT,OUT,SHOTS]=process.argv.slice(2,6);const BASE=`http://127.0.0.1:${PORT}/`;
const idx=JSON.parse(fs.readFileSync(path.join(ROOT,'lessons/index.json'))).lessons;
const norm=s=>(s||'').toLowerCase().replace(/[^a-z0-9]+/g,' ').trim();
const idxTitles=new Set(idx.map(e=>norm(e.title)));
fs.mkdirSync(SHOTS,{recursive:true});
const R={views:{},links:{},readyLessons:{},readyProblems:[],clipProblems:[],errors:[],finder:[],counts:{readyClicked:0,clipsClicked:0,togglesClicked:0}};
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1400,height:900}});
  await ctx.addInitScript(()=>{window.open=()=>null;});
  const p=await ctx.newPage();let view='home';const errs=[];
  p.on('pageerror',e=>errs.push({view,type:'pageerror',msg:e.message.slice(0,300)}));
  p.on('console',m=>{if(m.type()==='error'&&!/favicon/.test(m.text()))errs.push({view,type:'console',msg:m.text().slice(0,300)});});
  p.on('response',r=>{if(r.status()>=400&&!/favicon/.test(r.url()))errs.push({view,type:'http'+r.status(),msg:r.url()});});
  const addLink=(href,src)=>{if(!href||href.startsWith('javascript:')||href.startsWith('#'))return;let u;try{u=new URL(href,BASE).href;}catch(e){return;}(R.links[u]=R.links[u]||new Set()).add(src);};
  const collectLinks=async(scope,src)=>{const hs=await p.$$eval(scope+' a[href]',a=>a.map(x=>x.getAttribute('href'))).catch(()=>[]);hs.forEach(h=>addLink(h,src));return hs.length;};
  const done=new Set();
  const keyOf=async el=>el.evaluate(e=>{let s=e;for(let i=0;i<3&&s.parentElement;i++)s=s.parentElement;return (e.title||'')+'|'+e.innerText+'|'+(s.innerText||'').slice(0,120);});
  async function processReady(src){const bs=await p.$$('button[data-ready]');let n=0;
    for(const btn of bs){if(!(await btn.isVisible()))continue;const k='R'+src.split('/')[0]+(await keyOf(btn));if(done.has(k))continue;done.add(k);n++;
      try{await btn.scrollIntoViewIfNeeded();await btn.click({timeout:3000});}catch(x){R.readyProblems.push({src,msg:'click failed: '+(await btn.getAttribute('title'))});continue;}
      const m=await p.waitForSelector('[data-ready-menu]',{timeout:2000}).catch(()=>null);R.counts.readyClicked++;
      if(!m){R.readyProblems.push({src,msg:'READY menu did not open: '+(await btn.getAttribute('title'))});continue;}
      const info=await p.evaluate(()=>{const m=document.querySelector('[data-ready-menu]');const r=m.getBoundingClientRect();return {opts:[...m.querySelectorAll('[data-ready-opt]')].map(a=>[a.dataset.readyOpt,a.getAttribute('href')]),all:[...m.querySelectorAll('a[href]')].map(a=>a.getAttribute('href')),title:(m.querySelector('div div div:nth-child(2)')||{}).innerText||'',inView:r.left>=0&&r.top>=0&&r.right<=innerWidth+1&&r.bottom<=innerHeight+1,txt:m.innerText};});
      info.all.forEach(h=>addLink(h,src+' · READY menu'));
      const sl=(info.opts.find(o=>o[0]==='slides')||[])[1];const lp=sl?sl.replace(/#.*$/,''):null;
      if(lp){(R.readyLessons[lp]=R.readyLessons[lp]||new Set()).add(src);
        const e=idx.find(x=>x.path===lp);if(!e)R.readyProblems.push({src,msg:'READY points to a lesson not in index.json: '+lp});
        else{if(!info.opts.find(o=>o[0]==='sheet'))R.readyProblems.push({src,msg:'READY menu has no Student sheet: '+lp});if(e.extra&&!info.opts.find(o=>o[0]==='extra'))R.readyProblems.push({src,msg:'READY menu missing Extra Practice: '+lp});}}
      else R.readyProblems.push({src,msg:'READY menu has no Presentation: '+info.txt.slice(0,80)});
      if(!info.inView)R.readyProblems.push({src,msg:'READY menu off-screen: '+lp});
      if(/undefined|NaN/.test(info.txt))R.readyProblems.push({src,msg:'READY menu text shows undefined/NaN: '+info.txt.slice(0,100)});
      await p.keyboard.press('Escape');await p.waitForTimeout(40);
      if(await p.$('[data-ready-menu]')){R.readyProblems.push({src,msg:'READY menu does not close on Esc'});await p.mouse.click(5,5);}
    }return n;}
  async function processClips(src){const bs=await p.$$('button[title*="click to open"], button[title*="No file for this exact lesson"]');let n=0;
    for(const btn of bs){if(!(await btn.isVisible().catch(()=>false)))continue;const k='C'+src.split('/')[0]+(await keyOf(btn));if(done.has(k))continue;done.add(k);n++;
      try{await btn.scrollIntoViewIfNeeded();await btn.click({timeout:3000});}catch(x){R.clipProblems.push({src,msg:'click failed'});continue;}
      const pan=await p.waitForSelector('[data-respanel]:not([data-ready-menu])',{timeout:1500}).catch(()=>null);R.counts.clipsClicked++;
      if(!pan){R.clipProblems.push({src,msg:'paperclip popup did not open: '+(await btn.getAttribute('title'))});continue;}
      const info=await p.evaluate(()=>{const m=document.querySelector('[data-respanel]:not([data-ready-menu])');const t=(m.querySelector('div div div:nth-child(2)')||{}).innerText||'';
        return {title:t,ready:!!m.querySelector('[data-ready-box]'),readyOpt:[...m.querySelectorAll('[data-ready-box] [data-ready-opt]')].map(a=>[a.dataset.readyOpt,a.getAttribute('href')]),links:[...m.querySelectorAll('a[href]')].map(a=>a.getAttribute('href')),txt:m.innerText.slice(0,2000)};});
      info.links.forEach(h=>addLink(h,src+' · 📎 '+info.title));
      const sl=(info.readyOpt.find(o=>o[0]==='slides')||[])[1];if(sl){const lp=sl.replace(/#.*$/,'');(R.readyLessons[lp]=R.readyLessons[lp]||new Set()).add(src+' · 📎');}
      if(!info.ready&&idxTitles.has(norm(info.title)))R.clipProblems.push({src,msg:'paperclip "'+info.title+'" matches a built lesson title but shows no ▶ READY box'});
      if(/\bundefined\b|\bNaN\b|\[object/.test(info.txt))R.clipProblems.push({src,msg:'paperclip "'+info.title+'" text shows undefined/NaN'});
      if(!info.links.length&&!info.ready&&!/no file|nothing|search|build/i.test(info.txt))R.clipProblems.push({src,msg:'paperclip "'+info.title+'" has no links'});
      {const x0=await p.$('[data-respanel]:not([data-ready-menu]) button[title="Close this panel"]');if(x0)await x0.click();else R.clipProblems.push({src,msg:'paperclip popup has no ✕ close'});await p.waitForTimeout(30);}
      if(await p.$('[data-respanel]:not([data-ready-menu])')){const x=await p.$('[data-respanel] button[title="Close this panel"]');if(x)await x.click();else await p.mouse.click(5,5);}
    }return n;}
  const NAVTXT=/^(AWSAJ MATH|PK4|K|G1|G2|G3|G4|G5|FLUENCY UP!|POWER UP!|ASSESSMENTS|STANDARDS|HOW WE TEACH|MY TEACHING|A−|A\+|← ALL GRADES|← HOME|Overview|Standards|Units|Weekly Pacing|Assessments|SIGN IN|Sign in|✕)$/;
  const viewSig=()=>p.evaluate(()=>{const t=[...document.querySelectorAll('button')].filter(b=>/^(Overview|Standards|Units|Weekly Pacing|Assessments)$/.test(b.innerText.trim())&&getComputedStyle(b).fontWeight>=600).map(b=>b.innerText.trim()).join(',');const h=document.querySelector('h1');return (h?h.innerText.slice(0,60):'')+'|'+t+'|'+document.body.innerText.slice(0,120);});
  async function explore(src,restore){view=src;const e0=errs.length;await p.waitForTimeout(300);
    let r=0,c=0,t=0,left=0;const sig0=await viewSig();
    r+=await processReady(src);c+=await processClips(src);await collectLinks('body',src);
    const cap=+(process.env.TCAP||250);
    const tEnd=Date.now()+(+(process.env.VBUDGET||300))*1000;
    for(let it=0;it<cap&&Date.now()<tEnd;it++){
      const info=await p.$$eval('button',(bs,NAV)=>bs.map((b,i)=>{const tx=b.innerText.trim().replace(/\s+/g,' '),ti=b.title||'';
        let s=b;for(let k=0;k<3&&s.parentElement;k++)s=s.parentElement;
        const ok=!!b.offsetParent&&!b.disabled&&!b.dataset.ready&&!b.closest('[data-respanel]')&&!new RegExp(NAV).test(tx)&&!/resources|No file|Customized|Hover for|click to open|Close|Smaller|Larger|Sign/i.test(ti)&&!/^\d+$/.test(tx);
        return ok&&!/^(AT TARGET|APPROACHING|EMERGING|ADVANCED)$/.test(tx)?[i,(ti+'|'+tx.slice(0,80)+'|'+(s.innerText||'').slice(0,200)).replace(/[▸▾]/g,'')]:null;}).filter(Boolean),NAVTXT.source);
      const nx=info.find(([i,k])=>!done.has('T'+src+k));if(!nx)break;done.add('T'+src+nx[1]);
      const b=(await p.$$('button'))[nx[0]];if(!b)continue;if(process.env.DBG)console.log('CLICK',src,nx[1].slice(0,70).replace(/\n/g,' '));
      try{await b.scrollIntoViewIfNeeded({timeout:2000});await b.click({timeout:2000});t++;R.counts.togglesClicked++;}catch(x){continue;}
      await p.waitForTimeout(120);
      if(await p.$('[data-respanel]')){await p.mouse.click(3,300);await p.waitForTimeout(60);} // a popover of some other kind
      const s=await viewSig();
      if(s.split('|').slice(0,2).join('|')!==sig0.split('|').slice(0,2).join('|')){left++;if(process.env.DBG)console.log('LEFT VIEW via',nx[1].slice(0,80));await restore();await p.waitForTimeout(250);continue;}
      r+=await processReady(src);c+=await processClips(src);await collectLinks('body',src);
    }
    const txt=await p.evaluate(()=>document.body.innerText);const bad=[];
    for(const [re,n] of [[/\bundefined\b/,'undefined'],[/\bNaN\b/,'NaN'],[/\[object/,'[object'],[/\bTODO\b/,'TODO'],[/&(lt|gt|amp|quot);/,'HTML entity']]){const m=txt.match(re);if(m)bad.push(n+': …'+txt.slice(Math.max(0,m.index-40),m.index+40).replace(/\s+/g,' ')+'…');}
    R.views[src]={ready:r,clips:c,buttonsClicked:t,leftView:left,textIssues:bad,errors:errs.slice(e0).map(x=>x.type+' '+x.msg)};
    if(errs.length>e0||bad.length){await p.screenshot({path:path.join(SHOTS,'site_'+src.replace(/\W+/g,'_')+'.png')});}
    console.log(src,'ready',r,'clips',c,'buttons',t,'left',left,'errs',errs.length-e0,'text',bad.length);}
  const nav=async label=>{await p.click(`button.mono:text-is("${label}")`,{timeout:5000});await p.waitForTimeout(400);};
  const home=async()=>{await p.goto(BASE,{waitUntil:'networkidle'});};
  await home();await explore('home',home);
  for(const g of (process.env.GR||'PK4,K,G1,G2,G3,G4,G5').split(',')){
    for(const t of ['Overview','Standards','Units','Weekly Pacing','Assessments']){
      const go=async()=>{await home();await nav(g);await p.click(`button:text-is("${t}")`,{timeout:5000});await p.waitForTimeout(300);};
      try{await go();}catch(x){R.errors.push(`${g}/${t}: tab not found`);continue;}
      await explore(g+'/'+t,go);
    }
  }
  for(const t of (process.env.TOP||'FLUENCY UP!,POWER UP!,ASSESSMENTS,STANDARDS,HOW WE TEACH,MY TEACHING').split(',')){
    const go=async()=>{await home();await nav(t);};
    try{await go();}catch(x){R.errors.push(t+': nav button not found');continue;}
    if(t==='STANDARDS'){view='LessonFinder';
      const inp=await p.$('input');
      if(!inp)R.errors.push('Lesson Finder: no search box on STANDARDS');
      else{for(const q of ['add','fraction','time','zzzqqq','1.OA','compare']){await inp.fill(q);await p.waitForTimeout(400);
        const n=await p.evaluate(()=>document.querySelectorAll('button[data-ready]').length);const txt=await p.evaluate(()=>document.body.innerText);
        R.finder.push({q,readyVisible:n,undefined:/\bundefined\b|NaN/.test(txt)});await processReady('LessonFinder:'+q);await processClips('LessonFinder:'+q);await collectLinks('body','LessonFinder');}
        await inp.fill('');}
    }
    await explore(t,go);
  }
  // link checks (local only)
  const local=Object.keys(R.links).filter(u=>u.startsWith(BASE));const ext=Object.keys(R.links).filter(u=>!u.startsWith(BASE));
  const broken=[];
  for(const u of local){const clean=u.replace(/#.*$/,'');let st=0;try{const r=await ctx.request.get(clean,{timeout:15000});st=r.status();const body=st<400?await r.body():null;if(st<400&&body&&body.length===0)st=-1;}catch(x){st=-2;}
    if(st>=400||st<0)broken.push({url:u.replace(BASE,''),status:st,from:[...R.links[u]].slice(0,4)});}
  R.linkSummary={local:local.length,external:ext.length,broken:broken.length};R.brokenLinks=broken;R.externalHosts={};ext.forEach(u=>{try{const h=new URL(u).host;R.externalHosts[h]=(R.externalHosts[h]||0)+1;}catch(e){}});
  // index.json lessons never offered by a READY anywhere on the site
  R.lessonsWithoutReady=idx.filter(e=>!R.readyLessons[e.path]).map(e=>e.path);
  R.readyLessonCount=Object.keys(R.readyLessons).length;
  R.allErrors=errs;
  const ser=JSON.parse(JSON.stringify(R,(k,v)=>v instanceof Set?[...v]:v));delete ser.links;ser.readyLessons=Object.fromEntries(Object.entries(ser.readyLessons).map(([k,v])=>[k,v.slice(0,5)]));
  fs.writeFileSync(OUT,JSON.stringify(ser,null,1));
  console.log('links',R.linkSummary,'readyLessons',R.readyLessonCount,'withoutReady',R.lessonsWithoutReady.length,'readyProblems',R.readyProblems.length,'clipProblems',R.clipProblems.length,'errs',errs.length);
  await b.close();})();
