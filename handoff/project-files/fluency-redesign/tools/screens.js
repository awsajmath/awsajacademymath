const { chromium } = require('playwright'), fs=require('fs');
const strands=[['Counting and number sense',0],['Addition and subtraction',0],['Multiplication and division',0],['Place value, comparing, rounding',0],['Fractions and decimals',0],['Time, money and measures',0]];
const idx=JSON.parse(fs.readFileSync('/home/user/awsajacademymath/lessons/player/fluency/index.json')); 
const GN={PK:'PK4',K:'K',G1:'Grade 1',G2:'Grade 2',G3:'Grade 3',G4:'Grade 4',G5:'Grade 5'};
const cnt=k=>Object.values(idx.grades).reduce((t,g)=>t+g.skills.filter(s=>s[2]===k).length,0);
const CASES={
 pk:{open:'count',grade:'PK',pick:'PK-w-cnt10',pages:[['pk','Practice sheet','6 problems, big boxes']],main:'pk',n:6,lesson:'g5'},
 g2:{open:'addsub',grade:'G2',pick:'G2-c-dd',pages:[['g2p','Practice sheet','12 problems'],['g2s','Stacked','12 problems'],['g2w','Room to work','4 problems, squares'],['g2h','Homework','2 copies on a page']],main:'g2p',n:12,lesson:'g2'}};
