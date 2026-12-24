/* Kit tool: doublenumberline (Double number line; planned tool, batch A). Set-up keys (every shape the lessons use):
     { k: 'doublenumberline', top: { from, to, step, label, den }, bottom: { from, to, step, label, den },
       pairs: [[top, bottom], ...], jumps: [[from, to], ...] (top values), rule: "× 100", write, answers: [...] }
   from / to / step may be numbers or strings ("10,560", "2.5"); step "1/4" or den 4 = fraction ticks (labels stacked, mixed
   numbers as a whole number beside a stacked fraction). A pair value may be a number, "?", "1 2/4" or money "QR 1 and 75 dh"
   (= 1.75, written as given). answers[i] is the value behind the i-th "?" (pairs in order, top before bottom); with no answer
   the "?" is worked out from the lines. The two lines are drawn over the same width, so matching values sit one above the other.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups, no keypad. Tap a number on a line = link it to the other line
   (its partner shows as "?"); tap a "?" = show it (tap the shown value again = hide it); tap a link or a value = pick that
   link; tap a jump = pick it; tap a unit (m, cm) = hide or show that line's numbers; drag from one number to another on a
   line = a jump drawn on both lines. Under the picture: the Rule reading ("?" until tapped); with nothing picked, Next link
   (links the next number); for a picked link, Link at − / + (moves it along the top line), Hide (?) / Show, Take away; for
   a picked jump, Take the jump away. Behind the gear: Lines (m and cm, kg and g, quarters and eighths ...), Hide the top
   numbers, Hide the bottom numbers, Hide the jump sizes, Take away the links and jumps. Show steps: the rule, then each
   "?" worked out with it (3 × 100 = 300). */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, PA = window.AwsajPA; if (!TK || !W1 || !W2 || !PA) return;
  const { esc, clamp, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const { num, isQ, fin, round, nfmt } = PA;
  const W = 1000, X0 = 160, X1 = 955, GAP = 200;
  // the two lines' heights: room above and below for jumps only when there are jumps (no empty bands)
  // and the lines further apart when the room is tall (fluid 'both': the picture fills its room)
  // a pair value between two ticks (9.5 cm) has its box out past the tick numbers (onTk), so the 9 and 10 stay readable
  // (tool audit 18 Dec): the band above / below the lines grows for it
  const onTk = (L, v) => ticks(L).some(t => Math.abs(X(L, t) - X(L, v)) < 1);
  const offTk = s => (s.pairs || []).some(p => !onTk(s.top, p.t) || !onTk(s.bot, p.b));
  const geo = (s, rm) => {
    const pad = Math.max(s.jumps && s.jumps.length ? 166 : 92, offTk(s) ? 146 : 0), want = rm && rm.w > 60 && rm.h > 60 ? W * rm.h / rm.w - 2 * pad : 0;
    const TY = pad, BY = TY + Math.round(clamp(want, GAP, GAP * 2)); return { TY, BY, H: BY + pad };
  };
  const PRESETS = [
    ['m|cm', { from: 0, to: 5, step: 1, label: 'm' }, { from: 0, to: 500, step: 100, label: 'cm' }],
    ['cm|mm', { from: 0, to: 5, step: 1, label: 'cm' }, { from: 0, to: 50, step: 10, label: 'mm' }],
    ['km|m', { from: 0, to: 5, step: 1, label: 'km' }, { from: 0, to: 5000, step: 1000, label: 'm' }],
    ['kg|g', { from: 0, to: 5, step: 1, label: 'kg' }, { from: 0, to: 5000, step: 1000, label: 'g' }],
    ['L|mL', { from: 0, to: 5, step: 1, label: 'L' }, { from: 0, to: 5000, step: 1000, label: 'mL' }],
    ['QR|dh', { from: 0, to: 5, step: 1, label: 'QR' }, { from: 0, to: 500, step: 100, label: 'dh' }],
    ['h|min', { from: 0, to: 4, step: 1, label: 'h' }, { from: 0, to: 240, step: 60, label: 'min' }],
    ['quarters|eighths', { from: 0, to: 3, den: 4, label: 'quarters' }, { from: 0, to: 3, den: 8, label: 'eighths' }],
  ];
  // one line from its set-up: { a, b, st (step), den, lab }
  function line(c, dflt) {
    c = c && typeof c === 'object' ? c : dflt;
    let a = num(c.from), b = num(c.to), den = 0, st = c.step;
    if (typeof st === 'string' && /^\d+\/\d+$/.test(st.trim())) { den = +st.split('/')[1]; st = 1 / den; }
    if (+c.den > 0) { den = Math.round(+c.den); st = 1 / den; }
    st = num(st);
    if (!fin(a)) a = 0; if (!fin(b) || b <= a) b = a + (fin(st) && st > 0 ? st * 4 : 4);
    if (!fin(st) || st <= 0 || (b - a) / st > 120) st = (b - a) / Math.min(10, Math.max(1, Math.round(b - a)));
    return { a, b, st: round(st, 9), den, lab: c.label != null ? String(c.label) : '' };
  }
  const ticks = L => { const n = Math.round((L.b - L.a) / L.st), out = []; for (let i = 0; i <= n; i++) out.push(round(L.a + i * L.st, 9)); return out; };
  const X = (L, v) => X0 + (v - L.a) / (L.b - L.a) * (X1 - X0);
  const other = (s, side, v) => { const A = side ? s.bot : s.top, B = side ? s.top : s.bot; return round(B.a + (v - A.a) / (A.b - A.a) * (B.b - B.a), 6); };
  // a value written on a line: fraction lines in quarters (stacked, mixed), money / given strings as written
  function txt(L, v) {
    if (typeof v === 'string' && !isQ(v)) return v;
    if (!fin(v)) return String(v);
    if (L.den) return PA.fracStr(Math.round(v * L.den), L.den);
    return nfmt(v);
  }
  function init(cfg, ctx) {
    const c = cfg || {}, has = c.top || c.bottom, pre = PRESETS[0];
    const top = line(c.top, pre[1]), bot = line(c.bottom, has ? Object.assign({}, pre[2], { from: top.a * 100, to: top.b * 100 }) : pre[2]);
    const ans = Array.isArray(c.answers) ? c.answers.slice() : c.answer != null ? [c.answer] : [];
    let qi = 0;
    const pairs = (Array.isArray(c.pairs) ? c.pairs : []).filter(p => Array.isArray(p) && p.length >= 2).slice(0, 8).map((p, id) => {
      const o = { id, t: null, b: null, ts: null, bs: null, tq: isQ(p[0]), bq: isQ(p[1]), ta: null, ba: null };
      if (o.tq) o.ta = ans[qi++] != null ? ans[qi - 1] : null; else { o.t = num(p[0]); if (typeof p[0] === 'string' && !/^[\d.,]+$/.test(p[0].trim())) o.ts = p[0]; }
      if (o.bq) o.ba = ans[qi++] != null ? ans[qi - 1] : null; else { o.b = num(p[1]); if (typeof p[1] === 'string' && !/^[\d.,]+$/.test(p[1].trim())) o.bs = p[1]; }
      if (o.tq && o.bq) { o.t = top.a; o.tq = false; }
      if (o.t == null || !fin(o.t)) o.t = fin(o.b) ? other({ top, bot }, 1, o.b) : top.a;
      if (o.b == null || !fin(o.b)) o.b = other({ top, bot }, 0, o.t);
      return o;
    });
    const jumps = (Array.isArray(c.jumps) ? c.jumps : []).filter(j => Array.isArray(j) && fin(num(j[0])) && fin(num(j[1]))).slice(0, 6).map((j, id) => ({ id, a: num(j[0]), b: num(j[1]) }));
    return { top, bot, pairs, jumps, nid: pairs.length, njid: jumps.length, hideL: [false, false], hideT: {}, eq: {}, rule: c.rule ? String(c.rule) : null, write: !!c.write };
  }
  // the rule between the lines: "× 100" (both start at 0), "+ 12" (same steps), else "× 2.2"
  function rule(s) {
    if (s.rule) return s.rule;
    const T = s.top, B = s.bot, r = (B.b - B.a) / (T.b - T.a);
    if (T.a === 0 && B.a === 0) return Math.abs(r - 1) < 1e-9 ? '=' : '× ' + nfmt(round(r, 4));
    if (Math.abs(r - 1) < 1e-9) return (B.a - T.a >= 0 ? '+ ' : '− ') + nfmt(Math.abs(B.a - T.a));
    return '× ' + nfmt(round(r, 4));
  }
  // the pair's two values as shown (a "?" side: its answer or the worked-out value)
  const pv = (s, p, side) => side ? (p.bq && p.ba != null ? p.ba : p.bs != null ? p.bs : p.b) : (p.tq && p.ta != null ? p.ta : p.ts != null ? p.ts : p.t);
  const pq = (p, side) => side ? p.bq : p.tq;
  const qk = (p, side) => 'q' + p.id + (side ? 'b' : 't');
  const eqTxt = (s, p) => `${txt(s.top, pv(s, p, 0))} ${s.top.lab} = ${txt(s.bot, pv(s, p, 1))} ${s.bot.lab}`.replace(/\s+/g, ' ').trim();

  const inv = r => /^×/.test(r) ? r.replace(/^×/, '÷') : /^÷/.test(r) ? r.replace(/^÷/, '×') : /^\+/.test(r) ? r.replace(/^\+/, '−') : /^[−-]/.test(r) ? r.replace(/^[−-]/, '+') : null;
  const sayN = t => String(t).replace(/(\d+)\/(\d+)/g, '$1 over $2');

  /* ---------------- Show me (22 Dec): the two lines work through the problem on screen (its words and numbers: AwsajNL, numberline.js).
     Kinds: conv (4 m = ? cm, 800 cm = ? m; more than one: one after the other)   mix (2 min 17 s = ? s, 137 s = ? min and s)
     cmp (2 m or 150 cm: change to the small unit, then compare or order)   add (2 m − 45 cm, QR 1 + 25 dh + 10 dh)
     ratio (3 pens cost 6: 9 pens?; 5 miles ≈ 8 km)   pct (30% of 90 from 10%)   clock (7:40 p.m. = 19:40). No plan when the lines cannot answer. */
  const OR = '#d9660f', GR = '#1e8a4c', BL = '#1857b8';
  // unit: [name for 1, name for more, group, size]
  const U = { mm: ['mm', 'mm', 'len', 1], cm: ['cm', 'cm', 'len', 10], m: ['m', 'm', 'len', 1000], km: ['km', 'km', 'len', 1e6], g: ['g', 'g', 'mass', 1], kg: ['kg', 'kg', 'mass', 1000], t: ['t', 't', 'mass', 1e6],
    mL: ['mL', 'mL', 'cap', 1], L: ['L', 'L', 'cap', 1000], s: ['second', 'seconds', 'time', 1], min: ['minute', 'minutes', 'time', 60], h: ['hour', 'hours', 'time', 3600], day: ['day', 'days', 'time', 86400], week: ['week', 'weeks', 'time', 604800],
    month: ['month', 'months', 'yr', 1], year: ['year', 'years', 'yr', 12], dh: ['dh', 'dh', 'qr', 1], QR: ['QR', 'QR', 'qr', 100], in: ['inch', 'inches', 'il', 1], ft: ['foot', 'feet', 'il', 12], yd: ['yard', 'yards', 'il', 36],
    oz: ['ounce', 'ounces', 'im', 1], lb: ['pound', 'pounds', 'im', 16], cup: ['cup', 'cups', 'ic', 1], pt: ['pint', 'pints', 'ic', 2], qt: ['quart', 'quarts', 'ic', 4], gal: ['gallon', 'gallons', 'ic', 16], mi: ['mile', 'miles', 'x', 0] };
  const UA = [['mm', 'mm|millimeters?'], ['cm', 'cm|centimeters?'], ['km', 'km|kilometers?'], ['kg', 'kg|kilograms?'], ['mL', 'm[lL]|milliliters?'], ['min', 'min|minutes?'], ['m', 'm|meters?'], ['g', 'g|grams?'], ['L', 'L|l|liters?'], ['s', 's|sec|seconds?'], ['h', 'h|hours?'],
    ['day', 'days?'], ['week', 'weeks?'], ['month', 'months?'], ['year', 'years?'], ['dh', 'dh|dirhams?'], ['QR', 'QR|riyals?'], ['in', 'in|inch|inches'], ['ft', 'ft|foot|feet'], ['yd', 'yd|yards?'], ['oz', 'oz|ounces?'], ['lb', 'lb|pounds?'], ['cup', 'c|cups?'], ['pt', 'pt|pints?'], ['qt', 'qt|quarts?'], ['gal', 'gal|gallons?'], ['t', 't|tons?|tonnes?'], ['mi', 'mi|miles?']];
  const UALL = UA.map(x => x[1]).join('|'), unitOf = t => { const u = UA.find(([, r]) => new RegExp('^(?:' + r + ')$').test(String(t || '').trim())); return u ? u[0] : null; };
  const CROSS = { 'mi|km': [5, 8], 'kg|lb': [1, 2.2], 'in|cm': [1, 2.5], 'ft|cm': [1, 30] };
  const NN = '\\d{1,3}(?:,\\d{3})+(?:\\.\\d+)?|\\d+(?:\\.\\d+)?';
  // the amounts in a text: { u, v } or { u, v, u2, v2 } (2 min 17 s; QR 3 and 25 dh), with where they stand
  function amounts(t) {
    const out = [], P = s => parseFloat(String(s).replace(/,/g, '')), RE = new RegExp(`QR\\s*(${NN})(?:\\s*(?:and\\s*)?(\\d+)\\s*dh)?|(?<![\\d.,/])(${NN})\\s*(${UALL})(?![a-zA-Z])(?:\\s*(?:and\\s*)?(\\d+)\\s*(${UALL})(?![a-zA-Z²³]))?(?![²³])`, 'g');
    let m; while ((m = RE.exec(t))) {
      if (m[1] != null) { const d = /\.(\d\d)$/.exec(m[1]); if (d && +d[1]) out.push({ u: 'QR', v: P(m[1]), i: m.index, e: RE.lastIndex }); else out.push(m[2] != null ? { u: 'QR', v: P(m[1]), u2: 'dh', v2: +m[2], i: m.index, e: RE.lastIndex } : { u: 'QR', v: P(m[1]), i: m.index, e: RE.lastIndex }); continue; }
      const u = unitOf(m[4]), u2 = m[6] ? unitOf(m[6]) : null, ok = u2 && /[a-zA-Z]\s/.test(m[0].slice(m[3].length).trim()) && U[u][2] === U[u2][2] && U[u][3] > U[u2][3] && +m[5] < U[u][3] / U[u2][3] && !(u === 'h' && u2 === 's');      // "1 hour and 100 seconds" is the end of a list, not one time
      if (u2 && !ok) { RE.lastIndex = m.index + m[0].length - m[0].slice(m[0].indexOf(m[4], m[3].length) + m[4].length).length; }
      out.push(ok ? { u, v: P(m[3]), u2, v2: +m[5], i: m.index, e: RE.lastIndex } : { u, v: P(m[3]), i: m.index, e: RE.lastIndex });
    }
    return out;
  }
  const R9 = v => round(v, 6), isI = v => Math.abs(v - Math.round(v)) < 1e-6;
  const inU = (q, u) => U[q.u][2] === U[u][2] ? R9((q.v * U[q.u][3] + (q.v2 ? q.v2 * U[q.u2][3] : 0)) / U[u][3]) : null;
  const nm = (u, v) => U[u][v === 1 ? 0 : 1], qty = (v, u) => u === 'QR' ? `QR ${nfmt(v)}` : `${nfmt(v)} ${nm(u, v)}`, two = (v, u, v2, u2) => `${qty(v, u)} and ${qty(v2, u2)}`, qs = q => q.v2 != null ? two(q.v, q.u, q.v2, q.u2) : qty(q.v, q.u);
  const short = u => ({ s: 'seconds', min: 'minutes', h: 'hours', day: 'days', week: 'weeks', month: 'months', year: 'years', in: 'inches', ft: 'feet', yd: 'yards', oz: 'ounces', lb: 'pounds', cup: 'cups', pt: 'pints', qt: 'quarts', gal: 'gallons', mi: 'miles' })[u] || u;
  function think(C, P) {
    const NL = window.AwsajNL, Q = NL && NL.problem(); if (!Q) return null; const { near } = NL, W = Q.words.replace(/(\d)\s*°C?/g, '$1').replace(/([a-z]\.)(?=\d)/g, '$1 '), A = Q.A, An = Q.ans, S = def.init(C), hit = v => A.some(x => near(x, v)); void P;
    const L0 = { a: unitOf(S.top.lab), b: unitOf(S.bot.lab) }, tf = /true (or|and) false|true false|\btrue\b.*\?|right\?|correct\?/i.test(W), aT = /^\W*(?:[a-d]\)\s*)?true|^\W*yes/i.test(An), aF = /^\W*(?:[a-d]\)\s*)?false|^\W*no\b/i.test(An);
    const mk = (kind, o, T, B, pairs) => { const c = { k: C.k || 'doublenumberline', top: T, bottom: B, pairs, answers: o.answers || [] }; c._p = Object.assign({ kind, words: W.slice(0, 160) }, o); return c; };
    const lines = (big, sm, n, u = 1) => { const r = R9(U[big][3] / U[sm][3]); return [{ from: 0, to: n, step: u, label: short(big) }, { from: 0, to: R9(n * r), step: R9(r * u), label: short(sm) }]; }, bigU = v => v <= 12 ? 1 : [2, 5, 10, 20, 50, 100].find(u => v / u <= 10 && isI(v / u)) || [5, 10, 20, 50, 100].find(u => v / u <= 10) || 0;
    if (/fraction|clock face|\bangle|volume of|\barea\b|how many (?:notes|coins)|change does|tool to measure|best (unit|estimate)|instrument/i.test(W) && !/convert|change \d/i.test(W)) return null;
    /* the 24-hour clock */
    if (/24/.test(S.bot.lab + S.top.lab) || /24.hour|12.hour/i.test(W)) {
      const ts = t => [...t.matchAll(/(\d{1,2}):(\d\d)(?:\s*([ap])\.?m)?/gi)].map(m => ({ h: +m[1], m: m[2], ap: m[3] ? m[3].toLowerCase() : '', s: `${m[1]}:${m[2]}` })), w = ts(W), a = ts(An); if (!a.length || w.length > 6) return null;
      const an = a[a.length - 1]; if (/how long|start|finish|later|order|before/i.test(W) && w.length !== 1) return null; const pm = /p\.?\s?m\b|evening|afternoon|night/i.test(W + ' ' + An), am = /a\.?\s?m\b|morning/i.test(W + ' ' + An);
      let q = w.find(x => x.m === an.m && x.s !== an.s && (Math.abs(x.h - an.h) === 12 || x.h === an.h)); const pic = !w.length; if (pic) { if (an.h > 12) q = { h: an.h - 12, m: an.m, ap: 'p', s: `${an.h - 12}:${an.m}` }; else if (am && an.h < 12 && an.h > 0 && /^0|24/.test(an.s + W)) q = { h: an.h, m: an.m, ap: 'a', s: `${an.h}:${an.m}` }; }
      if (!q || q.h === 0 || an.h === 0 || q.h === 12 || an.h === 12 || q.h > 24) return null; const to24 = an.h > 12 || an.h < 12 && q.h === an.h && (/^0/.test(an.s) || an.h > 9 && !/12.hour/i.test(W)), night = q.h > 12 || an.h > 12; if (night ? !pm : !am) return null; if (tf && !aT && !aF) return null;
      const h12 = Math.min(q.h, an.h), h24 = night ? h12 + 12 : h12; if (h12 > 11) return null;
      return mk('clock', { h12, h24, m: an.m, night, to24, q: q.s.replace(/^0(?=\d:)/, to24 ? '' : '0'), a: an.s, pic, tf: tf && w.length > 1 ? (aF ? 'False' : 'True') : '', answers: [to24 ? h24 : h12] },
        { from: 0, to: 12, step: 1, label: night ? 'p.m.' : 'a.m.' }, { from: night ? 12 : 0, to: night ? 24 : 12, step: 1, label: '24-hour clock' }, [to24 ? [h12, '?'] : ['?', h24]]);
    }
    /* percent of an amount */
    if (/%/.test(W) && !/pie|decimal|fraction as|discount|off\b|increase/i.test(W)) {
      const ms = [...W.matchAll(/(\d+)% of (?:QR ?)?((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+(?!\d*%))?)/g)].map(m => ({ p: +m[1], n: parseFloat(m[2].replace(/,/g, '')) })); if (!ms.length || tf) return null;
      const N = ms[ms.length - 1].n, asked = [...new Set(ms.filter(x => x.n === N).map(x => x.p).concat([...W.matchAll(/(\d+)% ?=/g)].map(m => +m[1])))].filter(p => hit(R9(p * N / 100)) && p > 0 && p < 100), last = asked.find(p => near(R9(p * N / 100), A[A.length - 1])) || asked[asked.length - 1];
      if (!asked.length || !ms.some(x => x.n === N) || last == null) return null; const small = last < 10 && asked.every(p => p <= 10); if (!A.every(v => near(v, N) || asked.concat([1, 5, 10, 20, 25, 50, 100]).some(p => near(v, R9(p * N / 100)) || near(v, p)) || W.includes(nfmt(v)))) return null;
      return mk('pct', { p: last, n: N, small, asked: asked.filter(p => p !== last), qr: /QR/.test(W), answers: [R9(last * N / 100)] }, { from: 0, to: small ? 10 : 100, step: small ? 1 : 10, label: '%' }, { from: 0, to: small ? R9(N / 10) : N, step: R9(N / (small ? 100 : 10)), label: /QR/.test(W) ? 'QR' : S.bot.lab && S.bot.lab !== 'amount' ? S.bot.lab : 'amount' }, [[small ? 10 : 100, small ? R9(N / 10) : N], [last, '?']]);
    }
    if (/%/.test(S.top.lab)) return null;
    // the amounts may be in the picture only (1 hour ○ 24 minutes; A 1 minute, B 90 seconds)
    const cmpW = /<|>|compare|\border\b|longer|shorter|heavier|lighter|greater|correct|right/i.test(W), Wp = cmpW && !amounts(W).length && NL.raw ? NL.raw(Q.el, ' | ').replace(/[★]/g, ' ').replace(/\s+/g, ' ') : W;
    const Wq = amounts(Wp).map((q, i, l) => q.v2 != null && l.some(z => z.v2 == null && z.u === q.u2 && z.v === q.v2) && new RegExp(`${q.v2} ?(?:${UALL})\\s*=`).test(W) ? { u: q.u, v: q.v } : q), Aq = amounts(An);
    // the units the problem speaks of
    const us = [...new Set([...Wq, ...Aq].flatMap(q => q.u2 ? [q.u, q.u2] : [q.u]).concat([...W.matchAll(new RegExp(`(?<![a-zA-Z'’])(${UALL})(?![a-zA-Z'’.])`, 'g'))].map(m => unitOf(m[1]))).concat(Object.values(L0)))].filter(Boolean);
    const lets = Wq.map(q => (/(?:^|[\s.])([A-E])\)?[ |]*$/.exec(Wp.slice(Math.max(0, q.i - 6), q.i)) || [])[1] || ''), aL = An.match(/(?<![A-Za-z])[A-E](?![A-Za-z])/g) || [];
    const sgn = /<|>/.test(W) && !/convert/i.test(W) || /write (<|>|=)/i.test(W), order = /\border\b|shortest to|lightest to|smallest to|longest to/i.test(W), which = /longer|shorter|longest|shortest|heavier|heavi|lighter|taller|greater|greatest|bigger|more money|which is (more|less)|holds more|larger|further|faster|smaller\b|farther/i.test(W + ' ' + Wp);
    const maxN = 12;
    /* compare, order */
    if ((sgn || order || which) && Wq.length >= 2 && !/how much (more|longer|taller|heavier)|how many (?:\w+ )?(?:more|longer|shorter|taller|heavier|lighter|faster|further|farther)|difference|altogether|unit from/i.test(W)) {
      const pairUp = (qs0) => { const u = [...new Set(qs0.flatMap(q => q.u2 ? [q.u, q.u2] : [q.u]))]; if (u.some(x => U[x][2] !== U[u[0]][2])) return null; u.sort((x, y) => U[y][3] - U[x][3]); if (u.length < 2) return null; const big = u[0], sm = u[u.length - 1], r = U[big][3] / U[sm][3], v = qs0.map(q => inU(q, sm)), n = Math.ceil(Math.max(...v) / r - 1e-9); const k = bigU(n); if (!k || !isI(r)) return null; return { big, sm, r, n: Math.ceil(n / k) * k, u: k, v, t: qs0.map(qs) }; };
      const sy = (An.match(/[<>=]/g) || []);
      const tfs = tf && Wq.length === 2 && (/[<>]/.exec(W) || [])[0], numA = g => A.length > 0 && A.every(a => g.v.some(x => near(x, a)));
      if (sgn && !order && Wq.length === 2) { const g = pairUp(Wq); if (g) { const s = near(g.v[0], g.v[1]) ? '=' : g.v[0] > g.v[1] ? '>' : '<'; if (tfs ? (aT || aF) && (tfs === s) === aT : !tf && (sy.includes(s) || !sy.length && numA(g))) { const [T, B] = lines(g.big, g.sm, g.n, g.u); return mk('cmp', Object.assign(g, { s, tf: tfs ? (aT ? 'True' : 'False') : '', q: Wq.map(x => ({ u: x.u, v: x.v, u2: x.u2, v2: x.v2 })) }), T, B, []); } } return null; }
      if (sgn && !order && Wq.length === 4) { const g = [pairUp(Wq.slice(0, 2)), pairUp(Wq.slice(2))], s = g.map(x => x && (near(x.v[0], x.v[1]) ? '=' : x.v[0] > x.v[1] ? '>' : '<')); if (g[0] && g[1] && sy.length >= 2 && s[0] === sy[0] && s[1] === sy[sy.length > 2 && /=/.test(sy[1]) ? sy.length - 1 : 1]) { const [T, B] = lines(g[0].big, g[0].sm, g[0].n, g[0].u); return mk('cmp2', { g: g.map((x, i) => Object.assign(x, { s: s[i] })) }, T, B, []); } return null; }
      if (sgn) return null;
      const Wl = order && Wq.some(q => q.v2 != null) && Aq.length === Wq.length + Wq.filter(q => q.v2 != null).length && !Aq.some(q => q.v2 != null) ? Wq.flatMap(q => q.v2 != null ? [{ u: q.u, v: q.v }, { u: q.u2, v: q.v2 }] : [q]) : Wq, uq = []; Wl.forEach(q => { if (!uq.some(x => qs(x) === qs(q))) uq.push(q); }); if (uq.length < 2 || uq.length > 4) return null; const g = pairUp(uq); if (!g) return null; const [T, B] = lines(g.big, g.sm, g.n, g.u), ix = g.v.map((_, i) => i).sort((x, y) => g.v[x] - g.v[y]);
      if (order && uq.length === Wq.length && lets.every(Boolean) && aL.length === uq.length) { const sq = l => l.every((i, k) => lets[i] === aL[k]), up = sq(ix), dn = !up && sq(ix.slice().reverse()); if (!up && !dn || new Set(g.v).size !== g.v.length) return null; return mk('cmp', Object.assign(g, { ord: dn ? ix.slice().reverse() : ix, dn, nm: lets, q: uq.map(x => ({ u: x.u, v: x.v, u2: x.u2, v2: x.v2 })) }), T, B, []); }
      // a claim: 59 seconds is longer than 1 minute
      if (tf && uq.length === 2 && !/<|>/.test(Wp)) { const m = /\b(?:is|are) (longer|shorter|heavier|lighter|greater|more|less|taller|smaller|bigger) than\b/i.exec(Wp); if (!m || !aT && !aF || near(g.v[0], g.v[1]) || !(Wq[0].e <= m.index + 1 && Wq[1].i > m.index)) return null; const gr = /longer|heavier|greater|more|taller|bigger/i.test(m[1]), ok = gr === g.v[0] > g.v[1]; if (ok !== aT) return null; const w = g.v[0] > g.v[1] ? 0 : 1; return mk('cmp', Object.assign(g, { win: gr ? w : 1 - w, wd: m[1].toLowerCase(), tf: (/^\W*(true|false|yes|no)/i.exec(An) || ['', aT ? 'True' : 'False'])[1], q: uq.map(x => ({ u: x.u, v: x.v, u2: x.u2, v2: x.v2 })) }), T, B, []); }
      if (order || uq.length > 2 && /order/i.test(W)) { const ps = ix.map(i => { const k = An.replace(/,(?!\d{3})/g, ' ').indexOf(uq[i].u === 'QR' ? 'QR ' + nfmt(uq[i].v) : nfmt(uq[i].v)); return k; }); const sq = Aq.map(x => inU(x, g.sm)).filter((x, i, l) => !i || !near(x, l[i - 1])), sv = ix.map(i => g.v[i]), eqL = l => l.length === sq.length && l.every((x, i) => near(x, sq[i])); const up = eqL(sv) || !eqL(sv.slice().reverse()) && ps.every((x, i) => !i || x > ps[i - 1]), dn = !up && (eqL(sv.slice().reverse()) || ps.every((x, i) => !i || x < ps[i - 1])); if (!up && !dn) return null;
        return mk('cmp', Object.assign(g, { ord: dn ? ix.slice().reverse() : ix, dn, q: uq.map(x => ({ u: x.u, v: x.v, u2: x.u2, v2: x.v2 })) }), T, B, []); }
      const least = /shorter|shortest|lighter|lightest|smaller|less|faster/i.test(W), eq = uq.length === 2 && near(g.v[0], g.v[1]), w = least ? ix[0] : ix[ix.length - 1]; if (eq ? !/same|equal|both/i.test(An) : !(new RegExp('^\\W*(?:[a-d]\\)\\s*)?(?:The )?(?:' + (uq[w].u === 'QR' ? 'QR ' : '') + nfmt(uq[w].v).replace('.', '\\.') + ')\\b')).test(An) && !(Aq.length >= 2 && sy.length === 1 && near(inU(Aq[sy[0] === '<' ? Aq.length - 1 : Aq.length - 2], g.sm) || -1, g.v[w])) && !(Aq.length === 1 && near(inU(Aq[0], g.sm) || -1, g.v[w])) && !(uq.length === 2 && (numA(g) || A.length === 2 && near(A[0], g.v[uq[0].u === g.sm ? 1 : 0]) && near(A[1], uq[w].v) || An.includes(qs(uq[w]) + ' is')) && !/^\W*(false|no)\b/i.test(An) && /\b(taller|longer|heavier|greater|more|bigger|shorter|lighter)\b/i.test(An))) return null;
      if (tf && !eq || new RegExp('(?:' + uq.filter((_, i) => i !== w).map(qs).join('|') + ') is (?:longer|greater|heavier|taller|more)').test(An) && !least) return null; const wd = (/(longe[rs]t?|shorte[rs]t?|heavie[rs]t?|lighte[rs]t?|taller|greate[rs]t?|bigger|larger|smaller|more|less|faster)/i.exec(W) || [])[1] || 'greater'; return mk('cmp', Object.assign(g, { win: eq ? -1 : w, wd: wd.toLowerCase(), q: uq.map(x => ({ u: x.u, v: x.v, u2: x.u2, v2: x.v2 })) }), T, B, []);
    }
    /* change one unit to the other */
    const conv = (q, u) => {          // one amount to a unit (more than 12: jumps of 5, 10, 20 ...)
      const u0 = u; if (q.u === u) return null; const g = U[q.u][2] === U[u][2]; if (!g) return null; const qb = U[q.u][3] > U[u][3];
      if (qb) { const r = R9(U[q.u][3] / U[u][3]); const k = bigU(q.v); if (!isI(r) || !k || k > 1 && q.v2 != null) return null; if (q.v2 != null) { if (q.u2 !== u0 || !isI(q.v)) return null; return { t: 'mix', big: q.u, sm: u0, r, v: q.v, x: q.v2, w: R9(q.v * r + q.v2), n: Math.ceil(q.v + q.v2 / r - 1e-9), a: R9(q.v * r + q.v2) }; } return { t: 'conv', big: q.u, sm: u0, r, v: q.v, w: R9(q.v * r), n: Math.ceil(q.v / k - 1e-9) * k, a: R9(q.v * r), f: 1, u: k }; }
      if (q.v2 != null) return null; const r = R9(U[u][3] / U[q.u][3]), v = R9(q.v / r); const k = bigU(v); if (!isI(r) || !k || v < 0.05) return null; return { t: 'conv', big: u, sm: q.u, r, v, w: q.v, n: Math.max(1, Math.ceil(v / k - 1e-9) * k), a: v, f: 0, u: k };
    };
    const back2 = (q, u) => { if (q.v2 != null || U[u][2] !== U[q.u][2] || U[u][3] <= U[q.u][3]) return null; const r = R9(U[u][3] / U[q.u][3]), v = Math.floor(q.v / r + 1e-9), x = R9(q.v - v * r); if (!isI(r) || !(x > 0) || v < 1 || v > maxN) return null; return { t: 'back', big: u, sm: q.u, r, v, x, w: q.v, n: v + 1 }; };
    const setC = (L, o) => { const c = L[0], [T, B] = lines(c.big, c.sm, c.n, c.u), pr = c.t === 'conv' ? [[c.f ? c.v : '?', c.f ? '?' : c.w]] : c.t === 'mix' ? [[c.v, R9(c.v * c.r)]] : [[c.v, R9(c.v * c.r)]]; if (c.v !== 1 && c.t === 'conv' && !(c.v === c.u)) pr.unshift([c.u || 1, R9(c.r * (c.u || 1))]); if (c.t === 'conv' && c.v === 1) { /* 1 m = ? */ } return mk(L.length > 1 ? 'many' : c.t, Object.assign({ L, answers: c.t === 'conv' ? [c.a] : [] }, o), T, B, pr); };
    const calc = /estimate|perimeter|how many \w+ (?:longer|shorter|taller|heavier|lighter)|altogether|in all|total|\bleft\b|how much (?:more|longer|taller|does|money|do|is it)|difference|cuts? off|each\b.*\bbox|every day|a day|per |costs?\b|walks|run(s)? /i.test(W) || new RegExp(`(?:${NN})\\s*(?:${UALL})\\s*[+−]\\s*(?:QR|\\d)|QR\\s*\\d+[^+−]{0,12}[+−]\\s*(?:QR|\\d)|[+−] (?:□|\\d+) ?=`).test(W);
    /* add and take away with two units: every amount on the small line */
    if (Wq.length >= 2 && Wq.length <= 6 && !/estimate|perimeter|each|times|pages|true|fact|every/i.test(W) && !order) {
      let q = Wq.slice(); const u = [...new Set(q.flatMap(x => x.u2 ? [x.u, x.u2] : [x.u]).concat(Aq.flatMap(x => x.u2 ? [x.u, x.u2] : [x.u])))], G = u.length && u.every(x => U[x][2] === U[u[0]][2]); u.sort((x, y) => U[y][3] - U[x][3]);
      if (G && u.length === 2 && (calc || /\badd\b|subtract|count the money|write the amount|\bfind the total|note.*coin|coin.*coin|how much money|longer than|shorter than/i.test(W) || /QR 1\b.*\d+ dh/.test(W) && !/=/.test(W) && Wq.length >= 3)) {
        const [big, sm] = u, r = U[big][3] / U[sm][3]; let v = q.map(x => inU(x, sm)), sum = R9(v.reduce((a, b) => a + b, 0)), dif = R9(v[0] - v.slice(1).reduce((a, b) => a + b, 0)); const sayT = (t, neg) => { const b = Math.floor(t / r + 1e-9), x = R9(t - b * r); return Aq.some(y => near(inU(y, sm), t) && y.v2 != null) || big === 'QR' && x > 0 && hit(x) && (hit(b) || b > 0 && !neg && A.length === 1) ? { s: two(b, big, x, sm) } : Aq.some(y => near(inU(y, sm), t) && y.u === sm) || hit(t) ? { s: qty(t, sm) } : Aq.some(y => near(inU(y, sm), t)) || hit(R9(t / r)) ? { s: qty(R9(t / r), big) } : null; };
        const uqq = q.filter((x, i) => q.findIndex(z => qs(z) === qs(x)) === i); if (uqq.length > 1 && uqq.length < q.length && !sayT(sum, 0) && !sayT(dif, 1)) { q = uqq; v = q.map(x => inU(x, sm)); sum = R9(v.reduce((a, b) => a + b, 0)); dif = R9(v[0] - v.slice(1).reduce((a, b) => a + b, 0)); }
        for (const [tt, neg] of [[sum, 0], [dif, 1]]) { if (neg && !/−|left|cut|subtract|difference|less|how (?:much|many) (?:\w+ )?(longer|more|taller|heavier)|shorter|gives|spends|change|uses|eats|drinks/i.test(W) || !neg && /−|\bleft\b|cuts? off|subtract|difference/i.test(W)) continue; const s = tt > 0 && sayT(tt, neg); if (!s) continue; const la = Aq[Aq.length - 1]; if (la && !near(inU(la, sm) || -1, tt) && !(Aq.length === 1 && la.u2 == null && hit(tt)) && !Aq.some(x => near(inU(x, sm), tt))) continue;
          const mx = neg ? v[0] : tt, n0 = Math.ceil(mx / r - 1e-9), k = bigU(n0), n = Math.ceil(n0 / k) * k; if (!k || n < 1 || !isI(r)) continue; if (tf) continue; const [T, B] = lines(big, sm, n, k); return mk('add', { big, sm, r, n, u: k, v, t: q.map(qs), neg, tot: tt, as: s.s }, T, B, []); }
      }
    }
    /* ratio and scale: the pair we know, then the pair we look for */
    { const cr = Object.keys(CROSS).find(k => k.split('|').every(u => us.includes(u))), P0 = S.pairs.map((p, i) => ({ t: pv(S, p, 0), b: pv(S, p, 1), q: p.tq || p.bq, tq: p.tq, i })).filter(p => fin(num(p.t)) && fin(num(p.b)));
      const rat = (p, q, list, T, B, ap) => { // list: [value, side given] ; ratio p : q
        const o = list.map(([v, sd]) => ({ t: R9(sd ? v * p / q : v), b: R9(sd ? v : v * q / p), sd })); if (o.some(x => !(x.t > 0))) return null; const mx = Math.max(p, ...o.map(x => x.t)), k = o[o.length - 1]; if (o.some(x => !hit(x.sd ? x.t : x.b)) || o.length === 1 && near(k.t, p)) return null;
        const gcd = (a, b) => b < 1e-6 ? a : gcd(b, R9(a % b)); let g = p; o.forEach(x => { g = gcd(Math.max(g, x.t), Math.min(g, x.t)); }); if (mx / g > maxN && o.length === 1 && near(g, p)) g = R9(p * ([2, 4, 5, 10, 20].find(m => mx / (p * m) <= maxN && isI(mx / (p * m))) || 1)); if (g < 0.4 || mx / g > maxN || !isI(p / g) && !isI(g / p)) return null; const st = g;
        return mk('ratio', { p, q, g, gq: R9(q * g / p), o, ap, answers: o.map(x => x.sd ? x.t : x.b), T, B }, { from: 0, to: mx, step: st, label: T }, { from: 0, to: R9(mx * q / p), step: R9(st * q / p), label: B }, (o.some(x => near(x.t, p)) ? [] : [[p, q]]).concat(o.map(x => x.sd ? ['?', x.b] : [x.t, '?']))); };
      if (cr && (!tf || /≈|=/.test(W) && aF) && !which) { const [x, y] = cr.split('|'), gv = new RegExp(`(${NN})\\s*(?:${UA.find(z => z[0] === x)[1]})\\s*[≈=]\\s*(${NN})\\s*(?:${UA.find(z => z[0] === y)[1]})\\b`).exec(W), [p, q] = gv && !tf ? [+gv[1], +gv[2]] : CROSS[cr], l = []; Wq.forEach(z => { if (z.u === x && !(gv && !tf && z.v === p) && hit(R9(z.v * q / p))) l.push([z.v, 0]); if (z.u === y && !(gv && !tf && z.v === q) && hit(R9(z.v * p / q))) l.push([z.v, 1]); });
        for (let i = l.length - 1; i > 0; i--) if (l.findIndex(z => near(z[0], l[i][0]) && z[1] === l[i][1]) < i) l.splice(i, 1);
        if (l.length && l.length <= 3 && l.every(z => z[1] === l[0][1]) && !(calc && A.length > 1)) { const c = rat(p, q, l, short(x), short(y), 1); if (c) { if (tf) c._p.tf = 'False'; return c; } } if (l.length || tf) return null; }
      if (S.top.lab === 'first') return null; const nk = !(L0.a && L0.b && U[L0.a][2] === U[L0.b][2] && U[L0.a][2] !== 'x'); if (nk && !tf && !/how many more|more than|left|cuts/i.test(W)) { const kn = P0.find(p => !p.q && p.t > 0 && NL.numsOf(W).some(x => near(x, p.t)) && NL.numsOf(W).some(x => near(x, p.b))) || P0.find(p => !p.q && p.t > 0), wn = NL.numsOf(W).concat(/for every 1|each square|1 square|represents/i.test(W) ? [1] : []), um = /in (grams|milliliters|meters|centimeters|millimeters)\b/i.exec(W), uq1 = um && Wq.length === 1 && Wq[0].v2 == null && unitOf(um[1].toLowerCase()) && U[unitOf(um[1].toLowerCase())][2] === U[Wq[0].u][2] ? { t: qs(Wq[0]), v: inU(Wq[0], unitOf(um[1].toLowerCase())), u: unitOf(um[1].toLowerCase()) } : null; if (uq1) wn.push(uq1.v);
        let p = kn ? num(kn.t) : 0, q = kn ? num(kn.b) : 0; const each = /(?:each|1) (?:square|cm|step|bag|box|interval)[^\d]{0,24}(\d+(?:\.\d+)?)/i.exec(W); if (!kn && each) { p = 1; q = +each[1]; } if (!kn && !each) { p = S.top.st; q = S.bot.st; if (!wn.some(x => near(x, p)) || !wn.some(x => near(x, q))) p = 0; }
        if (p > 0 && q > 0) { const l = []; P0.forEach(z => { if (kn && z.i === kn.i) return; if (z.q && !z.tq && hit(num(z.b)) || !z.q && hit(num(z.b)) && wn.some(x => near(x, z.t))) l.push([num(z.t), 0]); else if (z.q && z.tq && hit(num(z.t)) || !z.q && hit(num(z.t)) && wn.some(x => near(x, z.b))) l.push([num(z.b), 1]); });
          if (!l.length) wn.forEach(x => { if (l.length < 1 && x !== p && x !== q) { if (hit(R9(x * q / p)) && x <= S.top.b + 1e-9) l.push([x, 0]); else if (hit(R9(x * p / q)) && x <= S.bot.b + 1e-9) l.push([x, 1]); } });
          const ok = /double number line|table/i.test(W) || wn.some(x => near(x, p)) && wn.some(x => near(x, q)) || p === 1; const cov = v => l.some(([z, sd]) => near(v, sd ? z * p / q : z * q / p)) || wn.some(x => near(x, v)) || near(v, q / p) || l.some(([z, sd]) => near(v, sd ? q / z : p / z) || near(v, sd ? z / q : z / p)); if (l.length && ok && l.length <= 4 && A.every(cov) && l.some(([z, sd]) => near(A[A.length - 1], sd ? z * p / q : z * q / p) || A.length > 1)) { const c = rat(p, q, l, S.top.lab, S.bot.lab, 0); if (c) { if (uq1) c._p.pre = `${uq1.t} = ${qty(uq1.v, uq1.u)}. `; return c; } } }
        if (!L0.a || !L0.b) return null; } }
    /* a double number line or a table to fill in: the answers sit on the small line */
    if (/complete|fill in/i.test(W) && /table|number line/i.test(W) && !Wq.length && L0.a && L0.b && U[L0.a][2] === U[L0.b][2] && U[L0.a][3] > U[L0.b][3] && A.length <= 5) {
      const r = R9(U[L0.a][3] / U[L0.b][3]), l = (Aq.length && Aq.every(q => U[q.u]) && Aq.some(q => q.u === L0.b) ? Aq.filter(q => q.u === L0.b).map(q => q.v) : A).filter((a, i, z) => !near(a, r) && z.findIndex(x => near(x, a)) === i); if (isI(r) && l.length && l.length <= 4 && l.every(a => isI(a / r) && a / r > 1 && a / r <= maxN)) { const o = l.map(a => ({ t: R9(a / r), b: a, sd: 0 })).sort((a, b) => a.t - b.t), mx = o[o.length - 1].t; return mk('ratio', { p: 1, q: r, g: 1, gq: r, o, ap: 0, fill: 1, answers: o.map(x => x.b), T: short(L0.a), B: short(L0.b) }, { from: 0, to: mx, step: 1, label: short(L0.a) }, { from: 0, to: R9(mx * r), step: r, label: short(L0.b) }, [[1, r]].concat(o.map(x => [x.t, '?']))); } }
    if (calc && !/convert|□|=/i.test(W)) return null;
    // a claim: 5 m = 50 cm. True or false?
    if (tf) { const m = [...W.matchAll(new RegExp(`(QR\\s*(?:${NN})(?: and \\d+ dh)?|(?:${NN})\\s*(?:${UALL})(?: (?:and )?\\d+ (?:${UALL}))?)\\s*(?:=|is|are|≈|is the same as)\\s*(QR\\s*(?:${NN})(?: and \\d+ dh)?|(?:${NN})\\s*(?:${UALL}))(?![a-zA-Z])`, 'g'))]; if (m.length !== 1 || !aT && !aF) return null; let a = amounts(m[0][1])[0], b = amounts(m[0][2])[0]; if (!a || !b || U[a.u][2] !== U[b.u][2] || U[a.u][2] === 'x' || a.u === b.u) return null; if (U[a.u][3] < U[b.u][3]) [a, b] = [b, a]; const c = conv(a, b.u), sm = b.u; if (!c || c.u > 1 || !isI(c.v)) return null; const tr = near(c.a, inU(b, sm)); if (tr !== aT) return null; const o = setC([c], { tf: tr ? 'True' : 'False', cl: qs(b), claim: m[0][0] }); return o; }
    if (/how long|how many more|longest|difference|cheapest|start|finish|best unit|each day|draw .*rectangle|perimeter|\bor\b.*\?$/i.test(W) && !/convert|=|□/i.test(W)) return null;
    { const L = [], seen = new Set(), add = c => { const k = c && `${c.t}${c.big}${c.sm}${c.v}${c.x || ''}`; if (c && !seen.has(k)) { seen.add(k); L.push(c); } };
      Wq.forEach(q => { for (const u of us) { if (q.v2 == null) { const b = back2(q, u); if (b && (Aq.some(y => y.v2 != null && y.v === b.v && y.v2 === b.x && y.u === b.big) || hit(b.v) && hit(b.x) && !hit(b.v + b.x / b.r) && new RegExp(`${UA.find(z => z[0] === u)[1]}`).test(W))) { add(b); break; } } const c = conv(q, u); if (c && hit(c.a) && (Aq.some(y => y.u === u && y.v2 == null && near(y.v, c.a)) || !Aq.some(y => near(y.v, c.a)))) { add(c); break; } } });
      // a table: the other answers of the same two units
      if (L.length && /table/i.test(W)) { const c0 = L[0]; A.forEach(a => { if (L.length < 4 && !L.some(c => near(c.a, a) || near(c.v, a) || near(c.w, a)) && c0.t === 'conv') { if (c0.f && isI(a / c0.r) && a / c0.r <= maxN) add(conv({ u: c0.big, v: a / c0.r }, c0.sm)); } }); }
      // a picture: the length is in the set-up (its pair), the answer says it
      if (!L.length && !Wq.length && S.pairs.length && L0.a && L0.b && U[L0.a][2] === U[L0.b][2] && U[L0.a][3] > U[L0.b][3] && !/\bA\b.*\bB\b|draw|best|circle/i.test(W)) { const p = S.pairs.find(z => z.t > 0 && (hit(z.b) || hit(z.t) || Aq.some(y => y.v2 != null && near(inU(y, L0.b), z.b)) || A.length === 2 && near(A[0] * U[L0.a][3] / U[L0.b][3] + A[1], z.b))); if (p && !p.ts) { const r = U[L0.a][3] / U[L0.b][3], v = Math.floor(p.t + 1e-9), x = R9(p.b - v * r), mm = x > 0 && (Aq.some(y => y.v2 != null) || A.length === 2 && hit(v) && hit(x)); if (near(p.t * r, p.b) && p.t <= maxN) { if (mm) L.push({ t: 'back', big: L0.a, sm: L0.b, r, v, x, w: p.b, n: v + 1, pic: 1 }); else L.push({ t: 'conv', big: L0.a, sm: L0.b, r, v: R9(p.t), w: p.b, n: Math.ceil(p.t - 1e-9), a: hit(p.b) ? p.b : R9(p.t), f: hit(p.b) ? 1 : 0, pic: 1 }); } } }
      if (!L.length && !Wq.length && !S.pairs.length && /^\W*convert \w+ to \w+/i.test(W) && L0.a && L0.b && U[L0.a][2] === U[L0.b][2] && U[L0.a][3] > U[L0.b][3] && A.length === 1) { const c = near(A[0], S.bot.b) ? conv({ u: L0.a, v: S.top.b }, L0.b) : near(A[0], S.top.b) ? conv({ u: L0.b, v: S.bot.b }, L0.a) : null, w = /convert (\w+) to (\w+)/i.exec(W); if (c && unitOf(w[1]) === (near(A[0], S.bot.b) ? L0.a : L0.b)) L.push(c); }
      for (let i = L.length - 1; i > 0; i--) if (L.slice(0, i).some(z => z.t !== 'conv' && L[i].t !== 'conv' && z.big === L[i].big && near(z.w, L[i].w))) L.splice(i, 1);
      if (L.some(z => z.t === 'mix')) L.sort((a, b) => (a.t === 'mix') - (b.t === 'mix')); else if (/table/i.test(W) && L.every(z => z.f && z.big === L[0].big)) L.sort((a, b) => a.v - b.v);
      if (/circle all/i.test(W) && L.length > 1) L.length = 1;
      if (!L.length || L.length > 4) return null; const kn = NL.numsOf(W), okA = v => L.some(c => near(v, c.a) || near(v, c.v) || near(v, c.w) || near(v, c.x) || near(v, c.r) || near(v, R9(c.v * c.r))) || kn.some(x => near(x, v)) || L.some(c => c.pic && v === 1); if (!A.every(okA) && !/table/i.test(W)) return null;
      const lst = A[A.length - 1]; if (L.length === 1 && A.length > 1 && !(near(lst, L[0].a) || near(lst, L[0].x) || near(lst, L[0].w) || near(lst, L[0].r) || near(A[0], L[0].a) || near(lst, L[0].v))) return null;
      return setC(L, {}); }
  }
  /* Try it: the first step with jumps on one line is the student's: a tap on the line = the next jump. Then the other line. */
  function jumpOf(rows, i) {
    const V = rows[i].V, P = i ? rows[i - 1].V : null; if (!P || i === rows.length - 1) return undefined;
    const nw = V.J.slice(P.J.length), n = nw.length; if (n < 2 || n > 10 || nw.some((j, k) => j.sd !== nw[0].sd || k && j.a !== nw[k - 1].b) || P.J.some((j, k) => j.a !== V.J[k].a || j.b !== V.J[k].b || j.sd !== V.J[k].sd)) return undefined;
    if (rows.slice(0, i).some((r, k) => jumpOf(rows, k))) return undefined;
    const say = rows[i].say.replace(/<span class="dm-\w+">([^<]*)<\/span>/g, '$1'); if (/\bThat is\b/.test(say) || !/^Jump|^Then jump|^Now jump/.test(say)) return undefined;
    return { move: true, ask: `${say.replace(/^(Jump [^.]*? at a time)\.$/, (m, a) => `${a}. Go to ${nfmt(nw[0].sd ? nw[n - 1].b * V.B.to / V.T.to : nw[n - 1].b)}.`)} Tap the ${nw[0].sd ? 'bottom' : 'top'} line.`, start: S => { S.T = { m: 'jump', n: 0, to: n, J: nw, J0: P.J, sd: nw[0].sd, P: V.P }; },
      check: S => S.T.n === n ? true : S.T.n ? `You made ${S.T.n} jump${S.T.n === 1 ? '' : 's'}. You are not there yet.` : `Tap the ${nw[0].sd ? 'bottom' : 'top'} line to jump.` };
  }
  // a middle step whose numbers were all said before has nothing to work out: read it
  const again = (rows, i) => { const nm = h => h.replace(/<[^>]+>/g, ' ').match(/\d[\d,.]*\d|\d/g) || [], b = nm(rows.slice(0, i).map(r => r.say).join(' ')); return i > 0 && i < rows.length - 1 && nm(rows[i].say).every(x => b.includes(x)); };
  function drawJump(ctx) {
    const s = ctx.s, T = s.T, p0 = s.pl; s.pl = Object.assign({}, p0, { J: T.J0.concat(T.J.slice(0, T.n)) }); const T1 = s.T; try { drawPl(ctx, 1); } finally { s.pl = p0; s.T = T1; }
    const svg = ctx.svg(), H = ctx._g.H, r = ctx.room(), k = Math.max(W / Math.max(60, r.w), H / Math.max(60, r.h)), L = s.top, X = t => 170 + (t - L.a) / (L.b - L.a) * 780, y = T.sd ? ctx._g.BY : ctx._g.TY, H2 = Math.max(H, H - 78 + 60 * k); let g = '';
    if (T.n < T.to) { const j = T.J[T.n], x1 = X(j.a), x2 = X(j.b), y0 = T.sd ? y + 10 : y - 88; g += `<g data-hand="jump" role="button" tabindex="0" aria-label="Make 1 jump" style="cursor:pointer;outline:none;touch-action:manipulation"><rect x="150" y="${y - Math.max(90, 24 * k)}" width="820" height="${Math.max(180, 48 * k)}" fill="transparent"/><rect x="${Math.min(x1, x2) + 3}" y="${y0}" width="${Math.abs(x2 - x1) - 6}" height="78" rx="12" fill="rgba(24,87,184,.12)" stroke="#1857b8" stroke-width="5" stroke-dasharray="11 8"/></g>`; }
    if (T.n) g += window.AwsajArr.backBtn(30 * k, H2 - 30 * k, k);
    svg.setAttribute('viewBox', `0 0 ${W} ${H2}`); size(ctx, W, H2); svg.setAttribute('data-try', 'jump'); svg.insertAdjacentHTML('beforeend', g); window.AwsajArr.touch(ctx, h => ctx.act(() => { const t = ctx.s.T; if (h === 'jump') t.n++; else t.n--; }));
  }
  function demo(ctx) {
    const D = ctx.loaded && ctx.loaded._p; if (!D) return null; const y = t => `<span class="dm-y">${esc(t)}</span>`, o_ = t => `<span class="dm-o">${esc(t)}</span>`, g_ = t => `<span class="dm-g">${esc(t)}</span>`, a_ = t => `<span class="dm-a">${esc(t)}</span>`, b_ = t => `<b>${esc(t)}</b>`, N = nfmt;
    const rows = [], add = (say, V) => rows.push({ say, V }), end = (say, why, echo, V) => rows.push({ say: say + TK.EQ.end(why, echo), V }); let eq = null, hint = '';
    const LN = (c) => ({ T: { from: 0, to: c.n, step: c.u || 1, label: short(c.big) }, B: { from: 0, to: R9(c.n * c.r), step: R9(c.r * (c.u || 1)), label: short(c.sm) } });
    const EQ2 = (l, r) => done => TK.EQ.g(l) + '<span class="eq-op">=</span>' + TK.EQ.a(r, done);
    // the jumps of 1 big unit up to v (the last one a part when v is not whole)
    const jl = x => { const w = Math.round(x), y = Math.abs(x - w) < 1e-3 ? w : R9(x), l = N(y); return /\.\d{4}/.test(l) ? '' : '+' + l; }; // 23 seconds is 0.3833... minutes: no size on that jump
    const hops = (v, r, sd, lab, c, u = 1) => { const J = []; for (let i = 0; i < v - 1e-9; i += u) { const b = Math.min(i + u, v); J.push({ a: i, b: R9(b), sd, lab: lab ? jl((b - i) * r) : '', c: c || (sd ? GR : OR) }); } return J; };
    const one = c => `${y(qty(1, c.big))} = ${y(qty(c.r, c.sm))}.`, less = c => `${qty(1, c.sm)} is smaller than ${qty(1, c.big)}. So we need more ${nm(c.sm, 2)}.`, more = c => `${qty(1, c.big)} is bigger than ${qty(1, c.sm)}. So we need fewer ${nm(c.big, 2)}.`;
    const tell1 = c => { // one change, step by step
      const ln = LN(c), u = c.u || 1, ru = R9(c.r * u), P1 = { t: u, b: ru }, pn = isI(c.v / u) ? '' : 1, k = Math.floor(c.v / u + 1e-9) * u, up = { t: c.v, b: c.w };
      const q = c.f ? Object.assign({ bq: 1 }, up) : Object.assign({ tq: 1 }, up), res = c.f ? qty(c.w, c.sm) : qty(c.v, c.big), giv = c.f ? qty(c.v, c.big) : qty(c.w, c.sm), known = c.v === u ? [] : [P1];
      const V = (J, w) => Object.assign({ P: known.concat(w ? [Object.assign({ w: 1 }, q)] : [q]), J }, ln);
      if (c.v === 1) { const f = c.f, gl = f ? 'top' : 'bottom'; add(c.pic ? `The length ends at ${y(giv)}.` : `Find ${y(giv)} on the ${gl} line.`, V(hops(1, f ? 1 : c.r, f ? 0 : 1, 1))); add(`Look at the ${f ? 'bottom' : 'top'} line. The jump is the same size.`, V(hops(1, 1, 0, 1).slice(0, f ? 1 : 1).map(j => Object.assign(j, f ? {} : { lab: '' })).concat(hops(1, c.r, 1, !f)))); end(`${esc(giv)} = ${a_(res)}.`, `The two lines show the same ${({ len: 'length', mass: 'mass', cap: 'amount', time: 'time', yr: 'time', qr: 'amount of money', il: 'length', im: 'weight', ic: 'amount' })[U[c.big][2]]}.`, `${esc(giv)} is ${b_(res)}.`, V(hops(1, 1, 0, 1).concat(hops(1, c.r, 1, 1)), 1)); return [giv, res]; }
      const one2 = u > 1 ? ` So ${esc(qty(u, c.big))} = ${esc(qty(ru, c.sm))}.` : ''; add((c.pic ? `The length ends at ${y(giv)}. ${one(c)}` : one(c)) + one2, V([]));
      if (c.f) { add(`Jump ${o_(qty(u, c.big))} at a time to ${esc(giv)}.` + (pn && k ? ` The last jump is ${o_(qty(R9(c.v - k), c.big))}.` : ''), V(hops(c.v, 1, 0, 1, 0, u))); add(`Each jump is ${g_(qty(ru, c.sm))} on the bottom line.` + (pn ? ` The ${k ? 'last ' : ''}part is ${g_(qty(R9((c.v - k) * c.r), c.sm))}.` : ''), V(hops(c.v, 1, 0, 1, 0, u).concat(hops(c.v, c.r, 1, 1, 0, u))));
        end(`${o_(N(c.v))} × ${g_(N(c.r))} = ${a_(N(c.w))}. So ${esc(giv)} = ${a_(res)}.`, less(c), `1 ${nm(c.big, 1)} is ${esc(qty(c.r, c.sm))}. ${esc(giv)} is ${b_(res)}.`.replace('1 QR', 'QR 1'), V(hops(c.v, 1, 0, 1, 0, u).concat(hops(c.v, c.r, 1, 1, 0, u)), 1)); }
      else { add(`Jump ${g_(qty(ru, c.sm))} at a time to ${esc(giv)}.` + (pn && k ? ` The last jump is ${g_(qty(R9((c.v - k) * c.r), c.sm))}.` : ''), V(hops(c.v, c.r, 1, 1, 0, u))); add(`Each jump is ${o_(qty(u, c.big))} on the top line.` + (pn ? ` The ${k ? 'last ' : ''}part is ${o_(qty(R9(c.v - k), c.big))}.` : ' Count the jumps.'), V(hops(c.v, c.r, 1, 1, 0, u).concat(hops(c.v, 1, 0, 1, 0, u))));
        end(`${esc(N(c.w))} ÷ ${g_(N(c.r))} = ${a_(N(c.v))}. So ${esc(giv)} = ${a_(res)}.`, more(c), `${esc(qty(c.r, c.sm))} is ${esc(qty(1, c.big))}. ${esc(giv)} is ${b_(res)}.`, V(hops(c.v, c.r, 1, 1, 0, u).concat(hops(c.v, 1, 0, 1, 0, u)), 1)); }
      return [giv, res]; };
    if (D.kind === 'conv') {
      const c = D.L[0]; let r = tell1(c); eq = EQ2(r[0], r[1]); hint = 'Say the matching number. Tap the ? to check.';
      if (D.tf) { const z = rows[rows.length - 1], big = D.tf === 'True'; const i = z.say.indexOf('<span class="dm-why'); const add2 = big ? ` It is ${a_('True')}.` : ` It is not ${esc(D.cl)}. It is ${a_('False')}.`; z.say = i > 0 ? z.say.slice(0, i) + add2 + z.say.slice(i) : z.say + add2; }
    } else if (D.kind === 'mix' || D.kind === 'back') {
      const c = D.L[0], ln = LN(c), k = R9(c.v * c.r), J2 = hops(c.v, 1, 0, 1).concat(hops(c.v, c.r, 1, 1)), jx = l => ({ a: c.v, b: R9(c.w / c.r), sd: 1, lab: l, c: BL === l ? BL : '#7b3fb5' }), P1 = { t: 1, b: c.r }, PK = { t: c.v, b: k }, px = c.v === 1 ? [] : [P1];
      if (D.kind === 'mix') { const gv = two(c.v, c.big, c.x, c.sm), rs = qty(c.w, c.sm), q = { b: c.w, t: R9(c.w / c.r), one: 1, bq: 1 }, V = (J, P) => Object.assign({ P, J }, ln);
        add(one(c), V([], [P1, q])); add(`Jump to ${o_(qty(c.v, c.big))}. That is ${g_(qty(k, c.sm))}.`, V(J2, [PK, q])); add(`Then jump ${y(qty(c.x, c.sm))} more.`, V(J2.concat(jx('+' + N(c.x))), [PK, q])); end(`${g_(N(k))} + ${y(N(c.x))} = ${a_(N(c.w))}. So ${esc(gv)} = ${a_(rs)}.`, `We change the ${short(c.big)} first. Then we add the extra ${short(c.sm)}.`, `${esc(qty(c.v, c.big))} is ${esc(qty(k, c.sm))}. Add ${N(c.x)}. ${b_(N(c.w))}.`, V(J2.concat(jx('+' + N(c.x))), [PK, Object.assign({ w: 1 }, q)])); eq = gv.length > 14 ? null : EQ2(gv, rs); hint = `Tap ${N(c.v)} on the top line. Then add ${N(c.x)}.`;
      } else { const gv = qty(c.w, c.sm), rs = two(c.v, c.big, c.x, c.sm), g = { b: c.w, t: R9(c.w / c.r), one: 1, bs: c.pic ? null : null }, V = (J, w) => Object.assign({ P: (J.length > 1 ? [PK] : c.v === 1 ? [P1] : [P1]).concat([Object.assign({}, g, w ? { bt: shq(c), w: 1, bq: 1 } : {})]), J }, ln);
        add(c.pic ? `The end is after ${y(qty(c.v, c.big))}. ${one(c)}` : `Find ${y(gv)}. ${one(c)}`, V([])); add(`Jump ${g_(qty(c.r, c.sm))} at a time. Stop before the end.`.replace('the end', c.pic ? 'the end' : esc(gv)), V(hops(c.v, c.r, 1, 1))); add(`Each jump is ${o_(qty(1, c.big))}. ${c.v === 1 ? '1 jump is' : 'The jumps make'} ${g_(qty(k, c.sm))}.`, V(J2)); end(`${esc(N(c.w))} − ${g_(N(k))} = ${a_(N(c.x))} ${esc(nm(c.sm, c.x))} left. So ${c.pic ? 'the length is' : esc(gv) + ' ='} ${a_(rs)}.`, `The part left is less than ${qty(1, c.big)}.`, `${esc(qty(c.v, c.big))} is ${esc(qty(k, c.sm))}. ${N(c.x)} more. ${b_(rs)}.`, V(J2.concat(jx('+' + N(c.x))), 1)); eq = c.pic || rs.length > 14 ? null : EQ2(gv, rs); hint = `Tap ${N(c.v)} on the top line. How many ${nm(c.sm, 2)} are left?`; }
    } else if (D.kind === 'many') {
      const sc = c => { const ln = LN(c), mx = c.t === 'mix', bk = c.t === 'back', k = R9(c.v * c.r), u = c.u || 1, jj = hops(c.v, 1, 0, 1, 0, u).concat(hops(c.v, c.r, 1, 1, 0, u), mx || bk ? [{ a: c.v, b: R9(c.w / c.r), sd: 1, lab: '+' + N(c.x), c: '#7b3fb5' }] : []), gv = mx ? two(c.v, c.big, c.x, c.sm) : c.f ? qty(c.v, c.big) : qty(c.w, c.sm), rs = mx ? qty(c.w, c.sm) : bk ? two(c.v, c.big, c.x, c.sm) : c.f ? qty(c.w, c.sm) : qty(c.v, c.big);
        const P = w => c.t === 'conv' ? (c.v === u ? [] : [{ t: u, b: R9(c.r * u) }]).concat([Object.assign({ t: c.v, b: c.w }, c.f ? { bq: 1 } : { tq: 1 }, w ? { w } : {})]) : [{ t: c.v, b: k }, Object.assign({ t: R9(c.w / c.r), b: c.w, one: 1 }, mx ? { bq: 1 } : w ? { bt: shq(c), bq: 1 } : {}, w ? { w } : {})]; return { gv, rs, V: (J, w) => Object.assign({ P: P(w), J: J ? jj : [] }, ln) }; };
      const S2 = D.L.map(sc), two1 = D.L.length === 2; D.L.forEach((c, i) => { const s = S2[i], last = i === D.L.length - 1, how = c.t === 'conv' ? (c.f ? `${o_(N(c.v))} × ${g_(N(c.r))}` : `${esc(N(c.w))} ÷ ${g_(N(c.r))}`) : c.t === 'mix' ? `${o_(N(c.v))} × ${g_(N(c.r))} + ${y(N(c.x))}` : `${esc(N(c.w))} is ${N(c.v)} jumps of ${g_(N(c.r))} and ${N(c.x)} more`;
        if (two1 || last) add(`${i ? 'Next: ' : ''}${esc(s.gv)}. ${one(c)}`, s.V(0)); if (last) { if (D.L.length < 4) add(`Jump to ${y(s.gv)}. Each jump is ${g_(qty(R9(c.r * (c.u || 1)), c.sm))}.`, s.V(1)); end(`${how}${c.t === 'back' ? '' : ' = ' + a_(N(c.a))}. ` + S2.map(z => `${esc(z.gv)} = ${a_(z.rs)}`).join('. ') + '.', D.L.every(z => z.f || z.t === 'mix') ? 'Big unit to small unit: we need more. Multiply.' : D.L.every(z => !z.f && z.t === 'conv') ? 'Small unit to big unit: we need fewer. Divide.' : 'Big to small: multiply. Small to big: divide.', `${esc(s.gv)} is ${b_(s.rs)}.`, s.V(1, 1)); }
        else add(`${two1 ? '' : one(c) + ' '}${how}${c.t === 'back' ? '' : ' = ' + N(c.a)}. So ${esc(s.gv)} = ${g_(s.rs)}.`, s.V(1, 2)); }); hint = 'Say the matching number. Tap the ? to check.';
    } else if (D.kind === 'cmp' || D.kind === 'cmp2') {
      const one1 = (c, last, pre) => { const ln = LN(c), q = c.q || [], tops = c.t.map((t, i) => i).filter(i => c.t[i] !== qty(c.v[i], c.sm)), PS = (l, w) => l.map(i => ({ t: R9(c.v[i] / c.r), b: c.v[i], one: 1, g: tops.includes(i), w: w === i ? 1 : 0, bq: w === i ? 1 : 0 })), V = (J, l, w) => Object.assign({ P: l, J }, ln), it = tops.length === 1 ? tops[0] : -1, vt = it >= 0 ? R9(c.v[it] / c.r) : 0, ku = c.u || 1, J = it >= 0 && vt / ku <= 12 ? hops(vt, 1, 0, vt >= 1, 0, ku).concat(hops(vt, c.r, 1, 1, 0, ku)) : [], all = c.v.map((_, i) => i), oth = all.filter(i => !tops.includes(i));
        const ch = tops.map(i => `${esc(c.t[i])} = ${g_(qty(c.v[i], c.sm))}`).join('. ') + '.'; add((pre || '') + `Use the same unit. ${one(c)}`, V([], [{ t: ku, b: R9(c.r * ku) }])); add(tops.length ? `Change to ${esc(short(c.sm))}. ${ch}` : ch, V(J, PS(tops))); if (oth.length && last) add(`Now find ${oth.map(i => y(c.t[i])).join(' and ')} on the same line.`, V(J, PS(all))); return { V, PS, all, J, oth }; };
      if (D.kind === 'cmp') { const c = D, z = one1(c, true), sw = c.s === '>' ? 'more than' : c.s === '<' ? 'less than' : 'the same as', sm = i => qty(c.v[i], c.sm);
        if (c.s) { end(`${esc(sm(0))} is ${sw} ${esc(sm(1))}. So ${esc(c.t[0])} ${a_(c.s)} ${esc(c.t[1])}.${c.tf ? ` It is ${a_(c.tf)}.` : ''}`, c.s === '=' ? 'Both numbers are at the same place on the line.' : 'The number more to the right is greater.', `${esc(c.t[0])} is ${b_(sw)} ${esc(c.t[1])}.`, z.V(z.J, z.PS(z.all))); eq = done => TK.EQ.g(c.t[0]) + TK.EQ.a(c.s, done) + TK.EQ.g(c.t[1]); }
        else if (c.ord) end(c.nm ? `In order: ${c.ord.map(i => `${a_(c.nm[i])} (${esc(c.t[i])})`).join(', ')}.` : `In order: ${c.ord.map(i => a_(c.t[i])).join(', ')}.`, `We ${c.dn ? 'start at the right and go left' : 'go from left to right on the line'}.`, `Same unit first. ${c.dn ? 'Greatest' : 'Least'} is ${b_(c.t[c.ord[0]])}.`, z.V(z.J, z.PS(z.all)));
        else if (c.win < 0) end(`Both are at ${esc(sm(0))}. They are ${a_('the same')}.`, 'Both numbers are at the same place on the line.', `${esc(c.t[0])} is ${b_('the same as')} ${esc(c.t[1])}.`, z.V(z.J, z.PS(z.all)));
        else end(`${a_(c.t[c.win])} is ${esc(c.wd)}.${c.tf ? ` The answer is ${a_(c.tf)}.` : ''}`, `${esc(sm(c.win))} is more to the ${/short|light|less|small|fast/.test(c.wd) ? 'left' : 'right'} on the line.`, `Same unit first. ${b_(c.t[c.win])} is ${esc(c.wd)}.`, z.V(z.J, z.PS(z.all, c.win)));
        hint = 'Change to the same unit. Then compare.';
      } else { const [c, d] = D.g; one1(c, false); { const z = rows[rows.length - 1]; const i = c.v; z.say += ` ${esc(qty(i[0], c.sm))} ${g_(c.s)} ${esc(qty(i[1], c.sm))}.`; z.V.P = z.V.P.concat(c.v.map((v, k) => ({ t: R9(v / c.r), b: v, one: 1, g: 0, k })).filter(x => !z.V.P.some(p => p.b === x.b))); } const z = one1(d, true, 'Next. '); end(`${esc(qty(d.v[0], d.sm))} ${a_(d.s)} ${esc(qty(d.v[1], d.sm))}. So ${esc(c.t[0])} ${a_(c.s)} ${esc(c.t[1])} and ${esc(d.t[0])} ${a_(d.s)} ${esc(d.t[1])}.`, 'We can compare when the units are the same.', `Same unit first. Then compare the numbers.`, z.V(z.J, z.PS(z.all))); hint = 'Change to the same unit. Then compare.'; }
    } else if (D.kind === 'add') {
      const c = D, ln = LN(c), n = c.v.length, sg = c.neg ? '−' : '+', J = []; let p = 0; c.v.forEach((v, i) => { const b = i && c.neg ? p - v : p + v; J.push({ a: R9(p / c.r), b: R9(b / c.r), sd: 1, lab: (i ? sg : '+') + N(v), c: i ? '#7b3fb5' : GR, dn: i && c.neg }); p = b; });
      const q = { t: R9(c.tot / c.r), b: c.tot, one: 1, bq: 1 }, V = (k, w) => Object.assign({ P: [Object.assign({}, q, w ? { w: 1 } : {})].concat(k === 0 ? [{ t: c.u || 1, b: R9(c.r * (c.u || 1)) }].filter(z => z.b !== c.tot) : []), J: J.slice(0, k) }, ln), ch = c.t.map((t, i) => t !== qty(c.v[i], c.sm) ? `${esc(t)} = ${g_(qty(c.v[i], c.sm))}` : '').filter(Boolean), at = qty(c.tot, c.sm);
      add(`Use the same unit. ${one(c)}`, V(0)); add(ch.length ? `${ch.slice(0, 3).join('. ')}. Start with ${g_(qty(c.v[0], c.sm))}.` : `Start with ${g_(qty(c.v[0], c.sm))}.`, V(1)); add(c.neg ? `Jump back ${c.v.slice(1).map(v => y(qty(v, c.sm))).join(' and ')}.` : `Jump on ${c.v.slice(1).map(v => y(qty(v, c.sm))).join(', then ')}.`, V(n)); end(`${c.v.map((v, i) => (i ? ` ${sg} ` : '') + esc(N(v))).join('')} = ${a_(N(c.tot))}.` + (c.as === at ? ` The answer is ${a_(at)}.` : ` ${esc(at)} = ${a_(c.as)}.`), `We can ${c.neg ? 'subtract' : 'add'} when the units are the same.`, `Same unit first. Then ${c.neg ? 'subtract' : 'add'}. ${b_(c.as)}.`, V(n, 1)); hint = `Drag along the bottom line for each jump.`;
    } else if (D.kind === 'ratio') {
      const { p, q, g, gq, o, ap } = D, mx = Math.max(p, ...o.map(x => x.t)), is = ap ? '≈' : '=', ut = v => /^[A-Za-z]$|QR/.test(D.T) && /QR/.test(D.T) ? 'QR ' + cash(v, 'QR') : `${N(v)} ${D.T}`.trim(), ub = v => /^QR/.test(D.B) ? 'QR ' + cash(v, 'QR') : `${N(v)} ${D.B}`.trim(), s1 = t => t.replace(/^1 ((?:\w+ )?\w+?)(es|s)\b/, (m, w, e) => e === 'es' && /(x|ss|sh|ch)$/.test(w) ? '1 ' + w : '1 ' + w + (e === 'es' ? 'e' : '')).replace(/^1 feet/, '1 foot');
      const ln = { T: { from: 0, to: mx, step: g, label: D.T }, B: { from: 0, to: R9(mx * q / p), step: gq, label: D.B } }, kn = o.some(x => near6(x.t, p)) ? [] : [{ t: p, b: q }], mxo = Math.max(...o.map(x => x.t)), n = Math.round(mxo / g), J = (sd, k) => Array.from({ length: k }, (_, i) => ({ a: R9(i * g), b: R9((i + 1) * g), sd, lab: '+' + cash(sd ? gq : g, sd ? D.B : D.T), c: sd ? GR : OR }));
      const V = (j, w, no) => Object.assign({ P: (g < p - 1e-6 && no || no === 2 ? [{ t: g, b: gq }] : []).concat(no === 2 || g > p + 1e-6 && j.length ? [] : kn, o.map(x => Object.assign({ t: x.t, b: x.b }, x.sd ? { tq: 1 } : { bq: 1 }, w ? { w: 1 } : {}))).filter((z, i, l) => l.findIndex(x => near6(x.t, z.t)) === i || z.bq || z.tq), J: j }, ln), L = o[o.length - 1], giv = x => x.sd ? ub(x.b) : ut(x.t), res = x => x.sd ? ut(x.t) : ub(x.b);
      add(`${D.pre ? esc(D.pre) : ''}We know ${y(s1(ut(p)))} ${is} ${y(s1(ub(q)))}.`, V([])); if (g > p + 1e-6) { const k = Math.round(g / p); add(`Multiply both by ${k}: ${o_(ut(g))} ${is} ${g_(ub(gq))}.`, V([], 0, 2)); } const half1 = g < p - 1e-6 && o.length === 1 && n === 1; if (half1) { const k = Math.round(p / g), jj = (sd, l) => J(sd, k).map(z => Object.assign(z, l ? { lab: '' } : {})); add(L.sd ? `Share ${g_(ub(q))} into ${k} equal jumps. Each jump is ${g_(ub(L.b))}.` : `Share ${o_(ut(p))} into ${k} equal jumps. Each jump is ${o_(ut(L.t))}.`, V(jj(L.sd))); add(`Make ${k} equal jumps on the ${L.sd ? 'top' : 'bottom'} line too.`, V(jj(L.sd).concat(jj(L.sd ? 0 : 1, 1)))); end(`${cash(L.sd ? p : q, L.sd ? D.T : D.B)} ÷ ${k} = ${a_(cash(L.sd ? L.t : L.b, L.sd ? D.T : D.B))}. So ${esc(s1(giv(L)))} ${is} ${a_(s1(res(L)))}.` + (D.tf ? ` It is ${a_(D.tf)}.` : ''), `We divide both numbers by ${k}.`, `Divide both by ${k}. ${esc(s1(giv(L)))} is ${b_(s1(res(L)))}.`, V(jj(0).concat(jj(1)), 1)); }
      else { if (g < p - 1e-6) { const k = Math.round(p / g); add(`Divide both by ${k}: ${o_(s1(ut(g)))} ${is} ${g_(s1(ub(gq)))}.`, V(J(0, 1).concat(J(1, 1)), 0, 1)); }
      if (o.length === 1 && L.sd) { add(`Jump ${g_(ub(gq))} at a time to ${esc(giv(L))}.`, V(J(1, n))); add(`Each jump is ${o_(s1(ut(g)))} on the top line.`, V(J(1, n).concat(J(0, n)))); } else { if (near6(g, p)) add(`Jump ${o_(s1(ut(g)))} at a time.`, V(J(0, n))); add(`${g < p - 1e-6 ? `Make ${n} jump${n > 1 ? 's' : ''}. ` : ''}Each jump is ${g_(s1(ub(gq)))} on the bottom line.`, V(J(0, n).concat(J(1, n)))); }
      const F = V(J(0, n).concat(J(1, n)), 1); if (o.length === 1) end((n > 1 ? L.sd && near6(g, 1) ? `${cash(L.b, D.B)} ÷ ${cash(gq, D.B)} = ${a_(N(L.t))}. ` : `${n} × ${cash(L.sd ? g : gq, L.sd ? D.T : D.B)} = ${a_(cash(L.sd ? L.t : L.b, L.sd ? D.T : D.B))}. ` : '') + `So ${esc(s1(giv(L)))} ${is} ${a_(s1(res(L)))}.` + (D.tf ? ` It is ${a_(D.tf)}.` : ''), 'Both lines jump the same number of times.', `${esc(s1(ut(g)))} is ${esc(s1(ub(gq)))}. ${esc(s1(giv(L)))} is ${b_(s1(res(L)))}.`, F); else end(`The missing numbers are ${o.map(x => a_(N(x.sd ? x.t : x.b))).join(', ')}.`, 'Both lines jump the same number of times.', `Jump ${N(g)} on top. Jump ${N(gq)} below.`, F); }
      eq = o.length === 1 ? done => TK.EQ.g(s1(giv(L))) + `<span class="eq-op">${is}</span>` + TK.EQ.a(s1(res(L)), done) : null; hint = 'Say the matching number. Tap the ? to check.';
    } else if (D.kind === 'pct') {
      const { p, n, small } = D, q4 = !small && [25, 50, 75].includes(p), f = x => R9(x * n / 100), QQ = D.qr ? 'QR ' : '', v = x => QQ + N(f(x)), top = small ? 10 : 100, ln = { T: { from: 0, to: top, step: small ? 1 : q4 ? 25 : 10, label: '%' }, B: { from: 0, to: f(top), step: f(small ? 1 : q4 ? 25 : 10), label: D.qr ? 'QR' : (ctx.loaded.bottom || {}).label || '' } };
      const j = (a, b, sd) => ({ a, b, sd, lab: sd ? '+' + N(f(b - a)) : `+${N(b - a)}%`, c: sd ? GR : OR }), jj = (l) => l.map(([a, b]) => j(a, b, 0)).concat(l.map(([a, b]) => j(a, b, 1))), V = (ex, J, w) => Object.assign({ P: [{ t: top, b: f(top) }, Object.assign({ t: p, b: f(p), bq: 1 }, w ? { w: 1 } : {})].concat(ex.filter(x => x !== p && x !== top).map(x => ({ t: x, b: f(x) }))), J }, ln), also = D.asked.length ? D.asked.map(x => `${x}% is ${a_(v(x))}. `).join('') : '', all = D.asked.map(x => x);
      add(small ? `10% of ${N(n)} is ${y(v(10))}.` : `${y('100%')} is all of it: ${y(v(100))}.`, V([], [])); let how, why = 'Percent means out of 100.', ech = '', ls, ex;
      if (p === 50) { add('50% is half of 100%.', V([], [j(0, 50, 0), j(50, 100, 0)])); ls = [[0, 50], [50, 100]]; ex = []; how = `${N(n)} ÷ 2 = ${a_(v(50))}. `; why = '50 is half of 100.'; ech = `50% is half. Half of ${N(n)} is ${b_(v(50))}.`; add(`Cut ${N(n)} in half too.`, V([], [j(0, 50, 0), j(50, 100, 0), Object.assign(j(0, 50, 1), { lab: '' }), Object.assign(j(50, 100, 1), { lab: '' })])); }
      else if (p === 25 || p === 75) { add(`Half is 50%: ${g_(v(50))}.`, V([50], jj([[0, 50]]))); add('Cut each half in half. Each part is 25%.', V([50], [j(0, 25, 0), j(25, 50, 0)].concat(p === 75 ? [j(50, 75, 0)] : []))); ls = [[0, 25], [25, 50]].concat(p === 75 ? [[50, 75]] : []); ex = [50]; how = p === 25 ? `${N(f(50))} ÷ 2 = ${a_(v(25))}. ` : `${N(f(50))} + ${N(f(25))} = ${a_(v(75))}. `; why = p === 25 ? '25 is one fourth of 100.' : '75 is 50 and 25.'; ech = `${p === 25 ? '50%, then half again' : '50% and 25%'}. ${p}% is ${b_(v(p))}.`; }
      else if (p === 99 || p === 90 && false) { add(`Divide by 100. 1% is ${g_(v(1))}.`, V([], [])); add('99% is 1% less than 100%.', V([], [Object.assign(j(100, 99, 1), { lab: '−' + N(f(1)) })])); ls = null; ex = []; how = `${N(n)} − ${N(f(1))} = ${a_(v(99))}. `; why = '99 is 1 less than 100.'; ech = `100% take away 1%. 99% is ${b_(v(99))}.`; }
      else if (small && p === 10) return null;
      else if (small) { add(`Divide by 10 again. 1% is ${g_(v(1))}.`, V(p === 1 ? [] : [1], p === 1 ? [j(0, 1, 0)] : jj([[0, 1]]))); if (p === 1) { rows.pop(); add('1% is 10% shared into 10 equal parts.', V([], [j(0, 1, 0)])); } ls = Array.from({ length: p }, (_, i) => [i, i + 1]); ex = p === 1 ? [] : [1]; if (p === 5) { rows.pop(); add('5% is half of 10%.', V([], [j(0, 5, 0), j(5, 10, 0)])); ls = [[0, 5], [5, 10]]; ex = []; how = `${N(f(10))} ÷ 2 = ${a_(v(5))}. `; why = '5 is half of 10.'; ech = `5% is half of 10%. ${b_(v(5))}.`; } else { if (p > 1) add(`Jump 1% ${p} times.`, V([1], ls.map(([a, b]) => j(a, b, 0)))); how = p === 1 ? `${N(f(10))} ÷ 10 = ${a_(v(1))}. ` : `${p} × ${N(f(1))} = ${a_(v(p))}. `; why = '1% is 1 out of 100.'; ech = p === 1 ? `Divide by 100. 1% is ${b_(v(1))}.` : `1% is ${esc(v(1))}. ${p}% is ${b_(v(p))}.`; } }
      else { const k = Math.floor(p / 10), x = p % 10; if (p === 10) { add('Cut the line into 10 equal parts. Each part is 10%.', V([], Array.from({ length: 10 }, (_, i) => Object.assign(j(i * 10, i * 10 + 10, 0), { lab: '' })))); ls = [[0, 10]]; ex = []; how = `${N(n)} ÷ 10 = ${a_(v(10))}. `; why = '10 tens make 100. So 10% is one tenth.'; ech = `10% is one tenth. ${b_(v(10))}.`; }
        else { add(`Divide by 10. 10% is ${g_(v(10))}.`, V([10], jj([[0, 10]]))); ls = Array.from({ length: k }, (_, i) => [i * 10, i * 10 + 10]); if (k > 1) add(`Jump 10% ${k} times. ${x ? `That is ${k * 10}%: ${g_(v(k * 10))}.` : ''}`, V([10], x ? jj(ls) : ls.map(([a, b]) => j(a, b, 0)).concat(ls.map(([a, b]) => j(a, b, 1))))); ex = [10]; if (x) { ls = ls.concat([[k * 10, p]]); add(x === 5 ? `5% is half of 10%: ${g_(v(5))}.` : `1% is ${N(f(1))}. So ${x}% is ${g_(v(x))}.`, V([10], jj(ls))); how = `${N(f(k * 10))} + ${N(f(x))} = ${a_(v(p))}. `; ech = `${k * 10}% and ${x}%. ${p}% is ${b_(v(p))}.`; why = `${p} is ${k * 10} and ${x}.`; } else { how = `${k} × ${N(f(10))} = ${a_(v(p))}. `; ech = `10% is ${esc(v(10))}. ${p}% is ${b_(v(p))}.`; why = `${p} is ${k} tens.`; } } }
      end(`${also}${how}So ${p}% of ${N(n)} is ${a_(v(p))}.`, why, ech, V(ex, ls ? jj(ls) : [Object.assign(j(100, 99, 1), { lab: '−' + N(f(1)) })], 1)); void all; eq = EQ2(`${p}% of ${N(n)}`, v(p)); hint = `Tap ${p} on the top line. What is under it?`;
    } else if (D.kind === 'clock') {
      const c = D, ln = { T: { from: 0, to: 12, step: 1, label: c.night ? 'p.m.' : 'a.m.' }, B: { from: c.night ? 12 : 0, to: c.night ? 24 : 12, step: 1, label: '24-hour', pad: c.night ? 0 : 1 } }, q = Object.assign({ t: c.h12, b: c.h24 }, c.to24 ? { bq: 1 } : { tq: 1 }), V = (J, w) => Object.assign({ P: [Object.assign({}, q, w ? { w: 1 } : {})], J }, ln), jt = { a: 0, b: c.h12, sd: 0, lab: c.h12 > 1 ? `${c.h12} hours` : '1 hour', c: OR }, jb = { a: 0, b: c.h12, sd: 1, lab: c.night ? `+${c.h12}` : `${c.h12} hour${c.h12 > 1 ? 's' : ''}`, c: GR }, hh = String(c.h24).padStart(2, '0'), ap = c.night ? 'p.m.' : 'a.m.', q12 = `${c.h12}:${c.m} ${ap}`, q24 = `${hh}:${c.m}`;
      if (c.to24) { add(`${c.pic ? 'The clock shows' : 'Look at'} ${y(q12)}. The hour is ${o_(String(c.h12))}.`, V([])); add(c.night ? `${ap} is after noon. Jump ${o_(jt.lab)} after noon.` : `a.m. is before noon. Jump ${o_(jt.lab)} from midnight.`, V([jt])); add(c.night ? 'Noon is 12 on the 24-hour clock. Jump the same.' : 'The 24-hour clock has the same hour before noon.', V([jt, Object.assign({}, jb, { lab: c.night ? jb.lab : '' })])); end(c.night ? `12 + ${c.h12} = ${a_(hh)}. The minutes stay the same: ${a_(q24)}.` : `${c.h12 < 10 ? 'Write the hour with 2 digits: ' : 'The time is '}${a_(q24)}.`, c.night ? 'After noon, the 24-hour clock keeps counting: 13, 14, 15.' : 'Before noon, the hours are the same.', c.night ? `p.m. means add 12. ${b_(q24)}.` : `a.m. hours stay the same. ${b_(q24)}.`, V([jt, jb], 1)); eq = EQ2(q12, q24); }
      else { add(`Look at ${y(q24)}. The hour is ${g_(hh)}.`, V([])); add(c.night ? `${hh} is after 12. So it is p.m.` : `${hh} is before 12. So it is a.m.`, V([Object.assign({}, jb, { lab: '' })])); add(c.night ? `Take away 12 hours: ${c.h24} − 12.` : 'The hour is the same before noon.', V([Object.assign({}, jb, { lab: '' }), Object.assign({}, jt, { lab: '' })])); end(c.night ? `${c.h24} − 12 = ${a_(String(c.h12))}. The minutes stay the same: ${a_(q12)}.` : `The time is ${a_(q12)}.`, c.night ? '12 noon is the start of p.m. time.' : 'Before noon, the hours are the same.', c.night ? `After 12, take away 12. ${b_(q12)}.` : `Before noon is a.m. ${b_(q12)}.`, V([jb, jt], 1)); eq = EQ2(q24, q12); }
      if (c.tf) { const z = rows[rows.length - 1], i = z.say.indexOf('<span class="dm-why'), t = ` It is ${a_(c.tf)}.`; z.say = i > 0 ? z.say.slice(0, i) + t + z.say.slice(i) : z.say + t; } hint = 'Tap the hour. What is on the other line?';
    } else return null;
    const steps = rows.map((r, i) => ({ say: r.say.replace(/(\d) (mm|cm|m|km|g|kg|L|mL|dh|t)(?![a-zA-Z])/g, '$1&nbsp;$2').replace(/([ap]\.m\.<\/(?:span|b)>)\./g, '$1'), try: r.try !== undefined ? r.try : jumpOf(rows, i) || (again(rows, i) ? false : undefined), run: S => { const V = r.V; S.pl = { P: V.P, J: V.J, any: rows.some(x => x.V.J.some(j => !j.sd)) ? 1 : 0, anyb: rows.some(x => x.V.J.some(j => j.sd)) ? 1 : 0, pad: V.B.pad || 0 }; S.top = line(V.T); S.bot = line(V.B); S.pairs = []; S.jumps = []; S.rule = null; S.hideL = [false, false]; },
      anim: c => { const M = window.AwsajMotion, svg = c.svg(), V = r.V, was = i ? rows[i - 1].V : { J: [], P: [] }; if (!M || !svg) return null; const q = M.seq(svg), bx = c.v.box, key = j => `${j.sd}|${j.a}|${j.b}`, same = i && JSON.stringify([was.T, was.B]) === JSON.stringify([V.T, V.B]), old = new Set(same ? was.J.map(key) : []), nu = V.J.map((j, k) => k).filter(k => !old.has(key(V.J[k])));
        const pk = p => `${p.t}|${p.b}|${p.one || 0}`, oldP = new Set(same ? was.P.map(pk) : []), nP = V.P.map((p, k) => k).filter(k => !oldP.has(pk(V.P[k]))).map(k => bx.querySelector(`[data-pl="${k}"]`)).filter(Boolean); if (nP.length && i) q.appear(nP, { gap: 160 });
        [0, 1].forEach(sd => { const E = nu.filter(k => V.J[k].sd === sd).map(k => bx.querySelector(`[data-pj="${k}"]`)).filter(Boolean); if (E.length) q.hop(E.map(e => e.querySelector('path')), { fill: sd ? GR : OR, r: 13, show: E.map(e => [...e.querySelectorAll('polygon, text')]) }); });
        const an = [...bx.querySelectorAll('.pl-ans')]; if (an.length) { q.ring ? q.ring(an[0]) : q.fade(an, { ms: 450 }); } return q.play(); } }));
    return { eq, steps, hint, kind: D.kind };
  }
  const shq = c => c.big === 'QR' ? `QR ${c.v} ${c.x} dh` : `${c.v} ${c.big} ${c.x} ${c.sm}`;
  const cash = (v, lab) => /^QR/.test(lab) && !isI(v) ? v.toFixed(2) : nfmt(v);
  const near6 = (a, b) => Math.abs(a - b) < 1e-6;
  // the picture of a Show me step: the numbers between the two lines, the jumps outside them (big and close together)
  function drawPl(ctx, own) {
    if (!own && ctx.s.T && ctx.tr && ctx.tr.move && !ctx.tr.done && window.AwsajArr) return drawJump(ctx);
    const { s, v } = ctx, p = s.pl, rm = ctx.room ? ctx.room() : null, up = p.any ? 112 : 40, dn = p.anyb ? 112 : 40, want = rm && rm.w > 60 && rm.h > 60 ? W * rm.h / rm.w - up - dn : 0, G2 = clamp(want, 176, 260), TY = up, BY = TY + G2, H = BY + dn, LS = [s.top, s.bot], LY = [TY, BY], SH = ctx._shows = [], xa = 170, xb = 950; ctx._g = { TY, BY, H };
    const X = (L, t) => xa + (t - L.a) / (L.b - L.a) * (xb - xa), dir = [1, -1], f2 = (sd, t) => sd && p.pad && typeof t === 'number' ? String(t).padStart(2, '0')   : typeof t === 'number' ? cash(t, LS[sd].lab || '') : t; let g = '';
    const T = (x, y, t, fs, c, cls) => `<text x="${x.toFixed(1)}" y="${y}" font-size="${fs}" font-weight="700" text-anchor="middle" dominant-baseline="central" fill="${c}"${cls ? ` class="${cls}"` : ''}>${esc(String(t))}</text>`, wd = (t, fs) => String(t).length * fs * 0.56;
    // the boxes: each value on its line, moved apart when two are close
    const boxes = [[], []]; p.P.forEach((q, i) => [0, 1].forEach(sd => { if (q.one && !sd) return; const hid = !!(sd ? q.bq : q.tq) && !q.w, t = hid ? '?' : f2(sd, sd ? (q.bt || q.b) : q.t), w = Math.max(64, wd(t, 38) + 26), x = X(LS[sd], sd ? q.b : q.t); if (!hid && boxes[sd].some(z => z.t === t && Math.abs(z.x - x) < 1)) return; boxes[sd].push({ i, x, c: x, w, t, hid, an: !!(sd ? q.bq : q.tq) && q.w === 1, gr: q.w === 2 && (sd ? q.bq : q.tq) || q.g }); }));
    boxes.forEach(l => { l.sort((a, b) => a.x - b.x); for (let r = 0; r < 12; r++) { for (let i = 1; i < l.length; i++) { const o = l[i - 1].c + l[i - 1].w / 2 + 8 - (l[i].c - l[i].w / 2); if (o > 0) { l[i - 1].c -= o / 2; l[i].c += o / 2; } } l.forEach(z => { z.c = clamp(z.c, z.w / 2 + 120, W - 6 - z.w / 2); }); } });
    p.P.forEach((q, i) => { const a = boxes[0].find(z => z.i === i), b = boxes[1].find(z => z.i === i); if (a && b && Math.abs(a.c - b.c) < 60) g += `<line class="pa-link" x1="${a.c}" x2="${b.c}" y1="${TY + 74}" y2="${BY - 74}" stroke-width="5"/>`; });
    LS.forEach((L, sd) => { const y = LY[sd], ts = ticks(L), gap = (xb - xa) / Math.max(1, ts.length - 1), wm = Math.max(...ts.map(t => wd(f2(sd, t), 36))), fs = wm + 12 <= gap ? 36 : Math.max(28, Math.floor(36 * (gap - 12) / wm)), ev = Math.max(1, Math.ceil((Math.max(...ts.map(t => wd(f2(sd, t), fs))) + 12) / gap)), c = sd ? GR : OR;
      const lab = L.lab || '', two = lab.length > 8 && /[\s-]/.test(lab) ? lab.split(/(?<=[\s-])/) : [lab]; two.forEach((t, k) => { g += T(72, y + (k - (two.length - 1) / 2) * 42, t.trim(), Math.min(36, Math.floor(132 / Math.max(1, t.trim().length) / 0.56)), c); });
      g += `<line x1="${xa - 14}" x2="${xb + 14}" y1="${y}" y2="${y}" stroke="var(--ink, #22303c)" stroke-width="7" stroke-linecap="round"/>`;
      ts.forEach((t, i) => { const x = X(L, t), lb = f2(sd, t), w = wd(lb, fs) / 2 + 4; g += `<line x1="${x}" x2="${x}" y1="${y - 13}" y2="${y + 13}" stroke="var(--ink, #22303c)" stroke-width="5"/>`; if (i % ev || boxes[sd].some(z => x + w > z.c - z.w / 2 && x - w < z.c + z.w / 2) || x + w > W) return; SH.push(lb); g += T(x, y + dir[sd] * 42, lb, fs, 'var(--ink, #22303c)'); }); });
    boxes.forEach((l, sd) => l.forEach(z => { const y = LY[sd], yc = y + dir[sd] * 45, c = z.an || z.hid ? BL : z.gr ? GR : sd ? GR : OR; g += `<g data-pl="${z.i}"${z.an ? ' class="pl-ans"' : ''}>` + (Math.abs(z.c - z.x) > 3 ? `<line x1="${z.x}" y1="${y}" x2="${z.c}" y2="${yc - dir[sd] * 26}" stroke="${c}" stroke-width="5"/>` : '') + `<circle cx="${z.x}" cy="${y}" r="13" fill="${c}"/><rect x="${z.c - z.w / 2}" y="${yc - 27}" width="${z.w}" height="54" rx="12" fill="${z.an ? '#e3edfb' : '#fff'}" stroke="${c}" stroke-width="5"${z.hid ? ' stroke-dasharray="9 7"' : ''}/>` + T(z.c, yc + 1, z.t, 38, z.an || z.hid ? BL : 'var(--ink, #22303c)', z.an ? 'atxt' : '') + '</g>'; if (!z.hid) SH.push(String(z.t)); }));
    // the jumps
    const lastX = [-1e9, -1e9]; p.J.forEach((j, k) => { const sd = j.sd, L = s.top, x1 = X(L, j.a), x2 = X(L, j.b), y = LY[sd] - dir[sd] * 16, up1 = -dir[sd], dx = x2 - x1, h = Math.min(52, 24 + Math.abs(dx) * 0.22), xm = (x1 + x2) / 2, qy = y + up1 * 2 * h * 0.9, vl = Math.hypot(x2 - xm, y - qy), ux = (x2 - xm) / vl, uy = (y - qy) / vl, ex = x2 - ux * 17, ey = y - uy * 17; let lw = wd(j.lab || '', 34), show = !!j.lab && (Math.abs(dx) > lw + 2 || xm - lw / 2 > lastX[sd]); const lx = clamp(xm, lw / 2 + 4, W - lw / 2 - 4); if (show && lx - lw / 2 < lastX[sd]) show = false; if (show) lastX[sd] = lx + lw / 2 + 6;
      g += `<g data-pj="${k}"><path d="M${x1.toFixed(1)} ${y} Q${xm.toFixed(1)} ${qy.toFixed(1)} ${ex.toFixed(1)} ${ey.toFixed(1)}" fill="none" stroke="${j.c}" stroke-width="7"/><polygon points="${x2.toFixed(1)},${y} ${(ex - uy * 11).toFixed(1)},${(ey + ux * 11).toFixed(1)} ${(ex + uy * 11).toFixed(1)},${(ey - ux * 11).toFixed(1)}" fill="${j.c}"/>` + (show ? T(lx, y + up1 * (h * 0.9 + 24), j.lab, 34, j.c) : '') + '</g>'; if (show) SH.push(j.lab); });
    v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Double number line: ${esc(s.top.lab)} and ${esc(s.bot.lab)}">${g}</svg>`; size(ctx, W, H);
  }

  const def = {
    demo, fromProb(c, P) { if (c._p) return c; try { return think(c, P) || null; } catch (e) { return null; } },
    key: 'doublenumberline', title: 'Double number line', icon: '📏', place: 'tab', kit: 'Line', ctrlAt: 'under', headH: 0, winId: 'p-dnl', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW, 1240),
    init,
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.hideT = s.hideT || {}; s.hideL = s.hideL || [false, false]; },
    // only the rule: the pairs' "?" are on the picture (tap them there)
    read(ctx) { return [{ k: 'rule', label: 'Rule', val: rule(ctx.s), big: true }]; },
    // what the model shows (tools_touch_test): the numbers written on the lines, the values on show, the jump sizes, the rule
    shows: ctx => (ctx._shows || []).concat(ctx.shown('rule') ? [rule(ctx.s)] : []),
    // an answer that is a pair's value: a "?" there (its answer kept in answers) until Show answer
    hideAnswer(cfg, A) {
      if (!Array.isArray(cfg.pairs)) return cfg;
      const old = Array.isArray(cfg.answers) ? cfg.answers.slice() : cfg.answer != null ? [cfg.answer] : [], ans = []; let qi = 0;
      cfg.pairs = cfg.pairs.map(p => {
        if (!Array.isArray(p)) return p;
        return p.map((v, i) => {
          if (i > 1) return v;
          if (isQ(v)) { ans.push(old[qi] != null ? old[qi] : null); qi++; return v; }
          if (!isQ(p[1 - i]) && A.hit(num(v))) { ans.push(v); return '?'; }
          return v;
        });
      });
      cfg.answers = ans; delete cfg.answer; return cfg;
    },
    pick(ctx) {
      const s = ctx.s, k = ctx.sel && ctx.sel.k; if (!k) return {};
      if (k[0] === 'p') { const p = s.pairs.find(x => 'p' + x.id === k); return p ? { p } : {}; }
      if (k[0] === 'j') { const j = s.jumps.find(x => 'j' + x.id === k); return j ? { j } : {}; }
      return {};
    },
    // the next top number to link (after the last link), its partner a "?"
    nextFree(s) {
      const ts = ticks(s.top), free = ts.filter(t => !s.pairs.some(p => Math.abs(p.t - t) < 1e-9)), last = Math.max(-Infinity, ...s.pairs.map(p => p.t));
      const zero = t => Math.abs(t - s.top.a) < 1e-9 && Math.abs(other(s, 0, t)) < 1e-9 && free.length > 1;
      const list = free.filter(t => !zero(t));
      return list.find(t => t > last + 1e-9) != null ? list.find(t => t > last + 1e-9) : list[0];
    },
    controls(ctx) {
      const s = ctx.s, { p, j } = this.pick(ctx), k = ctx.sel && ctx.sel.k, keep = () => { ctx.sel = { k }; };
      const out = [];
      if (p) {
        const side = p.bq ? 1 : p.tq ? 0 : 1, kq = qk(p, side), hid = pq(p, side) && !ctx.shown(kq);
        out.push({ t: 'step', k: 'pair', label: 'Link at', val: p.t, html: esc(`${txt(s.top, pv(s, p, 0))} ${s.top.lab}`.trim()), min: s.top.a, max: s.top.b,
          inc: () => { keep(); return def.movePair(s, p, 1); }, dec: () => { keep(); return def.movePair(s, p, -1); } });
        out.push(hid ? { t: 'btn', k: 'show', label: 'Show the partner', html: 'Show', ic: 'eye', pri: true, run: () => { keep(); s.rev[kq] = true; } }
          : { t: 'btn', k: 'hide', label: 'Hide the partner (?)', html: 'Hide (?)', ic: 'eyeoff', run: () => { keep(); if (!p.tq && !p.bq) { p.bq = true; p.ba = null; } s.rev[qk(p, p.bq ? 1 : 0)] = false; s.all = false; } });
        out.push({ t: 'btn', k: 'unlink', label: 'Take this link away', html: 'Take away', ic: 'trash', run: () => { s.pairs = s.pairs.filter(x => x !== p); delete s.col['p' + p.id]; ctx.sel = null; } });
      } else if (j) {
        out.push({ t: 'btn', k: 'unjump', label: 'Take the jump away', ic: 'trash', pri: true, run: () => { s.jumps = s.jumps.filter(x => x !== j); delete s.col['j' + j.id]; ctx.sel = null; } });
      } else {
        const nx = this.nextFree(s), full = s.pairs.length >= 8;
        out.push({ t: 'btn', k: 'next', label: 'Link the next number', html: 'Next link', ic: 'plus', dis: full || nx == null, why: full ? 'Up to 8 links' : 'Every number is linked',
          run: () => { const o = def.link(s, 0, nx); if (!o) return false; ctx.sel = { k: 'p' + o.id }; } });
      }
      const cur = `${s.top.lab}|${s.bot.lab}`, jn = s.jumps.length;
      out.push(
        { t: 'seg', k: 'lines', label: 'Lines', val: PRESETS.some(x => x[0] === cur) ? cur : '', opt: true, opts: PRESETS.map(x => [x[0], x[0].replace('|', ', ')]),
          pick: v => { const x = PRESETS.find(y => y[0] === v); if (!x) return false; s.top = line(x[1]); s.bot = line(x[2]); s.pairs = []; s.jumps = []; s.hideT = {}; s.hideL = [false, false]; s.rule = null; s.col = {}; s.rev = {}; s.all = false; ctx.sel = null; } },
        { t: 'btn', k: 'hl0', label: s.hideL[0] ? 'Show the top numbers' : 'Hide the top numbers', ic: s.hideL[0] ? 'eye' : 'eyeoff', opt: true, on: !!s.hideL[0], run: () => { s.hideL[0] = !s.hideL[0]; } },
        { t: 'btn', k: 'hl1', label: s.hideL[1] ? 'Show the bottom numbers' : 'Hide the bottom numbers', ic: s.hideL[1] ? 'eye' : 'eyeoff', opt: true, on: !!s.hideL[1], run: () => { s.hideL[1] = !s.hideL[1]; } },
        { t: 'btn', k: 'jl', label: s.jhide ? 'Show the jump sizes' : 'Hide the jump sizes', ic: s.jhide ? 'eye' : 'eyeoff', opt: true, on: !!s.jhide, dis: !jn, why: 'Drag from one number to another for a jump', run: () => { s.jhide = !s.jhide; } },
        { t: 'btn', k: 'clear', label: 'Take away the links and jumps', ic: 'trash', opt: true, dis: !s.pairs.length && !jn, why: 'There are no links or jumps', run: () => { s.pairs = []; s.jumps = []; ctx.sel = null; } });
      return out;
    },
    // move pair p to the next (d 1) or last (d -1) top tick that has no link (false = nowhere to go)
    movePair(s, p, d) {
      const ts = ticks(s.top), list = d > 0 ? ts.filter(t => t > p.t + 1e-9) : ts.filter(t => t < p.t - 1e-9).reverse();
      const to = list.find(t => !s.pairs.some(o => o !== p && Math.abs(o.t - t) < 1e-9)); if (to == null) return false;
      def.putPair(s, p, 0, to, true);
    },
    // Show steps: the rule, then each "?" worked out with it
    // Show steps: a link we know, lit, gives the rule; then each link with a "?", lit, worked out with the rule
    steps(ctx) {
      const s = ctx.s, r = rule(s), qs = s.pairs.filter(p => p.tq || p.bq); if (!qs.length) return [];
      const T = s.top, B = s.bot, ok = /^[×÷+−-]/.test(r), link = p => [`[data-pair="${p.id}"]`, `[data-pv="${p.id}_0"]`, `[data-pv="${p.id}_1"]`];
      const known = s.pairs.find(p => !p.tq && !p.bq && !(Math.abs(p.t - T.a) < 1e-9 && Math.abs(p.b - B.a) < 1e-9)) || s.pairs.find(p => !p.tq && !p.bq);
      const kt = known ? `${txt(T, pv(s, known, 0))} ${T.lab} = ${txt(B, pv(s, known, 1))} ${B.lab}`.replace(/\s+/g, ' ').trim() : '';
      const out = [known ? { say: ok ? `${kt}. ${txt(T, pv(s, known, 0))} ${r} = ${txt(B, pv(s, known, 1))}: the rule is ${r}` : `${kt}: the rule is ${T.lab || 'top'} ${r} = ${B.lab || 'bottom'}`, hi: link(known), run: S => { S.rev.rule = true; } }
        : { say: `The rule: ${T.lab || 'top'} ${r} = ${B.lab || 'bottom'}`, hi: '[data-line]', run: S => { S.rev.rule = true; } }];
      qs.slice(0, 9).forEach(p => {
        const a = txt(T, pv(s, p, 0)), b = txt(B, pv(s, p, 1)), k = qk(p, p.bq ? 1 : 0);
        const say = !ok ? `${a} ${T.lab} = ${b} ${B.lab}` : p.bq ? `${a} ${r} = ${b}, so ${a} ${T.lab} = ${b} ${B.lab}` : `${b} ${inv(r)} = ${a}, so ${b} ${B.lab} = ${a} ${T.lab}`;
        out.push({ say: say.replace(/\s+/g, ' ').trim(), hi: link(p), run: S => { S.rev[k] = true; } });
      });
      return out;
    },
    // put pair p's side value at n (false = refused)
    putPair(s, p, side, n, dec) {
      const L = side ? s.bot : s.top; if (!(n >= L.a - 1e-9 && n <= L.b + 1e-9)) return false;
      if (!dec && !Number.isInteger(round(n, 6))) return false;
      if (side) { p.b = n; p.bs = null; p.ba = null; p.t = other(s, 1, n); p.ts = null; p.ta = null; }
      else { p.t = n; p.ts = null; p.ta = null; p.b = other(s, 0, n); p.bs = null; p.ba = null; }
    },
    summary: ctx => { const s = ctx.s; return { top: s.top, bottom: s.bot, pairs: s.pairs.map(p => [pv(s, p, 0), pv(s, p, 1), p.tq ? 'top?' : p.bq ? 'bottom?' : '']), jumps: s.jumps.map(j => [j.a, j.b]), rule: rule(s), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    // with the answer on show: each link as an equation (1 m = 100 cm)
    note(ctx) {
      const s = ctx.s; if (!s.all || !s.pairs.length) return '';
      return '<span class="pa-eqs">' + s.pairs.map(p => `<b>${PA.fhtml(eqTxt(s, p))}</b>`).join('<span class="pa-sep">·</span>') + '</span>';
    },
    draw(ctx) {
      if (ctx.s.pl) return drawPl(ctx);
      const { s, v } = ctx, sel = ctx.sel || {}, { TY, BY, H } = ctx._g = geo(s, ctx.room ? ctx.room() : null), SH = ctx._shows = [];
      let g = '';
      const LS = [s.top, s.bot], LY = [TY, BY], dir = [-1, 1];
      const used = [new Set(), new Set()];           // tick labels a pair label covers
      s.pairs.forEach(p => [0, 1].forEach(side => { const L = LS[side], x = X(L, side ? p.b : p.t); ticks(L).forEach((t, i) => { if (Math.abs(X(L, t) - x) < 1) used[side].add(i); }); }));
      // the lines, ticks and numbers
      LS.forEach((L, side) => {
        const y = LY[side], d = dir[side], ts = ticks(L), gapPx = (X1 - X0) / Math.max(1, ts.length - 1), fs = 32;
        const wMax = Math.max(...ts.map(t => String(txt(L, t)).length)) * fs * 0.5 + 18, every = Math.max(1, Math.ceil(wMax / gapPx));
        const c = s.col['L' + side];
        g += `<g data-line="${side}"><rect class="pa-hit${s.hideL[side] ? ' hi' : ''}" x="8" y="${y - 44}" width="${X0 - 24}" height="88" rx="14"/>` + def.unitLab((X0 - 16) / 2 + 4, y, L.lab || (side ? 'bottom' : 'top'), X0 - 30) + '</g>';
        g += `<line class="nl-line" pointer-events="none" x1="${X0 - 14}" x2="${X1 + 14}" y1="${y}" y2="${y}"${c ? ` style="stroke:${c}"` : ''}/>`;
        ts.forEach((t, i) => {
          const x = X(L, t), major = i % every === 0 || i === ts.length - 1, tk = 't' + side + '_' + i, tc = s.col[tk];
          g += `<line class="nl-tick" pointer-events="none" x1="${x}" x2="${x}" y1="${y - (major ? 16 : 10)}" y2="${y + (major ? 16 : 10)}" stroke-width="${major ? 4 : 2.5}"/>`;
          const show = major && !used[side].has(i) && !s.hideL[side] && !s.hideT[tk] && !(i === ts.length - 1 && i % every && ts.length - 1 - Math.floor((ts.length - 1) / every) * every < every * 0.6 && (ts.length - 1) % every);
          if (show) SH.push(String(txt(L, t)));
          g += `<g data-tick="${side}_${i}"><rect class="pa-hit" x="${x - Math.min(gapPx, 84) / 2}" y="${side ? y - 30 : y - 84}" width="${Math.min(gapPx, 84)}" height="114" rx="10"/>` +
            (show ? PA.label(x, y + d * 48, txt(L, t), fs, 'pa-tl', Math.max(gapPx * every - 8, 40)) : '') + '</g>';
          if (tc) g += `<circle cx="${x}" cy="${y}" r="10" style="fill:${tc}" pointer-events="none"/>`;
        });
      });
      // jumps: the same jump on both lines (top above its numbers, bottom below its numbers); heads exactly at the ends
      s.jumps.forEach(j => {
        const c = s.col['j' + j.id];
        [0, 1].forEach(side => {
          const L = LS[side], a = side ? other(s, 0, j.a) : j.a, b = side ? other(s, 0, j.b) : j.b, x1 = X(L, a), x2 = X(L, b), y = LY[side] + dir[side] * 82;
          const bend = (x2 > x1 ? 1 : -1) * dir[side] * -1 * Math.min(70, Math.abs(x2 - x1) * 0.45 + 18);
          g += `<g data-jump="${j.id}"${sel.k === 'j' + j.id ? ' class="sel"' : ''}>` + W2.arrow(x1, y, x2, y, { bend: side ? -bend : bend, c, w: 5, head: 20, cls: sel.k === 'j' + j.id ? 'hi' : '' });
          const m = W2.arrowMid(x1, y, x2, y, side ? -bend : bend), d = round(b - a, 6), lt = (d < 0 ? '− ' : '+ ') + txt(L, Math.abs(d));
          if (!s.jhide) { SH.push(lt); g += `<rect class="pa-jl" x="${m[0] - 56}" y="${m[1] + dir[side] * 22 - 20}" width="112" height="40" rx="10"/>` + PA.label(m[0], m[1] + dir[side] * 22, lt, 26, 'pa-jt', 104); }
          g += `<rect class="pa-hit" x="${Math.min(x1, x2) + 8}" y="${side ? y : y - 90}" width="${Math.max(30, Math.abs(x2 - x1) - 16)}" height="90"/></g>`;
        });
      });
      // pairs: a dashed link and both values (a "?" box until shown)
      s.pairs.forEach(p => {
        const x1 = X(s.top, p.t), x2 = X(s.bot, p.b), c = s.col['p' + p.id], on = sel.k === 'p' + p.id;
        g += `<g data-pair="${p.id}"><line class="pa-link${on ? ' hi' : ''}" x1="${x1}" x2="${x2}" y1="${TY + 12}" y2="${BY - 12}"${c ? ` style="stroke:${c}"` : ''}/>` +
          `<polygon class="pa-hit" points="${x1 - 26},${TY + 18} ${x1 + 26},${TY + 18} ${x2 + 26},${BY - 18} ${x2 - 26},${BY - 18}"/>` +
          `<circle class="pa-dot" cx="${x1}" cy="${TY}" r="11"${c ? ` style="fill:${c}"` : ''}/><circle class="pa-dot" cx="${x2}" cy="${BY}" r="11"${c ? ` style="fill:${c}"` : ''}/></g>`;
        [0, 1].forEach(side => {
          const L = LS[side], x = side ? x2 : x1, out = !onTk(L, side ? p.b : p.t), y = LY[side] + dir[side] * (out ? 106 : 50), k = qk(p, side), q = pq(p, side), hid = q && !ctx.shown(k);
          // out past the tick numbers: a dashed lead from the box down (up) to its dot on the line, between the numbers
          if (out) g += `<line class="pa-link" pointer-events="none" x1="${x}" x2="${x}" y1="${y - dir[side] * 30}" y2="${LY[side] + dir[side] * 12}"${s.col['p' + p.id] ? ` style="stroke:${s.col['p' + p.id]}"` : ''}/>`;
          const t = String(txt(L, pv(s, p, side))), w = Math.min(260, Math.max(76, t.replace(/\d+\/\d+/, 'xx').length * 19 + 28)), xc = clamp(x, w / 2 + 6, W - w / 2 - 6);
          if (!hid) SH.push(t);
          g += `<g data-pv="${p.id}_${side}">` + (hid ? `<rect class="qbox" x="${x - 40}" y="${y - 30}" width="80" height="60" rx="12"/>` + `<text x="${x}" y="${y + 2}" font-size="36" text-anchor="middle" dominant-baseline="middle" class="qtxt">?</text>`
            : `<rect class="pa-pv${q ? ' ans' : ''}${on ? ' hi' : ''}" x="${xc - w / 2}" y="${y - 28}" width="${w}" height="56" rx="12"${c ? ` style="stroke:${c}"` : ''}/>` + PA.label(xc, y + 1, t, 32, q ? 'atxt' : 'pa-pt', w - 14)) + '</g>';
        });
      });
      if (ctx.tmp) { const L = LS[ctx.tmp.side], y = LY[ctx.tmp.side] + dir[ctx.tmp.side] * 82; g += `<path class="pa-ghost" d="M${X(L, ctx.tmp.a)} ${y} L${ctx.tmp.x} ${y}"/>`; }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Double number line: ${esc(s.top.lab)} and ${esc(s.bot.lab)}">${g}</svg>`;
      // colors on tick labels
      v.box.querySelectorAll('[data-tick]').forEach(el => { const c = s.col['t' + el.dataset.tick]; if (c) el.querySelectorAll('text').forEach(t => { t.style.fill = c; }); });
      size(ctx, W, H);
    },
    parts: '[data-tick], [data-pair], [data-pv], [data-jump], [data-line]',
    part(ctx, el) {
      const c = el.closest && el.closest('.wyt [data-tick], .wyt [data-pair], .wyt [data-pv], .wyt [data-jump], .wyt [data-line]'); if (!c) return null;
      if (c.dataset.tick) return 't' + c.dataset.tick; if (c.dataset.pair) return 'p' + c.dataset.pair; if (c.dataset.pv) return 'p' + c.dataset.pv.split('_')[0];
      if (c.dataset.jump) return 'j' + c.dataset.jump; return 'L' + c.dataset.line;
    },
    partLabel(ctx, el) {
      const s = ctx.s, id = def.part(ctx, el) || '';
      if (id[0] === 't') { const [sd, i] = id.slice(1).split('_').map(Number), L = sd ? s.bot : s.top; return sayN(`${txt(L, ticks(L)[i])} ${L.lab}`); }
      if (id[0] === 'p') { const p = s.pairs.find(x => x.id === +id.slice(1)); return p ? 'Link at ' + sayN(txt(s.top, pv(s, p, 0))) + ' ' + s.top.lab : 'Link'; }
      if (id[0] === 'j') return 'Jump'; return (id === 'L0' ? s.top.lab : s.bot.lab) + ' line';
    },
    // a unit name at the left: one line, or two when long ("24-hour / clock"), never under 22 units
    unitLab(x, y, t, w) {
      const one = W1.fitSize(t, w, 32);
      if (one >= 24 || !/\s/.test(t)) return PA.label(x, y, t, Math.max(one, 22), 'pa-unit');
      const ws = t.split(/\s+/); let best = 1, bd = 1e9;
      for (let i = 1; i < ws.length; i++) { const d = Math.abs(ws.slice(0, i).join(' ').length - ws.slice(i).join(' ').length); if (d < bd) { bd = d; best = i; } }
      const a = ws.slice(0, best).join(' '), b = ws.slice(best).join(' '), fs = Math.max(22, Math.min(W1.fitSize(a, w, 32), W1.fitSize(b, w, 32)));
      return PA.label(x, y - fs * 0.6, a, fs, 'pa-unit') + PA.label(x, y + fs * 0.6, b, fs, 'pa-unit');
    },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol: (ctx, id, c) => { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // add a pair at a tick value (side 0 top / 1 bottom): the partner is a "?" to tap
    link(s, side, v) {
      if (v == null || s.pairs.some(p => Math.abs((side ? p.b : p.t) - v) < 1e-9)) return false;
      if (s.pairs.length >= 8) return false;
      const o = { id: s.nid++, t: side ? other(s, 1, v) : v, b: side ? v : other(s, 0, v), ts: null, bs: null, tq: !!side, bq: !side, ta: null, ba: null };
      s.pairs.push(o); return o;
    },
    addJump(s, a, b) { if (Math.abs(a - b) < 1e-9 || s.jumps.length >= 6) return false; s.jumps.push({ id: s.njid++, a, b }); },
    // a tap acts at once (no pop-up): a "?" shows (a shown answer hides again), a number links, a link or jump is picked,
    // a unit hides or shows its line's numbers
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s, q = el.closest && el.closest('[data-pv]');
      if (q) {
        const [id, side] = q.dataset.pv.split('_').map(Number), p = s.pairs.find(x => x.id === id); if (!p) return;
        const k = qk(p, side);
        if (pq(p, side)) return ctx.act(() => { if (ctx.shown(k)) { s.rev[k] = false; s.all = false; } else s.rev[k] = true; ctx.sel = { k: 'p' + id }; });
        ctx.sel = { k: 'p' + id }; return ctx.draw();
      }
      const pe = el.closest && el.closest('[data-pair]'); if (pe) { ctx.sel = { k: 'p' + pe.dataset.pair }; return ctx.draw(); }
      const j = el.closest && el.closest('[data-jump]'); if (j) { ctx.sel = { k: 'j' + j.dataset.jump }; return ctx.draw(); }
      const t = el.closest && el.closest('[data-tick]');
      if (t) {
        const [side, i] = t.dataset.tick.split('_').map(Number), L = side ? s.bot : s.top, v = ticks(L)[i];
        const had = s.pairs.find(p => Math.abs((side ? p.b : p.t) - v) < 1e-9); if (had) { ctx.sel = { k: 'p' + had.id }; return ctx.draw(); }
        if (s.pairs.length >= 8) return ctx.toast('Up to 8 links');
        return ctx.act(() => { const o = def.link(s, side, v); if (!o) return false; ctx.sel = { k: 'p' + o.id }; });
      }
      const l = el.closest && el.closest('[data-line]'); if (l) { const side = +l.dataset.line; return ctx.act(() => { s.hideL[side] = !s.hideL[side]; }); }
      if (ctx.sel) { ctx.sel = null; ctx.draw(); }
    },
    nearTick(s, side, x) { const L = side ? s.bot : s.top, ts = ticks(L); let best = 0; ts.forEach((t, i) => { if (Math.abs(X(L, t) - x) < Math.abs(X(L, ts[best]) - x)) best = i; }); return ts[best]; },
    mount(ctx) {
      // drag from a number to another on the same line: a jump on both lines
      PA.drag(ctx, '[data-tick], [data-pv]', {
        start: el => {
          if (el.dataset.pv) { const [id, side] = el.dataset.pv.split('_').map(Number), p = ctx.s.pairs.find(x => x.id === id); return p ? { side, a: def.nearTick(ctx.s, side, X(side ? ctx.s.bot : ctx.s.top, side ? p.b : p.t)) } : null; }
          const [side, i] = el.dataset.tick.split('_').map(Number), L = side ? ctx.s.bot : ctx.s.top; return { side, a: ticks(L)[i] };
        },
        move: (st, p) => { ctx.tmp = { side: st.side, a: st.a, x: clamp(p[0], X0, X1) }; ctx.draw(); },
        end: (st, p) => {
          ctx.tmp = null; if (!p) return ctx.draw();
          const b = def.nearTick(ctx.s, st.side, p[0]), toTop = v => st.side ? other(ctx.s, 1, v) : v;
          if (Math.abs(b - st.a) < 1e-9) return ctx.draw();
          ctx.act(() => def.addJump(ctx.s, toTop(st.a), toTop(b)));
          ctx.toast(sayN(`Jump of ${txt(st.side ? ctx.s.bot : ctx.s.top, Math.abs(round(b - st.a, 6)))} ${(st.side ? ctx.s.bot : ctx.s.top).lab} on both lines`));
        },
      });
      W1.gestures(ctx, { noRing: () => true });
    },
    tickC(ctx, side, i) { const L = side ? ctx.s.bot : ctx.s.top, ts = ticks(L), G = ctx._g || geo(ctx.s); i = clamp(i, 0, ts.length - 1); return P2S(ctx, X(L, ts[i]), side ? G.BY + 44 : G.TY - 44); },
    pairC(ctx, id, side) { const p = ctx.s.pairs.find(x => x.id === id) || ctx.s.pairs[0], G = ctx._g || geo(ctx.s); if (!p) return null; return P2S(ctx, side ? X(ctx.s.bot, p.b) : X(ctx.s.top, p.t), side == null ? (G.TY + G.BY) / 2 : side ? G.BY + 50 : G.TY - 50); },
    lineC(ctx, side) { const G = ctx._g || geo(ctx.s); return P2S(ctx, (X0 - 16) / 2 + 4, side ? G.BY : G.TY); },
    help: [
      { demo: 'tap', say: 'Tap a number on a line. Its partner on the other line shows as ?.', show: ctx => ({ tap: true, pts: [def.tickC(ctx, 0, 1)] }) },
      { demo: 'tap', say: 'Tap a ? to see the matching number.', show: ctx => ({ tap: true, pts: [def.pairC(ctx, (ctx.s.pairs.find(p => p.tq || p.bq) || ctx.s.pairs[0] || {}).id, 1) || def.tickC(ctx, 1, 1)] }) },
      { demo: 'step', say: 'Tap a link, then move it with Link at − and + under the picture.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="pair"][data-cd="1"]') || elC(ctx, '[data-cc="next"]')] }) },
      { demo: 'jump', say: 'Drag from one number to the next. The jump shows on both lines.', show: ctx => ({ pts: [def.tickC(ctx, 0, 0), def.tickC(ctx, 0, 1)] }) },
      { demo: 'field', say: 'Tap the Rule ? to see how the lines match.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="rule"]')] }) },
      { demo: 'tap', say: 'Tap a unit, like cm, to hide its numbers. The gear changes the lines.', show: ctx => ({ tap: true, pts: [def.lineC(ctx, 1)] }) },
    ],
    tips: ['Start with the link at 1: "1 meter is 100 centimeters." Then tap Next link for 2, 3 ... before showing the rule.',
      'Hide the bottom numbers (tap its unit) and let students say each partner before you tap the ?.',
      'Draw the same jump on both lines: one jump on top matches one jump below (× 100 becomes visible).',
      'Ask "which line has more?" to settle multiply or divide: the smaller unit always has the bigger number.'],
    coach: [
      { at: ctx => { const G = ctx._g || geo(ctx.s); return R2S(ctx, X0 - 20, G.TY - 84, 120, 110); }, say: 'Tap a number to link it to the other line.', side: 'below' },
      { at: ctx => { const G = ctx._g || geo(ctx.s); return R2S(ctx, X0, G.BY - 30, X1 - X0, 120); }, say: 'Drag from number to number to draw a jump on both lines.', side: 'above' },
      HELPBTN],
    ticks, X, other, rule,
  };
  TK.define(def);
})();
