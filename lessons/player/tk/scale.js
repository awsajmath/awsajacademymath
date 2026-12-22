/* Kit tool: scale (Weighing scale; key balance = the same tool as a balance). Set-up keys as before:
   { k: 'scale', mode: 'dial', value (or "?" with answer), max, step, minor (marks between numbers), unit, hide,
   from (a sum of 2 masses: the needle starts here, value is the sum, a "?" until shown) } or
   { mode: 'balance', left: ['teddy'], right: ['leaf', 'leaf'] } (things on each pan: leaf cube ball cup apple teddy car book
   fish star), label.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Dial: drag the red needle (it snaps to the marks); tap a
   numbered mark = point the needle there. Balance: drag a thing from the tray onto a pan (the beam tilts), drag a thing off
   a pan to take it away; tap a thing in the tray = put it on the picked pan; tap a pan = pick it; tap a thing on a pan =
   take it off. Under the picture: Dial: the needle − / + (one small mark; a "?" when the reading is the problem's answer or
   hidden); Balance: Put things on Left | Right, Take one off. Behind the gear: Dial | Balance; Dial: Up to − / +, A number
   every − / +, Marks between − / +, the unit, Hide / Show the reading; Balance: Clear both pans.
   Readings: the reading while it is a "?"; Which is heavier? (a ?). Show steps: what each mark is worth, then the reading. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W3 = window.AwsajW3; if (!TK || !W1 || !W3) return;
  const { esc, clamp, num, int, NS, P2S, HELPBTN, elC, size } = TK.util;
  const WB = 900, WD = 520, CX = 260, CY = 290, R0 = 220, KINDS = ['leaf', 'cube', 'ball', 'cup', 'apple', 'teddy', 'car', 'fish'];
  const WT = { leaf: 0.3, apple: 3, teddy: 4, ball: 2, cube: 1, cup: 2, star: 1, car: 5, book: 6, fish: 2 };
  const wOf = k => WT[k] || 2, tot = a => a.reduce((x, k) => x + wOf(k), 0);
  const sub = s => s.step / s.minor;
  const ang = (s, v) => (-225 + 270 * v / s.max) * Math.PI / 180;
  // the shared pictures have no book, feather or spoon: these are drawn here (100 by 100)
  const ST2 = 'stroke="#1d2733" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"', ART = {
    book: `<rect x="16" y="22" width="68" height="76" rx="4" fill="#4a90e2" ${ST2}/><path d="M28 22V98" ${ST2}/><rect x="40" y="38" width="32" height="12" rx="2" fill="#fff"/>`,
    feather: `<path d="M22 88C24 50 48 14 84 10C88 44 66 74 34 78Z" fill="#9fd3f0" ${ST2}/><path d="M12 98L70 26" ${ST2}/>`,
    spoon: `<path d="M50 48V94" stroke="#1d2733" stroke-width="13" stroke-linecap="round"/><path d="M50 48V94" stroke="#c3cbd4" stroke-width="6" stroke-linecap="round"/><ellipse cx="50" cy="28" rx="19" ry="24" fill="#c3cbd4" ${ST2}/>` };
  const PIC = (k, x, y, sz, lab) => { const n = k === 'leaf' && /feather/i.test(lab || '') ? 'feather' : k; return ART[n] ? `<g transform="translate(${x} ${y}) scale(${sz / 100})">${ART[n]}</g>` : W3.pic(k, KC(k), x, y, sz); };
  const KC = k => (window.AwsajW2.COLN[(window.AwsajW2.KIND_COL || {})[k] || 'red']) || '#e5484d';
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  const fix3 = v => Math.round(v * 1000) / 1000;
  const snapV = (s, v) => clamp(fix3(Math.round(v / sub(s)) * sub(s)), 0, s.max);
  const MAXES = [1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 16, 20, 25, 30, 40, 50, 60, 80, 100, 200, 250, 300, 400, 500, 1000, 2000, 2500, 5000, 10000];
  const STEPS = [0.1, 0.2, 0.25, 0.5, 1, 2, 2.5, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 2500, 5000];
  const okStep = (max, v) => { const n = max / v; return Math.abs(n - Math.round(n)) < 1e-6 && n >= 1 && n <= 20; };
  const bestStep = max => STEPS.filter(v => okStep(max, v)).find(v => max / v <= 10) || STEPS.filter(v => okStep(max, v)).pop() || max / 10;
  const UNITS = [['g', 'g'], ['kg', 'kg'], ['lb', 'lb'], ['oz', 'oz'], ['', 'none']];
  const rdg = s => W3.nice(fix3(s.v)) + (s.unit ? ' ' + s.unit : '');
  const sumTxt = s => W3.nice(fix3(s.ans)) + (s.unit ? ' ' + s.unit : '');
  const tw = (s, a) => a.reduce((x, k) => x + (s.wt && s.wt[k] != null ? s.wt[k] : wOf(k)), 0), diff = s => fix3(tw(s, s.R) - tw(s, s.L));
  const res = s => { const d = diff(s); return d === 0 ? 'They balance' : d > 0 ? 'The right side is heavier' : 'The left side is heavier'; };
  /* ---------------- Show me (Tim, 22 Dec: works through the problem's own numbers, step by step, animated)
     Dial: read (what 1 space is worth, then count on; g, kg, kg and g, fourths of a kg; a claim), draw the arrow, a sum of
     2 masses, grams against kilograms. Balance: which is heavier or lighter (empty and level, then the heavy side goes
     down), how many cubes balance it, 2 things measured in cubes, add the weights, n + 4 = 11 (take the same off both
     sides). The things carry the names the problem uses. No plan for the best unit or the best estimate. */
  const SM = window.AwsajSM, INK = '#1d2733', BL = '#1857b8', OR = '#e07a1f', GR = '#1e8a4c';
  const EQW = t => `<span class="eq-op">${esc(t)}</span>`, cap = t => t[0].toUpperCase() + t.slice(1), NN = v => W3.nice(fix3(v)), CO3 = ['o', 'g', 'y', 'p'];
  function planOf(s, I) {
    const { y, o, g, a } = SM, T0 = I.text.replace(/([a-z])([A-Z])/g, '$1 $2').replace(/\b(kg|g|lb)(\d)/g, '$1 $2'), Q = ` ${SM.lower(T0).replace(/(?<=\d)(,)(?=\d{3})/g, '').replace(/(heavier)(lighter|the same)/g, '$1 $2').replace(/(lighter)(the same|heavier)/g, '$1 $2')} `, src = I.exact ? I.answer : I.how.join(' '), A = SM.lower(src).replace(/(?<=\d),(?=\d{3})/g, '').replace(/(\d)\.(?=\d\d)/g, '$1 . '), all = SM.lower(I.answer + ' ' + I.how.join(' ')).replace(/(?<=\d),(?=\d{3})/g, '').replace(/(\d)\.(?=\d\d (g|kg)\b)/g, '$1 . ');
    const hasN = v => new RegExp(`(^|[^\\d.])${String(v).replace('.', '\\.')}(?!\\d|\\.\\d)`).test(all);
    const TF = /true or false|true ?false|yes ?no|\bright\?/.test(Q), verdict = ok => /yes ?no|right\?/.test(Q) ? (ok ? 'Yes' : 'No') : ok ? 'True' : 'False', okA = ok => { const m = /\b(true|false|yes|no)\b/.exec(all); return !!m && /true|yes/.test(m[1]) === ok; };
    if (/(best|better) estimate|circle g or kg|has a mass of about|best unit|unit of mass|\bg or kg\b|kg, l|kg or t|clip has a mass|bag has a mass|all the words|circle the picture|picture that|why grams|ounces? *$|1 interval in/.test(Q)) return null;
    return s.bal ? bal() : dial();

    function dial() {
      const un = s.unit, U = v => `${NN(v)}${un ? ' ' + un : ''}`, D = x => Object.assign({ t: 'dial', max: s.max, step: s.step, mi: 1, un }, x), S = [];
      const gk = pair(); if (gk !== undefined) return gk;
      const sm = /(\d+) (g|kg|lb) \+ (\d+) \2 =/.exec(Q); if (s.ans == null && sm && +sm[1] + +sm[3] <= s.max) { s.add = +sm[1]; s.ans = +sm[1] + +sm[3]; }
      if (s.ans != null) { const x = s.add, z = fix3(s.ans - s.add); if (!hasN(s.ans)) return null; const mi = [1, 2, 4, 5, 10].find(m => [x, s.ans].every(v => Math.abs(v / (s.step / m) - Math.round(v / (s.step / m))) < 1e-6)) || s.minor; return { kind: 'sum', eq: d => `${TK.EQ.g(U(x))}${TK.EQ.op('+')}${TK.EQ.g(U(z))}${TK.EQ.op('=')}${TK.EQ.a(U(s.ans), d)}`, steps: [{ say: `Put ${o(U(x))} on the scale. The needle turns to ${o(NN(x))}.`, D: D({ mi, v: x, arc: [[0, x, OR]], was: 0 }) }, { say: `Put ${g(U(z))} more on. The needle turns ${g(NN(z))} more.`, D: D({ mi, v: s.ans, arc: [[0, x, OR], [x, s.ans, GR]], was: x }) }, { say: `${NN(x)} + ${NN(z)} = ${a(NN(s.ans))}. The mass is ${a(U(s.ans))}.` + SM.end('We put the 2 masses together, so we add.', `<b>${NN(x)}</b> plus <b>${NN(z)}</b> is <b>${NN(s.ans)}</b>.`), D: D({ mi, v: s.ans, arc: [[0, x, OR], [x, s.ans, GR]], ans: U(s.ans) }) }] }; }
      if (/ounces|which|heaviest|heavier (fruit|parcel)|=/.test(Q.replace(/\d+ ÷ \d+ =|1 interval =/g, '')) || /\ba\b.*\bb\b is/.test(Q) || !/read the|scale show|what is the mass|pointer|how heavy|write the mass|how many grams|says|draw an arrow|find the mass/.test(Q)) return null;
      const v = s.v, draw = /draw an arrow/.test(Q), q0 = /(\d+) ÷ (\d+)/.exec(Q + ' ' + all); let mi = q0 && +q0[1] === s.step ? +q0[2] : s.minor; const on = m => Math.abs(v / (s.step / m) - Math.round(v / (s.step / m))) < 1e-6; if (!on(mi)) mi = [2, 5, 4, 10].find(on); if (!mi) return null;
      const lo = fix3(Math.floor(v / s.step + 1e-9) * s.step), hi = fix3(lo + s.step), sp = fix3(s.step / mi), k = Math.round((v - lo) / sp), frac = un === 'kg' && s.step < 1 && s.max === 1, kg = un === 'kg' && v % 1 && !frac, g2 = un === 'g' && v > 1000 && /kg \d+ g/.test(all);
      if (frac) { const n = Math.round(1 / s.step), m = Math.round(v / s.step), f = W3.fracH(v, n, 'kg'); if (!new RegExp(`${m} ?/ ?${n}`).test(all) && I.exact) return null; return { kind: 'read', eq: d => `${EQW('Mass')}${TK.EQ.op('=')}${d ? `<span class="eq-a">${f}</span>` : TK.EQ.a('?', d)}`, steps: [{ say: `Look from ${y('0')} to ${y('1 kg')}.`, D: D({ v, fr: 1 }) }, { say: `It is cut into ${o(n)} equal parts. Each part is <span class="dm-o">${W3.fracH(1 / n, n, 'kg')}</span>.`, D: D({ v, fr: 1, parts: n }) }, { say: `Count to the needle: ${g(`${m} part${m > 1 ? 's' : ''}`)}. The mass is <span class="dm-a">${f}</span>.` + SM.end(`${n} equal parts make 1 kg.`, `<b>${m}</b> of <b>${n}</b> parts is ${W3.fracH(v, n, 'kg')}.`), D: D({ v, fr: 1, parts: n, arc: [[0, v, GR]] }) }] }; }
      const g1 = kg ? Math.round((v % 1) * 1000) : v % 1000, R = kg || g2 ? `${kg ? Math.floor(v) : Math.floor(v / 1000)} kg ${g1} g` : U(v), sv = kg ? `${Math.round(sp * 1000)} g` : U(sp); if (!draw && !(kg || g2 ? hasN(g1) : hasN(v)) && (I.exact || /\d/.test(A))) return null;
      let ver = '', c = null; if (TF) { const m = /mass is (\d+)/.exec(Q); if (!m) return null; c = +m[1]; const ok = c === v; if (!okA(ok)) return null; ver = verdict(ok); }
      const X = (Q.match(/mass of the (\w+)|how heavy is the (\w+)/) || []).slice(1).find(Boolean), w = X ? `The mass of the ${X}` : 'The mass';
      if (draw) { S.push({ say: `Find ${y(U(v))}. It is between ${o(NN(lo))} and ${g(NN(hi))}.`, D: D({ mi, near: [lo, hi] }) }); S.push({ say: `There are ${mi} spaces from ${NN(lo)} to ${NN(hi)}. Each space is ${g(sv)}.`, D: D({ mi, near: [lo, hi], sp: [lo, hi] }) }); S.push({ say: `${NN(lo)} + ${NN(k * sp)} = ${NN(v)}. Draw the arrow at ${a(U(v))}.` + SM.end(k * 2 === mi ? `${NN(v)} is halfway between ${NN(lo)} and ${NN(hi)}.` : 'We count on in small spaces.', `The arrow points to <b>${U(v)}</b>.`), D: D({ mi, v, was: 0, arc: [[lo, v, GR]], ans: U(v) }) }); return { kind: 'draw', eq: () => `${EQW('Arrow at')}${TK.EQ.g(U(v))}`, steps: S }; }
      if (k) {
        S.push({ say: `Look at the needle. It is between ${o(NN(lo))} and ${g(NN(hi))}.`, D: D({ mi, v, near: [lo, hi] }) });
        S.push({ say: `Count the spaces from ${NN(lo)} to ${NN(hi)}: ${o(mi)}. ${kg ? `1 kg = 1,000 g. 1,000 ÷ ${mi} = ${NN(1000 / mi)}.` : `${NN(s.step)} ÷ ${mi} = ${NN(sp)}.`} Each space is ${g(sv)}.`, D: D({ mi, v, near: [lo, hi], sp: [lo, hi] }) });
        S.push({ say: `Start at ${NN(lo)}. Count on ${k} space${k > 1 ? 's' : ''}: ${kg ? `${g(`${g1} g`)}.` : `${NN(lo)} + ${NN(k * sp)} = ${a(NN(v))}.`} ${w} is ${a(R)}.${c != null && c !== v ? ` Not ${U(c)}.` : ''}${ver ? ` ${a(ver)}.` : ''}` + SM.end(`Each small space is ${sv}.`, `${w} is <b>${R}</b>.`), D: D({ mi, v, arc: [[lo, v, GR]], dots: [lo, k, sp], ans: R }) });
      } else {
        const L = []; for (let i = s.step; i <= v + 1e-9; i += s.step) L.push(NN(i)); S.push({ say: `Read the numbers. They go up in ${o(NN(s.step) + 's')}.`, D: D({ mi, v, near: [0, s.step] }) });
        S.push({ say: `Count to the needle: ${o(L.length > 3 ? `${L.slice(0, 2).join(', ')} ... ${L[L.length - 1]}` : L.join(', '))}.`, D: D({ mi, v, arc: [[0, v, OR]] }) }); S.push({ say: `The needle points to ${a(NN(v))}. ${w} is ${a(U(v))}.${g2 ? ` That is ${a(R)}.` : ''}${c != null && c !== v ? ` Not ${U(c)}.` : ''}${ver ? ` ${a(ver)}.` : ''}` + SM.end('The needle shows the mass.', `${w} is <b>${R}</b>.`), D: D({ mi, v, arc: [[0, v, OR]], ring: v, ans: R }) }); }
      return { kind: 'read', eq: d => ver ? `${EQW(/T|F/.test(ver) ? `It is ${U(c)}:` : `Is it ${U(c)}?`)}${TK.EQ.a(ver, d)}` : `${EQW('Mass')}${TK.EQ.op('=')}${TK.EQ.a(R, d)}`, steps: S };
    }
    // grams against kilograms: a dial of 1,000 g is 1 kg
    function pair() {
      const one = /(?:^| )1 kg = g ?$/.test(Q.replace(/\s+/g, ' ')) && !/says/.test(Q), M = [...Q.matchAll(/(\d+) (kg|g)\b/g)].slice(0, 2).map(m => ({ n: +m[1], u: m[2] })), D = x => Object.assign({ t: 'dial', max: 1000, step: 100, mi: 1, un: 'g', kg1: 1 }, x), first = { say: `This scale goes up to ${y('1,000 g')}. That is ${y('1 kg')}.`, D: D({ ring: 1000 }) };
      if (one) return { kind: 'g and kg', eq: d => `${TK.EQ.g('1 kg')}${TK.EQ.op('=')}${TK.EQ.a('1,000 g', d)}`, steps: [{ say: `Put ${y('1 kg')} on the scale.`, D: D({ v: 1000, was: 0, kg1: 0 }) }, { say: `Count in 100s: ${o('100, 200, 300 ... 1,000')}.`, D: D({ v: 1000, arc: [[0, 1000, OR]], kg1: 0 }) }, { say: `The needle points to 1,000. So 1 kg = ${a('1,000 g')}.` + SM.end('10 hundreds make 1,000.', '<b>1</b> kilogram is <b>1,000</b> grams.'), D: D({ v: 1000, arc: [[0, 1000, OR]], ans: '1,000 g' }) }] };
      if (M.length < 2 || M[0].u === M[1].u || !/write <|which is heavier|heavier than|heavier mass/.test(Q)) return undefined;
      const G = M.find(m => m.u === 'g'), K = M.find(m => m.u === 'kg'), sw = M[0] === G; if (G.n >= 1000 || K.n < 1) return null; const gt = `${NN(G.n)} g`, kt = `${K.n} kg`, r = sw ? `${gt} < ${kt}` : `${kt} > ${gt}`, wr = /write </.test(Q), S = [first]; let ver = ''; if (TF) { const ok = !sw; if (!okA(ok)) return null; ver = verdict(ok); } else if (/why/.test(Q)) ver = 'No'; if (wr && !all.includes(sw ? '<' : '>')) return null; if (!wr && !TF && !/why/.test(Q) && !all.includes(SM.lower(kt))) return null;
      S.push({ say: `Find ${o(gt)}. It does not reach 1 kg.`, D: D({ v: G.n, was: 0, arc: [[0, G.n, OR]] }) }); if (K.n > 1) S.push({ say: `${g(kt)} is ${K.n} of these full scales. That is much more.`, D: D({ v: G.n, arc: [[0, G.n, OR]], over: kt }) });
      S.push({ say: `So ${a(r)}. ${a(kt)} is heavier.${ver ? ` ${a(ver)}.` : ''}` + SM.end('1 kg is 1,000 g, so look at the unit first.', `<b>${kt}</b> is heavier than <b>${gt}</b>.`), D: D({ v: G.n, arc: [[0, G.n, OR]], over: K.n > 1 ? kt : null, ans: r }) });
      return { kind: 'g and kg', eq: d => ver ? `${EQW(/T|F/.test(ver) ? `${gt} is heavier:` : `Is ${gt} heavier?`)}${TK.EQ.a(ver, d)}` : wr ? `${TK.EQ.g(`${M[0].n} ${M[0].u}`)}${TK.EQ.a(sw ? '<' : '>', d)}${TK.EQ.g(`${M[1].n} ${M[1].u}`)}` : `${EQW('Heavier')}${TK.EQ.op(':')}${TK.EQ.a(kt, d)}`, steps: S };
    }

    function bal() {
      const L = s.L, R = s.R, B = x => Object.assign({ t: 'bal', L: [], R: [], d: 0 }, x), one = r => r.map(k => ({ k: k === 'leaf' && !/\bleaf\b/.test(Q) ? 'feather' : k })), W = n => ({ w: n });
      const cubes = z => z.length && z.every(k => k === 'cube'), KN = { leaf: 'feather' }, bx = (n, z) => { const w = n.replace(/^(big|small|the) /, '').replace(/^\d+ /, '').replace(/s$/, ''); if (/^\d* ?cubes?$/.test(n)) return Array.from({ length: +n.match(/^\d*/)[0] || z.length }, () => ({ k: 'cube' })); return KINDS.concat('book').includes(w) && !/^(big|small)/.test(n) ? Array.from({ length: +(/^\d+/.exec(n) || [1])[0] }, () => ({ k: w })) : w === 'feather' || w === 'spoon' ? [{ k: w }] : [{ box: n }]; };
      // n + 4 = 11: take the same off both sides
      if (L[0] === 'n' && L.length === 2) { const b = +L[1], c = +R[0], n = c - b; if (!(n > 0) || !hasN(n)) return null; const m = TF ? /says: "?n = (\d+)/.exec(Q) : null; let ver = ''; if (TF) { if (!m) return null; const ok = +m[1] === n; if (!okA(ok)) return null; ver = verdict(ok); } const nb = { n: 1 };
        return { kind: 'equation', eq: d => ver ? `${EQW(`n = ${m[1]}${/T|F/.test(ver) ? ':' : '?'}`)}${TK.EQ.a(ver, d)}` : `${EQW('n')}${TK.EQ.op('=')}${TK.EQ.a(n, d)}`, steps: [{ say: `The 2 sides are equal: ${y(`n + ${b}`)} and ${y(c)}.`, D: B({ L: [nb, W(b)], R: [W(c)] }) }, { say: `We want n alone. Take ${o(b)} off the left side.`, D: B({ L: [nb, { w: b, off: 1 }], R: [W(c)], d: 1 }) }, { say: `Take ${o(b)} off the right side too. Now it is level again.`, D: B({ L: [nb], R: [{ w: `${c} − ${b}` }], from: 1 }) }, { say: `n = ${c} − ${b} = ${a(n)}.${ver ? ` Not ${m[1]}. ${a(ver)}.` : ''}` + SM.end(`Check: ${n} + ${b} = ${c}.`, `<b>${c}</b> minus <b>${b}</b> is <b>${n}</b>.`), D: B({ L: [nb], R: [{ w: n, a: 1 }] }) }] }; }
      // add the weights
      if (/add the weights/.test(Q)) { const u = /\bkg\b/.test(Q) ? 'kg' : 'g', ex = Q.split('mass.')[1] || '', M = [...ex.replace(/\d+ \+.*$/, '').matchAll(new RegExp(`(\\d+) ${u}\\b`, 'g'))].map(m => +m[1]), t = M.reduce((x, z) => x + z, 0); if (M.length < 2 || M.length > 5 || !hasN(t)) return null; const K = one(L.slice(0, 1)), Wt = n => M.slice(0, n).map((w, i) => ({ w: `${w} ${u}`, c: CO3[i] })), S = [{ say: `The scale is ${y('level')}. The weights have the same mass as the object.`, D: B({ L: K, R: Wt(9) }) }]; let sum = M[0]; S.push({ say: `${M[0] > M[1] ? 'Start with the biggest weight' : 'Start with 1 weight'}: ${o(`${M[0]} ${u}`)}.`, D: B({ L: K, R: Wt(9), hi: 1, cap: `${M[0]}` }) });
        for (let i = 1; i < M.length; i++) { const l = i === M.length - 1, was = sum; sum += M[i]; S.push({ say: l ? `${was} + ${M[i]} = ${a(sum)}. The mass is ${a(`${sum} ${u}`)}.` + SM.end('The scale is level, so both sides are the same.', `The mass is <b>${sum} ${u}</b>.`) : `Add ${SM[['o', 'g', 'y', 'p'][i]](`${M[i]} ${u}`)}. ${was} + ${M[i]} = ${sum}.`, D: B({ L: K, R: Wt(9), hi: i + 1, cap: l ? null : M.slice(0, i + 1).join(' + ') + ` = ${sum}`, ans: l ? `${sum} ${u}` : null }) }); }
        return { kind: 'weights', eq: d => `${M.map(m => TK.EQ.g(m)).join(TK.EQ.op('+'))}${TK.EQ.op('=')}${TK.EQ.a(`${sum} ${u}`, d)}`, steps: S }; }
      // 2 things, each balanced with cubes
      let P = [...Q.matchAll(/(\w+) balances (\d+) cubes/g)].map(m => [m[1], +m[2]]); if (P.length < 2 && /heavier|lighter/.test(Q) && !/level/.test(Q)) P = [...all.matchAll(/(\w+)'s cubes: (\d+)/g)].map(m => [m[1], +m[2]]); if (P.length < 2) { const m = /(\w+) \((\d+) cubes is more than (\d+)/.exec(all), n = /a ?b (pencil|apple)(book|can)/.exec(Q); if (m && n) P = [[n[1], +m[3]], [n[2], +m[2]]]; }
      if (P.length === 2 && /heavier|lighter/.test(Q)) { const less = !/heavier/.test(Q), X = (P[0][1] > P[1][1]) !== less ? P[0] : P[1], w = less ? 'lighter' : 'heavier', dif = /how many more/.test(Q) ? Math.abs(P[0][1] - P[1][1]) : null, mn = Math.min(P[0][1], P[1][1]), mx = Math.max(P[0][1], P[1][1]); if (!new RegExp(`\\b${X[0]}\\b`).test(I.exact ? A : A.split('circle').pop()) || dif && !hasN(dif)) return null; const Rw = x => Object.assign({ t: 'rows', P }, x);
        return { kind: 'cubes', eq: d => `${EQW(cap(w))}${TK.EQ.op(':')}${TK.EQ.a(dif ? `${X[0]}, ${dif} more` : X[0], d)}`, steps: [{ say: `The ${P[0][0]} balances ${o(`${P[0][1]} cubes`)}.`, D: Rw({ n: 1, at: 0 }) }, { say: `The ${P[1][0]} balances ${g(`${P[1][1]} cubes`)}.`, D: Rw({ n: 2, at: 1 }) }, { say: `${less ? `${mn} is less than ${mx}` : `${mx} is more than ${mn}`}. The ${a(X[0])} is ${a(w)}.${dif ? ` ${mx} − ${mn} = ${a(dif)} more cubes.` : ''}` + SM.end('More cubes means more mass.', `The ${X[0]} is <b>${w}</b>.`), D: Rw({ n: 2, win: P.indexOf(X), dif: dif ? [mn, mx] : null }) }] }; }
      const thing = z => { const m = /\bthe (\w+) (?:balances|is|weighs)? ?cubes|mass of the (\w+)|put the (\w+)|^ ?(\w+) and \d+ cubes|(?:the )?(\w+) side is down|the (\w+) is heavier than \d|the (\w+)'s/.exec(Q + ' ' + z) || []; return m.slice(1).find(x => x && !/scale|cube|line|side/.test(x)); }, lab = SM.lower(s.lab || '').replace(/^(balance|scale): /, '');
      // a claim about a number of cubes, or a tilted scale with cubes
      if (cubes(R) && !cubes(L) && /mass \d+ cubes|ball \d+ cubes|bag is \d+ cubes|heavier than \d+ cubes/.test(Q)) { const n = +/(\d+) cubes/.exec(Q)[1], X = (/(?:mass of the|is the mass of the|^.*? the) (\w+)(?= (?:is|\d|side))/.exec(Q) || [])[1] || thing(all) || KN[L[0]] || L[0], hv = /heavier than \d/.test(Q), down = hv ? tot(L) > tot(R) : /heavier/.test(all) || /side is down/.test(Q); const ok = hv ? down : false; if (!okA(ok) || n !== R.length) return null; const ver = verdict(ok), CB = R.map((_, i) => ({ k: 'cube', n: i + 1 }));
        return { kind: 'claim', eq: d => `${EQW(/T|F/.test(ver) ? (hv ? `Heavier than ${n}:` : `It is ${n} cubes:`) : hv ? `Heavier than ${n}?` : `Is it ${n} cubes?`)}${TK.EQ.a(ver, d)}`, steps: [{ say: `Put the ${X} on the ${y('left')} side.`, D: B({ L: bx(X, L), d: -1 }) }, { say: `Put ${o(`${n} cubes`)} on the right side.`, D: B({ L: bx(X, L), R: CB, d: down ? -1 : 1, from: -1 }) }, { say: `The ${down ? X : 'cubes'} side is still down.`.replace(down ? '' : 'still ', '') + ` The ${X} is ${a(down ? 'heavier' : 'lighter')} than ${n} cubes. ${a(ver)}.` + SM.end('The heavier side goes down.', `The ${X} is <b>${down ? 'heavier' : 'lighter'}</b> than ${n} cubes.`), D: B({ L: bx(X, L), R: CB, d: down ? -1 : 1, win: down ? 0 : 1 }) }] }; }
      // how many cubes balance it
      if (cubes(R) && !cubes(L) && /count the cubes|how many cubes|balances cubes|is cubes|draw \d+ cubes/.test(Q) && !/find the scale|scale that/.test(Q)) { const n = R.length; if (!hasN(n)) return null; const X = thing(all) || KN[L[0]] || L[0], CB = R.map((_, i) => ({ k: 'cube', n: i + 1 })), dr = /draw \d+/.test(Q);
        return { kind: 'cubes', eq: d => `${EQW(cap(X))}${TK.EQ.op('=')}${dr ? TK.EQ.g(`${n} cubes`) : TK.EQ.a(`${n} cube${n > 1 ? 's' : ''}`, d)}`, steps: [{ say: `Put the ${X} on 1 side. That side goes ${y('down')}.`, D: B({ L: bx(X, L), d: -1, from: 0 }) }, { say: `Add cubes to the other side, 1 at a time: ${o(n > 5 ? `1, 2, 3 ... ${n}` : Array.from({ length: n }, (_, i) => i + 1).join(", "))}. Stop when it is ${o('level')}.`, D: B({ L: bx(X, L), R: CB, add: 1, from: -1 }) }, { say: `It is level. The ${X} has the same mass as ${a(`${n} cube${n > 1 ? 's' : ''}`)}.` + SM.end('Level means both sides are the same.', `The ${X} is <b>${n} cube${n > 1 ? 's' : ''}</b>.`), D: B({ L: bx(X, L), R: CB, ans: `${n} cube${n > 1 ? 's' : ''}` }) }] }; }
      const d = Math.sign(tot(R) - tot(L));
      // find the scale that is balanced, or that shows a mass of some cubes
      { const fb = /(?:find|circle) the scale that is balanced/.test(Q), mc = /circle all the scales that show a mass of (\d+) cubes/.exec(Q); if (fb || mc) { const lv = !d, n = R.filter(k => k === 'cube').length; if (mc && n !== +mc[1]) return null; const X = KN[L[0]] || L[0], r = lv ? 'Yes' : 'No';
        return { kind: 'balanced', eq: x => `${EQW('Balanced?')}${TK.EQ.a(r, x)}`, steps: [{ say: 'Look at this scale. ' + (mc ? `Count the cubes: ${o(n)}. Is one side ${y('down')}?` : `Is one side ${y('down')}?`), D: B({ L: one(L), R: one(R), d, from: 0 }) }, lv ? { say: `No side is down. Both sides are at the ${o('same height')}.`, D: B({ L: one(L), R: one(R), lv: 1 }) } : { say: `Yes. The ${d < 0 ? X : 'cube'} side is ${o('down')}.`, D: B({ L: one(L), R: one(R), d, from: d, win: d < 0 ? 0 : 1 }) },
          { say: lv ? (mc ? `It is balanced. So the ${X} has a mass of ${a(`${n} cubes`)}. Circle a scale like this.` : `It is level, so it is ${a('balanced')}. Circle a scale like this.`) : `So this scale is ${a('not balanced')}. ${mc ? `It does not show a mass of ${n} cubes. Circle the level ones.` : 'Find the one that is level.'}`, D: lv ? B({ L: one(L), R: one(R), lv: 1, win: 2 }) : B({ L: one(L), R: one(R), d, from: d, win: d < 0 ? 0 : 1 }) }].map((q, i) => i < 2 ? q : Object.assign(q, { say: q.say + SM.end('Balanced means both sides have the same mass.', lv ? 'Level means <b>balanced</b>.' : 'One side down means <b>not balanced</b>.') })) }; } }
      // level: the same
      if (/the same (not|mass)|scale level\?|\bthe same\b.*the same/.test(Q)) { if (d || !/the same|yes/.test(all)) return null; const r = /level\?/.test(Q) ? 'Yes' : 'the same'; return { kind: 'level', eq: x => `${EQW(/level\?/.test(Q) ? 'Level?' : 'The mass is')}${TK.EQ.a(r, x)}`, steps: [{ say: `Look at the 2 sides. Is a side ${y('down')}?`, D: B({ L: one(L), R: one(R) }) }, { say: 'No. Both sides are at the same height. The scale is ' + o('level') + '.', D: B({ L: one(L), R: one(R), lv: 1 }) }, { say: r === 'Yes' ? `${a('Yes')}. The scale is level.` + SM.end('Both sides are the same height.', 'Level means <b>the same</b>.') : `The 2 sides have ${a('the same')} mass.` + SM.end('Level means no side is heavier.', 'Level means <b>the same</b>.'), D: B({ L: one(L), R: one(R), lv: 1, win: 2 }) }] }; }
      if (/how many cubes balance/.test(lab) || !d || /find the scale|scale that|needs more|takes away|harder to lift|draw/.test(Q)) return null;
      // which is heavier, which is lighter, the word that fits, a claim
      const less = /lighter|which one is light|circle the light/.test(Q) && !/heavier (one|object|lighter than)/.test(Q) && !/is heavier/.test(Q) || /circle all.*lighter/.test(Q) && false, wq = /the (\w+) is (?:heavier lighter )?than the (\w+)/.exec(Q); let N = null, m = null;
      const HL = d < 0 ? 0 : 1, claim = /says:? "?the (\w+) is heavier/.exec(Q);
      if ((m = /^([\w ]+?) and ([\w ]+)$/.exec(lab)) && !/heav/.test(lab)) N = [m[1], m[2]];
      const nmA = (/(?:^|the |circle the |circle |it is the |is the )(?:bucket of |bottle of )?([a-z]+)(?=[ .;(“"]*(?:$|\.|\(|“|"|;| side| of | \())/.exec(I.exact ? A.trim().replace(/ of (water|apples)/, '') : (A.match(/circle (?:the )?[a-z]+\.?(?: say|$)/) || [''])[0].replace(/ say$/, '')) || [])[1], opt = /(?:heavier|lighter|heavier object|lighter object|one|object)\. (?:explain why\. )?([a-z]+?)(?: i know| *$)/.exec(Q);
      const side = X => less ? 1 - HL : HL; let win = null;
      if (wq) { const w = /heavier/.test(A.split('.').pop() || A) || /^\s*heavier/.test(A) ? 'heavier' : 'lighter'; const X = wq[1], Z1 = wq[2]; N = []; N[w === 'heavier' ? HL : 1 - HL] = X; N[w === 'heavier' ? 1 - HL : HL] = Z1; return which(N, w, X, Z1); }
      if (claim) { const X = claim[1], ok = N ? N[HL] === X : new RegExp(`${X} (side )?(is |goes |went )?(down|the heav)`).test(all) && !/false|no\b/.test(all); if (!TF || !okA(ok)) return null; const oth = N ? N[1 - N.indexOf(X)] : (/the (\w+) (?:side|is heavier)/.exec(all.replace(new RegExp(X, 'g'), '')) || [])[1] || null; const NM = []; NM[ok ? HL : 1 - HL] = X; NM[ok ? 1 - HL : HL] = oth; const p = which(NM, ok ? 'heavier' : 'lighter', X, oth, verdict(ok)); if (!p) return null; const vd = verdict(ok); p.eq = x => `${EQW(/T|F/.test(vd) ? `The ${X} is heavier:` : `Is the ${X} heavier?`)}${TK.EQ.a(vd, x)}`; p.kind = 'claim'; p.vd = vd; return p; }
      const w = less ? 'lighter' : 'heavier', at = side(); if (N) { if (nmA && !N[at].includes(nmA) && !A.includes(N[at])) return null; return which(N, w, N[at], null); }
      if (!nmA || /^(it|one|object|scale)$/.test(nmA)) return null; N = []; N[at] = nmA; if (opt) { const r = opt[1].replace(nmA, ''); if (r && r !== opt[1]) N[1 - at] = r; } if (N[1 - at] == null) { const k = (at ? L : R)[0]; if (k === nmA) return null; N[1 - at] = null; } return which(N, w, nmA, null);

      function which(NM, w, X, Z1, vd) {
        const ltr = n => /^[a-d]$/.test(n || '') ? n.toUpperCase() : n; NM = NM.map(ltr); X = ltr(X); Z1 = ltr(Z1);
        const mk = i => { const z = i ? R : L; return NM[i] ? bx(NM[i], z) : one(z.slice(0, 1)); }, Ls = mk(0), Rs = mk(1), hv = NM[HL], lt = NM[1 - HL], w1 = X === NM[HL] ? HL : 1 - HL, th = n => /^(\d|[A-D]$)/.test(n) ? n : `the ${n}`, pl = /s$/.test(X) && /^\d/.test(X);
        return { kind: 'compare', eq: x => Z1 && wq ? `${EQW(`${cap(X)} is`)}${TK.EQ.a(w, x)}` : `${EQW(cap(w))}${TK.EQ.op(':')}${TK.EQ.a(X, x)}`, steps: [{ say: `The scale is empty. It is ${y('level')}.`, D: B({}) }, { say: `Put 1 thing on each side. ${hv ? `${/^\d/.test(hv) ? `The side with ${hv}` : `The ${hv} side`} goes` : 'One side goes'} ${o('down')}.`, D: B({ L: Ls, R: Rs, d, from: 0 }) },
          { say: `${w === 'heavier' ? 'Down means heavier.' : 'Up means lighter.'} ${cap(th(X))} ${pl ? 'are' : 'is'} ${a(w)}${Z1 ? ` than the ${Z1}` : ''}.${vd ? ` ${a(vd)}.` : ''}` + SM.end('The heavier side goes down. The lighter side goes up.', `${cap(th(X))} ${pl ? 'are' : 'is'} <b>${w}</b>.`), D: B({ L: Ls, R: Rs, d, win: w1 }) }] };
      }
    }
  }
  const tx = (t, x, yy, fs, c, an, dt) => `<text x="${x.toFixed(1)}" y="${(yy + 1).toFixed(1)}" font-size="${fs.toFixed(1)}" font-weight="800" fill="${c || INK}" text-anchor="${an || 'middle'}" dominant-baseline="middle"${dt || ''}>${esc(t)}</text>`, fit = (t, w, m) => Math.max(15, Math.min(m, w / (String(t).length * 0.57 + 0.3)));
  const pill = (t, x, yy, fs, dt) => { const w = String(t).length * fs * 0.58 + 30; return `<g${dt || ''}><rect x="${x - w / 2}" y="${yy - fs * 0.72}" width="${w}" height="${fs * 1.44}" rx="9" fill="#fff" stroke="${BL}" stroke-width="4"/>${tx(t, x, yy, fs, BL)}</g>`; };
  const DCX = 300, DCY = 282, DR = 262, TH = (Z, v) => Math.PI * (1 + v / Z.max), DP = (Z, v, r) => [DCX + r * Math.cos(TH(Z, v)), DCY + r * Math.sin(TH(Z, v))];
  function drawDm(ctx, Z) {
    let g = '', HH = 320; const P = (v, r) => DP(Z, v, r);
    if (Z.t === 'dial') {
      g += `<path d="M${DCX - DR - 14} ${DCY + 22}V${DCY}A${DR + 14} ${DR + 14} 0 0 1 ${DCX + DR + 14} ${DCY}V${DCY + 22}Z" fill="#fff" stroke="${INK}" stroke-width="5"/>`;
      if (Z.sp) { const [p, q] = Z.sp, st = (q - p) / Z.mi; for (let i = 0; i < Z.mi; i++) { const a1 = P(p + i * st, DR), a2 = P(p + (i + 1) * st, DR), b2 = P(p + (i + 1) * st, DR - 34), b1 = P(p + i * st, DR - 34); g += `<path data-sp="${i}" d="M${a1}A${DR} ${DR} 0 0 1 ${a2}L${b2}L${b1}Z" fill="${i % 2 ? '#ffe9d3' : '#ffd8b5'}" stroke="${OR}" stroke-width="2"/>`; } }
      if (Z.parts) for (let i = 0; i < Z.parts; i++) { const a1 = P(i / Z.parts, DR), a2 = P((i + 1) / Z.parts, DR), b2 = P((i + 1) / Z.parts, DR - 60), b1 = P(i / Z.parts, DR - 60), on = Z.arc && (i + 1) / Z.parts <= Z.arc[0][1] + 1e-9, t = P((i + 0.5) / Z.parts, DR - 30); g += `<g data-sp="${i}"><path d="M${a1}A${DR} ${DR} 0 0 1 ${a2}L${b2}A${DR - 60} ${DR - 60} 0 0 0 ${b1}Z" fill="${on ? '#cdeedb' : i % 2 ? '#ffe9d3' : '#ffd8b5'}" stroke="${on ? GR : OR}" stroke-width="3"/>${tx(String(i + 1), t[0], t[1], 28)}</g>`; }
      if (Z.arc && !Z.fr) Z.arc.forEach(([p, q, c], i) => { const a1 = P(p, DR - 8), a2 = P(q, DR - 8); g += `<path data-arc="${i}" d="M${a1}A${DR - 8} ${DR - 8} 0 0 1 ${a2}" fill="none" stroke="${c}" stroke-width="16"/>`; });
      let nums = ''; const n = Math.round(Z.max / Z.step * Z.mi), lw = DR * Math.PI / (Z.max / Z.step);
      for (let k = 0; k <= n; k++) { const v = k * Z.step / Z.mi, mj = k % Z.mi === 0, a1 = P(v, DR), a2 = P(v, DR - (mj ? 30 : 18)); g += `<line x1="${a1[0]}" y1="${a1[1]}" x2="${a2[0]}" y2="${a2[1]}" stroke="${INK}" stroke-width="${mj ? 5 : 2.5}"/>`;
        if (mj && (!Z.fr || v === 0 || v === Z.max) && (lw > 34 || (k / Z.mi) % 2 === 0)) { const t = Z.fr && v ? '1 kg' : NN(v), nf = Math.min(28, lw / (t.length * 0.5 + 0.3)), co = Math.cos(TH(Z, v)), c = P(v, DR - (Z.fr ? 72 : 40) - Math.abs(co) * (t.length * nf * 0.29 + 4) - Math.abs(Math.sin(TH(Z, v))) * 16), i = Z.near ? Z.near.findIndex(z => Math.abs(z - v) < 1e-9) : -1, rg = Z.ring != null && Math.abs(Z.ring - v) < 1e-9, cx = c[0]; if (i >= 0 || rg) nums += `<rect data-nr="1" x="${cx - t.length * nf * 0.27 - 6}" y="${c[1] - 17}" width="${t.length * nf * 0.54 + 12}" height="33" rx="9" fill="${rg ? '#dbe8fb' : i ? '#cdeedb' : '#ffd8b5'}" stroke="${rg ? BL : i ? GR : OR}" stroke-width="4"/>`; nums += tx(t, cx, c[1], nf, INK, 'middle', i >= 0 || rg ? '' : ' stroke="#fff" stroke-width="7" paint-order="stroke"'); } }
      if (Z.dots) for (let i = 1; i <= Z.dots[1]; i++) { const c = P(Z.dots[0] + i * Z.dots[2], DR - 8); g += `<circle data-dot="${i}" cx="${c[0]}" cy="${c[1]}" r="9" fill="${GR}" stroke="#fff" stroke-width="3"/>`; }
      if (Z.v != null) { const e = P(Z.v, DR - 32); g += `<g data-nd="1"><line x1="${DCX}" y1="${DCY}" x2="${e[0]}" y2="${e[1]}" stroke="#d92d20" stroke-width="9" stroke-linecap="round"/></g>`; } g += `<circle cx="${DCX}" cy="${DCY}" r="17" fill="${INK}"/>` + nums;
      if (Z.kg1) g += tx('= 1 kg', 584, DCY + 44, 25, GR, 'end'); if (Z.over) g += `<g data-ov="1">${tx(`${Z.over} is off this scale`, 16, DCY + 44, 25, GR, 'start')}</g>`;
      if (Z.ans) g += pill(Z.ans, DCX, DCY - (Z.ans.length > 9 ? 62 : 78), Z.ans.length > 9 ? 27 : 34, ' data-ans="1"'); HH = Z.kg1 || Z.over ? 342 : 310;
    } else if (Z.t === 'rows') {
      const mx = Math.max(Z.P[0][1], Z.P[1][1]), u = Math.min(64, 420 / mx); HH = 270; Z.P.slice(0, Z.n).forEach((p, i) => { const yy = 30 + i * 128, w = Z.win === i; g += `<g data-rw="${i}">${thingSVG({ box: p[0] }, 74, yy + 80, 126, w)}`; g += tx('=', 158, yy + 40, 40); for (let k = 0; k < p[1]; k++) g += `<g data-c${i}="1"><rect x="${180 + k * u}" y="${yy + 40 - u / 2}" width="${u}" height="${u}" rx="4" fill="${i ? '#cdeedb' : '#ffd8b5'}" stroke="${i ? GR : OR}" stroke-width="3"/>${tx(String(k + 1), 180 + (k + 0.5) * u, yy + 40, Math.min(28, u * 0.55))}</g>`; g += '</g>'; });
      if (Z.dif) { const i = Z.P[0][1] > Z.P[1][1] ? 0 : 1, yy = 30 + i * 128 + 40; g += `<rect data-df="1" x="${180 + Z.dif[0] * u - 3}" y="${yy - u / 2 - 6}" width="${(Z.dif[1] - Z.dif[0]) * u + 6}" height="${u + 12}" rx="6" fill="none" stroke="${BL}" stroke-width="7"/>`; }
    } else {
      const a = Z.d * 0.17, cx = 300, cy = 66, arm = 176, PX = i => i ? cx + arm : cx - arm, PY = i => cy + (i ? 1 : -1) * arm * Math.sin(a);
      g += `<path d="M${cx - 34} 296L${cx} ${cy}L${cx + 34} 296Z" fill="#e4e9ef" stroke="${INK}" stroke-width="4"/><rect x="${cx - 76}" y="292" width="152" height="18" rx="6" fill="${INK}"/>`;
      g += `<g data-beam="1"><line x1="${PX(0)}" y1="${PY(0)}" x2="${PX(1)}" y2="${PY(1)}" stroke="${INK}" stroke-width="12" stroke-linecap="round"/></g><circle cx="${cx}" cy="${cy}" r="13" fill="#f2b705" stroke="${INK}" stroke-width="4"/>`; if (Z.lv) g += `<line data-lv="1" x1="20" y1="${PY(0) + 160}" x2="580" y2="${PY(1) + 160}" stroke="${GR}" stroke-width="6" stroke-dasharray="12 8"/>`;
      [Z.L, Z.R].forEach((z, i) => { const x = PX(i), py = PY(i) + 160, w = Z.win === i || Z.win === 2, n = z.length, cb = z.every(q => q.k === 'cube'), wt = z.some(q => q.w != null || q.n === 1 && !q.k);
        g += `<g data-side="${i}"><path d="M${x} ${PY(i)}L${x - 104} ${py}M${x} ${PY(i)}L${x + 104} ${py}" stroke="#7b8896" stroke-width="4" fill="none"/><path d="M${x - 112} ${py}h224q-20 30 -112 30q-92 0 -112 -30z" fill="${w ? '#bcd5f8' : '#cfd8e3'}" stroke="${w ? BL : INK}" stroke-width="${w ? 7 : 4}"/>`;
        z.forEach((q, j) => { const per = cb ? (n > 4 ? Math.ceil(n / 2) : n) : wt ? (n > 3 ? Math.ceil(n / 2) : n) : n, sz = cb ? Math.min(46, 170 / per) : wt ? Math.min(n === 1 && !q.n ? 124 : 82, 186 / per) : Math.min(86, 180 / per), rw = Math.floor(j / per), inR = Math.min(per, n - rw * per), X1 = x + (j % per - (inR - 1) / 2) * sz, hS = cb ? sz : wt ? (n > 3 ? 46 : 62) : 86, Y1 = py - rw * hS; g += `<g data-t="${i}:${j}"${q.off ? ' data-off="1" opacity=".35"' : ''}>`;
          if (cb) g += `<rect x="${X1 - sz / 2}" y="${Y1 - sz}" width="${sz}" height="${sz}" rx="4" fill="#ffd8b5" stroke="${OR}" stroke-width="3"/>${q.n ? tx(String(q.n), X1, Y1 - sz / 2, sz * 0.58) : ''}`;
          else if (q.w != null || q.n) { const c = q.a ? ['#dbe8fb', BL] : q.n ? ['#e6d9fb', '#7b4fd1'] : { o: ['#ffd8b5', OR], g: ['#cdeedb', GR], y: ['#fde68a', '#d4a514'], p: ['#e6d9fb', '#7b4fd1'] }[q.c || 'o'], on = Z.hi ? j < Z.hi : true, t = q.n ? 'n' : String(q.w); g += `<rect x="${X1 - sz / 2 + 2}" y="${Y1 - hS + 2}" width="${sz - 4}" height="${hS - 3}" rx="7" fill="${on ? c[0] : '#fff'}" stroke="${c[1]}" stroke-width="${j === Z.hi - 1 ? 7 : 4}"/>${tx(t, X1, Y1 - hS / 2, fit(t, sz - 8, 34))}`; }
          else g += thingSVG(q, X1, Y1, sz + (q.box ? 60 : 0), w);
          g += '</g>'; }); g += '</g>'; });
      if (Z.cap) g += `<g data-ans="1">${tx(Z.cap, 300, 20, 30, INK)}</g>`; if (Z.ans) g += pill(Z.ans, 300, 26, 32, ' data-ans="1"'); HH = 314;
    }
    ctx.v.box.innerHTML = `<svg viewBox="0 0 600 ${HH}" xmlns="${NS}" role="img" aria-label="Scale">${g}</svg>`; size(ctx, 600, HH);
  }
  function thingSVG(q, x, y, sz, win) {
    if (q.k) return PIC(q.k, x - sz / 2, y - sz, sz); const t = cap(q.box), ws = t.split(' '), two = t.length > 9 && ws.length > 1, w = Math.min(sz, 146), L = two ? [ws.slice(0, -1).join(' '), ws[ws.length - 1]] : [t], fs = Math.min(...L.map(l => fit(l, w - 6, 28)));
    return `<rect x="${x - w / 2}" y="${y - 76}" width="${w}" height="74" rx="10" fill="#fde68a" stroke="${win ? BL : '#b8860b'}" stroke-width="${win ? 6 : 4}"/>${L.map((l, i) => tx(l, x, y - 39 + (i - (L.length - 1) / 2) * fs * 1.1, fs)).join('')}`;
  }
  // the needle turns, the spaces come one by one, a pan sinks, cubes drop in one at a time
  function moveDm(Z) {
    return (q, svg) => {
      const A = t => [...svg.querySelectorAll(t)], tilt = (a0, a1, ms, wi) => { const o = 176 * Math.sin(a0 * 0.17) - 176 * Math.sin(a1 * 0.17); A('[data-side]').forEach((e, i) => q.to(e, [{ transform: `translate(0px,${(i ? 1 : -1) * o}px)` }, { transform: 'translate(0px,0px)' }], { ms, with: wi || i > 0 })); A('[data-beam]').forEach(e => { e.style.transformOrigin = '300px 66px'; e.style.transformBox = 'view-box'; q.to(e, [{ transform: `rotate(${Math.atan(Math.sin(a0 * 0.17)) * 180 / Math.PI - Math.atan(Math.sin(a1 * 0.17)) * 180 / Math.PI}deg)` }, { transform: 'rotate(0deg)' }], { ms, with: true }); }); };
      if (Z.t === 'dial') {
        if (Z.sp) return q.appear(A('[data-sp]'), { gap: 380 }); if (Z.parts && !Z.arc) return q.appear(A('[data-sp]'), { gap: 450 }); if (Z.parts) return q.light(A('[data-sp]').filter((_, i) => (i + 1) / Z.parts <= Z.v + 1e-9));
        if (Z.was != null) { const n = svg.querySelector('[data-nd]'); n.style.transformOrigin = `${DCX}px ${DCY}px`; n.style.transformBox = 'view-box'; q.to(n, [{ transform: `rotate(${(Z.was - Z.v) / Z.max * 180}deg)` }, { transform: 'rotate(0deg)' }], { ms: 1400 }); if (Z.arc) q.draw(A('[data-arc]').slice(-1), { ms: 700 }); return q.fade(A('[data-ans]')); }
        if (Z.dots) return q.appear(A('[data-dot]'), { gap: 450 }).fade(A('[data-ans]')); if (Z.ans) return q.fade(A('[data-ans]')); if (Z.over) return q.fade(A('[data-ov]')); if (Z.arc) return q.draw(A('[data-arc]'), { ms: 1600 }); return q.appear(A('[data-nr]'), { gap: 400 });
      }
      if (Z.t === 'rows') return Z.at != null ? q.fade(A(`[data-rw="${Z.at}"]`), { ms: 400 }).appear(A(`[data-c${Z.at}]`), { gap: 300 }) : Z.dif ? q.draw(A('[data-df]'), { ms: 900 }) : q.light(A(`[data-rw="${Z.win}"]`));
      if (Z.add) { q.appear(A('[data-side="1"] [data-t]'), { gap: 520 }); tilt(-1, 0, 900); return q; }
      if (Z.from != null) { q.appear(A(Z.from === -1 ? '[data-side="1"] [data-t]' : '[data-t]'), { gap: 350 }); if (Z.from !== Z.d) tilt(Z.from, Z.d, 1100); return q; }
      if (Z.d && Z.win == null && A('[data-off]').length) { q.move(A('[data-off]'), { dy: 60, ms: 700 }); tilt(0, Z.d, 900); return q; }
      if (Z.lv) return Z.win == null ? q.draw(A('[data-lv]'), { ms: 900 }) : q.light(A('[data-side]')); if (Z.win != null) return q.light(A(`[data-side="${Z.win}"]`)); if (Z.ans || Z.cap) return q.fade(A('[data-ans]')); if (Z.L.length) return q.fade(A('[data-t]')); return q.fade(A('[data-side]'));
    };
  }
  function demo(ctx, Pb) {
    if (!ctx.start || !SM) return null; const s = JSON.parse(ctx.start); let p = null; try { p = planOf(s, SM.info(Pb)); } catch (e) { p = null; }
    return p && SM.demo(ctx, { kind: p.kind, eq: p.eq, steps: p.steps.map(x => ({ say: x.say, run: S => { S.dm = x.D; }, mo: moveDm(x.D) })) });
  }
  const def = {
    demo,
    key: 'scale', aliases: ['balance'], title: 'Scale', icon: '⚖️', place: 'tab', kit: 'Dial', headH: 0, winId: 'p-scale',
    winW: (ctx, AW) => Math.min(AW * 0.55, 720),
    init(cfg, ctx) {
      const early = /^(PK|K)/.test(String(ctx.grade || '')), bal = ctx.key === 'balance' || cfg.mode === 'balance' || (cfg.mode == null && early);
      const max = num(cfg.max) > 0 ? num(cfg.max) : 10, step = num(cfg.step) > 0 ? num(cfg.step) : (max > 20 ? max / 10 : 1);
      const L = (Array.isArray(cfg.left) ? cfg.left : []).map(String).slice(0, 10), R = (Array.isArray(cfg.right) ? cfg.right : []).map(String).slice(0, 10);
      if (bal && !L.length && !R.length && cfg.left == null) { L.push('teddy'); R.push('ball'); }
      const vq = isQ(cfg.value), v0 = vq ? cfg.answer : cfg.value, v1 = clamp(num(v0) || (v0 == null ? 4 : 0), 0, max);
      // from: a sum of 2 masses (450 g + 300 g): the needle starts at the first mass, the sum (value) is the answer, a "?"
      // until the last step or Show answer (tool audit 18 Dec: the dial opened on 750 g)
      let f = num(cfg.from, NaN);
      // no from: the problem's own sum when it makes the value ("450 g + 300 g =" and value 750)
      if (!Number.isFinite(f) && !bal && !vq && cfg.value != null) { try { const ex = TK.probExpr(String(TK.textOf(TK.probEl()) || '').replace(/(\d)\s*(kg|g|lb|oz)\b/g, '$1'));
        if (ex && ex.op === '+' && ex.a > 0 && ex.b > 0 && Math.abs(ex.a + ex.b - v1) < 1e-9) f = ex.a; } catch (e) { /* no problem on screen */ } }
      const add = !bal && Number.isFinite(f) && f > 0 && f < v1 ? f : null;
      // hq: the reading is a "?" (value "?", hide, hideAnswer, or a dial with no set-up: read the dial first)
      // the words say it is level: the thing weighs that many cubes (a cup and 6 cubes stood tilted)
      let wt = null; if (bal && L.length === 1 && L[0] !== 'cube' && R.length && R.every(k => k === 'cube')) { try { const q = String(TK.textOf(TK.probEl()) || '').toLowerCase(); if (/level|balances|is balanced|count the cubes|mass of the \w+ is \d+ cubes|how many cubes|is\s+cubes/.test(q) && !/side is down|find the scale|circle the scale/.test(q)) wt = { [L[0]]: R.length }; } catch (e) { /* no problem on screen */ } }
      return { bal, wt, max, step, minor: clamp(int(cfg.minor, 2), 1, 16), unit: cfg.unit != null ? String(cfg.unit) : 'lb', v: add != null ? add : v1, add, ans: add != null ? v1 : null, L, R,
        side: 0, hq: vq || !!cfg.hide || cfg.value == null || add != null, lab: cfg.label ? String(cfg.label) : '', rev: {} };
    },
    fix(ctx) { const s = ctx.s; if (s.side !== 1) s.side = 0; if (s.ans == null) { s.ans = null; s.add = null; } },
    // readings: the balance's result (a "?"); the dial's reading only while it is a "?" (else it is on the − / +)
    read(ctx) {
      const s = ctx.s; if (s.bal) return [{ k: 'r', label: 'Which is heavier?', val: res(s) }];
      if (s.ans != null) return [{ k: 'v', label: `${W3.nice(s.add)}${s.unit ? ' ' + s.unit : ''} + ${W3.nice(fix3(s.ans - s.add))}${s.unit ? ' ' + s.unit : ''} =`, val: sumTxt(s), html: `<span style="color:var(--dm-blue)">${esc(sumTxt(s))}</span>`, big: true }];
      return s.hq && !ctx.shown('v') ? [{ k: 'v', label: 'The scale shows', val: rdg(s), html: (Number.isInteger(s.v) || s.step !== 1 ? esc(W3.nice(fix3(s.v))) : W3.fracH(s.v, s.minor)) + (s.unit ? ' ' + esc(s.unit) : ''), big: true }] : [];
    },
    controls(ctx) {
      const s = ctx.s;
      const mode = { t: 'seg', k: 'mode', label: 'Dial or balance', val: s.bal ? 'b' : 'd', opt: true, opts: [['d', 'Dial'], ['b', 'Balance']], pick: m => { if ((m === 'b') === s.bal) return false; s.bal = m === 'b'; s.rev = {}; } };
      if (s.bal) {
        const a = s.side ? s.R : s.L;
        return [
          { t: 'seg', k: 'side', label: 'Put things on', val: s.side, opts: [[0, 'Left'], [1, 'Right']], pick: v => { s.side = +v; } },
          { t: 'btn', k: 'take', label: `Take one off the ${s.side ? 'right' : 'left'}`, html: 'Take one off', ic: 'minus', dis: !a.length, why: 'That pan is empty', run: () => { a.pop(); } },
          mode,
          { t: 'btn', k: 'clear', label: 'Clear both pans', ic: 'trash', opt: true, dis: !s.L.length && !s.R.length, why: 'The pans are empty', run: () => { s.L = []; s.R = []; } },
        ];
      }
      const hid = s.hq && !ctx.shown('v'), u = sub(s), sts = STEPS.filter(v => okStep(s.max, v)), si = sts.indexOf(s.step);
      const setMax = m => { s.max = m; if (!okStep(m, s.step)) s.step = bestStep(m); s.v = Math.min(snapV(s, s.v), m); };
      return [
        { t: 'step', k: 'v', label: 'The needle', val: s.v, html: hid ? '?' : esc(rdg(s)), min: 0, max: s.max,
          inc: () => { if (s.v >= s.max) return false; s.v = fix3(Math.min(s.max, s.v + u)); }, dec: () => { if (s.v <= 0) return false; s.v = fix3(Math.max(0, s.v - u)); } },
        mode,
        { t: 'step', k: 'max', label: 'Up to', val: s.max, html: esc(W3.nice(s.max)), min: 1, max: 10000, opt: true,
          inc: () => { const m = MAXES.find(x => x > s.max); if (!m) return false; setMax(m); },
          dec: () => { const m = MAXES.filter(x => x < s.max).pop(); if (!m) return false; setMax(m); } },
        { t: 'step', k: 'step', label: 'A number every', val: s.step, html: esc(W3.nice(s.step)), min: 0, max: 1e5, opt: true,
          inc: () => { const v = si >= 0 ? sts[si + 1] : sts.find(x => x > s.step); if (!v) { ctx.toast('That is the biggest step for this dial'); return false; } s.step = v; },
          dec: () => { const v = si >= 0 ? sts[si - 1] : sts.filter(x => x < s.step).pop(); if (!v) { ctx.toast('Up to 20 numbers on the dial'); return false; } s.step = v; } },
        { t: 'step', k: 'minor', label: 'Marks between numbers', val: s.minor - 1, min: 0, max: 15, opt: true,
          inc: () => { if (s.minor >= 16) return false; s.minor++; }, dec: () => { if (s.minor <= 1) return false; s.minor--; s.v = snapV(s, s.v); } },
        { t: 'seg', k: 'unit', label: 'The unit', val: s.unit, opt: true, opts: UNITS, pick: v => { if (v === s.unit) return false; s.unit = v; } },
        { t: 'btn', k: 'hq', label: hid ? 'Show the reading' : 'Hide the reading (?)', ic: hid ? 'eye' : 'eyeoff', opt: true, run: () => { if (hid) s.rev.v = true; else { s.hq = true; s.rev.v = false; s.all = false; } } },
      ];
    },
    // what the model shows (tools_touch_test): the dial's numbers and its reading when it is not a "?"; the balance: how
    // many things on each pan, the result once shown
    shows(ctx) {
      const s = ctx.s, out = [];
      if (s.bal) { out.push(String(s.L.length), String(s.R.length)); if (ctx.shown('r')) out.push(res(s)); return out; }
      for (let v = 0; v <= s.max + 1e-9; v += s.step) out.push(W3.nice(fix3(v)));
      if (!s.hq || ctx.shown('v')) out.push(rdg(s));
      return out;
    },
    // the reading is the problem's answer: it becomes a "?" (the needle stays where it is)
    // with 2 given masses that make it (450 + 300 = 750), the needle starts at the first one (from)
    hideAnswer(cfg, A) {
      const v = num(cfg.value, NaN); if (cfg.mode === 'balance' || !Number.isFinite(v) || !A.hit(v)) return cfg;
      cfg.hide = true; const g = A.gives || [];
      const i = g.length > 3 ? -1 : g.findIndex((a, j) => a > 0 && a < v && g.some((b, k) => k !== j && b > 0 && Math.abs(a + b - v) < 1e-9));
      if (i >= 0 && cfg.from == null) cfg.from = g[i];
      return cfg;
    },
    // the problem's sum (450 g + 300 g =): start at the first mass, the sum is the answer
    fromSum(cfg, ex) {
      if (cfg.mode === 'balance' || !ex || ex.op !== '+' || !(ex.a > 0) || !(ex.b > 0) || cfg.from != null) return null;
      const v = num(cfg.value, NaN); if (Number.isFinite(v) && Math.abs(ex.a + ex.b - v) > 1e-9) return null;
      return Object.assign({}, cfg, { value: ex.a + ex.b, from: ex.a, hide: true });
    },
    // Show steps (Tim, 4 Dec): Dial: what the numbers and the small marks are worth, then the count up to the needle (one
    // jump of a number a step, then one small mark a step, a few a step when there are many), each lit, with the reading
    // so far; the last step lights the needle. Balance: each pan lit, then the side that goes down
    steps(ctx) {
      const s = ctx.s;
      if (s.bal) {
        const d = diff(s), P = i => `[data-pan="${i}"] .sc-pan`;
        return [{ say: `Left: ${W3.plural(s.L.length, 'thing')}.`, hi: P(0), run: null },
          { say: `Right: ${W3.plural(s.R.length, 'thing')}.`, hi: P(1), run: null },
          { say: d === 0 ? 'The beam is level. They balance.' : `The ${d > 0 ? 'right' : 'left'} side goes down. ${res(s)}.`, hi: d === 0 ? [P(0), P(1), '.sc-beam'] : P(d > 0 ? 1 : 0), run: S => { S.rev.r = true; } }];
      }
      const un = s.unit ? ' ' + s.unit : '', u = sub(s), N = v => W3.nice(fix3(v)), MK = k => `[data-mark="${k}"] circle`, TI = k => `[data-tick="${k}"]`;
      if (s.ans != null) {
        const a = s.add, b = fix3(s.ans - s.add);
        return [{ say: `The needle starts at ${N(a)}${un}.`, hi: '[data-needle] .sc-needle', run: S => { S.v = S.add; } },
          { say: `Put on ${N(b)}${un} more. The needle turns on.`, hi: '[data-needle] .sc-needle', run: S => { S.v = S.ans; } },
          { say: `${N(a)} + ${N(b)} = ${N(s.ans)}${un}. The needle points to ${N(s.ans)}${un}.`, hi: '[data-needle] .sc-needle', run: S => { S.v = S.ans; S.rev.v = true; } }];
      }
      const out = [{ say: `The numbers go up in ${N(s.step)}s.`, hi: [MK(0), MK(s.minor)], run: null }];
      if (s.minor > 1) { const t = []; for (let k = 1; k < s.minor; k++) t.push(TI(k)); out.push({ say: `Each small mark is ${N(u)}${un}.`, hi: t, run: null }); }
      const kv = Math.round(s.v / u), big = Math.floor(kv / s.minor), small = kv - big * s.minor;
      const pb = Math.max(1, Math.ceil(big / 4)), ps = Math.max(1, Math.ceil(small / 3));
      let at = 0;
      for (let j = 0; j < big; j += pb) { const n = Math.min(pb, big - j), was = at; at = (j + n) * s.minor; out.push({ say: j ? `${N(was * u)} + ${N(n * s.step)} = ${N(at * u)}${un}.` : `${N(at * u)}${un}.`, hi: MK(at), run: null }); }
      for (let j = 0; j < small; j += ps) { const n = Math.min(ps, small - j), was = at; at += n; const t = []; for (let k = was + 1; k <= at; k++) t.push(TI(k)); out.push({ say: at - n ? `${N(was * u)} + ${N(n * u)} = ${N(at * u)}${un}.` : `${N(at * u)}${un}.`, hi: t, run: null }); }
      out.push({ say: `The needle points to ${rdg(s)}.`, hi: '[data-needle] .sc-needle', run: S => { S.rev.v = true; } });
      return out;
    },
    summary: ctx => { const s = ctx.s; return { mode: s.bal ? 'balance' : 'dial', value: s.v, max: s.max, step: s.step, minor: s.minor, unit: s.unit, left: s.L.slice(), right: s.R.slice(), result: s.bal ? res(s) : null, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    geoB(s) {
      const d = diff(s), a = clamp(d * 4, -16, 16) * Math.PI / 180, cx = WB / 2, cy = 150, arm = 290;
      return { a, L: [cx - arm * Math.cos(a), cy - arm * Math.sin(a)], R: [cx + arm * Math.cos(a), cy + arm * Math.sin(a)], cx, cy };
    },
    panXY(s, side, i) { const G = this.geoB(s), [x, y] = side ? G.R : G.L, n = (side ? s.R : s.L).length, sz = n > 6 ? 48 : 66, c = n > 6 ? 5 : 3; return [x - Math.min(n, c) * sz / 2 + (i % c) * sz, y + 128 - sz - Math.floor(i / c) * (sz - (n > 6 ? 4 : 12)), sz]; },
    trayXY: i => [70 + i * 108, 580],
    drawBal(ctx) {
      const s = ctx.s, sel = ctx.sel || {}, G = this.geoB(s);
      let g = `<path class="sc-stand" d="M${G.cx - 60} 470 L${G.cx} ${G.cy} L${G.cx + 60} 470 Z"/><rect class="sc-base" x="${G.cx - 130}" y="464" width="260" height="22" rx="8"/>`;
      g += `<line class="sc-beam" x1="${G.L[0]}" y1="${G.L[1]}" x2="${G.R[0]}" y2="${G.R[1]}"/><circle class="sc-pin" cx="${G.cx}" cy="${G.cy}" r="12"/>`;
      [0, 1].forEach(side => {
        const [x, y] = side ? G.R : G.L, list = side ? s.R : s.L, c = s.col['pan' + side];
        g += `<path class="sc-str" d="M${x} ${y} L${x - 112} ${y + 128} M${x} ${y} L${x + 112} ${y + 128}"/>`;
        g += `<g data-pan="${side}"><path class="sc-pan${sel.pan === side ? ' hi' : ''}" d="M${x - 136} ${y + 128} h272 q-20 40 -136 40 q-116 0 -136 -40z"${c ? ` style="fill:${c}"` : ''}/><rect class="w3-hit" x="${x - 140}" y="${y - 40}" width="280" height="210"/>`;
        list.forEach((k, i) => { const [px, py, sz] = this.panXY(s, side, i); g += `<g data-it="${side}:${i}">${PIC(k, px, py, sz, s.lab)}</g>`; });
        g += '</g>';
      });
      g += `<rect class="sc-tray" x="14" y="530" width="872" height="100" rx="16"/>`;
      KINDS.forEach((k, i) => { const [x, y] = this.trayXY(i); g += `<g data-tray="${k}"><rect class="w3-hit${sel.tray === k ? ' sel' : ''}" x="${x - 48}" y="${y - 46}" width="96" height="92" rx="12"/>${W3.pic(k, KC(k), x - 34, y - 34, 68)}</g>`; });
      return { g, H: 640 };
    },
    drawDial(ctx) {
      const s = ctx.s, sel = ctx.sel || {}, n = Math.round(s.max / sub(s));
      let g = `<rect class="sc-body" x="${CX - 250}" y="16" width="500" height="512" rx="40"/><rect class="sc-plate" x="${CX - 170}" y="30" width="340" height="24" rx="8"/><circle class="sc-dial" cx="${CX}" cy="${CY}" r="${R0 + 14}"/>`;
      for (let k = 0; k <= n; k++) {
        const v = k * sub(s), a = ang(s, v), maj = k % s.minor === 0, r1 = R0 - (maj ? 30 : 16);
        g += `<line class="sc-tick" data-tick="${k}" x1="${CX + R0 * Math.cos(a)}" y1="${CY + R0 * Math.sin(a)}" x2="${CX + r1 * Math.cos(a)}" y2="${CY + r1 * Math.sin(a)}" stroke-width="${maj ? 4 : 2.2}"/>`;
        if (maj) { const x = CX + (R0 - 60) * Math.cos(a), y = CY + (R0 - 60) * Math.sin(a); g += `<g data-mark="${k}"><circle class="w3-hit${sel.mark === k ? ' sel' : ''}" cx="${x}" cy="${y}" r="28"/><text class="sc-num" x="${x}" y="${y + 1}" font-size="${String(W3.nice(v)).length > 3 ? 22 : 26}" text-anchor="middle" dominant-baseline="middle">${esc(W3.nice(v))}</text></g>`; }
      }
      const a = ang(s, s.v), c = s.col.needle, tx = CX + (R0 - 22) * Math.cos(a), ty = CY + (R0 - 22) * Math.sin(a);
      g += `<text class="w3-mut" x="${CX}" y="${CY + 96}" font-size="28" text-anchor="middle" dominant-baseline="middle">${esc(s.unit || '')}</text>`;
      g += `<g data-needle="1"><line class="sc-needle" x1="${CX}" y1="${CY}" x2="${tx}" y2="${ty}"${c ? ` style="stroke:${c}"` : ''}/><circle class="w3-hit" cx="${tx}" cy="${ty}" r="34"/><circle class="w3-grip${sel.needle ? ' hi' : ''}" cx="${tx}" cy="${ty}" r="16"/><circle class="sc-pin" cx="${CX}" cy="${CY}" r="12"/></g>`;
      return { g, H: 540 };
    },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return drawDm(ctx, ctx.s.dm);
      const { s, v } = ctx, d = s.bal ? this.drawBal(ctx) : this.drawDial(ctx);
      v.box.innerHTML = `<svg viewBox="0 0 ${s.bal ? WB : WD} ${d.H}" xmlns="${NS}" role="img" aria-label="${s.bal ? 'Balance' : 'Dial scale'}">${d.g}</svg>`;
      size(ctx, s.bal ? WB : WD, d.H);
    },
    put(ctx, side, k) { const a = side ? ctx.s.R : ctx.s.L; if (a.length >= 10) { ctx.toast('Up to 10 things on a pan'); return false; } a.push(k); },
    turnTo(ctx, p) { const s = ctx.s; let a = Math.atan2(p[1] - CY, p[0] - CX) * 180 / Math.PI, t = (a + 225) % 360; if (t < 0) t += 360; if (t > 300) t = 0; t = Math.min(t, 270); s.v = Math.round(t / 270 * s.max / sub(s)) * sub(s); },
    parts: '[data-pan], [data-tray], [data-needle], [data-mark]',
    partLabel: (ctx, el) => el.dataset.pan ? (el.dataset.pan === '1' ? 'The right pan' : 'The left pan') : el.dataset.tray ? 'A ' + el.dataset.tray : el.dataset.needle ? 'The needle' : 'Mark ' + W3.nice(el.dataset.mark * sub(ctx.s)),
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-pan], .wyt [data-needle]'); return !g ? null : g.dataset.pan ? 'pan' + g.dataset.pan : 'needle'; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^(pan[01]|needle)$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): Dial: a numbered mark points the needle there. Balance: a thing in the tray goes on the
    // picked pan; a thing on a pan comes off; a pan is picked (Put things on Left | Right)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const c = sel => el.closest && el.closest(sel), it = c('[data-it]'), pan = c('[data-pan]'), tr = c('[data-tray]'), mk = c('[data-mark]');
      if (s.bal) {
        if (tr) { const k = tr.dataset.tray; ctx.sel = { pan: s.side }; return ctx.act(() => this.put(ctx, s.side, k)); }
        if (it) { const [sd, i] = it.dataset.it.split(':').map(Number); return ctx.act(() => { (sd ? s.R : s.L).splice(i, 1); }); }
        if (pan) { s.side = +pan.dataset.pan; ctx.sel = { pan: s.side }; return ctx.draw(); }
        return;
      }
      if (mk) { const v = fix3(+mk.dataset.mark * sub(s)); ctx.sel = { mark: +mk.dataset.mark }; return ctx.act(() => { if (s.v === v) return false; s.v = v; }); }
    },
    mount(ctx) {
      // the dial: the needle follows the finger; the balance: things are dragged from the tray / between pans (a ghost)
      W3.live(ctx, {
        grab: el => !ctx.s.bal && el.closest && el.closest('[data-needle]') ? { n: 1 } : null,
        move: (ref, p) => { this.turnTo(ctx, p); ctx.sel = { needle: true }; },
        end: () => { ctx.sel = null; }, noTap: true,
      });
      W1.gestures(ctx, {
        grab: el => { if (!ctx.s.bal) return null; const t = el.closest && el.closest('[data-tray]'); if (t) return { k: t.dataset.tray }; const it = el.closest && el.closest('[data-it]'); if (!it) return null; const [sd, i] = it.dataset.it.split(':').map(Number); return { from: sd, i, k: (sd ? ctx.s.R : ctx.s.L)[i] }; },
        over: (ref, p) => p[1] > 520 ? (ref.from != null ? { text: 'Take it off', go: true } : null) : { text: `Put it on the ${p[0] > WB / 2 ? 'right' : 'left'}`, go: true },
        drop: (ref, p) => {
          if (p[1] > 520) { if (ref.from == null) return ctx.draw(); return ctx.act(() => { (ref.from ? ctx.s.R : ctx.s.L).splice(ref.i, 1); }); }
          const to = p[0] > WB / 2 ? 1 : 0; if (ref.from === to) return ctx.draw();
          ctx.act(() => { if (ref.from != null) (ref.from ? ctx.s.R : ctx.s.L).splice(ref.i, 1); return this.put(ctx, to, ref.k); });
        },
        noRing: () => true,
      });
    },
    needleC(ctx) { const s = ctx.s, a = ang(s, s.v); return P2S(ctx, CX + (R0 - 22) * Math.cos(a), CY + (R0 - 22) * Math.sin(a)); },
    trayC(ctx, i) { return P2S(ctx, ...this.trayXY(i)); },
    panC(ctx, side) { const G = this.geoB(ctx.s), [x, y] = side ? G.R : G.L; return P2S(ctx, x, y + 140); },
    markC(ctx, k) { const s = ctx.s, a = ang(s, k * sub(s)); return P2S(ctx, CX + (R0 - 60) * Math.cos(a), CY + (R0 - 60) * Math.sin(a)); },
    help: [
      { demo: 'drag', say: 'Dial: drag the red needle. Balance: drag a thing onto a pan.', show: ctx => ctx.s.bal ? { pts: [def.trayC(ctx, 1), def.panC(ctx, 0)] } : { pts: [def.needleC(ctx), def.markC(ctx, ctx.s.minor * 3)] } },
      { demo: 'tap', say: 'Dial: tap a number to point the needle there. Balance: tap a thing in the tray to put it on a pan.', show: ctx => ({ tap: true, pts: [ctx.s.bal ? def.trayC(ctx, 2) : def.markC(ctx, ctx.s.minor)] }) },
      { demo: 'step', say: 'Use − and + under the picture to move the needle one mark.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="v"][data-cd="1"]') || elC(ctx, '[data-cc="side"]')] }) },
      { demo: 'tap', say: 'Dial or Balance is behind the gear.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
      { demo: 'field', say: 'Tap the ? to check your answer.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Dial: count what each small mark is worth before reading the needle; hide the reading (behind the gear) and ask first.',
      'Balance: "Which is heavier? How do you know?" The heavier side goes down.',
      'Balance: put cubes on the other pan until it balances to measure with cubes.'],
    coach: [{ at: ctx => { const p = ctx.s.bal ? def.trayC(ctx, 1) : def.needleC(ctx); return p && { left: p[0] - 36, top: p[1] - 36, right: p[0] + 36, bottom: p[1] + 36, width: 72, height: 72 }; }, say: 'Drag this to weigh.', side: 'right' }, HELPBTN],
    res, tot,
  };
  TK.define(def);
})();
