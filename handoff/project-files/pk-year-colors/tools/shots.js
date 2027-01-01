// Mockups only: draws the PK4 year chart before, option 1 and option 2 on a local copy of the site.
// Serve the repo on port 8123, then: node shots.js <out folder>
const {chromium}=require('playwright');const OUT=process.argv[2]||'/tmp/w';
const KIND={n:['#F2C8A0','Numbers and counting'],g:['#E86A5C','Shapes and position'],m:['#9AB88B','Measure'],o:['#8B7FC0','Adding and sharing'],e:['#7FBFB4','Connections']};
const MAP='n m n g n g n m n m n g n o g o g e'.split(' '); // D1 to D18
const BASE=`
.pc .pc-cells.many .pc-cell{padding:0!important;text-align:left;background:color-mix(in srgb,var(--c) 26%,#fff)}
.pc .pc-cells.many .pc-cell b{display:block;flex:none;background:none;border:0;padding:0;margin:0;font-weight:900;letter-spacing:-.015em;line-height:1.14;color:#1A1614;hyphens:manual}
.pc .pc-cells.many .pc-cell small{display:block;flex:none;padding:0;margin:0;font-weight:500;color:#3B322A;line-height:1.35}
.pc .pc-cells.many .pc-cell small strong{display:block;font-weight:700;color:#1A1614}
.pc .pc-cells.many .pc-cell .k em{display:none}
.pc .pc-cells.many .pc-cell .k em.now{display:inline-block!important;width:auto;height:auto;border-radius:6px;background:#1A1614;color:#F6C96A;font:800 13px Archivo,sans-serif;padding:4px 8px;letter-spacing:0}
.pc .pc-cells.many .pc-cell.dn .k em{display:inline-block!important;font:700 12.5px Archivo,sans-serif;background:none;padding:0;color:#1A1614}
.pc .pc-cells.many .pc-cell.on{background:var(--c)}
.pc .pc-cells.many .pc-cell:is(.nowc,.on)::after{content:""!important;display:block!important;position:absolute!important;inset:0!important;left:0!important;margin:0!important;border:0!important;width:auto;height:auto;pointer-events:none;z-index:3}
.pc .pc-cells.many .pc-cell.on::after{box-shadow:inset 0 0 0 4px #1A1614}
.pc .pc-cells.many .pc-cell.nowc::after{box-shadow:inset 0 0 0 5px #F6C96A,inset 0 0 0 7px #1A1614}
.pc .pc-cells.many .pc-cell.nowc.on::after{box-shadow:inset 0 0 0 3px #1A1614,inset 0 0 0 8px #F6C96A,inset 0 0 0 10px #1A1614}
.pc .pc-cells.many .pc-cell.on small,.pc .pc-cells.many .pc-cell.on small strong{color:#1A1614}
.pkkey{display:flex;flex-wrap:wrap;gap:6px 20px;margin:0 2px 12px;font:700 15.5px Archivo,sans-serif;color:#1A1614}.pkkey span{display:inline-flex;align-items:center;gap:8px}.pkkey i{width:22px;height:22px;border-radius:6px;border:2px solid #1A1614}`;
const ONE=`
.pc .pc-cells.many .pc-cell .k{align-self:stretch;margin:0 0 9px!important;padding:6px 13px!important;font-size:23px!important;flex:none!important;height:46px;align-items:center;flex-wrap:nowrap!important;flex-direction:row;justify-content:space-between;background:var(--c);text-align:left}
.pc .pc-cells.many .pc-cell.dn .k{background:color-mix(in srgb,var(--c) 55%,#fff)}
.pc .pc-cells.many .pc-cell.dn{background:color-mix(in srgb,var(--c) 12%,#fff)}
.pc .pc-cells.many .pc-cell.nowc .k{padding:6px 14px!important}
.pc .pc-cells.many .pc-cell b{padding:0 13px;font-size:18px!important}
.pc .pc-cells.many .pc-cell small{margin-top:auto;padding:9px 13px 13px;font-size:14px}.pc .pc-cells.many .pc-cell small strong{font-size:15px}
.pc .pc-cells.many .pc-cell.on .k{border-bottom-color:#1A1614!important}`;
const TWO=`
.pc .pc-cells.many{grid-template-columns:repeat(6,minmax(0,1fr))}
.pc .pc-cells.many .pc-cell{display:grid;grid-template-columns:66px minmax(0,1fr);grid-template-rows:auto 1fr;min-height:118px!important}
.pc.pc-mid .pc-cells.many,.pc-mid .pc-cells.many{grid-template-columns:repeat(3,minmax(0,1fr))!important}
.pc .pc-cells.many .pc-cell .k{grid-row:1/3;align-self:stretch;margin:0!important;padding:10px 2px!important;font-size:26px!important;letter-spacing:-.04em;border-bottom:0!important;border-right:2px solid #1A1614;background:var(--c);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px}
.pc .pc-cells.many .pc-cell.dn .k{background:color-mix(in srgb,var(--c) 55%,#fff)}
.pc .pc-cells.many .pc-cell.dn{background:color-mix(in srgb,var(--c) 12%,#fff)}
.pc .pc-cells.many .pc-cell .k em.now{white-space:normal;text-align:center;line-height:1.05;padding:4px 6px;margin-left:4px}
.pc .pc-cells.many .pc-cell b{padding:12px 10px 0 12px;font-size:20px!important}
.pc .pc-cells.many .pc-cell small{align-self:end;padding:6px 10px 11px 12px;font-size:14.5px}.pc .pc-cells.many .pc-cell small strong{font-size:16px}`;
(async()=>{const b=await chromium.launch();
await Promise.all([1500,1100].flatMap(w=>[['open-D12',11],['this-week',8]].map(async([st,ix])=>{if(w==1100&&ix==8)return;
 for(const v of ['before','1','2']){const p=await b.newPage({viewport:{width:w,height:1200},deviceScaleFactor:w==1500?2:1});
 await p.goto('http://localhost:8123/index.html?layout=aplus&bar=simple');await p.waitForSelector('#maTop [data-grade="PK"]');await p.waitForTimeout(1500);
 await p.click('#maTop [data-grade="PK"]');await p.waitForSelector('.do .pc-cell');await p.waitForTimeout(800);
 await p.locator('.gp-pace button',{hasText:'Essential'}).click();await p.waitForTimeout(500);
 await p.evaluate(i=>document.querySelectorAll('.do .pc-cell')[i].click(),ix);await p.waitForTimeout(500);
 if(v!='before'){await p.addStyleTag({content:BASE+(v=='1'?ONE:TWO)});
 await p.evaluate(([M,K,ix])=>{const cs=[...document.querySelectorAll('.do .pc-cell')];
  document.querySelectorAll('[style*="--c"]').forEach(e=>{if(!e.closest('.do'))e.style.setProperty('--c',K[M[ix]][0])});
  // the poster keeps the color of the domain that is on now
  cs.forEach((e,i)=>{e.style.setProperty('--c',K[M[i]][0]);const em=e.querySelector('.k em');if(em.classList.contains('done'))e.classList.add('dn');if(em.classList.contains('now'))e.classList.add('nowc')});
  const d=document.createElement('div');d.className='pkkey';d.innerHTML=Object.values(K).map(([c,t])=>`<span><i style="background:${c}"></i>${t}</span>`).join('');
  document.querySelector('.pc-one').before(d)},[MAP,KIND,ix]);}
 await p.addStyleTag({content:'.pc-now~*{} [class*=feedback],.aw-help,#awHelp{ }'});
 await p.waitForTimeout(300);
 const r=await p.evaluate(()=>{const a=document.querySelector('.pc-poster').getBoundingClientRect(),z=document.querySelector('.pc-uh').getBoundingClientRect();const bad=[...document.querySelectorAll('.do .pc-cell')].filter(e=>e.scrollWidth>e.clientWidth+1||e.scrollHeight>e.clientHeight+1||[...e.children].some(c=>c.scrollWidth>c.clientWidth+1)).map(e=>e.innerText.split('\n')[0]);return {y0:a.top+scrollY,y1:z.bottom+scrollY,h:document.querySelector('.do').offsetHeight,bad}});
 console.log(w,st,v,JSON.stringify(r));
 // hide floating buttons that sit over the chart
 await p.evaluate(()=>document.querySelectorAll('body *').forEach(e=>{const s=getComputedStyle(e);if(s.position==='fixed'&&e.id!=='maTop')e.style.visibility='hidden'}));
 await p.screenshot({path:`${OUT}/${st}-${w}-${v}.png`,fullPage:true,clip:{x:0,y:0,width:w,height:Math.ceil(r.y1+14)}});await p.close();}
})));await b.close()})()
