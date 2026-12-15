const DOMS=[
 {c:'D1',k:'OA',n:'Operations & Algebraic Thinking',w:'W01 to W07',l:33,u:[['Multiplication and Division A','W01-W06'],['Multiplication and Division B','W06-W07']]},
 {c:'D2',k:'NF',n:'Number & Operations: Fractions',w:'W08 to W10',l:13,u:[['Fractions','W08-W10']]},
 {c:'D3',k:'NBT',n:'Number & Operations in Base Ten',w:'W10 to W17',l:17,now:1,u:[['Place Value','W10-W12'],['Addition and Subtraction','W13-W16',1],['Multiplication and Division B','W16-W17']]},
 {c:'D4',k:'MD',n:'Measurement & Data',w:'W18 to W27',l:38,u:[['Area','W18'],['Length and Perimeter','W19-W23'],['Time','W23-W26'],['Statistics','W26-W27']]},
 {c:'D5',k:'G',n:'Geometry',w:'W28 to W29',l:7,u:[['Shape','W28']]},
 {c:'D6',k:'OA',n:'Operations and Algebra',w:'W29 to W30',l:4,u:[['Operations and Algebra','W29-W30']]},
 {c:'E',k:'E',n:'Enrichment lessons',w:'W30 to W38',l:36,u:[['After the spring MAP window','W30-W38']]}];
const DC={OA:'#F2A99F',NF:'#DDB9D6',NBT:'#B9D2AE',MD:'#AFC4E0',G:'#C4BCE6',E:'#E9E2D3'};
const DCSS=`<style>
.dgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}.dcard{border-radius:14px;padding:14px 16px;border:1px solid rgba(0,0,0,.12);position:relative;min-height:170px}
.dcard .cd{font:700 12px var(--f-mono);letter-spacing:.08em;background:rgba(255,255,255,.65);border-radius:5px;padding:2px 6px}.dcard h4{margin:8px 0 2px;font:700 19px/1.2 var(--f-body)}
.dcard .wks{font-size:13.5px;color:var(--ink-2)}.dcard ul{list-style:none;margin:8px 0 0;padding:0;display:grid;gap:4px}.dcard li{background:rgba(255,255,255,.6);border-radius:7px;padding:4px 8px;font-size:13.5px;font-weight:600;display:flex;justify-content:space-between;gap:6px}
.dcard li small{font:600 11px var(--f-mono);color:var(--ink-3);white-space:nowrap}.dcard li.nw{background:var(--gold)}.dcard.on{outline:3px solid var(--ink)}.dcard .tw2{position:absolute;right:12px;top:12px;background:var(--gold);border:1px solid #C9A040;border-radius:6px;font-size:12px;font-weight:800;padding:2px 7px}
.dhint{font-size:14px;color:var(--ink-2);margin:8px 0 4px}
.cbar{display:flex;align-items:center;gap:12px;border-radius:12px;padding:12px 16px;margin:10px 0;border:1px solid rgba(0,0,0,.12);font-weight:700;font-size:18px}.cbar .ar{font-size:16px}.cbar small{font-weight:500;font-size:14px;color:var(--ink-2)}.cbar .cd{font:700 12px var(--f-mono);background:rgba(255,255,255,.65);border-radius:5px;padding:2px 6px}
.ubar{display:flex;align-items:center;gap:10px;background:#fff;border:1px solid var(--line);border-left:5px solid #2E7D32;border-radius:12px;padding:10px 14px;margin:10px 0;font-weight:700;font-size:17px}.ubar small{font-weight:500;font-size:14px;color:var(--ink-2)}.ubar .tw{margin:0}
.oc{display:flex;gap:8px;margin:12px 0 0}.oc span{border:1.5px solid var(--line-2);background:#fff;border-radius:10px;padding:7px 12px;font-weight:700;font-size:14px}
</style>`;
function head2(){return `
<div class="top"><span class="logo">A</span><b style="font-size:19px">Awsaj Math</b><span class="pill dk">My Teaching</span><span class="gl">Grades</span>${['PK4','K','1','2','3','4','5'].map((g,i)=>`<span class="gr g${i}${g==='3'?' on':''}">${g}</span>`).join('')}</div>
<div class="band"><div class="big">3</div><div><div style="font:600 30px var(--f-body)">Grade 3</div><div style="opacity:.85">Lessons this year = 155</div></div>
<div class="tabs"><span class="on">Lessons</span><span>Overview</span><span>Standards</span><span>Units</span><span>Assessments</span></div></div>
<div class="wrap"><div class=dhint>Tap a domain or a unit to jump down to its weeks.</div><div class=dgrid>${DOMS.map(d=>`<div class="dcard${d.now?' on':''}" style="background:${DC[d.k]}">${d.now?'<span class=tw2>This week</span>':''}<span class=cd>${d.c}${d.k!=='E'?' · '+d.k:''}</span><h4>${d.n}</h4><div class=wks>${d.w} · ${d.l} lessons</div><ul>${d.u.map(u=>`<li class="${u[2]?'nw':''}">${u[0]}<small>${u[1]}</small></li>`).join('')}</ul></div>`).join('')}</div>
<div class=oc><span>⌄ Open all</span><span>⌃ Close all</span></div>`;}
function dbar(d,open){return `<div class=cbar style="background:${DC[d.k]}"><span class=ar>${open?'▾':'▸'}</span><span class=cd>${d.c}</span>${d.n}<small>${d.w} · ${d.u.length} unit${d.u.length>1?'s':''} · ${d.l} lessons</small></div>`;}
function ubar(n,t,sub,open,now){return `<div class=ubar><span>${open?'▾':'▸'}</span><span class=mono style="color:#2E7D32">UNIT ${n} OF 3</span>${t}<small>${sub}</small>${now?'<span class=tw>This week</span>':''}</div>`;}
// page: D1,D2 closed; D3 open with pacing tabs, unit 1 open (W10-W12), units 2,3 closed; D4.. closed
function page(rowFn,extraTop,weekSide){let h=head2();
 h+=dbar(DOMS[0])+dbar(DOMS[1])+dbar(DOMS[2],1)+`<div style="margin-left:22px">`+`<div class=ptabs><span class=on>Standard pacing · 17 lessons</span><span>Priority pacing · 14</span><span>Essential pacing · 16</span>${extraTop||''}</div>`;
 h+=`<div class=prints><span class=mono style="align-self:center;color:var(--ink-3)">PRINT</span><span class=pr>↓ YEAR AT A GLANCE</span><span class=pr>↓ WEEKLY PACING GUIDE</span><span class=pr>↓ HANDBOOK</span><span class=pr>↓ PACING WORKBOOK</span></div>`;
 h+=`<div class=exam>★ W10 starts with the last D2 Fractions lessons and the D2 domain exam <span>Exam · Key</span></div>`;
 h+=ubar(1,'Place Value','3 lessons · W10 to W12 · Pre and post-assessment',1);
 for(const w of W){h+=`<div class=wk${weekSide?' style="grid-template-columns:190px 1fr"':''}><div class=wl><div class=w>${w.w}</div><div class=d><b>${w.date}</b>${weekSide?' · ':'<br>'}${w.wk}</div>${weekSide?weekSide(w):''}</div><div>`+w.S.map(l=>rowFn(l,w)).join('')+`</div></div>`;}
 h+=ubar(2,'Addition and Subtraction','5 lessons · W13 to W16',0,1)+ubar(3,'Multiplication and Division B','3 lessons here · W16 to W17',0)+`</div>`;
 h+=dbar(DOMS[3])+dbar(DOMS[4])+dbar(DOMS[5])+dbar(DOMS[6]);return h+'</div>';}
