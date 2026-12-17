const ICON={sheet:'🗎',slides:'▷',print:'⎙',group:'👥',hw:'🗎'};
const CH={
 round:[['G2','Estimate on a number line to 1,000'],['G1','Estimate numbers on a number line'],['K','Estimate on a number line to 20'],['PK','Continue patterns beyond 10 (14-20)']],
 m10:[['G2','Multiplication - equal groups'],['G1','Multiplication sentences'],['K','Add equal groups'],['PK','Grouping']],
 m3:[['G2','Reasoning about multiplication'],['G1','Use arrays'],['K','Make arrays'],['PK','Grouping']],
 corr:[['G2','How many ways?'],['G1','Multiplication sentences'],['K','Add equal groups'],['PK','Grouping']]};
const GC={G2:'g3c',G1:'g2c',K:'g1c',PK:'g0c'};const GL={G2:'2',G1:'1',K:'K',PK:'P'};
function chain(k,small,tip){const c=CH[k];if(!c)return '';return `<div class="chn${small?' sm':''}"><span class=cl>Support</span>${c.map(([g,t],i)=>`<span class="cc ${GC[g]}">${GL[g]}${tip&&i===0?`<span class=tipx><b>BUILD THIS SKILL · LOWER GRADES</b>${c.map(([g2,t2])=>`<span><em class="cc ${GC[g2]}">${GL[g2]}</em>${t2} <u>▷ Slides</u></span>`).join('')}</span>`:''}</span>`).join('')}</div>`;}
const W=[
 {w:'W10',date:'Nov 15',wk:'Week 1 of 9',unit:{n:'Unit 1 of 3 starts',t:'Place Value',sub:'3 lessons · W10 to W12'},
  S:[['Round to the nearest 10','Unit: Place Value','3.NBT.A.1',0,'round']],
  P:[['Round to the nearest 10','Unit: Place Value','3.NBT.A.1',0,'round']],E:[['Round to the nearest 10','Unit: Place Value','3.NBT.A.1',0,'round']],
  before:'Last week of D2 Fractions: 3 lessons, then the D2 domain exam',
  sup:['PK4 · Build numbers beyond 10','KG · Groups of tens and ones','Gr.1 · Recognize tens and ones','Gr.2 · Hundreds','Gr.2 · Represent numbers to 1,000','Gr.2 · Hundreds, tens and ones']},
 {w:'W11',date:'Nov 22',wk:'Week 2 of 9',
  S:[['Multiply by 1 and 0','Review of Multiplication and Division B (W06)','3.OA.B.5',1,'m10'],['Round to the nearest 100','Unit: Place Value','3.NBT.A.1',0,'round']],
  P:[['Round to the nearest 100','Unit: Place Value','3.NBT.A.1',0,'round']],E:[['Round to the nearest 100','Unit: Place Value','3.NBT.A.1',0,'round']],
  supN:{S:3,P:4,E:4},
  sup:['KG · 1 more and 1 less','Gr.1 · Partition numbers to 100','Gr.1 · 10 more, 10 less','Gr.2 · Partition numbers to 1,000','Gr.2 · Find 1, 10 or 100 more or less','Gr.2 · Number line to 1,000']},
 {w:'W12',date:'Nov 29',wk:'Week 3 of 9',
  S:[['Multiply three numbers','Review of Multiplication and Division A (W01)','3.OA.B.5',1,'m3'],['Correspondence problems','Review of Multiplication and Division B (W06)','3.OA.A.3',1,'corr'],['Round to the nearest 10, 100 or 1,000','Unit: Place Value','3.NBT.A.1',0,'round']],
  P:[['Correspondence problems','Review of Multiplication and Division B (W06)','3.OA.A.3',1,'corr'],['Round to the nearest 10, 100 or 1,000','Unit: Place Value','3.NBT.A.1',0,'round']],
  E:[['Round to the nearest 10, 100 or 1,000','Unit: Place Value','3.NBT.A.1',0,'round']],
  supN:{S:1,P:2,E:3},
  sup:['KG · The number line to 100','Gr.1 · 10s on the number line to 100','Gr.1 · Estimate numbers on a number line','Gr.2 · Number line to 1,000','Gr.2 · Estimate on a number line to 1,000','Gr.2 · Count in 50s']}];
function btns(small){const b=[['sheet','Sheet'],['slides','Slides',1],['print','Print'],['group','Group'],['hw','HW']];
 return '<div class="bt">'+b.map(([i,l,d])=>`<span class="b${d?' dk':''}${small?' sm':''}">${ICON[i]} ${l}</span>`).join('')+'</div>';}
