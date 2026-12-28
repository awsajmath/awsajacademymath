// gaps check in jsdom: loads the kit in one g2 lesson page and makes every work of a hand-written file
const fs=require('fs'),http=require('http'),path=require('path'),{JSDOM,VirtualConsole}=require('jsdom');const ROOT='/home/claude/awsajacademymath';
const src=fs.readFileSync(ROOT+'/lessons/player/tools.js','utf8'),GRADE=null,FILES=eval('('+src.slice(src.indexOf('TK_FILES = [')+11,src.indexOf('];',src.indexOf('TK_FILES = ['))+1)+')');
(async()=>{const vc=new VirtualConsole(),er=[];vc.on('jsdomError',e=>er.push(String(e.message).slice(0,120)));
const d=new JSDOM('<!doctype html><title>x</title><body><div id="stage"></div><div id="guideBody"></div></body>',{url:'http://127.0.0.1/lessons/g2-divide-by-4/index.html',runScripts:'outside-only',pretendToBeVisual:true,virtualConsole:vc});const w=d.window;w.AWSAJ_TOOLS_NOW=true;w.matchMedia=()=>({matches:false,addEventListener(){},addListener(){},removeEventListener(){}});for(const k of['IntersectionObserver','ResizeObserver'])w[k]=class{observe(){}disconnect(){}unobserve(){}};w.fetch=()=>new Promise(()=>{});w.LESSON={id:'G2',guideProblems:{}};w.AwsajTK=null;
const run=f=>{try{w.eval(fs.readFileSync(ROOT+'/lessons/player/'+f,'utf8'))}catch(e){er.push(f+': '+e.message)}};
w.AwsajTK={};run('tools.js');delete w.AwsajTK;run('tools2.js');FILES.forEach(run);
console.log('kinds',w.AwsajWork&&Object.keys(w.AwsajWork.kinds).length,er.length,er.slice(0,6));
const{load}=require(ROOT+'/lessons/_kit/gaps/dsl.js'),P=process.argv[2]!=='-'?Object.fromEntries(JSON.parse(fs.readFileSync(process.argv[2])).map(p=>[p.slug+'|'+p.q,p])):null;let bad=0,n=0;
const strip=t=>String(t).replace(/<[^>]*>/g,' ').replace(/\s+/g,' ').trim(),dig=t=>strip(t).replace(/(\d),(?=\d{3})/g,'$1').match(/\d+(?:\.\d+)?/g)||[];
for(const x of load([process.argv[3]])){n++;const no=[],q=P&&P[x.id];if(P&&!q)no.push('not in the list');if(x.work){let k;try{k=w.AwsajWork.make(JSON.parse(JSON.stringify(x.work)))}catch(e){no.push('throws '+e.message)}
 if(!k)no.push('no steps');else{let st=[];try{st=k.steps.map(z=>[strip(z.say),k.pic(z.d||{},1000,620).filter(Boolean).map(e=>JSON.stringify([e.svg||e.s||e.h||'',e.x,e.y,e.o])).join('')])}catch(e){no.push('draw throws '+e.message)}
 const eq=strip(k.eq(true)),all=st.map(z=>z[0]).join(' ')+' '+eq;if(/undefined|NaN|\[object/.test(all+st.map(z=>z[1]).join('')))no.push('undefined in it');if(st.length<2||st.length>6)no.push(st.length+' steps');if(st.length&&st.every(z=>z[1]===st[0][1]))no.push('the picture never changes');
 if(q&&q.key){const open=/One way|Now find|any/i.test(q.key+all),said=dig(all),miss=open?[]:dig(String(q.key).replace(/\([^)]*\)/g,' ')).filter(v=>!said.includes(v)),ws=(q.key.toLowerCase().match(/\b(?:yes|no|true|false)\b/g)||[]).filter(v=>!new RegExp('\\b'+v+'\\b','i').test(all));if(miss.length||ws.length)no.push('never says '+miss.concat(ws))}
 if(process.argv[4]==='show')console.log(x.id,x.k,'|',eq,'|',st.map(z=>z[0]).join(' / '))}}
 if(no.length){bad++;console.log('✗',x.id,x.k||x.old,'|',no.join('; '))}}
console.log(n,'entries',bad,'to look at');process.exit(0)})();
