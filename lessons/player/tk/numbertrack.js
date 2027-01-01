/* Kit tool: numbertrack (Number track). Key and set-up keys as before: { k: 'numbertrack', from, to, hide: [values], marker, marks: [v] }.
   Squares from..to (from > to counts back; up to 120 squares), hidden squares show "?", the marker on `marker` (or marks[0]).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a "?" = show it (tap it again = hide it); tap a number =
   the marker hops there (or hide it / ring it, as the gear's "Tap a number to" says); drag the marker along (its hops are
   drawn under the track and counted in the note). Under the picture: Marker − / + (1 less, 1 more). Behind the gear: Tap a
   number to Hop there | Hide it | Ring it, Count hops from the marker, Track starts at − / +, Track ends at − / +, Show
   every number. An answer on the track is a "?" there until Show answer. Show steps: hop from the marker to the hidden number, one square lit a step, then each other hidden number. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2; if (!TK || !W1 || !W2) return;
  const { clamp, int, num, NS, P2S, R2S, elC, HELPBTN, pt, size, fmt } = TK.util;
  // the squares are S tall and SW wide (wider, up to 1.25 S, when that fills a wide room: Tim, 4 Dec), the marker above the
  // top row (TOP), the hops under a row (BOT), RG between rows
  const S = 86, X0 = 8, TOP = 60, BOT = 44, RG = 84;
  // squares to a row: one row up to 12, else rows of 10; drawn in rows of 10, half the track or 5 when that makes it much bigger in its
  // room (a narrow tab), kept on the state out of its JSON (s._per, not enumerable)
  const per0 = n => n <= 12 ? n : 10;
  function geo(s, per, sw) {
    const n = Math.abs(s.z - s.a) + 1; per = Math.min(n, per || s._per || per0(n));
    const SW = sw || s._sw || S, rows = Math.ceil(n / per), T0 = s.J ? 104 : TOP, G0 = s.J ? 112 : RG, RH = S + G0;
    const W = Math.max(per, 5) * SW + 2 * X0, H = T0 + rows * S + (rows - 1) * G0 + (s.J ? 12 : BOT);
    const ox = (W - per * SW) / 2;
    const at = v => { const k = (v - s.a) * s.dir; return [ox + (k % per) * SW, T0 + Math.floor(k / per) * RH, Math.floor(k / per)]; };
    return { n, per, rows, RH, W, H, at, SW };
  }
  const val = (s, k) => s.a + s.dir * k;
  const inT = (s, v) => v >= Math.min(s.a, s.z) && v <= Math.max(s.a, s.z);
  /* ---------------- Show me (22 Dec): the track works through the problem on screen (its words and numbers: AwsajNL, numberline.js).
     Kinds: hop (1 more, 1 less, add, subtract, count on, count back, what comes next)   fill (the missing numbers)
     skip (equal hops, a pattern in 2s, 5s, 10s)   count (how many: the last number we say)   find (a number on the track)
     place (draw arrows to show 25, 29 and 30)   slip (3, 4, 6, 7: the number that was missed)   also: 16 comes after 15 and before 17,
     "says the arrow is on 45", 2 + 2 + 2, counts up to 30
     dist (how many hops from one number to another)   big (which is greater). No plan when the track cannot answer. */
  const Y = '#f5c84c', O = '#e07a1f', B = '#1857b8';
  function think(C, P) {
    const NL = window.AwsajNL, Q = NL && NL.problem(); if (!Q) return null; const { near, numsOf } = NL, W = Q.words, A = Q.A, S = def.init(C), it = Number.isInteger, g = P.grade || '';
    const wn = numsOf(W), hit = v => A.some(x => near(x, v)), first = A[0], last = A[A.length - 1], has = (l, v) => l.some(x => near(x, v)); if (A.some(x => Math.abs(x) > 2000) || !A.every(it) && !sum1()) return null;
    { const M = more(); if (M) return M; }
    if (/\bround|nearest|closer|wrong|mistake/i.test(W)) return null;
    // the kinds of the words themselves (each checked with the lesson's answer)
    function more() {
      const An = String(Q.ans || ''), V = NL.wordNums ? NL.wordNums(W) : W, lo = Math.min(S.a, S.z), hi = Math.max(S.a, S.z), full = { k: C.k || 'numbertrack', from: S.a, to: S.z }, P2 = (kind, o, c) => Object.assign({}, full, c, { _p: Object.assign({ kind, words: W.slice(0, 160) }, o) }); let m;
      if ((m = /(\d+) comes after □ and before □/i.exec(V)) && hit(+m[1] - 1) && hit(+m[1] + 1)) { const c = +m[1]; return P2('both', { a: c, cb: 1 }, { hide: [c - 1, c + 1], marker: c, from: Math.max(0, Math.min(lo, c - 1)), to: Math.max(hi, c + 1) }); }
      if (/says the arrow is on (\d+)/i.test(V) && S.dir > 0 && hi - lo <= 12) { const c = +/says the arrow is on (\d+)/i.exec(V)[1], z = [...An.matchAll(/arrow is on (\d+)/gi)].map(x => +x[1]).pop(), y = /^\W*(yes|no|true|false)\b/i.exec(An); if (z > lo && z <= hi && z !== c && (!y || /no|false/i.test(y[1]))) return P2('hop', { a: lo, b: z, d: z - lo, read: 1, not: c, w: y ? y[1] : '' }, { hide: [z], marker: lo }); }
      if (/^\W*draw (?:an )?arrows? to show /i.test(V) && S.dir > 0 && hi - lo <= 12) { const l = numsOf(V.replace(/\. .*$/, '')); if (l.length && l.length <= 3 && l.every(v => it(v) && v > lo && v <= hi) && l.every((v, i) => !i || v > l[i - 1])) { const t = Math.floor(l[0] / 10) * 10; return P2('place', { a: lo, l, bt: /is between (?:the tens )?□ and □/i.test(V) && l.length === 1 && hit(t) && hit(t + 10) ? t : null }, { marker: lo }); } }
      if ((m = /counts? on from (\d+):? [“"]?((?:\d+, )+\d+)/i.exec(V)) && /^\W*(false|no)\b/i.test(An)) { const l = numsOf(m[2]), i = l.findIndex((v, k) => k && v !== l[k - 1] + 1); if (i > 0 && l[i] === l[i - 1] + 2 && hit(l[i] - 1) && l.slice(i).every((v, k, q) => !k || v === q[k - 1] + 1)) { const L = []; for (let v = l[0]; v <= l[l.length - 1]; v++) L.push({ v, q: v === l[i] - 1 }); if (L.length <= 12) return P2('fill', { L, st: 1, slip: /^\W*(\w+)/.exec(An)[1] }, { from: Math.min(lo, L[0].v), to: Math.max(hi, L[L.length - 1].v), hide: [l[i] - 1] }); } }
      if ((m = /(?<![\d+−×÷] ?)(\d+)((?: \+ \1(?!\d)){2,}) = □/.exec(V)) && (hit(+m[1] * m[2].split('+').length) || !A.length)) { const b = +m[1], n = m[2].split('+').length, R = b * n; if (b > 1 && R <= 12) return P2('skip', { L: Array.from({ length: n + 1 }, (_, i) => ({ v: i * b, q: i === n })), st: b, s: b, n, rep: m[1] + m[2] }, { from: 0, to: Math.max(R, 10), hide: [R] }); }
      if (/count the \w+/i.test(W) && A.length && !wn.length && C.marker != null && +C.marker === first && first > 20 && first <= 30 && lo === 1) return P2('count', { a: 1, b: first }, { from: 1, to: first });
      return null;
    }
    // the track: the set-up's own when these numbers are on it, cut to at most 12 squares when they fit
    const track = (need, back) => { const lo = Math.min(...need), hi = Math.max(...need), sl = Math.min(S.a, S.z), sh = Math.max(S.a, S.z), n = sh - sl + 1; if (hi - lo > 29) return null;
      if (lo >= sl && hi <= sh && hi - lo > 11 && n > 20 && Math.ceil(hi / 10) * 10 < sh) return { from: lo >= 1 && lo <= 10 ? 1 : Math.floor(lo / 10) * 10, to: Math.ceil(hi / 10) * 10 };
      if (lo >= sl && hi <= sh && (n <= 12 || hi - lo > 11)) return { from: S.a, to: S.z }; let a = lo > 10 || lo < 0 ? (hi - Math.floor(lo / 10) * 10 <= 10 && lo > 0 ? Math.floor(lo / 10) * 10 : Math.max(lo < 0 ? -1e9 : 0, lo - 1)) : hi <= 10 ? (lo === 0 ? 0 : 1) : Math.max(lo - 1, 0), z = Math.max(hi, a + 9); if (hi - lo > 11) { a = lo; z = hi; } else if (z - a > 11) { a = hi - 11 > 0 ? hi - 11 : lo; z = hi; }
      return back ? { from: z, to: a } : { from: a, to: z }; };
    const mk = (kind, need, o, hide, marker) => { if (kind === 'fill' && !(o.L || []).some(x => x.q)) { if (!(hide && hide.length)) return null; o = Object.assign({}, o, { L: (o.L || []).map(x => Object.assign({}, x, { q: hide.includes(x.v) })) }); if (!o.L.some(x => x.q)) return null; } const t = track(need, o.back); if (!t) return null; const c = Object.assign({ k: C.k || 'numbertrack' }, t); if (hide && hide.length) c.hide = hide; if (marker != null) c.marker = marker; c._p = Object.assign({ kind, words: W.slice(0, 160) }, o); return c; };
    const hop = (a, b, d, o) => it(a) && it(b) && d === Math.abs(b - a) && d >= 1 && d <= 12 ? mk('hop', [a, b], Object.assign({ a, b, d }, o), [b], a) : null;
    function sum1() { return false; }
    const yn = /true or false|circle true|right\?|yes or no|\bcorrect\b/i.test(W);
    // N more / less than
    for (const m of W.matchAll(/(\d+) (more|less|fewer) than (−?\d+)/gi)) { const n = +m[1], b = +m[3].replace('−', '-'), v = /more/i.test(m[2]) ? b + n : b - n; if (hit(v) || yn && n === 1) { const x = hop(b, v, n, { more: /more/i.test(m[2]) ? 'more' : 'less' }); if (x) return x; } }
    for (const m of W.matchAll(/(more|less) (?:and 1 less )?than (−?\d+)/gi)) { const b = +m[2], v = /^more/i.test(m[1]) || /1 more and/i.test(W) ? b + 1 : b - 1; if (/\b1 (more|less)/i.test(W) && hit(v)) { const x = hop(b, v, 1, { more: v > b ? 'more' : 'less' }); if (x) return x; } }
    { const m = /1 (more|less) than (?:□|my number|\w+['’]s number)? ?is (\d+)/i.exec(W); if (m) { const r = +m[2], v = /more/i.test(m[1]) ? r - 1 : r + 1; if (hit(v)) { const x = hop(r, v, 1, { inv: `1 ${m[1].toLowerCase()} than ? is ${r}`, chk: `1 ${m[1].toLowerCase()} than ${v} is ${r}` }); if (x) return x; } } }
    { const m = /between (\d+) and (\d+)/i.exec(W); if (m && +m[2] - +m[1] === 2 && hit(+m[1] + 1)) return hop(+m[1], +m[1] + 1, 1, { ab: 'after' }); }
    // 1 more and 1 less
    if (/1 more/i.test(W) && /1 less/i.test(W) && !yn && !/what is|number\?/i.test(W.replace(/what is 1 more and 1 less/i, '')) || S.mk != null && hit(S.mk + 1) && hit(S.mk - 1) && A.length === 2 && /table|after □? ?and before|1 more|complete|fill/i.test(W)) { const c = S.mk != null ? S.mk : wn.find(x => hit(x + 1) && hit(x - 1)); if (c != null && hit(c + 1) && hit(c - 1)) return mk('both', [c - 1, c + 1], { a: c }, [c - 1, c + 1], c); }
    // first 5, now 8: how many were added (or taken away)
    { const t = wn.filter(it); if (/\bnow\b/i.test(W) && /first/i.test(W) && t.length >= 2 && !/then|and \d+ more|more get/i.test(W)) { const [a, b] = t; if (a !== b && hit(Math.abs(a - b)) && Math.abs(a - b) <= 10) return mk('dist', [a, b], { a, b, d: Math.abs(b - a), add: b > a ? 'added' : 'taken away' }, [], a); } }
    // move 3 squares to the right
    { const m = [...W.matchAll(/(\d+) squares? (?:to the )?(right|left|forwards?|backwards?)/gi)]; if (m.length === 1 && S.mk != null && !/how many|which|turn|\bup\b/i.test(W)) { const d = +m[0][1], v = S.mk + (/right|forwards?/i.test(m[0][2]) ? d : -d); if (S.hid.includes(v) || has(A, v)) { const x = hop(S.mk, v, d, { mv: `${d} square${d > 1 ? 's' : ''} ${m[0][2].toLowerCase()}` }); if (x) return x; } } }
    // count in 2s, 3s, 5s with the missing numbers on the track
    { const m = /in (\d+)s\b/i.exec(W), s = m ? +m[1] : 0, q = S.hid.filter(hit); if (s > 1 && S.hid.length && q.length === S.hid.length && S.dir > 0) { const lo = Math.min(...S.hid, S.a), a = S.hid.every(v => (v - S.a) % s === 0) ? S.a : null; if (a != null && S.z - a <= 24) { const L = []; for (let v = a; v <= Math.max(...q, Math.min(S.z, Math.max(...q) + s)); v += s) L.push({ v, q: q.includes(v) }); void lo; return mk('skip', L.map(x => x.v), { L, st: s, s, pat: 1 }, q); } } if (s > 1) { const p = NL.patterns(W); if (!p.length && !NL.sums(W).length && !/((−?\d+, )+−?\d+)/.test(W)) return null; } }
    // number patterns
    for (const p of NL.patterns(W)) { const v = p.L.map(x => x.v), q = p.L.filter(x => x.q).map(x => x.v); if (!q.length || !q.every(hit) || !v.every(it) || v.length > 12) continue; const st = p.st, n = Math.abs(v[v.length - 1] - v[0]);
      if (Math.abs(st) === 1) return mk('fill', v, { L: p.L, st, back: st < 0 }, q); if (n <= 24) return mk('skip', v, { L: p.L, st, s: Math.abs(st), pat: 1, back: st < 0 }, q); return null; }
    { const m = /((?:−?\d+, )+−?\d+)(?:,| \.\.\.)*(?=[^\d]*$)/.exec(W), l = m && numsOf(m[1]), st = l && l.length > 1 ? l[1] - l[0] : 0; if (st && !yn && A.length === 1 && l.every((x, i) => !i || x - l[i - 1] === st) && last === l[l.length - 1] + st && l.concat(last).every(it) && !/how many/i.test(W)) { const L = l.map(v => ({ v })).concat({ v: last, q: true }); if (Math.abs(st) === 1) return mk('fill', L.map(x => x.v), { L, st, back: st < 0 }, [last]); if (Math.abs(last - l[0]) <= 24) return mk('skip', L.map(x => x.v), { L, st, s: Math.abs(st), pat: 1, back: st < 0 }, [last]); } }
    // sums
    for (const E of NL.sums(W)) { if (!E.v.every(it) || !it(E.res) || E.bad || !(hit(E.val))) continue; const [a, b] = E.v, o = E.op[0];
      if (E.v.length === 2 && o === '+') { const x = E.miss >= 0 ? (() => { const k = E.v[1 - E.miss]; return Math.abs(E.res - k) <= 12 ? mk('dist', [k, E.res], { a: k, b: E.res, d: E.val, E: [E.s[0], '+', E.s[1], E.miss, E.res] }, [], k) : null; })() : hop(a, a + b, b, { E: [a, '+', b, -1, a + b] }); if (x) return x; }
      if (E.v.length === 2 && o === '−' && E.miss < 0) { const x = hop(a, a - b, b, { E: [a, '−', b, -1, a - b] }); if (x) return x; if (a > b && a - b <= 12) return mk('dist', [b, a], { a: b, b: a, d: a - b, E: [a, '−', b, -1, a - b] }, [], b); }
      if (o === '×' && E.miss < 0 && E.res <= 30 && E.res > 0 && a <= 12) return mk('skip', [0, E.res], { L: Array.from({ length: a + 1 }, (_, i) => ({ v: i * b, q: i === a })), st: b, s: b, n: a, E: [a, '×', b, -1, a * b] }, [E.res]); }
    const m0 = S.mk, near1 = /more|less|after|before|next|taken|takes|away|gets? on|get off|warmer|colder|count(s|ing)? (on|back|forwards?|backwards?)|forwards?|backwards?|eats|gives|lost|flew|hops?|jumps?/i.test(W);
    { const m = /start(?:s)? (?:at|from) (\d+)\b.{0,8}\bcount (on|back) (\d+)/i.exec(W); if (m) { const a = +m[1], b = +m[3], v = /on/i.test(m[2]) ? a + b : a - b; if (hit(v)) { const x = hop(a, v, b, {}); if (x) return x; } } }
    { const m = /\b(after|before) (\d+)\b/i.exec(W); if (!m && /next/i.test(W) && wn.length === 1 && A.length === 1 && first === wn[0] + 1) return hop(wn[0], first, 1, { ab: 'after' }); if (m && (!yn || A.length < 3 && hit(+m[2] + (/after/i.test(m[1]) ? 1 : -1)))) { const a = +m[2], v = /after/i.test(m[1]) ? a + 1 : a - 1; if (A.length <= (yn ? 2 : 1) && hit(v)) return hop(a, v, 1, { ab: m[1].toLowerCase() }); } }
    { const t = wn.filter(it), dn = /colder|taken|away|less|fewer|left|eats|flew|get off|lost|gives|cross|\bfold|\bdown\b/i.test(W), up = /warmer|more|then|gets? on|another|and 1/i.test(W);
      if ((t.length === 2 || t.length === 3 && t[1] === 1 && t[2] === 1) && A.length >= 1 && (dn || up) && !yn && !/how many more|how many (did|were)|greater|fewer than|more than|\bor\b|draw/i.test(W)) { const [a, b] = t; if (dn && a > b && hit(a - b)) { const x = hop(a, a - b, b, {}); if (x) return x; } if (up && !dn && hit(a + b)) { const x = hop(a, a + b, b, {}); if (x) return x; } } }
    if (m0 != null && !yn && !/how many (more|fewer|did|were)|make|\bor\b/i.test(W)) for (const d of wn) if (d >= 1 && d <= 10 && d !== m0) { const v = /away|\bX on|cross|\bleft\b|\bdown\b|fewer|less/i.test(W) ? m0 - d : /more|add|another/i.test(W) ? m0 + d : null; if (v != null && last === v && (A.length < 3)) { const x = hop(m0, v, d, { pic: 1 }); if (x) return x; } }
    { const m = /(?:start at|count(?:ing)? (?:on )?from|^|\. )\s*(\d+)\b/i.exec(W); if (/count on|keep counting/i.test(W) && wn.length === 1 && A.length >= 1 && first > wn[0] && first - wn[0] <= 10 && /how many/i.test(W)) return hop(wn[0], first, first - wn[0], {}); void m; }
    const h = S.hid.filter(v => v >= Math.min(S.a, S.z) && v <= Math.max(S.a, S.z)), v1 = h.length === 1 && hit(h[0]) ? h[0] : null;
    if (m0 != null && v1 != null && v1 !== m0 && Math.abs(v1 - m0) === 1 && near1 && !yn && /1|one|next|after|before/i.test(W + (P.text || '')) && A.length <= 3 && (has(wn, m0) || !wn.length || wn.length === 1 && wn[0] === 1)) return hop(m0, v1, 1, { more: v1 > m0 ? 'more' : 'less', pic: !has(wn, m0) });
    // how far
    { const m = /how many (?:jumps|hops|steps|intervals|spaces|marks).{0,12}from (\d+) to (\d+)|intervals from (\d+) to (\d+)/i.exec(W); if (m) { const a = +(m[1] || m[3]), b = +(m[2] || m[4]); if (hit(Math.abs(b - a)) && Math.abs(b - a) <= 12) return mk('dist', [a, b], { a, b, d: Math.abs(b - a) }, [], a); } }
    if (/square|token|counter moves/i.test(W) && A.length >= 1 && m0 != null && h.length === 1 && near(first, Math.abs(h[0] - m0)) && !/turn|which way|direction\?|draw/i.test(W) && first >= 1) return mk('dist', [m0, h[0]], { a: m0, b: h[0], d: first, sq: 1 }, [], m0);
    // the missing numbers on a track
    const inA = h.filter(hit);
    // the set-up hides a number the problem's own track shows ("3 2 1 _ _ −2" hid the 1): only the answers stay hidden
    if (inA.length && inA.length < h.length && inA.length === A.length) { const el = TK.probEl(), shown = el ? [...el.querySelectorAll('svg text')].map(t => +t.textContent.trim().replace('−', '-')) : []; if (h.every(v => hit(v) || shown.includes(v))) h.splice(0, h.length, ...inA); }
    const trackW = /track|missing|complete|fill|write the numbers|in order|count (on|back|for|up)|count|next|gaps|hidden|different/i.test(W);
    if (h.length && inA.length === h.length && h.length <= 10 && trackW && !yn && !/\bmoves?\b|vert|shells|which way|circle the (greater|smaller)|how many/i.test(W) && (h.length < 4 || Math.abs(S.z - S.a) <= 19)) { let L = []; for (let k = 0; k <= Math.abs(S.z - S.a); k++) { const v = S.a + S.dir * k; L.push({ v, q: h.includes(v) }); } if (L.length > 12) { const i = L.findIndex(x => x.q), j = L.length - 1 - L.slice().reverse().findIndex(x => x.q); if (j - i > 9 && L.length > 20) return null; if (j - i <= 9) { const f = Math.max(0, i - 2); L = L.slice(f, Math.max(j + 2, f + 10)); } }
      if (/back/i.test(W) && S.dir > 0) L.reverse(); const d1 = L.length > 1 ? L[1].v - L[0].v : 1; if (L.some(x => !x.q) || A.length === L.length) return mk('fill', L.map(x => x.v), { L, st: d1, back: d1 < 0 }, h); }
    if (!h.length && trackW && !yn && A.length >= 1 && A.length <= 6 && A.every(v => it(v) && v >= Math.min(S.a, S.z) && v <= Math.max(S.a, S.z)) && A.every((v, i) => !i || Math.abs(v - A[i - 1]) === 1 && Math.sign(v - A[i - 1]) === Math.sign(A[1] - A[0])) && Math.abs(S.z - S.a) <= 19 && !/how many/i.test(W) && A.length >= 2) { const L = []; for (let k = 0; k <= Math.abs(S.z - S.a); k++) { const v = S.a + S.dir * k; L.push({ v, q: hit(v) && !(wn.includes(v) && A.length > 1) }); } if (L.some(x => !x.q) && Math.sign(A[1] - A[0]) === S.dir) return mk('fill', L.map(x => x.v), { L, st: S.dir, back: S.dir < 0 }, A.slice()); }
    // a number to find; the number at the arrow
    { const m = /(?:circle|find|point to|show) the (?:number )?(\d+)\b(?! ?(?:more|less|cm|and))/i.exec(W); if (m && (hit(+m[1]) || !A.length) && +m[1] <= 100) { const v = +m[1], lo = Math.min(S.a, S.z), hi = Math.max(S.a, S.z); if (v >= lo && v <= hi) { const f = Math.max(lo, v > 12 ? Math.floor((v - 1) / 10) * 10 : lo); return mk('find', [f, v], { a: f === v ? lo : f, b: v }); } } }
    if (/number is the arrow (on|pointing)|arrow points? to|what number is the arrow/i.test(W) && A.length === 1 && it(first) && first >= Math.min(S.a, S.z) && first <= Math.max(S.a, S.z) && first - Math.min(S.a, S.z) <= 12 && first > Math.min(S.a, S.z)) return mk('hop', [S.a, first], { a: Math.min(S.a, S.z), b: first, d: first - Math.min(S.a, S.z), read: 1 }, [first], Math.min(S.a, S.z));
    // how many: the last number we say
    if ((/how many|count (the|and|each|them)|count\.|total/i.test(W)) && !/how many (more|fewer|less|did|were|left|jumps|groups|sides|days|times|numbers)|draw|\bgroups?\b|\blegs|half|share|each\b.*each/i.test(W) && it(first) && first >= 2 && first <= 20 && (A.length === 1 || near(first, m0)) && (/^(PK|K)$/.test(g) || m0 === first || /count the/i.test(W)) && wn.length <= 1 && !/\d+ (and|more)/.test(W) && !yn && (m0 == null || m0 === first || !wn.length && /count (the|all|each)/i.test(W))) return mk('count', [1, first], { a: 1, b: first });
    // which is greater
    // two answer boxes with nothing between them ("Circle the smaller number. 14 11" reads as 1411)
    { const m = /^(?:circle the|which is) (greater|bigger|smaller)(?: number)?[.?](?: circle\.)? ?(\d{2}|\d{4})$/i.exec(W.trim()), k = m && m[2].length / 2, p = m && [+m[2].slice(0, k), +m[2].slice(k)]; if (m && p[0] !== p[1] && p.every(v => v >= Math.min(S.a, S.z) && v <= Math.max(S.a, S.z)) && p.includes(+C.marker)) { const up = !/smaller/i.test(m[1]), v = up ? Math.max(...p) : Math.min(...p); return mk('big', p, { a: Math.min(...p), b: Math.max(...p), up, w: v }); } }
    if (/greater|more|bigger|most|less|smaller|fewer/i.test(W) && wn.length === 2 && wn.every(it) && wn[0] !== wn[1] && A.length === 1 && !yn && !/how many|than/i.test(W)) { const up = /greater|more|bigger|most/i.test(W), v = up ? Math.max(...wn) : Math.min(...wn); if (first === v) return mk('big', wn, { a: Math.min(...wn), b: Math.max(...wn), up, w: v }); }
    return null;
  }
  /* Try it: the student hops the marker: a tap on the square to land on (each hop its own arrow, with its size). The wrong square
     is allowed: Check says what the hop was. The last step is a box on the card (tk.js). */
  function hopOf(rows, i) {
    const V = rows[i].V, P = i ? rows[i - 1].V : null; if (!P || !V.J || i === rows.length - 1) return undefined;
    const pj = P.J || [], nw = V.J.slice(pj.length), n = nw.length; if (!n || n > 9 || pj.some((h, k) => h[0] !== V.J[k][0] || h[1] !== V.J[k][1])) return undefined;
    const st = nw[0][0], d = nw[0][1] - st; if (nw.some((h, k) => h[1] - h[0] !== d || k && h[0] !== nw[k - 1][1])) return undefined;
    const to = nw.map(h => h[1]), sz = Math.abs(d), on = d > 0 ? 'on' : 'back', all = pj.length + n, w = k => `${k} hop${k === 1 ? '' : 's'}`;
    const ask = sz === 1 ? pj.length ? `Now jump ${on} until you have ${w(all)}. Tap each square.` : n === 1 ? `${/That is/.test(rows[i].say) ? `Jump ${on} 1.` : rows[i].say} Tap the square.` : `Jump ${on} 1 at a time. Make ${w(n)}. Tap each square.` : pj.length ? `Jump ${on} ${sz} each time. Make ${w(all)} in all. Tap the squares.` : `Jump ${on} ${sz}. Tap the square.`;
    return { move: true, ask, start: S => { S.J = pj.slice(); S.col = Object.assign({}, P.col || V.col); S.blue = []; S.rev = {}; (P.w || []).forEach(v => { S.rev['q' + v] = true; }); S.T = { m: 'hop', st, to, d, h: [], n0: pj.length, c: nw[0][3], t: nw[0][2] }; S.m0 = S.mk = st; },
      check: S => { const T = S.T, h = T.h; if (!h.length) return 'Tap a square to jump.'; const b = h.findIndex((v, k) => v - (k ? h[k - 1] : st) !== d); if (b >= 0) { const g = h[b] - (b ? h[b - 1] : st); return g * d < 0 ? `That jump goes ${g > 0 ? 'on' : 'back'}. Jump ${on}.` : `One jump is ${Math.abs(g)}. Make each jump ${sz}.`; } return h.length === n ? true : `You made ${w(h.length + T.n0)}.`; } };
  }
  function drawHop(ctx, def) {
    const s = ctx.s, T = s.T, c = T.c || O, at = T.h.length ? T.h[T.h.length - 1] : T.st, J0 = s.J; let p = T.st;
    s.J = J0.concat(T.h.map((v, k) => { const l = Math.abs(v - p) > 1 || /^[+−]/.test(T.t || '') ? (v > p ? '+' : '−') + Math.abs(v - p) : T.t ? String(T.n0 + k + 1) : '', q = [p, v, l, c]; p = v; return q; }));
    def.fit(ctx); const G = geo(s); const T1 = s.T, m1 = s.mk; s.T = null; s.mk = null; try { def.draw(ctx); } finally { s.T = T1; s.J = J0; s.mk = m1; }
    const svg = ctx.svg(), H2 = G.H + 58; svg.setAttribute('viewBox', `0 0 ${G.W} ${H2}`); size(ctx, G.W, H2); const k = Math.max(G.W / Math.max(60, ctx.room().w), H2 / Math.max(60, ctx.room().h)); let g = '';
    for (let i = 0; i < G.n; i++) { const x = val(s, i); if (x === at) continue; const [bx, by] = G.at(x), ah = (x - at) * T.d > 0, far = Math.abs(x - at) > Math.max(3, 2 * Math.abs(T.d)); g += `<g data-hand="v${x}" role="button" tabindex="0" aria-label="Jump to square ${i + 1}" style="cursor:pointer;outline:none;touch-action:manipulation"><rect x="${bx}" y="${by - (S < 48 * k ? (48 * k - S) / 2 : 0)}" width="${G.SW}" height="${Math.max(S, 48 * k)}" fill="transparent"/>${ah && !far ? `<rect x="${bx + 6}" y="${by + 6}" width="${G.SW - 12}" height="${S - 12}" rx="10" fill="none" stroke="#1857b8" stroke-width="4" stroke-dasharray="9 6"/>` : ''}</g>`; }
    const [mx, my] = G.at(at), cx = mx + G.SW / 2, cy = my + S - 1; g += `<g class="nt-mk" pointer-events="none"><path d="M${cx} ${cy} l-13 20 h26 z"/><circle cx="${cx}" cy="${cy + 30}" r="12"/></g>`;
    if (T.h.length) g += window.AwsajArr.backBtn(G.at(at)[0] < G.W * 0.5 ? G.W - 30 * k : 30 * k, H2 - 30 * k, k);
    svg.setAttribute('data-try', 'hop'); svg.insertAdjacentHTML('beforeend', g);
    window.AwsajArr.touch(ctx, id => ctx.act(() => { const t = ctx.s.T; if (id === 'back') t.h.pop(); else t.h.push(+id.slice(1)); }));
  }
  const UNIT = n => `${n} hop${n === 1 ? '' : 's'}`;
  function demo(ctx) {
    const T = ctx.loaded && ctx.loaded._p, esc = TK.util.esc; if (!T) return null; const S0 = JSON.parse(ctx.start), y = x => `<span class="dm-y">${esc(fmt(x))}</span>`, a_ = x => `<span class="dm-a">${esc(typeof x === 'number' ? fmt(x) : x)}</span>`, o = x => `<span class="dm-o">${esc(typeof x === 'number' ? fmt(x) : x)}</span>`, b = x => `<b>${esc(typeof x === 'number' ? fmt(x) : x)}</b>`;
    const rows = [], add = (say, V) => rows.push({ say, V }), fin = (say, why, echo, V) => rows.push({ say: say + TK.EQ.end(why, echo), V }); let eq = null, hint = '';
    if (T.E) T.E = T.E.map((x, i) => i !== 3 && typeof x === 'number' && x < 0 ? fmt(x) : x);      // −3, not -3
    if (T.E) { const [p, op, q, miss, r] = T.E, k = miss >= 0 ? T.d : r; eq = done => (miss === 0 ? TK.EQ.a(k, done) : TK.EQ.g(p)) + TK.EQ.op(op) + (miss === 1 ? TK.EQ.a(k, done) : TK.EQ.g(q)) + '<span class="eq-op">=</span>' + (miss >= 0 ? TK.EQ.g(r) : TK.EQ.a(r, done)); }
    const ones = (a, c, lab) => { const l = [], d = Math.sign(c - a); for (let i = 0; i < Math.abs(c - a); i++) l.push([a + d * i, a + d * (i + 1), lab ? String(i + 1) : '', O]); return l; };
    if (T.kind === 'hop') {
      const up = T.b > T.a, on = up ? 'on' : 'back', J = ones(T.a, T.b, T.d > 1), J1 = ones(T.a, T.b), e = T.E ? `${T.E[0]} ${T.E[1]} ${T.E[2]}` : null, sg = up ? '+' : '−';
      add(T.inv ? `${T.inv}. Go the other way. Start at ${y(T.a)}.` : T.mv ? `Start at ${y(T.a)}. Move ${T.mv}.` : T.read ? `Start at ${y(T.a)}. Count on to the arrow.` : T.pic ? `There are ${y(T.a)}. Start at ${fmt(T.a)}.` : `Start at ${y(T.a)}.`, { mk: T.a, col: { [T.a]: Y } });
      if (T.d === 1) add(T.more ? `1 ${T.more} means jump ${on} 1.` : T.ab ? `${T.ab === 'after' ? 'After' : 'Before'} means jump ${on} 1.` : `Jump ${on} 1.`, { J: [[T.a, T.b, sg + '1', O]], col: { [T.a]: Y } });
      else { add(`Jump ${on} 1. That is 1 jump.`, { J: J.slice(0, 1), col: { [T.a]: Y } }); add(T.read ? `Keep jumping to the arrow: ${o(UNIT(T.d))}.` : `Jump ${on} ${o(T.d)}. Count the jumps.`, { J, col: { [T.a]: Y } }); }
      const res = T.inv ? `${T.chk.replace(/than (\d+)/, (m, x) => 'than ' + b(+x))}.` : T.d === 1 && T.more ? `1 ${T.more} than ${fmt(T.a)} is ${b(T.b)}.` : T.d === 1 && T.ab ? `${b(T.b)} comes ${T.ab} ${fmt(T.a)}.` : T.read ? `The arrow is on ${b(T.b)}.` : e ? `${e} = ${b(T.b)}.` : `Start at ${fmt(T.a)}. Jump ${on} ${T.d}. Land on ${b(T.b)}.`;
      fin(`We land on ${a_(T.b)}.` + (e ? ` So ${e} = ${a_(T.b)}.` : T.read ? ` The arrow is on ${a_(T.b)}${T.not ? `, not ${T.not}` : ''}.${T.w ? ` The answer is ${a_(T.w)}.` : ''}` : ''), T.read ? `${fmt(T.b)} is ${UNIT(T.d)} after ${fmt(T.a)}.` : up ? 'Jumping on makes the number greater.' : 'Jumping back makes the number less.', res, { J: T.d === 1 ? [[T.a, T.b, sg + '1', O]] : J, col: { [T.a]: Y, [T.b]: B }, w: [T.b] }); void J1;
      hint = `Drag the marker ${on} ${UNIT(T.d)}.`;
    } else if (T.kind === 'both') {
      const c = T.a, col = { [c]: Y }, J1 = [[c, c + 1, '+1', O]], G = '#1e8a4c', J2 = J1.concat([[c, c - 1, '−1', G]]);
      add(`Start at ${y(c)}.`, { mk: c, col }); add(T.cb ? 'Jump on 1 to the next number.' : '1 more means jump on 1.', { J: J1, col }); add(T.cb ? 'Jump back 1 to the number before.' : '1 less means jump back 1.', { J: J2, col });
      fin(T.cb ? `${fmt(c)} comes after ${a_(c - 1)} and before ${a_(c + 1)}.` : `1 more is ${a_(c + 1)}. 1 less is ${a_(c - 1)}.`, T.cb ? `When we count: ${fmt(c - 1)}, ${fmt(c)}, ${fmt(c + 1)}.` : 'After is 1 more. Before is 1 less.', T.cb ? `${b(c - 1)}, ${fmt(c)}, ${b(c + 1)}.` : `1 more than ${fmt(c)} is ${b(c + 1)}. 1 less is ${b(c - 1)}.`, { J: J2, col: Object.assign({}, col, { [c + 1]: B, [c - 1]: B }), w: [c - 1, c + 1] }); hint = 'Drag the marker 1 more. Then 1 less.';
    } else if (T.kind === 'fill') {
      const L = T.L, st = T.st, on = st > 0 ? 'on' : 'back', ml = st > 0 ? 'more' : 'less', q = L.filter(x => x.q).map(x => x.v), kn = L.filter(x => !x.q).map(x => x.v), col = {}; kn.forEach(v => { col[v] = Y; });
      const i = L.findIndex(x => x.q), pv = i > 0 ? L[i - 1].v : null, J = L.slice(1).map((x, k) => [L[k].v, x.v, '', O]);
      add(kn.length ? `Say the numbers we know: ${kn.slice(0, 5).map(y).join(', ')}${kn.length > 5 ? ' ...' : '.'}` : 'Point to each square.', { col });
      add(`Count ${on}. Each number is 1 ${ml}.`, { J, col });
      if (pv != null && q.length > 1) add(`1 ${ml} than ${fmt(pv)} is ${a_(q[0])}.`.replace('dm-a', 'dm-g'), { J, col: Object.assign({}, col, { [q[0]]: '#1e8a4c' }), w: [q[0]] });
      const cb = Object.assign({}, col); q.forEach(v => { cb[v] = B; }); const j = Math.max(0, Math.min(i - 2, L.length - 5));
      fin(q.length === 1 ? (pv != null ? `1 ${ml} than ${fmt(pv)} is ${a_(q[0])}.` : `The first number is ${a_(q[0])}.`) + (T.slip ? ` The count missed ${fmt(q[0])}. The answer is ${a_(T.slip)}.` : '') : `The missing numbers are ${q.map(a_).join(', ')}.`, `We count ${on} by ones.`, `Count ${on}: ${L.slice(j, j + 5).map(x => x.q ? b(x.v) : fmt(x.v)).join(', ')}.`, { J, col: cb, w: q });
      hint = 'Say each number. Tap the ?.';
    } else if (T.kind === 'skip') {
      const L = T.L.map(x => x.v), q = T.L.filter(x => x.q).map(x => x.v), J = L.slice(1).map((v, i) => [L[i], v, (T.st > 0 ? '+' : '−') + T.s, O]), on = T.st > 0 ? 'on' : 'back', col = {}; (T.pat ? T.L.filter(x => !x.q).map(x => x.v) : [0]).forEach(v => { col[v] = Y; }); const cb = Object.assign({}, col); q.forEach(v => { cb[v] = B; });
      add(T.pat ? `Find the numbers we know: ${T.L.filter(x => !x.q).slice(0, 4).map(x => y(x.v)).join(', ')}.` : T.rep ? `${T.rep} is ${o(UNIT(T.n))} of ${o(T.s)}. Start at 0.` : `${T.n} × ${T.s} is ${o(UNIT(T.n))} of ${o(T.s)}. Start at 0.`, { col, mk: T.pat ? null : 0 });
      add(`Jump ${on} ${o(T.s)}.`, { J: J.slice(0, 1), col }); if (J.length > 1) add(`Jump ${on} ${T.s} each time.`, { J, col });
      fin(q.length === 1 ? `We land on ${a_(q[0])}.` + (T.E ? ` So ${T.E[0]} × ${T.E[2]} = ${a_(q[0])}.` : T.rep ? ` So ${T.rep} = ${a_(q[0])}.` : '') : `The missing numbers are ${q.map(a_).join(', ')}.`, T.pat ? `Each number is ${T.s} ${T.st > 0 ? 'more' : 'less'} than the one before.` : `${UNIT(T.n)} of ${T.s} make ${L[L.length - 1]}.`, T.E ? `${UNIT(T.n)} of ${T.s}. ${T.E[0]} × ${T.E[2]} = ${b(q[0])}.` : T.rep ? `${UNIT(T.n)} of ${T.s} is ${b(q[0])}.` : `Count ${on} by ${T.s}: ${T.L.slice(-4).map(x => x.q ? b(x.v) : fmt(x.v)).join(', ')}.`, { J, col: cb, w: q }); hint = `Drag the marker. Jump ${T.s} each time.`;
    } else if (T.kind === 'count' || T.kind === 'find') {
      const n = T.b, f = T.kind === 'find', cc = {}; for (let v = T.a; v <= n; v++) cc[v] = v === n ? B : Y; const c1 = Object.assign({}, cc); if (!f) delete c1[n]; else delete c1[n];
      add(f ? n > T.a ? `We look for ${y(n)}. Start at ${fmt(T.a)}.` : `We look for ${y(n)}. Start at ${fmt(n + 2)}.` : `Start at ${y(T.a)}. Say 1 number for each one.`, { col: f && n === T.a ? {} : { [T.a]: Y }, mk: f && n === T.a ? n + 2 : T.a }); if (n > T.a) add(f ? `Say each number: ${fmt(T.a)}, ${fmt(T.a + 1)} ...` : `Count on. Touch 1 thing for each number.`, { J: f ? ones(T.a, n) : ones(T.a, n).slice(0, -1), col: c1 }); else add(`Count back to the start: ${fmt(n + 2)}, ${fmt(n + 1)} ...`, { J: ones(n + 2, n), col: {} });
      fin(f ? `Stop. This is ${a_(n)}.` : `We stop at ${a_(n)}. There are ${a_(n)}.`, f ? (n > T.a ? `${fmt(n)} comes after ${fmt(n - 1)}.` : 'It is the first number.') : 'The last number we say tells how many.', f ? n > T.a ? `${b(n)} comes after ${fmt(n - 1)}.` : `${b(n)} is the first number.` : `The last number is how many. ${b(n)}.`, { J: f && n === T.a ? ones(n + 2, n) : ones(T.a, n), col: cc }); hint = f ? `Drag the marker to ${fmt(n)}.` : 'Drag the marker. Say 1 number each jump.';
    } else if (T.kind === 'place') {
      const l = T.l, col = { [T.a]: Y }, C2 = ['#1e8a4c', O, '#7b3fb5'], cc = k => { const c = Object.assign({}, col); l.slice(0, k).forEach((v, i) => { c[v] = C2[i]; }); return c; }, ed = Object.assign({}, col); l.forEach(v => { ed[v] = B; });
      add(`Start at ${y(T.a)}. Each number is 1 more.`, { mk: T.a, col });
      l.forEach((v, i) => { const s0 = i ? l[i - 1] : T.a, sy = `Jump on ${v - s0} from ${fmt(s0)}: ${v - s0 > 5 ? `${fmt(s0 + 1)}, ${fmt(s0 + 2)} ... ${fmt(v)}` : Array.from({ length: v - s0 }, (_, k) => fmt(s0 + k + 1)).join(', ')}.`; if (i < l.length - 1 || l.length === 1) add(sy, { J: ones(T.a, v), col: cc(i + 1) }); if (i === l.length - 1) fin(`${l.length > 1 ? sy + ' ' : ''}Draw ${l.length > 1 ? 'arrows' : 'an arrow'} at ${l.map(a_).join(', ')}.${T.bt != null ? ` ${fmt(v)} is between ${a_(T.bt)} and ${a_(T.bt + 10)}.` : ''}`, 'Count on by ones to each number.', `${b(v)} is ${v - T.a} after ${fmt(T.a)}.`, { J: ones(T.a, v), col: ed }); }); hint = 'Drag the marker to each number.';
    } else if (T.kind === 'dist') {
      const J = ones(T.a, T.b), Jn = ones(T.a, T.b, true).map(j => [j[0], j[1], j[2], B]), col = { [T.a]: Y, [T.b]: Y }, on = T.b > T.a ? 'on' : 'back', w = T.sq ? ['square', 'squares'] : ['hop', 'hops'], e = T.E ? T.E[1] === '−' ? `${T.E[0]} − ${T.E[2]} = ${T.d}` : T.E[3] === 0 ? `${T.d} + ${T.E[2]} = ${T.E[4]}` : `${T.E[0]} + ${T.d} = ${T.E[4]}` : '';
      add(`Start at ${y(T.a)}. Go ${on} to ${y(T.b)}.`, { col, mk: T.a }); add(`Jump ${on} 1 at a time. Stop at ${fmt(T.b)}.`, { J, col }); fin(`Count the hops: ${a_(T.d)}.` + (T.add ? ` ${fmt(T.d)} ${T.d === 1 ? 'was' : 'were'} ${T.add}.` : e ? ` So ${e}.` : ''), `It takes ${T.d} ${w[T.d === 1 ? 0 : 1]} to get from ${fmt(T.a)} to ${fmt(T.b)}.`, e ? `Start at ${fmt(T.a)}. Jump to ${fmt(T.b)}. ${b(T.d)} jumps.` : `Count the ${w[1]}, not the start. ${b(T.d)}.`, { J: Jn, col, lb: 1 }); hint = `Drag the marker to ${fmt(T.b)}. Count the jumps.`;
    } else if (T.kind === 'big') {
      const col = { [T.a]: Y, [T.b]: Y }, J = ones(T.a, T.b); add(`Find ${y(T.a)} and ${y(T.b)}.`, { col }); add(`Count on from ${fmt(T.a)} to ${fmt(T.b)}. Numbers get greater.`, { J, col }); fin(`${a_(T.w)} is ${T.up ? 'greater' : 'less'}.`, `${fmt(T.b)} comes after ${fmt(T.a)} when we count.`, `${b(T.w)} is ${T.up ? 'greater' : 'less'} than ${fmt(T.up ? T.a : T.b)}.`, { J, col: Object.assign({}, col, { [T.w]: B }) }); hint = 'Find both numbers. Which comes later?';
    } else return null;
    void S0; let mvs = 0;
    const steps = rows.map((r, i) => ({ say: r.say, try: r.try !== undefined ? r.try : (t => { if (t && t.move) { if (mvs >= 2) return undefined; mvs++; } return t; })(hopOf(rows, i)), run: S => { const V = r.V; S.J = V.J || []; S.col = Object.assign({}, V.col); S.mk = V.mk == null ? null : V.mk; S.m0 = S.mk; S.rev = {}; (V.w || []).forEach(v => { S.rev['q' + v] = true; }); S.blue = i === rows.length - 1 ? Object.keys(S.col).filter(k => S.col[k] === B).map(Number) : []; },
      anim: c => { const M = window.AwsajMotion, svg = c.svg(), V = r.V, was = i ? rows[i - 1].V : {}; if (!M || !svg) return null; const q = M.seq(svg), J = V.J || [], j0 = (was.J || []).length, bx = c.v.box, el = v => bx.querySelector(`[data-v="${v}"]`), newC = Object.keys(V.col || {}).filter(v => (was.col || {})[v] !== V.col[v]).map(el).filter(Boolean);
        if (V.lb) q.appear([...bx.querySelectorAll('.nt-j text')], { gap: 420 }); else if (J.length > j0) { const E = J.map((_, k) => bx.querySelector(`.nt-j[data-j="${k}"]`)).slice(j0).filter(Boolean); if (E.length) q.hop(E.map(e => e.querySelector('.nt-arc')), { fill: O, r: 12, show: E.map(e => [...e.querySelectorAll('.nt-jh, text')]) }); }
        // a number that was a "?" fades in; a number already on show keeps showing while the hops run (only its color is new)
        const hd = (c.loaded && c.loaded.hide) || [], isH = e => hd.some(v => String(v) === e.dataset.v), f = newC.filter(isH); if (f.length) q.fade(f, { ms: 450 }); if (i === rows.length - 1) { const an = newC.filter(e => !isH(e) && V.col[e.dataset.v] === B); if (an.length && an.length < 4) an.forEach(e => q.ring(e)); } return q.play(); } }));
    return { eq, steps, hint, kind: T.kind };
  }
  const def = {
    demo, fromProb(c, P) { if (c._p) return c; try { return think(c, P) || null; } catch (e) { return null; } },
    key: 'numbertrack', title: 'Number track', icon: '🔢', place: 'band', kit: 'Line', headH: 0, winId: 'p-numbertrack', fluid: 'both',
    init(cfg) {
      let a = int(cfg.from, 1), z = int(cfg.to, NaN); if (!Number.isFinite(z)) z = a + 9;
      const dir = z < a ? -1 : 1; z = a + dir * Math.min(Math.abs(z - a), 119);
      const lo = Math.min(a, z), hi = Math.max(a, z);
      const m0 = cfg.marker != null ? cfg.marker : Array.isArray(cfg.marks) ? cfg.marks[0] : cfg.marks;
      const mk = m0 != null && Number.isFinite(num(m0, NaN)) ? clamp(Math.round(num(m0, 0)), lo, hi) : null;
      const hid = W2.list(cfg.hide).map(x => int(x, NaN)).filter(Number.isFinite);
      return { a, z, dir, hid, mk, m0: mk, ring: [], mode: 'hop', rev: {} };
    },
    fix(ctx) { const s = ctx.s; s.hid = s.hid || []; s.ring = s.ring || []; s.mode = s.mode || 'hop'; },
    // no readings: the marker is the stepper under the picture, the hops are in the note
    read: () => [],
    note(ctx) { const s = ctx.s, h = s.mk == null || s.m0 == null ? 0 : Math.abs(s.mk - s.m0); return h ? `<span class="w2-big">${fmt(s.m0)} to ${fmt(s.mk)}: ${h} jump${h === 1 ? '' : 's'}</span>` : ''; },
    // what the model shows (tools_touch_test): every number on the track not hidden, the marker, the hops
    shows(ctx) {
      const s = ctx.s, G = geo(s), out = [];
      for (let k = 0; k < G.n; k++) { const x = val(s, k); if (!s.hid.includes(x) || ctx.shown('q' + x)) out.push(fmt(x)); }
      if (s.mk != null && s.m0 != null && s.mk !== s.m0) out.push(String(Math.abs(s.mk - s.m0)));
      return out;
    },
    // an answer that is a number on the track: a "?" there until Show answer
    hideAnswer(cfg, A) {
      const a = int(cfg.from, 1), z0 = int(cfg.to, NaN), z = Number.isFinite(z0) ? z0 : a + 9, lo = Math.min(a, z), hi = Math.max(a, z);
      const h = W2.list(cfg.hide).map(x => int(x, NaN)).filter(Number.isFinite);
      A.vals.forEach(v => { if (Number.isInteger(v) && v >= lo && v <= hi && A.hit(v) && !h.includes(v)) h.push(v); });
      if (h.length) cfg.hide = h; return cfg;
    },
    controls(ctx) {
      const s = ctx.s, lo = Math.min(s.a, s.z), hi = Math.max(s.a, s.z);
      const rg = (a, z, why) => { if (def.range(s, a, z) === false) { ctx.toast(why); return false; } };
      return [
        { t: 'step', k: 'm', label: 'Marker', val: s.mk == null ? NaN : s.mk, html: s.mk == null ? '–' : fmt(s.mk), min: lo, max: hi, inc: () => this.step(ctx, 1), dec: () => this.step(ctx, -1) },
        { t: 'seg', k: 'mode', label: 'Tap a number to', val: s.mode, opt: true, opts: [['hop', 'Jump there'], ['hide', 'Hide it'], ['ring', 'Ring it']], pick: v => { s.mode = v; } },
        { t: 'btn', k: 'h0', label: 'Count jumps from the marker', ic: 'reset', opt: true, dis: s.mk == null || s.m0 === s.mk, why: s.mk == null ? 'There is no marker yet' : 'The jumps already start here', run: () => { s.m0 = s.mk; } },
        { t: 'step', k: 'a', label: 'Track starts at', val: s.a, html: fmt(s.a), opt: true, inc: () => rg(s.a + 1, s.z, 'The track needs at least 2 squares'), dec: () => rg(s.a - 1, s.z, 'Up to 120 squares') },
        { t: 'step', k: 'z', label: 'Track ends at', val: s.z, html: fmt(s.z), opt: true, inc: () => rg(s.a, s.z + 1, 'Up to 120 squares'), dec: () => rg(s.a, s.z - 1, 'The track needs at least 2 squares') },
        { t: 'btn', k: 'unhide', label: 'Show every number', ic: 'eye', opt: true, dis: !s.hid.length, why: 'No number is hidden', run: () => { s.hid = []; s.all = false; } },
      ];
    },
    // Show steps (Tim, 4 Dec): one square lit a step. With the marker before a hidden number (up to 9 hops away): start at the
    // marker, then hop on one square a step ("13 + 2 = 15") to it; then each other hidden number, 1 more than the one before
    steps(ctx) {
      const s = ctx.s, G = geo(s), hid = [], sq = x => `[data-v="${x}"] .nt-sq`;
      for (let k = 0; k < G.n && hid.length < 10; k++) { const x = val(s, k); if (s.hid.includes(x)) hid.push(x); }
      const out = [], m0 = s.mk, tg = m0 == null ? null : hid.slice().sort((a, b) => Math.abs(a - m0) - Math.abs(b - m0))[0];
      if (tg != null && tg !== m0 && Math.abs(tg - m0) <= 9) {
        const d = tg > m0 ? 1 : -1, op = d > 0 ? '+' : '−';
        out.push({ say: `Start at ${fmt(m0)}`, run: S => { S.mk = m0; S.m0 = m0; }, hi: sq(m0) });
        for (let x = m0 + d, k = 1; x !== tg + d; x += d, k++) {
          const xx = x, kk = k;
          out.push({ say: `Jump ${kk}: ${fmt(m0)} ${op} ${kk} = ${fmt(xx)}`, run: S => { S.m0 = m0; S.mk = xx; if (S.hid.includes(xx)) S.rev['q' + xx] = true; }, hi: sq(xx) });
        }
      }
      hid.filter(x => x !== tg || !out.length).slice(0, 10 - out.length).forEach(x => {
        const p = x - s.dir, inside = inT(s, p);
        out.push({ say: inside ? `${s.dir > 0 ? '1 more than' : '1 less than'} ${fmt(p)} is ${fmt(x)}` : `The track starts at ${fmt(x)}`, run: S => { S.rev['q' + x] = true; }, hi: sq(x) });
      });
      return out;
    },
    range(s, a, z) {
      if (a === z || Math.abs(z - a) > 119) return false;
      s.a = a; s.z = z; s.dir = z < a ? -1 : 1;
      if (s.mk != null && !inT(s, s.mk)) s.mk = null; if (s.m0 != null && !inT(s, s.m0)) s.m0 = s.mk;
      s.ring = s.ring.filter(x => inT(s, x));
      Object.keys(s.col).forEach(v => { if (!inT(s, +v)) delete s.col[v]; });
    },
    summary: ctx => { const s = ctx.s; return { from: s.a, to: s.z, marker: s.mk, start: s.m0, hops: s.mk == null || s.m0 == null ? 0 : Math.abs(s.mk - s.m0), hidden: s.hid.filter(v => !ctx.shown('q' + v)), rings: s.ring.slice(), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    fit(ctx) {
      const s = ctx.s, n = Math.abs(s.z - s.a) + 1, rm = ctx.room(), p0 = per0(n);
      let best = p0;
      if (rm.w > 0 && rm.h > 0) {
        const k = p => { const G = geo(s, p, S); return Math.min(rm.w / G.W, rm.h / G.H); };
        // more rows when the squares come out about as big (within 3%) or bigger: the track then fills its room
        [10, Math.ceil(n / 2), 5].filter(p => p < n && p < p0).forEach(p => { if (k(p) >= k(best) * 0.97) best = p; });
      }
      if (ctx.tr && n <= 12 && rm.w >= 48 * (n + 0.3)) best = p0;      // Try it: one row, so the hops are not cut and the track does not change shape
      // then the squares widen into the spare width (the track as tall as before, its cells wider)
      let sw = S;
      if (rm.w > 0 && rm.h > 0) { const G = geo(s, best, S), kk = Math.min(rm.w / G.W, rm.h / G.H); sw = clamp(((rm.w / kk) - 2 * X0) / Math.max(best, 5), S, S * 1.25); }
      Object.defineProperty(s, '_per', { value: best, writable: true, configurable: true, enumerable: false });
      Object.defineProperty(s, '_sw', { value: Math.floor(sw), writable: true, configurable: true, enumerable: false });
    },
    draw(ctx) {
      if (ctx.s.T && ctx.tr && ctx.tr.move && !ctx.tr.done && window.AwsajArr) return drawHop(ctx, this);
      this.fit(ctx);
      const { s, v } = ctx, G = geo(s), sel = ctx.sel || {};
      let g = '';
      for (let k = 0; k < G.n; k++) {
        const x = val(s, k), [bx, by] = G.at(x), hid = s.hid.includes(x) && !ctx.shown('q' + x), cc = s.col[x];
        const cls = 'nt-sq' + (x % 10 === 0 ? ' ten' : '') + (hid ? ' hid' : '') + (sel.v === x ? ' hi' : '') + (s.ring.includes(x) ? ' mk' : '');
        g += `<g data-v="${x}"><rect class="${cls}" x="${bx}" y="${by}" width="${G.SW}" height="${S}"${s.J && cc ? ` style="${hid ? '' : `fill:${cc}59;`}stroke:${cc};stroke-width:6"` : cc && !hid ? ` style="fill:${cc}"` : ''}/>` +
          `<text x="${bx + G.SW / 2}" y="${by + S / 2 + 1}" font-size="${Math.min(42, (G.SW - 12) / (String(x).length * 0.6))}" text-anchor="middle" dominant-baseline="middle" font-weight="700" class="${hid ? 'hs-q' : 'w2-ink'}"${s.J && !hid && s.blue && s.blue.includes(x) ? ` style="fill:#1857b8"` : ''}>${hid ? '?' : fmt(x)}</text></g>`;
        if (s.ring.includes(x)) g += `<circle cx="${bx + G.SW / 2}" cy="${by + S / 2}" r="${S * 0.46}" fill="none" stroke="var(--mark)" stroke-width="5" pointer-events="none"/>`;
      }
      // the hops from the start to the marker: one arrow per square, under the track (same row only)
      if (s.J) s.J.forEach(([a, b, t, c], i) => { const [ax, ay, ar] = G.at(a), [bx, by, br] = G.at(b);
        if (ar !== br) {                       // over the end of a row: the jump goes out at the end and comes in on the next row (audit 07-09)
          const dn = br > ar, L = X0, Rt = X0 + G.per * G.SW, x1 = ax + G.SW / 2, x2 = bx + G.SW / 2, y1 = ay - 5, y2 = by - 5, out = dn ? Rt + 6 : L - 6, inn = dn ? L - 6 : Rt + 6, h = 38, k = dn ? -1 : 1;
          g += `<g class="nt-j" data-j="${i}" pointer-events="none"><path class="nt-arc" d="M${x1} ${y1} Q${(x1 + out) / 2} ${y1 - h} ${out} ${y1 - h} M${inn} ${y2 - h} Q${x2 + k * 4} ${y2 - h} ${x2 + k * 2} ${y2 - 13}" fill="none" stroke="${c}" stroke-width="6"/><polygon class="nt-jh" points="${x2},${y2} ${x2 - 10},${y2 - 15} ${x2 + 9},${y2 - 15}" fill="${c}"/>` +
            (t ? `<text x="${(x1 + out) / 2}" y="${y1 - h - 9}" font-size="34" font-weight="700" text-anchor="middle" fill="${c}">${t}</text>` : '') + '</g>'; return;
        }
        const x1 = ax + G.SW / 2, x2 = bx + G.SW / 2, y = ay - 5, h = Math.min(58, 34 + 8 * Math.abs(b - a)), xm = (x1 + x2) / 2, q = Math.hypot(x2 - xm, 2 * h), dx = (x2 - xm) / q, dy = 2 * h / q, ex = x2 - dx * 14, ey = y - dy * 14;
        g += `<g class="nt-j" data-j="${i}" pointer-events="none"><path class="nt-arc" d="M${x1} ${y} Q${xm} ${y - 2 * h} ${ex.toFixed(1)} ${ey.toFixed(1)}" fill="none" stroke="${c}" stroke-width="6"/><polygon class="nt-jh" points="${x2},${y} ${(ex - dy * 9).toFixed(1)},${(ey + dx * 9).toFixed(1)} ${(ex + dy * 9).toFixed(1)},${(ey - dx * 9).toFixed(1)}" fill="${c}"/>` +
          (t ? `<text x="${xm}" y="${y - h - 9}" font-size="34" font-weight="700" text-anchor="middle" fill="${c}">${t}</text>` : '') + '</g>'; });
      else if (s.mk != null && s.m0 != null && s.mk !== s.m0 && Math.abs(s.mk - s.m0) <= 40) {
        const st = s.mk > s.m0 ? 1 : -1, neg = st * s.dir < 0;
        for (let x = s.m0; x !== s.mk; x += st) {
          const [ax, ay, ar] = G.at(x), [cx, cy, cr] = G.at(x + st), H = { head: 15, w: 4, cls: 'nt-hop' + (neg ? ' neg' : '') };
          if (ar !== cr) {                       // over the end of a row: out at the end, in on the next row
            const d = cr > ar ? 1 : -1, m1 = ax + G.SW / 2, m2 = cx + G.SW / 2, y1 = ay + S + 6, y2 = cy + S + 6;
            g += W2.arrow(m1 + d * 8, y1, m1 + d * (G.SW / 2 + 4), y1 + 20, { ...H, bend: d * 8 }) + W2.arrow(m2 - d * (G.SW / 2 + 4), y2 + 20, m2 - d * 8, y2, { ...H, bend: d * 8 }); continue;
          }
          const x1 = ax + G.SW / 2, x2 = cx + G.SW / 2, y = ay + S + 6, bend = (x2 > x1 ? 1 : -1) * 30;
          g += W2.arrow(x1 + (x2 > x1 ? 8 : -8), y, x2 - (x2 > x1 ? 8 : -8), y, { bend, head: 15, w: 4, cls: 'nt-hop' + (neg ? ' neg' : '') });
        }
      }
      if (s.mk != null && !(s.J && s.J.length)) {
        const [bx, by] = G.at(s.mk), cx = bx + G.SW / 2;
        g += `<g class="nt-mk${sel.mk ? ' sel' : ''}" data-mk="1"><rect class="w2-hit" x="${cx - 30}" y="${by - 58}" width="60" height="58" rx="12"/>` +
          `<path d="M${cx} ${by - 4} l-15 -24 h30 z"/><circle cx="${cx}" cy="${by - 38}" r="13"/></g>`;
      }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Number track from ${fmt(s.a)} to ${fmt(s.z)}">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    hop(ctx, x) { const s = ctx.s; if (!inT(s, x)) return false; if (s.mk === x) { ctx.toast('You are already there'); return false; } if (s.m0 == null || s.mk == null) s.m0 = s.mk == null ? x : s.mk; s.mk = x; },
    step(ctx, d) {
      const s = ctx.s; if (s.mk == null) { s.mk = s.m0 = s.a; return; }
      const x = s.mk + d; if (!inT(s, x)) { ctx.toast(d > 0 ? 'That is the biggest number on the track' : 'That is the smallest number on the track'); return false; } s.mk = x;
    },
    parts: '[data-v], [data-mk]',
    partLabel: (ctx, el) => el.dataset.mk ? 'The marker' : (ctx.s.hid.includes(+el.dataset.v) && !ctx.shown('q' + el.dataset.v) ? 'A hidden number' : 'Number ' + el.dataset.v),
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-v]'); return c ? 'v' + c.dataset.v : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const x = +id.slice(1); if (!inT(ctx.s, x)) return; if (c) ctx.s.col[x] = c; else delete ctx.s.col[x]; },
    // a tap acts at once (no pop-up): a "?" shows (tap again hides it); a number does what the gear's "Tap a number to" says
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const m = el.closest && el.closest('[data-mk]'), q = el.closest && el.closest('[data-v]');
      if (m) return ctx.toast('Drag the marker, or use Marker − and +');
      if (!q) return;
      const x = +q.dataset.v, hid = s.hid.includes(x);
      if (hid && !ctx.shown('q' + x)) { ctx.act(() => { s.rev['q' + x] = true; }); return ctx.toast('It is ' + fmt(x)); }
      if (hid && s.mode !== 'hop') return ctx.act(() => { s.rev['q' + x] = false; s.all = false; });
      if (s.mode === 'hide') return ctx.act(() => { s.hid.push(x); s.rev['q' + x] = false; });
      if (s.mode === 'ring') return ctx.act(() => { s.ring = s.ring.includes(x) ? s.ring.filter(y => y !== x) : s.ring.concat(x); });
      ctx.act(() => this.hop(ctx, x));
    },
    sqAt(ctx, p) { const s = ctx.s, G = geo(s); for (let k = 0; k < G.n; k++) { const x = val(s, k), [bx, by] = G.at(x); if (p[0] >= bx && p[0] <= bx + G.SW && p[1] >= by - TOP && p[1] <= by + S + BOT) return x; } return null; },
    mount(ctx) {
      const { v } = ctx;
      W1.gestures(ctx, {
        grab: el => (el.closest && el.closest('[data-mk]')) ? { mk: true } : null,
        over: (ref, p) => { const x = this.sqAt(ctx, p); v.box.querySelectorAll('.nt-sq').forEach(r => r.classList.toggle('hi', +r.parentNode.dataset.v === x)); return x == null || x === ctx.s.mk ? null : { text: 'Hop to ' + fmt(x), go: true }; },
        drop: (ref, p) => { const x = this.sqAt(ctx, p); if (x == null || x === ctx.s.mk) return ctx.draw(); ctx.act(() => this.hop(ctx, x)); },
        noRing: () => true,
      });
    },
    sqC(ctx, x) { const G = geo(ctx.s), [bx, by] = G.at(clamp(x, Math.min(ctx.s.a, ctx.s.z), Math.max(ctx.s.a, ctx.s.z))); return P2S(ctx, bx + G.SW / 2, by + S / 2); },
    mkC(ctx) { const s = ctx.s, G = geo(s), [bx, by] = G.at(s.mk == null ? s.a : s.mk); return P2S(ctx, bx + G.SW / 2, by - 30); },
    help: [
      { demo: 'drag', say: 'Drag the marker to a number. The jumps show under the track.', show: ctx => { const s = ctx.s, m = s.mk == null ? s.a : s.mk; return { pts: [def.mkC(ctx), def.sqC(ctx, m + 2 * s.dir)] }; } },
      { demo: 'tap', say: 'Tap a number to jump there.', show: ctx => ({ tap: true, pts: [def.sqC(ctx, ctx.s.a + ctx.s.dir)] }) },
      { demo: 'step', say: 'Use Marker + for 1 more and Marker − for 1 less.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="m"][data-cd="1"]')] }) },
      { demo: 'tap', say: 'The gear has more: hide or ring numbers, or change where the track starts and ends.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
      { demo: 'field', say: 'Tap a ? on the track to see the number.', show: ctx => { const x = ctx.s.hid[0]; return { tap: true, pts: [x != null ? def.sqC(ctx, x) : def.sqC(ctx, ctx.s.a)] }; } },
    ],
    tips: ['Ask "What is 1 more? 1 less?" and let a student drag the marker; the jumps under the track show each step.',
      'For a missing-number puzzle, pick "Tap a number to: Hide it" in the gear, then tap numbers to hide them.',
      '"Count jumps from the marker" (in the gear) starts counting again from the marker.',
      'The gear changes where the track starts and ends: teen numbers, or counting back (from 20 to 10).'],
    coach: [
      { at: ctx => { const s = ctx.s, G = geo(s), [bx, by] = G.at(s.mk == null ? s.a : s.mk); return R2S(ctx, bx, by - TOP + 4, G.SW, TOP + S); }, say: 'Drag the marker to jump along the track.', side: 'below' },
      { at: ctx => { const s = ctx.s, G = geo(s), [bx, by] = G.at(s.a); return R2S(ctx, bx, by, G.SW, S); }, say: 'Tap a number to jump there.', side: 'below' },
      HELPBTN],
    geo,
  };
  TK.define(def);
})();
