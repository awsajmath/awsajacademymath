/* The parts of a problem a tool worked only one of, read from the words and the answer key together (26 Dec: every Best tool works through
   its whole problem). "Find 10 less and 10 more than 32." is 32 − 10 and 32 + 10; "9 + 5 = , + 2 =" is 9 + 5 and 14 + 2.
   tk.js (partsOf) asks for these last, after ownparts.js and probparts.js, and only when the tool's own plan leaves out a number of the answer.
   A rule: (Q) -> [part, part ...] or null. Q = { W the words, K the answer key, k the tool }. Parts as in probparts.js, read from their own words (pw).
   A list with one part and line: 1 is the tool's own plan with the last line it was missing. Test: tests/keyparts_test.js */
(function () {
  'use strict';
  const N = '(?:\\d{1,3}(?:,\\d{3})+(?:\\.\\d+)?|\\d+(?:\\.\\d+)?)(?!/|,\\d)', X = N + '(?:\\s*[+−×÷]\\s*' + N + ')+', NB = '(?<![\\d/.,])';
  const num = t => parseFloat(String(t).replace(/,/g, '')), nums = t => (String(t).match(new RegExp(NB + N, 'g')) || []).map(num), near = (a, b) => Math.abs(a - b) < 1e-6, all = (t, s, f) => [...String(t).matchAll(new RegExp(s, 'g' + (f || '')))];
  const val = t => { const q = String(t).match(new RegExp(N + '|[+−×÷]', 'g')) || [], x = [num(q[0])]; for (let i = 1; i < q.length; i += 2) { const b = num(q[i + 1]); if (q[i] === '×') x[x.length - 1] *= b; else if (q[i] === '÷') x[x.length - 1] /= b; else x.push(q[i] === '+' ? b : -b); } return +x.reduce((a, b) => a + b, 0).toFixed(6); };
  const txt = v => Number.isInteger(v) ? v.toLocaleString('en-US') : String(+v.toFixed(6)), B = x => `<b>${x}</b>`, list = L => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1];
  const sum = (x, fin, o) => { const v = val(x); return Object.assign({ x, t: x + ' =', n: nums(x), v: [v], a: txt(v), lead: 'Work out.', fin: fin || '', pw: 1 }, o); };
  const flat = x => x.replace(/[\s,]/g, ''), whole = L => L.every(o => o.v.every(v => v >= 0 && (Number.isInteger(v) || /\./.test(o.x))));
  // the numbers a key asks for, without what stands in brackets
  const core = K => K.replace(/\([^()]*\)/g, ' ');
  const READ = /^(?:bundles|base10|pvchart|arrowcards)$/;
  // a number to read: the tool shows it with its own pieces
  const show = (v, fin) => ({ x: txt(v), t: '', n: [v], v: [], a: txt(v), lead: 'What number is shown?', fin: fin || '', pw: 1, only: 1, set: [{ tens: Math.floor(v / 10), ones: v % 10 }, { hundreds: Math.floor(v / 100), tens: Math.floor(v / 10) % 10, ones: v % 10 }, { a: v, op: 'show' }, { digits: v }, { n: v, split: true }].slice(v > 99 ? 1 : 0) });

  const RULES = [
    // "10 more than 23 is   10 less than 23 is   10 more than  is 43": and "Find 10 less and 10 more than 32."
    Q => {
      const L = all(Q.W, '\\b(10{0,3}) (more|less) than (?:' + NB + '(' + N + ')\\s*(?:is|=|:)|is (' + N + '))', 'i').map(m => [+m[1], m[2].toLowerCase(), m[3] && num(m[3]), m[4] && num(m[4])]);
      const f = Q.W.match(/\b(10{0,3}) (less|more) and \1 (more|less) than (\d+)/i); if (f && !L.some(l => l[3])) { L.length = 0; L.push([+f[1], f[2].toLowerCase(), +f[4]], [+f[1], f[3].toLowerCase(), +f[4]]); }
      if (L.length < 2) return null;
      return L.map(([d, w, a, r]) => { const up = w === 'more'; return a != null ? sum(`${txt(a)} ${up ? '+' : '−'} ${d}`, `${d} ${w} than ${txt(a)} is ${B(txt(up ? a + d : a - d))}.`) : sum(`${txt(r)} ${up ? '−' : '+'} ${d}`, `${d} ${w} than ${B(txt(up ? r - d : r + d))} is ${txt(r)}.`); });
    },
    // "47 +  = 50   75 +  = 80   = 11 × 5   5 × 0 =": a missing number in each sentence
    Q => {
      const re = NB + '(' + X + ')\\s*=(?!\\s*[\\d+−×÷])|' + NB + '(' + N + ')\\s*([+−×÷])\\s*=\\s*(' + N + ')(?!\\s*[+−×÷/])|(?<![\\d)]\\s*)([+−×÷])\\s*(' + N + ')\\s*=\\s*(' + N + ')(?!\\s*[+−×÷/])|' + NB + '(' + N + ')\\s*=\\s*(' + N + ')\\s*([+×])(?!\\s*\\d)|' + NB + '(' + N + ')\\s*=\\s*([+×])\\s*(' + N + ')|(?<![\\d)+−×÷]\\s*)=\\s*(' + X + ')(?!\\s*[=/])';
      const L = all(Q.W, re).map(m => {
        if (m[1]) return sum(m[1]); if (m[14]) return sum(m[14]);
        let a, op, t, back = 0; if (m[2]) [a, op, t] = [m[2], m[3], m[4]]; else if (m[5]) { [op, a, t] = [m[5], m[6], m[7]]; back = 1; } else if (m[8]) [t, a, op] = [m[8], m[9], m[10]]; else [t, op, a] = [m[11], m[12], m[13]];
        const A = num(a), T = num(t), say = v => back ? `${B(txt(v))} ${op} ${a} = ${t}.` : `${a} ${op} ${B(txt(v))} = ${t}.`;
        if (op === '+') return T >= A ? { x: `${a} + ? = ${t}`, t: `${a} + ? = ${t}`, n: [A, T], v: [+(T - A).toFixed(6)], a: txt(+(T - A).toFixed(6)), lead: 'Find the missing part.', fin: 'So ' + say(+(T - A).toFixed(6)), pw: 1 } : null;
        if (op === '×') return A > 0 && Number.isInteger(T / A) ? sum(`${t} ÷ ${a}`, 'So ' + say(T / A)) : null;
        if (op === '−') return back ? sum(`${t} + ${a}`, 'So ' + say(T + A)) : A >= T ? sum(`${a} − ${t}`, 'So ' + say(+(A - T).toFixed(6))) : null;
        return null; });
      return L.length > 1 && /\?|÷|−|\+/.test(L.map(o => o && o.x).join()) ? L : null;
    },
    // "9 + 5 =   + 2 =": the second sum starts with the first answer; and the sums only the key says ("altogether 12 + 25 = 37")
    Q => {
      const L = [], put = x => { x = x.trim(); if (!L.some(o => flat(o.x) === flat(x))) L.push(sum(x)); };
      const re = new RegExp('(' + NB + X + ')\\s*=(?!\\s*\\d)|=\\s*(?:QR|[a-zA-Z]{1,9})?\\s*(?:[A-Z][a-z]+:\\s*)?([+−×÷])\\s*(?:QR )?(' + N + ')\\s*(?:QR|[a-zA-Z]{1,9})?\\s*=(?!\\s*\\d)|' + NB + '(' + N + ')\\s*([+−×])\\s*=(?!\\s*\\d)', 'g'); let m, prev = null; const W = Q.W.replace(/QR\s*/g, '');
      while ((m = re.exec(W))) { if (m[1]) { prev = val(m[1]); put(m[1]); } else if (m[2] && prev != null) { put(`${txt(prev)} ${m[2]} ${m[3]}`); prev = val(`${txt(prev)} ${m[2]} ${m[3]}`); }
        // "Noor: 11 + 14 =   Altogether: 11 +  =": the empty box is the answer before it
        else if (m[4] && prev != null) { const x = `${m[4]} ${m[5]} ${txt(prev)}`; if (nums(Q.K).some(k => near(k, val(x))) || !Q.K) { put(x); prev = val(x); } } re.lastIndex -= 1; }
      all(Q.K.replace(/QR\s*/g, ''), NB + '(' + X + ')\\s*=\\s*(?:QR )?(' + N + ')(?!\\s*[+−×÷/])').forEach(k => { if (near(val(k[1]), num(k[2]))) put(k[1]); });
      return L.length > 1 && L.length < 6 ? L : null;
    },
    // the one sum of the key ("34 − 17 = 17 green"), for a tool that never says its answer
    Q => { const L = all(Q.K.replace(/QR\s*/g, ''), NB + '(' + X + ')\\s*=\\s*(' + N + ')(?!\\s*[+−×÷/])').filter(k => near(val(k[1]), num(k[2]))); if (L.length !== 1) return null;
      // (not a sum on the way: "33. 7 + 6 = 13: write 3 ones". Its answer is the key's last number, or its first, or the sum is the whole key.)
      const K = Q.K.replace(/QR\s*/g, '').replace(/\([^()]*\)|,? not \S+.*$/g, ' ').trim(), kn = nums(K), v = val(L[0][1]);
      return (near(kn[kn.length - 1], v) || near(kn[0], v) || K.startsWith(L[0][0]) && (K.match(/=/g) || []).length < 2) && /[a-z]{3}/i.test(Q.W) ? [sum(L[0][1].trim(), '', { one: 1 })] : null; },
    // "Write the numbers the arrows point to.  72 and 78"   "15; 18"   "A = 22, B = 17, C = 26. 17, 22, 26"   "41 > 37"
    Q => {
      if (!READ.test(Q.k) || /[+−×÷]/.test(Q.K)) return null; const K = core(Q.K).trim();
      const PR = K.replace(/\.$/, '').split(/\s*[·;]\s*|,\s+|\s+and\s+/).map(x => x.match(new RegExp('^(' + N + ')\\s*([<>=])\\s*(' + N + ')$')));
      if (PR.length > 1 && PR.every(Boolean)) return PR.flatMap(p => [show(num(p[1])), show(num(p[3]), `So ${p[1]} ${B(p[2])} ${p[3]}.`)]);
      const C = K.match(new RegExp('^(' + N + ')\\s*([<>=])\\s*(' + N + ')\\.?$')); if (C) return [show(num(C[1])), show(num(C[3]), `So ${C[1]} ${B(C[2])} ${C[3]}.`)];
      const O = K.match(/^((?:[A-D] = \d+,? ?)+)\. ([\d, ]+)$/); if (O) { const L = nums(O[1]); return L.map((v, i) => show(v, i === L.length - 1 ? `In order: ${B(O[2].trim())}.` : '')); }
      if (!/^[\d,.\s]+(?:(?:and|;|·)[\d,.\s]+)+$/.test(K) || /count|next|missing|before|after/i.test(Q.W) || /[+−×÷]/.test(Q.W)) return null;
      return K.replace(/\.$/, '').split(/\s*(?:and|;|·)\s*|,\s+/).filter(Boolean).map(t => show(num(t)));
    },
    // pairs to compare where the key has the numbers worked out: "30 + 8 78 ..." is 38 < 78
    Q => { const P = core(Q.K).replace(/\.\s*$/, '').split(/\s*[·;]\s*|,\s+|\.\s+|\s+and\s+/).map(x => x.trim()).filter(Boolean).map(x => x.match(new RegExp('^(' + N + ')\\s*([<>=])\\s*(' + N + ')$')));
      return P.length > 1 && P.every(Boolean) ? P.map(p => ({ x: `${p[1]} ${p[3]}`, t: `${p[1]} ${p[3]}`, n: [num(p[1]), num(p[3])], v: [], sg: p[2], a: `${p[1]} ${p[2]} ${p[3]}`, set: [{ a: num(p[1]), b: num(p[3]) }], lead: 'Write <, > or =.', fin: '', pw: 1 })) : null; },
    // "86, 87, , ": each missing number is one more step
    Q => {
      const m = Q.W.match(/(?:^|[^\d,] ?)((?:\d+|)(?:\s*,\s*(?:\d+|)(?= *(?:,|$|\.))){3,9})\s*\.?$/); if (!m || /decimal|wrong/i.test(Q.W)) return null; const S = m[1].split(',').map(t => t.trim() === '' ? null : +t);
      const i0 = S.findIndex((v, i) => v != null && S[i + 1] != null); if (i0 < 0) return null; const d = S[i0 + 1] - S[i0], F = S.map((v, i) => S[i0] + (i - i0) * d); if (!d || !S.every((v, i) => v == null || v === F[i]) || F.some(v => v < 0)) return null;
      const G = S.map((v, i) => v == null && i ? i : -1).filter(i => i > 0); if (G.length < 2 || S[0] == null) return null; const said = G.map(i => B(F[i]));
      return G.map((i, k) => sum(`${F[i - 1]} ${d > 0 ? '+' : '−'} ${Math.abs(d)}`, k === G.length - 1 ? `The missing numbers are ${list(said)}.` : '', { must: 1 }));
    },
    // "Count in 3s.   9, 12, 15 ...": the count the tool shows, with the numbers to write
    Q => { const K = core(Q.K).trim().replace(/\.$/, ''); return (/\bcount\b.*\b(?:in|by) \d+s/i.test(Q.W) || /^(?:hundred|numberline|numbertrack|countingstick|multchart)$/.test(Q.k) && /\b(?:count|missing|next|label)\b/i.test(Q.W)) && /^\d+(?:, \d+){2,}$/.test(K) && !/wrong|start|which/i.test(Q.W) ? [{ x: 'count', t: '', n: [], v: nums(K).slice(-1), a: '', lead: '', slide: 1, line: 1, own: 1, fin: nums(K).length > 7 ? `Say ${nums(K).slice(0, 4).join(', ')} and so on, to ${B(nums(K).pop())}.` : `The numbers are ${K}.` }] : null; },
    // "45 is between  and  .   Halfway between 40 and 50."
    Q => { const m = Q.k === 'numberline' && /\bbetween\b/i.test(Q.W) && Q.K.match(/\bbetween (?:the tens )?(\d+) and (\d+)/i); return m ? [{ x: 'between', t: '', n: [], v: [], a: '', lead: '', slide: 1, line: 1, own: 1, fin: `It is between ${B(m[1])} and ${B(m[2])}.` }] : null; },
    // "Write the fractions.  1/4, 2/4, 3/4, 4/4"
    Q => { const K = core(Q.K).trim().replace(/\.$/, ''), F = K.split(/\s*,\s*/); return /^(?:fraction|mixedfrac)/.test(Q.k) && F.length > 2 && F.every((f, i) => /^\d+\/\d+$/.test(f) && f.split('/')[1] === F[0].split('/')[1] && (!i || +f.split('/')[0] === +F[i - 1].split('/')[0] + 1)) ? [{ x: 'count', t: '', n: [], v: [], a: '', lead: '', slide: 1, line: 1, own: 1, fin: `Count: ${F.join(', ')}.` }] : null; },
  ];
  // every number of a list must be one the key has (a key may be missing: an Exit question)
  window.AwsajKeyParts = Q => { const out = [], kn = nums(Q.K); RULES.forEach(r => { let L = null; try { L = r(Q); } catch (e) { L = null; }
    if (!L || !L.length || L.length > 8 || !L.every(Boolean) || !L[0].line && !L[0].one && L.length < 2 || !whole(L)) return; L = L.filter((o, i) => L.findIndex(p => p.x === o.x) === i);
    if (kn.length && !L.every(o => o.v.every(v => kn.some(k => near(k, v))))) return; out.push(L); }); return out; };

  // set-ups made from one sum ("61 − 6"), a missing part ("47 + ? = 50") or one number, for a tool whose own set-up is another part's
  const COLS = v => { const [w, d] = String(v).split('.'); return ['M', 'HTh', 'TTh', 'Th', 'H', 'T', 'O'].slice(-Math.max(d ? 1 : 2, w.length)).concat(['t', 'h', 'th'].slice(0, (d || '').length)); };
  window.AwsajPartSets = (k, o) => {
    const m = String(o.x).match(new RegExp('^(' + N + ')\\s*([+−×÷])\\s*(' + N + ')$')), g = String(o.x).match(new RegExp('^(' + N + ') \\+ \\? = (' + N + ')$')), one = String(o.x).match(new RegExp('^' + N + '$'));
    const whole = v => Number.isInteger(v), nice = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 1e4, 2e4, 5e4, 1e5], line = (a, b) => { const lo = Math.min(a, b), hi = Math.max(a, b), st = nice.find(t => (hi - lo) / t <= 10) || 1e5, from = Math.floor(lo / st) * st; return { from, to: Math.max(Math.ceil(hi / st) * st, from + st * 2), step: st, labels: 'all' }; };
    if (one) { const v = num(o.x); return k === 'pvchart' ? [{ cols: COLS(v), digits: String(v) }] : k === 'arrowcards' ? [{ n: String(v), split: true }] : k === 'decimalgrid' && v <= 1 ? [{ grid: 100, shaded: Math.round(v * 100) }] : k === 'base10' && whole(v) && v < 10000 ? [{ a: v, op: 'show', cols: ['Th', 'H', 'T', 'O'].slice(-Math.max(2, String(v).length)) }] : k === 'tenframe' && v <= 30 ? [{ count: v, frames: Math.max(1, Math.ceil(v / 10)) }] : k === 'numberline' && whole(v) ? [Object.assign(line(Math.floor(v / 10) * 10, Math.floor(v / 10) * 10 + 10), { marks: [{ at: v, show: '?' }] })] : []; }
    if (g) { const a = num(g[1]), t = num(g[2]), r = +(t - a).toFixed(6); return ({ partwhole: [{ whole: t, parts: [a, '?'], answer: r }], partmat: [{ whole: t, parts: [a, r], start: 'whole' }], barmodel: [{ mode: 'partwhole', whole: t, parts: [a, '?'], answer: r }], numberline: [Object.assign(line(a, t), { jumps: [[a, t, '+?']] })], tenframe: t <= 20 ? [{ count: a, frames: Math.ceil(t / 10) }] : [], counters: t <= 30 ? [{ n: a, rows: 5 }] : [], rekenrek: [{ beads: t > 20 ? 100 : 20, show: a }] })[k] || []; }
    if (!m || o.v.length !== 1) return [];
    const a = num(m[1]), b = num(m[3]), op = m[2], v = o.v[0], w = whole(a) && whole(b), big = Math.max(a, b, v), add = op === '+', sub = op === '−', C = ['Th', 'H', 'T', 'O'].slice(-Math.max(2, String(Math.trunc(big)).length)), S = {
      bundles: () => w && a < 200 && (add || sub) ? [{ tens: Math.floor(a / 10), ones: a % 10 }] : [],
      base10: () => w && big < 10000 && (add || sub) ? [{ a, b, op: add ? '+' : '-', cols: C }] : [],
      pvchart: () => add || sub ? [{ cols: COLS(a), digits: String(a) }] : [],
      tenframe: () => add && v <= 20 ? [{ count: a, count2: b, frames: Math.ceil(v / 10) }] : sub && a <= 20 ? [{ count: a, frames: Math.ceil(a / 10) }] : [],
      counters: () => w && a <= 30 && (add || sub) ? [{ n: a, rows: 5 }] : [], rekenrek: () => w && a <= 100 ? [{ beads: big > 20 ? 100 : 20, show: a }] : [],
      partwhole: () => add ? [{ whole: '?', parts: [a, b], answer: v }] : sub ? [{ whole: a, parts: [b, '?'], answer: v }] : [], partmat: () => add && v <= 20 ? [{ whole: v, parts: [a, b], start: 'parts' }] : sub && a <= 20 ? [{ whole: a, parts: [b, v], start: 'whole' }] : [],
      barmodel: () => add ? [{ mode: 'partwhole', whole: '?', parts: [a, b], answer: v }] : sub ? [{ mode: 'partwhole', whole: a, parts: [b, '?'], answer: v }] : op === '×' ? [{ mode: 'equal', groups: a, each: b, total: '?', answer: v }] : whole(v) ? [{ mode: 'share', total: a, groups: b, each: '?', answer: v }] : [],
      numberline: () => add || sub ? [Object.assign(line(a, v), { jumps: [[a, v, (add ? '+' : '−') + m[3]]] })] : op === '×' && w && a <= 12 ? [{ from: 0, to: v, step: b, labels: 'all', jumps: Array.from({ length: a }, (_, i) => [i * b, (i + 1) * b, '+' + m[3]]) }] : [],
      column: () => [{ op: ({ '−': '-' })[op] || op, a, b }], array: () => !w ? [] : op === '×' && a <= 12 && b <= 12 ? [{ rows: a, cols: b, showTotal: true }] : op === '÷' && whole(v) && b <= 12 && v <= 12 ? [{ rows: b, cols: v }] : [],
      equalgroups: () => !w ? [] : op === '×' && a <= 12 ? [{ groups: a, each: b, total: '?', answer: v }] : op === '÷' && whole(v) && b <= 12 ? [{ total: a, groups: b, each: '?', answer: v }] : [],
      multchart: () => op === '×' && a <= 12 && b <= 12 ? [{ col: b, hit: [a, b] }] : op === '÷' && whole(v) && b <= 12 && v <= 12 ? [{ col: b, hit: [v, b] }] : [], areamodel: () => op === '×' ? [{ a, b }] : op === '÷' && whole(v) ? [{ mode: 'divide', a: '?', b, area: a, answer: v }] : [],
      sharemat: () => op === '÷' && whole(v) && a <= 40 ? [{ total: a, groups: b, mode: 'share', answer: v }] : [], pvslide: () => /^10+$/.test(String(b)) && (op === '×' || op === '÷') ? [{ n: m[1], op, by: b, steps: true }] : [],
      decimalgrid: () => add && v <= 1 ? [{ grid: 100, shaded: Math.round(a * 100), shaded2: Math.round(b * 100) }] : sub && a <= 1 ? [{ grid: 100, shaded: Math.round(a * 100) }] : [], hundred: () => w && (add || sub) && big <= 100 ? [{ end: 100, shade: [a] }] : [] };
    return S[k] ? S[k]() : [];
  };
}());
