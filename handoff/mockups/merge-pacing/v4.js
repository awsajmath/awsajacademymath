const P={dots:'M6 6h.01M12 6h.01M18 6h.01M6 12h.01M12 12h.01M18 12h.01M6 18h.01M12 18h.01M18 18h.01',times:'M5 5l6 6M11 5l-6 6M14 15h7M17.5 12v.01M17.5 18v.01',algebra:'M8 21s-4-3-4-9 4-9 4-9M16 3s4 3 4 9-4 9-4 9M15 9l-6 6M9 9l6 6',bars:'M4 6h16v4H4zM4 14h7v4H4zM13 14h7v4h-7z',ruler:'M3 17L17 3l4 4L7 21zM7 13l2 2M10 10l2 2M13 7l2 2',shape:'M12 3l9 16H3z',chart:'M4 20V10M10 20V4M16 20v-7M2 20h20',clip:'M21.44 11.05l-9.19 9.19a6 6 0 0 1-8.49-8.49l8.57-8.57A4 4 0 1 1 18 8.84l-8.59 8.57a2 2 0 0 1-2.83-2.83l8.49-8.48',star:'M12 3l2.9 6 6.1.9-4.5 4.3 1.1 6.3L12 17.5 6.4 20.5l1.1-6.3L3 9.9 9.1 9z'};
const ic=(n,s=24)=>`<svg viewBox="0 0 24 24" width="${s}" height="${s}" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="${P[n]}"/></svg>`;
const DOM4=[
 {c:'D1',n:'Operations & Algebraic Thinking',i:'times',col:'#8B7FC0',w:'W01 to W07',l:33,u:[['Multiplication and Division A','W01-W06'],['Multiplication and Division B','W06-W07']]},
 {c:'D2',n:'Number & Operations: Fractions',i:'bars',col:'#F6C96A',w:'W08 to W10',l:13,u:[['Fractions','W08-W10']]},
 {c:'D3',n:'Number & Operations in Base Ten',i:'dots',col:'#7A9AC2',w:'W10 to W17',l:17,now:1,u:[['Place Value','W10-W12'],['Addition and Subtraction','W13-W16',1],['Multiplication and Division B','W16-W17']]},
 {c:'D4',n:'Measurement & Data',i:'ruler',col:'#9AB88B',w:'W18 to W27',l:38,u:[['Area','W18'],['Length and Perimeter','W19-W23'],['Time','W23-W26'],['Statistics','W26-W27']]},
 {c:'D5',n:'Geometry',i:'shape',col:'#E86A5C',w:'W28 to W29',l:7,u:[['Shape','W28']]},
 {c:'D6',n:'Operations and Algebra',i:'algebra',col:'#C291B8',w:'W29 to W30',l:4,u:[['Operations and Algebra','W29-W30']]},
 {c:'E',n:'Enrichment lessons',i:'chart',col:'#7FBFB4',w:'W30 to W38',l:36,u:[['After the spring MAP window','W30-W38']]}];
