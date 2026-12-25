/* Kit tool: barbuilder (Bar model builder). Set-up keys (every shape the lessons use, 1,493 set-ups, 452 stories):
     { k: 'barbuilder', story: "Mo scores 45 points, then 32 points. Find Mo's total.", target: { mode: partwhole | compare |
       equal | share | group, whole, parts, labels, bars: [{ label, value }], diff, total, groups, each, unit, answer, label,
       k: 'barmodel' }, answer }
   target values may be numbers, "?", decimals, fractions ("6/10", "2/5"), money (unit QR / dh) or measures ("3 kg 700 g").
   The target already says the model (the barmodel tool's own solver works out its "?" values: def.target).
   Rebuild (tools audit 18 Dec, Tim: "Build it as shown", 19-barbuilder-rebuild-before-after.png, mockups #B-#F):
   Show me (def.demo) builds the story's bar model step by step on its own picture (s.dm), the answer blue at the end:
     parts and whole  45 + 32: two parts (orange, green), the brace on top with the whole ("?" until the end); 56 − 31: the
                      whole on the brace over an empty bar, then the parts, the missing one "?"
     compare          12 cm and 9 cm: the starts lined up, a dashed line, the gap a dashed box with the difference; or the
                      "?" bar from the other bar and the difference (125 fewer)
     equal parts      24 ÷ 6: the whole on a brace, parts of 6 with the running count 6, 12, 18, 24 under them, answer 4; the
                      total of 5 parts of 3; one part of 15 cut into 5
     fraction share   6/10 ÷ 3: a bar of tenths, 6 shaded in 3 groups (orange, green), a brace "2/10" over each group
   The last step has a short Why line and a plain Class echo (TK.EQ.end). Never a plan whose answer is not the problem's
   (P.ans); a wrong target (story "The whole is 8. It has 4 equal parts. Find 1 part." with total "?") is read from the
   story when that is plain (the one value the words do not give, and it is the problem's answer), else no plan.
   Try it (mockup E), 3 steps: 1 pick the bar that fits the story (3 big picture buttons: Parts and whole / Compare / Equal
   parts; a wrong pick shows a hint, never a red cross), 2 drag the story's number chips (and a "?" chip) onto the bar's
   boxes (or tap a chip, then a box; tap a placed chip to take it back), 3 tap the "?" to check: the answer in blue. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, PA = window.AwsajPA; if (!TK || !W1 || !PA) return;
  const { esc, clamp, NS, elC, HELPBTN, size } = TK.util;
  const { num, isQ, fin, round, nfmt } = PA;
  const RMQ = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  const clone = o => JSON.parse(JSON.stringify(o));
  const near = (a, b) => fin(a) && fin(b) && Math.abs(a - b) < 1e-6 * Math.max(1, Math.abs(b));
  const decode = h => { const t = document.createElement('textarea'); t.innerHTML = String(h || '').replace(/<[^>]*>/g, ' '); return t.value.replace(/\s+/g, ' ').trim(); };
  const key = v => isQ(v) ? '?' : fin(num(v)) ? String(round(num(v), 6)) : String(v == null ? '' : v).trim().toLowerCase();
  // Tim's colours: parts orange and green, the answer only blue, a "?" dashed brown
  const C = { o: '#F6B26B', oe: '#C77A1E', g: '#93C47D', ge: '#4E8A35', w: '#ffffff', we: '#C9C2B4', bl: '#1565C0', bk: '#0D47A1', q: '#B4530A', y: '#fde68a', ye: '#C9A227' };
  if (!document.getElementById('tk-css-barbuilder')) {
    const st = document.createElement('style'); st.id = 'tk-css-barbuilder';
    st.textContent = `.wyt .bb-tk { fill: var(--ink, #1A1614); }
.wyt .bb-tm { fill: var(--muted, #6B6158); font-weight: 600; }
.wyt .bb-ta, .wyt .bb-ta text { fill: ${C.bk}; }
.wyt .bb-tq, .wyt .bb-tq text { fill: ${C.q}; }
.wyt .bb-br { fill: none; stroke: var(--ink, #1A1614); stroke-width: 3.5; stroke-linecap: round; stroke-linejoin: round; }
.wyt .bb-dl { stroke: var(--muted, #6B6158); stroke-width: 2.5; stroke-dasharray: 7 7; }
.wyt .bb-mat { fill: var(--paper, #F6F3EC); stroke: var(--line, #E5DED1); stroke-width: 2; }
.wyt .bb-card { fill: var(--win, #fff); stroke: #D6CDBD; stroke-width: 3; cursor: pointer; }
.wyt .bb-card.on { fill: #EEF4FF; stroke: ${C.bl}; stroke-width: 5; }
.wyt .bb-card.no { stroke: #E0B98A; stroke-dasharray: 10 7; }
.wyt .bb-chip { fill: ${C.y}; stroke: ${C.ye}; stroke-width: 3; cursor: grab; }
.wyt .bb-chip.qc { fill: var(--win, #fff); stroke: ${C.q}; stroke-dasharray: 7 5; }
.wyt .bb-chip.sel { stroke: ${C.bl}; stroke-width: 6; }
.wyt .bb-chip.used { opacity: .28; cursor: default; }
.wyt .bb-slot { fill: var(--win, #fff); fill-opacity: .9; stroke: #8A9BB5; stroke-width: 3; stroke-dasharray: 9 6; cursor: pointer; }
.wyt .bb-slot.full { stroke: ${C.ye}; stroke-dasharray: none; fill: ${C.y}; fill-opacity: 1; }
.wyt .bb-slot.qs { fill: var(--win, #fff); stroke: ${C.q}; stroke-dasharray: 7 5; }
.wyt .bb-slot.ans { fill: var(--win, #fff); stroke: ${C.bl}; stroke-width: 4; stroke-dasharray: none; }
.wyt .bb-slot.wait { stroke: ${C.bl}; stroke-width: 4; }
.wyt .bb-hint { fill: #EEF4FF; stroke: none; }
.wyt .bb-hintbar { fill: ${C.bl}; }
.wyt [data-slot], .wyt [data-chip], .wyt [data-pick] { cursor: pointer; }`;
    document.head.appendChild(st);
  }

  /* ---------------- the problem's model (from the barmodel tool's own solver): its items ({ k, v, q }), the bars of the
     old builder are not kept */
  function target(cfg) {
    const t = cfg && cfg.target && typeof cfg.target === 'object' ? cfg.target : null, BM = TK.defs.barmodel;
    if (!t || !BM || !BM.solve) return null;
    const c = Object.assign({}, t); delete c.k; delete c.label;
    if (c.answer == null && cfg.answer != null && fin(num(cfg.answer))) c.answer = num(cfg.answer);
    const bs = BM.init(c, { key: 'barmodel' }), it = BM.solve(bs), q = it.find(x => x.q);
    return { mode: bs.mode, items: it.map(x => ({ k: x.k, v: x.v, q: x.q, label: x.label })), labels: Array.isArray(t.labels) ? t.labels.slice() : null,
      unit: bs.unit || '', ans: cfg.answer != null ? cfg.answer : t.answer != null ? t.answer : q ? q.v : null, step: /\bstep\b/i.test(String(t.label || '')),
      hasD: t.diff !== undefined && t.diff !== null };
  }
  const kindOf = mode => mode === 'partwhole' ? 'pw' : mode === 'compare' ? 'cmp' : mode ? 'eq' : null;
  function init(cfg) {
    const c = cfg || {}, T = target(c);
    return { story: decode(c.story), T, unit: T ? T.unit : '', tr: { st: 1, pick: null, put: {}, hint: '', done: false, no: null } };
  }

  /* ---------------- numbers and words */
  const MEAS = /^(mm|cm|m|km|g|kg|ml|mL|l|L|inches|in|feet|ft|yards|yd|miles|oz|ounces|lb|pounds|°|m²|cm²)$/;
  // a fraction value: { n, d } (improper), or null
  const frOf = v => typeof v === 'string' && /\d\s*\/\s*\d/.test(v) ? PA.frac(v.replace(/\s*\/\s*/g, '/')) : null;
  const NAMES = Object.assign({}, TK.FJ.NAMES, { 14: ['fourteenth', 'fourteenths'], 15: ['fifteenth', 'fifteenths'], 16: ['sixteenth', 'sixteenths'], 18: ['eighteenth', 'eighteenths'], 20: ['twentieth', 'twentieths'], 21: ['twenty-first', 'twenty-firsts'], 24: ['twenty-fourth', 'twenty-fourths'], 25: ['twenty-fifth', 'twenty-fifths'], 28: ['twenty-eighth', 'twenty-eighths'], 30: ['thirtieth', 'thirtieths'], 32: ['thirty-second', 'thirty-seconds'], 36: ['thirty-sixth', 'thirty-sixths'], 40: ['fortieth', 'fortieths'] });
  const fname = (d, n) => { const w = NAMES[d] || [d + 'th', d + 'ths']; return n === 1 ? w[0] : w[1]; };
  const ONES = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen'];
  const TENS = { 20: 'twenty', 30: 'thirty', 40: 'forty', 50: 'fifty', 60: 'sixty', 70: 'seventy', 80: 'eighty', 90: 'ninety', 100: 'hundred' };
  // "4 sixes", "3 twelves" (null: no word, then "4 groups of 125")
  function plWord(n) {
    if (!Number.isInteger(n) || n < 1) return null;
    const w = n < 20 ? ONES[n] : TENS[n]; if (!w) return null;
    return w === 'six' ? 'sixes' : /y$/.test(w) ? w.slice(0, -1) + 'ies' : w + 's';
  }
  // every number a text writes ("1,353", "0.5"); "4-digit" and a unit fraction's 1 are not numbers it gives
  const numsOf = t => { const out = []; String(t || '').replace(/\d+-digit/gi, ' ').replace(/(?<![\d.,])1\s*\/\s*(?=\d)/g, ' ').replace(/\d+(?:,\d{3})*(?:\.\d+)?/g, m => { const v = +m.replace(/,/g, ''); if (isFinite(v)) out.push(v); return m; }); return out; };
  const WN = { 2: /\b(half|halves|double|twice)\b/i, 3: /\b(thirds?|triangle)\b/i, 4: /\b(fourths?|quarters?|square)\b/i, 5: /\b(fifths?|pentagon)\b/i, 6: /\bhexagon\b/i, 8: /\boctagon\b/i, 10: /\btenths?\b/i };
  // a value the problem's words give (a fraction drawn stacked in the problem's picture counts too)
  function inText(v, text) {
    if (frOf(v)) { const f = frOf(v); return new RegExp(`(?<!\\d)${f.n}\\s*\\/\\s*${f.d}(?!\\d)`).test(text) || !/\d\s*\/\s*\d/.test(text); }
    const n = num(v); if (!fin(n)) return false;
    if (WN[n] && WN[n].test(text)) return true;
    const forms = [String(v).replace(/^[^\d]+|[^\d]+$/g, ''), String(n), nfmt(n), Number.isInteger(n) ? '' : n.toFixed(2)].filter(f => f && /\d/.test(f));
    return forms.some(f => new RegExp('(?<![\\d.,])' + f.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?!\\d|[.,]\\d)').test(text));
  }

  /* ---------------- read the problem: the model M (null: no plan)
     M: { kind: 'pw' | 'cmp' | 'eq' | 'fs', vals: { key: value }, ask: key, ans, unit, ... } keys: pw w, p0..; cmp b0, b1, d;
     eq / fs t, g, e */
  function modelOf(S0, P) {
    const T = S0 && S0.T; if (!T || T.step) return null;
    const story = S0.story || '', ptext = String((P && P.text) || ''), text = (ptext + ' ' + story).replace(/\s+/g, ' ');
    const A = ((P && P.ans) || []).map(Number).filter(Number.isFinite);
    const kind = kindOf(T.mode), V = {}, Q = {};
    // a compare with no difference in the set-up (the solver adds one): "times as many", or no plan ("which is longer?")
    const it = T.items.filter(x => !(kind === 'cmp' && x.k === 'd' && !T.hasD));
    it.forEach(x => { V[x.k] = x.v; Q[x.k] = !!x.q; });
    // the story's own words say what we find (the page around it can carry a lesson title or a picture's labels)
    const st = /\d/.test(story) ? story.replace(/\s+/g, ' ') : text;
    if (kind === 'cmp' && !T.hasD) return timesOf(T, it, text, A, st);
    // a "?" bar with the difference known: the bar the problem's answer says (the solver takes the first bar as the longer)
    if (kind === 'cmp' && !Q.d && Q.b0 !== Q.b1) {
      const qk = Q.b0 ? 'b0' : 'b1', k = num(V[qk === 'b0' ? 'b1' : 'b0']), d = num(V.d), ta = num(T.ans);
      const c = [round(k + d, 6), round(k - d, 6)].filter(x => x > 0), pick = A.length ? c.filter(x => A.some(a => near(a, x))) : fin(ta) ? c.filter(x => near(x, ta)) : [];
      if (pick.length !== 1) return null;
      V[qk] = pick[0];
    }
    const keys = it.map(x => x.k);
    if (keys.some(k => isQ(V[k]) || V[k] === '' || V[k] == null)) return null;
    // the values as numbers (fractions: one denominator for parts and bars)
    const fr = keys.map(k => frOf(V[k])), anyF = fr.some(Boolean);
    const N = {}; keys.forEach(k => { N[k] = num(V[k]); });
    if (keys.some(k => !fin(N[k]) || N[k] < 0)) return null;
    if (anyF && kind !== 'eq') { const ds = fr.filter(Boolean).map(f => f.d); if (new Set(ds).size > 1) return null; }
    // the model holds together
    if (kind === 'pw') { const ps = keys.filter(k => k[0] === 'p'); if (ps.length < 2 || ps.length > 6 || !near(ps.reduce((a, k) => a + N[k], 0), N.w)) return null; if (ps.some(k => !(N[k] > 0))) return null; }
    else if (kind === 'cmp') { if (!(N.b0 > 0 && N.b1 > 0) || near(N.b0, N.b1) || !near(Math.abs(N.b0 - N.b1), N.d)) return null; }
    else { if (!Number.isInteger(round(N.g, 6)) || N.g < 1 || N.g > 60 || !(N.e > 0) || !near(N.g * N.e, N.t)) return null; }
    // what we find: the one "?" (several: the one that is the problem's answer), else the one value the words do not give
    // words with no numbers at all (the numbers are in the problem's picture): the target's own "?" and answer
    const angle = /\bangles?\b|quadrilateral|triangle/i.test(text + ' ' + (typeof document !== 'undefined' ? document.title : '')) || /°/.test(text), given = (v, t) => inText(v, t) || (angle && (near(num(v), 360) || near(num(v), 180)));
    const only = keys.filter(k => Q[k]).map(k => N[k]);      // the picture carries the numbers, the words only the answer
    const bare = !/\d/.test(text) || (angle && only.length === 1 && numsOf(text.replace(/°/g, ' ')).every(n => near(n, only[0]))), qs = keys.filter(k => Q[k]), notIn = bare ? [] : keys.filter(k => !given(V[k], st));
    const hit = k => A.some(a => near(a, N[k]));
    let ask = null;
    if (qs.length === 1) ask = qs[0];
    else if (qs.length > 1) { const h = qs.filter(hit); ask = h.length === 1 ? h[0] : A.length ? null : (notIn.length === 1 && qs.includes(notIn[0]) ? notIn[0] : null); }
    else ask = notIn.length === 1 ? notIn[0] : null;
    // the problem's answer decides: a target whose "?" is not the answer is read from the story when that is plain
    if (A.length && (!ask || !hit(ask))) { ask = notIn.length === 1 && hit(notIn[0]) ? notIn[0] : null; }
    // the target's "?" is a number the story gives ("The whole is 8 ... find 1 part"): the story's reading
    else if (A.length && notIn.length === 1 && notIn[0] !== ask && hit(notIn[0]) && inText(V[ask], st)) ask = notIn[0];
    if (!ask) return null;
    if (bare && !(qs.length === 1 ? !A.length || hit(ask) : !A.length && T.ans != null && near(num(T.ans), N[ask]))) return null;
    if (A.length) {
      const z = A[A.length - 1], gv = keys.filter(k => k !== ask).map(k => N[k]);
      if (!(z < 10 || near(z, N[ask]) || gv.some(g => near(g, z)) || [10, 100, 1000].some(m => near(z * m, N[ask])))) return null;
    }
    // every number the model starts from is one the problem gives
    if (!bare && keys.some(k => k !== ask && !given(V[k], text) && !given(V[k], st))) return null;
    // a story that writes its numbers gives the ones the model starts from ("Find 3/5 of 10" is not 3 groups of 2)
    if (st !== text && keys.some(k => k !== ask && !given(V[k], st))) return null;
    // a story that writes its numbers uses them all ("13 packs of 5 ... 8 in each pot" is not 13 × 5); a part said
    // n times ("2 books at QR 15") gives its n, and "1." list marks are not numbers
    if (st !== text) {
      const used = keys.map(k => N[k]), cnt = {}; keys.filter(k => k[0] === 'p').forEach(k => { cnt[N[k]] = (cnt[N[k]] || 0) + 1; });
      const many = Object.values(cnt).filter(c => c > 1);
      const sw = st.replace(/(^|\s)\d\.(?=\s)/g, ' ').replace(/(\d+)\s*\/\s*(\d+)/g, (m, x, y) => used.some(u => near(u, x / y)) ? ' ' : m)
        .replace(/\d+\s+(halves|thirds|quarters|[a-z]+ths)\b/gi, m => anyF ? ' ' : m);
      if (numsOf(sw).some(n => n > 1 && !used.some(u => near(u, n)) && !many.includes(n))) return null;
    }
    // no answer to check against: every number the words give is one the model uses
    if (!A.length && !bare) {
      const used = keys.map(k => N[k]); if (kind === 'pw') used.push(round(keys.filter(k => k[0] === 'p' && k !== ask).reduce((a, k) => a + N[k], 0), 6));
      // a picture's labels run together in the words ("20" and "12" read as 2012): numbers the model uses
      const us = [...new Set(used.filter(u => Number.isInteger(u) && u >= 0).map(String))];
      const glued = (t, d) => t === '' || (d < 6 && us.some(u => t.startsWith(u) && glued(t.slice(u.length), d + 1)));
      if (numsOf(text).some(n => n !== 1 && !used.some(u => near(u, n)) && !(Number.isInteger(n) && glued(String(n), 0)))) return null;
    }
    const unit = unitOf(T, keys.filter(k => k !== ask && k !== 'g').map(k => V[k]), text);
    const M = { kind, V, N, ask, unit, labels: T.labels, text, ex: P && P.ex };
    if (kind === 'cmp') {
      const nm = k => { const l = String((it.find(x => x.k === k) || {}).label || '').trim(); return l && !/^[\d.,]/.test(l) && !/^(Bar \d+|[AB])$/.test(l) ? l[0].toUpperCase() + l.slice(1) : null; };
      const bi = N.b0 > N.b1 ? 'b0' : 'b1', si = bi === 'b0' ? 'b1' : 'b0';
      Object.assign(M, { big: bi, small: si, Lb: nm(bi), Ls: nm(si) });
      if (ask !== 'd' && (!M.Lb || !M.Ls)) return null;
    }
    if (kind === 'eq') {
      M.G = Math.round(N.g);
      const tf = frOf(V.t);
      if (tf && ask === 'e' && Number.isInteger(N.g)) {
        // a fraction shared: tenths, or (3/5 ÷ 4) every fifth split so the shares are equal
        const n = M.G, k = n / PA.gcd(tf.n, n), D = tf.d * k, AA = tf.n * k;
        if (D > 40 || n > 12 || tf.n >= tf.d * 3) return null;
        Object.assign(M, { kind: 'fs', a: tf.n, b: tf.d, k, D, AA, m: AA / n });
        M.ans = (typeof T.ans === 'string' && near(num(T.ans), M.m / D) ? T.ans : `${M.m}/${D}`);
      } else if (tf || frOf(V.g)) return null;
      // "Find 2/5 of 20": one part (4) is a step, not the story's answer
      if (!tf && /(?<![\d.])(?:[2-9]|\d{2,})\s*\/\s*\d/.test(st)) return null;
      if (ask === 'g' && !Number.isInteger(round(N.t / N.e, 6))) return null;
    }
    if (M.ans == null) {
      const f = fr[keys.indexOf(ask)], d = (fr.find(Boolean) || {}).d;
      M.ans = anyF && kind !== 'eq' ? PA.fracStr(Math.round(N[ask] * d), d) : f ? V[ask] : typeof V[ask] === 'number' ? V[ask] : N[ask];
      if (kind === 'eq' && frOf(V.e) && ask === 't') M.ans = PA.fracStr(Math.round(N.t * frOf(V.e).d), frOf(V.e).d);
    }
    return M;
  }

  // the unit the words say after the given numbers when the set-up has none: "QR 72" money, "12 pounds", "45 points"
  const USTOP = /^(and|then|more|fewer|less|times|is|are|was|were|in|on|of|to|the|a|an|each|find|how|so|it|he|she|they|left|than|equal|parts?|groups?|shared|into|by|for|altogether|all|true|false|yes|no|or|not|what|which|who|write|circle)$/i;
  function unitOf(T, vals, text) {
    if (T.unit && (MEAS.test(T.unit) || /^(QR|\$|dh)$/.test(T.unit) || new RegExp(`\\b${T.unit.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}\\b`, 'i').test(text))) return T.unit;
    const vs = vals.filter(v => fin(num(v)) && !frOf(v)).map(v => nfmt(num(v)).replace(/[.*+?^${}()|[\]\\]/g, '\\$&')); if (!vs.length) return '';
    if (vs.every(v => new RegExp(`QR\\s*${v}(?![\\d])`).test(text))) return 'QR';
    const ws = vs.map(v => (text.match(new RegExp(`(?<![\\d.,/])${v} ([a-z]+|[a-zA-Z]{1,2}(?=[\\s.,;:?!]|$))\\b`)) || [])[1]);
    return ws.every(w => w && w.toLowerCase() === ws[0].toLowerCase()) && (/^[a-z]{2,}$/.test(ws[0]) || MEAS.test(ws[0])) && !USTOP.test(ws[0]) ? ws[0] : '';
  }
  /* "times as many" (a compare with no difference): Asma 12, Luay 4, how many times as many (3)? A bike QR 72 is 8 times
     the ball (the ball is the ?). The bigger bar is n parts the size of the smaller one. */
  function timesOf(T, it, text, A, st) {
    if (!/\btimes\b/i.test(text)) return null;
    const lab = k => { const l = String((it.find(x => x.k === k) || {}).label || '').trim(); return l && !/^[\d.,]/.test(l) && !/^(Bar \d+|[AB]|small|big)$/i.test(l) ? l[0].toUpperCase() + l.slice(1) : null; };
    const V = { b0: it.find(x => x.k === 'b0').v, b1: it.find(x => x.k === 'b1').v }, Q = { b0: !!it.find(x => x.k === 'b0').q, b1: !!it.find(x => x.k === 'b1').q };
    const nm = st.match(/(?<![\d.])(\d+)\s+times\b/i), nT = nm ? +nm[1] : null, askN = /how many times/i.test(st);
    let a = num(V.b0), b = num(V.b1);
    // one bar the "?": from the other bar and "n times" (bigger or smaller: the problem's answer says)
    if ((Q.b0 || Q.b1 || !fin(a) || !fin(b)) && nT) {
      const qk = Q.b0 || !fin(a) ? 'b0' : 'b1', k = qk === 'b0' ? b : a, c = [k * nT, k / nT].filter(x => fin(x) && x > 0 && Number.isInteger(round(x, 6)));
      const ta = num(T.ans), pick = A.length ? c.filter(x => A.some(y => near(y, x))) : fin(ta) ? c.filter(x => near(x, ta)) : [];
      if (pick.length !== 1) return null;
      if (qk === 'b0') a = pick[0]; else b = pick[0]; Q[qk] = true;
    }
    if (!(a > 0 && b > 0) || near(a, b)) return null;
    const bk = a > b ? 'b0' : 'b1', sk = bk === 'b0' ? 'b1' : 'b0', N = { b0: a, b1: b }, n = round(N[bk] / N[sk], 6);
    if (!Number.isInteger(n) || n < 2 || n > 12 || (nT && nT !== n)) return null;
    let ask = askN ? 'n' : Q.b0 ? 'b0' : Q.b1 ? 'b1' : null;
    if (!ask) { const notIn = ['b0', 'b1'].filter(k => !inText(N[k], st)); ask = notIn.length === 1 ? notIn[0] : !nT ? 'n' : null; }
    if (!ask) return null;
    const ans = ask === 'n' ? n : N[ask];
    if (A.length) { if (!A.some(y => near(y, ans))) return null; const z = A[A.length - 1]; if (!(near(z, ans) || z < 10)) return null; }
    // the numbers it starts from are the problem's
    if (['b0', 'b1'].some(k => k !== ask && !inText(N[k], text)) || (ask !== 'n' && !nT)) return null;
    const Lb = lab(bk), Ls = lab(sk);
    return { kind: 'tm', V: { b0: N.b0, b1: N.b1, n }, N: { b0: N.b0, b1: N.b1, n }, ask, ans, unit: unitOf(T, ['b0', 'b1'].filter(k => k !== ask).map(k => N[k]), text), text, big: bk, small: sk, n, Lb, Ls, G: n };
  }
  // "3 times as tall / long / much / many"
  function asWord(M) {
    const money = /^(QR|\$|dh)$/.test(M.unit) || /\bcosts?\b/i.test(M.text), isV = MEAS.test(M.unit) || /\b(tall|long|heavy|weighs?)\b/i.test(M.text);
    return /\btall(er)?\b/i.test(M.text) ? 'tall' : /\blong(er)?\b/i.test(M.text) && !money ? 'long' : isV || money ? 'much' : 'many';
  }
  function tmPlan(M, X) {
    const { T, Bt, e, te } = X, n = M.n, big = M.N[M.big], sm = M.N[M.small], Lb = M.Lb || 'The big bar', Ls = M.Ls || 'the small bar', Lsc = M.Ls || 'The small bar';
    const money = /^(QR|\$|dh)$/.test(M.unit) || /\bcosts?\b/i.test(M.text), isV = MEAS.test(M.unit) || /\b(tall|long|heavy|weighs?)\b/i.test(M.text), vb = money ? 'costs' : /\bweighs?\b/i.test(M.text) ? 'weighs' : isV ? 'is' : 'has';
    const asW = asWord(M);
    const rowS = (t, st) => ({ id: 'rs', name: M.Ls || '', segs: [{ id: 'ss', u: sm, f: 'g', t, st: st || '' }] });
    const cut = (txt, st) => ({ id: 'rb', name: M.Lb || '', segs: Array.from({ length: n }, (_, i) => ({ id: 's' + i, u: sm, f: i % 2 ? 'o' : 'g', t: txt(i), st: st ? st(i) : '' })) });
    const one = (t, st) => ({ id: 'rb', name: M.Lb || '', segs: [{ id: 'sb', u: big, f: 'o', t, st: st || '' }] });
    const cnt = i => nfmt(round((i + 1) * sm, 6));
    if (M.ask === 'n') {
      const D1 = { rows: [rowS(Bt(sm)), one(Bt(big))] };
      const D2 = { rows: [rowS(Bt(sm)), cut(() => Bt(sm))], line: { r: 0, s: 0 }, unders: Array.from({ length: n }, (_, i) => ({ id: 'u' + i, r: 1, s: i, t: cnt(i), c: 'k' })) };
      const D3 = Object.assign(clone(D2), { note: { id: 'note', t: [[String(n), 'a'], [` times ${T(sm)} is ${T(big)}`, '']] } });
      return { steps: [
        { say: `${M.Ls || 'One bar'} ${vb} ${Gg(e(sm))}. ${M.Lb || 'The other'} ${vb} ${Oo(e(big))}.`, D: D1 },
        { say: `How many ${te(sm)}s make ${te(big)}? Cut ${M.Lb ? M.Lb + "'s" : 'the long'} bar into parts the size of ${M.Ls ? M.Ls + "'s" : 'the short one'}: ${Array.from({ length: n }, (_, i) => cnt(i)).join(', ')}.`, D: D2 },
        { say: `${te(big)} ÷ ${te(sm)} = ${Ay(n)}. ${Lb} ${vb} ${Ay(n)} times as ${asW}.` + TK.EQ.end(`${n} × ${te(sm)} = ${te(big)}.`, `${B(te(big))} is ${B(n)} times ${B(te(sm))}.`), D: D3 },
      ], eq: done => TK.EQ.g(T(big)) + TK.EQ.op('/') + TK.EQ.g(T(sm)) + '<span class="eq-op">=</span>' + TK.EQ.a(String(n), done) };
    }
    if (M.ask === M.small) {
      const D1 = { rows: [one(Bt(big))], scale: big };
      const D2 = { rows: [rowS('?', 'q'), cut(i => i ? '' : '?', i => i ? '' : '')], line: { r: 0, s: 0 }, braces: [{ id: 'brb', r: 1, a: 0, b: n - 1, t: Bt(big), st: '' }] };
      D2.rows[1].segs.forEach(s2 => { s2.t = ''; });
      const D3 = clone(D2); D3.rows[0] = rowS(Bt(sm), 'a'); D3.rows[1].segs.forEach(s2 => { s2.t = Bt(sm); });
      return { steps: [
        { say: `${Lb} ${vb} ${Oo(e(big))}.`, D: D1 },
        { say: `That is ${Yy(n)} times ${M.Ls || 'the other'}. Cut the bar into ${n} equal parts: ${Ls} is one part, the ?`, D: D2 },
        { say: `${te(big)} ÷ ${n} = ${Ay(te(sm))}. ${Lsc} ${vb} ${Ay(e(sm))}.` + TK.EQ.end(`${n} × ${te(sm)} = ${te(big)}.`, `${B(te(big))} is ${B(n)} times ${B(te(sm))}.`), D: D3 },
      ], eq: done => TK.EQ.g(T(big)) + TK.EQ.op('/') + TK.EQ.g(String(n)) + '<span class="eq-op">=</span>' + TK.EQ.a(T(sm), done) };
    }
    const D1 = { rows: [rowS(Bt(sm))], scale: big };
    const D2 = { rows: [rowS(Bt(sm)), cut(() => Bt(sm))], line: { r: 0, s: 0 }, braces: [{ id: 'brb', r: 1, a: 0, b: n - 1, t: '?', st: 'q' }] };
    D2.braces[0].r = 1;
    const D3 = clone(D2); D3.braces[0] = Object.assign({}, D3.braces[0], { t: Bt(big), st: 'a' });
    return { steps: [
      { say: `${Lsc} ${vb} ${Gg(e(sm))}.`, D: D1 },
      { say: `${Lb} ${vb} ${Yy(n)} times as ${asW}: ${n} parts the size of ${Ls}'s bar.`, D: D2 },
      { say: `${n} × ${te(sm)} = ${Ay(te(big))}. ${Lb} ${vb} ${Ay(e(big))}.` + TK.EQ.end(`${n} parts of ${te(sm)} make ${te(big)}.`, `${B(n)} times ${B(te(sm))} is ${B(e(big))}.`), D: D3 },
    ], eq: done => TK.EQ.g(String(n)) + TK.EQ.op('*') + TK.EQ.g(T(sm)) + '<span class="eq-op">=</span>' + TK.EQ.a(T(big), done) };
  }

  /* ---------------- the picture: rows of parts, braces over them, words under them, a dashed line, a note
     D = { rows: [{ id, name, segs: [{ id, u, f: 'o' | 'g' | 'w' | 'n', t, st: '' | 'q' | 'a' | 'k', dash, slot, sv }] }],
           braces: [{ id, r, a, b, t, st, slot, sv }], unders: [{ id, r, s, t, c: 'm' | 'k' | 'a' }], line: { r, s },
           note: { id, t: [[text, 'a' | '']], slot, sv }, scale } */
  const DW = 1000;
  function dLay(D, box) {
    const rows = D.rows, names = rows.some(r => r.name), LW = names ? clamp(Math.max(...rows.map(r => String(r.name || '').length)) * 17 + 34, 110, 230) : 24;
    const x0 = box.x + LW, BW = box.w - LW - 24, sc = D.scale || Math.max(...rows.map(r => r.segs.reduce((a, s) => a + s.u, 0)));
    const br = D.braces || [], up = br.some(b => !b.r) ? 128 : 8, und = D.unders && D.unders.length ? 58 : 0, nt = D.note ? 74 : 0, n = rows.length;
    // a brace over a lower row ("8 times the ball": over the long bar) gets its room between the rows
    const xg = rows.map((r, i) => i && br.some(b => b.r === i) ? 112 : 0), xs = xg.reduce((a, v) => a + v, 0);
    const bh = clamp((box.h - up - und - nt - xs - 16) / (n + (n - 1) * 0.32), 64, n > 1 ? 130 : 150);
    const used = up + n * bh + (n - 1) * bh * 0.32 + xs + und + nt, top = box.y + Math.max(8, (box.h - used) / 2) + up;
    const geo = {}, R = []; let yy = top;
    rows.forEach((r, i) => {
      if (i) yy += bh * 1.32 + xg[i];
      const y = yy; let x = x0; const segs = [];
      r.segs.forEach(s => { const w = s.u / sc * BW; segs.push([x, y, w, bh]); geo[s.id] = [x, y, w, bh]; x += w; });
      R.push({ y, segs, end: x });
    });
    return { R, geo, x0, BW, bh, top, und, LW, bot: yy + bh };
  }
  // a box for a number (a slot, a "?", the answer)
  function box(cx, cy, t, fs, cls, minW) {
    const w = Math.max(minW || fs * 1.7, String(t).replace(/(\d+)\/(\d+)/, '00').length * fs * 0.6 + 30), h = fs * (/\d\/\d/.test(t) ? 2.1 : 1.5);
    return { w, h, svg: `<rect class="${cls}" x="${(cx - w / 2).toFixed(1)}" y="${(cy - h / 2).toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}" rx="11"/>` };
  }
  const tcl = st => st === 'a' ? 'bb-ta' : st === 'q' ? 'bb-tq' : 'bb-tk';
  // a number in its box: '' plain, 'q' a dashed "?", 'a' the answer (blue box), 'k' a known number in a dashed box
  function valIn(cx, cy, t, st, fs, maxW) {
    if (st === 'q') { const b = box(cx, cy, '?', fs * 1.05, 'qbox', fs * 1.9); return b.svg + W1.textSVG(cx, cy + 1, '?', fs * 1.05, 'bb-tq'); }
    const f = Math.min(fs, W1.fitSize(t, maxW || 999, fs));
    if (st === 'A') return W1.textSVG(cx, cy + 1, t, f, 'bb-ta');
    if (st === 'a') { const b = box(cx, cy, t, f, 'bb-abox', f * 1.7); return b.svg.replace('class="bb-abox"', `fill="#fff" stroke="${C.bl}" stroke-width="4"`) + W1.textSVG(cx, cy + 1, t, f, 'bb-ta'); }
    return W1.textSVG(cx, cy + 1, t, f, 'bb-tk');
  }
  // a brace over x1..x2 (its tip up at y - 26)
  const brace = (x1, x2, y) => { const m = (x1 + x2) / 2, r = Math.min(14, (x2 - x1) / 4); return `<path class="bb-br" d="M${x1.toFixed(1)} ${y} q0 ${-r} ${r} ${-r} H${(m - r).toFixed(1)} q${r} 0 ${r} ${-r} q0 ${r} ${r} ${r} H${(x2 - r).toFixed(1)} q${r} 0 ${r} ${r}"/>`; };
  const SLOT = (o, cx, cy, fs, maxW, ctxSel) => {
    // a box to drop a number in (Try it): empty dashed, a chip's number (yellow), "?" (dashed brown), the answer (blue)
    const t = o.sv == null ? '' : String(o.sv), st = o.sst || '', w = Math.max(fs * 2.6, Math.min(maxW || 999, String(t).length * fs * 0.62 + 34)), h = fs * (/\d\/\d/.test(t) ? 2.1 : 1.6);
    const cls = 'bb-slot' + (st === 'a' ? ' ans' : t === '?' ? ' qs' : t ? ' full' : '') + (ctxSel ? ' wait' : '');
    return `<g data-slot="${o.slot}"><rect class="${cls}" x="${(cx - w / 2).toFixed(1)}" y="${(cy - h / 2).toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}" rx="12"/>` +
      (t ? W1.textSVG(cx, cy + 1, t, t === '?' ? fs * 1.05 : Math.min(fs, W1.fitSize(t, w, fs)), st === 'a' ? 'bb-ta' : t === '?' ? 'bb-tq' : 'bb-tk') : '') + '</g>';
  };
  function renderD(D, bx, o = {}) {
    const L = dLay(D, bx), fs = clamp(L.bh * 0.4, 26, 46); let g = '';
    D.rows.forEach((r, i) => {
      const RR = L.R[i];
      if (r.name) g += `<g data-id="${r.id}n">${W1.textSVG(bx.x + L.LW / 2, RR.y + L.bh / 2, r.name, W1.fitSize(r.name, L.LW - 16, 30), 'bb-tk')}</g>`;
      r.segs.forEach((s, j) => {
        const [x, y, w, h] = RR.segs[j];
        const fill = s.f === 'o' ? C.o : s.f === 'g' ? C.g : s.f === 'n' ? 'none' : C.w, edge = s.f === 'o' ? C.oe : s.f === 'g' ? C.ge : s.dash ? C.bl : C.we;
        let inner = `<rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}" rx="4" fill="${fill}" stroke="${edge}" stroke-width="${s.dash ? 3 : 3}"${s.dash ? ' stroke-dasharray="10 7"' : ''}/>`;
        if (s.slot) inner += SLOT(s, x + w / 2, y + h / 2, fs * 0.9, w - 10, o.wait);
        else if (s.t != null && s.t !== '') inner += s.st === 'k' ? box(x + w / 2, y + h / 2, s.t, fs, 'bb-kbox').svg.replace('class="bb-kbox"', `fill="#fff" stroke="${C.bl}" stroke-width="3" stroke-dasharray="7 5"`) + W1.textSVG(x + w / 2, y + h / 2 + 1, s.t, Math.min(fs, W1.fitSize(s.t, w - 14, fs)), 'bb-tk') : valIn(x + w / 2, y + h / 2, s.t, s.st, s.tc === 'a' ? Math.min(fs, W1.fitSize(s.t, w - 8, fs)) : fs, w - 12);
        g += `<g data-id="${s.id}" data-si="${j}">${inner}</g>`;
      });
    });
    if (D.line) { const RR = L.R[D.line.r], x = RR.segs[D.line.s][0] + RR.segs[D.line.s][2]; g += `<g data-id="line"><line class="bb-dl" x1="${x.toFixed(1)}" x2="${x.toFixed(1)}" y1="${(L.top - 14).toFixed(1)}" y2="${(L.bot + 14).toFixed(1)}"/></g>`; }
    (D.braces || []).forEach(b => {
      const RR = L.R[b.r], x1 = RR.segs[b.a][0] + 3, x2 = RR.segs[b.b][0] + RR.segs[b.b][2] - 3, y = RR.y - 12;
      const fr = /\d\/\d/.test(String(b.slot ? b.sv || '' : b.t || '')), fb = fr ? Math.min(fs, D.braces.length > 1 ? 28 : 34) : Math.min(fs, 42), cy = y - 36 - fb * (fr ? 1.05 : 0.78);
      let inner = brace(x1, x2, y);
      if (b.slot) inner += SLOT(b, (x1 + x2) / 2, cy, fb, x2 - x1, o.wait);
      else if (b.t != null && b.t !== '') inner += valIn((x1 + x2) / 2, cy, b.t, b.st, fb, x2 - x1);
      g += `<g data-id="${b.id}">${inner}</g>`;
    });
    (D.unders || []).forEach(u => {
      const RR = L.R[u.r], q = RR.segs[u.s]; if (!q) return;
      const fz = Math.min(30, W1.fitSize(u.t, q[2] + 20, 30));
      g += `<g data-id="${u.id}" data-ui="${u.s}">${W1.textSVG(q[0] + q[2] / 2, L.bot + 34, u.t, fz, u.c === 'a' ? 'bb-ta' : u.c === 'm' ? 'bb-tm' : 'bb-tk')}</g>`;
    });
    if (D.note) {
      const ny = L.bot + L.und + 44, parts = D.note.t || [], fz = 30;
      if (D.note.slot) {
        const txt = parts.map(p => p[0]).join('');
        const tw = txt.length * fz * 0.52, sw = fz * 2.8, x0 = bx.x + bx.w / 2 - (sw + 14 + tw) / 2;
        g += `<g data-id="${D.note.id}">${SLOT(D.note, x0 + sw / 2, ny, fz, sw, o.wait)}<text x="${(x0 + sw + 14).toFixed(1)}" y="${ny + 1}" font-size="${fz}" font-weight="700" dominant-baseline="middle" class="bb-tk" pointer-events="none">${esc(txt)}</text></g>`;
      } else {
        const spans = parts.map(p => `<tspan class="${p[1] === 'a' ? 'bb-ta' : 'bb-tk'}">${esc(p[0])}</tspan>`).join('');
        g += `<g data-id="${D.note.id}"><text x="${bx.x + bx.w / 2}" y="${ny}" font-size="${fz}" font-weight="700" text-anchor="middle" dominant-baseline="middle" pointer-events="none" class="bb-tk">${spans}</text></g>`;
      }
    }
    return { g, L, fs };
  }
  function renderDemo(D, H) {
    const r = renderD(D, { x: 14, y: 6, w: DW - 28, h: H - 12 });
    return { svg: `<svg viewBox="0 0 ${DW} ${H}" xmlns="${NS}" role="img" aria-label="Bar model"><rect class="bb-mat" x="6" y="2" width="${DW - 12}" height="${H - 4}" rx="18"/>${r.g}</svg>`, fs: r.fs };
  }
  // one move of the Show me, on the shared motion kit (tk/motion.js): it waits `delay`, then plays
  const mover = (q, base) => (el, kf, o) => { o = Object.assign({ delay: 0 }, base, o); const T = o.delay + o.duration, n = kf.length - 1;
    q.to(el, [Object.assign({}, kf[0], { offset: 0 })].concat(kf.map((k, i) => Object.assign({ easing: o.easing }, k, { offset: (o.delay + o.duration * (k.offset != null ? k.offset : i / n)) / T }))), { ms: T, with: true }); };
  // one step to the next: a part that moved glides from where it was, a new part, brace or word fades in (left to right:
  // the running count comes one part at a time), the answer last
  function morph(ctx, D0, D1) {
    const svg = ctx.svg(), H = ctx._dmH; if (!svg || !H || !Element.prototype.animate) return null;
    const bx = { x: 14, y: 6, w: DW - 28, h: H - 12 }, G0 = dLay(D0, bx).geo, G1 = dLay(D1, bx).geo;
    const ids0 = new Set(), sig0 = {};
    const walk = (D, f) => { D.rows.forEach(r => { f(r.id + 'n', r.name || ''); r.segs.forEach(s => f(s.id, [s.t, s.st, s.f, s.u].join('|'))); }); (D.braces || []).forEach(b => f(b.id, [b.t, b.st].join('|'))); (D.unders || []).forEach(u => f(u.id, u.t + u.c)); if (D.line) f('line', ''); if (D.note) f(D.note.id, JSON.stringify(D.note.t)); };
    walk(D0, (id, sg) => { ids0.add(id); sig0[id] = sg; });
    const mq = window.AwsajMotion.seq(svg), go0 = mover(mq, { duration: 520, easing: 'cubic-bezier(.3,.7,.25,1)' });
    let moved = 0, moves = 0; const go = (...x) => { moves++; go0(...x); };
    svg.querySelectorAll('[data-id]').forEach(el => {
      const id = el.dataset.id, a = G0[id], b = G1[id];
      if (a && b && (Math.abs(a[0] - b[0]) > 0.5 || Math.abs(a[1] - b[1]) > 0.5 || Math.abs(a[2] - b[2]) > 0.5)) {
        const sx = a[2] / b[2];
        go(el, [{ transform: `translate(${a[0]}px,${a[1]}px) scale(${sx},1) translate(${-b[0]}px,${-b[1]}px)` }, { transform: 'none' }], { duration: 700 }); moved = 1;
      }
    });
    const base = moved ? 450 : 0;
    walk(D1, (id, sg) => {
      const el = svg.querySelector(`[data-id="${id}"]`); if (!el) return;
      if (ids0.has(id) && sig0[id] === sg) return;
      const si = +(el.dataset.si || el.dataset.ui || 0), isU = el.dataset.ui != null, many = D1.rows[0].segs.length > 6;
      const d = base + (/^s|^r\d/.test(id) || isU ? si * (many ? 90 : 300) : 0) + (/^br|^note|^line/.test(id) ? 250 : 0) + (isU ? 120 : 0);
      go(el, [{ opacity: 0, transform: isU ? 'translate(0px,12px)' : 'none' }, { opacity: 1, transform: 'none' }], { delay: d, duration: 420 });
    });
    // nothing new in the picture: its parts light up one after another
    if (!moves) [...svg.querySelectorAll('[data-id]')].forEach((el, i) => go(el, [{ opacity: 1 }, { opacity: 0.25, offset: 0.4 }, { opacity: 1 }], { delay: Math.min(i, 14) * 120, duration: 420 }));
    return mq.play();
  }
  const frameSteps = list => list.map((x, i) => {
    const j = JSON.stringify(x.D), prev = i ? list[i - 1].D : null;
    return { say: x.say, run: S => { S.dm = JSON.parse(j); }, anim: prev ? ctx => morph(ctx, prev, x.D) : null };
  });

  /* ---------------- the plans */
  const andL = a => a.length < 3 ? a.join(' and ') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
  const B = x => `<b>${x}</b>`, Ay = x => `<span class="dm-a">${x}</span>`, Yy = x => `<span class="dm-y">${x}</span>`, Oo = x => `<span class="dm-o">${x}</span>`, Gg = x => `<span class="dm-g">${x}</span>`;
  const alt = i => i % 2 ? 'g' : 'o';
  function texts(M) {
    const money = M.unit === 'QR' || M.unit === '$' || M.unit === 'dh', uw = W1.unitWord(M.unit);
    const T = v => typeof v === 'number' ? (money ? W1.fmtU(v, M.unit) : nfmt(v)) : String(v);
    const U = v => { const t = T(v); return !uw || /[a-z°]/i.test(t) || money ? t : uw === '°' ? t + '°' : t + ' ' + uw; };
    // in the bar: a measure keeps its unit (12 cm), a count does not (45)
    const Bt = v => MEAS.test(M.unit) ? U(v) : T(v);
    return { T, U, Bt, e: v => esc(U(v)), te: v => esc(T(v)) };
  }
  // a long run of equal parts is drawn short: 3 parts, "…", the last part
  function eqSegs(n, mk, few) {
    if (few == null ? n <= 12 : few) return Array.from({ length: n }, (_, i) => mk(i, 1));
    return [mk(0, 1), mk(1, 1), mk(2, 1), { id: 'sdots', u: 1.6, f: 'n', t: '…', st: '' }, mk(n - 1, 1)];
  }
  function pwPlan(M, X) {
    const { T, Bt, e, te } = X, ps = Object.keys(M.V).filter(k => k[0] === 'p'), n = ps.length, lab = M.labels;
    const un = (r) => lab ? ps.map((k, i) => lab[i] != null && String(lab[i]).trim() ? { id: 'u' + i, r, s: i, t: String(lab[i]), c: 'm' } : null).filter(Boolean) : [];
    if (M.ask === 'w') {
      const seg = (i, st, a) => ({ id: 's' + i, u: M.N[ps[i]], f: alt(i), t: Bt(M.V[ps[i]]), st: '' });
      const row = { id: 'r0', segs: ps.map((k, i) => seg(i)) };
      const W = M.ans, sum = ps.map(k => te(M.V[k])).join(' + ');
      const D1 = { rows: [row], unders: un(0) }, D2 = Object.assign(clone(D1), { braces: [{ id: 'br0', r: 0, a: 0, b: n - 1, t: '?', st: 'q' }] }), D3 = clone(D2);
      D3.braces[0] = { id: 'br0', r: 0, a: 0, b: n - 1, t: Bt(W), st: 'a' };
      const first = n === 2 ? `One part is ${Oo(e(M.V[ps[0]]))}. The other part is ${Gg(e(M.V[ps[1]]))}.` : `The parts are ${andL(ps.map((k, i) => (i % 2 ? Gg : Oo)(e(M.V[k]))))}.`;
      return { steps: [
        { say: first, D: D1 },
        { say: `The whole is ${n === 2 ? 'both parts' : 'all the parts'} together. It goes on top: ?`, D: D2 },
        { say: `The parts join to make the whole: ${sum} = ${Ay(te(W))}.` + TK.EQ.end(`The whole is ${n === 2 ? 'both parts' : 'all the parts'} together.`, `${andL(ps.map(k => B(te(M.V[k]))))} make ${B(e(W))}.`), D: D3 },
      ], eq: done => ps.map(k => TK.EQ.g(T(M.V[k]))).join(TK.EQ.op('+')) + '<span class="eq-op">=</span>' + TK.EQ.a(T(W), done) };
    }
    const qi = ps.indexOf(M.ask), kn = ps.filter(k => k !== M.ask), X0 = M.ans;
    const D1 = { rows: [{ id: 'r0', segs: [{ id: 'blank', u: M.N.w, f: 'w', t: '', st: '' }] }], braces: [{ id: 'br0', r: 0, a: 0, b: 0, t: Bt(M.V.w), st: '' }] };
    const segs = st => ps.map((k, i) => ({ id: 's' + i, u: M.N[k], f: alt(i), t: i === qi ? (st === 'a' ? Bt(X0) : '?') : Bt(M.V[k]), st: i === qi ? st : '' }));
    const D2 = { rows: [{ id: 'r0', segs: segs('q') }], braces: [{ id: 'br0', r: 0, a: 0, b: n - 1, t: Bt(M.V.w), st: '' }], unders: un(0) }, D3 = clone(D2);
    D3.rows[0].segs = segs('a');
    const sub = [te(M.V.w)].concat(kn.map(k => te(M.V[k]))).join(' − '), ord = ps.map(k => k === M.ask ? te(X0) : te(M.V[k])).join(' + ');
    const col = k => ps.indexOf(k) % 2 ? Gg : Oo;
    return { steps: [
      { say: `The whole is ${Yy(e(M.V.w))}.`, D: D1 },
      { say: kn.length === 1 ? `One part is ${col(kn[0])(e(M.V[kn[0]]))}. The other part is the ?` : `The parts we know are ${andL(kn.map(k => col(k)(e(M.V[k]))))}. The last part is the ?`, D: D2 },
      { say: `Take ${kn.length === 1 ? 'the part' : 'the parts'} away from the whole: ${sub} = ${Ay(te(X0))}.` + TK.EQ.end(`The parts make the whole: ${ord} = ${te(M.V.w)}.`, `${B(te(M.V.w))} take away ${andL(kn.map(k => B(te(M.V[k]))))} is ${B(e(X0))}.`), D: D3 },
    ], eq: done => [T(M.V.w)].concat(kn.map(k => T(M.V[k]))).map(x => TK.EQ.g(x)).join(TK.EQ.op('-')) + '<span class="eq-op">=</span>' + TK.EQ.a(T(X0), done) };
  }
  function cmpPlan(M, X) {
    const { T, Bt, e, te } = X, bk = M.big, sk = M.small, big = M.V[bk], sm = M.V[sk], d = M.V.d, Lb = M.Lb, Ls = M.Ls;
    const cw = (M.text.match(/\b(longer|shorter|taller|heavier|lighter|older|younger|more|fewer|less|further|farther)\b/i) || [])[1];
    const isV = cw && /^(longer|shorter|taller|heavier|lighter|older|younger|further|farther)$/i.test(cw) || MEAS.test(M.unit);
    const names = !!(Lb && Ls);
    const rowB = (st, t) => ({ id: 'rb', name: names ? Lb : '', segs: [{ id: 'sb', u: M.N[bk], f: 'o', t: t != null ? t : Bt(big), st: st || '' }] });
    const rowS = (st, t) => ({ id: 'rs', name: names ? Ls : '', segs: [{ id: 'ss', u: M.N[sk], f: 'g', t: t != null ? t : Bt(sm), st: st || '' }] });
    const gap = (t, st) => ({ id: 'sd', u: M.N.d, f: 'w', dash: true, t, st });
    if (M.ask === 'd') {
      const D1 = { rows: [rowB(), rowS()] };
      const D2 = { rows: [rowB(), (() => { const r = rowS(); r.segs.push(gap('?', 'q')); return r; })()], line: { r: 1, s: 0 } };
      const D3 = clone(D2); D3.rows[1].segs[1] = gap(Bt(M.ans), 'a');
      // the story's own word: Omar has 5 more, the crayon is 7 cm shorter, Asma has 16 more stickers
      const uw = W1.unitWord(M.unit), meas = MEAS.test(M.unit), w0 = (cw || '').toLowerCase(), low = /^(shorter|lighter|younger|fewer|less)$/.test(w0);
      const hiW = w0 && !low && w0 !== 'more' ? w0 : meas ? (/^(kg|g|oz|lb|pounds|ounces)$/.test(M.unit) ? 'heavier' : /^(ml|mL|l|L)$/.test(M.unit) ? 'more' : 'longer') : 'more';
      const w = low ? w0 : hiW, cost = /\bcosts?\b/i.test(M.text);
      const who = names ? (cost ? `${low ? Ls : Lb} costs ${e(M.ans)} ${low ? 'less' : 'more'}.` : meas || isV ? `${low ? Ls : Lb} is ${e(M.ans)} ${w}.` : `${low ? Ls : Lb} has ${te(M.ans)} ${w}${uw ? ' ' + esc(uw) : ''}.`)
        : `${e(low ? sm : big)} is ${e(M.ans)} ${w}.`;
      return { steps: [
        { say: names ? `Draw a bar for each: ${Lb} ${Oo(e(big))}, ${Ls} ${Gg(e(sm))}.` : `Draw a bar for each: ${Oo(e(big))} and ${Gg(e(sm))}.`, D: D1 },
        { say: 'Line up the starts. The gap is the difference: ?', D: D2 },
        { say: `${te(big)} − ${te(sm)} = ${Ay(te(M.ans))}. The gap is ${Ay(e(M.ans))}. ${who}` + TK.EQ.end(`${te(sm)} + ${te(M.ans)} = ${te(big)}.`, `${B(te(big))} is ${B(te(M.ans))} more than ${B(te(sm))}.`), D: D3 },
      ], eq: done => TK.EQ.g(T(big)) + TK.EQ.op('-') + TK.EQ.g(T(sm)) + '<span class="eq-op">=</span>' + TK.EQ.a(T(M.ans), done) };
    }
    // a bar is the "?": the other bar and the difference
    const askBig = M.ask === bk, kk = askBig ? sk : bk, k = M.V[kk], Lk = askBig ? Ls : Lb, Lq = askBig ? Lb : Ls, plus = askBig;
    const word = cw ? cw.toLowerCase() : plus ? 'more' : 'fewer', op = plus ? '+' : '−';
    // the known bar orange, the "?" bar green, the difference a dashed box
    const known = askBig ? rowS : rowB;
    const kRow = () => { const r = known(); r.segs[0].f = 'o'; return r; };
    const qRow = (st, t) => { const r = (askBig ? rowB : rowS)(st, t); r.segs[0].f = 'g'; return r; };
    const D1b = { rows: [kRow()], scale: M.N[bk] };
    const mk = (st, t) => {
      const rq = qRow(st, t), rk = kRow();
      if (askBig) { rk.segs.push({ id: 'sd', u: M.N.d, f: 'w', dash: true, t: Bt(d), st: 'k' }); return { rows: [rq, rk], line: { r: 1, s: 0 } }; }
      rq.segs.push({ id: 'sd', u: M.N.d, f: 'w', dash: true, t: Bt(d), st: 'k' }); return { rows: [rk, rq], line: { r: 1, s: 0 } };
    };
    const D2 = mk('q', '?'), D3 = mk('a', Bt(M.ans));
    return { steps: [
      { say: `${Lk} ${isV ? 'is' : 'has'} ${Oo(e(k))}.`, D: D1b },
      { say: `${Lq} ${isV ? 'is' : 'has'} ${Yy(e(d))} ${word}. ${Lq}'s bar is the ?`, D: D2 },
      { say: `${te(k)} ${op} ${te(d)} = ${Ay(te(M.ans))}. ${Lq} ${isV ? 'is' : 'has'} ${Ay(e(M.ans))}.` + TK.EQ.end(plus ? `${Lq} is the longer bar: ${te(k)} and ${te(d)} more.` : `${Lq} is the shorter bar: ${te(d)} less than ${te(k)}.`, `${B(te(M.ans))} is ${B(te(d))} ${plus ? 'more' : 'less'} than ${B(te(k))}.`), D: D3 },
    ], eq: done => TK.EQ.g(T(k)) + TK.EQ.op(plus ? '+' : '-') + TK.EQ.g(T(d)) + '<span class="eq-op">=</span>' + TK.EQ.a(T(M.ans), done) };
  }
  function eqPlan(M, X) {
    const { T, Bt, e, te } = X, n = M.G, t = M.V.t, ev = M.V.e, ef = frOf(ev);
    // the bar shows every part when the labels have room; else 3 parts, "…", the last part
    const wide = Math.max(M.ask === 'e' ? 0 : Bt(ev).length, M.ask === 'e' ? Bt(M.ans).length : nfmt(M.N.t).length), few = n <= 5 || (n <= 12 && (M.ask === 'e' || wide * n <= 48));
    // too many parts to count: a big easy group first, then the rest
    const n1 = n > 10 ? 10 * Math.floor((n - 1) / 10) : 5, n2 = n - n1, ps = [round(n1 * M.N.e, 6), round(n2 * M.N.e, 6)], big = (br) => ({ rows: [{ id: 'r0', segs: ps.map((v, i) => ({ id: 'z' + i, u: i ? n2 : n1, f: alt(i), t: Bt(v), st: '' })) }], braces: [Object.assign({ id: 'br0', r: 0, a: 0, b: 1 }, br)], scale: n });
    const cnt = i => ef ? PA.fracStr((i + 1) * ef.n, ef.d) : nfmt(round((i + 1) * M.N.e, 6));
    const pw = plWord(num(ev)), unitless = e(ev) === te(ev) && e(t) === te(t);
    const many = pw && unitless && !ef ? `${n} ${pw}` : `${n} groups of ${e(ev)}`;
    const line = (last) => { const xs = Array.from({ length: n }, (_, i) => cnt(i)); const L = last ? last(xs[n - 1]) : xs[n - 1]; return n <= 6 ? xs.slice(0, -1).concat([L]).join(', ') : `${xs[0]}, ${xs[1]}, … ${L}`; };
    const parts = (txt, st, cut) => eqSegs(n, (i, u) => ({ id: 's' + i, u, f: alt(i), t: txt(i), st: st ? st(i) : '' }), few).slice(0, cut || 99);
    const scale = few ? n : 5.6;
    if (M.ask === 't') {
      const ex = M.ex, ord = ex && ex.op === '*' && near(ex.a, M.N.e) && near(ex.b, n) && !near(M.N.e, n) ? [T(ev), String(n)] : [String(n), T(ev)];
      const D1 = { rows: [{ id: 'r0', segs: parts(() => Bt(ev)) }], braces: [{ id: 'br0', r: 0, a: 0, b: few ? n - 1 : 4, t: '?', st: 'q' }], scale };
      const D2 = Object.assign(clone(D1), { unders: few ? Array.from({ length: n }, (_, i) => ({ id: 'u' + i, r: 0, s: i, t: i === n - 1 ? '?' : cnt(i), c: 'k' })) : [] });
      const D3 = few ? clone(D2) : big({ t: '?', st: 'q' }); D3.braces[0] = Object.assign({}, D3.braces[0], { t: Bt(M.ans), st: 'a' }); if (few) Object.assign(D3.unders[n - 1], { t: cnt(n - 1), c: 'a' });
      const why = n <= 5 ? `${Array(n).fill(te(ev)).join(' + ')} = ${te(M.ans)}.` : `${n} groups of ${te(ev)} make ${te(M.ans)}.`;
      const steps = [{ say: `${Yy(n)} equal parts. Each part is ${Oo(e(ev))}. The whole is the ?`, D: D1 }];
      if (few) steps.push({ say: `Count in ${ef ? te(ev) + 's' : nfmt(M.N.e) + 's'}: ${line(() => '?')}.`, D: D2 });
      else steps.push({ say: `Split the ${n} parts: ${n1} × ${te(ev)} = ${te(ps[0])}. ${n2} × ${te(ev)} = ${te(ps[1])}.`, D: big({ t: '?', st: 'q' }) });
      steps.push({ say: `${esc(ord[0])} × ${esc(ord[1])} = ${Ay(te(M.ans))}.` + TK.EQ.end(why, `${many.charAt(0).toUpperCase() + many.slice(1)} ${n === 1 ? 'is' : 'are'} ${B(e(M.ans))}.`), D: D3 });
      return { steps, eq: done => TK.EQ.g(ord[0]) + TK.EQ.op('*') + TK.EQ.g(ord[1]) + '<span class="eq-op">=</span>' + TK.EQ.a(T(M.ans), done) };
    }
    if (M.ask === 'e') {
      const D1 = { rows: [{ id: 'r0', segs: [{ id: 'blank', u: scale, f: 'w', t: '', st: '' }] }], braces: [{ id: 'br0', r: 0, a: 0, b: 0, t: Bt(t), st: '' }], scale };
      const D2 = { rows: [{ id: 'r0', segs: parts(i => i ? '' : '?', i => i ? '' : 'q') }], braces: [{ id: 'br0', r: 0, a: 0, b: few ? n - 1 : 4, t: Bt(t), st: '' }], scale };
      const D3 = clone(D2); D3.rows[0].segs = parts(() => Bt(M.ans), () => n <= 6 && wide * n <= 26 ? 'a' : 'A');
      return { steps: [
        { say: `The whole is ${Yy(e(t))}.`, D: D1 },
        { say: `Cut it into ${Yy(n)} equal parts. Each part is the ?`, D: D2 },
        { say: `${te(t)} ÷ ${n} = ${Ay(te(M.ans))}. Each part is ${Ay(e(M.ans))}.` + TK.EQ.end(`${n} parts of ${te(M.ans)} make the whole: ${n} × ${te(M.ans)} = ${te(t)}.`, `${B(e(t))} shared into ${B(n)} is ${B(e(M.ans))} each.`), D: D3 },
      ], eq: done => TK.EQ.g(T(t)) + TK.EQ.op('/') + TK.EQ.g(String(n)) + '<span class="eq-op">=</span>' + TK.EQ.a(T(M.ans), done) };
    }
    // how many parts: count parts of e up to the whole
    const D1 = { rows: [{ id: 'r0', segs: [{ id: 's0', u: 1, f: 'o', t: Bt(ev), st: '' }, { id: 'rest', u: scale - 1, f: 'w', dash: true, t: '', st: '' }] }], braces: [{ id: 'br0', r: 0, a: 0, b: 1, t: Bt(t), st: '' }], scale };
    const D2 = { rows: [{ id: 'r0', segs: parts(() => Bt(ev)) }], braces: [{ id: 'br0', r: 0, a: 0, b: few ? n - 1 : 4, t: Bt(t), st: '' }], scale, unders: few ? Array.from({ length: n }, (_, i) => ({ id: 'u' + i, r: 0, s: i, t: cnt(i), c: 'k' })) : [] };
    const D3 = Object.assign(clone(D2), { note: { id: 'note', t: [[String(n), 'a'], [` part${n === 1 ? '' : 's'} of ${T(ev)}`, '']] } });
    const steps = [{ say: `The whole is ${Yy(e(t))}. Each part is ${Oo(e(ev))}.`, D: D1 }];
    if (few) steps.push({ say: `Count in ${ef ? te(ev) : nfmt(M.N.e)}s up to ${te(t)}: ${line()}.`, D: D2 });
    else steps.push({ say: `${n1} parts of ${te(ev)} are ${te(ps[0])}. ${n2} more ${n2 === 1 ? 'part makes' : 'parts make'} ${te(t)}.`, D: big({ t: Bt(t), st: '' }) });
    steps.push({ say: `${few && n > 1 ? line() + '. ' : ''}That is ${Ay(n)} ${pw && unitless && !ef ? (n === 1 ? ONES[num(ev)] || 'part' : pw) : n === 1 ? 'part' : 'parts'}. ${te(t)} ÷ ${te(ev)} = ${Ay(n)}.` + TK.EQ.end(`${n} × ${te(ev)} = ${te(t)}.`, `${B(n)} ${pw && unitless && !ef ? pw : 'parts of ' + e(ev)} make ${B(e(t))}.`), D: D3 });
    return { steps, eq: done => TK.EQ.g(T(t)) + TK.EQ.op('/') + TK.EQ.g(T(ev)) + '<span class="eq-op">=</span>' + TK.EQ.a(String(n), done) };
  }
  function fsPlan(M) {
    const { a, b, k, D, AA, m } = M, n = M.G, tv = `${a}/${b}`;
    const cells = (dd, shade, col) => Array.from({ length: dd }, (_, i) => ({ id: `c${dd}_${i}`, u: 1, f: i < shade ? (col ? col(i) : 'o') : 'w', t: '', st: '' }));
    const steps = [];
    const D1 = { rows: [{ id: 'r0', segs: cells(b, a) }], note: { id: 'note', t: [[`${a} ${fname(b, a)} shaded`, '']] } };
    steps.push({ say: `${Yy(tv)} is ${a} ${fname(b, a)}.`, D: D1 });
    if (k > 1) steps.push({ say: `${a} ${fname(b, a)} will not share into ${n}. Split every ${fname(b, 1)} into ${k}: ${Yy(`${AA}/${D}`)}, ${AA} ${fname(D, AA)}.`, D: { rows: [{ id: 'r0', segs: cells(D, AA) }], note: { id: 'note', t: [[`${AA} ${fname(D, AA)} shaded`, '']] } } });
    const grp = i => alt(Math.floor(i / m));
    const brs = st => Array.from({ length: n }, (_, j) => ({ id: 'br' + j, r: 0, a: j * m, b: j * m + m - 1, t: st === 'a' ? M.ans : '?', st }));
    const D2 = { rows: [{ id: 'r0', segs: cells(D, AA, grp) }], braces: brs('q'), note: { id: 'note', t: [[`${AA} ${fname(D, AA)} shared into ${n} equal groups`, '']] } };
    const D3 = Object.assign(clone(D2), { braces: brs('a') });
    steps.push({ say: `Share the ${AA} ${fname(D, AA)} into ${Yy(n)} equal groups.`, D: D2 });
    steps.push({ say: `Each group gets ${Ay(`${m} ${fname(D, m)}`)}: ${esc(tv)} ÷ ${n} = ${Ay(esc(M.ans))}.` + TK.EQ.end(`${n} groups of ${m} ${fname(D, m)} make ${AA} ${fname(D, AA)}.`, `${B(a)} ${fname(b, a)} shared by ${B(n)} is ${B(m)} ${fname(D, m)}.`), D: D3 });
    return { steps, eq: done => TK.EQ.g(tv) + TK.EQ.op('/') + TK.EQ.g(String(n)) + '<span class="eq-op">=</span>' + TK.EQ.a(M.ans, done) };
  }
  /* ---- two steps and more (21 Dec): when one bar does not tell the whole story. Each plan below is a row of pictures the
     class already knows: find the first ? (its answer is a bold number), then find the last ? (blue) */
  const mk = (kind, V, ask, o) => { const N = {}; Object.keys(V).forEach(k => { N[k] = num(V[k]); }); return Object.assign({ kind, V, N, ask, ans: V[ask], unit: '', labels: null, text: '', G: kind === 'eq' ? N.g : 0 }, o || {}); };
  const mPw = (parts, w, ask, o) => mk('pw', Object.assign({ w }, ...parts.map((p, i) => ({ ['p' + i]: p }))), ask, o);
  const mEq = (g, e, ask, o) => mk('eq', { t: round(g * e, 6), e, g }, ask, o);
  const mCmp = (big, small, ask, o) => mk('cmp', { b0: big, b1: small, d: round(big - small, 6) }, ask, Object.assign({ big: 'b0', small: 'b1' }, o));
  const planOf = M => { const X = texts(M); return M.kind === 'pw' ? pwPlan(M, X) : M.kind === 'cmp' ? cmpPlan(M, X) : eqPlan(M, X); };
  // the first part of a two-step plan: its answer is not the story's answer yet (bold, not blue), no Why
  function soft(st) {
    return { say: st.say.split('<span class="dm-whyl"')[0].replace(/dm-a"/g, 'dm-k" style="font-weight:700"'), D: JSON.parse(JSON.stringify(st.D).replace(/"st":"[aA]"/g, '"st":""').replace(/"c":"a"/g, '"c":"k"').replace(/,"a"\]/g, ',""]')) };
  }
  const chain = (M1, M2, eq, tail) => { const a = planOf(M1).steps, b = planOf(M2).steps, steps = [soft(a[0]), soft(a[a.length - 1])].concat(b.length > 2 ? b.slice(1) : b); if (tail) steps[steps.length - 1].say = tail(steps[steps.length - 1].say); return { steps, eq }; };
  const Eg = v => TK.EQ.g(typeof v === 'number' ? nfmt(v) : v), Ea = (v, d) => TK.EQ.a(typeof v === 'number' ? nfmt(v) : v, d), Eo = o => TK.EQ.op(o), Eis = '<span class="eq-op">=</span>', Ew = x => `<span class="eq-w">${x}</span>`;
  const F = v => esc(nfmt(v));
  // 47 + 74 = 46 + ?, 68 − 54 = 67 − ?, 563 − 99 = ? − 100: both sides are equal
  function samePlan(a, op, b, c, d, askC) {
    const m = op === '-', v = m ? a - b : a + b, x = askC ? c : d, eq = done => Eg(a) + Eo(op) + Eg(b) + Eis + (askC ? Ea(c, done) : Eg(c)) + Eo(op) + (askC ? Eg(d) : Ea(d, done));
    const s = (id, u, f, t, st, dash) => ({ id, u, f, t, st: st || '', dash: !!dash });
    if (!m) {
      const r1 = { id: 'r0', segs: [s('s0', a, 'o', nfmt(a)), s('s1', b, 'g', nfmt(b))] }, r2 = (st, t) => ({ id: 'r1', segs: [s('t0', c, 'o', nfmt(c)), s('t1', d, 'g', t, st)] }), br = { id: 'br0', r: 0, a: 0, b: 1, t: nfmt(v), st: '' };
      return { steps: [{ say: `One side is ${Oo(F(a))} + ${Gg(F(b))}.`, D: { rows: [r1], scale: v } }, { say: `Add them: ${F(a)} + ${F(b)} = ${B(F(v))}. The other side is ${B(F(v))} too.`, D: { rows: [r1], braces: [br], scale: v } },
        { say: `The other side has ${Oo(F(c))} and the ?. The 2 bars are the same length.`, D: { rows: [r1, r2('q', '?')], braces: [br], scale: v } },
        { say: `${F(v)} − ${F(c)} = ${Ay(F(d))}.` + TK.EQ.end(a === c ? 'The = sign means both sides have the same value.' : `${F(c)} is ${F(Math.abs(c - a))} ${c > a ? 'more' : 'less'} than ${F(a)}, so the other part is ${F(Math.abs(c - a))} ${c > a ? 'less' : 'more'}.`, `Both sides are ${B(F(v))}. The ? is ${B(F(d))}.`), D: { rows: [r1, r2('a', nfmt(d))], braces: [br], scale: v } }], eq };
    }
    const big = Math.max(a, c), r1 = { id: 'r0', name: nfmt(a), segs: [s('s0', b, 'g', nfmt(b)), s('s1', v, 'o', nfmt(v))] }, r1q = { id: 'r0', name: nfmt(a), segs: [s('s0', b, 'g', nfmt(b)), s('s1', v, 'o', '')] };
    const r2 = (n, t, st) => ({ id: 'r1', name: n, segs: [s('t0', d, 'g', t, st), s('t1', v, 'o', nfmt(v))] });
    return { steps: [{ say: `One side: start with ${Yy(F(a))}, take away ${Gg(F(b))}.`, D: { rows: [r1q], scale: big } }, { say: `${F(a)} − ${F(b)} = ${B(F(v))}. The other side is ${B(F(v))} too.`, D: { rows: [r1], scale: big } },
      { say: askC ? `The other side takes away ${Gg(F(d))} and has ${B(F(v))} left. The start is the ?` : `The other side starts with ${Yy(F(c))} and has ${B(F(v))} left. The part taken away is the ?`, D: { rows: [r1, askC ? r2('?', nfmt(d)) : r2(nfmt(c), '?', 'q')], scale: big } },
      { say: (askC ? `${F(v)} + ${F(d)} = ` : `${F(c)} − ${F(v)} = `) + `${Ay(F(x))}.` + TK.EQ.end('The = sign means both sides have the same value.', `Both sides are ${B(F(v))}. The ? is ${B(F(x))}.`), D: { rows: [r1, askC ? r2(nfmt(c), nfmt(d)) : r2(nfmt(c), nfmt(d), 'a')], scale: big } }], eq };
  }
  // a/b of N (left: the rest of N)
  function fracOf(a, b, N, unit, left) {
    const p = round(N / b, 6), R = left ? N - a * p : a * p, X = texts({ unit }), t = v => X.e(v), bt = v => X.Bt(v), pn = fname(b, 1);
    const cells = f => Array.from({ length: b }, (_, i) => ({ id: 's' + i, u: 1, f: f === 2 && i >= a ? (left ? 'g' : 'w') : f && i < a ? 'o' : 'w', t: f === 1.5 || f === 2 ? bt(p) : '', st: '' })), br = { id: 'br0', r: 0, a: 0, b: b - 1, t: bt(N), st: '' };
    const cnt = Array.from({ length: a }, (_, i) => X.te((i + 1) * p)).join(', '), un = (from, to, st) => [];
    const D1 = { rows: [{ id: 'r0', segs: [{ id: 'blank', u: b, f: 'w', t: '', st: '' }] }], braces: [Object.assign({}, br, { b: 0 })], scale: b };
    const D2 = { rows: [{ id: 'r0', segs: cells(0) }], braces: [br], scale: b, note: { id: 'nt1', t: [[`${b} equal parts`, '']] } }, D3 = { rows: [{ id: 'r0', segs: cells(1.5).map(c => Object.assign(c, { f: 'w' })) }], braces: [br], scale: b, note: { id: 'nt2', t: [[`1 part is ${bt(p)}`, '']] } };
    const D4 = { rows: [{ id: 'r0', segs: cells(2) }], braces: [br], scale: b, note: { id: 'nt3', t: left ? [[`${b - a} part${b - a > 1 ? 's' : ''} left: `, ''], [bt(R), 'a']] : [[`${a} part${a > 1 ? 's' : ''}: `, ''], [bt(R), 'a']] } };
    void un;
    return { steps: [{ say: `The whole is ${Yy(t(N))}.`, D: D1 }, { say: `The bottom number is ${b}. Cut the bar into ${B(b)} equal parts.`, D: D2 }, { say: `Find 1 part: ${X.te(N)} ÷ ${b} = ${B(X.te(p))}.`, D: D3 },
      { say: left ? `${a} of the ${b} parts are used. ${b - a} ${b - a > 1 ? 'parts are' : 'part is'} left: ${b - a} × ${X.te(p)} = ${Ay(X.te(R))}.` + TK.EQ.end(`${a}/${b} of ${X.te(N)} is ${X.te(a * p)}, and ${X.te(N)} − ${X.te(a * p)} = ${X.te(R)}.`, `${B(b - a)} parts of ${B(X.te(p))} is ${B(X.te(R))}.`)
        : `Take ${B(a)} ${a > 1 ? 'parts' : 'part'}${a > 1 && a < 7 ? `: ${cnt.replace(/, [^,]*$/, '')}, ${X.te(R)}` : ''}. ${a}/${b} of ${X.te(N)} = ${Ay(X.te(R))}.` + TK.EQ.end(`Divide by the bottom number, then multiply by the top number.`, `${B(a + '/' + b)} of ${B(X.te(N))} is ${B(X.te(R))}.`), D: D4 }],
    eq: left ? done => Eg(N) + Eo('-') + Ew(`${a}/${b} of it`) + Eis + Ea(R, done) : done => Eg(`${a}/${b}`) + Ew('of') + Eg(N) + Eis + Ea(R, done) };
  }
  // a/b of the whole is p: find the whole
  function wholeOf(a, b, p, unit) {
    const q = round(p / a, 6), W = round(q * b, 6), X = texts({ unit }), bt = v => X.Bt(v), te = v => X.te(v);
    const cells = f => Array.from({ length: b }, (_, i) => ({ id: 's' + i, u: 1, f: i < a ? 'o' : f > 1 ? 'g' : 'w', t: f > 1 || (f && i < a) ? bt(q) : '', st: '' })), b1 = { id: 'br1', r: 0, a: 0, b: a - 1, t: bt(p), st: '' }, bw = (t, st) => ({ id: 'br0', r: 0, a: 0, b: b - 1, t, st });
    return { steps: [{ say: `${Yy(`${a}/${b}`)} of the whole is ${Oo(X.e(p))}: ${a} of ${b} equal parts.`, D: { rows: [{ id: 'r0', segs: cells(0) }], braces: [b1], scale: b } }]
      .concat(a > 1 ? [{ say: `Find 1 part: ${te(p)} ÷ ${a} = ${B(te(q))}.`, D: { rows: [{ id: 'r0', segs: cells(1) }], braces: [b1], scale: b } }] : [])
      .concat([{ say: `Every part is ${B(te(q))}. The whole has ${B(b)} parts.`, D: { rows: [{ id: 'r0', segs: cells(2) }], braces: [bw('?', 'q')], scale: b } },
        { say: `${b} × ${te(q)} = ${Ay(te(W))}. The whole is ${Ay(X.e(W))}.` + TK.EQ.end(`All ${b} parts are the same size. So if we know 1 part, we know the whole.`, `${B(b)} parts of ${B(te(q))} is ${B(te(W))}.`), D: { rows: [{ id: 'r0', segs: cells(2) }], braces: [bw(bt(W), 'a')], scale: b } }]),
    eq: done => Eg(`${a}/${b}`) + Ew('of') + Ea(W, done) + Eis + Eg(p) };
  }
  // t ÷ e with some left over; up: the ones left over need one more
  function remPlan(t, e, up) {
    const q = Math.floor(t / e), r = t - q * e, id = i => 's' + i;
    const full = q <= 8 ? Array.from({ length: q }, (_, i) => ({ id: id(i), u: 1, f: alt(i), t: nfmt(e), st: '' })) : [0, 1, 2].map(i => ({ id: id(i), u: 1, f: alt(i), t: nfmt(e), st: '' })).concat([{ id: 'sdots', u: 1.4, f: 'n', t: '…', st: '' }, { id: id(q - 1), u: 1, f: alt(q - 1), t: nfmt(e), st: '' }]);
    const ru = Math.max(0.55, r / e), L = (st, ex) => [{ id: 'sr', u: ru, f: 'w', dash: true, t: nfmt(r), st: st || '' }], n = full.length, sc = full.reduce((a, x) => a + x.u, 0) + ru, br = { id: 'br0', r: 0, a: 0, b: n, t: nfmt(t), st: '' };
    const D1 = { rows: [{ id: 'r0', segs: [full[0], { id: 'rest', u: sc - 1, f: 'w', dash: true, t: '', st: '' }] }], braces: [Object.assign({}, br, { b: 1 })], scale: sc };
    const D2 = { rows: [{ id: 'r0', segs: full.concat([{ id: 'sr', u: ru, f: 'w', dash: true, t: '?', st: 'q' }]) }], braces: [br], scale: sc, note: { id: 'nt1', t: [[`${nfmt(q)} full group${q > 1 ? 's' : ''} of ${nfmt(e)}`, '']] } };
    const D3 = { rows: [{ id: 'r0', segs: full.concat(L()) }], braces: [br], scale: sc, note: { id: 'nt2', t: [[`${nfmt(q)} full, ${nfmt(r)} left over`, '']] } }, D4 = clone(D3); D4.note = { id: 'nt3', t: up ? [[`${nfmt(q)} full and 1 more: `, ''], [nfmt(q + 1), 'a']] : [[nfmt(q), 'a'], [' full, ', ''], [nfmt(r), 'a'], [' left over', '']] };
    return { steps: [{ say: `The whole is ${Yy(F(t))}. Each group has ${Oo(F(e))}.`, D: D1 }, { say: `${F(q)} full groups: ${F(q)} × ${F(e)} = ${B(F(q * e))}. One more ${F(e)} is too many.`, D: D2 }, { say: `Left over: ${F(t)} − ${F(q * e)} = ${B(F(r))}.`, D: D3 },
      { say: up ? `The ${F(r)} left over ${r === 1 ? 'needs' : 'need'} 1 more group: ${F(q)} + 1 = ${Ay(F(q + 1))}.` + TK.EQ.end(`${F(q)} groups is not enough: it is only ${F(q * e)}.`, `${B(F(q))} full, and 1 more. ${B(F(q + 1))}.`) : `${F(t)} ÷ ${F(e)} is ${Ay(F(q))} full groups and ${Ay(F(r))} left over.` + TK.EQ.end(`${F(q)} × ${F(e)} + ${F(r)} = ${F(t)}.`, `${B(F(q))} full groups, ${B(F(r))} left over.`), D: D4 }],
    eq: up ? done => Eg(t) + Eo('/') + Eg(e) + Eis + (done ? Ew(`${nfmt(q)} r ${nfmt(r)}, so`) : '') + Ea(q + 1, done) : done => Eg(t) + Eo('/') + Eg(e) + Eis + Ea(`${nfmt(q)} r ${nfmt(r)}`, done) };
  }
  // the words with every measure in the bar's unit (QR 2 and 40 dh: 240 dh; 2 L: 2,000 mL)
  function oneUnit(t, vals) {
    const notes = [], hit = v => vals.some(x => near(x, v)), nn = s => +String(s).replace(/,/g, '');
    let x = String(t).replace(/(\d+) kg(?: and)? (\d+) g\b/g, (m, a, b) => { const v = +a * 1000 + +b; if (!hit(v)) return m; notes.push([`${a} kg ${b} g`, `${nfmt(v)} g`]); return v + ' g'; }).replace(/QR ?(\d+) ?and ?(\d+) ?dh/g, (m, a, b) => { const v = +a * 100 + +b; if (!hit(v)) return m; notes.push([`QR ${a} and ${b} dh`, `${nfmt(v)} dh`]); return v + ' dh'; }).replace(/QR (\d+)(?![\d.])/g, (m, a) => { const v = +a * 100; if (!hit(v) || !/dh/.test(t)) return m; notes.push([`QR ${a}`, `${nfmt(v)} dh`]); return v + ' dh'; });
    x = x.replace(/(\d+(?:\.\d+)?) ?(kg|L|liters?|km|m|yards?|feet)\b(?!²)/gi, (m, a, u) => { const o = { kg: [1000, 'g'], l: [1000, 'mL'], liter: [1000, 'mL'], liters: [1000, 'mL'], km: [1000, 'm'], m: [100, 'cm'] }[u.toLowerCase()]; if (!o) return m; const v = round(nn(a) * o[0], 6); if (!hit(v)) return m; notes.push([`${a} ${u}`, `${nfmt(v)} ${o[1]}`]); return v + ' ' + o[1]; });
    return { x, notes: notes.filter((n, i) => notes.findIndex(q => q[0] === n[0]) === i) };
  }
  function moreModel(S0, P) {
    const T = S0 && S0.T; if (!T) return null;
    // "Write it in words": the answer is the sentence ("Subtract 6 from 15, then multiply by 2."), its numbers are the problem's own
    const say = P && /^(?:add|subtract|multiply|divide)\b.*\bthen\b/i.test(P.work || '') ? P.work : '';
    const pt = String((P && P.text) || '').replace(/MMake it.*?KKnow it/, ' ') + (say && ' ' + say), story = S0.story || '', st = (/\d/.test(story) ? story : pt).replace(/(\d),(?=\d{3}(?!\d))/g, '$1').replace(/\s+/g, ' '), all = (pt + ' ' + story + (P && P.work ? ' ' + P.work : '')).replace(/(\d),(?=\d{3}(?!\d))/g, '$1').replace(/\s+/g, ' ');
    const A = (say ? [] : (P && P.ans) || []).map(Number).filter(Number.isFinite), hasA = v => A.some(a => near(a, v)), lands = v => !A.length || hasA(v);
    const kind = kindOf(T.mode), V = {}, Q = {}; T.items.forEach(x => { V[x.k] = num(x.v); Q[x.k] = !!x.q || isQ(x.v); });
    const body = /\?/.test(st) ? st.slice(0, st.lastIndexOf('?') + 1) : st.replace(/((?:Find|Work out)[^.]*\.).*$/, '$1'), said = v => fin(v) && new RegExp(`(?<![\\d.])${String(v).replace('.', '\\.')}(?![\\d]|\\.\\d)`).test(body), unit = S0.unit || T.unit || '';
    let m;
    // the numbers are only in the picture ("Find the missing part."): the bar's own numbers
    if (kind === 'pw' && !/\d/.test(story) && /missing part|\bfind [a-z]\b/i.test(story)) {
      const ks = Object.keys(V), qk = ks.filter(k => Q[k]), ps = ks.filter(k => k[0] === 'p');
      if (qk.length === 1 && qk[0] !== 'w' && ps.length > 1 && ks.every(k => fin(V[k]) && V[k] > 0) && near(ps.reduce((s, k) => s + V[k], 0), V.w) && (!A.length || near(A[A.length - 1], V[qk[0]]))) { const M0 = mPw(ps.map(k => V[k]), V.w, qk[0], { unit }), r0 = M0 && planOf(M0); return r0 && r0.steps ? r0 : null; }
    }
    // both sides equal
    const sq = all.replace(/[□△▢_]+/g, ' _ ').replace(/(\d)\s*([+−–-])\s*(?=\d)/g, '$1 $2 ');
    const re = /(?<![\d.])(\d+) ([+−–]) (\d+) = (?:(\d+) ([+−–])(?= *(?:_|$|[^\d\s]))|(?:_ )?\s*([+−–]) (\d+))/g;
    while ((m = re.exec(sq))) {
      const op = /\+/.test(m[2]) ? '+' : '-', a = +m[1], b = +m[3], v = op === '+' ? a + b : a - b; if (v <= 0 || (m[5] || m[6]) !== m[2] || +m[4] === a) continue;
      if (m[4]) { const c = +m[4], d = op === '+' ? v - c : c - v; if (d > 0 && c > 0 && lands(d)) return samePlan(a, op, b, c, d, false); }
      else { const d = +m[7], c = op === '+' ? v - d : v + d; if (op === '-' && d > 0 && lands(c)) return samePlan(a, op, b, c, d, true); if (op === '+' && c > 0 && lands(c)) return samePlan(a, '+', b, d, c, false); }
    }
    if (kind === 'eq') {
      // a fraction of the whole / the whole from a fraction
      if ((m = st.match(/(?<![\d.])(\d+)\s*\/\s*(\d+)/)) || (m = st.match(/(?<![\d.])(\d+) (halves|thirds|fourths|fifths|sixths|eighths|tenths)/i))) {
        let a = +m[1]; const b = +m[2] || { halves: 2, thirds: 3, fourths: 4, fifths: 5, sixths: 6, eighths: 8, tenths: 10 }[m[2].toLowerCase()], g = V.g, e = V.e, t = V.t;
        const fs = [...st.matchAll(/(?<![\d.])(\d+)\s*\/\s*(\d+)/g)].map(x => [+x[1], +x[2]]).filter(x => x[0] < x[1]);
        if (fs.length > 1 && fs.every(x => x[1] === b)) a = Math.max(...fs.map(x => x[0]));
        if (a < b && b <= 12 && !fs.some(x => x[1] !== b) && !/how much [a-z ]*(?:was|were)\b/i.test(st) && !/which is (?:more|greater)|which whole|half of/i.test(st)) {
          const rest = /\bleft\b|the rest|do not|not walk|how many adults/i.test(st), tt = fin(t) && said(t) ? t : fin(g * e) && said(g * e) ? g * e : (m = st.match(/\bof (?:QR )?(\d+)/)) ? +m[1]  : /whole|all of|full/i.test(body) ? NaN : numsOf(body.replace(/\d+\s*\/\s*\d+/g, ' ')).find(z => near(a * z / b, g * e) || near(z / b, e)) || NaN;
          if (fin(tt) && tt > b && Number.isInteger(tt / b) && (g === b || near(e, tt / b) || g === a) && !/of (?:a|the) number|the whole is \./i.test(st)) { const R = rest ? tt - a * tt / b : a * tt / b; if (lands(R)) return fracOf(a, b, tt, unit, rest); }
          else if (g === b && fin(e) && said(a * e) && !said(b * e)) return lands(b * e) ? wholeOf(a, b, round(a * e, 6), unit) : null;
        }
      }
      // groups with some left over
      if (fin(V.t) && fin(V.e) && Number.isInteger(V.t) && Number.isInteger(V.e) && V.e > 1 && V.t % V.e && !/\bcosts?\b|\bpay\b/i.test(st) && said(V.t) && said(V.e) && T.mode !== 'share') {
        const q = Math.floor(V.t / V.e), r = V.t % V.e, up = /\br\b/.test(String(T.ans)) ? false : near(num(T.ans), q + 1); if (q >= 1 && (/\br\b/.test(String(T.ans)) || up) && (lands(up ? q + 1 : q) || lands(V.t))) return remPlan(V.t, V.e, up);
      }
      // the mean: add, then share equally
      if (/\bmean\b/i.test(st) && (m = st.match(/\bmean\b.*?of (.*)/i))) { const L = (m[1].match(/\d+(?:\.\d+)?/g) || []).map(Number), S = L.reduce((x, y) => x + y, 0); let k = L.length; for (; k > 1; k--) if (near(L.slice(0, k).reduce((x, y) => x + y, 0), V.t) && k === V.g) break;
        if (k > 1 && lands(V.t / V.g)) { const Z = L.slice(0, k); void S; return chain(mPw(Z, V.t, 'w', { unit }), mEq(V.g, round(V.t / V.g, 6), 'e', { unit }), done => Ew('Mean of') + Z.map(Eg).join(Ew(',')) + Eis + Ea(round(V.t / V.g, 6), done), s => s.replace(/Each part is/, 'The mean is')); } }
    }
    if (kind === 'cmp') {
      const a = V.b0, b = V.b1, big = Math.max(a, b), sm = Math.min(a, b), d = round(big - sm, 6);
      if (!(sm > 0) || !(d > 0)) return null;
      const nm = k => { const l = String((T.items.find(x => x.k === k) || {}).label || '').trim(); return l && !/^[\d.,]/.test(l) && !/^(Bar \d+|[AB])$/.test(l) ? l[0].toUpperCase() + l.slice(1) : null; }, Lb = nm(a > b ? 'b0' : 'b1'), Ls = nm(a > b ? 'b1' : 'b0'), o = { unit, Lb, Ls, text: '' };
      // "24 is 6 times as many as 4"
      if ((m = (st + ' ' + (P && P.work || '')).match(/(\d+) is (\d+) times as (\w+) as (\d+)/i)) && +m[1] === +m[2] * +m[4] && +m[1] === big && +m[2] <= 12) { const M = { kind: 'tm', V: { b0: big, b1: sm, n: +m[2] }, N: { b0: big, b1: sm, n: +m[2] }, ask: 'b0', ans: big, unit, text: st, big: 'b0', small: 'b1', n: +m[2], Lb: null, Ls: null, G: +m[2] }, r = tmPlan(M, texts(M)); return { steps: r.steps, eq: done => Eg(big) + Eis + Ea(m[2], done) + Eo('*') + Ea(m[4], done) }; }
      // add or multiply: how many more, and how many times
      if (/in 2 ways/i.test(st) && said(big) && said(sm) && Number.isInteger(big / sm)) { const n = big / sm, M = { kind: 'tm', V: { b0: big, b1: sm, n }, N: { b0: big, b1: sm, n }, ask: 'n', ans: n, unit, text: st, big: 'b0', small: 'b1', n, Lb: null, Ls: null, G: n }, x = cmpPlan(mCmp(big, sm, 'd', { unit, text: '' }), texts({ unit })).steps, y = tmPlan(M, texts(M)).steps;
        return { steps: [soft(x[0]), soft(x[2]), y[1], Object.assign(y[2], { say: y[2].say.replace('The big bar has', `${big} is ${F(d)} more, and`) })], eq: done => Eg(big) + Eis + Eg(sm) + Eo('+') + Ea(d, done) + Eis + Eg(sm) + Eo('*') + Ea(n, done) }; }
      if (said(big) !== said(sm) && said(d) && /altogether|\bboth\b|in all|total|all =/i.test(st) && Lb && Ls) {      // the other one first, then all of it
        const ask = said(big) ? 'b1' : 'b0', S = round(a + b, 6); if (!lands(S)) return null;
        const cw = (st.match(/\b(longer|shorter|taller|heavier|lighter|more|fewer|less)\b/i) || ['', ''])[1];
        const first = said(big) ? big : sm, sec = said(big) ? sm : big;
        return chain(mCmp(big, sm, ask, Object.assign(o, { text: cw })), mPw([first, sec], S, 'w', { unit }), done => Eg(first) + Eo('+') + (done ? Eg(sec) : Ea(sec, false)) + Eis + Ea(S, done));
      }
      if (said(big) && said(sm) && lands(d) && /how many more|how much more|difference|how much further|more .* than .*\?/i.test(st) && !/times/i.test(st)) return planOf(mCmp(big, sm, 'd', Object.assign(o, { text: st })));
      return null;
    }
    if (kind === 'pw') {
      const ps = Object.keys(V).filter(k => k[0] === 'p'), qk = ps.filter(k => !said(V[k]) || Q[k]), w = V.w;
      // the other part, then the difference of the parts
      if (ps.length === 2 && fin(w)) {
        const kq = ps.find(k => Q[k]) , kk = ps.find(k => k !== kq);
        if (kq && fin(V[kk])) { const x = round(w - V[kk], 6), d = round(Math.abs(x - V[kk]), 6);
          if (x > 0 && d > 0 && /difference|how many more|how much more|more .* than .* are there/i.test(st) && (said(w) || !/\d/.test(st)) && (A.length ? hasA(d) : new RegExp(`(?<!\\d)${d}(?!\\d)`).test(all) || !A.length)) return chain(mPw([V[kk], x], w, 'p1', { unit }), mCmp(Math.max(x, V[kk]), Math.min(x, V[kk]), 'd', { unit, text: '' }), done => (x > V[kk] ? (done ? Eg(x) : Ea(x, false)) + Eo('-') + Eg(V[kk]) : Eg(V[kk]) + Eo('-') + (done ? Eg(x) : Ea(x, false))) + Eis + Ea(d, done)); }
        // "9,895 − 4,410 =": the check
        const B0 = ps.map(k => V[k]); if (B0.every(fin) && fin(w)) for (let i = 0; i < 2; i++) if (new RegExp(`(?<!\\d)${w} [−–-] ${B0[i]} =(?! *\\d)`).test(all) && lands(B0[1 - i])) return planOf(mPw(i ? B0 : [B0[1], B0[0]].reverse(), w, i ? 'p0' : 'p1', { unit }));
      }
    }
    // the bar is the second step: its whole comes from 2 numbers of the story (18 + 3 = 21, then 21 ÷ 3)
    const w0 = kind === 'eq' ? V.t : V.w;
    if (fin(w0) && !said(w0) && !(kind === 'pw' ? Q.w : Q.t)) {
      const L = numsOf(body), pr = []; L.forEach((x, i) => L.forEach((y, j) => { if (i < j) { if (near(x * y, w0)) pr.push(['*', x, y]); else if (near(x + y, w0)) pr.push(['+', x, y]); else if (near(x - y, w0)) pr.push(['-', x, y]); } }));
      const pt2 = all.match(new RegExp(`(?<![\\d.])(\\d+) ([+−×]) (\\d+) = `)), OP0 = { '+': '+', '−': '-', '×': '*' };
      const g = pt2 && pr.find(z => z[0] === OP0[pt2[2]] && [z[1], z[2]].includes(+pt2[1])) || (pr.length === 1 ? pr[0] : null);
      if (g && L.length === 3) {
        const [o, x, y] = g, M0 = o === '*' ? (x <= 60 ? mEq(x, y, 't', { unit }) : null) : o === '+' ? mPw([x, y], w0, 'w', { unit }) : mPw([y, w0], x, 'p1', { unit }), xs = `${F(x)} ${o === '*' ? '×' : o === '+' ? '+' : '−'} ${F(y)}`;
        if (M0 && kind === 'eq') { const e2 = Q.g || !said(V.g), c2 = e2 ? V.e : V.g, z = round(w0 / c2, 6); if (said(c2) && Number.isInteger(z) && lands(z)) return chain(M0, e2 ? mEq(z, V.e, 'g', { unit }) : mEq(V.g, z, 'e', { unit }), done => Ew(o === '*' ? xs : `(${xs})`) + Eo('/') + Eg(c2) + Eis + Ea(z, done)); }
        else if (M0) { const kn = Object.keys(V).filter(k => k[0] === 'p' && !Q[k] && said(V[k])); if (kn.length === 1 && Object.keys(V).length === 3) { const c2 = V[kn[0]], z = round(w0 - c2, 6); if (z > 0 && lands(z)) return chain(M0, mPw([c2, z], w0, 'p1', { unit }), done => Ew(xs) + Eo('-') + Eg(c2) + Eis + Ea(z, done)); } }
      }
      return null;
    }
    // "3 toys at QR 8 each ... the money left": the same part again and again
    if (kind === 'pw' && said(V.w)) {
      const kq = Object.keys(V).filter(k => k[0] === 'p' && Q[k]), kn = Object.keys(V).filter(k => k[0] === 'p' && !Q[k]), n = kn.length, v = V[kn[0]];
      if (kq.length === 1 && n > 1 && kn.every(k => near(V[k], v)) && said(v) && said(n)) { const s = round(n * v, 6), z = round(V.w - s, 6); if (z > 0 && lands(z)) return chain(mEq(n, v, 't', { unit }), mPw([s, z], V.w, 'p1', { unit }), done => Eg(V.w) + Eo('-') + Ew(`${n} × ${F(v)}`) + Eis + Ea(z, done)); }
    }
    if (/\d\s*\/\s*\d/.test(body)) return null;      // a story with a fraction is not two plain steps
    // step 1 of 2: the bar's own ?, then one more number of the story
    let a, b, R, M1, op1;
    if (kind === 'pw') { const ps = Object.keys(V).filter(k => k[0] === 'p'); if (Q.w || !said(V.w)) { const L = ps.map(k => V[k]); if (!L.every(v => fin(v) && v > 0 && said(v))) return null; R = L.reduce((x, y) => x + y, 0); if (L.length !== 2) return null; [a, b] = L; op1 = '+'; M1 = mPw(L, R, 'w', { unit }); }
      else { const kq = ps.filter(k => Q[k] || !said(V[k])); if (kq.length !== 1 || ps.length !== 2) return null; a = V.w; b = V[ps.find(k => k !== kq[0])]; if (!said(a) || !said(b)) return null; R = round(a - b, 6); op1 = '-'; M1 = mPw([b, R], a, 'p1', { unit }); } }
    else if (kind === 'eq') { if (!said(V.t) && said(V.g) && said(V.e)) { a = V.g; b = V.e; R = round(a * b, 6); op1 = '*'; M1 = mEq(a, b, 't', { unit }); } else if (said(V.t) && said(V.g) && Number.isInteger(V.t / V.g)) { a = V.t; b = V.g; R = a / b; op1 = '/'; M1 = mEq(b, R, 'e', { unit }); } else return null; }
    if (!(R > 0) || !Number.isInteger(a) || a > 60 && op1 === '*') return null;
    const rest = numsOf(body.replace(/(\d+)\.\s+[A-Z]/g, ' ')).filter((v, i, L) => { const used = [a, b]; void used; return true; }), left = rest.slice(); [a, b].forEach(v => { const i = left.findIndex(x => near(x, v)); if (i >= 0) left.splice(i, 1); });
    const extra = [...new Set(left)].filter(v => !near(v, R) && !near(v, a) && !near(v, b));
    let c = null, op2 = null;
    const words = st.match(/then (?:multiply (?:by|it by) (\d+)|divide (?:by|it by) (\d+)|double it|subtract (\d+)|add (\d+))/i), OP = { '+': '+', '−': '-', '–': '-', '×': '*', '÷': '/' };
    if (words) { c = +(words[1] || words[2] || words[3] || words[4] || 2); op2 = words[1] || /double/i.test(words[0]) ? '*' : words[2] ? '/' : words[3] ? '-' : '+'; }
    else if ((m = st.match(/^\((\d+) [+−–] (\d+)\) ([×÷]) (\d+) =/)) && +m[1] === a && +m[2] === b) { c = +m[4]; op2 = OP[m[3]]; }
    else if ((m = all.match(new RegExp(`(?:\\bn|(?<!\\d)${R}|= _*) ?([−–×÷+]) (\\d+) =`))) && extra.includes(+m[2])) { c = +m[2]; op2 = OP[m[1]]; }
    else if (extra.length === 1) {
      c = extra[0]; const can = [['-', R - c], ['*', R * c], ['/', R / c], ['+', R + c]].filter(([o, v]) => v > 0 && (Number.isInteger(round(v, 6)) || o !== '/') && hasA(v) && ![a, b, c, R].some(z => near(z, v)));
      if (can.length === 1) op2 = can[0][0]; else if (!A.length && /\bleft\b|gives? out|empty/i.test(st) && R > c) op2 = '-'; else if (!A.length && /shared? .*equally|each .* get/i.test(st) && R % c === 0) op2 = '/'; else return null;
    } else return null;
    const Z = round(op2 === '-' ? R - c : op2 === '+' ? R + c : op2 === '*' ? R * c : R / c, 6); if (!(Z > 0) || c <= 0) return null;
    const ex = op2 === '*' || op2 === '/' ? (op1 === '*' || op1 === '/' ? `${F(a)} ${op1 === '*' ? '×' : '÷'} ${F(b)}` : `(${F(a)} ${op1 === '+' ? '+' : '−'} ${F(b)})`) : `${F(a)} ${op1 === '*' ? '×' : op1 === '/' ? '÷' : op1 === '+' ? '+' : '−'} ${F(b)}`, sg = { '+': '+', '-': '−', '*': '×', '/': '÷' };
    const isEx = /expression/i.test(st), full = `${ex} ${sg[op2]} ${F(c)}`, tail = isEx ? s => s.replace('<span class="dm-whyl">', ` The expression is ${Ay(full)}.<span class="dm-whyl">`) : null;
    const eq = isEx ? done => Ea(full, done) + Eis + Ea(Z, done) : done => Ew(ex) + Eo(sg[op2]) + Eg(c) + Eis + Ea(Z, done);
    if (op2 === '/' && !Number.isInteger(Z)) { const q = Math.floor(R / c), up = hasA(q + 1) || /needed|need\b/i.test(st), r = remPlan(R, c, up), s1 = planOf(M1).steps; if (!Number.isInteger(R) || q < 1 || !lands(up ? q + 1 : q)) return null; return { steps: [soft(s1[0]), soft(s1[s1.length - 1])].concat(r.steps.slice(1)), eq: up ? done => Ew(ex) + Eo('/') + Eg(c) + Eis + (done ? Ew(`${q} r ${R - q * c}, so`) : '') + Ea(q + 1, done) : done => Ew(ex) + Eo('/') + Eg(c) + Eis + Ea(`${q} r ${R - q * c}`, done) }; }
    if (!isEx && !lands(Z)) return null;
    // "12 candies in a bag … 9 of the 16 bags are eaten": what is left is 7 bags, so 7 groups of 12 candies
    const per = op2 === '*' && Number.isInteger(R) && R <= 60 && st.match(/(?<![\d.])(\d+) (\w+) (?:in|on) (?:a|an|each|every|one|1) (\w+)/i), grp = per && +per[1] === c && new RegExp(`(?<!\\d)${F(a)} ${per[3]}`, 'i').test(st);
    const M2 = grp ? mEq(R, c, 't', { unit: per[2] }) : op2 === '-' ? mPw([c, Z], R, 'p1', { unit }) : op2 === '+' ? mPw([R, c], Z, 'w', { unit }) : op2 === '/' ? mEq(c, Z, 'e', { unit }) : Number.isInteger(c) && c <= 60 ? mEq(c, R, 't', { unit }) : null;
    return M2 ? chain(M1, M2, eq, tail) : null;
  }
  function kgDemo(ctx, P, S0, kg) {
    const it = S0.T.items; if (kindOf(S0.T.mode) !== 'pw' || it.some(x => !x.q && !isQ(x.v) && kg(x.v) == null)) return null;
    it.forEach(x => { x.v = isQ(x.v) ? null : kg(x.v); });
    const q = it.filter(x => x.q || x.v == null), w = it.find(x => x.k === 'w'), ps = it.filter(x => x.k[0] === 'p'); if (q.length !== 1 || !w || ps.length < 2) return null;
    const sum = ps.filter(x => x !== q[0]).reduce((a, x) => a + x.v, 0), z = q[0] === w ? sum : w.v - sum; if (!(z > 0)) return null;
    const A = ((P && P.ans) || []).map(Number); if (A.length && !(A.some(a => near(a, Math.floor(z / 1000))) && (z % 1000 === 0 || A.some(a => near(a, z % 1000))))) return null;
    const vals = it.map(x => x === q[0] ? z : x.v), c = oneUnit(((P && P.text) || '') + ' ' + (S0.story || ''), vals); if (it.some(x => x !== q[0] && !inText(x.v, c.x))) return null;
    // a story with one more number of its own is not this bar
    if (numsOf(oneUnit(S0.story || '', vals).x).some(n => !vals.some(v => near(v, n)))) return null;
    const nm = v => `${Math.floor(v / 1000)} kg${v % 1000 ? ` ${v % 1000} g` : ''}`, M = mPw(ps.map(x => x === q[0] ? z : x.v), w === q[0] ? z : w.v, q[0].k, { unit: 'g' }), r = M && planOf(M); if (!r || r.steps.length < 2 || r.steps.length > 5) return null;
    const uses = it.filter(x => x !== q[0] && x.v >= 1000).map(x => `${nm(x.v)} = ${B(nfmt(x.v) + ' g')}`), l = r.steps[r.steps.length - 1];
    r.steps[0] = { say: `Use one unit: ${uses.join(', ')}. ` + r.steps[0].say, D: r.steps[0].D };
    if (z >= 1000) l.say = l.say.replace('<span class="dm-whyl">', ` That is ${Ay(nm(z))}.<span class="dm-whyl">`);
    return { steps: frameSteps(r.steps), eq: r.eq };
  }
  /* ---- the last kinds (22 Dec): the lesson's own working read as sums, inverse checks, a fact used again, 3 × (a sum) and the
     sum, calculations compared without working them out, times as large, a fraction of an amount */
  const FQ = () => { const el = TK.probEl && TK.probEl(); if (!el || !TK.FracShow) return null; const Q = TK.FracShow.read(el), z = t => String(t || '').replace(/★+/g, ' ').replace(/(\d),(?=\d{3}(?!\d))/g, '$1').replace(/[−–]/g, '-').replace(/\s+/g, ' ').trim(); return { q: z(Q.q), A: z(Q.A), pic: Q.pic.map(z) }; };
  const addTail = (r, t) => { const l = r.steps[r.steps.length - 1]; l.say = l.say.replace('<span class="dm-whyl"', ` ${t}<span class="dm-whyl"`); return r; };
  const OPS = { '+': '+', '-': '−', '×': '×', '÷': '÷' }, opE = { '+': '+', '-': '-', '×': '*', '÷': '/' };
  // "12 × 85 = 1020", "QR 480 - QR 24 = QR 456", "0.56 + 1.12 + 0.975 = 2.655 m": [{ op, n: [..], r, u }]
  function sumsIn(t) {
    const out = [], N = '(?:QR )?\\[?(\\d+(?:\\.\\d+)?)\\]?(?: (?:cm|mm|m|km|g|kg|mL|L)\\b)?', re = new RegExp(`(?:([A-Z][a-z]+)[^.:;=\\d]*(?:=|:) )?${N}((?: [-+×÷] ${N})+) = ${N}(?: ([a-zA-Z]+))?`, 'g'); let m;
    while ((m = re.exec(t))) { const all = m[0].slice(m[0].indexOf(m[1] ? (/[=:]/.exec(m[0]) || [''])[0] : '') + (m[1] ? 1 : 0)), lhs = all.slice(0, all.lastIndexOf('=')), ops = [...lhs.matchAll(/ ([-+×÷]) /g)].map(x => x[1]), n = (lhs.match(/\d+(?:\.\d+)?/g) || []).map(Number), r = +(all.slice(all.lastIndexOf('=')).match(/\d+(?:\.\d+)?/) || [])[0];
      if (new Set(ops).size !== 1 || n.length !== ops.length + 1 || (n.length > 2 && ops[0] !== '+')) return null; const v = ops[0] === '+' ? n.reduce((a, b) => a + b, 0) : ops[0] === '-' ? n[0] - n[1] : ops[0] === '×' ? n[0] * n[1] : n[0] / n[1]; if (!near(round(v, 6), r)) return null; out.push({ op: ops[0], n, r, name: m[1] || '', u: (all.slice(all.lastIndexOf('=')).match(/\d (cm|mm|m|km|g|kg|mL|L)\b/) || [])[1] || (/= (?:\[)?QR/.test(all) ? 'QR' : '') }); }
    return out;
  }
  function modelFor(s, unit) {
    const [a, b] = s.n, o = { unit: s.u || unit || '' }; if (!(s.r > 0) || s.n.some(x => !(x > 0))) return null;
    if (s.op === '+') return s.n.length < 6 ? mPw(s.n, s.r, 'w', o) : null; if (s.op === '-') return mPw([b, s.r], a, 'p1', o);
    if (s.op === '÷') return Number.isInteger(b) && b < 61 && b > 1 ? mEq(b, s.r, 'e', o) : null;
    const g = Number.isInteger(a) && a < 61 && a > 1 ? a : Number.isInteger(b) && b < 61 && b > 1 ? b : null; return g ? mEq(g, g === a ? b : a, 't', o) : null;
  }
  const sumT = s => s.n.map(F).join(` ${OPS[s.op]} `);
  function working(L, unit) {
    if (!L || !L.length || L.length > 3) return null; const Ms = L.map(s => modelFor(s, unit)); if (Ms.some(m => !m)) return null; const S = Ms.map(m => planOf(m).steps), k = L.length, z = L[k - 1], made = L.slice(0, -1).map(s => s.r);
    const steps = k === 1 ? S[0] : [soft(S[0][0])].concat(...S.slice(0, -1).map(x => soft(x[x.length - 1])), S[k - 1].slice(1)), left = made.slice();
    return { steps, eq: done => z.n.map(v => { const i = left.findIndex(x => near(x, v)); return i >= 0 && !done ? Ea(v, false) : Eg(v); }).join(Eo(opE[z.op])) + Eis + Ea(z.r, done) };
  }
  const sg = (id, u, f, t, st, dash) => ({ id, u, f, t: t == null ? '' : t, st: st || '', dash: !!dash });
  // a sum and its inverse: the 2 parts and the whole, then the sentences asked for
  function inverse(p, q, w, first, list, say3, eqT) {
    const row = { id: 'r0', segs: [sg('s0', p, 'o', nfmt(p)), sg('s1', q, 'g', nfmt(q))] }, br = { id: 'br0', r: 0, a: 0, b: 1, t: nfmt(w), st: '' }, D = { rows: [row], braces: [br] }, note = { id: 'note', t: [[list.length > 2 ? 'the same 3 numbers each time' : list.join('   and   '), 'a']] }, rule = { id: 'note', t: [['part + part = whole', 'b'], [' · ', ''], ['whole − part = part', 'b']] };
    return { steps: [{ say: `${first} The whole is ${Yy(F(w))}. The parts are ${Oo(F(p))} and ${Gg(F(q))}.`, D: { rows: [row] , braces: [br] } }, { say: 'Adding joins the parts. Subtracting takes 1 part away from the whole. One undoes the other.', D: Object.assign(clone(D), { note: rule }) },
      { say: say3 + TK.EQ.end('Adding and subtracting are inverses. They use the same 3 numbers.', `The ${B('whole')} take away a ${B('part')} is a ${B('part')}.`), D: Object.assign(clone(D), { note }) }], eq: done => Ew(eqT) + Ea(done ? list[0] : '', done) };
  }
  // calculations side by side: what is the same, what is different. how: 'sign' (2 of them) or 'most' (the greatest answer)
  function calcs(C, how, key) {
    const op = C[0].op, n = C.length; if (n < 2 || n > 4 || C.some(c => c.op !== op || !(c.a > 0 && c.b > 0) || (op === '-' && c.a <= c.b))) return null; const v = C.map(c => op === '+' ? c.a + c.b : c.a - c.b), sA = C.every(c => c.a === C[0].a), sB = C.every(c => c.b === C[0].b); if (!sA && !sB && how === 'sign') return null;
    const T2 = c => `${F(c.a)} ${OPS[op]} ${F(c.b)}`, L = C.map((c, i) => ({ c, i, v: v[i] })), top = L.slice().sort((a, b) => b.v - a.v), nm = ['A', 'B', 'C', 'D'], sc = op === '+' ? Math.max(...v) : Math.max(...C.map(c => c.a)), w = top[0].i, eq0 = near(top[0].v, top[1].v); if (eq0) return null;
    const R = f => C.map((c, i) => ({ id: 'r' + i, name: nm[i], segs: op === '+' ? (f ? [sg('a' + i, c.a, 'o', nfmt(c.a)), sg('b' + i, c.b, 'g', nfmt(c.b))] : [sg('a' + i, c.a, 'o', nfmt(c.a))]) : f ? [sg('a' + i, c.a - c.b, 'o', '?', 'q'), sg('b' + i, c.b, 'w', nfmt(c.b), '', true)] : [sg('a' + i, c.a, 'o', nfmt(c.a))] }));
    const names = C.map((c, i) => `${nm[i]}: ${T2(c)}`), same = sA ? `They all ${op === '+' ? 'have' : 'start with'} ${Oo(F(C[0].a))}.`.replace('all ', n === 2 ? 'both ' : 'all ') : sB ? `They all ${op === '+' ? 'add' : 'take away'} ${Gg(F(C[0].b))}.`.replace('all ', n === 2 ? 'both ' : 'all ') : 'Look at both parts of each bar.', sgn = v[0] > v[1] ? '&gt;' : '&lt;';
    const rule = op === '+' ? 'Add more and the total is greater.' : sA ? 'Take away more and less is left.' : 'Start with more and more is left.', big = C[w], diff = sA ? (op === '+' ? `${nm[w]} adds the most: ${F(big.b)}.` : `${nm[w]} takes away the least: ${F(big.b)}. So the most is left.`) : sB ? `${nm[w]} starts with the most: ${F(big.a)}.` : `${nm[w]} is the longest bar.`;
    const last = how === 'sign' ? `${diff.replace('the most:', n === 2 ? 'more:' : 'the most:').replace('the least:', n === 2 ? 'less:' : 'the least:').replace('So the most', n === 2 ? 'So more' : 'So the most')} ${T2(C[0])} ${Ay(sgn)} ${T2(C[1])}.` : `${n === 2 ? diff.replace('the most:', 'more:').replace('the least:', 'less:').replace('So the most', 'So more') : diff} The ${n === 2 ? 'greater' : 'greatest'} answer is ${Ay(T2(big))}.`;
    return { steps: [{ say: `Do not work them out. ${names.join('. ')}.`, D: { rows: R(0), scale: sc } }, { say: `${same} What is different?`, D: { rows: R(1), scale: sc } }, { say: last + TK.EQ.end(rule, op === '+' ? `${B('Add more')}: a greater total.` : sA ? `${B('Take away more')}: less is left.` : `${B('Start with more')}: more is left.`), D: { rows: R(1).map((r, i) => i === w ? Object.assign(r, { segs: r.segs.map(s => s.t === '?' ? Object.assign(s, { t: 'more', st: 'a' }) : s) }) : r), scale: sc, note: { id: 'note', t: how === 'sign' ? [[T2(C[0]), ''], [v[0] > v[1] ? ' > ' : ' < ', 'a'], [T2(C[1]), '']] : [[T2(big), 'a']] } } }],
      eq: how === 'sign' ? done => Eg(T2(C[0])) + Ea(v[0] > v[1] ? '>' : '<', done) + Eg(T2(C[1])) : done => Ew(n === 2 ? 'Greater:' : 'Greatest:') + Ea(done ? T2(big) : '', done) };
  }
  const calcIn = s => { const m = String(s).replace(/^[a-dA-D][):] ?/, '').match(/^\s*(\d+(?:\.\d+)?) ([-+]) (\d+(?:\.\d+)?)\s*$/); return m ? { a: +m[1], op: m[2], b: +m[3] } : null; };
  // k × (a sum) beside the sum: k bars of the same length
  function kTimes(k, ex, o) {
    const j = (o && o.j) || 1, div = o && o.div, N = Math.max(k, j), big = div ? 1 : k, X = ex.replace(/-/g, '−').replace(/\d{4,}/g, x => F(+x)), row = (id, nm, n, f) => ({ id, name: nm, segs: Array.from({ length: n }, (_, i) => sg(id + i, 1, f || alt(i), n > 4 ? '' : X)) }); if (N > 8 || N < 2) return null;
    const R1 = div ? { id: 'ra', name: 'all of it', segs: [sg('ra0', k, 'o', X)] } : row('ra', j === 1 ? '1 of them' : `${j} of them`, j, j === 1 ? 'o' : null), R2 = div ? { id: 'rb', name: `÷ ${k}`, segs: Array.from({ length: k }, (_, i) => sg('rb' + i, 1, i ? 'w' : 'g', '', '', !!i)) } : row('rb', `${k} of them`, k), W = div ? (k === 2 ? 'half as large' : `1/${k} of the size`) : j > 1 ? null : `${k} times as large`; void big;
    const D1 = { rows: [R1], scale: N }, D2 = { rows: [R1, R2], scale: N, line: j === 1 && !div ? { r: 0, s: 0 } : null }; if (!D2.line) delete D2.line; const e = done => (div ? Ew(`(${esc(X)}) ÷ ${k} is`) + Ea(done ? W : '', done) : j > 1 ? Eg(`${k} × (${X})`) + Ea(k > j ? '>' : '<', done) + Eg(`${j} × (${X})`) : Ew(`${k} × (${esc(X)}) is`) + Ea(k, done) + Ew('times as large'));
    return { steps: [{ say: j > 1 ? `Both have ${B(esc(X))} in the parentheses. ${j} × means ${j} of them.` : `This bar is ${Oo(esc(X))}. Do not work it out.`, D: D1 }, { say: div ? `÷ ${k} cuts it into ${B(k)} equal parts. Take 1 part.` : `${k} × (${esc(X)}) means ${B(k)} of them. Draw ${k} bars the same size.`, D: D2 },
      { say: (div ? `1 of ${k} equal parts is ${Ay(W)}.` : j > 1 ? `${k} of them is ${k > j ? 'more' : 'less'} than ${j} of them. The larger one is ${Ay(`${Math.max(k, j)} × (${esc(X)})`)}.` : `It is ${Ay(k)} times as large as ${esc(X)}.`) + TK.EQ.end('The part in the parentheses is the same, so we only look at the number outside.', div ? `Divide by ${B(k)}: ${B(k === 2 ? 'half' : `1 of ${k} parts`)}.` : j > 1 ? `${B(Math.max(k, j))} of them is more than ${B(Math.min(k, j))} of them.` : `${B(k)} of them is ${B(k)} times as large.`), D: Object.assign(clone(D2), { note: { id: 'note', t: div || j === 1 ? [[W, 'a']] : [[`${Math.max(k, j)} of them`, 'a'], [' is more', '']] } }) }], eq: e };
  }
  function lastModel(S0, P) {
    const Z = FQ(); if (!Z) return null; const { q, A } = Z, T = S0.T, unit = S0.unit || (T && T.unit) || ''; let m;
    const opts = [...q.matchAll(/\{([^}]*)\}/g)].map(x => x[1].trim());
    /* brackets: 4 × (2,345 + 678) and 2,345 + 678 */
    const EX = '(\\d+(?:\\.\\d+)? [-+] \\d+(?:\\.\\d+)?)', two = [...q.matchAll(new RegExp(`(\\d+) × \\(${EX}\\)`, 'g'))], div = q.match(new RegExp(`\\(${EX}\\) ÷ (\\d+)`));
    if (/larger|greater/i.test(q) && two.length === 2 && opts.length === 2 && two[0][2] === two[1][2] && +two[0][1] !== +two[1][1]) { const a = +two[0][1], b = +two[1][1]; return !A || A.includes(`${Math.max(a, b)} × (`) ? kTimes(a, two[0][2], { j: b }) : null; }
    if (/compare|times as large|as large/i.test(q) && (two.length || div) && !/work it out:/i.test(q)) { const k = two.length ? +two[0][1] : +div[2], ex = two.length ? two[0][2] : div[1]; if (q.split(ex).length < 3) return null; if (div && !two.length) { if (k !== 2 && !/1\/\d/.test(A)) return null; return !A || /half/i.test(A) ? kTimes(k, ex, { div: 1 }) : null; } const s = (A.match(/\d+/) || [])[0] || (q.match(/\[(\d+)\]/) || [])[1]; return s == null || parseInt(s, 10) === k || new RegExp(`(^|\\D)${k} times`).test(A) ? kTimes(k, ex) : null; }
    if ((m = q.match(new RegExp(`\\(${EX}\\) \\+ (\\d+) is \\2 times as large`))) && /^No/.test(A)) { const r = kTimes(+m[2], m[1]); return r && addTail(r, `+ ${m[2]} only adds ${m[2]}. ${Ay('No')}: write ${Ay(`${m[2]} × (${esc(m[1].replace(/-/g, '−').replace(/\d{4,}/g, x => F(+x)))})`)}.`); }
    if ((m = q.match(/words that match (\d+) × \((\d+) - (\d+)\)/)) && opts.length === 2) { const d = m[2] - m[3], s = working([{ op: '-', n: [+m[2], +m[3]], r: d }, { op: '×', n: [+m[1], d], r: m[1] * d }]), L = (A.match(/^([A-D])\b/) || [])[1]; if (!s || !L) return null; s.steps[0].say = 'Do the parentheses first. ' + s.steps[0].say; s.eq = done => Eg(`${m[1]} × (${m[2]} − ${m[3]})`) + Ew('matches') + Ea(L, done); return addTail(s, `Subtract first, then multiply: ${Ay(L)}.`); }
    /* calculations compared without working them out */
    if ((m = q.match(/(\d+ [-+] \d+) \[[^\]]*\] (\d+ [-+] \d+)/)) && /<, > or =/.test(q)) { const C = [calcIn(m[1]), calcIn(m[2])], r = calcs(C, 'sign'); if (!r) return null; const v = C.map(c => c.op === '+' ? c.a + c.b : c.a - c.b); return !A || A.trim()[0] === (v[0] > v[1] ? '>' : '<') ? r : null; }
    if (/great(?:er|est)/i.test(q) && /answer/i.test(q) && !/than/i.test(q) && opts.length > 1 && opts.length < 5) { const C = opts.map(calcIn); if (C.every(Boolean)) { const v = C.map(c => c.op === '+' ? c.a + c.b : c.a - c.b), w = C[v.indexOf(Math.max(...v))]; return A && !A.includes(`${w.a} ${w.op} ${w.b}`) ? null : calcs(C, 'most'); } }
    /* the inverse */
    if ((m = q.match(/(\d+) ([-+]) (\d+) = (\d+)/)) && /inverse|fact family|checks? it|is wrong/i.test(q)) {
      const a = +m[1], b = +m[3], c = +m[4], plus = m[2] === '+', ok = plus ? a + b === c : a - b === c, p = plus ? a : c, x = b, w = plus ? c : a, subs = [`${F(w)} − ${F(x)}`, `${F(w)} − ${F(p)}`], adds = [`${F(p)} + ${F(x)}`, `${F(x)} + ${F(p)}`], n0 = s => String(s).replace(/−/g, '-').replace(/,/g, '');
      if (/is wrong/i.test(q)) { const t = a + b, r = c - b; if (ok || !plus || r <= 0 || !A.includes(String(r)) || !A.includes(String(t))) return null; const z = planOf(mPw([b, r], c, 'p1', { unit: '' })); z.steps[0].say = `Check with subtraction. ${z.steps[0].say}`; z.eq = done => Eg(c) + Eo('-') + Eg(b) + Eis + Ea(r, done); return addTail(z, `It is not ${F(a)}, so the total is wrong. The correct total is ${Ay(F(t))}.`); }
      if (!ok) return null; const given = `${F(a)} ${OPS[m[2]]} ${F(b)} = ${F(c)}.`;
      if (/fact family/i.test(q)) { const L = plus ? [`${adds[1]} = ${F(w)}`, `${subs[0]} = ${F(p)}`, `${subs[1]} = ${F(x)}`] : [`${subs[1]} = ${F(x)}`, `${adds[0]} = ${F(w)}`, `${adds[1]} = ${F(w)}`]; const r = inverse(p, x, w, `We know ${given}`, L, `The other facts: ${L.map(Ay).join(', ')}.`, 'Facts:'); return r; }
      const kind = plus ? subs : adds, pick = opts.length ? kind.filter(s => opts.some(o => n0(o) === n0(s))) : (() => { const f = q.match(/\[?(\d+)\]? ([-+]) \[?(\d+)\]? = \[(\d+)\]/); const s = f && kind.find(k => n0(k) === `${f[1]} ${f[2]} ${f[3]}`); return s ? [s] : []; })(); if (!pick.length || (opts.length && A && !pick.every(s => A.includes(n0(s))))) return null;
      return inverse(p, x, w, `We know ${given}`, pick, plus ? `So take away: ${pick.map(s => Ay(`${s} = ${s === subs[0] ? F(p) : F(x)}`)).join(' and ')}.` : `So add the parts: ${pick.map(s => Ay(`${s} = ${F(w)}`)).join(' and ')}.`, plus ? 'Check by subtracting:' : 'Check by adding:');
    }
    /* 26 × 15 = 390, so 26 × 16 is one more 26 */
    if ((m = q.match(/(\d+) × (\d+) = (\d+)\. use (?:it|this) to work out (\d+) × (\d+)/i)) && m[1] === m[4] && Math.abs(m[5] - m[2]) === 1 && m[1] * m[2] === +m[3]) { const a = +m[1], t = +m[3], up = +m[5] > +m[2], r = up ? t + a : t - a; if (A && !A.includes(String(r))) return null; const z = planOf(up ? mPw([t, a], r, 'w', { unit: '' }) : mPw([a, r], t, 'p1', { unit: '' })); z.steps[0].say = `${F(a)} × ${m[2]} = ${Oo(F(t))}: ${m[2]} groups of ${F(a)}. ${F(a)} × ${m[5]} is 1 group ${up ? 'more' : 'less'}.`; z.eq = done => Eg(`${F(a)} × ${m[5]}`) + Eis + Eg(t) + Eo(up ? '+' : '-') + Eg(a) + Eis + Ea(r, done); return z; }
    /* how many times the size */
    if ((m = q.match(/(\d+) is how many times the size of (\d+)/i) || (/times the size/i.test(q) && (q + A).match(/(\d+) is \d+ times the size of (\d+)/))) && m[1] % m[2] === 0) { const b = +m[1], s = +m[2], n = b / s; if (n < 2 || n > 12 || !new RegExp(`(?<!\\d)${n}(?!\\d)`).test(q)) return null; const M = { kind: 'tm', V: { b0: b, b1: s, n }, N: { b0: b, b1: s, n }, ask: 'n', ans: n, unit: '', text: '', big: 'b0', small: 'b1', n, Lb: null, Ls: null, G: n }, r = tmPlan(M, texts(M)), l = r.steps[r.steps.length - 1]; l.say = l.say.replace(/The big bar has (<span[^>]*>\d+<\/span>) times as many/, `${b} is $1 times the size of ${s}`); r.steps[0].say = `The short bar is ${Gg(s)}. The long bar is ${Oo(b)}.`; return r; }
    if ((m = q.match(/B is \[(\d+)\] times the size of A/)) && T && T.items) { const g = num((T.items.find(x => x.k === 'g') || {}).v), e = num((T.items.find(x => x.k === 'e') || {}).v), k = +m[1]; if (g !== k || !fin(e) || k > 12) return null; const M = { kind: 'tm', V: { b0: g * e, b1: e, n: k }, N: { b0: g * e, b1: e, n: k }, ask: 'n', ans: k, unit: '', text: '', big: 'b0', small: 'b1', n: k, Lb: 'B', Ls: 'A', G: k }, r = tmPlan(M, texts(M)), l = r.steps[r.steps.length - 1]; r.steps[0].say = `A is ${Gg(e)}. B is ${Oo(g * e)}.`; l.say = l.say.replace(/B has (<span[^>]*>\d+<\/span>) times as many/, 'B is $1 times the size of A'); return r; }
    /* add or multiply: the next number, 2 ways */
    { let a, b; if ((m = q.match(/next number in (\d+), (\d+) is/))) { a = +m[1]; b = +m[2]; } else if (/what comes next\? find 2 answers/i.test(q) && (m = Z.pic.join(' ').match(/^(\d+) ?,? ?(\d+)/))) { a = +m[1]; b = +m[2]; }
      if (a && b > a && b % a === 0) { const d = b - a, k = b / a, r1 = b + d, r2 = b * k; if (![r1, r2].every(x => new RegExp(`(?<!\\d)${x}(?!\\d)`).test(q + ' ' + A))) return null; const x = planOf(mPw([b, d], r1, 'w', { unit: '' })).steps, y = planOf(mEq(k, b, 't', { unit: '' })).steps, l = y[y.length - 1], who = /who is right/i.test(q) && /^Both/.test(A);
        return { steps: [{ say: `From ${a} to ${b}: add ${B(d)}, or multiply by ${B(k)}.`, D: x[0].D }, { say: `Add ${d} again: ${b} + ${d} = ${B(r1)}.`, D: JSON.parse(JSON.stringify(x[x.length - 1].D).replace(/"st":"a"/g, '"st":""')) }, Object.assign(y[0], { say: `Or multiply by ${k} again: ${k} groups of ${b}.` }), { say: `${b} × ${k} = ${Ay(r2)}. The next number is ${Ay(r1)} or ${Ay(r2)}.${who ? ` ${Ay('Both')} are right.` : ''}` + TK.EQ.end('With only 2 numbers, there can be 2 rules.', `${B('Add ' + d)}, or ${B('multiply by ' + k)}.`), D: l.D }], eq: done => Ew('Next:') + Ea(r1, done) + Ew('or') + Ea(r2, done) }; } }
    /* a fraction of an amount; a fraction shared */
    if ((m = q.match(/^(\d+)\/(\d+) of (\d+) = \[(\d+)\]/)) && +m[3] * m[1] / m[2] === +m[4] && m[2] <= 12) return fracOf(+m[1], +m[2], +m[3], '', false);
    if ((m = A.match(/(\d+)\/(\d+) ÷ (\d+)/)) && +m[3] > 1) { const a = +m[1], b = +m[2], n = +m[3], k = n / PA.gcd(a, n), D = b * k, AA = a * k, mm = AA / n, pre = A.match(/(\d+)\/(\d+) - (\d+)\/(\d+) = (\d+)\/(\d+)/); if (D > 40 || n > 12 || a >= b || !new RegExp(`(?<!\\d)${mm}/${D}(?!\\d)`).test(A)) return null; const r = fsPlan({ a, b, k, D, AA, m: mm, G: n, ans: `${mm}/${D}` }); if (pre && pre[5] === m[1] && pre[6] === m[2]) r.steps[0].say = `First, what is left: ${pre[1]}/${pre[2]} − ${pre[3]}/${pre[4]} = ${B(`${a}/${b}`)}. ` + r.steps[0].say; else if (pre) return null; return r; }
    /* "36 ounces (32 + 4)" */
    if ((m = A.match(/^(\d+) (\w+) \((\d+) \+ (\d+)\)$/)) && +m[3] + +m[4] === +m[1]) { const c = q.match(/(\d+) (\w+) (?:and )?(\d+) (\w+)/), r = planOf(mPw([+m[3], +m[4]], +m[1], 'w', { unit: m[2] })); if (!c || +c[3] !== +m[4]) return null; r.steps[0].say = `First change ${c[1]} ${c[2]} to ${m[2]}: ${c[1]} × ${m[3] / c[1]} = ${B(m[3])}. ` + r.steps[0].say; return r; }
    /* "how much shorter the crayon is than the pencil": only those 2 bars */
    if ((m = q.match(/how (?:much|many) (shorter|longer|taller|more|less|heavier|lighter) (?:is )?the (\w+) (?:is )?than the (\w+)/i))) { const v = n => +((q.match(new RegExp(`the ${n} (?:is|has|weighs|holds) (\\d+(?:\\.\\d+)?)`, 'i')) || [])[1] || NaN), a = v(m[2]), b = v(m[3]), h = Math.max(a, b), l = Math.min(a, b), d = round(h - l, 6); if (!(d > 0) || (A && !new RegExp(`(?<![\\d.])${d}(?![\\d.])`).test(A))) return null; const nm = t => t[0].toUpperCase() + t.slice(1); const r = planOf(mCmp(h, l, 'd', { unit, text: '', Lb: nm(a > b ? m[2] : m[3]), Ls: nm(a > b ? m[3] : m[2]) })), z = r.steps[r.steps.length - 1]; if (a > b === /shorter|less|lighter/i.test(m[1])) return null; z.say = z.say.replace(/(The gap is .*?<\/span>)\. .*?(?=<span class="dm-whyl")/, `$1. The ${m[2]} is ${Ay(d + (unit ? ' ' + unit : ''))} ${m[1]} than the ${m[3]}.`); return r; }
    /* "one quarter full", then change the unit */
    if ((m = q.match(/holds (\d+) (\w+)\. it is (?:one|a) (half|third|quarter|fifth) full/i))) { const n = { half: 2, third: 3, quarter: 4, fifth: 5 }[m[3].toLowerCase()], e = m[1] / n, z = A.match(/^(\d+) \w+ = (\d+) (\w+)/); if (z && +z[1] === e && z[2] % e === 0) { const r = working([{ op: '÷', n: [+m[1], n], r: e, u: m[2] }, { op: '×', n: [e, z[2] / e], r: +z[2], u: z[3] }], ''); if (r) { r.steps[0].say = `1 ${m[3]} full: cut the tank into ${B(n)} equal parts. ` + r.steps[0].say; return r; } } }
    /* the lesson's own working, sum by sum */
    if (/true or false|circle|<, >/i.test(q)) return null;
    let L = sumsIn(A), src = A; if (L && !L.length) { src = q.replace(/\[(\d+(?:\.\d+)?)\]/g, '$1'); L = sumsIn(src);
      if (L && !L.length && (m = src.match(/(\d+) × (\d+) = \[\] ?\w*(?: ;)? (\d+) - \[\] = \[\]/))) { const p = m[1] * m[2], r = m[3] - p; if (A.includes(String(p)) && A.includes(String(r))) L = [{ op: '×', n: [+m[1], +m[2]], r: p }, { op: '-', n: [+m[3], p], r }]; } }
    if (!L) return null;
    if (!L.length) { const nq = (q.replace(/\[[^\]]*\]/g, ' ').match(/\d+(?:\.\d+)?/g) || []).map(Number).filter(x => x !== 1), a0 = (A.match(/^\D*(\d+)/) || q.match(/\[(\d+)\]/) || [])[1]; if (nq.length === 2 && a0 && near(nq[0] * nq[1], +a0) && /each|every|in 1 |how many/i.test(q)) L = [{ op: '×', n: nq, r: +a0 }]; else return null; }
    // two results to compare: "The truck goes 801 km further"
    if (L.length === 2 && L[0].r !== L[1].r && /further|how much more|how many more|difference/i.test(q)) { const d = Math.abs(L[0].r - L[1].r), h = Math.max(L[0].r, L[1].r); if (new RegExp(`(?<!\\d)${d}(?!\\d)`).test(A.replace(/^.*= \d+[^.]*\. /, '')) && ![...L[0].n, ...L[1].n].includes(d)) { const z = c0 => { const l = c0[c0.length - 1]; l.say = l.say.replace(/(The gap is .*?<\/span>)\. .*?(?=<span class="dm-whyl")/, `$1.${/^[A-Z][^=\d]*\d[^=]*$/.test(t0) ? ' ' + esc(t0.replace(/(\d)(?=(\d{3})+(?!\d))/g, '$1,')) : ''}`); return c0; }, t0 = (A.match(/[^.]*\.?$/) || [''])[0].trim(), S = L.map(s => modelFor(s, unit)).map(M => M && planOf(M).steps); if (S.some(s => !s)) return null; const hi = L[0].r === h ? 0 : 1, c = planOf(mCmp(h, Math.min(L[0].r, L[1].r), 'd', { unit: L[0].u || unit, text: '', Lb: L[hi].name || null, Ls: L[1 - hi].name || null })).steps; z(c); return { steps: S.map((s, i) => { const x = soft(s[s.length - 1]); x.say = (L[i].name ? `${esc(L[i].name)}: ` : '') + x.say; return x; }).concat(c.slice(1)), eq: done => (done ? Eg(h) : Ea(h, false)) + Eo('-') + (done ? Eg(h - d) : Ea(h - d, false)) + Eis + Ea(d, done) }; } }
    // each sum starts from a number the problem gives, or from the sum before it
    const got = [], pn = ((q + ' ' + Z.pic.join(' ')).match(/\d+(?:\.\d+)?/g) || []).map(Number), conv = [...src.matchAll(/([\d.]+|\d+ \w+ of a \w+) ?(kg|L|m|km|g|mL|cm)? = (?=(\d+(?:\.\d+)?) (kg|g|mL|L|cm|m)\b)/g)].filter(x => !/[-+×÷] ?$/.test(src.slice(0, x.index)) && +x[1] !== +x[3]);
    const used = L.map(s => { const o = s.n.every(v => pn.some(x => near(x, v)) || got.some(x => near(x, v)) || conv.some(x => near(+x[3], v)) || pn.some(x => near(x * 1000, v) || near(x * 100, v)) || (/octagon|pentagon|hexagon/i.test(q) && [5, 6, 8].includes(v)) || (v < 13 && pn.some(x => pn.some(y => near(x * v, y))))); got.push(s.r); return o; }); if (used.includes(false)) return null;
    for (let i = 1; i < L.length; i++) if (!L.slice(i).some(s => s.n.some(v => near(v, L[i - 1].r)))) return null;
    const r = working(L, unit); if (!r) return null; const pre = conv.filter(x => L[0].n.concat(L.length > 1 ? L[1].n : []).some(v => near(v, +x[3]))), post = conv.find(x => near(+x[1], L[L.length - 1].r));
    if (!pre.length) L.forEach(s => s.n.forEach(v => { if (!pn.some(x => near(x, v)) && !L.some(z => near(z.r, v))) { const x = pn.find(y => near(y * 1000, v)); if (x) { const u = (q.match(new RegExp(`(?<![\\d.])${x} (kg|L|km)\\b`)) || [])[1]; if (u) pre.push([0, x, u, v, { kg: 'g', L: 'mL', km: 'm' }[u]]); } } }));
    if (pre.length) r.steps[0].say = `Use one unit: ${pre.map(x => `${x[1]}${x[2] ? ' ' + x[2] : ''} = ${B(F(+x[3]) + ' ' + x[4])}`).join(', ')}. ` + r.steps[0].say;
    if ((m = A.match(/^(\d+) is (\d+) × (\d+)\./)) && L[0].op === '×' && +m[1] === m[2] * m[3] && L[0].n.includes(+m[2])) r.steps[0].say = `${m[1]} is ${B(m[2])} times ${m[3]}, so use ${B(m[2])} times as much. ` + r.steps[0].say;
    if (post) addTail(r, `That is ${Ay(`${post[3]} ${post[4]}`)}.`);
    return r;
  }
  function demo(ctx, P) {
    const d = demo0(ctx, P); if (d || !ctx.start) return d; let r = null; try { r = lastModel(JSON.parse(ctx.start), P); } catch (e) { r = null; }
    if (!r || r.steps.length < 2 || r.steps.length > 6 || r.steps.some(s => /NaN|undefined/.test(s.say))) return null;
    return { steps: frameSteps(r.steps), eq: done => (ctx.mode === 'try' && !(ctx.s || {}).all && !((ctx.s || {}).tr || {}).done ? storyEq(ctx) : r.eq(done || ctx.mode === 'try')) };
  }
  function demo0(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start);
    // bars written in kg and g: every number in g first, then the answer back in kg and g
    const kg = v => { const m = String(v == null ? '' : v).match(/^(?:(\d+) kg)?\s*(?:(\d+) g)?$/); return m && (m[1] || m[2]) ? (+m[1] || 0) * 1000 + (+m[2] || 0) : null; };
    if (S0.T && !S0.T.step && S0.T.items.some(x => /kg/.test(String(x.v)))) return kgDemo(ctx, P, S0, kg);
    try { ctx._P = P; } catch (e) { /* the problem as read (tests) */ }
    let M = modelOf(S0, P), conv = null;
    // the bar uses one unit (dh, mL, cm), the words two: change the words to that unit first
    if (!M && S0.T && !S0.T.step) {
      const vals = S0.T.items.map(x => num(x.v)).filter(fin), a = oneUnit((P && P.text) || '', vals), b = oneUnit(S0.story || '', vals);
      if (a.notes.length || b.notes.length) { M = modelOf(Object.assign({}, S0, { story: b.x }), { text: a.x, ans: [], ex: null }); conv = (a.notes.length ? a.notes : b.notes).filter(c => !M || c[1].replace(/[^\d.]/g, '') !== String(num(M.ans)));
        const A = ((P && P.ans) || []).map(Number); if (M && A.length && !A.some(v => near(v, num(M.ans)) || near(v * 1000, num(M.ans)) || near(v * 100 + (A[A.indexOf(v) + 1] || 0), num(M.ans)))) M = null; }
    }
    if (!M) { const r = moreModel(S0, P) || (() => { const vals = S0.T ? S0.T.items.map(x => num(x.v)).filter(fin) : [], a = oneUnit((P && P.text) || '', vals), b = oneUnit(S0.story || '', vals); if (!a.notes.length && !b.notes.length) return null; const q = moreModel(Object.assign({}, S0, { story: b.x }), Object.assign({}, P, { text: a.x })); if (q && q.steps.length < 6) q.steps[0] = { say: `Use one unit: ${(a.notes.length ? a.notes : b.notes).map(c => `${c[0]} = ${B(c[1])}`).join(', ')}. ` + q.steps[0].say, D: q.steps[0].D }; return q; })(); return r && r.steps.length >= 2 && r.steps.length <= 6 && !r.steps.some(s => /NaN|undefined/.test(s.say)) ? { steps: frameSteps(r.steps), eq: r.eq } : null; }
    const X = texts(M);
    const r = M.kind === 'pw' ? pwPlan(M, X) : M.kind === 'cmp' ? cmpPlan(M, X) : M.kind === 'tm' ? tmPlan(M, X) : M.kind === 'fs' ? fsPlan(M) : eqPlan(M, X);
    if (!r || r.steps.length < 2 || r.steps.length > 6 || r.steps.some(s => /NaN|undefined/.test(s.say))) return null;
    if (conv && conv.length && r.steps.length < 6) {
      const n = num(M.ans), z = r.steps[r.steps.length - 1], u = M.unit === 'dh' || /\bdh\b/.test((P && P.text) || '');
      r.steps[0] = { say: `Use one unit: ${conv.map(c => `${c[0]} = ${B(c[1])}`).join(', ')}. ` + r.steps[0].say, D: r.steps[0].D };
      if (u && n >= 100) z.say = z.say.replace('<span class="dm-whyl">', ` That is ${Ay(`QR ${Math.floor(n / 100)}${n % 100 ? ` and ${n % 100} dh` : ''}`)}.<span class="dm-whyl">`);
    }
    const plan = { steps: frameSteps(r.steps), M };
    // Try it: the story with its numbers yellow until the ? is found, then the equation with the answer blue
    plan.eq = done => {
      const s = ctx.s || {}, tr = s.tr || {};
      if (ctx.mode === 'try' && !s.all && !tr.done) return storyEq(ctx);
      return r.eq(done || (ctx.mode === 'try' && (s.all || tr.done)));
    };
    return plan;
  }
  // the story in the equation strip (Try it): its numbers yellow, smaller words
  // a problem with no story of its own: the page's words without the slide's header ("We Do", the lesson's title, stars)
  function pageStory(t) {
    let x = String(t || '').replace(/\s+/g, ' ').trim().replace(/^(?:I|We|You) ?Do\s*/, '').replace(/^Extra Practice\s*/i, '').replace(/^(?:[A-Z][A-Z][a-z]* it\s*›?\s*)+/, '');
    const ttl = String((typeof document !== 'undefined' && document.title) || '').split(' · ')[0].trim();
    if (ttl && x.toLowerCase().startsWith(ttl.toLowerCase())) x = x.slice(ttl.length);
    // the picture's labels after the last sentence are not the story
    x = x.replace(/^[\s★☆:]+/, '').trim(); const m = x.match(/^.*[.?!]/);
    return m ? m[0] : x;
  }
  function storyEq(ctx) {
    const s = ctx.s, st = s.story || pageStory(ctx._P && ctx._P.text);
    if (!st) return '';
    const h = esc(st.length > 150 ? st.slice(0, 147).replace(/\s+\S*$/, '') + ' …' : st).replace(/(\d[\d,]*(?:\.\d+)?(?:\s*\/\s*\d+)?)/g, '<span class="eq-g" style="padding:0 7px">$1</span>');
    return `<span style="font-size:.8em;line-height:1.4;font-weight:700;text-align:center;display:block">${h}</span>`;
  }

  /* ---------------- Try it: 1 pick the bar, 2 drop the numbers, 3 tap the ? */
  const KINDS = [['pw', 'Parts and whole'], ['cmp', 'Compare'], ['eq', 'Equal parts']];
  const rightKind = M => !M ? null : M.kind === 'fs' ? 'eq' : M.kind === 'tm' ? 'cmp' : M.kind;
  // the chips: the story's numbers (the model's given values in the order the story says them) and a "?"
  function chipsOf(ctx) {
    const s = ctx.s, M = ctx.dplan && ctx.dplan.M, X = M ? texts(M) : null;
    let vals = [];
    if (M) {
      const ks = Object.keys(M.V).filter(k => k !== M.ask && !(M.kind === 'fs' && false));
      vals = ks.map(k => ({ v: M.V[k], t: k === 'g' ? String(M.G) : k === 'n' ? String(M.V.n) : X.Bt(M.V[k]), k }));
      const pos = c => { const i = M.text.search(new RegExp('(?<![\\d.,])' + String(c.v).replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/\//, '\\s*\\/\\s*') + '(?![\\d])')); return i < 0 ? 1e6 : i; };
      vals.sort((a, b) => pos(a) - pos(b));
    } else if (s.T) {
      const X2 = texts({ unit: s.unit });
      vals = s.T.items.filter(x => !x.q && x.v !== '' && x.v != null).map(x => ({ v: x.v, t: X2.Bt(x.v), k: x.k }));
    } else (s.story.match(/\d[\d,]*(?:\.\d+)?(?:\/\d+)?/g) || []).slice(0, 4).forEach(t => vals.push({ v: num(t), t, k: null }));
    const seen = new Set(); vals = vals.filter(c => { const k2 = key(c.v) + c.k; if (seen.has(k2)) return false; seen.add(k2); return true; });
    return vals.slice(0, 6).map((c, i) => Object.assign(c, { i })).concat([{ v: '?', t: '?', k: 'q', i: vals.length > 6 ? 6 : vals.length }]);
  }
  // the boxes of the picked bar: pw parts p0.. and the whole w; cmp the longer bar b0, the shorter b1, the gap d; eq the
  // whole t, one part e, the number of parts g
  function slotsOf(ctx, kind, chips) {
    const M = ctx.dplan && ctx.dplan.M;
    if (kind === 'pw') { const n = M && M.kind === 'pw' ? Object.keys(M.V).filter(k => k[0] === 'p').length : clamp(chips.length - 1, 2, 6); return Array.from({ length: n }, (_, i) => 'p' + i).concat(['w']); }
    if (kind === 'cmp') return M && M.kind === 'tm' ? ['b0', 'b1', 'n'] : ['b0', 'b1', 'd'];
    return ['t', 'e', 'g'];
  }
  // what goes in each box (the plan's model): '?' on what we find
  function wantOf(M, kind) {
    if (!M || rightKind(M) !== kind) return null;
    const W = {}, kv = k => M.ask === k ? '?' : k === 'g' ? M.G : M.V[k];
    if (M.kind === 'pw') Object.keys(M.V).forEach(k => { W[k] = kv(k); });
    else if (M.kind === 'cmp') { W.b0 = kv(M.big); W.b1 = kv(M.small); W.d = kv('d'); }
    else if (M.kind === 'tm') { W.b0 = kv(M.big); W.b1 = kv(M.small); W.n = M.ask === 'n' ? '?' : M.n; }
    else { W.t = kv('t'); W.e = kv('e'); W.g = kv('g'); }
    return W;
  }
  const ROLE = { w: 'the whole', p: 'a part', b0: 'the longer bar', b1: 'the shorter bar', d: 'the difference', t: 'the whole', e: 'one part', g: 'how many parts', n: 'how many times' };
  const roleOf = k => ROLE[k] || ROLE[k[0]];
  // the placed chips against the model: [] when right, else the boxes that are wrong
  function wrongs(M, kind, put, chips) {
    const W = wantOf(M, kind); if (!W) return [];
    const val = k => { const c = chips[put[k]]; return c ? (c.v === '?' ? '?' : key(c.v)) : null; };
    if (kind === 'pw') {
      const out = []; if (val('w') !== key(W.w)) out.push('w');
      const want = Object.keys(W).filter(k => k[0] === 'p').map(k => key(W[k])), got = Object.keys(W).filter(k => k[0] === 'p');
      const left = want.slice(); got.forEach(k => { const i = left.indexOf(val(k)); if (i >= 0) left.splice(i, 1); else out.push(k); });
      return out;
    }
    return Object.keys(W).filter(k => val(k) !== key(W[k]));
  }
  function hintFor(M, kind) {
    const rk = rightKind(M), name = (KINDS.find(x => x[0] === rk) || [])[1];
    const why = M.kind === 'pw' ? (M.ask === 'w' ? 'The numbers join together to make a total.' : 'A part is taken away from the whole.')
      : M.kind === 'cmp' ? 'The story compares two amounts: how much more or less?' : M.kind === 'tm' ? 'The story compares two amounts: how many times as much?'
        : M.ask === 't' ? 'The story has equal groups: find the total.' : M.ask === 'g' ? 'How many equal parts make the whole?' : 'The whole is shared into equal parts.';
    return `${why} Tap ${name}.` + (kind ? '' : '');
  }
  const STEP = ['', 'Step 1 of 3: pick the bar that fits the story.', 'Step 2 of 3: drag the numbers onto the bar.', 'Step 3 of 3: work out the ?. Then tap the ? to check.'];
  // the picked bar's picture with its boxes (Try it), from the placed chips
  function tryD(ctx, kind, chips, put, show) {
    const M = ctx.dplan && ctx.dplan.M, sl = slotsOf(ctx, kind, chips), tr = ctx.s.tr, X = M ? texts(M) : null;
    const sv = k => { const c = chips[put[k]]; return c ? c.t : null; };
    const done = show && M, ansT = done ? (X ? ((M.kind === 'eq' && M.ask === 'g') || (M.kind === 'tm' && M.ask === 'n') ? String(M.ans) : X.Bt(M.ans)) : '') : null;
    const fill = (o, k) => { o.slot = k; const v = sv(k); o.sv = v; if (done && v === '?') { o.sv = ansT; o.sst = 'a'; } return o; };
    const numOf = k => { const c = chips[put[k]]; return c && c.v !== '?' ? num(c.v) : NaN; };
    if (kind === 'pw') {
      const ps = sl.filter(k => k[0] === 'p'), ns = ps.map(numOf), wn = numOf('w'), kn = ns.filter(x => fin(x) && x > 0);
      const miss = fin(wn) && kn.length === ps.length - 1 ? wn - kn.reduce((a, x) => a + x, 0) : NaN;
      const us = ns.map(x => fin(x) && x > 0 ? x : fin(miss) && miss > 0 ? miss : kn.length ? kn.reduce((a, x) => a + x, 0) / kn.length : 1);
      return { rows: [{ id: 'r0', segs: ps.map((k, i) => fill({ id: 's' + i, u: us[i], f: alt(i) }, k)) }], braces: [fill({ id: 'br0', r: 0, a: 0, b: ps.length - 1 }, 'w')] };
    }
    if (kind === 'cmp' && M && M.kind === 'tm') {
      // times as many: the long bar (n parts the size of the short one, once n is in its box) under a brace, the short bar
      const g = numOf('n'), nn = Number.isInteger(g) && g >= 2 && g <= 12 ? g : 0, nm = [M.Lb || '', M.Ls || ''];
      const big = nn ? Array.from({ length: nn }, (_, i) => ({ id: 's' + i, u: 1, f: i % 2 ? 'o' : 'g', t: '', st: '' })) : [{ id: 'sb', u: 3, f: 'o', t: '', st: '' }];
      return { rows: [{ id: 'rs', name: nm[1], segs: [fill({ id: 'ss', u: 1, f: 'g' }, 'b1')] }, { id: 'rb', name: nm[0], segs: big }], braces: [fill({ id: 'br0', r: 1, a: 0, b: big.length - 1 }, 'b0')],
        line: { r: 0, s: 0 }, note: fill({ id: 'note', t: [[' times as ' + asWord(M), '']] }, 'n'), scale: nn || 3 };
    }
    if (kind === 'cmp') {
      const a = numOf('b0'), b = numOf('b1'), d = numOf('d');
      let A = fin(a) ? a : fin(b) && fin(d) ? b + d : 10, Bv = fin(b) ? b : fin(a) && fin(d) ? a - d : 6;
      if (!(A > Bv)) { A = 10; Bv = 6; }
      const nm = M && M.kind === 'cmp' && M.Lb && M.Ls ? [M.Lb, M.Ls] : ['', ''];
      return { rows: [{ id: 'rb', name: nm[0], segs: [fill({ id: 'sb', u: A, f: 'o' }, 'b0')] }, { id: 'rs', name: nm[1], segs: [fill({ id: 'ss', u: Bv, f: 'g' }, 'b1'), fill({ id: 'sd', u: A - Bv, f: 'w', dash: true }, 'd')] }], line: { r: 1, s: 0 } };
    }
    const g = numOf('g'), n = fin(g) && Number.isInteger(g) && g >= 1 ? g : sv('g') === '?' ? 0 : 4, sc = n === 0 ? 4 : n <= 12 ? n : 5.6;
    const segs = n === 0 ? [fill({ id: 's0', u: 1, f: 'o' }, 'e'), { id: 'rest', u: 3, f: 'w', dash: true, t: '…', st: '' }]
      : eqSegs(n, (i, u) => i === 0 ? fill({ id: 's0', u, f: 'o' }, 'e') : { id: 's' + i, u, f: alt(i), t: sv('e') && sv('e') !== '?' ? sv('e') : done && sv('e') === '?' ? ansT : '', st: '', tc: done && sv('e') === '?' ? 'a' : '' });
    if (done && sv('e') === '?') segs.forEach(s2 => { if (s2.id !== 's0' && s2.t && s2.t !== '…') s2.st = 'A'; });
    void sc;
    return { rows: [{ id: 'r0', segs }], braces: [fill({ id: 'br0', r: 0, a: 0, b: segs.length - 1 }, 't')], note: fill({ id: 'note', t: [[' equal parts', '']] }, 'g'), scale: segs.reduce((a2, x) => a2 + x.u, 0) };
  }
  // the three picture buttons' small pictures
  function cardPic(k, x, y, w, h) {
    const r = (xx, yy, ww, hh, c) => `<rect x="${xx.toFixed(1)}" y="${yy.toFixed(1)}" width="${ww.toFixed(1)}" height="${hh.toFixed(1)}" rx="4" fill="${c === 'o' ? C.o : C.g}" stroke="${c === 'o' ? C.oe : C.ge}" stroke-width="3"/>`;
    const bw = w * 0.8, x0 = x + (w - bw) / 2, bh = h * 0.26;
    if (k === 'pw') return brace(x0, x0 + bw, y + h * 0.36) + r(x0, y + h * 0.42, bw * 0.6, bh, 'o') + r(x0 + bw * 0.6, y + h * 0.42, bw * 0.4, bh, 'g');
    if (k === 'cmp') return r(x0, y + h * 0.2, bw, bh * 0.85, 'o') + r(x0, y + h * 0.2 + bh * 1.1, bw * 0.62, bh * 0.85, 'g');
    return [0, 1, 2, 3].map(i => r(x0 + i * bw / 4, y + h * 0.36, bw / 4, bh, alt(i))).join('');
  }
  // a hint's words in at most 3 lines (the box is wide)
  function wrapLines(t, max) {
    const ws = String(t).split(' '), out = []; let cur = '';
    ws.forEach(w => { if ((cur + ' ' + w).trim().length > max && cur) { out.push(cur); cur = w; } else cur = (cur + ' ' + w).trim(); });
    if (cur) out.push(cur); return out.slice(0, 3);
  }
  function drawTry(ctx) {
    const s = ctx.s, tr = s.tr, M = ctx.dplan && ctx.dplan.M, rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
    const H = clamp(Math.round(DW * (rm.w > 40 && rm.h > 40 ? rm.h / rm.w : 0.62)), 520, 1300);
    const chips = chipsOf(ctx), all = !!s.all && !!M;
    // Show answer: the model built and solved
    const st = all ? 3 : tr.st, kind = all ? rightKind(M) : tr.pick, put = all ? solvedPut(M, chips) : tr.put, show = all || tr.done;
    let g = `<rect class="bb-mat" x="6" y="2" width="${DW - 12}" height="${H - 4}" rx="18"/>`;
    g += `<text x="${DW / 2}" y="46" font-size="32" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="bb-tk" pointer-events="none">${esc(show ? (M ? 'Well done! The answer is blue.' : 'The bar is built.') : STEP[st])}</text>`;
    const hint = all ? whyLine(M) : tr.hint || (st === 1 ? 'Read the story. Do parts join? Do two amounts compare? Are there equal parts?' : '');
    const hl = hint ? wrapLines(hint, 56) : [], hh = hl.length ? 30 + hl.length * 38 : 0, chipY = H - hh - (hh ? 28 : 16) - 50;
    if (st === 1) {
      const cw = 290, ch = clamp(chipY - 210, 200, 330), gap = (DW - 3 * cw) / 4, cy = 90 + Math.max(0, (chipY - 140 - 90 - ch) / 2);
      KINDS.forEach(([k, lab], i) => {
        const x = gap + i * (cw + gap), on = tr.no === k ? ' no' : '';
        g += `<g data-pick="${k}"><rect class="bb-card${on}" x="${x}" y="${cy}" width="${cw}" height="${ch}" rx="18"/>${cardPic(k, x, cy, cw, ch * 0.8)}` +
          `<text x="${x + cw / 2}" y="${cy + ch - 34}" font-size="30" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="bb-tk" pointer-events="none">${esc(lab)}</text></g>`;
      });
    } else if (kind) {
      const bot = st === 2 ? chipY - 108 : H - hh - (hh ? 40 : 20);
      const D = tryD(ctx, kind, chips, put, show), r = renderD(D, { x: 20, y: 76, w: DW - 40, h: bot - 76 }, { wait: !show && ctx.sel && ctx.sel.chip != null });
      g += r.g;
    }
    // the chips: under the picture ("Drag the numbers onto the bar:"); used ones faded
    if (st < 3) {
      const used = new Set(Object.values(put || {})), cw = 130, gp = 26, tot = chips.length * cw + (chips.length - 1) * gp, x0 = (DW - tot) / 2;
      g += `<text x="${DW / 2}" y="${chipY - 62}" font-size="26" text-anchor="middle" dominant-baseline="middle" class="bb-tm" pointer-events="none">${st === 1 ? 'The numbers in the story:' : 'Drag the numbers onto the bar:'}</text>`;
      chips.forEach((c, i) => {
        const x = x0 + i * (cw + gp), u = used.has(i), sel = ctx.sel && ctx.sel.chip === i;
        g += `<g${st === 2 && !u ? ` data-chip="${i}"` : ''}><rect class="bb-chip${c.v === '?' ? ' qc' : ''}${u ? ' used' : ''}${sel ? ' sel' : ''}" x="${x.toFixed(1)}" y="${chipY - 34}" width="${cw}" height="76" rx="14"/>` +
          W1.textSVG(x + cw / 2, chipY + 4, c.t, c.v === '?' ? 40 : W1.fitSize(c.t, cw - 8, 36), c.v === '?' ? 'bb-tq' : 'bb-tk') + '</g>';
      });
    }
    if (hl.length) {
      const y0 = H - hh - 18;
      g += `<rect class="bb-hint" x="30" y="${y0}" width="${DW - 60}" height="${hh}" rx="14"/><rect class="bb-hintbar" x="30" y="${y0}" width="8" height="${hh}" rx="4"/>` +
        `<text x="${DW / 2 + 10}" y="${y0 + 15}" font-size="30" font-weight="700" text-anchor="middle" class="bb-tk" pointer-events="none">${hl.map((l, i) => `<tspan x="${DW / 2 + 10}" dy="${i ? 38 : 34}">${esc(l)}</tspan>`).join('')}</text>`;
    }
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${DW} ${H}" xmlns="${NS}" role="img" aria-label="Bar model builder">${g}</svg>`;
    ctx.minFs = 24; size(ctx, DW, H);
  }
  const whyLine = M => {
    if (!M) return '';
    const X = texts(M), te = X.te;
    if (M.kind === 'pw') { const ps = Object.keys(M.V).filter(k => k[0] === 'p'); return M.ask === 'w' ? `${ps.map(k => te(M.V[k])).join(' + ')} = ${te(M.ans)}. The parts join to make the whole.` : `${te(M.V.w)} − ${ps.filter(k => k !== M.ask).map(k => te(M.V[k])).join(' − ')} = ${te(M.ans)}. Take the part away from the whole.`; }
    if (M.kind === 'cmp') return M.ask === 'd' ? `${te(M.V[M.big])} − ${te(M.V[M.small])} = ${te(M.ans)}. The gap is the difference.` : M.ask === M.big ? `${te(M.V[M.small])} + ${te(M.V.d)} = ${te(M.ans)}. The longer bar is the shorter one and the gap.` : `${te(M.V[M.big])} − ${te(M.V.d)} = ${te(M.ans)}. The shorter bar is the longer one take away the gap.`;
    if (M.kind === 'fs') return `${M.a}/${M.b} ÷ ${M.G} = ${M.ans}. Each group gets ${M.m} ${fname(M.D, M.m)}.`;
    if (M.kind === 'tm') { const bg = te(M.N[M.big]), sm = te(M.N[M.small]); return M.ask === 'n' ? `${bg} ÷ ${sm} = ${M.n}. ${bg} is ${M.n} times ${sm}.` : M.ask === M.big ? `${M.n} × ${sm} = ${bg}. The long bar is ${M.n} short bars.` : `${bg} ÷ ${M.n} = ${sm}. The short bar is one of ${M.n} equal parts.`; }
    return M.ask === 't' ? `${M.G} × ${te(M.V.e)} = ${te(M.ans)}. ${M.G} equal parts make the whole.` : M.ask === 'e' ? `${te(M.V.t)} ÷ ${M.G} = ${te(M.ans)}. Each equal part is ${te(M.ans)}.` : `${te(M.V.t)} ÷ ${te(M.V.e)} = ${M.G}. ${M.G} parts of ${te(M.V.e)} make the whole.`;
  };
  // the chips in their right boxes (Show answer)
  function solvedPut(M, chips) {
    const W = wantOf(M, rightKind(M)) || {}, put = {}, left = chips.map((c, i) => i);
    Object.keys(W).forEach(k => { const j = left.find(i => (chips[i].v === '?' ? '?' : key(chips[i].v)) === key(W[k])); if (j != null) { put[k] = j; left.splice(left.indexOf(j), 1); } });
    return put;
  }
  // where the boxes are now (drops): from the drawing
  function slotAt(ctx, p) {
    const els = [...ctx.v.box.querySelectorAll('[data-slot] rect')];
    for (const el of els) { const b = el.getBBox(); if (p[0] >= b.x - 14 && p[0] <= b.x + b.width + 14 && p[1] >= b.y - 14 && p[1] <= b.y + b.height + 14) return el.parentNode.dataset.slot; }
    // a drop on a part of the bar: that part's box
    const segEl = document.elementFromPoint ? null : null; void segEl;
    return null;
  }
  // a chip into a box (the box's old chip goes back); all boxes full: check against the plan
  function place(ctx, ci, k) {
    const s = ctx.s, tr = s.tr, M = ctx.dplan && ctx.dplan.M, chips = chipsOf(ctx);
    return ctx.act(() => {
      Object.keys(tr.put).forEach(x => { if (tr.put[x] === ci) delete tr.put[x]; });
      tr.put[k] = ci; ctx.sel = null; tr.hint = '';
      const sl = slotsOf(ctx, tr.pick, chips);
      if (!sl.every(x => tr.put[x] != null)) return;
      const bad = M ? wrongs(M, tr.pick, tr.put, chips) : [];
      if (!bad.length) { tr.st = 3; tr.hint = M ? 'Say the answer first. Then tap the ? to see if you are right.' : 'Work out the ? together.'; return; }
      // gentle: the first wrong box's number goes back, with a hint
      const W = wantOf(M, tr.pick), k0 = bad[0], c = chips[tr.put[k0]];
      const where = Object.keys(W).find(x => (c.v === '?' ? '?' : key(c.v)) === key(W[x]));
      const ak = M.kind === 'cmp' || M.kind === 'tm' ? (M.ask === 'd' || M.ask === 'n' ? M.ask : M.ask === M.big ? 'b0' : 'b1') : M.kind === 'pw' ? (M.ask === 'w' ? 'w' : 'p') : M.ask;
      tr.hint = c.v === '?' ? `The ? is what we want to find: ${roleOf(ak)}. Try again.`
        : `${c.t} is ${where ? roleOf(where) : 'a number from the story'}, not ${roleOf(k0)}. Try again.`;
      bad.forEach(x => { delete tr.put[x]; });
    });
  }
  function pick(ctx, k) {
    const s = ctx.s, tr = s.tr, M = ctx.dplan && ctx.dplan.M, rk = rightKind(M) || (s.T ? null : null);
    return ctx.act(() => {
      if (rk && k !== rk) { tr.no = k; tr.hint = `Look again. ${hintFor(M, k)}`; return; }
      Object.assign(tr, { st: 2, pick: k, put: {}, hint: '', no: null, done: false });
    });
  }

  const def = {
    key: 'barbuilder', ownTry: true, title: 'Bar model builder', icon: '▭', place: 'tab', kit: 'Bar', ctrlAt: 'under', headH: 0, winId: 'p-barbuilder', fluid: 'both',
    demo,
    winW: (ctx, AW) => Math.min(AW, 1280),
    init,
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.tr = s.tr && typeof s.tr === 'object' ? s.tr : { st: 1, pick: null, put: {}, hint: '', done: false, no: null }; s.tr.put = s.tr.put || {}; },
    hasAnswer: ctx => !!(ctx.s.T && ctx.s.T.ans != null),
    ansTxt(s) { const T = s.T, u = W1.unitWord(s.unit); return (typeof T.ans === 'number' ? texts({ unit: s.unit }).T(T.ans) : String(T.ans)) + (u && typeof T.ans === 'number' ? ' ' + u : ''); },
    // what the model shows (tools_touch_test): the story's numbers, the chips on the bar, the answer once found
    shows(ctx) {
      const s = ctx.s, out = (s.story.match(/\d[\d,]*(?:\.\d+)?(?:\s+\d+\/\d+)?|\d+\/\d+/g) || []).slice();
      chipsOf(ctx).forEach(c => { if (c.v !== '?') out.push(c.t); });
      const M = ctx.dplan && ctx.dplan.M;
      if (s.all || (s.tr && s.tr.done)) out.push(M ? texts(M).Bt(M.kind === 'eq' && M.ask === 'g' ? M.G : M.ans) : '', s.T && s.T.ans != null ? def.ansTxt(s) : '');
      return out.filter(Boolean);
    },
    // a target value that is the problem's answer (and not one it gives) becomes the "?" (when the target has none)
    hideAnswer(cfg, A) {
      const t = cfg && cfg.target; if (!t || typeof t !== 'object') return cfg;
      if (JSON.stringify(t).includes('"?"')) return cfg;
      const c = clone(t); let hit = null;
      const mark = v => { if (v != null && !isQ(v) && fin(num(v)) && A.hit(num(v)) && hit == null) { hit = num(v); return '?'; } return v; };
      ['whole', 'diff', 'total', 'groups', 'each'].forEach(k => { if (c[k] != null) c[k] = mark(c[k]); });
      if (Array.isArray(c.parts)) c.parts = c.parts.map(mark);
      if (Array.isArray(c.bars)) c.bars = c.bars.map(b => b && typeof b === 'object' ? Object.assign({}, b, { value: mark(b.value) }) : mark(b));
      if (hit == null) return cfg;
      if (c.answer == null && cfg.answer == null) c.answer = hit;
      return Object.assign({}, cfg, { target: c });
    },
    controls(ctx) {
      const tr = ctx.s.tr;
      return [{ t: 'btn', k: 'again', label: 'Pick the bar again', ic: 'reset', opt: true, dis: tr.st === 1, why: 'This is step 1', run: () => { Object.assign(tr, { st: 1, pick: null, put: {}, hint: '', done: false, no: null }); ctx.sel = null; } }];
    },
    steps: () => [],
    summary: ctx => { const s = ctx.s, tr = s.tr; return { st: tr.st, pick: tr.pick, put: Object.assign({}, tr.put), done: tr.done, hint: tr.hint, demo: !!s.dm, coloured: Object.keys(s.col || {}).length, ink: (s.ink || []).length }; },
    draw(ctx) {
      const s = ctx.s;
      // a tap in Show me leaves the steps: Try it starts at step 1
      if (s.dm && !(ctx.stp && ctx.stp.demo)) delete s.dm;
      if (s.dm) {
        const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, H = clamp(Math.round(DW * (rm.w > 40 && rm.h > 40 ? rm.h / rm.w : 0.5)), 330, 1000);
        ctx._dmH = H; const out = renderDemo(s.dm, H);
        // the same picture is not drawn again (a glide in flight keeps going)
        if (ctx._dmSvg !== out.svg || !ctx.svg()) { ctx.v.box.innerHTML = out.svg; ctx._dmSvg = out.svg; }
        ctx.minFs = 24; size(ctx, DW, H); return;
      }
      ctx._dmSvg = null;
      drawTry(ctx);
    },
    parts: '[data-pick], [data-chip], [data-slot]',
    partLabel(ctx, el) {
      const d = el.dataset;
      if (d.pick) return (KINDS.find(x => x[0] === d.pick) || [])[1] || 'A bar';
      if (d.chip != null) { const c = chipsOf(ctx)[+d.chip]; return c ? `The number ${c.t}` : 'A number'; }
      return 'A box on the bar: ' + roleOf(d.slot);
    },
    getCol: (ctx, id) => (ctx.s.col || {})[id] || null,
    setCol: (ctx, id, c) => { ctx.s.col = ctx.s.col || {}; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap: a picture button picks the bar; a chip is picked (then a box takes it); a box with a chip gives it back;
    // step 3: the ? box shows the answer
    tap(ctx, el) {
      TK.closePops();
      const s = ctx.s, tr = s.tr, d = el && el.closest && el.closest('[data-pick], [data-chip], [data-slot]'); if (!d) return;
      if (s.all) return;
      if (d.dataset.pick) return tr.st === 1 ? pick(ctx, d.dataset.pick) : null;
      if (d.dataset.chip != null) { const i = +d.dataset.chip; ctx.sel = ctx.sel && ctx.sel.chip === i ? null : { chip: i }; return ctx.draw(); }
      const k = d.dataset.slot, chips = chipsOf(ctx);
      if (tr.st === 3) {
        const c = chips[tr.put[k]];
        if (c && c.v === '?' && !tr.done) return ctx.act(() => { tr.done = true; tr.hint = whyLine(ctx.dplan && ctx.dplan.M) || 'The bar is built.'; });
        return;
      }
      if (tr.st !== 2) return;
      if (ctx.sel && ctx.sel.chip != null) return place(ctx, ctx.sel.chip, k);
      if (tr.put[k] != null) return ctx.act(() => { delete tr.put[k]; tr.hint = ''; });
      ctx.toast('Drag a number here, or tap a number first');
    },
    mount(ctx) {
      W1.gestures(ctx, {
        noRing: () => true,
        // the ref is 'c<i>' (chip 0 is a ref too)
        grab: el => { const c = el.closest && el.closest('[data-chip]'); return c && ctx.s.tr.st === 2 && !ctx.s.all ? 'c' + c.dataset.chip : null; },
        over: (ref, p) => { const c = chipsOf(ctx)[+ref.slice(1)], k = slotAt(ctx, p); return { text: c ? c.t + (k ? ' → ' + roleOf(k) : '') : '', go: !!k }; },
        drop: (ref, p) => { const k = slotAt(ctx, p); if (k) return place(ctx, +ref.slice(1), k); ctx.draw(); },
      });
    },
    chipC(ctx, i) { return elC(ctx, `[data-chip="${i}"] rect`); },
    // where each chip goes in the plan's bar ({ box: chip }; tests and help)
    tryWant: ctx => { const M = ctx.dplan && ctx.dplan.M; return M ? solvedPut(M, chipsOf(ctx)) : null; },
    chips: ctx => chipsOf(ctx).map(c => c.t),
    help: [
      { demo: 'tap', say: 'Step 1: tap the bar that fits the story.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-pick="pw"] rect') || elC(ctx, '.wy-f button')] }) },
      { demo: 'drag', say: 'Step 2: drag each number onto a box on the bar. Or tap a number, then tap a box.', show: ctx => { const a = def.chipC(ctx, 0) || elC(ctx, '.wy-f button'); return { pts: [a, [a[0], a[1] - 60], [a[0], a[1] - 120]] }; } },
      { demo: 'tap', say: 'Step 3: work out the ?. Then tap it to check: the answer shows in blue.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-slot] rect') || elC(ctx, '.wy-f button')] }) },
    ],
    tips: ['Read the story twice: "Do parts join? Do two amounts compare? Are there equal parts?" Then pick the bar.',
      'Keyword traps: "more" does not always mean add. The longer bar shows who has more.',
      'A wrong box sends the number back with a hint: ask the class where it goes.',
      'Show me builds the bar one step at a time; the answer is blue at the end.'],
    coach: [HELPBTN],
    target, modelOf, init,
  };
  TK.define(def);
})();
