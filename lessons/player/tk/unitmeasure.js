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
    const water = /water|full|empty/.test(Q) && !/fill the|how many|cups/.test(Q); if (/heav|light|mass|weigh|\bkg\b/.test(Q)) return null; if (!water && /holds|container|capacity|\bcups?\b|dates|marbles fit|\bfill\b|jug/.test(Q)) return null;
    const TF = /true or false|true ?false|yes ?no|\bright\?|correct\?/.test(Q), verdict = ok => /yes ?no|right\?|correct\?/.test(Q) ? (ok ? 'Yes' : 'No') : ok ? 'True' : 'False', okA = ok => { const m = /\b(true|false|yes|no)\b/.exec(all); return !!m && /true|yes/.test(m[1]) === ok; };
    if (water) return wat(); if (it.some(x => /mug|bucket|bowl|jug|tub|glass$/.test(x.n)) && /most|least/.test(Q)) return null; if (/line plot|clock|\bhand\b|\d+ m\b|which word(?! is for height)|all the words|nearest|between|could be|circle saad|equal parts|why are/.test(Q)) return null;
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
      const things = /jug [ab]/.test(Q) ? 'jug' : /bottle [ab]/.test(Q) ? 'bottle' : 'glass'; if (it.some(x => !/^[A-D]$/.test(x.n)) || TF || /draw/.test(Q) || /bigger/.test(Q)) return null; it.forEach(x => { x.c = '#8ec9f5'; }); const V = it.map(x => x.v), Mx = Math.max(...V), Mn = Math.min(...V), DD = x => Object.assign({ h: 1, wt: 1, it, un, twr: 0 }, x), G = x => `${things} ${x.n}`, lk = { say: `Look at the ${y('water')} in each ${things}.`, D: DD({ ga: 1 }) };
      const fin = (w, xs, say, why, echo, r) => ({ kind: 'water', eq: d => `${EQW(w)}${TK.EQ.op(':')}${TK.EQ.a(r, d)}`, steps: [lk, { say: `Look at the ${o('top')} of the water.`, D: DD({ tops: 1 }) }, { say: say + SM.end(why, echo), D: DD({ tops: 1, win: xs.map(x => it.indexOf(x)) }) }] }), okL = xs => { const E = it.filter(x => new RegExp(`(^|[^A-Za-z])${x.n}(?![a-zA-Z'])`).test(I.exact ? I.answer.split('.')[0] : src.replace(/\bA (?=[a-z])/g, ''))); return xs.every(x => E.includes(x)); };
      let m = /([ab]) has water than (?:\w+ )?([ab])/.exec(Q); if (m && it.length === 2) { const p = it.find(x => x.n.toLowerCase() === m[1]), q = it.find(x => x !== p), w = p.v > q.v ? 'more' : 'less'; if (!new RegExp(`\\b${w}\\b`).test(A)) return null; return fin(`${p.n} has`, [p], `The water in ${p.n} is ${w === 'more' ? 'higher' : 'lower'}. ${cap(G(p))} has ${a(w)} water than ${G(q)}.`, 'The glasses are the same size, so higher water is more.'.replace('glasses', things === 'glass' ? 'glasses' : things + 's'), `${cap(G(p))} has <b>${w}</b> water.`, w); }
      if (/least to most|most to least/.test(Q)) { const dn = /most to least/.test(Q), X = it.slice().sort((p, q) => dn ? q.v - p.v : p.v - q.v), r = X.map(x => x.n).join(', '); if (!src.includes(r)) return null; const F = fin('In order', [], `The lowest water comes first: ${a(r)}.`.replace('lowest', dn ? 'highest' : 'lowest'), 'Lower water is less water.', `<b>${X[0].n}</b> has the ${dn ? 'most' : 'least'}.`, r); F.steps[2].D = DD({ it: X, tops: 1, num: 1, from: X.map(x => it.indexOf(x)) }); return F; }
      const T = /most water/.test(Q) ? ['Most', x => x.v === Mx, 'the most water', 'Its water is the highest.'] : /least water/.test(Q) ? ['Least', x => x.v === Mn, 'the least water', 'Its water is the lowest.'] : /nearly full/.test(Q) && it.length > 2 ? ['Nearly full', x => x.v >= 7 && x.v < 10, 'nearly full', 'The water is close to the top.'] : /nearly empty/.test(Q) && it.length > 2 ? ['Nearly empty', x => x.v > 0 && x.v <= 3, 'nearly empty', 'There is only a little water.'] : /\bnearly\b/.test(Q) ? null : /\bempty\b/.test(Q) ? ['Empty', x => x.v === 0, 'empty', 'There is no water in it.'] : /\bfull\b/.test(Q) ? ['Full', x => x.v === 10, 'full', 'The water is at the top.'] : null; if (!T) return null;
      const X = it.filter(T[1]); if (!X.length || /most|least/.test(T[2]) && X.length > 1 || !okL(X)) return null; const r = X.map(x => x.n).join(' and '); return fin(T[0], X, `${T[3]} ${cap(things)}${X.length > 1 ? (things === 'glass' ? 'es' : 's') : ''} ${a(r)} ${/water/.test(T[2]) ? 'has' : X.length > 1 ? 'are' : 'is'} ${a(T[2])}.`, 'We look at the water, not at the glass.', `<b>${r}</b> ${/water/.test(T[2]) ? 'has' : X.length > 1 ? 'are' : 'is'} ${T[2]}.`, r);
    }
  }
  const tx = (t, x, yy, fs, c, an, dt) => `<text x="${x.toFixed(1)}" y="${(yy + 1).toFixed(1)}" font-size="${fs.toFixed(1)}" font-weight="800" fill="${c || INK}" text-anchor="${an || 'middle'}" dominant-baseline="middle"${dt || ''}>${esc(t)}</text>`, fit = (t, w, m) => Math.max(15, Math.min(m, w / (String(t).length * 0.56 + 0.3)));
  const uTxt = (Z, v) => Z.un === 'cm' ? `${v} cm` : Z.un === 'inch' ? `${v} in` : String(v);
  const cube = (Z, x, y, w, hh, t, i, k, gr) => `<g data-cu="${i}"${k != null ? ` data-k="${k}"` : ''}>${Z.un === 'clip' ? `<rect x="${x + 4}" y="${y + hh * 0.2}" width="${w - 8}" height="${hh * 0.6}" rx="${hh * 0.3}" fill="#fff" stroke="#5f6f80" stroke-width="5"/>` : `<rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${hh.toFixed(1)}" rx="3" fill="${gr ? '#cdeedb' : k % 2 ? '#ffe9d3' : '#ffd8b5'}" stroke="${gr ? '#1e8a4c' : '#e07a1f'}" stroke-width="3"/>`}${t != null ? tx(t, x + w / 2, y + hh / 2, fit(t, w - 4, Math.min(30, hh * 0.7))) : ''}</g>`;
  function drawDm(ctx, Z) {
    const T = Z.it, n = T.length, mx = Math.max(...T.map(x => x.v), 1); let g = '', HH;
    if (!Z.h) {
      const X0 = 24, off = Z.off || [], xo = Math.max(0, ...off.map(v => v / 40)), u = Math.min(72, 552 / Math.max(mx + xo, 4), Z.num ? 505 / mx : 99), nmH = T.some(x => x.n.length > 1) ? 34 : 4, bh = n > 2 ? 44 : 60, ch = Z.cu ? Math.max(38, Math.min(u, 54)) : 0, row = nmH + bh + (Z.cu ? ch + 4 : 0) + (n > 2 ? 8 : 16), y0 = 6; HH = y0 + n * row + (Z.big ? Math.min(2 * u, 70) + 6 : 0) + (Z.dot && !Z.cu ? 20 : 0);
      if (Z.ga) g += `<line data-ga="1" x1="${X0}" y1="2" x2="${X0}" y2="${Math.max(HH, 150)}" stroke="#d4a514" stroke-width="6"/>`;
      T.forEach((q, i) => {
        const x = X0 + (off[i] || 0) / 40 * u, w = q.v * u, y = y0 + i * row, by = y + nmH, win = Z.win && Z.win.includes(i), pt = /pencil|crayon|marker|\bpen\b/.test(q.n) ? Math.min(26, w * 0.2) : 0; g += `<g data-dmi="${i}">`;
        if (Z.ghost) { /* the thing to draw is not there yet */ } else if (q.pcs) { const pw = w / q.pcs; for (let k = 0; k < q.pcs; k++) g += cube(Z, x + k * pw, by, pw, bh, k + 1, i, k); }
        else g += `<g data-bar="${i}">${pt ? `<path d="M${x} ${by}H${x + w - pt}L${x + w} ${by + bh / 2}L${x + w - pt} ${by + bh}H${x}Z" fill="${q.c}" stroke="${win ? BL : INK}" stroke-width="${win ? 7 : 3}" stroke-linejoin="round"/>` : `<rect x="${x}" y="${/^line$|line/.test(q.n) ? by + bh / 2 - 9 : by}" width="${w}" height="${/^line$|line/.test(q.n) ? 18 : bh}" rx="${/ribbon|bar|rod|^.$/.test(q.n) ? 4 : 12}" fill="${q.c}" stroke="${win ? BL : INK}" stroke-width="${win ? 7 : 3}"/>`}</g>`;
        if (q.n.length > 1) g += tx(cap(q.n), x + 6, y + 17, 26, win ? BL : INK, 'start'); else g += `<circle cx="${x + 26}" cy="${by + bh / 2}" r="18" fill="#fff" stroke="${win ? BL : INK}" stroke-width="3"/>${tx(q.n, x + 26, by + bh / 2, 25)}`;
        if (Z.cu && Z.cu[i]) { for (let k = 0; k < q.v; k++) g += cube(Z, x + k * u, by + bh + 4, u, ch, k + 1, i, k); if ((n > 1 || Z.ans) && !q.self) { const t = uTxt(Z, q.v) + (Z.ans && Z.un === 'cube' && !Z.big ? (q.v === 1 ? ' cube' : ' cubes') : Z.ans && Z.un === 'clip' ? ' clips' : ''), hi = Z.ans || Z.at === i || win; if (!Z.big) { const fs = 28, tw = t.length * 17 + 22, cx = q.n.length > 1 ? Math.max(Math.min(x + w - tw / 2, 590 - tw / 2), x + q.n.length * 16 + 26 + tw / 2) : x + w - tw / 2 - 8 > x + 46 + tw / 2 ? x + w - tw / 2 - 8 : x + w + tw / 2 + 8, cy = q.n.length > 1 ? y + 16 : by + bh / 2; g += `<g data-ct="${i}"><rect x="${cx - tw / 2}" y="${cy - 17}" width="${tw}" height="34" rx="8" fill="#fff" stroke="${hi ? BL : INK}" stroke-width="3"/>${tx(t, cx, cy, fs, hi ? BL : INK)}</g>`; } } }
        if (Z.big) { const by2 = by + bh + ch + 10; for (let k = 0; k < q.v / 2; k++) g += cube(Z, x + k * 2 * u, by2, 2 * u, Math.min(2 * u, 70), k + 1, 'b', k, 1); }
        g += '</g>';
        if (Z.dot) Z.dot.forEach((v, k) => { g += `<circle data-dot="${k}" cx="${X0 + v * u}" cy="${by + bh / 2}" r="10" fill="${BL}"/>`; });
      });
      if (Z.dash != null) g += `<line data-dash="1" x1="${X0 + Z.dash * u}" y1="0" x2="${X0 + Z.dash * u}" y2="${HH}" stroke="${BL}" stroke-width="5" stroke-dasharray="11 7"/>`;
      if (Z.num) T.forEach((q, i) => { const cx = Math.min(576, X0 + q.v * u + 26), cy = y0 + i * row + nmH + bh / 2; g += `<g data-num="1"><circle cx="${cx}" cy="${cy}" r="19" fill="#dbe8fb" stroke="${BL}" stroke-width="4"/>${tx(String(i + 1), cx, cy, 26, BL)}</g>`; });
      HH = Math.max(HH, 170);
    } else {
      const TH = Z.wt ? 190 : 214, top = Z.num || Z.cu || Z.ans ? 40 : 14, u = Math.min(Z.wt ? 19 : 52, TH / (Z.wt ? 10 : mx)), gap = 580 / n, w = Z.wt ? Math.min(110, gap * 0.62) : Math.min(110, gap * 0.5, Math.max(48, u * 1.5)), th = Z.wt ? TH : mx * u, B = top + th; HH = B + 46;
      g += `<line${Z.ga ? ' data-ga="1"' : ''} x1="10" y1="${B + 3}" x2="590" y2="${B + 3}" stroke="${Z.ga && !Z.wt ? '#d4a514' : INK}" stroke-width="6"/>`;
      T.forEach((q, i) => {
        const cx = 10 + gap * (i + 0.5), x = cx - w / 2, hh = q.v * u, win = Z.win && Z.win.includes(i), up = Z.off && Z.off[i] ? Z.off[i] / 40 * u : 0; g += `<g data-dmi="${i}">`;
        if (Z.wt) { const iw = w - 12; g += hh ? `<rect data-wa="${i}" x="${x + 6}" y="${B - hh}" width="${iw}" height="${hh}" fill="${q.c}"/>` : ''; if (Z.tops) g += `<line data-top="${i}" x1="${x - 14}" y1="${B - hh - 1}" x2="${x + w + 14}" y2="${B - hh - 1}" stroke="#e07a1f" stroke-width="6"/>`; g += `<path d="M${x} ${B - TH - 8}V${B}H${x + w}V${B - TH - 8}" fill="none" stroke="${win ? BL : INK}" stroke-width="${win ? 9 : 5}"/>`; }
        else { const seg = Z.twr; g += `<g data-bar="${i}">`; const ball = /ball|apple/.test(q.n); if (ball) g += `<circle cx="${cx}" cy="${B - hh / 2 - up}" r="${hh / 2}" fill="${q.c}" stroke="${win ? BL : INK}" stroke-width="${win ? 8 : 4}"/>`; else if (seg) for (let k = 0; k < q.v; k++) g += `<g${Z.cu && Z.cu[i] ? ` data-cu="${i}"` : ''}><rect x="${x}" y="${B - (k + 1) * u - up}" width="${w}" height="${u}" rx="3" fill="${q.c}" stroke="${INK}" stroke-width="3"/>${Z.cu && Z.cu[i] ? `<circle cx="${cx}" cy="${B - (k + 0.5) * u - up}" r="${Math.min(17, u * 0.46)}" fill="#fff"/>${tx(String(k + 1), cx, B - (k + 0.5) * u - up, Math.min(26, u * 0.72))}` : ''}</g>`; else g += `<rect x="${x}" y="${B - hh - up}" width="${w}" height="${hh}" rx="8" fill="${q.c}" stroke="${INK}" stroke-width="3"/>`; if (win && !ball) g += `<rect x="${x - 4}" y="${B - hh - 4}" width="${w + 8}" height="${hh + 5}" rx="6" fill="none" stroke="${BL}" stroke-width="7"/>`; g += '</g>'; }
        g += tx(cap(q.n), cx, B + 26, fit(q.n, gap - 6, 28), win ? BL : INK);
        if (Z.num) g += `<g data-num="1"><circle cx="${cx}" cy="${B - (Z.wt ? TH + 16 : hh + 22)}" r="17" fill="#dbe8fb" stroke="${BL}" stroke-width="4"/>${tx(String(i + 1), cx, B - (Z.wt ? TH + 16 : hh + 22), 24, BL)}</g>`;
        else if (Z.cu && Z.cu[i] && (n > 1 || Z.ans)) g += `<g data-ct="${i}">${tx(uTxt(Z, q.v) + (Z.ans && Z.un === 'cube' ? ' cubes' : ''), cx, B - hh - 20, 30, Z.ans || Z.at === i || win ? BL : INK)}</g>`;
        g += '</g>';
      });
      if (Z.up) { const x = 10 + gap / 2 - w / 2 - 46, y2 = B - T[0].v * u; g += `<g data-up="1"><line x1="${x}" y1="${B - 4}" x2="${x}" y2="${y2 + 16}" stroke="#e07a1f" stroke-width="9"/><path d="M${x - 17} ${y2 + 24}L${x} ${y2 + 2}L${x + 17} ${y2 + 24}Z" fill="#e07a1f"/></g>`; }
      if (Z.dash != null) g += `<line data-dash="1" x1="10" y1="${B - Z.dash * u}" x2="590" y2="${B - Z.dash * u}" stroke="${BL}" stroke-width="5" stroke-dasharray="11 7"/>`;
    }
    // the kit draws again when the room changes size: the same picture stays, so its motion is not cut off
    const svg = `<svg viewBox="0 0 600 ${HH}" xmlns="${NS}" role="img" aria-label="Measure">${g}</svg>`; if (ctx._anim || ctx._dmp !== svg || !ctx.svg || !ctx.svg() || !ctx.svg().hasAttribute('data-dmp')) { ctx.v.box.innerHTML = svg.replace('<svg ', '<svg data-dmp="1" '); ctx._dmp = svg; } size(ctx, 600, HH);
  }
  // things slide to the start line, cubes drop in one by one, the end line is drawn, an order moves each thing to its place
  function moveDm(Z) {
    return (q, svg) => {
      const A = t => [...svg.querySelectorAll(t)], one = t => svg.querySelector(t), n = Z.it.length;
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
  function demo(ctx, Pb) {
    if (!ctx.start || !SM) return null; const s = JSON.parse(ctx.start); let p = null; try { p = planOf(s, SM.info(Pb)); } catch (e) { p = null; }
    return p && SM.demo(ctx, { kind: p.kind, eq: p.eq, steps: p.steps.map(x => ({ say: x.say, run: S => { S.dm = x.D; }, mo: moveDm(x.D) })) });
  }
  const def = {
    demo,
    key: 'unitmeasure', title: 'Measure with units', icon: '📐', place: 'band', kit: 'Line', ctrlAt: ctx => (ctx.s && ctx.s.h ? 'side' : 'under'), headH: 0, winId: 'p-unitmeasure', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.6, 860),
    init(cfg) {
      const h = cfg.mode === 'height' || /tall|height|tower/i.test(cfg.label || '');
      let items = Array.isArray(cfg.items) ? cfg.items : h ? [{ name: 'red tower', len: 7, color: 'red' }, { name: 'blue tower', len: 4, color: 'blue' }] : [{ name: 'red ribbon', len: 8, color: 'red' }, { name: 'blue ribbon', len: 5, color: 'blue' }];
      const it = items.slice(0, 4).map((x, i) => typeof x === 'object' && x ? { name: String(x.name || 'item ' + (i + 1)), len: (+x.len === 0 && x.len !== "" && x.len != null ? 0 : clamp(num(x.len != null ? x.len : x.value) || 4, 1, 15)), c: W3.colHex(x.color || COLS[i]) || W3.colHex(COLS[i]) } : { name: 'item ' + (i + 1), len: clamp(num(x) || 4, 1, 15), c: W3.colHex(COLS[i]) });
      return { h, unit: cfg.unit === 'clips' ? 'clips' : 'cubes', units: cfg.units != null ? !!cfg.units : h, it, off: it.map((_, i) => cfg.aligned === false ? [0, 60, 25, 90][i] : 0) };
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
      if (ctx.s.dm && ctx.mode === 'show') return drawDm(ctx, ctx.s.dm);
      const rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
      Object.defineProperty(ctx.s, '_ra', { value: rm.w > 40 && rm.h > 40 ? rm.w / rm.h : 0, writable: true, configurable: true, enumerable: false });
      const { s, v } = ctx, L = lay(s), u = L.u, B = L.B, BASE = L.base, sel = ctx.sel || {}, tz = ctx.z || 1, pi = this.pickI(ctx);
      let g = '', H;
      // the count by each name: "8 cubes" or a "?" (tap to show), only while the units are out
      const cnt = (x, y, w, i, o) => s.units ? W3.qbox(x, y, w, 52, 'u' + i, ctx.shown('u' + i), uw(s, fmtL(o.len)), Math.min(30 * Math.min(tz, 1.2), w / 6.5 * 1.7)) : '';
      if (!s.h) {
        H = L.H;
        g += `<line class="um-start" x1="${X0}" y1="4" x2="${X0}" y2="${H - 4}"/>`;
        s.it.forEach((o, i) => {
          const y = this.rowY(s, i), x = X0 + s.off[i], w = o.len * u, c = s.col['i' + i] || o.c;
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
          const cx = 30 + gap * (i + 0.5), yb = BASE - s.off[i], n = Math.round(o.len), c = s.col['i' + i] || o.c, top = yb - n * u;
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
