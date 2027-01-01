const {chromium}=require('playwright'),fs=require('fs'),path=require('path');(async()=>{const b=await chromium.launch();
await Promise.all(['N','A','B','C'].filter(k=>!process.argv[2]||process.argv[2].includes(k)).map(async k=>{const p=await b.newPage({viewport:{width:900,height:1200},deviceScaleFactor:2});await p.goto('file://'+path.join(__dirname,'book.html'));
if(k!=='N'){await p.evaluate(k=>{
 document.querySelectorAll('.page').forEach(g=>{if(!['a2','a8'].includes(g.id))g.remove()});
 const q=(s,r=document)=>r.querySelector(s),wrap=(els,c)=>{const d=document.createElement('div');d.className=c;els[0].before(d);els.forEach(e=>d.append(e));return d};
 const p5=q('#a2'),p18=q('#a8');p18.classList.add('p18');
 for(const g of [p5,p18]){const a=q('.act',g),s=q('.sub',g);if(k==='B')wrap([a,s],'hd')}
 const hs=[...p5.children].filter(e=>e.tagName==='H2');
 const o=hs[0],op=o.nextElementSibling,og=op.nextElementSibling;og.className='ordg';og.removeAttribute('style');wrap([o,op,og],'sec box order');
 const w=hs[1],wt=w.nextElementSibling,wc=wt.nextElementSibling;const sw=wrap([w,wt,wc],'sec box write');
 const note=q('.card2',p5);note.classList.add('note');q('.shot',p5).parentElement.append(note);
 const di=q('.shot',p18);di.style.aspectRatio=782/82;q('img',di).style.top=-(538/82*100)+'%';const c18=[...p18.querySelectorAll('.card2')];c18[0].classList.add('do');c18[1].classList.add('write');
 [...p18.children].filter(e=>/^height/.test(e.getAttribute('style')||'')).forEach(e=>e.style.height=k==='C'?'0':'8px');
 if(k==='C'){const bar=(h,t,txt)=>{const d=document.createElement('div');d.className='bar';d.innerHTML='<i>'+t+'</i><b>'+(txt||h.textContent.replace(/^[A-Z!?0-9]/,''))+'</b>';h?h.replaceWith(d):0;return d};
  bar(o,'ORDER');bar(w,'WRITE');bar(q('.card2 h2',p5),'READ');const r=q('.two',p5);r.before(bar(null,'DO','Make a practice group on the site'));
  bar(q('h2',c18[0]),'DO');bar(q('h2',c18[1]),'WRITE');bar(q('.drive h2',p18),'READ','Find the lessons on Google Drive');q('.fill',p18).before(bar(null,'CHECK','Are we ready to teach?'))}
},k);await p.addStyleTag({content:fs.readFileSync('/tmp/cal/look/base.css','utf8')+fs.readFileSync('/tmp/cal/look/'+k+'.css','utf8')})}
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
for(const id of ['a2','a8']){const r=await p.evaluate(id=>{const g=document.getElementById(id),l=g.querySelector('.foot').getBoundingClientRect().top;const d=g.querySelector('.done').getBoundingClientRect(),v=g.querySelector('.done').previousElementSibling.getBoundingClientRect();return [Math.round(l-d.bottom),Math.round(d.top-v.bottom),g.scrollWidth-g.clientWidth]},id);console.log(k,id,'room under/above done',...r);await(await p.$('#'+id)).screenshot({path:`/tmp/cal/look/${k}_${id}.png`})}
}));await b.close()})();
