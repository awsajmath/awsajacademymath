// node handoff/slide-check/fillscan.js OUT.json LESSON...   every answers slide: which drawn boxes were filled, where, and what the key says (then fillscan_judge.py)
const fs=require('fs'),{chromium}=require('playwright'),{serve}=require(require('path').resolve(__dirname,'..','..')+'/lessons/_kit/tool_open.js');
(async()=>{const [out,...Q]=process.argv.slice(2),srv=await serve(),b=await chromium.launch(),R={};
await Promise.all([1,2,3,4].map(async()=>{const c=await b.newContext({viewport:{width:1366,height:768},serviceWorkers:'block',reducedMotion:'reduce'});
while(Q.length){const s=Q.shift(),p=await c.newPage();try{await p.route(/^https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
await p.goto(`http://127.0.0.1:${srv.port}/lessons/${s}/index.html?layout=aplus&bar=simple&stems=auto`);await p.waitForFunction(()=>window.AwsajAplus&&AwsajAplus.ready);await p.waitForTimeout(300);
const N=await p.evaluate(()=>AwsajPlayer.slides.map((s,i)=>s.querySelector('.ylist.ans,.acell,.ccell,.wcell')?i:-1).filter(i=>i>=0));R[s]=[];
for(const n of N){await p.evaluate(i=>AwsajPlayer.nav.go(i,-1),n);await p.waitForTimeout(250);
await p.evaluate(()=>{const x=[...document.querySelectorAll('button')].filter(x=>x.offsetParent&&/^Show answer/.test(x.innerText.trim()))[0];x&&x.click()});await p.waitForTimeout(250);
R[s].push(...await p.evaluate(n=>{const S=AwsajPlayer.slides[n],B=S.getBoundingClientRect(),z=1600/B.width,o=[];
S.querySelectorAll('.ylist.ans > li,.acell,.ccell,.wcell').forEach((c,i)=>{const f=[...c.querySelectorAll('[data-mg-rev]')].map(e=>{const r=e.getBoundingClientRect();return{t:e.tagName,v:(e.getAttribute('data-mg-v')||(e.querySelector&&[...e.querySelectorAll('.mgv,text')].map(x=>x.textContent).join('|'))||e.textContent||'').trim(),x:Math.round((r.x-B.x)*z),y:Math.round((r.y-B.y)*z),w:Math.round(r.width*z),h:Math.round(r.height*z),a:[...e.attributes].map(a=>a.name+'='+a.value.slice(0,30)).join(' ').slice(0,200)}});
const red=[...c.querySelectorAll('svg text')].filter(t=>/mg|C62828|C22/i.test(t.outerHTML)).map(t=>{const r=t.getBoundingClientRect();return[t.textContent,Math.round((r.x+r.width/2-B.x)*z),Math.round((r.y+r.height/2-B.y)*z)]});
if(f.length||red.length)o.push({n:n+1,i:i+1,k:c.className||'li',key:((c.querySelector('.a,.aval,.kd.ans,.wansv')||{}).innerText||'').replace(/\s+/g,' ').slice(0,160),q:((c.querySelector('.q')||c).innerText||'').replace(/\s+/g,' ').slice(0,120),f,red})});return o},n))}
}catch(e){R[s]={err:String(e).slice(0,200)}}await p.close()}}));fs.writeFileSync(out,JSON.stringify(R));await b.close();srv.close()})()
