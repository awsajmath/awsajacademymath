/* The counting kit (window.AwsajCount): what the counting tools share for Show me (ten frame, dot cards, counters, picture
   counters, counting mat, rekenrek, fingers, number cards, dice), so they read a problem the same way and say the same words.
     C.read(P)            the problem on screen: its words with a □ for each answer box, and the lesson's own answers
     C.jobs(P)            what it asks, as jobs ({ kind: 'sum', a, op, b, r, role } ...); only jobs whose answer is the lesson's
     C.eq(job)            the equation strip            C.end(job)   the Why line and the Class echo
     C.plan(job, steps)   { eq, steps, hint } with the end lines on the last step
     C.things(ctx, job, G)   Show me with things (counters, dots, pictures): the steps' scenes; C.draw(ctx, D, G) draws one,
                          C.anim(ctx) moves what changed from the scene before (tk/motion.js) */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK || window.AwsajCount) return;
  const { NS, size } = TK.util;
  /* ---------------------------------------------------------------- the problem reader (jobs)
     jobsOf(R) -> the jobs the problem asks, in order; R: { q: the problem's words with □ for each answer box, ans: the
     lesson's own answer of each box, at: the lesson's answer line }. A job is only given when its answer is the lesson's
     answer, so a plan can never show another one. Kinds:
       sum    a op b = r (op + or −; role: the number to find 'r' | 'b' | 'a')      add3   n[0] + n[1] + n[2] = r
       times  k groups of m = r (role 'r' | 'k' | 'm')                              share  w into k equal parts, r in each (unit: 'half' | 'fourth' | '')
       double a and a = r          one   1 more / 1 less than n                     part   whole w, one part p, other part r
       bond   w = a + b (both to find)     count  how many (n)                      seq    count on or back in steps of d
       more   which is greater / fewer: a, b                                                                              */
  const WORDS = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty'];
  const numsOf = t => (String(t || '').match(/\d+(?:[.,]\d+)*/g) || []).map(x => +x.replace(/,(?=\d{3}\b)/g, '')).filter(Number.isFinite);
  const UN = [[/\b(?:half|1\/2)\b/i, 2, 'half'], [/\b(?:(?:1|a|one) (?:fourth|quarter)|1\/4)\b/i, 4, 'fourth'], [/\b(?:(?:1|a|one) third|1\/3)\b/i, 3, 'third']];
  // "1. Circle groups of 2. 2. Count.": the numbers of the steps are not the problem's numbers
  const noNo = t => /^[^\w□]*1\. ?[A-Z]/.test(t) ? t.replace(/(^|\s)\d\. ?(?=[A-Z])/g, '$1') : t;
  function jobsOf(R) {
    const out = [], A = (R.ans || []).map(x => String(x).trim()), at = String(R.at || '');
    const q0 = String(R.q || '').replace(/[−–]/g, '-').replace(/QR\s*/g, '').replace(/[“”"]/g, ' ').replace(/[_]+/g, ' □ ').replace(/\s+/g, ' ').replace(/^[\s\S]*$/, noNo);
    const said = v => numsOf(at).includes(v) || A.some(x => +x === v), known = A.length > 0 || numsOf(at).length > 0;
    if (/\bI can share\b|\bblue\b.*\bmake \d|\b3 parts\b/i.test(q0) || /\d ?[+\-×÷] ?\d+ ?□ ?\d+ ?[+\-×÷] ?\d/.test(q0)) return out;     // a claim to explain; two sums to compare
    let bi = 0; const q = q0.replace(/□/g, () => `□${bi++}#`);           // each box gets its number
    const box = i => { const v = A[i]; return v != null && /^\d+$/.test(v) ? +v : NaN; };
    const tf = /\btrue\b.*\bfalse\b|\byes\b.*\bno\b|\bis [a-z]+ right\b/i.test(q);
    const push = j => { if (j && !out.some(x => JSON.stringify(x) === JSON.stringify(j))) out.push(j); };
    // 1  number sentences with one box (or nothing after "=")
    // ("8 + = 10": a gap with no box of its own is box 99)
    const Q = q.replace(/\bis the same as\b/gi, '=').replace(/([+\-×÷]) =/g, '$1 □99# =').replace(/\b(\d+) is (\d+) and (□\d+#)/g, '$2 + $3 = $1').replace(/\b(\d+) and (□\d+#) makes? (\d+)/gi, '$1 + $2 = $3').replace(/\b(\d+) and (\d+) makes? (□\d+#)/gi, '$1 + $2 = $3')
      .replace(/\b(\d+) is made of (\d+) and (□\d+#)/gi, '$2 + $3 = $1').replace(/\b(\d+) plus what (?:is equal to|makes|is) (\d+)\??(?: *□\d+#)?/gi, '$1 + □99# = $2').replace(/\bbond to (10|20) for (\d+) is (□\d+#)/gi, '$2 + $3 = $1'), T = '(?:□\\d+#|\\d+(?![\\d.,]*\\d|/\\d))';
    const re = new RegExp(`(?<![\\d./]|[+\\-×÷=] ?)${T}(?:\\s*[+\\-×÷]\\s*${T})+(?:\\s*=\\s*(?:${T}(?:\\s*[+\\-×÷]\\s*${T})*)?)?`, 'g');
    const re2 = new RegExp(`(?<![\\d./]|[+\\-×÷=] ?)${T}\\s*=\\s*${T}(?:\\s*[+\\-×÷]\\s*${T})+`, 'g');
    const tok = s => s.match(/□\d+#|\d+|[+\-×÷]/g) || [];
    const val = t => /^□/.test(t) ? box(+t.match(/\d+/)[0]) : +t;
    const sen = []; let m;
    while ((m = re.exec(Q))) sen.push([m.index, m[0]]);
    while ((m = re2.exec(Q))) sen.push([m.index, m[0]]);
    sen.sort((x, y) => x[0] - y[0]).forEach(([, s]) => {
      let [L, Rt] = s.split('='); L = tok(L); Rt = Rt == null ? null : tok(Rt);
      if (Rt && Rt.length > 1 && L.length === 1) [L, Rt] = [Rt, L];
      const isB = t => /^□/.test(t), blanks = L.concat(Rt || []).filter(isB).length;
      if (L.length > 1 && !L.every((t, i) => i % 2 ? /[+\-×÷]/.test(t) : !/^[+\-×÷]$/.test(t))) return;
      const ad = L.filter((t, i) => !(i % 2)).map(val);
      if (L.length >= 5 && L.every((t, i) => !(i % 2) || t === '+') && ad.every(x => x === ad[0] && x > 0) && (L.length > 5 || ad[0] !== 0) && (ad.length > 3 || /group|each|equal|in 2s|in 5s|in 10s|hands?|pairs?/i.test(q) || L.some(isB))) { const f = ad[0] * ad.length; if (!known || said(f)) push({ kind: 'times', k: ad.length, m: ad[0], r: f, role: 'r', w: '+' }); return; }
      if (L.length === 5) {
        const n = [L[0], L[2], L[4]].map(val);
        if (L[1] === '+' && L[3] === '+' && n.every(Number.isFinite) && !L.some(isB)) { const r = n[0] + n[1] + n[2]; if (known ? said(r) : Rt && !Rt.length) push({ kind: 'add3', n, r }); }
        return;
      }
      if (L.length !== 3) return;
      const op = L[1]; let a = val(L[0]), b = val(L[2]);
      if (Rt && Rt.length === 1 && blanks === 1) { const r0 = val(Rt[0]);        // a gap with no answer of its own: work it out
        if (isB(L[2]) && !Number.isFinite(b)) b = op === '+' ? r0 - a : op === '-' ? a - r0 : op === '×' ? r0 / a : a / r0;
        if (isB(L[0]) && !Number.isFinite(a)) a = op === '+' ? r0 - b : op === '-' ? r0 + b : op === '×' ? r0 / b : r0 * b; }
      if (!Rt || !Rt.length || Number.isFinite(val(Rt[0]))) { /* */ } if (!Number.isInteger(a) || !Number.isInteger(b)) return;
      const f = op === '+' ? a + b : op === '-' ? a - b : op === '×' ? a * b : b ? a / b : NaN; if (!Number.isInteger(f) || f < 0) return;
      const mk = role => op === '+' || op === '-' ? { kind: 'sum', a, op, b, r: f, role } : op === '×' ? { kind: 'times', k: a, m: b, r: f, role: role === 'a' ? 'k' : role === 'b' ? 'm' : 'r', w: 'x' } : { kind: 'share', w: a, k: b, r: f, role: role === 'a' ? 'w' : role === 'b' ? 'k' : 'r', unit: '', w0: '÷' };
      if (Rt && Rt.length === 3) {                                   // 9 + 7 = 10 + □
        if (!blanks && !tf && known && said(f)) return push(mk('r'));      // "8 + 6 = 6 + 8 = 14 - 6 =": a fact family's first fact
        if (blanks === 1 && !L.some(isB) && Rt[1] === '+') { const c = val(Rt[0]), d = val(Rt[2]); if (c + d === f) push(Object.assign(mk('r'), { same: [c, d, isB(Rt[2]) ? 1 : 0] })); }
        return;
      }
      if (Rt && Rt.length === 1 && !blanks && tf) {                    // True or false? the sum is worked out, then compared
        const w1 = (at.match(/\b(true|false|yes|no)\b/i) || [])[1], c = val(Rt[0]); if (!w1 || /^(true|yes)$/i.test(w1) !== (c === f) || out.length || (c !== f && /\d ?[+\-−] ?\d/.test(at) && !said(f))) return;
        return push(Object.assign(mk('r'), { tf: c, w1: /^(true|false)$/i.test(w1) ? ['true', 'false'] : ['right', 'not right'] })); }
      if (Rt && Rt.length === 1 && Number.isFinite(val(Rt[0])) && val(Rt[0]) !== f) return;          // false number sentences: not worked through
      if (blanks === 2 && isB(L[0]) && isB(L[2]) && op === '+') { push({ kind: 'bond', w: f, a, b }); return; }
      if (blanks > 1) { if (isB(L[2]) && isB(Rt && Rt[0]) && !isB(L[0])) push(mk('r')); else if (blanks === 3 && (!Rt || !Number.isFinite(val(Rt[0])) || val(Rt[0]) === f)) push(Object.assign(mk('r'), { all: 1 })); return; }
      if (blanks === 0) { if (Rt && Rt.length) return; if (known && !said(f)) return; push(mk('r')); return; }
      push(mk(isB(L[0]) ? 'a' : isB(L[2]) ? 'b' : 'r'));
    });
    // 2  words
    const w = q.replace(/□\d+#/g, '□'), ok = v => Number.isInteger(v) && v >= 0 && (!known || said(v));
    if ((m = w.match(/\bdouble (\d+)\b/i)) && ok(2 * +m[1])) push({ kind: 'double', a: +m[1], r: 2 * +m[1] });
    if ((m = w.match(/\bdoubled to make (\d+)/i)) && !(+m[1] % 2) && ok(+m[1] / 2)) push({ kind: 'share', w: +m[1], k: 2, r: +m[1] / 2, role: 'r', unit: '', dq: 1 });
    if ((m = w.match(/\bdouble □ (?:is|=) (\d+)/i)) && !(+m[1] % 2) && ok(+m[1] / 2)) push({ kind: 'share', w: +m[1], k: 2, r: +m[1] / 2, role: 'r', unit: '', dq: 1 });
    // tens and ones: "□ tens and □ ones", "3 ones and 4 tens = □", "□ tens = □", "5 tens. What is the number?"
    { let t = NaN, o = 0, n = NaN; const i0 = (w.split(/□ tens?\b/i)[0].match(/□/g) || []).length;
      if (/□ tens?[,.]? (?:and )?□ ones?/i.test(w)) { t = box(i0); o = box(i0 + 1); n = 10 * t + o; } else if ((m = w.match(/(\d+) tens?,? and (\d+) (?:ones?|more)\b/i))) { t = +m[1]; o = +m[2]; n = 10 * t + o; if (!ok(n) || !known) n = NaN; }
      else if ((m = w.match(/(\d+) ones? and (\d+) tens?/i))) { t = +m[2]; o = +m[1]; n = 10 * t + o; if (!ok(n)) n = NaN; } else if (/□ tens? = □/i.test(w)) { t = box(i0); n = box(i0 + 1); } else if ((m = w.match(/\b(\d+) tens?\. what (?:is the )?number/i))) { t = +m[1]; n = 10 * t; }
      if (!/true|false|right\b/i.test(w) && t >= 1 && t <= 10 && o >= 0 && o <= 10 && n === 10 * t + o) push({ kind: 'tens', t, o, n, tf: undefined, ask: /□ tens?/i.test(w) ? 't' : 'n', o0: /□ ones?/i.test(w) ? 1 : undefined }); }
    // groups of a size: "Circle groups of 10. □ groups of 10", "16 counters. How many groups of 2?"
    if ((m = w.match(/□ groups? of (\d+)\b/i)) && box((w.split(/□ groups? of/i)[0].match(/□/g) || []).length) >= 1) { const g = box((w.split(/□ groups? of/i)[0].match(/□/g) || []).length), d = +m[1]; if (d > 1 && g * d <= 100) push({ kind: 'share', w: g * d, k: d, r: g, role: 'r', unit: '', grp: true }); }
    if ((m = w.match(/\b(\d+) (?:[a-z]+ )?in groups of (\d+)/i)) && !(+m[1] % +m[2]) && ok(+m[1] / +m[2])) push({ kind: 'share', w: +m[1], k: +m[2], r: +m[1] / +m[2], role: 'r', unit: '', grp: true });
    UN.forEach(([rx, k, unit]) => { if ((m = w.match(new RegExp(rx.source + ' (?:of )(?:the |these )?(\\d+)\\b', 'i')))) { const n = +m[1]; if (n % k === 0 && ok(n / k)) push({ kind: 'share', w: n, k, r: n / k, role: 'r', unit }); }
      if ((m = w.match(new RegExp(rx.source + ' of a number is (\\d+)', 'i')))) { const r = +m[1]; if (ok(r * k)) push({ kind: 'share', w: r * k, k, r, role: 'w', unit }); } });
    if ((m = w.match(/is (\d+) (?:an )?(?:odd or even|even or odd|odd|even)\b/i) || w.match(/(?:odd|even) number\D*$/i))) { const n = +m[1], od = (at.match(/\b(odd|even)\b/i) || [])[1]; if (n > 0 && n <= 20 && (!od || (n % 2 ? 'odd' : 'even') === od.toLowerCase())) push({ kind: 'even', n, r: n % 2 ? 'odd' : 'even' }); }
    if ((m = w.match(/tally marks for (\d+)/i) || w.match(/\bshow (\d+) with tally/i))) push({ kind: 'tally', n: +m[1] });
    if ((m = w.match(/□ (?:equal )?(?:groups?|rows?|columns?|teams?)\b/i)) && !/□ (?:groups?|rows?|teams?) of \d/i.test(w) && (A.length === 2 || (A.length === 3 && box(0) * box(1) === box(2))) && box(0) > 1 && box(1) > 0) push({ kind: 'groups', k: box(0), m: box(1), n: box(0) * box(1) });
    if ((m = w.match(/count\b[^.]*\bin (2|3|5|10)s\b/i)) && !/□.*,/.test(w)) push({ kind: 'skip', d: +m[1], last: Math.max(...numsOf(at), ...A.map(Number).filter(Number.isFinite), 0) });
    if ((m = w.match(/whole is (\d+)\D{1,4}one part is (\d+)/i) || w.match(/(\d+) is the whole\. (\d+) is a part/i)) && ok(+m[1] - +m[2])) push({ kind: 'part', w: +m[1], p: +m[2], r: +m[1] - +m[2] });
    if (/\b1 (more|less) and 1 (more|less)\b(?! than \d)/i.test(w)) { const ns = numsOf(at); if (ns.length === 2 && Math.abs(ns[0] - ns[1]) === 2) push({ kind: 'one', n: (ns[0] + ns[1]) / 2, w: 'both', r: Math.max(...ns) }); }
    if (/\b1 (more|less) and 1 (more|less) than \d+/i.test(w)) { const n = +w.match(/than (\d+)/)[1]; if (ok(n - 1) && ok(n + 1)) push({ kind: 'one', n, w: 'both', r: n + 1 }); }
    else if ((m = w.match(/\b(\d+|one) (more|less|fewer) than (\d+)\b/i)) || ((m = w.match(/\b(\d+) [a-z ]+\. *(?:add |then |now |draw |put in |and |take )*(1) (more|less)\b/i)) && (m = [0, m[2], m[3], m[1]]))) {
      const k = m[1] === 'one' ? 1 : +m[1], n = +m[3], up = /more/i.test(m[2]), r = up ? n + k : n - k;
      if (ok(r)) push(k === 1 ? { kind: 'one', n, w: up ? 'more' : 'less', r } : { kind: 'sum', a: n, op: up ? '+' : '-', b: k, r, role: 'r', words: `${k} ${up ? 'more' : 'less'} than ${n} is ` }); }
    // the number before / after; "1 more than my number is 14"
    if ((m = w.match(/\b(before|after)\b(?: the number)? (\d+)/i)) && /\b(what|which|write|find|circle|number|comes?)\b/i.test(w)) { const n = +m[2], r = /before/i.test(m[1]) ? n - 1 : n + 1; if (ok(r)) push({ kind: 'nb', n, dir: r - n, r }); }
    if ((m = w.match(/\bbetween (\d+) and (\d+)/i)) && +m[2] - +m[1] === 2 && ok(+m[1] + 1)) push({ kind: 'mid', n: +m[1], r: +m[1] + 1 });
    if ((m = w.match(/\b1 (more|less) than (?:□|my number|the number|a number) is (\d+)/i)) || (m = w.match(/\b(\d+) is 1 (more|less) than (?:□|my number|the number)/i)) && (m = [0, m[2], m[1]])) { const n = +m[2], up = /more/i.test(m[1]), r = up ? n - 1 : n + 1; if (ok(r)) push({ kind: 'inv', n, up, r }); }
    if ((m = w.match(/\b(\d+) tens? (?:=|is equal to|is the same as|is|are|makes?) □/i)) && ok(10 * +m[1])) push({ kind: 'tens', t: +m[1], o: 0, n: 10 * +m[1], ask: 'n' });
    if ((m = w.match(/(?:start at|from) (\d+)\D{1,6}count (on|back) (\d+)/i)) || ((m = w.match(/count (on|back) (\d+) from (\d+)/i)) && (m = [0, m[3], m[1], m[2]]))) { const a = +m[1], b = +m[3], up = /on/i.test(m[2]), r = up ? a + b : a - b; if (ok(r)) push({ kind: 'sum', a, op: up ? '+' : '-', b, r, role: 'r', count: 1 }); }
    if ((m = w.match(/(?:start at|start with) (\d+)\.? *(?:then )?(add|put in|take away|subtract) (\d+)/i))) { const a = +m[1], b = +m[3], up = /add|put/i.test(m[2]), r = up ? a + b : a - b; if (ok(r)) push({ kind: 'sum', a, op: up ? '+' : '-', b, r, role: 'r' }); }
    if ((m = w.match(/how many more\b[^.?]*\bmakes? (5|10|20)\b/i) || w.match(/how many more to make (5|10|20)\b/i))) { const r = +m[1], b = R.ans && R.ans.length === 1 ? box(0) : numsOf(at)[0]; if (Number.isInteger(b) && b > 0 && b < r) push({ kind: 'sum', a: r - b, op: '+', b, r, role: 'b' }); }
    if ((m = w.match(/\b(\d+) (?:equal )?(?:groups|rows|bags|boxes|plates|packs|hands|pairs|towers|nests|vases|fields|jars) (?:of|with) (\d+)\b/i)) && ok(+m[1] * +m[2])) push({ kind: 'times', k: +m[1], m: +m[2], r: +m[1] * +m[2], role: 'r', w: 'of' });
    // a list to go on with: "Count on: 12, 13, □, □"   "Count in 2s: 2, 4, □"   "20, 19, □"
    if ((m = w.match(/(?:□|\d+)(?: ?, ?(?:□|\d+)){2,}/g))) m.forEach(s => {
      const T0 = s.split(/ ?, ?/); let i0 = (w.slice(0, w.indexOf(s)).match(/□/g) || []).length; const v = T0.map(t => t === '□' ? box(i0++) : +t);
      if (!v.every(Number.isInteger) || !T0.includes('□')) return; const d = v[1] - v[0]; if (!d || !v.every((x, i) => !i || x - v[i - 1] === d)) return;
      push({ kind: 'seq', v, d, hid: T0.map(t => t === '□') }); });
    // "2, 3, 4, ... Find the next number."
    if ((m = w.match(/((?:\d+, ?){2,})(?:\.\.\.|…|□)/)) && /next/i.test(w)) { const v = numsOf(m[1]), d = v[1] - v[0]; if (Math.abs(d) >= 1 && v.every((x, i) => !i || x - v[i - 1] === d)) { const x = v[v.length - 1] + d; if (ok(x)) push({ kind: 'seq', v: v.concat(x), d, hid: v.map(() => false).concat(true) }); } }
    // which is more / fewer
    if (/\b(greater|more|most|bigger|larger|fewer|less|smaller|fewest)\b/i.test(w) && !/how many|than|\b\d+ more\b|rule/i.test(w)) { const ns = numsOf(w.replace(/[★]/g, '')); if (ns.length === 2 && ns[0] !== ns[1]) { const lo = /\b(fewer|less|smaller|fewest)\b/i.test(w), r = lo ? Math.min(...ns) : Math.max(...ns); if (said(r) && !said(ns[0] + ns[1] - r)) push({ kind: 'more', a: ns[0], b: ns[1], lo, r }); } }
    if (!out.length && (m = w.match(/circle the (smaller|bigger|greater|larger) number\.? ?(\d\d)(\d\d)\s*$/i))) { const a = +m[2], b = +m[3], lo = /smaller/i.test(m[1]), r = lo ? Math.min(a, b) : Math.max(a, b); if (a !== b && known && said(r)) push({ kind: 'more', a, b, lo, r }); }
    // which is more, with a sign or names: "13 □ 19", "Mona 14, Rami 19"
    if (!out.length) { const cm = w.match(/(?<![\d+\-×÷] ?)\b(\d+) □ (\d+)\b(?! ?[+\-×÷\d])/), sg = at.match(/(?<![\d+\-×÷] ?)\b(\d+) ?([<>=]) ?(\d+)\b(?! ?[+\-×÷])/);
      if (cm && /[<>]|compare/i.test(w)) { const a = +cm[1], b = +cm[2]; push({ kind: 'more', a, b, r: Math.max(a, b), sg: a < b ? '<' : a > b ? '>' : '=' }); }
      else if ((m = at.match(/^\D*?(\d+)\b[^.]*?(\d+)\b/)) && /\b(greater|smaller|more|fewer) (?:number|than)\b/i.test(w) && !sg) { const a = +m[1], b = +m[2], lo = /\b(smaller|fewer|less) number/i.test(w); if (a !== b && /made|circle the (?:name|smaller|greater)/i.test(w)) push({ kind: 'more', a, b, lo, r: lo ? Math.min(a, b) : Math.max(a, b) }); }
      else if ((m = w.match(/\b(\d+) is greater than less than (\d+)/i))) { const a = +m[1], b = +m[2]; if (a !== b) push({ kind: 'more', a, b, r: Math.max(a, b), sg: a < b ? '<' : '>' }); } }
    // the parts and the whole in the answer: "5 is a part. 2 is a part. The whole is 7"
    if (!out.length) { const pt = [...at.matchAll(/(\d+) is a part/gi)].map(x => +x[1]), wh = (at.match(/(?:the )?whole is (\d+)/i) || at.match(/(\d+) is the whole/i) || [])[1]; if (pt.length === 2 && wh != null && pt[0] + pt[1] === +wh && !/false|\bno\b/i.test(at)) push({ kind: 'sum', a: pt[0], op: '+', b: pt[1], r: +wh, role: 'r' }); }
    // the number sentence in the answer: "2 + 4 = 6. 6 stickers in all"; "□ + □ = □" with the last box known
    if (!out.length && /□ ?[+\-] ?□|how many/i.test(w)) { const g = [...at.matchAll(/(\d+) ?([+\-−–]) ?(\d+) ?= ?(\d+)/g)], ns = numsOf(w); if (g.length === 1) { const a = +g[0][1], b = +g[0][3], r = +g[0][4], op = g[0][2] === '+' ? '+' : '-'; if ((op === '+' ? a + b : a - b) === r) push({ kind: 'sum', a, op, b, r, role: 'r' }); }
      else if (!g.length && ns.length === 2 && A.length >= 2 && /□ ?\+ ?□ ?= ?□/.test(w) && ns[0] + ns[1] === +A[A.length - 1]) push({ kind: 'sum', a: ns[0], op: '+', b: ns[1], r: ns[0] + ns[1], role: 'r' }); }
    // are the 2 groups equal?
    if (!out.length && /\b(?:groups|parts) equal\b|\bequal ?not equal\b/i.test(w)) { m = at.match(/\b(\d+) and (\d+)\b/) || w.match(/\b(\d+) [a-z]+ and (\d+) [a-z]+/i); if (m && +m[1] > 0) { const a = +m[1], b = +m[2], no = /\bno\b|\bnot\b/i.test(at); if (!at || no === (a !== b)) push({ kind: 'match', a, b, eq: 1, yes: a === b }); } }
    // a story with 2 numbers and 1 answer box and no number sentence: 5 dates, 2 eaten
    if (!out.length && known) {
      let ns = numsOf(w.replace(/\b[a-c]\) ?/g, ' ')); if (ns.length === 3 && new Set(ns).size === 2) ns = [...new Set(ns)]; const r = A.length === 1 ? box(0) : A.length ? NaN : (numsOf(at).length === 1 || /^\W*\d/.test(at) || new Set(numsOf(at)).size === 1 ? numsOf(at)[0] : NaN);
      if (ns.length === 2 && Number.isInteger(r) && ns.every(Number.isInteger) && ns.every(x => x > 0)) {
        const [a, b] = ns, less = /\b(left|away|eats?|ate|fewer|less|gives?|gave|goes|go|fly|flew|leaves?|left|lost|loses|sells?|sold|spends?|uses?|difference|how many more|remain|breaks?|fall|drops?|taken|takes?|crosse[sd]|cross|pops?|other part|the rest)\b/i.test(w);
        const div = /\b(shares?|shared|equal|equally|each|groups?|half)\b/i.test(w), mul = div && /\b(altogether|in all|total|how many)\b/i.test(w);
        if (a + b === r && !less) push({ kind: 'sum', a, op: '+', b, r, role: 'r', story: 1 });
        else if (a > b && a - b === r && less) push({ kind: 'sum', a, op: '-', b, r, role: 'r', story: 1 });
        else if (div && b * r === a && a <= 60 && r > 1) push({ kind: 'share', w: a, k: b, r, role: 'r', unit: '', story: 1, grp: new RegExp('groups? of ' + b + '\\b|\\b' + b + ' (?:[a-z]+ )?(?:in|on) (?:each|1|a) |each [a-z]+ (?:has|holds|gets) ' + b, 'i').test(w) && !/how many (?:[a-z]+ )?(?:in|on|does|do|for) each/i.test(w) });
        else if (mul && a * b === r) push({ kind: 'times', k: /^\W*each\b/i.test(w) ? b : a, m: /^\W*each\b/i.test(w) ? a : b, r, role: 'r', w: 'of', story: 1 });
      }
    }
    // a story with 3 numbers to add
    if (!out.length && known && /\b(in all|altogether|total|how many)\b/i.test(w) && !/\b(left|gives?|gave|than|away|each)\b/i.test(w)) { const n = numsOf(w), r = A.length === 1 ? box(0) : numsOf(at)[0]; if (n.length === 3 && n.every(x => x > 0 && x <= 10) && n[0] + n[1] + n[2] === r) push({ kind: 'add3', n, r }); }
    if ((m = w.match(/parts are (\d+) and (\d+)/i)) && ok(+m[1] + +m[2])) push({ kind: 'sum', a: +m[1], op: '+', b: +m[2], r: +m[1] + +m[2], role: 'r' });
    if ((m = w.match(/\bfull (?:ten frames?|frame|ten)(?: is 10)?\.?(?: and| \w+ has)? (\d+)\b|\b10 and (\d+) (?:more|make|is)|\b(?:1|one) ten and (\d+) ones?\b/i)) && !out.length) { const b = +(m[1] || m[2] || m[3]); if (b >= 1 && b <= 10 && ok(10 + b)) push({ kind: 'sum', a: 10, op: '+', b, r: 10 + b, role: 'r', teen: 1 }); }
    // count how many: only when the set-up's picture has the lesson's number (the tool checks)
    if (!out.length) { const wd = w.trim().toLowerCase().match(/^([a-z]+)\s*=?\s*□?$/), wn = wd ? WORDS.indexOf(wd[1]) : -1; if (wn >= 0 && ok(wn)) push({ kind: 'count', n: wn, word: 1 }); }
    if (!out.length && /\bcount\b|\bhow many\b|\bhow long\b|\blength of\b|\bhow much\b|\bwrite (?:the|how) (?:number|many)\b|\bwhat number\b|\bwrite the answer\b|\bthere are □|\bthe last number i said was □|\bi need □/i.test(w) && !/[+×÷]|\bhow many more\b|\bleft\b|\bdifference\b|\bfewer\b|\bmissing\b|\barrow\b|halfway|\bestimate\b/i.test(w)) {
      const c = A.length === 1 || (A.length === 2 && A[0] === A[1]) ? box(0) : A.length ? NaN : (numsOf(at).length === 1 ? numsOf(at)[0] : NaN);
      const oth = numsOf(w.replace(/start at \d+|“[^”]*”/gi, ' ')).filter(x => x !== c); if (Number.isInteger(c) && c >= 0 && c <= 100 && (!oth.length || /\b(counted|done|already|groups? of (?:10|ten))\b/i.test(w) || /count/i.test(w) && !/\b(each|every|some|costs?|how many times)\b/i.test(w))) push({ kind: 'count', n: c }); }
    // which place: "Circle the 4th shape."
    if (!out.length && (m = w.match(/\b(\d+)(?:st|nd|rd|th)\b/g) || (/\bposition|\bplace\b/i.test(w) && at.match(/\b(\d+)(?:st|nd|rd|th)\b/g))) && !/right|month|day|back/i.test(w)) { const a1 = (at.match(/\b(\d+)(?:st|nd|rd|th)\b/) || [])[1], u = [...new Set(m.map(x => parseInt(x, 10)))], n = /\bposition|\bplace\b/i.test(w) && a1 ? +a1 : u.length === 1 ? u[0] : NaN; if (n >= 1 && n <= 10 && (!a1 || +a1 === n)) push({ kind: 'ord', n }); }
    // show a number: "Draw 6 counters." "Circle four cubes."
    if (!out.length && (m = w.match(/\b(?:draw|circle|color|colour|show|put out|make|take)\b (\d+|[a-z]+) (?:red |yellow |blue |green )?(?:counters?|cubes?|dots?|balls?|cars?|apples?|stars?|fingers?|beads?)\b/i))) { const n = /\d/.test(m[1]) ? +m[1] : WORDS.indexOf(m[1].toLowerCase()), o = numsOf(w).filter(x => x !== n); if (n >= 1 && n <= 20 && !o.length && (!numsOf(at).length || said(n)) && !/\b(more|fewer|groups?|share|equal|double|true|false)\b/i.test(w)) push({ kind: 'count', n, give: 1 }); }
    return out;
  }

  // a job that has the lesson's numbers but not its question (a list to choose from, 3 parts, a comparison ...): no plan
  function off(J, R) {
    const q = String(R.q || '').replace(/[−–]/g, '-').replace(/\s+/g, ' '), at = String(R.at || ''), k = J.kind, u = /\b(?:odd|even|prime|bigger|smaller|greater|larger|fewer|always|order|arrow|tally chart|(?:pictogram|picture graph)|value|numerators?|factors?|missing|fix|comes next|number line|number track|halv|not circled|jumps?|minutes|hundreds|greatest first|middle|spends?|which picture|what shapes|other field|fold|no partner|partner)\b/i;
    if (/[a-z] : [a-z]|circle the one that is not|on the bottom|circle all\b.* make \d|which one\?/i.test(q) && k !== 'more' && k !== 'ord') return true;
    if (/\bexchange\b|\b3 dice\b|\bthirds?\b.*remaining|\broman\b/i.test(q) || /\d there\b.*\d there\b/i.test(at)) return true;
    if (k === 'even') { const v = numsOf(q); return v.length > 0 && !v.includes(J.n); }
    if (k === 'count' && (/^\W*circle all\b.* with \d|\bnot circled\b|^\W*sort\b/i.test(q) || J.n && /\bfind zero\b/i.test(q) || (q.match(/\b(?:one|two|three|four|five|six|seven|eight|nine|ten)\b ?□/gi) || []).length > 1)) return true;
    if (k === 'sum' && /count each group/i.test(q) && (at.match(/[a-z]+ \d+/gi) || []).length > 3) return true;
    if (k === 'count') return !J.word && (u.test(q.replace(/\blast number\b/i, '')) && !J.n0 || /how many (?:full )?tens|□ tens?\b|(?<!circle the )groups? of (?!10\b|ten\b)\d|groups of ten\. □ tens/i.test(q) || /\b(?:doubl|halv)/i.test(at) || J.give && (numsOf(q).length > 1 && !/draw \d+ counters?\.?$/i.test(q) || /for each/i.test(q)));
    if (/\d ?[+\-] ?\d+ ?= ?\d+ ?[+\-] ?\d+.*\bright\b/i.test(q) && !J.same) return true;
    if (k === 'sum' && !/[+\-] ?(?:\d|□)|(?:\d|□) ?[+\-]/.test(q)) return /\bfix\b|\bboth have\b|\d ?: ?\d.*\bcircle|counts (?:forwards?|back)|in order|arrow/i.test(q);
    if (k === 'times') return J.w === 'of' && (J.m === 1 || J.k === 1) || /\bleft\b|\beats?\b|\b[a-z] = \d+\./i.test(q);
    if (k === 'share') return /\bodd or even\b/i.test(q);
    if (k === 'groups') return /\bmake the groups equal\b/i.test(q);
    if (k === 'tens') return /\bless than\b|\bgreater than\b/i.test(q);
    if (k === 'nb') return /\b2 numbers\b/i.test(q);
    return false;
  }

  /* a PK or K problem whose words have no number sentence: the set-up's own numbers say what it is, when the lesson's words and answer
     have the same numbers. H: { a, b } two groups, or { n } one group */
  function setJobs(R, H) {
    const at = String(R.at || ''), q = noNo(String(R.q || '').replace(/[_□]+/g, ' □ ').replace(/\s+/g, ' ')), A = (R.ans || []).map(Number).filter(Number.isFinite), an = numsOf(at).concat(A), al = an.concat(numsOf(q)), has = v => an.includes(v), any = v => al.includes(v), known = an.length > 0, tf = /\b(false|no|not)\b/i.test(at), wd = v => new RegExp('\\b' + WORDS[v] + '\\b', 'i').test(at);
    let { a, b, n } = H; const J = []; if (/\bblue\b.*\bmake\b|\b3 parts\b|to make 10\. complete/i.test(q)) return J;      // three parts: these pictures have 2
    if (/(?:circle|find|color) (?:all )?the near doubles?\b/i.test(q) || /\brule\b|\bpattern|arrow|halfway|estimate|pictures|letters|dominoes|match|bonds? to .*(circle|color)|(circle|color).*bonds?|\bhalf\b|quarter|fraction|expression|ratio|order\b/i.test(q) || /[<>÷×]|\d\.\d/.test(q + " " + at)) return J;
    if (a > 0 && a === b && /\b(?:make|show) the double\b/i.test(q)) { J.push({ kind: 'double', a, r: a + b }); return J; }
    if (a > 0 && b > 0 && /\bdouble\b/i.test(q) && !/\bnear\b|\d/i.test(q)) { const y = a === b, no = /\bnot?\b/i.test(at.replace(/\bnot count/i, '')); if ((/\byes\b|\bor not\b|is it/i.test(q) ? no !== y : y) && (!known || any(a))) J.push({ kind: 'match', a, b, dl: 1, eq: 1, yes: y }); return J; }
    if (a > 0 && b > 0) { const r = a + b;
      { const m = q.match(/\b(?:make|parts of|shows?) (\d+)\b/i); if (m && +m[1] === r && numsOf(q).every(x => x === r || x === 2) && (!known || has(a) && has(b) || a === 10) && !/arrow|match|say|\bdoes\b/i.test(q)) { J.push({ kind: 'sum', a, op: '+', b, r, role: 'r', set: 1 }); return J; } }
      if (/\b(more|fewer|less|greater|most|fewest|bigger|smaller)\b/i.test(q) && /\b(circle|which|who|color|point)\b/i.test(q) && !/\b\d+ more\b|how many/i.test(q)) { const lo = /\b(fewer|less|fewest|smaller)\b/i.test(q), w = lo ? Math.min(a, b) : Math.max(a, b); if (a !== b && (known ? an[0] === w || an.length === 1 && has(w) : /group|frame|row|plate|set|box/i.test(q))) J.push({ kind: 'more', a, b, lo, r: w }); return J; }
      if (/\b(same|equal)\b/i.test(q) && /\b(yes|no)\b/i.test(at)) { if ((a === b) === !tf) J.push({ kind: 'match', a, b, eq: 1, yes: a === b }); return J; }
      if (a === 10 && b === 10 && /how many tens/i.test(q) && an.length && an.every(x => x === 2)) { J.push({ kind: 'tens', t: 2, o: 0, n: 20, ask: 't' }); return J; }
      if (a === 10 && b < 10 && /\b(tens?|ones?)\b/i.test(q) && any(r) || a === 10 && b === 10 && /\btens?\b/i.test(q) && any(20)) { J.push({ kind: 'tens', t: b === 10 ? 2 : 1, o: b === 10 ? 0 : b, n: r, ask: 't' }); return J; }
      if (/\btrue\b/i.test(q) && tf && !has(r)) return J;
      if (any(a) && any(b) && (any(r) || (!known || !tf) && /in all|whole|total|how many|altogether|see|part/i.test(q)) || has(r) && /in all|whole|total|how many|altogether|build|shows?|count/i.test(q)) J.push({ kind: 'sum', a, op: '+', b, r, role: 'r', set: 1 });
      return J; }
    if (n == null && a > 0) n = a;
    { const m = q.match(/\bshows? (\d+)\b/i); if (m && +m[1] !== n && !new RegExp('\\bshows? ' + n + '\\b', 'i').test(at)) return J; }      // the set-up is another number: no plan
    if (n === 0) { if (/\b(0|zero|no|none|empty)\b/i.test(at) && /count|how many|show|zero|0/i.test(q)) J.push({ kind: 'count', n: 0 }); return J; }
    if (!(n > 0)) return J;
    if (/how many (?:full )?tens|□ tens?\b/i.test(q) && !/□ ones|\bones\b/i.test(q) && n >= 10 && an.length && new Set(an.concat(n)).size <= 2 && has(Math.floor(n / 10))) { J.push({ kind: 'tens', t: Math.floor(n / 10), o: n % 10, n, ask: 't' }); return J; }
    { const m = q.match(/\b(?:shows?|find) (\d+)\b/i); if (m && +m[1] === n && numsOf(q).every(x => x === n) && /\b(circle|find|which)\b/i.test(q) && !/arrow|match|pairs?|tens?\b(?! frame)/i.test(q) && n <= 20) { J.push({ kind: 'count', n }); return J; } }
    if (/odd|even|pairs?|partner/i.test(q) && n <= 20 && (!/\beach (?:group|number)|circle the|sort\b/i.test(q) || new RegExp('\\b' + n + ' is (?:odd|even)', 'i').test(at))) { const o = n % 2 ? 'odd' : 'even'; if (at ? new RegExp('\\b' + o + '\\b', 'i').test(at) && !new RegExp('\\b' + (n % 2 ? 'even' : 'odd') + '\\b', 'i').test(at) : /odd|even/i.test(q) && numsOf(q).every(x => x === n)) J.push({ kind: 'even', n, r: o }); return J; }
    { const m = q.match(/\b(?:teams|groups) of (\d+)\b/i); if (m && +m[1] > 1 && !(n % +m[1]) && has(n / +m[1])) { J.push({ kind: 'share', w: n, k: +m[1], r: n / +m[1], role: 'r', unit: '', grp: true }); return J; } }
    if (/\bshare\b/i.test(q) && any(n) && an.length && an[0] > 0 && !(n % an[0]) && an[0] < n && !/left over/i.test(at + q)) { J.push({ kind: 'share', w: n, k: n / an[0], r: an[0], role: 'r', unit: '' }); return J; }
    if (/\bfull\b/i.test(q) && /\byes\b.*\bno\b/i.test(q) && n <= 10 || /does the (?:ten )?frame show 10/i.test(q)) { const yes = n === 10; if (!at || /\byes\b/i.test(at) === yes) J.push({ kind: 'full', n, yes }); return J; }
    if (/\b1 (?:[a-z]+ )?(?:is |was |flies |goes |hops |rolls |swims )?(?:taken away|away|eaten|gone|off|less)\b|take 1/i.test(q)) { if (known ? has(n - 1) : any(n)) J.push({ kind: 'one', n, w: 'less', r: n - 1 }); return J; }
    if (/\b1 more\b|\badd 1\b/i.test(q)) { if (known ? has(n + 1) : any(n)) J.push({ kind: 'one', n, w: 'more', r: n + 1 }); return J; }
    { const m = q.match(/\bmakes? (5|10)\b/i) || at.match(/\bmake (5|10)\b/i); if (m && +m[1] > n && has(+m[1] - n)) { J.push({ kind: 'sum', a: n, op: '+', b: +m[1] - n, r: +m[1], role: 'b' }); return J; } }
    if (n <= 20 && new RegExp('^\\W*(?:build|make|color|show|draw counters to show|build a tower to (?:match|show)) ' + n + '\\b', 'i').test(q) && numsOf(q).length === 1) { J.push({ kind: 'count', n, give: 1 }); return J; }
    if (/\b(more|fewer|less|left|taken|compare|same|equal|double|next|after|before|parts?)\b/i.test(q)) return J;
    if (!known && /\bcount\b|\bhow many\b/i.test(q) && !/how many (?:more|groups|sides)|gaps|sides|corners|each (?:group|one)|2 pictures|\bback\b/i.test(q) && numsOf(q.replace(/(^|\s)\d\. /g, ' ')).every(x => x === n)) { J.push({ kind: 'count', n }); return J; }
    if (an[0] === n && any(n) && numsOf(q).every(x => x === n) && /\b(show|draw|color|count|find|circle)\b/i.test(q) && !/pattern|match|cards|pictures/i.test(q)) { J.push({ kind: 'count', n }); return J; }
    if ((has(n) && new Set(an).size <= 2 && an[an.length - 1] === n || !at && any(n) && numsOf(q).length === 1) && /how many|count|draw|show|build|fill|number|numeral|see|circle|find|make/i.test(q)) J.push({ kind: 'count', n });
    else if (n <= 20 && wd(n) && !/\b(false|no)\b/i.test(at) && /\bword\b/i.test(q)) J.push({ kind: 'count', n, wd: WORDS[n] });
    return J;
  }

  /* ---------------- the problem on screen. The slide's own box is read in both views (the PDF page has shorter words): it
     holds each answer box with its answer. A P that is not the problem on screen (a test, an old caller) is read from P. */
  const PROB = '.wcell, .acell, .ccell, .ylist > li, .ecell';
  function slideEl() {
    const pe = TK.probEl(); if (pe && pe.dataset && pe.dataset.pw) return null;      // one part of a problem that is read by its own words (probparts.js pw)
    try {
      const cp = window.AwsajPlayer && window.AwsajPlayer.currentProblem && window.AwsajPlayer.currentProblem(); if (!cp || !cp.key) return null;
      const nv = window.AwsajNav, toc = (nv && (typeof nv.toc === 'function' ? nv.toc() : nv.toc)) || [];
      for (const t of toc) for (const it of t.items) if (it.key === cp.key && it.label === cp.label && it.slide != null) {
        const sec = document.querySelectorAll('#stage > section')[it.slide]; if (!sec) return null;
        return it.pick != null ? sec.querySelectorAll(PROB)[it.pick] || null : sec; }
    } catch (e) { /* no player */ }
    return null;
  }
  function clean(el) {
    const c = el.cloneNode(true), A = [], J = [], tx = document.createTextNode.bind(document);
    c.querySelectorAll('.wansv, .answer, .a.stephide, li > .a, .aval').forEach(x => { A.push(x.textContent.replace(/^\s*(Answer:?|=)\s*/i, '').trim()); x.remove(); });
    c.querySelectorAll('.bar, .st, .ms-n, .ms-ck, .ms-key, .wk').forEach(x => x.remove());
    c.querySelectorAll('.yw, .opt').forEach(x => x.before(tx(' ')));
    c.querySelectorAll('.jbox, .dstrip').forEach(j => { J.push(j.getAttribute('data-an') || ''); j.replaceWith(tx(' □ ')); });
    return { q: TK.textOf(c, false, true), at: A.join(' | '), ans: J };
  }
  function read(P) {
    const el = TK.probEl(), t = String((P && P.text) || '');
    if (el && TK.textOf(el) === t) { const s = slideEl() || el; return clean(s); }
    return { q: t.replace(/Feedback[\s\S]*$/, ''), at: ((P && P.ans) || []).join(' | '), ans: [] };
  }
  /* more kinds (22 Dec), read only when the reader above has no job: first and now (how many went away?), the missing tower,
     a teen number built from 10 and some more, empty boxes, tenths that make 1, a letter that stands for a number (2a + 1),
     factors as rows, thirds that make wholes, every pair that makes a number, a multiplication for a total, rows and columns */
  function moreJobs(R, H) {
    const q = noNo(String(R.q || '').replace(/[−–]/g, '-').replace(/[_□]+/g, ' □ ').replace(/\s+/g, ' ')), at = String(R.at || '').replace(/[−–]/g, '-'), an = numsOf(at).concat((R.ans || []).map(x => +x)).filter(Number.isFinite), known = an.length > 0, ok = v => !known || an.some(x => Math.abs(x - v) < 1e-9), qn = numsOf(q), J = []; let m;
    const h = H || {}, tot = h.a > 0 && h.b > 0 ? h.a + h.b : h.n || 0, tf = /\btrue\b.*\bfalse\b|\byes\b.*\bno\b/i.test(q);
    // first 8, now 5
    if ((m = q.match(/\bfirst\D{0,24}(\d+)\D.*?\bnow\D{0,16}(\d+)/i)) && /how many|taken away|got (?:on|off|in|out)|went/i.test(q)) { const a = +m[1], b = +m[2]; if (a !== b && b > 0 && a <= 20 && b <= 20 && ok(Math.abs(a - b))) { J.push(a > b ? { kind: 'sum', a, op: '-', b: a - b, r: b, role: 'b' } : { kind: 'sum', a, op: '+', b: b - a, r: b, role: 'b' }); return J; } }
    // the missing tower or card; "16 comes after □ and before □"
    if ((m = q.match(/\b(\d+) comes after □? ?and before/i)) && ok(+m[1] - 1)) { J.push({ kind: 'one', n: +m[1], w: 'both', r: +m[1] + 1 }); return J; }
    if (/\bmissing\b|takes a (?:different )?tower/i.test(q) && tot > 1 && tot <= 20 && known && an.includes(tot) && !/[+=×÷]/.test(q) && !/part/i.test(q)) { J.push({ kind: 'nb', n: tot - 1, dir: 1, r: tot }); return J; }
    // a teen number: 10 and some more
    if (tot > 10 && tot <= 20 && !tf && qn.length && /\b(build|match|color|find|which|show|circle|draw)\b/i.test(q) && !/each|arrow|before|after|halfway|middle|between|closer|estimate|[+=×÷<>]/i.test(q) && (qn.every(x => x === tot || x === 10 || x === tot - 10) || (/^\W*circle (?:the number|\d+)\b/i.test(q) && qn.includes(tot) && (known ? an.includes(tot) : +(q.match(/circle (\d+)/i) || [])[1] === tot)))) { J.push(h.a === 10 ? { kind: 'sum', a: 10, op: '+', b: tot - 10, r: tot, role: 'r', teen: 1 } : { kind: 'count', n: tot }); return J; }
    if (/empty (?:box|space|place)/i.test(q) && h.n > 0 && h.n < 10 && ok(10 - h.n)) { J.push({ kind: 'sum', a: h.n, op: '+', b: 10 - h.n, r: 10, role: 'b' }); return J; }
    // tenths: 0.7 + 0.5, 0.8 + □ = 1
    if (/0\.\d(?!\d)/.test(q) && !/0\.\d\d/.test(q.replace(/= 0\.\d+/, ''))) { const T = x => Math.round(+x * 10), g = q.match(/(0\.\d) \+ □? ?= ?1\b(?!\.)/), s2 = [...q.matchAll(/(0\.\d) \+ (0\.\d)(?!\d)/g)].map(x => [T(x[1]), T(x[2])]).sort((x, y) => y[0] + y[1] - x[0] - x[1]), D = (q.match(/\b0\.\d(?!\d)/g) || []).map(T);
      const z = s2.find(x => ok((x[0] + x[1]) / 10)); if (z) J.push({ kind: 'tenth', a: z[0], b: z[1], r: z[0] + z[1], role: 'r', cl: (q.match(/says\W.*?= (0\.\d+)/) || [])[1] }); else if (g && ok((10 - T(g[1])) / 10)) J.push({ kind: 'tenth', a: T(g[1]), b: 10 - T(g[1]), r: 10, role: 'b' }); else if (!/[+=×÷-]/.test(q) && D.length === 2 && known && ok((D[0] + D[1]) / 10)) J.push({ kind: 'tenth', a: D[0], b: D[1], r: D[0] + D[1], role: 'r' }); if (J.length) return J; }
    // a letter that stands for a number: a = 5, 2a + 1; m = 6, 20 - 2m
    if ((m = q.match(/\b([a-z]) = (\d+)\b/))) { const L = m[1], v = +m[2], p = q.match(new RegExp(`(?<!\\d)(\\d)${L} ?([+-]) ?(\\d+)(?!\\d)`)), n = q.match(new RegExp(`(?<!\\d)(\\d+) - (\\d)${L}(?![a-z])`)); if (p && v <= 10 && +p[1] * v <= 40) { const k = +p[1], c = +p[3], r = p[2] === '+' ? k * v + c : k * v - c; if (r > 0 && ok(r) && c <= 10) J.push({ kind: 'letter', L, v, k, c, op: p[2], r }); } else if (n) { const k = +n[2], a = +n[1], r = a - k * v; if (r > 0 && ok(r) && a <= 40) J.push({ kind: 'letter', L, v, k, c: a, op: 'r', r }); } if (J.length) return J; }
    // factors as rows
    if ((m = q.match(/factors? (?:of|does) (\d+)/i) || q.match(/\bis (\d+) (?:a )?prime/i)) && +m[1] >= 1 && +m[1] <= 30) { const n = +m[1], f = []; for (let d = 1; d <= n; d++) if (n % d === 0) f.push(d); if (!known || f.every(d => an.includes(d)) || an.includes(f.length)) J.push({ kind: 'factor', n, f, pr: /prime/i.test(q) }); if (J.length) return J; }
    // thirds that make wholes
    if ((m = q.match(/groups? of (\d) (thirds|fourths|quarters|fifths|sixths)/i)) && h.n > +m[1] && h.n % +m[1]) { const d = +m[1], nm = m[2].toLowerCase(), g = Math.floor(h.n / d); if (g <= 10 && ok(g) && ok(h.n % d)) { J.push({ kind: 'whole', n: h.n, d, nm, g, o: h.n % d }); return J; } }
    // every pair that makes a number; one letter given
    if ((m = q.match(/\b([a-z]) \+ ([a-z]) = (\d+)\b/)) && +m[3] <= 10) { const n = +m[3], g = q.match(new RegExp(`\\b${m[1]} = (\\d+)`)); if (/every (?:pair|whole)/i.test(q)) J.push({ kind: 'pairs', n, x: m[1], y: m[2] }); else if (g && +g[1] < n && ok(n - +g[1])) J.push({ kind: 'sum', a: +g[1], op: '+', b: n - +g[1], r: n, role: 'b' }); if (J.length) return J; }
    if ((m = q.match(/\b[a-z] \+ (\d+) = (\d+)\b/)) && +m[2] > +m[1] && +m[2] <= 20 && ok(+m[2] - +m[1])) { J.push({ kind: 'sum', a: +m[2] - +m[1], op: '+', b: +m[1], r: +m[2], role: 'a' }); return J; }
    // a multiplication for a total
    if ((m = q.match(/\b(?:total|answer) is (\d+)\b.*multiplication/i)) && +m[1] <= 40) { const n = +m[1], c = [...at.matchAll(/(\d+) ?× ?(\d+)/g)].map(x => [+x[1], +x[2]]).concat([2, 3, 4, 5].map(k => [k, n / k])).find(([k, d]) => k * d === n && Number.isInteger(d) && k > 1 && d > 1 && k <= 10 && d <= 10); if (c) { J.push({ kind: 'mult', n, k: c[0], m: c[1] }); return J; } }
    // rows and columns of an array; equal groups named in the answer
    if (h.n > 1) { const n = h.n, w = /\bcolumns?\b/i.test(q) ? 'column' : /\brows?\b/i.test(q) ? 'row' : '', g = at.match(/(\d+) (?:equal )?(?:rows?|columns?|groups?)\D{1,4}of (\d+)/i) || at.match(/(\d+) equal groups?\. *(?:each group has )?(\d+)/i), one = at.match(/each group has (\d+)/i), A = (R.ans || []).map(Number); let k = 0, d = 0; if (g) { k = +g[1]; d = +g[2]; } else if (one && !/\bnot equal|unequal/i.test(at.replace(/^No\./, ''))) { d = +one[1]; k = n / d; } else if (A.length >= 2 && A[0] * A[1] === n) { k = A[0]; d = A[1]; } else if (w && A.length === 1 && n % A[0] === 0) { k = A[0]; d = n / k; } else if (!known && h.per && w && n % h.per === 0 && /there are|sentences/i.test(q)) { k = w === 'row' ? n / h.per : h.per; d = n / k; }
      if (Number.isInteger(k) && k > 1 && d > 1 && k * d === n && k <= 10 && d <= 10 && /\b(rows?|columns?|groups?|array)\b/i.test(q) && !/\bwhich\b|circle (?:the array|all)/i.test(q)) { J.push(w ? { kind: 'rows', by: w, k, m: d, n } : { kind: 'groups', k, m: d, n, eqs: /groups are equal/i.test(at) }); return J; }
      if ((m = at.match(/^\W*no\b.*rows are not equal \((\d+) and (\d+)\)/i)) && +m[1] + +m[2] === n) { J.push({ kind: 'match', a: +m[1], b: +m[2], eq: 1, yes: false }); return J; } }
    if ((m = q.match(/\b(\d+) (?:is )?(?:odd or even|even|odd)\b/i)) && +m[1] > 0 && +m[1] <= 40 && qn.every(x => x === +m[1] || x < +m[1] && /\d \+ \d/.test(q))) { const n = +m[1], o = n % 2 ? 'odd' : 'even'; if (!at || new RegExp(`${n} is ${o}`, 'i').test(at) || new RegExp(`^\\W*${o}\\b`, 'i').test(at)) J.push({ kind: 'even', n, r: o }); }
    return J;
  }
  // a share said another way: "4 muffins fit in 1 box. How many boxes?" makes groups of 4; "Majid says half of 12 is 10" ends with its yes or no
  const shared = (J, q) => { if (J.kind !== 'share' || J.role !== 'r' || J.dq) return J; const t = String(q || ''); let m;
    if (!J.grp && !J.unit && J.k > 1 && new RegExp(`\\b${J.k} (?:[a-z]+ )?fit (?:in|on)\\b`, 'i').test(t)) return Object.assign({}, J, { grp: true });
    if ((m = t.match(/(?:\bhalf|\bquarter|\bfourth|\bthird|1\/\d) of (\d+) (?:is|=) (\d+)(?!\d|\.\d)/i)) && +m[1] === J.w && /\byes\b.*\bno\b|\btrue\b.*\bfalse\b/i.test(t)) return Object.assign({}, J, { said: [m[2], +m[2] === J.r, /\btrue\b/i.test(t)] });
    return J; };
  const jobs = (P, H) => jobs0(P, H).map(J => shared(J, (P || {}).text));
  const jobs0 = (P, H) => { try { const R = window.AwsajCount.read(P), L = jobsOf(R); const M = L.length || !H ? L : setJobs(R, H); // "First 3. Now 5. How many got in?": the number that was added is the one to find
    const fix = J => { if (J.kind !== 'sum' || J.op !== '+' || J.role !== 'r' || J.same || J.tf != null || J.a === J.b) return J; const n = numsOf(noNo(R.q).replace(/\b2 (?=groups|plates|parts|cards|dominoes|ways)/gi, '')), an = numsOf(R.at).concat((R.ans || []).map(Number)), q = v => n.includes(v); return q(J.r) && !q(J.b) && !/[+=]/.test(R.q) && (q(J.a) ? an.includes(J.b) : an[0] === J.b) ? Object.assign({}, J, { role: 'b' }) : J; };
    const F = /\b[a-z] \+ [a-z] = \d/.test(R.q || '') ? [] : M.filter(J => !off(J, R)).map(fix); return F.length ? F : moreJobs(R, H); } catch (e) { return []; } };

  /* ---------------- words */
  const E = TK.EQ, B = E.b, SP = (c, x) => `<span class="dm-${c}">${x}</span>`, W = x => `<span class="eq-w">${x}</span>`, EO = '<span class="eq-op">=</span>';
  const upto = (a, b, by, last) => { const L = []; for (let x = a; by > 0 ? x <= b : x >= b; x += by) L.push(x === b && last ? SP('a', x) : x); return L.join(', '); };
  const SG = { '+': '+', '-': '−' }, OF = { half: 'Half of', fourth: '1 fourth of', third: '1 third of' };
  const two = (x, w) => `${x} ${w}${x === 1 ? '' : 's'}`;
  const ordn = n => n + (n === 1 ? 'st' : n === 2 ? 'nd' : n === 3 ? 'rd' : 'th');
  function eq(J) {
    const g = E.g, k = J.kind;
    if (k === 'sum') {
      if (J.words) return d => `${W(J.words.trim())}${E.a(J.r, d)}`;
      const l = `${J.role === 'a' ? '@' : g(J.a)}${E.op(J.op)}${J.role === 'b' ? '@' : g(J.b)}${EO}`;
      if (J.same) return d => `${g(J.a)}${E.op('+')}${g(J.b)}${EO}${J.same[2] ? g(J.same[0]) + E.op('+') + E.a(J.same[1], d) : E.a(J.same[0], d) + E.op('+') + g(J.same[1])}`;
      return d => l.replace('@', E.a(J[J.role], d)) + (J.role === 'r' ? E.a(J.r, d) : g(J.r));
    }
    if (k === 'words') return null;
    if (k === 'tenth') { const x = v => v === 10 ? '1' : (v / 10).toFixed(1); return d => `${g(x(J.a))}${E.op('+')}${J.role === 'b' ? E.a(x(J.b), d) : g(x(J.b))}${EO}${J.role === 'r' ? E.a(x(J.r), d) : g(x(J.r))}`; }
    if (k === 'letter') return d => `${W(`${J.L} = ${J.v}`)}${W(J.op === 'r' ? `${J.c} − ${J.k}${J.L}` : `${J.k}${J.L} ${SG[J.op]} ${J.c}`)}${EO}${E.a(J.r, d)}`;
    if (k === 'factor') return d => `${W('Factors of')}${g(J.n)}${d ? E.a(J.f.join(', '), 1) : ''}`;
    if (k === 'whole') return d => `${g(J.n)}${W(J.nm)}${EO}${E.a(J.g, d)}${W('wholes')}${E.a(J.o, d)}${W(J.o === 1 ? J.nm.replace(/s$/, '') : J.nm)}`;
    if (k === 'pairs') return () => `${W(J.x)}${E.op('+')}${W(J.y)}${EO}${g(J.n)}`;
    if (k === 'mult') return d => `${E.a(J.k, d)}${E.op('*')}${E.a(J.m, d)}${EO}${g(J.n)}`;
    if (k === 'rows') return d => `${E.a(J.k, d)}${W(`${J.by}s of`)}${E.a(J.m, d)}`;
    if (k === 'add3') return d => J.n.map(g).join(E.op('+')) + EO + E.a(J.r, d);
    if (k === 'times' && J.w === '+') return d => Array(J.k).fill(g(J.m)).join(E.op('+')) + EO + E.a(J.r, d);
    if (k === 'times') return J.w === 'x' ? d => `${J.role === 'k' ? E.a(J.k, d) : g(J.k)}${E.op('*')}${J.role === 'm' ? E.a(J.m, d) : g(J.m)}${EO}${J.role === 'r' ? E.a(J.r, d) : g(J.r)}` : d => `${g(J.k)}${W('groups of')}${g(J.m)}${EO}${E.a(J.r, d)}`;
    if (k === 'tens' && !J.o && !J.o0) return d => `${J.ask === 't' ? E.a(J.t, d) : g(J.t)}${W(J.t === 1 ? 'ten' : 'tens')}${EO}${E.a(J.n, d)}`;
    if (k === 'tens') return J.ask === 't' ? d => `${E.a(J.t, d)}${W(J.t === 1 ? 'ten' : 'tens')}${E.a(J.o, d)}${W(J.o === 1 ? 'one' : 'ones')}${EO}${E.a(J.n, d)}` : d => `${g(J.t)}${W(J.t === 1 ? 'ten' : 'tens')}${g(J.o)}${W(J.o === 1 ? 'one' : 'ones')}${EO}${E.a(J.n, d)}`;
    if (k === 'match') return d => `${W(J.dl ? 'Is it a double?' : J.eq ? 'Are the groups equal?' : `Can each ${J.x} have 1 ${J.y}?`)}${d ? E.a(J.yes ? 'Yes' : 'No', 1) : ''}`;
    if (k === 'order') return d => d ? J.o.map(x => E.a(x, 1)).join('<span class="eq-op">,</span>') : W(`Put them in order, ${J.dn ? 'greatest' : 'smallest'} first.`);
    if (k === 'ord') return d => `${W('Which one is the')}${E.g(ordn(J.n))}`;
    if (k === 'full') return d => `${W('Is the ten frame full?')}${d ? E.a(J.yes ? 'Yes' : 'No', 1) : ''}`;
    if (k === 'each') return d => J.wt ? J.v.map(x => E.a(x, d)).join(E.op('+')) + EO + E.a(J.r, d) : `${W('How many in each group?')}${J.v.map(x => E.a(x, d)).join('')}`;
    if (k === 'most') return d => `${W(`Which is the ${J.sup}?`)}${d ? E.a(J.r, 1) : J.v.map(g).join('')}`;
    if (k === 'nb') return d => J.dir < 0 ? `${E.a(J.r, d)}${W('comes before')}${g(J.n)}` : `${E.a(J.r, d)}${W('comes after')}${g(J.n)}`;
    if (k === 'mid') return d => `${g(J.n)}<span class="eq-op">,</span>${E.a(J.r, d)}<span class="eq-op">,</span>${g(J.n + 2)}`;
    if (k === 'inv') return d => `${W(`1 ${J.up ? 'more' : 'less'} than`)}${E.a(J.r, d)}${W('is')}${g(J.n)}`;
    if (k === 'share' && J.dq) return d => `${W('Double')}${E.a(J.r, d)}${EO}${g(J.w)}`;
    if (k === 'share' && J.grp) return d => `${E.a(J.r, d)}${W('groups of')}${g(J.k)}${EO}${g(J.w)}`;
    if (k === 'share') return J.unit ? d => `${W(OF[J.unit])}${J.role === 'w' ? E.a(J.w, d) : g(J.w)}${EO}${J.role === 'w' ? g(J.r) : E.a(J.r, d)}` : d => `${J.role === 'w' ? E.a(J.w, d) : g(J.w)}${E.op('/')}${J.role === 'k' ? E.a(J.k, d) : g(J.k)}${EO}${J.role === 'r' ? E.a(J.r, d) : g(J.r)}`;
    if (k === 'double') return d => `${W('Double')}${g(J.a)}${EO}${E.a(J.r, d)}`;
    if (k === 'part') return d => `${g(J.p)}${E.op('+')}${E.a(J.r, d)}${EO}${g(J.w)}`;
    if (k === 'bond') return d => `${E.a(J.a, d)}${E.op('+')}${E.a(J.b, d)}${EO}${g(J.w)}`;
    if (k === 'one') return J.w === 'both' ? d => [E.a(J.n - 1, d), g(J.n), E.a(J.n + 1, d)].join('<span class="eq-op">,</span>') : d => `${W(`1 ${J.w} than`)}${g(J.n)}${W('is')}${E.a(J.r, d)}`;
    if (k === 'seq') return d => J.v.map((v, i) => J.hid[i] ? E.a(v, d) : g(v)).join('<span class="eq-op">,</span>');
    if (k === 'even') return d => `${g(J.n)}${W('is')}${d ? E.a(J.r, 1) : W('odd or even?')}`;
    if (k === 'more' && J.sg) return d => `${g(J.a)}${E.a(J.sg, d)}${g(J.b)}`;
    if (k === 'more') return d => `${W(J.lo ? 'Which is less?' : 'Which is more?')}${d ? E.a(J.r, 1) : g(J.a) + g(J.b)}`;
    if (k === 'tally') return () => `${W('Tally marks for')}${g(J.n)}`;
    if (k === 'skip') return d => `${W(`Count in ${J.d}s`)}${E.a(J.n, d)}`;
    if (k === 'groups') return d => `${E.a(J.k, d)}${W('groups of')}${E.a(J.m, d)}`;
    if (J.find) return d => `${W('Find')}${d ? E.a(J.n, 1) : g(J.n)}`;
    if (J.word) return d => `${W(WORDS[J.n])}${EO}${E.a(J.n, d)}`;
    if (J.give) return d => `${W('Show')}${d ? E.a(J.n, 1) : g(J.n)}`;
    return d => `${W('How many?')}${E.a(J.n, d)}`;
  }
  // [why, class echo]
  function end(J) {
    if (J.kind === 'words') return J.end;
    const k = J.kind, ans = (x, r) => J.role === r ? B(x) : x;
    if (k === 'sum') {
      if (J.tf != null) return [J.tf === J.r ? `${J.a} ${SG[J.op]} ${J.b} is ${J.r}.` : `${J.a} ${SG[J.op]} ${J.b} is ${J.r}, not ${J.tf}.`, `${J.a} ${SG[J.op]} ${J.b} is ${B(J.r)}.`];
      if (J.same) return [`Both sides make ${J.r}.`, `${J.a} + ${J.b} is ${J.same[2] ? J.same[0] : B(J.same[0])} + ${J.same[2] ? B(J.same[1]) : J.same[1]}.`];
      if (J.op === '+') return [J.role === 'a' ? `Check: ${J.r} − ${J.b} = ${J.a}.` : `Check: ${J.r} − ${J.role === 'b' ? J.a : J.b} = ${J.role === 'b' ? J.b : J.a}.`, `${ans(J.a, 'a')} and ${ans(J.b, 'b')} make ${ans(J.r, 'r')}.`];
      return [`Check: ${J.r} + ${J.b} = ${J.a}.`, `${ans(J.a, 'a')} take away ${ans(J.b, 'b')} is ${ans(J.r, 'r')}.`];
    }
    if (k === 'tenth') { const x = v => v === 10 ? '1' : (v / 10).toFixed(1); return ['10 tenths make 1 whole.', `${x(J.a)} and ${J.role === 'b' ? B(x(J.b)) : x(J.b)} make ${J.role === 'r' ? B(x(J.r)) : x(J.r)}.`]; }
    if (k === 'letter') return [`${J.k}${J.L} means ${J.k} × ${J.L}.`, `Put ${J.v} for ${J.L}. The answer is ${B(J.r)}.`];
    if (k === 'factor' && J.n === 1) return ['A prime number has exactly 2 factors.', `1 has only ${B('1 factor')}.`];
    if (k === 'factor') return [J.f.length === 2 ? 'A prime number has only 2 factors.' : 'Factors make equal rows with none left over.', J.f.length === 2 ? `${J.n} is ${B('prime')}.` : `${J.n} has ${B(J.f.length)} factors.`];
    if (k === 'whole') return [`${J.d} ${J.nm} make 1 whole.`, `${J.n} ${J.nm} is ${B(J.g)} and ${B(J.o)} ${J.o === 1 ? J.nm.replace(/s$/, '') : J.nm}.`];
    if (k === 'pairs') return [`Every pair makes ${J.n}.`, 'One goes up 1. One goes down 1.'];
    if (k === 'mult') return ['Other ways can work too.', `${B(J.k)} times ${B(J.m)} is ${J.n}.`];
    if (k === 'rows') return [`Every ${J.by} has the same number.`, `${B(J.k)} ${J.by}s of ${B(J.m)} make ${J.n}.`];
    if (k === 'add3') return ['We can add in any order.', `${J.n[0]}, ${J.n[1]} and ${J.n[2]} make ${B(J.r)}.`];
    if (k === 'times') return ['Every group has the same number.', `${ans(J.k, 'k')} groups of ${ans(J.m, 'm')} make ${ans(J.r, 'r')}.`];
    if (k === 'share' && J.dq) return [`Check: ${J.r} + ${J.r} = ${J.w}.`, `Double ${B(J.r)} is ${J.w}.`];
    if (k === 'share' && J.grp) return [`Check: ${J.r} × ${J.k} = ${J.w}.`, `${B(J.r)} groups of ${J.k} make ${J.w}.`];
    if (k === 'share') { const c = `${J.k} × ${J.r} = ${J.w}.`; return J.unit ? [`Check: ${c}`, `${OF[J.unit]} ${ans(J.w, 'w')} is ${ans(J.r, 'r')}.`] : [`Check: ${c}`, `${ans(J.w, 'w')} shared by ${ans(J.k, 'k')} is ${ans(J.r, 'r')}.`]; }
    if (k === 'double') return ['Double is the number 2 times.', `Double ${J.a} is ${B(J.r)}.`];
    if (k === 'part') return [`The parts make the whole: ${J.p} + ${J.r} = ${J.w}.`, `${J.p} and ${B(J.r)} make ${J.w}.`];
    if (k === 'bond') return ['The 2 parts make the whole. Other parts work too.', `${B(J.a)} and ${B(J.b)} make ${J.w}.`];
    if (k === 'one') return J.w === 'both' ? ['1 less is the number before. 1 more is the number after.', `${B(J.n - 1)}, ${J.n}, ${B(J.n + 1)}.`] : J.w === 'more' ? [`1 more is the next number: ${J.n}, ${J.r}.`, `1 more than ${J.n} is ${B(J.r)}.`] : [`1 less is the number before: ${J.r}, ${J.n}.`, `1 less than ${J.n} is ${B(J.r)}.`];
    if (k === 'seq') return [`Each number is ${Math.abs(J.d)} ${J.d > 0 ? 'more' : 'less'}.`, `${J.v.map((v, i) => J.hid[i] ? B(v) : v).join(', ')}.`];
    if (k === 'tens') return [`${J.t} ${J.t === 1 ? 'ten is' : 'tens are'} ${J.t * 10}.`, `${J.ask === 't' ? B(J.t) : J.t} ${J.t === 1 ? 'ten' : 'tens'}${J.o || J.o0 ? ` and ${J.ask === 't' ? B(J.o) : J.o} ${J.o === 1 ? 'one' : 'ones'}` : ''} ${J.t === 1 && !J.o ? 'makes' : 'make'} ${B(J.n)}.`];
    if (k === 'match') { const m = Math.abs(J.a - J.b); if (J.dl) return [J.yes ? 'The 2 parts are the same.' : 'The 2 parts are not the same.', J.yes ? `${J.a} and ${J.b}: a ${B('double')}.` : `${J.a} and ${J.b}: ${B('not a double')}.`]; return J.eq ? [J.yes ? 'Every one has a partner.' : `${m} ${m === 1 ? 'has' : 'have'} no partner.`, J.yes ? `${J.a} and ${J.b} are ${B('equal')}.` : `${J.a} and ${J.b} are ${B('not equal')}.`] : [J.yes ? (m ? `There ${m === 1 ? 'is' : 'are'} ${m} left over.` : 'Every one has a partner.') : `There are not enough. ${m} more ${m === 1 ? 'is' : 'are'} needed.`, J.yes ? `${B('Yes')}. Each ${J.x} can have 1.` : `${B('No')}. ${J.b} is fewer than ${J.a}.`]; }
    if (k === 'order') return [`Each number is ${J.dn ? 'less' : 'greater'} than the one before.`, `${J.o.map(B).join(', ')}.`];
    if (k === 'ord') return ['We count from the front.', `${Array.from({ length: J.n }, (_, i) => i + 1 === J.n ? B(ordn(i + 1)) : ordn(i + 1)).join(', ')}.`];
    if (k === 'full') return ['A full ten frame is 10.', J.yes ? `10 is a ${B('full')} ten frame.` : `${J.n} is ${B('not full')}. ${10 - J.n} more make 10.`];
    if (k === 'each') return ['The last number tells how many.', J.wt ? `${B(J.r)} in total.` : `The groups have ${J.v.slice(0, -1).map(B).join(', ')} and ${B(J.v[J.v.length - 1])}.`];
    if (k === 'most') return [`In order: ${J.v.slice().sort((x, y) => x - y).join(', ')}.`, `${B(J.r)} is the ${J.sup}.`];
    if (k === 'nb') return ['We count in order: 1 more each time.', J.dir < 0 ? `${B(J.r)} comes before ${J.n}.` : `${B(J.r)} comes after ${J.n}.`];
    if (k === 'mid') return ['We count in order: 1 more each time.', `${J.n}, ${B(J.r)}, ${J.n + 2}.`];
    if (k === 'inv') return [`Count: ${J.up ? `${J.r}, ${J.n}` : `${J.n}, ${J.r}`}.`, `1 ${J.up ? 'more' : 'less'} than ${B(J.r)} is ${J.n}.`];
    if (k === 'even') return [J.r === 'even' ? 'Every counter has a partner.' : '1 has no partner.', `${J.n} is ${B(J.r)}.`];
    if (k === 'more' && J.a === J.b) return ['They have the same number.', `${J.a} is ${B('equal')} to ${J.b}.`];
    if (k === 'more' && J.sg) return [`${Math.max(J.a, J.b)} has ${Math.abs(J.a - J.b)} more.`, `${J.a} is ${B(J.sg === '<' ? 'less' : 'greater')} than ${J.b}.`];
    if (k === 'more') { const o = J.a + J.b - J.r; return [`${Math.max(J.a, J.b)} has ${Math.abs(J.a - J.b)} more.`, `${B(J.r)} is ${J.lo ? 'less' : 'more'} than ${o}.`]; }
    if (k === 'tally') return ['5 marks make 1 gate.', `${J.n < 5 ? '' : `${two(Math.floor(J.n / 5), 'gate')}${J.n % 5 ? ' and ' : ''}`}${J.n % 5 ? two(J.n % 5, 'mark') : ''}: ${B(J.n)}.`];
    if (k === 'skip') return [`Each group has ${J.d}.`, `${upto(J.d, J.n, J.d).replace(/(\d+)$/, '<b>$1</b>')}.`];
    if (k === 'groups') return [`Every group has ${J.m}.`, `${B(J.k)} groups of ${B(J.m)}.`];
    if (J.find) return ['We count in order to find it.', `This is ${B(J.n)}.`];
    if (J.give) return ['Stop when you say the number.', `There ${J.n === 1 ? 'is' : 'are'} ${B(J.n)}.`];
    if (J.n === 0) return ['Zero means none.', `Zero. ${B('0')}.`];
    return J.n > 10 && J.n < 20 ? [`A full ten and ${J.n - 10} make ${J.n}.`, `10 and ${J.n - 10} make ${B(J.n)}.`] : ['The last number we say tells how many.', `There ${J.n === 1 ? 'is' : 'are'} ${B(J.n)}.`];
  }
  const HINT = { count: 'Touch each one once. Count.', sum: 'Now you try: make both numbers.', share: 'Now you try: make equal groups.', one: 'Now you try.' };
  function plan(J, steps, o) {
    if (!steps || steps.length < 2 || steps.length > 6) return null;
    if (J.wd) steps[steps.length - 1] = Object.assign({}, steps[steps.length - 1], { say: steps[steps.length - 1].say + `<br>The word is ${SP('a', J.wd)}.` });
    const en = (o && o.end) || end(J), n = steps.length - 1;
    steps[n] = Object.assign({}, steps[n], { say: steps[n].say + E.end(en[0], en[1]) });
    return { eq: eq(J), steps, hint: (o && o.hint) || HINT[J.kind] || 'Now you try it.', job: J };
  }
  // "So 7 + □ = 10" with the answer in blue
  const so = J => J.tf != null ? `So it is ${SP('a', J.tf === J.r ? J.w1[0] : J.w1[1])}.` : J.words ? `So ${J.words}${SP('a', J.r)}.` : J.same ? `So ${J.a} + ${J.b} = ${J.same[2] ? J.same[0] : SP('a', J.same[0])} + ${J.same[2] ? SP('a', J.same[1]) : J.same[1]}.`
    : `So ${J.role === 'a' ? SP('a', J.a) : J.a} ${SG[J.op]} ${J.role === 'b' ? SP('a', J.b) : J.b} = ${J.role === 'r' ? SP('a', J.r) : J.r}.`;

  /* ---------------- things (counters, dots, pictures). A scene D: { lay: 'tens' | 'pairs' | 'groups' | 'rows', cap (the
     places drawn, the same on every step so nothing jumps), it: [{ id, at (its place), c: 'o' | 'g' | 'p' | 'a' | '' (part
     colour), x (crossed out), n (the number it gets as it is counted), g (its group) }], k, m (groups and places in each), pile,
     lab: { group or row index: [text, colour] }, box: [from, to, colour] (a box round places) } */
  const COL = { o: '#e07a1f', g: '#1e8a4c', p: '#7b4fd1', a: '#1857b8' }, SOFT = { o: '#fbe3cf', g: '#d8efdf', p: '#e6dcfa', a: '#dbe8fb' };
  const Q = 100;                       // one place
  function lays(D, rm) {
    const ra = rm && rm.w > 40 && rm.h > 40 ? rm.w / rm.h : 1.5, best = (ns, f) => { let b = null; ns.forEach(c => { const g = f(c), k = Math.min(ra / g.W, 1 / g.H); if (!b || k > b[0] * 1.02) b = [k, g]; }); return b[1]; };
    const span = n => Array.from({ length: n }, (_, i) => i + 1);
    if (D.lay === 'pairs') { const n = Math.ceil(D.cap / 2); return best([5, 10].filter(p => p === 5 || n > 5), per => { const cols = Math.min(per, n), rows = Math.ceil(n / per); return { W: cols * (Q + 14) + 20, H: rows * (2 * Q + 50) + 10, at: i => { const p = Math.floor(i / 2); return [10 + (p % per) * (Q + 14) + Q / 2 + 7, 20 + Math.floor(p / per) * (2 * Q + 50) + (i % 2) * Q + Q / 2]; } }; }); }
    if (D.lay === 'free') return { W: D.W, H: D.H, at: i => D.pts[i] };
    if (D.lay === 'rows') { const LW = 110, n = D.m; return { W: LW + n * Q + (n > 5 ? 24 : 0) + 20, H: D.k * (Q + 40) + 10, at: (i, r) => [LW + i * Q + Q / 2 + (i >= 5 ? 24 : 0), 20 + r * (Q + 40) + Q / 2], row: r => [10, 20 + r * (Q + 40) + Q / 2], LW }; }
    if (D.lay === 'groups') {
      const m = Math.max(1, D.m), per = m <= 3 ? m : m === 4 ? 2 : m <= 6 ? 3 : m <= 8 ? 4 : 5, rw = Math.ceil(m / per), gw = per * Q + 40, gh = rw * Q + 40, LH = 62, pp = 10, pr = D.pile ? Math.ceil(D.cap / pp) : 0, ph = pr ? pr * Q + 30 : 0;
      return best(span(Math.min(D.k, 10)), c => { const rows = Math.ceil(D.k / c), gW = c * gw + (c - 1) * 30, pw = pr ? Math.min(pp, D.cap) * Q : 0, W = Math.max(gW, pw) + 20, x0 = (W - gW) / 2, px = (W - pw) / 2;
        const F = g => { const r = Math.floor(g / c), inR = Math.min(c, D.k - r * c), xo = (gW - inR * gw - (inR - 1) * 30) / 2; return [x0 + xo + (g % c) * (gw + 30), 10 + ph + r * (gh + LH), gw, gh]; };
        return { W, H: 10 + ph + rows * (gh + LH) + 4, F, at: (i, g) => { if (g == null) return [px + (i % pp) * Q + Q / 2, 10 + Math.floor(i / pp) * Q + Q / 2]; const [x, y] = F(g), rr = Math.floor(i / per), n = Math.min(per, m - rr * per); return [x + 20 + (per - n) * Q / 2 + (i % per) * Q + Q / 2, y + 20 + rr * Q + Q / 2]; } }; });
    }
    const nb = Math.max(1, Math.ceil(D.cap / 10)), bw = Math.min(5, D.cap) * Q, bh = (D.cap <= 5 ? 1 : 2) * Q, gx = 50, gy = 44;
    return best(D.cols ? [D.cols] : span(Math.min(nb, 5)), c => ({ W: c * bw + (c - 1) * gx + 24, H: Math.ceil(nb / c) * (bh + gy) - gy + 24, bw, bh, nb, blk: b => [12 + (b % c) * (bw + gx), 12 + Math.floor(b / c) * (bh + gy)],
      at: i => { const b = Math.floor(i / 10), j = i % 10; return [12 + (b % c) * (bw + gx) + (j % 5) * Q + Q / 2, 12 + Math.floor(b / c) * (bh + gy) + Math.floor(j / 5) * Q + Q / 2]; } }));
  }
  const txt = (x, y, t, fs, fill, o) => `<text x="${x}" y="${y}" text-anchor="${(o && o.a) || 'middle'}" dominant-baseline="central" font-size="${fs}" font-weight="800" fill="${fill}"${o && o.h ? ' stroke="#fff" stroke-width="7" paint-order="stroke"' : ''} style="pointer-events:none">${t}</text>`;
  // G: { pic(c, it) -> the thing drawn round (0, 0), about 80 wide; plain: true (counters, dots: the part colour fills it) }
  function draw(ctx, D, G, over) {
    const L = lays(D, ctx.room ? ctx.room() : null), now = { it: {}, el: {} }; let g = '';
    const mark = (id, h) => { now.el[id] = 1; return `<g data-x="${id}">${h}</g>`; };
    if (D.lay === 'tens') {
      for (let b = 0; b < L.nb; b++) { const [x, y] = L.blk(b), n = Math.min(10, D.cap - b * 10), rows = L.bh / Q; let s = '';
        if (G.grid) { for (let r = 0; r < rows; r++) for (let c = 0; c < L.bw / Q; c++) s += `<rect x="${x + c * Q}" y="${y + r * Q}" width="${Q}" height="${Q}" fill="#fff" stroke="#1d2733" stroke-width="4"/>`; s += `<rect x="${x}" y="${y}" width="${L.bw}" height="${L.bh}" fill="none" stroke="#1d2733" stroke-width="7"/>`; }
        else for (let r = 0; r < rows; r++) for (let c = 0; c < L.bw / Q; c++) s += `<circle cx="${x + c * Q + Q / 2}" cy="${y + r * Q + Q / 2}" r="7" fill="#d9d2c4"/>`;
        void n; g += s; }
    }
    if (D.bg) g += D.bg;
    if (D.lay === 'groups') for (let i = 0; i < D.k; i++) { if (D.gs != null && i >= D.gs) continue; const [x, y, w, h] = L.F(i), hot = D.hot != null && i <= D.hot;
      g += mark('f' + i, `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="34" fill="#fff" stroke="${hot ? COL.g : '#8b8272'}" stroke-width="${hot ? 7 : 4.5}"/>`);
      const l = D.lab && D.lab[i]; if (l) g += mark(`l${i}:${l[0]}`, txt(x + w / 2, y + h + 32, l[0], 46, COL[l[1]] || '#1d2733')); }
    if (D.lay === 'rows') for (let r = 0; r < D.k; r++) { const l = D.lab && D.lab[r], [x, y] = L.row(r); if (l) g += mark(`l${r}:${l[0]}`, txt(x + 40, y, l[0], 60, COL[l[1]] || '#1d2733')); }
    if (D.lines) for (let i = 0; i < D.lines; i++) { const [x, y] = L.at(i, 0), [, y2] = L.at(i, 1); g += mark('ln' + i, `<line x1="${x}" x2="${x}" y1="${y + 45}" y2="${y2 - 45}" stroke="#8b8272" stroke-width="5" stroke-linecap="round"/>`); }
    if (D.lay === 'pairs') { const n = D.it.length; for (let p = 0; p * 2 < (D.pr != null ? D.pr * 2 : n); p++) { const [x, y] = L.at(p * 2), full = p * 2 + 1 < n; g += mark('p' + p, `<rect x="${x - 54}" y="${y - 58}" width="108" height="${full ? 216 : 116}" rx="50" fill="none" stroke="${full ? '#8b8272' : COL.o}" stroke-width="${full ? 4.5 : 8}"${full ? '' : ' stroke-dasharray="14 9"'}/>`); } }
    (D.box || []).forEach(([a, b, c]) => { const [x1, y1] = L.at(a), [x2, y2] = L.at(b), rows = Math.floor((b % 10) / 5) !== Math.floor((a % 10) / 5), xa = rows ? L.at(a - a % 5)[0] : x1, xb = rows ? L.at(a - a % 5 + 4)[0] : x2; g += mark(`b${a}-${b}`, `<rect x="${xa - 43}" y="${y1 - 43}" width="${xb - xa + 86}" height="${y2 - y1 + 86}" rx="20" fill="none" stroke="${COL[c]}" stroke-width="6"/>`); });
    D.it.forEach(t => {
      const [x, y] = L.at(t.at, t.g); now.it[t.id] = [x, y, t.x ? 1 : 0, t.c || '', t.n || 0];
      g += `<g class="cn-it" data-cnit="${t.id}"${t.x ? ' opacity="1"' : ''}>` + (!G.plain && t.c ? `<rect x="${x - 46}" y="${y - 46}" width="92" height="92" rx="16" fill="${SOFT[t.c]}" stroke="${COL[t.c]}" stroke-width="5"/>` : '') +
        `<g transform="translate(${x} ${y})"${t.x ? ' opacity=".38"' : ''}>${G.pic(G.plain && t.c ? COL[t.c] : null, t, D)}</g></g>`;
      if (t.x) g += `<path class="cn-x" data-cx="${t.id}" d="M${x - 30} ${y - 30}L${x + 30} ${y + 30}M${x + 30} ${y - 30}L${x - 30} ${y + 30}" stroke="${COL[t.xc || 'g']}" stroke-width="10" stroke-linecap="round" fill="none"/>`;
      if (t.n) g += `<g class="cn-n" data-cn="${t.id}">` + (G.plain ? txt(x, y + 1, t.n, (G.fs && G.fs(D)) || (t.n > 9 ? 40 : 46), '#fff') : `<circle cx="${x + 26}" cy="${y + 26}" r="25" fill="#1d2733" stroke="#fff" stroke-width="3"/>${txt(x + 26, y + 27, t.n, t.n > 9 ? 27 : 32, '#fff')}`) + '</g>';
    });
    now.key = JSON.stringify(D); if (!ctx._cn1 || ctx._cn1.key !== now.key) ctx._cn0 = ctx._cn1 || null; ctx._cn1 = now;
    const ov = over ? over(L) : ['', 0], LH = L.H + ov[1];
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${L.W} ${LH}" xmlns="${NS}" role="${over ? 'group' : 'img'}" aria-label="${over ? 'Work on the picture' : D.it.filter(t => !t.x).length}">${g}${ov[0]}</svg>`;
    size(ctx, L.W, LH);
  }
  // the moves from the scene before to this one: frames, things that move, new things one at a time, cross-outs, the count
  function anim(ctx) {
    const M = window.AwsajMotion, svg = ctx.v.box.querySelector('svg'), a = ctx._cn0, b = ctx._cn1; if (!M || !svg || !a || !b) return null;
    const q = M.seq(svg), el = id => svg.querySelector(`[data-cnit="${id}"]`), ids = Object.keys(b.it), gap = (n, x, t) => Math.min(x, t / Math.max(1, n));
    const fr = Object.keys(b.el).filter(k => !a.el[k]), lab = fr.filter(k => k[0] === 'l' && k[1] !== 'n'), oth = fr.filter(k => !lab.includes(k)), E1 = L => L.map(k => svg.querySelector(`[data-x="${k}"]`));
    const mv = ids.filter(i => a.it[i] && Math.hypot(a.it[i][0] - b.it[i][0], a.it[i][1] - b.it[i][1]) > 1), nw = ids.filter(i => !a.it[i]), cr = ids.filter(i => b.it[i][2] && !(a.it[i] && a.it[i][2])), num = ids.filter(i => b.it[i][4] && !(a.it[i] && a.it[i][4] === b.it[i][4])).sort((x, y) => b.it[x][4] - b.it[y][4]);
    const re = ids.filter(i => a.it[i] && a.it[i][3] !== b.it[i][3]);
    if (oth.length && !mv.length) q.fade(E1(oth.filter(k => k[0] === 'f')), { gap: 120 });
    else if (oth.length) q.fade(E1(oth.filter(k => k[0] === 'f')));
    if (mv.length) { const g0 = gap(mv.length, 260, 3000); mv.forEach((i, j) => { q.move(el(i), { dx: a.it[i][0] - b.it[i][0], dy: a.it[i][1] - b.it[i][1], with: j > 0, ms: 700 }); void g0; }); }
    if (nw.length) q.appear(nw.map(el), { gap: gap(nw.length, 260, 2400) });
    if (re.length && !mv.length) q.fade(re.map(el), { gap: gap(re.length, 120, 900) });
    if (cr.length) q.draw(cr.map(i => svg.querySelector(`[data-cx="${i}"]`)), { gap: gap(cr.length, 320, 2400) });
    if (num.length) q.appear(num.map(i => svg.querySelector(`[data-cn="${i}"]`)), { gap: gap(num.length, 520, 5200) });
    const rest = oth.filter(k => k[0] !== 'f'); if (rest.length) q.fade(E1(rest), { gap: 200 });
    if (lab.length) q.fade(E1(lab), { gap: gap(lab.length, 600, 4000) });
    return q.play();
  }
  // the scenes of a job; w: the word for the things ("counter", "apple"); null: things do not fit this job
  function scenes(J, w) {
    const st = [], cp = x => JSON.parse(JSON.stringify(x)), pl = n => `${n} ${w[n === 1 ? 0 : 1]}`;
    let D = null; const go = (say, f) => { D = D ? cp(D) : null; const r = f && f(D); if (r) D = r; st.push({ say, D: cp(D) }); };
    const mk = (n, c, from, id0) => Array.from({ length: n }, (_, i) => ({ id: (id0 || 0) + i, at: (from || 0) + i, c: c || '' }));
    const num = (D1, a, b) => D1.it.forEach(t => { if (t.at >= a && t.at < b && !t.x && t.g == null) t.n = t.at + 1; });
    const k = J.kind;
    if (k === 'count') {
      const n = J.n; if (n === 0) { go('Look. Is there anything to count?', () => ({ lay: 'tens', cap: 5, it: [] })); go(`There are none. That is ${SP('a', '0')}. We say zero.`); return st; } if (n < 1 || n > 100) return null;
      if (J.give && n <= 20) { const cap = n <= 5 ? 5 : n <= 10 ? 10 : 20; go(`We need ${SP('o', n)}.`, () => ({ lay: 'tens', cap, it: [] })); go(`Put out 1 at a time. Count: ${upto(1, n, 1)}.`, d => { d.it = mk(n, 'o'); num(d, 0, n); }); go(`Stop at ${n}. Now there ${n === 1 ? 'is' : 'are'} ${SP('a', n)}.`); return st; }
      if (n <= 5) { go('Touch each one once.', () => ({ lay: 'tens', cap: 5, it: mk(n) })); go(`Count: ${upto(1, n, 1)}.`, d => { num(d, 0, n); }); go(`The last number is ${n}. There ${n === 1 ? 'is' : 'are'} ${SP('a', n)}.`); }
      else if (n <= 10) { go(`The top row is ${SP('o', 5)}.`, () => ({ lay: 'tens', cap: 10, it: mk(5, 'o').concat(mk(n - 5, '', 5, 5)) })); go(`Count on: ${upto(6, n, 1)}.`, d => { d.it.forEach(t => { if (t.at >= 5) t.c = 'g'; }); num(d, 5, n); }); go(`5 and ${n - 5} make ${SP('a', n)}.`); }
      else if (n <= 20) { go(`Here ${n - 10 === 1 ? 'is' : 'are'} 10 and some more. A full group is ${SP('o', 10)}.`.replace(/^Here (is|are) 10 and some more\. /, ''), () => ({ lay: 'tens', cap: 20, it: mk(10, 'o').concat(mk(n - 10, '', 10, 10)) })); go(`Count on: ${upto(11, n, 1)}.`, d => { d.it.forEach(t => { if (t.at >= 10) t.c = 'g'; }); num(d, 10, n); }); go(`10 and ${SP('g', n - 10)} make ${SP('a', n)}.`); }
      else { const t = Math.floor(n / 10), o = n % 10; go('Make groups of 10.', () => ({ lay: 'tens', cap: n, it: mk(n) })); go(`Count the tens: ${upto(10, t * 10, 10)}.`, d => { d.it.forEach(x => { if (x.at < t * 10) { x.c = 'o'; if (x.at % 10 === 9) x.n = x.at + 1; } }); }); if (o) go(`Count on the ones: ${upto(t * 10 + 1, n, 1)}.`, d => { d.it.forEach(x => { if (x.at >= t * 10) x.c = 'g'; }); num(d, t * 10, n); }); go(`There are ${SP('a', n)}.`); }
      return st;
    }
    if (k === 'ord') { const n = J.n, N = Math.max(J.of || 0, n); if (N > 10) return null; go('Start at the front.', () => ({ lay: 'rows', k: 1, m: N, it: mk(N).map(t => Object.assign(t, { g: 0 })), lab: {} })); go(`Count: ${Array.from({ length: n }, (_, i) => ordn(i + 1)).join(', ')}.`, d => { d.it.forEach(t => { if (t.at < n) t.n = t.at + 1; }); }); go(`This one is the ${SP('a', ordn(n))}.`, d => { d.it[n - 1].c = 'a'; }); return st; }
    if (k === 'full') { const n = J.n; go(`Count: ${upto(1, n, 1)}.`, () => ({ lay: 'tens', cap: 10, it: mk(n, 'o').map(t => Object.assign(t, { n: t.at + 1 })) })); go(n < 10 ? `${10 - n} ${n === 9 ? 'place is' : 'places are'} empty.` : 'No place is empty.', d => { d.box = n < 10 ? [[Math.max(n, n < 5 ? n : n), n < 5 ? 4 : 9, 'g']] : [[0, 4, 'g'], [5, 9, 'g']]; }); go(J.yes ? `The frame is full. The answer is ${SP('a', 'Yes')}.` : `The frame is not full. The answer is ${SP('a', 'No')}.`); return st; }
    if (k === 'tens') { const { t, o, n } = J; if (n > 100) return null; const tn = x => `${x} ${x === 1 ? 'ten' : 'tens'}`;
      if (!o && !J.o0 && J.ask === 'n') { go(`Put out ${SP('o', tn(t))}.`, () => ({ lay: 'tens', cap: n, it: mk(n, 'o') }));       // 3 tens = □: count in 10s; 1 ten = □ ones: count the ones
        if (t === 1) { go('The top row is 5. Count on.', d => num(d, 5, 9)); go(`Count: ${upto(6, 10, 1, 1)}. 1 ten makes ${SP('a', 10)}.`, d => num(d, 9, 10)); return st; }
        go(`Each ten is 10.${t > 2 ? ` Count in 10s: ${upto(10, n - 10, 10)}, ...` : ' Count in 10s: 10, ...'}`, d => d.it.forEach(x => { if (x.at % 10 === 9 && x.at < n - 10) x.n = x.at + 1; })); go(`The last number is ${SP('a', n)}. ${tn(t)} make ${SP('a', n)}.`, d => { d.it[n - 1].n = n; }); return st; }
      go('Look for full tens.', () => ({ lay: 'tens', cap: Math.ceil(n / 10) * 10, it: mk(n) })); go(`Count the tens: ${upto(1, t, 1)}.${J.ask === 't' ? '' : ` That is ${SP('o', tn(t))}.`}`, d => { d.it.forEach(x => { if (x.at < t * 10) { x.c = 'o'; if (x.at % 10 === 9) x.n = (x.at + 1) / 10; } }); });
      if (o) go(`Count the ones: ${upto(1, o, 1)}.${J.ask === 't' ? '' : ` That is ${SP('g', `${o} ${o === 1 ? 'one' : 'ones'}`)}.`}`, d => { d.it.forEach(x => { if (x.at >= t * 10) { x.c = 'g'; x.n = x.at - t * 10 + 1; } }); });
      go(o === 10 ? `10 ones make 1 more ten. The number is ${SP('a', n)}.` : `${J.ask === 't' ? `${SP('a', t)} ${t === 1 ? 'ten' : 'tens'}` : tn(t)}${o ? ` and ${J.ask === 't' ? SP('a', o) : o} ${o === 1 ? 'one' : 'ones'}` : ''} ${t === 1 && !o ? 'makes' : 'make'} ${SP('a', n)}.`); return st; }
    if (k === 'match') { const { a, b } = J, m = Math.min(a, b), M = Math.max(a, b), df = M - m; if (M > 10 || m < 1) return null; const pp = (x, n) => n === 1 ? x : x === 'child' ? 'children' : x === 'fish' ? 'fish' : x + 's', X = J.eq ? ['', ''] : [' ' + pp(J.x, a), ' ' + pp(J.y, b)];
      go(`Here ${a === 1 ? 'is' : 'are'} ${SP('o', a + X[0])} and ${SP('g', b + X[1])}.`, () => ({ lay: 'rows', k: 2, m: M, it: mk(a, 'o').map(t => Object.assign(t, { g: 0 })).concat(mk(b, 'g', 0, 50).map(t => Object.assign(t, { g: 1 }))), lab: { 0: [a, 'o'], 1: [b, 'g'] } })); go('Match them, 1 to 1.', d => { d.lines = m; });
      go(J.dl ? (df ? `${a} and ${b} are not the same. The answer is ${SP('a', 'No')}.` : `${a} and ${b} are the same. The answer is ${SP('a', 'Yes')}.`) : J.eq ? (df ? `${df} ${df === 1 ? 'has' : 'have'} no partner. They are ${SP('a', 'not equal')}.` : `Every one has a partner. They are ${SP('a', 'equal')}.`) : J.yes ? `Each ${J.x} has 1. The answer is ${SP('a', 'Yes')}.` : `${df} ${pp(J.x, df)} ${df === 1 ? 'has' : 'have'} no ${J.y}. The answer is ${SP('a', 'No')}.`, d => { if (df) d.it.forEach(t => { if (t.at >= m) t.c = 'a'; }); }); return st; }
    if (k === 'sum') {
      let { a, b, r, op } = J; const S = so(J);
      if (J.role === 'a') { if (op === '+') { [a, b] = [b, a]; } else { op = 'back'; } }
      if (Math.max(a, r) > (b <= 10 || !(b % 10) || J.role !== 'r' ? 100 : 40) || (op === '-' ? a : r) < 1) return null;
      const cap = n => n <= 5 ? 5 : n <= 10 ? 10 : Math.ceil(n / 10) * 10;
      if (op === 'back') { go(`${SP('o', r)} ${r === 1 ? 'is' : 'are'} left.`, () => ({ lay: 'tens', cap: cap(a), it: mk(r, 'o') })); go(`Put back the ${SP('g', b)}.`, d => { d.it.push(...mk(b, 'g', r, r)); }); go(`${r} and ${b} make ${SP('a', a)}.<br>${S}`); return st; }
      if (op === '-') {
        const t = a % 10 || 10, cross = (d, i0, n, c) => d.it.forEach(x => { if (x.at >= i0 && x.at < i0 + n) { x.x = 1; x.xc = c; } });
        go(`Put out ${SP('y', a)}.`, () => ({ lay: 'tens', cap: cap(a), it: mk(a) }));
        if (J.role === 'b') { go(`Take some away. Leave ${SP('y', r)}.`, d => cross(d, r, b, 'g')); go(`Count what is gone: ${b <= 10 ? upto(1, b, 1, 1) : SP('a', b)}.<br>${S}`); return st; }
        if (a > 10 && b > t && t < 10) { go(`Take away ${SP('o', t)}. Now there are ${a - t}.`, d => cross(d, a - t, t, 'o')); go(`${b} is ${t} and ${b - t}. Take away ${SP('g', b - t)} more.`, d => cross(d, r, b - t, 'g')); }
        else go(`Take away ${SP('g', b)}.`, d => cross(d, r, b, 'g'));
        go(r === 0 ? `None are left.<br>${S}` : r <= 10 ? `Count what is left: ${upto(1, r, 1, 1)}.<br>${S}` : r <= 20 ? `10 and ${r - 10} are left.<br>${S}` : `${SP('a', r)} are left.<br>${S}`, d => { if (r && r <= 10) num(d, 0, r); }); return st;
      }
      go(`Put out ${SP('o', a)}.`, () => ({ lay: 'tens', cap: cap(r), it: mk(a, 'o') }));
      if (J.role !== 'r') { if (b > 20) return null; if (!b) { go(`That is all ${SP('y', r)}. No more to put in: ${SP('a', 0)}.<br>${S}`); return st; } go(`Put in more to make ${SP('y', r)}.`, d => { d.it.push(...mk(b, 'g', a, a)); }); go(`Count the green: ${b <= 10 ? upto(1, b, 1, 1) : SP('a', b)}.<br>${S}`, d => { if (b <= 10) d.it.forEach(t => { if (t.c === 'g') t.n = t.at - a + 1; }); }); return st; }
      if (a % 10 && b < 10 && a % 10 + b > 10) {      // make the next ten: the first number's frame is filled from the second number
        const T = Math.ceil(a / 10) * 10, f = T - a, e = b - f;
        go(`Put out ${SP('g', b)} more.`, d => { d.it.push(...mk(b, 'g', T, a)); });
        go(`${SP('o', a)} needs ${SP('p', f)} more to make ${T}. Split ${b} into ${SP('p', f)} and ${SP('g', e)}.`, d => { d.it.forEach(t => { if (t.at >= T + e) t.c = 'p'; }); });
        go(`Move ${SP('p', f)}. Now there are ${T}.`, d => { d.it.forEach(t => { if (t.at >= T + e) t.at = a + (t.at - T - e); }); });
        go(`${T} and ${SP('g', e)} make ${SP('a', r)}.<br>${S}`); return st;
      }
      if (b === 0) { go(`Add ${SP('g', 0)}. Nothing changes: still ${SP('a', a)}.<br>${S}`); return st; }
      go(`Put out ${SP('g', b)} more.`, d => { d.it.push(...mk(b, 'g', a, a)); });
      if (J.same && J.same[0] !== a && J.same[J.same[2] ? 1 : 0] >= 1) {          // 10 + 6 = 12 + □: the same 16, seen as 12 and some more
        const c = J.same[2] ? J.same[0] : J.same[1], e = r - c;
        go(`${a} and ${b} make ${SP('y', r)}. The other side is ${SP('y', r)} too.`, d => { if (b <= 10) num(d, a, r); }); go(`Now see ${SP('o', c)} first.`, d => { d.it.forEach(t => { delete t.n; t.c = t.at < c ? 'o' : ''; }); });
        go(`Count the rest: ${upto(1, e, 1, 1)}.<br>${S}`, d => { d.it.forEach(t => { if (t.at >= c) { t.c = 'g'; t.n = t.at - c + 1; } }); }); return st; }
      go(b <= 10 && r <= 20 ? `Count on from ${a}: ${upto(a + 1, r, 1, 1)}.<br>${S}` : b > 10 && r % 10 && r > 20 ? `Count the tens and ones: ${Math.floor(r / 10)} tens and ${r % 10} ${r % 10 === 1 ? 'one' : 'ones'}. That is ${SP('a', r)}.<br>${S}`: `${a} and ${b} make ${SP('a', r)}.<br>${S}`, d => { if (b <= 10 && r <= 20) num(d, a, r); }); return st;
    }
    if (k === 'tenth') { const { a, b, r } = J, x = v => v === 10 ? '1' : (v / 10).toFixed(1), th = v => `${v} ${v === 1 ? 'tenth' : 'tenths'}`; if (a < 1 || b < 1 || r > 20) return null;
      go(`Each counter is 1 tenth. ${x(a)} is ${SP('o', th(a))}.`, () => ({ lay: 'tens', cap: r > 10 ? 20 : 10, it: mk(a, 'o') }));
      if (J.role === 'b') { go('A full frame is 10 tenths. That is 1 whole.'); go(`Fill the frame. Count: ${upto(1, b, 1, 1)}.<br>So ${x(a)} + ${SP('a', x(b))} = 1.`, d => { d.it.push(...mk(b, 'g', a, a)); d.it.forEach(t => { if (t.c === 'g') t.n = t.at - a + 1; }); }); return st; }
      if (r > 10 && a < 10) { const f = 10 - a, e = b - f; go(`${x(b)} is ${SP('g', th(b))}. Put them out.`, d => { d.it.push(...mk(b, 'g', 10, a)); }); go(`Fill the first frame. It needs ${SP('p', th(f))}.`, d => { d.it.forEach(t => { if (t.at >= 10 + e) t.c = 'p'; }); }); go(`${x(a)} + ${x(f)} = 1. There ${e === 1 ? 'is' : 'are'} ${SP('g', th(e))} more.`, d => { d.it.forEach(t => { if (t.at >= 10 + e) t.at = a + (t.at - 10 - e); }); }); go(`1 + ${x(e)} = ${SP('a', x(r))}.<br>So ${x(a)} + ${x(b)} = ${SP('a', x(r))}.${J.cl ? `<br>The claim is ${SP('a', +J.cl === r / 10 ? 'true' : 'false')}.` : ''}`); return st; }
      go(`Put in ${SP('g', th(b))} more.`, d => { d.it.push(...mk(b, 'g', a, a)); }); go(`${th(a)} and ${th(b)} make ${th(r)}.<br>So ${x(a)} + ${x(b)} = ${SP('a', x(r))}.`); return st; }
    if (k === 'letter') { const { L, v, k: g, c, op, r } = J, t = g * v; if (g < 2 || g > 6 || v < 1) return null;
      if (op === 'r') { go(`Put out ${SP('y', c)}.`, () => ({ lay: 'tens', cap: Math.ceil(c / 10) * 10, it: mk(c) })); go(`${L} is ${v}. ${g}${L} means ${g} × ${v}. That is ${SP('g', t)}.`); go(`Take away ${SP('g', t)}.`, d => { d.it.forEach(x => { if (x.at >= r) { x.x = 1; x.xc = 'g'; } }); }); go(`${c} − ${t} = ${SP('a', r)}.`, d => { if (r <= 10) num(d, 0, r); }); return st; }
      const all = []; for (let i = 0; i < g; i++) all.push(...mk(v, 'o', 0, i * v).map(x => Object.assign(x, { g: i }))); const K = op === '+' ? g + 1 : g, W1 = Math.max(v, op === '+' ? c : 0), lb = d => { d.lab = {}; for (let i = 0; i < g; i++) d.lab[i] = [L, 'o']; };
      go(`${g}${L} means ${g} groups of ${L}.`, () => ({ lay: 'groups', k: K, m: W1, cap: t + c, gs: g, it: [], lab: Object.fromEntries(Array.from({ length: g }, (_, i) => [i, [L, 'o']])) })); go(`${L} is ${v}. Put ${SP('o', v)} in each group.`, d => { d.it = all; lb(d); });
      go(`${g} × ${v} = ${SP('o', t)}.${op === '+' ? ` Then add ${SP('g', c)} more.` : ` Then take away ${SP('g', c)}.`}`, d => { if (op === '+') { d.gs = K; d.lab[g] = ['+ ' + c, 'g']; d.it.push(...mk(c, 'g', 0, 900).map(x => Object.assign(x, { g }))); } else d.it.slice(-c).forEach(x => { x.x = 1; x.xc = 'g'; }); });
      go(`${t} ${SG[op]} ${c} = ${SP('a', r)}.<br>So ${g}${L} ${SG[op]} ${c} = ${SP('a', r)}.`); return st; }
    if (k === 'factor') { const { n, f } = J, half = f.filter(d => d * d <= n), rowsOf = (d, c) => ({ lay: 'rows', k: d, m: n / d, lab: {}, it: mk(n, c).map((t, i) => Object.assign(t, { at: i % (n / d), g: Math.floor(i / (n / d)) })) }), nm = d => `${d} ${d === 1 ? 'row' : 'rows'} of ${n / d}: ${SP('g', `${d} × ${n / d}`)}.`; if (n > 30 || half.length > 4) return null;
      if (n === 1) { go('Put out 1 counter.', () => rowsOf(1, 'y')); go(nm(1), () => rowsOf(1, 'o')); go(`No other rows can be made.<br>1 has ${SP('a', 1)} factor: ${SP('a', 1)}.${J.pr ? `<br>So 1 is ${SP('a', 'not prime')}.` : ''}`, () => rowsOf(1, 'a')); return st; }
      go(nm(1), () => rowsOf(1, 'o')); if (f.length === 2 && n > 3) { const w = Math.ceil(n / 2); go(`Try 2 rows. 1 is left over.${n > 8 ? ' 3 rows and more do not fit too.' : ''}`.replace(/ 3 rows.*$/, n > 8 ? ' No other rows are equal.' : ''), d => { d.k = 2; d.m = w; d.it.forEach((t, i) => { t.g = Math.floor(i / w); t.at = i % w; }); d.it[n - 1].c = n % 2 ? 'p' : 'o'; if (n % 2) { d.it[w - 1].c = 'p'; d.it[n - 1].c = 'o'; } }); }
      half.slice(1).forEach((h, i) => go(nm(h), () => rowsOf(h, i % 2 ? 'o' : 'g'))); go(`The factors are ${f.map(x => SP('a', x)).join(', ')}.${J.pr ? `<br>${n} is ${SP('a', f.length === 2 ? 'prime' : 'not prime')}.` : ''}`, () => rowsOf(half[half.length - 1], 'o')); return st.length > 2 ? st : null; }
    if (k === 'whole') { const { n, d: z, nm, g, o } = J, one = nm.replace(/s$/, ''), K = g + 1; go(`Each counter is 1 ${one}. There are ${SP('y', n)}.`, () => ({ lay: 'groups', k: K, m: z, cap: n, pile: 1, gs: 0, it: mk(n) })); go(`${z} ${nm} make 1 whole. Make groups of ${SP('o', z)}.`, d => { d.gs = K; d.it.forEach((t, i) => { t.g = Math.floor(i / z); t.at = i % z; t.c = i < g * z ? 'o' : 'g'; }); });
      go(`Count the wholes: ${upto(1, g, 1)}.<br>${SP('g', o)} ${o === 1 ? one + ' is' : nm + ' are'} left.`, d => { d.pile = 0; d.lab = {}; for (let i = 0; i < g; i++) d.lab[i] = [i + 1, 'o']; }); go(`${n} ${nm} is ${SP('a', g)} wholes and ${SP('a', o)} ${o === 1 ? one : nm}.`); return st; }
    if (k === 'pairs') { const { n, x, y } = J, at0 = (d, i) => d.it.forEach(t => { t.g = t.at0 < i ? 0 : 1; t.at = t.at0 < i ? t.at0 : t.at0 - i; t.c = t.g ? 'g' : 'o'; }), sc = (i) => ({ lab: { 0: [`${x} = ${i}`, 'o'], 1: [`${y} = ${n - i}`, 'g'] } }), all = []; for (let i = 0; i <= n; i++) all.push(`${i} and ${n - i}`);
      go(`${x} can be 0. Then ${y} is ${SP('g', n)}.`, () => { const d = Object.assign({ lay: 'groups', k: 2, m: n, cap: n, it: mk(n).map(t => Object.assign(t, { at0: t.at })) }, sc(0)); at0(d, 0); return d; }); go(`Move 1. Now ${x} is ${SP('o', 1)} and ${y} is ${SP('g', n - 1)}.`, d => { at0(d, 1); Object.assign(d, sc(1)); }); if (n > 2) go(`Move 1 more. ${x} is ${SP('o', 2)} and ${y} is ${SP('g', n - 2)}.`, d => { at0(d, 2); Object.assign(d, sc(2)); });
      { const up = Array.from({ length: n + 1 }, (_, i) => i); void all; go(`Go on until ${y} is 0.<br>${x}: ${SP('a', up.join(', '))}<br>${y}: ${SP('a', up.slice().reverse().join(', '))}`, d => { at0(d, n); Object.assign(d, sc(n)); }); } return st; }
    if (k === 'mult') { const { n, k: g, m } = J; go(`Put out ${SP('y', n)}.`, () => ({ lay: 'groups', k: g, m, cap: n, pile: 1, gs: 0, it: mk(n) })); go(`Try ${SP('g', g)} equal groups.`, d => { d.gs = g; d.it.forEach((t, i) => { t.g = i % g; t.at = Math.floor(i / g); t.c = 'o'; }); }); go(`Every group has ${m}. None are left over.`, d => { d.pile = 0; d.lab = {}; for (let i = 0; i < g; i++) d.lab[i] = [m, 'g']; }); go(`So ${SP('a', g)} × ${SP('a', m)} = ${n}.`); return st; }
    if (k === 'rows') { const { by, k: a, m: b, n } = J, R = by === 'row', kk = R ? a : b, mm = R ? b : a, tint = d => d.it.forEach(t => { t.c = (R ? t.g : t.at) % 2 ? 'g' : 'o'; }); if (mm > 10 || kk > 8) return null;
      go(`Look at the array. ${R ? 'A row goes across.' : 'A column goes up and down.'}`, () => ({ lay: 'rows', k: kk, m: mm, lab: {}, it: mk(n).map((t, i) => Object.assign(t, { at: i % mm, g: Math.floor(i / mm) })) }));
      go(`Count the ${by}s: ${upto(1, a, 1)}.`, d => { tint(d); if (R) for (let i = 0; i < a; i++) d.lab[i] = [i + 1, i % 2 ? 'g' : 'o']; else d.it.forEach(t => { if (!t.g) t.n = t.at + 1; }); }); go(`Count 1 ${by}: ${upto(1, b, 1)}.`, d => { d.it.forEach(t => { delete t.n; const on = R ? !t.g : !t.at; if (on) t.n = (R ? t.at : t.g) + 1; else t.c = ''; }); });
      go(`${SP('a', a)} ${by}s of ${SP('a', b)}. There are ${SP('a', n)} in all.`, d => { d.it.forEach(t => { delete t.n; }); tint(d); }); return st; }
    if (k === 'add3') {
      const { n, r } = J; if (r > 30 || r < 3) return null; let ix = [0, 1, 2]; const P2 = [[0, 1], [1, 2], [0, 2]], t = P2.find(([i, j]) => n[i] + n[j] === 10) || P2.find(([i, j]) => n[i] === n[j]) || [0, 1]; ix = t.concat(3 - t[0] - t[1]);
      const c = ['o', 'g', 'p'], [x, y, z] = ix.map(i => n[i]), s = x + y, cap = r <= 10 ? 10 : r <= 20 ? 20 : 30;
      go(`Put out ${SP('o', x)}.`, () => ({ lay: 'tens', cap, it: mk(x, 'o') })); go(`Add ${SP('g', y)} first. ${x} + ${y} = ${s}.`, d => { d.it.push(...mk(y, 'g', x, x)); }); go(`Put out ${SP('p', z)} more.`, d => { d.it.push(...mk(z, 'p', s, s)); }); go(`${s} and ${z} make ${SP('a', r)}.`); void c; return st;
    }
    if (k === 'double') { const { a, r } = J; if (a < 1 || a > 10) return null; go(`Put out ${SP('o', a)}.`, () => ({ lay: 'rows', k: 2, m: a, it: mk(a, 'o').map(t => Object.assign(t, { g: 0 })), lab: { 0: [a, 'o'] } })); go(`Double means the same again. Put out ${SP('g', a)} more.`, d => { d.it.push(...mk(a, 'g', 0, a).map(t => Object.assign(t, { g: 1 }))); d.lab[1] = [a, 'g']; }); go(`${a} + ${a} = ${SP('a', r)}.`); return st; }
    if (k === 'one') { const { n, w: o } = J, hi = n + 1; if (n > 99 || n < (o === 'more' ? 0 : 1)) return null; const top = o === 'less' ? n : hi, cap = top <= 5 ? 5 : Math.ceil(top / 10) * 10;
      go(`Here ${n === 1 ? 'is' : 'are'} ${SP('y', n)}.`, () => ({ lay: 'tens', cap, it: mk(n) }));
      if (o !== 'more') { go('1 less: take 1 away.', d => { const t = d.it[n - 1]; t.x = 1; }); go(`1 less than ${n} is ${SP('a', n - 1)}.`); }
      if (o === 'both') go(`Back to ${n}. 1 more: put in 1.`, d => { d.it[n - 1].x = 0; d.it.push(...mk(1, 'g', n, n)); }); else if (o === 'more') go('1 more: put in 1.', d => { d.it.push(...mk(1, 'g', n, n)); });
      if (o !== 'less') go(`1 more than ${n} is ${SP('a', hi)}.`); return st; }
    if (k === 'part' || k === 'bond') { const wh = J.w, p = k === 'part' ? J.p : J.a, o = wh - p; if (wh < 1 || wh > 20 || p < 0) return null;
      go(`The whole is ${SP('y', wh)}.`, () => ({ lay: 'tens', cap: wh <= 5 ? 5 : wh <= 10 ? 10 : 20, it: mk(wh) })); go(k === 'part' ? `One part is ${SP('o', p)}.` : `Make 2 parts. One part can be ${SP(k === 'bond' ? 'o' : 'a', p)}.`, d => { d.it.forEach(t => { if (t.at < p) t.c = 'o'; }); }); go(o && o <= 10 ? `Count the other part: ${upto(1, o, 1, 1)}.<br>${p} and ${SP('a', o)} make ${wh}.` : `The other part is ${SP('a', o)}.`, d => { d.it.forEach(t => { if (t.at >= p) { t.c = 'g'; if (o <= 10) t.n = t.at - p + 1; } }); }); return st; }
    if (k === 'share') { const { w: wh, k: g, r } = J; if (!J.grp && (wh > 40 || g > 10 || r > 10 || r < 1 || g < 2)) return null; const u = { half: 'Half means 2 equal groups.', fourth: '1 fourth means 4 equal groups.', third: '1 third means 3 equal groups.' }[J.unit] || (J.dq ? 'Double means 2 equal groups.' : `Make ${SP('g', g)} equal groups.`);
      if (J.grp) { if (wh > 100 || J.r > 10 || J.k > 10) return null; const z = J.k, ng = J.r;
        go(`Put out ${SP('y', wh)}.`, () => ({ lay: 'groups', k: ng, m: z, cap: wh, pile: wh <= 40 ? 1 : 0, gs: wh <= 40 ? 0 : ng, it: mk(wh).map((t, i) => wh <= 40 ? t : Object.assign(t, { g: Math.floor(i / z), at: i % z })) }));
        go(`Make groups of ${SP('o', z)}.`, d => { d.gs = ng; d.it.forEach((t, i) => { t.g = Math.floor(i / z); t.at = i % z; t.c = 'o'; }); });
        go(`Count the groups: ${upto(1, ng, 1, 1)}.<br>${wh} is ${SP('a', ng)} ${ng === 1 ? 'group' : 'groups'} of ${z}.`, d => { d.pile = 0; d.lab = {}; for (let i = 0; i < ng; i++) d.lab[i] = [i + 1, i === ng - 1 ? 'a' : 'g']; }); return st; }
      if (J.role === 'w') { go(`${u} 1 group has ${SP('o', r)}.`, () => ({ lay: 'groups', k: g, m: r, cap: wh, it: mk(r, 'o').map(t => Object.assign(t, { g: 0 })) })); go(`Every group has ${SP('o', r)}.`, d => { for (let i = 1; i < g; i++) d.it.push(...mk(r, 'o', 0, i * r).map(t => Object.assign(t, { g: i }))); }); go(`${g} groups of ${r} make ${SP('a', wh)}.`, d => { d.lab = {}; for (let i = 0; i < g; i++) d.lab[i] = [(i + 1) * r, i === g - 1 ? 'a' : 'g']; }); return st; }
      go(`Put out ${SP('y', wh)}.`, () => ({ lay: 'groups', k: g, m: r, cap: wh, pile: 1, gs: 0, it: mk(wh) })); go(u, d => { d.gs = g; });
      go('Share: 1 to each group, again and again.', d => { d.it.forEach((t, i) => { t.g = i % g; t.at = Math.floor(i / g); t.c = 'o'; }); });
      go(J.dq ? `Every group has ${SP('a', r)}.<br>So double ${SP('a', r)} is ${wh}.` : J.role === 'k' ? `There are ${SP('a', g)} groups of ${r}.` : `Every group has ${SP('a', r)}.${J.said ? `<br>${J.said[1] ? `${J.said[0]} is right.` : `It is ${r}, not ${J.said[0]}.`} ${SP('a', J.said[2] ? (J.said[1] ? 'True' : 'False') : J.said[1] ? 'Yes' : 'No')}.` : ''}`, d => { d.pile = 0; d.lab = {}; for (let i = 0; i < g; i++) d.lab[i] = [r, 'a']; }); return st; }
    if (k === 'times' || k === 'groups' || k === 'skip') {
      let g = J.k, m = J.m, n = J.r; if (k === 'skip') { m = J.d; n = J.n; g = n / m; } if (k === 'groups') n = g * m;
      if (!(g >= 1 && g <= 10 && m >= 1 && m <= 10 && n <= 100)) return null;
      const all = c => { const l = []; for (let i = 0; i < g; i++) l.push(...mk(m, c, 0, i * m).map(t => Object.assign(t, { g: i }))); return l; };
      if (k === 'groups') { go('Look at the groups.', () => ({ lay: 'groups', k: g, m, cap: n, it: all('') })); go(`Count the groups: ${upto(1, g, 1)}.`, d => { d.lab = {}; for (let i = 0; i < g; i++) d.lab[i] = [i + 1, 'o']; }); go(`Count 1 group: ${upto(1, m, 1)}. They all have ${m}.`, d => { d.it.forEach(t => { if (t.g === 0) { t.c = 'g'; t.n = t.at + 1; } }); }); go(`There are ${SP('a', g)} groups of ${SP('a', m)}.` + (J.eqs ? `<br>The groups are ${SP('a', 'equal')}.` : '')); return st; }
      if (k === 'skip') { go(`Make groups of ${SP('o', m)}.`, () => ({ lay: 'groups', k: g, m, cap: n, it: all('o') })); if (g > 1) go(`Count in ${m}s: ${upto(m, n - m, m)}${g > 2 ? '' : ' ...'}`.replace(/$/, g > 2 ? ', ...' : ''), d => { d.lab = {}; for (let i = 0; i < g - 1; i++) d.lab[i] = [(i + 1) * m, 'g']; }); go(`The last number is ${SP('a', n)}.`, d => { d.lab = d.lab || {}; d.lab[g - 1] = [n, 'a']; }); return st; }
      go(`Make 1 group of ${SP('o', m)}.`, () => ({ lay: 'groups', k: g, m, cap: n, gs: 1, it: mk(m, 'o').map(t => Object.assign(t, { g: 0 })) }));
      go(`Make ${SP('g', g)} groups. Each has ${SP('o', m)}.`, d => { d.gs = g; d.it = all('o'); });
      go(J.role === 'r' ? `Count in ${m}s: ${upto(m, n, m, 1)}.` : J.role === 'k' ? `Count in ${m}s to ${n}: ${upto(m, n, m)}. That is ${SP('a', g)} groups.` : `${g} groups make ${n}. Each group has ${SP('a', m)}.`, d => { d.lab = {}; for (let i = 0; i < g; i++) d.lab[i] = [(i + 1) * m, i === g - 1 && J.role === 'r' ? 'a' : 'g']; }); return J.role === 'r' ? st : null; }
    if (k === 'nb' || k === 'inv') { const up = k === 'nb' ? J.dir > 0 : !J.up, n = J.n; if (n < 1 || n > 99) return null; const cap = n + 1 <= 5 ? 5 : Math.ceil((n + 1) / 10) * 10;
      go(`Here ${n === 1 ? 'is' : 'are'} ${SP('y', n)}.`, () => ({ lay: 'tens', cap, it: mk(n) })); go(up ? 'The next number is 1 more.' : 'The number before is 1 less.', d => { if (up) d.it.push(...mk(1, 'g', n, n)); else d.it[n - 1].x = 1; }); go(k === 'nb' ? `${SP('a', J.r)} comes ${up ? 'after' : 'before'} ${n}.` : `The number is ${SP('a', J.r)}.`); return st; }
    if (k === 'even') { const n = J.n; if (n < 1 || n > 40) return null; go(`Put out ${SP('y', n)}.`, () => ({ lay: 'tens', cap: Math.ceil(n / 10) * 10, it: mk(n) })); go('Give each one a partner. Make pairs.', d => { d.lay = 'pairs'; d.cap = n + n % 2; d.it.forEach((t, i) => { t.c = i === n - 1 && n % 2 ? 'o' : 'g'; }); }); go(n % 2 ? `1 has no partner. So ${n} is ${SP('a', 'odd')}.` : `Every one has a partner. So ${n} is ${SP('a', 'even')}.`); return st; }
    if (k === 'more') { const { a, b, r } = J, m = Math.min(a, b), M = Math.max(a, b); if (m < 1 || M > 50) return null;
      const fin = M === m ? `They are the same. ${a} is ${SP('a', 'equal')} to ${b}.` : J.sg ? `So ${a} is ${SP('a', J.sg === '<' ? 'less' : 'greater')} than ${b}.` : `So ${SP('a', r)} is ${J.lo ? 'less' : 'greater'}.`;
      if (M > 10) { const w1 = Math.ceil(M / 10) * 10, tO = n => n < 10 ? `${n} has no ten.` : n % 10 ? `${n} is ${Math.floor(n / 10)} ${n < 20 ? 'ten' : 'tens'} and ${n % 10}.` : `${n} is ${n / 10} ${n < 20 ? 'ten' : 'tens'}.`;
        go(`Put out ${SP('o', a)} and ${SP('g', b)}.`, () => ({ lay: 'tens', cols: w1 / 10, cap: 2 * w1, it: mk(a, 'o').concat(mk(b, 'g', w1, 100)) })); go(`Look at the tens. ${tO(a)} ${tO(b)}`, d => { d.it.forEach(t => { if (t.at % w1 % 10 === 9) t.n = 10; }); }); go(M === m ? fin : `${M} has ${M - m} more. ${fin}`, d => { d.it.forEach(t => { if (t.at % w1 >= m) t.c = 'a'; }); }); return st; } go(`Put out ${SP('o', a)} and ${SP('g', b)}.`, () => ({ lay: 'rows', k: 2, m: M, it: mk(a, 'o').map(t => Object.assign(t, { g: 0 })).concat(mk(b, 'g', 0, 50).map(t => Object.assign(t, { g: 1 }))), lab: { 0: [a, 'o'], 1: [b, 'g'] } })); go('Match them, 1 to 1.', d => { d.lines = m; }); go(M === m ? fin : `${M} has ${M - m} with no partner. ${fin}`, d => { d.it.forEach(t => { if (t.at >= m) t.c = 'a'; }); }); return st; }
    if (k === 'tally') { const n = J.n, f = Math.floor(n / 5), o = n % 5; if (n < 1 || n > 30) return null; go(`Put out ${SP('y', n)}.`, () => ({ lay: 'tens', cap: n <= 5 ? 5 : Math.ceil(n / 10) * 10, it: mk(n) })); if (f) go(`Each full row is 5. 5 is 1 gate: ${two(f, 'gate')}.`, d => { d.it.forEach(t => { if (t.at < f * 5) t.c = 'o'; }); d.box = []; for (let i = 0; i < f; i++) d.box.push([i * 5, i * 5 + 4, 'o']); }); if (o) go(`${o} ${o === 1 ? 'is' : 'are'} left: ${two(o, 'mark')}.`, d => { d.it.forEach(t => { if (t.at >= f * 5) t.c = 'g'; }); }); go(`Draw ${f ? SP('a', two(f, 'gate')) : ''}${f && o ? ' and ' : ''}${o ? SP('a', two(o, 'mark')) : ''}.`); return st; }
    if (k === 'seq') { const { v, d: by } = J, hid = J.hid.slice(); let i0 = hid.indexOf(true); const last = v[v.length - 1], up = by > 0;
      if (Math.abs(by) > 1) { if (!up || v[0] % by || last / by > 10 || last > 60 || hid.lastIndexOf(true) !== v.length - 1) return null; const g = last / by, l = []; for (let i = 0; i < g; i++) l.push(...mk(by, 'o', 0, i * by).map(t => Object.assign(t, { g: i }))); const L1 = (d, to) => { d.lab = {}; for (let i = 0; i < g; i++) if ((i + 1) * by <= to) d.lab[i] = [(i + 1) * by, v.includes((i + 1) * by) && hid[v.indexOf((i + 1) * by)] ? 'a' : 'g']; };
        const p = v[i0 - 1]; if (p == null) return null; const nx = hid.map((h, i) => h ? SP('a', v[i]) : 0).filter(Boolean).join(', '); go(`Each group has ${SP('o', by)}.`, () => ({ lay: 'groups', k: g, m: by, cap: last, it: l })); go(`Count in ${by}s to ${p}.`, d => L1(d, p)); go(`${by} more each time: ${nx}.`, d => L1(d, last)); return st; }
      const top = Math.max(...v), all = hid.every(Boolean); if (all) { hid.splice(0, hid.length, ...v.map((x, i) => i > 0)); i0 = 1; } if (top > 60 || i0 < 1 || hid.slice(i0).some(h => !h) && hid.lastIndexOf(true) !== i0) return null; const p = v[i0 - 1], hs = v.filter((x, i) => hid[i]), cap = top <= 5 ? 5 : Math.ceil(top / 10) * 10;
      if (Math.min(...v) < 0) return null;
      go(`Here ${p === 1 ? 'is' : 'are'} ${SP(all ? 'a' : 'y', p)}.`, () => ({ lay: 'tens', cap, it: mk(p) })); go(up ? 'Each time put in 1 more.' : 'Each time take 1 away.', d => { hs.forEach((h, i) => { if (up) d.it.push(...mk(1, 'g', p + i, p + i)); else d.it[p - 1 - i].x = 1; }); }); go(`Count ${up ? 'on' : 'back'}: ${all ? SP('a', p) : p}, ${hs.map(h => SP('a', h)).join(', ')}.`, d => { if (up) num(d, p, last); }); return st; }
    return null;
  }
  /* ---------------- Try it (Tim, 23 Dec: one step at a time): the step's own move, done by hand. A scene step that puts things
     in, takes away, counts, shares or moves is worked on the picture; the move is read from the scene before (A) and the
     scene after (B), so every tool on these scenes has it. At most 2 moves a problem; the other steps keep their box.
     In a move S.cn is the student's own scene and S.cm = { t: the move }; the thing to touch has the blue dashed line
     (data-mv="go": it goes on, "back": it takes 1 back). taps(): one touch on a [data-mv] part, before the tool's own touch */
  const MB = '#1857b8', HALO = `fill="rgba(24,87,184,.1)" stroke="${MB}" stroke-width="5" stroke-dasharray="13 9"`;
  const moving = ctx => !!(ctx.mode === 'try' && ctx.tr && ctx.tr.move && !ctx.tr.done && ctx.s.cm);
  const hit = (a, x, y, w, h, o) => { o = o || {}; return `<g data-mv="${o.back ? 'back' : 'go'}" data-a="${a}" tabindex="0" role="button" aria-label="${o.l || 'Touch'}" style="cursor:pointer;outline-offset:3px"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${o.r == null ? 18 : o.r}" ${o.bare ? 'fill="transparent"' : HALO}/>${o.t ? `<text x="${x + w / 2}" y="${y + h / 2 + 2}" text-anchor="middle" dominant-baseline="central" font-size="${o.fs || 62}" font-weight="800" fill="${MB}" style="pointer-events:none">${o.t}</text>` : ''}</g>`; };
  function taps(ctx, fn) {
    const b = ctx.v.box; b._mvf = fn; if (b._mv) return; b._mv = 1;
    const at = e => { const el = e.target.closest && e.target.closest('[data-mv]'); return el && b.contains(el) ? el : null; };
    const go = (e, el) => { e.preventDefault(); const f = b._mvf, a = el.dataset.a, back = el.dataset.mv === 'back'; ctx.act(() => f(a, back)); };
    ['pointerdown', 'pointerup', 'click'].forEach(k => b.addEventListener(k, e => { if (!moving(ctx) || !b._mvf || b._mvf.free) return; e.stopPropagation(); const el = at(e); if (k === 'pointerdown' && el && !e.button) go(e, el); }, true));
    b.addEventListener('keydown', e => { if (!moving(ctx) || !b._mvf || (e.key !== 'Enter' && e.key !== ' ')) return; const el = at(e); if (el) { e.stopPropagation(); const a = el.dataset.a; go(e, el); const n = b.querySelector(`[data-a="${a}"]`) || b.querySelector('[data-mv="go"]'); if (n) n.focus(); } }, true);
  }
  // a step's words as a task: a count that says every number ("Count on from 7: 8, 9, 10") leaves them for the student
  const ends = h => h.replace(/<span class="dm-(?:whyl|echo|rhyme)">[\s\S]*$/, '');
  const LISTN = /:\s*(?:<b>)?(?:\d+, )*(?:\d+, )(?:(?:\.\.\.|…),? )?<span class="dm-a">(\d+)<\/span>(?:<\/b>)?/, slotsOf = h => h.replace(/<span class="(?:dm-a|eq-a)">([^<]*)<\/span>/g, (m, x) => /^−?\d[\d,.]*$/.test(x) ? `[[${x}]]` : /^(yes|no)$/i.test(x) ? `[[Yes|No:${x}]]` : /^(true|false)$/i.test(x) ? `[[True|False:${x[0].toUpperCase() + x.slice(1).toLowerCase()}]]` : /^(odd|even)$/.test(x) ? `[[odd|even:${x}]]` : /^(less|greater)$/.test(x) ? `[[less|greater:${x}]]` : /^(more|less)$/.test(x) ? `[[more|less:${x}]]` : m);
  function listAsk(say) {
    const h = ends(say), m = h.match(LISTN); if (!m) return null; const t = h.replace(LISTN, ''), more = /class="dm-a"/.test(t);
    return { ask: slotsOf(t) + (more ? '' : ` How many? [[${m[1]}]]`) };
  }
  const SENT = /^(?:Now there|Count\b|Stop at|None are|Every one|Every group has|That is|\d+ \+ \d+ =)/;
  const doSay = say => ends(say).split('<br>')[0].split(/(?<=[.!?]) /).filter((x, i) => !i || !SENT.test(x)).join(' ').replace(/: (?:\d+, )*(?:\.\.\., )?\d+\./g, '.');
  const MOVES = {
    // things go in, 1 at a time (over 10: a ten or a one). R: the rows that get them
    put: {
      of(A, B, say) {
        const old = new Set(A ? A.it.map(t => t.id) : []), nw = B.it.filter(t => !old.has(t.id)); if (!nw.length || B.it.some(t => t.x) || !/\b(put|fill|need|slide|draw)\b/i.test(say) || B.pile && A) return null;
        if (A && A.it.some(t => { const u = B.it.find(z => z.id === t.id); return !u || u.at !== t.at || u.g !== t.g; })) return null;
        const G = [...new Set(nw.map(t => t.g == null ? '' : t.g))]; if (B.lay === 'groups' && !(B.pile && !A) || G.length > 2 || nw.length > (B.lay === 'tens' ? 60 : 10) * G.length) return null;
        if (B.lay === 'tens' && !A && new Set(nw.map(t => t.c)).size > 1) return null;
        return { t: 'put', w: A ? 3 : 2, need: G.map(g => [g, nw.filter(t => (t.g == null ? '' : t.g) === g).length]) }; },
      start(S, A, B, M) { const D = JSON.parse(JSON.stringify(B)), old = new Set(A ? A.it.map(t => t.id) : []); M.nw = B.it.filter(t => !old.has(t.id)); D.it = D.it.filter(t => old.has(t.id)); D.box = null; if (!A) D.lab = {}; else D.lab = A.lab; D.lines = 0; if (D.lay === 'rows') D.m = Math.min(10, D.m + 1); if (D.pile) { D.lay = 'tens'; D.cap = Math.ceil(D.cap / 10) * 10; delete D.pile; } S.cn = D; S.cm.u = []; },
      next(D, M, g) { const nw = M.nw.filter(t => (t.g == null ? '' : String(t.g)) === String(g)), mine = D.it.filter(t => t.mine && (t.g == null ? '' : String(t.g)) === String(g)), used = new Set(D.it.filter(t => (t.g == null ? '' : String(t.g)) === String(g)).map(t => t.at)), a0 = nw[0].at, cap = D.lay === 'rows' ? D.m : D.lay === 'free' ? D.pts.length : D.cap;
        const src = nw[mine.length]; let at = src ? src.at : Math.max(a0 - 1, ...mine.map(t => t.at)) + 1; while (used.has(at)) at++; if (at >= cap) return null; return Object.assign({}, src || nw[0], { id: src ? src.id : 7000 + at + (g ? 100 * g : 0), at, mine: 1, n: src ? src.n : 0 }); },
      foot: (D, M) => D.lay === 'tens' && (D.cap > 20 || M.need[0][1] > 10),
      over(D, L, M) { let h = ''; const ft = this.foot(D, M); M.need.forEach(([g]) => { const t = this.next(D, M, g); if (t && !ft) { const [x, y] = L.at(t.at, t.g); h += hit('+' + g, x - 47, y - 47, 94, 94, { t: '+', l: 'Put in 1', fs: 78, r: 47 }); } const mine = D.it.filter(u => u.mine && (u.g == null ? '' : u.g) === g); if (mine.length && !ft) { const u = mine[mine.length - 1], [x, y] = L.at(u.at, u.g); h += hit('-' + g, x - 48, y - 48, 96, 96, { back: 1, bare: 1, l: 'Take 1 back' }); } });
        if (ft) { const y = L.H + 24, w = Math.min(300, L.W / 3 - 24), hh = w * 0.42, F = M.need[0][1] > 10 ? [['T', '+ 10'], ['+', '+ 1'], ['-', '− 1']] : [['+', '+ 1'], ['-', '− 1']], x0 = L.W / 2 - (F.length * (w + 24) - 24) / 2; F.forEach(([a, t], i) => { h += hit(a, x0 + i * (w + 24), y, w, hh, { t, back: a === '-', fs: hh * 0.5, l: t }); }); return [h, hh + 40]; } return [h, 0]; },
      tap(D, a, M) { const g = a.slice(1); if (a[0] === '-') { let i = -1; D.it.forEach((t, k) => { if (t.mine && (t.g == null ? '' : String(t.g)) === g) i = k; }); if (i < 0) return false; D.it.splice(i, 1); return; } for (let k = 0; k < (a === 'T' ? 10 : 1); k++) { const t = this.next(D, M, a === 'T' ? '' : g); if (!t) return k ? undefined : false; D.it.push(t); } },
      check(D, M, J) { const c = M.need.map(([g, n]) => [g, n, D.it.filter(t => t.mine && (t.g == null ? '' : t.g) === g).length]), b = c.find(x => x[1] !== x[2]); if (!b) return true; if (c.length > 1) return `${b[0] ? 'Bottom' : 'Top'} row: you put ${b[2]}.`; return !b[2] ? 'Tap + to put 1 in.' : /\bto make\b/.test(M.say) ? `Now there are ${D.it.length}.` : M.go1 ? `You put ${b[2]}. We need ${b[1]}.` : `You put in ${b[2]}.`; },
      ask: (M, say) => doSay(say) + ' Tap +.',
    },
    // things are crossed out
    take: {
      of(A, B, say) { if (!A) return null; const n = B.it.filter(t => t.x && !(A.it.find(u => u.id === t.id) || {}).x).length; return n && n <= (B.cap > 20 ? 30 : 12) && B.it.length === A.it.length ? { t: 'take', w: 4, n, leave: /\bleave\b/i.test(say) } : null; },
      start(S, A) { S.cn = JSON.parse(JSON.stringify(A)); S.cn.it.forEach(t => { delete t.n; }); },
      over(D, L, M) { let h = ''; if (D.lay === 'tens' && D.cap > 20) { const y = L.H + 24, w = Math.min(300, L.W / 3 - 24), hh = w * 0.42, F = M.n > 9 ? [['T', '− 10'], ['1', '− 1'], ['b', '+ 1']] : [['1', '− 1'], ['b', '+ 1']], x0 = L.W / 2 - (F.length * (w + 24) - 24) / 2; F.forEach(([a, t], i) => { h += hit(a, x0 + i * (w + 24), y, w, hh, { t, back: a === 'b', fs: hh * 0.5, l: t }); }); return [h, hh + 40]; }
        D.it.slice().reverse().forEach(t => { if (t.x && !t.mine) return; const [x, y] = L.at(t.at, t.g); h += hit('i' + t.id, x - 47, y - 47, 94, 94, { back: t.x, bare: t.x, r: 47, l: t.x ? 'Put 1 back' : 'Take 1 away' }); }); return [h, 0]; },
      tap(D, a) { const last = f => { for (let i = D.it.length - 1; i >= 0; i--) if (f(D.it[i])) return D.it[i]; }; if (a[0] === 'i') { const t = D.it.find(u => u.id === +a.slice(1)); if (t.x) { delete t.x; delete t.mine; } else { t.x = 1; t.mine = 1; t.xc = 'g'; } return; }
        if (a === 'b') { const t = D.it.find(u => u.mine); if (!t) return false; delete t.x; delete t.mine; return; } for (let k = 0; k < (a === 'T' ? 10 : 1); k++) { const t = last(u => !u.x); if (!t) return k ? undefined : false; t.x = 1; t.mine = 1; t.xc = 'g'; } },
      check(D, M) { const n = D.it.filter(t => t.mine).length; return n === M.n || (n ? M.leave ? `Now ${D.it.filter(t => !t.x).length} are left.` : `You took away ${n}.` : 'Tap 1 to take it away.'); },
      ask: (M, say) => doSay(say) + ' Tap to take 1 away.',
    },
    // touch each one once: it gets its number (a full ten: its last one)
    num: {
      of(A, B) { if (!A || B.it.length !== A.it.length || B.it.some(t => { const u = A.it.find(z => z.id === t.id); return !u || u.at !== t.at || u.g !== t.g || !!u.x !== !!t.x; })) return null; const L = B.it.filter(t => t.n && !(A.it.find(u => u.id === t.id) || {}).n).sort((a, b) => a.n - b.n); if (!L.length || Object.keys(B.lab || {}).length > Object.keys(A.lab || {}).length) return null;
        const d = L.length > 1 ? L[1].n - L[0].n : L[0].n, ten = B.lay === 'tens' && L.every(t => t.at % 10 === 9) && L.length <= B.it.length / 10, one = L.every((t, i) => !i || t.n === L[i - 1].n + 1); if (!ten && !one || L.length > 12 || !ten && B.lay === 'tens' && B.cap > 40) return null;
        return { t: 'num', w: 3.5, L: L.map(t => t.n), ten, from: ten ? 0 : L[0].n - 1, by: ten ? d : 1, ids: L.map(t => t.id) }; },
      start(S, A) { S.cn = JSON.parse(JSON.stringify(A)); S.cm.k = 0; },
      over(D, L, M) { let h = ''; M.ids.forEach((id, i) => { const t = D.it.find(u => u.id === id); if (t.n) return; const [x, y] = L.at(t.at, t.g); if (M.ten) { const [x0, y0] = L.at(t.at - 9); h += hit('n' + id, x0 - 56, y0 - 56, x - x0 + 112, y - y0 + 112, { r: 24, l: 'Count this ten' }); } else h += hit('n' + id, x - 47, y - 47, 94, 94, { r: 47, l: 'Count this one' }); }); return [h, 0]; },
      tap(D, a, M) { const id = +a.slice(1), t = D.it.find(u => u.id === id), k = M.ids.filter(i => D.it.find(u => u.id === i).n).length; t.n = M.L[k]; if (M.ten) D.it.forEach(u => { if (Math.floor(u.at / 10) === Math.floor(t.at / 10)) u.c = 'o'; }); else t.c = M.from ? 'g' : t.c || 'o'; },
      check(D, M) { return M.ids.every(id => D.it.find(u => u.id === id).n) || (M.ten ? 'Touch the next ten.' : 'Touch the ones with no number.'); },
      ask: M => M.ten ? `Touch each ten. Count${M.by === 10 ? ' in 10s' : ' the tens'}.` : M.from ? `Start at ${M.from}. Touch each one. Count on.` : 'Touch each one. Count.',
    },
    // a pile goes into equal groups: 1 to a group with each tap (over 12: 1 to each group), or a full group with each tap
    share: {
      of(A, B, say, J) { if (!A || B.lay !== 'groups' || !A.it.every(t => t.g == null) || !B.it.every(t => t.g != null) || B.it.length !== A.it.length || B.it.length > 40) return null; const all = B.it.length, one = B.it[1] && B.it[1].g !== B.it[0].g; return { t: 'share', w: 5, k: B.k, m: B.m, one, round: one && all > 12, all }; },
      start(S, A, B, M) { const D = JSON.parse(JSON.stringify(A)); D.pile = 1; D.gs = M.one ? M.k : 0; if (M.one && !M.round) D.m = M.m + 1; if (!M.one && M.k < 10) D.k = M.k; D.lab = {}; S.cn = D; },
      over(D, L, M) { let h = ''; const pile = D.it.filter(t => t.g == null).length;
        if (M.round) { if (pile) { const xs = D.it.filter(t => t.g == null).map(t => L.at(t.at)), x0 = Math.min(...xs.map(p => p[0])), x1 = Math.max(...xs.map(p => p[0])), y0 = Math.min(...xs.map(p => p[1])), y1 = Math.max(...xs.map(p => p[1])); h += hit('r', x0 - 54, y0 - 54, x1 - x0 + 108, y1 - y0 + 108, { l: 'Give 1 to each group', r: 26 }); } return [h, 0]; }
        if (!M.one) { const g = Math.max(-1, ...D.it.map(t => t.g == null ? -1 : t.g)) + 1; if (pile && g < D.k) { const [x, y, w, hh] = L.F(g); h += hit('g', x, y, w, hh, { t: '+', fs: 90, r: 34, l: `Make a group of ${M.m}` }); } if (g > 0) { const [x, y, w, hh] = L.F(g - 1); h += hit('u', x, y, w, hh, { back: 1, bare: 1, l: 'Put this group back' }); } return [h, 0]; }
        for (let i = 0; i < M.k; i++) { const [x, y, w, hh] = L.F(i); if (pile) h += hit('p' + i, x, y, w, hh, { r: 34, l: 'Put 1 here' }); } if (!pile) D.it.forEach(t => { const [x, y] = L.at(t.at, t.g); h += hit('b' + t.id, x - 48, y - 48, 96, 96, { back: 1, bare: 1, l: 'Take 1 back' }); }); return [h, 0]; },
      tap(D, a, M) { const P = () => D.it.filter(t => t.g == null).sort((x, y) => y.at - x.at)[0], into = (t, g) => { t.at = D.it.filter(u => u.g === g).length; t.g = g; t.c = 'o'; }, n = +a.slice(1);
        if (a === 'r') { for (let g = 0; g < M.k; g++) { const t = P(); if (t) into(t, g); } return; } if (a === 'g') { const g = Math.max(-1, ...D.it.map(t => t.g == null ? -1 : t.g)) + 1; for (let i = 0; i < M.m; i++) { const t = P(); if (t) into(t, g); } D.gs = g + 1; return; }
        const back = t => { const at = D.it.filter(u => u.g == null).map(u => u.at); let i = 0; while (at.includes(i)) i++; const g = t.g; t.g = null; t.at = i; t.c = ''; D.it.filter(u => u.g === g).sort((x, y) => x.at - y.at).forEach((u, k) => { u.at = k; }); };
        if (a === 'u') { const g = Math.max(...D.it.map(t => t.g == null ? -1 : t.g)); D.it.filter(t => t.g === g).forEach(back); D.gs = g; return; } if (a[0] === 'b') return back(D.it.find(t => t.id === n)); const c = D.it.filter(t => t.g === n).length; if (c >= D.m) return false; into(P(), n); },
      check(D, M) { if (D.it.some(t => t.g == null)) return M.one && !M.round ? 'Some are not in a group yet.' : 'Some are left. Tap again.'; const c = Array.from({ length: M.k }, (_, g) => D.it.filter(t => t.g === g).length); return !M.one || c.every(x => x === c[0]) || 'The groups are not the same. Move 1.'; },
      ask: (M, say) => (M.one ? M.round ? 'Share. Tap the pile. Each group gets 1.' : 'Share. Tap a group to put 1 in it. Make them the same.' : doSay(say) + ' Tap +.'),
    },
    // more groups of the same size
    grp: {
      of(A, B, say) { if (!A || B.lay !== 'groups' || A.lay !== 'groups' || !/\b(make|every group|put)\b/i.test(say)) return null; const c = D => { const o = {}; D.it.forEach(t => { if (t.g != null && !t.x) o[t.g] = (o[t.g] || 0) + 1; }); return Object.values(o); }, a = c(A), b = c(B); if (b.length <= a.length || new Set(b).size !== 1 || a.length && a[0] !== b[0] || B.it.some(t => t.g == null)) return null; return { t: 'grp', w: 4, k: b.length, m: b[0] }; },
      start(S, A, B, M) { const D = JSON.parse(JSON.stringify(A)); D.k = Math.min(10, M.k + 1); D.gs = new Set(D.it.map(t => t.g)).size; D.lab = {}; M.g0 = D.gs; M.c = (B.it[0] || {}).c; S.cn = D; },
      over(D, L, M) { let h = ''; if (D.gs < D.k) { const [x, y, w, hh] = L.F(D.gs); h += hit('g', x, y, w, hh, { t: '+', fs: 90, r: 34, l: `Make a group of ${M.m}` }); } if (D.gs > M.g0) { const [x, y, w, hh] = L.F(D.gs - 1); h += hit('u', x, y, w, hh, { back: 1, bare: 1, l: 'Take this group away' }); } return [h, 0]; },
      tap(D, a, M) { if (a === 'u') { D.gs--; D.it = D.it.filter(t => t.g !== D.gs); return; } for (let i = 0; i < M.m; i++) D.it.push({ id: 8000 + D.gs * 20 + i, at: i, g: D.gs, c: M.c || 'o' }); D.gs++; },
      check: (D, M) => D.gs === M.k || (D.gs ? `You have ${D.gs} ${D.gs === 1 ? 'group' : 'groups'}.` : 'Tap + to make a group.'),
      ask: (M, say) => doSay(say) + ' Tap +.',
    },
    // some things move to a new place (make a ten)
    move: {
      of(A, B) { if (!A || A.lay !== B.lay || A.lay !== 'tens' || A.it.length !== B.it.length) return null; const ids = B.it.filter(t => { const u = A.it.find(z => z.id === t.id); return u && u.at !== t.at; }).map(t => t.id); return ids.length && ids.length <= 9 ? { t: 'move', w: 5, ids, to: ids.map(i => B.it.find(t => t.id === i).at) } : null; },
      start(S, A) { S.cn = JSON.parse(JSON.stringify(A)); },
      over(D, L, M) { let h = ''; const left = M.to.filter(x => !D.it.some(t => t.at === x)); left.forEach(x => { const [cx, cy] = L.at(x); h += `<circle cx="${cx}" cy="${cy}" r="43" ${HALO} pointer-events="none"/>`; }); M.ids.forEach(id => { const t = D.it.find(u => u.id === id), [x, y] = L.at(t.at), in1 = M.to.includes(t.at); if (!in1) h += hit('m' + id, x - 47, y - 47, 94, 94, { r: 47, l: 'Move this one' }); }); return [h, 0]; },
      tap(D, a, M) { const t = D.it.find(u => u.id === +a.slice(1)), x = M.to.find(z => !D.it.some(u => u.at === z)); if (x == null) return false; t.at = x; },
      check: (D, M) => M.to.every(x => D.it.some(t => t.at === x)) || 'The first ten is not full yet.',
      ask: (M, say) => doSay(say) + ' Tap them.',
    },
    // match 1 to 1: a line for each pair
    line: {
      of(A, B) { return A && B.lines && !A.lines ? { t: 'line', w: 4, n: B.lines } : null; },
      start(S, A) { S.cn = JSON.parse(JSON.stringify(A)); S.cn.lines = 0; },
      over(D, L) { const i = D.lines || 0, a = D.it.find(t => !t.g && t.at === i), b = D.it.find(t => t.g && t.at === i); if (!a || !b) return ['', 0]; const [x, y] = L.at(i, 0), [, y2] = L.at(i, 1); return [hit('l', x - 48, y - 48, 96, y2 - y + 96, { r: 48, l: 'Match these 2' }), 0]; },
      tap(D) { D.lines = (D.lines || 0) + 1; },
      check: (D, M) => D.lines === M.n || 'More can have a partner.',
      ask: () => 'Tap 2 to match them.',
    },
    // pairs: tap a pair to join it
    pair: {
      of(A, B) { return A && B.lay === 'pairs' && B.it.length > 1 && B.it.length <= 20 ? { t: 'pair', w: 5, n: Math.floor(B.it.length / 2) } : null; },
      start(S, A, B) { const D = JSON.parse(JSON.stringify(B)); D.it.forEach(t => { t.c = ''; }); D.pr = 0; S.cn = D; },
      over(D, L, M) { let h = ''; for (let p = D.pr; p < M.n; p++) { const [x, y] = L.at(p * 2); h += hit('q' + p, x - 54, y - 58, 108, 216, { r: 50, l: 'Make a pair' }); } return [h, 0]; },
      tap(D, a) { const p = +a.slice(1), q = D.pr, sw = (i, j) => { const x = D.it.find(t => t.at === i), y = D.it.find(t => t.at === j); if (x && y && x !== y) { x.at = j; y.at = i; } }; if (p !== q) { sw(p * 2, q * 2); sw(p * 2 + 1, q * 2 + 1); } D.it.forEach(t => { if (Math.floor(t.at / 2) === q) t.c = 'g'; }); D.pr++; },
      check: (D, M) => D.pr === M.n || 'Some have no partner yet.',
      ask: () => 'Make pairs. Tap 2 at a time.',
    },
    // one part gets its color
    part: {
      of(A, B, say, J) { if (!A || J.kind !== 'part' || A.it.length !== B.it.length || B.it.length > 20) return null; const n = B.it.filter(t => t.c && !(A.it.find(u => u.id === t.id) || {}).c).length; return n && B.it.every(t => !t.n && !t.x) ? { t: 'part', w: 3, n } : null; },
      start(S, A) { S.cn = JSON.parse(JSON.stringify(A)); },
      over(D, L) { let h = ''; D.it.forEach(t => { const [x, y] = L.at(t.at, t.g); h += hit('i' + t.id, x - 47, y - 47, 94, 94, { back: !!t.c, bare: !!t.c, r: 47, l: 'Color this one' }); }); return [h, 0]; },
      tap(D, a) { const t = D.it.find(u => u.id === +a.slice(1)); t.c = t.c ? '' : 'o'; },
      check(D, M) { const n = D.it.filter(t => t.c).length; return n === M.n || `You have ${n}.`; },
      ask: (M, say) => doSay(say) + ' Tap to color them.',
    },
    // touch each group (or row): it gets its number
    lab: {
      of(A, B) { if (!A || B.lay !== 'groups' && B.lay !== 'rows' || A.it.length !== B.it.length || A.lay !== B.lay) return null; const K = Object.keys(B.lab || {}).filter(k => !(A.lab || {})[k]).map(Number); if (K.length < 2 || K.some(k => !/^\d+$/.test(B.lab[k][0])) || B.it.some(t => { const u = A.it.find(z => z.id === t.id); return !u || u.g !== t.g; })) return null; const v = K.map(k => +B.lab[k][0]), d = v[1] - v[0]; if (d < 1 || v.some((x, i) => i && x !== v[i - 1] + d) || v[0] !== d) return null; return { t: 'lab', w: 2.5, K, v, d }; },
      start(S, A) { S.cn = JSON.parse(JSON.stringify(A)); S.cn.lab = S.cn.lab || {}; },
      over(D, L, M) { let h = ''; M.K.forEach(k => { if (D.lab[k]) return; if (D.lay === 'rows') { const [, y] = L.row(k); h += hit('k' + k, 4, y - 56, L.W - 8, 112, { l: 'Count this row' }); } else { const [x, y, w, hh] = L.F(k); h += hit('k' + k, x, y, w, hh, { r: 34, l: 'Count this group' }); } }); return [h, 0]; },
      tap(D, a, M) { D.lab[+a.slice(1)] = [M.v[M.K.filter(k => D.lab[k]).length], 'g']; },
      check: (D, M) => M.K.every(k => D.lab[k]) || 'Touch the ones with no number.',
      ask(M, say, B) { const w = B.lay === 'rows' ? 'row' : 'group'; return `Touch each ${w}. Count${M.d > 1 ? ` in ${M.d}s` : ''}.`; },
    },
  };
  // the 2 best moves of a problem: L = [weight, 0: none] for each step -> the steps that keep theirs
  const best2 = W => W.map((w, i) => [w, i]).filter(x => x[0]).sort((a, b) => b[0] - a[0] || a[1] - b[1]).slice(0, 2).map(x => x[1]);
  // a tool's own plan (st: steps with say and run(S)) as tasks: of(A, B, words, i) reads the move between two states
  function own(st, of) {
    const S = {}, Z = [], cp = x => JSON.parse(JSON.stringify(x)); st.forEach(x => { x.run(S); Z.push(cp(S)); });
    const M = st.map((x, i) => { const w = ends(x.say).replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(); let m = null; try { m = of(i ? Z[i - 1] : null, Z[i], w, i, i === st.length - 1, x.say); } catch (e) { m = null; } return m; }), K = best2(M.map(m => (m && m.w) || 0));
    st.forEach((x, i) => { const m = K.includes(i) ? M[i] : null; if (m) { x.try = m.task; const an = x.anim; if (an) x.anim = c => c.tr && c.tr.move && c.tr.done ? null : an(c); } else if (x.try === undefined) x.try = (M[i] && M[i].ask) || listAsk(x.say); });
    return st;
  }
  // the plan's steps as tasks: the 2 best moves, the lists of numbers kept for the student, the first picture with no answer on it
  function tasks(J, sc, given) {
    const C = sc.map((x, i) => { const A = i ? sc[i - 1].D : null, B = x.D; let b = null; if (i === sc.length - 1 && i) return null; Object.keys(MOVES).forEach(k => { let m = null; try { m = MOVES[k].of(A, B, ends(x.say).replace(/<[^>]+>/g, ''), J); } catch (e) { m = null; } if (m && (!b || m.w > b.w)) b = m; }); return b; });
    const keep = best2(C.map((m, i) => m && !sc[i].q ? m.w + (J.kind === 'count' && m.t === 'num' ? 1 : 0) : 0));
    return sc.map((x, i) => {
      const A = i ? sc[i - 1].D : null, B = x.D, M = keep.includes(i) ? C[i] : null;
      if (M) { const T = MOVES[M.t]; M.say = ends(x.say).replace(/<[^>]+>/g, ''); M.go1 = !A || !/\bto make\b/.test(M.say); return { move: true, ask: T.ask(M, x.say, B), start: (S, ctx) => { ctx._cm = { T, M, B }; S.cm = { t: M.t }; T.start(S, A, B, M); ctx._cn0 = ctx._cn1 = null; }, check: S => T.check(S.cn, M, J) }; }
      if (J.kind === 'bond' && i === 1) return false;
      // the tool's own question about this step's picture
      if (x.q) return { move: true, ask: x.q, hint: 'Count them again.', start: (S, ctx) => { ctx._cm = null; const D = JSON.parse(JSON.stringify(B)); D.it.forEach(t => { delete t.n; }); S.cn = D; S.cm = { t: 'still' }; ctx._cn0 = ctx._cn1 = null; }, check: () => true };
      if (x.ask) return { ask: x.ask };
      if (i === sc.length - 1 && /class="dm-a">(?:not )?equal</.test(x.say)) return { ask: slotsOf(ends(x.say).replace(/<span class="dm-a">((?:not )?equal)<\/span>/g, '[[equal|not equal:$1]]')) };
      const L = J.kind === 'seq' ? null : listAsk(x.say); if (L) return L;
      // the first step's number is on the picture already: the things with no color and no count
      if (!i) return () => { const q = new Set(((given && given()) || '').match(/\d+(?:\.\d+)?/g) || []), nw = []; const h = ends(x.say).replace(/<span class="dm-([ogp])">(\d+)<\/span>/g, (m, c, v) => { if (q.has(v)) return m; nw.push(v); return `[[${v}]]`; }); if (!nw.length) return null; const D = JSON.parse(JSON.stringify(B)); D.it.forEach(t => { delete t.n; delete t.x; }); D.box = D.lab = null; return { move: true, ask: h, start: (S, ctx) => { ctx._cm = null; S.cn = D; S.cm = { t: 'still' }; ctx._cn0 = ctx._cn1 = null; }, check: () => true }; };
      return null;
    });
  }
  const fromScenes = (J, sc, o) => { const T = tasks(J, sc, () => { const el = slideEl() || TK.probEl(); return el ? clean(el).q : ''; }); return plan(J, sc.map((x, i) => { const j = JSON.stringify(x.D); return { say: x.say, run: S => { S.cn = JSON.parse(j); }, anim: i ? c => c.tr && c.tr.move && c.tr.done && c._cm ? null : anim(c) : null, try: T[i] }; }), o); };
  // steps one after another for a tool's own picture: const st = [], go = C.goer(st, anim); go(say, S => {...})
  const goer = (st, an) => (say, run) => { st.push({ say, run: run || (() => {}), anim: st.length ? an : null }); };
  // a plan with things for the first job that fits; ok(job): the tool's own check (the set-up's numbers)
  function things(ctx, P, w, ok, o) {
    for (const J of jobs(P, o && o.set)) { if (ok && !ok(J)) continue; if (J.kind === 'ord' && o && o.set) { const N = (o.set.n || 0) + (o.set.a || 0) + (o.set.b || 0); if (N < J.n) continue; J.of = N; } const sc = scenes(J, w); if (!sc) continue; if (o && o.put) sc.forEach(x => { x.say = x.say.replace(/Put out/g, o.put); }); return fromScenes(J, sc); }
    return null;
  }
  // Show me's scene, when the tool is in Show me (true: drawn)
  function scene(ctx, G) {
    const s = ctx.s; if (!s.cn) { ctx._cn1 = null; return false; }
    if (moving(ctx)) {
      const m = ctx._cm; draw(ctx, s.cn, G, m && (L => m.T.over(s.cn, L, m.M)));
      if (m) taps(ctx, a => m.T.tap(s.cn, a, m.M)); else taps(ctx, () => false); return true;
    }
    if (!(ctx.mode === 'show' && ctx.stp && ctx.stp.demo)) { delete s.cn; delete s.cm; ctx._cn1 = null; return false; }
    draw(ctx, s.cn, G); return true;
  }
  /* the set-up with the problem's own numbers: { a, b } (b: the second number of a sum, when it is given). how 'things': a
     counters set-up. A set-up that has them already, or a problem with no job, stays as it is (null) */
  function given(J) {
    const k = J.kind;
    if (k === 'sum') return J.op === '+' ? (J.role === 'r' ? { a: J.a, b: J.b } : { a: J.role === 'b' ? J.a : J.b }) : { a: J.role === 'a' ? J.r : J.a };
    if (k === 'share') return J.role === 'w' ? { a: J.r } : { a: J.w };
    if (k === 'part' || k === 'bond') return { a: J.w }; if (k === 'one' || k === 'nb' || k === 'inv' || k === 'even' || k === 'tally' || k === 'count' || k === 'tens') return { a: J.n, hide: k === 'count' || k === 'tens' };
    if (k === 'double') return { a: J.a, b: J.a }; if (k === 'more') return { a: J.a, b: J.b };
    return null;
  }
  function load(P, c, how) {
    const J = jobs(P)[0], v = J && given(J); if (!v || v.a > 100 || (v.b || 0) + v.a > 100) return null;
    if (how === 'things') {
      const o = { k: c.k || 'counters', color: c.color, rows: c.rows };
      if (v.b != null) return +c.red === v.a && +c.yellow === v.b ? null : { k: o.k, red: v.a, yellow: v.b, rows: v.a + v.b <= 10 ? 5 : 10 };
      const n = c.red != null || c.yellow != null ? (+c.red || 0) + (+c.yellow || 0) : +c.n; if (n === v.a) return null;
      return Object.assign(o, { n: v.a, hide: v.hide || undefined, rows: v.a <= 10 ? 5 : 10 });
    }
    return v;
  }
  window.AwsajCount = { scene, given, load, jobsOf, off, jobs, read, clean, eq, end, plan, so, SP, W, upto, two, COL, SOFT, draw, anim, scenes, fromScenes, things, WORDS, goer, ordn, own, best2, taps, hit, moving, listAsk, slotsOf, doSay, ends, HALO };
})();
/* Kit tool: counters (Two-colour counters). Key and set-up keys as before: { k: 'counters', n, color: 'red' | 'yellow', rows, red, yellow }
   (+ n: "?" with answer: that many counters, "How many?" hidden until shown). n counters (1 to 100) in rows of `rows`
   (old default: n up to 5 in one row, up to 10 in rows of 5, more in rows of 10), all `color`; red / yellow (numbers) give
   two colours. The old tool put the counters on the slide as pieces; here they sit on a mat in a window (⚙ "New tools
   (beta)" off keeps the pieces). With no set-up: 10 red counters in rows of 5.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a counter = flip it red / yellow; tap the mat = add a
   counter; drag a counter to another place (off the mat = take it away); draw a ring around counters = flip them.
   Under the picture: Counters − / + (one colour), or Red − / + and Yellow − / + (two colours), and the "How many?" "?"
   when the total is hidden. Behind the gear: New counters Red | Yellow, In a row − / +, Flip them all, Put the colors
   together, Clear. Show steps: one counter (or row) lit a step with the count so far, the red first, then how many. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, int, num, NS, P2S, R2S, elC, ellipse, HELPBTN, size } = TK.util;
  // a narrow tab (the A+ deck): Red and Yellow − / + fit side by side (a slimmer number between the buttons)
  if (!document.getElementById('tk-css-counters')) {
    const st = document.createElement('style'); st.id = 'tk-css-counters';
    st.textContent = `.wyt.narrow[data-tool="counters"] .wy-sg { gap: 4px; }
.wyt.narrow[data-tool="counters"] .wy-cv { min-width: 44px; padding: 0 2px; }
.wyt[data-tool="counters"] .wy-vals.wy-stack, .wyt[data-tool="counters"] .wy-vals.wy-stack > * { align-items: flex-start; }`;
    document.head.appendChild(st);
  }
  const B = 96, X0 = 20, Y0 = 18, RR = 38, MAX = 100;
  const NC = (s, c) => s.it.filter(x => x.c === c).length;
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  // two colours: the set-up gave red / yellow, a counter was flipped, or both colours are on the mat
  const two = s => !!(s.two || (NC(s, 1) && NC(s, 2)));
  function geo(s) {
    const per = clamp(s.per, 1, 20), n = s.it.length, rows = Math.max(1, Math.ceil(Math.max(n, 1) / per));
    const W = per * B + 2 * X0, H = rows * B + 2 * Y0;
    const at = i => [X0 + (i % per) * B + B / 2, Y0 + Math.floor(i / per) * B + B / 2];
    return { per, rows, W: Math.max(W, 5 * B + 2 * X0), H, at };
  }
  function slotAt(s, G, x, y) {
    if (x < 0 || y < 0 || x > G.W || y > G.H) return -1;
    const c = clamp(Math.floor((x - X0) / B), 0, G.per - 1), r = clamp(Math.floor((y - Y0) / B), 0, G.rows - 1);
    return Math.min(r * G.per + c, s.it.length - 1);
  }
  const word = c => c === 2 ? 'yellow' : 'red';
  // Show me draws its own scenes (the kit's), a counter in the part's colour; a move on the picture goes back to the counters
  const CNT = { plain: true, pic: c => `<circle r="41" class="ct-c1"${c ? ` style="fill:${c};stroke:rgba(0,0,0,.35)"` : ''}/>` };
  const DOT = c => `<i class="wy-sh" style="--sw:${c};border-radius:50%"></i>`;
  const def = {
    // a ÷ problem's counters open Share and group (tool audit merge, Tim 11 Dec): share the total between the plates
    redirect(c, P) {
      const ex = P && P.ex; if (!ex || ex.op !== '/' || !Object.keys(c).some(k => k !== 'k' && k !== 'label')) return null;
      if (!(Number.isInteger(ex.a) && Number.isInteger(ex.b) && ex.a >= 1 && ex.a <= 120 && ex.b >= 1 && ex.b <= 20)) return null;
      return { k: 'equalgroups', total: ex.a, groups: ex.b, each: '?' };
    },
    key: 'counters', title: 'Counters', icon: '🔴', place: 'tab', kit: 'Counting', headH: 0, winId: 'p-counters',
    winW: (ctx, AW) => Math.min(AW * 0.55, Math.max(640, geo(ctx.s).W * 0.8 + 60)),
    swatches: [['#e53935', 'Red'], ['#fdd835', 'Yellow']].concat(TK.util.COLORS.filter(c => !/E53935|FDD835/i.test(c[0]))),
    demo(ctx, P) {
      const C = window.AwsajCount, s0 = ctx.start ? JSON.parse(ctx.start) : ctx.s, n = s0.it.length, r = NC(s0, 1), y = NC(s0, 2);
      return C.things(ctx, P, ['counter', 'counters'], J => J.kind === 'count' ? n === J.n : J.kind === 'groups' ? n === J.n : J.kind === 'skip' ? n && !(n % J.d) && (!J.last || J.last === n) && (J.n = n) : r + y > 0, { set: y && r ? { a: r, b: y } : { n, per: s0.per } });
    },
    // the problem's own numbers on the mat (the answer stays off it): 7 + 3 is 7 red and 3 yellow, 9 - 4 is 9, half of 8 is 8
    fromProb(c, P) { const C = window.AwsajCount; return C && C.load(P, c, 'things'); },
    init(cfg) {
      const red = num(cfg.red, NaN), yel = num(cfg.yellow, NaN), tw = Number.isFinite(red) || Number.isFinite(yel);
      const c0 = String(cfg.color || '').toLowerCase() === 'yellow' ? 2 : 1, nq = isQ(cfg.n);
      const n = tw ? clamp((int(red, 0) || 0) + (int(yel, 0) || 0), 0, MAX) : clamp(int(nq ? cfg.answer : cfg.n, 10), 0, MAX);
      const it = []; let id = 0;
      if (tw) { for (let i = 0; i < clamp(int(red, 0), 0, MAX); i++) it.push({ id: id++, c: 1 }); for (let i = 0; i < clamp(int(yel, 0), 0, MAX - it.length); i++) it.push({ id: id++, c: 2 }); }
      else for (let i = 0; i < n; i++) it.push({ id: id++, c: c0 });
      const per = clamp(int(cfg.rows, n <= 5 ? Math.max(n, 1) : n <= 10 ? 5 : 10), 1, 20);
      // hq: the total is the problem's "?" (n: "?", or hideAnswer), so the Counters stepper shows "?" until it is shown
      return { it, nid: id, per, paint: c0, two: tw, hq: !tw && (nq || !!cfg.hide), rev: {} };
    },
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.it)) s.it = []; s.nid = Math.max(s.nid || 0, ...s.it.map(x => x.id + 1), 0); },
    // the counts are the steppers under the picture; the reading is "How many?" when it is a "?" (two colours: always)
    read(ctx) {
      const s = ctx.s;
      return two(s) || (s.hq && !ctx.shown('n')) ? [{ k: 'n', label: 'How many?', val: String(s.it.length), big: true }] : [];
    },
    controls(ctx) {
      const s = ctx.s, n = s.it.length;
      const vis = two(s) ? [
        { t: 'step', k: 'r', label: window.AwsajSlide ? window.AwsajSlide.label(ctx, 'Red') : 'Red', val: NC(s, 1), min: 0, max: NC(s, 1) + (MAX - n), inc: () => this.add(ctx, 1), dec: () => this.takeC(ctx, 1) },
        { t: 'step', k: 'y', label: window.AwsajSlide ? window.AwsajSlide.label(ctx, 'Yellow') : 'Yellow', val: NC(s, 2), min: 0, max: NC(s, 2) + (MAX - n), inc: () => this.add(ctx, 2), dec: () => this.takeC(ctx, 2) },
      ] : [{ t: 'step', k: 'n', label: 'Counters', val: n, html: s.hq && !ctx.shown('n') ? '?' : String(n), min: 0, max: MAX, inc: () => this.add(ctx), dec: () => this.takeLast(ctx) }];
      return vis.concat([
        { t: 'seg', k: 'paint', label: 'New counters', val: s.paint, opt: true, opts: [[1, DOT('#e53935') + ' Red'], [2, DOT('#fdd835') + ' Yellow']], pick: v => { s.paint = +v; } },
        { t: 'step', k: 'per', label: 'In a row', val: s.per, min: 1, max: 20, opt: true, inc: () => { s.per = Math.min(20, s.per + 1); }, dec: () => { s.per = Math.max(1, s.per - 1); } },
        { t: 'btn', k: 'flipall', label: 'Flip them all', ic: 'reset', opt: true, dis: !n, why: 'There are no counters', run: () => this.flip(ctx, s.it.map(x => x.id)) },
        { t: 'btn', k: 'sort', label: 'Put the colors together', ic: 'join', opt: true, dis: !n, why: 'There are no counters', run: () => { s.it.sort((a, b) => a.c - b.c); } },
        { t: 'btn', k: 'clear', label: 'Clear', ic: 'trash', opt: true, dis: !n, why: 'There are no counters', run: () => { s.it = []; s.col = {}; } },
      ]);
    },
    // what the model shows (tools_touch_test): the counts on the steppers, how many in a row, the total once shown
    shows(ctx) {
      const s = ctx.s, n = s.it.length, out = [], hidN = (two(s) || s.hq) && !ctx.shown('n');
      if (two(s)) out.push(String(NC(s, 1)), String(NC(s, 2)));
      if (!hidN) out.push(String(n));
      if (!hidN || s.per !== n) out.push(String(s.per));
      return out;
    },
    // the number of counters is the problem's answer: the Counters stepper shows "?" (two colours: "How many?" is a "?" already)
    hideAnswer(cfg, A) {
      const n = num(cfg.n, NaN);
      if (!Number.isFinite(num(cfg.red, NaN)) && !Number.isFinite(num(cfg.yellow, NaN)) && Number.isFinite(n) && A.hit(n)) cfg.hide = true;
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one counter lit a step with the count so far (two colors: the red first, then count on the
    // yellow: "5 + 2 = 7"); more than 10: a row (or a color's part of one) a step, at most 10 steps
    steps(ctx) {
      const s = ctx.s, n = s.it.length, r = NC(s, 1), y = NC(s, 2); if (!n) return [];
      const tw = two(s) && r && y, ord = tw ? s.it.slice().sort((a, b) => a.c - b.c) : s.it.slice();
      // the parts: one counter each (up to 10), else rows (split where the color changes), merged to 10 at most
      let units = n <= 10 ? ord.map(x => [x]) : [];
      if (!units.length) ord.forEach((x, i) => { const u = units[units.length - 1]; if (u && u.length < s.per && i % s.per && u[0].c === x.c) u.push(x); else units.push([x]); });
      if (units.length > 10) { const k = Math.ceil(units.length / 10), u2 = []; for (let i = 0; i < units.length; i += k) u2.push([].concat(...units.slice(i, i + k))); units = u2; }
      let a = 0;
      return units.map((u, i) => {
        const b = a, last = i === units.length - 1, c = u[0].c, cw = tw ? (u.every(x => x.c === c) ? word(c) + ' ' : '') : '';
        a += u.length;
        const head = u.length === 1 ? (tw ? `${word(c)[0].toUpperCase() + word(c).slice(1)}: ` : '') : `${u.length} ${cw}counters. `;
        const body = u.length === 1 ? (tw && c === 2 ? `${r} + ${a - r} = ${a}` : String(a)) : b ? `${b} + ${u.length} = ${a}` : String(a);
        const end = last ? (tw ? `. ${r} red and ${y} yellow make ${n}` : `. There ${n === 1 ? 'is 1 counter' : `are ${n} counters`}`) : '';
        return { say: head + body + end, run: S => { if (tw) S.it.sort((p, q) => p.c - q.c); if (last) S.rev.n = true; }, hi: u.map(x => `[data-ctr="${x.id}"] > circle`) };
      });
    },
    note(ctx) { if (ctx.mode === 'show') return ''; const s = ctx.s, r = NC(s, 1), y = NC(s, 2); return (r && y && ctx.shown('n')) ? `<span class="w2-big">${r} red and ${y} yellow make ${r + y}</span>` : ''; },
    summary: ctx => { const s = ctx.s; return { n: s.it.length, red: NC(s, 1), yellow: NC(s, 2), per: s.per, order: s.it.map(x => x.c).join(''), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      if (window.AwsajCount.scene(ctx, CNT)) return;
      const { s, v } = ctx, G = geo(s), sel = new Set(ctx.sel && ctx.sel.ids || []);
      let g = `<rect class="w2-mat" data-mat="1" x="4" y="4" width="${G.W - 8}" height="${G.H - 8}" rx="18"/>`;
      for (let i = 0; i < G.per * G.rows; i++) { const [x, y] = G.at(i); g += `<circle class="ct-slot" data-mat="1" cx="${x}" cy="${y}" r="${RR}"/>`; }
      s.it.forEach((it, i) => {
        const [x, y] = G.at(i), cc = s.col[it.id];
        g += `<g class="ct-ctr${sel.has(it.id) ? ' sel' : ''}" data-ctr="${it.id}"><rect class="w2-hit" x="${x - B / 2 + 4}" y="${y - B / 2 + 4}" width="${B - 8}" height="${B - 8}" rx="14"/>` +
          `<circle cx="${x}" cy="${y}" r="${RR}" class="ct-c${it.c}"${cc ? ` style="fill:${cc}"` : ''}/><ellipse class="tf-shine" cx="${x - 12}" cy="${y - 14}" rx="13" ry="8" transform="rotate(-30 ${x - 12} ${y - 14})"/></g>`;
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="${s.it.length} counters">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    idx: (s, id) => s.it.findIndex(x => x.id === id),
    add(ctx, c) { const s = ctx.s; if (s.it.length >= MAX) { ctx.toast('Up to 100 counters'); return false; } s.it.push({ id: s.nid++, c: c || s.paint }); },
    takeLast(ctx) { const s = ctx.s; if (!s.it.length) { ctx.toast('There are no counters to take away'); return false; } delete s.col[s.it.pop().id]; },
    takeC(ctx, c) {
      const s = ctx.s; for (let i = s.it.length - 1; i >= 0; i--) if (s.it[i].c === c) { delete s.col[s.it[i].id]; s.it.splice(i, 1); return; }
      ctx.toast(`There are no ${word(c)} counters to take away`); return false;
    },
    take(ctx, ids) { const s = ctx.s; s.it = s.it.filter(x => !ids.includes(x.id)); ids.forEach(i => delete s.col[i]); },
    flip(ctx, ids) { const s = ctx.s; s.it.forEach(x => { if (ids.includes(x.id)) { x.c = 3 - x.c; delete s.col[x.id]; } }); s.two = true; },
    move(ctx, id, j) { const s = ctx.s, i = this.idx(s, id); if (i < 0 || i === j) return false; const [x] = s.it.splice(i, 1); s.it.splice(j, 0, x); },
    parts: '[data-ctr]',
    partLabel: (ctx, el) => { const it = ctx.s.it.find(x => x.id === +el.dataset.ctr); return it ? (it.c === 2 ? 'Yellow counter' : 'Red counter') : 'Counter'; },
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-ctr]'); return c ? 'c' + c.dataset.ctr : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const i = +id.slice(1); if (!ctx.s.it.some(x => x.id === i)) return; if (c) ctx.s.col[i] = c; else delete ctx.s.col[i]; },
    // a tap acts at once (no pop-up): a counter flips red / yellow, the mat gets one more counter
    tap(ctx, el) {
      TK.closePops(); ctx.sel = null;
      const c = el.closest && el.closest('[data-ctr]');
      if (c) { const id = +c.dataset.ctr; return ctx.act(() => this.flip(ctx, [id])); }
      if (el.closest && el.closest('[data-mat]')) return ctx.act(() => this.add(ctx));
    },
    mount(ctx) {
      const { v } = ctx;
      W1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-ctr]'); return c ? { id: +c.dataset.ctr } : null; },
        lift: (ref, on) => { const el = v.box.querySelector(`[data-ctr="${ref.id}"]`); if (el) el.classList.toggle('sel', on); },
        over: (ref, p) => { const s = ctx.s, j = slotAt(s, geo(s), p[0], p[1]); return j < 0 ? { text: 'Take it away' } : j === this.idx(s, ref.id) ? null : { text: 'Move here', go: true }; },
        drop: (ref, p) => { const s = ctx.s, j = slotAt(s, geo(s), p[0], p[1]); if (j < 0) return ctx.act(() => this.take(ctx, [ref.id])); if (j === this.idx(s, ref.id)) return ctx.draw(); ctx.act(() => this.move(ctx, ref.id, j)); },
        // a ring flips the counters in it (the one thing a ring does)
        ring: ids => { ctx.act(() => this.flip(ctx, ids)); ctx.toast(`${W2.plural(ids.length, 'counter')} flipped`); },
        inside: r => { const s = ctx.s, G = geo(s), ids = []; s.it.forEach((it, i) => { const [x, y] = G.at(i), inn = W1.inRect(r, x, y); const el = v.box.querySelector(`[data-ctr="${it.id}"]`); if (el) el.classList.toggle('sel', inn); if (inn) ids.push(it.id); }); return ids; },
        good: ids => ids.length > 0,
      });
    },
    ctrC(ctx, i) { const G = geo(ctx.s), [x, y] = G.at(clamp(i, 0, Math.max(0, ctx.s.it.length - 1))); return P2S(ctx, x, y); },
    help: [
      { demo: 'tap', say: 'Tap a counter to flip it red or yellow.', show: ctx => ({ tap: true, pts: [def.ctrC(ctx, 0)] }) },
      { demo: 'tap', say: 'Tap the mat to put one more counter on it.', show: ctx => { const G = geo(ctx.s), [x, y] = G.at(Math.min(ctx.s.it.length, G.per * G.rows - 1)); return { tap: true, pts: [P2S(ctx, x, y)] }; } },
      { demo: 'circle', say: 'Draw a ring around some counters to flip them all.', show: ctx => ({ pts: ellipse(ctx, X0 + B * 1.5, Y0 + B / 2, B * 1.7, B * 0.7) }) },
      { demo: 'drag', say: 'Drag a counter to move it. Drag it off the mat to take it away.', show: ctx => ({ pts: [def.ctrC(ctx, 0), def.ctrC(ctx, 1), def.ctrC(ctx, 2)] }) },
      { demo: 'step', say: 'Use − and + under the picture to add or take away 1 counter.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="n"][data-cd="1"]') || elC(ctx, '[data-cc="r"][data-cd="1"]')] }) },
      { demo: 'field', say: 'Tap the ? to see how many counters there are.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]')] }) },
    ],
    tips: ['Ask "How many? How do you know?" before showing the total: let students count, then tap the ?.',
      'Flip some counters to show a number in two parts: 5 is 3 red and 2 yellow.',
      'Line them up in rows of 5 or 10 (In a row, in the gear) so students see 5 and 10 without counting one by one.',
      'Ring a group to flip it in one move.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s), [x, y] = G.at(0); return R2S(ctx, x - B / 2, y - B / 2, B, B); }, say: 'Tap a counter to flip it red or yellow.', side: 'right' },
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, X0, Y0, Math.min(G.per, 3) * B, B); }, say: 'Fast way: draw a ring around counters to flip them all.', side: 'below' },
      HELPBTN],
    geo, NC,
  };
  (TK.again || (d => { (TK.againQ = TK.againQ || []).push(d); }))(def);      // a problem no plan reads, read once more as the sum it asks for (pvchart.js)
  TK.define(def);
})();