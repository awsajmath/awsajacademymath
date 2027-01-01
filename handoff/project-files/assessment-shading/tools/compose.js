// node compose.js <shots folder> <out folder>
const {chromium}=require('playwright');const [,,S,O]=process.argv,fs=require('fs');
const im=(g,v)=>`<img src="data:image/png;base64,${fs.readFileSync(`${S}/${g}-${v}.png`).toString('base64')}">`;
const css=`<style>body{margin:0;padding:28px;background:#FBF6EC;font:16px Arial,sans-serif;color:#1A1614}h1{font-size:34px;margin:0 0 6px}p{font-size:21px;margin:0 0 18px}.g{display:grid;gap:14px 26px}h2{font-size:24px;margin:0}img{width:100%;display:block;border-radius:8px}.n{font-weight:900;font-size:26px;align-self:center}</style>`;
const N={1:['Option 1: black and gold','Required is black. Suggested is gold. The colors are the same in every grade.'],2:['Option 2: the domain color','Required is the full domain color with a thick black border. Suggested is a lighter shade with a dashed border.']};
(async()=>{const b=await chromium.launch();const shot=async(html,f,w)=>{const p=await b.newPage({viewport:{width:w,height:600},deviceScaleFactor:1.25});await p.setContent(css+html);await p.waitForTimeout(300);await p.screenshot({path:`${O}/${f}`,fullPage:true});await p.close()};
await Promise.all([1,2].map(v=>shot(`<h1>${N[v][0]}</h1><p>${N[v][1]}</p><div class=g style="grid-template-columns:1fr 1fr"><h2>Before</h2><h2>After</h2>${im('1','before')}${im('1',v)}</div>`,`option-${v}-before-after.png`,2100)).concat(
shot(`<h1>Every grade</h1><p>One part of each grade's list. The PK4 part shown has only suggested ones.</p><div class=g style="grid-template-columns:60px 1fr 1fr 1fr"><i></i><h2>Before</h2><h2>Option 1</h2><h2>Option 2</h2>${['PK4','K','1','2','3','4','5'].map(g=>`<div class=n>${g}</div>`+['before','1','2'].map(v=>im(g,v)).join('')).join('')}</div>`,'every-grade.png',2700)));
await b.close()})()
