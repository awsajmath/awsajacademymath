// What counts as a fault on a finished answer slide. slide_check.js gives it what slide_read.js saw on the screen; nothing is
// opened here. judgeLesson(slides) -> [{ n: slide, part, no: problem number, q, is: kind, what: words for a person }]
'use strict';
const KINDS = {
  sum: 'a number sentence that is not true', point: 'the decimal point is missing', empty: 'an answer box stays empty', box: 'a box shows another number than the answer',
  spare: 'a find-all problem keeps an empty box (its answers are only in the green bar)', gone: 'the answer is not on the slide', ring: 'no choice is ringed', wrongring: 'the ringed choice is not the answer', code: 'code on the slide',
  hidden: 'numbers of the problem are hidden', covered: 'something covers the words or the picture', off: 'words run off the slide', words: 'words on top of words'
};

// ---- numbers, exact: a fraction of two whole numbers
const gcd = (a, b) => { a = a < 0n ? -a : a; while (b) [a, b] = [b, a % b]; return a || 1n; };
const F = (n, d = 1n) => { if (d < 0n) { n = -n; d = -d; } const g = gcd(n, d); return { n: n / g, d: d / g }; };
const num = t => { t = t.replace(/,/g, ''); const [a, b = ''] = t.split('.'); return F(BigInt((a || '0') + b), 10n ** BigInt(b.length)); };
const add = (a, b) => F(a.n * b.d + b.n * a.d, a.d * b.d), neg = a => F(-a.n, a.d), mul = (a, b) => F(a.n * b.n, a.d * b.d), div = (a, b) => (b.n ? F(a.n * b.d, a.d * b.n) : null);
const cmp = (a, b) => { const x = a.n * b.d - b.n * a.d; return x < 0n ? -1 : x > 0n ? 1 : 0; };

// units: [kind, size]. Place value words are plain numbers (3 tens = 30)
const U = {};
const unit = (names, kind, n, d = 1) => names.split(' ').forEach(x => { U[x] = [kind, F(BigInt(n), BigInt(d))]; });
unit('mm millimeter millimeters', 'length', 1); unit('cm centimeter centimeters', 'length', 10); unit('m meter meters', 'length', 1000); unit('km kilometer kilometers', 'length', 1000000);
unit('in inch inches', 'long', 1); unit('ft foot feet', 'long', 12); unit('yd yard yards', 'long', 36); unit('mi mile miles', 'long', 63360);
unit('g gram grams', 'mass', 1); unit('kg kilogram kilograms', 'mass', 1000); unit('oz ounce ounces', 'weight', 1); unit('lb pound pounds', 'weight', 16);
unit('mL ml milliliter milliliters', 'water', 1); unit('cL', 'water', 10); unit('L l liter liters', 'water', 1000);
unit('s sec second seconds', 'time', 1); unit('min minute minutes', 'time', 60); unit('h hr hour hours', 'time', 3600); unit('day days', 'time', 86400); unit('week weeks', 'time', 604800);
unit('month months', 'months', 1); unit('year years', 'months', 12);
unit('dh dirham dirhams', 'money', 1); unit('QR riyal riyals', 'money', 100);
unit('one ones', '', 1); unit('ten tens', '', 10); unit('hundred hundreds', '', 100); unit('thousand thousands', '', 1000); unit('million millions', '', 1000000);
unit('half halves', '', 1, 2); unit('third thirds', '', 1, 3); unit('fourth fourths quarter quarters', '', 1, 4); unit('fifth fifths', '', 1, 5); unit('sixth sixths', '', 1, 6); unit('seventh sevenths', '', 1, 7); unit('eighth eighths', '', 1, 8); unit('ninth ninths', '', 1, 9); unit('tenth tenths', '', 1, 10); unit('twelfth twelfths', '', 1, 12); unit('hundredth hundredths', '', 1, 100); unit('thousandth thousandths', '', 1, 1000); unit('whole wholes', '', 1);

