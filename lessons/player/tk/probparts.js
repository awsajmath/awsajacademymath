/* Problems no tool had steps for, read again as small sums a tool can already teach (Tim, 23 Dec: "no errors, bugs,
   omissions or gaps"). "Circle all that make 13. 9 + 4, 7 + 5" becomes the parts 9 + 4 and 7 + 5, each worked through in
   the tool, and the last step says if it fits ("Yes. It makes 13."). tk.js (partsOf) asks for these only when the tool's own
   demo has no plan, and shows them only when the tool's words have every number of the part and its answer.
   A rule: (Q) -> [part] or null. Q = { W the words, X the words with the picture's own numbers spaced out, K the answer key }.
   A part: { x its name, t the small problem's text, n its numbers, v its answers, a the answer text, lead, fin (closing line),
   set: set-ups to try first, only: no other set-up fits } */
(function () {
  'use strict';
  const N = '(?:\\d+ \\d+/\\d+|\\d+/\\d+|\\d{1,3}(?:,\\d{3})+(?:\\.\\d+)?|\\d+(?:\\.\\d+)?)', X = N + '(?:\\s*[+−×÷]\\s*' + N + ')+';
  const re = (s, f) => new RegExp(s, f), all = (t, s) => [...String(t).matchAll(re(s, 'g'))];
  const num = t => { const s = String(t).replace(/,/g, '').trim(), m = s.match(/^(?:(\d+) )?(\d+)\/(\d+)$/); return m ? (+m[1] || 0) + m[2] / m[3] : parseFloat(s); };
  const nums = t => (String(t).match(re(N, 'g')) || []).map(num), same = (a, b) => Math.abs(a - b) < 1e-9;
  const val = t => { const q = String(t).match(re(N + '|[+−×÷]', 'g')) || [], x = [num(q[0])]; for (let i = 1; i < q.length; i += 2) { const b = num(q[i + 1]); if (q[i] === '×') x[x.length - 1] *= b; else if (q[i] === '÷') x[x.length - 1] /= b; else x.push(q[i] === '+' ? b : -b); } return x.reduce((a, b) => a + b, 0); };
  const txt = v => Number.isInteger(v) ? v.toLocaleString('en-US') : String(+v.toFixed(6)), b = x => `<b>${x}</b>`;
  // a sum with its answer open
  const sum = (x, fin, o) => { const v = val(x); return Object.assign({ x, t: x + ' =', n: nums(x), v: [v], a: /\//.test(x) ? frac(x) : txt(v), lead: 'Work out.', fin }, o); };
  // a sum of fractions worked out exactly, over the parts' common size: 1/2 − 3/16 is 5/16
  const gcd = (a, c) => c ? gcd(c, a % c) : a;
  const frac = x => { const q = String(x).match(re(N + '|[+−×÷]', 'g')) || [], F = t => { const m = t.match(/^(?:(\d+) )?(\d+)\/(\d+)$/); return m ? [(+m[1] || 0) * m[3] + +m[2], +m[3]] : [+t, 1]; }; let [n, d] = F(q[0]);
    for (let i = 1; i < q.length; i += 2) { const [p, r] = F(q[i + 1]); if (q[i] === '×') { n *= p; d *= r; } else if (q[i] === '÷') { n *= r; d *= p; } else { const D = d * r / gcd(d, r); n = n * D / d + (q[i] === '+' ? 1 : -1) * p * D / r; d = D; } } return d === 1 ? String(n) : `${n}/${d}`; };
  // a missing part: 27 + ? = 30
  const miss = (a, t, fin) => ({ x: `${txt(a)} + ? = ${txt(t)}`, t: `${txt(a)} + ? = ${txt(t)}`, n: [a, t], v: [+(t - a).toFixed(6)], a: txt(+(t - a).toFixed(6)), lead: 'Find the missing part.', fin });
  const uniq = L => L.filter((x, i) => L.indexOf(x) === i), few = L => L && L.length && L.length <= 8 && L.every(Boolean) ? L.filter((o, i) => L.findIndex(p => p.x === o.x) === i) : null;
  // the choices on the page: every sum with no answer after it
  const opts = Q => { const f = t => uniq(all(t, '(?<![\\d/.,])(?<![+−×÷(=]\\s?)(' + X + ')(?![\\d/]|[,.]\\d|\\s*[=+−×÷)])').map(m => m[1])); const a = f(Q.W), c = f(Q.X); return c.length > a.length ? c : a; };
  // is x's ones (or tens) part 10 or more (+), or too small (−)?
  const cross = (x, p) => { const n = nums(x), d = v => Math.floor(v / p) % 10; if (/[×÷]/.test(x) || n.length !== 2 || !n.every(Number.isInteger)) return null; const add = /\+/.test(x), lo = n.map(v => v % p), k = p > 1 && (add ? lo[0] + lo[1] >= p : lo[0] < lo[1]) ? 1 : 0;   /* the 1 carried or taken by the place before */
    return { plus: add, a: d(n[0]), b: d(n[1]), yes: add ? d(n[0]) + d(n[1]) + k > 9 : d(n[0]) - k < d(n[1]) }; };

  const CNT = ['tenframe', 'dotcards', 'fingers', 'dice', 'countmat', 'counters', 'objects', 'rekenrek'];
  // a picture of n things to count
  const show = (v, fin) => ({ x: String(v), t: 'How many?', n: [], v: [v], a: String(v), lead: 'Count.', fin, set: [{ n: v }, { a: v, op: 'show' }, { tens: Math.floor(v / 10), ones: v % 10 }] });
  // is a/b the same as c/d? (cut each part if d is a multiple of b, else the two side by side)
  const eqv = (a, c, n, d) => { const v = a * d / c, ok = a * d === c * n, F = `${a}/${c}`, G = `${n}/${d}`, fin = ok ? `${b('Yes.')} ${G} is equal to ${F}.` : `${b('No.')} ${G} is not equal to ${F}.`;
    return Number.isInteger(v) ? { x: `${F} = ?/${d}`, t: `${F} = ?/${d}`, n: [a / c], v: [v / d], a: `${v}/${d}`, lead: 'Find the equal fraction.', fin } : { x: `${F}, ${G}`, t: `Compare ${F} and ${G}.`, n: [a / c, n / d], v: [], a: `${F} ${a / c < n / d ? '<' : '>'} ${G}`, lead: '', fin }; };

  // a sum with a number over 20 in the words (then 9 − 6 and 4 − 3 are only its digits)
  const opts0 = W => all(W, X).some(m => /[+−]/.test(m[0]) && Math.max(...nums(m[0])) > 20);
  // "sixty-one" is 61
  const TENS = { twenty: 20, thirty: 30, forty: 40, fifty: 50, sixty: 60, seventy: 70, eighty: 80, ninety: 90 }, ONES = { one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9 };
  const wordNum = t => t.replace(re('\\b(' + Object.keys(TENS).join('|') + ')(?:-(' + Object.keys(ONES).join('|') + '))?\\b', 'g'), (m, x, y) => TENS[x] + (ONES[y] || 0));

  // a rule whose parts are read by the counting tools from the part's own words only (counters.js slideEl), never from the whole slide
  const pw = f => Q => { const L = f(Q); if (L) L.forEach(o => { if (o) o.pw = 1; }); return L; };
  const RULES = [
    // "Look at the ones. Circle the additions that need an exchange." / "Circle all that cross a 10."
    Q => {
      if (!/exchange|cross a 10/i.test(Q.W) || /missing digit/i.test(Q.W)) return null; let o = opts(Q); if (o.some(x => Math.max(...nums(x)) > 99)) o = o.filter(x => Math.max(...nums(x)) > 9); if (o.length < 2) return null;
      const two = /across a 100|where is the exchange/i.test(Q.W + Q.X);
      return o.map(x => { const c = cross(x, 1), t = cross(x, 10); if (!c) return null;
        const say = c.plus ? `Ones: ${c.a} + ${c.b} = ${b(c.a + c.b)}.` : `Ones: ${c.a} − ${c.b}.`, k = (c.yes ? 1 : 0) + (t && t.yes ? 1 : 0);
        return sum(x, /2 exchanges/i.test(Q.W) ? `${b(k)} ${k === 1 ? 'exchange' : 'exchanges'}.` : two ? (c.yes ? `${say} The exchange is across a ${b(10)}.` : `The exchange is across a ${b(100)}.`) : `${say} ${c.yes ? 'It needs an exchange.' : 'No exchange.'}`); });
    },
    // "Circle all that make 13." "Which is equal to 93?" "Which is NOT a bond to 100?"
    Q => {
      const m = Q.W.match(re('\\b(?:makes?|equals?|equal to|same as|bonds? to|answer of|total of|ways to make)\\s+(?:the number\\s+)?(' + N + ')(?!\\s*[+−×÷/%]|[,.]?\\d)', 'i')); if (!m) return null;
      const T = num(m[1]), o = opts(Q).filter(x => x !== m[1]); if (o.length < 2) return null;
      return o.map(x => { const ok = same(val(x), T); return sum(x, ok ? `${b('Yes.')} It makes ${b(m[1])}.` : `${b('No.')} It does not make ${b(m[1])}.`); });
    },
    // "45 = 30 + 15 True False", “9 × 0 = 9.” Yes No
    Q => {
      if (!/\bTrue\b|\bYes\b|\bright\b|\bcorrect\b|mistake/i.test(Q.W)) return null;
      const L = all(Q.W, '(?<![\\d/.,])(?<![+−×÷(=]\\s?)(?:(' + N + ')\\s*=\\s*(' + X + ')|(' + X + ')\\s*=\\s*(' + N + '))(?![\\d/]|[,.]\\d|\\s*[+−×÷)=])').map(m => ({ x: m[2] || m[3], r: m[1] || m[4] }));
      if (!L.length) return null; const claim = !/True/.test(Q.W), k = Q.K.match(/^\W*(Yes|True|No|False)\b/i);
      if (L.length === 1 && k && same(val(L[0].x), num(L[0].r)) !== /yes|true/i.test(k[1])) return null;      // "the volume is 10 + 2 + 3 = 15": a true sum, a wrong idea
      return L.map(o => { const v = val(o.x), ok = same(v, num(o.r)); return sum(o.x, `So ${o.x} = ${o.r} is ${b(ok ? (claim ? 'right' : 'true') : claim ? 'not right' : 'false')}.`, { claim: 1 }); });
    },
    // "9² = 81 True False"
    Q => { if (!/True|Yes/.test(Q.W)) { const S = uniq(all(Q.W, '(?<![\\d.,]|[+−×÷] ?)(\\d+)² ?=(?! ?\\d+(?![\\d²]))').map(m => +m[1])), K = nums(Q.K); return S.length && S.every(a => K.includes(a * a)) ? S.map(a => sum(`${a} × ${a}`, `${a}² means ${a} × ${a}. So ${a}² = ${b(a * a)}.`)) : null; }
      const L = all(Q.W, '(?<![\\d.,]|[+−×÷] ?)(\\d+)²\\s*=\\s*(\\d+)(?![\\d²]|[,.]\\d)'); return L.length ? L.map(m => sum(`${m[1]} × ${m[1]}`, `${m[1]}² means ${m[1]} × ${m[1]}. So ${m[1]}² = ${m[2]} is ${b(m[1] * m[1] === +m[2] ? 'true' : 'false')}.`)) : null; },
    // "Write the next 10. 27 →"
    Q => { if (!/next 10\b/i.test(Q.W)) return null; const L = all(Q.W, '(\\d+)\\s*→').map(m => +m[1]); return L.map(a => { const t = (Math.floor(a / 10) + 1) * 10; return miss(a, t, `The next 10 after ${b(a)} is ${b(t)}.`); }); },
    // "47 = 4 tens and _ ones. 47 = 3 tens and _ ones"
    Q => { const L = all(Q.W, '(?<!\\d)(\\d{2}) = (\\d) tens and (?:one\\b|ones\\b)').map(m => [+m[1], +m[2]]); if (!L.length) return null;
      return L.map(([t, k]) => miss(k * 10, t, `${b(t)} = ${b(k)} tens and ${b(t - k * 10)} ${t - k * 10 === 1 ? 'one' : 'ones'}.`)); },
    // "47 = 30 + _", "0.25 = 0.1 + _"
    Q => { if (/[△□○]/.test(Q.W)) return null; const L = all(Q.W, '(?<![\\d−×÷] ?|\\d\\.)(\\d[\\d,.]*\\d|\\d) = (\\d[\\d,.]*\\d|\\d) ?\\+(?! ?[\\d.]+(?:\\s*$|\\s*[^=\\s\\d.]))').map(m => [num(m[1]), num(m[2])]).filter(([t, a]) => a < t && nums(Q.K).some(k => same(k, +(t - a).toFixed(6)))); return L.length ? L.map(([t, a]) => miss(a, t)) : null; },
    // "Write the two parts. 0.73 = _ + _" (the key's own two parts)
    Q => { const m = Q.K.match(re('^(' + N + ') = (' + N + ') \\+ (' + N + ')(?!\\s*[+\\d])')); return m && re(m[1].replace('.', '\\.') + '\\s*=\\s*\\+').test(Q.W) ? [miss(num(m[2]), num(m[1]), `One way: ${m[1]} = ${b(m[2])} + ${b(m[3])}.`)] : null; },
    // the table "Amount, Half, Fourth": the key "8: half 4, fourth 2", "9: 3"
    Q => { if (!/table/i.test(Q.W) || !/half|third|fourth/i.test(Q.W)) return null; const P = all(Q.K, '(?<!\\d)(\\d+): (?:half )?(\\d+)(?:, fourth (\\d+))?'); if (!P.length) return null; const third = /a third/i.test(Q.W), out = [];
      P.forEach(m => { if (third) out.push(sum(`${m[1]} ÷ 3`, `A third of ${b(m[1])} is ${b(m[2])}.`)); else { out.push(sum(`${m[1]} ÷ 2`, `Half of ${b(m[1])} is ${b(m[2])}.`)); if (m[3]) out.push(sum(`${m[1]} ÷ 4`, `A fourth of ${b(m[1])} is ${b(m[3])}.`)); } }); return out; },
    // "Circle all the numbers that divide by 8 exactly / divisible by 5"
    Q => { const m = Q.W.match(/divi(?:de|sible) by (\d+)(?: exactly)?\.?\s+([\d, ]+)$/i); if (!m) return null; const d = +m[1];
      return nums(m[2]).map(a => { const q = Math.floor(a / d), r = a % d; return Object.assign(sum(`${a} ÷ ${d}`, r ? `${b('No.')} There ${r === 1 ? 'is' : 'are'} ${b(r)} left over.` : `${b('Yes.')} ${a} divides by ${d} exactly.`), r ? { v: [q, r], a: `${q} r ${r}` } : {}); }); },
    // "Write 4/6 = _/12"-like pairs with Yes or No: "× 3 and × 4. No."
    Q => { if (!/equivalent to (\d+\/\d+)/i.test(Q.W)) return null; const m = Q.W.match(/equivalent to (\d+)\/(\d+)\s*\.?(.*)$/i), F = all(m[3], '(\\d+)/(\\d+)').filter(f => f[1] !== m[1] || f[2] !== m[2]); if (F.length < 2) return null;
      return F.map(f => eqv(+m[1], +m[2], +f[1], +f[2])); },
    // one sum in the words with a lot round it: "Find 16 + 24 + 35 + 12. Find a 10 in the ones."
    Q => { const m = Q.W.match(re('\\b(?:Find|Work out|Add|Subtract|Multiply|Divide)\\b[^.\\d]*(' + X + ')(?![\\d/]|[,.]\\d|\\s*[+−×÷(])')); if (!m) return null; const v = val(m[1]), k = nums(Q.K); return k.length && !k.some(a => same(a, v)) ? null : [sum(m[1])]; },
    // the numbers go up by 100: 45,320 · 45,420 · _ · _
    Q => { const m = Q.W.match(re('go up by (' + N + ')', 'i')); if (!m || /True|False/.test(Q.W)) return null; const d = num(m[1]), W = nums(Q.W.slice(m.index + m[0].length)), K = nums(Q.K); const L = [];
      if (K.length) { K.forEach(k => { const f = +(k - d).toFixed(6); if (W.includes(f) || K.includes(f)) L.push(sum(`${txt(f)} + ${txt(d)}`, `The next number is ${b(txt(k))}.`)); }); return L; }
      const at = W.findIndex((x, i) => i && !same(x - W[i - 1], d)); return at > 0 ? [sum(`${txt(W[at - 1])} + ${txt(d)}`, `The next number is ${b(txt(W[at - 1] + d))}, not ${txt(W[at])}.`)] : null; },
    // "Add 100 to each number. Circle all the numbers where the thousands digit changes. 3,950 5,450"
    Q => { const m = Q.W.match(/add (\d+) to each number.*where the thousands digit changes\.\s*([\d, ]+)$/i); if (!m) return null; return nums(m[2]).map(a => { const v = a + +m[1], ok = Math.floor(v / 1000) !== Math.floor(a / 1000); return sum(`${txt(a)} + ${m[1]}`, ok ? `${b('Yes.')} The thousands digit changes.` : `${b('No.')} The thousands digit stays the same.`); }); },
    // order of operations: "(8 + 4) × 3 =", "6 + 4 × 5 = 50 True False", one sum at a time
    Q => { const m = Q.W.match(re('(?:value\\.|out\\.|says: “)\\s*([(\\[{]*\\d[\\d\\s+−×÷()\\[\\]{}]*[\\d)\\]}])\\s*(?:=\\s*(\\d[\\d,]*)?|Answer|\\()', 'i')); if (!m || !/[+−×÷].*[+−×÷]/.test(m[1])) return null;
      let t = m[1].replace(/[\[{]/g, '(').replace(/[\]}]/g, ')').replace(/\s+/g, ' '); const L = []; let guard = 0;
      while (/[+−×÷]/.test(t) && guard++ < 6) { const f = t.match(/(?<![\d ×÷] ?)(\d+) ([×÷]) (\d+)|(?<=\()(\d+) ([+−]) (\d+)(?=\))/) || t.match(/(\d+) ([×÷]) (\d+)/); const in1 = t.match(/\(([^()]*)\)/); let x = null;
        if (in1) { const g = in1[1]; x = (g.match(/\d+ ?[×÷] ?\d+/) || g.match(/\d+ ?[+−] ?\d+/) || [])[0]; } else x = (t.match(/\d+ ?[×÷] ?\d+/) || t.match(/\d+ ?[+−] ?\d+/) || [])[0]; void f; if (!x) return null;
        const v = val(x); if (!Number.isInteger(v) || v < 0) return null; L.push(x.replace(/ ?([+−×÷]) ?/, ' $1 ')); t = t.replace(x, String(v)).replace(/\((\d+)\)/g, '$1'); }
      const V = +t; if (!Number.isFinite(V) || L.length < 2) return null; const k = nums(Q.K); if (k.length && !k.includes(V)) return null;
      return L.map((x, i) => sum(x, i < L.length - 1 ? '' : `So ${m[1].trim()} = ${b(txt(V))}.${m[2] && num(m[2]) !== V ? ` ${b('False.')} It is not ${m[2]}.` : ''}`)); },
    // 3 or 4 two-digit numbers: one more number at a time
    Q => { const m = Q.W.match(/\b(?:Find|says|Work out)\b[^\d]*(\d+(?: \+ \d+){2,3})(?! ?[+\d])/); if (!m) return null; const n = m[1].split(' + ').map(Number), L = []; let a = n[0]; if (/^\W*(?:No|False)\b/i.test(Q.K) && Q.W.includes(`${m[1]} = ${n.reduce((p, q) => p + q, 0)}`)) return null;   /* a true sum, a wrong idea */ for (let i = 1; i < n.length; i++) { L.push(sum(`${a} + ${n[i]}`, i < n.length - 1 ? `Next, add ${b(n[i + 1])}.` : `So ${m[1]} = ${b(a + n[i])}.`, { whole: 1 })); a += n[i]; } return L; },
    // "Solve 2s + 2 = 10."
    Q => { const m = Q.W.match(/(\d+)([a-z]) \+ (\d+) = (\d+)/); if (!m || !/solve/i.test(Q.W)) return null; const [k, l, c, t] = [+m[1], m[2], +m[3], +m[4]], u = t - c; if (u % k) return null; return [sum(`${t} − ${c}`, `Take away the ${c} extra. So ${k}${l} = ${b(u)}.`), sum(`${u} ÷ ${k}`, `Share by ${k}. So ${l} = ${b(u / k)}.`)]; },
    // a factor tree: 30 = 2 × 15, 15 = 3 × 5
    Q => { if (!/factor tree/i.test(Q.W)) return null; const m = Q.W.match(/(?:factors of|tree for) (\d+)/i); if (!m) return null; const T = +m[1]; let a = T; const L = [], P = [], sp = v => { for (let i = 2; i * i <= v; i++) if (v % i === 0) return i; return v; };
      // the first split drawn in the tree: 45 → 9 × 5, then 9 → 3 × 3
      const g = Q.K.match(re(`^\\s*${T} → (\\d+) × (\\d+) →`));
      if (g && g[1] * g[2] === T) { const todo = [T], S = v => v === T ? [+g[1], +g[2]] : [sp(v), v / sp(v)]; while (todo.length) { const v = todo.shift(), [q, w] = S(v); L.push([q, w, v]); [q, w].forEach(k => sp(k) === k ? P.push(k) : todo.push(k)); } P.sort((x, y) => x - y);
        return L.map(([q, w, v], i) => sum(`${q} × ${w}`, `${v} = ${q} × ${w}.${i === L.length - 1 ? ` All prime now. So ${T} = ${b(P.join(' × '))}.` : ` Next, split ${b(L[i + 1][2])}.`}`)); }
      while (sp(a) !== a) { const q = sp(a); P.push(q); L.push([q, a / q, a]); a /= q; } P.push(a); return L.map(([q, r, v], i) => sum(`${q} × ${r}`, `${v} = ${q} × ${r}.${i === L.length - 1 ? ` All prime now. So ${T} = ${b(P.join(' × '))}.` : ` Next, split ${b(r)}.`}`)); },
    // prime numbers, one number at a time
    Q => { const m = Q.W.match(/which (?:numbers )?are prime(?: numbers)?\?(?: Circle(?: them| all)?\.?)?\s*([\d ,]+)$/i); if (!m) return null; return nums(m[1]).map(a => ({ x: String(a), t: `Is ${a} prime?`, n: [a], v: [], a: /./.test(Q.K) && nums(Q.K).includes(a) ? 'Yes' : 'No', lead: 'Look for factors.' })); },
    // "Which number is a factor of 24? 5 7 8", “16 is a multiple of 3”
    Q => { let m = Q.W.match(/a factor of (\d+)\?(?: Circle(?: it)?\.?)?\s*([\d ,]+)$/i), P = null; if (m) P = nums(m[2]).map(c => [+m[1], c, `a factor of ${m[1]}`, c]); else { m = Q.W.match(/“(\d+) is a multiple of (\d+)/); if (m) P = [[+m[1], +m[2], `a multiple of ${m[2]}`, m[1]]]; }
      return P && P.map(([a, d, w, who]) => { const r = a % d, q = Math.floor(a / d); return Object.assign(sum(`${a} ÷ ${d}`, r ? `${b(r)} left over. ${who} is ${b('not')} ${w}.` : `None left over. ${who} is ${w}.`), r ? { v: [q, r], a: `${q} r ${r}` } : {}); }); },
    // place value words: "461 has _ hundreds", "13 tens = _ hundred + _ tens", "30 ones = _ tens"
    Q => { const U = { ones: 1, tens: 10, hundreds: 100 }; let m = Q.W.match(/(?<!\d)(\d{2,4}) has (hundreds|tens|ones)/), a, fin;
      if (m) { a = +m[1]; const d = Math.floor(a / U[m[2]]) % 10; fin = `${a} has ${b(d)} ${m[2]}.`; }
      else if ((m = Q.W.match(/(?<!\d)(\d{2}) (tens|ones) (?:=|is|are)/))) { a = +m[1] * U[m[2]]; const u = m[2] === 'tens' ? ['hundred', 'hundreds', 'ten', 'tens', 100, 10] : ['ten', 'tens', 'one', 'ones', 10, 1], h = Math.floor(a / u[4]), r = (a % u[4]) / u[5]; fin = `${m[1]} ${m[2]} is ${b(h)} ${u[h === 1 ? 0 : 1]}${r ? ` and ${b(r)} ${u[r === 1 ? 2 : 3]}` : ''}.`; }
      else return null;
      return [{ x: String(a), t: `How many hundreds, tens and ones are in ${a}?`, n: [a], v: [], a: String(a), lead: 'Make the number.', fin, set: [{ a, op: 'show' }, { tens: Math.floor(a / 10), ones: a % 10 }, { digits: a }] }]; },
    // "Ali has 2 tens. Noor has 1 more ten than Ali."
    Q => { const m = Q.W.match(/has (\d) tens\. .* has 1 more ten/); return m ? [sum(`${m[1]}0 + 10`, `1 more ten. That is ${b(+m[1] + 1)} tens.`)] : null; },
    // a picture and what someone says about it: "False. 21 in all."
    Q => { const m = Q.K.match(/^(True|False)\. (\d+) in all/), c = Q.W.match(/That is (\d+)/); if (!m) return null; const a = +m[2]; return [show(a, c ? `It is ${b(a)}${+c[1] === a ? '' : `, not ${c[1]}`}. ${b(m[1] + '.')}` : '')]; },
    // a number and where it goes on a line
    Q => {
      if (Q.k !== 'numberline' || /\d [+−×÷] \d/.test(Q.W)) return null; const A = +Q.c.from, Z = +Q.c.to, K = nums(Q.K), step = (z, a) => { const g = z - a, p = Math.pow(10, Math.floor(Math.log10(g) + 1e-9)); return g / p === 1 ? p / 10 : p; }, mk = (v, m, a, z, fin) => ({ x: txt(v), t: `Where does ${txt(v)} go?`, n: [a, z], v: [v], a: txt(v), lead: 'Look at the line.', fin, only: 1, set: [{ from: a, to: z, step: step(z, a), labels: 'ends', place: { v, m } }] });
      const C = all(Q.W, '(?:Is )?(?<![\\d,.])(\\d[\\d,]*)(?: is)? closer to(?: (\\d[\\d,]*)(?: or (?:to )?| ?/ ?)(\\d[\\d,]*))?'), L = [];
      if (C.length) { C.forEach(m => { const v = num(m[1]); let a = m[2] ? num(m[2]) : NaN, z = m[3] ? num(m[3]) : NaN; if (!(z > a)) { a = Math.floor(v / 10) * 10; z = a + 10; if (!K.includes(v - a < 5 ? a : z)) return; } if (!L.some(o => o.x === txt(v))) L.push(mk(v, 'near', a, z)); }); if (L.length) return L; }
      if (!(Z > A)) return null; const inn = v => v >= A && v <= Z;
      if (/left of|to the left|right of/i.test(Q.W)) { all(Q.W, '(?:does|Is|^|\\. |right )\\s*(\\d[\\d,]*) (?:go\\b|is to the left|to the left)').forEach(m => { if (inn(num(m[1]))) L.push(mk(num(m[1]), 'side', A, Z)); }); if (L.length) return L; }
      const w = wordNum(Q.W).match(/(?:which arrow shows|arrows? to estimate|estimate where|arrows? for) ([\d, and]+)/i); if (w) { const V = nums(w[1]).filter(inn); return V.map(v => mk(v, 'put', A, Z)); }
      if (/number.{0,14}arrow|arrow.{0,20}number|values? of A|arrow.*estimate the number/i.test(Q.W) && !/True|Yes|same number|protractor|mixed/.test(Q.W)) { const ab = Q.K.match(/\bAbout ([\d,]*\d)/), V = ab ? [num(ab[1])] : uniq((Q.K.split('(')[0].concat(' ', ...all(Q.K, '(?:about|=|≈|\\b[A-D]) (\\d[\\d,]*)').map(m => m[0] + ' ')).match(/\d[\d,]*\d|\d/g) || []).map(num)).filter(v => v > A && v < Z); return V.length ? V.map(v => mk(v, 'arrow', A, Z)) : null; }
      return null;
    },
    // numbers below zero: order, the coldest, the greater one
    Q => {
      if (Q.k !== 'numberline' || !/[−-]\d/.test(Q.X + Q.K)) return null; const P = t => (String(t).replace(/−\s*(?=\d)/g, '−').match(/−?\d+(?:\.\d+)?/g) || []).map(x => parseFloat(x.replace('−', '-'))), T = v => String(v).replace('-', '−');
      const mk = (V, m, x, a, fin) => ({ x, t: x, n: [], v: [], a, lead: 'Use the number line.', fin, only: 1, set: [{ from: Math.min(...V) - 1, to: Math.max(...V, 0) + 1, step: 1, labels: 'all', place: { m, vs: V } }] }), un = l => l.filter((x, i) => l.indexOf(x) === i);
      let m = Q.W.match(/order from (smallest|greatest)/i); if (m) { const K = un(P(Q.K)); if (K.length < 3) return null; const O = un(P(Q.X.replace(/(\d)(?=−)/g, '$1 '))).filter(v => K.includes(v)), V = O.length === K.length && O.some((v, i) => v !== K[i]) ? O : K.slice().sort((x, y) => Math.abs(x) - Math.abs(y) || y - x); return [mk(V, m[1].toLowerCase() === 'smallest' ? 'up' : 'down', 'Order', K.map(T).join(', '))]; }
      if ((m = Q.W.match(/difference between (−?\d+) and (−?\d+)/i))) return [mk(P(m[1] + ' ' + m[2]), 'diff', 'Difference', '')];
      if (/warmer|warmest/i.test(Q.W)) { const U = un(P(Q.W.replace(/[a-d]\)|Circle 1\.?/g, ' '))), z = T(Math.max(...U)); return U.length > 1 && U.length < 6 ? [mk(U, 'high', 'Greatest', z, `${b(z + ' °C')} is the ${U.length > 2 ? 'warmest' : 'warmer one'}.`)] : null; }
      if (/colder/i.test(Q.W) && (m = Q.W.match(/A: (−?\d+) °C B: (−?\d+) °C/))) { const U = P(m[1] + ' ' + m[2]), lo = Math.min(...U); return [mk(U, 'low', 'Smallest', T(lo), `${b(T(lo) + ' °C')} is the colder one: ${U[0] === lo ? 'A' : 'B'}.`)]; }
      if (/colder|coldest|smallest number/i.test(Q.W)) { const U = un(/[AB]: /.test(Q.K) ? P(Q.K.replace(/\b[AB]:/g, ' ').replace(/→.*/, '')) : P(Q.W.replace(/[a-d]\)|1 answer/g, ' '))); return U.length > 1 && U.length < 6 ? [mk(U, 'low', 'Smallest', T(Math.min(...U)), /cold/i.test(Q.W) ? `${b(T(Math.min(...U)) + ' °C')} is the ${U.length > 2 ? 'coldest' : 'colder one'}.` : '')] : null; }
      if (/< or >|is greater than/.test(Q.W) && (m = Q.X.match(/< or >\.?.*?(−\d+) (−?\d+)\s*$/) || Q.W.match(/(−\d+) is greater than (−?\d+)/))) { const V = P(m[1] + ' ' + m[2]); return V.length === 2 && V[0] !== V[1] ? [mk(V, 'cmp', 'Compare', '')] : null; }
      return null;
    },
    // fractions: "2/7 = 10/30 Yes No", "1/2 = _/4"
    Q => { const F = all(Q.W, '(\\d+)/(\\d+) = (\\d+)/(\\d+)'); if (!/Yes|True/.test(Q.W) || !F.length || (Q.W.match(/\bTrue False\b/g) || []).length > F.length || re('\\d+/\\d+ = \\d+/\\d+\\s*[+−×÷]').test(Q.W)) return null; return F.map(m => eqv(+m[1], +m[2], +m[3], +m[4])); },
    // an equal fraction with an empty box: "1/2 = _/4", "3/5 = 6/10 = _/15", "3/4 = 9/_"
    Q => { if (/[+−<>]/.test(Q.W)) return null; const L = [], K = nums(Q.K), g = (n, d, c, D) => { if (!Number.isInteger(c) || !Number.isInteger(D) || D > 100) return false; L.push({ x: `${n}/${d} = ?/${D}`, t: `${n}/${d} = ?/${D}`, n: [n / d], v: [c / D], a: `${c}/${D}`, lead: 'Find the equal fraction.' }); return true; };
      for (const m of all(Q.W, '(?<!\\d |[\\d/])(\\d+)/(\\d+)\\s*=\\s*(?:/(\\d+)|(\\d+)/(?!\\d))')) { const n = +m[1], d = +m[2]; if (!(m[3] ? g(n, d, n * m[3] / d, +m[3]) : g(n, d, +m[4], d * m[4] / n))) return null; }
      return K.length && L.length && !L.some(o => K.some(k => same(k, o.v[0]) || same(k, +o.a.split('/')[0]) || same(k, +o.a.split('/')[1]))) ? null : L; },
    Q => { const G = all(Q.W, '(?<!\\d |/|\\d)(\\d+)/(\\d+)(?![\\d/])').map(m => [+m[1], +m[2]]), H = all(Q.K.replace(/\([^)]*\)/g, ' '), '(?<!\\d |/|\\d)(\\d+)/(\\d+)(?![\\d/])').map(m => [+m[1], +m[2]]), L = []; if (/[+−<>]/.test(Q.W + Q.K) || /circle/i.test(Q.W)) return null;
      H.forEach(h => { const g = G.find(x => x[1] !== h[1] && x[0] * h[1] === x[1] * h[0]); if (g && !L.some(o => o.x === `${g[0]}/${g[1]} = ?/${h[1]}`)) L.push({ x: `${g[0]}/${g[1]} = ?/${h[1]}`, t: `${g[0]}/${g[1]} = ?/${h[1]}`, n: [g[0] / g[1]], v: [h[0] / h[1]], a: `${h[0]}/${h[1]}`, lead: 'Find the equal fraction.' }); }); const w = /Yes|True/.test(Q.W) && L.length === 1 && G.find(x => x[0] / x[1] !== L[0].n[0]); if (w) L[0].fin = `${b('No.')} ${w[0]}/${w[1]} is not equal.`; return L; },
    // "Write <, > or =. 3/5 _ 2/3" with no key, "Is 5/4 greater than 1"
    Q => { if (Q.K || !/<, > or =/.test(Q.W)) return null; const F = all(Q.W, '(\\d+/\\d+)\\s+(\\d+/\\d+)\\s*$'); return F.length ? F.map(m => ({ x: m[1] + ' ' + m[2], t: `Compare ${m[1]} and ${m[2]}.`, n: [num(m[1]), num(m[2])], v: [], a: `${m[1]} ${num(m[1]) < num(m[2]) ? '<' : num(m[1]) > num(m[2]) ? '>' : '='} ${m[2]}`, lead: '' })) : null; },
    // 2 fractions and Yes or No: "× × 1/3 = 4/12 Yes No"
    Q => { if (!/Yes No/.test(Q.W) || !/equivalent|missing numbers|correct\?/i.test(Q.W + Q.K)) return null; const F = all(Q.W, '(?<!(?<![\\d/])\\d+ |[\\d/])(\\d+)/(\\d+)(?![\\d/])').map(m => [+m[1], +m[2]]); return F.length === 2 ? [eqv(F[0][0], F[0][1], F[1][0], F[1][1])] : null; },
    // "Write one fraction equal to 4/6."
    Q => { const m = Q.W.match(/one fraction equal to (\d+)\/(\d+)/i); if (!m) return null; const g = gcd(+m[1], +m[2]), n = g > 1 ? m[1] / g : m[1] * 2, d = g > 1 ? m[2] / g : m[2] * 2; return [{ x: `${m[1]}/${m[2]} = ?/${d}`, t: `${m[1]}/${m[2]} = ?/${d}`, n: [m[1] / m[2]], v: [n / d], a: `${n}/${d}`, lead: 'Find an equal fraction.', fin: `One answer is ${b(`${n}/${d}`)}.` }]; },
    // the rest of 1 whole: "5/9 + _/9 = 1"
    Q => { const m = Q.W.match(/(?<!\d |[\d/])(\d+)\/(\d+) \+ (?:\/(\d+) )?= 1(?![\d/])/); return m && (!m[3] || m[2] === m[3]) && +m[1] < +m[2] ? [{ x: `${m[1]}/${m[2]} + ? = 1`, t: `${m[1]}/${m[2]} + ?/${m[2]} = 1`, n: [m[1] / m[2]], v: [(m[2] - m[1]) / m[2]], a: `${m[2] - m[1]}/${m[2]}`, lead: 'Make 1 whole.' }] : null; },
    // "1/2 = 4" with the empty box over the 4, and the key 2
    Q => { const m = Q.W.match(/(?<![\d/])(\d+)\/(\d+)\s*=\s*(\d+)\s*$/), k = m && Q.K.match(/^\s*(\d+)\s*\.?\s*$/); return k && k[1] * m[2] === m[1] * m[3] ? [{ x: `${m[1]}/${m[2]} = ?/${m[3]}`, t: `${m[1]}/${m[2]} = ?/${m[3]}`, n: [m[1] / m[2]], v: [k[1] / m[3]], a: `${k[1]}/${m[3]}`, lead: 'Find the equal fraction.' }] : null; },
    // fraction sums drawn in the picture, each with its answer open: "3 5/7 − 2/7 =", "9 4/9 − 5 ="
    Q => { const L = uniq(all(Q.W, '(?<![\\d/.,])(?<![+−×÷(]\\s?)(' + X + ')\\s*=(?!\\s*[\\d/]+\\s*[+−×÷]?\\s*$)').map(m => m[1])).filter(x => /\//.test(x)), K = nums(Q.K); return L.length && K.length && L.every(x => K.some(k => same(k, val(x)))) ? L.map(x => sum(x)) : null; },
    // "Convert 107/10 by dividing."
    Q => { const m = Q.W.match(/convert (\d+)\/(\d+) by dividing/i); if (!m) return null; const q = Math.floor(m[1] / m[2]), r = m[1] % m[2]; return [Object.assign(sum(`${m[1]} ÷ ${m[2]}`, `So ${m[1]}/${m[2]} = ${b(`${q} ${r}/${m[2]}`)}.`), r ? { v: [q, r], a: `${q} r ${r}` } : {})]; },
    // a chain of fraction sums, 2 numbers at a time: "1/2 − 3/16 − 1/4", "5/6 + 11/9 − 1/2", "2/3 + 2/3 × 3"
    Q => { const m = Q.W.match(re('(?<![\\d/])(' + N + '(?: [+−×] ' + N + '){2,3})(?![\\d/]| ?[+−×÷(])')); if (!m || !/\//.test(m[1])) return null; const o = m[1].match(/[+−×÷]/g); let q = m[1].match(re(N, 'g')).slice(); const L = []; if (o.length !== q.length - 1) return null;
      while (o.length) { let i = o.findIndex(x => x === '×'); if (i < 0) i = 0; const x = `${q[i]} ${o[i]} ${q[i + 1]}`, r = frac(x); if (/−/.test(r)) return null; o.splice(i, 1); q.splice(i, 2, r); L.push([x, r, o.length ? `Next: ${q.map((v, j) => v + (o[j] ? ' ' + o[j] : '')).join(' ')}.` : `So ${m[1]} = ${b(r)}.`]); }
      const k = nums(Q.K), v = num(L[L.length - 1][1]); return k.length && !k.some(z => same(z, v)) ? null : L.map(([x, , fin]) => sum(x, fin)); },
    // mixed + mixed with unlike parts: the fractions, then the wholes ("5 4/5 + 2 1/3")
    Q => { const m = Q.W.match(/(?<![\d/])(\d+) (\d+\/\d+) ([+−]) (\d+) (\d+\/\d+)(?![\d/])/); if (!m) return null; const x = `${m[2]} ${m[3]} ${m[5]}`, w = m[3] === '+' ? +m[1] + +m[4] : m[1] - m[4], v = val(x); if (v < 0 || m[2].split('/')[1] === m[5].split('/')[1]) return null; const r = frac(x), [n, d] = r.split('/').map(Number); if (!d) return null; const W = w + Math.floor(n / d), R = n % d;
      return [sum(x, `Wholes: ${m[1]} ${m[3]} ${m[4]} = ${b(w)}. All: ${w} + ${r} = ${b(R ? `${W} ${R}/${d}` : W)}.`)]; },
    // a claim about one fraction sum or one mixed number: "7/10 − 4/10 = 30", "5 3/8 = 40/8 Yes No"
    Q => { if (!/\bYes\b|\bright\b|agree|mistake/i.test(Q.W)) return null; const m = Q.W.match(/(?<![\d/])(\d+\/\d+ [+−×] \d+(?:\/\d+)?)(?= ?=)/); if (m) return [sum(m[1])]; const x = Q.W.match(/(?<![\d/])(\d+) (\d+)\/(\d+) = (\d+)\/(\d+)/); if (!x || x[3] !== x[5]) return null; const n = x[1] * x[3] + +x[2];
      return [{ x: `${x[1]} ${x[2]}/${x[3]}`, t: `${x[1]} ${x[2]}/${x[3]} = ?/${x[3]}`, n: [n / x[3]], v: [n / x[3]], a: `${n}/${x[3]}`, lead: 'Write it as an improper fraction.', fin: n === +x[4] ? '' : `It is ${b(`${n}/${x[3]}`)}, not ${x[4]}/${x[3]}.` }]; },
    // mixed numbers to improper fractions, some left open: "2 3/7 = _/7"
    Q => { const L = all(Q.W, '(?<![\\d/])(\\d+) (\\d+)/(\\d+) =(?! ?\\d+/)').map(m => m.slice(1, 4).map(Number)); if (!L.length || /[+−×÷]/.test(Q.W) || re('\\d \\d+/\\d+ = \\d+ ' + (Q.K ? '\\d+/' : '/?\\d')).test(Q.K || Q.W)) return null; const K = nums(Q.K); return L.map(([w, n, d]) => { const c = w * d + n; if (K.length && !K.some(k => same(k, c / d))) return null; return { x: `${w} ${n}/${d}`, t: `${w} ${n}/${d} = ?/${d}`, n: [c / d], v: [c / d], a: `${c}/${d}`, lead: 'Write it as an improper fraction.' }; }); },
    // a fraction is a division: "3 ÷ 4 = _", "2/3 = _ ÷ _", “3/5 = 5 ÷ 3”, "Which is the same as 7 ÷ 8?"
    Q => { if (!/÷/.test(Q.W + Q.K) || !/[a-z]/i.test(Q.W)) return null; const dec = /decimal|\d\.\d/i.test(Q.W + Q.K), L = [], put = (a, c, fin) => { if (a > 0 && c > 1 && a < c && !L.some(o => o.x === `${a} ÷ ${c}`)) L.push(Object.assign(sum(`${a} ÷ ${c}`, fin), dec ? {} : { a: `${a}/${c}` })); };
      if (dec) { all(Q.W, '(?<![\\d/])(\\d+)/(\\d+) =(?: (\\d+) ÷ (\\d+) =)?(?: (\\d*\\.\\d+))?').forEach(m => { const v = +(m[1] / m[2]).toFixed(6); put(+m[1], +m[2], `So ${m[1]}/${m[2]} = ${b(v)}.${m[5] && /True/.test(Q.W) ? ` ${b(same(+m[5], v) ? 'True.' : `False.`)}` : ''}`); }); return L; }
      all(Q.W, '(?<![\\d/])(\\d+)/(\\d+) = ?(?:(\\d+) )?÷ ?(\\d+(?![\\d/]))?').forEach(m => put(+m[1], +m[2], `So ${m[1]}/${m[2]} = ${b(`${m[1]} ÷ ${m[2]}`)}.${m[3] && +m[3] !== +m[1] ? ` It is not ${m[3]} ÷ ${m[4]}.` : ''}`)); all(Q.W, '(?<![\\d/.])(\\d+) ÷ (\\d+)(?![\\d.])').forEach(m => put(+m[1], +m[2], '')); return L; },
    // "Is 5/4 greater than 1 or less than 1?"
    Q => { const m = Q.W.match(/Is (\d+\/\d+) (?:greater|less) than 1\b/i); return m ? [{ x: `${m[1]}, 1`, t: `Compare ${m[1]} and 1.`, n: [num(m[1])], v: [], a: `${m[1]} ${num(m[1]) > 1 ? '>' : num(m[1]) < 1 ? '<' : '='} 1`, lead: '', fin: `${m[1]} is ${b(num(m[1]) > 1 ? 'greater' : 'less')} than 1.` }] : null; },
    // a missing first or second number: "_ − 40 = 255", "487 − _ = 417"
    Q => { const K = nums(Q.K), L = []; all(Q.W, '(?<![\\d+−×÷=] ?)([+−]) (' + N + ') = (' + N + ')(?! ?[+−×÷])').forEach(m => { const v = m[1] === '−' ? num(m[3]) + num(m[2]) : num(m[3]) - num(m[2]); if (K.some(k => same(k, v))) L.push([m.index, { x: `? ${m[1]} ${m[2]} = ${m[3]}`, t: `? ${m[1]} ${m[2]} = ${m[3]}`, n: [num(m[2]), num(m[3])], v: [v], a: txt(v), lead: 'Find the missing number.' }]); });
      all(Q.W, '(' + N + ') ([+−]) = (' + N + ')(?! ?[+−×÷])').forEach(m => { const v = m[2] === '−' ? num(m[1]) - num(m[3]) : num(m[3]) - num(m[1]); if (K.some(k => same(k, v))) L.push([m.index, { x: `${m[1]} ${m[2]} ? = ${m[3]}`, t: `${m[1]} ${m[2]} ? = ${m[3]}`, n: [num(m[1]), num(m[3])], v: [v], a: txt(v), lead: 'Find the missing number.' }]); }); return L.sort((x, y) => x[0] - y[0]).map(x => x[1]); },
    // the way round a rectangle: "9.3 cm, 4.5 cm" -> 4.5 + 9.3 + 4.5 + 9.3
    Q => { if (Q.k !== 'column' || !/perimeter/i.test(Q.W)) return null; const m = Q.K.match(re('(' + N + '(?: \\+ ' + N + '){2,5})')); if (!m) return null; const n = m[1].split(' + '), h = nums(Q.W); if (!nums(m[1]).every(v => h.some(k => same(k, v)))) return null; return [sum(m[1], '', { set: [{ op: '+', nums: n, _x: 1 }] })]; },
    // the young ones: how many are in each picture ("Match each picture to its number. 11 13")
    Q => { if (!/^(pk|k)/.test(Q.g) || !CNT.includes(Q.k) || !/match|sort|same|how many|count|show|which|circle|say|find|color/i.test(Q.W) || /fourth|equal groups|half|pattern|domino|row with|is not|compare|which pictures|leave \d/i.test(Q.W)) return null;
      if (/parts of|some ones|another way|double|take away|swim away|draw an x|are left|for each|can have|draw lines|parts that make|fair share|draw \d+ more|\d parts|left over|bonds? to|plates that|other part|the whole is|you added|^circle the number ten\b|tens\. count in 10s|the start is \d/i.test(Q.W)) return null;
      const W = uniq(nums(Q.W)).filter(v => v <= 20 && Number.isInteger(v)), K = uniq(nums(Q.K)).filter(v => v <= 20 && Number.isInteger(v)); let V = W.filter(v => !K.length || K.includes(v)); if (!V.length) V = K.length === 1 ? K : []; if (!V.length || V.length > 4 || (V.length > 1 && /True/.test(Q.W)) || /\d (\w+) and \d \1/.test(Q.W)) return null; return V.map(v => show(v, V.length > 1 && /match|sort/i.test(Q.W) ? `Match it to ${b(v)}.` : '')); },
    // a story worked out in the key: "5/6 − 1/4 = 10/12 − 3/12 = 7/12; 7/12 + 1/3 = 7/12 + 4/12 = 11/12"
    Q => { const S = Q.K.replace(/\([^)]*\)/g, ' ').split(/;/).map(t => t.match(re('^\\s*(' + X + ')\\s*=.*=\\s*(' + N + ')\\b(?!\\s*[+−×÷/])'))); if (!S.length || S.some(m => !m || !same(val(m[1]), num(m[2])))) return null; const have = nums(Q.W); for (const m of S) { if (!nums(m[1]).every(v => have.some(h => same(h, v)))) return null; have.push(num(m[2])); } return S.map(m => sum(m[1])); },
    // the key's own sums, when their numbers are the problem's (or come from the sum before): "8 × 0 = 0", "10 − 3 = 7 pieces"
    Q => { if (/missing digit/i.test(Q.W) || /\d ÷ \d+ ÷ \d/.test(Q.W)) return null; const L = all(Q.K, '(?<![\\d/.,])(?<![+−×÷(=]\\s?)(' + X + ')\\s*=\\s*(' + N + ')(?![\\d/]|\\s*[+−×÷])').filter(m => same(val(m[1]), num(m[2]))).map(m => m[1]); if (!L.length) return null;
      const have = nums(Q.W).concat(nums(Q.X)), out = []; for (const x of uniq(L)) { if (!nums(x).every(v => have.some(h => same(h, v)))) { if (out.length) break; return null; } if (/^0 \+/.test(x)) return null; have.push(val(x)); out.push(sum(x)); } return out; },
    /* ---- one kind of problem each */
    // "Circle Yes or No for an exchange. 43 + 21, 27 + 35": only the ones, in a ten frame or a part-whole model
    Q => { if (!/exchange/i.test(Q.W) || !/tenframe|partwhole/.test(Q.k)) return null; const o = opts(Q); if (o.length < 2 || !o.every(x => /^\d\d \+ \d\d$/.test(x))) return null; return o.map(x => { const [p, q] = nums(x).map(v => v % 10); return sum(`${p} + ${q}`, `${x} has ${b(p + q)} ones. ${p + q > 9 ? `${b('Yes.')} Exchange 10 ones for 1 ten.` : `${b('No.')} No exchange.`}`); }); },
    // sums written in the picture with the box at the end: "14 8 −" set out as 14 − 8
    Q => { const K = nums(Q.K); if (!/^\W*(?:★* ?)(?:add|subtract)\b/i.test(Q.W)) return null; const L = all(Q.X, '(?<!\\d)(\\d{1,2}) (\\d{1,2}) ([+−])').map(m => `${m[1]} ${m[3]} ${m[2]}`); return L.length && L.length === K.length && L.every((x, i) => same(val(x), K[i])) ? L.map(x => sum(x)) : null; },
    // hundreds, tens and ones in new ways: "234 = 100 + 130 + 4", "400 + 50 + 4 = 300 + 150 + 4"
    Q => { const F = t => uniq(all(t, '(?<![\\d+] ?)(\\d+) \\+ (\\d+) \\+ (\\d+)(?! ?[\\d+])').map(m => m[0])), T = F(Q.W), key = F(Q.K), t = (Q.W.match(/(?:make|(?:partition|break (?:it |them )?apart)) (\d{3})\b/i) || Q.K.match(/^(\d{3}) =/) || [])[1]; if (!/make|(?:partition|break (?:it |them )?apart)|exchange|True/i.test(Q.W)) return null;
      const L = T.length ? T : key; if (!L.length || (!t && !(L.length === 2 && /True/.test(Q.W)))) return null; const goal = t ? +t : val(L[0]);
      return L.map((x, i) => { const [p, q, r] = nums(x), v = p + q + r; return sum(`${p} + ${q}`, `Then ${p + q} + ${r} = ${b(v)}. ${T.length ? (t ? (v === goal ? `${b('Yes.')} It makes ${goal}.` : `${b('No.')} It does not make ${goal}.`) : i ? `Both are ${v === goal ? 'the same. ' + b('True.') : 'not the same. ' + b('False.')}` : '') : `So ${goal} = ${x}.`}`.trim()); }); },
    // the multiples of 2 next to 198
    Q => { const m = /next multiple of 2/i.test(Q.W) && Q.K.match(/^(\d+) · (\d+)/); return m && m[1] - m[2] === 4 ? [sum(`${m[1] - 2} + 2`, `The next multiple of 2 is ${b(m[1])}.`), sum(`${m[1] - 2} − 2`, `The one before is ${b(m[2])}.`)] : null; },
    // is 354 a multiple of 2? look at its ones
    Q => { const m = Q.W.match(/Is (\d{3}) a multiple of 2\?/); if (!m) return null; const o = m[1] % 10; return [{ x: m[1], t: `How many hundreds, tens and ones are in ${m[1]}?`, n: [+m[1]], v: [], a: m[1], lead: 'Make the number.', fin: `The ones digit is ${b(o)}. ${o} is ${o % 2 ? 'odd' : 'even'}. ${b(o % 2 ? 'No.' : 'Yes.')} ${m[1]} is ${o % 2 ? 'not ' : ''}a multiple of 2.`, set: [{ digits: m[1] }, { a: +m[1], op: 'show' }] }]; },
    // tens counted in a picture: "15 tens. 1 group of 100 and 5 tens left", "tens >> 2"
    Q => { let m = /tens/i.test(Q.W) && Q.K.match(/^(\d{2}) tens[.;]/), a, fin; if (m) { a = m[1] * 10; const h = Math.floor(a / 100), t = (a % 100) / 10; fin = `${m[1]} tens is ${b(h)} group of 100${t ? ` and ${b(t)} tens left` : ''}.`; } else if (/how many tens\?|count the groups of ten/i.test(Q.W) && /^\s*\d\s*$/.test(Q.K)) { a = Q.K * 10; fin = `There are ${b(Q.K.trim())} tens. ${Q.K.trim()} tens is ${a}.`; } else return null;
      return [{ x: String(a), t: `How many tens are in ${a}?`, n: [a], v: [], a: String(a), lead: 'Count the tens.', fin, set: [{ a, op: 'show' }, { tens: a / 10, ones: 0 }, { digits: a }] }]; },
    // "Circle the 2 that are the same as 470."
    Q => { const m = Q.W.match(/the same as (\d{3})\./), k = m && Q.K.match(/(\d+) \+ (\d+) and ([a-z -]+)/); return k && +k[1] + +k[2] === +m[1] ? [sum(`${k[1]} + ${k[2]}`, `We say ${b(k[3].trim())}.`)] : null; },
    // "4/5 is _ groups of 1/5"
    Q => { const L = all(Q.W, '(\\d+)/(\\d+)\\s*is\\s*/?\\s*groups of\\s*1/(\\d+)'); return L.length && L.every(m => m[2] === m[3]) ? L.map(m => sum(`${m[1]} × 1/${m[2]}`, `So ${m[1]}/${m[2]} is ${b(m[1])} groups of 1/${m[2]}.`)) : null; },
    // "Can you make 5 equal rows with 12 counters?", "Share 6 dates between 4"
    Q => { let m = Q.W.match(/make (\d+) equal rows with (\d+)/), P = m ? [+m[2], +m[1], r => r ? `${b(r)} are left over. ${b('No.')} The rows are not equal.` : `${b('Yes.')} The rows are equal.`] : null; if (!P && (m = Q.W.match(/share (\d+) \w+ between (\d+)/i)) && /left over/.test(Q.K)) P = [+m[1], +m[2], r => `${b(r)} left over.`];
      if (!P) return null; const [a, d, f] = P, r = a % d, q = Math.floor(a / d); return [Object.assign(sum(`${a} ÷ ${d}`, f(r)), r ? { v: [q, r], a: `${q} r ${r}` } : {})]; },
    // a missing part in the middle: 5/7 + _/7 + 5/7 = 2, 1 2/5 + _ = 4 1/2
    Q => { const m = Q.K.match(/^(\d+)\/(\d+) \((\d+) \+ (\d+) \+ (\d+) = (\d+)/); if (!m || m[1] !== m[4] || !new RegExp(`${m[3]}/${m[2]} \\+ ?/${m[2]} \\+ ${m[5]}/${m[2]}|${m[3]}/${m[2]}`).test(Q.W)) return null; const d = m[2]; return [sum(`${m[3]}/${d} + ${m[4]}/${d} + ${m[5]}/${d}`, `So the missing fraction is ${b(`${m[1]}/${d}`)}.`)]; },
    Q => { const m = /missing mixed number/i.test(Q.W) && Q.W.match(/(\d+ \d+\/\d+) \+ .*?= (\d+ \d+\/\d+)/), k = m && Q.K.match(/^(\d+ \d+\/\d+)/); return k && same(num(m[1]) + num(k[1]), num(m[2])) ? [sum(`${m[1]} + ${k[1]}`, `That is ${m[2]}. So the missing number is ${b(k[1])}.`, { whole: 1 })] : null; },
    // a fraction between two others: "2/9 < _/9 < 6/9", "4/10 < 4/_ < 4/5"
    Q => { const m = Q.W.match(/(\d+)\/(\d+) < (\d*)\/(\d*) < (\d+)\/(\d+)/), k = m && Q.K.match(/^(?:\d+\/\d+|\d+)/); if (!k || (m[3] && m[4])) return null; const f = /\//.test(k[0]) ? k[0] : m[3] ? `${m[3]}/${k[0]}` : `${k[0]}/${m[4]}`, L = `${m[1]}/${m[2]}`, R = `${m[5]}/${m[6]}`; if (!(num(L) < num(f) && num(f) < num(R))) return null; const c = (p, q, fin) => ({ x: `${p}, ${q}`, t: `Compare ${p} and ${q}.`, n: [num(p), num(q)], v: [], a: `${p} < ${q}`, lead: '', fin });
      return [c(L, f, `${f} is more than ${L}.`), c(f, R, `${f} is less than ${R}. So ${b(f)} is one answer.`)]; },
    // counting on in fractions, over the next whole
    Q => { const m = Q.K.match(/missed (\d+): .*?(\d+ (\d+)\/(\d+)) ?, \1/); if (m) return [sum(`${m[2]} + 1/${m[4]}`, `So the next number is ${b(m[1])}. Do not miss it.`)]; const j = Q.K.match(/^Each jump is (\d+\/\d+) ?\. (\d+), (\d+ \d+\/\d+)/), l = j && all(Q.X, '\\d+ \\d+/\\d+').map(x => x[0]).pop(); return j && l && same(num(l) + num(j[1]), +j[2]) ? [sum(`${l} + ${j[1]}`, `Each jump is ${j[1]}. The next number is ${b(j[2])}.`), sum(`${j[2]} + ${j[1]}`, `The next number is ${b(j[3])}.`)] : null; },
    // hundredths shaded: "45/100 … 3/10. How many more hundredths?"
    Q => { const m = Q.W.match(/shades (\d+)\/100 .*shades (\d)\/10\b.*how many more/i); return m && m[1] > m[2] * 10 ? [sum(`${m[1] / 100} − ${m[2] / 10}`, `${m[2]}/10 is ${m[2] * 10}/100. That is ${b(m[1] - m[2] * 10)} hundredths more.`)] : null; },
    // two parts of 1 whole read from a picture: "0.3 + 0.7 = 1"
    Q => { const m = Q.K.match(/(0\.\d+) \+ (0\.\d+) = 1(?![\d.])/); return m && /1 whole|whole\?/.test(Q.W) ? [Object.assign(miss(+m[1], 1, `${b(m[1])} and ${b(m[2])} make 1 whole.`), { lead: 'Fill the whole.' })] : null; },
    // "4 × 3 + 1 × 3 ="
    Q => { const m = Q.W.match(/(?<!\d)(\d) × (\d) \+ (\d) × (\d) =\s*$/); if (!m || m[2] !== m[4]) return null; const k = +m[1] + +m[3]; return [sum(`${m[1]} × ${m[2]}`, `Next, ${m[3]} more ${+m[3] === 1 ? 'group' : 'groups'} of ${m[2]}.`), sum(`${k} × ${m[2]}`, `So ${m[1]} × ${m[2]} + ${m[3]} × ${m[2]} = ${b(k * m[2])}.`)]; },
    // decimals in order, greatest first or not
    Q => { const m = Q.W.match(/(\d\.\d+), (\d\.\d+), (\d\.\d+) is in (descending|ascending) order/); if (!m) return null; const up = m[4] === 'ascending', V = m.slice(1, 4), c = (p, q, fin) => ({ x: `${p}, ${q}`, t: `${p} ${q}`, n: [+p, +q], v: [], sg: +p < +q ? '<' : '>', a: `${p} ${+p < +q ? '<' : '>'} ${q}`, lead: 'Write <, > or =.', fin }), ok = up ? +V[0] < +V[1] && +V[1] < +V[2] : +V[0] > +V[1] && +V[1] > +V[2]; return [c(V[0], V[1], ''), c(V[1], V[2], `So the order is ${b(ok ? 'true' : 'false')}.`)]; },
    // twelfths in words: "12 twelfths − 7 twelfths = 5 twelfths", "10 − 5 − 2 = 3 straws, 3 out of 10"
    Q => { const D = { halves: 2, thirds: 3, fourths: 4, fifths: 5, sixths: 6, sevenths: 7, eighths: 8, ninths: 9, tenths: 10, twelfths: 12 }, L = all(Q.K, '(\\d+) (\\w+) ([+−]) (\\d+) \\2 = (\\d+) \\2').filter(m => D[m[2]]); if (L.length) return L.map(m => sum(`${m[1]}/${D[m[2]]} ${m[3]} ${m[4]}/${D[m[2]]}`)); const o = Q.K.match(/\((\d+) − (\d+) − (\d+) = (\d+) \w+, \4 out of \1/); return o ? [sum(`${o[1]}/${o[1]} − ${o[2]}/${o[1]}`, `Next, take away ${o[3]}/${o[1]}.`), sum(`${o[1] - o[2]}/${o[1]} − ${o[3]}/${o[1]}`, `${b(`${o[4]}/${o[1]}`)} is left.`)] : null; },
    // "If 6/6 is 1, then 7/6 is 2", "There are 2 improper fractions"
    Q => { const m = Q.W.match(/then (\d+)\/(\d+) is (\d+)\b/); if (m) { const w = Math.floor(m[1] / m[2]), r = m[1] % m[2]; return [{ x: `${m[1]}/${m[2]}`, t: `${m[1]}/${m[2]} = ?`, n: [m[1] / m[2]], v: [m[1] / m[2]], a: r ? `${w} ${r}/${m[2]}` : String(w), lead: 'Write it as a mixed number.', fin: `It is not ${m[3]}.` }]; }
      if (!/improper fractions/i.test(Q.W)) return null; const F = uniq(all(Q.X, '(?<![\\d/])\\d+/\\d+(?![\\d/])').map(x => x[0])); return F.length > 2 && F.length < 8 ? F.map(f => ({ x: `${f}, 1`, t: `Compare ${f} and 1.`, n: [num(f)], v: [], a: `${f} ${num(f) > 1 ? '>' : num(f) < 1 ? '<' : '='} 1`, lead: '', fin: num(f) < 1 ? `${b('No.')} It is not improper.` : `${b('Yes.')} It is improper.` })) : null; },
    // “These numbers go up by 100: 9,492 · 9,502”
    Q => { const m = Q.W.match(re('numbers go up by (' + N + '): (' + N + ') · (' + N + ') · (' + N + ')')); if (!m) return null; const d = num(m[3]) - num(m[2]), ok = d === num(m[1]); return d > 0 && num(m[4]) - num(m[3]) === d ? [sum(`${m[2]} + ${txt(d)}`, ''), sum(`${m[3]} + ${txt(d)}`, `They go up by ${b(txt(d))}${ok ? '' : `, not ${m[1]}`}. ${b(ok ? 'True.' : 'False.')}`)] : null; },
    // all the numbers greater (or less) than one number
    Q => { const m = Q.W.match(re('Circle all the numbers (greater|less) than (' + N + ')\\.? ([\\d, ]+)$')); if (!m) return null; const T = num(m[2]), up = m[1] === 'greater'; return nums(m[3]).map(v => ({ x: `${txt(v)} ${m[2]}`, t: `${txt(v)} ${m[2]}`, n: [v, T], v: [], sg: v < T ? '<' : v > T ? '>' : '=', a: `${txt(v)} ${v < T ? '<' : v > T ? '>' : '='} ${m[2]}`, lead: 'Write <, > or =.', fin: (up ? v > T : v < T) ? `${b('Yes.')} Circle ${txt(v)}.` : `${b('No.')} ${txt(v)} is not ${m[1]}.` })); },
    // "6 < _: 3 7 9 6", "8 is greater than my number: 9 7 8 2"
    Q => { let m = /circle/i.test(Q.W) && Q.W.match(/make it true\.\s*(\d+) ([<>])\s+([\d ]+)$/), a, sg, V; if (m) { [a, sg, V] = [+m[1], m[2], nums(m[3])]; } else if ((m = Q.W.match(/^\W*(\d+) is (greater|less) than my number\..*?could be\.\s*([\d ]+)$/))) { [a, sg, V] = [+m[1], m[2] === 'greater' ? '>' : '<', nums(m[3])]; } else return null;
      return V.map(v => { const g = a < v ? '<' : a > v ? '>' : '='; return { x: `${a} ${v}`, t: `${a} ${v}`, n: [a, v], v: [], sg: g, a: `${a} ${g} ${v}`, lead: 'Write <, > or =.', fin: g === sg ? `${b('Yes.')} Circle ${v}.` : `${b('No.')} Not ${v}.` }; }); },
    // "Write 4/6 as a sum in two different ways."
    Q => { const m = Q.W.match(/write (\d+)\/(\d+) as a sum in two different ways/i); if (!m || m[1] < 4) return null; const [n, d] = [+m[1], m[2]]; return [sum(`1/${d} + ${n - 1}/${d}`, `One way: ${n}/${d} = ${b(`1/${d} + ${n - 1}/${d}`)}.`), sum(`1/${d} + 1/${d} + ${n - 2}/${d}`, `Another way: ${n}/${d} = ${b(`1/${d} + 1/${d} + ${n - 2}/${d}`)}.`)]; },
    // a ribbon in 10 equal pieces, 3 used; 1 pizza shared by 4
    Q => { let m = Q.W.match(/into (\d+) equal pieces\. \w+ uses (\d+) pieces/); if (m) return [sum(`${m[1]}/${m[1]} − ${m[2]}/${m[1]}`, +m[1] === 10 ? `As a decimal: ${b((10 - m[2]) / 10)}.` : '')]; m = Q.W.match(/1 (\w+) shared equally by (\d+) people/); return m ? [Object.assign(sum(`1 ÷ ${m[2]}`, `Each person gets ${b(`1/${m[2]}`)} of the ${m[1]}.`), { a: `1/${m[2]}` })] : null; },
    // "Which part of 27 × 34 is 20 × 4?"
    Q => { const m = Q.W.match(/which part of (\d+ × \d+) is (\d+) × (\d+)\?/i); return m ? [sum(m[1], `The part ${m[2]} × ${m[3]} is ${b(m[2] * m[3])}.`)] : null; },
    // both fractions make the same simpler one: 16/20 and 20/25
    Q => { const m = Q.K.match(/both are equivalent to (\d+)\/(\d+)/i), F = m && all(Q.X, '(\\d+)/(\\d+)').slice(0, 2); return F && F.length === 2 && F.every(f => f[1] * m[2] === f[2] * m[1]) ? F.map(f => eqv(+f[1], +f[2], +m[1], +m[2])).map((o, i) => Object.assign(o, { fin: i ? `Both are ${b(`${m[1]}/${m[2]}`)}. So they are equivalent.` : '' })) : null; },
    // prime or not, as rows of dots
    Q => { const m = Q.k === 'array' && Q.W.match(/which are prime(?: numbers)?\? Circle\. ([\d ]+)$/i); return m ? nums(m[1]).map(a => { let p = 2; while (p * p <= a && a % p) p++; return a % p || p === a ? sum(`1 × ${a}`, `No other equal rows fit. ${b('Yes.')} ${a} is prime.`) : sum(`${p} × ${a / p}`, `${p} equal rows fit. ${b('No.')} ${a} is not prime.`); }) : null; },
    // "_ ÷ 3 = 1/12", "2/5 ÷ _ = 2/15"
    Q => { const K = nums(Q.K), L = [], m = Q.W.match(/numbers\. ÷ (\d+) = (\d+\/\d+)/), n = Q.W.match(/(\d+\/\d+) ÷ = (\d+\/\d+)/); if (m && same(K[0] / m[1], num(m[2]))) L.push(sum(`${Q.K.match(re(N))[0]} ÷ ${m[1]}`, `So the missing number is ${b(Q.K.match(re(N))[0])}.`)); if (n) { const d = num(n[1]) / num(n[2]); if (K.some(k => same(k, d))) L.push(sum(`${n[1]} ÷ ${Math.round(d)}`, `So the missing number is ${b(Math.round(d))}.`)); } return L.length && L.length === (m ? 1 : 0) + (n ? 1 : 0) ? L : null; },
    // short division to a decimal: "3/8 = 0.375"
    Q => { const m = /find the decimal/i.test(Q.W) && Q.W.match(/(?<![\d/])(\d+)\/(\d+) =\s*$/), k = nums(Q.K); return m && k.length === 1 && same(k[0], m[1] / m[2]) ? [sum(`${m[1]} ÷ ${m[2]}`, `As a decimal, ${m[1]}/${m[2]} = ${b(k[0])}.`, { a: `${m[1]}/${m[2]}` })] : null; },
    // half of a half of a half
    Q => /half of a half of a half/i.test(Q.W) ? [sum('1/2 × 1/2', 'Half of a half is 1/4. Next, half of that.'), sum('1/2 × 1/4', `Half of a half of a half is ${b('1/8')}. ${b('True.')}`)] : null,
    // times a fraction: is the product greater?
    Q => { const m = Q.W.match(/product that is greater than (\d+)\./); if (m) { const o = opts(Q); return o.length > 1 && o.every(x => re(`^\\d+/\\d+ × ${m[1]}$`).test(x)) ? o.map(x => { const f = x.split(' ')[0], up = num(f) > 1; return sum(x, `${f} is ${up ? 'more' : 'less'} than 1, so the product is ${b(up ? 'greater' : 'less')} than ${m[1]}.`); }) : null; }
      const n = Q.W.match(/circle the greater product.*?A: (\d+\/\d+ × (\d+\/\d+)) B: (\d+\/\d+ × (\d+\/\d+))/i); if (!n) return null; const w = val(n[1]) > val(n[3]) ? 'A' : 'B'; return [sum(n[1], ''), sum(n[3], `${w === 'B' ? n[4] : n[2]} is greater than ${w === 'B' ? n[2] : n[4]}, so ${b(w)} is the greater product.`)]; },
    // the red part and the yellow part of 1 whole
    Q => { const m = Q.K.match(/^(\d+) : (\d+);.*?red is (\d+)\/(\d+)/); return m && m[3] === m[1] && +m[1] + +m[2] === +m[4] ? [sum(`${m[1]}/${m[4]} + ${m[2]}/${m[4]}`, `Red to yellow is ${b(`${m[1]} : ${m[2]}`)}. Red is ${b(`${m[1]}/${m[4]}`)} of the whole.`)] : null; },
    // is 3/8 enough to take away 1/2?
    Q => { const m = Q.W.match(/Is (\d+\/\d+) enough to take away (\d+\/\d+)/); if (!m) return null; const g = num(m[1]) < num(m[2]) ? '<' : num(m[1]) > num(m[2]) ? '>' : '='; return [{ x: `${m[1]}, ${m[2]}`, t: `Compare ${m[1]} and ${m[2]}.`, n: [num(m[1]), num(m[2])], v: [], a: `${m[1]} ${g} ${m[2]}`, lead: '', fin: g === '<' ? `${b('No.')} ${m[1]} is not enough.` : `${b('Yes.')} ${m[1]} is enough.` }]; },
    // the young ones, one problem each
    Q => { let m = Q.W.match(/“(\d)(\d) is (\d+) and (\d+)\.” \w+ says: “\1\2 is (\d+) and (\d+)\./); if (m) return [[m[3], m[4]], [m[5], m[6]]].map(([p, q]) => sum(`${p} + ${q}`, `${b(+p + +q === +(m[1] + m[2]) ? 'Yes.' : 'No.')} ${+p + +q === +(m[1] + m[2]) ? 'It makes' : 'It does not make'} ${m[1]}${m[2]}.`));
      m = Q.W.match(/From (\d+) to (\d+) is (\d+) jumps/); if (m) return [sum(`${m[1]} − ${m[1] - m[2]}`, `That is ${b(m[1] - m[2])} jumps. ${b(m[1] - m[2] === +m[3] ? 'True.' : 'False.')}`)];
      m = /counts back in 2s/.test(Q.W) && Q.K.match(/^(\d+)\. It should be (\d+)/); if (m) return [sum(`${+m[2] + 2} − 2`, `It should be ${b(m[2])}, not ${m[1]}.`)];
      m = /has (\d) tens\. 1 more than my number/.exec(Q.W); if (m) return [sum(`${m[1]}0 + 1`, `1 more than ${b(m[1] + '0')} has 1 one. The number is ${b(m[1] + '0')}.`)];
      m = all(Q.W, 'Double (\\d)(?!\\d)'); if (m.length && /match|complete/i.test(Q.W)) return uniq(m.map(x => x[1])).map(d => sum(`${d} + ${d}`, `Double ${d} is ${b(2 * d)}.`));
      if (/to 1 less/i.test(Q.W) && (m = all(Q.K, '(\\d+) \\w+ to (\\d+)')).length && m.every(x => x[1] - x[2] === 1)) return m.map(x => sum(`${x[1]} − 1`, `1 less than ${x[1]} is ${b(x[2])}.`));
      if (/match/i.test(Q.W) && (m = all(Q.K, '10 and (\\d) to (\\d\\d)')).length && m.every(x => 10 + +x[1] === +x[2])) return m.map(x => sum(`10 + ${x[1]}`, `Match it to ${b(x[2])}.`));
      if (/same number of spots/.test(Q.W) && (m = Q.K.match(/^(\d) and (\d), and (\d) and (\d) \(both (\d+)\)/))) return [sum(`${m[1]} + ${m[2]}`), sum(`${m[3]} + ${m[4]}`, `Both make ${b(m[5])}.`)];
      if (CNT.includes(Q.k)) { const K = t => +t <= 20 ? show(+t) : null; if ((m = Q.K.match(/^(\d+) (?:beads \(|dots drawn on|boxes colored)/)) && !/more dots/.test(Q.W)) return [K(m[1])];
        if (/^\W*(?:match|sort)/i.test(Q.W) && !/hand|partner|dominoes|same amount/.test(Q.W) && (m = uniq(all(Q.K, '(?: to |: ?)(?:the ten frame of )?(\\d+)(?=[;,.]|\\s*$)').map(x => x[1]))).length > 1) return m.map(t => show(+t, `Match it to ${b(t)}.`));
        if ((m = Q.K.match(/^Both are (\d+)\. They look different/))) return [show(+m[1], `Both pictures have ${b(m[1])}.`)]; }
      return null; },
    // where an arrow is: "The arrow is before halfway: about 13", "Dawood puts 109 here", "It could be 41, 42, 43 or 44"
    Q => { if (Q.k !== 'numberline') return null; const A = +Q.c.from, Z = +Q.c.to, g = Z - A, p = Math.pow(10, Math.floor(Math.log10(g) + 1e-9)), mk = (v, m, fin) => v > A && v < Z ? [{ x: txt(v), t: `Where does ${txt(v)} go?`, n: [A, Z], v: [v], a: txt(v), lead: 'Look at the line.', fin, only: 1, set: [{ from: A, to: Z, step: g / p === 1 ? p / 10 : p, labels: 'ends', place: { v, m } }] }] : null;
      let m = Q.K.match(/The arrow is .*about (\d+)/); if (m) return mk(+m[1], 'arrow', `The arrow does not show ${(Q.W.match(/shows (\d+)/) || [])[1]}.`); m = Q.W.match(/puts ([\d,]+) here\. Is \w+ right/); if (m) return mk(num(m[1]), 'put'); m = Q.W.match(/what could \w+ number be|’s number is about/i); if (m) { const K = nums(Q.K.replace(/\(.*$/, '')); return K.length ? mk(K[Math.floor((K.length - 1) / 2)], 'arrow', K.length > 1 ? `Other numbers close to it are right too.` : '') : null; } return null; },
    // the key's own worked sums, when nothing else fits: "9 + 1 + 5 = 15", "120 ÷ 3 = 40", "48 ÷ 8 = 6; 8 + 6 + 8 + 6 = 28"
    Q => { if (/missing digit|do not work it out|rounds to|pattern|circle all|for each one/i.test(Q.W) || /^\d+ \(.*\) and \d+ \(/.test(Q.K)) return null; const L = uniq(all(Q.K, '(?<![\\d/.,])(?<![+−×÷=]\\s?)(' + X + ')\\s*=\\s*(?:QR )?(' + N + ')(?![\\d/%]|\\s*[+−×÷r])').filter(m => same(val(m[1]), num(m[2])) && !/^0 \+/.test(m[1])).map(m => m[1])), z = Q.K.match(re('·\\s*(' + N + ')\\s*$')); if (z && !L.some(x => same(val(x), num(z[1])))) return null; if (/True|Yes/.test(Q.W) && opts0(Q.W) && L.every(x => /[+−]/.test(x) && Math.max(...nums(x)) < 10)) return null; return L.length && L.length < 5 ? L.map(x => sum(x)) : null; },
    // the last few, one kind each
    Q => { const W = Q.W, K = nums(Q.K); let m = W.match(/This number line ends at (\d+)/); if (m && Q.k === 'numberline' && K.length) { const z = K[K.length - 1], L = Q.c.labels, a = Array.isArray(L) && L[L.length - 1]; if (a && z !== +m[1]) return [sum(`${a} + ${z - a}`, `The line ends at ${b(z)}, not ${m[1]}. ${b('False.')}`)]; }
      m = W.match(/needs (\d+) (\w+)\. \w+ has (\d+) boxes\. Each box has 10 /); if (m) return [sum(`${m[1]} − ${m[3]}0`, `${m[3]} boxes is ${m[3]}0. ${b(m[1] - m[3] * 10)} more ${m[2]}.`)];
      m = W.match(re('closer to (' + N + ')\\? (' + N + ' \\+ ' + N + ') = a\\) (' + N + ') b\\) (' + N + ')')); if (m) return [sum(m[2], `Circle ${b(same(val(m[2]), num(m[3])) ? m[3] : m[4])}. It is closer to ${m[1]}.`)];
      m = W.match(/set out correctly for ([\d.]+ − [\d.]+)\?/); if (m && /^[AB]:/.test(Q.K)) return [sum(m[1], `The points line up. ${b(Q.K[0])} is set out correctly.`)];
      m = W.match(/area of (\d+) (?:cm|m)². It is (\d+) (cm|m) long\. Find its perimeter/); if (m) { const w = m[1] / m[2]; return [sum(`${m[1]} ÷ ${m[2]}`, `It is ${w} ${m[3]} wide. Perimeter: ${m[2]} + ${w} + ${m[2]} + ${w} = ${b(2 * m[2] + 2 * w)} ${m[3]}.`, { whole: 1 })]; }
      m = /Cross out 1 /.test(W) && Q.K.match(/crossed out; (\d+) \w+ left/); if (m) return [sum(`${+m[1] + 1} − 1`, `Cross out 1. ${b(m[1])} left.`)];
      m = W.match(/(\d+) counters only make equal groups/); if (m) return [sum(`${m[1]} ÷ 5`, `${m[1]} also makes equal groups of 5. ${b('No.')}`)];
      m = W.match(/Write 3 different additions/) && all(Q.K, '(\\d+ \\+ \\d+)').slice(0, 3); if (m && m.length === 3) return m.map((x, i) => sum(x[1], `${['One way.', 'Another way.', 'One more way.'][i]}`));
      m = W.match(/Find 2 arrays/) && all(Q.K, '(\\d+ × \\d+)').map(x => x[1]); if (m && m.length > 2) return [sum(m[0], 'One array.'), sum(m[2], 'Another array.')];
      const cmp = (a, L, sg) => { const D = L.filter(v => v !== a).map(v => { const g = a < v ? '<' : a > v ? '>' : '='; return { x: `${a} ${v}`, t: `${a} ${v}`, n: [a, v], v: [], sg: g, a: `${a} ${g} ${v}`, lead: 'Write <, > or =.', fin: g === sg ? `${b('Yes.')} Circle ${v}.` : `${b('No.')} Not ${v}.` }; }); if (D.length && L.includes(a)) D[D.length - 1].fin += ` ${a} and ${a} are the same. Not ${a}.`; return D; };;
      m = W.match(/make it true\. (\d) < ([\d ]+)$/); if (m) return cmp(+m[1], nums(m[2]), '<');
      m = W.match(/^(?:\W*)(\d+) is greater than my number\. Circle the numbers it could be\. ([\d ]+)$/); if (m) return cmp(+m[1], nums(m[2]), '>');
      return null; },
    // 41 problems no tool had steps for (Tim, 23 Dec: "keep going on everything"): numbers inside the picture, points on a line, percents
    pw(Q => { const W = Q.W, X = Q.X, K = Q.K, k = Q.k, c = Q.c; let m;
      // a point on a line of equal parts
      const read = (f, d, fin, from = 0, to = 1) => { const v = num(f); return { x: f, t: 'Which fraction is at the point?', n: [], v: [v], a: f, lead: 'Read the point.', fin, only: 1, whole: 1, set: [{ from, to, den: d, labels: 'ends', marks: [{ at: f, show: '?', answer: f }] }] }; };
      // one point, two names: count the spaces on each line (g5: "Write the point two ways": line A in sixths, line B in thirds)
      if (/^Write the point two ways\.$/.test(W)) { const q = K.match(/^(\d+)\/(\d+) = (\d+)\/(\d+)$/) || (c.dens && c.dens.length === 2 && String((c.marks || [])[0] && (c.marks[0].at || c.marks[0])).match(/^(\d+)\/(\d+)$/) || ((c.marks || [])[0] || {}).answer && String(c.marks[0].answer).match(/^(\d+)\/(\d+)$/));
        if (q) { const n = +q[1], d = +q[2], g = gcd(n, d), a = q[3] ? +q[3] : n / g, e = q[4] ? +q[4] : d / g; if (n * e !== a * d || d === e) return null;
          if (k === 'numberline') return [read(`${n}/${d}`, d, `Line A has ${d} equal spaces. The point is ${b(`${n}/${d}`)}.`), read(`${a}/${e}`, e, `Line B has ${e} equal spaces. It is the same point. So ${b(`${n}/${d}`)} = ${b(`${a}/${e}`)}.`)].map(o => Object.assign(o, { ways: 1 }));
          if (/^fraction/.test(k)) return [Object.assign(eqv(n, d, a, e), { fin: 'Both name the same point on the line.' })]; } }
      if (k === 'numberline') {
        m = /number line\. Write the answer 2 ways/.test(W) && K.match(/^(\d+)\/(\d+) = (\d+) (\d+)\/\2$/); if (m) { const d = +m[2], w = +m[3], z = `${w} ${m[4]}/${d}`, e = Math.max(w + 1, +c.to || 0); return [read(`${m[1]}/${d}`, d, `There are ${b(m[1])} equal jumps.`, 0, e), read(z, d, `Go past ${b(w)} whole${w > 1 ? 's' : ''}. So ${m[1]}/${d} = ${b(z)}.`, 0, e)].map(o => Object.assign(o, { ways: 1 })); }
        m = /because there are \d marks|says the point is/.test(W) && W.match(/at (\d+\/\d+)|point is (\d+\/\d+)/); if (m && /intervals/.test(K)) { const q = K.match(/(\d+)\/(\d+)/), w = m[1] || m[2]; if (q) return [read(q[0], +q[2], `Count the spaces: ${b(q[2])}. The point is ${b(q[0])}, not ${w}. ${b('No.')}`)]; }
        m = W.match(/red line is the midpoint\. Find (\d+) (\d+)\/(\d+)/); if (m) return [read(`${m[1]} ${m[2]}/${m[3]}`, +m[3], `The midpoint is ${m[1]} ${m[3] / 2}/${m[3]}. So it is ${b(m[2] < m[3] / 2 ? 'left' : 'right')} of the midpoint.`, +m[1], +m[1] + 1)];
        m = W.match(/Which letter shows (\d+ (\d+)\/(\d+))/); if (m && /^[A-Z]\b/.test(K)) return [read(m[1], +m[3], `Letter ${b(K[0])} is at ${m[1]}.`, +c.from, +c.to)];
        m = W.match(/^Convert (\d+)\/(\d+) by dividing/); if (m) { const w = Math.floor(m[1] / m[2]), r = m[1] % m[2]; return [read(`${w} ${r}/${m[2]}`, +m[2], `${m[1]} ÷ ${m[2]} = ${b(w)} r ${b(r)}. So ${m[1]}/${m[2]} = ${b(`${w} ${r}/${m[2]}`)}.`, w, w + 1)]; }
        m = W.match(/line is in eighths\. Draw an arrow at (\d+)\/16/); if (m) return [read(`${m[1]}/16`, 16, `It is halfway between ${b((m[1] - 1) / 2 + '/8')} and ${b((+m[1] + 1) / 2 + '/8')}.`)];
        m = W.match(/product that is greater than (\d+)\./); if (m) { const L = uniq(all(W.slice(W.indexOf(m[0]) + m[0].length), '\\d+/\\d+ × \\d+').map(x => x[0])); return L.length > 1 ? L.map(x => { const f = x.split(' ')[0], up = num(f) > 1; return read(f, +f.split('/')[1], `${f} is ${up ? 'more' : 'less'} than 1, so ${x} is ${b(up ? 'greater' : 'less')} than ${m[1]}.${up ? ` Circle ${x}.` : ''}`, 0, 2); }) : null; }
        if (/1\/2 = 1 ÷ 2 = 0\.5/.test(W)) return [read('1/2', 2, `1/2 is halfway to 1. 0.5 is halfway too. ${b('True.')}`), read('5/8', 8, `5/8 is less than 1. 1.6 is more than 1. ${b('False.')}`), read('4/10', 10, `2/5 = 4/10 = ${b('0.4')}. ${b('True.')}`)];
        const near = (v, r, p, fin, set) => ({ x: txt(v), t: `Round ${txt(v)} to the nearest ${p}.`, n: [v], v: [r], a: txt(r), lead: 'Round it.', fin, only: set ? 1 : 0, set });
        m = W.match(/rounds to ([\d.]+)\. Find the smallest and the largest/); if (m) { const z = nums(K), r = +m[1], S1 = v => ({ from: c.from, to: c.to, step: .01, decimals: 2, labels: c.labels, marks: [v] }); if (z.length === 2) return [near(z[0], r, 'tenth', `Less than ${z[0]} rounds down. So ${b(z[0])} is the smallest.`, [S1(z[0])]), near(z[1], r, 'tenth', `${txt(z[1] + .01)} rounds up. So ${b(z[1])} is the largest.`, [S1(z[1])])]; }
        m = W.match(/rounds to ([\d,]+) \(nearest ([\d,]+)\)/); if (m) { const z = nums(K), r = num(m[1]); if (z.length === 2) return [near(z[0], r, m[2], `Less than ${txt(z[0])} rounds down. So ${b(txt(z[0]))} is the smallest.`), near(z[1], r, m[2], `${txt(z[1] + 1)} rounds up. So ${b(txt(z[1]))} is the greatest.`)]; }
        m = W.match(/^([\d,]+) is between and \.$/); if (m) { const v = num(m[1]), A = Math.floor(v / 1000) * 1000; return [{ x: m[1], t: `Where does ${m[1]} go?`, n: [A, A + 1000], v: [v], a: m[1], lead: 'Look at the line.', fin: `${m[1]} is between ${b(txt(A))} and ${b(txt(A + 1000))}.`, only: 1, set: [{ from: A, to: A + 1000, step: 100, labels: 'ends', place: { v, m: 'put' } }] }]; }
        // numbers below zero, one jump at a time
        const hop = (a, d, fin, from, to) => { const z = a + d, F = v => String(v).replace('-', '−'); return { x: `${F(a)} ${d < 0 ? '−' : '+'} ${Math.abs(d)}`, t: '', n: [Math.abs(a), Math.abs(d)], v: [Math.abs(z)], a: F(z), lead: 'Jump on the line.', fin, only: 1, set: [{ from, to, step: 1, labels: 'all', place: { hop: [a, d], v: z, m: 'hop' } }] }; };
        m = /counts forwards? in (\d+)s/.exec(W); if (m) { const L = (W.match(/“([^”]*?) counts/) || ['', ''])[1].split(',').map(t => +t.trim().replace('−', '-')); if (L.length > 2 && L.every(Number.isFinite)) return L.slice(0, -1).map((a, i) => hop(a, +m[1], i === L.length - 2 ? `Every jump is +${m[1]}. ${b('True.')}` : `The next number is ${b(String(L[i + 1]).replace('-', '−'))}. That fits.`, L[0], L[L.length - 1])); }
        if (/counts down: “2, 1, 0, −10\.”/.test(W)) return [hop(0, -1, `After 0 comes ${b('−1')}, not −10. ${b('False.')}`, -10, 2)];
        if (/−5 > −3 True/.test(W)) return [{ x: '−5, −3', t: '', n: [5, 3], v: [], a: '−5 < −3', lead: 'Compare.', fin: `So −5 > −3 is ${b('false')}.`, only: 1, set: [{ from: -8, to: 8, step: 1, labels: 'all', place: { vs: [-5, -3], m: 'cmp' } }] }, hop(-2, 6, `So −2 + 6 = 4 is ${b('true')}.`, -8, 8), hop(0, -7, `So 0 − 7 = −7 is ${b('true')}.`, -8, 8)];
        m = K.match(/^(\d+)\. Huda should color (\d+)/); if (m) return [sum(`${m[2] - 2} + 2`, `Huda should color ${b(m[2])}, not ${m[1]}.`)];
        m = W.match(/counts back from (\d+) to (\d+)\./); if (m) { const L = nums(K); return [sum(`${m[1]} − ${m[1] - m[2]}`, `Noor says each number on the way. Circle ${L.slice(0, -1).map(b).join(', ')} and ${b(L[L.length - 1])}.`)]; }
        m = W.match(/says the start is (\d+)\./) && K.match(/Count back from (\d+): .*The start is (\d+)/); if (m) return [sum(`${m[1]} − ${m[1] - m[2]}`, `The start is ${b(m[2])}. ${b('No.')}`)];
      }
      // fractions as bars
      m = X.match(/Complete\..*?(\d)(\d)=(\d+)$/) || /fraction wall\. Complete/.test(W) && K.match(/^(\d+)\/(\d+)$/); if (/fraction wall\. Complete/.test(W) && /^fraction/.test(k) && c.dens && c.shade) { const d = +Object.keys(c.shade)[0], n = c.shade[d], q = K.match(/^(\d+)\/(\d+)$/); if (q && n * q[2] === d * q[1]) return [Object.assign(eqv(n, d, +q[1], +q[2]), { fin: `So the missing number is ${b((X.match(/(\d+)\D*$/) || [])[1] === q[2] ? q[1] : q[2])}.` })]; }
      m = /improper fractions\.” Is/.test(W) && uniq(all(X, '(\\d+)/(\\d+)').map(x => x[0])); if (m && k === 'mixedfrac') { const A = m.filter(f => num(f) >= 1), I = A.filter(f => num(f) > 1), E = A.filter(f => num(f) === 1); return I.map((f, i) => { const [n, d] = f.split('/').map(Number), w = Math.floor(n / d), r = n % d, z = r ? `${w} ${r}/${d}` : String(w); return { x: f, t: `Write ${f} as a mixed number.`, n: [n / d], v: [num(z)], a: z, lead: 'Make wholes.', fin: `${f} is more than 1 whole. It is improper.${i === I.length - 1 ? `${E.map(f => ` ${f} is 1 whole. It is improper too.`).join('')} That is ${b(A.length)}. ${b('No.')}` : ''}` }; }); }
      m = W.match(/Circle the fractions equivalent to (\d+)\/(\d+) \.?/); if (m && /^fraction/.test(k)) { const L = uniq(all(X.slice(X.indexOf(m[0]) + m[0].length), '(\\d+)/(\\d+)').map(x => x[0])), g = gcd(+m[1], +m[2]), p = m[1] / g, q = m[2] / g; return L.length > 1 ? L.map(f => { const [n, d] = f.split('/').map(Number), h = gcd(n, d), u = n / h, v = d / h, ok = u === p && v === q, z = d > 100 ? Array.from({ length: h }, (_, i) => i + 1).find(z => h % z === 0 && d / z <= 100) || 1 : 1, D = d / z, N = n / z;
          const o = h === 1 ? (ok ? eqv(n, d, +m[1], +m[2]) : eqv(+m[1], +m[2], n, d)) : eqv(u, v, N, D); return Object.assign(o, { fin: `${z > 1 ? `Divide both by ${z}: ${f} = ${N}/${D}. ` : ''}${ok ? b('Yes.') : b('No.')} ${f} is ${ok ? '' : 'not '}equal to ${m[1]}/${m[2]}.` }); }) : null; }
      if (/greater numerator is the greater fraction/.test(W) && k === 'fractionbar') return [{ x: '2/5, 3/5', t: 'Compare 2/5 and 3/5.', n: [2 / 5, 3 / 5], v: [], a: '2/5 < 3/5', lead: '', fin: `More parts is greater. ${b('True.')}` }];
      m = W.match(/Each part|equal parts\. Find each part/) && W.match(/bar is 100%\. It has (\d+) equal parts/); if (m) return [Object.assign(eqv(1, +m[1], 100 / m[1], 100), { fin: `Each part is ${b(100 / m[1] + '%')}.`, whole: 1 })];
      if (/^Match the equal cards/.test(W) && /25%/.test(K) && /^fraction/.test(k)) return all(K, '(\\d+)/(\\d+) = ([\\d.]+) = (\\d+)%').map(x => Object.assign(eqv(+x[1], +x[2], +x[4], 100), { fin: `${x[1]}/${x[2]} = ${b(x[3])} = ${b(x[4] + '%')}.` }));
      // percents on the 100 grid
      if (k === 'decimalgrid') { if (/ways to make 80%/.test(W)) return [['0.2 + 0.6', '4 × 20% = 80%', 1], ['1 − 0.2', '100% − 20% = 80%', 1], ['0.5 + 0.3', '50% + 30% = 80%', 1]].map(([x, t]) => sum(x, `${b('Yes.')} ${t}.`)).concat(sum('0.05 + 0.03', `8 × 1% = 8%, and 8% is 0.08. ${b('No.')} It is not 80%.`));
        if (/equal to 75%\./.test(W)) return [Object.assign(eqv(3, 4, 75, 100), { fin: `75/100 is ${b('75%')} and ${b('0.75')}. Circle 0.75, 3/4 and 75/100. 7.5 is too big. 0.075 is too small.` })];
        if (/^Complete the table/.test(W) && /^50%; 3\/10 ; 0\.25$/.test(K)) return [[1, 2, 50], [3, 10, 30], [1, 4, 25]].map(([n, d, h]) => Object.assign(eqv(n, d, h, 100), { fin: `${n}/${d} = ${b(h / 100)} = ${b(h + '%')}.` }));
        if (/^10 tenths: is it/.test(W)) return [sum('0.9 + 0.1', `10 tenths make ${b('1')} whole. Circle ${b('1')}.`)]; }
      // small ones
      m = /^Subtract\.$/.test(W) && X.replace(/^Subtract\./, '').match(/1 \d \d −/g); if (m && m.length === nums(K).length) { const L = m.map(t => t.match(/\d/g)).map(t => [+(t[0] + t[1]), +t[2]]); if (L.every(([a, d], i) => a - d === nums(K)[i])) return L.map(([a, d]) => sum(`${a} − ${d}`)); }
      m = /pieces are hidden/.test(W) && W.match(/number is (\d+)/), m = m && [m, K.match(/(\d) hundreds?, (\d) tens?, (\d) ones? are hidden/)]; if (m && m[1]) { const T = +m[0][1], h = +(m[1][1] + m[1][2] + m[1][3]); return [miss(T - h, T, `Hidden: ${[['hundred', 1], ['ten', 2], ['one', 3]].map(([w, i]) => `${b(m[1][i])} ${w}${m[1][i] === '1' ? '' : 's'}`).join(', ')}.`)]; }
      m = /cross a 10/.test(W) && k === 'tenframe' && opts(Q); if (m && m.length > 1 && m.every(x => /^\d+ − \d$/.test(x))) return m.map(x => { const [a, d] = nums(x), o = a % 10, y = o < d; return sum(`${10 + o} − ${d}`, `${x} works the same way. ${y ? `${b('Yes.')} It crosses a 10.` : `${b('No.')} It does not cross a 10.`}`, { whole: 1 }); });
      m = W.match(/make (\d+) equal rows with (\d+) counters/); if (m) { const lo = Math.floor(m[2] / m[1]); return [sum(`${m[1]} × ${lo}`, `${m[1]} rows of ${lo} use ${m[1] * lo}. ${b(m[2] - m[1] * lo)} are left.`), sum(`${m[1]} × ${lo + 1}`, `${m[1]} rows of ${lo + 1} need ${m[1] * (lo + 1)}. We have ${m[2]}. ${b('No.')}`)]; }
      if (/Multiply all the cards/.test(W) && /product is 0/.test(K)) return [sum(k === 'equalgroups' ? '3 × 0' : '3 × 0', `One card is 0. So the product of all the cards is ${b(0)}.`)];
      if (/1 more than a multiple of 11 and 1 less than a factor of 48/.test(W) && k === 'array') return [sum('2 × 11', `1 more is ${b(23)}.`), sum('2 × 24', `24 is a factor of 48. 1 less is ${b(23)}. 23 is prime.`)];
      m = W.match(/^Write (\d+)\/(\d+) in simplest form/); if (m) { const g = gcd(+m[1], +m[2]); return g > 1 ? [sum(`${m[1]} ÷ ${g}`, `The top number is ${b(m[1] / g)}.`), sum(`${m[2]} ÷ ${g}`, `The bottom number is ${b(m[2] / g)}. So ${m[1]}/${m[2]} = ${b(`${m[1] / g}/${m[2] / g}`)}.`)] : null; }
      if (/^Circle the number ten\./.test(W)) return [show(10, `This is ${b(10)}. Circle ${b(10)}.`)];
      m = W.match(/^(\d) tens\. Count in 10s\.$/); if (m) return [{ x: `${m[1]} tens`, t: 'How many?', n: [], v: [m[1] * 10], a: String(m[1] * 10), lead: 'Count the tens.', fin: '' }];
      m = /^Match each double/.test(W) && all(K, 'Double (\\d+) → (\\d+ \\+ \\d+)'); if (m && m.length > 1) return m.map(x => sum(x[2], `${x[2]} is Double ${b(x[1])}.`, { set: [{ n: 2 * x[1], layout: 'domino', parts: [+x[1], +x[1]] }] }));
      if (/remainder of 1 when you divide by 5/.test(W)) return [sum('1 × 5', `Then 1 more is 6. Numbers that end in ${b(6)} have 1 left: ${b('4,326')}.`), sum('2 × 5', `Then 1 more is 11. Numbers that end in ${b(1)} have 1 left: ${b('6,781')} and ${b('3,551')}.`)];
      // A: 3/4 of a number is 30. B: 5/6 of a number is 30. Which whole is greater?
      m = /Which whole is greater/.test(W) && all(W, '([A-D]): (\\d+)/(\\d+) of a number is (\\d+)'); if (m && m.length === 2) { const L = m.map(x => ({ n: x[1], q: [+x[2], +x[3], +x[4]], T: x[4] / x[2] * x[3] })), z = L[0].T > L[1].T ? L[0] : L[1], y = z === L[0] ? L[1] : L[0]; return L.every(l => Number.isInteger(l.q[2] / l.q[0])) && L[0].T !== L[1].T ? L.map((l, i) => ({ x: `${l.n}: ${l.q[0]}/${l.q[1]}`, t: `${l.q[0]}/${l.q[1]} of a number is ${l.q[2]}. Find the whole.`, n: l.q, v: [l.T], a: String(l.T), lead: '', fin: i ? `${z.T} is more than ${y.T}. ${b(z.n)} is greater.` : '', set: [k === 'barbuilder' ? { story: `${l.q[0]}/${l.q[1]} of a number is ${l.q[2]}. Find the whole.`, target: { mode: 'equal', groups: l.q[1], each: l.q[2] / l.q[0], total: '?', answer: l.T } } : k === 'barmodel' ? { groups: l.q[1], each: l.q[2] / l.q[0], answer: l.T } : { total: l.q[2], groups: l.q[1] }] })) : null; }
      return null; }),
  ];
  // the closing line of a problem that a rule above only works out: what the sum tells us about the question
  const CLOSE = [
    Q => { const m = Q.W.match(/^Is (\d+) × (\d+) more or less than ([\d,]+)\?/); if (!m) return ''; const T = num(m[3]), v = m[1] * m[2], up = [m[1], m[2]].map(n => Math.round(n / 10) * 10); if (up[0] * up[1] !== T || v === T) return ''; const less = +m[1] < up[0] && +m[2] < up[1], more = +m[1] > up[0] && +m[2] > up[1]; return less || more ? `${m[1]} and ${m[2]} are both ${less ? 'smaller' : 'greater'}. So ${m[1]} × ${m[2]} is ${b(less ? 'less' : 'more')} than ${m[3]}.` : ''; },
    Q => { const m = /How much more fills the whole\?/.test(Q.W) && Q.K.match(/Not shaded: \d+ tenths = (0\.\d)/); return m ? `${m[1] === '0.1' ? '1 tenth is' : `${m[1] * 10} tenths are`} not shaded: ${b(m[1])}. Together they make ${b(1)} whole.` : ''; },
    Q => /sum of 2 odd numbers is even/.test(Q.W) && /^always/i.test(Q.K) ? `The 2 odd ones make a pair. The sum is ${b('always')} even.` : '',
  ];
  window.AwsajProbParts = { rules: Q => { const out = []; RULES.forEach(r => { let L = null; try { L = few(r(Q)); } catch (e) { L = null; } if (L) out.push(L); });
    const end = CLOSE.reduce((t, f) => { try { return t || f(Q); } catch (e) { return t; } }, ''); if (end) out.forEach(L => { const z = L[L.length - 1]; if (!z.fin) L[L.length - 1] = Object.assign({}, z, { fin: end }); }); return out; } };
}());
