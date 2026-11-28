// Detector (b) "clip": picture elements that run past the edge of their svg viewport and are therefore cut.
// usage: (serve the repo root: python3 -m http.server PORT)
//        node lessons/_kit/handoff/team/qa/pkset/clip_sweep.js PORT ROOT OUT.json [slugFilter[,slugFilter...]] [--min=2] [--workers=4]
// For every lesson folder ROOT/lessons/<slug>/index.html (filtered by substring of the slug), opens the deck at 1400x900,
// shows each slide in turn, and for every svg that clips (overflow not visible: the picture's own svg or a nested
// <svg>) measures each drawn child (text, rect, line, path, circle, ellipse, polygon, polyline, image, use) whose
// nearest svg ancestor is that svg. An element whose box runs more than --min px (screen px) past the svg's box
// is reported, with how far and on which side. Skipped: invisible elements (no fill, no stroke: sizing slots,
// tap targets) and content under a clip-path (clipped on purpose). Text is measured by its ink, not its font box. Writes OUT.json and prints a sorted list (biggest first).
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const [PORT,ROOT,OUT]=process.argv.slice(2,5);
const opt={};process.argv.slice(5).forEach(a=>{const m=a.match(/^--(\w+)=(.*)$/);if(m)opt[m[1]]=m[2];else opt.filter=a;});
const MIN=+(opt.min||2);
// every lesson folder with a deck (lessons/<slug>/index.html), not only those listed in index.json
const L0=path.join(ROOT,'lessons');
const list=fs.readdirSync(L0).filter(d=>!/^[_.]|^player$/.test(d)&&fs.existsSync(path.join(L0,d,'index.html')))
  .filter(d=>!opt.filter||opt.filter.split(',').some(f=>d.includes(f))).sort().map(d=>({path:'lessons/'+d+'/'}));
(async()=>{
  const br=await chromium.launch();const all=[];let n=0;const queue=[...list];
  await Promise.all(Array.from({length:+(opt.workers||4)},async()=>{
  const page=await br.newPage({viewport:{width:1400,height:900}});
  for(let e;(e=queue.shift());){
    const slug=e.path.replace(/\/$/,'').split('/').pop();
    try{
      await page.goto(`http://127.0.0.1:${PORT}/${e.path.replace(/^\//,'')}#slides`,{waitUntil:'load',timeout:30000});
      await page.waitForSelector('#count',{timeout:10000});await page.waitForTimeout(150);
      const ns=await page.evaluate(()=>document.querySelectorAll('#stage > section').length);
      for(let i=0;i<ns;i++){
        const hits=await page.evaluate(({i,MIN})=>{
          const S=[...document.querySelectorAll('#stage > section')];
          S.forEach((s,k)=>s.classList.toggle('on',k===i));
          const sec=S[i];sec.querySelectorAll('.stephide').forEach(x=>x.classList.remove('stephide'));
          sec.querySelectorAll('.answer').forEach(a=>a.hidden=false);
          const out=[];
          // a text's box is its advance x the font's ascent+descent; what is cut is its ink: measure that on a canvas
          const cx=(window.__cx=window.__cx||document.createElement('canvas').getContext('2d'));
          function ink(el,r,ec){
            if(el.querySelector('tspan[font-size],tspan[style*=font],tspan[dy],tspan[y]'))return r;   // mixed sizes/lines: keep the box
            cx.font=`${ec.fontStyle} ${ec.fontWeight} ${ec.fontSize} ${ec.fontFamily}`;
            const m=cx.measureText(el.textContent);if(!m.width)return r;
            // in the text's own user units (getBBox: advance x font box), then through its CTM (handles rotate(-90) labels)
            const bb=el.getBBox(),k=bb.width/m.width,base=bb.y+m.fontBoundingBoxAscent*k;
            const x0=bb.x-m.actualBoundingBoxLeft*k,x1=bb.x+m.actualBoundingBoxRight*k,
                  y0=base-m.actualBoundingBoxAscent*k,y1=base+m.actualBoundingBoxDescent*k;
            const M=el.getScreenCTM();if(!M)return r;
            const P=[[x0,y0],[x1,y0],[x0,y1],[x1,y1]].map(([x,y])=>new DOMPoint(x,y).matrixTransform(M));
            return {left:Math.min(...P.map(p=>p.x)),right:Math.max(...P.map(p=>p.x)),top:Math.min(...P.map(p=>p.y)),bottom:Math.max(...P.map(p=>p.y))};
          }
          const TAGS='text,rect,line,path,circle,ellipse,polygon,polyline,image,use';
          for(const svg of sec.querySelectorAll('svg')){
            const cs=getComputedStyle(svg);if(cs.overflow==='visible'||cs.display==='none'||cs.visibility==='hidden')continue;
            const b=svg.getBoundingClientRect();if(b.width<2||b.height<2)continue;
            for(const el of svg.querySelectorAll(TAGS)){
              if(el.closest('svg')!==svg)continue;                 // belongs to a nested svg: measured against that one
              if(el.closest('defs,clipPath,mask,pattern,marker,symbol'))continue;
              if(el.closest('[clip-path]'))continue;              // clipped on purpose (a fabric swatch, a scarf)
              const ec=getComputedStyle(el);if(ec.display==='none'||ec.visibility==='hidden'||ec.opacity==='0')continue;
              const noFill=ec.fill==='none'||+ec.fillOpacity===0,noStroke=ec.stroke==='none'||+ec.strokeOpacity===0||el.tagName==='text';
              if(noFill&&(noStroke||el.tagName==='text'))continue;  // invisible (a sizing slot, a tap target): nothing to see cut
              let r=el.getBoundingClientRect();if(r.width===0&&r.height===0)continue;
              if(el.tagName==='text'&&el.textContent.trim()){r=ink(el,r,ec);if(!r)continue;}
              const o={left:b.left-r.left,right:r.right-b.right,top:b.top-r.top,bottom:r.bottom-b.bottom};
              let side='',m=0;for(const k in o)if(o[k]>m){m=o[k];side=k;}
              if(m>MIN){
                const sizes=(svg.getAttribute('viewBox')||'')+' '+(svg.getAttribute('width')||'')+'x'+(svg.getAttribute('height')||'');
                out.push({over:Math.round(m*10)/10,side,tag:el.tagName,text:(el.textContent||'').trim().slice(0,40),
                  nested:!!svg.parentElement.closest('svg'),svg:sizes.trim(),
                  cls:(el.getAttribute('class')||'')+(el.getAttribute('stroke-dasharray')?' dashed':''),
                  html:el.outerHTML.slice(0,200)});
              }
            }
          }
          return out;
        },{i,MIN});
        hits.forEach(h=>all.push({slug,slide:i+1,...h}));
      }
    }catch(x){console.error(slug,String(x.message).split('\n')[0]);}
    if(++n%50===0)console.error(n+'/'+list.length,all.length);
  }
  await page.close();}));
  await br.close();
  all.sort((a,b)=>b.over-a.over);
  fs.writeFileSync(OUT,JSON.stringify(all,null,1));
  const L=new Set(all.map(h=>h.slug));
  console.log(`${all.length} clipped elements in ${L.size} lessons (of ${list.length})`);
  for(const h of all)console.log(`${h.over}\t${h.side}\t${h.slug} s${h.slide}\t${h.tag}${h.nested?' (nested)':''}\t${h.text}\t[${h.svg}]`);
})();
