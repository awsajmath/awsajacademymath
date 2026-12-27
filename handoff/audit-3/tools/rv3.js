// node rv3.js PART OF : every lesson -> rv/<slug>-slides.jpg (answers shown), -steps.jpg, -paper.jpg and slim/<slug>.txt. LIST=file of slugs, W=workers
const {chromium}=require('playwright');const {execFileSync,execSync}=require('child_process');const fs=require('fs');
const R=process.env.R||'/tmp/a3/repo/',H='/tmp/a3/',O=H+(process.env.RUN||'run1')+'/',D=O+'rv/',X=O+'slim/',T=O+'tmp/',A=O+'rec/',PORT=process.env.PORT||8123;
let J=process.env.LIST?fs.readFileSync(process.env.LIST,'utf8').trim().split(/\s+/):process.argv.slice(2);
const cl=x=>(x||'').replace(/<style[\s\S]*?<\/style>|<svg[\s\S]*?<\/svg>/g,'').replace(/<[^>]+>/g,' ').replace(/&nbsp;/g,' ').replace(/\s+/g,' ').trim();
const W=+process.env.W||4;const js=f=>{try{return JSON.parse(fs.readFileSync(R+'lessons/'+f))}catch(e){return {}}};
const VIS=()=>[...document.querySelectorAll('section')].filter(x=>x.offsetParent&&x.getBoundingClientRect().width>200)[0];
for(const x of [D,X,T,A])fs.mkdirSync(x,{recursive:true});
(async()=>{const b=await chromium.launch();let n=0;const t0=Date.now();
await Promise.all([...Array(W)].map(async()=>{const C=await b.newContext({viewport:{width:1366,height:768},serviceWorkers:'block',reducedMotion:'reduce',timezoneId:'Asia/Qatar'});for(;;){const i=n++;if(i>=J.length)return;const s=J[i];if(fs.existsSync(X+s+'.txt'))continue;let c;try{
 const p=await C.newPage();c=p;const errs=[];
 p.on('pageerror',e=>errs.push(e.message.slice(0,150)));p.on('response',r=>{if(r.status()>=400&&!/steps-write/.test(r.url()))errs.push(r.status()+' '+r.url().slice(21))});
 await p.route(/googleapis|drive\.google|fonts\.g|youtube|gstatic/,r=>r.abort());
 await p.addInitScript(()=>{window.AWSAJ_ASK_OFF=true;try{localStorage.clear();sessionStorage.clear()}catch(e){}const st=window.setTimeout;window.setTimeout=(f,ms,...a)=>st(f,Math.min(ms||0,ms>60?ms/6:ms||0),...a)});
 await p.goto(`http://localhost:${PORT}/lessons/${s}/?layout=aplus&bar=simple&stems=auto`,{timeout:60000});
 await p.waitForFunction(()=>window.AwsajPlayer&&AwsajPlayer.slides&&AwsajPlayer.nav&&window.AwsajSteps,null,{timeout:30000});await p.waitForTimeout(700);
 const N=await p.evaluate(()=>AwsajPlayer.slides.length);const f=[];let txt='##### '+s+'\n',mast=0,hw=0;const rec=[];
 for(let q=0;q<N;q++){await p.evaluate(q=>AwsajPlayer.nav.go(q),q);await p.waitForTimeout(140);
  const t=await p.evaluate(v=>{const e=eval('('+v+')()');return e?[e.dataset.sec||'',e.innerText.replace(/\s+/g,' ')]:['','']},''+VIS);
  if(/^Homework/i.test(t[0])){if(!hw++)txt+=`(${q+1} on: Homework)\n`;continue} if(/^Mastery/i.test(t[0])||/^\s*Mastery/i.test(t[1])){if(!mast++)txt+=`(${q+1} on: Mastery Practice)\n`;continue}
  const isAns=/^(You Do|Check|Warm-up) answers/i.test(t[1]);
  const ST=`(()=>{const S=(${VIS})();if(!S)return {};const st=e=>{const c=getComputedStyle(e);return [c.borderColor,c.outline,c.boxShadow,c.backgroundColor].join()};const ch=[...S.querySelectorAll('.sch,.spick')];const vis=e=>{const r=e.getBoundingClientRect();return r.width>2&&r.height>2};
   const bx=[...S.querySelectorAll('.jbox,.sbox,.dbox')].filter(vis);const R=S.getBoundingClientRect();let mf=99,off=0;const w=document.createTreeWalker(S,4);let x;while(x=w.nextNode()){if(!x.textContent.trim())continue;const e=x.parentElement;if(!vis(e)||e.closest('button,.answer,.ps-layer,style,.bar'))continue;const g=document.createRange();g.selectNodeContents(x);const r=g.getBoundingClientRect();if(!r.width)continue;const f=parseFloat(getComputedStyle(e).fontSize)*(e.offsetWidth?e.getBoundingClientRect().width/e.offsetWidth:1);if(/[a-z0-9]/i.test(x.textContent)&&f<mf)mf=f;if(r.right>R.right+3||r.bottom>R.bottom+3||r.left<R.left-3)off++}
   return {ch:ch.length,chs:ch.map(st).join('|'),bx:bx.length,empty:bx.filter(e=>!e.textContent.trim()).length,sh:bx.filter(b=>[...b.querySelectorAll('*'),b].some(e=>[...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim())&&(()=>{for(let x=e;x&&x!==S;x=x.parentElement){const c=getComputedStyle(x);if(c.visibility=='hidden'||c.display=='none'||+c.opacity<.05||c.color=='rgba(0, 0, 0, 0)')return false}return true})())).length,mf:Math.round(mf*10)/10,off}})()`;
  const s0=isAns?{}:await p.evaluate(ST);
  const had=await p.evaluate(()=>{const x=[...document.querySelectorAll('button')].filter(x=>x.offsetParent&&/^Show answer/.test(x.innerText.trim()))[0];x&&x.click();return !!x});if(had)await p.waitForTimeout(650);
  const a=await p.evaluate(v=>{const e=eval('('+v+')()');return e?e.innerText.replace(/\s+/g,' '):''},''+VIS);const s1=isAns?{}:await p.evaluate(ST);rec.push([q+1,t[0],t[1],a,had,{ch:s1.ch,ring:s0.chs!==s1.chs,bx:s1.bx,e0:s0.empty,shownBefore:s0.sh,shownAfter:s1.sh,barBefore:/Answer: /.test(t[1])?1:0,e1:s1.empty,mf:s1.mf,off:s1.off}]);
  const am=a.match(/Answer: .*$/);const extra=a===t[1]?'':am?am[0].slice(0,200):/^(Warm-up|Check|Exit)/.test(t[1])?a.slice(0,360):'(picture or boxes filled)';
  if(!isAns)txt+=`[${q+1} ${t[0]}] ${t[1].slice(0,420)}${extra?'  >>AFTER SHOW ANSWER: '+extra:''}\n`;if(isAns)continue;
  const r=await p.evaluate(v=>{const r=eval('('+v+')()').getBoundingClientRect();return [r.x,r.y,r.width,r.height]},''+VIS);const F=`${T}${s}_${String(q+1).padStart(2,0)}.jpg`;
  await p.screenshot({path:F,type:'jpeg',quality:80,animations:'disabled',clip:{x:Math.max(0,r[0]),y:Math.max(0,r[1]),width:Math.min(r[2],1366-r[0]),height:Math.min(r[3],768-r[1])}});f.push(F)}
 execFileSync('montage',['-label','%t',...f,'-tile','4x','-resize','385x','-quality','78','-geometry','+3+3',D+s+'-slides.jpg']);f.forEach(x=>fs.unlinkSync(x));
 fs.writeFileSync(A+s+'.json',JSON.stringify(rec));
 const L=await p.evaluate(()=>({k:LESSON.keyWords,c:LESSON.ccss,w:LESSON.wrm}));txt+='CCSS '+L.c+' | '+L.w+'\nKEYWORDS '+cl(JSON.stringify(L.k)).slice(0,400)+'\n';
 const sw=js('steps-write/'+s+'.json'),g3=js('guide3/'+s+'.json');
 for(const g of g3.slides||[])if(!/check (the|your|what we)/i.test(g.say||''))txt+=(`GUIDE ${g.n} SAY ${g.say||''} | ASK ${g.ask||''} | RIGHT ${(g.look_for||{}).right||''} | MISTAKE ${(g.look_for||{}).mistake||''}`).slice(0,340)+'\n';
 for(const q in sw)if(/^(ido|wedo|youdo|exit)/.test(q))txt+=(`STEPS ${q} ${(sw[q].steps||[]).join(' / ')} | WHY ${sw[q].why||''} | ANS ${sw[q].answer||''}`).slice(0,360)+'\n';
 const qs=Object.keys(sw);const y=[];const pick=[qs.find(q=>/^wedo/.test(q)),qs.filter(q=>/^youdo/.test(q)).pop()].filter(Boolean);
 for(const q of pick){const ok=await p.evaluate(q=>{try{AwsajSteps.open(q);return true}catch(e){return false}},q);if(!ok){txt+='STEPS WINDOW DID NOT OPEN '+q+'\n';continue}await p.waitForTimeout(500);let last='',k=0;for(;k<18;k++){const w=await p.evaluate(()=>{const e=document.querySelector('.ps-layer,.ps-win,.ps-card,[class*=ps-]');return document.body.innerText.length+'|'+(e?e.innerText:'')});if(k&&w===last)break;last=w;const F=`${T}y_${s}_${q}_${String(k).padStart(2,0)}.jpg`;await p.screenshot({path:F,type:'jpeg',quality:78,animations:'disabled'});y.push(F);await p.evaluate(()=>AwsajSteps.next());await p.waitForTimeout(260)}
  await p.keyboard.press('Escape');await p.waitForTimeout(120)}
 if(y.length){const keep=y.length>12?y.filter((_,i)=>i%2==0||i==y.length-1):y;execFileSync('montage',['-label','%t',...keep,'-tile','4x','-resize','385x','-quality','78','-geometry','+3+3',D+s+'-steps.jpg']);y.forEach(x=>fs.unlinkSync(x))}
 for(const pdf of (process.env.PDF||i%4==0)?['sheet','extra']:[]){const P=`${R}lessons/${s}/${pdf}.pdf`;if(!fs.existsSync(P))continue;const pre=`${T}pp_${s}_${pdf}`;execSync(`pdftoppm -r 45 -jpeg '${P}' '${pre}'`);const l=fs.readdirSync(T).filter(x=>x.startsWith(`pp_${s}_${pdf}`)).sort().map(x=>T+x);execFileSync('montage',[...l,'-tile','6x','-geometry','+3+3','-quality','78',D+s+'-'+pdf+'.jpg']);l.forEach(x=>fs.unlinkSync(x))}
 if(errs.length)txt+='PAGE ERRORS '+[...new Set(errs)].slice(0,8).join(' ; ')+'\n';fs.writeFileSync(X+s+'.txt',txt)}catch(e){console.log(s,'FAIL',e.message.slice(0,200))}
 if(c)await c.close();if(i%25==24)console.log(i+1,Math.round((Date.now()-t0)/1000)+'s')}}));await b.close();console.log('done',Math.round((Date.now()-t0)/1000)+'s')})()
