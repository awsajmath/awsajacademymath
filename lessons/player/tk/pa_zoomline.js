/* Kit tool: zoomline (Zoom number line: decimals and rounding; planned tool, batch A). Set-up keys (every shape the lessons use):
     { k: 'zoomline', n, from, to, levels, round, showHalf, answer }
   n, from and to may be numbers or strings ("3.47", "8.5"); round is "1000000" ... "10", "1", "0.1", "0.01". With no from / to
   the line is the round-to-ten span around n (437, round "100" -> 0 to 1,000; 3.47 -> 3 to 4). levels = how many lines are
   open at the start (1 = only the first line; 2 = the first line and its zoom on the part holding n; up to 3). With no levels
   and no from / to, the tool opens as many lines as n needs to sit on a tick (7.45 -> 7 to 8 and 7.4 to 7.5).
   A line is split into up to 10 parts (its step is a power of ten); tapping a part zooms it into a new line of 10 parts with a
   funnel from the small part to the new line; ◀ zooms out. Rounding: the two neighbors (multiples of round) are boxed green, the
   halfway point is a dashed orange tick (shown at the start with showHalf), and "Rounds to" under the picture is the answer
   (halfway rounds up). Grade rule (TOOL_SPECS 4.11): in G1-G3 the zoom stops at whole numbers unless the problem itself has
   decimals (n, from, to or round), so G3 decimal lessons still zoom into tenths.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a part = zoom in (tap the zoomed part again, or ◀, = zoom
   back out); tap a number on a line = the marker moves there; drag the red marker = move the number (snaps to the step of
   that line); tap a hidden number (?) = it shows. Under the picture: Number − / + (one step of the deepest line), Round to
   − / + and, when rounding, "Halfway" and "Rounds to" (each a ? until shown). Behind the gear: Hide the number (?), Zoom out
   to one line. Set-up key hideN: true starts with the number as a "?". Show steps: the two neighbors, halfway, then which
   way it rounds (or the step of the zoomed line, then the number). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, PA = window.AwsajPA; if (!TK || !W1 || !PA) return;
  const { esc, clamp, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const { num, fin, round, nfmt, places } = PA;
  const W = 1100, X0 = 110, X1 = 1030, Y0 = 146, GAP = 250, BH = 66, MAXL = 3;
  const ROUNDS = [1000000, 100000, 10000, 1000, 100, 10, 1, 0.1, 0.01];
  const p10 = e => round(10 ** e, 9);
  // a power-of-ten step that cuts a..b into 2 to 10 parts
  function stepFor(a, b) { const sp = b - a; let st = p10(Math.floor(Math.log10(sp) + 1e-9)); if (sp / st < 1.999) st = round(st / 10, 9); return st; }
  // a line from a to b; a b that is not a whole number of steps from a moves out to the next step (3 to 3.25 -> 3 to 3.3)
  const mkLine = (a, b) => { const st = stepFor(a, b); return { a: round(a, 9), b: round(a + Math.ceil((b - a) / st - 1e-6) * st, 9), st }; };
  const cnt = L => Math.max(1, Math.round((L.b - L.a) / L.st));
  const X = (L, v) => X0 + (v - L.a) / (L.b - L.a) * (X1 - X0);
  const V = (L, x) => L.a + (x - X0) / (X1 - X0) * (L.b - L.a);
  const onTick = (L, v) => Math.abs((v - L.a) / L.st - Math.round((v - L.a) / L.st)) < 1e-6;
  // the part of line L that holds v
  const partOf = (L, v) => clamp(Math.floor((v - L.a) / L.st + 1e-9), 0, cnt(L) - 1);
  const zoomOf = (L, i) => mkLine(L.a + i * L.st, L.a + (i + 1) * L.st);
  function rounding(s) {
    if (!s.r || !fin(s.n)) return null;
    const r = s.r, lo = round(Math.floor(s.n / r + 1e-9) * r, 9), hi = round(lo + r, 9), mid = round(lo + r / 2, 9);
    return { r, lo, hi, mid, to: s.n >= mid - 1e-9 ? hi : lo, half: Math.abs(s.n - mid) < 1e-9 };
  }
  // open lines until n sits on a tick (at most `max` lines)
  function openTo(s, max) {
    s.lines = s.lines.slice(0, 1);
    while (s.lines.length < max && fin(s.n)) {
      const L = s.lines[s.lines.length - 1]; if (onTick(L, s.n) && s.lines.length > 1) break;
      if (onTick(L, s.n)) break;
      if (L.st / 10 < s.minSt - 1e-12) break;
      s.lines.push(zoomOf(L, partOf(L, s.n)));
    }
  }
  // rounding needs only the bar from one neighbor to the other
  function toRound(s) { const R = rounding(s); if (R && !s.lines.some(L => Math.abs(L.a - R.lo) < 1e-9 && Math.abs(L.b - R.hi) < 1e-9)) s.lines = [mkLine(R.lo, R.hi)]; return !!R; }
  /* the rounding place when the set-up gives none (tool audit 18 Dec: "round 9,515 to the nearest 1,000" on 9,000 to 10,000
     with showHalf said Round to: none and drew no halfway): the problem's "nearest 1,000" / "nearest hundred", else, for a
     rounding set-up (showHalf, or a problem that says round), a line from one multiple of a power of ten to the next
     (9,000 to 10,000 -> 1,000) */
  const PLACE = { ten: 10, tens: 10, hundred: 100, hundreds: 100, thousand: 1000, thousands: 1000, 'ten thousand': 10000, 'hundred thousand': 100000,
    million: 1000000, one: 1, ones: 1, whole: 1, 'whole number': 1, tenth: 0.1, tenths: 0.1, hundredth: 0.01, hundredths: 0.01 };
  function inferRound(c, a, b) {
    let t = '';
    try { const P = window.AwsajPlayer, pr = P && P.currentProblem ? P.currentProblem() : null; t = pr ? [pr.text, pr.label].filter(Boolean).join(' ') : ''; } catch (e) { t = ''; }
    const m = /\bround/i.test(t) && t.match(/nearest\s+(\d[\d,]*(?:\.\d+)?|ten thousand|hundred thousand|whole number|[a-z]+)/i);
    const pl = m ? (/^\d/.test(m[1]) ? num(m[1]) : PLACE[m[1].toLowerCase()]) : null;
    if (fin(pl) && pl > 0 && ROUNDS.some(r => Math.abs(r - pl) < 1e-9)) return pl;
    if (!(c.showHalf || /\bround/i.test(t)) || !(fin(a) && fin(b) && b > a)) return null;
    const sp = round(b - a, 9), e = Math.log10(sp);
    if (Math.abs(e - Math.round(e)) > 1e-9 || !ROUNDS.some(r => Math.abs(r - sp) < 1e-9)) return null;
    return Math.abs(a / sp - Math.round(a / sp)) < 1e-6 ? sp : null;
  }
  function init(cfg) {
    const c = cfg || {}, G = PA.gradeN();
    let n = num(c.n), a = num(c.from), b = num(c.to);
    const r = c.round != null && fin(num(c.round)) && num(c.round) > 0 ? num(c.round) : inferRound(c, a, b);
    if (!fin(n)) n = fin(a) && fin(b) ? round((a + b) / 2, 6) : null;
    if (!(fin(a) && fin(b) && b > a)) {
      const v = fin(n) ? n : 0, R = r || (Number.isInteger(v) ? 10 : 1);
      a = round(Math.floor(v / R + 1e-9) * R, 9); b = round(a + R, 9);
    }
    const dec = G >= 4 || [c.n, c.from, c.to].some(x => fin(num(x)) && !Number.isInteger(round(num(x), 9))) || (r != null && r < 1);
    const s = { n, r, lines: [mkLine(a, b)], dec, minSt: dec || r === 1 ? 0.001 : 1, hideN: !!c.hideN && fin(n), hideT: {}, zi: [] };
    if (!dec && s.lines[0].st < 1) s.lines[0].st = 1;
    const lv = +c.levels;
    if (lv >= 1) { const want = clamp(Math.round(lv), 1, MAXL); while (s.lines.length < want && fin(n)) { const L = s.lines[s.lines.length - 1]; if (L.st / 10 < s.minSt - 1e-12) break; s.lines.push(zoomOf(L, partOf(L, n))); } }
    else if (c.from == null && c.to == null && !r) openTo(s, MAXL);
    s.rev = { n: true, r: true }; if (c.showHalf) s.rev.half = true;
    return s;
  }
  let yt = Y0;                                              // the middle of the first bar (higher up when no arrow stands on it)
  const ytop = k => yt + k * GAP, BAR = ['#e8720c', '#7b4fc4', '#1e8a4c'];
  /* ---------------- Show me (22 Dec): the line works through the problem on screen (its words and numbers: AwsajNL, numberline.js).
     Kinds: place (2 ones, 3 tenths, 5 hundredths: jump the tenths, zoom in, jump the hundredths)   digit (what is the 5 in 6.51 worth)
     arrow, fill (tenths on a line)   cmp (3.42 or 3.27)   order (least to greatest)   seq (2.7, 2.9, 3.1, ?)   div10 (13 ÷ 10).
     round (one bar from neighbor to neighbor, the halfway mark, then which end)   tens (whole numbers: count the tens, open the next
     ten, count the ones). No plan when the line cannot answer. */
  const OR = '#e8720c', PU = '#7b4fc4', GR = '#1e8a4c', BL = '#1857b8', INK = 'var(--ink, #22303c)';
  const R9 = v => round(v, 6), dpOf = v => { const t = String(R9(v)); return t.includes('.') ? t.split('.')[1].length : 0; };
  // "sixty-one" -> 61, for the words of a problem
  const TENS = 'twenty thirty forty fifty sixty seventy eighty ninety'.split(' '), UNITS = 'one two three four five six seven eight nine'.split(' ');
  const wordNums = t => t.replace(new RegExp(`\\b(${TENS.join('|')})(?:-(${UNITS.join('|')}))?\\b`, 'gi'), (_, a, b) => String((TENS.indexOf(a.toLowerCase()) + 2) * 10 + (b ? UNITS.indexOf(b.toLowerCase()) + 1 : 0)));
  /* whole numbers with an arrow (Grade 1): read an arrow, put arrows in, about where a number goes. The numbers come from the
     problem's answer, or its words when it says what to draw; nothing when they do not sit on the line. */
  function arrows(Q, C) {
    const W = wordNums(Q.words), An = wordNums(Q.ans), a = num(C.from), b = num(C.to), n = num(C.n); if (![a, b, n].every(Number.isInteger) || !(a === 0 && b === 100 || b - a === 10)) return null;
    const on = v => Number.isInteger(v) && v >= a && v <= b, ns = t => (t.match(/\d+/g) || []).map(Number), est = /estimate|about/i.test(W) || /about/i.test(An), out = o => o.l.length && o.l.every(on) ? Object.assign({ kind: 'tens', a, b, est }, o) : null;
    let m; if (/covers a number/i.test(W) && (m = /between (\d+) and (\d+)/.exec(An)) && ns(An.slice(m.index + m[0].length)).length && ns(An.slice(m.index + m[0].length)).every(v => v > +m[1] && v < +m[2])) return out({ l: ns(An.slice(m.index + m[0].length)), hid: [+m[1], +m[2]] });
    if (/letters show/i.test(W)) { const p = [...An.matchAll(/(\d+) is ([A-Z])/g)]; return p.length > 1 ? out({ l: p.map(x => +x[1]), tag: p.map(x => x[2]), draw: 1 }) : null; }
    if (/draw (?:an )?arrows? to|estimate where/i.test(W)) { const w = /(?:arrows? to (?:show|estimate)|estimate where) ([^.]*?)(?: goes)?(?:\.|$)/i.exec(W), l = w ? ns(w[1]) : []; return out({ l, draw: 1 }); }
    if (!/arrow/i.test(W)) return null;
    if ((m = /says?:? “The arrow is on (\d+)\.” (\w+) says:? “The arrow is on (\d+)\.”/i.exec(W))) { const who = /^(\w+)/.exec(An), v = [+m[1], +m[3]], nm = [(/(\w+) says/i.exec(W) || [])[1], m[2]], i = who ? nm.indexOf(who[1]) : -1; return i < 0 || v[i] !== n ? null : out({ l: [n], est: true, who: nm[i], not: v[1 - i] }); }
    if ((m = /(\w+) says:? “?The arrow (?:shows|is on) (\d+)|(\w+) says the arrow is on (\d+)/i.exec(W))) { const x = +(m[2] || m[4]), r = /arrow is on (\d+)|about (\d+)/i.exec(An), v = r ? +(r[1] || r[2]) : NaN; return v === x ? null : out({ l: [v], not: x, est: /about/i.test(An), one: /Each interval is 1/.test(An) }); }
    const r = /\babout (\d+)/i.exec(An) || /\bit is (\d+)/i.exec(An), l = r ? [+r[1]] : ns(An); return l.length > 2 ? null : out({ l });
  }
  /* rounding and estimating with more than one step or number: est (round both numbers, then add or subtract), two (round two numbers),
     near (which end is it closer to), half (what is halfway), betw (which two tens, hundreds or thousands is it between),
     zone (which numbers round to 240; which are more than 2.5; which are between 1.5 and 2), about (put big numbers on a line) */
  function nearK(W, A, An, C, NL) {
    const { near, numsOf } = NL, hit = v => A.some(x => near(x, v)), n0 = t => num(String(t).replace(/,/g, '')), NU = '(\\d[\\d,]*(?:\\.\\d+)?)', P10 = r => ROUNDS.some(x => near(x, r)), all = (re) => [...W.matchAll(new RegExp(re, 'gi'))];
    const says = all(`nearest (\\d[\\d,]*)`).map(m => n0(m[1])), whole = /nearest whole/i.test(W), rs = [...new Set(says.concat(whole ? [1] : []))], cr = num(C.round);
    let m;
    /* estimate a sum or a difference */
    if (/estimate|\babout\b/i.test(W)) {
      const ex = all(`${NU} ([+−]) ${NU}(?! ?[+−×÷])`).map(x => [n0(x[1]), x[2], n0(x[3])]), full = ex.filter(e => e[0] % 10 || e[2] % 10), u = [...new Set(full.map(e => e.join(' ')))]; if (u.length === 1 && ex.every(e => e.every((v, i) => i === 1 || v < 1e7))) {
        const [a, op, b] = full[0], c = rs.length === 1 ? rs : [cr, 1000, 100, 10, 1].filter(x => fin(x) && x > 0); for (const r of c) { if (Math.min(a, b) < r / 2 || !P10(r)) continue; const Ra = rounding({ n: a, r }), Rb = rounding({ n: b, r }), t = R9(op === '+' ? Ra.to + Rb.to : Ra.to - Rb.to); if (!hit(t) || near(Ra.lo, a) || near(Rb.lo, b) || A.length > 2 && !(hit(Ra.to) && hit(Rb.to)) && !ex.some(e => near(e[0], Ra.to) && near(e[2], Rb.to))) continue; return { kind: 'est', R: [Ra, Rb], ns: [a, b], op, t, cfg: { n: a, round: r } }; }
      }
      if (ex.length) return null;
    }
    /* round two numbers, each to its own place */
    { const l = all(`${NU} to the nearest ${NU}`); if (l.length === 2 && !/[+−×÷]/.test(W)) { const ns = l.map(x => n0(x[1])), R = l.map(x => rounding({ n: n0(x[1]), r: n0(x[2]) })); return A.length === 2 && R.every((q, i) => q && near(q.to, A[i]) && !near(q.lo, ns[i]) && P10(q.r)) ? { kind: 'est', R, ns, cfg: { n: ns[0], round: R[0].r } } : null; } }
    /* round each number: two to five numbers, one place */
    { const l = all(`${NU} (?:→|rounds to) □`).map(x => n0(x[1])), r = rs.length === 1 ? rs[0] : rs.length ? NaN : cr; if (l.length > 1 && l.length < 6 && new Set(l).size === l.length && A.length === l.length && fin(r) && P10(r)) { const R = l.map(n => rounding({ n, r })); return R.every((q, i) => q && near(q.to, A[i]) && !near(q.lo, l[i])) ? { kind: 'many', R, ns: l, cfg: { n: l[0], round: r } } : null; } }
    /* round one number to two or three places */
    if ((m = new RegExp(`^\\W*Round ${NU}\\.(?!\\d)`, 'i').exec(W))) { const n = n0(m[1]), l = all('nearest (\\d[\\d,]*|whole number|[a-z]+ thousand|[a-z]+)').map(x => /^\d/.test(x[1]) ? n0(x[1]) : PLACE[x[1].toLowerCase()]), R = l.map(r => fin(r) && P10(r) ? rounding({ n, r }) : null); return l.length > 1 && l.length < 5 && A.length === l.length && R.every((q, i) => q && near(q.to, A[i]) && !near(q.lo, n)) ? { kind: 'many', R, n, cfg: { n, round: R[0].r } } : null; }
    /* the set-up holds another number than the problem */
    if ((m = new RegExp(`^\\W*Round ${NU} to the nearest (\\d[\\d,]*|whole number|[a-z]+ thousand|[a-z]+)`, 'i').exec(W)) && all('nearest').length === 1 && !near(n0(m[1]), num(C.n))) { const n = n0(m[1]), r = /^\d/.test(m[2]) ? n0(m[2]) : PLACE[m[2].toLowerCase()], R = fin(r) && P10(r) ? rounding({ n, r }) : null; return R && hit(R.to) && !near(R.lo, n) ? { kind: 'round', n, R, cfg: { n, round: r } } : null; }
    /* is 599 closer to 500 or 600 */
    if ((m = new RegExp(`${NU}(?: is)? closer to ${NU} (?:or|than) ${NU}`, 'i').exec(W))) { const n = n0(m[1]), x = [n0(m[2]), n0(m[3])].sort((p, q) => p - q), R = rounding({ n, r: R9(x[1] - x[0]) }); return R && P10(R.r) && near(R.lo, x[0]) && !R.half && hit(R.to) && !hit(R.to === R.hi ? R.lo : R.hi) ? { kind: 'round', n, R, near: 1, cfg: { n, round: R.r } } : null; }
    /* what number is halfway between 400 and 500 */
    if ((m = new RegExp(`halfway between ${NU} and ${NU}`, 'i').exec(W)) && !/arrow|round/i.test(W)) { const a = n0(m[1]), b = n0(m[2]), h = R9((a + b) / 2); return P10(R9(b - a)) && hit(h) ? { kind: 'half', a, b, h, cfg: { n: h, from: a, to: b, hideN: true, round: null } } : null; }
    /* 270 is between 200 and □ */
    if ((m = new RegExp(`^\\W*${NU} is between (${NU}|□) and (${NU}|□)`, 'i').exec(W)) && /□/.test(m[0])) { const n = n0(m[1]), k = m[2] === '□' ? n0(m[4]) : n0(m[2]), r = [10, 100, 1000, 10000, 100000].find(q => { const R = rounding({ n, r: q }); return R && !near(R.lo, n) && (near(k, R.lo) && hit(R.hi) || near(k, R.hi) && hit(R.lo) || !fin(k) && hit(R.lo) && hit(R.hi)); }), R = r && rounding({ n, r }); return R && n < r * 10 ? { kind: 'betw', n, R, cfg: { n, from: 0, to: r * 10, round: null } } : null; }
    /* which numbers round to 240; the smallest and the greatest */
    if ((m = new RegExp(`rounds? to ${NU}`, 'i').exec(W)) && !/says|digits|\?\d|true|decimal place|another/i.test(W) && all('rounds? to [\\d]').length === 1) {
      const T = n0(m[1]), r = rs.length === 1 ? rs[0] : cr; if (!fin(r) || !P10(r) || Math.abs(T / r - Math.round(T / r)) > 1e-6 || T < r) return null; const ok = v => { const R = rounding({ n: v, r }); return near(R.to, T); };
      if (/(smallest|greatest) (?:whole )?number that/i.test(W) && !/circle/i.test(W) && A.length === 1 && r >= 10) { const g = /greatest/i.test(W) ? R9(T + r / 2 - 1) : R9(T - r / 2); return hit(g) ? { kind: 'zone', T, r, l: [g], ok: [g], ends: /greatest/i.test(W) ? 2 : 3, cfg: { n: g, from: T - r, to: T + r, round: null } } : null; }
      if (/smallest/i.test(W) && /greatest/i.test(W)) { const l = [T - r / 2, T + r / 2 - 1]; return r >= 10 && A.length === 2 && l.every(hit) ? { kind: 'zone', T, r, l, ok: l, ends: 1, cfg: { n: l[0], from: T - r, to: T + r, round: null } } : null; }
      if (!/circle|which numbers/i.test(W)) return null; const l = numsOf(W.slice(m.index + m[0].length).replace(/^ to the nearest [\d,]+/i, '')).filter(v => v > 0), g = l.filter(ok); return l.length > 2 && l.length < 8 && g.length === A.length && g.every(hit) && l.every(v => v >= T - r - 1e-9 && v <= T + r + 1e-9) ? { kind: 'zone', T, r, l, ok: g, cfg: { n: g[0], from: T - r, to: T + r, round: null } } : null;
    }
    /* more than, less than, between */
    if (/circle/i.test(W) && (m = new RegExp(`numbers? (?:that (?:is|are) )?(?:(greater|more|less|smaller) than ${NU}|between ${NU} and ${NU})`, 'i').exec(W)) && !/[+−×÷]/.test(W)) {
      const l = numsOf(W.slice(m.index + m[0].length)), x = m[1] ? n0(m[2]) : n0(m[3]), y = m[1] ? null : n0(m[4]), up = /greater|more/i.test(m[1] || ''), ok = l.filter(v => m[1] ? (up ? v > x : v < x) : v > x && v < y); if (l.length < 3 || l.length > 7 || !ok.length || ok.length !== A.length || !ok.every(hit)) return null;
      const v = l.concat(x, y == null ? [] : y), lo = Math.min(...v), hi = Math.max(...v), st = [0.1, 1, 10, 100, 1000].find(q => Math.ceil(hi / q - 1e-9) - Math.floor(lo / q + 1e-9) <= 13), a = R9(Math.floor(lo / st + 1e-9) * st), b = R9(Math.ceil(hi / st - 1e-9) * st); if (st == null || (b - a) / st < 3 || v.some(q => dpOf(q) > 2)) return null;
      return { kind: 'zone', x, y, up, l, ok, a, b, st, cfg: { n: x, from: a, to: b, round: null } };
    }
    /* put big numbers on a line of ten blocks */
    if (/draw (?:an )?arrows?/i.test(W) && /estimate|about/i.test(W)) {
      m = /arrows? to (?:about |estimate |show )([^.]*)/i.exec(W); const l = m ? numsOf(m[1]) : [], a = num(C.from), b = num(C.to), st = (b - a) / 10, mid = (a + b) / 2; if (!l.length || l.length > 3 || !fin(st) || !P10(st) || st < 10 || l.some(v => v <= a || v >= b)) return null;
      const w = new RegExp(`closer to □ than □`).test(W) ? [...new Set(A)].filter(v => !l.some(q => near(q, v))).slice(0, 2) : []; if (w.length && !(l.length === 1 && w.length === 2 && Math.abs(l[0] - w[0]) < Math.abs(l[0] - w[1]))) return null; const q = /midpoint/i.test(W) ? 1 : 0; if (q && !hit(mid)) return null;
      return { kind: 'about', a, b, st, mid, l, w, q, cfg: { n: l[0], from: a, to: b, round: null } };
    }
    return null;
  }
  const cntW = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;
  function think(C) {
    const NL = window.AwsajNL, Q = NL && NL.problem(); if (!Q) return null; if (!Q.ans && Q.el) { const v = [...Q.el.querySelectorAll('.aval')].map(e => e.textContent.trim()).join(' ').replace(/^=\s*/, ''); if (v) { Q.ans = v; Q.A = NL.numsOf(v); } }
    const { near, numsOf } = NL, W = Q.words, A = Q.A, An = Q.ans, has = v => numsOf(W).some(x => near(x, v)), hit = v => A.some(x => near(x, v));
    const mk = (kind, o) => { const c = Object.assign({}, C); c._p = Object.assign({ kind }, o); return c; };
    if (C.showHalf == null && C.round == null && !/round/i.test(W)) { const p = arrows(Q, C); if (p) { const c = Object.assign({}, C, { n: p.l[0] }); c._p = p; if (!p.draw) c.hideN = true; return c; } }
    { const p = nearK(W, A, An, C, NL); if (p) { const { cfg, ...o } = p, c = mk(o.kind, o); Object.assign(c, cfg); if (cfg.round || cfg.half) { delete c.from; delete c.to; } delete c.levels; if (!cfg.showHalf) delete c.showHalf; return c; } }
    if (/\bround/i.test(W) && !/estimate|sum|total|[+×÷]|\d − \d/i.test(W)) {
      const n = num(C.n), wr = /nearest (\d[\d,]*)/i.exec(W), r = wr ? num(wr[1].replace(/,/g, '')) : C.round != null ? num(C.round) : inferRound(C, num(C.from), num(C.to)), R = fin(n) && fin(r) && r > 0 ? rounding({ n, r }) : null; if (!R || !has(n) || near(R.lo, n) || !hit(R.to) || new Set((W.match(/nearest [\w,]+/gi) || []).map(t => t.toLowerCase().replace(/,$/, ''))).size > 1 && !/says/i.test(W)) return null;
      if (/smallest|greatest|which numbers|circle all|digits/i.test(W)) return null; const c = mk('round', { n, R }); c.round = r; delete c.from; delete c.to; delete c.levels; delete c.showHalf; return c;
    }
    if (/round|nearest|closer|estimate|between \d|halfway/i.test(W) && !/number at the arrow/i.test(W) || C.showHalf || C.round != null) return null;
    const pic = Q.el ? [...Q.el.querySelectorAll('svg text')].filter(t => !t.closest('.answer, .a, .aval')).map(t => t.textContent.trim()) : [], picN = pic.filter(t => /^\d+(\.\d+)?$/.test(t)).map(Number);
    /* compare: < > =, which is greater */
    const sy = (An.match(/[<>=]/g) || []), jam = /(\d+\.\d+\.\d+)/.exec(W);
    if (/compare|write (<|>)|which is (greater|less|smaller|bigger)/i.test(W) && !/[÷×+]/.test(W)) {
      let ns = numsOf(W); if (jam && A.length === 1) { const a = String(A[0]), t = jam[1]; ns = t.endsWith(a) ? [parseFloat(t.slice(0, -a.length)), A[0]] : t.startsWith(a) ? [A[0], parseFloat(t.slice(a.length))] : []; }
      if (![2, 4].includes(ns.length) || ns.some(x => dpOf(x) > 2)) return null; const ps = [ns.slice(0, 2)].concat(ns.length > 2 ? [ns.slice(2)] : []), s = ps.map(p => near(p[0], p[1]) ? '=' : p[0] > p[1] ? '>' : '<'), wh = /which is/i.test(W);
      if (ps.some(p => Math.ceil(Math.max(...p)) - Math.floor(Math.min(...p)) > 10 || near(p[0], p[1]))) return null;
      if (wh ? !(ps.length === 1 && near(A[0], /less|smaller/i.test(W) ? Math.min(...ns) : Math.max(...ns))) : !ps.every((_, i) => sy[i] === s[i])) return null;
      return mk('cmp', { ps, s, less: wh ? (/less|smaller/i.test(W) ? 1 : 0) : -1 });
    }
    /* order */
    if (/\border\b|ascending|descending/i.test(W) && A.length >= 3 && A.length <= 5 && !/circle|between|complete the/i.test(W)) {
      const up = A.every((v, i) => !i || v > A[i - 1]), dn = A.every((v, i) => !i || v < A[i - 1]); if (!up && !dn || up && /descending|greatest to|start with the greatest/i.test(W) || dn && /ascending order|smallest to|least to/i.test(W)) return null;
      const lo = Math.floor(Math.min(...A) + 1e-9), hi = Math.ceil(Math.max(...A) - 1e-9); if (hi - lo > 12 || A.some(v => dpOf(v) > 2)) return null; return mk('order', { l: A.slice(), dn });
    }
    /* put numbers on the line */
    if (/(draw (an )?arrows? to|mark and label|draw an arrow to show)/i.test(W) && !A.some(a => a > 10)) { const a = num(C.from), b = num(C.to), ns = numsOf(W).filter(v => dpOf(v) === 1 && v > a && v < b); if (ns.length && ns.length <= 3 && Math.abs(b - a - 1) < 1e-9 && numsOf(W).every(v => dpOf(v) <= 1)) return mk('mark', { a, b, ns, nm: ns.map(v => (new RegExp(`\\b([A-D])(?: is)? ${v}`).exec(W) || [])[1] || '') }); return null; }
    if (/circle|between|greatest number|smallest number/i.test(W) && !/arrow|a\)/i.test(W)) return null;
    /* a sequence: the terms are in the picture or in the words */
    if (/sequence|next (?:\d )?term|find the rule|missing terms|count in/i.test(W)) {
      const T = picN.length >= 3 ? picN : numsOf(W); let run = null; for (let i = 0; i + 2 < T.length; i++) { const d = R9(T[i + 1] - T[i]); if (d && near(R9(T[i + 2] - T[i + 1]), d)) { let e = i + 2; while (e + 1 < T.length && near(R9(T[e + 1] - T[e]), d)) e++; run = { t: T.slice(i, e + 1), d }; break; } }
      if (!run || Math.abs(run.d) >= 1.5 || run.t.length > 6) return null; const nx = [], L = run.t[run.t.length - 1]; for (let k = 1; k <= 3; k++) { const v = R9(L + k * run.d); if (hit(v)) nx.push(v); else if (k === 1) { if (A.length === 1 && near(A[0], Math.abs(run.d)) && v > 0) nx.push(v); else return null; } else break; }
      if (!nx.length || Number.isInteger(run.d) || !A.every(a => nx.some(x => near(x, a)) || near(a, Math.abs(run.d)) || run.t.some(x => near(x, a)) || /[(:]/.test(An) || hit(nx[nx.length - 1]) && near(A[0], Math.abs(run.d)))) return null;
      return mk('seq', { t: run.t, d: run.d, nx, rule: /rule/i.test(W) && !/rule is/i.test(W) && hit(Math.abs(run.d)) ? 1 : 0 });
    }
    /* 13 ÷ 10 */
    { const m = [...W.matchAll(/(?<![\d.])(\d{1,2}) ÷ 10(?!\d)/g)]; if (m.length === 1 && !/[<>+]/.test(W)) { const v = +m[0][1], n = v / 10; if (hit(R9(n)) && v % 10 && A.every(a => near(a, n) || has(a))) return mk('div10', { v, n: R9(n) }); return null; } }
    if (/[÷×]|\d \+ \d|\d − \d|<|>|[+−] ?□/.test(W)) return null;
    /* a line to read or to fill in: tenths */
    const iv = /interval/i.test(W), cm = /complete the number (line|track)/i.test(W), arr = /arrow|which number is at|□/i.test(W) && /arrow/i.test(W);
    if (!/draw/i.test(W) && (iv && A.length === 2 || cm && A.length <= 5 || arr && A.length === 1)) {
      let a = num(C.from), b = num(C.to); if (picN.length >= 2) { a = Math.min(...picN, ...(iv ? [] : A)); b = Math.max(...picN, ...(iv ? [] : A)); } if (!fin(a) || !fin(b) || !(b > a) || b - a > 2) return null;
      const st = iv ? A[0] : 0.1, ns = iv ? [A[1]] : A.slice().sort((x, y) => x - y), k = (b - a) / st; if (Math.abs(k - Math.round(k)) > 1e-6 || k > 14 || k < 3 || ns.some(v => v < a - 1e-9 || v > b + 1e-9 || Math.abs((v - a) / st - Math.round((v - a) / st)) > 1e-6)) return null;
      if (/each part|midpoint/i.test(W)) return null; return mk(ns.length > 1 ? 'fill' : 'arrow', { a: R9(a), b: R9(b), st, ns, iv: iv ? 1 : 0, cm: cm ? 1 : 0 });
    }
    /* ones, tenths and hundredths */
    const n = num(C.n); if (!fin(n) || dpOf(n) > 2 || dpOf(n) < 1 || n > 99) return null; const w = Math.floor(n + 1e-9), H = Math.round((n - w) * 100), t = Math.floor(H / 10), h = H % 10, D = { n, w, t, h, s: nfmt(n) };
    const dg = /(?:the|of the|value of the|what is the) (\d) in (?:each|□)?\s*(\d+\.\d+)|digit (\d)/i.exec(W) || /value of (?:the )?(\d)\b[^\d]*(\d+\.\d+)/i.exec(W);
    { const w1 = /the (\d) worth in (\d+\.\d+)/i.exec(W), w2 = /in (\d+\.\d+), what is the (\d) worth/i.exec(W), d = w1 ? +w1[1] : w2 ? +w2[2] : null, nn = w1 ? +w1[2] : w2 ? +w2[1] : null;   // "What is the 7 worth in 3.07?"
      if (d && near(nn, n)) { const at = t === d && h !== d && w % 10 !== d ? 1 : h === d && t !== d && w % 10 !== d ? 2 : 0; if (at && (!/\d/.test(An) || hit(at === 1 ? d / 10 : d / 100))) return mk('digit', Object.assign({ d, at }, D)); } }
    if (dg && dg[1] != null) { const d = +dg[1]; if (!near(+dg[2], n) || !/worth|value|\?/i.test(W)) return null; const at = t === d && h !== d && w % 10 !== d ? 1 : h === d && t !== d && w % 10 !== d ? 2 : 0; if (!at || !hit(at === 1 ? d / 10 : d / 100) && !(at === 1 ? /tenth/ : /hundredth/).test(An)) return null; return mk('digit', Object.assign({ d, at }, D)); }
    if (/fourth|quarter|interval|thousandth/i.test(W) || /1,?000/.test(An)) return null; if (/true or false|circle true|agree|is \w+ right|says/i.test(W) && !hit(n)) return null; if (/QR|dh\b|\bcm\b|\bm\b|kg/.test(W) || /which decimal|another way|the \d\b.*digit|make |cards/i.test(W)) return null;
    const parts = [n, w, t, h, 1, 10, 100, H, H / 10, t / 10, h / 100, w * 10 + t, Math.floor(w / 10), w % 10]; if (!A.length || !A.every(a => parts.some(p => near(p, a)))) return null;
    const giv = numsOf(W).some(x => near(x, n)); if (!hit(n) && !giv) return null; if (!hit(n) && !/(?:partition|break (?:it |them )?apart)|ones|tenths|draw|show|write/i.test(W)) return null;
    if (A.filter(a => dpOf(a) > 0 && !near(a, n) && !near(a, t / 10) && !near(a, h / 100)).length) return null;
    const ch = mk('place', Object.assign({ giv: giv && !hit(n) ? 1 : 0 }, D)); if (hit(n)) ch.hideN = true; return ch;
  }
  const near5 = (d, st) => Math.abs(d - st / 2) < 1e-6;
  function demo(ctx) {
    const D = ctx.loaded && ctx.loaded._p; if (!D) return null; const E = TK.EQ, y = t => `<span class="dm-y">${esc(t)}</span>`, o_ = t => `<span class="dm-o">${esc(t)}</span>`, g_ = t => `<span class="dm-g">${esc(t)}</span>`, a_ = t => `<span class="dm-a">${esc(t)}</span>`, b_ = t => `<b>${esc(t)}</b>`, N = v => nfmt(v);
    const rows = [], add = (say, V) => rows.push({ say, V }), end = (say, why, echo, V) => rows.push({ say: say + E.end(why, echo), V }), EQ2 = (l, r) => done => E.g(l) + '<span class="eq-op">=</span>' + E.a(r, done); let eq = null, hint = '';
    const Ln = (a, b, st) => ({ a: R9(a), b: R9(b), st }), hops = (k, a, st, n, c, lab) => Array.from({ length: Math.abs(n) }, (_, i) => ({ k, a: R9(a + i * st), b: R9(a + (i + 1) * st), c, lab: lab ? (st > 0 ? '+' : '−') + N(Math.abs(st)) : '' }));
    const side = (n, R, f) => R.half ? 'halfway' : R.to === R.hi ? 'after halfway' : 'before halfway', full = (a, st, v) => Math.floor((v - a) / st + 1e-6);
    if (D.kind === 'est') {
      const { R, ns, op, t } = D, f = i => v => nfmt(v, dpOf(R[i].r)), st = i => R9(R[i].r / 10), Ls = R.map((q, i) => Ln(q.lo, q.hi, st(i))), J = i => hops(i, R[i].lo, st(i), full(R[i].lo, st(i), ns[i]), i ? PU : OR), V = (k, h) => ({ L: Ls.slice(0, k), sep: 1, J: k > 1 ? J(0).concat(J(1)) : J(0), M: ns.slice(0, k).map((v, i) => ({ k: i, v, y: 1 })), nb: 1, halfs: R.slice(0, k).map(q => q.mid), tos: R.map((q, i) => i < h ? q.to : null) });
      R.forEach((q, i) => { add(`${y(N(ns[i]))} is between ${f(i)(q.lo)} and ${f(i)(q.hi)}. Halfway is ${g_(N(q.mid))}.`, V(i + 1, i)); const say = `${N(ns[i])} is ${side(ns[i], q)}. Round ${q.to === q.hi ? 'up' : 'down'} to ${a_(f(i)(q.to))}.`; if (op || !i) add(say, V(i + 1, i + 1)); else end(say, 'Look at the place we round to. It can be different each time.', `${N(ns[0])} rounds to ${b_(f(0)(R[0].to))}. ${N(ns[1])} rounds to ${b_(f(1)(q.to))}.`, V(2, 2)); });
      if (op) { const [p, q] = R.map((z, i) => f(i)(z.to)); end(`${p} ${op} ${q} = ${a_(N(t))}. So ${N(ns[0])} ${op} ${N(ns[1])} is about ${a_(N(t))}.`, 'Round numbers are easier to work with. The answer is close, not exact.', `${p} ${op === '+' ? 'plus' : 'minus'} ${q}. About ${b_(N(t))}.`, V(2, 2)); eq = done => E.g(N(ns[0])) + `<span class="eq-op">${op}</span>` + E.g(N(ns[1])) + '<span class="eq-op">is about</span>' + E.a(N(t), done); }
      hint = 'Drag the arrow. Which end is it closer to?';
    } else if (D.kind === 'many') {
      const { R, ns } = D, PN = { 0.01: 'hundredth', 0.1: 'tenth', 1: 'whole number' }; R.forEach((q, i) => { const n = ns ? ns[i] : D.n, st = R9(q.r / 10), f = v => nfmt(v, dpOf(q.r)), V = { L: [Ln(q.lo, q.hi, st)], J: hops(0, q.lo, st, full(q.lo, st, n), OR), M: [{ k: 0, v: n, y: 1 }], half: q.mid, nb: 1, to: q.to }, say = `${ns ? '' : `Nearest ${o_(PN[q.r] || N(q.r))}: `}${ns ? y(N(n)) : N(n)} is ${side(n, q)} (${g_(N(q.mid))}). Round ${q.to === q.hi ? 'up' : 'down'} to ${a_(f(q.to))}.`;
        if (!i) add(`${y(N(n))} is between ${f(q.lo)} and ${f(q.hi)}. Halfway is ${g_(N(q.mid))}.`, Object.assign({}, V, { to: null })); if (i < R.length - 1) add(say, V); else end(say, ns ? 'Each number goes to the end it is closer to. Halfway goes up.' : 'Each time we use a smaller or bigger bar. The number stays the same.', ns ? R.map((z, j) => `${N(ns[j])} rounds to ${b_(nfmt(z.to, dpOf(z.r)))}.`).join(' ') : `${N(n)} rounds to ${R.map(z => b_(nfmt(z.to, dpOf(z.r)))).join(', ')}.`, V); }); hint = 'Drag the arrow. Which end is it closer to?';
    } else if (D.kind === 'half') {
      const { a, b, h } = D, st = R9((b - a) / 10), L = [Ln(a, b, st)], J = hops(0, a, st, 5, OR), M = w => [{ k: 0, v: h, q: 1, w }];
      add(`The line goes from ${y(N(a))} to ${y(N(b))}. There are 10 blocks. Each block is ${o_(N(st))}.`, { L, J: [], M: [], nb: 1 }); add(`Halfway is 5 blocks. Count ${o_('5 blocks')} from ${N(a)}.`, { L, J, M: M(0), nb: 1 }); end(`Halfway between ${N(a)} and ${N(b)} is ${a_(N(h))}.`, 'There are 5 blocks on each side.', `Halfway is ${b_(N(h))}.`, { L, J, M: M(1), nb: 1 }); eq = done => '<span class="eq-op">Halfway is</span>' + E.a(N(h), done); hint = 'Count 5 blocks from the start.';
    } else if (D.kind === 'betw') {
      const { n, R } = D, w = { 10: 'ten', 100: 'hundred', 1000: 'thousand', 10000: 'ten thousand', 100000: 'hundred thousand' }[R.r], k = R9(R.lo / R.r), L = [Ln(0, R.r * 10, R.r)], J = hops(0, 0, R.r, k, OR), V = (j, x) => ({ L, J: j ? J : [], M: [{ k: 0, v: n, y: 1 }], open: x ? R.lo : null, es: x ? [R.lo, R.hi] : null });
      add(`The line goes from 0 to ${N(R.r * 10)}. Each block is ${o_(N(R.r))}.`, V(0)); add(k ? `Count ${o_(cntW(k, `full ${w}`))}. That is ${o_(N(R.lo))}.` : `${N(n)} is in the first block.`, V(1)); end(`${y(N(n))} is past ${a_(N(R.lo))}. It is before ${a_(N(R.hi))}.`, `The next ${w} after ${N(R.lo)} is ${N(R.hi)}.`, `${N(n)} is between ${b_(N(R.lo))} and ${b_(N(R.hi))}.`, V(1, 1)); hint = 'Which block is the arrow in?';
    } else if (D.kind === 'about') {
      const { a, b, st, mid, l, w, q } = D, L = [Ln(a, b, st)], u = l.slice().sort((p, z) => p - z), J = v => hops(0, a, st, full(a, st, v), OR), M = j => u.slice(0, j).map((v, i) => ({ k: 0, v, ans: i === j - 1 ? 1 : 0, c: BL }));
      add(`The line goes from ${N(a)} to ${N(b)}. Each block is ${o_(N(st))}.`, { L, J: [], M: [] }); add(`Halfway is ${q ? a_(N(mid)) : g_(N(mid))}. It has 5 blocks on each side.`, { L, J: [], M: [], half: mid });
      u.forEach((v, i) => { const k = full(a, st, v), p = R9(a + k * st), d = R9(v - p), at = d === 0 ? `at ${N(p)}` : near5(d, st) ? `halfway between ${N(p)} and ${N(R9(p + st))}` : d < st / 2 ? `just past ${N(p)}` : `just before ${N(R9(p + st))}`, V = { L, J: J(v), M: M(i + 1), half: mid };
        const say = `${y(N(v))}: count ${o_(cntW(k, 'full block'))}. The arrow is ${at}.`; if (i < u.length - 1) add(say, V); else { if (w.length) { add(say, V); end(`${N(v)} is closer to ${a_(N(w[0]))} than ${a_(N(w[1]))}.`, `It is ${N(R9(Math.abs(v - w[0])))} away from ${N(w[0])}. It is ${N(R9(Math.abs(v - w[1])))} away from ${N(w[1])}.`, `${N(v)} is closer to ${b_(N(w[0]))}.`, V); } else end((q ? `Halfway is ${a_(N(mid))}. ` : '') + say, 'The full blocks show us which part of the line.', d === 0 ? `Count ${cntW(k, 'block')}. ${b_(N(v))}.` : `${N(v)} is ${at}.`, V); } }); hint = 'Drag the arrow to where the number goes.';
    } else if (D.kind === 'zone') {
      const { l, ok } = D, u = l.slice().sort((p, q) => p - q), isOk = v => ok.some(x => Math.abs(x - v) < 1e-9), M = w => u.map(v => ({ k: 0, v, ans: w && isOk(v) ? 1 : 0, c: INK })), oks = ok.slice().sort((p, q) => p - q);
      if (D.T != null) {
        const { T, r } = D, h = R9(r / 2), lo = R9(T - h), hi = R9(T + h), L = [Ln(R9(T - r), R9(T + r), h)], J = [{ k: 0, a: lo, b: T, c: OR }, { k: 0, a: T, b: hi, c: OR }], V = (z, w) => ({ L, J: z ? J : [], M: w ? M(w > 1) : [], nb: 1, noN: 1 });
        add(`${y(N(T))} is in the middle. The next numbers are ${N(R9(T - r))} and ${N(R9(T + r))}. Halfway is ${o_(N(lo))} and ${o_(N(hi))}.`, V(0, 0)); add(`The colored blocks round to ${N(T)}. They start at ${o_(N(lo))} and stop just before ${o_(N(hi))}.`, V(1, 0));
        if (D.ends > 1) end(`The ${D.ends === 2 ? 'greatest' : 'smallest'} is ${a_(N(ok[0]))}.`, D.ends === 2 ? `${N(hi)} rounds up to ${N(R9(T + r))}, so we stop at ${N(ok[0])}.` : `${N(lo)} is halfway, so it rounds up to ${N(T)}.`, `The ${D.ends === 2 ? 'greatest' : 'smallest'} is ${b_(N(ok[0]))}.`, V(1, 2));
        else if (D.ends) end(`The smallest is ${a_(N(ok[0]))}. The greatest is ${a_(N(ok[1]))}.`, `${N(hi)} rounds up to ${N(R9(T + r))}, so we stop at ${N(ok[1])}.`, `Smallest ${b_(N(ok[0]))}. Greatest ${b_(N(ok[1]))}.`, V(1, 2));
        else { add('Put each number on the line. Is it in a colored block?', V(1, 1)); end(`${ok.map(v => a_(N(v))).join(', ')} ${ok.length > 1 ? 'round' : 'rounds'} to ${N(T)}.`, u.includes(hi) || oks[0] === lo ? `Halfway rounds up: ${[oks[0] === lo ? `${N(lo)} rounds to ${N(T)}` : '', u.includes(hi) ? `${N(hi)} rounds to ${N(R9(T + r))}` : ''].filter(Boolean).join(', and ')}.` : `${ok.length > 1 ? 'They are' : 'It is'} closer to ${N(T)} than to ${N(R9(T - r))} or ${N(R9(T + r))}.`, ok.length < 3 ? `${oks.map(v => b_(N(v))).join(' and ')} ${ok.length > 1 ? 'round' : 'rounds'} to ${N(T)}.` : `${b_(String(ok.length))} numbers round to ${N(T)}.`, V(1, 2)); }
        hint = `Drag the arrow. Does it round to ${N(T)}?`;
      } else {
        const { x, y: z, up, a, b, st } = D, L = [Ln(a, b, st)], zn = z == null ? (up ? [x, b] : [a, x]) : [x, z], wd = z == null ? (up ? 'more' : 'less') : '', V = w => ({ L, J: [], M: w ? M(w > 1) : [], bd: zn, edge: z == null ? [x] : [x, z] });
        add(`Find ${z == null ? o_(N(x)) : `${o_(N(x))} and ${o_(N(z))}`} on the line. ${z == null ? `Numbers ${wd} than ${N(x)} are ${up ? 'after' : 'before'} it.` : 'We need the numbers in the middle.'}`, V(0)); add('Put each number on the line. Is it in the colored part?', V(1)); end(`${ok.map(v => a_(N(v))).join(', ')} ${ok.length > 1 ? 'are' : 'is'} ${z == null ? `${wd} than ${N(x)}` : `between ${N(x)} and ${N(z)}`}.`, 'On the line, numbers get bigger as we go right.', `${ok.map(N).map(b_).join(', ')}. ${z == null ? `${wd[0].toUpperCase() + wd.slice(1)} than ${N(x)}` : `Between ${N(x)} and ${N(z)}`}.`, V(2)); hint = 'Drag the arrow. Is it in the right part?';
      }
    } else if (D.kind === 'round') {
      const { n, R } = D, st = R9(R.r / 10), L = [Ln(R.lo, R.hi, st)], f = v => nfmt(v, dpOf(R.r)), k = Math.floor((n - R.lo) / st + 1e-6), J = hops(0, R.lo, st, k, OR), m = [{ k: 0, v: n, y: 1 }], up = R.to === R.hi, V = (j, h) => ({ L, J: j ? J : [], M: m, half: h ? R.mid : null, nb: 1, to: h > 1 ? R.to : null });
      add(`${y(N(n))} is between ${f(R.lo)} and ${f(R.hi)}. Each block is ${o_(N(st))}.`, V(0, 0)); add(k ? `Count ${o_(cntW(k, 'full block'))} from ${f(R.lo)}. Then find ${N(n)}.` : `${N(n)} is in the first block, near ${f(R.lo)}.`, V(1, 0)); add(`Halfway is ${g_(N(R.mid))}. Is ${N(n)} before or after halfway?`, V(1, 1));
      if (D.near) end(`${N(n)} is ${up ? 'after' : 'before'} halfway. It is closer to ${a_(f(R.to))}.`, `${N(n)} is ${N(R9(Math.abs(R.to - n)))} away from ${f(R.to)}. It is ${N(R9(Math.abs((up ? R.lo : R.hi) - n)))} away from ${f(up ? R.lo : R.hi)}.`, `${N(n)} is closer to ${b_(f(R.to))}.`, V(1, 2));
      else end(`${N(n)} is ${R.half ? 'halfway' : up ? 'after halfway' : 'before halfway'}. Round ${up ? 'up' : 'down'} to ${a_(f(R.to))}.`, R.half ? 'At halfway, we always round up.' : `${N(n)} is closer to ${f(R.to)} than to ${f(up ? R.lo : R.hi)}.`, `${N(n)} rounds to ${b_(f(R.to))}.`, V(1, 2));
      eq = done => E.g(N(n)) + `<span class="eq-op">${D.near ? 'is closer to' : 'rounds to'}</span>` + E.a(f(R.to), done); hint = 'Drag the arrow. Which end is it closer to?';
    } else if (D.kind === 'tens') {
      const { a, b, l, draw, est } = D, p_ = t => `<span class="dm-p">${esc(t)}</span>`, one = b - a === 10, big = Ln(a, b, 10), ten = v => Math.floor(v / 10) * 10, OP = t => `<span class="eq-op">${esc(t)}</span>`;
      const cl = (x, y, st) => { const q = []; for (let v = x; v <= y; v += st) q.push(v); return q.length > 4 ? `${q[0]}, ${q[1]} … ${y}` : q.join(', '); }, al = l.length > 1 ? 'arrows are' : 'arrow is';
      const ar = (v, k, w, i) => Object.assign({ k, v, q: draw ? 0 : 1, w }, draw ? { ans: w === 1 ? 1 : 0, y: 0, c: BL } : {}, D.tag ? { t: D.tag[i] } : {});
      const near10 = v => { const o = v % 10, x = ten(v); return o === 5 ? `halfway between ${x} and ${x + 10}` : o < 5 ? `just past ${x}` : o > 8 || o === 7 || o === 6 || o === 8 ? `close to ${x + 10}` : ''; };
      if (one) {                                    // a line of 10 ones that does not start at 0 (28 to 38)
        const L = [Ln(a, b, 1)], u = l.slice().sort((x, y) => x - y), J = v => hops(0, a, 1, v - a, PU), M = (j, x) => u.map((v, i) => i < j ? ar(v, 0, i === j - 1 && !x ? 1 : x ? 1 : 2, i) : draw ? null : ar(v, 0, 0, i)).filter(Boolean);
        add(`The line goes from ${y(N(a))} to ${y(N(b))}. There are 10 blocks. Each block is ${p_('1')}.`, { L, J: [], M: M(0) });
        u.slice(0, -1).forEach((v, i) => add(`Count on from ${N(i ? u[i - 1] : a)}: ${cl((i ? u[i - 1] : a) + 1, v, 1)}. ${draw ? `Draw the arrow at ${a_(N(v))}.` : `This arrow is on ${a_(N(v))}.`}`, { L, J: J(v), M: M(i + 1) }));
        const v = u[u.length - 1], f = u.length > 1 ? u[u.length - 2] : a; if (u.length === 1) add(`Start at ${N(a)}. Count the blocks: ${p_(cl(a + 1, v, 1))}.`, { L, J: J(v), M: M(0) });
        end(`${u.length > 1 ? `Count on: ${cl(f + 1, v, 1)}. ` : ''}${draw ? `Draw ${u.length > 1 ? 'an' : 'the'} arrow at ${a_(N(v))}.` : `The arrow is on ${a_(N(v))}${D.not ? `, not ${N(D.not)}` : ''}.`}`, D.one ? 'Each block is 1, not 10.' : `${N(a)} and ${N(v - a)} more is ${N(v)}.`, `Start at ${N(a)}. Count ones. ${b_(N(v))}.`, { L, J: J(v), M: M(9, 1) });
      } else if (D.hid) {
        const [lo, hi] = D.hid, J = (hi - lo) / 10, M = x => (x ? l : []).map(v => Object.assign(ar(v, 0, 1, 0), { q: 1 })); add(`Each block is ${o_('10')}. The paint starts after ${o_(N(lo))}.`, { L: [big], J: hops(0, 0, 10, lo / 10, OR), M: [], hid: [lo, hi] }); add(`The paint stops at ${o_(N(hi))}. It covers ${cntW(J, 'ten')}.`, { L: [big], J: hops(0, 0, 10, lo / 10, OR), M: [], hid: [lo, hi] });
        end(`Any number between ${N(lo)} and ${N(hi)} can be under it: ${l.map(v => a_(N(v))).join(' or ')}.`, `${N(l[0])} is more than ${N(lo)} and less than ${N(hi)}.`, `${b_(N(l[0]))} is between ${N(lo)} and ${N(hi)}.`, { L: [big], J: hops(0, 0, 10, lo / 10, OR), M: M(1), hid: [lo, hi] });
      } else if (l.length > 1 && new Set(l.map(ten)).size > 1) {   // arrows in different tens: each one on the first line
        const M = j => l.slice(0, j).map((v, i) => ar(v, 0, i === j - 1 ? 1 : 2, i)); add(`The line goes from ${a} to ${b}. Each block is ${o_('10')}.`, { L: [big], J: [], M: D.tag ? l.map((v, i) => Object.assign(ar(v, 0, 0, i), { q: 1, t: D.tag[i], hl: 1 })) : [] });
        l.forEach((v, i) => { const x = ten(v), say = `${y(N(v))}: count ${o_(cntW(x / 10, 'ten'))}. ${N(v)} is ${near10(v)}.${D.tag ? ` It is ${a_(D.tag[i])}.` : ''}`, V = { L: [big], J: hops(0, 0, 10, x / 10, OR), M: D.tag ? l.map((w, j) => Object.assign(ar(w, 0, j <= i ? 1 : 0, j), { q: 1, t: j <= i ? `${N(w)} = ${D.tag[j]}` : D.tag[j], hl: 1 })) : M(i + 1), open: v % 10 ? x : null };
          if (i < l.length - 1) add(say, V); else end(say, 'The tens tell us which block. The ones tell us how far.', `${N(v)} is ${near10(v)}.`, V); });
      } else if (l.every(v => v % 10 === 0)) {
        const v = l[0], J = hops(0, 0, 10, v / 10, OR), M = w => [ar(v, 0, w, 0)]; add(`The line goes from ${a} to ${b}. Each block is ${o_('10')}.`, { L: [big], J: [], M: draw ? [] : M(0) }); add(`Count the full tens: ${o_(cl(10, v, 10))}.`, { L: [big], J, M: draw ? [] : M(0) });
        end(`${draw ? 'Draw the arrow at' : 'The arrow is on'} ${a_(N(v))}.`, `${cntW(v / 10, 'ten')} is ${N(v)}.`, `${cntW(v / 10, 'ten')}. ${b_(N(v))}.`, { L: [big], J, M: M(1) });
      } else {
        const u = l.slice().sort((x, y) => x - y), x = ten(u[0]), T = x / 10, L = [big, Ln(x, x + 10, 1)], J0 = hops(0, 0, 10, T, OR), J = v => J0.concat(hops(1, x, 1, v - x, PU)), M = (j, k, z) => u.map((v, i) => i < j ? ar(v, k, z || i === j - 1 ? 1 : 2, i) : draw ? null : ar(v, k, 0, i)).filter(Boolean);
        add(draw ? `${u.map(v => y(N(v))).join(' and ')}. Count ${o_(cntW(T, 'full ten'))}${T ? `: ${cl(10, x, 10)}` : ''}. Then stop.` : `Count the full tens: ${o_(cl(10, x, 10))}. The ${al} past ${o_(cntW(T, 'ten'))}.`, { L: [big], J: J0, M: M(0, 0), h2: 1, open: x });
        add(`Open the next ten: ${N(x)} to ${N(x + 10)}. It has ${p_('10 ones')}.`, { L, J: J0, M: M(0, 1) });
        const v = u[u.length - 1], o = v - x; u.slice(0, -1).forEach((w, i) => add(`Count the ones: ${p_(cl((i ? u[i - 1] : x) + 1, w, 1))}. ${draw ? 'Draw an arrow at' : 'This arrow is on'} ${a_(N(w))}.`, { L, J: J(w), M: M(i + 1, 1) }));
        if (u.length === 1) add(`Count the ones: ${p_(cl(x + 1, v, 1))}.`, { L, J: J(v), M: M(0, 1) });
        const nb = [v - 1, v + 1].filter(w => w > x && w < x + 10), mid = o === 5;
        const fin_ = D.who ? `The arrow is about ${a_(N(v))}. ${a_(D.who)} is right.` : D.not ? `The arrow is about ${a_(N(v))}, not ${N(D.not)}.` : draw ? `${u.length > 1 ? `Count on: ${cl(u[u.length - 2] + 1, v, 1)}. ` : ''}Draw ${u.length > 1 ? 'an' : 'the'} arrow at ${a_(N(v))}.` : est ? `The arrow is about ${a_(N(v))}.${nb.length === 2 && !mid ? ` ${N(nb[0])} and ${N(nb[1])} are close too.` : ''}` : `${u.length > 1 ? `Count on: ${cl(u[u.length - 2] + 1, v, 1)}. ` : ''}The ${u.length > 1 ? 'next ' : ''}arrow is on ${a_(N(v))}.`;
        end(fin_, est && !draw || draw && est ? `It is ${near10(v)}.` : `${cntW(T, 'ten')} and ${cntW(o, 'one')} is ${N(v)}.`, est && !draw ? `About ${b_(N(v))}. It is ${near10(v)}.` : `${cntW(T, 'ten')}, ${cntW(o, 'one')}. ${b_(N(v))}.`, { L, J: J(v), M: M(9, 1, 1) });
      }
      if (!draw && !D.hid && l.length === 1) eq = done => OP(est ? 'The arrow is about' : 'The arrow is on') + E.a(N(l[0]), done);
      else if (!draw && l.length > 1) eq = done => OP('The arrows are on') + l.map(v => E.a(N(v), done)).join(OP('and'));
      hint = 'Tap a block to open it. Drag the arrow.';
    } else if (D.kind === 'place' || D.kind === 'digit') {
      const { n, w, t, h, s } = D, p2 = t => `<span class="dm-p">${esc(t)}</span>`, ti = R9(w + t / 10), L0 = Ln(w, w + 1, 0.1), L1 = Ln(ti, R9(ti + 0.1), 0.01), dig = D.kind === 'digit', q = !dig && !D.giv, two = h > 0, pt = `${cntW(w, 'one')}, ${cntW(t, 'tenth')}${two ? `, ${cntW(h, 'hundredth')}` : ''}`;
      const m = (k, w1) => q ? { k, v: n, q: 1, w: w1 } : { k, v: n, w: 0, y: 1 }, J0 = hops(0, w, 0.1, t, OR), J1 = hops(1, ti, 0.01, h, PU), Z = (J, k, w1, x) => ({ L: k ? [L0, L1] : [L0], J, M: [k ? { k: 0, v: ti, c: OR } : null, k ? m(1, w1) : two ? null : m(0, w1)].filter(Boolean).concat(x || []), h2: two ? 1 : 0 });
      add(`${q ? '' : `${y(s)}. `}Start with ${cntW(w, 'one')}. The number is between ${w} and ${w + 1}.`, Z([], 0));
      add(t ? `Each block is 1 tenth. Count ${o_(cntW(t, 'tenth'))}${two ? `. That is ${o_(N(ti))}` : ''}.` : `There are ${o_('0 tenths')}. Stay at ${w}.`, two ? { L: [L0], J: J0, M: [{ k: 0, v: ti, c: OR }], h2: 1 } : Z(J0, 0));
      if (two) { add(`Open the next block: ${N(ti)} to ${N(R9(ti + 0.1))}. Each small block is 1 hundredth.`, Z(J0, 1)); add(`Count ${p2(cntW(h, 'hundredth'))}.`, Z(J0.concat(J1), 1)); }
      if (dig) { const v = D.at === 1 ? R9(t / 10) : R9(h / 100), wd = D.at === 1 ? 'tenth' : 'hundredth', c = D.at === 1 ? o_ : p2; end(`The ${c(String(D.d))} is ${c(cntW(D.d, wd))}. It is worth ${a_(N(v))}.`, D.at === 1 ? 'The first digit after the point is tenths.' : 'The second digit after the point is hundredths.', `The ${D.d} is ${cntW(D.d, wd)}. ${b_(N(v))}.`, Z(two ? J0.concat(J1) : J0, two ? 1 : 0, 1)); hint = `Zoom in. Find ${s}.`; }
      else { const tm = [w ? String(w) : '', t ? o_(N(t / 10)) : '', h ? p2(N(h / 100)) : ''].filter(Boolean), sum = tm.length > 1 ? tm.join(' + ') : t ? o_(cntW(t, 'tenth')) : p2(cntW(h, 'hundredth')); if (q) end(`${sum} = ${a_(s)}.`, two ? '10 hundredths make 1 tenth. 10 tenths make 1.' : '10 tenths make 1 whole.', `${pt}. ${b_(s)}.`, Z(two ? J0.concat(J1) : J0, two ? 1 : 0, 1)); else end(`${esc(s)} is ${a_(cntW(w, 'one'))}, ${a_(cntW(t, 'tenth'))}${two ? `, ${a_(cntW(h, 'hundredth'))}` : ''}.`, two ? '10 hundredths make 1 tenth. 10 tenths make 1.' : '10 tenths make 1 whole.', `${esc(s)} is ${b_(pt)}.`, Z(two ? J0.concat(J1) : J0, two ? 1 : 0, 1));
        hint = two ? 'Tap a block to open it. Drag the arrow.' : 'Drag the arrow along the tenths.'; }
    } else if (D.kind === 'arrow' || D.kind === 'fill') {
      const { a, b, st, ns, iv } = D, L = [Ln(a, b, st)], k = Math.round((b - a) / st), M = (j, x) => ns.map((v, i) => ({ k: 0, v, q: 1, w: i < j ? (x ? 1 : 2) : 0 })), stp = v => Math.round((v - a) / st), whole = Math.abs(b - a - 1) < 1e-9, tn = st === 0.1 ? '1 tenth' : N(st);
      if (whole) { add(`The line goes from ${N(a)} to ${N(b)}. There are ${y(String(k))} equal blocks.`, { L, J: [], M: M(0) }); add(iv ? `1 whole ÷ ${k} = ${o_(N(st))}. Each block is ${o_(N(st))}.` : `Each block is ${o_('1 tenth')}. That is ${o_('0.1')}.`, { L, J: hops(0, a, st, 1, OR, 1), M: M(0) }); }
      else add(`Each block is ${o_(tn)}. That is ${o_(N(st))}.`, { L, J: hops(0, a, st, 1, OR, 1), M: M(0) });
      if (ns.length === 1) { const v = ns[0], j = stp(v), J = hops(0, a, st, j, OR); add(`Start at ${N(a)}. Count ${o_(cntW(j, 'block'))}${D.cm ? '' : ' to the arrow'}.`, { L, J, M: M(0) }); end(`${a ? `${N(a)} + ` : ''}${j} × ${N(st)} = ${a_(N(v))}.`, `Each block is ${N(st)}.`, `${cntW(j, 'block')} of ${N(st)}. ${b_(N(v))}.`, { L, J, M: M(1, 1) }); }
      else { const J = hops(0, a, st, stp(ns[ns.length - 1]), OR); add(`Count on by ${o_(N(st))} from ${N(a)}. Say each number.`, { L, J, M: M(0) }); end(`The missing numbers are ${ns.map(v => a_(N(v))).join(', ')}.`, `Each block is ${N(st)} more.`, `Count by tenths. ${b_(ns.map(N).join(', '))}.`, { L, J, M: M(9, 1) }); }
      hint = 'Tap a number on the line. Say it.';
    } else if (D.kind === 'mark') {
      const { a, b, ns, nm } = D, L = [Ln(a, b, 0.1)], j = v => Math.round((v - a) * 10), ord = n => n + (n === 1 ? 'st' : n === 2 ? 'nd' : n === 3 ? 'rd' : 'th'), CO = [OR, GR, '#7b3fb5'], M = k => ns.slice(0, k).map((v, i) => ({ k: 0, v, c: CO[i] }));
      add(`The line goes from ${N(a)} to ${N(b)}. Each block is ${o_('1 tenth')}.`, { L, J: [], M: [] }); ns.forEach((v, i) => { const o = { L, J: hops(0, a, 0.1, j(v), CO[i]), M: M(i + 1) }; if (i < ns.length - 1) add(`${nm[i] ? nm[i] + ': ' : ''}${y(N(v))}. Count ${cntW(j(v), 'tenth')} from ${N(a)}.`, o); else { add(`${nm[i] ? nm[i] + ': ' : ''}${y(N(v))}. Count ${cntW(j(v), 'tenth')} from ${N(a)}.`, o); end(`${ns.map((z, q) => `${nm[q] ? `${nm[q]} (${N(z)})` : N(z)} is on the ${a_(ord(j(z)) + ' mark')}`).join('. ')}.`, 'Each mark is 1 tenth more.', `${N(v)} is ${cntW(j(v), 'tenth')} after ${N(a)}. ${b_(ord(j(v)) + ' mark')}.`, o); } }); hint = 'Drag the marker to each number.';
    } else if (D.kind === 'cmp') {
      const nl = D.ps.length; D.ps.forEach((p, i) => {
        const [x, z] = p, dp = Math.max(dpOf(x), dpOf(z)), f = v => nfmt(v), lo = Math.floor(Math.min(x, z) + 1e-9), hi = Math.max(lo + 1, Math.floor(Math.max(x, z) + 1e-9) + (Number.isInteger(Math.max(x, z)) && Math.max(x, z) > lo ? 0 : 1)), st = hi - lo <= 1 ? 0.1 : hi - lo <= 2 ? 0.2 : 1, L0 = Ln(lo, hi, st), same1 = Math.floor(x + 1e-9) === Math.floor(z + 1e-9), tx = Math.floor(R9(x * 10)), same2 = same1 && tx === Math.floor(R9(z * 10)) && dp > 1, L = same2 ? [L0, Ln(tx / 10, (tx + 1) / 10, 0.01)] : [L0], K = same2 ? 1 : 0, last = i === nl - 1, big = Math.max(x, z);
        const mm = l => l.map(v => ({ k: K, v, c: v === x ? OR : GR })), V = (l, all) => ({ L: all ? L : [L0], J: [], M: mm(l), h2: D.ps.some(q => Math.floor(q[0] * 10 + 1e-6) === Math.floor(q[1] * 10 + 1e-6)) ? 1 : 0 }), on = v => Math.floor(v + 1e-9), tt = v => Math.floor(R9(v * 10)) % 10, pre = i ? 'Next. ' : '';
        if (same1) add(`${pre}${o_(f(x))} and ${g_(f(z))}: both have ${cntW(on(x), 'one')}. Look at the tenths.`, V([], 0)); else add(`${pre}Look at the ones. ${o_(f(x))} has ${cntW(on(x), 'one')}. ${g_(f(z))} has ${cntW(on(z), 'one')}.`, V([], 0));
        if (same2) add(`Both have ${cntW(tt(x), 'tenth')}. Open that block to see the hundredths.`, V([], 1)); else if (same1 && nl === 1) add(`${o_(f(x))} has ${cntW(tt(x), 'tenth')}. ${g_(f(z))} has ${cntW(tt(z), 'tenth')}.`, V([x], 1));
        const w = D.s[i] === '>' ? 'more than' : 'less than'; if (!last) add(`Put both on the line. ${f(big)} is more to the right. So ${f(x)} ${g_(D.s[i])} ${f(z)}.`, V([x, z], 1));
        else { if (nl === 1 || same2) add(`Put ${same1 && !same2 && nl === 1 ? g_(f(z)) : 'both'} on the line. Which is more to the right?`, V([x, z], 1)); const done = nl > 1 ? `${D.ps.slice(0, -1).map((q, j) => `${f(q[0])} ${a_(D.s[j])} ${f(q[1])}`).join('. ')}. ` : ''; if (D.less >= 0) end(`${f(big)} is more to the right. ${a_(f(D.less ? Math.min(x, z) : big))} is ${D.less ? 'less' : 'greater'}.`, 'Numbers get greater as we go right.', `${f(x)} is ${b_(w)} ${f(z)}.`, V([x, z], 1)); else end(`${done}${f(big)} is more to the right. So ${f(x)} ${a_(D.s[i])} ${f(z)}.`, 'Numbers get greater as we go right.', `${f(x)} is ${b_(w)} ${f(z)}.`, V([x, z], 1)); }
      }); if (nl === 1 && D.less < 0) eq = done => E.g(nfmt(D.ps[0][0])) + E.a(D.s[0], done) + E.g(nfmt(D.ps[0][1])); hint = 'Zoom in. Which number is more to the right?';
    } else if (D.kind === 'order') {
      const l = D.l, lo = Math.floor(Math.min(...l) + 1e-9), hi = Math.ceil(Math.max(...l) - 1e-9), L = [Ln(lo, hi, hi - lo <= 1 ? 0.1 : hi - lo <= 2 ? 0.2 : 1)], up = l.slice().sort((a, b) => a - b), CO = [OR, GR], M = k => up.slice(0, k).map((v, i) => ({ k: 0, v, c: CO[i % 2] })), wh = [...new Set(up.map(v => Math.floor(v + 1e-9)))];
      add(`Look at the ones first. The numbers are between ${lo} and ${hi}.`, { L, J: [], M: [] }); const one = v => Math.floor(v + 1e-9), gr = wh.map(q => up.filter(v => one(v) === q)).find(q => q.length > 1) || up.slice(0, 2), g2 = gr.slice(0, 2), same = one(g2[0]) === one(g2[1]), st = same && Math.floor(R9(g2[0] * 10)) === Math.floor(R9(g2[1] * 10)), MM = l => ({ L, J: [], M: up.map((v, i) => ({ k: 0, v, c: CO[i % 2] })).filter(m => l.includes(m.v)) });
      add(same ? `${o_(nfmt(g2[0]))} and ${o_(nfmt(g2[1]))} both have ${cntW(one(g2[0]), 'one')}${st ? ' and the same tenths. Look at the hundredths' : '. Look at the tenths'}.` : `${o_(nfmt(g2[0]))} has fewer ones than ${o_(nfmt(g2[1]))}. It comes first.`, MM(g2)); add('Put the other numbers on the line.', MM(up)); end(`${D.dn ? 'Read from right to left' : 'Read from left to right'}: ${l.map(v => a_(nfmt(v))).join(', ')}.`, D.dn ? 'Descending: from greatest to least.' : 'Ascending: from least to greatest.', `Ones, then tenths, then hundredths. ${D.dn ? 'Greatest' : 'Least'}: ${b_(nfmt(l[0]))}.`, { L, J: [], M: M(9) }); hint = 'Find each number on the line. Then read them in order.';
    } else if (D.kind === 'seq') {
      const { t, d, nx } = D, all = t.concat(nx), lo = Math.min(...all), hi = Math.max(...all), ad = Math.abs(d), up = d > 0, u = ad >= 0.1 && dpOf(ad) === 1 && all.every(v => dpOf(v) < 2) ? 0.1 : 0.01, st = (hi - lo) / u <= 13.01 ? u : ad, L = [Ln(lo, hi, st)], dp = Math.max(...all.map(dpOf)), f = v => nfmt(v, dp), wd = up ? 'Add' : 'Subtract', J = n => all.slice(0, n).map((v, i) => ({ k: 0, a: v, b: all[i + 1], c: i < t.length - 1 ? OR : GR, lab: (up ? '+' : '−') + N(ad) })), M = w => t.map(v => ({ k: 0, v, c: OR })).concat(nx.map(v => ({ k: 0, v, q: 1, w })));
      add(`Look at the numbers: ${t.map(v => y(f(v))).join(', ')}. They go ${up ? 'up' : 'down'}.`, { L, J: [], M: M(0) }); add(`From ${f(t[0])} to ${f(t[1])} is ${o_(N(ad))}. Each jump is the same.`, { L, J: J(t.length - 1), M: M(0) }); add(`The rule is: ${wd.toLowerCase()} ${o_(N(ad))}. Jump ${nx.length === 1 ? 'one more time' : `${nx.length} more times`}.`, { L, J: J(all.length - 1), M: M(0) });
      const x = nx[nx.length - 1], p = all[all.length - 2]; end(`${f(p)} ${up ? '+' : '−'} ${N(ad)} = ${a_(f(x))}.${nx.length > 1 ? ` The next numbers are ${nx.map(v => a_(f(v))).join(', ')}.` : ` The next number is ${a_(f(x))}.`}`, 'The rule is the same for each jump.', `${wd} ${N(ad)} each time. ${b_(nx.map(f).join(', '))}.`, { L, J: J(all.length - 1), M: M(1) }); hint = `Start at ${f(t[0])}. ${wd} ${N(ad)} each time.`;
    } else if (D.kind === 'div10') {
      const { v, n } = D, w = Math.floor(v / 10), r = v % 10, L = [Ln(0, w + 1, w > 1 ? 0.2 : 0.1)]; if (w > 1) { L[0] = Ln(w, w + 1, 0.1); } const a = L[0].a, m = w1 => [{ k: 0, v: n, q: 1, w: w1 }], J = hops(0, w, 0.1, r, OR);
      add(`${y(`${v} ÷ 10`)}. Each 1 becomes ${o_('1 tenth')}. So ${v} ones become ${o_(`${v} tenths`)}.`, { L, J: [], M: m(0) }); add(w ? `10 tenths make 1. ${w > 1 ? `So ${w * 10} tenths make ${w}. ` : ''}${a ? `Start at ${w}.` : 'Jump to 1.'}` : 'Each part on the line is 1 tenth. Start at 0.', { L, J: a || !w ? [] : [{ k: 0, a: 0, b: w, c: GR, lab: '10 tenths' }], M: m(0) }); add(`Jump ${o_(cntW(r, 'tenth'))}${w ? ' more' : ''}.`, { L, J: (a || !w ? [] : [{ k: 0, a: 0, b: w, c: GR, lab: '10 tenths' }]).concat(J), M: m(0) });
      end(`${v} tenths is ${a_(N(n))}. So ${v} ÷ 10 = ${a_(N(n))}.`, 'When we divide by 10, the digits move 1 place right.', `${v} ÷ 10 is ${v} tenths. ${b_(N(n))}.`, { L, J: (a || !w ? [] : [{ k: 0, a: 0, b: w, c: GR, lab: '10 tenths' }]).concat(J), M: m(1) }); eq = EQ2(`${v} ÷ 10`, N(n)); hint = `Jump ${v} tenths.`;
    } else return null;
    const two = rows.some(r => (r.V.L.length > 1 || r.V.h2) && !r.V.sep), up = rows.some(r => r.V.J.length), arc = D.kind === 'seq';
    const steps = rows.map((r, i) => ({ say: r.say, run: S => { S.pl = Object.assign({ two, up, arc, few: D.kind === 'tens', tall: D.kind === 'about' }, r.V); },
      anim: c => { const M = window.AwsajMotion, svg = c.svg(), V = r.V; if (!M || !svg) return null; const was = i ? rows[i - 1].V : { L: [], J: [], M: [] }, bx = c.v.box, q = M.seq(svg), same = JSON.stringify(was.L[0]) === JSON.stringify(V.L[0]), jk = j => `${j.k}|${j.a}|${j.b}`, mk = m => `${m.k}|${m.v}|${m.q || 0}`, oj = new Set(same ? was.J.map(jk) : []); let om = new Set(same ? was.M.map(mk) : []);
        if (i && !same) q.fade([bx.querySelector('[data-pk="0"]')], { ms: 350 });
        if (V.L.length > 1 && !(same && was.L.length > 1)) { om = new Set(V.sep ? [...om].filter(t => t[0] === '0') : om); const z = bx.querySelector('[data-pz]'); if (z) q.fade([z], { ms: 450 }); q.grow([bx.querySelector('[data-pk="1"] > :first-child')], { from: 'left', ms: 700 }); q.fade([...bx.querySelectorAll('[data-pk="1"] > :not(:first-child)')], { ms: 350 }); }
        const nm = V.M.map((m, k) => k).filter(k => !om.has(mk(V.M[k]))).map(k => bx.querySelector(`[data-pm="${k}"]`)).filter(Boolean), nj = V.J.map((_, k) => k).filter(k => !oj.has(jk(V.J[k])));
        if (!arc && nj.length) q.appear(nj.map(k => bx.querySelector(`[data-pj="${k}"]`)).filter(Boolean), { gap: 220 });
        const hop = () => { if (!arc) return; [0, 1].forEach(ln => { const e = nj.filter(k => V.J[k].k === ln).map(k => bx.querySelector(`[data-pj="${k}"]`)).filter(Boolean); if (e.length) q.hop(e.map(x => x.querySelector('path')), { fill: V.J.find(j => j.k === ln).c, r: 13, show: e.map(x => [...x.querySelectorAll('polygon, text')]) }); }); };
        hop(); if (nm.length && i) q.appear(nm, { gap: 450 }); const as = bx.querySelectorAll('.pl-ans'), an = as[as.length - 1]; if (an) q.ring(an); else if (!nj.length && !nm.length) { const o = bx.querySelector('[data-po]'); if (o) q.ring(o); } return q.play(); } }));
    return { eq, steps, hint, kind: D.kind };
  }
  const txtW = (t, fs) => String(t).length * fs * 0.58;
  const txtAt = (cx, y, t, fs, c, cls) => `<text x="${cx.toFixed(1)}" y="${y}" font-size="${fs}" font-weight="700" text-anchor="middle" dominant-baseline="central" fill="${c}" pointer-events="none"${cls ? ` class="${cls}"` : ''}>${esc(String(t))}</text>`;
  // a big arrow from above with its number in a box (tip at x, y; the box may stand to the side when two arrows are close)
  const bigArrow = (x, y, c, w, t, col, o) => `<path d="M${x.toFixed(1)} ${y} L${(x - 19).toFixed(1)} ${y - 25} L${(x - 8).toFixed(1)} ${y - 25} L${(c - 8).toFixed(1)} ${y - 46} L${(c + 8).toFixed(1)} ${y - 46} L${(x + 8).toFixed(1)} ${y - 25} L${(x + 19).toFixed(1)} ${y - 25} Z" fill="${col}"/><rect x="${(c - w / 2).toFixed(1)}" y="${y - 98}" width="${w}" height="54" rx="13" fill="var(--win, #fff)" stroke="${col}" stroke-width="5"/>` + txtAt(c, y - 70, t, 36, o && o.ink || col, o && o.cls);
  const spread = (bs, PW) => { bs.sort((a, b) => a.x - b.x); for (let r = 0; r < 14; r++) { for (let i = 1; i < bs.length; i++) { const o = bs[i - 1].c + bs[i - 1].w / 2 + 8 - (bs[i].c - bs[i].w / 2); if (o > 0) { bs[i - 1].c -= o / 2; bs[i].c += o / 2; } } bs.forEach(z => { z.c = clamp(z.c, z.w / 2 + 4, PW - 4 - z.w / 2); }); } return bs; };
  // the picture of a Show me step: a bar of 10 blocks, and one block opened into 10 small ones under it. Counted blocks are colored
  function drawBlocks(ctx) {
    const { s, v } = ctx, p = s.pl, PW = 1000, xa = 56, xb = 944, BH = 62, rm = ctx.room ? ctx.room() : null, want = rm && rm.w > 60 && rm.h > 60 ? PW * rm.h / rm.w : 0, sep = !!p.sep, zo = p.L.length > 1 && !sep, up = zo ? 40 : 142, G = sep ? clamp(want - up - 92, 224, 270) : zo ? clamp(want - up - 92, 246, 330) : 0;
    const H = p.two || sep ? Math.max(up + G + 92, clamp(want, 378, 462)) : up + (p.nb || p.tall ? 126 : 92), dy = p.two && !zo && !sep ? (H - up - 92) / 2 : 0, Y = k => up + dy + k * G, x = (L, t) => xa + (t - L.a) / (L.b - L.a) * (xb - xa), SH = ctx._shows = []; let g = '';
    const open = zo ? p.L[1].a : p.open;
    if (zo) { const L = p.L[0], Z = p.L[1], a = x(L, Z.a), b = x(L, Z.b); g += `<g data-pz="1"><polygon points="${a.toFixed(1)},${Y(0) + BH / 2} ${b.toFixed(1)},${Y(0) + BH / 2} ${xb},${Y(1) - BH / 2} ${xa},${Y(1) - BH / 2}" fill="${OR}" opacity=".2"/></g>`; }
    p.L.forEach((L, k) => {
      const y = Y(k), n = Math.round((L.b - L.a) / L.st), bw = (xb - xa) / n, last = sep || k === p.L.length - 1, hf = p.halfs ? p.halfs[k] : k === 0 ? p.half : null, to = p.tos ? p.tos[k] : p.to, dp = Math.max(dpOf(L.st), dpOf(L.a)), ms = last ? p.M.map((m, i) => ({ m, i })).filter(z => z.m.k === k) : [], J = p.J.map((j, i) => ({ j, i })).filter(z => z.j.k === k), step = nfmt(L.st);
      g += `<g data-pk="${k}"><rect x="${xa}" y="${y - BH / 2}" width="${xb - xa}" height="${BH}" fill="var(--win, #fff)"/>`; const end = J.reduce((e, z) => Math.max(e, z.j.b), L.a);
      if (open != null && k === 0) g += `<rect data-po="1" x="${x(L, open).toFixed(1)}" y="${y - BH / 2}" width="${bw.toFixed(1)}" height="${BH}" fill="${OR}" fill-opacity=".25"/>`;
      if (p.hid && k === 0) { const h0 = x(L, p.hid[0]), h1 = x(L, p.hid[1]); g += `<rect data-po="1" x="${h0.toFixed(1)}" y="${y - BH / 2 - 8}" width="${(h1 - h0).toFixed(1)}" height="${BH + 16}" rx="14" fill="${PU}" fill-opacity=".45"/>`; }
      if (p.bd) g += `<rect data-po="1" x="${x(L, p.bd[0]).toFixed(1)}" y="${y - BH / 2}" width="${(x(L, p.bd[1]) - x(L, p.bd[0])).toFixed(1)}" height="${BH}" fill="${OR}" fill-opacity=".4"/>`;
      J.forEach(({ j, i }) => { g += `<g data-pj="${i}">`; const m = Math.round((j.b - j.a) / L.st); for (let q = 0; q < m; q++) { const X = x(L, j.a) + q * bw; g += `<rect x="${X.toFixed(1)}" y="${y - BH / 2}" width="${bw.toFixed(1)}" height="${BH}" fill="${j.c}"/>`; if (!p.noN && txtW(step, 24) < bw - 6) g += txtAt(X + bw / 2, y + 1, step, Math.min(32, Math.floor((bw - 10) / (step.length * 0.58))), '#fff'); } g += '</g>'; });
      for (let i = 0; i <= n; i++) g += `<line x1="${(xa + i * bw).toFixed(1)}" x2="${(xa + i * bw).toFixed(1)}" y1="${y - BH / 2}" y2="${y + BH / 2}" stroke="${INK}" stroke-width="5" pointer-events="none"/>`;
      g += `<path d="M${xa - 2.5} ${y - BH / 2} H${xb + 2.5} M${xa - 2.5} ${y + BH / 2} H${xb + 2.5}" stroke="${INK}" stroke-width="5"/>`;
      if (open != null && k === 0) g += `<rect x="${x(L, open).toFixed(1)}" y="${y - BH / 2}" width="${bw.toFixed(1)}" height="${BH}" fill="none" stroke="${OR}" stroke-width="8" rx="3"/>`;
      if (hf != null) { const X = x(L, hf); g += `<g data-po="2"><line x1="${X.toFixed(1)}" x2="${X.toFixed(1)}" y1="${y - BH / 2 - 10}" y2="${y + BH / 2 + 12}" stroke="${GR}" stroke-width="10" stroke-dasharray="15 9"/>${sep ? '' : txtAt(X, y + BH / 2 + 66, 'halfway', 28, GR)}</g>`; }
      if (p.edge) p.edge.forEach(t => { const X = x(L, t); g += `<line x1="${X.toFixed(1)}" x2="${X.toFixed(1)}" y1="${y - BH / 2 - 10}" y2="${y + BH / 2 + 12}" stroke="${OR}" stroke-width="11"/>`; });
      // the numbers stand under the lines between the blocks; a number still to find is not written
      const lab = i => nfmt(R9(L.a + i * L.st), dp), big = i => { const t = R9(L.a + i * L.st); return p.nb && (i === 0 || i === n || hf != null && Math.abs(t - hf) < 1e-9) || p.edge && p.edge.some(e => Math.abs(e - t) < 1e-9) || i === 0 && last && k || i === n && last && k || open != null && k === 0 && (Math.abs(t - open) < 1e-9 || Math.abs(t - open - L.st) < 1e-9); };
      const seen = i => { const t = R9(L.a + i * L.st), h = ms.find(z => Math.abs(z.m.v - t) < 1e-9); if (h && h.m.q && !h.m.w) return false; return !(p.few && last && (k || L.st === 1)) || i === 0 || i === n || t <= end + 1e-9; };
      const fs0 = 30, wm = Math.max(...Array.from({ length: n + 1 }, (_, i) => txtW(lab(i), fs0))), fs = wm + 8 <= bw ? fs0 : Math.max(22, Math.floor(fs0 * (bw - 8) / wm)), ev = Math.max(1, Math.ceil((txtW(lab(n), fs) + 6) / bw)); let used = [];
      for (const i of Array.from({ length: n + 1 }, (_, i) => i).sort((a, b) => big(b) - big(a))) { if (!seen(i) || !big(i) && i % ev) continue; const X = xa + i * bw, z = ms.find(q => Math.abs(q.m.v - R9(L.a + i * L.st)) < 1e-9 && (q.m.w || !q.m.q)), f = big(i) ? Math.min(38, fs + 10, open != null && k === 0 && L.st > 10 ? Math.max(20, Math.floor((bw - 8) / (lab(i).length * 0.58))) : 99) : fs, w = txtW(lab(i), f) / 2 + 2, c = clamp(X, w, PW - w); if (used.some(u => c + w > u[0] && c - w < u[1])) continue; used.push([c - w, c + w]); SH.push(lab(i)); g += txtAt(c, y + BH / 2 + 28, lab(i), f, z && (z.m.q || z.m.ans) || to != null && Math.abs(R9(L.a + i * L.st) - to) < 1e-9 || p.es && p.es.some(e => Math.abs(R9(L.a + i * L.st) - e) < 1e-9) ? BL : hf != null && Math.abs(R9(L.a + i * L.st) - hf) < 1e-9 ? GR : z ? (z.m.y ? '#a87400' : z.m.c || INK) : big(i) ? '#a94f00' : INK); }
      g += '</g>';
      const bs = spread(ms.map(({ m, i }) => { const hid = m.q && !m.w, t = m.t || (hid ? '?' : nfmt(m.v)), an = m.q && m.w === 1 || m.ans; return { i, x: x(L, m.v), c: x(L, m.v), w: Math.max(66, txtW(t, 36) + 26), t, hid, an, col: hid ? INK : m.q || an ? BL : m.y ? '#a87400' : m.c || OR }; }), PW);
      bs.forEach(z => { g += `<g data-pm="${z.i}"${z.an ? ' class="pl-ans"' : ''}>${bigArrow(z.x, y - BH / 2 - 3, z.c, z.w, z.t, z.col, { cls: z.an ? 'atxt' : '' })}</g>`; if (!z.hid) SH.push(z.t); });
    });
    v.box.innerHTML = `<svg viewBox="0 0 ${PW} ${H}" xmlns="${NS}" role="img" aria-label="Number line in blocks">${g}</svg>`; size(ctx, PW, H);
  }
  // the picture of a Show me step with jumps (a sequence): one line, or a line and its zoom under it; the jumps above, the numbers under
  function drawPl(ctx) {
    if (!ctx.s.pl.arc) return drawBlocks(ctx);
    const { s, v } = ctx, p = s.pl, PW = 1000, xa = 66, xb = 934, rm = ctx.room ? ctx.room() : null, want = rm && rm.w > 60 && rm.h > 60 ? PW * rm.h / rm.w : 0, up = p.up ? 104 : 46, G = p.two ? clamp(want - up - 92, 196, 270) : 0, H = up + G + 92, SH = ctx._shows = []; let g = '';
    const x = (L, t) => xa + (t - L.a) / (L.b - L.a) * (xb - xa), Y = k => up + k * G, wd = (t, fs) => String(t).length * fs * 0.56, T = (cx, y, t, fs, c, cls) => `<text x="${cx.toFixed(1)}" y="${y}" font-size="${fs}" font-weight="700" text-anchor="middle" dominant-baseline="central" fill="${c}"${cls ? ` class="${cls}"` : ''}>${esc(String(t))}</text>`;
    if (p.L.length > 1) { const L = p.L[0], Z = p.L[1], a = x(L, Z.a), b = x(L, Z.b); g += `<g data-pz="1"><polygon points="${a},${Y(0)} ${b},${Y(0)} ${xb},${Y(1)} ${xa},${Y(1)}" fill="#fff3cf"/><path d="M${a} ${Y(0) + 80} L${xa} ${Y(1) - 6} M${b} ${Y(0) + 80} L${xb} ${Y(1) - 6}" fill="none" stroke="#c98a00" stroke-width="4" stroke-dasharray="10 8"/><line x1="${a}" x2="${b}" y1="${Y(0)}" y2="${Y(0)}" stroke="#f0b429" stroke-width="22"/></g>`; }
    p.L.forEach((L, k) => {
      const y = Y(k), n = Math.round((L.b - L.a) / L.st), dp = Math.max(dpOf(L.st), dpOf(L.a)), ms = p.M.map((m, i) => ({ m, i })).filter(z => z.m.k === k), all = Math.max(dp, ...ms.map(z => dpOf(z.m.v)));
      const bs = ms.map(({ m, i }) => { const hid = m.q && !m.w, t = hid ? '?' : nfmt(m.v), w = Math.max(60, wd(t, 38) + 24), X = x(L, m.v); return { i, x: X, c: X, w, t, hid, an: m.q && m.w === 1, col: hid || m.q ? BL : m.y ? '#a87400' : m.c || OR }; }).sort((a, b) => a.x - b.x); void all;
      for (let r = 0; r < 14; r++) { for (let i = 1; i < bs.length; i++) { const o = bs[i - 1].c + bs[i - 1].w / 2 + 8 - (bs[i].c - bs[i].w / 2); if (o > 0) { bs[i - 1].c -= o / 2; bs[i].c += o / 2; } } bs.forEach(z => { z.c = clamp(z.c, z.w / 2 + 4, PW - 4 - z.w / 2); }); }
      const far = bs.some(z => Math.abs(z.c - z.x) > 3) || bs.some(z => !Number.isInteger(R9((p.M[z.i].v - L.a) / L.st))), gap = (xb - xa) / n, lab = i => nfmt(R9(L.a + i * L.st)), wm = Math.max(...Array.from({ length: n + 1 }, (_, i) => wd(lab(i), 36))), fs = wm + 10 <= gap ? 36 : Math.max(28, Math.floor(36 * (gap - 10) / wm)), ev = Math.max(1, Math.ceil((Math.max(...Array.from({ length: n + 1 }, (_, i) => wd(lab(i), fs))) + 8) / gap)); void far;
      g += `<g data-pk="${k}"><line x1="${xa - 16}" x2="${xb + 16}" y1="${y}" y2="${y}" stroke="${INK}" stroke-width="7" stroke-linecap="round"/>`;
      for (let i = 0; i <= n; i++) { const X = xa + i * gap, t = lab(i), w = wd(t, fs) / 2 + 3; g += `<line x1="${X.toFixed(1)}" x2="${X.toFixed(1)}" y1="${y - 14}" y2="${y + 14}" stroke="${INK}" stroke-width="5"/>`; if (i % ev || bs.some(z => X + w > z.c - z.w / 2 && X - w < z.c + z.w / 2)) continue; SH.push(t); g += T(X, y + 48, t, fs, INK); }
      g += '</g>';
      bs.forEach(z => { g += `<g data-pm="${z.i}"${z.an ? ' class="pl-ans"' : ''}>` + (Math.abs(z.c - z.x) > 3 ? `<line x1="${z.x.toFixed(1)}" y1="${y}" x2="${z.c.toFixed(1)}" y2="${y + 24}" stroke="${z.col}" stroke-width="5"/>` : '') + `<circle cx="${z.x.toFixed(1)}" cy="${y}" r="13" fill="${z.col}"/><rect x="${(z.c - z.w / 2).toFixed(1)}" y="${y + 22}" width="${z.w}" height="54" rx="12" fill="${z.an ? '#e3edfb' : '#fff'}" stroke="${z.col}" stroke-width="5"${z.hid ? ' stroke-dasharray="9 7"' : ''}/>` + T(z.c, y + 50, z.t, 38, z.an || z.hid ? BL : INK, z.an ? 'atxt' : '') + '</g>'; if (!z.hid) SH.push(z.t); });
    });
    const lx = [-1e9, -1e9]; p.J.forEach((j, k) => { const L = p.L[j.k]; if (!L) return; const x1 = x(L, j.a), x2 = x(L, j.b), y = Y(j.k) - 17, dx = x2 - x1, h = Math.min(50, 24 + Math.abs(dx) * 0.2), xm = (x1 + x2) / 2, qy = y - 1.8 * h, vl = Math.hypot(x2 - xm, y - qy), ux = (x2 - xm) / vl, uy = (y - qy) / vl, ex = x2 - ux * 17, ey = y - uy * 17, lw = wd(j.lab || '', 34), c = clamp(xm, lw / 2 + 4, PW - lw / 2 - 4), sh = j.lab && (dx > 0 ? c - lw / 2 > lx[j.k] : lx[j.k] === -1e9 || c + lw / 2 < lx[j.k]); if (sh) lx[j.k] = dx > 0 ? c + lw / 2 + 6 : c - lw / 2 - 6;
      g += `<g data-pj="${k}"><path d="M${x1.toFixed(1)} ${y} Q${xm.toFixed(1)} ${qy.toFixed(1)} ${ex.toFixed(1)} ${ey.toFixed(1)}" fill="none" stroke="${j.c}" stroke-width="7"/><polygon points="${x2.toFixed(1)},${y} ${(ex - uy * 11).toFixed(1)},${(ey + ux * 11).toFixed(1)} ${(ex + uy * 11).toFixed(1)},${(ey - ux * 11).toFixed(1)}" fill="${j.c}"/>` + (sh ? T(c, y - h * 0.9 - 24, j.lab, 34, j.c) : '') + '</g>'; if (sh) SH.push(j.lab); });
    v.box.innerHTML = `<svg viewBox="0 0 ${PW} ${H}" xmlns="${NS}" role="img" aria-label="Number line">${g}</svg>`; size(ctx, PW, H);
  }
  const def = {
    demo, fromProb(c) { if (c._p) return c; try { return think(c) || null; } catch (e) { return null; } },
    key: 'zoomline', title: 'Zoom number line', icon: '🔍', place: 'tab', kit: 'Line', ctrlAt: 'under', headH: 0, winId: 'p-zoomline',
    winW: (ctx, AW) => Math.min(AW, 1240),
    init,
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.hideT = s.hideT || {}; if (!Array.isArray(s.lines) || !s.lines.length) s.lines = [mkLine(0, 10)]; },
    // the number is on the picture and Round to is a stepper: the readings are only the "?"s, Halfway and Rounds to
    read(ctx) { const R = rounding(ctx.s); return R ? [{ k: 'half', label: 'Halfway', val: nfmt(R.mid) }, { k: 'ans', label: 'Rounds to', val: nfmt(R.to), big: true }] : []; },
    rList(s) { return [0].concat(ROUNDS.filter(r => r >= (s.dec ? 0.01 : 1) && r <= Math.max(10, (s.lines[0].b - s.lines[0].a) * 10)).reverse()); },
    deep(s) { let k = 0; s.lines.forEach((L, j) => { if (fin(s.n) && s.n >= L.a - 1e-9 && s.n <= L.b + 1e-9) k = j; }); return s.lines[k]; },
    controls(ctx) {
      const s = ctx.s, hid = s.hideN && !ctx.shown('nmark'), RL = this.rList(s), ri = Math.max(0, RL.findIndex(r => Math.abs(r - (s.r || 0)) < 1e-12));
      const setR = i => { s.r = RL[i] || null; toRound(s); s.all = false; s.rev.ans = false; s.rev.half = false; };
      const st = fin(s.n) ? this.deep(s).st : 1;
      return [
        fin(s.n) && !hid ? { t: 'step', k: 'n', label: 'Number', val: s.n, html: esc(nfmt(s.n)), min: 0, max: 9999999,
          inc: () => { def.setN(s, round(s.n + st, 6)); }, dec: () => { if (s.n - st < -1e-9) return false; def.setN(s, round(Math.max(0, s.n - st), 6)); } } : null,
        { t: 'step', k: 'r', label: 'Round to', val: ri, html: s.r ? nfmt(s.r) : 'none', min: 0, max: RL.length - 1, inc: () => setR(ri + 1), dec: () => setR(ri - 1) },
        fin(s.n) ? (s.hideN ? { t: 'btn', k: 'hn', label: 'Show the number', ic: 'eye', opt: true, run: () => { s.hideN = false; s.rev.nmark = true; } }
          : { t: 'btn', k: 'hn', label: 'Hide the number (?)', ic: 'eyeoff', opt: true, run: () => { s.hideN = true; s.rev.nmark = false; s.all = false; } }) : null,
        { t: 'btn', k: 'out', label: 'Close to one bar', ic: 'back', opt: true, dis: s.lines.length < 2, why: 'There is one bar', run: () => { s.lines = s.lines.slice(0, 1); } },
      ];
    },
    // what the model shows (tools_touch_test): the number (unless hidden), Round to, the first line's ends, the readings once shown
    shows(ctx) {
      if (ctx.s.pl) return ctx._shows || [];
      const s = ctx.s, R = rounding(s), L = s.lines[0], out = [nfmt(L.a), nfmt(L.b)];
      if (fin(s.n) && !(s.hideN && !ctx.shown('nmark'))) out.push(nfmt(s.n));
      if (s.r) out.push(nfmt(s.r));
      if (R && ctx.shown('half')) out.push(nfmt(R.mid)); if (R && ctx.shown('ans')) out.push(nfmt(R.to));
      return out;
    },
    // the number itself is the answer (not one the problem gives): it starts as a "?"
    hideAnswer(cfg, A) { if (cfg.n != null && A.hit(num(cfg.n))) cfg.hideN = true; return cfg; },
    // Show steps: rounding = the neighbors, halfway, which way; a hidden number = the step of the zoomed line, then the number
    // (Tim, 4 Dec) each step lights its part: the part between the two neighbors, the halfway mark, then the number's marker
    steps(ctx) {
      const s = ctx.s, R = rounding(s), n = fin(s.n) ? nfmt(s.n) : '';
      // the part of a line that runs from a to a + st (the line with that step)
      const ivOf = (S, a, st) => { const k = S.lines.findIndex(L => Math.abs(L.st - st) < 1e-9 && a >= L.a - 1e-9 && a < L.b - 1e-9); return k < 0 ? [] : [`[data-iv="${k}_${partOf(S.lines[k], a + st / 2)}"]`]; };
      if (R) return [
        { say: `${n} is between ${nfmt(R.lo)} and ${nfmt(R.hi)}.`, run: X => { toRound(X); }, hi: c => ivOf(c.s, R.lo, R.r).concat('.pa-nbox') },
        { say: `Halfway between them is ${nfmt(R.mid)}.`, run: X => { X.rev.half = true; }, hi: '.pa-half' },
        { say: R.half ? `${n} is halfway, so it rounds up to ${nfmt(R.hi)}.` : `${n} is ${R.to === R.hi ? 'more' : 'less'} than ${nfmt(R.mid)}, so it rounds ${R.to === R.hi ? 'up' : 'down'} to ${nfmt(R.to)}.`, run: X => { X.rev.ans = true; X.rev.nmark = true; }, hi: '[data-pin] .pa-pin' }];
      if (s.hideN && fin(s.n)) { const L = this.deep(s); return [
        { say: `Each block is ${nfmt(L.st)}.`, run: X => { void X; }, hi: c => { const k = c.s.lines.indexOf(this.deep(c.s)); return [`[data-iv="${k}_0"]`]; } },
        { say: `Count on from ${nfmt(L.a)}: the number is ${n}.`, run: X => { X.rev.nmark = true; }, hi: '[data-pin] .pa-pin' }]; }
      return [];
    },
    // a new number: keep the first line if it holds n, else make a line around it; then keep the open zooms on n
    setN(s, v) {
      s.n = round(v, 6); const L0 = s.lines[0];
      if (!(v >= L0.a && v <= L0.b)) { const R = s.r ? s.r * 10 : Number.isInteger(v) ? 10 : 1, a = Math.floor(v / R + 1e-9) * R; s.lines = [mkLine(a, a + R)]; if (!s.dec && s.lines[0].st < 1) s.lines[0].st = 1; }
      const k = s.lines.length; s.lines = s.lines.slice(0, 1);
      while (s.lines.length < k) { const L = s.lines[s.lines.length - 1]; if (L.st / 10 < s.minSt - 1e-12) break; s.lines.push(zoomOf(L, partOf(L, s.n))); }
    },
    zoom(s, k, i) {
      const L = s.lines[k]; if (!L || L.st / 10 < s.minSt - 1e-12) return false;
      s.lines = s.lines.slice(0, k + 1); if (s.lines.length >= MAXL) { s.lines.shift(); k--; }
      s.lines.push(zoomOf(s.lines[k], i));
    },
    canZoom(s, k) { const L = s.lines[k]; return !!L && L.st / 10 >= s.minSt - 1e-12; },
    whyNot(s) { return s.dec ? 'These blocks are thousandths: the smallest size' : 'Whole numbers only in this grade'; },
    answer(ctx, on) { const s = ctx.s; if (on) { s.eyeLines = JSON.stringify(s.lines); if (!toRound(s)) openTo(s, MAXL); } else if (s.eyeLines) { s.lines = JSON.parse(s.eyeLines); delete s.eyeLines; } },
    summary: ctx => { const s = ctx.s, R = rounding(s); return { n: s.n, round: s.r, lines: s.lines.map(L => [L.a, L.b, L.st]), roundsTo: R ? R.to : null, halfway: R ? R.mid : null, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    note(ctx) {
      if (ctx.stp) return '';   // the steps say it
      const s = ctx.s, R = rounding(s); if (!R || !ctx.shown('ans')) return '';
      const n = nfmt(s.n), t = R.half ? `${n} is halfway: it rounds up to ${nfmt(R.hi)}.` : `${n} is nearer ${nfmt(R.to)} than ${nfmt(R.to === R.lo ? R.hi : R.lo)}. ${n} rounds to ${nfmt(R.to)}.`;
      return `<span class="pa-eqs"><b>${esc(t)}</b></span>`;
    },
    draw(ctx) {
      if (ctx.s.pl) return drawPl(ctx);
      const { s, v } = ctx, sel = ctx.sel || {}, R = rounding(s), nL = s.lines.length;
      let deepest = -1; s.lines.forEach((L, k) => { if (fin(s.n) && s.n >= L.a - 1e-9 && s.n <= L.b + 1e-9) deepest = k; });
      yt = deepest === 0 ? Y0 : 46; const half = R && ctx.shown('half'), H = ytop(nL - 1) + (half ? 118 : 88) + (!s.r && nL === 1 ? 34 : 0), hidN = s.hideN && !ctx.shown('nmark');
      let g = '<defs></defs>';
      // from the open block to its 10 small blocks
      for (let k = 0; k + 1 < nL; k++) {
        const L = s.lines[k], Z = s.lines[k + 1], xa = X(L, Z.a), xb = X(L, Z.b), y = ytop(k), y2 = ytop(k + 1);
        g += `<polygon class="pa-funnel" points="${xa},${y + BH / 2} ${xb},${y + BH / 2} ${X1},${y2 - BH / 2} ${X0},${y2 - BH / 2}" style="fill:${BAR[k]};fill-opacity:.2;stroke:none"/>`;
      }
      s.lines.forEach((L, k) => {
        const y = ytop(k), n = cnt(L), px = (X1 - X0) / n, dp = Math.max(places(L.st), places(L.a)), col = BAR[k % 3], step = nfmt(L.st), sf = Math.min(30, Math.floor((px - 10) / (step.length * 0.6))), zi = k + 1 < nL ? partOf(L, s.lines[k + 1].a + L.st / 2) : -1;
        g += `<rect x="${X0}" y="${y - BH / 2}" width="${X1 - X0}" height="${BH}" fill="var(--win, #fff)" pointer-events="none"/>`;
        // the blocks: the ones before the number are full; tap a block to open it
        for (let i = 0; i < n; i++) {
          const a = round(L.a + i * L.st, 9), id = 'i' + nfmt(a) + '_' + nfmt(L.st), zd = i === zi, full = !hidN && fin(s.n) && a + L.st <= s.n + 1e-9, c = s.col[id] || (full ? col : zd ? col : '');
          g += `<rect class="pa-iv${sel.k === id ? ' hi' : ''}" data-iv="${k}_${i}" data-z="${zd ? 1 : 0}" x="${X(L, a)}" y="${y - BH / 2}" width="${px}" height="${BH}"${c ? ` style="fill:${c};fill-opacity:${s.col[id] ? '.6' : zd && !full ? '.25' : '1'}"` : ''}/>`;
          if (full && !s.col[id] && sf >= 15) g += txtAt(X(L, a) + px / 2, y + 1, step, sf, '#fff');
        }
        for (let i = 0; i <= n; i++) { const x = X0 + i * px; g += `<line pointer-events="none" x1="${x}" x2="${x}" y1="${y - BH / 2}" y2="${y + BH / 2}" stroke="${INK}" stroke-width="5"/>`; }
        g += `<path d="M${X0 - 2.5} ${y - BH / 2} H${X1 + 2.5} M${X0 - 2.5} ${y + BH / 2} H${X1 + 2.5}" stroke="${INK}" stroke-width="5" pointer-events="none"/>`;
        if (zi >= 0) g += `<rect x="${X0 + zi * px}" y="${y - BH / 2}" width="${px}" height="${BH}" fill="none" stroke="${col}" stroke-width="9" rx="3" pointer-events="none"/>`;
        // the two neighbors' green boxes: a number written under one (9,100 beside the 9,000 box) is left out, so none overlap
        const yl = y + BH / 2 + 30, boxes = R && L.st < s.r - 1e-9 ? [R.lo, R.hi].filter(t => t >= L.a - 1e-9 && t <= L.b + 1e-9).map(t => { const lab = nfmt(t, dp), bw = Math.max(72, lab.length * 20 + 28), bx = clamp(X(L, t), bw / 2 + 4, W - bw / 2 - 4); return [bx - bw / 2, bx + bw / 2]; }) : [];
        if (half && R.mid > L.a && R.mid < L.b) { const w = nfmt(R.mid, dp).length * 9 + 34; boxes.push([X(L, R.mid) - w, X(L, R.mid) + w]); }
        const under = (x, lab, fs) => { const hw = lab.length * fs * 0.3 + 4; return boxes.some(([l, r]) => x + hw > l && x - hw < r); };
        for (let i = 0; i <= n; i++) {
          const t = round(L.a + i * L.st, 9), x = X(L, t), tk = 't' + nfmt(t), isLo = R && Math.abs(t - R.lo) < 1e-9, isHi = R && Math.abs(t - R.hi) < 1e-9, isMid = R && Math.abs(t - R.mid) < 1e-9;
          const lab = nfmt(t, dp), hid = s.hideT[tk], end = i === 0 || i === n || i === zi || i === zi + 1, fs = W1.fitSize(lab, px - 4, end ? 38 : 32);
          let lb = '';
          if ((isLo || isHi) && L.st > s.r - 1e-9) lb = PA.label(x, yl, lab, fs, 'pa-near'); else if (isLo || isHi) { const bw = Math.max(72, lab.length * 20 + 28), bx = clamp(x, bw / 2 + 4, W - bw / 2 - 4); lb = `<rect class="pa-nbox" x="${bx - bw / 2}" y="${yl - 26}" width="${bw}" height="52" rx="12"/>` + PA.label(bx, yl, lab, Math.max(fs, 28), 'pa-near', bw - 8); }
          else if (!(isMid && half) && !hid && !under(x, lab, fs)) lb = PA.label(x, yl, lab, fs, 'pa-tl');
          g += `<g data-tick="${k}_${i}"><rect class="pa-hit${sel.k === tk ? ' hi' : ''}" x="${x - Math.min(px, 90) / 2}" y="${yl - 24}" width="${Math.min(px, 90)}" height="48" rx="8"/>${lb}</g>`;
        }
        if (half && R.mid > L.a && R.mid < L.b) {
          const x = X(L, R.mid); g += `<line class="pa-half" x1="${x}" x2="${x}" y1="${y - BH / 2 - 8}" y2="${y + BH / 2 + 10}" pointer-events="none" style="stroke-width:7"/>` + PA.label(x, yl, nfmt(R.mid, dp), 32, 'pa-halft') + `<text x="${clamp(x, 60, W - 60)}" y="${yl + 38}" font-size="26" text-anchor="middle" class="pa-halft" pointer-events="none">halfway</text>`;
        }
        // ◀ close the open block
        if (k > 0) g += `<g data-out="${k}"><circle class="pa-out" cx="${X0 - 64}" cy="${y}" r="34"/><text x="${X0 - 66}" y="${y + 2}" font-size="30" text-anchor="middle" dominant-baseline="middle" class="pa-outt">◀</text></g>`;
        // the number: a big arrow on the deepest bar that holds it
        if (k === deepest) {
          const x = X(L, s.n), c = s.col.n || BL, t = hidN ? '?' : nfmt(s.n), w = Math.max(74, txtW(t, 36) + 28), xc = clamp(x, w / 2 + 4, W - 4 - w / 2);
          g += `<g data-pin="${k}" style="cursor:grab"><rect class="pa-hit" x="${xc - w / 2 - 6}" y="${y - BH / 2 - 108}" width="${w + 12}" height="112" rx="12"/><g class="pa-pin${sel.k === 'n' ? ' hi' : ''}" style="stroke:none">${bigArrow(x, y - BH / 2 - 3, xc, w, t, hidN ? INK : c)}</g></g>`;
        }
      });
      if (!s.r && nL === 1) g += `<text x="${W / 2}" y="${H - 12}" font-size="24" text-anchor="middle" class="pa-empty" pointer-events="none">Tap a block to open it</text>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Zoom number line in blocks">${g}</svg>`;
      v.box.querySelectorAll('[data-tick]').forEach(el => { const c = s.col[def.part(ctx, el)]; if (c) el.querySelectorAll('text').forEach(t => { t.style.fill = c; }); });
      size(ctx, W, H);
    },
    parts: '[data-iv], [data-tick], [data-pin], [data-out]',
    part(ctx, el) {
      const s = ctx.s, c = el.closest && el.closest('.wyt [data-iv], .wyt [data-tick], .wyt [data-pin]'); if (!c) return null;
      if (c.dataset.pin != null) return 'n';
      const [k, i] = (c.dataset.iv || c.dataset.tick).split('_').map(Number), L = s.lines[k]; if (!L) return null;
      const a = round(L.a + i * L.st, 9);
      return c.dataset.iv ? 'i' + nfmt(a) + '_' + nfmt(L.st) : 't' + nfmt(a);
    },
    partLabel(ctx, el) {
      const s = ctx.s;
      if (el.dataset.out) return 'Close this block'; if (el.dataset.pin != null) return 'The number ' + (fin(s.n) ? nfmt(s.n) : '');
      const [k, i] = (el.dataset.iv || el.dataset.tick).split('_').map(Number), L = s.lines[k], a = round(L.a + i * L.st, 9);
      return el.dataset.iv ? `Part from ${nfmt(a)} to ${nfmt(round(a + L.st, 9))}: tap to open it` : nfmt(a);
    },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol: (ctx, id, c) => { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a part zooms in (the zoomed part zooms back out); a number on a line = the marker
    // moves there; a hidden number (?) shows
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s, o = el.closest && el.closest('[data-out]');
      if (o) return ctx.act(() => { s.lines = s.lines.slice(0, +o.dataset.out); });
      const iv = el.closest && el.closest('[data-iv]');
      if (iv) {
        const [k, i] = iv.dataset.iv.split('_').map(Number);
        if (iv.dataset.z === '1') return ctx.act(() => { s.lines = s.lines.slice(0, k + 1); });
        if (!def.canZoom(s, k)) return ctx.toast(def.whyNot(s));
        return ctx.act(() => def.zoom(s, k, i));
      }
      const t = el.closest && el.closest('[data-tick]');
      if (t) { const [k, i] = t.dataset.tick.split('_').map(Number), L = s.lines[k]; if (!L) return; const v = round(L.a + i * L.st, 9), tk = 't' + nfmt(v);
        if (s.hideT[tk]) return ctx.act(() => { delete s.hideT[tk]; });
        if (s.hideN && !ctx.shown('nmark')) return ctx.toast('Tap the ? to see the number first');
        if (fin(s.n) && Math.abs(v - s.n) < 1e-9) return;
        return ctx.act(() => def.setN(s, v)); }
      const p = el.closest && el.closest('[data-pin]');
      if (p) { if (s.hideN && !ctx.shown('nmark')) return ctx.act(() => { s.rev.nmark = true; }); ctx.sel = { k: 'n' }; ctx.draw(); }
    },
    mount(ctx) {
      PA.drag(ctx, '[data-pin]', {
        start: el => ({ k: +el.dataset.pin, saved: false }),
        move: (st, p) => {
          const s = ctx.s, L = s.lines[st.k]; if (!L) return;
          const v = clamp(round(Math.round((V(L, p[0]) - L.a) / L.st) * L.st + L.a, 6), L.a, L.b);
          if (Math.abs(v - s.n) < 1e-9) return;
          if (!st.saved) { ctx.save(); st.saved = true; }
          s.n = v; for (let k = st.k + 1; k < s.lines.length; k++) s.lines[k] = zoomOf(s.lines[k - 1], partOf(s.lines[k - 1], v));
          ctx.draw(); ctx.toast('The number: ' + nfmt(v));
        },
        end: () => ctx.draw(),
      });
      W1.gestures(ctx, { noRing: () => true });
    },
    ivC(ctx, k, i) { const L = ctx.s.lines[clamp(k, 0, ctx.s.lines.length - 1)]; i = clamp(i, 0, cnt(L) - 1); return P2S(ctx, X(L, L.a + (i + 0.5) * L.st), ytop(ctx.s.lines.indexOf(L))); },
    pinC(ctx) { const s = ctx.s; let k = 0; s.lines.forEach((L, j) => { if (fin(s.n) && s.n >= L.a && s.n <= L.b) k = j; }); const L = s.lines[k]; return P2S(ctx, fin(s.n) ? X(L, s.n) : X0, ytop(k) - BH / 2 - 70); },
    help: [
      { demo: 'tap', say: 'Tap a block. It opens into 10 small blocks.', show: ctx => ({ tap: true, pts: [def.ivC(ctx, 0, 3)] }) },
      { demo: 'drag', say: 'Drag the arrow to move the number, or tap a number under a bar.', show: ctx => { const a = def.pinC(ctx); return { pts: [a, [a[0] + 70, a[1]], [a[0] + 120, a[1]]] }; } },
      { demo: 'tap', say: 'Tap ◀ to close the open block.', show: ctx => ({ tap: true, pts: [ctx.s.lines.length > 1 ? P2S(ctx, X0 - 64, ytop(1)) : def.ivC(ctx, 0, 0)] }) },
      { demo: 'step', say: 'Use Round to − and + under the picture. The two neighbors show in green.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="r"][data-cd="1"]')] }) },
      { demo: 'field', say: 'Tap the ? under Rounds to. Is the number before or after halfway?', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="ans"]') || elC(ctx, '[data-cc="r"][data-cd="1"]')] }) },
    ],
    tips: ['Rounding: show Halfway first and ask "is it before or after halfway?" before showing Rounds to.',
      'Open one block at a time and say the new size: "Now each block is one tenth."',
      'Hide the number (the gear) and ask the class to read it from the small blocks.',
      '3.47 or 3.5? Open 3.4 and point at where each sits: 3.47 is before 3.5.'],
    rounding, init,
  };
  TK.define(def);
})();
