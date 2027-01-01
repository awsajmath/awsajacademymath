// Mockups only: the lesson list before, option 1 and option 2. Serve the repo on port 8123, then: node shots.js <out folder>
const {chromium}=require('playwright');const OUT=process.argv[2];
const BIG=`.pc-in .pc-tag{font-size:13px;padding:7px 0 6px;font-weight:800}
.pc-in .pc-test .pc-tt small,.pc-in .pc-test .pc-tt small.nt{color:#1A1614}
.pc-in .pc-tag:not(.s)::before{content:"\\2605  "}`;
const CSS={before:'',
'1':BIG+`.pc-in .pc-test:not(.req){background:#F6C96A;border:2px solid #1A1614;border-left:8px solid #1A1614}
.pc-in .pc-test:not(.req) .pc-tag{background:#fff;color:#1A1614;border-color:#1A1614}
.pc-in .pc-test.req{background:#1A1614;border:2px solid #1A1614;border-left:8px solid #B3261E}
.pc-in .pc-test.req .pc-tt :is(b,small,small.nt),.pc-in .pc-test.req .pc-f :not(a,button,a *,button *){color:#fff!important}
.pc-in .pc-test.req .pc-tag{background:#F6C96A;color:#1A1614;border-color:#F6C96A}
.pc-in .pc-test.req .ab3-blk,.pc-in .pc-test.req .ab3-sw{border-color:#fff!important}`,
'2':BIG+`.pc-in .pc-test:not(.req){background:color-mix(in srgb,var(--e) 62%,#fff);border:2px dashed #1A1614;border-left:8px solid #1A1614}
.pc-in .pc-test:not(.req) .pc-tag{background:#fff;color:#1A1614;border-color:#1A1614}
.pc-in .pc-test.req{background:var(--e);border:4px solid #1A1614;border-left:14px solid #1A1614}
.pc-in .pc-test.req .pc-tag{background:#1A1614;color:#fff;border-color:#1A1614}`};
// grade, domain, unit
const S=[['PK4',null],['K',1],['1',1],['2',1],['3',2],['4',2],['5',3]];
(async()=>{const b=await chromium.launch();
await Promise.all(S.map(async([g,D])=>{const p=await b.newPage({serviceWorkers:'block',viewport:{width:1360,height:1200},deviceScaleFactor:2});
await p.goto('http://localhost:8123/index.html?layout=aplus&bar=simple');await p.waitForTimeout(2500);
await p.locator('#maTop [data-grade]').filter({hasText:new RegExp('^'+g+'$')}).first().click();await p.waitForSelector('.do .pc-cell',{timeout:20000});await p.waitForTimeout(800);
const n=await p.locator('.do .pc-cell').count();let ok=false;
for(let i=D??0;i<n&&!ok;i++){await p.evaluate(i=>document.querySelectorAll('.do .pc-cell')[i].click(),i);await p.waitForTimeout(150);
 const m=await p.locator('.un .pc-cell').count();for(let j=m-1;j>=0&&!ok;j--){await p.evaluate(j=>document.querySelectorAll('.un .pc-cell')[j].click(),j);await p.waitForTimeout(150);
 ok=await p.evaluate(pk=>{const k=[...(document.querySelector('.pc-in')||{children:[]}).children];return (pk||k.some(e=>e.matches('.pc-test.req')))&&k.some(e=>e.matches('.pc-test:not(.req)'))&&k.some(e=>e.matches('.pc-row:not(.pc-lh)'))},g=='PK4')}}
if(!ok){console.log(g,'no unit with all three');}

await p.evaluate(()=>{document.querySelectorAll('body *').forEach(e=>{if(getComputedStyle(e).position==='fixed'||e.id==='maTop')e.style.visibility='hidden'});const s=document.createElement('style');s.id='mk';document.head.append(s)});
for(const v of ['before','1','2']){await p.evaluate(c=>document.getElementById('mk').textContent=c,CSS[v]);await p.waitForTimeout(150);
 const r=await p.evaluate(()=>{const lum=c=>{const [r,g,b]=c.map(x=>{x/=255;return x<=.03928?x/12.92:((x+.055)/1.055)**2.4});return .2126*r+.7152*g+.0722*b};
  const cv=document.createElement('canvas').getContext('2d',{willReadFrequently:true});const rgb=s=>{cv.clearRect(0,0,1,1);cv.fillStyle=s;cv.fillRect(0,0,1,1);const d=cv.getImageData(0,0,1,1).data;return [d[0],d[1],d[2],d[3]]};
  let min=99,w='';document.querySelectorAll('.pc-in .pc-test *').forEach(e=>{if(![...e.childNodes].some(t=>t.nodeType==3&&t.textContent.trim())||!e.getClientRects().length)return;let n=e,bg;while((bg=rgb(getComputedStyle(n).backgroundColor))[3]<250)n=n.parentElement;const a=lum(rgb(getComputedStyle(e).color).slice(0,3)),z=lum(bg.slice(0,3)),c=(Math.max(a,z)+.05)/(Math.min(a,z)+.05);if(c<min){min=c;w=e.className+':'+e.textContent.slice(0,30)}});
  const q=document.querySelector('.pc-in'),k=[...q.children],R=e=>{const r=e.getBoundingClientRect();return [r.left+scrollX,r.top+scrollY,r.right+scrollX,r.bottom+scrollY]};
  return {min:min.toFixed(1),w,e:getComputedStyle(q).getPropertyValue('--e'),box:R(q),rows:k.map(e=>[e.matches('.pc-test.req')?'R':e.matches('.pc-test')?'S':e.matches('.pc-row:not(.pc-lh)')?'L':'-',...R(e)])}});
 console.log(g,v,r.e,'lowest contrast',r.min,r.w);
 // last lesson to the first required row after it, plus one row; else the first required row on
 const t=r.rows.map(x=>x[0]).join('');let R=t.lastIndexOf('R'),a,z;const s=t.lastIndexOf('L',R);if(g=='1'){a=Math.max(0,R-6);z=Math.min(R+1,t.length-1)}else if(s>=0){a=s;z=R}else if(R<0){z=t.lastIndexOf('S');a=t.lastIndexOf('L',z)}else{a=R;z=Math.max(t.indexOf('L',R),t.indexOf('S',R))}
 console.log(g,t,a,z);
 await p.screenshot({path:`${OUT}/${g}-${v}.png`,fullPage:true,clip:{x:r.box[0],y:r.rows[a][2]-8,width:r.box[2]-r.box[0],height:r.rows[z][4]-r.rows[a][2]+16}})}
await p.close()}));await b.close()})()