const N = '(?:\\d{1,3}(?:,\\d{3})+|\\d+)(?:\\.\\d+)?|\\.\\d+';
const TOK = new RegExp(`\\s*(?:(?<mix>\\d+ \\d+\\/\\d+)|(?<fr>\\d+\\/\\d+)|(?<num>${N})|(?<word>[A-Za-z]+)|(?<op>[+\\u2212\\u2013\\-×÷*·:()%²³^]|[=<>≠≈≤≥]|□|[^\\s]))`, 'gy');
function lex(t) {
  const o = []; TOK.lastIndex = 0; let m;
  t = t.replace(/(\d) of (?=\d)/g, '$1 × ');
  while (TOK.lastIndex < t.length && (m = TOK.exec(t))) { const g = m.groups, k = Object.keys(g).find(k => g[k] != null); o.push({ k, t: g[k], at: m.index }); }
  return o;
}
const RELS = '=<>', OPS = { '+': 1, '−': 1, '–': 1, '-': 1, '×': 2, '÷': 2, '*': 2 };
// words that may stand just before or after a number sentence; any other word there means the sentence is longer than what was read
const JOIN = /^(?:so|and|or|because|is|that|then|check|answer|both|since|know|but|if|when|step|first|next|last|also|true|false|yes|no|find|solve|work|complete|write|here|in|for|to|say|says|use|with|now|we|it|fact|facts|equation|sum|try|example|add|subtract|multiply|divide|count|left|right|by)$/i;

