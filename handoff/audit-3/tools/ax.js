const {go}=require('./lib.js');const fs=require('fs');const axe=fs.readFileSync('node_modules/axe-core/axe.min.js','utf8');
const L='lessons/g3-perimeter-of-a-rectangle/index.html?layout=aplus&bar=simple';
const P={home:['index.html'],g3:['index.html',p=>p.locator('button',{hasText:'Grade 3'}).first().click()],assess:['index.html',p=>p.locator('button',{hasText:'Assessments'}).first().click()],nf:['number-fluency.html'],about:['about.html'],guides:['guides.html'],strand:['lessons/intervention/geometry/'],lesson:[L]};
const out={};const R=([k,[u,f]])=>go(async({p,log})=>{await p.goto('http://localhost:8123/'+u);await p.waitForTimeout(2500);if(f){await f(p);await p.waitForTimeout(1500)}
 await p.evaluate(axe);const r=await p.evaluate(()=>axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21aa','wcag22aa']}));
 out[k]=r.violations.map(v=>({id:v.id,impact:v.impact,n:v.nodes.length,ex:v.nodes.slice(0,4).map(n=>n.target.join(' ')+' :: '+(n.any[0]?.message||'').slice(0,170))}));},{size:'cb',real:false});
(async()=>{const e=Object.entries(P);await Promise.all(e.slice(0,4).map(R));await Promise.all(e.slice(4).map(R));fs.writeFileSync('/tmp/a3/an/axe-pages.json',JSON.stringify(out,null,1));for(const k in out)console.log(k,out[k].map(v=>v.id+'×'+v.n+' ['+v.impact+'] '+v.ex.slice(0,2).join(' || ')).join('\n   '))})()
