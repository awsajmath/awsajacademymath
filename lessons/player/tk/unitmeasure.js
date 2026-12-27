/* Kit tool: unitmeasure (Measure with units). Key and set-up keys as before: { k: 'unitmeasure', mode: 'length' | 'height',
   items: [{ name, len, color }] (up to 4; len 1 to 15), unit: 'cubes' | 'clips', units: true (the units shown), aligned: false
   (the ends start apart), label }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a thing = pick it (its length − / + goes under the
   picture); tap a "?" by a name = show how many units (again: hide it); drag a thing along (or a tower up onto a box);
   drag the white circle at its end (its length; a tower's top). Under the picture: Which is longer? (a "?" to show), the
   picked thing's length − / +, Measure with cubes / Hide the cubes, Line up the ends (when they are not lined up). Behind
   the gear: Length | Height, Cubes | Paperclips. Show steps: count the units of each thing, then which is longer and by
   how much. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { esc, clamp, num, NS, P2S, HELPBTN, elC, size } = TK.util;
  const W = 900, X0 = 160, TOPY = 10;
  const COLS = ['red', 'blue', 'yellow', 'green'];
  /* the layout for the room's shape (s._ra, set in draw; Tim, 4 Dec: the picture fills the tool area, large and centered):
     the unit as big as the width allows; lengths: the bars grow taller (B: a bar's band) and the rows are centered in a
     taller room; heights: the towers' cubes grow with a taller room (the floor at base) */
  function lay(s) {
    const mx = Math.max(...s.it.map(x => x.len), 6), ra = s._ra || 0, n = s.it.length;
    if (s.h) {
      const gap = 840 / n, u0 = Math.min(60, 400 / mx), Ht = ra > 0 ? W / ra : 0;
      const u = Ht > 576 ? Math.max(u0, Math.min(gap * 0.42, 84, (Ht - 126 - 56) / mx)) : u0;
      const H = Math.max(576, Ht);
      return { u, base: H - 126, H, B: 68, ty: TOPY };
    }
    const u = Math.min(110, (W - X0 - 26) / (mx + 0.4)), row = B => B + 6 + (s.units ? u : 0) + 22, H0 = TOPY + n * row(68), Ht = ra > 0 ? W / ra : 0;
    const B = Ht > H0 ? 68 + Math.min(32, (Ht - H0) / n) : 68, H1 = TOPY + n * row(B), H = Math.max(H1, Ht);
    return { u, B, H, ty: TOPY + (H - H1) / 2, base: 450 };
  }
  const U = s => lay(s).u;
  const RH = s => { const L = lay(s); return L.B + 6 + (s.units ? L.u : 0) + 22; };
  const uw = (s, n) => s.unit === 'clips' ? W3.plural(n, 'paperclip') : W3.plural(n, 'cube');
  const fmtL = v => W3.nice(Math.round(v * 10) / 10);
  function which(s) {
    const L = s.it.map(o => o.len), mx = Math.max(...L), mn = Math.min(...L); if (s.it.length < 2) return '';
    if (mx === mn) return 'They are the same';
    const w = s.h ? (s.it.length > 2 ? 'the tallest' : 'taller') : (s.it.length > 2 ? 'the longest' : 'longer');
    const by = s.units && s.it.length === 2 ? ` by ${uw(s, fmtL(mx - mn))}` : '';
    return `The ${s.it[L.indexOf(mx)].name} is ${w}${by}`;
  }
  /* ---------------- Show me (Tim, 22 Dec: works through the problem's own things, step by step, animated)
     Kinds: count (how many cubes long or tall, also a claim about it), compare (which is longer, taller, the most; the word
     that fits), order, same, draw, rods (small rods match a long rod), 2 sizes of cube, water (which glass has more). A
     starts-apart picture is lined up first. No plan for mass or for how much a container holds: a taller bar would teach
     that taller means heavier or holds more. */
  const SM = window.AwsajSM, INK = '#1d2733', BL = '#1857b8';
  const spn = c => h => `<span class="dm-${c}">${h}</span>`, EQW = t => `<span class="eq-op">${esc(t)}</span>`, cap = t => t[0].toUpperCase() + t.slice(1);
  const cnt = n => { const L = Array.from({ length: n }, (_, i) => i + 1); return n > 6 ? `1, 2, 3 ... ${n}` : L.join(', '); };
  const MAXW = 'longest|tallest|greatest|biggest|most|longer|taller|greater|bigger|more votes|long|tall|big|high', MINW = 'shortest|smallest|fewest|least|shorter|smaller|short|small';
  function planOf(s, I) {
    const { y, o, g, a } = SM, Q = ` ${SM.lower(I.text.replace(/\d{5,}(?= ?(cm|inches|in)?)/g, ' ').replace(/(\d)([A-E])(?=\b|\d|_)/g, '$1 $2').replace(/\b([A-E])(\d)/g, '$1 $2').replace(/([a-z.?])([A-Z])/g, '$1 $2').replace(/(short)(long)|(long)(short)|(longer)(shorter)|(more)(less)/g, m => m.replace(/(short|longer|long|more)(?=.)/, '$1 ')))} `, src = I.exact ? I.answer : I.how.join(' '), A = SM.lower(src), all = SM.lower(I.answer + ' ' + I.how.join(' '));
    let it = s.it.map((x, i) => ({ n: x.name, v: Math.round(x.len), c: x.c, i })), un = 'cube', h = s.h;
    const water = /water|full|empty/.test(Q) && !/fill the|how many|cups/.test(Q); if (/heav|light|mass|weigh|\bkg\b/.test(Q)) return null; if (!water && /holds|container|capacity|\bcups?\b|dates|marbles fit|\bfill\b|(?:jug|pitcher)/.test(Q)) return null;
    const TF = /true or false|true ?false|yes ?no|\bright\?|correct\?/.test(Q), verdict = ok => /yes ?no|right\?|correct\?/.test(Q) ? (ok ? 'Yes' : 'No') : ok ? 'True' : 'False', okA = ok => { const m = /\b(true|false|yes|no)\b/.exec(all); return !!m && /true|yes/.test(m[1]) === ok; };
    if (water) return wat(); if (it.some(x => /mug|bucket|bowl|(?:jug|pitcher)|tub|glass$/.test(x.n)) && /most|least/.test(Q)) return null; if (/line plot|clock|\bhand\b|\d+ m\b|which word(?! is for height)|all the words|nearest|between|could be|circle saad|equal parts|why are/.test(Q)) return null;
    // the numbers in the words: A 12 cm, B 9 cm, or a list of lengths
    const inCm = /\bcm\b/.test(Q), inIn = /\binch/.test(Q), clip = s.unit === 'clips' || /paper ?clips? long/.test(Q); un = inCm ? 'cm' : inIn ? 'inch' : clip ? 'clip' : 'cube';
    if (clip && s.unit !== 'clips' || !clip && s.unit === 'clips') return null;
    const U1 = v => un === 'cm' ? `${v} cm` : un === 'inch' ? `${v} ${v === 1 ? 'inch' : 'inches'}` : un === 'clip' ? `${v} paper clip${v === 1 ? '' : 's'}` : `${v} cube${v === 1 ? '' : 's'}`, DC = ['#f59e42', '#58b77b', '#a98be8', '#f2d14b'];
    { const L = [...Q.matchAll(/(?<=[^a-z])([a-d]) (\d+) (?:cm|cubes)\b/g)]; if (L.length > 1) it = L.slice(0, 4).map((m, i) => ({ n: m[1].toUpperCase(), v: +m[2], c: it[i] ? it[i].c : DC[i], i }));
      else if (it.length === 1 && (/order the/.test(Q) || /write <, >|longest\. /.test(Q))) { const M = [...Q.matchAll(/(\d+) cm/g)]; if (M.length < 2) return null; const ab = /\bab\b|measure both/.test(Q); it = M.slice(0, 4).map((m, i) => ({ n: ab ? 'AB'[i] : `${m[1]} cm`, self: !ab, v: +m[1], c: DC[i], i })); } }
    if (it.some(x => x.v > 15 || x.v < 0)) return null; { const m = /greatest number: ((?:\d+,? ?)+)/.exec(Q); if (m) { const N = m[1].match(/\d+/g).map(Number); if (N.length !== it.length || N.some((v, i) => v !== it[i].v)) return null; it.forEach(x => { x.n = `${x.v} cubes`; }); } }
    const noun = (Q.match(/\b(towers?|lines?|ribbons?|pencils?|bars?|trains?|worms?|rods?|trees?|flowers?|bottles?|books?|boats?|balls?|heights|lengths)\b/) || ['', ''])[1].replace(/s$/, '').replace(/height|length/, ''), N1 = it.length === 1;
    const lone = /^(red|blue|green|yellow|pink|purple|orange|brown|top|bottom|middle|left|right|1st|2nd|3rd|short)$/i;
    const nm = x => x.self ? x.n : /^\d+ cubes?$/.test(x.n) ? String(x.v) : lone.test(x.n) ? `the ${x.n} ${noun || 'one'}` : /^[A-D]$|^[A-Z]|^(tower|boat|tree) \S$|^(my|your) /.test(x.n) ? x.n : `the ${x.n}`, sh = x => /^\d+ cubes?$/.test(x.n) ? String(x.v) : x.n;
    // is this thing the one the answer names? (its name, its letter, its place, its number)
    const first = SM.lower(I.exact ? src.split(/[.;(“"·]/)[0] : (src.match(/(?:circle|write|find|say|choose)[^.]*\.?\s*$/i) || [src])[0]), firstC = I.exact ? src.split(/[.;(“"·]/)[0] : src;
    const ev = x => { const w = x.n.toLowerCase(), i = x.i, L = it.length; if (/^[a-d]$/.test(w)) return new RegExp(`(^|[^a-zA-Z])${x.n}(?![a-zA-Z'])`).test(w === 'a' ? firstC.replace(/\bA (?=[a-z])(?!is)/g, '') : firstC); if (/^\d+ c/.test(w)) return new RegExp(`(^|\\D)${x.v}(?!\\d)`).test(first); const cw = w.split(' ').filter(z => !/^(the|tower|line|ribbon|pencil|boat|tree|rod|my|of|worm|ball|flower|book|bear|\d)$/.test(z)); if (cw.length && cw.some(z => new RegExp(`\\b${z}\\b`).test(first))) return true;
      return new RegExp(`\\b${'ABCD'[i]}\\b`).test(firstC.replace(/\bA (?=[a-z])/g, '')) || (i === 0 && /\b(top|left|1st)\b/.test(first)) || (i === L - 1 && /\b(bottom|right)\b/.test(first)) || (L > 2 && i === 1 && /\bmiddle\b/.test(first)) || (i === 1 && /\b2nd\b/.test(first)); };
    const agree = P => { const E = it.filter(ev); return !E.length || P.every(x => E.includes(x)) || !I.exact && P.some(x => E.includes(x)); };
    const off = s.off.some(z => z) && it.length > 1 ? s.off.slice(0, it.length) : null, CB = it.every(z => /^\d+ cubes?$/.test(z.n)), wh = (Q.match(/\b(votes|marbles)\b/) || [])[1], twr = CB || wh || /tower|cube|train/.test(Q), D = x => Object.assign({ h, un, it, twr }, x), S = [], fur = h ? 'goes up higher' : 'goes farther';
    // how the things are lined up
    const start = () => { if (off) { S.push({ say: `Look at the start. They do ${y('not line up')}. We cannot tell yet.`, D: D({ off, ga: 1 }) }); S.push({ say: `Move them. Now they start at the ${y('same line')}.`, D: D({ ga: 1, was: off }) }); } else S.push({ say: N1 ? (h ? `The ${it[0].n} stands on the ${y('floor')}. Start there.` : `Start at the ${y('end')} of the ${it[0].n}.`) : h ? `They all stand on the ${y('same line')}. Good.`.replace('all ', it.length > 2 ? 'all ' : 'both ') : `They ${it.length > 2 ? 'all' : 'both'} start at the ${y('same line')}. Good.`, D: D({ ga: 1 }) }); };

    if (/small cubes/.test(Q) && N1) { const v = it[0].v, b = v / 2; if (v % 2 || !new RegExp(`\\b${b}\\b`).test(all)) return null; const n = (Q.match(/of the (\w+)/) || [0, it[0].n])[1]; it[0].n = n; return { kind: 'two units', eq: d => `${EQW(cap(n))}${TK.EQ.op('=')}${TK.EQ.a(`${v} small, ${b} big`, d)}`, steps: [{ say: `Start at the ${y('end')} of the ${n}.`, D: D({ ga: 1 }) }, { say: `Count the small cubes: ${o(cnt(v))}.`, D: D({ cu: [1] }) }, { say: `Now use big cubes. 1 big cube is as long as 2 small cubes. Count: ${g(cnt(b))}.`, D: D({ cu: [1], big: 1 }) }, { say: `The ${n} is ${a(`${v} small cubes`)} long. It is ${a(`${b} big cubes`)} long.` + SM.end('A bigger unit needs fewer of them.', 'Bigger cubes, <b>fewer</b> cubes.'), D: D({ cu: [1], big: 1, ans: 1 }) }] }; }
    const pc = it.find(x => /^\d+ (small|red) rods/.test(x.n)); if (pc) { const n = +pc.n.match(/\d+/)[0], big = it.find(x => x !== pc); if (/compare|draw|circle/.test(Q) || !new RegExp(`(^|\\D)${n}(?!\\d)`).test(A) || !big) return null; const w = /red/.test(Q) ? 'red' : 'small'; it = [big, Object.assign({}, pc, { n: `${w} rods`, pcs: n })]; return { kind: 'rods', eq: d => `${EQW('Rods')}${TK.EQ.op('=')}${TK.EQ.a(n, d)}`, steps: [{ say: `Here is 1 ${y(big.n)}.`, D: D({ it: [big], twr: 0, ga: 1 }) }, { say: `Put ${w} rods next to it. Count: ${o(cnt(n))}.`, D: D({ twr: 0, pcN: 1 }) }, { say: `The ends match. We need ${a(`${n} ${w} rods`)}.` + SM.end('Both start and stop at the same place.', `<b>${n}</b> ${w} rods match <b>1</b> ${big.n}.`), D: D({ twr: 0, pcN: 1, dash: big.v }) }] }; }
    const dr = /draw a (\w+) (\d+) (cubes?|cm)( long)?/.exec(Q); if (dr) { const v = +dr[2]; if (v > 15 || !N1) return null; it[0].v = v; it[0].n = dr[1]; h = false; return { kind: 'draw', eq: () => `${EQW('Draw')}${TK.EQ.g(U1(v))}`, steps: [{ say: `We want ${y(U1(v))}. Put a dot at the ${o('start')}.`, D: D({ h, ghost: 1, dot: [0], ga: 1 }) }, { say: `Count ${o(U1(v))}: ${cnt(v)}. Put a dot at the end.`, D: D({ h, ghost: 1, cu: [1], dot: [0, v] }) }, { say: `Join the dots. The ${dr[1]} is ${a(U1(v))} long.` + SM.end('It starts and stops with the cubes.', `Start at the start. Stop after <b>${v}</b>.`), D: D({ h, cu: [1], dot: [0, v], ans: 1 }) }] }; }
    const op = /draw a \w+ (?:that is )?(longer|taller|shorter) than|(taller) than my tower/.exec(Q); if (op && it.length === 2) { const w = op[1] || op[2], x = it[0], z = it[1], up = !/short/.test(w), v = up ? Math.max(x.v + 2, z.v > x.v ? z.v : 0) : Math.min(x.v - 1, z.v < x.v ? z.v : 9); if (v < 1) return null; it[1] = Object.assign({}, z, { v, n: 'my ' + (noun || 'one') }); return { kind: 'draw', eq: () => `${EQW('Draw a')}${TK.EQ.g(w)}${EQW('one')}`, steps: [{ say: `Look where this ${noun || 'one'} ${y('stops')}.`, D: D({ it: [x], dash: x.v, ga: 1 }) }, { say: `Start mine at the ${o('same line')}. ${up ? 'Go past the line' : 'Stop before the line'}.`, D: D({ dash: x.v, grow: 1 }) }, { say: `Mine is ${a(w)}.` + SM.end(up ? `It ${fur}.` : 'It stops first.', `Any <b>${w}</b> one is right.`), D: D({ dash: x.v, win: [1] }) }] }; }
    if (/^ ?draw| draw a /.test(Q)) return null;

    // how many: 1 thing, counted
    const hm = /how (long|tall|many cubes)|find the length|count the (cubes|paper clips)|(is|line is|says the \w+ is|says:? "?the \w+ is) \d+ (cubes|cm) long|where does it end|it is paper clips long|says the \w+ is/.test(Q);
    if (/length of a and b/.test(Q) && N1) return null;
    { const z = ends(); if (z) return z; }
    if (N1 || hm && it.length < 3 && /count the cubes in the tower/.test(Q)) { if (!hm) return null; const x = N1 ? it[0] : it[1]; it = [Object.assign({}, x, { i: 0 })]; const v = x.v, n = (Q.match(/(?:how many \w+ long is|how tall is|how long is|length of|says:? "?the|says) (?:the |a )?((?:red |blue |green |purple |orange |cube )?(?:glue stick|\w+))(?= (?:is )?|\?|\.)/) || [0, it[0].n])[1]; if (/^(it|this|line|\w+ line)$/.test(n) && it[0].n === 'ribbon') it[0].n = 'line'; else if (!/^(it|this|same|a)$/.test(n)) it[0].n = n;
      if (!new RegExp(`(^|[^\\d.])${v}(?!\\d)`).test(all.replace(/(\d)\.(?=\d)/g, '$1 . ')) && (I.exact || /\d/.test(A))) return null; const X = `the ${it[0].n}`, hw = h ? 'tall' : 'long'; let ver = '', c = null; const m = /says[^.?]* (?:is|are) (\d+) (?:cubes|cm|long|paper)/.exec(Q); if (TF) { if (!m) return null; c = +m[1]; const mix = /different objects/.test(all), ok = c === v && !mix; if (!okA(ok) || mix) return null; ver = verdict(ok); }
      start(); S.push({ say: `${un === 'cm' ? 'Each cube is 1 cm. ' : un === 'inch' ? 'Each cube is 1 inch. ' : /gap/.test(all) ? 'Leave no gaps. ' : ''}Count ${/m|n/.test(un) && un !== 'clip' ? 'them' : un === 'clip' ? 'the paper clips' : `the cubes ${h ? 'going up' : 'under it'}`}: ${o(cnt(v))}.`, D: D({ cu: [1] }) });
      S.push({ say: `The last number is ${a(String(v))}. ${cap(X)} is ${a(U1(v))} ${hw}.${c != null && c !== v ? ` Not ${U1(c)}.` : ''}${ver ? ` ${a(ver)}.` : ''}` + SM.end('The last number we count tells how many.', `${cap(X)} is <b>${U1(v)}</b> ${hw}.`), D: D({ cu: [1], ans: 1 }) });
      return { kind: 'count', eq: d => ver ? `${EQW(/T|F/.test(ver) ? `It is ${U1(c)}:` : `Is it ${U1(c)}?`)}${TK.EQ.a(ver, d)}` : `${EQW(cap(it[0].n))}${TK.EQ.op('=')}${TK.EQ.a(U1(v), d)}`, steps: S }; }
    if (it.length < 2) return null;
    const L = it.map(x => x.v), mx = Math.max(...L), mn = Math.min(...L), num = !off && (s.units && (CB || twr && /cube|greatest|smallest|greater|fewest|number|count|order|train/.test(Q) || un === 'cm') || un === 'cm' || /count|votes|marbles|\d+ cubes/.test(Q)), show = () => { if (!CB) start(); if (num) it.forEach((x, k) => S.push({ say: x.self ? `${o(x.n)} is ${x.v} cubes. Each cube is 1 cm.` : `Count ${/^\d+ cubes?$/.test(x.n) ? `the ${['1st', '2nd', '3rd', '4th'][k]} tower` : nm(x)}: ${spn('ogpy'[k])(wh ? `${x.v} ${wh}` : U1(x.v))}.`, D: D({ cu: it.map((_, j) => j <= k ? 1 : 0), at: k }) })); };
    const CU = num ? it.map(() => 1) : null;
    // the same length
    if (/same (length|height)|are equal|are they the same|compare the 2 (ribbons|towers)/.test(Q)) {
      let P = null; it.forEach((x, i) => it.forEach((z, j) => { if (i < j && x.v === z.v) P = [x, z]; })); if (!P && TF && it.length === 2 && okA(false) && !off) { const p = it[mx === L[0] ? 0 : 1]; start(); S.push({ say: `Look at the ${h ? 'tops' : 'other ends'}. ${cap(nm(it.find(x => x !== p)))} stops ${o('here')}.`, D: D({ dash: mn }) }); S.push({ say: `${a(cap(nm(p)))} ${fur}. They are not the same ${h ? 'height' : 'length'}. ${a(verdict(false))}.` + SM.end(/paper clip is longer/.test(all) ? 'A paper clip is longer than a cube, so 3 clips are longer than 3 cubes.' : `The ${h ? 'tops' : 'ends'} do not match.`, `${cap(nm(p))} is <b>${h ? 'taller' : 'longer'}</b>.`), D: D({ dash: mn, win: [it.indexOf(p)] }) }); return { kind: 'same', eq: d => `${EQW('The same?')}${TK.EQ.a(verdict(false), d)}`, steps: S }; } if (!P || it.length > 2 && !P.every(ev) && it.some(ev) && I.exact) return null; show(); S.push({ say: `Look at the ${h ? 'tops' : 'other ends'}. Find 2 that ${o('match')}.`, D: D({ cu: CU, dash: P[0].v }) }); const r = it.length === 2 ? 'the same' : `${nm(P[0])} and ${nm(P[1])}`;
      S.push({ say: `${it.length > 2 ? `${a(cap(nm(P[0])))} and ${a(nm(P[1]))}` : cap(`they`)} are ${it.length > 2 ? '' : 'the '}${a(it.length > 2 ? 'the same' : 'same')} ${h ? 'height' : 'length'}.` + SM.end(h ? 'The tops match.' : 'Both ends match.', `They are the <b>same</b> ${h ? 'height' : 'length'}.`), D: D({ cu: CU, dash: P[0].v, win: P.map(p => it.indexOf(p)) }) }); return { kind: 'same', eq: d => `${EQW('The same')}${TK.EQ.op(':')}${TK.EQ.a(it.length === 2 ? 'yes' : `${sh(P[0])}, ${sh(P[1])}`, d)}`, steps: S }; }
    // order
    if (/\border\b|from (shortest|smallest|longest|greatest)|smallest to greatest/.test(Q)) {
      if (new Set(L).size < L.length || it.length < 3) return null; const down = /start with the (tallest|longest|greatest)|(longest|greatest|tallest) to|tall to short/.test(Q), X = it.slice().sort((p, q) => down ? q.v - p.v : p.v - q.v), W = h && !/greatest|smallest/.test(Q) ? ['tallest', 'shortest'] : /greatest|smallest/.test(Q) ? ['greatest', 'smallest'] : ['longest', 'shortest'], rk = /write 1, 2, 3/.test(Q); let ver = '';
      if (TF) { const m = /"?(\d+), (\d+), (\d+) goes/.exec(Q); if (!m) return null; const ok = [1, 2, 3].every(i => +m[i] === X[i - 1].v); if (!okA(ok)) return null; ver = verdict(ok); }
      show(); S.push({ say: `Which is the ${down ? W[0] : W[1]}? ${o(cap(nm(X[0])))}. It comes ${o('first')}.`, D: D({ cu: CU, win: [it.indexOf(X[0])] }) }); const tail = X.every(x => / /.test(x.n) && x.n.split(' ').pop() === X[0].n.split(' ').pop()) ? / \S+$/ : X.every(x => /^tower \S$/.test(x.n)) ? /^tower / : /$^/, res = X.map(x => sh(x).replace(tail, '')).join(', ');
      S.push({ say: `${down ? cap(W[0]) : cap(W[1])} first: ${a(res)}.${rk ? ` We write ${a(it.map(x => X.indexOf(x) + 1).join(', '))}.` : ''}${ver ? ` ${a(ver)}.` : ''}` + SM.end(`Each one is ${down ? (h ? 'shorter' : 'shorter') : h ? 'taller' : 'longer'} than the one before.`.replace(/taller|shorter|longer/, z => W[0] === 'greatest' ? (down ? 'less' : 'more') : z), `<b>${cap(nm(X[0]))}</b> is first. <b>${cap(nm(X[X.length - 1]))}</b> is last.`), D: D({ it: X, cu: CU, num: 1, was: null, from: X.map(x => it.indexOf(x)) }) });
      return { kind: 'order', eq: d => ver ? `${EQW('In order?')}${TK.EQ.a(ver, d)}` : `${EQW('In order')}${TK.EQ.op(':')}${TK.EQ.a(res, d)}`, steps: S }; }
    // <, > or =
    if (/write <, >/.test(Q) && it.length === 2) { const z = L[0] > L[1] ? '>' : L[0] < L[1] ? '<' : '='; if (!src.includes(z) && I.exact) return null; show(); const r = `${L[0]} ${z} ${L[1]}`; S.push({ say: `${a(r)}. ${U1(L[0])} is ${a(L[0] > L[1] ? 'longer' : 'shorter')} than ${U1(L[1])}.` + SM.end('The longer one goes farther.', `<b>${L[0]}</b> is ${L[0] > L[1] ? 'greater' : 'less'} than <b>${L[1]}</b>.`), D: D({ cu: CU, win: [L[0] > L[1] ? 0 : 1] }) }); return { kind: 'compare', eq: d => `${EQW('A and B')}${TK.EQ.op(':')}${TK.EQ.a(r, d)}`, steps: S }; }
    // the word that fits: A is ___ than B
    const Qc = Q.replace(/how (long|tall)|cubes? (long|tall)|(longer|taller|shorter) than/g, ' '); if (mx === mn) return null;
    const wd = it.length === 2 && (/ is (?:a )?than /.test(Q) || /circle the word/.test(Q) && !/taller one/.test(Q));
    if (wd) { const w = L[0] > L[1] ? (h ? 'taller' : 'longer') : 'shorter', X = cap(nm(it[0])), Z1 = nm(it[1]); if (!A.includes(w)) return null; show(); if (!num) S.push({ say: `Look at the ${h ? 'tops' : 'other ends'}. ${cap(nm(it[L.indexOf(mn)]))} stops ${o('here')}.`, D: D({ dash: mn }) }); S.push({ say: `${X} ${L[0] > L[1] ? fur : 'stops first'}. So ${X} is ${a(w)} than ${Z1}.` + SM.end(h ? 'We look at the tops.' : 'They start together, so we look at the ends.', `${X} is <b>${w}</b> than ${Z1}.`), D: D({ cu: CU, dash: num ? null : mn, win: [0] }) }); return { kind: 'compare', eq: d => `${EQW(`${cap(sh(it[0]))} is`)}${TK.EQ.a(w, d)}`, steps: S }; }
    // which one: the longest, the shorter, the most ...
    const words = [...Qc.matchAll(new RegExp(`\\b(${MAXW}|${MINW})\\b`, 'g'))].map(m => m[1]); let w = words[0], tw = null; if (TF) { const m = /says:? "?([a-d]) is (longer|taller|shorter)/.exec(SM.lower(I.text)); if (!m) return null; w = m[2]; tw = m[1].toUpperCase(); } if (!w) { if (/\(taller|goes farther/.test(all)) w = 'taller'; else return null; }
    const isMin = z => new RegExp(`^(${MINW})$`).test(z), w2 = words.find(z => isMin(z) !== isMin(w)), both = !tw && w2 && /1\.|show the|point to|match each|this .* is small/.test(Q), pick = z => it.filter(x => x.v === (isMin(z) ? mn : mx)); let P = pick(w); if (P.length !== 1 || !tw && !both && !agree(P)) return null; const x = P[0];
    if (w2 && !both && !/which|circle|find/.test(Q)) return null; if (/sort: long|smallest group/.test(Q) && /sort/.test(Q)) return null;
    let ver = ''; if (tw) { const ok = x.n === tw; if (!okA(ok)) return null; ver = verdict(ok); }
    show(); const less = isMin(w), at = less ? x.v : it.length === 2 ? mn : mx, oth = it.find(z => z.v === mn), cntW = /greatest|greater|smallest|fewest|most|least|votes/.test(w) && num;
    if (!num) S.push({ say: `Look at the ${h ? 'tops' : 'other ends'}. ${it.length === 2 || less ? `${cap(nm(oth))} stops ${o('here')}.` : `One ${h ? 'goes up' : 'goes'} the most: ${o('here')}.`}`, D: D({ dash: at }) });
    const y2 = both ? pick(w2)[0] : null, wl = /votes/.test(w) ? 'more votes' : w, art = /est$|most|least|^(big|small|long|short|tall)$/.test(w) ? 'the ' : ''; const sz = /^(big|bigger|small|smaller)$/.test(w); const reason = sz ? `takes up ${less ? 'less' : 'more'} space` : less ? 'stops first' : cntW ? 'has the most' : fur;
    S.push({ say: `${num && CB && it.length > 2 ? `${less ? 'No number here is less' : 'No number here is greater'}. ` : num ? `${isMin(w) ? mn : mx} is the ${less ? (it.length > 2 ? 'least' : 'lesser number') : it.length > 2 ? 'greatest' : 'greater number'}. ` : `${cap(nm(x))} ${reason}. `}${a(cap(nm(x)))} ${/votes|fewest|most|least/.test(w) ? 'has' : 'is'} ${art}${a(wl)}${art && !/est$|most|least/.test(w) ? ' one' : ''}.${y2 ? ` ${a(cap(nm(y2)))} is the ${a(w2)} one.` : ''}${ver ? ` ${a(ver)}.` : ''}`.replace('lesser number', 'smaller number') + SM.end(num && /great|small|few|most|least/.test(w) ? (less ? 'Fewer cubes is a smaller number.' : 'More cubes is a greater number.') : sz ? 'We look at how much space each one takes.' : h ? 'They stand on the same line, so we look at the tops.' : 'They start together, so we look at the ends.', `${cap(nm(x))} ${/fewest|most|least/.test(w) ? 'has' : 'is'} <b>${/votes/.test(w) ? 'the winner' : art + wl + (art && !/est$|most|least/.test(w) ? ' one' : '')}</b>.`.replace('is <b>the winner', 'has <b>more votes')), D: D({ cu: CU, dash: num ? null : at, win: [it.indexOf(x)] }) });
    return { kind: 'compare', eq: d => ver ? `${EQW(/T|F/.test(ver) ? `${tw} is ${w}:` : `Is ${tw} ${w}?`)}${TK.EQ.a(ver, d)}` : `${EQW(cap(wl))}${TK.EQ.op(':')}${TK.EQ.a(y2 ? sh(x) : sh(x), d)}`, steps: S };

    // the 2 ends, the top, the word for bottom to top
    function ends() {
      const E = (/circle the (?:2|two) ends of the (\w+)/.exec(Q) || [])[1], T = /circle the top of the (\w+)/.exec(Q), H = /is it the length or the height/.test(Q) || /which word is for height/.test(Q), fc = /find the shape with (\d+) cubes/.exec(Q);
      if (E && !h) { it = [Object.assign({}, it[0], { n: E })]; const v = it[0].v; return { kind: 'ends', eq: d => `${EQW('Ends')}${TK.EQ.op(':')}${TK.EQ.a('2', d)}`, steps: [{ say: `Look at the ${E}. Start at ${y('1 side')}.`, D: D({ ga: 1 }) }, { say: `This is ${o('1 end')}. The ${E} starts here.`, D: D({ dot: [0] }) }, { say: `This is ${a('the other end')}. The ${E} stops here. Circle ${a('both ends')}.` + SM.end('We look at both ends to see how long it is.', `The ${E} has <b>2</b> ends.`), D: D({ dot: [0, v] }) }] }; }
      if (T && h) { it = [Object.assign({}, it[0], { n: T[1] })]; const v = it[0].v; return { kind: 'ends', eq: d => `${EQW('Top')}${TK.EQ.op(':')}${TK.EQ.a('the highest part', d)}`, steps: [{ say: `Look at the ${T[1]}. It stands on the ${y('floor')}.`, D: D({ ga: 1 }) }, { say: `Go ${o('up')} from the floor.`, D: D({ up: 1 }) }, { say: `Stop here. This is the ${a('top')}. Circle it.` + SM.end('The top is the highest part.', `This is the <b>top</b>.`), D: D({ up: 1, dash: v }) }] }; }
      if (H && h) { const w = /talllong|tall long/.test(Q), r = w ? 'tall' : 'height'; if (!all.includes(r)) return null; it = [it[0]]; return { kind: 'height', eq: d => `${EQW('Bottom to top')}${TK.EQ.op(':')}${TK.EQ.a(r, d)}`, steps: [{ say: `Start at the ${y('bottom')}.`, D: D({ ga: 1 }) }, { say: `Go ${o('up')} to the top.`, D: D({ up: 1 }) }, { say: w ? `Bottom to top is the height. The word for height is ${a('tall')}.` + SM.end('Long is for side to side.', 'Height: <b>tall</b>.') : `Bottom to top is the ${a('height')}.` + SM.end('Length goes from one side to the other side.', 'Bottom to top is <b>height</b>.'), D: D({ up: 1, dash: it[0].v }) }] }; }
      if (fc && it.length === 2) { const k = +fc[1], x = it.find(z => z.v === k), z = it.find(q => q !== x); if (!x || z.v === k || !new RegExp(`${x.n} shape`).test(all)) return null; h = false; it = it.map(q => Object.assign({}, q, { n: `${q.n} shape` })); const X = it.find(q => q.v === k); return { kind: 'count', eq: d => `${EQW(`${k} cubes`)}${TK.EQ.op(':')}${TK.EQ.a(X.n, d)}`, steps: it.map((q, i) => ({ say: `Count the ${q.n}: ${(i ? g : o)(cnt(q.v))}.`, D: D({ h, cu: it.map((_, j) => j <= i ? 1 : 0), at: i }) })).concat({ say: `The ${a(X.n)} has ${a(`${k} cubes`)}.` + SM.end(`The other one has ${z.v} cubes.`, `The <b>${X.n}</b> has <b>${k}</b>.`), D: D({ h, cu: [1, 1], win: [it.indexOf(X)] }) }) }; }
      return null;
    }
    // glasses with water: look at the top of the water, not at the glass
    function wat() {
      const things = /(?:jug|pitcher) [ab]/.test(Q) ? 'pitcher' : /bottle [ab]/.test(Q) ? 'bottle' : 'glass'; if (it.some(x => !/^[A-D]$/.test(x.n)) || TF || /draw/.test(Q) || /bigger/.test(Q)) return null; it.forEach(x => { x.c = '#8ec9f5'; }); const V = it.map(x => x.v), Mx = Math.max(...V), Mn = Math.min(...V), DD = x => Object.assign({ h: 1, wt: 1, it, un, twr: 0 }, x), G = x => `${things} ${x.n}`, lk = { say: `Look at the ${y('water')} in each ${things}.`, D: DD({ ga: 1 }) };
      const fin = (w, xs, say, why, echo, r) => ({ kind: 'water', eq: d => `${EQW(w)}${TK.EQ.op(':')}${TK.EQ.a(r, d)}`, steps: [lk, { say: `Look at the ${o('top')} of the water.`, D: DD({ tops: 1 }) }, { say: say + SM.end(why, echo), D: DD({ tops: 1, win: xs.map(x => it.indexOf(x)) }) }] }), okL = xs => { const E = it.filter(x => new RegExp(`(^|[^A-Za-z])${x.n}(?![a-zA-Z'])`).test(I.exact ? I.answer.split('.')[0] : src.replace(/\bA (?=[a-z])/g, ''))); return xs.every(x => E.includes(x)); };
      let m = /([ab]) has water than (?:\w+ )?([ab])/.exec(Q); if (m && it.length === 2) { const p = it.find(x => x.n.toLowerCase() === m[1]), q = it.find(x => x !== p), w = p.v > q.v ? 'more' : 'less'; if (!new RegExp(`\\b${w}\\b`).test(A)) return null; return fin(`${p.n} has`, [p], `The water in ${p.n} is ${w === 'more' ? 'higher' : 'lower'}. ${cap(G(p))} has ${a(w)} water than ${G(q)}.`, 'The glasses are the same size, so higher water is more.'.replace('glasses', things === 'glass' ? 'glasses' : things + 's'), `${cap(G(p))} has <b>${w}</b> water.`, w); }
      if (/least to most|most to least/.test(Q)) { const dn = /most to least/.test(Q), X = it.slice().sort((p, q) => dn ? q.v - p.v : p.v - q.v), r = X.map(x => x.n).join(', '); if (!src.includes(r)) return null; const F = fin('In order', [], `The lowest water comes first: ${a(r)}.`.replace('lowest', dn ? 'highest' : 'lowest'), 'Lower water is less water.', `<b>${X[0].n}</b> has the ${dn ? 'most' : 'least'}.`, r); F.steps[2].D = DD({ it: X, tops: 1, num: 1, from: X.map(x => it.indexOf(x)) }); return F; }
      const T = /most water/.test(Q) ? ['Most', x => x.v === Mx, 'the most water', 'Its water is the highest.'] : /least water/.test(Q) ? ['Least', x => x.v === Mn, 'the least water', 'Its water is the lowest.'] : /nearly full/.test(Q) && it.length > 2 ? ['Nearly full', x => x.v >= 7 && x.v < 10, 'nearly full', 'The water is close to the top.'] : /nearly empty/.test(Q) && it.length > 2 ? ['Nearly empty', x => x.v > 0 && x.v <= 3, 'nearly empty', 'There is only a little water.'] : /\bnearly\b/.test(Q) ? null : /\bempty\b/.test(Q) ? ['Empty', x => x.v === 0, 'empty', 'There is no water in it.'] : /\bfull\b/.test(Q) ? ['Full', x => x.v === 10, 'full', 'The water is at the top.'] : null; if (!T) return null;
      const X = it.filter(T[1]); if (!X.length || /most|least/.test(T[2]) && X.length > 1 || !okL(X)) return null; const r = X.map(x => x.n).join(' and '); return fin(T[0], X, `${T[3]} ${cap(things)}${X.length > 1 ? (things === 'glass' ? 'es' : 's') : ''} ${a(r)} ${/water/.test(T[2]) ? 'has' : X.length > 1 ? 'are' : 'is'} ${a(T[2])}.`, 'We look at the water, not at the glass.', `<b>${r}</b> ${/water/.test(T[2]) ? 'has' : X.length > 1 ? 'are' : 'is'} ${T[2]}.`, r);
    }
  }
  /* job (Tim, 22 Dec: every removed table works its problem): what the tool does on this problem. The things are the items unless said.
     { t: 'each' }                         count the cubes along each thing            { t: 'cups', ask: 'count' | 'most' | 'order', word }  cups that fill it, not its size
     { t: 'between', lo, hi, v, picks, u, draw }   longer than one, shorter than the other   { t: 'tens', L: [[words, cm]...], ask: 'most' | 'over' | claim }  boxes of 10 cm, so 1 m is 10 boxes
     { t: 'slide', off, claim }            slide to the start line, then count           { t: 'near', v, u }         between 2 whole numbers: the nearer one
     { t: 'than', L: [[thing, m]...] }     longer than a 1 m stick                       { t: 'pick', i, word, say, res }   the one that goes farther (or not as far)
     { t: 'order', say, down } cubes in order (down: longest first)    { t: 'stairs', n, gap } 1 more each time      { t: 'rods', n, word } rods end to end match the long one   { t: 'worms' }
     { t: 'water', ask: 'level' | 'claim' | 'draw', ... }   { t: 'mass' } big is not always heavy, on a balance    { t: 'words', rows, i } long or short, large or small, heavy or light
     Cubes between 2 numbers (22 Dec, 3 tools for every problem):
     { t: 'gap', pts: [[n, lo, hi, cells]...], ask: 'round' | 'near' }   cubes back to one number, cubes on to the other: the shorter gap is closer
     { t: 'mid', a, b, n, th, claim }      cubes from a to b in 2 equal parts: halfway     { t: 'spaces', a, b, n, at: [k...], den, claim, ask: 'count' | 'start' }  1 cube in each space: what 1 space is, then count on
     { t: 'part', L: [[thing, v]...], den, u: 'inch' | 'whole', from, claim, ask: 'diff' | 'longer' | 'near' | 'draw' }   whole cubes, then the part that is left
     { t: 'below', S: [{ k: 'cmp' | 'under' | 'order' | 'stair' | 'say', v: [...], ... }] }   blocks up and down from 0   { t: 'fit', n, v, box, u, no, h }  which unit fits
     { t: 'string', L: [[thing, v], [thing, v]], s, who: 0 | 1 | 'mid' | 'both', eq: [l, r], say: [...], fin, why, echo, win }   (23 Dec) 2 things that
       cannot go side by side: a string as long as one of them (or between them) goes to each one. fin: [words] are the answer */
  function jobOf(s, I) {
    const j = s.job, [y, o, g, a] = [SM.y, SM.o, SM.g, SM.a].map(f => t => String(t).length > 12 && String(t).includes(', ') ? String(t).split(', ').map(f).join(', ') : f(t)), EN = SM.end, Q = SM.lower(I.text), A = SM.lower(I.answer), all = SM.lower([I.answer].concat(I.how, [I.tp]).join(' ; ')), num0 = [...all.matchAll(/\d+(?:\.\d+)?/g)].map(m => +m[0]), has = v => typeof v === 'number' ? num0.includes(v) : all.includes(SM.lower(v)), okA = ok => { const m = /\b(true|false|yes|no)\b/.exec(all); return !m || /true|yes/.test(m[1]) === ok; }, vd = ok => /yes ?no/.test(Q) || /^\s*(yes|no)\b/.test(A) ? (ok ? 'Yes' : 'No') : ok ? 'True' : 'False';
    const it = s.it.map((x, i) => ({ n: x.name, v: x.len, c: x.c, i })), T = x => /^a |'s |^my /.test(x.n) ? x.n : /^[A-Z]($| )|^[A-Z][a-z]+$/.test(x.n) ? x.n : `the ${x.n}`, CT = x => cap(T(x)), un = s.unit === 'clips' ? 'clip' : 'cube', U1 = v => `${v} ${un === 'clip' ? 'paper clip' : 'cube'}${v === 1 ? '' : 's'}`, D = x => Object.assign({ h: s.h, un, it, twr: 0 }, x), op = (l, r) => d => `${EQW(l)}${TK.EQ.op(':')}${TK.EQ.a(r, d)}`, P = (kind, eq, steps) => ({ kind, eq, steps }), J = { each, cups, between, tens, slide, near, than, pick, order, stairs, rods, worms, water, mass, words, blocks, mixed, gap, mid, spaces, part, below, fit, string };
    return J[j.t] ? J[j.t]() : null;
    function each() {
      if (!it.every(x => has(x.v))) return null; const S = [{ say: `Start at the ${y('end')} of each one. Leave no gaps.`, D: D({ ga: 1 }) }]; it.forEach((x, i) => S.push({ say: `Count along ${T(x)}: ${[o, g, y][i % 3](cnt(x.v))}. ${CT(x)} is ${a(U1(x.v))} long.`, D: D({ cu: it.map((z, k) => k <= i), at: i }) }));
      S[S.length - 1].say += EN('The last number tells how long.', it.map(x => `${x.n}: <b>${x.v}</b>`).join('. ') + '.'); return P('count', op('Length', it.map(x => `${x.n} ${x.v}`).join(', ')), S);
    }
    function cups() {
      const n = it.length, C = v => `${v} cup${v === 1 ? '' : 's'}`, DD = x => D(Object.assign({ h: 0, un: 'cup', nb: 1, it }, x)), mx = Math.max(...it.map(x => x.v)), S = []; if (!it.every(x => has(x.v)) && !it.some(x => has(x.v) && x.v === mx)) return null;
      S.push({ say: n > 1 ? `We cannot tell from the shape. Fill each one with the ${y('same cup')}.` : `Fill ${T(it[0])} with the ${y('same cup')} each time.`, D: DD({ cu: it.map(() => 0) }) }); it.forEach((x, i) => S.push({ say: `${CT(x)}: count the cups. ${[o, g, y, o][i % 4](cnt(x.v))}.`, D: DD({ cu: it.map((z, k) => k <= i), at: i }) }));
      const cu = it.map(() => 1), last = (say, why, echo, x) => S.push({ say: say + EN(why, echo), D: DD(Object.assign({ cu }, x)) });
      if (j.ask === 'order') { const X = it.slice().sort((p, q) => p.v - q.v), r = X.map(x => x.n).join(', '); if (!X.every(x => has(x.n))) return null; last(`Put the fewest cups first: ${a(r)}.`, 'Fewer cups fill it, so it holds less.', `<b>${cap(T(X[0]))}</b> holds the least.`, { it: X, num: 1, from: X.map(x => it.indexOf(x)) }); return P('order', op('Least first', r), S); }
      if (j.ask === 'most') { const W = it.filter(x => x.v === mx); if (W.length !== 1) return null; last(`${mx} is the most. ${a(cap(T(W[0])))} holds the ${n > 2 ? 'most' : 'more'}.`.replace('holds the more', 'holds more'), 'More of the same cup fill it.', `<b>${cap(T(W[0]))}</b> holds ${n > 2 ? 'the most' : 'more'}.`, { win: [it.indexOf(W[0])] }); return P('most', op(n > 2 ? 'Holds the most' : 'Holds more', W[0].n), S); }
      const x = it[n - 1]; last(n > 1 ? `${CT(x)} holds ${a(C(x.v))}. ${CT(it[0])} holds ${C(it[0].v)}.${it[0].v === x.v ? ' They hold the same.' : ''}` : `${CT(x)} ${j.word || 'holds'} ${a(C(x.v))}.`, 'The last number tells how many.', `<b>${C(x.v)}</b> fill ${T(x)}.`, { ans: 1, win: [n - 1] }); return P('count', op('Cups', String(x.v)), S);
    }
    function between() {
      const u = j.u === 'cm' ? 'cm' : 'cube', w = v => u === 'cm' ? `${v} cm` : U1(v), nm = j.names || [w(j.lo), w(j.hi), j.me || 'my line'], IT = [{ n: nm[0], v: j.lo, c: '#f59e42' }, { n: nm[1], v: j.hi, c: '#58b77b' }, { n: nm[2], v: j.v, c: '#a98be8' }], DD = x => D(Object.assign({ un: u, it: IT, h: j.tall }, x)), mid = Array.from({ length: j.hi - j.lo - 1 }, (_, i) => j.lo + 1 + i), or = mid.length > 1 ? `${mid.slice(0, -1).join(', ')} or ${mid[mid.length - 1]}` : String(mid[0]); if (!mid.includes(j.v) || !has(j.v)) return null; const cu = [0, 0, 0].map(() => !j.tall || u === 'cube' ? 1 : 0), lg = j.tall ? 'taller' : 'longer';
      const S = [{ say: `${cap(nm[2])} is ${lg} than ${o(w(j.lo))}. It is shorter than ${g(w(j.hi))}.`, D: DD({ it: IT.slice(0, 2), cu: cu.slice(0, 2), at: 0 }) }, { say: `So the end is after ${j.lo} and before ${j.hi}. The numbers between are ${y(or)}.`, D: DD({ it: IT.slice(0, 2), cu: cu.slice(0, 2), dash: j.lo, d2: j.hi }) }];
      S.push({ say: (j.picks ? `Check each choice: ${j.picks.map(v => v === j.v ? `${v} is between` : `${v} is too ${v <= j.lo ? (j.tall ? 'short' : 'small') : (j.tall ? 'tall' : 'big')}`).join(', ')}. ${cap(nm[2])} is ${a(w(j.v))}.` : `Draw one of them. This is one way: ${a(w(j.v))} long.`) + EN(`${j.v} is more than ${j.lo} and less than ${j.hi}.`, `<b>${j.v}</b> is between ${j.lo} and ${j.hi}.`), D: DD({ cu, dash: j.lo, d2: j.hi, last: 1 }) }); return P('between', op(cap(nm[2]), w(j.v)), S);
    }
    function tens() {
      const L = j.L, IT = L.map((x, i) => ({ n: x[0], v: x[1] / 10, c: ['#f59e42', '#58b77b', '#a98be8', '#f2d14b'][i] })), big = L.findIndex(x => /\bm\b/.test(x[0])), M = L[big][1] / 100, DD = x => D(Object.assign({ it: IT, h: 0, tens: 1 }, x)), cu = IT.map((x, i) => i === big ? 1 : 0), cm = `${L[big][1]} cm`, F0 = [{ say: `Read the unit too. ${y('cm')} is a small unit. ${o('m')} is a big unit.`, D: DD({ ga: 1 }) }, { say: `Each box is 10 cm. ${M === 1 ? '10 boxes make 1 m' : `${M * 10} boxes make ${M} m`}. So ${o(L[big][0])} = ${g(cm)}.`, D: DD({ cu, at: big }) }];
      if (j.ask === 'most') { if (!has(L[big][0])) return null; F0.push({ say: `Now all are in cm: ${L.map(x => x[1]).join(', ')}. The longest is ${a(L[big][0])}.` + EN('Compare lengths in the same unit.', `<b>${L[big][0]}</b> is the longest.`), D: DD({ cu, win: [big] }) }); return P('longest', op('Longest', L[big][0]), F0); }
      if (j.ask === 'over') { const W = L.map((x, i) => i).filter(i => L[i][1] > 10), r = W.map(i => L[i][0]).join(' and '); if (!W.every(i => has(L[i][0]))) return null; F0.push({ say: `The line is at 10 cm. ${a(r)} go past the line.` + EN('Longer than 10 cm means past the line.', `<b>${r}</b> are longer than 10 cm.`), D: DD({ cu, dash: 1, win: W }) }); return P('longer than', op('Longer than 10 cm', r), F0); }
      const [p] = L; if (!okA(false)) return null; F0.push({ say: `${p[1]} is less than ${L[big][1]}. ${p[0]} is shorter than ${L[big][0]}. ${j.who ? `${j.who} is ${a('wrong')}.` : `It is ${a('False')}.`}` + EN('Look at the unit, not only the number.', `<b>${L[big][0]}</b> is longer than ${p[0]}.`), D: DD({ cu, win: [big] }) }); return P('true or false', op(`${p[0]} is longer?`, j.who ? 'No' : 'False'), F0);
    }
    function slide() {
      const V = it.map(x => x.v), k = it.findIndex((x, i) => j.off[i]), x = it[k], st = j.off[k], off = j.off.map(v => v * 40), w = V.indexOf(Math.max(...V)); if (!V.every(has) || !okA(false)) return null;
      return P('compare', op(`${cap(x.n)} is longest?`, vd(false)), [{ say: `Look at the start. ${CT(x)} starts at ${y(st)}, not at 0. It ends at ${st + x.v}.`, D: D({ un: 'cm', off, ga: 1 }) }, { say: `Slide ${T(x)} back to the ${y('start line')}.`, D: D({ un: 'cm', ga: 1, was: off }) }].concat(it.map((z, i) => ({ say: `Count the cm along ${T(z)}: ${[o, g][i % 2](cnt(z.v))}.`, D: D({ un: 'cm', cu: it.map((q, m) => m <= i), at: i }) })), [{ say: `${V[w]} is more than ${x.v}. ${CT(it[w])} is longer. ${a(vd(false))}.` + EN('Start at the same line to compare.', `<b>${CT(it[w])}</b> is longer.`), D: D({ un: 'cm', cu: it.map(() => 1), win: [w] }) }]));
    }
    function near() {
      const v = j.v, u = j.u || 'cm', lo = Math.floor(v), hi = lo + 1, r = v - lo < 0.5 ? lo : hi, x = Object.assign({}, it[0], { v }); if (!has(r)) return null; const DD = q => D(Object.assign({ un: u, h: 0, it: [x], nr: [lo, hi] }, q));
      return P('nearest', op('About', `${r} ${u}`), [{ say: `Start at the ${y('end')} of ${T(x)}. Each box is 1 ${u}.`, D: DD({ ga: 1, nr: 0 }) }, { say: `${o(lo)} boxes are too short. ${g(hi)} boxes are too long. The end is between ${lo} and ${hi}.`, D: DD({ cu: [1], at: 0, nr: 0 }) }, { say: `The end is nearer to ${r}. ${CT(x)} is ${a(`about ${r} ${u}`)} long.` + EN(`Only a little ${r === lo ? 'more' : 'less'} than ${r}.`, `About <b>${r}</b> ${u}.`), D: DD({ cu: [1], dash: v, at: 0 }) }]);
    }
    function than() {
      const L = j.L, IT = [{ n: '1 m stick', v: 1, c: '#f2d14b' }].concat(L.map((x, i) => ({ n: x[0], v: x[1], c: ['#a98be8', '#58b77b', '#8ec9f5', '#f59e42'][i] }))), W = IT.map((x, i) => i).filter(i => IT[i].v > 1), r = W.map(i => IT[i].n).join(' and '), DD = x => D(Object.assign({ it: IT, h: 0, twr: 0 }, x)); if (!W.every(i => has(IT[i].n)) || !W.length) return null;
      return P('longer than', op('Longer than 1 m', r), [{ say: `This is a ${y('1 m stick')}. It is as long as a big step.`, D: DD({ it: IT.slice(0, 1), ga: 1 }) }, { say: 'Think of each real thing. Put it next to the stick.', D: DD({}) }, { say: `Which ones go past the 1 m line? ${a(cap(r))}.` + EN('The others are shorter than the stick.', `<b>${cap(r)}</b> are longer than 1 m.`), D: DD({ dash: 1, win: W }) }]);
    }
    function pick() {
      const x = it[j.i], z = it.filter(q => q !== x), far = x.v >= Math.max(...it.map(q => q.v)), eq = it.every(q => q.v === x.v); if (!has(j.res)) return null;
      return P('compare', op(j.head || cap(j.word), j.res), [{ say: j.off ? `The ${y('ends')} do not start together. It is hard to tell.` : `They start at the ${y('same line')}. Good.`, D: D({ ga: 1, off: j.off ? j.off.map(v => v * 40) : null }) }].concat(j.off ? [{ say: `Slide them to the ${y('same line')}.`, D: D({ ga: 1, was: j.off.map(v => v * 40) }) }] : [], [{ say: eq ? `Look at the other end. They ${o('stop at the same place')}.` : `Look at the other end. ${o(CT(x))} ${far ? 'goes farther' : 'does not go as far'}.`, D: D({ dash: Math.min(...it.map(q => q.v)) === x.v ? x.v : Math.max(...z.map(q => q.v)) }) }, { say: j.say.replace('*', a(j.res)) + EN(eq ? 'They start together and stop together.' : far ? 'It goes past the end of the other one.' : it.length === 2 ? 'The other one goes past its end.' : 'The other ones go past its end.', j.echo), D: D({ win: [j.i] }) }]));
    }
    function order() {
      const X = it.slice().sort((p, q) => j.down ? q.v - p.v : p.v - q.v), l = x => x.n.split(' ')[0], r = X.map(l).join(', '); if (!all.includes(SM.lower(r)) && !all.includes(SM.lower(X.map(l).join(' ')))) return null; const cu = it.map(() => 1), DD = q => D(Object.assign({ h: 0, nb: 1 }, q));
      return P('order', op(j.head, r), [{ say: j.say[0], D: DD({ cu: it.map(() => 0) }) }].concat(it.map((x, i) => ({ say: `${l(x)}: count the cubes. ${[o, g, y][i % 3](cnt(x.v))}.`, D: DD({ cu: it.map((z, k) => k <= i), at: i }) })), [{ say: `${j.say[1]} ${a(r)}.` + EN(j.say[2], `<b>${l(X[0])}</b> is first.`), D: DD({ it: X, cu, num: 1, from: X.map(x => it.indexOf(x)) }) }]));
    }
    function stairs() {
      const N = Array.from({ length: j.n }, (_, i) => ({ n: String(i + 1), v: i + 1, c: '#8ec9f5' })), G0 = N.map((x, i) => i + 1 === j.gap ? { n: '?', v: 0, c: '#f2d14b' } : x), k = j.gap - 1, F2 = N.map((x, i) => i === k ? Object.assign({}, x, { c: '#f2d14b' }) : x), DD = x => D(Object.assign({ h: 1, twr: 1 }, x)); if (!has(j.gap)) return null;
      return P('1 more', op('Missing', j.gap), [{ say: `Look at the towers. Each one is ${y('1 more')}. One tower is missing.`, D: DD({ it: G0, ga: 1 }) }, { say: `The tower before the gap is ${o(k)}. Put 1 more cube on ${k}.`, D: DD({ it: G0, cu: G0.map((x, i) => i === k - 1), at: k - 1 }) }, { say: `1 more than ${k} is ${a(j.gap)}. The tower of ${a(j.gap)} is missing.` + EN('Each step goes up by 1.', `1 more than ${k} is <b>${j.gap}</b>.`), D: DD({ it: F2, cu: F2.map((x, i) => i === k), at: k, win: [k] }) }]);
    }
    function rods() {
      const big = it[0], n = j.n, w = j.word, sm = { n: `${w} rods`, v: big.v, c: '#fff', pcs: n }, IT = [big, sm]; if (!has(j.need || n)) return null; const NW = ['', 'one', 'two', 'three', 'four'][n];
      return P('rods', op(j.head || cap(`${w} rods`), j.res || String(n)), [{ say: `Here is ${T(big)}. We use ${o(`${w} rods`)} to measure it.`, D: D({ it: [big], h: 0, ga: 1, un: 'cube' }) }, { say: `Put ${w} rods end to end. Start at the same line. Count: ${o(cnt(n))}.`, D: D({ it: IT, h: 0, pcN: 1 }) }, { say: `${j.say ? j.say.replace('*', a(j.res)) : `The ends match. ${cap(T(big))} is as long as ${a(`${n} ${w} rods`)}.`}` + EN('Both start and stop at the same place.', n === 2 ? `<b>Double</b> means 2 of the same.` : `<b>${n}</b> ${w} rods match the long rod.`), D: D({ it: IT, h: 0, pcN: 1, dash: big.v }) }]);
    }
    function worms() { const DD = x => D(Object.assign({ h: 0 }, x)); return P('draw', () => EQW('Long and short'), [{ say: `Start both worms at the ${y('same line')}. This is one way.`, D: DD({ it: [it[0]], ga: 1 }) }, { say: `This one goes far. It is ${o('long')}. Now draw one that stops soon.`, D: DD({ grow: 1 }) }, { say: `${a(cap(it[0].n))}: it goes farther. ${a(cap(it[1].n))}: it stops soon.` + EN('Long goes farther than short.', 'One is <b>long</b>. One is <b>short</b>.'), D: DD({ dash: it[1].v }) }]); }
    function water() {
      const X = it.map(x => Object.assign({}, x, { c: '#8ec9f5' })), DD = x => D(Object.assign({ h: 1, wt: 1, it: X }, x)), nm = x => /^[A-B]$/.test(x.n) ? `glass ${x.n}` : `the ${x.n}`;
      if (j.ask === 'level') return !has(j.res) ? null : P('water', op(cap(X[0].n), j.res), [{ say: `Look at the ${y('water')} in the glass.`, D: DD({ ga: 1 }) }, { say: `Find the ${o('top')} of the water. Is it near the top or the bottom of the glass?`, D: DD({ tops: 1 }) }, { say: `The water is close to the top. The glass is ${a(j.res)}.` + EN('There is only a little space left.', `The glass is <b>${j.res}</b>.`), D: DD({ tops: 1, win: [0] }) }]);
      if (j.ask === 'claim') { if (!okA(false)) return null; return P('water', op(j.head, 'False'), [{ say: `Look at the ${y('water')}, not at the shape.`, D: DD({ ga: 1 }) }, { say: j.say[0].replace(/\[([^\]]*)\]/g, (m, x) => o(x)), D: DD({ tops: 1 }) }, { say: `${j.say[1]} It is ${a('False')}.` + EN(j.say[2], j.say[3]), D: DD({ tops: 1, win: j.win }) }]); }
      const k = j.i, kn = X[1 - k], me = X[k]; if (me.v >= kn.v) return null; const Z = X.map((x, i) => i === k ? Object.assign({}, x, { v: 0 }) : x);
      return P('water', op(cap(nm(me)), 'less water'), [{ say: `Look at the ${y('top')} of the water in ${nm(kn)}.`, D: DD({ it: Z, tops: 1 }) }, { say: `${cap(nm(me))} needs ${o('less')} water. Its line must be lower.`, D: DD({ it: X, tops: 1, line: k }) }, { say: `Color under the line. This is one way. ${cap(nm(me))} has ${a('less water')}.` + EN('Lower water is less water.', `${cap(nm(me))} has <b>less</b> water.`), D: DD({ tops: 1, only: k, win: [k] }) }]);
    }
    function mass() {
      const [b, m] = it; if (!has(j.res)) return null; const DD = x => D(Object.assign({ h: 1 }, x));
      return P('mass', op(j.head || 'Heavier', j.res), [{ say: `${CT(b)} is ${y('bigger')}. But big does not always mean heavy.`, D: DD({ ga: 1 }) }, { say: `Put both on a balance. Watch which side goes ${o('down')}.`, D: DD({ bal: 1, tip: 0 }) }, { say: `The side with ${T(m)} goes down. ${a(cap(T(m)))} is heavier.${j.also ? ' ' + j.also : ''}` + EN('The heavier side goes down.', 'Big is <b>not always</b> heavier.'), D: DD({ bal: 1, tip: 1 }) }]);
    }
    function blocks() {   // { t: 'blocks', per, u, box }: each thing in boxes of the same worth
      const w = it[it.length - 1], f = it[0], DD = x => D(Object.assign({ h: 0, box: String(j.per) }, x)); if (!has(w.n) || !has(j.per)) return null;
      return P('compare', op(j.head, w.n), [{ say: `${CT(f)}: put 1 ${j.box}. ${j.fact[0]}`, D: DD({ cu: [1, 0], at: 0 }) }, { say: `${CT(w)}: ${j.fact[1]} Put ${o(`${w.v} boxes`)} end to end.`, D: DD({ cu: [1, 1], at: 1 }) }, { say: `${w.v} boxes is more than 1 box. ${a(cap(w.n))} has more ${j.u}.` + EN(j.fact[2], `<b>${cap(w.n)}</b> has more ${j.u}.`), D: DD({ cu: [1, 1], win: [1] }) }]);
    }
    function mixed() {   // objects of different sizes, then the same cube each time
      const x = it[0], n = j.sz.length; if (Math.abs(j.sz.reduce((p, q) => p + q, 0) - x.v) > 1e-6 || !okA(false)) return null;
      return P('same units', op(`${n} long?`, vd(false)), [{ say: `Look at the objects along ${T(x)}. There are ${o(n)}.`, D: D({ mix: j.sz }) }, { say: `Are they the same size? ${g('No')}. Some are long and some are short.`, D: D({ mix: j.sz, mixH: 1 }) }, { say: `Use the same cube each time. Then the number is fair. Is the answer right? ${a(vd(false))}.` + EN('Mixed sizes do not give a true length.', 'Use the <b>same</b> object every time.'), D: D({ cu: [1] }) }]);
    }
    function hasN(v) { return TK.numsIn(all).some(z => Math.abs(z - v) < 1e-6) || all.replace(/−/g, '-').includes(FC(v)) || !I.answer; }
    function FH(w, n, d) { return `${w ? w + ' ' : ''}<span class="fr"><span>${n}</span><span>${d}</span></span>`; }
    function gap() {
      const X = j.pts.map(([n, lo, hi, c]) => { const N = c || 10, u = (hi - lo) / N, rd1 = v => Math.round(v * 1e4) / 1e4, p = rd1(n - lo), q = rd1(hi - n); return { n, lo, hi, N, u, p, q, r: p === q ? null : p < q ? lo : hi }; }), one = X.length === 1, cb = (d, u) => { const c = Math.round(d / u * 100) / 100, w = `${c} cube${c === 1 ? '' : 's'}`; return Number.isInteger(c) ? (u === 1 || u < 1 ? w : `${w}, ${FC(d)}`) : FC(d); };
      const Z = (x, k) => ({ sp: [{ lo: FC(x.lo), hi: FC(x.hi), n: x.N, pin: [[x.p / x.u, j.th ? 'arrow' : FC(x.n), k > 3 ? 'n' : 'y']], seg: [k > 1 ? [0, x.p / x.u, 'o'] : 0, k > 2 ? [x.p / x.u, x.N, 'g'] : 0].filter(Boolean), br: [k > 1 && x.p ? [0, x.p / x.u, x.u < 1 ? String(Math.round(x.p / x.u)) : FC(x.p), 'o'] : 0, k > 2 && x.q ? [x.p / x.u, x.N, x.u < 1 ? String(Math.round(x.q / x.u)) : FC(x.q), 'g'] : 0].filter(Boolean), win: k > 3 && x.r != null ? (x.r === x.lo ? 0 : x.N) : null }], mo: k }), rd = j.ask === 'round';
      if (one) {
        const x = X[0]; if (x.r == null || !hasN(x.r)) return null; const sm = Math.min(x.p, x.q), bg = Math.max(x.p, x.q), T1 = v => x.u < 1 ? `${Math.round(v / x.u)} cube${Math.round(v / x.u) === 1 ? '' : 's'}` : FC(v);
        return P(rd ? 'round' : 'closer', op(j.head || (rd ? `${FC(x.n)} rounds to` : `${j.th ? cap(j.th) : FC(x.n)} is closer to`), FC(x.r)), [{ say: `${j.th ? cap(j.th) : y(FC(x.n))} is between ${FC(x.lo)} and ${FC(x.hi)}. Lay ${x.N} cubes.${x.u < 1 ? '' : ` Each cube is ${FC(x.u)}.`}`, D: Z(x, 1) }, { say: `Go back to ${FC(x.lo)}. That is ${cb(x.p, x.u).split(', ').map(o).join(', ')}.`, D: Z(x, 2) }, { say: `Go on to ${FC(x.hi)}. That is ${cb(x.q, x.u).split(', ').map(g).join(', ')}.`, D: Z(x, 3) }, { say: `${T1(sm)} is less than ${T1(bg)}. ${j.th ? cap(j.th) : FC(x.n)} is closer to ${a(FC(x.r))}.${rd ? ` It rounds to ${a(FC(x.r))}.` : ''}` + EN('The shorter gap shows the closer number.', `${j.th ? cap(j.th) : FC(x.n)} is closer to <b>${FC(x.r)}</b>.`), D: Z(x, 4) }]);
      }
      if (!X.every(x => hasN(x.n) || j.ask === 'near' && x.r != null && hasN(x.r))) return null;
      return P('closer', op(j.head || (X.every(x => x.r == null) ? 'The arrows' : 'Closer to'), j.res || X.map(x => x.r == null ? `${FC(x.n)}: halfway` : `${FC(x.n)}: ${FC(x.r)}`).join(', ')), X.map((x, i) => ({ say: `${j.nm ? `${j.nm[i]}: ` : ''}${y(FC(x.n))} is ${cb(x.p, x.u).split(', ').map(o).join(', ')} after ${FC(x.lo)}. It is ${cb(x.q, x.u).split(', ').map(g).join(', ')} before ${FC(x.hi)}. ${x.r == null ? `It is ${a('halfway')}.` : `It is closer to ${a(FC(x.r))}.`}` + (i === X.length - 1 ? EN(X.some(q => q.r == null) ? 'The same gap on both sides is halfway.' : 'The shorter gap shows the closer number.', j.echo || (X.every(x => x.r == null) ? 'Halfway is in the <b>middle</b>.' : 'Look for the <b>shorter</b> gap.')) : ''), D: Object.assign(Z(x, 4), { all: 1 }) })));
    }
    function mid() {
      const { a: A0, b: B0 } = j, d = B0 - A0, N = j.n || 10, h = d / 2, v = A0 + h, k = N / 2; if (!hasN(v) || j.claim != null && !okA(j.claim === v)) return null; const w = j.claim != null ? vd(j.claim === v) : '', K = `${k} cube${k === 1 ? '' : 's'}`;
      const Z = q => ({ sp: [{ lo: FC(A0), hi: FC(B0), n: N, pin: [[k, q > 2 ? FC(v) : '?', q > 2 ? 'b' : 'y']], seg: q > 1 ? [[0, k, 'o'], [k, N, 'g']] : [], br: q > 1 ? [[0, k, FC(h), 'o'], [k, N, FC(h), 'g']] : [] }], mo: q === 2 ? 5 : q });
      return P('halfway', w ? op(`${FC(j.claim)}${j.un ? ' ' + j.un : ''}?`, w) : op(j.head || 'Halfway', FC(v) + (j.un ? ' ' + j.un : '')), [{ say: `From ${y(FC(A0))} to ${y(FC(B0))} is ${FC(d)}. Lay ${N} cubes. Each cube is ${FC(d / N)}.`, D: Z(1) }, { say: `Halfway makes 2 equal parts: ${o(K)} and ${g(K)}. Each part is ${FC(h)}.`, D: Z(2) }, { say: `${A0 ? `${FC(A0)} + ${FC(h)} = ` : `Half of ${FC(d)} is `}${a(FC(v))}. ${j.th || 'Halfway is'} ${a(FC(v) + (j.un ? ' ' + j.un : ''))}.${w ? ` Not ${FC(j.claim)}. ${a(w)}.` : j.not ? ` It is not ${FC(j.not)}.` : ''}` + EN('Halfway has the same gap on both sides.', `Halfway is <b>${FC(v)}</b>.`), D: Z(3) }]);
    }
    function spaces() {
      const { a: A0, b: B0, n } = j, d = B0 - A0, e = Math.round(d / n * 1e6) / 1e6, den = j.den, V = k => { if (!den) return FC(Math.round((A0 + e * k) * 1e6) / 1e6); const z = Math.round(A0 * den + k), w = Math.floor(z / den), r = z % den; return r ? `${w ? w + ' ' : ''}${r}/${den}` : String(w); }, H = t => /\//.test(t) ? (m => FH(m[1], m[2], m[3]))(/^(?:(\d+) )?(\d+)\/(\d+)$/.exec(t)) : t, at = j.at || [], ct = v => n > 6 ? `1, 2, 3 ... ${v}` : cnt(v), un = j.un ? ' ' + j.un : '';
      const Z = (q, m) => ({ sp: [{ lo: V(0), hi: V(n), n, num: q > 1 ? n : 0, seg: q > 3 ? [[0, at[m], 'o']] : q > 0 ? [[0, n, 'w']] : [], pin: q > 3 ? at.map((k, i) => [k, i <= m ? V(k) : '?', i <= m ? 'b' : 'y']) : at.map(k => [k, '?', 'y']), br: q === 3 ? [[0, 1, V(1) && den ? `1/${den}` : FC(e), 'g']] : [], mid: (j.lab || []).map(k => [k, V(k)]), win: q === 9 ? 0 : null }], mo: q + 5 });
      if (j.ask === 'start') return !hasN(A0) ? null : P('start', op('Start at', FC(A0)), [{ say: 'A ruler has spaces. Put 1 cube in each space.', D: Z(1) }, { say: `Look at the first cube. It starts at ${o('the first mark')}.`, D: Object.assign(Z(1), { fst: 1 }) }, { say: `The first mark is ${a(FC(A0))}. We start measuring at ${a(FC(A0))}.` + EN('From 0 to 1 is the first whole space.', `Start at <b>${FC(A0)}</b>.`), D: Z(9) }]);
      const S = [{ say: `Look at the ${y('spaces')}, not the marks. Put 1 cube in each space.`, D: Z(1) }];
      if (j.ask === 'count') { if (!hasN(n)) return null; S.push({ say: `Count the cubes: ${o(ct(n))}.`, D: Z(2) }, { say: `The last number is ${n}. There are ${a(`${n} spaces`)}.` + EN('1 cube fills 1 space.', `<b>${n}</b> spaces from ${FC(A0)} to ${FC(B0)}.`), D: Object.assign(Z(2), { mo: 0 }) }); return P('spaces', op('Spaces', String(n)), S); }
      if (!at.length && !hasN(e) || j.claim != null && !okA(j.claim === e)) return null; const w = j.claim != null ? vd(j.claim === e) : '', cl = w ? ` Not ${FC(j.claim)}. ${a(w)}.` : '', vals = at.map(V);
      const nOK = t => /\//.test(t) ? all.replace(/\s+/g, ' ').includes(t) || !I.answer || j.ok : hasN(+t.replace(/,/g, '')); if (!vals.every(nOK)) return null;
      S.push({ say: `Count the cubes: ${o(ct(n))}. There are ${o(`${n} spaces`)}.`, D: Z(2) });
      const last = !at.length; S.push({ say: (den ? `${den} spaces make 1 whole. Each space is ${g('1')} of ${den} equal parts: ${H(`1/${den}`)}.` : `${A0 ? `From ${FC(A0)} to ${FC(B0)} is ${FC(d)}. ` : ''}${FC(d)} ÷ ${n} = ${(last ? a : g)(FC(e))}. Each space is ${(last ? a : g)(FC(e) + un)}.`) + cl + (last ? EN('We share the whole length between the spaces.', `<b>${n}</b> spaces. Each one is <b>${FC(e)}</b>.`) : ''), D: Z(3) });
      if (j.fill) at.forEach((k, i) => { if (i < at.length - 1) return; S.push({ say: `Count on in ${FC(e)}s from ${FC(A0)}: ${a(vals.join(', '))}.${j.claim2 || ''}` + EN(`Each space is ${FC(e)} more.`, `Count on in <b>${FC(e)}s</b>.`), D: Z(4, at.length - 1) }); });
      else at.forEach((k, i) => { const f = Math.floor(k), hf = k - f; S.push({ say: hf && !f ? `${at.length > 1 ? `First ${j.nm || 'arrow'}: g` : 'G'}o ${o('half a space')} from ${V(0)}. Half of ${FC(e)} is ${FC(e / 2)}. It is at ${a(vals[i] + un)}.` : `${at.length > 1 ? `${['First', 'Second', 'Third'][i]} ${j.nm || 'arrow'}: c` : 'C'}ount ${o(`${f} space${f === 1 ? '' : 's'}`)} from ${H(V(0))}${hf ? `: ${V(f)}. Then half a space more, ${FC(e / 2)}` : ''}. It is at ${/\//.test(vals[i]) ? `<span class="dm-a">${H(vals[i])}</span>` : a(vals[i] + un)}.` + (i === at.length - 1 ? EN(den ? `Each space is 1 part of ${den}.` : `Each space is ${FC(e)}.`, `Find <b>1 space</b>. Then count on.`) : ''), D: Z(4, i) }); });
      const res = vals.join(', '); return P('spaces', w && !at.length ? op(`${FC(j.claim)} each?`, w) : at.length ? d2 => `${EQW(j.head || (j.fill ? 'We write' : at.length > 1 ? 'Arrows' : 'Arrow'))}${TK.EQ.op(':')}${/\//.test(res) ? (d2 ? `<span class="eq-a">${vals.map(H).join(', ')}</span>` : TK.EQ.a('?', d2)) : TK.EQ.a(res + un, d2)}` : op('Each space', FC(e)), S);
    }
    function part() {
      if (j.ask === 'draw') { const n = j.L[0][1], U = j.u || 'cm', T0 = `${n} ${U}`; if (!hasN(n)) return null; const Z = (k, m) => ({ sp: [{ thing: 'line', ln: k > 2 ? 1 : 0, len: n, n, of: Math.max(n, 5), num: k > 1 ? n : 0, seg: k > 1 ? [[0, n, 'o']] : [], cnt: 1 }], mo: m }); return P('draw', op('Draw a line', T0), [{ say: `Mark ${y('a dot')}. Put 1 ${U} cubes in a row from the dot.`, D: Z(1, 21) }, { say: `Count the cubes: ${o(cnt(n))}. That is ${o(T0)}.`, D: Z(2, 22) }, { say: `Draw the line from the dot to the end of cube ${n}. The line is ${a(T0)} long.` + EN(`${n} cubes of 1 ${U} fit along it.`, `The line is <b>${T0}</b> long.`), D: Z(3, 26) }]); }
      const den = j.den || 1, wh = j.u === 'whole', un = wh ? '' : ' ' + (j.u || 'inch'), X = j.L.map(([n, v]) => { const w = Math.floor(v + 1e-9), r = Math.round((v - w) * den); return { n, v, w, r }; }), fr = (w, r) => r ? FH(w, r, den) : String(w), Un = x => wh ? '' : x.v === 1 ? ' inch' : ' inches', PN = r => `${r} ${den === 2 ? 'half' : den === 4 ? (r === 1 ? 'fourth' : 'fourths') : (({ 3: 'third', 5: 'fifth', 6: 'sixth', 7: 'seventh', 8: 'eighth' })[den] || 'part') + (r === 1 ? '' : 's')}`, A1 = h => `<span class="dm-a">${h}</span>`, fA = j.from || 0;
      const N = Math.max(...X.map(x => Math.ceil(x.v - 1e-9))), Z = (q, m) => ({ sp: X.map((x, i) => ({ thing: wh ? null : x.n, len: x.v, n: Math.ceil(x.v - 1e-9), of: N, num: i < m || i === m && q > 1 ? x.w : 0, seg: i < m || i === m && q > 1 ? [[0, x.w, 'o']].concat(x.r && (i < m || q > 2) ? [[x.w, x.v, 'g']] : []) : [], cut: x.r && (i < m || i === m && q > 2) ? den : 0, br: x.r && (i < m || i === m && q > 2) ? [[x.w, x.v, `${x.r}/${den}`, 'g']] : [], cnt: wh ? 1 : 0 })), mo: q + 20, at: m });
      const S = [], ok = v => { const z = X[0]; if (Number.isInteger(v)) return hasN(v); return j.ok || new RegExp(`${Math.floor(v)} ?(and )?${z.r}`).test(all); }; if (j.ask !== 'near' && !ok(X[0].v)) return null; const two = X.length > 1;
      X.forEach((x, i) => { const T0 = wh ? '' : /^(the|a) /.test(x.n) ? x.n : `the ${x.n}`; if (!two) S.push({ say: wh ? `Look at ${fr(x.w, x.r)}. The big number tells the wholes.` : fA ? `The ${x.n} starts at ${y(fA)}, not at 0. So do not just read the end. Put inch cubes along it.` : `Put ${y('inch cubes')} along ${T0}. Start at the end.`, D: Z(1, i) });
        S.push({ say: `${two ? `${cap(x.n)}: c` : 'C'}ount the whole ${wh ? 'bars' : 'cubes'}: ${o(cnt(x.w))}.${two && x.r ? ` Then ${g(PN(x.r))}. ${A1(fr(x.w, x.r) + Un(x))}.` : ''}`, D: Z(two ? 3 : 2, i) });
        if (!two && x.r) S.push({ say: `${wh ? 'The next bar is not full' : 'The last cube goes past the end'}. Cut it into ${den} equal parts. We use ${g(PN(x.r))}.`, D: Z(3, i) }); });
      const x = X[0], res = fr(x.w, x.r), end = S.length; let w = ''; if (j.claim != null) { if (!okA(j.claim === x.v)) return null; w = vd(j.claim === x.v); }
      if (two && j.ask === 'longer') { const k = X[0].v > X[1].v ? 0 : 1, b = X[k], s2 = X[1 - k]; if (b.v === s2.v) return null; S.push({ say: `${b.w === s2.w ? `Both have ${b.w} whole ${b.w === 1 ? 'inch' : 'inches'}. ${PN(b.r)} is more than ${PN(s2.r)}.` : `${b.w} whole inches is more than ${s2.w}.`} Circle ${A1(fr(b.w, b.r) + ' in')}.` + EN('Same whole number: compare the parts.', `<b>${PN(b.r)}</b> is more than ${PN(s2.r)}.`), D: Object.assign(Z(3, 1), { mo: 0 }) }); return P('part', d => `${EQW('Longer')}${TK.EQ.op(':')}${d ? A1(fr(b.w, b.r) + ' in') : TK.EQ.a('', 0)}`, S); }
      if (two) { const r = Math.round((X[0].v - X[1].v) * den) / den; if (!hasN(r)) return null; S.push({ say: `The ${X[0].n} goes past the ${X[1].n} by ${a(`${r} cubes`)}. It is ${a(`${r} inches`)} longer.` + EN(`${X[0].w} and a half take away ${X[1].w} and a half is ${r}.`, `The ${X[0].n} is <b>${r} inches</b> longer.`), D: Object.assign(Z(3, 1), { dif: [X[1].v, X[0].v], mo: 25 }) }); return P('part', op('Longer by', `${r} inches`), S); }
      if (j.ask === 'near') { const r = Math.round(x.v); if (!hasN(r)) return null; S.push({ say: `The end is past the middle of cube ${x.w + 1}. It is closer to ${r}. It is ${a(`about ${r} inches`)} long.` + EN(`More than half of the last cube, so we use ${r}.`, `About <b>${r}</b> inches.`), D: Object.assign(Z(3, 0), { mo: 0 }) }); return P('nearest', op('About', `${r} inches`), S); }
      S.push({ say: `${wh ? `${x.w} whole${x.w === 1 ? '' : 's'} and ${PN(x.r)} is ` : x.r ? `${x.w} whole ${x.w === 1 ? 'inch' : 'inches'} and ${PN(x.r)}: ` : `The ${x.n} is `}${A1(res + Un(x))}${x.r || wh ? '' : ' long'}.${w ? ` Not ${j.claim}. ${a(w)}.` : ''}${wh ? ` The parts are ${a(x.w)} and ${A1(fr(0, x.r))}.` : ''}` + EN(wh ? 'A mixed number is wholes and a part.' : 'Count whole inches first. Then count the part.', wh ? `<b>${x.w}</b> whole${x.w === 1 ? '' : 's'} and <b>${PN(x.r)}</b>.` : `The ${x.n} is <b>${x.r ? `${x.w} and ${PN(x.r)}` : x.w}</b> inches.`), D: Object.assign(Z(3, 0), { mo: 0 }) }); void end;
      return P('part', d => w ? `${EQW(`${j.claim} inches?`)}${TK.EQ.a(w, d)}` : `${EQW(wh ? 'Whole and part' : cap(x.n))}${TK.EQ.op('=')}${d ? `<span class="eq-a">${wh ? `${x.w} and ${fr(0, x.r)}` : res + Un(x)}</span>` : TK.EQ.a('?', d)}`, S);
    }
    function below() {
      const M = v => FC(v).replace('-', '−'), ab = v => v === 0 ? 'at 0' : `${FC(Math.abs(v))} ${v < 0 ? 'below' : 'above'} 0`, S = [], R = []; let bad = 0; const all1 = all.replace(/−/g, '-'), tfs = [...A.matchAll(/true|false/g)].map(m => m[0] === 'true'), oneT = j.S.length === 1, tick = ok => (R.push(ok), ` ${a(ok ? 'True' : 'False')}.`), lastI = j.S.length - 1;
      j.S.forEach((q, i) => {
        const V = q.v, nm = q.n || [], N = (v, k) => nm[k] || M(v), fin = i === lastI, E = t => fin ? t : '', Z = x => Object.assign({ bl: { v: V, n: nm, lit: V.map(() => 1) }, mo: 30 }, x);
        const mk = (x, m) => ({ bl: Object.assign({ v: V, n: nm }, x), mo: 30 + (m || 0) }); void Z;
        if (q.k === 'cmp') {
          const [p, r] = V, s2 = p < r ? '<' : p > r ? '>' : '=', hi = p > r ? 0 : 1, W = q.w || 'greater', pick = /less|colder|lower|smaller/.test(W) ? 1 - hi : hi, exp = q.cl, res = `${M(p)} ${s2} ${M(r)}`; if (exp == null && q.ask === 'one' && !(I.exact ? all1.includes(String(V[pick])) || all1.includes(SM.lower(nm[pick] || '~')) : all1.includes(String(V[pick])))) bad = 1; if (exp == null && q.ask !== 'one' && I.exact && !SM.lower(I.answer).replace(/−/g, '-').replace(/\s/g, '').includes(`${p}${s2}${r}`)) bad = 1;
          S.push({ say: `${nm[0] ? `${nm[0]}: ` : ''}${y(M(p))} is ${o(ab(p))}. ${nm[1] ? `${nm[1]}: ` : ''}${y(M(r))} is ${g(ab(r))}.`, D: mk({ lit: [1, 1] }, 1) });
          const fact = `${N(V[hi], hi)} is higher`; let t = '', eqn = res;
          if (exp != null) t = `${fact}. So ${a(res)}. ${q.said ? `“${q.said}”` : `${M(p)} ${exp} ${M(r)}`}:${tick(exp === s2)}`; else t = `${fact}.${q.ask === 'one' ? '' : ` So ${a(res)}.`}${q.ask === 'one' || q.w ? ` ${a(N(V[pick], pick))} is ${W}.` : ''}`;
          S.push({ say: t + E(EN(`${M(V[hi])} is higher up than ${M(V[1 - hi])}.`, q.echo || `Higher is <b>${/warm|cold/.test(W) ? 'warmer' : 'greater'}</b>. Lower is <b>${/warm|cold/.test(W) ? 'colder' : 'less'}</b>.`)), D: mk({ lit: [1, 1], win: [exp == null && q.ask === 'one' ? pick : hi], dash: V[1 - hi] }, 2) }); q.r = q.ask === 'one' ? N(V[pick], pick) : eqn;
        } else if (q.k === 'under') {
          const L = V.filter(v => v < q.line), W = V.map((v, k) => k).filter(k => V[k] < q.line); if (!L.every(v => all1.includes(String(v)))) bad = 1;
          S.push({ say: `Draw blocks from 0 for each number. ${o('Below 0')} is a negative number.`, D: mk({ lit: V.map(() => 1) }, 1) }, { say: `Draw a line at ${y(M(q.line))}. Less than ${M(q.line)} means lower than the line.`, D: mk({ lit: V.map(() => 1), dash: q.line }, 2) }, { say: `${a(L.map(M).join(' and '))} go below the line. ${V.includes(q.line) ? `${M(q.line)} stops at the line, so it is not less.` : ''}` + EN(`They are lower than ${M(q.line)}.`, `Lower is <b>less</b>.`), D: mk({ lit: V.map(() => 1), dash: q.line, win: W }, 3) }); q.r = L.map(M).join(', ');
        } else if (q.k === 'order') {
          const X = V.slice().sort((p, r) => p - r), ok = X.join() === V.join(); S.push({ say: `${V.map(M).join(', ')}: the lowest is ${o(M(X[0]))}. It must be first. ${ok ? '' : `It is not first.`}${tick(ok)}` + E(EN(`In order: ${X.map(M).join(', ')}.`, `The <b>lowest</b> number is first.`)), D: mk({ lit: V.map(() => 1), win: [V.indexOf(X[0])] }, 1) }); q.r = X.map(M).join(', ');
        } else if (q.k === 'stair') {
          const kn = q.know, nx = V.slice(kn), d = V[0] - V[1], say = q.pick || nx; if (!say.every(v => all1.includes(String(v)))) bad = 1;
          S.push({ say: `${V.slice(0, kn).map(M).join(', ')}: each block goes ${o(`${d} lower`)}.`, D: mk({ lit: V.map((v, k) => k < kn ? 1 : 0), st: 1 }, 1) }); if (q.zero) S.push({ say: `Keep going ${d} lower. Go past ${y('0')}: ${V.slice(kn).map(M).join(', ')}.`, D: mk({ lit: V.map(() => 1), st: 1, from: kn }, 4) });
          S.push({ say: `${q.pick ? 'Circle the ones we say:' : 'The next numbers are'} ${a(say.map(M).join(', '))}.${q.tail ? ` ${q.tail[0]}${a(q.tail[1])}.` : ''}` + EN(`Each number is ${d} less than the one before.`, `Count back <b>${d}</b> each time.`), D: mk({ lit: V.map(() => 1), st: 1, win: V.map((v, k) => k).filter(k => say.includes(V[k])), from: q.zero ? null : kn }, q.zero ? 3 : 4) }); q.r = say.map(M).join(', ');
        } else { S.push({ say: q.say + (q.tf != null ? tick(q.tf) : '') + E(EN(q.why, q.echo)), D: mk({ lit: V.map(() => 1), win: q.win, dash: q.dash }, 1) }); q.r = ''; }
      });
      if (bad || R.length && tfs.length && tfs.slice(0, R.length).join() !== R.join() || S.length > 6) return null; void oneT;
      return P('below 0', op(j.head || 'Answer', R.length ? R.map(x => x ? 'True' : 'False').join(', ') : j.S.map(q => q.r).join(', ')), S);
    }
    function fit() {
      const x = { n: j.n, v: j.v, c: '#a98be8' }, DD = z => D(Object.assign({ it: [x], h: j.h ? 1 : 0, twr: j.h ? 1 : 0, box: j.h ? null : j.box }, z)), T0 = `the ${j.n}`; if (!has(j.u) && !has(j.say)) return null; const tw = j.h ? 'tall' : 'long', K = j.v === 1 ? '1 block' : `${j.v} blocks`;
      return P('unit', op(cap(j.n), j.say), [{ say: `Think of a real ${y(j.n)}. ${j.know}`, D: DD({ ga: 1 }) }, { say: `Measure ${T0} with ${j.box} blocks. Count: ${o(cnt(j.v))}. That is ${o(j.say)}.`, D: DD({ cu: [1], at: 0 }) }, { say: `${j.no} So ${T0} is ${a(j.say)} ${tw}. The unit is ${a(j.u)}.` + EN(j.why, `A ${j.n} is about <b>${j.say}</b> ${tw}.`), D: DD({ cu: [1], win: [0] }) }]);
    }
    function string() {
      const Z = j.L.map((x, i) => ({ n: x[0], v: x[1], c: ['#8ec9f5', '#58b77b'][i] })), ST = { n: 'string', v: j.s, c: '#f28c28' }, [p, q] = Z, rel = x => x.v > j.s ? 'longer' : x.v < j.s ? 'shorter' : '', DD = x => D(Object.assign({ h: 0 }, x)); if (!has(j.eq[1])) return null;
      const next = x => rel(x) ? `${CT(x)} is ${g(rel(x))} than the string.` : `${CT(x)} is ${g('as long as')} the string.`, X = j.who === 1 ? [q, p] : [p, q], T2 = j.say || [], S = [{ say: T2[0] || `We cannot put ${T(p)} next to ${T(q)}. Use ${y('a string')}.`, D: DD({ it: Z, ga: 1 }) }];
      S.push({ say: T2[1] || (rel(X[0]) ? `Put the string on ${T(X[0])}. ${next(X[0])}` : `Put the string on ${T(X[0])}. It is ${o('as long as')} ${T(X[0])}.`), D: DD({ it: [X[0], ST], dash: j.s }) });
      S.push({ say: T2[2] || `Move the string to ${T(X[1])}. Start at the same end. ${next(X[1])}`, D: DD({ it: [X[1], ST], dash: j.s }) });
      S.push({ say: j.fin.replace(/\[(.*?)\]/g, (x, w) => a(w)) + EN(j.why || 'We compared each one with the same string.', j.echo), D: DD({ it: [p, ST, q], dash: j.s, win: [].concat(j.win).map(i => i * 2) }) }); return P('string', op(j.eq[0], j.eq[1]), S);
    }
    function words() {
      const k = j.i, R = j.rows, W = R.map(r => r[k]), D2 = (n, x) => D(Object.assign({ wd: R, wn: n, hd: it.map(q => q.n) }, x)); if (!W.every(has)) return null; const me = it[k], ot = it[1 - k];
      return P('words', op(cap(me.n), W.join(', ')), [{ say: `Look at ${o(T(it[0]))} and ${g(T(it[1]))}. Compare them.`, D: D({ ga: 1 }) }].concat(R.map((r, i) => ({ say: `${j.say[i]} ${CT(me)} is ${a(r[k])}. ${CT(ot)} is ${r[1 - k]}.` + (i === R.length - 1 ? EN('We compare it with the one next to it.', `<b>${W.join('</b>, <b>')}</b>.`) : ''), D: D2(i + 1, { mine: k }) }))));
    }
  }
  const tx = (t, x, yy, fs, c, an, dt) => `<text x="${x.toFixed(1)}" y="${(yy + 1).toFixed(1)}" font-size="${fs.toFixed(1)}" font-weight="800" fill="${c || INK}" text-anchor="${an || 'middle'}" dominant-baseline="middle"${dt || ''}>${esc(t)}</text>`, fit = (t, w, m) => Math.max(15, Math.min(m, w / (String(t).length * 0.56 + 0.3)));
  const uTxt = (Z, v) => Z.un === 'cm' ? `${v} cm` : Z.un === 'm' ? `${v} m` : Z.un === 'inch' ? `${v} in` : String(v);
  const cube = (Z, x, y, w, hh, t, i, k, gr) => `<g data-cu="${i}"${k != null ? ` data-k="${k}"` : ''}>${Z.un === 'cup' ? `<path d="M${(x + w * 0.12).toFixed(1)} ${y}L${(x + w * 0.24).toFixed(1)} ${y + hh}H${(x + w * 0.76).toFixed(1)}L${(x + w * 0.88).toFixed(1)} ${y}" fill="#8ec9f5" stroke="${INK}" stroke-width="4" stroke-linejoin="round"/>` : Z.un === 'clip' ? `<rect x="${x + 4}" y="${y + hh * 0.2}" width="${w - 8}" height="${hh * 0.6}" rx="${hh * 0.3}" fill="#fff" stroke="#5f6f80" stroke-width="5"/>` : `<rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${hh.toFixed(1)}" rx="3" fill="${!gr && Z.uc ? Z.uc[k % 2] : gr === 'r' ? '#f6b3ad' : gr ? '#cdeedb' : k % 2 ? '#ffe9d3' : '#ffd8b5'}" stroke="${gr === 'r' ? '#b3261e' : gr ? '#1e8a4c' : Z.uc ? INK : '#e07a1f'}" stroke-width="3"/>`}${t != null ? tx(t, x + w / 2, y + hh / 2, fit(t, w - 4, Math.min(30, hh * 0.7))) : ''}</g>`;
  // the thing that is filled, by its name: centred at cx, standing on yb, H high
  function vess(n, cx, yb, H, win) {
    const k = /tall/.test(n) ? [22, 1] : /big/.test(n) ? [40, 1] : /tub/.test(n) ? [58, 0.62] : /bowl/.test(n) ? [54, 0.5, 'b'] : /mug/.test(n) ? [22, 0.46, 'h'] : /(?:jug|pitcher)/.test(n) ? [36, 0.95, 'h'] : /bottle/.test(n) ? [24, 1, 'n'] : /bucket/.test(n) ? [48, 0.9, 't'] : [26, 0.6], w = k[0], h = H * k[1], y = yb - h, st = `fill="#eef6fd" stroke="${win ? BL : INK}" stroke-width="${win ? 7 : 4}" stroke-linejoin="round"`;
    return `<g data-ves="1">` + (k[2] === 'h' ? `<path d="M${cx + w - 4} ${y + h * 0.2}h14v${h * 0.5}h-14" fill="none" stroke="${win ? BL : INK}" stroke-width="5"/>` : '') + (k[2] === 'b' ? `<path d="M${cx - w} ${y}H${cx + w}C${cx + w} ${yb} ${cx + 26} ${yb} ${cx} ${yb}C${cx - 26} ${yb} ${cx - w} ${yb} ${cx - w} ${y}Z" ${st}/>` : k[2] === 'n' ? `<path d="M${cx - 9} ${y}H${cx + 9}V${y + h * 0.2}L${cx + w} ${y + h * 0.42}V${yb}H${cx - w}V${y + h * 0.42}L${cx - 9} ${y + h * 0.2}Z" ${st}/>` : k[2] === 't' ? `<path d="M${cx - w} ${y}H${cx + w}L${cx + w * 0.7} ${yb}H${cx - w * 0.7}Z" ${st}/>` : `<path d="M${cx - w} ${y}V${yb}H${cx + w}V${y}Z" ${st}/>`) + '</g>';
  }
  // a balance: the heavier side goes down (tip 0: level, 1: the second thing is down)
  function drawBal(Z) {
    // the slide's own two things on its scale: the lower one is the heavy one
    let M = []; try { const S = window.AwsajSlide, L = S.read().S.map(v => S.pieces(v).filter(g => g.n && g.n !== 'gray' && g.E.length < 90)).filter(L => L.length === 2); if (L.length === 1) { const [a, b] = L[0].sort((x, y) => x.b - y.b); if (b.b - a.b > Math.max(a.w, a.h, b.w, b.h) * .08) M = [a, b]; } } catch (e) { M = []; }
    const [p, q] = Z.it, d = Z.tip ? 46 : 0, own = (x, y, i) => { const m = M[i]; if (!m) return ''; const k = Math.min(86 / Math.max(M[0].h, M[1].h), 120 / Math.max(M[0].w, M[1].w)), w = m.w * k, h = m.h * k; return window.AwsajSlide.cut(m, x - w / 2, y + 91 - h, w, h); }, side = (x, y, z, r, i) => `<g data-side="${i}"><line x1="${x}" y1="${y}" x2="${x - 74}" y2="${y + 92}" stroke="${INK}" stroke-width="3"/><line x1="${x}" y1="${y}" x2="${x + 74}" y2="${y + 92}" stroke="${INK}" stroke-width="3"/>${own(x, y, i) || `<rect x="${x - r[0] / 2}" y="${y + 90 - r[1]}" width="${r[0]}" height="${r[1]}" rx="8" fill="${z.c}" stroke="${Z.tip && i ? BL : INK}" stroke-width="${Z.tip && i ? 7 : 3}"/>`}<path d="M${x - 86} ${y + 92}H${x + 86}Q${x} ${y + 128} ${x - 86} ${y + 92}Z" fill="#dfe6ee" stroke="${INK}" stroke-width="4"/>${tx(cap(z.n), x, y + 142, fit(z.n, 220, 28), Z.tip && i ? BL : INK)}</g>`;
    return `<path d="M300 66V270M230 274H370" stroke="${INK}" stroke-width="9" stroke-linecap="round"/><line data-beam="1" x1="130" y1="${66 - d}" x2="470" y2="${66 + d}" stroke="${INK}" stroke-width="10" stroke-linecap="round"/><circle cx="300" cy="66" r="11" fill="#fff" stroke="${INK}" stroke-width="5"/>` + side(130, 66 - d, p, [76, 66], 0) + side(470, 66 + d, q, [38, 34], 1);
  }
  // two things, and the word that fits each one
  function drawWd(Z) {
    let g = ''; const X = [6, 304], cell = (x, y, t, f, st, w, d) => `<g${d}><rect x="${x}" y="${y}" width="290" height="58" rx="9" fill="${f}" stroke="${st}" stroke-width="${w}"/>${tx(t, x + 145, y + 29, 32, st === BL ? BL : INK)}</g>`;
    Z.hd.forEach((t, c) => { g += cell(X[c], 8, cap(t), c ? '#d5f0e0' : '#ffe3c8', c ? '#1e8a4c' : '#e07a1f', 4, ''); }); Z.wd.forEach((r, i) => r.forEach((t, c) => { const on = i < Z.wn; g += cell(X[c], 74 + i * 66, on ? t : '', on && c === Z.mine ? '#dbe8fb' : '#fff', on && c === Z.mine ? BL : '#7b8896', on && c === Z.mine ? 6 : 3, on && i === Z.wn - 1 ? ' data-wn="1"' : ''); })); return g;
  }
  // cubes between 2 numbers: a strip with its 2 end numbers, arrows above it, parts in color, braces under it
  const FC = v => { const n = Math.round(v * 1000) / 1000, [w, d] = String(Math.abs(n)).split('.'); return (n < 0 ? '−' : '') + w.replace(/\B(?=(\d{3})+$)/g, ',') + (d ? '.' + d : ''); };
  const SC = { o: ['#ffd8b5', '#e07a1f'], g: ['#cdeedb', '#1e8a4c'], w: ['#fff', '#7b8896'], y: ['#fde68a', '#d4a514'], b: ['#dbe8fb', BL], n: ['#fff', INK] };
  function lbl(t, x, y, fs, c) {   // a number, or a stacked fraction
    const m = /^(?:(\d+) )?(\d+)\/(\d+)$/.exec(t); if (!m) return tx(t, x, y, fs, c); const w = m[1] ? fs * 0.6 * m[1].length : 0, f = fs * 0.74, bw = Math.max(m[2].length, m[3].length) * f * 0.62 + 4, L = x - (w + bw) / 2;
    return (m[1] ? tx(m[1], L + w / 2 - 2, y, fs, c) : '') + tx(m[2], L + w + bw / 2 + 1, y - f * 0.56, f, c) + `<line x1="${L + w + 1}" y1="${y}" x2="${L + w + bw + 1}" y2="${y}" stroke="${c || INK}" stroke-width="3"/>` + tx(m[3], L + w + bw / 2 + 1, y + f * 0.58, f, c);
  }
  const lw = (t, fs) => /\//.test(t) ? (/ /.test(t) ? fs * 1.5 : fs * 0.8) : t.length * fs * 0.58;
  let MS = [];      // the slide's own things for the rows of drawSp
  function drawSp(Z) {
    let g = '', Y = 0; const many = Z.sp.length > 1;
    Z.sp.forEach((r, ri) => {
      const pn = r.pin && r.pin.length, X0 = r.lo != null ? 46 : 12, X1 = r.lo != null ? 554 : 588, u = r.of ? Math.min((X1 - X0) / r.of, 190) : (X1 - X0) / r.n, X = k => X0 + k * u, frp = pn && r.pin.some(p => /\//.test(p[1])), yp = Y + 4, ph = frp ? 56 : 40, y0 = Y + (pn ? ph + 30 : r.thing ? (many ? 58 : 74) : 8), ch = many ? 50 : 88, yb = y0 + ch; g += `<g data-row="${ri}">`;
      if (r.ln != null) g += `<circle cx="${X0 + 6}" cy="${Y + 44}" r="12" fill="#b3261e"/>${r.ln ? `<line data-ln="1" x1="${X0 + 6}" y1="${Y + 44}" x2="${X0 + r.len * u}" y2="${Y + 44}" stroke="${BL}" stroke-width="12"/>` : ''}`;
      else if (r.thing) { const w = r.len * u, h = many ? 44 : 54, t = Y + 4, pt = Math.min(30, w * 0.2), m = Z.sp.length === MS.length && MS[ri], c = m && m.n ? m.c : /crayon/.test(r.thing) ? '#8ec9f5' : '#f2d14b'; g += `<g data-th="${ri}"><path d="M${X0} ${t}H${X0 + w - pt}L${X0 + w} ${t + h / 2}L${X0 + w - pt} ${t + h}H${X0}Z" fill="${c}" stroke="${INK}" stroke-width="3" stroke-linejoin="round"/>${tx(cap(r.thing), X0 + (w - pt) / 2, t + h / 2, fit(r.thing, w - pt - 8, 28))}</g>`; }
      for (let k = 0; k < r.n; k++) g += `<g data-cell="${k}"><rect x="${X(k)}" y="${y0}" width="${u}" height="${ch}" fill="#fff" stroke="#7b8896" stroke-width="3"/></g>`;
      (r.seg || []).forEach(([p, q, c], si) => { for (let k = Math.floor(p + 1e-9); k < q - 1e-9; k++) { const l = Math.max(p, k), e = Math.min(q, k + 1); g += `<rect data-sg="${si}" data-c="${c}" x="${X(l).toFixed(1)}" y="${y0}" width="${((e - l) * u).toFixed(1)}" height="${ch}" fill="${c === 'w' ? '#eaf0f6' : SC[c][0]}" stroke="${SC[c][1]}" stroke-width="3"/>`; } });
      if (r.cut) for (let k = 1; k < r.cut; k++) g += `<line data-cut="1" x1="${X(r.n - 1 + k / r.cut)}" y1="${y0}" x2="${X(r.n - 1 + k / r.cut)}" y2="${yb}" stroke="${INK}" stroke-width="3" stroke-dasharray="6 5"/>`;
      if (r.num) for (let k = 0; k < r.num; k++) g += `<g data-nm="${ri}">${tx(String(k + 1), X(k + 0.5), y0 + ch / 2, Math.min(30, Math.max(16, u * 0.62)))}</g>`;
      if (r.lo != null) { for (let k = 0; k <= r.n; k++) g += `<line x1="${X(k)}" y1="${yb}" x2="${X(k)}" y2="${yb + (k === 0 || k === r.n ? 16 : 10)}" stroke="${INK}" stroke-width="${k === 0 || k === r.n ? 5 : 3}"/>`;
        [[0, r.lo], [r.n, r.hi]].concat(r.mid || []).forEach(([k, t]) => { const fs = 28, w = lw(t, fs) + 18, w1 = r.win === k, x = Math.max(w / 2 + 3, Math.min(597 - w / 2, X(k))); g += `<g${w1 ? ' data-win="1"' : ''}><rect x="${x - w / 2}" y="${yb + 18}" width="${w}" height="${/\//.test(t) ? 50 : 38}" rx="8" fill="${w1 ? '#dbe8fb' : '#fff3c4'}" stroke="${w1 ? BL : '#d4a514'}" stroke-width="${w1 ? 6 : 3}"/>${lbl(t, x, yb + (/\//.test(t) ? 43 : 37), fs, w1 ? BL : INK)}</g>`; }); }
      if (pn) { const W0 = r.pin.map(p => lw(p[1], 28) + 18), P0 = r.pin.map((p, i) => Math.max(W0[i] / 2 + 3, Math.min(597 - W0[i] / 2, X(p[0])))); r.pin.forEach((p, i) => { const c = SC[p[2]], x = X(p[0]), cx = P0[i], w = W0[i]; g += `<g data-pin="${i}"><path d="M${x} ${y0 - 3}L${x - 11} ${y0 - 21}H${x + 11}Z" fill="#b3261e"/><line x1="${x}" y1="${yp + ph}" x2="${x}" y2="${y0 - 18}" stroke="#b3261e" stroke-width="6"/><rect x="${cx - w / 2}" y="${yp}" width="${w}" height="${ph}" rx="8" fill="${c[0]}" stroke="${c[1]}" stroke-width="4"/>${lbl(p[1], cx, yp + ph / 2, 28, p[2] === 'b' ? BL : INK)}</g>`; }); }
      const yk = yb + (r.lo != null ? 66 : 8); let deep = 0;
      (r.br || []).forEach(([p, q, t, c], i) => { const x1 = X(p) + 3, x2 = X(q) - 3, m = (x1 + x2) / 2, w = lw(t, 30) + 14, cx = Math.max(w / 2 + 3, Math.min(597 - w / 2, m)); deep = Math.max(deep, /\//.test(t) ? 72 : 52); g += `<g data-br="${i}"><path d="M${x1} ${yk}V${yk + 10}H${x2}V${yk}M${m} ${yk + 10}V${yk + 18}" fill="none" stroke="${SC[c][1]}" stroke-width="5"/>${lbl(t, cx, yk + (/\//.test(t) ? 46 : 36), 30, c === 'g' ? '#14693a' : '#a34e06')}</g>`; });
      g += '</g>'; Y = yk + Math.max(deep, many ? 64 : r.lo != null ? (Z.keep || 52) : 72) + (many ? 6 : 0);
    });
    if (Z.dif) { const r = Z.sp[0], u = Math.min(576 / r.of, 190), p = 12 + Z.dif[0] * u, q = 12 + Z.dif[1] * u; g += `<g data-dif="1"><line x1="${p}" y1="0" x2="${p}" y2="${Y - 60}" stroke="${BL}" stroke-width="5" stroke-dasharray="11 7"/><rect x="${p}" y="62" width="${q - p}" height="50" fill="none" stroke="${BL}" stroke-width="8"/></g>`; }
    return [g, Math.max(Y, 190)];
  }
  // blocks up and down from 0
  function drawBl(Z) {
    const b = Z.bl, V = b.v, n = V.length, up = Math.max(0, ...V), dn = Math.min(0, ...V), big = Math.max(up, -dn) > 12, un = big ? 1 : 1, u = Math.min(46, 250 / Math.max(3, up - dn)), hasN0 = b.n && b.n.some(Boolean), T0 = (hasN0 ? 40 : 6) + (up ? 40 : 34), Y0 = T0 + up * u, HH = Y0 - dn * u + 48, gp = 540 / n, w = Math.min(96, gp * 0.62), M = v => FC(v); let g = '';
    V.forEach((v, i) => { const cx = 56 + gp * (i + 0.5), x = cx - w / 2, win = b.win && b.win.includes(i), h = Math.abs(v) * u, y = v > 0 ? Y0 - h : Y0; g += `<g data-bk="${i}">`; if (hasN0) g += tx(b.n[i] || '', cx, 20, fit(b.n[i] || '', gp - 6, 28), win ? BL : INK); if (!b.lit || b.lit[i]) { const c = b.st ? (i % 2 ? ['#ffe9d3', '#e07a1f'] : ['#ffd8b5', '#e07a1f']) : i % 2 ? ['#cdeedb', '#1e8a4c'] : ['#ffd8b5', '#e07a1f'];
      g += `<g data-col="${i}">`; if (big) g += h ? `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c[0]}" stroke="${c[1]}" stroke-width="4"/>` : ''; else for (let k = 0; k < Math.abs(v) / un; k++) g += `<rect x="${x}" y="${v > 0 ? Y0 - (k + 1) * u : Y0 + k * u}" width="${w}" height="${u}" fill="${c[0]}" stroke="${c[1]}" stroke-width="3"/>`; if (win && h) g += `<rect x="${x - 2}" y="${y}" width="${w + 4}" height="${h}" fill="none" stroke="${BL}" stroke-width="7"/>`; g += '</g>';
      const t = M(v), tw = lw(t, 28) + 16, ty = v > 0 ? y - 21 : v < 0 ? Y0 + h + 23 : Y0 - 24; g += `<g data-vl="${i}"><rect x="${cx - tw / 2}" y="${ty - 18}" width="${tw}" height="36" rx="8" fill="${win ? '#dbe8fb' : '#fff'}" stroke="${win ? BL : INK}" stroke-width="${win ? 5 : 3}"/>${tx(t, cx, ty, Math.min(28, (gp - 12) / t.length * 1.6), win ? BL : INK)}</g>`; } g += '</g>'; });
    g = `<line x1="52" y1="${Y0}" x2="596" y2="${Y0}" stroke="${INK}" stroke-width="7"/>${tx('0', 28, Y0, 34)}` + g; if (b.dash != null) { const y = Y0 - b.dash * u; g += `<line data-dash="1" x1="52" y1="${y}" x2="596" y2="${y}" stroke="${BL}" stroke-width="5" stroke-dasharray="11 7"/>`; }
    return [g, Math.max(HH, 180)];
  }
  function moveSp(Z, q, A) {
    const m = Z.mo, last = A('[data-row]').length - 1, slow = L => ({ gap: Math.min(320, 2600 / Math.max(1, L.length)) }), seg = (i, r) => { const L = A(`${r != null ? `[data-row="${r}"] ` : ''}[data-sg="${i}"]`); return q.appear(L, slow(L)); };
    if (Z.fst) return q.light(A('[data-cell="0"]').concat(A('[data-sg]').slice(0, 1))); if (Z.dif) return q.draw(A('[data-dif] line'), { ms: 800 }).fade(A('[data-dif]')); void last;
    if (Z.all) { seg(0); q.fade(A('[data-br="0"]')); seg(1); return q.fade(A('[data-br="1"]')).light(A('[data-win]')); }
    if (m === 1) { const L = A('[data-cell]'); return q.appear(L, slow(L)).fade(A('[data-pin]')); }
    if (m === 2) { seg(0); return q.fade(A('[data-br="0"]')); } if (m === 3 && A('[data-br]').length > 1) { seg(1); return q.fade(A('[data-br="1"]')); } if (m === 3) return q.fade(A('[data-pin]')); if (m === 4 || m === 14) return q.light(A('[data-win]'));
    if (m === 5) { seg(0); seg(1); return q.fade(A('[data-br]')); } if (m === 6) return seg(0); if (m === 7) { const L = A('[data-nm]'); return q.appear(L, slow(L)); } if (m === 8) return q.fade(A('[data-br]')).light(A('[data-cell="0"]')); if (m === 9) { seg(0); return q.light(A('[data-pin]')); }
    if (m === 26) return q.draw(A('[data-ln]'), { ms: 1200 });
    if (m === 21) return q.fade(A('[data-th]')).appear(A('[data-cell]'), { gap: 250 }); if (m === 22) { const L = A('[data-nm]'); return q.appear(L, { gap: 350 }); } if (m === 23) { if (Z.sp.length > 1) { const L = A(`[data-nm="${Z.at}"]`); q.appear(L, { gap: 300 }); } seg(1, Z.at); return q.fade(A(`[data-row="${Z.at}"] [data-br]`)); }
    return q.light(A('[data-seg], [data-pin], [data-br]'));
  }
  function moveBl(Z, q, A) {
    const m = Z.mo - 30, b = Z.bl; if (m === 1) { A('[data-col]').forEach(e => { const i = +e.dataset.col; q.grow(e, { ms: 900, from: b.v[i] < 0 ? 'top' : 'bottom' }).fade(A(`[data-vl="${i}"]`)); }); return q; }
    if (m === 4) { for (let i = b.from || 0; i < b.v.length; i++) q.grow(A(`[data-col="${i}"]`), { ms: 700, from: b.v[i] < 0 ? 'top' : 'bottom' }).fade(A(`[data-vl="${i}"]`)); return q; }
    if (b.dash != null && m === 2) return q.draw(A('[data-dash]'), { ms: 900 }); return q.light(A((b.win || []).map(i => `[data-bk="${i}"]`).join() || '[data-bk]'));
  }
  // the slide's own things for this tool's things (tk/slidecolors.js): one for each item, or none. "Draw a longer one": only the first is on the slide
  function mine(ctx) {
    const S = window.AwsajSlide, k = ctx.dplan || ctx.loaded; if (!S || !S.match || !ctx.s.it.length) return []; if (ctx._umk === k && ctx._umm) return ctx._umm;
    const I = ctx.s.it, L = I.map(x => x.len); let M = null; try { M = S.match(L, I.map(x => x.name)); if (!M && I.length === 2 && /^(my|new|your) /i.test(I[1].name)) M = S.match(L.slice(0, 1), []); } catch (e) { M = null; }
    if (k) { ctx._umk = k; ctx._umm = M || []; } return M || [];
  }
  // the things that only the steps name (A and B): by name, when their lengths fit the slide's things
  function named(ctx) {
    const p = ctx._ump, S = window.AwsajSlide; if (!p || !p.steps || !S || !S.match) return null; if (ctx._umn && ctx._umn.p === p) return ctx._umn.O; let O = null; const V = {}, Q = p.steps.flatMap(x => (x.D && x.D.it) || []), more = Q.some(q => q.i >= ctx.s.it.length); Q.forEach(q => { if ((q.i == null || more) && !q.pcs && q.v > 0) V[q.n] = q.v; });
    const N = Object.keys(V); if (N.length > 1) try { const M = S.match(N.map(n => V[n]), N, true); if (M && M.every(m => m.n)) { O = {}; N.forEach((n, i) => { O[n] = M[i]; }); } } catch (e) { O = null; } ctx._umn = { p, O }; return O;
  }
  // two things and the string between them
  function stringOf(ctx, j) {
    if (ctx._umj && ctx._umj.j === ctx.dplan) return ctx._umj; const O = {}, X = [[j.L[0][0], j.L[0][1]], ['string', j.s], [j.L[1][0], j.L[1][1]]]; try { const M = window.AwsajSlide.match(X.map(x => x[1]), []); if (M && M.every(m => m.n)) X.forEach((x, i) => { O[x[0]] = M[i]; }); } catch (e) { /* its own colors */ }
    O.j = ctx.dplan; return ctx._umj = O;
  }
  function drawDm(ctx, Z) {
    if (Z.sp || Z.bl) { MS = []; if (Z.sp && Z.sp.every(r => r.thing) && window.AwsajSlide && window.AwsajSlide.match) try { MS = window.AwsajSlide.match(Z.sp.map(r => r.len), []) || []; } catch (e) { MS = []; } const [g0, H0] = Z.sp ? drawSp(Z) : drawBl(Z), svg0 = `<svg viewBox="0 0 600 ${H0}" xmlns="${NS}" role="img" aria-label="Measure">${g0}</svg>`; if (ctx._anim || ctx._dmp !== svg0 || !ctx.svg || !ctx.svg() || !ctx.svg().hasAttribute('data-dmp')) { ctx.v.box.innerHTML = svg0.replace('<svg ', '<svg data-dmp="1" '); ctx._dmp = svg0; } return size(ctx, 600, H0); }
    // the cubes that measure have the color of the slide's cubes
    if ((Z.un === 'cube' || Z.un === 'cm' || !Z.un) && !Z.uc && window.AwsajSlide && window.AwsajSlide.read) { const R = window.AwsajSlide.read(), q = R && R.cube; if (q && q.length === 1 && q[0].k > 1) Z = Object.assign({}, Z, { uc: [window.AwsajSlide.tint(q[0].c, .55), window.AwsajSlide.tint(q[0].c, .7)] }); }
    const jS = (ctx.s.job || {}).t === 'string' && !Z.wt ? stringOf(ctx, ctx.s.job) : null, MN = Z.wt ? [] : mine(ctx), JN = Z.wt || jS ? null : named(ctx), lone1 = MN.length < ctx.s.it.length && MN[0], T = Z.it.map(q => { const m = jS && jS[q.n] || JN && JN[q.n] || q.i != null && !q.pcs && MN[q.i]; return m && m.n ? Object.assign({}, q, { c: m.c, m }) : lone1 && q.i === 1 && window.AwsajSlide.name(q.c) === lone1.n ? Object.assign({}, q, { c: lone1.n === 'blue' ? '#f59e42' : '#3b7dd8' }) : q; }), n = T.length, mx = Math.max(...T.map(x => x.v), 1); let g = '', HH;
    if (!Z.h) {
      const X0 = Z.un === 'cup' ? 140 : 24, off = Z.off || [], xo = Math.max(0, ...off.map(v => v / 40)), u = Math.min(72, (576 - X0) / Math.max(mx + xo, 4), Z.num ? 505 / mx : 99), nmH = T.some(x => x.n.length > 1) ? 34 : 4, bh = Z.nb ? 0 : n > 4 ? 26 : n > 3 && Z.cu ? 30 : n > 2 ? 44 : 60, ch = Z.cu ? Math.max(38, Math.min(u, 54)) : 0, row = nmH + bh + (Z.cu ? ch + 4 : 0) + (n > 4 ? 0 : n > 2 ? 8 : 16) + (Z.un === 'cup' && n < 3 ? 20 : 0), y0 = 6; HH = y0 + n * row + (Z.big ? Math.min(2 * u, 70) + 6 : 0) + (Z.mix ? 64 : 0) + (Z.dot && !Z.cu ? 20 : 0);
      if (Z.ga) g += `<line data-ga="1" x1="${X0}" y1="2" x2="${X0}" y2="${Math.max(HH, 150)}" stroke="#d4a514" stroke-width="6"/>`;
      T.forEach((q, i) => {
        const x = X0 + (off[i] || 0) / 40 * u, w = q.v * u, y = y0 + i * row, by = y + nmH, win = Z.win && Z.win.includes(i), pt = /pencil|crayon|marker|\bpen\b/.test(q.n) ? Math.min(26, w * 0.2) : 0; g += `<g data-dmi="${i}">`;
        if (Z.ghost || Z.nb) { /* the thing to draw is not there yet */ } else if (q.pcs) { const pw = w / q.pcs; for (let k = 0; k < q.pcs; k++) g += cube(Z, x + k * pw, by, pw, bh, k + 1, i, k, /^red/.test(q.n) ? 'r' : 0); }
        else if (q.m && (Z.h ? 0 : 1) && window.AwsajSlide.cut) { const ch0 = Math.max(12, Math.min(bh, w * q.m.h / q.m.w)); g += `<g data-bar="${i}">${window.AwsajSlide.cut(q.m, x, by + (bh - ch0) / 2, w, ch0) || `<rect x="${x}" y="${by}" width="${w}" height="${bh}" rx="12" fill="${q.c}" stroke="${INK}" stroke-width="3"/>`}${win ? `<rect x="${x - 4}" y="${by - 3}" width="${w + 8}" height="${bh + 6}" rx="8" fill="none" stroke="${BL}" stroke-width="6"/>` : ''}</g>`; }
        else g += `<g data-bar="${i}">${pt ? `<path d="M${x} ${by}H${x + w - pt}L${x + w} ${by + bh / 2}L${x + w - pt} ${by + bh}H${x}Z" fill="${q.c}" stroke="${win ? BL : INK}" stroke-width="${win ? 7 : 3}" stroke-linejoin="round"/>` : `<rect x="${x}" y="${/line|string/.test(q.n) ? by + bh / 2 - 9 : by}" width="${w}" height="${/line|string/.test(q.n) ? 18 : bh}" rx="${/ribbon|bar|rod|^.$/.test(q.n) ? 4 : 12}" fill="${q.c}" stroke="${win ? BL : INK}" stroke-width="${win ? 7 : 3}"/>`}</g>`;
        if (Z.un === 'cup') g += vess(q.n, 70, y + row - 14, Math.min(92, row - 16), win); if (q.n.length > 1) g += tx(cap(q.n), Z.dash != null && Z.dash >= 0 && x + 6 < X0 + Z.dash * u && x + 6 + q.n.length * 15 > X0 + Z.dash * u ? X0 + Z.dash * u + 10 : x + 6, y + 17, 26, win ? BL : INK, 'start'); else g += `<circle cx="${x + 26}" cy="${by + bh / 2}" r="18" fill="#fff" stroke="${win ? BL : INK}" stroke-width="3"/>${tx(q.n, x + 26, by + bh / 2, 25)}`;
        if (Z.cu && Z.cu[i]) { for (let k = 0; k < (Z.cuN != null && Z.cuI === i ? Z.cuN : q.v); k++) g += cube(Z, x + k * u, by + bh + 4, u, ch, Z.box || (Z.tens ? (u < 36 ? null : (k + 1) * 10) : k + 1), i, k); if (!(Z.cuN != null && Z.cuI === i) && (n > 1 || Z.ans) && !q.self && !(Z.nb && Z.num) && !Z.tens && !Z.box) { const t = uTxt(Z, q.v) + (Z.ans && Z.un === 'cube' && !Z.big ? (q.v === 1 ? ' cube' : ' cubes') : Z.ans && Z.un === 'clip' ? ' clips' : ''), hi = Z.ans || Z.at === i || win; if (!Z.big) { const fs = 28, tw = t.length * 17 + 22, cx = q.n.length > 1 ? Math.max(Math.min(x + w - tw / 2, 590 - tw / 2), x + q.n.length * 16 + 26 + tw / 2) : x + w - tw / 2 - 8 > x + 46 + tw / 2 ? x + w - tw / 2 - 8 : x + w + tw / 2 + 8, cy = q.n.length > 1 ? y + 16 : by + bh / 2; g += `<g data-ct="${i}"><rect x="${cx - tw / 2}" y="${cy - 17}" width="${tw}" height="34" rx="8" fill="#fff" stroke="${hi ? BL : INK}" stroke-width="3"/>${tx(t, cx, cy, fs, hi ? BL : INK)}</g>`; } } }
        if (Z.tens && u < 36 && Z.cu && Z.cu[i]) for (let k = 5; k < q.v; k += 10) g += tx('100 cm', x + k * u, by + bh + 4 + ch / 2, 30);
        if (Z.mix) { let mxx = x; Z.mix.forEach((v, k) => { const c = Z.mixH ? (v === Math.max(...Z.mix) ? ['#d5f0e0', '#1e8a4c'] : ['#ffe3c8', '#e07a1f']) : ['#fff', '#5f6f80']; g += `<g data-cu="m"><rect x="${mxx + 2}" y="${by + bh + 8}" width="${v * u - 4}" height="${v > 1 ? 50 : 34}" rx="${k % 2 ? 18 : 6}" fill="${c[0]}" stroke="${c[1]}" stroke-width="4"/>${tx(String(k + 1), mxx + v * u / 2, by + bh + (v > 1 ? 33 : 25), 25)}</g>`; mxx += v * u; }); }
        if (Z.big) { const by2 = by + bh + ch + 10; for (let k = 0; k < q.v / 2; k++) g += cube(Z, x + k * 2 * u, by2, 2 * u, Math.min(2 * u, 70), k + 1, 'b', k, 1); }
        g += '</g>';
        if (Z.dot) Z.dot.forEach((v, k) => { g += `<circle data-dot="${k}" cx="${X0 + v * u}" cy="${by + bh / 2}" r="10" fill="${BL}"/>`; });
      });
      if (Z.dash != null && Z.d2 == null) g += `<line data-dash="1" x1="${X0 + Z.dash * u}" y1="0" x2="${X0 + Z.dash * u}" y2="${HH}" stroke="${BL}" stroke-width="5" stroke-dasharray="11 7"/>`;
      if (Z.d2 != null) g = `<line data-dash="1" x1="${X0 + Z.dash * u}" y1="0" x2="${X0 + Z.dash * u}" y2="${HH}" stroke="${BL}" stroke-width="5" stroke-dasharray="11 7"/>` + g;
      if (Z.d2 != null) g = `<line data-dash="1" x1="${X0 + Z.d2 * u}" y1="0" x2="${X0 + Z.d2 * u}" y2="${HH}" stroke="#1e8a4c" stroke-width="5" stroke-dasharray="11 7"/>` + g;
      if (Z.num) T.forEach((q, i) => { const cx = Math.min(576, X0 + q.v * u + 26), cy = y0 + i * row + nmH + (Z.nb ? ch / 2 + 4 : bh / 2); g += `<g data-num="1"><circle cx="${cx}" cy="${cy}" r="19" fill="#dbe8fb" stroke="${BL}" stroke-width="4"/>${tx(String(i + 1), cx, cy, 26, BL)}</g>`; });
      HH = Math.max(HH, 170);
    } else {
      const TH = Z.wt ? 190 : 214, top = Z.num || Z.cu || Z.ans ? 40 : 14, u = Math.min(Z.wt ? 19 : 52, TH / (Z.wt ? 10 : mx)), gap = 580 / n, w = Z.wt ? Math.min(110, gap * 0.62) : Math.min(110, gap * 0.5, Math.max(48, u * 1.5)), th = Z.wt ? TH : mx * u, B = top + th; HH = B + 46;
      g += `<line${Z.ga ? ' data-ga="1"' : ''} x1="10" y1="${B + 3}" x2="590" y2="${B + 3}" stroke="${Z.ga && !Z.wt ? '#d4a514' : INK}" stroke-width="6"/>`;
      T.forEach((q, i) => {
        const cx = 10 + gap * (i + 0.5), x = cx - w / 2, hh = q.v * u, win = Z.win && Z.win.includes(i), up = Z.off && Z.off[i] ? Z.off[i] / 40 * u : 0; g += `<g data-dmi="${i}">`;
        if (Z.wt) { const iw = w - 12; g += hh && Z.line !== i ? `<rect data-wa="${i}" x="${x + 6}" y="${B - hh}" width="${iw}" height="${hh}" fill="${q.c}"/>` : ''; if (Z.tops && (hh || Z.line === i)) g += `<line data-top="${i}" x1="${x - 14}" y1="${B - hh - 1}" x2="${x + w + 14}" y2="${B - hh - 1}" stroke="#e07a1f" stroke-width="6"/>`; g += `<path d="M${x} ${B - TH - 8}V${B}H${x + w}V${B - TH - 8}" fill="none" stroke="${win ? BL : INK}" stroke-width="${win ? 9 : 5}"/>`; }
        else { const seg = Z.twr; g += `<g data-bar="${i}">`; const cw = q.m && !seg ? Math.min(gap * 0.84, hh * q.m.w / q.m.h) : 0, own = cw && window.AwsajSlide.cut(q.m, cx - cw / 2, B - hh - up, cw, hh), ball = !own && /ball|apple/.test(q.n); if (own) g += own + (win ? `<rect x="${cx - cw / 2 - 5}" y="${B - hh - 4}" width="${cw + 10}" height="${hh + 5}" rx="8" fill="none" stroke="${BL}" stroke-width="7"/>` : ''); else if (ball) g += `<circle cx="${cx}" cy="${B - hh / 2 - up}" r="${hh / 2}" fill="${q.c}" stroke="${win ? BL : INK}" stroke-width="${win ? 8 : 4}"/>`; else if (seg) for (let k = 0; k < q.v; k++) g += `<g${Z.cu && Z.cu[i] ? ` data-cu="${i}"` : ''}><rect x="${x}" y="${B - (k + 1) * u - up}" width="${w}" height="${u}" rx="3" fill="${q.c}" stroke="${INK}" stroke-width="3"/>${Z.cu && Z.cu[i] ? `<circle cx="${cx}" cy="${B - (k + 0.5) * u - up}" r="${Math.min(17, u * 0.46)}" fill="#fff"/>${tx(String(k + 1), cx, B - (k + 0.5) * u - up, Math.min(26, u * 0.72))}` : ''}</g>`; else g += `<rect x="${x}" y="${B - hh - up}" width="${w}" height="${hh}" rx="8" fill="${q.c}" stroke="${INK}" stroke-width="3"/>`; if (win && !ball && !own) g += `<rect x="${x - 4}" y="${B - hh - 4}" width="${w + 8}" height="${hh + 5}" rx="6" fill="none" stroke="${BL}" stroke-width="7"/>`; g += '</g>'; }
        g += tx(cap(q.n), cx, B + 26, fit(q.n, gap - 6, 28), win ? BL : INK);
        if (Z.num) g += `<g data-num="1"><circle cx="${cx}" cy="${B - (Z.wt ? TH + 16 : hh + 22)}" r="17" fill="#dbe8fb" stroke="${BL}" stroke-width="4"/>${tx(String(i + 1), cx, B - (Z.wt ? TH + 16 : hh + 22), 24, BL)}</g>`;
        else if (Z.cu && Z.cu[i] && (n > 1 || Z.ans)) g += `<g data-ct="${i}">${tx(uTxt(Z, q.v) + (Z.ans && Z.un === 'cube' ? ' cubes' : ''), cx, B - hh - 20, 30, Z.ans || Z.at === i || win ? BL : INK)}</g>`;
        g += '</g>';
      });
      if (Z.up) { const x = 10 + gap / 2 - w / 2 - 46, y2 = B - T[0].v * u; g += `<g data-up="1"><line x1="${x}" y1="${B - 4}" x2="${x}" y2="${y2 + 16}" stroke="#e07a1f" stroke-width="9"/><path d="M${x - 17} ${y2 + 24}L${x} ${y2 + 2}L${x + 17} ${y2 + 24}Z" fill="#e07a1f"/></g>`; }
      if (Z.dash != null) g += `<line data-dash="1" x1="10" y1="${B - Z.dash * u}" x2="590" y2="${B - Z.dash * u}" stroke="${BL}" stroke-width="5" stroke-dasharray="11 7"/>`;
      if (Z.d2 != null) g += `<line data-dash="1" x1="10" y1="${B - Z.d2 * u}" x2="590" y2="${B - Z.d2 * u}" stroke="#1e8a4c" stroke-width="5" stroke-dasharray="11 7"/>`;
    }
    if (Z.bal) { g = drawBal(Z); HH = 300; } if (Z.wd) { g = drawWd(Z); HH = 26 + (Z.wd.length + 1) * 66; }
    // the kit draws again when the room changes size: the same picture stays, so its motion is not cut off
    const svg = `<svg viewBox="0 0 600 ${HH}" xmlns="${NS}" role="img" aria-label="Measure">${g}</svg>`; if (ctx._anim || ctx._dmp !== svg || !ctx.svg || !ctx.svg() || !ctx.svg().hasAttribute('data-dmp')) { ctx.v.box.innerHTML = svg.replace('<svg ', '<svg data-dmp="1" '); ctx._dmp = svg; } size(ctx, 600, HH);
  }
  // things slide to the start line, cubes drop in one by one, the end line is drawn, an order moves each thing to its place
  function moveDm(Z) {
    return (q, svg) => {
      const A = t => [...svg.querySelectorAll(t)], one = t => svg.querySelector(t); if (Z.sp) return moveSp(Z, q, A); if (Z.bl) return moveBl(Z, q, A); const n = Z.it.length;
      if (Z.mix) return Z.mixH ? q.light(A('[data-cu="m"]')) : q.appear(A('[data-cu="m"]'), { gap: 450 });
      if (Z.wd) return q.appear(A('[data-wn]'), { gap: 500 });
      if (Z.bal) { if (!Z.tip) return q.fade(A('[data-side]'), { gap: 400 }); const [l, r] = A('[data-side]'); const b = one('[data-beam]'); b.style.transformOrigin = '300px 66px'; q.move(l, { dy: 46, ms: 1200 }).move(r, { dy: -46, ms: 1200, with: true }).to(b, [{ transform: 'rotate(-15.1deg)' }, { transform: 'rotate(0deg)' }], { ms: 1200, with: true }); return q; }
      if (Z.line != null) return q.draw(one(`[data-top="${Z.line}"]`), { ms: 900 }); if (Z.only != null) return q.grow(one(`[data-wa="${Z.only}"]`), { ms: 1100, from: 'bottom' });
      if (Z.last) return q.appear(A(`[data-cu="${n - 1}"]`), { gap: 250 });
      if (Z.d2 != null) return q.draw(A('[data-dash]'), { ms: 800 });
      if (Z.was) { Z.was.forEach((v, i) => { if (v) q.move(one(`[data-dmi="${i}"]`), Object.assign(Z.h ? { dy: -v } : { dx: v * 1.2 }, { ms: 1100 })); }); return q; }
      if (Z.from) { const b = A('[data-dmi]').map(e => e.getBBox()), gp = Z.h ? 580 / n : (one('svg') || svg).viewBox.baseVal.height / n; A('[data-dmi]').forEach((e, i) => q.to(e, [{ transform: Z.h ? `translate(${(Z.from[i] - i) * gp}px,0px)` : `translate(0px,${(Z.from[i] - i) * gp}px)` }, { transform: 'translate(0px,0px)' }], { ms: 1200, with: i > 0 })); q.appear(A('[data-num]')); return q; }
      if (Z.up && Z.dash == null) return q.grow(A('[data-up]'), { ms: 1100, from: 'bottom' });
      if (Z.pcN && Z.dash == null) return q.appear(A('[data-dmi="1"] [data-cu]'), { gap: 450 });
      if (Z.win) { q.light(Z.win.map(i => one(`[data-dmi="${i}"]`))); return q; }
      if (Z.ans) { if (Z.dot) q.grow(A('[data-bar]'), { ms: 1300 }); return q.fade(A('[data-ct]')); }
      if (Z.big) return q.appear(A('[data-cu="b"]'), { gap: 450 });
      if (Z.cu) { const i = Z.at || 0, c = A(`[data-cu="${i}"]`); q.appear(c, { gap: Math.min(450, 3800 / c.length) }).fade(A(`[data-ct="${i}"]`)); if (Z.dot) q.appear(A('[data-dot="1"]')); return q; }
      if (Z.grow) return q.grow(A('[data-bar="1"]'), { ms: 1300, from: Z.h ? 'bottom' : undefined });
      if (Z.tops) return q.draw(A('[data-top]'), { ms: 700 }); if (Z.dash != null) return q.draw(A('[data-dash]'), { ms: 900 });
      if (Z.dot) return q.appear(A('[data-dot]')); if (Z.wt) return q.grow(A('[data-wa]'), { ms: 1000, from: 'bottom' });
      return q.fade(A('[data-dmi]'), { gap: 200, ms: 500 }).light(A('[data-ga]'));
    };
  }
  /* Try it: lay the cubes 1 at a time to the end of the thing (+), tap the longer one or the glass with the most water, tap
     them in order. The other steps keep their boxes */
  function tryOf(p, Y) {
    const S = p.steps, bare = x => x.replace(/<[^>]+>/g, ''), cl = p.kind; let laid = 0;
    return S.map((x, i) => { const B = x.D, A = i && S[i - 1].D, say = bare(window.AwsajCount.ends(x.say)), T = B.it; if (!A || !T || !A.it || B.sp || B.bl || A.sp || A.bl) return undefined;
      const nw = (B.cu || []).map((z, k) => z && !(A.cu && A.cu[k]) ? k : -1).filter(k => k >= 0);
      if (!laid && !B.h && !B.tens && !B.box && !B.big && !B.num && B.nr == null && nw.length === 1 && Number.isInteger(T[nw[0]].v) && T[nw[0]].v > 1 && T[nw[0]].v <= 12 && !T[nw[0]].pcs && /[Cc]ount/.test(say) && B.un !== 'cup') { const k = nw[0], v = T[k].v, w = B.un === 'clip' ? 'paper clip' : 'cube'; laid = 1;
        return Y.step({ ask: `${/Each cube is 1 \w+\./.test(say) ? say.match(/Each cube is 1 \w+\./)[0] + ' ' : ''}Lay ${w}s from the start to the end${T.length > 1 && T[k].n.length > 1 ? ` of the ${T[k].n.replace(/^(the|my) /, '')}` : T.length > 1 ? ` of ${T[k].n}` : ''}. Tap +.`, want: v, max: v + 1, low: 'It is not at the end yet.', high: 'That is past the end. Tap −.', plusL: `Lay 1 more ${w}`, D: n => ({ ...B, cuI: k, cuN: n, ans: 0, at: null }) }); }
      if (B.num && T.length > 2 && A.it.length === T.length) { const W = T.map(q => A.it.findIndex(z => z.n === q.n && z.v === q.v)); if (W.every(z => z >= 0) && new Set(W).size === W.length) return Y.pick({ ask: `Tap them in order. ${(say.match(/\w+ (?:water |comes |one )?first\b/) || ['Tap the first one first'])[0].replace(/^(\w)/, z => z.toUpperCase())}.`, at: '[data-dmi]', key: 'dmi', seq: 1, want: W, D: { ...A, win: null }, hint: 'Look at them again.' }); }
      const wn = (B.win || []).filter(z => !(A.win || []).includes(z)); if (!B.num && !B.bal && !A.bal && wn.length && wn.length < T.length && T.length < 6 && A.it.length === T.length && !/[<>=]/.test(say) && /^(compare|water|same|longest)$/.test(cl)) { const q = Y.which(x.say, wn.length); if (q) return Y.pick({ ask: q, at: '[data-dmi]', key: 'dmi', want: wn, D: A, hint: B.wt ? 'Look at the top of the water.' : B.h ? 'Look at the tops.' : 'Look at the other ends.' }); }
      return undefined; });
  }
  function demo(ctx, Pb) {
    if (!ctx.start || !SM) return null; const s = JSON.parse(ctx.start); let p = null; try { const I0 = SM.info(Pb); if (s.q) Object.assign(I0, { text: s.q, low: SM.lower(s.q) }); p = s.job ? jobOf(s, I0) : planOf(s, I0); } catch (e) { p = null; if (window.__jobErr) window.__jobErr(e); }
    if (p) p.steps = p.steps.filter(Boolean);
    ctx._ump = p || null; const Y = window.AwsajTry, pl = p && SM.demo(ctx, { kind: p.kind, eq: p.eq, steps: p.steps.map(x => ({ say: x.say, run: S => { S.dm = x.D; }, mo: moveDm(x.D) })) });
    return pl && Y ? Y.on(ctx, pl, p, tryOf(p, Y), { names: ((p.steps[0].D || {}).it || []).map(x => x.n) }) : pl;
  }
  const def = {
    demo,
    key: 'unitmeasure', title: 'Measure with units', icon: '📐', place: 'band', kit: 'Line', ctrlAt: ctx => (ctx.s && ctx.s.h ? 'side' : 'under'), headH: 0, winId: 'p-unitmeasure', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.6, 860),
    init(cfg) {
      const h = cfg.mode === 'height' || /tall|height|tower/i.test(cfg.label || '');
      let items = Array.isArray(cfg.items) ? cfg.items : h ? [{ name: 'red tower', len: 7, color: 'red' }, { name: 'blue tower', len: 4, color: 'blue' }] : [{ name: 'red ribbon', len: 8, color: 'red' }, { name: 'blue ribbon', len: 5, color: 'blue' }];
      const it = items.slice(0, 4).map((x, i) => typeof x === 'object' && x ? { name: String(x.name || 'item ' + (i + 1)), len: (+x.len === 0 && x.len !== "" && x.len != null ? 0 : clamp(num(x.len != null ? x.len : x.value) || 4, 1, 15)), c: W3.colHex(x.color || COLS[i]) || W3.colHex(COLS[i]) } : { name: 'item ' + (i + 1), len: clamp(num(x) || 4, 1, 15), c: W3.colHex(COLS[i]) });
      return { h, unit: cfg.unit === 'clips' ? 'clips' : 'cubes', units: cfg.units != null ? !!cfg.units : h, it, off: it.map((_, i) => cfg.aligned === false ? [0, 60, 25, 90][i] : 0), job: cfg.job, q: cfg.q };
    },
    // how many units each thing is: a "?" box by its name, on the picture; which is longer: the one reading
    read(ctx) {
      const s = ctx.s;
      return s.it.length > 1 ? [{ k: 'w', label: s.h ? 'Which is taller?' : 'Which is longer?', val: which(s) }] : [];
    },
    pickI(ctx) { const i = ctx.sel && (ctx.sel.it != null ? ctx.sel.it : ctx.sel.end); return i != null && ctx.s.it[i] ? i : null; },
    controls(ctx) {
      const s = ctx.s, i = this.pickI(ctx), lined = s.off.every(x => !x), o = i != null ? s.it[i] : null, keep = () => { ctx.sel = { it: i }; };
      return [
        o ? { t: 'step', k: 'len', label: o.name[0].toUpperCase() + o.name.slice(1), val: o.len, html: s.units && ctx.shown('u' + i) ? fmtL(o.len) : '?', min: 1, max: 15,
          inc: () => { keep(); o.len = Math.min(15, Math.floor(o.len) + 1); }, dec: () => { keep(); o.len = Math.max(1, Math.ceil(o.len) - 1); } } : null,
        { t: 'btn', k: 'units', label: s.units ? (s.unit === 'clips' ? 'Hide the paperclips' : 'Hide the cubes') : (s.unit === 'clips' ? 'Measure with paperclips' : 'Measure with cubes'),
          html: s.units ? 'Hide units' : 'Measure', ic: s.units ? 'eyeoff' : 'plus', pri: !s.units, on: s.units, run: () => { if (i != null) keep(); s.units = !s.units; } },
        { t: 'btn', k: 'line', label: 'Line up the ends', html: 'Line up', ic: 'tap', pri: !lined, opt: lined, dis: lined, why: 'The ends are lined up', run: () => { s.off = s.off.map(() => 0); } },
        { t: 'seg', k: 'mode', label: 'Length or height', val: s.h ? 'h' : 'l', opt: true, opts: [['l', 'Length'], ['h', 'Height']],
          pick: v => { s.h = v === 'h'; s.off = s.it.map(() => 0); s.it.forEach(x => { x.len = Math.max(1, Math.round(x.len)); }); } },
        { t: 'seg', k: 'unit', label: 'Unit', val: s.unit, opt: true, opts: [['cubes', 'Cubes'], ['clips', 'Paperclips']], pick: v => { s.unit = v; s.units = true; } },
      ];
    },
    // what the model shows (tools_touch_test): each count on show, which is longer when shown
    shows(ctx) {
      const s = ctx.s, out = s.it.map(o => o.name);
      if (s.units) s.it.forEach((o, i) => { if (ctx.shown('u' + i)) out.push(uw(s, fmtL(o.len))); });
      if (s.it.length > 1 && ctx.shown('w')) out.push(which(s));
      return out;
    },
    // Show steps: line up the ends, then each thing lit with its count of units, then which is longer (and by how much)
    steps(ctx) {
      const s = ctx.s, out = [], name = o => o.name[0].toUpperCase() + o.name.slice(1);
      if (s.off.some(x => x)) out.push({ say: 'Line up the ends first', hi: '[data-it]', run: S => { S.off = S.off.map(() => 0); } });
      s.it.slice(0, 4).forEach((o, i) => out.push({ say: `${name(o)}: ${uw(s, fmtL(o.len))}${s.h ? ' tall' : ' long'}`, hi: [`[data-it="${i}"]`, `[data-q="u${i}"]`],
        run: S => { S.units = true; S.off = S.off.map(() => 0); S.rev['u' + i] = true; } }));
      if (s.it.length > 1) {
        const S2 = Object.assign({}, s, { units: true }), L = s.it.map(o => o.len), mx = Math.max(...L), mn = Math.min(...L), big = L.indexOf(mx);
        const diff = s.it.length === 2 && mx !== mn ? `. ${fmtL(mx)} − ${fmtL(mn)} = ${fmtL(mx - mn)}` : '';
        out.push({ say: which(S2) + diff, hi: mx === mn ? '[data-it]' : `[data-it="${big}"]`, run: S => { S.units = true; S.rev.w = true; } });
      }
      return out;
    },
    summary: ctx => { const s = ctx.s; return { mode: s.h ? 'height' : 'length', unit: s.unit, units: s.units, lens: s.it.map(o => o.len), names: s.it.map(o => o.name), off: s.off.slice(), which: which(s), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    unitSVG(s, x, y, u, k) {
      if (s.unit === 'clips') return `<rect class="um-clip" x="${x + 2}" y="${y + u * 0.3}" width="${u - 4}" height="${u * 0.4}" rx="${u * 0.2}"/><rect class="um-clip" x="${x + 8}" y="${y + u * 0.38}" width="${u - 20}" height="${u * 0.24}" rx="${u * 0.12}"/>`;
      return `<rect class="um-cube${k % 2 ? ' b' : ''}" x="${x}" y="${y}" width="${u}" height="${u}"/>`;
    },
    rowY: (s, i) => lay(s).ty + i * RH(s),
    draw(ctx) {
      if (window.AwsajTry && window.AwsajTry.draw(ctx, drawDm)) return;      // Try it: the student's turn
      if (ctx.s.dm && ctx.mode === 'show') return drawDm(ctx, ctx.s.dm);
      const rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
      Object.defineProperty(ctx.s, '_ra', { value: rm.w > 40 && rm.h > 40 ? rm.w / rm.h : 0, writable: true, configurable: true, enumerable: false });
      const { s, v } = ctx, L = lay(s), u = L.u, B = L.B, BASE = L.base, sel = ctx.sel || {}, tz = ctx.z || 1, pi = this.pickI(ctx), MN = mine(ctx);
      let g = '', H;
      // the count by each name: "8 cubes" or a "?" (tap to show), only while the units are out
      const cnt = (x, y, w, i, o) => s.units ? W3.qbox(x, y, w, 52, 'u' + i, ctx.shown('u' + i), uw(s, fmtL(o.len)), Math.min(30 * Math.min(tz, 1.2), w / 6.5 * 1.7)) : '';
      if (!s.h) {
        H = L.H;
        g += `<line class="um-start" x1="${X0}" y1="4" x2="${X0}" y2="${H - 4}"/>`;
        s.it.forEach((o, i) => {
          const y = this.rowY(s, i), x = X0 + s.off[i], w = o.len * u, c = s.col['i' + i] || (MN[i] && MN[i].n ? MN[i].c : o.c);
          g += `<text class="w3-ink" x="${X0 - 12}" y="${y + B / 2}" font-size="${Math.min(34 * Math.min(tz, 1.3), (X0 - 18) / Math.max(4, o.name.length) * 1.8)}" text-anchor="end" dominant-baseline="middle" font-weight="700">${esc(o.name)}</text>`;
          g += cnt(X0 / 2 - 2, y + B + 6 + u / 2, X0 - 16, i, o);
          g += `<g data-it="${i}"><rect class="w3-hit${pi === i ? ' sel' : ''}" x="${x - 6}" y="${y}" width="${w + 12}" height="${B}" rx="10"/><rect class="um-bar" x="${x}" y="${y + 8}" width="${w}" height="${B - 16}" rx="10" style="fill:${c}"/></g>`;
          g += `<g data-end="${i}"><circle class="w3-hit" cx="${x + w}" cy="${y + B / 2}" r="32"/><circle class="w3-grip${sel.end === i ? ' hi' : ''}" cx="${x + w}" cy="${y + B / 2}" r="18"/></g>`;
          if (s.units) for (let k = 0; k < Math.ceil(o.len - 1e-9); k++) g += this.unitSVG(s, x + k * u, y + B + 6, u, k);
        });
      } else {
        H = L.H; const gap = 840 / s.it.length;
        g += `<line class="um-floor" x1="30" y1="${BASE}" x2="870" y2="${BASE}"/>`;
        s.it.forEach((o, i) => {
          const cx = 30 + gap * (i + 0.5), yb = BASE - s.off[i], n = Math.round(o.len), c = s.col['i' + i] || (MN[i] && MN[i].n ? MN[i].c : o.c), top = yb - n * u;
          if (s.off[i]) g += `<rect class="um-box" x="${cx - u}" y="${yb}" width="${2 * u}" height="${s.off[i]}"/>`;
          g += `<g data-it="${i}"><rect class="w3-hit${pi === i ? ' sel' : ''}" x="${cx - u / 2 - 8}" y="${top - 4}" width="${u + 16}" height="${n * u + 8}" rx="8"/>`;
          for (let k = 0; k < n; k++) g += `<rect class="um-tw" x="${cx - u / 2}" y="${yb - (k + 1) * u}" width="${u}" height="${u}" style="fill:${c}"/>`;
          g += `</g><g data-end="${i}"><circle class="w3-hit" cx="${cx}" cy="${top - 22}" r="28"/><circle class="w3-grip${sel.end === i ? ' hi' : ''}" cx="${cx}" cy="${top - 22}" r="15"/></g>`;
          if (s.units) for (let k = 0; k < n; k++) g += `<text class="w3-mut" x="${cx + u / 2 + 14}" y="${yb - (k + 0.5) * u}" font-size="${Math.min(22, u * 0.6)}" dominant-baseline="middle">${k + 1}</text>`;
          g += `<text class="w3-ink" x="${cx}" y="${BASE + 30}" font-size="${Math.min(30 * Math.min(tz, 1.3), (gap - 10) / Math.max(4, o.name.length) * 1.7)}" text-anchor="middle" dominant-baseline="middle" font-weight="700">${esc(o.name)}</text>`;
          g += cnt(cx, BASE + 88, Math.min(gap - 16, 220), i, o);
        });
      }
      if (s.it.some((_, i) => s.off[i])) g += `<text class="um-warn" x="${W - 12}" y="${H - 10}" font-size="24" text-anchor="end">The ends are not lined up!</text>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Measure with units">${g}</svg>`;
      size(ctx, W, H);
    },
    parts: '[data-it], [data-end], [data-q]',
    partLabel: (ctx, el) => { if (el.dataset.q) return 'How many units: tap to show'; const i = +(el.dataset.it || el.dataset.end); return (el.dataset.end ? 'The end of the ' : 'The ') + ctx.s.it[i].name; },
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-it]'); return g ? 'i' + g.dataset.it : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^i\d$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a "?" shows (again: hides); a thing is picked (its − / + under the picture)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const q = el.closest && el.closest('[data-q]');
      if (q) { const k = q.dataset.q, on = ctx.shown(k); return ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; }); }
      const g = el.closest && el.closest('[data-it], [data-end]'); if (!g) return;
      const i = +(g.dataset.it != null ? g.dataset.it : g.dataset.end); ctx.sel = this.pickI(ctx) === i ? null : { it: i }; ctx.draw();
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: (el, p) => { const e = el.closest && el.closest('[data-end]'); if (e) return { e: +e.dataset.end }; const g = el.closest && el.closest('[data-it]'); return g ? { i: +g.dataset.it, p, o: ctx.s.off[+g.dataset.it] } : null; },
        move: (ref, p) => {
          const s = ctx.s, u = U(s), BASE = lay(s).base;
          if (ref.e != null) { const o = s.it[ref.e]; o.len = s.h ? clamp(Math.round((BASE - s.off[ref.e] - p[1]) / u), 1, 15) : clamp(Math.round((p[0] - X0 - s.off[ref.e]) / u * 2) / 2, 1, 15); ctx.sel = { end: ref.e }; }
          else s.off[ref.i] = s.h ? clamp(Math.round(ref.o - (p[1] - ref.p[1])), 0, 120) : clamp(Math.round(ref.o + p[0] - ref.p[0]), -100, 300);
        },
        end: ref => { const s = ctx.s; if (ref.i != null && Math.abs(s.off[ref.i]) < 14) s.off[ref.i] = 0; ctx.sel = ref.e != null ? { it: ref.e } : null; },
      });
    },
    itC(ctx, i) { const s = ctx.s, u = U(s), o = s.it[i], BASE = lay(s).base; if (!s.h) return P2S(ctx, X0 + s.off[i] + o.len * u / 2, this.rowY(s, i) + lay(s).B / 2); const gap = 840 / s.it.length; return P2S(ctx, 30 + gap * (i + 0.5), BASE - s.off[i] - o.len * u / 2); },
    endC(ctx, i) { const s = ctx.s, u = U(s), o = s.it[i], BASE = lay(s).base; if (!s.h) return P2S(ctx, X0 + s.off[i] + o.len * u, this.rowY(s, i) + lay(s).B / 2); const gap = 840 / s.it.length; return P2S(ctx, 30 + gap * (i + 0.5), BASE - s.off[i] - Math.round(o.len) * u - 22); },
    help: [
      { demo: 'drag', say: 'Drag the white circle to make it longer or shorter.', show: ctx => { const a = def.endC(ctx, 0); return { pts: [a, ctx.s.h ? [a[0], a[1] - 50] : [a[0] + 60, a[1]]] }; } },
      { demo: 'drag', say: 'Drag a thing to move it. Line up the ends to compare.', show: ctx => { const a = def.itC(ctx, 0); return { pts: [a, ctx.s.h ? [a[0], a[1] - 40] : [a[0] + 70, a[1]], a] }; } },
      { demo: 'tap', say: 'Tap a thing, then use − and + under the picture.', show: ctx => ({ tap: true, pts: [def.itC(ctx, ctx.s.it.length - 1)] }) },
      { demo: 'tap', say: 'Measure puts cubes under each thing. Tap a ? to see how many.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="units"]')] }) },
      { demo: 'field', say: 'Tap the ? under the picture to see which is longer.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Start with the ends apart: "Can we tell which is longer?" Then line up the ends.',
      'Measure with cubes, then with paperclips (in the gear): why are the numbers different?',
      'Height (in the gear): towers stand on the floor; drag one up onto a box to show why the bottoms must line up.'],
    coach: [{ at: ctx => { const p = def.endC(ctx, 0); return p && { left: p[0] - 28, top: p[1] - 28, right: p[0] + 28, bottom: p[1] + 28, width: 56, height: 56 }; }, say: 'Drag the white circle to change the length.', side: 'right' }, HELPBTN],
    which,
  };
  TK.define(def);
})();