// one side: its value, the units in it; null = not something to work out
function side(T, words) {      // words 0: "4 + 2 = 6 tens" is also right when it counts in tens

  let i = 0, units = new Set(), bare = 0, bad = false;
  const atom = () => {
    const t = T[i]; if (!t) return null;
    if (t.t === '(') { i++; const v = expr(); if (!v || !T[i] || T[i].t !== ')') return null; i++; return post(v); }
    if (/^[-−–]$/.test(t.t)) { i++; const v = atom(); return v && neg(v); }
    let v = null;
    if (t.k === 'mix') { const [a, b, c] = t.t.split(/[ /]/).map(BigInt); if (!c) return null; v = add(F(a), F(b, c)); }
    else if (t.k === 'fr') { const [a, b] = t.t.split('/').map(BigInt); if (!b) return null; v = F(a, b); }
    else if (t.k === 'num') v = num(t.t);
    if (!v) return null; i++;
    const u = T[i]; let had = false;
    if (u && u.k === 'word') { const x = U[u.t] || U[u.t.toLowerCase()]; if (!x) { bad = true; return null; } i++; had = true; if (x[0]) { units.add(x[0] + '|' + x[1].n + '/' + x[1].d); v = { ...v, u: x }; } else { if (words !== 0) v = mul(v, x[1]); had = false; }
      if (T[i] && /^[²³^]$/.test(T[i].t)) { bad = true; return null; }      // square units
     }
    if (!had) bare++;
    return post(v);
  };
  const post = v => { while (T[i] && /^[²³%^]$/.test(T[i].t)) { const p = T[i].t; i++; if (p === '%') v = mul(v, F(1n, 100n)); else { let e = p === '²' ? 2 : 3; if (p === '^') { if (!T[i] || T[i].k !== 'num') { bad = true; return v; } e = +T[i].t; i++; } let r = F(1n); if (e > 12) { bad = true; return v; } for (let k = 0; k < e; k++) r = mul(r, v); v = r; } } return v; };
  const conv = v => (v.u ? { ...mul(v, v.u[1]), done: 1 } : v);
  const term = () => { let v = atom(); while (v && T[i] && OPS[T[i].t] === 2) { const o = T[i++].t, w = atom(); if (!w) return null; const r = o === '÷' ? div(v, w) : mul(v, w); if (!r) return null; r.u = o === '÷' && v.u && w.u ? undefined : v.u || w.u; v = r; } return v; };
  const expr = () => { let v = term(); while (v && T[i] && OPS[T[i].t] === 1) { const o = T[i++].t, w = term(); if (!w) return null; const u = v.u || w.u, same = v.u === w.u; if (!same && v.u && w.u) { v = conv(v); const c = conv(w); v = { ...add(v, o === '+' ? c : neg(c)), u: [v.u ? v.u[0] : u[0], F(1n)] }; } else v = { ...add(v, o === '+' ? w : neg(w)), u }; } return v; };
  const v = expr();
  // 1 kg 200 g, 2 h 15 min: one amount in two units
  if (v && v.u && T[i] && T[i].k === 'num') { let s = conv(v), k = v.u[0]; while (T[i] && T[i].k === 'num') { const w = atom(); if (!w || !w.u || w.u[0] !== k) return null; s = add(s, conv(w)); } return i === T.length && !bad ? { ...s, u: [k, F(1n)], units, bare } : null; }
  return v && i === T.length && !bad ? { ...v, units, bare } : null;
}
// "17 ÷ 5 = 3 r 2"
function remainder(L, R) {
  const r = R.findIndex(t => t.k === 'word' && /^(?:r|R|remainder)$/.test(t.t)); if (r < 1) return null;
  const l = L.map(t => t.t).join(' ').match(/^([\d,]+) ÷ ([\d,]+)$/); if (!l || R.length !== r + 2 || R[r + 1].k !== 'num') return undefined;
  const [a, b, q, m] = [l[1], l[2], R[0].t, R[r + 1].t].map(x => +x.replace(/,/g, '')); return r === 1 && a === b * q + m && m < b;
}
// all number sentences of a line of words that are not true: [[the sentence, 1 when Show answer wrote part of it]]
function untrue(line) {
  const out = [];
  const plain = line.replace(/ ¶ (?=[+−×÷] ?[⟦\d])/g, ' # ').replace(/ · /g, ' ¦ ').replace(/\b\d+[a-z]\b/g, '□').replace(/⟦?\d+⟧? : ⟦?\d+⟧?/g, ' □ ').replace(/[^ ]*\d\?\d[^ ]*|\d+\.\s*(?:□|⟦\d*⟧)(?:\s*\d+)?/g, ' □ ').replace(/[\d,]+(?:, [\d,.]+)* or [\d,.]+ ?\?/g, ' ¦ ').replace(/(\d(?: [a-z]+)?) with \d+ left/g, '$1 # ').replace(/(?:\d+, )+\d+(?= [a-z]+ =)/g, ' # ').replace(/[“"][^”"]*[”"]/g, ' ¦ ').replace(/○\([^)]*\)+/g, ' ¦ ').replace(/◉\(((?:[a-e]\) )?)/g, ' ¦ ');
  for (const seg of plain.replace(/(\d⟧?) ?\. ?⟦(?=\d)/g, (m, a) => a.replace('⟧', '') + '.').replace(/(\d⟧? [a-z]+s?), (?=⟦?\d)/g, '$1 # ').replace(/\?(?= [+−×÷=])/g, '□').replace(/⟧ = \?/g, '⟧ = □').split(/[¶¦;|?!“”"→•]|\.(?=\s|$)|,(?!\d{3})|:(?!\d\d)|(?:^|\s)[a-h]\)/)) {
    if (!/[=<>]/.test(seg)) continue;
    const mine = seg.replace(/⟦\s*([^⟧]*?)\s*⟧/g, (m, a) => a + '\u0001'), T = lex(mine.replace(/\u0001/g, ' ')), wrote = seg.includes('⟦');
    let a = 0;
    while (a < T.length) {        // the longest run that holds only numbers, signs and units
      while (a < T.length && !/^(?:mix|fr|num)$/.test(T[a].k) && !/^[(−–\-□]$/.test(T[a].t)) a++;
      let b = a; while (b < T.length && (/^(?:mix|fr|num)$/.test(T[b].k) || /^[+−–\-×÷*()%²³^=<>□]$/.test(T[b].t) || (T[b].k === 'word' && b > a && (U[T[b].t] || U[T[b].t.toLowerCase()] || (/^(?:r|R|remainder)$/.test(T[b].t)))))) b++;
      if (b === a) { a++; continue; }
      const a0 = a, R = T.slice(a, b), before = T[a - 1], after = T[b]; a = b;
      if (!R.some(t => RELS.includes(t.t))) continue;
      const okB = before && /^[+×÷=,]$/.test(before.t) ? false : before && /^and$/i.test(before.t) && T[T.indexOf(before) - 1] && (T[T.indexOf(before) - 1].k !== 'word' || U[T[T.indexOf(before) - 1].t.toLowerCase()]) ? false : !before || (before.k === 'word' ? JOIN.test(before.t) : /^[)\]&]$/.test(before.t) === false && !/^[xyn_≈≠/#:]$/.test(before.t)), okA = after && /^(?:and|or)$/i.test(after.t) && T[b + 1] && T[b + 1].k !== 'word' && !/[=<>]/.test(T.slice(b + 1).map(t => t.t).join('')) ? false : !after || (after.k === 'word' ? JOIN.test(after.t) : !/^[≈≠/_:·#⁰¹⁴-⁹]$/.test(after.t));
      const P = [[]], S = []; for (const t of R) { if (RELS.includes(t.t)) { S.push(t.t); P.push([]); } else P[P.length - 1].push(t); }
      const two = p => /^(?:num word ){2,}$/.test(p.map(t => t.k + ' ').join(''));      // "4 km = 4000 m 900 cm = 9 m" is two number sentences side by side
      for (let k = 0; k < S.length; k++) {
        if ((k > 0 && two(P[k])) || (k + 1 < S.length && two(P[k + 1]))) continue;
        const L = P[k], Q = P[k + 1]; if (!L.length || !Q.length || L.concat(Q).some(t => t.t === '□') || (k === 0 && (!okB || (before && L[0] && /^[−–\-]$/.test(L[0].t)))) || (k + 1 === S.length && !okA)) continue;
        const rem = S[k] === '=' ? remainder(L, Q) : null; let bad;
        if (rem !== null) { if (rem === undefined) continue; bad = !rem; }
        else {
          let x = side(L), y = side(Q); if (!x || !y) continue;
          const all = new Set([...x.units, ...y.units]);
          if (all.size === 1 && !x.units.size !== !y.units.size && /^time/.test([...all][0])) continue;      // 3 days = 24 + 24 + 24 (hours)
          if (all.size > 1) { if (!x.u || !y.u || x.u[0] !== y.u[0]) continue; x = mul(x, x.u[1]); y = mul(y, y.u[1]); }
          const wrong = (x, y) => { const c = cmp(x, y); return S[k] === '=' ? c !== 0 : S[k] === '<' ? c >= 0 : c <= 0; };
          bad = wrong(x, y); if (bad && L.concat(Q).some(t => t.k === 'word' && (U[t.t] || U[t.t.toLowerCase()] || [1])[0] === '')) { const a = side(L, 0), b = side(Q, 0); if (a && b && !all.size) bad = wrong(a, b); }
        }
        if (bad) out.push([L.map(t => t.t).join(' ') + ' ' + S[k] + ' ' + Q.map(t => t.t).join(' '), wrote ? 1 : 0]);
      }
    }
  }
  return out;
}

const CODE = /&(?:lt|gt|amp|nbsp|times|divide|quot|#\d+);|<\/?(?:span|b|i|div|svg|sup|sub|br|p|small|text|tspan)\b[^>]*>|\bundefined\b|\bNaN\b|\[object |\$\{|\{\{|\\u[0-9a-f]{4}/i;
const JUDGE = /\b(?:true|false|right|wrong|correct|mistakes?|error|agree|says?|said|thinks?|wrote|writes|always|sometimes|never|sense|is this|is it)\b|\bIs\b|\bAre\b|\bDoes\b/i;
const nums = t => (t.replace(/⟦|⟧/g, '').match(new RegExp(`\\d+ \\d+/\\d+|\\d+/\\d+|\\d+:\\d\\d|${N}`, 'g')) || []).map(x => x.replace(/,/g, ''));
const flat = t => t.replace(/−/g, '-').replace(/[\s,⟦⟧¶]/g, '').toLowerCase();
const letters = t => t.toLowerCase().replace(/^[a-h]\)\s*/, '').replace(/[^\p{L}\d/.:%<>=+−×÷-]/gu, '').replace(/[.]+$/, '');
const cut = (t, n = 110) => { t = t.replace(/⟦\s*|\s*⟧/g, '').replace(/ ¶ /g, ' / ').replace(/○\(([^)]*\)?[^)]*)\)/g, '$1').replace(/^[★ ]+/, '').trim(); return t.length > n ? t.slice(0, n) + '…' : t; };

function judgeSlide(s, next) {
  const out = [], list = /answers$/i.test(s.bar), learn = s.sec === 'Learn', beside = /^(?:Mastery|Homework)$/.test(s.part || '') || /^(?:Mastery|Homework)/.test(s.bar);      // beside: the answer is written next to the problem and its blanks stay empty
  const say = (p, is, what) => out.push({ n: s.n, part: s.bar || s.sec, no: p ? p.no : '', q: p ? p.q : '', is, what, words: p ? cut(p.before.replace(s.talk || '\u0002', '')) : '' });
  const parts = s.line ? s.line.replace(/^Answer:\s*/, '').split(' | ') : []; if (parts.length === s.probs.length) s.probs.forEach((p, k) => { if (!p.line) p.line = parts[k]; });      // an exit ticket has one answer line for its problems
  s.probs.forEach((p, k) => {
    const after = (s.talk ? p.after.replace(s.talk, ' ') : p.after), judge = JUDGE.test(p.before), line = p.line || '';
    if (CODE.test(after) || CODE.test(p.before)) say(p, 'code', cut((after.match(CODE) || p.before.match(CODE))[0]));
    if (learn) return;
    // 1 every number sentence is true (one that the problem asks to judge may be false when it was there before)
    const said = new Set(), false0 = judge ? untrue(p.before).concat(...(p.pic || []).concat((p.ch || []).map(c => c[0])).map(untrue)) : [];
    if (/%/.test(p.before) && /\b(?:of|number|cost|price|full|whole)\b/i.test(p.before)) false0.pc = 1;      // "10% = 8" is short for 10% of the amount
    if (!p.boxes.some(b => b.point)) for (const [t, wrote] of untrue(list || beside ? line : after).concat(...(list || beside ? [] : p.drawn || []).map(d => untrue(d).map(x => [x[0], 0])))) { if (said.has(t) || (false0.pc && t.split(/[=<>]/).filter(x => /%/.test(x)).length === 1) || (!wrote && judge && (false0.some(x => x[0] === t) || !untrue(line).some(x => x[0] === t)))) continue; said.add(t); const half = line.match(/^(?:Answer: )?(\d+)\/(\d+)$/); if (half && t.endsWith('= ' + half[2])) say(p, 'empty', `the box over ${half[2]}. Answer: ${half[1]}/${half[2]}`); else say(p, 'sum', t); }
    if (/\badd parentheses|write parentheses/i.test(p.before) && !beside) for (const m of after.matchAll(/Parentheses: ([^¶(]+?)(?= ¶|$)/g)) untrue(m[1]).forEach(x => say(p, 'sum', x[0] + ' (its parentheses are not written in)'));
    // 2 the boxes are filled, with the answer
    const spare = /find all|all the|every|\bways?\b/i.test(p.before) || /\bvary\b|\bany\b|e\.g\.|example/i.test(line);
    p.boxes.forEach(b => {
      if (b.point && !list) return say(p, 'point', `${b.an} is written ${b.got.replace(/[\s¶]/g, ' ')}`);
      if ((list || beside) && line) return;
      const got = flat(b.got).replace(/^\.$/, ''); if (!got) return say(p, spare ? 'spare' : 'empty', 'Answer: ' + cut(line.replace(/^Answer:\s*/, '') || (b.an || '?')));
      if (b.an && flat(b.an) !== got && flat(b.an).replace(/:/g, '') !== got) say(p, 'box', `shows ${got}, should be ${b.an}`);
    });
    const loose = !list && !beside && /[=<>] ⟦\d+⟧ (\d+)(?= ¶|$)/.exec(after); if (loose) say(p, 'sum', cut(loose.input.slice(Math.max(0, loose.index - 12), loose.index + loose[0].length)) + ' (a fraction without its line)');
    // 3 the warm-up and Check boxes agree with their answers slide
    if (next && next.probs[k] && next.probs[k].line && next.probs[k].no === p.no) {
      const key = next.probs[k].line, have = nums(key), html = [...after.matchAll(/(?:\d+ )?(?:⟦[^⟧]*⟧|\d+)\/(?:⟦[^⟧]*⟧|\d+)|⟦[^⟧]*⟧/g)].filter(m => m[0].includes('⟦')).map(m => m[0]).flatMap(nums), mine = html.concat((p.wrote || []).flatMap(nums).filter(x => !have.some(h => h.split(/[ /]/).includes(x))));
      if (have.length && mine.length && !/(?:halves|thirds?|fourths?|fifths?|sixths?|sevenths?|eighths?|ninths?|tenths?|twelfths?)\b/.test(key) && !have.some(h => /:/.test(h) && h.split(':').join() === mine.join()) && !p.boxes.some(b => b.point || (b.an && /:/.test(b.an)))) { const no = mine.filter(x => !have.some(h => h === x || h.replace(/^\d+ /, '') === x || +h === +x || (h.split('/')[0] === x && /□ ?(?:[a-z]+s\b|\/)/.test(p.before)))); if (no.length === mine.length || (no.length && have.some(h => h.includes('/')))) say(p, 'box', `shows ${mine.join(' and ')}, the answers slide says ${cut(key.replace(/^= /, ''), 60)}`); }
    }
    // 4 the right choice is ringed
    if (p.ch && !list) {
      const on = p.ch.filter(c => c[1]).map(c => c[0]);
      if (!on.length) { if (/circle|choose|tick|pick|which|true|yes|ring/i.test(p.before) && !/like best|order|smallest to|greatest to|sort/i.test(p.before) && !p.marks) say(p, 'ring', 'Answer: ' + cut(line.replace(/^Answer:\s*/, '') || '?')); }
      else if (line) {
        const L = line.replace(/^Answer:\s*/, ''), hit = p.ch.filter(c => { const a = letters(c[0]); return a && (letters(L) === a || new RegExp('^(?:[a-h]\\)\\s*)?' + c[0].replace(/^[a-h]\)\s*/, '').replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?![\\w/]|\\.\\d)', 'i').test(L)); }).map(c => c[0]);
        const bare = L.replace(/\([^)]*\)/g, ' '), told = on.some(c => letters(c).length && letters(bare).includes(letters(c)) && letters(c).length > 1) || on.some(c => new RegExp(`(?:^|[.,;] ?|\\bso )${c.replace(/[^\w]/g, '')} (?:is|has|shows|takes) (?!not|too)`).test(L.replace(/\([^)]*\)/g, ' ')) && /^[A-F]$/.test(c));
        if (hit.length === 1 && !on.includes(hit[0]) && !told) say(p, 'wrongring', `${on.join(' and ')} is ringed, the answer is ${cut(L, 70)}`);
      }
    }
    // a red ring on the picture holds the answer, not a number that was given; every answer has its ring
    if (line && p.rings && !list && !/^(?:Answer:)?\s*(?:for )?(?:example|any|e\.g|if you)|work too|\bor\b|cannot/i.test(line) && !/\bpick\b|^[★ ]*(?:circle|ring) \d+\.|how many exchanges|circle groups|or \d+ more|draw some/i.test(p.before)) {
      const L = nums(line.replace(/\([^)]*\)/g, ' ').replace(/double \d+/g, ' ').replace(/[^.;:,]* (?:have|has|is) [^.;]*(?:left over|not)[^.;]*/g, ' ').replace(/;[^;]* is \d+$/, '')), is = (x, m) => x === m || +x === +m || x.split(/[ /]/).includes(m), R = p.rings.flatMap(nums), ans = cut(line.replace(/^Answer:\s*/, ''), 70);
      p.rings.forEach(t => { const m = nums(t); if (/^(?:1|10|100|1,000)$/.test(t.trim()) && !/circle|\bring|which/i.test(p.before)) return;      // the counter that was exchanged
        if (m.length === 1 && t.length < 14 && L.length && !nums(line).some(x => is(x, m[0])) && !new RegExp(`(?:circle|ring|draw|does)[^.]*\\b${m[0]}\\b`, 'i').test(p.before) && !(R.length > 1 && (new Set(R).size > 1 || R.every(a => a === R[0])))) say(p, 'wrongring', `${t} is ringed, the answer is ${ans}`); });
      if (/circle|\bring/i.test(p.before) && !judge && !/ to |\d+s?: \d/.test(line) && !/circle the start/i.test(p.before) && !/shade|color/i.test(p.before) && nums(line.split(/[:“(;]/)[0]).length > 1 && L.length > 1 && R.length) { const no = nums(line.replace(/^Answer: ?/, '').split(/[:“(;]/)[0]).filter(x => !R.some(m => is(m, x)) && (p.pic || []).includes(x)); if (no.length && L.some(x => R.some(m => is(m, x)))) say(p, 'wrongring', `${no.join(' and ')} has no ring, the answer is ${ans}`); }
    }
    // 5 the answer can be seen
    if (p.inbox && line && !s.talk) { const seen = after.replace(line, ' ').replace(/^.*?Answer:\s*$/, ''), all = nums(seen).concat((p.pic || []).flatMap(nums), (p.drawn || []).flatMap(nums)); const miss = nums(line.replace(/\([^)]*\)/g, ' ')).filter(x => !all.some(a => a === x || +a === +x || a.split(/[ /]/).includes(x)) && !x.split(/[ /:]/).every(y => all.some(a => a.split(/[ /]/).includes(y)))); if (miss.length && miss.length === nums(line.replace(/\([^)]*\)/g, ' ')).length) say(p, 'gone', 'Answer: ' + cut(line.replace(/^Answer:\s*/, ''))); }
    // 6 the numbers of the problem are on the screen
    if (p.hidden) { const all = nums(after).concat((p.pic || []).flatMap(nums), (p.drawn || []).flatMap(nums)), h = p.hidden.filter(t => nums(t).some(x => !all.some(a => a === x || a.split(/[ /]/).includes(x)))); if (h.length) say(p, 'hidden', cut(h.join(' '))); }
  });
  if (CODE.test(s.small || '') || CODE.test(s.bar || '')) say(null, 'code', 'title bar: ' + cut((s.small || s.bar).slice(0, 60)));
  // 7 nothing covered or cut off
  const by = {}, again = new Set(s.probs.flatMap(p => (p.wrote || []).concat(p.drawn || [], p.rings || [])).map(t => t.trim())); (s.covered || []).forEach(c => { if (/^.$/u.test(c.t) || (c.by && /answer picture/.test(c.by) && (again.has(c.t.trim()) || s.probs.some(p => /cross (?:out|off)/i.test(p.before)) || /\?|\bhere\b/.test(c.t) || (/^(?:[1-9]|1[0-2])$/.test(c.t) && /clock|hands?\b|\btimes?\b|turn/i.test(s.probs.map(p => p.before).join(' ')))))) return;      // written again, a prompt that the answer replaces, or a clock hand on its number
    const is = c.why === 'covered' ? 'covered' : c.why === 'off the slide' ? 'off' : 'words'; if (is === 'words' && (/(?:^|\| )[?□…](?: \||$)|\? \||^\? |^[a-z] \| |\| [,.;]$/.test(c.t) || /^(.+) \| \1(?: = .+)?$/.test(c.t) || c.t === '= | ≠')) return;      // the answer takes the place of a ?, or the same number is drawn again
    (by[is] = by[is] || []).push(c.by ? `${c.by === '.wansv' ? 'the answer' : c.by} covers “${c.t}”` : c.t); });
  for (const is in by) say(s.probs.length === 1 ? s.probs[0] : null, is, [...new Set(by[is])].slice(0, 3).join('; '));
  return out;
}
const judgeLesson = S => S.flatMap((s, i) => judgeSlide(s, S[i + 1] && /^(Warm-up|Check) answers$/i.test(S[i + 1].bar) && S[i + 1].n === s.n + 1 ? S[i + 1] : null));
module.exports = { judgeLesson, untrue, KINDS };
