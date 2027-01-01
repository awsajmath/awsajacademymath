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
.wyt:has(svg[data-try]) .wy-note { display: none !important; }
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
  ARR.twin = el => { if (el.closest && el.closest('#stage')) return null; const k = x => { const c = x.cloneNode(true); c.querySelectorAll('.answer, .a, .num, .badge, .stars, svg, .jbox, .sbox, .ms-n, .ms-ck, .ms-key, .wk').forEach(y => y.remove()); return c.textContent.replace(/[^a-z0-9×÷+−=/?]/gi, '').toLowerCase(); }, t = k(el); return t.length > 8 && [...document.querySelectorAll('#stage .ylist > li, #stage .wcell, #stage .acell, #stage .ccell, #stage .ecell')].find(x => { const u = k(x); return u === t || u.length > 12 && (t.startsWith(u) || u.startsWith(t)) && Math.abs(t.length - u.length) < 12; }) || null; };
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
    c.querySelectorAll('.bar, .wtag, .st, .answer, .a, .badge, .num, .stars, .ms-n, .ms-ck, .ms-key, .wk').forEach(x => x.remove());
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
    w = Math.max(D.nar ? 120 : 240, w || 640); h = Math.max(D.low ? 70 : 150, h || 300);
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
    const hue = (i, j) => D.on ? (D.on[ax ? j : i] ? 'o' : 'p') : lit != null && (ax ? j : i) >= lit ? 'p' : D.col === 'row' ? (i % 2 ? 'g' : 'o') : D.col === 'colm' ? (j % 2 ? 'g' : 'o') : D.col === 'split' ? ((sp ? j >= sp : i >= sr) ? 'g' : 'o') : 'o';
    let g = '', n = 0; const crossed = D.x ? R * C - D.x : Infinity;
    if (tiles && !D.nob) g += `<g data-m="edge" pointer-events="none">${(sp ? [[0, sp], [sp, C]] : [[0, C]]).map(([a, b]) => (sr ? [[0, sr], [sr, R]] : [[0, R]]).map(([p, q]) => `<rect x="${e1(cx(a) - cell / 2 - 2)}" y="${e1(cy(p) - cell / 2 - 2)}" width="${e1((b - a) * cell + 4)}" height="${e1((q - p) * cell + 4)}" fill="none" stroke="#1d2733" stroke-width="4"/>`).join('')).join('')}</g>`;
    if (mp) g += `<rect data-m="mat" x="${e1(x0 - mp)}" y="${e1(y0 - mp)}" width="${e1(aw + 2 * mp)}" height="${e1(ah + 2 * mp)}" rx="16" fill="#f7f5f1" stroke="#e5ded1" stroke-width="2" pointer-events="none"/>`;
    if (D.trk) for (let i = 0; i < Math.min(R, show); i++) g += `<rect data-m="trk${i}" x="${e1(x0 - 4)}" y="${e1(cy(i) - cell * 0.47)}" width="${e1(aw + 8)}" height="${e1(cell * 0.94)}" rx="${e1(cell * 0.47)}" fill="#fbf8f2" stroke="#b9afa2" stroke-width="2.5"/>`;
    for (let i = 0; i < R; i++) {
      if (i >= show && !D.ghost) continue;
      g += `<g data-r="${i}">`;
      const seg = [0, 1].map(() => []);
      for (let j = 0; j < C; j++) { n = i * C + j; if (j >= (D.gs ? D.gs[i] : fil) && !D.ghost) continue; seg[sp && j >= sp ? 1 : 0].push(dotAt(cx(j), cy(i), r, i >= show || j >= fil ? '-' : hue(i, j), tiles, i + '_' + j) + (D.dt && cell > 20 ? `<text data-m="dt" x="${e1(cx(j))}" y="${e1(cy(i) + 1)}" text-anchor="middle" dominant-baseline="central" font-size="${e1(Math.min(24, cell * 0.72 / (0.6 * D.dt.length)))}" font-weight="800" fill="#fff" pointer-events="none">${esc(D.dt)}</text>` : '') + (n >= crossed ? `<path data-m="x${n - crossed}" d="M${e1(cx(j) - r * 0.8)} ${e1(cy(i) - r * 0.8)} L${e1(cx(j) + r * 0.8)} ${e1(cy(i) + r * 0.8)} M${e1(cx(j) + r * 0.8)} ${e1(cy(i) - r * 0.8)} L${e1(cx(j) - r * 0.8)} ${e1(cy(i) + r * 0.8)}" fill="none" stroke="#1d2733" stroke-width="${e1(Math.max(2.5, cell * 0.09))}" stroke-linecap="round"/>` : '')); }
      g += `<g data-part="0">${seg[0].join('')}</g>` + (sp ? `<g data-part="1">${seg[1].join('')}</g>` : '') + '</g>';
    }
    const yb = y0 + ah + mp + ((exR || addR) ? 10 : 0);
    const exF = Math.min(fs, Math.max(17, cell * 0.8)), exX = D.ex && D.exl ? Math.max(4, Math.min(x0, w - 6 - chipW(D.exl, exF, 'n') - 12 - D.ex * cell)) : x0;
    if (D.ex) { for (let j = 0; j < D.ex; j++) g += `<g data-m="ex${j}">${dotAt(exX + (j + 0.5) * cell, yb + cell / 2, r, 'x', tiles, 'e' + j)}</g>`; }
    if (D.add) for (let k = 0; k < D.add; k++) g += `<g data-m="ad${k}">${dotAt(cx(k % C), yb + (Math.floor(k / C) + 0.5) * cell, r, 'g', tiles, 'a' + k)}</g>`;
    if (D.ex && D.exl) g += chip('exl', exX + D.ex * cell + 12, yb + cell / 2, D.exl, exF, 'n', { a: 'start' });
    // the labels: a bracket along the side they count
    if (D.rl) { const bx = x0 - 13 - mp, a = y0 + 2, b = y0 + ah - 2; g += (D.nobr ? '' : `<path data-m="rb" d="M${e1(bx + 6)} ${e1(a)} H${e1(bx)} V${e1(b)} H${e1(bx + 6)}" fill="none" stroke="#6B6158" stroke-width="3"/>`) + chip('rl', bx - 8, (a + b) / 2, D.rl.t, fs, D.rl.k, { a: 'end' }); }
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
    return { svg: g, W: w, H: h, G: { x0, y0, aw, ah, cell, mp, gap, fs, at: i => ({ x: x0 - 4, y: cy(i) - cell / 2, w: aw + 8, h: cell }), col: j => ({ x: cx(j) - cell / 2, y: y0 - 4, w: cell, h: ah + 8 }) } };
  };
  // equal groups: R plates with C counters on each, the running total under each plate
  function plateScene(D, w, h) {
    const R = D.R, C = D.C, mp = 12, big = C > 20 || R > 20, fs = clamp(Math.min(w / 22, h / 9), 19, 32), tot = D.tot && D.tot.some(Boolean), n0 = R + (D.ex ? 1 : 0), capH = D.cap ? fs * 1.35 + 12 : 0, headH = D.head ? fs * 1.35 + 10 : 0;
    const under = tot || D.exl ? fs * 1.35 + 6 : 0, H = h - 12 - capH - headH - 2 * mp, gx = 14, cols = Math.max(1, Math.ceil(Math.sqrt(C))), rows = Math.max(1, Math.ceil(C / cols)); let best = null;
    for (let c = 1; c <= n0; c++) { const q = Math.ceil(n0 / c), d = Math.min((w - 12 - 2 * mp - (c - 1) * gx) / c, (H - (q - 1) * 8) / q - under, 210); if (d > 8 && (!best || d > best.d + 0.5)) best = { c, q, d }; }
    if (!best) best = { c: n0, q: 1, d: 12 };
    const { c, q, d } = best, pw = Math.max(d, tot ? Math.min((w - 12 - 2 * mp - (c - 1) * gx) / c, chipW(String(R * C), fs, 'a')) : 0), ds = Math.min((d - 18) / (Math.hypot(cols - 1, rows - 1) + 0.95), d * 0.42, 54), allH = q * (d + under) + (q - 1) * 8, y0 = 6 + headH + mp + Math.max(0, (H - allH) / 2), mw = Math.min(c, n0) * (pw + gx) - gx + 2 * mp;
    // the soft mat the plates sit on, with room around them (as on the array: Tim, 22 Dec)
    let g = `<rect data-m="mat" x="${e1(w / 2 - mw / 2)}" y="${e1(y0 - mp)}" width="${e1(mw)}" height="${e1(allH + 2 * mp - (under ? 4 : 0))}" rx="22" fill="#f7f5f1" stroke="#e5ded1" stroke-width="2" pointer-events="none"/>` + (D.head ? chip('head', w / 2, y0 - mp - 6 - fs * 0.67, D.head.t, fs, D.head.k) : ''); const show = D.show == null ? R : D.show, fil = D.fill == null ? C : D.fill, PL = [];
    for (let i = 0; i < n0; i++) {
      const ln = Math.floor(i / c), inL = Math.min(c, n0 - ln * c), x = w / 2 + (i % c - (inL - 1) / 2) * (pw + gx), y = y0 + ln * (d + under + 8) + d / 2, ex = i >= R;
      if (!ex) PL[i] = { x: x - d / 2, y: y - d / 2, w: d, h: d, rd: 1 };
      if (!ex && i >= show && !D.trk) continue;
      const hu = D.dc && !ex ? D.dc : ex ? 'x' : D.on ? (D.on[i] ? 'o' : 'p') : D.lit != null && i >= D.lit ? 'p' : D.col === 'row' ? (i % 2 ? 'g' : 'o') : 'o', nn = ex ? D.ex : i < show ? (D.gs ? D.gs[i] : Math.min(C, fil)) : 0, sc = Math.max(1, Math.ceil(Math.sqrt(nn))), sr = Math.ceil(nn / sc);
      if (!ex) g += `<g data-m="trk${i}" pointer-events="none"><circle cx="${e1(x)}" cy="${e1(y)}" r="${e1(d / 2 - 2)}" fill="#fff" stroke="${D.dc ? '#7d8aa0' : hu === 'g' ? '#1e8a4c' : hu === 'p' ? '#b9afa2' : '#e07a1f'}" stroke-width="4"/><circle cx="${e1(x)}" cy="${e1(y)}" r="${e1(Math.max(1, d / 2 - 9))}" fill="none" stroke="#e5ded1" stroke-width="2"/></g>`;
      g += `<g data-${ex ? 'm="exg"' : `r="${i}"`}><g data-part="0">`;
      const tx = D.txt ? D.txt : big ? n0f(nn) : null;
      if (tx && !ex) g += nn ? chip('bn' + i, x, y, tx, Math.min(fs * 1.5, (d - 22) / (twd(tx, 1) + 0.1)), 't') : '';
      else for (let k = 0; k < nn; k++) { const kr = Math.floor(k / sc), inr = Math.min(sc, nn - kr * sc); g += (ex ? `<g data-m="ex${k}">` : '') + dotAt(x + (k % sc - (inr - 1) / 2) * ds, y + (kr - (sr - 1) / 2) * ds, ds * 0.42, hu, false, i + '_' + k) + (ex ? '</g>' : ''); }
      g += '</g></g>';
      const ty = y + d / 2 + 4 + fs * 0.67; if (ex && D.exl) g += chip('exl', x, ty, D.exl, Math.min(fs, 20), 't');
      const t = !ex && D.tot && D.tot[i]; if (t) g += chip('tot' + i, x, ty, t.t, Math.min(fs, (pw + gx - 6) / (twd(t.t, 1) + 0.7)), t.k);
    }
    if (D.cap) g += chip('cap', w / 2, h - 6 - fs * 0.67, D.cap.t, fs, D.cap.k);
    return { svg: g, W: w, H: h, G: { fs, plate: 1, at: i => PL[i] } };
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
    const fs = clamp(Math.min(w / 22, h / 9), 19, 32), U = Math.ceil(D.an / D.ad), top = fs * 1.35 + 20, capH = D.cap ? fs * 1.35 + 12 : 0, bt = D.names ? D.names[1] : `${D.bn}/${D.bd}`, L = chipW(bt, fs, 'g') + 28;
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
    const by = y0 - 10, bx = x0 - 12, aw = D.an * cw, bh = D.bn * ch, an = D.names ? D.names[0] : D.an > D.ad ? `${Math.floor(D.an / D.ad)}${D.an % D.ad ? ` ${D.an % D.ad}/${D.ad}` : ''}` : `${D.an}/${D.ad}`;
    g += `<path data-m="lab" d="M${e1(x0 + 2)} ${e1(by + 5)} V${e1(by)} H${e1(x0 + aw - 2)} V${e1(by + 5)}" fill="none" stroke="#e07a1f" stroke-width="4"/>` + chip('la', x0 + aw / 2, by - 7 - fs * 0.67, an, fs, 'o');
    if (st >= 2) g += `<path data-m="lbb" d="M${e1(bx + 5)} ${e1(y0 + 2)} H${e1(bx)} V${e1(y0 + bh - 2)} H${e1(bx + 5)}" fill="none" stroke="#1e8a4c" stroke-width="4"/>` + chip('lb', bx - 8, y0 + bh / 2, bt, fs, 'g', { a: 'end' });
    if (D.cap) g += chip('cap', w / 2, y0 + sq + 10 + fs * 0.67, D.cap.t, fs, D.cap.k);
    return { svg: g, W: w, H: h };
  }
  // factor pairs: the pairs found so far in a column, and the last one as rows of dots
  function pairScene(D, w, h) {
    const n = Math.max(D.slots || 1, D.list.length), f = clamp(Math.min(w / 21, (h - 12) / (n * 1.6)), 15, 32), cw = Math.max(...D.list.map(x => chipW(x.t, f, x.k)), chipW('10 × 10', f, 'n')), lx = Math.min(w * 0.3, cw + 30), y0 = h / 2 - (n - 1) * f * 0.8;
    const sub = ARR.scene({ look: 'dots', R: D.R, C: D.C, col: 'row', ex: D.ex, exl: D.exl, nar: 1 }, w - lx - 12, h);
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
    if (ctx.tr && ctx.s.T && ctx.s.T.m) return ARR.hand(ctx, label);
    const D = ctx.s.D || (ctx.tr && ctx.dplan && ctx.dplan.steps.D0); if (!D || ctx.mode !== 'show') return false;
    const rm = ctx.room(), S = ARR.scene(D, rm.w, rm.h - 4);
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${e1(S.W)} ${e1(S.H)}" xmlns="${NS}" role="img" aria-label="${esc(label || 'Show me picture')}" data-scene="1">${S.svg}</svg>`;
    size(ctx, S.W, S.H); return true;
  };
  ARR.words1 = ctx => [...(ctx.svg() ? ctx.svg().querySelectorAll('text') : [])].map(t => t.textContent);
  /* ---------------------------------------------------------------- Try it: the student makes the picture (tk.js step.try, move).
     The step's D is drawn with one thing to touch (blue dashes). S.T is what the student has done:
       rows   tap + to add a row (or a plate) of C; to: how many rows the words give, or of: use this many counters in all
       deal   one to each: tap a row (or plate) to put 1 in; more than 15 counters: tap the counters, 1 goes to each
       color  tap the parts to color them; to: how many
       cut    drag the cut (or tap) between two columns (rows); to: where
       look   a box on the card; the picture is D as it is, ring: the row it asks about
     The arrow takes the last one back. ARR.try.rows(D, ask, o) and so on give the step's try. */
  const bare = D => { const c = Object.assign({}, D), y = t => t && t.k === 'y' ? t : null; if (D.look === 'poly' && D.S) return Object.assign({}, D, { S: D.S.map(q => Object.assign({}, q, { el: (q.el || []).map(y), hh: null, tot: null, cap: y(q.cap), part: null })) }); if (D.look && !['dots', 'tiles', 'plates'].includes(D.look)) return D; ['rl', 'cl', 'cap', 'head'].forEach(k => { if (c[k]) c[k] = y(c[k]); }); c.tot = null; c.parts = null; if (!D.on) c.lit = null; return c; };
  const TAP = { fill: 'rgba(24,87,184,.12)', st: '#1857b8' };
  const zone = (id, b, txt, o) => { o = o || {}; const hw = Math.max(48, b.w), hh = Math.max(48, b.h), x = b.x + b.w / 2, y = b.y + b.h / 2;
    const far = txt && b.h < 40 && !b.rd, fx = b.x + b.w + 30;      // a thin row: the + stands beside it, big
    return `<g data-hand="${id}" role="button" tabindex="0" aria-label="${esc(o.label || txt || 'Tap')}" style="cursor:pointer;outline:none;touch-action:manipulation">` +
      `<rect x="${e1(x - hw / 2)}" y="${e1(o.low ? b.y : y - hh / 2)}" width="${e1(hw)}" height="${e1(hh)}" fill="transparent"/>` +
      `<rect x="${e1(b.x + 1.5)}" y="${e1(b.y + 1.5)}" width="${e1(b.w - 3)}" height="${e1(b.h - 3)}" rx="${e1(b.rd ? b.w / 2 : Math.min(14, b.h / 2))}" fill="${o.clear ? 'transparent' : TAP.fill}" stroke="${TAP.st}" stroke-width="3" stroke-dasharray="9 6"/>` +
      (far ? `<rect x="${e1(b.x)}" y="${e1(y - 24)}" width="${e1(b.w + 54)}" height="48" fill="transparent"/><circle cx="${e1(fx)}" cy="${e1(y)}" r="22" fill="#e3eefc" stroke="${TAP.st}" stroke-width="3" stroke-dasharray="7 5"/><text x="${e1(fx)}" y="${e1(y + 1)}" text-anchor="middle" dominant-baseline="central" font-size="36" font-weight="800" fill="${TAP.st}" pointer-events="none">+</text>` : txt ? `<text x="${e1(x)}" y="${e1(y + 1)}" text-anchor="middle" dominant-baseline="central" font-size="${e1(Math.min(o.f || 44, b.h * 0.95))}" font-weight="800" fill="${TAP.st}" pointer-events="none">${esc(txt)}</text>` : '') + '</g>'; };
  ARR.hand = (ctx, label) => {
    const S = ctx.s, T = S.T, D = Object.assign({}, S.D), rm = ctx.room(), W = rm.w, H = rm.h - 4, back = T.m === 'rows' && T.n > T.from || T.m === 'deal' && T.h.length;
    const thin = W < 430 && D.look !== 'plates', lf = thin ? 4 : 60; if (thin && T.m !== 'look') D.rl = null;      // an upright tablet: the card says how many rows, the picture has the whole width
    const side = T.m === 'rows' && !T.of ? 60 : 0, N = T.m === 'deal' ? T.N - T.h.length : T.of ? T.of - T.n * T.C : 0, pile = T.m === 'deal' || T.of, ph = pile ? clamp(H * 0.2, 50, 92) : 0; D.low = 1;
    if (T.m === 'rows') { D.show = T.n; D.trk = 0; D.ex = 0; D.exl = null; D.tot = null; D.cap = null; D.nobr = 1; D.R = T.max; if (D.rl && D.rl.k !== 'y') D.rl = null; if (D.head && D.head.k !== 'y') D.head = null; }
    if (T.m === 'deal') { const g = Array(T.R).fill(0); T.h.forEach(i => { g[i]++; }); T.g = g; D.gs = g; D.trk = 1; D.show = T.R; D.fill = null; D.C = Math.max(T.C + 1, ...g); D.cap = null; D.cl = null; D.ex = 0; D.exl = null; D.tot = null; D.nobr = 1; if (D.head && D.head.k !== 'y') D.head = null; }
    if (T.m === 'color') { D.on = T.on; D.lit = null; D.tot = null; if (D.cap && D.cap.k !== 'y') D.cap = null; }
    if (T.m === 'cut') { D.sp = T.ax === 'r' ? 0 : T.at; D.sr = T.ax === 'r' ? T.at : 0; D.col = 'split'; D.join = 1; D.parts = null; const p = T.ax === 'r' ? [[T.at, D.C], [D.R - T.at, D.C]] : [[D.R, T.at], [D.R, D.C - T.at]]; D.cap = { t: p.map(q => q.join(' × ')).join('  and  '), k: 'n' }; }
    const sl = side && lf, sc = ARR.scene(D, W - side - sl, H - ph), G = sc.G || {}; let g = `<g transform="translate(${sl} 0)">${sc.svg}`;
    if (T.m === 'rows' && T.n < T.max && !(T.of && N < T.C)) { const b = G.at(T.n); g += zone('add', b, '+', { low: 1, label: 'Add 1' }); }
    if (T.m === 'deal' && !T.all && N > 0) for (let i = 0; i < T.R; i++) g += zone('to' + i, G.at(i), '', { clear: 1, label: `Put 1 in number ${i + 1}` });
    if (T.m === 'color') for (let i = 0; i < T.on.length; i++) g += zone('on' + i, D.ax === 'c' ? G.col(i) : G.at(i), '', { clear: 1, label: `Part ${i + 1}` });
    if (T.m === 'look' && T.ring != null && G.at) { const b = D.ax === 'c' ? G.col(T.ring) : G.at(T.ring); g += `<rect x="${e1(b.x)}" y="${e1(b.y)}" width="${e1(b.w)}" height="${e1(b.h)}" rx="${e1(b.rd ? b.w / 2 : 14)}" fill="none" stroke="${TAP.st}" stroke-width="3.5" stroke-dasharray="9 6" pointer-events="none"/>`; }
    if (T.m === 'cut') { const v = T.ax !== 'r', p = (v ? G.x0 : G.y0) + T.at * G.cell; T.geo = [v ? G.x0 + sl : G.y0, G.cell];
      const a = v ? [p, G.y0 - G.mp - 2, p, G.y0 + G.ah + G.mp + 2] : [G.x0 - G.mp - 2, p, G.x0 + G.aw + G.mp + 2, p], hx = v ? p : a[2] + 4, hy = v ? G.y0 + G.ah / 2 : p;
      g += `<rect data-hand="cut" x="${e1(G.x0 - 20)}" y="${e1(G.y0 - 20)}" width="${e1(G.aw + 40)}" height="${e1(G.ah + 40)}" fill="transparent" style="cursor:pointer;touch-action:none"/><line x1="${e1(a[0])}" y1="${e1(a[1])}" x2="${e1(a[2])}" y2="${e1(a[3])}" stroke="${TAP.st}" stroke-width="5" stroke-dasharray="10 7" pointer-events="none"/>` +
        `<g data-hand="cut" style="cursor:${v ? 'ew' : 'ns'}-resize;touch-action:none"><circle cx="${e1(hx)}" cy="${e1(hy)}" r="26" fill="#e3eefc" stroke="${TAP.st}" stroke-width="3" stroke-dasharray="7 5"/><path d="${v ? `M${e1(hx - 6)} ${e1(hy - 8)} l-8 8 l8 8 M${e1(hx + 6)} ${e1(hy - 8)} l8 8 l-8 8` : `M${e1(hx - 8)} ${e1(hy - 6)} l8 -8 l8 8 M${e1(hx - 8)} ${e1(hy + 6)} l8 8 l8 -8`}" fill="none" stroke="${TAP.st}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>`; }
    g += '</g>';
    if (pile) {      // the counters that are not used yet
      const y = H - ph, fs = clamp(Math.min(W / 26, ph / 3), 18, 26), tx = `${n0f(N)} left`, tw = chipW(tx, fs, 'n'), bw = Math.min(W - 2 * 66, 720), bx = (W - bw) / 2, pw = bw - tw - 34, k0 = Math.min(T.N || T.of, 60);
      let cs = 0, per = 1; for (let q = 1; q <= 5; q++) { const p = Math.ceil(k0 / q), c = Math.min(pw / p, (ph - 18) / q, 32); if (c > cs) { cs = c; per = p; } }
      const all = T.m === 'deal' && T.all && N >= T.R;
      g += `<rect x="${e1(bx)}" y="${e1(y + 2)}" width="${e1(bw)}" height="${e1(ph - 4)}" rx="16" fill="#fff" stroke="#e5ded1" stroke-width="2"/>` + chip('left', bx + bw - tw / 2 - 12, y + ph / 2, tx, fs, 'n');
      const rows = Math.ceil(k0 / per), nn = Math.min(N, 60); for (let i = 0; i < nn; i++) g += dotAt(bx + 14 + (i % per + 0.5) * cs, y + ph / 2 + (Math.floor(i / per) - (rows - 1) / 2) * cs, cs * 0.4, D.dc || 'x', false, '');
      if (all) g += zone('all', { x: bx, y: y + 2, w: bw, h: ph - 4 }, '', { clear: 1, label: 'Put 1 in each' });
    }
    if (back) g += `<g data-hand="back" role="button" tabindex="0" aria-label="Take 1 back" style="cursor:pointer;outline:none;touch-action:manipulation"><circle cx="${e1(W - 32)}" cy="${e1(pile ? H - ph / 2 : 34)}" r="26" fill="#fff" stroke="${TAP.st}" stroke-width="2.5"/><g transform="translate(${e1(W - 46)} ${e1((pile ? H - ph / 2 : 34) - 14)}) scale(1.17)" fill="none" stroke="${TAP.st}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M9 14 4 9l5-5"/><path d="M4 9h10.5a5.5 5.5 0 0 1 0 11H11"/></g></g>`;
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${e1(W)} ${e1(H)}" xmlns="${NS}" role="group" aria-label="${esc(label || 'Your picture')}" data-scene="1" data-try="${T.m}">${g}</svg>`;
    size(ctx, W, H); const svg = ctx.svg();
    if (T.m === 'slide') {      // drag the cut part to the dashed place
      const a = svg.querySelector('[data-m^="pa"]'), bw = a && a.getBBox ? a.getBBox().width : 0; T.px = T.dx * bw / T.w;
      if (a) { const q = a.cloneNode(true); q.removeAttribute('data-m'); [q, ...q.querySelectorAll('*')].forEach(e => { if (e.tagName === 'g') return; e.setAttribute('fill', 'none'); e.setAttribute('stroke', TAP.st); e.setAttribute('stroke-width', 3.5); e.setAttribute('stroke-dasharray', '9 6'); }); a.before(q); a.parentNode.appendChild(a); const bb = q.getBBox(), hit = document.createElementNS(NS, 'rect'), P = Math.max(0, (52 - Math.min(bb.width, bb.height)) / 2); Object.entries({ x: bb.x - P, y: bb.y - P, width: bb.width + 2 * P, height: bb.height + 2 * P, fill: 'transparent' }).forEach(([k, v]) => hit.setAttribute(k, v)); a.appendChild(hit); a.querySelectorAll('path').forEach(e => { e.setAttribute('stroke', TAP.st); e.setAttribute('stroke-width', 4); e.setAttribute('stroke-dasharray', '9 6'); }); a.dataset.hand = 'slide'; a.style.cursor = 'grab'; a.style.touchAction = 'none'; a.setAttribute('transform', `translate(${e1((1 - T.x) * T.px)} 0)`); }
    }
    const go = id => { const f = () => { const t = ctx.s.T; if (id === 'add') t.n++; else if (id === 'back') { if (t.m === 'rows') t.n--; else t.h.splice(-(t.all ? t.R : 1)); } else if (id === 'all') for (let i = 0; i < t.R; i++) t.h.push(i); else if (/^to/.test(id)) t.h.push(+id.slice(2)); else if (/^on/.test(id)) t.on[+id.slice(2)] = !t.on[+id.slice(2)]; };
      ctx.act(f); const n = ctx.svg() && ctx.svg().querySelector(`[data-hand="${id}"]`); if (n) try { n.focus({ preventScroll: true }); } catch (e) { /* */ } };
    const id = e => { const h = e.target.closest && e.target.closest('[data-hand]'); return h ? h.dataset.hand : null; };
    ['pointerup', 'pointercancel', 'dblclick', 'touchstart'].forEach(k => svg.addEventListener(k, e => e.stopPropagation(), { passive: true }));
    svg.addEventListener('click', e => e.stopPropagation());      // a tap acts as the finger lands: the picture may be drawn again before it lifts
    svg.addEventListener('keydown', e => { const h = id(e); if (h && h !== 'cut' && h !== 'slide' && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); e.stopPropagation(); go(h); } });
    svg.addEventListener('pointerdown', e => { e.stopPropagation(); const h0 = id(e); if (!e.button && h0 && h0 !== 'cut' && h0 !== 'slide') { e.preventDefault(); return go(h0); } if (e.button || !/^(cut|slide)$/.test(id(e))) return; e.preventDefault(); ctx.save();
      if (id(e) === 'slide') { const x0 = svgPt(ctx.svg(), e)[0], f = ctx.s.T.x, go2 = ev => { const t = ctx.s.T, a = ctx.svg().querySelector('[data-hand="slide"]'); t.x = clamp(f - (svgPt(ctx.svg(), ev)[0] - x0) / t.px, 0, 1); if (a) a.setAttribute('transform', `translate(${e1((1 - t.x) * t.px)} 0)`); }, end = () => { removeEventListener('pointermove', go2, true); removeEventListener('pointerup', end, true); removeEventListener('pointercancel', end, true); const t = ctx.s.T; if (!t) return; if (t.x > 0.85) t.x = 1; if (ctx.tr) { ctx.tr.msg = ''; ctx.tr.bad = false; } ctx.draw(); }; addEventListener('pointermove', go2, true); addEventListener('pointerup', end, true); addEventListener('pointercancel', end, true); return; }
      const put = ev => { const t = ctx.s.T, n = t.ax === 'r' ? ctx.s.D.R : ctx.s.D.C, p = svgPt(ctx.svg(), ev), at = clamp(Math.round((p[t.ax === 'r' ? 1 : 0] - t.geo[0]) / t.geo[1]), 1, n - 1); if (at !== t.at) { t.at = at; ctx.draw(); } };
      const up = () => { if (ctx.tr) { ctx.tr.msg = ''; ctx.tr.bad = false; ctx.draw(); } removeEventListener('pointermove', put, true); removeEventListener('pointerup', up, true); removeEventListener('pointercancel', up, true); }; addEventListener('pointermove', put, true); addEventListener('pointerup', up, true); addEventListener('pointercancel', up, true); put(e); });
    return true;
  };
  // for the other tools' own moves (counting stick, number track, two lines): a tap on [data-hand], and the "take 1 back" arrow
  ARR.touch = (ctx, go) => {
    const svg = ctx.svg(); if (!svg) return; const id = e => { const h = e.target.closest && e.target.closest('[data-hand]'); return h ? h.dataset.hand : null; };
    ['pointerup', 'pointercancel', 'dblclick', 'touchstart', 'click'].forEach(k => svg.addEventListener(k, e => e.stopPropagation(), { passive: true }));
    svg.addEventListener('pointerdown', e => { e.stopPropagation(); const h = id(e); if (h && !e.button) { e.preventDefault(); go(h, e); } });
    svg.addEventListener('keydown', e => { const h = id(e); if (h && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); e.stopPropagation(); go(h, e); const n = ctx.svg() && ctx.svg().querySelector(`[data-hand="${h}"]`); if (n) try { n.focus({ preventScroll: true }); } catch (x) { /* */ } } });
  };
  // r: 26 px on the screen; k: svg units in 1 px
  ARR.backBtn = (x, y, k) => `<g data-hand="back" role="button" tabindex="0" aria-label="Take 1 back" style="cursor:pointer;outline:none;touch-action:manipulation" transform="translate(${e1(x)} ${e1(y)}) scale(${(k || 1).toFixed(3)})"><circle r="26" fill="#fff" stroke="${TAP.st}" stroke-width="2.5"/><g transform="translate(-14 -14) scale(1.17)" fill="none" stroke="${TAP.st}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M8 5 L4 9 L8 13"/><path d="M4 9 H14 a5 5 0 0 1 0 10 H9"/></g></g>`;
  const NM = D => D.nm ? [D.nm, D.nm + 's'] : D.look === 'plates' ? ['group', 'groups'] : ['row', 'rows'], cntW = (n, w) => `${n} ${n === 1 ? w[0] : w[1]}`;
  ARR.try = {
    // to: the rows the words give; of: counters in all (make rows until they are used)
    rows: (D, ask, o) => { o = o || {}; const w = NM(D), R = D.R, C = D.C; if (R < 2 || R > 12 || (o.from || 0) >= R) return undefined;
      return { move: true, ask, start: S => { S.D = D; S.T = { m: 'rows', n: o.from || 0, from: o.from || 0, C, max: R + 1, of: o.of || 0 }; },
        check: S => { const n = S.T.n; if (n === R) return true; if (!n) return 'Tap the + first.'; if (o.of) return `${n0f(o.of - n * C)} are left. Can you make 1 more ${w[0]}?`; return `You have ${cntW(n, w)}.${o.hint ? ' ' + o.hint : ''}`; } }; },
    deal: (D, ask, N, o) => { o = o || {}; const w = NM(D), R = D.R, all = N > 15 || innerWidth < 900 && D.look !== 'plates' && D.C > 5; if (R < 2 || R > 10 || D.C > 20 || N > 200) return undefined;
      return { once: !!o.once, move: true, ask: ask + (all ? ` Tap the counters: 1 goes ${w[0] === 'plate' ? 'on' : 'in'} each ${w[0]}.` : ` Tap a ${w[0]} to put 1 ${w[0] === 'plate' ? 'on it' : 'in'}.`), start: S => { S.D = D; S.T = { m: 'deal', N, R, C: D.C, h: Array.from({ length: (o.from || 0) * R }, (_, i) => i % R), all }; },
        check: S => { const T = S.T, g = Array(R).fill(0); T.h.forEach(i => { g[i]++; }); const l = N - T.h.length, eq = g.every(x => x === g[0]); if (o.once) return eq && g[0] === 1 ? true : !T.h.length ? (all ? 'Tap the counters.' : `Tap a ${w[0]}.`) : eq ? `Only 1 in each ${w[0]} for now.` : `Look at each ${w[0]}. Has every one got 1?`; if (eq && l < R) return true; if (!T.h.length) return all ? 'Tap the counters.' : `Tap a ${w[0]}.`; return eq || l >= R ? `${n0f(l)} are left. Put 1 more in each ${w[0]}.` : `The ${w[1]} are not equal. Look for the ${w[0]} with more.`; } }; },
    color: (D, ask, to) => { const n = D.ax === 'c' ? D.C : D.R; if (n > 12) return undefined; return { to, move: true, ask, start: S => { S.D = D; S.T = { m: 'color', on: Array(n).fill(false) }; }, check: S => { const k = S.T.on.filter(Boolean).length; return k === to ? true : k ? `You colored ${k} ${k === 1 ? 'part' : 'parts'}.` : 'Tap a part to color it.'; } }; },
    cut: (D, ask, to, ax) => { const n = ax === 'r' ? D.R : D.C, w = ax === 'r' ? ['row', 'rows'] : ['column', 'columns']; if (n < 3) return undefined; return { to, move: true, ask: ask + ' Drag the blue line.', start: S => { S.D = D; S.T = { m: 'cut', ax, at: to === 1 ? n - 1 : to === n - 1 && n > 3 ? 2 : 1 }; }, check: S => S.T.at === to || S.T.at === n - to ? (S.T.at === to ? true : `Put the ${to} first.`) : `Your parts are ${S.T.at} and ${n - S.T.at} ${w[1]}.` }; },
    // the cut part D.part moves by dx (w: how wide it is) to its place in D
    slide: (D, ask, dx, w) => ({ move: true, ask, start: S => { S.D = D; S.T = { m: 'slide', dx, w, x: 0 }; }, check: S => S.T.x > 0.9 ? true : 'Drag the green part to the dashed place.' }),
    // a box on the card with its own picture
    box: (D, ask, o) => { o = o || {}; return { move: true, ask, hint: o.hint, start: S => { S.D = D; S.T = { m: 'look', ring: o.ring }; } }; },
  };
  // "Count in 3s: 3, 6, [9], ?": the last ones before the end are the student's; the end is the next step
  const countTry = (say, D, R, C) => { if (R < 3) return undefined; const n = R > 4 ? 2 : 1, a = R - 1 - n; return ARR.try.box(Object.assign({}, D, { tot: D.tot.map((t, i) => i >= a ? { t: '?', k: 'q' } : t) }), `${say} ${Array.from({ length: R }, (_, i) => i === R - 1 ? '…' : i >= a ? `[[${n0f((i + 1) * C)}]]` : n0f((i + 1) * C)).join(', ')}`, { ring: a, hint: `Start at ${n0f(a * C)}. Count ${n0f(C)} more.` }); };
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
  ARR.steps = L => { const out = L.map(x => ({ say: x.say, D: x.D, run: S => { S.D = x.D; if (x.run) x.run(S); }, anim: x.mv ? c => ARR.anim(c, x.mv) : null, try: x.try })); if (L[0] && L[0].D) out.D0 = bare(L[0].D); return out; };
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
    let { R, C } = G; const T = R * C, L = [], add = (say, D, mv, tr) => L.push({ say, D, mv, try: tr }), TY = ARR.try, tap = ` Tap + to add a ${W.one}.`;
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
        const w = q.op === '-' ? `${near(q.a, v) ? 'Take away' : 'Take it from'} ${Y(n0(other))}.` : q.op === '+' ? `Add ${Y(n0(other))}.` : q.op === '*' ? `Now multiply by ${Y(n0(other))}.` : `Now divide by ${Y(n0(other))}.`;
        if (end) { why = `First ${W.many}, then the next step.`; echo = `${B(n0(r))}, then ${B(n0(q.r))}.`; }
        add(`${w} ${sum}${end ? A(n0(q.r)) : n0(q.r)}.` + (end ? vEnd() + TK.EQ.end(P.length > 1 || G.pre.length ? `One sum at a time, in order.` : `${n0(r)} is only the first part of the problem.`, `First ${B(n0(r))}, then ${B(n0(q.r))}.`) : ''), D2, x.x ? [['draw', 'x'], ['in', 'cap']] : x.add ? [['pop', 'ad', { gap: 200 }], ['in', 'cap']] : [['in', 'cap']]);
        v = q.r;
      });
    };
    // the sums that come first (a pair of numbers in brackets, one side of a story)
    const before = () => (G.pre || []).forEach((q, i) => add(`${i ? 'Next' : 'First'}: ${n0(q.a)} ${SG[q.op]} ${n0(q.b)} = ${B(n0(q.r))}.`, base(Object.assign({ cap: { t: `${n0(q.a)} ${SG[q.op]} ${n0(q.b)} = ${n0(q.r)}`, k: 'y' }, show: plate ? R : R, lit: 0 }, {})), [['in', 'cap']]));
    // count the rows (or split) to get R × C; first: the words of the picture step; so: the end sum
    const product = (first, a, b, so) => {
      if (first) add(first, base(lab), [['rows']], R <= 10 && C <= 20 ? TY.rows(base(lab), (G.kind === 'mul' && !G.back && !G.pre.length || G.kind === 'rows' ? `Make ${Y(pl(R, W.one))} of ${Y(n0(C))}.` : first.replace(/^Double means/, 'Double: make').replace(/Build it back: /, '<br>Build it: ').replace(/ It makes a square\./, '').replace(/That is (\d)/, 'Make $1')) + tap) : undefined);
      const cnt = (C <= 5 || C === 10) && R <= 12 || R <= 3 && C <= 12, colc = !plate && !cnt && R <= 5 && C <= 12 && C > 5 && false;
      if (R === 1 || C === 1) {
        why = why || (R === 1 ? `1 ${W.one} of ${n0(C)} is ${n0(C)}.` : `1 in each ${W.one}: count the ${W.many}.`); echo = echo || `${B(n0(R))} times ${B(n0(C))} is ${B(n0(T))}.`;
        chainEnd(T, d => `${R === 1 ? `There is only 1 ${W.one}` : `Count the ${W.many}: ${n0(R)}`}.<br>${so(d)}`, d => base(Object.assign({}, lab, { col: 'row', tot: R > 12 || R === 1 ? null : tots(R, C, d ? 'a' : 'n') })), R > 12 || R === 1 ? [['light', 'dots']] : [['count']]);
      } else if (cnt || plate && R <= 12 && C <= 12) {
        add(R === 2 ? `Count in ${n0(C)}s: ${n0(C)}, …` : `Count in ${n0(C)}s: ${list(R, C, true)}`, base(Object.assign({}, lab, { col: 'row', tot: tots(R, C, 'q') })), [['count']], countTry(`Count in ${n0(C)}s:`, base(Object.assign({}, lab, { col: 'row', tot: tots(R, C, 'q') })), R, C));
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
        add(`Split the ${n0(N)} ${byR ? 'rows' : plate ? 'in each group' : 'columns'} into ${O(n0(s))} and ${GR(n0(t))}.`, base(Object.assign({}, lb, S, { col: 'split', parts: [F(0, 0, 'o'), F(1, 0, 'g')] })), [['split', '', { sr: s }], ['in', 'pt']], TY.cut(base(lb), `Split the ${n0(N)} ${byR ? 'rows' : plate ? 'in each group' : 'columns'} into ${O(n0(s))} and ${GR(n0(t))}.`, s, byR ? 'r' : 'c'));
        add(`${n0(p[0])} × ${n0(p[1])} = ${O(n0(x))}. ${n0(p[2])} × ${n0(p[3])} = ${GR(n0(y))}.`, base(Object.assign({}, lb, S, { col: 'split', parts: [F(0, 1, 'o'), F(1, 1, 'g')] })), [['in', 'pt0'], ['wait', 500], ['in', 'pt1']], { ask: `${n0(p[0])} × ${n0(p[1])} = [[${n0(x)}]]. ${n0(p[2])} × ${n0(p[3])} = [[${n0(y)}]].`, hint: `Count the orange ${W.it}s. Then count the green ones.` });
        why = why || `${n0(s)} and ${n0(t)} make ${n0(N)}, so no ${W.it} is missed.`; echo = echo || `${B(n0(x))} and ${B(n0(y))} make ${B(n0(T))}.`;
        chainEnd(T, d => `Add the parts: ${O(n0(x))} + ${GR(n0(y))} = ${d ? A(n0(T)) : B(n0(T))}.<br>${so(d)}`, d => base(Object.assign({}, lb, S, { join: 1, col: 'split', cap: { t: `${n0(x)} + ${n0(y)} = ${n0(T)}`, k: d ? 'a' : 'n' } })), [['in', 'cap']]);
      }
      void colc;
    };
    const share = (N, rem, unk) => {              // N into R rows; unk: how the answer is said
      const q0 = plate ? { head: { t: `${n0(N)} in all`, k: 'y' } } : { rl: rl('y') };
      add(`Share ${Y(n0(N))} into ${Y(n0(R))} ${o.equal || 'equal'} ${W.many}.`, base(Object.assign({ trk: 1, fill: 0, show: R, cap: plate ? null : { t: `${n0(N)} to share`, k: 'y' } }, q0)), [['in', 'trk'], ['in', 'cap,head']]);
      add(`Put 1 in each ${W.one}. Do it again until ${rem ? `you can't fill every ${W.one}` : `all ${n0(N)} are used`}.`, base(Object.assign({ trk: 1, ex: rem || 0, exl: rem ? 'left over' : null }, q0, plate ? {} : { cl: { t: `? ${W.on}`, k: 'q' } })), [['deal'], ['pop', 'ex'], ['in', plate ? 'none' : 'cl,cb']], TY.deal(base(q0), rem ? `Share ${Y(n0(N))} equally until you can't fill every ${W.one}.` : `Share all ${Y(n0(N))} equally.`, N));
      return unk;
    };
    const group = (N, rem) => {
      const hd = plate ? { head: { t: `${n0(C)} in each group`, k: 'y' } } : { cl: cl('y') };
      add(`${Y(n0(N))} in all. Put ${Y(n0(C))} in each ${W.one}.`, base(Object.assign({ show: 1, cap: { t: `${n0(N)} in all`, k: 'y' } }, hd)), [['rows']]);
      add(`Make ${W.many} of ${n0(C)}. Count to ${n0(N - rem)}: ${R <= 10 ? list(R, C) : `${n0(C)}, ${n0(2 * C)}, … ${n0(T)}`}.${rem ? ` ${n0(rem)} left over.` : ''}`, base(Object.assign({ col: 'row', tot: R <= 12 ? tots(R, C, 'n') : null, ex: rem || 0, exl: rem ? 'left over' : null }, hd)), R <= 12 ? [['rows', '', { from: 1 }], ['count'], ['pop', 'ex'], ['in', 'exl']] : [['rows', '', { from: 1 }], ['pop', 'ex']], TY.rows(base(hd), `Make ${W.many} of ${Y(n0(C))} until ${rem ? 'you can\'t make 1 more' : `all ${Y(n0(N))} are used`}.${tap}`, { from: 1, of: N }));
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
          add(`The whole has ${d} parts. Draw all ${d}, with ${O(n0(q))} in each.`, D({ col: r ? 'row' : 'colm', trk: r && !plate ? 1 : 0, tot: tots(d, q, 'q') }), [['rows'], ['count', '', { ax }]], r ? TY.rows(D({ col: 'row' }), `The whole has ${Y(d)} parts. Make all ${Y(d)}, with ${O(n0(q))} in each.${tap}`, { from: n }) : undefined);
          eq = d1 => `<b>${F} of</b> ${TK.EQ.a(n0(T), d1)}<span class="eq-op">=</span>${TK.EQ.g(n0(pt))}`; why = `${d} equal parts of ${n0(q)} make the whole.`; echo = `${B(d)} parts of ${B(n0(q))} make ${B(n0(T))}.`;
          chainEnd(T, () => `${d} × ${n0(q)} = ${A(n0(T))}.<br>The whole is ${A(n0(T))}.`, () => D({ col: r ? 'row' : 'colm', tot: tots(d, q, 'a') }), [['count', '', { ax, from: d - 1 }]]); break;
        }
        if (G.pct) eq = d1 => `${TK.EQ.g(G.pct + '%')}<b>of</b> ${TK.EQ.g(n0(T))}<span class="eq-op">=</span>${TK.EQ.a(n0(n * q), d1)}`;
        const pc = G.pct ? `${Y(G.pct + '%')} is ${F}. ` : '';
        add(`${pc}${Y(n0(T))} in all. Make ${Y(d)} equal parts.`, D({ lit: 0, trk: r && !plate ? 1 : 0, cap: { t: `${n0(T)} in all`, k: 'y' }, rl: r && !plate ? { t: `${d} parts`, k: 'y' } : null, cl: !r ? { t: `${d} parts`, k: 'y' } : null }), [['rows'], ['in', 'rl,rb,cl,cb']], r && G.n === 1 ? TY.deal(D(plate ? { head: { t: `${d} equal parts`, k: 'y' } } : { rl: { t: `${d} parts`, k: 'y' } }), `${pc}Share ${Y(n0(T))} into ${Y(d)} equal parts.`, T) : undefined);
        const lf = G.left, m = lf ? d - n : n, eq0 = G.pct && !lf ? eq : null; eq = eq0 ? eq0 : lf ? (d1 => `${TK.EQ.g(n0(T))}${TK.EQ.op('-')}<b>${F} of ${n0(T)}</b><span class="eq-op">=</span>${TK.EQ.a(n0(m * q), d1)}`) : (d1 => `<b>${F} of</b> ${TK.EQ.g(n0(T))}<span class="eq-op">=</span>${TK.EQ.a(n0(n * q), d1)}`);
        if (n === 1 && !lf) {
          add(`${FR2(1, d)} is 1 part. ${n0(T)} ÷ ${d}: count 1 ${axw}.`, D({ lit: 1, trk: r && !plate ? 1 : 0, tot: [{ t: f1, k: 'o' }] }), [['light', 'lit'], ['in', 'tot']], TY.color(D({}), `Color ${FR2(1, d)} of the ${W.it}s. Tap 1 part.`, 1));
          why = `${d} parts of ${n0(q)} make ${n0(T)}.`; echo = `One of ${B(d)} equal parts is ${B(n0(q))}.`;
          chainEnd(q, () => `1 part has ${A(n0(q))}.<br>So ${G.pct ? `${G.pct}%` : FR2(1, d)} of ${n0(T)} = ${A(n0(q))}.`, () => D({ lit: 1, trk: r && !plate ? 1 : 0, tot: [{ t: n0(q), k: 'a' }] }), [['count', '', { ax }]]); break;
        }
        add(`1 part: ${n0(T)} ÷ ${d} = ${O(n0(q))}.`, D({ lit: 1, trk: r && !plate ? 1 : 0, tot: [{ t: n0(q), k: 'o' }] }), [['light', 'lit'], ['in', 'tot']]);
        if (lf) add(`${n} of the ${d} parts are used. ${pl(m, 'part')} left.`, D({ lit: m, trk: r && !plate ? 1 : 0, cap: { t: `${pl(m, 'part')} left`, k: 'o' } }), [['light', 'lit'], ['in', 'cap']], TY.box(D({ col: '' }), `${n} of the ${d} parts are used. [[${m}]] ${m === 1 ? 'part' : 'parts'} left.`, { hint: `Start with ${d} parts. Take away ${n}.` }));
        else add(`${FR2(n, d)} is ${n} parts. Color ${n} parts.`, D({ lit: n, trk: r && !plate ? 1 : 0, cap: { t: `${n} parts`, k: 'o' } }), [['light', 'lit'], ['in', 'cap']], TY.color(D({}), `Color ${FR2(n, d)} of the ${W.it}s. Tap the parts.`, n));
        why = lf ? `${n}/${d} are used, so ${m}/${d} ${m === 1 ? 'is' : 'are'} left.` : `The bottom number makes ${d} parts. The top takes ${n}.`; echo = `${B(m)} ${m === 1 ? 'part' : 'parts'} of ${B(n0(q))} ${m === 1 ? 'is' : 'make'} ${B(n0(m * q))}.`;
        chainEnd(m * q, () => `${m} × ${n0(q)} = ${A(n0(m * q))}.<br>${lf ? `${A(n0(m * q))} left.` : `So ${G.pct ? `${G.pct}%` : FR2(n, d)} of ${n0(T)} = ${A(n0(m * q))}.`}`, () => D({ lit: m, trk: r && !plate ? 1 : 0, tot: tots(m, q, 'a') }), [['count', '', { ax }]]);
        break;
      }
      case 'factor': {
        const k = G.a, N = G.N, rem = G.rem, yes = !rem; if (G.by === 'r') [R, C] = [G.b, k]; if (R > 12) return null;
        add(`Can ${Y(n0(N))} make full rows of ${Y(n0(k))}?`, base({ show: 1, cl: cl('y'), cap: { t: `${n0(N)} in all`, k: 'y' } }), [['rows']]);
        add(`Count in ${n0(k)}s: ${list(R, k)}.${rem ? ` ${n0(rem)} left over.` : ''}`, base({ col: 'row', cl: cl('y'), tot: tots(R, k, 'n'), ex: rem, exl: rem ? `${n0(rem)} left over` : null }), [['rows', '', { from: 1 }], ['count'], ['pop', 'ex']], TY.rows(base({ cl: cl('y') }), `Make rows of ${Y(n0(k))} until you can't make 1 more.${tap}`, { from: 1, of: N }));
        eq = d1 => `<span style="display:inline-flex;align-items:center;gap:6px;white-space:nowrap;font-size:.74em">${TK.EQ.g(n0(k))}<b>a factor of</b>${TK.EQ.g(n0(N))}<b>?</b>${TK.EQ.a(G.verdict, d1)}</span>`; why = yes ? `${n0(R)} × ${n0(k)} = ${n0(N)}. None left over.` : `A factor leaves none left over.`; echo = `${B(n0(k))} is ${yes ? '' : 'not '}a factor of ${B(n0(N))}.`;
        add(`${yes ? `${n0(R)} full rows, none left over` : `The rows are not full`}.<br>${A(G.verdict)}: ${n0(k)} is ${yes ? '' : 'not '}a factor of ${n0(N)}.` + TK.EQ.end(why, echo), base({ col: 'row', cl: cl('y'), rl: rl(yes ? 'a' : 'n'), ex: rem, exl: rem ? `${n0(rem)} left over` : null }), [['in', 'rl,rb']]);
        break;
      }
      case 'turn': {
        if (R === C) return null;
        add(`${Y(pl(R, W.one))} of ${Y(n0(C))}.`, base(lab), [['rows']], R <= 10 && C <= 20 ? TY.rows(base(lab), `Make ${Y(pl(R, W.one))} of ${Y(n0(C))}.${tap}`) : undefined);
        if (R <= 12) { const Dt = base(Object.assign({}, lab, { col: 'row', tot: tots(R, C, 'q') })); add(`Count in ${n0(C)}s: ${R > 6 ? `${n0(C)}, ${n0(2 * C)}, … ?` : list(R, C, true)}`, Dt, [['count']], countTry(`Count in ${n0(C)}s:`, Dt, R, C)); }
        const r0 = R, c0 = C; [R, C] = [C, R];
        add(`Turn it: ${pl(R, W.one)} of ${n0(C)}. No ${W.it}s added, none taken away.`, base({ rl: rl('g'), cl: cl('g'), col: 'row' }), [['cols'], ['in', 'rl,rb,cl,cb']], { ask: `Turn it: the columns are now the ${W.many}.<br>[[${R}]] ${W.many} of [[${C}]].`, hint: `Look at the picture. Count the columns, then the ${W.it}s in 1 column.` });
        eq = d1 => `<span style="display:inline-flex;align-items:center;gap:6px;white-space:nowrap;font-size:.8em">${TK.EQ.g(n0(r0))}${TK.EQ.op('*')}${TK.EQ.g(n0(c0))}<span class="eq-op">=</span>${TK.EQ.g(n0(c0))}${TK.EQ.op('*')}${TK.EQ.g(n0(r0))}<span class="eq-op">=</span>${TK.EQ.a(n0(T), d1)}</span>`;
        why = `Same ${W.it}s, turned around.`; echo = `${B(n0(r0))} times ${B(n0(c0))} is ${B(n0(c0))} times ${B(n0(r0))}.`;
        add(`Both make ${A(n0(T))}.<br>${n0(r0)} × ${n0(c0)} = ${A(n0(T))} and ${n0(c0)} × ${n0(r0)} = ${A(n0(T))}.` + vEnd() + TK.EQ.end(why, echo), base({ rl: rl('g'), cl: cl('g'), col: 'row', cap: { t: `${n0(T)} ${W.it}s`, k: 'a' } }), [['in', 'cap']]);
        break;
      }
      case 'skip': {
        R = Math.round(G.end / C); if (R > 12) return null; const bx = new Set(G.boxes), D = q => base({ col: 'row', cl: cl('y'), tot: Array.from({ length: R }, (_, i) => { const v = (i + 1) * C, b = bx.has(v); return { t: b && q ? '?' : n0(v), k: b ? (q ? 'q' : 'a') : 'n' }; }) });
        add(`Each ${W.one} has ${Y(n0(C))}. Count in ${n0(C)}s.`, base({ show: 1, cl: cl('y') }), [['rows']]);
        add(`Count the ${W.many}: ${Array.from({ length: R }, (_, i) => bx.has((i + 1) * C) ? '?' : n0((i + 1) * C)).join(', ')}`, D(true), [['count']], bx.size > 1 ? TY.box(D(true), `Count the ${W.many}: ${Array.from({ length: R }, (_, i) => { const v = (i + 1) * C; return i === R - 1 ? '…' : bx.has(v) ? `[[${n0(v)}]]` : n0(v); }).join(', ')}`, { hint: `Each ${W.one} is ${n0(C)} more.` }) : undefined);
        eq = d1 => '<span style="display:inline-flex;align-items:center;gap:4px;white-space:nowrap;font-size:.84em">' + Array.from({ length: R }, (_, i) => (i + 1) * C).slice(-4).map(v => bx.has(v) ? TK.EQ.a(n0(v), d1) : TK.EQ.g(n0(v))).join('<span class="eq-op">,</span>') + '</span>';
        why = `Every jump is ${n0(C)} more.`; echo = `Count in ${B(n0(C))}s to ${B(n0(G.end))}.`;
        add(`Add ${n0(C)} each time: ${n0(G.end - C)} + ${n0(C)} = ${A(n0(G.end))}.` + TK.EQ.end(why, echo), D(false), [['count', '', { from: Math.max(0, R - 2) }]]);
        break;
      }
      case 'tell': {
        const N = G.word === 'groups' && plate ? 'groups' : W.many, cw = G.word === 'columns';
        if (cw && !plate) {
          add(`Count the columns: ${B(n0(C))}.`, base({ col: 'colm', cl: { t: `${n0(C)} columns`, k: 'o' } }), [['cols'], ['in', 'cl,cb']], TY.box(base({}), `Count the columns: [[${n0(C)}]].`, { hint: `Columns go up and down. Touch each one once.` }));
          add(`Count 1 column: ${B(n0(R))} ${W.it}s.`, base({ ax: 'c', lit: 1, col: 'colm', cl: { t: `${n0(C)} columns`, k: 'o' }, rl: { t: `${n0(R)} in each`, k: 'g' } }), [['light', 'lit'], ['in', 'rl,rb']], TY.box(base({ ax: 'c', lit: 1, col: 'colm' }), `Count the ${W.it}s in 1 column: [[${n0(R)}]].`, { hint: `Go down 1 column. Touch each ${W.it} once.` }));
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
          add(`There are ${B(n0(R))} ${N}.`, base(Object.assign({ col: 'row' }, plate ? { head: { t: pl(R, 'group'), k: 'n' } } : { rl: rl('n') })), [['rows']], TY.box(base({}), `Count the ${N}: [[${n0(R)}]].`, { hint: `Touch each ${W.one} once.` }));
          add(`Look at 1 ${W.one}. Count: 1, ${C > 2 ? '2, ' : ''}…`, base({ lit: 1, tot: [{ t: '?', k: 'q' }] }), [['light', 'lit'], ['in', 'tot']], TY.color(base({}), `Find 1 ${W.one}. Tap it.`, 1));
          eq = d1 => `${TK.EQ.g(n0(R))}<b> ${N} of </b>${TK.EQ.a(n0(C), d1)}`;
          add(`${A(n0(C))} ${W.on}.` + TK.EQ.end(`Every ${W.one} has the same number.`, `${B(n0(R))} ${N} of ${B(n0(C))} make ${B(n0(T))}.`), base(Object.assign({ tot: Array.from({ length: R }, () => ({ t: n0(C), k: 'a' })) }, plate ? { head: { t: `${n0(C)} in each group`, k: 'a' } } : { rl: rl('n'), cl: cl('a') })), [['count']]); break;
        }
        add(`Count the ${N}: ${B(n0(R))}.`, base(Object.assign({ col: 'row' }, plate ? { head: { t: pl(R, 'group'), k: 'o' } } : { rl: rl('o') })), [['rows'], ['in', 'rl,rb,head']], TY.box(base({}), `Count the ${N}: [[${n0(R)}]].`, { hint: `Touch each ${W.one} once.` }));
        add(`Count 1 ${W.one}: ${B(n0(C))}. Each ${W.one} has the same.`, base(Object.assign({ lit: 1 }, plate ? { head: { t: `${n0(C)} in each group`, k: 'o' } } : { rl: rl('o'), cl: cl('g') })), [['light', 'lit'], ['in', 'cl,cb,head']], TY.box(base({ lit: 1 }), `Count 1 ${W.one}: [[${n0(C)}]].`, { hint: `Touch each ${W.it} in 1 ${W.one}.` }));
        eq = d1 => `${G.u === 'gc' ? TK.EQ.a(n0(R), d1) : TK.EQ.g(n0(R))}<b> ${N} of </b>${G.u === 'gc' ? TK.EQ.a(n0(C), d1) : TK.EQ.g(n0(C))}${G.all === false ? '' : `<span class="eq-op">=</span>${TK.EQ.a(n0(T), d1)}`}`;
        why = `Every ${W.one} has ${n0(C)}, so the ${N} are equal.`; echo = `${B(n0(R))} ${N} of ${B(n0(C))} make ${B(n0(T))}.`;
        add(`${A(n0(R))} ${N} of ${A(n0(C))}.<br>${R <= 6 ? list(R, C).replace(/, [^,]*$/, '') + `, ` : ''}${A(n0(T))} in all.` + TK.EQ.end(why, echo), base(Object.assign({ col: 'row', tot: tots(R, C, 'a') }, plate ? { head: { t: `${pl(R, 'group')} of ${n0(C)}`, k: 'a' } } : { rl: rl('a'), cl: cl('a') })), [['count']]);
        break;
      }
      case 'equal': {
        if (C > 20) return null; const word = G.fair ? 'fair' : 'equal', hd = t => plate ? { head: t } : {};
        add(`Are the ${W.many} ${word}? Count 1 ${W.one}: ${B(C)}.`, base({ lit: 1, tot: [{ t: n0(C), k: 'o' }] }), [['light', 'lit'], ['in', 'tot']], TY.box(base({ lit: 1 }), `Are the ${W.many} ${word}? Count 1 ${W.one}: [[${n0(C)}]].`, { hint: `Touch each ${W.it} in 1 ${W.one}.` }));
        add(`Now count every ${W.one}: ${Array(R).fill(C).join(', ')}.`, base({ col: 'row', tot: Array.from({ length: R }, () => ({ t: n0(C), k: 'n' })) }), [['count']]);
        eq = d1 => `<b>${word}?</b> ${TK.EQ.a(G.verdict, d1)}`; why = `Every ${W.one} has the same number.`; echo = `${B(R)} ${W.many} of ${B(C)} are ${word}.`;
        add(`They all have ${n0(C)}.<br>${G.verdict === 'Fair' ? `It is ${A('fair')}` : `${A(G.verdict)}, ${G.show ? `${R} equal groups show ${G.show}` : `they are ${word}`}`}.` + TK.EQ.end(why, echo), base(Object.assign({ tot: Array.from({ length: R }, () => ({ t: n0(C), k: 'a' })) }, hd({ t: `${n0(C)} in each group`, k: 'a' }))), [['in', 'tot,head']]);
        break;
      }
      case 'add': {
        if (R > 12) return null; const s = Array(R).fill(n0(C)).join(' + '), lg = R > 6;
        add(`${lg ? `${n0(R)} times ${n0(C)}` : s}: that is ${Y(pl(R, W.one))} of ${Y(n0(C))}.`, base(lab), [['rows']], R <= 10 && C <= 20 ? TY.rows(base(Object.assign({}, lab, { rl: null, head: null })), `${lg ? `${n0(R)} times ${n0(C)}` : s}. Make 1 ${W.one} for each ${Y(n0(C))}.${tap}`, { hint: `Count the ${n0(C)}s in the sum.` }) : undefined);
        add(R === 2 ? `Count in ${n0(C)}s: ${n0(C)}, …` : `Count in ${n0(C)}s: ${list(R, C, true)}`, base(Object.assign({}, lab, { col: 'row', tot: tots(R, C, 'q') })), [['count']], countTry(`Count in ${n0(C)}s:`, base(Object.assign({}, lab, { col: 'row', tot: tots(R, C, 'q') })), R, C));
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

  /* ---------------------------------------------------------------- the other kinds (22 Dec, round 2). ARR.more(P, { look }) reads the
     words and gives a plan when the tool's own reader has none: check every choice (or True / False line), related facts with
     tens and hundreds, two steps in a row, the whole from one part, groups that are not equal, a division with a 2-digit
     number, layers of cubes, area and perimeter, half of a rectangle, a number made of rows. A plan stands only when it lands
     on the printed answer. */
  // rows of words in columns: { rows: [[{ t, k }]], hl: { row: hue } }; k 'ok' / 'no': a tick or a cross
  function tableScene(D, w, h) {
    const R = D.rows, n = R.length, m = Math.max(...R.map(r => r.length)), all = D.keep || R, cw = f => Array.from({ length: m }, (_, j) => Math.max(0, ...all.concat(R).map(r => r[j] ? (/^(ok|no)$/.test(r[j].k) ? f * 1.3 : chipW(r[j].t, f, r[j].k === 't' ? 't' : 'n')) : 0)));
    let f = 36; const wd = () => cw(f).reduce((a, b) => a + b, 0) + (m - 1) * f * 0.7 + 60; while (f > 13 && (wd() > w - 16 || n * f * 1.95 + 28 > h - 12)) f -= 0.5;
    const W = cw(f), tw = W.reduce((a, b) => a + b, 0) + (m - 1) * f * 0.7, lh = Math.min(f * 2.5, (h - 40) / n), x0 = (w - tw) / 2, y0 = h / 2 - n * lh / 2; let g = `<rect x="${e1(x0 - 24)}" y="${e1(y0 - 10)}" width="${e1(tw + 48)}" height="${e1(n * lh + 20)}" rx="18" fill="#f7f5f1" stroke="#e5ded1" stroke-width="2"/>`;
    R.forEach((r, i) => { const y = y0 + (i + 0.5) * lh, hl = D.hl && D.hl[i]; if (hl) g += `<g data-m="hl${i}."><rect x="${e1(x0 - 14)}" y="${e1(y - lh / 2 + 3)}" width="${e1(tw + 28)}" height="${e1(lh - 6)}" rx="12" fill="${HUE[hl][0]}" stroke="${HUE[hl][1]}" stroke-width="3"/></g>`; let x = x0;
      for (let j = 0; j < m; j++) { const c = r[j]; if (c) { const cx = x + W[j] / 2, id = `c${i}_${j}.`, z = f * 0.42; g += c.k === 'ok' ? `<path data-m="${id}" d="M${e1(cx - z)} ${e1(y)}L${e1(cx - z * 0.25)} ${e1(y + z * 0.75)}L${e1(cx + z)} ${e1(y - z * 0.8)}" fill="none" stroke="#1857b8" stroke-width="${e1(f * 0.2)}" stroke-linecap="round" stroke-linejoin="round"/>` : c.k === 'no' ? `<path data-m="${id}" d="M${e1(cx - z * 0.7)} ${e1(y - z * 0.7)}L${e1(cx + z * 0.7)} ${e1(y + z * 0.7)}M${e1(cx + z * 0.7)} ${e1(y - z * 0.7)}L${e1(cx - z * 0.7)} ${e1(y + z * 0.7)}" fill="none" stroke="#6B6158" stroke-width="${e1(f * 0.17)}" stroke-linecap="round"/>` : c.l ? chip(id, x + (c.k === 't' ? 0 : 0), y, c.t, f, c.k, { a: 'start' }) : chip(id, cx, y, c.t, f, c.k); } x += W[j] + f * 0.7; } });
    return { svg: g, W: w, H: h };
  }
  // numbers joined by arrows: { chains: [[{ t, k }, '÷ 10', { t, k }, ...]] }
  function chainScene(D, w, h) {
    const C = D.chains, n = C.length, big = r => Math.max(...r.filter(c => c.t != null).map(c => (c.w || c.t).length)); let f = 40;
    const cwd = (r, f) => { const a = 0.66 * f * big(r) + f * 0.9; return { a, ar: Math.max(f * 2.6, ...r.filter(c => typeof c === 'string').map(s => twd(s, f * 0.9) + f * 0.9)), k: r.filter(c => c.t != null).length }; }, tw = (r, f) => { const q = cwd(r, f); return q.a * q.k + q.ar * (q.k - 1); };
    while (f > 14 && (C.some(r => tw(r, f) > w - 40) || n * f * 2.9 > h - 20)) f -= 0.5; const lh = Math.min(f * 3.6, (h - 12) / n); let g = '';
    C.forEach((r, i) => { const q = cwd(r, f), y = h / 2 + (i - (n - 1) / 2) * lh + f * 0.35; let x = (w - tw(r, f)) / 2, s = 0; r.forEach(c => {
      if (typeof c === 'string') { const x2 = x + q.ar; g += `<g data-m="ar${i}_${s}."><path d="M${e1(x + 7)} ${e1(y)}H${e1(x2 - 18)}" stroke="#1d2733" stroke-width="5"/><path d="M${e1(x2 - 5)} ${e1(y)}l-16 -10v20z" fill="#1d2733"/></g>` + chip(`op${i}_${s}.`, (x + x2) / 2, y - f * 0.85, c, f * 0.9, 't'); x = x2; s++; }
      else { const ck = HUE[c.k] || HUE.n; g += `<g data-m="bx${i}_${s}."><rect x="${e1(x)}" y="${e1(y - f * 0.85)}" width="${e1(q.a)}" height="${e1(f * 1.7)}" rx="${e1(f * 0.35)}" fill="${ck[0]}" stroke="${ck[1]}" stroke-width="3.5"${c.k === 'q' ? ' stroke-dasharray="8 6"' : ''}/><text x="${e1(x + q.a / 2)}" y="${e1(y + f * 0.05)}" text-anchor="middle" dominant-baseline="central" font-size="${e1(f)}" font-weight="800" fill="${ck[2]}">${esc(c.t)}</text></g>`; x += q.a; } }); });
    return { svg: g, W: w, H: h };
  }
  // layers of a box side by side: L layers of R by C squares
  function layerScene(D, w, h) {
    const { R, C, L } = D, fs = clamp(Math.min(w / 22, h / 9), 19, 32), gp = 30; let best = null; for (let k = 1; k <= L; k++) { const q = Math.ceil(L / k), z = Math.min((w - 40 - (k - 1) * gp) / k / C, (h - 24 - (D.cap ? fs * 1.35 + 14 : 0) - q * (fs * 1.35 + 18)) / q / R, 56); if (!best || z > best.z) best = { k, q, z }; }
    const { k, z, q } = best, bh = R * z + fs * 1.35 + 18, y0 = (h - (D.cap ? fs * 1.35 + 14 : 0) - q * bh) / 2; let g = '';
    for (let i = 0; i < L; i++) { if (i >= (D.show == null ? L : D.show)) continue; const ln = Math.floor(i / k), inn = Math.min(k, L - ln * k), x = w / 2 - (inn * C * z + (inn - 1) * gp) / 2 + (i % k) * (C * z + gp), y = y0 + ln * bh, c = i % 2 ? DOT.g : DOT.o; g += `<g data-m="ly${i}.">`; for (let a = 0; a < R; a++) for (let b = 0; b < C; b++) g += `<rect x="${e1(x + b * z)}" y="${e1(y + a * z)}" width="${e1(z)}" height="${e1(z)}" fill="${c}" stroke="#fff" stroke-width="2"/>`; g += `<rect x="${e1(x - 2)}" y="${e1(y - 2)}" width="${e1(C * z + 4)}" height="${e1(R * z + 4)}" fill="none" stroke="#1d2733" stroke-width="3.5"/></g>`; const t = D.tot && D.tot[i]; if (t) g += chip(`tot${i}.`, x + C * z / 2, y + R * z + 6 + fs * 0.7, t.t, Math.min(fs, C * z / (twd(t.t, 1) + 0.2) > fs ? fs : Math.max(16, C * z / (twd(t.t, 1) + 0.7))), t.k); }
    if (D.cap) g += chip('cap', w / 2, h - 10 - fs * 0.67, D.cap.t, fs, D.cap.k); return { svg: g, W: w, H: h };
  }
  const evalX = s => { const q = String(s).replace(/,/g, '').match(/\d+(?:\.\d+)?|[×÷+−()*/-]/g) || []; let i = 0; if (q.join('').length !== String(s).replace(/[\s,]/g, '').length) return NaN;
    const at = () => { if (q[i] === '(') { i++; const v = sum(); if (q[i++] !== ')') return NaN; return v; } return Number(q[i++]); }, prod = () => { let v = at(); while (/^[×÷*/]$/.test(q[i] || '')) { const o = q[i++], b = at(); v = /[×*]/.test(o) ? v * b : v / b; } return v; }, sum = () => { let v = prod(); while (/^[+−-]$/.test(q[i] || '')) { const o = q[i++], b = prod(); v = o === '+' ? v + b : v - b; } return v; }; const v = sum(); return i === q.length ? v : NaN; };
  const facOf = n => Array.from({ length: n }, (_, i) => i + 1).filter(k => n % k === 0), isPr = n => n > 1 && facOf(n).length === 2, lst = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1], zeros = n => { let k = 0; while (n && n % 10 === 0) { n /= 10; k++; } return k; }, UNI = { 10: 'tens', 100: 'hundreds', 1000: 'thousands' };
  ARR.more = (P, o) => { try { return more(P, o || {}); } catch (e) { if (window.__geoErr) window.__geoErr(e); return null; } };
  function more(P, o) {
    if (!P || !P.text) return null; ARR.looks = ARR.looks || {}; Object.assign(ARR.looks, { table: tableScene, chain: chainScene, layers: layerScene });
    const w = ARR.words(P), E = TK.EQ, at = w.at, UN = '(?:cm|mm|km|kg|mL|ml|L|l|m|g)', S = x => ` ${x} `;
    let t = w.t.replace(/^[★\s]+/, '').replace(new RegExp(`(\\d) ?${UN}\\b(?= ?[×÷+−=])`, 'g'), '$1').replace(new RegExp(`([×÷+−] ?\\d[\\d,]*) ?${UN}\\b`, 'g'), '$1').replace(/\s*\|\s*/g, ' '); void S;
    const pt = String(P.text).replace(/(\d)\s*(cm|mm|km|m|in|ft|yd)(?=\d)/g, '$1 $2 '), an = TK.numsIn(at), okA = v => !at || !an.length || an.some(x => near(x, v)), yn = (at.match(/^\W*(yes|no|true|false|agree|disagree)\b/i) || [])[1], look = o.look || 'dots';
    const mk = (kind, eq, L) => L.length < 2 || L.some(x => /NaN|undefined|Infinity/.test(x.say)) ? null : { kind, eq: typeof eq === 'function' ? eq : d => `<b>${eq[0]}</b> ${E.a(eq[1], d)}`, steps: ARR.steps(L) }, end = (a, b) => E.end(a, b);
    let m;
    /* 0 the whole from some of its equal parts: 2/7 of a number is 20, so 1 part is 20 ÷ 2 and the whole is 7 parts */
    if ((m = t.match(/(?<![\d/])([2-9])\/(\d+) of (?:a number|my number|the \w+|\[[^\]]*\]) (?:is|=) (\d+)/i)) && o.look === 'plates' && (t.match(/\d\/\d+ of/g) || []).length === 1) {
      const a = +m[1], d = +m[2], v = +m[3], e = v / a, T = d * e; if (a < d && d <= 10 && Number.isInteger(e) && e <= 20 && okA(T)) { const D = x => Object.assign({ look: 'plates', R: d, C: e, trk: 1 }, x), no = /^(?:no|false|disagree)$/i.test(yn || '') ? yn[0].toUpperCase() + yn.slice(1).toLowerCase() : '';
        return mk('whole', ['The whole =', String(T)], [{ say: `The whole has ${O(d)} equal parts.<br>${O(a)} parts are ${Y(v)}.`, D: D({ show: 0, cap: { t: `${a} parts = ${v}`, k: 'y' } }), mv: [['pop', 'trk', { gap: 160 }], ['in', 'cap']] },
          { say: `Share ${Y(v)} into ${O(a)} parts.<br>1 part: ${v} ÷ ${a} = ${B(e)}.`, D: D({ show: a, cap: { t: `${v} ÷ ${a} = ${e}`, k: 'n' } }), mv: [['rows'], ['in', 'cap']] },
          { say: `Every part has the same: ${B(e)}.<br>Fill all ${O(d)} parts.`, D: D({ col: 'row' }), mv: [['rows', '', { from: a }]] },
          { say: `${d} parts of ${e}: ${d} × ${e} = ${A(T)}. The whole is ${A(T)}.${no ? `<br>The answer is ${A(no)}.` : ''}` + end(`${a} parts make ${v}. All ${d} parts make the whole.`, `First ${B(e)}, then ${B(T)}.`), D: D({ col: 'row', head: { t: `${d} × ${e} = ${T}`, k: 'a' } }), mv: [['count'], ['in', 'head']] }]); }
    }
    /* 1 every choice, every True / False line: work each one out */
    const CK = (I, x) => {      // I: [{ n: name, l: the words, r: what it makes, ok }]
      if (I.length < 2 || I.length > 8 || (!x.tf && !I.some(i => i.ok))) return null; const n = I.length, hit = I.filter(i => i.ok).map(i => i.n);
      if (at && !x.tf) { const L = at.replace(/\([^)]*\)/g, ' ').match(/\b[a-h](?=\))/g); if (L && L.join() !== hit.join()) return null; if (!L && x.key && !x.key(hit)) return null; }
      if (at && x.tf) { const v = (at.replace(/\([^)]*\)/g, ' ').match(/\b(true|false)\b/gi) || []).map(z => /true/i.test(z)); if (v.length === n ? v.some((z, i) => z !== I[i].ok) : true) return null; }
      const row = (i, q, fin) => { const z = I[i]; return [z.n && !x.nn ? { t: z.n + (/^[a-h]$/.test(z.n) ? ')' : ''), k: 't' } : null, { t: z.l, k: 'n' }, q ? { t: z.r, k: 'y' } : null, fin ? x.tf ? { t: z.ok ? 'True' : 'False', k: 'a' } : { t: '', k: z.ok ? 'ok' : 'no' } : null]; }, keep = I.map((_, i) => row(i, 1, 1)), D = (q, fin) => ({ look: 'table', rows: I.map((_, i) => row(i, i < q, fin)), keep, hl: fin && !x.tf ? I.reduce((a, z, i) => { if (z.ok) a[i] = 'a'; return a; }, {}) : null }), cut = n <= 3 ? I.map((_, i) => i + 1) : [Math.ceil(n / 2), n];
      const L = [{ say: x.rule, D: D(0), mv: [['pop', I.map((_, i) => `c${i}_1`).join(','), { gap: 200 }]] }]; cut.forEach((c, j) => { const a = j ? cut[j - 1] : 0; L.push({ say: I.slice(a, c).map(z => z.s || `${B(z.l)}: ${z.r}`).join('.<br>') + '.', D: D(c), mv: [['pop', I.slice(a, c).map((_, i) => `c${a + i}_2.`).join(',')]] }); });
      const fs = x.tf ? I.map(z => A(z.ok ? 'True' : 'False')).join(', ') + '.' : `${x.does || 'Circle'} ${A(lst(hit))}.`; L.push({ say: fs + end(x.why, x.echo), D: D(n, 1), mv: [['pop', I.map((_, i) => `c${i}_3.`).join(',')], ['in', 'hl']] }); return mk('check', [x.ask || 'Circle:', x.tf ? I.map(z => z.ok ? 'True' : 'False').join(', ') : lst(hit)], L);
    };
    const opt = [...t.matchAll(/(?:^|\s)([a-h])\)\s*(.+?)(?=\s[a-h]\)|$)/g)].map(q => ({ n: q[1], l: q[2].trim().replace(/[.;,]$/, '') })), EX = '\\(?\\d[\\d,]*(?:\\s*[×÷+−]\\s*\\(?\\d[\\d,]*\\)?)*', EX1 = '\\(?\\d[\\d,]*(?:\\s*[×÷+−]\\s*\\(?\\d[\\d,]*\\)?)+';
    const tfA = [...t.matchAll(new RegExp(`(${EX}) = (${EX})\\s*[.“”"]?\\s*True\\s*False`, 'g'))].map(q => ({ a: q[1].trim(), b: q[2].trim() }));
    const vEq = (a, b) => { const x = evalX(a), y = evalX(b), pa = /[×÷+−]/.test(a), pb = /[×÷+−]/.test(b); return !Number.isFinite(x) || !Number.isFinite(y) ? null : { ok: near(x, y), l: `${a} = ${b}`, r: near(x, y) ? pb ? 'same' : 'right' : pa && pb ? `${n0(+x.toFixed(2))} and ${n0(+y.toFixed(2))}` : n0(+x.toFixed(2)), s: pa && pb ? `${B(a)} = ${n0(+x.toFixed(2))}. ${B(b)} = ${n0(+y.toFixed(2))}` : `${B(a)} = ${n0(+x.toFixed(2))}` }; };
    if (tfA.length > 1) { const I = tfA.map(q => vEq(q.a, q.b)); return I.some(x => !x) ? null : CK(I, { tf: 1, ask: 'True or false?', rule: 'Work out each side. Are they the same?', why: 'The = sign means both sides are the same.', echo: 'Same on both sides: true.' }); }
    if ((m = [...t.matchAll(/a = (\d+), b = (\d+): ([ab\d ×÷+−]+) = (\d+)\s*True\s*False/g)]).length > 1) { const I = m.map(q => { const ex = q[3].replace(/ab/g, 'a × b').replace(/(\d)([ab])/g, '$1 × $2').replace(/a/g, q[1]).replace(/b/g, q[2]).trim(), v = evalX(ex); return { ok: near(v, +q[4]), l: `${q[3].trim()} = ${q[4]}`, r: `${ex} = ${v}`, s: `${B(q[3].trim())} is ${ex} = ${v}` }; }); return CK(I, { tf: 1, ask: 'True or false?', rule: 'Put the numbers in for a and b. ab means a × b.', why: 'A letter stands for a number.', echo: 'ab means a times b.' }); }
    if ((m = [...t.matchAll(/(\d+) is a prime number\.?\s*True\s*False/g)]).length > 1) { const I = m.map(q => ({ ok: isPr(+q[1]), l: q[1], r: facOf(+q[1]).join(', '), s: `${B(q[1])}: factors ${facOf(+q[1]).join(', ')}` })); return CK(I, { tf: 1, ask: 'Prime?', rule: 'A prime number has just 2 factors: 1 and itself. Find the factors.', why: 'More than 2 factors: not prime.', echo: 'Prime: 2 factors, 1 and itself.' }); }
    if ((m = [...t.matchAll(/(\d+) cm by (\d+) cm triangle: (\d+) square cm\.?\s*True\s*False/g)]).length > 1) { const I = m.map(q => { const v = q[1] * q[2] / 2; return { ok: v === +q[3], l: `${q[1]} by ${q[2]}: ${q[3]}`, r: `${n0(q[1] * q[2])} ÷ 2 = ${v}`, s: `${B(`${q[1]} × ${q[2]}`)} = ${q[1] * q[2]}. Half is ${v}` }; }); return CK(I, { tf: 1, ask: 'True or false?', rule: 'A right triangle is half of its rectangle.', why: 'Base × height, then half.', echo: 'Half of the rectangle.' }); }
    if (/remainders? (?:that is|that are|are)? ?(?:not )?possible/i.test(t) && opt.length > 1 && (m = t.match(/divide by (\d+)/i))) { const d = +m[1], not = /not possible/i.test(t); return CK(opt.map(q => ({ n: q.n, l: q.l, ok: (+q.l < d) !== not, r: +q.l < d ? `less than ${d}` : +q.l === d ? `the same as ${d}` : `more than ${d}`, s: `${B(q.l)} is ${+q.l < d ? 'less than' : +q.l === d ? 'the same as' : 'more than'} ${d}` })), { rule: `We make groups of ${Y(d)}. What is left has to be less than ${d}.`, why: `${d} or more left makes one more group.`, echo: `The remainder is less than ${B(d)}.` }); }
    { const by = opt.map(q => q.l.match(/^(\d+) cm (?:by|and) (\d+) cm$/)); if (by.length > 1 && by.every(Boolean) && (m = t.match(/area of (\d+) square cm/i))) { const tri = /triangle/i.test(t); return CK(opt.map((q, i) => { const a = +by[i][1], b = +by[i][2], v = tri ? a * b / 2 : a * b; return { n: q.n, l: tri ? `half of ${a} × ${b}` : `${a} × ${b}`, r: n0(v), ok: v === +m[1], s: tri ? `${B(`${a} × ${b}`)} = ${a * b}. Half is ${v}` : `${B(`${a} × ${b}`)} = ${v}` }; }), { rule: tri ? `Area of the triangle: half of base × height. Look for ${Y(m[1])}.` : `Area is one side × the other side. Look for ${Y(m[1])}.`, why: tri ? 'The triangle is half of the rectangle.' : 'Different sides can make the same area.', echo: tri ? 'Base times height. Then half.' : 'Side times side is the area.' }); } }
    if (opt.length > 1 && opt.every(q => Number.isFinite(evalX(q.l))) && opt.some(q => /[×÷+−]/.test(q.l))) {
      let T = null, ta = null; if ((m = t.match(new RegExp(`(?:same as|equal to|which is) (${EX1})(?=[^\\d]*(?:\\?|\\.|circle|$|\\s[a-h]\\)))`, 'i')))) { ta = m[1].trim(); T = evalX(ta); } else if ((m = t.match(/(?:equal|make|are|to) (\d[\d,]*)\b(?! ?[×÷+−])/i))) T = evalX(m[1]);
      if (Number.isFinite(T)) return CK(opt.map(q => ({ n: q.n, l: q.l, r: n0(+evalX(q.l).toFixed(2)), ok: near(evalX(q.l), T), s: `${B(q.l)} = ${n0(+evalX(q.l).toFixed(2))}` })), { rule: ta ? `${B(ta)} = ${Y(n0(T))}. Work out each one. Look for ${n0(T)}.` : `Work out each one. Look for ${Y(n0(T))}.`, why: 'Equal means the same amount.', echo: `Work it out. Look for ${B(n0(T))}.` });
    }
    if (/(?:circle|which).{0,30}(?:equal to|equal) (\d[\d,]*)/i.test(t) && !opt.length && (m = t.match(/(?:equal to|equal) (\d[\d,]*)(?: ?L)?\.?\s+(.+)$/i))) { const T = +m[1].replace(/,/g, ''), it = [...m[2].matchAll(/\d+ [×÷+−] \d+/g)].map(q => q[0]); if (it.length > 1) return CK(it.map(l => ({ n: l, l, r: n0(evalX(l)), ok: near(evalX(l), T), s: `${B(l)} = ${n0(evalX(l))}` })), { nn: 1, rule: `Work out each one. Look for ${Y(T)}.`, why: 'Equal means the same amount.', echo: `Work it out. Look for ${B(T)}.`, key: h => it.every(l => new RegExp(l.replace(/ /g, ' ?(?:L )?').replace(/[+]/g, '\\+')).test(at.replace(/\([^)]*\)/g, '').replace(/(\d) L/g, '$1')) === h.includes(l)) }); }
    if (/which facts are true|circle all (?:the )?(?:that|facts)/i.test(t) && !opt.length) { const r = t.replace(/^.*?(?:apply|true)[.?]\s*(?:circle all that apply\.?)?/i, ''), it = [...r.matchAll(/(\d[\d,]*) ([×÷]) (\d[\d,]*) = (\d[\d,]*)/g)].map(q => ({ l: q[0], ...vEq(`${q[1]} ${q[2]} ${q[3]}`, q[4]) })); if (it.length > 2) { it.forEach(i => { i.n = i.l; }); return CK(it, { nn: 1, rule: 'Work out each fact. Is the answer right?', why: 'Count the zeros. They change the answer.', echo: 'Work it out. Check the zeros.', key: h => it.every(i => at.replace(/\([^)]*\)/g, '').includes(i.l) === h.includes(i.n)) }); } }
    if ((m = t.match(/circle the prime number\D*((?:\d+[ ,]*)+)$/i))) { const v = TK.numsIn(m[1]); return CK(v.map(x => ({ n: String(x), l: String(x), ok: isPr(x), r: facOf(x).join(', '), s: `${B(x)}: factors ${facOf(x).join(', ')}` })), { nn: 1, rule: 'A prime number has just 2 factors: 1 and itself. Find the factors.', why: 'More than 2 factors: not prime.', echo: 'Prime: 2 factors, 1 and itself.', key: h => an.includes(+h[0]) }); }
    if ((m = t.match(/factors of (\d+)[.:]\s*((?:\d+[ ,]*){3,})/i)) && /circle|which/i.test(t)) { const N = +m[1], v = TK.numsIn(m[2]); return CK(v.map(x => ({ n: String(x), l: `${N} ÷ ${x}`, ok: N % x === 0, r: N % x ? `${Math.floor(N / x)} r ${N % x}` : String(N / x), s: `${B(`${N} ÷ ${x}`)} = ${N % x ? `${Math.floor(N / x)} r ${N % x}` : N / x}` })), { nn: 1, rule: `A factor of ${Y(N)} divides it with none left over. Try each one.`, why: 'None left over: it is a factor.', echo: 'None left. It is a factor.', key: h => h.every(x => an.includes(+x)) }); }
    if ((m = [...at.matchAll(/(\d+): ((?:\d+(?:, )?)+) \((Yes|No)\)/g)]).length > 1 && /factors/i.test(t + pt)) { const v = m.map(q => +q[1]), D = (k, fin) => ({ look: 'table', rows: [[{ t: 'Number', k: 't' }, { t: 'Factors', k: 't' }, { t: 'Prime?', k: 't' }]].concat(v.map((x, i) => [{ t: String(x), k: 'y' }, i < k ? { t: facOf(x).join(', '), k: i % 2 ? 'g' : 'o' } : { t: '?', k: 'q' }, fin ? { t: isPr(x) ? 'Yes' : 'No', k: 'a' } : { t: '?', k: 'q' }])) }); return mk('primes', ['Prime:', lst(v.filter(isPr)) || 'none'], v.map((x, i) => ({ say: `What numbers divide ${Y(x)}? ${facOf(x).join(', ')}.`, D: D(i + 1), mv: [['in', `c${i + 1}_1.`]] })).concat([{ say: v.map(x => `${x}: ${A(isPr(x) ? 'Yes' : 'No')}`).join('. ') + '.' + end('A prime number has just 2 factors: 1 and itself.', '2 factors: it is prime.'), D: D(v.length, 1), mv: [['pop', v.map((_, i) => `c${i + 1}_2.`).join(',')]] }])); }
    /* 2 two steps in a row: 5,600 ÷ 80 is ÷ 10, then ÷ 8; 152 × 18 is × 6, then × 3 */
    const chain = (Q, x) => {      // Q: [[start, [op, n], [op, n]]]
      const V = Q.map(q => { let v = q[0]; return [v].concat(q.slice(1).map(([a, b]) => { v = a === '×' ? v * b : v / b; return v; })); }), fin = V.map(v => v[v.length - 1]); if (V.some(v => v.some(z => !Number.isFinite(z) || !Number.isInteger(z)))) return null; if (at && an.length && !fin.every(z => an.some(y => near(y, z)))) return null; const mid = Q.length === 1 ? 1 : 2;
      const D = (r, s, f) => ({ look: 'chain', chains: Q.map((q, i) => q.flatMap((z, j) => { const on = i < r || (i === r && j <= s), w = n0(Math.max(...V[i])); return j ? [`${z[0]} ${n0(z[1])}`, on ? { t: n0(V[i][j]), w, k: j === q.length - 1 && f ? 'a' : j === q.length - 1 ? 'n' : j % 2 ? 'o' : 'g' } : { t: '?', w, k: 'q' }] : [{ t: n0(z), w, k: 'y' }]; })) }); void mid;
      const L = [{ say: x.rule, D: D(0, 0), mv: [['pop', 'bx,ar,op', { gap: 120 }]] }]; Q.forEach((q, i) => { if (Q.length === 1) q.slice(1, -1).forEach((z, j) => L.push({ say: `${j ? 'Next' : 'First'} ${z[0]} ${n0(z[1])}: ${n0(V[i][j])} ${z[0]} ${n0(z[1])} = ${O(n0(V[i][j + 1]))}.`, D: D(i, j + 1), mv: [['in', `bx${i}_${j + 1}.`]] })); else if (i < Q.length - 1 || Q.length === 2 && i < 2) L.push({ say: q.slice(1).map((z, j) => `${n0(V[i][j])} ${z[0]} ${n0(z[1])} = ${j === q.length - 2 ? B(n0(V[i][j + 1])) : O(n0(V[i][j + 1]))}`).join('.<br>Then ') + '.', D: D(i, q.length), mv: [['pop', `bx${i}_1.,bx${i}_2.`]] }); });
      const q = Q[Q.length - 1], v = V[V.length - 1], z = q[q.length - 1]; L.push({ say: (Q.length === 1 ? `Then ${z[0]} ${n0(z[1])}: ${n0(v[v.length - 2])} ${z[0]} ${n0(z[1])} = ${A(n0(v[v.length - 1]))}.${x.sum ? `<br>So ${x.sum} = ${A(n0(v[v.length - 1]))}.` : ''}` : Q.length === 2 ? `${lst(fin.map(y => A(n0(y))))}.` : q.slice(1).map((y, j) => `${n0(v[j])} ${y[0]} ${n0(y[1])} = ${j === q.length - 2 ? A(n0(v[j + 1])) : O(n0(v[j + 1]))}`).join('.<br>Then ') + '.') + end(x.why, x.echo), D: D(Q.length, 9, 1), mv: [['in', `bx${Q.length - 1}_${q.length - 1}.`]] });
      return mk('steps2', [x.sum ? x.sum + ' =' : 'Answers:', fin.map(n0).join(', ')], L);
    };
    if ((m = t.match(/(\d+) × (\d+) = \1 × (\d+) × (\d+)/)) || (m = t.match(/Find (\d+) × (\d+)\. Use a factor pair: \2 = (\d+) × (\d+)/i))) { const [a, b, c, d] = m.slice(1).map(Number); if (c * d === b) return chain([[a, ['×', c], ['×', d]]], { rule: `${b} = ${O(c)} × ${GR(d)}. Multiply by ${c}, then by ${d}.`, sum: `${a} × ${b}`, why: `${c} × ${d} is ${b}, so it is the same as × ${b}.`, echo: `Times ${B(c)}. Then times ${B(d)}.` }); }
    if ((m = t.match(/(\d+) × (\d+) = (\d+) × (\d+) × \2\b/)) && m[3] * m[4] === +m[1] || (m = t.match(/use factors.*?(\d+) × (\d+) = (\d+) × (?:\[|\d+ × \2|$|\s*\d+ ×)/i)) && m[1] % m[3] === 0) { const [a, b, c] = m.slice(1).map(Number), d = a / c; return chain([[b, ['×', d], ['×', c]]], { rule: `${a} = ${GR(c)} × ${O(d)}. So multiply ${b} by ${d}, then by ${c}.`, sum: `${a} × ${b}`, why: `${c} × ${d} is ${a}, so it is the same as × ${a}.`, echo: `Times ${B(d)}. Then times ${B(c)}.` }); }
    const kn = t.match(/(?:I know|Use (?:this|the)? ?(?:fact )?|^)[^\d]{0,14}(\d+) ([×÷]) (\d+) = (\d+)\b/i) || t.replace(/\[[^\]]*\]/g, x => ' '.repeat(x.length)).match(/(?<![\d,] ?)(\d+) ([×÷]) (\d+) = (\d+)\b/), rest = kn ? t.slice(t.indexOf(kn[0]) + kn[0].length) : t;
    const asks = /true|false|says|right\?|circle|write \d|match|missing| or .*\?|not more than/i.test(t) ? [] : [...rest.replace(/\[([^\]]*)\]/g, ' ').matchAll(/(\d[\d,]*) ([×÷]) (\d[\d,]*) =(?! \d[\d,]* ?(?:$|[.,;]))/g)].map(q => [evalX(q[1]), q[2], evalX(q[3])]).filter((q, i, A0) => A0.findIndex(z => z.join() === q.join()) === i);
    if (!asks.length && (m = t.match(/(?:find|steps for|work out) (\d[\d,]*) ([×÷]) (\d[\d,]*)\b(?!,| ?[×÷+−])/i))) asks.push([evalX(m[1]), m[2], evalX(m[3])]);
    if (!asks.length && /show the steps/i.test(t + pt)) [...at.matchAll(/(\d[\d,]*) × (\d[\d,]*)(?: =|:)/g)].forEach(q => asks.push([evalX(q[1]), '×', evalX(q[2])]));
    // 3 × 9 from 3 × 10: one column less; 3 × (5 + 2) and (3 × 5) + (3 × 2): the same dots, split
    if ((m = t.match(/use (\d+) × (\d+) = (\d+)\.? find (\d+) × (\d+)\b/i)) && m[1] === m[4] && +m[5] < +m[2] && +m[2] <= 12 && +m[1] <= 12) { const [a, b, T, , c] = m.slice(1).map(Number), d = b - c, D = x => Object.assign({ look: 'dots', R: a, C: b, rl: { t: `${a} rows`, k: 'y' } }, x); if (okA(a * c)) return mk('less', [`${a} × ${c} =`, String(a * c)], [{ say: `Start with ${B(`${a} × ${b} = ${T}`)}. ${a} rows of ${b}.`, D: D({ col: 'row', cl: { t: `${b} in each row`, k: 'y' } }), mv: [['rows']] }, { say: `We need only ${Y(c)} in each row. Take away ${GR(d)} from each row: ${a} × ${d} = ${GR(a * d)}.`, D: D({ sp: c, col: 'split', parts: [{ t: `${a} × ${c}`, k: 'o' }, { t: `${a * d}`, k: 'g' }] }), mv: [['split'], ['in', 'pt']] }, { say: `${T} − ${a * d} = ${A(a * c)}. So ${a} × ${c} = ${A(a * c)}.` + end(`${c} is ${d} less than ${b}.`, `${B(T)} take away ${B(a * d)} is ${B(a * c)}.`), D: { look: 'dots', R: a, C: c, col: 'row', rl: { t: `${a} rows`, k: 'y' }, cl: { t: `${c} in each row`, k: 'y' }, cap: { t: `${T} − ${a * d} = ${a * c}`, k: 'a' } }, mv: [['in', 'cap']] }]); }
    if ((m = t.match(/(\d+) × \((\d+) \+ (\d+)\) = (\d+)\./)) && /\((\d+) × (\d+)\) \+ \((\d+) × (\d+)\)/.test(t)) { const [a, b, c, T] = m.slice(1).map(Number), D = x => Object.assign({ look: 'dots', R: a, C: b + c, rl: { t: `${a} rows`, k: 'y' } }, x); if (T === a * (b + c) && a <= 12 && b + c <= 20 && okA(T)) return mk('distr', ['The same:', String(T)], [{ say: `${b} + ${c} = ${b + c}. So ${a} rows of ${b + c} is ${B(T)}.`, D: D({ cl: { t: `${b} + ${c}`, k: 'y' } }), mv: [['rows']], try: { ask: `${b} + ${c} = [[${b + c}]]. How many dots in 1 row?`, hint: 'Count the dots in 1 row.' } }, { say: `Split the dots: ${O(`${a} × ${b}`)} and ${GR(`${a} × ${c}`)}.`, D: D({ sp: b, col: 'split', parts: [{ t: `${a} × ${b}`, k: 'o' }, { t: `${a} × ${c}`, k: 'g' }] }), mv: [['split'], ['in', 'pt']], try: ARR.try.cut(D({ cl: { t: `${b} + ${c}`, k: 'y' } }), `Split the dots: ${O(`${a} × ${b}`)} and ${GR(`${a} × ${c}`)}.`, b, 'c') }, { say: `No dots are added. No dots are lost. It is still ${A(T)}.` + end('The same dots make the same total.', `Split it. Still ${B(T)}.`), D: D({ sp: b, col: 'split', join: 1, cap: { t: `(${a} × ${b}) + (${a} × ${c}) = ${T}`, k: 'a' } }), mv: [['in', 'cap']] }]); }
    const steps2 = /2 steps|the steps|the 2 steps/i.test(t), toCh = ([a, s, b]) => { const kb = zeros(b), ka = zeros(a); if (s === '×' && (kb ? b / 10 ** kb : a / 10 ** ka) === 1) return null; return s === '÷' ? kb ? [a, ['÷', 10 ** kb], ['÷', b / 10 ** kb]] : null : kb ? [a, ['×', b / 10 ** kb], ['×', 10 ** kb]] : ka ? [a / 10 ** ka, ['×', b], ['×', 10 ** ka]] : null; };
    if (/3[,]?\d* ÷|÷/.test(t) && /who is right/i.test(t) && (m = t.match(/work out (\d[\d,]*) ÷ (\d[\d,]*)/i))) { const c = toCh([evalX(m[1]), '÷', evalX(m[2])]); const q = c && chain([c], { rule: `${m[2]} = 10 × ${c[2][1]}. So ÷ 10, then ÷ ${c[2][1]}.`, sum: `${m[1]} ÷ ${m[2]}`, why: 'We divide 2 times. We do not multiply.', echo: `Divide by ${B(10)}. Then divide again.` }); if (q) return q; }
    if (asks.length && asks.length < 4 && asks.every(q => zeros(q[0]) || zeros(q[2]) || kn)) {
      const X = asks.map(([a, s, b]) => { if (s === '×') { const ka = zeros(a), kb = zeros(b); return { a, s, b, a0: a / 10 ** ka, b0: b / 10 ** kb, u: 10 ** (ka + kb), r: a * b, za: ka, zb: kb }; } const q = a / b, k = zeros(q); if (!Number.isInteger(q)) return null; let kk = k; while (kk && a / 10 ** kk % 1) kk--; return { a, s, b, a0: a / 10 ** kk, b0: b, q0: q / 10 ** kk, u: 10 ** kk, r: q, zb: zeros(b) }; });
      const small = X.every(x => x) && X.every(x => x.s === '×' ? x.a0 <= 12 && x.b0 <= 12 && x.u <= 1000 && x.u > 1 : !x.zb && x.b0 <= 12 && (x.q0 <= 12 && x.u > 1 && x.u <= 1000 || kn && x.r > 12)), key = x => x.s === '×' ? [x.a0, x.b0].sort((p, q) => p - q).join('×') : `${x.a0}÷${x.b0}`, X1 = X.filter(x => x && (x.s === '×' || x.q0 <= 12));
      if (small && !steps2 && X1.length && X1.every(x => key(x) === key(X1[0])) && X.every(x => okA(x.r))) {
        const x = X1[0], R = x.s === '×' ? x.a0 : x.b0, C = x.s === '×' ? x.b0 : x.q0, f0 = x.s === '×' ? `${x.a0} × ${x.b0} = ${x.a0 * x.b0}` : `${x.a0} ÷ ${x.b0} = ${x.q0}`, D0 = (z, cap) => ({ look: 'dots', R, C, col: 'row', dt: z ? String(z) : null, rl: { t: `${R} rows`, k: 'y' }, cl: { t: `${C} in each row`, k: x.s === '÷' ? 'n' : 'y' }, cap });
        const L = [{ say: `Start with the small fact: ${B(f0)}.`, D: D0(0, { t: f0, k: 'y' }), mv: [['rows'], ['in', 'cap']] }], txt = z => z.s === '×' ? `${n0(z.a)} × ${n0(z.b)}` : `${n0(z.a)} ÷ ${n0(z.b)}`;
        X.forEach((z, i) => { const fin = i === X.length - 1, U = UNI[z.u], r = (fin ? A : B)(n0(z.r));
          if (z.s === '÷' && z.q0 > 12) { const p = X[i - 1], d = p && z.a - p.a; if (!p || d !== x.a0) return; L.push({ say: `${n0(z.a)} = ${n0(p.a)} + ${d}. So add the answers: ${n0(p.r)} + ${x.q0} = ${r}.` + (fin ? end('Split the number into parts we know.', `Know ${B(f0)}. Use it.`) : ''), D: D0(p.u, { t: `${n0(p.r)} + ${x.q0} = ${n0(z.r)}`, k: fin ? 'a' : 'n' }), mv: [['in', 'cap']] }); return; }
          const w1 = z.s === '×' ? z.za && z.zb ? `${10 ** z.za} × ${10 ** z.zb} = ${n0(z.u)}` : z.za ? `${n0(z.a)} is ${z.a0} ${U}` : `${n0(z.b)} is ${z.b0} ${U}` : `${n0(z.a)} is ${z.a0} ${U}`, w2 = z.s === '×' ? `${z.a0 * z.b0} ${U} = ${r}` : `${z.q0} ${U} in each row = ${r}`;
          if (X.length === 1) L.push({ say: `${w1}. Now each dot is ${O(n0(z.u))}.`, D: D0(z.u), mv: [['in', 'dt']] });
          L.push({ say: `${X.length === 1 ? '' : `${w1}. Each dot is ${O(n0(z.u))}.<br>`}${w2}.` + (fin ? (X.length === 1 ? `<br>${txt(z)} = ${r}.` : '') + end(`Same rows. Each dot is worth ${n0(z.u)}.`, `Know ${B(f0)}. Use it.`) : ''), D: D0(z.u, { t: `${txt(z)} = ${n0(z.r)}`, k: fin ? 'a' : 'n' }), mv: [['in', 'dt'], ['in', 'cap']] }); });
        if (L.length > X.length && !/[a-z] ?÷ ?\d|, then|how many bracelets/i.test(t)) return mk('tens', [txt(X[X.length - 1]) + ' =', n0(X[X.length - 1].r)], L);
      }
      const ch = asks.map(toCh); if (ch.every(Boolean)) return chain(ch, asks.length === 1 ? { rule: `${n0(asks[0][2])} ${zeros(asks[0][2]) ? `= ${asks[0][2] / 10 ** zeros(asks[0][2])} × ${n0(10 ** zeros(asks[0][2]))}` : ''}. Do it in 2 steps.`.replace(/^[\d,]+ \. /, ''), sum: `${n0(asks[0][0])} ${asks[0][1]} ${n0(asks[0][2])}`, why: 'Two small steps make one big step.', echo: `One step. Then the next step.` } : { rule: 'Do each one in 2 steps. Use the small number first.', why: 'The zeros come from × 10 and × 100.', echo: 'Small fact first. Then the zeros.' });
    }
    if (asks.length > 1 && asks.length < 4 && asks.every(q => q[1] === '×' && q[0] <= 12 && q[2] <= 12 && okA(q[0] * q[2]))) return mk('each', ['Answers:', asks.map(q => q[0] * q[2]).join(', ')], asks.map(([a, , b], i) => { const D = k => ({ look: 'dots', R: a, C: b, col: 'row', rl: { t: `${a} rows`, k: 'y' }, cl: { t: `${b} in each row`, k: 'y' }, cap: { t: `${a} × ${b} = ${a * b}`, k } }); return { say: `${a} rows of ${b}: ${a} × ${b} = ${B(a * b)}.`, D: D('n'), mv: [['rows'], ['in', 'cap']], a, b, D2: D('a') }; }).concat([{ say: `${asks.map(q => `${q[0]} × ${q[2]} = ${A(q[0] * q[2])}`).join('. ')}.` + end('Count equal rows.', `${asks.map(q => `${B(q[0] * q[2])}`).join(', then ')}.`), D: { look: 'table', rows: asks.map(q => [{ t: `${q[0]} × ${q[2]}`, k: 'y' }, { t: `= ${q[0] * q[2]}`, k: 'a' }]) }, mv: [['pop', 'c0,c1']] }]));
    /* 3 the whole from one equal part */
    const NM = { half: 2, third: 3, fourth: 4, quarter: 4, fifth: 5 }; if ((m = t.match(/(?:\b1\/(\d+)|\b(?:an? |1 )?(half|third|fourth|quarter|fifth)) of (?:a number|my number|the \w+|\[[^\]]*\]|) ?(?:is|=) (\d+)/i)) || (m = t.match(/ (\d+) m\. That is 1\/(\d+) of/)) && (m = [0, m[2], null, m[1]])) {
      const d = +m[1] || NM[(m[2] || '').toLowerCase()], v = +m[3], T = d * v; if (d <= 10 && v <= 20 && okA(T) && !(t.match(/1\/\d of/g) || [])[1]) { const PW = { 2: 'halves', 3: 'thirds', 4: 'fourths', 5: 'fifths' }[d] || 'parts', D = x => Object.assign({ look: 'plates', R: d, C: v, trk: 1 }, x), no = /^no\b/i.test(yn || '');
        return mk('whole', ['The whole =', String(T)], [{ say: `${Y(v)} is only 1 part. There are ${O(d)} equal parts (${PW}).`, D: D({ show: 1 }), mv: [['pop', 'trk'], ['rows']], try: { ask: `${Y(v)} is only 1 part. The whole has [[${d}]] equal parts (${PW}).`, hint: `Think: how many ${PW} make 1 whole?` } }, { say: `Every part has the same: ${v}.`, D: D({ col: 'row' }), mv: [['rows', '', { from: 1 }]], try: ARR.try.rows(D({ col: 'row', trk: 0 }), `Make all ${Y(d)} parts. Every part has ${Y(v)}. Tap + to add a part.`, { from: 1 }) }, { say: `${d} parts of ${v}: ${d} × ${v} = ${A(T)}.${no ? `<br>The answer is ${A('No')}.` : ''}` + end(`All the ${PW} together make the whole.`, `${B(d)} parts of ${B(v)} make ${B(T)}.`), D: D({ col: 'row', head: { t: `${d} × ${v} = ${T}`, k: 'a' } }), mv: [['count'], ['in', 'head']] }]); }
    }
    /* 4 groups that are the same or not */
    const same = (g, x) => { if (/fraction|\d\/\d/i.test(t)) return null; const ok = g.every(v => v === g[0]), n = g.length, F = [...new Set(g)], odd = !ok && F.map(v => [v, g.filter(y => y === v).length]).sort((a, b) => a[1] - b[1])[0], w1 = x.word ? x.word(ok) : ok ? 'Yes' : 'No'; if (g.some(v => v > 12) || n < 2 || n > 10) return null; if (yn && !x.word && /^yes|^true/i.test(yn) !== ok) return null; const D = y => Object.assign({ look: 'plates', R: n, C: Math.max(...g), gs: g }, y), tk = (k, h) => g.map((v, i) => ({ t: String(v), k: h ? (ok ? 'a' : v === odd[0] ? 'o' : 'g') : k }));
      return mk('equalq', [x.ask || 'Equal groups?', w1], [{ say: 'Equal groups have the same number in each group.', D: D({ tot: g.map(() => ({ t: '?', k: 'q' })) }), mv: [['pop', 'trk']] }, { say: `Count each group: ${lst(g.map(String))}.`, D: D({ col: 'row', tot: tk('n') }), mv: [['count']] }, { say: (ok ? `Every group has ${B(g[0])}. ` : F.length === 2 && odd[1] === 1 ? `One group has ${O(odd[0])}, not ${GR(F.find(v => v !== odd[0]))}. ` : 'The numbers are not all the same. ') + `${A(w1)}.` + (x.more ? x.more(ok) : '') + end(ok ? 'It is fine if the groups look different.' : 'Every group needs the same number.', ok ? `${B(n)} equal groups of ${B(g[0])}.` : 'Not the same number. Not equal.'), D: D({ tot: tk('n', 1) }), mv: [['in', 'tot']] }]); };
    if ((m = t.match(/^are ((?:\d+, )+\d+ and \d+|\d+ and \d+) equal groups/i))) return same(TK.numsIn(m[1]), {});
    if (o.gs && /equal|same number/i.test(t) && !/altogether|draw|circle the picture|circle all/i.test(t)) { const un = /unequal/i.test(t), sy = t.match(/(\d+) equal groups of (\d+)/i); if (sy) { const g = o.gs, ok = g.length === +sy[1] && g.every(v => v === +sy[2]); if (!yn || /^(yes|true)/i.test(yn) === ok) return same(g, { word: () => ok ? 'True' : 'False', more: () => ok ? '' : `<br>There are ${B(g.length)} groups of ${B(g[0])}.` }); } else if (!/says/i.test(t) || yn) { const eqg = o.gs.every(v => v === o.gs[0]); if (!(at && un && /unequal/i.test(at) === eqg)) return same(o.gs, un && !/yes\W+no/i.test(t) ? { word: ok => ok ? 'Equal' : 'Unequal' } : /look different, so they are unequal/i.test(t) ? { word: ok => ok ? 'No' : 'Yes', ask: 'Unequal?' } : {}); } }
    // two amounts: 4 groups of 2 and 2 groups of 4, 5 + 5 = 2 + 2 + 2 + 2 + 2
    { let q = null; if ((m = t.match(/(\d+) groups of (\d+)\. (\d+) groups of (\d+)\..*same number/i))) q = [[`${m[1]} groups of ${m[2]}`, m[1] * m[2], +m[1], +m[2]], [`${m[3]} groups of ${m[4]}`, m[3] * m[4], +m[3], +m[4]]]; else if ((m = t.match(/["“]((?:\d+ \+ )+\d+) = ((?:\d+ \+ )+\d+)\.?["”]/))) { const z = [m[1], m[2]].map(e => [e, evalX(e), TK.numsIn(e).length, TK.numsIn(e)[0], TK.numsIn(e)]); if (z.every(e => e[4].every(v => v === e[3]))) q = z; }
      if (q && q.every(z => z[2] <= 10 && z[3] <= 10)) { const ok = q[0][1] === q[1][1], v = /true/i.test(t) ? (ok ? 'True' : 'False') : ok ? 'Yes' : 'No'; if (!yn || yn.toLowerCase() === v.toLowerCase()) { const pw = z => ({ look: 'plates', R: z[2], C: z[3], col: 'row', head: { t: z[0], k: 'y' }, tot: Array.from({ length: z[2] }, (_, i) => ({ t: String((i + 1) * z[3]), k: 'n' })) }); return mk('both', ['Same total?', v], [{ say: `Look at ${Y(q[0][0])}. Count: ${O(q[0][1])}.`, D: pw(q[0]), mv: [['rows'], ['count']] }, { say: `Look at ${Y(q[1][0])}. Count: ${GR(q[1][1])}.`, D: pw(q[1]), mv: [['rows'], ['count']] }, { say: `${q[0][1]} and ${q[1][1]}: ${ok ? 'the same' : 'not the same'}. ${A(v)}.` + end(ok ? 'The groups are different. The total is the same.' : 'The totals are different.', ok ? `Both make ${B(q[0][1])}.` : 'Not the same total.'), D: { look: 'table', rows: q.map(z => [{ t: z[0], k: 'y' }, { t: `= ${z[1]}`, k: 'a' }]) }, mv: [['pop', 'c0,c1']] }]); } } }
    if (o.gs && /count the groups/i.test(t) && /each group/i.test(t) && o.gs.every(v => v === o.gs[0]) && o.gs[0] && o.gs.length > 1 && o.gs.length <= 12) { const n = o.gs.length, k = o.gs[0], D = x => Object.assign({ look: 'plates', R: n, C: k }, x); if (okA(n) && okA(k)) return mk('tellg', ['Groups, in each:', `${n}, ${k}`], [{ say: `Touch each group. Count: ${Array.from({ length: n }, (_, i) => i + 1).join(', ')}.`, D: D({ tot: Array.from({ length: n }, (_, i) => ({ t: String(i + 1), k: 'n' })) }), mv: [['count']] }, { say: `Now look in 1 group. Count: ${Array.from({ length: k }, (_, i) => i + 1).join(', ')}.`, D: D({ lit: 1 }), mv: [['light', 'dots']] }, { say: `There are ${A(n)} groups. ${A(k)} in each group.` + end('Every group has the same number.', `${B(n)} groups of ${B(k)}.`), D: D({ col: 'row', head: { t: `${n} groups of ${k}`, k: 'a' } }), mv: [['in', 'head']] }]); }
    if (/draw the missing group/i.test(t) && (m = at.match(/(\d+) groups with (\d+)/)) && m[1] <= 10 && m[2] <= 12) { const n = +m[1], k = +m[2], g = Array(n - 1).fill(k).concat(0), D = x => Object.assign({ look: 'plates', R: n, C: k }, x); return mk('missg', ['Groups:', `${n} groups of ${k}`], [{ say: 'Count the groups that are full. One plate is empty.', D: D({ gs: g, trk: 1, tot: g.map(v => v ? { t: String(v), k: 'n' } : { t: '?', k: 'q' }) }), mv: [['count']] }, { say: `Each group has ${O(k)}. Put ${O(k)} on the empty plate too.`, D: D({ tot: Array(n).fill(0).map(() => ({ t: String(k), k: 'n' })) }), mv: [['rows', '', { from: n - 1 }]] }, { say: `Now there are ${A(n)} groups of ${A(k)}.` + end('Equal groups have the same number.', `${B(n)} equal groups of ${B(k)}.`), D: D({ col: 'row', head: { t: `${n} groups of ${k}`, k: 'a' } }), mv: [['in', 'head']] }]); }
    if (o.G && (m = t.match(/^draw (\d+) \w+ on each plate/i)) && m[1] <= 10 && o.G > 1 && o.G <= 10) { const n = o.G, k = +m[1], D = x => Object.assign({ look: 'plates', R: n, C: k, trk: 1 }, x); return mk('oneach', ['On each plate:', String(k)], [{ say: `Look at the ${n} plates. Each plate gets ${Y(k)}.`, D: D({ show: 0 }), mv: [['pop', 'trk']] }, { say: `Draw ${O(k)} on the first plate. Count them.`, D: D({ show: 1, tot: [{ t: String(k), k: 'n' }] }), mv: [['rows']] }, { say: `Do the same on every plate: ${A(k)} on each.` + end('Every plate has the same number.', `${B(k)} on each plate.`), D: D({ col: 'row', tot: Array(n).fill(0).map(() => ({ t: String(k), k: 'a' })) }), mv: [['rows', '', { from: 1 }]] }]); }
    /* 5 a division by a 2-digit number, and what to do with the rest */
    if (asks.length < 2 && (m = t.match(/(\d[\d,]*) ÷ (\d+)(?! ?=? ?\d* ?[×+−])/)) && !/true.*true|circle all|which/i.test(t) || (m = at.match(/(\d[\d,]*) ÷ (\d+) = \d+ r \d+/))) { const N = evalX(m[1]), d = +m[2], q = Math.floor(N / d), r = N - q * d; if (d > 1 && (d > 12 || N > 100) && q > 9 && q < 1000 && N < 100000 && Number.isInteger(N)) {
      const ps = [...String(q)].map((c, i, z) => +c * 10 ** (z.length - 1 - i)).filter(Boolean), rows = []; let left = N; ps.forEach(p => { left -= p * d; rows.push([p, p * d, left]); }); const up = /round up|so \d+ (?:tables|boxes|packs|\w+)/i.test(at) && an.includes(q + 1), claim = t.match(/= (\d+) r (\d+)/), wrong = claim && (+claim[1] !== q || +claim[2] !== r); if (!claim && at && !an.includes(up ? q + 1 : q)) return null; if (claim && yn && /^(true|yes)/i.test(yn) === !!wrong) return null;
      const pay = up && (m = at.match(/(\d+) × (\d+) = (\d+)/)) && +m[1] === q + 1 ? [+m[2], (q + 1) * +m[2]] : null, story = !/÷/.test(t), po = !claim && !up && at.match(new RegExp(`\\b${q} ([+−×]) (\\d+) = (\\d+)`)), hd = [{ t: 'Groups', k: 't' }, { t: 'Used', k: 't' }, { t: 'Left', k: 't' }], D = (k, f) => ({ look: 'table', rows: [hd].concat(rows.map((x, i) => i < k ? [{ t: `${n0(x[0])} × ${d}`, k: 'o' }, { t: n0(x[1]), k: 'n' }, { t: n0(x[2]), k: 'g' }] : [{ t: '?', k: 'q' }, { t: '?', k: 'q' }, { t: '?', k: 'q' }]), [[f ? { t: `${n0(q)}${r ? ` r ${r}` : ''}`, k: po || up ? 'n' : 'a' } : { t: `${n0(N)} ÷ ${d}`, k: 'y' }]]), keep: [hd].concat(rows.map(x => [{ t: `${n0(x[0])} × ${d}`, k: 'o' }, { t: n0(x[1]), k: 'n' }, { t: n0(x[2]), k: 'g' }]), [[{ t: `${n0(N)} ÷ ${d}`, k: 'y' }]]) });
      const L = [{ say: `${story && (m = at.match(/(\d+) ÷/) && t.match(/(\d+) \w+ and (\d+)/)) && +m[1] + +m[2] === N ? `First add: ${m[1]} + ${m[2]} = ${N}.<br>` : ''}How many groups of ${Y(d)} are in ${Y(n0(N))}? Take away big groups first.`, D: D(0), mv: [['pop', 'c0,c1', { gap: 80 }]] }]; let pv = N; rows.forEach((x, i) => { L.push({ say: `${n0(x[0])} × ${d} = ${O(n0(x[1]))}.<br>${n0(pv)} − ${n0(x[1])} = ${GR(n0(x[2]))} left.`, D: D(i + 1), mv: [['pop', `c${i + 1}_0.,c${i + 1}_1.,c${i + 1}_2.`]] }); pv = x[2]; });
      const sum = ps.length > 1 ? `${ps.map(n0).join(' + ')} = ${n0(q)}. ` : '', fin = up ? `${sum}${r} are left, so we need 1 more: ${A(n0(q + 1))}.${pay ? `<br>${q + 1} × ${pay[0]} = ${A(n0(pay[1]))}.` : ''}` : claim ? `${sum}${n0(N)} ÷ ${d} = ${A(`${n0(q)}${r ? ` r ${r}` : ''}`)}.<br>${A(wrong ? 'False' : 'True')}.` : story ? `${sum}${r} left do not fill one more. ${A(n0(q))}.` : `${sum}${n0(N)} ÷ ${d} = ${A(`${n0(q)}${r ? ` r ${r}` : ''}`)}.`;
      L.push({ say: (po ? `${sum}${n0(N)} ÷ ${d} = ${B(n0(q))}.<br>Then ${q} ${po[1]} ${po[2]} = ${A(po[3])}.` : fin) + end(up ? 'The ones left over need a place too.' : r ? `${r} is less than ${d}, so we stop.` : 'None are left over.', up ? `Some are left. Add ${B(1)} more.` : 'Take away groups. See what is left.'), D: D(rows.length, 1), mv: [['in', `c${rows.length + 1}_0.`]] });
      return mk('longdiv', [po ? `${n0(N)} ÷ ${d} ${po[1]} ${po[2]} =` : claim ? 'True or false?' : up ? pay ? 'Cost:' : 'We need:' : `${n0(N)} ÷ ${d} =`, up ? `${pay ? n0(pay[1]) : n0(q + 1)}` : po ? po[3] : !r ? n0(q) : claim ? (wrong ? 'False' : 'True') : `${n0(q)} r ${r}`], L); } }
    /* 6 area and perimeter, half of a rectangle, the volume of a box */
    if ((m = t.match(/(\d+) ?(cm|m|in|ft)? ?(?:×|by|x) ?(\d+) ?(?:cm|m|in|ft)? ?(?:×|by|x) ?(\d+) ?(cm|m|in|ft)/)) && /volume/i.test(t)) { const [a, b, c] = [+m[1], +m[3], +m[4]], v = a * b * c, u = m[5]; if (okA(v) && a <= 12 && b <= 10 && c <= 6) { const D = x => Object.assign({ look: 'layers', C: a, R: b, L: c }, x), k = i => ({ t: n0((i + 1) * a * b), k: 'n' }), Ls = Array.from({ length: c }, (_, i) => i); return mk('volume', ['Volume =', `${v} cubic ${u}`], [{ say: `Fill the bottom with 1 ${u} cubes. This is ${O('1 layer')}: ${b} rows of ${a}.`, D: D({ show: 1 }), mv: [['pop', 'ly']] }, { say: `${a} × ${b} = ${O(a * b)} cubes in 1 layer.`, D: D({ show: 1, tot: [k(0)] }), mv: [['in', 'tot0']] }, { say: `The box is ${Y(c)} ${u} tall: ${c} layers.`, D: D({ tot: Ls.map(k) }), mv: [['pop', 'ly']] }, { say: `${c} × ${a * b} = ${A(v)}. The volume is ${A(`${v} cubic ${u}`)}.` + end(`Every layer has the same number of cubes.`, `${B(c)} layers of ${B(a * b)} make ${B(v)}.`), D: D({ tot: Ls.map(k), cap: { t: `${c} × ${a * b} = ${v}`, k: 'a' } }), mv: [['in', 'cap']] }]); } }
    const wAt = new RegExp(`(\\d+) ?(cm|m|in|ft)\\D{0,3}(\\d+) ?\\2`); if (/area and the perimeter/i.test(t) && (m = pt.match(wAt) || at.match(/Area: (\d+)( ×) (\d+)/))) { const c = Math.max(+m[1], +m[3]), r = Math.min(+m[1], +m[3]), u = m[2] === ' ×' ? (t.match(/square (cm|m|in|ft)/) || [0, 'cm'])[1] : m[2], a = c * r, p = 2 * (c + r); if (okA(a) && okA(p) && c <= 20) { const D = x => Object.assign({ look: 'tiles', R: r, C: c, cl: { t: `${c} ${u}`, k: 'y' }, rl: { t: `${r} ${u}`, k: 'y' } }, x); return mk('areaper', ['Area, perimeter:', `${a}, ${p}`], [{ say: `Area is the squares inside. ${r} rows of ${c}.`, D: D({ col: 'row' }), mv: [['rows']] }, { say: `${c} × ${r} = ${B(a)}. The area is ${B(a)} square ${u}.`, D: D({ col: 'row', cap: { t: `Area: ${c} × ${r} = ${a}`, k: 'n' } }), mv: [['in', 'cap']] }, { say: `Perimeter is the way around: ${c} + ${r} + ${c} + ${r} = ${B(p)}.`, D: D({ lit: 0, cap: { t: `${c} + ${r} + ${c} + ${r} = ${p}`, k: 'n' } }), mv: [['draw', 'edge'], ['in', 'cap']] }, { say: `Area: ${A(`${a} square ${u}`)}. Perimeter: ${A(`${p} ${u}`)}.` + end('Area covers. Perimeter goes around.', 'Area inside. Perimeter around.'), D: D({ col: 'row', cap: { t: `Area ${a}, perimeter ${p}`, k: 'a' } }), mv: [['in', 'cap']] }]); } }
    if ((m = t.match(/rectangle is (\d+) square (cm|m|in)\. The triangle is half/i)) && window.AwsajPoly && AwsajPoly.figScene && okA(m[1] / 2)) { ARR.looks.fig = AwsajPoly.figScene; const N = +m[1], C = N % 5 === 0 ? 5 : N % 4 === 0 ? N / 4 > 8 ? 8 : N / 4 : N / 2, R = N / C, rc = [[0, 0], [C, 0], [C, R], [0, R]], D = (e, c) => ({ look: 'fig', F: [{ W: C, H: R, ox: 0, oy: 0, g: { C, R }, els: e, cap: c || null }], keep: { lab: 1 } }), t1 = [[0, 0], [C, R], [0, R]], t2 = [[0, 0], [C, 0], [C, R]]; if (Number.isInteger(R)) return mk('half', ['Area =', `${N / 2} square ${m[2]}`], [{ say: `The rectangle is ${Y(N)} square ${m[2]}.`, D: D([{ m: 'p', t: 'poly', v: rc, k: 's', op: 0.6 }]), mv: [['pop', 'p']] }, { say: `The line cuts it into ${O(2)} triangles. They are the same size.`, D: D([{ m: 'p1', t: 'poly', v: t1, k: 'o' }, { m: 'p2', t: 'poly', v: t2, k: 'g' }]), mv: [['pop', 'p']] }, { say: `Half of ${N}: ${N} ÷ 2 = ${A(N / 2)} square ${m[2]}.` + end('The 2 triangles make the rectangle.', `Half of ${B(N)} is ${B(N / 2)}.`), D: D([{ m: 'p1', t: 'poly', v: t1, k: 'a' }, { m: 'p2', t: 'poly', v: t2, k: 'n' }], { t: `${N} ÷ 2 = ${N / 2}`, k: 'a' }), mv: [['in', 'cap']] }]); }
    /* 7 write a multiplication for a number */
    if ((m = t.match(/answer is (\d+)\. write (?:a|\d) multiplications?/i))) { const N = +m[1], f = facOf(N).filter(x => x > 1 && x * x <= N).pop() || 1, q = N / f, two = /write 2/i.test(t), D = (R, C, x) => Object.assign({ look, R, C, col: 'row' }, look === 'plates' ? { head: { t: `${R} groups of ${C}`, k: 'y' } } : { rl: { t: `${R} rows`, k: 'y' }, cl: { t: `${C} in each row`, k: 'y' } }, x), g = look === 'plates' ? 'groups' : 'rows', L = [{ say: `We need ${Y(N)} in all. Try ${f} equal ${g}.`, D: D(f, q, { show: 1 }), mv: [['rows']] }, { say: `Put ${q} in each. ${f} ${g} of ${q} is ${N}.`, D: D(f, q), mv: [['rows', '', { from: 1 }]] }]; if (two) L.push({ say: `Now turn it: ${q} ${g} of ${f}. It is ${N} too.`, D: D(q, f), mv: [['rows']] }); L.push({ say: `${A(`${f} × ${q}`)} = ${N}${two ? ` and ${A(`${q} × ${f}`)} = ${N}` : ''}.` + end('Other pairs work too. Check the total.', `${B(f)} times ${B(q)} is ${B(N)}.`), D: two ? D(q, f, { cap: { t: `${f} × ${q} and ${q} × ${f}`, k: 'a' } }) : D(f, q, { cap: { t: `${f} × ${q} = ${N}`, k: 'a' } }), mv: [['in', 'cap']] }); return mk('writemul', [`${N} =`, `${f} × ${q}`], L); }
    /* 8 the same sum said another way: 4 × 5 L, 6 packs of 50, 3 children share 63 */
    const go = (kind, a, b, x) => { const G = Object.assign({ kind, a, b, R: a, C: b, T: a * b, pre: [], post: [], rem: 0, u: 'r', end: a * b }, x); return okA(G.end) ? ARR.plan(G, { look: G.look || look }) : null; };
    if (!/true|false|says|circle|double (?:=|\[)/i.test(t)) {
      if ((m = t.match(/(\d+) × (\d+) =/)) && /litres|volume|total|\bL\b/i.test(P.text) && m[1] <= 12 && m[2] <= 12) return go('mul', +m[1], +m[2]);
      if ((m = t.match(/(\d+) (rows|bags|boxes|plates|packs) (?:of|have) (\d+)\b.*?[.] .*?(\d+) \w+ (?:are |is )?(?:eaten|sold|gone|used|broken)|(\d+) (?:rows|bags|boxes|plates|packs) of (\d+)\b.*? (?:eats|sells|gives away|loses) (\d+)/i)) && /left/i.test(t)) { const a = +(m[1] || m[5]), b = +(m[3] || m[6]), c = +(m[4] || m[7]); if (a <= 12 && b <= 12 && c < a * b) return go('mul', a, b, { post: [{ a: a * b, op: '-', b: c, r: a * b - c }], end: a * b - c }); }
      if ((m = t.match(/share (\d+) \w+ (?:onto|between|into) (\d+) (?:plates|bags|boxes|groups)/i)) && m[1] % m[2] === 0 && m[2] <= 10) return go('div', +m[1], +m[2], { R: +m[2], C: m[1] / m[2], T: +m[1], by: 'share', end: m[1] / m[2] });
      if ((m = t.match(/each (?:pack|box|bag|bottle)\w* (?:has|holds) (\d+)/i)) && m[1] <= 100) { const u = `${m[1]}`, r = t.replace(/ L\b/g, '').match(new RegExp(`(?<!\\d)((?:${u} ?){2,})(?!\\d)`)), k = r ? r[1].replace(/ /g, '').length / u.length : an.length ? an[an.length - 1] / +u : 0; if (Number.isInteger(k) && k > 1 && k <= 12) return go('mul', k, +u, +u > 20 ? { look: 'plates' } : {}); }
      if ((m = t.match(/\band (?:his|her|their) (\d+) friends share (\d+)/i)) && m[2] % (+m[1] + 1) === 0) { const k = +m[1] + 1; return go('div', +m[2], k, { R: k, C: m[2] / k, T: +m[2], by: 'share', end: m[2] / k, look: 'plates' }); }
      if ((m = t.match(/^double (\d+)\b/i) || t.match(/\bdouble (\d+)/i)) && m[1] <= 20) return go('double', 2, +m[1]) || go('mul', 2, +m[1]);
      if ((m = t.match(/^(?:find |draw a picture to show |★ )?(\d+) × (\d+)\b ?=? ?/i)) && t.length < 60 && m[1] <= 12 && m[2] <= 12) return go('mul', +m[1], +m[2]);
      if ((m = t.match(/(\d+) rows of (\d+)/i)) && m[1] <= 12 && m[2] <= 12 && t.length < 60) return go('mul', +m[1], +m[2]);
      if ((m = t.match(/^((?:\d+ \+ )+\d+) =/)) && t.length < 50) { const v = TK.numsIn(m[1]); if (v.length > 1 && v.every(x => x === v[0]) && v[0] <= 12) return go('mul', v.length, v[0]); }
    }
    return null;
  }

  // an L shape with its sides: the picture's own rectangles (grid.js, AwsajPoly)
  const lshape = ARR.lshape = P => { const G = window.AwsajPoly; try { return G && G.plan && !/circle|true or false/i.test(P && P.text || '') && /L shape|area of each part|split the shape|find the area\. (?:split|each square|whole)|area of (?:the|this) shape\.|missing length.*find the area|split it another way/i.test(P && P.text || '') ? G.plan(P) : null; } catch (e) { return null; } };
  /* steps told as a list (showmore.js, tk/more/array.js): _p = { st: [{ s: words, D: the picture, mv: what moves }], end: the last
     step with why and echo, eq: [question, answer] }, or { G: a goal for ARR.plan, look }. In the words {y:} {o:} {g:} are colored numbers, {a:} the answer, {b:} bold, | a new line */
  ARR.told = p => {
    if (p.G) return ARR.plan(Object.assign({ pre: [], post: [], rem: 0, u: 'r' }, p.G), { look: p.look || 'dots', split: p.split });
    ARR.looks = Object.assign(ARR.looks || {}, { table: tableScene, chain: chainScene, layers: layerScene }); if (window.AwsajPoly && window.AwsajPoly.figScene) ARR.looks.fig = window.AwsajPoly.figScene;
    const fx = h => h.replace(/(\d+)\/(\d+)/g, (m, n, d) => TK.util.fracHTML(n, d)), w = t => fx(esc(t).replace(/\{([yogab]):([^{}]*)\}/g, (m, k, v) => k === 'b' ? `<b>${v}</b>` : `<span class="dm-${k}">${v}</span>`).replace(/ ?\| ?/g, '<br>')), L = p.st.concat(p.end);
    return { kind: 'told', eq: p.eq ? ARR.oneLine(d => fx(`<b>${esc(p.eq[0])}</b> ${TK.EQ.a(p.eq[1], d)}`)) : null, steps: ARR.steps(L.map(x => ({ say: w(x.s) + (x.why ? TK.EQ.end(w(x.why), w(x.echo)) : ''), D: x.D, mv: x.mv }))) };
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
      if (!ctx.start) return null; if (ctx.loaded && ctx.loaded._p) return ARR.told(ctx.loaded._p); const S0 = JSON.parse(ctx.start), R = S0.r, C = S0.c;
      let G = null; try { G = ARR.goal(P, R, C, R * C); } catch (e) { G = null; }
      return (G && ARR.plan(G, { look: G.kind === 'area' ? 'tiles' : 'dots', split: S0.split })) || (G || ARR.known(P) || !ARR.asks(S0, P) ? null : arrDemo(ctx, P)) || lshape(P) || ARR.more(P, { look: 'dots' });
    },
    // the array is the wrong size for its problem: the problem's own rows and columns (5 + 5 + 5 on a 2 by 10 array)
    fromProb(cfg, P) { return cfg._p ? cfg : ARR.fitCfg(cfg, P); },
    // two 2-digit sides belong on the area model; a perimeter belongs on grid paper (walk round the edge)
    redirect(c, P) {
      const r = num(c.rows, NaN), k = num(c.cols, NaN); if (!P || c._p) return null;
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
