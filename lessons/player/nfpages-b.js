/* Number Fluency print pages, set B (Tim 18 Dec): four-box cards, four-box work page, number chains, two-page step practice.
   Approved designs P17 to P20 (/mnt/project-files/m-jobs/fast-facts/print/PAGE_TYPES.md). Ideas from Craig Barton's
   Fourmidable and Number Chains; the look is the house print look of nfprint.js.
   Joins nfprint.js through window.AwsajNFPrint.add(def). Paper shows levels, never grades. Nothing about students is kept. */
(function () {
  'use strict';
  const NP = window.AwsajNFPrint;
  if (!NP || !NP.add) return;
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const fmt = n => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  const num = s => +String(s).replace(/,/g, '');
  const N = '(\\d{1,3}(?:,\\d{3})+|\\d+)';   // a whole number, with or without commas
  const pickOne = (a, r) => a[Math.floor(r() * a.length)];
  const wpick = (list, r) => { const t = list.reduce((s, x) => s + x.w, 0); let v = r() * t; for (const x of list) { v -= x.w; if (v <= 0) return x; } return list[list.length - 1]; };
  const lvTag = p => p && p.level ? ((NP.K.GNAME || {})[p.grade] ? NP.K.GNAME[p.grade] + ' · ' : '') + 'Level ' + p.level : '';   // "Grade 3 · Level 5" (Tim 20 Dec)
  const isLevelName = n => /^Level \d+$/.test(n || '');

  /* ---------------------------------------------------------------- reading a fact: its sign, its numbers */
  const OPS = ['+', '−', '×', '÷'], OPNAME = { '+': 'Add', '−': 'Subtract', '×': 'Multiply', '÷': 'Divide' };
  function signOf(f) {   // the one sign of + − × ÷ in a fact, or ''
    if (f.g || f.p || f.d) return '';
    if (f.f && f.x) return '÷';
    const s = OPS.filter(o => f.t.indexOf(o) >= 0);
    return s.length === 1 ? s[0] : '';
  }
  // the six ways a one-sign fact is written; each gives [a, b, result] with the answer A put in its place
  const FORMS = OPS.map(o => [o, [['# o #', (m, A) => [m[1], m[2], A]], ['# o # = □', (m, A) => [m[1], m[2], A]], ['# o □ = #', (m, A) => [m[1], A, m[2]]],
    ['□ o # = #', (m, A) => [A, m[1], m[2]]], ['# = # o □', (m, A) => [m[2], A, m[1]]], ['# = □ o #', (m, A) => [A, m[2], m[1]]]]
    .map(([s, fn]) => [new RegExp('^' + s.replace(' o ', ' ' + (o === '+' ? '\\+' : o) + ' ').replace(/#/g, N) + '$'), fn])]);
  const R1 = new RegExp('^Double ' + N + '$'), R2 = new RegExp('^(?:Half of|½ of) ' + N + '$');
  function parse(f) {   // {op, a, b, r} for a whole-number fact, checked; null for anything else
    if (f.g || f.p || f.d || !/^[\d,]+$/.test(String(f.a))) return null;
    const A = num(f.a);
    let m;
    if ((m = R1.exec(f.t))) return num(m[1]) * 2 === A ? { op: 'double', a: num(m[1]), r: A } : null;
    if ((m = R2.exec(f.t))) return num(m[1]) === A * 2 ? { op: 'halve', a: num(m[1]), r: A } : null;
    if (f.f && f.x) return num(f.x[0]) === A * num(f.x[1]) ? { op: '÷', a: num(f.x[0]), b: num(f.x[1]), r: A } : null;
    for (const [o, list] of FORMS) for (const [re, fn] of list) {
      if (!(m = re.exec(f.t))) continue;
      const [x, y, z] = fn(m, A).map(num);
      const ok = o === '+' ? x + y === z : o === '−' ? x - y === z : o === '×' ? x * y === z : y > 0 && x === y * z;
      return ok ? { op: o, a: x, b: y, r: z } : null;
    }
    return null;
  }
  const usable = f => !f.g && !f.p && !f.d;
  const useOf = (K, f) => Object.assign({}, f, { t: K.promptOf(f) });
  const kOf = (K, f) => K.keyOf(useOf(K, f));   // as nfprint keys the used list, so twin set 2 avoids set 1

  /* ---------------------------------------------------------------- shared page bits */
  // a whole page made by the kit's sheet(), with a class of our own
  const page = (K, o, body, key, cls) => K.sheet(o, body, key).replace('<section class="sheet', '<section class="sheet ' + cls);
  const band = (L, name, hint, n, key) => `<div class="band"><span class="L">${L}</span>${esc(name)}<span class="hint">${esc(hint)}</span><span class="ps"><u>${key ? n : ''}</u> / ${n}</span></div>`;

  /* ================================================================ P17 four-box cut-out cards */
  const CARDF = (f, w, n) => usable(f) && !(f.f && f.x) && !/\d\/\d|□\/|\/□/.test(f.t + ' ' + f.a) && w(f) <= (n === 8 ? 46 : 70);   // stacked fractions are too tall for a small card
  NP.add({
    id: 'fourcards', name: 'Four-box cards', what: 'Small 2 by 2 cards to cut out: one problem for each sign. Do now or exit card.',
    sketch: '<i style="width:17px;height:24px;background:#fff;border:1px dashed #1F4E8C"></i><i style="width:17px;height:24px;background:#fff;border:1px dashed #1F4E8C"></i><i style="width:17px;height:24px;background:#fff;border:1px dashed #1F4E8C"></i><i style="width:17px;height:24px;background:#fff;border:1px dashed #1F4E8C"></i>',
    css: `.nbcards .bx.score{display:none}.nbcards .instr small{font-weight:400;color:var(--mute);margin-left:3mm;font-size:11pt}
.nbfb{flex:1;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-rows:minmax(0,1fr);min-height:0;border:1.4px dashed #6B7280}
.nbfc{min-width:0;border:1.4px dashed #6B7280;margin:-.7px;padding:3mm 4mm 3.5mm;display:flex;flex-direction:column;gap:1.4mm;min-height:0}
.nbfh{display:flex;align-items:center;gap:2mm;font:700 11pt Lexend;min-width:0}
.nbfh b{width:6.4mm;height:6.4mm;border-radius:1.4mm;background:var(--ink);color:#fff;text-align:center;line-height:6.4mm;font-size:9.5pt;flex:none}
.nbfh span{flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.nbfh em{font:700 8.5pt Lexend;font-style:normal;background:var(--blue);color:#fff;border-radius:10mm;padding:.5mm 2.4mm;white-space:nowrap}
.nbfn{font-size:9.5pt;display:flex;align-items:flex-end;gap:1.5mm}.nbfn .ln{flex:1;height:4.5mm;border-bottom:1.2px solid var(--ink)}
.nbfn .sc{font:700 10.5pt Lexend;white-space:nowrap}.nbfn .sc u{display:inline-block;min-width:8mm;border-bottom:1.3px solid var(--ink);text-decoration:none;text-align:center;color:var(--red)}
.nbfc .g{flex:1}.nbfc .g .h{font-size:11.8pt;padding:4.5mm .5mm 0 5.5mm;white-space:normal;line-height:1.5;word-spacing:0}
.nbfc .g .h .db i{width:5.6mm;height:8.4mm;font-size:13pt;line-height:8.2mm}.nbfc .g .cmp{width:8.4mm;height:8.4mm;font-size:13pt;line-height:7.6mm}
.nbfb.c8 .nbfc{padding:2mm 4mm 2.4mm;gap:1mm}.nbfb.c8 .g .h{font-size:11pt;padding-top:3.6mm;line-height:1.4}.nbfb.c8 .n{width:5.6mm;height:5.6mm;font-size:8.5pt;line-height:5.6mm;top:1mm;left:1mm}
.nbfb.c4 .g .h{font-size:14pt}.nbfc .g .c.lg .h{font-size:10.5pt;line-height:1.3;padding-top:4mm}.nbfc .g .c.lg .db i{width:5mm;height:7.6mm;font-size:12pt;line-height:7.4mm}`,
    plan(picks, opt, K) {
      const n0 = [4, 6, 8].includes(+opt.cards) ? +opt.cards : opt.small ? 4 : 6;   // PK4 and K: 4 cards (Tim 20 Dec)
      const P = picks.map(p => Object.assign({}, p, { pool: (p.facts || []).filter(f => CARDF(f, K.width, n0)) })).filter(p => K.capOf(p.pool) / K.REP >= 4);   // 4 different facts, so a card never repeats one
      if (!P.length) return { ok: false, why: 'Needs 4 or more short facts written in numbers. Clocks, money and pictures do not fit on a small card.' };
      const n = Math.max(1, Math.min(n0, P.reduce((t, p) => t + Math.floor((K.capOf(p.pool) - 1) / 4), 0), Math.floor((K.capOf(P.flatMap(p => p.pool)) - 1) / 4)));   // each fact at most twice on the sheet, also when two picks share facts
      return { ok: true, n: n * 4, cards: n, P, short: n < n0, note: n < n0 ? 'Short sheet: these picks have few different facts, so the page has ' + n + (n > 1 ? ' cards' : ' card') + ' (each fact at most twice).' : '' };
    },
    build(ctx, K) {
      const { pl, r } = ctx, n = pl.cards, seen = new Set(ctx.avoid || []), cards = [], cnt = new Map(), free = f => (cnt.get(kOf(K, f)) || 0) < K.REP;
      for (let c = 0; c < n; c++) {
        const p = pl.P.map((_, j) => pl.P[(c + j) % pl.P.length]).find(q => q.pool.filter(free).length >= 4) || pl.P[c % pl.P.length], by = {};   // a pick with room left
        p.pool.forEach(f => { const s = signOf(f); (by[s] = by[s] || []).push(f); });
        const signs = OPS.filter(o => by[o]), take = [];
        const grab = (list, last) => { const on = new Set(take.map(f => kOf(K, f))), fresh = K.shuffle(list, r).filter(f => !on.has(kOf(K, f))), ok = fresh.filter(free); const f = ok.find(f => !seen.has(kOf(K, f))) || ok.find(f => !cnt.get(kOf(K, f))) || ok[0] || (last ? fresh[0] : null); if (f) { take.push(f); seen.add(kOf(K, f)); cnt.set(kOf(K, f), (cnt.get(kOf(K, f)) || 0) + 1); } };
        if (signs.length >= 2) signs.forEach(o => grab(by[o]));
        for (let g = 0; take.length < 4 && g < 8; g++) grab(p.pool);
        const any = pl.P.flatMap(q => q.pool); while (take.length < 4) grab(any.some(f => free(f) && !take.some(x => kOf(K, x) === kOf(K, f))) ? any : p.pool, true);
        const on = new Set(take.slice(0, 4).map(signOf).filter(Boolean));   // the signs that are really on this card
        cards.push({ p, list: take.slice(0, 4), title: on.size === 4 ? 'One for each sign' : on.size >= 2 ? 'Look at the sign' : isLevelName(p.name) || p.name.length > 28 ? 'Four facts' : p.name });
      }
      const used = [], secs = [];
      cards.forEach((cd, i) => { secs.push({ L: String(i + 1), name: 'Card ' + (i + 1), from: used.length, to: used.length + 4 }); cd.list.forEach(f => used.push(useOf(K, f))); });
      const o = { title: 'Four-box cards', total: 4, instr: `Cut on the dashed lines. One card for each student.<small>Score: __ / 4 on each card.</small>`, foot: 'Four-box cards',
        tags: [n + (n > 1 ? ' cards' : ' card') + ' to cut out'].concat(n > 1 && new Set(cards.map(c => c.list.map(f => kOf(K, f)).sort().join(' '))).size === n ? ['Each card is different'] : []).concat(ctx.tags) };
      const card = (cd, i, key) => `<div class="nbfc"><div class="nbfh"><b>${i + 1}</b><span>${esc(cd.title)}</span>${lvTag(cd.p) ? `<em>${lvTag(cd.p)}</em>` : ''}</div>
<div class="nbfn">Name: <i class="ln"></i><span class="sc"><u>${key ? 4 : ''}</u> / 4</span></div>${K.grid(2, cd.list.map((f, j) => K.cell(j + 1, K.inner(f, key), K.width(f) > 40 ? 'lg' : '')), ['1fr', '1fr'], '', false)}</div>`;
      const mk = key => page(K, Object.assign({}, o, { total: 4 }), `<div class="nbfb c${n < 4 ? 4 : n}"${n < 4 ? ' style="grid-template-rows:repeat(2,minmax(0,1fr))"' : ''}>${cards.map((cd, i) => card(cd, i, key)).join('')}</div>`, key, 'nbcards');
      return { o, mk, used, secs, raw: true };
    }
  });

  /* ================================================================ P18 four-box work page */
  const size = f => { const p = parse(f); if (p) return Math.max(p.a || 0, p.b || 0, p.r || 0); const m = String(f.t).match(/\d[\d,]*/g); return m ? Math.max(...m.map(num)) : 0; };
  function exchange(f) {   // does the written method need an exchange (carry or borrow)?
    const p = parse(f); if (!p) return false;
    const A = String(p.op === '−' ? p.a : p.a), B = String(p.b || 0);
    if (p.op === '+') { for (let i = 1; i <= Math.max(A.length, B.length); i++) if ((+A[A.length - i] || 0) + (+B[B.length - i] || 0) >= 10) return true; }
    if (p.op === '−') { for (let i = 1; i <= B.length; i++) if ((+A[A.length - i] || 0) < (+B[B.length - i] || 0)) return true; }
    return false;
  }
  NP.add({
    id: 'fourwork', name: 'Four-box work page', what: 'One set of four on a full page, with squares for the written method.',
    sketch: '<b></b><i class="p" style="width:17px;height:22px;background:#E6EEF8"></i><i class="p" style="width:17px;height:22px;background:#E6EEF8"></i><i class="p" style="width:17px;height:22px;background:#E6EEF8"></i><i class="p" style="width:17px;height:22px;background:#E6EEF8"></i>',
    css: `.nbw{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:minmax(0,1fr);gap:3mm;min-height:0}
.nbwc{border:1.4px solid var(--blue);border-radius:2.5mm;display:flex;flex-direction:column;position:relative;overflow:hidden;min-height:0;background:#fff}
.nbwt{position:relative;min-height:22mm;display:flex;align-items:center;justify-content:center;border-bottom:1px solid var(--line);padding:2mm 2mm 2mm 10mm}
.nbwt .n{width:7.6mm;height:7.6mm;line-height:7.6mm;font-size:11pt;top:2mm;left:2mm}
.nbwt .h{padding:0;font-size:19pt;white-space:normal}.nbwt .h .db i{width:7mm;height:10.6mm;font-size:17pt;line-height:10.4mm}
.nbwt.long .h{font-size:14pt}.nbwt .ld{padding-top:0}
.nbsq{flex:1;min-height:0;position:relative;background-image:linear-gradient(#C9D6EA .7px,transparent .7px),linear-gradient(90deg,#C9D6EA .7px,transparent .7px);background-size:7mm 7mm;background-position:-.35px -.35px}
.nbtag{position:absolute;top:0;right:0;font-size:9pt;color:#55606C;background:#fff;padding:.4mm 2.2mm .6mm;border-radius:0 0 0 1.5mm;border-left:1px solid var(--line);border-bottom:1px solid var(--line)}`,
    plan(picks, opt, K) {
      const all = picks.flatMap(p => p.facts || []).filter(f => usable(f) && K.width(f) <= 120);
      if (all.length < 4) return { ok: false, why: 'Needs 4 or more facts written in numbers. Clocks, money and pictures do not fit.' };
      return { ok: true, n: 4, all };
    },
    build(ctx, K) {
      const { pl, r } = ctx, seen = new Set(ctx.avoid || []), by = {}, take = [];
      const uniq = [...new Map(pl.all.map(f => [kOf(K, f), f])).values()];
      uniq.forEach(f => { const s = signOf(f); (by[s] = by[s] || []).push(f); });
      const signs = OPS.filter(o => by[o]);
      // the biggest facts first: a random one from the top quarter, not one used in set 1
      const grab = list => { const s = list.filter(f => !take.includes(f)).sort((a, b) => size(b) - size(a)); if (!s.length) return; const top = K.shuffle(s.slice(0, Math.max(2, Math.ceil(s.length / 4))), r);
        const f = top.find(f => !seen.has(kOf(K, f))) || K.shuffle(s, r).find(f => !seen.has(kOf(K, f))) || top[0]; take.push(f); seen.add(kOf(K, f)); };
      if (signs.length >= 2) signs.forEach(o => grab(by[o]));
      while (take.length < 4) grab(uniq);
      const list = take.slice(0, 4), used = list.map(f => useOf(K, f));
      const ex = list.some(exchange);
      const o = { title: 'Four-box work page', instr: 'Solve all four. Show your work in the squares.' + (ex ? ' Some need an exchange.' : ''), foot: 'Four-box work page' };
      const mk = key => `<div class="nbw">${list.map((f, i) => { const s = signOf(f); return `<div class="nbwc"><div class="nbwt${K.width(f) > 52 ? ' long' : ''}"><b class="n">${i + 1}</b>${K.inner(f, key)}</div><div class="nbsq">${s ? `<span class="nbtag">${OPNAME[s]}</span>` : ''}</div></div>`; }).join('')}</div>`;
      return { o, mk, used, sprint: '' };   // four problems: no sprint line
    }
  });

  /* ================================================================ P19 number chains */
  // what the picks know: the steps (sign and number) and the biggest number used
  function stepsOf(facts) {
    const S = { '+': new Set(), '−': new Set(), '×': new Set(), '÷': new Set(), double: false, halve: false, max: 0, dmax: 0, hmax: 0, known: new Set(), starts: new Set(), part: {}, tables: new Set() };
    facts.forEach(f => {
      const p = parse(f); if (!p) return;
      S.max = Math.max(S.max, p.a || 0, p.b || 0, p.r || 0);
      if (p.op === 'double') { S.double = true; S.dmax = Math.max(S.dmax, p.a); S.known.add('double|' + p.a); S.starts.add(p.a); return; }
      if (p.op === 'halve') { S.halve = true; S.hmax = Math.max(S.hmax, p.a); S.known.add('halve|' + p.a); S.starts.add(p.a); return; }
      if (p.op === '+') { const lo = Math.min(p.a, p.b), hi = Math.max(p.a, p.b); if (lo > 0) S['+'].add(lo); if (hi > 0 && hi % 10 === 0 && lo % 10 === 0) S['+'].add(hi); S.known.add(p.a + '+' + p.b).add(p.b + '+' + p.a); }   // add the small part (both when both are round)
      if (p.op === '−') { p.b > 0 && S['−'].add(p.b); S.known.add(p.a + '−' + p.b); }
      if (p.op === '×') { [p.a, p.b].forEach(v => v > 1 && S['×'].add(v)); S.known.add(p.a + '×' + p.b).add(p.b + '×' + p.a); [[p.a, p.b], [p.b, p.a]].forEach(([t, o]) => { (S.part[t] = S.part[t] || new Set()).add(o); }); }
      if (p.op === '÷') { p.b > 1 && S['÷'].add(p.b); S.known.add(p.a + '÷' + p.b); }
      [p.a, p.b].forEach(v => v > 0 && S.starts.add(v));
    });
    Object.keys(S.part).forEach(t => { if (S.part[t].size >= 3 && +t <= 10) S.tables.add(+t); });   // a times table the level teaches: 3 or more facts
    return S;
  }
  const hasSteps = S => OPS.some(o => S[o].size) || S.double || S.halve;
  const apply = (v, op, b) => op === '+' ? v + b : op === '−' ? v - b : op === '×' ? v * b : op === '÷' ? v / b : op === 'double' ? v * 2 : v / 2;
  // Tim 20 Dec: chains use only the level's own signs and numbers. A + or − step adds a number with at most 2
  // significant digits (+ 300, + 26,000; never + 23,699); × and ÷ stay in the 10 × 10 table unless the level has the fact;
  // double and halve stay in the level's own range; running totals stay at or under the level's biggest number.
  const sig2 = b => { let v = b; while (v >= 100 && v % 10 === 0) v /= 10; return v < 100; };
  // one chain of len steps; inv = also use the inverse signs (− for +, ÷ for ×) when the picks have only one way
  // (no longer used: Tim 20 Dec, chains never add a sign the level does not teach). cnt = step counts on the sheet
  function chain(S, len, r, inv, cnt0) {
    const ops = {}; OPS.forEach(o => { ops[o] = [...S[o]].filter(b => o === '×' || o === '÷' || sig2(b)); });
    if (inv) { if (!ops['−'].length) ops['−'] = ops['+'].slice(); if (!ops['÷'].length) ops['÷'] = ops['×'].slice(); if (!ops['+'].length) ops['+'] = ops['−'].slice(); if (!ops['×'].length) ops['×'] = ops['÷'].slice(); }
    const dbl = S.double || (inv && S.halve), hlv = S.halve || (inv && S.double);
    const starts = [...S.starts].filter(v => v >= 1 && v <= S.max);
    if (!starts.length) return null;
    for (let tries = 0; tries < 400; tries++) {
      let v = pickOne(starts, r); const start = v, steps = [], cnt = {}, here = {};
      for (let i = 0; i < len; i++) {
        const c = [], last = steps[steps.length - 1];
        const push = (op, b) => { const x = apply(v, op, b); if (!Number.isInteger(x) || x <= 0 || x > S.max || x === v) return; if (last && last.op === op && last.b === b) return;
          const known = S.known.has(op === 'double' || op === 'halve' ? op + '|' + v : v + op + b);
          if ((op === '×' && !known && !(v <= 10 && b <= 10 && (S.tables.has(v) || S.tables.has(b)))) || (op === '÷' && !known && !(b <= 10 && x <= 10 && S.tables.has(b)))) return;   // × and ÷ only in the level's own tables (to 10 × 10) or facts the picks hold
          if ((op === 'double' && !known && v > S.dmax) || (op === 'halve' && !known && v > Math.max(S.hmax, 2 * S.dmax))) return;   // double and halve in the level's own range
          { const t = stepT(v, { op, b }); if ((cnt0 ? cnt0.get(t) || 0 : 0) + (here[t] || 0) >= 2) return; }   // no step more than twice on the sheet
          c.push({ op, b, x, w: (known ? 6 : 1) / (1 + 2 * (cnt[op] || 0)) / (last && last.op === op ? 3 : 1) }); };
        OPS.forEach(o => ops[o].forEach(b => push(o, b)));
        if (dbl) push('double'); if (hlv) push('halve');
        if (!c.length) break;
        const s = wpick(c, r); steps.push(s); cnt[s.op] = (cnt[s.op] || 0) + 1; here[stepT(v, s)] = (here[stepT(v, s)] || 0) + 1; v = s.x;
      }
      if (steps.length === len) { if (cnt0) { let w = start; steps.forEach(s => { const t = stepT(w, s); cnt0.set(t, (cnt0.get(t) || 0) + 1); w = s.x; }); } return { start, steps }; }
    }
    return null;
  }
  function chainFor(facts, len, r, cnt) { const S = stepsOf(facts); if (!hasSteps(S)) return null; return chain(S, len, r, false, cnt); }
  NP.chainFor = chainFor;   // the board's chain round (numfluency.js) uses the same steps as the paper
  const opText = s => s.op === 'double' ? 'double' : s.op === 'halve' ? 'halve' : s.op + ' ' + fmt(s.b);
  const stepT = (v, s) => s.op === 'double' ? 'Double ' + fmt(v) + ' = □' : s.op === 'halve' ? 'Half of ' + fmt(v) + ' = □' : fmt(v) + ' ' + s.op + ' ' + fmt(s.b) + ' = □';
  function opsLine(steps) {
    const w = { '+': 'add', '−': 'subtract', '×': 'multiply', '÷': 'divide', double: 'double', halve: 'halve' };
    const u = ['+', '−', '×', '÷', 'double', 'halve'].filter(o => steps.some(s => s.op === o)).map(o => w[o]);
    const t = u.length > 1 ? u.slice(0, -1).join(', ') + ' and ' + u[u.length - 1] : u[0];
    return t.charAt(0).toUpperCase() + t.slice(1);
  }
  NP.chainKit = { opText, stepT, opsLine, stepsOf, hasSteps, lvTag, fmt };   // for the big chains (nfbig.js)
  NP.add({
    id: 'chains', name: 'Number chains', what: 'Three chains. Each answer starts the next step. A box after every step.',
    sketch: '<i class="v" style="border-radius:50%;background:#1F4E8C;width:9px;height:9px"></i><i style="width:7px"></i><i style="width:7px"></i><i style="width:7px"></i><i class="v" style="border-radius:50%;background:#1F4E8C;width:9px;height:9px"></i><i style="width:7px"></i><i style="width:7px"></i><i style="width:7px"></i><i class="v" style="border-radius:50%;background:#1F4E8C;width:9px;height:9px"></i><i style="width:7px"></i><i style="width:7px"></i><i style="width:7px"></i>',
    css: `.nbch{flex:1;display:flex;flex-direction:column;gap:3.5mm;min-height:0}
.nbc{flex:1;border:1.4px solid var(--blue);border-radius:2.5mm;display:flex;flex-direction:column;overflow:hidden;min-height:0}
.nbchh{display:flex;align-items:center;gap:3mm;background:var(--soft);padding:1.6mm 3.5mm;font-size:10.5pt;border-bottom:1px solid var(--line);white-space:nowrap}
.nbchh b{font:700 12pt Lexend}.nbchh .tag{font-size:9pt;padding:.4mm 2.6mm}.nbchh .sc{margin-left:auto;font:700 10.5pt Lexend}
.nbchh .sc u{display:inline-block;min-width:8mm;border-bottom:1.3px solid var(--ink);text-decoration:none;text-align:center;color:var(--red)}
.nbcr{flex:1;display:flex;align-items:center;padding:0 3mm;min-height:0}.nbcr.r2{border-top:1px dashed var(--line)}
.nbstart{width:17mm;height:17mm;border-radius:50%;background:var(--blue);color:#fff;font:700 17pt/1 Lexend;display:flex;flex-direction:column;align-items:center;justify-content:center;flex:none}
.nbstart small{font:700 6.5pt Lexend;letter-spacing:.08em;text-transform:uppercase;margin-bottom:.6mm}.nbstart.lg{font-size:12pt}
.nbturn{width:17mm;font:700 8pt Lexend;color:var(--blue);text-align:center;text-transform:uppercase;letter-spacing:.06em;flex:none}
.nbst{flex:1;display:flex;align-items:center;position:relative;min-width:0}
.nbop{position:absolute;left:0;right:15mm;top:50%;margin-top:-11mm;text-align:center;font:700 13pt Andika;white-space:nowrap}.nbop.sm{font-size:11pt}
.nbarr{flex:1;height:0;border-top:2.2px solid var(--ink);margin:0 2.4mm 0 1.6mm;position:relative;min-width:5mm}
.nbarr:after{content:'';position:absolute;right:-1.6mm;top:-2.3mm;border:2mm solid transparent;border-left:3mm solid var(--ink);border-right:0}
.nbsb{min-width:15mm;height:13mm;border:2px solid var(--ink);border-radius:1.8mm;position:relative;flex:none;display:flex;align-items:center;justify-content:center;background:#fff;padding:0 1mm}
.nbsb.end{border-width:3.4px;border-color:var(--blue)}
.nbsb em{position:absolute;bottom:-5mm;left:0;right:0;text-align:center;font:400 7.5pt Lexend;color:#6B7280;font-style:normal}
.nbsb b{font:700 15pt Andika;color:var(--red)}.nbsb.w{min-width:21mm}.nbsb.w b{font-size:13pt}`,
    plan(picks, opt, K) {
      const len = [5, 8, 10].includes(+opt.steps) ? +opt.steps : 8, all = picks.flatMap(p => p.facts || []);
      if (!hasSteps(stepsOf(all))) return { ok: false, why: 'Needs whole-number facts like 7 + 5, 6 × 4, double or half.' };
      const three = () => { const cnt = new Map(); for (let k = 0; k < 3; k++) { let c = null; for (let t = 0; !c && t < 25; t++) c = chainFor(all, len, K.rng(t * 7919 + k * 131 + len), cnt); if (!c) return false; } return true; };   // three chains, no step more than twice
      if (!three()) return { ok: false, why: 'These facts do not make a chain of ' + len + ' steps with only this level\'s own signs and numbers.' };
      return { ok: true, n: 3 * len, len };
    },
    build(ctx, K) {
      const { pl, r, picks } = ctx, len = pl.len, all = picks.flatMap(p => p.facts || []);
      let C = [], cnt = new Map();
      for (let k = 0; k < 3; k++) {
        const p = picks[k % picks.length];
        let c = picks.length > 1 ? chainFor(p.facts || [], len, r, cnt) : null, who = p;
        if (!c) { c = chainFor(all, len, r, cnt); who = null; }
        for (let t = 0; !c && t < 25; t++) c = chainFor(all, len, K.rng(t * 7919 + k * 131 + len), cnt);   // a few more tries from fixed seeds, so the same code still makes the same page
        if (!c) { C = null; break; }
        C.push(Object.assign(c, { lv: who ? lvTag(who) : picks.length === 1 ? lvTag(picks[0]) : '', L: 'ABC'[k] }));
      }
      if (!C) {   // the same fixed seeds as plan(), which found three chains
        C = []; cnt = new Map();
        for (let k = 0; k < 3; k++) { let c = null; for (let t = 0; !c && t < 25; t++) c = chainFor(all, len, K.rng(t * 7919 + k * 131 + len), cnt); if (!c) return null; C.push(Object.assign(c, { lv: picks.length === 1 ? lvTag(picks[0]) : '', L: 'ABC'[k] })); }
      }
      const used = [], secs = [];
      C.forEach(c => { let v = c.start; secs.push({ L: c.L, name: 'Chain ' + c.L, from: used.length, to: used.length + len }); c.steps.forEach(s => { used.push({ t: stepT(v, s), a: fmt(s.x) }); v = s.x; }); });
      const o = { title: 'Number chains', instr: 'Start at the circle. Do one step at a time. Each answer starts the next step.', foot: 'Number chains · ' + len + ' steps' };
      const per = len <= 5 ? len : Math.ceil(len / 2);
      const draw = (c, key) => {
        const wide = c.steps.some(s => fmt(s.x).length > 4);
        const st = c.steps.map((s, i) => `<div class="nbst"><span class="nbop${opText(s).length > 6 ? ' sm' : ''}">${esc(opText(s))}</span><span class="nbarr"></span><span class="nbsb${i === len - 1 ? ' end' : ''}${wide ? ' w' : ''}"><em>${i + 1}</em>${key ? `<b>${fmt(s.x)}</b>` : ''}</span></div>`);
        const rows = [st.slice(0, per)]; if (len > per) rows.push(st.slice(per));
        return `<div class="nbc"><div class="nbchh"><b>Chain ${c.L}</b>${c.lv ? `<span class="tag lv">${c.lv}</span>` : ''}<span>${esc(opsLine(c.steps))}</span><span class="sc"><u>${key ? len : ''}</u> / ${len}</span></div>
<div class="nbcr"><span class="nbstart${fmt(c.start).length > 4 ? ' lg' : ''}"><small>Start</small>${fmt(c.start)}</span>${rows[0].join('')}</div>${rows[1] ? `<div class="nbcr r2"><span class="nbturn">Go on</span>${rows[1].join('')}${'<div class="nbst"></div>'.repeat(per - rows[1].length)}</div>` : ''}</div>`;
      };
      const mk = key => `<div class="nbch">${C.map(c => draw(c, key)).join('')}</div>`;
      return { o, mk, used, secs, sprint: '' };
    }
  });

  /* ================================================================ P20 two-page step practice */
  // the step from the picks: bonds to one number, doubles, or add and subtract; as triples a + b = c
  function stepOf(picks) {
    const all = picks.flatMap(p => p.facts || []), T = [], tot = {};
    let dbl = 0, bondForm = 0, n = 0;
    all.forEach(f => { const p = parse(f); if (!p) return;
      if (p.op === 'double') { dbl++; T.push([p.a, p.a, p.r]); return; }
      if (p.op === 'halve') { dbl++; T.push([p.r, p.r, p.a]); return; }
      if (p.op === '+') { T.push([p.a, p.b, p.r]); if (p.a === p.b) dbl++; tot[p.r] = (tot[p.r] || 0) + 1; if (/□/.test(f.t)) bondForm++; }
      else if (p.op === '−') { T.push([p.b, p.r, p.a]); tot[p.a] = (tot[p.a] || 0) + 1; }
      else return;
      n++; });
    const facts = all.filter(f => !f.g).length;
    if (T.length < 4 || T.length < facts * 0.6) return { ok: false, why: 'Step practice is for bonds, doubles, and add or subtract facts. Most of these facts are something else.' };
    const top = Object.keys(tot).map(Number).sort((a, b) => tot[b] - tot[a])[0];
    const big = Math.max(...T.map(t => t[2]));
    if (big > 20000) return { ok: false, why: 'Step practice is for numbers up to 20,000. These facts are bigger.' };
    const tens = big > 20 ? [1000, 100, 10].find(u => u < big && T.every(t => t.every(v => v % u === 0))) || 0 : 0;   // the step's unit: tens, hundreds, thousands
    let kind;
    if (dbl >= T.length * 0.6) kind = 'double';
    else if (top && tot[top] >= T.length * 0.5 && [5, 10, 20, 100, 1000].includes(top)) kind = 'bond';
    else kind = 'add';
    let tr;
    if (kind === 'bond') { const u = tens || 1; tr = []; if (top <= 20) for (let a = 1; a < top; a++) tr.push([a, top - a, top]); else T.filter(t => t[2] === top).forEach(t => tr.push(t)); if (!tr.length || top > 20) for (let a = u; a < top && tr.length < 30; a += u) if (!(top > 20) || T.some(t => t[0] === a || t[1] === a)) tr.push([a, top - a, top]); }
    else if (kind === 'double') { const ns = [...new Set(T.map(t => t[0]))].filter(x => x > 0); const mx = Math.max(...ns); tr = (mx <= 12 ? Array.from({ length: mx }, (_, i) => i + 1) : ns).map(a => [a, a, 2 * a]); }
    else tr = T.filter(t => t[0] > 0 && t[1] > 0);
    tr = [...new Map(tr.map(t => [t.join(','), t])).values()];
    if (tr.length < 4) return { ok: false, why: 'Needs at least 4 different facts of the step.' };
    const name = kind === 'bond' ? 'Bonds to ' + fmt(top) : kind === 'double' ? 'Doubles' : 'Add and subtract';
    return { ok: true, kind, top, tr, tens, name, big };
  }
  // ten frames (as nfprint's tf), enough frames for the whole c
  function tfN(red, white, cross, c) {
    const tot = red + white, frames = Math.max(1, Math.ceil(c / 10));
    let h = '';
    for (let k = 0; k < frames; k++) { let s = ''; for (let i = k * 10; i < k * 10 + 10; i++) s += `<i class="${i < red ? (cross && i >= red - cross ? 'f x' : 'f') : i < tot ? 'o' : ''}"></i>`; h += `<span class="tf">${s}</span>`; }
    return `<span class="tfs">${h}</span>`;
  }
  // a picture of a + b = c: ten frames to 20, else a bar in two parts
  function pic(K, a, b, c, kind, sub) {
    if (c <= 20) { if (kind === 'double' && a <= 6) return `<span class="dd2">${K.dotsHTML(a)}${K.dotsHTML(a)}</span>`; return sub ? tfN(c, 0, b, c) : tfN(a, kind === 'bond' ? 0 : b, 0, c); }
    // the ? is always the number the student writes: the whole for a + b and a double, the first part for c − b, the other part for a bond
    const wa = Math.max(18, Math.min(82, Math.round(a / c * 100)));
    return `<span class="nbbar"><span class="w">${kind !== 'bond' && !sub ? '?' : fmt(c)}</span><span class="pp"><span style="flex:${wa}">${sub ? '?' : fmt(a)}</span><span style="flex:${100 - wa}">${kind === 'bond' ? '?' : fmt(b)}</span></span></span>`;
  }
  NP.add({
    id: 'steppr', name: 'Step practice (2 pages)', what: 'First days of a new step. Page 1 with pictures: match, circle, fill in. Page 2 without, then fact families.',
    sketch: '<b></b><i class="p"></i><i class="p"></i><b></b><i></i><i></i><b></b><i></i><i></i>',
    css: `.nbsp .body{gap:3mm}.nbsp .sec{min-height:0}
.nbpan{flex:1;border:1.4px solid var(--blue);border-top:0;border-radius:0 0 2.5mm 2.5mm;display:flex;align-items:center;justify-content:center;min-height:0;position:relative;overflow:hidden}
.nbmatch{position:relative;width:118mm;display:flex;flex-direction:column;gap:2mm}
.nbmr{display:flex;align-items:center;gap:2.5mm}.nbmr .gap{flex:1}
.nbmb{min-width:16mm;height:10.6mm;border:2px solid var(--ink);border-radius:2mm;font:700 16pt/9.8mm Andika;text-align:center;padding:0 1.5mm;white-space:nowrap}
.nbmr .dot{width:3mm;height:3mm;border-radius:50%;background:var(--blue);flex:none}
.nbml{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.nbpairs{display:grid;grid-template-columns:repeat(4,1fr);gap:5mm 7mm;padding:0 8mm}
.nbpairs.sm{gap:2.5mm 4mm;padding:0 3mm;max-width:100%;box-sizing:border-box}.nbpairs.sm .nbpr{font-size:12.5pt;padding:1.4mm 1.6mm;white-space:normal;line-height:1.15}.nbpr{font-size:15pt;text-align:center;padding:2.2mm 3mm;border:2.4px solid transparent;border-radius:50%;white-space:nowrap}.nbpr.yes{border-color:var(--red)}
.nbsp .g.nonum .n{display:none}.nbsp .g .pic{padding-top:2.5mm}.nbsp .g .pic .h{font-size:14pt}
.nbbar{display:flex;flex-direction:column;width:34mm;font:700 11pt Andika;text-align:center}.nbbar .w{border:1.8px solid var(--ink);background:var(--soft);padding:1mm 0}
.nbbar .pp{display:flex;border:1.8px solid var(--ink);border-top:0}.nbbar .pp span{padding:1mm 0;min-width:0}.nbbar .pp span+span{border-left:1.8px solid var(--ink)}
.nbsp .tf{grid-template-columns:repeat(5,5.4mm)}.nbsp .tf i{width:5.4mm;height:5.4mm}.nbsp .two .tf{grid-template-columns:repeat(5,4.6mm)}.nbsp .two .tf i{width:4.6mm;height:4.6mm}.nbsp .two .tfs{gap:.8mm}
.nbsp .dice{grid-template-columns:repeat(3,3.4mm);padding:1.2mm;gap:.8mm}.nbsp .dice i{width:3.4mm;height:3.4mm}.nbsp .dd2{gap:2mm}
.nbsp .g .c>.h{padding:5mm 1mm 0 3mm;font-size:13pt}.nbsp .g .pic .h{padding:0;font-size:12.5pt}.nbsp .g .db i{width:5.8mm;height:8.8mm;font-size:13.5pt;line-height:8.6mm}
.nbsp .g .h{white-space:normal;line-height:1.55}.nbsp .g.sm .c>.h{font-size:12pt;padding-left:2mm}.nbsp .g.w2 .c>.h{padding:0 0 0 9mm}
.nbfams{flex:1;border:1.4px solid var(--blue);border-top:0;border-radius:0 0 2.5mm 2.5mm;display:flex;align-items:center;justify-content:space-around;min-height:0;padding:0 4mm}
.nbfam{display:flex;align-items:center;gap:6mm}
.nbtri{width:34mm;height:32mm;position:relative;background:var(--soft);border:2px solid var(--blue);border-radius:3mm;flex:none}
.nbtri span{position:absolute;font:700 16pt Andika;white-space:nowrap}.nbtri .t{top:2mm;left:0;right:0;text-align:center;font-size:20pt}.nbtri .l{bottom:2.5mm;left:4mm}.nbtri .r{bottom:2.5mm;right:4mm}
.nbtri:before,.nbtri:after{content:'';position:absolute;left:50%;top:13mm;width:2px;height:8mm;background:var(--blue);transform:rotate(28deg);transform-origin:top}.nbtri:after{transform:rotate(-28deg)}
.nbfams.sm{padding:0 2mm}.nbfams.sm .nbfam{gap:3mm}.nbfams.sm .nbtri{width:27mm;height:28mm}.nbfams.sm .nbtri span{font-size:12pt}.nbfams.sm .nbtri .t{font-size:15pt}.nbfams.sm .nbtri .l{left:2mm}.nbfams.sm .nbtri .r{right:2mm}
.nbfams.sm .nbtri:before,.nbfams.sm .nbtri:after{top:10mm;height:7mm}.nbfams.sm .nbfl .h{font-size:11.5pt}.nbfams.sm .db i{width:5mm;height:8mm;font-size:12pt;line-height:7.8mm}
.nbfl{display:flex;flex-direction:column;gap:1.6mm}.nbfl .h{padding:0;font-size:13.5pt;text-align:left}`,
    plan(picks, opt, K) { const s = stepOf(picks); if (!s.ok) return s; return Object.assign(s, { n: 38 }); },
    build(ctx, K) {
      const { pl, r } = ctx, { kind, top, name } = pl, sh = a => K.shuffle(a, r);
      // set 2 takes the facts set 1 used last
      const avoid = new Set(ctx.avoid || []), was = t => avoid.has(fmt(t[0]) + ' + ' + fmt(t[1]) + '|' + fmt(t[2]) + '|') || avoid.has(fmt(t[0]) + ' + □ = ' + fmt(t[2]) + '|' + fmt(t[1]) + '|') ? 1 : 0;
      const pool = sh(pl.tr).sort((x, y) => was(x) - was(y));
      const cyc = (k, n) => Array.from({ length: n }, (_, i) => pool[(k + i) % pool.length]);
      const F = (t, a) => ({ t, a: fmt(a) });
      const subMode = kind === 'add' && ctx.picks.flatMap(p => p.facts || []).some(f => / − /.test(f.t));
      // A match: left a, right its partner (bond), its double, or the fact's answer
      const ml = []; { const seenL = new Set(), seenR = new Set();
        for (const t of pool) { const L = kind === 'add' ? fmt(t[0]) + ' + ' + fmt(t[1]) : fmt(t[0]), R = kind === 'bond' ? t[1] : t[2];
          if (seenL.has(L) || seenR.has(R)) continue; seenL.add(L); seenR.add(R); ml.push({ t, L, R }); if (ml.length === 6) break; } }
      const order = sh(ml.map((_, i) => i)); if (order[0] === 0 && ml.length > 1) order.push(order.shift());   // right side shuffled, the example line not flat
      const mQ = m => kind === 'bond' ? F(fmt(m.t[0]) + ' + □ = ' + fmt(top), m.R) : kind === 'double' ? F('Double ' + fmt(m.t[0]) + ' = □', m.R) : F(m.L + ' = □', m.R);
      // B circle: 4 right, 4 near misses
      let T = top, good, bad;
      if (kind === 'double') { const ns = sh([...new Set(pool.map(t => t[0]))]).slice(0, 4); good = ns.map(n => [n, n]); bad = ns.map(n => [n, n + 1]); }
      else { if (kind === 'add') { const cs = sh(pool.map(t => t[2]).filter(c => c >= 5)); T = cs[0] || Math.max(...pool.map(t => t[2])); }
        let u = pl.tens && T > 20 && T % pl.tens === 0 ? pl.tens : 1; while (u > 1 && T / u - 1 < 4) u /= 10; const sp = []; for (let a = u; a < T; a += u) sp.push([a, T - a]);
        good = sh(sp).slice(0, 4); bad = sh(sp).slice(0, 4).map(([a, b], i) => [a, i % 2 && b > u ? b - u : b + u]); }
      const circ = sh(good.map(p => ({ p, yes: true })).concat(bad.map(p => ({ p, yes: false }))));
      const tT = kind === 'double' ? 'Circle the doubles. There are ' + good.length + '.' : 'Circle the pairs that make ' + fmt(T) + '. There are ' + good.length + '.';
      const cQ = c => F(kind === 'double' ? fmt(c.p[0]) + ' and ' + fmt(c.p[1]) + ': a double? Circle □' : fmt(c.p[0]) + ' and ' + fmt(c.p[1]) + ' make ' + fmt(T) + '? Circle □', 'yes');
      // C fill in with a picture
      let C = cyc(1, Math.min(5, pool.length)).map((t, i) => { const sub = subMode && i % 2 === 1;
        const q = kind === 'bond' ? F(fmt(t[0]) + ' + □ = ' + fmt(top), t[1]) : kind === 'double' ? F(fmt(t[0]) + ' + ' + fmt(t[0]) + ' = □', t[2]) : sub ? F(fmt(t[2]) + ' − ' + fmt(t[1]) + ' = □', t[0]) : F(fmt(t[0]) + ' + ' + fmt(t[1]) + ' = □', t[2]);
        return { t, q, sub, show: kind === 'bond' ? F(fmt(t[0]) + ' + □', t[1]) : q }; });   // a bond shows "6 + □" under its picture, as the approved page
      { const w = Math.max(...C.map(c => K.width(c.show))); if (w > 32) C = C.slice(0, w > 42 ? 3 : 4); }   // long facts: fewer, wider pictures
      // page 2: D and E, eight each, then two fact families
      const D = cyc(2, 8).map((t, i) => kind === 'bond' ? [F(fmt(t[0]) + ' + □ = ' + fmt(top), t[1]), F('□ + ' + fmt(t[1]) + ' = ' + fmt(top), t[0]), F(fmt(t[0]) + ' + □ = ' + fmt(top), t[1]), F(fmt(top) + ' = ' + fmt(t[0]) + ' + □', t[1])][(i + 2 * Math.floor(i / pool.length)) % 4]
        : kind === 'double' ? (i % 2 ? F('Double ' + fmt(t[0]) + ' = □', t[2]) : F(fmt(t[0]) + ' + ' + fmt(t[0]) + ' = □', t[2])) : F(fmt(t[0]) + ' + ' + fmt(t[1]) + ' = □', t[2]));
      const E = cyc(4, Math.min(8, pool.length)).map(t => kind === 'double' ? F('Half of ' + fmt(t[2]) + ' = □', t[0]) : F(fmt(t[2]) + ' − ' + fmt(t[0]) + ' = □', t[1]));
      const fams = []; for (const t of pool.filter(t => kind === 'double' || t[0] !== t[1]).concat(pool)) { if (fams.length === 2) break; if (!fams.some(f => f[2] === t[2] && (f[0] === t[0] || f[0] === t[1]))) fams.push(t); }
      while (fams.length < 2) fams.push(pool[fams.length % pool.length]);
      const famQ = t => kind === 'double' ? [F(fmt(t[0]) + ' + ' + fmt(t[0]) + ' = □', t[2]), F('Double ' + fmt(t[0]) + ' = □', t[2]), F(fmt(t[2]) + ' − ' + fmt(t[0]) + ' = □', t[0]), F('Half of ' + fmt(t[2]) + ' = □', t[0])]
        : [F(fmt(t[0]) + ' + ' + fmt(t[1]) + ' = □', t[2]), F(fmt(t[1]) + ' + ' + fmt(t[0]) + ' = □', t[2]), F(fmt(t[2]) + ' − ' + fmt(t[0]) + ' = □', t[1]), F(fmt(t[2]) + ' − ' + fmt(t[1]) + ' = □', t[0])];
      const FQ = fams.map(famQ);
      // the board marks in this order: A to F
      const used = [], secs = [], push = (L, nm, list) => { secs.push({ L, name: nm, from: used.length, to: used.length + list.length }); used.push(...list); };
      const words = kind === 'bond' ? ['Match', 'Circle', 'Fill in', 'Add to make ' + fmt(top), 'Take from ' + fmt(top), 'Fact families'] : kind === 'double' ? ['Match', 'Circle', 'Fill in', 'Double', 'Halve', 'Fact families'] : ['Match', 'Circle', 'Fill in', 'Add', 'Subtract', 'Fact families'];
      push('A', words[0], ml.slice(1).map(mQ)); push('B', words[1], circ.filter(c => c.yes).map(cQ)); push('C', words[2], C.map(c => c.q));
      push('D', words[3], D); push('E', words[4], E); push('F', words[5], FQ.flat());
      const n1 = secs[2].to, n2 = used.length - n1;
      const o = { title: name + ': practice', npages: 2, foot: name + ' · step practice', instr: '' };
      const hintA = kind === 'bond' ? 'Join two numbers that make ' + fmt(top) + '. One is done for you.' : kind === 'double' ? 'Join each number to its double. One is done for you.' : 'Join each fact to its answer. One is done for you.';
      const hintC = pl.big <= 20 ? (kind === 'double' && Math.max(...C.map(c => c.t[0])) <= 6 ? 'Count both groups.' : 'Use the ten frame.') : 'Use the bar.';
      const q = (x, key) => K.across(x, key);
      const mw = L => Math.max(16, Math.max(...L.map(x => x.length)) * 3.4 + 5);   // box width (mm) for the longest label
      const cellQ = (i, x, key) => K.cell(i, `<div class="h">${q(x, key)}</div>`);
      const two = C.some(c => c.t[2] > 10 && c.t[2] <= 20 && !(kind === 'double' && c.t[0] <= 6));   // any picture with two frames (picks can mix small and big facts)   // two ten frames in a picture
      const p1 = key => {
        const bw = mw(ml.map(m => m.L)), rw = mw(ml.map(m => fmt(m.R))), bs = w => ` style="width:${w}mm"`;
        const rows = ml.map((m, i) => `<div class="nbmr"><span class="nbmb"${bs(bw)}>${esc(m.L)}</span><i class="dot"></i><span class="gap"></span><i class="dot"></i><span class="nbmb"${bs(rw)}>${esc(fmt(ml[order[i]].R))}</span></div>`).join('');
        const y = i => ((i + 0.5) / ml.length * 100).toFixed(2);
        const line = (i, col, k) => { const j = order.indexOf(i); return `<line x1="0" y1="${y(i)}" x2="100" y2="${y(j)}" stroke="${col}" stroke-width="2.4" vector-effect="non-scaling-stroke"${k ? ` data-k="${fmt(ml[i].R)}" data-r="${j}"` : ''}/>`; };
        const svg = `<svg class="nbml" viewBox="0 0 100 100" preserveAspectRatio="none" style="left:${bw + 4}mm;width:${118 - bw - rw - 8}mm">${line(0, '#1F4E8C')}${key ? ml.slice(1).map((_, i) => line(i + 1, '#C8102E', 1)).join('') : ''}</svg>`;
        const match = `<div class="nbmatch">${rows}${svg}</div>`;
        const pl8 = Math.max(...circ.map(c => (fmt(c.p[0]) + fmt(c.p[1])).length + 5));
        const pairs = `<div class="nbpairs${pl8 > 10 ? ' sm' : ''}" style="grid-template-columns:repeat(${pl8 <= 10 ? 4 : pl8 <= 12 ? 3 : 2},minmax(0,1fr))">${circ.map(c => `<span class="nbpr${key && c.yes ? ' yes' : ''}"${key && c.yes ? ' data-k="yes"' : ''}>${fmt(c.p[0])} and ${fmt(c.p[1])}</span>`).join('')}</div>`;
        const fill = K.grid(C.length, C.map((c, i) => K.cell(i + 1, `<div class="pic">${pic(K, c.t[0], c.t[1], c.t[2], kind, c.sub)}<div class="h">${q(c.show, key)}</div></div>`)), ['1fr'], 'nonum', false);
        const oo = Object.assign({}, o, { total: n1, tags: ctx.tags.concat('Page 1 of 2'), instr: kind === 'bond' ? 'Two numbers that make ' + fmt(top) + ' are a bond.' : kind === 'double' ? 'A double is a number added to itself.' : 'Two parts make a whole.', foot: o.foot + ' · page 1 of 2' });
        return page(K, oo, `<div class="sec" style="flex:95 1 0"><div class="band"><span class="L">A</span>${words[0]}<span class="hint">${esc(hintA)}</span><span class="ps"><u>${key ? ml.length - 1 : ''}</u> / ${ml.length - 1}</span></div><div class="nbpan">${match}</div></div>
<div class="sec" style="flex:50 1 0">${band('B', words[1], tT, good.length, key)}<div class="nbpan">${pairs}</div></div>
<div class="sec${two ? ' two' : ''}" style="flex:${two ? 62 : 48} 1 0">${band('C', words[2], hintC, C.length, key)}${fill}</div>`, key, 'nbsp');
      };
      // eight facts in 4 columns; long ones a bit smaller, or 2 columns
      const gridQ = (L, n0, key) => { const w = Math.max(...L.map(x => K.width(x))), cols = w > 47 ? 2 : 4;
        return K.grid(cols, L.map((x, i) => cellQ(i + n0, x, key)), Array(Math.max(1, Math.ceil(L.length / cols))).fill('1fr'), 'insec' + (w > 37 && cols === 4 ? ' sm' : cols === 2 ? ' w2' : ''), false); };
      const p2 = key => {
        const fam = FQ.map((qs, k) => { const t = fams[k]; return `<div class="nbfam"><div class="nbtri"><span class="t">${fmt(t[2])}</span><span class="l">${fmt(t[0])}</span><span class="r">${fmt(t[1])}</span></div><div class="nbfl">${qs.map(x => `<div class="h">${q(x, key)}</div>`).join('')}</div></div>`; }).join('');
        const oo = Object.assign({}, o, { pg: o.pg + 1, total: n2, tags: ctx.tags.concat('Page 2 of 2'), instr: 'Now use what you know. No pictures this time.', foot: o.foot + ' · page 2 of 2' });
        const hD = kind === 'bond' ? 'Find the missing number.' : kind === 'double' ? 'Add the number to itself.' : 'Add.', hE = kind === 'bond' || kind === 'add' ? 'Subtract.' : 'Find half.';
        return page(K, oo, `<div class="sec" style="flex:2 1 0">${band('D', words[3], hD, 8, key)}${gridQ(D, 1, key)}</div>
<div class="sec" style="flex:2 1 0">${band('E', words[4], hE, E.length, key)}${gridQ(E, 9, key)}</div>
<div class="sec" style="flex:2.6 1 0">${band('F', words[5], kind === 'double' ? 'One double gives 4 facts.' : 'One fact gives 4 facts.', 8, key)}<div class="nbfams${Math.max(...FQ.flat().map(x => K.width(x))) > 44 ? ' sm' : ''}">${fam}</div></div>`, key, 'nbsp');
      };
      const mk = key => p1(key) + p2(key);
      return { o, mk, used, secs, raw: true };
    }
  });
})();
