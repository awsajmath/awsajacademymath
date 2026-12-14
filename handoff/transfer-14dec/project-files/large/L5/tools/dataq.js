const { chromium } = require('playwright'); const fs=require('fs');
const slugs=fs.readdirSync('/tmp/l5wt/lessons').filter(s=>/^(k|g[1-5])-/.test(s)&&fs.existsSync('/tmp/l5wt/lessons/'+s+'/index.html')).sort();
const out={};
(async()=>{const b=await chromium.launch();
const work=async()=>{while(slugs.length){const s=slugs.shift();const p=await b.newPage();try{await p.goto('http://localhost:8851/lessons/'+s+'/index.html',{timeout:60000});await p.waitForFunction(()=>window.AwsajSteps&&window.AwsajSteps.ready,null,{timeout:45000});
out[s]=await p.evaluate(()=>{const qs=[...new Set([...document.querySelectorAll('[data-q]')].map(e=>e.dataset.q))];return qs})}catch(e){out[s]=null}await p.close();}};
await Promise.all([work(),work()]);fs.writeFileSync('/tmp/l5/dataq.json',JSON.stringify(out));await b.close();console.log('done',Object.keys(out).length)})();
