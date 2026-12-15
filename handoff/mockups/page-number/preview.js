const {chromium}=require('playwright');
(async()=>{const [url,out]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:1200},deviceScaleFactor:2});
await p.goto(url);await p.waitForTimeout(2500);
const boxes=async()=>p.evaluate(()=>[...document.querySelectorAll('#pages .pbody *')].map(e=>{const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height].map(v=>Math.round(v*10)/10).join(',')}).join('|'));
const before=await boxes();
await p.locator('#pages .page').first().screenshot({path:out+'-before.png'});
const info=await p.evaluate(()=>{
 const res=[];document.querySelectorAll('#pages .page').forEach(pg=>{
  const pn=pg.querySelector('.pfoot .pn');const r=pn.getBoundingClientRect();const pr=pg.getBoundingClientRect();
  const hdr=pg.querySelector('.phead .hdr');const d=hdr.lastElementChild;const hr=hdr.getBoundingClientRect();
  const cs=getComputedStyle(pn);const cl=pn.cloneNode(true);for(const k of cs){cl.style.setProperty(k,cs.getPropertyValue(k));}pn.style.visibility='hidden';
  cl.style.position='absolute';cl.style.margin='0';cl.style.right='auto';cl.style.bottom='auto';cl.style.left=(hr.right-pr.left-r.width)+'px';
  cl.style.visibility='visible';cl.style.top=(hr.bottom-pr.top-r.height+3)+'px';pg.appendChild(cl);
  d.style.marginRight=(r.width+22)+'px';
  res.push(Math.round(r.width)+'x'+Math.round(r.height));});return res.join(' ');});
await p.waitForTimeout(300);
const after=await boxes();
await p.locator('#pages .page').first().screenshot({path:out+'-after.png'});
console.log('circle',info,'problems unchanged:',before===after);await b.close();})();
