/* Number Fluency: teacher print templates (not built from picked skills).
   window.AwsajNFTemplates = { list, doc(id, opt) -> {html, pages}, open(id, opt), load() }
     rec40     answers only, 40 boxes in blocks A to D, a score for each block
     recfour   four boxes with work squares, 2 rounds
     recchain  3 chains, up to 10 steps, write the running total
     levelmap  every skill of one set of levels, a circle for each level (opt.grade, opt.index)
   opt.fonts = URL of the fonts folder. Nothing about students is stored: these are blank papers. */
(function () {
  'use strict';
  const HERE = (document.currentScript && document.currentScript.src) || '';
  const DIR = HERE ? HERE.slice(0, HERE.lastIndexOf('/') + 1) : '';
  let INDEX = null;
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const clean = s => esc(String(s).replace(/\s*[\u2014\u2013]\s*/g, ', ').replace(/\bGrades?\b/g, 'Level'));
  const BOLT = '<svg viewBox="0 0 24 24" width="100%" height="100%"><path d="M13.5 2 5 13.5h5.5L9.5 22 19 9.8h-5.6z" fill="#F6C96A"/></svg>';
  const R = (n, f) => Array.from({ length: n }, (_, i) => f(i)).join('');

  function load() {
    if (INDEX) return Promise.resolve(INDEX);
    return fetch(DIR + 'fluency/index.json').then(r => r.ok ? r.json() : null).catch(() => null).then(d => (INDEX = INDEX || d));
  }
  function indexNow() {   // the map needs the index now: use the cache, else read it at once
    if (INDEX) return INDEX;
    try { const x = new XMLHttpRequest(); x.open('GET', DIR + 'fluency/index.json', false); x.send(); if (x.status < 300) INDEX = JSON.parse(x.responseText); } catch (e) { /* no index */ }
    return INDEX;
  }

  /* ---- the parts every page shares, the look of nfprint.js */
  function head(o) {
    const score = o.total ? `<div class="bx"><span class="lb">Score</span><span class="sv"><u></u> / ${o.total}</span></div>` : '';
    const nd = o.teacher ? '<b class="fort">For the teacher</b><span class="dt">Class:</span><i class="ln" style="width:34mm"></i><span class="dt">Term:</span><i class="ln" style="width:30mm"></i>'
      : '<span>Name:</span><i class="ln" style="width:74mm"></i><span class="dt">Date:</span><i class="ln" style="width:30mm"></i>';
    return `<div class="top"><div class="nd">${nd}</div><div class="pg">${o.pg}</div></div>
<div class="head"><div class="hl"><div class="brand"><i class="mark">${BOLT}</i>Number Fluency${o.code ? `<span class="cd">Code ${o.code}</span>` : ''}</div>
<h1>${o.title}</h1><div class="tags">${o.tags.map(t => `<span class="tag${/^Levels? /.test(t) ? ' lv' : ''}">${t}</span>`).join('')}</div></div>${score}</div>
${o.fields ? '<div class="flds">Skill: <i class="ln" style="width:62mm"></i><span class="dt">Level:</span><i class="ln" style="width:18mm"></i></div>' : ''}
<div class="instr">${o.instr}</div>`;
  }
  const foot = o => `<div class="foot"><span>Number Fluency · ${o.foot || o.title}${o.code ? ' · code ' + o.code : ''}</span></div>`;
  const sheet = (o, body, cls) => `<section class="sheet${cls ? ' ' + cls : ''}">${head(o)}<div class="body">${body}</div>${foot(o)}</section>`;
  const TPL = { tags: ['Answers only', 'Works for any skill'], fields: true };

  /* ---- answer templates */
  const acell = n => `<div class="c a"><b class="n">${n}</b><i class="al"></i><i class="ck"></i></div>`;
  const band = (L, name, hint, of) => `<div class="band"><span class="L">${L}</span>${name}<span class="hint">${hint}</span><span class="ps"><u></u> / ${of}</span></div>`;
  function rec40() {
    const body = ['A', 'B', 'C', 'D'].map((b, k) => `<div class="sec">${band(b, 'Block ' + b, `Problems ${k * 10 + 1} to ${k * 10 + 10}`, 10)}<div class="g g5">${R(10, i => acell(k * 10 + i + 1))}</div></div>`).join('');
    return [sheet(Object.assign({ title: 'Answer sheet: 40', total: 40, code: 'T40', pg: 1, instr: 'The board shows 10 problems at a time. Find the same letter here.' }, TPL), body, 't40')];
  }
  function recfour() {
    const card = i => `<div class="card"><b class="n">${i}</b><div class="work"></div><div class="aw"><span>Answer</span><i class="ln"></i><i class="ck"></i></div></div>`;
    const body = [1, 2].map(r => `<div class="sec">${band(r, 'Round ' + r, 'Board page: <i class="ln w"></i>', 4)}<div class="cards">${R(4, i => card(i + 1))}</div></div>`).join('');
    return [sheet(Object.assign({ title: 'Answer sheet: four boxes', total: 8, code: 'T4', pg: 1, instr: 'The board shows 4 problems. Work in the box with the same number.' }, TPL), body, 't4')];
  }
  function recchain() {
    const st = i => `<div class="st"><span class="arr"></span><span class="sw"><span class="sb"></span><span class="sn"><em>${i}</em><i class="ck"></i></span></span></div>`;
    const ch = n => `<div class="chain"><div class="chh"><b>Chain ${n}</b><span>Write each answer in its step box. Circle your last answer.</span><span class="sc"><u></u> / <u class="s"></u></span></div>
<div class="chrow"><span class="start"><small>Start</small></span>${R(5, i => st(i + 1))}</div><div class="chrow r2"><span class="turn">Go on</span>${R(5, i => st(i + 6))}</div></div>`;
    return [sheet(Object.assign({ title: 'Answer sheet: chains', total: '<u class="s"></u>', code: 'TC', pg: 1, instr: 'The board shows one step at a time. Keep the total in your head.' }, TPL), `<div class="chains">${[1, 2, 3].map(ch).join('')}</div>`, 'tc')];
  }

  /* ---- level map: one set of levels, every skill by strand, a circle for each level */
  const GRADES = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'];
  const NOTYET = '<span class="nyg"><span><i class="ck"></i>Not yet</span><span><i class="ck"></i>Getting there</span><span><i class="ck"></i>Got it</span></span>';
  function levelmap(opt) {
    const idx = opt.index || indexNow();
    const G = idx && idx.grades && idx.grades[opt.grade || 'G1'];
    if (!G) return null;
    const NL = Math.max(1, ...G.levels.map(l => l[0])), LV = `Levels 1 to ${NL}`, GT = `grid-template-columns:repeat(${NL},${Math.min(6.5, 120 / NL).toFixed(2)}mm)`;
    const strands = (idx.strands || []).filter(s => G.skills.some(k => k[2] === s[0]));
    G.skills.forEach(k => { if (!strands.some(s => s[0] === k[2])) strands.push([k[2], k[2]]); });
    const row = k => `<div class="lmr${k[3].length ? '' : ' ex'}"><span class="nm">${clean(k[1])}</span>${k[3].length
      ? `<span class="lv" style="${GT}">${R(NL, i => k[3].includes(i + 1) ? `<i>${i + 1}</i>` : '<i class="no"></i>')}</span>` : NOTYET}</div>`;
    const hRow = k => clean(k[1]).length > 36 ? 9.6 : 6.8;   // two lines of name, or one
    // share the rows out over pages (mm), so a long map goes on instead of being cut
    const CAP = 218, BAND = 8.6, items = [];
    strands.forEach(s => { const sk = G.skills.filter(k => k[2] === s[0]); items.push({ t: 'band', s, n: sk.length }); sk.forEach(k => items.push({ t: 'row', k })); });
    // what each level practices: runs of levels with the same focus share one line
    const runs = []; G.levels.forEach(l => { const r = runs[runs.length - 1]; if (r && r.name === l[1] && r.b === l[0] - 1) r.b = l[0]; else runs.push({ a: l[0], b: l[0], name: l[1] }); });
    const legRows = Math.ceil(runs.length / 2), LEG = 11 + legRows * 4.8;
    const pages = [[]]; let used = 0, cur = null;
    items.forEach((it, i) => {
      const h = it.t === 'band' ? BAND + (it.k ? 0 : hRow((items[i + 1] || {}).k || [0, ''])) : hRow(it.k);
      if (used + h > CAP && pages[pages.length - 1].length) { pages.push([]); used = 0; if (it.t === 'row') { pages[pages.length - 1].push({ t: 'band', s: cur.s, n: cur.n, more: true }); used += BAND; } }
      if (it.t === 'band') cur = it;
      pages[pages.length - 1].push(it); used += it.t === 'band' ? BAND : h;
    });
    if (used + LEG > CAP) { pages.push([]); used = 0; }
    pages[pages.length - 1].push({ t: 'leg' });
    const nSk = G.skills.length;
    const legend = `<div class="leg"><div class="lgh">What each level practices</div><div class="lgg" style="grid-template-rows:repeat(${legRows},auto)">${runs.map(r => `<span><b>${r.a === r.b ? 'Level ' + r.a : 'Levels ' + r.a + ' to ' + r.b}</b>${clean(r.name)}</span>`).join('')}</div></div>`;
    return pages.map((p, pi) => {
      let body = !p.some(it => it.t === 'row') ? '' : `<div class="lmh"><span class="nm">Skill</span><span class="lv" style="${GT}">${R(NL, i => `<b>${i + 1}</b>`)}</span></div>`, open = false;
      p.forEach(it => {
        if (it.t === 'band') { if (open) body += '</div>'; body += `<div class="lmst">${clean(it.s[1])}${it.more ? ' (continued)' : ''}<small>${it.n} ${it.n > 1 ? 'skills' : 'skill'}</small></div><div class="lmg">`; open = true; }
        else if (it.t === 'row') body += row(it.k);
        else { if (open) body += '</div>'; open = false; body += legend; }
      });
      if (open) body += '</div>';
      return sheet({ title: 'Level map', teacher: true, pg: pi + 1, tags: ['Every skill, every level', `${nSk} skills`, LV], foot: 'Level map · ' + LV,
        instr: 'Circle the level each group is on. Check a level at the goal: 90% right.' }, body, 'lm');
    });
  }

  const MAKE = { rec40, recfour, recchain, levelmap };
  const sk = (h) => `<span style="display:flex;flex-direction:column;gap:3px;width:100%">${h}</span>`;
  const dots = (n, w, hh, c) => `<span style="display:flex;gap:2px">${R(n, () => `<i style="width:${w}px;height:${hh}px;background:${c || '#c9d6ea'};border-radius:1px"></i>`)}</span>`;
  const list = [
    { id: 'rec40', name: 'Answer sheet: 40', what: '40 answer boxes in blocks A to D. Each block has its own score. The board shows 10 at a time.',
      sketch: sk(R(4, () => '<b style="height:3px"></b>' + dots(5, 5, 5))) },
    { id: 'recfour', name: 'Answer sheet: four boxes', what: '4 problems on the board, 2 rounds. Each box has work squares and an answer line.',
      sketch: sk(R(2, () => '<b style="height:3px"></b>' + R(2, () => dots(2, 17, 7, '#E6EEF8;border:1px solid #9DB4D6')))) },
    { id: 'recchain', name: 'Answer sheet: chains', what: '3 chains of up to 10 steps. Students write the running total in each step box.',
      sketch: sk(R(3, () => `<span style="display:flex;gap:2px;align-items:center"><i style="width:7px;height:7px;border:1.5px solid #1F4E8C;border-radius:50%"></i>${R(3, () => '<i style="width:7px;height:6px;border:1.3px solid #1C2733;border-radius:1px"></i>')}</span>`)) },
    { id: 'levelmap', name: 'Level map (teacher)', what: 'Every skill with a circle for each level, by strand. Circle where each group is. Pick the levels.',
      sketch: sk('<b style="height:3px"></b>' + R(6, () => `<span style="display:flex;gap:2px;align-items:center"><i style="width:12px;height:3px;background:#c9d6ea"></i>${R(4, () => '<i style="width:4px;height:4px;border:1px solid #1F4E8C;border-radius:50%"></i>')}</span>`)) }];

  function doc(id, opt) {
    opt = opt || {};
    const f = MAKE[id]; if (!f) return null;
    const pages = f(opt); if (!pages) return null;
    const n = pages.length, t = (list.find(x => x.id === id) || {}).name || 'Number Fluency';
    return { pages: n, html: `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Number Fluency: ${esc(t)}</title><style>${css(opt.fonts || '')}</style></head><body><div class="tools"><button onclick="print()">Print or save as PDF</button> &nbsp; ${n} A4 ${n > 1 ? 'pages' : 'page'}. Print as many copies as you need.</div>${pages.join('')}</body></html>` };
  }
  function open(id, opt) {
    const D = doc(id, opt); if (!D) { if (opt && opt.win) opt.win.close(); return null; }
    const w = (opt && opt.win) || window.open('', '_blank'); if (!w) return D;
    w.document.write(D.html); w.document.close(); window.AwsajDocFb && window.AwsajDocFb(w);
    return D;
  }

  function css(F) {
    return `@font-face{font-family:Andika;src:url('${F}andika-latin-400-normal.woff');font-weight:400}
@font-face{font-family:Andika;src:url('${F}andika-latin-700-normal.woff');font-weight:700}
@font-face{font-family:Lexend;src:url('${F}lexend-latin-400-normal.woff');font-weight:400}
@font-face{font-family:Lexend;src:url('${F}lexend-latin-700-normal.woff');font-weight:700}
*{box-sizing:border-box;margin:0;padding:0}
:root{--blue:#1F4E8C;--soft:#E6EEF8;--ink:#1C2733;--mute:#55606C;--line:#9DB4D6}
html,body{background:#E9E6DF}
body{font-family:Andika,'DejaVu Sans',sans-serif;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact}
@page{size:A4;margin:0}
.tools{padding:10px;font:15px Lexend,system-ui;text-align:center}.tools button{font:700 16px Lexend,system-ui;padding:10px 18px;border-radius:10px;border:2px solid #1F4E8C;background:#1F4E8C;color:#fff;cursor:pointer}
.sheet:after{content:'© 2027 Cultivating the Digital';position:absolute;left:0;right:0;bottom:4.2mm;text-align:center;font:400 6pt/2.2mm Lexend,sans-serif;color:#666}
.sheet{width:210mm;height:297mm;margin:0 auto 10px;padding:9mm 12mm 7mm;display:flex;flex-direction:column;page-break-after:always;break-after:page;overflow:hidden;position:relative;background:#fff}
@media print{html,body{background:#fff}.tools{display:none}.sheet{margin:0}}
.top{display:flex;justify-content:space-between;align-items:flex-start;height:11mm}
.nd{display:flex;align-items:flex-end;gap:2mm;font-size:11pt;padding-top:4mm}
.ln{display:inline-block;border-bottom:1.2px solid var(--ink);height:5mm;vertical-align:bottom}.dt{margin-left:6mm}
.fort{font:700 11pt Lexend;margin-right:4mm}
.pg{width:11mm;height:11mm;border-radius:50%;background:var(--blue);color:#fff;font:700 15pt/11mm Lexend;text-align:center;flex:none}
.head{display:flex;justify-content:space-between;align-items:flex-end;gap:5mm;border-bottom:2.4px solid var(--ink);padding:1.5mm 0 2.5mm}
.brand{font:700 8.5pt Lexend;letter-spacing:.09em;text-transform:uppercase;color:var(--blue);display:flex;align-items:center;gap:1.6mm}
.brand .cd{margin-left:3mm;font:700 9pt Lexend;letter-spacing:.02em;text-transform:none;color:var(--ink);border:1.2px dashed var(--blue);border-radius:1.4mm;padding:.4mm 2mm}
.mark{width:5mm;height:5mm;background:var(--ink);border-radius:1.2mm;display:inline-block;padding:.6mm}
h1{font:700 19pt/1.15 Lexend;margin:1mm 0 1.6mm}
.tags{display:flex;gap:1.8mm;flex-wrap:wrap}
.tag{font:400 9.5pt Lexend;border:1.2px solid var(--line);border-radius:10mm;padding:.7mm 3mm;background:#fff}
.tag.lv{background:var(--blue);border-color:var(--blue);color:#fff;font-weight:700}
.bx{border:2px solid var(--blue);border-radius:2.5mm;padding:1.4mm 3mm 1.8mm;min-width:31mm;display:flex;flex-direction:column;flex:none}
.lb{font:700 7.5pt Lexend;letter-spacing:.1em;text-transform:uppercase;color:var(--blue)}
.sv{font:700 15pt Lexend;margin-top:.6mm;white-space:nowrap}
u{display:inline-block;min-width:11mm;border-bottom:1.6px solid var(--ink);text-decoration:none;height:6mm;vertical-align:bottom}u.s{min-width:7mm}
.flds{font-size:12pt;padding:3mm 0 0;display:flex;align-items:flex-end;gap:1mm}
.instr{font-size:12pt;font-weight:700;padding:2.2mm 0}
.body{flex:1;min-height:0;display:flex;flex-direction:column;gap:2.5mm}
.foot{display:flex;justify-content:space-between;font-size:7.5pt;color:#6B7280;padding-top:2mm;margin-top:auto}
.n{width:7.6mm;height:7.6mm;border-radius:50%;background:var(--blue);color:#fff;font:700 11pt/7.6mm Lexend;text-align:center;position:absolute;top:1.5mm;left:1.5mm;z-index:2}
.ck{display:inline-block;width:6mm;height:6mm;border:1.3px solid #9AA3AE;border-radius:50%;flex:none;background:#fff}
.sec{flex:1;display:flex;flex-direction:column;min-height:0}
.band{display:flex;align-items:center;gap:3mm;background:var(--blue);color:#fff;border-radius:2.5mm 2.5mm 0 0;padding:1.3mm 3mm;font:700 11.5pt Lexend;height:9mm;flex:none}
.band .L{width:6.6mm;height:6.6mm;border-radius:1.4mm;background:#fff;color:var(--blue);text-align:center;line-height:6.6mm;flex:none}
.band .hint{font:400 10.5pt Andika;flex:1;white-space:nowrap}
.band .ps{font:700 10.5pt Lexend;background:#fff;color:var(--ink);border-radius:1.4mm;padding:.5mm 2.5mm;white-space:nowrap}
.band .ps u{min-width:8mm;height:4mm;border-bottom-width:1.3px}
.ln.w{border-color:#fff;width:14mm}
.g{flex:1;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));grid-auto-rows:1fr;border:1.4px solid var(--blue);border-top:0;border-radius:0 0 2.5mm 2.5mm;overflow:hidden;min-height:0}
.c{position:relative;outline:.5px solid var(--line);min-height:0}
.c .al{position:absolute;left:18%;right:22%;bottom:26%;border-bottom:1.6px solid var(--ink)}
.c .ck{position:absolute;right:2mm;bottom:2mm}
.cards{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:2.5mm;padding:2.5mm;border:1.4px solid var(--blue);border-top:0;border-radius:0 0 2.5mm 2.5mm;min-height:0}
.card{border:1.4px solid var(--blue);border-radius:2.5mm;display:flex;flex-direction:column;position:relative;overflow:hidden;min-height:0}
.card .n{box-shadow:0 0 0 1.2mm #fff}
.work{flex:1;min-height:0;background-image:linear-gradient(#DCE6F3 1px,transparent 1px),linear-gradient(90deg,#DCE6F3 1px,transparent 1px);background-size:5mm 5mm}
.aw{display:flex;align-items:flex-end;gap:2mm;padding:1.5mm 3mm 2.2mm;border-top:1px solid var(--line);font-size:11pt;color:var(--mute)}
.aw .ln{flex:1;height:8mm;border-bottom-width:1.6px}
.chains{flex:1;display:flex;flex-direction:column;gap:3.5mm;min-height:0}
.chain{flex:1;border:1.4px solid var(--blue);border-radius:2.5mm;display:flex;flex-direction:column;overflow:hidden;min-height:0}
.chh{display:flex;align-items:center;gap:3mm;background:var(--soft);padding:1.6mm 3.5mm;font-size:10.5pt;border-bottom:1px solid var(--line)}
.chh b{font:700 12pt Lexend}.chh .sc{margin-left:auto;font:700 11pt Lexend;white-space:nowrap}.chh .sc u{height:4.5mm;min-width:9mm}.chh .sc u.s{min-width:7mm}
.chrow{flex:1;display:flex;align-items:center;padding:0 3mm}
.chrow.r2{border-top:1px dashed var(--line)}
.start{width:17mm;height:17mm;border-radius:50%;border:2.4px solid var(--blue);color:var(--blue);display:flex;justify-content:center;padding-top:2mm;flex:none}
.start small{font:700 6.5pt Lexend;letter-spacing:.08em;text-transform:uppercase}
.turn{width:17mm;font:700 8pt Lexend;color:var(--blue);text-align:center;text-transform:uppercase;letter-spacing:.06em;flex:none}
.st{flex:1;display:flex;align-items:center;min-width:0}
.arr{flex:1;height:0;border-top:2.2px solid var(--ink);margin:0 2.4mm 0 1.6mm;position:relative}
.arr:after{content:'';position:absolute;right:-1.6mm;top:-2.3mm;border:2mm solid transparent;border-left:3mm solid var(--ink);border-right:0}
.sw{position:relative;flex:none}
.sb{display:block;width:17mm;height:14mm;border:2px solid var(--ink);border-radius:1.8mm}
.sn{position:absolute;top:15mm;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:2mm}
.sn em{font:400 8pt Lexend;color:#6B7280;font-style:normal}.sn .ck{width:4.6mm;height:4.6mm}
.lm .body{gap:0}
.lmh{display:flex;align-items:center;gap:2mm;font:700 7.5pt Lexend;color:var(--mute);letter-spacing:.06em;text-transform:uppercase;padding:0 0 1mm}
.lmh .nm,.lmr .nm{width:64mm;flex:none}
.lv{display:grid;justify-items:center;align-items:center}
.lmh .lv b{font:700 8pt Lexend;letter-spacing:0;color:var(--mute)}
.lmst{font:700 10.5pt Lexend;color:#fff;background:var(--blue);border-radius:1.6mm;padding:0 3mm;height:7mm;display:flex;justify-content:space-between;align-items:center;margin-top:1.6mm}
.lmst small{font:400 8.5pt Lexend}
.lmr{display:flex;align-items:center;gap:2mm;border-bottom:1px solid #DDD8CE;min-height:6.8mm;padding:.4mm 0;font-size:10pt;line-height:1.15}
.lmr .lv i{width:5.4mm;height:5.4mm;border:1.4px solid var(--blue);border-radius:50%;font:700 7.5pt/4.9mm Lexend;text-align:center;color:var(--blue);font-style:normal}
.lmr .lv i.no{width:1.2mm;height:1.2mm;border:0;background:#D5D0C6}
.nyg{display:flex;gap:6mm;font-size:9.5pt;color:var(--mute)}.nyg span{display:flex;align-items:center;gap:1.5mm}.nyg .ck{width:5mm;height:5mm;border-color:var(--blue)}
.leg{margin-top:3mm;border:1.4px solid var(--line);border-radius:2.5mm;padding:1.6mm 3mm;background:#F7F5F1}
.lgh{font:700 9.5pt Lexend;color:var(--blue);padding-bottom:1mm}
.lgg{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-flow:column;column-gap:4mm;font-size:9.5pt;line-height:1.15}
.lgg span{display:flex;gap:1.5mm;align-items:baseline;padding:.2mm 0}.lgg b{font:700 8.5pt Lexend;color:var(--blue);min-width:26mm;flex:none}`;
  }

  window.AwsajNFTemplates = { list, doc, open, load, GRADES };
  if (DIR && typeof fetch === 'function') load();
})();
