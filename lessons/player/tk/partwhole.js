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
  const M = 8, FFS = 44, SMALL = 20, CARDH = 104;
  function solved(s) { return W1.solvePW(s.whole, s.parts, s.st || {}); }
  if (!document.getElementById('tk-css-partwhole')) {
    const st = document.createElement('style'); st.id = 'tk-css-partwhole';
    st.textContent = `.wyt .pw-pan { fill: #fff; stroke: #B9C6D6; stroke-width: 3; }
.wyt .pw-pt { fill: #1d2733; font-family: var(--ui); pointer-events: none; } .wyt .pw-pa { fill: #1857b8; } .wyt .pw-pq { fill: #B4530A; }
.wyt .pw-pl { stroke: #B9C6D6; stroke-width: 3; }
.wyt .pw-x { fill: none; stroke: #C62828; stroke-width: 4.5; stroke-linecap: round; pointer-events: none; }
.wyt .pw-ten { fill: none; stroke: #C98A00; stroke-width: 5; pointer-events: none; }
.wyt .pw-lab { font-size: 30px !important; }
.wyt .pw-halo { fill: none; stroke: #1857b8; stroke-width: 5; stroke-dasharray: 12 9; pointer-events: none; }
.wyt .pw-chip rect { fill: #FFE9A8; stroke: #C98A00; stroke-width: 3; } .wyt .pw-chip.on rect { stroke: #1857b8; stroke-width: 6; } .wyt .pw-chip { cursor: pointer; }
.wyt .pw-minus circle { fill: #fff; stroke: #1857b8; stroke-width: 4; } .wyt .pw-minus path { stroke: #1857b8; stroke-width: 6; stroke-linecap: round; } .wyt .pw-minus { cursor: pointer; }`;
    document.head.appendChild(st);
  }
  const transient = (s, k, v) => Object.defineProperty(s, k, { value: v, writable: true, configurable: true, enumerable: false });
  function geo(s, f) {
    f = f || s._fit || {};
    const n = s.parts.length, side = !!(s.dm && s.dm.pan) || !!s.facts, pr = side ? (n > 4 ? 60 : 66) : n > 4 ? 64 : n > 3 ? 72 : 82, wr = side ? 74 : 94, tray = !!s._tray && n === 2;
    // the words "whole" and "part" beside their circles (two parts), the counter tray between the parts (Try it)
    const lab = n === 2 ? (isMul(s) ? 96 : 74) : 0, sp0 = Math.max(2 * pr + 40, tray ? 2 * pr + 150 : 0), dy0 = wr + pr + 50;
    const sp = Math.max(sp0, f.sp || (n <= 2 ? 330 : n === 3 ? 250 : 190)), dy = Math.max(dy0, f.dy || 234);
    const mw = Math.max(2 * wr + 2 * 84, (n - 1) * sp + 2 * pr + 2 * lab) + 2 * M, mh = 2 * wr + dy - wr + pr + 2 * M + (s.dm && s.dm.mv && s.dm.mv.t === 'put' ? CARDH : 0);
    // the working beside (or under) the model (Show me with bigger numbers): the same box on every step
    const pn = s.dm && s.dm.pan, P = pn ? panBox(pn) : null;
    const nf = facts(s).length, beside = (nf > 0 || !!P) && !!f.beside, fc = nf > 4 ? 2 : 1, FW = nf ? Math.max(230, Math.max(...facts(s).map(x => x.length)) * FFS * 0.57 + 34) : 0;
    const VW = P ? (beside ? mw + 24 + P.w + M : Math.max(mw, P.w + 2 * M)) : !nf ? mw : beside ? mw + 20 + fc * (FW + 12) : Math.max(mw, 2 * FW + 16),
      VH = P ? (beside ? Math.max(mh, P.h + 2 * M) : mh + 12 + P.h) : !nf ? mh : beside ? Math.max(mh, Math.ceil(nf / fc) * 78) : mh + 16 + Math.ceil(nf / 2) * 78;
    const cx = beside ? mw / 2 : VW / 2, wy = M + wr + (beside ? (VH - mh) / 2 : 0), py = wy + dy;
    const xs = s.parts.map((_, i) => cx + (i - (n - 1) / 2) * sp);
    return { n, cx, wy, py, pr, wr, xs, sp, dy, sp0, dy0, mw, mh, nf, fc, beside, P, FW, tray, fy: M + mh + 8, VW, VH, H: VH };
  }
  const PFS = 48, PRH = 72, rowH = pn => pn.fs ? pn.fs * 1.5 : PRH;
  function panBox(pn) {
    const fs = pn.fs || PFS, wd = x => String(x).length * fs * 0.57, w = Math.max(280, wd(pn.q + (pn.full ? '' : ' ' + (pn.dz || pn.done || '???'))), ...pn.L.map(x => wd(x.l + ' ' + x.r))) + 44;
    return { w, h: (pn.L.length + 1) * rowH(pn) + 26 };
  }
  // the working: the problem on top (its "?" is the answer at the end), then line by line; the last answer is blue
  function panG(pn, G) {
    const PRH = rowH(pn), PFS1 = pn.fs || PFS, P = G.P, x = G.beside ? G.mw + 24 : (G.VW - P.w) / 2, y = G.beside ? (G.VH - P.h) / 2 : G.mh + 4, row = i => y + 13 + PRH * (i + 0.5), end = !!pn.done;
    const T = (i, l, r, blue, nw, q) => `<text${nw ? ' data-new="1"' : ''} class="pw-pt${q ? ' q' : ''}" x="${x + 22}" y="${row(i)}" dominant-baseline="central" font-size="${PFS1}" font-weight="700">${esc(l)}${r === '' ? '' : ` <tspan${blue ? ' class="pw-pa"' : r === '?' ? ' class="pw-pq"' : ''}>${esc(r)}</tspan>`}</text>`;
    let g = `<g data-pan="1"><rect class="pw-pan" x="${x}" y="${y}" width="${P.w}" height="${P.h}" rx="16"/>` + T(0, pn.q, pn.full ? '' : end ? pn.done : '?', end, end, true) +
      `<line class="pw-pl" x1="${x + 18}" y1="${y + 13 + PRH}" x2="${x + P.w - 18}" y2="${y + 13 + PRH}"/>`;
    pn.L.slice(0, pn.n).forEach((z, i) => { const lastL = end && !z.k && (i === pn.L.length - 1 || pn.full); g += T(i + 1, z.l, pn.noR ? '?' : z.r, lastL, !end || lastL); });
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
    if (!s.facts || s.parts.length !== 2 || (s.dm && s.dm.mv)) return [];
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
  const SPLIT_W = /complete|fill|missing|(?:partition|break (?:it |them )?apart)|split|break|convert|ways?\b|bond|expanded|write the number/i;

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
  // a + b by place value, the ones first: "8 + 5 = 13", "40 + 30 = 70", then "70 + 13 = 83"; one place only: "4 tens + 3 tens = 7 tens"
  function addWork(ps, F) {
    if (ps.length > 2) {
      const L = []; let t = ps[0]; const nz = ps.slice(1).filter(x => x); if (nz.length < 2) return null;
      nz.forEach(p => { L.push({ l: `${F(t)} + ${F(p)} =`, r: F(r6(t + p)) }); t = r6(t + p); });
      return { L, how: 'Add two parts first. Then add the next part.' };
    }
    const A = digitsOf(ps[0]), B = digitsOf(ps[1]), us = [...new Set(A.concat(B).map(x => x.u))].sort((x, y) => x - y);   // the smallest place first
    const both = us.filter(u => A.some(x => x.u === u) && B.some(x => x.u === u)); if (!both.length) return null;
    if (us.length === 1) { const u = us[0], n = PN[u], a = A[0].k, b = B[0].k; if (u === 1 || !n) return null; return { L: [{ l: `${a} ${n} + ${b} ${n} =`, r: `${a + b} ${n}` }, { l: `${F(ps[0])} + ${F(ps[1])} =`, r: F(r6(ps[0] + ps[1])) }], how: `Count in ${n}: ${a} ${n} and ${b} ${n}.`, one: 1 }; }
    const sub = us.map(u => { const a = A.find(x => x.u === u), b = B.find(x => x.u === u); return r6((a ? a.v : 0) + (b ? b.v : 0)); });
    if (both.length > 4) {      // many digits: the second part goes on in steps, smallest place first
      if (B.length > 5) return null; let t = ps[0];
      return { L: B.reverse().map(x => { const z = { l: `${F(t)} + ${F(x.v)} =`, r: F(r6(t + x.v)) }; t = r6(t + x.v); return z; }), how: `Add ${F(ps[1])} in steps, one place at a time.` };
    }
    const L = both.map(u => ({ l: `${F(A.find(x => x.u === u).v)} + ${F(B.find(x => x.u === u).v)} =`, r: F(sub[us.indexOf(u)]) }));
    L.push({ l: `${sub.slice().reverse().map(F).join(' + ')} =`, r: F(r6(ps[0] + ps[1])) });
    return { L, how: both.length > 1 ? `Add the ${andL(both.map(u => PN[u]))}.` : `Add the ${PN[both[0]]} first.` };
  }
  // W − k: the known part goes in steps, smallest place first (63 − 8 = 55, 55 − 20 = 35); one digit over a ten in two (63 − 3, 60 − 5)
  function subWork(W, k, F) {
    let D = digitsOf(k).map(x => x.v).reverse(); if (!D.length || D.length > 5) return null;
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

  /* ---------------- Try it, one step at a time: the student's own moves on the model (s.dm.mv, only while the step waits)
     put: the numbers and the ? on cards go into the circles (tap a card, then a circle, or drag it). join: a tap on a part
     sends its counters to the whole. cross: each tap on the whole crosses out 1 counter. add: each tap on the empty part
     puts 1 counter in. share: the whole's counters go into the parts, the last part takes the rest. A − takes 1 back. */
  const cards = (nm, ask, w1) => ({ ask: ask || 'Put each card in its circle. The <b>whole</b> is at the top.', move: true, start: S => { S.dm = { mv: { t: 'put', c: [nm[1], nm[0]].concat(nm.slice(2)), at: {}, sel: null } }; },
    check: S => { const m = S.dm.mv, n = Object.keys(m.at).length; return n < nm.length ? 'Fill every circle.' : m.c[m.at.w] === nm[0] || `The ${w1 || 'whole'} is all of it.`; } });
  const mvStart = (mv, rev) => S => { (rev || []).forEach(k => { S.rev[k] = true; }); S.dm = { mv }; };
  // the lines of working a step adds, each answer a box: "40 + 30 = [ ]"
  const lineAsk = (L, a, b) => { const N = L.slice(a, b); if (!N.length || N.length > 4 || !N.every(x => /[=:]$/.test(x.l) && /^[\d,.]+( [a-z]+)?$/.test(x.r))) return null; const seen = {};
    return { ask: N.map(x => esc(x.l) + ' ' + x.r.replace(/^[\d,.]+/, m => { const k = seen[m] = (seen[m] || 0) + 1; return `[[${'0'.repeat(k - 1)}${m}]]`; })).join('<br>'), hint: 'Work it out again.' }; };
  const cw = ['orange', 'green', 'purple', 'yellow', 'orange', 'green'];
  const mvOn = ctx => !!(ctx.tr && ctx.tr.move && !ctx.tr.done && ctx.s.dm && ctx.s.dm.mv);
  function mvTap(ctx, k, chip) {
    const s = ctx.s, m = s.dm.mv, V = vals(s).map(num), W = V[0], minus = /^-/.test(k || ''), c = k && k.replace('-', '');
    return ctx.act(() => {
      if (m.t === 'put') { if (chip != null) { const at = Object.keys(m.at).find(q => m.at[q] === chip); if (at) { delete m.at[at]; m.sel = chip; } else m.sel = m.sel === chip ? null : chip; return; }
        if (m.at[c] != null && m.sel == null) { m.sel = m.at[c]; delete m.at[c]; return; } if (m.sel == null) return false; m.at[c] = m.sel; m.sel = null; return; }
      if (m.t === 'join') { if (c === 'w') return m.in.length ? void m.in.pop() : false; const i = +c.slice(1); if (m.in.includes(i)) m.in.splice(m.in.indexOf(i), 1); else m.in.push(i); return; }
      if (m.t === 'cross' || m.t === 'add') { if (m.t === 'cross' ? c !== 'w' : c !== 'w' && c !== m.k) return false; const n = m.n + (minus ? -1 : 1); if (n < 0 || n > (m.t === 'add' ? W - m.K : W)) return false; m.n = n; return; }
      if (c === 'w' || m.into[c] == null) return false; const left = m.pool - sum(Object.values(m.into)); if (minus ? !m.into[c] : !left) return false;
      m.into[c] += minus ? -1 : c === m.last ? left : 1;
    });
  }

  function demo(ctx, P) { const d = demo1(ctx, P); if (!d) return d; const l = d.steps[d.steps.length - 1], tf = l.say.match(/sentence is <span class="dm-a">(true|false)</);
    if (tf && l.try && l.try.ask && !/True\|False/.test(l.try.ask)) l.try.ask += `<br>The sentence is [[True|False:${tf[1] === 'true' ? 'True' : 'False'}]].`;
    return d; }
  function demo1(ctx, P) { let d = demo0(ctx, P); if (!d && ctx.start) { try { d = more(ctx, P); } catch (e) { d = null; } }
    const c = d && d.kind === 'whole' && claimed(P.text); if (c && d.ans.length === 1) { const l = d.steps[d.steps.length - 1], y = near(c.r, d.ans[0]); l.say = l.say.replace('<span class="dm-why', ` The sentence is ${SP('a', y ? 'true' : 'false')}.<span class="dm-why`); }
    return d; }
  // "900,000 + 4,000 + 6 = 904,600. Circle True or False.": three or more parts and the total the problem says
  function claimed(t) { const m = String(t || '').replace(/(\d),(?=\d{3}(?!\d))/g, '$1').match(/(?<![\d+] ?)(\d+(?: \+ \d+){2,}) = (\d+)\. circle true/i); return m ? { ps: m[1].split(' + ').map(Number), r: +m[2] } : null; }
  function demo0(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start); if (!S0 || !Array.isArray(S0.parts)) return null;
    // "Partition numbers to 100: complete the model", 34 = ? + ?: its tens and its ones
    if (S0.parts.length === 2 && S0.parts.every(isQ) && !isQ(S0.whole) && isNum(S0.whole) && !(S0.st && (S0.st.answers || S0.st.answer))) {
      const w = num(S0.whole), u = w >= 11 && w < 100 ? 10 : 0;
      if (u && w % u && /(?:partition|break (?:it |them )?apart)|tens and ones|place value/i.test((P.text || '') + ' ' + document.title)) S0.st = { answers: [w - w % u, w % u] };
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
    else if (unk.length === 1 && ps.length === 2 && ps.includes(0) && ps.includes(W) && /tens and ones/i.test(D.text)) { plan = splitDemo(D, [0, 1]); slack = true; }      // 50 is 5 tens and 0 ones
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
  const ps0 = N => N.map((_, j) => j).slice(1);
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
    // a mixed number and one of its parts (3 1/2 is 3 and ?; 7/9 and ?; 3 2/5 is 1 and ?): the wholes and the fraction are
    // looked at on their own, and the missing part is said the way the problem writes it (1 2/5, not 7/5; 7, not 35/5)
    if (i && kn.length === 1 && L0[0].w && L0[0].n) {
      const W = L0[0], Kn = L0[kn[0]], whole = !Kn.n && Kn.w > 0 && Kn.w <= W.w, part = !Kn.w && Kn.n === W.n;
      if (whole || part) {
        const w = whole ? W.w - Kn.w : W.w, f = whole ? W.n : 0, a = [w || (f ? '' : 0), f ? fr(f) : ''].filter(v => v !== '').join(' '), ws = v => `${v} whole${v === 1 ? '' : 's'}`;
        const say2 = `${nm(0)} is ${ws(W.w)} and ${fr(W.n)}. Take away ${whole ? ws(Kn.w) : fr(W.n)}.`, lines = [{ l: `${nm(0)} =`, r: `${W.w} + ${fr(W.n)}` }, { l: `${nm(0)} − ${nm(kn[0])} =`, r: a }];
        const box = `${w ? `[[${w}]] ` : ''}${f ? `<span class="pw-fb">[[${f}]]<b>/</b>[[${'0' + d}]]</span>` : ''}`, F = v => `${Bd(v)} ${u(v)}`, WS = v => `${Bd(v)} whole${v === 1 ? '' : 's'}`;
        const why = E.end('A mixed number is wholes and a fraction. We take away the part we know.', `${WS(W.w)} and ${F(W.n)}. Take away ${whole ? WS(Kn.w) : F(W.n)}. ${[w ? WS(w) : '', f ? F(f) : ''].filter(Boolean).join(' and ')} left.`);
        return { eq: dn => `${E.g(nm(0))}${E.op('-')}${E.g(nm(kn[0]))}<span class="eq-op">=</span>${E.a(a, dn)}`, kind: 'frac', ans: [x], hint: 'Tap a circle to hide it.', steps: [
          { say: s1, try: cards([nm(0)].concat(ps0(N).map(j => j === i ? '?' : nm(j)))), run: S => { S.dm = { pan: pan(q, lines, 0) }; }, anim: play },
          { say: say2, try: { ask: `${nm(0)} is [[${W.w}]] wholes and ${fr(W.n)}.`, hint: 'Read the big number.' }, run: S => { S.dm = { pan: pan(q, lines, 1) }; }, anim: play },
          { try: { ask: `The missing part is ${box}.`, hint: `Take away ${nm(kn[0])}.` }, say: `The missing part is ${SP('a', a)}.` + why, run: S => { S.st = { answer: a }; S.rev[k] = true; S.dm = { ans: k, arrows: [['w', k]], pan: pan(q, lines, 2, a) }; }, anim: play }] };
      }
    }
    const nmF = [i ? nm(0) : '?'].concat(ps0(N).map(j => j === i ? '?' : nm(j)));
    const steps = [{ say: s1, try: cards(nmF), run: S => { S.dm = { pan: pan(q, L, 0) }; }, anim: play }, { say: s2, try: { ask: `${i ? 'Take away' : 'Add'} the parts: ${i ? N[0] + ' − ' + kn.map(j => N[j]).join(' − ') : kn.map(j => N[j]).join(' + ')} = [[${x}]] ${u(x)}.`, hint: 'Look at the top numbers.' }, run: S => { S.dm = { pan: pan(q, L, L.length - 1) }; }, anim: play },
      { try: { ask: `The ${i ? 'missing part' : 'whole'} is <span class="pw-fb">[[${x}]]<b>/</b>[[${'0' + d}]]</span>`, hint: 'Look at the parts.' }, say: `The ${i ? 'missing part' : 'whole'} is ${SP('a', A)}.` + end, run: S => { S.st = { answer: A }; S.rev[k] = true; S.dm = { ans: k, arrows: i ? [['w', k]] : kn.map(j => ['p' + (j - 1), 'w']), pan: pan(q, L, L.length, A) }; }, anim: play }];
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
    if (/(which|circle|find|what|colou?r|point|ring|(?:tick|check(?: off)?))\b[^.?!]{0,40}(?<!part[- ])\bwhole\b(?![- ]model)/i.test(t)) return 'which';
    // 952 ÷ 7 with 700 and 252, 14 × 6 with 10 and 4: the same thing is done to each part
    if (/[×÷]|\bdivided? by \d/.test(t)) return eachOf(D) ? 'eachop' : false;
    if (D.n === 2 && D.ps[0] > 0 && D.ps[1] > 0 && /\bfacts?\b|\bsubtractions?\b|\binverse\b|check with|to check\b|checks? it\b|\bso \d+ − \d+/i.test(t)) return 'facts';
    const pl2 = D.n === 2 && !D.ctr && D.ps.map(place), tens2 = pl2 && pl2.every(Boolean) && pl2[0][2] !== pl2[1][2];
    if (tens2 && /complete the part-whole|\b(?:partition|break (?:it |them )?apart)|that makes \d/i.test(t)) return 'split';
    const a = (D.P.ans || []).filter(fin), inV = a.every(x => D.V.some(y => near(x, y)));
    if (a.length && a.every(x => near(x, D.W))) return 'whole';
    if (!inV) return false;
    if (/\bways?\b|\bpairs?\b|\bsplit\b|\bbreak\b|\b(?:partition|break (?:it |them )?apart)\b|\binto (?:2|3|two|three) (?:parts|groups)|\bbonds?\b|\bparts of\b|models? that show/i.test(t) && new RegExp(`(?<![\\d.,])${F1(D.W)}(?![\\d]|[.,]\\d)`).test(t)) return 'split';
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
      { try: false, say: `Split ${SP('y', F(W))} into easier parts: ${andL(ps.map((p, i) => SP(PC[i], F(p))))}.`, run: S => { S.dm = { pan: pan(q, L, 0), arrows: ps.map((_, i) => ['w', 'p' + i]) }; }, anim: play },
      { try: lineAsk(L, 0, ps.length), say: `${E.op === '×' ? 'Multiply' : 'Divide'} each part by ${E.k}.`, run: S => { S.dm = { pan: pan(q, L, ps.length), from1: 1 }; }, anim: play },
      { try: lineAsk(L, ps.length, L.length), say: `Add the two answers. ${F(W)} ${E.op} ${E.k} = ${SP('a', F(E.R))}.`.replace('two', ps.length === 2 ? 'two' : String(ps.length)) + EQ().end(`The parts make ${F(W)}, so the answers add up too.`, `${Bd(F(W))} ${by} ${Bd(E.k)} is ${Bd(F(E.R))}.`), run: S => { S.dm = { pan: pan(q, L, L.length, F(E.R)) }; }, anim: play },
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
    let steps; const nmW = [which ? F(W) : '?'].concat(ps.map(F)), sumT = { ask: `${plain} = [[${F(W)}]]`, hint: D.ctr ? 'Count again.' : 'Add again.' };
    if (which) s1.try = cards(nmW, 'Which number is the <b>whole</b>? Put each card in a circle.'); else if (D.ctr) s1.try = false; else if (n <= 4) s1.try = cards(nmW);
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
        { try: { ask: `Put the parts together. Tap ${n === 2 ? 'both parts' : 'each part'}.`, move: true, start: mvStart({ t: 'join', in: [] }, ['w']), check: S => ps.every((p, i) => !p || S.dm.mv.in.includes(i)) || 'One part is left.' }, say: `Put the parts together. Now it is one group.`, run: S => { S.rev.w = true; S.dm = { from: { w: 'parts' }, fade: all, qnum: { w: 1 }, arrows }; }, anim: play },
        { try: sumT, say: `${how} The whole is ${SP('a', F(W))}.` + E.end(why, echo), run: S => { S.rev.w = true; S.dm = { ans: 'w', fade: all, ten, count: 'w' }; }, anim: play }];
    } else {
      const wk = which ? null : addWork(ps, F), q = `${plain} =`;
      if (wk) {
        const L = wk.L;
        steps = [Object.assign(s1, { run: S => { S.dm = { pan: pan(q, L, 0) }; }, anim: play }),
          { try: lineAsk(L, 0, L.length - 1), say: wk.how, run: S => { S.dm = { pan: pan(q, L, L.length - 1) }; }, anim: play },
          { try: lineAsk(L, L.length - 1, L.length), say: `${L[L.length - 1].l} ${F(W)}. The whole is ${SP('a', F(W))}.` + E.end(why, echo), run: S => { S.rev.w = true; S.dm = { ans: 'w', arrows, pan: pan(q, L, L.length, F(W)) }; }, anim: play }];
      } else {
        const pv = !which && placeSay(ps);
        steps = [Object.assign(s1, { run: S => { S.dm = which ? { blank } : {}; }, anim: play }),
          { try: false, say: `Put the parts together: ${pt.join(' + ')}.`, run: S => { S.dm = { nonum: { w: 1 }, expr: { w: plain }, from: { w: 'parts' }, arrows }; if (which) S.dm.qx = { w: 1 }; }, anim: play },
          { try: sumT, say: `${pv ? pv + ' ' : ''}The whole is ${SP('a', F(W))}.` + E.end(why, echo), run: S => { S.rev.w = true; S.dm = { ans: 'w' }; }, anim: play }];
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
    let steps; const nmP = [F(W)].concat(ps.map((p, j) => j === i ? '?' : F(p))), kS = kn.map(j => F(ps[j]));
    if (D.ctr) {
      const cross = { ask: `Take ${knT.join(' and ')} away. Tap the whole to cross out.`, move: true, start: mvStart({ t: 'cross', n: 0 }), check: S => S.dm.mv.n === K || (S.dm.mv.n ? `You crossed out ${S.dm.mv.n}.` : 'Tap the whole.') };
      const more1 = { ask: `Start at ${F(K)}. Tap the empty part until the whole is full.`, move: true, start: mvStart({ t: 'add', k, K, n: 0 }), check: S => S.dm.mv.n === x || (S.dm.mv.n ? `${F(K)} and ${S.dm.mv.n} make ${F(K + S.dm.mv.n)}.` : 'Tap the empty part.') };
      steps = [{ try: false, say: s1, run: S => { S.dm = { wn: 1 }; }, anim: play },
        { try: countOn ? more1 : K ? cross : false, say: x === 0 ? `Take the part away. There are no counters left.` : countOn ? `Start at ${F(K)}. Count on to ${F(W)}: ${onList(K, W)}.` : `Take ${kn.length === 1 ? 'the part' : 'the parts'} we know away: ${F(W)} − ${knT.join(' − ')}. What is left?`,
          run: S => { S.dm = countOn ? { wfade: kn, count: 'w', cfrom: i } : { wfade: kn, wcross: 1 }; }, anim: play },
        { try: { ask: plus ? `How many ${countOn ? 'more' : 'are left'}? ${kn.length > 1 || kn[0] < i ? `${kS.join(' + ')} + [[${F(x)}]]` : `[[${F(x)}]] + ${kS[0]}`} = ${F(W)}` : `How many are left? ${F(W)} − ${kS.join(' − ')} = [[${F(x)}]]`, hint: 'Count again.' }, say: (x === 0 ? '' : countOn ? `We counted ${F(x)} more. ` : `Move what is left. Count: ${F(x)}. `) + last, run: end({ from: { [k]: 'w' }, wfade: kn, wcross: countOn ? 0 : 1, arrows: [['w', k]], count: k }), anim: play }];
    } else {
      const pre = kn.length > 1 ? addWork(kn.map(j => ps[j]).concat(0), F) || { L: [{ l: `${kn.map(j => F(ps[j])).join(' + ')} =`, r: F(K) }] } : null;
      const wk = subWork(W, K, F), q = `${F(W)} − ${kn.map(j => F(ps[j])).join(' − ')} =`, L = pre ? pre.L.concat({ l: `${F(W)} − ${F(K)} =`, r: F(x) }) : wk && wk.L;
      if (L) {
        const say2 = pre ? `Add the parts we know. They make ${F(K)}.` : wk.one ? `Think of ${wk.one}. Take the part away.` : wk.D.length === 2 ? `Take ${F(K)} away in 2 steps: first ${F(wk.D[0])}, then ${F(wk.D[1])}.` : `Take ${F(K)} away in steps: ${wk.D.map(F).join(', ')}.`;
        const m = L.length - 1;
        steps = [{ try: ps.length <= 4 ? cards(nmP) : false, say: s1, run: S => { S.dm = { pan: pan(q, L, 0) }; }, anim: play },
          { try: lineAsk(L, 0, m), say: say2, run: S => { S.dm = { pan: pan(q, L, m) }; }, anim: play },
          { try: lineAsk(L, m, m + 1), say: `${wk && wk.one && !pre ? '' : `${L[m].l} ${F(x)}. `}` + last, run: end({ arrows: [['w', k]], pan: pan(q, L, m + 1, F(x)) }), anim: play }];
      } else {
        steps = [{ try: cards(nmP), say: s1, run: S => { S.dm = {}; }, anim: play },
          { try: false, say: K === 0 ? 'Take the part away. 0 takes nothing.' : `Take the part away: ${F(W)} − ${knT[0]}.`, run: S => { S.dm = { expr: { [k]: `${F(W)} − ${F(K)}` }, arrows: [['w', k]] }; }, anim: play },
          { try: { ask: `${F(W)} − ${F(K)} = [[${F(x)}]]`, hint: 'Work it out again.' }, say: `${F(W)} − ${F(K)} = ${F(x)}. ` + last, run: end({}), anim: play }];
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
      const lead = un.slice(0, -1), lst = un[un.length - 1], pool = sum(un.map(j => ps[j])), put = lead.filter(j => ps[j]).map(j => `Put ${SP(PC[j], F(ps[j]))} in the ${cw[j]} part.`).join(' ');
      const share = { ask: `${put} Tap the ${cw[lst]} part for the rest.`, move: true, start: mvStart({ t: 'share', into: Object.fromEntries(unk.map(k => [k, 0])), last: 'p' + lst, pool }, unk),
        check: S => { const t = S.dm.mv.into, b = lead.find(j => t['p' + j] !== ps[j]); return b != null ? `${t['p' + b]} ${t['p' + b] === 1 ? 'is' : 'are'} in the ${cw[b]} part.` : sum(Object.values(t)) === pool || 'Some counters are left.'; } };
      const cntT = { ask: `Count. ${F(W)} = ${ps.map((p, j) => j === lst || (un.includes(j) && !ten && un.length === 2 && kn.length) ? `[[${F(p)}]]` : F(p)).join(' + ')}`, hint: `Count the ${cw[lst]} ones.` };
      steps = [{ try: false, say: s1, run: S => { S.dm = { wn: 1, blank }; }, anim: play },
        { try: share, say: ten ? 'Put 10 in one part. The rest go in the other part.' : `Move the counters. Every counter goes to a part.`, run: S => { rev(S); S.dm = { from, wfade: ps.map((_, j) => j), arrows, qnum: Object.fromEntries(unk.map(k => [k, 1])) }; }, anim: play },
        { try: cntT, say: `Count each part. ${parts}` + end, run: S => { rev(S); S.dm = { ans: unk, wfade: ps.map((_, j) => j), count: unk }; }, anim: play }];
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
      const PD = 'millions,hundred thousands,ten thousands,thousands,hundreds,tens,ones,tenths,hundredths,thousandths'.split(',');
      const digs = pv && un.length <= 5 ? { ask: `${F(W)} has ${andL(un.map((j, q) => `[[${'0'.repeat(q)}${pl[j][0]}]] ${pl[j][0] === 1 && !PD.includes(pl[j][1]) ? pl[j][1] : one(pl[j][0], pl[j][1]).replace(/^\d+ /, '')}`))}.`, hint: 'Look at each digit.' } : lineAsk(L, 0, half ? L.length : 1);
      const vA = un.length <= 6 ? { ask: `${F(W)} = ${ps.map((p, j) => un.includes(j) ? `[[${'0'.repeat(ps.slice(0, j).filter(z => z === p).length)}${F(p)}]]` : F(p)).join(' + ')}`, hint: pv ? 'Look at each digit.' : 'The parts make the whole.' } : null;
      steps = [{ try: false, say: s1, run: S => { S.dm = { pan: Object.assign(pan(q, L, 0), { full: 1 }), blank }; }, anim: play },
        { try: digs, say: how, run: S => { S.dm = { pan: Object.assign(pan(q, L, half ? L.length : kn.length ? 1 : L.length), { full: 1, noR: half || !kn.length }), blank }; }, anim: play },
        { try: vA, say: parts + end, run: S => { rev(S); S.dm = { ans: unk, arrows, pan: Object.assign(pan(qd, L, L.length, 1), { full: 1 }) }; }, anim: play }];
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
    const steps = [], nmA = [W, a, b].map((v, j) => unk.includes(KEYS(S0)[j]) ? '?' : F(v)), put = cards(nmA, mul ? 'Put each card in its circle. The <b>total</b> is at the top.' : null, mul ? 'total' : null);
    const [o1, o2] = mul ? ['×', '÷'] : ['+', '−'], fx = (l, m) => { const q = {}; return { ask: l.map(z => z.replace(/\[(.*?)\]/g, (_, v) => { q[v] = (q[v] || 0) + 1; return `[[${'0'.repeat(q[v] - 1)}${v}]]`; })).join('<br>'), hint: 'Look at the numbers again.' }; };
    if (unk.length) {
      const k = unk[0], x = k === 'w' ? W : k === 'p0' ? a : b, o = k === 'p0' ? b : a, nm = k === 'w' ? (mul ? 'total' : 'whole') : mul ? 'other factor' : 'other part';
      steps.push({ try: put, say: k === 'w' ? `The ${mul ? 'factors' : 'parts'} are ${SP('o', F(a))} and ${SP('g', F(b))}. Find the ${nm}.` : `The ${mul ? 'total' : 'whole'} is ${SP('y', F(W))}. One ${mul ? 'factor' : 'part'} is ${SP(k === 'p0' ? 'g' : 'o', F(o))}. Find the ${nm}.`, run: S => { S.dm = { hot: null }; }, anim: play });
      steps.push({ try: { ask: `Find the missing number. ${k === 'w' ? `${F(a)} ${o1} ${F(b)}` : `${F(W)} ${o2} ${F(o)}`} = [[${F(x)}]]`, hint: 'Work it out again.' }, say: `${k === 'w' ? (mul ? 'Multiply' : 'Join the parts') : mul ? 'Use the inverse. Divide' : 'Use the inverse. Take the part away'}: ${k === 'w' ? `${F(a)} ${mul ? '×' : '+'} ${F(b)}` : `${F(W)} ${mul ? '÷' : '−'} ${F(o)}`} = <b>${F(x)}</b>.`, run: S => { S.rev[k] = true; S.dm = { arrows: k === 'w' ? [['p0', 'w'], ['p1', 'w']] : [['w', k]] }; }, anim: play });
      steps.push({ try: fx([`${F(b)} ${o1} [${F(a)}] = [${F(W)}]`, `${F(W)} ${o2} ${F(a)} = [${F(b)}]`]), say: `Now write the ${k1} fact${A.length > 1 ? 's' : ''}. Then the ${k2} fact${B.length > 1 ? 's' : ''}.` + E.end(`${mul ? 'Dividing undoes multiplying' : 'Taking away undoes adding'}.`, `Same three numbers. ${mul ? 'Multiply and divide' : 'Add and take away'}.`), run: S => { on(idx)(S); S.dm = { hot: idx, fnew: idx }; }, anim: play });
    } else {
      steps.push({ try: put, say: names, run: S => { S.dm = {}; }, anim: play });
      steps.push({ try: fx([`${F(a)} ${o1} [${F(b)}] = ${F(W)}`].concat(same ? [] : [`${F(b)} ${o1} [${F(a)}] = ${F(W)}`])), say: (mul ? 'Multiply the factors.' : 'Add the parts.') + (same ? ` They are the same, so there is no swap.` : ` Swap them. The ${mul ? 'total' : 'whole'} stays the same.`), run: S => { on(A)(S); S.dm = { fnew: A, arrows: mul ? null : [['p0', 'w'], ['p1', 'w']] }; }, anim: play });
      steps.push({ try: fx([`${F(W)} ${o2} ${F(a)} = [${F(b)}]`].concat(same ? [] : [`${F(W)} ${o2} [${F(b)}] = ${F(a)}`])), say: (mul ? 'Now divide. Start with the total.' : 'Now subtract. Start with the whole.') + ` That makes ${FS.length} facts.` + E.end(`${mul ? 'Dividing undoes multiplying' : 'Taking away undoes adding'}.`, `Same three numbers. ${mul ? 'Multiply and divide' : 'Add and take away'}.`), run: S => { on(idx)(S); S.dm = { fnew: B, arrows: mul ? null : [['w', 'p0'], ['w', 'p1']] }; }, anim: play });
    }
    const eq = d => `<span class="eq-w">Facts:</span>${[['p0', a], ['p1', b], ['w', W]].map(([k, v]) => unk.includes(k) ? E.a(F(v), d) : E.g(F(v))).join('')}`;
    return { eq, steps, kind: mul ? 'facts-mul' : unk.length ? 'facts-miss' : 'facts', ans: unk.length ? [unk[0] === 'w' ? W : unk[0] === 'p0' ? a : b] : V, hidden: true };
  }

  /* ---- the kinds the plans above leave: numbers in words, Roman numerals, a sum done part by part, a list of number
     sentences, comparing calculations, mixed numbers. All use the box of working (dm.pan) beside the model. */
  const ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(' '), TENS = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split(' ');
  const w3 = n => { const h = Math.floor(n / 100), r = n % 100, a = h ? [ONES[h] + ' hundred'] : []; if (r) a.push(r < 20 ? ONES[r] : TENS[Math.floor(r / 10)] + (r % 10 ? '-' + ONES[r % 10] : '')); return a.join(' '); };
  const words = n => { if (n === 0) return 'zero'; const m = Math.floor(n / 1e6), k = Math.floor(n / 1000) % 1000, o = n % 1000, a = []; if (m) a.push(w3(m) + ' million'); if (k) a.push(w3(k) + ' thousand'); if (o) a.push(w3(o)); return a.join(', '); };
  const roman = n => [[1000, 'M'], [900, 'CM'], [500, 'D'], [400, 'CD'], [100, 'C'], [90, 'XC'], [50, 'L'], [40, 'XL'], [10, 'X'], [9, 'IX'], [5, 'V'], [4, 'IV'], [1, 'I']].reduce((a, [v, t]) => { while (n >= v) { a += t; n -= v; } return a; }, '');
  const flat = t => String(t).toLowerCase().replace(/\band\b/g, ' ').replace(/[^a-z]+/g, ' ').trim();
  // steps from lines of working. o: { q, done, L, fs, s: [the words of each step], n: [lines shown at each step], eq, ans, kind, arr }
  function panPlan(D, o) {
    const E = EQ(), k = o.s.length, unk = KEYS(D.S0).filter(x => x === 'w' ? isQ(D.S0.whole) : isQ(D.S0.parts[+x.slice(1)]));
    return { eq: o.eq, kind: o.kind, ans: o.ans || [], hint: 'Tap a circle to change its number or hide it.', hidden: o.hidden, steps: o.s.map((say, i) => ({ try: panTry(o, i, k), say: say + (i === k - 1 ? E.end(o.why, o.echo) : ''), anim: play,
      run: S => { if (o.all || i === k - 1) unk.forEach(x => { S.rev[x] = true; }); if (o.set) o.set(S, i); S.dm = { pan: Object.assign(pan(o.q, o.L, o.n[i], i === k - 1 ? o.done || ' ' : ''), { full: o.done ? 0 : 1, fs: o.fs || 0, dz: o.done || '' }), arrows: i === 0 && o.arr ? D.ps.map((_, j) => ['w', 'p' + j]) : null }; if (o.blank) S.dm.blank = o.blank(i); } })) };
  }
  // a step of a pan plan: read it when it only names the numbers; its new lines of working as boxes; else the words' own box
  function panTry(o, i, k) {
    const a = i ? o.n[i - 1] : 0, b = o.n[i]; if (!i && !b) return false; const as = [...o.s[i].matchAll(/dm-a">([^<]*)</g)].map(x => x[1]), N = o.L.slice(a, b).filter(x => !x.k), q = N.length ? lineAsk(N, 0, N.length) : null;
    return q && (i < k - 1 || as.every(x => N.some(z => z.r === x))) ? q : null;
  }
  // 564 + 478 and 563 + 479: how the numbers changed, so how the answer changed (no need to work it out)
  function change(op, a, b, c, d, F) {
    const x = r6(c - a), y = r6(d - b), t = op === '+' ? r6(x + y) : r6(x - y), wd = v => `${F(Math.abs(v))} ${v > 0 ? 'more' : 'less'}`;
    return { t, x, y, how: !x && !y ? 'nothing changed' : [x ? `${F(c)} is ${wd(x)} than ${F(a)}` : '', y ? `${F(d)} is ${wd(y)} than ${F(b)}` : ''].filter(Boolean).join(', '), net: t ? wd(t) : 'the same' };
  }
  function calcOf(s) { const m = String(s).replace(/(\d),(?=\d{3})/g, '$1').replace(/[−–]/g, '-').match(/^\s*(\d+(?:\.\d+)?)\s*([-+])\s*(\d+(?:\.\d+)?)\s*$/); return m ? { a: +m[1], op: m[2], b: +m[3] } : null; }
  function more(ctx, P) {
    const S0 = JSON.parse(ctx.start), el = TK.probEl && TK.probEl(); if (!el || !TK.FracShow || !Array.isArray(S0.parts) || S0.facts) return null;
    const Q = TK.FracShow.read(el), q = Q.q.replace(/★+/g, ' ').replace(/\s+/g, ' ').trim(), A = (Q.A || '').trim(), F = v => fmtU(v, ''), E = EQ(), un = q.replace(/(\d),(?=\d{3})/g, '$1'), Au = A.replace(/(\d),(?=\d{3})/g, '$1'), eqs = '<span class="eq-op">=</span>'; let m;
    let raw = [S0.whole].concat(S0.parts); { const an = (S0.st || {}).answers, qs = raw.filter(isQ).length; if (qs && Array.isArray(an) && an.length === qs && an.some(v => /\d\/\d/.test(v))) { let i = 0; raw = raw.map(v => isQ(v) ? an[i++] : v); } }
    if (raw.some(v => typeof v === 'string' && /\d\/\d/.test(v))) { const p = mixMore(S0, raw, q, A), H = t => String(t).replace(/(?<![\w/])(\d+)\/(\d+)(?![\w/])/g, (_, a, b) => TK.util.fracHTML(a, b)); if (p) { p.steps.forEach(x => { x.say = H(x.say); }); const e = p.eq; p.eq = d => H(e(d)); } return p; }
    const V0 = vals(S0).map(num);
    // a whole and parts that are all unknown: the sentence in the problem gives them ("[2] + [4] = 6")
    if (S0.parts.every(isQ) && fin(num(S0.whole)) && !V0.every(fin) && (m = un.match(/\[(\d+)\] \+ \[(\d+)\] = (\d+)/)) && +m[3] === num(S0.whole)) S0.st = { answers: [+m[1], +m[2]] };
    const V = vals(S0).map(num); if (!V.every(x => fin(x) && x >= 0)) return null; const W = V[0], ps = V.slice(1), n = ps.length; if (!near(sum(ps), W)) return null;
    const D = { S0, V, W, ps, F, P, n, ctr: S0.ctr !== false && V.every(x => Number.isInteger(x) && x <= SMALL), text: P.text || '' }, int = V.every(Number.isInteger), txW = new RegExp(`(?<![\\d.])${W}(?![\\d]|\\.\\d)`), tail = (p, t) => { const l = p.steps[p.steps.length - 1]; l.say = l.say.replace('<span class="dm-why', ` ${t}<span class="dm-why`); return p; };

    /* a number in words */
    const says = (m = un.match(/(\d{4,7}) is ([a-z ,-]+)[.”"]/i)), dig = un.match(/write in digits: ([a-z ,-]+)\./i), why = /explain (?:why|how)/i.test(q) && /says|comma/i.test(q);
    if (int && W > 20 && W < 1e7 && (/\bin words\b/i.test(q) || says || dig || why) && ps.every(p => p > 0) && (dig || txW.test(un))) {
      const wd = words(W); if (/in words/i.test(q) && A && !flat(A).startsWith(flat(wd))) return null; if (dig && flat(dig[1]) !== flat(wd)) return null;
      const big = W >= 1000; if (big && ps.some((p, i) => (p >= 1000 ? p % 1000 : 0) || (i < n - 1 && p < 1000))) return null;
      const nm = p => p >= 1e6 ? 'millions' : p >= 1000 ? 'thousands' : 'ones', L = []; const cut = [0]; ps.forEach((p, i) => { if (dig) L.push({ l: i ? '+' : '', r: F(p), k: 1 }); else if (!big) L.push({ l: `${F(p)}:`, r: words(p), k: 1 }); else { const t = words(p) + (i < n - 1 ? ',' : ''), h = t.match(/^(.* hundred) (.+)$/); (h ? [h[1], h[2]] : [t]).forEach(x => L.push({ l: '', r: x })); } cut.push(L.length); });
      if (!big) L.push({ l: 'Together:', r: wd }); if (dig) L.push({ l: '=', r: F(W) }); const fs = 0, half = /half a million/i.test(q), yes = says && flat(says[2]) === flat(wd); if (says && A && !new RegExp('^' + (yes ? 'true' : 'false'), 'i').test(A)) return null;
      const last = says ? `The words say it part by part. The sentence is ${SP('a', yes ? 'true' : 'false')}.` : dig ? `Put the parts together: ${SP('a', F(W))}.${half ? ` Half of 1,000,000 is ${SP('a', '500,000')}.` : ''}` : why ? `The 3 digits between the commas are one part: ${SP('a', `${F(Math.floor(W / 1000) % 1000)} thousand`)}.` : big ? `Read all the parts in order. Put a comma after each part${n > 2 ? '' : ' but the last'}.`.replace(' after each part', n > 2 ? ' between the parts' : ' between the parts').replace(' but the last', '') : `Join the words with a hyphen: ${SP('a', wd)}.`;
      const s = [dig ? `Read the words. The commas show ${n} parts.` : big ? `Look at the commas. Split ${SP('y', F(W))} into ${andL(ps.map(nm))}.` : `Split ${SP('y', F(W))} into tens and ones.`].concat(ps.map((p, i) => dig ? `${i ? 'Then' : 'First'} ${SP(PC[i], words(p))}: write <b>${F(p)}</b>.` : big ? `${i ? 'Then' : 'First'} the ${nm(p)}: ${SP(PC[i], F(p))}. Read ${F(p >= 1e6 ? p / 1e6 : p >= 1000 ? p / 1000 : p)}${p >= 1000 ? `, then say “${p >= 1e6 ? 'million' : 'thousand'}”` : ''}.` : `${i ? 'Then' : 'First'} say the ${i ? 'ones' : 'tens'}: ${SP(PC[i], F(p))} is <b>${words(p)}</b>.`));
      if (n > 2 || !big || dig) s.push(last); else s[s.length - 1] += ' ' + last;
      const nl = cut; if (s.length > nl.length) nl.push(L.length);
      return panPlan(D, { q: dig ? 'In digits' : F(W), L, fs, s, n: nl, kind: 'words', ans: [W], hidden: false, all: 1, arr: dig ? 0 : 1, blank: dig ? i => (i > n ? {} : Object.fromEntries([['w', 1]].concat(ps.map((_, j) => ['p' + j, 1]).slice(i)))) : null, why: big ? 'Each comma ends a part. Read 3 digits, then say its name.' : 'A number in words says the tens, then the ones.', echo: big ? `${ps.map(p => Bd(nm(p))).join(', then ')}.` : `${Bd(words(ps[0]))}, then ${Bd(words(ps[1]))}.`,
        eq: d => dig ? `<span class="eq-op">In digits:</span>${E.a(F(W), d)}` : says ? `${E.g(F(W))}<span class="eq-op">in words:</span>${E.a(yes ? 'true' : 'false', d)}` : big ? `${E.g(F(W))}<span class="eq-op">in words${d ? ' ✓' : ''}</span>` : `${E.g(F(W))}${eqs}${E.a(wd, d)}` });
    }
    if (/half a million/i.test(q) && W === 3500000 && /3500000/.test(Au + un)) { const L = [{ l: '1 million =', r: '1,000,000' }, { l: 'half =', r: '500,000' }, { l: '3 million =', r: '3,000,000' }, { l: '3 and a half =', r: '3,500,000' }];
      return panPlan(D, { q: 'half a million', L, fs: 40, s: ['1 million is 1,000,000: a 1 and 6 zeros.', `Half of 1,000,000 is ${SP('a', '500,000')}.`, `Three and a half million is 3,000,000 and 500,000: ${SP('a', '3,500,000')}.`], n: [1, 2, 4], kind: 'half-million', ans: [W], why: '5 hundred thousands and 5 hundred thousands make 1 million.', echo: `Half a million is ${Bd('500,000')}.`, eq: d => `<span class="eq-op">half a million =</span>${E.a('500,000', d)}` }); }
    /* Roman numerals, place by place */
    if (/roman numeral/i.test(q + ' ' + document.title) && int && W > 10 && W < 4000 && txW.test(un) && ps.every(p => place(p)) && !/\[\d+\] \+/.test(un)) {
      const R = roman(W), tf = un.match(/[“"]([IVXLCDM]+) = (\d+)/), ch = /\{/.test(q); if (A && !new RegExp(`(^|[^A-Z])${R}([^A-Z]|$)`).test(A)) return null; const yes = tf && tf[1] === R, L = ps.map(p => ({ l: `${F(p)} =`, r: roman(p) })).concat({ l: 'Together:', r: R });
      const hard = ps.find(p => /^[49]/.test(String(p))), H9 = hard && `${F(hard)} is ${F(hard / +String(hard)[0])} before ${F(hard / +String(hard)[0] * (+String(hard)[0] + 1))}, so write ${roman(hard)}.`;
      return panPlan(D, { q: `${F(W)} =`, done: R, L, s: [`Split ${SP('y', F(W))} into its places: ${andL(ps.map((p, i) => SP(PC[i], F(p))))}.`, `Write each part in Roman numerals. ${H9 || 'Start with the biggest.'}`, `Put them in order, biggest first: ${SP('a', R)}.${tf ? ` ${tf[1]} = ${tf[2]} is ${SP('a', yes ? 'true' : 'false')}.` : ''}`], n: [0, n, n + 1], kind: 'roman', ans: [W], arr: 1, why: 'Roman numerals are written place by place, just like our numbers.', echo: `${Bd(F(W))} is ${ps.map(p => Bd(roman(p))).join(', ')}.`, eq: d => `${E.g(F(W))}${eqs}${E.a(R, d)}` });
    }
    /* W ÷ k, part by part, also with a remainder */
    { let k = 0; const ds = [...un.matchAll(/(\d+) ÷ (\d+)(?: = (\d+))?/g)].find(x => +x[1] === W); if (ds) k = +ds[2]; else if (txW.test(un) && /equal(?:ly)?/i.test(q)) { const a = un.match(/into (\d+) equal|(?:shared|share) \w+ (?:by|between|among) (\d+)/i), b = un.match(/and (?:his|her|their) (\d+) (?:friends|brothers|sisters|cousins)/i); k = a ? +(a[1] || a[2]) : b ? +b[1] + 1 : 0; }
      if (k > 1 && k < 13 && int && n >= 2 && ps.every(p => p > 0) && ps.slice(0, -1).every(p => p % k === 0)) {
        const lp = ps[n - 1], rem = lp % k, qs = ps.map(p => Math.floor(p / k)), R = Math.floor(W / k), RT = F(R) + (rem ? ` r ${rem}` : ''), tf = ds && ds[3] != null && /true/i.test(q), box = (un.match(/\[(\d+)\]/g) || []).map(x => +x.slice(1, -1)); if (sum(qs) !== R || (rem && !/remainder| r /i.test(q + A)) || (!tf && !(new RegExp(`(?<!\\d)${R}(?!\\d)`).test(Au) || box.includes(R)))) return null;
        const L = ps.map((p, i) => ({ l: `${F(p)} ÷ ${k} =`, r: F(qs[i]) + (i === n - 1 && rem ? ` r ${rem}` : '') })).concat({ l: `${qs.map(F).join(' + ')} =`, r: RT }), many = tf && (un.match(/÷/g) || []).length > 1;
        return panPlan(D, { q: `${F(W)} ÷ ${k} =`, done: RT, L, s: [`Split ${SP('y', F(W))} into ${andL(ps.map((p, i) => SP(PC[i], F(p))))}.`, `Divide each part by ${k}.${rem ? ` ${lp} ÷ ${k} is ${qs[n - 1]}, and ${rem} ${rem === 1 ? 'is' : 'are'} left.` : ''}`, `Add the answers. ${F(W)} ÷ ${k} = ${SP('a', RT)}.${tf ? ` “${F(W)} ÷ ${k} = ${F(+ds[3])}” is ${SP('a', +ds[3] === R && !rem ? 'true' : 'false')}.${many ? ' Check the others the same way.' : ''}` : ''}`], n: [0, n, n + 1], kind: 'divide-parts', ans: [R], arr: 1, why: `The parts make ${F(W)}, so their answers add up too.`, echo: `${Bd(F(W))} divided by ${Bd(k)} is ${Bd(RT.replace('r', 'remainder'))}.`, eq: d => `${E.g(F(W))}${E.op('÷')}${E.g(k)}${eqs}${E.a(RT, d)}` });
      } }
    /* two calculations: what changed? */
    { const near2 = un.replace(/[−–]/g, '-'), base = (x => x && ((x.op === '+' && ps.some(p => near(p, x.a)) && ps.some(p => near(p, x.b))) || (x.op === '-' && near(x.a, W) && ps.some(p => near(p, x.b)))) ? x : null);
      const say2 = near2.match(/(\d+ [-+] \d+) = (\d+ [-+] \d+)/), than = near2.match(/(greater|less|smaller|bigger) than (\d+ [-+] \d+)/i), use = near2.match(/(\d+ [-+] \d+) = (\d+)[^;]*use it[^;]*?find (\d+ [-+] \d+)/i), T = x => `${F(x.a)} ${x.op === '-' ? '−' : '+'} ${F(x.b)}`;
      if (say2 && /true/i.test(q)) { const x = base(calcOf(say2[1])), y = calcOf(say2[2]); if (x && y && x.op === y.op) { const c = change(x.op, x.a, x.b, y.a, y.b, F), yes = !c.t; if (A && !new RegExp('^' + yes, 'i').test(A)) return null; const L = [c.x ? { l: `${F(x.a)} → ${F(y.a)}:`, r: `${F(Math.abs(c.x))} ${c.x > 0 ? 'more' : 'less'}`, k: 1 } : null, c.y ? { l: `${F(x.b)} → ${F(y.b)}:`, r: `${F(Math.abs(c.y))} ${c.y > 0 ? 'more' : 'less'}`, k: 1 } : null, { l: 'The answer:', r: c.net }].filter(Boolean); if (L.length < 2) return null;
        return panPlan(D, { q: T(x), done: '', L, s: [`Look at the first calculation: ${SP('o', F(x.a))} ${x.op === '-' ? '−' : '+'} ${SP('g', F(x.b))}. Do not work it out.`, `What changed? ${cap(c.how)}.`, `${yes ? `${F(Math.abs(c.x))} more and ${F(Math.abs(c.y))} less: the total does not change.` : `The answer is ${c.net}.`} The sentence is ${SP('a', yes ? 'true' : 'false')}.`], n: [0, L.length - 1, L.length], kind: 'compare-calc', ans: [], all: 0, set: S => { S.rev = {}; }, why: yes ? 'What one part gets, the other part loses.' : 'The numbers changed, so the answer changed.', echo: yes ? `One ${Bd('more')}, one ${Bd('less')}: the same total.` : `The answer is ${Bd(c.net)}.`, eq: d => `${E.g(T(x))}${eqs}${E.g(T(y))}${E.a(yes ? 'true' : 'false', d)}` }); } }
      if (than) { const x = base(calcOf(than[2])), up = /greater|bigger/i.test(than[1]), O2 = [...near2.matchAll(/\{([^}]*)\}/g)].map(z => calcOf(z[1])); if (x && O2.length > 1 && O2.length < 6 && O2.every(y => y && y.op === x.op)) { const C = O2.map(y => change(x.op, x.a, x.b, y.a, y.b, F)), hit = O2.filter((y, i) => up ? C[i].t > 0 : C[i].t < 0); if (!hit.length || (A && !hit.every(y => A.replace(/[−–]/g, '-').includes(T(y).replace('−', '-'))))) return null; const L = O2.map((y, i) => ({ l: `${T(y)}:`, r: C[i].net })), i0 = 0;
        return panPlan(D, { q: T(x), L, fs: 40, s: [`Look at ${SP('o', F(x.a))} ${x.op === '-' ? '−' : '+'} ${SP('g', F(x.b))}. Do not work it out.`, `What changed in the first one? ${cap(C[i0].how)}. The answer is ${C[i0].net}.`, `Do the same with each one. ${up ? 'Greater' : 'Less'}: ${hit.map(y => SP('a', T(y))).join(' and ')}.`], n: [0, 1, L.length], kind: 'compare-calc', ans: [], set: S => { S.rev = {}; }, why: x.op === '+' ? 'More in a part makes more in all. Less in a part makes less.' : 'Take away less and more is left. Take away more and less is left.', echo: x.op === '+' ? `A bigger ${Bd('part')} makes a bigger ${Bd('total')}.` : `Take away ${Bd('less')}: ${Bd('more')} is left.`, eq: d => `${d ? E.a(hit.length === 1 ? T(hit[0]) : hit.length + ' answers', d) : E.a('', false)}${E.op(up ? '>' : '<')}${E.g(T(x))}` }); } }
      if (use) { const x = base(calcOf(use[1])), y = calcOf(use[3]); if (x && y && x.op === y.op) { const c = change(x.op, x.a, x.b, y.a, y.b, F), r = +use[2], R = r6(r + c.t); if (!c.t || (Au && !Au.includes(String(R)))) return null; const L = [{ l: `${F(c.x ? x.a : x.b)} → ${F(c.x ? y.a : y.b)}:`, r: `${F(Math.abs(c.x || c.y))} ${(c.x || c.y) > 0 ? 'more' : 'less'}` }, { l: `${F(r)} ${c.t > 0 ? '+' : '−'} ${F(Math.abs(c.t))} =`, r: F(R) }];
        return panPlan(D, { q: `${T(y)} =`, done: F(R), L, all: 1, s: [`We know ${T(x)} = ${SP('y', F(r))}.`, `What changed? ${cap(c.how)}.`, `So the answer is ${c.net}: ${SP('a', F(R))}.`], n: [0, 1, 2], kind: 'use-fact', ans: [R], why: 'Only one number changed, so the answer changes by the same amount.', echo: `${Bd(F(Math.abs(c.t)))} ${c.t > 0 ? 'more' : 'less'} gives ${Bd(F(R))}.`, eq: d => `${E.g(T(y))}${eqs}${E.a(F(R), d)}` }); } } }
    /* a check by subtraction */
    if (n === 2 && (m = un.replace(/[−–]/g, '-').match(/check .*subtract.*?(\d+) - (\d+) =/i)) && +m[1] === W && ps.includes(+m[2])) { const i = ps.indexOf(+m[2]) ? 0 : 1; if (Au && !new RegExp(`(?<!\\d)${ps[i]}(?!\\d)`).test(Au)) return null; const p = partDemo(D, i); if (!p) return null; p.steps.forEach(x => { const f = x.run; x.run = S => { S.rev.w = true; f(S); }; }); return tail(p, 'It is the same number, so the addition is correct.'); }
    /* circle (or color) the bonds to 6: add each pair */
    if ((m = un.match(/(?:circle|colou?r) (?:all )?the bonds to (\d+)/i)) && +m[1] === W && W <= 20) { const O = Q.pic.map(t => String(t).trim().match(/^(\d+) \+ (\d+)$/)).filter(Boolean).map(x => [+x[1], +x[2]]), hit = O.filter(x => x[0] + x[1] === W), t = x => `${x[0]} + ${x[1]}`; if (O.length > 1 && O.length < 7 && hit.length && O.every(x => !A || new RegExp(`(?<!\\d)${x[0]} \\+ ${x[1]}(?!\\d)`).test(A) === hit.includes(x))) { const h = Math.ceil(O.length / 2);
      return panPlan(D, { q: `Bonds to ${W}`, L: O.map(x => ({ l: `${t(x)} =`, r: String(x[0] + x[1]), k: x[0] + x[1] === W ? 0 : 1 })), fs: 42, s: [`A bond to ${W} is 2 parts that make ${SP('y', W)}. Add each pair.`, `Add: ${O.slice(0, h).map(x => `${t(x)} = <b>${x[0] + x[1]}</b>`).join(', ')}.`, `Add the rest. The bonds to ${W} are ${hit.map(x => SP('a', t(x))).join(', ')}.`], n: [0, h, O.length], kind: 'bonds', ans: [], why: `The 2 parts make the whole, ${W}. The other pairs make a different number.`, echo: `${Bd(hit[0][0])} and ${Bd(hit[0][1])} make ${Bd(W)}.`, eq: d => `<span class="eq-op">Make ${W}:</span>${E.a(hit.length > 2 ? `${hit.length} bonds` : hit.map(t).join(', '), d)}` }); } }
    /* km and m: the thousands are kilometers */
    if (n === 2 && W > 1000 && W < 100000 && ps[0] === Math.floor(W / 1000) * 1000 && ps[1] === W % 1000 && /\bkm\b/.test(un)) { const c = ps[0] / 1000, r = ps[1], L0 = [{ l: '1 km =', r: '1,000 m' }], cv = un.match(new RegExp(`(?<!\\d)${W} m = \\[(\\d+)\\] km \\[(\\d+)\\] m`)), ot = un.match(/(\d+) km (\d+) m = \[(\d+)\] m/), gr = un.match(/which is greater\? .*\{(?:a\) )?(\d+) km (\d+) m\} \{(?:b\) )?(\d+) m\}/i);
      if (cv && +cv[1] === c && +cv[2] === r) { const o2 = ot && ot[1] * 1000 + +ot[2] === +ot[3] ? ` ${ot[1]} km ${ot[2]} m = ${SP('a', F(+ot[3]) + ' m')}.` : ot ? null : ''; if (o2 != null) return panPlan(D, { q: `${F(W)} m =`, done: `${c} km ${r} m`, L: L0.concat({ l: `${F(ps[0])} m =`, r: `${c} km` }, { l: `${F(W)} m =`, r: `${c} km ${r} m` }), fs: 40, s: [`Split ${SP('y', F(W) + ' m')} into thousands and the rest: ${SP('o', F(ps[0]) + ' m')} and ${SP('g', r + ' m')}.`, `1,000 m is 1 km. So ${F(ps[0])} m is <b>${c} km</b>.`, `${F(W)} m = ${SP('a', `${c} km ${r} m`)}.${o2}`], n: [0, 2, 3], kind: 'km-m', ans: [c, r], arr: 1, why: 'Every 1,000 m make 1 km.', echo: `${Bd('1,000 m')} is ${Bd('1 km')}.`, eq: d => `${E.g(F(W) + ' m')}${eqs}${E.a(`${c} km ${r} m`, d)}` }); }
      if (gr && +gr[1] === c && +gr[2] === r && +gr[3] !== W) { const b = +gr[3], up = W > b, w = up ? `${c} km ${r} m` : `${F(b)} m`; if (!A || A.includes(up ? `${c} km` : F(b))) return panPlan(D, { q: 'Greater:', done: w, L: L0.concat({ l: `${c} km =`, r: `${F(ps[0])} m` }, { l: `${c} km ${r} m =`, r: `${F(W)} m` }), fs: 40, s: ['Change both to meters. 1 km is 1,000 m.', `${c} km is ${SP('o', F(ps[0]) + ' m')}. Add ${SP('g', r + ' m')}: <b>${F(W)} m</b>.`, `${F(W)} m is ${up ? 'more' : 'less'} than ${F(b)} m. ${SP('a', w)} is greater.`], n: [1, 3, 3], kind: 'km-m', ans: [], why: 'With the same unit, we can compare the numbers.', echo: `${Bd('Same unit')} first, then ${Bd('compare')}.`, eq: d => `<span class="eq-op">Greater:</span>${E.a(w, d)}` }); } }
    /* mm: the tens are centimeters */
    if (n === 2 && (m = un.match(/(\d+) mm = \[?(\d+)\]? cm \[?(\d+)\]? mm$/)) && +m[1] === W && ps[0] === Math.floor(W / 10) * 10 && ps[1] === W % 10) { const c = W / 10 | 0, r = W % 10, wrong = /is \w+ right/i.test(q); if (A && !new RegExp(`${c} cm ${r} mm`).test(A)) return null;
      return panPlan(D, { q: `${W} mm =`, done: `${c} cm ${r} mm`, L: [{ l: '10 mm =', r: '1 cm' }, { l: `${ps[0]} mm =`, r: `${c} cm` }, { l: `${W} mm =`, r: `${c} cm ${r} mm` }], fs: 42, s: [`Split ${SP('y', W + ' mm')} into tens and ones: ${SP('o', ps[0] + ' mm')} and ${SP('g', r + ' mm')}.`, `10 mm is 1 cm. So ${ps[0]} mm is <b>${c} cm</b>.`, `${W} mm = ${SP('a', `${c} cm ${r} mm`)}.${wrong && /^No/.test(A) ? ` ${(q.match(/^(\w+) says/) || [])[1] || 'The sentence'} is ${SP('a', 'not right')}.` : ''}`], n: [0, 2, 3], kind: 'mm-cm', ans: [c, r], arr: 1, why: 'Every 10 mm make 1 cm.', echo: `${Bd(ps[0] + ' mm')} is ${Bd(c + ' cm')}.`, eq: d => `${E.g(W + ' mm')}${eqs}${E.a(`${c} cm ${r} mm`, d)}` }); }
    /* 844 = [800] + [40] + [4] */
    if ((m = un.match(/(?<!\d)(\d+) = ((?:\[\d+\] \+ )+\[\d+\])/)) && +m[1] === W && (m[2].match(/\d+/g) || []).map(Number).join() === ps.join()) return splitDemo(D, ps.map((_, i) => i));
    if ((/color (?:in )?2 parts/i.test(q) && int && n === 2)) return splitDemo(D, [0, 1], true);
    /* "Count the beanbags outside": one of the two parts */
    if (D.ctr && n === 2 && (m = q.match(/^count the (\w+) (inside|outside)\b/i))) { const i = /inside/i.test(m[2]) ? 0 : 1, x = ps[i]; if (!new RegExp(`(?<!\\d)${x}(?!\\d)`).test(A)) return null; const o = { ['p' + (1 - i)]: 1 }, k = 'p' + i, c = PC[i];
      return { kind: 'count-part', ans: [x], hidden: false, hint: 'Drag counters into the parts. The whole counts them.', eq: d => `<span class="eq-op">${esc(cap(m[2]))}:</span>${E.a(F(x), d)}`, steps: [
        { try: false, say: `Some ${esc(m[1])} are inside. Some are outside.`, run: S => { S.dm = { blank: { w: 1 }, qnum: { p0: 1, p1: 1 } }; }, anim: play }, { try: { ask: `Look ${esc(m[2])} only. How many ${esc(m[1])}? [[${F(x)}]]`, hint: 'Point to each one. Count again.' }, say: `Look ${esc(m[2])} only. Point to each one: ${onList(0, x)}.`, run: S => { S.dm = { blank: { w: 1 }, qnum: { p0: 1, p1: 1 }, fade: o, count: k }; }, anim: play },
        { try: false, say: `There ${x === 1 ? 'is' : 'are'} ${SP('a', F(x))} ${esc(m[2])}.` + E.end('Count one part. Do not count the other part.', `${Bd(F(x))} ${esc(m[2])}.`), run: S => { S.dm = { blank: { w: 1 }, fade: o, ans: k }; }, anim: play }] }; }
    /* the other wing, the other side: a double */
    if (D.ctr && n === 2 && ps[0] === ps[1] && /draw the same/i.test(q)) { const th = (q.match(/draw the same (\w+)/i) || [])[1] || 'dots', p = wholeDemo(D, false), side = /wing/i.test(q) ? 'wing' : 'side'; if (!p || (A && !new RegExp(`(?<!\\d)${ps[0]} ${th}`).test(A))) return null; p.steps[0].say = `One ${side} has ${SP('o', F(ps[0]))} ${th}.`; p.steps[1].say = `Draw ${SP('g', F(ps[0]))} ${th} on the other ${side}. Now both ${side}s are the same.`; p.steps[1].try = { ask: `The other ${side} is the same. How many ${th} do you draw? [[${F(ps[0])}]]`, hint: `Count the ${th} on the first ${side}.` }; const r0 = p.steps[0].run; p.steps[0].run = S => { r0(S); S.dm.blank = { w: 1, p1: 1 }; S.dm.fade = { p1: 1 }; }; p.eq = d => `${E.g(F(ps[0]))}${E.op('+')}${E.a(F(ps[0]), d)}${eqs}${E.g(F(W))}`; p.ans = [ps[0]]; return tail(p, `So we draw ${SP('a', F(ps[0]))} ${th}.`); }
    /* a fact used again: 3 + 5 = 8, so 83 + 5 = 88 */
    const SM = [...un.replace(/[−–]/g, '-').matchAll(/(?<!\d)(\d+) ([-+]) (\d+) = \[(\d+)\]/g)].map(x => ({ a: +x[1], op: x[2], b: +x[3], r: +x[4] })), T2 = x => `${x.a} ${x.op === '-' ? '−' : '+'} ${x.b}`, ok2 = x => (x.op === '+' ? x.a + x.b : x.a - x.b) === x.r;
    if (/use the fact/i.test(q) && n === 2 && SM.length && SM.every(x => ok2(x) && x.op === '+' && ((x.a % 10 === ps[0] && x.b === ps[1]) || (x.a % 10 === ps[1] && x.b === ps[0])) && W < 10)) { const L = [{ l: `${ps[0]} + ${ps[1]} =`, r: String(W), k: 1 }].concat(SM.map(x => ({ l: `${T2(x)} =`, r: String(x.r) }))), x = SM[0], t = x.a - x.a % 10;
      return panPlan(D, { q: 'Use the fact', L, s: [`We know this fact: ${SP('o', ps[0])} + ${SP('g', ps[1])} = ${SP('y', W)}.`, `${x.a} is ${t} and ${x.a % 10}. Add the ones: ${x.a % 10} + ${x.b} = ${W}. So ${T2(x)} = ${Bd(x.r)}.`].concat(SM.slice(1).map(y => `The ones are the same again. ${T2(y)} = ${SP('a', y.r)}.`)), n: SM.map((_, i) => i + 1).concat(SM.length + 1), kind: 'use-fact', ans: SM.map(y => y.r), why: 'Only the ones change. The tens stay the same.', echo: `${Bd(`${ps[0]} plus ${ps[1]}`)} is ${Bd(W)}, so ${Bd(T2(x).replace('+', 'plus'))} is ${Bd(x.r)}.`, eq: d => SM.slice(0, 2).map(y => `${E.g(T2(y))}${eqs}${E.a(y.r, d)}`).join(' ') }); }
    /* 14 − 6 through a ten: 6 is 4 and 2. 47 + 6: 6 is 3 and 3 */
    if (SM.length === 1 && n === 2 && SM[0].b === W && W < 10 && ok2(SM[0])) { const x = SM[0], sg = x.op === '-' ? -1 : 1, i = ps.findIndex(p => p && (x.a + sg * p) % 10 === 0); if (i >= 0 && ps[1 - i] > 0) { const p = ps[i], r = ps[1 - i], t = x.a + sg * p, o = sg < 0 ? '−' : '+', L = [{ l: `${x.a} ${o} ${p} =`, r: String(t) }, { l: `${t} ${o} ${r} =`, r: String(x.r) }];
      return panPlan(D, { q: `${T2(x)} =`, done: String(x.r), L, s: [`Split ${SP('y', x.b)} into ${SP(PC[i], p)} and ${SP(PC[1 - i], r)}.`, `${sg < 0 ? 'Take away' : 'Add'} ${SP(PC[i], p)} first to get to ${t}.`, `Then ${sg < 0 ? 'take away' : 'add'} ${SP(PC[1 - i], r)}. ${T2(x)} = ${SP('a', x.r)}.`], n: [0, 1, 2], kind: 'bridge', ans: [x.r], arr: 1, why: `It is easy to ${sg < 0 ? 'take away from' : 'add to'} a ten.`, echo: `Stop at ${Bd(t)}. Then ${sg < 0 ? 'take away' : 'add'} ${Bd(r)}.`, eq: d => `${E.g(x.a)}${E.op(x.op)}${E.g(x.b)}${eqs}${E.a(x.r, d)}` }); } }
    /* 20 − 7: take from one of the tens */
    if (n === 2 && ps[0] === 10 && ps[1] === 10 && SM.length === 2 && SM.every(x => ok2(x) && x.op === '-' && x.a % 10 === 0 && x.b < 10)) { const [x, y] = SM, L = SM.map(z => ({ l: `${z.a} − ${z.b} =`, r: String(z.r) })), h = z => `${z.a} is ${z.a - 10} and 10. 10 − ${z.b} = ${10 - z.b}. Then ${z.a - 10} + ${10 - z.b} = ${SP('a', z.r)}.`;
      return panPlan(D, { q: 'Take from a ten', L, all: 1, s: [`20 is ${SP('o', 10)} and ${SP('g', 10)}. Take away from only one ten.`, h(x), h(y)], n: [0, 1, 2], kind: 'from-ten', ans: SM.map(z => z.r), why: 'One ten is broken. The other tens stay full.', echo: `${Bd(x.a)} take away ${Bd(x.b)} is ${Bd(x.r)}.`, eq: d => SM.map(z => `${E.g(T2(z))}${eqs}${E.a(z.r, d)}`).join(' ') }); }
    /* a list of bonds with one box each */
    { const B = [...un.matchAll(/(\[\d*\]|\d+) \+ (\[\d*\]|\d+) = (\d+)|(\d+) = (\[\d*\]|\d+) \+ (\[\d*\]|\d+)/g)].map(x => { const t = +(x[3] || x[4]), a = x[1] || x[5], b = x[2] || x[6], q1 = /\[/.test(a), q2 = /\[/.test(b); if (q1 === q2) return null; return { t, a: q1 ? t - b : +a, b: q2 ? t - a : +b, x: q1 ? t - b : t - a, q1, f: !!x[4] }; }).filter(Boolean);
      const pat = /find every pair|every way/i.test(q) && un.match(/a \+ b = (\d+)/);
      if (B.length > 1 && B.length < 6 && B.every(z => z.t === W && z.x >= 0) && W <= 20) { const key = (Au.replace(/\(.*?\)/g, '').match(/\d+/g) || []).map(Number); if (key.length && B.some((z, i) => key[i] !== z.x)) return null; const L = B.map(z => ({ l: z.q1 ? `${z.t} − ${z.b} =` : `${z.t} − ${z.a} =`, r: String(z.x) })), z = B[0], kn = z.q1 ? z.b : z.a, run = B.every((y, i) => !i || y.x === B[i - 1].x + 1);
        return panPlan(D, { q: `Make ${W}`, L, s: [`Two parts make ${SP('y', W)}. Find each missing part.`, `${kn} and what make ${W}? Count on${z.x <= 5 ? `: ${onList(kn, W)}` : ''}. That is <b>${z.x}</b> more.`, `${run ? 'One part is 1 less, so the other part is 1 more' : 'Do the same for the others'}: ${B.map(y => SP('a', y.x)).join(', ')}.`], n: [0, 1, L.length], kind: 'bonds', ans: B.map(y => y.x), all: 1, set: S => { S.whole = W; S.parts = [kn, z.x]; }, blank: i => (i ? {} : { p1: 1 }), why: `The two parts make ${W} every time.`, echo: `${Bd(kn)} and ${Bd(z.x)} make ${Bd(W)}.`, eq: d => `<span class="eq-op">Make ${W}:</span>${B.slice(0, 4).map(y => E.a(y.x, d)).join('')}` }); }
      if (pat && +pat[1] === W && W <= 6) { const L = Array.from({ length: W + 1 }, (_, i) => ({ l: `${i} + `, r: String(W - i) })); return panPlan(D, { q: `a + b = ${W}`, L, fs: 42, s: [`a and b are two parts. They make ${SP('y', W)}.`, `Start with a = 0. Then b = ${W}, because 0 + ${W} = ${W}.`, `Make a 1 more each time. b is 1 less: ${SP('a', L.map(x => x.r).join(', '))}. There are ${W + 1} pairs.`], n: [0, 1, W + 1], kind: 'pairs', ans: [], why: 'Going in order finds every pair. None is missed.', echo: `${Bd('1 more')} here, ${Bd('1 less')} there.`, eq: d => `<span class="eq-op">b =</span>${E.a(L.map(x => x.r).join(', '), d)}` }); } }
    /* a number sentence to fix */
    if (n === 2 && (m = un.match(/(\d+) = (\d+) \+ (\d+)\. fix it/i)) && D.ctr) { const p = wholeDemo(D, false); if (!p || !new RegExp(`${W} = \\d+ \\+ \\d+`).test(A)) return null; p.eq = d => `${E.a(F(W), d)}${eqs}${E.g(ps[1])}${E.op('+')}${E.g(ps[0])}`; return tail(p, `The whole stands alone: ${W} = ${ps[1]} + ${ps[0]}.`); }
    if (n === 2 && (m = un.replace(/[−–]/g, '-').match(/wrote (\d+) - (\d+) = (\d+)\. is (\w+) right/i)) && D.ctr && /^No/.test(A) && +m[1] < +m[2] && +m[2] === W) { const i = ps.indexOf(+m[1]) ? 0 : 1, p = partDemo(D, i); if (!p) return null; p.eq = d => `${E.g(W)}${E.op('-')}${E.g(ps[1 - i])}${eqs}${E.a(ps[i], d)}`; return tail(p, `${esc(m[4])} is ${SP('a', 'not right')}: start with the whole.`); }
    return null;
  }
  const cap = t => t.charAt(0).toUpperCase() + t.slice(1);
  // a mixed number and its parts: 3 1/4 = 3 + 1/4, and other ways to split it
  function mixMore(S0, raw, q, A) {
    const rd = v => { const m = String(v).trim().match(/^(?:(\d+)\s+)?(\d+)\/(\d+)$/); return m ? { w: +(m[1] || 0), n: +m[2], d: +m[3] } : /^\d+$/.test(String(v).trim()) ? { w: +v, n: 0, d: 0 } : null; }, M = rd(raw[0]); if (!M || !M.w || !M.n || raw.length !== 3) return null;
    const { w, n, d } = M, E = EQ(), t = `${w} ${n}/${d}`, tot = w * d + n, v = x => x.w * d + (x.d === d ? x.n : x.d ? NaN : 0), mx = c => { const a = Math.floor(c / d), r = c % d; return r ? (a ? a + ' ' : '') + `${r}/${d}` : String(a); }, un = k => TK.FJ.unit(d, k), wh = k => k === 1 ? '1 whole' : k + ' wholes', eqs = '<span class="eq-op">=</span>', D = { S0, ps: [0, 0] };
    const two = s => { const z = String(s).split(' + ').map(rd); return z.length === 2 && z.every(Boolean) ? z.map(v) : null; };
    const opts = [...q.matchAll(/\{([^}]*)\}/g)].map(z => z[1].trim());
    if (/circle all the ways/i.test(q) && opts.length > 1 && opts.length < 6) { const O2 = opts.map(two); if (O2.some(z => !z || z.some(x => !fin(x)))) return null; const hit = O2.map(z => z[0] + z[1] === tot); if (!opts.every((o, i) => !hit[i] || A.includes(o))) return null; const L = opts.map((o, i) => ({ l: `${o} =`, r: mx(O2[i][0] + O2[i][1]) }));
      return panPlan(D, { q: `Make ${t}`, L, fs: 42, s: [`We need parts that make ${SP('y', t)}: ${wh(w)} and ${n} ${un(n)}.`, `Add the first one: ${opts[0]}. Add the wholes, then the ${un(2)}.`, `Check each one. These make ${t}: ${opts.filter((_, i) => hit[i]).map(o => SP('a', o)).join(', ')}.`], n: [0, 1, L.length], kind: 'mix-ways', ans: [], set: S => { S.whole = t; S.parts = [w, `${n}/${d}`]; S.rev = { w: true, p0: true, p1: true }; }, why: 'A mixed number can be split in more than one way.', echo: `Different parts, the same whole: ${Bd(t)}.`, eq: dn => `${E.g(t)}${eqs}${E.a(opts.filter((_, i) => hit[i])[1] || opts[hit.indexOf(true)], dn)}` }); }
    const ways = [...A.matchAll(/(\d+\/\d+|\d+(?: \d+\/\d+)?) \+ (\d+\/\d+|\d+(?: \d+\/\d+)?)/g)].map(z => [z[1], z[2]]).filter(z => { const s = z.map(rd).map(v); return s[0] + s[1] === tot; });
    if (ways.length > 1 && /ways|who is right/i.test(q)) { const X = ways.slice(0, 3), L = X.map(z => ({ l: `${z[0]} + ${z[1]} =`, r: t })), who = /^Both/.test(A);
      return panPlan(D, { q: t, L, all: 0, s: [`Show ${SP('y', t)}: ${wh(w)} and ${n} ${un(n)}.`].concat(X.map((z, i) => `${who ? 'Check' : 'Way ' + (i + 1)}: ${SP('o', z[0])} and ${SP('g', z[1])} make ${t}.${i === X.length - 1 && who ? ` ${SP('a', 'Both')} are right.` : ''}`)), n: [0].concat(X.map((_, i) => i + 1)), kind: 'mix-ways', ans: [], set: (S, i) => { const z = X[Math.max(0, i - 1)]; S.whole = t; S.parts = i ? z.slice() : ['?', '?']; S.st = {}; S.rev = { w: true, p0: true, p1: true }; }, why: 'We only move the cut. The whole amount stays the same.', echo: `Different parts, the same whole: ${Bd(t)}.`, eq: dn => who ? `${E.g(t)}<span class="eq-op">who?</span>${E.a('both', dn)}` : `${E.g(t)}${eqs}${E.a(`${X[0][0]} + ${X[0][1]}`, dn)}` }); }
    const shown = /what mixed number/i.test(q); if (!shown && !/into a whole number and a fraction/i.test(q)) return null; if (A && !(A.includes(t) || (A.includes(String(w)) && A.includes(`${n}/${d}`)))) return null;
    const L = [{ l: `${wh(w)} =`, r: String(w) }, { l: `${n} ${un(n)} =`, r: `${n}/${d}` }];
    return panPlan(D, shown ? { q: 'Shown:', done: t, L, s: ['Two parts are shown: the full wholes and the rest.', `Count the full wholes: ${SP('o', w)}. Then count the shaded parts in the last one: ${SP('g', `${n}/${d}`)}.`, `Write the whole number, then the fraction: ${SP('a', t)}.`], n: [0, 2, 2], kind: 'mix', ans: [], why: 'A mixed number is a whole number and a fraction.', echo: `${Bd(wh(w))} and ${Bd(`${n} ${un(n)}`)}.`, set: (S, i) => { S.whole = '?'; S.parts = ['?', '?']; S.st = { answers: [t, w, `${n}/${d}`] }; S.rev = i ? { p0: true, p1: true } : {}; if (i === 2) S.rev.w = true; }, eq: dn => `<span class="eq-op">Shown =</span>${E.a(t, dn)}` }
      : { q: `${t} =`, done: `${w} + ${n}/${d}`, L, s: [`Look at ${SP('y', t)}. It has a whole number and a fraction.`, `The whole number part is ${SP('o', w)}: ${wh(w)}.`, `The fraction part is ${SP('g', `${n}/${d}`)}. So ${t} = ${SP('a', `${w} + ${n}/${d}`)}.`], n: [0, 1, 2], kind: 'mix', ans: [], all: 0, set: (S, i) => { S.whole = t; S.parts = ['?', '?']; S.st = { answers: [w, `${n}/${d}`] }; S.rev = { w: true, p0: i > 0, p1: i > 1 }; }, why: 'A mixed number is a whole number and a fraction.', echo: `${Bd(wh(w))} and ${Bd(`${n} ${un(n)}`)}.`, eq: dn => `${E.g(t)}${eqs}${E.a(w, dn)}${E.op('+')}${E.a(`${n}/${d}`, dn)}` });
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
    // a set-up that misses one of the parts of the problem's sum
    fromProb(cfg, P) { const c = claimed(P && P.text); if (!c || !Array.isArray(cfg.parts) || cfg.parts.length >= c.ps.length || c.ps.length > 6 || !cfg.parts.every(p => c.ps.includes(num(p)))) return null; const o = Object.assign({}, cfg, { whole: '?', parts: c.ps, answer: r6(sum(c.ps)) }); delete o.answers; return o; },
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
      transient(s0, '_tray', ctx.mode !== 'show' && !ctx.tr && ctrOn(s0) && s0.parts.length === 2 && !s0.facts);
      fitRoom(ctx);
      const { s, v } = ctx, G = geo(s), S = solved(s), sel = ctx.sel || {}, tz = ctx.z || 1, FS = facts(s), nf = FS.length, mv = mvOn(ctx) ? s.dm.mv : null;
      // which number is the whole: once the student has put the cards in, the whole stays on the picture
      const { fc, beside, VW, VH, FW } = G, dm = ctx.tr && s.dm && ctx.dplan && ctx.dplan.kind === 'which' ? Object.assign({}, s.dm, { blank: null, qnum: null }) : s.dm || {}, ctr = ctrOn(s), n = G.n, mul = isMul(s);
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
      const halo = (x, y, r) => `<circle class="pw-halo" cx="${x}" cy="${y}" r="${r - 8}"/>`;
      const minus = (k, x, y, r, n) => n ? `<g class="pw-minus" data-c="-${k}" role="button"><circle cx="${x + r * 0.74}" cy="${y + r * 0.74}" r="30"/><path d="M${x + r * 0.74 - 13} ${y + r * 0.74}h26"/></g>` : '';
      const mvCirc = (k, x, y, r, p) => {
        const i = k === 'w' ? -1 : +k.slice(1), qk = this.isQk(JSON.parse(ctx.start || 'null') || s, k), kc = i < 0 ? 'w' : 'p c' + (i % 4), nv = num(p.v), t = txt(s, p.v);
        if (mv.t === 'put') { const c = mv.at[k] != null ? mv.c[mv.at[k]] : null; return `<g class="pw-g" data-c="${k}"><circle class="pw-c ${c == null ? 'blank' : c === '?' ? 'q' : kc}" cx="${x}" cy="${y}" r="${r}"/>${c == null ? halo(x, y, r) : c === '?' ? W1.textSVG(x, y, '?', 52, 'qtxt') : W1.textSVG(x, y, c, W1.fitSize(c, r * 1.7, Math.min(r * 0.8, 46 * tz)), 't-ink')}</g>`; }
        const D2 = []; let hot = false, ex = '', un = qk || (mv.t === 'join' && i < 0);      // the counters: [class, faded, crossed]
        if (mv.t === 'join') { hot = i >= 0 && !mv.in.includes(i) && nv > 0; for (let j = 0; j < nv; j++) { if (i < 0) { const pi = comp[j][0]; D2.push(mv.in.includes(pi) ? ['c' + (pi % 4)] : null); } else D2.push(['c' + (i % 4), mv.in.includes(i)]); } }
        else if (mv.t === 'cross') { hot = i < 0; for (let j = 0; j < (i < 0 || !qk ? nv : 0); j++) D2.push(i < 0 ? ['cn', j < mv.n, j < mv.n] : ['c' + (i % 4)]); if (i < 0) ex = minus(k, x, y, r, mv.n); }
        else if (mv.t === 'add') { const me = k === mv.k, o = ctx.s.parts.length === 2 ? 1 - +mv.k.slice(1) : 0; hot = me; for (let j = 0; j < (me ? mv.n : nv); j++) D2.push(i >= 0 ? ['c' + (i % 4)] : j < mv.K ? ['c' + (o % 4)] : j < mv.K + mv.n ? ['c' + (+mv.k.slice(1) % 4)] : ['cn', true]); if (me) ex = minus(k, x, y, r, mv.n); }
        else { const me = mv.into[k] != null, out = nv - mv.pool + sum(Object.values(mv.into)), left = mv.pool - sum(Object.values(mv.into)); un = me; hot = me && left > 0; for (let j = 0; j < (me ? mv.into[k] : nv); j++) D2.push(i < 0 ? ['cn', j < out] : ['c' + (i % 4)]); if (me) ex = minus(k, x, y, r, mv.into[k]); }
        let o = `<g class="pw-g" data-c="${k}"><circle class="pw-c ${kc}" cx="${x}" cy="${y}" r="${r}"/>${hot ? halo(x, y, r) : ''}`;
        D2.forEach((d, j) => { if (!d) return; const [dx, dy, rr] = dotXY(x, y, r, D2.length, j), q = rr * 0.95; o += `<circle class="pw-dot ${d[0]}${d[1] ? ' fade' : ''}" cx="${dx}" cy="${dy}" r="${rr}"/>${d[2] ? `<path class="pw-x" d="M${dx - q} ${dy - q} L${dx + q} ${dy + q} M${dx + q} ${dy - q} L${dx - q} ${dy + q}"/>` : ''}`; });
        const fs = Math.min(46, 40 * tz);
        return o + `<text x="${x}" y="${y - r * 0.6}" font-size="${fs}" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="${un ? 'qtxt' : 't-ink'}" pointer-events="none">${un ? '?' : esc(t)}</text></g>` + ex;
      };
      const circ = (k, x, y, r, p) => {
        if (mv) return mvCirc(k, x, y, r, p);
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
      if (mv && mv.t === 'put') {      // the cards: a number each, and the ?
        const wd = mv.c.map(c => Math.max(84, String(c).length * 25 + 40)), tw = sum(wd) + 18 * (wd.length - 1); let x = G.cx - tw / 2; const y = G.py + G.pr + 22;
        mv.c.forEach((c, i) => { if (!Object.values(mv.at).includes(i)) g += `<g class="pw-chip${mv.sel === i ? ' on' : ''}" data-chip="${i}"><rect x="${x}" y="${y}" width="${wd[i]}" height="76" rx="14"/>${W1.textSVG(x + wd[i] / 2, y + 39, c, 42, c === '?' ? 'qtxt' : 't-ink')}</g>`; x += wd[i] + 18; });
      }
      if (G.P) g += panG(dm.pan, G);
      const ff = Math.min(52, FFS * tz);
      FS.forEach((f, i) => {
        const rows = Math.ceil(nf / fc), x = beside ? G.mw + 20 + Math.floor(i / rows) * (FW + 12) : i % 2 ? VW / 2 + 6 : M,
          y = beside ? (VH - rows * 78 + 14) / 2 + (i % rows) * 78 : G.fy + Math.floor(i / 2) * 78, w = beside ? FW : VW / 2 - 6 - M, on = ctx.shown('f' + i);
        g += `<g data-fact="${i}"><rect class="pw-fact${on ? '' : ' q'}" x="${x}" y="${y}" width="${w}" height="64" rx="14"/>` + `<g${on && dm.fnew && dm.fnew.includes(i) ? ` data-new="1" data-g="${/[+×]/.test(f) ? 0 : 1}"` : ''}>` + W1.textSVG(x + w / 2, y + 32, on ? f : '?', on ? W1.fitSize(f, w, ff) : 36 * Math.min(tz, 1.3), on ? 't-ink' : 'qtxt') + '</g></g>';
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${VW} ${VH}" xmlns="${NS}" role="img" aria-label="Part-whole model">${g}</svg>`;
      ctx.minFs = ctx.tr && !ctx.tr.done ? 18 : Math.min(40, 30 * tz); size(ctx, VW, VH);
    },
    parts: '[data-c], [data-fact], [data-chip]',
    partLabel: (ctx, el) => el.dataset.chip ? 'Card ' + ctx.s.dm.mv.c[+el.dataset.chip] : /^-/.test(el.dataset.c || '') ? 'Take 1 back' : el.dataset.c ? NAME(el.dataset.c) : 'Fact ' + (+el.dataset.fact + 1),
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
      const ch = el.closest && el.closest('[data-chip]');
      if (mvOn(ctx)) { const c0 = el.closest && el.closest('[data-c]'); return ch ? mvTap(ctx, null, +ch.dataset.chip) : c0 ? mvTap(ctx, c0.dataset.c) : undefined; }
      if (ctx.tr) return;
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
        grab: el => { if (ctx.tr) { const m = mvOn(ctx) && ctx.s.dm.mv.t === 'put' && el.closest && ctx.s.dm.mv, h = m && el.closest('[data-chip]'), q = m && !h && el.closest('[data-c]'); return h ? { card: +h.dataset.chip } : q && m.at[q.dataset.c] != null ? { card: m.at[q.dataset.c], was: q.dataset.c } : null; } const d = el.closest && el.closest('[data-dot], [data-src]'); return d ? (d.dataset.src != null ? { src: +d.dataset.src } : { k: d.dataset.dot }) : null; },
        over: (ref, p) => {
          const t = def.circAt(ctx, p); if (ref.card != null) return { text: String(ctx.s.dm.mv.c[ref.card]), go: !!t };
          if (ref.src != null) return t && t !== 'w' ? { text: 'Add 1 here', go: true } : { text: t === 'w' ? 'Put it in a part' : '1 counter' };
          if (out(p)) return { text: 'Take it away', go: true };
          return t && t !== ref.k && t !== 'w' ? (def.canMove(ctx.s, t) ? { text: 'Move 1 here', go: true } : { text: 'Not here' }) : { text: '1 counter' };
        },
        drop: (ref, p) => {
          const t = def.circAt(ctx, p), s = ctx.s;
          if (ref.card != null) { if (!t || !mvOn(ctx)) return ctx.draw(); return ctx.act(() => { const m = s.dm.mv, o = m.at[t]; if (ref.was) { delete m.at[ref.was]; if (o != null && t !== ref.was) m.at[ref.was] = o; } m.at[t] = ref.card; m.sel = null; }); }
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
