/* Kit tool: tenframe (Ten frame, five frame, double ten frame, more frames). Key and setup keys as before:
   { k: 'tenframe', count | n, count2, frames, five: true }.
   count fills the boxes in order with red counters; count2 adds yellow counters (a second number): in the second frame when
   count is 10 or less (8 + 7 on a double ten frame), else straight after count (13 + 7 = 20); frames: 1 keeps both numbers in
   one frame (3 + 2 in a ten frame); five: true is a five frame (and its count2 goes in the same frame). frames 3-10 (or a
   count over 20) draw one ten frame per 10, two to a row. With no set-up: one empty ten frame (the old slide piece).
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap an empty box = a counter; tap a counter = flip it red /
   yellow; drag a counter to another box (onto a counter = swap), drag it off the tool = take it away. Under the picture:
   Counters − / + (hold to go faster); behind the gear: New counters Red | Yellow, Five frame | Ten
   frame, Frames − / +, Fill every frame, Empty every frame. Show steps: count in fives, then how many more make 10. */
(function () {
  'use strict';
  const CW = (ctx, w) => window.AwsajSlide && ctx.sl ? window.AwsajSlide.label(ctx, w) : w;      // a color word: the slide's color (tk/slidecolors.js)
  const TK = window.AwsajTK, W1 = window.AwsajW1; if (!TK || !W1) return;
  const { clamp, int, num, icon, NS, P2S, R2S, elC, ellipse, HELPBTN, pt, size } = TK.util;
  const B = 84, GX = 48, GY = 70, BW = 190;
  const N = s => s.f.filter(Boolean).length, NC = (s, c) => s.f.filter(x => x === c).length;
  const per = s => s.five ? 5 : 10;
  function geo(s) {
    const z = per(s), cols = s.nf > 1 ? (s._cols || 2) : 1, rows = Math.ceil(s.nf / cols), fw = 5 * B, fh = (s.five ? 1 : 2) * B;
    // one frame has no label under it (the tab's title names it): the frame fills the picture (Tim, 4 Dec)
    // Show me take-away (tool audit redesign 1, Tim 11 Dec): a label under each frame ("2 gone", "7 left") and a number bond on the right
    const lab = (s.nf > 1 && !s._sm) || !!s.tag, bw = s.bond || s.br ? BW : 0;
    const gy = lab ? GY : s.nf > 1 ? 34 : 0, W = cols * fw + (cols - 1) * GX + 16 + bw, H = rows * (fh + gy) - (!lab && s.nf > 1 ? gy : 0) + (lab ? 4 : 0) + 16;
    const F = fi => [8 + (fi % cols) * (fw + GX), 8 + Math.floor(fi / cols) * (fh + gy)];
    const box = i => { const fi = Math.floor(i / z), j = i % z, [x, y] = F(fi); return [x + (j % 5) * B, y + Math.floor(j / 5) * B, B, B]; };
    return { z, cols, rows, fw, fh, W, H, F, box, bx: cols * fw + (cols - 1) * GX + 16 };
  }
  function boxAt(s, G, x, y) { for (let i = 0; i < s.f.length; i++) if (W1.inRect(G.box(i), x, y)) return i; return -1; }
  const words = (n, c) => `${n} ${c === 2 ? 'yellow' : 'red'} counter${n === 1 ? '' : 's'}`;

  /* Show me (M18): the problem's own numbers on the frame, one move a step. Sums within 20 (+ and −, a missing part),
     "1 more / less than", "double 3", "the whole is 5, one part is 2", "8 ... 3 were taken away", and "count / how many"
     with the counters loaded in order. Parts are colored on the counters (orange, green, purple) like in the words; the
     answer is blue. Anything else: null (the tool stays in Try it). */
  const DC = { o: '#e07a1f', g: '#1e8a4c', p: '#7b4fd1', a: '#1857b8' };
  const SP = (c, x) => `<span class="dm-${c}">${x}</span>`, PL = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;
  const ints = (...v) => v.every(x => Number.isInteger(x) && x >= 0);
  // the problem's sum: the frame's parser can glue the question's number onto the first number ("1" + "5 + 4 = 9" -> 15 + 4 = 9)
  function fixEx(ex) {
    if (!ex || (ex.op !== '+' && ex.op !== '-')) return null;
    const f = (a, b) => ex.op === '+' ? a + b : a - b, s = String(ex.a);
    if (!/^\d+$/.test(s)) return null;
    for (let k = 0; k < s.length; k++) {
      const t = s.slice(k); if (t.length > 1 && t[0] === '0') continue; const a = +t;
      if (ex.miss === 'b') { if (!Number.isInteger(ex.r)) return null; const b = ex.op === '+' ? ex.r - a : a - ex.r; if (b >= 1) return { a, op: ex.op, b, r: ex.r, role: 'b' }; continue; }
      if (!Number.isInteger(ex.b)) return null;
      if (ex.r == null) return { a, op: ex.op, b: ex.b, r: f(a, ex.b) };
      if (f(a, ex.b) === ex.r) return { a, op: ex.op, b: ex.b, r: ex.r };
    }
    return null;
  }
  function problemOf(P, S0) {
    const text = String(P.text || '').replace(/Feedback[\s\S]*$/, ''), ans = P.ans || [], has = v => ans.some(x => Math.abs(x - v) < 1e-9);
    const nums = [NC(S0, 1), NC(S0, 2), N(S0)], fits = (...v) => v.some(x => nums.includes(x));
    const sum = (a, op, b, role, so) => { const r = op === '+' ? a + b : a - b; return ints(a, b, r) && b >= 1 && a <= 20 && r <= 20 && fits(a, b, r) ? { kind: 'sum', a, op, b, r, role, so } : null; };
    let m;
    if ((m = text.match(/whole is (\d+)\.?\s*one part is (\d+)(?!\d)/i))) { const w = +m[1], p = +m[2];
      return ints(w, p) && p <= w && w >= 1 && w <= 20 && fits(w, p, w - p) ? { kind: 'part', w, p, o: w - p } : null; }
    let ex = fixEx(P.ex);
    // the frame's parser misses a sum right after a full stop ("Complete.8 − 3 = 5"): read it here
    if (!P.ex && (m = text.match(/(\d+)\s*([+−–-])\s*(\d+)\s*=\s*(\d+)(?!\d)/))) ex = fixEx({ a: +m[1], op: m[2] === '+' ? '+' : '-', b: +m[3], r: +m[4] });
    if (ex) {
      // every number of the sum is an answer (fill in all three): the whole sum, unless the problem asks a question about a part
      const all3 = has(ex.a) && has(ex.b) && has(ex.r), ask = /how many|find/i.test(text);
      const role = ex.role || (!ans.length || (has(ex.r) && !(all3 && ask)) ? 'r' : has(ex.b) && !has(ex.a) ? 'b' : null);
      return role ? sum(ex.a, ex.op, ex.b, role) : null;
    }
    // 1 more and 1 less (round 2, Fable spec 12 Dec): "Write 1 less and 1 more than 15." (both), "1 less than 17 is",
    // "7 counters. 1 more." The start number must be on the loaded picture.
    const one = (n, w) => { const lo = n - 1, hi = n + 1;
      if (!Number.isInteger(n) || n < 1 || n > 20 || (w !== 'less' && hi > 20) || !fits(n)) return null;
      const want = w === 'both' ? [lo, hi] : [w === 'more' ? hi : lo];
      return ans.length && !want.every(has) ? null : { kind: 'one', n, w, r: w === 'less' ? lo : hi }; };
    if ((m = text.match(/\b1 (more|less) and 1 (?:more|less) than (\d+)(?!\d)/i))) return one(+m[2], 'both');
    if ((m = text.match(/(?<!\d)(\d+) (more|less) than (\d+)(?!\d)/i))) { const k = +m[1], n = +m[3], more = /more/i.test(m[2]);
      if (k === 1) return one(n, more ? 'more' : 'less');
      return k <= 10 ? sum(n, more ? '+' : '-', k, 'r', r => `So ${k} ${more ? 'more' : 'less'} than ${n} is ${r}.`) : null; }
    if ((m = text.match(/(?<![\d.])(\d+) [a-z]+\.\s*1 (more|less)\.(?!\s*than)/i))) return one(+m[1], m[2].toLowerCase());
    // double (round 2): "Double 6 =", "Show double 2." Not "Circle 2 cards that make a double" (no number)
    if ((m = text.match(/\bdouble (\d+)(?!\d)/i))) { const a = +m[1];
      return a >= 1 && a <= 10 && fits(a) && (!ans.length || has(2 * a)) ? { kind: 'double', a, r: 2 * a } : null; }
    if ((m = text.match(/(?<!\d)(\d+) [a-z ]+\.\s*(?:then )?(\d+) (?:were|was) taken away/i))) return sum(+m[1], '-', +m[2], 'r');
    if ((m = text.match(/start at (\d+)\.\s*add (\d+)(?!\d)/i))) return sum(+m[1], '+', +m[2], 'r');
    const n = N(S0), inOrder = n > 0 && S0.f.slice(0, n).every(Boolean);
    // how many more make 5 or 10 (round 2): the built a + ▢ = 10 plan (a five frame for 5). The counters: the words'
    // "3 counters", else the loaded picture (in order); both must agree.
    if ((m = text.match(/how many more (?:do (?:we|you) need )?(?:to )?makes? (5|10)\b/i))) {
      const r = +m[1], mt = text.match(/(?<![\d.])(\d+) [a-z]+\.\s*(?:find |circle |write )?how many more/i), a = mt ? +mt[1] : inOrder ? n : NaN;
      if (!Number.isInteger(a) || a < 1 || a >= r || (mt && n && a !== n) || (ans.length && !has(r - a))) return null;
      return sum(a, '+', r - a, 'b');
    }
    // count the counters (loaded in order, from the first box), up to 20; "seven =" (a number word) too
    if (P.ex || !inOrder || n > 20) return null;
    const wd = text.trim().toLowerCase().match(/^([a-z]+)\s*=?$/), wn = wd ? WORDS.indexOf(wd[1]) : -1;
    if (wd && wn >= 0) return wn === n && (!ans.length || has(n)) ? { kind: 'count', n } : null;
    if (!/count|how many|write the number/i.test(text) || /more|less|after|before|left|take|part|double|add|subtract|[+−=]|differen|compare|equal|bond|make|gap|empty|missing|how many [a-z ]*(?:red|yellow|blue|green)|(?:red|yellow|blue|green) (?:ones|counters)\?/i.test(text)) return null;
    if (S0.five && n > 5) return null;
    if (ans.length && !has(n)) return null;
    return { kind: 'count', n, cp: colorParts(text, n) };
  }
  const WORDS = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty'];
  // the picture: boxes for `need` counters (a five frame when the problem loaded one and it fits), every box empty
  // (five: a five frame whatever was loaded: "how many more make 5"). Numbers on counters (num) and blue rings (ring) cleared.
  function blank(S, S0, need, five) {
    five = (five || !!S0.five) && need <= 5; const z = five ? 5 : 10;
    S.five = five; S.nf = clamp(Math.ceil(Math.max(1, need) / z), 1, 10); S.f = new Array(S.nf * z).fill(0); S.col = {}; S.two = true; S.sel = null; S.num = {}; S.ring = {};
  }
  const put = (S, i, k, c, fv) => { for (let x = 0; x < k; x++) { S.f[i + x] = fv || 1; S.col[i + x] = DC[c]; } };
  const tint = (S, i, k, c) => { for (let x = 0; x < k; x++) if (S.f[i + x]) S.col[i + x] = DC[c]; };
  const take = (S, i, k) => { for (let x = 0; x < k; x++) { S.f[i + x] = 0; delete S.col[i + x]; } };
  // take away, and leave a dashed crossed ring in the part's color where each counter was (the class sees what went)
  const gone = (S, i, k, c) => { S.gone = S.gone || {}; for (let x = 0; x < k; x++) { if (S.f[i + x]) S.gone[i + x] = DC[c]; } take(S, i, k); };
  const tag = (S, fi, parts) => { S.tag = Object.assign({}, S.tag || {}, { [fi]: parts }); };
  const upto = (from, to, last) => { const L = []; for (let x = from; x <= to; x++) L.push(x === to && last ? SP('a', x) : String(x)); return L.join(', '); };
  // a kit job as this file's own problem (null: the kit draws it)
  function ownQ(J, C, S0) {
    const k = J.kind, n = N(S0), q = o => Object.assign(o, { J });
    if (k === 'sum' && J.role !== 'a' && !J.same && J.a <= 20 && J.r <= 20 && J.b >= 1 && (J.a >= 1 || J.op === '-')) return J.op === '+' && J.a <= 10 && J.b > 10 ? null : q({ kind: 'sum', a: J.a, op: J.op, b: J.b, r: J.r, role: J.role, so: () => C.so(J) });
    if (k === 'part' && J.w <= 20 && J.w >= 1) return q({ kind: 'part', w: J.w, p: J.p, o: J.r });
    if (k === 'double' && J.a >= 1 && J.a <= 10) return q({ kind: 'double', a: J.a, r: J.r });
    if (k === 'one' && J.n >= 1 && (J.w === 'less' ? J.n : J.n + 1) <= 20) return q({ kind: 'one', n: J.n, w: J.w, r: J.r });
    if (k === 'count' && !J.give && J.n >= 1 && J.n <= 20 && n === J.n && S0.f.slice(0, n).every(Boolean) && !(S0.five && n > 5)) return q({ kind: 'count', n });
    return null;
  }
  // the moves from the picture before to this one (tk/motion.js): counters that move, new ones 1 at a time, cross-outs, the count
  const snap = s => ({ f: s.f.slice(), gone: Object.assign({}, s.gone), num: Object.assign({}, s.num), ring: Object.assign({}, s.ring), tag: JSON.stringify(s.tag || {}), bond: !!s.bond, col: Object.assign({}, s.col), nf: s.nf });
  function anim(ctx) {
    const M = window.AwsajMotion, svg = ctx.v.box.querySelector('svg'), a = ctx._tf0, b = ctx._tf1; if (!M || !svg || !a || !b || a.nf !== b.nf || a.f.length !== b.f.length) return null;
    const G = geo(ctx.s), q = M.seq(svg), el = i => svg.querySelector(`[data-ctr="${i}"]`), at = i => G.box(i), gap = (n, x, t) => Math.min(x, t / Math.max(1, n));
    const nw = b.f.map((x, i) => x && !a.f[i] ? i : -1).filter(i => i >= 0), out = a.f.map((x, i) => x && !b.f[i] && !(b.gone && b.gone[i]) ? i : -1).filter(i => i >= 0), mv = nw.length && nw.length === out.length;
    if (b.bond && !a.bond) q.fade([svg.querySelector('.tf-bond')]);
    if (mv) nw.forEach((i, k) => { const [x, y] = at(i), [x0, y0] = at(out[k]); q.move(el(i), { dx: x0 - x, dy: y0 - y, with: k > 0, ms: 800 }); });
    else if (nw.length) q.appear(nw.map(el), { gap: gap(nw.length, 280, 2400) });
    const re = b.f.map((x, i) => x && a.f[i] && a.col[i] !== b.col[i] ? i : -1).filter(i => i >= 0); if (re.length) q.fade(re.map(el), { gap: gap(re.length, 140, 900) });
    const gn = Object.keys(b.gone || {}).filter(i => !(a.gone && a.gone[i]) && !b.f[i]).reverse(); if (gn.length) q.fade(gn.map(i => svg.querySelector(`[data-gone="${i}"]`)), { gap: gap(gn.length, 320, 2400) });
    const nm = Object.keys(b.num || {}).filter(i => !(a.num && a.num[i])).sort((x, y) => b.num[x] - b.num[y]); if (nm.length) q.appear(nm.map(i => svg.querySelector(`[data-tfn="${i}"]`)), { gap: gap(nm.length, 520, 5200) });
    if (a.tag !== b.tag) q.fade([...svg.querySelectorAll('.tf-tag')]);
    return q.play();
  }
  // no kit job: this file's own reading, only when the lesson's answer is the same
  function old(P, S0, C) {
    const Q = problemOf(P, S0); if (!Q || !C) return Q; const R = C.read(P), an = (R.at + ' ' + (R.ans || []).join(' ')).match(/\d+/g), v = Q.kind === 'count' ? Q.n : Q.role ? Q[Q.role] : Q.r != null ? Q.r : Q.o;
    if (!an && /\bhow many (?:now|are in|in the other)/i.test(R.q) || /\bfold\b|\bfewer\b|\border\b|\bmiddle\b|QR|\bstickers\b/i.test(R.q) || C.off({ kind: Q.kind, n: Q.n }, R)) return null;
    return an && !an.includes(String(v)) ? null : Q;
  }
  /* Try it, one step at a time: the steps where a hand does the work. Found from the picture before and after each step:
     put counters in (tap a box), take away or color (tap the counters), move counters to fill the first frame. At most 2 a problem. */
  const HD = () => TK.hand, inFr = (s, i) => Math.floor(i / per(s));
  function hands(d, S0) {
    if (!d || !HD()) return d; const cl = x => JSON.parse(JSON.stringify(x)), M = []; let S = cl(S0);
    d.steps.forEach((x, k) => {
      const A = cl(S); try { x.run && x.run(S); } catch (e) { return; } const Z = cl(S); if (!k) { A.f = Z.f.map(() => 0); A.col = {}; }
      const add = Z.f.map((c, i) => c && !A.f[i] ? i : -1).filter(i => i >= 0), off = A.f.map((c, i) => c && !Z.f[i] ? i : -1).filter(i => i >= 0), tin = Z.f.map((c, i) => c && A.f[i] && (Z.col || {})[i] !== (A.col || {})[i] ? i : -1).filter(i => i >= 0);
      const h = String(x.say).replace(/<span class="dm-(whyl|echo)">[\s\S]*$/, ''), w = HD().text(h.replace(/<br>/g, ' ')), one = n => n === 1; let m = null;
      const base = o => Object.assign({ k, A, Z, run: k ? null : x.run }, o);
      if (!k && /^Touch each counter once/.test(w) && add.length <= 14) m = base({ t: 'tint', ids: add, w: 3, n: add.length, col: Z.col[add[0]], ask: h, all: true });
      else if (/^(Count|Look|Here|A full|The top)/.test(w)) m = null;
      else if (add.length && off.length === add.length) m = base({ t: 'move', to: add, from: off, w: 4, n: add.length, col: (Z.col || {})[add[0]], ask: h.replace(/ Now there are 10\./, '') + (one(add.length) ? ' Tap it.' : ' Tap them.') });
      else if (add.length && !off.length) m = base({ t: 'add', ids: add, w: k ? 2.5 : 1, n: add.length, fv: Z.f[add[0]], col: (Z.col || {})[add[0]], ask: h.replace(/ That makes [\s\S]*$/, '') + (one(add.length) ? ' Tap a box.' : ' Tap the boxes.') });
      else if (off.length && !add.length) m = base({ t: 'take', ids: off, w: 3, n: off.length, col: (Z.gone || {})[off[0]] || DC.g, ask: h.replace(/ Now there are 10\./, '') + (one(off.length) ? ' Tap it.' : ' Tap them.') });
      else if (tin.length && /^One part|^Make \d/.test(w)) m = base({ t: 'tint', ids: tin, w: 3, n: tin.length, col: Z.col[tin[0]], ask: h + (one(tin.length) ? ' Tap it.' : ' Tap them.') });
      if (m) M.push(m);
    });
    const keep = M.filter(m => m.n <= HD().MAX).sort((a, b) => b.w - a.w || a.k - b.k).slice(0, 2);
    M.forEach(m => { if (!('try' in d.steps[m.k])) d.steps[m.k].try = keep.includes(m) ? tryOf(m) : /dm-a"/.test(d.steps[m.k].say) ? undefined : false; if (d.steps[m.k].try === undefined) delete d.steps[m.k].try; });
    d.steps.forEach(x => { if ('try' in x) return; const h = String(x.say).replace(/<span class="dm-(whyl|echo)">[\s\S]*$/, ''), bx = (z, c) => z.replace(new RegExp(`<span class="dm-[${c}]">(\\d+)</span>`, 'g'), '[[$1]]');
      if (/Split /.test(h)) x.try = { ask: bx(h.replace(/<span class="dm-o">(\d+)<\/span> needs/, '$1 needs'), 'opg') };
      else if (/^Count (the|what)[^:]*: 1, .*dm-a/.test(h)) x.try = { ask: bx(h.replace(/: 1, (\d+, )*/, ': '), 'a').replace(/\]\]\.(<br>|$)/, ']]$1') }; });
    d.steps.forEach(x => { if (!('try' in x)) { const a = HD().ask(x.say); if (a && a.includes('[[')) x.try = { ask: a }; } });
    return d;
  }
  const cN = n => `${n} counter${n === 1 ? '' : 's'}`;
  function tryOf(m) {
    const did = S => m.t === 'add' ? N(S) - N(m.A) : m.t === 'take' ? N(m.A) - N(S) : S.tm.on.length;
    return { move: true, ask: m.ask,
      start: S => { if (m.run) { m.run(S); if (m.t === 'add') S.f = S.f.map(() => 0); S.col = {}; S.tag = null; S.num = {}; S.ring = {}; } S.tm = { t: m.t, on: [], back: {} }; },
      next: c => nextOf(c.s, m),
      check: S => { const n = did(S); if (n === m.n) return true;
        if (!n) return m.t === 'add' ? 'Tap an empty box. A counter goes in.' : m.t === 'take' ? 'Tap a counter to take it away.' : m.t === 'move' ? 'Tap a counter. It moves to the first frame.' : 'Tap a counter.';
        return m.t === 'add' ? `You put in ${cN(n)}. Count again.` : m.t === 'take' ? `You took away ${cN(n)}. Count again.` : m.t === 'move' ? 'The first frame is not full yet.' : m.all ? 'Some counters are not touched yet.' : `You tapped ${cN(n)}. Count again.`; }, m };
  }
  // the box or counter with the dashed line: the next one to tap
  function nextOf(s, m) {
    if (m.t === 'add') { const Z = m.ids.map(i => inFr(s, i)), a = m.ids.find(i => !s.f[i]); return a != null ? a : s.f.findIndex((c, i) => !c && Z.includes(inFr(s, i))); }
    if (m.t === 'move') { const L = m.from.filter(i => s.f[i]); return m.to.some(i => !s.f[i]) && L.length ? L[L.length - 1] : -1; }
    if (m.t === 'take') { for (let i = s.f.length - 1; i >= 0; i--) if (s.f[i]) return i; return -1; }
    return s.f.findIndex((c, i) => c && !s.tm.on.includes(i));
  }
  function handDraw(ctx, G) {
    if (!HD() || !HD().on(ctx)) return; const s = ctx.s, t = ctx.dplan.steps[ctx.tr.k].try, m = t && t.m; if (!m) return; const T = [], nx = nextOf(s, m), Z = m.t === 'add' ? m.ids.map(i => inFr(s, i)) : [];
    const put = (i, k, l, f) => { const [x, y, w, h] = G.box(i), d = k === 'hit' ? 0 : 5; T.push({ q: 'c', i, b: [x + d, y + d, w - 2 * d, h - 2 * d], k, l, f }); };
    s.f.forEach((c, i) => {
      if (m.t === 'add') { if (!c && Z.includes(inFr(s, i))) put(i, i === nx ? 'plus' : 'hit', 'Put in 1 counter', () => { s.f[i] = m.fv; if (m.col) s.col[i] = m.col; }); else if (c && !m.A.f[i]) put(i, 'hit', 'Take it off', () => { s.f[i] = 0; delete s.col[i]; }); }
      if (m.t === 'take') { if (c) put(i, i === nx ? 'ring' : 'hit', 'Take it away', () => { s.tm.back[i] = [c, s.col[i]]; s.gone = s.gone || {}; s.gone[i] = m.col; s.f[i] = 0; delete s.col[i]; }); else if (s.tm.back[i]) put(i, 'hit', 'Put it back', () => { s.f[i] = s.tm.back[i][0]; if (s.tm.back[i][1]) s.col[i] = s.tm.back[i][1]; delete s.tm.back[i]; delete s.gone[i]; }); }
      if (m.t === 'tint' && c) { const on = s.tm.on.indexOf(i); put(i, i === nx ? 'ring' : 'hit', 'Counter', () => { if (on < 0) { s.tm.back[i] = s.col[i]; s.col[i] = m.col; s.tm.on.push(i); } else { if (s.tm.back[i]) s.col[i] = s.tm.back[i]; else delete s.col[i]; s.tm.on.splice(on, 1); } }); }
      if (m.t === 'move' && c) { const was = s.tm.back[i]; if (was != null) put(i, 'hit', 'Put it back', () => { s.f[was] = c; if (s.col[i]) s.col[was] = s.col[i]; s.f[i] = 0; delete s.col[i]; delete s.tm.back[i]; s.tm.on.pop(); });
        else if (inFr(s, i) === inFr(s, m.from[0])) put(i, i === nx ? 'ring' : 'hit', 'Move it', () => { const j = m.to.find(z => !s.f[z]); if (j == null) return false; s.f[j] = c; if (s.col[i] || m.col) s.col[j] = m.col || s.col[i]; s.f[i] = 0; delete s.col[i]; s.tm.back[j] = i; s.tm.on.push(j); }); }
    });
    HD().show(ctx, T);
  }
  function demo(ctx, P) { const d = demo0(ctx, P); return d && d.own ? hands(d, JSON.parse(ctx.start)) : d; }
  function demo0(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start); if (!Array.isArray(S0.f)) return null;
    // the counting kit reads the problem (every number sentence and story of the lessons); what the frame has no steps of its own
    // for (sharing, equal groups, pairs, 3 numbers, bigger numbers ...) is done with the kit's scenes on ten frames
    const C = window.AwsajCount, H = NC(S0, 1) && NC(S0, 2) ? { a: NC(S0, 1), b: NC(S0, 2) } : { n: N(S0) }, J = C ? C.jobs(P, H)[0] : null, Q = (J && ownQ(J, C, S0)) || (J ? null : old(P, S0, C));
    if (!Q) return J ? C.things(ctx, P, ['counter', 'counters'], null, { put: 'Put in', set: H }) : null;
    const steps = Q.kind === 'sum' ? (Q.op === '+' ? addSteps(Q, S0) : subSteps(Q, S0)) : Q.kind === 'part' ? partSteps(Q, S0)
      : Q.kind === 'double' ? doubleSteps(Q, S0) : Q.kind === 'one' ? oneSteps(Q, S0) : countSteps(Q, S0);
    if (!steps || steps.length < 2 || steps.length > 6) return null;
    // the end (Tim, 11 Dec): why the answer is right, and a Class echo with a rhyme to remember
    // across the ten the reason is the ten itself: that is what the frame is for
    const tenWhy = e => { const { a, b, r } = Q; if (Q.kind !== 'sum' || !/^Check/.test(e[0])) return e;
      return Q.op === '+' && a < 10 && b < 10 && r > 10 ? [`We made a full 10 first. 10 and ${r - 10} is easy to see: ${r}.`, e[1], e[2]] : Q.op !== '+' && a > 10 && a < 20 && r < 10 ? [`We stopped at 10 on the way. Taking away from 10 is easy.`, e[1], e[2]] : e; };
    const B = TK.EQ.b, endOf = () => {
      if (Q.kind === 'part') return [`The parts make the whole: ${Q.p} + ${Q.o} = ${Q.w}.`, `${Q.p} and ${B(Q.o)} make ${Q.w}.`, ''];
      if (Q.end) return Q.end;       // count, double, 1 more / 1 less: their steps set the Why and the Class echo
      const { a, b, r } = Q, ans = x => Q.role === 'b' ? (x === b ? B(x) : x) : (x === r ? B(x) : x);
      if (Q.op === '+') return [`Check: ${r} − ${b} = ${a}.`, `${ans(a)} and ${ans(b)} make ${ans(r)}.`, a < 10 && r > 10 ? '' : ''];
      return [`Check: ${r} + ${b} = ${a}.`, `${ans(a)} take away ${ans(b)} is ${ans(r)}.`, a > 10 && r < 10 ? '' : ''];
    }, en = tenWhy(Q.J && (Q.kind === 'sum' || Q.kind === 'part') ? C.end(Q.J) : endOf()), last = steps[steps.length - 1];
    steps[steps.length - 1] = Object.assign({}, last, { say: last.say + TK.EQ.end(en[0], en[1], en[2]) });
    steps.forEach((x, i) => { if (i) x.anim = anim; });
    if (Q.J) return { own: 1, eq: C.eq(Q.J), steps, hint: Q.kind === 'count' ? 'Touch each counter once. Count.' : Q.kind === 'sum' ? 'Now you try. Tap the boxes.' : 'Now you try it.', job: Q.J };
    const E = TK.EQ, eqOp = '<span class="eq-op">=</span>';
    const W = x => `<span class="eq-w">${x}</span>`;
    if (Q.kind === 'count') return { own: 1, eq: done => `${W('How many?')}${E.a(Q.n, done)}`, steps };
    if (Q.kind === 'double') return { own: 1, eq: done => `${W('Double')}${E.g(Q.a)}${eqOp}${E.a(Q.r, done)}`, steps };
    if (Q.kind === 'one') return { own: 1, eq: Q.w === 'both' ? done => `${W('1 less')}${E.a(Q.n - 1, done)}${E.g(Q.n)}${E.a(Q.n + 1, done)}${W('1 more')}`
      : done => `${W(`1 ${Q.w} than`)}${E.g(Q.n)}${W('is')}${E.a(Q.r, done)}`, steps };
    const eq = Q.kind !== 'sum' ? null : Q.role === 'b' ? done => `${E.g(Q.a)}${E.op(Q.op)}${E.a(Q.b, done)}${eqOp}${E.g(Q.r)}` : done => `${E.g(Q.a)}${E.op(Q.op)}${E.g(Q.b)}${eqOp}${E.a(Q.r, done)}`;
    return { own: 1, eq, steps };
  }
  const soSum = (Q, sg) => Q.so ? Q.so(SP('a', Q.r)) : Q.role === 'b' ? `So ${Q.a} ${sg} ${SP('a', Q.b)} = ${Q.r}.` : `So ${Q.a} ${sg} ${Q.b} = ${SP('a', Q.r)}.`;
  function addSteps(Q, S0) {
    const { a, b, r } = Q, so = soSum(Q, '+'), st = [];
    const one = r <= 10, z = one ? 10 : 20;
    if (Q.role === 'b') {      // a + ? = r: put in more to make r
      if (a <= 10 && r > 10 && a < 10) {
        const k = 10 - a, e = r - 10;
        st.push({ say: `Put in ${SP('o', a)} counter${a === 1 ? '' : 's'}.`, run: S => { blank(S, S0, 20); put(S, 0, a, 'o'); } });
        st.push({ say: `Make a ten. Put in ${SP('g', k)} more.`, run: S => { put(S, a, k, 'g', 2); } });
        st.push({ say: `Put in ${SP('p', e)} more to make ${SP('y', r)}.`, run: S => { put(S, 10, e, 'p', 2); } });
        st.push({ say: `${SP('g', k)} and ${SP('p', e)} make ${SP('a', b)}.<br>${so}`, run: () => {} });
        return st;
      }
      if (b > 10) return null;
      // a + ▢ = 5: a five frame (round 2, Fable spec 12 Dec: "how many more make 5")
      st.push({ say: `Put in ${SP('o', a)} counter${a === 1 ? '' : 's'}.`, run: S => { blank(S, S0, one ? (r <= 5 ? 5 : 10) : 20, r === 5); put(S, 0, a, 'o'); } });
      if (!b) { st.push({ say: `That is all ${SP('y', r)}. No more to put in: ${SP('a', 0)}.<br>${so}`, run: () => {} }); return st; }      // "Count the green: ." had nothing to count
      st.push({ say: r === 10 || r === 5 ? `Fill the frame. That makes ${SP('y', r)}.` : `Put in more counters to make ${SP('y', r)}.`, run: S => { put(S, a, b, 'g', 2); } });
      st.push({ say: `Count the green: ${upto(1, b, true)}.<br>${so}`, run: S => { S.num = {}; for (let x = 0; x < b; x++) S.num[a + x] = x + 1; } });
      return st;
    }
    if (a > 10 && b > 10) return null;
    if (a < 10 && b > 10) return null;
    const pa = { say: `Put in ${SP('o', a)} counter${a === 1 ? '' : 's'}.`, run: S => { blank(S, S0, a > 10 || r <= 10 ? (r <= 5 ? 5 : r) : 20); put(S, 0, a, 'o'); } };
    st.push(pa);
    const at = r <= 10 || a >= 10 ? a : 10;       // b goes straight after a, or in the next frame
    st.push({ say: `Put in ${SP('g', b)} more.`, run: S => { put(S, at, b, 'g', 2); } });
    const cnt = b <= 3 ? `Count on from ${a}: ${upto(a + 1, r, true)}.` : '';
    if (r <= 10) {
      const why = r === 10 ? `The frame is full. ${SP('o', a)} and ${SP('g', b)} make ${SP('a', 10)}.` : cnt || `${SP('o', a)} and ${SP('g', b)} make ${SP('a', r)}.`;
      st.push({ say: `${why}<br>${so}`, run: () => {} });
    } else if (a >= 10 || b === 10) {
      const why = r === 20 ? `Both frames are full. 10 and 10 make ${SP('a', 20)}.` : cnt || `10 and ${r - 10} make ${SP('a', r)}.`;
      st.push({ say: `${why}<br>${so}`, run: () => {} });
    } else {                    // make a ten: fill the first frame from the second number, then add what is left
      const k = 10 - a, e = b - k;
      const p0 = st[0].run; st[0].run = S => { p0(S); S.br = 1; };
      st.push({ say: `${SP('o', a)} needs ${SP('p', k)} more to make 10. Split ${b} into ${SP('p', k)} and ${SP('g', e)}.`, run: S => { tint(S, 10 + e, k, 'p'); S.bond = { w: b, a: k, b: e, ca: 'p' }; } });
      st.push({ say: `Move ${SP('p', k)}. Now there are 10.`, run: S => { take(S, 10 + e, k); put(S, a, k, 'p', 2); } });
      st.push({ say: `10 and ${SP('g', e)} make ${SP('a', r)}.<br>${so}`, run: () => {} });
    }
    return st;
  }
  function leftWhy(r) {
    return r === 0 ? 'No counters are left.' : r <= 5 ? `Count what is left: ${upto(1, r, true)}.` : r < 10 ? `5 and ${r - 5} are left. That is ${SP('a', r)}.`
      : r === 10 ? `One full frame is left. That is ${SP('a', 10)}.` : r === 20 ? `Both frames are full: ${SP('a', 20)} are left.` : `10 and ${r - 10} are left. That is ${SP('a', r)}.`;
  }
  function subSteps(Q, S0) {
    const { a, b, r } = Q, so = soSum(Q, '−'), st = [];
    if (a < 1) return null;
    const two = a > 10;
    // the counters start red (no part color), so what is taken away shows in its own color, crossed out
    const start = S => { blank(S, S0, a <= 5 ? 5 : a); put(S, 0, a); S.br = two && b > a - 10 && a > 10 ? 1 : 0; S.gone = {}; S.tag = null; S.bond = null; if (two) tag(S, 0, [['10']]), tag(S, 1, [[String(a - 10)]]); };
    st.push({ say: `Put in ${SP('y', a)} counter${a === 1 ? '' : 's'}.`, run: start });
    if (Q.role === 'b') {      // a − ? = r
      st.push({ say: `Take away counters until ${SP('y', r)} ${r === 1 ? 'is' : 'are'} left.`, run: S => { gone(S, r, b, 'g'); if (a > 10 && r < 10) S.tag = {}; tag(S, a > 10 && r < 10 ? 0 : a > 10 ? 1 : 0, [[`${r > 10 ? r - 10 : r} left`]]); } });
      st.push({ say: `Count what is gone: ${b <= 10 ? upto(1, b, true) : SP('a', b)}.<br>${so}`, run: S => { tag(S, a > 10 && r < 10 ? 0 : a > 10 ? 1 : 0, [[`${r > 10 ? r - 10 : r} left`], [`${b} gone`, 'a']]); } });
      return st;
    }
    const t = a - 10;
    if (two && b > t) {     // across the ten: split b, take the ones to 10, then the rest from the full frame
      const u = b - t;
      if (t > 0) st.push({ say: `Split ${SP('y', b)} into ${SP('o', t)} and ${SP('g', u)}. ${SP('o', t)} takes us to 10.`, run: S => { S.bond = { w: b, a: t, b: u }; } });
      if (t > 0) st.push({ say: `Take away ${SP('o', t)}. Now there are 10.`, run: S => { gone(S, 10, t, 'o'); tag(S, 1, [[`${t} gone`, 'o']]); tag(S, 0, [['10']]); } });
      st.push({ say: `Take away ${SP('g', u)} more.`, run: S => { gone(S, 10 - u, u, 'g'); tag(S, 0, [[`${u} gone`, 'g']]); } });
      st.push({ say: `${leftWhy(r)}<br>${so}`, run: S => { leftTag(S, r, [[`${u} gone`, 'g']], a); } });
      return st;
    }
    st.push({ say: `Take away ${SP('g', b)}.`, run: S => { gone(S, a - b, b, 'g'); if (a > 10) tag(S, 0, [['10']]); tag(S, a - b >= 10 ? 1 : 0, [[`${b} gone`, 'g']]); if (a > 10 && b === a - 10) tag(S, 1, [[`${b} gone`, 'g']]); } });
    st.push({ say: `${leftWhy(r)}<br>${so}`, run: S => { leftTag(S, r, [[`${b} gone`, 'g']], a); } });
    return st;
  }
  // the label under the frame that holds what is left ("7 left" in blue), with what went from that frame (a: the start)
  function leftTag(S, r, more, a) {
    if (r > 10) { tag(S, 0, [['10']]); tag(S, 1, [[`${r - 10} left`, 'a']].concat(more)); return; }
    if (a > 10 && r === 10) { tag(S, 0, [['10 left', 'a']]); tag(S, 1, more); return; }
    tag(S, 0, [[`${r} left`, 'a']].concat(more));
  }
  function partSteps(Q, S0) {
    const { w, p, o } = Q;
    return [
      { say: `The whole is ${SP('o', w)}. Put in ${w} counter${w === 1 ? '' : 's'}.`, run: S => { blank(S, S0, w <= 5 ? 5 : w); put(S, 0, w, 'o'); } },
      { say: `One part is ${SP('g', p)}. Make ${p} counter${p === 1 ? '' : 's'} green.`, run: S => { tint(S, 0, p, 'g'); } },
      { say: o ? `The blue ones are the other part. ${SP('g', p)} and ${SP('a', o)} make ${w}.<br>So the other part is ${SP('a', o)}.`
        : `All ${w} are green. ${SP('g', p)} and ${SP('a', 0)} make ${w}.<br>So the other part is ${SP('a', 0)}.`, run: S => { tint(S, p, o, 'a'); } },
    ];
  }
  // number the counters from..to (box i gets the number i + 1): "each counter gets its number as it is counted"
  const nums = (S, from, to) => { S.num = S.num || {}; for (let x = from; x <= to; x++) S.num[x - 1] = x; };
  /* Count (round 2, Fable spec 12 Dec): the counters as loaded (in order from the first box). Up to 5: count 1, 2, 3.
     6 to 10: the top row is 5, count on. 11 to 20: a full frame is 10, count on. */
  // "4 red and 2 yellow": two colored parts in the words that add to the count (design review 12 Dec)
  const CN = { red: '#e53935', yellow: '#fdd835', blue: '#1e6fd9', green: '#1e8a4c' };
  function colorParts(text, n) {
    const m = String(text || '').match(/(?<![\d.])(\d+) (red|yellow|blue|green)(?: [a-z]+)?,? and (\d+) (red|yellow|blue|green)\b/i);
    if (!m) return null;
    const a = +m[1], b = +m[3], ca = m[2].toLowerCase(), cb = m[4].toLowerCase();
    return a >= 1 && b >= 1 && a + b === n && ca !== cb ? { a, b, ca, cb } : null;
  }
  function countSteps(Q, S0) {
    const n = Q.n, B = TK.EQ.b;
    const keep = S => { S.f = S0.f.slice(); S.col = {}; S.five = S0.five; S.nf = S0.nf; S.sel = null; S.num = {}; S.ring = {}; };
    if (Q.cp) {
      // the words' two parts, in their two colors: count the first, count on the second
      const { a, b, ca, cb } = Q.cp, paint = (S, i, k, c) => { for (let x = 0; x < k; x++) { S.f[i + x] = c === 'yellow' ? 2 : 1; if (c !== 'red' && c !== 'yellow') S.col[i + x] = CN[c]; } };
      Q.end = [`${a} and ${b} make ${n}.`, `${a} and ${b} make ${B(n)}.`];
      return [
        { say: `Count the ${ca}: ${upto(1, a, false)}.`, run: S => { keep(S); paint(S, 0, a, ca); paint(S, a, b, cb); S.two = true; nums(S, 1, a); } },
        { say: `Count on the ${cb}: ${upto(a + 1, n, false)}.`, run: S => { nums(S, a + 1, n); } },
        { say: `There are ${SP('a', n)}.`, run: () => {} }];
    }
    if (n <= 5) {
      Q.end = ['The last number we say tells how many.', `There ${n === 1 ? 'is' : 'are'} ${B(n)}.`];
      return [
        { say: 'Touch each counter once.', run: S => { keep(S); tint(S, 0, n, 'o'); } },
        { say: `Count: ${upto(1, n, false)}.`, run: S => { nums(S, 1, n); } },
        { say: `There ${n === 1 ? 'is' : 'are'} ${SP('a', n)}.`, run: () => {} }];
    }
    if (n <= 10) {
      const e = n - 5;
      Q.end = [`5 and ${e} make ${n}.`, `5 and ${e} make ${B(n)}.`];
      return [
        { say: `The top row is full. That is ${SP('o', 5)}.`, run: S => { keep(S); tint(S, 0, 5, 'o'); } },
        { say: `Count on: ${upto(6, n, false)}.`, run: S => { tint(S, 5, e, 'g'); nums(S, 6, n); } },
        { say: `There are ${SP('a', n)}.`, run: () => {} }];
    }
    const e = n - 10;
    Q.end = [`A full frame is 10. 10 and ${e} make ${n}.`, `10 and ${e} make ${B(n)}.`];
    return [
      { say: `A full frame is ${SP('o', 10)}.`, run: S => { keep(S); tint(S, 0, 10, 'o'); } },
      { say: `Count on: ${upto(11, n, false)}.`, run: S => { tint(S, 10, e, 'g'); nums(S, 11, n); } },
      { say: `10 and ${SP('g', e)} make ${SP('a', n)}.`, run: () => {} }];
  }
  /* Double (round 2): one frame each side, two colors; through 10 when it crosses 10 */
  function doubleSteps(Q, S0) {
    const { a, r } = Q, B = TK.EQ.b, so = `Double ${a} is ${SP('a', r)}.`;
    Q.end = ['Double is the number 2 times.', `Double ${a} is ${B(r)}.`];
    const st = [
      { say: `Put in ${SP('o', a)}.`, run: S => { blank(S, S0, 20); put(S, 0, a, 'o'); } },
      { say: `Double means ${SP('o', a)} and ${SP('g', a)} more.`, run: S => { put(S, 10, a, 'g', 2); } }];
    if (r > 10 && a < 10) {
      const k = 10 - a, e = a - k;
      st.push({ say: `Make a ten. Move ${SP('g', k)}.`, run: S => { take(S, 10 + e, k); put(S, a, k, 'g', 2); } });
      st.push({ say: `10 and ${SP('g', e)} make ${SP('a', r)}. ${so}`, run: () => {} });
    } else st.push({ say: `${SP('o', a)} and ${SP('g', a)} make ${SP('a', r)}. ${so}`, run: () => {} });
    return st;
  }
  /* 1 more, 1 less (round 2): the new counter has a blue ring; the one taken away is crossed out (as in take-away).
     Both ("Write 1 less and 1 more than 15"): 1 less first, then back to 15 and 1 more. */
  function oneSteps(Q, S0) {
    const { n, w } = Q, B = TK.EQ.b, lo = n - 1, hi = n + 1;
    const start = S => { blank(S, S0, w === 'less' ? n : hi); put(S, 0, n); S.gone = {}; S.tag = null; S.bond = null; };
    const more = S => { S.f[n] = 2; S.ring = { [n]: DC.a }; };
    const st = [{ say: `Here is ${SP('y', n)}.`, run: start }];
    if (w !== 'more') {
      st.push({ say: '1 less: take 1 away.', run: S => { gone(S, n - 1, 1, 'g'); } });
      st.push({ say: `1 less than ${n} is ${SP('a', lo)}.`, run: () => {} });
    }
    if (w === 'both') st.push({ say: `Back to ${n}. 1 more: put in 1 counter.`, run: S => { S.gone = {}; S.f[n - 1] = 1; more(S); } });
    else if (w === 'more') st.push({ say: '1 more: put in 1 counter.', run: more });
    if (w !== 'less') st.push({ say: `1 more than ${n} is ${SP('a', hi)}.`, run: () => {} });
    Q.end = w === 'both' ? ['1 less is the number before. 1 more is the number after.', `${B(lo)}, ${n}, ${B(hi)}.`]
      : w === 'more' ? [`1 more is the next number: ${n}, ${hi}.`, `1 more than ${n} is ${B(hi)}.`]
      : [`1 less is the number before: ${lo}, ${n}.`, `1 less than ${n} is ${B(lo)}.`];
    return st;
  }

  /* Show me on ONE frame (count, more to make, 1 more; design review 12 Dec): a frame is wide and short, so beside the
     400 px step card it filled under half the picture area and the window's lower half was blank. Here the step card is
     narrower (the frame grows with the room's width; same shape, still left of the card) and a floating window drops the
     blank height under the frame and the tallest step card; leaving Show me gives the height back (Try it has its bar). */
  function fitOne(ctx) {
    const s = ctx.s, v = ctx.v, root = ctx.root; if (!v || !v.dm || !root) return;
    const on = !!(ctx.dplan && ctx.mode === 'show' && s.nf === 1 && !s.bond && !s.tag) && !root.classList.contains('dmstack');
    const w = on ? `calc(320px * var(--z, 1))` : '';
    if (v.dm.style.width !== w) v.dm.style.width = w;
    if (ctx._tfRaf) return;
    ctx._tfRaf = requestAnimationFrame(() => { ctx._tfRaf = 0; try { trimWin(ctx, on); } catch (e) { /* the window keeps its size */ } });
  }
  function trimWin(ctx, on) {
    const p = ctx.win, v = ctx.v, T = ctx._tfWin;
    if (!p || !p.isConnected || p.dataset.docked === '1' || p.parentElement !== document.body) { ctx._tfWin = null; return; }
    if (!on || !(ctx.dplan && ctx.mode === 'show')) {
      // back to the height the window had (unless it was resized since)
      if (T && Math.abs(p.offsetHeight - T.h1) <= 3) p.style.height = T.h0 + 'px';
      ctx._tfWin = null; return;
    }
    const key = [ctx.dplan.steps.length, ctx.z || 1, p.offsetWidth].join(':');
    if (T && T.plan === ctx.dplan && T.key === key) return;
    if (ctx.allOn || v.dm.hidden) return;
    const h0 = T && Math.abs(p.offsetHeight - T.h1) <= 3 ? T.h0 : p.offsetHeight;
    // the picture at the room's full width, and the tallest step card at the card's width
    const G = geo(ctx.s), aw = v.host.clientWidth, picH = aw * G.H / G.W;
    const card = document.createElement('div'), cw = Math.max(120, v.dm.clientWidth - 4);
    card.className = 'dm-card ans'; card.style.cssText = `position:absolute;visibility:hidden;left:0;top:0;width:${cw}px;box-sizing:border-box`;
    v.dm.appendChild(card);
    let ch = 0; ctx.dplan.steps.forEach((st, i) => { card.innerHTML = `<span class="dm-n">${i + 1}</span><span class="dm-t">${st.say}</span>`; ch = Math.max(ch, card.offsetHeight); });
    card.remove();
    const nav = v.dm.querySelector('.dm-nav'), dmH = 6 + ch + 12 + (nav ? nav.offsetHeight : 66) + 4;
    const need = Math.ceil(Math.max(picH, dmH)) + 6, cut = v.host.clientHeight - need;
    // too short for the tallest card (A+): grow, inside the screen
    const h1 = cut > 20 ? Math.max(240, p.offsetHeight - cut) : cut < -4 ? Math.round(Math.min(p.offsetHeight - cut, (window.innerHeight || 768) - p.getBoundingClientRect().top - 8)) : p.offsetHeight;
    if (h1 !== p.offsetHeight) p.style.height = h1 + 'px';
    ctx._tfWin = { plan: ctx.dplan, key, h0, h1 };
  }

  const def = {
    key: 'tenframe', title: 'Ten frame', icon: '🔟', place: 'tab', kit: 'Counting', headH: 0, winId: 'p-tenframe', fluid: 'both',
    // more frames: two to a row, or one under another when that draws them bigger in this room (kept off the saved state)
    fitRoom(ctx) {
      const s = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, set = c => Object.defineProperty(s, '_cols', { value: c, writable: true, configurable: true, enumerable: false });
      set(2); if (s.nf < 2 || !(rm.w > 40 && rm.h > 40)) return;
      const k = c => { set(c); const G = geo(s); return Math.min(rm.w / G.W, rm.h / G.H); }, k2 = k(2);
      set(k(1) > k2 * 1.05 ? 1 : 2);
    },
    demo,
    // 7 + 3 = with only 7 loaded: 7 red and 3 yellow; 12 − 5 = with 10 + 2 loaded: 12 counters (the demo takes 5 away)
    fromSum(c, ex) {
      const ok = v => Number.isInteger(v) && v >= 0 && v <= 20;
      if (!ok(ex.a) || !ok(ex.b) || (ex.op !== '+' && ex.op !== '-')) return null;
      const n1 = int(c.count != null ? c.count : c.n, -1), n2 = Number.isFinite(num(c.count2, NaN)) ? int(c.count2, 0) : null;
      if (ex.op === '+') { if (ex.a + ex.b > 20 || (n1 === ex.a && n2 === ex.b)) return null;
        return { count: ex.a, count2: ex.b, frames: ex.a + ex.b > 10 || (ex.a > 5 && ex.b > 5) ? 2 : 1 }; }
      if (ex.b > ex.a || n1 + (n2 || 0) === ex.a) return null;
      return { count: Math.min(ex.a, 10), count2: ex.a > 10 ? ex.a - 10 : undefined, frames: ex.a > 10 ? 2 : 1 };
    },
    // the problem's own numbers when the set-up has other ones, or none (the answer stays off the frame)
    fromProb(c, P) {
      const C = window.AwsajCount, v = C && C.load(P, c, 'v'); if (!v || !(v.a >= 1)) return null;
      const n1 = int(c.count != null ? c.count : c.n, -1), n2 = c.count2 != null ? int(c.count2, 0) : 0; if (v.hide && n1 >= 0) return null;
      const b = v.b || 0; if ((n1 === v.a && n2 === b) || (!b && n1 + n2 === v.a) || v.a + b > 100) return null;
      const five = !!c.five && v.a + b <= 5; return { count: v.a > 10 || b || !n2 ? v.a : v.a, count2: b || undefined, five: five || undefined, frames: five ? 1 : b && v.a <= 10 ? (v.a + b > 10 ? 2 : 1) : Math.max(1, Math.ceil((v.a + b) / 10)) };
    },
    winW: (ctx, AW) => Math.min(AW * 0.6, ctx.s.nf > 1 ? 1000 : 700),
    swatches: [['#e53935', 'Red'], ['#fdd835', 'Yellow']].concat(TK.util.COLORS.filter(c => !/E53935|FDD835/i.test(c[0]))),
    init(cfg) {
      const c = Object.assign({}, cfg); if (c.count == null && c.n != null) c.count = c.n;
      const five = !!c.five, z = five ? 5 : 10, has2 = Number.isFinite(num(c.count2, NaN));
      const n1 = Math.max(0, int(c.count, 0)), n2 = has2 ? Math.max(0, int(c.count2, 0)) : 0, fr = int(c.frames, 0);
      let nf, f;
      const seq = () => { nf = clamp(Math.max(fr, Math.ceil((n1 + n2) / z), 1), 1, 10); f = new Array(nf * z).fill(0); let i = 0; for (let k = 0; k < n1 && i < f.length; k++) f[i++] = 1; for (let k = 0; k < n2 && i < f.length; k++) f[i++] = 2; };
      if (five || !has2 || fr === 1 || n1 > z) seq();
      else { nf = clamp(Math.max(fr, 2), 2, 10); f = new Array(nf * z).fill(0); for (let k = 0; k < n1; k++) f[k] = 1; for (let k = 0; k < Math.min(n2, z); k++) f[z + k] = 2; }
      return { five, nf, f, paint: 1, two: has2 || n2 > 0 };
    },
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.f)) s.f = new Array(10).fill(0); s.nf = Math.max(1, Math.ceil(s.f.length / per(s))); },
    read(ctx) {
      const s = ctx.s, n = N(s), to = s.five && s.nf === 1 ? 5 : Math.max(10, Math.ceil(n / 10) * 10 || 10), more = to - n;
      const out = [{ k: 'n', label: 'How many?', val: String(n), big: true }, { k: 'm', label: `More to make ${to}`, val: String(more) }];
      if (s.two || NC(s, 2)) out.push({ k: 'r', label: CW(ctx, 'Red'), val: String(NC(s, 1)), small: true }, { k: 'y', label: CW(ctx, 'Yellow'), val: String(NC(s, 2)), small: true });
      return out;
    },
    // what the model shows (tools_touch_test: Load puts every given number on the tool, the answer hidden)
    shows(ctx) { const s = ctx.s, out = [String(NC(s, 1))]; if (s.two || NC(s, 2)) out.push(String(NC(s, 2))); if (ctx.shown('n')) out.push(String(N(s))); if (ctx.shown('m')) out.push(def.read(ctx)[1].val); return out; },
    controls(ctx) {
      const s = ctx.s, z = per(s), n = N(s);
      return [
        { t: 'step', k: 'n', label: 'Counters', val: n, min: 0, max: 10 * z, inc: () => def.add(ctx), dec: () => def.takeLast(ctx) },
        { t: 'seg', k: 'paint', label: 'New counters', val: s.paint, opt: true, opts: [[1, '<i class="wy-sh" style="--sw:#e53935;border-radius:50%"></i> Red'], [2, '<i class="wy-sh" style="--sw:#fdd835;border-radius:50%"></i> Yellow']], pick: v => { s.paint = +v; s.two = s.two || +v === 2; } },
        { t: 'seg', k: 'five', label: 'Frame', val: s.five ? 1 : 0, opt: true, opts: [[1, 'Five frame'], [0, 'Ten frame']], pick: v => { def.shape(s, !!+v); } },
        { t: 'step', k: 'fr', label: 'Frames', val: s.nf, min: 1, max: 10, opt: true, inc: () => def.frames(s, s.nf + 1), dec: () => { if (def.frames(s, s.nf - 1) === false) { ctx.toast('Take the counters out of the last frame first'); return false; } } },
        { t: 'btn', k: 'fill', label: 'Fill every frame', ic: 'fill', opt: true, dis: n === s.f.length, why: 'Every frame is full', run: () => { s.f = s.f.map(x => x || s.paint); } },
        { t: 'btn', k: 'empty', label: 'Empty every frame', ic: 'trash', opt: true, dis: !n, why: 'The frames are empty', run: () => { s.f = s.f.map(() => 0); s.col = {}; } },
      ];
    },
    // Show steps: one row of 5 at a time (lit, with the running total), a frame at a time when there are many rows,
    // then the empty boxes (how many more make 10)
    steps(ctx) {
      const s = ctx.s, n = N(s); if (!n) return [];
      // a loaded problem with no Show me plan: no counting steps of our own (round 2, Fable spec 12 Dec: never a demo that
      // is not the problem's; the frame then shows the guide's line)
      if (ctx.loaded && !ctx.dplan) return [];
      const z = per(s), pl = (k, w) => `${k} ${w}${k === 1 ? '' : /x$/.test(w) ? 'es' : 's'}`, rows = [];
      for (let r = 0; r * 5 < s.f.length; r++) { const ids = []; for (let i = r * 5; i < r * 5 + 5 && i < s.f.length; i++) if (s.f[i]) ids.push(i); if (ids.length) rows.push({ ids, name: `Row ${r + 1}` }); }
      let parts = rows;
      if (rows.length > 8) { parts = []; for (let fi = 0; fi < s.nf; fi++) { const ids = []; for (let i = fi * z; i < fi * z + z; i++) if (s.f[i]) ids.push(i); if (ids.length) parts.push({ ids, name: `Frame ${fi + 1}` }); } }
      let tot = 0;
      const out = parts.map((p, k) => {
        const prev = tot, c = p.ids.length, last = k === parts.length - 1; tot += c;
        return { say: `${p.name}: ${pl(c, 'counter')}${k ? `. ${prev} + ${c} = ${tot}` : ''}`, hi: p.ids.map(i => `[data-ctr="${i}"]`), run: S => { if (last) S.rev.n = true; } };
      });
      const to = s.five && s.nf === 1 ? 5 : Math.max(10, Math.ceil(n / 10) * 10), more = to - n;
      const empty = []; for (let i = 0; i < Math.min(to, s.f.length) && empty.length < more; i++) if (!s.f[i]) empty.push(i);
      out.push({ say: more ? `${pl(more, 'empty box')}: ${n} + ${more} = ${to}. ${more} more make ${to}` : `${n} fills the frame${n > 10 ? 's' : ''}`,
        hi: more ? empty.map(i => `[data-box="${i}"]`) : '[data-ctr]', run: S => { S.rev.n = true; S.rev.m = true; } });
      return out;
    },
    grow(s, need) { const z = per(s); while (s.f.length < need && s.nf < 10) { s.nf++; s.f = s.f.concat(new Array(z).fill(0)); } },
    setN(s, v) {    // v counters, filled in order (keeps the counters that stay)
      this.grow(s, v); let n = N(s);
      for (let i = 0; i < s.f.length && n < v; i++) if (!s.f[i]) { s.f[i] = s.paint; n++; }
      for (let i = s.f.length - 1; i >= 0 && n > v; i--) if (s.f[i]) { s.f[i] = 0; delete s.col[i]; n--; }
    },
    setC(s, c, v) {
      let k = NC(s, c); this.grow(s, v + NC(s, 3 - c));
      for (let i = 0; i < s.f.length && k < v; i++) if (!s.f[i]) { s.f[i] = c; k++; }
      for (let i = s.f.length - 1; i >= 0 && k > v; i--) if (s.f[i] === c) { s.f[i] = 0; delete s.col[i]; k--; }
      s.two = true;
    },
    frames(s, v) {
      const z = per(s); if (v < s.nf && s.f.slice(v * z).some(Boolean)) return false;
      s.f = v > s.nf ? s.f.concat(new Array((v - s.nf) * z).fill(0)) : s.f.slice(0, v * z); s.nf = v;
      Object.keys(s.col).forEach(i => { if (+i >= s.f.length) delete s.col[i]; });
    },
    shape(s, five) {         // five frame <-> ten frame: the counters keep their order
      if (s.five === five) return; const list = s.f.map((x, i) => [x, s.col[i]]).filter(x => x[0]), z = five ? 5 : 10;
      s.five = five; s.nf = clamp(Math.ceil(list.length / z) || 1, 1, 10); s.f = new Array(s.nf * z).fill(0); s.col = {};
      list.slice(0, s.f.length).forEach(([x, c], i) => { s.f[i] = x; if (c) s.col[i] = c; });
    },
    summary: ctx => { const s = ctx.s; return { frames: s.nf, five: s.five, count: NC(s, 1), count2: NC(s, 2), total: N(s), boxes: s.f.join(''), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      const C = window.AwsajCount; if (C && C.scene(ctx, { plain: true, grid: true, pic: c => `<circle r="39" class="tf-c1"${c ? ` style="fill:${c};stroke:rgba(0,0,0,.45)"` : ''}/>` })) return;
      { const k = snap(ctx.s), j = JSON.stringify(k); if (ctx._tfk !== j) { ctx._tf0 = ctx._tf1; ctx._tf1 = k; ctx._tfk = j; } }
      Object.defineProperty(ctx.s, '_sm', { value: !!((ctx.mode === 'show' || ctx.tr) && ctx.stp && ctx.stp.demo), writable: true, configurable: true, enumerable: false });
      this.fitRoom(ctx);
      const { s, v } = ctx, G = geo(s), sel = new Set(ctx.sel && ctx.sel.ids || []), fsel = ctx.sel && ctx.sel.frame;
      let g = '';
      for (let fi = 0; fi < s.nf; fi++) {
        const [x, y] = G.F(fi);
        g += `<rect class="tf-frame${fsel === fi ? ' hi' : ''}" x="${x}" y="${y}" width="${G.fw}" height="${G.fh}" rx="6"/>`;
        const n = s.f.slice(fi * G.z, fi * G.z + G.z).filter(Boolean).length;
        const tg = s.tag && s.tag[fi];
        if (tg) g += `<g class="tf-fl tf-tag" data-frame="${fi}"><text x="${x + G.fw / 2}" y="${y + G.fh + 36}" font-size="${Math.min(46, 34 * (ctx.z || 1))}" text-anchor="middle" dominant-baseline="middle" class="tf-lab">` +
          tg.map(([t, c], k) => `<tspan${c ? ` class="tf-t${c}"` : ''}>${k ? ' · ' : ''}${t}</tspan>`).join('') + `</text></g>`;
        else if (s.nf > 1 && !s._sm) g += `<g class="tf-fl" data-frame="${fi}"><rect x="${x}" y="${y + G.fh + 6}" width="${G.fw}" height="52" rx="12" class="fb-bar"/>` +
          `<text x="${x + G.fw / 2}" y="${y + G.fh + 33}" font-size="${Math.min(40, 28 * (ctx.z || 1))}" text-anchor="middle" dominant-baseline="middle" class="tf-lab">${s.nf > 1 ? 'Frame ' + (fi + 1) : s.five ? 'Five frame' : 'Ten frame'}${n === G.z ? ' · full' : ''}</text></g>`;
      }
      s.f.forEach((c, i) => {
        const [bx, by] = G.box(i);
        g += `<rect class="tf-box${ctx.sel && ctx.sel.box === i ? ' hi' : ''}" data-box="${i}" x="${bx}" y="${by}" width="${B}" height="${B}"/>`;
      });
      for (let fi = 0; fi < s.nf; fi++) { const [x, y] = G.F(fi); if (!s.five) g += `<line class="tf-mid" x1="${x}" x2="${x + G.fw}" y1="${y + B}" y2="${y + B}"/>`; g += `<rect x="${x}" y="${y}" width="${G.fw}" height="${G.fh}" rx="6" fill="none" class="tf-mid"/>`; }
      s.f.forEach((c, i) => {
        if (!c) return; const [bx, by] = G.box(i), cx = bx + B / 2, cy = by + B / 2, r = B * 0.39, cc = s.col[i];
        g += `<g class="tf-ctr${sel.has(i) ? ' sel' : ''}" data-ctr="${i}"><rect class="hit" x="${bx + 4}" y="${by + 4}" width="${B - 8}" height="${B - 8}" rx="12"/>` +
          `<circle cx="${cx}" cy="${cy}" r="${r}" class="tf-c${c}"${cc ? ` style="fill:${cc};stroke:rgba(0,0,0,.35)"` : ''}/><ellipse class="tf-shine"${s._sm ? ' style="display:none"' : ''} cx="${cx - r * 0.32}" cy="${cy - r * 0.38}" rx="${r * 0.34}" ry="${r * 0.2}" transform="rotate(-30 ${cx - r * 0.32} ${cy - r * 0.38})"/></g>`;
      });
      // Show me: a blue ring round a counter just put in (1 more), and the number each counter gets as it is counted
      if (s.ring) Object.keys(s.ring).forEach(k => { const i = +k; if (!s.f[i]) return; const [bx, by] = G.box(i);
        g += `<circle class="tf-ring" cx="${bx + B / 2}" cy="${by + B / 2}" r="${B * 0.45}" fill="none" stroke="${s.ring[k]}" stroke-width="7"/>`; });
      if (s.num) Object.keys(s.num).forEach(k => { const i = +k; if (!s.f[i]) return; const [bx, by] = G.box(i);
        g += `<text class="tf-num" data-tfn="${i}" x="${bx + B / 2}" y="${by + B / 2 + 2}" text-anchor="middle" dominant-baseline="middle" font-size="${s.num[k] > 9 ? 34 : 40}" font-weight="800" ${s.f[i] === 2 && !s.col[i] ? 'fill="#1d2733" stroke="rgba(255,255,255,.6)"' : 'fill="#fff" stroke="rgba(0,0,0,.35)"'} stroke-width="3" paint-order="stroke" style="pointer-events:none">${s.num[k]}</text>`; });
      if (s.gone) Object.keys(s.gone).forEach(k => { const i = +k; if (s.f[i] || i >= s.f.length) return; const [bx, by] = G.box(i), cx = bx + B / 2, cy = by + B / 2, r = B * 0.36, q = r * 0.62, c = s.gone[k];
        g += `<g class="tf-gone" data-gone="${i}" style="stroke:${c}"><circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke-width="4" stroke-dasharray="7 6"/>` +
          `<path d="M${cx - q} ${cy - q}L${cx + q} ${cy + q}M${cx + q} ${cy - q}L${cx - q} ${cy + q}" stroke-width="6" stroke-linecap="round"/></g>`; });
      if (s.bond) { const bd = s.bond, x0 = G.bx + 20, bs = 64, cy = Math.min(G.H / 2, 8 + G.fh / 2) , mx = x0 + BW / 2 - 10;
        const bx = (x, y, t, c) => `<rect x="${x - bs / 2}" y="${y - bs / 2}" width="${bs}" height="${bs}" rx="12" class="tf-bd tf-bd${c}"${c === 'p' ? ' style="fill:#e6dcfa;stroke:#7b4fd1"' : ''}/><text x="${x}" y="${y + 2}" text-anchor="middle" dominant-baseline="middle" font-size="38" class="tf-bdt">${t}</text>`;
        const top = cy - 58, bot = cy + 46;
        g += `<g class="tf-bond"><line x1="${mx}" y1="${top + bs / 2}" x2="${mx - 46}" y2="${bot - bs / 2}" class="tf-bdl"/><line x1="${mx}" y1="${top + bs / 2}" x2="${mx + 46}" y2="${bot - bs / 2}" class="tf-bdl"/>` +
          bx(mx, top, bd.w, 'y') + bx(mx - 46, bot, bd.a, bd.ca || 'o') + bx(mx + 46, bot, bd.b, 'g') + `</g>`; }
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="${s.five ? 'Five' : 'Ten'} frame">${g}</svg>`;
      ctx.minFs = s.nf > 1 && !s._sm ? Math.min(40, 28 * (ctx.z || 1)) : undefined; size(ctx, G.W, G.H);
      fitOne(ctx); handDraw(ctx, G);
    },
    add(ctx, i) { const s = ctx.s; if (i == null) i = s.f.indexOf(0); if (i < 0) { if (s.nf >= 10) { ctx.toast('Every frame is full'); return false; } this.grow(s, s.f.length + 1); i = s.f.indexOf(0); } s.f[i] = s.paint; delete s.col[i]; },
    takeLast(ctx) { const s = ctx.s; for (let i = s.f.length - 1; i >= 0; i--) if (s.f[i]) { s.f[i] = 0; delete s.col[i]; return; } ctx.toast('There are no counters to take away'); return false; },
    take(ctx, ids) { ids.forEach(i => { ctx.s.f[i] = 0; delete ctx.s.col[i]; }); },
    flip(ctx, ids) { ids.forEach(i => { if (ctx.s.f[i]) { ctx.s.f[i] = 3 - ctx.s.f[i]; delete ctx.s.col[i]; } }); ctx.s.two = true; },
    move(ctx, i, j) {        // to an empty box; onto a counter = swap
      const s = ctx.s; if (i === j) return false;
      const a = [s.f[i], s.col[i]], b = [s.f[j], s.col[j]];
      s.f[j] = a[0]; s.f[i] = b[0]; if (a[1]) s.col[j] = a[1]; else delete s.col[j]; if (b[1]) s.col[i] = b[1]; else delete s.col[i];
    },
    parts: '[data-ctr], [data-box], [data-frame]',
    partLabel: (ctx, el) => el.dataset.ctr ? (ctx.s.f[+el.dataset.ctr] === 2 ? 'Yellow counter' : 'Red counter') : el.dataset.box ? 'Empty box ' + (+el.dataset.box % per(ctx.s) + 1) : 'Frame ' + (+el.dataset.frame + 1),
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-ctr]'); return c ? 'c' + c.dataset.ctr : null; },
    getCol: (ctx, id) => ctx.s.col[+id.slice(1)] || null,
    setCol(ctx, id, c) { const i = +id.slice(1); if (!ctx.s.f[i]) return; if (c) ctx.s.col[i] = c; else delete ctx.s.col[i]; },
    // a tap acts at once (no pop-up): an empty box gets a counter, a counter flips red / yellow
    tap(ctx, el) {
      TK.closePops();
      const c = el.closest && el.closest('[data-ctr]'), b = el.closest && el.closest('[data-box]');
      if (c) { const i = +c.dataset.ctr; return ctx.act(() => this.flip(ctx, [i])); }
      if (b) return ctx.act(() => this.add(ctx, +b.dataset.box));
    },
    mount(ctx) {
      const { v } = ctx;
      W1.gestures(ctx, {
        grab: el => { const c = el.closest && el.closest('[data-ctr]'); return c ? { i: +c.dataset.ctr } : null; },
        lift: (ref, on) => { const el = v.box.querySelector(`[data-ctr="${ref.i}"]`); if (el) el.classList.toggle('sel', on); },
        over: (ref, p) => { const s = ctx.s, G = geo(s), j = boxAt(s, G, p[0], p[1]); v.box.querySelectorAll('.tf-box').forEach(r => r.classList.toggle('hi', +r.dataset.box === j && j !== ref.i));
          return j < 0 ? { text: 'Take it away' } : j === ref.i ? null : { text: s.f[j] ? 'Swap' : 'Move here', go: true }; },
        drop: (ref, p) => { const s = ctx.s, G = geo(s), j = boxAt(s, G, p[0], p[1]); if (j < 0) return ctx.act(() => this.take(ctx, [ref.i])); if (j === ref.i) return ctx.draw(); ctx.act(() => this.move(ctx, ref.i, j)); },
        noRing: () => true,
      });
    },
    boxC(ctx, i) { const G = geo(ctx.s), [x, y] = G.box(clamp(i, 0, ctx.s.f.length - 1)); return P2S(ctx, x + B / 2, y + B / 2); },
    help: [
      { demo: 'tap', say: 'Tap an empty box to put a counter in it.', show: ctx => ({ tap: true, pts: [def.boxC(ctx, Math.max(0, ctx.s.f.indexOf(0)))] }) },
      { demo: 'colour', say: 'Tap a counter to flip it red or yellow.', show: ctx => ({ tap: true, pts: [def.boxC(ctx, Math.max(0, ctx.s.f.findIndex(Boolean)))] }) },
      { demo: 'step', say: 'Use Counters − and + to add or take away counters.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="n"][data-cd="1"]')] }) },
      { demo: 'drag', say: 'Drag a counter to another box. Drag it out to take it away.', show: ctx => { const i = Math.max(0, ctx.s.f.findIndex(Boolean)); return { pts: [def.boxC(ctx, i), def.boxC(ctx, i + 2), def.boxC(ctx, i + 4)] }; } },
      { demo: 'field', say: 'Tap a ? to see how many, and how many more make 10.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="m"]')] }) },
    ],
    tips: ['Ask "How many more to make 10?" before showing it; the empty boxes are the answer.',
      'Two colors show two numbers: 8 red + 7 yellow, then move yellow counters to fill the first frame (make 10).',
      'The gear has Five frame | Ten frame, more frames, Fill every frame and Empty every frame.',
      'Keep "How many?" hidden and let students subitize the rows of 5 first.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s), [x, y] = G.box(Math.max(0, ctx.s.f.indexOf(0))); return R2S(ctx, x, y, B, B); }, say: 'Tap an empty box to put a counter in it.', side: 'right' },
      { at: ctx => { const G = geo(ctx.s), [x, y] = G.F(0); return R2S(ctx, x, y, G.fw, G.fh); }, say: 'Tap a counter to flip its color. Drag it off to take it away.', side: 'below' },
      HELPBTN],
    geo, N, NC,
  };
  (TK.again || (d => { (TK.againQ = TK.againQ || []).push(d); }))(def);      // a problem no plan reads, read once more as the sum it asks for (pvchart.js)
  TK.define(def);
})();
