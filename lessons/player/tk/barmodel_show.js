/* Bar model, Show me: the bar grows out of the problem (Tim, 22 Dec: "it shows the whole bar answer but not teaching
   through the visual"). Loaded by tools.js before tk/barmodel.js, which reads and checks the problem and calls
   AwsajBarShow.pw / cmp / grp / frac / part ... for the plan. Every plan has the same order:
     1 build the bar from the story, one part at a time (a perimeter's sides lift off the shape and lie down in the bar)
     2 "Add or subtract?" / "Multiply or divide?": what the bar knows, what is missing ("?"), so which sign, and why
     3 work it out on the bar or a number line, one sum a step; the "?" stays until the last step, then the answer in blue
   A plan is { eq(done), steps: [{ say, run, anim, k }], pics: [(W) -> svg], H }. The tool draws pics[S.sc] (drawing units:
   W wide, H high; H is the same for every step, so the bar never jumps). The moves are tk/motion.js (AwsajMotion.seq):
   the END picture is drawn first, so Back, Next and "reduce motion" always leave a correct still picture. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1; if (!TK || !W1 || window.AwsajBarShow) return;
  const { esc } = TK.util, { fin, sum, fmtU, fitW, fitSize, textSVG } = W1;
  // the colors of the Show me card (tk.css --dm-*): one part orange, the next green, then purple, blue-grey; answer blue
  const INK = '#1d2733', OUT = 'var(--ink)', MUT = 'var(--muted)', BL = 'var(--dm-blue)', PAPER = 'var(--win)', DK = 'var(--muted)';
  const C = { o: ['#ffd8b5', '#e07a1f'], g: ['#cdeedb', '#1e8a4c'], p: ['#e6d9fb', '#7b4fd1'], y: ['#fde68a', '#b98a00'], a: ['#dbe7fb', '#1857b8'], q: ['#fff4e8', '#b4530a'], w: ['#ffffff', '#1d2733'] };
  const SEQ = ['o', 'g', 'p', 'y'];
  const r6 = v => Math.round(v * 1e6) / 1e6, f2 = n => +(+n).toFixed(2), near = (a, b) => Math.abs(a - b) < 1e-6 * Math.max(1, Math.abs(b));
  const X0 = 20, BH = 62, clampN = (n, a, b) => Math.max(a, Math.min(b, n));

  /* ---------------- drawing (m = a name the moves use: [data-m="..."]) */
  const M = (m, g, o) => `<g data-m="${m}"${o && o.off ? ' opacity="0"' : ''}>${g}</g>`;
  const tx = (x, y, t, o) => { o = o || {}; return `<text x="${f2(x)}" y="${f2(y)}" text-anchor="${o.a || 'middle'}" dominant-baseline="central" font-size="${o.sz || 24}" font-weight="${o.w || 700}" fill="${o.c || OUT}" pointer-events="none">${esc(t)}</text>`; };
  // a number that may be a fraction: stacked, never a slash
  const nt = (x, y, t, sz, c) => /\d\/\d/.test(t) ? textSVG(x, y, t, sz, 'bs-t').replace(/class="bs-t"/g, `style="fill:${c || INK}"`).replace(/class="w1-fbar"/g, `stroke="${c || INK}" stroke-width="2.5"`) : tx(x, y, t, { sz, c: c || INK });
  // "QR 4 and 20 dh" where one line would be small: two lines, "QR 4" over "and 20 dh"; '' when the words are not money like that
  const two = (x, y, t, w, max, c) => { const p = / and \d+ dh$/.test(t) ? t.split(/ (?=and )/) : null; if (!p) return ''; const sz = Math.min(max, w / (Math.max(p[0].length, p[1].length) * 0.56)), d = sz * 0.56; return tx(x, y - d, p[0], { sz, c }) + tx(x, y + d, p[1], { sz, c }); };
  function cell(m, x, y, w, t, c, o) {
    o = o || {}; const h = o.h || BH, k = C[c] || C.o, col = c === 'q' ? k[1] : c === 'a' ? k[1] : INK;
    const sz = o.sz || (t === '?' ? Math.min(32, w * 0.8) : Math.min(fitSize(t, w, 30), /^(QR )?[\d.,]+$/.test(t) ? Math.max(11, w / (t.length * 0.6)) : 99));
    return `<g data-m="${m}" data-p="${o.p || m}"><rect x="${f2(x)}" y="${f2(y)}" width="${f2(w)}" height="${h}" rx="5" fill="${k[0]}" stroke="${k[1]}" stroke-width="${c === 'a' ? 4 : 3}" vector-effect="non-scaling-stroke"${c === 'q' ? ' stroke-dasharray="9 6"' : ''}/>` +
      (t === '' || t == null || w < 13 || /^(QR )?\d[\d,.]*$/.test(t) && t.length * 6.6 > w ? '' : `<g data-m="${m}t">${sz < 22 && two(x + w / 2, y + h / 2 + 1, t, w - 8, 20, col) || nt(x + w / 2, y + h / 2 + 1, t, sz, col)}</g>`) + '</g>';
  }
  const slot = (x, y, w, h) => `<rect x="${f2(x)}" y="${y}" width="${f2(w)}" height="${h || BH}" rx="5" fill="${PAPER}" stroke="${DK}" stroke-width="2.5" stroke-dasharray="9 7" opacity=".75"/>`;
  // a brace over (dir -1) or under (dir 1) x1..x2
  function brace(x1, x2, y, dir, c) {
    const m = (x1 + x2) / 2, d = dir * 11, r = Math.min(11, (x2 - x1) / 4);
    return `<path d="M${f2(x1)} ${y - d} q0 ${d} ${f2(r)} ${d} H${f2(m - r)} q${f2(r)} 0 ${f2(r)} ${d} q0 ${-d} ${f2(r)} ${-d} H${f2(x2 - r)} q${f2(r)} 0 ${f2(r)} ${-d}" fill="none" stroke="${c || DK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>`;
  }
  const wOf = (t, sz) => String(t).length * sz * 0.6;
  const box = (x, y, w, h, f, s, d) => `<rect x="${f2(x - w / 2)}" y="${f2(y - h / 2)}" width="${f2(w)}" height="${h}" rx="10" fill="${f}" stroke="${s}" stroke-width="3"${d ? ' stroke-dasharray="8 6"' : ''}/>`;
  const qbox = (x, y) => M('q', box(x, y, 60, 42, C.q[0], C.q[1], 1) + tx(x, y + 1, '?', { sz: 30, c: C.q[1] }));
  // a stacked fraction is taller than a number: its box grows up, never onto the brace
  const abox = (x, y, t) => { const f = /\d\/\d/.test(t); return M('ans', box(x, f ? y - 5 : y, wOf(t, 27) + 26, f ? 54 : 44, PAPER, BL) + nt(x, f ? y - 5.5 : y + 1, t, 27, BL)); };
  // the whole above the bar: a brace and its value, "?" or the answer
  const over = (x1, x2, y, v, st) => brace(x1, x2, y - 9, -1) + (st === 'q' ? qbox((x1 + x2) / 2, y - 42) : st === 'a' ? abox((x1 + x2) / 2, y - 43, v) : tx((x1 + x2) / 2, y - 40, v, { sz: 25 }));
  // under a short piece the number is smaller, and never leaves the picture (W)
  const under = (m, x1, x2, y, t, ans, W, dy) => { const sz = Math.max(17, Math.min(25, (x2 - x1 + 34) / (String(t).length * 0.6))), hw = wOf(t, sz) / 2 + 4, x = (x1 + x2) / 2; return M(m, brace(x1, x2, y + 9, 1, ans ? BL : DK) + nt(W ? Math.max(hw, Math.min(W - hw, x))  : x, y + 41 + (dy || 0), t, sz, ans ? BL : OUT)); };
  // two numbers under two pieces side by side: the second one sits lower when they would touch
  const under2 = (x0, x1, x2, y, a, b, W) => { const d = (x2 - x0) / 2, t = (wOf(a, 25) + wOf(b, 21)) / 2 + 12; return under('u1', x0, x1, y, a, false, W) + under('u2', x1, x2, y, b, false, W, d < t ? 26 : 0); };
  // a bar's name at its left: a long one ("Apple and grape") on two lines
  const nameAt = (cx, cy, t, w) => { t = String(t); const sz = fitSize(t, w, 22); if (wOf(t, sz) <= w || !/\s/.test(t)) return tx(cx, cy, t, { sz: Math.min(sz, w / (t.length * 0.6)) }); const ws = t.split(/\s+/); let k = 1, best = 1e9; for (let i = 1; i < ws.length; i++) { const m = Math.max(ws.slice(0, i).join(' ').length, ws.slice(i).join(' ').length); if (m < best) { best = m; k = i; } } const z = Math.min(20, w / (best * 0.6)); return tx(cx, cy - z * 0.6, ws.slice(0, k).join(' '), { sz: z }) + tx(cx, cy + z * 0.6, ws.slice(k).join(' '), { sz: z }); };

  /* the choice of sign, the same picture for all four: what we know, what is missing, the sign */
  const SIGN = { '+': 'Add', '-': 'Subtract', '*': 'Multiply', '/': 'Divide' }, SG = { '+': '+', '-': '−', '*': '×', '/': '÷' };
  function logic(W, y, know, miss, op) {
    const sz = 24, w1 = Math.max(110, wOf(know, sz) + 46), w2 = Math.max(96, wOf(miss, sz) + 46), w3 = 60 + wOf(SIGN[op], 27) + 10, gap = 14, tot = w1 + w2 + w3 + 2 * gap, k = Math.min(1, (W - 12) / tot);
    let x = (W - tot * k) / 2; const g = [];
    const pill = (m, w, t, f, s, d, c, ic) => { const cx = x + w * k / 2; x += (w + gap) * k; return M(m, box(cx, y, w * k, 48, f, s, d) + tx(cx - 13 * k, y + 1, t, { sz: sz * k, c }) + tx(cx + w * k / 2 - 18 * k, y + 1, ic, { sz: 22 * k, c })); };
    g.push(pill('l1', w1, know, '#ffffff', '#1d2733', 0, INK, '✓'));
    g.push(pill('l2', w2, miss, C.q[0], C.q[1], 1, C.q[1], '?'));
    const cx = x + w3 * k / 2;
    g.push(M('l3', `<rect x="${f2(cx - w3 * k / 2)}" y="${y - 26}" width="${f2(w3 * k)}" height="52" rx="26" fill="${BL}"/>` + tx(cx - w3 * k / 2 + 28 * k, y, SG[op], { sz: 34 * k, c: '#fff' }) + tx(cx + 18 * k, y + 1, SIGN[op], { sz: 26 * k, c: '#fff' })));
    return g.join('');
  }
  const logicMo = (q, $) => { q.appear([...$('l1'), ...$('l2')], { gap: 450 }).wait(250).appear($('l3')); };

  /* a number line from v0, jumps [n, n, ...] (negative = back); show = how many jumps are drawn; the last landing is "?"
     until ans. The numbers written: the start and every landing. */
  function line(W, y, v0, js, show, ans, F, c0, c1) {
    const L = [v0]; js.forEach(j => L.push(r6(L[L.length - 1] + j)));
    const back = js[0] < 0, long = L.some(v => / and \d+ dh$/.test(F(v))), hw = v => long ? 54 : Math.min(74, wOf(F(v), 23) / 2 + 4);
    const x1 = Math.max(52, hw(back ? L[L.length - 1] : v0)), x2 = W - Math.max(52, hw(back ? v0 : L[L.length - 1])); if (long) y -= 15;
    // the jumps keep their order; a tiny jump is drawn wide enough to read
    const ws = fitW(js.map(j => Math.abs(j)), x2 - x1, Math.min(Math.max(76, ...L.map(v => Math.min(long ? 96 : 130, wOf(F(v), 23)) + 10)), (x2 - x1) / js.length)), xs = [back ? x2 : x1]; js.forEach((j, i) => xs.push(xs[i] + (back ? -ws[i] : ws[i])));
    let g = `<line x1="${x1 - 16}" x2="${x2 + 16}" y1="${y}" y2="${y}" stroke="${DK}" stroke-width="3" stroke-linecap="round"/>`;
    const tick = (i, t, c) => `<line x1="${f2(xs[i])}" x2="${f2(xs[i])}" y1="${y - 8}" y2="${y + 8}" stroke="${DK}" stroke-width="3"/>` + (two(xs[i], y + 33, t, 104, 20, c) || nt(xs[i], y + 26, t, fitSize(t, 124, 23), c));
    g += tick(0, F(v0), c0 || OUT);
    js.forEach((j, i) => {
      const n = i + 1, last = n === js.length;
      if (n > show) { g += last ? M('nq', tick(n, '?', C.q[1])) : ''; return; }
      const a = xs[i], b = xs[n], h = Math.min(34, Math.abs(b - a) * 0.4), col = c1 || C.g[1], u = back ? -1 : 1;
      g += `<path data-m="hop" d="M${f2(a)} ${y - 4} Q${f2((a + b) / 2)} ${f2(y - 4 - 2 * h)} ${f2(b)} ${y - 4}" fill="none" stroke="${col}" stroke-width="4" stroke-linecap="round"/>`;
      g += M('land', `<path d="${TK.util.jumpHead(a, y - 4, (a + b) / 2, y - 4 - 2 * h, b, y - 4, 4)}" fill="${col}"/>` + tx((a + b) / 2, y - h - 20, (j < 0 ? '−' : '+') + F(Math.abs(j)), { sz: 22, c: col }) + tick(n, last && !ans ? '?' : F(L[n]), last ? (ans ? BL : C.q[1]) : OUT));
    });
    return g;
  }
  // only the jumps that are new on this step hop
  const hopMo = (from) => (q, $) => { const h = $('hop').slice(from), l = $('land').slice(from); if (h.length) q.hop(h, { show: l, speed: h.length > 3 ? 0.45 : 0.62 }); };

  /* ---------------- working out: friendly jumps */
  const lead = b => { const p = Math.pow(10, Math.floor(Math.log10(b) + 1e-9)); return r6(Math.floor(b / p + 1e-9) * p); };
  const isI = Number.isInteger;
  // a + b in 1 or 2 jumps: through the next ten for a 1-digit part, else the smallest place first (45 + 28: + 8, then + 20)
  function jumpsAdd(a, b) {
    if (isI(a) && isI(b) && b < 10) { const r = Math.ceil(a / 10) * 10; return a % 10 && r < a + b ? [r - a, a + b - r] : [b]; }
    const l = lead(b), x = r6(b - l); return x > 0 ? (TK.util.bigFirst() ? [l, x] : [x, l]) : [b];
  }
  function jumpsSub(a, b) {
    if (isI(a) && isI(b) && b < 10) { const o = a % 10; return o && o < b ? [-o, -(b - o)] : [-b]; }
    const l = lead(b), x = r6(b - l); return x > 0 ? (TK.util.bigFirst() ? [-l, -x] : [-x, -l]) : [-b];
  }
  // the gap from s up to b, when the two jumps are easy to add (20 + 150); else null (take the short bar away)
  function jumpsUp(s, b, dh) {
    // money: up to the next whole riyal, then the riyals (35 dh, then QR 1)
    if (dh) { const r = Math.ceil(s / 100) * 100; return r > s && r < b ? [r - s, b - r] : null; }
    if (!isI(s) || !isI(b)) return null;
    const sig = n => String(n).replace(/0+$/, '').length;
    for (let p = Math.pow(10, String(b).length - 1); p >= 10; p /= 10) {
      const r = Math.ceil(s / p) * p; if (r <= s || r >= b) continue;
      const x = r - s, y = b - r, X = String(x).padStart(9, '0'), Y = String(y).padStart(9, '0');
      if (sig(x) === 1 && sig(y) <= 2 && [...X].every((d, i) => +d + +Y[i] < 10)) return [x, y];
    }
    return null;
  }

  /* ---------------- the words of the story */
  const STOP = /^(into|more|fewer|less|and|in|on|at|of|to|from|is|are|was|has|have|times|groups?|equal|parts?|per|plus|minus|the|a|an|left|long|wide|tall|high|each|by|or|for|with|then|than|as|altogether|total|cm|mm|m|km|g|kg|ml|l|qr|dh|digit|digits|degrees|inches|feet|yards|ounces|pounds|hours?|minutes?|seconds?|days?|weeks?|does|do|did|can|could|will|would|much|many|find|write|complete|how|what|make|makes|step|warm|lesson|extra|whole|hundreds?|tens|ones|thousands?|tenths?|hundredths?|halves|thirds|fourths|quarters|fifths|sixths|eighths|numbers?|sides?|cards?)$/i;
  const reN = v => { const s = String(v), c = fin(+v) ? (+v).toLocaleString('en-US', { maximumFractionDigits: 6 }) : s; return '(?:' + [s, c].map(x => x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|') + ')'; };
  function nounAfter(text, v) {
    const m = new RegExp('(?<![\\d.,/])' + reN(v) + '\\s+(?:(red|blue|green|yellow|big|small|new|old)\\s+)?([a-z]{3,12})\\b(?:\\s+on\\s+((?:Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day))?').exec(text);
    return m && !STOP.test(m[2]) ? { noun: m[2], day: m[3] || (m[1] ? m[1] : null) } : null;
  }
  // a name for each part, only when every part has its own (boys, girls; Monday, Tuesday)
  function partNames(D, vals, given) {
    if (given && given.length === vals.length && given.every(l => l != null && /[a-z%]/i.test(String(l)) && String(l).length <= 12)) return given.map(String);
    const a = vals.map(v => nounAfter(D.text, v)); if (a.some(x => !x)) return null;
    const n = a.map(x => x.noun); if (new Set(n).size === n.length) return n;
    const d = a.map(x => x.day); return d.every(Boolean) && new Set(d).size === d.length ? d : null;
  }
  const askNoun = text => { const m = /\bhow many\s+([a-z]{3,12})\b/i.exec(text); return m && !STOP.test(m[1]) ? m[1] : null; };
  const cap = s => s[0].toUpperCase() + s.slice(1);
  const B = x => `<b>${x}</b>`, br = '<br>';
  const chip = (c, t) => `<span class="dm-${c}">${esc(t)}</span>`, Q = '<span class="dm-q">?</span>';
  const andL = a => a.length < 3 ? a.join(' and ') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
  // riyals and dirhams are long: the sum on top is set smaller so it stays on one or two lines
  const eqOf = (l, op, a) => done => { const h = l.map(x => TK.EQ.g(x)).join(TK.EQ.op(op)) + '<span class="eq-op">=</span>' + TK.EQ.a(a, done); return l.concat(a).some(x => / and \d+ dh$/.test(x)) ? `<span class="bm-long">${h}</span>` : h; };
  // the end of the last step (Why line and Class echo), marked so that chain() can take it off
  const EM = '<!--end-->', END = (why, echo) => EM + TK.EQ.end(why, echo);
  const low = D => /^(PK|K|G1)/i.test(String(D.grade || ''));

  // a plan from its steps: [say, pic(W), moves(q, $), k]; k = the value the last step shows (tests)
  // cut = the step where a second sum starts
  function plan(eq, H, st, cut) {
    const list = st.filter(Boolean);
    // a long answer is not said twice in a row ("= QR 6 and 25 dh. That is the whole.")
    list.forEach(z => { z[0] = z[0].replace(/ The (whole|missing part|gap) is <span class="dm-a">QR \d+ and \d+ dh<\/span>\./, ' That is the $1.'); });
    return { eq, H, list, cut, pics: list.map(s => s[1]), steps: list.map((s, i) => ({ say: s[0], k: s[3], run: S => { S.sc = i; if (s[3]) S.dmA = s[3]; }, anim: s[2] ? ctx => play(ctx, s[2]) : undefined })) };
  }
  // two sums, one after the other ("31 + 46 = 77, then 77 − 20"): the first plan without its Why line, then the second from
  // its choice of sign on, starting with the number just found
  function chain(a, b, x) {
    if (!a || !b) return null;
    const A = a.list.map(s => s.slice()), z = A[A.length - 1]; z[0] = z[0].split(EM)[0]; z[3] = undefined;
    const i = b.list.findIndex(s => /<b>(add|subtract|multiply|divide)<\/b>/i.test(s[0])); if (i < 0) return null;
    const B2 = b.list.slice(i).map(s => s.slice()); B2[0][0] = `Now use ${chip('o', x)}. ` + B2[0][0];
    // two sums: each on its own line, so a sum is never cut in the middle
    const sum = e => `<span class="bm-sum">${e}</span>`;
    return plan(done => done ? sum(a.eq(done)) + ' ' + sum(b.eq(done)) : a.eq(done), Math.max(a.H, b.H), A.concat(B2), A.length);
  }
  function play(ctx, mo) {
    const svg = ctx.v.box.querySelector('svg'); if (!svg || !window.AwsajMotion) return null;
    const q = window.AwsajMotion.seq(svg), $ = m => [...svg.querySelectorAll(`[data-m="${m}"]`)];
    try { mo(q, $, svg); } catch (e) { return null; }
    return q.play();
  }
  const pop = (...ms) => (q, $) => q.appear([].concat(...ms.map(m => $(m))));

  /* ================================================================ perimeter: the shape's sides */
  // the shape for these sides: { pts: corner points (1 unit = 1 of the length) } or null when the shape is not known
  function shapeOf(text, v) {
    const n = v.length, same = v.every(x => near(x, v[0]));
    if (!/\bperimeter|\ball (?:the way )?(?:a)?round|\bdistance around/i.test(text) || n < 3 || n > 8) return null;
    if (/kite|trapez|parallelogram|rhombus|L-shape|rectilinear/i.test(text)) return null;
    if (n === 4) {
      if (same || near(v[0], v[2]) && near(v[1], v[3])) return { name: same ? 'square' : 'rectangle', v, a: [0, 90, 180, 270] };
      if (near(v[0], v[1]) && near(v[2], v[3])) return { name: 'rectangle', v: [v[0], v[2], v[1], v[3]], a: [0, 90, 180, 270] };
      return null;
    }
    if (n === 3) {
      const [a, b, c] = v; if (a >= b + c || b >= a + c || c >= a + b) return null;
      const A = Math.acos((a * a + b * b - c * c) / (2 * a * b)), B0 = Math.acos((a * a + c * c - b * b) / (2 * a * c)), d = 180 / Math.PI;
      return { name: 'triangle', v, a: [0, 180 - A * d, 180 + B0 * d] };
    }
    return same ? { name: 'shape', v, a: v.map((_, i) => 360 * i / n) } : null;
  }
  // its corners in the drawing: side i runs from pts[i] to pts[i + 1], the first along the bottom; boxed in w x h
  function corners(sh, cx, top, w, h) {
    const P = [[0, 0]]; sh.v.forEach((l, i) => { const t = -sh.a[i] * Math.PI / 180, p = P[i]; P.push([p[0] + l * Math.cos(t), p[1] + l * Math.sin(t)]); });
    const xs = P.map(p => p[0]), ys = P.map(p => p[1]), bw = Math.max(...xs) - Math.min(...xs), bh = Math.max(...ys) - Math.min(...ys), k = Math.min(w / bw, h / bh);
    const ox = cx - (Math.max(...xs) + Math.min(...xs)) / 2 * k, oy = top + (h - bh * k) / 2 - Math.min(...ys) * k;
    return P.map(p => [p[0] * k + ox, p[1] * k + oy]);
  }
  function perimeter(D, sh, total, F, U, ansT, eq) {
    // sh.v: the sides in order; total: their sum; F: a number, U: with its unit
    const v = sh.v, n = v.length, same = v.every(x => near(x, v[0])), dv = [...new Set(v)], c = i => same ? 'o' : SEQ[dv.indexOf(v[i]) % 4];
    const H = 376, SY = 46, SH = 82, BY = 242;
    const geo = W => { const w = fitW(v, W - 2 * X0, 26), x = [X0]; w.forEach((z, i) => x.push(x[i] + z)); return { w, x, P: corners(sh, W / 2, SY, Math.min(230, W - 200), SH) }; };
    // thin sides with a soft glow (Tim, 22 Dec: "too thick; thin, with a bit of glow"); once unfolded: thin dashes
    const side = (P, i, on) => { const a = P[i], b = P[i + 1], d = `x1="${f2(a[0])}" y1="${f2(a[1])}" x2="${f2(b[0])}" y2="${f2(b[1])}" stroke-linecap="round"`, k = C[c(i)][1];
      return on ? `<g data-m="side"><line ${d} stroke="${k}" stroke-width="13" opacity=".13"/><line ${d} stroke="${k}" stroke-width="8" opacity=".22"/><line ${d} stroke="${k}" stroke-width="3"/></g>` : `<line ${d} stroke="${DK}" stroke-width="2.5" stroke-dasharray="7 7" opacity=".7"/>`; };
    const lab = (P, i, off) => { const a = P[i], b = P[i + 1], mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2, L = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, nx = -(b[1] - a[1]) / L, ny = (b[0] - a[0]) / L, t = U(v[i]), hw = wOf(t, 23) / 2 + 10;
      const x = mx + nx * (hw + 9), y = my + ny * 26; return M('lab' + i, `<rect x="${f2(x - hw)}" y="${f2(y - 16)}" width="${f2(2 * hw)}" height="32" rx="16" fill="${C[c(i)][0]}" stroke="${C[c(i)][1]}" stroke-width="2"/>` + tx(x, y + 1, t, { sz: 23, c: INK }), { off }); };
    const pic = o => W => { const g = geo(W), all = v.map((_, i) => i);
      return `<polygon points="${g.P.slice(0, n).map(p => p.map(f2).join(',')).join(' ')}" fill="${PAPER}"/>` + all.map(i => side(g.P, i, !o.bar)).join('') + (o.bar === 2 ? '' : all.map(i => lab(g.P, i, !!o.bar)).join('')) +
        slot(X0, BY, W - 2 * X0) + over(X0, W - X0, BY, ansT, o.ans ? 'a' : 'q') + (o.bar ? all.map(i => cell('s' + i, g.x[i], BY, g.w[i], F(v[i]), c(i))).join('') : '') + (o.low ? o.low(W, g) : ''); };
    // side i turns, lies down in its place in the bar, then opens to the bar's height
    const unfold = (q, $, svg) => { const W = svg.viewBox.baseVal.width, g = geo(W), ms = Math.min(620, 2700 / n);
      v.forEach((_, i) => { const a = g.P[i], b = g.P[i + 1], el = $('s' + i)[0].querySelector('rect'), L = Math.hypot(b[0] - a[0], b[1] - a[1]), dx = (a[0] + b[0]) / 2 - (g.x[i] + g.w[i] / 2), dy = (a[1] + b[1]) / 2 - (BY + BH / 2);
        let r = Math.atan2(b[1] - a[1], b[0] - a[0]) * 180 / Math.PI; r = ((r + 90) % 180 + 180) % 180 - 90;
        const s = L / g.w[i], bx = { transformBox: 'fill-box', transformOrigin: 'center' }, k = C[c(i)];
        q.to($('lab' + i), [{ opacity: 1 }, { opacity: 0 }], { ms: ms * 0.4 });
        q.to(el, [Object.assign({ transform: `translate(${f2(dx)}px,${f2(dy)}px) rotate(${f2(r)}deg) scale(${s.toFixed(3)},.03)`, fill: k[1] }, bx), Object.assign({ transform: 'translate(0,0) rotate(0deg) scale(1,.03)', fill: k[1], offset: 0.68 }, bx), Object.assign({ transform: 'translate(0,0) rotate(0deg) scale(1,1)', fill: k[0] }, bx)], { ms, with: true });
        q.fade($(`s${i}t`), { ms: 160 }); }); };
    const st = [];
    st.push([`The perimeter is all the way around: ${B(n + ' sides')}.`, pic({}), (q, $) => q.draw($('side').map(g => g.lastChild), { gap: 200, ms: 300 })]);
    st.push([same ? `Unfold the sides into one bar. Every side is ${chip('o', U(v[0]))}.` : `Unfold the sides into one bar: ${andL(v.map((x, i) => chip(c(i), F(x))))}.`, pic({ bar: 1 }), unfold]);
    const echo = `The perimeter is ${B(esc(ansT))}.`;
    if (same && !(low(D) && n <= 4)) {
      st.push([`The sides are equal. The whole is ${Q}. Equal parts: <b>multiply</b>.`, pic({ bar: 2, low: W => logic(W, BY + BH + 40, 'Equal parts', 'Whole', '*') }), logicMo]);
      st.push([`Count by ${F(v[0])}: ${countT(n, v[0], F)}.`, pic({ bar: 2, low: (W, g) => counts(g.x, BY + BH + 26, v[0], F, true) }), pop('ct')]);
      st.push([`${n} × ${F(v[0])} = ${chip('a', F(total))}. The perimeter is ${chip('a', ansT)}.` + END(`${n} equal sides of ${F(v[0])} make ${F(total)}.`, echo), pic({ bar: 2, ans: 1, low: (W, g) => counts(g.x, BY + BH + 26, v[0], F, false) }), pop('ans'), 'w']);
      return plan(eqOf([F(n), F(v[0])], '*', F(total)), H, st);
    }
    st.push([`We know every part. The whole is ${Q}. Put the parts together: <b>add</b>.`, pic({ bar: 2, low: W => logic(W, BY + BH + 40, 'Parts', 'Whole', '+') }), logicMo]);
    sums(st, v, F, (k, tot, last) => pic({ bar: 2, ans: last, low: (W, g) => under('u', X0, g.x[k], BY + BH, F(tot), last) }), c, ` The perimeter is ${chip('a', ansT)}.` + END(`All ${n} sides are in the bar: ${v.map(F).join(' + ')} = ${F(total)}.`, echo));
    return plan(eq, H, st);
  }
  const countT = (n, e, F) => { const x = []; for (let k = 1; k <= n; k++) x.push(F(r6(k * e))); return (n <= 6 ? x.slice(0, -1) : [x[0], x[1], '...', x[n - 2]]).join(', ') + ', ' + Q; };
  // the running count written at the end of each equal part; the last is "?" until the answer
  const counts = (x, y, e, F, q) => { const n = x.length - 1, skip = Math.max(1, Math.ceil(Math.max(...[e * n].map(v => wOf(F(r6(v)), 19))) / ((x[1] - x[0]) || 1)));
    let g = ''; for (let k = 1; k <= n; k++) if (k === n || (k % skip === 0 && n - k >= skip)) g += M('ct', tx(Math.min(x[k], x[n] - wOf(F(r6(k * e)), 21) / 2 + 12), y, k === n && q ? '?' : F(r6(k * e)), { sz: 21, c: k === n ? (q ? C.q[1] : BL) : OUT })); return g; };
  // add the parts one sum a step (at most 4 steps: the first ones share a step)
  function sums(st, v, F, pic, c, end) {
    const N = v.length - 1, per = Math.ceil(N / 4); let tot = v[0], i = 1; const first = N - per * (Math.ceil(N / per) - 1);
    while (i < v.length) {
      const take = i === 1 ? first : per, s = [];
      for (let k = 0; k < take; k++, i++) { const was = tot; tot = r6(tot + v[i]); s.push([was, i, tot]); }
      const last = i >= v.length;
      st.push([(last ? 'Add the last part. ' : st.sumOn ? 'Add the next part.' + br : 'Add the first two parts.' + br) + s.map(([a, k, t], j) => `${!st.sumOn && j === 0 && k === 1 ? chip(c(0), F(a)) : F(a)} + ${chip(c(k), F(v[k]))} = ${last && j === s.length - 1 ? chip('a', F(t)) : B(F(t))}`).join('. ') + '.' + (last ? end : ''), pic(i, tot, last), (q, $) => { q.draw($('u').map(g => g.querySelector('path'))); if (last) q.appear($('ans')); }, last ? 'w' : undefined]);
      st.sumOn = true;
    }
  }

  /* ================================================================ part-whole: the whole is "?" */
  function whole(D, v, labels, W0, F, U, qr) {
    const n = v.length, ansT = U(W0), eq = eqOf(v.map(F), '+', F(W0)), sh = shapeOf(D.text, v), same = v.every(x => near(x, v[0]));
    if (sh) return perimeter(D, sh, W0, F, U, ansT, eq);
    if (same && n >= 3) return equal(D, n, v[0], W0, F, U, false, eq);
    const nm = partNames(D, v, labels), an = D.mid ? null : askNoun(D.text), dv = [...new Set(v)], c = i => n <= 3 ? SEQ[i] : SEQ[dv.indexOf(v[i]) % 4];
    const H = n === 2 ? 318 : 268, BY = 92, NY = 272, units = isI(W0) && W0 <= 20 && v.every(isI);
    const geo = W => { const w = fitW(v, W - 2 * X0, Math.min(58, 380 / n)), x = [X0]; w.forEach((z, i) => x.push(x[i] + z)); return { w, x }; };
    const ansL = !qr && an && ansT === F(W0) ? `${ansT} ${an}` : ansT;
    const pic = o => W => { const g = geo(W); let s = slot(X0, BY, W - 2 * X0);
      if (o.w) s += over(X0, W - X0, BY, ansL, o.w);
      v.forEach((x, i) => { if (i >= o.n) return; s += cell('p' + i, g.x[i], BY, g.w[i], F(x), c(i)); if (units && g.w[i] / x > 9) s += ticks(g.x[i], BY, g.w[i], x, C[c(i)][1]); if (nm) s += M('n' + i, tx(g.x[i] + g.w[i] / 2, BY + BH + 20, nm[i], { sz: fitSize(nm[i], g.w[i] + 14, 21), c: C[c(i)][1] })); });
      return s + (o.low ? o.low(W, g) : ''); };
    const grow = i => (q, $) => { q.grow($('p' + i).map(g => g.querySelector('rect')), { from: 'left' }).fade([...$(`p${i}t`), ...$('n' + i)], { ms: 200 }); };
    const what = i => nm ? `${B(F(v[i]))} ${esc(nm[i])}` : null, st = [];
    if (n === 2) {
      st.push([nm ? `${what(0)}. That is one part: ${chip('o', F(v[0]))}.` : `One part is ${chip('o', U(v[0]))}.`, pic({ n: 1 }), grow(0)]);
      st.push([nm ? `${what(1)}. Put that part next to it: ${chip('g', F(v[1]))}.` : `The other part is ${chip('g', U(v[1]))}.`, pic({ n: 2 }), grow(1)]);
    } else st.push([`The parts are ${andL(v.map((x, i) => chip(c(i), F(x))))}.`, pic({ n }), (q, $) => v.forEach((_, i) => { q.grow($('p' + i).map(g => g.querySelector('rect')), { from: 'left', ms: Math.min(500, 2000 / n) }).fade([...$(`p${i}t`), ...$('n' + i)], { ms: 120 }); })]);
    st.push([`We know ${n === 2 ? 'both parts' : 'every part'}. The whole is ${Q}. Put the parts together: <b>add</b>.`, pic({ n, w: 'q', low: W => logic(W, n === 2 ? 236 : 222, 'Parts', 'Whole', '+') }), (q, $) => { q.appear($('q')); logicMo(q, $); }]);
    const end = END(`The parts make the whole: ${v.map(F).join(' + ')} = ${F(W0)}.`, `${andL(v.map(x => B(esc(F(x)))))} make ${B(esc(ansT))}.`);
    if (n === 2) {
      const js = jumpsAdd(v[0], v[1]), mid = r6(v[0] + js[0]), ln = (k, a) => W => line(W, NY, v[0], js, k, a, F, C.o[1]);
      if (js.length === 2) st.push([`Add ${chip('g', F(v[1]))} in 2 jumps: ${F(js[0])}, then ${F(js[1])}.${br}${F(v[0])} + ${F(js[0])} = ${B(F(mid))}.`, pic({ n, w: 'q', low: ln(1, 0) }), hopMo(0)]);
      st.push([(js.length === 2 ? `${F(mid)} + ${F(js[1])} = ` : `${F(v[0])} + ${F(v[1])} = `) + `${chip('a', F(W0))}. The whole is ${chip('a', ansL)}.` + end, pic({ n, w: 'a', low: ln(js.length, 1) }), (q, $) => { hopMo(js.length - 1)(q, $); q.appear($('ans')); }, 'w']);
    } else sums(st, v, F, (k, tot, last) => pic({ n, w: last ? 'a' : 'q', low: (W, g) => under('u', X0, g.x[k], BY + BH + (nm ? 30 : 0), F(tot), last) }), c, ` The whole is ${chip('a', ansL)}.` + end);
    return plan(eq, H, st);
  }
  // unit marks inside a part of a small whole, so it can be counted
  const ticks = (x, y, w, n, c) => { let g = ''; for (let k = 1; k < n; k++) g += `M${f2(x + k * w / n)} ${y + BH - 13}v11`; return g ? `<path d="${g}" stroke="${c}" stroke-width="2" opacity=".7" fill="none"/>` : ''; };

  /* ================================================================ part-whole: one part (or 2 equal parts) is "?" */
  function missing(D, W0, parts, labels, F, U) {
    // parts: [{ v, q }] in the bar's order; the "?" parts are equal
    const kn = parts.filter(p => !p.q), qs = parts.filter(p => p.q), X = qs[0].v, nq = qs.length, n = parts.length;
    const nm0 = partNames(D, kn.map(p => p.v), labels ? parts.map((p, i) => p.q ? null : labels[i]).filter(x => x != null) : null), wn = nounAfter(D.text, W0), leftW = /\bleft\b/i.test(D.text) ? 'left' : null;
    const nm = nm0 && (kn.length > 1 || labels) ? nm0 : null, units = isI(W0) && W0 <= 20 && parts.every(p => isI(p.v));
    const H = kn.length === 1 && nq === 1 ? 322 : 282, BY = 92, NY = 276, wT = wn && U(W0) === F(W0) ? `${F(W0)} ${wn.noun}` : U(W0);
    let ci = 0; const cc = parts.map(p => p.q ? 'q' : SEQ[ci++]), kv = [...new Set(kn.map(p => p.v))]; parts.forEach((p, i) => { if (!p.q && kn.length > 1) cc[i] = SEQ[kv.indexOf(p.v) % 4]; });
    // the known parts first, the "?" last, when two or more are known (so what is left is one piece)
    const ord = kn.length > 1 || nq > 1 ? parts.map((_, i) => i).sort((a, b) => (parts[a].q - parts[b].q) || a - b) : parts.map((_, i) => i);
    const geo = W => { const w = fitW(ord.map(i => parts[i].v), W - 2 * X0, 50), x = [X0]; w.forEach((z, i) => x.push(x[i] + z)); return { w, x }; };
    const pic = o => W => { const g = geo(W); let s = cell('w', X0, BY, W - 2 * X0, o.n ? '' : F(W0), 'w', { p: 'w' }) + over(X0, W - X0, BY, wT); let k = 0;
      ord.forEach((i, j) => { const p = parts[i]; if (p.q) { if (o.q) s += cell('x' + j, g.x[j], BY, g.w[j], o.ans ? F(X) : '?', o.ans ? 'a' : 'q', { p: 'p' + i }); } else if (k++ < o.n) s += cell('k' + (k - 1), g.x[j], BY, g.w[j], F(p.v), cc[i], { p: 'p' + i }) + (nm ? tx(g.x[j] + g.w[j] / 2, BY + BH + 20, nm[k - 1], { sz: fitSize(nm[k - 1], g.w[j] + 14, 20), c: C[cc[i]][1] }) : '');
        if (units && g.w[j] / p.v > 9 && (p.q ? o.q : k <= o.n)) s += ticks(g.x[j], BY, g.w[j], p.v, C[p.q ? (o.ans ? 'a' : 'q') : cc[i]][1]);
        if (p.q && o.q && leftW && nq === 1 && !o.low) s += tx(g.x[j] + g.w[j] / 2, BY + BH + 20, leftW, { sz: 20, c: o.ans ? BL : C.q[1] }); });
      return s + (o.low ? o.low(W, g) : ''); };
    const st = [[`We know the whole: ${B(esc(wT))}.`, pic({ n: 0 }), (q, $) => { q.grow($('w').map(g => g.querySelector('rect')), { from: 'left' }).fade($('wt'), { ms: 200 }); }]];
    const kT = kn.map(p => chip(cc[parts.indexOf(p)], U(p.v))), sub = [F(W0)].concat(kn.map(p => F(p.v)));
    st.push([(kn.length === 1 ? `One part is ${kT[0]}.` : `${kn.length} parts are ${andL(kT)}.`) + ` The ${nq > 1 ? `other ${nq} parts are` : kn.length === 1 && !leftW ? 'other part is' : 'part left is'} ${Q}.`, pic({ n: 9, q: 1 }), (q, $) => { kn.forEach((_, k) => q.grow($('k' + k).map(g => g.querySelector('rect')), { from: 'left' }).fade($(`k${k}t`), { ms: 150 })); q.fade(ord.map((_, j) => $('x' + j)[0]).filter(Boolean)); }]);
    st.push([`We know the whole and ${kn.length === 1 ? 'one part' : `${kn.length} parts`}. ${nq > 1 ? 'The rest' : 'One part'} is ${Q}. Take away what we know: <b>subtract</b>.`, pic({ n: 9, q: 1, low: W => logic(W, 236, nq > 1 || kn.length > 1 ? 'Whole, parts' : 'Whole, part', nq > 1 ? 'Rest' : 'Part', '-') }), logicMo]);
    const all = parts.map(p => F(p.v)), end = END(`The parts make the whole: ${all.join(' + ')} = ${F(W0)}.`, `${andL(all.map(x => B(esc(x))))} make ${B(esc(U(W0)))}.`);
    if (nq === 1 && kn.length === 1) {
      const a = kn[0].v, js = jumpsSub(W0, a), mid = r6(W0 + js[0]), kc = cc[parts.indexOf(kn[0])], ln = (k, s) => W => line(W, NY, W0, js, k, s, F, OUT, C[kc][1]);
      if (js.length === 2) st.push([`Take away ${chip(kc, F(a))} in 2 jumps: ${F(-js[0])}, then ${F(-js[1])}.${br}${F(W0)} − ${F(-js[0])} = ${B(F(mid))}.`, pic({ n: 9, q: 1, low: ln(1, 0) }), hopMo(0)]);
      st.push([(js.length === 2 ? `${F(mid)} − ${F(-js[1])} = ` : `${F(W0)} − ${F(a)} = `) + `${chip('a', F(X))}. ${leftW ? `${cap(U(X))} left.` : `The missing part is ${chip('a', U(X))}.`}` + end, pic({ n: 9, q: 1, ans: 1, low: ln(js.length, 1) }), (q, $) => { hopMo(js.length - 1)(q, $); q.light(ord.map((_, j) => $('x' + j)[0]).filter(Boolean).map(g => g.querySelector('rect'))); }, 'p']);
      return plan(eqOf(sub, '-', F(X)), H, st);
    }
    let left = W0; const rest = r6(X * nq);
    kn.forEach((p, k) => { const was = left; left = r6(left - p.v); const now = left, last = k === kn.length - 1 && nq === 1;
      st.push([`${last ? 'Take away the last part.' : k ? 'Take away the next part.' : 'Take away the first part.'}${br}${F(was)} − ${chip(cc[parts.indexOf(p)], F(p.v))} = ${last ? chip('a', F(left)) : B(F(left))}.` + (last ? ` ${leftW ? `${cap(U(X))} left.` : `The missing part is ${chip('a', U(X))}.`}` + end : ''),
        pic({ n: 9, q: 1, ans: last, low: (W, g) => under('u', g.x[k + 1], W - X0, BY + BH + (nm ? 30 : 0), F(now), last) }), (q, $) => { q.draw($('u').map(g => g.querySelector('path'))); if (last) q.light(ord.map((_, j) => $('x' + j)[0]).filter(Boolean).map(g => g.querySelector('rect'))); }, last ? 'p' : undefined]); });
    if (nq > 1) st.push([`${nq} equal parts are left. Equal parts: <b>divide</b>.${br}${F(rest)} ÷ ${nq} = ${chip('a', F(X))}. Each part is ${chip('a', U(X))}.` + end, pic({ n: 9, q: 1, ans: 1, low: (W, g) => under('u', g.x[kn.length], W - X0, BY + BH, F(rest)) }), (q, $) => q.light(ord.map((_, j) => $('x' + j)[0]).filter(Boolean).map(g => g.querySelector('rect'))), 'p']);
    return plan(eqOf(sub, '-', nq > 1 ? F(rest) : F(X)), H, st);
  }

  /* ================================================================ equal groups: the total is "?" */
  // "3 times as long": the two things compared, named by the story (red, blue) or by how many times
  function timesNames(text, n) {
    if (!/\btimes\s+(?:as|more)\b|\btimes (?:the|her|his|their)\b/i.test(text)) return null;
    const cs = [...new Set((text.match(/\b(red|blue|green|yellow|white|black|orange|purple|brown|pink)\b/gi) || []).map(x => x.toLowerCase()))]; if (cs.length === 2) return cs;
    const nm = [...new Set((text.match(/\b[A-Z][a-z]{2,8}\b(?=\s+(?:has|is|was|reads?|saves?|scores?|runs?|walks?|buys?|bought|picks?|makes?|sells?|collects?|jumps?|weighs?|pays?|spends?|earns?|drinks?|eats?))/g) || []).filter(x => !/^(The|She|There|This|That|They|Each|Who|What|How|One|Box|Bar|Rope)$/.test(x)))]; if (nm.length === 2) return nm;
    return ['1 time', `${n} times`];
  }
  // how many parts: a plain number, never money (6 parts, not QR 6 parts)
  const N = v => fmtU(v, '');
  function equal(D, n, e, tot, F, U, swap, eq) {
    if (n < 2 || n > 1000) return null;
    const sh = n >= 3 && n <= 8 && /perimeter/i.test(D.text) && !/how many sides/i.test(D.text) ? shapeOf(D.text, Array(n).fill(e)) : null;
    if (sh) return perimeter(D, sh, tot, F, U, U(tot), eq);
    const tn = timesNames(D.text, n), an = D.mid ? null : askNoun(D.text), ansT = an && U(tot) === F(tot) ? `${F(tot)} ${an}` : U(tot), ansS = U(tot), kids = low(D);
    const H = tn ? 372 : 300, BY = tn ? 170 : 92, LX = tn ? 96 : X0;
    const cells = n <= 12, xs = W => Array.from({ length: n + 1 }, (_, k) => LX + k * (W - X0 - LX) / n);
    const t10 = cells ? 0 : lead(n), r = n - t10, w10 = W => (W - X0 - LX) * t10 / n;
    const E = F(e), one = W => (W - X0 - LX) / n;
    const bar = (W, k, o) => { const x = xs(W), w = one(W); if (cells) { let s = ''; for (let i = 0; i < k; i++) s += cell('e' + i, x[i], BY, w, w >= 24 ? E : '', 'o'); return s; }
      // many parts: thin cells, the number once in the bracket under them
      let s = `<g data-m="e0"><rect x="${LX}" y="${BY}" width="${f2(w * k)}" height="${BH}" rx="4" fill="${C.o[0]}" stroke="${C.o[1]}" stroke-width="3"/>`, d = ''; if (w >= 5) for (let i = 1; i < k; i++) d += `M${f2(x[i])} ${BY}v${BH}`; s += `<path d="${d}" stroke="${C.o[1]}" stroke-width="1.6" fill="none"/></g>`;
      if (o && o.split && r) s += `<g data-m="e1"><rect x="${f2(LX + w10(W))}" y="${BY}" width="${f2(w * r)}" height="${BH}" rx="4" fill="${C.g[0]}" stroke="${C.g[1]}" stroke-width="3"/>${w >= 5 && r > 1 ? `<path d="${Array.from({ length: r - 1 }, (_, i) => `M${f2(x[t10 + i + 1])} ${BY}v${BH}`).join('')}" stroke="${C.g[1]}" stroke-width="1.6" fill="none"/>` : ''}</g>`; return s; };
    const pic = o => W => (tn ? tx(LX / 2 - 2, 40 + BH / 2 - 10, tn[0], { sz: fitSize(tn[0], LX, 21) }) + cell('one', LX, 30, Math.max(34, one(W)), E, 'o') + tx(LX / 2 - 2, BY + BH / 2, tn[1], { sz: fitSize(tn[1], LX, 21) }) : '') +
      (o.k < n || o.blank ? slot(LX, BY, W - X0 - LX) : '') + (o.k ? bar(W, o.k, o) : '') + (o.w ? over(LX, W - X0, BY, ansT, o.w) : '') + (o.low ? o.low(W, xs(W)) : '');
    const st = [], mult = kids ? '+' : '*', yy = BY + BH;
    if (tn) st.push([`One bar for ${esc(tn[0] === '1 time' ? '1 time' : tn[0])}: ${chip('o', U(e))}.`, pic({ k: 0, blank: 1 }), pop('one')]);
    else st.push([`One part is ${chip('o', U(e))}.`, pic({ k: cells ? 1 : 1, blank: 1 }), (q, $) => q.grow($('e0').map(g => g.querySelector('rect')), { from: 'left' })]);
    st.push([tn ? `${esc(tn[1] === `${n} times` ? 'The other bar' : cap(tn[1]))} is ${B(n + ' times')} that: copy the part ${n} times.` : `There are ${B(N(n))} equal parts. Each part is ${chip('o', E)}.`, pic({ k: n }), (q, $) => { if (!cells) return q.grow($('e0'), { from: 'left', ms: 1200 }); const el = Array.from({ length: n }, (_, i) => $('e' + i)[0]), s = tn && $('one')[0]; s ? q.move(el, { from: s, gap: Math.min(380, 2000 / n), ms: 600 }) : q.appear(el, { gap: Math.min(350, 2200 / n) }); }]);
    st.push([kids ? `The parts are equal. The whole is ${Q}. <b>Add</b> the same number again and again.` : `The parts are equal. The whole is ${Q}. Equal parts: <b>multiply</b>.`, pic({ k: n, w: 'q', low: W => logic(W, yy + 62, 'Equal parts', 'Whole', mult) }), (q, $) => { q.appear($('q')); logicMo(q, $); }]);
    const ord = swap ? [E, N(n)] : [N(n), E], why = 'Every part is the same size, so we can multiply instead of adding again and again.', echo = `${B(N(n))} groups of ${B(esc(U(e)))} make ${B(esc(ansS))}.`;
    const last = p => `${p}${ord[0]} × ${ord[1]} = ${chip('a', F(tot))}. The whole is ${chip('a', ansT)}.` + END(why, echo);
    if (cells) {
      const hops = (k, a) => W => { const x = xs(W), y = yy + 82; let s = `<line x1="${LX}" x2="${W - X0}" y1="${y}" y2="${y}" stroke="${DK}" stroke-width="3" stroke-linecap="round"/>` + `<line x1="${LX}" x2="${LX}" y1="${y - 8}" y2="${y + 8}" stroke="${DK}" stroke-width="3"/>` + tx(LX, y + 25, '0', { sz: 20, c: MUT }); const wd = one(W), sk = Math.max(1, Math.ceil((Math.max(...x.slice(1).map((_, i) => wOf(F(r6((i + 1) * e)), 20))) + 6) / wd));
        for (let i = 1; i <= k; i++) { const p = x[i - 1], b = x[i], h = Math.min(26, wd * 0.42), end = i === n, tw = v => wOf(F(r6(v)), 21) / 2, sh2 = end || (i % sk === 0 && n - i >= sk && b + tw(i * e) + 6 < Math.min(W - X0, W - 6 - tw(tot)) - tw(tot)); s += `<path data-m="hop" d="M${f2(p)} ${y - 4} Q${f2((p + b) / 2)} ${f2(y - 4 - 2 * h)} ${f2(b)} ${y - 4}" fill="none" stroke="${C.o[1]}" stroke-width="3.5" stroke-linecap="round"/>` + M('land', `<line x1="${f2(b)}" x2="${f2(b)}" y1="${y - 8}" y2="${y + 8}" stroke="${DK}" stroke-width="3"/>` + (wd >= 40 && (i === 1 || wOf('+' + E, 13) < wd) ? tx((p + b) / 2, y - h - 17, '+' + E, { sz: fitSize('+' + E, wd + 6, 19), c: C.o[1] }) : '') + (sh2 ? tx(Math.min(b, W - 6 - wOf(F(tot), 21) / 2), y + 25, end && !a ? '?' : F(r6(i * e)), { sz: 21, c: end ? (a ? BL : C.q[1]) : OUT }) : '')); }
        return s; };
      st.push([`Count by ${E}: ${countT(n, e, F)}.`, pic({ k: n, w: 'q', low: hops(n, 0) }), hopMo(0)]);
      st.push([last(''), pic({ k: n, w: 'a', low: hops(n, 1) }), pop('ans'), 't']);
    } else {
      const a = r6(t10 * e), b = r6(r * e), lo = (k, z) => W => r && k > 1 ? under2(LX, LX + w10(W), W - X0, yy, F(a), F(b), W) : under('u1', LX, LX + w10(W), yy, F(a), !r && z), dr = m => (q, $) => { q.fade($(m)); q.draw($(m).map(g => g.querySelector('path')), { with: true }); };
      if (r) { st.push([`Do ${N(t10)} parts first.${br}${N(t10)} × ${E} = ${B(F(a))}.`, pic({ k: n, w: 'q', split: 1, low: lo(1) }), dr('u1')]);
        st.push([`Now the other ${N(r)}.${br}${N(r)} × ${E} = ${B(F(b))}.`, pic({ k: n, w: 'q', split: 1, low: lo(2) }), dr('u2')]);
        st.push([last(`${F(a)} + ${F(b)} = ${F(tot)}. `), pic({ k: n, w: 'a', split: 1, low: lo(2) }), pop('ans'), 't']);
      } else { const p = Math.pow(10, Math.floor(Math.log10(t10) + 1e-9)), m = t10 / p; if (m > 1) st.push([`${N(p)} parts are ${N(p)} × ${E} = ${B(F(r6(p * e)))}.${br}There are ${m} sets of ${N(p)} parts.`, pic({ k: n, w: 'q', low: W => under('u1', LX, LX + (W - X0 - LX) / m, yy, F(r6(p * e))) }), dr('u1')]);
        st.push([last(m > 1 ? `${m} × ${F(r6(p * e))} = ${F(tot)}. ` : ''), pic({ k: n, w: 'a' }), pop('ans'), 't']); }
    }
    return plan(eq || eqOf(ord, '*', F(tot)), H, st);
  }

  /* ================================================================ share: one part is "?" (and a fraction / percent of an amount) */
  const FR = { 2: 'half', 3: 'third', 4: 'fourth', 5: 'fifth', 6: 'sixth', 8: 'eighth', 10: 'tenth' };
  const person = (x, y, c) => `<circle cx="${f2(x)}" cy="${y - 17}" r="8.5" fill="${C[c][0]}" stroke="${C[c][1]}" stroke-width="2.5"/><path d="M${f2(x - 13)} ${y + 8} v-6 q0 -8 8 -8 h10 q8 0 8 8 v6 Z" fill="${C[c][0]}" stroke="${C[c][1]}" stroke-width="2.5" stroke-linejoin="round"/>`;
  function share(D, tot, n, e, F, U, fr) {
    // fr: { a, pct } = a of the n parts are asked for (3 fourths of 12; 30% of 60)
    if (n < 1 || n > 1000) return null;
    const wn = nounAfter(D.text, tot), wT = wn && U(tot) === F(tot) ? `${F(tot)} ${wn.noun}` : U(tot), cells = n <= 12, take = fr && fr.a > 1 ? fr.a : 0, unit = fr && !fr.scale ? (fr.pct ? `${N(r6(100 / n))}%` : `1/${n}`) : '';
    const fm = /\b([A-Z][a-z]{2,9}) and (?:(?:his|her) )?(\d+) (friends|classmates|cousins|brothers|sisters)\b/.exec(D.text), who = !fr && n <= 8 && (fm && +fm[2] + 1 === n ? { me: fm[1], k: +fm[2], w: fm[3] } : /\b(children|friends|people|students|girls|boys|players|classmates)\b/i.test(D.text) && new RegExp('(?<![\\d.,])' + n + '\\s+(?:children|friends|people|students|girls|boys|players|classmates)\\b', 'i').test(D.text) ? { k: n } : null);
    const H = who ? 352 : 300, BY = who ? 150 : 92, yy = BY + BH, x = W => Array.from({ length: n + 1 }, (_, k) => X0 + k * (W - 2 * X0) / n);
    // the quotient in two easy shares: the biggest place first (145 = 100 + 45: 20 and 9)
    const q1 = isI(e) && e > 10 && isI(tot) ? lead(e) : 0, q2 = q1 ? e - q1 : 0, two = q1 && q2;
    const many = (W, c) => { let d = ''; const w = (W - 2 * X0) / n; if (w >= 5) for (let i = 1; i < n; i++) d += `M${f2(X0 + i * w)} ${BY}v${BH}`; return `<g data-m="e0"><rect x="${X0}" y="${BY}" width="${W - 2 * X0}" height="${BH}" rx="4" fill="${C[c][0]}" stroke="${C[c][1]}" stroke-width="3"/><path data-m="cut" d="${d}" stroke="${C[c][1]}" stroke-width="1.6" fill="none"/></g>`; };
    const pic = o => W => { const g = x(W), w = g[1] - g[0]; let s = over(X0, W - X0, BY, wT);
      if (who) for (let i = 0; i < n; i++) s += M('ppl', person(g[i] + w / 2, 40, who.me ? (i ? 'g' : 'o') : 'o'));
      if (!o.cut) s += cell('w', X0, BY, W - 2 * X0, F(tot), 'w');
      else if (cells) for (let i = 0; i < n; i++) s += cell('e' + i, g[i], BY, w, w < 20 ? '' : o.v === 2 ? F(q1) : o.v ? F(e) : '?', o.v === 1 ? (take && o.take ? (i < take ? 'a' : 'w') : 'a') : o.v === 2 ? 'o' : 'q', { p: 'e' + i });
      else s += many(W, o.v === 1 ? 'a' : 'q');
      if (unit && o.cut && !o.low && cells) s += M('un', nt(g[0] + w / 2, yy + 34, unit, 21, C.q[1]));
      return s + (o.low ? o.low(W, g) : ''); };
    const st = [], unitN = who ? 'person' : 'part', eqP = n === 1 ? `${B('1')} part: it stays whole` : `${B(N(n))} equal parts`;
    st.push([fr ? `The whole is ${B(esc(wT))}.${fr.pct ? ' That is 100%.' : ''}` : `We know the whole: ${B(esc(wT))}.`, pic({}), (q, $) => { q.grow($('w').map(g => g.querySelector('rect')), { from: 'left' }).fade($('wt'), { ms: 200 }); }]);
    st.push([who && who.me ? `${esc(who.me)} and ${who.k} ${who.w}: 1 + ${who.k} = ${n} people.${br}Cut the bar into ${eqP}.` : who ? `Cut the bar into ${eqP}: one for each ${unitN}.` : `Cut the bar into ${eqP}.${fr && !fr.scale ? ` Each part is ${fr.pct ? unit : `one ${FR[n] || `part of ${n}`}`}.` : ''}`, pic({ cut: 1 }), (q, $) => { if (who) q.appear($('ppl'), { gap: 160 }); if (cells) q.appear(Array.from({ length: n }, (_, i) => $('e' + i)[0]), { gap: Math.min(280, 2000 / n) }); else q.fade($('e0'), { ms: 700 }); q.fade($('un')); }]);
    st.push([`We know the whole. The parts are equal. One part is ${Q}. Share equally: <b>divide</b>.`, pic({ cut: 1, low: W => logic(W, yy + 58, 'Whole', 'One part', '/') }), logicMo]);
    const echo = `${B(N(n))} ${n === 1 ? 'part' : 'equal parts'} of ${B(esc(U(e)))} make ${B(esc(U(tot)))}.`, why = 'All the parts are the same size, so we divide the whole by the number of parts.', endL = END(why, echo), ones = who ? `Each person gets ${chip('a', U(e))}.` : `${fr && fr.rest && !take ? 'Take away ' + fr.rest + ' parts. One part is left:' : 'One part is'} ${chip('a', U(e))}.`;
    const row = (W, y, v, c, l, t) => { const L = 74, w = (W - X0 - L) / n; let s = tx(L / 2 + 4, y + 21, F(l), { sz: fitSize(F(l), 62, 23) }); if (n <= 12 && w >= 22) for (let i = 0; i < n; i++) s += cell(t + i, L + i * w, y, w, F(v), c, { h: 42, sz: fitSize(F(v), w, 23) }); else s += cell(t + '0', L, y, W - X0 - L, `${N(n)} parts of ${F(v)}`, c, { h: 42, sz: 22 }); return s; };
    if (two) {
      const a = r6(q1 * n), b = r6(q2 * n), low2 = k => W => row(W, yy + 18, q1, 'o', a, 'r') + (k > 1 ? row(W, yy + 70, q2, 'g', b, 's') : '');
      const ap = t => (q, $) => q.appear(Array.from({ length: n }, (_, i) => $(t + i)[0]).filter(Boolean), { gap: Math.min(220, 1600 / n) });
      st.push([`Split ${F(tot)} into ${F(a)} and ${F(b)}. Share ${F(a)} first.${br}${chip('o', F(a))} ÷ ${N(n)} = ${B(F(q1))}.`, pic({ cut: 1, low: low2(1) }), ap('r')]);
      st.push([`Share the other ${F(b)}.${br}${chip('g', F(b))} ÷ ${N(n)} = ${B(F(q2))}.`, pic({ cut: 1, low: low2(2) }), ap('s')]);
      st.push([`${F(q1)} + ${F(q2)} = ${chip('a', F(e))}. ${ones}` + (take ? '' : endL), pic({ cut: 1, v: 1, low: low2(2) }), (q, $) => q.light($('e0').concat($('e1')).map(g => g.querySelector('rect'))), take ? undefined : 'e']);
    } else {
      const dots = isI(e) && e >= 1 && e <= 10 && tot <= 40 && cells;
      // the dots fall in short rows under each part (5 and 5, 4 and 3), so they can be counted at a glance
      const deal = (W, g) => { let s = ''; const w = g[1] - g[0], most = clampN(Math.floor((w - 4) / 21), 1, 5), per = e <= most ? e : Math.ceil(e / 2) <= most ? Math.ceil(e / 2) : most; for (let j = 0; j < e; j++) for (let i = 0; i < n; i++) { const row = Math.floor(j / per), k = Math.min(per, e - row * per); s += `<circle data-m="dot" cx="${f2(g[i] + w / 2 + (j % per - (k - 1) / 2) * 21)}" cy="${f2(yy + 22 + row * 21)}" r="8" fill="${C.o[0]}" stroke="${C.o[1]}" stroke-width="2.5"/>`; } return s; };
      if (dots) st.push([`Share ${F(tot)}, one at a time, until none are left. How many in each part?`, pic({ cut: 1, low: deal }), (q, $) => q.appear($('dot'), { gap: Math.min(170, 2600 / tot), ms: 160 })]);
      else st.push([`Think: ${N(n)} times what number is ${F(tot)}?${br}${N(n)} × ${Q} = ${F(tot)}.`, pic({ cut: 1, low: W => M('tk', tx(W / 2, yy + 50, `${N(n)} × ? = ${F(tot)}`, { sz: 30 })) }), pop('tk')]);
      st.push([`${F(tot)} ÷ ${N(n)} = ${chip('a', F(e))}. ${ones}` + (take ? '' : endL), pic({ cut: 1, v: 1, low: dots ? deal : W => M('tk', nt(W / 2, yy + 50, `${N(n)} × ${F(e)} = ${F(tot)}`, 30, OUT)) }), (q, $) => q.light(Array.from({ length: n }, (_, i) => $('e' + i)[0]).filter(Boolean).map(g => g.querySelector('rect'))), take ? undefined : 'e']);
    }
    if (take) { const A = r6(take * e), nm = fr.pct ? `${N(fr.pct)}%` : `${take} ${(FR[n] || 'part')}${FR[n] === 'half' ? '' : 's'}`;
      if (cells) st.push([`${fr.scale ? `Read the scale from 0. ${fr.scale.length > 1 ? 'The arrows are' : 'It is'} ${andL(fr.scale.map(k => B(k)))} parts along.` : fr.rest ? `Take away ${fr.rest} ${FR[n] ? FR[n] + (fr.rest > 1 ? 's' : '') : fr.rest > 1 ? 'parts' : 'part'}. ${B(take + ' equal parts')} are left.` : `We want ${B(nm)}: ${take} equal parts.`} Equal parts: <b>multiply</b>.${br}${fr.scale && fr.scale.length > 1 ? fr.scale.slice(0, -1).map(k => `${k} × ${F(e)} = ${chip('a', F(r6(k * e)))}. `).join('') : ''}${take} × ${F(e)} = ${chip('a', F(A))}.` + END(`One part is ${F(e)}, so ${take} parts are ${F(A)}.`, fr.scale ? `${take} parts of ${B(esc(U(e)))} make ${B(esc(U(A)))}.` : fr.rest ? `${B(esc(U(A)))} left.` : `${B(nm)} of ${B(esc(U(tot)))} is ${B(esc(U(A)))}.`), pic({ cut: 1, v: 1, take: 1, low: (W, g) => under('u', X0, g[take], yy, F(A), true) }), (q, $) => { q.fade($('u')); q.draw($('u').map(g => g.querySelector('path')), { with: true }); }, 'e']);
      else return null; }
    if (fr && fr.scale) return plan(eqOf([String(take), F(e)], '*', F(r6(take * e))), H, st);
    return plan(take ? (fr.pct ? eqW([`${N(fr.pct)}%`], F(r6(take * e)), F(tot)) : eqW([`${take}/${n}`], F(r6(take * e)), F(tot))) : fr && !fr.pct ? eqW([`1/${n}`], F(e), F(tot)) : fr ? eqW([unit], F(e), F(tot)) : eqOf([F(tot), N(n)], '/', F(e)), H, st);
  }
  // "3/4 of 12 ="
  const eqW = (l, a, of) => done => `<span class="eq-g">${TK.util.fracText ? TK.util.fracText(l[0]) : esc(l[0])}</span><span class="eq-w">of</span>${TK.EQ.g(of)}<span class="eq-op">=</span>${TK.EQ.a(a, done)}`;

  /* ================================================================ how many groups */
  function groups(D, tot, e, n, F, U, eT, times) {
    // times: "how many times as long": the count is said as "3 times"
    // eT: "1/3" when each part is a unit fraction (2 ÷ 1/3): every whole is cut into thirds
    const um = eT && /^1\/(\d+)$/.exec(String(eT).trim()), an = D.mid ? null : askNoun(D.text), nT = times ? `${N(n)} times` : an ? `${N(n)} ${n === 1 ? an.replace(/s$/, '') : an}` : `${N(n)} ${n === 1 ? 'part' : 'parts'}`;
    if (!isI(n) || n < 1) return um ? null : remain(D, tot, e, F, U);
    const BY = 92, yy = BY + BH, H = 306;
    if (um) {
      const d = +um[1]; if (!isI(tot) || tot < 1 || tot > 10 || d > 12 || tot * d !== n) return null; const nm = FR[d] || `1/${d} part`, pls = d === 2 ? 'halves' : nm + 's';
      const pic = o => W => { const w = (W - 2 * X0) / tot; let s = over(X0, W - X0, BY, U(tot)); for (let i = 0; i < tot; i++) { s += cell('w' + i, X0 + i * w, BY, w, o.cut ? '' : '1', 'w'); const u = w / d; if (o.cut && (o.cut > 1 || i === 0)) for (let k = 0; k < d; k++) s += cell('f', X0 + i * w + k * u, BY + 5, u, u >= 24 ? `1/${d}` : '', i % 2 ? 'g' : 'o', { h: BH - 10, sz: Math.min(26, u * 0.75) }); if (o.ct && (tot * 0 + w > 34 || i === tot - 1 || i % 2 === 1)) s += M('ct', tx(X0 + (i + 1) * w - 12, yy + 24, F((i + 1) * d), { sz: 22, c: i === tot - 1 ? BL : OUT })); }
        return s + (o.low ? o.low(W) : ''); };
      const st = [[`We know the whole: ${B(esc(U(tot)))}. Draw ${B(F(tot))} ${tot === 1 ? 'whole' : 'wholes'}.`, pic({}), (q, $) => q.appear(Array.from({ length: tot }, (_, i) => $('w' + i)[0]))],
        [`Each part is one ${nm}. Cut 1 whole into ${pls}: ${B(d)} parts.`, pic({ cut: 1 }), pop('f')],
        [`We know the whole and the size of one part. How many parts is ${Q}. How many fit? <b>Divide</b>.`, pic({ cut: 1, low: W => logic(W, yy + 62, 'Whole, one part', 'How many', '/') }), logicMo],
        tot > 1 ? [`Cut every whole into ${pls}. Each whole has ${B(d)} parts.${br}${F(tot)} wholes have ${F(tot)} × ${d} parts.`, pic({ cut: 2 }), (q, $) => q.appear($('f').slice(d), { gap: Math.min(220, 2400 / n) })] : null,
        [`Count: ${n <= 6 * d && tot <= 6 ? Array.from({ length: tot }, (_, i) => i === tot - 1 ? chip('a', N(n)) : F((i + 1) * d)).join(', ') : chip('a', N(n))}. ${chip('a', nT)}.` + END(`Each whole has ${d} ${pls}, so ${F(tot)} × ${d} = ${N(n)}.`, `There are ${B(N(n))} ${pls} in ${B(F(tot))}.`), pic({ cut: 2, ct: 1 }), pop('ct'), 'g']];
      return plan(done => TK.EQ.g(F(tot)) + TK.EQ.op('/') + `<span class="eq-g">${TK.util.fracText(`1/${d}`)}</span><span class="eq-op">=</span>` + TK.EQ.a(N(n), done), H, st);
    }
    const wn = nounAfter(D.text, tot), wT = wn && U(tot) === F(tot) ? `${F(tot)} ${wn.noun}` : U(tot), cells = n <= 12, E = F(e), t10 = cells ? n : lead(n), r = n - t10;
    if (n > 1000) return null;
    const xs = W => Array.from({ length: Math.min(n, 1000) + 1 }, (_, k) => X0 + k * (W - 2 * X0) / n);
    const pic = o => W => { const x = xs(W), w = x[1] - x[0]; let s = cell('w', X0, BY, W - 2 * X0, o.k ? '' : F(tot), 'w') + over(X0, W - X0, BY, wT);
      if (cells) for (let i = 0; i < o.k; i++) s += cell('e' + i, x[i], BY, w, w >= 20 ? E : '', i % 2 ? 'g' : 'o', { p: 'e' + i });
      else if (o.k === 1) s += cell('e0', x[0], BY, Math.max(w, 26), E, 'o');
      else if (o.k) { const a = (W - 2 * X0) * t10 / n; s += cell('A', X0, BY, a, `${N(t10)} parts`, 'o'); if (r && o.k > 2) s += cell('B', X0 + a, BY, W - 2 * X0 - a, W - 2 * X0 - a > 76 ? `${N(r)} parts` : N(r), 'g'); }
      return s + (o.low ? o.low(W, x) : ''); };
    const st = [[`We know the whole: ${B(esc(wT))}.`, pic({ k: 0 }), (q, $) => q.grow($('w').map(g => g.querySelector('rect')), { from: 'left' }).fade($('wt'), { ms: 200 })],
      [`One part is ${chip('o', U(e))}. Mark one part.`, pic({ k: 1 }), (q, $) => q.grow($('e0').map(g => g.querySelector('rect')), { from: 'left' }).fade($('e0t'), { ms: 200 })],
      [`We know the whole and one part. How many parts is ${Q}. How many ${E}s fit in ${F(tot)}? <b>Divide</b>.`, pic({ k: 1, low: W => logic(W, yy + 62, 'Whole, one part', 'How many', '/') }), logicMo]];
    const end = END(`${N(n)} × ${E} = ${F(tot)}.`, times ? `${B(esc(U(tot)))} is ${B(N(n))} times ${B(esc(U(e)))}.` : `There are ${B(N(n))} groups of ${B(esc(U(e)))} in ${B(esc(U(tot)))}.`), fin2 = `${F(tot)} ÷ ${E} = ${chip('a', N(n))}. ${chip('a', nT)}.` + end;
    if (cells) {
      const ct = (W, x) => counts(x, yy + 24, e, F, false).replace(new RegExp(BL.replace(/[()]/g, '\\$&'), 'g'), OUT);
      const nums = (W, x) => { let s = ''; const w = x[1] - x[0], rr = Math.min(14, w / 2 - 2); for (let i = 0; i < n; i++) s += M('nm', `<circle cx="${f2(x[i] + w / 2)}" cy="${yy + 62}" r="${f2(rr)}" fill="${BL}"/>` + tx(x[i] + w / 2, yy + 63, i + 1, { sz: rr * 1.25, c: '#fff' })); return s + M('u', brace(X0, W - X0, yy + 88, 1, BL)) + M('ans', tx(W / 2, yy + 122, nT, { sz: 25, c: BL })); };
      st.push([`Fit in ${E}s until we reach ${F(tot)}: ${n <= 6 ? Array.from({ length: n }, (_, i) => F(r6((i + 1) * e))).join(', ') : `${E}, ${F(r6(2 * e))}, ... ${F(tot)}`}.`, pic({ k: n, low: ct }), (q, $) => { const g = Math.min(420, 2500 / n); q.appear(Array.from({ length: n }, (_, i) => $('e' + i)[0]).slice(1), { gap: g }); q.appear($('ct'), { gap: g, with: true }); }]);
      st.push([`Count the parts. ${fin2}`, pic({ k: n, low: (W, x) => ct(W, x) + nums(W, x) }), (q, $) => { q.appear($('nm'), { gap: Math.min(260, 2000 / n) }).draw($('u').map(g => g.firstChild)).appear($('ans')); }, 'g']);
    } else {
      const a = r6(t10 * e), b = r6(r * e), aw = W => X0 + (W - 2 * X0) * t10 / n, lo = (k, z) => W => (r && k > 1 ? under2(X0, aw(W), W - X0, yy, F(a), F(b), W) : under('u1', X0, aw(W), yy, F(a))) + (z ? M('ans', tx(W / 2, yy + 92, nT, { sz: 27, c: BL })) : ''), gr = (m, u) => (q, $) => { q.grow($(m).map(g => g.querySelector('rect')), { from: 'left', ms: 900 }).fade([...$(m + 't'), ...$(u)]); };
      st.push([`Fit in ${N(t10)} parts first.${br}${N(t10)} × ${E} = ${B(F(a))}.`, pic({ k: 2, low: lo(1) }), gr('A', 'u1')]);
      if (r) st.push([`${F(r6(tot - a))} is left. Fit in ${N(r)} more.${br}${N(r)} × ${E} = ${B(F(b))}.`, pic({ k: 3, low: lo(2) }), gr('B', 'u2')]);
      st.push([(r ? `${N(t10)} + ${N(r)} = ${N(n)}. ` : '') + fin2, pic({ k: 3, low: lo(2, 1) }), pop('ans'), 'g']);
    }
    return plan(eqOf([F(tot), E], '/', N(n)), H, st);
  }

  // equal groups with some left over ("26 children, 4 in each car"): the full groups, the part left, then what the story asks
  function remain(D, tot, e, F, U) {
    const n = Math.floor(tot / e + 1e-9), left = r6(tot - n * e); if (!isI(tot) || !isI(e) || n < 1 || left <= 0) return null;
    // more than 14 groups: the first 3, dots, and the last one are drawn
    const nos = n <= 14 ? Array.from({ length: n }, (_, i) => i + 1) : [1, 2, 3, 0, n], N = nos.length;
    const BY = 92, yy = BY + BH, H = 306, t = D.text, E = F(e), wn = nounAfter(t, tot), wT = wn && U(tot) === F(tot) ? `${F(tot)} ${wn.noun}` : U(tot), an = askNoun(t), nn = an && !/^full$/i.test(an) ? ' ' + an : (/how many full ([a-z]+)/i.exec(t) || [])[1] ? ' ' + /how many full ([a-z]+)/i.exec(t)[1] : '';
    const ask = /left ?over|are left|remain/i.test(t.split('?')[0]) ? 'left' : /\bneed(?:ed|s)?\b/i.test(t) ? 'up' : /\bfull\b|\bcan\b/i.test(t) ? 'down' : '';
    if (!ask && /\beach\b[^?]*\?/i.test(t) && /share/i.test(t)) return null;   // 7 cakes for 2 children: a fraction, not a remainder
    const xs = W => { const w = fitW(Array(N).fill(e).concat(left), W - 2 * X0, 30), x = [X0]; w.forEach((z, i) => x.push(x[i] + z)); return x; };
    const pic = o => W => { const x = xs(W); let s = cell('w', X0, BY, W - 2 * X0, o.k ? '' : F(tot), 'w') + over(X0, W - X0, BY, wT);
      for (let i = 0; i < Math.min(o.k, N); i++) s += nos[i] ? cell('e' + i, x[i], BY, x[i + 1] - x[i], E, i % 2 ? 'g' : 'o') : M('e' + i, tx((x[i] + x[i + 1]) / 2, BY + BH / 2 - 4, '…', { sz: 34, c: OUT }));
      if (o.k > N) s += cell('lf', x[N], BY, x[N + 1] - x[N], F(left), 'y');
      if (o.c) { for (let i = 0; i < N; i++) if (nos[i]) s += M('nm', `<circle cx="${f2((x[i] + x[i + 1]) / 2)}" cy="${yy + 28}" r="14" fill="${BL}"/>` + tx((x[i] + x[i + 1]) / 2, yy + 29, nos[i], { sz: nos[i] > 99 ? 14 : 18, c: '#fff' })); s += M('nl', tx((x[N] + x[N + 1]) / 2, yy + 28, 'left', { sz: 20, c: C.y[1] })) + M('ans', tx(W / 2, yy + 84, o.c, { sz: 28, c: BL })); }
      return s + (o.low ? o.low(W) : ''); };
    const res = `${fmtU(n, '')} r ${F(left)}`, fin2 = ask === 'left' ? `${F(left)} left over` : ask === 'up' ? `${fmtU(n + 1, '')}${nn}` : ask === 'down' ? `${fmtU(n, '')}${nn}` : res;
    const tail = ask === 'left' ? ` ${chip('a', fin2)}.` : ask === 'up' ? ` The ${F(left)} left need one more: ${n} + 1 = ${chip('a', fin2)}.` : ask === 'down' ? ` Only full groups count: ${chip('a', fin2)}.` : ` ${fmtU(n, '')} groups and ${F(left)} left.`;
    return plan(eqOf([F(tot), E], '/', res), H, [[`We know the whole: ${B(esc(wT))}.`, pic({ k: 0 }), (q, $) => q.grow($('w').map(g => g.querySelector('rect')), { from: 'left' }).fade($('wt'), { ms: 200 })],
      [`One group is ${chip('o', U(e))}. Mark one group.`, pic({ k: 1 }), (q, $) => q.grow($('e0').map(g => g.querySelector('rect')), { from: 'left' }).fade($('e0t'), { ms: 200 })],
      [`We know the whole and one group. How many groups is ${Q}. How many ${E}s fit in ${F(tot)}? <b>Divide</b>.`, pic({ k: 1, low: W => logic(W, yy + 62, 'Whole, one part', 'How many', '/') }), logicMo],
      [`Fit in ${E}s until no more fit. ${fmtU(n, '')} × ${E} = ${B(F(n * e))}.${br}${F(tot)} − ${F(n * e)} = ${chip('y', F(left))} left.`, pic({ k: N + 1 }), (q, $) => { q.appear(Array.from({ length: N }, (_, i) => $('e' + i)[0]).slice(1), { gap: Math.min(420, 2400 / N) }); q.appear($('lf')); }],
      [`${F(tot)} ÷ ${E} = ${chip('a', res)}.${tail}` + END(`${fmtU(n, '')} × ${E} = ${F(n * e)}, and ${F(n * e)} + ${F(left)} = ${F(tot)}.`, `${B(F(tot))} is ${B(fmtU(n, ''))} groups of ${B(E)} and ${B(F(left))} left.`), pic({ k: N + 1, c: fin2 }), (q, $) => { q.appear($('nm'), { gap: Math.min(260, 1800 / n) }).appear($('nl')).appear($('ans')); }, 'g']]);
  }

  /* ================================================================ compare two bars */
  const LX = 98;
  function cmpFrame(names, vals, o) {
    // two bars that start on the same line; returns the drawing for one state
    const mx = Math.max(...vals), Y = [28, 118], lx = names ? LX : X0;
    return (W, s) => { const u = (W - lx - X0) / mx, wd = vals.map(v => Math.max(44, v * u)); let g = '';
      const sm = vals[0] <= vals[1] ? 0 : 1, bg = 1 - sm;
      [0, 1].forEach(i => { if (names) g += nameAt(lx / 2, Y[i] + BH / 2, names[i], lx - 10); if (s.on > i || s.show && s.show[i]) g += cell('b' + i, lx, Y[i], wd[i], s.hide === i ? '?' : s.t && s.t[i] != null ? s.t[i] : o.F(vals[i]), s.hide === i ? 'q' : s.blue === i ? 'a' : o.c[i]); else if (names) g += slot(lx, Y[i], Math.min(90, W - lx - X0)); });
      if (s.on > 1) g += `<path data-m="ln" d="M${lx} 14 V${Y[1] + BH + 14}" stroke="${OUT}" stroke-width="3" stroke-dasharray="7 6" fill="none"/>`;
      if (s.gap && wd[bg] - wd[sm] > 6) { g += `<path data-m="ln2" d="M${f2(lx + wd[bg])} ${Math.min(Y[bg], Y[sm]) - 8} V${Math.max(Y[bg], Y[sm]) + BH + 8}" stroke="${OUT}" stroke-width="3" stroke-dasharray="7 6" fill="none"/>` + cell('d', lx + wd[sm], Y[sm], wd[bg] - wd[sm], s.gap === 'q' ? '?' : s.gap, s.gapA ? 'a' : s.gap === 'q' ? 'q' : 'y'); }
      return g + (s.low ? s.low(W) : ''); };
  }
  const growB = i => (q, $) => { q.grow($('b' + i).map(g => g.querySelector('rect')), { from: 'left' }).fade($(`b${i}t`), { ms: 200 }); };
  function gap(D, a, b, names, F, U) {
    // how many more: the longer bar take away the shorter
    const bg = a > b ? 0 : 1, sm = 1 - bg, v = [a, b], big = v[bg], s = v[sm], X = r6(big - s), c = [bg ? 'g' : 'o', bg ? 'o' : 'g'], N = i => names ? esc(names[i]) : i === bg ? 'The long bar' : 'The short bar', NY = 268, H = 312;
    const fr = cmpFrame(names, v, { F, c }), pic = o => W => fr(W, o), up = jumpsUp(s, big, F(100) === 'QR 1'), js = up || jumpsSub(big, s), mid = r6(big + (up ? 0 : js[0])), ln = (k, z) => W => up ? line(W, NY, s, js, k, true, F, C.g[1], C.y[1]).replace(new RegExp(BL.replace(/[()]/g, '\\$&'), 'g'), C.o[1]) : line(W, NY, big, js, k, z, F, C.o[1], C.g[1]);
    const st = [[`${N(0)}: ${chip(c[0], U(a))}.`, pic({ on: 1 }), growB(0)], [`${N(1)}: ${chip(c[1], U(b))}. Start both bars on the same line.`, pic({ on: 2 }), (q, $) => { q.draw($('ln')); growB(1)(q, $); }],
      [`We know both bars. The gap is ${Q}. Take the short bar from the long bar: <b>subtract</b>.`, pic({ on: 2, gap: 'q', low: W => logic(W, 248, 'Both bars', 'Gap', '-') }), (q, $) => { q.draw($('ln2')).fade($('d')); logicMo(q, $); }]];
    const end = END(`${F(s)} + ${F(X)} = ${F(big)}.`, `${B(esc(U(big)))} is ${B(esc(U(X)))} more than ${B(esc(U(s)))}.`), g = ` The gap is ${chip('a', U(X))}.`;
    if (up) { st.push([`Count up from ${F(s)} to ${F(big)} to find ${F(big)} − ${F(s)}.${br}+${F(js[0])} to ${F(s + js[0])}, then +${F(js[1])} to ${F(big)}.`, pic({ on: 2, gap: 'q', low: ln(2, 1) }), hopMo(0)]);
      st.push([`${F(js[0])} + ${F(js[1])} = ${chip('a', F(X))}. So ${F(big)} − ${F(s)} = ${chip('a', F(X))}.${g}` + end, pic({ on: 2, gap: F(X), gapA: 1, low: ln(2, 1) }), (q, $) => q.light($('d').map(z => z.querySelector('rect'))), 'd']);
    } else { if (js.length === 2) st.push([`Take away ${chip('g', F(s))} in 2 jumps: ${F(-js[0])}, then ${F(-js[1])}.${br}${F(big)} − ${F(-js[0])} = ${B(F(mid))}.`, pic({ on: 2, gap: 'q', low: ln(1, 0) }), hopMo(0)]);
      st.push([(js.length === 2 ? `${F(mid)} − ${F(-js[1])} = ` : `${F(big)} − ${F(s)} = `) + `${chip('a', F(X))}.${g}` + end, pic({ on: 2, gap: F(X), gapA: 1, low: ln(js.length, 1) }), (q, $) => { hopMo(js.length - 1)(q, $); q.light($('d').map(z => z.querySelector('rect'))); }, 'd']); }
    return plan(eqOf([F(big), F(s)], '-', F(X)), H, st);
  }
  // one bar is known, the other is d more or fewer; tot = "how many altogether" (a second question: add the two bars)
  function other(D, k, d, more, nk, no, F, U, tot, word) {
    const X = r6(more ? k + d : k - d), c = ['o', 'g'], v = [k, X], fr = cmpFrame([nk, no], v, { F, c }), pic = o => W => fr(W, o), H = 312, NY = 268, js = more ? jumpsAdd(k, d) : jumpsSub(k, d), mid = r6(k + js[0]), ln = (n, z) => W => line(W, NY, k, js, n, z, F, C.o[1], C.y[1]);
    const w = word || (more ? 'more' : 'fewer'), No = esc(no), Nk = esc(nk), op = more ? '+' : '−';
    const st = [[`${Nk}: ${chip('o', U(k))}.`, pic({ on: 1 }), growB(0)],
      [`${No} has ${chip('y', U(d))} ${w}. So ${No}'s bar is ${more ? 'longer' : 'shorter'}.`, pic({ on: 2, hide: 1, gap: F(d) }), (q, $) => { q.draw($('ln')).fade($('b1')).fade($('d')); }],
      [`We know ${Nk}'s bar and the gap. The ${more ? 'long' : 'short'} bar is ${Q}. ${more ? 'It is more: <b>add</b>' : 'It is less: <b>subtract</b>'}.`, pic({ on: 2, hide: 1, gap: F(d), low: W => logic(W, 248, 'One bar, gap', more ? 'Long bar' : 'Short bar', more ? '+' : '-') }), logicMo]];
    const TOT = r6(k + X), end = tot ? '' : END(more ? `${No} is ${F(k)} and ${F(d)} more.` : `${F(X)} + ${F(d)} = ${F(k)}.`, `${B(esc(U(X)))} is ${B(esc(U(d)))} ${w} than ${B(esc(U(k)))}.`);
    if (js.length === 2 && !tot) st.push([`${F(k)} ${op} ${F(d)} in 2 jumps.${br}${F(k)} ${op} ${F(Math.abs(js[0]))} = ${B(F(mid))}.`, pic({ on: 2, hide: 1, gap: F(d), low: ln(1, 0) }), hopMo(0)]);
    st.push([(js.length === 2 && !tot ? `${F(mid)} ${op} ${F(Math.abs(js[1]))} = ` : `${F(k)} ${op} ${F(d)} = `) + `${chip(tot ? 'g' : 'a', F(X))}. ${No} has ${chip(tot ? 'g' : 'a', U(X))}.` + end, pic({ on: 2, blue: tot ? undefined : 1, gap: F(d), low: ln(js.length, 1) }), (q, $) => { hopMo(tot ? 0 : js.length - 1)(q, $); q.light($('b1').map(z => z.querySelector('rect'))); }, tot ? undefined : 'b']);
    if (tot) {
      const two = o => W => { const wd = fitW(v, W - 2 * X0, 60); return over(X0, W - X0, 92, U(TOT), o.w) + cell('b0', X0, 92, wd[0], F(k), 'o') + cell('b1', X0 + wd[0], 92, wd[1], F(X), 'g') + tx(X0 + wd[0] / 2, 176, nk, { sz: 21, c: C.o[1] }) + tx(X0 + wd[0] + wd[1] / 2, 176, no, { sz: 21, c: C.g[1] }) + (o.low ? o.low(W) : ''); };
      st.push([`How many in all? We know both parts. The whole is ${Q}. Put them together: <b>add</b>.`, two({ w: 'q', low: W => logic(W, 248, 'Parts', 'Whole', '+') }), logicMo]);
      st.push([`${F(k)} + ${F(X)} = ${chip('a', F(TOT))}.` + END(`The two bars together: ${Nk} ${F(k)} and ${No} ${F(X)}.`, `${B(Nk)} and ${B(No)} have ${B(esc(U(TOT)))} in all.`), two({ w: 'a' }), pop('ans'), 't']);
      const dot = '<span class="eq-op">·</span>';
      return plan(done => `${TK.EQ.g(`${nk} ${F(k)}`)}${dot}${TK.EQ.g(`${no} ${F(d)} ${w}`)}${dot}<span class="eq-w">In all</span>${TK.EQ.a(F(TOT), done)}`, H, st);
    }
    return plan(eqOf([F(k), F(d)], more ? '+' : '-', F(X)), H, st);
  }
  // which bar is longer / greater (no number to find); lab: the names or the sums written on the bars
  function which(D, a, b, names, F, U, word) {
    const eqv = near(a, b), bg = a >= b ? 0 : 1, v = [a, b], lowW = /^(shorter|lighter|smaller|fewer|less)$/.test(word || ''), w = eqv ? 'equal to' : word || 'greater', ab = lowW ? 1 - bg : bg, ob = 1 - ab, c = ['o', 'g'], fr = cmpFrame(names, v, { F, c }), pic = o => W => fr(W, o);
    const N = i => names ? esc(names[i]) : F(v[i]), has = /^(more|fewer|less)$/.test(w), st = [[`${names ? N(0) + ': ' : 'One bar is '}${chip('o', U(a))}.`, pic({ on: 1 }), growB(0)], [`${names ? N(1) + ': ' : 'The other bar is '}${chip('g', U(b))}. Start both bars on the same line.`, pic({ on: 2 }), (q, $) => { q.draw($('ln')); growB(1)(q, $); }]];
    const sym = eqv ? '=' : a > b ? '>' : '<', smb = `${F(a)} ${sym} ${F(b)}`, ln = eqv ? 'The bars are the same length' : `${N(ab)}${names ? (has ? ' has ' : ' is ') + w : ` is ${w}`}`;
    st.push([`${eqv ? 'They end at the same place.' : `Look at the ends. One bar is ${lowW ? 'shorter' : 'longer'}.`} ${chip('a', ln)}.` + END(`${F(v[bg])} ${eqv ? 'and ' + F(v[1 - bg]) + ' are the same number' : 'is more than ' + F(v[1 - bg])}.`, eqv ? `${B(F(a))} is equal to ${B(F(b))}.` : `${B(N(ab))} ${has && names ? 'has' : 'is'} ${w} than ${B(N(ob))}.`), W => fr(W, { on: 2, blue: eqv ? undefined : ab }) + M('sy', tx(W / 2, 236, smb, { sz: 34 })), (q, $) => { q.light($('b' + ab).map(z => z.querySelector('rect'))); q.appear($('sy')); }, 'b']);
    return plan(() => '', 272, st);
  }
  /* two sums compared ("14 + 7 ○ 14 + 9", "45 − 11 ○ 45 − 24"): each sum is a bar in parts. When a part is the same in both, the
     other part decides, with no working out; else the two totals are compared. a, b: [first, second], op '+' or '-' */
  function sentences(D, a, b, op, F) {
    const v = [a, b].map(p => r6(op === '+' ? p[0] + p[1] : p[0] - p[1])), S = [a, b].map(p => p.map(F).join(op === '+' ? ' + ' : ' − ')), minus = op === '-';
    const from = minus && near(a[1], b[1]) && !near(a[0], b[0]);
    if (minus && !from && !near(a[0], b[0])) return null;
    const k = minus ? 0 : near(a[0], b[0]) ? 0 : near(a[1], b[1]) ? 1 : near(a[0], b[1]) && near(a[1], b[0]) ? 2 : -1, eqv = near(v[0], v[1]), H = 300, Y = [44, 160], lx = X0;
    // the shared part first in both bars, so what is different sits at the ends
    const P = [a, b].map(p => k === 1 ? [p[1], p[0]] : minus ? [r6(p[0] - p[1]), p[1]] : p), swap2 = k === 2 ? [P[0], [P[1][1], P[1][0]]] : P;
    const pic = o => W => { const mx = Math.max(...swap2.map(p => p[0] + p[1])), u = (W - lx - X0) / mx; let g = '';
      swap2.forEach((p, j) => { if (j >= o.on) return; const w = fitW(p, Math.max(110, (p[0] + p[1]) * u), 50), y = Y[j]; g += tx(lx, y - 17, S[j], { a: 'start', sz: 23 });
        if (minus) g += cell('m' + j, lx, y, w[0], o.v ? F(v[j]) : '', o.v ? 'g' : 'w') + cell('x' + j, lx + w[0], y, w[1], '−' + F(p[1]), 'o');
        else g += cell('m' + j, lx, y, w[0], F(p[0]), k >= 0 ? 'w' : 'o') + cell('x' + j, lx + w[0], y, w[1], F(p[1]), k >= 0 && k < 2 ? 'o' : 'g');
        if (o.v && !minus) g += M('v' + j, tx(W - X0, y - 17, `= ${F(v[j])}`, { a: 'end', sz: 23 })); });
      return g + (o.sy ? M('sy', tx(W / 2, 266, `${S[0]}  ${o.sy}  ${S[1]}`, { sz: 32, c: BL })) : ''); };
    const g0 = j => (q, $) => { q.grow($('m' + j).map(g => g.querySelector('rect')), { from: 'left' }).fade($(`m${j}t`), { ms: 150 }).grow($('x' + j).map(g => g.querySelector('rect')), { from: 'left' }).fade($(`x${j}t`), { ms: 150 }); };
    const sy = eqv ? '=' : v[0] > v[1] ? '>' : '<', hi = v[0] >= v[1] ? 0 : 1, same = F(k === 1 ? a[1] : a[0]), oa = F(k === 1 ? a[0] : a[1]), ob = F(k === 1 ? b[0] : b[1]);
    const st = [[`Draw ${B(S[0])} as a bar.`, pic({ on: 1 }), g0(0)], [`Draw ${B(S[1])}. Start on the same line.`, pic({ on: 2 }), g0(1)]];
    let why;
    if (k === 2) { st.push([`Both bars have the same two parts: ${F(a[0])} and ${F(a[1])}. The order does not matter.`, pic({ on: 2 }), (q, $) => q.light(['m0', 'm1'].map(m => $(m)[0].querySelector('rect')))]); why = 'The same parts make the same whole.'; }
    else if (k >= 0) { st.push([from ? `Both take away ${chip('o', oa)}. Look at the start: ${B(F(a[0]))} and ${B(F(b[0]))}.` : minus ? `Both start with ${B(same)}. Look at what is taken away: ${chip('o', oa)} and ${chip('o', ob)}.` : `Both have ${B(same)}. Look at the other part: ${chip('o', oa)} and ${chip('o', ob)}.`, pic({ on: 2 }), (q, $) => q.light(['x0', 'x1'].map(m => $(m)[0].querySelector('rect')))]);
      why = eqv ? 'Both bars are the same.' : from ? `Start with more, and more is left. ${F(Math.max(a[0], b[0]))} is more than ${F(Math.min(a[0], b[0]))}.` : minus ? `Take away less, and more is left. ${F(Math.min(a[1], b[1]))} is less than ${F(Math.max(a[1], b[1]))}.` : `The same part and more makes more. ${oa} is ${v[0] > v[1] ? 'more' : 'less'} than ${ob}.`; }
    else { st.push([`Put the parts together: <b>add</b>. ${S[0]} = ${B(F(v[0]))}. ${S[1]} = ${B(F(v[1]))}.`, pic({ on: 2, v: 1 }), pop('v0', 'v1')]); why = `${F(v[0])} is ${eqv ? 'the same as' : v[0] > v[1] ? 'more than' : 'less than'} ${F(v[1])}.`; }
    st.push([(eqv ? 'The bars end at the same place. ' : minus ? `The white part is what is left. It is longer in the ${hi ? 'second' : 'first'} bar. ` : `The ${hi ? 'second' : 'first'} bar is longer. `) + `${chip('a', `${S[0]} ${sy} ${S[1]}`)}.` + END(why, `${B(S[0])} is ${eqv ? 'equal to' : v[0] > v[1] ? 'greater than' : 'less than'} ${B(S[1])}.`), pic({ on: 2, sy, v: k < 0 }), pop('sy'), 'b']);
    return plan(() => '', H, st);
  }
  // how many times as long: copies of the short bar fill the long bar
  function times(D, a, b, F, U) {
    const big = Math.max(a, b), s = Math.min(a, b), n = r6(big / s); if (!isI(n) || n < 2 || n > 12) return null;
    const g = groups(D, big, s, n, F, U, null, true); return g;
  }
  // 3 bars in order
  function order(D, bars, F, U) {
    const v = bars.map(b => b.v), nm = bars.map(b => b.name), idx = v.map((_, i) => i).sort((a, b) => v[a] - v[b]), n = v.length, h = 48, lx = nm.every(Boolean) ? LX : X0, mx = Math.max(...v), N = i => nm[i] ? esc(nm[i]) : F(v[i]), H = 34 + n * 62;
    const pic = (ord, o) => W => { let s = `<path d="M${lx} 10 V${20 + n * 62}" stroke="${OUT}" stroke-width="3" stroke-dasharray="7 6" fill="none"/>`; ord.forEach((i, r) => { const y = 22 + r * 62; if (lx > X0) s += nameAt(lx / 2, y + h / 2, nm[i], lx - 10); s += cell('b' + i, lx, y, Math.max(44, v[i] / mx * (W - lx - X0)), F(v[i]), o && o.blue === i ? 'a' : SEQ[i % 4], { h }); }); return s; };
    if (new Set(v).size !== n) return null; const base = v.map((_, i) => i), up = idx.map(N);
    return plan(() => '', H, [[`Draw a bar for each one. Start them all on the same line.`, pic(base), (q, $) => base.forEach(i => growB(i)(q, $))],
      [`Look at the ends. The shortest bar is the smallest number: ${B(up[0])}.`, pic(base, { blue: idx[0] }), (q, $) => q.light($('b' + idx[0]).map(z => z.querySelector('rect')))],
      [`Put them in order, shortest to longest: ${chip('a', up.join(', '))}.` + END(`${idx.map(i => F(v[i])).join(' < ')}.`, `${B(up[0])} is smallest. ${B(up[n - 1])} is greatest.`), pic(idx), (q, $) => q.fade(base.map(i => $('b' + i)[0]), { ms: 500 }), 'b']]);
  }

  /* ================================================================ two unknowns: "a + b = 30, a is 4 more than b", "q is 2 times p" */
  // T = both together; d = how many more the big one is, or k = how many times the small one it is
  function pair(D, T, big, small, d, k, F, U) {
    const n = k ? k + 1 : 2, R = k ? T : r6(T - d), s = r6(R / n), b = r6(T - s); if (!(s > 0) || !(R > 0)) return null;
    const Y = [24, 106], H = 330, TY = 206, let1 = /^[a-z]$/.test(small), is = (nm, v) => let1 ? `So <i>${nm}</i> = ${chip('a', F(v))}.` : `${esc(nm)}: ${chip('a', U(v))}.`;
    const pic = o => W => { const wu = (W - LX - X0) / (k || b), one = k ? wu : Math.max(60, Math.min(W - LX - X0 - 60, s * wu)), t = o.v ? F(s) : let1 && !o.v ? small : '?', c = o.v ? 'a' : 'q';
      let g = nameAt(LX / 2, Y[0] + BH / 2, big, LX - 10) + nameAt(LX / 2, Y[1] + BH / 2, small, LX - 10);
      if (k) for (let i = 0; i < k; i++) g += cell('u' + i, LX + i * one, Y[0], one, t, c); else g += cell('u0', LX, Y[0], one, t, c) + (o.x ? cell('x', LX + one, Y[0], W - X0 - LX - one, F(d), 'y') : slot(LX + one, Y[0], W - X0 - LX - one));
      g += cell('s', LX, Y[1], one, t, c);
      if (o.tot) g += M('tot', tx(W / 2, TY, o.tot, { sz: 27 }));
      return g + (o.low ? o.low(W) : ''); };
    const st = [], R0 = (m, d2) => (q, $) => q.grow($(m).map(g => g.querySelector('rect')), { from: 'left' }).fade($(d2 || m + 't'), { ms: 200 }), N = x => let1 ? `<i>${x}</i>` : esc(x);
    st.push([k ? `${N(big)} is ${B(k)} times ${N(small)}. ${N(small)} is 1 part, so ${N(big)} is ${B(k)} parts.` : `${N(big)} and ${N(small)} have the same part. ${N(big)} has ${chip('y', F(d))} extra.`, pic({ x: 1 }), (q, $) => { q.appear([...$('s'), ...$('u0'), ...Array.from({ length: k || 0 }, (_, i) => $('u' + i)[0]).slice(1)], { gap: 300 }); if (!k) q.appear($('x')); }]);
    st.push([`Together they make ${B(esc(U(T)))}.${k ? ` That is ${B(n)} equal parts.` : ''}`, pic({ x: 1, tot: `Together: ${U(T)}` }), pop('tot')]);
    if (!k) st.push([`Take away the extra ${chip('y', F(d))}: <b>subtract</b>.${br}${F(T)} − ${F(d)} = ${B(F(R))}. Now the 2 parts are equal.`, pic({ tot: `2 equal parts: ${F(R)}` }), pop('tot')]);
    st.push([`${B(n)} equal parts make ${B(F(R))}. One part is ${Q}. Share equally: <b>divide</b>.`, pic({ tot: `${n} equal parts: ${F(R)}`, low: W => logic(W, 274, 'Whole', 'One part', '/') }), logicMo]);
    st.push([`${F(R)} ÷ ${n} = ${chip('a', F(s))}. ${is(small, s)}`, pic({ v: 1, tot: `${n} equal parts: ${F(R)}` }), (q, $) => q.light($('s').map(g => g.querySelector('rect')))]);
    st.push([(k ? `${N(big)} is ${k} parts: <b>multiply</b>.${br}${k} × ${F(s)} = ${chip('a', F(b))}. ` : `Put the extra ${chip('y', F(d))} back: <b>add</b>.${br}${F(s)} + ${F(d)} = ${chip('a', F(b))}. `) + is(big, b) + END(`${F(b)} + ${F(s)} = ${F(T)}.`, `${B(F(b))} and ${B(F(s))} make ${B(F(T))}.`), pic({ v: 1, x: 1, tot: `${F(b)} + ${F(s)} = ${F(T)}` }), (q, $) => { if (!k) q.appear($('x')); q.appear($('tot')); }, 'b0']);
    const lab = x => `<span class="eq-w">${esc(x)}${let1 ? ' =' : ':'}</span>`;
    return plan(done => lab(big) + TK.EQ.a(F(b), done) + lab(small) + TK.EQ.a(F(s), done), H, st);
  }

  /* ================================================================ ratios: one box for each part, the same size in every row */
  // how: 'write' (3 : 2), 'part' (which fraction is girls: want = its place, or null for each one), 'diff' (8 more girls than boys)
  function ratio(D, names, v, how, o) {
    o = o || {}; const n = v.length, tot = sum(v), mx = Math.max(...v), H = 60 + n * 74 + 90, st = [], nm = names.map(x => esc(x)), Nm = nm.map(x => x[0].toUpperCase() + x.slice(1)), S = v.join(' : ');
    if (n < 2 || n > 3 || mx > 12 || !v.every(x => isI(x) && x > 0)) return null;
    const TY = 40 + n * 74, pic = z => W => { const w = Math.min(96, (W - LX - X0) / mx); let g = '';
      v.forEach((k, j) => { if (j >= z.on) return; const y = 20 + j * 74; g += nameAt(LX / 2, y + BH / 2, names[j], LX - 10); for (let i = 0; i < k; i++) g += cell(`r${j}_${i}`, LX + i * w, y, w, z.each != null ? fmtU(z.each, '') : '', z.blue === j ? 'a' : SEQ[j % 4]); });
      if (z.t) g += M('t', tx(W / 2, TY + 14, z.t, { sz: 30, c: z.end ? BL : OUT })); return g + (z.low ? z.low(W) : ''); };
    const grow = j => (q, $) => q.appear(Array.from({ length: v[j] }, (_, i) => $(`r${j}_${i}`)[0]), { gap: Math.min(300, 1600 / v[j]) });
    const one = x => x === 1 ? 'part' : 'parts';
    v.forEach((k, j) => st.push([`${B(Nm[j])}: ${chip(SEQ[j % 4], k)} ${one(k)}.${j ? ' Every part is the same size.' : ' Draw 1 box for each part.'}`, pic({ on: j + 1 }), grow(j)]));
    if (how === 'write') {
      st.push([`Write the parts in the same order as the words: ${nm.join(' : ')} = ${chip('a', S)}.` + END(`${nm.map((x, j) => `${x}: ${v[j]} ${one(v[j])}`).join(', ')}.`, `${nm.map(B).join(' to ')} is ${B(v.join(' to '))}.`), pic({ on: n, t: S, end: 1 }), pop('t'), 'b0']);
      return plan(done => `<span class="eq-w">${nm.join(' : ')}</span>${TK.EQ.op('=')}${TK.EQ.a(S, done)}`, H, st);
    }
    if (how === 'part') {
      const fr = k => TK.util.fracText(`${k}/${tot}`), js = o.want != null ? [o.want] : v.map((_, j) => j);
      st.push([`How many parts in all? Put them together: <b>add</b>.${br}${v.join(' + ')} = ${B(tot)}. The whole is ${B(tot)} equal parts.`, pic({ on: n, t: `${v.join(' + ')} = ${tot}` }), pop('t')]);
      st.push([js.map(j => `${Nm[j]}: ${v[j]} of the ${tot} parts. That is <span class="dm-a">${fr(v[j])}</span>.`).join(br) + END(`All ${tot} parts make the whole.`, js.map(j => `${B(v[j])} out of ${B(tot)} parts ${/s$/.test(nm[j]) ? 'are' : 'is'} ${B(nm[j])}.`).join(' ')), pic({ on: n, t: `${v.join(' + ')} = ${tot}`, blue: js.length === 1 ? js[0] : null }), (q, $) => js.forEach(j => q.light(Array.from({ length: v[j] }, (_, i) => $(`r${j}_${i}`)[0].querySelector('rect')))), 'b0']);
      return plan(done => js.map(j => `<span class="eq-w">${nm[j]}</span>${TK.EQ.op('=')}${done ? `<span class="eq-a">${fr(v[j])}</span>` : TK.EQ.a('', false)}`).join(''), H, st);
    }
    const hi = v[0] > v[1] ? 0 : 1, lo = 1 - hi, d = v[hi] - v[lo], e = r6(o.d / d), w = o.want == null ? hi : o.want; if (n !== 2 || d < 1 || !isI(e)) return null;
    st.push([`${Nm[hi]} ${/s$/.test(nm[hi]) ? 'have' : 'has'} more parts. How many more? <b>Subtract</b>.${br}${v[hi]} − ${v[lo]} = ${B(d)} more ${one(d)}. That is the ${chip('y', o.d)} more.`, pic({ on: 2, t: `${d} more ${one(d)} = ${o.d}` }), (q, $) => { q.light(Array.from({ length: d }, (_, i) => $(`r${hi}_${v[lo] + i}`)[0].querySelector('rect'))); q.appear($('t')); }]);
    st.push([d > 1 ? `${d} parts make ${o.d}. One part is ${Q}. Share equally: <b>divide</b>.${br}${o.d} ÷ ${d} = ${B(e)}.` : `1 part is ${B(e)}.`, pic({ on: 2, each: e, t: `1 part = ${e}` }), pop('t')]);
    st.push([`${Nm[w]}: ${v[w]} equal parts of ${B(e)}. Equal parts: <b>multiply</b>.${br}${v[w]} × ${e} = ${chip('a', r6(v[w] * e))}.` + END(`${Nm[hi]} ${v[hi] * e}, ${nm[lo]} ${v[lo] * e}: ${v[hi] * e} − ${v[lo] * e} = ${o.d}.`, `${B(v[w])} parts of ${B(e)} make ${B(r6(v[w] * e))}.`), pic({ on: 2, each: e, blue: w, t: `${v[w]} × ${e} = ${r6(v[w] * e)}`, end: 1 }), pop('t'), 'b0']);
    return plan(done => `<span class="eq-w">${nm[w]}</span>${TK.EQ.op('=')}${TK.EQ.a(r6(v[w] * e), done)}`, H, st);
  }
  // 12 squares and 6 circles: 6 equal groups, 2 squares and 1 circle in each ("for every 2 squares there is 1 circle")
  function forEvery(D, names, v) {
    const gcd = (a, b) => b ? gcd(b, a % b) : a, k = gcd(v[0], v[1]), q0 = v.map(x => x / k), nm = names.map(esc); if (k < 2 || k > 12) return null;
    const word = (j, n) => n === 1 ? nm[j].replace(/s$/, '') : nm[j], say = `For every ${q0[0]} ${word(0, q0[0])}, there ${q0[1] === 1 ? 'is' : 'are'} ${q0[1]} ${word(1, q0[1])}`;
    const pic = o => W => { const w = (W - LX - X0) / k; let g = ''; [0, 1].forEach(j => { const y = 24 + j * 82; g += nameAt(LX / 2, y + BH / 2, names[j], LX - 10); if (!o.cut) g += cell('w' + j, LX, y, W - LX - X0, v[j], j ? 'g' : 'o'); else for (let i = 0; i < k; i++) g += cell(`c${j}_${i}`, LX + i * w, y, w, q0[j], o.end && !i ? 'a' : j ? 'g' : 'o'); });
      return g + (o.end ? M('t', tx(W / 2, 220, `${q0[0]} : ${q0[1]}`, { sz: 32, c: BL })) : '') + (o.low ? o.low(W) : ''); };
    return plan(done => TK.EQ.a(`${q0[0]} : ${q0[1]}`, done), 290, [[`${chip('o', v[0])} ${nm[0]} and ${chip('g', v[1])} ${nm[1]}.`, pic({}), (q, $) => [0, 1].forEach(j => q.grow($('w' + j).map(g => g.querySelector('rect')), { from: 'left' }).fade($(`w${j}t`), { ms: 150 }))],
      [`Make the same number of equal groups in both bars. ${k} groups fit both: <b>divide</b> both by ${k}.${br}${v[0]} ÷ ${k} = ${B(q0[0])} and ${v[1]} ÷ ${k} = ${B(q0[1])}.`, pic({ cut: 1 }), (q, $) => q.appear(Array.from({ length: k }, (_, i) => $('c0_' + i)[0]), { gap: 160 }).appear(Array.from({ length: k }, (_, i) => $('c1_' + i)[0]), { gap: 160 })],
      [`Look at 1 group. ${chip('a', say)}.` + END(`${k} groups of ${q0[0]} make ${v[0]}. ${k} groups of ${q0[1]} make ${v[1]}.`, `${B(say)}.`), pic({ cut: 1, end: 1 }), pop('t'), 'b0']]);
  }

  /* ================================================================ write the equation of a bar: x, x and 3 make 11 is 2x + 3 = 11 */
  function equation(D, x, m, c, T, F) {
    const H = 270, BY = 92, yy = BY + BH, mx = m > 1 ? m + x : x, ex = c ? `${mx} + ${F(c)}` : mx, all = T == null ? ex : `${ex} = ${F(T)}`, st = [];
    const pic = o => W => { const w = (W - 2 * X0) / (m + (c ? 0.8 : 0)); let g = T == null ? '' : over(X0, W - X0, BY, F(T));
      for (let i = 0; i < o.n; i++) g += cell('x' + i, X0 + i * w, BY, w, x, 'o'); if (c) g += o.c ? cell('c', X0 + m * w, BY, W - X0 - (X0 + m * w), F(c), 'g') : slot(X0 + m * w, BY, W - X0 - (X0 + m * w));
      return g + (o.t ? M(o.a ? 'ans' : 'ex', tx(W / 2, yy + 62, o.t, { sz: 36, c: o.a ? BL : OUT })) : ''); };
    st.push([`One part is ${chip('o', x)}. We do not know its number yet.${T == null ? '' : ` The whole is ${B(F(T))}.`}`, pic({ n: 1 }), pop('x0')]);
    const end = T == null ? END(`${m > 1 ? `${m}${x} is ${m} × ${x}` : `${x} is 1 part`}${c ? `, and ${F(c)} more` : ''}.`, `${B(m > 1 ? `${m} times ${x}` : x)}${c ? `, add ${B(F(c))}` : ''}.`) : END(`All the parts together make the whole, ${F(T)}.`, `${B(ex.replace(/(\d+)([a-z])/, '$1 $2').replace('+', 'plus'))} equals ${B(F(T))}.`);
    const lastX = T == null && !c;
    st.push([`There ${m > 1 ? `are ${B(m)} equal parts of ${chip('o', x)}` : `is ${B('1')} part of ${chip('o', x)}`}. ${m > 1 ? 'Equal parts: <b>multiply</b>.' : ''}${br}${m > 1 ? `${m} × ${x} is written ${lastX ? chip('a', mx) : B(mx)}.` : ''}` + (lastX ? end : ''), pic({ n: m, t: mx, a: lastX }), (q, $) => { q.appear(Array.from({ length: m }, (_, i) => $('x' + i)[0]).slice(1), { gap: 350 }).appear($(lastX ? 'ans' : 'ex')); }, lastX ? 'b0' : undefined]);
    if (c) st.push([`One more part is ${chip('g', F(c))}. Put it with ${B(mx)}: <b>add</b>.${br}${T == null ? chip('a', ex) : B(ex)}.` + (T == null ? end : ''), pic({ n: m, c: 1, t: ex, a: T == null }), (q, $) => { q.appear($('c')).appear($(T == null ? 'ans' : 'ex')); }, T == null ? 'b0' : undefined]);
    if (T != null) st.push([`The parts make the whole. So we write ${chip('a', all)}.` + end, pic({ n: m, c: 1, t: all, a: 1 }), pop('ans'), 'b0']);
    return plan(done => TK.EQ.a(all, done), H, st);
  }

  /* ================================================================ share with some left over, the biggest place first (6,253 ÷ 4 = 1,563 r 1) */
  function shareRem(D, tot, n, F, U) {
    const rows = []; let R = tot; for (let p = Math.pow(10, String(tot).length - 1); p >= 1; p /= 10) { const q = Math.floor(R / p / n) * p; if (q > 0) { rows.push([q * n, q, R - q * n]); R -= q * n; } }
    if (!rows.length || rows.length > 4 || n > 12 || R <= 0) return null;
    const e = sum(rows.map(x => x[1])), BY = 92, yy = BY + BH, H = Math.max(300, yy + 26 + rows.length * 46), res = `${F(e)} r ${F(R)}`;
    const pic = o => W => { const w = (W - 2 * X0) / n; let s = over(X0, W - X0, BY, U(tot)); if (!o.cut) return s + cell('w', X0, BY, W - 2 * X0, F(tot), 'w');
      for (let i = 0; i < n; i++) s += cell('e' + i, X0 + i * w, BY, w, o.v ? F(e) : '?', o.v ? 'a' : 'q');
      rows.slice(0, o.r || 0).forEach((z, j) => { const L = 84, c = SEQ[j % 4], cw = (W - X0 - L) / n, y = yy + 16 + j * 46; s += M('r' + j, tx(L / 2 + 4, y + 20, F(z[0]), { sz: fitSize(F(z[0]), 74, 22) }) + (cw >= 34 ? Array.from({ length: n }, (_, i) => cell('r' + j + '_' + i, L + i * cw, y, cw, F(z[1]), c, { h: 40, sz: fitSize(F(z[1]), cw, 22) })).join('') : cell('r' + j + '_', L, y, W - X0 - L, `${n} parts of ${F(z[1])}`, c, { h: 40, sz: 21 }))); });
      return s + (o.low ? o.low(W) : ''); };
    const st = [[`We know the whole: ${B(esc(U(tot)))}.`, pic({}), (q, $) => q.grow($('w').map(g => g.querySelector('rect')), { from: 'left' }).fade($('wt'), { ms: 200 })],
      [`Cut the bar into ${B(n)} equal parts.`, pic({ cut: 1 }), (q, $) => q.appear(Array.from({ length: n }, (_, i) => $('e' + i)[0]), { gap: Math.min(280, 2000 / n) })],
      [`We know the whole. The parts are equal. One part is ${Q}. Share equally: <b>divide</b>.`, pic({ cut: 1, low: W => logic(W, yy + 58, 'Whole', 'One part', '/') }), logicMo]];
    rows.forEach((z, j) => st.push([`${j ? 'Now share' : 'Share'} ${chip(SEQ[j % 4], F(z[0]))}. ${F(z[0])} ÷ ${n} = ${B(F(z[1]))}.${br}${j === rows.length - 1 ? `${B(F(z[2]))} left. It is too few to share.` : `${B(F(z[2]))} still to share.`}`, pic({ cut: 1, r: j + 1 }), pop('r' + j)]));
    st.push([`${rows.length > 1 ? rows.map(z => F(z[1])).join(' + ') + ` = ${F(e)}. ` : ''}${F(R)} left over: ${chip('a', res)}.` + END(`${n} × ${F(e)} = ${F(n * e)}, and ${F(n * e)} + ${F(R)} = ${F(tot)}.`, `${B(F(tot))} is ${B(n)} parts of ${B(F(e))} and ${B(F(R))} left.`), pic({ cut: 1, v: 1, r: rows.length }), (q, $) => q.light(Array.from({ length: n }, (_, i) => $('e' + i)[0]).map(g => g.querySelector('rect'))), 'e']);
    return plan(eqOf([F(tot), F(n)], '/', res), H, st);
  }

  // a percent made of two easy ones: 45% = 50% − 5%, 15% = 10% + 5% (p: the first percent; d: the second, below 0 = taken away)
  function percents(D, T, p, d, F, U) {
    const k = Math.abs(d), n = 100 / p, a = r6(T * p / 100), v = r6(T * k / 100), z = r6(d < 0 ? a - v : a + v), t = p / k, pc = q => `${N(q)}%`, D2 = { text: '', grade: D.grade };
    if (!Number.isInteger(n) || !Number.isInteger(t) || t < 2 || t > 12) return null;
    const A = share(D, T, n, a, F, U, { a: 1, pct: p }), Z = d < 0 ? missing(D2, a, [{ v }, { v: z, q: true }], [pc(k), null], F, q => near(q, a) ? `${U(q)} (${pc(p)})` : U(q)) : whole(D2, [a, v], [pc(p), pc(k)], z, F, U); if (!A || !Z) return null;
    const one = A.list.map(s => s.slice()), e = one[one.length - 1]; e[0] = e[0].split(EM)[0] + ` ${pc(p)} is ${B(esc(U(a)))}.`; e[3] = undefined;
    const i = Z.list.findIndex(s => /<b>(add|subtract)<\/b>/i.test(s[0])); if (i < 1) return null;
    const two = Z.list.slice(i).map(s => s.slice()), m = Z.list[i - 1], w = pc(p + d), l = two[two.length - 1];
    two[0][0] = `${B(`${w} = ${pc(p)} ${d < 0 ? '−' : '+'} ${pc(k)}`)}. ${d < 0 ? `Take ${pc(k)} away from ${pc(p)}: <b>subtract</b>` : `Put ${pc(p)} and ${pc(k)} together: <b>add</b>`}.`;
    l[0] = l[0].split(EM)[0].replace(/The (?:missing part|whole) is /, `${w} is `) + END(`${w} is ${pc(p)} ${d < 0 ? 'take away' : 'and'} ${pc(k)}.`, `${B(w)} of ${B(esc(U(T)))} is ${B(esc(U(z)))}.`);
    const mid = [`Now find ${pc(k)}. ${pc(k)} is ${t === 2 ? 'half' : t === 10 ? '1 tenth' : `1 of ${t} equal parts`} of ${pc(p)}.${br}${F(a)} ÷ ${t} = ${B(esc(F(v)))}.`, m[1], m[2]];
    return plan(eqW([pc(p + d)], F(z), F(T)), Math.max(A.H, Z.H), one.concat([mid], two), one.length);
  }

  window.AwsajBarShow = { percents, pair, ratio, forEvery, equation, shareRem, whole, missing, equal, share, groups, gap, other, which, times, sentences, order, chain, X0 };
})();
