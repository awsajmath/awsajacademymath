const META={
 'Round to the nearest 10':{s:'S14',pw:1,paths:'SPE'},
 'Multiply by 1 and 0':{s:'S11',paths:'S'},
 'Round to the nearest 100':{s:'S15',pw:1,paths:'SPE'},
 'Multiply three numbers':{s:'S13',paths:'S'},
 'Correspondence problems':{s:'S14',paths:'SP',codes:'3.OA.A.3 · 3.OA.D.8'},
 'Round to the nearest 10, 100 or 1,000':{s:'S17',pw:1,above:'4.NBT.A.3',paths:'SPE'}};
const XCSS=`<style>
.tg{display:inline-flex;align-items:center;gap:4px;font:700 11px var(--f-mono);letter-spacing:.05em;border-radius:5px;padding:2px 6px;margin-right:4px;vertical-align:middle}
.t-rd{background:#2E7D32;color:#fff}.t-st{border:1px solid var(--line-2);color:var(--ink-3)}.t-pw{background:#F6C96A;color:#5A3D00}.t-ab{background:#EFE3FA;color:#6A1B9A}.t-cc{border:1px solid var(--line-2);background:#fff;color:var(--ink-2)}
.clip{border:1.5px solid #1565C0;background:#E8F0FB;color:#1565C0;border-radius:10px;padding:9px 11px;font-weight:700;white-space:nowrap}.clip.on{background:#1565C0;color:#fff}
.paths{display:inline-flex;gap:3px;margin-right:6px;vertical-align:middle}.paths i{font:800 11px var(--f-mono);font-style:normal;width:20px;height:20px;display:grid;place-items:center;border-radius:5px;border:1px solid var(--line-2);color:#C8BFB0}
.paths i.S{background:#1565C0;color:#fff;border-color:#1565C0}.paths i.P{background:#0F7B74;color:#fff;border-color:#0F7B74}.paths i.E{background:#6A1B9A;color:#fff;border-color:#6A1B9A}
.exam{background:#B3261E;color:#fff;border-radius:12px;padding:12px 16px;font-weight:700;margin:8px 0;display:flex;justify-content:space-between;align-items:center}.exam span{background:#fff;color:#B3261E;border-radius:8px;padding:5px 10px;font-size:14px}
.res{margin:-8px 0 8px 18px;background:#fff;border:1.5px solid #1565C0;border-top:0;border-radius:0 0 12px 12px;padding:12px 16px;display:grid;grid-template-columns:1.25fr 1fr;gap:14px}
.res h5{margin:0 0 6px;font:700 11.5px var(--f-mono);letter-spacing:.1em}.rg{margin-bottom:8px}.rg .l{font:700 10.5px var(--f-mono);letter-spacing:.12em;margin-bottom:4px}.rg span{display:inline-block;border:1px solid var(--line-2);border-radius:6px;padding:4px 8px;font:600 12px var(--f-mono);margin:0 4px 4px 0}
.rg span.st{background:#1565C0;color:#fff;border-color:#1565C0}.ixl{background:#E7F6EC!important;border-color:#56B97A!important;color:#0E5C2F}.mw{background:#2E7D32!important;color:#fff;border-color:#1B5E20!important}
.ladd{display:grid;gap:6px}.ladd div{display:flex;align-items:center;gap:8px;background:#F4EFFA;border-radius:8px;padding:6px 8px;font-size:14px}.ladd .cc{width:26px;height:26px;font-size:12px;flex:none}.ladd u{text-decoration:none;margin-left:auto;background:var(--ink);color:#fff;border-radius:6px;padding:2px 7px;font-size:12px;font-weight:700}
.jump{display:flex;gap:10px;align-items:center;margin:12px 0}.jb{background:var(--gold);border:2px solid var(--ink);border-radius:10px;padding:8px 14px;font-weight:800}
.wsum{font-size:13px;color:var(--ink-2);margin-top:6px;line-height:1.35;text-align:left;background:#fff;border:1px solid var(--line);border-radius:8px;padding:6px 8px}
.wsum b{display:block;font:700 10.5px var(--f-mono);letter-spacing:.08em;color:var(--ink-3)}
.row.stack{flex-direction:column;align-items:stretch}.row.stack .rr{justify-content:flex-start}.qtr{font:700 11px var(--f-mono);letter-spacing:.08em;color:var(--ink-3)}
</style>`;
function tags(l,showPaths){const m=META[l[0]]||{};return `${showPaths?`<span class=paths>${['S','P','E'].map(k=>`<i class="${m.paths&&m.paths.includes(k)?k:''}">${k}</i>`).join('')}</span>`:''}<span class="tg t-rd">▶ READY</span><span class="tg t-st">${m.s||''}</span>${m.pw?'<span class="tg t-pw">★ Power standard</span>':''}${m.above?`<span class="tg t-ab">● Above grade ${m.above}</span>`:''}`;}
function row3(l,o){o=o||{};const m=META[l[0]]||{};
 return `<div class="row${l[3]?' rev':''}${o.stack?' stack':''}"><div style="min-width:0"><div style="margin-bottom:4px">${tags(l,o.paths)}</div><b>${l[0]}</b><div class="u">${l[3]?'<span class="rv">Review</span> '+l[1]:'<span class="ug">'+l[1]+'</span>'} · ${m.codes||l[2]}</div></div>
 <div class=rr>${btns()}<span class="clip${o.open?' on':''}">📎 More resources</span>${o.noChain?'':chain(l[4],0,o.tip)}</div></div>`+(o.open?resPanel(l):'');}
function resPanel(l){return `<div class=res><div><h5 style="color:#1565C0">📎 MORE RESOURCES · SAME AS THE RESOURCES BUTTON IN THE LESSON PLAYER</h5>
<div class=rg><div class=l style="color:#1565C0">TEACH THE LESSON</div><span>▶ Video</span><span class=st>★ Guide</span><span>Slides</span><span>PPT</span><span>Lesson</span></div>
<div class=rg><div class=l style="color:#00838F">PUPIL PRACTICE</div><span>Sheet</span><span>Display</span><span>Answers</span><span>T/F</span></div>
<div class=rg><div class=l style="color:#6A1B9A">ASSISTANT PRE-TEACH</div><span>Pre-teach</span><span>IA sheet</span><span>IA answers</span></div>
<div class=rg><div class=l style="color:#2E7D32">MORE PRACTICE</div><span>Twinkl search</span></div><div class=rg><div class=l style="color:#2E7D32">MATHWORKSHEETS4KIDS</div><span class=mw>Match to the Nearest Ten and Hundred</span><span class=mw>Round using Number Line</span><span class=mw>Round Up Round Down</span><span>+ 3 more</span></div><div class=rg><div class=l style="color:#0E7A3E">IXL</div><span class=ixl>IXL · Round to the nearest ten or hundred</span><span class=ixl>IXL · Round to the nearest ten or hundred in a table</span></div><div class=rg><div class=l style="color:#8A7F6D">FOR ME</div><span>PD videos</span><span>Standards</span></div></div>
<div><h5 style="color:#6A4C93">SUPPORT LESSONS · SAME SKILL DOWN TO PK</h5><div class=ladd>${CH[l[4]].map(([g,t])=>`<div><span class="cc ${GC[g]}">${GL[g]}</span>${t}<u>▷ Slides</u></div>`).join('')}</div></div></div>`;}
