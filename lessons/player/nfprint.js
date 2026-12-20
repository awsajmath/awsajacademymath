/* Number Fluency practice sheets (M2 part 2, Tim 13-18 Dec). Loaded by numfluency.js when its Print tab opens.
   Makes A4 sheets from the skills the teacher picked, in the approved print look
   (/mnt/project-files/m-jobs/fast-facts/print/: Name and Date, page circle, bolt mark, title, skill and level pills,
   time and score boxes, one bold line, a thin blue grid with big blue circled numbers, an answer key page).
   Page types: across (one skill, or mixed when several picks), stacked (vertical grid), runs (one sign per block of rows),
   sections (one band per pick; a pick with a hint is a strategy band), division three ways, picture facts (Support).
   Options: problems (20/30/40/fill the page), timer (sprint strip), answer key, twin sets, a set code that prints the
   same problems again. Paper shows levels, never grades. Nothing about students is kept.
   API: window.AwsajNFPrint = { TYPES, plan(type, picks, opt), doc(type, picks, opt), open(type, picks, opt) }
     picks: [{ name, level, facts: [{t, a, f, x, d, p}] }] (each pick's whole pool)
     opt: { count: 'fit'|20|30|40, timer: 0|30|60|120|180|300 (seconds), key: bool, keys: 'each'|'end'|'none', sets: 1-10, code: number, fonts: url,
       week: bool (5 sets named Monday to Friday), beat: bool, secret: bool, fold: bool (homework half page), qrUrl: code => url } */
