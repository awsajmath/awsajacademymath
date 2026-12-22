/* Kit tool: array (rows × columns of dots). Key and set-up keys as before: { k: 'array', rows, cols, split, showTotal, label }
   (+ total, answers / answer as the old tool's "?" values). rows or cols "?" are worked out from total and hidden until tapped;
   split: S splits after column S (5 × 7 = 5 × 5 + 5 × 2), the parts drawn red and yellow as before; showTotal: false leaves
   the total out of the header. On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a dot = split the array after
   its column (tap a dot by the split again = join); drag the split handle along the top; drag down across rows = color
   them; tap a "?" to show it. Under the picture: Rows − / +, Columns − / +; behind the gear: Split after − / +, Turn
   around. Show steps: each part's fact, then the total. Colours belong to the dots (they turn with Turn around). */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, clamp, num, int, icon, NS, P2S, R2S, elC, HELPBTN, pt, size, svgPt, T } = TK.util;
  if (!document.getElementById('tk-css-array')) {
    const st = document.createElement('style'); st.id = 'tk-css-array';
    st.textContent = `.wyt .ar-dot { stroke: var(--grid-edge); stroke-width: 2; cursor: pointer; }
.wyt .ar-dot.sel { stroke: var(--accent); stroke-width: 5; }
.wyt .ar-hit { fill: transparent; cursor: pointer; }
.wyt .ar-bg { fill: var(--win2); stroke: var(--line); stroke-width: 2; cursor: pointer; }
.wyt .ar-split { stroke: var(--grid-edge); stroke-width: 4; stroke-dasharray: 12 8; pointer-events: none; }
.wyt .ar-grip { fill: var(--accent); cursor: ew-resize; }
.wyt .ar-grip-t { fill: var(--accent-ink); pointer-events: none; }
.wyt .ar-gripline { stroke: var(--accent); stroke-width: 3; stroke-dasharray: 6 6; pointer-events: none; }
.wyt[data-tool="array"] .wy-pic { min-width: 100%; }
.wyt .ar-brace { fill: none; stroke: var(--muted); stroke-width: 3; stroke-linecap: round; pointer-events: none; }`;
    document.head.appendChild(st);
  }
  const RED = '#e63946', YEL = '#ffd23f', PAINT = '#1E88E5', MAX = 50;
  const isQ = v => typeof v === 'string' && v.trim() === '?';
  const did = (i, j) => i + '_' + j;
  const SP = 72, OX = 84, OY = 112;
  /* the drawing's box (the coordinates stay put: a dot is at OX + j * SP, OY + i * SP): the split handle and the columns
     label share one band over the array when the label fits beside the handle (else the handle goes over the label), the
     view starts at the top of that band (y0). A split's facts go under the array (braces), or beside it in a wide room
     (fr: each fact by a dot of its part's color), whichever draws the dots bigger (fluid: 'both') */
  // a split can stand at any column, 0 to the last (M18, Tim 8 Dec: 3 × 4 = 3 × 0 + 3 × 4): s.cut says there is one
  const on = s => !!s.cut;
  const facts = s => on(s) ? [[s.split, 's1'], [s.c - s.split, 's2']].map(([n, k]) => { const txt = `${s.r} × ${n} =`, val = String(s.r * n); return { n, k, txt, val, tw: txt.length * 15 + 8, bw: Math.max(52, val.length * 18 + 24) }; }) : [];
  function geo(s, fr) {
    fr = !!(on(s) && (fr != null ? fr : s._fr));
    const aw = s.c * SP, sx = OX + (on(s) ? s.split : s.c) * SP, lw = (String(s.c).length + 8) * 16;
    const lx = [OX + aw / 2, OX + lw / 2 + 4, OX + aw - lw / 2 - 4].find(x => x - lw / 2 >= OX - 22 && (x + lw / 2 < sx - 40 || x - lw / 2 > sx + 40));
    // under the array: each fact under its own brace when they fit side by side, else one fact a line (a dot of its
    // part's color first), so "3 × 1 = ?" and "3 × 3 = ?" never run into each other (M18, Tim's 4th example)
    const F = facts(s), cx = [OX + sx, sx + OX + aw].map(m => m / 2), half = f => (f.tw + f.bw) / 2;
    const side = F.length === 2 && cx[0] - half(F[0]) >= OX - 30 && cx[0] + half(F[0]) + 24 <= cx[1] - half(F[1]) && cx[1] + half(F[1]) <= OX + aw + 30;
    const one = lx != null, y0 = one ? OY - 66 : OY - 114, H = OY + s.r * SP + (on(s) && !fr ? (side ? 98 : 150) : 26), fx = OX + aw + 44;
    const sw = Math.max(0, ...F.map(f => 34 + f.tw + f.bw)), Wu = Math.max(OX + aw + 28, side ? 0 : OX + aw / 2 + sw / 2 + 20);
    const fw = Math.max(0, ...facts(s).map(f => 34 + f.tw + f.bw));
    return { W: fr ? fx + fw + 12 : Wu, side, y0, H: H - y0, fr, fx, lx: one ? lx : OX + aw / 2, ly: OY - (one ? 42 : 40), gy: OY - (one ? 42 : 88),
      x: j => OX + j * SP + SP / 2, y: i => OY + i * SP + SP / 2 };
  }
  // the facts' place for this room: beside the array when that draws it bigger
  function fitRoom(ctx) {
    const s = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, k = fr => { const G = geo(s, fr); return Math.min(rm.w / G.W, rm.h / (G.H + 8)); };
    Object.defineProperty(s, '_fr', { value: !!(on(s) && rm.w > 40 && rm.h > 40 && k(true) > k(false) * 1.03), writable: true, configurable: true, enumerable: false });
  }
  const fill = (s, i, j) => s.col[did(i, j)] || (on(s) && j >= s.split ? YEL : RED);
  function sync(s) { Object.keys(s.col).forEach(id => { const [i, j] = id.split('_').map(Number); if (i >= s.r || j >= s.c) delete s.col[id]; }); if (s.split > s.c) s.split = s.c; }

  /* ================================================================ the problem, read for the array family
     (array, equalgroups, pa_areamodel, factorpairs, grid; 22 Dec). AwsajArr.words(P) -> the problem's words with each empty
     box as [its answer], and its answer line. AwsajArr.goal(P, R, C, T) -> what this picture (R rows of C, T in all) has to
     find in that problem, or null when the picture is not the problem's sum:
       { kind, a, b, R, C, T, rem, pre: [sums before], post: [sums after], end (the last number), verdict }
     kind: 'mul' a × b = [T], 'add' C + C + ... = [T], 'rows' "R rows of C", 'div' T ÷ a = [b] (by: 'share' | 'group'),
     'miss' a × [b] = T, 'frac' n/d of T, 'whole', 'double', 'square', 'area', 'factor', 'turn', 'tell' (count the rows, then
     each row). A goal is given only when its last number is the problem's own answer. */
  const ARR = window.AwsajArr = window.AwsajArr || {};
  const near = (x, y) => Number.isFinite(x) && Number.isFinite(y) && Math.abs(x - y) < 1e-9;
  const nf = x => { const v = parseFloat(String(x).replace(/,/g, '')); return Number.isFinite(v) ? v : NaN; };
  const SGN = { '×': '*', x: '*', '*': '*', '·': '*', '÷': '/', '+': '+', '−': '-', '-': '-', '–': '-' };
  const calc = (a, op, b) => op === '*' ? a * b : op === '/' ? a / b : op === '+' ? a + b : a - b;
  // a hidden side is only worked out when the words give the total and the other side ("40 cakes in boxes of 10")
  ARR.asks = (S, P) => { const v = S.rev || {}; if (v.r && v.c || !v.r && !v.c || near(S.r, S.c) && /square number/i.test(ARR.words(P).t)) return true; const g = TK.numsIn(ARR.words(P).t.replace(/\[[^\]]*\]/g, ' ')); return g.some(x => near(x, S.r * S.c)) && g.some(x => near(x, v.r ? S.r : S.c)); };
  // the PDF view shows the sheet's box: its empty boxes hold no answers; the same problem on the slide does
  ARR.twin = el => { if (el.closest && el.closest('#stage')) return null; const k = x => { const c = x.cloneNode(true); c.querySelectorAll('.answer, .a, .num, .badge, .stars, svg, .jbox, .sbox').forEach(y => y.remove()); return c.textContent.replace(/[^a-z0-9×÷+−=/?]/gi, '').toLowerCase(); }, t = k(el); return t.length > 8 && [...document.querySelectorAll('#stage .ylist > li, #stage .wcell, #stage .acell, #stage .ccell, #stage .ecell')].find(x => { const u = k(x); return u === t || u.length > 12 && (t.startsWith(u) || u.startsWith(t)) && Math.abs(t.length - u.length) < 12; }) || null; };
  ARR.words = P => {
    let el = null; try { el = TK.probEl(); } catch (e) { /* */ }
    const flat = x => String(x || '').replace(/[‘’`]/g, "'").replace(/(\d)\s*(cm|mm|km|m|in|ft|yd)(?=\d)/g, '$1 $2 ').replace(/([a-z²³)\]])([.?!:])(?=\d|[A-Z])/g, '$1$2 ').replace(/→\s*(?=[×÷+−])/g, ' ').replace(/([×÷+−]\s*\d+)\s*→\s*(?=\?|\[|□|_)/g, '$1 = ').replace(/=\s*\?/g, '= [?]').replace(/[□▢]|_{2,}/g, ' [?] ').replace(/\s+/g, ' ').trim();
    if (!el || !P) return { t: flat(P && P.text), at: '', el };
    const same = z => String(z || '').replace(/\s+/g, '').slice(0, 24);
    let own = true; try { own = !P.text || same(TK.textOf(el)) === same(P.text); } catch (e) { /* */ }
    if (!own) return { t: flat(P.text), at: '', el: null };
    const tw = !el.querySelector('.answer, .a') && !el.querySelector('.jbox[data-an]') ? ARR.twin(el) : null; if (tw) el = tw;
    const c = el.cloneNode(true), sec = el.closest && el.closest('section'), one = sec && sec !== el && sec.querySelectorAll('.wcell, .acell, .ccell, .ecell, .ylist > li').length <= 1;
    const A = el.querySelector('.answer, .a') || (one ? sec.querySelector('.answer') : null), at = A ? flat(TK.textOf(A, true)).replace(/^\s*Answer\s*:?\s*/i, '') : '';
    c.querySelectorAll('.bar, .wtag, .st, .answer, .a, .badge, .num, .stars').forEach(x => x.remove());
    c.querySelectorAll('.jbox, .sbox').forEach(x => { x.replaceWith(document.createTextNode(' [' + (x.getAttribute('data-an') || '?') + '] ')); });
    c.querySelectorAll('.spick, .sch').forEach(x => { x.before(document.createTextNode(' | ')); x.after(document.createTextNode(' | ')); });
    return { t: flat(TK.textOf(c, false, true)), at, el };
  };
  const NUM = '\\d[\\d,]*(?:\\.\\d+)?', TRM = `(?:${NUM}|\\[[^\\]]*\\])`, OPR = '[×x*·÷+−–-]';
  // every sum in a text, in order: { a, op, b, r, u: which place is the empty box, n: how many times (4 + 4 + 4) }
  ARR.sums = txt => {
    let t = ' ' + String(txt || '').replace(/(\d)\s*(?:cm|mm|km|m|kg|g|ml|L|°)[²³]?(?=\s*[×÷+−=-]|\s*$)/g, '$1') + ' ';
    const out = [], val = x => x == null ? NaN : /^\[/.test(x) ? nf(x.slice(1, -1)) : nf(x), box = x => /^\[/.test(String(x || ''));
    const add = (a, op, b, r, u) => {
      if (u === 'r' || !Number.isFinite(r)) { if (!Number.isFinite(a) || !Number.isFinite(b)) return null; const v = calc(a, op, b); if (Number.isFinite(r) && !near(r, v)) { if (op === '/' && r === Math.floor(v)) { const e = { a, op, b, r, rem: a - r * b, u: 'r' }; out.push(e); return e; } const e = { a, op, b, r: v, u: 'r', claim: r }; out.push(e); return e; } const e = { a, op, b, r: v, u: u || 'r' }; if (op === '/' && !Number.isInteger(v) && Number.isInteger(a) && Number.isInteger(b)) { e.r = Math.floor(v); e.rem = a - e.r * b; } out.push(e); return e; }
      if (!Number.isFinite(b)) b = op === '*' ? r / a : op === '/' ? a / r : op === '+' ? r - a : a - r;
      if (!Number.isFinite(a)) a = op === '*' ? r / b : op === '/' ? r * b : op === '+' ? r - b : r + b;
      if (!near(calc(a, op, b), r)) return null;
      const e = { a, op, b, r, u }; out.push(e); return e;
    };
    // ( ) and [( ) ...] first: 6 × (5 + 1) is 5 + 1 = 6, then 6 × 6
    for (let k = 0; k < 4; k++) t = t.replace(new RegExp(`\\(\\s*(${NUM})\\s*(${OPR})\\s*(${NUM})\\s*\\)`), (m, a, o, b) => { const e = add(nf(a), SGN[o], nf(b), NaN, 'p'); return e ? ' ' + e.r + ' ' : m; });
    const re = new RegExp(`(?<![\\d.,/)])(${TRM})((?:\\s*${OPR}\\s*${TRM})+)(?:\\s*=\\s*(${TRM})?(?!\\s*${OPR})(?:\\s*r\\s*(${TRM}))?)?(?!\\s*\\/\\s*\\d)`, 'g');
    let m; while ((m = re.exec(t))) {
      const rest = [...m[2].matchAll(new RegExp(`(${OPR})\\s*(${TRM})`, 'g'))].map(q => [SGN[q[1]], q[2]]), T0 = [m[1]].concat(rest.map(q => q[1])), O = rest.map(q => q[0]), r = m[3], hasEq = /=/.test(m[0]);
      if (O.length === 1 && O[0] === '+' && Number.isFinite(val(T0[0])) && near(val(T0[0]), val(T0[1])) && val(T0[0]) > 0) out.push({ a: 2, op: '*', b: val(T0[0]), r: 2 * val(T0[0]), u: 'r', n: 2, eq: hasEq, boxr: hasEq, at: m.index });
      if (O.length === 1) { const e = add(val(T0[0]), O[0], val(T0[1]), hasEq ? val(r) : NaN, box(r) || (hasEq && r == null) ? 'r' : box(T0[0]) ? 'a' : box(T0[1]) ? 'b' : 'r'); if (e) { e.eq = hasEq; e.boxr = box(r) || (hasEq && r == null); e.at = m.index; } continue; }
      const V = T0.map(val);
      if (O.every(o => o === '+') && V.filter(Number.isFinite).every(v => near(v, V.find(Number.isFinite))) && Number.isFinite(V.find(Number.isFinite))) {
        const v = V.find(Number.isFinite), n = V.length, e = { a: n, op: '*', b: v, r: n * v, u: 'r', n, eq: hasEq, boxr: hasEq, at: m.index }; out.push(e); continue; }
      if (!V.every(Number.isFinite)) continue;
      // × and ÷ first, then left to right
      const W = V.slice(), Q = O.slice(); let ok = true;
      while (Q.length && ok) { let i = Q.findIndex(o => o === '*' || o === '/'); if (i < 0) i = 0; const e = add(W[i], Q[i], W[i + 1], NaN, 'r'); if (!e || e.rem) { ok = false; break; } e.at = m.index; e.boxr = true; e.eq = hasEq; W.splice(i, 2, e.r); Q.splice(i, 1); }
    }
    return out;
  };
  const FWD = { half: 2, halves: 2, third: 3, thirds: 3, quarter: 4, quarters: 4, fourth: 4, fourths: 4, fifth: 5, fifths: 5, sixth: 6, sixths: 6, eighth: 8, eighths: 8, tenth: 10, tenths: 10 }, NWD = { a: 1, one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10 };
  // "2/3 of 15", "half of 10", "a fourth of [20] is 5"
  ARR.fracIn = t => {
    let m = t.match(/(?<![\d.])(\d+)\s*\/\s*(\d+)\s+of\s+(?:the\s+|a\s+number\s+|an\s+amount\s+|QR\s*)?(\[[^\]]*\]|\d[\d,]*)(?![\d/]|\.\d)/i), n, d, N;
    if (m) { n = +m[1]; d = +m[2]; N = m[3]; } else {
      m = t.match(/\b(?:(a|one|two|three|four|five|\d+)\s+)?(half|halves|thirds?|quarters?|fourths?|fifths?|sixths?|eighths?|tenths?)\s*(?:\((?:quarters?|fourths?)\)\s*)?of\s+(?:the\s+)?(\[[^\]]*\]|\d[\d,]*)(?![\d/]|\.\d)/i);
      if (!m) {
        const pc = t.match(/(?<![\d.])(\d+)%\s+of\s+(?:the\s+|QR\s*)?(\d[\d,]*)(?![\d/%]|\.\d)/i);
        if (pc) { const p = +pc[1], D = p === 50 ? [1, 2] : p === 25 ? [1, 4] : p === 75 ? [3, 4] : p === 20 ? [2, 10] : p % 10 === 0 && p < 100 ? [p / 10, 10] : null; return D ? { n: D[0], d: D[1], N: nf(pc[2]), box: false, pct: p } : null; }
        const q = t.match(/(?<![\d.])(\d+)\s*\/\s*(\d+)\s+(?:of\s+(?:them|his|her|the|these)|are|is|were)\b/i) || (x => x && [0, NWD[(x[1] || 'a').toLowerCase()] || +x[1], FWD[x[2].toLowerCase()]])(t.match(/\b(a|one|two|three|four|five)\s+(half|thirds?|quarters?|fourths?|fifths?|sixths?|eighths?|tenths?)\s+(?:of\s+(?:them|his|her|the|these)|are|is|were)\b/i));
        const g0 = q && TK.numsIn(t.replace(/\[[^\]]*\]|\d+\s*\/\s*\d+/g, ' ')); if (!q || g0.length !== 1 || /each has|gives?\b|\bleft\. how much did/i.test(t)) return null;
        return { n: +q[1], d: +q[2], N: g0[0], box: false };
      }
      n = m[1] ? (NWD[m[1].toLowerCase()] || +m[1]) : 1; d = FWD[m[2].toLowerCase()]; N = m[3];
    }
    const bx = /^\[/.test(N); return { n, d, N: bx ? nf(N.slice(1, -1)) : nf(N), box: bx };
  };
  const VERD = /^\s*(true|false|yes|no)\b/i;
  // the answers a problem holds: its boxes, its answer line, the answers listed for it
  ARR.vals = P => { const w = ARR.words(P); return [...w.t.matchAll(/\[([^\]]*)\]/g)].flatMap(m => TK.numsIn(m[1])).concat((P.ans || []).map(Number), TK.numsIn(w.at)).filter(Number.isFinite); };
  // the sum in the words is a fact that is given, not the question ("I know 8 × 7 = 56. 80 × 7 =")
  ARR.known = P => /\bI know\b|^\W*(?:.{0,40}[.!★]\s*)?Use \d+ [×÷] \d+ = \d+|\d × \d+ = × \d|corner|\bprime\b|\bfactors\b|factor pair|volume|cubed|triangle|radius|diameter|true false.*true false|L shape|sequences?\b|carton|unit fraction|1\/\d/i.test(String(P.text || ''));
  ARR.goal = (P, R, C, T, o) => {
    o = o || {}; T = T == null ? R * C : T;
    const { t, at } = o.w || ARR.words(P), S = ARR.sums(t), Sa = ARR.sums(at);
    const boxes = [...t.matchAll(/\[([^\]]*)\]/g)].flatMap(m => TK.numsIn(m[1])), V = boxes.concat((P.ans || []).map(Number)).concat(TK.numsIn(at)).filter(Number.isFinite);
    const given = TK.numsIn(t.replace(/\[[^\]]*\]/g, ' ')), inV = x => V.some(v => near(v, x)), inG = x => given.some(v => near(v, x));
    const verd = (at.match(VERD) || [])[1], pickV = /\b(true|yes|agree)\b/i.test(t) && verd && !/(true|false).*[.,;·]\s*(true|false)/i.test(at) ? verd.charAt(0).toUpperCase() + verd.slice(1).toLowerCase() : null;
    if (/\bperimeter\b/i.test(t) && !/\barea\b/i.test(t) && !(/equal sides|regular|octagon|hexagon|pentagon|\d \+ \d|sides of/i.test(t) && !/rectang|square/i.test(t))) return null;
    const G = (kind, x) => Object.assign({ kind, R, C, T, pre: [], post: [], verdict: pickV, t, at, given }, x);
    const isMul = e => e.op === '*' && near(e.r, T) && ((near(e.a, R) && near(e.b, C)) || (near(e.a, C) && near(e.b, R)));
    const isDiv = e => e.op === '/' && (near(e.b, R) || near(e.b, C)) && (e.rem ? e.rem === e.a - T && e.rem < e.b && near(e.b * e.r, T) : near(e.a, T) && near(e.r, T / e.b));
    // the sums that lead to this one and the ones that use its answer (from the answer line, else the words)
    const chain = (list, e, k) => {
      const pre = [], post = [], i = list.indexOf(e); let v = [e.a, e.b];
      for (let j = i - 1; j >= 0 && pre.length < 2; j--) { const q = list[j]; if (q.rem || !v.some(x => near(x, q.r)) || inG(q.r) || (isMul(q) || isDiv(q))) break; pre.unshift(q); v = [q.a, q.b]; }
      let r = k; for (let j = i + 1; j < list.length && post.length < 2; j++) { const q = list[j]; if (q.rem || !(near(q.a, r) || near(q.b, r)) || q.u === 'p') break; if (isMul(q) || isDiv(q) || (near(q.r, r) && q.op !== '+')) break; post.push(q); r = q.r; }
      return { pre, post, end: r };
    };
    const byWord = e => new RegExp(`groups? of ${e.b}\\b|in ${e.b}s\\b|${e.b} in each`, 'i').test(t) && near(e.b, C) ? 'group' : near(R, C) ? (/groups? of|in a (?:row|box|bag|pack)|each (?:row|box|bag|pack|team) has/i.test(t) && !/shar|equal(?:ly)? (?:in)?to|into \d+/i.test(t) ? 'group' : 'share') : near(e.b, R) ? 'share' : 'group';
    if (/prime|\bfactors\b|factor pair|factor bug|rainbow|volume|cubed/i.test(t) && !/is a factor|a factor of/i.test(t)) return null;
    if (boxes.some(x => !Number.isInteger(x)) || /\d\.\d/.test(t) && !/QR/.test(t)) return null;
    // 1 fraction of an amount, half of, the whole from a part
    const f = ARR.fracIn(t);
    if (f && f.n >= 1 && f.d >= 2 && f.n < f.d && Number.isFinite(f.N)) {
      const q = f.N / f.d;
      if (Number.isInteger(q) && near(f.N, T) && (near(R, f.d) || near(C, f.d))) {
        const by = near(R, f.d) ? 'r' : 'c';
        if (f.box) return pickV ? null : G('whole', { n: f.n, d: f.d, pct: f.pct, q, by, end: f.N });
        const lf = /\bleft\b|how far is left/i.test(t) && !inV(f.n * q) && inV(f.N - f.n * q);
        if (lf) return G('frac', { n: f.n, d: f.d, pct: f.pct, q, by, end: f.N - f.n * q, left: true });
        if (inV(f.n * q) || !V.length) return G('frac', { n: f.n, d: f.d, pct: f.pct, q, by, end: f.n * q, left: false });
      }
      return null;
    }
    // 2 this picture's own sum in the words, with an empty box
    const S1 = S.filter(e => e.claim == null || pickV);
    // 3 + 3 + 3 + 3 = 12 (or = [4] × [3]): the addition, and the × it is written as
    const ad = S1.find(e => e.n && near(e.a, R) && near(e.b, C)), wr = ad && boxes.length && boxes.every(x => near(x, R) || near(x, C)) && boxes.some(x => near(x, R));
    if (ad && !pickV && (!V.length || inV(T) || wr)) return G('add', { a: R, b: C, u: 'r', end: T, wr: !!wr || S1.some(e => !e.n && isMul(e)) || /multiplication/i.test(t) });
    const asked = S1.filter(e => e.boxr || e.u === 'a' || e.u === 'b' || !e.eq || pickV), mine = asked.find(e => !e.n && (isDiv(e) || isMul(e)) && !(e.u === 'a' && !e.eq)) || null;
    if (mine && pickV && mine.eq && !mine.boxr && mine.claim == null && !mine.rem && /^(False|No)$/.test(pickV)) return null;      // the sum is right: something else in the claim is wrong
    if (mine) {
      const e = mine, turn = S.filter(isMul).length > 1 && /=/.test(t) && S.filter(isMul).some(q => near(q.a, e.b) && near(q.b, e.a) && !near(q.a, q.b));
      const k = e.op === '/' ? (e.u === 'a' ? e.a : e.u === 'b' ? e.b : e.r) : e.u === 'a' ? e.a : e.u === 'b' ? e.b : e.r, c = e.u === 'r' ? chain(S, e, k) : { pre: S.filter(q => q.u === 'p' && (near(q.r, e.a) || near(q.r, e.b))), post: [], end: k };
      if (e.u === 'r' && !c.post.length) { const ea = Sa.find(q => q.op === e.op && near(q.a, e.a) && near(q.b, e.b)), ca = ea && chain(Sa, ea, k); if (ca && ca.post.length && !boxes.some(x => near(x, k))) { c.post = ca.post; c.end = ca.end; } if (ca && ca.pre.length && !c.pre.length) c.pre = ca.pre; }
      if (/doubl/i.test(t) && !c.post.length && boxes.length > 1 && near(boxes[boxes.length - 1], 2 * c.end)) { c.post = [{ a: k, op: '+', b: k, r: 2 * k, u: 'r' }]; c.end = 2 * k; }
      if (V.length && !inV(c.end) && !pickV) return null;
      const x = { a: e.a, b: e.b, pre: c.pre, post: c.post, end: c.end, u: e.u, e };
      if (e.op === '/') { if (e.u === 'a') return G('mul', Object.assign(x, { a: e.r, b: e.b, back: true })); return G('div', Object.assign(x, { by: e.u === 'b' ? (near(e.r, R) ? 'group' : 'share') : byWord(e), rem: e.rem || 0, u: e.u })); }
      if (e.u !== 'r') return G('miss', Object.assign(x, { by: near(e.u === 'b' ? e.a : e.b, R) && !(near(R, C)) ? 'r' : near(R, C) ? 'r' : 'c' }));
      return G(turn && c.post.length === 0 ? 'turn' : 'mul', x);
    }
    // 3 a claim about this picture's sum ("Eman says 1 × 8 = 9", "Is 6 a factor of 42?")
    let m = t.match(/\bis\s+(\d+)\s+a\s+(?:common\s+)?factor\s+of\s+(\d[\d,]*)/i) || t.match(/(?<!\d)(\d+)\s+is\s+a\s+factor\s+of\s+(\d[\d,]*)/i);
    if (m && (near(+m[1], R) || near(+m[1], C)) && /factor/i.test(t)) {
      const k = +m[1], N = nf(m[2]), q = Math.floor(N / k), rem = N - q * k;
      if (near(q * k, T) || near(N, T)) if ( !(verd && (rem ? /^(yes|true)/i : /^(no|false)/i).test(verd))) return G('factor', { a: k, b: q, N, rem, by: near(k, C) ? 'c' : 'r', end: q, verdict: /true/i.test(t) ? (rem ? 'False' : 'True') : rem ? 'No' : 'Yes' });
      return null;
    }
    // 4 the picture's sum in the answer line: a word problem's own working
    const ea = Sa.find(e => isDiv(e)) && !Sa.some(isMul) ? Sa.find(isDiv) : Sa.find(e => isMul(e) || isDiv(e));
    if (ea) {
      const k = ea.r, c = chain(Sa, ea, k), last = Sa[Sa.length - 1], multi = Sa.length - c.pre.length - c.post.length - 1;
      const nums = c.pre.length ? [] : [ea.a, ea.b].filter(x => !inG(x));
      if ((multi === 0 || near(last.r, c.end) || boxes.some(x => near(x, c.end)) || pickV) && (nums.length <= 1)) {
        const x = { a: ea.a, b: ea.b, pre: c.pre, post: c.post, end: c.end, u: 'r', fromAns: true, tell: nums.length > 0 || (!given.length) };
        if (ea.op === '/') { if (!inG(ea.a) && !c.pre.length) return null; return G('div', Object.assign(x, { by: byWord(ea), rem: ea.rem || 0 })); }
        if (inG(T) && !inG(R) !== !inG(C) && !c.pre.length && !c.post.length) { const kn = inG(R) ? R : C; if (/each|share|every|equal|into|groups?|how many/i.test(t)) return G('div', { a: T, b: kn, by: kn === R ? 'share' : 'group', rem: 0, end: T / kn, u: 'r', pre: [], post: [] }); }
        if (nums.length && x.pre.length + x.post.length === 0 && !given.length) return G('tell', Object.assign(x, { end: T }));
        return nums.length ? null : G('mul', x);
      }
      if (multi > 0 && pickV == null) return null;
    }
    const g2 = given.filter(x => x > 0), only = xs => g2.filter(x => !xs.some(y => near(x, y))).length === 0;
    const clean = V.length ? V : null, single = boxes.length === 1 || (!boxes.length && TK.numsIn(at).length <= 2);
    // 5 words: rows of, groups of, double, squared, area
    if ((m = t.match(/(?<![\d.,])(\d+)\s+(?:equal\s+)?(?:groups?|rows?|lots?|sets?|columns?)\s+of\s+(\d+)(?![\d.,]\d)/i)) && +m[1] * +m[2] === T && ((+m[1] === R && +m[2] === C) || (+m[1] === C && +m[2] === R)) && (!clean || inV(T) || /\bdraw\b/i.test(t)) && only([R, C, T, 1]) && !pickV)
      return G('rows', { a: +m[1], b: +m[2], u: 'r', end: T, word: /columns? of/i.test(m[0]) ? 'columns' : /group/i.test(m[0]) ? 'groups' : 'rows' });
    if ((m = t.match(/\b(?:double|twice)\s+(\d+)/i)) && (near(+m[1], C) && R === 2 || near(+m[1], R) && C === 2) && (!clean || inV(T))) return G('double', { a: 2, b: +m[1], u: 'r', end: T });
    if ((m = t.match(/(?<!\d)(\d+)\s*²/)) && +m[1] === R && R === C && (!clean || inV(T))) return G('square', { a: R, b: C, u: 'r', end: T });
    if ((m = t.match(/\bhow many (\d+)s (?:are )?(?:in|make) (\d+)/i)) && +m[2] === T && (+m[1] === R || +m[1] === C)) return G('div', { a: T, b: +m[1], by: +m[1] === C ? 'group' : 'share', rem: 0, u: 'r', end: T / +m[1] });
    const L = [...t.matchAll(/(?<![\d.])(\d{1,2})\s*(cm|mm|km|m|in|inches|ft|feet|yd|units?)\b/gi)].map(x => [+x[1], x[2].toLowerCase()]);
    if (/\barea\b/i.test(t) && !/triangle|parallelogram|shape|each has|perimeter|draw/i.test(t) && L.length === 2 && ((L[0][0] === R && L[1][0] === C) || (L[0][0] === C && L[1][0] === R)) && (!clean || inV(T))) return G('area', { a: L[0][0], b: L[1][0], u: 'r', end: T, unit: ({ inches: 'in', feet: 'ft' })[L[0][1]] || L[0][1] });
    // count in 5s: 5, 10, 15, [20]
    const sk = boxes.length ? boxes : [...new Set(V)];
    if ((m = t.match(/^\W*(?:[A-Za-z .]{0,24})?((?:\d+,\s*){2,}\d*)/)) && boxes.length === 1 && near(boxes[0], T) && given.length >= 2 && given.every((x, i) => near(x, (i + 1) * C)) && near(T, (given.length + 1) * C)) return G('skip', { a: R, b: C, u: 'r', end: T, boxes });
    if ((m = t.match(/\bin\s+(\d+)s\b/i)) && /count/i.test(t) && +m[1] === C && sk.length && sk.every((x, i) => x % C === 0 && x / C <= 12 && x > 0 && (!i || x > sk[i - 1])) && !/back|how many|start/i.test(t)) return G('skip', { a: R, b: C, u: 'r', end: Math.max(...sk), boxes: sk });
    const says = verd && /^yes/i.test(verd) || /^\s*fair\b/i.test(at);
    if (says && /\bequal(?:ly)?\b|\bfair\b|same number|(?:groups|parts) show (?:halves|thirds|fourths|fifths)|groups halves/i.test(t) && R > 1 && R <= 8 && given.every(x => [R, C, T].some(y => near(x, y))) && !/shape|area|each part|says/i.test(t)) return G('equal', { a: R, b: C, u: 'r', end: C, verdict: /fair\b/i.test(at) && !verd ? 'Fair' : 'Yes', fair: /\bfair\b/i.test(t), show: (t.match(/show (halves|thirds|fourths|fifths)/i) || [])[1] || (/groups halves/i.test(t) ? 'halves' : '') });
    const N = o.N || T, rm = N - T, og = (m = t.match(/\b(?:groups?|towers?|loops?|rings?|bunch(?:es)?|sets?)\s+(?:around\s+each\s+group\s+)?of\s+(\d+)/i)) && +m[1];
    if (og === C && R <= 12 && rm < C && given.every(x => [N, C].some(y => near(x, y))) && /how many|count|circle|put|draw|show|loop|find/i.test(t) && !pickV && !/draw 1 more|equal\?|which|picture/i.test(t) && (!V.length || inV(R) || (rm && inV(rm)) || inV(N)) && (rm || V.length)) return G('div', { a: N, b: C, by: 'group', rem: rm, end: R, u: 'r' });
    if (rm && rm < R && inG(N) && inG(R) && given.every(x => [N, R].some(y => near(x, y))) && /shar|between|into|groups|each/i.test(t) && (!V.length || inV(C) || inV(rm)) && !pickV) return G('div', { a: N, b: R, by: 'share', rem: rm, end: C, u: 'r' });
    if (pickV) return null;
    // the boxes are this picture's rows, columns and total
    if (boxes.length >= 2 && boxes.every(x => [R, C, T].some(y => near(x, y))) && boxes.some(x => near(x, R)) && boxes.some(x => near(x, C)) && only([R, C, T, 1]) && !/pack|ratio|for every|array|two|2 multipl|rule|prime|month/i.test(t)) return G('tell', { a: R, b: C, u: 'gc', end: boxes.some(x => near(x, T)) ? T : C, all: boxes.some(x => near(x, T)), word: /columns? of/i.test(t) ? 'columns' : /groups/i.test(t) ? 'groups' : 'rows' });
    // 6 a story: the 2 numbers are in the words and the answer is the total, or the total and one side are, and the answer is the other side
    if (V.length && single) {
      const v0 = boxes.length ? boxes[0] : TK.numsIn(at)[0];
      if (near(v0, T) && inG(R) && inG(C) && only([R, C, 1]) && (R !== C || g2.length >= 2)) return G('mul', { a: R, b: C, u: 'r', end: T, story: true });
      if (inG(T) && inG(R) && only([T, R, 1]) && near(v0, C)) return G('div', { a: T, b: R, by: 'share', rem: 0, u: 'r', end: C, story: true });
      if (inG(T) && inG(C) && only([T, C, 1]) && near(v0, R)) return G('div', { a: T, b: C, by: 'group', rem: 0, u: 'r', end: R, story: true });
      // one side is worked out first: 3 boxes hold 36 pencils, so 1 box holds 12; 7 boxes hold 7 × 12
      if (near(v0, T) && g2.length === 3) for (const [k, z] of [[R, C], [C, R]]) { const two = g2.slice(), i = two.findIndex(x => near(x, k)); if (i < 0) continue; two.splice(i, 1); two.sort((x, y) => y - x);
        if (near(two[0] / two[1], z) && z > 1) return G('mul', { a: z, b: k, u: 'r', end: T, story: true, pre: [{ a: two[0], op: '/', b: two[1], r: z, u: 'r' }] }); }
        // "How many groups of 5 can you make from 35?"
      // 7 the numbers in the words are only this picture's: count the rows, then what each has
      if ([R, C, T].some(x => near(v0, x)) && only([R, C, T, 1]) && !(inG(T) && !inG(R) && !inG(C)) && /how many|area|count|total|squares|find|\ball\b/i.test(t) && !/tiger|circle\s*=|triangle|cubes?\b|half|parts|greater|radius|meter|digit|equal\?|double|next|shape|volume|length|draw|more|rule|square m\b.*\//i.test(t) && !/\d\/\d/.test(at))
        return G('tell', { a: R, b: C, u: 'r', end: v0, word: /groups?|plates?|bags?/i.test(t) ? 'groups' : 'rows', find: near(v0, T) ? 't' : near(v0, R) && !near(v0, C) ? 'r' : 'c' });
    }
    return null;
  };
  /* ---------------------------------------------------------------- the Show me picture. ARR.scene(D, w, h) -> { svg, W, H }
     drawn in screen px for the room, so every label keeps a readable size. D is plain data (it lives in the tool's state):
       look 'dots' | 'tiles' (area) | 'plates' (equal groups) | 'box' (area model parts); R, C; col: how the dots are
       colored ('row', 'colm', 'split'), sp / sr: split after this column / row; lit: only the first n rows (or columns with
       ax 'c') are in color; fill: dots in each row so far; show: rows on show; rl, cl: the row and column labels
       { t, k }; tot: a running total by each row (or under each column with ax 'c'); parts: each part's fact; ex: counters left
       over; x: dots crossed out; add: dots added; cap: a line under the picture.
     k: 'y' a number the problem gives, 'o' / 'g' the parts, 'a' the answer (blue), 'q' still to find, 'n' plain */
  const HUE = { o: ['#ffd8b5', '#e07a1f', '#8a4308'], g: ['#cdeedb', '#1e8a4c', '#0f5a2f'], y: ['#fde68a', '#d4a514', '#1d2733'], a: ['#E3EEFF', '#1857b8', '#1857b8'], q: ['#ffffff', '#B4530A', '#B4530A'], n: ['#ffffff', '#6B6158', '#1d2733'] };
  const DOT = { o: '#e07a1f', g: '#1e8a4c', p: '#e8e2d8', x: '#9aa7b4' };
  const twd = (t, f) => [...String(t)].reduce((a, c) => a + (/[ .,:'1]/.test(c) ? 0.36 : /[mw%W]/.test(c) ? 0.9 : /[0-9×÷+=−?A-Z]/.test(c) ? 0.66 : 0.58), 0) * f;
  const e1 = v => (+v).toFixed(1);
  // a label on a chip (k 'n' and 't': no chip, only the words)
  function chip(id, x, y, t, f, k, o) {
    o = o || {}; const c = HUE[k] || HUE.n, bare = k === 't', w = twd(t, f) + (bare ? 0 : f * 0.7), h = f * 1.35, x0 = o.a === 'end' ? x - w : o.a === 'start' ? x : x - w / 2;
    return `<g data-m="${id}" pointer-events="none">` + (bare ? '' : `<rect x="${e1(x0)}" y="${e1(y - h / 2)}" width="${e1(w)}" height="${e1(h)}" rx="${e1(f * 0.3)}" fill="${c[0]}" stroke="${c[1]}" stroke-width="2.5"${k === 'q' ? ' stroke-dasharray="7 5"' : ''}/>`) +
      `<text x="${e1(x0 + w / 2)}" y="${e1(y + f * 0.05)}" text-anchor="middle" dominant-baseline="central" font-size="${e1(f)}" font-weight="800" fill="${bare ? '#1d2733' : c[2]}">${esc(t)}</text></g>`;
  }
  const chipW = (t, f, k) => twd(t, f) + (k === 't' ? 0 : f * 0.7);
  function dotAt(x, y, r, c, tiles, id) {
    const f = DOT[c] || c, gh = c === '-';
    if (gh) return tiles ? `<rect x="${e1(x - r)}" y="${e1(y - r)}" width="${e1(2 * r)}" height="${e1(2 * r)}" fill="#fff" stroke="#b9afa2" stroke-width="1.5"/>` : `<circle cx="${e1(x)}" cy="${e1(y)}" r="${e1(r)}" fill="#fff" stroke="#b9afa2" stroke-width="2" stroke-dasharray="4 4"/>`;
    return tiles ? `<rect x="${e1(x - r)}" y="${e1(y - r)}" width="${e1(2 * r)}" height="${e1(2 * r)}" fill="${f === DOT.p ? '#dbe7f3' : f}" stroke="#fff" stroke-width="1.5" data-d1="${id || ''}"/>` : `<circle cx="${e1(x)}" cy="${e1(y)}" r="${e1(r)}" fill="${f}" stroke="rgba(0,0,0,.35)" stroke-width="1.5" data-d1="${id || ''}"/>`;
  }
  ARR.scene = (D, w, h) => {
    w = Math.max(240, w || 640); h = Math.max(150, h || 300);
    if (ARR.looks && ARR.looks[D.look]) return ARR.looks[D.look](D, w, h);      // a look from another file (grid.js: 'poly')
    if (D.look === 'box') return boxScene(D, w, h);
    if (D.look === 'plates') return plateScene(D, w, h);
    if (D.look === 'frac') return fracScene(D, w, h);
    if (D.look === 'pairs') return pairScene(D, w, h);
    if (D.look === 'two') return listScene(D, w, h);
    const R = D.R, C = D.C, tiles = D.look === 'tiles', fs = clamp(Math.min(w / 22, h / 9), 19, 32), pad = 8, ax = D.ax === 'c';
    const sp = D.sp > 0 && D.sp < C ? D.sp : 0, sr = D.sr > 0 && D.sr < R ? D.sr : 0, gap = (sp || sr) && !D.join ? fs * 0.9 : 0;
    const mp = tiles ? 0 : Math.max(R, C) <= 5 ? 14 : 8;      // the soft mat the dots sit on, with room around it (Tim, 22 Dec)
    const L = mp + (D.rl ? chipW(D.rl.t, fs, D.rl.k) + 26 : 0), top = mp + (D.cl ? fs * 1.35 + 20 : 4);
    const tf = clamp(fs * 0.95, 17, 30), totW = D.tot && !ax ? Math.max(...D.tot.map(t => t ? chipW(t.t, tf, t.k) : 0)) + 18 : 0;
    const facts = D.parts || [], fr = facts.length && sr ? Math.max(...facts.map(p => p ? chipW(p.t, fs, p.k) : 0)) + 20 : 0, fb = facts.length && !sr ? fs * 1.35 + 14 : 0;
    const totB = D.tot && ax ? tf * 1.35 + 10 : 0, capH = D.cap ? fs * 1.35 + 12 : 0, exR = D.ex ? 1 : 0, addR = D.add ? Math.ceil(D.add / C) : 0;
    const room = [w - 2 * pad - L - mp - totW - fr - (sp ? gap : 0), h - 2 * pad - top - mp - fb - totB - capH - (sr ? gap : 0) - (exR || addR ? 10 : 0)];
    const cell = Math.max(5, Math.min(room[0] / Math.max(C, D.trk ? C : C, D.ex || 0), room[1] / (R + exR + addR), 74) * (mp > 8 ? 0.92 : 1)), aw = cell * C + (sp ? gap : 0), ah = cell * R + (sr ? gap : 0);
    const rgt = mp + Math.max(totW, fr), allW = L + aw + rgt, x0 = clamp((w - aw) / 2, pad + L, Math.max(pad + L, w - pad - aw - rgt)), allH = top + ah + mp + totB + fb + capH + (exR + addR) * cell + (exR || addR ? 10 : 0), y0 = Math.max(pad, (h - allH) / 2) + top;
    void allW;
    const cx = j => x0 + (j + 0.5) * cell + (sp && j >= sp ? gap : 0), cy = i => y0 + (i + 0.5) * cell + (sr && i >= sr ? gap : 0), r = tiles ? cell / 2 : cell * 0.4;
    const show = D.show == null ? R : D.show, fil = D.fill == null ? C : D.fill, lit = D.lit == null ? null : D.lit;
    const hue = (i, j) => lit != null && (ax ? j : i) >= lit ? 'p' : D.col === 'row' ? (i % 2 ? 'g' : 'o') : D.col === 'colm' ? (j % 2 ? 'g' : 'o') : D.col === 'split' ? ((sp ? j >= sp : i >= sr) ? 'g' : 'o') : 'o';
    let g = '', n = 0; const crossed = D.x ? R * C - D.x : Infinity;
    if (tiles && !D.nob) g += `<g data-m="edge" pointer-events="none">${(sp ? [[0, sp], [sp, C]] : [[0, C]]).map(([a, b]) => (sr ? [[0, sr], [sr, R]] : [[0, R]]).map(([p, q]) => `<rect x="${e1(cx(a) - cell / 2 - 2)}" y="${e1(cy(p) - cell / 2 - 2)}" width="${e1((b - a) * cell + 4)}" height="${e1((q - p) * cell + 4)}" fill="none" stroke="#1d2733" stroke-width="4"/>`).join('')).join('')}</g>`;
    if (mp) g += `<rect data-m="mat" x="${e1(x0 - mp)}" y="${e1(y0 - mp)}" width="${e1(aw + 2 * mp)}" height="${e1(ah + 2 * mp)}" rx="16" fill="#f7f5f1" stroke="#e5ded1" stroke-width="2" pointer-events="none"/>`;
    if (D.trk) for (let i = 0; i < Math.min(R, show); i++) g += `<rect data-m="trk${i}" x="${e1(x0 - 4)}" y="${e1(cy(i) - cell * 0.47)}" width="${e1(aw + 8)}" height="${e1(cell * 0.94)}" rx="${e1(cell * 0.47)}" fill="#fbf8f2" stroke="#b9afa2" stroke-width="2.5"/>`;
    for (let i = 0; i < R; i++) {
      if (i >= show && !D.ghost) continue;
      g += `<g data-r="${i}">`;
      const seg = [0, 1].map(() => []);
      for (let j = 0; j < C; j++) { n = i * C + j; if (j >= fil && !D.ghost) continue; seg[sp && j >= sp ? 1 : 0].push(dotAt(cx(j), cy(i), r, i >= show || j >= fil ? '-' : hue(i, j), tiles, i + '_' + j) + (n >= crossed ? `<path data-m="x${n - crossed}" d="M${e1(cx(j) - r * 0.8)} ${e1(cy(i) - r * 0.8)} L${e1(cx(j) + r * 0.8)} ${e1(cy(i) + r * 0.8)} M${e1(cx(j) + r * 0.8)} ${e1(cy(i) - r * 0.8)} L${e1(cx(j) - r * 0.8)} ${e1(cy(i) + r * 0.8)}" fill="none" stroke="#1d2733" stroke-width="${e1(Math.max(2.5, cell * 0.09))}" stroke-linecap="round"/>` : '')); }
      g += `<g data-part="0">${seg[0].join('')}</g>` + (sp ? `<g data-part="1">${seg[1].join('')}</g>` : '') + '</g>';
    }
    const yb = y0 + ah + mp + ((exR || addR) ? 10 : 0);
    const exF = Math.min(fs, Math.max(17, cell * 0.8)), exX = D.ex && D.exl ? Math.max(4, Math.min(x0, w - 6 - chipW(D.exl, exF, 'n') - 12 - D.ex * cell)) : x0;
    if (D.ex) { for (let j = 0; j < D.ex; j++) g += `<g data-m="ex${j}">${dotAt(exX + (j + 0.5) * cell, yb + cell / 2, r, 'x', tiles, 'e' + j)}</g>`; }
    if (D.add) for (let k = 0; k < D.add; k++) g += `<g data-m="ad${k}">${dotAt(cx(k % C), yb + (Math.floor(k / C) + 0.5) * cell, r, 'g', tiles, 'a' + k)}</g>`;
    if (D.ex && D.exl) g += chip('exl', exX + D.ex * cell + 12, yb + cell / 2, D.exl, exF, 'n', { a: 'start' });
    // the labels: a bracket along the side they count
    if (D.rl) { const bx = x0 - 13 - mp, a = y0 + 2, b = y0 + ah - 2; g += `<path data-m="rb" d="M${e1(bx + 6)} ${e1(a)} H${e1(bx)} V${e1(b)} H${e1(bx + 6)}" fill="none" stroke="#6B6158" stroke-width="3"/>` + chip('rl', bx - 8, (a + b) / 2, D.rl.t, fs, D.rl.k, { a: 'end' }); }
    if (D.cl) { const by = y0 - 12 - mp, a = x0 + 2, b = x0 + aw - 2, cw = chipW(D.cl.t, fs, D.cl.k); g += `<path data-m="cb" d="M${e1(a)} ${e1(by + 6)} V${e1(by)} H${e1(b)} V${e1(by + 6)}" fill="none" stroke="#6B6158" stroke-width="3"/>` + chip('cl', clamp((a + b) / 2, cw / 2 + 4, w - cw / 2 - 4), by - 8 - fs * 0.67, D.cl.t, fs, D.cl.k); }
    if (D.tot) D.tot.forEach((t, i) => { if (!t) return; const f = ax ? Math.min(tf, Math.max(14, cell * 0.5)) : Math.min(tf, Math.max(14, cell * 0.66)), tk = cell < 21 && t.k === 'n' ? 't' : t.k; g += ax ? chip('tot' + i, cx(i), y0 + ah + mp + 8 + tf * 0.67, t.t, f, tk) : chip('tot' + i, x0 + aw + mp + 14 + (tk === 't' ? 5 : 0), cy(i), t.t, f, tk, { a: 'start' }); });
    if (facts.length) {
      if (sr) facts.forEach((p, i) => { if (p) g += chip('pt' + i, x0 + aw + mp + 16, y0 + (i ? sr * cell + gap + (R - sr) * cell / 2 : sr * cell / 2), p.t, fs, p.k, { a: 'start' }); });
      else { const W2 = facts.map(p => p ? chipW(p.t, fs, p.k) : 0), m = sp ? [x0 + sp * cell / 2, x0 + gap + sp * cell + (C - sp) * cell / 2] : [x0 + aw / 2];
        if (sp && W2[0] && W2[1]) { const over = m[0] + W2[0] / 2 + 14 - (m[1] - W2[1] / 2); if (over > 0) { m[0] -= over / 2; m[1] += over / 2; } }
        const lo = m[0] - W2[0] / 2, hi = m[m.length - 1] + W2[W2.length - 1] / 2, sh = lo < 4 ? 4 - lo : hi > w - 4 ? w - 4 - hi : 0;
        facts.forEach((p, i) => { if (p) g += chip('pt' + i, m[i] + sh, y0 + ah + mp + totB + 12 + fs * 0.67, p.t, fs, p.k); }); }
    }
    if (D.cap) g += chip('cap', clamp(x0 + aw / 2, chipW(D.cap.t, fs, D.cap.k) / 2 + 4, w - chipW(D.cap.t, fs, D.cap.k) / 2 - 4), yb + (exR + addR) * cell + totB + fb + 10 + fs * 0.67, D.cap.t, fs, D.cap.k);
    if (D.pile) { /* the counters to share, loose, on the tracks' right */
      const N = D.pile, pw = w - (x0 + aw) - 24, k = Math.ceil(Math.sqrt(N * pw / Math.max(40, ah))) || 1; void k; }
    return { svg: g, W: w, H: h };
  };
  // equal groups: R plates with C counters on each, the running total under each plate
  function plateScene(D, w, h) {
    const R = D.R, C = D.C, big = C > 20 || R > 20, fs = clamp(Math.min(w / 22, h / 9), 19, 32), tot = D.tot && D.tot.some(Boolean), n0 = R + (D.ex ? 1 : 0), capH = D.cap ? fs * 1.35 + 12 : 0, headH = D.head ? fs * 1.35 + 10 : 0;
    const under = tot || D.exl ? fs * 1.35 + 6 : 0, H = h - 12 - capH - headH, gx = 14, cols = Math.max(1, Math.ceil(Math.sqrt(C))), rows = Math.max(1, Math.ceil(C / cols)); let best = null;
    for (let c = 1; c <= n0; c++) { const q = Math.ceil(n0 / c), d = Math.min((w - 12 - (c - 1) * gx) / c, (H - (q - 1) * 8) / q - under, 230); if (d > 8 && (!best || d > best.d + 0.5)) best = { c, q, d }; }
    if (!best) best = { c: n0, q: 1, d: 12 };
    const { c, q, d } = best, pw = Math.max(d, tot ? Math.min((w - 12 - (c - 1) * gx) / c, chipW(String(R * C), fs, 'a')) : 0), ds = Math.min((d - 18) / (Math.hypot(cols - 1, rows - 1) + 0.95), d * 0.42, 54), allH = q * (d + under) + (q - 1) * 8, y0 = 6 + headH + Math.max(0, (H - allH) / 2);
    let g = D.head ? chip('head', w / 2, y0 - 6 - fs * 0.67, D.head.t, fs, D.head.k) : ''; const show = D.show == null ? R : D.show, fil = D.fill == null ? C : D.fill;
    for (let i = 0; i < n0; i++) {
      const ln = Math.floor(i / c), inL = Math.min(c, n0 - ln * c), x = w / 2 + (i % c - (inL - 1) / 2) * (pw + gx), y = y0 + ln * (d + under + 8) + d / 2, ex = i >= R;
      if (!ex && i >= show && !D.trk) continue;
      const hu = ex ? 'x' : D.lit != null && i >= D.lit ? 'p' : D.col === 'row' ? (i % 2 ? 'g' : 'o') : 'o', nn = ex ? D.ex : i < show ? Math.min(C, fil) : 0, sc = Math.max(1, Math.ceil(Math.sqrt(nn))), sr = Math.ceil(nn / sc);
      if (!ex) g += `<g data-m="trk${i}" pointer-events="none"><circle cx="${e1(x)}" cy="${e1(y)}" r="${e1(d / 2 - 2)}" fill="#fff" stroke="${hu === 'g' ? '#1e8a4c' : hu === 'p' ? '#b9afa2' : '#e07a1f'}" stroke-width="4"/><circle cx="${e1(x)}" cy="${e1(y)}" r="${e1(Math.max(1, d / 2 - 9))}" fill="none" stroke="#e5ded1" stroke-width="2"/></g>`;
      g += `<g data-${ex ? 'm="exg"' : `r="${i}"`}><g data-part="0">`;
      const tx = D.txt ? D.txt : big ? n0f(nn) : null;
      if (tx && !ex) g += nn ? chip('bn' + i, x, y, tx, Math.min(fs * 1.5, (d - 22) / (twd(tx, 1) + 0.1)), 't') : '';
      else for (let k = 0; k < nn; k++) { const kr = Math.floor(k / sc), inr = Math.min(sc, nn - kr * sc); g += (ex ? `<g data-m="ex${k}">` : '') + dotAt(x + (k % sc - (inr - 1) / 2) * ds, y + (kr - (sr - 1) / 2) * ds, ds * 0.42, hu, false, i + '_' + k) + (ex ? '</g>' : ''); }
      g += '</g></g>';
      const ty = y + d / 2 + 4 + fs * 0.67; if (ex && D.exl) g += chip('exl', x, ty, D.exl, Math.min(fs, 20), 't');
      const t = !ex && D.tot && D.tot[i]; if (t) g += chip('tot' + i, x, ty, t.t, Math.min(fs, (pw + gx - 6) / (twd(t.t, 1) + 0.7)), t.k);
    }
    if (D.cap) g += chip('cap', w / 2, h - 6 - fs * 0.67, D.cap.t, fs, D.cap.k);
    return { svg: g, W: w, H: h };
  }
  const n0f = x => String(x).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  /* the area model: xs, ys: the sides' parts; xl, yl: their labels { t, k }; cells[i][j]: { t, k } or null; top / side: the
     whole side's label over its parts; hot: [i, j] cells in color; cap */
  function boxScene(D, w, h) {
    const fs = clamp(Math.min(w / 22, h / 8.5), 19, 34), X = D.xs, Y = D.ys, sX = X.reduce((a, b) => a + b, 0), sY = Y.reduce((a, b) => a + b, 0);
    const L = Math.max(...D.yl.map(t => t ? chipW(t.t, fs, t.k) : 0), 20) + 18 + (D.side ? chipW(D.side.t, fs, D.side.k) + 26 : 0), top = fs * 1.35 + 14 + (D.top ? fs * 1.35 + 22 : 0), capH = D.cap ? fs * 1.35 + 14 : 0;
    const bw = Math.min(w - L - 16, (h - top - capH) * 3.4, 760), bh = Math.min(h - top - capH - 12, bw * 0.62), x0 = Math.max(L + 6, (w - bw) / 2), y0 = Math.max(top + 4, (h - capH - bh + top) / 2);
    // every part wide enough for its words, the rest by size (a sketch, not to scale)
    const fit = (v, S, n, tot) => { const o = v.map((a, i) => Math.max(n[i], tot * a / S)), sm = o.reduce((a, b) => a + b, 0), fx = o.map((a, i) => a <= n[i] + 0.01); const free = o.filter((a, i) => !fx[i]).reduce((a, b) => a + b, 0), used = sm - free; return o.map((a, i) => fx[i] || !free ? a * (free ? 1 : tot / sm) : a * (tot - used) / free); };
    const need = X.map((v, j) => Math.min(bw / X.length, Math.max(chipW(D.xl[j] ? D.xl[j].t : '', fs, 'o') + 8, ...D.cells.map(r => r[j] ? chipW(r[j].t, fs, 'o') + 12 : 0)))), ws = fit(X, sX, need, bw), hs = fit(Y, sY, Y.map(() => Math.min(bh / Y.length, fs * 1.6)), bh);
    let g = '', x = x0, y = y0; const xa = [], ya = []; ws.forEach(v => { xa.push(x); x += v; }); hs.forEach(v => { ya.push(y); y += v; });
    Y.forEach((q, i) => X.forEach((p, j) => { const c = D.cells[i][j], hu = c && c.f ? HUE[c.f] : null, hid = c && c.hide; if (hid) return;
      g += `<g data-m="c${i}_${j}"><rect x="${e1(xa[j])}" y="${e1(ya[i])}" width="${e1(ws[j])}" height="${e1(hs[i])}" fill="${hu ? hu[0] : '#fff'}" stroke="#1d2733" stroke-width="4"/></g>` + (c && c.t ? chip(`ct${i}_${j}`, xa[j] + ws[j] / 2, ya[i] + hs[i] / 2, c.t, Math.min(fs, (ws[j] - 10) / (twd(c.t, 1) + 0.1)), c.k || 't') : ''); }));
    D.xl.forEach((t, j) => { if (t) g += chip('xl' + j, xa[j] + ws[j] / 2, y0 - 8 - fs * 0.67, t.t, fs, t.k); });
    D.yl.forEach((t, i) => { if (t) g += chip('yl' + i, x0 - 10, ya[i] + hs[i] / 2, t.t, fs, t.k, { a: 'end' }); });
    if (D.top) { const by = y0 - fs * 1.35 - 16; g += `<path data-m="tb" d="M${e1(x0 + 2)} ${e1(by + 6)} V${e1(by)} H${e1(x0 + bw - 2)} V${e1(by + 6)}" fill="none" stroke="#6B6158" stroke-width="3"/>` + chip('top', x0 + bw / 2, by - 6 - fs * 0.67, D.top.t, fs, D.top.k); }
    if (D.side) { const bx = x0 - 18 - Math.max(...D.yl.map(t => t ? chipW(t.t, fs, t.k) : 0)); g += `<path data-m="sb" d="M${e1(bx + 6)} ${e1(y0 + 2)} H${e1(bx)} V${e1(y0 + bh - 2)} H${e1(bx + 6)}" fill="none" stroke="#6B6158" stroke-width="3"/>` + chip('side', bx - 8, y0 + bh / 2, D.side.t, fs, D.side.k, { a: 'end' }); }
    if (D.cap) g += chip('cap', clamp(x0 + bw / 2, chipW(D.cap.t, fs, D.cap.k) / 2 + 4, w - 4 - chipW(D.cap.t, fs, D.cap.k) / 2), y0 + bh + 10 + fs * 0.67, D.cap.t, fs, D.cap.k);
    return { svg: g, W: w, H: h };
  }
  // a fraction of a fraction on a unit square: an / ad across (columns), bn / bd down (rows), the parts where they cross; st: the step
  function fracScene(D, w, h) {
    const fs = clamp(Math.min(w / 22, h / 9), 19, 32), U = Math.ceil(D.an / D.ad), top = fs * 1.35 + 20, capH = D.cap ? fs * 1.35 + 12 : 0, L = chipW(`${D.bn}/${D.bd}`, fs, 'g') + 28;
    const sq = Math.min((w - 2 * L - (U - 1) * 6) / U, h - top - capH - 12, 420), W0 = sq * U + (U - 1) * 0, x0 = (w - W0) / 2, y0 = top + 4 + Math.max(0, (h - top - capH - 10 - sq) / 2), cw = sq / D.ad, ch = sq / D.bd, st = D.st || 4;
    let g = '', a = '', b = '', o = '';
    for (let u = 0; u < U; u++) g += `<rect x="${e1(x0 + u * sq)}" y="${e1(y0)}" width="${e1(sq)}" height="${e1(sq)}" fill="#fff"/>`;
    for (let c = 0; c < D.an; c++) a += `<rect x="${e1(x0 + c * cw)}" y="${e1(y0)}" width="${e1(cw)}" height="${e1(sq)}" fill="#ffd8b5"/>`;
    if (st >= 2) b += `<rect x="${e1(x0)}" y="${e1(y0)}" width="${e1(W0)}" height="${e1(ch * D.bn)}" fill="#7cc79a" fill-opacity=".55"/>`;
    if (st >= 3) for (let r = 0; r < D.bn; r++) for (let c = 0; c < D.an; c++) o += `<g data-m="fo${r * D.an + c}"><rect x="${e1(x0 + c * cw)}" y="${e1(y0 + r * ch)}" width="${e1(cw)}" height="${e1(ch)}" fill="${st >= 4 ? '#8fb7f2' : '#e07a1f'}"/></g>`;
    const ln = (x1, y1, x2, y2, s) => `<line x1="${e1(x1)}" y1="${e1(y1)}" x2="${e1(x2)}" y2="${e1(y2)}" stroke="#1d2733" stroke-width="${s}"/>`; let la = '', lb = '';
    for (let c = 1; c < D.ad * U; c++) la += ln(x0 + c * cw, y0, x0 + c * cw, y0 + sq, 2); if (st >= 2) for (let r = 1; r < D.bd; r++) lb += ln(x0, y0 + r * ch, x0 + W0, y0 + r * ch, 2);
    let fr = ''; for (let u = 0; u < U; u++) fr += `<rect x="${e1(x0 + u * sq)}" y="${e1(y0)}" width="${e1(sq)}" height="${e1(sq)}" fill="none" stroke="#1d2733" stroke-width="5"/>`;
    g += `<g data-m="fa">${a}</g><g data-m="fb">${b}</g>${o}<g>${la}</g><g data-m="fbl">${lb}</g>${fr}`;
    const by = y0 - 10, bx = x0 - 12, aw = D.an * cw, bh = D.bn * ch, an = D.an > D.ad ? `${Math.floor(D.an / D.ad)}${D.an % D.ad ? ` ${D.an % D.ad}/${D.ad}` : ''}` : `${D.an}/${D.ad}`;
    g += `<path data-m="lab" d="M${e1(x0 + 2)} ${e1(by + 5)} V${e1(by)} H${e1(x0 + aw - 2)} V${e1(by + 5)}" fill="none" stroke="#e07a1f" stroke-width="4"/>` + chip('la', x0 + aw / 2, by - 7 - fs * 0.67, an, fs, 'o');
    if (st >= 2) g += `<path data-m="lbb" d="M${e1(bx + 5)} ${e1(y0 + 2)} H${e1(bx)} V${e1(y0 + bh - 2)} H${e1(bx + 5)}" fill="none" stroke="#1e8a4c" stroke-width="4"/>` + chip('lb', bx - 8, y0 + bh / 2, `${D.bn}/${D.bd}`, fs, 'g', { a: 'end' });
    if (D.cap) g += chip('cap', w / 2, y0 + sq + 10 + fs * 0.67, D.cap.t, fs, D.cap.k);
    return { svg: g, W: w, H: h };
  }
  // factor pairs: the pairs found so far in a column, and the last one as rows of dots
  function pairScene(D, w, h) {
    const n = Math.max(D.slots || 1, D.list.length), f = clamp(Math.min(w / 21, (h - 12) / (n * 1.6)), 15, 32), cw = Math.max(...D.list.map(x => chipW(x.t, f, x.k)), chipW('10 × 10', f, 'n')), lx = Math.min(w * 0.3, cw + 30), y0 = h / 2 - (n - 1) * f * 0.8;
    const sub = ARR.scene({ look: 'dots', R: D.R, C: D.C, col: 'row', ex: D.ex, exl: D.exl }, w - lx - 12, h);
    return { svg: D.list.map((x, i) => chip('li' + i, lx / 2 + 10, y0 + i * f * 1.6, x.t, f, x.k)).join('') + `<g transform="translate(${e1(lx + 8)} 0)">${sub.svg}</g>`, W: w, H: h };
  }
  // lists side by side: a number, then its factors in a row
  function listScene(D, w, h) {
    const R = D.rows, n = Math.max(2, R.length), mx = Math.max(6, ...R.map(r => r.F.length)), f = clamp(Math.min(h / (n * 2.1), w / (mx * 1.9 + 5)), 16, 34), lh = Math.min(h / n, f * 2.6), y0 = h / 2 - (n - 1) * lh / 2, lw = Math.max(...R.map(r => chipW(String(r.n), f * 1.1, 'y'))), gp = f * 0.42;
    const tw = Math.max(...R.map(r => r.F.reduce((a, x) => a + chipW(x.t, f, x.k) + gp, 0)), f * 8), x0 = Math.max(6, (w - lw - 30 - tw) / 2); let g = '';
    R.forEach((r, i) => { const y = y0 + i * lh; g += chip('n' + i, x0 + lw / 2, y, String(r.n), f * 1.1, 'y'); let x = x0 + lw + 30; r.F.forEach((q, j) => { g += chip(`f${i}_${j}.`, x, y, q.t, f, q.k, { a: 'start' }); x += chipW(q.t, f, q.k) + gp; }); });
    return { svg: g, W: w, H: h };
  }
  ARR.kit = { HUE, chip, chipW };
  // draw the step's picture in a tool's box; true when it did (the tool's own drawing is for Try it)
  ARR.draw = (ctx, label) => {
    const D = ctx.s.D; if (!D || ctx.mode !== 'show') return false;
    const rm = ctx.room(), S = ARR.scene(D, rm.w, rm.h - 4);
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${e1(S.W)} ${e1(S.H)}" xmlns="${NS}" role="img" aria-label="${esc(label || 'Show me picture')}" data-scene="1">${S.svg}</svg>`;
    size(ctx, S.W, S.H); return true;
  };
  ARR.words1 = ctx => [...(ctx.svg() ? ctx.svg().querySelectorAll('text') : [])].map(t => t.textContent);
  /* what moves in a step: [what, which, options] in order, over the END picture (AwsajMotion.seq)
       rows: the rows come in one at a time   deal: one to each row, again and again   count: a ring round each row as its total
       comes in   split: the parts slide apart   join: they slide together   in: labels fade in   draw: crosses draw   pop: come in one by one */
  ARR.anim = (ctx, mv) => {
    const M = window.AwsajMotion, svg = ctx.svg(); if (!M || !svg || !mv) return null;
    const q = M.seq(svg), all = s => [...svg.querySelectorAll(s)], m = k => all(`[data-m^="${k}"]`), rows = all('[data-r]');
    mv.forEach(([w, k, o]) => {
      o = o || {};
      if (w === 'rows') q.appear(rows.slice(o.from || 0), { gap: Math.min(420, 2600 / Math.max(1, rows.length)) });
      else if (w === 'cols') { const by = {}; all('[data-d1]').forEach(e => { const j = +e.dataset.d1.split('_')[1]; (by[j] = by[j] || []).push(e); }); Object.keys(by).forEach((j, i) => q.appear(by[j], i ? { gap: 0 } : { gap: 0 })); }
      else if (w === 'deal') { const L = all('[data-d1]').filter(e => /_/.test(e.dataset.d1)).sort((a, b) => { const p = a.dataset.d1.split('_').map(Number), r = b.dataset.d1.split('_').map(Number); return p[1] - r[1] || p[0] - r[0]; }); q.appear(L, { gap: Math.min(260, 5200 / Math.max(1, L.length)) }); }
      else if (w === 'count') { const ax = o.ax === 'c', T = m('tot'), n = T.length, gap = Math.min(750, 6000 / Math.max(1, n)); T.forEach(t => { const i = +t.dataset.m.slice(3); if (o.from != null && i < o.from) return; const E = ax ? all(`[data-d1$="_${i}"]`) : [all(`[data-r="${i}"]`)[0]].filter(Boolean); if (E.length) { if (ax) q.light(E, { ms: gap }); else q.ring(E, { gap, pad: 4 }); } q.fade(t, { with: true }); }); }
      else if (w === 'split') { const P = all('[data-part="1"]'), g = svg.getBBox ? (o.dx || 24) : 24; if (P.length) q.move(P, { dx: -g, dy: 0, gap: 0 }); else q.move(rows.slice(o.sr), { dy: -g, gap: 0 }); }
      else if (w === 'in') q.fade(k.split(',').flatMap(m), o.with ? { with: true } : {});
      else if (w === 'pop') q.appear(k.split(',').flatMap(m), { gap: o.gap || 320 });
      else if (w === 'draw') q.draw(m(k), { gap: Math.min(300, 2400 / Math.max(1, m(k).length)) });
      else if (w === 'light') q.light(k === 'dots' ? all('[data-d1]') : k === 'lit' ? all('[data-d1]').filter(e => e.getAttribute('fill') === DOT.o) : m(k), {});
      else if (w === 'grow') q.grow(m(k).filter(e => e.tagName !== 'text'), { from: o.from || 'left', gap: 350 });
      else if (w === 'slide') { const a = m(k), b = a[0] && a[0].getBBox ? a[0].getBBox().width : 0, u = b && o.w ? b / o.w : 0; if (a.length) q.move(a, { dx: o.dx * (u || 40), dy: 0, gap: 0 }); }
      else if (w === 'wait') q.wait(k);
    });
    return q.play();
  };
  // steps as the frame wants them: { say, D, mv } -> { say, run, anim }
  ARR.steps = L => L.map(x => ({ say: x.say, D: x.D, run: S => { S.D = x.D; if (x.run) x.run(S); }, anim: x.mv ? c => ARR.anim(c, x.mv) : null }));
  /* ---------------------------------------------------------------- the plans. ARR.plan(G, { look }) -> { kind, eq, steps } for a goal from ARR.goal:
     3 to 6 steps, one idea a step, the answer only in the last one, then a Why line and a Class echo. */
  const Y = x => `<span class="dm-y">${esc(String(x))}</span>`, O = x => `<span class="dm-o">${esc(String(x))}</span>`, GR = x => `<span class="dm-g">${esc(String(x))}</span>`, A = x => `<span class="dm-a">${esc(String(x))}</span>`, B = x => `<b>${esc(String(x))}</b>`;
  const n0 = x => String(x).replace(/\B(?=(\d{3})+(?!\d))/g, ','), pl = (n, w) => `${n0(n)} ${w}${n === 1 ? '' : 's'}`, SG = { '*': '×', '/': '÷', '+': '+', '-': '−' };
  const QUO = 'Look at the sum.'; void QUO;
  // the whole sum for the strip: (2 + 3) × 4 − 5; the numbers in yellow, the answer box last
  function strip(G, a, op, b) {
    const E = TK.EQ, lv = o => (o === '*' || o === '/' ? 2 : 1), par = h => `<span class="eq-op">(</span>${h}<span class="eq-op">)</span>`;
    const one = v => ({ h: E.g(n0(v)), l: 3 }), mk = (x, o, y) => ({ h: (x.l < lv(o) ? par(x.h) : x.h) + E.op(o) + (y.l < lv(o) || (y.l === lv(o) && (o === '-' || o === '/')) ? par(y.h) : y.h), l: lv(o) });
    const inn = v => { const q = G.pre.find(p => near(p.r, v)); return q ? mk(one(q.a), q.op, one(q.b)) : one(v); };
    // two sums before: the first makes a number of the second
    let used = false; const inn2 = v => { if (used) return one(v); const i = G.pre.length - 1, q = G.pre[i]; if (q && near(q.r, v)) { used = true; const p = G.pre[i - 1], s = z => p && near(p.r, z) ? mk(one(p.a), p.op, one(p.b)) : one(z); return mk(s(q.a), q.op, near(q.a, q.b) ? one(q.b) : p && near(p.r, q.a) ? one(q.b) : s(q.b)); } return one(v); };
    void inn; let x = mk(inn2(a), op, inn2(b)), r = calc(a, op, b); if (G.rem) r = (a - G.rem) / b;
    G.post.forEach(q => { x = near(q.a, r) ? mk(x, q.op, one(q.b)) : mk(one(q.a), q.op, x); r = q.r; });
    return d => `${x.h}<span class="eq-op">=</span>${E.a(n0(r), d)}`;
  }
  const dig = (n, d) => Math.floor(n / d);
  // words for the picture: rows of dots, or groups (plates)
  const NOUN = look => look === 'plates' ? { one: 'group', many: 'groups', it: 'counter', on: 'in each group' } : { one: 'row', many: 'rows', it: look === 'tiles' ? 'square' : 'dot', on: 'in each row' };
  // a long equation stays on one line, a little smaller
  ARR.oneLine = eq => !eq ? eq : d => { const h = eq(d); if (/^<span style/.test(h)) return h; const n = h.replace(/<[^>]+>/g, '').length + (d ? 0 : 3); return n <= 8 ? h : `<span style="display:inline-flex;align-items:center;gap:6px;white-space:nowrap;font-size:${(Math.max(0.62, 1 - (n - 8) * 0.035)).toFixed(2)}em">${h}</span>`; };
  ARR.plan = (G, o) => {
    o = o || {}; const look = o.look || 'dots', W = NOUN(look), plate = look === 'plates';
    let { R, C } = G; const T = R * C, L = [], add = (say, D, mv) => L.push({ say, D, mv });
    const base = x => Object.assign({ look, R, C }, x), rl = (k, t) => ({ t: t || pl(R, W.one), k }), cl = (k, t) => ({ t: t || `${n0(C)} ${W.on}`, k });
    const U = G.unit ? ' square ' + ({ m: 'meters', cm: 'cm', in: 'inches', ft: 'feet', yd: 'yards' }[G.unit] || G.unit) : '';
    const list = (n, k, q) => Array.from({ length: n }, (_, i) => i === n - 1 && q ? '?' : n0((i + 1) * k)).join(', ');
    const tots = (n, k, last) => Array.from({ length: n }, (_, i) => ({ t: i === n - 1 && last === 'q' ? '?' : n0((i + 1) * k), k: i === n - 1 ? last : 'n' }));
    let eq = null, tail = '', why = '', echo = '', tailA = null;
    const lab = plate ? { head: { t: `${pl(R, 'group')} of ${n0(C)}`, k: 'y' } } : { rl: rl('y'), cl: cl('y') };
    const vEnd = () => G.verdict ? `<br>The answer is ${A(G.verdict)}.` : '';
    /* a × b: finish(r) puts the words of the last step together, or goes on with the sums that use the answer */
    const chainEnd = (r, lastSay, D, mv) => {
      const P = G.post || [];
      if (!P.length) { add(lastSay(true) + vEnd() + TK.EQ.end(why, echo), D(true), mv); return; }
      add(lastSay(false), D(false), mv);
      let v = r;
      P.forEach((q, i) => {
        const end = i === P.length - 1, other = near(q.a, v) ? q.b : q.a, sum = `${n0(q.a)} ${SG[q.op]} ${n0(q.b)} = `, x = {};
        if (q.op === '-' && near(q.a, v) && v === T && q.b <= T && T <= 144 && !i && !plate) x.x = q.b;
        else if (q.op === '+' && v === T && other <= Math.min(24, 3 * C) && !i && !plate) x.add = other;
        const D2 = Object.assign(D(false), x, { tot: null, parts: null, join: 1, cap: { t: sum + (end ? n0(q.r) : n0(q.r)), k: end ? 'a' : 'n' } });
        const w = q.op === '-' ? `Take away ${Y(n0(other))}.` : q.op === '+' ? `Add ${Y(n0(other))}.` : q.op === '*' ? `Now multiply by ${Y(n0(other))}.` : `Now divide by ${Y(n0(other))}.`;
        if (end) { why = `First ${W.many}, then the next step.`; echo = `${B(n0(r))}, then ${B(n0(q.r))}.`; }
        add(`${w} ${sum}${end ? A(n0(q.r)) : n0(q.r)}.` + (end ? vEnd() + TK.EQ.end(P.length > 1 || G.pre.length ? `One sum at a time, in order.` : `${n0(r)} is only the first part of the problem.`, `First ${B(n0(r))}, then ${B(n0(q.r))}.`) : ''), D2, x.x ? [['draw', 'x'], ['in', 'cap']] : x.add ? [['pop', 'ad', { gap: 200 }], ['in', 'cap']] : [['in', 'cap']]);
        v = q.r;
      });
    };
    // the sums that come first (a pair of numbers in brackets, one side of a story)
    const before = () => (G.pre || []).forEach((q, i) => add(`${i ? 'Next' : 'First'}: ${n0(q.a)} ${SG[q.op]} ${n0(q.b)} = ${B(n0(q.r))}.`, base(Object.assign({ cap: { t: `${n0(q.a)} ${SG[q.op]} ${n0(q.b)} = ${n0(q.r)}`, k: 'y' }, show: plate ? R : R, lit: 0 }, {})), [['in', 'cap']]));
    // count the rows (or split) to get R × C; first: the words of the picture step; so: the end sum
    const product = (first, a, b, so) => {
      if (first) add(first, base(lab), [['rows']]);
      const cnt = (C <= 5 || C === 10) && R <= 12 || R <= 3 && C <= 12, colc = !plate && !cnt && R <= 5 && C <= 12 && C > 5 && false;
      if (R === 1 || C === 1) {
        why = why || (R === 1 ? `1 ${W.one} of ${n0(C)} is ${n0(C)}.` : `1 in each ${W.one}: count the ${W.many}.`); echo = echo || `${B(n0(R))} times ${B(n0(C))} is ${B(n0(T))}.`;
        chainEnd(T, d => `${R === 1 ? `There is only 1 ${W.one}` : `Count the ${W.many}: ${n0(R)}`}.<br>${so(d)}`, d => base(Object.assign({}, lab, { col: 'row', tot: R > 12 || R === 1 ? null : tots(R, C, d ? 'a' : 'n') })), R > 12 || R === 1 ? [['light', 'dots']] : [['count']]);
      } else if (cnt || plate && R <= 12 && C <= 12) {
        add(R === 2 ? `Count in ${n0(C)}s: ${n0(C)}, …` : `Count in ${n0(C)}s: ${list(R, C, true)}`, base(Object.assign({}, lab, { col: 'row', tot: tots(R, C, 'q') })), [['count']]);
        why = why || `${pl(R, W.one)} with ${n0(C)} ${W.on}.`; echo = echo || `${B(n0(R))} ${W.many} of ${B(n0(C))} make ${B(n0(T))}.`;
        chainEnd(T, d => `${n0(T - C)} + ${n0(C)} = ${d ? A(n0(T)) : B(n0(T))}.<br>${so(d)}`, d => base(Object.assign({}, lab, { col: 'row', tot: tots(R, C, d ? 'a' : 'n') })), [['count', '', { from: R - 1 }]]);
      } else if (plate) {
        const tn = C - C % 10, on = C % 10; if (C > 999 || R > 12) return;
        if (!on && C <= 100) {
          add(`${n0(C)} is ${pl(C / 10, 'ten')}. ${R} × ${pl(C / 10, 'ten')} = ${O(pl(R * C / 10, 'ten'))}.`, base({ txt: pl(C / 10, 'ten'), head: { t: `${R} × ${C / 10} tens`, k: 'o' } }), [['in', 'bn'], ['in', 'head']]);
          why = `${n0(R * C / 10)} tens is ${n0(T)}.`; echo = `${B(n0(R))} times ${B(n0(C))} is ${B(n0(T))}.`;
          chainEnd(T, d => `${pl(R * C / 10, 'ten')} = ${d ? A(n0(T)) : B(n0(T))}.<br>${so(d)}`, d => base({ txt: n0(C), head: { t: `${n0(T)} in all`, k: d ? 'a' : 'n' } }), [['in', 'bn'], ['in', 'head']]);
        } else {
          const p1 = on ? tn : Math.floor(C / 100) * 100, p2 = C - p1; if (!p1 || !p2) return;
          add(`Split ${n0(C)} into ${O(n0(p1))} and ${GR(n0(p2))}.`, base({ txt: `${n0(p1)} + ${n0(p2)}`, head: lab.head }), [['in', 'bn']]);
          add(`${R} × ${n0(p1)} = ${O(n0(R * p1))}. ${R} × ${n0(p2)} = ${GR(n0(R * p2))}.`, base({ txt: `${n0(p1)} + ${n0(p2)}`, cap: { t: `${n0(R * p1)} and ${n0(R * p2)}`, k: 'n' } }), [['in', 'cap']]);
          why = `${n0(p1)} and ${n0(p2)} make ${n0(C)}.`; echo = `${B(n0(R * p1))} and ${B(n0(R * p2))} make ${B(n0(T))}.`;
          chainEnd(T, d => `Add the parts: ${O(n0(R * p1))} + ${GR(n0(R * p2))} = ${d ? A(n0(T)) : B(n0(T))}.<br>${so(d)}`, d => base({ txt: n0(C), cap: { t: `${n0(R * p1)} + ${n0(R * p2)} = ${n0(T)}`, k: d ? 'a' : 'n' } }), [['in', 'cap']]);
        }
      } else {
        const byR = !plate && R > 12 && C <= 12 || R > 10 && C <= 10 && C > 5, N = byR ? R : C, s = o.split && !byR && o.split < N ? o.split : N <= 10 ? 5 : N < 20 ? 10 : N % 10 ? N - N % 10 : 10, t = N - s, p = byR ? [s, C, t, C] : [R, s, R, t], x = p[0] * p[1], y = p[2] * p[3];
        const S = byR ? { sr: s } : { sp: s }, F = (i, v, k) => ({ t: `${n0(p[2 * i])} × ${n0(p[2 * i + 1])}` + (v ? ` = ${n0(i ? y : x)}` : ''), k });
        const lb = Object.assign({}, lab);
        add(`Split the ${n0(N)} ${byR ? 'rows' : plate ? 'in each group' : 'columns'} into ${O(n0(s))} and ${GR(n0(t))}.`, base(Object.assign({}, lb, S, { col: 'split', parts: [F(0, 0, 'o'), F(1, 0, 'g')] })), [['split', '', { sr: s }], ['in', 'pt']]);
        add(`${n0(p[0])} × ${n0(p[1])} = ${O(n0(x))}. ${n0(p[2])} × ${n0(p[3])} = ${GR(n0(y))}.`, base(Object.assign({}, lb, S, { col: 'split', parts: [F(0, 1, 'o'), F(1, 1, 'g')] })), [['in', 'pt0'], ['wait', 500], ['in', 'pt1']]);
        why = why || `${n0(s)} and ${n0(t)} make ${n0(N)}, so no ${W.it} is missed.`; echo = echo || `${B(n0(x))} and ${B(n0(y))} make ${B(n0(T))}.`;
        chainEnd(T, d => `Add the parts: ${O(n0(x))} + ${GR(n0(y))} = ${d ? A(n0(T)) : B(n0(T))}.<br>${so(d)}`, d => base(Object.assign({}, lb, S, { join: 1, col: 'split', cap: { t: `${n0(x)} + ${n0(y)} = ${n0(T)}`, k: d ? 'a' : 'n' } })), [['in', 'cap']]);
      }
      void colc;
    };
    const share = (N, rem, unk) => {              // N into R rows; unk: how the answer is said
      const q0 = plate ? { head: { t: `${n0(N)} in all`, k: 'y' } } : { rl: rl('y') };
      add(`Share ${Y(n0(N))} into ${Y(n0(R))} ${o.equal || 'equal'} ${W.many}.`, base(Object.assign({ trk: 1, fill: 0, show: R, cap: plate ? null : { t: `${n0(N)} to share`, k: 'y' } }, q0)), [['in', 'trk'], ['in', 'cap,head']]);
      add(`Put 1 in each ${W.one}. Do it again until ${rem ? `you can't fill every ${W.one}` : `all ${n0(N)} are used`}.`, base(Object.assign({ trk: 1, ex: rem || 0, exl: rem ? 'left over' : null }, q0, plate ? {} : { cl: { t: `? ${W.on}`, k: 'q' } })), [['deal'], ['pop', 'ex'], ['in', plate ? 'none' : 'cl,cb']]);
      return unk;
    };
    const group = (N, rem) => {
      const hd = plate ? { head: { t: `${n0(C)} in each group`, k: 'y' } } : { cl: cl('y') };
      add(`${Y(n0(N))} in all. Put ${Y(n0(C))} in each ${W.one}.`, base(Object.assign({ show: 1, cap: { t: `${n0(N)} in all`, k: 'y' } }, hd)), [['rows']]);
      add(`Make ${W.many} of ${n0(C)}. Count to ${n0(N - rem)}: ${R <= 10 ? list(R, C) : `${n0(C)}, ${n0(2 * C)}, … ${n0(T)}`}.${rem ? ` ${n0(rem)} left over.` : ''}`, base(Object.assign({ col: 'row', tot: R <= 12 ? tots(R, C, 'n') : null, ex: rem || 0, exl: rem ? 'left over' : null }, hd)), R <= 12 ? [['rows', '', { from: 1 }], ['count'], ['pop', 'ex'], ['in', 'exl']] : [['rows', '', { from: 1 }], ['pop', 'ex']]);
    };
    switch (G.kind) {
      case 'div': case 'miss': {
        const N = T + (G.rem || 0), rem = G.rem || 0, bk = G.kind === 'miss' ? G.by === 'r' : G.by === 'share', q = bk ? C : R, d = bk ? R : C;
        if (plate && bk && C > 20 && R <= 12 && G.kind === 'div' && !G.pre.length && !G.post.length) {
          // 868 ÷ 4: 200 on each plate, then 10, then 7
          const P = [...String(C)].map((x, i, z) => +x * 10 ** (z.length - 1 - i)).filter(Boolean); if (P.length > 3 || N > 9999) return null;
          const hd = { head: { t: `${n0(N)} in all`, k: 'y' } }; let left = N;
          add(`Share ${Y(n0(N))} into ${Y(R)} equal groups.`, base(Object.assign({ trk: 1, show: 0 }, hd)), [['pop', 'trk', { gap: 200 }], ['in', 'head']]);
          P.forEach((p, i) => { left -= p * R; add(`Put ${O(n0(p))} ${i ? 'more ' : ''}in each group. ${R} × ${n0(p)} = ${n0(p * R)}.${left ? ` ${n0(left)} left.` : ' None left.'}`, base({ trk: 1, txt: P.slice(0, i + 1).map(n0).join(' + '), head: { t: left ? `${n0(left)} left` : 'None left', k: 'o' } }), [['in', 'bn'], ['in', 'head']]); });
          eq = d1 => `${TK.EQ.g(n0(N))}${TK.EQ.op('/')}${TK.EQ.g(R)}<span class="eq-op">=</span>${TK.EQ.a(n0(C) + (rem ? ` r ${rem}` : ''), d1)}`;
          add(`${P.length > 1 ? P.map(n0).join(' + ') + ' = ' : 'Each group has '}${A(n0(C))}.<br>So ${n0(N)} ÷ ${R} = ${A(n0(C) + (rem ? ` r ${rem}` : ''))}.` + vEnd() + TK.EQ.end(`Check: ${R} × ${n0(C)} = ${n0(T)}${rem ? `, and ${rem} more` : ''}.`, `${B(n0(N))} divided by ${B(R)} is ${B(n0(C))}${rem ? `, ${B(rem)} left` : ''}.`), base({ txt: n0(C), head: { t: `${n0(C)} in each group`, k: 'a' } }), [['in', 'bn'], ['in', 'head']]);
          break;
        }
        if (d > 12 && !plate || q > 20 || N > 400) return null;
        before(); const st = G.pre.length;
        if (bk) share(N, rem); else group(N, rem);
        void st;
        const yg = /^(PK|K|G?1)$/.test(String((TK.util.grade && TK.util.grade()) || '').replace(/^GRADE\s*/, '')) && !/÷/.test(G.t || '') && G.kind === 'div';
        const f1 = G.kind === 'miss' ? (G.u === 'a' ? x => `${x} × ${n0(d)} = ${n0(T)}` : x => `${n0(d)} × ${x} = ${n0(T)}`) : x => `${n0(N)} ÷ ${n0(d)} = ${x}${rem ? ` r ${n0(rem)}` : ''}`;
        eq = G.kind === 'miss' ? (d1 => (G.u === 'a' ? `${TK.EQ.a(n0(q), d1)}${TK.EQ.op('*')}${TK.EQ.g(n0(d))}` : `${TK.EQ.g(n0(d))}${TK.EQ.op('*')}${TK.EQ.a(n0(q), d1)}`) + `<span class="eq-op">=</span>${TK.EQ.g(n0(T))}`)
          : rem ? (d1 => `${TK.EQ.g(n0(N))}${TK.EQ.op('/')}${TK.EQ.g(n0(d))}<span class="eq-op">=</span>${TK.EQ.a(`${n0(q)} r ${n0(rem)}`, d1)}`) : strip(G, N, '/', d);
        if (yg) eq = d1 => `${TK.EQ.g(n0(N))}<span class="eq-w">${bk ? 'shared by' : 'in groups of'}</span>${TK.EQ.g(n0(d))}<span class="eq-op">=</span>${TK.EQ.a(n0(q) + (rem ? ` r ${rem}` : ''), d1)}`;
        why = `${pl(bk ? R : q, W.one)} of ${n0(C)} ${(bk ? R : q) === 1 ? 'makes' : 'make'} ${n0(T)}${rem ? `, and ${n0(rem)} more is ${n0(N)}` : ''}.`;
        echo = G.kind === 'miss' ? `${B(n0(d))} times ${B(n0(q))} is ${B(n0(T))}.` : `${B(n0(N))} ${yg ? (bk ? 'shared by' : 'in groups of') : 'divided by'} ${B(n0(d))} is ${B(n0(q))}${rem ? `, ${B(n0(rem))} left` : ''}.`;
        const Dn = d1 => base(Object.assign({ trk: bk ? 1 : 0, col: 'row', ex: rem || 0, exl: rem ? `${n0(rem)} left over` : null }, plate ? { head: bk ? { t: `${n0(C)} in each group`, k: d1 ? 'a' : 'n' } : { t: pl(R, 'group'), k: d1 ? 'a' : 'n' } } : { rl: rl(bk ? 'y' : d1 ? 'a' : 'n'), cl: cl(bk ? (d1 ? 'a' : 'n') : 'y') }));
        chainEnd(q, d1 => { const z = d1 ? A(n0(q) + (rem && G.kind !== 'miss' ? ` r ${n0(rem)}` : '')) : B(n0(q)); return `${bk ? `Each ${W.one} has ${d1 ? A(n0(q)) : B(n0(q))}` : `Count the ${W.many}: ${d1 ? A(n0(q)) : B(n0(q))}`}.<br>So ${G.kind === 'miss' ? f1(z) : yg ? `${n0(N)} ${bk ? 'shared by' : 'in groups of'} ${n0(d)} is ${z}` : `${n0(N)} ÷ ${n0(d)} = ${z}`}.`; }, Dn, [['in', plate ? 'head' : bk ? 'cl,cb' : 'rl,rb']]);
        break;
      }
      case 'frac': case 'whole': {
        const r = G.by === 'r', n = G.n, d = G.d, q = G.q, ax = r ? null : 'c', F = `${n}/${d}`, f1 = `1/${d}`, axw = r ? W.one : 'column', FR2 = (a, b) => `<b>${a}/${b}</b>`;
        const D = x => base(Object.assign({ ax }, x)); if (plate && !r) return null; if (d > 12) return null;
        if (G.kind === 'whole') {
          const pt = n * q; add(`${FR2(n, d)} is ${Y(n0(pt))}. That is ${pl(n, 'part')}.`, D({ show: r ? n : R, lit: n, trk: 1, cap: { t: `${F} is ${n0(pt)}`, k: 'y' }, fill: r ? null : n }), [['light', 'dots'], ['in', 'cap']]);
          if (n > 1) add(`Find 1 part: ${n0(pt)} ÷ ${n} = ${O(n0(q))}.`, D({ lit: 1, show: r ? n : R, trk: 1, fill: r ? null : n, cap: { t: `${f1} is ${n0(q)}`, k: 'o' } }), [['light', 'lit'], ['in', 'cap']]);
          add(`The whole has ${d} parts. Draw all ${d}, with ${O(n0(q))} in each.`, D({ col: r ? 'row' : 'colm', trk: r && !plate ? 1 : 0, tot: tots(d, q, 'q') }), [['rows'], ['count', '', { ax }]]);
          eq = d1 => `<b>${F} of</b> ${TK.EQ.a(n0(T), d1)}<span class="eq-op">=</span>${TK.EQ.g(n0(pt))}`; why = `${d} equal parts of ${n0(q)} make the whole.`; echo = `${B(d)} parts of ${B(n0(q))} make ${B(n0(T))}.`;
          chainEnd(T, () => `${d} × ${n0(q)} = ${A(n0(T))}.<br>The whole is ${A(n0(T))}.`, () => D({ col: r ? 'row' : 'colm', tot: tots(d, q, 'a') }), [['count', '', { ax, from: d - 1 }]]); break;
        }
        if (G.pct) eq = d1 => `${TK.EQ.g(G.pct + '%')}<b>of</b> ${TK.EQ.g(n0(T))}<span class="eq-op">=</span>${TK.EQ.a(n0(n * q), d1)}`;
        const pc = G.pct ? `${Y(G.pct + '%')} is ${F}. ` : '';
        add(`${pc}${Y(n0(T))} in all. Make ${Y(d)} equal parts.`, D({ lit: 0, trk: r && !plate ? 1 : 0, cap: { t: `${n0(T)} in all`, k: 'y' }, rl: r && !plate ? { t: `${d} parts`, k: 'y' } : null, cl: !r ? { t: `${d} parts`, k: 'y' } : null }), [['rows'], ['in', 'rl,rb,cl,cb']]);
        const lf = G.left, m = lf ? d - n : n, eq0 = G.pct && !lf ? eq : null; eq = eq0 ? eq0 : lf ? (d1 => `${TK.EQ.g(n0(T))}${TK.EQ.op('-')}<b>${F} of ${n0(T)}</b><span class="eq-op">=</span>${TK.EQ.a(n0(m * q), d1)}`) : (d1 => `<b>${F} of</b> ${TK.EQ.g(n0(T))}<span class="eq-op">=</span>${TK.EQ.a(n0(n * q), d1)}`);
        if (n === 1 && !lf) {
          add(`${FR2(1, d)} is 1 part. ${n0(T)} ÷ ${d}: count 1 ${axw}.`, D({ lit: 1, trk: r && !plate ? 1 : 0, tot: [{ t: f1, k: 'o' }] }), [['light', 'lit'], ['in', 'tot']]);
          why = `${d} parts of ${n0(q)} make ${n0(T)}.`; echo = `One of ${B(d)} equal parts is ${B(n0(q))}.`;
          chainEnd(q, () => `1 part has ${A(n0(q))}.<br>So ${G.pct ? `${G.pct}%` : FR2(1, d)} of ${n0(T)} = ${A(n0(q))}.`, () => D({ lit: 1, trk: r && !plate ? 1 : 0, tot: [{ t: n0(q), k: 'a' }] }), [['count', '', { ax }]]); break;
        }
        add(`1 part: ${n0(T)} ÷ ${d} = ${O(n0(q))}.`, D({ lit: 1, trk: r && !plate ? 1 : 0, tot: [{ t: n0(q), k: 'o' }] }), [['light', 'lit'], ['in', 'tot']]);
        if (lf) add(`${n} of the ${d} parts are used. ${pl(m, 'part')} left.`, D({ lit: m, trk: r && !plate ? 1 : 0, cap: { t: `${pl(m, 'part')} left`, k: 'o' } }), [['light', 'lit'], ['in', 'cap']]);
        else add(`${FR2(n, d)} is ${n} parts. Color ${n} parts.`, D({ lit: n, trk: r && !plate ? 1 : 0, cap: { t: `${n} parts`, k: 'o' } }), [['light', 'lit'], ['in', 'cap']]);
        why = lf ? `${n}/${d} are used, so ${m}/${d} ${m === 1 ? 'is' : 'are'} left.` : `The bottom number makes ${d} parts. The top takes ${n}.`; echo = `${B(m)} ${m === 1 ? 'part' : 'parts'} of ${B(n0(q))} ${m === 1 ? 'is' : 'make'} ${B(n0(m * q))}.`;
        chainEnd(m * q, () => `${m} × ${n0(q)} = ${A(n0(m * q))}.<br>${lf ? `${A(n0(m * q))} left.` : `So ${G.pct ? `${G.pct}%` : FR2(n, d)} of ${n0(T)} = ${A(n0(m * q))}.`}`, () => D({ lit: m, trk: r && !plate ? 1 : 0, tot: tots(m, q, 'a') }), [['count', '', { ax }]]);
        break;
      }
      case 'factor': {
        const k = G.a, N = G.N, rem = G.rem, yes = !rem; if (G.by === 'r') [R, C] = [G.b, k]; if (R > 12) return null;
        add(`Can ${Y(n0(N))} make full rows of ${Y(n0(k))}?`, base({ show: 1, cl: cl('y'), cap: { t: `${n0(N)} in all`, k: 'y' } }), [['rows']]);
        add(`Count in ${n0(k)}s: ${list(R, k)}.${rem ? ` ${n0(rem)} left over.` : ''}`, base({ col: 'row', cl: cl('y'), tot: tots(R, k, 'n'), ex: rem, exl: rem ? `${n0(rem)} left over` : null }), [['rows', '', { from: 1 }], ['count'], ['pop', 'ex']]);
        eq = d1 => `<span style="display:inline-flex;align-items:center;gap:6px;white-space:nowrap;font-size:.74em">${TK.EQ.g(n0(k))}<b>a factor of</b>${TK.EQ.g(n0(N))}<b>?</b>${TK.EQ.a(G.verdict, d1)}</span>`; why = yes ? `${n0(R)} × ${n0(k)} = ${n0(N)}. None left over.` : `A factor leaves none left over.`; echo = `${B(n0(k))} is ${yes ? '' : 'not '}a factor of ${B(n0(N))}.`;
        add(`${yes ? `${n0(R)} full rows, none left over` : `The rows are not full`}.<br>${A(G.verdict)}: ${n0(k)} is ${yes ? '' : 'not '}a factor of ${n0(N)}.` + TK.EQ.end(why, echo), base({ col: 'row', cl: cl('y'), rl: rl(yes ? 'a' : 'n'), ex: rem, exl: rem ? `${n0(rem)} left over` : null }), [['in', 'rl,rb']]);
        break;
      }
      case 'turn': {
        if (R === C) return null;
        add(`${Y(pl(R, W.one))} of ${Y(n0(C))}.`, base(lab), [['rows']]);
        if (R <= 12) add(`Count in ${n0(C)}s: ${R > 6 ? `${n0(C)}, ${n0(2 * C)}, … ?` : list(R, C, true)}`, base(Object.assign({}, lab, { col: 'row', tot: tots(R, C, 'q') })), [['count']]);
        const r0 = R, c0 = C; [R, C] = [C, R];
        add(`Turn it: ${pl(R, W.one)} of ${n0(C)}. No ${W.it}s added, none taken away.`, base({ rl: rl('g'), cl: cl('g'), col: 'row' }), [['cols'], ['in', 'rl,rb,cl,cb']]);
        eq = d1 => `<span style="display:inline-flex;align-items:center;gap:6px;white-space:nowrap;font-size:.8em">${TK.EQ.g(n0(r0))}${TK.EQ.op('*')}${TK.EQ.g(n0(c0))}<span class="eq-op">=</span>${TK.EQ.g(n0(c0))}${TK.EQ.op('*')}${TK.EQ.g(n0(r0))}<span class="eq-op">=</span>${TK.EQ.a(n0(T), d1)}</span>`;
        why = `Same ${W.it}s, turned around.`; echo = `${B(n0(r0))} times ${B(n0(c0))} is ${B(n0(c0))} times ${B(n0(r0))}.`;
        add(`Both make ${A(n0(T))}.<br>${n0(r0)} × ${n0(c0)} = ${A(n0(T))} and ${n0(c0)} × ${n0(r0)} = ${A(n0(T))}.` + vEnd() + TK.EQ.end(why, echo), base({ rl: rl('g'), cl: cl('g'), col: 'row', cap: { t: `${n0(T)} ${W.it}s`, k: 'a' } }), [['in', 'cap']]);
        break;
      }
      case 'skip': {
        R = Math.round(G.end / C); if (R > 12) return null; const bx = new Set(G.boxes), D = q => base({ col: 'row', cl: cl('y'), tot: Array.from({ length: R }, (_, i) => { const v = (i + 1) * C, b = bx.has(v); return { t: b && q ? '?' : n0(v), k: b ? (q ? 'q' : 'a') : 'n' }; }) });
        add(`Each ${W.one} has ${Y(n0(C))}. Count in ${n0(C)}s.`, base({ show: 1, cl: cl('y') }), [['rows']]);
        add(`Count the ${W.many}: ${Array.from({ length: R }, (_, i) => bx.has((i + 1) * C) ? '?' : n0((i + 1) * C)).join(', ')}`, D(true), [['count']]);
        eq = d1 => '<span style="display:inline-flex;align-items:center;gap:4px;white-space:nowrap;font-size:.84em">' + Array.from({ length: R }, (_, i) => (i + 1) * C).slice(-4).map(v => bx.has(v) ? TK.EQ.a(n0(v), d1) : TK.EQ.g(n0(v))).join('<span class="eq-op">,</span>') + '</span>';
        why = `Every jump is ${n0(C)} more.`; echo = `Count in ${B(n0(C))}s to ${B(n0(G.end))}.`;
        add(`Add ${n0(C)} each time: ${n0(G.end - C)} + ${n0(C)} = ${A(n0(G.end))}.` + TK.EQ.end(why, echo), D(false), [['count', '', { from: Math.max(0, R - 2) }]]);
        break;
      }
      case 'tell': {
        const N = G.word === 'groups' && plate ? 'groups' : W.many, cw = G.word === 'columns';
        if (cw && !plate) {
          add(`Count the columns: ${B(n0(C))}.`, base({ col: 'colm', cl: { t: `${n0(C)} columns`, k: 'o' } }), [['cols'], ['in', 'cl,cb']]);
          add(`Count 1 column: ${B(n0(R))} ${W.it}s.`, base({ ax: 'c', lit: 1, col: 'colm', cl: { t: `${n0(C)} columns`, k: 'o' }, rl: { t: `${n0(R)} in each`, k: 'g' } }), [['light', 'lit'], ['in', 'rl,rb']]);
          eq = d1 => `${TK.EQ.a(n0(C), d1)}<b> columns of </b>${TK.EQ.a(n0(R), d1)}`; why = `Each column has the same number.`; echo = `${B(n0(C))} columns of ${B(n0(R))} make ${B(n0(T))}.`;
          if (C > 12) return null;
          add(`${n0(C)} columns of ${n0(R)}: ${C > 6 ? '' : list(C, R) + '. '}${A(n0(T))} in all.` + TK.EQ.end(why, echo), base({ ax: 'c', col: 'colm', tot: tots(C, R, 'a'), cl: { t: `${n0(C)} columns`, k: 'a' }, rl: { t: `${n0(R)} in each`, k: 'a' } }), [['count', '', { ax: 'c' }]]); break;
        }
        if (R > 12 || R === 1) return null;
        if (G.find === 'r') {
          add(`1 ${W.one} has ${Y(n0(C))}.`, base(Object.assign({ lit: 1 }, plate ? { head: { t: `${n0(C)} in each group`, k: 'y' } } : { cl: cl('y') })), [['light', 'lit']]);
          add(`Count the ${N}: 1, ${R > 2 ? '2, ' : ''}…`, base(Object.assign({ col: 'row', tot: Array.from({ length: R }, (_, i) => ({ t: i === R - 1 ? '?' : String(i + 1), k: i === R - 1 ? 'q' : 'n' })) }, plate ? { head: { t: `${n0(C)} in each group`, k: 'y' } } : { cl: cl('y') })), [['count']]);
          eq = d1 => `${TK.EQ.a(n0(R), d1)}<b> ${N} of </b>${TK.EQ.g(n0(C))}`;
          add(`There are ${A(n0(R))} ${N} of ${n0(C)}.` + TK.EQ.end(`Count each ${W.one} one time.`, `${B(n0(R))} ${N} of ${B(n0(C))} make ${B(n0(T))}.`), base(Object.assign({ col: 'row', tot: Array.from({ length: R }, (_, i) => ({ t: String(i + 1), k: i === R - 1 ? 'a' : 'n' })) }, plate ? { head: { t: pl(R, 'group'), k: 'a' } } : { rl: rl('a'), cl: cl('y') })), [['count', '', { from: R - 1 }], ['in', 'rl,rb,head']]); break;
        }
        if (G.find === 'c') {
          if (C > 12) return null;
          add(`There are ${B(n0(R))} ${N}.`, base(Object.assign({ col: 'row' }, plate ? { head: { t: pl(R, 'group'), k: 'n' } } : { rl: rl('n') })), [['rows']]);
          add(`Look at 1 ${W.one}. Count: 1, ${C > 2 ? '2, ' : ''}…`, base({ lit: 1, tot: [{ t: '?', k: 'q' }] }), [['light', 'lit'], ['in', 'tot']]);
          eq = d1 => `${TK.EQ.g(n0(R))}<b> ${N} of </b>${TK.EQ.a(n0(C), d1)}`;
          add(`${A(n0(C))} ${W.on}.` + TK.EQ.end(`Every ${W.one} has the same number.`, `${B(n0(R))} ${N} of ${B(n0(C))} make ${B(n0(T))}.`), base(Object.assign({ tot: Array.from({ length: R }, () => ({ t: n0(C), k: 'a' })) }, plate ? { head: { t: `${n0(C)} in each group`, k: 'a' } } : { rl: rl('n'), cl: cl('a') })), [['count']]); break;
        }
        add(`Count the ${N}: ${B(n0(R))}.`, base(Object.assign({ col: 'row' }, plate ? { head: { t: pl(R, 'group'), k: 'o' } } : { rl: rl('o') })), [['rows'], ['in', 'rl,rb,head']]);
        add(`Count 1 ${W.one}: ${B(n0(C))}. Each ${W.one} has the same.`, base(Object.assign({ lit: 1 }, plate ? { head: { t: `${n0(C)} in each group`, k: 'o' } } : { rl: rl('o'), cl: cl('g') })), [['light', 'lit'], ['in', 'cl,cb,head']]);
        eq = d1 => `${G.u === 'gc' ? TK.EQ.a(n0(R), d1) : TK.EQ.g(n0(R))}<b> ${N} of </b>${G.u === 'gc' ? TK.EQ.a(n0(C), d1) : TK.EQ.g(n0(C))}${G.all === false ? '' : `<span class="eq-op">=</span>${TK.EQ.a(n0(T), d1)}`}`;
        why = `Every ${W.one} has ${n0(C)}, so the ${N} are equal.`; echo = `${B(n0(R))} ${N} of ${B(n0(C))} make ${B(n0(T))}.`;
        add(`${A(n0(R))} ${N} of ${A(n0(C))}.<br>${R <= 6 ? list(R, C).replace(/, [^,]*$/, '') + `, ` : ''}${A(n0(T))} in all.` + TK.EQ.end(why, echo), base(Object.assign({ col: 'row', tot: tots(R, C, 'a') }, plate ? { head: { t: `${pl(R, 'group')} of ${n0(C)}`, k: 'a' } } : { rl: rl('a'), cl: cl('a') })), [['count']]);
        break;
      }
      case 'equal': {
        if (C > 20) return null; const word = G.fair ? 'fair' : 'equal', hd = t => plate ? { head: t } : {};
        add(`Are the ${W.many} ${word}? Count 1 ${W.one}: ${B(C)}.`, base({ lit: 1, tot: [{ t: n0(C), k: 'o' }] }), [['light', 'lit'], ['in', 'tot']]);
        add(`Now count every ${W.one}: ${Array(R).fill(C).join(', ')}.`, base({ col: 'row', tot: Array.from({ length: R }, () => ({ t: n0(C), k: 'n' })) }), [['count']]);
        eq = d1 => `<b>${word}?</b> ${TK.EQ.a(G.verdict, d1)}`; why = `Every ${W.one} has the same number.`; echo = `${B(R)} ${W.many} of ${B(C)} are ${word}.`;
        add(`They all have ${n0(C)}.<br>${G.verdict === 'Fair' ? `It is ${A('fair')}` : `${A(G.verdict)}, ${G.show ? `${R} equal groups show ${G.show}` : `they are ${word}`}`}.` + TK.EQ.end(why, echo), base(Object.assign({ tot: Array.from({ length: R }, () => ({ t: n0(C), k: 'a' })) }, hd({ t: `${n0(C)} in each group`, k: 'a' }))), [['in', 'tot,head']]);
        break;
      }
      case 'add': {
        if (R > 12) return null; const s = Array(R).fill(n0(C)).join(' + '), lg = R > 6;
        add(`${lg ? `${n0(R)} times ${n0(C)}` : s}: that is ${Y(pl(R, W.one))} of ${Y(n0(C))}.`, base(lab), [['rows']]);
        add(R === 2 ? `Count in ${n0(C)}s: ${n0(C)}, …` : `Count in ${n0(C)}s: ${list(R, C, true)}`, base(Object.assign({}, lab, { col: 'row', tot: tots(R, C, 'q') })), [['count']]);
        eq = lg || R > 4 ? strip(G, R, '*', C) : d1 => `${Array(R).fill(TK.EQ.g(n0(C))).join(TK.EQ.op('+'))}<span class="eq-op">=</span>${TK.EQ.a(n0(T), d1)}`;
        why = `Adding the same number again and again is multiplying.`; echo = `${B(n0(R))} ${W.many} of ${B(n0(C))} make ${B(n0(T))}.`;
        chainEnd(T, () => `${lg ? '' : `${s} = ${A(n0(T))}.<br>`}${n0(R)} × ${n0(C)} = ${A(n0(T))}.`, () => base(Object.assign({}, lab, { col: 'row', tot: tots(R, C, 'a') })), [['count', '', { from: R - 1 }]]);
        break;
      }
      default: {
        // a × b: the picture is R rows of C; the problem may say it the other way round
        let { a, b } = G; const sw = !near(a, R) || !near(b, C);
        if (T > (plate ? 9999 : 400) || plate && R > 12) return null;
        const so = G.kind === 'rows' ? (d => `${n0(a)} ${G.word} of ${n0(b)} make ${d ? A(n0(T)) : B(n0(T))}.`) : G.kind === 'double' ? (d => `Double ${n0(b)} is ${d ? A(n0(T)) : B(n0(T))}.`) : G.kind === 'area' ? (() => `Area = ${A(n0(T) + U)}.`) : G.back ? (d => `So ${n0(T)} ÷ ${n0(b)} = ${n0(a)}. The missing number is ${d ? A(n0(T)) : B(n0(T))}.`)
          : (d => `So ${n0(a)} × ${n0(b)} = ${d ? A(n0(T)) : B(n0(T))}.`);
        eq = G.kind === 'double' ? (d1 => `<b>double </b>${TK.EQ.g(n0(b))}<span class="eq-op">=</span>${TK.EQ.a(n0(T), d1)}`) : G.kind === 'square' ? (d1 => `${TK.EQ.g(n0(R) + '²')}<span class="eq-op">=</span>${TK.EQ.g(n0(R))}${TK.EQ.op('*')}${TK.EQ.g(n0(C))}<span class="eq-op">=</span>${TK.EQ.a(n0(T), d1)}`)
          : G.kind === 'rows' ? (d1 => `${TK.EQ.g(n0(a))}<b> ${G.word} of </b>${TK.EQ.g(n0(b))}<span class="eq-op">=</span>${TK.EQ.a(n0(T), d1)}`) : G.back ? (d1 => `${TK.EQ.a(n0(T), d1)}${TK.EQ.op('/')}${TK.EQ.g(n0(b))}<span class="eq-op">=</span>${TK.EQ.g(n0(a))}`) : strip(G, a, '*', b);
        if (G.kind === 'area' || G.kind === 'square' && look !== 'plates') { if (look === 'dots') return ARR.plan(G, Object.assign({}, o, { look: 'tiles' })); why = G.kind === 'area' ? `Area counts the squares inside.` : `${n0(R)}² means ${n0(R)} rows of ${n0(R)}.`; echo = G.kind === 'area' ? `${B(n0(a))} times ${B(n0(b))} is ${B(n0(T))}.` : `${B(n0(R))} squared is ${B(n0(T))}.`; }
        if (G.kind === 'area') { lab.rl = { t: `${n0(R)} ${G.unit}`, k: 'y' }; lab.cl = { t: `${n0(C)} ${G.unit}`, k: 'y' }; }
        if (sw && (G.kind === 'mul' || G.kind === 'miss')) echo = `${B(n0(a))} times ${B(n0(b))} is ${B(n0(T))}.`;
        before();
        const first = G.kind === 'area' ? `The sides are ${Y(n0(a) + ' ' + G.unit)} and ${Y(n0(b) + ' ' + G.unit)}. That is ${pl(R, 'row')} of ${pl(C, 'square')}.` : G.kind === 'double' ? `Double means 2 ${W.many} of ${Y(n0(b))}.` : G.kind === 'square' ? `${Y(n0(R) + '²')} is ${n0(R)} rows of ${n0(R)}. It makes a square.`
          : G.back ? `Which number ÷ ${Y(n0(b))} is ${Y(n0(a))}? Build it back: ${pl(R, W.one)} of ${n0(C)}.` : `${Y(pl(R, W.one))} of ${Y(n0(C))}.`;
        product(first, a, b, so); void sw;
      }
    }
    void tail; void tailA; void dig;
    if (!L.length) return null;
    return { kind: G.kind, eq: ARR.oneLine(eq), steps: ARR.steps(L), end: G.end, hint: plate ? null : 'Tap a dot to split the array.' };
  };

  /* ---------------- Show me (M18, Tim 11 Dec; tk.js "Show me | Try it"): the problem's own array, 2 to 4 steps, one move a
     step. The total to find: "3 rows of 4.", then count the rows in 4s (few rows), the columns (few columns), or split the
     columns (5 + 2, 10 + 4, or the set-up's own split): "3 × 5 = 15 and 3 × 2 = 6.", "15 + 6 = 21.", "So 3 × 7 = 21."
     A row or column "?" (division): "12 shared into 3 rows. Each row has 4." / "12 in rows of 4. Count in 4s ...".
     null when the array is not the problem's sum (its numbers, its answer). */
  function arrDemo(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start), R = S0.r, C = S0.c, T = R * C, rv = S0.rev || {};
    if (!(R >= 1 && C >= 1)) return null;
    const U0 = !rv.r && !rv.c ? null : !rv.r ? 'r' : !rv.c ? 'c' : 't'; if (!U0) return null;
    const eqv = (x, y) => Number.isFinite(x) && Math.abs(x - y) < 1e-9, ans = P.ans || [], gv = P.gives || [];
    const H0 = U0 === 'r' ? R : U0 === 'c' ? C : T, K0 = U0 === 'r' ? C : R, last = ans.length ? ans[ans.length - 1] : NaN;
    // what to find: the total, or the row / column "?"; the problem's sum (when it has one) must be this array's
    // the problem's sum, when it is this array's (a sum read wrong from the words, or another part's, is left out)
    const x0 = P.ex && (P.ex.op === '*' || P.ex.op === '/') ? P.ex : null, f0 = x0 ? [x0.a, x0.b].filter(Number.isFinite) : [];
    const ex = !x0 ? null : x0.op === '*' ? ((f0.length === 2 ? (eqv(f0[0], R) && eqv(f0[1], C)) || (eqv(f0[0], C) && eqv(f0[1], R)) : f0.length === 1 && (eqv(f0[0], R) || eqv(f0[0], C))) && (x0.r == null || eqv(x0.r, T)) ? x0 : null)
      : eqv(x0.a, T) && (eqv(x0.b, R) || eqv(x0.b, C)) && (x0.r == null || eqv(x0.r, T / x0.b)) ? x0 : null;
    const full = !!ex && ex.op === '*' && !ex.miss && Number.isFinite(ex.b) && Number.isFinite(ex.r);
    let U = U0;
    if (ex && ex.op === '*') {
      if (ex.miss === 'b') { if (U0 === 't' || !eqv(ex.a, K0)) return null; }
      else if (ex.r == null || !ans.length || eqv(last, T)) U = 't';
      else if (U0 === 't' || !eqv(last, H0)) return null;
    } else if (ex) {
      if (U0 === 't' || !eqv(ex.b, K0) || (ans.length && !ans.some(v => eqv(v, H0)))) return null;
    } else {
      // no sum: the last answer listed; none listed: the last number in its words (a warm-up's answer), its sides in the words too
      const inG = v => gv.some(x => eqv(x, v));
      if (ans.length) { if (eqv(last, T)) U = 't'; else if (U0 === 't' || !eqv(last, H0)) return null; }
      else {
        const tg = gv.length ? gv[gv.length - 1] : NaN;
        if (eqv(tg, T)) U = 't'; else if (U0 === 't' || !eqv(tg, H0)) return null;
        if (U === 't' ? !(inG(R) && inG(C)) : !(inG(K0) && inG(T))) return null;
        if (R === 1 || C === 1) return null;
      }
    }
    if (U !== 't' && (R === 1 || C === 1)) return null;
    const g0 = { R, C, T, pre: [], post: [], rem: 0, u: 'r', verdict: null }, x1 = ex && ex.op === '*' ? ex : null;
    if (U === 't') { const sw = R !== C && (x1 && eqv(x1.a, C) || new RegExp(`(^|[^\\d.,])${C}\\s*[×x]\\s*${R}(?![\\d,])`).test(P.text || '')); return ARR.plan(Object.assign(g0, { kind: 'mul', a: sw ? C : R, b: sw ? R : C, end: T }), { split: S0.split }); }
    const H = U === 'r' ? R : C, K = U === 'r' ? C : R;       // the number to find, the known side
    return ARR.plan(Object.assign(g0, (ex ? ex.op === '/' : /÷|divi|share/i.test(P.text || '')) ? { kind: 'div', a: T, b: K, by: U === 'c' ? 'share' : 'group', end: H } : { kind: 'miss', a: K, b: H, u: x1 && x1.miss === 'b' ? 'b' : 'a', by: U === 'c' ? 'r' : 'c', end: H }), {});
  }

  // the rows and columns to load for a problem: the set-up's own when they fit it, else the first sum (or fraction, or
  // rectangle) in its words that does; { rows, cols } or null
  ARR.fitRC = (P, R, C, ok) => {
    const w = ARR.words(P), go = (r, c) => { if (!Number.isInteger(r) || !Number.isInteger(c) || r < 1 || c < 1 || r > 20 || c > 50 || r * c > 400) return null; let g = null; try { g = ARR.goal(P, r, c, r * c, { w }); } catch (e) { g = null; } return g && (!ok || ok(g)) ? g : null; };
    if (go(R, C)) return null;
    const L = [], f = ARR.fracIn(w.t); if (f && f.N / f.d) L.push([f.d, f.N / f.d]);
    ARR.sums(w.t).concat(ARR.sums(w.at)).forEach(e => { if (e.op === '*') { L.push([e.a, e.b]); if (e.a > 20) L.push([e.b, e.a]); } else if (e.op === '/') { const q = e.rem ? e.r : e.a / e.b; L.push(q <= 12 && e.b <= 10 ? [q, e.b] : [e.b, q]); } });
    let m; const re = /(\d+)\s+(?:equal\s+)?(?:groups?|rows?|columns?)\s+of\s+(\d+)/gi; while ((m = re.exec(w.t))) L.push([+m[1], +m[2]]);
    const z = [...w.t.matchAll(/(?<![\d.])(\d{1,2})\s*(?:cm|mm|m|in|inches|ft|feet|yd|units?)\b/gi)].map(x => +x[1]); if (/\barea\b/i.test(w.t) && z.length === 2) L.push([Math.min(...z), Math.max(...z)]);
    const best = L.find(([r, c]) => go(r, c)); return best ? { rows: best[0], cols: best[1] } : null;
  };
  ARR.fitCfg = (cfg, P) => {
    let R = num(cfg.rows, NaN), C = num(cfg.cols, NaN); const T = num(cfg.total, NaN); if (isQ(cfg.rows) && T && C) R = T / C; if (isQ(cfg.cols) && T && R) C = T / R;
    if (!P || !P.text || !(R >= 1 && C >= 1)) return null;
    if ((P.gives || []).some(v => near(v, R)) && (P.gives || []).some(v => near(v, C))) return null;      // the set-up's numbers are the problem's
    const b = ARR.fitRC(P, R, C); if (!b) return null;
    if ((P.gives || []).length && ![b.rows, b.cols, b.rows * b.cols].some(x => P.gives.some(v => near(v, x)))) return null;
    const c = Object.assign({}, cfg, b, { showTotal: true }); delete c.total; delete c.answer; delete c.answers; delete c.split; delete c.label; return c;
  };

  const def = {
    key: 'array', title: 'Array', icon: '⠿', place: 'tab', kit: 'Cells', headH: 0, fluid: 'both',
    // the controls always under the picture (M18, Tim's 4th example: the side column of buttons was messy and squeezed
    // the array): one row of Rows and Columns steppers, the array above it as big as the room lets it be
    ctrlAt: 'under',
    // a tall array: the step card beside it, so the dots keep their size
    dmBeside: ctx => { const D = ctx.s.D || {}, R = D.R || ctx.s.r, C = D.C || ctx.s.c; return (!D.look || D.look === 'dots' || D.look === 'tiles') && R >= 6 && C <= R * 1.05; },
    winId: 'p-array',
    // the problem's own kind first (AwsajArr: the sums, stories, shares, fractions of an amount ...); else the older reading of
    // a plain sum on this array
    demo(ctx, P) {
      if (!ctx.start) return null; const S0 = JSON.parse(ctx.start), R = S0.r, C = S0.c;
      let G = null; try { G = ARR.goal(P, R, C, R * C); } catch (e) { G = null; }
      return (G && ARR.plan(G, { look: G.kind === 'area' ? 'tiles' : 'dots', split: S0.split })) || (G || ARR.known(P) || !ARR.asks(S0, P) ? null : arrDemo(ctx, P));
    },
    // the array is the wrong size for its problem: the problem's own rows and columns (5 + 5 + 5 on a 2 by 10 array)
    fromProb(cfg, P) { return ARR.fitCfg(cfg, P); },
    // two 2-digit sides belong on the area model; a perimeter belongs on grid paper (walk round the edge)
    redirect(c, P) {
      const r = num(c.rows, NaN), k = num(c.cols, NaN); if (!P) return null;
      // "Is 29 a prime number?" with a hidden side (1 is in the printed answer)
      const pm = !(r >= 1 && k >= 1) && (P.text || '').match(/is (\d+) (?:a )?prime/i); if (pm && +pm[1] <= 100 && [r, k].some(x => x === +pm[1])) return { k: 'factorpairs', n: +pm[1] };
      if (!(r >= 1 && k >= 1)) return null;
      if (/\bperimeter\b/i.test(P.text || '') && !/\barea\b/i.test(P.text || '') && r <= 20 && k <= 30) return { k: 'grid', cols: Math.max(r, k), rows: Math.min(r, k) };
      // every factor of a number, or is it prime: the factor pairs are found in order there
      const fm = (P.text || '').match(/(?:all (?:the )?(?:factors?|factor pairs)|factor pairs?|factor bug|factor rainbow|^.{0,40}factors) (?:of|for) (\d+)(?!\d)(?! and)/i) || (P.text || '').match(/is (\d+) (?:a )?prime/i);
      if (fm && +fm[1] === Math.round(r * k) && +fm[1] <= 100) return { k: 'factorpairs', n: +fm[1] };
      if ((r > 12 && k > 12) || Math.max(r, k) > MAX) return { k: 'areamodel', a: r, b: k };
      return null;
    },
    winW: (ctx, AW) => Math.min(860, AW * 0.5),
    init(cfg) {
      const st = Object.assign({ rows: 3, cols: 4 }, cfg), rq = isQ(st.rows), cq = isQ(st.cols), tn = num(st.total, NaN);
      let r = num(st.rows, NaN), c = num(st.cols, NaN);
      if (rq && Number.isFinite(tn) && c) r = tn / c; if (cq && Number.isFinite(tn) && r) c = tn / r;
      r = clamp(Math.round(r) || 3, 1, MAX); c = clamp(Math.round(c) || 4, 1, MAX);
      const sp = Math.round(num(st.split, 0)), s = { r, c, split: sp > 0 && sp < c ? sp : 0, cut: sp > 0 && sp < c, tot: st.showTotal !== false, rev: {} };
      if (!rq) s.rev.r = true; if (!cq) s.rev.c = true;
      // the old tool's "?" values, in order (rows, columns, total): answers[i], or answer when it is the only unknown
      const q = [rq && 'r', cq && 'c', 't'].filter(Boolean), A = Array.isArray(st.answers) ? st.answers : null;
      s.ans = {}; q.forEach((k, i) => { if (A && A[i] != null) s.ans[k] = String(A[i]); else if (st.answer != null && q.length === 1) s.ans[k] = String(st.answer); });
      return s;
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.ans = s.ans || {}; if (s.cut == null) s.cut = s.split > 0; },
    read(ctx) {
      const s = ctx.s, a = s.ans, sp = s.split;
      // the rows and columns are the steppers under the picture (and its labels): only the total is a reading
      return s.tot ? [{ k: 't', label: `${s.r} × ${s.c}`, val: a.t && ctx.s.r * ctx.s.c === this.startT(ctx) ? a.t : String(s.r * s.c), big: true }] : [];
    },
    startT(ctx) { try { const o = JSON.parse(ctx.start); return o.r * o.c; } catch (e) { return -1; } },
    turn(s) { const col = {}; Object.keys(s.col).forEach(id => { const [i, j] = id.split('_'); col[did(j, i)] = s.col[id]; }); [s.r, s.c] = [s.c, s.r]; s.col = col; s.split = 0; s.cut = false;
      const rv = s.rev.r; s.rev.r = s.rev.c; s.rev.c = rv; },
    controls(ctx) {
      const s = ctx.s;
      return [
        { t: 'step', k: 'r', label: 'Rows', val: s.r, html: ctx.shown('r') ? String(s.r) : '?', min: 1, max: MAX, inc: () => this.step(ctx, 'r', 1), dec: () => this.step(ctx, 'r', -1) },
        { t: 'step', k: 'c', label: 'Columns', val: s.c, html: ctx.shown('c') ? String(s.c) : '?', min: 1, max: MAX, inc: () => this.step(ctx, 'c', 1), dec: () => this.step(ctx, 'c', -1) },
        { t: 'step', k: 'sp', label: 'Split after column', val: on(s) ? s.split + 1 : 0, html: on(s) ? String(s.split) : 'none', min: 0, max: s.c + 1, opt: true,
          inc: () => { if (!on(s)) { s.cut = true; s.split = 0; } else if (s.split < s.c) s.split++; else return false; },
          dec: () => { if (!on(s)) return false; if (s.split > 0) s.split--; else s.cut = false; } },
        { t: 'btn', k: 'turn', label: 'Turn around', ic: 'turn', opt: true, run: () => { this.turn(s); ctx.toast(`${s.c} × ${s.r} is the same as ${s.r} × ${s.c}`); } },
      ];
    },
    // what the model shows (tools_touch_test): the rows, columns and total on show, each part's fact on show
    shows(ctx) {
      const s = ctx.s, out = [];
      if (s.D && ctx.mode === 'show') { ARR.words1(ctx).forEach(t => (t.match(/\d[\d,]*/g) || []).forEach(x => out.push(x.replace(/,/g, '')))); return out; }
      if (ctx.shown('r')) out.push(String(s.r)); if (ctx.shown('c')) out.push(String(s.c));
      if (s.tot && ctx.shown('t')) out.push(def.read(ctx)[0].val);
      if (on(s)) { if (ctx.shown('s1')) out.push(String(s.r * s.split)); if (ctx.shown('s2')) out.push(String(s.r * (s.c - s.split))); out.push(String(s.split), String(s.c - s.split)); }
      return out;
    },
    // rows or columns that are the problem's answer become a "?" (worked out from the total)
    hideAnswer(cfg, A) {
      const r = num(cfg.rows, NaN), c = num(cfg.cols, NaN);
      if (Number.isFinite(r) && Number.isFinite(c) && cfg.total == null) cfg.total = r * c;
      if (A.hit(r * c)) return cfg;      // the total is asked: the rows and columns are what the picture shows
      if (Number.isFinite(r) && A.hit(r)) cfg.rows = '?'; else if (Number.isFinite(c) && A.hit(c)) cfg.cols = '?';
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one part lit a step with its fact and the running total. A split: the left part, then the
    // right part (15 + 6 = 21). Else row by row ("7 + 7 = 14"; more than 9 rows: rows together)
    steps(ctx) {
      const s = ctx.s, T = s.r * s.c, dots = f => c => [...c.v.box.querySelectorAll('[data-d] .ar-dot')].filter(e => { const [i, j] = e.parentNode.dataset.d.split('_').map(Number); return f(i, j); });
      if (on(s)) {
        const a = s.r * s.split, b = s.r * (s.c - s.split);
        return [{ say: `${s.r} × ${s.split} = ${a}`, run: S => { S.rev.s1 = true; }, hi: dots((i, j) => j < s.split) },
          { say: `${s.r} × ${s.c - s.split} = ${b}. ${a} + ${b} = ${T}`, run: S => { S.rev.s2 = true; S.rev.r = true; S.rev.c = true; S.rev.t = true; }, hi: dots((i, j) => j >= s.split) }];
      }
      const k = Math.ceil(s.r / 9), out = [];
      for (let i0 = 0; i0 < s.r; i0 += k) {
        const i1 = Math.min(s.r, i0 + k), n = (i1 - i0) * s.c, b = i0 * s.c, last = i1 === s.r;
        out.push({ say: `${i1 - i0 === 1 ? `Row ${i0 + 1}` : `Rows ${i0 + 1} to ${i1}`}: ${n}. ${b ? `${b} + ${n} = ${b + n}` : n}${last ? `. ${s.r} × ${s.c} = ${T}` : ''}`,
          run: S => { if (last) { S.rev.r = true; S.rev.c = true; S.rev.t = true; } }, hi: dots(i => i >= i0 && i < i1) });
      }
      return out;
    },
    note(ctx) { const s = ctx.s; return on(s) ? `${s.r} × ${s.c} = ${s.r} × ${s.split} + ${s.r} × ${s.c - s.split}` : ''; },
    summary: ctx => { const s = ctx.s; return { rows: s.r, cols: s.c, split: s.split, total: s.r * s.c, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    step(ctx, a, d) {
      const s = ctx.s, v = s[a] + d;
      if (v < 1 || v > MAX) { ctx.toast(v < 1 ? `An array needs at least 1 ${a === 'r' ? 'row' : 'column'}` : `That is the most ${a === 'r' ? 'rows' : 'columns'} (${MAX})`); return false; }
      s[a] = v; sync(s);
    },
    draw(ctx) {
      if (ARR.draw(ctx, `Array: ${ctx.s.r} rows of ${ctx.s.c}`)) return;
      fitRoom(ctx);
      const { s, v } = ctx, G = geo(s), sel = ctx.sel || '';
      let g = `<rect class="ar-bg" data-bg="1" x="${OX - 22}" y="${OY - 22}" width="${s.c * SP + 44}" height="${s.r * SP + 44}" rx="22"/>`;
      // labels: columns along the top, rows down the side ("?" until shown)
      const lab = (k, x, y, txt, anchor) => ctx.shown(k) ? T(x, y, txt, 30, 't-muted', anchor, 700) :
        `<g data-q="${k}"><rect class="qbox" x="${x - (anchor === 'end' ? 56 : 28)}" y="${y - 20}" width="56" height="40" rx="10"/>${T(x - (anchor === 'end' ? 28 : 0), y + 1, '?', 26, 'qtxt')}</g>`;
      g += lab('c', G.lx, G.ly, `${s.c} column${s.c === 1 ? '' : 's'}`, 'middle');
      g += lab('r', OX - 26, OY + s.r * SP / 2, String(s.r), 'end');
      for (let i = 0; i < s.r; i++) for (let j = 0; j < s.c; j++) {
        const id = did(i, j);
        g += `<g data-d="${id}"><rect class="ar-hit" x="${OX + j * SP}" y="${OY + i * SP}" width="${SP}" height="${SP}"/><circle class="ar-dot${sel === id ? ' sel' : ''}" cx="${G.x(j)}" cy="${G.y(i)}" r="${SP * 0.42}" style="fill:${esc(fill(s, i, j))}"/></g>`;
      }
      // the split: a dashed line between two columns, braces with each part's fact under the array
      const sx = OX + (on(s) ? s.split : s.c) * SP;
      if (on(s)) {
        g += `<line class="ar-split" x1="${sx}" y1="${OY - 18}" x2="${sx}" y2="${OY + s.r * SP + 18}"/>`;
        const by = OY + s.r * SP + 28, F = facts(s);
        if (G.fr) F.forEach((f, i) => {
          const y = OY + s.r * SP / 2 + (i ? 28 : -28), sh = ctx.shown(f.k), x0 = G.fx + 34;
          g += `<circle cx="${G.fx + 12}" cy="${y}" r="12" style="fill:${i ? YEL : RED}" stroke="var(--grid-edge)" stroke-width="2"/>` +
            T(x0 + f.tw / 2, y + 1, f.txt, 28, 't-ink') + `<g data-q="${f.k}"><rect class="${sh ? 'abox' : 'qbox'}" x="${x0 + f.tw}" y="${y - 20}" width="${f.bw}" height="40" rx="10"/>${T(x0 + f.tw + f.bw / 2, y + 2, sh ? f.val : '?', 28, sh ? 'atxt' : 'qtxt')}</g>`;
        });
        else [[OX + 6, sx - 6, F[0]], [sx + 6, OX + s.c * SP - 6, F[1]]].forEach(([a, b, f], i) => {
          const m = (a + b) / 2, sh = ctx.shown(f.k), { txt, val, tw, bw } = f;
          // a part with no columns (split at 0 or at the end) has no brace, only its fact
          if (b - a > 30) g += `<path class="ar-brace" d="M${a} ${by} Q${a} ${by + 12} ${a + 12} ${by + 12} L${m - 10} ${by + 12} L${m} ${by + 22} L${m + 10} ${by + 12} L${b - 12} ${by + 12} Q${b} ${by + 12} ${b} ${by}"/>`;
          // side by side under the braces, else one line each, centered under the array, a dot of the part's color first
          const x0 = G.side ? m - (tw + bw) / 2 : OX + s.c * SP / 2 - (34 + tw + bw) / 2 + 34, y = G.side ? by + 46 : by + 50 + i * 52;
          if (!G.side) g += `<circle cx="${x0 - 22}" cy="${y}" r="12" style="fill:${i ? YEL : RED}" stroke="var(--grid-edge)" stroke-width="2"/>`;
          g += T(x0 + tw / 2, y, txt, 28, 't-ink') + `<g data-q="${f.k}"><rect class="${sh ? 'abox' : 'qbox'}" x="${x0 + tw}" y="${y - 20}" width="${bw}" height="40" rx="10"/>${T(x0 + tw + bw / 2, y + 1, sh ? val : '?', 28, sh ? 'atxt' : 'qtxt')}</g>`;
        });
      } else g += `<line class="ar-gripline" x1="${sx}" y1="${OY - 4}" x2="${sx}" y2="${OY + s.r * SP}"/>`;
      g += `<g data-grip="1"><rect class="ar-grip" x="${sx - 34}" y="${G.gy - 22}" width="68" height="44" rx="22"/>` +
        `<path class="ar-grip-t" d="M${sx - 20} ${G.gy} l10 -8 v16 z M${sx + 20} ${G.gy} l-10 -8 v16 z"/></g>`;
      v.box.innerHTML = `<svg viewBox="0 ${G.y0 - 4} ${G.W} ${G.H + 8}" xmlns="${NS}" role="img" aria-label="Array: ${s.r} rows of ${s.c}">${g}</svg>`;
      size(ctx, G.W, G.H + 8);
    },
    parts: '[data-d]', partLabel: (ctx, el) => { const [i, j] = el.dataset.d.split('_').map(Number); return `Dot in row ${i + 1}, column ${j + 1}`; },
    part: (ctx, el) => { const d = el.closest && el.closest('.wyt [data-d]'); return d ? 'd' + d.dataset.d : null; },
    getCol: (ctx, id) => ctx.s.col[id.slice(1)] || null,
    setCol: (ctx, id, c) => { const s = ctx.s, [i, j] = id.slice(1).split('_').map(Number); if (i >= s.r || j >= s.c) return; if (c) s.col[did(i, j)] = c; else delete s.col[did(i, j)]; },
    colourSet(s, ids, x) { ids.forEach(id => { if (x) s.col[id] = x; else delete s.col[id]; }); },
    rowIds: (s, i) => Array.from({ length: s.c }, (_, j) => did(i, j)),
    partIds(s, right) { const out = []; for (let i = 0; i < s.r; i++) for (let j = right ? s.split : 0; j < (right ? s.c : s.split); j++) out.push(did(i, j)); return out; },
    colIds: (s, j) => Array.from({ length: s.r }, (_, i) => did(i, j)),
    same(s, ids) { const cs = ids.map(id => s.col[id] || null); return cs.every(x => x && x === cs[0]) ? cs[0] : null; },
    // a tap acts at once (no pop-up): a "?" shows (or hides); a dot splits the array after its column (by the split: joins)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const q = el.closest && el.closest('[data-q]'); if (q) { const k = q.dataset.q, on = ctx.shown(k); ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; }); return; }
      const d = el.closest && el.closest('[data-d]'); if (!d) return;
      const j = +d.dataset.d.split('_')[1];
      if (on(s) && s.split === j + 1) return ctx.act(() => { s.split = 0; s.cut = false; });
      if (j + 1 >= s.c) return ctx.toast('A split needs a column on each side: tap a dot further left, or drag the handle');
      ctx.act(() => { s.split = j + 1; s.cut = true; }); ctx.toast(`${s.r} × ${s.c} = ${s.r} × ${s.split} + ${s.r} × ${s.c - s.split}`);
    },
    mount(ctx) {
      const { v } = ctx;
      let g = null;
      v.box.addEventListener('pointerdown', e => {
        if (e.button || !ctx.svg()) return; const d = e.target.closest('[data-d]'), grip = e.target.closest('[data-grip]');
        g = { x: e.clientX, y: e.clientY, el: e.target, mode: null, grip: !!grip, d: d ? d.dataset.d.split('_').map(Number) : null, rows: new Set() };
        v.box.setPointerCapture(e.pointerId);
      });
      v.box.addEventListener('pointermove', e => {
        if (!g) return; const s = ctx.s;
        if (!g.mode) {
          if (Math.hypot(e.clientX - g.x, e.clientY - g.y) < 12) return;
          if (g.grip) g.mode = 'split'; else if (g.d) { g.mode = 'paint'; g.val = s.col[did(g.d[0], 0)] === PAINT && this.same(s, this.rowIds(s, g.d[0])) === PAINT ? null : PAINT; } else { g.mode = 'none'; return; }
          TK.closePops(); ctx.save();
        }
        const p = svgPt(ctx.svg(), e);
        if (g.mode === 'split') { const k = clamp(Math.round((p[0] - OX) / SP), 0, s.c), off = p[0] > OX + s.c * SP + SP * 0.75; s.cut = !off; s.split = off ? 0 : k; ctx.draw(); }
        else if (g.mode === 'paint') {
          const i = clamp(Math.floor((p[1] - OY) / SP), 0, s.r - 1);
          const lo = Math.min(i, g.d[0]), hi = Math.max(i, g.d[0]);
          for (let k = lo; k <= hi; k++) if (!g.rows.has(k)) { g.rows.add(k); this.colourSet(s, this.rowIds(s, k), g.val); }
          ctx.draw();
        }
      });
      const end = e => {
        if (!g) return; const G0 = g; g = null;
        if (!G0.mode && e.type === 'pointerup') return this.tap(ctx, G0.el, pt(e));
        if (G0.mode === 'split' && on(ctx.s)) ctx.toast(`${ctx.s.r} × ${ctx.s.c} = ${ctx.s.r} × ${ctx.s.split} + ${ctx.s.r} × ${ctx.s.c - ctx.s.split}`);
        if (G0.mode === 'paint' && G0.rows.size) ctx.toast(`${G0.rows.size} row${G0.rows.size === 1 ? '' : 's'} of ${ctx.s.c}`);
      };
      v.box.addEventListener('pointerup', end); v.box.addEventListener('pointercancel', () => { g = null; });
    },
    dotC: (ctx, i, j) => { const G = geo(ctx.s); return P2S(ctx, G.x(Math.min(j, ctx.s.c - 1)), G.y(Math.min(i, ctx.s.r - 1))); },
    gripC: ctx => P2S(ctx, OX + (on(ctx.s) ? ctx.s.split : ctx.s.c) * SP, geo(ctx.s).gy),
    help: [
      { demo: 'step', say: 'Use Rows and Columns − and + to change the array.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="r"][data-cd="1"]')] }) },
      { demo: 'drag', say: 'Drag the handle along the top to split the array: 5 × 7 = 5 × 5 + 5 × 2.', show: ctx => { const a = def.gripC(ctx), s = ctx.s; return { pts: [a, P2S(ctx, OX + Math.max(1, Math.ceil(s.c / 2)) * SP + SP * 0.4, geo(s).gy), P2S(ctx, OX + Math.max(1, Math.ceil(s.c / 2)) * SP, geo(s).gy)] }; } },
      { demo: 'paint', say: 'Drag down across the rows to color them. Count the rows.', show: ctx => ({ pts: [def.dotC(ctx, 0, 0), def.dotC(ctx, 1, 0), def.dotC(ctx, ctx.s.r - 1, 0)] }) },
      { demo: 'tap', say: 'Tap a dot to split the array after its column. Tap it again to join.', show: ctx => ({ tap: true, pts: [def.dotC(ctx, 1, 1)] }) },
      { demo: 'field', say: 'Tap a ? to see it.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="t"]') || elC(ctx, '.wy-f [data-k="r"]')] }) },
    ],
    tips: ['Split after 5 (or 10): 6 × 7 = 6 × 5 + 6 × 2 is the distributive law, seen.',
      'Turn around (in the gear) swaps rows and columns: 3 × 4 and 4 × 3 have the same total.',
      'Color every other row to count in steps of the row length (4, 8, 12 …).',
      'Keep the total "?" hidden and ask for the fact first; 👁 shows every value at once.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, G.x(0) - SP / 2, G.y(0) - SP / 2, SP, SP); }, say: 'Tap a dot to split the array there.', side: 'right' },
      { at: ctx => { const x = OX + (on(ctx.s) ? ctx.s.split : ctx.s.c) * SP; return R2S(ctx, x - 34, geo(ctx.s).gy - 22, 68, 44); }, say: 'Drag this handle to split the array in two.', side: 'below' },
      HELPBTN],
    geo, SP, OX, OY,
  };
  void int;
  TK.define(def);
})();
