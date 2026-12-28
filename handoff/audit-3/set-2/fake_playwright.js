// a stand-in for the page builders only: jsdom, no layout
const {JSDOM,VirtualConsole}=require('jsdom');
const ALL=[];class Page{constructor(){ALL.push(this);this.h={};this.init=[]} on(k,f){this.h[k]=f} setDefaultTimeout(){} async addInitScript(f){this.init.push(f)} async route(){} setViewportSize(){}
 async goto(u){const vc=new VirtualConsole();vc.on('jsdomError',e=>{const m=String(e.message);if(this.h.pageerror&&!/Not implemented|Could not load/.test(m))this.h.pageerror(e)});const me=this;
  this.dom=await JSDOM.fromURL(u,{runScripts:'dangerously',resources:'usable',pretendToBeVisual:true,virtualConsole:vc,beforeParse(w){w.fetch=(x,o)=>fetch(new URL(x,w.location.href),o);w.matchMedia=()=>({matches:false,addEventListener(){},addListener(){},removeEventListener(){}});for(const k of['IntersectionObserver','ResizeObserver'])w[k]=class{observe(){}disconnect(){}unobserve(){}};Object.assign(w,{DecompressionStream,Response,Blob,TextDecoder,TextEncoder,ReadableStream});w.scrollTo=()=>{};me.init.forEach(f=>w.eval(typeof f==='string'?f:'('+f+')()'))}});}
 async waitForFunction(f,a,o){const t=Date.now()+((o&&o.timeout)||30000);while(Date.now()<t){try{if(this.dom.window.eval('('+f+')('+JSON.stringify(a)+')'))return}catch(e){}await new Promise(r=>setTimeout(r,100))}throw new Error('waitForFunction timeout')}
 async waitForTimeout(ms){await new Promise(r=>setTimeout(r,ms))}
 async evaluate(f,a){const r=this.dom.window.eval('('+f+')('+(a===undefined?'':JSON.stringify(a))+')');const v=await r;return v===undefined?v:JSON.parse(JSON.stringify(v))}
 async close(){try{this.dom.window.close()}catch(e){}}}
const ctx=()=>({newPage:async()=>new Page(),route:async()=>{},addInitScript:async()=>{},close:async()=>{}});
exports.chromium={launch:async()=>({newPage:async()=>new Page(),newContext:async()=>ctx(),close:async()=>{for(const p of ALL)await p.close();setTimeout(()=>process.exit(process.exitCode||0),4000)}})};
