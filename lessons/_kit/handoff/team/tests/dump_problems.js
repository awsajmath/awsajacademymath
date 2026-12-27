// dump: every matched problem of every lesson, as the player holds it. node dump2.js part/of
require('./teacher_view.js');
const {chromium}=require('/opt/node22/lib/node_modules/playwright'),fs=require('fs');const ROOT='/home/claude/awsajacademymath/lessons/';
const M=JSON.parse(fs.readFileSync(ROOT+'player/regen_matches.json')).lessons;const [a,n]=(process.argv[2]||'1/1').split('/').map(Number);let ds=fs.readdirSync(ROOT).filter(d=>/^(pk|k|g[1-5])-/.test(d)&&fs.existsSync(ROOT+d+'/index.html'));if(process.argv[3])ds=ds.filter(d=>new RegExp(process.argv[3]).test(d));ds=ds.filter((d,i)=>i%n===a-1);
(async()=>{const b=await chromium.launch();let p=await b.newPage({viewport:{width:1366,height:768}});const out=fs.createWriteStream(`/tmp/ns/dump/${a}.jsonl`);let k=0;
await b.contexts()[0].route(/\.(mp3|woff2?|png|jpe?g|webp|pdf)(\?|$)/,r=>r.abort());
for(const s of ds){try{await p.goto(`http://localhost:8977/lessons/${s}/?layout=aplus&bar=simple&stems=auto`,{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.AwsajRegen&&(AwsajRegen.ready||AwsajRegen.none),null,{timeout:20000});await p.waitForTimeout(150);
const r=await p.evaluate(()=>{const S=AwsajPlayer.slides,GP=LESSON.guideProblems||{};const SK='.pm,.nnb,.answer,.talkf,.badge,.bar,.goal,.aval,.wansv,style,script,template,.ps-layer,.fbb,.rgw,.rgw-same,.rgb,.psb';
const blocks=el=>{const o=[];const go=e=>{for(const c of e.children){if(c.matches(SK))continue;if(c.matches('.fillarea,.fillin'))go(c);else{const k=c.cloneNode(true);k.querySelectorAll('.mglue,.eqkeep').forEach(x=>x.replaceWith(...x.childNodes));k.removeAttribute('style');o.push({cls:c.className&&c.className.baseVal===undefined?c.className:'',tag:c.tagName.toLowerCase(),html:k.innerHTML})}}};go(el);return o};
return AwsajRegen.list.filter(m=>m.slide&&m.slide.el).map(m=>{const el=m.slide.el,sec=el.closest('section'),g=GP[m.q]||{};return{q:m.q,type:m.type,params:m.params,kind:m.slide.kind,sl:S.indexOf(sec),goal:(sec.querySelector('.goal')||{}).textContent||'',ans:(sec.querySelector('.answer')||{}).innerHTML||'',warm:m.part==='warm'&&LESSON.warm4&&LESSON.warm4[m.n]?LESSON.warm4[m.n].a:undefined,blocks:blocks(el),note:g.html||'',intro:g.intro||''}})});
for(const x of r)out.write(JSON.stringify(Object.assign({s},x))+'\n');}catch(e){console.log('ERR',s,e.message.slice(0,80));await p.close();p=await b.newPage()}
if(++k%60===0)console.log(a,k,'/',ds.length)}
out.end();await b.close()})()
