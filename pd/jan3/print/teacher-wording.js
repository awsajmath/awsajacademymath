// Makes the teacher wording PDF for each lesson slug, exactly as the player's Print > For the teacher > Teacher wording.
// Run: node teacher-wording.js <slug> ... (writes to $TW or /tmp/wb/tw/<slug>.pdf; then python3 packs.py)
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const R=require('path').join(__dirname,'..','..','..');
const types={'.html':'text/html','.js':'application/javascript','.css':'text/css','.json':'application/json','.png':'image/png','.jpg':'image/jpeg','.svg':'image/svg+xml','.woff2':'font/woff2','.woff':'font/woff','.pdf':'application/pdf','.gz':'application/gzip','.webp':'image/webp','.mp3':'audio/mpeg'};
async function open(opts={}){const b=await chromium.launch();const ctx=await b.newContext({viewport:opts.vp||{width:1600,height:900},deviceScaleFactor:opts.dsf||2});
await ctx.route('http://site.local/**',r=>{let u=new URL(r.request().url());let p=decodeURIComponent(u.pathname);if(p.endsWith('/'))p+='index.html';const f=path.join(R,p);if(fs.existsSync(f)&&fs.statSync(f).isFile())r.fulfill({status:200,contentType:types[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});else r.fulfill({status:404,body:''});});
await ctx.route(/^https?:\/\/(?!site\.local)/,r=>r.abort());
await ctx.addInitScript(()=>{Object.defineProperty(navigator,'webdriver',{get:()=>false});});
const p=await ctx.newPage();return {b,ctx,p};}
(async()=>{const {b,ctx,p}=await open({dsf:1});
const slugs=process.argv.slice(2);
for(const s of slugs){
 await p.goto('http://site.local/lessons/'+s+'/index.html?layout=aplus&bar=simple',{waitUntil:'load'});await p.waitForTimeout(3500);
 // open print menu
 const opened=await p.evaluate(()=>{const b=document.getElementById('navPrint')||[...document.querySelectorAll('button')].find(x=>/^\s*Print\s*$/.test(x.textContent));if(!b)return 'none';b.click();return b.id||b.className;});
 await p.waitForTimeout(800);
 await p.evaluate(()=>{const tea=document.querySelector('[data-dd="tea"]');if(tea&&tea.getAttribute('aria-expanded')!=='true')tea.click();});
 await p.waitForTimeout(500);
 await p.evaluate(()=>{['lesson','extra','cards','mats','twx'].forEach(k=>{const c=document.querySelector('input[data-k="'+k+'"]');if(c&&c.checked){c.click();}});});
 await p.waitForTimeout(300);
 await p.evaluate(()=>{const c=document.querySelector('input[data-k="twl"]');if(c&&!c.checked)c.click();});
 await p.waitForTimeout(300);
 const state=await p.evaluate(()=>[...document.querySelectorAll('input[data-k]')].map(i=>i.dataset.k+':'+i.checked).join(' '));
 console.log(s,opened,state);
 const [pop]=await Promise.all([ctx.waitForEvent('page'),p.evaluate(()=>document.querySelector('[data-go]').click())]);
 await pop.waitForTimeout(3000);
 const html='<!doctype html>'+await pop.evaluate(()=>document.documentElement.outerHTML);
 const q=await ctx.newPage(); await q.route('http://site.local/__tw.html',r=>r.fulfill({status:200,contentType:'text/html',body:html}));
 await q.goto('http://site.local/__tw.html',{waitUntil:'load'}); await q.evaluate(()=>document.fonts.ready); await q.waitForTimeout(1500);
 console.log(await q.evaluate(()=>[...document.fonts].map(f=>f.family+f.weight+f.status).join(',')));
 await q.emulateMedia({media:'print'});
 fs.mkdirSync(process.env.TW||'/tmp/wb/tw',{recursive:true}); await q.pdf({path:path.join(process.env.TW||'/tmp/wb/tw',s+'.pdf'),preferCSSPageSize:true,printBackground:true}); await q.close();
 console.log('title',await pop.title());
 await pop.close();
}
await b.close()})()