function row(l,small,tip){return `<div class="row${l[3]?' rev':''}"><div style="min-width:0"><b>${l[0]}</b><div class="u">${l[3]?'<span class="rv">Review</span> '+l[1]:'<span class="ug">'+l[1]+'</span>'} · ${l[2]}</div></div><div class=rr>${btns(small)}${chain(l[4],0,tip)}</div></div>`;}
function sup(w,n){return `<div class="sup"><div class="sh">SUPPORT BLOCK${n?' · '+n:''} · PICK ONE OF THESE LOWER-GRADE LESSONS</div><div class="chips">${w.sup.map(s=>`<span class="ch">${s} ▶</span>`).join('')}</div></div>`;}
function head(tabsNote){return `
<div class="top"><span class="logo">A</span><b style="font-size:19px">Awsaj Math</b><span class="pill dk">My Teaching</span><span class="gl">Grades</span>${['PK4','K','1','2','3','4','5'].map((g,i)=>`<span class="gr g${i}${g==='3'?' on':''}">${g}</span>`).join('')}</div>
<div class="band"><div class="big">3</div><div><div style="font:600 30px var(--f-body)">Grade 3</div><div style="opacity:.85">Lessons this year = 155</div></div>
<div class="tabs"><span class="on">Lessons</span><span>Overview</span><span>Standards</span><span>Units</span><span>Assessments</span>${tabsNote||''}</div></div>
<div class="wrap"><div class="dchips">${[['D1','Operations & Algebraic Thinking'],['D2','Number & Operations: Fractions'],['D3','Number & Operations in Base Ten',1],['D4','Measurement & Data'],['D5','Geometry'],['D6','Operations and Algebra'],['E','Enrichment lessons']].map(([c,t,on])=>`<span class="dc${on?' on':''}"><i>${c}</i>${t}${on?' <em>This week</em>':''}</span>`).join('')}</div>
<div class="dband"><div class="mono">DOMAIN 3 OF 6 · COMMON CORE DOMAIN</div><b>Number & Operations in Base Ten</b> <span>W10 to W17 · 3 units · 17 lessons</span></div>`;}
const CSS=`<style>
body{margin:0;width:1300px}.mono{font-family:var(--f-mono);letter-spacing:.1em;font-size:12px;font-weight:700}
.top{display:flex;align-items:center;gap:10px;padding:12px 24px;background:#fff;border-bottom:1px solid var(--line)}
.logo{background:var(--ink);color:var(--gold);font-weight:800;width:30px;height:30px;display:grid;place-items:center;border-radius:6px}
.pill{border:2px solid var(--ink);border-radius:10px;padding:8px 14px;font-weight:700}.pill.dk{background:var(--ink);color:#fff}
.gl{margin-left:12px;color:var(--ink-2)}.gr{width:44px;height:44px;display:grid;place-items:center;border-radius:9px;font-weight:800;border:1px solid rgba(0,0,0,.15)}
.g0{background:var(--pk)}.g1{background:var(--k)}.g2{background:var(--g1);color:#fff}.g3{background:var(--g2)}.g4{background:var(--g3);color:#fff}.g5{background:var(--g4);color:#fff}.g6{background:var(--g5);color:#fff}.gr.on{outline:3px solid var(--ink)}
.band{background:var(--g3);color:#fff;padding:20px 36px 0;display:grid;grid-template-columns:80px 1fr;gap:10px}.big{font:800 72px/1 var(--f-body)}
.tabs{grid-column:1/3;display:flex;gap:34px;padding-top:14px;font-size:17px;align-items:center}.tabs span{padding:10px 0;opacity:.85}.tabs .on{opacity:1;font-weight:700;border-bottom:3px solid #fff}
.wrap{padding:18px 40px 30px}.dchips{display:flex;flex-wrap:wrap;gap:8px}.dc{background:#fff;border:1px solid var(--line-2);border-radius:10px;padding:10px 14px;font-weight:600}
.dc i{font-style:normal;background:var(--g3);color:#fff;font:700 12px var(--f-mono);padding:2px 6px;border-radius:4px;margin-right:8px}.dc.on{border:2px solid var(--ink)}.dc em{font-style:normal;background:var(--gold);font-size:12px;padding:2px 6px;border-radius:5px}
.dband{background:#B9D2AE;border-radius:12px;padding:14px 18px;margin:14px 0}.dband b{font-size:24px}.dband span{color:var(--ink-2);margin-left:8px}
.ptabs{display:flex;gap:6px;border-bottom:3px solid #0F7B74;margin-top:4px}.ptabs span{padding:12px 18px;border:2px solid #0F7B74;border-bottom:0;border-radius:10px 10px 0 0;color:#0F7B74;font-weight:700}.ptabs .on{background:#0F7B74;color:#fff}
.row{display:flex;justify-content:space-between;align-items:center;gap:14px;background:#fff;border:1px solid var(--line);border-left:5px solid #2E7D32;border-radius:12px;padding:12px 14px;margin:8px 0}
.row.rev{border-left:5px dashed #6B6158;background:#FDFBF6}.row b{font-size:17px}.u{font-size:13.5px;color:var(--ink-2);margin-top:3px}.ug{color:#2E7D32;font-weight:700}
.rv{border:1.5px dashed var(--ink-3);border-radius:8px;padding:0 6px;font-weight:700}
.bt{display:flex;gap:8px}.b{border:1.5px solid var(--line-2);border-radius:10px;padding:9px 13px;font-weight:600;white-space:nowrap;background:#fff}.b.dk{background:var(--ink);color:#fff;border-color:var(--ink)}
.b.sm{padding:5px 8px;font-size:13px}
.sup{background:#FFE6EF;border:1.5px dashed #D9467A;border-radius:12px;padding:10px 14px;margin:8px 0 4px}.sh{font:700 12px var(--f-mono);letter-spacing:.1em;color:#C2185B}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}.ch{font:600 12.5px var(--f-mono);background:#9AB88B;color:#0F1C10;border-radius:6px;padding:5px 8px}
.wk{display:grid;grid-template-columns:120px 1fr;gap:16px;margin-top:16px}.wl{text-align:center}.wl .w{border:2px solid var(--ink);border-radius:10px;font:800 22px var(--f-mono);padding:6px 0;background:#fff}
.wl .d{font-size:13px;color:var(--ink-2);margin-top:5px}.now .w{background:var(--gold)}.tw{display:inline-block;background:var(--gold);border-radius:6px;font-size:12px;font-weight:700;padding:2px 6px;margin-top:4px}
.unit{background:#E8F2EB;border:1px solid #B4D3C1;border-top:5px solid #2E7D32;border-radius:12px;padding:12px 16px;margin:8px 0}.unit .mono{color:#2E7D32}.unit b{font-size:24px}
.prints{display:flex;gap:10px;flex-wrap:wrap;margin:12px 0}.pr{border:1px solid var(--line-2);background:#fff;border-radius:8px;padding:7px 10px;font:600 12px var(--f-mono);letter-spacing:.06em}
.rr{display:flex;gap:12px;align-items:center}.chn{display:flex;align-items:center;gap:4px;border-left:2px solid var(--line-2);padding-left:10px}.cl{font:700 10.5px var(--f-mono);letter-spacing:.08em;color:var(--ink-3);writing-mode:vertical-rl;transform:rotate(180deg)}
.cc{position:relative;width:34px;height:40px;border-radius:8px;display:grid;place-items:center;font:800 16px var(--f-body);border:1px solid rgba(0,0,0,.18)}.chn.sm .cc{width:28px;height:28px;font-size:13px}.chn.sm .cl{writing-mode:horizontal-tb;transform:none}
.g3c{background:var(--g2)}.g2c{background:var(--g1);color:#fff}.g1c{background:var(--k)}.g0c{background:var(--pk)}
.tipx{position:absolute;right:-8px;top:48px;z-index:5;width:400px;background:#1b1b1f;color:#fff;border-radius:10px;padding:12px 14px;display:grid;gap:8px;font:500 14px var(--f-body);text-align:left;box-shadow:0 10px 30px rgba(0,0,0,.3)}
.tipx b{font:700 11px var(--f-mono);letter-spacing:.1em;color:#ffd54f}.tipx span{display:flex;align-items:center;gap:8px}.tipx em{font-style:normal;width:26px;height:26px;font-size:13px;flex:none}.tipx u{text-decoration:none;margin-left:auto;background:#fff;color:#1a1614;border-radius:6px;padding:2px 7px;font-weight:700;font-size:12.5px;white-space:nowrap}
.b{padding:9px 11px}.note{background:#FFF4DC;border:1px solid #E8D2A8;border-radius:8px;padding:8px 12px;font-size:14px;color:#5A3D00;margin:6px 0}
</style>`;
