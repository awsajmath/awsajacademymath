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
  const M = 8, FW = 400, SMALL = 20;
  function solved(s) { return W1.solvePW(s.whole, s.parts, s.st || {}); }
  const transient = (s, k, v) => Object.defineProperty(s, k, { value: v, writable: true, configurable: true, enumerable: false });
  function geo(s, f) {
    f = f || s._fit || {};
    const n = s.parts.length, pr = n > 3 ? 72 : 82, wr = 94, tray = !!s._tray && n === 2;
    // the words "whole" and "part" beside their circles (two parts), the counter tray between the parts (Try it)
    const lab = n === 2 ? 64 : 0, sp0 = Math.max(2 * pr + 40, tray ? 2 * pr + 150 : 0), dy0 = wr + pr + 50;
    const sp = Math.max(sp0, f.sp || (n <= 2 ? 330 : n === 3 ? 250 : 190)), dy = Math.max(dy0, f.dy || 234);
    const mw = Math.max(2 * wr + 2 * 84, (n - 1) * sp + 2 * pr + 2 * lab) + 2 * M, mh = 2 * wr + dy - wr + pr + 2 * M;
    const nf = facts(s).length, beside = nf > 0 && !!f.beside, fc = nf > 4 ? 2 : 1;
    const VW = !nf ? mw : beside ? mw + 20 + fc * (FW + 12) : Math.max(mw, 720), VH = !nf ? mh : beside ? Math.max(mh, Math.ceil(nf / fc) * 78) : mh + 16 + Math.ceil(nf / 2) * 78;
    const cx = beside ? mw / 2 : VW / 2, wy = M + wr + (beside ? (VH - mh) / 2 : 0), py = wy + dy;
    const xs = s.parts.map((_, i) => cx + (i - (n - 1) / 2) * sp);
    return { n, cx, wy, py, pr, wr, xs, sp, dy, sp0, dy0, mw, mh, nf, fc, beside, tray, fy: M + mh + 8, VW, VH, H: VH };
  }
  function fitRoom(ctx) {
    const s = ctx.s, rm = ctx.room ? ctx.room() : { w: 0, h: 0 };
    const set = f => transient(s, '_fit', f);
    if (!(rm.w > 40 && rm.h > 40)) return set({});
    const k = f => { const G = geo(s, f); return Math.min(rm.w / G.VW, rm.h / G.VH); };
    let best = null, bk = 0;
    [false, true].forEach(beside => {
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
    let fs = [`${F(a)} + ${F(c)} = ${F(w)}`, `${F(c)} + ${F(a)} = ${F(w)}`, `${F(w)} − ${F(a)} = ${F(c)}`, `${F(w)} − ${F(c)} = ${F(a)}`];
    if (s.facts === 8) fs = fs.concat([`${F(w)} = ${F(a)} + ${F(c)}`, `${F(w)} = ${F(c)} + ${F(a)}`, `${F(c)} = ${F(w)} − ${F(a)}`, `${F(a)} = ${F(w)} − ${F(c)}`]);
    return fs;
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
    if (raw.filter(v => !shown(v)).length > 1) { let t = ''; try { t = TK.textOf(TK.probEl()); } catch (e) { t = ''; } if (!SPLIT_W.test(t)) return cfg; }
    return hideIn(cfg, v => !shown(v));
  }
  const SPLIT_W = /complete|fill|missing|partition|split|break|convert|ways?\b|bond|expanded|write the number/i;

  /* ---------------- Show me (M17): the problem's own numbers, 3 steps, the answer blue on the last */
  const PC = ['o', 'g', 'p', 'o'];
  const SP = (c, x) => `<span class="dm-${c}">${esc(x)}</span>`;
  const andL = a => a.length < 3 ? a.join(' and ') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
  const WHY = x => `<br><span class="dm-why">Why? ${x}</span>`;
  const EQ = () => TK.EQ;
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
  function demo(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start); if (!S0 || !Array.isArray(S0.parts) || S0.facts) return null;
    const raw = [S0.whole].concat(S0.parts);
    // words (house: roof, door) or a change of units: no sum to show, so no Show me (the guide's steps instead)
    if (raw.some(v => !isQ(v) && !isNum(v))) return null;
    // a fraction (3 1/2) would read as a decimal in the steps: the guide's steps instead
    if (raw.some(v => typeof v === 'string' && /\d\s*\/\s*\d/.test(v))) return null;
    if (/\bconvert|riyals? and dirhams?/i.test(P.text || '') || raw.some(v => typeof v === 'string' && /QR|dh/.test(v))) return null;
    const V = vals(S0).map(num); if (!V.every(fin) || V.some(x => x < 0)) return null;
    const W = V[0], ps = V.slice(1); if (!near(sum(ps), W)) return null;
    const unk = KEYS(S0).filter(k => k === 'w' ? isQ(S0.whole) : isQ(S0.parts[+k.slice(1)]));
    const F = v => fmtU(v, S0.unit), D = { S0, V, W, ps, F, P, n: ps.length };
    let plan = null;
    if (unk.length === 1 && unk[0] === 'w') plan = wholeDemo(D, false);
    else if (unk.length === 1) plan = partDemo(D, +unk[0].slice(1));
    else if (!unk.length) { const a = asksWhole(D); plan = a ? wholeDemo(D, a === 'which') : null; }
    else if (!unk.includes('w') && unk.length >= 2 && ((P.ans || []).length || SPLIT_W.test(P.text || ''))) plan = splitDemo(D, unk.map(k => +k.slice(1)));
    // the demo lands on the problem's answer, or it is not this problem's demo (the tool audit: steps that end on something
    // that is not the answer, e.g. 8 + 4 "make the ten first" set up as 4 = 2 + 2)
    const key = (P.ans || []).filter(fin);
    if (plan && key.length && !plan.ans.every(x => key.some(y => near(x, y)))) return null;
    if (plan) {
      // "which number is the whole?" hides nothing on the tool: no "answer is hidden" toast (tk.js plan.hidden)
      if (plan.kind === 'which') plan.hidden = false;
      // Try it hint line (tk.js plan.hint): counters to 20, numbers past that
      const small = D.V.every(x => x <= 20 && Number.isInteger(x));
      plan.hint = small ? 'Drag counters into the parts. The whole counts them. Tap a circle to hide it.'
        : 'Tap a circle to change its number or hide it.';
    }
    return plan;
  }
  // every number given: "Which number is the whole?" (the words ask for the whole: not a "part-whole model"), or the answer
  // key is the whole alone ("Circle how many in all": the whole, found by joining the parts)
  function asksWhole(D) {
    if (/(which|circle|find|what|colou?r|point|ring|tick)\b[^.?!]{0,40}(?<!part[- ])\bwhole\b(?![- ]model)/i.test(D.P.text || '')) return 'which';
    const a = (D.P.ans || []).filter(fin);
    return a.length && a.every(x => near(x, D.W)) ? 'whole' : false;
  }
  // find the whole (the parts are given), or which given number is the whole: the parts join to make it
  function wholeDemo(D, which) {
    const { F, W, ps, n } = D, all = {}; ps.forEach((_, i) => { all['p' + i] = 1; });
    const pt = ps.map((p, i) => SP(PC[i], F(p))), plain = ps.map(F).join(' + ');
    const steps = [
      { say: n === 2 ? `Two numbers are parts: ${andL(pt)}.` : `The parts are ${andL(pt)}.`, run: S => { S.dm = { blank: { w: 1 } }; } },
      { say: `Join the parts. ${pt.join(' + ')} = ${SP('a', F(W))}.`, run: S => { S.rev.w = true; S.dm = { join: 1, from: { w: 'parts' }, fade: all, nonum: { w: 1 }, expr: { w: plain }, arrows: ps.map((_, i) => ['p' + i, 'w']) }; }, anim: fly },
      { say: `The whole is ${SP('a', F(W))}.` + WHY(which ? `It is joined to both parts, and it is the total: ${plain} = ${F(W)}.` : n === 2 ? 'The whole is all of it: both parts together.' : 'The whole is all of it: all the parts together.'),
        run: S => { S.rev.w = true; S.dm = { ans: 'w', fade: all }; }, anim: fly },
    ];
    let eq;
    if (which) {
      // the three numbers in the order the problem gives them
      const t = D.P.text || '', at = v => { const i = t.search(new RegExp('(^|[^\\d.,])' + String(F(v)).replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?!\\d)')); return i < 0 ? 1e9 : i; };
      const order = [{ v: W, w: 1 }].concat(ps.map(v => ({ v }))).map((x, i) => Object.assign(x, { i, at: at(x.v) })).sort((a, b) => a.at - b.at || a.i - b.i);
      eq = done => `<span class="eq-q" style="font-size:.74em">Which number is the whole?</span>` + order.map(x => x.w && done ? EQ().a(F(x.v), true) : EQ().g(F(x.v))).join('');
    } else eq = exEq(D.P.ex, F, D.V, W) || exEq(TK.probExpr ? TK.probExpr(pageText()) : null, F, D.V, W) || (done => ps.map(p => EQ().g(F(p))).join(EQ().op('+')) + `<span class="eq-op">=</span>${EQ().a(F(W), done)}`);
    return { eq, steps, kind: which ? 'which' : 'whole', ans: [W] };
  }
  // find a missing part: take the known part(s) away from the whole (or count on, when the problem's sum is 3 + ___ = 7)
  function partDemo(D, i) {
    const { F, W, ps, P } = D, x = ps[i], kn = ps.map((p, j) => j).filter(j => j !== i), k = 'p' + i;
    const knT = kn.map(j => SP(PC[j], F(ps[j]))), rest = kn.reduce((t, j) => t - ps[j], W);
    // the problem's own sum: as the frame reads it, else read text by text ("6 + [ ] = 10" with its box left empty)
    const ex2 = TK.probExpr ? TK.probExpr(pageText()) : null, exE = exEq(P.ex, F, D.V, x) || exEq(ex2, F, D.V, x), EX = exEq(P.ex, F, D.V, x) ? P.ex : ex2;
    const countOn = !!exE && EX.op === '+' && kn.length === 1 && x <= 10 && Number.isInteger(x) && Number.isInteger(W);
    const steps = [
      { say: `The whole is ${SP('y', F(W))}. ${kn.length === 1 ? 'One part is' : 'The parts we know are'} ${andL(knT)}.`, run: S => { S.dm = { wn: 1 }; } },
      countOn
        ? { say: `Count on from ${F(ps[kn[0]])} to ${F(W)}: ${Array.from({ length: x }, (_, m) => F(ps[kn[0]] + m + 1)).join(', ')}. That is ${SP('a', F(x))}.`, run: S => { S.dm = { won: 1 }; } }
        : { say: `Take ${kn.length === 1 ? 'the part' : 'the parts'} away: ${F(W)} − ${knT.join(' − ')} = ${SP('a', F(rest))}.`,
          run: S => { S.dm = { wfade: kn, lift: 1, expr: { [k]: `${F(W)} − ${kn.map(j => F(ps[j])).join(' − ')}` } }; }, anim: fly },
      { say: `The other part is ${SP('a', F(x))}.` + WHY(`The parts join to make the whole: ${ps.map(F).join(' + ')} = ${F(W)}.`),
        run: S => { S.rev[k] = true; S.dm = { ans: k, from: { [k]: 'w' }, wfade: countOn ? null : kn, arrows: [['w', k]] }; }, anim: fly },
    ];
    const eq = exE || (done => `${EQ().g(F(W))}${kn.map(j => EQ().op('-') + EQ().g(F(ps[j]))).join('')}<span class="eq-op">=</span>${EQ().a(F(x), done)}`);
    return { eq, steps, kind: countOn ? 'part-counton' : 'part', ans: [x] };
  }
  // the value of one digit's place: 700 -> [7, 'hundreds'], 0.05 -> [5, 'hundredths']; null when not one digit and zeros
  const PLACES = [[1e5, 'hundred thousands'], [1e4, 'ten thousands'], [1e3, 'thousands'], [100, 'hundreds'], [10, 'tens'], [1, 'ones'], [0.1, 'tenths'], [0.01, 'hundredths'], [0.001, 'thousandths']];
  function place(v) { for (const [u, w] of PLACES) { const d = Math.round(v / u * 1e6) / 1e6; if (Number.isInteger(d) && d >= 1 && d <= 9) return [d, w, u]; } return null; }
  // complete the model (72: the parts not given; 8.75 = 8 + ? + ?): split the whole, by place value when the parts are its
  // places (7 tens and 2 ones; 8 ones, 7 tenths and 5 hundredths)
  function splitDemo(D, un) {
    const { F, W, ps } = D, n = ps.length, kn = ps.map((p, j) => j).filter(j => !un.includes(j));
    const pl = ps.map(place), pv = pl.every(Boolean) && new Set(pl.map(x => x[2])).size === n;
    // two parts: tens and ones (53 = 50 + 3), hundreds and the rest (412 = 400 + 12)
    let how = '';
    if (pv) how = `${F(W)} is ${andL(pl.map(([d, w]) => `${d} ${d === 1 ? w.replace(/s$/, '').replace(/^one$/, 'one') : w}`))}.`;
    else if (n === 2 && [W].concat(ps).every(Number.isInteger)) {
      const big = Math.max(ps[0], ps[1]), sm = Math.min(ps[0], ps[1]);
      if (big % 100 === 0 && sm < 100 && big >= 100) how = `${F(W)} is ${big / 100} hundred${big === 100 ? '' : 's'} and ${F(sm)}. ${big / 100} hundred${big === 100 ? '' : 's'} is ${F(big)}.`;
      else if (big % 10 === 0 && sm < 10 && big >= 10) how = `${F(W)} is ${big / 10} ten${big === 10 ? '' : 's'} and ${sm}. ${big / 10} ten${big === 10 ? '' : 's'} is ${F(big)}.`;
    }
    const rest = kn.reduce((t, j) => t - ps[j], W), knT = kn.map(j => SP(PC[j], F(ps[j])));
    if (!how) how = kn.length ? `${F(W)} − ${knT.join(' − ')} = ${F(rest)}. Split ${F(rest)} into ${andL(un.map(j => F(ps[j])))}.` : `Break ${F(W)} into ${andL(ps.map(F))}.`;
    const steps = [
      { say: `The whole is ${SP('y', F(W))}.` + (kn.length ? ` ${kn.length === 1 ? 'One part is' : 'The parts we know are'} ${andL(knT)}.` : ` We split it into ${n} parts.`), run: S => { S.dm = { wn: 1 }; } },
      { say: how, run: S => { S.dm = { won: 1 }; } },
      { say: `The ${un.length === n ? '' : 'missing '}parts are ${andL(un.map(j => SP('a', F(ps[j]))))}.` + WHY(`The parts join to make the whole: ${ps.map(F).join(' + ')} = ${F(W)}.`),
        run: S => { un.forEach(j => { S.rev['p' + j] = true; }); S.dm = { ans: un.map(j => 'p' + j), from: Object.fromEntries(un.map(j => ['p' + j, 'w'])) }; }, anim: fly },
    ];
    const eq = done => `${EQ().g(F(W))}<span class="eq-op">=</span>${ps.map((p, j) => un.includes(j) ? EQ().a(F(p), done) : EQ().g(F(p))).join(EQ().op('+'))}`;
    return { eq, steps, kind: pv || /tens? and|hundreds? and/.test(how) ? 'split-pv' : 'split', ans: un.map(j => ps[j]) };
  }
  // the moves on show: counters (or numbers) fly from where they were, a part taken away lifts and fades
  function fly(ctx) {
    const svg = ctx.svg(); if (!svg) return null;
    const A = [], go = (e, k, o) => { try { if (e.animate) A.push(e.animate(k, o)); } catch (er) { /* no Web Animations */ } };
    svg.querySelectorAll('[data-fx]').forEach((e, j) => {
      const dx = +e.dataset.fx - +e.dataset.x, dy = +e.dataset.fy - +e.dataset.y, gh = e.classList.contains('pw-ghost');
      go(e, [{ transform: `translate(${dx}px, ${dy}px)`, opacity: 1 }, { transform: 'translate(0px, 0px)', opacity: gh ? 0 : 1 }], { duration: 950, delay: Math.min(j, 20) * 30, easing: 'ease-in-out', fill: 'backwards' });
    });
    svg.querySelectorAll('[data-lift]').forEach((e, j) => go(e, [{ transform: 'translate(0px, 0px)', opacity: 1 }, { transform: 'translate(0px, -16px)', opacity: 1, offset: 0.45 }, { transform: 'translate(0px, 0px)', opacity: 0.28 }], { duration: 900, delay: Math.min(j, 20) * 25, easing: 'ease-in-out', fill: 'backwards' }));
    svg.querySelectorAll('[data-fadein]').forEach(e => go(e, [{ opacity: 0 }, { opacity: 1 }], { duration: 450, delay: 750, fill: 'backwards' }));
    return A.length ? { stop() { A.forEach(a => { try { a.cancel(); } catch (e) { /* */ } }); } } : null;
  }

  // a counter's place in a circle of radius r at x, y (n counters in rows of up to 5, under the circle's number)
  function dotXY(x, y, r, n, j) {
    const per = n <= 5 ? n : Math.ceil(n / Math.ceil(n / 5)), rows = Math.ceil(n / per), d = Math.min(r * 1.5 / per, r * 1.3 / rows, 30);
    return [x + ((j % per) - (per - 1) / 2) * d, y + 16 + (Math.floor(j / per) - (rows - 1) / 2) * d, d * 0.4];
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
      let parts = Array.isArray(cfg.parts) ? cfg.parts.slice(0, 4).map(v => v == null || v === '' ? '?' : v) : null;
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
      const { fc, beside, VW, VH } = G, dm = s.dm || {}, ctr = ctrOn(s), n = G.n;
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
          }
          const fs = Math.min(40, 30 * tz), ny = y - r * 0.62;
          if (!(dm.nonum && dm.nonum[k])) o += isA ? boxed(x, ny, t, fs) : `<text x="${x}" y="${ny}" font-size="${fs}" font-weight="700" text-anchor="middle" dominant-baseline="middle" class="t-ink" pointer-events="none">${esc(t)}</text>`;
        } else if (expr && (hid || !ctr)) {
          // the sum that makes this number (300 + 112 in the whole as the parts join; 412 − 300 in the missing part)
          o += `<g data-fadein="1">${W1.textSVG(x, y, expr, W1.fitSize(expr, r * 1.8, Math.min(r * 0.5, 34 * tz)), 't-ink')}</g>`;
          if (from === 'parts' && i < 0) S.parts.forEach(q => { const qi = S.parts.indexOf(q); o += `<text class="pw-ghost t-ink" data-x="${x}" data-y="${y}" data-fx="${G.xs[qi]}" data-fy="${G.py}" x="${x}" y="${y}" font-size="${Math.min(G.pr * 0.6, 40 * tz)}" font-weight="700" text-anchor="middle" dominant-baseline="middle">${esc(txt(s, q.v))}</text>`; });
        } else if (hid) o += W1.textSVG(x, y, '?', 52 * Math.min(tz, 1.3), 'qtxt');
        else if (isA) o += boxed(x, y, t, W1.fitSize(t, r * 1.6, Math.min(r * 0.62, 44 * tz)));
        else o += W1.textSVG(x, y, t, W1.fitSize(t, r * 1.85, Math.min(r * 0.8, 46 * tz)), 't-ink');
        return o + '</g>';
      };
      // the words "whole" and "part" beside their circles (ELL: the names on the picture)
      g += `<text class="pw-lab w" x="${G.cx - G.wr - 12}" y="${G.wy - G.wr * 0.45}" text-anchor="end" dominant-baseline="middle">whole</text>`;
      if (n === 2) G.xs.forEach((x, i) => { g += `<text class="pw-lab c${i}" x="${i ? x + G.pr + 8 : x - G.pr - 8}" y="${G.py - G.pr * 0.75}" text-anchor="${i ? 'start' : 'end'}" dominant-baseline="middle">part</text>`; });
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
      const ff = Math.min(46, 32 * tz);
      FS.forEach((f, i) => {
        const rows = Math.ceil(nf / fc), x = beside ? G.mw + 20 + Math.floor(i / rows) * (FW + 12) : i % 2 ? VW / 2 + 6 : M,
          y = beside ? (VH - rows * 78 + 14) / 2 + (i % rows) * 78 : G.fy + Math.floor(i / 2) * 78, w = beside ? FW : VW / 2 - 6 - M, on = ctx.shown('f' + i);
        g += `<g data-fact="${i}"><rect class="pw-fact${on ? '' : ' q'}" x="${x}" y="${y}" width="${w}" height="64" rx="14"/>` + W1.textSVG(x + w / 2, y + 32, on ? f : '?', on ? W1.fitSize(f, w, ff) : 36 * Math.min(tz, 1.3), on ? 't-ink' : 'qtxt') + '</g>';
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${VW} ${VH}" xmlns="${NS}" role="img" aria-label="Part-whole model">${g}</svg>`;
      ctx.minFs = nf ? Math.min(ff, Math.min(40, 30 * tz)) : Math.min(40, 30 * tz); size(ctx, VW, VH);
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
