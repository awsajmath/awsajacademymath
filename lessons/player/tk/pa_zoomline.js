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
  const W = 1100, X0 = 110, X1 = 1030, Y0 = 112, GAP = 196, MAXL = 3;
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
      const v = fin(n) ? n : 0, R = r ? r * 10 : Number.isInteger(v) ? 10 : 1;
      a = round(Math.floor(v / R + 1e-9) * R, 9); b = round(a + R, 9);
    }
    const dec = G >= 4 || [c.n, c.from, c.to].some(x => fin(num(x)) && !Number.isInteger(round(num(x), 9))) || (r != null && r < 1);
    const s = { n, r, lines: [mkLine(a, b)], dec, minSt: dec ? 0.001 : 1, hideN: !!c.hideN && fin(n), hideT: {}, zi: [] };
    if (!dec && s.lines[0].st < 1) s.lines[0].st = 1;
    const lv = +c.levels;
    if (lv >= 1) { const want = clamp(Math.round(lv), 1, MAXL); while (s.lines.length < want && fin(n)) { const L = s.lines[s.lines.length - 1]; if (L.st / 10 < s.minSt - 1e-12) break; s.lines.push(zoomOf(L, partOf(L, n))); } }
    else if (c.from == null && c.to == null) openTo(s, MAXL);
    s.rev = { n: true, r: true }; if (c.showHalf) s.rev.half = true;
    return s;
  }
  const ytop = k => Y0 + k * GAP;
  /* ---------------- Show me (22 Dec): the line works through the problem on screen (its words and numbers: AwsajNL, numberline.js).
     Kinds: place (2 ones, 3 tenths, 5 hundredths: jump the tenths, zoom in, jump the hundredths)   digit (what is the 5 in 6.51 worth)
     arrow, fill (tenths on a line)   cmp (3.42 or 3.27)   order (least to greatest)   seq (2.7, 2.9, 3.1, ?)   div10 (13 ÷ 10).
     round (6.7 to the nearest whole number: the two numbers it is between, halfway, the closer one; 2 or 3 roundings; true or false)
     near (which numbers round to 5: from halfway below to halfway above). No plan when the line cannot answer. */
  const OR = '#d9660f', GR = '#1e8a4c', BL = '#1857b8', INK = 'var(--ink, #22303c)';
  const near9 = (a, b) => Math.abs(a - b) < 1e-9, R9 = v => round(v, 6), dpOf = v => { const t = String(R9(v)); return t.includes('.') ? t.split('.')[1].length : 0; };
  const cntW = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;
  // rounding: every rounding the problem asks for [{ n, r }], each checked with the lesson's answer
  function thinkRound(C) {
    const NL = window.AwsajNL, Q = NL && NL.problem(); if (!Q) return null; const { near, numsOf } = NL, W = Q.words, A = Q.A, An = Q.ans, hit = v => !A.length || A.some(x => near(x, v));
    if (!/\bround|closer to/i.test(W) || /estimate/i.test(W)) return null;
    const mk = (kind, o) => { const c = Object.assign({}, C); c._p = Object.assign({ kind }, o); return c; }, n0 = num(C.n);
    const plc = [...W.matchAll(/nearest\s+(?:QR )?(\d[\d,]*(?:\.\d+)?|ten thousand|hundred thousand|whole number|[a-z]+)( ?:)?/gi)].map(m => ({ r: /^\d/.test(m[1]) ? num(m[1]) : m[1].toLowerCase() === 'riyal' || m[1].toLowerCase() === 'dollar' ? 1 : PLACE[m[1].toLowerCase()], l: !!m[2] })).filter(x => fin(x.r) && x.r > 0);
    let m = /closer to (\d[\d,.]*\d|\d) or (\d[\d,.]*\d|\d)/i.exec(W); const cl = m && num(m[2]) > num(m[1]) ? [num(m[1]), num(m[2])] : null;
    const r0 = cl ? R9(cl[1] - cl[0]) : plc.length && plc.every(x => x.r === plc[0].r) ? plc[0].r : !plc.length ? (fin(num(C.round)) ? num(C.round) : inferRound(C, num(C.from), num(C.to))) : null, ten = v => ROUNDS.some(q => near(q, v)), to = (n, r) => R9(Math.floor(n / r + 0.5 + 1e-9) * r);
    /* which numbers round to 5 */
    if ((m = /rounds? to (\d[\d,]*(?:\.\d+)?)(?!\d)/i.exec(W)) && /circle|which numbers|write \d numbers/i.test(W) && !/true or false/i.test(W)) {
      const T = num(m[1]), r = r0; if (!fin(r) || !ten(r)) return null; const wr = /write (\d) numbers/i.exec(W), l = (wr ? numsOf((/for example(.*?)\)?$/i.exec(An) || [])[1] || '') : numsOf(W.slice(W.indexOf(m[0]) + m[0].length))).filter(v => Math.abs(v - T) <= r + 1e-9 && !near(v, T)), ok = l.filter(v => near(to(v, r), T));
      if (l.length < 2 || l.length > 5 || !ok.length || !wr && !(ok.every(hit) && l.every(v => ok.includes(v) || !A.some(x => near(x, v))))) return null; return mk('near', { T, r, l, ok, any: wr ? 1 : 0 });
    }
    if (/circle all|greatest|smallest|largest|what (?:could|is the least)|which (?:numbers|of these)/i.test(W)) return null;
    let t = [], sum = null, tf = null;
    if (plc.length > 1 && plc.every(x => x.l)) { if (!fin(n0)) return null; t = plc.map(x => ({ n: n0, r: x.r })); }
    else { if (!fin(r0) || !ten(r0)) return null; const N = [...W.matchAll(/(\d[\d,]*(?:\.\d+)?) rounds to □/g)].map(z => num(z[1])), R1 = [...W.matchAll(/\bround (?:QR )?(\d[\d,]*(?:\.\d+)?)(?!\d)/gi)].map(z => num(z[1])); let l = N.concat(R1).filter((v, i, q) => q.findIndex(z => near(z, v)) === i); if (!l.length && fin(n0)) l = [n0];
      if (l.length === 1 && fin(n0) && !numsOf(W).some(v => near(v, l[0]))) { const p = numsOf(W).filter(v => !near(v, r0)); if (p.length === 2 && near(p[0] + p[1], n0) && /total|altogether|sum|in all/i.test(W)) sum = p; else return null; } t = l.map(n => ({ n, r: r0 })); }
    if (!t.length || t.length > 3) return null;
    t.forEach(x => { x.lo = R9(Math.floor(x.n / x.r + 1e-9) * x.r); x.hi = R9(x.lo + x.r); x.mid = R9(x.lo + x.r / 2); x.to = x.n >= x.mid - 1e-9 ? x.hi : x.lo; }); if (t.some(x => near(x.n, x.lo) || !hit(x.to))) return null;
    if (/true or false|circle true|yes no|is \w+ right|says|mistake/i.test(W)) { const c = /rounds? to (\d[\d,]*(?:\.\d+)?)|gets (\d[\d,]*(?:\.\d+)?)|rounded to the nearest [a-z ]+? is (\d[\d,]*(?:\.\d+)?)/i.exec(W), v = c ? num(c[1] || c[2] || c[3]) : null, a = /^\W*(true|false|yes|no)\b/i.exec(An); if (t.length > 1 || !fin(v) || !a) return null; const ok = near(v, t[0].to); if (/true|yes/i.test(a[1]) !== ok) return null; tf = { w: a[1][0].toUpperCase() + a[1].slice(1).toLowerCase(), c: c[1] || c[2] || c[3], ok }; }
    return mk('round', { t, sum, tf, cl: cl ? 1 : 0 });
  }
  function think(C) {
    { const R = thinkRound(C); if (R) return R; }
    const NL = window.AwsajNL, Q = NL && NL.problem(); if (!Q) return null; const { near, numsOf } = NL, W = Q.words, A = Q.A, An = Q.ans, has = v => numsOf(W).some(x => near(x, v)), hit = v => A.some(x => near(x, v));
    if (/round|nearest|closer|estimate|between \d|halfway|draw an arrow to/i.test(W) && !/number at the arrow/i.test(W) || C.showHalf || C.round != null) return null;
    const mk = (kind, o) => { const c = Object.assign({}, C); c._p = Object.assign({ kind }, o); return c; };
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
      if (!run || Math.abs(run.d) >= 1.5 || run.t.length > 6) return null; const nx = [], L = run.t[run.t.length - 1]; for (let k = 1; k <= 3; k++) { const v = R9(L + k * run.d); if (hit(v)) nx.push(v); else if (k === 1) return null; else break; }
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
    /* arrows A, B, C on a line from 0 to 1; an amount at an arrow on a line from QR 0 to QR 1 */
    if (/arrow/i.test(W) && !/draw|says/i.test(W)) { const g = /line goes from (?:QR )?(\d+) to (?:QR )?(\d+)/i.exec(W), a = g ? +g[1] : num(C.from), b = g ? +g[2] : num(C.to), ns = A.filter(v => v > a && v < b), nl = [...W.matchAll(/\b[A-D] = (?:QR )?□/g)].length; if (b - a === 1 && nl && nl === ns.length && ns.every((v, i) => !i || v > ns[i - 1])) { const st = [0.5, 0.25, 0.2, 0.1].find(q => ns.every(v => near(Math.round((v - a) / q) * q, v - a))); if (st && st !== 0.5) return mk(ns.length > 1 ? 'fill' : 'arrow', { a, b, st, ns, iv: 1, cm: 0 }); } }
    /* ones, tenths and hundredths */
    const n = num(C.n); if (!fin(n) || dpOf(n) > 2 || dpOf(n) < 1 || n > 99) return null; const w = Math.floor(n + 1e-9), H = Math.round((n - w) * 100), t = Math.floor(H / 10), h = H % 10, D = { n, w, t, h, s: nfmt(n) };
    const dg = /(?:the|of the|value of the|what is the) (\d) in (?:each|□)?\s*(\d+\.\d+)|digit (\d)/i.exec(W) || /value of (?:the )?(\d)\b[^\d]*(\d+\.\d+)/i.exec(W);
    { const w1 = /the (\d) worth in (\d+\.\d+)/i.exec(W), w2 = /in (\d+\.\d+), what is the (\d) worth/i.exec(W), d = w1 ? +w1[1] : w2 ? +w2[2] : null, nn = w1 ? +w1[2] : w2 ? +w2[1] : null;   // "What is the 7 worth in 3.07?"
      if (d && near(nn, n)) { const at = t === d && h !== d && w % 10 !== d ? 1 : h === d && t !== d && w % 10 !== d ? 2 : 0; if (at && (!/\d/.test(An) || hit(at === 1 ? d / 10 : d / 100))) return mk('digit', Object.assign({ d, at }, D)); } }
    if (dg && dg[1] != null) { const d = +dg[1]; if (!near(+dg[2], n) || !/worth|value|\?/i.test(W)) return null; const at = t === d && h !== d && w % 10 !== d ? 1 : h === d && t !== d && w % 10 !== d ? 2 : 0; if (!at || !hit(at === 1 ? d / 10 : d / 100) && !(at === 1 ? /tenth/ : /hundredth/).test(An)) return null; return mk('digit', Object.assign({ d, at }, D)); }
    if (/fourth|quarter|interval|thousandth/i.test(W) || /1,?000/.test(An)) return null; if (/true or false|circle true|agree|is \w+ right|says/i.test(W) && !hit(n)) return null; if (/QR|dh\b|\bcm\b|\bm\b|kg/.test(W) || /which decimal|another way|the \d\b.*digit|make |cards/i.test(W)) return null;
    const parts = [n, w, t, h, 1, 10, 100, H, H / 10, t / 10, h / 100, w * 10 + t, Math.floor(w / 10), w % 10]; if (!A.length || !A.every(a => parts.some(p => near(p, a)))) return null;
    const giv = numsOf(W).some(x => near(x, n)); if (!hit(n) && !giv) return null; if (!hit(n) && !/partition|ones|tenths|draw|show|write/i.test(W)) return null;
    if (A.filter(a => dpOf(a) > 0 && !near(a, n) && !near(a, t / 10) && !near(a, h / 100)).length) return null;
    const ch = mk('place', Object.assign({ giv: giv && !hit(n) ? 1 : 0 }, D)); if (hit(n)) ch.hideN = true; return ch;
  }
  function demo(ctx) {
    const D = ctx.loaded && ctx.loaded._p; if (!D) return null; const E = TK.EQ, y = t => `<span class="dm-y">${esc(t)}</span>`, o_ = t => `<span class="dm-o">${esc(t)}</span>`, g_ = t => `<span class="dm-g">${esc(t)}</span>`, a_ = t => `<span class="dm-a">${esc(t)}</span>`, b_ = t => `<b>${esc(t)}</b>`, N = v => nfmt(v);
    const rows = [], add = (say, V) => rows.push({ say, V }), end = (say, why, echo, V) => rows.push({ say: say + E.end(why, echo), V }), EQ2 = (l, r) => done => E.g(l) + '<span class="eq-op">=</span>' + E.a(r, done); let eq = null, hint = '';
    const Ln = (a, b, st) => ({ a: R9(a), b: R9(b), st }), hops = (k, a, st, n, c, lab) => Array.from({ length: Math.abs(n) }, (_, i) => ({ k, a: R9(a + i * st), b: R9(a + (i + 1) * st), c, lab: lab ? (st > 0 ? '+' : '−') + N(Math.abs(st)) : '' }));
    if (D.kind === 'place' || D.kind === 'digit') {
      const { n, w, t, h, s } = D, ti = R9(w + t / 10), L0 = Ln(w, w + 1, 0.1), L1 = Ln(ti, R9(ti + 0.1), 0.01), dig = D.kind === 'digit', q = !dig && !D.giv, two = h > 0, pt = `${cntW(w, 'one')}, ${cntW(t, 'tenth')}${two ? `, ${cntW(h, 'hundredth')}` : ''}`;
      const m = (k, w1) => q ? { k, v: n, q: 1, w: w1 } : { k, v: n, w: 0, y: 1 }, J0 = hops(0, w, 0.1, t, OR), J1 = hops(1, ti, 0.01, h, GR), Z = (J, k, w1, x) => ({ L: k ? [L0, L1] : [L0], J, M: [k ? { k: 0, v: ti, c: OR } : null, k ? m(1, w1) : two ? null : m(0, w1)].filter(Boolean).concat(x || []), h2: two ? 1 : 0 });
      add(`${q ? '' : `${y(s)}. `}Start with ${cntW(w, 'one')}. The number is between ${w} and ${w + 1}.`, Z([], 0));
      add(t ? `Each part is 1 tenth. Jump ${o_(cntW(t, 'tenth'))}${two ? `. That is ${o_(N(ti))}` : ''}.` : `There are ${o_('0 tenths')}. Stay at ${w}.`, two ? { L: [L0], J: J0, M: [{ k: 0, v: ti, c: OR }], h2: 1 } : Z(J0, 0));
      if (two) { add(`Zoom in from ${N(ti)} to ${N(R9(ti + 0.1))}. Each part is 1 hundredth.`, Z(J0, 1)); add(`Jump ${g_(cntW(h, 'hundredth'))}.`, Z(J0.concat(J1), 1)); }
      if (dig) { const v = D.at === 1 ? R9(t / 10) : R9(h / 100), wd = D.at === 1 ? 'tenth' : 'hundredth', c = D.at === 1 ? o_ : g_; end(`The ${c(String(D.d))} is ${c(cntW(D.d, wd))}. It is worth ${a_(N(v))}.`, D.at === 1 ? 'The first digit after the point is tenths.' : 'The second digit after the point is hundredths.', `The ${D.d} is ${cntW(D.d, wd)}. ${b_(N(v))}.`, Z(two ? J0.concat(J1) : J0, two ? 1 : 0, 1)); hint = `Zoom in. Find ${s}.`; }
      else { const tm = [w ? String(w) : '', t ? o_(N(t / 10)) : '', h ? g_(N(h / 100)) : ''].filter(Boolean), sum = tm.length > 1 ? tm.join(' + ') : t ? o_(cntW(t, 'tenth')) : g_(cntW(h, 'hundredth')); if (q) end(`${sum} = ${a_(s)}.`, two ? '10 hundredths make 1 tenth. 10 tenths make 1.' : '10 tenths make 1 whole.', `${pt}. ${b_(s)}.`, Z(two ? J0.concat(J1) : J0, two ? 1 : 0, 1)); else end(`${esc(s)} is ${a_(cntW(w, 'one'))}, ${a_(cntW(t, 'tenth'))}${two ? `, ${a_(cntW(h, 'hundredth'))}` : ''}.`, two ? '10 hundredths make 1 tenth. 10 tenths make 1.' : '10 tenths make 1 whole.', `${esc(s)} is ${b_(pt)}.`, Z(two ? J0.concat(J1) : J0, two ? 1 : 0, 1));
        hint = two ? 'Tap a part to zoom in. Drag the marker.' : 'Drag the marker along the tenths.'; }
    } else if (D.kind === 'arrow' || D.kind === 'fill') {
      const { a, b, st, ns, iv } = D, L = [Ln(a, b, st)], k = Math.round((b - a) / st), M = (j, x) => ns.map((v, i) => ({ k: 0, v, q: 1, w: i < j ? (x ? 1 : 2) : 0 })), stp = v => Math.round((v - a) / st), whole = Math.abs(b - a - 1) < 1e-9, tn = st === 0.1 ? '1 tenth' : N(st);
      if (whole) { add(`The line goes from ${N(a)} to ${N(b)}. There are ${y(String(k))} equal parts.`, { L, J: [], M: M(0) }); add(iv ? `1 whole ÷ ${k} = ${o_(N(st))}. Each jump is ${o_(N(st))}.` : `Each part is ${o_('1 tenth')}. That is ${o_('0.1')}.`, { L, J: hops(0, a, st, 1, OR, 1), M: M(0) }); }
      else add(`Each part is ${o_(tn)}. That is ${o_(N(st))}.`, { L, J: hops(0, a, st, 1, OR, 1), M: M(0) });
      if (ns.length === 1) { const v = ns[0], j = stp(v), J = hops(0, a, st, j, OR); add(`Jump from ${N(a)}. Count ${o_(cntW(j, 'jump'))}${D.cm ? '' : ' to the arrow'}.`, { L, J, M: M(0) }); end(`${a ? `${N(a)} + ` : ''}${j} × ${N(st)} = ${a_(N(v))}.`, `Each jump is ${N(st)}.`, `${cntW(j, 'jump')} of ${N(st)}. ${b_(N(v))}.`, { L, J, M: M(1, 1) }); }
      else { const J = hops(0, a, st, stp(ns[ns.length - 1]), OR); add(`Count on by ${o_(N(st))} from ${N(a)}. Say each number.`, { L, J, M: M(0) }); end(`The missing numbers are ${ns.map(v => a_(N(v))).join(', ')}.`, `Each jump is ${N(st)} more.`, `Count by ${st === 0.1 ? 'tenths' : N(st)}. ${b_(ns.map(N).join(', '))}.`, { L, J, M: M(9, 1) }); }
      hint = 'Tap a number on the line. Say it.';
    } else if (D.kind === 'mark') {
      const { a, b, ns, nm } = D, L = [Ln(a, b, 0.1)], j = v => Math.round((v - a) * 10), ord = n => n + (n === 1 ? 'st' : n === 2 ? 'nd' : n === 3 ? 'rd' : 'th'), CO = [OR, GR, '#7b3fb5'], M = k => ns.slice(0, k).map((v, i) => ({ k: 0, v, c: CO[i] }));
      add(`The line goes from ${N(a)} to ${N(b)}. Each part is ${o_('1 tenth')}.`, { L, J: [], M: [] }); ns.forEach((v, i) => { const o = { L, J: hops(0, a, 0.1, j(v), CO[i]), M: M(i + 1) }; if (i < ns.length - 1) add(`${nm[i] ? nm[i] + ': ' : ''}${y(N(v))}. Jump ${cntW(j(v), 'tenth')} from ${N(a)}.`, o); else { add(`${nm[i] ? nm[i] + ': ' : ''}${y(N(v))}. Jump ${cntW(j(v), 'tenth')} from ${N(a)}.`, o); end(`${ns.map((z, q) => `${nm[q] ? `${nm[q]} (${N(z)})` : N(z)} is on the ${a_(ord(j(z)) + ' mark')}`).join('. ')}.`, 'Each mark is 1 tenth more.', `${N(v)} is ${cntW(j(v), 'tenth')} after ${N(a)}. ${b_(ord(j(v)) + ' mark')}.`, o); } }); hint = 'Drag the marker to each number.';
    } else if (D.kind === 'cmp') {
      const nl = D.ps.length; D.ps.forEach((p, i) => {
        const [x, z] = p, dp = Math.max(dpOf(x), dpOf(z)), f = v => nfmt(v), lo = Math.floor(Math.min(x, z) + 1e-9), hi = Math.max(lo + 1, Math.floor(Math.max(x, z) + 1e-9) + (Number.isInteger(Math.max(x, z)) && Math.max(x, z) > lo ? 0 : 1)), st = hi - lo <= 1 ? 0.1 : hi - lo <= 2 ? 0.2 : 1, L0 = Ln(lo, hi, st), same1 = Math.floor(x + 1e-9) === Math.floor(z + 1e-9), tx = Math.floor(R9(x * 10)), same2 = same1 && tx === Math.floor(R9(z * 10)) && dp > 1, L = same2 ? [L0, Ln(tx / 10, (tx + 1) / 10, 0.01)] : [L0], K = same2 ? 1 : 0, last = i === nl - 1, big = Math.max(x, z);
        const mm = l => l.map(v => ({ k: K, v, c: v === x ? OR : GR })), V = (l, all) => ({ L: all ? L : [L0], J: [], M: mm(l), h2: D.ps.some(q => Math.floor(q[0] * 10 + 1e-6) === Math.floor(q[1] * 10 + 1e-6)) ? 1 : 0 }), on = v => Math.floor(v + 1e-9), tt = v => Math.floor(R9(v * 10)) % 10, pre = i ? 'Next. ' : '';
        if (same1) add(`${pre}${o_(f(x))} and ${g_(f(z))}: both have ${cntW(on(x), 'one')}. Look at the tenths.`, V([], 0)); else add(`${pre}Look at the ones. ${o_(f(x))} has ${cntW(on(x), 'one')}. ${g_(f(z))} has ${cntW(on(z), 'one')}.`, V([], 0));
        if (same2) add(`Both have ${cntW(tt(x), 'tenth')}. Zoom in to see the hundredths.`, V([], 1)); else if (same1 && nl === 1) add(`${o_(f(x))} has ${cntW(tt(x), 'tenth')}. ${g_(f(z))} has ${cntW(tt(z), 'tenth')}.`, V([x], 1));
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
    } else if (D.kind === 'round') {
      const f = (v, r) => nfmt(v, Math.max(0, dpOf(r))), raw = v => nfmt(v), n1 = D.t.length === 1, pn = r => r === 1 ? 'whole number' : r === 0.1 ? 'tenth' : r === 0.01 ? 'hundredth' : N(r), md = x => nfmt(x.mid);
      D.t.forEach((x, i) => {
        const L = [Ln(x.lo, x.hi, x.r / 10)], up = x.to === x.hi, half = Math.abs(x.n - x.mid) < 1e-9, F = v => f(v, x.r), e = (w, h, a) => [{ k: 0, v: x.lo, t: F(x.lo), c: GR }, { k: 0, v: x.hi, t: F(x.hi), c: GR }].map(z => a && z.v === x.to ? Object.assign({}, z, { q: 1, w: 1 }) : z).concat(h && !half ? [{ k: 0, v: x.mid, c: OR }] : [], w ? [{ k: 0, v: x.n, y: 1 }] : []), J = [{ k: 0, a: x.n, b: x.to, c: BL }], last = i === D.t.length - 1, V = (w, h, a, j) => ({ L, J: j ? J : [], M: e(w, h, a), mf: 1 });
        const why = half ? 'Halfway rounds up.' : `${raw(x.n)} is ${up ? 'more' : 'less'} than halfway.`, cmp = half ? `${y(raw(x.n))} is exactly halfway. Halfway rounds up.` : `${y(raw(x.n))} is ${up ? 'more' : 'less'} than ${o_(md(x))}. It is closer to ${g_(F(x.to))}.`, ec = `${raw(x.n)} rounds to ${b_(F(x.to))}.`;
        if (n1) {
          add(`${D.sum ? `First add: ${D.sum.map(raw).join(' + ')} = ${y(raw(x.n))}. ` : ''}${y(raw(x.n))} is between ${g_(F(x.lo))} and ${g_(F(x.hi))}.`, V(1, 0, 0)); if (!half) add(`Halfway is ${o_(md(x))}.`, V(1, 1, 0)); add(cmp, V(1, 1, 0));
          end(D.cl ? `${raw(x.n)} is closer to ${a_(F(x.to))}.` : `${raw(x.n)} rounds to ${a_(F(x.to))}${D.tf && !D.tf.ok ? `, not ${esc(D.tf.c)}` : ''}.${D.tf ? ` The answer is ${a_(D.tf.w)}.` : ''}`, why, D.cl ? `${raw(x.n)} is closer to ${b_(F(x.to))}.` : ec, V(1, 1, 1, 1));
        } else {
          const h0 = D.t.every(q => q.n === x.n) ? `Nearest ${pn(x.r)}. ` : ''; const s1 = `${h0}${y(raw(x.n))} is between ${g_(F(x.lo))} and ${g_(F(x.hi))}.${half ? '' : ` Halfway is ${o_(md(x))}.`}`;
          if (D.t.length === 2) add(s1, V(1, 1, 0)); const s2 = D.t.length === 2 ? `${cmp} ${raw(x.n)} rounds to ` : `${s1} It rounds to `;
          if (last) end(`${s2}${a_(F(x.to))}. The answers are ${D.t.map(q => a_(f(q.to, q.r))).join(', ')}.`, 'Go to the closer number.', ec, V(1, 1, 1, 1)); else add(`${s2}${b_(F(x.to))}.`, V(1, 1, 1, 1));
        }
      });
      if (n1) { const x = D.t[0]; eq = done => E.g(raw(x.n)) + `<span class="eq-w">${D.cl ? 'is closer to' : 'rounds to'}</span>` + E.a(f(x.to, x.r), done); } hint = 'Which number is it closer to?';
    } else if (D.kind === 'near') {
      const { T, r, l, ok, any } = D, lo = R9(T - r / 2), hi = R9(T + r / 2), L = [Ln(R9(T - r), R9(T + r), r / 5)], base = [{ k: 0, v: T, c: GR }], H = [{ k: 0, v: lo, c: OR }, { k: 0, v: hi, c: OR }].filter(h => !l.some(v => near9(v, h.v))), P = w => l.map(v => ({ k: 0, v, q: w && ok.includes(v) ? 1 : 0, w: 1, y: 1 })), no = l.filter(v => !ok.includes(v));
      add(`Find ${g_(N(T))} on the line.`, { L, J: [], M: base }); add(`Halfway below is ${o_(N(lo))}. Halfway above is ${o_(N(hi))}.`, { L, J: [], M: base.concat({ k: 0, v: lo, c: OR }, { k: 0, v: hi, c: OR }) });
      add(any ? `Any number from ${o_(N(lo))} up to ${o_(N(hi))} rounds to ${N(T)}. ${N(hi)} rounds up.` : 'Put each number on the line. Halfway rounds up.', { L, J: [], M: any ? base.concat({ k: 0, v: lo, c: OR }, { k: 0, v: hi, c: OR }) : base.concat(P(0)) });
      end(any ? `${ok.map(v => a_(N(v))).join(' and ')} both round to ${N(T)}.` : `${ok.map(v => a_(N(v))).join(', ')} round${ok.length === 1 ? 's' : ''} to ${N(T)}.${no.length ? ` ${no.map(v => `${N(v)} rounds to ${N(R9(Math.floor(v / r + 0.5 + 1e-9) * r))}`).join('. ')}.` : ''}`, `They are between the 2 halfway numbers.`, `${ok.slice(0, 2).map(N).join(' and ')} round${ok.length === 1 ? 's' : ''} to ${b_(N(T))}.`, { L, J: [], M: base.concat(P(1)) }); void H; hint = 'Which numbers are closer to it?';
    } else return null;
    const two = rows.some(r => r.V.L.length > 1 || r.V.h2), up = rows.some(r => r.V.J.length);
    const steps = rows.map((r, i) => ({ say: r.say, run: S => { S.pl = Object.assign({ two, up }, r.V); },
      anim: c => { const M = window.AwsajMotion, svg = c.svg(), V = r.V; if (!M || !svg) return null; const was = i ? rows[i - 1].V : { L: [], J: [], M: [] }, bx = c.v.box, q = M.seq(svg), same = JSON.stringify(was.L[0]) === JSON.stringify(V.L[0]), jk = j => `${j.k}|${j.a}|${j.b}`, mk = m => `${m.k}|${m.v}|${m.q || 0}`, oj = new Set(same ? was.J.map(jk) : []), om = new Set(same ? was.M.map(mk) : []);
        if (i && !same) q.fade([bx.querySelector('[data-pk="0"]')], { ms: 350 });
        if (V.L.length > 1 && !(same && was.L.length > 1)) { const z = bx.querySelector('[data-pz]'); if (z) q.fade([z], { ms: 450 }); q.grow([bx.querySelector('[data-pk="1"] line')], { from: 'left', ms: 700 }); q.fade([...bx.querySelectorAll('[data-pk="1"] > :not(:first-child)')], { ms: 350 }); }
        const nm = V.M.map((m, k) => k).filter(k => !om.has(mk(V.M[k]))).map(k => bx.querySelector(`[data-pm="${k}"]`)).filter(Boolean), nj = V.J.map((_, k) => k).filter(k => !oj.has(jk(V.J[k])));
        const hop = () => { [0, 1].forEach(ln => { const e = nj.filter(k => V.J[k].k === ln).map(k => bx.querySelector(`[data-pj="${k}"]`)).filter(Boolean); if (e.length) q.hop(e.map(x => x.querySelector('path')), { fill: V.J.find(j => j.k === ln).c, r: 13, show: e.map(x => [...x.querySelectorAll('polygon, text')]) }); }); };
        if (V.mf) { const isQ = e => { const m = V.M[+e.dataset.pm]; return !!(m && m.q); }, a1 = nm.filter(e => !isQ(e)), a2 = nm.filter(isQ); if (a1.length && i) q.appear(a1, { gap: 220 }); hop(); if (a2.length && i) q.appear(a2, { gap: 220 }); }   // rounding: the numbers, then the jump to the closer one
        else { hop(); if (nm.length && i) q.appear(nm, { gap: 450 }); } const an = bx.querySelector('.pl-ans'); if (an) q.ring(an); return q.play(); } }));
    return { eq, steps, hint, kind: D.kind };
  }
  // the picture of a Show me step: one line, or a line and its zoom under it; the jumps above, the numbers under
  function drawPl(ctx) {
    const { s, v } = ctx, p = s.pl, PW = 1000, xa = 66, xb = 934, rm = ctx.room ? ctx.room() : null, want = rm && rm.w > 60 && rm.h > 60 ? PW * rm.h / rm.w : 0, up = p.up ? 104 : 46, G = p.two ? clamp(want - up - 92, 196, 270) : 0, H = up + G + 92, SH = ctx._shows = []; let g = '';
    const x = (L, t) => xa + (t - L.a) / (L.b - L.a) * (xb - xa), Y = k => up + k * G, wd = (t, fs) => String(t).length * fs * 0.56, T = (cx, y, t, fs, c, cls) => `<text x="${cx.toFixed(1)}" y="${y}" font-size="${fs}" font-weight="700" text-anchor="middle" dominant-baseline="central" fill="${c}"${cls ? ` class="${cls}"` : ''}>${esc(String(t))}</text>`;
    if (p.L.length > 1) { const L = p.L[0], Z = p.L[1], a = x(L, Z.a), b = x(L, Z.b); g += `<g data-pz="1"><polygon points="${a},${Y(0)} ${b},${Y(0)} ${xb},${Y(1)} ${xa},${Y(1)}" fill="#fff3cf"/><path d="M${a} ${Y(0) + 80} L${xa} ${Y(1) - 6} M${b} ${Y(0) + 80} L${xb} ${Y(1) - 6}" fill="none" stroke="#c98a00" stroke-width="4" stroke-dasharray="10 8"/><line x1="${a}" x2="${b}" y1="${Y(0)}" y2="${Y(0)}" stroke="#f0b429" stroke-width="22"/></g>`; }
    p.L.forEach((L, k) => {
      const y = Y(k), n = Math.round((L.b - L.a) / L.st), dp = Math.max(dpOf(L.st), dpOf(L.a)), ms = p.M.map((m, i) => ({ m, i })).filter(z => z.m.k === k), all = Math.max(dp, ...ms.map(z => dpOf(z.m.v)));
      const bs = ms.map(({ m, i }) => { const hid = m.q && !m.w, t = hid ? '?' : m.t || nfmt(m.v), w = Math.max(60, wd(t, 38) + 24), X = x(L, m.v); return { i, x: X, c: X, w, t, hid, an: m.q && m.w === 1, col: hid || m.q ? BL : m.y ? '#a87400' : m.c || OR }; }).sort((a, b) => a.x - b.x); void all;
      for (let r = 0; r < 14; r++) { for (let i = 1; i < bs.length; i++) { const o = bs[i - 1].c + bs[i - 1].w / 2 + 8 - (bs[i].c - bs[i].w / 2); if (o > 0) { bs[i - 1].c -= o / 2; bs[i].c += o / 2; } } bs.forEach(z => { z.c = clamp(z.c, z.w / 2 + 4, PW - 4 - z.w / 2); }); }
      const far = bs.some(z => Math.abs(z.c - z.x) > 3) || bs.some(z => !Number.isInteger(R9((p.M[z.i].v - L.a) / L.st))), gap = (xb - xa) / n, lab = i => nfmt(R9(L.a + i * L.st)), wm = Math.max(...Array.from({ length: n + 1 }, (_, i) => wd(lab(i), 36))), fs = wm + 16 <= gap ? 36 : Math.max(28, Math.floor(36 * (gap - 16) / wm)), ev = Math.max(1, Math.ceil((Math.max(...Array.from({ length: n + 1 }, (_, i) => wd(lab(i), fs))) + 8) / gap)); void far;
      g += `<g data-pk="${k}"><line x1="${xa - 16}" x2="${xb + 16}" y1="${y}" y2="${y}" stroke="${INK}" stroke-width="7" stroke-linecap="round"/>`;
      for (let i = 0; i <= n; i++) { const X = xa + i * gap, t = lab(i), w = wd(t, fs) / 2 + 9; g += `<line x1="${X.toFixed(1)}" x2="${X.toFixed(1)}" y1="${y - 14}" y2="${y + 14}" stroke="${INK}" stroke-width="5"/>`; if (i % ev || bs.some(z => X + w > z.c - z.w / 2 && X - w < z.c + z.w / 2)) continue; SH.push(t); g += T(X, y + 48, t, fs, INK); }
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
      const setR = i => { s.r = RL[i] || null; s.all = false; s.rev.ans = false; s.rev.half = false; };
      const st = fin(s.n) ? this.deep(s).st : 1;
      return [
        fin(s.n) && !hid ? { t: 'step', k: 'n', label: 'Number', val: s.n, html: esc(nfmt(s.n)), min: 0, max: 9999999,
          inc: () => { def.setN(s, round(s.n + st, 6)); }, dec: () => { if (s.n - st < -1e-9) return false; def.setN(s, round(Math.max(0, s.n - st), 6)); } } : null,
        { t: 'step', k: 'r', label: 'Round to', val: ri, html: s.r ? nfmt(s.r) : 'none', min: 0, max: RL.length - 1, inc: () => setR(ri + 1), dec: () => setR(ri - 1) },
        fin(s.n) ? (s.hideN ? { t: 'btn', k: 'hn', label: 'Show the number', ic: 'eye', opt: true, run: () => { s.hideN = false; s.rev.nmark = true; } }
          : { t: 'btn', k: 'hn', label: 'Hide the number (?)', ic: 'eyeoff', opt: true, run: () => { s.hideN = true; s.rev.nmark = false; s.all = false; } }) : null,
        { t: 'btn', k: 'out', label: 'Zoom out to one line', ic: 'back', opt: true, dis: s.lines.length < 2, why: 'There is one line', run: () => { s.lines = s.lines.slice(0, 1); } },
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
        { say: `${n} is between ${nfmt(R.lo)} and ${nfmt(R.hi)}.`, run: X => { openTo(X, MAXL); }, hi: c => ivOf(c.s, R.lo, R.r).concat('.pa-nbox') },
        { say: `Halfway between them is ${nfmt(R.mid)}.`, run: X => { X.rev.half = true; }, hi: '.pa-half' },
        { say: R.half ? `${n} is halfway, so it rounds up to ${nfmt(R.hi)}.` : `${n} is ${R.to === R.hi ? 'more' : 'less'} than ${nfmt(R.mid)}, so it rounds ${R.to === R.hi ? 'up' : 'down'} to ${nfmt(R.to)}.`, run: X => { X.rev.ans = true; X.rev.nmark = true; }, hi: '[data-pin] .pa-pin' }];
      if (s.hideN && fin(s.n)) { const L = this.deep(s); return [
        { say: `Each step on this line is ${nfmt(L.st)}.`, run: X => { void X; }, hi: c => { const k = c.s.lines.indexOf(this.deep(c.s)); return [`[data-iv="${k}_0"]`]; } },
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
    whyNot(s) { return s.dec ? 'This line is in thousandths: the smallest step' : 'Whole numbers only in this grade'; },
    answer(ctx, on) { const s = ctx.s; if (on) { s.eyeLines = JSON.stringify(s.lines); openTo(s, MAXL); } else if (s.eyeLines) { s.lines = JSON.parse(s.eyeLines); delete s.eyeLines; } },
    summary: ctx => { const s = ctx.s, R = rounding(s); return { n: s.n, round: s.r, lines: s.lines.map(L => [L.a, L.b, L.st]), roundsTo: R ? R.to : null, halfway: R ? R.mid : null, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    note(ctx) {
      if (ctx.stp) return '';   // the steps say it
      const s = ctx.s, R = rounding(s); if (!R || !ctx.shown('ans')) return '';
      const n = nfmt(s.n), t = R.half ? `${n} is halfway: it rounds up to ${nfmt(R.hi)}.` : `${n} is nearer ${nfmt(R.to)} than ${nfmt(R.to === R.lo ? R.hi : R.lo)}. ${n} rounds to ${nfmt(R.to)}.`;
      return `<span class="pa-eqs"><b>${esc(t)}</b></span>`;
    },
    draw(ctx) {
      if (ctx.s.pl) return drawPl(ctx);
      const { s, v } = ctx, sel = ctx.sel || {}, R = rounding(s), nL = s.lines.length, H = ytop(nL - 1) + (!s.r && nL === 1 ? 136 : 100);
      let g = '<defs></defs>';
      // the funnels first (under the lines)
      for (let k = 0; k + 1 < nL; k++) {
        const L = s.lines[k], Z = s.lines[k + 1], xa = X(L, Z.a), xb = X(L, Z.b), y = ytop(k), y2 = ytop(k + 1);
        g += `<rect class="pa-ivz" x="${xa}" y="${y - 20}" width="${xb - xa}" height="40"/>`;
        g += `<polygon class="pa-funnel" points="${xa},${y + 22} ${xb},${y + 22} ${X1},${y2 - 82} ${X0},${y2 - 82}"/>`;
      }
      let deepest = -1; s.lines.forEach((L, k) => { if (fin(s.n) && s.n >= L.a - 1e-9 && s.n <= L.b + 1e-9) deepest = k; });
      s.lines.forEach((L, k) => {
        const y = ytop(k), n = cnt(L), px = (X1 - X0) / n, dp = places(L.st);
        // the parts: tap to zoom
        for (let i = 0; i < n; i++) {
          const a = round(L.a + i * L.st, 9), id = 'i' + nfmt(a) + '_' + nfmt(L.st), c = s.col[id], zd = k + 1 < nL && Math.abs(s.lines[k + 1].a - a) < 1e-9 && Math.abs(s.lines[k + 1].st * 10 - L.st) < 1e-9;
          g += `<rect class="pa-iv${sel.k === id ? ' hi' : ''}" data-iv="${k}_${i}" data-z="${zd ? 1 : 0}" x="${X(L, a) + 3}" y="${y - 44}" width="${px - 6}" height="88" rx="8"${c ? ` style="fill:${c};fill-opacity:.45"` : ''}/>`;
        }
        g += `<line class="nl-line" pointer-events="none" x1="${X0 - 18}" x2="${X1 + 18}" y1="${y}" y2="${y}"/>`;
        // the two neighbors' green boxes: a number written under one (9,100 beside the 9,000 box) is left out, so none overlap
        const boxes = R ? [R.lo, R.hi].filter(t => t >= L.a - 1e-9 && t <= L.b + 1e-9).map(t => { const lab = nfmt(t, dp), bw = Math.max(72, lab.length * 18 + 28), bx = clamp(X(L, t), bw / 2 + 4, W - bw / 2 - 4); return [bx - bw / 2, bx + bw / 2]; }) : [];
        const under = (x, lab, fs) => { const hw = lab.length * fs * 0.3 + 4; return boxes.some(([l, r]) => x + hw > l && x - hw < r); };
        // tenths of each part as small ticks on the last line (a ruler's mm)
        for (let i = 0; i <= n; i++) {
          const t = round(L.a + i * L.st, 9), x = X(L, t), tk = 't' + nfmt(t), isLo = R && Math.abs(t - R.lo) < 1e-9, isHi = R && Math.abs(t - R.hi) < 1e-9, isMid = R && Math.abs(t - R.mid) < 1e-9;
          g += `<line class="nl-tick" pointer-events="none" x1="${x}" x2="${x}" y1="${y - 18}" y2="${y + 18}" stroke-width="4"/>`;
          const lab = nfmt(t, dp), hid = s.hideT[tk], fs = W1.fitSize(lab, px - 4, 34);
          let lb = '';
          if (isLo || isHi) { const bw = Math.max(72, lab.length * 18 + 28), bx = clamp(x, bw / 2 + 4, W - bw / 2 - 4); lb = `<rect class="pa-nbox" x="${bx - bw / 2}" y="${y - 76}" width="${bw}" height="50" rx="12"/>` + PA.label(bx, y - 50, lab, Math.max(fs, 26), 'pa-near', bw - 8); }
          else if (isMid && ctx.shown('half')) lb = PA.label(x, y - 50, lab, Math.max(fs, 24), 'pa-halft') + `<text x="${x}" y="${y - 96}" font-size="22" text-anchor="middle" class="pa-halft" pointer-events="none">halfway</text>`;
          else if (!hid && !under(x, lab, fs)) lb = PA.label(x, y - 50, lab, fs, 'pa-tl');
          g += `<g data-tick="${k}_${i}"><rect class="pa-hit${sel.k === tk ? ' hi' : ''}" x="${x - Math.min(px, 90) / 2}" y="${y - 84}" width="${Math.min(px, 90)}" height="40" rx="8"/>${lb}</g>`;
        }
        // halfway between ticks (450 on a 0 to 1,000 line)
        if (R && ctx.shown('half') && R.mid > L.a && R.mid < L.b) {
          const x = X(L, R.mid); g += `<line class="pa-half" x1="${x}" x2="${x}" y1="${y - 30}" y2="${y + 30}" pointer-events="none"/>`;
          if (!onTick(L, R.mid)) g += `<text x="${clamp(x, 90, W - 90)}" y="${y - 96}" font-size="24" text-anchor="middle" class="pa-halft" pointer-events="none">halfway ${esc(nfmt(R.mid))}</text>`;
        }
        // ◀ zoom out (a zoomed line)
        if (k > 0) g += `<g data-out="${k}"><circle class="pa-out" cx="${X0 - 64}" cy="${y}" r="34"/><text x="${X0 - 66}" y="${y + 2}" font-size="30" text-anchor="middle" dominant-baseline="middle" class="pa-outt">◀</text></g>`;
        // the number: a red marker on every line that holds it; its value on the deepest one
        if (fin(s.n) && s.n >= L.a - 1e-9 && s.n <= L.b + 1e-9) {
          const x = X(L, s.n), c = s.col.n, hidN = s.hideN && !ctx.shown('nmark');
          g += `<g data-pin="${k}"><rect class="pa-hit" x="${x - 32}" y="${y + 6}" width="64" height="${k === deepest ? 84 : 56}" rx="12"/><path class="pa-pin${sel.k === 'n' ? ' hi' : ''}" d="M${x} ${y + 4} L${x - 15} ${y + 30} L${x + 15} ${y + 30} Z"${c ? ` style="fill:${c}"` : ''}/>`;
          if (k === deepest) {
            const t = hidN ? '?' : nfmt(s.n), w = Math.max(80, t.length * 20 + 26), xc = clamp(x, X0 - 30 + w / 2, X1 + 30 - w / 2);
            g += hidN ? `<rect class="qbox" x="${xc - w / 2}" y="${y + 36}" width="${w}" height="54" rx="12"/><text x="${xc}" y="${y + 64}" font-size="34" text-anchor="middle" dominant-baseline="middle" class="qtxt">?</text>`
              : `<rect class="pa-pv" x="${xc - w / 2}" y="${y + 36}" width="${w}" height="54" rx="12" style="stroke:${c || 'var(--mark)'}"/>` + PA.label(xc, y + 64, t, 32, 'pa-pint', w - 12);
          }
          g += '</g>';
        }
      });
      if (!s.r && nL === 1) g += `<text x="${W / 2}" y="${H - 16}" font-size="22" text-anchor="middle" class="pa-empty" pointer-events="none">Tap a part of the line to zoom in</text>`;
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Zoom number line">${g}</svg>`;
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
      if (el.dataset.out) return 'Zoom out'; if (el.dataset.pin != null) return 'The number ' + (fin(s.n) ? nfmt(s.n) : '');
      const [k, i] = (el.dataset.iv || el.dataset.tick).split('_').map(Number), L = s.lines[k], a = round(L.a + i * L.st, 9);
      return el.dataset.iv ? `Part from ${nfmt(a)} to ${nfmt(round(a + L.st, 9))}: tap to zoom in` : nfmt(a);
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
    ivC(ctx, k, i) { const L = ctx.s.lines[clamp(k, 0, ctx.s.lines.length - 1)]; i = clamp(i, 0, cnt(L) - 1); return P2S(ctx, X(L, L.a + (i + 0.5) * L.st), ytop(ctx.s.lines.indexOf(L)) + 26); },
    pinC(ctx) { const s = ctx.s; let k = 0; s.lines.forEach((L, j) => { if (fin(s.n) && s.n >= L.a && s.n <= L.b) k = j; }); const L = s.lines[k]; return P2S(ctx, fin(s.n) ? X(L, s.n) : X0, ytop(k) + 24); },
    help: [
      { demo: 'tap', say: 'Tap a part of the line. It zooms into a new line of 10 parts.', show: ctx => ({ tap: true, pts: [def.ivC(ctx, 0, 3)] }) },
      { demo: 'drag', say: 'Drag the red marker to move the number, or tap a number on a line.', show: ctx => { const a = def.pinC(ctx); return { pts: [a, [a[0] + 70, a[1]], [a[0] + 120, a[1]]] }; } },
      { demo: 'tap', say: 'Tap ◀ on a line to zoom back out.', show: ctx => ({ tap: true, pts: [ctx.s.lines.length > 1 ? P2S(ctx, X0 - 64, ytop(1)) : def.ivC(ctx, 0, 0)] }) },
      { demo: 'step', say: 'Use Round to − and + under the line. The two neighbors show in green.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="r"][data-cd="1"]')] }) },
      { demo: 'field', say: 'Tap the ? under Rounds to. Is the number before or after halfway?', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="ans"]') || elC(ctx, '[data-cc="r"][data-cd="1"]')] }) },
    ],
    tips: ['Rounding: show Halfway first and ask "is it before or after halfway?" before showing Rounds to.',
      'Zoom one step at a time and say the new step: "Now each jump is one tenth."',
      'Hide the number (the gear) and ask the class to read it from the zoomed line.',
      '3.47 or 3.5? Zoom 3 to 4 and point at where each sits: 3.47 is before 3.5.'],
    rounding, init,
  };
  TK.define(def);
})();
