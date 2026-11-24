// usage: node lessons.js PORT ROOT OUTJSON SHOTDIR [filterSubstr|--from=N --to=M] [--workers=K]
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const [PORT,ROOT,OUT,SHOTS]=process.argv.slice(2,6);
const args=process.argv.slice(6);const opt={};args.forEach(a=>{const m=a.match(/^--(\w+)=(.*)$/);if(m)opt[m[1]]=m[2];else opt.filter=a;});
const W=+(opt.workers||1);
const idx=JSON.parse(fs.readFileSync(path.join(ROOT,'lessons/index.json'))).lessons;
const stat=JSON.parse(fs.readFileSync(opt.static));
let list=idx.filter(e=>!opt.filter||e.path.includes(opt.filter));
if(opt.from)list=list.slice(+opt.from,+(opt.to||list.length));
const results=fs.existsSync(OUT)?JSON.parse(fs.readFileSync(OUT)):{};
fs.mkdirSync(SHOTS,{recursive:true});
const BAD=[[/\$\s?\d|\$/,'dollar sign'],[/¢/,'cent sign'],[/\bcents?\b/i,'"cents"'],[/\bdollars?\b/i,'"dollars"'],[/\bundefined\b/,'"undefined"'],[/\bNaN\b/,'"NaN"'],[/\[object/,'"[object"'],[/\bTODO\b/,'"TODO"'],[/&(?:lt|gt|amp|quot|nbsp|#\d+);/,'literal HTML entity'],[/(?<![\d/:.])\b\d{1,3}\s?\/\s?\d{1,3}\b(?![\d/:])/,'a/b slash fraction']];
function scan(where,txt,out){for(const [re,name] of BAD){const g=new RegExp(re.source,re.flags.includes('g')?re.flags:re.flags+'g');let m,c=0;const ex=[];while((m=g.exec(txt))&&c<50){c++;if(ex.length<3)ex.push(txt.slice(Math.max(0,m.index-30),m.index+30).replace(/\s+/g,' '));}if(c)out.push({where,check:name,count:c,examples:ex});}}
async function lesson(page,e){
  const slug=e.path.replace(/\/$/,'').split('/').pop();const R={id:e.id,grade:e.grade,title:e.title,slug,errors:[],warnings:[],text:[],shots:[],info:{}};
  const st=stat.lessons[slug]||{problems:[]};R.static=st.problems;
  if(st.problems.includes('folder missing')||st.problems.includes('missing index.html')){R.errors.push('lesson page missing');R.jsErrors=[];return R;}
  const errs=[];let phase='load';
  const onPE=x=>errs.push({phase,type:'pageerror',msg:String(x.message).slice(0,300)});
  const onC=m=>{if(m.type()==='error'){const t=m.text();if(/favicon/.test(t))return;errs.push({phase,type:'console',msg:t.slice(0,300)});}};
  const onR=r=>{if(r.status()>=400&&!/favicon/.test(r.url()))errs.push({phase,type:'http'+r.status(),msg:r.url().replace(/^http:\/\/[^/]+/,'')});};
  const onRF=r=>{const u=r.url();if(/favicon|^data:|^blob:/.test(u))return;const f=r.failure()&&r.failure().errorText;if(f&&!/ERR_ABORTED/.test(f))errs.push({phase,type:'reqfail',msg:u+' '+f});};
  page.on('pageerror',onPE);page.on('console',onC);page.on('response',onR);page.on('requestfailed',onRF);
  const shot=async n=>{const p=path.join(SHOTS,slug+'_'+n+'.png');try{await page.screenshot({path:p});R.shots.push(p);}catch(x){}};
  const step=async(name,fn)=>{phase=name;const n0=errs.length;try{await fn();}catch(x){R.errors.push(name+': exception '+String(x.message).split('\n')[0].slice(0,200));}if(errs.length>n0&&R.shots.length<4)await shot(name.replace(/\W+/g,'_'));};
  try{
  await step('load',async()=>{await page.goto(`http://127.0.0.1:${PORT}/${e.path}`,{waitUntil:'load',timeout:30000});await page.waitForSelector('#count',{timeout:10000});await page.waitForTimeout(300);
    const info=await page.evaluate(()=>({n:document.querySelectorAll('#stage > section').length,count:document.getElementById('count').textContent,nav:!!document.getElementById('navbar'),title:document.title}));
    R.info.sections=info.n;R.info.count=info.count;if(!info.nav)R.errors.push('no top bar (nav.js) — no Contents/Print');
    if(e.slides&&info.n!==e.slides)R.warnings.push(`index.json says ${e.slides} slides, page has ${info.n}`);
    // text scan of all slides
    const t=await page.evaluate(()=>[...document.querySelectorAll('#stage > section')].map((s,i)=>'[slide '+(i+1)+'] '+s.innerText).join('\n'));
    scan('slides',t,R.text);
    const bi=await page.evaluate(()=>[...document.querySelectorAll('#stage img')].filter(i=>i.complete&&i.naturalWidth===0).map(i=>i.getAttribute('src')));
    if(bi.length)R.errors.push('broken images: '+bi.slice(0,5).join(', '));
  });
  await step('slides',async()=>{const n=R.info.sections||1;let last='',same=0,clicks=0;
    while(clicks<n*12){await page.click('#next');clicks++;await page.waitForTimeout(25);const c=await page.textContent('#count');if(c===last){if(++same>12)break;}else{same=0;last=c;}
      const m=c.match(/(\d+)\s*\/\s*(\d+)/);if(m&&m[1]===m[2]&&same>8)break;}
    R.info.endCount=last;const m=last.match(/(\d+)\s*\/\s*(\d+)/);if(!m||m[1]!==m[2])R.errors.push('could not step to last slide (count '+last+')');
    // empty slide check
    const empty=await page.evaluate(()=>[...document.querySelectorAll('#stage > section')].map((s,i)=>[i+1,s.innerText.trim().length+s.querySelectorAll('img,svg,canvas').length]).filter(x=>x[1]===0).map(x=>x[0]));
    if(empty.length)R.errors.push('empty slides: '+empty.join(','));
  });
  await step('contents',async()=>{if(!(await page.$('#navToc')))return;
    await page.click('#navToc');await page.waitForTimeout(150);
    const items=await page.$$eval('#navTocBox .nti:not([disabled])',b=>b.length);R.info.tocItems=items;
    const secs=await page.$$eval('#navTocBox .ntsec',b=>b.map(x=>x.innerText.trim().replace(/\s+/g,' ')));R.info.tocParts=secs.length;
    const dis=await page.$$eval('#navTocBox .nti[disabled], #navTocBox .ntsec[disabled]',b=>b.map(x=>x.innerText.trim()));if(dis.length)R.warnings.push('Contents: disabled entries: '+dis.slice(0,8).join(' | '));
    if(!items)R.errors.push('Contents has no problem entries');
    const picks=[...new Set([0,Math.floor(items/2),items-1])].filter(i=>i>=0&&i<items);
    for(const i of picks){if(!(await page.$('#navTocBox.open')))await page.click('#navToc');await page.waitForTimeout(80);
      const b=(await page.$$('#navTocBox .nti:not([disabled])'))[i];const before=await page.textContent('#count');await b.click();await page.waitForTimeout(250);
      const where=await page.textContent('#navWhere').catch(()=>'');R.info['toc'+i]=(await page.textContent('#count'))+' · '+where.trim().slice(0,60);}
    await page.keyboard.press('Escape');
    // switch view to sheet in contents
    await page.click('#navToc');await page.waitForTimeout(100);const sv=await page.$('#navTocBox [data-v="sheet"]');if(sv){await sv.click();await page.waitForTimeout(100);}
    await page.keyboard.press('Escape');
  });
  await step('sheet',async()=>{await page.click('#modeSheet');let n=0,t=0;
    while(t++<60){await page.waitForTimeout(200);const s=await page.evaluate(()=>({p:document.querySelectorAll('#sheet .spage').length,msg:(document.querySelector('#sheet .sheetmsg')||{}).innerText||''}));
      if(s.msg&&!/Loading/.test(s.msg)){R.errors.push('sheet viewer: '+s.msg.slice(0,120));break;}if(s.p&&s.p===n&&t>3)break;n=s.p;}
    R.info.sheetPagesShown=n;const want=(st.pdfpages||{})['sheet.pdf'];
    if(want&&n!==want)R.errors.push(`student sheet shows ${n} pages, sheet.pdf has ${want}`);
    const blank=await page.evaluate(()=>[...document.querySelectorAll('#sheet .spage')].map((pg,i)=>{const c=pg.querySelector('canvas');const x=c.getContext('2d');const d=x.getImageData(0,0,c.width,c.height).data;let nw=0;for(let k=0;k<d.length;k+=4*97)if(d[k]<240||d[k+1]<240||d[k+2]<240)nw++;return nw<20?i+1:0;}).filter(Boolean));
    if(blank.length)R.errors.push('blank sheet pages: '+blank.join(','));
    await page.click('#modeSlides');await page.waitForTimeout(150);
  });
  await step('tools',async()=>{const gb=await page.$('#guideBtn');if(!gb){R.errors.push('no guide button');return;}
    const gopen=async()=>{if(!(await page.isVisible('#guideBody')))await page.click('#guideBtn');await page.waitForTimeout(120);const w=await page.$('#gWhole');if(w&&!/Whole/.test(await w.innerText())){await w.click();await page.waitForTimeout(150);}};
    await gopen();for(let q=0;q<200;q++){const c=await page.textContent('#count');if(/^\s*1\s*\//.test(c))break;await page.click('#prev');await page.waitForTimeout(20);}await page.waitForTimeout(100);
    const seen=new Set();let tot=0,dis=new Set(),bad=[],probs=0,stuck=0,lastSig='',expandChecked=false,noteless=[];
    for(let it=0;it<260;it++){
      const sig=await page.evaluate(()=>{const pk=[...document.querySelectorAll('#stage .picked')].map(x=>{const sec=x.closest('section');return [...sec.querySelectorAll('*')].indexOf(x);}).join(',');return document.getElementById('count').textContent+'|p'+pk+'|'+document.getElementById('guideBody').innerText.length;});
      if(sig===lastSig){if(++stuck>3)break;}else{stuck=0;lastSig=sig;
        const g=await page.evaluate(()=>{const t=document.getElementById('guideBody');return t?{len:t.innerText.replace(/Whole guide|Expand all|Close all/g,'').trim().length}:null;});
        if(g){probs++;if(g.len<25)noteless.push(sig.split('|')[0]);}
        if(!expandChecked){const all=await page.$('#guideBody .tws-all');if(all){expandChecked=true;if(/Expand/.test(await all.innerText()))await all.click();await page.waitForTimeout(100);const hid=await page.$$eval('#guideBody .tws-pan',p=>p.filter(x=>x.hidden).length);if(hid)R.errors.push('Expand all left '+hid+' notes closed');}}
        const bs=await page.$$('#guideBody .gtools .gtb');
        for(let i=0;i<bs.length;i++){const b=(await page.$$('#guideBody .gtools .gtb'))[i];if(!b)break;const lab=(await b.innerText()).trim();tot++;
          if(await b.isDisabled()){dis.add(lab);continue;}
          const key=sig.split('|')[0]+'|'+lab+'|'+(await b.evaluate(x=>x.parentElement.dataset.tools||''));if(seen.has(key))continue;seen.add(key);
          const n0=errs.length;const m0=await page.evaluate(()=>{document.querySelectorAll('.panel').forEach(p=>p.remove());const m=document.getElementById('manip');return m?m.innerHTML:'';});
          try{await b.scrollIntoViewIfNeeded();await b.click({timeout:3000});}catch(x){bad.push(lab+' (click failed)');continue;}
          await page.waitForTimeout(200);
          const r=await page.evaluate(()=>{const ps=[...document.querySelectorAll('.panel')];const vis=ps.filter(p=>{const r=p.getBoundingClientRect();return r.width>60&&r.height>40;});
            const body=vis.map(p=>{const b=p.querySelector('.pb2')||p;const r=b.getBoundingClientRect();return r.height>20?b.querySelectorAll('*').length:0;});const m=document.getElementById('manip');return {man:m?m.innerHTML:'',vis:vis.length,body:body.reduce((a,b)=>a+b,0),txt:vis.map(p=>p.innerText).join(' ').slice(0,3000)};});
          if((!r.vis||r.body<2)&&r.man===m0)bad.push(lab+' @'+sig.split('|')[0]+' (no tool panel shown)');
          if(/\bundefined\b|\bNaN\b|\[object/.test(r.txt))bad.push(lab+' @'+sig.split('|')[0]+' (panel shows undefined/NaN)');
          if(errs.length>n0){bad.push(lab+' @'+sig.split('|')[0]+' (JS error: '+errs[errs.length-1].msg.slice(0,100)+')');if(R.shots.length<4)await shot('tool'+seen.size);}
          await page.evaluate(()=>document.querySelectorAll('.panel').forEach(p=>{const x=p.querySelector('.ph .x');if(x)x.click();else p.remove();}));
          await page.keyboard.press('Escape');await page.waitForTimeout(40);await gopen();
        }
      }
      await page.keyboard.press('ArrowRight');await page.waitForTimeout(60);
    }
    R.info.problemsVisited=probs;R.info.toolButtons=tot;R.info.toolsOpened=seen.size;R.info.toolsComingSoon=[...dis];
    if(dis.size)R.warnings.push('tool buttons "Coming soon": '+[...dis].join(', '));
    if(!tot)R.warnings.push('no tool buttons on any problem note');
    if(!expandChecked)R.warnings.push('no "▾ Expand all" in the guide');
    if(noteless.length)R.warnings.push('problem with (nearly) empty guide note at slide '+[...new Set(noteless)].join(', '));
    if(bad.length)R.errors.push('tools: '+bad.length+' problems: '+[...new Set(bad)].slice(0,12).join('; '));
  });
  await step('guide',async()=>{if(!(await page.isVisible('#guideBody')))await page.click('#guideBtn');await page.waitForTimeout(100);
    const w=await page.$('#gWhole');if(w&&/Whole/.test(await w.innerText())){await w.click();await page.waitForTimeout(250);}
    const all=await page.$('#guideBody .tws-all');if(all&&/Expand/.test(await all.innerText())){await all.click();await page.waitForTimeout(100);}
    const g=await page.evaluate(()=>{const b=document.getElementById('guideBody');const emp=[...b.querySelectorAll('.tws-pan')].filter(p=>p.innerText.replace(/^[^:]*:/,'').trim().length<2).length;
      return {txt:b.innerText,emp,len:b.innerText.length,hid:[...b.querySelectorAll('.tws-pan')].filter(x=>x.hidden).length};});
    R.info.guideChars=g.len;if(g.len<300)R.errors.push('whole guide is (nearly) empty: '+g.len+' chars');if(g.emp)R.errors.push(g.emp+' empty guide note chips');if(g.hid)R.errors.push('whole guide: Expand all left '+g.hid+' closed');
    scan('guide',g.txt,R.text);
    await page.click('#gWhole').catch(()=>{});
  });
  await step('print',async()=>{if(!(await page.$('#navPrint')))return;
    for(const lay of ['cards','table']){await page.click('#navPrint');await page.waitForTimeout(100);await page.click(`#navPrintBox [data-l="${lay}"]`);await page.waitForTimeout(80);
      const acts=await page.$$eval('#navPrintBox [data-a^="tw-"]',b=>b.map(x=>x.dataset.a));if(!acts.length){R.errors.push('Print menu: no teacher wording entries');await page.keyboard.press('Escape');break;}
      await page.click('#navPrintBox [data-a="tw-lesson"]');let d=null;
      for(let t=0;t<25&&!d;t++){await page.waitForTimeout(100);d=await page.evaluate(()=>{const f=document.getElementById('navPrintFrame');if(!f||!f.contentDocument||!f.contentDocument.body)return null;const b=f.contentDocument.body;if(!b.innerText.trim())return null;return {txt:b.innerText,rows:b.querySelectorAll('tr').length,cards:b.querySelectorAll('.card,.twc,section,article').length};});}
      if(!d){R.errors.push(`teacher wording ${lay}: empty/not generated`);continue;}
      R.info['tw_'+lay]=d.txt.length+' chars'+(lay==='table'?', '+d.rows+' rows':'');
      if(d.txt.length<300)R.errors.push(`teacher wording ${lay}: only ${d.txt.length} chars`);
      if(lay==='table'&&d.rows<3)R.errors.push('teacher wording table has '+d.rows+' rows');
      if(lay==='cards')scan('teacher wording',d.txt,R.text);
      if(acts.includes('tw-xp')&&lay==='cards'){await page.click('#navPrint');await page.waitForTimeout(80);await page.click('#navPrintBox [data-a="tw-xp"]');await page.waitForTimeout(700);
        const x=await page.evaluate(()=>{const f=document.getElementById('navPrintFrame');return f&&f.contentDocument&&f.contentDocument.body?f.contentDocument.body.innerText.length:0;});R.info.tw_xp=x;if(x<200)R.errors.push('teacher wording Extra Practice: empty ('+x+')');}
    }
  });
  }finally{page.off('pageerror',onPE);page.off('console',onC);page.off('response',onR);page.off('requestfailed',onRF);}
  // collapse JS errors
  const seen={};for(const x of errs){const k=x.phase+'|'+x.type+'|'+x.msg;seen[k]=(seen[k]||0)+1;}
  R.jsErrors=Object.entries(seen).map(([k,n])=>k+(n>1?' ×'+n:''));
  if(R.jsErrors.length&&!R.shots.length)await shot('err');
  return R;
}
(async()=>{const b=await chromium.launch({args:['--js-flags=--max-old-space-size=512']});
  const ctx=await b.newContext({viewport:{width:1366,height:820}});await ctx.addInitScript(()=>{window.print=()=>{};window.open=()=>null;});
  let k=0;const todo=list.filter(e=>!results[e.id]||opt.redo||(opt.redoif&&JSON.stringify(results[e.id].errors).match(new RegExp(opt.redoif))));const t0=Date.now();
  await Promise.all([...Array(W)].map(async()=>{let page=await ctx.newPage();let done=0;
    while(k<todo.length){const e=todo[k++];let R;
      try{R=await Promise.race([lesson(page,e),new Promise((_,rej)=>{const t=setTimeout(()=>rej(new Error('lesson timeout 240s')),240000);t.unref();})]);}
      catch(x){R={id:e.id,grade:e.grade,title:e.title,slug:e.path,errors:['crawler: '+x.message],warnings:[],text:[],jsErrors:[],shots:[],info:{}};try{await page.close();}catch(_){}page=await ctx.newPage();}
      if(/has been closed/.test(JSON.stringify(R.errors))){console.log('SKIP closed',e.id);continue;}results[e.id]=R;if(++done%15===0){await page.close();page=await ctx.newPage();}
      await page.goto('about:blank').catch(()=>{});
      console.log(`[${k}/${todo.length}] ${((Date.now()-t0)/1000|0)}s ${e.id} E${R.errors.length} J${R.jsErrors.length} T${R.text.length} W${R.warnings.length}`);
      if(k%5===0)fs.writeFileSync(OUT,JSON.stringify(results,null,1));}
  }));
  fs.writeFileSync(OUT,JSON.stringify(results,null,1));await b.close();})();