const V4CSS=`<style>
.dgrid4{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.tile{display:flex;flex-direction:column;gap:6px;padding:16px;border-radius:16px;border:1px solid rgba(26,22,20,.18);box-shadow:0 1px 2px rgba(26,22,20,.08);color:#1A1614;position:relative}
.tile b{font-size:19px;line-height:1.2}.tile .st{font-size:14.5px;opacity:.82}.tile.on{border:3px solid #1A1614}
.tile ul{list-style:none;margin:6px 0 0;padding:0;display:grid;gap:5px}.tile li{background:rgba(255,255,255,.55);border-radius:8px;padding:5px 9px;font-size:14px;font-weight:600;display:flex;justify-content:space-between;gap:8px}
.tile li small{font:600 11.5px var(--f-mono);opacity:.75;white-space:nowrap;align-self:center}.tile li.nw{background:#fff;box-shadow:inset 0 0 0 2px #1A1614}
.tile .twk{position:absolute;right:12px;top:12px;background:#fff;border:2px solid #1A1614;border-radius:7px;font-size:12px;font-weight:800;padding:2px 7px}
.tile .cd{font:700 12px var(--f-mono);letter-spacing:.06em;opacity:.8}
.dsh{display:flex;align-items:center;gap:12px;border-radius:16px;padding:12px 18px;margin:10px 0;color:#1A1614;font-weight:700;font-size:21px;border:1px solid rgba(26,22,20,.18)}.dsh small{font-weight:500;font-size:15px;opacity:.85}.dsh .chev{margin-left:auto;font-size:18px}
.ab{border-radius:12px;padding:12px 14px;margin:8px 0;border:1px solid}.ab .k{display:flex;align-items:center;gap:8px;font:700 12px var(--f-body);letter-spacing:.06em;text-transform:uppercase}
.ab .k i{font-style:normal;width:24px;height:24px;border-radius:50%;display:grid;place-items:center;color:#fff;font-weight:800;font-size:12px}.ab .t{font-weight:700;margin:4px 0 8px;font-size:16px}
.ab .bs{display:flex;gap:8px;flex-wrap:wrap}.ab .bs span{border-radius:9px;padding:8px 13px;font-weight:700;font-size:14px;border:1.5px solid}.ab .bs span.f{color:#fff}.ab .bs span.d{border-style:dashed}
.a-str{background:#F1ECFA;border-color:#CDBFEA}.a-str .k{color:#6A4C93}.a-str .k i{background:#6A4C93}.a-str .bs span{border-color:#6A4C93;color:#6A4C93}.a-str .bs span.f{background:#6A4C93}
.a-pre{background:#FBEFF5;border-color:#E8C3D6}.a-pre .k{color:#A23B72}.a-pre .k i{background:#A23B72}.a-pre .bs span{border-color:#A23B72;color:#A23B72}.a-pre .bs span.f{background:#A23B72}
.a-q{background:#FFF6DB;border-color:#E3C35F;display:flex;align-items:center;gap:12px}.a-q .k{color:#7A5A00}.a-q .k i{background:#1A1614}.a-q .bs{margin-left:auto}.a-q .bs span{border-color:#C9A040;color:#5A3D00;background:#fff}.a-q .bs span.f{background:#F6C96A;color:#1A1614}
.a-ex{background:#FCE9E7;border-color:#E7B2AC}.a-ex .k{color:#B3261E}.a-ex .k i{background:#B3261E}.a-ex .bs span{border-color:#B3261E;color:#B3261E}.a-ex .bs span.f{background:#B3261E}
.codes{font:600 12px var(--f-mono);color:var(--ink-2)}
</style>`;
function tiles(){return `<div class=dhint>Tap a domain or a unit to jump down to its weeks.</div><div class=dgrid4>${DOM4.map(d=>`<div class="tile${d.now?' on':''}" style="background:${d.col}">${d.now?'<span class=twk>This week</span>':''}${ic(d.i)}<span class=cd>${d.c}</span><b>${d.n}</b><span class=st>${d.w} · ${d.l} lessons</span><ul>${d.u.map(u=>`<li class="${u[2]?'nw':''}">${u[0]}<small>${u[1]}</small></li>`).join('')}</ul></div>`).join('')}</div>
<div class=oc><span>⌄ Open all</span><span>⌃ Close all</span></div>`;}
function sh(d,open){return `<div class=dsh style="background:${d.col}">${ic(d.i,22)}<span style="font:700 13px var(--f-mono);opacity:.8">${d.c}</span>${d.n}<small>${d.w} · ${d.u.length} unit${d.u.length>1?'s':''} · ${d.l} lessons</small><span class=chev>${open?'▾ Close':'▸ Open'}</span></div>`;}
function aStr(){return `<div class="ab a-str"><div class=k><i>1</i>Day 1 of the domain · strand assessments</div><div class=t>Strand assessment: Counting and Place Value · Strand assessment: Addition and Subtraction</div><div class=bs><span class=f>Form A</span><span class=f>Form B</span><span>Keys</span><span class=d>▶ Slides</span><span>Print</span></div></div>`;}
function aPre(u){return `<div class="ab a-pre"><div class=k><i>2</i>Day 2 · unit ${u} starts</div><div class=t>Unit pre-assessment: Place Value</div><div class=bs><span class=f>Unit pre-assessment</span><span class=d>▶ Slides</span><span>Key</span><span>Print</span></div></div>`;}
function aQ(w,codes){return `<div class="ab a-q"><div><div class=k><i>Q</i>End of the week · ${w}</div><div class=t style="margin:2px 0 0">Weekly quiz (Standard)</div><div class=codes>${codes}</div></div><div class=bs><span class=f>${w.replace('W','Week ')} quiz</span><span>Key</span><span>Print</span></div></div>`;}
function aPost(){return `<div class="ab a-pre"><div class=k><i>✓</i>Last day of unit 1 · W12</div><div class=t>Unit post-assessment: Place Value</div><div class=bs><span class=f>Unit post-assessment</span><span class=d>▶ Slides</span><span>Key</span><span>Print</span></div></div>`;}
function aEx(){return `<div class="ab a-ex"><div class=k><i>★</i>End of the domain · W18</div><div class=t>CCSS domain assessment: Number & Operations in Base Ten</div><div class=bs><span class=f>Domain assessment</span><span>Key</span><span>Print</span></div></div>`;}
function head4(){return `
<div class="top"><span class="logo">A</span><b style="font-size:19px">Awsaj Math</b><span class="pill dk">My Teaching</span><span class="gl">Grades</span>${['PK4','K','1','2','3','4','5'].map((g,i)=>`<span class="gr g${i}${g==='3'?' on':''}">${g}</span>`).join('')}</div>
<div class="band"><div class="big">3</div><div><div style="font:600 30px var(--f-body)">Grade 3</div><div style="opacity:.85">Lessons this year = 155</div></div>
<div class="tabs"><span class="on">Lessons</span><span>Overview</span><span>Standards</span><span>Units</span><span>Assessments</span></div></div><div class=wrap>`;}
