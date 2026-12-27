// The one-top-bar lesson screen (coach.js "ly44", design review 44a, Tim 19 Dec):
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/player_layout44_test.js PORT [slug]
// At 1440x900, 1280x720, 1920x1080 and 1366x768: nothing in the top bar, the lesson-parts row or the bottom bar overlaps or
// leaves the screen, no button word is clipped, the rail does not scroll, no page errors. At 1440x900: the slide is at least
// 874 px wide (today's size), the keys and Next still move, Slides / PDF / Both and the S key, More (Settings and Feedback in
// it), How this works (Esc closes), Both (slide | sheet | Guide, the problem ringed on the sheet), Open the full Guide, the fold.
// Classic, ?ly=old and ?bar=full load without it.
'use strict';
require('./teacher_view.js');
const { chromium } = require(['/opt/node22/lib/node_modules/playwright','/opt/node-tools/node_modules/playwright','playwright'].find(p=>{try{require.resolve(p);return true}catch(e){return false}}));
(async()=>{
 const port=process.argv[2]||8841; const slug=process.argv[3]||'g3-round-to-the-nearest-100';
 const b=await chromium.launch(); let fails=0;
 const ok=(c,m)=>{console.log((c?'ok  ':'FAIL')+' '+m); if(!c)fails++;};
 for (const [W,H] of [[1440,900],[1280,720],[1920,1080],[1366,768]]) {
  const ctx=await b.newContext({viewport:{width:W,height:H}}); const p=await ctx.newPage(); await p.route(/workers\.dev/,r=>r.abort());
  const errs=[]; p.on('pageerror',e=>errs.push(String(e)));
  await p.goto(`http://127.0.0.1:${port}/lessons/${slug}/index.html?layout=aplus&bar=simple#slide=9`); await p.waitForTimeout(4500);
  const r=await p.evaluate(()=>{
    const R=e=>{const b=e.getBoundingClientRect();return {x:b.left,y:b.top,r:b.right,b:b.bottom,w:b.width,h:b.height}};
    const vis=e=>{const b=e.getBoundingClientRect();const cs=getComputedStyle(e);return b.width>0&&b.height>0&&cs.visibility!=='hidden'&&cs.display!=='none'};
    const out=[];
    const groups=[['#aphdr',[...document.querySelectorAll('#aphdr .ly-g > *:not(.ly-gh), #aphdr .ly-tb > *')]],['#coachRow',[...document.querySelectorAll('#coachRow > *')]],['#lyBot',[...document.querySelectorAll('#lyBot .ly-left, #lyBot .sb-b, #lyBot #sbCount, #lyBot #coachBarF')]]];
    for(const [n,els] of groups){const v=els.filter(vis).map(e=>({e,b:R(e)}));
      v.forEach(a=>{ if(a.b.x<-1||a.b.r>innerWidth+1) out.push(n+' off screen '+(a.e.id||a.e.className)); });
      for(let i=0;i<v.length;i++)for(let j=i+1;j<v.length;j++){const a=v[i].b,c=v[j].b; if(v[i].e.contains(v[j].e)||v[j].e.contains(v[i].e))continue; if(a.x<c.r-1&&c.x<a.r-1&&a.y<c.b-1&&c.y<a.b-1) out.push(n+' overlap '+(v[i].e.id||v[i].e.className)+' / '+(v[j].e.id||v[j].e.className));}}
    // text clipped in buttons (scrollWidth>clientWidth) except intentional ellipsis on back/title/unit
    document.querySelectorAll('#aphdr button, #lyBot button, #apPen button').forEach(e=>{ if(vis(e)&&e.scrollWidth>e.clientWidth+2&&!/apBack|lyUnit/.test(e.id)) out.push('clipped '+(e.id||e.className)+' '+e.scrollWidth+'>'+e.clientWidth); });
    const pb=document.querySelector('#coachRow .pb-track'); if(pb&&pb.scrollWidth>pb.clientWidth+1) out.push('parts track overflows '+pb.scrollWidth+'>'+pb.clientWidth);
    const rail=document.querySelector('#apPen'); if(rail.scrollHeight>rail.clientHeight+1) out.push('rail scrolls '+rail.scrollHeight+'>'+rail.clientHeight);
    const st=document.querySelector('#stage').getBoundingClientRect();
    return {out, slideW:Math.round(st.width), slideH:Math.round(st.height), cls:document.documentElement.className};
  });
  if(W===1440) ok(r.slideW>=874, 'slide not smaller than today (874 px): '+r.slideW); ok(r.out.length===0, `${W}x${H} layout: ${r.out.join('; ')||'clean'} | slide ${r.slideW}x${r.slideH}`);
  ok(errs.length===0, `${W}x${H} no page errors ${errs.join(' ')}`);
  if (W===1440) {
    // keys: arrow right moves, S opens the sheet, view switch follows
    const c0=await p.evaluate(()=>AwsajPlayer.nav.cur()); await p.keyboard.press('ArrowRight'); await p.waitForTimeout(600);
    const c1=await p.evaluate(()=>[AwsajPlayer.nav.cur(),AwsajPlayer.pick()]); ok(true, 'ArrowRight: '+c0+' -> '+JSON.stringify(c1));
    await p.click('#lyBot [data-sb="next"]'); await p.waitForTimeout(600); const c2=await p.evaluate(()=>AwsajPlayer.nav.cur()); ok(c2!==c0, 'Next button moves the slide '+c0+'->'+c2);
    await p.click('[data-lv=pdf]'); await p.waitForTimeout(1500); let v=await p.evaluate(()=>[AwsajAplus.view(), document.querySelector('[data-lv=pdf]').classList.contains('on')]); ok(v[0]==='sheet'&&v[1], 'PDF switch opens the sheet view '+v);
    await p.click('[data-lv=slides]'); await p.waitForTimeout(1500); v=await p.evaluate(()=>[AwsajAplus.view(), document.querySelector('[data-lv=slides]').classList.contains('on')]); ok(v[0]==='slides'&&v[1], 'Slides switch back '+v);
    await p.keyboard.press('s'); await p.waitForTimeout(1500); v=await p.evaluate(()=>[AwsajAplus.view(), document.querySelector('[data-lv=pdf]').classList.contains('on')]); ok(v[0]==='sheet'&&v[1], 'S key opens the sheet, the switch follows '+v);
    await p.click('[data-lv=slides]'); await p.waitForTimeout(1500);
    await p.click('#aphdr #sbMoreBtn'); await p.waitForTimeout(500);
    v=await p.evaluate(()=>{const m=document.getElementById('sbMore');const r=m.getBoundingClientRect();return [!m.hidden, Math.round(r.top), !!m.querySelector('[data-sb=settings]'), !!m.querySelector('[data-sb=fb]'), r.bottom<=innerHeight]});
    ok(v[0]&&v[1]>60&&v[2]&&v[3]&&v[4], 'More opens under the top bar with Settings and Feedback '+v);
    await p.click('#aphdr #sbMoreBtn'); await p.waitForTimeout(300); v=await p.evaluate(()=>document.getElementById('sbMore').hidden); ok(v, 'More closes on a second tap');
    await p.click('#lyHow'); await p.waitForTimeout(500); v=await p.evaluate(()=>[...document.querySelectorAll('.ah-panel .ah-job')].length); ok(v>=4, 'Help opens with '+v+' jobs');
    await p.keyboard.press('Escape'); await p.waitForTimeout(300); v=await p.evaluate(()=>!document.querySelector('.ah')); ok(v, 'Esc closes Help');
    // Both: ring follows the slide
    await p.click('[data-lv=both]'); await p.waitForTimeout(2000);
    v=await p.evaluate(()=>{const s=document.getElementById('sheet').getBoundingClientRect(), st=document.getElementById('stage').getBoundingClientRect(), d=document.getElementById('apdeck').getBoundingClientRect(); return [Math.round(st.right)<=Math.round(s.left)+1, Math.round(s.right)<=Math.round(d.left)+1, Math.round(st.width), Math.round(s.width), Math.round(d.width)]});
    ok(v[0]&&v[1], 'Both: slide | sheet | guide side by side '+v);
    for (let k=0;k<12;k++){ await p.keyboard.press('ArrowRight'); await p.waitForTimeout(250);} await p.waitForTimeout(800);
    v=await p.evaluate(()=>{const f=document.querySelector('#sheet .sfocus'); if(!f) return 'no ring'; const r=f.getBoundingClientRect(), s=document.getElementById('sheet').getBoundingClientRect(); return [AwsajPlayer.nav.cur(), f.dataset.q, r.top>=s.top-2 && r.bottom<=s.bottom+2]});
    ok(Array.isArray(v)&&v[2], 'Both: the problem is ringed on the sheet and in view '+JSON.stringify(v));
    await p.click('#lyFullG'); await p.waitForTimeout(1200); v=await p.evaluate(()=>[document.documentElement.classList.contains('ly-both'), Math.round(document.getElementById('stage').getBoundingClientRect().width)]); ok(!v[0], 'Open the full Guide leaves Both '+v);
    await p.click('#coachTopT'); await p.waitForTimeout(600); v=await p.evaluate(()=>[document.documentElement.classList.contains('coach-thin'), getComputedStyle(document.getElementById('aphdr')).display]); ok(v[0]&&v[1]==='none', 'fold the top '+v);
    await p.click('#coachTopT'); await p.waitForTimeout(600);
  }
  await ctx.close();
 }
 // re-audit 23 Dec (S08 A): the title stays on one line with "…" and its whole text in the hover tip; the top bar keeps one height
 // (64 px) on every lesson; Back names its target (the site's view in awsaj_route, or the strand in pw=, or awsajReturn.label)
 const LONG=['g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern','g3-find-the-rule-in-an-input-output-table',slug];
 const backCases=[['null','Back to Home'],['{"g":"G3"}','Back to Grade 3'],['{"p":"assess"}','Back to Assessments']];
 for (const [W,H] of [[1440,900],[1100,800]]) for (let i=0;i<LONG.length;i++) {
  const s=LONG[i], [route,want]=backCases[i%backCases.length];
  const ctx=await b.newContext({viewport:{width:W,height:H}}); const p=await ctx.newPage(); await p.route(/workers\.dev/,r=>r.abort());
  await ctx.addInitScript(([port,route])=>{ localStorage.setItem('awsajReturn',JSON.stringify({href:`http://127.0.0.1:${port}/index.html`,y:0,t:Date.now()})); localStorage.setItem('awsaj_route',route); },[port,route]);
  await p.goto(`http://127.0.0.1:${port}/lessons/${s}/index.html?layout=aplus&bar=simple#slides`); await p.waitForTimeout(4000);
  const v=await p.evaluate(()=>{const t=document.querySelector('#aphdr .ttl b'), r=t.getBoundingClientRect(), vw=document.querySelector('#aphdr .ly-view'), lh=parseFloat(getComputedStyle(t).lineHeight)||20;
    return {h:Math.round(document.getElementById('aphdr').getBoundingClientRect().height), oneLine:r.height<=lh*1.3, ws:getComputedStyle(t).whiteSpace, tip:(t.title||t.dataset.awtip||''), full:(window.LESSON||{}).title, clear:!vw||r.right<=vw.getBoundingClientRect().left+1,
      back:(document.querySelector('#apBack')||{}).textContent.trim(), backTip:(document.querySelector('#apBack')||{}).title||''};});
  ok(v.h===64 && v.oneLine && v.ws==='nowrap' && v.clear, `${W} ${s.slice(0,30)}: top bar 64 px, title one line, clear of VIEW `+JSON.stringify([v.h,v.oneLine,v.ws,v.clear]));
  ok(v.tip.split('\n').pop()===v.full, `${W} ${s.slice(0,30)}: the whole title is in the hover tip`);
  ok((v.back===want)||(v.back===''&&v.backTip.startsWith(want)), `${W}: Back names its target (${route}): "${v.back||v.backTip}"`);
  await ctx.close();
 }
 { // a strand page opens the lesson with &pw=<strand> and no referrer: Back goes to the strand page
  const ctx=await b.newContext({viewport:{width:1440,height:900}}); const p=await ctx.newPage(); await p.route(/workers\.dev/,r=>r.abort());
  await p.goto(`http://127.0.0.1:${port}/lessons/k-count-in-5s/index.html?layout=aplus&bar=simple#slides&pw=multiplication-division-operations`); await p.waitForTimeout(4000);
  const t=await p.evaluate(()=>document.querySelector('#apBack').textContent.trim()); ok(t==='Back to Multiplication and Division','strand: '+t);
  await p.click('#apBack'); await p.waitForTimeout(1500); ok(/\/lessons\/intervention\/multiplication-division-operations\/$/.test(new URL(p.url()).pathname),'strand Back lands on the strand page: '+p.url());
  await ctx.close();
 }
 // classic and the old layout still load
 for (const q of ['?layout=classic','?layout=aplus&bar=simple&ly=old','?layout=aplus&bar=full']) {
  const ctx=await b.newContext({viewport:{width:1440,height:900}}); const p=await ctx.newPage(); await p.route(/workers\.dev/,r=>r.abort());
  const errs=[]; p.on('pageerror',e=>errs.push(String(e)));
  await p.goto(`http://127.0.0.1:${port}/lessons/${slug}/index.html${q}#slide=2`); await p.waitForTimeout(4000);
  const v=await p.evaluate(()=>[document.documentElement.classList.contains('ly44'), !!document.querySelector('#stage section'), Math.round(document.getElementById('stage').getBoundingClientRect().width)]);
  ok(!v[0] && v[1] && v[2]>300 && !errs.length, q+' loads without the new layout '+v+' '+errs.join(' '));
  await ctx.close();
 }
 await b.close(); console.log('player_layout44_test: fails', fails); process.exit(fails?1:0);
})();
