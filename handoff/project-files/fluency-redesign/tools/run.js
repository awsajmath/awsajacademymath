const { chromium } = require('playwright'), fs=require('fs');
(async()=>{
 const b=await chromium.launch(), c=await b.newContext({viewport:{width:1500,height:900},deviceScaleFactor:2}), p=await c.newPage();
 p.on('pageerror',e=>console.log('ERR',e.message));
 await p.goto('http://localhost:8123/number-fluency.html'); await p.waitForFunction(()=>window.AwsajNF);
 for(const f of ['nfprint','nfpages-a','nfpages-b','nfpages-c']) await p.addScriptTag({url:'/lessons/player/'+f+'.js'});
 await p.addScriptTag({url:'/lessons/paper/clock.js'}).catch(()=>{});
 await p.addScriptTag({path:'/tmp/nf/proto/sheets.js'});
 const out=await p.evaluate(async()=>{
  const D={}; for(const g of ['PK','K','G1','G2','G3','G4','G5']) D[g]=await (await fetch('/lessons/player/fluency/'+g+'.json')).json();
  const sk=(g,id)=>{const s=D[g].skills.find(x=>x.id===id); return {name:s.name,level:0,grade:g,facts:s.facts}};
  const lv=(g,l)=>{const x=D[g].levels.find(x=>x.l===l); return {name:'Level '+l,level:l,grade:g,facts:x.facts}};
  const fonts=location.origin+'/lessons/player/fonts/', NP=AwsajNFPrint, R={};
  const old=(t,ps,o)=>NP.doc(t,ps,Object.assign({fonts,key:false,keys:'none',count:'fit',mix:true,fresh:true,even:true,code:3166,sets:1},o||{})).html;
  const mk=(g,sec)=>{const base=/<style>([\s\S]*?)<\/style>/.exec(old('across',[sk('G2','G2-c-dd')]))[1]; return `<!doctype html><html><head><meta charset="utf-8"><title>Number Fluency</title><style>${base}${PROTO.css(g)}</style></head><body>${sec}</body></html>`};
  const S={ 
   pk:{g:'PK',before:old('pics',[lv('PK',1),sk('PK','PK-w-cnt10')]),after:PROTO.practice([sk('PK','PK-w-cnt10')],'PK',{title:'Count the dots',tags:['Count the dots (6 to 10)'],instr:'Count. Write the number.'})},
   k:{g:'K',before:old('across',[sk('K','K-c-add5')]),after:PROTO.practice([sk('K','K-c-add5')],'K',{title:'Add within 5',tags:['Add within 5']})},
   g1:{g:'G1',before:old('across',[sk('G1','G1-c-as20')]),after:PROTO.practice([sk('G1','G1-c-as20')],'G1',{title:'Add and subtract within 20',tags:['Add and subtract within 20']})},
   g2s:{g:'G2',before:old('stacked',[sk('G2','G2-c-dd')]),after:PROTO.stacked([sk('G2','G2-c-dd')],'G2',{title:'Add and subtract 2-digit numbers',tags:['Stacked']})},
   g2p:{g:'G2',before:old('across',[sk('G2','G2-c-dd')]),after:PROTO.practice([sk('G2','G2-c-dd')],'G2',{title:'Add and subtract 2-digit numbers',tags:['Practice sheet']})},
   g2w:{g:'G2',before:old('eight',[sk('G2','G2-c-dd')]),after:PROTO.work([sk('G2','G2-c-dd')],'G2',{title:'Add and subtract 2-digit numbers',tags:['Room to work'],n:4})},
   g2h:{g:'G2',before:old('hwhalf',[sk('G2','G2-c-dd')]),after:PROTO.half([sk('G2','G2-c-dd')],'G2',{title:'Add and subtract 2-digit numbers'})},
   g3:{g:'G3',before:old('across',[sk('G3','G3-c-t36')]),after:PROTO.practice([sk('G3','G3-c-t36')],'G3',{title:'3s and 6s: × and ÷',tags:['3s and 6s: × and ÷']})},
   g4:{g:'G4',before:old('across',[sk('G4','G4-c-use')]),after:PROTO.practice([sk('G4','G4-c-use')],'G4',{title:'Use × facts',tags:['Use × facts: 40 × 3, 300 × 7, 40 × 30']})},
   g4w:{g:'G4',before:old('eight',[sk('G4','G4-w-m21')]),after:PROTO.work([sk('G4','G4-w-m21')],'G4',{title:'Room to work',tags:['2-digit × 1-digit'],n:6})},
   g5:{g:'G5',before:old('across',[sk('G5','G5-c-mm')]),after:PROTO.practice([sk('G5','G5-c-mm')],'G5',{title:'Multiply multiples of 10',tags:['Multiply multiples of 10']})}};
  for(const k in S) S[k].after=mk(S[k].g,S[k].after);
  // sweep: how many problems each skill gives, and what does not fit
  const W={}; for(const g in D){ const n=[],bad=[]; for(const s of D[g].skills){ const P=PROTO.plan(s.facts,g); n.push(P.n); const over=s.facts.filter(f=>!(f.d||f.p||f.g)&&PROTO.boxW(f,g)>P.cw-4).length; if(over) bad.push(s.name+' '+over); } n.sort((a,b)=>a-b); W[g]={min:n[0],med:n[n.length>>1],max:n[n.length-1],bad}; }
  return {S,W,D:null};
 });
 fs.writeFileSync('sweep.json',JSON.stringify(out.W)); console.log(JSON.stringify(out.W));
 const q=await c.newPage(); await q.setViewportSize({width:794,height:1123});
 const rep={}; await q.route('**/__p/*',x=>x.fulfill({contentType:'text/html',body:fs.readFileSync('/tmp/nf/proto/'+x.request().url().split('/').pop(),'utf8')}));
 for(const k in out.S) for(const v of ['before','after']){ fs.writeFileSync(`/tmp/nf/proto/${k}-${v}.html`,out.S[k][v]); await q.goto('http://localhost:8123/__p/'+k+'-'+v+'.html'); await q.evaluate(()=>document.fonts.ready); await q.waitForTimeout(150); await q.addStyleTag({content:'.tools{display:none}html,body{background:#fff!important}.sheet{margin:0!important}'});
  const el=q.locator('.sheet').first(); await el.screenshot({path:`/tmp/nf/proto/${k}-${v}.png`});
  rep[k+'-'+v]=await q.evaluate(()=>{const mm=96/25.4,s=document.querySelector('.sheet'),i=[...s.querySelectorAll('.db i')].map(e=>e.getBoundingClientRect()); const cs=[...s.querySelectorAll('.c')]; let over=0; cs.forEach(c=>{const r=c.getBoundingClientRect(); c.querySelectorAll('.db,.h,.pic,.st,.svg').forEach(e=>{const q=e.getBoundingClientRect(); if(q.right>r.right+1||q.bottom>r.bottom+1||q.left<r.left-1||q.top<r.top-1) over++})}); return {n:cs.length,box:i[0]&&[(i[0].width/mm).toFixed(1),(i[0].height/mm).toFixed(1)].join('x'),over}}); }
 console.log(rep);
 // true size PDF: one page for each grade band
 const T=['pk','k','g1','g2s','g3','g4','g4w','g5']; const st=out.S.pk.after.replace(/<body>[\s\S]*/,''); let body=''; const css=[];
 const pages=[]; for(const k of T){ await q.goto('http://localhost:8123/__p/'+k+'-after.html'); await q.evaluate(()=>document.fonts.ready); await q.waitForTimeout(100); await q.pdf({path:`/tmp/nf/proto/${k}.pdf`,preferCSSPageSize:true,printBackground:true}); }
 await b.close();
})();
