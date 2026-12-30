#!/usr/bin/env node
/* Prints each lesson's papers to one PDF with the site's own Print screen (lessons/player/printscreen.js), for the Drive copy:
   the slides, the lesson, Extra Practice, Advanced Practice and Homework with their keys, or the Group packets.
   drive_split.py cuts the PDFs into papers, and drive_export.py --papers files them. Writes nothing in the repo.

   WANT=slides,sheet,extra,ms,hw N=8 node lessons/_kit/drive_papers.js /tmp/main slugs.txt
   WANT=g2stu,g2adult,g3stu,g3adult N=7 node lessons/_kit/drive_papers.js /tmp/groups slugs.txt
   python3 lessons/_kit/drive_split.py /tmp/main /tmp/groups /tmp/papers

   slugs: a file with one lesson folder name on each line, or the names themselves. N: lessons at the same time.
   A lesson already in the folder is skipped, so a stopped run can go on. Lessons that failed are in fail.txt. */
const { chromium } = require('playwright'); const http=require('http'),fs=require('fs'),path=require('path');
const ROOT=path.resolve(__dirname,'..','..'), OUT=process.argv[2], slugs=fs.existsSync(process.argv[3])?fs.readFileSync(process.argv[3],'utf8').trim().split('\n'):process.argv.slice(3), N=+(process.env.N||1);
const MT={'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.css':'text/css; charset=utf-8','.json':'application/json','.svg':'image/svg+xml','.png':'image/png','.jpg':'image/jpeg','.webp':'image/webp','.woff':'font/woff','.pdf':'application/pdf','.z':'application/octet-stream'};
const srv=http.createServer((q,s)=>{let f=path.join(ROOT,decodeURIComponent(q.url.split('?')[0]));if(f.endsWith('/'))f+='index.html';fs.readFile(f,(e,b)=>{if(e){s.writeHead(404);return s.end()}if(f.endsWith('player/printscreen.js')){/* no small pictures of the pages: half the work */const t=b.toString();const u=t.replace('thumbs(); view(); f.style','f.style');if(u===t)throw new Error('printscreen.js changed');b=u}s.writeHead(200,{'content-type':MT[path.extname(f)]||'application/octet-stream','cache-control':'max-age=3600'});s.end(b)})});
srv.listen(0,async()=>{const P=srv.address().port,b=await chromium.launch(),want=(process.env.WANT||'slides,extra,ms,hw').split(',');
 const q=slugs.slice(); fs.mkdirSync(OUT,{recursive:true});
 await Promise.all([...Array(N)].map(async()=>{const c=await b.newContext({viewport:{width:1500,height:950},serviceWorkers:'block'});
  await c.route(u=>u.hostname!=='127.0.0.1',r=>r.abort());
  await c.addInitScript(()=>{try{localStorage.setItem('awsajPrintSet',JSON.stringify({press:'ask',hl:false,key:'each',keep:true}))}catch(e){}});
  while(q.length){const s=q.shift();if(fs.existsSync(`${OUT}/${s}.json`))continue;const t0=Date.now(),p=await c.newPage(),p2=await c.newPage();
   try{await p.goto(`http://127.0.0.1:${P}/lessons/${s}/index.html#print`,{waitUntil:'load',timeout:60000});
    await p.waitForSelector('.pz [data-pick]',{timeout:40000});
    // choose what is asked for and nothing else
    const has=await p.evaluate(async want=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));const box=document.querySelector('.pz').parentElement;
      for(let i=0;i<40&&!(window.AwsajHomework&&window.AwsajHomework.print);i++)await sl(100);
      const more=box.querySelector('.pz-more');if(more&&more.getAttribute('aria-expanded')!=='true'&&want.some(k=>/^g\d/.test(k))){more.click();await sl(200)}
      const g=k=>box.querySelector(`[data-pick="${k}"]`),got=[];
      for(const k of ['sheet','slides','extra','ms','hw','g2stu','g2adult','g3stu','g3adult']){let e=g(k);if(!e||e.disabled)continue;let on=e.getAttribute('aria-checked');const w=want.includes(k);
        if(on==='mixed'){e.click();e=g(k);on='true'}
        if((on==='true')!==w)e.click();if(w)got.push(k)}
      return got},want);
    await p.waitForTimeout(700);
    await p.waitForFunction(()=>{const x=document.querySelector('.pz-print'),v=document.querySelector('.pz-v');return x&&!x.disabled&&v&&!v.classList.contains('busy')&&document.querySelector('.pz-doc')},null,{timeout:120000});
    const t1=Date.now();const D=await p.evaluate(()=>{const d=document.querySelector('.pz-doc').contentDocument,c=d.documentElement.cloneNode(true),v=c.querySelector('#pzView');if(v)v.remove();
      return{html:'<!doctype html>'+c.outerHTML,pages:[...d.querySelectorAll('.pzp')].map(x=>[x.dataset.label,x.dataset.key||'',(x.firstElementChild||{}).className||'']),note:(document.querySelector('.pz-3 .pz-note')||{}).textContent||''}});
    await p2.goto(`http://127.0.0.1:${P}/lessons/${s}/sheet.pdf.none`).catch(()=>{});
    await p2.setContent(D.html,{waitUntil:'load',timeout:60000});await p2.evaluate(async()=>{await Promise.all([...document.fonts].map(f=>f.load().catch(()=>{})));await document.fonts.ready;await Promise.all([...document.images].map(x=>x.decode().catch(()=>{})))});
    const t2=Date.now();await p2.pdf({path:`${OUT}/${s}.pdf`,preferCSSPageSize:true,printBackground:true});
    fs.writeFileSync(`${OUT}/${s}.json`,JSON.stringify({has,pages:D.pages,note:D.note,ms:Date.now()-t0}));console.log(s,has.join(),D.pages.length,D.note,Date.now()-t0,t1-t0,t2-t0);
   }catch(e){console.log('FAIL',s,String(e).slice(0,200));fs.appendFileSync(OUT+'/fail.txt',s+'\n')}
   await p.close();await p2.close();}
 }));await b.close();srv.close()});
