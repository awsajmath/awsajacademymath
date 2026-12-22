/* Kit tool: partwhole (Part-whole "cherry" model, number bond) and factfamily (the same model with its fact family).
   Keys and setup keys as before: { k: 'partwhole', whole, parts: [6, '?'] (2 to 4), answer, answers, unit, label, counters },
   { k: 'factfamily', whole, parts: [a, b], facts: true | 8 }. Any value may be "?" (worked out, or answers[i] / answer);
   words ("house", "roof") and money ("QR 6 and 21 dh") show as written. factfamily (or facts) lists the 4 (or 8) number
   sentences under the model, each "?" until tapped.
   Show me | Try it (M17, Tim 11 Dec; mockups m17a / m17b): the tool opens on the problem and plays it in 3 steps (find the
   whole: the parts join; find a part: take the part away; which number is the whole: the two parts join to make it; complete
   the model: split the whole). Counters only when every number in the model is 20 or less ("no counters for big numbers"):
   over 20 the circles show numbers, the steps the same in words. A vocabulary problem (house, roof; a slice of the pizza) has
   no Show me (no demo rather than a wrong one).
   Try it (touch, no pop-ups): drag a counter from the tray into a part (the whole counts them by itself), from one part into
   the other (the whole stays), or off the picture (taken away); tap a circle to hide it (?) and tap again to show it. Over 20:
   tap a circle to pick it, then its number − / + and Hide (?) / Show under the picture. Behind the gear: No facts | 4 facts |
   8 facts, Counters. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1; if (!TK || !W1) return;
  const { esc, clamp, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const { isQ, num, fin, fmtU, sum } = W1;
  // the model laid out for its room (Tim, 4 Dec: the picture fills the tool area): the circles keep their size and the
  // spread of the parts (sp) and the drop to them (dy) stretch to the room's shape; the facts go under the model or beside
  // it, whichever draws the whole picture bigger (kept on s._fit, not saved)
  const M = 8, FFS = 44, SMALL = 20;
  function solved(s) { return W1.solvePW(s.whole, s.parts, s.st || {}); }
  if (!document.getElementById('tk-css-partwhole')) {
    const st = document.createElement('style'); st.id = 'tk-css-partwhole';
    st.textContent = `.wyt .pw-pan { fill: #fff; stroke: #B9C6D6; stroke-width: 3; }
.wyt .pw-pt { fill: #1d2733; font-family: var(--ui); pointer-events: none; } .wyt .pw-pa { fill: #1857b8; } .wyt .pw-pq { fill: #B4530A; }
.wyt .pw-pl { stroke: #B9C6D6; stroke-width: 3; }
.wyt .pw-x { fill: none; stroke: #C62828; stroke-width: 4.5; stroke-linecap: round; pointer-events: none; }
.wyt .pw-ten { fill: none; stroke: #C98A00; stroke-width: 5; pointer-events: none; }
.wyt .pw-lab { font-size: 30px !important; }`;
    document.head.appendChild(st);
  }
  const transient = (s, k, v) => Object.defineProperty(s, k, { value: v, writable: true, configurable: true, enumerable: false });
  function geo(s, f) {
    f = f || s._fit || {};
    const n = s.parts.length, side = !!(s.dm && s.dm.pan) || !!s.facts, pr = side ? (n > 4 ? 60 : 66) : n > 4 ? 64 : n > 3 ? 72 : 82, wr = side ? 74 : 94, tray = !!s._tray && n === 2;
    // the words "whole" and "part" beside their circles (two parts), the counter tray between the parts (Try it)
    const lab = n === 2 ? (isMul(s) ? 96 : 74) : 0, sp0 = Math.max(2 * pr + 40, tray ? 2 * pr + 150 : 0), dy0 = wr + pr + 50;
    const sp = Math.max(sp0, f.sp || (n <= 2 ? 330 : n === 3 ? 250 : 190)), dy = Math.max(dy0, f.dy || 234);
    const mw = Math.max(2 * wr + 2 * 84, (n - 1) * sp + 2 * pr + 2 * lab) + 2 * M, mh = 2 * wr + dy - wr + pr + 2 * M;
    // the working beside (or under) the model (Show me with bigger numbers): the same box on every step
    const pn = s.dm && s.dm.pan, P = pn ? panBox(pn) : null;
    const nf = facts(s).length, beside = (nf > 0 || !!P) && !!f.beside, fc = nf > 4 ? 2 : 1, FW = nf ? Math.max(230, Math.max(...facts(s).map(x => x.length)) * FFS * 0.57 + 34) : 0;
    const VW = P ? (beside ? mw + 24 + P.w + M : Math.max(mw, P.w + 2 * M)) : !nf ? mw : beside ? mw + 20 + fc * (FW + 12) : Math.max(mw, 2 * FW + 16),
      VH = P ? (beside ? Math.max(mh, P.h + 2 * M) : mh + 12 + P.h) : !nf ? mh : beside ? Math.max(mh, Math.ceil(nf / fc) * 78) : mh + 16 + Math.ceil(nf / 2) * 78;
    const cx = beside ? mw / 2 : VW / 2, wy = M + wr + (beside ? (VH - mh) / 2 : 0), py = wy + dy;
    const xs = s.parts.map((_, i) => cx + (i - (n - 1) / 2) * sp);
    return { n, cx, wy, py, pr, wr, xs, sp, dy, sp0, dy0, mw, mh, nf, fc, beside, P, FW, tray, fy: M + mh + 8, VW, VH, H: VH };
  }
  const PFS = 48, PRH = 72;
  function panBox(pn) {
    const wd = x => String(x).length * PFS * 0.57, w = Math.max(280, wd(pn.q + (pn.full ? '' : ' ' + (pn.done || '???'))), ...pn.L.map(x => wd(x.l + ' ' + x.r))) + 44;
    return { w, h: (pn.L.length + 1) * PRH + 26 };
  }
  // the working: the problem on top (its "?" is the answer at the end), then line by line; the last answer is blue
  function panG(pn, G) {
    const P = G.P, x = G.beside ? G.mw + 24 : (G.VW - P.w) / 2, y = G.beside ? (G.VH - P.h) / 2 : G.mh + 4, row = i => y + 13 + PRH * (i + 0.5), end = !!pn.done;
    const T = (i, l, r, blue, nw, q) => `<text${nw ? ' data-new="1"' : ''} class="pw-pt${q ? ' q' : ''}" x="${x + 22}" y="${row(i)}" dominant-baseline="central" font-size="${PFS}" font-weight="700">${esc(l)}${r === '' ? '' : ` <tspan${blue ? ' class="pw-pa"' : r === '?' ? ' class="pw-pq"' : ''}>${esc(r)}</tspan>`}</text>`;
    let g = `<g data-pan="1"><rect class="pw-pan" x="${x}" y="${y}" width="${P.w}" height="${P.h}" rx="16"/>` + T(0, pn.q, pn.full ? '' : end ? pn.done : '?', end, end, true) +
      `<line class="pw-pl" x1="${x + 18}" y1="${y + 13 + PRH}" x2="${x + P.w - 18}" y2="${y + 13 + PRH}"/>`;
    pn.L.slice(0, pn.n).forEach((z, i) => { const lastL = end && (i === pn.L.length - 1 || pn.full); g += T(i + 1, z.l, pn.noR ? '?' : z.r, lastL, !end || lastL); });
    return g + '</g>';
  }
  function fitRoom(ctx) {
    const s = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
    const set = f => transient(s, '_fit', f);
    if (!(rm.w > 40 && rm.h > 40)) return set({});
    const k = f => { const G = geo(s, f); return Math.min(rm.w / G.VW, rm.h / G.VH); };
    let best = null, bk = 0;
    // the box of working and the facts keep their place from step to step: beside the model in a wide room, under it in a tall one
    // (the last step's card is taller, so the room gets a little wider: the picture keeps its place, nothing jumps)
    const rr = rm.w / rm.h; let wide = rr > 1.05;
    if (s.dm) { if (ctx._pwWide != null && rr > 0.8 && rr < 1.4) wide = ctx._pwWide; else ctx._pwWide = wide; }
    ((s.dm && s.dm.pan) || s.facts ? [wide] : [false, true]).forEach(beside => {
      const G0 = geo(s, { beside, sp: 1, dy: 1 }), f = { beside, sp: G0.sp0, dy: G0.dy0 }, k0 = k(f);
      // then the spare width spreads the parts, the spare height drops them lower (the circles stay as big)
      for (let i = 0; i < 60 && k(Object.assign({}, f, { sp: f.sp + 10 })) >= k0 * 0.995; i++) f.sp += 10;
      for (let i = 0; i < 40 && k(Object.assign({}, f, { dy: f.dy + 10 })) >= k0 * 0.995; i++) f.dy += 10;
      if (k0 > bk * 1.05) { bk = k0; best = f; }
    });
    set(best);
  }
  const txt = (s, v) => typeof v === 'number' ? fmtU(v, s.unit) : String(v == null ? '' : v);
  function facts(s) {
    if (!s.facts || s.parts.length !== 2) return [];
    const S = solved(s), w = num(S.whole.v), a = num(S.parts[0].v), c = num(S.parts[1].v);
    if (![w, a, c].every(fin)) return [];
    const F = x => fmtU(x, s.unit);
    if (isMul(s)) return [...new Set([`${F(a)} × ${F(c)} = ${F(w)}`, `${F(c)} × ${F(a)} = ${F(w)}`, `${F(w)} ÷ ${F(a)} = ${F(c)}`, `${F(w)} ÷ ${F(c)} = ${F(a)}`])];
    let fs = [`${F(a)} + ${F(c)} = ${F(w)}`, `${F(c)} + ${F(a)} = ${F(w)}`, `${F(w)} − ${F(a)} = ${F(c)}`, `${F(w)} − ${F(c)} = ${F(a)}`];
    if (s.facts === 8) fs = fs.concat([`${F(w)} = ${F(a)} + ${F(c)}`, `${F(w)} = ${F(c)} + ${F(a)}`, `${F(c)} = ${F(w)} − ${F(a)}`, `${F(a)} = ${F(w)} − ${F(c)}`]);
    return [...new Set(fs)];      // equal parts (5 + 5 = 10): each fact once
  }
  // "8 rows of 7" set up as whole 56, parts 7 and 8: the parts multiply to the whole, so its facts are × and ÷
  function isMul(s) {
    if (!s.facts || s.parts.length !== 2) return false; const v = [s.whole].concat(s.parts), n = v.map(num); if (!n.every(fin) || v.some(isQ)) return false;
    return n[1] * n[2] === n[0] && n[1] + n[2] !== n[0];
  }
  const isNum = v => typeof v === 'number' || (typeof v === 'string' && !isQ(v) && fin(num(v)) && !/[a-z]/i.test(v.replace(/\bQR\b|\bdh\b/g, '')));
  const KEYS = s => ['w'].concat(s.parts.map((_, i) => 'p' + i));
  const NAME = k => k === 'w' ? 'Whole' : 'Part ' + (+k.slice(1) + 1);
  const near = (a, b) => Math.abs(a - b) < 1e-9 * Math.max(1, Math.abs(a));
  // the numbers of the model, worked out ("?" too)
  const vals = s => { const S = solved(s); return [S.whole.v].concat(S.parts.map(p => p.v)); };
  // counters only when every number in the model is a whole number from 0 to 20 (Tim 11 Dec)
  const small = s => vals(s).every(x => isNum(x) && Number.isInteger(num(x)) && num(x) >= 0 && num(x) <= SMALL);
  const ctrOn = s => !!s.ctr && small(s);

  /* ---------------- what the problem gives and hides (the tool audit's two Load bugs) */
  // the numbers the problem shows: its words and its picture's labels, each text apart ("412" and "300" in the picture, never
  // "model.412300"); the answer, the badge and the header left out
  function pageText() {
    try {
      const el = TK.probEl && TK.probEl(); if (!el) return '';
      const out = [], w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
      for (let t = w.nextNode(); t; t = w.nextNode()) { const p = t.parentElement; if (!p || p.closest('.answer, .aval, .ylist .a, .stephide, .kd.ans, .badge, .wtag, .bar, style, script, template, .enrbadge, [hidden], .wyt, .panel')) continue; out.push(t.nodeValue); }
      // a decimal point drawn apart (8<b>.</b>75, 8<tspan>.</tspan>75) joins its digits again
      return out.join(' ').replace(/(\d)\s+\.\s+(?=\d)/g, '$1.').replace(/\s+/g, ' ');
    } catch (e) { return ''; }
  }
  const pageGives = () => TK.numsIn(pageText());
  function recGives() {
    try { const P = window.AwsajPlayer, cp = P && P.currentProblem && P.currentProblem(), B = (window.LESSON || {}).best, r = cp && B && B[cp.key];
      return r && Array.isArray(r.gives) ? TK.numsIn(r.gives.join(' ')) : null; } catch (e) { return null; }
  }
  const hasQ = cfg => isQ(cfg.whole) || (Array.isArray(cfg.parts) && cfg.parts.some(v => isQ(v) || v == null || v === ''));
  // hide the numbers of cfg that ask(v) says are the answer: a "?" each, their values kept as answers (in "?" order, the
  // whole first) so Show answer and the steps still have them. Never every number (then nothing is left to work from).
  function hideIn(cfg, ask) {
    if (!Array.isArray(cfg.parts)) return cfg;
    const raw = [cfg.whole].concat(cfg.parts), hide = raw.map(v => v != null && isNum(v) && ask(v));
    if (!hide.some(Boolean) || hide.every(Boolean)) return cfg;
    const out = Object.assign({}, cfg), ans = [];
    if (hide[0]) { ans.push(cfg.whole); out.whole = '?'; }
    out.parts = cfg.parts.map((v, i) => { if (!hide[i + 1]) return v; ans.push(v); return '?'; });
    out.answers = ans; delete out.answer;
    return out;
  }
  // a set-up with two or more "?" and no answers of its own (48 = ? + ?): the answer key's numbers, in order, when they make
  // the model add up (the whole first, then the parts), so Show me and Show answer have them
  function keyFill(cfg, key) {
    if (!Array.isArray(cfg.parts) || cfg.answers != null || cfg.answer != null) return cfg;
    const raw = [cfg.whole].concat(cfg.parts).map(v => v == null || v === '' ? '?' : v), q = raw.filter(isQ).length;
    if (q < 2 || key.length !== q || !raw.every(v => isQ(v) || isNum(v))) return cfg;
    let i = 0; const v = raw.map(x => isQ(x) ? key[i++] : num(x));
    return near(sum(v.slice(1)), v[0]) ? Object.assign({}, cfg, { answers: key.slice() }) : cfg;
  }
  // the problem's answer key, read the way Load reads it (the best-tools data's answer, else the slide's .answer)
  function hasKey() {
    try {
      const P = window.AwsajPlayer, cp = P && P.currentProblem && P.currentProblem(), B = (window.LESSON || {}).best, r = cp && B && B[cp.key];
      if (r && r.answer != null && TK.numsIn([].concat(r.answer).join(' ')).length) return true;
      const el = TK.probEl && TK.probEl(), an = el && (el.querySelector('.answer') || (el.matches && el.matches('.answer') ? el : null));
      return !!an && TK.numsIn(TK.textOf(an, true)).length > 0;
    } catch (e) { return false; }
  }
  // a problem with no answer key (72: "Complete the part-whole model", the parts on the slide only as its hidden answer;
  // 458 dh: 400 dh and 58 dh): a number of the set-up that the problem does not show is its answer. Only when the problem
  // shows at least one of the set-up's numbers (so its numbers were read), and never every number.
  function hideUnshown(cfg) {
    if (!cfg || cfg.answer != null || cfg.answers != null || !Array.isArray(cfg.parts) || hasQ(cfg)) return cfg;
    const raw = [cfg.whole].concat(cfg.parts); if (!raw.every(isNum) || hasKey()) return cfg;
    const G = recGives() || pageGives(), shown = v => G.some(g => near(g, num(v))); if (!raw.some(shown)) return cfg;
    // more than one number to hide: only when the problem asks to complete or split (not an "Add facts" box whose set-up
    // is another sum)
    // "Count the ducks in each place. Circle how many in all.": the parts are in the picture, the whole is the answer
    { let q = ''; try { q = TK.textOf(TK.probEl()); } catch (e) { q = ''; } if (/how many in all|circle the whole|how many altogether/i.test(q) && !/each part is|the whole is \d/i.test(q)) return Object.assign({}, cfg, { whole: '?' }); }
    if (raw.filter(v => !shown(v)).length > 1) { let t = ''; try { t = TK.textOf(TK.probEl()); } catch (e) { t = ''; } if (!SPLIT_W.test(t)) return cfg; }
    return hideIn(cfg, v => !shown(v));
  }
  const SPLIT_W = /complete|fill|missing|partition|split|break|convert|ways?\b|bond|expanded|write the number/i;

  /* ---------------- Show me: the problem's own numbers, 3 steps, one idea a step, the answer blue only on the last
     (tools check 22 Dec). Counters to 20 move for real; bigger numbers are worked out line by line in a box beside the
     model (dm.pan: the problem on top, then the lines). Kinds: find the whole, find a part, which is the whole, split the
     whole, the parts shared or multiplied (952 ÷ 7 = 700 ÷ 7 and 252 ÷ 7), the fact family (add facts, take-away facts;
     × and ÷ facts when the parts multiply to the whole). */
  const PC = ['o', 'g', 'p', 'y', 'o', 'g'];
  const SP = (c, x) => `<span class="dm-${c}">${esc(x)}</span>`;
  const andL = a => a.length < 3 ? a.join(' and ') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
  const EQ = () => TK.EQ;
  const Bd = x => `<b>${esc(x)}</b>`;
  // the problem's own sum, when its numbers are this model's: the box where its answer goes
  function exEq(ex, F, V, ans) {
    if (!ex || (ex.op !== '+' && ex.op !== '-')) return null;
    const t = [ex.a, ex.b, ex.r], miss = t.map(x => x == null || !fin(x)), m = miss.filter(Boolean).length;
    if (m !== 1) return null;
    const v = t.map((x, i) => miss[i] ? ans : x), ok = ex.op === '+' ? near(v[0] + v[1], v[2]) : near(v[0] - v[1], v[2]);
    if (!ok || !v.every(x => V.some(y => near(x, y)))) return null;
    const E = EQ(), c = v.map((x, i) => miss[i] ? d => E.a(F(x), d) : () => E.g(F(x)));
    return d => `${c[0](d)}${E.op(ex.op)}${c[1](d)}<span class="eq-op">=</span>${c[2](d)}`;
  }
  /* the working for bigger numbers: lines { l: '40 + 30 =', r: '70' }, by place value */
  const decs = v => { const t = String(Math.round(v * 1e6) / 1e6).split('.')[1]; return t ? t.length : 0; };
  const PN = { 1000000: 'millions', 100000: 'hundred thousands', 10000: 'ten thousands', 1000: 'thousands', 100: 'hundreds', 10: 'tens', 1: 'ones', 0.1: 'tenths', 0.01: 'hundredths', 0.001: 'thousandths' };
  const r6 = v => Math.round(v * 1e6) / 1e6;
  // the digits of v with a value: 4,563 -> [4000, 500, 60, 3]
  function digitsOf(v) { const d = decs(v), out = []; let n = Math.round(v * 10 ** d), u = 10 ** -d; while (n > 0) { const k = n % 10; if (k) out.unshift({ v: r6(k * u), u: r6(u), k }); n = Math.floor(n / 10); u *= 10; } return out; }
  // a + b by place value: "40 + 30 = 70", "8 + 5 = 13", then "70 + 13 = 83"; one place only: "4 tens + 3 tens = 7 tens"
  function addWork(ps, F) {
    if (ps.length > 2) {
      const L = []; let t = ps[0]; const nz = ps.slice(1).filter(x => x); if (nz.length < 2) return null;
      nz.forEach(p => { L.push({ l: `${F(t)} + ${F(p)} =`, r: F(r6(t + p)) }); t = r6(t + p); });
      return { L, how: 'Add two parts first. Then add the next part.' };
    }
    const A = digitsOf(ps[0]), B = digitsOf(ps[1]), us = [...new Set(A.concat(B).map(x => x.u))].sort((x, y) => y - x);
    const both = us.filter(u => A.some(x => x.u === u) && B.some(x => x.u === u)); if (!both.length) return null;
    if (us.length === 1) { const u = us[0], n = PN[u], a = A[0].k, b = B[0].k; if (u === 1 || !n) return null; return { L: [{ l: `${a} ${n} + ${b} ${n} =`, r: `${a + b} ${n}` }, { l: `${F(ps[0])} + ${F(ps[1])} =`, r: F(r6(ps[0] + ps[1])) }], how: `Count in ${n}: ${a} ${n} and ${b} ${n}.`, one: 1 }; }
    const sub = us.map(u => { const a = A.find(x => x.u === u), b = B.find(x => x.u === u); return r6((a ? a.v : 0) + (b ? b.v : 0)); });
    if (both.length > 4) {      // many digits: the second part goes on in steps, biggest place first
      if (B.length > 5) return null; let t = ps[0];
      return { L: B.map(x => { const z = { l: `${F(t)} + ${F(x.v)} =`, r: F(r6(t + x.v)) }; t = r6(t + x.v); return z; }), how: `Add ${F(ps[1])} in steps, one place at a time.` };
    }
    const L = both.map(u => ({ l: `${F(A.find(x => x.u === u).v)} + ${F(B.find(x => x.u === u).v)} =`, r: F(sub[us.indexOf(u)]) }));
    L.push({ l: `${sub.map(F).join(' + ')} =`, r: F(r6(ps[0] + ps[1])) });
    return { L, how: both.length > 1 ? `Add the ${andL(both.map(u => PN[u]))}.` : `Add the ${PN[both[0]]} first.` };
  }
  // W − k: the known part goes in steps, biggest place first (63 − 20 = 43, 43 − 8 = 35); one digit over a ten in two (63 − 3, 60 − 5)
  function subWork(W, k, F) {
    let D = digitsOf(k).map(x => x.v); if (!D.length || D.length > 5) return null;
    if (D.length === 1) {
      const u = digitsOf(k)[0].u, m = r6(W % (u * 10)), low = r6(Math.floor(r6(m / u)) * u), wd = digitsOf(W);
      if (low > 0 && low < D[0]) D = [low, r6(D[0] - low)];
      else if (wd.length === 1 && wd[0].u === u && u > 1) return { L: [{ l: `${wd[0].k} ${PN[u]} − ${digitsOf(k)[0].k} ${PN[u]} =`, r: `${wd[0].k - digitsOf(k)[0].k} ${PN[u]}` }, { l: `${F(W)} − ${F(k)} =`, r: F(r6(W - k)) }], D: null, one: PN[u] };
      else return null;
    }
    let t = W; const L = D.map(d => { const x = { l: `${F(t)} − ${F(d)} =`, r: F(r6(t - d)) }; t = r6(t - d); return x; });
    return { L, D };
  }
  // the box beside the model: q the problem's line (its "?" filled at the end), L the lines; n lines on show
  const pan = (q, L, n, done) => ({ q, L, n, done: done || '' });

  function demo(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start); if (!S0 || !Array.isArray(S0.parts)) return null;
    // "Partition numbers to 100: complete the model", 34 = ? + ?: its tens and its ones
    if (S0.parts.length === 2 && S0.parts.every(isQ) && !isQ(S0.whole) && isNum(S0.whole) && !(S0.st && (S0.st.answers || S0.st.answer))) {
      const w = num(S0.whole), u = w >= 11 && w < 100 ? 10 : 0;
      if (u && w % u && /partition|tens and ones|place value/i.test((P.text || '') + ' ' + document.title)) S0.st = { answers: [w - w % u, w % u] };
    }
    const raw = [S0.whole].concat(S0.parts);
    // words (house: roof, door) or a change of units: no sum to show, so no Show me (the guide's steps instead)
    if (raw.some(v => !isQ(v) && !isNum(v))) return null;
    // fractions with one denominator: their own steps; any others: the guide's steps instead
    if (raw.some(v => typeof v === 'string' && /\d\s*\/\s*\d/.test(v))) return fracDemo(S0, raw, P);
    if (/\bconvert|riyals? and dirhams?/i.test(P.text || '') || raw.some(v => typeof v === 'string' && /QR|dh/.test(v))) return null;
    const F0 = v => fmtU(v, S0.unit), key = (P.ans || []).filter(fin);
    if (S0.facts) return factDemo(S0, P, F0);
    const V = vals(S0).map(num); if (!V.every(fin) || V.some(x => x < 0)) return null;
    const W = V[0], ps = V.slice(1); if (!near(sum(ps), W)) return null;
    const unk = KEYS(S0).filter(k => k === 'w' ? isQ(S0.whole) : isQ(S0.parts[+k.slice(1)]));
    const D = { S0, V, W, ps, F: F0, P, n: ps.length, ctr: S0.ctr !== false && V.every(x => Number.isInteger(x) && x <= SMALL), text: P.text || '' };
    let plan = null, slack = false;
    if (unk.length === 1 && unk[0] === 'w') plan = wholeDemo(D, false);
    else if (unk.length === 1) {
      const pl = ps.map(place), pv = ps.length > 2 && !D.ctr && pl.every(Boolean) && new Set(pl.map(x => x[2])).size === ps.length;      // 2,607 = 2,000 + ? + 7: its digits
      plan = pv ? splitDemo(D, [+unk[0].slice(1)]) : partDemo(D, +unk[0].slice(1)); slack = true;
    } else if (unk.includes('w') && D.ctr && key.length) {      // "Find the parts. The whole is 4.": every number is the answer, so the picture's parts are counted, then joined
      plan = wholeDemo(D, false); if (plan) plan.steps.forEach(x => { const f = x.run; x.run = S => { ps.forEach((_, i) => { S.rev['p' + i] = true; }); f(S); }; });
    }
    else if (!unk.length) {
      const a = asksWhole(D);
      if (a === 'facts') {      // "Write 2 subtract facts", "Check it with subtraction": the fact family on this model
        const n8 = /\b8 facts\b|\b4 more\b/i.test(D.text) ? 8 : 4, pl = factDemo(Object.assign({}, S0, { facts: n8 }), P, F0);
        if (pl) pl.steps.forEach(x => { const f = x.run; x.run = S => { S.facts = n8; f(S); }; });
        return pl;
      }
      plan = a === 'split' ? splitDemo(D, ps.map((_, i) => i), true) : a === 'eachop' ? eachDemo(D) : a ? wholeDemo(D, a === 'which') : null;
      slack = a === 'split' || a === 'say';
    }
    else if (!unk.includes('w') && unk.length >= 2 && (key.length || SPLIT_W.test(D.text))) plan = splitDemo(D, unk.map(k => +k.slice(1)));
    // the demo lands on the problem's answer, or it is not this problem's demo (the tool audit: steps that end on something
    // that is not the answer, e.g. 8 + 4 "make the ten first" set up as 4 = 2 + 2). "5,006 − 3,432 checks it": the answer is
    // a sentence of this model's own numbers
    if (plan && plan.kind !== 'each' && /count (?:on |back |up )?in \d/i.test(D.text)) return null;      // a count in steps is not a part and a whole
    if (plan && key.length && !plan.ans.every(x => key.some(y => near(x, y))) && !(slack && key.length > 1 && key.every(y => V.some(x => near(x, y))) && new Set(key).size > 1)) return null;
    if (plan) {
      // "which number is the whole?" hides nothing on the tool: no "answer is hidden" toast (tk.js plan.hidden)
      if (plan.kind === 'which') plan.hidden = false;
      // Try it hint line (tk.js plan.hint): counters to 20, numbers past that
      plan.hint = D.ctr ? 'Drag counters into the parts. The whole counts them. Tap a circle to hide it.'
        : 'Tap a circle to change its number or hide it.';
    }
    return plan;
  }
  // fractions with one denominator (2/5 + 1/5; 1 = 5/8 + ?; 4/5 = 3/5 + ?): the same size parts are added or taken away
  function fracDemo(S0, raw, P) {
    const rd = v => { const m = String(v).trim().match(/^(?:(\d+)\s+)?(\d+)\s*\/\s*(\d+)$/); if (m) return { w: +(m[1] || 0), n: +m[2], d: +m[3] }; return /^\d+$/.test(String(v).trim()) ? { w: +v, n: 0, d: 0 } : null; };
    const L0 = raw.map(v => isQ(v) ? null : rd(v)), un = raw.map((v, i) => isQ(v) ? i : -1).filter(i => i >= 0); if (un.length !== 1 || raw.some((v, i) => !isQ(v) && !L0[i])) return null;
    const ds = [...new Set(L0.filter(x => x && x.d).map(x => x.d))]; if (ds.length !== 1) return null;
    const d = ds[0], N = L0.map(x => x && x.w * d + x.n), i = un[0], E = EQ(), kn = N.map((x, j) => j).filter(j => j && j !== i), K = sum(kn.map(j => N[j]));
    const x = i ? N[0] - K : K; if (x < 0 || (!i && x > d * 3)) return null;
    const u = n => TK.FJ.unit(d, n), fr = n => `${n}/${d}`, nm = j => N[j] === d && L0[j].n === 0 ? '1' : L0[j].w && L0[j].n ? raw[j] : L0[j].n ? fr(N[j]) : String(L0[j].w), A = fr(x), key = (P.ans || []).filter(fin);
    if (!TK.FJ || (key.length && !(key.includes(x) || (x % d === 0 && key.includes(x / d)) || key.some(y => near(y, x / d))))) { const g = (a, b) => b ? g(b, a % b) : a, k = g(x, d) || 1; if (!(key.includes(x / k) && key.includes(d / k))) return null; }
    const pt = kn.map(j => SP(PC[j - 1], nm(j))), k = i ? 'p' + (i - 1) : 'w', big = i && !L0[0].n;
    const q = i ? `${nm(0)} − ${kn.map(nm).join(' − ')} =` : `${kn.map(nm).join(' + ')} =`;
    const L = i ? (big ? [{ l: `${nm(0)} =`, r: fr(N[0]) }] : []).concat({ l: `${N[0]} − ${kn.map(j => N[j]).join(' − ')} =`, r: `${x} ${u(x)}` }, { l: `${fr(N[0])} − ${kn.map(j => fr(N[j])).join(' − ')} =`, r: A })
      : [{ l: `${kn.map(j => N[j]).join(' + ')} =`, r: `${x} ${u(x)}` }, { l: `${kn.map(j => fr(N[j])).join(' + ')} =`, r: A }];
    const s1 = i ? `The whole is ${SP('y', nm(0))}. ${kn.length === 1 ? 'One part is' : 'The parts we know are'} ${andL(pt)}.` : `The parts are ${andL(pt)}. Find the whole.`;
    const s2 = i ? `${big ? `${nm(0)} whole${L0[0].w === 1 ? '' : 's'} is ${fr(N[0])}. ` : ''}The parts are ${u(2)}. Take away ${K} ${u(K)}.` : `All the parts are ${u(2)}. Add how many: ${kn.map(j => N[j]).join(' + ')}.`;
    const end = E.end(`The parts are the same size, so we ${i ? 'subtract' : 'add'} the top numbers. The bottom number stays ${d}.`, i ? `${Bd(N[0])} ${u(N[0])} take away ${Bd(K)} is ${Bd(x)} ${u(x)}.` : `${kn.map(j => Bd(N[j])).join(' plus ')} is ${Bd(x)} ${u(x)}.`);
    const steps = [{ say: s1, run: S => { S.dm = { pan: pan(q, L, 0) }; }, anim: play }, { say: s2, run: S => { S.dm = { pan: pan(q, L, L.length - 1) }; }, anim: play },
      { say: `The ${i ? 'missing part' : 'whole'} is ${SP('a', A)}.` + end, run: S => { S.st = { answer: A }; S.rev[k] = true; S.dm = { ans: k, arrows: i ? [['w', k]] : kn.map(j => ['p' + (j - 1), 'w']), pan: pan(q, L, L.length, A) }; }, anim: play }];
    const eq = dn => (i ? [E.g(nm(0))].concat(kn.map(j => E.g(nm(j)))).join(E.op('-')) : kn.map(j => E.g(nm(j))).join(E.op('+'))) + `<span class="eq-op">=</span>${E.a(A, dn)}`;
    return { eq, steps, kind: 'frac', ans: [x], hint: 'Tap a circle to hide it.' };
  }
  // every number given: "Which number is the whole?" (the words ask for the whole: not a "part-whole model"), or the answer
  // key is the whole alone ("Circle how many in all": the whole, found by joining the parts), or the words ask for it
  function asksWhole(D) {
    const t = D.text.replace(/(\d),(?=\d{3}(?!\d))/g, '$1'), wk = String(D.P.work || '');
    // the printed answer names each part and the whole ("5 is a part. 3 is a part. The whole is 8."), or lists the add and take-away facts
    if (/is a part\b/.test(wk) && /the whole is \d/i.test(wk)) return 'say';
    if (D.n === 2 && D.ps[0] > 0 && D.ps[1] > 0 && (wk.match(/\d \+ \d+ = \d/g) || []).length > 1 && (wk.match(/\d [−-] \d+ = \d/g) || []).length > 1) return 'facts';
    if (/(which|circle|find|what|colou?r|point|ring|tick)\b[^.?!]{0,40}(?<!part[- ])\bwhole\b(?![- ]model)/i.test(t)) return 'which';
    // 952 ÷ 7 with 700 and 252, 14 × 6 with 10 and 4: the same thing is done to each part
    if (/[×÷]|\bdivided? by \d/.test(t)) return eachOf(D) ? 'eachop' : false;
    if (D.n === 2 && D.ps[0] > 0 && D.ps[1] > 0 && /\bfacts?\b|\bsubtractions?\b|\binverse\b|check with|to check\b|checks? it\b|\bso \d+ − \d+/i.test(t)) return 'facts';
    const pl2 = D.n === 2 && !D.ctr && D.ps.map(place), tens2 = pl2 && pl2.every(Boolean) && pl2[0][2] !== pl2[1][2];
    if (tens2 && /complete the part-whole|\bpartition|that makes \d/i.test(t)) return 'split';
    const a = (D.P.ans || []).filter(fin), inV = a.every(x => D.V.some(y => near(x, y)));
    if (a.length && a.every(x => near(x, D.W))) return 'whole';
    if (!inV) return false;
    if (/\bways?\b|\bpairs?\b|\bsplit\b|\bbreak\b|\bpartition\b|\binto (?:2|3|two|three) (?:parts|groups)|\bbonds?\b|\bparts of\b|models? that show/i.test(t) && new RegExp(`(?<![\\d.,])${F1(D.W)}(?![\\d]|[.,]\\d)`).test(t)) return 'split';
    if (/\bin all\b|altogether|\bin total\b|number sentence|\d+ = \d+ \+ \d+\. is \w+ right|write the sentence|there are\b|I see\b|full ten|first number|make a whole|\badd\b/i.test(t) && !/true or false|how many more|difference|\bleft\b|away/i.test(t)) return 'say';
    // "What do you see?" "Count the legs.": two groups to put together (counters to 20)
    if (D.ctr && /\bcount\b|do you see|\bparts?\b|each child|colou?r/i.test(t) && !/true or false|\bleft\b|away|how many more|difference|[-−<>]/i.test(t) && (!a.length || a.some(x => near(x, D.W)))) return 'say';
    return false;
  }
  const F1 = v => String(v).replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  function eachOf(D) {
    const t = (pageText() + ' | ' + D.text).replace(/(\d),(?=\d{3}(?!\d))/g, '$1'), W = F1(D.W); let m = t.match(new RegExp(`(?<![\\d.])${W}\\s*([×÷])\\s*(\\d{1,3})(?!\\d|\\.\\d)`)), m2; m2 = !m && t.match(new RegExp(`(?<![\\d.])(\\d{1,3})\\s*×\\s*${W}(?![\\d.])`));
    const m3 = !m && !m2 && t.match(/\bdivided? (?:it )?by (\d{1,2})(?!\d)/i); if (m3) m = [0, '÷', m3[1]];
    if (!m && !m2) return null; const op = m ? m[1] : '×', k = m ? +m[2] : +m2[1]; if (k < 2 || D.ps.some(p => !p)) return null;
    const r = D.ps.map(p => op === '×' ? r6(p * k) : p / k); if (!r.every(Number.isInteger)) return null;
    return { op, k, r, R: r6(sum(r)) };
  }
  function eachDemo(D) {
    const { F, W, ps } = D, E = eachOf(D); if (!E) return null;
    const by = E.op === '×' ? 'times' : 'divided by', q = `${F(W)} ${E.op} ${E.k} =`, L = ps.map((p, i) => ({ l: `${F(p)} ${E.op} ${E.k} =`, r: F(E.r[i]), c: i })).concat({ l: `${E.r.map(F).join(' + ')} =`, r: F(E.R) });
    const steps = [
      { say: `Split ${SP('y', F(W))} into easier parts: ${andL(ps.map((p, i) => SP(PC[i], F(p))))}.`, run: S => { S.dm = { pan: pan(q, L, 0), arrows: ps.map((_, i) => ['w', 'p' + i]) }; }, anim: play },
      { say: `${E.op === '×' ? 'Multiply' : 'Divide'} each part by ${E.k}.`, run: S => { S.dm = { pan: pan(q, L, ps.length), from1: 1 }; }, anim: play },
      { say: `Add the two answers. ${F(W)} ${E.op} ${E.k} = ${SP('a', F(E.R))}.`.replace('two', ps.length === 2 ? 'two' : String(ps.length)) + EQ().end(`The parts make ${F(W)}, so the answers add up too.`, `${Bd(F(W))} ${by} ${Bd(E.k)} is ${Bd(F(E.R))}.`), run: S => { S.dm = { pan: pan(q, L, L.length, F(E.R)) }; }, anim: play },
    ];
    return { eq: d => `${EQ().g(F(W))}${EQ().op(E.op)}${EQ().g(E.k)}<span class="eq-op">=</span>${EQ().a(F(E.R), d)}`, steps, kind: 'each', ans: [E.R] };
  }
  // count on from the bigger part: "5, 6, 7"
  const onList = (a, b) => Array.from({ length: b - a }, (_, i) => a + i + 1).join(', ');
  // find the whole (the parts are given), or which given number is the whole: the parts join to make it
  function wholeDemo(D, which) {
    const { F, W, ps, n } = D, E = EQ(), all = {}; ps.forEach((_, i) => { all['p' + i] = 1; });
    const pt = ps.map((p, i) => SP(PC[i], F(p))), plain = ps.map(F).join(' + '), hi = Math.max(...ps), lo = sum(ps) - hi, dbl = n === 2 && ps[0] === ps[1] && ps[0] > 0;
    const asks = /double/i.test(D.text), arrows = ps.map((_, i) => ['p' + i, 'w']), blank = { w: 1 };
    const s1 = { say: `The ${n === 2 ? 'two ' : ''}parts are ${andL(pt)}.${which ? '' : ' Find the whole.'}` };
    const echo = which ? `${Bd(F(W))} is the whole. ${andL(ps.map(p => Bd(F(p))))} are the parts.` : dbl && asks ? `Double ${Bd(F(ps[0]))} is ${Bd(F(W))}.` : `${andL(ps.map(p => Bd(F(p))))} make ${Bd(F(W))}.`;
    const why = which ? 'The whole is all the parts together.' : dbl ? 'Both parts are the same. It is a double.' : `The whole is all of it: ${n === 2 ? 'both' : 'all the'} parts together.`;
    let steps;
    if (D.ctr) {
      let how, ten = 0;
      if (which) how = `Join them: ${plain} = ${F(W)}.`;
      else if (lo === 0) how = `${F(hi)} and 0 more.`;
      else if (n === 2 && hi === 10) how = `10 and ${F(lo)} more.`;
      else if (n === 2 && W > 10 && ps[0] < 10 && ps[1] < 10) { ten = 1; how = `Make 10 first: ${hi} + ${10 - hi} = 10. Then 10 + ${W - 10}.`; }
      else if (n > 2) { const s2 = r6(ps[0] + ps[1]); how = `${F(ps[0])} + ${F(ps[1])} = ${F(s2)}. Then ${F(s2)} + ${ps.slice(2).map(F).join(' + ')}.`; }
      else if (n === 2 && hi > 10 && hi % 10 && lo < 10 && W <= 20) how = `${hi} is 10 and ${hi - 10}. ${hi - 10} + ${lo} = ${hi - 10 + lo}. Then 10 + ${hi - 10 + lo}.`;
      else how = lo <= 5 ? `Start at ${F(hi)}. Count on: ${onList(hi, W)}.` : `Count them all.`;
      s1.run = S => { S.dm = { blank }; }; s1.anim = play;
      steps = [s1,
        { say: `Put the parts together. Now it is one group.`, run: S => { S.rev.w = true; S.dm = { from: { w: 'parts' }, fade: all, qnum: { w: 1 }, arrows }; }, anim: play },
        { say: `${how} The whole is ${SP('a', F(W))}.` + E.end(why, echo), run: S => { S.rev.w = true; S.dm = { ans: 'w', fade: all, ten, count: 'w' }; }, anim: play }];
    } else {
      const wk = which ? null : addWork(ps, F), q = `${plain} =`;
      if (wk) {
        const L = wk.L;
        steps = [Object.assign(s1, { run: S => { S.dm = { pan: pan(q, L, 0) }; }, anim: play }),
          { say: wk.how, run: S => { S.dm = { pan: pan(q, L, L.length - 1) }; }, anim: play },
          { say: `${L[L.length - 1].l} ${F(W)}. The whole is ${SP('a', F(W))}.` + E.end(why, echo), run: S => { S.rev.w = true; S.dm = { ans: 'w', arrows, pan: pan(q, L, L.length, F(W)) }; }, anim: play }];
      } else {
        const pv = !which && placeSay(ps);
        steps = [Object.assign(s1, { run: S => { S.dm = which ? { blank } : {}; }, anim: play }),
          { say: `Put the parts together: ${pt.join(' + ')}.`, run: S => { S.dm = { nonum: { w: 1 }, expr: { w: plain }, from: { w: 'parts' }, arrows }; if (which) S.dm.qx = { w: 1 }; }, anim: play },
          { say: `${pv ? pv + ' ' : ''}The whole is ${SP('a', F(W))}.` + E.end(why, echo), run: S => { S.rev.w = true; S.dm = { ans: 'w' }; }, anim: play }];
      }
    }
    let eq;
    if (which) {
      // the three numbers in the order the problem gives them
      const t = D.text, at = v => { const i = t.search(new RegExp('(^|[^\\d.,])' + F1(F(v)) + '(?!\\d)')); return i < 0 ? 1e9 : i; };
      const order = [{ v: W, w: 1 }].concat(ps.map(v => ({ v }))).map((x, i) => Object.assign(x, { i, at: at(x.v) })).sort((a, b) => a.at - b.at || a.i - b.i);
      eq = done => `<span class="eq-q" style="font-size:.74em">Which number is the whole?</span>` + order.map(x => x.w && done ? E.a(F(x.v), true) : E.g(F(x.v))).join('');
    } else eq = exEq(D.P.ex, F, D.V, W) || exEq(TK.probExpr ? TK.probExpr(pageText()) : null, F, D.V, W) || (done => ps.map(p => E.g(F(p))).join(E.op('+')) + `<span class="eq-op">=</span>${E.a(F(W), done)}`);
    return { eq, steps, kind: which ? 'which' : 'whole', ans: [W] };
  }
  // "5 tens and 3 ones." for 50 + 3, "4 hundreds and 12." for 400 + 12
  function placeSay(ps) {
    const pl = ps.map(place); if (pl.every(Boolean) && new Set(pl.map(x => x[2])).size === ps.length) return `${andL(pl.map(([d, w]) => one(d, w)))}.`.replace(/^./, c => c.toUpperCase());
    return '';
  }
  const one = (d, w) => `${d} ${d === 1 ? w.replace(/s$/, '') : w}`;
  // find a missing part: take the known part(s) away from the whole (or count on, when the problem's sum is 3 + ___ = 7)
  function partDemo(D, i) {
    const { F, W, ps, P } = D, E = EQ(), x = ps[i], kn = ps.map((p, j) => j).filter(j => j !== i), k = 'p' + i, K = r6(W - x);
    const knT = kn.map(j => SP(PC[j], F(ps[j])));
    // the problem's own sum: as the frame reads it, else read text by text ("6 + [ ] = 10" with its box left empty)
    const ex2 = TK.probExpr ? TK.probExpr(pageText()) : null, exE = exEq(P.ex, F, D.V, x) || exEq(P.exA, F, D.V, x) || exEq(ex2, F, D.V, x), EX = exEq(P.ex, F, D.V, x) ? P.ex : exEq(P.exA, F, D.V, x) ? P.exA : ex2;
    const plus = !!exE && EX.op === '+', countOn = plus && kn.length === 1 && x <= 5 && x > 0 && Number.isInteger(x) && Number.isInteger(W);
    const s1 = `The whole is ${SP('y', F(W))}. ${kn.length === 1 ? 'One part is' : 'The parts we know are'} ${andL(knT)}.`;
    const why = `The parts make the whole: ${ps.map(F).join(' + ')} = ${F(W)}.`, kT = kn.map(j => Bd(F(ps[j])));
    const echo = countOn ? `${kn[0] < i ? `${kT[0]} and ${Bd(F(x))}` : `${Bd(F(x))} and ${kT[0]}`} make ${Bd(F(W))}.` : kn.length === 1 ? `${Bd(F(W))} take away ${kT[0]} is ${Bd(F(x))}.` : `${andL(ps.map(p => Bd(F(p))))} make ${Bd(F(W))}.`;
    const last = `The ${ps.length === 2 ? 'other' : 'missing'} part is ${SP('a', F(x))}.` + E.end(why, echo), end = o => S => { S.rev[k] = true; S.dm = Object.assign({ ans: k }, o); };
    let steps;
    if (D.ctr) {
      steps = [{ say: s1, run: S => { S.dm = { wn: 1 }; }, anim: play },
        { say: x === 0 ? `Take the part away. There are no counters left.` : countOn ? `Start at ${F(K)}. Count on to ${F(W)}: ${onList(K, W)}.` : `Take ${kn.length === 1 ? 'the part' : 'the parts'} we know away: ${F(W)} − ${knT.join(' − ')}. What is left?`,
          run: S => { S.dm = countOn ? { wfade: kn, count: 'w', cfrom: i } : { wfade: kn, wcross: 1 }; }, anim: play },
        { say: (x === 0 ? '' : countOn ? `We counted ${F(x)} more. ` : `Move what is left. Count: ${F(x)}. `) + last, run: end({ from: { [k]: 'w' }, wfade: kn, wcross: countOn ? 0 : 1, arrows: [['w', k]], count: k }), anim: play }];
    } else {
      const pre = kn.length > 1 ? addWork(kn.map(j => ps[j]).concat(0), F) || { L: [{ l: `${kn.map(j => F(ps[j])).join(' + ')} =`, r: F(K) }] } : null;
      const wk = subWork(W, K, F), q = `${F(W)} − ${kn.map(j => F(ps[j])).join(' − ')} =`, L = pre ? pre.L.concat({ l: `${F(W)} − ${F(K)} =`, r: F(x) }) : wk && wk.L;
      if (L) {
        const say2 = pre ? `Add the parts we know. They make ${F(K)}.` : wk.one ? `Think of ${wk.one}. Take the part away.` : wk.D.length === 2 ? `Take ${F(K)} away in 2 steps: first ${F(wk.D[0])}, then ${F(wk.D[1])}.` : `Take ${F(K)} away in steps: ${wk.D.map(F).join(', ')}.`;
        const m = L.length - 1;
        steps = [{ say: s1, run: S => { S.dm = { pan: pan(q, L, 0) }; }, anim: play },
          { say: say2, run: S => { S.dm = { pan: pan(q, L, m) }; }, anim: play },
          { say: `${wk && wk.one && !pre ? '' : `${L[m].l} ${F(x)}. `}` + last, run: end({ arrows: [['w', k]], pan: pan(q, L, m + 1, F(x)) }), anim: play }];
      } else {
        steps = [{ say: s1, run: S => { S.dm = {}; }, anim: play },
          { say: K === 0 ? 'Take the part away. 0 takes nothing.' : `Take the part away: ${F(W)} − ${knT[0]}.`, run: S => { S.dm = { expr: { [k]: `${F(W)} − ${F(K)}` }, arrows: [['w', k]] }; }, anim: play },
          { say: `${F(W)} − ${F(K)} = ${F(x)}. ` + last, run: end({}), anim: play }];
      }
    }
    const eq = exE || (done => `${E.g(F(W))}${kn.map(j => E.op('-') + E.g(F(ps[j]))).join('')}<span class="eq-op">=</span>${E.a(F(x), done)}`);
    return { eq, steps, kind: countOn ? 'part-counton' : 'part', ans: [x] };
  }
  // the value of one digit's place: 700 -> [7, 'hundreds'], 0.05 -> [5, 'hundredths']; null when not one digit and zeros
  const PLACES = [[1e6, 'millions'], [1e5, 'hundred thousands'], [1e4, 'ten thousands'], [1e3, 'thousands'], [100, 'hundreds'], [10, 'tens'], [1, 'ones'], [0.1, 'tenths'], [0.01, 'hundredths'], [0.001, 'thousandths']];
  function place(v) { for (const [u, w] of PLACES) { const d = Math.round(v / u * 1e6) / 1e6; if (Number.isInteger(d) && d >= 1 && d <= 9) return [d, w, u]; } return null; }
  // complete the model (72: the parts not given; 8.75 = 8 + ? + ?): split the whole, by place value when the parts are its
  // places (7 tens and 2 ones; 8 ones, 7 tenths and 5 hundredths); two free parts: one way to do it
  function splitDemo(D, un, free) {
    const { F, W, ps } = D, E = EQ(), n = ps.length, kn = ps.map((p, j) => j).filter(j => !un.includes(j));
    const pl = ps.map(place), pv = pl.every(Boolean) && new Set(pl.map(x => x[2])).size === n;
    const unk = un.map(j => 'p' + j), knT = kn.map(j => SP(PC[j], F(ps[j]))), blank = {}; if (free) unk.forEach(k => { blank[k] = 1; });
    const ways = free && !pv || !kn.length && /\bways?\b|\bpairs?\b|\be\.g\.|for example|\bany\b|different/i.test(D.text + ' ' + ansText());
    const parts = n > 3 && un.length > 2 ? 'Write the value of each digit.' : `The ${un.length === n ? '' : 'missing '}part${un.length > 1 ? 's are' : ' is'} ${andL(un.map(j => SP('a', F(ps[j]))))}.${ways ? ' This is one way.' : ''}`;
    const end = n > 3 ? E.end(`The parts make the whole, ${F(W)}.`, un.length === 1 && pl[un[0]] ? `${Bd(one(pl[un[0]][0], pl[un[0]][1]))} is ${Bd(F(ps[un[0]]))}.` : 'The place gives the digit its value.') : E.end(`The parts make the whole: ${ps.map(F).join(' + ')} = ${F(W)}.`, `${andL(ps.map(p => Bd(F(p))))} make ${Bd(F(W))}.`);
    const from = Object.fromEntries(unk.map(k => [k, 'w'])), rev = S => { if (D.S0.st) S.st = Object.assign({}, D.S0.st); unk.forEach(k => { S.rev[k] = true; }); }, arrows = unk.map(k => ['w', k]);
    const s1 = `The whole is ${SP('y', F(W))}.` + (kn.length ? n > 3 ? ' One part is missing.'.replace('One part is', un.length > 1 ? 'Some parts are' : 'One part is') : ` ${kn.length === 1 ? 'One part is' : 'The parts we know are'} ${andL(knT)}.` : ` Split it into ${n} parts.`);
    let steps, kind = 'split';
    if (D.ctr) {
      const ten = pv && W > 10;
      if (ten) kind = 'split-pv';
      steps = [{ say: s1, run: S => { S.dm = { wn: 1, blank }; }, anim: play },
        { say: ten ? 'Put 10 in one part. The rest go in the other part.' : `Move the counters. Every counter goes to a part.`, run: S => { rev(S); S.dm = { from, wfade: ps.map((_, j) => j), arrows, qnum: Object.fromEntries(unk.map(k => [k, 1])) }; }, anim: play },
        { say: `Count each part. ${parts}` + end, run: S => { rev(S); S.dm = { ans: unk, wfade: ps.map((_, j) => j), count: unk }; }, anim: play }];
    } else {
      // two parts: tens and ones (53 = 50 + 3), hundreds and the rest (412 = 400 + 12)
      let L = null, how = '';
      if (pv) { kind = 'split-pv'; how = kn.length ? `Look at the digits of ${F(W)}. ${un.map(j => `The ${pl[j][0]} is in the ${pl[j][1]} place.`).join(' ')}` : n > 3 ? 'Look at each digit. Say its place.' : `Look at each digit. ${F(W)} has ${andL(pl.map(([d, w]) => one(d, w)))}.`; L = un.map(j => ({ l: `${one(pl[j][0], pl[j][1])} =`, r: F(ps[j]), c: j })); }
      else if (n === 2 && [W].concat(ps).every(Number.isInteger)) {
        const big = Math.max(ps[0], ps[1]), sm = Math.min(ps[0], ps[1]), g = place(big);
        if (g && g[2] >= 10 && sm < g[2]) { kind = 'split-pv'; how = `${F(W)} has ${one(g[0], g[1])} and ${F(sm)} more.`; L = un.map(j => ps[j] === big ? { l: `${one(g[0], g[1])} =`, r: F(big), c: j } : { l: `${F(sm)} more =`, r: F(sm), c: j }); }
      }
      if (!L) {
        if (n === 2 && !kn.length) { how = `Choose one part: ${F(ps[0])}. Take it away to find the other part.`; L = [{ l: `${F(W)} − ${F(ps[0])} =`, r: F(ps[1]) }]; }
        else if (kn.length) { const K = sum(kn.map(j => ps[j])), rest = r6(W - K); how = `Take away the part we know. ${F(rest)} is left to split.`; L = [{ l: `${F(W)} − ${kn.map(j => F(ps[j])).join(' − ')} =`, r: F(rest) }, { l: `${un.map(j => F(ps[j])).join(' + ')} =`, r: F(rest) }]; }
        else return null;
      }
      const q = n > 3 ? F(W) : `${F(W)} = ${ps.map((p, j) => un.includes(j) ? '?' : F(p)).join(' + ')}`, qd = n > 3 ? F(W) : `${F(W)} = ${ps.map(F).join(' + ')}`, half = kind === 'split-pv';
      steps = [{ say: s1, run: S => { S.dm = { pan: Object.assign(pan(q, L, 0), { full: 1 }), blank }; }, anim: play },
        { say: how, run: S => { S.dm = { pan: Object.assign(pan(q, L, half ? L.length : kn.length ? 1 : L.length), { full: 1, noR: half || !kn.length }), blank }; }, anim: play },
        { say: parts + end, run: S => { rev(S); S.dm = { ans: unk, arrows, pan: Object.assign(pan(qd, L, L.length, 1), { full: 1 }) }; }, anim: play }];
    }
    const eq = done => `${E.g(F(W))}<span class="eq-op">=</span>${ps.map((p, j) => un.includes(j) ? E.a(F(p), done) : E.g(F(p))).join(E.op('+'))}`;
    return { eq, steps, kind, ans: un.map(j => ps[j]) };
  }
  // the problem's answer words ("Any 2, e.g. 3 + 1 = 4": one way of many)
  function ansText() { try { const el = TK.probEl && TK.probEl(), an = el && el.querySelector('.answer'); return an ? TK.textOf(an, true) : ''; } catch (e) { return ''; } }

  /* the fact family: the three numbers, the add facts (or × facts), the take-away facts (or ÷ facts). The facts the problem
     prints as given stay ink; each new pair comes in under or beside the model. A missing number is found first. */
  function factDemo(S0, P, F) {
    const V = vals(S0).map(num); if (S0.parts.length !== 2 || !V.every(fin) || V.some(x => x < 0)) return null;
    const mul = isMul(S0), [W, a, b] = V, E = EQ(); if (!mul && !near(a + b, W)) return null;
    const FS = facts(S0), same = near(a, b), key = (P.ans || []).filter(fin);
    if (key.length && !key.some(y => V.some(x => near(x, y)))) return null;
    const idx = FS.map((f, i) => i), grp = i => /[+×]/.test(FS[i]) ? 0 : 1, A = idx.filter(i => grp(i) === 0), B = idx.filter(i => grp(i) === 1), k1 = mul ? 'multiply' : 'add', k2 = mul ? 'divide' : 'subtract';
    const unk = KEYS(S0).filter(k => k === 'w' ? isQ(S0.whole) : isQ(S0.parts[+k.slice(1)])); if (unk.length > 1) return null;
    const show = (S, L) => { L.forEach(i => { S.rev['f' + i] = true; }); }, on = L => S => { unk.forEach(k => { S.rev[k] = true; }); show(S, L); };
    const names = mul ? `The total is ${SP('y', F(W))}. The two factors are ${SP('o', F(a))} and ${SP('g', F(b))}.` : `The whole is ${SP('y', F(W))}. The parts are ${SP('o', F(a))} and ${SP('g', F(b))}.`;
    const steps = [];
    if (unk.length) {
      const k = unk[0], x = k === 'w' ? W : k === 'p0' ? a : b, o = k === 'p0' ? b : a, nm = k === 'w' ? (mul ? 'total' : 'whole') : mul ? 'other factor' : 'other part';
      steps.push({ say: k === 'w' ? `The ${mul ? 'factors' : 'parts'} are ${SP('o', F(a))} and ${SP('g', F(b))}. Find the ${nm}.` : `The ${mul ? 'total' : 'whole'} is ${SP('y', F(W))}. One ${mul ? 'factor' : 'part'} is ${SP(k === 'p0' ? 'g' : 'o', F(o))}. Find the ${nm}.`, run: S => { S.dm = { hot: null }; }, anim: play });
      steps.push({ say: `${k === 'w' ? (mul ? 'Multiply' : 'Join the parts') : mul ? 'Use the inverse. Divide' : 'Use the inverse. Take the part away'}: ${k === 'w' ? `${F(a)} ${mul ? '×' : '+'} ${F(b)}` : `${F(W)} ${mul ? '÷' : '−'} ${F(o)}`} = <b>${F(x)}</b>.`, run: S => { S.rev[k] = true; S.dm = { arrows: k === 'w' ? [['p0', 'w'], ['p1', 'w']] : [['w', k]] }; }, anim: play });
      steps.push({ say: `Now write the ${k1} fact${A.length > 1 ? 's' : ''}. Then the ${k2} fact${B.length > 1 ? 's' : ''}.` + E.end(`${mul ? 'Dividing undoes multiplying' : 'Taking away undoes adding'}.`, `Same three numbers. ${mul ? 'Multiply and divide' : 'Add and take away'}.`), run: S => { on(idx)(S); S.dm = { hot: idx, fnew: idx }; }, anim: play });
    } else {
      steps.push({ say: names, run: S => { S.dm = {}; }, anim: play });
      steps.push({ say: (mul ? 'Multiply the factors.' : 'Add the parts.') + (same ? ` They are the same, so there is no swap.` : ` Swap them. The ${mul ? 'total' : 'whole'} stays the same.`), run: S => { on(A)(S); S.dm = { fnew: A, arrows: mul ? null : [['p0', 'w'], ['p1', 'w']] }; }, anim: play });
      steps.push({ say: (mul ? 'Now divide. Start with the total.' : 'Now subtract. Start with the whole.') + ` That makes ${FS.length} facts.` + E.end(`${mul ? 'Dividing undoes multiplying' : 'Taking away undoes adding'}.`, `Same three numbers. ${mul ? 'Multiply and divide' : 'Add and take away'}.`), run: S => { on(idx)(S); S.dm = { fnew: B, arrows: mul ? null : [['w', 'p0'], ['w', 'p1']] }; }, anim: play });
    }
    const eq = d => `<span class="eq-w">Facts:</span>${[['p0', a], ['p1', b], ['w', W]].map(([k, v]) => unk.includes(k) ? E.a(F(v), d) : E.g(F(v))).join('')}`;
    return { eq, steps, kind: mul ? 'facts-mul' : unk.length ? 'facts-miss' : 'facts', ans: unk.length ? [unk[0] === 'w' ? W : unk[0] === 'p0' ? a : b] : V, hidden: true };
  }

  /* the motion of a step (tk/motion.js): counters slide from where they were, a part taken away fades, the working comes in
     line by line, the answer last. The picture under it is the step's end picture. */
  function play(ctx) {
    const svg = ctx.svg(), Mo = window.AwsajMotion; if (!svg || !Mo || !Mo.seq) return null;
    const q = Mo.seq(svg), $ = s => [...svg.querySelectorAll(s)], dm = ctx.s.dm || {}, first = ctx.stepI === 1 || (ctx.stp && ctx.stp.i === 1);
    const slide = (els, gap, end) => { if (!els.length) return; const T = 800 + gap * (els.length - 1);
      els.forEach((e, j) => { const dx = +e.dataset.fx - +e.dataset.x, dy = +e.dataset.fy - +e.dataset.y, a = `translate(${dx}px, ${dy}px)`, d = gap * j / T, o = +(end == null ? 1 : end);
        q.to(e, [{ transform: a, opacity: 1, offset: 0 }, { transform: a, opacity: 1, offset: d }, { transform: 'translate(0px, 0px)', opacity: o, offset: Math.min(1, (gap * j + 800) / T) }, { transform: 'translate(0px, 0px)', opacity: o, offset: 1 }], { ms: T, with: j > 0 }); }); };
    if (first) {
      // the numbers the problem gives come in: the whole first, or the parts one after the other
      const c = (dm.blank && dm.blank.w ? [] : ['w']).concat(['p0', 'p1', 'p2', 'p3', 'p4', 'p5']);
      c.forEach(k => { const d = $(`[data-c="${k}"] .pw-dot`), t = $(`[data-c="${k}"] > text, [data-c="${k}"] > g`); if (t.length) q.fade(t); if (d.length) q.appear(d, { gap: Math.min(120, 1200 / d.length), with: t.length > 0 }); });
      if ($('[data-pan]').length) q.fade($('[data-pan]'));
      return q.play();
    }
    if ($('.pw-arrow').length) q.fade($('.pw-arrow, .pw-arrowh'));
    // a part of the whole is taken away: its counters are crossed out one at a time
    const xs = $('.pw-x'); if (xs.length && !dm.ans) q.draw(xs, { gap: Math.min(300, 2400 / xs.length), ms: 260 });
    const mv = $('.pw-dot[data-fx]'); if (mv.length) slide(mv, Math.min(140, 1800 / mv.length));
    const gh = $('.pw-ghost[data-fx]'); if (gh.length) slide(gh, 200, 0);
    const pn = $('[data-pan] [data-new="1"]'); if (pn.length) q.fade(pn, { gap: 700, ms: 400 });
    const f = $('[data-fact] [data-new="1"]'); if (f.length) { const by = {}; f.forEach(e => { (by[e.dataset.g] = by[e.dataset.g] || []).push(e); }); Object.values(by).forEach((L, i) => { if (i) q.wait(250); q.fade(L); }); }
    // count what is there: a gold ring round each counter in turn, then the number
    const cn = [].concat(dm.count || []).flatMap(k => $(`[data-c="${k}"] .pw-dot${k === 'w' && dm.cfrom != null ? '.c' + (dm.cfrom % 4) : dm.ans && k !== 'w' ? '' : ':not(.fade)'}`));
    if (dm.ten) { const b = $('.pw-ten'); if (b.length) q.draw(b, { ms: 700 }); }
    else if (cn.length && cn.length <= 20) q.ring(cn, { gap: Math.min(420, 3600 / cn.length), pad: 3, sw: 4 });
    const fi = $('[data-fadein]'); if (fi.length) q.fade(fi);
    return q.play();
  }

  // a counter's place in a circle of radius r at x, y (n counters in rows of up to 5, under the circle's number)
  function dotXY(x, y, r, n, j) {
    const per = n <= 5 ? n : n > 10 ? 5 : Math.ceil(n / Math.ceil(n / 5)), rows = Math.ceil(n / per), d = Math.min(r * 1.6 / per, r * 1.25 / rows, 34);
    return [x + ((j % per) - (per - 1) / 2) * d, y + r * 0.24 + (Math.floor(j / per) - (rows - 1) / 2) * d, d * 0.4];
  }
  // a counter into (d = 1) or out of (d = -1) part k: from now on every number is a number and the whole counts them; a
  // circle hidden now stays hidden
  function addTo(s, k, d) {
    const S = solved(s), ps = S.parts.map(p => num(p.v)); if (!ps.every(x => Number.isInteger(x) && x >= 0)) return false;
    const i = +k.slice(1); if (ps[i] + d < 0 || sum(ps) + d > SMALL) return false;
    KEYS(s).forEach(q => { if (def.hidden0(s, q)) s.hid[q] = true; });
    ps[i] += d; s.parts = ps; s.whole = sum(ps); s.st = {}; s.dm = null;
  }

  const def = {
    key: 'partwhole', aliases: ['factfamily'], title: 'Part-whole model', titleFor: key => key === 'factfamily' ? 'Fact family' : 'Part-whole model', icon: '🍒', place: 'tab', kit: 'Bar', headH: 0, winId: 'p-partwhole', fluid: 'both',
    demo,
    // wide enough for the picture and the Show me step card side by side (the tool audit: open tools wide)
    winW: (ctx, AW) => Math.min(AW * 0.8, 1100),
    init(cfg, ctx) {
      const ff = ctx.key === 'factfamily' || cfg.k === 'factfamily';
      cfg = hideUnshown(cfg) || cfg;
      // a part left empty in the data (null) is the unknown
      let parts = Array.isArray(cfg.parts) ? cfg.parts.slice(0, 6).map(v => v == null || v === '' ? '?' : v) : null;
      if (!parts || parts.length < 2) parts = [parts && parts[0] != null ? parts[0] : 6, '?'];
      const s = { whole: cfg.whole != null ? cfg.whole : 10, parts, unit: cfg.unit || '', st: { answers: cfg.answers, answer: cfg.answer },
        facts: (ff || cfg.facts) ? (cfg.facts === 8 || cfg.facts === '8' ? 8 : 4) : 0, ctr: false, hid: {} };
      if (ff && !Object.keys(cfg).filter(k => k !== 'k').length) { s.whole = 10; s.parts = [6, 4]; }
      // counters on unless the set-up says no (they show only while every number is 20 or less); off with the fact family
      s.ctr = cfg.counters != null ? !!cfg.counters : !s.facts;
      s.rev = {}; KEYS(s).forEach(k => { if (!def.isQk(s, k)) s.rev[k] = true; });
      return s;
    },
    isQk: (s, k) => k === 'w' ? isQ(s.whole) : isQ(s.parts[+k.slice(1)]),
    hidden0: (s, k) => !!((def.isQk(s, k) || (s.hid || {})[k]) && !(s.all || (s.rev || {})[k])),
    col0: () => ({}),
    fix(ctx) { const s = ctx.s; s.hid = s.hid || {}; s.st = s.st || {}; },
    val(s, k) { const S = solved(s); return k === 'w' ? S.whole.v : S.parts[+k.slice(1)].v; },
    // the circles show every number (a "?" until shown): no readings row, so the picture keeps its room
    read: () => [],
    pick(ctx) { const k = ctx.sel && ctx.sel.k; return k && KEYS(ctx.s).includes(k) ? k : null; },
    controls(ctx) {
      const s = ctx.s, k = this.pick(ctx), v = k ? this.val(s, k) : null, n = num(v), hid = !!k && this.hidden(ctx, k), keep = () => { ctx.sel = { k }; };
      const set = x => { if (k === 'w') s.whole = x; else s.parts[+k.slice(1)] = x; };
      const can2 = s.parts.length === 2;
      return [
        k && !hid && isNum(v) && fin(n) ? { t: 'step', k: 'val', label: NAME(k), val: n, html: esc(txt(s, v)), min: 0, max: 1e7, inc: () => { keep(); set(Math.round((n + 1) * 1000) / 1000); }, dec: () => { keep(); if (n - 1 < 0) return false; set(Math.round((n - 1) * 1000) / 1000); } } : null,
        !k ? null : hid ? { t: 'btn', k: 'show', label: `Show ${NAME(k)}`, ic: 'eye', pri: true, run: () => { keep(); s.rev[k] = true; } }
          : { t: 'btn', k: 'hide', label: 'Hide (?)', ic: 'eyeoff', run: () => { keep(); s.hid[k] = true; s.rev[k] = false; s.all = false; } },
        { t: 'seg', k: 'facts', label: 'Fact family', val: s.facts, opt: true, dis: !can2, opts: can2 ? [[0, 'No facts'], [4, '4 facts'], [8, '8 facts']] : [[0, 'No facts']], pick: x => { s.facts = +x; } },
        small(s) ? { t: 'btn', k: 'ctr', label: s.ctr ? 'Hide the counters' : 'Show counters', ic: 'fill', opt: true, on: !!s.ctr, run: () => { s.ctr = !s.ctr; } } : null,
      ];
    },
    // what the model shows (tools_touch_test): each circle's number on show, the facts on show
    shows(ctx) { const s = ctx.s, dm = s.dm || {}, out = []; KEYS(s).forEach(k => { if (!this.hidden(ctx, k) && !(dm.blank && dm.blank[k])) out.push(txt(s, this.val(s, k))); }); facts(s).forEach((f, i) => { if (ctx.shown('f' + i)) out.push(f); }); return out; },
    // a number that is the problem's answer (not one it gives) becomes a "?" (worked out from the others). A set-up that
    // already marks its unknown with "?" keeps every number it gives (412 = 300 + ?: the answer is worked out, the tool
    // audit's "NaN + NaN" bug); the numbers the problem's picture shows count as given
    hideAnswer(cfg, A) {
      if (hasQ(cfg)) return keyFill(cfg, A.vals || []);
      // the given numbers: the best-tools data's own list, else what the problem shows (its answer spans left out: the
      // frame's reading counts a revealed answer line such as "35 = 20 + 15" as given)
      const G = recGives() || pageGives();
      return hideIn(cfg, v => (A.vals || []).some(x => near(x, num(v))) && !G.some(g => near(g, num(v))));
    },
    // Show steps (Tim, 4 Dec; the tool without a Show me for this problem): one circle a step, lit, with its number and the
    // running result; the last step is the answer. None when the numbers are words (the guide's steps instead)
    steps(ctx) {
      const s = ctx.s, S = solved(s), T = v => txt(s, v), N = k => num(this.val(s, k)), C = k => `[data-c="${k}"] > circle.pw-c`, out = [];
      if (!KEYS(s).every(k => fin(N(k)))) return [];
      const ps = KEYS(s).slice(1), all = X => { KEYS(s).forEach(k => { X.rev[k] = true; }); };
      if (this.isQk(s, 'w')) {
        let tot = 0;
        ps.forEach((k, i) => { const was = tot; tot += N(k); out.push({ say: i ? `${T(N(k))}. ${T(was)} + ${T(N(k))} = ${T(tot)}.` : `${T(N(k))}.`, hi: C(k), run: X => { X.rev[k] = true; } }); });
        out.push({ say: `The whole is ${T(S.whole.v)}.`, hi: C('w'), run: all });
      } else {
        let left = N('w');
        out.push({ say: `The whole is ${T(S.whole.v)}.`, hi: C('w'), run: X => { X.rev.w = true; } });
        ps.filter(k => !this.isQk(s, k)).forEach(k => { const was = left; left -= N(k); out.push({ say: `${T(N(k))}. ${T(was)} − ${T(N(k))} = ${T(left)} left.`, hi: C(k), run: X => { X.rev[k] = true; } }); });
        const qs = ps.filter(k => this.isQk(s, k));
        out.push({ say: !qs.length ? `The whole is ${T(S.whole.v)}. The parts are ${ps.map(k => T(N(k))).join(' and ')}.` : qs.length === 1 ? `The missing part is ${T(this.val(s, qs[0]))}.` : `The missing parts are ${qs.map(k => T(this.val(s, k))).join(' and ')}.`, hi: qs.length ? qs.map(C) : C('w'), run: all });
      }
      return out;
    },
    summary: ctx => { const s = ctx.s, S = solved(s); return { whole: S.whole.v, parts: S.parts.map(p => p.v), facts: s.facts, counters: s.ctr, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    hidden(ctx, k) { return (this.isQk(ctx.s, k) || ctx.s.hid[k]) && !ctx.shown(k); },
    draw(ctx) {
      // the facts go under the model or beside it, whichever lets the whole picture show bigger in its room (tool_read):
      // the model is never shrunk to make room for the facts; text grows with A− / A+ (tz)
      const s0 = ctx.s;
      transient(s0, '_tray', ctx.mode !== 'show' && ctrOn(s0) && s0.parts.length === 2 && !s0.facts);
      fitRoom(ctx);
      const { s, v } = ctx, G = geo(s), S = solved(s), sel = ctx.sel || {}, tz = ctx.z || 1, FS = facts(s), nf = FS.length;
      const { fc, beside, VW, VH, FW } = G, dm = s.dm || {}, ctr = ctrOn(s), n = G.n, mul = isMul(s);
      const ansK = [].concat(dm.ans || []);
      let g = '';
      const edge = (x1, y1, r1, x2, y2, r2) => { const d = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / d, uy = (y2 - y1) / d; return `<line class="pw-link" x1="${x1 + ux * r1}" y1="${y1 + uy * r1}" x2="${x2 - ux * r2}" y2="${y2 - uy * r2}"/>`; };
      G.xs.forEach(x => { g += edge(G.cx, G.wy, G.wr, x, G.py, G.pr); });
      const at = k => k === 'w' ? [G.cx, G.wy, G.wr] : [G.xs[+k.slice(1)], G.py, G.pr];
      // the numbers as numbers: the parts' counters make up the whole's, part by part (orange, then green ...)
      const pv = S.parts.map(p => num(p.v)), wv = num(S.whole.v);
      const comp = pv.every(x => Number.isInteger(x) && x >= 0) && Number.isInteger(wv) && sum(pv) === wv ? pv.flatMap((c, i) => Array.from({ length: c }, (_, m) => [i, m])) : null;
      const off = i => pv.slice(0, i).reduce((t, x) => t + x, 0);
      // a green dashed arrow beside a link (the parts join; a part comes out of the whole)
      const arrow = (a, b) => {
        const [x1, y1, r1] = at(a), [x2, y2, r2] = at(b), L = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / L, uy = (y2 - y1) / L;
        let nx = -uy, ny = ux; const mx = (x1 + x2) / 2; if (Math.abs(mx + nx * 10 - G.cx) > Math.abs(mx - G.cx)) { nx = -nx; ny = -ny; }
        const o = 30, sx = x1 + ux * (r1 + 4) + nx * o, sy = y1 + uy * (r1 + 4) + ny * o, ex = x2 - ux * (r2 + 16) + nx * o, ey = y2 - uy * (r2 + 16) + ny * o;
        const hx = ex + ux * 14, hy = ey + uy * 14;
        return `<line class="pw-arrow" x1="${sx}" y1="${sy}" x2="${ex}" y2="${ey}"/><polygon class="pw-arrowh" points="${hx},${hy} ${ex - uy * 9},${ey + ux * 9} ${ex + uy * 9},${ey - ux * 9}"/>`;
      };
      // a number in a blue box (the answer, on the last step)
      const boxed = (bx, by, str, fs) => { const w = Math.max(fs * 1.3, String(str).length * fs * 0.62 + 22), h = fs * 1.35;
        return `<g data-fadein="1"><rect class="pw-abox" x="${bx - w / 2}" y="${by - h / 2}" width="${w}" height="${h}" rx="10"/>${W1.textSVG(bx, by + 1, str, fs, 'pw-atxt')}</g>`; };
      const circ = (k, x, y, r, p) => {
        const i = k === 'w' ? -1 : +k.slice(1), blank = !!(dm.blank && dm.blank[k]), hid = !blank && this.hidden(ctx, k), expr = dm.expr && dm.expr[k], isA = ansK.includes(k);
        const t = txt(s, p.v), c = s.col[k];
        const cls = blank ? 'blank' : hid ? 'q' : k === 'w' ? 'w' : 'p c' + (i % 4);
        let o = `<g class="pw-g" data-c="${k}"><circle class="pw-c ${cls}${isA ? ' ans' : ''}${sel.k === k ? ' hi' : ''}" cx="${x}" cy="${y}" r="${r}"${c && !hid && !blank ? ` style="fill:${c}"` : ''}/>`;
        if (blank) return o + '</g>';
        const nv = num(p.v), from = dm.from && dm.from[k];
        if (!hid && ctr && Number.isInteger(nv) && nv > 0) {
          for (let j = 0; j < nv; j++) {
            const [dx, dy, rr] = dotXY(x, y, r, nv, j);
            let col = i >= 0 ? 'c' + (i % 4) : 'cn', fade = !!(dm.fade && dm.fade[k]), lift = false, src = null;
            if (i < 0 && comp && !dm.wn) {
              const [pi, m] = comp[j]; col = 'c' + (pi % 4);
              if (dm.wfade && dm.wfade.includes(pi)) { fade = true; lift = !!dm.lift; }
              if (from === 'parts') src = dotXY(G.xs[pi], G.py, G.pr, pv[pi], m);
            }
            if (i >= 0 && from === 'w' && comp) src = dotXY(G.cx, G.wy, G.wr, wv, off(i) + j);
            o += `<circle class="pw-dot ${col}${fade ? ' fade' : ''}"${i >= 0 ? ` data-dot="${k}"` : ''} data-x="${dx}" data-y="${dy}"${src ? ` data-fx="${src[0]}" data-fy="${src[1]}"` : ''}${lift ? ' data-lift="1"' : ''} cx="${dx}" cy="${dy}" r="${rr}"/>`;
            if (i < 0 && fade && dm.wcross) { const q = rr * 0.95; o += `<path class="pw-x" d="M${dx - q} ${dy - q} L${dx + q} ${dy + q} M${dx + q} ${dy - q} L${dx - q} ${dy + q}"/>`; }
          }
          const fs = Math.min(46, 40 * tz), ny = y - r * 0.6;
          if (i < 0 && dm.ten && nv > 10) { const p = dotXY(x, y, r, nv, 0), z = dotXY(x, y, r, nv, 9), m = p[2] + 6; o += `<rect class="pw-ten" x="${p[0] - m}" y="${p[1] - m}" width="${z[0] - p[0] + 2 * m}" height="${z[1] - p[1] + 2 * m}" rx="10"/>`; }
          if (dm.qnum && dm.qnum[k]) o += `<text class="qtxt" x="${x}" y="${ny}" font-size="${fs}" font-weight="700" text-anchor="middle" dominant-baseline="middle" pointer-events="none">?</text>`;
          else if (!(dm.nonum && dm.nonum[k])) o += isA ? boxed(x, ny, t, fs) : `<text x="${x}" y="${ny}" font-size="${fs}" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="t-ink" pointer-events="none">${esc(t)}</text>`;
        } else if (expr && (hid || !ctr)) {
          // the sum that makes this number (300 + 112 in the whole as the parts join; 412 − 300 in the missing part)
          o += `<g data-fadein="1">${W1.textSVG(x, y, expr, W1.fitSize(expr, r * 1.8, Math.min(r * 0.5, 34 * tz)), 't-ink')}</g>`;
          if (from === 'parts' && i < 0) S.parts.forEach(q => { const qi = S.parts.indexOf(q); o += `<text class="pw-ghost t-ink" data-x="${x}" data-y="${y}" data-fx="${G.xs[qi]}" data-fy="${G.py}" x="${x}" y="${y}" font-size="${Math.min(G.pr * 0.6, 40 * tz)}" font-weight="700" text-anchor="middle" dominant-baseline="middle">${esc(txt(s, q.v))}</text>`; });
          if (dm.qx && dm.qx[k]) o += '';
        } else if (hid) o += W1.textSVG(x, y, '?', 52 * Math.min(tz, 1.3), 'qtxt');
        else if (isA) o += boxed(x, y, t, W1.fitSize(t, r * 1.6, Math.min(r * 0.62, 44 * tz)));
        else o += W1.textSVG(x, y, t, W1.fitSize(t, r * 1.85, Math.min(r * 0.8, 46 * tz)), 't-ink');
        return o + '</g>';
      };
      // the words "whole" and "part" beside their circles (ELL: the names on the picture)
      g += `<text class="pw-lab w" x="${G.cx - G.wr - 12}" y="${G.wy - G.wr * 0.45}" text-anchor="end" dominant-baseline="middle">${mul ? 'total' : 'whole'}</text>`;
      if (n === 2) G.xs.forEach((x, i) => { g += `<text class="pw-lab c${i}" x="${i ? x + G.pr + 8 : x - G.pr - 8}" y="${G.py - G.pr * 0.75}" text-anchor="${i ? 'start' : 'end'}" dominant-baseline="middle">${mul ? 'factor' : 'part'}</text>`; });
      (dm.arrows || []).forEach(([a, b]) => { g += arrow(a, b); });
      g += circ('w', G.cx, G.wy, G.wr, S.whole);
      S.parts.forEach((p, i) => { g += circ('p' + i, G.xs[i], G.py, G.pr, p); });
      // Try it: the counter tray between the parts (drag a counter into a part)
      if (G.tray) {
        const tx = G.cx, ty = G.py + G.pr * 0.25;
        g += `<rect class="pw-tray" x="${tx - 58}" y="${ty - 30}" width="116" height="60" rx="30"/>` +
          [0, 1].map(i => `<circle class="pw-dot pw-src c${i}" data-src="${i}" cx="${tx + (i ? 26 : -26)}" cy="${ty}" r="18"/>`).join('') +
          `<text class="pw-lab" x="${tx}" y="${ty + 52}" text-anchor="middle" dominant-baseline="middle" style="fill:var(--muted)">drag in</text>`;
      }
      if (G.P) g += panG(dm.pan, G);
      const ff = Math.min(52, FFS * tz);
      FS.forEach((f, i) => {
        const rows = Math.ceil(nf / fc), x = beside ? G.mw + 20 + Math.floor(i / rows) * (FW + 12) : i % 2 ? VW / 2 + 6 : M,
          y = beside ? (VH - rows * 78 + 14) / 2 + (i % rows) * 78 : G.fy + Math.floor(i / 2) * 78, w = beside ? FW : VW / 2 - 6 - M, on = ctx.shown('f' + i);
        g += `<g data-fact="${i}"><rect class="pw-fact${on ? '' : ' q'}" x="${x}" y="${y}" width="${w}" height="64" rx="14"/>` + `<g${on && dm.fnew && dm.fnew.includes(i) ? ` data-new="1" data-g="${/[+×]/.test(f) ? 0 : 1}"` : ''}>` + W1.textSVG(x + w / 2, y + 32, on ? f : '?', on ? W1.fitSize(f, w, ff) : 36 * Math.min(tz, 1.3), on ? 't-ink' : 'qtxt') + '</g></g>';
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${VW} ${VH}" xmlns="${NS}" role="img" aria-label="Part-whole model">${g}</svg>`;
      ctx.minFs = Math.min(40, 30 * tz); size(ctx, VW, VH);
    },
    parts: '[data-c], [data-fact]',
    partLabel: (ctx, el) => el.dataset.c ? NAME(el.dataset.c) : 'Fact ' + (+el.dataset.fact + 1),
    part: (ctx, el) => { const c = el.closest && el.closest('.wyt [data-c]'); return c ? c.dataset.c : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol: (ctx, id, c) => { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    canMove(s, k) { if (k === 'w') return false; const S = solved(s), i = +k.slice(1), j = s.parts.length === 2 ? 1 - i : -1; return j >= 0 && Number.isInteger(num(S.parts[j].v)) && num(S.parts[j].v) > 0 && Number.isInteger(num(S.parts[i].v)); },
    move1(s, k) {      // 1 from the other part into this one (2 parts; the whole stays)
      const S = solved(s), i = +k.slice(1), j = 1 - i;
      KEYS(s).forEach(q => { if (def.hidden0(s, q)) s.hid[q] = true; });
      s.parts[i] = num(S.parts[i].v) + 1; s.parts[j] = num(S.parts[j].v) - 1; if (isQ(s.whole)) s.whole = num(S.whole.v);
      s.dm = null;
    },
    // a tap acts at once (no pop-up): a fact shows or hides; with counters a circle hides (?) or shows; over 20 a circle's
    // "?" shows, or the circle is picked (its − / + under it)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const c = el.closest && el.closest('[data-c]'), f = el.closest && el.closest('[data-fact]');
      if (f) { const i = +f.dataset.fact, on = ctx.shown('f' + i); return ctx.act(() => { s.rev['f' + i] = !on; if (on) s.all = false; }); }
      if (!c) return;
      const k = c.dataset.c;
      if (ctrOn(s) && !s.facts) return ctx.act(() => { if (this.hidden(ctx, k)) { s.rev[k] = true; s.hid[k] = false; } else { s.hid[k] = true; s.rev[k] = false; s.all = false; } s.dm = null; });
      if (this.hidden(ctx, k)) return ctx.act(() => { s.rev[k] = true; ctx.sel = { k }; s.dm = null; });
      ctx.sel = { k }; ctx.draw();
    },
    mount(ctx) {
      const out = p => { const G = geo(ctx.s); return p[0] < -10 || p[1] < -10 || p[0] > G.VW + 10 || p[1] > G.VH + 10; };
      W1.gestures(ctx, {
        grab: el => { const d = el.closest && el.closest('[data-dot], [data-src]'); return d ? (d.dataset.src != null ? { src: +d.dataset.src } : { k: d.dataset.dot }) : null; },
        over: (ref, p) => {
          const t = def.circAt(ctx, p);
          if (ref.src != null) return t && t !== 'w' ? { text: 'Add 1 here', go: true } : { text: t === 'w' ? 'Put it in a part' : '1 counter' };
          if (out(p)) return { text: 'Take it away', go: true };
          return t && t !== ref.k && t !== 'w' ? (def.canMove(ctx.s, t) ? { text: 'Move 1 here', go: true } : { text: 'Not here' }) : { text: '1 counter' };
        },
        drop: (ref, p) => {
          const t = def.circAt(ctx, p), s = ctx.s;
          if (ref.src != null) { if (t && t !== 'w') { const r = ctx.act(() => addTo(s, t, 1)); if (r === false) ctx.toast('20 counters is the most'); return r; } return ctx.draw(); }
          if (out(p) && ref.k) return ctx.act(() => addTo(s, ref.k, -1));
          if (t && t !== ref.k && t !== 'w' && this.canMove(s, t)) return ctx.act(() => this.move1(s, t)); ctx.draw();
        },
        noRing: () => true,
      });
    },
    circAt(ctx, p) { const G = geo(ctx.s); if (Math.hypot(p[0] - G.cx, p[1] - G.wy) < G.wr) return 'w'; const i = G.xs.findIndex(x => Math.hypot(p[0] - x, p[1] - G.py) < G.pr + 10); return i >= 0 ? 'p' + i : null; },
    cC(ctx, k) { const G = geo(ctx.s); return k === 'w' ? P2S(ctx, G.cx, G.wy) : P2S(ctx, G.xs[+k.slice(1)], G.py); },
    help: [
      { demo: 'drag', say: 'Drag a counter into a part. The whole counts them.', show: ctx => ({ pts: [def.cC(ctx, 'p0'), def.cC(ctx, 'p1')] }) },
      { demo: 'tap', say: 'Tap a circle to hide it (?). Tap again to show it.', show: ctx => ({ tap: true, pts: [def.cC(ctx, 'w')] }) },
      { demo: 'tap', say: 'Big numbers: tap a circle, then change it with − and + under the model.', show: ctx => ({ tap: true, pts: [def.cC(ctx, 'p0')] }) },
      { demo: 'tap', say: 'The gear has 4 facts or 8 facts: the fact family.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Cover a part (tap it: ?) and ask: the whole is 10, one part is 6, what is the other part?',
      'Counters make the bond concrete: drag counters from one part to the other and watch the whole stay the same.',
      'The fact family uses the same three numbers: show the facts one at a time and ask for the next.',
      'Words work too (house: roof, door, window) for the PK-G1 idea of parts and a whole.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, G.xs[0] - G.pr, G.py - G.pr, 2 * G.pr, 2 * G.pr); }, say: 'Drag a counter into a part, or tap a part to hide it.', side: 'right' },
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, G.cx - G.wr, G.wy - G.wr, 2 * G.wr, 2 * G.wr); }, say: 'The whole is at the top: the parts join to make the whole.', side: 'right' },
      HELPBTN],
    facts, solved, geo, hideIn, hideUnshown, pageGives,
  };
  void clamp;
  TK.define(def);
})();
