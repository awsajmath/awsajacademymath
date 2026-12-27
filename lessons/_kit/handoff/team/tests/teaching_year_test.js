// A whole school year in My Teaching with a teacher who does everything on its day (27 Dec, second check of the calendar fixes):
//   node teaching_year_test.js PORT [grade|iv|own]     (all three at the same time without a mode, about a minute)
// For every grade and pacing, an Intervention group beside each of them, and groups on the pathway itself, day by day: never
// "behind", no "lessons left" pop-up, no lesson on an assessment day, never two assessments on a day, none late or asked twice,
// a start assessment before the first lesson of a strand, and each domain's assessment asked. A lesson and an assessment may
// share a day only where a domain has more lessons and assessments than school days (6 days in the year, all pacings).
require('./teacher_view.js');
const { chromium } = require('playwright');
const PORT = process.argv[2] || 8200, SHARED = 6;
async function walk(mode) {
  const b = await chromium.launch(), c = await b.newContext(), errs = [];
  await c.addInitScript(own => { window.AWSAJ_TODAY = '2026-09-06'; if (own) localStorage.setItem('awsaj_setup_v2', JSON.stringify({ s1: 1, s2: 1, s4: 1, sched: 'pathway' })); }, mode === 'own');
  const p = await c.newPage(); p.setDefaultTimeout(0); p.on('pageerror', e => errs.push(String(e)));
  await p.goto('http://127.0.0.1:' + PORT + '/index.html'); await p.waitForFunction(() => window.AwsajProgressPage && window.AwsajTeaching && window.AwsajWhen && window.AwsajPath);
  const r=await p.evaluate(async(mode)=>{const D=await AwsajProgressPage.loadAll();if(window.AwsajNext)await AwsajNext.load('');const T=AwsajTeaching,W=AwsajWhen,out=[],cnt={};
 const days=[];for(let w=1;w<=39;w++)days.push(...W.daysOf('W'+String(w).padStart(2,'0')));
 const strandOf=L=>L.strand||((L.start||[]).map(i=>String(i.key)).find(k=>k.startsWith('strand:'))||'').slice(7);
 const run=(g0,label)=>{let g=Object.assign({id:'g',name:'T',color:'#E86A5C',grade:'',pace:'Standard',strand:'',start:'',follow:'',since:'2026-09-01',dom:'',marks:{},given:{},moved:{},keep:{},stop:{},ok:{}},g0);
  localStorage.setItem('awsaj_my_teaching_v1',JSON.stringify({v:1,name:'T',grades:['G4'],groups:[g]}));T.store.reload&&T.store.reload();window.dispatchEvent(new StorageEvent('storage',{key:'awsaj_my_teaching_v1'}));
  const get=()=>T.store.get().groups[0];const seen={},formA={},taught={};const bad=(d,m)=>{const k=m.split(':')[0];cnt[k]=(cnt[k]||0)+1;out.push(label+' '+d+' '+m)};
  if(!get())return bad('','nostore: ');T.store.patch(get().id,g);let nL=0,lastC='';
  for(const d of days){window.AWSAJ_TODAY=d;let v=T.view(get(),D);
   if(v.ended){bad(d,'stop: popup '+v.ended.name+' left');T.store.flag(get().id,'stop',v.ended.id,true);v=T.view(get(),D)}
   if(v.next){const s=strandOf(v.next),ok=Object.assign({},get().ok);ok[v.next.id]=1;T.store.patch(get().id,v.iv?{path:'iv',strand:s||get().strand,start:get().start,follow:get().follow,ok,dom:''}:{ok,dom:''});v=T.view(get(),D);if(v.next)bad(d,'next again: '+v.next.name)}
   const ns=window.AwsajNext&&AwsajNext.stepOf(AwsajNext.groupNow(get().id));   // the one next step asks for the start grade: choose it
   if(ns&&ns.kind==='place'){T.store.patch(get().id,{strand:ns.strand,start:get().start,dom:'',ok:Object.assign({},get().ok,{[ns.block_id]:1})});v=T.view(get(),D)}
   if(ns&&ns.kind==='check'){T.store.patch(get().id,{given:Object.assign({},get().given,{[ns.key]:'g'})});v=T.view(get(),D)}   // a step check shares the day
   const A=T.assess(v,D),P=T.plan(v);const q=P.on[d],req=A.all.filter(x=>x.req&&!x.state&&x.date<=d&&x.date>='2026-09-01');
   if(v.behind)bad(d,'behind: '+v.behind+' '+v.C.name);
   if(q&&!(v.share||{})[d]&&req.some(x=>x.date===d))bad(d,'lesson on test day: '+q.x.title);
   if(req.filter(x=>x.date===d).length>1)bad(d,'two tests: '+req.filter(x=>x.date===d).map(x=>x.name).join(' + '));
   req.forEach(x=>{if(x.date<d)bad(d,'late: '+x.name+' due '+x.date+' in '+v.C.name);const sl=(x.key.split(':')[1]);
    if(x.kind==='strand'){if(taught[sl+v.C.id]&&v.iv)bad(d,'formA after lesson: '+x.name);formA[sl]=d}
    if(x.kind==='strand2'&&v.iv&&!formA[sl])bad(d,'retest without start: '+x.name);
    if(x.kind==='strand2'&&v.iv&&!taught[sl])bad(d,'retest no lessons: '+x.name);
    if(seen[x.key])bad(d,'asked twice: '+x.name);seen[x.key]=d;T.store.patch(get().id,{given:Object.assign({},get().given,{[x.key]:'g'})})});
   if(q&&(v.share||{})[d])bad(d,'shared day: '+q.x.title+' + '+(T.dayTest(v,d)||{}).name);if(q){nL++;if(v.iv){if(!formA[get().strand])bad(d,'lesson without start test: '+get().strand);taught[get().strand]=taught[get().strand+v.C.id]=1}
     else{}
     T.store.patch(get().id,{marks:Object.assign({},get().marks,{[q.key]:['t',d]})})}
   const pi=AwsajPath.info(get(),T.view(get(),D),T.assess(T.view(get(),D),D));if(/retest and the domain/.test(pi.next)&&T.assess(T.view(get(),D),D).all.every(x=>!x.req||x.state||x.prev))bad(d,'path text: '+pi.next);
  }
  const L=T.view(get(),D).lists.filter(x=>x.end&&x.end.length&&!x.own);const dg=Object.keys(seen).filter(k=>k.startsWith('exam')).length;if(mode!=='own'&&dg!==L.length)bad('','domain tests: '+dg+' of '+L.length+' '+L.filter(x=>!seen[x.end[0].key]).map(x=>x.name));
  out.push('# '+label+' lessons '+nL+' tests '+Object.keys(seen).length)};
 if(mode==='own')for(const s of ['geometry','fractions-decimals-percentages','counting-place-value','multiplication-division-operations','measurement'])run({path:'iv',strand:s,start:'G1',follow:'G4'},'own '+s);
 else for(const G of ['PK','K','G1','G2','G3','G4','G5'])for(const P of ['Standard','Priority','Essential']){if(mode==='grade')run({path:'grade',grade:G,pace:P},G+' '+P);else{window.AWSAJ_TODAY='2026-09-06';const L=T.view(Object.assign({id:'x',path:'grade',grade:G,pace:P,since:'2026-09-01',marks:{},given:{},moved:{},keep:{},stop:{},ok:{},dom:''}),D).lists[0];run({path:'iv',strand:strandOf(L)||'counting-place-value',start:'PK',follow:G,pace:P},'iv '+G+' '+P)}}
 return {out,cnt}},mode);
  await b.close();
  const share = r.cnt['shared day'] || 0, bad = r.out.filter(x => x[0] !== '#' && !/shared day:/.test(x)), n = r.out.filter(x => x[0] === '#').length;
  const ok = (t, y, more) => { console.log((y ? 'ok   ' : 'FAIL ') + mode + ': ' + t + (y || !more ? '' : '\n     ' + more)); return y ? 0 : 1; };
  return ok(n + ' calendars walked', n === (mode === 'own' ? 5 : 21)) + ok('nothing wrong on any day', !bad.length, bad.slice(0, 12).join('\n     ')) +
    ok('shared days: ' + share, share <= (mode === 'grade' ? SHARED : 0), r.out.filter(x => /shared day:/.test(x)).join('\n     ')) + ok('no page errors', !errs.length, errs[0]);
}
Promise.all((process.argv[3] ? [process.argv[3]] : ['grade', 'iv', 'own']).map(walk)).then(a => { const f = a.reduce((x, y) => x + y, 0); console.log(f ? f + ' FAILED' : 'all passed'); process.exit(f ? 1 : 0); });
