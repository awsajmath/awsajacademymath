const R=require(process.cwd()+'/regen.js');
try{require(process.cwd()+'/strands/addsub.js');require(process.cwd()+'/strands/fractions.js');require(process.cwd()+'/strands/multdiv.js');}catch(e){console.error('strand load',e.message)}
const M=require(process.cwd()+'/../player/regen_matches.json').lessons;
const seen=new Map();const out=[];
for(const [lid,rows] of Object.entries(M)){for(const r of rows){const key=r[2]+'|'+JSON.stringify(r[3]);
 if(seen.has(key)){seen.get(key).lessons.push(lid);continue;}
 const o={type:r[2],params:r[3],lessons:[lid]};seen.set(key,o);out.push(o);
 try{const p=R.example(r[2],r[3],1);o.q=String(p.prompt||'').replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').slice(0,160);o.frame=p.frame;
  o.steps=(p.steps||[]).map(s=>typeof s=='string'?{text:s}:{text:s.text||s.do||'',say:s.say||'',change:s.change||''});o.vis=/<svg/.test(p.picture||p.svg||'');}catch(e){o.err=String(e.message).slice(0,80)}}}
require('fs').writeFileSync(process.argv[2],JSON.stringify(out));
console.log(out.length,out.filter(o=>o.steps&&o.steps.length).length,out.filter(o=>o.err).length);
