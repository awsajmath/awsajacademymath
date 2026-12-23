'use strict';
/* Every button of the pen bar on every kind of page: the pens, eraser, undo, redo, clear, zoom, focus, board and its papers
   and full screen, alone and together, judged by the pixels on screen. MW4K sheets come from Drive, so a local sheet stands in.
   Run: node pen_bar_pages_test.js [port] (a static server of the repo root on 127.0.0.1:port; default 8982) */
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), wait = ms => new Promise(r => setTimeout(r, ms));
const fs = require('fs'), path = require('path'), { PNG } = require(require.resolve('playwright-core/lib/utilsBundle', { paths: [path.dirname(require.resolve(PW))] }));
const pdf = fs.readFileSync(path.join(__dirname, '../../../../g2-add-fractions/sheet.pdf'));
const P=+process.argv[2]||8982,ML='g2-add-two-numbers-across-a-10/index.html?layout=aplus&bar=simple',L='g2-add-fractions/index.html?layout=aplus&bar=simple',idx=(p,re)=>p.evaluate(re=>{const s=[...document.querySelectorAll('#stage section')],i=s.findIndex(x=>new RegExp(re).test((x.querySelector('.bar')||{}).textContent||''));AwsajPlayer.show(i);return i},re);
const S={slides:[L,p=>p.evaluate(()=>AwsajPlayer.show(1))],pdf:[L,p=>p.click('[data-lv=pdf]')],both:[L,async p=>{await p.evaluate(()=>AwsajPlayer.show(1));await p.click('[data-lv=both]');await wait(2500)}],
extra:[L,p=>idx(p,'^Extra Practice')],mastery:[ML,p=>idx(p,'^Mastery Practice')],
masterypdf:[ML,async p=>{await idx(p,'^Mastery Practice');await p.click('[data-lv=pdf]')}],
homework:[L,async p=>{await p.locator('text=Homework').first().click();await wait(3500);await p.waitForFunction(()=>window.AwsajMagic&&window.AwsajAplus&&AwsajAplus.openTool);await p.evaluate(()=>AwsajPlayer.show(2))}],hwpdf:[L,async p=>{await S.homework[1](p);await p.click('[data-lv=pdf]')}],
mw4k:['sheet/?id=1j9QUP2M-pDlCAD0o13ApNgjsl1f2nFu1&t=Addition+02+Adding+Numbers+Sums+up+to+5&g=K&layout=aplus&bar=simple',async()=>{}],
paper:['paper/?pdf='+('lessons/tests/g3-area/standard-pre.pdf')+'&layout=aplus&bar=simple',p=>p.evaluate(()=>AwsajPlayer.show(1))],paperpdf:['paper/?pdf='+('lessons/tests/g3-area/standard-pre.pdf')+'&layout=aplus&bar=simple',p=>p.click('[data-lv=pdf]')]};
let fails=0;
const run=async(b,k)=>{const c=await b.newContext({viewport:{width:1600,height:920},serviceWorkers:'block'});const p=await c.newPage();p.setDefaultTimeout(8000);const errs=[];p.on('pageerror',e=>errs.push(String(e.stack).slice(0,250)));let ok=0;const bad=[];const T=(v,n)=>{v?ok++:bad.push(n)};
await c.route(/googleapis\.com/,r=>r.fulfill({status:200,contentType:'application/pdf',headers:{'access-control-allow-origin':'*'},body:pdf}));let step='open';
try{await p.goto(`http://127.0.0.1:${P}/lessons/${S[k][0]}`);await p.waitForFunction(()=>window.AwsajMagic&&window.AwsajAplus&&AwsajAplus.openTool&&AwsajPlayer.tool,null,{timeout:25000});await wait(2500);await S[k][1](p);await wait(2500);
await p.addStyleTag({content:'#toast,.awtip,#awtip{display:none!important}*{animation:none!important;caret-color:transparent!important}'});
const cx=k=='both'?330:560,cy=k=='masterypdf'?450:400;let clip={x:cx-150,y:cy-90,width:300,height:180};const sh=async()=>{await p.mouse.move(1000,8);await wait(230);return PNG.sync.read(await p.screenshot({clip}))};
const df=(A,B)=>{let n=0;for(let i=0;i<A.data.length;i+=4)if(Math.abs(A.data[i]-B.data[i])+Math.abs(A.data[i+1]-B.data[i+1])+Math.abs(A.data[i+2]-B.data[i+2])>40)n++;return n};
const mode=()=>p.evaluate(()=>AwsajMagic.mode()||AwsajPlayer.tool()),rk=async r=>{await p.click(`#apPen [data-rk=${r}]`);await wait(150)},pa=async r=>{await p.click(`#apPen > [data-pa=${r}]`);await wait(r=='focus'||r[0]=='z'?900:250)};
const line=async(x1,y1,x2,y2)=>{await p.mouse.move(x1,y1);await p.mouse.down();await p.mouse.move(x2,y2,{steps:12});await p.mouse.up();await wait(80)};
const loop=async()=>{await p.mouse.move(cx+60,cy);await p.mouse.down();for(let i=1;i<=30;i++)await p.mouse.move(cx+60*Math.cos(i/30*6.4),cy+60*Math.sin(i/30*6.4));await p.mouse.up();await wait(80)};
const writes=async w=>{const A=await sh();step=w+' pen';if(await mode()!='pen')await rk('pen');T(await mode()=='pen',w+' pen on');await loop();let B=await sh();T(df(A,B)>300,w+' pen writes '+df(A,B));await rk('pen');T(await mode()=='point',w+' pen off');
 step=w+' magic';await rk('color');T(await mode()=='color',w+' magic on');await p.mouse.click(cx+8,cy+8);const C=await sh();T(df(B,C)>1500,w+' magic fills '+df(B,C));await rk('color');T(await mode()=='point',w+' magic off');
 step=w+' hl';await rk('hl');await p.click('.ap-opt');await p.click('#apPen .ap-fly [data-hlc]:nth-child(4)');T(await mode()=='hl',w+' hl on');await line(cx-120,cy-70,cx+120,cy-70);const D=await sh();T(df(C,D)>1500,w+' hl writes '+df(C,D));await rk('hl');T(await mode()=='point',w+' hl off');
 step=w+' undo';await pa('undo');const E=await sh();T(df(C,E)<20,w+' undo '+df(C,E));await pa('redo');const F=await sh();T(df(D,F)<20,w+' redo '+df(D,F));
 step=w+' eraser';await rk('hl');await p.click('.ap-opt');await p.click('#apPen .ap-fly [data-pa=eraser]');T(await mode()=='eraser',w+' eraser on');await line(cx-118,cy-85,cx-118,cy-60);const G=await sh();T(df(C,G)<20,w+' eraser '+df(C,G));await p.click('#apPen [data-rk=point]');T(await mode()=='point',w+' pointer');
 return A};
const A=await writes('page');step='clear';await p.click('#sbar [data-sb=clear]');await wait(300);let X=await sh();T(df(A,X)<20,'clear '+df(A,X));await pa('undo');X=await sh();T(df(A,X)>1500,'undo clear '+df(A,X));await p.click('#sbar [data-sb=clear]');await wait(200);
step='zoom';await pa('zin');await pa('zin');X=await sh();T(df(A,X)>60,'zoom in '+df(A,X));await writes('zoomed');await p.click('#sbar [data-sb=clear]');await pa('zout');await pa('zout');X=await sh();T(df(A,X)<400,'zoom out back '+df(A,X));
step='focus';const dis=await p.evaluate(()=>document.querySelector('#apPen > [data-pa=focus]').disabled);if(!dis){await pa('focus');const Y=await sh();const on=await p.evaluate(()=>document.querySelector('#apPen > [data-pa=focus]').classList.contains('on'));T(on&&df(X,Y)>60,'focus '+on+' '+df(X,Y));await writes('focused');await p.click('#sbar [data-sb=clear]');await pa('focus');const Z=await sh();T(df(X,Z)<1500,'focus off '+df(X,Z));}else console.log('  ',k,'focus greyed out');
step='board';await rk('pen');await loop();await rk('pen');const I=await sh();await pa('board');T(await p.evaluate(()=>AwsajBoard.isOpen()),'board opens');let last=await sh();for(const q of ['grid','lines','lined','dots','plain']){const s=p.locator(`#bdBox [data-paper=${q}]`);if(!await s.count())continue;await s.click();const N=await sh();T(df(last,N)>30,'paper '+q+' '+df(last,N));last=N}
await writes('board');const B1=await sh();await p.click('#bdBox [data-bd=add]');let B2=await sh();T(df(B1,B2)>1000,'board new page');await p.click('#bdBox [data-bd=prev]');B2=await sh();T(df(B1,B2)<20,'board page back');await p.click('#bdBox [data-bd=close]');await wait(400);X=await sh();T(df(I,X)<60,'board closes, ink kept '+df(I,X));
step='board from rail';await pa('board');await pa('board');T(await p.evaluate(()=>!AwsajBoard.isOpen()),'board button closes it');
step='fs';const pop=c.waitForEvent('page',{timeout:4000}).catch(()=>null);const u0=p.url();await p.click('#apPen [data-pa=fs]');const np=await pop;const isfs=await p.evaluate(()=>!!document.fullscreenElement);T(np||isfs,'full screen');if(np)await np.close();
}catch(e){bad.push('CRASH at '+step+': '+String(e).slice(0,160).replace(/\n/g,' '))}
console.log(`${bad.length||errs.length?'BAD':'ok '} ${k}: ${ok} ok`,bad.length?'\n     '+bad.join('\n     '):'',errs.length?'\n     ERR '+[...new Set(errs)].join('\n     ERR '):'');fails+=bad.length+errs.length;await c.close()};
(async()=>{const b=await chromium.launch();const q=(process.argv[3]||Object.keys(S).join()).split(',');const w=async()=>{while(q.length)await run(b,q.shift())};await Promise.all([w(),w(),w(),w()]);await b.close();console.log(fails?fails+' failed':'pen_bar_pages_test: all passed');process.exit(fails?1:0)})();