(async()=>{
 const b=await chromium.launch();
 for(const [k,C] of Object.entries(CASES).filter(e=>e[0]===process.argv[4])){
 const c=await b.newContext({viewport:{width:1500,height:900},deviceScaleFactor:2}), p=await c.newPage(); p.on('pageerror',e=>console.log('ERR',e.message));
 await p.route('**/__p/*',x=>x.fulfill({contentType:'image/png',body:fs.readFileSync('/tmp/nf/proto/'+x.request().url().split('/').pop())}));
 const les=k==='pk'?process.argv[2]:process.argv[3];
 await p.goto('http://localhost:8123/lessons/'+les+'/index.html?layout=aplus&bar=simple'); await p.waitForFunction(()=>window.AwsajNF&&document.getElementById('apNF'),null,{timeout:30000}); await p.waitForTimeout(1200);
 // BEFORE: the real screens with the same skill
 await p.evaluate(()=>window.AwsajNF.open('pick')); await p.waitForTimeout(600); await p.locator('#nfRoot [data-ptab=strand]').click(); await p.waitForTimeout(800);
 await p.locator(`#nfRoot [data-act=tog][data-id="${C.pick}"]`).click(); await p.waitForTimeout(2500); await p.screenshot({path:`/tmp/nf/proto/scr-${k}-before1.png`});
 await p.evaluate(()=>window.AwsajNF.open('print')); await p.waitForTimeout(1800); await p.screenshot({path:`/tmp/nf/proto/scr-${k}-before2.png`});
 const data={IM:Object.fromEntries(['pk','g2p','g2s','g2w','g2h'].map(q=>[q,'data:image/jpeg;base64,'+fs.readFileSync('/tmp/nf/proto/m-'+q+'.jpg','base64')])),C,strands:idx.strands.map(s=>[s[0],s[1],cnt(s[0])]),rows:Object.entries(idx.grades).flatMap(([g,v])=>v.skills.filter(s=>s[2]===C.open).map(s=>[g,GN[g],s[0],s[1]])),GN};
 for(const D of ['A','B1','B2','B3']){
  await p.evaluate(({data,D})=>{
   const {C,strands,rows,GN,IM}=data, root=document.getElementById('nfRoot').shadowRoot, nf=root.querySelector('.nf');
   const ic=(sel)=>{const s=root.querySelector(sel+' svg'); return s?s.outerHTML:''}; window.__ic=window.__ic||{print:ic('[data-tab=print]'),zap:ic('[data-tab=run]'),list:ic('[data-tab=pick]'),x:ic('[data-act=close]'),star:ic('[data-tab=mix]'),play:ic('[data-tab=door]'),chat:ic('[data-act=fb]'),redo:ic('[data-act=pnew]')}; const I=window.__ic;
   const svg=d=>`<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="${d}"/></svg>`, dn=svg('M6 9l6 6 6-6'), rt=svg('M9 6l6 6-6 6'), ck=svg('M5 12.5l4.5 4.5L19 7.5'), mag=svg('M11 4a7 7 0 1 0 0 14a7 7 0 0 0 0-14M16.5 16.5L21 21');
   const T=(on,i,b,s)=>`<button class="t${on?' on':''}"><b>${i}${b}</b><small>${s}</small></button>`;
   const nav=`<div class="fnav"><div class="strip"><div class="tagv">${I.zap}</div>${T(0,I.play,'Today','Start here')}${T(0,I.star,'This lesson’s mix','Recommended')}${T(1,I.list,'Practice a skill','Print it or run it')}${T(0,I.print,'Other papers','Recording paper, My sheets')}</div><span class="sp"></span><button class="b">${I.chat} Feedback</button><button class="b">${I.x} Close</button></div>`;
   const row=r=>{const on=r[2]===C.pick; return `<div class="mr${on?' on':''}"><span class="mc">${on?ck:''}</span><span><b>${r[3]}</b></span></div>`};
   // the rows of the open group: the picked one with its neighbors
   const gr=rows.filter(r=>r[0]===C.grade), at=gr.findIndex(r=>r[2]===C.pick), vis=(n)=>{const a=Math.max(0,Math.min(at-2,gr.length-n)); return gr.slice(a,a+n)};
   const acc=(n,wide)=>strands.map(s=>s[0]===C.open?`<div class="ac op"><div class="ah">${dn}<b>${s[1]}</b><small>${s[2]} skills</small></div><div class="gs">${[...new Set(rows.map(r=>r[1]))].map(g=>`<i class="${g===GN[C.grade]?'on':''}">${g}</i>`).join('')}</div><div class="${wide?'two':''}">${vis(n).map(row).join('')}</div></div>`:`<div class="ac"><div class="ah">${rt}<b>${s[1]}</b><small>${s[2]} skills</small></div></div>`).join('');
   const seg=`<div class="seg" style="margin:8px 0"><button>Ladders</button><button class="on">Strands</button><button>Grades</button></div>`, find=`<div class="fd">${mag}<span>Find a skill</span></div>`;
   const nm=rows.find(r=>r[2]===C.pick), img=(k)=>`<img src="${IM[k]}">`;
   const th=(big)=>C.pages.map((q,i)=>`<div class="th${i?'':' on'}">${img(q[0])}<div><b>${q[1]}</b><small>${q[2]}</small></div></div>`).join('');
   const pages=`<div class="ln2"><b>Pages</b><div class="step"><button>−</button><b>1</b><button>+</button></div><small>New problems on each page</small></div><div class="ln2"><b>Answer key</b><span class="tog2"></span><small>On</small></div>`;
   const drill=`<div class="card dr"><div class="h3">${I.zap} Run it on the board</div><div class="ds">${C.grade==='PK'?'Say it, around the class':'One at a time'} · 10 problems</div><div class="ds">You choose the seconds when you start.</div><button class="gob">${I.play} Start the drill</button><button class="lk">Change the drill</button></div>`;
   const printc=`<div class="card pr"><div class="h3">${I.print} Print it</div>${pages}<button class="gop">${I.print} Print</button><button class="lk">More choices: timer, days, code</button></div>`;
   const num=(n,t,s)=>`<div class="nh"><span class="n">${n}</span><b>${t}</b>${s?`<small>${s}</small>`:''}</div>`;
   const css=`<style id="mk">.mk{flex:1;min-height:0;display:flex;gap:12px;padding:12px;font-family:Lexend}.mk .col{background:#fff;border:2px solid #DDD8CC;border-radius:14px;padding:14px;min-height:0;overflow:hidden;display:flex;flex-direction:column}
.nh{display:flex;align-items:center;gap:10px;margin-bottom:8px;flex:none}.nh .n{width:36px;height:36px;font-size:18px;flex:none}.nh b{font:700 21px Lexend}.nh small{font:400 15px Lexend;color:#4a5563}
.fd{display:flex;align-items:center;gap:10px;border:2px solid #c9d6ea;border-radius:12px;padding:10px 12px;font:400 17px Lexend;color:#55606C;flex:none}.fd .ic{width:22px;height:22px}
.mix{display:flex;align-items:center;gap:10px;border:2px solid #E8D2A8;background:#FFF4DC;border-radius:12px;padding:9px 12px;font:700 16px Lexend;margin-top:8px;flex:none}.mix small{display:block;font:400 13.5px Lexend}.mix .ic{width:22px;height:22px}
.ac{border:2px solid #d5deec;border-radius:12px;margin-top:8px;background:#F3F6FB;flex:none;overflow:hidden}.ac.op{border-color:#7C9CC4;background:#D6E1EF}.ah{display:flex;align-items:center;gap:8px;padding:10px 12px}.ah b{font:700 16.5px Lexend}.ah small{margin-left:auto;font:400 14px Lexend;color:#4a5563;white-space:nowrap}.ah .ic{width:20px;height:20px;flex:none}
.gs{display:flex;gap:4px;padding:0 10px 8px;flex-wrap:wrap}.gs i{font:400 13.5px Lexend;font-style:normal;background:#fff;border:1.5px solid #c9d6ea;border-radius:9px;padding:6px 7px;white-space:nowrap}.gs i.on{background:#1F4E8C;border-color:#1F4E8C;color:#fff;font-weight:700}
.mr{display:flex;align-items:center;gap:10px;background:#fff;border:2px solid #d5deec;border-radius:10px;margin:0 10px 6px;padding:7px 10px;min-height:44px}.mr b{font:700 15.5px/1.2 Lexend}.mr.on{border-color:#1F4E8C;background:#E6EEF8}.mc{width:24px;height:24px;border:2px solid #5F6B7A;border-radius:6px;flex:none;background:#fff}.mr.on .mc{background:#1F4E8C;border-color:#1F4E8C;color:#fff}.mc .ic{width:20px;height:20px;display:block}
.two{display:grid;grid-template-columns:1fr 1fr}
.pv{flex:1;min-height:0;display:flex;gap:16px;background:#ECE9E1;border-radius:12px;padding:14px;justify-content:center}.pv>img{height:100%;border:1px solid #9aa;box-shadow:0 3px 14px rgba(0,0,0,.18);background:#fff}
.ths{display:flex;flex-direction:column;gap:8px;width:172px}.th{display:flex;flex-direction:column;align-items:center;gap:4px;background:#fff;border:2px solid #c9d6ea;border-radius:12px;padding:7px;text-align:center}.th img{height:76px;border:1px solid #9aa}.th.on{border:4px solid #1F4E8C;padding:5px;background:#E6EEF8}.th b{display:block;font:700 15.5px Lexend}.th small{font:400 13px Lexend;color:#38424D}
.nt{margin-top:auto;font:400 13.5px/1.35 Lexend;color:#38424D}
.mk .card{border-radius:14px;padding:14px;display:flex;flex-direction:column;gap:10px}.pr{background:#fff;border:2px solid #1F4E8C!important}.dr{background:#FFF9EA;border:2px solid #C99A2E!important}.h3{font:700 21px Lexend;display:flex;gap:9px;align-items:center}.h3 .ic{width:26px;height:26px}
.ln2{display:flex;align-items:center;gap:12px;flex-wrap:wrap}.ln2>b{font:700 17px Lexend;min-width:104px}.ln2 small{font:400 14px Lexend;color:#4a5563}.tog2{width:56px;height:32px;border-radius:16px;background:#1F4E8C;position:relative}.tog2:after{content:'';position:absolute;right:4px;top:4px;width:24px;height:24px;border-radius:50%;background:#fff}
.gop,.gob{border:0;border-radius:12px;background:#1F4E8C;color:#fff;font:700 24px Lexend;min-height:68px;display:flex;gap:12px;align-items:center;justify-content:center}.gop .ic,.gob .ic{width:28px;height:28px}.gob{background:#F6C96A;color:#1A1614;border:2px solid #1A1614}.lk{background:none;border:0;font:700 15.5px Lexend;color:#1F4E8C;text-decoration:underline;text-underline-offset:4px;min-height:34px;text-align:left;padding:0}.ds{font:400 16px/1.35 Lexend;color:#1C2733}
.stp{flex:none;display:flex;gap:10px;padding:12px 16px 0}.stp div{flex:1;display:flex;gap:10px;align-items:center;background:#fff;border:2px solid #d5deec;border-radius:12px;padding:10px 14px;font:700 19px Lexend;color:#55606C}.stp div.on{background:#1F4E8C;border-color:#1F4E8C;color:#fff}.stp div.dn{color:#1C2733;background:#E6EEF8;border-color:#7C9CC4}.stp small{font:400 15px Lexend;margin-left:auto}.stp .n{width:34px;height:34px;font-size:17px;background:#fff;color:#1F4E8C;border:2px solid #1F4E8C}
.bigt{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;border-radius:18px;text-align:center}.bigt .ic{width:92px;height:92px}.bigt b{font:700 40px Lexend}.bigt span{font:400 20px Lexend}
.ftr{flex:none;display:flex;justify-content:space-between;padding:0 16px 14px}.ftr .b{min-height:58px;font-size:20px;padding:0 26px}.pg4{display:flex;gap:20px;flex:1;min-height:0;justify-content:center}.pg4 .th{flex:0 1 270px;justify-content:center}.pg4 .th img{height:auto;width:88%}.pg4 .th b{font-size:20px}.pg4 .th small{font-size:16px}</style>`;
   const note=C.pages.length>1?'Only pages that work for this skill are here.':'This is the page that works for this skill.';
   let h;
   if(D==='A') h=`<div class="mk"><div class="col" style="width:432px">${num(1,'Choose a skill','up to 6')}${find}${seg}${acc(C.pages.length>1?4:5)}</div>
     <div class="col" style="flex:1">${num(2,'See the page',nm[1]+' · '+nm[3])}<div class="pv">${img(C.main)}<div class="ths">${th()}<div class="nt">${note} <u>Why not the others?</u></div></div></div></div>
     <div style="width:330px;display:flex;flex-direction:column;gap:12px"><div class="nh" style="margin:14px 0 0 4px"><span class="n">3</span><b>Print or run</b></div>${printc}${drill}</div></div>`;
   else { const st=+D[1], S=(n,t,s)=>`<div class="${n===st?'on':n<st?'dn':''}"><span class="n">${n}</span>${t}${s?`<small>${s}</small>`:''}</div>`;
     h=`<div class="stp">${S(1,'Which skill?',st>1?nm[1]:'')}${S(2,'Print or drill?',st>2?'Print':'')}${S(3,'Which page?')}</div>`;
     h+= st===1?`<div class="mk"><div class="col" style="flex:1">${find}${seg}${acc(8,1)}</div></div>`: st===2?`<div class="mk" style="gap:24px;padding:28px 60px"><div class="bigt pr">${I.print}<b>Print a page</b><span>Practice sheets with an answer key</span></div><div class="bigt dr">${I.zap}<b>Run a drill</b><span>The class answers from the board</span></div></div>`:`<div class="mk"><div class="col" style="flex:1"><div class="pg4">${th()}</div></div><div style="width:330px;display:flex;flex-direction:column">${printc}</div></div>`;
     h+=`<div class="ftr"><button class="b">Back</button>${st<3?'<button class="b pri">Next</button>':''}</div>`; }
   nf.innerHTML=css+nav+h; nf.style.display='flex'; nf.style.flexDirection='column';
  },{data,D});
  await p.waitForTimeout(500); await p.screenshot({path:`/tmp/nf/proto/scr-${k}-${D}.png`});
 }
 await c.close(); }
 await b.close();
})();
