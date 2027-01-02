/* The two tools that are always there (Ana, 29 Dec 2026):
     Column method   on every problem that adds, subtracts, multiplies or divides: the numbers lined up, worked from the ones up
                     (long division from the largest place, as it is written)
     Area model      on every problem that multiplies or divides
   They join the end of the problem's Best tools row (guide3.js), already set up with its numbers, when the row does not have
   them yet: a row never gets a second copy. Nothing is saved in the lessons: the sum is read from the problem on screen, so a
   new or changed problem has them too. The Tools drawer opens the two with the same numbers (tk.js setupFor).
     AwsajAlways.read({ words, key, row }) -> { col, area }   the set-ups, or null for each. Plain text in: always_tools_test.js runs it in node
     AwsajAlways.parts(tool, { words, key }) -> the problem's sums as parts, when it has 2 or more to do (tk.js partsOf)
     AwsajAlways.now()                      -> the same for the problem on screen; join(row) adds the buttons
   A sum the written method cannot line up (fractions, a number too long for the squared paper) gets no Column method. */
(function (root) {
  'use strict';
  const near = (a, b) => Math.abs(a - b) < 1e-6 * Math.max(1, Math.abs(a), Math.abs(b));
  const val = s => +String(s).replace(/,/g, ''), fix = v => String(+(+v).toFixed(6));
  const dec = s => (String(s).split('.')[1] || '').length, int = s => String(s).split('.')[0].replace(/,/g, '').length;
  const OP = { '+': '+', '−': '-', '×': 'x', '÷': '÷' }, SG = { '+': '+', '-': '−', x: '×', '÷': '÷' };
  const calc = { '+': (a, b) => a + b, '-': (a, b) => a - b, x: (a, b) => a * b, '÷': (a, b) => a / b };
  // a number that is not a piece of a fraction (3/4, 2 1/3), a longer number, or a 3-digit
  const N = '(?<![\\d/.,])(?<!\\d,)(\\d[\\d,]*(?:\\.\\d+)?)(?![\\d/]|[.,]\\d|\\s\\d+\\/|-)';
  const UNIT = '(?:cm|mm|km|kg|mL|ml|dh|QR|in|ft|m|g|L|l|°)';
  const tidy = t => (' ' + String(t || '') + ' ').replace(/[\u00a0\u202f]/g, ' ').replace(/(?<!\d)10([¹²³⁴])/g, (m, e) => String(10 ** '¹²³⁴'.indexOf(e) * 10)).replace(/–(?=\s*\d)/g, '−').replace(/ - (?=\d)/g, ' − ').replace(/(\d),(?=\d{3}(?!\d))/g, '$1').replace(/\bQR (\d+) and (\d\d?) dh\b/g, (m, q, d) => `${q}.${d.padStart(2, '0')}`).replace(/[□_?]+/g, ' ? ').replace(/\b(?:QR|\$)\s*(?=\d)|\$(?=\d)/g, ' ').replace(/\s+/g, ' ');
  // a unit after both numbers of a sum says nothing: 24 cm + 13 cm
  const units = t => t.replace(new RegExp(`(\\d) ?(${UNIT}) ([+−×÷]) (\\d[\\d.]*) ?(?:\\2)(?![a-z])`, 'g'), '$1 $3 $4').replace(new RegExp(`(\\d) ?${UNIT} ([×÷])(?= \\d)`, 'g'), '$1 $2');
  const mk = (op, a, b, x) => { const ta = String(a), tb = String(b); a = val(a); b = val(b); if (!(a >= 0 && b >= 0) || (op === '-' && b > a) || (op === '÷' && !b)) return null; return Object.assign({ op, a, b, ta, tb, r: +calc[op](a, b).toFixed(6) }, x || {}); };

  // an empty box leaves no mark in the words, so two number sentences can run into one. They are taken apart again:
  //   "83 + 5 = 53 + 5 =" is 83 + 5 = ? and 53 + 5 = ?            "45 = 40 + 45 = 30 +" is 45 = 40 + ? and 45 = 30 + ?
  //   "+ 0.4 = 1 + 0.1 = 1" is ? + 0.4 = 1 and ? + 0.1 = 1         "× = 6 + = 6" is ? × ? = 6 and ? + ? = 6
  //   "500 + = 900 − 300 = 400" is 500 + ? = 900 and ? − 300 = 400  "groups of 3 × 3 =" is ? groups of 3 and ? × 3 = ?
  //   "12 = × 12 is times as many as 3" is 12 = ? × ? and 12 is ? times as many as 3
  const S1 = '([+−×÷])', same = (o, a, b, r) => { const z = mk(OP[o], a, b); return !!z && near(z.r, r); }, res = (o, a, b) => { const z = mk(OP[o], a, b); return z ? z.r : NaN; };
  const JOINS = [
    [new RegExp(`${N} ${S1} ${N} = ${N} ${S1} \\1 \\2 \\3(?= =)`), (m, a, o, b, c, q) => `${a} ${o} ${b} = ${c} ${q} ? ; ${a} ${o} ${b}`],
    [new RegExp(`${N} = ${N}((?: \\+ ${N})+) \\+ \\1(?= =)`), (m, w, a, r) => `${w} = ${a}${r} + ? ; ${w}`],
    [new RegExp(`${N} ${S1} ${N} = ${N} ${S1} ${N}(?= =)`), (m, a, o, b, c, q, d) => (same(q, c, d, res(o, a, b)) ? m : `${a} ${o} ${b} = ? ; ${c} ${q} ${d}`)],
    [new RegExp(`(?<!(?:[+−×÷]|[Dd]ouble|[Hh]alf of|\\d) ?)${N} = ${N} ${S1} ${N}(?= =)`), (m, r, a, o, b) => (same(o, a, b, val(r)) ? m : `${r} = ${a} ${o} ? ; ${b}`)],
    [new RegExp(`(?<![\\d?] ?)${S1} ${N} = ${N} ${S1} ${N}(?= =)`), (m, o, a, r, q, b) => (same(q, r, b, val(a)) ? m : `${o} ${a} = ${r} ; ? ${q} ${b}`)],
    [new RegExp(`((?<!\\d ?)${S1}(?: \\?)? = )${N} ${S1}(?= (?:\\? )?= ?\\d)`), (m, h, o, r, q) => `${h}${r} ; ? ${q}`],
    [new RegExp(`(${N} ${S1}(?: \\?)? = )${N} ${S1} ${N}(?= = ?(\\d[\\d.]*))`), (m, h, a, o, r, q, b, c) => (same(q, r, b, val(c)) ? m : `${h}${r} ; ? ${q} ${b}`)],
    [new RegExp(`(\\bgroups? of )${N} ([×÷])`), (m, h, a, q) => `${h}${a} ; ? ${q}`],
    [new RegExp(`(= (?:\\? )?${S1} )${N}(?= (?:is|are|has|have)\\b)`), (m, h, o, r) => `${h}? ; ${r}`]];
  const apart = t => { for (let i = 0; i < 12; i++) { const u = JOINS.reduce((x, [re, f]) => x.replace(re, f), t); if (u === t) break; t = u; } return t; };

  // every sum a text writes out, in order: 24 + 13 + 5, 6 × 4, ? + 5 = 9, 56 = 7 × ?
  function written(text) {
    let t = apart(units(tidy(text).replace(/\( ?[−-]? ?\d+(?:\.\d+)? ?, ?[−-]? ?\d+(?:\.\d+)? ?\)/g, ' ; '))); const out = [], open = !/= [\d.]+(?: [+−×÷] [\d.]+)* [+−×÷] \? ;/.test(t) && /\b(?:\d|two|three|all(?: the)?) (?:different )?ways\b/i.test(t);
    const chain = new RegExp(`${N}((?: ?[+−×÷] ?${N})+)`, 'g'), one = new RegExp(`([+−×÷]) ?${N}`, 'g');
    const scan = s => { for (const m of s.matchAll(chain)) {
      const ns = [m[1]], ops = [], done = /^ ?(?:= ?\d|[+−×÷] ?(?![\d(]))/.test(s.slice(m.index + m[0].length)); for (const p of m[2].matchAll(one)) { ops.push(OP[p[1]]); ns.push(p[2]); }
      const before = s.slice(0, m.index).trimEnd().slice(-1), put = z => z && out.push(Object.assign(z, { at: m.index, done }));
      if (/[+−×÷]/.test(before) && ops.length === 1 && !/[×÷]/.test(m[2])) continue;      // the tail of "1/2 + 3 + 4"
      if (ops.length > 1 && ops.every(o => o === '+') && ns.length <= 6) { put({ op: '+', nums: ns, r: ns.reduce((x, y) => x + val(y), 0) }); continue; }
      // more than one sign: the × and ÷ first, each worked result goes into the next sum
      const V = ns.slice(), O = ops.slice(), go = w => { for (let i = 0; i < O.length;) { if (!w.includes(O[i])) { i++; continue; } const z = mk(O[i], V[i], V[i + 1]); if (!z) return false; put(z); V.splice(i, 2, z.r); O.splice(i, 1); } return true; };
      go(['x', '÷']) && go(['+', '-']);
    } };
    scan(t);
    // (3 + 5) × 4: the brackets give the number the next sum starts with
    for (let i = 0; i < 3; i++) { const u = t.replace(new RegExp(`\\( ?${N} ?([+−×÷]) ?${N} ?\\)`, 'g'), (m, a, o, b) => { const z = mk(OP[o], a, b); return z ? ` ${fix(z.r)} ` : m; }).replace(/\s+/g, ' '); if (u === t) break; t = u; scan(t); }
    // a missing number is found with the opposite sum
    const miss = (re, f, g) => { if (open) return; for (const m of t.matchAll(new RegExp(re, 'g'))) { const z = f(m); if (z) out.push(Object.assign(z, { at: m.index, find: 1 }, g ? { back: g(m) } : {})); } };      // back: the number sentence with its missing number (*) in place
    const Q = '(?: ?\\?)? ', S = '([+−×÷])', first = (o, a, r) => (o === '+' ? mk('-', r, a) : o === '-' ? mk('-', a, r) : o === 'x' ? mk('÷', r, a) : mk('÷', a, r)), second = (o, b, r) => (o === '+' ? mk('-', r, b) : o === '-' ? mk('+', r, b) : o === 'x' ? mk('÷', r, b) : mk('x', r, b));
    const END = '(?! ?[+−×÷])', whole = z => z && (z.op !== '÷' || dec(fix(z.r)) <= 3) ? z : null;
    miss(`(?<![+−×÷] ?)${N} ?${S}${Q}?= ?${N}${END}`, m => whole(first(OP[m[2]], val(m[1]), val(m[3]))), m => `${m[1]} ${m[2]} * = ${m[3]}`);
    miss(`(?<![\\d)%°] ?)(?:^|[^\\d+−×÷]) ?${S} ?${N} ?= ?${N}${END}`, m => whole(second(OP[m[1]], val(m[2]), val(m[3]))), m => `* ${m[1]} ${m[2]} = ${m[3]}`);
    miss(`(?<![+−×÷] ?)${N} ?= ?${N} ?${S}(?! ?[\\d(])`, m => whole(first(OP[m[3]], val(m[2]), val(m[1]))), m => `${m[1]} = ${m[2]} ${m[3]} *`);
    miss(`(?<![+−×÷] ?)${N} ?=(?: ?\\?)? ?${S} ?${N}${END}`, m => whole(second(OP[m[2]], val(m[3]), val(m[1]))), m => `${m[1]} = * ${m[2]} ${m[3]}`);
    // 9 + 1 + ? = 17
    miss(`${N}((?: ?\\+ ?${N})+) ?\\+${Q}?= ?${N}${END}`, m => mk('-', m[4], fix([m[1], ...(m[2].match(/[\d.]+/g) || [])].reduce((a, v) => a + val(v), 0))));
    // 19.175 = 19 + 0.1 + 0.07 + ?
    miss(`(?<![+−×÷] ?)${N} ?= ?${N}((?: ?\\+ ?${N})+) ?\\+(?! ?[\\d(])`, m => mk('-', m[1], fix([m[2], ...(m[3].match(/[\d.]+/g) || [])].reduce((a, v) => a + val(v), 0))));
    // 738 = 700 + ? + 8: the whole take away all the parts that are there, when one part is missing
    miss(`(?<![+−×÷] ?)${N} ?= ?((?:(?:\\d[\\d.]*|\\?)? ?\\+ ?)+(?:\\d[\\d.]*|\\?)?)(?! ?[\\d.×÷−+=/])`, m => { const p = m[2].split('+').map(x => x.trim()), n = p.filter(x => /\d/.test(x)); if (p.length < 3 || n.length !== p.length - 1 || n.length < 2) return null; out.splice(0, out.length, ...out.filter(z => z.at < m.index || z.at >= m.index + m[0].length)); return mk('-', m[1], fix(n.reduce((a, v) => a + val(v), 0))); });
    // the missing number that comes first on the page first
    { const f = out.filter(z => z.find).sort((x, y) => x.at - y.at); let i = 0; out.forEach((z, k) => { if (z.find) out[k] = f[i++]; }); }
    // What is 10 more than 44?
    if (!out.length) for (const m of t.matchAll(new RegExp(`(?:\\bis |^ ?|[:.] )${N} (more|less) than ${N}(?! ?[+−×÷])`, 'g'))) { const z = mk(m[2] === 'more' ? '+' : '-', m[3], m[1]); if (z) out.push(Object.assign(z, { at: m.index })); }
    if (!out.length) for (const m of t.matchAll(new RegExp(`${N} times (?:the size of|as (?:many|much|large|big) as|as (?:long|tall|heavy) as)? ?${N}(?! ?[+−×÷/])`, 'g'))) { const z = mk('x', m[1], m[2]); if (z) out.push(Object.assign(z, { at: m.index })); }
    return out;
  }

  // a story with no sum written: the one sum of its numbers that makes its answer
  const CUE = /how (?:many|much|far|long|heavy|tall|old|high|wide)|total|altogether|in all|\bleft\b|\beach\b|\bcosts?\b|\bchange\b|\bshares?\b|perimeter|\barea\b|\bmore\b|\bfewer\b|difference|\bsum\b|product|\btimes\b|double|\bmissing\b|\brows?\b|\bgroups?\b/i;
  const numsOf = t => [...units(tidy(t)).matchAll(new RegExp(N, 'g'))].map(m => m[1]);
  // the numbers of an answer, 2 7/8 too
  const answers = t => [...tidy(t).matchAll(/(?<![\d/.])(?:(\d+) )?(\d+)\/(\d+)|(?<![\d.])\d+(?:\.\d+)?/g)].map(m => (m[3] ? +(m[1] || 0) + m[2] / m[3] : +m[0]));
  function story(words, key) {
    if (!CUE.test(words) || /\d ?\/ ?\d|\d:\d\d|%/.test(words)) return null;
    let G = numsOf(words.replace(/\b(?:grade|week|page|day|step|problem) \d+|\bin 1 \w+|\b1 whole\b|(?:^|[.?] )[1-4]\. (?=[A-Z])/gi, ' ')).map(val).filter(v => v > 0), A = answers(key); if (G.length > 2 && G.filter(v => v !== 1).length === 2 && !near(G.reduce((a, b) => a + b, 0), A[0])) G = G.filter(v => v !== 1);      // 1 box has 10 dates, 38 boxes
    if (G.length < 2 || G.length > 4 || !A.length) return null;
    const ans = A[0], F = [], left = /\br(?:emainder)? ?\d|left over/i.test(key);
    const times = /each|every|\bper\b|times|groups?|rows?|packs?|boxes|bags?|double|area|\bshares?\b|equal/i.test(words);
    const two = (a, b, to, more) => { for (const op of ['+', '-', 'x', '÷']) { const [x, y] = op === '-' || op === '÷' ? [Math.max(a, b), Math.min(a, b)] : [a, b], z = mk(op, x, y); if (!z || ((y === 1 || (x === 1 && !more)) && op !== '+' && op !== '-')) continue;
      if (near(z.r, to) || (op === '÷' && !more && Number.isInteger(x) && Number.isInteger(y) && x % y && (times || left) && [Math.floor(x / y), Math.ceil(x / y)].includes(to))) F.push(more ? [more, z] : [z]); } };
    if (G.length === 2) two(G[0], G[1], ans);
    else if (G.length > 2 && near(G.reduce((a, b) => a + b, 0), ans) && (!times || !G.some((a, i) => G.some((b, j) => j > i && near(a * b, ans))))) return [{ op: '+', nums: G.map(fix), r: ans }];
    else if (G.length === 3) for (const [i, j, k] of [[0, 1, 2], [0, 2, 1], [1, 2, 0]]) for (const op of ['x', '÷', '+', '-']) { const z = mk(op, op === '-' || op === '÷' ? Math.max(G[i], G[j]) : G[i], op === '-' || op === '÷' ? Math.min(G[i], G[j]) : G[j]); if (z && z.r > 0 && dec(fix(z.r)) <= 2) two(z.r, G[k], ans, z); }
    if (F.length > 1) { const w = F.filter(l => l.some(z => z.op === 'x' || z.op === '÷') === times); if (w.length === 1) return w[0]; return w.length && (G.length === 2 || !times) ? w[0] : null; }
    return F[0] || null;
  }

  // the numbers a tool of the row is already set up with
  function ofRow(row, cue) {
    const out = [], w = (op, a, b) => { if (/^[\d,.]+$/.test(String(a)) && /^[\d,.]+$/.test(String(b))) { const z = mk(op, a, b); if (z) out.push(z); } };
    (row || []).forEach(c => {
      if (!c || (!c.op && !cue)) return; const o = { '+': '+', '-': '-', '−': '-', x: 'x', '×': 'x', '*': 'x', '÷': '÷', '/': '÷' }[c.op];
      if (Array.isArray(c.nums) && c.nums.length > 2 && c.k === 'column') out.push({ op: '+', nums: c.nums.map(String) });
      else if (o && c.a != null && c.b != null) w(o, c.a, c.b);
      else if (c.k === 'barmodel' && c.mode === 'share') w('÷', c.total, c.groups);
      else if (c.k === 'equalgroups') w('x', c.groups, c.each != null ? c.each : c.size);
      else if (c.k === 'areamodel' && !/divide|fraction/.test(c.mode || '')) w('x', c.a, c.b);
      else if (c.k === 'areamodel' && c.mode === 'divide') w('÷', c.area, c.b);
    });
    return out;
  }

  /* ---------- the set-ups ---------- */
  const p10 = (v, k) => +(v * Math.pow(10, k)).toFixed(6), said = z => `${fix(z.a)} ${SG[z.op]} ${fix(z.b)}`;
  function column(z) {
    if (!z) return null;
    if (z.nums) return z.nums.every(n => dec(n) <= 3 && int(n) <= 7) ? { k: 'column', op: '+', nums: z.nums.map(String), sure: 1 } : null;
    let { op, a, b } = z; const A = fix(a), B = fix(b), out = (x, y, label) => Object.assign({ k: 'column', op, a: x, b: y, sure: 1 }, label ? { label, of: said(z) } : {});
    if (op === '+' || op === '-') return Math.max(dec(A), dec(B)) <= 3 && Math.max(int(A), int(B)) <= 7 ? out(dec(z.ta) ? z.ta : a, dec(z.tb) ? z.tb : b) : null;      // 5.50 keeps its 0
    if (op === 'x') {
      if (dec(B) && !dec(A) || (dec(A) > 0) === (dec(B) > 0) && (int(B) > int(A) || (int(A) === int(B) && a % 10 === 0 && b % 10))) [a, b] = [b, a];
      const x = fix(a), y = fix(b);
      if (dec(x) && !dec(y) && int(y) === 1 && dec(x) <= 3 && int(x) <= 3) return out(a, b);
      if (!dec(x) && !dec(y)) return int(x) <= 5 && int(y) <= 3 ? out(a, b) : null;
      if (Math.min(a, b) >= 1000 || (dec(x) && b >= 1000) || (dec(y) && a >= 1000)) return null;      // 5.62 × 1,000: the digits move, there is nothing to line up
      // decimals: the digits are multiplied as whole numbers, then the point goes back in
      let m = p10(a, dec(x)), n = p10(b, dec(y)); if (String(n).replace(/0+$/, '').length > String(m).replace(/0+$/, '').length || (String(n).length > 3 && String(m).length < 4)) [m, n] = [n, m];
      return String(m).length <= 5 && String(n).length <= 3 ? out(m, n, `${said(z)}: work out ${m} × ${n}, then put the point in`) : null;
    }
    if (dec(A) && !dec(B) && int(B) === 1 && b > 1 && dec(fix(a / b)) <= 3 && dec(A) <= 3 && int(A) <= 3) return out(a, b);
    if (dec(B) || (!dec(A) && a % 10 === 0 && b % 10 === 0 && int(B) > 2)) {      // 1.2 ÷ 0.3 = 12 ÷ 3; 4,000 ÷ 400 = 40 ÷ 4
      let k = dec(B); if (!k) while (p10(a, k - 1) % 1 === 0 && p10(b, k - 1) % 1 === 0) k--;
      const m = p10(a, k), n = p10(b, k), q = column({ op, a: m, b: n }); return q && !q.label ? Object.assign(q, { label: `${said(z)} = ${fix(m)} ÷ ${fix(n)}`, of: said(z) }) : null;
    }
    if (!dec(A) && a < b) return a > 0 && int(B) === 1 && dec(fix(a / b)) <= 3 ? out(A + '.0', b) : null;      // 3 ÷ 4: the zeros after the point are shared too
    return !dec(A) && int(A) <= 6 && int(B) <= 2 ? out(a, b) : null;
  }
  function areaOf(z) {
    if (!z || (z.op !== 'x' && z.op !== '÷') || !(z.a > 0 && z.b > 0)) return null;
    if (z.op === 'x') return Math.max(z.a, z.b) < 1e5 && Math.max(dec(fix(z.a)), dec(fix(z.b))) <= 2 ? { k: 'areamodel', a: z.a, b: z.b, split: 'place', sure: 1 } : null;
    let { a, b } = z; const k = Math.max(dec(fix(a)), dec(fix(b))); let label = '';
    if (dec(fix(b))) { a = p10(a, k); b = p10(b, k); label = `${said(z)} = ${fix(a)} ÷ ${fix(b)}`; }
    // 1.5 ÷ 3 is 15 tenths ÷ 3; 1.5 ÷ 4 is 1500 thousandths ÷ 4
    else if (dec(fix(a))) { const n = [1, 2, 3].find(k => p10(a, k) % 1 === 0 && p10(a, k) % b === 0); if (!n) return null; a = p10(a, n); label = `${said(z)}: work out ${a} ÷ ${fix(b)}, then put the point in`; }
    if (!Number.isInteger(a) || !Number.isInteger(b) || a < b || a > 99999 || b > 9999) return null;
    return Object.assign({ k: 'areamodel', mode: 'divide', area: a, b, a: '?', answer: a % b ? `${Math.floor(a / b)} r ${a % b}` : a / b, sure: 1 }, label ? { label, of: said(z) } : {});
  }
  // 1/2 × 1/3: the part where they cross
  function fractions(text, key) { const F = '(\\d+ \\d+\\/\\d+|\\d+\\/\\d+)', m = tidy(text).match(new RegExp(`(?<![\\d/])${F} × ${F}(?![\\d/])`)); if (m) return { k: 'areamodel', mode: 'fraction', a: m[1], b: m[2] };
    // 3/7 L of juice, Mariam drinks 4/5 of it: 12/35 L
    const l = [...tidy(text).matchAll(new RegExp(`(?<![\\d/])${F}(?![\\d/])`, 'g'))].map(x => x[1]), v = l.map(x => answers(x)[0]); return l.length === 2 && answers(key).some(x => near(x, v[0] * v[1])) && /\bof\b|area|long|each/i.test(text) ? { k: 'areamodel', mode: 'fraction', a: l[1], b: l[0] } : null; }

  const FR_AS = /\d\/\d+ ?[+−] ?[\d(]|\d ?[+−] ?(?:\d+ )?\d+\/\d+(?!\d| of\b)/;      // a fraction or a mixed number that is added or taken away (3/5 of 10 + 1/5 of 10 is 6 + 2)
  function read(P) {
    const words = String(P.words || ''), key = String(P.key || '');
    // the sums in the words, else in the printed answer, else the story's own, else the ones the row's tools hold
    let L = written(words), from = 'words'; if (!L.length) { L = written(key).filter(z => !z.find); from = 'key'; } if (!L.length) { L = story(words, key) || []; from = 'story'; } if (!L.length) { L = ofRow(P.row, CUE.test(words)); from = 'row'; }
    // a missing number that the printed answer does not hold was read wrongly: the answer's own sum is the right one
    if (from === 'words' && L.every(z => z.find)) { const got = answers(key), K = written(key).filter(z => !z.find); if (K.length && got.length && !L.some(z => got.some(v => near(v, z.r)))) { L = K; from = 'key'; } }
    // 3 1/5 − 4/5, or a story with fractions to add or subtract: a sum taken from its answer is only a part of the work (the wholes, or the tops), so no columns
    if (from !== 'words' && FR_AS.test(tidy(words + ' ; ' + key))) L = L.filter(z => z.op !== '+' && z.op !== '-');
    const size = z => (z.nums || [z.a, z.b]).reduce((t, v) => t + String(fix(val(v))).replace('.', '').length, 0), md = L.filter(z => z.op === 'x' || z.op === '÷');
    const best = (l, f) => { let b = null, s = -1; l.forEach(z => { const c = f(z); if (c && size(z) > s) { b = c; s = size(z); } }); return b; };
    // words: the first sum with no answer yet, else the first one (a tool with several parts goes through all of them); a story in steps: its hardest sum
    const pick = (l, f) => (from === 'words' ? l.filter(z => !z.done).map(f).find(Boolean) || l.map(f).find(Boolean) || null : best(l, f));
    // the sums this set-up leaves out (rest: their answers, chain: they use this one's answer): tk.js says so after the last step when the tool cannot show them all
    const rest = c => { if (!c || c.mode === 'fraction' || from === 'row') return c; const me = L.find(z => near(z.r, c.op === '+' && c.nums ? c.nums.reduce((t, v) => t + val(v), 0) : c.mode === 'divide' ? z.r : calc[c.op || 'x'](val(c.a), val(c.b))) && (c.of ? said(z) === c.of : c.mode === 'divide' ? z.op === '÷' && near(z.a, c.area) && near(z.b, c.b) : 1));
      const o = me ? L.filter(z => z !== me && !z.done && !(near(z.r, me.r) && z.op === me.op)) : []; return o.length ? Object.assign(c, { rest: o.map(z => z.r), chain: o.some(z => near(z.a, me.r) || near(z.b, me.r)) ? 1 : 0 }) : c; };
    return { col: rest(pick(L, column)), area: rest(pick(md, areaOf)) || fractions(words, key) || null, sums: L, from };
  }

  // the sums of a problem that are still to do ("5 × ? = 35 and ? ÷ 4 = 8"; the two sums of a story in two steps), as parts for tk.js
  // (partsOf): the tool goes through all of them, with a blue number for each. null: one sum, or a sum this tool cannot show
  function parts(k, P) {
    const r = read(P), f = { column, areamodel: areaOf }[k], said1 = z => (z.nums ? z.nums.join(' + ') : said(z)); if (!f || r.from === 'row') return null;
    if (r.from === 'key' && /\b(?:or|e\.g|example|any|ways?|not|mistake)\b/i.test(tidy(String(P.key)))) return null;      // other ways to the same answer
    let L = r.sums.filter(z => r.from !== 'words' || !z.done); if (k === 'areamodel' && L.some(z => z.op !== 'x' && z.op !== '÷')) return null;
    L = L.filter((z, i) => L.findIndex(y => said1(y) === said1(z)) === i); if (L.length < 2 || L.length > 6) return null;
    const out = L.map(z => { const c = f(z), x = said1(z); return c && { x, t: x + ' =', n: (z.nums || [z.a, z.b]).map(val), v: [z.r], a: fix(z.r), lead: 'Work out.', fin: z.back ? `So ${z.back.replace('*', `<b>${big(z.r)}</b>`)}.` : '', set: [c], only: 1 }; });
    return out.every(Boolean) ? out : null;
  }

  // the first and last words of a sum worked with easier numbers: 1.2 ÷ 0.4 as 12 ÷ 4, 0.9 × 0.6 as 9 × 6
  const big = v => fix(v).replace(/^\d{4,}/, w => w.replace(/\B(?=(\d{3})+$)/g, ','));      // 1,500
  function of(c, z) {
    const m = String(c.of || '').match(/^([\d.]+) ([×÷]) ([\d.]+)$/); if (!m) return {}; const v = +calc[OP[m[2]]](+m[1], +m[3]).toFixed(6), n = dec(m[1]) + dec(m[3]), of = [m[1], m[3], fix(v)], a = `<span class="dm-a">${fix(v)}</span>`;
    if (m[2] === '÷' && +m[3] === z.b) { const p = ['tenths', 'hundredths', 'thousandths'][String(Math.round(z.a / +m[1])).length - 2]; return { of, lead: `${m[1]} is ${big(z.a)} ${p}. Work out ${big(z.a)} ÷ ${z.b} first.`, tail: `${fix(z.a / z.b)} ${p} is ${fix(v)}. So ${c.of} = ${a}.`, why: `We share ${p} the same way as ones.` }; }
    if (m[2] === '÷') { const up = z.a / +m[1], left = z.a % z.b; return { of, lead: up > 1 ? `Make both numbers ${fix(up)} times as large: ${c.of} is the same as ${big(z.a)} ÷ ${big(z.b)}.` : `Make both numbers ${fix(1 / up)} times smaller: ${c.of} is the same as ${big(z.a)} ÷ ${big(z.b)}.`, tail: left ? '' : `${c.of} = ${a}.`, why: 'Both numbers change the same number of times, so the answer stays the same.' }; }
    return { of, lead: `Work out ${big(z.a)} × ${big(z.b)} first, with no decimal points.`, tail: `The two numbers have ${n} digit${n > 1 ? 's' : ''} after the point in all. So ${c.of} = ${/0$/.test(v.toFixed(n)) ? `${v.toFixed(n)}, the same as ` : ''}${a}.`, why: 'Each digit after a point makes the answer 10 times smaller.' };
  }

  /* ---------- on the page ---------- */
  const TK = () => root.AwsajTK, ANS = '.answer, .ylist .a, .wansv';
  // the problem on screen: its words, and its printed answer or the answer the Guide tells the teacher to look for
  function problem(row) {
    const K = TK(); if (!K || !K.probEl || !K.textOf) return null;
    try {
      let el = K.probEl(), more = ''; if (!el) return null; const probEl = el;
      // the choices of a Circle problem stand side by side with no space: "12 ÷ 3" "12 − 3"
      if (el.querySelector('.pp-circle > span')) { el = el.cloneNode(true); el.querySelectorAll('.pp-circle > span').forEach(x => x.after(document.createTextNode(' ; '))); }
      // a fraction with an empty box on top (the missing numerators) is not its bottom number: ?/9 + ?/9, never 9 + 9
      const bare = x => { const c = x.cloneNode(true); c.querySelectorAll('.kd').forEach(k => k.remove()); return c.textContent.trim(); }, half = f => { const p = [...f.children].map(bare); return p.length > 1 && !p[0] !== !p[p.length - 1]; };
      if ([...el.querySelectorAll('.sfrac, .fr, .frac')].some(half)) { el = el === probEl ? el.cloneNode(true) : el; el.querySelectorAll('.sfrac, .fr, .frac').forEach(f => { if (half(f)) [f.firstElementChild, f.lastElementChild].forEach(x => { if (!bare(x)) x.textContent = '?'; }); }); }
      const words = K.textOf(el, false, true), as = el.matches && el.matches('.answer') ? [el] : [...el.querySelectorAll(ANS)];
      let key = as.map(x => K.textOf(x, true)).join(' ').replace(/^\s*Answer\s*:?/i, '').trim();
      // a homework or assessment page keeps its answers apart from the question
      if (!key) { const at = probEl.closest && probEl.closest('[data-q]'), q = at ? at.dataset.q : ((root.AwsajPlayer.currentProblem && root.AwsajPlayer.currentProblem()) || {}).key, g = ((root.LESSON || {}).guideProblems || {})[q]; key = String((g && g.pans) || '');
        // numbers drawn in columns on the page are not in its words: the paper's own steps write the sum
        if (g && g.pans && !written(words).length && !story(words, key)) more = (g.psteps || []).map(s => s.change || '').find(c => written(c).length) || ''; }
      if (!key) key = [...document.querySelectorAll('#guideBody .g3-look .g3ok')].slice(0, 1).map(x => K.textOf(x, true).replace(/^\W*\u2713/, '')).join(' ').trim();
      return { words: more || words, key, row: row || [] };
    } catch (e) { return null; }
  }
  const now = row => { const P = problem(row); try { return P ? read(P) : { col: null, area: null }; } catch (e) { return { col: null, area: null }; } };
  const partsNow = k => { const P = problem(rowCfgs(topRow())); return P ? parts(k, P) : null; };
  const NAME = { col: 'column', area: 'areamodel' }, rowCfgs = top => { let l = []; try { l = JSON.parse((top && top.dataset.best) || '[]'); } catch (e) { l = []; } return (Array.isArray(l) ? l : []).concat(top ? [...top.querySelectorAll('.gbb')].map(b => b._cfg).filter(Boolean) : []); };
  const topRow = () => document.querySelector('#guide > .gbest-top, #guideBody > .gbest-top');
  // is there one to add for the problem on screen? (player.js bestTop makes a row for a problem that had no tools: homework)
  const any = () => { const r = now([]); return !!(r.col || r.area); };
  // the buttons the row does not have yet, numbered after its other tools
  function join(top) {
    const row = top && top.querySelector('.gbrow'), T = (root.AwsajPlayer || {}).TOOLS || {}; if (!row) return 0;
    row.querySelectorAll('.g3al').forEach(b => b.remove());
    const has = rowCfgs(top), r = now(has), np = row.querySelector('.gbnp'); let n = 0;
    ['col', 'area'].forEach(w => {
      const k = NAME[w], cfg = r[w]; if (!cfg || !T[k] || row.querySelector(`.gbb[data-k="${k}"]:not(.planned)`)) return;
      const b = document.createElement('button'); b.type = 'button'; b.className = 'g3own gbb g3xt g3al'; b.dataset.k = k; b._cfg = cfg;
      b.innerHTML = '<span class="gbn"></span><span class="gbt"></span>'; b.lastChild.textContent = T[k][0];
      b.title = 'Open it with this problem' + (cfg.label ? ': ' + cfg.label : ''); b.onclick = e => { e.preventDefault(); e.stopPropagation(); T[k][1](JSON.parse(JSON.stringify(cfg))); };
      np ? row.insertBefore(b, np) : row.appendChild(b); n++;
    });
    const S = root.AwsajStems; if (n && S && S.numTools) S.numTools(row);
    return n;
  }
  // the Tools drawer: the same numbers when the lesson has no set-up of its own (tk.js setupFor)
  const setup = key => { const w = key === 'column' ? 'col' : key === 'areamodel' ? 'area' : null; return w ? now(rowCfgs(topRow()))[w] : null; };

  const A = { read, written, story, parts, partsNow, of, now, any, join, setup };
  if (typeof module !== 'undefined' && module.exports) { module.exports = A; return; }
  root.AwsajAlways = A;
})(typeof window !== 'undefined' ? window : this);
