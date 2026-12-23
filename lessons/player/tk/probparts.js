/* Problems no tool had steps for, read again as small sums a tool can already teach (Tim, 23 Dec: "no errors, bugs,
   omissions or gaps"). "Circle all that make 13. 9 + 4, 7 + 5" becomes the parts 9 + 4 and 7 + 5, each worked through in
   the tool, and the last step says if it fits ("Yes. It makes 13."). tk.js (partsOf) asks for these only when the tool's own
   demo has no plan, and shows them only when the tool's words have every number of the part and its answer.
   A rule: (Q) -> [part] or null. Q = { W the words, X the words with the picture's own numbers spaced out, K the answer key }.
   A part: { x its name, t the small problem's text, n its numbers, v its answers, a the answer text, lead, fin (closing line) } */
(function () {
  'use strict';
  const N = '(?:\\d+ \\d+/\\d+|\\d+/\\d+|\\d{1,3}(?:,\\d{3})+(?:\\.\\d+)?|\\d+(?:\\.\\d+)?)', X = N + '(?:\\s*[+−×÷]\\s*' + N + ')+';
  const re = (s, f) => new RegExp(s, f), all = (t, s) => [...String(t).matchAll(re(s, 'g'))];
  const num = t => { const s = String(t).replace(/,/g, '').trim(), m = s.match(/^(?:(\d+) )?(\d+)\/(\d+)$/); return m ? (+m[1] || 0) + m[2] / m[3] : parseFloat(s); };
  const nums = t => (String(t).match(re(N, 'g')) || []).map(num), same = (a, b) => Math.abs(a - b) < 1e-9;
  const val = t => { const q = String(t).match(re(N + '|[+−×÷]', 'g')) || [], x = [num(q[0])]; for (let i = 1; i < q.length; i += 2) { const b = num(q[i + 1]); if (q[i] === '×') x[x.length - 1] *= b; else if (q[i] === '÷') x[x.length - 1] /= b; else x.push(q[i] === '+' ? b : -b); } return x.reduce((a, b) => a + b, 0); };
  const txt = v => Number.isInteger(v) ? v.toLocaleString('en-US') : String(+v.toFixed(6)), b = x => `<b>${x}</b>`;
  // a sum with its answer open
  const sum = (x, fin, o) => { const v = val(x); return Object.assign({ x, t: x + ' =', n: nums(x), v: [v], a: txt(v), lead: 'Work out.', fin }, o); };
  // a missing part: 27 + ? = 30
  const miss = (a, t, fin) => ({ x: `${txt(a)} + ? = ${txt(t)}`, t: `${txt(a)} + ? = ${txt(t)}`, n: [a, t], v: [+(t - a).toFixed(6)], a: txt(+(t - a).toFixed(6)), lead: 'Find the missing part.', fin });
  const uniq = L => L.filter((x, i) => L.indexOf(x) === i), few = L => L && L.length && L.length <= 8 && L.every(Boolean) ? L : null;
  // the choices on the page: every sum with no answer after it
  const opts = Q => { const f = t => uniq(all(t, '(?<![\\d/.,])(?<![+−×÷(=]\\s?)(' + X + ')(?![\\d/]|[,.]\\d|\\s*[=+−×÷)])').map(m => m[1])); const a = f(Q.W), c = f(Q.X); return c.length > a.length ? c : a; };
  // is x's ones (or tens) part 10 or more (+), or too small (−)?
  const cross = (x, p) => { const n = nums(x), d = v => Math.floor(v / p) % 10; if (n.length !== 2 || !n.every(Number.isInteger)) return null; return { plus: /\+/.test(x), a: d(n[0]), b: d(n[1]), yes: /\+/.test(x) ? d(n[0]) + d(n[1]) > 9 : d(n[0]) < d(n[1]) }; };

  const RULES = [
    // "Look at the ones. Circle the additions that need an exchange." / "Circle all that cross a 10."
    Q => {
      if (!/exchange|cross a 10/i.test(Q.W) || /missing digit/i.test(Q.W)) return null; const o = opts(Q); if (o.length < 2) return null;
      const two = /across a 100|2 exchanges/i.test(Q.W);
      return o.map(x => { const c = cross(x, 1), t = cross(x, 10); if (!c) return null;
        const say = c.plus ? `Ones: ${c.a} + ${c.b} = ${b(c.a + c.b)}.` : `Ones: ${c.a} − ${c.b}.`, k = (c.yes ? 1 : 0) + (t && t.yes ? 1 : 0);
        return sum(x, /2 exchanges/i.test(Q.W) ? `${b(k)} ${k === 1 ? 'exchange' : 'exchanges'}.` : two ? (c.yes ? `${say} The exchange is across a ${b(10)}.` : `The exchange is across a ${b(100)}.`) : `${say} ${c.yes ? 'It needs an exchange.' : 'No exchange.'}`); });
    },
    // "Circle all that make 13." "Which is equal to 93?" "Which is NOT a bond to 100?"
    Q => {
      const m = Q.W.match(re('\\b(?:makes?|equals?|equal to|same as|bonds? to|answer of|total of|ways to make)\\s+(?:the number\\s+)?(' + N + ')(?!\\s*[+−×÷/%]|\\d)', 'i')); if (!m) return null;
      const T = num(m[1]), o = opts(Q).filter(x => x !== m[1]); if (o.length < 2) return null;
      return o.map(x => { const ok = same(val(x), T); return sum(x, ok ? `${b('Yes.')} It makes ${b(m[1])}.` : `${b('No.')} It does not make ${b(m[1])}.`); });
    },
    // "45 = 30 + 15 True False", “9 × 0 = 9.” Yes No
    Q => {
      if (!/\bTrue\b|\bYes\b|\bright\b|\bcorrect\b|mistake/i.test(Q.W)) return null;
      const L = all(Q.W, '(?<![\\d/.,])(?<![+−×÷(=]\\s?)(?:(' + N + ')\\s*=\\s*(' + X + ')|(' + X + ')\\s*=\\s*(' + N + '))(?![\\d/]|[,.]\\d|\\s*[+−×÷)=])').map(m => ({ x: m[2] || m[3], r: m[1] || m[4] }));
      if (!L.length) return null; const claim = !/True/.test(Q.W);
      return L.map(o => { const v = val(o.x), ok = same(v, num(o.r)); return sum(o.x, `So ${o.x} = ${o.r} is ${b(ok ? (claim ? 'right' : 'true') : claim ? 'not right' : 'false')}.`); });
    },
    // "9² = 81 True False"
    Q => { const L = all(Q.W, '(?<!\\d)(\\d+)²\\s*=\\s*(\\d+)(?!\\d)'); return L.length ? L.map(m => sum(`${m[1]} × ${m[1]}`, `${m[1]}² means ${m[1]} × ${m[1]}. So ${m[1]}² = ${m[2]} is ${b(m[1] * m[1] === +m[2] ? 'true' : 'false')}.`)) : null; },
    // "Write the next 10. 27 →"
    Q => { if (!/next 10\b/i.test(Q.W)) return null; const L = all(Q.W, '(\\d+)\\s*→').map(m => +m[1]); return L.map(a => { const t = (Math.floor(a / 10) + 1) * 10; return miss(a, t, `The next 10 after ${b(a)} is ${b(t)}.`); }); },
    // "47 = 4 tens and _ ones. 47 = 3 tens and _ ones"
    Q => { const L = all(Q.W, '(?<!\\d)(\\d{2}) = (\\d) tens and (?:one\\b|ones\\b)').map(m => [+m[1], +m[2]]); if (!L.length) return null;
      return L.map(([t, k]) => miss(k * 10, t, `${b(t)} = ${b(k)} tens and ${b(t - k * 10)} ${t - k * 10 === 1 ? 'one' : 'ones'}.`)); },
    // "47 = 30 + _", "0.25 = 0.1 + _"
    Q => { const L = all(Q.W, '(?<![\\d.+−×÷] ?)(\\d[\\d,.]*\\d|\\d) = (\\d[\\d,.]*\\d|\\d) ?\\+(?! ?\\d)').map(m => [num(m[1]), num(m[2])]).filter(([t, a]) => a < t && nums(Q.K).some(k => same(k, +(t - a).toFixed(6)))); return L.length ? L.map(([t, a]) => miss(a, t)) : null; },
    // "Write the two parts. 0.73 = _ + _" (the key's own two parts)
    Q => { const m = Q.K.match(re('^(' + N + ') = (' + N + ') \\+ (' + N + ')(?!\\s*[+\\d])')); return m && re(m[1].replace('.', '\\.') + '\\s*=\\s*\\+').test(Q.W) ? [miss(num(m[2]), num(m[1]), `One way: ${m[1]} = ${b(m[2])} + ${b(m[3])}.`)] : null; },
    // the table "Amount, Half, Fourth": the key "8: half 4, fourth 2", "9: 3"
    Q => { if (!/table/i.test(Q.W) || !/half|third|fourth/i.test(Q.W)) return null; const P = all(Q.K, '(?<!\\d)(\\d+): (?:half )?(\\d+)(?:, fourth (\\d+))?'); if (!P.length) return null; const third = /a third/i.test(Q.W), out = [];
      P.forEach(m => { if (third) out.push(sum(`${m[1]} ÷ 3`, `A third of ${b(m[1])} is ${b(m[2])}.`)); else { out.push(sum(`${m[1]} ÷ 2`, `Half of ${b(m[1])} is ${b(m[2])}.`)); if (m[3]) out.push(sum(`${m[1]} ÷ 4`, `A fourth of ${b(m[1])} is ${b(m[3])}.`)); } }); return out; },
    // "Circle all the numbers that divide by 8 exactly / divisible by 5"
    Q => { const m = Q.W.match(/divi(?:de|sible) by (\d+)(?: exactly)?\.?\s+([\d, ]+)$/i); if (!m) return null; const d = +m[1];
      return nums(m[2]).map(a => { const q = Math.floor(a / d), r = a % d; return Object.assign(sum(`${a} ÷ ${d}`, r ? `${b('No.')} There are ${b(r)} left over.` : `${b('Yes.')} ${a} divides by ${d} exactly.`), r ? { v: [q, r], a: `${q} r ${r}` } : {}); }); },
    // "Write 4/6 = _/12"-like pairs with Yes or No: "× 3 and × 4. No."
    Q => { if (!/equivalent to (\d+\/\d+)/i.test(Q.W)) return null; const m = Q.W.match(/equivalent to (\d+)\/(\d+)\s*\.?(.*)$/i), F = all(m[3], '(\\d+)/(\\d+)'); if (F.length < 2) return null;
      return F.map(f => { const v = m[1] * f[2] / m[2]; return { x: `${m[1]}/${m[2]} = ?/${f[2]}`, t: `${m[1]}/${m[2]} = ?/${f[2]}`, n: [], v: [v], a: `${v}/${f[2]}`, lead: 'Find the equivalent fraction.', fin: v === +f[1] ? `${b('Yes.')} ${f[1]}/${f[2]} is equal to ${m[1]}/${m[2]}.` : `${b('No.')} ${f[1]}/${f[2]} is not equal to ${m[1]}/${m[2]}.` }; }); },
    // one sum in the words with a lot round it: "Find 16 + 24 + 35 + 12. Find a 10 in the ones."
    Q => { const m = Q.W.match(re('\\b(?:Find|Work out|Add|Subtract|Multiply|Divide)\\b[^.\\d]*(' + X + ')(?![\\d/]|[,.]\\d|\\s*[+−×÷(])')); if (!m) return null; const v = val(m[1]), k = nums(Q.K); return k.length && !k.some(a => same(a, v)) ? null : [sum(m[1])]; },
    // the key's own sums: "8 × 0 = 0", "10 − 3 = 7 pieces", "8 + 6 + 8 + 6 = 28"
    Q => { const L = all(Q.K, '(?<![\\d/.,])(?<![+−×÷(=]\\s?)(' + X + ')\\s*=\\s*(' + N + ')(?![\\d/]|\\s*[+−×÷])').filter(m => same(val(m[1]), num(m[2]))).map(m => m[1]); return L.length ? uniq(L).map(x => sum(x)) : null; },
  ];
  window.AwsajProbParts = { rules: Q => { const out = []; RULES.forEach(r => { let L = null; try { L = few(r(Q)); } catch (e) { L = null; } if (L) out.push(L); }); return out; } };
}());
