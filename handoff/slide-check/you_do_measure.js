// node handoff/slide-check/you_do_measure.js OUT.json [--pic DIR] LESSON...   the You Do answers slide: rows on each other, off the slide, drawings too small to see
const fs=require('fs'),{chromium}=require('playwright'),{serve}=require(require('path').resolve(__dirname,'..','..')+'/lessons/_kit/tool_open.js');
(async()=>{const A=process.argv.slice(2),out=A.shift();let pic=null;if(A[0]==='--pic'){A.shift();pic=A.shift()}
const srv=await serve(),b=await chromium.launch(),R={},Q=A.slice();
await Promise.all([1,2,3,4,5].map(async()=>{const c=await b.newContext({viewport:{width:1366,height:768},serviceWorkers:'block',reducedMotion:'reduce'});
while(Q.length){const s=Q.shift(),p=await c.newPage();try{await p.route(/^https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
await p.goto(`http://127.0.0.1:${srv.port}/lessons/${s}/index.html?layout=aplus&bar=simple&stems=auto`);await p.waitForFunction(()=>window.AwsajAplus&&AwsajAplus.ready);await p.waitForTimeout(400);
const n=await p.evaluate(()=>AwsajPlayer.slides.findIndex(s=>s.querySelector('.ylist.ans')));if(n<0){R[s]=null;await p.close();continue}
await p.evaluate(i=>AwsajPlayer.nav.go(i,-1),n);await p.waitForTimeout(500);
await p.evaluate(()=>{const x=[...document.querySelectorAll('button')].filter(x=>x.offsetParent&&/^Show answer/.test(x.innerText.trim()))[0];x&&x.click()});await p.waitForTimeout(400);
R[s]=await p.evaluate(()=>{const sl=AwsajPlayer.slides[AwsajPlayer.nav.cur()],S=sl.getBoundingClientRect(),z=1600/S.width,inn=sl.querySelector('.fillin');
const ink=e=>{const r=document.createRange();let B=null;const add=q=>{if(q.width<1||q.height<1)return;const x=(q.left-S.left)*z,y=(q.top-S.top)*z,X=(q.right-S.left)*z,Y=(q.bottom-S.top)*z;B=B?[Math.min(B[0],x),Math.min(B[1],y),Math.max(B[2],X),Math.max(B[3],Y)]:[x,y,X,Y]};
const w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);while(w.nextNode()){const t=w.currentNode;if(!t.nodeValue.trim()||t.parentElement.closest('style,script,template,.kd,svg'))continue;if(!t.parentElement.checkVisibility({visibilityProperty:true}))continue;r.selectNodeContents(t);[...r.getClientRects()].forEach(q=>{const f=q.height*.12;add({left:q.left,right:q.right,top:q.top+f,bottom:q.bottom-f,width:q.width,height:q.height})})}
e.querySelectorAll('.jbox,.sbox,svg,img').forEach(x=>{if(!x.parentElement.closest('svg'))add(x.getBoundingClientRect())});return B&&B.map(Math.round)};
const L=[...sl.querySelectorAll('.ylist.ans > li')];const can=[...sl.querySelectorAll('*')].find(x=>x.children.length<2&&x.offsetParent&&/^I can/i.test(x.textContent.trim()));
const o=[];const rows=L.map(li=>{const q=ink(li.querySelector('.q')),a=ink(li.querySelector('.a')),sv=[...li.querySelectorAll('svg,img')].filter(x=>!x.parentElement.closest('svg')).map(x=>Math.round(x.getBoundingClientRect().height*z));const yw=[...li.querySelectorAll('.q')].map(x=>+(parseFloat(getComputedStyle(x).fontSize)*(x.currentCSSZoom||1)).toFixed(1))[0];return{q,a,sv,fs:yw}});
const top=sl.querySelector('.fillarea,.fillin').getBoundingClientRect();const T=(top.top-S.top)*z;
rows.forEach((r,i)=>{for(const k of['q','a'])if(r[k]){if(r[k][2]>1590)o.push(`${i+1}${k} right ${r[k][2]}`);if(r[k][3]>895)o.push(`${i+1}${k} bottom ${r[k][3]}`);if(r[k][1]<T-14)o.push(`${i+1}${k} top ${r[k][1]}<${Math.round(T)}`)}
if(r.q&&r.a&&r.q[2]>r.a[0]+4&&r.q[3]>r.a[1]&&r.q[1]<r.a[3])o.push(`${i+1} q on a`);
const m=rows[i+1];if(m)for(const k of['q','a'])if(r[k]&&m[k]&&r[k][3]>m[k][1]+6)o.push(`${i+1}${k} on ${i+2}${k} ${r[k][3]-m[k][1]}`);
if(r.sv.some(h=>h<40))o.push(`${i+1} tiny pic ${r.sv.join()}`)});
return{n:AwsajPlayer.nav.cur()+1,k:inn.style.zoom,c:inn.className,fs:rows.map(r=>r.fs),o,rows}});
if(pic)await p.locator('body').evaluate(()=>0),await p.screenshot({path:`${pic}/${s}.png`,clip:await p.evaluate(()=>{const r=AwsajPlayer.slides[AwsajPlayer.nav.cur()].getBoundingClientRect();return{x:r.x,y:r.y,width:r.width,height:Math.min(r.height,768-r.y)}})});
}catch(e){R[s]={err:String(e).slice(0,200)}}await p.close()}}));fs.writeFileSync(out,JSON.stringify(R));await b.close();srv.close()})()
