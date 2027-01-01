'use strict';
require('./teacher_view.js');
require('./tools_ready.js');
/* The pen bar at the left (Tim, 23 Dec): a second tap turns a pen off, its options open from the tab beside it, and the
   buttons can be put in the teacher's own order, kept in the browser.
   Run: node pen_bar_test.js [port] (a static server of the repo root on 127.0.0.1:port; default 8982) */
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW), wait = ms => new Promise(r => setTimeout(r, ms));
(async()=>{const b=await chromium.launch();const P=+process.argv[2]||8982;const c=await b.newContext({viewport:{width:1600,height:920},serviceWorkers:'block'});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e.stack).slice(0,300)));let ok=0,bad=0;const T=(v,n)=>{v?ok++:bad++;console.log(v?'ok  ':'FAIL',n)};
const go=async u=>{await p.goto(`http://127.0.0.1:${P}/lessons/${u}`);await p.waitForFunction(()=>window.AwsajMagic&&window.AwsajAplus&&AwsajAplus.openTool);await wait(1800)};await go('g2-add-fractions/index.html?layout=aplus&bar=simple');await p.evaluate(()=>AwsajPlayer.show(1));await wait(400);
const st=()=>p.evaluate(()=>({m:AwsajMagic.mode()||AwsajPlayer.tool(),fly:!document.querySelector('#apPen .ap-fly').hidden,opt:document.querySelector('.ap-opt')?.dataset.opt||'',ord:[...document.querySelectorAll('#apPen>[data-ri]')].map(b=>b.dataset.ri).join(),arr:!!document.querySelector('.ap-arr')}));
const ck=async s=>{await p.click(s);await wait(200);return st()};let s;
s=await ck('#apPen [data-rk=color]');T(s.m==='color'&&!s.fly&&s.opt==='magic','Magic on, tab shows');await wait(3000);
s=await ck('.ap-opt');T(s.fly&&s.m==='color','tab opens options, Magic stays on');
s=await ck('#apPen .ap-fly [data-mgc]:nth-child(4)');T(!s.fly&&s.m==='color','color picked');
s=await ck('#apPen [data-rk=color]');T(s.m==='point'&&!s.fly&&!s.opt,'second tap: Magic off '+JSON.stringify(s));
s=await ck('#apPen [data-rk=pen]');T(s.m==='pen'&&s.opt==='pen','Pen on');s=await ck('#apPen [data-rk=pen]');T(s.m==='point','Pen off');
s=await ck('#apPen [data-rk=color]');s=await ck('#apPen [data-rk=pen]');T(s.m==='pen','Magic to Pen');s=await ck('.ap-opt');s=await ck('#apPen .ap-fly [data-pa=eraser]');T(s.m==='eraser','eraser');s=await ck('#apPen [data-rk=pen]');T(s.m==='pen','Pen leaves the eraser');await ck('#apPen [data-rk=pen]');
// pins
await p.click('#sbMoreBtn');await wait(300);T(await p.evaluate(()=>!!document.getElementById('sbArr')),'More has Arrange');
await p.click('#sbArr');await wait(300);s=await st();T(s.arr,'arrange from More');
const box=async i=>{const r=await p.locator(`#apPen>[data-ri="${i}"]`).boundingBox();return[r.x+r.width/2,r.y+r.height/2]};
const drag=async(a,to)=>{const A=await box(a),B=await box(to);await p.mouse.move(...A);await p.mouse.down();await p.mouse.move(A[0],(A[1]+B[1])/2,{steps:8});await p.mouse.move(B[0],B[1]+(B[1]>A[1]?6:-6),{steps:8});await p.mouse.up();await wait(200);return st()};
s=await drag('color','pen');T(s.ord==='point,color,pen,hl,board,zin,zout,focus,undo,redo','Magic dragged up');
s=await drag('point','board');T(s.ord.startsWith('color,pen,hl,board,point')&&s.m==='point','Pointer dragged down');
await p.focus('#apPen>[data-ri=redo]');await p.keyboard.press('ArrowUp');s=await st();T(/redo,undo$/.test(s.ord),'arrow key moves');
await p.click('[data-arr=done]');await wait(200);s=await st();T(!s.arr,'Done');
const O=s.ord;s=await ck('#apPen [data-rk=hl]');T(s.m==='hl'&&s.opt==='hl','Highlight on '+s.m);s=await ck('#apPen [data-rk=hl]');T(s.m==='point','Highlight off '+s.m);
await go('g5-percentage-of-an-amount-multi-step/index.html?layout=aplus&bar=simple');s=await st();T(s.ord===O,'order kept in another lesson');
// hold
const a=await box('color');await p.mouse.move(...a);await p.mouse.down();await wait(900);await p.mouse.up();await wait(200);s=await st();T(s.arr&&s.m==='point','press and hold opens Arrange, Magic stays off');s=await ck('[data-arr=reset]');T(s.ord.startsWith('point,pen,hl,color,board')&&s.arr,'Usual order');await p.keyboard.press('Escape');await wait(100);s=await st();T(!s.arr,'Esc ends it');
s=await ck('#apPen [data-rk=color]');T(s.m==='color','works after');
T(!errs.length,'no page errors '+errs.join(' | '));console.log(`pen_bar_test: ${ok} passed, ${bad} failed`);await b.close();process.exit(bad?1:0)})();
