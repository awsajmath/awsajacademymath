/* Kit tool: jug (Measuring jug). Key and set-up keys as before: { k: 'jug', value (or "?" with answer), max, step, minor
   (marks between numbers), unit, hide (the amount is a "?" until shown unless hide: false) } (a jug with a scale), or { k: 'jug', scale: false, jugs: [0.9, 0.2] } (2 or 3
   containers to compare, how full each is), label. PK-K with no set-up: 2 containers; a lesson about cups: a cups jug.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Drag the water up or down (it snaps to the marks); tap a
   numbered mark = fill to it; Compare: tap a container to pick it. Beside the picture (a tall model, layout 'side'):
   Water − / + (one small mark; a "?" when the amount is the problem's answer or hidden), or for Compare: Fill, Half,
   Empty for the picked container. Behind the gear: Measure | Compare, Up to − / +, A number every − / +, Marks between
   − / +, the unit, Hide / Show the amount, Fill, Empty; Compare: 2 | 3 containers. The numbers sit outside the jug so
   the water never covers them. Show steps: one mark lit a step, counting up to the water, then the amount. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { esc, clamp, num, int, NS, P2S, HELPBTN, elC, size } = TK.util;
  const MW = 440, H = 552;                               // the measuring jug's picture
  const mL = u => /^ml$/i.test(u) ? 'mL' : u;          // always written "mL" (not "ml")
  // the numbers the problem gives: its words, and its data's gives (LESSON.best)
  const gives = () => { const P = window.AwsajPlayer, L = window.LESSON || {}, q = P && P.currentProblem && P.currentProblem(), r = L.best && L.best[q ? (q.key || q.label || 'slide') : 'none'];
    return TK.numsIn(TK.textOf(TK.probEl())).concat(r && Array.isArray(r.gives) ? TK.numsIn(r.gives.join(' ')) : []); };
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  const PSZ = [[200, 450], [140, 300], [104, 200]], PG = 44, PX = 24;
  const plainW = s => PX * 2 + s.lv.reduce((t, _, i) => t + SZ(s, i)[0], 0) + PG * (s.lv.length - 1);
  const geo = (s, i) => {
    if (!s.plain) return { x: 118, y: 26, w: 260, h: 468 };
    let x = PX; for (let j = 0; j < i; j++) x += SZ(s, j)[0] + PG;
    const sz = SZ(s, i);
    return { x, y: 494 - sz[1], w: sz[0], h: sz[1] };
  };
  const sub = s => s.step / s.minor;                    // the smallest mark
  const snapV = (s, v) => clamp(Math.round(v / sub(s)) * sub(s), 0, s.max);
  const fix3 = v => Math.round(v * 1000) / 1000;
  const word = v => v >= 0.97 ? 'full' : v <= 0.03 ? 'empty' : Math.abs(v - 0.5) < 0.08 ? 'half full' : v > 0.75 ? 'nearly full' : v < 0.25 ? 'nearly empty' : v > 0.5 ? 'more than half full' : 'less than half full';
  const NAMES = n => n === 2 ? ['big', 'small'] : ['big', 'middle', 'small'];
  const ONE = (s, i) => s.ab ? `Glass ${'ABC'[i]}` : `The ${NAMES(s.lv.length)[i]} one`, NM = s => s.ab ? ['A', 'B', 'C'] : NAMES(s.lv.length), SZ = (s, i) => s.ab ? [140, 420] : PSZ[i] || PSZ[2];
  const amt = s => W3.nice(fix3(s.lv[0])) + (s.unit ? ' ' + mL(s.unit) : '');
  // the scale's choices (gear): Up to, A number every (1 to 20 numbers on the jug)
  const MAXES = [1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 16, 20, 25, 30, 40, 50, 60, 80, 100, 200, 250, 300, 400, 500, 600, 800, 1000, 1500, 2000, 2500, 3000, 4000, 5000, 10000];
  const STEPS = [0.1, 0.2, 0.25, 0.5, 1, 2, 2.5, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 2500, 5000];
  const okStep = (max, v) => { const n = max / v; return Math.abs(n - Math.round(n)) < 1e-6 && n >= 1 && n <= 20; };
  const bestStep = max => STEPS.filter(v => okStep(max, v)).find(v => max / v <= 10) || STEPS.filter(v => okStep(max, v)).pop() || max / 10;
  const UNITS = [['mL', 'mL'], ['L', 'L'], ['cups', 'cups'], ['fl oz', 'fl oz'], ['', 'none']];
  /* ---------------- Show me (Tim, 22 Dec: works through the problem's own numbers, step by step, animated)
     A jug with a scale: read (what 1 space is worth, then count up), shade to an amount, add, pour out, how many more
     to 1 L, compare 2 jugs, 1 L = 1,000 mL. A container: how full (word, most, least, order, <, >), half or a fourth
     full and what it holds, full cups that fill it, which holds more (pour one into the other). The jug keeps the
     numbers that the slide prints. No plan for the best unit or the best estimate. */
  const SM = window.AwsajSM, INK = '#1d2733', BL = '#1857b8', OR = '#e07a1f', GR = '#1e8a4c', WA = '#8ec9f5';
  const EQW = t => `<span class="eq-op">${esc(t)}</span>`, cap = t => t[0].toUpperCase() + t.slice(1), NN = v => W3.nice(fix3(v));
  function planOf(s, I) {
    if (s.v0 != null) s.lv = [s.v0];
    const { y, o, g, a } = SM, cm = t => t.replace(/\u00a0/g, ' ').replace(/(?<=\d),(?=\d{3})/g, ''), T0 = cm(I.text.replace(/([a-z])([A-Z])/g, (z, p, q) => p === 'm' && q === 'L' ? z : `${p} ${q}`)), Q = ` ${SM.lower(T0)} `.replace(/\s+/g, ' '), src = I.exact ? I.answer : I.how.join(' '), A = cm(SM.lower(src)), all = cm(SM.lower(I.answer + ' ' + I.how.join(' ')));
    const hasN = v => !I.exact && !/\d{2}/.test(all) || !I.exact && /count (in|on)|double/.test(all) || new RegExp(`(^|[^\\d.])${String(fix3(v)).replace('.', '\\.')}(?!\\d|\\.\\d)`).test(all), un = mL(s.unit === 'l' ? 'L' : s.unit || 'mL');
    const TF = /true or false|true ?false|yes ?no|\bright\?/.test(Q), verdict = ok => /yes ?no|right\?/.test(Q) ? (ok ? 'Yes' : 'No') : ok ? 'True' : 'False', okA = ok => { const m = /\b(true|false|yes|no)\b/.exec(all); return !!m && /true|yes/.test(m[1]) === ok; };
    if (/best estimate|better estimate|best unit|holds about 1 liter|about 5 ml|water inside now|cm³|marbles/.test(Q)) return null;
    return s.plain ? plain() : scale();

    function scale() {
      const J = x => Object.assign({ t: 'jug', js: [Object.assign({ max: s.max, step: s.step, lb: s.step, mi: 1, un }, x)] }), two = (p, q) => ({ t: 'jug', js: [p, q].filter(Boolean) }), HD = (w, r) => d => `${EQW(w)}${TK.EQ.op('=')}${TK.EQ.a(r, d)}`, U = (v, u) => `${NN(v)} ${u || un}`, v = s.lv[0];
      const M1 = x => J(Object.assign({ max: 1000, step: 100, lb: 100, mi: 1, un: 'mL' }, x)), fact = 'Remember: 1 L = 1,000 mL.';
      let m;
      if (un === 'cups') { if (s.max === 10 && !/\bab|how many|count|cups/.test(Q)) { s.lv = s.raw = [v === 8 ? 0.85 : v === 2 ? 0.15 : v / 10]; return plain(); } return cups(); }
      // half full, a fourth full: what does it hold?
      if ((m = /(half|quarter|fourth) full/.exec(Q)) && /capacity|estimate/.test(Q) && !/true/.test(Q)) { const n = m[1] === 'half' ? 2 : 4, k = +(/(\d+) (?:ml|l)\b/.exec(Q) || [])[1], u = new RegExp(`${k} l\\b`).test(Q) ? 'L' : 'mL', r = n * k; if (!k || !hasN(r)) return null; const th = (/\b(glass|jug|bottle|tank|bucket)\b/.exec(Q) || [0, 'jug'])[1], C = x => Object.assign({ t: 'parts', n, k: U(k, u) }, x), fw = n === 2 ? 'half' : '1 fourth';
        return { kind: 'capacity', eq: HD('Capacity', U(r, u)), steps: [{ say: `The ${th} is ${n === 2 ? 'half' : '1 fourth'} full. ${o(U(k, u))} is inside.`, D: C({ f: 1, lb: 1 }) }, { say: `A full ${th} has ${g(n)} equal parts. Each part is ${o(U(k, u))}.`, D: C({ f: 1, cut: 1, lb: 1 }) }, { say: `${n} × ${NN(k)} = ${a(NN(r))}. The ${th} holds ${a(U(r, u))}.${/wrong/.test(Q) ? ` ${U(k, u)} is only the water inside now.` : ''}${r === 1000 && /= l/.test(Q.replace(/\s+/g, ' ')) ? ` That is ${a('1 L')}.` : ''}` + SM.end('Capacity is how much it holds when it is full.', `${n} parts of <b>${NN(k)}</b> make <b>${NN(r)}</b>.`), D: C({ f: n, cut: 1, lb: n, tot: U(r, u) }) }] }; }
      // a part of 1 liter
      if ((m = /1 (half|fourth|quarter) of (?:a liter|1000)/.exec(Q))) { const n = m[1] === 'half' ? 2 : 4, r = 1000 / n, li = /liter/.test(Q), pt = m[1] === 'half' ? '1 half' : '1 fourth', C = x => Object.assign({ t: 'parts', n, tot: li ? '1,000 mL' : '1,000' }, x); if (!hasN(r)) return null; return { kind: 'part', eq: HD(`${pt} of ${li ? 'a liter' : '1,000'}`, li ? `${r} mL` : r), steps: [{ say: li ? `A full jug is ${y('1 L')}. 1 L = ${y('1,000 mL')}.` : `The full jug shows ${y('1,000')}.`, D: C({ f: n }) }, { say: `Cut it into ${o(n)} equal parts. Find ${o('1')} part.`, D: C({ f: n, cut: 1, hi: 1 }) }, { say: `1,000 ÷ ${n} = ${a(r)}. ${cap(pt)} is ${a(li ? `${r} mL` : r)}.` + SM.end(`${n} equal parts, so we divide by ${n}.`, `<b>1,000</b> divided by <b>${n}</b> is <b>${r}</b>.`), D: C({ f: n, cut: 1, hi: 1, k: li ? `${r} mL` : String(r), lb: n }) }] }; }
      // half a liter against an amount
      if ((m = /half a liter (?:or )?(\d+) ml/.exec(Q))) { const n = +m[1], w = 500 > n ? 0 : 1, wr = /write </.test(Q), r = w ? '<' : '>', B1 = x => Object.assign({ max: 1000, step: 100, lb: 200, mi: 1, un: 'mL' }, x), p = B1({ v: 500, nm: 'half a liter' }), q = B1({ v: n, nm: `${n} mL` }); if (wr && !all.includes(r) && !new RegExp(w ? 'less' : 'more').test(all) || !hasN(500)) return null;
        return { kind: 'compare', eq: d => wr ? `${TK.EQ.g('half a liter')}${TK.EQ.a(r, d)}${TK.EQ.g(`${n} mL`)}` : `${EQW('More')}${TK.EQ.op(':')}${TK.EQ.a(w ? `${n} mL` : 'half a liter', d)}`, steps: [{ say: `${fact} Half of 1,000 is ${o(500)}. Half a liter is ${o('500 mL')}.`, D: two(Object.assign({ was: 0 }, p)) }, { say: `The other amount is ${g(`${n} mL`)}.`, D: two(p, Object.assign({ was: 0 }, q)) }, { say: `500 is ${w ? 'less' : 'more'} than ${n}. So ${a(`half a liter ${r} ${n} mL`)}.` + SM.end('Use the same unit, then compare.', `<b>500 mL</b> is ${w ? 'less' : 'more'} than <b>${n} mL</b>.`), D: two(Object.assign({ win: !w }, p), Object.assign({ win: w }, q)) }] }; }
      // a claim about mL and L
      if ((m = /says: "?(\d+) ml (is more than|=) 1 l\b/.exec(Q.replace(/[“”]/g, '"')))) { const n = +m[1], eqq = m[2] === '=', ok = eqq ? n === 1000 : n > 1000; if (!okA(ok) || n > 1000) return null; const vd = verdict(ok), p = { max: 1000, step: 100, lb: 200, mi: 1, un: 'mL', v: n, nm: `${n} mL` }, q = { max: 1000, step: 100, lb: 200, mi: 1, un: 'mL', v: 1000, nm: '1 L' }; return { kind: 'claim', eq: d => `${EQW(`${n} mL ${eqq ? '=' : '>'} 1 L:`)}${TK.EQ.a(vd, d)}`, steps: [{ say: `Look at the units first. ${o('mL')} and ${g('L')} are not the same.`, D: two(Object.assign({ was: 0 }, p)) }, { say: `1 L = ${g('1,000 mL')}. This jug is full.`, D: two(p, Object.assign({ was: 0 }, q)) }, { say: `${n} is less than 1,000. ${a('1 L')} is more than ${n} mL. ${a(vd)}.` + SM.end('A liter is much bigger than a milliliter.', '<b>1 L</b> is <b>1,000 mL</b>.'), D: two(p, Object.assign({ win: 1 }, q)) }] }; }
      // capacity and the water in it now
      if (/can hold (\d+) ml\. it has (\d+) ml/.test(Q)) { const [, c, n] = /can hold (\d+) ml\. it has (\d+) ml/.exec(Q).map(Number); if (!/^\s*true\. false/.test(A)) return null; const X = x => J(Object.assign({ max: c, step: s.step, lb: s.step, v: n }, x)); return { kind: 'claim', eq: d => `${EQW('1st, 2nd:')}${TK.EQ.a('True, False', d)}`, steps: [{ say: `Capacity is how much it holds when it is ${y('full')}.`, D: X({ v: 0, ring: c }) }, { say: `Now ${g(`${n} mL`)} of water is in it. That is the ${g('volume')}.`, D: X({ was: 0, seg: [[0, n, GR, `${n} mL`]] }) }, { say: `The capacity is ${c} mL: ${a('True')}. The capacity is ${n} mL: ${a('False')}.` + SM.end(`${n} mL is the water in it now.`, `Capacity is <b>${c} mL</b>. Volume is <b>${n} mL</b>.`), D: X({ ring: c, seg: [[0, n, GR, `${n} mL`]] }) }] }; }
      // liters to milliliters
      if ((m = /(?:convert )?(\d+) l (\d+) ml to milliliters/.exec(Q))) return litres(+m[1], +m[2]);
      if ((m = /convert (\d+) l to milli/.exec(Q)) || (m = /(\d+) l = ml/.exec(Q.replace(/\s+/g, ' '))) && !/jug|bottle|\d{3} ml/.test(Q) || (m = /(1) liter (?:is how many|=) milliliters/.exec(Q.replace(/\s+/g, ' ')))) return litres(+m[1], 0);
      if ((m = /greater capacity\. ([\d.]+) l = ml/.exec(Q.replace(/\s+/g, ' ')))) { const l = +m[1], n = +(/(\d+) ml *$/.exec(Q.trim()) || [])[1], r = l * 1000; if (!hasN(r) || !(n > 0) || r > 2000) return null; const w = r > n, B = x => Object.assign({ max: 2000, step: 100, lb: 500, mi: 1, un: 'mL' }, x), p = B({ v: r, nm: `${l} L` }), q = B({ v: n, nm: `${NN(n)} mL` }); return { kind: 'compare', eq: d => `${EQW('Greater')}${TK.EQ.op(':')}${TK.EQ.a(w ? `${l} L` : `${NN(n)} mL`, d)}`, steps: [{ say: `${fact} ${l} × 1,000 = ${o(NN(r))}. So ${l} L is ${o(`${NN(r)} mL`)}.`, D: two(Object.assign({ was: 0 }, p)) }, { say: `The other is ${g(`${NN(n)} mL`)}.`, D: two(p, Object.assign({ was: 0 }, q)) }, { say: `${NN(r)} is ${w ? 'more' : 'less'} than ${NN(n)}. ${a(w ? `${l} L` : `${NN(n)} mL`)} is greater.` + SM.end('Use the same unit, then compare.', `<b>${NN(Math.max(r, n))}</b> is more.`), D: two(Object.assign({ win: w }, p), Object.assign({ win: !w }, q)) }] }; }
      // pour out, pour in, one change after another
      const chg = (z, L, max, step, u, w) => { const r = L.reduce((t, x) => t + x[0], z); if (!hasN(r) || r < 0) return null; let n = z; const S = [{ say: `Start with ${y(U(z, u))}.`, D: J({ v: z, was: 0, max, step, lb: step, un: u }) }]; L.forEach(([d, t], i) => { const was = n; n = fix3(n + d); const l = i === L.length - 1, C = [OR, GR][i % 2], c = [o, g][i % 2]; S.push({ say: `${t(c(U(Math.abs(d), u)))} ${NN(was)} ${d < 0 ? '−' : '+'} ${NN(Math.abs(d))} = ${l ? a(NN(n)) : NN(n)}.${l ? ` ${w} ${a(U(n, u))}.` + SM.end(L.every(x => x[0] < 0) ? 'We pour out, so we subtract.' : L.every(x => x[0] > 0) ? 'We put them together, so we add.' : 'Used means subtract. Added means add.', `<b>${NN(n)} ${u}</b> ${L.every(x => x[0] > 0) ? 'in all' : 'is left'}.`) : ''}`, D: J({ v: n, was, max, step, lb: step, un: u, ans: l ? U(n, u) : null, seg: [[Math.min(was, n), Math.max(was, n), C, `${d < 0 ? '−' : '+'} ${NN(Math.abs(d))}`]] }) }); }); return { kind: 'pour out', eq: d => `${TK.EQ.g(NN(z))}${L.map(x => TK.EQ.op(x[0] < 0 ? '−' : '+') + TK.EQ.g(NN(Math.abs(x[0])))).join('')}${TK.EQ.op('=')}${TK.EQ.a(U(n, u), d)}`, steps: S }; };
      if ((m = /has ([\d.]+) liters of water\. ([\d.]+) liters are used\. then ([\d.]+) liters are added/.exec(Q))) return chg(+m[1], [[-m[2], t => `${t} is used.`], [+m[3], t => `${t} is added.`]], 4, 1, 'L', 'The tank has');
      if ((m = /has 1000 ml of (?:water|juice)\. \w+ pours (\d+) ml into a glass\. then \w+ pours (\d+) ml/.exec(Q))) return chg(1000, [[-m[1], t => `Pour out ${t}.`], [-m[2], t => `Pour out ${t}.`]], 1000, 100, 'mL', 'The water left is');
      if ((m = /(\d+) ml − (\d+) ml =/.exec(Q.replace(/ - /g, ' − '))) && +m[1] <= s.max) return chg(+m[1], [[-m[2], t => `Pour out ${t}.`]], s.max, s.step, 'mL', 'The water left is');
      // the capacity is the top mark
      if (/capacity of the jug: the top mark/.test(Q)) { if (!hasN(s.max)) return null; const D = x => J(Object.assign({ v: 0 }, x)), n = Math.round(s.max / s.step), L = Array.from({ length: n }, (_, i) => NN(fix3((i + 1) * s.step))); return { kind: 'capacity', eq: HD('Capacity', U(s.max)), steps: [{ say: `The capacity is how much the jug holds when it is ${y('full')}.`, D: D({}) }, { say: `Fill the jug. Read the numbers up: ${o(L.slice(0, -1).join(', '))} ...`, D: D({ v: fix3(s.max - s.step), was: 0 }) }, { say: `Stop at the ${g('top mark')}. The jug is full. The capacity is ${a(U(s.max))}.` + SM.end('Full is the top mark.', `The jug holds <b>${U(s.max)}</b>.`), D: D({ v: s.max, was: fix3(s.max - s.step), ring: s.max, ans: U(s.max) }) }] }; }
      if ((m = /pours (\d) glasses of (\d+) ml/.exec(Q)) || (m = /pours (\d) cups\. each cup is (\d+) ml/.exec(Q))) { const n = +m[1], k = +m[2], t = n * k, r = 1000 - t, w = /juice/.test(Q) ? 'juice' : 'water', c = /cups/.test(m[0]) ? 'cup' : 'glass'; if (!hasN(r) || !/1 l\b/.test(Q)) return null; const sg = l => Array.from({ length: n }, (_, i) => [1000 - (i + 1) * k, 1000 - i * k, OR, l ? `${k} mL` : '']); return { kind: 'pour out', eq: d => `${TK.EQ.g('1,000')}${TK.EQ.op('−')}${TK.EQ.g(t)}${TK.EQ.op('=')}${TK.EQ.a(`${r} mL`, d)}`, steps: [{ say: `The jug has ${y('1 L')}. That is ${y('1,000 mL')}.`.replace('jug', /bottle/.test(Q) ? 'bottle' : 'jug'), D: M1({ v: 1000, was: 0 }) }, { say: `Pour out ${n} ${c}${c === 'cup' ? 's' : 'es'} of ${k} mL. ${n} × ${k} = ${o(t)}.`, D: M1({ v: r, was: 1000, seg: sg(1) }) }, { say: `1,000 − ${t} = ${a(r)}. The ${w} left is ${a(`${r} mL`)}.` + SM.end('We pour out, so we subtract.', `<b>1,000</b> minus <b>${t}</b> is <b>${r}</b>.`), D: M1({ v: r, seg: sg(1), ans: `${r} mL` }) }] }; }
      // how many more to 1 L
      if ((m = /holds (\d+) ml\. find how many more ml make 1 l/.exec(Q)) || (m = /1 l − (\d+) ml =/.exec(Q.replace(/ - /g, ' − '))) || /find how many more ml make 1 l/.test(Q) && s.max === 1000 && v > 0 && v < 1000 && (m = ['', String(v)])) { const n = +m[1], r = 1000 - n, up = Math.ceil(n / 100) * 100, h = up - n; if (!hasN(r)) return null; const S = [{ say: `Start at ${y(`${n} mL`)}. We want ${y('1 L')}. That is ${y('1,000 mL')}.`, D: M1({ v: n, was: 0, ring: 1000 }) }], sg = [[n, up, OR, `+ ${h}`], [up, 1000, GR, `+ ${1000 - up}`]].filter(x => x[1] > x[0]); if (h) S.push({ say: `Count on from ${n} to ${up}: ${o(`${h} mL`)}.`, D: M1({ v: n, ring: 1000, seg: [sg[0]], sn: 1 }) }); S.push({ say: `Count on from ${up} to 1,000: ${g(`${1000 - up} mL`)}.`, D: M1({ v: n, ring: 1000, seg: sg, sn: 1 }) }); S.push({ say: `${h ? `${h} + ${1000 - up} = ${a(r)}. ` : ''}${a(`${r} mL`)} more make 1 L.` + SM.end(`Check: ${n} + ${r} = 1,000.`, `<b>${n}</b> and <b>${r}</b> make <b>1,000</b>.`), D: M1({ v: n, ring: 1000, seg: sg }) }); return { kind: 'more to 1 L', eq: d => /−/.test(m[0]) ? `${TK.EQ.g('1 L')}${TK.EQ.op('−')}${TK.EQ.g(`${n} mL`)}${TK.EQ.op('=')}${TK.EQ.a(`${r} mL`, d)}` : `${TK.EQ.g(n)}${TK.EQ.op('+')}${TK.EQ.a(r, d)}${TK.EQ.op('=')}${TK.EQ.g('1,000')}`, steps: S }; }
      // equal pours: 5 spoons of 5 mL, 4 cups of 250 mL
      let gp = (m = /(?:spoon|cup) holds (\d+) ml\. (?:\w+ pours (\d+) spoons|the bottle holds (\d+) cups)/.exec(Q)) ? [+(m[2] || m[3]), +m[1], m[2] ? 'spoon' : 'cup'] : (m = /(\d+) × (\d+) = *$/.exec(Q)) ? [+m[2], +m[1], ''] : null;
      if (gp) { const [n, k, w] = gp, t = n * k, mx = t > 100 ? 1000 : 100, st = mx / 10, u = 'mL'; if (!hasN(t) || t > mx) return null; const sg = (i0, l) => Array.from({ length: i0 }, (_, i) => [i * k, (i + 1) * k, i % 2 ? GR : OR, l && k / mx > 0.1 ? String(k) : '']), X = x => J(Object.assign({ max: mx, step: k / mx > 0.1 ? k : st, lb: k / mx > 0.1 ? k : st, un: w ? u : '' }, x)), L = Array.from({ length: n - 1 }, (_, i) => NN((i + 1) * k)); if (!w) gp[2] = 'pour'; const wd = gp[2];
        return { kind: 'equal pours', eq: d => `${TK.EQ.g(w ? n : k)}${TK.EQ.op('×')}${TK.EQ.g(w ? k : n)}${TK.EQ.op('=')}${TK.EQ.a(w ? U(t, u) : NN(t), d)}`, steps: [{ say: w ? `1 ${w} is ${o(`${k} mL`)}. Pour it in.` : `Pour in ${o(k)}. That is 1 time.`, D: X({ v: k, was: 0, seg: sg(1, 1) }) }, { say: `Pour in ${g(n)} ${w ? w + 's' : 'times'}. Count in ${k}s: ${o(L.join(', '))} ...`, D: X({ v: t, was: k, seg: sg(n, 1), sn: n }) }, { say: `${w ? `${n} × ${k}` : `${k} × ${n}`} = ${a(NN(t))}.${w === 'cup' ? ` It holds ${a(U(t, u))}. That is ${a('1 L')}.` : w ? ` ${/draw a line/.test(Q) ? 'Draw the line at' : 'It holds'} ${a(U(t, u))}.` : ''}`.replace(t === 1000 ? '~' : ` That is ${a('1 L')}.`, '') + SM.end('Equal pours, so we multiply.', `<b>${n}</b> times <b>${k}</b> is <b>${NN(t)}</b>.`), D: X({ v: t, seg: sg(n, 1), ans: w ? U(t, u) : NN(t) }) }] }; }
      // 2 amounts together
      if ((m = /(\d+) ml \+ (\d+) ml =/.exec(Q)) || (m = /jug a has (\d+) ml\. jug b has (\d+) ml\. pour a into b/.exec(Q))) { const p = +m[1], q = +m[2], t = p + q; if (!hasN(t) || t > s.max) return null; const X = x => J(Object.assign({ lb: s.max === 100 ? 10 : s.step }, x)); return { kind: 'sum', eq: d => `${TK.EQ.g(U(p))}${TK.EQ.op('+')}${TK.EQ.g(U(q))}${TK.EQ.op('=')}${TK.EQ.a(U(t), d)}`, steps: [{ say: `Start with ${o(U(p))}.`, D: X({ v: p, was: 0, seg: [[0, p, OR, U(p)]] }) }, { say: `Pour in ${g(U(q))} more. The water goes up.`, D: X({ v: t, was: p, seg: [[0, p, OR, U(p)], [p, t, GR, U(q)]] }) }, { say: `${p} + ${q} = ${a(t)}. The total is ${a(U(t))}.` + SM.end('We put the water together, so we add.', `<b>${p}</b> plus <b>${q}</b> is <b>${t}</b>.`), D: X({ v: t, seg: [[0, p, OR, U(p)], [p, t, GR, U(q)]], ans: U(t) }) }] }; }
      // 2 jugs
      if (/1 literA|1 liter ?a ?1 liter ?b/i.test(Q) && s.max === 1) { const n = Math.round(1 / s.step), f = W3.fracH(v, n, 'liter'), p = { max: 1, step: s.step, lb: 1, fr: 1, un: 'liter', v, nm: 'A' }, q = Object.assign({}, p, { nm: 'B' }); if (!/1 ?\/ ?2/.test(all) || v !== 0.5 || TF && !okA(false)) return null; const vd = TF ? verdict(false) : 'the same'; return { kind: TF ? 'claim' : 'compare', eq: d => `${EQW(TF ? 'A has more:' : 'More water:')}${TK.EQ.a(vd, d)}`, steps: [{ say: `Look at jug A. It is cut into ${o(2)} equal parts. ${o(1)} part has water: <span class="dm-o">${f}</span>.`, D: two(Object.assign({ was: 0 }, p)) }, { say: `Look at jug B. ${g(1)} of 2 equal parts has water: <span class="dm-g">${f}</span>.`, D: two(p, Object.assign({ was: 0 }, q)) }, { say: `Both have ${f}. They have ${a('the same')}.${TF ? ` ${a(vd)}.` : ''}` + SM.end('The jugs hold the same, and the water is at the same height.', `Both have ${f}.`), D: two(Object.assign({ win: 1 }, p), Object.assign({ win: 1 }, q)) }] }; }
      if (/more water|write </.test(Q) && /mla.*b|la ?1 l2 l/.test(Q)) { const E = all.replace(/(\d) l (\d+) ml/g, (_, x, z) => `${+x * 1000 + +z} ml`); let N = [...(/\d+ ml \d+ ml *$/.test(Q) ? Q.trim().replace(/.*?(\d+ ml \d+ ml)$/, '$1') : E).matchAll(/(\d+) ml/g)].map(x => +x[1]); if (N.length === 1 && N[0] !== v) N = [v, N[0]]; if (N.length < 2 || !N.slice(0, 2).includes(v) || N[0] === N[1]) return null; const [p, q] = N, mxA = /20406080100/.test(Q) ? 100 : 1000, mx2 = q > 1000 ? 2000 : /100200300400500 ?mlb/.test(Q) ? 500 : mxA, bg = p > q, wr = /write </.test(Q), r = bg ? '>' : '<', w = bg ? 'A' : 'B'; if (wr ? !all.includes(r) : !(I.exact ? src : '').includes(w)) return null;
        const lbO = mx => mx === 100 ? 20 : mx === 500 ? 100 : mx === 2000 ? 1000 : /500 ml1 ?l|500 ml1000/.test(Q) ? 500 : 200, mk = (mx, n, nm, x) => { const st = mx === 2000 ? 200 : mx === 100 ? (n % 10 ? 5 : 10) : n % 100 ? 50 : 100; return Object.assign({ max: mx, step: st, lb: lbO(mx), un, v: n, nm }, x); }, rd = n => n > 1000 ? `${Math.floor(n / 1000)} L ${n % 1000} mL` : U(n);
        return { kind: 'compare', eq: d => wr ? `${TK.EQ.g('A')}${TK.EQ.a(r, d)}${TK.EQ.g('B')}` : `${EQW('More water:')}${TK.EQ.a(w, d)}`, steps: [{ say: `Read jug A. The water is at ${o(rd(p))}.`, D: two(mk(mxA, p, 'A', { was: 0 })) }, { say: `Read jug B. The water is at ${g(rd(q))}.`, D: two(mk(mxA, p, 'A'), mk(mx2, q, 'B', { was: 0 })) }, { say: `${rd(p)} is ${bg ? 'more' : 'less'} than ${rd(q)}. ${wr ? `So ${a(`A ${r} B`)}.` : `Jug ${a(w)} has more water.`}` + SM.end(mx2 === mxA ? 'Both scales are the same, so higher water is more.' : 'The scales are not the same, so read the numbers.', `<b>${rd(p)}</b> is ${bg ? 'more' : 'less'} than <b>${rd(q)}</b>.`), D: two(mk(mxA, p, 'A', { win: bg }), mk(mx2, q, 'B', { win: !bg })) }] }; }
      return read();
    }

    // read a scale: what 1 space is worth, then count up to the water
    function read() {
      const v = s.lv[0], X0 = Q.replace(/\s+/g, ' '), un1 = un, U = n => `${NN(n)} ${un}`;
      if (/1 (liter) ___ liter/.test(X0)) { const n = Math.round(1 / s.step), k = Math.round(v / s.step), f = W3.fracH(k / n, n, 'liter'), D = x => ({ t: 'jug', js: [Object.assign({ max: 1, step: 1 / n, lb: 1, fr: 1, un: 'liter', v: k / n }, x)] }); if (!new RegExp(`${k} ?/ ?${n}`).test(all)) return null; return { kind: 'read', eq: d => `${EQW('Water')}${TK.EQ.op('=')}${d ? `<span class="eq-a">${f}</span>` : TK.EQ.a('?', d)}`, steps: [{ say: `The full jug holds ${y('1 liter')}. Look from 0 to 1.`, D: D({ ring: 1 }) }, { say: `It is cut into ${o(n)} equal parts. Each part is <span class="dm-o">${W3.fracH(1 / n, n, 'liter')}</span>.`, D: D({ sp: [0, 1], pn: n }) }, { say: `Count the parts with water: ${g(k)}. The jug has <span class="dm-a">${f}</span>.` + SM.end(`${n} equal parts make 1 liter.`, `<b>${k}</b> of <b>${n}</b> parts is ${f}.`), D: D({ seg: Array.from({ length: k }, (_, i) => [i / n, (i + 1) / n, GR, String(i + 1)]), sn: k }) }] }; }
      if (!/read|write the volume|circle the volume|find the volume|how much water is in|draw a line|shade|find what each interval|what is the volume|each line is worth|every mark is|volume/.test(X0) || /count in|total/.test(X0)) return null;
      // the numbers that the slide prints on the jug
      const big = un === 'mL' ? 1000 : 1, P = /20406080100/.test(X0) ? 20 : /200400600800/.test(X0) ? 200 : /100200300400500/.test(X0) ? 100 : (() => { const z = [...X0.matchAll(/(\d+) (ml|l)(?=\d| )/g)].map(q => q[2] === 'l' && un === 'mL' ? +q[1] * 1000 : +q[1]).filter(q => q > 0 && q <= s.max), sq = /((?:\d+ m?l)+)(?= |$)/.exec(X0.replace(/^.*?(?=\d+ m?l\d)/, '')); if (sq) { const w = [...sq[1].matchAll(/(\d+) (ml|l)/g)].map(q => q[2] === 'l' && un === 'mL' ? +q[1] * 1000 : +q[1]); if (w.length > 1 && w.every((q, i) => Math.abs(q - w[0] * (i + 1)) < 1e-6)) return w[0]; } return z.includes(s.max) && !/show \d/.test(X0) ? s.max : 0; })();
      const itv = /find what each interval/.test(X0), lb = P && Math.abs(P / s.step - Math.round(P / s.step)) < 1e-6 && s.max % P === 0 && P <= s.max ? P : s.step, sp = s.step, n = Math.round(lb / sp), L = lb % 1000 === 0 && un === 'mL' && /\d l\b/.test(X0) && lb >= 1000, nm = q => L && q % 1000 === 0 && q ? `${q / 1000} L` : NN(q);
      const D = x => ({ t: 'jug', js: [Object.assign({ max: s.max, step: sp, lb, un, L, v }, x)] }), draw = /draw a line|shade/.test(X0), S = [], on = Math.abs(v / sp - Math.round(v / sp)) < 1e-6, lo = fix3(Math.floor(v / sp + 1e-9) * sp), hi = fix3(lo + sp), half = Math.abs(v - (lo + hi) / 2) < 1e-6; if (!on && !half) return null;
      if (itv) { if (!hasN(sp)) return null; return { kind: 'interval', eq: d => `${EQW('1 interval')}${TK.EQ.op('=')}${TK.EQ.a(U(sp), d)}`, steps: [{ say: `Look from ${y('0')} to ${y('1 L')}. 1 L = ${y('1,000 mL')}.`, D: D({ v: 0, lb: s.max, ring: s.max, L: 1 }) }, { say: `Count the spaces: ${o(Math.round(s.max / sp))}. They are equal.`, D: D({ v: 0, lb: s.max, L: 1, sp: [0, s.max] }) }, { say: `1,000 ÷ ${s.max / sp} = ${a(NN(sp))}. Each interval is ${a(U(sp))}.` + SM.end('Equal spaces, so we divide.', `<b>${s.max / sp}</b> spaces of <b>${sp}</b> make <b>1,000</b>.`), D: D({ v: 0, lb: s.max, L: 1, sp: [0, s.max], spl: NN(sp) }) }] }; }
      const mixR = v > 1000 && un === 'mL', R = mixR ? `${Math.floor(v / 1000)} L ${NN(v % 1000)} mL` : U(v); if (v <= 0 || !(hasN(mixR ? v % 1000 : v))) return null;
      let ver = '', c = null; if (/says/.test(X0)) { const z = /(?:so it is|the water is|the volume is|so it's) (\d+)/.exec(X0); if (!z) return null; c = +z[1]; if (TF) { const ok = c === v; if (!okA(ok)) return null; ver = verdict(ok); } }
      const base = fix3(Math.floor(v / lb + 1e-9) * lb), start = base === v ? base - lb : base, k = Math.round((lo - start) / sp), lst = (() => { const z = Array.from({ length: k }, (_, i) => NN(fix3((L && start ? 0 : start) + (i + 1) * sp))); return z.length > 4 ? `${z[0]}, ${z[1]} ... ${z[z.length - 1]}` : z.join(', '); })();
      const cntAll = lb === sp;                          // every mark has a number: count from 0
      S.push(n > 1 ? { say: `Look from 0 to ${y(nm(lb))}.${L || lb === 1000 && /1 l\b/.test(X0) ? ' 1 L = 1,000 mL.' : ''} Count the spaces: ${o(n)}. ${NN(lb)} ÷ ${n} = ${NN(sp)}. Each space is worth ${o(U(sp))}.`, D: D({ v: draw ? 0 : v, sp: [0, lb] }) } : { say: `Read the numbers. They go up in ${o(`${NN(sp)}s`)}. Each space is worth ${o(U(sp))}.`, D: D({ v: draw ? 0 : v, sp: [0, sp] }) });
      const st = cntAll ? 0 : start, kk = Math.round((lo - st) / sp), cn = (() => { const z = Array.from({ length: kk }, (_, i) => NN(fix3((L && st ? 0 : st) + (i + 1) * sp))); return z.length > 4 ? `${z[0]}, ${z[1]} ... ${z[z.length - 1]}` : z.join(', '); })(), arc = q => [[st, q, GR, '']];
      const tail = `${c != null ? ` Not ${U(c)}.` : ''}${ver ? ` ${a(ver)}.` : ''}`, hw = draw ? (/shade/.test(X0) ? 'Shade up to' : 'Draw the line at') : 'The volume is', w2 = draw ? 'mark' : 'water';
      if (on) S.push({ say: draw ? `We want ${y(U(v))}. ${st ? `Start at ${nm(st)}. ` : ''}Count up ${g(`${kk} space${kk > 1 ? 's' : ''}`)}.` : st ? `Start at ${g(nm(st))}. The water is ${g(`${kk} space${kk > 1 ? 's' : ''}`)} higher.` : `Count the spaces up to the water: ${g(kk)}.`, D: D({ v: draw ? 0 : v, dots: [st, kk, sp] }) }, { say: `Count in ${NN(sp)}s${st && !L ? ` from ${NN(st)}` : ''}: ${cn}. ${hw} ${a(R)}.${tail}` + SM.end(`Each space is worth ${U(sp)}.`, draw ? `The water goes up to <b>${R}</b>.` : `The water is at <b>${R}</b>.`), D: D({ dots: [st, kk, sp], was: draw ? 0 : null, ans: R }) });
      else S.push({ say: draw ? `We want ${y(U(v))}. It is between ${g(NN(lo))} and ${g(NN(hi))}.` : `Look at the water. It is between ${g(NN(lo))} and ${g(NN(hi))}.`, D: D({ v: draw ? 0 : v, near: [lo, hi] }) }, { say: `Halfway between ${NN(lo)} and ${NN(hi)} is ${a(NN(v))}. ${hw} ${a(R)}.${tail}` + SM.end(`Half of ${NN(sp)} is ${NN(sp / 2)}. ${NN(lo)} + ${NN(sp / 2)} = ${NN(v)}.`, draw ? `The water goes up to <b>${R}</b>.` : `The water is at <b>${R}</b>.`), D: D({ near: [lo, hi], half: v, was: draw ? 0 : null, ans: R }) });
      if (/capacity: ml/.test(X0)) { if (!hasN(s.max)) return null; const l = S.pop(); l.say = `Count up to the water: ${cn}. The volume is ${g(U(v))}.`; l.D = D({ dots: [st, kk, sp], ans: R }); S.push(l, { say: `Full is the top mark: ${a(NN(s.max))}. The capacity is ${a(U(s.max))}. The volume is ${a(U(v))}.` + SM.end('Capacity is how much it holds when it is full.', `Volume <b>${U(v)}</b>. Capacity <b>${U(s.max)}</b>.`), D: D({ ring: s.max, ans: R }) }); return { kind: 'read', eq: d => `${EQW('Volume, capacity')}${TK.EQ.op('=')}${TK.EQ.a(`${U(v)}, ${U(s.max)}`, d)}`, steps: S }; }
      return { kind: ver ? 'claim' : draw ? 'draw' : 'read', eq: d => ver ? `${EQW(/T|F/.test(ver) ? `It is ${U(c)}:` : `Is it ${U(c)}?`)}${TK.EQ.a(ver, d)}` : draw ? `${EQW(/shade/.test(X0) ? 'Shade' : 'Line at')}${TK.EQ.g(R)}` : `${EQW('Volume')}${TK.EQ.op('=')}${TK.EQ.a(R, d)}`, steps: S };
    }

    // n liters (and some milliliters) in milliliters
    function litres(n, e) {
      const r = n * 1000 + e, C = x => Object.assign({ t: 'lit', n, e }, x); if (!hasN(r) || n < 1 || n > 6) return null; const q = e ? `${n} L ${e} mL` : `${n} L`, S = [{ say: `1 full jug is ${y('1 L')}.`, D: C({ sh: 1 }) }];
      if (n === 1 && !e) return { kind: 'L to mL', eq: d => `${TK.EQ.g('1 L')}${TK.EQ.op('=')}${TK.EQ.a('1,000 mL', d)}`, steps: [{ say: `Fill the jug to ${y('1 L')}.`, D: { t: 'jug', js: [{ max: 1000, step: 100, lb: 1000, L: 1, un: 'mL', v: 1000, was: 0 }] } }, { say: `There are ${o(10)} spaces. Each space is ${o('100 mL')}.`, D: { t: 'jug', js: [{ max: 1000, step: 100, lb: 1000, L: 1, un: 'mL', v: 1000, sp: [0, 1000] }] } }, { say: `Count in 100s: 100, 200, 300 ... 1,000. So 1 L = ${a('1,000 mL')}.` + SM.end('10 hundreds make 1,000.', '<b>1</b> liter is <b>1,000</b> milliliters.'), D: { t: 'jug', js: [{ max: 1000, step: 100, lb: 100, un: 'mL', v: 1000, ans: '1,000 mL' }] } }] };
      S.push({ say: `1 L = ${o('1,000 mL')}. ${n > 1 ? `Draw ${o(n)} full jugs.` : ''}${e ? ` Then ${g(`${e} mL`)} more.` : ''}`, D: C({ sh: n, ml: 1, ex: e }) }); S.push({ say: `${n > 1 ? `${n} × 1,000 = ${e ? NN(n * 1000) : a(NN(r))}. ` : ''}${e ? `${NN(n * 1000)} + ${e} = ${a(NN(r))}. ` : ''}So ${q} = ${a(`${NN(r)} mL`)}.` + SM.end('Each liter is 1,000 mL.', `<b>${q}</b> is <b>${NN(r)} mL</b>.`), D: C({ sh: n, ml: 1, ex: e, tot: `${NN(r)} mL` }) });
      return { kind: 'L to mL', eq: d => `${TK.EQ.g(q)}${TK.EQ.op('=')}${TK.EQ.a(`${NN(r)} mL`, d)}`, steps: S };
    }

    // how many full cups fill it
    function cups() {
      const n = Math.round(s.lv[0]); if (/greatest/.test(Q) || !(n > 0) || !hasN(n)) return null; const th = (/\b(pint|quart|jug|bucket|bottle)\b/.exec(Q) || (/holds the same/.test(Q) ? [0, 'container'] : [0, 'jug']))[1], same = /b holds the same as a/.test(Q), C = x => Object.assign({ t: 'cups', n, nm: th }, x);
      if (!/how many cups|count the full cups|holds the same/.test(Q)) return null; const qt = th === 'quart';
      return { kind: 'cups', eq: d => `${EQW(same ? 'B' : /pint|quart/.test(th) ? `1 ${th}` : 'Capacity')}${TK.EQ.op('=')}${TK.EQ.a(`${n} cups`, d)}`, steps: [{ say: same ? `Look at A. We pour ${y('full cups')} into it.` : qt ? `1 quart is ${y('2 pints')}. Each pint is ${o('2 cups')}.` : `The ${th} is empty. Each cup is ${y('full')}.`, D: C({ f: 0 }) }, { say: `Pour in 1 full cup at a time. Stop when the ${th} is ${o('full')}.`, D: C({ f: n }) }, { say: `Count the cups: ${Array.from({ length: n }, (_, i) => i + 1).join(', ')}. ${same ? `A holds 4 cups, so draw ${a(`${n} cups`)} for B.`.replace('4', n) : `${a(n)} cups fill the ${th}.${/capacity/.test(Q) ? ` The capacity is ${a(`${n} cups`)}.` : ''}`}` + SM.end(same ? 'The same capacity means the same number of cups.' : qt ? '2 + 2 = 4.' : 'Capacity is how many full cups fill it.', `<b>${n}</b> cups fill it.`), D: C({ f: n, num: 1 }) }] };
    }

    function plain() {
      const X0 = Q.replace(/\s+/g, ' '), lv0 = (s.raw || s.lv).map(z => z >= 0.95 ? 1 : z <= 0.03 ? 0 : z), n = lv0.length, th = (/\b(glass|cup|jug|bottle|bucket)\b/.exec(X0) || [0, 'glass'])[1], ltr = /(^|[^A-Za-z])A ?B/.test(T0) || /glass a|\bjug [ab]\b|a and b|bottle a/.test(X0);
      const nLt = /(^|[^A-Z])ABCD/.test(T0) ? 4 : /(^|[^A-Z])ABC/.test(T0) ? 3 : /(^|[^A-Z])AB/.test(T0) ? 2 : n; let m;
      const pos = n === 2 ? ['left', 'right'] : ['left', 'middle', 'right'], N = lv0.map((_, i) => n === 1 ? '' : ltr ? 'ABCD'[i] : n < 4 ? pos[i] : 'ABCD'[i]), W = lv0.map((z, i) => ({ v: z, n: N[i] })), D = x => Object.assign({ t: 'wat', it: W }, x), G = i => ltr ? `${cap(th)} ${N[i]}` : `The ${N[i]} ${th}`, lk = { say: `Look at the ${y('water')}${n > 1 ? ` in each ${th}` : ''}.`, D: D({ ga: 1 }) };
      const top = { say: `Look at the ${o('top')} of the water.`, D: D({ tops: 1 }) }, wd = z => z === 1 ? 'full' : z === 0 ? 'empty' : Math.abs(z - 0.5) < 0.08 ? 'half full' : z > 0.7 ? 'nearly full' : z < 0.3 ? 'nearly empty' : '', whyW = { full: 'The water is at the top.', empty: 'There is no water in it.', 'half full': 'The water is halfway up.', 'nearly full': 'The water is close to the top.', 'nearly empty': 'There is only a little water.' };
      const fin = (h, r, say, why, echo, win, k) => ({ kind: k || 'how full', eq: d => `${EQW(h)}${TK.EQ.a(r, d)}`, steps: [lk, top, { say: say + SM.end(why, echo), D: D({ tops: 1, win }) }] });
      const names = xs => xs.map(i => N[i]), okW = xs => { const pz = [...(I.exact ? A : X0).matchAll(/\b(left|right|middle)\b/g)].map(z => z[1]); if (pz.length) return pz.every(z => xs.includes({ left: 0, middle: n === 3 ? 1 : -1, right: n - 1 }[z])); if (!I.exact) return ltr ? (() => { const z = /(?:circle|write)\s+([A-D])\b/i.exec(I.how.join(' ')); return !z || names(xs).includes(z[1].toUpperCase()); })() : true; if (0) { const P = { left: 0, first: 0, middle: 1, second: 1, right: n - 1 }; return [...A.matchAll(/\b(left|right|middle)\b/g)].every(z => xs.includes(P[z[1]])); } const E = [...I.answer.split(/[(]/)[0].matchAll(/(^|[^A-Za-z])([A-D])(?![A-Za-z'])/g)].map(z => z[2]); return !ltr || !E.length ? !ltr : E.length === xs.length && names(xs).every(z => E.includes(z)); };

      // what holds more: pour one into the other
      if (/holds? more|can hold|greater capacity|smaller capacity|holds less|holds the most|biggest|by capacity|always holds|how can|pour to find|smaller\b/.test(X0) && !/capacity of the/.test(X0)) return capac();
      if (/capacity of the (jug|bottle|bucket) is (\d+) cups|the cups are not full/.test(X0)) { m = /capacity of the (\w+) is (\d+) cups/.exec(X0); if (!m || !okA(false)) return null; const c = +m[2], vd = verdict(false), C = x => Object.assign({ t: 'cups', n: c, nm: m[1], part: 0.55, f: 0 }, x); return { kind: 'claim', eq: d => `${EQW(/T|F/.test(vd) ? `It is ${c} cups:` : `Is it ${c} cups?`)}${TK.EQ.a(vd, d)}`, steps: [{ say: `Look at the ${y('cups')}.`, D: C({}) }, { say: `Is the water at the top? ${o('No')}. There is room in each cup.`, D: C({ room: 1 }) }, { say: `The cups are ${a('not full')}, so we cannot count them as ${c} cups. ${a(vd)}.` + SM.end('We measure capacity with full cups.', 'Each cup must be <b>full</b>.'), D: C({ room: 1, x: 1 }) }] }; }
      if (/rows of full cups/.test(X0)) { if (!/^\s*a and c/.test(A)) return null; const C = x => Object.assign({ t: 'crow', r: [1, 0.55, 1] }, x); return { kind: 'how full', eq: d => `${EQW('Full cups:')}${TK.EQ.a('A and C', d)}`, steps: [{ say: `A full cup has water to the ${y('top')}.`, D: C({}) }, { say: `Look at row ${o('B')}. There is room at the top. These cups are not full.`, D: C({ no: 1 }) }, { say: `Rows ${a('A')} and ${a('C')} have full cups.` + SM.end('Full means up to the top.', 'Circle <b>A</b> and <b>C</b>.'), D: C({ win: [0, 2] }) }] }; }
      if (/same water inside/.test(X0)) return null; if (/how many stones|count the cups|\bstones\b/.test(X0) && !/fill the jug to the top/.test(X0)) return null;
      // draw the water
      if (/draw the water|color the water|draw stones/.test(X0)) {
        if ((m = /glass ([ab]) has (more|less) water than glass ([ab])\. draw the water in glass ([ab])/.exec(X0)) && n === 2) { const t = 'ab'.indexOf(m[4]), k = 1 - t, lower = (m[1] === m[4]) === (m[2] === 'less'); if (lower !== lv0[t] < lv0[k]) return null; const E = W.map((z, i) => i === t ? { v: 0, n: z.n } : z), r = `${lower ? 'lower' : 'higher'} than ${N[k]}`; return { kind: 'draw', eq: d => `${EQW(`Water in ${N[t]}:`)}${TK.EQ.a(r, d)}`, steps: [{ say: `Look at the water in glass ${y(N[k])}.`, D: D({ it: E, tops: 1, only: k }) }, { say: `${N[k]} has ${lower ? 'more' : 'less'} water. So ${N[t]} has ${o(lower ? 'less' : 'more')} water.`, D: D({ it: E, tops: 1, only: k, line: lv0[k] }) }, { say: `Draw the water in ${N[t]} ${a(lower ? 'lower' : 'higher')} than in ${N[k]}.` + SM.end(`${lower ? 'Lower' : 'Higher'} water is ${lower ? 'less' : 'more'} water.`, `${N[t]} has <b>${lower ? 'less' : 'more'}</b> water than ${N[k]}.`), D: D({ line: lv0[k], win: [t], gr: t }) }] }; }
        m = /(half full|nearly full|nearly empty|to the top)/.exec(X0); if (!m) return null; const T = { 'half full': [0.5, 'halfway up', 'Halfway is the middle of the glass.'], 'nearly full': [0.85, 'close to the top', 'Leave a little room at the top.'], 'nearly empty': [0.15, 'close to the bottom', 'Draw only a little water.'], 'to the top': [1, 'to the top', 'Full means no room at the top.'] }[m[1]], w = m[1] === 'to the top' ? 'full' : m[1], tn = /jug/.test(X0) ? 'jug' : 'glass', O = v => [{ v, n: '' }]; return { kind: 'draw', eq: d => `${EQW(`${cap(w)}:`)}${TK.EQ.a(T[1], d)}`, steps: [{ say: `The ${tn} is ${y(w === 'full' && n && lv0[0] ? 'not full yet' : 'empty')}.`, D: D({ it: O(w === 'full' ? lv0[0] : 0) }) }, { say: w === 'half full' ? `Find the ${o('middle')} of the ${tn}.` : `Find the ${o(w === 'nearly empty' ? 'bottom' : 'top')} of the ${tn}.`, D: D({ it: O(w === 'full' ? lv0[0] : 0), line: w === 'half full' ? 0.5 : w === 'nearly empty' ? 0.02 : 0.98 }) }, { say: `${/stones/.test(X0) ? 'Draw stones' : /color/.test(X0) ? 'Color the water' : 'Draw the water'} ${a(T[1])}. Now it is ${a(w)}.` + SM.end(T[2].replace('glass', tn), `The ${tn} is <b>${w}</b>.`), D: D({ it: O(T[0]), gr: 0, win: [0] }) }] }; }
      // same height, one is wider
      if (/same water/.test(X0) && n === 2 && (m = /([ab]) is wider/.exec(all)) && lv0[0] === lv0[1]) { const w = 'ab'.indexOf(m[1]); if (!okA(false)) return null; const E = W.map((z, i) => Object.assign({ w: i === w ? 210 : 104 }, z)), X = x => D(Object.assign({ it: E }, x)); return { kind: 'claim', eq: d => `${EQW('The same water:')}${TK.EQ.a('False', d)}`, steps: [{ say: `Look at the ${o('top')} of the water. It is at the same height.`, D: X({ tops: 1 }) }, { say: `Now look at how ${g('wide')} each glass is. ${g(N[w])} is wider.`, D: X({ wide: 1 }) }, { say: `${N[w]} is wider, so ${a(N[w])} has more water. ${a('False')}.` + SM.end('Look at how high and how wide.', `<b>${N[w]}</b> has more water.`), D: X({ wide: 1, win: [w] }) }] }; }
      if (/jug is bigger, so it has more/.test(X0)) { if (!okA(false) || lv0[0] !== 0 || !(lv0[1] > 0)) return null; const E = [{ v: 0, n: 'jug', w: 190 }, { v: lv0[1], n: 'glass', w: 110, h: 150 }], X = x => D(Object.assign({ it: E }, x)); return { kind: 'claim', eq: d => `${EQW('The jug has more:')}${TK.EQ.a('False', d)}`, steps: [{ say: `The jug is ${y('bigger')}. But look at the water.`, D: X({}) }, { say: `The jug is ${o('empty')}. It has no water.`, D: X({ mk: 0 }) }, { say: `The ${a('glass')} has water, so it has more. ${a('False')}.` + SM.end('A big container can be empty.', 'The <b>glass</b> has more water.'), D: X({ win: [1] }) }] }; }
      if (/cannot both be nearly full/.test(X0)) { if (!okA(false)) return null; return fin('Cannot both be nearly full:', 'False', `The water in both is close to the top. Both are ${a('nearly full')}. ${a('False')}.`, 'We look at the water, not at the shape.', 'Both are <b>nearly full</b>.', [0, 1], 'claim'); }
      if ((m = /true or false for each\. abc a (<|>|=) b true ?false a (<|>|=) c/.exec(X0)) && n === 3) { const f = (p, r, q) => r === '<' ? p < q : r === '>' ? p > q : p === q, x = f(lv0[0], m[1], lv0[1]), z = f(lv0[0], m[2], lv0[2]), t = v => v ? 'True' : 'False'; if (!new RegExp(`a ${m[1]} b ${t(x)}\\. a ${m[2]} c ${t(z)}`, 'i').test(A)) return null; const h = (p, q) => p < q ? 'lower' : p > q ? 'higher' : 'at the same height'; return { kind: 'claim', eq: d => `${EQW('1st, 2nd:')}${TK.EQ.a(`${t(x)}, ${t(z)}`, d)}`, steps: [lk, { say: `Look at A and B. The water in A is ${o(h(lv0[0], lv0[1]))}${h(lv0[0], lv0[1])[0] === 'a' ? '' : ' than in B'}.`, D: D({ tops: 1, only: [0, 1] }) }, { say: `Look at A and C. The water is ${g(h(lv0[0], lv0[2]))}.`, D: D({ tops: 1, only: [0, 2] }) }, { say: `A ${m[1]} B is ${a(t(x))}. A ${m[2]} C is ${a(t(z))}.` + SM.end('Higher water is more. The same height is equal.', `A ${m[1]} B: <b>${t(x)}</b>. A ${m[2]} C: <b>${t(z)}</b>.`), D: D({ tops: 1 }) }] }; }
      // 2 glasses: more, less, <, >, =
      m = /([ab]) has (?:more |less )?water than (?:\w+ )?([ab])/.exec(X0) || /volume in ([ab]) is more less than the volume in ([ab])/.exec(X0); if (m && n === 2) { const p = 'ab'.indexOf(m[1]), q = 1 - p, w = lv0[p] > lv0[q] ? 'more' : 'less'; if (lv0[0] === lv0[1] || !(I.exact ? new RegExp(`^\\s*${w}\\b`).test(A) : new RegExp(`\\b${w}\\b`).test(A))) return null; return fin(`${N[p]} has`, w, `The water in ${N[p]} is ${w === 'more' ? 'higher' : 'lower'}. ${N[p]} has ${a(w)} water than ${N[q]}.`, `The ${th === 'glass' ? 'glasses' : th + 's'} are the same size, so higher water is more.`, `${N[p]} has <b>${w}</b> water than ${N[q]}.`, [p], 'compare'); }
      if (/write <, > or =/.test(X0) && n === 2) { const r = lv0[0] < lv0[1] ? '<' : lv0[0] > lv0[1] ? '>' : '='; if (!all.includes(r)) return null; W.forEach((z, i) => { z.n = 'AB'[i]; }); const F = fin('', '', `The water in A is ${r === '=' ? 'at the same height as in' : r === '<' ? 'lower than in' : 'higher than in'} B. Write ${a(`A ${r} B`)}.`, r === '=' ? 'The same height is the same amount.' : 'Higher water is more water.', `A ${r === '=' ? 'is equal to' : r === '<' ? 'is less than' : 'is more than'} B.`, r === '=' ? [0, 1] : [r === '<' ? 1 : 0], 'compare'); F.eq = d => `${TK.EQ.g('A')}${TK.EQ.a(r, d)}${TK.EQ.g('B')}`; return F; }
      if (nLt > n && !/least to most|most to least/.test(X0)) return null;
      if (/least to most|most to least|order the glasses/.test(X0)) { if (n < 3) return null; const dn = /most to least|start with the most/.test(X0), O = lv0.map((_, i) => i).sort((p, q) => dn ? lv0[q] - lv0[p] : lv0[p] - lv0[q]), r = names(O).join(', '); if (!src.includes(r)) return null; const F = fin('In order:', r, `Put the ${dn ? 'highest' : 'lowest'} water first: ${a(r)}.`, 'Lower water is less water.', `<b>${N[O[0]]}</b> has the ${dn ? 'most' : 'least'}.`, null, 'order'); F.steps[2].D = D({ it: O.map(i => W[i]), tops: 1, num: 1, fr: O }); return F; }
      if (/more water than a\b/.test(X0) && n > 2) { const xs = lv0.map((_, i) => i).filter(i => lv0[i] > lv0[0]), r = names(xs).join(' and '); if (!xs.length || !okW(xs)) return null; return { kind: 'compare', eq: d => `${EQW('More than A:')}${TK.EQ.a(r, d)}`, steps: [{ say: `Look at the water in ${y('A')}.`, D: D({ tops: 1, only: [0] }) }, { say: `Draw a line across at the top of A. Which water is ${o('higher')}?`, D: D({ tops: 1, only: [0], line: lv0[0] }) }, { say: `The water in ${a(r)} is higher. ${xs.length > 1 ? 'They have' : 'It has'} more water than A.` + SM.end('Higher water is more water.', `<b>${r}</b> ${xs.length > 1 ? 'have' : 'has'} more than A.`), D: D({ line: lv0[0], win: xs }) }] }; }
      if (/has more\?|more juice|more water|most water|least water/.test(X0) && n > 1) { const lo = /least/.test(X0), z = lo ? Math.min(...lv0) : Math.max(...lv0), xs = lv0.map((_, i) => i).filter(i => lv0[i] === z); if (xs.length > 1 || !okW(xs)) return null; const w = lo ? 'the least' : n > 2 ? 'the most' : 'more', j = /juice/.test(X0) ? 'juice' : 'water'; return fin(`${cap(w.replace('the ', ''))}:`, N[xs[0]], `The ${j} in ${a(N[xs[0]])} is the ${n > 2 ? (lo ? 'lowest' : 'highest') : 'higher one'}. ${G(xs[0])} has ${a(w)} ${j}.`, lo ? 'Lower water is less water.' : `Higher ${j} is more ${j}.`, `<b>${N[xs[0]]}</b> has ${w}.`, xs, 'compare'); }
      // the full one and the empty one
      if (/full\?.*empty\?/.test(X0) && n > 1) { const p = lv0.indexOf(1), q = lv0.lastIndexOf(0); if (p < 0 || q < 0 || n > 2) return null; const F = fin('Full, empty:', `${N[p]}, ${N[q]}`, `The water in the ${a(N[p])} ${th} is at the top. It is ${a('full')}. The ${a(N[q])} ${th} has no water. It is ${a('empty')}.`, 'Full is up to the top. Empty is no water.', 'One is <b>full</b>. One is <b>empty</b>.', [p, q]); return F; }
      if ((m = /is the (glass|jug) full\?/.exec(X0))) { const ok = lv0[0] === 1; if (!new RegExp(`\\b${ok ? 'yes' : 'no'}\\b`).test(all)) return null; const E = [{ v: lv0[0], n: '' }], X = x => D(Object.assign({ it: E }, x)); return { kind: 'how full', eq: d => `${EQW('Is it full?')}${TK.EQ.a(ok ? 'Yes' : 'No', d)}`, steps: [{ say: `Look in the ${y(m[1])}.`, D: X({ ga: 1 }) }, { say: `Look at the ${o('top')}. Is there room?`, D: X({ line: 0.99 }) }, { say: ok ? `There is no room at the top. ${a('Yes')}, it is ${a('full')}.` + SM.end('Full means up to the top.', 'The glass is <b>full</b>.') : `There is room at the top. ${a('No')}, it is ${a('not full')}.` + SM.end('Full means up to the top.', `The ${m[1]} is <b>not full</b>.`), D: X({ line: 0.99, win: [0] }) }] }; }
      // the word for 1 glass
      if (n === 1) { const w = wd(lv0[0]); if (!w || !all.includes(w) || w === 'full' && /nearly full|half full/.test(A) || w === 'empty' && /nearly empty/.test(A)) return null; const F = fin(`The ${th} is`, w, `${whyW[w]} The ${th} is ${a(w)}.`, w === 'full' ? 'Full means no room at the top.' : w === 'empty' ? 'Empty means no water at all.' : w === 'half full' ? 'The water and the space are the same.' : /full/.test(w) ? 'Nearly full is close to full.' : 'Nearly empty is close to empty.', `The ${th} is <b>${w}</b>.`, [0]); if (w !== 'full' && w !== 'empty') F.steps[1] = { say: `Find the ${o('middle')} of the ${th}. Is the water at, above or below it?`, D: D({ line: 0.5 }) }; return F; }
      // the one that is full, empty, half full ...
      m = /(nearly empty|nearly full|half full|\bempty\b|\bfull\b)/.exec(X0); if (!m) return null; const xs = lv0.map((_, i) => i).filter(i => wd(lv0[i]) === m[1]); if (!xs.length || !okW(xs) || xs.length > 1 && !/all/.test(X0)) return null; const r = names(xs).join(' and '); return fin(`${cap(m[1])}:`, r, `${whyW[m[1]]} ${ltr ? `${cap(th)}${xs.length > 1 ? (th === 'glass' ? 'es' : 's') : ''} ${a(r)}` : `The ${a(r)} ${th}`} ${xs.length > 1 ? 'are' : 'is'} ${a(m[1])}.`, `We look at the water, not at the ${th}.`, ltr ? `<b>${r}</b> ${xs.length > 1 ? 'are' : 'is'} ${m[1]}.` : `The <b>${r}</b> ${th} is ${m[1]}.`, xs);

      function capac() {
        if (nLt === 3 || n === 3) { const C = x => Object.assign({ t: 'size' }, x); if (/smallest/.test(X0) || /biggest|holds the most/.test(X0)) { let r = null, NM; const z = (/first: (\w+) \(([abc])\)\. then (\w+) \(([abc])\)\. then (\w+) \(([abc])\)/.exec(all) || []); if (/by capacity/.test(X0) && z[1]) { NM = []; NM[0] = z[1]; NM[1] = z[3]; NM[2] = z[5]; r = [z[2], z[4], z[6]].map(q => q.toUpperCase()).join(', '); const X = x => C(Object.assign({ nm: NM.map((q, i) => `${q}`) }, x)); return { kind: 'order', eq: d => `${EQW('In order:')}${TK.EQ.a(r, d)}`, steps: [{ say: `Think: how much can each one ${y('hold')}?`, D: X({}) }, { say: `The ${o(NM[0])} holds the least. The ${g(NM[2])} holds the most.`, D: X({ hi: [0, 2] }) }, { say: `Smallest first: ${NM.join(', ')}. Write ${a(r)}.` + SM.end('The biggest one has the greatest capacity.', `<b>${cap(NM[0])}</b>, <b>${NM[1]}</b>, <b>${NM[2]}</b>.`), D: X({ num: 1, win: [] }) }] }; }
            return null; } return null; }
        const less = /smaller capacity|holds less/.test(X0), chk = /how can/.test(X0), tst = /pour to find out/.test(X0), tall = /tall one always|tall or wide/.test(X0); let NM = null, w = null;
        const pickN = (I.exact ? A : A.split('circle').pop()).replace(/[()]/g, ' ');
        if (chk) { if (!/pour one into the other/.test(A)) return null; const B = [{ n: 'A', w: 100, h: 230 }, { n: 'B', w: 210, h: 150 }], X = x => ({ t: 'cap', it: B, f0: 0, ...x }); return { kind: 'pour to check', eq: d => `${EQW('Check:')}${TK.EQ.a('pour one into the other', d)}`, steps: [{ say: `One is ${y('tall')}. One is ${y('wide')}. Looking is not enough.`, D: X({}) }, { say: `Fill A. Then ${o('pour it')} into B.`, D: X({ po: 1 }) }, { say: `See if it all fits. To check, ${a('pour one into the other')}.` + SM.end('The water shows which one holds more.', '<b>Pour</b> to check.'), D: X({ po: 2, chk: 1 }) }] }; }
        if (ltr || /\bAB\b/.test(T0)) { m = I.exact ? /(^|[^A-Za-z])([AB])(?![A-Za-z])/.exec(I.answer) : /circle (?:the )?([AB])\b/i.exec(I.how.join(' ')); if (tall) { if (!/b is shorter but holds/.test(all)) return null; w = 1; } else { if (!m) return null; w = 'AB'.indexOf((I.exact ? m[2] : m[1]).toUpperCase()); } NM = ['A', 'B']; const nn = /\(the (\w+)\)/.exec(A); if (nn) NM[w] = `${'AB'[w]}: ${nn[1]}`; } else { m = /\b(bucket|big bottle|big cup|jug|gallon|mug|wide tub|big)\b/.exec(pickN); if (!m && !tst) return null; const win = tst ? 'big one' : m[1]; let oth = (new RegExp(`(?:the )?(\\w+) or the ${win}|the ${win} or the (\\w+)`).exec(X0) || []).slice(1).find(Boolean); if (!oth) oth = /gallon/.test(win) ? 'cup' : /^big (\w+)/.test(win) ? `small ${win.split(' ')[1]}` : win === 'wide tub' ? 'tall glass' : less ? 'other one' : 'other one'; w = 1; NM = [oth, win]; if (/bucket \(right\)/.test(A) || lv0[1] >= lv0[0]) { /* as on the slide */ } else { NM = [win, oth]; w = 0; } }
        const big = less ? 1 - w : w, B = NM.map((q, i) => i === big ? { n: q, w: 220, h: 215 } : { n: q, w: 118, h: 140 }); if (tall || /tub/.test(NM[big])) { B[big] = { n: NM[big], w: 230, h: 160 }; B[1 - big] = { n: NM[1 - big], w: 84, h: 228 }; } const X = x => ({ t: 'cap', it: B, f0: 1 - big, ...x }), sm = NM[1 - big], bg = NM[big], T = q => /^[AB]\b/.test(q) ? q[0] : `the ${q}`, vd = tall && TF ? verdict(false) : ''; if (vd && !okA(false)) return null;
        const r = NM[w].replace(/^([AB]): .*/, '$1');
        return { kind: 'holds more', eq: d => `${EQW(vd ? 'Tall always holds more:' : less ? 'Holds less:' : 'Holds more:')}${TK.EQ.a(vd || r, d)}`, steps: [{ say: `Fill ${y(T(sm))} to the top.`, D: X({ fill: 1 }) }, { say: `Pour it into ${o(T(bg))}. There is still ${o('room')} at the top.`, D: X({ po: 2 }) }, { say: (less ? `${cap(T(bg))} can hold more. So ${a(T(sm))} holds ${a('less')}.` : `${cap(a(T(bg)).replace(/>the /, '>The '))} can hold ${a('more')} than ${T(sm)}.`) + (vd ? ` ${a(vd)}.` : '') + SM.end(/capacity/.test(X0) ? 'Capacity is how much it can hold.' : 'The one with room left can hold more.', `<b>${cap(T(less ? sm : bg))}</b> holds <b>${less ? 'less' : 'more'}</b>.`), D: X({ po: 2, win: w }) }] };
      }
    }
  }
  const tx = (t, x, yy, fs, c, an, dt) => `<text x="${x.toFixed(1)}" y="${(yy + 1).toFixed(1)}" font-size="${fs.toFixed(1)}" font-weight="800" fill="${c || INK}" text-anchor="${an || 'middle'}" dominant-baseline="middle"${dt || ''}>${esc(t)}</text>`, fit = (t, w, m) => Math.max(15, Math.min(m, w / (String(t).length * 0.57 + 0.3)));
  const pill = (t, x, yy, fs, dt) => { const w = String(t).length * fs * 0.58 + 26; return `<g${dt || ''}><rect x="${x - w / 2}" y="${yy - fs * 0.72}" width="${w}" height="${fs * 1.44}" rx="9" fill="#fff" stroke="${BL}" stroke-width="4"/>${tx(t, x, yy, fs, BL)}</g>`; };
  // an open container: its water, then its thick sides
  const tub = (x, b, w, h, fr, c, id) => (fr > 0 ? `<rect data-wa="${id}" x="${x}" y="${b - h * fr}" width="${w}" height="${h * fr}" fill="${WA}"/>` : '') + `<path d="M${x} ${b - h - 8}V${b}H${x + w}V${b - h - 8}" fill="none" stroke="${c ? BL : INK}" stroke-width="${c ? 9 : 5}" stroke-linejoin="round"/>`;
  function drawDm(ctx, Z) {
    let g = '', HH = 340; const B = 322;
    if (Z.t === 'jug') {
      const one = Z.js.length === 1, H0 = Z.js.some(j => j.nm) ? 252 : 288, b = 24 + H0 + 4, two = Z.js.length > 1 || Z.js[0].nm;
      Z.js.forEach((J, i) => {
        const X = two ? i * 300 + 92 : 158, w = two ? 176 : 250, R = X + w, Y = v => b - v / J.max * H0, n = Math.round(J.max / J.step), ns = Math.round(J.max / J.lb), fs = Math.min(two ? 22 : 27, H0 / ns * 0.92); g += `<g data-j="${i}">`;
        if (J.sp) { const k = J.pn || Math.round((J.sp[1] - J.sp[0]) / J.step), h = (Y(J.sp[0]) - Y(J.sp[1])) / k; g += `<rect data-wa="${i}" x="${X}" y="${Y(J.v || 0)}" width="${w}" height="${b - Y(J.v || 0)}" fill="${WA}"/>`; for (let q = 0; q < k; q++) { const yy = Y(J.sp[0]) - (q + 1) * h; g += `<g data-sp="${q}"><rect x="${R + 8}" y="${yy + 1}" width="46" height="${h - 2}" fill="${q % 2 ? '#ffe9d3' : '#ffd8b5'}" stroke="${OR}" stroke-width="3"/>${tx(String(q + 1), R + 31, yy + h / 2, Math.min(26, h * 0.85))}${J.spl ? tx(J.spl, R + 100, yy + h / 2, 28, BL) : ''}</g>`; } }
        else if (J.v > 0) g += `<rect data-wa="${i}" x="${X}" y="${Y(J.v)}" width="${w}" height="${b - Y(J.v)}" fill="${WA}"/>`;
        for (let k = 0; k <= n; k++) { const v = k * J.step, mj = Math.abs(v / J.lb - Math.round(v / J.lb)) < 1e-4; g += `<line x1="${X}" y1="${Y(v)}" x2="${X + (J.fr ? w : mj ? 60 : 38)}" y2="${Y(v)}" stroke="${INK}" stroke-width="${mj ? 5 : 3}"${J.fr && !mj ? ' stroke-dasharray="10 7"' : ''}/>`;
          const nr = J.near && J.near.findIndex(z => Math.abs(z - v) < 1e-6), rg = J.ring != null && Math.abs(J.ring - v) < 1e-6, sh = mj || nr >= 0 && J.near;
          if (sh) { const t = J.fr ? (v ? '1 liter' : '0') : J.L && v ? `${v / 1000} L` : NN(v), hl = rg || J.near && nr >= 0, f2 = hl ? Math.max(fs, 22) : fs; if (hl) g += `<rect data-nr="1" x="${X - 20 - t.length * f2 * 0.58}" y="${Y(v) - f2 * 0.62}" width="${t.length * f2 * 0.58 + 12}" height="${f2 * 1.24}" rx="8" fill="${rg ? '#fde68a' : '#cdeedb'}" stroke="${rg ? '#b8860b' : GR}" stroke-width="3"/>`; g += tx(t, X - 13, Y(v), f2, INK, 'end'); } }
        g += `<path d="M${X} 14V${b}H${R}V14" fill="none" stroke="${J.win ? BL : INK}" stroke-width="${J.win ? 10 : 6}" stroke-linejoin="round"/>`;
        if (J.v > 0) g += `<line x1="${X}" y1="${Y(J.v)}" x2="${R}" y2="${Y(J.v)}" stroke="${BL}" stroke-width="6" data-lv="${i}"/>`;
        if (J.half) g += `<circle data-hf="1" cx="${X + 20}" cy="${Y(J.half)}" r="10" fill="${GR}" stroke="#fff" stroke-width="3"/>`;
        if (J.dots) for (let k = 1; k <= J.dots[1]; k++) { const p = Y(J.dots[0] + (k - 1) * J.dots[2]), q = Y(J.dots[0] + k * J.dots[2]); g += `<g data-dot="${k}"><path d="M${R + 12} ${p}Q${R + 58} ${(p + q) / 2} ${R + 14} ${q}" fill="none" stroke="${GR}" stroke-width="5"/><circle cx="${R + 13}" cy="${q}" r="${Math.min(8, (p - q) * 0.3)}" fill="${GR}"/>${p - q > 24 ? tx(String(k), R + 56, (p + q) / 2, 22, GR) : ''}</g>`; }
        if (J.seg) J.seg.forEach(([p, q, c, t], k) => { g += `<g data-sg="${k}"><rect x="${R + 10}" y="${Y(q) + 1.5}" width="20" height="${Math.max(3, Y(p) - Y(q) - 3)}" fill="${c}"/>${t ? tx(t, R + 40, (Y(p) + Y(q)) / 2, Math.max(J.seg.length < 3 ? 24 : 17, Math.min(28, (Y(p) - Y(q)) * 0.95)), c === OR ? '#a34f00' : GR, 'start') : ''}</g>`; });
        if (J.ans) g += pill(J.ans, X + w / 2 + 34, Math.max(48, Math.min(b - 24, Y(J.v) + (Y(J.v) > b - 60 ? -32 : 34))), Math.min(34, (w - 90) / (J.ans.length * 0.58)), ' data-ans="1"');
        if (J.nm) g += tx(J.nm, X + w / 2, b + 30, 30, J.win ? BL : INK); g += '</g>';
      });
      HH = two ? b + 52 : b + 16;
    } else if (Z.t === 'parts') {
      const X = 150, w = 260, h = 276, b = 306, ph = h / Z.n; g += tub(X, b, w, h, 0, 0, 'x'); for (let i = 0; i < Z.f; i++) g += `<rect data-pt="${i}" x="${X + 2}" y="${b - (i + 1) * ph}" width="${w - 4}" height="${ph}" fill="${Z.hi === i + 1 ? '#ffd8b5' : WA}"/>`;
      if (Z.cut) for (let i = 1; i <= Z.n; i++) g += `<line data-ct="1" x1="${X}" y1="${b - i * ph}" x2="${X + w}" y2="${b - i * ph}" stroke="${OR}" stroke-width="5" stroke-dasharray="14 8"/>`;
      if (Z.lb) for (let i = 0; i < Z.lb; i++) g += tx(Z.k, X + w / 2, b - (i + 0.5) * ph, 34, Z.hi ? (i ? INK : '#a34f00') : INK, 'middle', ' data-pl="1"');
      if (Z.tot) g += `<g data-tt="1"><path d="M${X + w + 16} ${b}h16V${b - h}h-16" fill="none" stroke="${Z.hi || Z.f === Z.n && !Z.k ? '#b8860b' : BL}" stroke-width="6"/>${tx(Z.tot, X + w + 42, b - h / 2, 30, Z.k && !Z.hi ? BL : INK, 'start')}</g>`; g += `<path d="M${X} ${b - h - 8}V${b}H${X + w}V${b - h - 8}" fill="none" stroke="${INK}" stroke-width="6"/>`; HH = 322;
    } else if (Z.t === 'lit') {
      const N = Z.n + (Z.e ? 1 : 0), gp = 580 / N, w = Math.min(130, gp - 16), h = 200, b = 278; for (let i = 0; i < N; i++) { const ex = i >= Z.n; if (ex ? !Z.ex : i >= Z.sh) continue; const x = 10 + gp * i + (gp - w) / 2, fr = ex ? Z.e / 1000 : 1; g += `<g data-li="${i}">${tub(x, b, w, h, fr, 0, i)}${tx(ex ? `${Z.e} mL` : '1 L', x + w / 2, b + 26, fit(ex ? `${Z.e} mL` : '1 L', w + 8, 30))}${Z.ml && !ex ? tx('1,000', x + w / 2, b - h / 2 - 14, fit('1,000', w - 10, 32)) + tx('mL', x + w / 2, b - h / 2 + 20, fit('1,000', w - 10, 32)) : ''}</g>`; } if (Z.tot) g += pill(Z.tot, 300, 26, 34, ' data-ans="1"'); HH = 322;
    } else if (Z.t === 'cups') {
      const b = 290, h = 240, X = 26, w = 200, per = Z.n > 4 ? Math.ceil(Z.n / 2) : Z.n > 2 ? 2 : Z.n, rows = Math.ceil(Z.n / per), cg = 330 / per, cw = Math.min(100, cg - 16), ch = Math.min(100, cw * 1.05); g += tub(X, b, w, h, 0, 0, 'j'); for (let i = 0; i < Z.f; i++) g += `<g data-ly="${i}"><rect x="${X + 2}" y="${b - (i + 1) * h / Z.n}" width="${w - 4}" height="${h / Z.n}" fill="${i % 2 ? '#a9d6f8' : WA}"/><line x1="${X}" y1="${b - (i + 1) * h / Z.n}" x2="${X + w}" y2="${b - (i + 1) * h / Z.n}" stroke="${BL}" stroke-width="3"/>${Z.num ? tx(String(i + 1), X + w / 2, b - (i + 0.5) * h / Z.n, Math.min(32, h / Z.n * 0.8)) : ''}</g>`; g += `<path d="M${X} ${b - h - 8}V${b}H${X + w}V${b - h - 8}" fill="none" stroke="${INK}" stroke-width="6"/>` + tx(Z.nm, X + w / 2, b + 26, 28);
      for (let i = 0; i < Z.n; i++) { const rw = Math.floor(i / per), x = 254 + (i % per) * cg + (cg - cw) / 2, by = (rows === 1 ? 200 : 134 + rw * 156), em = Z.f > 0; g += `<g data-cu="${i}">${em ? `<rect data-cw="${i}" x="${x}" y="${by - ch}" width="${cw}" height="${ch}" fill="${WA}" opacity="0"/>` : ''}${tub(x, by, cw, ch, em ? 0 : Z.part || 1, 0, 'c' + i)}${Z.num ? tx(String(i + 1), x + cw / 2, by - ch / 2, 32) : ''}${Z.room ? `<g data-rm="1"><rect x="${x + 5}" y="${by - ch}" width="${cw - 10}" height="${ch * (1 - Z.part)}" fill="#ffe9d3" stroke="${OR}" stroke-width="4" stroke-dasharray="8 6"/></g>` : ''}</g>`; } if (Z.x) g += `<g data-ans="1">${pill('not full', 418, rows === 1 ? 246 : 322, 28)}</g>`; HH = Z.x && rows > 1 ? 346 : 322;
    } else if (Z.t === 'crow') {
      Z.r.forEach((fr, r) => { const by = 96 + r * 108; g += `<g data-rw="${r}">${tx('ABC'[r], 60, by - 36, 38, Z.win && Z.win.includes(r) ? BL : INK)}`; for (let i = 0; i < 4; i++) { g += tub(130 + i * 112, by, 84, 72, fr, Z.win && Z.win.includes(r), `${r}${i}`); if (Z.no === r) g += `<rect data-rm="1" x="${134 + i * 112}" y="${by - 72}" width="76" height="${72 * (1 - fr)}" fill="#ffe9d3" stroke="${OR}" stroke-width="4" stroke-dasharray="8 6"/>`; } g += '</g>'; }); HH = 326;
    } else if (Z.t === 'cap') {
      const b = 280, vol = Z.it[Z.f0].w * Z.it[Z.f0].h; Z.it.forEach((q, i) => { const cx = i ? 440 : 150, x = cx - q.w / 2, src = i === Z.f0, fr = Z.po === 2 ? (src ? 0 : Math.min(1, vol / (q.w * q.h))) : src && (Z.fill || Z.po === 1) ? 1 : 0; g += `<g data-cc${i}="1">${tub(x, b, q.w, q.h, fr, Z.win === i, i)}${Z.po === 2 && !src && !Z.chk && fr < 1 ? `<rect data-rm="1" x="${x + 6}" y="${b - q.h}" width="${q.w - 12}" height="${q.h * (1 - fr) - 4}" fill="#ffe9d3" stroke="${OR}" stroke-width="4" stroke-dasharray="10 7"/>${q.h * (1 - fr) > 30 ? tx('room', cx, b - q.h + q.h * (1 - fr) / 2, 28, '#a34f00', 'middle', ' data-rm="1"') : ''}` : ''}${tx(q.n, cx, b + 28, fit(q.n, 230, 30), Z.win === i ? BL : INK)}</g>`; }); if (Z.po) { const l = Z.f0 === 0, x0 = l ? 150 : 440, x1 = l ? 420 : 170; g += `<g data-ar="1">${W3.arrow ? '' : ''}<path d="M${x0} 36Q${(x0 + x1) / 2} 0 ${x1} 34" fill="none" stroke="${OR}" stroke-width="7"/><path d="M${x1} 44l${l ? -20 : 20} -8l${l ? 12 : -12} -16z" fill="${OR}"/></g>`; } HH = 324;
    } else if (Z.t === 'size') {
      Z.nm.forEach((q, i) => { const h = [70, 130, 210][i], w = [64, 110, 180][i], cx = [90, 260, 470][i], on = Z.hi && Z.hi.includes(i); g += `<g data-sz="${i}">${tub(cx - w / 2, 270, w, h, 1, on, i)}${tx(q, cx, 298, 30, on ? BL : INK)}${Z.num ? `<circle data-ans="1" cx="${cx}" cy="${270 - h - 28}" r="19" fill="#dbe8fb" stroke="${BL}" stroke-width="4"/>${tx(String(i + 1), cx, 270 - h - 28, 26, BL)}` : ''}</g>`; }); HH = 320;
    } else {
      const n = Z.it.length, gap = 580 / n, b = 284, H0 = Z.num ? 226 : 250; Z.it.forEach((q, i) => { const w = q.w || (n === 1 ? 190 : Math.min(140, gap * 0.62)), h = q.h || H0, cx = 10 + gap * (i + 0.5), x = cx - w / 2, on = Z.win && Z.win.includes(i), oo = Z.only == null ? true : [].concat(Z.only).includes(i); g += `<g data-gl="${i}">${tub(x, b, w, h, q.v, on, i)}`; if (Z.tops && oo) g += `<line data-top="${i}" x1="${x - 16}" y1="${b - h * q.v}" x2="${x + w + 16}" y2="${b - h * q.v}" stroke="${OR}" stroke-width="7"/>`; if (Z.wide) g += `<g data-wd="1"><line x1="${x + 6}" y1="18" x2="${x + w - 6}" y2="18" stroke="${GR}" stroke-width="8"/><path d="M${x + 6} 6v24M${x + w - 6} 6v24" stroke="${GR}" stroke-width="6"/></g>`; if (Z.mk === i) g += tx('no water', cx, b - h / 2, 30, '#a34f00', 'middle', ' data-ans="1"'); if (q.n) g += tx(q.n, cx, b + 28, 32, on ? BL : INK); if (Z.num) g += `<g data-ans="1"><circle cx="${cx}" cy="22" r="19" fill="#dbe8fb" stroke="${BL}" stroke-width="4"/>${tx(String(i + 1), cx, 22, 26, BL)}</g>`; g += '</g>'; });
      if (Z.line != null) g += `<line data-ln="1" x1="${n === 1 ? 170 : 20}" y1="${b - H0 * Z.line}" x2="${n === 1 ? 430 : 580}" y2="${b - H0 * Z.line}" stroke="${GR}" stroke-width="7" stroke-dasharray="16 10"/>`; HH = n === 1 && !Z.it[0].n ? 300 : 330;
    }
    ctx.v.box.innerHTML = `<svg viewBox="0 0 600 ${HH}" xmlns="${NS}" role="img" aria-label="${Z.t === 'jug' ? 'Measuring jug' : 'Containers'}">${g}</svg>`; size(ctx, 600, HH);
  }
  // water rises, falls or pours; spaces and counts come one by one
  function moveDm(Z) {
    return (q, svg) => {
      const F = t => [...svg.querySelectorAll(t)], rise = (e, k, ms, wi) => { if (!e) return; e.style.transformBox = 'fill-box'; e.style.transformOrigin = '50% 100%'; q.to(e, [{ transform: `scaleY(${k})` }, { transform: 'scaleY(1)' }], { ms, with: wi }); };
      if (Z.t === 'jug') {
        const i = Z.js.findIndex(j => j.was != null), J = Z.js[i];
        if (J && J.v > 0) { const ms = 1500; F(`[data-lv="${i}"]`).forEach(e => { const h = +svg.querySelector(`[data-wa="${i}"]`).getAttribute('height'); q.to(e, [{ transform: `translate(0px,${h * (1 - J.was / J.v)}px)` }, { transform: 'translate(0px,0px)' }], { ms }); }); rise(F(`[data-wa="${i}"]`)[0], J.was / J.v, ms, true); if (J.seg) q.appear(F('[data-sg]').slice(J.sn ? 0 : -1), { gap: 250 }); if (J.dots) q.appear(F('[data-dot]'), { gap: 250 }); return q.fade(F('[data-ans]')); }
        const K = Z.js[0]; if (K.sp) return q.appear(F('[data-sp]'), { gap: 300 }); if (K.half) return q.appear(F('[data-hf]')).fade(F('[data-ans]')); if (K.dots && !K.ans) return q.appear(F('[data-dot]'), { gap: 350 }); if (K.seg && K.sn) return q.appear(F('[data-sg]').slice(K.sn === 1 ? -1 : 0), { gap: 450 }); if (K.ans) return q.fade(F('[data-ans]')); if (Z.js.some(j => j.win)) return q.light(F('[data-j]').filter((_, k) => Z.js[k].win)); if (K.near || K.ring != null) return q.appear(F('[data-nr]'), { gap: 400 }); return q.light(F('[data-j]'));
      }
      if (Z.t === 'parts') return Z.tot && Z.k && !Z.hi ? q.appear(F('[data-pt]').slice(1), { gap: 450 }).fade(F('[data-tt]')) : Z.k && Z.hi ? q.appear(F('[data-pl]'), { gap: 300 }) : Z.cut ? q.draw(F('[data-ct]'), { ms: 900 }) : q.grow(F('[data-pt]'), { ms: 900, from: 'bottom' });
      if (Z.t === 'lit') return Z.tot ? q.fade(F('[data-ans]')) : q.appear(F('[data-li]').slice(Z.ml ? 1 : 0), { gap: 450 });
      if (Z.t === 'cups') { if (Z.x) return q.fade(F('[data-ans]')); if (Z.room) return q.appear(F('[data-rm]'), { gap: 250 }); if (Z.f && !Z.num) { for (let i = 0; i < Z.n; i++) { q.to(F(`[data-cw="${i}"]`)[0], [{ opacity: 1 }, { opacity: 0 }], { ms: 700 }); q.grow(F(`[data-ly="${i}"]`), { ms: 700, from: 'bottom', with: true }); } return q; } return q.appear(F(Z.num ? '[data-ly]' : '[data-cu]'), { gap: 350 }); }
      if (Z.t === 'crow') return Z.no != null ? q.appear(F('[data-rm]'), { gap: 250 }) : Z.win ? q.light(F('[data-rw]').filter((_, i) => Z.win.includes(i))) : q.grow(F('[data-wa]'), { ms: 900, from: 'bottom' });
      if (Z.t === 'cap') { if (Z.win != null) return q.light(F(`[data-cc${Z.win}]`)); if (Z.po) q.draw(F('[data-ar] path').slice(0, 1), { ms: 700 }); q.grow(F('[data-wa]'), { ms: 1300, from: 'bottom' }); return Z.po === 2 ? q.fade(F('[data-rm]')) : q; }
      if (Z.t === 'size') return Z.num ? q.fade(F('[data-ans]')) : Z.hi ? q.light(F('[data-sz]').filter((_, i) => Z.hi.includes(i))) : q.appear(F('[data-sz]'), { gap: 400 });
      if (Z.num && Z.fr) { const gap = 580 / Z.it.length; Z.fr.forEach((f, i) => q.to(F(`[data-gl="${i}"]`)[0], [{ transform: `translate(${(f - i) * gap}px,0px)` }, { transform: 'translate(0px,0px)' }], { ms: 1300, with: i > 0 })); return q.fade(F('[data-ans]')); }
      if (Z.gr != null) return q.grow(F(`[data-wa="${Z.gr}"]`), { ms: 1200, from: 'bottom' }); if (Z.win) return q.light(F('[data-gl]').filter((_, i) => Z.win.includes(i))); if (Z.wide) return q.draw(F('[data-wd] line'), { ms: 800 }); if (Z.mk != null) return q.fade(F('[data-ans]')); if (Z.line != null) return q.draw(F('[data-ln]'), { ms: 900 }); if (Z.tops) return q.draw(F('[data-top]'), { ms: 700 }); if (Z.ga && F('[data-wa]').length) return q.grow(F('[data-wa]'), { ms: 1000, from: 'bottom' }); return q.fade(F('[data-gl]'));
    };
  }
  function demo(ctx, Pb) {
    if (!ctx.start || !SM) return null; const s = JSON.parse(ctx.start); let p = null; try { p = planOf(s, SM.info(Pb)); } catch (e) { p = null; }
    return p && SM.demo(ctx, { kind: p.kind, eq: p.eq, steps: p.steps.map(x => ({ say: x.say, run: S => { S.dm = x.D; }, mo: moveDm(x.D) })) });
  }

  // where Try it starts when the amount is what the student finds: at the first amount the words give, full (1 fourth
  // of 1,000), or empty (shade to 600 mL, cups that fill it). The water stood at the answer (tool audit 18 Dec)
  function begin(v, max) {
    let q = ''; try { q = SM.lower(TK.textOf(TK.probEl())).replace(/(\d),(?=\d{3})/g, '$1').replace(/\s+/g, ' '); } catch (e) { return null; } if (!q) return null; let m;
    if (/shade the|shade up|draw a line to show|full cups that fill|count the full cups|how many cups fill/.test(q)) return 0;
    if (/1 (?:half|fourth|quarter) of (?:a liter|1000)/.test(q) || /1 l [−-] \d+ ml/.test(q)) return max;
    if ((m = /(\d+) ml \+ \d+ ml/.exec(q) || /jug a has (\d+) ml/.exec(q)) && +m[1] !== v && +m[1] <= max) return +m[1];
    return null;
  }
  const def = {
    demo,
    key: 'jug', title: 'Measuring jug', icon: '🫗', place: 'tab', kit: 'Dial', ctrlAt: 'side', headH: 0, winId: 'p-jug',
    winW: (ctx, AW) => Math.min(AW * 0.5, 680),
    init(cfg, ctx) {
      const early = /^(PK|K)/.test(String(ctx.grade || '')), cups = /cup|pint|quart|gallon/i.test(String((window.LESSON || {}).title || ''));
      const plain = cfg.scale === false || (early && cfg.value == null && cfg.max == null && cfg.scale !== true);
      const d = cups ? { max: 8, step: 1, minor: 2, unit: 'cups', value: 3 } : { max: 1000, step: 100, minor: 2, unit: 'mL', value: 600 };
      const max = num(cfg.max) > 0 ? num(cfg.max) : d.max, step = num(cfg.step) > 0 ? num(cfg.step) : (cfg.max != null ? max / 10 : d.step);
      const minor = clamp(int(cfg.minor, cfg.step != null || cfg.max != null ? 2 : d.minor), 1, 10), unit = cfg.unit != null ? String(cfg.unit) : d.unit;
      const vq = isQ(cfg.value), v0 = vq ? cfg.answer : cfg.value;
      // hq: the amount is a "?" until Show steps, Show answer or a tap (tool audit 18 Dec: "1/4 of 1,000" opened reading
      // 250 mL), unless the problem gives it; hide: false shows it at once
      let giv = false; if (cfg.hide == null && !vq && cfg.value != null) { try { const x = num(cfg.value, NaN); giv = gives().some(g => Math.abs(g - x) < 1e-9); } catch (e) { giv = false; } }
      const s = { plain, max, step, minor, unit, lv: [], hq: cfg.hide != null ? cfg.hide !== false : !giv, rev: {} };
      s.lv = plain ? (Array.isArray(cfg.jugs) ? cfg.jugs : [0.9, 0.4]).slice(0, 3).map(v => clamp(num(v) || 0, 0, 1)) : [clamp(num(v0 != null ? v0 : d.value) || 0, 0, max)];
      if (!s.lv.length) s.lv = [0.9, 0.4];
      // glasses A, B, C of the words are the same size (a big one and a small one read wrong: "A has more water than B")
      if (plain) { try { const q = TK.textOf(TK.probEl()).replace(/\s+/g, ' '); s.ab = /(^|[^A-Za-z])AB|[Gg]lass(es)? A\b|[Bb]ottle A\b|[Jj]ug [AB]\b/.test(q) && !/hold|capacity|wider|bigger/i.test(q); } catch (e) { s.ab = false; } }
      if (!plain) { const b = begin(s.lv[0], max); if (b != null) { s.v0 = s.lv[0]; s.lv = [b]; s.hq = false; } }
      if (plain && Array.isArray(cfg.jugs) && cfg.jugs.length === 4) s.raw = cfg.jugs.map(v => clamp(num(v) || 0, 0, 1));   // Show me draws all 4
      return s;
    },
    // readings: Compare: how full each one is (a "?" to show); Measure: the amount only while it is a "?"
    read(ctx) {
      const s = ctx.s;
      if (s.plain) return s.lv.map((v, i) => ({ k: 'w' + i, label: `${ONE(s, i)} is`, val: word(v) }));
      return s.hq ? [{ k: 'v', label: 'The jug holds', val: amt(s), html: `<span style="color:var(--dm-blue)">${esc(amt(s))}</span>`, big: true }] : [];
    },
    pick(ctx) { const j = ctx.sel && ctx.sel.jug; return Number.isInteger(j) && j < ctx.s.lv.length ? j : 0; },
    controls(ctx) {
      const s = ctx.s;
      const mode = { t: 'seg', k: 'mode', label: 'Jug or containers', val: s.plain ? 'c' : 'm', opt: true, opts: [['m', 'Measure'], ['c', 'Compare']],
        pick: m => { if ((m === 'c') === s.plain) return false; s.plain = m === 'c'; s.lv = s.plain ? [0.9, 0.4] : [snapV(s, s.max * 0.6)]; s.rev = {}; s.col = {}; } };
      if (s.plain) {
        const i = this.pick(ctx), nm = ONE(s, i).replace(/^The/, 'the'), keep = () => { ctx.sel = { jug: i }; };
        return [
          { t: 'btn', k: 'fill', label: `Fill ${nm}`, html: 'Fill', ic: 'plus', dis: s.lv[i] >= 1, why: 'It is full', run: () => { keep(); s.lv[i] = 1; } },
          { t: 'btn', k: 'half', label: `Fill ${nm} half way`, html: 'Half', ic: 'tap', run: () => { keep(); if (s.lv[i] === 0.5) return false; s.lv[i] = 0.5; } },
          { t: 'btn', k: 'empty', label: `Empty ${nm}`, html: 'Empty', ic: 'minus', dis: s.lv[i] <= 0, why: 'It is empty', run: () => { keep(); s.lv[i] = 0; } },
          mode,
          { t: 'seg', k: 'n', label: 'Containers', val: s.lv.length, opt: true, opts: [[2, '2 containers'], [3, '3 containers']], pick: v => { v = +v; if (v === s.lv.length) return false; s.lv = v === 3 ? s.lv.concat([0.2]).slice(0, 3) : s.lv.slice(0, 2); s.rev = {}; } },
        ];
      }
      const hid = s.hq && !ctx.shown('v'), u = sub(s), mi = MAXES.indexOf(s.max), sts = STEPS.filter(v => okStep(s.max, v)), si = sts.indexOf(s.step);
      const setMax = m => { s.max = m; if (!okStep(m, s.step)) s.step = bestStep(m); s.lv = [Math.min(snapV(s, s.lv[0]), m)]; };
      return [
        { t: 'step', k: 'v', label: 'Water', val: s.lv[0], html: hid ? '?' : esc(amt(s)), min: 0, max: s.max,
          inc: () => { if (s.lv[0] >= s.max) { ctx.toast('The jug is full'); return false; } s.lv[0] = fix3(Math.min(s.max, s.lv[0] + u)); },
          dec: () => { if (s.lv[0] <= 0) { ctx.toast('The jug is empty'); return false; } s.lv[0] = fix3(Math.max(0, s.lv[0] - u)); } },
        mode,
        { t: 'step', k: 'max', label: 'Up to', val: s.max, html: esc(W3.nice(s.max)), min: 1, max: 10000, opt: true,
          inc: () => { const m = MAXES.find(x => x > s.max); if (!m) return false; setMax(m); },
          dec: () => { const m = MAXES.filter(x => x < s.max).pop(); if (!m || m < s.step && !STEPS.some(v => okStep(m, v))) return false; setMax(m); } },
        { t: 'step', k: 'step', label: 'A number every', val: s.step, html: esc(W3.nice(s.step)), min: 0, max: 1e5, opt: true,
          inc: () => { const v = si >= 0 ? sts[si + 1] : sts.find(x => x > s.step); if (!v) { ctx.toast('That is the biggest step for this jug'); return false; } s.step = v; },
          dec: () => { const v = si >= 0 ? sts[si - 1] : sts.filter(x => x < s.step).pop(); if (!v) { ctx.toast('Up to 20 numbers on the jug'); return false; } s.step = v; } },
        { t: 'step', k: 'minor', label: 'Marks between numbers', val: s.minor - 1, min: 0, max: 9, opt: true,
          inc: () => { if (s.minor >= 10) return false; s.minor++; }, dec: () => { if (s.minor <= 1) return false; s.minor--; s.lv = [snapV(s, s.lv[0])]; } },
        { t: 'seg', k: 'unit', label: 'The unit', val: mL(s.unit), opt: true, opts: UNITS, pick: v => { if (v === mL(s.unit)) return false; s.unit = v; } },
        { t: 'btn', k: 'hq', label: hid ? 'Show the amount' : 'Hide the amount (?)', ic: hid ? 'eye' : 'eyeoff', opt: true, run: () => { if (hid) s.rev.v = true; else { s.hq = true; s.rev.v = false; s.all = false; } } },
        { t: 'btn', k: 'fill', label: 'Fill it', ic: 'plus', opt: true, dis: s.lv[0] >= s.max, why: 'It is full', run: () => { s.lv[0] = s.max; } },
        { t: 'btn', k: 'empty', label: 'Empty it', ic: 'minus', opt: true, dis: s.lv[0] <= 0, why: 'It is empty', run: () => { s.lv[0] = 0; } },
      ];
    },
    // what the model shows (tools_touch_test): the numbers on the scale, the amount when it is not a "?"
    shows(ctx) {
      const s = ctx.s; if (s.plain) return s.lv.map((v, i) => ctx.shown('w' + i) ? word(v) : '').filter(Boolean);
      const out = []; for (let v = s.step; v <= s.max + 1e-9; v += s.step) out.push(W3.nice(fix3(v)));
      if (!s.hq || ctx.shown('v')) out.push(amt(s));
      return out;
    },
    // the amount is the problem's answer: it stays a "?" (the water stays where it is); a number the problem gives shows
    hideAnswer(cfg, A) { const v = num(cfg.value, NaN); if (cfg.scale !== false && Number.isFinite(v) && cfg.hide == null) cfg.hide = A.hit(v) || !(A.gives || []).some(g => Math.abs(g - v) < 1e-9); return cfg; },
    // Show steps (Tim, 4 Dec): one mark lit a step, counting up the jug to the water: the numbered marks ("100, 200"), then
    // the small marks ("200 + 50 = 250"), then the water line with the amount. Compare: each container's water in turn
    steps(ctx) {
      const s = ctx.s;
      if (s.plain) return s.lv.map((v, i) => ({ say: `${ONE(s, i)} is ${word(v)}`, run: S => { S.rev['w' + i] = true; }, hi: `[data-jug="${i}"] .jg-water` }));
      const n = W3.nice, un = s.unit ? ' ' + mL(s.unit) : '', d = sub(s), v = fix3(s.lv[0]), K = Math.round(v / d), M = Math.floor(K / s.minor), r = K - M * s.minor;
      const tk = k => `[data-tick="${k}"]`, out = [];
      // the numbered marks up to the water (more than 5: the first, then the last)
      const maj = []; for (let j = 1; j <= M; j++) maj.push(j);
      (maj.length > 5 ? [1, M] : maj).forEach((j, x, A) => out.push({ say: j === 1 ? `The numbers go up in ${n(s.step)}s: ${n(fix3(s.step))}${un}` : `${A.length === 2 && maj.length > 5 ? 'Count up in ' + n(s.step) + 's to ' : ''}${n(fix3(j * s.step))}${un}`, run: () => { }, hi: [`[data-mark="${j * s.minor}"] text`, tk(j * s.minor)] }));
      // the small marks past the last number (more than 4: together)
      const base = M * s.step;
      if (r) {
        if (!out.length) out.push({ say: `Each small mark is ${n(fix3(d))}${un}`, run: () => { }, hi: tk(1) });
        const g = r > 4 ? [r] : Array.from({ length: r }, (_, k) => k + 1);
        g.forEach(k => { const ks = []; for (let q = (r > 4 ? 1 : k); q <= k; q++) ks.push(tk(M * s.minor + q));
          out.push({ say: `${r > 4 ? `${k} small marks of ${n(fix3(d))}` : `A small mark: ${n(fix3(d))} more`}. ${n(fix3(base))} + ${n(fix3(k * d))} = ${n(fix3(base + k * d))}${un}`, run: () => { }, hi: ks }); });
      }
      out.push({ say: `The water is at ${amt(s)}`, run: S => { S.rev.v = true; }, hi: '[data-jug="0"] .jg-lvl' });
      return out;
    },
    summary: ctx => { const s = ctx.s; return { plain: s.plain, levels: s.lv.slice(), max: s.max, step: s.step, minor: s.minor, unit: s.unit, words: s.plain ? s.lv.map(word) : null, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return drawDm(ctx, ctx.s.dm);
      const { s, v } = ctx, sel = ctx.sel || {}, W = s.plain ? plainW(s) : MW, pk = s.plain ? this.pick(ctx) : -1;
      let g = '';
      s.lv.forEach((lv, i) => {
        const { x, y, w, h } = geo(s, i), fr = s.plain ? lv : lv / s.max, wy = y + h - fr * h, c = s.col['w' + i];
        g += `<g data-jug="${i}"><rect class="jg-glass${sel.jug === i || pk === i && s.lv.length > 1 && sel.jug != null ? ' hi' : ''}" x="${x}" y="${y}" width="${w}" height="${h}"/>` +
          `<rect class="jg-water" x="${x}" y="${wy}" width="${w}" height="${y + h - wy}"${c ? ` style="fill:${c}"` : ''}/>` +
          `<path class="jg-edge" d="M${x} ${y - 10} V${y + h} H${x + w} V${y - 10}"/>` +
          (s.plain ? '' : `<path class="jg-edge" d="M${x + w} ${y + 70} c56 0 56 170 0 170"/>`) +
          `<line class="jg-lvl" x1="${x}" y1="${wy}" x2="${x + w}" y2="${wy}"/><circle class="w3-grip${sel.grip === i ? ' hi' : ''}" data-grip="${i}" cx="${x + w / 2}" cy="${wy}" r="22"/></g>`;
        if (!s.plain) {
          const n = Math.round(s.max / sub(s));
          for (let k = 0; k <= n; k++) {
            const yy = y + h - k / n * h, maj = k % s.minor === 0, val = k * sub(s);
            g += `<line class="jg-tick" data-tick="${k}" x1="${x}" y1="${yy}" x2="${x + (maj ? 60 : 32)}" y2="${yy}" stroke-width="${maj ? 4 : 2.5}"/>`;
            if (maj && k) g += `<g data-mark="${k}"><rect class="w3-hit${sel.mark === k ? ' sel' : ''}" x="${x - 116}" y="${yy - 22}" width="112" height="44" rx="10"/><text class="w3-ink" x="${x - 14}" y="${yy + 1}" font-size="${n / s.minor > 12 ? 24 : 30}" text-anchor="end" dominant-baseline="middle" font-weight="700">${esc(W3.nice(fix3(val)))}</text></g>`;
          }
          g += `<text class="w3-mut" x="${x - 14}" y="${y + h + 4}" font-size="24" text-anchor="end" dominant-baseline="middle">0</text><text class="w3-mut" x="${x + w / 2}" y="${y + h + 36}" font-size="28" text-anchor="middle" dominant-baseline="middle">${esc(mL(s.unit || ''))}</text>`;
        } else g += `<text class="w3-mut" x="${x + w / 2}" y="${y + h + 36}" font-size="28" text-anchor="middle" dominant-baseline="middle">${NM(s)[i]}</text>`;
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="${s.plain ? 'Containers' : 'Measuring jug'}">${g}</svg>`;
      size(ctx, W, H);
    },
    setLv(ctx, i, fr) { const s = ctx.s; fr = clamp(fr, 0, 1); s.lv[i] = s.plain ? Math.round(fr * 20) / 20 : fix3(snapV(s, fr * s.max)); },
    parts: '[data-mark], [data-jug]',
    partLabel: (ctx, el) => el.dataset.mark ? 'Mark ' + W3.nice(fix3(el.dataset.mark * sub(ctx.s))) : (ctx.s.plain ? ONE(ctx.s, +el.dataset.jug) : 'The jug'),
    part(ctx, el) { const j = el.closest && el.closest('.wyt [data-jug]'); return j ? 'w' + j.dataset.jug : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^w\d$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a numbered mark fills the jug to it; a container (Compare) is picked for Fill / Half / Empty
    tap(ctx, el) {
      TK.closePops();
      const m = el.closest && el.closest('[data-mark]'), j = el.closest && el.closest('[data-jug]');
      if (m && !ctx.s.plain) { const val = fix3(+m.dataset.mark * sub(ctx.s)); ctx.sel = null; return ctx.act(() => { if (ctx.s.lv[0] === val) return false; ctx.s.lv[0] = val; }); }
      if (j && ctx.s.plain) { ctx.sel = { jug: +j.dataset.jug }; ctx.draw(); }
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: el => { const j = el.closest && el.closest('[data-jug]'); return j ? { i: +j.dataset.jug } : null; },
        move: (ref, p) => { const { y, h } = geo(ctx.s, ref.i); this.setLv(ctx, ref.i, (y + h - p[1]) / h); ctx.sel = { grip: ref.i }; },
        end: ref => { ctx.sel = ctx.s.plain ? { jug: ref.i } : null; },
      });
    },
    waterC(ctx, i = 0, fr) { const s = ctx.s, { x, y, w, h } = geo(s, i), f = fr != null ? fr : (s.plain ? s.lv[i] : s.lv[0] / s.max); return P2S(ctx, x + w / 2, y + h - f * h); },
    markC(ctx, k) { const s = ctx.s, { x, y, h } = geo(s, 0), n = Math.round(s.max / sub(s)); return P2S(ctx, x - 40, y + h - k / n * h); },
    help: [
      { demo: 'drag', say: 'Drag the water up or down. It stops on the marks.', show: ctx => ({ pts: [def.waterC(ctx), def.waterC(ctx, 0, 0.85), def.waterC(ctx, 0, 0.3)] }) },
      { demo: 'tap', say: 'Tap a number on the side to fill the jug to it. Compare: tap a container to pick it.', show: ctx => ctx.s.plain ? { tap: true, pts: [def.waterC(ctx, 1)] } : { tap: true, pts: [def.markC(ctx, ctx.s.minor * 2)] } },
      { demo: 'step', say: 'Use Water − and + to move the water one mark.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="v"][data-cd="1"]') || elC(ctx, '[data-cc="fill"]')] }) },
      { demo: 'field', say: 'Tap the ? to see how much water.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Read the scale first: "What does each mark show?" Count the marks between two numbers.',
      'Hide the amount (behind the gear) and ask students to read the water level; then tap the ? to check.',
      'Compare (behind the gear) shows 2 or 3 containers: full, half full, nearly empty.',
      'The gear also changes the scale: Up to, A number every, the marks between numbers and the unit.'],
    coach: [{ at: ctx => { const p = def.waterC(ctx); return p && { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Drag the water up or down.', side: 'right' },
      { at: ctx => TK.util.elR(ctx, '[data-cc="v"], [data-cc="fill"]'), say: 'Or use these buttons.', side: 'above' }, HELPBTN],
    word, geo,
  };
  TK.define(def);
})();
