/* Extra plans (27 Dec): Show me steps that many of the tools on button 4 and up can share. They are asked last, after every plan a tool has
   of its own, and they read the answer key as well as the words, because the number is often only in the slide's picture ("Write the number").
   Each plan ends on the problem's answer; when the key does not name the numbers there is no plan.

   1 to 100 chart: order (three to six numbers), the smaller or greater of two, read or write a number (numerals and words), the number an
   arrow points to, between which tens and close to which one, equal groups and coins, the number after 29, the next 10 */
(function () {
  'use strict';
  const API = window.AwsajChart; if (!API) return;
  const K = API.K, { E, Y, O, PU, A, sorted, uniq, C, hopsH, chipsIn, wordNum } = K;
  const range = (a, b) => Array.from({ length: Math.max(0, b - a + 1) }, (_, i) => a + i), last = l => l[l.length - 1], numsOf = s => (String(s).match(/\d+/g) || []).map(Number), T = n => Math.floor(n / 10);
  const op = x => `<span class="eq-op">${x}</span>`, read = l => l.length > 7 ? `${l.slice(0, 3).join(', ')} … ${last(l)}` : l.join(', '), and = l => l.length < 2 ? l.join('') : l.slice(0, -1).join(', ') + ' and ' + last(l);
  const TENS = ['', 'ten', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety'], ONES = ['', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine'], TEEN = ['ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen'];
  const wordOf = n => n < 10 ? ONES[n] : n < 20 ? TEEN[n - 10] : n < 100 ? TENS[T(n)] + (n % 10 ? '-' + ONES[n % 10] : '') : n === 100 ? 'one hundred' : null;
  const S_ = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;
  const clean = (X, S) => { X.base(S); S.hid = []; };
  // the key without its notes in brackets: "45 < 47 < 49 (greatest first: 49, 47, 45)"
  const keyOf = P => P.at.replace(/\([^)]*\)/g, ' ').replace(/\s+/g, ' ').trim();

  /* three to six numbers in order, either way */
  function order(X) {
    const { P, t, on } = X; if (!/in order|smallest|greatest|least|biggest/i.test(t)) return null;
    const m = /\d+(?:\s*[,<>]\s*(?:and )?\d+){2,}/.exec(keyOf(P)); if (!m) return null;
    const L = numsOf(m[0]), up = L.every((v, i) => !i || v > L[i - 1]), dn = L.every((v, i) => !i || v < L[i - 1]); if (L.length > 6 || !(up || dn) || !L.every(on)) return null;
    const s = sorted(L), fit = X.crop(s), rows = uniq(s.map(T)), run = up && s.every((v, i) => !i || v === s[i - 1] + 1);
    if (run) return { kind: 'order', eq: done => `${op('In order:')}${E.a(L.join(', '), done)}`, steps: [
      { say: `Start at ${Y(L[0])}.`, run: S => { clean(X, S); fit(S); S.sh[L[0]] = C.y; }, anim: chipsIn([L[0]]) },
      { say: `Count on 1 each time: ${L.map(v => A(v)).join(' ')}.` + E.end('Each number is 1 more than the one before.', `Count on: ${L.map(v => E.b(v)).join(', ')}.`), run: S => { L.slice(1).forEach((v, i) => { S.sh[v] = C.a; X.jump(S, L[i], v); }); }, anim: hopsH(L.slice(1).map((_, i) => i), L.slice(1)) }] };
    const tie = rows.filter(r => s.filter(v => T(v) === r).length > 1), look = rows.length === 1 ? `The tens are the same: ${T(s[0])}. Look at the ones: ${and(L.map(v => O(v % 10)))}.`
      : `Look at the tens first. A lower row has more tens.${tie.length ? ` Same tens, ${tie.map(r => and(s.filter(v => T(v) === r))).join('; ')}: look at the ones.` : ''}`;
    return { kind: 'order', eq: done => `${op(up ? 'Smallest first:' : 'Greatest first:')}${E.a(L.join(', '), done)}`, steps: [
      { say: `Find each number: ${and(s.map(v => Y(v)))}.`, run: S => { clean(X, S); fit(S); s.forEach(v => { S.sh[v] = C.y; }); }, anim: chipsIn(s) },
      { say: look, run: () => { }, anim: chipsIn(s) },
      { say: `${up ? 'Read on from the smallest' : 'Read back from the greatest'}: ${L.map(v => A(v)).join(', ')}.` + E.end('Numbers get bigger as you read on and go down.', `${E.b(s[0])} is the smallest. ${E.b(last(s))} is the greatest.`), run: S => { s.forEach(v => { S.sh[v] = C.a; }); }, anim: chipsIn(L) }] };
  }
  /* "Which is smaller? Circle. 45 54" */
  function pick(X) {
    const { P, t, on } = X, m = /which (?:number )?is (smaller|greater|bigger|larger|less|more)\b[^\d]*(\d+)[^\d]+(\d+)\s*$/i.exec(t); if (!m) return null;
    const d = [+m[2], +m[3]], up = !/smaller|less/i.test(m[1]), v = up ? Math.max(...d) : Math.min(...d), [lo, hi] = sorted(d), w = m[1].toLowerCase(); if (lo === hi || !d.every(on) || numsOf(P.at)[0] !== v) return null;
    const same = T(lo) === T(hi), fit = X.crop(d);
    return { kind: 'bigger', eq: done => `${op(`The ${w} number:`)}${E.a(v, done)}`, steps: [
      { say: `Find ${Y(d[0])} and ${Y(d[1])}.`, run: S => { clean(X, S); fit(S); d.forEach(x => { S.sh[x] = C.y; }); }, anim: chipsIn(d) },
      { say: same ? `Same tens: ${T(lo)}. Look at the ones: ${O(lo % 10)} and ${O(hi % 10)}.` : `Look at the tens: ${O(T(d[0]))} tens and ${O(T(d[1]))} tens.`, run: () => { }, anim: chipsIn(d) },
      { say: `${same ? `${hi % 10} ones is more than ${lo % 10} ones` : `${T(hi)} tens is more than ${S_(T(lo), 'ten')}`}. So ${A(v)} is the ${w} number.` + E.end('Numbers get bigger as you read on and go down.', `${E.b(hi)} is more than ${E.b(lo)}.`), run: S => { S.sh[v] = C.a; }, anim: chipsIn([v]) }] };
  }
  /* the number in a picture of tens and ones, a numeral for a word, a word for a numeral: down the tens, then along the ones */
  function readN(X) {
    const { P, t, on } = X, key = keyOf(P); let n = null, m, words = /in words|word bank|“\w+-\w+”/i.test(t);
    if (/how many more|needs/i.test(t)) return null;
    if ((m = /\bwrite (\d+) (?:in words|as “)/i.exec(t)) || (m = /\bwrites (\d+) as/i.exec(t))) { n = +m[1]; words = true; if (wordNum(key.replace(/^(?:false|true)\.?\s*/i, '').replace(/\W+$/, '')) !== n) return null; }
    else if (/numeral|which is [a-z-]+\?/i.test(t) && !words) { m = /(?:numeral\.|write|which is)\s*([a-z]+(?:-[a-z]+)?)\b/i.exec(t); n = m ? wordNum(m[1]) : null; if (!n) { m = /\b([a-z]+-[a-z]+)\b/i.exec(t); n = m ? wordNum(m[1]) : null; } if (!numsOf(key).includes(n)) return null; words = true; }
    else if (/^(?:★ ?)*(?:write the number|count the (?:straws|cubes|rods))|what is the number|draw tens and ones to show|in numerals/i.test(t) && !/arrow|\bin \d+s\b|[<>]|pattern|missing/i.test(t)) {
      if ((m = /to show (\d+)/i.exec(t))) n = +m[1];
      else if ((m = /(\d+) tens?(?: (?:and )?(\d+) ones?)?/i.exec(P.at))) { n = 10 * m[1] + +(m[2] || 0); if (!numsOf(P.at).includes(n)) return null; }
      else if ((m = /(\d+)/.exec(key))) n = +m[1]; words = words && /[a-z]+-[a-z]+/i.test(key); }
    if (!n || !on(n) || !on(1) || n < 11 || n > 99) return null;
    const te = T(n), o = n % 10, L = range(1, te).map(i => i * 10), R = range(1, o).map(i => te * 10 + i), fit = X.crop([1, n]), w = wordOf(n);
    const say = words ? n < 20 ? `We write ${A(n)} and say ${A(w)}.` : `${te} tens is ${O(TENS[te])}.${o ? ` ${S_(o, 'one')} is ${PU(ONES[o])}.` : ''} So ${n} is ${A(w)}.` : `${S_(te, 'ten')}${o ? ` and ${S_(o, 'one')}` : ''} is ${A(n)}.`;
    return { kind: 'place', eq: done => `${E.g(te * 10)}${o ? op('+') + E.g(o) : ''}${op('=')}${E.a(words ? `${n}, ${w}` : n, done)}`, steps: [
      { say: `Count the tens. Go down ${S_(te, 'row')}: ${L.map(v => O(v)).join(' ')}.`, run: S => { clean(X, S); fit(S); L.forEach((v, i) => { S.sh[v] = C.o; if (i) X.jump(S, L[i - 1], v); }); }, anim: L.length > 1 ? hopsH(L.slice(1).map((_, i) => i), L.slice(1)) : chipsIn(L) },
      o ? { say: `Count the ones. Go on ${o} more: ${R.map(v => PU(v)).join(' ')}.`, run: S => { S.jumps = []; R.forEach(v => { S.sh[v] = C.p; }); }, anim: chipsIn(R) } : null,
      { say: say + E.end(o ? 'The first digit is the tens. The second digit is the ones.' : 'There are no ones, so the last digit is 0.', words ? `${E.b(n)} is ${w}.` : `${S_(te, 'ten').replace(te, E.b(te))}${o ? `, ${S_(o, 'one').replace(o, E.b(o))}` : ''}: ${E.b(n)}.`), run: S => { S.jumps = []; S.sh[n] = C.a; }, anim: chipsIn([n]) }].filter(Boolean) };
  }
  /* an arrow on a number line in tens: between which tens, then on in ones, or close to which one */
  function arrow(X) {
    const { P, t, on } = X; if (!/\barrows?\b|\bestimate\b/i.test(t) || /\bmm\b|\bcm\b|[½¼]/.test(t)) return null;
    const about = /estimate|about|closer/i.test(t + ' ' + P.at), key = keyOf(P); let N = [], m;
    if (about) {
      if ((m = /\babout (\d+)/i.exec(key))) N = [+m[1]]; else if ((m = /(\d+): /.exec(key))) N = [...key.matchAll(/(?<!\d)(\d+): /g)].map(x => +x[1]);
      else if ((m = /estimate (?:where )?(\d+)(?! *,)/i.exec(t))) N = [+m[1]];
      else if ((m = /^([A-Z][a-z]+)\./.exec(key))) { const c = new RegExp(`${m[1]} says: “[^”]*?(\\d+)`).exec(t); N = c ? [+c[1]] : []; }
    } else { const L = numsOf(key); N = /numbers|arrows/i.test(t) ? L : L.length ? [last(L)] : []; }
    N = uniq(N); if (!N.length || N.length > 3 || !N.every(n => n % 10 && n < 100 && (T(n) ? on(T(n) * 10) || on(n) : true) && on(n) && on(T(n) * 10 + 10))) return null;
    const steps = []; N.forEach((n, j) => {
      const a = T(n) * 10, b = a + 10, o = n % 10, R = range(1, o).map(i => a + i), fit = X.crop([on(a) ? a : a + 1, b]), end = j === N.length - 1, near = o === 5 ? `halfway between ${a} and ${b}` : o > 5 ? `closer to ${b}` : `closer to ${a}`;
      if (N.length === 1) steps.push({ say: `It is between ${Y(a)} and ${Y(b)}. Find them.`, run: S => { clean(X, S); fit(S); [a, b].filter(on).forEach(v => { S.sh[v] = C.y; }); }, anim: chipsIn([a, b]) });
      steps.push({ say: `${N.length > 1 ? `${n} is between ${Y(a)} and ${Y(b)}. ` : ''}${about ? `${n} is ${O(o)} past ${a} and ${PU(10 - o)} before ${b}.` : `Count on from ${a}: ${R.map(v => O(v)).join(' ')}.`}${N.length > 1 && about ? ` It is ${A(near)}.` : ''}${!about && N.length > 1 ? ` The arrow is on ${A(n)}.` : ''}`,
        run: S => { clean(X, S); fit(S); [a, b].filter(on).forEach(v => { S.sh[v] = C.y; }); R.forEach(v => { S.sh[v] = C.o; }); if (about) range(n + 1, b - 1).forEach(v => { S.sh[v] = C.p; }); if (N.length > 1) S.sh[n] = C.a; }, anim: chipsIn(R) });
      if (N.length === 1) steps.push({ say: about ? `So ${A(n)} is ${near}.` : `The arrow is on ${A(n)}.`, run: S => { S.sh[n] = C.a; }, anim: chipsIn([n]) });
      if (end) last(steps).say += about ? E.end('5 ones is halfway between two tens.', o === 5 ? `${E.b(n)} is halfway.` : `${E.b(n)} is ${near.replace(/(\d+)$/, x => E.b(x))}.`) : E.end('First find the tens. Then count the ones.', `${E.b(a)}, then ${E.b(o)} more: ${E.b(n)}.`);
    });
    return { kind: 'arrow', eq: done => `${op(about ? 'About' : 'The arrow:')}${E.a(N.join(', '), done)}`, steps };
  }
  /* an arrow on a number line that counts in 10s: count the marks from the start of the line */
  function tensLine(X) {
    const { P, t, on } = X; if (!/\barrows?\b/i.test(t) || /estimate|about/i.test(t)) return null; let m;
    const key = keyOf(P), N = uniq((m = /arrows? (?:is|are) (?:on|pointing to) ([\d, and]+)/i.exec(key)) ? numsOf(m[1]) : /\d+: /.test(key) ? [...key.matchAll(/(?<!\d)(\d+): /g)].map(x => +x[1]) : numsOf(key));
    if (!N.length || N.length > 3 || !N.every(n => n && n % 10 === 0 && on(n))) return null;
    const a = (m = /line starts at (\d+)/i.exec(t + ' ' + P.at)) ? +m[1] : (m = /[.] ([1-9]0)(?:[1-9]0|100)+(?= |$)/.exec(t)) ? +m[1] : 0, draw = /draw arrows/i.test(t); if (N.some(n => n <= a)) return null; const fit = X.crop([a ? a : 1, Math.max(...N)]), steps = [];
    steps.push({ say: `The line starts at ${Y(a)}. Each mark is 10 more.`, run: S => { clean(X, S); fit(S); if (on(a)) S.sh[a] = C.y; }, anim: chipsIn(on(a) ? [a] : []) });
    N.forEach(n => { const L = range(1, (n - a) / 10).map(i => a + 10 * i), J = (on(a) ? [a] : []).concat(L); steps.push({ say: `Count in 10s: ${L.map(v => v === n ? A(v) : O(v)).join(' ')}. ${draw ? `Draw the arrow at mark ${L.length}: ${A(n)}.` : `The arrow is on ${A(n)}.`}`, run: S => { clean(X, S); fit(S); if (on(a)) S.sh[a] = C.y; J.slice(1).forEach((v, i) => X.jump(S, J[i], v)); L.forEach(v => { S.sh[v] = C.o; }); S.sh[n] = C.a; }, anim: J.length > 1 ? hopsH(J.slice(1).map((_, i) => i), J.slice(1)) : chipsIn(L) }); });
    const n = last(N), k = (n - a) / 10; last(steps).say += E.end('Every mark on this line is 1 ten more.', `${E.b(k)} ${k === 1 ? 'ten' : 'tens'} after ${E.b(a)} is ${E.b(n)}.`);
    return { kind: 'arrow', eq: done => `${op('The arrow:')}${E.a(N.join(', '), done)}`, steps };
  }
  /* equal groups and coins: a total counted in 2s, 5s or 10s */
  function groups(X, cfg) {
    const { P, t, on } = X, key = P.at; let k = 0, v = 0, m, w = 'group', ask = 'v'; if (/share|each (?:child|person)|left|more than|less than|\+|−/i.test(t)) return null;
    if ((m = /each coin is (\d+)/i.exec(key)) || (m = /(\d+) dh coins/i.exec(t))) { k = +m[1]; w = 'coin'; if ((m = /costs (\d+) (?:dirhams|dh|riyals)/i.exec(t))) { v = +m[1]; ask = 'n'; if (numsOf(key)[0] !== v / k) return null; } else v = last(numsOf(key.replace(/\([^)]*\)/g, ''))); }
    else if ((m = /(\d+) packs? of (\d+)/i.exec(t))) { k = +m[2]; v = m[1] * k; w = 'pack'; if (key && !numsOf(key).includes(v)) return null; }
    else if ((m = /^(\d+) tens\. count in 10s/i.exec(t))) { k = 10; v = 10 * m[1]; w = 'ten'; if (!numsOf(key).includes(v)) return null; }
    else if (/^count the tens\. how many/i.test(t) && on(numsOf(key)[0]) && numsOf(key)[0] % 10 === 0) { k = 10; v = numsOf(key)[0]; w = 'ten'; }
    else if (/total/i.test(t)) { k = (m = /in (\d+)s/i.exec(t)) ? +m[1] : +(cfg.mult || cfg.multiples || 0); m = /total(?: value)?(?: is)? (\d+)|^[A-Z]\b.*?(\d+)\)/i.exec(key) || /total value of (\d+)/i.exec(t); v = m ? +(m[1] || m[2]) : 0; }
    if (!k || !v || k < 2 || v % k || !on(v) || !on(k)) return null; const n = v / k, L = range(1, n).map(i => i * k), fit = X.crop([1, v]); if (n > 12 || n < 2) return null;
    return { kind: 'groups', eq: done => ask === 'n' ? `${E.g(v)}${E.op('/')}${E.g(k)}${op('=')}${E.a(n, done)}` : `${E.g(n)}${E.op('*')}${E.g(k)}${op('=')}${E.a(v, done)}`, steps: [
      { say: w === 'ten' ? `1 ten is ${Y(k)}.` : `Each ${w} is worth ${Y(k)}. The first ${w} lands on ${Y(k)}.`, run: S => { clean(X, S); fit(S); S.sh[k] = C.y; }, anim: chipsIn([k]) },
      { say: ask === 'n' ? `Count in ${k}s until you get to ${v}: ${read(L)}.` : `Count in ${k}s, one number for each ${w}: ${read(L)}.`, run: S => { L.slice(1).forEach((x, i) => { S.sh[x] = C.o; X.jump(S, L[i], x); }); }, anim: hopsH(L.slice(1).map((_, i) => i), L.slice(1)) },
      { say: (ask === 'n' ? `We said ${A(n)} numbers, so we need ${A(S_(n, w))}.` : `${S_(n, w)}${w === 'ten' ? '' : ` of ${k}`} make ${A(v)}.`) + E.end(`Every ${w} adds ${k} more.`, `${E.b(n)} ${k}s are ${E.b(v)}.`), run: S => { S.sh[v] = C.a; }, anim: chipsIn([v]) }] };
  }
  /* the number after twenty-nine; after 79 comes; the next 10 after 43 */
  function after(X) {
    const { P, t, on } = X; let m;
    if ((m = /next 10 after (\d+)/i.exec(t))) { const n = +m[1], b = T(n) * 10 + 10, R = range(n + 1, b); if (!on(b) || !on(n) || last(numsOf(P.at)) !== b) return null;
      return { kind: 'next10', eq: done => `${op(`The next 10 after ${n}:`)}${E.a(b, done)}`, steps: [
        { say: `Find ${Y(n)}.`, run: S => { clean(X, S); X.crop([n, b])(S); S.sh[n] = C.y; }, anim: chipsIn([n]) },
        { say: `Go along the row to the end: ${R.map(v => O(v)).join(' ')}.`, run: S => { R.forEach(v => { S.sh[v] = C.o; }); }, anim: chipsIn(R) },
        { say: `The last number in the row is ${A(b)}. It is the next 10.` + E.end('Every row ends in a ten: 10, 20, 30.', `After ${E.b(n)}, the next ten is ${E.b(b)}.`), run: S => { S.sh[b] = C.a; }, anim: chipsIn([b]) }] }; }
    if (!(m = /after ([a-z]+-[a-z]+|\d+)\b/i.exec(t))) return null; const n = /\d/.test(m[1]) ? +m[1] : wordNum(m[1]); if (!n || !on(n) || !on(n + 1)) return null; const v = n + 1, w = /[a-z]/i.test(m[1]);
    if (w ? !new RegExp(`\\b${wordOf(v)}\\b`, 'i').test(P.at) : !numsOf(P.at).includes(v)) return null;
    return { kind: 'next', eq: done => `${op(`After ${n}:`)}${E.a(w ? `${v}, ${wordOf(v)}` : v, done)}`, steps: [
      { say: `Find ${Y(n)}${w ? ` (${wordOf(n)})` : ''}.`, run: S => { clean(X, S); X.crop([n, v])(S); S.sh[n] = C.y; }, anim: chipsIn([n]) },
      { say: `Go on 1 more.${v % 10 ? '' : ` ${n} ends in 9, so the row is full. Go to the next row.`}`, run: S => { X.jump(S, n, v); S.sh[v] = C.o; }, anim: hopsH([0], [v]) },
      { say: `After ${n} comes ${A(v)}${w ? `: ${A(wordOf(v))}` : ''}.` + E.end(v % 10 ? 'The next number is 1 more.' : '9 ones and 1 more make a new ten.', `After ${E.b(n)} comes ${E.b(v)}.`), run: S => { S.sh[v] = C.a; }, anim: chipsIn([v]) }] };
  }
  /* the warm-up and the exit ticket have no answer line in the lesson page: the numbers the note marked or hid on the chart are the answer */
  function marked(X, S0) {
    const t = X.t, L = (S0.hid && S0.hid.length ? S0.hid : Object.keys(S0.sh || {}).filter(v => S0.sh[v])).map(Number); if (!L.length) return '';
    if (/in order|smallest|greatest/i.test(t)) { const s = sorted(L); return (/(?:from|the) greatest|greatest first/i.test(t) ? s.reverse() : s).join(', '); }
    const m = /which (?:number )?is (smaller|greater|bigger|larger)/i.exec(t); if (m) return String(/smaller/i.test(m[1]) ? Math.min(...L) : Math.max(...L));
    if (/coins|total|\bin \d+s\b/i.test(t)) return String(Math.max(...L)); return L.length === 1 ? String(L[0]) + (/in words/i.test(t) ? ': ' + wordOf(L[0]) : '') : L.join(' and ');
  }
  const H0 = API.more.hundred;
  API.more.hundred = (S0, P0) => { const p = H0 ? H0(S0, P0) : null; if (p || P0.again) return p; const X = K.ctxH(S0, P0); if (!X.P.at) X.P.at = marked(X, S0); for (const f of [order, pick, tensLine, arrow, after, readN, groups]) { const q = f(X, S0); if (q) return q; } return null; };
})();
