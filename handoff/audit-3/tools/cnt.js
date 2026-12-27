// lessons on the calendar per grade/pacing/domain, as the page itself holds them
const {go}=require('./lib.js');
const out={};
Promise.all(['PK4','Kindergarten','Grade 1','Grade 2','Grade 3','Grade 4','Grade 5'].map((g,gi)=>gi).reduce((a,i)=>{a[i%4].push(i);return a},[[],[],[],[]]).map(list=>go(async({p})=>{
 const G=["PK4 PK4","Kindergarten","Grade 1","Grade 2","Grade 3","Grade 4","Grade 5"];
 for(const i of list){await p.goto('http://localhost:8123/index.html');await p.waitForTimeout(900);await p.locator('button',{hasText:G[i].split(' ').pop()=='PK4'?/PK4.*119/s:new RegExp(G[i]+'.*lessons','s')}).first().click();await p.waitForTimeout(900);
  for(const pc of ['Standard','Priority','Essential']){await p.locator('button:visible',{hasText:new RegExp('^\\s*'+pc)}).first().click();await p.waitForTimeout(700);
   out[G[i]+'|'+pc]=await p.evaluate(()=>[...document.querySelectorAll('button')].filter(b=>/^\s*(D\d|E|B\d+)\s*\n/.test(b.innerText)&&/lessons?/.test(b.innerText)).map(b=>b.innerText.replace(/\s*\n+\s*/g,' | ').slice(0,140)));}
 }}))).then(()=>{for(const k of Object.keys(out).sort())console.log(k,'\n   '+out[k].join('\n   '))});
