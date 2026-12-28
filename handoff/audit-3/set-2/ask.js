const fs=require('fs');const R='/home/claude/awsajacademymath/lessons/';const s=fs.readFileSync(R+'player/probsteps.js','utf8');
const a=s.indexOf("  const NUM = '"),b=s.indexOf('  /* ---------------------------------------------------------------- the model: what the visual shows'),c=s.indexOf("  const ASKN = "),d=s.indexOf('  // where a number stands in its drawing');
const window={};const X=eval('(()=>{'+s.slice(a,b)+s.slice(c,d)+';return {askOf,ansCore,nums,fmt,askAt:typeof askAt==="function"?askAt:null}})()');
const P=JSON.parse(fs.readFileSync('/tmp/work/prompts.json'));let st={n:0,late:0,none:0,early:0},ex=[],late=[];
const T=x=>String(x).replace(/\u00a0/g,' ').replace(/\u2044/g,'/');
for(const f of fs.readdirSync(R+'steps-write')){const slug=f.slice(0,-5);if(!P[slug])continue;const W=JSON.parse(fs.readFileSync(R+'steps-write/'+f));
 for(const [q,e] of Object.entries(W)){const p=P[slug][q];if(!p||!e.steps)continue;st.n++;const S=e.steps.map((t,i)=>{const own=e.asks&&e.asks.n===e.steps.length&&e.asks[i];return {text:t.replace(/\|\|/g,''),own:own||null,split:/\|\|/.test(t)?t.split('||')[0].trim():null}});
  const A=S.map((x,k)=>X.askAt?X.askAt(S,k,{prompt:p[0],answer:p[1]||e.answer}):X.askOf(x.text,{own:x.own,split:x.split,said:S.slice(0,k).map(y=>y.text).join(' '),prompt:p[0],ans:X.ansCore(p[1]||e.answer),known:k<S.length-1,last:k===S.length-1,from:0}));
  if(!A.some(Boolean)){st.none++;continue} const only=A.filter(Boolean).length;
  const k=A.findIndex(Boolean),z=A[k]; if(z.res!=null){const r=String(z.res),said=T(S.slice(0,k).map(y=>y.text).join(' ')),re=new RegExp(`(?<![\\d.,/])${r.replace(/[.\/]/g,'\\$&')}(?!\\d|[.,/]\\d)`); if(re.test(said)&&!re.test(T(p[0]))){st.late++;late.push([slug,q,k,z.text,S.map(y=>y.text).join(' / ')])}}
  if(A.some(z=>z&&z.early)){st.early++;const k=A.findIndex(z=>z&&z.early);ex.push([slug,q,k,A[k].text,S.map(y=>y.text).join(' / '),A.length-1!==k&&A[A.length-1]?'LASTASK '+A[A.length-1].text:''])}}}
console.log(st);const n=+process.argv[2]||0,L=process.argv[3]==='late'?late:ex;let i=0;for(let j=0;j<n&&L.length;j++){i=(i+Math.floor(L.length/n)||1)%L.length;console.log(L[i].join(' | ').slice(0,330))}