(function () {
  'use strict';
  if (window.AwsajNFPrint) return;
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  function rng(seed) { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  const shuffle = (arr, r) => { const a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const BODY = 224;    // mm of page left for problems (A4 less the top, head, line and foot)
  const TIMES = { 30: '30 seconds', 60: '1 minute', 120: '2 minutes', 180: '3 minutes', 300: '5 minutes' };

  const TYPES = [
    { id: 'across', name: 'Across the page', what: 'One skill fills the page. Several picks are shuffled into a mixed review.' },
    { id: 'stacked', name: 'Stacked facts', what: 'Numbers one above the other, answer under the line.' },
    { id: 'runs', name: 'Runs', what: 'Each sign gets its own rows. “Look at the sign.”' },
    { id: 'sections', name: 'Sections', what: 'One band for each pick (A, B, C), each with its own score.' },
    { id: 'div3', name: 'Division three ways', what: 'The ÷ sign, the bracket and the fraction bar.' },
    { id: 'pics', name: 'Picture facts', what: 'Ten frames, dots and arrays. Support, 12 facts.' },
  ];
  /* more page types live in their own files (nfpages-*.js) and join through add(def):
     def = { id, name, what, css?, plan(picks, opt, K) -> {ok, n, why?, ...}, build(ctx, K) -> {o, mk, used, secs?, shape?, sprint?, raw?} }
     ctx = { picks, opt, pl, setNo, avoid, r, code, tags, time, space, sprint, go, names, one }
     raw: mk(key) returns whole <section class="sheet"> pages (half pages, cards); otherwise mk(key) is the body inside sheet(). */
  const EXT = {}, XCSS = [];
  function add(def) { if (EXT[def.id]) return; EXT[def.id] = def; TYPES.push({ id: def.id, name: def.name, what: def.what, sketch: def.sketch || '' }); if (def.css) XCSS.push(def.css); }

  /* ---------------------------------------------------------------- reading a fact */
  const VERT = /^(\d[\d,]*) ([+−×]) (\d[\d,]*)$/;
  const num = s => +String(s).replace(/,/g, '');
  const isVert = f => VERT.test(f.t) && /^[\d,]+$/.test(f.a) && !f.f;
  function divOf(f) {   // [dividend, divisor, answer] for a whole-number division fact
    let m = f.x && f.f ? [null, f.x[0], f.x[1]] : /^(\d[\d,]*) ÷ (\d[\d,]*)$/.exec(f.t);
    if (!m) return null;
    const a = num(m[1]), b = num(m[2]);
    return b && a % b === 0 && String(a / b) === String(num(f.a)) ? [m[1], m[2], f.a] : null;
  }
  // the prompt with one □ for the answer
  function promptOf(f) {
    if (f.t.indexOf('□') >= 0) return f.t;
    if (f.d || f.p) return '□';
    if (/^Round /.test(f.t)) return f.t + '. □';
    return f.t + ' = □';
  }
  const isCmp = f => /^[<>=]$/.test(f.a);
  const FRT = /(\d+|□)\/(\d+|□)/g;   // "3/4", "□/8", "2/□" in a prompt: drawn stacked
  const isFrA = v => /^\d+\/\d+$/.test(v);
  function box(a, key) {
    const v = String(a), plain = v.replace(/,/g, '');
    if (isFrA(v)) { const [n, d] = v.split('/'); return `<span class="fr fb"><b>${box(n, key)}</b><b>${box(d, key)}</b></span>`; }   // a fraction answer: top box over bottom box
    if (/^\d{1,2}:\d\d$/.test(v)) return `<span class="db">${v.split('').map(d => d === ':' ? '<b class="co">:</b>' : `<i>${key ? d : ''}</i>`).join('')}</span>`;
    if (/^\d+$/.test(plain)) return `<span class="db">${plain.split('').map(d => `<i>${key ? d : ''}</i>`).join('')}</span>`;
    return `<span class="db t" style="min-width:${Math.max(11, v.length * 3.4 + 4)}mm"><i>${key ? esc(v) : ''}</i></span>`;
  }
  const cmp = (a, key) => `<span class="cmp">${key ? esc(a) : ''}</span>`;
  const frac = (n, d) => `<span class="fr"><b>${esc(n)}</b><b>${esc(d)}</b></span>`;
  function dotsHTML(n) {   // a dice face up to 6, a ten frame above
    if (n <= 6) { const pos = { 1: [5], 2: [4, 6], 3: [1, 5, 9], 4: [1, 3, 7, 9], 5: [1, 3, 5, 7, 9], 6: [1, 3, 4, 6, 7, 9] }[n] || []; let h = ''; for (let i = 1; i <= 9; i++) h += `<i${pos.includes(i) ? '' : ' class="no"'}></i>`; return `<span class="dice">${h}</span>`; }
    return tf(n, 0);
  }
  function tf(red, white, cross) {   // ten frames: red counters, then white ones; cross = how many red are crossed out
    const tot = red + white, frames = Math.max(1, Math.ceil(tot / 10));
    let h = '';
    for (let k = 0; k < frames; k++) {
      let c = '';
      for (let i = k * 10; i < k * 10 + 10; i++) c += `<i class="${i < red ? (cross && i >= red - cross ? 'f x' : 'f') : i < tot ? 'o' : ''}"></i>`;
      h += `<span class="tf">${c}</span>`;
    }
    return `<span class="tfs">${h}</span>`;
  }
  // the answer spaces drawn into the prompt; key = answers in red
  function across(f, key) {
    if (f.f === 'bar' && f.x) return `<span class="bigfr">${frac(f.x[0], f.x[1])}</span> = ${box(f.a, key)}`;
    const p = promptOf(f);
    return esc(p).replace(FRT, (m, n, d) => frac(n, d).replace('"fr"', '"fr fx"')).split('□').join(isCmp(f) ? cmp(f.a, key) : box(f.a, key)).replace(/½/g, frac(1, 2));
  }
  function ldiv(dd, dv, a, key) { return `<div class="ld"><div class="q">${key ? esc(a) : ''}</div><div class="row"><span class="dv">${esc(dv)}</span><span class="dd">${esc(dd)}</span></div></div>`; }
  function vf(f, key) { const m = VERT.exec(f.t); return `<div class="vf"><div class="r1">${esc(m[1])}</div><div class="r2"><span class="op">${m[2]}</span>${esc(m[3])}</div><div class="ans">${key ? esc(f.a) : ''}</div></div>`; }
  // one cell's inside and its smallest height (mm)
  // time and money pictures: the house clock at its 4.5 cm paper size, riyal notes from the Number Fluency panel
  function gPic(g) {
    if (g.k === 'clock' && window.AwsajClock) return window.AwsajClock.clockSVG(g.h, g.m, { size: '45mm' });
    if (g.k === 'money' && window.AwsajNF && window.AwsajNF.notesSVG) return window.AwsajNF.notesSVG(g.v, g.c);
    if (g.k === 'frac' && window.AwsajNF && window.AwsajNF.fracSVG) return window.AwsajNF.fracSVG(g);
    return '';
  }
  const gq = f => f.t.replace(/^[^?]*\?\s*/, '');
  function inner(f, key) {
    if (f.g) return `<div class="pic gp ${f.g.k}"><div class="svg"${f.g.k === 'money' ? ` style="width:${Math.min(4, mN(f.g)) * 19 + 2}mm;max-width:100%"` : ''}>${gPic(f.g)}</div><div class="h">${gq(f).split('□').map(esc).join(box(f.a, key))}</div></div>`;
    if (f.f === 'bracket' && f.x) return ldiv(f.x[0], f.x[1], f.a, key);
    if (f.p) return `<div class="pic"><div class="svg">${f.p}</div><div class="h">${box(f.a, key)}</div></div>`;
    if (f.d) return `<div class="pic">${dotsHTML(f.d)}<div class="h">${box(f.a, key)}</div></div>`;
    return `<div class="h">${across(f, key)}</div>`;
  }
  const mN = g => (g.v || []).length + (g.c || []).length;   // notes and coins in a money picture
  // money: the picture on the left, the answer on the right (Tim 19 Dec), so a row is only as tall as the notes
  const rowMin = f => f.g ? (f.g.k === 'clock' ? 62 : f.g.k === 'frac' ? 64 : 12 + 10.5 * Math.ceil(mN(f.g) / 4)) : f.f === 'bracket' ? 27 : (f.p || f.d) ? 36 : f.f === 'bar' ? 21 : isFrA(String(f.a)) ? 32 : /\d\/\d|□\/|\/□/.test(f.t) ? 24 : 17;
  // width (mm) of an across prompt at 13.5pt Andika (measured: digits and signs 2.79, space 1.28 + .3 word space)
  const CW = { ' ': 1.58, ',': 1.51, '.': 1.49, '½': 3.72 };
  function width(f) {
    if (f.g) return f.g.k === 'clock' ? 52 : f.g.k === 'frac' ? 46 : 19 * Math.min(4, mN(f.g)) + 8 + (/dh/.test(f.t) ? 6 : 9) + String(f.a).replace(/\D/g, '').length * 6.3 + 4;
    if (f.p || f.d || f.f === 'bracket') return 30;
    if (f.f === 'bar') return 28;
    const t = promptOf(f).replace(FRT, (m, n, d) => n === '□' || d === '□' ? '□' : n.length >= d.length ? n : d).replace('□', ''), fa = isFrA(String(f.a)) ? String(f.a).split('/').sort((x, y) => y.length - x.length)[0] : String(f.a), dig = isCmp(f) ? 0 : fa.replace(/,/g, '').length;
    let w = 0; for (const ch of t) w += CW[ch] || (/[A-Z]/.test(ch) ? 3.0 : 2.75);
    const v = fa;
    return w + (isCmp(f) ? 11.6 : /^[\d,]+$/.test(v) ? dig * 6.3 + 3.5 : Math.max(11, v.length * 3.4 + 4) + 2);
  }
  // columns from the 60th-percentile width; a longer fact takes 2 (or more) columns
  const COLW = { 4: 38, 3: 53.5, 2: 84.5, 1: 177 };   // room for words in one column (column less the number circle)
  function colsFor(fs) {
    const w = fs.map(width).sort((a, b) => a - b), p = w[Math.floor((w.length - 1) * 0.6)];
    return p <= COLW[4] ? 4 : p <= COLW[3] ? 3 : p <= COLW[2] ? 2 : 1;
  }
  const spanOf = (f, cols) => { const w = width(f), cw = 186 / cols; for (let s = 1; s < cols; s++) if (w <= s * cw - 8.5) return s; return cols; };
  const minFor = (fs, cols) => Math.max(...fs.map(f => rowMin(f) + (width(f) > 177 ? 9 : 0)));
  // pack facts into rows of cols units; take a later fact to fill a gap, so rows stay full and numbers read in order
  // budget = mm of height; a row is as tall as its tallest fact needs
  function pack(list, cols, budget) {
    const q = list.map(f => ({ f, s: spanOf(f, cols) })), rows = [];
    let used = 0;
    while (q.length) {
      let left = cols; const row = [], took = [];
      for (let i = 0; i < q.length && left > 0; ) { if (q[i].s <= left) { left -= q[i].s; took.push(i); row.push(q.splice(i, 1)[0]); } else i++; }
      const h = rowH(row);
      if (used + h > budget + 0.01) break;
      used += h; rows.push(row);
    }
    return rows;
  }
  // twin set 2: the same shape as set 1 (same skill and width at each place), new facts
  function twinRows(shape, pools, cols, r, avoid) {
    const P = pools.map(f => shuffle(f, r)), seen = new Set(avoid);
    return shape.map(row => row.map(({ k, s, m }) => {
      const pool = P[k] || P[0], fits = f => spanOf(f, cols) <= s && rowMin(f) <= (m || 99);
      const f = pool.find(f => !seen.has(keyOf(f)) && spanOf(f, cols) === s && fits(f)) || pool.find(f => !seen.has(keyOf(f)) && fits(f)) || pool.find(fits) || pool[0];
      seen.add(keyOf(f));
      return { f: Object.assign({ k }, f), s };
    }));
  }
  const rowH = row => Math.max(...row.map(x => rowMin(x.f) + (width(x.f) > 177 ? 9 : 0)));
  // row heights that share out the space (at most 1.9 times the smallest), so few rows stay a friendly size
  // full pages share the real space by fr units (a long skill pill can take a second line), short ones keep mm
  function heights(rows, space) { const m = rows.map(rowH), t = m.reduce((a, b) => a + b, 0), k = space / t; return k >= 1.9 ? m.map(x => x * 1.9) : m.map(x => x + 'fr'); }
  const units = (fs, cols) => fs.reduce((t, f) => t + spanOf(f, cols), 0) / fs.length;

  /* ---------------------------------------------------------------- drawing facts from the picks */
  // n facts taking turns across pools, random, no fact twice while the pools allow, no two the same answer in a row
  function draw(pools, n, r, avoid, order) {
    const P = pools.map(f => shuffle(f, r)), at = P.map(() => 0), out = [], seen = new Set(avoid || []);
    for (let i = 0; i < n; i++) {
      const k = order ? order[i] : i % P.length, pool = P[k];
      if (!pool || !pool.length) continue;
      let pick = null;
      for (let tries = 0; tries < P[k].length * 2 && !pick; tries++) {
        const pool = P[k];
        if (at[k] >= pool.length) { P[k] = shuffle(pool, r); at[k] = 0; }   // a new order each time round the pool
        const f = P[k][at[k]++], key = f.t + '|' + f.a + '|' + (f.d || '') + (f.p ? f.p.length : '');
        const last = out[out.length - 1];
        if ((seen.has(key) && tries < pool.length) || (last && last.a === f.a && tries < pool.length - 1 && pool.length > 2)) continue;
        seen.add(key); pick = Object.assign({ k }, f);
      }
      if (!pick) pick = Object.assign({ k }, pool[Math.floor(r() * pool.length)]);
      out.push(pick);
    }
    return out;
  }
  const keyOf = f => f.t + '|' + f.a + '|' + (f.d || '') + (f.p ? f.p.length : '');

  /* ---------------------------------------------------------------- picture facts */
  const PICKINDS = [
    ['count', 'How many?', 'Count. Write the number.'],
    ['make10', 'Make 10', 'How many more to fill the frame?'],
    ['double', 'Doubles', 'Count both groups.'],
    ['add', 'Add', 'Red counters and white counters.'],
    ['take', 'Take away', 'Some are crossed out. Count what is left.'],
    ['array', 'Arrays', 'Count the rows of dots.'],
  ];
  function picKind(f) {
    if (f.d || f.p) return 'count';
    let m;
    if ((m = /^(\d+) \+ □ = 10$/.exec(f.t)) || (m = /^□ \+ (\d+) = 10$/.exec(f.t))) return 'make10';
    if ((m = /^Double (\d+)$/.exec(f.t)) && +m[1] <= 6) return 'double';
    if ((m = /^(\d+) \+ (\d+)$/.exec(f.t))) { if (m[1] === m[2] && +m[1] <= 6) return 'double'; if (+m[1] + +m[2] <= 10) return 'add'; }
    if ((m = /^(\d+) − (\d+)$/.exec(f.t)) && +m[1] <= 10) return 'take';
    if ((m = /^(\d+) × (\d+)$/.exec(f.t)) && +m[1] <= 5 && +m[2] <= 6 && +m[1] > 0 && +m[2] > 0) return 'array';
    return null;
  }
  function picture(f, kind) {
    let m;
    if (kind === 'count') return f.p ? `<div class="svg">${f.p}</div>` : dotsHTML(f.d);
    if (kind === 'make10') { m = /(\d+)/.exec(f.t); return tf(+m[1], 0); }
    if (kind === 'double') { m = /(\d+)/.exec(f.t); return `<span class="dd2">${dotsHTML(+m[1])}${dotsHTML(+m[1])}</span>`; }
    if (kind === 'add') { m = /^(\d+) \+ (\d+)$/.exec(f.t); return tf(+m[1], +m[2]); }
    if (kind === 'take') { m = /^(\d+) − (\d+)$/.exec(f.t); return tf(+m[1], 0, +m[2]); }
    if (kind === 'array') { m = /^(\d+) × (\d+)$/.exec(f.t); let h = ''; for (let i = 0; i < +m[1]; i++) h += '<span>' + '<i></i>'.repeat(+m[2]) + '</span>'; return `<span class="arr2">${h}</span>`; }
    return '';
  }
  function picFact(f, key) {
    const kind = f.kind, t = kind === 'double' && /^Double/.test(f.t) ? (() => { const n = /(\d+)/.exec(f.t)[1]; return n + ' + ' + n; })() : f.t;
    const g = Object.assign({}, f, { t });
    const prompt = kind === 'count' ? box(f.a, key) : across(g, key);
    return `<div class="pic">${picture(f, kind)}<div class="h">${prompt}</div></div>`;
  }

  /* ---------------------------------------------------------------- page parts */
  const BOLT = '<svg viewBox="0 0 24 24" width="100%" height="100%"><path d="M13.5 2 5 13.5h5.5L9.5 22 19 9.8h-5.6z" fill="#F6C96A"/></svg>';
  const WATCH = '<svg viewBox="0 0 24 24" width="100%" height="100%" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="14" r="7.5"/><path d="M12 14V10M9.5 2.8h5M12 3v3.4M18.3 7.2l1.4-1.4"/></svg>';
  function levelTag(picks) {
    const ls = [...new Set(picks.map(p => p.level).filter(Boolean))].sort((a, b) => a - b);
    if (!ls.length) return '';
    if (ls.length === 1) return 'Level ' + ls[0];
    if (ls.length === 2) return 'Levels ' + ls[0] + ' and ' + ls[1];
    return 'Levels ' + ls[0] + ' to ' + ls[ls.length - 1];
  }
  function head(o, key) {
    const time = o.time ? `<div class="bx time"><span class="lb">Time</span><span class="tv"><i class="ic">${WATCH}</i>${o.time}</span><span class="tn">Stop when the timer stops.</span></div>` : '';
    const score = `<div class="bx score"><span class="lb">Score</span><span class="sv">${key ? `<u class="kv">${o.total}</u>` : '<u></u>'} / ${o.total}</span></div>`;
    return `<div class="top"><div class="nd">${key ? '<b class="fort">For the teacher</b>' : '<span>Name:</span><i class="ln" style="width:74mm"></i><span class="dt">Date:</span><i class="ln" style="width:30mm"></i>'}</div><div class="pg">${o.pg}</div></div>
<div class="head"><div class="hl"><div class="brand"><i class="mark">${BOLT}</i>Number Fluency<span class="cd">Code ${esc(o.code)}</span></div>
<h1>${esc(o.title)}${key ? '<span class="keytag">Answer key</span>' : ''}</h1>
<div class="tags">${o.tags.map(t => `<span class="tag${/^Levels? /.test(t) ? ' lv' : /^Set |day$/.test(t) ? ' set' : ''}">${esc(t)}</span>`).join('')}</div></div>
<div class="hr">${o.qr && !key ? `<div class="qr" title="Scan to mark this sheet on the board">${o.qr}<span>Mark it</span></div>` : ''}${time}${score}</div></div>
<div class="instr">${key ? 'The same page with the answers in red.' : o.instr}</div>`;
  }
  // opt.topic (CCSS ladders, Tim 20 Dec option B): the topic of the week as a short strip in the foot, beside the ladder's facts
  const topicFoot = t => t ? `<span class="tw"><b>Topic of the week</b> ${esc(t.weeks)}: ${esc(t.name)}${t.ex && t.ex.length ? ' · Try ' + esc(t.ex[0]) : ''}</span>` : '';
  const foot = (o, key) => `<div class="foot"><span>Number Fluency · ${esc(o.foot)} · code ${esc(o.code)}${key ? ' · answer key' : ''}</span>${o.topic ? topicFoot(o.topic) : '<span>Awsaj Academy</span>'}</div>`;
  const sheet = (o, body, key) => `<section class="sheet${key ? ' key' : ''}">${head(o, key)}<div class="body">${body}</div>${foot(o, key)}</section>`;
  const cell = (n, h, cls, span) => `<div class="c${cls ? ' ' + cls : ''}"${span > 1 ? ` style="grid-column:span ${span}"` : ''}><b class="n">${n}</b>${h}</div>`;
  function grid(cols, cells, rowH, cls, flex) {
    if (Array.isArray(rowH) && typeof rowH[0] === 'string') { flex = true; }
    const rows = Array.isArray(rowH) ? `grid-template-rows:${rowH.map(h => typeof h === 'string' ? 'minmax(0,' + h + ')' : h.toFixed(1) + 'mm').join(' ')}` : `grid-auto-rows:${flex ? '1fr' : rowH.toFixed(1) + 'mm'}`;
    return `<div class="g${cls ? ' ' + cls : ''}" style="--c:${cols};${rows};${flex ? 'flex:1' : 'flex:none'}">${cells.join('')}</div>`;
  }
  // rows fill the space when they are many; few rows keep a friendly height and leave the rest white
  function rowsH(space, rows, min) { const h = space / rows; return h > min * 1.9 ? { h: min * 1.9, flex: false } : { h, flex: true }; }
  function sec(L, name, hint, n, flex, inside) {
    if (inside === undefined) { inside = flex; flex = 0; }
    return `<div class="sec"${flex ? ` style="flex:${flex.toFixed(1)} 1 0"` : ''}><div class="band"><span class="L">${L}</span>${esc(name)}<span class="hint">${esc(hint)}</span><span class="ps"><u></u> / ${n}</span></div>${inside}</div>`;
  }

  /* ---------------------------------------------------------------- plan: what a page type can make from these picks */
  function want(opt, cap) { return opt.count === 'fit' || !opt.count ? cap : Math.min(+opt.count, cap); }
  // paper options (Tim 19 Dec): a "Beat my score" strip and a Secret word strip take room from the problems
  const SECRET_T = ['across', 'stacked', 'runs', 'sections'];
  const DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'];
  const STAR = '<svg viewBox="0 0 24 24" width="100%" height="100%" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M12 2.5l2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4l-5.9 3.1 1.2-6.5L2.5 9.4l6.6-.9z"/></svg>';
  const BEAT = `<div class="sprintbar beatbar"><span>Last time: <i class="ln"></i></span><span>Today: <i class="ln"></i></span><span class="bst"><i class="st">${STAR}</i>Color the star if you beat your score.</span></div>`;
  // Secret word: some answers each give a letter; the letters spell a kind word (only the teacher's key shows it)
  const WORDS = { 3: ['SUN', 'FUN', 'JOY', 'WIN', 'TOP', 'ACE', 'YES'], 4: ['STAR', 'COOL', 'HERO', 'GOAL', 'KIND', 'BEST', 'GLOW'], 5: ['SMILE', 'HAPPY', 'BRAVE', 'SUPER', 'GREAT', 'SHINE', 'PROUD', 'SMART'], 6: ['BRIGHT', 'STRONG', 'WINNER', 'LEADER', 'FRIEND', 'THINKS'] };
  function secretPick(list, r) {
    const ok = list.map((f, i) => ({ i, a: String(f.a) })).filter(x => x.a.length <= 6 && !/\s/.test(x.a));
    const byA = new Map(); shuffle(ok, r).forEach(x => { if (!byA.has(x.a)) byA.set(x.a, x); });
    const k = Math.min(6, byA.size); if (k < 3) return null;
    const pick = [...byA.values()].slice(0, k).sort((a, b) => a.i - b.i), ws = WORDS[k], word = ws[Math.floor(r() * ws.length)];
    const used = new Set(pick.map(x => x.a)), spare = 'BCDFGJKMPQVXZ'.split('').filter(c => !word.includes(c));
    const fakes = [];
    for (const x of pick) { const n = +x.a.replace(/,/g, ''); if (!isFinite(n) || /[^\d,]/.test(x.a)) continue; for (const d of [1, -1, 10, -10, 2]) { const v = (n + d).toLocaleString('en-US'); if (n + d >= 0 && !used.has(v) && fakes.length < 3) { used.add(v); fakes.push(v); break; } } }
    const table = shuffle(pick.map((x, j) => ({ a: x.a, L: word[j] })).filter((e, j, A) => A.findIndex(y => y.a === e.a) === j).concat(fakes.map((v, j) => ({ a: v, L: spare[j % spare.length] }))), r);
    return { word, idx: pick.map(x => x.i), table };
  }
  function secretHTML(sw, key) {
    return `<div class="secret"><div class="swl"><div class="swh"><b class="swt">Secret word${key ? ': ' + esc(sw.word) : ''}</b><span class="swi">Find each answer in the table. Write its letter.</span></div>
<div class="swb">${sw.idx.map((i, j) => `<span class="sb"><b class="n">${i + 1}</b><u>${key ? esc(sw.word[j]) : ''}</u></span>`).join('')}</div></div>
<div class="swk">${sw.table.map(e => `<span><b>${esc(e.a)}</b><i>${esc(e.L)}</i></span>`).join('')}</div></div>`;
  }
  function qrSVG(url) {   // vendor/qrcode.min.js (MIT, Kazuhiko Arase), loaded by numfluency.js when the QR option is on
    if (!window.qrcode || !url) return '';
    try { const q = window.qrcode(0, 'L'); q.addData(url); q.make(); const n = q.getModuleCount(); let d = '';
      for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (q.isDark(y, x)) d += `M${x + 2} ${y + 2}h1v1h-1z`;
      return `<svg viewBox="0 0 ${n + 4} ${n + 4}" xmlns="http://www.w3.org/2000/svg" shape-rendering="crispEdges"><rect width="${n + 4}" height="${n + 4}" fill="#fff"/><path d="${d}" fill="#111"/></svg>`; } catch (e) { return ''; }
  }
  const xH = (type, o) => ((o.timer || o.beat) ? 14 : 0) + (o.secret && SECRET_T.includes(type) ? 30 : 0);
  function plan(type, picks, opt) {
    opt = opt || {};
    if (EXT[type]) { if (!picks.some(p => (p.facts || []).length)) return { ok: false, why: 'Pick a skill first.' }; return EXT[type].plan(picks, opt, K); }
    if (type === 'each') { const ps = picks.map(p => plan('across', [p], opt)); return ps.some(x => x.ok) ? { ok: true } : ps[0] || { ok: false, why: 'Pick a skill first.' }; }
    const all = picks.flatMap(p => p.facts || []);
    const space = BODY - xH(type, opt);
    if (!all.length) return { ok: false, why: 'Pick a skill first.' };
    if (type === 'across') {
      const cols = colsFor(all), min = all.reduce((t, f) => t + rowMin(f), 0) / all.length + 1, maxRows = Math.floor(space / min), cap = Math.floor(maxRows * cols / units(all, cols));
      return { ok: true, cols, min, maxRows, cap, n: want(opt, Math.min(cap, 56)) };
    }
    if (type === 'stacked' || type === 'runs') {
      const pools = picks.map(p => (p.facts || []).filter(isVert));
      const v = pools.flat();
      if (!v.length) return { ok: false, why: 'Needs facts like 7 + 5 or 6 × 4. These picks have none.' };
      const ops = [...new Set(v.map(f => VERT.exec(f.t)[2]))];
      const len = Math.max(...v.map(f => Math.max(...VERT.exec(f.t).slice(1, 4).filter((x, i) => i !== 1).map(s => s.length), f.a.length)));
      const cols = len >= 6 ? 5 : len >= 5 ? 6 : 8, cap = cols * Math.floor(space / 31);
      if (type === 'stacked') return { ok: true, cols, cap, n: want(opt, cap), pools, note: v.length < all.length ? 'Only the facts that stack are used.' : '' };
      if (ops.length < 2) return { ok: false, why: 'Needs two signs (like + and −). These picks have only ' + ops[0] + '.' };
      const maxRows = Math.floor(space / 31), wantN = want(opt, cap);
      let per = Math.max(1, Math.round(wantN / cols / ops.length));
      while (per * ops.length > maxRows && per > 1) per--;
      const use = ops.slice(0, Math.floor(maxRows / per));
      return { ok: true, cols, ops: use, per, n: per * use.length * cols, byOp: use.map(o => v.filter(f => VERT.exec(f.t)[2] === o)) };
    }
    if (type === 'sections') {
      if (picks.length < 2) return { ok: false, why: 'Pick 2 to 6 skills or levels. Each gets its own band.' };
      const S = picks.map(p => { const fs = p.facts || [], cols = colsFor(fs); return { cols, min: minFor(fs, cols), rows: 1 }; });
      S.forEach((x, i) => { x.u = units(picks[i].facts, x.cols); x.per = Math.max(1, Math.floor(x.cols / x.u)); });
      const used = () => S.reduce((s, x) => s + x.rows * x.min + 11.5, 0), cnt = () => S.reduce((s, x) => s + x.rows * x.per, 0);
      if (used() > space) return { ok: false, why: 'Too many bands for one page. Take a pick out.' };
      const target = want(opt, 56);
      for (let k = 0, grew = true; grew && cnt() < target; ) {
        grew = false;
        for (let j = 0; j < S.length && cnt() < target; j++) { const x = S[(k + j) % S.length]; x.rows++; if (used() > space || cnt() > target + x.per - 1) x.rows--; else grew = true; }
        k++;
      }
      return { ok: true, S, n: cnt() };
    }
    if (type === 'div3') {
      const d = all.map(f => (f = divOf(f)) && f).filter(Boolean);
      if (!d.length) return { ok: false, why: 'Needs division facts. Pick a level or skill with ÷.' };
      const uniq = [...new Map(d.map(x => [x.join('|'), x])).values()];
      return { ok: true, n: 30, div: uniq, note: uniq.length < 30 ? 'Some facts come back in a new way.' : '' };
    }
    if (type === 'pics') {
      const by = {}; all.forEach(f => { const k = picKind(f); if (k) (by[k] = by[k] || []).push(Object.assign({ kind: k }, f)); });
      const kinds = PICKINDS.filter(k => by[k[0]] && by[k[0]].length).sort((a, b) => by[b[0]].length - by[a[0]].length).slice(0, 3);
      if (!kinds.length) return { ok: false, why: 'Needs small facts with a picture: counting, make 10, doubles, add or take away within 10, small arrays.' };
      PICKINDS.forEach(k => { if (!kinds.includes(k)) delete by[k[0]]; });
      const order = PICKINDS.filter(k => kinds.includes(k));
      const rows = order.length === 1 ? [3] : order.length === 2 ? [2, 1] : [1, 1, 1];
      return { ok: true, n: 12, kinds: order, rows, by };
    }
    return { ok: false, why: 'Unknown page.' };
  }

  /* ---------------------------------------------------------------- build the sheets */
  function build(type, picks, opt, setNo, avoid) {
    const pl = plan(type, picks, opt); if (!pl.ok) return null;
    const code = (opt.codeStr || 'NF-' + String(opt.code || 1000)) + (opt.sets > 1 ? '-' + setNo : '');
    const r = rng((opt.code || 1000) * 7919 + setNo * 104729 + type.length * 31);
    const names = picks.map(p => p.name), one = picks.length === 1;
    const sk = names.filter(n => !/^Level \d+$/.test(n));   // a ladder level is told by the level pill
    const tags = sk.slice(0, 4).concat(sk.length > 4 ? ['and ' + (sk.length - 4) + ' more'] : []);
    const lt = levelTag(picks); if (lt) tags.push(lt);
    if (opt.sets > 1) tags.push(opt.week && opt.sets === 5 ? DAYS[setNo - 1] : 'Set ' + setNo + ' of ' + opt.sets);   // a week pack names the days
    const time = opt.timer ? TIMES[opt.timer] : '';
    const space = BODY - xH(type, opt);
    const sprint = opt.timer ? '<div class="sprintbar"><span>I got to number <i class="ln"></i></span><span>Right: <i class="ln"></i></span><span>My best so far: <i class="ln"></i></span></div>' : opt.beat ? BEAT : '';
    const go = opt.timer ? ' Start at 1. Go across each row.' : '';
    const used = [];
    if (EXT[type]) {
      const B = EXT[type].build({ picks, opt, pl, setNo, avoid, r, code, tags, time, space, sprint, go, names, one }, K);
      if (!B) return null;
      Object.assign(B.o, { total: B.o.total || B.used.length, tags: B.o.tags || tags, time: B.o.time != null ? B.o.time : time, code });
      return { o: B.o, mk: B.mk, sprint: B.sprint != null ? B.sprint : sprint, used: B.used, n: B.used.length, shape: B.shape || null, secs: B.secs || null, raw: !!B.raw };
    }
    let o, mk, shape = null, secs = null;   // secs: [{L, name, from, to}] for marking on the board
    if (type === 'across') {
      const pools = picks.map(p => p.facts || []);
      const mixed = !one;
      let rowsA;
      if (opt.shape) rowsA = twinRows(opt.shape, pools, pl.cols, r, avoid);
      else {
        let list = draw(pools, opt.count === 'fit' || !opt.count ? pl.cap + 12 : pl.n, r, avoid);
        if (mixed) list = shuffle(list, r);
        rowsA = pack(list, pl.cols, space);
        if (opt.count === 'fit' || !opt.count) { /* keep whole rows only */ } else { let c = 0; rowsA = rowsA.map(rw => rw.filter(x => c++ < pl.n)).filter(rw => rw.length); }
        if (rowsA.length > 1 && rowsA[rowsA.length - 1].reduce((t, x) => t + x.s, 0) < pl.cols && (opt.count === 'fit' || !opt.count)) rowsA.pop();
      }
      shape = rowsA.map(rw => { const m = rowH(rw); return rw.map(x => ({ k: x.f.k || 0, s: x.s, m })); });
      const cells = rowsA.flat(), list = cells.map(x => x.f); used.push(...list);
      const hs = heights(rowsA, space);
      o = { title: one ? (/^Level \d+$/.test(names[0]) ? 'Fluency facts' : names[0]) : 'Mixed review', instr: (mixed ? 'Look at each problem. Pick your method. Solve.' : 'Solve. Write one digit in each space.') + go, foot: one ? names[0] : 'Mixed review' };
      mk = key => grid(pl.cols, cells.map((x, i) => cell(i + 1, inner(x.f, key), width(x.f) > 177 ? 'wrap' : '', x.s)), hs, '', false);
    } else if (type === 'stacked') {
      const list = draw(pl.pools.filter(p => p.length), pl.n, r, avoid, opt.order); used.push(...list);
      const rows = Math.ceil(list.length / pl.cols), rh = rowsH(space, rows, 31);
      const signs = [...new Set(list.map(f => VERT.exec(f.t)[2]))];
      o = { title: one && !/^Level \d+$/.test(names[0]) ? names[0] : 'Stacked facts', instr: (signs.length > 1 ? 'Look at the sign. ' : '') + 'Write the answer under the line.' + go, foot: (one ? names[0] : 'Stacked facts') + ' · stacked' };
      mk = key => grid(pl.cols, list.map((f, i) => cell(i + 1, vf(f, key))), rh.h, space / rows < 40 ? 'v7' : '', rh.flex);
    } else if (type === 'runs') {
      const list = []; pl.byOp.forEach(p => list.push(...draw([p], pl.per * pl.cols, r, avoid)));
      used.push(...list);
      const rows = pl.per * pl.ops.length, rh = rowsH(space, rows, 31);
      secs = pl.ops.map((op, i) => ({ L: 'ABCDEF'[i], name: 'Runs: ' + op, from: i * pl.per * pl.cols, to: (i + 1) * pl.per * pl.cols }));
      o = { title: 'Runs: ' + pl.ops.join(' ') , instr: 'Look at the sign. Solve.' + go, foot: 'Runs ' + pl.ops.join(' ') };
      mk = key => grid(pl.cols, list.map((f, i) => cell(i + 1, vf(f, key), i % (pl.per * pl.cols) < pl.cols && i >= pl.cols ? 'runtop' : '')), rh.h, space / rows < 40 ? 'v7' : '', rh.flex);
    } else if (type === 'sections') {
      let n0 = 0;
      shape = [];
      const parts = pl.S.map((s, i) => { let rw;
        if (opt.shape) rw = twinRows(opt.shape[i], [picks[i].facts], s.cols, r, avoid);
        else { rw = pack(draw([picks[i].facts], s.rows * s.cols + 6, r, avoid), s.cols, s.rows * s.min); if (rw.length > 1 && rw[rw.length - 1].reduce((t, x) => t + x.s, 0) < s.cols) rw.pop(); }
        shape.push(rw.map(row => { const m = rowH(row); return row.map(x => ({ k: 0, s: x.s, m })); }));
        const cells = rw.flat(), list = cells.map(x => x.f); used.push(...list); const start = n0; n0 += list.length; return { s, rw, list, cells, start }; });
      const mins = parts.map(p => p.rw.map(rowH)), all_ = mins.flat().reduce((t, x) => t + x, 0), k = Math.min(1.9, (space - parts.length * 11.5) / all_);
      secs = parts.map((p, i) => ({ L: 'ABCDEF'[i], name: names[i], from: p.start, to: p.start + p.list.length }));
      const byS = picks.every(p => p.hint);   // Sections by strategy (numfluency.js stratPicks): each band has its strategy's hint and example
      o = byS ? { title: 'Strategy sections', instr: 'One strategy in each section. Read the example at the top, then use it.' + go, foot: 'Sections · ' + names.join(', ') } : { title: 'Sections', instr: 'Do one section at a time. Read the line at the top of each section.' + go, foot: 'Sections · ' + names.join(', ') };
      mk = key => parts.map((p, i) => { const h = k >= 1.9 ? mins[i].map(x => x * 1.9) : mins[i].map(x => x + 'fr');
        return sec('ABCDEF'[i], names[i], picks[i].hint || 'Solve.', p.list.length, k >= 1.9 ? 0 : mins[i].reduce((a, b) => a + b, 0) + 9, grid(p.s.cols, p.cells.map((x, j) => cell(p.start + j + 1, inner(x.f, key), width(x.f) > 177 ? 'wrap' : '', x.s)), h, 'insec' + (p.s.cols <= 2 ? ' wide' : ''), false)); }).join('');
    } else if (type === 'div3') {
      const pool = shuffle(pl.div, r), take = k => Array.from({ length: 10 }, (_, i) => pool[(k * 10 + i) % pool.length]);
      const A = take(0), B = take(pool.length >= 20 ? 1 : 0), C = take(pool.length >= 30 ? 2 : 0);
      if (pool.length < 20) { shuffle(B, r); shuffle(C, r); }
      [A, B, C].forEach((s, j) => s.forEach(x => used.push(Object.assign({ t: x[0] + ' ÷ ' + x[1], a: x[2] }, j ? { f: j === 1 ? 'bracket' : 'bar', x: [x[0], x[1]] } : {}))));
      secs = [['A', 'With the ÷ sign'], ['B', 'With the bracket'], ['C', 'With the fraction bar']].map((x, j) => ({ L: x[0], name: x[1], from: j * 10, to: j * 10 + 10 }));
      o = { title: 'Division three ways', instr: 'Every problem is a division. It can be written three ways.' + go, foot: 'Division three ways' };
      const h = ['1fr', '1fr'], lg = [A, B, C].flat().some(x => String(x[0]).length > 4) ? ' long' : '';
      mk = key => sec('A', 'With the ÷ sign', 'Divide.', 10, 1, grid(5, A.map((x, i) => cell(i + 1, `<div class="h stk">${esc(x[0])} ÷ ${esc(x[1])} =<br>${box(x[2], key)}</div>`)), h, 'insec' + lg, false))
        + sec('B', 'With the bracket', 'How many times does the small number go in? Write on top.', 10, 1, grid(5, B.map((x, i) => cell(i + 11, ldiv(x[0], x[1], x[2], key))), h, 'insec' + lg, false))
        + sec('C', 'With the fraction bar', 'The bar means divide.', 10, 1, grid(5, C.map((x, i) => cell(i + 21, `<div class="h stk"><span class="bigfr">${frac(x[0], x[1])}</span> =<br>${box(x[2], key)}</div>`)), h, 'insec' + lg, false));
    } else if (type === 'pics') {
      let n0 = 0;
      const parts = pl.kinds.map((k, i) => { const list = draw([pl.by[k[0]]], pl.rows[i] * 4, r, avoid); used.push(...list); const st = n0; n0 += list.length; return { k, list, st, rows: pl.rows[i] }; });
      const h = r_ => Array(r_).fill('1fr');
      secs = parts.map((p, i) => ({ L: 'ABC'[i], name: p.k[1], from: p.st, to: p.st + p.list.length }));
      o = { title: 'Picture facts', instr: 'Look at the picture. Then write the number.' + go, foot: 'Picture facts' };
      tags.push('Support');
      mk = key => parts.map((p, i) => sec('ABC'[i], p.k[1], p.k[2], p.list.length, p.rows, grid(4, p.list.map((f, j) => cell(p.st + j + 1, picFact(f, key))), h(p.rows), 'insec bigp', false))).join('');
    }
    if (opt.secret && SECRET_T.includes(type)) { const sw = secretPick(used, rng((opt.code || 1000) * 31 + setNo * 977)), base = mk; if (sw) mk = key => base(key) + secretHTML(sw, key); }
    o.total = used.length; o.tags = tags; o.time = time; o.code = code;
    return { o, mk, sprint, used, n: used.length, shape, secs };
  }

  function doc(type, picks, opt) {
    opt = Object.assign({ count: 'fit', timer: 0, key: true, sets: 1, code: 1000 }, opt || {});
    if (opt.keys === 'none') opt.key = false;
    const atEnd = opt.key && opt.keys === 'end';   // 19 Dec (Tim): the answer keys after each set, or all together at the end
    // a page for each pick (Tim 18 Dec): each skill on its own across page, each with its key; pages numbered on
    if (type === 'each') {
      const parts = picks.map((p, i) => doc('across', [p], Object.assign({}, opt, { keys: atEnd ? 'each' : opt.keys, code: (opt.code || 1000) + i, codeStr: opt.codeEach ? opt.codeEach[i] : null }))).filter(Boolean);
      if (!parts.length) return null;
      let pg = 0;
      const pages = parts.map(d => d.html.match(/<\/div>(<section[\s\S]*)<\/body>/)[1]).join('').replace(/<div class="pg">\d+<\/div>/g, m => { return m; });
      // number the student sheets 1, 2, 3 and give each key the number of its sheet
      const secs = pages.split('<section class="sheet').slice(1).map(sec => { const key = /^ key/.test(sec); if (!key) pg++; return { key, h: '<section class="sheet' + sec.replace(/<div class="pg">\d+<\/div>/, '<div class="pg">' + pg + '</div>') }; });
      const out = atEnd ? secs.filter(x => !x.key).concat(secs.filter(x => x.key)).map(x => x.h).join('') : secs.map(x => x.h).join('');
      const n = parts.reduce((t, d) => t + d.n, 0), np = parts.reduce((t, d) => t + d.pages, 0);
      return { n, items: parts.flatMap(d => d.items), pages: np, html: parts[0].html.replace(/<div class="tools">[\s\S]*<\/body>/, `<div class="tools"><button onclick="print()">Print or save as PDF</button> &nbsp; ${np} A4 pages: a page for each skill${opt.key ? (atEnd ? ', then all the answer keys' : ', each followed by its answer key') : ''}.</div>${out}</body>`) };
    }
    const out = [], keys = [], items = []; let avoid = [], pg = 1, order = null, shape = null, n = 0;
    const K_ = atEnd ? keys : out;
    for (let s = 1; s <= (opt.sets || 1); s++) {
      const B = build(type, picks, Object.assign({}, opt, { order, shape }), s, avoid);
      if (!B) return null;
      // twin sets: set 2 takes the same skill at each place, new numbers
      order = B.used.map(f => f.k || 0); shape = B.shape; avoid = avoid.concat(B.used.map(keyOf)); if (s === 1) n = B.n;
      B.o.pg = pg; pg += B.o.npages || 1; if (opt.topic) B.o.topic = opt.topic; if (opt.qrUrl) B.o.qr = qrSVG(opt.qrUrl(B.o.code)); items.push({ code: B.o.code, title: B.o.title, list: B.used, secs: B.secs });
      if (B.raw) { out.push(B.mk(false)); if (opt.key) K_.push(B.mk(true)); continue; }
      out.push(sheet(B.o, B.sprint + B.mk(false), false));
      if (opt.key) K_.push(sheet(Object.assign({}, B.o, { pg: B.o.pg }), B.sprint.replace(/<i class="ln"><\/i>/g, '<i class="ln"></i>') + B.mk(true), true));
    }
    const sets = opt.sets || 1; out.push(...keys);
    const pages = out.join(''), np = (pages.match(/<section class="sheet/g) || []).length || out.length;
    const what = !opt.key ? '' : sets > 1 ? (atEnd ? ': the sets, then all the answer keys' : ': each set, then its answer key') : ': the sheet, then its answer key';
    return { n, items, pages: np, html: `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Number Fluency practice sheet</title><style>${css(opt.fonts || '')}</style></head><body><div class="tools"><button onclick="print()">Print or save as PDF</button> &nbsp; ${np} A4 ${np > 1 ? 'pages' : 'page'}${what}.</div>${pages}</body></html>` };
  }
  function open(type, picks, opt) {
    const D = doc(type, picks, opt); if (!D) { if (opt && opt.win) opt.win.close(); return null; }
    const w = (opt && opt.win) || window.open('', '_blank'); if (!w) return D;
    w.document.write(D.html); w.document.close();
    return D;
  }

  function css(F) {
    return `@font-face{font-family:Andika;src:url('${F}andika-latin-400-normal.woff');font-weight:400}
@font-face{font-family:Andika;src:url('${F}andika-latin-700-normal.woff');font-weight:700}
@font-face{font-family:Lexend;src:url('${F}lexend-latin-400-normal.woff');font-weight:400}
@font-face{font-family:Lexend;src:url('${F}lexend-latin-700-normal.woff');font-weight:700}
*{box-sizing:border-box;margin:0;padding:0}
:root{--blue:#1F4E8C;--soft:#E6EEF8;--ink:#1C2733;--mute:#55606C;--line:#9DB4D6;--red:#C8102E;--gold:#F6C96A}
html,body{background:#E9E6DF}
body{font-family:Andika,'DejaVu Sans',sans-serif;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact}
@page{size:A4;margin:0}
.tools{padding:10px;font:15px Lexend,system-ui;text-align:center}.tools button{font:700 16px Lexend,system-ui;padding:10px 18px;border-radius:10px;border:2px solid #1F4E8C;background:#1F4E8C;color:#fff;cursor:pointer}
.sheet{width:210mm;height:297mm;margin:0 auto 10px;padding:9mm 12mm 7mm;display:flex;flex-direction:column;page-break-after:always;break-after:page;overflow:hidden;position:relative;background:#fff}
@media print{html,body{background:#fff}.tools{display:none}.sheet{margin:0}}
.top{display:flex;justify-content:space-between;align-items:flex-start;height:11mm}
.nd{display:flex;align-items:flex-end;gap:2mm;font-size:11pt;padding-top:4mm}
.nd .ln{display:inline-block;border-bottom:1.2px solid var(--ink);height:5mm}.nd .dt{margin-left:6mm}
.fort{font-family:Lexend;font-size:11pt}
.pg{width:11mm;height:11mm;border-radius:50%;background:var(--blue);color:#fff;font:700 15pt/11mm Lexend;text-align:center;flex:none}
.head{display:flex;justify-content:space-between;align-items:flex-end;gap:5mm;border-bottom:2.4px solid var(--ink);padding:1.5mm 0 2.5mm}
.brand{font:700 8.5pt Lexend;letter-spacing:.09em;text-transform:uppercase;color:var(--blue);display:flex;align-items:center;gap:1.6mm}
.brand .cd{margin-left:3mm;font:700 9pt Lexend;letter-spacing:.02em;text-transform:none;color:var(--ink);border:1.2px dashed var(--blue);border-radius:1.4mm;padding:.4mm 2mm;white-space:nowrap}
.mark{width:5mm;height:5mm;background:var(--ink);border-radius:1.2mm;display:inline-block;padding:.6mm}
h1{font:700 19pt/1.15 Lexend;margin:1mm 0 1.6mm;display:flex;align-items:center;gap:3mm;flex-wrap:wrap}
.keytag{font:700 9pt Lexend;letter-spacing:.09em;text-transform:uppercase;background:var(--red);color:#fff;border-radius:1.3mm;padding:1mm 2.4mm}
.tags{display:flex;gap:1.8mm;flex-wrap:wrap}
.tag{font:400 9.5pt Lexend;border:1.2px solid var(--line);border-radius:10mm;padding:.7mm 3mm;color:var(--ink);background:#fff}
.tag.lv{background:var(--blue);border-color:var(--blue);color:#fff;font-weight:700}
.tag.set{background:var(--gold);border-color:#C99A2E;font-weight:700}
.hr{display:flex;gap:2.5mm;flex:none}
.bx{border:2px solid var(--blue);border-radius:2.5mm;padding:1.4mm 3mm 1.8mm;min-width:31mm;display:flex;flex-direction:column;background:#fff}
.bx.time{background:var(--soft)}
.lb{font:700 7.5pt Lexend;letter-spacing:.1em;text-transform:uppercase;color:var(--blue)}
.tv{font:700 13pt Lexend;display:flex;align-items:center;gap:1.4mm;margin-top:.8mm;white-space:nowrap}.tv .ic{width:5.2mm;height:5.2mm;color:var(--blue)}
.tn{font-size:8.5pt;color:var(--mute);white-space:nowrap}
.sv{font:700 15pt Lexend;margin-top:.6mm;white-space:nowrap}
.sv u{display:inline-block;min-width:11mm;border-bottom:1.6px solid var(--ink);text-decoration:none;text-align:center;height:7mm;vertical-align:bottom}
.sv u.kv{color:var(--red);border:0}
.instr{font-size:12.5pt;font-weight:700;padding:2.2mm 0}
.body{flex:1;min-height:0;display:flex;flex-direction:column;gap:2.5mm}
.qr{display:flex;flex-direction:column;align-items:center;justify-content:center;font:700 6.5pt Lexend;color:var(--blue);letter-spacing:.04em;text-transform:uppercase;gap:.4mm}.qr svg{width:17mm;height:17mm;display:block}
.beatbar .bst{display:flex;align-items:center;gap:2mm;margin-left:auto;color:var(--mute);font-size:10.5pt}.beatbar .st{width:7mm;height:7mm;color:#C99A2E;display:inline-block}
.secret{flex:none;height:27.5mm;display:flex;gap:4mm;align-items:stretch;border:1.6px solid var(--blue);border-radius:2.5mm;padding:2mm 3.5mm;background:#F7F9FC}
.swl{display:flex;flex-direction:column;gap:1.2mm;min-width:0}.swh{display:flex;align-items:baseline;gap:3mm;white-space:nowrap}.swt{font:700 12pt Lexend;color:var(--blue)}.swi{font-size:9.5pt;color:var(--mute)}
.swb{display:flex;gap:3mm;margin-top:auto}.sb{display:flex;flex-direction:column;align-items:center;gap:.8mm}.sb u{width:10mm;height:10mm;border:2px solid var(--ink);border-radius:1.6mm;background:#fff;text-decoration:none;font:700 16pt/9.6mm Lexend;text-align:center;color:var(--red)}
.sb .n{position:static;width:6mm;height:6mm;line-height:6mm;font-size:8.5pt}
.swk{margin-left:auto;display:grid;grid-template-columns:repeat(3,auto);gap:1.2mm 3mm;align-content:center;font-size:11pt}.swk span{display:flex;align-items:center;gap:1.5mm;white-space:nowrap}.swk b{font-weight:700;min-width:9mm;text-align:right}.swk i{font:700 12pt Lexend;font-style:normal;width:7mm;height:7mm;line-height:7mm;text-align:center;border-radius:1.4mm;background:var(--blue);color:#fff}
.foot{display:flex;justify-content:space-between;font-size:7.5pt;color:#6B7280;padding-top:2mm;margin-top:auto}
.foot>span:not(.tw){white-space:nowrap;flex:0 0 auto}.foot .tw{flex:0 1 auto;min-width:0;margin:-0.8mm 3mm;padding:0.3mm 1.5mm;line-height:1.1;border:0.4mm solid #1A1614;border-radius:1.5mm;background:#FFF4CF;color:#1A1614;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.foot .tw b{font-weight:800}
.g{display:grid;grid-template-columns:repeat(var(--c),minmax(0,1fr));background:#fff;border:1.4px solid var(--blue);border-radius:2.5mm;overflow:hidden;min-height:0}
.c{background:#fff;outline:.5px solid var(--line);position:relative;display:flex;align-items:center;justify-content:center;min-width:0;min-height:0}
.c.runtop{border-top:2.4px solid var(--blue)}
.n{position:absolute;top:1.5mm;left:1.5mm;width:6.6mm;height:6.6mm;border-radius:50%;background:var(--blue);color:#fff;font:700 9.5pt/6.6mm Lexend;text-align:center}
.key .pg{background:var(--red)}
.vf{font-size:22pt;line-height:1.12;min-width:17mm;padding-left:7mm;text-align:right;margin-top:3mm;font-variant-numeric:tabular-nums}
.vf .r2{position:relative;border-bottom:2.2px solid var(--ink);padding-bottom:.3mm}
.vf .op{position:absolute;left:-7mm;font-weight:700}
.vf .ans{height:11mm;color:var(--red);font-weight:700;padding-top:.6mm}
.g.v7 .vf{font-size:20pt}.g.v7 .vf .ans{height:9.5mm}
.h{font-size:13.5pt;text-align:center;padding:4.5mm 1mm 0 7mm;word-spacing:.3mm;line-height:1.35;white-space:nowrap}
.g .c.wrap .h{white-space:normal}
.h.stk{padding:6mm 1mm 0;line-height:1.5}.h.stk .db{margin-top:1mm}
.h .db,.h .cmp{margin:0 1mm;vertical-align:middle}
.db{display:inline-flex;border:2px solid var(--ink);border-radius:1.6mm;background:#fff;vertical-align:middle;overflow:hidden;flex:none}
.db i{font-style:normal;width:6.3mm;height:9.6mm;font:700 15pt/9.4mm Andika;text-align:center;color:var(--red)}
.db i+i{border-left:1.2px dashed #888}
.db.t i{width:auto;flex:1;padding:0 1.5mm;white-space:nowrap}
.cmp{display:inline-block;width:9.6mm;height:9.6mm;border:2px solid var(--ink);border-radius:50%;font:700 15pt/8.8mm Andika;text-align:center;color:var(--red);flex:none}
.fr{display:inline-flex;flex-direction:column;align-items:center;font-size:.78em;line-height:1.05;vertical-align:middle;margin:0 .5mm}
.fr b{font-weight:400;padding:0 .8mm}.fr b:first-child{border-bottom:1.6px solid currentColor}
.bigfr{font-size:18pt}
.long .bigfr{font-size:14pt}.long .h{font-size:12pt}.long .ld{font-size:14pt}
.ld{display:flex;flex-direction:column;align-items:flex-end;font-size:17pt;padding-top:3mm}
.ld .q{height:8.5mm;color:var(--red);font-weight:700;padding-right:1.5mm;min-width:12mm;text-align:right;border:1.4px dashed #9AA3AE;border-radius:1.2mm;margin-bottom:1mm;line-height:8mm}
.key .ld .q{border-color:transparent}
.ld .row{display:flex;align-items:flex-end}.ld .dv{padding-right:1.6mm}
.ld .dd{border-top:2.2px solid var(--ink);border-left:2.2px solid var(--ink);border-radius:0 0 0 2.5mm/0 0 0 6mm;padding:0 1.5mm 0 2.2mm;min-width:12mm;text-align:right}
.sec{display:flex;flex-direction:column;min-height:0}
.band{display:flex;align-items:center;gap:3mm;background:var(--blue);color:#fff;border-radius:2.5mm 2.5mm 0 0;padding:1.3mm 3mm;font:700 11.5pt Lexend;height:9mm}
.band .L{width:6.6mm;height:6.6mm;border-radius:1.4mm;background:#fff;color:var(--blue);text-align:center;line-height:6.6mm;flex:none}
.band .hint{font:400 10.5pt Andika;flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.band .ps{font:700 10.5pt Lexend;background:#fff;color:var(--ink);border-radius:1.4mm;padding:.5mm 2.5mm;white-space:nowrap}
.band .ps u{display:inline-block;width:8mm;border-bottom:1.3px solid var(--ink);text-decoration:none}
.sec .g{border-radius:0 0 2.5mm 2.5mm;border-top:0}
.body>.sec+.sec{margin-top:0}
.sprintbar{display:flex;gap:8mm;font-size:11.5pt;border:1.4px solid var(--line);border-radius:2.5mm;padding:2mm 4mm;background:#F7F5F1;flex:none}
.sprintbar .ln{display:inline-block;border-bottom:1.2px solid var(--ink);width:18mm;height:5mm;vertical-align:bottom}
.pic{display:flex;flex-direction:column;align-items:center;gap:1.6mm;padding-top:5mm}
.pic .h{padding:0}
.pic .svg svg{width:auto;height:17mm;max-width:38mm;display:block}
.pic.gp.clock .svg svg{width:45mm;height:45mm;max-width:none}.pic.gp.frac .svg svg{height:22mm;width:auto;max-width:40mm}.pic.gp.frac .svg svg.bar{height:auto;width:40mm}.fr.fx{font-size:1em}.fr.fb{font-size:1em;margin:0 1mm}.fr.fb b{padding:.6mm .8mm}.fr.fb .db{margin:0}.pic.gp.money{flex-direction:row;justify-content:center;gap:5mm;padding-top:3.5mm}.pic.gp.money .svg svg{height:auto;width:100%;max-width:80mm}.pic.gp.money .h{white-space:nowrap}.pic.gp{padding-top:4mm}.db b.co{font:700 15pt/9.4mm Andika;padding:0 .6mm;border-left:1.2px dashed #888}.db b.co+i{border-left:1.2px dashed #888}.pic.gp .h{padding:0}
.tfs{display:flex;flex-direction:column;gap:1.2mm}
.tf{display:grid;grid-template-columns:repeat(5,6.2mm);border:1.6px solid var(--ink);background:var(--ink);gap:1px}
.tf i{width:6.2mm;height:6.2mm;background:#fff;position:relative}
.tf i.f:after,.tf i.o:after{content:'';position:absolute;inset:.8mm;border-radius:50%;background:#D62828;border:1.2px solid #7A1414}
.tf i.o:after{background:#fff;border:1.6px solid var(--ink)}
.tf i.x:before{content:'';position:absolute;left:50%;top:-.6mm;bottom:-.6mm;width:1.6px;background:var(--ink);transform:rotate(45deg);z-index:2}
.g.bigp .tf{grid-template-columns:repeat(5,8mm)}.g.bigp .tf i{width:8mm;height:8mm}.g.bigp .h{font-size:16pt}
.g.bigp .db i{width:8mm;height:11mm;line-height:10.6mm;font-size:17pt}
.dd2{display:flex;gap:4mm}
.dice{display:grid;grid-template-columns:repeat(3,4.2mm);gap:1mm;border:1.4px solid var(--line);border-radius:2mm;padding:1.6mm}
.dice i{width:4.2mm;height:4.2mm;border-radius:50%;background:var(--blue)}.dice i.no{visibility:hidden}
.arr2{display:flex;flex-direction:column;gap:1.2mm}.arr2 span{display:flex;gap:1.2mm}.arr2 i{width:5mm;height:5mm;border-radius:50%;background:#D62828;border:1.2px solid #7A1414}` + XCSS.join('\n');
  }

  // the kit the page files build with
  const K = { esc, rng, shuffle, draw, keyOf, box, cmp, frac, across, inner, promptOf, isCmp, isVert, VERT, vf, divOf, ldiv, gPic, width, rowMin, colsFor, spanOf, pack, heights, rowH, units,
    head, foot, sheet, cell, grid, sec, rowsH, levelTag, want, BODY, TIMES, BOLT, WATCH, tf, dotsHTML, picKind, picFact };
  window.AwsajNFPrint = { TYPES, plan, doc, open, add, K, _internal: { promptOf, picKind, divOf, isVert, colsFor } };
})();
