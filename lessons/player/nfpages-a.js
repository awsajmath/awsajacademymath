/* Number Fluency print pages, set A (Tim, Dec): timed sprint (P12), eight-up (P16), ladder of 20 (P15),
   half-page homework (P14). Joins nfprint.js through AwsajNFPrint.add(def); loaded right after it.
   Approved look: /mnt/project-files/m-jobs/fast-facts/print/ (11-sprint, 19-eight-up, 17/18-ladder-20, 15/16-homework-half-page).
   Paper shows levels, never grades. Nothing about students is kept. */
(function () {
  'use strict';
  const NP = window.AwsajNFPrint;
  if (!NP || !NP.add) return;
  const SCISSORS = '<svg viewBox="0 0 24 24" width="100%" height="100%" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.2 8.2 20 20M8.2 15.8 20 4"/></svg>';

  /* ---------------------------------------------------------------- helpers */
  const plainFact = f => !f.g && !f.p && !f.d && f.f !== 'bracket';
  // rounding is drawn short, as on the approved pages: "683 to the nearest 100 [box]"
  const RND = /^Round ([\d,.]+) to the nearest (.+)$/;
  function wid(f, K) { const m = RND.exec(f.t); if (!m) return K.width(f); const v = String(f.a).replace(/,/g, ''); return m[1].length * 2.8 + 2 + (m[2].length + 15) * 2.05 + (/^\d+$/.test(v) ? v.length * 6.3 + 3.5 : v.length * 3.4 + 6); }
  function inn(f, key, K) { const m = RND.exec(f.t); return m ? `<div class="h">${K.esc(m[1])} <small class="rn">to the nearest ${K.esc(m[2])}</small> ${K.box(f.a, key)}</div>` : K.inner(f, key); }
  const span = (f, cols, K) => { const w = wid(f, K), cw = 186 / cols; for (let s = 1; s < cols; s++) if (w <= s * cw - 8.5) return s; return cols; };
  // the biggest number in a fact: a rough size, so ladders climb and eight-up keeps the facts worth jotting
  function size(f) { const m = (f.t + ' ' + f.a).match(/\d[\d,]*(\.\d+)?/g) || ['0']; return Math.max(...m.map(s => +s.replace(/,/g, ''))); }
  // one step of working: a single sign (a missing-number fact keeps its "=")
  const oneStep = f => (f.t.replace(/=.*$/, '').match(/[+−×÷]/g) || []).length <= 1;
  // a short skill word for a fact (on ladder steps and eight-up boxes)
  function word(f, pick) {
    const t = f.t;
    if (f.g) return f.g.k === 'clock' ? 'Tell the time' : 'Money';
    if (f.d || f.p) return 'How many?';
    if (/QR/.test(t)) return /Change/.test(t) ? 'Money: change' : 'Money';
    if (/^Round/.test(t)) return 'Round';
    if (/^[<>=]$/.test(f.a)) return 'Compare';
    if (/^Double/.test(t)) return 'Doubles';
    if (/^(Half of|½ of)/.test(t)) return 'Halve';
    if (/more than|less than/.test(t)) return /^(10|100) /.test(t) ? '10 more, 10 less' : '1 more, 1 less';
    if (/tens|ones|hundreds/.test(t)) return 'Tens and ones';
    if (/\d, |□, |, □/.test(t)) return 'Count on';
    if (/hour|minute|second|day|week|month|year/.test(t)) return 'Time facts';
    if (/\d (cm|mm|m|km|g|kg|mL|L)\b/.test(t)) return 'Convert units';
    if (/\./.test(t + f.a)) return 'Decimals';
    if (/□/.test(t)) { const m = /= (\d[\d,]*)$/.exec(t); if (m && /\+/.test(t) && /^(10|20|100)$/.test(m[1])) return 'Bonds to ' + m[1]; return /^[\d,]+ = /.test(t) ? 'Break apart' : 'Missing number'; }
    if (/÷/.test(t) || f.f) return 'Division facts';
    if (/×/.test(t)) { const n = (t.match(/\d[\d,]*/g) || []).map(s => +s.replace(/,/g, '')); return n.every(x => x <= 12) ? 'Times tables' : 'Multiply'; }
    if ((t.match(/\+/g) || []).length > 1) return 'Add';
    if (/^100 − /.test(t)) return 'Bonds to 100';
    if (/\+/.test(t)) return size(f) > 20 ? 'Add' : 'Add within 20';
    if (/−/.test(t)) return size(f) > 20 ? 'Subtract' : 'Subtract within 20';
    return pick && !/^Level \d+$/.test(pick) ? pick : 'Facts';
  }
  // pools from the picks, each filtered; empty pools dropped (draw skips them and the page would come up short)
  function poolsOf(picks, keep) { return picks.map((p, i) => ({ i, name: p.name, level: p.level, facts: (p.facts || []).filter(keep).map(f => Object.assign({ pk: i }, f)) })).filter(p => p.facts.length); }
  // which pool each problem comes from: taking turns, but a pool with no new facts left gives its turn away
  function spread(pools, n) {
    const P = pools.length, cnt = pools.map(() => 0), out = [];
    for (let i = 0; i < n; i++) {
      let k = i % P;
      for (let j = 0; j < P; j++) { const q = (i + j) % P; if (cnt[q] < pools[q].length) { k = q; break; } }
      cnt[k]++; out.push(k);
    }
    return out;
  }
  const take = (K, ctx, pools, n) => K.draw(pools, n, ctx.r, ctx.avoid, ctx.opt.order || spread(pools, n));
  function shortTags(ctx, nSkills) {
    const sk = ctx.names.filter(n => !/^Level \d+$/.test(n)), t = sk.slice(0, nSkills).concat(sk.length > nSkills ? ['and ' + (sk.length - nSkills) + ' more'] : []);
    const lt = ctx.tags.filter(x => /^Levels? |^Set |^Short sheet$|^Grade |^PK4 |^K · |^(Mon|Tues|Wednes|Thurs|Fri)day$/.test(x));
    return t.concat(lt);
  }
  const short = (d, n) => 'Short sheet: these picks have ' + Math.round(d) + ' different facts that fit, so the page has ' + n + ' (each fact at most twice).';
  const title1 = ctx => ctx.one && !/^Level \d+$/.test(ctx.names[0]) ? ctx.names[0] : '';

  /* ---------------------------------------------------------------- P12 timed sprint */
  NP.add({
    id: 'sprint', name: 'Timed sprint', what: 'As many as you can in the time. "I got to number", "Right" and "My best so far".',
    sketch: '<b style="height:6px;background:#E6EEF8;border:1px solid #9DB4D6"></b>' + '<i></i>'.repeat(10),
    css: '.g.spr .h{font-size:14pt}.g.spr .fr.fb .db i{height:7.4mm;line-height:7.2mm;font-size:13pt}.g.spr .fr.fb b{padding:.4mm .8mm}.g.spr .h{padding-top:3.5mm}\n.h .rn{font-size:.78em}',
    plan(picks, opt, K) {
      const base = poolsOf(picks, f => plainFact(f) && f.f !== 'bar' && oneStep(f));
      if (!base.length) return { ok: false, why: 'Needs quick one-step facts. These picks have none.' };
      const all = base.flatMap(p => p.facts);
      const one = (f, c) => wid(f, K) * 14 / 13.5 + .5 <= 186 / c - 8.5;   // measured at 13.5pt, drawn at 14pt, with a little room: a sprint cell must never spill
      // Tim 20 Dec: the columns fit the facts, not the other way round. The most columns that still hold 3 in 4 of the
      // facts (before, 4 columns from the 60th-percentile width dropped every "78 + 8" and printed only the tables)
      let cols = [4, 3, 2].find(c => all.filter(f => one(f, c)).length >= all.length * .75) || 2;
      let pools = poolsOf(picks, f => plainFact(f) && f.f !== 'bar' && oneStep(f) && one(f, cols));
      if (!pools.length) { cols = 2; pools = poolsOf(picks, f => plainFact(f) && oneStep(f) && one(f, 2)); }
      if (!pools.length) return { ok: false, why: 'The facts are too long for a sprint. Try Across the page.' };
      const space = K.BODY - 17, unitOf = ps => Math.max(17, ...ps.flatMap(p => p.facts).map(f => Math.min(26, K.rowMin(f)))) + 1.5;   // stacked fractions need taller rows (26 mm is enough at sprint size)
      let unit = unitOf(pools);
      if (Math.floor(space / unit) * cols < 20) {   // tall facts would leave fewer than 20: drop them when the other facts can fill the sprint
        const flat = poolsOf(picks, f => plainFact(f) && f.f !== 'bar' && oneStep(f) && one(f, cols) && K.rowMin(f) <= 18);
        if (flat.length) { pools = flat; unit = unitOf(pools); }
      }
      const maxRows = Math.floor(space / unit), cap = maxRows * cols;
      const n0 = K.want(opt, cap), c2 = K.capOf(pools.flatMap(p => p.facts)), n = Math.min(n0, c2);   // each fact at most twice (Tim 20 Dec)
      if (c2 / K.REP < 6) return { ok: false, why: 'A sprint needs at least 6 different quick facts. These picks have ' + c2 / K.REP + '. Try Across the page.' };
      return { ok: true, n, cols, pools, unit, rows: Math.ceil(n / cols), short: n < n0, note: n < n0 ? short(c2 / K.REP, n) : '' };
    },
    build(ctx, K) {
      const pl = ctx.pl, pools = pl.pools.map(p => p.facts);
      let list = take(K, ctx, pools, pl.n);
      if (!ctx.opt.order && pools.length > 1) list = K.parted(K.shuffle(list, ctx.r));
      // a long skill name stays in its pill: three title lines would push the grid off the page
      const t = title1(ctx), rh = Math.min((pl.unit + .5) * 1.25, (K.BODY - 17) / pl.rows);
      const bar = '<div class="sprintbar"><span>I got to number <i class="ln"></i></span><span>Right: <i class="ln"></i></span><span>My best so far: <i class="ln"></i></span></div>';
      return {
        o: { title: t && t.length > 30 ? 'Timed sprint' : (t || (pools.length > 1 ? 'Mixed facts' : 'Fluency facts')) + ' sprint', instr: 'Start at 1. Go across each row. Do as many as you can.', foot: (t || 'Mixed') + ' · sprint', time: ctx.time || K.TIMES[60], tags: ctx.tags.concat('Sprint') },
        sprint: bar, used: list,
        mk: key => K.grid(pl.cols, list.map((f, i) => K.cell(i + 1, inn(f, key, K))), rh >= (pl.unit + .5) * 1.25 - .01 ? rh : Array(Math.ceil(list.length / pl.cols)).fill('1fr'), 'spr', false),   // a full page shares the room (a long title can take two lines)
      };
    },
  });

  /* ---------------------------------------------------------------- P16 eight-up */
  const EW = 88;   // widest prompt (mm at 13.5pt) a box can hold
  NP.add({
    id: 'eight', name: 'Eight-up', what: '8 problems, each with squares for working. Good for bigger facts.',
    sketch: '<i style="height:10px"></i>'.repeat(8),
    css: `.eu{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:minmax(0,1fr);gap:3mm;min-height:0}
.eu .card{border:1.4px solid var(--blue);border-radius:2.5mm;display:flex;flex-direction:column;position:relative;overflow:hidden;min-height:0;background:#fff}
.eu .ctop{position:relative;min-height:17mm;display:flex;align-items:center;justify-content:center;border-bottom:1px solid var(--line)}
.eu .ctop .h{padding:1mm 2mm 0 9mm;font-size:16pt}.eu .ctop.sm .h{font-size:13.5pt}.eu .ctop.sm2 .h{font-size:12pt;padding-left:8mm}
.eu .n{width:7.6mm;height:7.6mm;line-height:7.6mm;font-size:11pt;top:2mm;left:2mm}
.eu .work{flex:1;min-height:0;position:relative;background-image:linear-gradient(#C9D6EA .7px,transparent .7px),linear-gradient(90deg,#C9D6EA .7px,transparent .7px);background-size:7mm 7mm;background-position:-.35px -.35px}
.eu .wtag{position:absolute;top:0;right:0;font-size:8pt;color:#6B7280;background:#fff;padding:.3mm 2mm .5mm;border-radius:0 0 0 1.5mm;border-left:1px solid var(--line);border-bottom:1px solid var(--line)}`,
    plan(picks, opt, K) {
      const fits = f => plainFact(f) && f.f !== 'bar' && wid(f, K) <= EW;
      const pools = poolsOf(picks, fits).map(p => { const s = p.facts.slice().sort((a, b) => size(b) - size(a)); return Object.assign(p, { facts: s.slice(0, Math.max(8, Math.ceil(s.length / 2))) }); });
      if (!pools.length) return { ok: false, why: 'Needs facts that fit in a box. These picks have none.' };
      const n = Math.min(8, K.capOf(pools.flatMap(p => p.facts)));
      return { ok: true, n, pools, short: n < 8, note: n < 8 ? short(n / K.REP, n) : '' };
    },
    build(ctx, K) {
      const pl = ctx.pl, list = take(K, ctx, pl.pools.map(p => p.facts), pl.n);
      const t = title1(ctx);
      return {
        o: { title: 'Eight-up', instr: 'Solve. Use the squares to show your work.', foot: 'Eight-up' + (t ? ' · ' + t : ''), tags: shortTags(ctx, 2) },
        sprint: '', used: list,
        mk: key => `<div class="eu">${list.map((f, i) => `<div class="card"><div class="ctop${wid(f, K) > 78 ? ' sm2' : wid(f, K) * 16 / 13.5 > 70 ? ' sm' : ''}"><b class="n">${i + 1}</b>${inn(f, key, K)}</div><div class="work"><span class="wtag">${K.esc(word(f, ctx.picks[f.pk].name))}</span></div></div>`).join('')}</div>`,
      };
    },
  });

  /* ---------------------------------------------------------------- P15 ladder of 20 */
  NP.add({
    id: 'ladder20', name: 'Ladder of 20', what: '20 steps on two ladders, easiest at the bottom. Shows which skill breaks first.',
    sketch: '<i style="height:3px"></i>'.repeat(14) + '<b style="height:2px"></b>',
    css: `.ladder{flex:1;display:grid;grid-template-columns:1fr 1fr;gap:6mm;min-height:0}
.lwrap{display:flex;flex-direction:column;min-height:0}
.lcap{font:700 10.5pt Lexend;color:var(--blue);padding:0 0 1.5mm 1mm}.lcap small{font:400 9pt Andika;color:var(--mute);margin-left:2mm}
.lcol{flex:1;display:flex;flex-direction:column-reverse;border-left:3.2px solid var(--blue);border-right:3.2px solid var(--blue);border-radius:1.5mm;min-height:0}
.rung{flex:1 1 0;position:relative;display:flex;align-items:center;justify-content:center;border-bottom:2.4px solid var(--blue);min-height:0}
.rung:last-child{border-top:2.4px solid var(--blue)}
.rung .h{padding:3mm 1mm 0 9mm;font-size:14pt}.rung.sm .h{font-size:12pt}
.rung .n{top:50%;margin-top:-3.6mm;left:2mm;width:7.2mm;height:7.2mm;line-height:7.2mm;font-size:10pt}
.rung .dtag{position:absolute;top:1mm;right:2mm;font-size:8pt;color:var(--mute);max-width:70%;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}`,
    plan(picks, opt, K) {
      const rungH = (K.BODY - (opt.timer ? 14 : 0) - 8) / 10;
      const fits = f => plainFact(f) && K.rowMin(f) <= rungH - 3 && wid(f, K) <= 80;
      let pools = poolsOf(picks, fits);
      if (!pools.length) return { ok: false, why: 'Needs facts short enough for a ladder step. These picks have none.' };
      // one pick: a pool for each of its skills, so the steps change skill as they climb
      if (pools.length === 1) {
        const by = new Map(); pools[0].facts.forEach(f => { const k = f.s || word(f); if (!by.has(k)) by.set(k, []); by.get(k).push(f); });
        if (by.size > 1) pools = [...by.values()].map(fs => ({ i: 0, name: pools[0].name, level: pools[0].level, facts: fs }));
      }
      const n = Math.min(20, K.capOf(pools.flatMap(p => p.facts)) / (opt.even ? K.REP : 1)), hn = Math.ceil(n / 2);
      return { ok: true, n, half: hn, pools, short: n < 20, note: n < 20 ? opt.even ? 'Short ladder: these picks have ' + n + ' different facts, one for each step.' : short(n / K.REP, n) : '' };
    },
    build(ctx, K) {
      const pl = ctx.pl, pools = pl.pools.map(p => p.facts);
      let list = take(K, ctx, pools, pl.n);
      // easiest at the bottom: lower level first, then smaller numbers (every set: twin sets climb too)
      list = list.map((f, j) => ({ f, j })).sort((a, b) => ((pl.pools[a.f.k].level || 0) - (pl.pools[b.f.k].level || 0)) || (size(a.f) - size(b.f)) || (a.j - b.j)).map(x => x.f);
      const t = title1(ctx), lt = K.levelTag(ctx.picks);
      const rung = (f, n, key) => `<div class="rung${wid(f, K) > 66 ? ' sm' : ''}"><b class="n">${n}</b><span class="dtag">${K.esc(word(f, ctx.picks[f.pk].name))}</span>${inn(f, key, K)}</div>`;
      const H = pl.half || 10, col = (from, key) => `<div class="lcol">${list.slice(from, from + H).map((f, i) => rung(f, from + i + 1, key)).join('')}</div>`;
      const tags = [t || 'One problem for each step'].concat(ctx.picks.length > 1 && !t ? [ctx.picks.length + ' picks'] : []).concat(lt ? [lt + ' ladder'] : []).concat(ctx.tags.filter(x => /^Set |^Short sheet$|^(Mon|Tues|Wednes|Thurs|Fri)day$/.test(x)));
      return {
        o: { title: 'Ladder: ' + list.length + ' steps', instr: 'Start at step 1 at the bottom and climb. Each step is a new problem.', foot: 'Ladder: ' + list.length + ' steps' + (t ? ' · ' + t : ''), tags },
        sprint: '', used: list,
        mk: key => `<div class="ladder"><div class="lwrap"><div class="lcap">Steps 1 to ${Math.min(H, list.length)} <small>start at the bottom</small></div>${col(0, key)}</div>${list.length > H ? `<div class="lwrap"><div class="lcap">Steps ${H + 1} to ${list.length} <small>then climb here</small></div>${col(H, key)}</div>` : ''}</div>`,
      };
    },
  });

  /* ---------------------------------------------------------------- P14 half-page homework (two copies on each A4) */
  NP.add({
    id: 'hwhalf', name: 'Half-page homework', what: '10 or 12 problems, two copies on each A4 to cut apart. "An adult at home saw this." No timer.',
    sketch: '<i style="width:9px;height:5px"></i>'.repeat(6) + '<b style="height:0;background:none;border-top:1.5px dashed #1F4E8C"></b>' + '<i style="width:9px;height:5px"></i>'.repeat(6),
    css: `.sheet.halves{padding:7mm 12mm 6mm}
.sheet.halves:after{content:none}.sheet.halves .half:after{content:'© 2027 Cultivating the Digital';flex:none;text-align:center;font:400 6pt/2.2mm Lexend,sans-serif;color:#666;padding-top:.6mm}
.sheet.halves .half{flex:1 1 0;display:flex;flex-direction:column;min-height:0}
.half .top{height:10mm}.half .nd{padding-top:3mm}.half .pg{width:10mm;height:10mm;line-height:10mm;font-size:13pt}
.half h1{font-size:16pt;margin:.5mm 0 1.2mm}.half .head{padding:1mm 0 2mm}
.half .instr{font-size:11.5pt;padding:1.6mm 0}
.half .g{flex:1}.half .g .h{padding-top:4mm}
.adult{display:flex;justify-content:space-between;align-items:flex-end;font-size:10pt;padding-top:1.5mm;min-height:7mm;flex:none}
.adult .ln{display:inline-block;border-bottom:1.2px solid var(--ink);width:55mm;height:5mm;vertical-align:bottom}.adult span{font-size:7.5pt;color:#6B7280}
.cut{display:flex;align-items:center;gap:2mm;font-size:8.5pt;color:var(--mute);white-space:nowrap;padding:2.5mm 0;flex:none}
.cut:before,.cut:after{content:'';flex:1;border-top:1.4px dashed #6B7280}
.cut i{width:4.5mm;height:4.5mm;display:inline-block}
.fold{flex:none;margin-top:1.5mm;border-top:1.4px dashed var(--blue);padding-top:.8mm}.fold .fl{display:block;font:700 7.5pt Lexend;color:var(--blue);letter-spacing:.04em;text-transform:uppercase}
.fold .fa{display:flex;flex-wrap:wrap;gap:.6mm 4mm;font-size:9.5pt;transform:rotate(180deg);padding:.8mm 0;color:var(--ink)}.fold .fa b{font:700 7.5pt Lexend;color:#fff;background:var(--blue);border-radius:50%;width:4.2mm;height:4.2mm;display:inline-block;text-align:center;line-height:4.2mm;margin-right:.6mm}`,
    plan(picks, opt, K) {
      const ok = f => plainFact(f) && K.rowMin(f) <= 17;
      const all = poolsOf(picks, ok).flatMap(p => p.facts);
      if (!all.length) return { ok: false, why: 'Needs short facts. These picks have none.' };
      const fit3 = all.filter(f => span(f, 3, K) === 1).length;
      const cols = fit3 >= Math.min(12, all.length / 2) ? 3 : 2;
      const pools = poolsOf(picks, f => ok(f) && span(f, cols, K) === 1);
      if (!pools.length) return { ok: false, why: 'The facts are too long for a half page.' };
      const n0 = cols === 3 ? 12 : 10, n = Math.min(n0, K.capOf(pools.flatMap(p => p.facts)));
      return { ok: true, n, cols, pools, short: n < n0, note: n < n0 ? short(n / K.REP, n) : '' };
    },
    build(ctx, K) {
      const pl = ctx.pl, pools = pl.pools.map(p => p.facts);
      let list = take(K, ctx, pools, pl.n);
      if (!ctx.opt.order && pools.length > 1) list = K.parted(K.shuffle(list, ctx.r));
      const t = title1(ctx), rows = Math.ceil(pl.n / pl.cols);
      const o = { title: 'Homework mix', instr: 'Try all ' + list.length + '. No timer. ' + K.writeWhat(list).replace('Solve. ', ''), foot: 'Homework mix', time: '', tags: shortTags(ctx, 2), npages: 1 };
      if (t) o.title = 'Homework: ' + t;
      const half = key => `<div class="half">${K.head(o, key)}${K.grid(pl.cols, list.map((f, i) => K.cell(i + 1, inn(f, key, K))), Array(rows).fill('1fr'), 'hw', true)}${ctx.opt.fold && !key ? `<div class="fold"><span class="fl">Fold this strip under, then check your answers</span><div class="fa">${list.map((f, i) => `<span><b>${i + 1}</b> ${K.esc(f.a)}</span>`).join('')}</div></div>` : ''}<div class="adult"><div>${key ? '' : 'An adult at home saw this: <i class="ln"></i>'}</div><span>Number Fluency · code ${K.esc(o.code)}${key ? ' · answer key' : ''}</span></div></div>`;
      return {
        o, used: list, raw: true,
        mk: key => `<section class="sheet halves${key ? ' key' : ''}">${half(key)}<div class="cut"><i>${SCISSORS}</i>cut here · 2 students for each page</div>${half(key)}</section>`,
      };
    },
  });
})();
